STATUS: DONE (2026-12-07 ~15:05 UTC, final review completed). Level 1. Verdicts: A1 VALID, A2 VALID, A3 VALID, A4 VALID.

# Blind reconstruction A (level 1) — target lattice-lebesgue (N223)

Author: Curated by Paata Ivanisvili.

Inputs used: `blind_statements_A.md` (statements, notation, allowed tools), `NOTE.md` §§1–5, `ROLES.md`. Literature: Hanson,
arXiv:2003.01561 (PDF in /tmp only); its Theorem 1.1 (= MPS) and Theorem 1.2 (fibre inequality) were checked against the paper and
agree with the forms quoted in `blind_statements_A.md` (Thm 1.2 is proved there by MPS in t₁ for fixed (t₂,…,t_r), then integration).
Not opened: `constructor_A.md`, `NOTE.md` §6, `AUDIT.md` and any audit file, `blind_statements_B.md`, `code_A/`, other agents' work.
Comparison with the written proof: not performed (the blindness rule of this task forbids opening it); left to the coordinator.
Own code: `code_blindA/` (evidence only, §6).

## 0. Verdicts

| claim | verdict | key idea of the reconstructed proof |
|---|---|---|
| A1 | VALID | (b)⇒(a′): the ball contains a translate of Q_N with N ≍ λ. (a)⇒(b) by contraposition: move bad sets to prime scales p_j (Bertrand) and put W = [0,1)ⁿ ∪ ⋃_j p_j⁻¹(R_j \ Q_{p_j}); at dilation p_j the other levels contribute only points of p_jℤⁿ, i.e. O_C(1) points. |
| A2 | VALID | R = R′ × {0,…,N−1} has ‖R‖ = ‖R′‖·‖Q_N‖_ℤ ≤ (1 + ln N)‖R′‖. |
| A3 | VALID | 1_{a+Γ}(k) = m⁻¹ Σ_{ξ∈Γ^⊥} e((k−a)·ξ) (characters of ℤⁿ/Γ), so the restricted polynomial is an average of translates of f; triangle inequality. Second part: x ↦ qx preserves Haar measure. |
| A4 | VALID | A real hyperplane meets at most q^{n−1} residue classes mod q, so p < q leaves a class a + qℤⁿ free of protrusions; restrict to it (A3). Consequence: Bertrand gives q ≤ 2p_N, and the needed Φ, uniform in the translation b, comes from a uniform convex-body lemma proved here by induction on n from Hanson's fibre inequality (Yudin's theorem is not used). |

Minor reading points (no effect on validity), see §7: in the "consequently" part of A4 one must read ε ∈ (0, 1]; in the example the
subsets of lines are bounded (W bounded is part of (C)); "prime" in A4 can be weakened to "integer".

## 1. Conventions and elementary facts

Throughout, C₀ is the MPS constant; decreasing it keeps MPS true, so assume C₀ ≤ 1. Q_N = {0,…,N−1}ⁿ for integers N ≥ 1; in (Q*_n)
N is an integer (the reading with real N and Q_N := ℤⁿ ∩ [0,N)ⁿ is equivalent, see Remark 2.5). F_A(x) = Σ_{k∈A} e(k·x).

- (F1) Triangle inequality: ‖c + c′‖_W ≤ ‖c‖_W + ‖c′‖_W; for finite D, ‖1_D‖_W ≤ |D| (each e(k·x) has norm 1); ‖∅‖ = 0.
- (F2) Dilation. For an integer q ≥ 1 and ℤⁿ-periodic g ∈ L¹, ∫_{[0,1)ⁿ} g(qx)dx = ∫_{[0,1)ⁿ} g(x)dx (split [0,1)ⁿ into the qⁿ cubes
  q⁻¹(j + [0,1)ⁿ), j ∈ {0,…,q−1}ⁿ, substitute y = qx − j on each, use periodicity). Since F_{a+qB}(x) = e(a·x)F_B(qx),
  ‖a + qB‖ = ‖B‖ for finite B ⊂ ℤⁿ, a ∈ ℤⁿ.
