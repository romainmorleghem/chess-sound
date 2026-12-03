# Intégrale de chemins — nouvelle trame (v2) : « Et s'il n'y avait plus de plaque ? »

Fil narratif : la fable (racontée par A. Zee, *QFT in a Nutshell*, ch. I.2 ; mise en scène ici avec Feynman, en disant
qu'elle est inventée) — l'élève demande au professeur ce qui se passe avec 3 trous, 4 trous… puis tant de trous qu'il
n'y a plus de plaque. On construit l'intégrale de chemins en ajoutant des trous et des murs, numériquement.

## Modèle numérique (exact, pas de main levée)
Particule d'impulsion donnée selon z : la distance z joue le rôle du temps (limite paraxiale ≡ Schrödinger 1D libre).
Amplitude d'un point x d'un plan au point x' d'un plan situé Δz plus loin :
  K(x', x; Δz) = √(k/(2πiΔz)) · exp(ik(x' − x)²/(2Δz))     (k = p/ħ)
Murs percés de trous (largeur finie w → intégrer K sur le trou, Fresnel analytique ; ou trous ponctuels pondérés).
Amplitude au détecteur = Σ_{séquences de trous} Π K  (somme sur les chemins « brisés » passant par les trous).
Validations :
  1. murs entièrement ouverts (trous jointifs, w → 0) : la somme → propagateur libre exact (composition) ;
     table erreur vs nombre de trous par mur et nombre de murs ;
  2. murs quelconques : comparaison avec propagation d'onde directe (split-step/spectre angulaire, masques) ;
  3. phase d'un segment = k(x'−x)²/2Δz = S_libre/ħ (action d'un segment droit) → e^{iS/ħ} découvert, pas postulé.

## Séquences
| # | Contenu | Calcul / validation |
|---|---|---|
| s00 | La fable en classe (3, 4, … trous, « et s'il n'y a plus de plaque ? ») | — |
| s01 | 2 fentes : amplitudes qui s'ajoutent ; 3, 4, 10 fentes | figure d'interférence vs propagation d'onde |
| s02 | 2e, 3e mur : la particule passe partout, mais par les trous ; arbre des chemins | somme sur séquences vs split-step à travers masques |
| s03 | Infinité de trous, plus de murs : particule libre | convergence → propagateur libre exact |
| s04 | Ce que valent les phases : action e^{iS/ħ} | phase segment = action/ħ |
| s05 | Tir parabolique : la balle « essaie » tous les chemins, seule la parabole survit (tube) | K exact du champ de pesanteur, e^{iS_cl/ħ} × préfacteur ; somme à N tranches |
| s06 | Oscillateur harmonique : Mehler exact ; à t = π/ω l'image est parfaitement inversée ; phase de Maslov | `trotter_K`, `mehler_K` (déjà validés, voir ROADMAP) |
| s07 | Bilan : systèmes quadratiques → K = déterminant × e^{iS_cl/ħ} exactement ; au-delà : semi-classique (ouverture) | — |

## Réutilisable (branche claude/path-integrals)
`pc.py`, `render.py`, `pisim.py` (tube, Mehler, Trotter exact, VVG, instantons, thimbles), scènes s02/s03/s07
de la v1 (tube, plusieurs chemins classiques, instantons) : à recycler en partie (tube → s05/s06).

## Étape 1 — simulations validées (`prototypes/p_v2_validate.py`, figure `p_v2_figures.py` → `fig/p_v2.png`)
Code : `pisim.py`, section « v2 — murs percés » (`walls_amplitude`, `one_wall_exact`, `slits`, `free_gauss`) et
systèmes quadratiques (`quad_K_N`, `gravity_K`, `parabola`). ħ = 0.1, source gaussienne s0 = 0.1 (∫ = 1).
(A) somme sur les trous : 1 mur (2, 3, 4, 10 fentes) vs forme close (Faddeeva) : 1e−14 ; 2 et 3 murs : convergence
    de la quadrature 6e−15 ; Σ des 60 contributions par séquence = total (0.0).
    NB : la propagation FFT à travers des masques n'est PAS une bonne référence (bords nets → repliement, ~2–4 %).
(B) 3 murs, trous de pas 0.25 sur [−12, 12], fraction ouverte f → particule libre exacte :
    f = 0.5 : 0.89 ; 0.9 : 0.29 ; 0.99 : 0.035 ; 1.0 : 0.013 (troncature des murs à ±12) ; suit 1 − f³.
(C) somme exacte à N tranches vs exact (t = 2, ħ = 0.1) : libre 1e−15 (exacte pour tout N) ; pesanteur g = 9.8 :
    1.1, 1.2, 7.8e−2, 4.9e−3 pour N = 4, 16, 64, 256 (O(1/N²), erreur = phase globale constante g²tε²/24ħ) ;
    oscillateur ω = 1 : 5.5e−2, 3.5e−3, 2.2e−4, 1.4e−5.
Prochaine étape : storyboard v2 détaillé (fable, texte anglais), puis scènes s01–s03 (fentes, murs, plus de murs).

## Étape 2 — storyboard et scènes s00–s03 rendus (480p, QC_CHECK propre)
`video/storyboard_v2.md`, `video/scenes/boards.py` (tableau, plaques, trajets, flèches), `render.py` = séquence v2.
Voix : narratrice af_heart, professeur bm_george, Feynman am_michael (`Narrated.say_as`).
s00 fable 1:27 · s01 fentes 2:0x · s02 plaques · s03 plus de plaque (→ S/ħ, règle de Feynman).
Prochaine étape : s04 tir parabolique (tube recyclé, `gravity_K`, `quad_K_N`), s05 oscillateur (Mehler, image inversée
à t = π/ω, Maslov), s06 bilan.

## Étape 3 — s04 balle (1:55), s05 ressort (1:21), s06 bilan (0:50) rendus (480p, QC_CHECK propre)
Vérifications (pidata.packet_map, split-step exact) : balle ħ = 0.3, ⟨x⟩(t) = parabole à 1e−13 ;
ressort ħ = 0.2, à ωt = π : ψ = e^{iφ} ψ0(−x), fidélité 1.000000, φ = −90.0° (quart de tour de Maslov).
Montage complet s00–s06 : media/pi_video/path_integrals_480p15.mp4. Reste : relecture, rendu final `render.py -q f`.

## Étape 4 — balle et ressort retirés ; les espions (s04 2:04, s05 1:36, s06 bilan 0:42), montage 11:13
Validation (`prototypes/p_spies_validate.py`) : espion à une fente = |A1|²+|A2|²+2γRe(A1A2*) à 1e−15 ; matrice
densité sans espion vs analytique 5e−5 ; moyenne de K expériences uniques → matrice densité (0.26, 0.18, 0.10 pour
K = 50, 200, 800) ; visibilité des franges : 0.99 (aucun espion) → 0.57 (3 rangées, δ = 1) → 0.06 (48 rangées,
δ = 0.5) ; largeur finale 3.60 → 5.98 (CORRIGÉ : l'ancien 3.2 → 3.7 était mesuré sur la carte coupée à |x| ≤ 7 ; la grille ±16 repliait aussi ~2.5 % de ⟨x²⟩). Vérifié exactement (`prototypes/p_kick_validate.py`, grille ±40) par ⟨x²⟩(T) = ⟨x²⟩_libre + Σ_j ħ²(T − z_j)²/(4δ²) : chaque mesure gaussienne ajoute ħ²/(4δ²) à ⟨p²⟩. Données de scène recalculées sur ±40, nombres affichés lus dans les données. Pas d'effet Zénon pour une particule libre surveillée
en position (volontairement non mentionné).

## Vidéo finale
**[`video/no_plate_1080p30.mp4`](video/no_plate_1080p30.mp4)** — 11 min 22, 1080p30, voix anglaise (narratrice af_heart,
professeur bm_george, Feynman am_michael). Séquence : s00 fable, s01 fentes, s02 plaques, s03 plus de plaque,
s04 espions, s05 espions partout, s06 bilan. Rendu : `cd path_integrals/video && python3 render.py -q f`.
