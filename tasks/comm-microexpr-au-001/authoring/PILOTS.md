# Pilot record

Independent Codex agents received the task instructions and anonymized clips. Local frame inspection was allowed. They were instructed to avoid other files and network access on a shared host. Model version and reasoning effort were not recorded in the saved answers. No independent network audit was performed.

The final clips were chosen after exploratory runs. The packaged prompt adds the Harbor answer path. Replaying predictions below checks scoring only.

## Five-clip AU pilot, restricted to F–H

The full D–H run scored 4/5. D and E were correct and are excluded from this task. The F–H result is a retrospective subset of that run.

| Clip | Reference | Prediction |
|---|---|---|
| F | ["AU12"] | ["AU12"] |
| G | ["AU12"] | ["AU12"] |
| H | ["AU1", "AU2"] | ["AU2"] |

Exact matches 2/3. Reward 0.

## Three-clip pilot

| Clip | Reference | Prediction |
|---|---|---|
| F | ["AU12"] | ["AU12"] |
| G | ["AU12"] | ["AU12"] |
| H | ["AU1", "AU2"] | ["AU1", "AU2"] |

Exact matches 3/3. Reward 1.
