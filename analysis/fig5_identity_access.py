"""Figure 5 (Technical Validation): subject identity and access verification.

(a) Subjects whose namespaced identifier carries records in two or more
canonical families, by family combination (results/subjects.csv).
(b) Subject count stated by the registry against distinct namespaced
identifiers measured in the manifests, for the harmonized datasets whose
registry count is numeric; labelled points differ by more than 25%.
(c) Journaled acquisition outcome by access channel (paper/table_inventory.csv,
every catalogued dataset; the software tool is excluded).
(d) Access case assigned by the registry against the journaled outcome."""
import os
import re
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.gridspec import GridSpec
from matplotlib.patches import Patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402
import style as st  # noqa: E402

st.setup()
FAML = {"pose": "pose", "imu": "inertial", "force": "force", "emg": "EMG", "eeg": "EEG", "silhouette": "silhouette"}
S = pd.read_csv(c.out("subjects.csv"))
fam = S.groupby("subject_ns").family.apply(lambda f: tuple(sorted(set(f))))
multi = fam[fam.map(len) >= 2].value_counts()
DEM = pd.read_csv(c.up("demographics_public.csv"))
INV = pd.read_csv(c.up("table_inventory.csv"))

fig = plt.figure(figsize=(st.WIDTH, 118 * st.MM))
gs = GridSpec(2, 2, figure=fig, height_ratios=[1, 0.82], width_ratios=[1.15, 1], hspace=0.62, wspace=0.42,
              left=0.07, right=0.97, top=0.95, bottom=0.08)

# a upset-lite
sub = gs[0, 0].subgridspec(1, 2, width_ratios=[1, 1.6], wspace=0.05)
axm = fig.add_subplot(sub[0]); axb = fig.add_subplot(sub[1], sharey=axm)
order = ["pose", "imu", "force", "emg", "eeg"]
combos = list(multi.index)
for i, cmb in enumerate(combos):
    xs = [order.index(f) for f in cmb]
    axm.plot([min(xs), max(xs)], [i, i], color=st.BLUE, lw=0.8, zorder=1)
    for j in range(len(order)):
        axm.scatter(j, i, s=14, color=st.BLUE if order[j] in cmb else "#dcdcd9", zorder=2, lw=0)
    axb.barh(i, multi[cmb], height=0.6, color=st.BLUE)
    axb.text(multi[cmb] + 3, i, f"{multi[cmb]}", va="center", fontsize=5.5, color=st.INK2)
axm.set_xticks(range(len(order))); axm.set_xticklabels([FAML[f] for f in order], rotation=45, ha="right", fontsize=5.5)
axm.set_yticks([]); axm.set_ylim(len(combos) - 0.5, -0.6); axm.set_xlim(-0.5, len(order) - 0.5)
for s_ in ("left", "bottom"):
    axm.spines[s_].set_visible(False)
axm.tick_params(axis="x", length=0)
axb.tick_params(axis="y", left=False, labelleft=False); axb.spines["left"].set_visible(False)
axb.set_xlabel("subjects"); axb.set_xlim(0, max(multi) * 1.25)
n2 = int((fam.map(len) >= 2).sum()); n3 = int((fam.map(len) >= 3).sum())
axb.set_title(f"{n2} subjects in two or more families, {n3} in three or more", loc="left", fontsize=6.5, pad=3)
st.letter(axm, "a", x=-0.05, y=1.02)

# b registry vs namespaced
ax = fig.add_subplot(gs[0, 1])
rows = []
for _, r in DEM.iterrows():
    m = re.match(r"^\s*~?([\d,]+)\s*$", str(r.n_subjects_registry))
    if m:
        rows.append((r.dataset_id, float(m.group(1).replace(",", "")), float(r.n_subjects_canonical),
                     str(r.n_subjects_registry).strip().startswith("~")))
B = pd.DataFrame(rows, columns=["ds", "reg", "ns", "approx"])
lim = (4, 4000)
ax.plot(lim, lim, color=st.MUTED, lw=0.5, zorder=0)
ax.fill_between(lim, [l * 0.8 for l in lim], [l * 1.25 for l in lim], color=st.BAND, lw=0, zorder=0)
off = (B.ns / B.reg > 1.25) | (B.ns / B.reg < 0.8)
ax.scatter(B.reg[~off], B.ns[~off], s=9, color=st.BLUE, lw=0, alpha=0.8)
ax.scatter(B.reg[off], B.ns[off], s=12, color=st.ORANGE, lw=0)
OFFS = {"fog_turning_filho": (4, -16), "cody_3": (14, -8), "cap_sleep": (5, 4), "kaggle_fog": (6, -3),
        "modys_video": (-12, 7), "monipar": (-10, 7), "li_taati": (-12, 7), "amass": (-12, 7)}
