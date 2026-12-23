Curated by Paata Ivanisvili

# Statements for a blind reconstruction (second part of `separated-bumps`)

Only the statements; no proof, no hint. Decide for each statement whether it is true, and give a complete proof (or a counterexample). Do not open other files of this folder and no text on a proof of a separated bump theorem.

**Notation.** u, v ≥ 0 locally integrable on R^n; Q runs through all cubes; ⟨u⟩_Q = |Q|^{−1}∫_Qu; u(E) = ∫_Eu; 1 < p < ∞, p′ = p/(p−1); ∞·0 = 0. T is a Calderón–Zygmund operator on R^n (bounded on L², kernel with the standard size condition and a Dini modulus of continuity).
A *growth function* is a nondecreasing function Φ: [0,∞) → [0,∞] with Φ(t) ≥ t for t ≥ 1. (No convexity, no continuity, no doubling condition; Φ(t)/t need not be monotone.) ‖u‖_{Φ,Q} = inf{λ > 0 : ⟨Φ(u/λ)⟩_Q ≤ 1}.

**Theorem A.** Let Φ_1, Φ_2 be growth functions with I_1 = ∫_1^∞(t/Φ_1(t))^{p−1}dt/t < ∞ and I_2 = ∫_1^∞(t/Φ_2(t))^{p′−1}dt/t < ∞. Let K_1 = sup_Q‖u‖_{Φ_1,Q}^{p−1}⟨v⟩_Q and K_2 = sup_Q⟨u⟩_Q‖v‖_{Φ_2,Q}^{p′−1}. Then, with a constant C that depends only on n, p and T, for all bounded f with compact support:
 (a) ‖T(fu)‖_{L^p(v)} ≤ C[((1+I_1)K_1)^{1/p} + ((1+I_2)K_2)^{1/p′}]‖f‖_{L^p(u)};
 (b) λ^p v({|T(fu)| > λ}) ≤ C((1+I_2)K_2)^{p−1}∫|f|^pu dx for all λ > 0.

**Corollary A′.** Let A_1, A_2 be Young functions whose complementary functions satisfy ∫^∞Ā_1(s)s^{−p−1}ds < ∞ and ∫^∞Ā_2(s)s^{−p′−1}ds < ∞. If sup_Q‖u^{1/p′}‖_{A_1,Q}⟨v⟩_Q^{1/p} < ∞ and sup_Q⟨u⟩_Q^{1/p′}‖v^{1/p}‖_{A_2,Q} < ∞, then ‖T(fu)‖_{L^p(v)} ≤ C‖f‖_{L^p(u)}; the second condition alone gives the weak type (p,p) inequality. (Luxemburg norms.)

**Theorem B.** Let ρ_Q(u) = 1 + u(Q)^{−1}∫_Qu log⁺(u/⟨u⟩_Q)dx if u(Q) > 0. Let α: [1,∞) → (0,∞) be such that tα(t) is nondecreasing and ∫_1^∞dt/(tα(t)) < ∞. If sup_Q⟨u⟩_Q^{p−1}⟨v⟩_Qρ_Q(u)α(ρ_Q(u)) < ∞ and sup_Q⟨v⟩_Q^{p′−1}⟨u⟩_Qρ_Q(v)α(ρ_Q(v)) < ∞, then ‖T(fu)‖_{L^p(v)} ≤ C‖f‖_{L^p(u)}; the second condition alone gives the weak type (p,p) inequality.

**Theorem C.** Let ψ: (0,∞) → [1,∞) be nonincreasing on (0,1) and nondecreasing on (1,∞), with ∫_0^∞dt/(tψ(t)) < ∞. If sup_Q⟨u⟩_Q^{p−1}⟨v⟩_Qψ(⟨u⟩_Q) < ∞ and sup_Q⟨v⟩_Q^{p′−1}⟨u⟩_Qψ(⟨v⟩_Q) < ∞, then ‖T(fu)‖_{L^p(v)} ≤ C‖f‖_{L^p(u)}; the second condition alone gives the weak type (p,p) inequality.

**You may use** (exact statements with references): Lerner's pointwise sparse domination; the three lattice theorem and the splitting of Carleson families (Lerner–Nazarov); the two-weight testing theorems for positive dyadic operators (Lacey–Sawyer–Uriarte-Tuero, Treil).