- (F3) Product. For finite A′ ⊂ ℤ^{n′}, A″ ⊂ ℤ^{n″}: F_{A′×A″}(x′,x″) = F_{A′}(x′)F_{A″}(x″), so ‖A′ × A″‖ = ‖A′‖·‖A″‖ (Fubini).
- (F4) A closed interval of length ℓ ≥ 0 contains at least ⌊ℓ⌋ integers (the integers in [α, α+ℓ] are ⌈α⌉,…,⌊α+ℓ⌋, and
  ⌊α+ℓ⌋ − ⌈α⌉ + 1 > ℓ − 1).
- (F5) Bertrand: every integer m ≥ 1 has a prime in (m, 2m]. Consequence: every integer N ≥ 2 has a prime in (N/2, N] (take
  m = ⌊N/2⌋; if N is odd the prime is ≥ (N+1)/2).
- (F6) For integers m ≥ 1, Σ_{j=1}^m 1/j ≥ ∫_1^{m+1} dt/t = ln(m+1).

## 2. A1 (lattice reformulation) — VALID

We prove (b) ⇒ (a′) ⇒ (a) ⇒ (b); the last implication is proved in contrapositive form, which gives the "Moreover" at the same time.

**2.1. (b) ⇒ (a′).** Let W ⊂ ℝⁿ be bounded, W ⊂ [−M, M]ⁿ, and B̄(x₀, r) ⊂ W with r > 0. Put s := r/√n; the cube x₀ + [−s, s]ⁿ lies in
B̄(x₀, r) ⊂ W, hence |x₀_i| + s ≤ M for all i (so s ≤ M). Let λ > 0 and N := ⌊2λs⌋. By (F4), for each i the integers in
[λx₀_i − λs, λx₀_i + λs] include m_i, m_i + 1, …, m_i + N − 1 where m_i := ⌈λx₀_i − λs⌉. Hence m + Q_N ⊂ ℤⁿ ∩ λW = Λ_λ(W).
Put R := Λ_λ(W) − m. Then R is finite, Q_N ⊂ R, and for k ∈ Λ_λ(W): |k_i| ≤ λM and |m_i| ≤ λ|x₀_i| + λs + 1 ≤ λM + 1, so
R ⊂ [−(2λM+1), 2λM+1]ⁿ. If λ ≥ 1/s (so λM ≥ 1 and N ≥ 2λs − 1 ≥ λs), then 2λM + 1 ≤ 3λM ≤ (3M/s)N. So with C := 3M/s ≥ 1,
Q_N ⊂ R ⊂ [−CN, CN]ⁿ. By (b) and translation invariance, if moreover N ≥ N₀(C),
L_λ(W) = ‖R‖ ≥ c(C) lnⁿ N ≥ c(C) lnⁿ(λs) ≥ c(C) 2⁻ⁿ lnⁿ λ, the last step when λs ≥ λ^{1/2}, i.e. λ ≥ s⁻².
So (a′) holds with c(W) = 2⁻ⁿ c(3M/s) and λ₀(W) = max{1/s, s⁻², (N₀(3M/s) + 1)/(2s)} (the last term gives N = ⌊2λs⌋ ≥ N₀). ∎

**2.2. (a′) ⇒ (a).** Restrict λ to integers N ≥ λ₀(W). ∎

**2.3. not (b) ⇒ not (a), with W = [0,1)ⁿ ∪ Z, Z ⊂ ℚⁿ countable.** Suppose (b) fails for some C ≥ 1: for every c > 0 and every N₀
there are an integer N ≥ N₀ and a finite R with Q_N ⊂ R ⊂ [−CN, CN]ⁿ and ‖R‖ < c lnⁿ N.

*Step 1 (bad sets at prime scales).* Choose inductively (N_j, R_j), j = 1, 2, …, with c = 1/j, N_j ≥ 2 and N_j > 2N_{j−1}, and by
(F5) a prime p_j ∈ (N_j/2, N_j]. Then p_j > N_j/2 > N_{j−1} ≥ p_{j−1}, so the p_j are distinct and p_j → ∞. Since p_j ≤ N_j < 2p_j:
Q_{p_j} ⊂ Q_{N_j} ⊂ R_j ⊂ [−2Cp_j, 2Cp_j]ⁿ, and ‖R_j‖ < j⁻¹ lnⁿ(2p_j) ≤ j⁻¹ 2ⁿ lnⁿ p_j (as ln(2p) ≤ 2 ln p for p ≥ 2).

