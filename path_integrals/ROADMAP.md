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

## Scène s08 (bosons) — brouillon rendu (480p, 2 min 48, QC_CHECK propre)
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
