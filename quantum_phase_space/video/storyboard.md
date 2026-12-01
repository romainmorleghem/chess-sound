# Quantum Mechanics in Phase Space — storyboard (English, Kokoro af_heart, standalone video building on Parts 1–2)
Simulations in `scenes/qsim.py` (Wigner by FFT, split-step Schrödinger, leapfrog classical clouds, Fock/cat/Kerr) and
`scenes/qdata.py` (cached in media/qps_cache). Colour code: gold W > 0, blue W < 0.

| Seq | Content | Visual / numerical demo |
|-----|---------|-------------------------|
| s00 | Classical vs quantum pendulum blob; stripes and negative values appear; title | two synchronised panels (ħ = 0.15) |
| s01 | Classical state = point; ψ, |ψ|², momentum distribution; Δx Δp ≥ ħ/2; ħ is an area | squeezable Gaussian with both marginals and Δx×Δp box |
| s02 | The wish (shadows); Wigner's recipe read slowly; shadows checked; quasi-probability; Gaussian W | x ± y correlation on a wave; numerical W and its marginals |
| s03 | Free particle: spreading = shear; ∂W/∂t = −(p/m)∂W/∂x exactly | sheared spot + widening |ψ|² |
| s04 | Spring: coherent state rotates rigidly; Fock rings; W_n(0,0) = (−1)^n/πħ (parity proof); outer ring on orbit, ∮p dq = (n+½)h | rotating spot, grid n = 0…5, ring + classical orbit |
| s05 | Cat: two spots + fringes; x-shadow two bumps, p-shadow fringes (double slit); spacing h/separation; decoherence | separation and coherence trackers |
| s06 | Pendulum: twins, then fringes in the folds; negativity grows; shadows stay positive | 3·10⁵ classical points vs split-step Wigner; negativity curve |
| s07 | Kerr oscillator: ring, then 4, 3, 2 copies, one; why (phases e^{−iχn²t}) | revival timeline |
| s08 | Double well: W crosses the figure-eight; P_right quantum ≈ 0.9 vs classical tail | potential, contours, P_right(t) |
| s09 | Derivation of the W equation; Liouville + ħ²V'''∂p³ + …; consequences for each example | equation with braces |
| s10 | Moyal bracket; ħ → 0 on the pendulum (0.3, 0.15, 0.06); blur by one pixel → classical filament | 2×3 panels |
| s11 | Star product; x⋆p − p⋆x = iħ; averages; H⋆W = EW; classical/quantum table | table revealed row by row |
| s12 | Recap; Haroche 2008; closing line | |
