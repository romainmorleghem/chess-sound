"""Vérifie numériquement chaque affirmation mathématique de la vidéo « The Square Root of a Vector ».

    python3 spinors/prototypes/validate.py      (≈ 2 s, imprime un tableau ✓/✗ et sort en erreur si un test échoue)
"""
import itertools
import sys

import numpy as np
from scipy.linalg import expm

OK = []


def check(name, cond, detail=""):
    OK.append(bool(cond))
    print(f"{'✓' if cond else '✗'} {name}" + (f"   [{detail}]" if detail else ""))


rng = np.random.default_rng(0)
I2 = np.eye(2)
sx, sy, sz = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)
R2 = lambda t: np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])

# ---------------------------------------------------------------- s01 : racine naïve, plan complexe
v = np.array([1.0, 0.0])
naive = lambda w: np.sqrt(w)
lhs = R2(np.pi / 4) @ naive(v)               # racine puis rotation de 45°
rhs = naive(R2(np.pi / 2) @ v + 0.0)        # rotation de 90° puis racine (composantes ≥ 0 ici)
check("racine composante par composante incompatible avec les rotations", np.linalg.norm(lhs - np.abs(rhs)) > 0.5,
      f"R45·√(1,0) = ({lhs[0]:.3f},{lhs[1]:.3f}) ≠ √(0,1) = ({abs(rhs[0]):.0f},{abs(rhs[1]):.0f})")
w = np.sqrt([np.sqrt(0.5), np.sqrt(0.5)])
check("racine naïve de (0.71, 0.71) = (0.84, 0.84), longueur 1.19 ≠ 1", np.allclose(w, 0.8409, atol=1e-4)
      and abs(np.linalg.norm(w) - 1.189) < 1e-3, f"{w[0]:.4f}, |.| = {np.linalg.norm(w):.4f}")
with np.errstate(invalid="ignore"):
    check("√ composante par composante de (−1, 0) n'existe pas dans ℝ", np.isnan(np.sqrt(np.array([-1.0, 0.0]))[0]))
for th in np.linspace(0, 4 * np.pi, 9):
    z = np.exp(1j * th)
    psi = np.exp(1j * th / 2)
    assert abs(psi ** 2 - z) < 1e-12
check("ψ = √r e^{iθ/2} : ψ² = z le long de θ ∈ [0, 4π] ; ψ(2π) = −ψ(0), ψ(4π) = ψ(0)",
      abs(np.exp(1j * np.pi) + 1) < 1e-12 and abs(np.exp(2j * np.pi) - 1) < 1e-12)
check("racine cubique : ψ = e^{iθ/3} revient à ψ(0) après 3 tours, pas avant",
      all(abs(np.exp(1j * 2 * np.pi * k / 3) - 1) > 0.5 for k in (1, 2)) and abs(np.exp(2j * np.pi) - 1) < 1e-12)

# ---------------------------------------------------------------- s02 : formule explicite, matrices gamma (2D réel)
g1, g2 = np.array([[1.0, 0], [0, -1]]), np.array([[0.0, 1], [1, 0]])
errs = []
for _ in range(1000):
    p = rng.normal(size=2)
    x = np.array([p @ g1 @ p, p @ g2 @ p])
    z = (p[0] + 1j * p[1]) ** 2
    errs.append(max(abs(x[0] - z.real), abs(x[1] - z.imag), abs(np.linalg.norm(x) - p @ p)))
check("x₁ = ψ₁² − ψ₂², x₂ = 2ψ₁ψ₂ = ψᵀγψ = (ψ₁+iψ₂)² et |x| = |ψ|²", max(errs) < 1e-12, f"max err {max(errs):.1e}")
check("γ₁² = γ₂² = 1, γ₁γ₂ = −γ₂γ₁", np.allclose(g1 @ g1, I2) and np.allclose(g2 @ g2, I2) and np.allclose(g1 @ g2, -g2 @ g1))
x = rng.normal(size=2)
check("(x₁γ₁ + x₂γ₂)² = |x|² 1", np.allclose((x[0] * g1 + x[1] * g2) @ (x[0] * g1 + x[1] * g2), (x @ x) * I2))
J = -0.5 * g1 @ g2
th = 1.234
p = rng.normal(size=2)
q = expm(th * J) @ p
check("exp(θ·(−½γ₁γ₂)) tourne ψ de θ/2 et x de θ",
      np.allclose(q, R2(th / 2) @ p) and np.allclose([q @ g1 @ q, q @ g2 @ q], R2(th) @ [p @ g1 @ p, p @ g2 @ p]))
