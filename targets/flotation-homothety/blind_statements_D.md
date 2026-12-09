# Blind statements, fourth pass (N123, flotation-homothety)

Written by the coordinator for the blind reconstruction of the fourth pass. Statements only; no proofs. Notation and all
cited results are those of the final paper `paper/flotation-homothety/main.tex` (version 3): the convex floating body
K^D, the functionals Φ_λ, Φ₀, Ψ₂, Proposition `prop:reform` (K^D = λK ⟺ Φ_λ(K) ≡ c), Lemma `lem:E` with its estimates
(E1)–(E4), Proposition `prop:Cprime`, Lemma `lem:normalise`, Proposition `prop:limit`, and Theorem `thm:local` (the verified
C⁴ local rigidity for D ∈ (7/18, ½)). You may cite these verified results; do not read `constructor_D.md` or any audit of it.

**Setting.** K ⊂ ℝ² origin-symmetric convex, h_K = 1 + f with f real and π-periodic; normalisation (N): f̂₀ = f̂₂ = f̂₋₂ = 0;
d_j = ‖f‖_{C^j} (sum norm, as in the paper).

**R1 (where C⁴ enters).** In the paper's proof of Theorem `thm:local`, the hypothesis f ∈ C⁴ is used only in (E3) and (E4)
of Lemma `lem:E`; every other step holds for f ∈ C³ or C².

**R2 (C³ forms of (E3), (E4)).** Under the paper's standing assumptions and f ∈ C³ with d₃ small, the estimates (E3) and (E4)
hold with d₄λ² replaced by a constant times λ·d₃ (claimed constants 1.635 and 1.703 for λ₀ = 2/5): ‖λ²𝓔″‖ ≤ 1.635 λ d₃ and
osc(𝓔 − Ψ₂) ≤ 1.703 λ d₃, where 𝓔 is the remainder of the paper's expansion of Φ_λ. The order λ cannot be improved to λ².

**R3 (C³ local rigidity, D-dependent).** Let K be origin-symmetric with K^D = λK for some D ∈ (7/18, ½). If
‖h_{AK} − 1‖_{C³} < 3.3·10⁻⁶·(½ − D) for some A ∈ GL(2), then K is an ellipse centred at 0. (Normalised form: f ∈ C³, (N),
‖f‖_{C³} ≤ 2.58·10⁻⁴·λ and λ ≤ 2/5 force K = B.)

**R4 (C² local rigidity, D-dependent).** Let K be origin-symmetric with K^D = λK for some D ∈ (7/18, ½). If
‖h_{AK} − 1‖_{C²} < 1.37·10⁻³·(½ − D)² for some A ∈ GL(2), then K is an ellipse.

For each Ri report: proved (with your proof and constants; a worse explicit constant counts as a reconstruction of the
qualitative statement), false (with a counterexample), or not reconstructed; state any extra hypothesis.
