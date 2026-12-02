"""Simulations numériques de la vidéo « intégrale de chemins ».

Conventions : m = ħ = ω = 1 sauf mention contraire. Les calculs coûteux sont mis en cache (npz) dans media/pi_cache.

Sections
  - cache
  - 4b  bosons idéaux piégés : PIMC à permutations (algorithme de Krauth, liens exacts de Mehler)
        + récurrence exacte Z_N = (1/N) Σ_k Z_1(kβ) Z_{N−k} (validation)
  - 5   thimbles de Lefschetz : jouet d'Airy, puis propagateur anharmonique discrétisé (flot holomorphe)
"""
import hashlib
from pathlib import Path

import numpy as np

try:
    from numba import njit
except ImportError:                                   # repli lent mais correct
    def njit(*a, **k):
        return (lambda f: f) if not (a and callable(a[0])) else a[0]

CACHE = Path(__file__).resolve().parents[3] / "media" / "pi_cache"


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


# =====================================================================================  4b — bosons
# Configuration : positions x_i (au temps imaginaire 0) et permutation P. Poids Π_i ρ(x_i, x_{P(i)}; β),
# ρ = matrice densité exacte de l'oscillateur (Mehler) : ln ρ(x, y; β) = −[(x² + y²) ch β − 2 x·y] / (2 sh β).
# Le chemin de i (temps imaginaire 0 → β) part de x_i et arrive sur x_{P(i)} : les cycles de P sont des boucles
# qui s'enroulent k fois autour du cylindre du temps imaginaire. Exact pour tout β (pas de pas de Trotter).

def trap_Tc(N, d=3):
    """Température de condensation (limite thermodynamique) dans un piège harmonique : (N/ζ(d))^{1/d}."""
    from scipy.special import zeta
    return (N / zeta(d)) ** (1 / d)


def ideal_bosons_exact(N, beta, d=3):
    """Récurrence des bosons idéaux (énergies décalées : fondamental à 0).

    Renvoie pi_k (k = 1..N) = probabilité qu'une particule donnée soit dans un cycle de longueur k,
    l'énergie moyenne E (avec le point zéro dN/2), ⟨Σ x²⟩ (= E par le viriel) et la fraction condensée ⟨n_0⟩/N.
    """
    def lnZ_all(b):
        z1 = lambda kb: (1 - np.exp(-kb)) ** (-d)
        c = 1 / z1(b)                                       # mise à l'échelle Z_M → c^M Z_M (évite les débordements)
        Z1 = np.array([z1(k * b) * c ** k for k in range(1, N + 1)])
        Z = np.zeros(N + 1); Z[0] = 1.0
        for M in range(1, N + 1):
            Z[M] = np.dot(Z1[:M], Z[M - 1::-1]) / M
        return Z, Z1, c
    Z, Z1, c = lnZ_all(beta)
    pi = Z1 * Z[N - 1::-1] / (N * Z[N])
    n0 = sum(c ** k * Z[N - k] for k in range(1, N + 1)) / Z[N]
    h = 1e-5 * beta
    lnZ = lambda b: (lambda Zs: np.log(Zs[0][N]) - N * np.log(Zs[2]))(lnZ_all(b))
    E = -(lnZ(beta + h) - lnZ(beta - h)) / (2 * h) + d * N / 2
    return dict(pi=pi, E=E, x2=E, n0=n0 / N)


@njit(cache=True)
def _boson_sweeps(x, P, Pinv, beta, nsweep, seed, cyc_hist, x2_acc):
    """nsweep balayages : N bains thermiques de position + N tentatives d'échange. Accumule les mesures."""
    np.random.seed(seed)
    N, d = x.shape
    ch, sh = np.cosh(beta), np.sinh(beta)
    th2 = np.tanh(beta / 2)
    acc = 0
    for s in range(nsweep):
        for _ in range(N):
            k = np.random.randint(N)
            a, b = Pinv[k], P[k]
            if a == k:                                     # boucle de longueur 1 : ρ(x, x) = exp(−x² th(β/2))
                sig = 1 / np.sqrt(2 * th2)
                for j in range(d):
                    x[k, j] = sig * np.random.randn()
            else:                                          # produit de deux gaussiennes en x_k
                sig = 1 / np.sqrt(2 * ch / sh)
                for j in range(d):
                    x[k, j] = (x[a, j] + x[b, j]) / (2 * ch) + sig * np.random.randn()
        for _ in range(N):
            i = np.random.randint(N); j = np.random.randint(N)
            if i == j:
                continue
            pi, pj = P[i], P[j]
            # Δ ln W = [x_i·x_pj + x_j·x_pi − x_i·x_pi − x_j·x_pj] / sh  (les termes en x² se compensent)
            dl = 0.0
            for q in range(d):
                dl += x[i, q] * x[pj, q] + x[j, q] * x[pi, q] - x[i, q] * x[pi, q] - x[j, q] * x[pj, q]
            dl /= sh
            if dl >= 0 or np.random.rand() < np.exp(dl):
                P[i], P[j] = pj, pi
                Pinv[pj], Pinv[pi] = i, j
                acc += 1
        # mesures
        seen = np.zeros(N, np.bool_)
        for i in range(N):
            if not seen[i]:
                L = 0; k = i
                while not seen[k]:
                    seen[k] = True; k = P[k]; L += 1
                cyc_hist[L] += L
        s2 = 0.0
        for i in range(N):
            for q in range(d):
                s2 += x[i, q] ** 2
        x2_acc[0] += s2; x2_acc[1] += s2 * s2
    return acc