g3 = g1 @ g2
check("trois matrices réelles 2×2 impossibles : γ₁γ₂ anticommute avec les deux mais (γ₁γ₂)² = −1",
      np.allclose(g3 @ g3, -I2) and np.allclose(g3 @ g1, -g1 @ g3))

# ---------------------------------------------------------------- s03 : 3D, Pauli, Hopf
errs = []
for _ in range(1000):
    p = rng.normal(size=2) + 1j * rng.normal(size=2)
    x = np.real([p.conj() @ s @ p for s in (sx, sy, sz)])
    errs.append(abs(np.linalg.norm(x) - np.vdot(p, p).real))
check("x_k = ψ†σ_kψ : |x| = ψ†ψ (3D)", max(errs) < 1e-12, f"max err {max(errs):.1e}")
Jz_spin = -0.25 * (sx @ sy - sy @ sx)
check("J₁₂^spin = −¼[σx,σy] = −(i/2)σz", np.allclose(Jz_spin, -0.5j * sz))
p = np.array([np.cos(0.6), np.sin(0.6) * np.exp(0.9j)])
x0 = np.real([p.conj() @ s @ p for s in (sx, sy, sz)])
Rz = lambda t: np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])
errs = []
for t in np.linspace(0, 4 * np.pi, 41):
    q = expm(t * Jz_spin) @ p
    errs.append(np.abs(np.real([q.conj() @ s @ q for s in (sx, sy, sz)]) - Rz(t) @ x0).max())
check("ψ → exp(θJ^spin)ψ fait tourner x = ψ†σψ de +θ autour de z", max(errs) < 1e-12)
check("ψ₁ tourne de −θ/2, ψ₂ de +θ/2 ; exp(2πJ^spin) = −1, exp(4πJ^spin) = +1",
      np.allclose(expm(2 * np.pi * Jz_spin), -I2) and np.allclose(expm(4 * np.pi * Jz_spin), I2)
      and np.allclose(expm(1.0 * Jz_spin), np.diag([np.exp(-0.5j), np.exp(0.5j)])))
# pas de « racine cubique » en 3D : on vérifie le relèvement d'une boucle autour d'un axe quelconque
n = rng.normal(size=3); n /= np.linalg.norm(n)
Jn = -0.5j * (n[0] * sx + n[1] * sy + n[2] * sz)
check("un tour autour de n'importe quel axe : −1 ; deux tours : +1", np.allclose(expm(2 * np.pi * Jn), -I2)
      and np.allclose(expm(4 * np.pi * Jn), I2))


# ---------------------------------------------------------------- s04 : boule des rotations
def rot_vec(R):
    """Point de la boule de rayon π (axe × angle) associé à R ∈ SO(3)."""
    ang = np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))
    if ang < 1e-9:
        return np.zeros(3)
    ax = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]])
    if np.linalg.norm(ax) < 1e-9:           # angle π
        w, V = np.linalg.eigh((R + np.eye(3)) / 2)
        ax = V[:, -1]
    return ang * ax / np.linalg.norm(ax)


pts = np.array([rot_vec(Rz(t)) for t in np.linspace(0, 2 * np.pi, 9)])
check("un tour autour de z = diamètre : centre → pôle nord, pôle sud → centre",
      np.allclose(pts[:, :2], 0) and np.isclose(pts[3, 2], 0.75 * np.pi) and np.isclose(pts[5, 2], -0.75 * np.pi))
R = Rz(np.pi)
check("rotation de π autour de n = rotation de π autour de −n (points opposés identifiés)",
      np.allclose(R, expm(np.pi * np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 0]]))))


# boucles animées de s04b (module ballgeo) : vraies déformations, relevé spinoriel, sauts par paires
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1] / "video" / "scenes"))
import ballgeo as bg  # noqa: E402

T = np.linspace(0, 1, 2001)


def rot_dist(v, w):
    return (Rotation.from_rotvec(v).inv() * Rotation.from_rotvec(w)).magnitude()


def jumps(fn):
    """Nombre de passages par le bord sur la boucle FERMÉE (échantillons au milieu des pas, jamais pile sur le bord)."""
    P = np.array([bg.ball(fn(t)) for t in (T[:-1] + T[1:]) / 2])
    P = np.vstack([P, P[:1]])
    return int(np.sum(np.linalg.norm(np.diff(P, axis=0), axis=1) > 1.0))


from scipy.spatial.transform import Rotation  # noqa: E402
fams = {"two_turns": [lambda t, s=s: bg.two_turns(s, t) for s in np.linspace(0, 1, 21)],
        "back_forth": [lambda t, A=A: bg.back_forth(A, t) for A in np.linspace(2 * np.pi, 0, 21)],
        "stuck": [lambda t, u=u: bg.stuck(u, t) for u in np.linspace(0, 1, 21)]}
