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

## Épisode 1 — storyboard (brouillon 480p rendu)
| # | Contenu | Visuel | Durée |
|---|---|---|---|
| f00 | Panthéon 1851 (67 m, 28 kg) ; le plan tourne de 11,3°/h ; pôle 23 h 56, Paris 31,8 h, équateur jamais ; pourquoi sin λ ? → la géométrie ; titre | pendule 3D, éventail de traces au sol, accéléré | 0:55 |
| f01 | Table plate : la flèche revient identique. Globe : pôle → équateur → ¼ d'équateur → pôle, la flèche revient tournée de 90° = 270° − 180° = aire (π/2) ; règle : angle = aire / R² ; le long d'un grand cercle, angle constant avec la route | triangle 2D, globe 3D, encart vu du pôle | 1:40 |
| f02 | Ruban droit : à plat sur l'équateur (cylindre tangent) ; posé à plat à 50° N il suit un grand cercle (géodésique) ; forcé le long du parallèle : bourrelets (bord nord plus court) ; une bande à plat ici doit être courbe | globe 3D + ruban en facettes | 1:14 |
| f03 | Cône tangent au parallèle de Paris ; même plan tangent → même transport ; on le déroule : secteur 271° = 360° sin λ ; flèche constante, nord (vers la pointe) qui tourne : 271° par rapport au nord ; recollage : 89° par rapport au départ (coin manquant) | cône 3D déroulé (isométrie), schéma plat | 1:42 |
| f04 | Aucune force ne tord le plan → transport parallèle ; un tour de Terre vu du pôle : 271° ; remarque honnête (approximation, Coriolis donne pareil) ; toutes latitudes : courbe 360° sin λ, bande (équateur), secteur (Paris), disque (pôle) | globe vu d'en haut, station de Paris, schémas plats | 1:44 |
| f05 | Gauss–Bonnet : virage + courbure = 360° (Paris 271 + 89, triangle 270 + 90, table 360 + 0) ; formule ; holonomie = phase géométrique (fin) | barres, formule | 1:30 |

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
Épisode 1 rendu en 1080p30 (8 min 44, media/gp_video/foucault_1080p30.mp4, non versionné) ; f05 coupé : plus de surfaces fermées, fin sur « only on the shape of the loop » ; `prototypes/validate.py` : 61/61 ; QC_CHECK propre.
Fichiers : `video/scenes/sphgeo.py` (géométrie : transport, ruban, cône déroulé), `video/scenes/globe.py` (dessin du globe :
sphère d'abord, puis facettes plates au z_index plus grand, faces cachées omises), `video/scenes/sc.py` (socle ;
`self.live(fn)` pour un objet fixé à l'écran ET redessiné), `video/render.py` (`--only f03`, `--frames f03`, `-q f`).
Références confirmées par recherche web (Tomita–Chiao PRL 57, 937 (1986) ; Kane–Scher 1969 ; Montgomery 1993 ;
Hannay J. Phys. A 18, 221 (1985) ; Shapere–Wilczek J. Fluid Mech. 198, 557 (1989) ; Rytov 1938, Vladimirskii 1941 ;
pendule : 67 m, 28 kg). Point d'honnêteté : la géométrie ne « cause » pas la précession, elle coïncide avec le résultat
physique (Coriolis) dans l'approximation adiabatique — dit dans f04.
Environnement : comme `spinors/` (voir `path_integrals/ROADMAP.md`, branche path_integrals, section « Environnement »).