def boson_pimc(N, beta, d=3, nsweep=20000, ntherm=2000, seed=1, nsnap=0):
    """PIMC à permutations. Renvoie l'histogramme des cycles (par particule), ⟨Σx²⟩ ± erreur (blocs), instantanés."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(N, d)); P = np.arange(N); Pinv = np.arange(N)
    h = np.zeros(N + 1); a2 = np.zeros(2)
    _boson_sweeps(x, P, Pinv, beta, ntherm, seed, h, a2)
    nb = 20; per = nsweep // nb
    H = np.zeros((nb, N + 1)); X2 = np.zeros(nb)
    snaps_x, snaps_P = [], []
    acc = 0
    for b in range(nb):
        h = np.zeros(N + 1); a2 = np.zeros(2)
        acc += _boson_sweeps(x, P, Pinv, beta, per, seed + 1 + b, h, a2)
        H[b] = h / (per * N); X2[b] = a2[0] / per
        if nsnap and b % max(1, nb // nsnap) == 0:
            snaps_x.append(x.copy()); snaps_P.append(P.copy())
    return dict(pi=H.mean(0)[1:], pi_err=H.std(0)[1:] / np.sqrt(nb), x2=X2.mean(), x2_err=X2.std() / np.sqrt(nb),
                acc=acc / (nsweep * N), snaps_x=np.array(snaps_x), snaps_P=np.array(snaps_P))


def harmonic_bridge(xa, xb, T, M, rng):
    """Chemin exact de l'oscillateur (Lévy harmonique) de xa (t=0) à xb (t=T), M pas. xa, xb : (d,). → (M+1, d)."""
    d = len(xa); tau = T / M
    path = np.empty((M + 1, d)); path[0] = xa; path[M] = xb
    for k in range(1, M):
        Tr = T - k * tau + tau                          # temps restant depuis path[k−1]
        T2 = Tr - tau
        ups = 1 / np.tanh(tau) + 1 / np.tanh(T2)
        mean = (path[k - 1] / np.sinh(tau) + xb / np.sinh(T2)) / ups
        path[k] = mean + rng.normal(size=d) / np.sqrt(ups)
    return path


def worldlines(x, P, beta, M=64, seed=0):
    """Chemins en temps imaginaire de toutes les particules : (N, M+1, d), chemin i de x_i à x_{P(i)}."""
    rng = np.random.default_rng(seed)
    return np.array([harmonic_bridge(x[i], x[P[i]], beta, M, rng) for i in range(len(x))])


def cycles(P):
    """Liste des cycles de la permutation P (listes d'indices)."""
    seen, out = set(), []
    for i in range(len(P)):
        if i in seen:
            continue
        c, k = [], i
        while k not in seen:
            seen.add(k); c.append(k); k = P[k]
        out.append(c)
    return out


# =====================================================================================  5 — thimbles
# Convention : intégrande e^{−S(z)}. Thimble J_σ : flot montant dz/dt = +conj(S'(z)) issu du point critique z_σ
# (Re S croît, Im S constante). Anti-thimble K_σ : flot dz/dt = −conj(S'). n_σ = intersection orientée K_σ ∩ ℝ.

def airy_S(a):
    """∫_ℝ e^{i(z³/3 + a z)} dz = 2π Ai(a)  ⇔  S(z) = −i(z³/3 + a z)."""
    S = lambda z: -1j * (z ** 3 / 3 + a * z)
    dS = lambda z: -1j * (z ** 2 + a)
    d2S = lambda z: -2j * z
    crit = np.array([1j * np.sqrt(complex(a)), -1j * np.sqrt(complex(a))])   # z² = −a
    return S, dS, d2S, crit


