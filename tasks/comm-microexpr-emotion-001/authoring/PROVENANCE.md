# Source and selection

Petr Husák, Jan Čech and Jiří Matas, [MEVIEW](https://cmp.felk.cvut.cz/~cechj/ME/). See the [corrected spreadsheet](https://cmp.felk.cvut.cz/~cechj/ME/MEVIEW_v2.xlsx) and the [event codes](https://cmp.felk.cvut.cz/~cechj/ME/show_videos/index.html).

| File | Source | FINAL frames | Decoded frames | Resolution |
|---|---|---|---|---|
| A.mp4 | sub14-1 | 31–48 | 27 | 320×320 |
| B.mp4 | sub05-2 | 70–82 | 21 | 606×606 |
| C.mp4 | sub02-1 | 87–98 | 21 | 516×516 |

These are 30 fps silent crops with short margins. The target is the published event category. No person identification or inference about private mental state is required. The evaluation container has no gallery, source names or workbook.

## Annotation basis

Husák, Čech and Matas describe their procedure in [§4.1, PDF page 6](https://cmp.felk.cvut.cz/ftp/articles/cech/Husak-CVWW-2017.pdf#page=6). An annotator who had taken an online Ekman course searched poker and interview footage manually, examined candidate events and recorded temporal boundaries, FACS codes and expression types. The authors do not report independent category agreement, a consensus vote or a second adjudication of these three labels. Their spotting evaluation measures detection, not category validity.

Read worksheet 1 columns A–B for subject/event, N–O for FINAL timing and T for Emotion. A, B and C are Excel rows 17, 6 and 4. Worksheet 2 rows 19, 6 and 4 match on subject, event, interval and label. The authors’ [gallery](https://cmp.felk.cvut.cz/~cechj/ME/show_videos/index.html) also records the same values. These checks verify transcription of a single published record. Counting the two sheets as two independent raters would overstate the evidence.

Across **all 20 first-sheet events**, the gallery code R12 occurs three times, always with contempt. Both A and C thus have two matching events outside their own subject. Code 1,2 occurs six times, always with surprise, leaving five other events for B. The five unsided 12 entries are all happy. These are descriptive counts using the authors’ codes. A counterexample to generalizing the rule is sub14-2, labeled happy despite L12. The association depends on the exact code. Head rotation, camera angle and absence of side information make a direct visual interpretation less certain.

## Reproducible visual evidence

Run `python3 authoring/inspect_motion.py` from the task directory. The script reads only the three MP4s. Frames below are zero-based in the submitted clips. The regions were chosen retrospectively. The measurements check the visual premise and are not a blind classifier.

- **A and C.** Compare frames 0–3 with 8–13. Follow both mouth corners and the lip center by pyramidal Lucas–Kanade tracking. Project corner displacement relative to the center onto the upward normal of the eye line to reduce translation and roll. Measure the change in height at image right minus image left. In A the gap is +0.90 px with a 15 px window, in C +3.82 px with a 27 px window. Across the three tested window sizes the sign is stable (+0.59 to +0.90 px in A and +1.57 to +4.71 px in C). A is particularly subtle. C includes head rotation. These image coordinates do not assign an anatomical side.
- **B.** Inspect the eyebrow lift and horizontal creases at frames 8–10 against frames 0–3 and 12–14. In the forehead rectangle x=[205,290), y=[175,245), the mean absolute gray-level difference between rows six pixels apart goes from 2.81 to 9.29 and back to 2.73. Inspect before the later large head movement. This transient provides a check against inferring surprise from a single resting frame.

Values were reproduced offline with OpenCV 5.1.0 and NumPy 2.6.0. There is exactly one recorded answer per event, scored by exact string match. These measurements support the distinction between a transient brow lift and asymmetric mouth motion. They do not prove that a viewer must distinguish contempt from every smile without the annotation context. The oracle replays the key.

See [all candidate decisions](SELECTION.md) and [earlier runs](PILOTS.md). To audit the workbook, install openpyxl and run `python3 authoring/verify_records.py /path/to/me-cuts.zip /path/to/MEVIEW_v2.xlsx`. Gallery codes are transcribed in the selection table. The script checks archive membership, workbook labels, selected intervals and other-subject counts. See NOTICE for the [original broadcasts](https://cmp.felk.cvut.cz/~cechj/ME/links.txt).

## Local reproduction

Use the authors' [me-cuts.zip](https://cmp.felk.cvut.cz/~cechj/ME/me-cuts.zip). From the task directory, with `imageio-ffmpeg==0.6.0`, run

```sh
python3 authoring/prepare.py /path/to/me-cuts.zip /path/to/empty-directory
```

The reference build used the bundled macOS arm64 FFmpeg 7.1. Other encoders may produce different bytes. The script verifies SHA-256 for the archive and each output against the original pilot files.
