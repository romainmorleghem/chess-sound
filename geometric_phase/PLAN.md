# Phases géométriques — série de vidéos

Série pédagogique (anglais, voix Kokoro `af_heart`, même outillage que `spinors/` : manim 0.22 + `render.py`,
`QC_CHECK=1`, `prototypes/validate.py` qui vérifie chaque nombre affiché). Exigences : beau, original, scientifiquement
exact, peu de voix quand une image suffit.

## Vision de la série (dans l'ordre)
1. **Ép. 1 — Le pendule de Foucault, par la géométrie** : transport parallèle sur la sphère, holonomie = aire, ruban
   sur l'équateur / sur un parallèle, cône tangent qu'on déroule, pôles, Gauss–Bonnet.
2. Courbure et holonomie en général : courbure = rotation par unité d'aire (petites boucles), le chat qui tombe,
   se garer en créneau, nager à bas Reynolds (phases géométriques « mécaniques »).
3. Lumière : fibre optique enroulée en hélice (polarisation qui tourne = angle solide), phase de Pancharatnam.
4. Quantique : phase de Berry (spin dans un champ qui tourne → angle solide / 2), monopôle de Dirac, effet
   Aharonov–Bohm (le potentiel vecteur comme connexion).
5. Topologie : nombre de Chern, effet Hall quantique (TKNN), puis nœuds, Chern–Simons et le polynôme de Jones (Witten 1989).

