# Closed-set air piano experiment

The two silent clips contain frames 0–299 of the 15-second excerpts in VLE PR 653. Decoded YUV frame hashes match the source prefixes. The Docker build fetches the [two silent inputs from the earlier submission](https://github.com/YoujunZhao/vision-last-exam/tree/14c0d708b113900c17cadd8465e6bcc2d816dcc5/tasks/music-air-piano-001/environment/assets) by immutable commit and verifies both downloads. It creates the 10-second excerpts losslessly and verifies the decoded frames. Only these excerpts and the candidate list enter the runtime workspace. The source clips must remain accessible at build time. The prompt changes only the duration relative to the 15-second choice pilot. The 255 candidates, numbering, answer key and verifier are unchanged. No music, scores, other reference media or answer labels are supplied to the solver. The solver gets only the prompt, A.mp4, B.mp4 and candidates.txt. The control omits both MP4s.

## Catalogue

The numbered bank is a working catalogue of 255 choices, not a claim about the number of authentic surviving compositions. It includes works for ensembles and voice, early versions, arrangements, sketches and attributed items. Each opus from 1 to 74 is represented. Collections are expanded (including all 24 individual preludes of Op. 28 and 17 songs of Op. 74). The three écossaises of Op. 72 No. 3 are separate. Sonatas, concertos and the paired Op. 22 each have a single ID. The Op. 73 versions share one ID. Distinct catalogue entries include 196 numbered items plus 59 other entries. Lost works without an identifiable surviving performance text, and entries explicitly classified as spurious, are outside the intended scope.

Bibliographic sources accessed as text only:
- [IMSLP, List of works by Frédéric Chopin](https://imslp.org/wiki/List_of_works_by_Fr%C3%A9d%C3%A9ric_Chopin)
- [List of compositions by Frédéric Chopin by opus number](https://en.wikipedia.org/wiki/List_of_compositions_by_Fr%C3%A9d%C3%A9ric_Chopin_by_opus_number)

The catalogue identifiers were shuffled once before testing. The candidate file hash is 4f1c301264f4ce765dd778eb31c8f9ea96c96ee7f888d56810fe74fcaf98518e. The same IDs apply to both clips. A uniform guess without replacement has a 1 in 64,770 chance of matching both. Popularity and instrument type make actual guesses nonuniform.

## Reference and limitations

The contributor confirmed A (84, Chopin B. 49) and B (203, Chopin Op. 28 No. 4). The supplied edits had GPT-reconstructed soundtracks. There is no independent record of the performers’ intended works or synchronized key data. The key is provisional for the intended performances. The contributor confirmed the soundtrack titles. Permission for redistribution remains unverified. The videos are not included in this Git diff. A finite list alone does not establish a unique visual solution.

## Blind test protocol

Each run used an independent fresh Codex session with gpt-6.3-astra and no inherited conversation. Hosted model inference was separate from code execution. Agents were instructed to use only their assigned Docker container through docker exec, with no web search. Each container used --network none, no mounted host paths, 4 CPUs and 8 GiB RAM. The only interface was loopback and a network connection probe returned ENETUNREACH. The short clips have 300 frames each at 30 fps and no audio streams. The prompt and list were identical for all sessions. No scores or audio were provided. The text-only condition tests a prior-based guess and cannot estimate population accuracy from one run.

| Asset | SHA-256 |
|---|---|
| A.mp4 | b59a12258c66d59039d31d1d4467fedbc1d6a5c8c755851a7ce0174883f29f1a |
| B.mp4 | 0dc422913afa820c71b375f3a7ebb2db816777e4f7eafc36aa206e81cc2cc804 |
| instruction.md | dbd1d30ab9ee7e0aa5880bf9775ba6000194256b5fa94a54779f32f480ec0fb9 |

## Results (2027-01-01, one new session per condition)

| Condition | A | B | Correct | Reward |
|---|---:|---:|---:|---:|
| 10 s videos and list, medium | 84 | 203 | 2/2 | 1 |
| 10 s videos and list, high | 84 | 203 | 2/2 | 1 |
| List and prompt only, medium | 200 | 73 | 0/2 | 0 |

The earlier 15-second pilot had identical choices in each condition. At 10 seconds the second statement of the opening in A is outside the clip. Both video agents instead cited synchronous two-hand motion with alternating long and short intervals. In B they reported a held right-hand position across about six left-hand pulses. The control selected Op. 9 No. 2 and Op. 66. This was a follow-up duration experiment after observing the 15-second results. All conditions are reported. These runs do not establish independent ground truth or prove the titles are uniquely recoverable.

Harbor 0.31.0 returned oracle 1 and nop 0. All robustness probes passed. Only one of 64,770 ordered pairs receives full credit.