*Step 2 (the set).* Z_j := p_j⁻¹(R_j \ Q_{p_j}) ⊂ ℚⁿ ∩ [−2C, 2C]ⁿ (finite), Z := ⋃_j Z_j (countable), W := [0,1)ⁿ ∪ Z.
W is bounded (W ⊂ [−2C, 2C]ⁿ) and contains the closed ball B̄((½,…,½), ¼). Since Z is countable, |W △ [0,1)ⁿ| = |Z \ [0,1)ⁿ| = 0.

*Step 3 (Λ at the prime scales).* For an integer M ≥ 1, ℤⁿ ∩ M[0,1)ⁿ = Q_M, so Λ_{p_j}(W) = Q_{p_j} ∪ ⋃_i (ℤⁿ ∩ p_jZ_i).
For i = j: p_jZ_j = R_j \ Q_{p_j} ⊂ ℤⁿ. For i ≠ j and z = k/p_i ∈ Z_i (k ∈ ℤⁿ): p_jz ∈ ℤⁿ ⟺ p_i | p_jk_l for all l ⟺ p_i | k_l for all
l (p_i, p_j distinct primes) ⟺ z ∈ ℤⁿ. Hence ℤⁿ ∩ p_jZ_i ⊂ p_j E with E := ℤⁿ ∩ [−2C, 2C]ⁿ, |E| ≤ (4C+1)ⁿ. Therefore
Λ_{p_j}(W) = R_j ⊔ D_j with D_j ⊂ p_jE \ R_j, |D_j| ≤ (4C+1)ⁿ.

*Step 4 (norm).* By (F1), L_{p_j}(W) ≤ ‖R_j‖ + |D_j| ≤ 2ⁿ j⁻¹ lnⁿ p_j + (4C+1)ⁿ, so L_{p_j}(W)/lnⁿ p_j → 0 along p_j → ∞. Given any c > 0
and N₀, some p_j ≥ N₀ has L_{p_j}(W) < c lnⁿ p_j. So (C) in dimension n fails for this W, which has the stated form. ∎

**2.4. Conclusion.** 2.1–2.3 give (a) ⟺ (a′) ⟺ (b) and the "Moreover". For n = 1 all three statements are true (MPS: |R| ≥ N gives
‖R‖ ≥ C₀ ln(N+1) by (F6)), so the "Moreover" is vacuous there.

**2.5. Remarks.** (i) Reading (b) with real N and Q_N := ℤⁿ ∩ [0,N)ⁿ gives an equivalent statement: the real reading trivially implies
the integer one, and conversely for real N ≥ max(N₀(2C), 4): Q_{⌊N⌋} ⊂ R ⊂ [−CN, CN]ⁿ ⊂ [−2C⌊N⌋, 2C⌊N⌋]ⁿ, so
‖R‖ ≥ c(2C) lnⁿ⌊N⌋ ≥ c(2C) 2⁻ⁿ lnⁿ N. (ii) The construction gives slightly more than claimed: Z ∩ [0,1)ⁿ = ∅ (a point k/p_j with
k ∉ Q_{p_j} is not in [0,1)ⁿ), Z ⊂ [−2C, 2C]ⁿ, and the failure happens along a sequence of primes. (iii) Only integer dilations of
W enter 2.3; the contribution of each level i ≠ j at scale p_j is controlled solely by coprimality of p_i and p_j, which is why the
bad scales are moved to primes rather than used as given.

## 3. A2 (dimension descent) — VALID

Let n ≥ 2 and assume (Q*_n) with constants c_n(C), N₀(C). Claim: (Q*_{n−1}) holds with c(C) := c_n(C)/2, N₀′(C) := max(N₀(C), 3).
Let N ≥ N₀′(C) and Q^{(n−1)}_N ⊂ R′ ⊂ [−CN, CN]^{n−1}, R′ ⊂ ℤ^{n−1} finite. Put R := R′ × {0,…,N−1} ⊂ ℤⁿ. Then
Q^{(n)}_N = Q^{(n−1)}_N × {0,…,N−1} ⊂ R ⊂ [−CN, CN]ⁿ (as 0 ≤ N − 1 ≤ CN). By (F3) and the tool ‖Q_N‖_ℤ ≤ 1 + ln N,
c_n(C) lnⁿ N ≤ ‖R‖ = ‖R′‖·‖Q_N‖_ℤ ≤ (1 + ln N)‖R′‖ ≤ 2 ln N · ‖R′‖ (ln N ≥ 1 for N ≥ 3),
so ‖R′‖ ≥ (c_n(C)/2) ln^{n−1} N. ∎
Hence, using A1 in dimensions n and n − 1 ≥ 1: (C)_n ⟺ (Q*_n) ⇒ (Q*_{n−1}) ⟺ (C)_{n−1}.
(A direct variant also works: for W′ ⊂ ℝ^{n−1} bounded containing B̄(x′, r), W := W′ × [0,1) is bounded, contains a closed ball of
radius min(r, ¼), and Λ_N(W) = Λ_N(W′) × Q^{(1)}_N, so L_N(W′) ≥ L_N(W)/(1 + ln N).)

