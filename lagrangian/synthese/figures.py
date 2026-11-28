"""Figures de la synthèse (fond blanc, impression)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "font.family": "serif"})
GOLD, BLUE, RED, GREY, TEAL = "#C8901A", "#2F6DB5", "#C8442A", "#888888", "#2A9D8F"

# 1. lancer vertical : chemins variés et S(ε)
g, T = 9.81, 1.0
t = np.linspace(0, T, 600)
y0, v0 = 0.5 * g * t * (T - t), 0.5 * g * (T - 2 * t)
eta, deta = np.sin(np.pi * t / T), np.pi / T * np.cos(np.pi * t / T)
S = lambda e: np.trapezoid(0.5 * (v0 + e * deta) ** 2 - g * (y0 + e * eta), t)
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.6))
for e in np.linspace(-0.6, 0.6, 7):
    ax[0].plot(t, y0 + e * eta, color=GOLD if e == 0 else GREY, lw=2.2 if e == 0 else 0.9)
ax[0].set_xlabel("$t$"); ax[0].set_ylabel("$y_\\varepsilon(t)$"); ax[0].set_title("chemins à extrémités fixes", fontsize=10)
E = np.linspace(-1, 1, 200)
ax[1].plot(E, [S(e) - S(0) for e in E], color=BLUE, lw=2)
ax[1].plot(0, 0, "o", color=GOLD)
ax[1].set_xlabel("$\\varepsilon$"); ax[1].set_ylabel("$S(\\gamma_\\varepsilon)-S(\\gamma)$"); ax[1].set_title("action stationnaire en $\\varepsilon=0$", fontsize=10)
fig.tight_layout(); fig.savefig("fig/action.pdf"); plt.close(fig)

# 2. oscillateur : minimum si T < π/ω, point-selle sinon (variation η = sin(πt/T))
fig, ax = plt.subplots(figsize=(4.2, 2.6))
w = 1.0
for TT, col, lab in ((2.0, BLUE, "$T=2 < \\pi/\\omega$ : minimum"), (4.5, RED, "$T=4{,}5 > \\pi/\\omega$ : maximum dans cette direction")):
    k = 0.5 * ((np.pi / TT) ** 2 - w ** 2) * TT / 2          # δ²S/ε² pour m = 1
    ax.plot(E, k * E ** 2, color=col, lw=2, label=lab)
ax.axhline(0, color=GREY, lw=0.6); ax.set_xlabel("$\\varepsilon$"); ax.set_ylabel("$S(\\gamma_\\varepsilon)-S(\\gamma)$")
ax.legend(frameon=False, fontsize=8); fig.tight_layout(); fig.savefig("fig/oscillateur.pdf"); plt.close(fig)

# 3. portrait de phase du pendule (g/ℓ = 1)
fig, ax = plt.subplots(figsize=(5.0, 3.0))
th, om = np.meshgrid(np.linspace(-np.pi, np.pi, 400), np.linspace(-3, 3, 400))
Hn = 0.5 * om ** 2 - np.cos(th)
cs = ax.contour(th, om, Hn, levels=np.linspace(-0.95, 2.2, 14), cmap="coolwarm", linewidths=1.1)
ax.contour(th, om, Hn, levels=[1.0], colors="k", linewidths=1.6)
ax.set_xlabel("$\\theta$"); ax.set_ylabel("$\\dot\\theta$")
ax.set_xticks([-np.pi, 0, np.pi]); ax.set_xticklabels(["$-\\pi$", "0", "$\\pi$"])
ax.set_title("niveaux de $E=\\frac{1}{2}\\dot\\theta^2-\\cos\\theta$ dans $TS^1$ (séparatrice en noir)", fontsize=9)
fig.tight_layout(); fig.savefig("fig/pendule.pdf"); plt.close(fig)

# 4. Kepler : potentiel effectif et orbite
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.7))
r = np.linspace(0.25, 6, 400); l2 = 1.0
Veff = l2 / (2 * r ** 2) - 1 / r
ax[0].plot(r, Veff, color=BLUE, lw=2); ax[0].axhline(0, color=GREY, lw=0.6)
for Ev, col, lab in ((-0.35, TEAL, "$E<0$ : lié"), (0.2, RED, "$E>0$ : non lié")):
    ok = Veff <= Ev
    ax[0].plot(r[ok], np.full(ok.sum(), Ev), color=col, lw=1.6, label=lab)
ax[0].set_ylim(-0.6, 0.6); ax[0].set_xlabel("$r$"); ax[0].set_ylabel("$V_{\\mathrm{eff}}(r)$"); ax[0].legend(frameon=False, fontsize=8)
e, a = 0.6, 1.0
M = np.linspace(0, 2 * np.pi, 721); Ea = M.copy()
for _ in range(40):
    Ea = M + e * np.sin(Ea)
x, y = a * (np.cos(Ea) - e), a * np.sqrt(1 - e * e) * np.sin(Ea)
ax[1].plot(x, y, color=GREY, lw=1)
for j, i0 in enumerate(range(0, 720, 120)):
    idx = np.arange(i0, i0 + 61)
    ax[1].fill(np.r_[0, x[idx]], np.r_[0, y[idx]], color=plt.cm.viridis(j / 6), alpha=0.6, lw=0)
ax[1].plot(0, 0, "o", color=GOLD, ms=8); ax[1].set_aspect("equal"); ax[1].axis("off")
ax[1].set_title("aires égales en temps égaux", fontsize=10)
fig.tight_layout(); fig.savefig("fig/kepler.pdf"); plt.close(fig)
print("ok")
