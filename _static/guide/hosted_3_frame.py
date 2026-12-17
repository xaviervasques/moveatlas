table = moveatlas.to_frame(record)
print(table.shape)
print(table.iloc[:5, :6].round(3))
