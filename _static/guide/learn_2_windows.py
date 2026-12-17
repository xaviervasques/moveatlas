paradigm = FixedIntervalWindows(duration_s=2.0, label_from="record")
X, y, groups = paradigm.get_data(records)

print(len(X), "windows of", X[0].shape, "(samples, channels)")
print("windows per class:", {int(c): int((y == c).sum()) for c in set(y)})
