import pandas as pd

import moveatlas

ds = moveatlas.dataset("alameda_tremor")
print([name for name in ds.files() if name.endswith(".csv")])

features = pd.read_csv(ds.path("ALAMEDA_PD_tremor_dataset.csv"))
print(features.shape)
print(features.iloc[:5, 2:6].round(4))
