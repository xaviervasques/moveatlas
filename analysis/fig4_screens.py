"""Figure 4 (Technical Validation): exhaustive unit and amplitude screens.

Every harmonized record of the inertial, force, EEG, EMG and pose families is
measured by screen.py; the bands were fixed in screen.py before the results
were read. Per dataset: the thin line spans the 5th to 95th percentile, the
thick line the interquartile range, the dot the median; orange marks values
outside the band (drawn at the axis edge when beyond it); grey rows are not
banded (acceleration stored without gravity, unit undeclared, 2D projection).
(f) validity-mask usable fraction for the pairs below 1.0 (docs/mask_statistics.csv).
(g) the screen outcome per family, in traces or records."""
import os
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.gridspec import GridSpec

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402
import style as st  # noqa: E402

st.setup()
rng = np.random.default_rng(7)
L = {f: pd.read_csv(c.out(f"screen_{f}.csv.gz"), low_memory=False) for f in ("imu", "force", "eeg", "emg", "pose")}


def lane(ax, df, band, xlim, log=False, xlabel="", convert=None, order=None, note=None):
    names = order or sorted(df.dataset.unique(), key=lambda d: df[df.dataset == d].value.median())
    lo, hi = xlim
    if band:
        ax.axvspan(band[0], band[1], color=st.BAND, lw=0, zorder=0)
    for i, ds in enumerate(names):
        d = df[df.dataset == ds]
        nb = int((d.verdict == "not_banded").sum())
        banded = nb < len(d)
        # a partly banded dataset is drawn from its banded rows only, and its
        # not-banded rows are counted in the label (e.g. ninapro, remap_open)
        dv = d[d.verdict != "not_banded"] if banded else d
        v = dv.value.astype(float).values
        if convert is not None:
            v = convert(dv, v)
        v = v[np.isfinite(v)]
        col = st.BLUE if banded else st.MUTED
        if len(v) == 0:
            continue
        q = np.percentile(v, [5, 25, 50, 75, 95])
        ax.plot([max(q[0], lo), min(q[4], hi)], [i, i], color=col, lw=0.6, solid_capstyle="butt", zorder=2, clip_on=True)
        ax.plot([max(q[1], lo), min(q[3], hi)], [i, i], color=col, lw=2.6, solid_capstyle="butt", zorder=3)
        ax.scatter([min(max(q[2], lo), hi)], [i], s=7, color="white", edgecolor=col, linewidth=0.7, zorder=4)
        bad = d.verdict.isin(["out_of_band", "ms2_suspected", "zero_trace"]).values
        vb = (convert(d, d.value.astype(float).values) if convert is not None else d.value.astype(float).values)[bad]
        if len(vb):
            edge_hi = hi * 0.93 if log else hi - 0.012 * (hi - lo)
            edge_lo = lo * 1.07 if log else lo + 0.012 * (hi - lo)
            vb = np.clip(np.nan_to_num(vb, nan=lo), edge_lo, edge_hi)
            ax.scatter(vb, i + rng.uniform(-0.28, 0.28, len(vb)), s=2.2, color=st.ORANGE, lw=0, zorder=5, clip_on=True)
        n_all = len(d)
        k = int(bad.sum())
        lbl = f"{n_all:,}" + (f"  ({k:,} out)" if k else "") + \
            ("  not banded" if not banded else (f"  ({nb:,} not banded)" if nb else ""))
        ax.text(1.03, i, lbl, transform=ax.get_yaxis_transform(), fontsize=5, va="center",
                color=st.ORANGE if k else st.INK2)
    ax.set_yticks(range(len(names))); ax.set_yticklabels(names, fontsize=5.5)
    ax.set_ylim(len(names) - 0.5, -0.7)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    if log:
        ax.set_xscale("log")
    ax.set_xlim(lo, hi)
    ax.set_xlabel(xlabel)
    ax.xaxis.grid(True); ax.set_axisbelow(True)


fig = plt.figure(figsize=(st.WIDTH, 205 * st.MM))
gs = GridSpec(3, 2, figure=fig, height_ratios=[20, 12.5, 9], hspace=0.28, wspace=0.95,
              left=0.17, right=0.9, top=0.975, bottom=0.05)

# a inertial
ax = fig.add_subplot(gs[0, 0])
imu = L["imu"].copy()
lane(ax, imu, (0.8, 1.25), (0, 2.0), xlabel="median |acceleration|, first 3,000 valid samples (g)")
st.letter(ax, "a", x=-0.02, y=1.0)
ax.set_title("Inertial: gravity per location trace", loc="left", fontsize=6.5, pad=3)

