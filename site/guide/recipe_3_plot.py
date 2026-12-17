table = moveatlas.to_frame(records[0])
print(table.iloc[:5, :6].round(2))

back = table["lower_back"].loc[5:20]          # seconds 5 to 20
fig, (top, bottom) = plt.subplots(2, 1, figsize=(8, 4), sharex=True)
back[["acc_x", "acc_y", "acc_z"]].plot(ax=top, lw=1)
back[["gyr_x", "gyr_y", "gyr_z"]].plot(ax=bottom, lw=1)
top.set_ylabel("g")
bottom.set(ylabel="deg/s", xlabel="time (s)")
top.set_title("fog_star, first record: sensor on the lower back")
fig.tight_layout()
plt.show()
