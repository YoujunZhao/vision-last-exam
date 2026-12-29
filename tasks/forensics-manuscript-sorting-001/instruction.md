# Return loose fragments to the right scan

An archive has lost the scan identifiers for 36 fragments. Sort them using the reference fragments from the same scans. The three batches are independent. Within a batch all four scans belong to one writing hand or manuscript sequence, so recognizing the hand alone cannot identify the scan.

Each batch (`I`, `II`, `III`) has 24 JPEG files in `/workspace/`. For example, in batch `I`:

* `I_A1.jpg`, `I_A2.jpg`, `I_A3.jpg` are known to come from scan A. There are analogous triples for B, C and D.
* `I_X01.jpg` through `I_X12.jpg` are unassigned. Exactly three belong to each scan. Letters are local to a batch.

These fragments were digitally cut from real manuscript scans. Black around the surviving paper is empty space. Some intervening material is missing, so two related boundaries need not touch or match exactly. Some pieces may have small independent changes of orientation, magnification or brightness. Files need not cover a full page. A scan, even if it includes a spread, is one source. There is no requirement to read the text, place fragments at exact coordinates, or put the scans in chronological order.

For each batch, give a string of 12 uppercase letters from A through D. The first letter is the source of X01, the second of X02, and so on through X12. Use each letter exactly three times in each string.

Work offline. Write one UTF-8 JSON object to `/workspace/answer.json` (at most 16,384 bytes) with exactly the following keys once each. Replace each placeholder with the corresponding string.

```json
{
  "I": "<sources in numeric order>",
  "II": "<sources in numeric order>",
  "III": "<sources in numeric order>"
}
```

All 36 assignments must be correct for reward 1. Values are compared literally, without spaces or punctuation. Anything else, including missing, extra, duplicate or malformed fields, scores 0.
