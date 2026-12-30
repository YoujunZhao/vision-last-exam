# Air piano opening pilot

Local evaluation only. Neither the source videos nor a redistribution grant are included in the provenance record. No public release is authorized by this pilot.

## Scope and inputs

Use the two supplied files in the order below with `bash authoring/build.sh pathA pathB` from this folder's parent. Set FFMPEG to the path of FFmpeg 7.1 if needed. Both outputs are cropped, rescaled, video-only, 30 fps, 450 frames starting at t=0, with source tags removed. A is 666×550 and B is 576×720. This duration was chosen to approximate the median of the twelve music video tasks at upstream 4bdf83b (14.6515 s). No segments were dropped based on correctness.

| Source | Original file SHA-256 |
|---|---|
| Desk mat (A) | f05cc15cef4a2aa583193961da448fd55ab968402fcd94caf89bd93da0fd7a84 |
| Blanket (B) | 94fd3273d19cb2501584abbb53fdc93dc3cc25e6152e451aef4b53c767ff475a |

## What can be inferred

Track each hand independently, measure downstroke intervals and compare repeated shapes. In A, the first chord gesture around 2.6 s returns near 11.1 s after a pronounced lift. In B, the lower hand repeats chord shapes at a much higher rate while the upper hand holds a position across multiple pulses. These observations constrain rhythm and texture but neither clip fixes an absolute pitch origin or proves a unique work identity.

## Source of the work titles

On 2026-12-31, after the pilot, the person who supplied the videos confirmed both proposed titles by listening to the supplied edits. The answer key was unchanged.

| Clip | Work heard in the supplied soundtrack |
|---|---|
| A | Frédéric Chopin, Nocturne No. 20 in C-sharp minor, B. 49 |
| B | Frédéric Chopin, Prelude in E minor, Op. 28 No. 4 |

The supplier reports that GPT-6.3 reconstructed both soundtracks. Listening verifies the music in each edit only. The performers' intended pieces remain unverified, and the recordings provide no physical key measurements. The pilot asks about the mimed works, so the edited soundtrack titles serve as provisional references for that question. The evaluator accepts common English forms and may miss unusual catalogue spellings.

## Evaluation protocol

Each blind run used a fresh gpt-6.3-astra (high) session, with model inference through Codex and no web search. Code ran in a separate Docker container with network mode none, no host mounts, Python, OpenCV, NumPy, SciPy and FFmpeg. Only the prompt and the two anonymized clips entered the short solver's workspace. The prompt-only control received no media. There are no sidecars. The Harbor oracle replays the provisional answer and is a verifier check only.

## Pilot results

| Observation | A | B | Correct vs provisional key |
|---|---|---|---|
| Opening, 15 seconds each | Chopin Nocturne No. 20, B.49 | Chopin Nocturne Op. 9 No. 1 | 1/2 |
| Prompt only, also the zero-sidecar condition | Beethoven Für Elise | Mozart Rondo alla Turca | 0/2 |
| Separate exploratory long view, 63.6 s and 77 s | Chopin B.49 | Chopin Prelude Op. 28 No. 4 | 2/2 |

The opening solver used the repeat around 11 s in A, but misread the accompaniment in B. An initial parser rejected three consistent designations together in A. It was fixed to allow combinations of nonrepeated consistent labels, and the saved answer was rescored without a rerun or a key change. The exact task reward remained 0. The comparison is exploratory, with one independent run per condition and different prompt wording for the long run.