# b force + c EEG
sub = gs[0, 1].subgridspec(2, 1, height_ratios=[6, 8], hspace=0.45)
ax = fig.add_subplot(sub[0])
lane(ax, L["force"], (200, 2500), (0.1, 1e4), log=True, xlabel="per-foot 99th percentile of vertical force (N)")
st.letter(ax, "b", x=-0.02, y=1.0)
ax.set_title("Force: per-foot 99th percentile per record", loc="left", fontsize=6.5, pad=3)
ax = fig.add_subplot(sub[1])
lane(ax, L["eeg"], (0.5, 250), (0.1, 1e4), log=True, xlabel="robust amplitude, first 60 s (µV)")
st.letter(ax, "c", x=-0.02, y=1.0)
ax.set_title("EEG: amplitude per record", loc="left", fontsize=6.5, pad=3)

# d EMG in mV
emg = L["emg"].copy()
def to_mv(d, v):
    v = v.copy()
    u = d.unit.values
    v[u == "uV"] = v[u == "uV"] / 1000.0
    return v
ax = fig.add_subplot(gs[1, 0])
lane(ax, emg, (1e-4, 5), (1e-5, 1e3), log=True, convert=to_mv,
     xlabel="robust amplitude, first 60 s (mV; undeclared units as stored)")
st.letter(ax, "d", x=-0.02, y=1.0)
ax.set_title("Surface EMG: amplitude per record", loc="left", fontsize=6.5, pad=3)

# e pose
ax = fig.add_subplot(gs[1, 1])
pose = L["pose"].copy()
pose = pose[pose.verdict != "no_valid_frames"]
lane(ax, pose, (0.5, 1.2), (0, 2.5), xlabel="thigh / torso length (median over frames)")
st.letter(ax, "e", x=-0.02, y=1.0)
ax.set_title("Pose: segment proportion per record", loc="left", fontsize=6.5, pad=3)

# f masks
ax = fig.add_subplot(gs[2, 0])
M = pd.read_csv(c.rp("docs", "mask_statistics.csv"))
m = M[M.usable_mean < 1].sort_values("usable_mean", ascending=False)
yy = np.arange(len(m))
ax.hlines(yy, m.usable_p10, m.usable_mean, color=st.BLUE, lw=0.8)
ax.scatter(m.usable_mean, yy, s=10, color=st.BLUE, zorder=3)
for i, (_, r) in enumerate(m.iterrows()):
    ax.text(1.01, i, f"{r.usable_mean:.3f}  ({int(r.n_records_seen):,} records)", transform=ax.get_yaxis_transform(),
            fontsize=5, va="center", color=st.INK2)
ax.set_yticks(yy); ax.set_yticklabels([f"{r.source} [{r.family}]" for _, r in m.iterrows()], fontsize=5.5)
ax.set_ylim(len(m) - 0.5, -0.7); ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
ax.set_xlim(0, 1.0); ax.set_xlabel("usable-signal fraction (dot mean, line to 10th percentile)")
ax.xaxis.grid(True); ax.set_axisbelow(True)
ax.set_title(f"Validity masks: {int((M.usable_mean < 1).sum())} of {len(M)} family-dataset pairs below 1.0",
             loc="left", fontsize=6.5, pad=3)
st.letter(ax, "f", x=-0.02, y=1.0)

# g outcome per family
ax = fig.add_subplot(gs[2, 1])
fams = [("imu", "inertial traces"), ("force", "force records"), ("eeg", "EEG records"), ("emg", "EMG records"),
        ("pose", "pose records")]
cats = [("pass", st.BLUE), ("outside band", st.ORANGE), ("not banded", st.GREY)]
for i, (f, lab) in enumerate(fams):
    d = L[f]
    n_pass = int((d.verdict == "pass").sum())
    n_out = int(d.verdict.isin(["out_of_band", "ms2_suspected", "zero_trace", "no_valid_frames"]).sum())
    n_nb = int((d.verdict == "not_banded").sum())
    tot = n_pass + n_out + n_nb
    left = 0
    for (nm, col), k in zip(cats, (n_pass, n_out, n_nb)):
        ax.barh(i, 100 * k / tot, left=left, height=0.6, color=col, edgecolor="white", linewidth=0.5)
        left += 100 * k / tot
    ax.text(101, i, f"{tot:,}; outside {100 * n_out / (n_pass + n_out):.1f}% of banded", fontsize=5, va="center",
            color=st.INK2)
ax.set_yticks(range(len(fams))); ax.set_yticklabels([l for _, l in fams], fontsize=5.5)
ax.set_ylim(len(fams) - 0.5, -0.7); ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
ax.set_xlim(0, 100); ax.set_xlabel("screen outcome (%)")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=col, label=nm) for nm, col in cats], ncol=3, loc="lower left",
          bbox_to_anchor=(0, 1.0), fontsize=5.5, handlelength=1, borderaxespad=0.2, columnspacing=0.8)
st.letter(ax, "g", x=-0.02, y=1.12)
st.save(fig, "Figure4")
print("ok")
