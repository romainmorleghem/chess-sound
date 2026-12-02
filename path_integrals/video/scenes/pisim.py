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


# =====================================================================================  1 — le tube de Feynman
# Oscillateur harmonique (m = ω = 1), ħ libre. Intégrale de chemins à N tranches, évaluée EXACTEMENT (intégrale
# gaussienne en dimension N − 1) : K_N = (2πiħε)^{−N/2} ∫ d^{N−1}y e^{iS_N/ħ}, S_N = ½yᵀAy + bᵀy + c.
# Chaque valeur propre λ de A apporte (2πiħ/λ)^{1/2} : les valeurs propres négatives (points conjugués) donnent la
# phase de Maslov e^{−iπ/2} chacune — c'est le théorème de Morse.

def mehler_K(xb, xa, t, hbar=1.0):
    """Propagateur exact de l'oscillateur, toute durée t ∉ πℤ (indice de Maslov ν = ⌊t/π⌋)."""
    s, c = np.sin(t), np.cos(t)
    nu = int(np.floor(t / np.pi))
    return (np.exp(-1j * np.pi / 4 - 1j * np.pi * nu / 2) / np.sqrt(2 * np.pi * hbar * abs(s))
            * np.exp(1j * ((xa ** 2 + xb ** 2) * c - 2 * xa * xb) / (2 * hbar * s)))


def trotter_K(xb, xa, t, N, hbar=1.0):
    """Somme sur les chemins à N tranches (pas symétrique), exacte. Renvoie K_N et le nombre de λ < 0."""
    e = t / N
    n = N - 1
    A = np.diag(np.full(n, 2 / e - e)) - np.diag(np.full(n - 1, 1 / e), 1) - np.diag(np.full(n - 1, 1 / e), -1)
    b = np.zeros(n); b[0] = -xa / e; b[-1] = -xb / e
    c = (xa ** 2 + xb ** 2) / (2 * e) - e * (xa ** 2 + xb ** 2) / 4
    lam = np.linalg.eigvalsh(A)
    Sc = c - 0.5 * b @ np.linalg.solve(A, b)
    lnamp = -N / 2 * np.log(2 * np.pi * hbar * e) + 0.5 * np.sum(np.log(2 * np.pi * hbar / abs(lam)))
    ph = -np.pi / 4 * N + np.pi / 4 * np.sign(lam).sum() + Sc / hbar
    return np.exp(lnamp + 1j * ph), int((lam < 0).sum())


def classical_path_ho(xa, xb, t, ts):
    """Chemin classique de l'oscillateur de xa (0) à xb (t), aux temps ts."""
    return (xa * np.sin(t - ts) + xb * np.sin(ts)) / np.sin(t)


def tube_halfwidth(t, ts, hbar):
    """Première zone de Fresnel : S(x_a→x→x_b) − S_cl = πħ  ⇔  |x − x_cl(t_k)| = √(2πħ sin t_k sin(t−t_k)/sin t)."""
    return np.sqrt(2 * np.pi * hbar * np.sin(ts) * np.sin(t - ts) / np.sin(t))


def tube_paths(xa, xb, t, N, hbar, n, amp, seed=0):
    """n chemins à N tranches : chemin classique + perturbation lisse aléatoire (modes sinus) d'amplitude ~ amp.
    Renvoie ts, chemins (n, N+1), ΔS/ħ (phase relative au chemin classique)."""
    rng = np.random.default_rng(seed)
    ts = np.linspace(0, t, N + 1); e = t / N
    xc = classical_path_ho(xa, xb, t, ts)
    modes = np.array([np.sin(np.pi * j * ts / t) for j in range(1, 6)])         # (5, N+1)
    co = rng.normal(size=(n, 5)) * amp / np.arange(1, 6) * rng.uniform(0, 1, (n, 1))   # amplitudes de 0 à amp
    X = xc + co @ modes
    S = lambda P: np.sum(np.diff(P, axis=-1) ** 2, -1) / (2 * e) - e * np.sum((P[..., 1:] ** 2 + P[..., :-1] ** 2) / 4, -1)
    return ts, X, (S(X) - S(xc)) / hbar


