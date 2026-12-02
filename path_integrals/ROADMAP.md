# Intégrale de chemins — feuille de route

Même format que `quantum_phase_space/` (branche `claude/quantum-phase-space`) : `video/scenes/pc.py` (helper, `QC_CHECK=1`),
`pisim.py` (simulations numpy/numba), `pidata.py` (données des scènes, cache `media/pi_cache`), `render.py`, `synthese/` (PDF).

## Plan retenu
- **Cœur** : 1 tube de Feynman (Trotter exact, curseur ħ) · 2 Van Vleck–Gutzwiller (tir, indice de Morse, vs split-step)
  · 4a PIMC double puits, instantons, ΔE par ⟨x(0)x(τ)⟩ · **4b bosons qui s'enlacent (pièce maîtresse)**.
- **Optionnels** : 3 Aharonov–Bohm par enroulement · 6 damier de Feynman → Dirac.
- **Point d'orgue possible** : 5 thimbles de Lefschetz (prototype séparé).
- Non retenus pour l'instant : 4c fermions/signe, 7 (Lévy, Feynman–Kac, Schilder, Gelfand–Yaglom).

## Prototypes (`prototypes/`, figures dans `prototypes/fig/`)
### 4b — `p4b_bosons.py` (≈ 10 s)
Algorithme de Krauth : positions + permutation, liens exacts de Mehler (aucun pas de Trotter), bain thermique des positions,
échanges de paires par Metropolis. Chemins affichés = ponts harmoniques exacts. N = 64, 3D, T_c = (N/ζ(3))^{1/3} = 3.76.

| T/T_c | E/N exact | E/N PIMC | n0/N exact | P(cycle > N/2) exact | PIMC | χ²/ddl cycles |
|---|---|---|---|---|---|---|
| 1.5 | 16.588 | 16.586 ± 0.018 | 0.006 | 0.000 | 0.000 | 1.03 |
| 1.0 | 10.359 | 10.363 ± 0.025 | 0.032 | 0.000 | 0.000 | 0.46 |
| 0.8 | 7.104 | 7.155 ± 0.030 | 0.156 | 0.000 | 0.000 | 1.24 |
| 0.6 | 3.575 | 3.579 ± 0.015 | 0.562 | 0.080 | 0.079 ± 0.001 | 1.35 |
| 0.4 | 1.996 | 1.996 ± 0.003 | 0.839 | 0.339 | 0.341 ± 0.002 | 1.50 |

