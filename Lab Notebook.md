# SwampWiki Lab Notebook

## Now

- **Project/question:** SW-005 and SW-006 ask how the Swampland wiki can narrow scientific questions coherently, lead readers to evidence, and stay readable at desktop and phone widths. SW-007 restores active supervision from the owner's project conversation and continuous Enterprise work.
- **Known:** The owner explicitly chose the text navigator we built and only its Swampland parts, not the separate sr-744/swampwiki prototype. The accepted source release is Eigenquestions commit 387e95edb11aca883cbf1d05ceba9513bfd1e364. Keep scientific scopes, source qualifications and adjacent literature in the curated Swampland collection; remove the all-physics navigation and graphical views from this product.
- **Known checks/save:** The verified navigation candidate passes all 158 tests and the static check. Claude’s browser measured early paper links and fewer repeat downloads on the 67-question group. A separate candidate branch holds the checked source.
- **Public site.** SwampWiki shows only “Under construction” as of December 11. The previous atlas release can be restored when the owner asks (SW-014).
- **Latest review:** SW-003 reproduced the same Dark Dimension question from SwampWiki search and Eigenquestions overview links. SW-004 found that a paper-specific question appears as an ordinary next direction under a broad topic. The source link is already typed, but the browse list includes it alongside topic links. See the dated entries for reproducible examples.
- **Known review:** The independent audit and LZ pilot are complete. Root repeated the key counts and verified the LZ laboratory contribution. [Findings and decisions](docs/SW-005-independent-atlas-review.md).
- **Unfinished.** The committed navigation candidate and the later experimental v13 build need reconciling. The latest Enterprise receipts inspected on December 11 belong to geophysics. The SwampWiki comparison below is pending.
- **Navigation study (SW-022).** Start with named topics and keep evidence accessible from a text link. A local study tested 25 designs. An automated walkthrough reached source page links from a subject on both desktop and phone. First-time readers still need to try the routes.
- **Save:** Project folder /Users/emmy/Documents/SwampWiki. Eigenquestions is preserved at its existing domain/repository. Earlier research history remains in the upstream Git history and its notebook; this is the single active notebook for SwampWiki.

## 2026-12-11 — SW-014 — Public atlas paused

Codex root put a temporary switch in the production Worker so bookmarked atlas pages and the homepage show the same message. Chrome confirmed the sole visible text was “Under construction” on the apex, the www redirect, an existing atlas question, and the asset and agent routes checked. These returned HTTP 503 after any redirect. All 120 repository tests passed.

Cloudflare reports version `9d51c9ad-adec-47a5-94ae-d01729bc5b04` at 100%. To reopen, set `UNDER_CONSTRUCTION` to `"false"` in [wrangler.toml](wrangler.toml) and deploy. The previous public atlas Worker version was `ec66b63a-8313-45bd-b7eb-25b680d77c58`.

## 2026-12-11 — SW-015 — Set the next milestone for the research atlas

Codex root compared the owner's requests, the saved research brief, the [independent review](docs/SW-005-independent-atlas-review.md), the [frozen routing evaluation](research/q025/evaluation/final-holdout/SCORED-REPORT.md), and the local Enterprise work. The verified candidate has a local Git checkpoint at `fa149f7`. Subsequent work in the separate experimental checkout reached v13. Its final locator review reports 399 passing tests and 49 browser checks, including a source qualification for the AdS/KK hierarchy. These are prior checks, not a new independent reproduction. The frozen test found no case where two equivalent wordings both reached the intended precise canonical question. It predates v13.

**Agreed vision, recommended sequence.** The first demonstration should take a real researcher from a paragraph or a series of clicks to the same precise question, its evidence and a link a colleague can reopen. Use the following sequence.

1. Recover the v13 input, builder and source locators from the experimental worktree. Rebuild in a clean checkout, verify old links and compare its menus against the committed candidate. Local evidence is in `Records/sw-006/runs/followup-130-1795266514/review.md`.
2. Freeze paper-family holdouts and known source passages before choosing an encoder or tuning this route. Compare keyword search, embeddings, graph traversal and their combination on the same questions. Score exact destination, retrieval of primary evidence in the first five results, and false matches when a premise changes.
3. Demonstrate KK towers to dark matter from extra dimensions and from cosmology. Review the physics behind each crossing. Give the destination a stable identity and allow its surrounding questions to depend on the route. Separate narrower topics, sideways connections and paper examples. Repeat on Weak Gravity, Distance and vacua.
4. Test a fresh agent on a private preview. Route a paragraph, check the selected source, open the versioned URL in a second browser and test updating an already-open view. Let a researcher attach and share a work note. Start with the existing text navigator, URL and local note/export facilities.
5. Invite collaborators to contribute the field's story, flag a misleading route, and try placing their own work. Keep first-pass organization automatic. Use the [new-corpus workflow](docs/atlas-corpus-workflow.md) to record what transfers. The private research brief describes the separate calculation benchmark. Reopen the domain on the owner's decision.

This checkpoint records a plan. No atlas data, scoring run or deployment changed.

## 2026-12-11 — SW-016 — Give readers conjectures as overlapping entrances

