# Blind reconstruction B — statements only (target bounded-onb-exponentials, problem N187, second pass)

Allowed reading: the final paper `paper/bounded-onb-exponentials/main.tex` (13 pp.; its definitions — C-admissible weights, C-good pairs,
H(Ξ) for a multiset Ξ — and all its results may be cited within their exact hypotheses: in particular Theorem `thm:A` (progressions),
Lemma `lem:invariance`, Lemma `lem:rescale`, Lemma `lem:cheb`, Lemma `lem:bessel` (Watson's inequality), the semicircle weights W_L and the
constants b_L, m_L, M_L, and Problem `prob:two` with the discussion after it), `NOTE.md` §§1–2, and published literature (e.g. DLMF, Watson's
treatise). Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, every audit file, and their git history.

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (Theorem B1).** For every n ≥ 1 and every real D, the space H = P_{n−1} ⊕ span{e_D} (the multiset consisting of 0 with multiplicity n
and the single point D) has a C-good pair with an absolute constant C; the constructor's constant is C = 3.31. (Constructor's construction, for
orientation only: for n ≥ 2 and D > 0, a constant multiple of the semicircle weight W_L on an interval of length L, with L = 1.24 if
D ≤ 1.17(n + 1) and L = 3 otherwise, and the Gram–Schmidt orthonormalisation of 1, x, …, x^{n−1}, e_D in L²(W_L). Any other construction
is acceptable.)

**R2 (Jacobi–Anger partial sums).** Let Λ > 0, integers a ≤ b, A_{a,b}(φ) = Σ_{k=a}^{b} i^k J_k(Λ) e^{ikφ}, φ ∈ (0, π),
0 < δ < min{φ, π − φ}, and suppose Λ sin ψ ≥ max{0, −a, −(b + 1)} for all ψ ∈ [φ − δ, φ + δ]. Then
|A_{a,b}(φ)| ≤ a(δ) := (2/π)[log cot(δ/4) + δ + (2δ/sin(δ/2))^{1/2}].

**R3 (Proposition B2: second-cluster remainders).** Let L = 3 (support 3I, weight W_3), φ₀ = arccos(1/3), l < n, 0 < δ < φ₀ and
Λ sin(φ₀ − δ) ≥ n + l + 1, where Λ = 3D/2. Then the L²(W_3)-orthogonal projection Π of e^{iΛt}U_l onto P_{n−1} (t the affine coordinate
on 3I, U_l Chebyshev polynomials of the second kind) satisfies sup_I |Π(e^{iΛt}U_l)| ≤ b_3 a(δ); in particular, for D ≥ 1.56n (δ = 0.2), every
remainder r_l = e^{iΛt}U_l − Π(e^{iΛt}U_l), l < n, is bounded on I by b_3(1 + a(0.2)) < 4.6.

Levels: Level 1 = R1 with some absolute constant; Level 2 = R1 with C ≤ 3.31, and R2, R3.
