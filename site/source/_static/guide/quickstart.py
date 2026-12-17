import matplotlib.pyplot as plt
import pandas as pd

import moveatlas

# the catalogue, as a table
catalogue = pd.DataFrame(moveatlas.list_datasets())
print(catalogue[["id", "family", "access_case"]].head())

# one dataset: video pose in dyskinetic cerebral palsy, 2.8 MB
records, meta = moveatlas.dataset("modys_video").get_data()
print(len(records), "records")
print(meta[["subject_ns", "modality", "n_frames"]].head())

# one record as a table: the position of each joint, frame by frame
table = moveatlas.to_frame(records[0])
print(table.iloc[:5, :4].round(3))

# one frame as a picture
moveatlas.viz.plot_skeleton(records[0], frame=100)
plt.show()
