"""Figures de la synthèse (fond blanc, impression). Unités : m = ℓ = g = 1."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "font.family": "serif"})
GOLD, BLUE, RED, GREY, TEAL = "#C8901A", "#2F6DB5", "#C8442A", "#888888", "#2A9D8F"


def levels(ax, Es, **kw):
    th = np.linspace(-np.pi, np.pi, 400); P = np.linspace(-2.8, 2.8, 400)
    TT, PP = np.meshgrid(th, P)
    ax.contour(TT, PP, 0.5 * PP ** 2 - np.cos(TT), levels=Es, **kw)


def flow(th0, p0, ts, gamma=0.0):
    n = len(th0)
    f = lambda t, y: np.concatenate([y[n:], -np.sin(y[:n]) - gamma * y[n:]])
    s = solve_ivp(f, (0, ts[-1]), np.concatenate([th0, p0]), t_eval=ts, rtol=1e-9, atol=1e-11)
    return s.y[:n].T, s.y[n:].T


def area(x, y):
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


# 1. pendule : courbes de niveau, gradient et vitesse
fig, ax = plt.subplots(figsize=(5.6, 3.2))
levels(ax, [-0.9, -0.6, -0.2, 0.3, 0.7, 1.4, 2.0], colors=TEAL, linewidths=0.9)
levels(ax, [1.0], colors=RED, linewidths=1.4)
for th, p in ((0.9, 0.9), (-1.6, -0.6), (0.0, 1.6)):
    g = np.array([np.sin(th), p]); v = np.array([p, -np.sin(th)])
    ax.annotate("", (th + 0.45 * g[0], p + 0.45 * g[1]), (th, p), arrowprops=dict(arrowstyle="->", color=RED, lw=1.5))
    ax.annotate("", (th + 0.45 * v[0], p + 0.45 * v[1]), (th, p), arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.5))
    ax.plot(th, p, "o", color=GOLD, ms=4)
ax.set_xlabel(r"$\theta$"); ax.set_ylabel(r"$p$"); ax.set_xlim(-np.pi, np.pi)
ax.set_title(r"$H=p^2/2-\cos\theta$ : $\nabla H$ (rouge) et $X_H$ (bleu)", fontsize=10)
fig.tight_layout(); fig.savefig("fig/pendule.pdf"); plt.close(fig)

# 2. Liouville : une tache s'étire, aire constante ; frottement : aire → 0
u = np.linspace(0, 2 * np.pi, 800, endpoint=False)
th0, p0 = 1.6 + 0.35 * np.cos(u), 0.3 + 0.35 * np.sin(u)
ts = np.linspace(0, 16, 1601)
fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.5), gridspec_kw=dict(width_ratios=[1, 1, 0.9]))
for ax, gam, col, tit in ((axs[0], 0.0, GOLD, "hamiltonien"), (axs[1], 0.35, RED, "avec frottement")):
    TH, P = flow(th0, p0, ts, gam)
    levels(ax, [-0.6, 0.0, 0.6, 1.0, 1.6], colors=GREY, linewidths=0.5)
    for k, a in ((0, 0.25), (400, 0.45), (1600, 0.8)):
        ax.fill(TH[k], P[k], color=col, alpha=a, lw=0)
    ax.set_title(tit, fontsize=10); ax.set_xlim(-np.pi, np.pi); ax.set_ylim(-2.6, 2.6); ax.set_xlabel(r"$\theta$")
    A = [area(TH[k], P[k]) / area(th0, p0) for k in range(0, 1601, 20)]
    axs[2].plot(ts[::20], A, color=col, lw=1.8)
axs[0].set_ylabel(r"$p$")
axs[2].set_xlabel(r"$t$"); axs[2].set_title("aire / aire initiale", fontsize=10); axs[2].set_ylim(0, 1.15)
fig.tight_layout(); fig.savefig("fig/liouville.pdf"); plt.close(fig)

# 3. transformée de Legendre : écart maximal
f = lambda q: 0.5 * q * q + 0.3
q = np.linspace(-0.4, 2.8, 200); p = 1.4
fig, ax = plt.subplots(figsize=(3.6, 2.8))
ax.plot(q, f(q), color="k", lw=1.6, label=r"$f$")
ax.plot(q, p * q, color=RED, lw=1.4, label=r"$q\mapsto pq$")
ax.plot([p, p], [f(p), p * p], color="#7A3DB8", lw=3, label=r"$g(p)$")
ax.plot(q, f(p) + p * (q - p), "--", color=GOLD, lw=1)
ax.set_xlabel(r"$q$"); ax.legend(frameon=False, fontsize=9); ax.set_ylim(-0.5, 4.2)
fig.tight_layout(); fig.savefig("fig/legendre.pdf"); plt.close(fig)
print("figures ok")
