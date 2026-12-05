# QFT pour l'amateur éclairé — feuille de route

Série de vidéos pédagogiques, une par chapitre de *Quantum Field Theory for the Gifted Amateur* (Lancaster & Blundell,
OUP 2014), chapitres 0 à 50. Narration anglaise (Kokoro `af_heart`), style sombre commun au repo (`video/common`).
**On avance un épisode à la fois : l'épisode suivant ne démarre qu'après validation du précédent.**

## Règles (retours de l'auteur, à respecter dans chaque épisode)
- **Aucune référence au livre** dans la vidéo (ni titre, ni auteurs, ni « chapitre N », ni même le mot « book », y compris dans « bookkeeping »).
- **Pas de plan de la série ni d'annonce de l'épisode suivant** ; la fin d'un épisode = bilan de l'épisode seulement.
- **À l'oral, jamais « super » ni « sub »** : dire « x mu », « g mu nu », « d mu » ; on peut aussi dire « indice en bas »,
  « sous forme compacte », etc.
- **Prononciation vérifiée pour chaque terme technique** : `python3 qft/prototypes/pronounce_check.py NN` affiche l'IPA
  envoyée à Kokoro ; corriger dans `qc.IPA` (ex. Lagrangian = ləɡɹˈɑːndʒiən, g doux ; femtometre, Minkowski, Feynman,
  Dirac, d'Alembertian, eta, Fermat (fɛɹmˈɑː), Lagrange, Euler-Lagrange, Klein-Gordon, Pierre, phonon(s),
  Hermite (ɛɹmˈiːt), eigenstate(s), eigenvalue(s), adjoint, boson(s), fermion(s), Pauli, Kronecker, Poisson, Ampere, Stueckelberg, Ernst, Poincaré, Wigner déjà corrigés ; « Lie » à dire « Lee » via speech=).
  Lettres seules (A, B, C) : passer `speech=` avec « eh, bee, see ». Opérateur « a » : dire « eh », « eh dagger ». La lettre « a » seule se lit comme un article : écrire « eh » (« eh mu »).
- Indices à l'oral : « x mu », « g mu nu », « x bar mu » sont corrects ; jamais « super » / « sub ».

## Structure
- `video/common/qc.py` : socle (préambule LaTeX `amsmath,bm,mathtools` + `\vb \dd \ee \ii`, palette à sens fixe,
  `eq()` équation centrée, `aligned()` lignes alignées sur « = » et bloc centré, `keybox()`, `swap()`,
  `Narrated.during()` ; `QC_CHECK=1` → `/tmp/claude-0/qft_qc.log` : textes hors cadre **et chevauchements**, y compris à l'intérieur d'un même groupe).
- Palette : φ/résultats à retenir = or, temps/énergie = rouge, espace/impulsion = bleu, invariants = vert,
  phase/complexe = violet, 2e champ/observateur = sarcelle.
- `video/epNN/episode.py` (TITLE, SEQUENCE), `video/epNN/scenes/` ; `prototypes/epNN_validate.py` (tout chiffre affiché).
- Rendu : `cd qft/video && python3 render.py 00` (480p) · `-q f` (1080p30) · `--only s03` · `--frames s03`.