def trace_flow(dS, z0, sign=+1, ds=2e-3, smax=8.0, rmax=12.0):
    """Courbe intégrale du flot dz/ds = sign·conj(S')/|S'| (paramétrée par longueur d'arc), RK4."""
    f = lambda z: sign * np.conj(dS(z)) / (abs(dS(z)) + 1e-300)
    pts = [z0]; z = z0
    for _ in range(int(smax / ds)):
        k1 = f(z); k2 = f(z + ds / 2 * k1); k3 = f(z + ds / 2 * k2); k4 = f(z + ds * k3)
        z = z + ds / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        pts.append(z)
        if abs(z) > rmax:
            break
    return np.array(pts)


def thimble_curves(S, dS, d2S, zc, eps=1e-3, sign=+1, **kw):
    """Les deux branches (thimble si sign=+1, anti-thimble si −1) issues du point critique zc.

    Directions propres : S ≈ S_c + ½ S''(z−zc)², δz = e^{iφ} avec Re(S'' e^{2iφ}) de signe `sign`, Im = 0.
    """
    h = d2S(zc)
    phi = (-np.angle(h) + (0 if sign > 0 else np.pi)) / 2
    u = np.exp(1j * phi)
    return [trace_flow(dS, zc + s * eps * u, sign, **kw) for s in (+1, -1)]


def thimble_integral(S, J):
    """∫_J e^{−S} dz pour la courbe J = [branche −, branche +] orientée de la branche − vers la branche +."""
    z = np.concatenate([J[1][::-1], J[0][1:]])
    f = np.exp(-S(z))
    return np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(z))


def crossings_real(K):
    """Nombre d'intersection orienté d'un anti-thimble (deux branches) avec l'axe réel."""
    z = np.concatenate([K[1][::-1], K[0][1:]])
    s = np.sign(z.imag)
    idx = np.nonzero(s[1:] * s[:-1] < 0)[0]
    return int(-sum(np.sign(z.imag[i]) for i in idx))    # croisement du bas vers le haut compté +1


def airy_decomposition(a):
    """Décomposition de 2π Ai(a) en thimbles. Renvoie points critiques, n_σ, I_σ, somme, exact, courbes."""
    from scipy.special import airy
    S, dS, d2S, crit = airy_S(a)
    out = dict(crit=crit, n=[], I=[], J=[], K=[])
    for zc in crit:
        J = thimble_curves(S, dS, d2S, zc, sign=+1)
        K = thimble_curves(S, dS, d2S, zc, sign=-1)
        I = thimble_integral(S, J)
        n = crossings_real(K)
        out["n"].append(n); out["I"].append(I); out["J"].append(J); out["K"].append(K)
    # orientation : le thimble doit être parcouru dans le sens de ℝ (de gauche à droite à l'infini)
    total = 0
    for k in range(2):
        J = out["J"][k]
        if np.real(J[0][-1]) < np.real(J[1][-1]):          # branche + finit à gauche → inverser
            out["I"][k] = -out["I"][k]
        total += abs(out["n"][k]) * out["I"][k]
    out["total"] = total
    out["exact"] = 2 * np.pi * airy(a)[0]
    return out


# ---------------------------------------------------------------- propagateur anharmonique en temps réel
# Ψ_N(x_f) = (2πiε)^{−N/2} ∫ dx_0 … dx_{N−1} ψ0(x_0) e^{iS},
# S = Σ_k (x_{k+1} − x_k)²/(2ε) − ε Σ_k w_k V(x_k)   (trapèzes, x_N = x_f)
# ≡ ⟨x_f| (e^{−iεV/2} e^{−iεp²/2} e^{−iεV/2})^N |ψ0⟩  (référence : split-step sur grille, mêmes N pas).
# Forme e^{−S_c} : S_c = −iS − ln ψ0(x_0).

