# Version 4.0 changes I made

## Changes based on requested assessment alignment and supervisor feedback
- Rebuilt the notebook as a clearly annotated **model-development artefact**, not a final report.
- Added research questions and workflow overview; dataset/task/leakage explanation.
- Added short-to-medium interpretation text above code/plots across the EDA.
- Added explicit method rationale and comparative strengths/limitations for all baseline and model families.
- Explained the chronological holdout, leakage-safe pipelines, metrics, CV and tuning process.
- Added a model-selection explanation and holdout comparison interpretation; clarified holdout is not used to select.
- Added separate holdout RMSE and R² charts (29 figures total).
- Expanded bounded tuning to four configurations each for Random Forest, Extra Trees and HistGradientBoosting (12 settings total).
- Fixed the seasonal baseline CV index alignment: fold frames use `iloc[::4]`, matching the sampled CV feature/target arrays.
- Updated code comments to say every-fourth-row sampling.
- Executed the complete notebook: 37/37 code cells, no errors; outputs, figures and CSVs regenerated.
- Updated README, assessment alignment, run results and report scaffold to current 4.0 results; removed conflicting Version 3 results.
