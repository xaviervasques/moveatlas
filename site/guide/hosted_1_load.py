import matplotlib.pyplot as plt

import moveatlas

ds = moveatlas.dataset("modys_video")
records, meta = ds.get_data()

print(len(records), "records")
print(meta[["subject_ns", "modality", "n_frames", "fps"]].head())