## 4. A3 (coset restriction) — VALID

**First part.** Let m := [ℤⁿ : Γ] < ∞ and Γ^⊥ := {ξ ∈ 𝕋ⁿ : e(γ·ξ) = 1 for all γ ∈ Γ}. Every homomorphism χ : ℤⁿ → S¹ is k ↦ e(k·ξ) for
a unique ξ ∈ 𝕋ⁿ (ξ_i determined by χ(e_i) = e(ξ_i)); it is trivial on Γ iff ξ ∈ Γ^⊥. So ξ ↦ (k + Γ ↦ e(k·ξ)) is a bijection from Γ^⊥
onto the dual group of the finite abelian group G := ℤⁿ/Γ, whence |Γ^⊥| = |G| = m, and orthogonality of characters gives
Σ_{ξ∈Γ^⊥} e(k·ξ) = m·1_Γ(k) for all k ∈ ℤⁿ. With f(x) = Σ_k c_k e(k·x) (finite sum):
Σ_k c_k 1_{a+Γ}(k) e(k·x) = m⁻¹ Σ_{ξ∈Γ^⊥} e(−a·ξ) Σ_k c_k e(k·(x+ξ)) = m⁻¹ Σ_{ξ∈Γ^⊥} e(−a·ξ) f(x + ξ).
By the triangle inequality and translation invariance of Haar measure, ‖c·1_{a+Γ}‖_W ≤ m⁻¹ Σ_{ξ∈Γ^⊥} ∫|f(x+ξ)|dx = ‖c‖_W. ∎

**Second part.** Let q ≥ 1 be an integer, a ∈ ℤⁿ, A ⊂ ℤⁿ finite, B := {k ∈ ℤⁿ : a + qk ∈ A} (finite, k ↦ a + qk injective). Then
A ∩ (a + qℤⁿ) = a + qB, and by (F2) ‖a + qB‖ = ‖B‖. ∎

## 5. A4 (protrusions on few hyperplanes) — VALID

**Lemma 5.1 (a free residue class).** Let H₁,…,H_p be affine hyperplanes of ℝⁿ (p ≥ 0) and q > p an integer (prime or not). There
is a ∈ ℤⁿ with (a + qℤⁿ) ∩ (H₁ ∪ ⋯ ∪ H_p) = ∅.

*Proof.* Let π : ℤⁿ → (ℤ/qℤ)ⁿ be reduction. Fix H = {x : u·x = β}, u ∈ ℝⁿ \ {0}. If H ∩ ℤⁿ ≠ ∅, pick k₀ in it; then
H ∩ ℤⁿ = k₀ + L with L := {k ∈ ℤⁿ : u·k = 0}, a subgroup of ℤⁿ, free with a basis v₁,…,v_r. ℤ-independent integer vectors are
ℚ-independent, hence ℝ-independent (rank of a rational matrix is field-independent); as all v_i lie in u^⊥, r ≤ n − 1. So
π(H ∩ ℤⁿ) = π(k₀) + {Σ_i c_iπ(v_i) : c_i ∈ ℤ/q} has at most q^r ≤ q^{n−1} elements (trivially also if H ∩ ℤⁿ = ∅). The p
hyperplanes meet at most p q^{n−1} < qⁿ residue classes; take ā outside their union and any a ∈ π⁻¹(ā). If a + qk ∈ H_i for some
k ∈ ℤⁿ, then ā = π(a + qk) ∈ π(H_i ∩ ℤⁿ), a contradiction. ∎ (For n = 1 a hyperplane is a point and q^{n−1} = 1.)

