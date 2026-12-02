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
