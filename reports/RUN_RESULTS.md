# Verified Project 2.0 run results

Generated from the included hourly dataset by executing all notebook code cells in order. Re-run locally to regenerate.

- Rows: 17,379
- Training rows: 13,903
- Test rows: 3,476
- Train start: 2011-01-01
- Test period: 2012-08-07 to 2012-12-31
- Final candidate: Tuned Random Forest
- Test MAE: 57.32 rentals
- Test RMSE: 85.96 rentals
- Test R²: 0.848
- Best CV MAE: 68.13 rentals
- Selected parameters: `{'model__max_depth': None, 'model__max_features': 0.8, 'model__min_samples_leaf': 2, 'model__n_estimators': 60}`

**Interpretation caveat:** initial RF and tuned RF test MAE are very close; RMSE is effectively unchanged. Tuning should be described as a small improvement in MAE, not a dramatic improvement. Category 4 weather has only three observations; avoid drawing strong conclusions from its plot.