# =====================================================================================  2 — Van Vleck–Gutzwiller
# V = x²/2 + λx⁴/4. Méthode du tir : depuis x_i, on lance toutes les impulsions p_0 ; les racines de x(t; p_0) = x_f
# sont les chemins classiques. K_sc = Σ (2πiħ|m12|)^{−1/2} e^{iS/ħ − iπν/2}, m12 = ∂x(t)/∂p_0, ν = nombre de zéros
# de m12 sur ]0, t[ (points focaux = indice de Morse).

@njit(cache=True)
def _shoot(xi, p0, t, nstep, lam):
    ni, npp = len(xi), len(p0)
    xf = np.empty((ni, npp)); pf = np.empty((ni, npp)); S = np.empty((ni, npp)); m12 = np.empty((ni, npp))
    nu = np.zeros((ni, npp), np.int64)
    dt = t / nstep
    for a in range(ni):
        for b in range(npp):
            x, p, q, r, s = xi[a], p0[b], 0.0, 1.0, 0.0          # (q, r) = (∂x/∂p0, ∂p/∂p0)
            L0 = 0.5 * p * p - (0.5 * x * x + 0.25 * lam * x ** 4)
            sgn = 1.0; k = 0
            for it in range(nstep):                              # Verlet sur (x, p) et sur le linéarisé (q, r)
                f = -(x + lam * x ** 3); g = -(1 + 3 * lam * x * x) * q
                p += 0.5 * dt * f; r += 0.5 * dt * g
                x += dt * p; q += dt * r
                f = -(x + lam * x ** 3); g = -(1 + 3 * lam * x * x) * q
                p += 0.5 * dt * f; r += 0.5 * dt * g
                L1 = 0.5 * p * p - (0.5 * x * x + 0.25 * lam * x ** 4)
                s += 0.5 * dt * (L0 + L1); L0 = L1
                if it == 0:
                    sgn = 1.0 if q > 0 else -1.0
                elif q * sgn < 0 and it < nstep - 1:
                    k += 1; sgn = -sgn
            xf[a, b], pf[a, b], S[a, b], m12[a, b], nu[a, b] = x, p, s, q, k
    return xf, pf, S, m12, nu


@njit(cache=True)
def _vv_sum(X, xf, pf, S, m12, nu, W, hbar, maslov, qmin):
    """ψ_sc(X) = Σ_i Σ_racines W (2πiħ|m12|)^{−1/2} e^{iS/ħ − iπν/2} ; W (ni, npp) poids par trajectoire.
    qmin[c] reçoit le plus petit |m12| parmi les racines (distance à une caustique)."""
    ni, npp = xf.shape
    out = np.zeros(len(X), np.complex128)
    pref = 1 / np.sqrt(2j * np.pi * hbar)
    for a in range(ni):
        for b in range(npp - 1):
            x1, x2 = xf[a, b], xf[a, b + 1]
            lo, hi = min(x1, x2), max(x1, x2)
            for c in range(len(X)):
                if X[c] < lo or X[c] >= hi:
                    continue
                f = (X[c] - x1) / (x2 - x1)
                pfi = (1 - f) * pf[a, b] + f * pf[a, b + 1]
                s = S[a, b] + 0.5 * (pf[a, b] + pfi) * (X[c] - x1)
                q = abs((1 - f) * m12[a, b] + f * m12[a, b + 1])
                k = nu[a, b] if f < 0.5 else nu[a, b + 1]
                ph = s / hbar - (np.pi / 2 * k if maslov else 0.0)
                out[c] += ((1 - f) * W[a, b] + f * W[a, b + 1]) * pref / np.sqrt(q) * np.exp(1j * ph)
                qmin[c] = min(qmin[c], q)
    return out