class Anharmonic:
    def __init__(self, N, t=1.0, lam=1.0, a=1.0, sig=0.6, p0=0.0, xf=0.5):
        self.N, self.eps, self.lam, self.a, self.sig, self.p0, self.xf = N, t / N, lam, a, sig, p0, xf
        self.w = np.ones(N); self.w[0] = 0.5

    def V(self, x):   return 0.5 * x ** 2 + 0.25 * self.lam * x ** 4
    def dV(self, x):  return x + self.lam * x ** 3
    def d2V(self, x): return 1 + 3 * self.lam * x ** 2

    def _full(self, z):
        return np.concatenate([z, np.full(z.shape[:-1] + (1,), self.xf, dtype=z.dtype)], axis=-1)

    def Sc(self, z):
        """z : (..., N) complexe → S_c (...)."""
        e = self.eps; y = self._full(z)
        S = np.sum((y[..., 1:] - y[..., :-1]) ** 2, -1) / (2 * e) - e * np.sum(self.w * self.V(z), -1) - e * 0.5 * self.V(self.xf)
        x0 = z[..., 0]
        lnpsi = -(x0 - self.a) ** 2 / (2 * self.sig ** 2) + 1j * self.p0 * x0 - 0.25 * np.log(np.pi * self.sig ** 2)
        return -1j * S - lnpsi

    def grad(self, z):
        e = self.eps; y = self._full(z)
        dk = (y[..., 1:] - y[..., :-1]) / e                 # (..., N)
        g = np.zeros_like(z)
        g += -dk                                             # ∂/∂x_k de (x_{k+1}−x_k)²/2ε
        g[..., 1:] += dk[..., :-1]                            # ∂/∂x_k de (x_k−x_{k−1})²/2ε
        g -= e * self.w * self.dV(z)
        g = -1j * g
        g[..., 0] += (z[..., 0] - self.a) / self.sig ** 2 - 1j * self.p0
        return g

    def hess(self, z):
        e = self.eps; N = self.N
        Hm = np.zeros(z.shape + (N,), dtype=complex)
        diag = np.full(N, 2 / e); diag[0] = 1 / e
        idx = np.arange(N)
        Hm[..., idx, idx] = diag - e * self.w * self.d2V(z)
        Hm[..., idx[:-1], idx[1:]] = -1 / e
        Hm[..., idx[1:], idx[:-1]] = -1 / e
        Hm = -1j * Hm
        Hm[..., 0, 0] += 1 / self.sig ** 2
        return Hm

    def pref(self):
        return (2j * np.pi * self.eps) ** (-self.N / 2)

    def flow(self, x, T, nstep=None):
        """Flot holomorphe dz/dt = conj(∂S_c) depuis les points réels x (..., N), avec la jacobienne. RK4."""
        nstep = nstep or max(1, int(np.ceil(T / 2e-3)))
        dt = T / nstep
        z = x.astype(complex); J = np.broadcast_to(np.eye(self.N, dtype=complex), x.shape + (self.N,)).copy()

        def F(z, J):
            return np.conj(self.grad(z)), np.conj(self.hess(z) @ J)
        bad = np.zeros(x.shape[:-1], bool)
        for _ in range(nstep):
            a1 = F(z, J); a2 = F(z + dt / 2 * a1[0], J + dt / 2 * a1[1])
            a3 = F(z + dt / 2 * a2[0], J + dt / 2 * a2[1]); a4 = F(z + dt * a3[0], J + dt * a3[1])
            z = z + dt / 6 * (a1[0] + 2 * a2[0] + 2 * a3[0] + a4[0])
            J = J + dt / 6 * (a1[1] + 2 * a2[1] + 2 * a3[1] + a4[1])
            big = ~np.isfinite(z).all(-1) | (np.abs(z).max(-1) > 50)
            bad |= big
            z[big] = 0; J[big] = np.eye(self.N)
        return z, J, bad

    def integrand(self, x, T):
        """f(x) = det J · e^{−S_c(z(x))} sur la variété flotée (T = 0 : intégrande d'origine)."""
        if T == 0:
            return np.exp(-self.Sc(x.astype(complex)))
        z, J, bad = self.flow(x, T)
        f = np.linalg.det(J) * np.exp(-self.Sc(z))
        f[bad] = 0
        return f

    def reference(self, L=24.0, n=2 ** 14):
        """Split-step : mêmes N pas de Trotter symétriques, puis interpolation en x_f."""
        x = np.linspace(-L, L, n, endpoint=False); dx = x[1] - x[0]
        k = 2 * np.pi * np.fft.fftfreq(n, dx)
        psi = (np.pi * self.sig ** 2) ** -0.25 * np.exp(-(x - self.a) ** 2 / (2 * self.sig ** 2) + 1j * self.p0 * x)
        half = np.exp(-0.5j * self.eps * self.V(x)); kin = np.exp(-0.5j * self.eps * k ** 2)
        for _ in range(self.N):
            psi = half * np.fft.ifft(kin * np.fft.fft(half * psi))
        return np.interp(self.xf, x, psi.real) + 1j * np.interp(self.xf, x, psi.imag)


