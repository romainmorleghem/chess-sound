"""Données des scènes (calculées une fois, mises en cache dans media/pi_cache)."""
import numpy as np
from pisim import (cached, trap_Tc, sliced_anneal, boson_pimc, ideal_bosons_exact)


# ---------------------------------------------------------------- 4b — bosons
def _bosons_film(N, d, M, Thi, Tlo, nframes, sweeps, seed):
    Tc = trap_Tc(N, d)
    TT = np.geomspace(Thi, Tlo, nframes)
    r = sliced_anneal(N, d, M, 1 / (TT * Tc), sweeps_per_frame=sweeps, seed=seed)
    return dict(X=r["X"], P=r["P"], TT=TT, Tc=Tc)


def bosons_film(N=16, d=2, M=32, Thi=2.0, Tlo=0.25, nframes=240, sweeps=30, seed=4):
    """Refroidissement : états d'équilibre successifs (PIMC à tranches). X (F, M, N, d), P (F, N), TT = T/Tc."""
    return cached("bfilm", _bosons_film, N=N, d=d, M=M, Thi=Thi, Tlo=Tlo, nframes=nframes, sweeps=sweeps, seed=seed)


def _bosons_hist(N, d, TTs, nsweep):
    Tc = trap_Tc(N, d)
    out = {}
    for j, TT in enumerate(TTs):
        b = 1 / (TT * Tc)
        r = boson_pimc(N, b, d, nsweep=nsweep, ntherm=5000, seed=11 + j)
        ex = ideal_bosons_exact(N, b, d)
        out[f"mc{j}"], out[f"err{j}"], out[f"ex{j}"] = r["pi"], r["pi_err"], ex["pi"]
        out[f"n0_{j}"] = np.array(ex["n0"])
    out["TT"] = np.array(TTs)
    return out


def bosons_hist(N=16, d=2, TTs=(1.2, 0.6, 0.3), nsweep=200000):
    """Distribution des longueurs de cycle : PIMC (Krauth) et récurrence exacte, pour plusieurs T/Tc."""
    return cached("bhist", _bosons_hist, N=N, d=d, TTs=tuple(TTs), nsweep=nsweep)


def _bosons_hot(nframes, f0, **film):
    """Agitation thermique à T fixe autour de l'image f0 du film (bain thermique local, P fixé), jouée à l'envers :
    la dernière image est exactement l'image f0 du film, d'où un raccord parfait avec le refroidissement."""
    from pisim import _sliced_sweeps
    F = bosons_film(**film)
    X = F["X"][f0].astype(float).copy(); P = F["P"][f0].copy(); Pinv = np.argsort(P)
    beta = 1 / (F["TT"][f0] * F["Tc"])
    out = [X.astype(np.float32).copy()]
    for k in range(nframes - 1):
        _sliced_sweeps(X, P, Pinv, beta, 1, 0, 8, 100 + k, np.zeros(1), np.zeros(2), 0, 0, 0.15)
        out.append(X.astype(np.float32).copy())
    return dict(X=np.array(out[::-1]), P=P)


def bosons_hot(f0, nframes=600):
    return cached("bhot", _bosons_hot, nframes=nframes, f0=f0)


# ---------------------------------------------------------------- 2 — Van Vleck–Gutzwiller
def _vvg(t):
    from pisim import vvg_point
    r = vvg_point(t); r2 = vvg_point(t, maslov=False)
    keep = (r["p0"] > -4.5) & (r["p0"] < 6.5)
    return dict(X=r["X"], kex=r["kex"], ksc=r["ksc"], ksc0=r2["ksc"], p0=r["p0"][keep][::5], xf=r["xf"][keep][::5],
                p0all=r["p0"], xfall=r["xf"], S=r["S"], m12=r["m12"], nu=r["nu"])


def vvg(t=2.5):
    return cached("vvg", _vvg, t=t)


