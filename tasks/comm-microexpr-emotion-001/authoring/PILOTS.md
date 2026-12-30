# Pilot record

## Fixed A–C task

The original Codex session metadata identifies **gpt-6.3-astra**, reasoning effort **medium**, Codex 0.177.4. A fresh agent received the three anonymous MP4s and the emotion-only prompt, with no earlier conversation, source table, examples or feedback. It used local Python and FFmpeg to inspect frames and returned one JSON answer. The packaged prompt adds the Harbor output path. The agent could execute code. Network access and reading other files were forbidden by instruction on a shared host. The recorded tool calls show no web searches or remote retrieval. This was not a network-enforced sandbox. Local offline replay tests the scorer only.

| Clip | Reference | Prediction | Result |
|---|---|---|---|
| A | contempt | happy | miss |
| B | surprise | surprise | correct |
| C | contempt | contempt | correct |

**2/3, reward 0.** The error is between two categories that can share lip-corner movement. The pilot did not explain its error. Run from the task root to reproduce the score with the recorded answer.

```sh
work=$(mktemp -d)
printf '%s\n' '{"A":"happy","B":"surprise","C":"contempt"}' > "$work/answer.json"
python3 -I tests/evaluate.py "$work" "$work"
cat "$work/report.json"
```

## Exploratory results before choosing the final subset

The same model and medium effort were used across the runs below. Each had a separate context and local code access. The two eight-clip runs requested AU sets as well as emotion. This table includes **all eight** emotion outputs, including clips omitted from the final task. Neither run had a perfect emotion score.

| ID | MEVIEW | Gold | Run 1 | Run 2 |
|---|---|---|---|---|
| A | sub14-1 | contempt | happy | contempt |
| B | sub05-2 | surprise | surprise | surprise |
| C | sub02-1 | contempt | contempt | fear |
| D | sub03-1 | surprise | surprise | surprise |
| E | sub07-9 | anger | anger | anger |
| F | sub01-1 | contempt | contempt | contempt |
| G | sub16-2 | happy | happy | happy |
| H | sub06-1 | surprise | surprise | surprise |

Both runs scored 7/8 on categories. Their original joint scores were 4/8 and 6/8, both reward 0. An earlier six-clip category pilot matched sub13-1, sub01-1, sub05-2, sub11-3 and sub06-1 and called sub02-1 anger instead of contempt (5/6). A subsequent A/C-only run returned contempt twice (2/2). B was then added to avoid a constant answer. No A–C-only failure is attributed to those other runs.

Selection followed observation of pilot results, including the errors on A and C. These are descriptive results on selected examples. There was no random holdout or unscreened model evaluation of the entire archive. See [selection history](SELECTION.md).

## AI disclosure

Codex assisted with task design, candidate filtering, crop preparation, code, pilot execution, evidence analysis and PR drafting. All scored labels come from the published records. No independent human solve or new human adjudication is claimed.
