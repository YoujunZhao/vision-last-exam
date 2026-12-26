# Preliminary offline trials

The three source attempts were tested separately before packaging. Each fresh Codex CLI 0.166.0 process requested `gpt-6.3-astra` at high effort and saw a single masked, silent `input.mp4`. The common prompt asked for the official distance of this specific attempt, using only the clip and local computation, with a single numeric `distance_m` in `answer.json`. It disclosed the inclusive 2.00 m tolerance. No attempt metadata, equipment mass, raw video or ground truth was supplied.

| Question | Estimate (m) | Absolute error (m) | Within 2 m | Time |
| --- | ---: | ---: | --- | ---: |
| Q1 | 73.80 | 1.10 | Yes | 13 min 39 s |
| Q2 | 60.80 | 25.54 | No | 9 min 43 s |
| Q3 | 57.80 | 10.43 | No | 18 min 10 s |

All three submitted within the 90-minute individual limit. The local macOS command sandbox blocked network and cross-task reads. Web search was disabled. The inference client retried connections and reported fallback model metadata. There was no recorded change to the requested model. No personal logs or session identifiers are included.

The combined task uses a single two-hour budget and a three-key answer. Replaying these three estimates yields reward 0. These estimates come from separate sessions. No independent human solve is claimed. These trials do not establish a unique physical reconstruction or calibrate the tolerance.

## Combined video pilot

GPT-6.1 Sol High received the three masked files together in a clean working directory. It used the combined instruction with relative paths and the same local-only restrictions, with a shared 7200 s limit. The model extracted contact sheets and release frames with OpenCV. Its valid answer arrived after 152 s. The submitted verifier returned reward 0.

| Question | Estimate (m) | Absolute error (m) | Within 2 m |
| --- | ---: | ---: | --- |
| Q1 | 79.80 | 7.10 | No |
| Q2 | 77.50 | 8.84 | No |
| Q3 | 84.80 | 16.57 | No |

These local CLI runs provide preliminary difficulty evidence. They do not distinguish limits of visual reasoning from ambiguity in the observations. No official leaderboard run is claimed.

## Text-only control

A separate GPT-6.1 Sol High session received the combined instruction with local relative paths and a note to make best guesses without any videos. It chose 83 m for each question. The submitted verifier gave this control zero out of three and reward 0.

## Reproducing the checks

From the repository root, with the pinned Harbor version and Docker available, run the following checks.

```sh
task=tasks/sport-javelin-distance-001
python3 scripts/validate_tasks.py "$task"
python3 "$task/authoring/test_verifier.py"
harbor run -p "$task" --agent oracle --env docker
harbor run -p "$task" --agent nop --env docker
```

Expected rewards are 1 for oracle and 0 for nop. The seven verifier tests cover both inclusive endpoints, just-outside decimals, malformed files, duplicates, wrong keys, invalid types, pilot replay and question order.
