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
