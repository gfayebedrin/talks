"""RBM hidden units around the two dark blocks of 2026-10-09 run_04, with plain labels for the HDC deck.

Same computation as hidden_dark.py in ~/Science/Guillaume/DanionellaHeadDirection (level change in the dark
vs lit flanks with a shifted-block null and BH 0.05; template decoding from the angle-tuned units of mi.py),
copied here so that only the figure changes. Nothing is written to the analysis project.
Run with the lsprep env:  ~/.local/bin/miniforge3/envs/lsprep/bin/python make_rbm_dark.py
Heatmap: only the groups whose level changes in the dark, sorted from most up to most down.
Writes rbm_dark_run_04.svg next to this file.
"""
import os
import sys

import h5py
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.expanduser("~/Science/Guillaume/DanionellaHeadDirection")
RUN = "data/2026-10-09/run_04"
sys.path.insert(0, PROJ)
os.chdir(PROJ)
from dark import blocks, dark_mask  # noqa: E402
from mi import bh  # noqa: E402

PAD_S, POST0_S, N_NULL, N_ANG = 120.0, 30.0, 1000, 12
INK, RED, PURPLE = "#272d31", "#c0392b", "#7d3c98"
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Inter", "DejaVu Sans"], "font.size": 19,
    "axes.spines.top": False, "axes.spines.right": False, "svg.fonttype": "none",
})