# ---------------------------------------------------------------- 4a — instantons
def _instantons(lam, a, beta, M, nsweep, Lseg):
    from pisim import dw_pimc, dw_exact, fit_gap, dw_instanton
    r = dw_pimc(lam, a, beta, M, nsweep=nsweep, nsnap=20, seed=3, Lseg=Lseg)
    ex = dw_exact(lam, a, beta, r["tau"])
    fits = [fit_gap(r["tau"], Cb, beta, 2.0, 20.0) for Cb in r["Cblocks"]]
    dEi, S0, w = dw_instanton(lam, a)
    g = 1 / (4 * w * a * a)
    return dict(tau=r["tau"], C=r["C"], Cerr=r["Cerr"], Cex=ex["C"], E=ex["E"], snaps=r["snaps"],
                fit=fit_gap(r["tau"], r["C"], beta, 2.0, 20.0), fit_err=np.std(fits) / np.sqrt(len(fits)),
                inst=dEi * (1 - 71 * g / 12), S0=S0, w=w)


def instantons(lam=0.2, a=1.8, beta=80.0, M=800, nsweep=150000, Lseg=40):
    return cached("inst", _instantons, lam=lam, a=a, beta=beta, M=M, nsweep=nsweep, Lseg=Lseg)


# ---------------------------------------------------------------- v2 — paquets d'ondes (split-step, exact)
def _packet_map(kind, hbar, T, nt, xlo, xhi, nx):
    from pisim import _split_step
    L = 20.0; n = 2048
    x = np.linspace(-L, L, n, endpoint=False)
    if kind == "ball":                                     # V = g x, paquet lancé vers le haut (p0 = gT/2)
        g, s = 9.8, 0.4
        V = g * x
        psi = (np.pi * s * s) ** -0.25 * np.exp(-x ** 2 / (2 * s * s) + 1j * (g * T / 2) * x / hbar)
    else:                                                  # ressort ω = 1, forme asymétrique à deux bosses
        V = 0.5 * x ** 2
        psi = np.exp(-(x - 1.8) ** 2 / (2 * 0.25 ** 2)) + 0.6 * np.exp(-(x - 0.9) ** 2 / (2 * 0.25 ** 2)) + 0j
        psi /= np.sqrt(np.sum(abs(psi) ** 2) * (x[1] - x[0]))
    psi0 = psi.copy()
    ts = np.linspace(0, T, nt); xs = np.linspace(xlo, xhi, nx)
    rho = np.empty((nt, nx)); mean = np.empty(nt)
    states = {}
    for k in range(nt):
        if k:
            psi = _split_step(psi, x, V, hbar, ts[k] - ts[k - 1], 2e-4)
        d = abs(psi) ** 2
        rho[k] = np.interp(xs, x, d); mean[k] = np.sum(x * d) / np.sum(d)
        states[k] = psi
    out = dict(ts=ts, xs=xs, rho=rho, mean=mean)
    if kind == "spring":
        kpi = int(np.argmin(abs(ts - np.pi)))
        mir = np.interp(-x, x, psi0.real) + 1j * np.interp(-x, x, psi0.imag)
        ov = np.sum(np.conj(mir) * states[kpi]) * (x[1] - x[0])
        out.update(phase_pi=np.angle(ov), fid_pi=abs(ov), t_pi=ts[kpi])
    return out


def packet_map(kind, hbar, T, nt=241, xlo=-3.5, xhi=7.5, nx=300):
    return cached("pmap", _packet_map, kind=kind, hbar=hbar, T=T, nt=nt, xlo=xlo, xhi=xhi, nx=nx)


# ---------------------------------------------------------------- v2 — espions partout
def _watched(nplates, delta, seed):
    from pisim import watched_density, watched_run
    # grande grille (±40) : aucun repliement par le bord, même avec 48 rangées d'espions (p_kick_validate.py)
    r = watched_density(nplates, delta, L=40.0, n=2048) if seed < 0 else watched_run(nplates, delta, seed, L=40.0, n=2048)
    x = r["x"]; full = r["dens"][-1]
    stats = dict(x2=np.sum(x ** 2 * full) / np.sum(full))
    cm = abs(x) < 3; I = full[cm]; stats["vis"] = (I.max() - I.min()) / (I.max() + I.min())
    m = abs(x) <= 9.0
    out = dict(x=x[m], zs=r["zs"], dens=r["dens"][:, m].astype(np.float32), **stats)
    if "reports" in r:
        out["reports"] = r["reports"]
    return out


def watched(nplates, delta, seed=-1):
    """seed < 0 : moyenne (matrice densité) ; sinon une expérience unique avec les rapports des espions."""
    return cached("watch2", _watched, nplates=nplates, delta=delta, seed=seed)
