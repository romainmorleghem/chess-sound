"""Figure de synthèse v2 → prototypes/fig/p_v2.png"""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "video" / "scenes"))
import pisim as ps  # noqa: E402

hb, s0 = 0.1, 0.1
X = np.linspace(-8, 8, 1601)
fig, A = plt.subplots(2, 2, figsize=(15, 10))
# 1 — 2, 3, 4, 10 fentes
for k, n in enumerate((2, 3, 4, 10)):
    I = abs(ps.walls_amplitude([ps.slits(n, 0.4, 1.2)], [5, 6], X, hb, s0)) ** 2
    A[0, 0].plot(X, I / I.max() + 1.2 * k, lw=1.5, label=f"{n} fentes")
A[0, 0].set_title("1 mur : intensité au détecteur (somme sur les fentes = formule exacte à 1e−14)"); A[0, 0].legend(loc="upper right")
A[0, 0].set_xlabel("X")
# 2 — 3 murs, chemins brisés par les centres des trous
walls = [ps.slits(3, 0.4, 1.5), ps.slits(4, 0.4, 1.3), ps.slits(5, 0.4, 1.1)]
z = np.cumsum([0, 3, 3, 3, 4])
ax = A[0, 1]
for zi, w in zip(z[1:-1], walls):
    ax.plot([zi, zi], [-4, 4], color="0.3", lw=4)
    for a, b in w:
        ax.plot([zi, zi], [a, b], color="w", lw=5)
rng = np.random.default_rng(0)
from itertools import product
seqs = list(product(range(3), range(4), range(5)))
for s in seqs:
    pts = [0] + [np.mean(walls[k][s[k]]) for k in range(3)] + [rng.uniform(-3, 3)]
    ax.plot(z, pts, lw=0.6, alpha=0.5)
I = abs(ps.walls_amplitude(walls, [3, 3, 3, 4], X, hb, s0)) ** 2
ax.plot(z[-1] + 2.5 * I / I.max(), X, "k", lw=1.5)
ax.set_ylim(-4, 4); ax.set_title("3 murs : 3 × 4 × 5 = 60 séquences de trous, intensité au détecteur (droite)")
ax.set_xlabel("z (≡ temps)")
# 3 — des trous partout → particule libre
ex = abs(ps.free_gauss(X, 13, hb, s0)) ** 2
for f in (0.5, 0.9, 0.99):
    wall = ps.slits(96, 0.25 * f, 0.25)
    I = abs(ps.walls_amplitude([wall] * 3, [3, 3, 3, 4], X, hb, s0)) ** 2
    A[1, 0].plot(X, I, lw=1.2, label=f"fraction ouverte {f}")
A[1, 0].plot(X, ex, "k--", lw=2, label="particule libre (exact)"); A[1, 0].legend(); A[1, 0].set_xlabel("X")
A[1, 0].set_title("3 murs de plus en plus troués → particule libre")
# 4 — tir parabolique : chemins colorés par la phase, tube
g, t, xa, xb, N = 9.8, 2.0, 0.0, 0.0, 64
ts = np.linspace(0, t, N + 1); xc = ps.parabola(xa, xb, t, ts, g)
modes = np.array([np.sin(np.pi * j * ts / t) for j in range(1, 6)])
co = rng.normal(size=(300, 5)) * 3.0 / np.arange(1, 6) * rng.uniform(0, 1, (300, 1))
P = xc + co @ modes
e = t / N
S = lambda Q: np.sum(np.diff(Q, axis=-1) ** 2, -1) / (2 * e) - e * np.sum(g * (Q[..., 1:] + Q[..., :-1]) / 2, -1)
ph = (S(P) - S(xc)) / 0.3
for k in np.argsort(-abs(ph)):
    A[1, 1].plot(ts, P[k], color=plt.cm.RdBu_r(0.5 + 0.5 * np.cos(ph[k])), lw=0.7, alpha=0.7)
w = np.sqrt(2 * np.pi * 0.3 * ts * (t - ts) / t)        # 1re zone de Fresnel (indépendante de g)
A[1, 1].plot(ts, xc, "k", lw=2.5); A[1, 1].plot(ts, xc + w, "k--"); A[1, 1].plot(ts, xc - w, "k--")
A[1, 1].set_title("tir parabolique (ħ = 0.3) : seuls les chemins proches de la parabole sont en phase (rouge)")
A[1, 1].set_xlabel("t"); A[1, 1].set_ylabel("hauteur")
fig.tight_layout(); fig.savefig(HERE / "fig" / "p_v2.png", dpi=85)
