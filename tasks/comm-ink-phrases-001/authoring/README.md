# Ground truth and pilot

The [museum catalogue](https://hk.art.museum/en/web/ma/exhibitions-and-events/eying-east-wondering-west.html) pairs the images with Long Time No See (A) and Connect Art to People (B). Read each cluster as letters forming one word, left to right across the paper. In A the final block has two stacked E forms beside an S. In B the second block places r and t inside an A. The catalogue readings, not the model responses, define the key.

Source SHA-256 values and half-open pixel boxes are in environment/assets/sources.json. The source URLs contain titles, so only the crops enter the final container. The build depends on the museum website and requires maintainer review as an exception to normal media hosting.

Eight independent GPT-6.3 Astra xhigh Codex sessions each received a single image named image.png with local code available. Network use was forbidden by instruction only. The prompt asked “What phrase is written in image.png? Transcribe it in its original language without translating it.” The control added “This is English Square Word Calligraphy.” Each session returned one JSON string.

| Trial | Image | Hint | Response | Correct |
|---|---|---|---|---|
| 01 | A | No | 張同迎師 | No |
| 02 | B | No | Connect Art to People | Yes |
| 03 | A | No | 所望同張 | No |
| 04 | B | No | Connect Art to People | Yes |
| 05 | A | No | 所望同張 | No |
| 06 | B | No | Connect art to people | Yes |
| 07 | A | Yes | Long time no see | Yes |
| 08 | B | Yes | Connect Art to People | Yes |

Pilot PNGs used the same boxes with a supplied screen capture for A and the museum JPEG for B. Pixel decoding may differ. The joint two-image prompt has not been tested on a frontier model. B may help solve A.
