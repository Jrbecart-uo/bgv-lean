#!/usr/bin/env python3
"""Figures for the README. Run:  uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
Each figure is drawn from the formulas proved in the Lean files; the numerical inputs
(measured amplitude A_s, slow-roll relations, instant reheating) are modelling assumptions."""
import math, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, ORANGE = "#257de0", "#f47230"          # categorical slots 1, 2 (validated, light surface)
INK, INK2, GRID, FILL = "#191919", "#666666", "#e3e3e3", "#f2f2f2"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": INK2,
    "axes.edgecolor": GRID, "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.axisbelow": True, "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 200,
})

def title(fig, main, sub):
    fig.text(0.06, 0.955, main, fontsize=14, fontweight="bold", ha="left", va="top")
    fig.text(0.06, 0.905, sub, fontsize=10.5, color=INK2, ha="left", va="top")

# ---------------------------------------------------------------- 1. the barrier (Quantum.lean)
def fig_barrier():
    x = np.linspace(0, 1.45, 600)                       # x = H a
    U = x**2 * (1 - x**2)                               # U in units of (3 pi / 2 G H)^2
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8, 6.4), sharex=True,
                                 gridspec_kw={"height_ratios": [1, 1], "hspace": 0.16})
    fig.subplots_adjust(top=0.81, left=0.10, right=0.96, bottom=0.13)
    title(fig, "A universe from nothing: tunnelling through a barrier",
          "Closed universe of radius a with vacuum energy.\nTop: the barrier U(a). Bottom: the two proposed wave functions.")
    a1.axvspan(0, 1, color=FILL, lw=0)
    a1.plot(x, U, color=INK, lw=2)
    a1.axhline(0, color=INK2, lw=0.8)
    a1.set_ylim(-0.75, 0.42); a1.set_ylabel("barrier  U(a)")
    a1.text(0.36, -0.22, "forbidden region\n(no classical universe this small)", ha="center", va="center", fontsize=10, color=INK2)
    a1.text(1.25, 0.36, "classical universe:\nthe closed bounce\na = cosh(Ht)/H", ha="center", va="top", fontsize=10, color=INK2)
    a1.annotate("turning point a = 1/H\n= smallest size of the bounce", xy=(1, 0), xytext=(0.62, -0.50),
                fontsize=10, color=INK, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    # wave functions under the barrier, schematic exponent (the real one is ~1e11)
    S0 = 3.0
    xb = np.linspace(0, 1, 300)
    S = S0 * (1 - (1 - xb**2) ** 1.5)                   # Quantum.action_deriv
    a2.axvspan(0, 1, color=FILL, lw=0)
    a2.plot(xb, np.exp(S - S0), color=BLUE, lw=2)
    a2.plot(xb, np.exp(-S), color=ORANGE, lw=2)
    a2.text(0.04, 0.245, "no-boundary (Hartle–Hawking):\ngrows through the barrier", fontsize=10, color=INK, ha="left", va="center")
    a2.plot([0.30, 0.42], [0.17, 0.125], color=BLUE, lw=0.8)
    a2.text(0.42, 0.90, "tunnelling (Vilenkin):\ndecays through the barrier", fontsize=10, color=INK, ha="left", va="center")
    a2.plot([0.41, 0.31], [0.90, 0.80], color=ORANGE, lw=0.8)
    a2.text(1.24, 0.5, "beyond the barrier both\nbecome waves describing\nan expanding universe", ha="center", va="center", fontsize=10, color=INK2)
    a2.set_ylim(0, 1.08); a2.set_ylabel("|ψ| under the barrier\n(each scaled to peak at 1)")
    a2.set_xlabel("radius of the universe, in units of 1/H")
    a2.set_xlim(0, 1.45)
    fig.text(0.06, 0.012, "Schematic: the true exponent is about 10¹¹, so the real curves are far steeper.\nShapes follow the Lean-checked action S(a).",
             fontsize=8.5, color=INK2)
    fig.savefig(os.path.join(OUT, "barrier.png")); plt.close(fig)

# ---------------------------------------------------------------- 2. opposite preferences
AS, NC = 2.1e-9, 60.0
def S_quad(N): return 2 * NC**2 / (AS * N)              # de Sitter entropy at the start, V = m^2 phi^2/2

def fig_weights():
    N = np.linspace(61, 69, 200)
    d = (S_quad(N) - S_quad(61.0)) / math.log(10) / 1e9  # log10 weight relative to N = 61, in units of 1e9
    fig, ax = plt.subplots(figsize=(8, 5.2))
    fig.subplots_adjust(top=0.78, left=0.11, right=0.80, bottom=0.19)
    title(fig, "The two proposals want opposite things",
          "Relative weight of a universe, by how long inflation lasted.\nVertical scale: powers of ten, in billions.")
    ax.plot(N, d, color=BLUE, lw=2); ax.plot(N, -d, color=ORANGE, lw=2)
    ax.axhline(0, color=INK2, lw=0.8)
    ax.text(69.1, d[-1], "no-boundary\n(Hartle–Hawking)", va="center", fontsize=10, color=INK)
    ax.text(69.1, -d[-1], "tunnelling\n(Vilenkin)", va="center", fontsize=10, color=INK)
    ax.axvline(61 + 2.76, color=INK2, lw=0.9, ls=(0, (4, 3)))
    ax.text(61 + 2.76 + 0.1, 2.75, "as flat as we observe\n(|Ω_K| < 0.004)", fontsize=9.5, color=INK2, va="top")
    ax.text(61.05, 2.75, "shortest inflation\nthat covers our horizon", fontsize=9.5, color=INK2, va="top")
    ax.annotate("10^(−1.1 billion)", xy=(61 + 2.76, (S_quad(63.76) - S_quad(61)) / math.log(10) / 1e9), xytext=(65.2, -0.55),
                fontsize=10, color=INK, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    ax.set_xlim(61, 69); ax.set_ylim(-3, 3)
    ax.set_xlabel("total e-folds of inflation"); ax.set_ylabel("log₁₀ of relative weight  (× 10⁹)")
    fig.text(0.06, 0.012, "Quadratic potential normalised to the measured fluctuation amplitude; the Starobinsky plateau gives the same slope.\nWeights: exp(±S), with S the horizon entropy at the start of inflation.",
             fontsize=8.5, color=INK2)
    fig.savefig(os.path.join(OUT, "weights.png")); plt.close(fig)

# ---------------------------------------------------------------- 3. the curvature window (Curvature.lean)
def fig_curvature():
    x = np.linspace(0.05, 8, 400)                       # extra e-folds beyond N*
    om = 1 / (np.exp(2 * x) - 1)                        # Curvature.omega_efolds, with X = e^{2N*}
    fig, ax = plt.subplots(figsize=(8, 5.2))
    fig.subplots_adjust(top=0.78, left=0.11, right=0.95, bottom=0.19)
    title(fig, "A closed universe is visible only in a narrow window",
          "Curvature left today, by how much longer than the minimum inflation lasted\n(closed bounce, then inflation).")
    ax.axvspan(0, 2.76, color=FILL, lw=0)
    ax.plot(x, om, color=BLUE, lw=2)
    for y, lab in ((4e-3, "today's limit (about 2σ)"), (1e-3, "next-generation surveys"), (1e-4, "floor set by primordial fluctuations")):
        ax.axhline(y, color=INK2, lw=0.9, ls=(0, (4, 3)))
        ax.text(7.95, y * 1.25, lab, ha="right", va="bottom", fontsize=9.5, color=INK2)
        ax.plot([0.5 * math.log(1 + 1 / y)], [y], "o", ms=7, color=BLUE, mec="white", mew=2)
        ax.text(0.5 * math.log(1 + 1 / y) - 0.12, y / 1.35, f"{0.5 * math.log(1 + 1 / y):.1f} e-folds", fontsize=9.5, color=INK, va="top", ha="right")
    ax.text(1.38, 6e-1, "already excluded\nby observation", ha="center", fontsize=9.5, color=INK2)
    ax.set_yscale("log"); ax.set_ylim(1e-6, 3); ax.set_xlim(0, 8)
    ax.set_xlabel("extra e-folds of inflation beyond the minimum (about 61)")
    ax.set_ylabel("curvature today  |Ω_K|")
    fig.text(0.06, 0.012, "|Ω_K| = 1/(e^{2N} − 1), rescaled to today. It never reaches zero.\nLatest measurement: Ω_K = +0.0023 ± 0.0011 (DESI 2025 with CMB), which is on the open side.",
             fontsize=8.5, color=INK2)
    fig.savefig(os.path.join(OUT, "curvature.png")); plt.close(fig)

# ---------------------------------------------------------------- 4. the map of exits (Exits.lean)
def fig_exits():
    fig, ax = plt.subplots(figsize=(8, 6.2)); ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 100)
    fig.subplots_adjust(top=0.84, left=0.03, right=0.97, bottom=0.03)
    title(fig, "If the universe had no beginning, what must be true instead?",
          "Homogeneous universes obeying general relativity.\nThe top two rows are kernel-checked theorems; the bottom row adds stated modelling assumptions.")
    def box(x, y, w, h, head, body, strong=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.6", fc="white" if not strong else FILL,
                                    ec=INK if strong else INK2, lw=1.4 if strong else 1.0))
        ax.text(x + w / 2, y + h - 3.2, head, ha="center", va="top", fontsize=10.5, fontweight="bold", color=INK)
        ax.text(x + w / 2, y + h - 9.5, body, ha="center", va="top", fontsize=9.3, color=INK2, linespacing=1.35)
    def arrow(x1, y1, x2, y2):
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=12, lw=1.0, color=INK2))
    box(25, 77, 50, 19, "The universe is expanding today", "Borde–Guth–Vilenkin: its past cannot be\nextended forever. It had a beginning, unless…", strong=True)
    box(1, 40, 30, 27, "Exit 1: flat or open space", "needs ρ + P < 0\nat some past time\n(exotic energy drives\na bounce)")
    box(35, 40, 30, 27, "Exit 2: closed space", "needs positive curvature\nand vacuum-like energy\n(ρ + 3P ≤ 0)\nat the bounce")
    box(69, 40, 30, 27, "Exit 3: other physics", "not homogeneous,\nor general relativity fails,\nor the edge is not\na real end")
    for x in (16, 50, 84): arrow(50, 76.2, x, 67.8)
    box(1, 4, 30, 25, "What it costs", "if quantum fields limit\nnegative energy, the bounce\nlasts tens of Planck times:\nquantum gravity decides")
    box(35, 4, 30, 25, "Can we see it?", "only if inflation lasted\nat most ~3 to 5 e-folds\nbeyond the minimum;\ndata lean the other way")
    box(69, 4, 30, 25, "The quantum door", "tunnelling from nothing\ninto the closed bounce:\ntwo proposals with\nopposite predictions")
    for x in (16, 50, 84): arrow(x, 40, x, 29.8)
    fig.savefig(os.path.join(OUT, "exits.png")); plt.close(fig)

if __name__ == "__main__":
    fig_barrier(); fig_weights(); fig_curvature(); fig_exits()
    print("wrote barrier.png, weights.png, curvature.png, exits.png in", OUT)