ok_closed = all(rot_dist(f(0.0), f(1.0)) < 1e-9 for L in fams.values() for f in L)
ok_based = all(rot_dist(f(0.0), np.zeros(3)) < 1e-9 for k in ("two_turns", "back_forth") for f in fams[k])
ok_cont = max(max(rot_dist(f(a), f(b)) for a, b in zip(T[:-1], T[1:])) for L in fams.values() for f in L) < 0.02
check("s04b : toutes les boucles sont fermées et continues (cube continu) ; deux tours et aller-retour partent du centre",
      ok_closed and ok_based and ok_cont)
check("s04b : aller-retour A = 2π est exactement la boucle « deux tours » inclinée jusqu'en bas (s = 1)",
      max(rot_dist(bg.back_forth(2 * np.pi, t), bg.two_turns(1.0, t)) for t in T) < 1e-9)
g = lambda s_, t: bg.two_turns(s_, t)
cont_s = max(rot_dist(g(a, t), g(b, t)) for t in T[::50] for a, b in zip(np.linspace(0, 1, 201)[:-1], np.linspace(0, 1, 201)[1:]))
check("s04b : la famille « deux tours » varie continûment avec l'inclinaison s (vraie déformation)", cont_s < 0.1,
      f"pas max {cont_s:.3f}")
signs = {k: {bg.spin_lift_sign([f(t) for t in T]) for f in L} for k, L in fams.items()}
check("s04b : relevé spinoriel : un tour → −1 (toutes les boucles « stuck ») ; deux tours, aller-retour → +1",
      signs == {"two_turns": {1}, "back_forth": {1}, "stuck": {-1}}
      and bg.spin_lift_sign([bg.one_turn(t) for t in T]) == -1, str(signs))
J2 = {jumps(f) for f in fams["two_turns"]}
JA = [jumps(f) for f in fams["back_forth"]]
JS = {jumps(f) for f in fams["stuck"]}
As = np.linspace(2 * np.pi, 0, 21)
check("s04b : sauts : deux tours → 2 pour tout s ; aller-retour → 2 si A > π, 0 si A < π ; un tour → 1 (toujours impair)",
      J2 == {2} and all((j == 2) == (A > np.pi + 1e-9) and j in (0, 2) for j, A in zip(JA, As) if abs(A - np.pi) > 1e-6)
      and all(j % 2 == 1 for j in JS), f"{J2}, {JA}, {JS}")

# ---------------------------------------------------------------- s05/s06 : Clifford en toute dimension, J^spin
def gammas(n):
    """n matrices hermitiennes 2^{⌊n/2⌋}×2^{⌊n/2⌋}, de carré 1, qui anticommutent (Jordan–Wigner)."""
    m = n // 2
    out = []
    for k in range(m):
        for s in (sx, sy):
            mats = [sz] * k + [s] + [I2] * (m - k - 1)
            out.append(_kron(mats))
    if n % 2:
        out.append(_kron([sz] * m) if m else np.eye(1, dtype=complex))
    return out


def _kron(ms):
    r = np.eye(1, dtype=complex)
    for M in ms:
        r = np.kron(r, M)
    return r


def Jvec(n, mu, nu):
    M = np.zeros((n, n))
    M[mu, nu] -= 1
    M[nu, mu] += 1
    return M


def comm_ok(J, n):
    worst = 0.0
    d = np.eye(n)
    for mu, nu, rh, si in itertools.product(range(n), repeat=4):
        lhs = J[mu][nu] @ J[rh][si] - J[rh][si] @ J[mu][nu]
        rhs = (-d[nu, rh] * J[mu][si] + d[mu, rh] * J[nu][si] - d[mu, si] * J[nu][rh] + d[nu, si] * J[mu][rh])
        worst = max(worst, np.abs(lhs - rhs).max())
    return worst


for n in range(2, 9):
    G = gammas(n)
    N = G[0].shape[0]
    cl = max(np.abs(G[a] @ G[b] + G[b] @ G[a] - 2 * (a == b) * np.eye(N)).max() for a in range(n) for b in range(n))
    Js = [[-0.25 * (G[a] @ G[b] - G[b] @ G[a]) for b in range(n)] for a in range(n)]
    Jv = [[Jvec(n, a, b) for b in range(n)] for a in range(n)]
    e = (cl, comm_ok(Jv, n), comm_ok(Js, n), np.abs(expm(2 * np.pi * Js[0][1]) + np.eye(N)).max(),
         np.abs(expm(2 * np.pi * Jv[0][1]) - np.eye(n)).max())
    check(f"n = {n} : {n} matrices {N}×{N} (N = 2^⌊n/2⌋) ; J^vec et J^spin vérifient (**) ; R^spin(2π) = −1, R^vec(2π) = 1",
          max(e) < 1e-10, "erreurs " + ", ".join(f"{v:.0e}" for v in e))

