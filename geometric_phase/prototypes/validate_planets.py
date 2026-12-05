"""Vérifications de l'épisode « et si la Terre était… » (pendule de Foucault sur d'autres planètes).
    python3 geometric_phase/prototypes/validate_planets.py"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "planets" / "scenes"))
import revgeo as rg  # noqa: E402

PI = np.pi
OK = []


def check(name, cond, info=""):
    OK.append(bool(cond))
    print(("✓ " if cond else "✗ ") + name + (f"  [{info}]" if info else ""))


def ang(a):
    return (a + PI) % (2 * PI) - PI


S, T, P, C, D = rg.sphere(), rg.torus(), rg.pseudosphere(), rg.rounded_cylinder(), rg.flat_disc()

# ---- la règle physique = la géométrie : transport parallèle le long du parallèle ⇒ cap = φ · n_z
for surf, ts in ((S, (0.3, 0.85)), (T, (0.0, 0.8, 1.6, 2.4, -0.7)), (P, (0.05, 0.6, 1.5)), (D, (0.3, 0.8)),
                 (C, (0.3, C.seg[2] + 0.2, C.seg[4] + 0.2))):
    for t in ts:
        for phi in (PI / 2, 2 * PI):
            psi = rg.transport_heading(surf, t, phi)
            want = phi * surf.nz(t)
            check(f"{surf.name}: transport le long du parallèle t={t:.2f}, φ={np.degrees(phi):.0f}° → cap φ·n_z",
                  abs(ang(psi - want)) < 2e-3, f"{np.degrees(psi):.2f}° vs {np.degrees(want):.2f}°")

# ---- chiffres affichés
check("sphère : 360° sin(48,85°) = 271°", round(S.rate(np.radians(48.85))) == 271)
check("Terre plate (disque qui tourne) : 360° partout", all(abs(D.rate(t) - 360) < 1e-6 for t in (0.05, 0.5, 0.95)))
check("cylindre : flanc 0°", all(abs(C.rate(t)) < 1e-6 for t in np.linspace(C.seg[2] + 0.01, C.seg[3] - 0.01, 5)))
check("cylindre : dessus 360°, dessous −360°", abs(C.rate(C.seg[4] + 0.1) - 360) < 1e-6 and abs(C.rate(0.1) + 360) < 1e-6)
rates_t = {d: T.rate(np.radians(d)) for d in (0, 45, 90, 135, 180)}
check("donut : 0°, 255°, 360°, 255°, 0° (équateur ext., 45°, dessus, 135°, équateur int.)",
      [round(v) for v in rates_t.values()] == [0, 255, 360, 255, 0], ", ".join(f"{v:.1f}" for v in rates_t.values()))
check("donut : dessous −360° (sens inverse)", abs(T.rate(-PI / 2) + 360) < 1e-6)
for r in (1.0, 0.9, 0.6, 0.35, 0.18):
    t = -np.log(r)
    check(f"trompette : r = {r} R → 360° × r/R = {360 * r:.0f}°", abs(P.rate(t) - 360 * r) < 1e-3, f"{P.rate(t):.2f}")

# ---- courbures
check("sphère : K = 1", abs(S.K(0.4) - 1) < 1e-4)
check("trompette : K = −1 partout", all(abs(P.K(t) + 1) < 2e-3 for t in (0.2, 0.8, 1.6)), f"{P.K(0.8):.4f}")
check("donut : K > 0 dehors, < 0 dedans, 0 sur le dessus",
      T.K(0.3) > 0 and T.K(2.8) < 0 and abs(T.K(PI / 2)) < 1e-6)
check("cylindre : K = 0 sur le flanc et les faces", abs(C.K(C.seg[2] + 0.2)) < 1e-6 and abs(C.K(0.3)) < 1e-6)
kd = C.band_curvature(C.seg[3], C.seg[4])
check("cylindre : l'arête arrondie porte 360° de courbure", abs(np.degrees(kd) - 360) < 1.0, f"{np.degrees(kd):.2f}°")

# ---- la règle : Δ(rotation par jour) le long d'un méridien = courbure de la bande traversée
for surf, (ta, tb) in ((S, (0.0, np.radians(48.85))), (T, (0.0, PI / 2)), (T, (PI / 2, PI)), (P, (0.0, 1.0)),
                       (C, (C.seg[2] + 0.1, C.seg[4] + 0.1))):
    dK = np.degrees(surf.band_curvature(ta, tb))
    dR = surf.rate(tb) - surf.rate(ta)
    check(f"{surf.name}: Δ rotation {dR:+.1f}° = courbure traversée {dK:+.1f}°  (t {ta:.2f} → {tb:.2f})",
          abs(dK - dR) < 1.0)
tot_out = np.degrees(T.band_curvature(-PI / 2, PI / 2))
tot_in = np.degrees(T.band_curvature(PI / 2, 3 * PI / 2))
check("donut : courbure +720° dehors, −720° dedans (total 0)", abs(tot_out - 720) < 1 and abs(tot_in + 720) < 1,
      f"{tot_out:.1f}, {tot_in:.1f}")

print(f"\n{sum(OK)}/{len(OK)} vérifications réussies")
sys.exit(0 if all(OK) else 1)
