# Path integrals — storyboard (English, Kokoro af_heart)
Simulations in `scenes/pisim.py`, scene data in `scenes/pidata.py` (cached in media/pi_cache).
Units m = ħ = ω = 1. Colour code for exchange cycles (s08 and cold open): grey = alone, blue 2, teal 3, green 4–5, gold 6–9, red ≥ 10.

| Seq | Content | Visual / numerical demo | Status |
|-----|---------|-------------------------|--------|
| s00 | Cold open: to be redesigned (bosons dropped) | | — |
| s01 | Sum over histories: double slit → many slits → all paths; amplitude Σ e^{iS/ħ} | slits multiply, phasors add | — |
| s02 | **(1) The tube**: exact Trotter sum; ħ slider; only paths within ~√(ħt) of the classical one survive (stationary phase) | phasor sum vs ħ, tube width | draft rendered (3:05) |
| s03 | **(2) Van Vleck–Gutzwiller**: shooting for classical paths, Morse index (phase −iπ/2 per focal point), sum vs split-step | several classical paths, caustics, K(x,t) semiclassical vs exact | draft rendered (2:43) |
| s04 | (3, optional) Aharonov–Bohm: paths sorted by winding number, phase e^{inΦ} | ring, winding sectors | — |
| s05 | (6, optional) Feynman checkerboard → Dirac | zigzag paths, corner counting | — |
| s06 | Imaginary time: t → −iτ, phases become weights, paths become random walks; e^{−βH}; loops of duration ħβ | Brownian loops, thermal wavelength | — |
| s07 | **(4a) Instantons**: PIMC in a double well, paths that jump; ΔE from ⟨x(0)x(τ)⟩ vs exact splitting | PIMC paths, correlator fit | draft rendered (3:00) |
| s08 | **(4b) Bosons (centrepiece)**: permutations, loops that join; cooling 2Tc → 0.25Tc; flat cycle-length law below Tc; Z_N recursion check | sliced PIMC film (N = 16, 2D, M = 32) + braid strip; Krauth histograms vs exact | **abandoned** (code kept in s08_bosons.py, out of render) |
| s09 | **(5) Lefschetz thimbles (finale)**: Airy toy (Stokes), then anharmonic propagator: oscillating carpet → single bump, sign problem tamed | thimbles in ℂ, flowed integrand, average phase vs flow time | prototype |
| s10 | Recap and closing line | | — |
