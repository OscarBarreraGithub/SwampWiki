"""SW-021. Offline exploratory checks for the November navigation snapshot.

From the project root, run
uv run --python 3.12 --with numpy==2.5.5 --with scipy==1.18.1 --with scikit-learn==1.9.1 python docs/evidence/sw-021/compare_directions.py

Title terms are deliberately crude proxies. No scientific judgments or
navigation records are inferred, and this program writes no files.
"""
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linear_sum_assignment
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import adjusted_rand_score
from sklearn.model_selection import KFold
from sklearn.preprocessing import normalize

DATA = Path(__file__).resolve().parents[3] / "data/navigation"
# These broad text matches include variants. For example, AdS Distance
# matches the Distance family. None is evidence of the author's position.
TERMS = {
    "Weak Gravity": r"\b(?:weak gravity|WGC)\b",
    "Distance conjectures": r"\b(?:distance conjectures?|SDC)\b",
    "de Sitter conjectures": r"\b(?:de sitter|dS) (?:swampland )?conjectures?\b",
    "Trans-Planckian censorship": r"\b(?:trans[- ]?planckian censorship|tcc)\b",
    "Cobordism": r"\b(?:cobordism|bordism)\b",
    "Global symmetries": r"\b(?:no global|global symmetr)",
    "Emergent strings and emergence": r"\b(?:emergent string|emergence proposal)",
    "Festina Lente": r"\bfestina lente\b",
    "KK modes": r"\b(?:KK|Kaluza\W+Klein)\b",
    "Dark Dimension": r"\bdark dimensions?\b",
    "Black holes": r"\bblack[ -]holes?\b",
    "Axions": r"\baxion(?:s|ic)?\b",
    "Dark matter": r"\bdark[ -]matter\b",
    "Inflation": r"\binflation(?:ary)?\b",
    "BPS": r"\bBPS\b",
    "Species scale": r"\bspecies[ -](?:scale|bound|cutoff)\b",
}
PATTERNS = [re.compile(expr, re.I) for expr in TERMS.values()]


def read(shard):
    data = (DATA / shard["path"]).read_bytes()
    if hashlib.sha256(data).hexdigest() != shard["sha256"]:
        raise ValueError(shard["path"])
    return data


def load():
    manifest = json.loads((DATA / "manifest.json").read_bytes())
    assert manifest["corpusId"] == "swampland-navigation-20261105-minilm-v1"
    files = manifest["files"]
    papers = {p["id"]: p["title"] for p in json.loads(read(files["papers"]))}
    rows = defaultdict(lambda: [[], []])
    for shard in files["units"]:
        for unit in json.loads(read(shard)):
            rows[unit["paperId"]][int(unit["lens"] != "physical_question")].append(unit)
    vectors = normalize(np.concatenate([
        np.frombuffer(read(s), "<f4").reshape(s["count"], -1)
        for s in sorted(files["vectors"], key=lambda s: s["start"])
    ]).astype(float))
    ids = sorted(rows)
    assert vectors.shape == (26410, 384) and len(ids) == 6477

    def mean(units):
        return (vectors[[u["vectorRow"] for u in units]].mean(axis=0)
                if units else np.zeros(vectors.shape[1]))

    question, method = [normalize(np.stack([mean(rows[i][lens]) for i in ids]))
                        for lens in (0, 1)]
    return ids, papers, rows, question, method


def matches(text):
    return np.array([bool(p.search(text)) for p in PATTERNS])


