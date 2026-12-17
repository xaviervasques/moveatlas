fig, axes = plt.subplots(1, 4, figsize=(8, 2.8), sharex=True, sharey=True)
for ax, frame in zip(axes, (0, 100, 200, 300)):
    moveatlas.viz.plot_skeleton(record, frame=frame, ax=ax)
    ax.set_title(f"frame {frame}")
plt.show()
