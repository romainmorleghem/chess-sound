"""Épisode 05 — physique partagée (validée dans prototypes/ep05_validate.py). Unités : m = c = 1 sauf mention."""
import numpy as np


# ---------- pendule : H = p²/2 − cos q ; flot de Hamilton intégré par RK4
def pend_H(q, p):
    return p * p / 2 - np.cos(q)


def pend_flow(q, p):
    return p, -np.sin(q)


def rk4_path(q0, p0, T, n, flow=pend_flow):
    dt = T / n
    out = np.zeros((n + 1, 2))
    out[0] = q0, p0
    q, p = q0, p0
    for i in range(n):
        k1 = flow(q, p)
        k2 = flow(q + dt / 2 * k1[0], p + dt / 2 * k1[1])
        k3 = flow(q + dt / 2 * k2[0], p + dt / 2 * k2[1])
        k4 = flow(q + dt * k3[0], p + dt * k3[1])
        q += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        p += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        out[i + 1] = q, p
    return out


# ---------- temps propre d'une ligne d'univers x(t), t ∈ [0, T] (c = 1)
def proper_time(t, x):
    v = np.gradient(x, t)
    f = np.sqrt(np.clip(1 - v * v, 0, None))
    return float(np.sum((f[1:] + f[:-1]) * np.diff(t)) / 2)


def wiggly(t, T, amp, n):
    return amp * np.sin(n * np.pi * t / T)


# ---------- charge dans un champ B uniforme (B ẑ), relativiste : d(γ m v)/dt = q v × B
def cyclotron(v0, B=1.0, q=1.0, m=1.0, T=20.0, n=20000):
    """Intègre (RK4) ; renvoie positions, vitesses. Départ en (0,0), vitesse (v0, 0)."""
    g = 1 / np.sqrt(1 - v0 * v0)
    w = q * B / (g * m)                      # |v| et γ conservés : pulsation q B /(γ m)
    def f(s):
        x, y, vx, vy = s
        return np.array([vx, vy, w * vy, -w * vx])
    s = np.array([0.0, 0.0, v0, 0.0])
    dt = T / n
    out = np.zeros((n + 1, 4)); out[0] = s
    for i in range(n):
        k1 = f(s); k2 = f(s + dt / 2 * k1); k3 = f(s + dt / 2 * k2); k4 = f(s + dt * k3)
        s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out[i + 1] = s
    return out


# ---------- tenseur électromagnétique (métrique +,−,−,−), F_{μν} = ∂_μ A_ν − ∂_ν A_μ
G = np.diag([1.0, -1, -1, -1])


def F_lower(E, B):
    E1, E2, E3 = E; B1, B2, B3 = B
    return np.array([[0, E1, E2, E3], [-E1, 0, -B3, B2], [-E2, B3, 0, -B1], [-E3, -B2, B1, 0]], dtype=float)


def F_upper(E, B):
    return G @ F_lower(E, B) @ G


def EB_from_upper(Fu):
    E = np.array([Fu[1, 0], Fu[2, 0], Fu[3, 0]])          # E^i = F^{i0}
    B = np.array([-Fu[2, 3], -Fu[3, 1], -Fu[1, 2]])       # B^i = −½ ε^{ijk} F^{jk}
    return E, B


def boost_x(beta):
    g = 1 / np.sqrt(1 - beta * beta)
    L = np.eye(4)
    L[0, 0] = L[1, 1] = g
    L[0, 1] = L[1, 0] = -g * beta
    return L


def boosted_EB(E, B, beta):
    L = boost_x(beta)
    return EB_from_upper(L @ F_upper(E, B) @ L.T)
