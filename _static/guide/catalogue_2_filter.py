# tremor is cell A1; keep the inertial datasets that load in one call
tremor = catalogue[catalogue["moveatlas_cells"].str.contains("A1")
                   & (catalogue["family"] == "imu")
                   & (catalogue["access_case"] == "hosted")]
print(tremor[["id", "n_subjects"]].to_string(index=False))