**Observed.** Codex root ran the reference [sr-744 frontend](https://github.com/sr-744/swampwiki) locally at revision `cda0fd3`. Its 19 claims and 24 relations support a plain reading panel. In Chrome, searching for Weak Gravity, clicking Magnetic WGC in the panel and reloading returned the same entry and its reference.

**Decision.** The complete journey belongs in the web interface. Start with a readable topic index, ordinary topic pages, related questions with a short reason to follow each, and links to primary evidence. An agent can explain or guide any of the same pages. Treat conjecture families as overlapping landmarks. Group and order the next few questions by what the articles actually study. Let constructions, methods and observations provide additional entrances where conjectures describe a question poorly.

**First comparison proposed.** Use a question about BPS black-hole extremality and light towers in infinite-distance limits as a two-entrance test. The [Gendler–Valenzuela paper](https://arxiv.org/abs/2004.10768) is in the corpus and supplies an explicit physical regime and evidence. Compare browser-only paths from Weak Gravity and Distance to the same scoped question against the current menus. Also try a KK dark-matter decay question to expose coverage gaps. Measure correct destination, clicks, source access, and whether each connection has a defensible reason. The reference interaction was verified. The conjecture-based organization is a proposal to test in a local preview.

## 2026-12-11 — SW-017 — Test how to describe a paper in familiar physics terms

Codex root traced the existing browser navigator, paper and question IDs, source locators, archived vectors and local candidate. The atlas already has text pages, search, typed links, sources and link replay. The November 5 navigation snapshot contains 26,410 question and method vectors across 6,477 papers. A release input for v14 survives in the UI worktree. The last completed review located was for v13. A clean build should reconcile these before adopting the newer input.

**Small measurement.** Run `python3 docs/evidence/sw-017/compare_paper_profiles.py`. The [baseline](docs/evidence/sw-017/compare_paper_profiles.py) uses the normalized mean of the question vectors from each founding paper, then computes cosine similarities against the individual questions of four different papers. The Distance anchor has one extracted question and the Weak Gravity anchor has 26. The median Weak Gravity similarity for the [axion WGC paper](https://arxiv.org/abs/1905.00901) is 0.406, below 0.415 for the [KK decay cosmology paper](https://arxiv.org/abs/2311.05318). Taking the strongest question gives 0.519 and 0.415 respectively. The [BPS paper](https://arxiv.org/abs/2004.10768) has maximum similarities of 0.496 for Distance and 0.684 for Weak Gravity. These selected examples probe a failure mode. Raw similarity and its aggregation do not establish calibrated relevance or cross-axis comparability.

**Proposed pilot.** Score each conjecture independently on an ordered scale, from a checked incidental mention through substantive use to central subject, retaining unassessed separately from checked absence. For each rating keep the supporting passage, scope and role, including work challenging a conjecture. Score from the paper's questions, methods and results. Deduplicate repeated evidence before summarizing the paper. Start from Distance, Weak Gravity and Dark Dimension. Keep an independent multi-label description of the approach (analytic derivation, model construction, numerical calculation, comparison with observations). Relate formality to what the authors actually did. Keep support for the rating distinct from either relevance or approach.

**Browser and decision.** Derive a small versioned profile index offline using existing IDs. Give the site a searchable topic index, pages with a few named narrower questions, related themes, and a paper page with an expandable reason for each displayed label. Preserve paths, direct links and primary-source access on small screens. Test equivalent entrances to the BPS question, the axion special case, KK decays entered through cosmology, and papers with thin coverage. On held-out paper families compare current navigation and keyword search with scored profiles and graph-assisted profiles. Check exact destinations, first-five sources, wrong foreground labels, steps taken, and recovery of assumptions. Expand only when this helps readers get to the right evidence. Production remains on its holding page.

## 2026-12-11 — SW-018 — Broaden what readers can navigate

Codex root counted the `destinations` array in the built November 18 SwampWiki catalog. Its 1,967 entries comprise 1,747 questions, 219 regions and one landmark. The tally excludes the separate fine-question and source indexes. The [scientific inventory](research/q025/geometry/FULL_SCIENCE_SCOPE.md) already includes 36,131 source claims, 4,110 derivations and linked assumptions, conventions and regimes. The imbalance arises partly from which records the text interface promotes to destinations.

**Amendment to the pilot.** Give a reader a direct route to a named concept or conjecture, a construction, a method, a result, an open question or a paper. Each substantial entry can be found, linked and followed onwards. Use a small number of ordinary links relevant to the entry. Attach a result's assumptions and evidence at the point of use. Paper profiles and approach filters can help readers discover entries, while reviewed source relationships establish what a paper calculated or used.

**Concrete acceptance test.** In the archived descriptions for [Obied et al.](https://arxiv.org/abs/2311.05318), the methods include a cosmological perturbation calculation and scale cuts on weak-lensing data. A reader should be able to start from KK gravitons, the use of weak lensing, or the paper title and reach the same qualified bound on the dark matter kick velocity. From the bound they should be able to find the assumptions and original evidence. Test the paper-to-method route as well. These are proposed browser journeys. This checkpoint updates the design and leaves the public holding page in place.

## 2026-12-11 — SW-019 — Give each click a scientific purpose

**Reproduced.** Codex root opened the November extra-dimensions topic in Chrome. The menu offered 15 choices. The twelfth jumped to the detailed pseudo-Dirac dark matter paper motivated by the LZ event. Its only next topic was the page the reader had just left. The [census](docs/evidence/sw-005/direction-census.mjs) again found that menus could reach 1,959 of 1,966 destinations, while following progressively narrower topics reached 279. Reachability alone misses this dead end.

**Tried.** Astra `reading_slice` built a [local reading study](research/navigation/sw019/index.html) covering three papers and ten entries. The first draft listed all nine entries on the home page. Root asked Astra to reduce it to three entrances and put the complete lookup behind a disclosure. The physical route follows a tower through population or decay, recoil, reduced structure growth and a measured limit. The observational route enters via cosmic shear and reaches the same result. The paper is directly accessible to readers who already know it. Source links include [the model-specific limit in the original paper](https://arxiv.org/pdf/2311.05318#page=7).

**Observed and open.** Root exercised both entrances in Chrome at 390 and 1280 pixels with JavaScript disabled. They reached the same result address, the same paper and its assumptions. Paper-to-method navigation, Back, reload and horizontal fit passed. These links were written by hand. Whether an unfamiliar reader finds them intuitive, and whether the atlas can generate equally useful choices elsewhere, remain open. This is a research preview. The public holding page is unchanged.

## 2026-12-14 — SW-020 — Recover the original prompts and reset the design brief

Codex root compared this conversation’s CLI history with its recorded user messages from November 3 through December 14. There were 199 prompts and replies from the owner, including one form response whose question and answer matched across the two representations. Root saved the user text in a private Markdown file under the main checkout’s `.local/sources/` and read it back against the CLI history. This is a dated snapshot of this thread. The project notebook records summaries. The separately archived source conversations remain local.

**Amendment to SW-019.** Giving a single paper equal billing with broad subjects exposed a deeper mistake. The ten-entry study explained routes to a paper selected in advance. It did not establish which scientific branches the literature supports. Resume from the frozen corpus, graph, embeddings and source evidence. Compare several scientifically distinct directions within one region, check their coverage and scope, and withhold a prominent paper to see whether the organization survives. Keep papers, methods, constructions and results directly accessible in the browser. The public site still served its holding page at this checkpoint.

## 2026-12-14 — SW-021 — Test how much structure a few named directions retain

Codex root compared 6,477 papers with question vectors from the frozen November 5 input. The [reproduction script](docs/evidence/sw-021/compare_directions.py) gives the pinned command, subject patterns, folds and baselines. Each fold used four fifths of the papers to estimate topic directions from title matches. Both the query paper and its ten neighbors came from the remaining fifth. A paper could not retrieve itself.

**Observed.** Projecting onto the span of 16 named directions increased the share of neighbors with the same title term from 43.35% to 47.67%, averaged over 2,325 paper–term pairs. Only 29.59% of the original neighbors remained. Sixteen principal components kept 38.90% of neighbors and gave 41.01% term agreement. The terms are rough proxies. Scientific relevance and the usefulness of a route need independent evaluation.

**Coverage and sensitivity.** Maximizing additional literal matches alone selected inflation, black holes, axions, dark matter and KK modes. Among 170 papers naming KK or Kaluza–Klein in a title or extracted question, omitting [one paper](https://arxiv.org/abs/2311.05318) preserved all other Ward assignments at 5, 8 and 12 groups. Across 40 random 85% samples, median adjusted Rand agreement with the full partition on retained papers was 0.414, 0.440 and 0.480. A successful single omission can miss considerable instability.

**Open test.** Compare overlapping subject entrances and local distinctions based on evidence. For example, a [KK spectrum calculation](https://arxiv.org/abs/1603.02289) also tests a numerical method and gives a dark matter model. Both the spectral and phenomenological routes should retain that evidence. Check where a reviewed premise would fix an omission in text matching. This was an offline study. The frozen inputs, site navigation and public deployment are unchanged.

## 2026-12-14 — SW-022 — Check whether a reader can navigate without a plot

Codex root and ten Astra agents compared a topic index, a concept index, an expandable matrix, a two-axis selection and a projected map in a local study. The input contained 8,473 question records and 17,937 method records. The 107 provisional groups were arranged under 13 editorial headings. Membership changed under resampling. With the best local result among the six tested projections, an average of 28.36% of each record's ten closest original neighbors remained in its projected top ten. This measures preservation of embedding neighborhoods. Establishing physical equivalence requires separate review.

The reviewer found that a topic search led directly to a dense plot and that browser Back skipped the topic after inspecting a record. The revised index leads to named branches. In a browser walkthrough at desktop and phone widths, a reader could follow a mass spectrum to dark matter, inspect a question and its page references, and retrace the route. A separate test hid paper titles in the interface. All five views still supported navigation. These were automated checks. Test whether first-time readers can choose an unprompted branch and explain how they got there before drawing conclusions about usability.

The second pass expanded the local comparison into five families with five working views each. All 25 rendered with paper titles removed from the browser response. Checks covered URL replay, keyboard access, narrow screens and the distinction between a term match and a documented link. On one fixed path two keyboard shortcuts and a shorter list of links reduced the number of Tab presses from 66 to 29. Readability and first-time comprehension remain open questions. The separate design survey recorded 56 references.

The study and comparison materials stay local. The public site and frozen scientific inputs were unchanged. No deployment.

## Requests

**SW-022 (summary).** Compare methods of organizing and exploring scientific records, collect visualization references and include human navigation in the review.

**SW-021 (summary).** Research how to represent and group papers, steer organization with expert input and keep context while zooming into a subject in a browser.

**SW-020 (summary).** Establish where the project left off, check preservation of the owner's original prompts, and recover the starting point for a restart.

**SW-019 (summary).** Diagnose why browsing feels shallow and convoluted and try a simpler path with genuine scientific depth.

**SW-018 (summary).** Make the physics itself browsable across multiple kinds of entries, with questions as one of the available routes.

**SW-017 (summary).** Turn overlapping conjecture relevance and the kind of work a paper does into a compact, interpretable profile, and identify how to make it useful in a clean browser interface.

**SW-016 (summary).** Make the map fully browsable on the web, inspect the sr-744 wiki as a frontend reference, and explore conjectures as overlapping coordinates for the literature.

**SW-015 (summary).** Review the full SwampWiki vision, establish what exists, and prioritize the remaining work.

**SW-014 (summary).** Show only “Under construction” on the public SwampWiki site for now.

**SW-001 (summary):** Pause expansion of Eigenquestions; configure the newly purchased Namecheap domain swampwiki.com and its GitHub/Cloudflare deployment for only the existing text-based Swampland navigation.

**SW-002 (summary):** Repair the browser integration for Codex CLI so the agent can complete the Namecheap setup.

**SW-003 (summary):** Review the current wiki and atlas and navigate both live sites.

**SW-004 (summary):** Assess why a detailed paper question about brane symmetry breaking and the reported LZ event appears one step below a broad topic.

**SW-005 (summary):** Commission an independent Claude Enterprise audit of the live wiki and atlas, with evidence for what works, scientific and organizational corrections, and better principles for navigation across subfields.

**SW-006 (summary):** Run useful SwampWiki research and UI improvement rounds through the Enterprise account's five-hour windows. Supervise progress and resume at the provider's reset. Use Opus 5.5 at xhigh, with Fable 5.2 for a difficult question if available within the allowance. Iterate on responsive layout and browsing.

**SW-007 (summary):** Recover the stalled work, continue the actual project conversation as supervisor, complete actionable Claude rounds, and keep the Enterprise allowance in active use across resets.

**SW-008 (summary):** Explain what Claude actually found and did on SwampWiki, and turn the lessons into a launch workflow for the next collection of roughly 5,000 geophysics papers.

**SW-009 (summary):** Keep Enterprise Claude improving SwampWiki systematically for about ten five-hour windows, aiming for meaningful depth, good navigation and easy placement in the graph.

## 2026-11-18 — SW-001: Establish the intended project and access boundaries

**Observed.** The owner resolved the codebase ambiguity: use our text navigator, not the private sr-744 prototype. Root created a separate local checkout from the accepted public release. No private prototype content is copied. Namecheap currently serves its parking A/CNAME and default forwarding MX records; no DS record was returned. Cloudflare lookup was rejected before account information was returned. GitHub access works through the installed CLI; the connector lacks repository-creation capability.

**Decision/next.** Use a separate repository and Worker with swampwiki.com branding and a Swampland collection entrance. Keep the frozen scientific input intact and derive a separately versioned distribution. Preserve useful connections and qualifications; no new scientific filtering based only on title keywords. Prepare the deploy configuration without attempting to evade the Cloudflare approval boundary. Registrar DNS changes must preserve any existing mail records and use the actual nameservers Cloudflare assigns.

**Repository checkpoint.** Root created [OscarBarreraGithub/SwampWiki](https://github.com/OscarBarreraGithub/SwampWiki), verified admin access, and set the deployment gate to false. No deployment credentials are configured. Astra implementation is preparing the focused served distribution; a second Astra owns the isolated Worker/CI configuration. The original site remains unchanged. [DNS and access preflight](docs/evidence/sw-001/setup-preflight.json).

## 2026-11-18 — SW-001: Prepare the focused text release

**Question/approach.** Could the existing scientific navigation become a separate Swampland-only product without losing source context? Astra `swampwiki_text_site` derived a new, versioned distribution from the accepted frozen inputs; `swampwiki_deployment` prepared its separate Worker, domain configuration and gated GitHub checks. Root reviewed the product boundaries and provenance. `atlas_product_integration` prepared a bounded rendered-browser smoke.

**Observed.** The distribution has 10,440 destinations and 13,128 relations, opening at 15 Swampland collection choices. All 8,473 extracted questions and 17,937 method descriptions remain; removing 213 general-classification/portal records and their 236 incident routes removes the all-physics entrance without filtering scientific papers by keywords. Graphical explorers are absent from served assets. Search, source qualifications, typed connections, history, compact links and agent navigation use the shared engine. Frozen source files have no Git changes.

**Checks.** Local build passed; root independently confirmed all 119 tests pass with no skips and the site check verifies 7,669 atlas assets plus 14 source-text shards. [Test receipt](docs/evidence/sw-001/local-tests.log) · [Static/checksum receipt](docs/evidence/sw-001/local-site-check.log). Root used Node v26.7.0; GitHub is configured for Node 22. The isolated browser check is prepared but not yet run. The deployment agent also passed three host-routing tests and a small fixture dry-run; this does not prove live hosting.

**Meaning/next.** The release is ready for GitHub and rendered-browser verification. Cloudflare deployment remains disabled (`CLOUDFLARE_DEPLOY_ENABLED=false`); no deployment secrets, Cloudflare resources or registrar changes were made. [Deployment handoff](docs/SW-001-deployment.md) records exact pending steps and the Namecheap forwarding dependency. Existing Eigenquestions remains unchanged.

## 2026-11-18 — SW-001: Verify the release and preserve the hosting handoff

**Observed.** Product commit `8c271edbca01864fda09dc3b75b7f8d34dbccd57` is on [SwampWiki main](https://github.com/OscarBarreraGithub/SwampWiki). [GitHub run 44376257811](https://github.com/OscarBarreraGithub/SwampWiki/actions/runs/44376257811) passed the build, all tests and site check under Node 22; deployment was correctly skipped. [CI receipt](docs/evidence/sw-001/github-checks.json). The initial HTTPS push used the wrong cached account; the owner account's HTTPS token then lacked workflow-write scope. The already configured SSH key authenticated as the repository owner and published successfully. Global credentials were left unchanged.

**Rendered result.** Astra `atlas_product_integration` ran Slurm job 61891140 on Randall Lab: 2 CPU, 4 GB, completed successfully in 36 seconds. The job verified the complete committed tree and frozen input before building. All seven browser checks passed, with zero page errors: entrance, scientific direction, title/alias search, readable source scope, compact-link replay, Back/New path and mobile width. Both the agent and root inspected the three screenshots; text and qualifications were legible. Root verified every retained evidence hash. [Report](docs/evidence/sw-001/browser-smoke/result-v1/browser/report.json) · [Screenshots and receipts](docs/evidence/sw-001/browser-smoke/result-v1/capture.json). The 501 ms entrance time is same-host loopback evidence, not an internet performance claim.

**Meaning/next.** The focused product and GitHub setup are ready. This checkpoint adds evidence and the handoff only. No Cloudflare or Namecheap mutation has occurred, and no live-domain claim is made. The remaining work is domain/account activation and deployment once the connector approval restriction is resolved; exact steps are in the deployment document. No further research or clustering is needed for this cutover.

## 2026-11-18 — SW-001: Cloudflare access restored; create the domain zone

**Amendment to the earlier access status.** After the owner changed session access, the Cloudflare connector successfully read the intended account and confirmed no swampwiki.com zone existed. Root created the zone on the Free Website plan; Cloudflare assigned `ophelia.ns.cloudflare.com` and `razvan.ns.cloudflare.com`. The zone is pending registrar delegation. [Creation and access receipt](docs/evidence/sw-001/cloudflare-zone-created.json).

**Remaining boundaries.** Chrome computer use still returns an explicit denial, so no registrar UI action was attempted beyond the denied access request. Root asked whether the new domain has email aliases or custom DNS. Existing Wrangler OAuth authenticates the correct Cloudflare account and can support deployment. The connector cannot administer account API tokens (HTTP 403, missing account-api-tokens.write), so no new CI credential was created and the GitHub deployment gate stays false. Astra `swampwiki_deployment` is checking full-asset packaging and staging options; domain activation and live HTTPS verification remain pending.

**DNS preparation.** Cloudflare's public scan found the same eight records as the earlier preflight: two parking records and six mail records. Root preserved the five default forwarding MX records and SPF TXT in the pending zone, without importing parking. This preserves known DNS data but does not establish continuity of the Namecheap forwarding service. [DNS receipt](docs/evidence/sw-001/cloudflare-dns-preserved.json).

## 2026-11-18 — SW-001: Upload the complete site before registrar cutover

**Approach.** The full dry run confirmed that 18,163 build files fit the current static-asset limits. Astra `swampwiki_deployment` prepared and compared a temporary configuration with no routes and both public URL features disabled. The agent's own connector context still required approval; root's restored connector independently confirmed no existing SwampWiki Worker, and root performed the authorized upload using the existing authenticated Wrangler. No alternate credential was used to bypass a failed connector operation.

**Observed.** The upload completed successfully, creating Worker version `d4510ee7-ac78-4e7d-8357-c40a25a0db86` with only ASSETS bound. Cloudflare readback confirms that version is deployed but no custom domains, zone routes, workers.dev URL or version-preview URL expose it. The zone remains pending delegation. [Dry run and configuration comparison](docs/evidence/sw-001/predelegation-deploy/dry-run.json) · [Upload log](docs/evidence/sw-001/predelegation-deploy/upload.log) · [Cloudflare readback](docs/evidence/sw-001/predelegation-deploy/readback.json).

**Meaning/next.** Server-side preparation is complete; the domain is still parked, so no live-site claim is made. After the owner changes Namecheap to the assigned nameservers (with any mail/custom DNS needs resolved), use the committed configuration to attach both hostnames and perform real HTTPS/content checks. The GitHub account-ID secret is now configured; API-token creation remains unavailable, and automated deployment stays disabled. This checkpoint changes only setup documentation and evidence; the tested navigator code and frozen data are unchanged.

## 2026-11-18 — SW-002: Diagnose the CLI/browser mismatch and prepare a supported connection

**Correction.** Earlier desktop Settings instructions did not apply to the owner's Codex CLI session. Codex 0.169.0's diagnostic command reports that the custom node_repl server lacks three browser-access variables. The local configuration points to the desktop app's bridge; the browser tool reports an unavailable host. Official documentation says the built-in Browser is unavailable in CLI. Full Access alone does not supply this host. [Browser availability](https://learn.chatgpt.com/docs/browser).

**Change.** Root installed pinned Microsoft Playwright MCP 0.0.86 and its browser locally, and created an opt-in `cli-browser` configuration profile. The profile uses a fresh in-memory browser, keeps its sandbox enabled, enables approval prompts, and disables the broken desktop bridge only for this profile. Default configuration and existing Chrome access were not changed. No desktop session identity was copied or fabricated. [Microsoft's Codex setup](https://github.com/microsoft/playwright-mcp#codex).

**Observed/limits.** Codex successfully resolves the new MCP configuration. The server's initialization and tool discovery pass (25 tools), and the browser executable is installed. No browser was launched and no account was accessed: the current session must be resumed with this profile before the agent can request browser actions. The owner will need to sign in to Namecheap in that new session. `codex doctor --profile` and `--strict-config` on `codex mcp` are not supported in 0.169.0, so the setup was checked with the supported profile-aware `codex mcp get` and a direct protocol handshake. [Verification receipt](docs/evidence/sw-001/cli-browser-setup.json).

**Resume.** Exit the current CLI and run `codex resume SESSION_ID --profile cli-browser --ask-for-approval on-request`. This preserves the conversation. Approve the new browser connection through the normal prompt, verify its rendered behavior, and continue SW-001 from the pending Namecheap step. Cloudflare's staged version is unchanged.

## 2026-11-18 — SW-001 / SW-002: Verify the CLI browser and delegate the domain

**Observed.** The resumed CLI exposes the new browser tools and successfully opens Namecheap. The owner signed in to the fresh browser. Root inspected the registrar: only the default parking CNAME/URL redirect and forwarding SPF were present; DNSSEC was off and there were no email-forwarding aliases. This resolves the earlier uncertainty about services to migrate. The six known mail DNS records remain preserved in Cloudflare. [DNS inventory](docs/evidence/sw-001/namecheap-before-cutover.yml).

**Action/result.** Root saved `ophelia.ns.cloudflare.com` and `razvan.ns.cloudflare.com` as Custom DNS, then reloaded the registrar page and confirmed persistence. Two .com registry servers already return that pair. Cloudflare accepted one activation-check request; its zone was still pending at 03:00 UTC on November 19 (November 18 local time). [Registrar readback](docs/evidence/sw-001/namecheap-nameservers-verified.yml).

**Meaning/next.** The CLI browser repair and registrar change are complete. This does not yet prove live hosting. Wait for Cloudflare activation, attach the prepared Worker domains and test the real HTTPS site before reporting it live. Native Chrome's earlier denial was not bypassed: this used the separately configured and approved CLI browser.

## 2026-11-18 — SW-001: Publish and verify the live Swampland navigator

**Action.** Cloudflare activated the zone at 03:01 UTC on November 19 (November 18 local time). Root deployed the committed domain configuration using existing Wrangler authentication. The previously uploaded assets required no re-upload. Both hostnames now point to Worker version `ec66b63a-8313-45bd-b7eb-25b680d77c58`; public workers.dev and preview URLs remain disabled. [Deployment log](docs/evidence/sw-001/public-deploy.log) · [API readback](docs/evidence/sw-001/public-deploy-readback.json).

**Observed.** The first HTTPS request failed while certificates were pending; HTTP already served the site. Root waited rather than disabling TLS verification or changing the application. Both domain certificates then became active, and HTTPS returned 200. Cloudflare now redirects HTTP to HTTPS; the Worker redirects www to the apex with paths and queries preserved. [Initial issuance status](docs/evidence/sw-001/certificate-initial-status.json) · [Active certificates/settings](docs/evidence/sw-001/certificate-active-status.json) · [Four passing HTTP checks](docs/evidence/sw-001/live-http-checks.json).

**Validation.** The public release matches all 23 pinned-content checks, and all 42 retired-route checks pass. In the live browser, the collection opens with 15 directions; opening the dark-sector direction shows its next choices and 31 papers, and New path returns to the collection. Root inspected the home screenshot. This confirms live deployment of the previously tested text product, not a new scientific validation. [Publication report](docs/evidence/sw-001/publication-live.json) · [Home screenshot](docs/evidence/sw-001/live-home.png) · [Topic view](docs/evidence/sw-001/live-topic.yml).

**Meaning/remaining.** The requested public site is working. The only deployment automation left is a dedicated GitHub Actions token: connector token-administration permission remains unavailable, so the gate stays false. The live site does not depend on that automation. No source-code or scientific-data changes were needed during cutover; root performed publication and credits the implementation and browser-smoke agents named above.

## 2026-11-18 — SW-003: Follow the same research question through the wiki and atlas

Root checked the published Git branches and used the live browser. Eigenquestions led from Physics through Particles & Fields and high energy theory into Quantum gravity and connected physics. In the overview, Detailed source map → Dark sectors → Extra dimensions and conditional quantum-gravity tests → the premise check reached the same scientific destination as searching its title in SwampWiki. Reopening the wiki link restored that destination. The two-paper view presents the competing arguments about EFT matching of Dark Dimension vacuum energy. The separate wiki text archive also opened its collection page and linked narrower topics. [Wiki question](https://swampwiki.com/#atlas=swampwiki&version=2026-11-18-text-v1&destination=q025-candidate-question%3Abdfb6100643885f4cae8dc2f&lens=combined&intent=explore&relation=either) · [Same question in the atlas](https://eigenquestions.com/atlas-overview#atlas=q025-approved-organization-candidate&version=2026-11-17-post-test-accounted-v1&destination=q025-candidate-question%3Abdfb6100643885f4cae8dc2f&space=detail) · [Text archive](https://swampwiki.com/atlas/).

In the overview, several connections had the same visible label and relation. On SwampWiki's KK scale-separation page, the Sources panel showed five related papers and zero primary descriptions for the current selection, while the separate Source contributions panel contained seven reviewed source roles. Both panels loaded. Their labels make it easy to mistake a filtered view for a gap in the source record. These observations give concrete cases for a future presentation pass. This was a browser review of the published versions.

## 2026-11-18 — SW-004: Identify the jump from a broad topic to a paper question

Root reproduced the quoted example live. “Extra dimensions and conditional quantum-gravity tests” lists the LZ question as Direction 12 of 15. Clicking it opens a single-paper destination with one recorded connection. The release catalogs the link as source access from the broader question and keeps that link distinct from narrower-topic relations. The default direction selector ranks source access lower but includes it when there are available slots. The broad page has seven such links in its data. [Broad topic](https://swampwiki.com/#atlas=swampwiki&version=2026-11-18-text-v1&destination=q025-candidate-question%3A190bdf4415c78268d594ff95&lens=combined&intent=explore&relation=either) · [Original paper](https://arxiv.org/abs/2609.07138) · [Direction selection](lib/geometry/prepared-atlas.mjs).

The example exposes a gap between paper access and scientific depth. A browse step should give comparable ways to narrow the question. Paper examples can remain directly accessible under sources and via search and shared links. A missing intermediate topic needs evidence of a meaningful grouping. For this case, check whether the literature supports an intermediate route through extra-dimensional dark matter, inelastic mechanisms or direct detection. The present catalog has no curated “inelastic dark matter” destination, and a title scan alone cannot establish the right grouping. No change to the live view was made in this diagnostic.

## 2026-11-18 — SW-005: Prepare an independent Enterprise Claude review

Root prepared a private handoff for `claude-enterprise-atlas-review` against SwampWiki release `8c271ed` and Eigenquestions release `387e95e`. The brief asks for a structural census of the graph and browse choices, live journeys across topics, primary-source checks for scientific classifications, tests of convergence and source or agent access, and prioritized regrouping proposals. One reviewer will deliver a report before any implementation. The manager will verify the evidence and label what remains untested. The brief and original tool records belong in ignored `Records/`. [Science with Agents cross-agent workflow](https://github.com/OscarBarreraGithub/sciencewithagents/blob/2a5c57f5c6732d09dfc8cdccb122aa1733703bdd/Workflows/cross-agent.md).

Science with Agents retained prior Harvard Enterprise identity metadata, while Claude Code currently reported Max on both signed-in profiles. Root prepared a separate profile and opened Claude Code's own sign-in flow. No model call has been made. The next launch must verify native Enterprise authentication and preserve the existing account sessions.

## 2026-11-18 — SW-005: Start the independent review under Enterprise

After the owner signed in, root verified Enterprise in the separate native profile and verified that both existing Max profiles remained signed in. The handoff reached `claude-enterprise-atlas-review`. Claude Code reports Opus 5.5, and its isolated browser connected. The session is reviewing the public releases with read access to their catalogs and documentation. The native receipt and handoff are retained privately. The browser connection and start receipt confirm dispatch. Findings are pending.

## 2026-11-18 — SW-006: Start focused science and UI rounds and register recurring supervision

Root launched two distinct Opus 5.5 xhigh pilots. One starts from live navigation and tests how the distant-brane LZ source question should be reached. The second measures phone and desktop layouts and makes one focused responsive pass in the local `experiment/claude-swampwiki-ui` worktree. The preview built successfully. Both isolated browsers connected and recorded live interactions. The broader SW-005 audit is also active. Raw native and browser evidence stays in ignored `Records/`.

Native Enterprise events report a five-hour reset at 00:20 Eastern on November 19 and organization-disabled overage. The recurring job is registered as `com.sciencewithagents.swampwiki-enterprise`. It checks every five minutes while the Mac is awake and logged in, wakes Codex to inspect active work and select a useful next round, and uses native allowance evidence to govern dispatch. Seven local checks exercised the reset gate, rejection, stop and single UI writer. The first actual tick has reached macOS's Python Documents access prompt. Reset behavior on real provider time and recurring dispatch are unverified. The owner can pause recurring work with the private `Records/sw-006/STOP` marker. The live sites still serve their verified releases.

## 2026-11-18 — SW-005 / SW-006: Accept the review evidence and verify a recurring dispatch

The broad Enterprise Opus 5.5 audit and the independent Opus 5.5 xhigh LZ pilot supplied a catalog census, browsed journeys and source checks. Root rechecked the current site bytes, repeated the key counts and verified the LZ laboratory contribution. The two reports differed about whether a Dark Dimension region exists. The catalog confirms one with a narrow cosmic-ray and vacuum focus. Preserve the typed source contribution as a potential second route without treating it as a direct home. The report records accepted findings and the alternatives still to test. [Reviewed findings](docs/SW-005-independent-atlas-review.md).

The first real macOS tick completed successfully after the Documents prompt cleared. A separate Codex run inspected the reports, scoped a weak-gravity round and dispatched a new Enterprise Opus 5.5 xhigh session with a connected isolated browser. A manually invoked tick also selected a browse-policy comparison. The background launch, correct account and single UI checkout are now verified. Provider-reset behavior has only been tested with a fixture. Runtime settings, launch receipts and the stop marker are in the private `Records/sw-006/` folder.

## 2026-11-18 — SW-006: Verify a mobile scrolling candidate and identify the next layout case

The Opus 5.5 xhigh UI pilot found that mobile choices sat in a 606 px scroll box at a 390 px viewport. Its candidate lets current choices flow with the page and brings the next title and path into view after a distant click. Root measured the box and keyboard scroll directly, checked the earlier-step arrow and replayed the long LZ link at 360, 390, 768 and 1280 px. The rendered title and source links fit and page width equals viewport width in those closed-panel states. The first full test run identified a missing dependency in the fresh checkout. After installing the locked dependencies, all 119 tests, the build and static asset checks passed. [Responsive checks](docs/evidence/sw-006/responsive-pilot.json).

Root saved the verified candidate as local commit `64457ce56123e4e535f2dc78d02675a29e9187b1` on `experiment/claude-swampwiki-ui`. The UI worker also found a separate overflow when opening full reading coverage. Root reproduced a document width of 1,885 px in a 390 px viewport on the Dark Dimension matching question. The next UI assignment targets expanded records and proof hashes. The branch is local and has no deployment. The main repository includes the review's [reproducible census](docs/evidence/sw-005/direction-census.mjs).

The next scheduled check dispatched the expanded-record fix to Claude. The owner clarified the division of work for SW-006. Enterprise Claude should perform the browser journeys, research, edits and routine checks. Codex should review the evidence, assign targeted follow-ups and make occasional acceptance spot checks. Root updated the recurring supervisor and briefs accordingly. Native records showed 276 successful Claude browser actions across the rounds at this checkpoint.

## 2026-11-19 — SW-007: Recover the overnight stall and resume the project conversation

The original job did wake and continued after the 00:20 reset. Native records show 35 completed Claude rounds, including useful responsive changes and a verified source-attribution defect. The last five-hour readings in the two previous windows were 84% and 66% used. After the last 03:52 dispatch, the recurring supervisor kept checking the same blocker without starting more Claude work. Its blank-context checks were separate from this project conversation. Its generated follow-ups all used research mode and could not edit or save the missing regression. These were supervision and dispatch failures. The owner asked to restore continuous useful work.

Root saved the overnight candidate patch privately and dispatched the concrete attribution fix under Enterprise Opus 5.5 at xhigh with scoped edit, test and browser access. The native receipt confirmed a fresh five-hour window. The clock reported its reset at 19:20 Eastern. The recurring job then successfully forked this exact Codex conversation, sent a separate Dark Dimension assignment, resumed the same fork and sent a distance/tower assignment. Future decisions preserve their requested research or implementation mode. An unchanged idle state no longer starts the same supervisor call every five minutes. Five local checks exercised UI routing, the single-writer rule, idle suppression, reset dispatch and the paid-overage stop.

The work in progress is in the local experimental checkout. The existing candidate's paper list understates 14 questions from 12 papers as 14 from 9; the missing three sources and one reviewed role were established before the repair. A browser-verified fix is pending. The corrected instructions and raw native receipts are in private `Records/sw-006/`.

## 2026-11-19 — SW-007: Verify the first concrete repair and continuing work

Enterprise Claude replaced the sample text match with source identity from the shared navigator, kept the scoped contribution qualification and added four regression checks. The Claude browser recorded 14 questions from 12 papers at 390 and 1280 px. The phone view had no sideways overflow in this case, and the followed question kept its source and qualification in history. Root ran the full suite, which passed 123 tests. Claude's own earlier full-suite run hit a local binding restriction. The next UI rounds have the documented localhost test setting; its effect in a native run still needs confirmation. [Receipt](docs/evidence/sw-007/paper-attribution.json).

The recovery supervisor filled four slots and has run on the normal timer since. Provider telemetry reached 17% of the fresh window at the 14:42 Eastern read. The latest recurrence retains an exact native continuation, recovers with an already assigned task if Codex is temporarily unavailable, and revisits a stable idle state once when its reported window ends. The next UI check covers three large regions with more links than the attribution batch size, including a 67-link case. The tested patch is saved privately and in the local checkout. Deployment is pending future integration and validation.


## 2026-11-19 — SW-007: Save the assignment that missed an Enterprise reset

The previous window reached 99% used. The last Claude round finished at 17:32 Eastern, and the 19:20 reset passed without a new round. The timer continued to run. The resumed Codex supervisor named the exact next test in its steering notes, but returned an empty task field. The scheduler therefore had no work it could start. The owner's report of 100% remaining matched the fresh window.

Root dispatched the concrete UI test at 22:59. Enterprise Opus 5.5 at xhigh is comparing time to the first newly visible paper link and to complete attribution on the 67-question group at phone width. The prior round passed 142 tests and the static check. Its loopback measurements showed the expansion transfer rising from 3.76 MB to 12.4 MB. Whether that delay is visible under a slow connection is the release question. The native receipt confirmed included usage, with the next reset at 03:20 Eastern on November 20. The recurring Codex supervisor independently dispatched the weak-gravity handoff. A scoped Dark Dimension handoff is also in the queue.

The scheduler now saves work marked for after reset as a named, timed assignment. A simulated window change confirmed that the brief and its edit scope survived, the task stayed queued before reset, one launch occurred after reset, and overage stopped dispatch. The next real reset remains to be checked. Private evidence is in `Records/sw-006/`: `runs/followup-53-1795125759/review.md`, `runs/ui-release-candidate-1795147158/`, `state.json` and `supervise.py`. The UI branch remains under evaluation, and the live site still serves the verified release above.


## 2026-11-20 — SW-007: Verify the reset handoff and checkpoint the navigation candidate

Claude started a saved assignment at 03:22 after the 03:20 reset and at 08:25 after the 08:20 reset. A running round continued through the 13:20 reset. Recorded utilization reached 89%, 85% and 69% in the three completed windows. By 13:52 Eastern, 36 rounds had completed since the manual restart at 22:59. One later round started shortly before the reset and continued into the new window. Useful work continued across resets, with unused allowance in each completed window. Most overnight changes used a single UI writer. Some assignments stayed at fixture level after reaching the builder edit boundary. The raw records are in `Records/sw-006/state.json` and the corresponding run receipts.

Claude resolved the 67-question expansion delay. In its phone-width slow-link simulation, the first newly visible paper link appeared in milliseconds after the progressive rendering fix. The later cache round eliminated ten repeated requests in the same flow and reduced full attribution from about 25.4 to 19.5 seconds. The slow-link timings are local simulations. Claude also checked the Laboratory route to the LZ paper question without adding a containment edge. The source-bounded Dark Dimension and Weak Gravity scenarios were rehearsed separately. Adding the proposed Weak Gravity typed connection pushed a paper link past the 15-choice display limit, so it still needs a browse-policy decision.

Root saved a buildable source snapshot on `candidate/swampwiki-verified-navigation`, with targeted regressions and the unchanged scientific inputs. The snapshot includes the grouped choices, source attribution, cache and exact URL replay UI. Its build, all 158 tests and the static check passed. The published site still serves the earlier release. The separate experimental worktree preserves the test-only science proposals and their original browser receipts. Evidence: private `Records/sw-006/candidate-snapshot.json`, the three `candidate-*.log` files, and reports from `ui-release-candidate`, `followup-76`, `followup-90`, `weak-gravity-pilot-overlay` and `dark-dimension-implementation-handoff`.

Two Enterprise Claude assignments were active at this checkpoint. One tests immediate availability of the primary record while its supplemental review loads. The other works out how to add the reviewed Dark Dimension notes within 19,999 static assets while preserving old links and frozen shards. The current build emits 18,163 assets. A full second copy of the atlas exceeds the limit, and the earlier worker could edit only the browser and fixture code. Packaging and the next live reset remain open.

## 2026-11-20 — SW-008: Turn the SwampWiki audit into a reusable launch brief

Claude audited the existing graph and browser routes, audited selected primary-source claims, and tested narrow repairs. The reviewers found that browse reachability alone hid poor topical depth. On authored question pages, paper examples filled 42.2% of presented choices. The LZ pilot showed that a reviewed source contribution can supply a second reading route without changing hierarchy. Deep checks distinguished the toroidal-radius limit from the experimental separation and Yukawa exclusion in the Dark Dimension example. In the flux-localization example Claude reproduced a normalization issue in a displayed intermediate equation and checked the premise under which the leading result survives. The wider corpus extraction, embedding and graph construction predate this Claude audit. [Audit and census](docs/SW-005-independent-atlas-review.md).

Two additional rounds closed since the earlier checkpoint. Claude fixed the delay that held the primary evidence link until an optional supplement arrived, and proposed a versioned release that would add two static files by reusing existing checked shards. The former passed local tests and a delayed-response browser check. The latter is a checked design awaiting implementation and final review of the scientific note fields. See private reports `Records/sw-006/runs/followup-91-1795200607/review.md` and `Records/sw-006/runs/versioned-reading-notes-release-plan-1795200696/review.md`.

Root saved the [new-corpus launch workflow](docs/atlas-corpus-workflow.md). It combines a small extraction pilot, an evidence-backed graph and embedding comparison, and held-out browse and agent journeys. The geophysics sample sizes are starting choices. Intake and pilot results remain pending.

## 2026-11-20 — SW-009: Run toward a finished Swampland graph

**Release target.** A reader can start at a broad landmark and take several meaningful steps toward a precise scientific question and its evidence. Alternate qualified paths stay available, and equivalent formulations reach the same destination. A materially different scientific premise has a distinct destination or a visible gap. Existing papers remain discoverable. Include a test where a researcher describes current work in prose, locates a sensible question or region, and sends a link another reader can open. Use both held-out questions and corrected routes to verify the built release.

**Work sequence.** Use the first windows to establish the before state and land the versioned graph builder with replay intact. Use the middle windows to fix a measured set of high-value shallow, missing and misplaced routes across Dark Dimension, Weak Gravity, Distance and vacua, retaining lateral links and primary evidence. Compare every change with the actual menu it replaces, including which papers move behind expanded choices. Use the final windows for independent cross-field and prose-to-location journeys, corrections and release checks. The ten-window horizon is a planning estimate. Evidence and remaining gaps determine readiness.

**Dispatch and constraints.** Root launched Enterprise Opus 5.5 at xhigh on `sw009-depth-baseline` and `sw009-placement-triage`. The saved queue begins with the real versioned build, then source-backed graph repairs, placement refinements and a fresh acceptance review. Previously, Claude proved the two-version plan in a fixture server, while the builder was outside its edit scope. The scheduler now gives a graph writer the derived builder, graph records, agent interface and relevant tests in the isolated checkout. UI and graph edits share one slot, and independent researchers can work in parallel. The native Codex continuation steers based on the work and receipts. Raw launch and provider evidence is in private `Records/sw-006/`. Checkpoints still need a verified candidate before release.