def compute():
    tag = "_".join(RUN.split("/")[-2:])
    rbm = sorted(f for f in os.listdir(os.path.join(RUN, "RBM")) if f.startswith("dRBM_"))[0]
    with h5py.File(os.path.join(RUN, "RBM", rbm), "r") as f:
        t = f["Danionella/time"][()]
        H = f["brainRBM/translated_spikes"][()]
        tv = f["Danionella/training_volumes"][()]
    with h5py.File(os.path.join(RUN, "combined.h5"), "r") as f:
        tc = f["Data/Brain/time"][()]
        oris = f["Data/Behaviour/oris"][()]
    ang = np.deg2rad(oris)
    dt = np.mean(np.diff(t))
    win = np.zeros(len(t), bool)
    win[tv - 1 if tv.min() >= 1 else tv] = True
    lo, hi = np.flatnonzero(win)[[0, -1]]
    sl = slice(lo, hi + 1)
    t, H, ang, dark = t[sl], H[sl], ang[sl], dark_mask(RUN, tc)[sl]
    T, M = H.shape
    Z = gaussian_filter1d(H, 1 / dt, axis=0)
    Z = (Z - Z.mean(0)) / np.maximum(Z.std(0), 1e-9)
    blk = blocks(dark)
    pad, p0 = int(PAD_S / dt), int(POST0_S / dt)

    def effect(d):
        lit = np.zeros(T, bool)
        for s, e in blocks(d):
            lit[max(0, s - pad):s] = True
            lit[min(T, e + p0):min(T, e + pad)] = True
        return Z[d].mean(0) - Z[lit & ~d].mean(0)

    obs = effect(dark)
    rng = np.random.default_rng(0)
    ms = int(60 / dt)
    null = np.array([effect(np.roll(dark, rng.integers(ms, T - ms))) for _ in range(N_NULL)])
    p = (np.sum(np.abs(null) >= np.abs(obs), 0) + 1) / (N_NULL + 1)
    sig = bh(p)
    tuned = np.flatnonzero(np.load(f"figures/{tag}_mi.npz")["hidden_sig"])

    abin = np.minimum(((oris[sl] % 360) // (360 / N_ANG)).astype(int), N_ANG - 1)
    centres = np.deg2rad((np.arange(N_ANG) + 0.5) * 360 / N_ANG)
    dec, rbest = np.full(T, np.nan), np.full(T, np.nan)
    X = Z[:, tuned]
    for s, e in blk:
        a, b = max(0, s - pad), min(T, e + pad)
        tr = ~dark.copy()
        tr[max(0, a - int(10 / dt)):min(T, b + int(10 / dt))] = False
        tmpl = np.array([X[tr & (abin == k)].mean(0) for k in range(N_ANG)])
        tmpl = (tmpl - tmpl.mean(1, keepdims=True)) / tmpl.std(1, keepdims=True)
        x = X[a:b]
        x = (x - x.mean(1, keepdims=True)) / np.maximum(x.std(1, keepdims=True), 1e-9)
        R = x @ tmpl.T / len(tuned)
        top = np.argsort(-R, 1)[:, :3]
        w = np.clip(np.take_along_axis(R, top, 1), 0, None) + 1e-9
        dec[a:b] = np.angle((w * np.exp(1j * centres[top])).sum(1))
        rbest[a:b] = R.max(1)

    # heatmap rows: only the groups that change in the dark, more active first, then less active
    show = np.flatnonzero(sig)
    show = show[np.argsort(-obs[show])]
    n_up = int((obs[show] > 0).sum())
    return dict(t=t, Z=Z, ang=ang, blk=blk, pad=pad, dt=dt, show=show, n_up=n_up,
                n_both=int(np.isin(show, tuned).sum()), n_tuned=len(tuned), dec=dec, rbest=rbest, T=T)


def plot(d):
    t, Z, ang, show, dt = d["t"], d["Z"], d["ang"], d["show"], d["dt"]
    fig, axs = plt.subplots(3, 2, figsize=(13, 8.2), gridspec_kw=dict(height_ratios=[3, 1.2, 1], hspace=0.28, wspace=0.08))
    for i, (s, e) in enumerate(d["blk"]):
        a, b = max(0, s - d["pad"]), min(d["T"], e + d["pad"])
        t0, t1, ts, te = t[a], t[b - 1], t[s], t[e - 1] + dt
        ax = axs[0, i]
        im = ax.imshow(Z[a:b, show].T, aspect="auto", cmap="RdBu_r", vmin=-2.5, vmax=2.5,
                       extent=[t0, t1, len(show), 0], interpolation="nearest")
        for x in (ts, te):
            ax.axvline(x, color="k", lw=1.2)
        ax.axhline(d["n_up"], color="k", lw=1, ls="--")
        ax.text((ts + te) / 2, -1.5, "dark", ha="center", va="bottom", fontsize=20)
        ax.set_yticks([]); ax.set_xticks([])
        ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False)
        if i == 0:
            ax.text(t0 - 8, d["n_up"] / 2, "more active\nin the dark", ha="right", va="center", fontsize=19)
            ax.text(t0 - 8, (d["n_up"] + len(show)) / 2, "less active\nin the dark", ha="right", va="center", fontsize=19)
        ax = axs[1, i]
        ax.axvspan(ts, te, color="0.85", lw=0)
        ax.plot(t[a:b], np.rad2deg(ang[a:b] + np.pi) % 360 - 180, ".", color=INK, ms=2.5, label="scene angle")
        ax.plot(t[a:b], np.rad2deg(d["dec"][a:b]), ".", color=RED, ms=2.5, label="angle read from the\nangle-tuned groups")
        ax.set_ylim(-180, 180); ax.set_yticks([-180, 0, 180]); ax.set_xlim(t0, t1); ax.set_xticks([])
        ax = axs[2, i]
        ax.axvspan(ts, te, color="0.85", lw=0)
        ax.plot(t[a:b], d["rbest"][a:b], color=PURPLE, lw=1.2)
        ax.set_ylim(0, 1); ax.set_yticks([0, 0.5, 1]); ax.set_xlim(t0, t1)
        ax.set_xlabel("time (s)")
        if i == 1:
            for r in (1, 2):
                axs[r, i].set_yticklabels([])
    axs[1, 0].set_ylabel("angle (°)")
    axs[2, 0].set_ylabel("looks like a\nlit heading")
    axs[1, 1].legend(loc="upper left", bbox_to_anchor=(1.01, 1.05), frameon=False, markerscale=5, fontsize=18)
    cax = fig.add_axes([0.915, 0.62, 0.012, 0.22])
    cb = fig.colorbar(im, cax=cax, ticks=[-2, 0, 2])
    cb.outline.set_visible(False)
    cb.set_label("activity (z-score)", fontsize=18)
    fig.savefig(os.path.join(HERE, "rbm_dark_run_04.svg"), bbox_inches="tight", facecolor="white")


if __name__ == "__main__":
    plot(compute())