for _, r in B[off].iterrows():
    dx, dy = OFFS.get(r.ds, (4, -2))
    ax.annotate(r.ds, (r.reg, r.ns), xytext=(dx, dy), textcoords="offset points", fontsize=5, color=st.INK2,
                arrowprops=dict(arrowstyle="-", color=st.MUTED, lw=0.4, shrinkA=0, shrinkB=2) if True else None, ha="right" if dx < 0 else "left")
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(lim); ax.set_ylim(lim)
ax.set_xlabel("subjects stated by the registry"); ax.set_ylabel("namespaced identifiers in the records")
ax.set_title(f"{int(off.sum())} of {len(B)} datasets differ by more than 25%",
             loc="left", fontsize=6.5, pad=3)
st.letter(ax, "b", x=-0.12, y=1.02)

# c outcomes by channel
GROUP = {"success": "obtained", "pending": "pending", "barrier": "not attempted (documented barrier)",
         "blocked": "not obtained", "refused": "not obtained", "silent": "not obtained", "not_applicable": "not applicable"}
COL = {"obtained": st.BLUE, "pending": st.BLUE_LIGHT, "not attempted (documented barrier)": st.GREY,
       "not obtained": st.ORANGE, "not applicable": "#dedcd6"}
INV["group"] = INV.final_outcome.map(GROUP)
ax = fig.add_subplot(gs[1, 0])
chan = [("open", "open download"), ("registration", "registration"), ("application", "application or agreement"),
        ("own_deposit", "own deposit")]
for i, (k, lab) in enumerate(chan):
    d = INV[INV.channel_class == k]
    left = 0
    for g, col in COL.items():
        v = int((d.group == g).sum())
        if v:
            ax.barh(i, v, left=left, height=0.62, color=col, edgecolor="white", linewidth=0.5)
            if v >= 4:
                ax.text(left + v / 2, i, str(v), ha="center", va="center", fontsize=5.5,
                        color="white" if col in (st.BLUE, st.ORANGE) else st.INK)
            left += v
    ax.text(left + 1, i, f"n = {len(d)}", va="center", fontsize=5.5, color=st.INK2)
ax.set_yticks(range(len(chan))); ax.set_yticklabels([l for _, l in chan], fontsize=6)
ax.set_ylim(len(chan) - 0.5, -0.6); ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
ax.set_xlabel("datasets"); ax.set_xlim(0, 92)
ax.legend(handles=[Patch(color=v, label=k) for k, v in COL.items()], ncol=3,
          loc="lower left", bbox_to_anchor=(0, 1.0), fontsize=5.5, handlelength=1, borderaxespad=0.2, columnspacing=0.8)
st.letter(ax, "c", x=-0.3, y=1.22)

# d access case x outcome
ax = fig.add_subplot(gs[1, 1])
cases = ["hosted", "recipe", "barrier"]
groups = ["obtained", "pending", "not attempted (documented barrier)", "not obtained", "not applicable"]
M = np.array([[int(((INV.access_case == a) & (INV.group == g)).sum()) for g in groups] for a in cases])
ax.imshow(np.log1p(M), cmap=plt.matplotlib.colors.LinearSegmentedColormap.from_list("b", ["#ffffff", st.BLUE]),
          aspect="auto", vmin=0, vmax=np.log1p(M.max()))
for i in range(len(cases)):
    for j in range(len(groups)):
        ax.text(j, i, str(M[i, j]), ha="center", va="center", fontsize=6.5,
                color="white" if M[i, j] > 20 else st.INK)
ax.set_xticks(range(len(groups)))
ax.set_xticklabels(["obtained", "pending", "not\nattempted", "not\nobtained", "n/a"], fontsize=5.5)
ax.set_yticks(range(len(cases))); ax.set_yticklabels([f"{a} ({int(M[i].sum())})" for i, a in enumerate(cases)], fontsize=6)
ax.tick_params(length=0)
for s_ in ax.spines.values():
    s_.set_visible(False)
ax.set_xlabel("logged outcome"); ax.set_ylabel("access case")
st.letter(ax, "d", x=-0.3, y=1.22)
st.save(fig, "Figure5")
print("ok", M.tolist())
