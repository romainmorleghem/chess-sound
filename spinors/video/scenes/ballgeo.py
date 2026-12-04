"""Géométrie de la boule des rotations (numpy/scipy seulement, testée dans prototypes/validate.py).

Un point p de la boule de rayon π (|p| ≤ π) est la rotation d'axe p/|p| et d'angle |p| ; deux points opposés du bord sont
la même rotation. Une boucle est une fonction τ ∈ [0, 1] ↦ vecteur de rotation (axe × angle, angle NON ramené : c'est ce
que montre le cube) ; ball(v) donne le point dessiné dans la boule.

Familles de boucles (toutes partent du centre et y reviennent, sauf `stuck`, qui part d'un demi-tour) :
  one_turn(τ)         un tour autour de z
  stuck(u, τ)         un tour « déformé » : corde de −N'(u) à N'(u) (N' erre sur la sphère, toujours opposé à −N')
  two_turns(s, τ)     1er tour (vert, τ < ½) autour de l'axe n_s, incliné de s·π le long d'un méridien ;
                      2e tour (or, τ ≥ ½) autour de z.  s = 0 : deux tours autour de z ; s = 1 : 1er tour autour de −z
  back_forth(A, τ)    on tourne de −A autour de z puis on revient : angle −A·(1 − |1 − 2τ|). A = 2π ≡ two_turns(1, ·)
"""
import numpy as np
from scipy.spatial.transform import Rotation

PI = np.pi
Z = np.array([0.0, 0.0, 1.0])
AL = 0.14                                        # azimut du méridien d'inclinaison (dans le plan de l'écran, caméra θ = −82°)


def surf_dir(theta, az):
    return np.array([np.sin(theta) * np.cos(az), np.sin(theta) * np.sin(az), np.cos(theta)])


def ball(v):
    """Point de la boule (|p| ≤ π) représentant la rotation de vecteur v (angle quelconque)."""
    v = np.asarray(v, float)
    a = np.linalg.norm(v)
    if a < 1e-12:
        return np.zeros(3)
    w = (a + PI) % (2 * PI) - PI                 # angle ramené dans [−π, π)
    return w * v / a


def one_turn(tau):
    return 2 * PI * tau * Z


def axis_two(s):
    return surf_dir(PI * s, AL)


def two_turns(s, tau):
    if tau < 0.5:
        return 4 * PI * tau * axis_two(s)
    return 4 * PI * (tau - 0.5) * Z


def back_forth(A, tau):
    return -A * (1 - abs(1 - 2 * tau)) * Z


def wander(u):
    """Point de sortie N'(u) (vecteur unitaire) pour la boucle coincée ; N'(0) = N'(1) = pôle nord."""
    return surf_dir(1.05 * np.sin(PI * u) ** 2, 2 * PI * 1.25 * u)


def stuck(u, tau):
    """Corde de −π N' à +π N', renflée de côté (renflement nul en u = 0 et 1) ; τ = ½ est le milieu."""
    n = wander(u)
    side = np.cross(n, np.array([0.3, 0.2, 1.0]))
    side = side / (np.linalg.norm(side) + 1e-12) * 0.25 * np.sin(PI * u) ** 2
    a, b = -PI * n, PI * n
    ctrl = side * 2 * PI
    return (1 - tau) ** 2 * a + 2 * tau * (1 - tau) * ctrl + tau ** 2 * b


def matrix(v):
    return Rotation.from_rotvec(np.asarray(v, float)).as_matrix()


def spin_lift_sign(vs):
    """Relève une suite de rotations (vecteurs) dans SU(2) par continuité : +1 si le relevé revient à son point de
    départ (boucle rétractable), −1 sinon (il finit sur −ψ)."""
    qs = Rotation.from_rotvec(np.asarray(vs, float)).as_quat()
    cur = qs[0]
    for q in qs[1:]:
        cur = q if np.dot(q, cur) > 0 else -q
    return 1 if np.dot(cur, qs[0]) > 0 else -1
