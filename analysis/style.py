"""Figure style for the v4 descriptor: Nature-portfolio print conventions.

Single sans-serif face (Arial, or its metric twin Liberation Sans), 7 pt text,
8 pt bold lower-case panel letters, hairline axes, no top or right spines,
white background, 180 mm double-column width. Colour follows the reference
palette of the figure method used for the package: blue for the one series
that matters, a neutral grey for context, orange only to flag a value outside
its band; access cases use blue (hosted), orange (recipe) and grey (barrier)
and are always labelled in words as well."""
import matplotlib as mpl
import matplotlib.pyplot as plt

MM = 1 / 25.4
WIDTH = 180 * MM
INK = "#222222"
INK2 = "#5c5c5c"
MUTED = "#9a9a9a"
GRID = "#e8e8e6"
BAND = "#e9f1fb"
BLUE = "#2a78d6"
BLUE_LIGHT = "#86b6ef"
BLUE_DARK = "#184f95"
ORANGE = "#eb6834"
AQUA = "#1baf7a"
GREY = "#b3b3b3"
ACCESS = {"hosted": BLUE, "recipe": ORANGE, "barrier": GREY}


def setup():
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Liberation Sans", "Helvetica", "DejaVu Sans"],
        "font.size": 7, "axes.titlesize": 7, "axes.labelsize": 7,
        "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "legend.fontsize": 6.5,
        "axes.edgecolor": INK2, "axes.labelcolor": INK, "text.color": INK,
        "xtick.color": INK2, "ytick.color": INK2,
        "axes.linewidth": 0.5, "xtick.major.width": 0.5, "ytick.major.width": 0.5,
        "xtick.major.size": 2.5, "ytick.major.size": 2.5,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": False, "grid.color": GRID, "grid.linewidth": 0.5,
        "lines.linewidth": 0.8, "legend.frameon": False,
        "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
        "savefig.dpi": 600, "figure.dpi": 150, "savefig.facecolor": "white",
    })


def letter(ax, s, x=-0.02, y=1.02, fig=None):
    t = ax.text(x, y, s, transform=ax.transAxes, fontsize=8, fontweight="bold",
                va="bottom", ha="right", color=INK)
    return t


def save(fig, stem):
    import os
    from common import out
    for ext in ("pdf", "png"):
        fig.savefig(out("figures", f"{stem}.{ext}"), dpi=450 if ext == "png" else None,
                    bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
