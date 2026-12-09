# Blind reconstruction B — statements only (target zygmund-union, problem N132, second pass)

Allowed reading: the final paper `paper/zygmund-union/main.tex` (definitions: R(Λ), the classes Z_R = {Λ ⊂ ℤ : R(Λ) ≤ R}, C(E, Λ) = best constant in
‖f‖²_{L²(𝕋)} ≤ C ∫_E |f|² for f with spectrum in Λ, the class A_k of unions of at most k arcs, Lemma 2.1, Lemma 2.4 and its constants c_J,
Theorem 1.5 (bounded arc complexity) with F^arc_{R,k}(m), §9 and Question 9.1 (the test case: A Sidon, B = {a + i(a)} with R(B) ≤ 2, the
admissible displacements)), `NOTE.md` §§1–3, and published literature. Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`,
every audit file, and their git history.

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (Lemma D, reduction).** Let Φ_{1,2}(m) = sup{C(E, Λ₁ ∪ Λ₂) : R(Λ₁) ≤ 1, R(Λ₂) ≤ 2, μ(E) ≥ m} and let c_{9.1}(m) be the best constant in
Question 9.1. Then c_{9.1}(m) = 1/Φ_{1,2}(m): Question 9.1 is equivalent to the uniform inequality for unions of one Sidon set and one set with
R ≤ 2. Likewise, Question 9.1 with R(B) ≤ 2 replaced by R(B) ≤ 1 is equivalent to the uniform inequality for unions of two Sidon sets.

**R2 (Proposition F, arbitrary texture below the scale of Λ).** For k₁, R ∈ ℕ and m ∈ (0, 1) there is Φ_F(k₁, R, m) such that: if Λ₁, Λ₂ ∈ Z_R
are finite and disjoint, Λ = Λ₁ ∪ Λ₂, F₁ ∈ A_{k₁}, H ⊂ 𝕋 is ANY measurable set, D₁ | D₂ with D₂ ≥ 2 diam Λ, and E = {x : D₁x ∈ F₁} ∩ {x : D₂x ∈ H}
has μ(E) ≥ m, then C(E, Λ) ≤ Φ_F. (Such E need not have bounded arc complexity, so this is outside Theorem 1.5.)

**R3 (Proposition C, computer-assisted).** (a) Some test-case union A ∪ B contains an l-term arithmetic progression if and only if l ≤ 9.
(b) c_{9.1}(1/4) ≤ 2.1212·10⁻¹⁵: there are test-case pairs and an arc J of length ¼ with C(J, A ∪ B) ≥ 4.7·10^{14} (verify with rigorous
arithmetic, e.g. ball arithmetic, on an explicit pair; the constructor used J_A = {1,5,6,8,14,24,35,49,61}, J_B = {2,3,4,7,10,12,16,23,33,47,59}
inside its construction — reconstruct or find your own witness).

Levels: Level 1 = R1, R2; Level 2 = R1–R3.
