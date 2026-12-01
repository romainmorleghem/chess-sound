"""Figures de la synthèse (fond blanc) à partir des simulations de la vidéo."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "scenes"))
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from qsim import fock_wigner, cat_wigner
import qdata

plt.rcParams.update({"font.size": 9, "font.family": "serif"})
CM = "RdBu_r"


def show(ax, W, ext, title):
    v = np.abs(W).max()
    ax.imshow(W, origin="lower", extent=ext, cmap=CM, norm=TwoSlopeNorm(0, -v, v), aspect="auto")
    ax.set_title(title, fontsize=9); ax.set_xticks([]); ax.set_yticks([])


g = np.linspace(-4, 4, 241); X, P = np.meshgrid(g, g)
fig, ax = plt.subplots(1, 4, figsize=(7.4, 1.95))
for n in range(4):
    show(ax[n], fock_wigner(n, X, P), (-4, 4, -4, 4), rf"$W_{n}$")
fig.tight_layout(); fig.savefig("fig/fock.pdf"); plt.close(fig)

gx = np.linspace(-5.5, 5.5, 261); gp = np.linspace(-3.2, 3.2, 161); X, P = np.meshgrid(gx, gp)
fig, ax = plt.subplots(1, 2, figsize=(7.0, 1.9))
show(ax[0], cat_wigner(2.5, X, P, 1.0), (-5.5, 5.5, -3.2, 3.2), "chat cohérent")
show(ax[1], cat_wigner(2.5, X, P, 0.0), (-5.5, 5.5, -3.2, 3.2), "après décohérence")
fig.tight_layout(); fig.savefig("fig/chat.pdf"); plt.close(fig)

d = qdata.pendulum(hbar=0.15)
fig, ax = plt.subplots(2, 3, figsize=(7.4, 3.4))
for j, t in enumerate((4, 12, 24)):
    k = int(np.searchsorted(d["t"], t))
    show(ax[0, j], d["Wc"][k], (-np.pi, np.pi, -2.6, 2.6), f"classique, $t={t}$")
    show(ax[1, j], d["Wq"][k], (-np.pi, np.pi, -2.6, 2.6), f"quantique, $t={t}$")
fig.tight_layout(); fig.savefig("fig/pendule.pdf"); plt.close(fig)

d = qdata.kerr()
fig, ax = plt.subplots(1, 5, figsize=(7.4, 1.7))
for j, (f, lab) in enumerate(((0.02, r"$0{,}02\,T$"), (1 / 8, r"$T/8$"), (1 / 6, r"$T/6$"), (1 / 4, r"$T/4$"), (1 / 2, r"$T/2$"))):
    show(ax[j], d["W"][int(np.searchsorted(d["f"], f))], (-6, 6, -6, 6), lab)
fig.tight_layout(); fig.savefig("fig/kerr.pdf"); plt.close(fig)

d = qdata.double_well()
fig, ax = plt.subplots(figsize=(4.0, 2.2))
ax.plot(d["t"], d["PR"], color="#C8901A", lw=1.8, label="quantique")
ax.plot(d["t"], d["PRc"], color="#2A9D8F", lw=1.5, label="nuage classique")
ax.set_xlabel("$t$"); ax.set_ylabel("probabilité à droite"); ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("fig/tunnel.pdf"); plt.close(fig)
print("ok")
