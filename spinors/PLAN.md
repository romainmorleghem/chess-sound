# Spineurs — « The Square Root of a Vector »

Vidéo pédagogique (anglais, voix Kokoro `af_heart`, même style que *No plate at all*), ≈ 15 min.
Fil conducteur original : **comment prendre la racine carrée d'un vecteur ?** Dans le plan, toutes les racines existent
(carrée, cubique, n-ième) ; en dimension ≥ 3 **seule la racine carrée survit** — et c'est ce qu'on appelle un spineur.
Aucune référence à des notes de cours dans la vidéo.

## Trois « racines carrées » qui se répondent
1. **Racine d'un vecteur** : ψ avec x_μ = ψ†γ_μψ, |x| = |ψ|² (n = 2, 3) ; un tour de x = un demi-tour de ψ.
2. **Racine de la longueur** : (x_μγ_μ)² = |x|² 𝟙 — c'est exactement la règle de Clifford {γ_μ, γ_ν} = 2δ_μν.
3. **Racine de la dimension** : Cl_n ≅ M_N, N² = 2ⁿ ; le spineur (colonne de N nombres) a N = √(dim Cl_n).
Ouverture : Dirac = racine de l'opérateur de Klein–Gordon, ce qui force les γ → l'électron est un spineur.

## Pourquoi seulement la racine carrée (argument topologique, montré visuellement)
Plan : les rotations forment un cercle, qu'on peut « enrouler » k fois → racines k-ièmes.
Espace : boule de rayon π (axe × angle), points opposés du bord identifiés. Un tour = un diamètre qui « saute » au bord :
impossible à rétracter (les deux points de saut restent opposés). Deux tours : on fait glisser une paire de sauts jusqu'à
l'autre, elles s'annulent, la boucle se rétracte. Donc une racine ne peut compter les tours que modulo 2 : ±ψ.
Vrai pour tout n ≥ 3 (π₁(SO(n)) = ℤ/2) — dit, pas démontré.

## Séquences
| # | Contenu | Validation |
|---|---|---|
| s00 | Citation d'Atiyah (« square root of geometry »), « les spineurs tournent deux fois moins vite », question, titre | — |
| s01 | Racine naïve composante par composante : contre-exemple chiffré ; ℝ² = ℂ, √z = √r e^{iθ/2} ; cadran : x fait 1 tour, ψ un demi ; ±ψ ; racine cubique (3 tours) | validate.py §s01 |
| s02 | x₁ = ψ₁² − ψ₂², x₂ = 2ψ₁ψ₂ ; |x| = |ψ|² ; x = ψᵀγψ, γ₁, γ₂ ; γ² = 1, anticommutent ⇔ (x₁γ₁+x₂γ₂)² = |x|² | §s02 |
| s03 | 3D : besoin de 3 matrices ; réel 2×2 impossible ((γ₁γ₂)² = −1) → Pauli, ψ ∈ ℂ² ; x = ψ†σψ sur la sphère ; deux cadrans ψ₁ (−θ/2), ψ₂ (+θ/2) ; 2π → −ψ, 4π → ψ | §s03 |
| s04 | Pourquoi pas de racine cubique : cercle des rotations (2D, compte des tours dans ℤ) | §s04 |
| s04b | En 3D : boule des rotations + cube témoin ; points opposés recollés ; boucle 1 tour coincée (la paire de sauts erre sur la sphère), boucle 2 tours qui se défait (paire verte glissée sur la paire dorée) | §s04 |
| s05 | Clifford : définition {e_μ, e_ν} = 2η_μν ; zoo ℂ, ℍ, M₂(ℝ), M₂(ℂ) ; dimension 2ⁿ | §s05 |
| s06 | Rotations : J^vec et J^spin = −¼[γ_μ, γ_ν], même relations ; exp, n = 3 : R^vec(2π) = 1, R^spin(2π) = −1 ; vrai pour n = 2..8 | §s05/s06 |
| s07 | Toutes dimensions, vite : table Clₙ,₀ / Cl₀,ₙ, périodicité 8 (Bott), N = 2^⌊n/2⌋ = √dim | §s07 |
| s08 | Dirac (racine de Klein–Gordon), neutrons tournés de 360° (1975), récapitulatif, carton final | §s08 |

## Fichiers
- `prototypes/validate.py` : 42 vérifications numériques (tout ce qui est affirmé à l'écran) — `python3 spinors/prototypes/validate.py`.
- `video/scenes/sc.py` : socle (voix, couleurs : vecteur = or, spineur = violet, QC_CHECK=1), `video/scenes/sNN_*.py`.
- `video/render.py` : `cd spinors/video && python3 render.py` (480p) ; `-q f` (1080p30) ; `--only s03` ; `--frames s03`.
- Environnement : voir `path_integrals/ROADMAP.md`, section « Environnement (session neuve) ».

## État : version finale 1080p30 rendue (18 min 37, media/sp_video/spinors_1080p30.mp4), QC_CHECK propre
Durées : s00 1:09 · s01 2:04 · s02 1:57 · s03 2:05 · s04 0:40 · s04b (3D) 3:16 · s05 1:45 · s06 2:01 · s07 1:23 · s08 2:17.
`cd spinors/video && python3 render.py` (480p, ≈ 15 min) ; final : `python3 render.py -q f`.