## Épisode 00 — « Overture » — VALIDÉ (1080p30, 12 min 12 : `qft/video/ep00/qft_ep00_1080p30.mp4`)
v3 : plus de « bookkeeping », indices lus « x mu » (sans super/sub), « eh mu ». v2 : retrait des références au livre et de la carte de la série (s00, s06), narration sans « super/sub », IPA.
| Séq | Contenu | Démo exacte |
|---|---|---|
| s00 | champ 1D, ride qui voyage, deux rides identiques, quanta E = nħω, énoncé central, un champ par particule, programme de l'épisode | paquets de Klein–Gordon (somme de modes, v = ⟨k/ω⟩ = 0.96) |
| s01 | champ = règle événement → valeur ; sonde sur carte de couleur ; scalaire / vecteur / complexe ; Faraday, Maxwell | onde libre sans masse ; lignes du dipôle intégrées (RK2) |
| s02 | Minkowski, c = 1, Lorentz, événements sur leurs hyperboles (lecture t̄, x̄, t̄²−x̄² en direct), Λ, rapidité, 0.6 ⊕ 0.7 = 0.9155 | boosts exacts |
| s03 | x^μ, a·b, métrique, convention d'Einstein, abaisser un indice, couche de masse (boost le long de l'hyperbole), ∂_μ, ∂² | |
| s04 | onde plane (phaseurs), k^μ = p^μ, bosse construite onde par onde, Δx·Δk = 1/2 en direct, conventions 2π, delta | sommes partielles, largeurs calculées |
| s05 | Maxwell SI → HL → c = 1, Coulomb, α = 1/137.036 (CODATA), ħc = 197.3 MeV·fm, λ_C(e) = 386 fm | scipy.constants |
| s06 | bilan de l'épisode | |
Validation : `python3 qft/prototypes/ep00_validate.py` → TOUT OK (Λᵀ g Λ = g, invariance, rapidités, couche de masse,
Fourier aller-retour et Δx·Δk, vitesse du paquet, α, ħc).

