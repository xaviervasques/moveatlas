record = records[0]
for name, value in record.items():
    print(f"{name:12s}", getattr(value, "shape", value))
