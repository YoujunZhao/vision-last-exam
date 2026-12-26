# Three competition throws

All time offsets refer to the source videos. Frame numbers are zero-based and both endpoints are included. The three files are presented in a nonmonotonic order by distance.

| Question | Frame range | Output | Implement | Attempt | Official mark |
| --- | --- | --- | --- | --- | --- |
| Q1 | 0–251 | 960×720, 252 frames at 50 fps | 800 g | 6 | 72.70 m |
| Q2 | 0–105 | 960×720, 106 frames at 30 fps | 800 g | 1 | 86.34 m |
| Q3 | 75–320 | 1440×1080, 246 frames at 50 fps | 700 g | 6 | 68.23 m |

## Verification

- **Q1** · Wattenscheid, German U23 Championships, 24 July 2022.
  The [DLV video](https://www.leichtathletik.de/aktuelles/videos/videoarchiv/video-detail/detail/22452-maurice-voigt-fuehrt-70-meter-trio-an) opens with five marks for Maurice Voigt. The sixth column is initially blank. At 35.6 s the graphic shows 71.16, 67.65, 72.01, 69.56, 70.97 and **72.70**. Compare bib 500, trial 6 on [page 11 of the results](https://dateien.leichtathletik.de/dateien/22D19000000000001/ac0de1d2-3fae-4424-9098-c2e66d8e3cc9/Ergebnisliste.pdf#page=11).
- **Q2** · Gumi, Asian Championships, 30 May 2025, men's qualification group A.
  [STN LIVE footage posted by Farid Khan](https://x.com/_FaridKhan/status/1928278551981158679/video/1) shows the attempt and its landing. At 21.8 s the board identifies Arshad, PAK, trial 1, bib 514 and **86.34**. This matches Arshad Nadeem's only qualifying attempt on [sheet 402, page 113](https://www.kaaf.or.kr/DATA/schedule/2025/06/FILEs_4/%EC%95%84%EC%8B%9C%EC%95%84%EC%84%A0%EC%88%98%EA%B6%8C%EB%8C%80%ED%9A%8C%20%EA%B2%B0%EA%B3%BC20250613.pdf#page=113) and the [organizer's two-page result](https://www.2025gumi.kr/upload/pdf/opn-javelinthrow-qualification-m-officialresult.pdf?20260515170000=#page=1).
- **Q3** · Rostock, German U18 Championships, 21 July 2023.
  In the [DLV video](https://www.leichtathletik.de/aktuelles/videos/videoarchiv/video-detail/detail/22736-speerwurf-krimi-im-letzten-versuch) Anton Steffen has five attempts recorded before the throw. The graphic at 33 s shows 64.62, 61.48, 63.35, X, 63.11 and **68.23**. Use bib 538, trial 6 on [page 52 of the results](https://dateien.leichtathletik.de/dateien/23D00000000000005/ae8cdb43-7083-43e2-b41f-60db57f1d5ee/Ergebnisliste.pdf#page=52). The archive description labels the event U20. The on-screen U18 label, bib and complete series agree with the official U18 result.

## Build and isolation

The Docker preparation stage needs access to the original media hosts. The URLs, byte counts, SHA-256 digests and cut points are in `environment/assets/sources.json`. A missing or changed source fails the build. Only the three processed MP4 files reach the final workspace.

`tracks.json` contains manual landmarks used by `masks.py`. For Q1 and Q3 the triples represent frame number and head coordinates on a 320×180 preview. Q2 uses a cropped preview scaled to 75%, with separate tracks for the head and bibs. Q2 retains the yellow shaft through a colour mask before grayscale encoding. Every clip loses its audio, ancillary streams and source tags. The build checks frame counts, resolution, cadence, stream type and metadata with ffprobe. Encoder versions may change the final MP4 bytes.

Apply VLE's network isolation at evaluation time. Keep the build context, sources, documentation, tests and solution outside the solver's filesystem. The `public_broadcast_exception` accounts for bystanders and residual venue cues. See [NOTICE](../NOTICE) before building or distributing any derived media.

## Accuracy and limits

Each target is a measured result for a specific attempt. A single uncalibrated view ending near release does not uniquely determine the landing point. Wind, aerodynamic forces and the short observation window introduce uncertainty. Q2 starts partway through the approach. A foreground official briefly occludes Q3. The final included frames were selected visually, with roughly one frame of timing uncertainty.

The inclusive 2 m allowance was chosen before the individual pilots. Its physical attainability still needs independent validation. The three acceptable intervals do not overlap. A common constant cannot pass all three. For illustration, three independent continuous uniform guesses from 50 to 90 m pass with probability (4/40)³ = 0.1%. That calculation depends on the chosen prior. All three selected marks happen to be the best marks of their respective rounds, so event recognition or memorization remains a possible shortcut. The oracle reproduces the verified labels to test the evaluation pipeline. It makes no claim of an exact inverse-physics solution.
