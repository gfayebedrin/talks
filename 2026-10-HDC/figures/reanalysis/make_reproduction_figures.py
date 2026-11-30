"""Figures for the second part of the HDC deck (re-running Manon's analyses).

Reads the analysis outputs in ~/Science/Guillaume/DanionellaHeadDirection
(combined.h5 files and figures/*.npz) and writes SVGs next to this file.
Run with the lsprep env:  ~/.local/bin/miniforge3/envs/lsprep/bin/python make_reproduction_figures.py
Numbers in the dot plots are the cross-validated median errors from that project's report.
"""
import os
import h5py
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.expanduser("~/Science/Guillaume/DanionellaHeadDirection")

INK, MUTED, GRID = "#272d31", "#69737a", "#d3d9dc"
RED, BLUE, PURPLE = "#c0392b", "#2e6da4", "#7d3c98"
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Inter", "DejaVu Sans"],
    "font.size": 17, "axes.edgecolor": INK, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False,
    "axes.spines.right": False, "svg.fonttype": "none", "axes.linewidth": 1.3,
})


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), bbox_inches="tight", transparent=False, facecolor="white")
    plt.close(fig)


def wrap_deg(a_rad):
    return (np.degrees(a_rad) + 180) % 360 - 180


def line_no_wrap(ax, t, a, **kw):
    """Plot an angle trace in degrees without vertical lines at the ±180 wrap."""
    a = a.copy()
    a[1:][np.abs(np.diff(a)) > 180] = np.nan
    ax.plot(t, a, **kw)


# 1. swim bouts drive the whole brain (closed loop, run_23)
def swim():
    with h5py.File(os.path.join(PROJ, "data/2024-06-13/run_23/combined.h5"), "r") as f:
        t = f["Data/Brain/time"][()]
        sp = f["Data/Brain/spikes"]
        frac = np.array([sp[i].mean() for i in range(sp.shape[0])])
        vig = f["Data/Behaviour/strengths"][()]
    m = (t >= 90) & (t <= 500)  # skip the first volume (deconvolution edge) and a tracking gap
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 4.6), sharex=True,
                                 gridspec_kw={"height_ratios": [1.6, 1], "hspace": 0.15})
    a1.plot(t[m], 100 * frac[m], color=INK, lw=1.4)
    a1.set_ylabel("neurons\nactive (%)")
    a1.set_ylim(0, 40)
    a2.plot(t[m], vig[m], color=BLUE, lw=1.4)
    a2.set_ylabel("tail\nmovement")
    a2.set_yticks([])
    a2.set_xlabel("time (s)")
    save(fig, "swim_run_23.svg")


# 2. cross-validation schematic
def cv_schematic():
    fig, ax = plt.subplots(figsize=(11, 3.4))
    ax.set_xlim(-3.2, 5.6); ax.set_ylim(-0.4, 2.6); ax.axis("off")
    rows = [(1.7, "neurons picked\non all the data", [0, 1, 2, 3, 4]),
            (0.3, "neurons picked\non the other blocks", [0, 1, 3, 4])]
    for y, label, picked in rows:
        ax.text(-0.25, y + 0.35, label, ha="right", va="center", fontsize=17, color=INK)
        for k in range(5):
            test = k == 2
            col = BLUE if test else PURPLE
            ax.add_patch(Rectangle((k, y), 0.94, 0.7, facecolor=col, alpha=0.85 if (k in picked) else 0.25,
                                   edgecolor="white", lw=2))
            if k in picked:
                ax.text(k + 0.47, y + 0.35, "✓", ha="center", va="center", color="white", fontsize=20)
        ax.text(2.47, y - 0.17, "decoded", ha="center", va="center", fontsize=14, color=BLUE)
    ax.text(5.15, 2.05, "error looks small", ha="left", va="center", fontsize=16, color=MUTED)
    ax.text(5.15, 0.65, "fair error", ha="left", va="center", fontsize=16, color=MUTED)
    ax.text(2.47, 2.55, "recording cut in 5 blocks (time →)", ha="center", va="center", fontsize=15, color=MUTED)
    save(fig, "cv_schematic.svg")


RECS = ["closed loop,\nno landmark", "closed loop,\nlandmarks", "open loop"]


