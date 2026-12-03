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
  Dirac, d'Alembertian, eta déjà corrigés). La lettre « a » seule se lit comme un article : écrire « eh » (« eh mu »).
- Indices à l'oral : « x mu », « g mu nu », « x bar mu » sont corrects ; jamais « super » / « sub ».

## Structure
- `video/common/qc.py` : socle (préambule LaTeX `amsmath,bm,mathtools` + `\vb \dd \ee \ii`, palette à sens fixe,
  `eq()` équation centrée, `aligned()` lignes alignées sur « = » et bloc centré, `keybox()`, `swap()`,
  `Narrated.during()` ; `QC_CHECK=1` → `/tmp/claude-0/qft_qc.log` : textes hors cadre **et chevauchements**).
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
