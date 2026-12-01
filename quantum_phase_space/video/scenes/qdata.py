"""Données des scènes (calculées une fois, mises en cache) : images RGB de W et de densités classiques."""
import numpy as np
from qsim import (cached, wigner, split_step, coherent_packet, classical_cloud, density, fock_wigner, cat_wigner,
                  hermite_functions, coherent_coeffs, colorize)

PEND_XS = np.linspace(-np.pi, np.pi, 241)
PEND_PS = np.linspace(-2.6, 2.6, 201)


def _pendulum(hbar, T, nframes, th0, p0):
    x = np.linspace(-np.pi, np.pi, 256, endpoint=False)
    dt = 0.002
    every = int(round(T / (nframes - 1) / dt))
    st = split_step(coherent_packet(x, th0, p0, hbar), x, -np.cos(x), hbar, dt, every * (nframes - 1), every)
    Wq = np.array([wigner(s, x, hbar, PEND_XS, PEND_PS) for s in st], dtype=np.float32)
    X, P = classical_cloud(th0, p0, hbar, 300000, lambda q: -np.sin(q), T, nframes)
    Wc = np.array([density(X[k], P[k], PEND_XS, PEND_PS) for k in range(nframes)], dtype=np.float32)
    dA = (PEND_XS[1] - PEND_XS[0]) * (PEND_PS[1] - PEND_PS[0])
    neg = np.array([-(w[w < 0]).sum() * dA for w in Wq])
    margq = np.array([np.abs(s) ** 2 for s in st], dtype=np.float32)
    return dict(t=np.linspace(0, T, nframes), Wq=Wq, Wc=Wc, neg=neg, x=x, margq=margq)


def pendulum(hbar=0.15, T=30.0, nframes=601, th0=1.25, p0=0.0):
    return cached("pend", _pendulum, hbar=hbar, T=T, nframes=nframes, th0=th0, p0=p0)


def _kerr(alpha, nframes, nmax):
    x = np.linspace(-10, 10, 400, endpoint=False)
    xs = np.linspace(-6, 6, 201); ps = xs.copy()
    phi = hermite_functions(nmax, x); c = coherent_coeffs(alpha, nmax); n = np.arange(nmax + 1)
    f = np.linspace(0, 0.5, nframes)                        # fraction de la période de renaissance
    W = np.array([wigner((c * np.exp(-2j * np.pi * fr * n ** 2))[:, None].__mul__(phi).sum(0), x, 1.0, xs, ps)
                  for fr in f], dtype=np.float32)
    return dict(f=f, W=W, xs=xs, ps=ps)


def kerr(alpha=3.0, nframes=721, nmax=45):
    return cached("kerr", _kerr, alpha=alpha, nframes=nframes, nmax=nmax)


def _double_well(lam, a, x0, T, nframes):
    x = np.linspace(-8, 8, 512, endpoint=False)
    V = lam * (x ** 2 - a ** 2) ** 2
    w = np.sqrt(8 * lam * a * a)
    dt = 0.004
    every = int(round(T / (nframes - 1) / dt))
    st = split_step(coherent_packet(x, x0, 0.0, 1.0, omega=w), x, V, 1.0, dt, every * (nframes - 1), every)
    xs = np.linspace(-4, 4, 241); ps = np.linspace(-3.2, 3.2, 193)
    W = np.array([wigner(s, x, 1.0, xs, ps) for s in st], dtype=np.float32)
    PR = np.array([(np.abs(s[x > 0]) ** 2).sum() * (x[1] - x[0]) for s in st])
    X, P = classical_cloud(x0, 0.0, 1.0, 200000, lambda q: -4 * lam * q * (q * q - a * a), T, nframes, omega=w)
    PRc = (X > 0).mean(axis=1)
    E = float(np.real(np.sum(np.conj(st[0]) * (V * st[0] - 0.5 * np.fft.ifft(-(2 * np.pi * np.fft.fftfreq(len(x), x[1] - x[0])) ** 2 * np.fft.fft(st[0])))) * (x[1] - x[0])))
    return dict(t=np.linspace(0, T, nframes), W=W, xs=xs, ps=ps, PR=PR, PRc=PRc, E=E)


def double_well(lam=0.1, a=2.0, x0=-2.0, T=40.0, nframes=401):
    return cached("dwell", _double_well, lam=lam, a=a, x0=x0, T=T, nframes=nframes)


def rgb_frames(W, vmax):
    return [colorize(w, vmax) for w in W]
