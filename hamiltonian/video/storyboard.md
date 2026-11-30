# Hamiltonian Mechanics — storyboard (English, Kokoro af_heart; L = T − V; examples: pendulum, spring, free fall)
Follows the handwritten notes « Énergie et formalisme hamiltonien » (22/01/2022). Part 2 of the *Deep Math* series.
Conventions: ω = dp∧dq = dλ, λ = p dq, ω(X, J(α)) = α(X), X_H = J(dH), {f, g} = df(X_g) (so ḟ = {f, H}).

| Seq | Content | Visual / numerical demo |
|-----|---------|-------------------------|
| s00 | Part 1 recap in one line; the pendulum's state as a point (θ, p); the whole plane flows; title | swinging pendulum + phase point; 260 states flowing |
| s01 | Pendulum energy, dE/dt = mℓθ̇(ℓθ̈ + g sinθ); p = mℓ²θ̇; level curves; velocity ⟂ ∇E → Hamilton's equations | phase portrait, red gradient, green velocity |
| s02 | Spring: ellipses → rescaled circles (units of action) → polar (P, Q): E = ωP, Ṗ = 0, Q̇ = ω; canonical changes | spring + ellipse→circle morph, unrolled (Q, P) line |
| s03 | H = p q̇ − L, theorem and proof via dH; L = ½mq̇² − V → H = p²/2m + V; upper/lower indices | |
| s04 | Legendre transform: max gap, examples, dg = q dp, involution; H = Legendre of L in q̇ (needs ∂²L/∂q̇² > 0) | rotating line, purple gap |
| s05 | Phase space dim 2n, X_H, flow φ_t; Liouville; free-fall shear; proof (Jacobian 1 + O(t²), div X_H = 0, group property) | vector field; pendulum blob with numerical area = 1.000; sheared square |
| s06 | No attractors (damped vs undamped); Poincaré recurrence (almost every point) + pigeonhole proof idea | side-by-side blobs with area readouts; copies of U in D |
| s07 | Phase-space action S = ∫ p dq − H dt, only q fixed at the ends; δS = 0 ⇔ Hamilton | varied phase-space paths |
| s08 | Units: q̇ → 2q̇, p → p/2; covectors (stack of lines), T*_qM, dq^i; T*M = phase space; T*S¹ cylinder; λ(X) = p(π_*X) | stretching stack of lines with crossing count |
| s09 | ω = dλ = dp∧dq: signed area, closed, non-degenerate, Darboux; ω on the basis; J; J(dp) = ∂_q, J(dq) = −∂_p | rotating parallelogram with ω(u, v) readout |
| s10 | (M, H), X_H = J(dH); Legendre map τ_L, non-degenerate L, H∘τ_L = E; φ_t*ω = ω (Cartan); Liouville in any n; dH(X_H) = ω(X_H, X_H) = 0 | |
| s11 | Observables, ḟ = {f, H}, {f, g} = df(X_g); properties, Poisson algebra; conservation, Noether both ways; Dirac | |
| s12 | Canonical transformations; generating function Φ(q, P, t); K = 0 → Hamilton–Jacobi; S = action as a function of the endpoint | square → rectangle of equal area |
| s13 | HJ for the oscillator (separation, arcsin, q(t)); asymmetric Kepler separates; ψ = A e^{iS/ħ}, ħ → 0 | sine curve |
| s14 | Recap | |
