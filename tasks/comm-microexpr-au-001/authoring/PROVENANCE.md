# Source and selection

Petr Husák, Jan Čech and Jiří Matas, [MEVIEW](https://cmp.felk.cvut.cz/~cechj/ME/). See the [corrected spreadsheet](https://cmp.felk.cvut.cz/~cechj/ME/MEVIEW_v2.xlsx) and the [event codes](https://cmp.felk.cvut.cz/~cechj/ME/show_videos/index.html).

| File | Source | FINAL frames | Decoded frames | Resolution |
|---|---|---|---|---|
| F.mp4 | sub01-1 | 48–61 | 23 | 520×520 |
| G.mp4 | sub16-2 | 43–59 | 24 | 500×500 |
| H.mp4 | sub06-1 | 15–26 | 21 | 552×552 |

The supplied videos are silent face crops at source frame rate. Each crop preserves one annotated interval with a short margin. The face is necessary to compare brow and lip motion. The spreadsheet and gallery are excluded from the solver environment. Each participant appears once across the two proposed tasks. The final subsets were selected after exploratory pilots, so these observations do not estimate performance on unseen events.

The key uses the gallery AU numbers for events matching the FINAL intervals. Drop side prefixes and compare sets without intensity or ordering. For H, the second worksheet also records an earlier movement at frames 4–7. It is outside this crop.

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