def metropolis_phase(model, T, nsamp=4000, step=0.3, seed=0, burn=500):
    """Metropolis sur ℝ^N avec poids |f| (variété flotée T) ; renvoie ⟨e^{iφ}⟩ et le taux d'acceptation."""
    rng = np.random.default_rng(seed)
    x = np.full(model.N, model.a) * np.linspace(1, 0.6, model.N) + 0.0
    fx = model.integrand(x[None], T)[0]
    ph, acc = [], 0
    for it in range(nsamp + burn):
        y = x + step * rng.normal(size=model.N)
        fy = model.integrand(y[None], T)[0]
        if abs(fy) > 0 and rng.random() < abs(fy) / max(abs(fx), 1e-300):
            x, fx = y, fy; acc += it >= burn
        if it >= burn:
            ph.append(fx / abs(fx))
    ph = np.array(ph)
    return ph.mean(), acc / nsamp


# ---------------------------------------------------------------- 4b bis : PIMC à tranches (pour l'animation)
# X (M, N, d) : perle m de la particule i au temps imaginaire mτ, τ = β/M. Lien (M−1, i) → (0, P[i]).
# Liens exacts de Mehler sur τ : aucun biais de Trotter. Mouvements : bain thermique perle par perle (déplacements
# ~ √τ, image continue), et échange i ↔ j des ℓ derniers liens avec ponts harmoniques exacts régénérés.

@njit(cache=True)
def _bridge_fill(X, chain_m, chain_i, xa, xb, tau, L, d):
    """Remplit les L−1 perles (chain_m[k], chain_i[k]), k = 0..L−2, par un pont harmonique de xa à xb en Lτ."""
    prev = xa.copy()
    for k in range(L - 1):
        T2 = (L - 1 - k) * tau
        ups = 1 / np.tanh(tau) + 1 / np.tanh(T2)
        for q in range(d):
            mean = (prev[q] / np.sinh(tau) + xb[q] / np.sinh(T2)) / ups
            X[chain_m[k], chain_i[k], q] = mean + np.random.randn() / np.sqrt(ups)
            prev[q] = X[chain_m[k], chain_i[k], q]


@njit(cache=True)
def _sliced_sweeps(X, P, Pinv, beta, nsweep, nswap, ell, seed, cyc_hist, x2_acc, nseg, ntrans, bead_frac):
    np.random.seed(seed)
    M, N, d = X.shape
    tau = beta / M
    ch, sh = np.cosh(tau), np.sinh(tau)
    sig = np.sqrt(sh / (2 * ch))
    shl = np.sinh(ell * tau)
    cm = np.empty(ell, np.int64); ci = np.empty(ell, np.int64)
    acc = 0
    for s in range(nsweep):
        for _ in range(int(bead_frac * M * N)):                    # bain thermique d'une perle
            m = np.random.randint(M); i = np.random.randint(N)
            if m > 0:
                a = X[m - 1, i]
            else:
                a = X[M - 1, Pinv[i]]
            if m < M - 1:
                b = X[m + 1, i]
            else:
                b = X[0, P[i]]
            for q in range(d):
                X[m, i, q] = (a[q] + b[q]) / (2 * ch) + sig * np.random.randn()
        for _ in range(nseg):                                     # segment de ℓ liens d'une particule, régénéré
            i = np.random.randint(N); s0 = np.random.randint(M - ell + 1)
            if s0 + ell <= M - 1:
                for k in range(ell - 1):
                    cm[k] = s0 + 1 + k; ci[k] = i
                _bridge_fill(X, cm, ci, X[s0, i].copy(), X[s0 + ell, i].copy(), tau, ell, d)
        for _ in range(ntrans):                                   # translation rigide d'un cycle
            i0 = np.random.randint(N)
            dlt = np.random.randn(d) * 0.5 * np.sqrt(np.tanh(beta / 2) ** -1 / M + 0.01)
            dl = 0.0; k = i0
            while True:
                for m in range(M):
                    if m < M - 1:
                        b = X[m + 1, k]
                    else:
                        b = X[0, P[k]]
                    for q in range(d):
                        dl -= (ch - 1) / sh * ((X[m, k, q] + b[q]) * dlt[q] + dlt[q] ** 2)
                k = P[k]
                if k == i0:
                    break
            if dl >= 0 or np.random.rand() < np.exp(dl):
                k = i0
                while True:
                    for m in range(M):
                        for q in range(d):
                            X[m, k, q] += dlt[q]
                    k = P[k]
                    if k == i0:
                        break
        for _ in range(nswap):                                    # échange des ℓ derniers liens de i et j
            i = np.random.randint(N); j = np.random.randint(N)
            if i == j:
                continue
            s0 = M - ell
            pi, pj = P[i], P[j]
            dl = 0.0
            for q in range(d):
                dl += X[s0, i, q] * X[0, pj, q] + X[s0, j, q] * X[0, pi, q] - X[s0, i, q] * X[0, pi, q] - X[s0, j, q] * X[0, pj, q]
            dl /= shl
            if dl >= 0 or np.random.rand() < np.exp(dl):
                P[i], P[j] = pj, pi
                Pinv[pj], Pinv[pi] = i, j
                for k in range(ell - 1):
                    cm[k] = s0 + 1 + k
                for who in (i, j):
                    for k in range(ell - 1):
                        ci[k] = who
                    _bridge_fill(X, cm, ci, X[s0, who].copy(), X[0, P[who]].copy(), tau, ell, d)
                acc += 1
        if cyc_hist.shape[0] > 1:
            seen = np.zeros(N, np.bool_)
            for i in range(N):
                if not seen[i]:
                    L = 0; k = i
                    while not seen[k]:
                        seen[k] = True; k = P[k]; L += 1
                    cyc_hist[L] += L
            s2 = 0.0
            for m in range(M):
                for i in range(N):
                    for q in range(d):
                        s2 += X[m, i, q] ** 2
            x2_acc[0] += s2 / M
    return acc


