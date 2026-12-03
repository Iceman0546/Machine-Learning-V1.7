# Version 3.0 — verified run results

This file is generated/updated for the Version 3.0 project snapshot. Do not mix it with Version 2.0 or 2.5 values. Run the notebook in your own environment before submission and update the report from that run.

## Dataset and split
- Dataset: UCI hourly Bike Sharing, 17,379 rows × 17 columns.
- Train: 13,891 rows, 2011-01-01 to 2012-08-06.
- Holdout: 3,488 rows, 2012-08-07 to 2012-12-31.
- CV: three chronological folds on every fourth training observation; tuning uses same sample/folds; final fit and holdout predictions use all rows.

## Model selected by CV
- **Tuned HistGradientBoosting**
- CV MAE: **56.8063**
- Holdout MAE: **51.2863**
- Holdout RMSE: **76.5580**
- Holdout R²: **0.87944**

CV score for Tuned Random Forest: 56.8124 (difference from winner is 0.0061, effectively a near-tie relative to fold variability). Model selection strictly follows the lowest CV MAE rule.

## Holdout metrics (all reported; not used for selection)

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Dummy mean | 174.97 | 232.56 | -0.112 |
| Linear Regression | 98.99 | 133.94 | 0.631 |
| Ridge | 99.04 | 133.98 | 0.631 |
| Poisson Regression | 77.39 | 111.54 | 0.744 |
| Random Forest | 44.32 | 71.35 | 0.895 |
| Extra Trees | 45.04 | 70.34 | 0.898 |
| HistGradientBoosting | 54.88 | 80.81 | 0.866 |
| Weekday-hour seasonal profile | 100.50 | 143.70 | 0.575 |
| Tuned Random Forest | 44.32 | 71.35 | 0.895 |
| Tuned Extra Trees | 45.04 | 70.34 | 0.898 |
| Tuned HistGradientBoosting | 51.29 | 76.56 | 0.879 |

## Data-quality findings
- Wind speed zero: 2,180. Retain-zero sensitivity CV MAE 64.164 vs zero-to-missing 65.034 (on the CV sample); small difference, so zero remains a possible calm-weather value.
- Humidity zero: 22, treated as suspicious missing.
- Missing hourly timestamps: 165; no target rows imputed.
- temp/atemp correlation: 0.9877; `atemp` dropped.
- Target skew: 1.277.

## Tuning tested
- RF: 2 settings (max depth 10 vs unlimited). Selected unlimited depth, 25 estimators, min leaf 2, max features 0.8.
- Extra Trees: 2 settings (max depth unlimited vs 20); selected unlimited depth, 25 estimators, min leaf 2, max features 0.8.
- HGB: 2 settings (learning rate 0.05 vs 0.1); selected 0.1, 50 iterations, 15 leaves, L2=1.0.

## Diagnostics
- Train mean rentals: 174.62; holdout mean: 248.56.
- Selected model train R² 0.936 vs holdout R² 0.879; consistent with some generalisation gap.
- Holdout mean residual by month (actual−predicted): Sep +28.91; Oct +28.87; Nov −4.29; Dec −32.93. Positive means underprediction.
- Feature permutation importance was measured on half of the holdout with three repeats for computational efficiency; it is a diagnostic, not causal.
- Selected tree model's elapsed-day trend feature did not show useful permutation importance; do not claim it fixes extrapolation.