def vvg_packet(t, hbar=0.05, lam=1.0, x0=1.5, sig=0.25, Pmax=4.0, ni=301, npp=4001, nX=400, Xr=3.0, nstep=None, maslov=True):
    """Paquet gaussien propagé par Van Vleck–Gutzwiller (quadrature sur x_i) et par split-step (exact)."""
    xi = np.linspace(x0 - 5 * sig, x0 + 5 * sig, ni); dxi = xi[1] - xi[0]
    psi0 = (np.pi * sig ** 2) ** -0.25 * np.exp(-(xi - x0) ** 2 / (2 * sig ** 2))
    p0 = np.linspace(-Pmax, Pmax, npp)
    nstep = nstep or int(t / 2e-3)
    xf, pf, S, m12, nu = _shoot(xi, p0, t, nstep, lam)
    X = np.linspace(-Xr, Xr, nX)
    psc = _vv_sum(X, xf, pf, S, m12, nu, np.repeat((psi0 * dxi)[:, None], npp, 1), hbar, maslov, np.full(nX, 1e9))
    # référence
    L = 8.0; n = 4096
    x = np.linspace(-L, L, n, endpoint=False); k = 2 * np.pi * np.fft.fftfreq(n, x[1] - x[0])
    psi = (np.pi * sig ** 2) ** -0.25 * np.exp(-(x - x0) ** 2 / (2 * sig ** 2)) + 0j
    V = 0.5 * x ** 2 + 0.25 * lam * x ** 4
    dt = 1e-3; ns = int(round(t / dt)); dt = t / ns
    half = np.exp(-0.5j * V * dt / hbar); kin = np.exp(-0.5j * hbar * k ** 2 * dt)
    for _ in range(ns):
        psi = half * np.fft.ifft(kin * np.fft.fft(half * psi))
    pex = np.interp(X, x, psi.real) + 1j * np.interp(X, x, psi.imag)
    j0 = np.argmin(abs(xi - x0))
    return dict(X=X, psc=psc, pex=pex, xf0=xf[j0], p0=p0, nu0=nu[j0], S0=S[j0], m120=m12[j0])


def count_paths(xf_row, X):
    """Nombre de chemins classiques de x_i vers X (racines en p_0)."""
    return int(np.sum((xf_row[:-1] - X) * (xf_row[1:] - X) < 0))


def classical_traj(xi, p0, t, n=600, lam=1.0):
    """Trajectoire (pour le dessin) : temps (n,), x (n, len(p0))."""
    from scipy.integrate import solve_ivp
    p0 = np.atleast_1d(p0); m = len(p0)
    f = lambda _, y: np.concatenate([y[m:], -(y[:m] + lam * y[:m] ** 3)])
    ts = np.linspace(0, t, n)
    s = solve_ivp(f, (0, t), np.concatenate([np.full(m, xi), p0]), t_eval=ts, rtol=1e-9, atol=1e-11)
    return ts, s.y[:m].T


# =====================================================================================  4a — instantons
# Double puits V = λ(x² − a²)², ħ = m = 1. PIMC (action primitive, τ = β/M), mouvements : bissection de segments
# (pont brownien libre + Metropolis sur V), perle seule, renversement global x → −x (symétrie exacte).
# ΔE = E1 − E0 par la décroissance de C(τ) = ⟨x(0)x(τ)⟩ ≈ |x01|² ch(ΔE(τ − β/2)) / ch(ΔEβ/2).

def dw_exact(lam, a, beta, taus, n=1600, L=5.0, nlev=12):
    """Diagonalisation (différences finies) : niveaux, et C(τ) exact à la température 1/β."""
    from scipy.linalg import eigh_tridiagonal
    x = np.linspace(-L, L, n); h = x[1] - x[0]
    E, U = eigh_tridiagonal(1 / h ** 2 + lam * (x ** 2 - a ** 2) ** 2, np.full(n - 1, -0.5 / h ** 2), select="i",
                            select_range=(0, nlev - 1))
    xm = U.T @ (x[:, None] * U)
    e = E - E[0]; Z = np.exp(-beta * e).sum()
    # e^{−βE_m} e^{−(E_n − E_m)τ} = e^{−(β−τ) e_m − τ e_n} : aucun débordement
    C = np.array([np.sum(xm ** 2 * np.exp(-(beta - t) * e[:, None] - t * e[None, :])) / Z for t in taus])
    return dict(E=E, x01=xm[0, 1], C=C)


