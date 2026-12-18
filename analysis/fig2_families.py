"""Figure 2: one served record per canonical family, as stored.

Values are plotted in the canonical unit of each contract without filtering
or rescaling; EMG and EEG traces are offset for display only and scale bars
give the stored amplitude. Record provenance: results/examples.json."""
import json
import os
import sys

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.gridspec import GridSpec

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402
import style as st  # noqa: E402

st.setup()
E = np.load(c.out("examples.npz"))
P = json.load(open(c.out("examples.json")))
BONES = [(0, 1), (1, 2), (1, 3), (1, 4), (3, 5), (5, 7), (4, 6), (6, 8), (0, 9), (0, 10),
         (9, 11), (11, 13), (10, 12), (12, 14)]
LEFT = {(1, 3), (3, 5), (5, 7), (0, 9), (9, 11), (11, 13)}

fig = plt.figure(figsize=(st.WIDTH, 148 * st.MM))
outer = GridSpec(3, 2, figure=fig, hspace=0.42, wspace=0.22, left=0.075, right=0.975, top=0.96, bottom=0.06)


def cell(spec, letter, head, sub, **kw):
    g = spec.subgridspec(2, 1, height_ratios=[0.2, 1], hspace=0.05)
    h = fig.add_subplot(g[0]); h.axis("off")
    h.text(-0.02, 0.62, letter, fontsize=8, fontweight="bold", ha="right", va="center", transform=h.transAxes)
    h.text(0.0, 0.62, head, fontsize=7, fontweight="bold", va="center", transform=h.transAxes)
    h.text(0.0, 0.05, sub, fontsize=6, color=st.INK2, va="center", transform=h.transAxes)
    return g[1]


# a pose
spec = cell(outer[0, 0], "a", "Pose   coords (T, 15, 3), root-centred, torso-scaled",
            f"stroke_gait_vancriekinge, participant after stroke, marker-based, {P['pose']['fps']:.0f} Hz")
g = spec.subgridspec(1, 2, width_ratios=[1.3, 1], wspace=0.55)
ax = fig.add_subplot(g[0])
xy = E["pose_coords"]; fps = P["pose"]["fps"]; T = len(xy)
times = np.linspace(0, T - 1, 6).astype(int)
for k, t in enumerate(times):
    p = xy[t][:, [0, 2]] + np.array([k * 0.9, 0])
    for i, j in BONES:
        ax.plot(p[[i, j], 0], p[[i, j], 1], lw=0.9, solid_capstyle="round",
                color=st.BLUE if (i, j) in LEFT else st.MUTED)
    ax.text(k * 0.9, xy[:, :, 2].min() - 0.2, f"{t / fps:.1f} s", ha="center", fontsize=5.5, color=st.INK2)
ax.set_aspect("equal"); ax.axis("off")
ax.text(0.0, 1.0, "sagittal view, left side in blue", transform=ax.transAxes, fontsize=5.5, color=st.INK2, va="bottom")
ax2 = fig.add_subplot(g[1])
t = np.arange(T) / fps
ax2.plot(t, xy[:, 13, 0], color=st.BLUE, lw=0.7, label="left ankle")
ax2.plot(t, xy[:, 14, 0], color=st.MUTED, lw=0.7, label="right ankle")
ax2.set_xlim(0, t[-1]); ax2.set_xlabel("time (s)"); ax2.set_ylabel("ankle AP (torso lengths)")
ax2.legend(loc="upper left", bbox_to_anchor=(0.0, -0.32), fontsize=5.5, handlelength=1.2, borderaxespad=0, ncol=2, columnspacing=0.8)

# b inertial
spec = cell(outer[0, 1], "b", "Inertial   signal (T, L, 9), g, deg/s, µT, 14 body locations",
            f"daphnet, participant with Parkinson's disease, ankle sensor (side not stated), {P['imu']['fps']:.0f} Hz")
ax = fig.add_subplot(spec)
sig = E["imu_signal"]; lab = E["imu_label"]; fps = P["imu"]["fps"]
voc = P["imu"]["location_vocabulary"]; locs = list(E["imu_locations"])
li = locs.index(voc.index("ankle_L")) if voc.index("ankle_L") in locs else 0
t = np.arange(len(sig)) / fps
fr = (lab == 2).astype(int)
edges = np.flatnonzero(np.diff(np.r_[0, fr, 0]))
for a0, a1 in zip(edges[::2], edges[1::2]):
    ax.axvspan(t[a0], t[min(a1, len(t) - 1)], color="#d7e6f8", lw=0)
for k, (name, col) in enumerate(zip(["x", "y", "z"], [st.BLUE, st.MUTED, st.INK2])):
    ax.plot(t, sig[:, li, k], lw=0.45, color=col, label=name)
ax.set_xlim(0, t[-1]); ax.set_xlabel("time (s)"); ax.set_ylabel("acceleration (g)")
ax.set_ylim(-6.5, 6.5)
ax.legend(loc="lower left", ncol=3, fontsize=5.5, handlelength=1.2, borderaxespad=0.1)
ax.text(t[edges[0]], 6.4, "freeze episodes (source labels)", fontsize=5.5, color=st.BLUE_DARK, va="top", ha="right")