**5.2. First assertion.** Let N be an integer with Λ_N(W) \ NW₀ ⊂ H₁ ∪ ⋯ ∪ H_p, q > p prime (any integer works) with N/q ≥ t₀. Take a
from Lemma 5.1. Since a + qℤⁿ misses every H_i, Λ_N(W) ∩ (a + qℤⁿ) ⊂ NW₀, and since W₀ ⊂ W, ℤⁿ ∩ NW₀ ⊂ Λ_N(W); thus
Λ_N(W) ∩ (a + qℤⁿ) = ℤⁿ ∩ NW₀ ∩ (a + qℤⁿ). Moreover {k ∈ ℤⁿ : a + qk ∈ NW₀} = ℤⁿ ∩ ((N/q)W₀ − a/q). Λ_N(W) is finite (W bounded),
so A3 (first part with Γ = qℤⁿ, of index qⁿ; then the second part) gives
L_N(W) ≥ ‖Λ_N(W) ∩ (a + qℤⁿ)‖ = ‖ℤⁿ ∩ (tW₀ + b)‖ ≥ Φ(t), t := N/q ≥ t₀, b := −a/q. ∎

**Lemma 5.3 (uniform lower bound for convex bodies).** Put R₁ := 1, c₁ := C₀ and, for n ≥ 2, R_n := max{16, (R_{n−1} + 1)⁴},
c_n := C₀ c_{n−1}/(n 2^{n+2}). For every n ≥ 1 and every bounded convex K ⊂ ℝⁿ containing a closed ball of radius ρ ≥ R_n,
‖ℤⁿ ∩ K‖ ≥ c_n lnⁿ ρ. (The constant depends on n only — not on the diameter of K or on the position of the ball.)

*Proof.* Induction on n.

*n = 1.* K is an interval containing [x₀ − ρ, x₀ + ρ]; A := ℤ ∩ K is finite and by (F4) |A| ≥ ⌊2ρ⌋ ≥ ρ (ρ ≥ 1). MPS with all u_j = 1
and (F6): ‖A‖ ≥ C₀ Σ_{j=1}^{|A|} 1/j ≥ C₀ ln(|A| + 1) ≥ C₀ ln ρ.

*n ≥ 2.* Let B̄(x₀, ρ) ⊂ K, ρ ≥ R_n. Write x = (x₁, y), y ∈ ℝ^{n−1}. Let a := inf{x₁ : x ∈ K} (finite, K bounded) and h := x₀₁ − a;
since x₀ − ρe₁ ∈ K, h ≥ ρ. For m ∈ ℝ let K_m := {y : (m, y) ∈ K} (bounded convex) and, for m ∈ ℤ, A_m := ℤ^{n−1} ∩ K_m, the fibre
of A := ℤⁿ ∩ K over m.

Step 1 (slices contain balls). For every integer m with a < m ≤ x₀₁, K_m contains a closed ball of radius ρ_m := ρ(m − a)/(2h).
Indeed, let δ := (m − a)/2 > 0 and pick P ∈ K with P₁ < a + δ; then P₁ < m ≤ x₀₁, and λ := (m − P₁)/(x₀₁ − P₁) ∈ (0, 1]. By
convexity (1 − λ)P + λB̄(x₀, ρ) = B̄((1 − λ)P + λx₀, λρ) ⊂ K, and the centre has first coordinate m; its slice at x₁ = m is an
(n−1)-dimensional closed ball of radius λρ ⊂ K_m. Finally λρ ≥ ρ(m − a − δ)/h = ρ_m, because m − P₁ > m − a − δ and x₀₁ − P₁ ≤ h.

Step 2 (Hanson, re-indexed). Let m₁ < ⋯ < m_J be the integers with A_m ≠ ∅. Each m_j is the first coordinate of a point of K, so
m₁ ≥ a, and m_j ≥ m₁ + j − 1 gives j ≤ m_j − a + 1. Hanson's fibre inequality (equivalently: MPS in x₁ with coefficients
u_j = F_{A_{m_j}}(y) for fixed y, then integrate in y) yields, adding zero terms for empty fibres,
‖A‖ ≥ C₀ Σ_j ‖A_{m_j}‖/j ≥ C₀ Σ_{m∈ℤ, m≥a} ‖A_m‖/(m − a + 1). (Both sides are 0 if A = ∅.)