# dimension 2^n : tous les produits de sous-ensembles sont linéairement indépendants ; N² = 2^n pour n pair
for n in range(1, 9):
    G = gammas(n)
    N = G[0].shape[0]
    prods = []
    for k in range(n + 1):
        for S in itertools.combinations(range(n), k):
            M = np.eye(N, dtype=complex)
            for i in S:
                M = M @ G[i]
            prods.append(M.ravel())
    rank = np.linalg.matrix_rank(np.array(prods))
    if n % 2 == 0:
        check(f"n = {n} : les 2^n produits engendrent toutes les matrices {N}×{N} (N² = 2^n, spineur = √dim)",
              rank == 2 ** n == N * N, f"rang {rank}")
    else:
        check(f"n = {n} : 2^n produits, N = 2^⌊n/2⌋ ; algèbre = 2 copies de M_N (ici rang {rank} = N² dans une copie)",
              rank == N * N and 2 * N * N == 2 ** n)

# ---------------------------------------------------------------- s05 : petits exemples (signature (p, q), e² = +1 pour p)
e = np.array([[0.0, -1], [1, 0]])
a, b, c, d = rng.normal(size=4)
prod = (a * I2 + b * e) @ (c * I2 + d * e)
zc = (a + 1j * b) * (c + 1j * d)
check("Cl₀,₁ : e² = −1, (a + be)(c + de) ↔ (a + ib)(c + id) → ℂ", np.allclose(e @ e, -I2)
      and np.allclose(prod, zc.real * I2 + zc.imag * e))
Q = lambda a, b, c, d: np.array([[a, -b, -c, -d], [b, a, -d, c], [c, d, a, -b], [d, -c, b, a]], float)
e1, e2 = Q(0, 1, 0, 0), Q(0, 0, 1, 0)
check("Cl₀,₂ : e₁² = e₂² = (e₁e₂)² = −1, i j k = −1 → quaternions ℍ",
      np.allclose(e1 @ e1, -np.eye(4)) and np.allclose(e2 @ e2, -np.eye(4)) and np.allclose((e1 @ e2) @ (e1 @ e2), -np.eye(4))
      and np.allclose(e1 @ e2 @ (e1 @ e2), -np.eye(4)) and np.allclose(e1 @ e2, -e2 @ e1))
basis20 = [I2, g1, g2, g1 @ g2]
check("Cl₂,₀ : {1, γ₁, γ₂, γ₁γ₂} = base de M₂(ℝ)", np.linalg.matrix_rank(np.array([b.ravel() for b in basis20])) == 4)
b30 = [np.eye(2), sx, sy, sz, sx @ sy, sx @ sz, sy @ sz, sx @ sy @ sz]
real = np.array([np.concatenate([b.real.ravel(), b.imag.ravel()]) for b in b30])
check("Cl₃,₀ : 1, σ₁, σ₂, σ₃, σ₁σ₂, σ₁σ₃, σ₂σ₃, σ₁σ₂σ₃ = iI : base réelle de M₂(ℂ)",
      np.linalg.matrix_rank(real) == 8 and np.allclose(sx @ sy @ sz, 1j * np.eye(2)))

# ---------------------------------------------------------------- s07 : classification, périodicité 8
BASE = {0: ("R", 1), 1: ("2R", 1), 2: ("R", 2), 3: ("C", 2), 4: ("H", 2), 5: ("2H", 2), 6: ("H", 4), 7: ("C", 8)}
# Cl_{p,q} (e_i² = +1 pour i ≤ p), indexé par s = (p − q) mod 8 : type de M_k(K) au rang n = 0..7 depuis Cl_{s,0}…
DIM = {"R": 1, "C": 2, "H": 4}