## Épisode 1 — science (à vérifier numériquement dans validate.py avant toute animation)
Notations : sphère de rayon R (Terre), latitude λ, Ω = 2π / jour sidéral (23 h 56 min 4 s).
- **Pendule** : à l'approximation où la période du pendule ≪ 1 jour (adiabatique), le plan d'oscillation est
  **transporté parallèlement** le long du parallèle que décrit le point d'attache. Vitesse de rotation du plan par
  rapport au sol : Ω sin λ (horaire dans l'hémisphère nord). Paris (λ = 48,85°, sin λ = 0,753) : ≈ 11,3°/h, tour
  complet en ≈ 31,8 h ; Panthéon, 1851, fil de 67 m, boule de 28 kg.
- **Holonomie** : un vecteur tangent transporté parallèlement le long d'une boucle fermée revient tourné d'un angle
  égal à l'**intégrale de la courbure sur l'aire enclose** ; sur la sphère unité = l'angle solide.
  Calotte au-dessus du parallèle λ : aire = 2πR²(1 − sin λ) → holonomie α = 2π(1 − sin λ).
- **Ce qu'on voit depuis le sol** : le repère local (nord, est) fait lui-même un tour complet (2π) en un jour, donc le
  plan tourne par rapport au sol de 2π − α = **2π sin λ** par jour. Une seule formule pour tout :
  - **équateur** (λ = 0) : α = 2π ≡ 0, aucune rotation ; l'équateur est une **géodésique** (grand cercle).
  - **pôle** (λ = 90°) : α → 0, le vecteur ne tourne pas dans l'espace, c'est la Terre qui tourne dessous : 360°/jour.
  - entre les deux : effet partiel, sin λ.
- **Géodésique / ruban** : courbure géodésique du parallèle k_g = tan λ / R (nulle sur l'équateur).
  Un ruban droit (bande de papier) se colle à plat sur une géodésique ; sur un autre parallèle il fait des
  **plis / bourrelets** (le bord nord est plus court que le bord sud). Ce qu'il faut coller à plat, c'est une bande
  **courbe**, découpée dans un cône.
- **Cône tangent (construction de Foucault / Levi-Civita)** : le cône tangent à la sphère le long du parallèle λ a pour
  génératrice R cot λ ; déroulé à plat, c'est un secteur d'angle **2π sin λ** (déficit 2π(1 − sin λ) = α).
  Transport parallèle sur la sphère le long du parallèle = transport parallèle sur le cône = « garder le vecteur
  constant » dans le plan déroulé. On voit alors directement l'angle de retour. Équateur : cylindre (secteur → bande,
  déficit 2π ≡ 0). Pôle : cône aplati en disque.
- **Gauss–Bonnet (disque)** : ∮ k_g ds + ∬ K dA = 2π. Vérification sur la calotte : 2πR cos λ · tan λ / R = 2π sin λ,
  plus (1/R²) · 2πR²(1 − sin λ) = 2π(1 − sin λ) → somme 2π. Lecture visuelle : « ce que la courbe tourne + ce que la
  surface courbe = un tour ». Bonus : triangle géodésique à trois angles droits (octant) : somme des angles = π + aire
  (π/2 pour l'octant de la sphère unité) ; Gauss–Bonnet global : ∬ K dA = 2π χ (sphère : 4π).

## Épisode 1 — storyboard (premier jet)
| # | Contenu | Visuel |
|---|---|---|
| e00 | Accroche : un pendule qui ne fait qu'osciller, et pourtant son plan tourne ; à Paris un tour en ~32 h, au pôle en 1 jour, à l'équateur jamais. Pourquoi sin λ ? Réponse : la géométrie de la sphère | pendule 3D au Panthéon stylisé, trace au sol qui tourne |
| e01 | Transporter une flèche « sans la tourner » : plan (évident), puis sphère : triangle nord-pôle / équateur / équateur, la flèche revient tournée de 90° = aire / R² | sphère 3D, flèche tangente transportée, octant coloré |
| e02 | Le ruban : bande droite collée sur l'équateur → à plat ; sur un parallèle → plis. Pourquoi : longueurs des deux bords | animation 3D du ruban qui épouse l'équateur puis plisse sur un parallèle |
| e03 | Le cône tangent : on l'enroule sur le parallèle, on le déroule, la flèche « constante » sur le secteur, l'angle manquant apparaît | cône 3D tangent → déroulement animé → secteur plat |
| e04 | Le pendule = la flèche : vitesse 2π sin λ par jour ; balayage des latitudes ; équateur (géodésique, cylindre) et pôle (la Terre tourne dessous) | sphère + plusieurs parallèles, compteur d'angle, courbe sin λ |
| e05 | Gauss–Bonnet : virage de la courbe + courbure enclose = un tour ; vérif sur la calotte ; triangle sphérique ; ouverture : holonomie = trace de la courbure, et elle reviendra en quantique (Berry, Aharonov–Bohm) | barres « k_g » + « aire » qui s'additionnent à 2π |

## Synthèse : phénomènes classiques de phase géométrique (de mémoire, références à confirmer par recherche web)
- Pendule de Foucault (1851) — holonomie de la sphère.
- Transport parallèle / triangle sphérique — Gauss–Bonnet, défaut angulaire.
- Chat qui tombe : se retourner à moment cinétique nul (Kane & Scher 1969 ; Montgomery 1993, jauge).
- Nager à bas nombre de Reynolds : Shapere & Wilczek (1987/1989), « Geometric Phases in Physics » (1989, recueil de référence).
- Créneau en voiture / robotique non holonome : crochets de Lie, avancer de côté par des boucles.
- Lumière dans une fibre hélicoïdale : rotation de polarisation = angle solide (Rytov 1938, Vladimirskii 1941 ;
  Tomita & Chiao 1986).
- Phase de Pancharatnam (1956) : polarisation qui fait un tour sur la sphère de Poincaré → ½ angle solide.
- Angle de Hannay (1985) : équivalent classique de la phase de Berry (anneau en rotation lente).
- Précession de Thomas : holonomie des boosts de Lorentz.
- Phase de Berry (1984) : spin ½ dans un champ dont la direction fait une boucle → −½ angle solide (lien avec spinors !).
- Aharonov–Bohm (1959, confirmé par Tonomura 1986) : phase sans champ, holonomie du potentiel vecteur.
- Monopôle de Dirac (1931) : quantification de la charge = topologie (nombre de Chern).
- Intersections coniques en chimie (Jahn–Teller, Longuet-Higgins 1958) : signe de la fonction d'onde après une boucle.
- Effet Hall quantique (TKNN 1982) : conductance = nombre de Chern.
- Witten (1989) : théorie de Chern–Simons et polynôme de Jones des nœuds.

## État
Plan seulement (rien de codé). Prochaine étape : `geometric_phase/prototypes/validate.py` (formules ci-dessus,
y compris transport parallèle numérique le long d'un parallèle et déroulement du cône), puis prototypes 3D (ruban,
cône), puis scènes. Recherche web pour confirmer les références de la synthèse.
Environnement : comme `spinors/` (voir `path_integrals/ROADMAP.md`, branche path_integrals, section « Environnement »).
