from pathlib import Path
import ast
import pandas as pd
import nbformat

root = Path(__file__).resolve().parent
data = pd.read_csv(root / "data" / "raw" / "hour.csv")
nb = nbformat.read(root / "notebooks" / "bike_sharing_regression.ipynb", as_version=4)
assert data.shape == (17379, 17), f"Unexpected shape: {data.shape}"
assert data.isna().sum().sum() == 0, "Missing values found"
assert data.duplicated().sum() == 0, "Duplicate rows found"
assert (data["casual"] + data["registered"] == data["cnt"]).all(), "Target arithmetic fails"
code = [c.source for c in nb.cells if c.cell_type == "code"]
for i, source in enumerate(code):
    compile(source, f"notebook_code_cell_{i}", "exec")
feature_source = next(s for s in code if "feature_cols =" in s)
tree = ast.parse(feature_source)
features_node = next(n for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "feature_cols" for t in n.targets))
features = ast.literal_eval(features_node.value)
assert not {"casual", "registered", "instant"}.intersection(features), f"Leakage fields present: {features}"
print("PASS: dataset shape, quality, target arithmetic, notebook syntax and leakage exclusion.")
print("This is a quick check only; run the notebook in order for modelling outputs.")
