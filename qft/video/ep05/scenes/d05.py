"""Épisode 05 — outils de dessin : ressort, portrait de phase du pendule."""
from qc import np, VGroup, Line, Dot, Arrow, VMobject, FG, MUTED, GOLD, TEAL, BLUE, UP, DOWN, LEFT, RIGHT
from manim import Square
from e05 import pend_H, pend_flow


def zigzag(p0, p1, n=10, w=0.16, color=MUTED, width=2.5):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0; L = np.linalg.norm(d); u = d / L; nrm = np.array([-u[1], u[0], 0])
    s = np.r_[0, np.linspace(0.12, 0.88, 2 * n + 1), 1]
    off = np.r_[0, [w * (-1) ** i for i in range(2 * n + 1)], 0]
    m = VMobject(stroke_color=color, stroke_width=width)
    m.set_points_as_corners([p0 + si * d + oi * nrm for si, oi in zip(s, off)])
    return m


def hanging(cx, y_ceil, y_mass, color=GOLD, size=0.5, n=12):
    return VGroup(zigzag([cx, y_ceil, 0], [cx, y_mass + size / 2, 0], n=n),
                  Square(side_length=size, color=color, fill_color=color, fill_opacity=0.85).move_to([cx, y_mass, 0]))


def contour_lines(ax, levels, qr=(-np.pi, np.pi), pr=(-2.6, 2.6), color=MUTED, width=1.5, opacity=0.6):
    """Lignes de niveau de H = p²/2 − cos q (tracées exactement : p = ±√(2(E + cos q)))."""
    g = VGroup()
    q = np.linspace(qr[0], qr[1], 600)
    for E in levels:
        arg = 2 * (E + np.cos(q))
        for s in (+1, -1):
            ok = arg >= 0
            if ok.sum() < 2:
                continue
            p = s * np.sqrt(np.where(ok, arg, 0))
            # morceaux contigus
            idx = np.flatnonzero(ok)
            breaks = np.flatnonzero(np.diff(idx) > 1)
            for seg in np.split(idx, breaks + 1):
                if len(seg) < 2:
                    continue
                m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
                pts = [ax.c2p(q[i], p[i]) for i in seg if pr[0] <= p[i] <= pr[1]]
                if len(pts) > 1:
                    m.set_points_as_corners(pts)
                    g.add(m)
    return g


def flow_arrows(ax, nq=13, np_=9, qr=(-np.pi, np.pi), pr=(-2.4, 2.4), color=TEAL, L=0.32):
    g = VGroup()
    for q in np.linspace(qr[0] + 0.2, qr[1] - 0.2, nq):
        for p in np.linspace(pr[0] + 0.2, pr[1] - 0.2, np_):
            dq, dp = pend_flow(q, p)
            c = ax.c2p(q, p)
            v = ax.c2p(q + dq, p + dp) - c
            n = np.linalg.norm(v)
            if n < 1e-6:
                continue
            v = v / n * L * min(1, 0.35 + 0.4 * n)
            g.add(Arrow(c - v / 2, c + v / 2, buff=0, color=color, stroke_width=2, max_tip_length_to_length_ratio=0.35,
                        max_stroke_width_to_length_ratio=10).set_opacity(0.55))
    return g
