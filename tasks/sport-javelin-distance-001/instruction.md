Each silent video shows one valid men's javelin throw in competition. It includes part of the approach and ends around release, before the landing is visible. Estimate the official distance in metres for the specific attempt shown in each clip. Use the original time base of each video. The clips come from different competitions and have different camera views. Some identifying details have been blurred.

1. **Q1** — How far did the javelin travel in `/workspace/q1.mp4`?
2. **Q2** — How far did the javelin travel in `/workspace/q2.mp4`?
3. **Q3** — How far did the javelin travel in `/workspace/q3.mp4`?

Use only the three videos and offline computation. The target is the official mark for each attempt, measured along the ground under javelin competition rules. Do not substitute the athlete's best result from another attempt.

Write one regular UTF-8 JSON file to `/workspace/answer.json` (at most 4096 bytes) with the following schema.

```json
{
  "q1_m": <number>,
  "q2_m": <number>,
  "q3_m": <number>
}
```

Include exactly these three keys, each once. Each value must be a finite, nonnegative JSON number in metres. Use no unit strings.

The score is 1 only if the absolute error on **each** question is at most **2.00 m**, inclusive. Errors are compared before rounding. Any other submission scores 0.