def cl_type(p, q):
    """(K, N, copies) avec Cl_{p,q} ≅ copies × M_N(K), par les trois règles de récurrence + Bott (aucune table en dur)."""
    if (p, q) == (0, 0):
        return ("R", 1, 1)
    if (p, q) == (1, 0):
        return ("R", 1, 2)
    if (p, q) == (0, 1):
        return ("C", 1, 1)
    if p >= 1 and q >= 1:                       # Cl_{1,1} ⊗ Cl_{p-1,q-1} = Cl_{p,q}, Cl_{1,1} = M₂(ℝ)
        K, N, c = cl_type(p - 1, q - 1)
        return (K, 2 * N, c)
    if p >= 2:                                  # Cl_{2,0} ⊗ Cl_{a,b} = Cl_{b+2,a}  →  Cl_{p,0} = M₂(ℝ) ⊗ Cl_{0,p-2}
        return tensor_R2(cl_type(0, p - 2))
    if q >= 2:                                  # Cl_{0,2} ⊗ Cl_{a,b} = Cl_{b,a+2}  →  Cl_{0,q} = ℍ ⊗ Cl_{q-2,0}
        return tensor_H(cl_type(q - 2, 0))
    raise ValueError


def tensor_R2(t):
    K, N, c = t
    return (K, 2 * N, c)


def tensor_H(t):                                 # ℍ⊗ℝ = ℍ, ℍ⊗ℂ = M₂(ℂ), ℍ⊗ℍ = M₄(ℝ)
    K, N, c = t
    return {"R": ("H", N, c), "C": ("C", 2 * N, c), "H": ("R", 4 * N, c)}[K]


def name(t):
    K, N, c = t
    s = {"R": "ℝ", "C": "ℂ", "H": "ℍ"}[K]
    core = s if N == 1 else f"M{N}({s})"
    return ("2" + core) if c == 2 else core


EXPECTED_row0 = ["ℝ", "ℂ", "ℍ", "2ℍ", "M2(ℍ)", "M4(ℂ)", "M8(ℝ)", "2M8(ℝ)", "M16(ℝ)"]       # Cl_{0,q}
EXPECTED_col0 = ["ℝ", "2ℝ", "M2(ℝ)", "M2(ℂ)", "M2(ℍ)", "2M2(ℍ)", "M4(ℍ)", "M8(ℂ)", "M16(ℝ)"]  # Cl_{p,0}
row0 = [name(cl_type(0, q)) for q in range(9)]
col0 = [name(cl_type(p, 0)) for p in range(9)]
check("Cl₀,ₙ (n = 0..8) : " + " ".join(row0), row0 == EXPECTED_row0)
check("Clₙ,₀ (n = 0..8) : " + " ".join(col0), col0 == EXPECTED_col0)
dims = all(c * DIM[K] * N * N == 2 ** (p + q) for p in range(10) for q in range(10) for K, N, c in [cl_type(p, q)])
check("dimension réelle de Cl_{p,q} = 2^{p+q} pour p, q ≤ 9", dims)
per = all(cl_type(p + 8, q)[0] == cl_type(p, q)[0] and cl_type(p + 8, q)[1] == 16 * cl_type(p, q)[1]
          and cl_type(p, q + 8)[0] == cl_type(p, q)[0] and cl_type(p, q + 8)[1] == 16 * cl_type(p, q)[1]
          for p in range(6) for q in range(6))
check("Bott : Cl_{p+8,q} = Cl_{p,q+8} = Cl_{p,q} ⊗ M₁₆(ℝ)", per)
mod8 = all(cl_type(p, q)[0] == cl_type(p2, q2)[0] and cl_type(p, q)[2] == cl_type(p2, q2)[2]
           for p in range(8) for q in range(8) for p2 in range(8) for q2 in range(8) if (p - q - p2 + q2) % 8 == 0)
check("le type (ℝ, ℂ, ℍ, simple ou double) ne dépend que de p − q mod 8", mod8)
print("   table Cl_{p,q} (p lignes, q colonnes) :")
for p in range(9):
    print("   " + " ".join(f"{name(cl_type(p, q)):>8}" for q in range(9)))

# ---------------------------------------------------------------- s08 : Dirac
G4 = gammas(4)
g0 = 1j * G4[0]
gam = [g0, G4[1], G4[2], G4[3]]
eta = np.diag([-1, 1, 1, 1])
cl = max(np.abs(gam[a] @ gam[b] + gam[b] @ gam[a] - 2 * eta[a, b] * np.eye(4)).max() for a in range(4) for b in range(4))
k = rng.normal(size=4)
D = sum(k[m] * gam[m] for m in range(4))
check("Dirac : 4 matrices 4×4, (γ⁰)² = −1, (γⁱ)² = +1, anticommutent ; (γ^μ k_μ)² = (−k₀² + k²) 1",
      cl < 1e-12 and np.allclose(D @ D, (-k[0] ** 2 + k[1:] @ k[1:]) * np.eye(4)))

print(f"\n{sum(OK)}/{len(OK)} vérifications réussies")
sys.exit(0 if all(OK) else 1)
