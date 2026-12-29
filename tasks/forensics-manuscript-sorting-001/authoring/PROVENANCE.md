# What the two experiments establish

## Published result

The [ICFHR 2020 HisFragIR20 organizers](https://lme.tf.fau.de/competitions/hisfragir20-icfhr-2020-competition-on-image-retrieval-for-historical-handwritten-fragments/) evaluated retrieval. Given one fragment, systems ranked the rest of a 20,019-fragment test set. Task 2 rewarded retrieval from the same scan. It was separate from the same-writer task.

Abderrazak Chahi, Youssef El Merabet, Yassine Ruichek and Raja Touahni of Université de Technologie de Belfort-Montbéliard submitted the Belfort methods. Their TwoPath model trained with writer labels had the best **same-image** mAP (22.6%) and rank-one accuracy (36.4%) in [Table I(b)](https://arxiv.org/pdf/2010.10197#page=5). The [team and method](https://arxiv.org/pdf/2010.10197#page=4) are described in Section III.C. These scores concern the original retrieval task. We have no evidence that the team or an independent human solved the specific 36 assignments here.

## This instance

[HisFrag20](https://zenodo.org/records/3893807) provides digital cuts of real historical scans. The organizer generated the margins, gaps and small geometric and photometric perturbations. There was no physical shredding. This task fixes the writing hand or manuscript sequence within each batch and gives three exemplars per source. It asks for exact scan membership of 12 loose fragments per batch, without transcribing the text or requesting a reconstructed page.

The archive names files WID_PID_FID.jpg. A source is the WID and PID pair. A scan can include a spread. Batches I, II and III use WIDs 40, 175 and 23. [The manifest](manifest.json) maps anonymous files to source names and SHA-256 digests. Source membership determines all answers, independently of the scores used to select examples. The verifier compares the three complete strings. For a uniform balanced guess, each batch has 12!/(3!)^4 = 369,600 possibilities.

## How the selection affects the result

During authoring we used true scan IDs and a geometric contact score to select both exemplars and queries. For a candidate set of four sources we sampled 8,000 sets of three exemplars per source. We ranked unassigned fragments by how much better their known scan scored than its strongest rival, combining the mean and weakest scale. We kept three high-margin queries per source and favored sets with a large minimum margin. Letters and query order were then independently shuffled. This conditions the exercise on a method derived from the reference solver.

The [selection audit](selection.json) compares the frozen task with 100 draws from the same 12 scans. Each draw picks six fragments per source uniformly without replacement, allocates three as exemplars and three as queries, then shuffles the queries. Scores never enter these draws. The scans themselves remain fixed, so the draws are neither independent new manuscripts nor a held-out benchmark. Resampling does not undo the original selection.

| Evaluation | Correct assignments | Complete successes |
| --- | ---: | ---: |
| Frozen task, author code with capacities | 36/36 | 1/1 |
| Frozen task, best scan per query without capacities | 36/36 | 1/1 |
| Resampled tasks, same code with capacities | mean 12.44/36, range 7–20 | 0/100 |
| Frozen task, independent [model pilot](TRIAL.md) | 27/36 | 0/1 |

In particular, the capacity constraint never changes the highest-scoring label on the frozen inputs. A silhouette-only solution suffices. These findings raise a substantive [VLE §2.1(5)](https://github.com/vision-last-exam/vision-last-exam/blob/46d6717d0cfb0d6d7089e7baa4f2185b3aa4d8f1/docs/TASK_DESIGN_zh.md#L48-L51) question about conventional vision pipelines and score-conditioned selection.

## Reproducible checks

Run from the task root with Python 3.12, NumPy 2.5.4, SciPy 1.18.1 and Pillow 10.4.0.

1. Check the submitted inputs with `shasum -a 256 -c authoring/inputs.sha256`.
2. Run `python -B solution/recover.py environment/assets`. The reference uses only the public JPEGs. Pool the paper masks, expand soft margins into missing material and score translations by contact minus overlap. Take the strongest exemplar of each source at each scale, average normalized scores, then maximize the total with three slots per source. Excluding each assigned label in turn lowers the best total by at least 0.256, 0.194 and 0.272 in the three batches (rounded). This establishes a unique optimum under the stated objective. It does not guarantee recovery on unseen scans.
3. The three scale pairs (10,63), (16,90) and (18,135) individually recover all 36 IDs. A second check using (11,74), (14,100) and (19,125) also recovered all 36. A balanced nearest-anchor RGB quantile control gave 13/36.
4. Extract the JPEGs from the original hisfrag20_test.zip to DATA_DIR. Run `python -B authoring/check_selection.py DATA_DIR` for the per-seed results. It caches pairwise geometry within each batch and normalizes scores separately for every draw.
5. In a clean copy run `python authoring/prepare.py DATA_DIR .`. This replays the fixed manifest rather than searching for examples again. The script verifies all 72 digests, re-encodes metadata-free RGB JPEGs at quality 97 without chroma subsampling, then derives the three strings from the IDs. Exact JPEG hashes require the same libjpeg build.

Only the JPEGs enter the container at solve time. The manifest, verifier and reference code are withheld. See [NOTICE](../NOTICE) for CC BY 4.0 attribution.