def compare(questions, titles):
    """Fit on four folds. Both query and candidates come from the fifth."""
    scores = defaultdict(list)
    random = np.random.default_rng(2026)
    for train, test in KFold(5, shuffle=True, random_state=42).split(questions):
        centered = questions - questions[train].mean(axis=0)
        x, query = centered[train], centered[test]
        anchors = normalize(titles[train].T @ x)
        assert np.linalg.matrix_rank(anchors) == len(TERMS)
        principal = eigh(x.T @ x, subset_by_index=[x.shape[1]-16, x.shape[1]-1])[1][:, ::-1]
        labels = titles[test]

        def neighbors(features):
            unit = normalize(features)
            cos = unit @ unit.T
            np.fill_diagonal(cos, -np.inf)
            return np.argpartition(-cos, 10, axis=1)[:, :10]

        reference = neighbors(query)

        def measure(name, features):
            near = neighbors(features)
            overlap = (near[:, :, None] == reference[:, None, :]).sum((1, 2)) / 10
            same = labels[near].mean(axis=1)
            # Each (query, matched title term) counts once in the pooled metric.
            scores[name].append((overlap, same[labels], (same * labels).sum(axis=0)))

        measure("384 dimensions", query)
        for n in (8, 16):
            a = anchors[:n]
            measure(f"{n} affinities", normalize(query) @ a.T)
            # QR accounts for the nonorthogonal axes when comparing projected
            # vectors. QR coordinates themselves do not have topic labels.
            measure(f"{n} span", query @ np.linalg.qr(a.T)[0])
            measure(f"{n} PCA", query @ principal[:, :n])
            noise = random.normal(size=(x.shape[1], n))
            measure(f"{n} random", query @ np.linalg.qr(noise)[0])

    print("Method          Neighbor retention  Same term (pooled)  Same term (macro)")
    for name, records in scores.items():
        overlaps, terms, sums = zip(*records)
        per_term = np.sum(sums, axis=0) / titles.sum(axis=0)
        print(f"{name:16s}{np.concatenate(overlaps).mean():>16.2%}"
              f"{np.concatenate(terms).mean():>20.2%}{per_term.mean():>19.2%}")


def stability(features, ids):
    """Ward clustering after giving question and method views equal weight."""
    for k in (5, 8, 12):
        def fit(x):
            return AgglomerativeClustering(n_clusters=k, linkage="ward").fit_predict(x)

        base = fit(features)
        target = ids.index("2311.05318")
        keep = np.arange(len(ids)) != target
        omission = adjusted_rand_score(base[keep], fit(features[keep]))
        rng = np.random.default_rng(42)
        aris, matches_by_cluster = [], []
        for _ in range(40):
            sample = rng.choice(len(ids), round(.85 * len(ids)), replace=False)
            a, b = base[sample], fit(features[sample])
            aris.append(adjusted_rand_score(a, b))
            # Match the two partitions by maximum total Jaccard on retained IDs.
            counts = np.zeros((k, k), dtype=int)
            np.add.at(counts, (a, b), 1)
            union = counts.sum(axis=1)[:, None] + counts.sum(axis=0) - counts
            similarity = counts / np.maximum(union, 1)
            matched = linear_sum_assignment(-similarity)
            matches_by_cluster.append(similarity[matched])
        j = np.median(matches_by_cluster, axis=0)
        print(f"k={k}  omit one ARI {omission:.3f}  subsample median ARI {np.median(aris):.3f}")
        print("Sizes", np.bincount(base), "median Jaccard", j.round(2))
        if k == 8:
            for paper in ("2311.05318", "1603.02289", "1911.01444"):
                print(paper, "group", base[ids.index(paper)])


def main():
    ids, papers, rows, q, m = load()
    titles = np.stack([matches(papers[i]) for i in ids])
    units = [np.stack([titles[j], *(matches(u["text"]) for u in rows[i][0])])
             for j, i in enumerate(ids)]
    hits = np.stack([u.any(axis=0) for u in units])
    print(len(ids), "papers with vectors,", titles.sum(), "title-term pairs")
    print("Papers with matched titles", titles.any(axis=1).sum())
    print("First eight terms in title or question", hits[:, :8].any(axis=1).sum())
    print("Title or single-question matches", hits.any(axis=1).sum())
    print("Two terms in one title or question", sum((u.sum(axis=1) >= 2).any() for u in units))
    print("Weak Gravity and Distance together", sum(u[:, :2].all(axis=1).any() for u in units))
    print("Dark Dimension and Distance together", sum(u[:, [9, 1]].all(axis=1).any() for u in units))
    # A deliberately naive baseline. What would coverage alone put first?
    covered = np.zeros(len(ids), dtype=bool)
    for _ in range(5):
        gains = hits[~covered].sum(axis=0)
        i = gains.argmax()
        covered |= hits[:, i]
        print("Added", list(TERMS)[i], int(gains[i]), "total", int(covered.sum()))
    compare(q, titles)
    kk = hits[:, list(TERMS).index("KK modes")]
    print("KK sample", kk.sum())
    stability(normalize(np.c_[q[kk], m[kk]]), np.array(ids)[kk].tolist())


if __name__ == "__main__":
    main()