Step 3 (summation). Let σ := 2hR_{n−1}/ρ ≥ 2R_{n−1} ≥ 2 and S := {m ∈ ℤ : a + σ + 1 ≤ m ≤ x₀₁}. For m ∈ S put s := m − a ∈ [σ + 1, h].
Then ρ_m = ρs/(2h) ≥ ρ(σ+1)/(2h) ≥ R_{n−1}, so by Step 1 and the induction hypothesis ‖A_m‖ ≥ c_{n−1} ln^{n−1}(ρs/(2h)). For
u ∈ [s − 1, s] we have u ≥ σ ≥ 2, hence ρu/(2h) ≥ R_{n−1} ≥ 1, 0 ≤ ln(ρu/2h) ≤ ln(ρs/2h), and s + 1 ≤ u + 2 ≤ 2u. Therefore
‖A_m‖/(m − a + 1) ≥ c_{n−1} ln^{n−1}(ρs/2h)/(s + 1) ≥ (c_{n−1}/2) ∫_{s−1}^{s} ln^{n−1}(ρu/2h) du/u.
The intervals [m − a − 1, m − a], m ∈ S, have disjoint interiors; if S ≠ ∅ their union is [⌈a+σ+1⌉ − a − 1, ⌊x₀₁⌋ − a] ⊃ [σ + 1, h − 1].
Now ρ(h − 1)/(2h) ≥ ρ/4 (h ≥ ρ ≥ 2) and ρ(σ + 1)/(2h) = R_{n−1} + ρ/(2h) ≤ R_{n−1} + ½; since ρ ≥ (R_{n−1} + 1)⁴ ≥ 4(R_{n−1} + 1),
we get h − 1 > σ + 1, so [a + σ + 1, x₀₁] has length > 1 and S ≠ ∅. Hence, with v = ρu/(2h),
Σ_{m∈S} ‖A_m‖/(m − a + 1) ≥ (c_{n−1}/2) ∫_{ρ(σ+1)/2h}^{ρ(h−1)/2h} ln^{n−1}v dv/v ≥ (c_{n−1}/(2n)) [lnⁿ(ρ/4) − lnⁿ(R_{n−1} + 1)].
As ρ ≥ 16, ρ/4 ≥ ρ^{1/2} and lnⁿ(ρ/4) ≥ 2⁻ⁿ lnⁿ ρ; as ρ ≥ (R_{n−1} + 1)⁴, lnⁿ(R_{n−1} + 1) ≤ 4⁻ⁿ lnⁿ ρ ≤ 2^{−n−1} lnⁿ ρ. So the bracket
is ≥ 2^{−n−1} lnⁿ ρ and, by Step 2, ‖A‖ ≥ C₀ c_{n−1} lnⁿ ρ/(n 2^{n+2}) = c_n lnⁿ ρ. ∎

**5.4. The "consequently" part.** Let W₀ ⊂ W be convex and contain a closed ball B̄(x₁, r), r > 0 (an open ball of radius r contains a
closed one of radius r/2). W₀ is bounded since W is. For t > 0 and b ∈ ℝⁿ, tW₀ + b is bounded, convex and contains B̄(tx₁ + b, rt),
so Lemma 5.3 gives the hypothesis of A4 with Φ(t) := c_n lnⁿ(rt) and t₀ := R_n/r, uniformly in b.
Let 0 < ε ≤ 1 and p_N ≤ N^{1−ε} for N ≥ N₁. For such N choose a prime q with p_N < q ≤ 2p_N if p_N ≥ 1 (Bertrand), q := 2 if
p_N = 0; in both cases q ≤ 2N^{1−ε}, so N/q ≥ N^ε/2. If also N ≥ (2R_n/r)^{1/ε} (so N/q ≥ t₀) and N ≥ (2/r)^{2/ε} (so
rN^ε/2 ≥ N^{ε/2}), then 5.2 gives
L_N(W) ≥ Φ(N/q) = c_n lnⁿ(rN/q) ≥ c_n lnⁿ(rN^ε/2) ≥ c_n (ε/2)ⁿ lnⁿ N
(monotonicity is legitimate since rN/q ≥ rN^ε/2 ≥ 1). So L_N(W) ≥ c εⁿ lnⁿ N for N ≥ max{N₁, (2R_n/r)^{1/ε}, (2/r)^{2/ε}} with
c := c_n 2⁻ⁿ, which depends on n only (the inradius r enters only the threshold). ∎

