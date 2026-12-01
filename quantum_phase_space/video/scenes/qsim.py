"""Simulations numériques : fonctions de Wigner, Schrödinger (split-step FFT), ensembles classiques, Fock, chats, Kerr.

Conventions : m = 1, ħ explicite. W(x, p) = (1/πħ) ∫ ψ*(x+y) ψ(x−y) e^{2ipy/ħ} dy, ∫∫ W = 1, ∫ W dp = |ψ(x)|².
Les calculs coûteux sont mis en cache (npz) dans media/qps_cache.
"""
import hashlib
from pathlib import Path

import numpy as np
from scipy.special import eval_hermite, eval_laguerre, gammaln
from scipy.ndimage import gaussian_filter, map_coordinates

CACHE = Path(__file__).resolve().parents[3] / "media" / "qps_cache"


def cached(name, fn, **kw):
    """Calcule fn(**kw) une fois et garde le résultat (dict de tableaux) dans un npz."""
    key = hashlib.sha1((name + repr(sorted(kw.items()))).encode()).hexdigest()[:12]
    path = CACHE / f"{name}_{key}.npz"
    if path.exists():
        return dict(np.load(path))
    out = fn(**kw)
    CACHE.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(path, **out)
    return out


# ---------------------------------------------------------------- Wigner sur grille
def wigner(psi, x, hbar, xs, ps, M=None):
    """W(x, p) aux points (xs × ps) de la fonction d'onde psi échantillonnée sur la grille régulière x.

    Corrélation C[n, k] = ψ*(x_{n+k}) ψ(x_{n−k}), puis FFT en k : W(x_n, p_j) = (dx/πħ) Σ_k C e^{2i p_j k dx/ħ}.
    Les y = k dx donnent p_j = πħ f_j / dx (f_j fréquences FFT). On interpole ensuite sur (xs, ps).
    """
    N = len(x); dx = x[1] - x[0]
    M = M or 4 * N
    K = M // 2
    k = np.arange(-K, K)
    n = np.arange(N)[:, None]
    i1, i2 = n + k[None, :], n - k[None, :]
    ok = (i1 >= 0) & (i1 < N) & (i2 >= 0) & (i2 < N)
    C = np.where(ok, np.conj(psi[np.clip(i1, 0, N - 1)]) * psi[np.clip(i2, 0, N - 1)], 0)
    C = np.fft.ifftshift(C, axes=1)                      # k = 0 en tête pour la FFT
    F = np.fft.fft(C, axis=1)                            # Σ_k C e^{-2πi f k}
    f = np.fft.fftfreq(M)
    Wg = (F.real * dx / (np.pi * hbar))
    pg = -np.pi * hbar * f / dx                          # e^{-2πi f k} = e^{2i p k dx/ħ}  ⇒  p = −πħ f / dx
    order = np.argsort(pg)
    pg, Wg = pg[order], Wg[:, order]
    # interpolation bilinéaire sur la grille d'affichage
    XI = np.interp(xs, x, np.arange(N))
    PI_ = np.interp(ps, pg, np.arange(len(pg)))
    XX, PP = np.meshgrid(XI, PI_, indexing="xy")         # tableau (len(ps), len(xs)) : ligne = p
    return map_coordinates(Wg, [XX, PP], order=1, mode="constant")


# ---------------------------------------------------------------- Schrödinger
def split_step(psi0, x, V, hbar, dt, nsteps, every):
    """iħ ψ_t = −ħ²/2 ψ_xx + V ψ sur grille périodique, Strang splitting. Renvoie les états tous les `every` pas."""
    dx = x[1] - x[0]
    kk = 2 * np.pi * np.fft.fftfreq(len(x), d=dx)
    half = np.exp(-0.5j * V * dt / hbar)
    kin = np.exp(-0.5j * hbar * kk ** 2 * dt)
    psi = psi0.astype(complex).copy()
    out = [psi.copy()]
    for s in range(1, nsteps + 1):
        psi = half * np.fft.ifft(kin * np.fft.fft(half * psi))
        if s % every == 0:
            out.append(psi.copy())
    return np.array(out)


def coherent_packet(x, x0, p0, hbar, omega=1.0):
    """Paquet gaussien minimal (état cohérent de l'oscillateur de pulsation omega)."""
    s2 = hbar / omega
    g = np.exp(-(x - x0) ** 2 / (2 * s2) + 1j * p0 * (x - x0) / hbar)
    return g / np.sqrt(np.sum(abs(g) ** 2) * (x[1] - x[0]))


# ---------------------------------------------------------------- ensembles classiques
def classical_cloud(x0, p0, hbar, n, force, T, nframes, omega=1.0, seed=0):
    """Points tirés de la Wigner (gaussienne) initiale, transportés par un leapfrog (symplectique)."""
    rng = np.random.default_rng(seed)
    sx, sp = np.sqrt(hbar / (2 * omega)), np.sqrt(hbar * omega / 2)
    X = x0 + sx * rng.standard_normal(n); P = p0 + sp * rng.standard_normal(n)
    sub = 20
    dt = T / (nframes - 1) / sub
    Xs, Ps = [X.copy()], [P.copy()]
    for f in range(nframes - 1):
        for _ in range(sub):
            P += 0.5 * dt * force(X); X += dt * P; P += 0.5 * dt * force(X)
        Xs.append(X.copy()); Ps.append(P.copy())
    return np.array(Xs), np.array(Ps)