def dots(series, name, size=(10, 5), legend_out=True):
    fig, ax = plt.subplots(figsize=size)
    x = np.arange(3)
    n = len(series)
    for k, (vals, col, hollow, lab) in enumerate(series):
        dx = (k - (n - 1) / 2) * 0.16
        ax.plot(x + dx, vals, "o", ms=14, mew=2.5, color=col, mfc="white" if hollow else col, label=lab, ls="none")
    ax.axhline(90, color=MUTED, ls="--", lw=1.5)
    ax.text(2.45, 92, "chance", color=MUTED, fontsize=16, va="bottom", ha="right")
    ax.set_xticks(x, RECS)
    ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(0, 115); ax.set_yticks([0, 30, 60, 90])
    ax.set_ylabel("decoding error (°)")
    if legend_out:
        ax.legend(loc="upper left", bbox_to_anchor=(1.0, 0.75), frameon=False, fontsize=16)
    else:
        ax.legend(loc="lower left", frameon=False, fontsize=16)
    save(fig, name)


# 3, 4. decoder errors (median, cross-validated unless stated)
def decoder_plots():
    dots([([25, 41, 18], MUTED, True, "neurons picked\non all data"),
          ([62, 83, 51], BLUE, False, "neurons picked on\ntraining data only")], "pv_errors.svg")
    dots([([62, 83, 51], BLUE, False, "population vector"),
          ([84, 74, 8], RED, False, "Bayesian decoder")], "pv_vs_bayes.svg", size=(7.5, 5.5), legend_out=False)


# 5. open loop: the decoder follows the scene only while it is on screen (run_03)
def run03_timeline():
    d = np.load(os.path.join(PROJ, "figures/2025-05-28_run_03_decoders.npz"))
    t, h, b = d["time"], wrap_deg(d["heading"]), wrap_deg(d["bayes_map"])
    fig, ax = plt.subplots(figsize=(13, 4.2))
    ax.axvspan(0, 72, color="#f3e3a6", lw=0)
    ax.axvspan(772, t[-1], color="#cfcfcf", lw=0)
    ax.text(36, 200, "flashes", ha="center", fontsize=16, color=INK)
    ax.text(420, 200, "scene on, turned by the program", ha="center", fontsize=16, color=INK)
    ax.text((772 + t[-1]) / 2, 200, "dark", ha="center", fontsize=16, color=INK)
    line_no_wrap(ax, t, h, color=INK, lw=2, label="scene angle")
    ax.plot(t, b, ".", color=RED, ms=4, label="decoded")
    ax.set_ylim(-180, 180); ax.set_yticks([-180, 0, 180])
    ax.set_xlim(0, t[-1])
    ax.set_ylabel("angle (°)"); ax.set_xlabel("time (s)")
    ax.legend(loc="upper left", bbox_to_anchor=(1.0, 0.8), frameon=False, markerscale=3)
    save(fig, "run03_timeline.svg")


# 6. newest recording: dark blocks with the hidden scene turning (run_04)
def run04_dark():
    d = np.load(os.path.join(PROJ, "figures/2026-10-09_run_04_dark.npz"))
    t, h, b = d["time"], wrap_deg(d["heading"]), wrap_deg(d["bayes_map"])
    blocks = [(394, 474), (802, 882)]
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.2), sharey=True, gridspec_kw={"wspace": 0.08})
    for ax, (s, e) in zip(axes, blocks):
        m = (t > s - 110) & (t < e + 110)
        ax.axvspan(s, e, color="#cfcfcf", lw=0)
        ax.text((s + e) / 2, 200, "dark", ha="center", fontsize=16)
        line_no_wrap(ax, t[m], h[m], color=INK, lw=2, label="scene angle\n(hidden in the dark)")
        ax.plot(t[m], b[m], ".", color=RED, ms=5, label="decoded")
        ax.set_xlim(s - 110, e + 110)
        ax.set_xlabel("time (s)")
    axes[0].set_ylim(-180, 180); axes[0].set_yticks([-180, 0, 180]); axes[0].set_ylabel("angle (°)")
    axes[1].legend(loc="upper left", bbox_to_anchor=(1.0, 0.8), frameon=False, markerscale=3)
    save(fig, "run04_dark.svg")


if __name__ == "__main__":
    cv_schematic(); decoder_plots(); run03_timeline(); run04_dark(); swim(); rbm_colorbar()


# 7. colorbar for hidden_dark_run_04.png (copied from the analysis project's hidden_dark.py:
#    imshow(..., cmap="RdBu_r", vmin=-2.5, vmax=2.5) of z-scored hidden-unit activity)
def rbm_colorbar():
    fig = plt.figure(figsize=(1.0, 3.2))
    ax = fig.add_axes([0.05, 0.05, 0.22, 0.9])
    norm = matplotlib.colors.Normalize(-2.5, 2.5)
    cb = fig.colorbar(matplotlib.cm.ScalarMappable(norm=norm, cmap="RdBu_r"), cax=ax, ticks=[-2, 0, 2])
    cb.outline.set_visible(False)
    ax.tick_params(labelsize=15)
    cb.set_label("activity\n(z-score)", fontsize=15)
    save(fig, "rbm_colorbar.svg")
