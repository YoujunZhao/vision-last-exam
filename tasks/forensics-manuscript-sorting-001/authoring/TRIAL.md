# Local blind pilot

On 29 December 2026, a fresh Codex session ran GPT-6.3 Astra (model ID `gpt-6.3-astra`, reasoning effort `xhigh`). Both the solver thread metadata and its turn record confirm this setting. The solver was given a neutral folder with the 72 anonymized JPEGs and instruction.md, local Python with code execution and image viewing, and a ten-minute budget. It received no prior conversation, authoring notes, GT or reference code. The configured Harbor budget is 7,200 seconds. This shorter run does not establish failure at the full budget.

The solver was instructed to stay in that directory and use no network or search. It reported no network use (web_search = 0). The model trial ran on a shared host without OS-enforced network isolation or a filesystem access audit. The separate engineering runs used Harbor 0.31.0 and Docker.

| Batch | Correct | Misassigned pieces |
| --- | ---: | --- |
| I | 8/12 | X03, X04, X08, X12 |
| II | 10/12 | X03, X07 |
| III | 9/12 | X03, X08, X10 |

The solver used contours, line spacing, paper and ink color. It produced a complete, format-valid, balanced answer. In batch II it exchanged X03 and X07 across two sources. The verifier counted nine wrong assignments and returned reward 0. The [exact submitted values and digests](trial.json) support replay. The recorded answer hash refers to the original byte formatting.

[Controls](ablations.json) used format-valid programmatic guesses with Python random seeds 123 and 729. The prompt-only and metadata-only controls scored 10/36 and 9/36, both reward 0. There are no auxiliary non-image files in the asset folder. The [selection audit](PROVENANCE.md) separately reports why the full score of the author script must be interpreted cautiously.

A JPEG error-level control re-encoded each public image at quality 75, 85 and 95 with 4:4:4 sampling. It concatenated square-root normalized grayscale histograms of absolute RGB differences, scored each source by the Euclidean distance to its nearest reference, and enforced three slots per source. It recovered 6/36 assignments and no complete batch (reward 0).

The scoped validator and strict verifier probes passed. The Harbor oracle computed its answer from the JPEGs and scored 1.0. Nop scored 0.0. Both had zero exceptions. Rebuilding from the original selected data reproduced every input and the GT byte for byte on the authoring host.
