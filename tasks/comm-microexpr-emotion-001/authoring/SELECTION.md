# Selection history

The [archive](https://cmp.felk.cvut.cz/~cechj/ME/me-cuts.zip) contains 40 MP4s. We used the first worksheet of [MEVIEW_v2.xlsx](https://cmp.felk.cvut.cz/~cechj/ME/MEVIEW_v2.xlsx) as the event index. It lists 20 events. The other 20 files have no row in that sheet and were outside the candidate set. The paper describes an earlier 31-video collection. We use the released archive and corrected index counts separately.

This is a retrospective inventory. During exploration we inspected crops and tried separate six-clip AU and category tasks. The subsequent joint task kept one event per person, with a single label, matching time spans across sheets, no notes, usable margins and visible motion regions. The following table records the complete first sheet and the exclusions from that **eight-clip** pool. The exploratory six-clip pilots predated those criteria.

| MEVIEW | Gallery AU | Emotion field | Joint pool or exclusion |
|---|---|---|---|
| sub01-1 | L12 | contempt | F |
| sub02-1 | R12 | contempt | C |
| sub03-1 | 1,2 | surprise | D |
| sub05-2 | 1,2 | surprise | B |
| sub06-1 | 1,2 | surprise | H, matching interval 15–26 |
| sub07-5 | R12 | contempt | Ends at last frame, no trailing reference |
| sub07-9 | 4 | anger | E |
| sub07-10 | 24 | fear | Macro-expression note and missing second interval |
| sub08-1 | R10 | contempt/disgust | Multiple labels |
| sub09-2 | L12 | contempt | Movement note and unequal intervals |
| sub10-1 | 1,2 | surprise | Sunglasses obscure the eye reference |
| sub11-3 | 12 | happy | Onset 51 vs 52 |
| sub11-5 | 12 | happy | Duration caveat in note |
| sub13-1 | 12 | happy | Missing second interval |
| sub14-1 | R12 | contempt | A |
| sub14-2 | L12 | happy | Same person as A, retained the first event. Secondary description reports inward motion |
| sub15-1 | 1,2 | surprise | Offset 44 vs 41 |
| sub15-2 | 1,2 | surprise | Onset 123 vs 124 |
| sub16-2 | 12 | happy | G |
| sub16-3 | 12 | happy | Starts at frame 1, no leading reference |

The eight source pairs, ordered by subject and shuffled with Python `random.Random(84312).shuffle`, became A–H. The seed assigned IDs only. After reviewing both joint runs we tried A and C together, then included B to provide a different class. This was a human choice made after seeing errors, not a preregistered sample. We cannot rule out selection bias. [All eight predictions per run](PILOTS.md) are included for context.

The companion [AU task](https://github.com/vision-last-exam/vision-last-exam/pull/655) uses subjects 01, 16 and 06, compared with 14, 05 and 02 here. Both tasks include footage from the Barcelona broadcast, with distinct subjects and source events. This task scores single category labels. The other scores complete unordered sets of facial actions.
