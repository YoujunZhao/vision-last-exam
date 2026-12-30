# Source and selection

Petr Husák, Jan Čech and Jiří Matas, [MEVIEW](https://cmp.felk.cvut.cz/~cechj/ME/). See the [corrected spreadsheet](https://cmp.felk.cvut.cz/~cechj/ME/MEVIEW_v2.xlsx) and the [event codes](https://cmp.felk.cvut.cz/~cechj/ME/show_videos/index.html).

| File | Source | FINAL frames | Decoded frames | Resolution |
|---|---|---|---|---|
| A.mp4 | sub14-1 | 31–48 | 27 | 320×320 |
| B.mp4 | sub05-2 | 70–82 | 21 | 606×606 |
| C.mp4 | sub02-1 | 87–98 | 21 | 516×516 |

The supplied videos are silent face crops at source frame rate. Each crop preserves one annotated interval with a short margin. The face is necessary to compare brow and lip motion. The spreadsheet and gallery are excluded from the solver environment. Each participant appears once across the two proposed tasks. The final subsets were selected after exploratory pilots, so these observations do not estimate performance on unseen events.

The key uses the Emotion column for the matching event in the first worksheet. Both worksheets and the gallery agree on these labels. A label is an annotation and cannot establish a private emotional state. The distinction between asymmetric smiling and the study’s contempt label may remain ambiguous.

The oracle replays the key. Redistribution permission is unconfirmed. Do not publish these video files without rights review.

## Local reproduction

The video files are excluded from this draft. Use a locally authorized copy of
[me-cuts.zip](https://cmp.felk.cvut.cz/~cechj/ME/me-cuts.zip) from the authors.
From the task directory, in a Python environment with `imageio-ffmpeg==0.6.0`, run

```sh
python3 authoring/prepare.py /path/to/me-cuts.zip environment/assets
```

The script reads only the selected MP4 entries. The reference platform used
the macOS arm64 FFmpeg 7.1 binary bundled with imageio-ffmpeg. Other builds
may encode different bytes. The script checks the archive and all output
hashes against the local pilot before reporting success. Keep the output
local until redistribution is cleared. Building the image requires these files.