def sliced_init(N, M, beta, d, seed=0):
    """Particules indépendantes (P = identité), chaque boucle tirée exactement (pont fermé de Mehler)."""
    rng = np.random.default_rng(seed)
    X = np.empty((M, N, d))
    for i in range(N):
        x0 = rng.normal(size=d) / np.sqrt(2 * np.tanh(beta / 2))
        X[:, i] = harmonic_bridge(x0, x0, beta, M, rng)[:-1]
    return X, np.arange(N), np.arange(N)


def sliced_pimc(N, beta, d=2, M=32, ell=8, nsweep=40000, ntherm=4000, seed=1):
    """Mesures du PIMC à tranches (validation) : histogramme des cycles, ⟨Σx²⟩ ± erreur (20 blocs)."""
    X, P, Pinv = sliced_init(N, M, beta, d, seed)
    _sliced_sweeps(X, P, Pinv, beta, ntherm, N, ell, seed, np.zeros(N + 1), np.zeros(2), N, N, 1.0)
    nb = 20; per = nsweep // nb
    H = np.zeros((nb, N + 1)); X2 = np.zeros(nb)
    for b in range(nb):
        h = np.zeros(N + 1); a2 = np.zeros(2)
        _sliced_sweeps(X, P, Pinv, beta, per, N, ell, seed + 1 + b, h, a2, N, N, 1.0)
        H[b] = h / (per * N); X2[b] = a2[0] / per
    return dict(pi=H.mean(0)[1:], pi_err=H.std(0)[1:] / np.sqrt(nb), x2=X2.mean(), x2_err=X2.std() / np.sqrt(nb))


def sliced_anneal(N, d, M, betas, sweeps_per_frame=1, nswap=None, ell=8, seed=0, ntherm=3000, bead_frac=1.0, ntrans=None, nseg=None):
    ntrans = N if ntrans is None else ntrans; nseg = N if nseg is None else nseg
    """Film : une configuration par valeur de β (rampe de refroidissement). Renvoie X (F, M, N, d), P (F, N)."""
    nswap = N if nswap is None else nswap
    X, P, Pinv = sliced_init(N, M, betas[0], d, seed)
    dummy_h, dummy_a = np.zeros(1), np.zeros(2)
    _sliced_sweeps(X, P, Pinv, betas[0], ntherm, nswap, ell, seed, dummy_h, dummy_a, N, N, 1.0)
    Xs, Ps = [], []
    for f, b in enumerate(betas):
        _sliced_sweeps(X, P, Pinv, b, sweeps_per_frame, nswap, ell, seed + 1 + f, dummy_h, dummy_a, nseg, ntrans, bead_frac)
        Xs.append(X.astype(np.float32).copy()); Ps.append(P.copy())
    return dict(X=np.array(Xs), P=np.array(Ps), beta=np.asarray(betas))
