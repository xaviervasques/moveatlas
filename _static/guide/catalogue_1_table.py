import matplotlib.pyplot as plt
import pandas as pd

import moveatlas

catalogue = pd.DataFrame(moveatlas.list_datasets())
counts = catalogue.groupby(["family", "access_case"]).size()
print(counts.unstack(fill_value=0))