## Épisode 01 — « Lagrangians » — VALIDÉ (1080p30, 13 min 06 : `qft/video/ep01/qft_ep01_1080p30.mp4`)
v2 : la partie ressort devient s03b (oscillation masse + x(t) reliés, pourquoi x = 0 est le seul vrai trajet, S(ε) construit point par point avec barres K, P, S).
| Séq | Contenu | Démo exacte |
|---|---|---|
| s00 | Fermat : air → verre (n = 1.5), curseur sur le point de passage, T(x) tracé, minimum → n1 sin θ1 = n2 sin θ2 = 0.806 ; « pourquoi la lumière serait-elle pressée ? » | T(x) analytique, zéro de T'(x) |
| s01 | Newton pas à pas vs trajet entier ; T̄, V̄ ; déformation x_vrai + εη (chute libre m = 1, g = 2, τ = 2) : même pente 2g/π = 1.273 | moyennes intégrées |
| s02 | fonction / fonctionnelle (F[x²] = 1/3) ; dérivée fonctionnelle *mesurée* (bosse d'aire 1, largeur 0.004) → 2f(x) | 31 mesures numériques |
| s03 | δT̄/δx, δV̄/δx, Newton ⇒ δ(T̄ − V̄) = 0 ; L = T − V, S = ∫L dt, δS = 0 ; 8 trajets aléatoires : S > S_vrai | actions intégrées |
| s03b | masse au bout d'un ressort (V = ½x²) : oscillation et x(t) reliés ; du centre au centre en τ = 4 → x = 0 ; trajets d'essai ε sin(πt/τ) et ε sin(2πt/τ), barres K = ∫½ẋ², P = ∫½x², S = K − P, courbe S(ε) tracée point par point (−0.383 ε², +1.467 ε²) : un col | K, P exacts (π²/16, π²/4, 1) |
| s04 | chapelet de 14 perles qui descend l'action (flot de gradient exact) → parabole ; dérivation d'Euler–Lagrange ; retour de Newton | |
| s05 | perles → corde, ℒ = ρ/2 ψ̇² − 𝒯/2 ψ'², équation d'onde, 𝒯 et 4𝒯 (vitesse ×2) ; S = ∫d⁴x ℒ, E–L covariant, ℒ = ½(∂φ)² − ½m²φ² → (∂² + m²)φ = 0 | paquet exact |
| s06 | e^{iS/ħ} : flèches bout à bout (spirale de Cornu, S(ε) = S0 + π²ε²/4τ), ħ 0.15 → 0.02 ; lumière : phase stationnaire = Fermat ; bilan | |
Validation : `python3 qft/prototypes/ep01_validate.py` → TOUT OK.

## Épisode 02 — « The harmonic oscillator » — VALIDÉ (1080p30, 7 min 42 : `qft/video/ep02/qft_ep02_1080p30.mp4`)
v2 : séquence phonons (s05) retirée à la demande (code conservé hors SEQUENCE) ; plus aucune mention des phonons.
| Séq | Contenu | Démo exacte |
|---|---|---|
| s00 | première quantification (particules → ondes), deuxième (ondes → particules : photons) ; la masse au bout d'un ressort | |
| s01 | Schrödinger, puits parabolique, niveaux (n + ½)ħω avec ψ_n exactes, espacement ħω, énergie de point zéro ; (ψ0 + ψ1)/√2 ballotte, <x> = cos ωt/√2 | ψ_n (récurrence de Hermite), H en différences finies |
| s02 | factoriser H, [x, p] = iħ, a et a†, [a, a†] = 1, H = ħω(a†a + ½) ; a† appliqué pour de vrai : a†ψ0 = ψ1, a†ψ1 = √2ψ2 ; aψ0 = 0 (les deux morceaux s'annulent) | opérateurs numériques |
| s03 | n̂ = a†a, n ≥ 0, montée √(n+1), descente √n, bille sur l'échelle, a|0⟩ = 0, |n⟩ = (a†)ⁿ/√n! |0⟩ ; création / annihilation | |
| s04 | 4 oscillateurs indépendants (ω différents, amplitude ∝ √(n + ½)), [a_k, a_q†] = δ_kq, H = Σ ħω_k(…), ket |1,1,3,2⟩, nombres d'occupation | |
| ~~s05~~ (retirée) | chaîne de 12 atomes (anneau) : mouvement désordonné, modes propres, dispersion ω_k = 2√(K/m)|sin(ka/2)|, amplitudes de modes indépendantes, H = Σ ħω_k(a_k†a_k + ½), phonons | modes = intégration directe (4.5e-7) |
| s06 | image oscillateur ⇔ image particules ; bilan | |
Validation : `python3 qft/prototypes/ep02_validate.py` → TOUT OK.

## Épisode 03 — « Occupation numbers » — VALIDÉ (1080p30, 7 min 36 : `qft/video/ep03/qft_ep03_1080p30.mp4`)
| Séq | Contenu | Démo exacte |
|---|---|---|
| s00 | trois électrons A, B, C échangés : rien ne change ; deux règles : bosons (+), fermions (−) | |
| s01 | boîte périodique (anneau) : aiguilles de phase e^{ipx}, raccord au joint seulement si pL = 2πm (curseur, joint vert/rouge) ; peigne des impulsions ; énergies qui s'additionnent | |
| s02 | |p1 p2 p1⟩ (A, B, C) → |21000⟩ ; H = Σ n_m E_m ; chaque colonne devient une échelle d'oscillateur (analogie quanta ↔ particules) | |
| s03 | seul le vide |0⟩ ; a†_{p_m} crée ; |21000⟩ = (a1†)²/√2! · a2†|0⟩ ; formule générale | Fock exact |
| s04 | λ = ±1 ; commutateurs (bosons) / anticommutateurs (fermions) ; (c†)² = 0 : Pauli (3 bosons empilés, le 2e fermion → 0) ; échange |110⟩ → |101⟩ → |011⟩ → |110⟩ en 6 opérateurs, signe suivi pas à pas : bosons +1, fermions −1 | Fock (Jordan–Wigner) |
| s05 | L → ∞ : peigne → continu ; δ_ij → δ³, Σ → ∫ ; [a_p, a_q†] = δ³(p−q), H = ∫d³p E_p a_p†a_p ; |Ψ(x,y)|² bosons / fermions (nul sur x = y, doublé) | 1 ± cos((p−q)(x−y)) |
| s06 | bilan | |
Validation : `python3 qft/prototypes/ep03_validate.py` → TOUT OK.

## Épisode 04 — « Field operators » — VALIDÉ (1080p30, 8 min 12 : `qft/video/ep04/qft_ep04_1080p30.mp4`)
| Séq | Contenu | Démo exacte |
|---|---|---|
| s00 | a†_p : particule étalée ; Σ e^{−ipx} a†_p : la somme se resserre en un pic en x | noyau de Dirichlet |
| s01 | ψ†(x), ψ(x) ; ⟨y|ψ†(x)|0⟩ → δ³(x−y) (hauteur 2M+1, aire 1) ; commutateurs ; ρ̂ = ψ†ψ | |
| s02 | Â = Σ A_αβ a_α†a_β (détruire, pondérer, recréer ; diagramme animé) ; n̂, P̂, H_cin ; V̂ = Σ Ṽ_{p1−p2} a†_{p1}a_{p2} (diffusion p4 → p2) ; 3 niveaux : E0 − 3V/2, fondamental 1:1:1 | diagonalisation |
| s03 | liaisons fortes sur un anneau de 16 sites, électron parti d'un site (évolution exacte) ; E_k = −2t cos ka (16 points) ; 2D : carte E_k, ligne E = 0 (losange) | |
| s04 | V̂ = ½∫∫ψ†ψ†Vψψ (x, y, y, x) ; ordre normal, ⟨0|V|0⟩ = 0 ; ρρ = :ρρ: + auto-énergie (validé sur réseau) ; premier diagramme de Feynman animé, impulsion conservée | Fock fermions |
| s05 | Hubbard : 2 sites, ↑ + ↓, 4 configurations, poids du fondamental en direct quand U/t va de 0 à 20 ; E0 = U/2 − ½√(U²+16t²) → −4t²/U | Fock (Jordan–Wigner) |
| s06 | bilan | |
Validation : `python3 qft/prototypes/ep04_validate.py` → TOUT OK.

## Épisode 05 — « Hamiltonians and fields » — VALIDÉ (1080p30, 8 min 06 : `qft/video/ep05/qft_ep05_1080p30.mp4`)
(La densité lagrangienne de la corde est déjà dans l'épisode 01 : ici, l'accent est mis sur ce qui est nouveau.)
| Séq | Contenu | Démo exacte |
|---|---|---|
| s00 | masse au bout d'un ressort ↔ point dans l'espace des phases (ellipse tracée) | |
| s01 | dérivation : p = ∂L/∂q̇, H = pq̇ − L conservé, H = énergie ; équations de Hamilton ; portrait de phase du pendule (lignes de niveau exactes, flot, 3 mouvements RK4) | H conservé à 1e−11 |
| s02 | crochet de Poisson, dF/dt = {F, H} (F = H tangent au flot, F = q non) ; {q, p} = 1 → [q̂, p̂] = iħ | |
| s03 | L = −mc²/γ, S = −mc²∫dτ ; A → B : ligne droite τ = 10, trajets tordus τ = 9.84, 9.42, 9.14, 7.09 ; p = γmv, E = γmc², limite ½mv² | temps propres intégrés |
| s04 | L = −mc²/γ + qA·v − qV ; B = ∇×A, E = −∂ₜA − ∇V ; orbite cyclotron relativiste (v = 0.6, R = 0.75) ; γmv (or) vs p = γmv + qA (violet, ½γmv avec A = ½B×r) | RK4, rayon à 1e−11 |
| s05 | F_μν (matrice E/B), ℒ = −¼FF = ½(E² − B²) ; boost : 6 composantes qui changent, B² − E² = 0.3000 et E·B = −0.1100 fixes ; ∂_λF^{λμ} = J^μ, Gauss, Ampère–Maxwell, continuité | invariants à 1e−15 |
| s06 | π = ∂ℒ/∂φ̇, ℋ = πφ̇ − ℒ ; corde : impulsion et sa densité d'énergie (cinétique = potentielle), total constant ; ℋ_EM = ½(E² + B²) ; modes → oscillateurs → quanta ; bilan | |
Validation : `python3 qft/prototypes/ep05_validate.py` → TOUT OK.

## Épisode 06 — « Klein–Gordon » — VALIDÉ (1080p30, 5 min 30 : `qft/video/ep06/qft_ep06_1080p30.mp4`)
(Chapitre court : 5 pages.)
| Séq | Contenu | Démo exacte |
|---|---|---|
| s00 | recette de Schrödinger (E → iħ∂ₜ, p → −iħ∇) ; onde plane entrante, phaseurs | |
| s01 | √ d'un opérateur → on élève au carré : (∂² + m²)φ = 0 ; E = ±√(p² + m²), écart 2m, parabole de Schrödinger tangente ; branche négative sans fond ; phaseurs E > 0 / E < 0 | |
| s02 | ∂_μj^μ = 0, ρ = i(φ*∂ₜφ − φ∂ₜφ*), onde plane ρ = 2|N|²E ; paquet fréquences + (x = −9) et − (x = −1) : lobe positif et lobe négatif, ∫ρ = 0.4004 constant | somme sur 961 impulsions (période en x ≈ 400) |
| s03 | m d²x/dτ² = qF dx/dτ : τ → −τ ≡ q → −q ; mouvement hyperbolique exact, même ligne d'univers lue « +q vers le futur » / « −q vers le passé » ; J_em ; absorber (−E, +e, p) = émettre (E, −e, −p) : même état final | |
| s04 | solution générale = particule entrante + antiparticule sortante ; bilan | |
Validation : `python3 qft/prototypes/ep06_validate.py` → TOUT OK.
Piège noté : un paquet en somme discrète sur p est périodique en x (période 2π/Δp) ; toujours intégrer sur moins d'une période.

## Épisode 07 — « How to write down a theory » — VALIDÉ (1080p30, 6 min 12 : `qft/video/ep07/qft_ep07_1080p30.mp4`)
Toutes les animations de champ sont des simulations sur réseau 1D (saute-mouton, `e07.py`, L = 40, N = 800).
| Séq | Contenu | Démo exacte |
|---|---|---|
| s00 | la chaîne ℒ → Euler–Lagrange → équation → ondes → particules | |
| s01 | ℒ = ½(∂φ)², ∂²φ = 0 ; deux impulsions se croisent, φ = φ_a + φ_b (1e−14) ; E = |p| sans gap | réseau |
| s02 | + ½m²φ² (potentiel parabolique) ; Klein–Gordon, gap m ; bosse lâchée : m = 0 se scinde proprement, m = 1 laisse un sillage | dispersion du réseau |
| s03 | + Jφ ; source statique e^{−m|x|}/2m (curseur m, portée 1/m) ; source oscillante Ω = 1 : m = 0.6 rayonne, m = 1.6 reste local (< 1 %) | réseau |
| s04 | φ⁴ : potentiel non parabolique ; collision λ = 0 / λ = 6, superposition violée (écart 1.26), pointillés = pulses isolés | énergie conservée 1e−4 |
| s05 | deux champs, U = g(φ1²+φ2²)² ; flèches (φ1, φ2) ; rotation θ : E = 4.774305 fixe ; tourner puis évoluer = évoluer puis tourner (fantômes) ; SO(2) | 5e−15 |
| s06 | ψ = (φ1 + iφ2)/√2, Argand ; ℒ complexe ; U(1) e^{iα} ; bilan | |
Validation : `python3 qft/prototypes/ep07_validate.py` → TOUT OK.

## Épisode 08 — « The passage of time » — VALIDÉ (1080p30, 5 min 30 : `qft/video/ep08/qft_ep08_1080p30.mp4`)
| Séq | Contenu | Démo exacte |
|---|---|---|
| s00 | pas d'opérateur temps ; images de Schrödinger / Heisenberg | |
| s01 | U(t2,t1) : axe du temps, composition, inverse, U(t,t) = 1 ; U = e^{−iH(t2−t1)} ; unitarité : phaseurs d'énergie à longueur fixe | matrices (oscillateur tronqué) |
| s02 | ⟨O⟩ = ⟨ψ(0)|U†OU|ψ(0)⟩ ; état cohérent : la tache tourne (S) / l'axe x_H(t) tourne (H), même ⟨x⟩ en direct ; dO_H/dt = i[H, O_H] ; x_H, a†(t) = a†e^{iEt} | 1e−13 |
| s03 | A(x,t) = ⟨x|e^{−iHt}|0⟩ (1D, m = 1, ε = 0.2) = i m τ K1(ms)/(πs), échelle log : queue hors du cône ∝ e^{−ms} ; boîte : E − m ≥ 2m pour L ≤ π/√8 ≈ 1.11/m | formule fermée vs intégrale 1e−12 |
| s04 | mesures locales, Terre/Andromède (genre espace), [O(x), O(y)] = 0, champs φ̂(x) ; bilan | |
Validation : `python3 qft/prototypes/ep08_validate.py` → TOUT OK.

## Épisode 09 — « Transformations » — VALIDÉ (1080p30, 6 min 12 : `qft/video/ep09/qft_ep09_1080p30.mp4`)
| Séq | Contenu | Démo exacte |
|---|---|---|
| s00 | actif / passif ; Û unitaire, U(0) = 1, composition : groupe de Lie | |
| s01 | p̂ engendre les translations ; paquet déplacé pas à pas, U(a) = e^{−ip̂a} ; état |q⟩ : phase e^{−iqa} ; e^{iĤt}, e^{ip̂·a} | FFT exacte |
| s02 | U(θ) = e^{−iJ·θ} ; champ de vecteurs : positions seules (faux) vs positions + flèches (juste) ; U†VU = R V(R⁻¹x) | |
| s03 | représentations : scalaire, vecteur, spin ½ tournés de 0 à 4π (spin ½ : −1 à 2π) ; [J^i, J^j] = iε J^k | |
| s04 | U|x⟩ = |x+a⟩ vs U†φ(x)U = φ(x−a) (viseur et cible) ; a†_m → e^{im·a}a†_m ; U†ΦU = DΦ(R⁻¹x) | |
| s05 | boosts e^{iKφ} ; [K¹, K²] = −iJ³ ; boucle x, y, −x, −y : rotation de Thomas–Wigner lue en direct (≈ φ², 78° à φ = 1) ; groupes de Lorentz et de Poincaré ; bilan | polaire exacte |
Validation : `python3 qft/prototypes/ep09_validate.py` → TOUT OK.

## Épisode 10 — « Symmetry » (brouillon 480p, 5 min 00, QC propre) — EN ATTENTE DE RETOURS
Simulations sur réseau 1D (`e10.py`, L = 120, N = 2400, masse m²(x, t) possible).
| Séq | Contenu | Démo exacte |
|---|---|---|
| s00 | invariant ≠ conservé ; translation ↔ impulsion, rotation ↔ moment cinétique, temps ↔ énergie | |
| s01 | ∂L/∂x = ṗ ; bol rond (L = 1.080 fixe) vs bol écrasé (L oscille, change de signe), E conservée | RK4, 1e−13 |
| s02 | dérivation de Noether : Dφ, Π^μ, W^μ, J^μ_N = Π^μDφ − W^μ, Q = ∫J⁰ ; recette en 5 étapes | |
| s03 | T^{μν}, P⁰ = ∫ℋ, P^k ; collision φ⁴ (λ = 3) : E = 4.240, P = 0.195 constants ; fenêtre : continuité locale | 2e−4, flux 8e−3 |
| s04 | colline de masse m²(x) : E constante, P s'inverse ; masse pulsée m²(t) : P fixe, E grandit (1.6 → 6.1) | |
| s05 | charges de Lorentz Q^{ij}, Q^{0i} ; centre d'énergie = x0 + (P/E) t à travers la collision ; bilan | 4e−4 |
Validation : `python3 qft/prototypes/ep10_validate.py` → TOUT OK.

## Environnement (session neuve)
```bash
apt-get update && apt-get install -y libcairo2-dev libpango1.0-dev pkg-config texlive-latex-base texlive-latex-extra texlive-fonts-recommended texlive-science dvisvgm cm-super ffmpeg
pip install numpy scipy matplotlib numba soundfile
SP=$(python3 -c 'import site;print(site.getsitepackages()[0])')
pip download --no-deps --no-binary :all: srt -d /tmp/srt && tar xzf /tmp/srt/srt-*.tar.gz -C /tmp/srt && cp /tmp/srt/srt-*/srt.py $SP/
mkdir -p $SP/srt-3.5.3.dist-info && printf 'Metadata-Version: 2.1\nName: srt\nVersion: 3.5.3\n' > $SP/srt-3.5.3.dist-info/METADATA
pip install manim kokoro-onnx
mkdir -p ~/.cache/kokoro && cd ~/.cache/kokoro && for f in kokoro-v1.0.onnx voices-v1.0.bin; do curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
```
(le `apt-get update` est indispensable : sans lui pango/texlive ne s'installent pas et manim échoue.)
