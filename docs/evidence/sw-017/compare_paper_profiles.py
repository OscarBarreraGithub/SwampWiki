"""A small similarity baseline for two conjectures, using the frozen question vectors."""
import json
import math
import statistics
import struct
from pathlib import Path

DATA = Path(__file__).resolve().parents[3] / "data" / "navigation"
LANDMARKS = {"Distance": "hep-th/0605264", "Weak Gravity": "hep-th/0601001"}
EXAMPLES = ("2004.10768", "1905.00901", "2209.09249", "2311.05318")


def normalize(values):
    length = math.sqrt(sum(x * x for x in values))
    return [x / length for x in values]


def question_vectors():
    manifest = json.loads((DATA / "manifest.json").read_bytes())
    dimensions = manifest["encoder"]["dimensions"]
    row_format = struct.Struct(f"<{dimensions}f")
    papers = {paper: [] for paper in [*LANDMARKS.values(), *EXAMPLES]}
    vector_files = {item["start"]: item for item in manifest["files"]["vectors"]}
    for shard in manifest["files"]["units"]:
        rows = json.loads((DATA / shard["path"]).read_bytes())
        wanted = [row for row in rows if row["lens"] == "physical_question" and row["paperId"] in papers]
        if not wanted:
            continue
        vector_shard = vector_files[shard["start"]]
        with (DATA / vector_shard["path"]).open("rb") as handle:
            for row in wanted:
                offset = row["vectorRow"] - vector_shard["start"]
                if not 0 <= offset < vector_shard["count"]:
                    raise ValueError(f"Question row outside vector shard: {row['id']}")
                handle.seek(offset * row_format.size)
                values = row_format.unpack(handle.read(row_format.size))
                papers[row["paperId"]].append(normalize(values))
    if any(not rows for rows in papers.values()):
        raise ValueError("A paper has no archived question vector")
    return manifest["corpusId"], papers


def main():
    corpus, papers = question_vectors()
    anchors = {}
    print(corpus)
    for name, paper in LANDMARKS.items():
        rows = papers[paper]
        anchors[name] = normalize([statistics.mean(column) for column in zip(*rows)])
        print(f"{name} anchor: {paper}, {len(rows)} questions")
    print("paper       questions    distance max/median    weak gravity max/median")
    for paper in EXAMPLES:
        rows = papers[paper]
        stats = []
        for anchor in anchors.values():
            scores = [sum(a * b for a, b in zip(row, anchor)) for row in rows]
            stats.append(f"{max(scores):.3f}/{statistics.median(scores):.3f}")
        print(f"{paper:12} {len(rows):<12} {stats[0]:<22} {stats[1]}")


if __name__ == "__main__":
    main()
