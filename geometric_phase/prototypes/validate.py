"""Vérifications numériques de l'épisode 1 (pendule de Foucault). Tout ce qui est affirmé à l'écran est testé ici.
    python3 geometric_phase/prototypes/validate.py"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "scenes"))
import sphgeo as g  # noqa: E402

PI = np.pi
OK = []


def check(name, cond, info=""):
    OK.append(bool(cond))
    print(("✓ " if cond else "✗ ") + name + (f"  [{info}]" if info else ""))


def ang(a):
    return (a + PI) % (2 * PI) - PI


# ---- §f00 : chiffres du pendule
SID = 23 + 56 / 60 + 4.09 / 3600                      # jour sidéral (h)
lat_paris = np.radians(48.85)
check("Paris : sin λ = 0,753", abs(np.sin(lat_paris) - 0.753) < 5e-4, f"{np.sin(lat_paris):.4f}")
check("Paris : 11,3°/h", abs(360 * np.sin(lat_paris) / SID - 11.33) < 0.01, f"{360 * np.sin(lat_paris) / SID:.3f}")
check("Paris : un tour en 31,8 h", abs(SID / np.sin(lat_paris) - 31.8) < 0.05, f"{SID / np.sin(lat_paris):.2f}")
check("Pôle : un tour en 23 h 56", abs(SID / np.sin(PI / 2) - 23.934) < 1e-3)
check("Paris : 270° par jour (sidéral)", abs(360 * np.sin(lat_paris) - 271) < 1, f"{360 * np.sin(lat_paris):.1f}")


# ---- §f01 : transport parallèle numérique
def path_parallel(lat, phi_max, n=40000):
    return np.array([g.sph(lat, p) for p in np.linspace(0, phi_max, n + 1)])


def heading_of(v, lat, lon):
    return np.arctan2(np.dot(v, g.east(lat, lon)), np.dot(v, g.north(lat, lon)))


for d in (10, 30, 48.85, 70):
    lat = np.radians(d)
    for phi in (PI / 3, PI, 2 * PI):
        v = g.transport_numeric(path_parallel(lat, phi), g.north(lat, 0))
        psi = heading_of(v, lat, phi)
        check(f"cap transporté = φ sin λ  (λ={d}°, φ={np.degrees(phi):.0f}°)",
              abs(ang(psi - g.heading_parallel(lat, phi))) < 1e-3, f"{np.degrees(psi):.2f}°")
    v = g.transport_numeric(path_parallel(lat, 2 * PI), g.north(lat, 0))
    rot = np.arctan2(np.dot(np.cross(g.north(lat, 0), v), g.sph(lat, 0)), np.dot(g.north(lat, 0), v))
    check(f"holonomie = aire de la calotte 2π(1 − sin λ)  (λ={d}°)", abs(ang(rot - g.holonomy_cap(lat))) < 1e-3,
          f"{np.degrees(rot) % 360:.2f}° vs {np.degrees(g.holonomy_cap(lat)):.2f}°")

# octant : pôle → (0°,0°) → (0°,90°) → pôle ; le vecteur revient tourné de 90° = aire π/2
n = 20000
leg1 = [g.sph(PI / 2 - s, 0) for s in np.linspace(0, PI / 2, n)]
leg2 = [g.sph(0, s) for s in np.linspace(0, PI / 2, n)]
leg3 = [g.sph(s, PI / 2) for s in np.linspace(0, PI / 2, n)]
pathT = np.array(leg1 + leg2 + leg3)
v0 = np.array([1.0, 0, 0])                            # au pôle, tangent, vers le méridien 0
vT = g.transport_numeric(pathT, v0)
rotT = np.arctan2(np.dot(np.cross(v0, vT), [0, 0, 1]), np.dot(v0, vT))
check("octant : retour tourné de 90° (= aire π/2)", abs(abs(rotT) - PI / 2) < 1e-3, f"{np.degrees(rotT):.2f}°")
check("octant : somme des angles 3·90° = 180° + aire (90°)", abs(3 * 90 - (180 + np.degrees(PI / 2))) < 1e-9)
check("le long d'un grand cercle (équateur) : aucun tour", abs(ang(heading_of(
    g.transport_numeric(path_parallel(0.0, 2 * PI), g.north(0, 0)), 0, 2 * PI))) < 1e-3)

# ---- §f02 : ruban
lat = np.radians(45)
p, d = g.sph(lat, 0), g.east(lat, 0)
q = g.great_circle(p, d, PI / 2)
check("ruban droit posé vers l'est à 45° N : il suit un grand cercle qui descend vers l'équateur",
      np.degrees(np.arcsin(q[2])) < 1e-9 and abs(np.linalg.norm(q) - 1) < 1e-12, f"lat après 90° : {np.degrees(np.arcsin(q[2])):.3f}°")
for W in (0.05, 0.1):
    ex = g.wrinkle_excess(lat, W)
    check(f"bord nord plus court que le bord sud de {100 * ex:.1f} % (λ=45°, demi-largeur {W})",
          abs(ex - (np.cos(lat - W) / np.cos(lat + W) - 1)) < 1e-12 and ex > 0)
check("équateur : bords nord et sud de même longueur (aucun pli)", abs(g.wrinkle_excess(0.0, 0.1)) < 1e-12)
# bosses : longueur de chaque rangée = longueur du bord sud (papier inextensible)
lon_span, W = PI / 2, 0.08
for w in (0.0, 0.04, 0.08):
    lons = np.linspace(0, lon_span, 200001)
    P = np.array([g.tape_wrinkled(lat, L, w, W, lon_span) for L in lons[::10]])
    Lrow = np.sum(np.linalg.norm(np.diff(P, axis=0), axis=1))
    Lsouth = lon_span * np.cos(lat - W)
    check(f"bourrelets : rangée w={w} de même longueur que le bord sud", abs(Lrow / Lsouth - 1) < 0.01,
          f"{Lrow:.4f} vs {Lsouth:.4f}")
kg = []
for d in (0.0, 30.0, 60.0):
    la = np.radians(d)
    # courbure géodésique numérique : composante tangentielle (le long de −N) de l'accélération
    h = 1e-4
    s = np.cos(la)                                     # abscisse : ds = cos λ dφ
    pm, p0, pp = g.sph(la, -h), g.sph(la, 0), g.sph(la, h)
    acc = (pp - 2 * p0 + pm) / (s * h) ** 2
    kg.append(np.dot(acc, g.north(la, 0)))
check("k_g numérique = tan λ (0°, 30°, 60°)", all(abs(k - np.tan(np.radians(d))) < 1e-4 for k, d in zip(kg, (0, 30, 60))),
      ", ".join(f"{k:.4f}" for k in kg))

# ---- §f03 : cône tangent
for d in (20, 45, 48.85, 70):
    lat = np.radians(d)
    l, TH = g.cone_slant(lat), g.sector_angle(lat)
    pts = [g.cone_point(lat, 0.0, l, v, 0.3) for v in np.linspace(0, TH, 7)]
    on = max(abs(np.linalg.norm(P) - 1) + abs(np.arcsin(P[2]) - lat) for P in pts)
    check(f"cône à t=0 : la ligne u=ℓ est le parallèle (λ={d}°)", on < 1e-9)
    # tangent à la sphère le long du parallèle : la normale du cône = normale de la sphère
    P = g.cone_point(lat, 0.0, l, 1.0, 0.3)
    h = 1e-6
    a = (g.cone_point(lat, 0, l + h, 1.0, 0.3) - P) / h
    b = (g.cone_point(lat, 0, l, 1.0 + h, 0.3) - P) / h
    nrm = np.cross(a, b); nrm /= np.linalg.norm(nrm)
    check(f"cône tangent à la sphère (λ={d}°)", abs(abs(np.dot(nrm, P)) - 1) < 1e-6)
    check(f"secteur déroulé : angle 2π sin λ = {np.degrees(TH):.1f}° (λ={d}°)",
          abs(l * TH - 2 * PI * np.cos(lat)) < 1e-9)
    # isométrie : distances entre points voisins conservées pendant le déroulement
    errs = []
    for t in (0.0, 0.3, 0.7, 1.0):
        A, B = g.cone_point(lat, t, l * 0.9, 0.2, 0.3), g.cone_point(lat, t, l * 1.05, 0.25, 0.3)
        errs.append(np.linalg.norm(A - B))
    flat = np.linalg.norm(l * 0.9 * np.array([np.cos(0.2), np.sin(0.2)]) - l * 1.05 * np.array([np.cos(0.25), np.sin(0.25)]))
    check(f"déroulement isométrique (petites distances, λ={d}°)", max(abs(e - flat) for e in errs) < 2e-3,
          f"{min(errs):.4f}..{max(errs):.4f} vs {flat:.4f}")
    # t=1 : le secteur est plat (tous les points dans un plan)
    Q = np.array([g.cone_point(lat, 1.0, u, v, 0.3) for u in (0.5 * l, l) for v in np.linspace(0, TH, 5)])
    sv = np.linalg.svd(Q - Q.mean(0), compute_uv=False)
    check(f"t=1 : secteur plat (λ={d}°)", sv[-1] < 1e-9)
    # le vecteur constant du secteur, ramené sur la sphère à t=0, = le transport parallèle
    v_mid = TH / 2
    d2 = np.array([-np.cos(0.0), np.sin(0.0)])       # cap 0 (nord = −radial) au point v=0
    errs = []
    for v in np.linspace(0, TH, 9):
        lon = 0.3 + (v - v_mid) / np.sin(lat)
        V = g.cone_vec(lat, 0.0, l, v, 0.3, d2)
        psi = heading_of(V, lat, lon)
        errs.append(abs(ang(psi - (0 + v))))
    check(f"vecteur constant du secteur = transport parallèle, cap = v = φ sin λ (λ={d}°)", max(errs) < 1e-4)

# ---- §f05 : Gauss–Bonnet sur la calotte
for d in (0, 20, 48.85, 80):
    la = np.radians(d)
    tot = 2 * PI * np.cos(la) * np.tan(la) + 2 * PI * (1 - np.sin(la))
    check(f"Gauss–Bonnet calotte : virage {np.degrees(2 * PI * np.sin(la)):.1f}° + aire {np.degrees(2 * PI * (1 - np.sin(la))):.1f}° = 360° (λ={d}°)",
          abs(tot - 2 * PI) < 1e-12)
check("sphère entière : aire 4π = 2π χ (χ = 2)", abs(4 * PI - 2 * PI * 2) < 1e-12)

print(f"\n{sum(OK)}/{len(OK)} vérifications réussies")
sys.exit(0 if all(OK) else 1)