Sous T_c, la distribution des longueurs de cycle devient plate (π_k ≈ cste jusqu'à ~N) : signature visuelle du condensat.
À faire pour la scène : N ≈ 12–20 en 2D, temps imaginaire enroulé sur un cylindre pour voir une boucle faire k tours.

### 5 — `p5_thimbles.py` (≈ 2 min)
(a) Airy : Σ n_σ I_σ = 2π Ai(a) à 1e-7 près ; une seule selle contribue pour a > 0, les deux pour a < 0.
(b) Propagateur V = x²/2 + x⁴/4, t = 1, N pas : quadrature sur la variété flotée (flot holomorphe + jacobienne, RK4)
= split-step avec les mêmes N pas de Trotter (écart 2e-5 pour N = 2, 6e-5 pour N = 3). Phase moyenne :
0.09 → 0.86 (N = 2) et 0.006 → 0.83 (N = 3) pour un temps de flot 0 → 0.2. Le tapis oscillant devient une bosse.
Réserve : la phase moyenne par Metropolis pour N = 4–6 est indicative (3000 tirages, mélange non vérifié).

## Simulations 1, 2, 4a — validées (`prototypes/p124_validate.py`, figure `p124_figures.py` → `fig/p124.png`)
### 1 — tube (oscillateur, x_a = −1, x_b = 0.5, ħ = 0.1)
Somme sur les chemins à N tranches calculée exactement (intégrale gaussienne en dimension N − 1) vs Mehler :
| t | ν | N = 8 | 32 | 128 | 512 | λ<0 |
|---|---|---|---|---|---|---|
| 1.0 | 0 | 2.8e-2 | 1.7e-3 | 1.1e-4 | 6.8e-6 | 0 |
| 2.5 | 0 | 6.4e-2 | 4.0e-3 | 2.5e-4 | 1.6e-5 | 0 |
| 4.0 | 1 | 1.8e-1 | 1.1e-2 | 7.1e-4 | 4.5e-5 | 1 |
| 7.0 | 2 | 8.2e-1 | 4.0e-1 | 2.6e-2 | 1.6e-3 | 2 |
Erreur ∝ 1/N² ; nombre de valeurs propres négatives de la seconde variation = indice de Maslov (théorème de Morse).
Tube = 1re zone de Fresnel, demi-largeur √(2πħ sin t_k sin(t−t_k)/sin t) ∝ √ħ.
### 2 — Van Vleck–Gutzwiller (V = x²/2 + x⁴/4, x0 = 1.5, point à point, source σ = 0.4ħ)
Tir (Verlet + équation linéarisée, ν = zéros de m12 = ∂x/∂p0) vs split-step. Erreur L2 sur les X éclairés à plus de 0.25
de tout pli ; contrôle harmonique λ = 0 : 0.002.
| t | ħ | chemins x0→0.3 | ν max | err VVG | sans Maslov |
|---|---|---|---|---|---|
| 1.0 | 0.05 | 2 | 1 | 0.009 | 0.141 |
| 2.5 | 0.05 / 0.025 / 0.0125 | 3 | 3 | 0.019 / 0.009 / 0.005 | ≈ 1.5 |
| 5.0 | 0.05 / 0.025 | 5 | 6 | 0.158 / 0.079 | ≈ 1.6 |
Erreur ∝ ħ ; sans la phase de Maslov, tout est faux. Près des plis (caustiques), la formule primitive diverge
(pic) et rate la queue d'Airy du côté ombre — à montrer tel quel dans la vidéo.
Écueil rencontré : un paquet gaussien intégré sur x_i ne marche pas (le bord net des caustiques tue les compensations).
### 4a — instantons (λ = 0.2, a = 1.5, β = 40, M = 400)
ΔE exact 0.2925, PIMC (ajustement ch sur ⟨x(0)x(τ)⟩, τ ∈ [2, 8]) 0.2921 ± 0.0093 ; C(τ) PIMC vs exact max |z| = 0.8.
Formule de l'instanton ΔE = ħω (2/√(πg)) e^{−S0/ħ} (1 − 71g/12) / exact : 1.148 (S0 = 2.8), 1.063 (4.9), 1.017 (7.8),
1.006 (11.7), 1.003 (16.6). Pour la scène : barrière plus profonde (a = 1.8, S0 ≈ 4.9, β ≈ 120) → sauts nets.

## Scènes rendues (480p, QC_CHECK propre) : s02 tube 3:05, s03 Van Vleck–Gutzwiller 2:43, s07 instantons 3:00
`cd path_integrals/video && QC_CHECK=1 python3 render.py --only s02 s03 s07`
- s03 : la courbe « exacte » et la somme VVG sont toutes deux calculées pour une source étroite σ = 0.4ħ = 0.02
  (cohérent des deux côtés ; non dit dans le commentaire).
- s07 : barrière a = 1.8 (S0 = 4.9), β = 80, M = 800, 1.5·10⁵ balayages : ΔE PIMC 0.073 ± 0.003, exact 0.0768
  (1.3σ), instanton (avec 1 − 71g/12) 0.082.

## Scène s08 (bosons) — ABANDONNÉE à la demande (code conservé, hors render.py). Ancien brouillon (480p, 2 min 48, QC_CHECK propre)
`cd path_integrals/video && QC_CHECK=1 python3 render.py --only s08` (≈ 2 min 30 ; données en cache ≈ 30 s la 1re fois).
- Film : PIMC à tranches (`sliced_*` dans pisim), N = 16, 2D, M = 32 perles, liens de Mehler exacts ; mouvements :
  bain thermique par perle, segments régénérés (ponts harmoniques), translation de cycle, échanges sur ℓ = 8 liens.
  Validé contre la récurrence (N = 16, 2D) : E/N à 1σ, χ²/ddl cycles 0.4–1.7. Refroidissement 2 → 0.25 Tc,
  240 états d'équilibre (30 balayages complets entre deux), interpolés dans la scène.
- Introduction à T fixe : agitation locale (P fixé) jouée à l'envers → raccord exact avec la 1re image du film.
- Histogrammes : Krauth, 2·10⁵ balayages, T/Tc = 1.2, 0.6, 0.3, + courbes exactes.
- Reste : relecture du texte, rythme ; vérifier la lisibilité des petites boucles en 1080p.

## Environnement (session neuve)
```bash
apt-get install -y libcairo2-dev libpango1.0-dev pkg-config texlive-latex-base texlive-latex-extra texlive-fonts-recommended texlive-science dvisvgm cm-super
pip install numpy scipy matplotlib numba soundfile
# srt : pas de roue, installation à la main (+ dist-info pour que pip le voie)
pip download --no-deps --no-binary :all: srt -d /tmp/srt && tar xzf /tmp/srt/srt-*.tar.gz -C /tmp/srt && cp /tmp/srt/srt-*/srt.py $SP/
mkdir $SP/srt-3.5.3.dist-info && printf 'Metadata-Version: 2.1\nName: srt\nVersion: 3.5.3\n' > $SP/srt-3.5.3.dist-info/METADATA
pip install manim kokoro-onnx
# modèles : ~/.cache/kokoro/{kokoro-v1.0.onnx,voices-v1.0.bin}
#   https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/
```
(`SP=$(python3 -c 'import site;print(site.getsitepackages()[0])')`)
