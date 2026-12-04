# The Square Root of a Vector — storyboard (English; narrator af_heart)
Colour code: vector = gold, spinor = purple, cube roots = green, Clifford matrices = gold formulas.
Every number or identity shown on screen is checked in `spinors/prototypes/validate.py` (42 checks).

| Seq | Content | Visual |
|-----|---------|--------|
| s00 | Atiyah's quote ("square root of geometry"); slogan "spinors turn half as fast"; "spinor = √vector"; plan: in the plane every root, in space only the square root; title | quote; two dials (vector 2 turns, spinor 1 turn) with turn counters; title card |
| s01 | Naive √ per component: (1,0)→(1,0), (0.71,0.71)→(0.84,0.84) length 1.19, (−1,0)→√−1: fails. ℝ² = ℂ, √z = √r e^{iθ/2}; vector 1 turn → root half turn, ψ → −ψ; 2 turns → back. Cube roots: 3 roots, dot moves to the next root each turn, 3 turns | axes + unit circle, table, rotating gold/purple arrows with trace, counters; 3 green arrows |
| s02 | ψ = ψ₁ + iψ₂, z = ψ² → x₁ = ψ₁² − ψ₂², x₂ = 2ψ₁ψ₂; |x| = |ψ|²; x_μ = ψᵀγ_μψ with γ₁ = diag(1,−1), γ₂ = σ₁; γ² = 1, anticommute; (x₁γ₁ + x₂γ₂)² = |x|²·1 (cross terms cancel) → gammas are square roots of the length; recipe in any dimension | equations built step by step |
| s03 | 3 matrices needed; γ₁γ₂ anticommutes but squares to −1 → multiply by i → Pauli; ψ ∈ ℂ², x_k = ψ†σ_kψ, |x| = |ψ|²; rotation about z: ψ₁ e^{−iθ/2}, ψ₂ e^{+iθ/2}, x turns by θ; 2π → −ψ (same vector), 4π → ψ; "and the cube root?" | projected sphere (equator, latitude circle) + two complex dials, counters |
| s04 | Roots count turns. Plane: rotations = circle, loops counted by integers (never undone), k-th root = mod k | circle with winding counter |
| s04b | 3D ball (ThreeDScene) + white cursor; the cube on the right ALWAYS shows the cursor's rotation. Axis × angle walk (out and back); antipodal gluing = a jump. One turn: one jump; deformed while the cursor keeps running (jump pair wanders, never meets): stuck. Two turns = first turn (green) + second (gold), one jump each; tilt the first axis down to −z: the first turn runs backwards and undoes the second (back-and-forth); move the blue turning point up: at the top the green jump and gold jump are back to back and cancel; loop shrinks to the centre. Lesson: jumps come in pairs → turns mod 2 → only ±ψ. Geometry in ballgeo.py, checked in validate.py | 3D |
| s05 | Clifford (1878): e_μe_ν + e_νe_μ = 2η_μν, Cl_{p,q}; zoo Cl₀,₁ = ℂ, Cl₀,₂ = ℍ, Cl₂,₀ = M₂(ℝ), Cl₃,₀ = M₂(ℂ); basis by subsets → dim 2ⁿ | definition, 4 cards, basis of Cl₃,₀ |
| s06 | J^vec₁₂, commutation rule (**), J^spin = −¼[γ_μ,γ_ν] obeys it (checked n = 2..8); R = exp(θJ₁₂), n = 3: live R^vec (decimals) and R^spin (two dials); 2π: 1 vs −1; why the half: −¼[γ₁,γ₂] = −½γ₁γ₂, (γ₁γ₂)² = −1 | live matrices |
| s07 | (fast) three tensor rules; table Clₙ,₀ / Cl₀,ₙ n = 0..8; n = 8 ≅ n = 0 ⊗ M₁₆(ℝ): Bott period 8; clock of p − q mod 8; N = 2^⌊n/2⌋, N² = 2ⁿ: spinor size = √dim | table, clock, grid n = 2..10 |
| s08 | Dirac 1928: E² = m² + p², KG operator, D = γ^μ∂_μ, D² = KG ⇒ Clifford rules, 4×4 ⇒ electron is a spinor, antimatter; neutrons 1975: 720°; recap; Atiyah; end card | equations, recap list |
