# Version 3.0 — Assessment alignment and submission checklist

This is an alignment aid, not a mark guarantee. The full original marking brief was not present in the Version 2.5 project ZIP; this map uses the earlier assessment notes (Dataset/questions 15%, Modelling 30%, Code 20%, Report 15%, Reflection 20%). Upload the original brief for a precise item-by-item check.

| Area | Evidence in Version 3.0 | Student tasks / evidence to finalise |
|---|---|---|
| Dataset and questions (15%) | Source/checksum; zero values; missing timestamps; correlation; skew; EDA and data-quality treatment rationale | Confirm official UCI licence/citation; state questions; critically interpret selected charts and findings |
| Modelling (30%) | 3 chronological folds; mean and weekday-hour baselines; linear/Ridge/Poisson/RF/ET/HGB; engineered features; tuning for RF/ET/HGB; CV selection; holdout metrics; residual by hour/month | Explain why holdout cannot select models; discuss fold variability, near-tie selection, overfitting, time growth, wind sensitivity and limitations |
| Code (20%) | Comments; pipelines; vectorised profile baseline; leakage exclusion; deterministic settings; bundled data; notebook outputs; validator | Restart kernel and Run All on own environment; review every output; include exact environment/steps |
| Report (15%) | Updated report scaffold, result summary, figures and tables | Complete report according to original brief: cover, word count, formatting, Harvard references, citations, figure interpretation and clear limitations |
| Reflection (20%) | Reflection prompts preserve actual challenges | Write personal reflection based on genuine experience; attach certification proof only if earned; AI disclosure accurately |

## Version 3.0 enhancements
- Investigated 2,180 zero windspeed values; tested retain vs missing interpretation (retain performed slightly better in sampled CV).
- Treated 22 zero humidity values as suspicious missing and median-imputed in pipeline.
- Identified 165 absent hourly timestamps; did not invent target values.
- Dropped `atemp` due to 0.9877 correlation with `temp`; noted target skew 1.277.
- Added cyclical hour, hour-working-day interaction, squared temperature and elapsed-day trend.
- Three expanding chronological folds on every fourth training observation to reduce compute; tuning uses the same sample/folds.
- Tested 2 settings each for Random Forest, Extra Trees and HistGradientBoosting (6 configurations total), then refit the best settings on full training data. The search remains deliberately bounded.
- Added demand growth and monthly residual bias interpretation; vectorised baseline and code comments.

## Submission checklist
- [ ] Restart kernel and Run All in VS Code on your own computer.
- [ ] Confirm run summary, CV table, holdout metrics and figure inventory agree.
- [ ] Inspect the generated graphs; use a purposeful subset in report and interpret.
- [ ] Verify UCI source and licence; cite dataset and method sources.
- [ ] Complete report, formatting, word count and cover sheet from brief.
- [ ] Write your own critical discussion and personal reflection.
- [ ] Attach genuine certification evidence only; accurate AI-use declaration.
- [ ] Include GitHub/public repo if required.
- [ ] Submit correct notebook, report and ZIP to Moodle.