# c force
spec = cell(outer[1, 0], "c", "Force   force (T, 2, 9), N, 8 insole positions and total per foot",
            f"physionet_gaitpdb, participant with Parkinson's disease, {P['force']['fps']:.0f} Hz")
ax = fig.add_subplot(spec)
f = E["force"]; fps = P["force"]["fps"]; t = np.arange(len(f)) / fps
ax.plot(t, f[:, 0, 8], color=st.BLUE, lw=0.7, label="left foot total")
ax.plot(t, f[:, 1, 8], color=st.MUTED, lw=0.7, label="right foot total")
ax.set_xlim(0, t[-1]); ax.set_ylim(0, 950); ax.set_xlabel("time (s)"); ax.set_ylabel("vertical force (N)")
ax.legend(loc="upper right", ncol=2, fontsize=5.5, handlelength=1.2, borderaxespad=0)

# d EMG
spec = cell(outer[1, 1], "d", "Surface EMG   signal (T, C), channel table with SENIAM muscle and side",
            f"gait120, healthy adult, right leg, level walking, raw, {P['emg']['fps']:.0f} Hz")
ax = fig.add_subplot(spec)
x = E["emg"]; fps = P["emg"]["fps"]; t = np.arange(len(x)) / fps
chs = P["emg"]["channels"]
step = float(np.nanpercentile(np.abs(x), 99.5)) * 1.15
for k in range(x.shape[1]):
    ax.plot(t, x[:, k] - k * step, lw=0.3, color=st.BLUE if k % 2 == 0 else st.INK2)
ax.set_yticks([-k * step for k in range(x.shape[1])])
ax.set_yticklabels([ch.replace("_", " ").rsplit(" ", 1)[0].replace("gastrocnemius", "gastroc.").replace("peroneus", "peron.") for ch in chs], fontsize=5)
ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
ax.set_xlim(0, t[-1]); ax.set_xlabel("time (s)")
bar = 0.1
ax.plot([t[-1] * 1.015] * 2, [0, bar], color=st.INK, lw=1.4, clip_on=False, solid_capstyle="butt")
ax.text(t[-1] * 1.025, bar / 2, "0.1 mV", fontsize=5.5, va="center", clip_on=False)

# e EEG
spec = cell(outer[2, 0], "e", "EEG   signal (T, C), µV, site and reference stored per channel",
            f"pd_rest_eeg_ds004584, participant with Parkinson's disease, rest, 8 of 63 channels, {P['eeg']['fps']:.0f} Hz")
ax = fig.add_subplot(spec)
x = E["eeg"]; fps = P["eeg"]["fps"]; t = np.arange(len(x)) / fps
chs = P["eeg"]["channels"]
want = ["FP1-PZ", "F3-PZ", "C3-PZ", "O1-PZ", "FP2-PZ", "F4-PZ", "C4-PZ", "O2-PZ"]
idx = [chs.index(w) for w in want if w in chs]
xs = x[:, idx] - np.median(x[:, idx], axis=0)
step = 110.0
for k in range(len(idx)):
    ax.plot(t, xs[:, k] - k * step, lw=0.35, color=st.BLUE if k < 4 else st.INK2)
ax.set_yticks([-k * step for k in range(len(idx))]); ax.set_yticklabels([chs[i] for i in idx], fontsize=5)
ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
ax.set_xlim(0, t[-1]); ax.set_xlabel("time (s)")
ax.plot([t[-1] * 1.015] * 2, [0, 100], color=st.INK, lw=0.8, clip_on=False)
ax.text(t[-1] * 1.025, 50, "100 µV", fontsize=5.5, va="center", clip_on=False)

# f silhouette
spec = cell(outer[2, 1], "f", "Silhouette   contour (T, 64, 2), centred, scaled, detect_mask (T)",
            f"cody_3, patient of an external CODY cohort, {P['silhouette']['fps']:.1f} Hz")
g = spec.subgridspec(1, 2, width_ratios=[1.2, 1], wspace=0.3)
axc = fig.add_subplot(g[0])
con = E["sil_contour"]; fps = P["silhouette"]["fps"]
for k, tt_ in enumerate(np.linspace(0, len(con) - 1, 5).astype(int)):
    pc = np.vstack([con[tt_], con[tt_][:1]])
    axc.fill(pc[:, 0] + k * 0.62, pc[:, 1], color=st.BLUE_LIGHT if k else st.BLUE, alpha=0.55, lw=0)
    axc.plot(pc[:, 0] + k * 0.62, pc[:, 1], lw=0.5, color=st.BLUE_DARK)
    axc.text(k * 0.62, con[:, :, 1].min() - 0.12, f"{tt_ / fps:.1f} s", ha="center", fontsize=5.5, color=st.INK2)
axc.set_aspect("equal"); axc.axis("off")
axq = fig.add_subplot(g[1])
sc = E["sil_scalars"]; tt = np.arange(len(sc)) / fps
axq.plot(tt, sc[:, 4], color=st.BLUE, lw=0.7)
axq.set_xlim(0, tt[-1]); axq.set_xlabel("time (s)"); axq.set_ylabel("aspect ratio")
st.save(fig, "Figure2")
print("ok")