def density(X, P, xs, ps, blur=1.2):
    """Histogramme lissé du nuage, normalisé comme une densité de probabilité (même échelle que W)."""
    H, _, _ = np.histogram2d(P, X, bins=[len(ps), len(xs)], range=[[ps[0], ps[-1]], [xs[0], xs[-1]]])
    H = gaussian_filter(H, blur)
    cell = (xs[-1] - xs[0]) / (len(xs) - 1) * (ps[-1] - ps[0]) / (len(ps) - 1)
    return H / (len(X) * cell)


# ---------------------------------------------------------------- oscillateur (ħ = m = ω = 1)
def fock_wigner(n, X, P):
    r2 = X ** 2 + P ** 2
    return (-1) ** n / np.pi * np.exp(-r2) * eval_laguerre(n, 2 * r2)


def hermite_functions(nmax, x):
    """φ_n(x) normalisées (ħ = m = ω = 1), récurrence stable."""
    phi = np.zeros((nmax + 1, len(x)))
    phi[0] = np.pi ** -0.25 * np.exp(-x ** 2 / 2)
    if nmax >= 1:
        phi[1] = np.sqrt(2) * x * phi[0]
    for n in range(2, nmax + 1):
        phi[n] = np.sqrt(2 / n) * x * phi[n - 1] - np.sqrt((n - 1) / n) * phi[n - 2]
    return phi


def coherent_coeffs(alpha, nmax):
    n = np.arange(nmax + 1)
    logc = -abs(alpha) ** 2 / 2 + n * np.log(abs(alpha) + 1e-300) - 0.5 * gammaln(n + 1)
    return np.exp(logc) * np.exp(1j * n * np.angle(alpha))


def cat_wigner(a, X, P, coherence=1.0):
    """Chat (|a⟩ + |−a⟩) en position ; coherence ∈ [0, 1] multiplie le terme d'interférence (décohérence)."""
    Nn = 1 / (2 * (1 + np.exp(-a ** 2)))
    g = np.exp(-(X - a) ** 2 - P ** 2) + np.exp(-(X + a) ** 2 - P ** 2)
    i = 2 * np.exp(-X ** 2 - P ** 2) * np.cos(2 * a * P)
    return Nn / np.pi * (g + coherence * i)


# ---------------------------------------------------------------- couleurs
def colorize(W, vmax, neg=(0.25, 0.50, 0.78), pos=(0.95, 0.71, 0.27), bg=(0.055, 0.067, 0.086), gamma=0.8):
    """Carte divergente : négatif → bleu, 0 → fond, positif → or (vers blanc au maximum). Renvoie uint8 RGB."""
    t = np.clip(W / vmax, -1, 1)
    a = np.abs(t) ** gamma
    bg, pos, neg = np.array(bg), np.array(pos), np.array(neg)
    col = np.where(t[..., None] >= 0, pos, neg)
    rgb = bg + a[..., None] * (col - bg)
    hi = np.clip((t - 0.75) / 0.25, 0, 1)[..., None]       # pointe claire pour les maxima
    rgb = rgb + hi * (np.array([1.0, 0.95, 0.85]) - rgb) * 0.5
    return (np.clip(rgb, 0, 1)[::-1] * 255).astype(np.uint8)   # ligne 0 = p maximal (haut de l'image)


if __name__ == "__main__":
    # tests : normalisation, marges, état fondamental, Fock, chat
    hbar = 1.0
    x = np.linspace(-12, 12, 512, endpoint=False)
    xs = np.linspace(-5, 5, 201); ps = np.linspace(-5, 5, 201)
    XX, PP = np.meshgrid(xs, ps)
    psi = coherent_packet(x, 0.0, 0.0, hbar)
    W = wigner(psi, x, hbar, xs, ps)
    W0 = np.exp(-XX ** 2 - PP ** 2) / np.pi
    print("fondamental : max|W - W0| =", np.abs(W - W0).max(), " ∫∫W =", W.sum() * (xs[1] - xs[0]) * (ps[1] - ps[0]))
    psi = coherent_packet(x, 1.5, -2.0, hbar)
    W = wigner(psi, x, hbar, xs, ps)
    print("cohérent (1.5, -2) : pic en", xs[W.max(axis=0).argmax()], ps[W.max(axis=1).argmax()])
    marg = W.sum(axis=0) * (ps[1] - ps[0])
    print("marge en x : max err =", np.abs(marg - np.interp(xs, x, abs(psi) ** 2)).max())
    phi = hermite_functions(3, x)
    W3 = wigner(phi[3].astype(complex), x, hbar, xs, ps)
    print("Fock 3 : max|W - analytique| =", np.abs(W3 - fock_wigner(3, XX, PP)).max(), " W(0,0) =", W3[100, 100], -1 / np.pi)
    a = 2.5
    psi = np.exp(-(x - a) ** 2 / 2) + np.exp(-(x + a) ** 2 / 2); psi = psi / np.sqrt(np.sum(abs(psi) ** 2) * (x[1] - x[0]))
    Wc = wigner(psi.astype(complex), x, hbar, xs, ps)
    print("chat : max|W - analytique| =", np.abs(Wc - cat_wigner(a, XX, PP)).max())
    # Schrödinger harmonique : un cohérent tourne rigidement (période 2π)
    V = 0.5 * x ** 2
    st = split_step(coherent_packet(x, 2.0, 0.0, hbar), x, V, hbar, 0.005, int(round(np.pi / 2 / 0.005)), 10)
    W = wigner(st[-1], x, hbar, xs, ps)
    print("après un quart de période : pic en", xs[W.max(axis=0).argmax()], ps[W.max(axis=1).argmax()], "(attendu 0, -2)")