**5.5. Example.** Let W = D ∪ S ⊂ ℝ² with D a disc of radius r₀ > 0 and S a bounded subset of ℓ₁ ∪ ⋯ ∪ ℓ_m (lines). W is bounded and
contains a closed ball. With W₀ := D: Λ_N(W) \ ND ⊂ ℤ² ∩ NS ⊂ Nℓ₁ ∪ ⋯ ∪ Nℓ_m, so p_N ≤ m ≤ N^{1/2} for N ≥ m². By 5.4 with ε = ½,
L_N(W) ≥ (c₂/16) ln² N for all large N; (C) holds for W. (Equivalently: apply 5.2 directly with the least prime q > m.) ∎

**5.6. Remarks.** (i) Primality of q is not needed in the first assertion (Lemma 5.1 holds for every integer q > p); primes are only a
convenient way to get q ≤ 2p_N. (ii) The uniformity of Φ in b is essential: the coset step lands on ℤⁿ ∩ ((N/q)W₀ − a/q), a non-integer
translate. Yudin's theorem in the form quoted (constant depending on the body) would give this only if its constant depended on n and the
inradius alone; Lemma 5.3 supplies exactly this uniformity from MPS/Hanson, so Yudin's theorem is not needed. (iii) The hypothesis
W₀ ⊂ W is used (ℤⁿ ∩ NW₀ ⊂ Λ_N(W)); W bounded is used for finiteness of Λ_N(W).

## 6. Numerical sanity checks (evidence only; `code_blindA/checks.py`, output in `code_blindA/results.txt`)

Wiener norms by FFT Riemann sums on grids 8–16 times the support size (relative quadrature error ≈ 10⁻³; 1D Dirichlet constants by
Gauss–Legendre between consecutive zeros, accurate to ~10⁻¹²). Single-threaded, a few seconds in total.
- ‖Q_N‖_ℤ ≤ 1 + ln N for N = 1,…,59, 100, 300, 1000, 3000 (equality at N = 1; e.g. ‖Q_{3000}‖ = 4.2343 vs 9.0064).
- A3, first part: 40 random (complex or 0/1) c on boxes up to 25², random Γ = Bℤ² with 2 ≤ det B ≤ 15, random a: max ratio
  ‖c·1_{a+Γ}‖/‖c‖ = 0.875 ≤ 1. Second part: 20 random A, q ∈ {2,…,5}: agreement to 6·10⁻⁴ (quadrature error).
- Lemma 5.1: 300 random configurations of p ≤ 6 lines in ℝ² (rational through lattice points, rational with generic offset,
  irrational normal) and q ∈ (p, p+5]: never more than pq residue classes hit, never all q².
- Lemma 5.3 (shape check only): ‖ℤ² ∩ conv((−D,0), B̄(0,ρ))‖ for ρ = 4, 8, 16 and D/ρ = 1, 4, 16, 64 increases with D
  (e.g. ρ = 16: 7.76, 9.44, 11.20, 13.19); no degradation for long thin cones, consistent with a diameter-free constant.
- Example 5.5: unit disc plus irregular subsets of the lines x = 0, y = 0, x = y (protrusions to radius 2), N = 8,…,48: L_N(W) always
  exceeds the coset-restricted value (residue (1,2) mod 5 misses all three lines), as 5.2 guarantees.
None of this is used in the proofs.

## 7. Issues found (none fatal)

1. A4, "consequently": the factor εⁿ requires ε to be bounded; with ε ∈ (0, 1] (the natural reading) the statement holds as proved
   in 5.4. Literally for ε > 1 it fails (W = W₀ = [0,1]ⁿ has p_N = 0 ≤ N^{1−ε} but L_N(W) ≤ (1 + ln(N+1))ⁿ, which is not ≥ cεⁿlnⁿN
   for all ε with c fixed).
2. A4, example: "arbitrary subsets of finitely many lines" must be bounded subsets (W bounded is a hypothesis of (C)).
3. A4: "prime q" can be weakened to "integer q"; the constant in the consequence can be taken to depend on n only.
4. A1: in (b) the integer and real readings of N are equivalent (Remark 2.5(i)); the proof of not (b) ⇒ not (a) needs the bad
   scales moved to primes (Bertrand) so that the levels of Z do not interfere.
