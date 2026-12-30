# Source and selection

Petr Husák, Jan Čech and Jiří Matas, [MEVIEW](https://cmp.felk.cvut.cz/~cechj/ME/). See the [corrected spreadsheet](https://cmp.felk.cvut.cz/~cechj/ME/MEVIEW_v2.xlsx) and the [event codes](https://cmp.felk.cvut.cz/~cechj/ME/show_videos/index.html).

| File | Source | FINAL frames | Decoded frames | Resolution |
|---|---|---|---|---|
| A.mp4 | sub14-1 | 31–48 | 27 | 320×320 |
| B.mp4 | sub05-2 | 70–82 | 21 | 606×606 |
| C.mp4 | sub02-1 | 87–98 | 21 | 516×516 |

The supplied videos are silent face crops at source frame rate. Each crop preserves one annotated interval with a short margin. The face is necessary to compare brow and lip motion. The spreadsheet and gallery are excluded from the solver environment. Each participant appears once across the two proposed tasks. The final subsets were selected after exploratory pilots, so these observations do not estimate performance on unseen events.

The key uses the Emotion column for the matching event in the first worksheet. Both worksheets and the gallery agree on these labels. A label is an annotation and cannot establish a private emotional state. The distinction between asymmetric smiling and the study’s contempt label may remain ambiguous.

The oracle replays the key. The source identifiers follow the [MEVIEW source index](https://cmp.felk.cvut.cz/~cechj/ME/links.txt) and the VideoFile column. See NOTICE for individual sources.

## Local reproduction

Use the authors' [me-cuts.zip](https://cmp.felk.cvut.cz/~cechj/ME/me-cuts.zip). From the task directory, with `imageio-ffmpeg==0.6.0`, run

```sh
python3 authoring/prepare.py /path/to/me-cuts.zip /path/to/empty-directory
```

The reference build used the bundled macOS arm64 FFmpeg 7.1. Other encoders may produce different bytes. The script verifies SHA-256 for the archive and each output against the original pilot files.