def dw_instanton(lam, a):
    """Formule de l'instanton (gaz dilué) : ΔE = ħω (2/√(πg)) e^{−S0/ħ}, g = ħ/(4ωa²), S0 = (4/3)√(2λ) a³."""
    w = np.sqrt(8 * lam) * a; S0 = 4 / 3 * np.sqrt(2 * lam) * a ** 3; g = 1 / (4 * w * a * a)
    return 2 * w / np.sqrt(np.pi * g) * np.exp(-S0), S0, w


@njit(cache=True)
def _dw_sweeps(x, lam, a, tau, nsweep, Lseg, seed, Cacc, nC):
    np.random.seed(seed)
    M = len(x)
    V = lambda y: lam * (y * y - a * a) ** 2
    acc = 0
    for s in range(nsweep):
        for _ in range(M // Lseg * 2):                           # bissection : segment de Lseg liens
            k0 = np.random.randint(M)
            new = np.empty(Lseg - 1)
            prev = x[k0]; xe = x[(k0 + Lseg) % M]
            for j in range(Lseg - 1):
                rem = (Lseg - j) * tau
                mean = prev + (xe - prev) * tau / rem
                var = tau * (rem - tau) / rem
                new[j] = mean + np.sqrt(var) * np.random.randn()
                prev = new[j]
            dV = 0.0
            for j in range(Lseg - 1):
                dV += V(new[j]) - V(x[(k0 + 1 + j) % M])
            if dV <= 0 or np.random.rand() < np.exp(-tau * dV):
                for j in range(Lseg - 1):
                    x[(k0 + 1 + j) % M] = new[j]
                acc += 1
        for _ in range(M):                                       # perle seule
            k = np.random.randint(M)
            xo = x[k]; xn = xo + 0.5 * np.sqrt(tau) * np.random.randn()
            a1, b1 = x[(k - 1) % M], x[(k + 1) % M]
            dS = ((xn - a1) ** 2 + (b1 - xn) ** 2 - (xo - a1) ** 2 - (b1 - xo) ** 2) / (2 * tau) + tau * (V(xn) - V(xo))
            if dS <= 0 or np.random.rand() < np.exp(-dS):
                x[k] = xn
        if np.random.rand() < 0.5:
            for k in range(M):
                x[k] = -x[k]
        for d in range(nC):                                      # C(Δ) moyenné sur les origines
            c = 0.0
            for k in range(M):
                c += x[k] * x[(k + d) % M]
            Cacc[d] += c / M
    return acc


def dw_pimc(lam, a, beta, M, nsweep=40000, ntherm=4000, Lseg=16, seed=0, nsnap=0):
    tau = beta / M
    rng = np.random.default_rng(seed)
    x = a * np.sign(rng.normal()) + 0.1 * rng.normal(size=M)
    nC = M // 2 + 1
    _dw_sweeps(x, lam, a, tau, ntherm, Lseg, seed, np.zeros(nC), nC)
    nb = 20; per = nsweep // nb
    C = np.zeros((nb, nC)); snaps = []
    for b in range(nb):
        acc = np.zeros(nC)
        _dw_sweeps(x, lam, a, tau, per, Lseg, seed + 1 + b, acc, nC)
        C[b] = acc / per
        if nsnap and b % max(1, nb // nsnap) == 0:
            snaps.append(x.copy())
    return dict(tau=np.arange(nC) * tau, C=C.mean(0), Cerr=C.std(0) / np.sqrt(nb), Cblocks=C, snaps=np.array(snaps))


def fit_gap(tau, C, beta, lo, hi):
    """Ajuste C(τ) = A ch(ΔE(τ − β/2)) sur [lo, hi] : renvoie ΔE (moindres carrés sur ln C, cherche ΔE)."""
    from scipy.optimize import minimize_scalar
    m = (tau >= lo) & (tau <= hi) & (C > 0)
    t, lc = tau[m], np.log(C[m])

    def resid(D):
        f = np.log(np.cosh(D * (t - beta / 2)))
        A = np.mean(lc - f)
        return np.sum((lc - f - A) ** 2)
    return minimize_scalar(resid, bounds=(1e-3, 5), method="bounded").x


def _split_step(psi, x, V, hbar, t, dt):
    k = 2 * np.pi * np.fft.fftfreq(len(x), x[1] - x[0])
    ns = int(np.ceil(t / dt)); dt = t / ns
    half = np.exp(-0.5j * V * dt / hbar); kin = np.exp(-0.5j * hbar * k ** 2 * dt)
    for _ in range(ns):
        psi = half * np.fft.ifft(kin * np.fft.fft(half * psi))
    return psi


def vvg_point(t, hbar=0.05, lam=1.0, x0=1.5, sig=0.02, Pmax=11.0, npp=30001, nX=600, Xr=2.2, maslov=True, dt=1e-4):
    """Propagateur point à point K(X, x0; t) : Van Vleck–Gutzwiller (toutes les racines, poids e^{−(p0σ/ħ)²/2}
    = effet d'une source gaussienne de largeur σ) vs split-step depuis cette source (∫ = 1)."""
    p0 = np.linspace(-Pmax, Pmax, npp)
    xf, pf, S, m12, nu = _shoot(np.array([x0]), p0, t, int(t / 2e-4), lam)
    X = np.linspace(-Xr, Xr, nX)
    qmin = np.full(nX, 1e9)
    W = np.exp(-(p0 * sig / hbar) ** 2 / 2)[None, :]
    ksc = _vv_sum(X, xf, pf, S, m12, nu, W, hbar, maslov, qmin)
    L = 6.0; n = 2 ** 14
    x = np.linspace(-L, L, n, endpoint=False)
    g = np.exp(-(x - x0) ** 2 / (2 * sig ** 2)) / np.sqrt(2 * np.pi * sig ** 2) + 0j
    psi = _split_step(g, x, 0.5 * x ** 2 + 0.25 * lam * x ** 4, hbar, t, dt)
    kex = np.interp(X, x, psi.real) + 1j * np.interp(X, x, psi.imag)
    return dict(X=X, ksc=ksc, kex=kex, qmin=qmin, xf=xf[0], p0=p0, nu=nu[0], m12=m12[0], S=S[0])


def fold_positions(xf, p0, w, wmin=0.01):
    """Positions des caustiques (plis) : extrema de x_f(p_0) portés par une trajectoire de poids > wmin."""
    d = np.diff(xf); j = np.nonzero(d[:-1] * d[1:] < 0)[0] + 1
    return xf[j][w[j] > wmin]


def ho_action(X, t):
    """Action discrète (trapèzes) de l'oscillateur pour des chemins X (..., N+1) sur [0, t]."""
    e = t / (X.shape[-1] - 1)
    return np.sum(np.diff(X, axis=-1) ** 2, -1) / (2 * e) - e * np.sum((X[..., 1:] ** 2 + X[..., :-1] ** 2) / 4, -1)


def traj_m12(xi, p0, t, n=600, lam=1.0):
    """Trajectoire et m12 = ∂x/∂p0 le long du temps (pour les points focaux). → ts, x (n,), m12 (n,)."""
    from scipy.integrate import solve_ivp
    f = lambda _, y: [y[1], -(y[0] + lam * y[0] ** 3), y[3], -(1 + 3 * lam * y[0] ** 2) * y[2]]
    ts = np.linspace(0, t, n)
    s = solve_ivp(f, (0, t), [xi, p0, 0.0, 1.0], t_eval=ts, rtol=1e-10, atol=1e-12)
    return ts, s.y[0], s.y[2]


# =====================================================================================  v2 — murs percés
# z ↔ t (limite paraxiale) : d'un plan à l'autre, K(x', x; Δt) = (2πiħΔt)^{−1/2} e^{i(x'−x)²/(2ħΔt)} (m = 1).
# Source : gaussienne étroite d'intégrale 1 (≈ point), dont l'évolution libre est analytique.
# Murs : listes d'intervalles (trous). Amplitude au détecteur = Σ_{séquences de trous} ∫…∫ Π K (quadrature de
# Gauss–Legendre dans chaque trou) — la somme sur les chemins brisés passant par les trous.

def free_gauss(x, t, hbar, s0):
    """Source gaussienne (variance s0², ∫ = 1) après un temps libre t : (2π s)^{−1/2} e^{−x²/2s}, s = s0² + iħt."""
    s = s0 ** 2 + 1j * hbar * t
    return np.exp(-x ** 2 / (2 * s)) / np.sqrt(2 * np.pi * s)


def kfree(xp, x, t, hbar):
    return np.exp(1j * (xp[:, None] - x[None, :]) ** 2 / (2 * hbar * t)) / np.sqrt(2j * np.pi * hbar * t)


def hole_nodes(holes, dens=60, nmin=24):
    """Nœuds et poids de Gauss–Legendre dans chaque trou. Renvoie (x, w, indice du trou)."""
    xs, ws, ids = [], [], []
    for j, (a, b) in enumerate(holes):
        n = max(nmin, int(np.ceil((b - a) * dens)))
        u, v = np.polynomial.legendre.leggauss(n)
        xs.append((a + b) / 2 + (b - a) / 2 * u); ws.append((b - a) / 2 * v); ids.append(np.full(n, j))
    return np.concatenate(xs), np.concatenate(ws), np.concatenate(ids)


def walls_amplitude(walls, dts, X, hbar=0.1, s0=0.1, dens=60, per_sequence=False):
    """walls : liste de listes de trous [(a, b), …] ; dts : temps source→mur1, mur1→mur2, …, dernier mur→détecteur.
    Renvoie A(X) (et, si per_sequence, un dict séquence de trous → contribution A_seq(X))."""
    nodes = [hole_nodes(h, dens) for h in walls]
    x1, w1, i1 = nodes[0]
    psi = free_gauss(x1, dts[0], hbar, s0)
    if not per_sequence:
        for k in range(1, len(walls)):
            xk = nodes[k][0]
            psi = kfree(xk, x1, dts[k], hbar) @ (w1 * psi)
            x1, w1 = xk, nodes[k][1]
        return kfree(X, x1, dts[-1], hbar) @ (w1 * psi)
    # décomposition par séquence de trous (petites configurations)
    from itertools import product
    out = {}
    for seq in product(*[range(len(h)) for h in walls]):
        x1, w1, i1 = nodes[0]
        p = free_gauss(x1, dts[0], hbar, s0) * (i1 == seq[0])
        for k in range(1, len(walls)):
            xk, wk, ik = nodes[k]
            p = (kfree(xk, x1, dts[k], hbar) @ (w1 * p)) * (ik == seq[k])
            x1, w1 = xk, wk
        out[seq] = kfree(X, x1, dts[-1], hbar) @ (w1 * p)
    return sum(out.values()), out


def walls_wave(walls, dts, X, hbar=0.1, s0=0.1, L=60.0, n=2 ** 15):
    """Référence : propagation d'onde directe (FFT, exacte pour la particule libre) à travers des masques."""
    x = np.linspace(-L, L, n, endpoint=False); k = 2 * np.pi * np.fft.fftfreq(n, x[1] - x[0])
    psi = free_gauss(x, dts[0], hbar, s0)
    for h, dt in zip(walls, dts[1:]):
        m = np.zeros(n)
        for a, b in h:
            m[(x >= a) & (x <= b)] = 1.0
        psi = np.fft.ifft(np.exp(-0.5j * hbar * k ** 2 * dt) * np.fft.fft(psi * m))
    return np.interp(X, x, psi.real) + 1j * np.interp(X, x, psi.imag)


def slits(n, width, pitch, center=0.0):
    """n trous de largeur `width`, espacés de `pitch`, centrés en `center`."""
    c = center + pitch * (np.arange(n) - (n - 1) / 2)
    return [(ci - width / 2, ci + width / 2) for ci in c]


# ---------------------------------------------------------------- tir parabolique / systèmes quadratiques
# L = ẋ²/2 − ω²x²/2 − g x. Somme exacte à N tranches (intégrale gaussienne) et propagateur exact.

def quad_K_N(xb, xa, t, N, hbar=1.0, w=0.0, g=0.0):
    e = t / N; n = N - 1
    Vd = w ** 2                                           # V'' ; trapèzes : poids 1 aux nœuds intérieurs
    A = np.diag(np.full(n, 2 / e - e * Vd)) - np.diag(np.full(n - 1, 1 / e), 1) - np.diag(np.full(n - 1, 1 / e), -1)
    b = np.full(n, -e * g); b[0] -= xa / e; b[-1] -= xb / e
    Vf = lambda x: 0.5 * w ** 2 * x ** 2 + g * x
    c = (xa ** 2 + xb ** 2) / (2 * e) - e * (Vf(xa) + Vf(xb)) / 2
    lam = np.linalg.eigvalsh(A)
    Sc = c - 0.5 * b @ np.linalg.solve(A, b)
    lnamp = -N / 2 * np.log(2 * np.pi * hbar * e) + 0.5 * np.sum(np.log(2 * np.pi * hbar / abs(lam)))
    return np.exp(lnamp + 1j * (-np.pi / 4 * N + np.pi / 4 * np.sign(lam).sum() + Sc / hbar))


def gravity_K(xb, xa, t, hbar=1.0, g=1.0):
    """Propagateur exact dans le champ de pesanteur (V = g x) : libre × e^{(i/ħ)[−g t (x_a + x_b)/2 − g² t³/24]}."""
    return (np.exp(1j * ((xb - xa) ** 2 / (2 * t) - g * t * (xa + xb) / 2 - g ** 2 * t ** 3 / 24) / hbar)
            / np.sqrt(2j * np.pi * hbar * t))


def parabola(xa, xb, t, ts, g=1.0):
    """Trajectoire classique de x_a (0) à x_b (t) sous V = g x : x(s) = x_a + v s − g s²/2."""
    v = (xb - xa) / t + g * t / 2
    return xa + v * ts - g * ts ** 2 / 2


def one_wall_exact(holes, t1, t2, X, hbar=0.1, s0=0.1):
    """Référence exacte pour un mur : Σ_trous ∫_a^b K(X, x; t2) ψ1(x) dx en forme close (Faddeeva, stable).
    ∫_a^b e^{αx²+βx} dx = (√π/2c)[e^{αa²+βa} w(ic(a−x0)) − e^{αb²+βb} w(ic(b−x0))], c = √(−α), x0 = −β/2α."""
    from scipy.special import wofz
    s1 = s0 ** 2 + 1j * hbar * t1
    X = np.asarray(X, complex)
    al = -1 / (2 * s1) + 1j / (2 * hbar * t2)
    be = -1j * X / (hbar * t2)
    ga = 1j * X ** 2 / (2 * hbar * t2)
    c = np.sqrt(-al); x0 = -be / (2 * al)
    pref = 1 / np.sqrt(2 * np.pi * s1) / np.sqrt(2j * np.pi * hbar * t2)
    tot = 0
    for a, b in holes:
        Ta = np.exp(al * a * a + be * a + ga) * wofz(1j * c * (a - x0))
        Tb = np.exp(al * b * b + be * b + ga) * wofz(1j * c * (b - x0))
        tot = tot + np.sqrt(np.pi) / (2 * c) * (Ta - Tb)
    return pref * tot


# =====================================================================================  v2 — les espions
# Chaque trou (plaque p, trou h) laisse un « témoin » |τ_{p,h}⟩ : trous non surveillés → témoin commun |0⟩ ;
# trou surveillé → son propre témoin, de recouvrement γ avec les autres (γ = 1 : espion aveugle, 0 : parfait).
# I(X) = Σ_{s,s'} A_s(X) A_s'(X)* Π_p ⟨τ_{p,s'_p}|τ_{p,s_p}⟩ : on additionne les flèches des trajets indiscernables.

def spy_intensity(walls, zs, z_det, X, spied, gamma, hbar=0.1, s0=0.1):
    """spied : {plaque p: ensemble des trous surveillés, ou "all"} ; gamma : recouvrement des témoins."""
    dts = list(np.diff([0] + list(zs) + [z_det]))
    _, parts = walls_amplitude(walls, dts, X, hbar, s0, dens=40, per_sequence=True)
    seqs = list(parts.keys()); A = np.array([parts[s] for s in seqs])          # (S, nX)
    O = np.ones((len(seqs), len(seqs)))
    for p in range(len(walls)):
        sp = spied.get(p, set())
        sp = set(range(len(walls[p]))) if sp == "all" else set(sp)
        tag = np.array([s[p] if s[p] in sp else -1 for s in seqs])           # −1 : témoin commun
        O *= np.where(tag[:, None] == tag[None, :], 1.0, gamma)
    return np.real(np.einsum("ix,ij,jx->x", A, O, np.conj(A))), A, seqs


# ---------------------------------------------------------------- espions partout : matrice densité et expériences uniques
def _free_step(psi_or_rho, k, hbar, dt, rho=False):
    D = np.exp(-0.5j * hbar * k ** 2 * dt)
    if not rho:
        return np.fft.ifft(D * np.fft.fft(psi_or_rho))
    A = np.fft.ifft(D[:, None] * np.fft.fft(psi_or_rho, axis=0), axis=0)              # U ρ
    return np.fft.ifft(np.conj(D)[None, :] * np.fft.fft(A, axis=1), axis=1)          # (U ρ) U†


def two_soft_slits(x, d=2.4, s0=0.25):
    psi = np.exp(-(x - d / 2) ** 2 / (2 * s0 ** 2)) + np.exp(-(x + d / 2) ** 2 / (2 * s0 ** 2)) + 0j
    return psi / np.sqrt(np.sum(abs(psi) ** 2) * (x[1] - x[0]))


def watched_density(nplates, delta, T=12.0, nz=241, hbar=0.1, L=16.0, n=1024, d=2.4, s0=0.25):
    """Densité |ψ|²(z, x) moyenne quand des espions (résolution δ) regardent à nplates plaques régulières.
    Mesure gaussienne moyennée sur ses résultats : ρ(x, x') ← ρ(x, x') e^{−(x−x')²/(8δ²)}."""
    x = np.linspace(-L, L, n, endpoint=False); k = 2 * np.pi * np.fft.fftfreq(n, x[1] - x[0])
    psi = two_soft_slits(x, d, s0); rho = np.outer(psi, np.conj(psi))
    zs = np.linspace(0, T, nz); zp = list(np.linspace(0, T, nplates + 2)[1:-1]) if nplates else []
    deph = np.exp(-(x[:, None] - x[None, :]) ** 2 / (8 * delta ** 2)) if nplates else None
    out = [np.real(np.diag(rho)).copy()]; z = 0.0
    for zt in zs[1:]:
        while zp and zp[0] <= zt + 1e-12:
            rho = _free_step(rho, k, hbar, zp[0] - z, rho=True); z = zp.pop(0); rho = rho * deph
        rho = _free_step(rho, k, hbar, zt - z, rho=True); z = zt
        out.append(np.real(np.diag(rho)).copy())
    return dict(x=x, zs=zs, dens=np.array(out))


def watched_run(nplates, delta, seed, T=12.0, nz=241, hbar=0.1, L=16.0, n=1024, d=2.4, s0=0.25):
    """Une seule expérience : à chaque plaque, l'espion rapporte x_m (tiré selon |ψ|² ⊛ gaussienne de largeur δ)
    et l'onde est multipliée par e^{−(x−x_m)²/(4δ²)}. Renvoie les densités et les rapports (z_m, x_m)."""
    rng = np.random.default_rng(seed)
    x = np.linspace(-L, L, n, endpoint=False); k = 2 * np.pi * np.fft.fftfreq(n, x[1] - x[0]); dx = x[1] - x[0]
    psi = two_soft_slits(x, d, s0)
    zs = np.linspace(0, T, nz); zp = list(np.linspace(0, T, nplates + 2)[1:-1])
    out, rep = [abs(psi) ** 2], []; z = 0.0
    for zt in zs[1:]:
        while zp and zp[0] <= zt + 1e-12:
            psi = _free_step(psi, k, hbar, zp[0] - z); z = zp.pop(0)
            p = abs(psi) ** 2 * dx
            x0 = rng.choice(x, p=p / p.sum())
            xm = x0 + np.sqrt(2) * delta * rng.normal() / np.sqrt(2)                  # résultat bruité (variance δ²)
            psi = psi * np.exp(-(x - xm) ** 2 / (4 * delta ** 2))
            psi /= np.sqrt(np.sum(abs(psi) ** 2) * dx); rep.append((z, xm))
        psi = _free_step(psi, k, hbar, zt - z); z = zt
        out.append(abs(psi) ** 2)
    return dict(x=x, zs=zs, dens=np.array(out), reports=np.array(rep))
