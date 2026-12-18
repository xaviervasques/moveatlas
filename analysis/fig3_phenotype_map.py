"""Figure 3 (Data Overview): the phenotype index.

Rows are the 30 cells of the taxonomy. (a) catalogued human datasets whose
primary index is the cell, by access case, and datasets indexed at cohort
level only; (b) harmonized datasets per cell and canonical family; (c)
namespaced subject identifiers of the harmonized datasets indexed to the cell
(whole cohorts, controls included), with the number of independent source
programmes and the share of identifiers contributed by the largest one.
Inputs: results/cell_summary.csv, results/phenotype_index.csv, docs/demographics.csv."""
import os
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
S = pd.read_csv(c.out("cell_summary.csv"))
I = pd.read_csv(c.out("phenotype_index.csv"))
D = pd.read_csv(c.up("demographics_public.csv")).set_index("dataset_id")
FAM = ["pose", "imu", "force", "emg", "eeg", "silhouette"]
FAML = ["pose", "inertial", "force", "EMG", "EEG", "silhouette"]

h = I[(~I.animal) & I.harmonized & (I.level == "primary")]
cf = {}
for _, r in h.iterrows():
    for f in str(D.loc[r.dataset, "canonical_families"]).split("|"):
        cf[(r.cell, f)] = cf.get((r.cell, f), 0) + 1

SHORT = {"Normal adult movement": "Normal adult", "Infant and child development": "Infant and child",
         "Neurodevelopmental disorders": "Neurodevelopmental", "Functional movement disorders": "Functional",
         "Pyramidal syndromes": "Pyramidal", "Dermatological": "Dermatological"}
S["label"] = [SHORT.get(nm, nm) for nm in S.name]
n = len(S)
y = np.arange(n)
fig = plt.figure(figsize=(st.WIDTH, 132 * st.MM))
gs = GridSpec(1, 3, figure=fig, width_ratios=[1.25, 0.95, 1.3], wspace=0.14, left=0.245, right=0.92, top=0.93, bottom=0.07)

# a
ax = fig.add_subplot(gs[0])
left = np.zeros(n)
for case in ("hosted", "recipe", "barrier"):
    v = S[f"primary_{case}"].values
    ax.barh(y, v, left=left, height=0.62, color=st.ACCESS[case], edgecolor="white", linewidth=0.4, label=case)
    left += v
coh = S.catalogued_cohort.values
ax.barh(y, coh, left=left, height=0.62, facecolor="white", edgecolor=st.MUTED, linewidth=0.5, hatch="//////",
        label="cohort level only")
for yi, (p, cc) in enumerate(zip(S.catalogued_primary, coh)):
    tot = p + cc
    ax.text(tot + 0.6, yi, f"{p}" + (f" + {cc}" if cc else ""), va="center", fontsize=5.5, color=st.INK2)
ax.set_ylim(n - 0.4, -0.6)
ax.set_yticks(y)
ax.set_yticklabels([f"{cl}  {nm}" for cl, nm in zip(S.cell, S.label)], fontsize=6)
ax.tick_params(axis="y", length=0)
ax.set_xlim(0, 58)
ax.set_xlabel("catalogued datasets")
ax.spines["left"].set_visible(False)
ax.xaxis.grid(True); ax.set_axisbelow(True)
ax.legend(loc="lower right", fontsize=5.5, handlelength=1.1, borderaxespad=0.2, title="primary index, by access case",
          title_fontsize=5.5, alignment="left")
bounds = [0, 8, 13, 16, 23, 30]
names = ["Hyperkinetic", "Hypokinetic", "Normal", "Neurological\ncomorbidity", "Systemic\ncomorbidity"]
for b0, b1, nm in zip(bounds[:-1], bounds[1:], names):
    ax.annotate("", xy=(-0.62, b0 - 0.35), xytext=(-0.62, b1 - 0.65), xycoords=("axes fraction", "data"),
                arrowprops=dict(arrowstyle="-", color=st.INK2, lw=0.6), annotation_clip=False)
    ax.text(-0.66, (b0 + b1 - 1) / 2, nm.replace("\n", " ") if b1 - b0 > 4 else nm, transform=ax.get_yaxis_transform(), ha="center", va="center",
            fontsize=6, color=st.INK, rotation=90, linespacing=0.95)
for b in bounds[1:-1]:
    for a_ in (ax,):
        a_.axhline(b - 0.5, color=st.GRID, lw=0.6, zorder=0)
st.letter(ax, "a", x=-0.02, y=1.06)

# b
axb = fig.add_subplot(gs[1], sharey=ax)
for j, f in enumerate(FAM):
    for i, cell in enumerate(S.cell):
        k = cf.get((cell, f), 0)
        if k:
            axb.scatter(j, i, s=10 + 9 * (k - 1), color=st.BLUE, edgecolor="white", linewidth=0.4, zorder=3)
            if k > 1:
                axb.text(j + 0.2 + 0.035 * k, i, str(k), fontsize=5, va="center", color=st.INK, zorder=4,
                         bbox=dict(boxstyle="square,pad=0.05", fc="white", ec="none", alpha=0.85))
        else:
            axb.plot(j, i, marker="o", ms=1.2, color=GRIDC if (GRIDC := "#d6d6d3") else None, zorder=2)
axb.set_xticks(range(len(FAM))); axb.set_xticklabels(FAML, rotation=40, ha="left", fontsize=6)
axb.xaxis.tick_top(); axb.tick_params(axis="x", length=0, pad=1)
axb.tick_params(axis="y", left=False, labelleft=False)
for s_ in ("left", "bottom"):
    axb.spines[s_].set_visible(False)
axb.set_xlim(-0.6, len(FAM) - 0.3)
for b in bounds[1:-1]:
    axb.axhline(b - 0.5, color=st.GRID, lw=0.6, zorder=0)
axb.text(0.5, -0.045, "harmonized datasets\nper canonical family", transform=axb.transAxes, ha="center", va="top", fontsize=7)
st.letter(axb, "b", x=0.02, y=1.06)

# c
axc = fig.add_subplot(gs[2], sharey=ax)
v = S.namespaced_subjects.values.astype(float)
has = v > 0
axc.hlines(y[has], 10, v[has], color=st.BLUE_LIGHT, lw=0.8, zorder=2)
axc.scatter(v[has], y[has], s=14, color=st.BLUE, zorder=3, lw=0)
axc.set_xscale("log"); axc.set_xlim(10, 4e5)
for i, r in S.iterrows():
    if r.harmonized_primary == 0:
        axc.text(11, i, "none harmonized", fontsize=5.5, va="center", color=st.MUTED)
        continue
    share = int(round(100 * r.largest_share))
    prog = int(r.harmonized_programmes)
    axc.text(r.namespaced_subjects * 1.35, i,
             f"{int(r.namespaced_subjects):,}{'*' if r.cell == 'C1' else ''}  {prog} source{'s' if prog > 1 else ''}, largest {share}%",
             fontsize=5.2, va="center", color=st.INK2)
axc.tick_params(axis="y", left=False, labelleft=False)
axc.spines["left"].set_visible(False)
axc.xaxis.grid(True, which="major"); axc.set_axisbelow(True)
axc.set_xlabel("namespaced subject identifiers (log)")
for b in bounds[1:-1]:
    axc.axhline(b - 0.5, color=st.GRID, lw=0.6, zorder=0)
st.letter(axc, "c", x=0.02, y=1.06)
st.save(fig, "Figure3")
print("ok")
