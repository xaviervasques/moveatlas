records, meta = moveatlas.dataset("fog_star").get_data()
print(len(records), "records,", meta["subject_ns"].nunique(), "subjects")
print(meta[["subject_ns", "task", "n_frames", "fps"]].head())
