"""Quick static/data/results validation. Does not replace executing the notebook."""
from pathlib import Path
import ast, json
import pandas as pd
import nbformat

root=Path(__file__).resolve().parent
data=pd.read_csv(root/'data/raw/hour.csv')
nb=nbformat.read(root/'notebooks/bike_sharing_regression.ipynb',as_version=4)
summary_path=root/'reports/run_summary.json'
metrics_path=root/'reports/model_metrics.csv'
assert data.shape==(17379,17),f'Unexpected dataset shape: {data.shape}'
assert data.isna().sum().sum()==0,'Missing values found'
assert data.duplicated().sum()==0,'Exact duplicate rows found'
assert data.duplicated(['dteday','hr']).sum()==0,'Duplicate hourly timestamps found'
assert (data['casual']+data['registered']==data['cnt']).all(),'Target identity check failed'
assert data['hr'].between(0,23).all(),'Invalid hour code'
assert (data['cnt']>=0).all(),'Negative target values'
code=[c.source for c in nb.cells if c.cell_type=='code']
for i,source in enumerate(code): compile(source,f'notebook_code_cell_{i}','exec')
# Feature selection is defined from a base predictor list plus engineered columns.
all_code='\n'.join(code)
assert 'base_feature_cols =' in all_code and 'feature_cols = base_feature_cols +' in all_code
assert not any(token in all_code.split('feature_cols = base_feature_cols')[0].split('base_feature_cols =')[-1] for token in ['"casual"','"registered"','"instant"']), 'Leakage columns appear in base predictors'
assert 'hour_sin' in all_code and 'hour_cos' in all_code and 'temp_squared' in all_code and 'day_index' in all_code, 'Expected engineered predictors missing'
errors=[]
for i,c in enumerate(nb.cells):
 if c.cell_type=='code':
  for o in c.get('outputs',[]):
   if o.output_type=='error':errors.append((i,o.ename,o.evalue))
assert not errors, f'Notebook contains stored cell errors: {errors}'
assert summary_path.exists() and metrics_path.exists(),'Run notebook to generate summary and model metrics'
summary=json.loads(summary_path.read_text())
metrics=pd.read_csv(metrics_path)
assert summary['dataset_rows']==len(data)
assert summary['train_rows']+summary['test_rows']==len(data)
assert summary['train_end']<summary['test_start'],'Chronological holdout overlap'
assert summary['figure_count']==23,f"Summary figure count mismatch: {summary['figure_count']}"
figures=list((root/'reports/figures').glob('*.png'))
assert len(figures)==23,f'Expected 23 current figures, found {len(figures)} (stale/missing figure files?)'
assert (metrics['Split']=='Test').sum()>=5,'Model comparison table seems incomplete'
assert summary['selected_model_by_cv'] in set(metrics['Model']) or summary['selected_model_by_cv']=='Tuned Random Forest','Selected model missing from metrics'
print('PASS: data shape, missing/duplicate/timestamp checks, target arithmetic, predictor leakage, notebook syntax/errors, chronological split, results and figure inventory.')
print('Dataset rows:',len(data),'| final model:',summary['selected_model_by_cv'],'| test MAE:',round(summary['final_test_MAE'],2),'| figures:',len(figures))
print('Note: this quick validator is not a substitute for a full Restart + Run All.')
