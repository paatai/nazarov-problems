Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (uniform Zygmund theorems for Sidon sets; N131; N142)

Audited file: `targets/sidon-spectra-uniform/constructor_A.md`, md5 e1336b58edd164d869075b03a0eebc67 (computed before reading, 29 December 2026, 11:45 PT; agrees with `MAIN_READY.txt`). Statements for the blind reader: `blind_statements_A.md`, md5 63857fa1843f7e02ee0c4b9e263b6c81.
Finished 29 December 2026, 12:51 PT. Programs and outputs: `code_audit_A/` (evidence only). No file named `blind_reconstruction_*` of this target was opened.

## 0. Verdicts (summary)

**No fatal error.** Two sentences of the text are wrong (F1, F2); the theorems and their proofs stand after small repairs.

| Claim | Verdict |
|---|---|
| A, Theorem 1 (bounded Sidon constant) | **VALID WITH FIXES** (F3, F4, F6, F7: minor). Confirmed by a second proof, Section 1.8 |
| A, unions of k Sidon sets | **VALID WITH FIXES** (also F5) |
| A, Theorem 2 (class 𝓔(A), R(Λ_j) ≤ R) | **VALID WITH FIXES** (F4, F6) |
| A, consequence N132 | **VALID WITH FIXES** (F1). "The smallest open case is settled" is **INVALID**: it is the case of two B₂-sets; the appendix is right |
| A, consequence N233, (D_β), β* = 0 | **VALID** (F2b: wording); a stronger form with C log n terms is proved in 1.9 |
| A, consequence N127 | **VALID**, but nothing on the sheet is decided |
| A, example in 𝔽_q² | computation **VALID**; the conclusion "connectedness is essential" is **INVALID** for Theorem 1, unproved for Theorem 2 (F2) |
| B, Consequence 1 | **VALID** |
| B, Consequence 2, κ* ≤ 8 log 2; N130, N134 | **VALID** (F8, F9: references and wording) |
| C, N142 with two functions | **VALID** |
| Blind statements | A1–A4, B1, B2, C1 true and correctly formulated; A5: displayed statement true, its first sentence to be changed (F2) |

## 1. Part A, line by line

### 1.1 Preliminaries and tools

**Norm inequalities.** 0 ≤ a_r ≤ b_r gives ‖Σa_re_r‖_{2n} ≤ ‖Σb_re_r‖_{2n} (the 2n-th power is Σ_s|Σ_{r_1+…+r_n=s}a_{r_1}…a_{r_n}|²); |(φψ)^(r)| ≤ (H_φH_ψ)^(r), so ‖H_{φψ}‖_{2n} ≤ ‖H_φ‖_{4n}‖H_ψ‖_{4n}. Correct.

**Two forms of Theorem 1.** From ω_S to F: if ω_S(η) ≤ m/2, then |f| > η‖f‖ on a part of E of measure ≥ m/2, so F(m) = 2/(mη²). From F to ω_S: apply the inequality to E = {|f| ≤ η‖f‖}. Correct. Infinite spectra: approximation in L² by polynomials. Correct.

**(K1)** Rudin's inequality with a constant C₀S: correct (also proved in arXiv:0709.4386, §4). For k sets: split f into disjoint parts, Cauchy–Schwarz gives √k. Correct.

**(K2) Bourgain.** I read the original paper (Ann. Inst. Fourier 35 (1985), 137–148). The statement is condition (4) of the only theorem of its Section 2 (the theorem has no number; "Theorem 2" in the text is a wrong label): if Λ is Sidon, there is δ > 0 such that every finite family of scalars (α_γ) has a quasi-independent A ⊂ Λ with Σ_A|α_γ| ≥ δΣ_Λ|α_γ|. The dependence of δ on S alone is explicit there: Lemma 1 gives δ_(3) ~ C^{−2} with C from (K1), Lemma 3 gives δ_(4) ~ δ_(3). The same in arXiv:0709.4386, §4: proportion b = 1/(16Ce) for the counting measure, then an absolute multiple of b for a general measure. So uniformity in S is proved in the source and needs no extra argument; the gluing argument of the text is also correct (for complex f = Σf_n(x_n) with ∫f_n = 0, averaging over a common phase gives ‖f‖_∞ ≥ π^{−1}Σ‖f_n‖_∞).
*Gap (small).* (K2) is false as stated if 0 ∈ Λ: {0} is not quasi-independent (1·0 = 0), and p may be concentrated at 0. **Fix F3:** state it for Λ∖{0}. In Step 2 nothing changes, because p({0}) ≤ 1/N ≈ 0.
R(D) ≤ 2 for quasi-independent D in a torsion-free group: two different pairs v−u = v'−u' = r ≠ 0 must share a point (otherwise v−u−v'+u' = 0 is a relation with coefficients ±1), so u' = u ± r; three pairs would need three numbers u, u', u'' with all differences ±r, impossible without torsion. Correct (3-term progressions are allowed, so 2 is attained).

**(K3) Turán–Nazarov on G.** The inequality is correct, the reduction in brackets is not correct for every G: a connected group such as the dual of ℚ has no nontrivial homomorphism 𝕋 → G, so there are no one-dimensional closed subgroups isomorphic to 𝕋 to restrict to. **Fix F4:** the n frequencies generate a subgroup ≅ ℤ^d of Γ; so P = P̃∘π with a continuous epimorphism π: G → 𝕋^d, which maps Haar measure to Haar measure. On 𝕋^d take k ∈ ℤ^d with ⟨k,γ_i−γ_j⟩ ≠ 0 and restrict P̃ to the cosets y+{tk}: for every y, [N93, Theorem 1.4] gives |{t: |P̃(y+tk)| ≤ η‖P‖_W}| ≤ C η^{1/(n−1)}, C absolute; integrate over y. So μ{|P| ≤ η‖P‖_W} ≤ Cη^{1/(n−1)} on G. For an arbitrary E with μ(E) ≥ m the set {x∈E: |P|² ≤ (2/m)∫_E|P|²} has measure ≥ m/2, which gives ∫_E|P|² ≥ c_n(m)‖P‖₂².

**(K4).** Checked in full. The frequencies v_i+b are different, so ‖F‖₂² = M|B|. For distinct i_k and (j_k) a permutation of (i_k) the v's cancel, which gives s!·M(M−1)…(M−s+1)·∫|Q|^{2s} solutions. With (K1) and s! ≥ (s/e)^s: ‖Q‖_{2s}² ≤ 2eC₀²S²|B|, uniformly in s. The set {Re e_b ≥ ½, b∈B} has measure ≥ 6^{−|B|}: one of 6^{|B|} cubes of side 1/6 has measure ≥ 6^{−|B|} in the closed subgroup H ⊂ 𝕋^B, and a translate of it by a point of itself lies in the set. For s = |B| one gets |B| ≤ 24C₂²S². For k Sidon sets n = C₁kS² (the text does not say this; **Fix F5**). Independent check: Lemma 2.1 of Wang's preprint (Section 5 below), |Λ∩Σ₂(D)| ≤ K(S)|D|, applied to D = V'∪B, gives |B| ≤ K(S) as |V'| → ∞.

### 1.2 Steps 0 and 1

**Step 0.** Negation of Theorem 1: m > 0, G_n, Λ_n, f_n with ‖f_n‖₂ = 1, μ{|f_n| ≤ 1/n} ≥ m; f_n may be taken polynomial after a small L²-change (replace m by m/2, 1/n by 2/n). For an internal polynomial φ with spectrum in Λ and ‖φ‖₂ finite, all ‖φ‖_q (q standard) are finite by the transferred (K1), so |φ|^q is S-integrable, °φ is defined Loeb-a.e. and ‖°φ‖_q = °‖φ‖_q. μ(Z(f)) ≥ m because 1/n is infinitesimal in the ultraproduct, and μ(Z(f)) < 1 because ‖f‖₂ = 1. 𝒮 is a linear space, invariant under translations by *G. Correct.

*Approximable sets.* Complements: H_{1−φ} ≤ 1+H_φ coefficientwise. Intersections: φ, ψ chosen for (η',2q); ‖1_E1_{E'}−°φ°ψ‖_q ≤ ‖1_E−°φ‖_q+‖°φ‖_{2q}‖1_{E'}−°ψ‖_{2q} and ‖H_{φψ}‖_{2q} ≤ ‖H_φ‖_{4q}‖H_ψ‖_{4q} < ∞; this is why the definition asks for the 2q-norm of H_φ, and it is consistent. Translations: |φ̂| unchanged. Limits: if μ(E_jΔE) → 0, take j with ‖1_E−1_{E_j}‖_q ≤ η/2. So a σ-algebra. Correct.

**Step 1.** H_{φ_0} has its spectrum in Λ and ‖H_{φ_0}‖₂ = ‖φ_0‖₂, so (K1) bounds all its norms; H_{P(|φ_0|²)} ≤ Σ|p_k|(H_{φ_0}·conj H_{φ_0})^k coefficientwise. Correct. *Density of polynomials.* ν = law of |f|² on [0,∞); ‖f‖_{2k}^{2k} ≤ (C₀²S²·2k)^k gives ∫e^{λt}dν < ∞ for small λ > 0. If g ∈ L^{q'}(ν), 1 ≤ q < ∞, annihilates all polynomials, then z ↦ ∫g e^{zt}dν is analytic in |Re z| < λ/q with all derivatives 0 at 0, so it vanishes on iℝ and g = 0. So polynomials are dense in L^q(ν) for every q < ∞. (Moment determinacy alone would not be enough; exponential moments are, and they are available.) 1_{Z(f)} = 1_{{0}}(|f|²). Correct.

### 1.3 Step 2

**Overspill.** E, η, φ, ε₁ are fixed first; if the claim fails for this ε₁, then for each standard N there are E'_N ⊂ E and N orthonormal functions in 𝒮 vanishing on E'_N. Internal representatives: spectra in Λ, Gram matrix infinitely close to the identity, so internal Gram–Schmidt changes them by infinitesimals in L²; E'_N is replaced by an internal set that differs by a Loeb null set. The set of all N ∈ *ℕ for which an internal E' and an internal orthonormal family with the listed properties exist is internal, because Λ, φ, μ are internal and m', η are fixed reals; it contains all standard N, so it contains an infinite N. φ does not depend on N. Correct. *Trivial repair* (**Fix F6**): the internal measure of E'_N is only ≥ m'−ε₁ up to an infinitesimal, so take ε₁ = min(η⁴, m'/4).

**ρ and p.** ρ = N^{−1}·(projection of rank N) up to conjugation: p(Λ) = 1, p(v) = N^{−1}‖proj e_v‖² ≤ 1/N, ‖ρ‖_HS = N^{−1/2}, |ρ(v,u)|² ≤ p(v)p(u); N^{−1}Σ∫ψ|γ_i|² = Σ_rψ̂(r)M(r) with M(r) = Σρ(v,v+r). Signs checked. Correct.

**(a) Popular differences.** If L > n/κ values r had 𝔭(D_r) ≥ κ, then Σ1_{D_r} > n on a set of positive measure, so some (n+1)-set B has 𝔭(∩_{r∈B}D_r) > 0; this internal set is infinite because p ≤ 1/N; contradiction to (K4) (used in the form: for each standard M, M elements of V suffice). Same argument for the classes C(v). Σ_{r∈𝔥}|°M(r)| ≤ n: Cauchy–Schwarz with Σ_{r∈F}p(D_r) ≤ ∫|C(v)|d𝔭 ≤ n, for F and −F. *Ξ ≥ c:* the sets K = Λ∩(v+F), v ∈ Ω_F, are pairwise equal or disjoint and contained in Ω_F; v ∈ Ω_F as soon as F ⊃ C(v)−C(v), so 𝔭(Ω_F) → 1 along an exhaustion of the countable group 𝔥; |K| ≤ n and (K3) give the lower bound c·p(Ω_F). The error term: if v ∉ Ω_F and v+r ∈ Λ, r ∈ F, then v+r ∉ Ω_F (F is symmetric; here the symmetry is needed), so both Cauchy–Schwarz factors are ≤ (n·p(Λ∖Ω_F))^{1/2}+o(1). Correct.

**(b)** *Truncation to D_1∪…∪D_k:* the left side changes by ≤ 2‖φ‖₂K₄²√ε (K₄ the L⁴-constant), the right side by ≤ 2n‖φ‖₁√ε. *Pairs l ≠ j:* the quadratic form is Σρ(v,v')T(v',v); diagonal ≤ Σ_{r∉𝒫}|φ̂(r)|²p{v∈D_l: v+r∈D_j} ≤ κ‖φ‖₂². *Count of quadruples:* with a = u−v, b = u−v', a₁ = u'−v one has v−v' = b−a and u'−v' = a₁+b−a; given (a,b,a₁), a ≠ b, there are ≤ R(D_l) ≤ 2 pairs (v,v'), and u = a+v, u' = a₁+v. So ‖T°‖²_HS ≤ 2Σ_{a₁+b=a+c}h(a)h(b)h(a₁)h(c) = 2‖H_φ‖₄⁴. Correct; numerically the ratio never exceeds 0.085 in 400 random trials (`code_audit_A/hs_bound.py`). The contribution of T° is ≤ N^{−1/2}√2‖H_φ‖₄² ≈ 0. *l = j, r ≠ 0:* HS norm ≤ √2‖φ‖₂, and |M_jj(r)| ≤ 2/N. Correct.

*Order of the limits.* The text is short here; I wrote it out. N is infinite from the start, so every N^{−1/2}-term is infinitesimal for each fixed ε, κ. Fix ε (hence k(ε) and D_1,…,D_k). For κ > 0,
 N^{−1}Σ_i∫φ|γ'_i|² ≈ φ̂(0)Σ_jM_jj(0) + Σ_{l≠j}(Σ_{r∈𝒫_κ(l,j)}φ̂(r)M_lj(r) + O(κ^{1/2}‖φ‖₂)).
On the other side Σ_{r∈𝔥}φ̂(r)°M_lj(r) differs from the sum over 𝒫_κ by at most ‖φ‖₁Σ_{r∈𝔥∖𝒫_κ}|°M_lj(r)|, and this tail tends to 0 as κ → 0, because Σ_{r∈𝔥}|°M_lj(r)| ≤ n and °M_lj(r) = 0 whenever 𝔭{v∈D_l: v+r∈D_j} = 0 (|M_lj(r)| ≤ p{…}^{1/2}). So both sides agree up to O(√ε) for every standard ε; then ε → 0. The order κ → 0 before ε → 0 is right, and k(ε) does no harm. **(b) is correct.** (Add this display to the text: **Fix F7**.)

**(c)** |N^{−1}Σ∫φ|γ_i|²| ≤ 3ηK₄²+1/N; |Ξ−Σφ̂(r)°M(r)| ≤ n·sup_r|(1_{E'}−φ)^(r)| ≤ 3nη. c = c_n(m'/2) is fixed before η, so η can be chosen with (3K₄²+3n)η < c. Correct. Step 2 is proved.

### 1.4 Step 3

Z is replaced by an internal set Z° with μ(ZΔZ°) = 0; then μ((Z−t)Δ(Z°−t)) = 0 for every t ∈ *G. On each G_n the function t ↦ μ(E_k∖(Z−t)) is continuous (translation is continuous in L¹), vanishes at 0 (E_k ⊂ Z since t_0 = 0) and has the mean μ(E_k)(1−μ(Z)); by induction μ(E_k) ≥ μ(Z)−ε₁ > 0, so the mean is not infinitesimal, and G_n is connected: every value between 0 and the mean is attained. Correct for all compact connected groups, metrizable or not.
μ(Z∖E_{N₀+1}) = Σ_{k≤N₀}μ(E_k∖(Z−t_k)) ≤ ε₁, all f_i vanish on E_{N₀+1}, so by Step 2 the N₀+1 functions are dependent. The largest index k with a nonzero coefficient is ≥ 1 (f_0 = f ≠ 0), f_k = 0 on E_k, Z(f_k) = Z−t_k, so μ(E_k∖(Z−t_k)) = 0, a contradiction. Correct. (The report 1.9 says "the N_0+1 functions are linearly independent … a contradiction to (2)"; this is the same argument.)

**Theorem 1 and the version for k Sidon sets: no gap found.** The second statement also follows from the first one and Drury's theorem (a union of k sets with constants ≤ S is Sidon with a constant that depends on S and k only).

### 1.5 Theorem 2

*Limit object.* If it fails: E_n ∈ 𝓔(A), μ(E_n) = m, ‖f_n‖₂ = 1, ∫_{E_n}|f_n|² → 0. E = [E_n] is approximable: apply the hypothesis for (η,2q) to get ‖1_E−φ‖_q ≤ η and ‖H_φ‖_{2q} ≤ A(η,2q). Only L⁴-bounds are available: ‖g‖₄ ≤ k^{1/2}(1+R)^{1/4}‖g‖₂ (expand |g_j|²; the coefficient at r ≠ 0 has ≤ R terms), which is enough for |f_n|² to be S-integrable, for Step 2 (b), (c) and for ‖f‖₂ = 1, f = 0 on E. Correct.
*(K4) replaced:* if V+B ⊂ Λ, V infinite, |B| ≥ k+1, then for each v two points of v+B lie in one Λ_j, and one triple (b,b',j) occurs for infinitely many v: more than R representations of b'−b in Λ_j. So |B| ≤ k, n = k; "0 ∈ B" is not needed. Correct. *(K2) replaced* by D_j = Λ_j; no ε. The bound for T° becomes R‖H_φ‖₄⁴, for l = j √R‖φ‖₂. Correct.
*Step 3.* The approximable sets form a σ-algebra, so the supremum of μ over approximable subsets of Z(f) is attained by a set E_f, unique up to null sets, and every approximable subset of Z(f) lies in E_f. μ(E_f) ≥ μ(E) > 0 and μ(E_f) < 1. With E_k = ∩_{i<k}(E_f−t_i): f_k = 0 on E_k gives f = 0 on E_k+t_k; this set is approximable, so E_k+t_k ⊂ E_f and E_k ⊂ E_f−t_k, a contradiction. Correct. This is a neat point: Z(f) itself need not be approximable.

**Theorem 2: no gap found.** Examples: for an arc I the convolution of 1_I with a normalized indicator of length δ has Σ|φ̂| ≤ C log(1/δ) and L^q-error ≤ (2δ)^{1/q}; sums over ≤ k arcs and dilates x ↦ Dx keep the bounds. Level sets {S > s} of real lacunary sums: R({0}∪{±λ_j}) ≤ 8 for ratio ≥ 3 (|r| ∈ [⅔λ_i, 2λ_i] determines i up to two values), so [N93, Theorem 3.6] gives μ{|S−s| ≤ δ} → 0 uniformly; the laws of S form a relatively compact family with uniform Gaussian tails, the limit laws have no atoms, so for given (η,q) finitely many polynomials P suffice, also for |s| → ∞. Correct.

### 1.6 Terminology and consequences: which of the two passages is right?

**The appendix is right, the first section is wrong.** The sheet N132 says ("Further results"): "Here a *Sidon set* is a set A ⊂ ℤ with R(A) ≤ 1 (a B₂-set)", and ("What remains open"): "The smallest open case is that of two Sidon sets; the test case is, by (vii), the whole case of one Sidon set and one set with R ≤ 2." So the smallest open case is that of two B₂-sets. A B₂-set may have about √N elements in [1,N]; a set with Sidon constant ≤ S has at most C S² log N. Theorem 1 says nothing on two general B₂-sets. The sentence of 1.9 "They settle what the sheet N132 calls 'the smallest open case'" is **false** and must be deleted (**Fix F1**). In the consequence for N132 write "both spectra have Sidon constants at most S; the bound depends on S and μ(E)", not only "both spectra are Sidon sets".

**N132.** Correct after F1: yes for all E if Λ_1, Λ_2 (or any fixed number of spectra) have bounded Sidon constants; R(Λ_i) may even be infinite. This is exactly the statement named as sufficient for two dissociate spectra in `targets/zygmund-union-2/NOTE_below_half.md`, Section 4. Theorem 2: a sequence of counterexamples (Λ^{(n)}, E_n) to the question must have Sidon constants → ∞ and must leave every class 𝓔(A). Correct.

**N233, (D_β).** Horn's theorem (J. London Math. Soc. 30 (1955), 494–496; Crossref: "A Characterization of Union of Linearly Independent Sets"): a finite set M of vectors is a union of k linearly independent sets if and only if #Y ≤ k·rank Y for all Y ⊂ M. With rank Y ≥ β#Y this holds for k = ⌈1/β⌉ (0 ∉ M automatically). If M_j ⊂ ℤ^t is linearly independent, y ↦ (⟨v,y⟩)_{v∈M_j} maps 𝕋^t onto 𝕋^{M_j}, so the characters are independent Steinhaus variables and the Sidon constant is 1. So (D_β) follows from Theorem 1 with S = 1 and k = ⌈1/β⌉, uniformly in t, M, c. Correct: (D_β) holds for all β ∈ (0,1], β* = 0.
Item (ix) of the sheet: "If p < 1−β*, there is F > 0 such that, with probability tending to 1, the inequality of the question holds for all P with spectrum in A_n and at most (log n)^{1/3} terms, and all E of positive measure" (Theorem 4(a) of `targets/random-spectra-small-ball`, whose hypothesis is (D_α) for one α < 1−p). So with β* = 0 it holds for every p < 1, with F depending on p. Correct; the words "with probability tending to 1" are missing in the summary 1.9 (**Fix F2b**). The second alternative of (ix) (p > 1−β*) is now void. The question for polynomials with more terms is not touched.

**N127.** Correct as stated ("without a rate"), but it settles nothing on that sheet: a rate is what (c)_q asks for. Even for Sidon sets K_q(Λ) < ∞ remains unproved.

### 1.7 The example in 𝔽_q² and the word "connectedness"

Verified by hand and by computer for q ≤ 211 (`code_audit_A/fq2_salie.py`). For ab ≠ 0 the substitution x → b/(ax) gives f(a,b) = (ab/q)f(a,b), so f = 0 if ab is a non-residue: measure ≥ (q−1)²/(2q²). R = 2: x−y = c, 1/x−1/y = d give xy = −c/d. ‖f‖₂² = 1−1/q. So **A5 is true.**

*What it shows.* It shows that the one-spectrum theorem [N93, Theorem 3.6] (a bound by R(Λ) and μ(E)) fails on 𝔽_q², q → ∞. It does **not** concern Theorem 1 or Theorem 2: {(x,1/x)} has q−1 elements in a group of order q², so its Sidon constant is ≥ c(q/log q)^{1/2}; and its zero set is in no fixed class 𝓔(A). Indeed, with u(a,b) = ½(a/q)(b/q), |û| ≤ 1/(2q), ‖1_Z−φ‖₂ ≤ η gives H_φ(0) ≥ q(½(1−1/q)²−η) and ‖H_φ‖₄⁴ ≥ q^{−2}H_φ(0)⁴ ≥ c q².
The sentences "So connectedness (small shifts) is essential, not only the absence of small torsion" (1.9) and "It cannot be replaced by 'the limit group is torsion-free'" (Remark (ii)) are therefore not justified for Theorems 1 and 2, and for Theorem 1 they are **wrong**: see 1.8. **Fix F2:** "In 𝔽_q² Nazarov's theorem for one spectrum with R = 2 fails as q → ∞. The proof of Theorems 1 and 2 given here uses connectedness in Step 3 and in (K3)." That some hypothesis on G is needed in Theorem 1 is shown by 𝕋×ℤ/2, Λ = {3^j}×ℤ/2, f = g(x)(1+(−1)^p).

### 1.8 A second proof of Theorem 1 by limit laws (auditor); connectedness is not needed

Source used: Z. Wang, *Gaussian limits for character sums on Sidon spectra*, preprint, DOI 10.5281/zenodo.25705938 (28 December 2026, unrefereed, automated assistance disclosed). I read it and checked Lemmas 2.1–2.3, Propositions 2.4 and 3.1, Section 3.4 and the necessity part of Theorem 5.1 line by line; no gap found. What is needed: let X_n = Σa_{n,u}χ_u be real, ‖X_n‖₂ = 1, max_u|a_{n,u}| → 0, spectra covered by J Sidon sets with constants ≤ S (0 excluded), and let countably many sequences of further frequencies be given. Along a subsequence there are a countable abelian group U (generated by the listed frequencies, relations = those that hold for all large n), a Haar point Y of Û and V ≥ 0 on Û such that lim ∫X_n^k conj χ_{u_n} = ∫E_Z(V(Y)^{1/2}Z)^k conj χ_u(Y) for all k and u ∈ U, Z standard normal (his (3.4)); so (X_n,(χ_{u_n})_u) → (V(Y)^{1/2}Z,(χ_u(Y))_u) in law. Moreover (Theorem 5.1) V lies in the closed convex hull in L²(Û) of the functions |P|², ‖P‖₂ = 1, P with at most q = q(S,J) terms.

**Theorem 1′.** For S < ∞ and m > 0 there are q_0 ∈ ℕ and F < ∞ such that C(E,Λ) ≤ F for every compact abelian group G whose dual has no element of order 2,…,q_0, every Λ with Sidon constant ≤ S and every E with μ(E) ≥ m.

*Proof.* If not, there are G_n (no elements of order 2,…,n in Γ_n), finite Λ_n and f_n, ‖f_n‖₂ = 1, μ{|f_n| ≤ 1/n} ≥ m/2. After multiplication by a constant of modulus 1, ‖Re f_n‖₂² ≥ ½. Let g_n = Re f_n/‖Re f_n‖₂; then μ{|g_n| ≤ 2/n} ≥ m/2 and spec g_n ⊂ Λ_n∪(−Λ_n). Pass to a subsequence such that the j-th largest coefficient of g_n (at u_{n,j}) tends to a_j for each j. Let g_n' consist of the terms with coefficients ≥ τ_n in modulus, g_n'' = g_n−g_n'; if τ_n → 0 slowly, then g_n' is L²-close to Σ_{j≤J_n}a_jχ_{u_{n,j}}, J_n → ∞, and ‖g_n''‖₂ → s, s²+Σ|a_j|² = 1.
*Case s > 0.* Apply the quoted result to X_n = g_n''/‖g_n''‖₂ with the further frequencies u_{n,j}. U is torsion-free, because ku_n = 0 implies u_n = 0 for n ≥ k; so Û is connected, and (K3) gives ∫_BV ≥ c_q(|B|) > 0 for every B ⊂ Û of positive measure: V > 0 a.e. So g_n → a(Y)+sV(Y)^{1/2}Z, a = Σa_jχ_{u_j}. Given Y this variable has a density, so it has no atom at 0. But μ{|g_n| ≤ 2/n} ≥ m/2 for all n gives an atom of mass ≥ m/2 at 0. Contradiction.
*Case s = 0.* g_n → a(Y), ‖a‖₂ = 1, and a = 0 on a set of measure ≥ m/2. Finite sets of the u_j are unions of two Sidon sets with constants ≤ S in U (the closed image of G_n in the torus of these characters lies in that of Û for large n, so sup-norms can only grow in the limit). Û is connected, so by K. Hare, Colloq. Math. 56 (1988), 367–381, Theorem B, a function in L² with this spectrum that vanishes on a set of positive measure is 0. Contradiction. ∎

*Consequences.* (1) Theorem 1 is true for a second, independent reason (it is the case q_0 = ∞). (2) For Theorem 1 connectedness can be replaced by "no torsion of small order"; the remark in the text is wrong for Theorem 1. For Theorem 2 I do not know this. (3) A paper on Theorem 1 must cite this preprint, and it could use this shorter route; but then it depends on an unrefereed text, while the proof of the constructor needs only Rudin's inequality, Bourgain's theorem and Nazarov's Turán lemma. (4) Theorem 1′ is not part of the audited text; if it is to be used, it needs its own check.

### 1.9 A stronger consequence for N233 (auditor; short complete proof)

**Remark.** For every p < 1 and every C < ∞ there is F = F_{p,C} > 0 such that, with probability tending to 1, ∫_E|P|² ≥ F(μ(E))∫_𝕋|P|² for all E and all P with spectrum in A_n and at most **C log n** terms. (The sheet and the text have (log n)^{1/3}.)
*Proof.* Let α = (1−p)/(2(1+C log 3)). Suppose S' ⊂ A_n, #S' = σ ≤ C log n, and the largest quasi-independent B ⊂ S' has b ≤ ασ elements. By maximality every x ∈ S'∖B is one of the ≤ 3^b sums Σ_{y∈B}ε_yy, ε_y ∈ {−1,0,1}. So for given b there are at most n^b·3^{bσ} such sets S', each is contained in A_n with probability ≤ n^{−(1−p)σ}, and n^b3^{bσ}n^{−(1−p)σ} ≤ n^{σ(α(1+C log 3)−(1−p))} = n^{−(1−p)σ/2}. As b ≥ 1, σ ≥ 1/α; the sum over b and σ is O(n^{−1}). So with probability 1−O(1/n) every S' ⊂ A_n with at most C log n elements contains a quasi-independent subset with more than α#S' elements. By (3) ⇒ (1) of Bourgain's theorem all these S' have Sidon constants ≤ S(α), and Theorem 1 applies. ∎
The order log n is the natural limit of Theorem 1, because a set with Sidon constant ≤ S in {1,…,n} has at most CS² log n elements. This proof does not use item (ix), Horn's theorem or lifting to tori. It is not part of the audited text and needs its own check before it is used.

### 1.10 Attempts to break Part A

1. *Products with a rough factor.* f = g(x)h(y) with h nearly 0 on half of the group: the spectrum contains V+B, |B| → ∞, and (K4) bounds |B| by CS². Excluded.
2. *Disconnected groups.* 𝕋×ℤ/2 violates Theorem 1, but it is not connected; in the proof Step 3 fails there (no small shift changes the zero set {p = 1}).
3. *0 ∈ Λ, 3-term progressions, solenoids.* These gave the small repairs F3, F4; nothing more.
4. *Dependence on E inside Step 2.* φ and ε₁ depend on E; this is harmless, because in Step 3 the set E = Z (or E_f) is fixed before the shifts are chosen.
5. *Uniformity by gluing.* A cheaper proof (glue the counterexamples into one Sidon set and use the qualitative theorem of Mikheev and Hare) does not work: after gluing in independent coordinates the sets E_n become independent, and infinitely many of them have an intersection of measure 0. So Theorem 1 is not a formal consequence of the known qualitative theorem.
6. *Numerical search* (`code_audit_A/small_ball_unions.py`; evidence only): minimum of ∫_E|f|², ‖f‖ = 1, for spectra that are unions of two linearly independent sets in ℤ^t (translate, cycle, tree, 4-regular graph, random vectors), alternating minimization on samples of 𝕋^t. For μ(E) = ½ all minima found are between 0.047 and 0.125, for μ(E) = ¼ between 0.005 and 0.031, for 7 to 56 frequencies, without a decay in the dimension (for the largest sizes the local search gives larger values, so these are only upper bounds of the true minima). No sign of a counterexample to (D_{1/2}).

**Verdict on Part A.** Theorem 1 (and k Sidon sets): VALID WITH FIXES (F3–F7, all minor). Theorem 2: VALID WITH FIXES (F4, F6). Consequences for N132, N233, N127: VALID WITH FIXES (F1, F2b); the sentence on the "smallest open case" is false. Example in 𝔽_q²: the computation is VALID; the conclusion "connectedness is essential" is INVALID for Theorem 1 and unproved for Theorem 2 (F2).

## 2. Part B, line by line

**Theorem of Akhtari and Vaaler.** Read (arXiv:1810.12413v1, Theorem 1.1, Corollary 1.1, proof in Section 2): |c_j| ≤ C(N,j)·exp∫_𝕋log|f| for f = Σ_{j≤N}c_je(m_jt), m_0 < … < m_N integers, f ≢ 0 (zero coefficients are allowed: "a sum of at most N+1 distinct characters"). The proof (Mahler's M(P') ≤ deg P·M(P) for P and for the reversed polynomial, induction, Pascal's rule) was checked; correct. 1500 random sparse polynomials: the largest value of |c_j|/(C(N,j)M(f)) is 1.000000 (attained in degenerate cases), never more.

**Consequence 1.** Σ|c_j| ≤ 2^N exp∫_𝕋log|f|, and log|f| ≤ L = log Σ|c_j| pointwise, so mL ≤ N log 2+∫_Flog|f|. Correct for every sign of L. *Numerics* (`code_audit_A/consequence1.py`): for given m the worst F is the sublevel set of |f|. With ρ = (left/right)^{1/N} the maxima over random sparse polynomials (N ≤ 8, degree ≤ 60) are 0.986, 0.954, 0.862, 0.576, 0.127, 0.012 for m = 0.9, 0.75, 0.5, 0.3, 0.155, 0.1; after a local search 0.974, 0.891, 0.566 for m = 0.9, 0.5, 0.3 (for m = 0.75 the local search stopped at a poor local maximum, 0.687, below the random one). For (1+z)^N the exact value is ρ = 2^{1−1/m}exp(Cl₂(πm)/(πm)) = 1 (m = 1), 0.9913 (¾), 0.8958 (½), 0.579 (0.3). So the inequality holds and is nearly sharp for m ≥ ½. (A first run gave ρ = 1.0095 at m = 1; this was an artefact: a zero of f on a point of the integration grid. With shifted grids and with the exact Mahler measure it disappears.)
Comparison with 16e/(πm): 2^{1/m} < 16e/(πm) if and only if m > 0.1541; the text says "when m > 0.155", correct.

**Consequence 2.** *Reduction to supp f ⊂ E:* if ∫_Σ|f̂|² ≤ C'∫_{ℝ∖Σ}|f̂|² for supp f ⊂ E, then cos²α = ‖P_ΣP_E‖² ≤ C'/(1+C') and C = 1/(1−cos α) ≤ 2(1+C'). Correct.
*Scaling:* |E||Σ| is invariant; |E| = ½, |Σ| = 2|E||Σ|. *g_v:* f ∈ L² with support of measure ½ is in L¹, so g_v ∈ L¹(𝕋) and f̂ is continuous; ĝ_v(m) = v^{−1}f̂(s₀+m/v) (checked also numerically, `dilation.py`). g_v ≠ 0 only on (E/v) mod 1, so |F_v| ≥ 1−|E|/v ≥ ½. Correct.
*Number of frequencies.* For m ≠ 0 substitute y = m/v: the mean over v of 1_Σ(s₀+m/v) is η^{−1}|m|∫_{|m|/(1+η)≤|y|≤|m|}1_Σ(s₀+y)dy/y²; summing over m, for given y the sum Σ|m| over |y| ≤ |m| ≤ (1+η)|y| is ≤ (1+η)|y|(1+η|y|). Hence the mean number is
 ≤ 1+(1+η)∫_{Σ−s₀, |y|≥1/(1+η)}(1+1/(η|y|))dy ≤ (1+η)|Σ|+1+C_η log(2+|Σ|) ≤ (1+2η)|Σ|+C'_η.
The logarithm is hidden in the constants of the text; it is absorbed. The same computation gives the mean of Σ_{m: s₀+m/v∉Σ}|ĝ_v(m)|² ≤ (1+η)(1+(1+η)/η)ε², m = 0 is not in this sum because s₀ ∈ Σ. Test with Σ = ∪[k−0.05,k+0.05], 1 ≤ k ≤ 400: 400 frequencies for v = 1, on average 45 for η = 0.05 and |Σ| = 40. Correct.
*Choice of v:* Markov with probabilities 1/(1+η) and < η/(1+η). Correct. *Conclusion:* p has N+1 ≤ (1+C'η)|Σ|+C_η terms with integer frequencies and p = −(g_v−p) on F_v; Consequence 1 with m = |F_v| ≥ ½ and Jensen: Σ|c_j| ≤ 2^{2N}√2‖g_v−p‖₂. |f̂(s₀)| = v|c_0-term| ≤ (1+η)Σ|c_j|. Integrate over s₀ ∈ Σ: ∫_Σ|f̂|² ≤ C_η|Σ|2^{4N}ε², 4N log 2 ≤ (1+C'η)·8 log 2·|E||Σ|+C_η, and the factor |Σ| is absorbed in e^{δ|E||Σ|}. **The exponent 8 log 2+δ is correct.** With |E| = α: (2 log 2)/(α(1−α)), minimal at α = ½. Correct.

**Is 8 log 2 the best that is available?** I looked for a better bound in Nazarov's own later paper, which the text does not mention: *Complete version of Turán's lemma for trigonometric polynomials on the unit circumference* (Oper. Theory Adv. Appl. 113 (2000), 239–246; I read the full author's preprint of 1995): ∫_E|p|² ≥ e^{−Anμ(𝕋∖E)}∫_𝕋|p|² for μ(E) ≥ ⅓ and n terms. In the scheme above it gives κ* ≤ A. But A is fixed in his proof by the range ⅓ ≤ μ(E) ≤ ⅔ and must be ≥ max 2log(14e/t)/(1−t) = 24.3 ("A ≥ 30, say"); if the Akhtari–Vaaler bound is used in that range, the same induction gives A = max_{⅓≤t≤⅔}2 log 2/(t(1−t)) = 9 log 2 = 6.24 > 8 log 2. So 8 log 2 = 5.545 stays the best upper bound I know. The paper should be quoted (**Fix F8**).

**Verdict on Part B:** Consequence 1 VALID; Consequence 2 (B2) VALID; "κ* ∈ [π, 8 log 2]" VALID (lower bound: two intervals, sheet N131). N130, N134: [N93, Corollary 2.3] is Theorem 2.2 applied to E = {|f| > Φ(a)}, Σ = {|f̂| > Ψ(b)}, so ∫_a^∞Φ²+∫_b^∞Ψ² ≥ A_δ^{−1}e^{−(8 log 2+δ)ab}‖f‖²; VALID, but the factor 1/130 has to be replaced by 1/A_δ too (**Fix F9**: say this), and the threshold 33 for B^{1/p}B'^{1/p'} becomes 4 log 2 = 2.773. The open problems N130, N131, N134 themselves are not settled.

## 3. Part C, line by line

Hypothesis: for every finite J and all b_j > 0 (j ∈ J) some y ∈ X has ‖y‖ ≤ C(Σ_Jb_j²)^{1/2}, |(y,ψ_j)| ≥ b_j on J.
*Order of the choices.* N_0 = 0, N_1, y⁰, N_2, y¹, N_3, y², …: N_k is chosen after y^{k−2} and before y^{k−1}; y^k is chosen after N_{k+1}. Y_k = Σ{y^i: i ≤ k−2, i ≡ k mod 2} (Y_0 = Y_1 = 0) is known when N_k is chosen. The data for y^k are b_j = (1+ε)a_j+|(Y_k,ψ_j)| > 0, N_k < j ≤ N_{k+1}; the triangle inequality in ℓ² gives the stated bound for ‖y^k‖ with sums over all j > N_k, which does not depend on N_{k+1}. Both tails tend to 0 as N_k → ∞ (Σa_j² < ∞; Bessel for Y_k ∈ X ⊂ L²). So ‖y^k‖ ≤ ε2^{−k−1}min(1, min_{j≤N_{k−1}}a_j) for k ≥ 1 is possible (for k = 1 the inner minimum is over the empty set). Correct; here a_j > 0 for all j is used.
*Norms.* ‖F‖ ≤ (1+ε)C|a|₂+ε(2^{−3}+2^{−5}+…) = (1+ε)C|a|₂+ε/6; ‖F'‖ ≤ ε(2^{−2}+2^{−4}+…) = ε/3. X is complete, the series converge absolutely. Correct.
*Lower bound.* N_k < j ≤ N_{k+1}, G = Y_k+y^k+Σ_{i≥k+2, i≡k}y^i. For these i, j ≤ N_{k+1} ≤ N_{i−1}, so |(y^i,ψ_j)| ≤ ‖y^i‖₂ ≤ ‖y^i‖_X ≤ ε2^{−i−1}a_j, sum ≤ εa_j/6. So |(G,ψ_j)| ≥ (1+ε)a_j−εa_j/6 ≥ a_j. Correct.

*What it means.* Equivalently: 0 is not a weak* cluster point of (ψ_j/a_j) in X*, and two functionals are enough to separate it; the second one can be arbitrarily small in norm. The remark on Kadets' paper is correct (it is about weak cluster points, that is, finitely many functionals). The two functions cannot simply be combined: for F+λF' the bad set of λ for the index j has measure of order (|(F+λF',ψ_j)| < c_ja_j) c_j², and one would need Σc_j² < 1, which only gives right sides c_ja_j ∈ ℓ¹, where Ball's plank theorem already suffices. So N142 (one function) stays open, as the text says.

**Verdict on Part C: VALID** (no fix needed).

## 4. Blind statements (`blind_statements_A.md`, md5 63857fa1843f7e02ee0c4b9e263b6c81)

| Statement | True? | Formulation |
|---|---|---|
| A1, A2 | yes (Sections 1.1–1.5; A1 also by Section 1.8) | correct; infinite spectra and non-metrizable G are covered |
| A3 | yes | correct; the class 𝓔(A) with ‖H_φ‖_q is equivalent to the version with ‖H_φ‖_{2q} used in the proof (apply it for 2q) |
| A4 | yes, from A2 with S = 1, k = ⌈1/β⌉ and Horn's theorem | correct; 0 ∉ M follows from the rank condition |
| A5 | the displayed statement is true; its first sentence is not justified | "Connectedness of G cannot be replaced by 'Γ has no elements of small order'" is true for the one-spectrum theorem with R(Λ) ≤ R, **false for A1, A2** (Theorem 1′ in 1.8) and undecided for A3. Write: "In [N93, Theorem 3.6] (one spectrum, constant depending on R(Λ) and μ(E)) connectedness of G cannot be replaced by …" (**Fix F2**, same wording in the blind file) |
| B1 | yes | correct (for f ≡ 0 both sides are 0) |
| B2 | yes | correct |
| C1 | yes | correct |

The hint list of Part A allows Bourgain's paper; a blind reader should be told that the theorem is condition (4) of the theorem in Section 2 and that 0 has to be excluded.

## 5. Literature

Searched on 29 December 2026: web search, OpenAlex (citing works of Hare 1988: 4, Fournier 1987: 3, Mikheev 1975: 19, Bourgain 1985: 45, Akhtari–Vaaler 2019: 3; recent titles with "Sidon"), Zenodo, arXiv; key words uniform Zygmund / Cantor–Lebesgue theorem, strict 2-associatedness, sets of positive measure + Sidon, small ball + Sidon, quasi-independent, annihilating pairs, Mahler measure + Turán, plank + coefficient problem.

**Theorem 1.** *Not found in print.* What exists:
- Qualitative: Mikheev 1975 (Λ(p), p > 2, on 𝕋), Fournier 1987, Hare 1988 (Theorem B: uniformizable Λ(2) sets on every compact abelian group, X_0-subtransversality needed only for finite subgroups; read), Bonami 1970, survey of Bonami and Demange 2006 (Theorem 2.12; read). In all of them the constant depends on E: 1_E is approximated by a trigonometric polynomial and the gaps of Λ are compared with its degree.
- Uniform in μ(E): [N93, Theorem 3.6] for R(Λ) < ∞; Kovrizhkin 2003 and Saucedo–Tikhonov 2026 build on it; Nazarov, Nishry, Sodin, St. Petersburg Math. J. 25 (2014), 467–494 (arXiv:1301.0529), Theorem 1.1: ∫_Q|f|² ≤ exp(C log⁶(2/μ(E)))∫_E|f|² for Rademacher Fourier series Σa_kξ_ke(kθ), that is, for one special quasi-independent set in the dual of {±1}^ℤ×𝕋. **This should be cited**; it is the only uniform result for a Sidon set that I found, with a rate.
- Distribution of Sidon sums: Pisier; Asmar and Montgomery-Smith 1993 (upper tails; small values on a set of measure 1−c not controlled); Fan and Zhang 2005 (abstract read; constants depend on the compact set).
- **Z. Wang, preprint of 28 December 2026** (DOI 10.5281/zenodo.25705938): Gaussian variance mixtures as the only limits of Sidon sums with small coefficients. The text says "abstract read; nothing on small balls". The statement on small balls is indeed not there, but the paper gives, with Nazarov's Turán lemma and Hare's theorem, a second proof of Theorem 1 (1.8 above). Any paper must cite it and say this (**Fix F10**).
- Other December 2026 preprints on Fourier-analytic Sidon sets (dichotomy problem, Bohr closure, sign sequences; abstracts read) contain nothing of this kind.
Verdict: Theorem 1 NEW AS FAR AS I CAN TELL, with a very close neighbour of the same week.

**Theorem 2** (class 𝓔(A)); **(D_β) for β ≤ ½**: not found. NEW AS FAR AS I CAN TELL. (For unions of ≤ k arcs the bound is in the project paper on N132, item (iv) of the sheet.)

**Consequence 1 / exponent 8 log 2.** The tool is known (Akhtari–Vaaler 2019; before: Dobrowolski–Smyth 2017; Mahler for full polynomials). Its three citing works are in number theory; no connection with the Amrein–Berthier–Nazarov inequality was found, and no better exponent than Nazarov's 10.6 in papers up to December 2026 (D'Ancona–Fiorletta 2025, Jaming and co-authors 2025, Limani's lecture notes 2026, all with unspecified constants). Nazarov 2000 has to be quoted, see the end of Section 2. NEW AS FAR AS I CAN TELL, elementary.

**N142 with two functions.** Not found; elementary gliding-hump argument. V. Kadets 2004 (read) characterizes norms of sequences with weak cluster point 0; no statement of this type.

## 6. What is settled on the sheets, what stays open

| Sheet | New (after the fixes) | Still open |
|---|---|---|
| N132 | C(E,Λ_1∪Λ_2) ≤ F(S,μ(E)) for **all** E of positive measure if both spectra have Sidon constant ≤ S (any fixed number of spectra; no hypothesis on R(Λ_i)). For all spectra with R(Λ_j) ≤ R: a bound for all E in a class 𝓔(A). (D_{1/2}), a consequence of a positive answer to N132 for two spectra with R ≤ 1, is now proved, so it can no longer produce a counterexample. No explicit bound. | The question itself for μ(E) ≤ ½, in both forms; the sheet's "smallest open case" (two B₂-sets) and its test case (a finite B₂-set and a displaced copy). A sequence of counterexamples must have Sidon constants → ∞ and sets E_n outside every class 𝓔(A). |
| N233 | (D_β) for every β > 0, β* = 0: with probability → 1 the inequality holds for all E and all P with at most (log n)^{1/3} terms, for every p < 1 (item (ix)); by 1.9 even for at most C log n terms, for every C. The conditional negative alternative of (ix) disappears. The sentences "β* … is not known; (D_β) is open for every β ≤ ½" have to be changed. | The question itself: polynomials with more than C log n terms and general sets E. |
| N127 | A uniform bound in μ(E) without a rate for all sets with bounded Sidon constant. This does not decide any implication on the sheet. | Everything listed there; in particular K_q(Λ) < ∞ for Sidon sets (part (i) for sets that are Λ(p) for all p). |
| N131 | κ* ≤ 8 log 2 = 5.545 instead of 10.6. | Is κ* = π? |
| N130, N134 | The two-sided statement [N93, Corollary 2.3] with 8 log 2+δ, A_δ in place of 66, 130; threshold 4 log 2 in place of 33. | The one-sided and semi-one-sided questions of these sheets. |
| N142 | Under the hypothesis of the problem two functions F, F' suffice, the second one of norm ≤ ε. | Is one function enough? |

None of the results settles a sheet completely. The labels may be changed only after the blind reconstruction.

## 7. List of fixes (all specified; none changes a proof idea)

- **F1 (false sentence).** Delete in 1.9 "They settle what the sheet N132 calls 'the smallest open case'". Replace by: "They settle N132 for spectra with bounded Sidon constants. The sheet's smallest open case, two B₂-sets, is not settled." In the consequence for N132 say "Sidon constants at most S, bound depending on S and μ(E)"; the appendix is right as it stands.
- **F2 (overclaim).** The example in 𝔽_q² concerns Nazarov's one-spectrum theorem only. Delete "So connectedness (small shifts) is essential, not only the absence of small torsion" and, in Remark (ii), "It cannot be replaced by 'the limit group is torsion-free'"; use the wording in 1.7. For Theorem 1 the opposite is true (1.8). Same change in the heading of A5 in `blind_statements_A.md`.
- **F2b.** In the summary of the consequence for N233 add "with probability tending to 1"; optional: replace (log n)^{1/3} by C log n with the proof in 1.9.
- **F3.** (K2): assume 0 ∉ Λ or write p(D) ≥ δp(Λ∖{0}); in Step 2 add "p({0}) ≤ 1/N". Cite as "Theorem of Section 2, condition (4)", not "Theorem 2"; the uniformity in S is explicit in Lemmas 1 and 3 of that paper.
- **F4.** (K3): replace the bracket by the reduction through π: G → 𝕋^d and closed one-parameter subgroups of 𝕋^d, with the small-ball form of the inequality (1.1). Restriction to one-dimensional closed subgroups of G is impossible in general (solenoids).
- **F5.** (K4) for unions of k Sidon sets: n = C₁kS².
- **F6.** Step 2: ε₁ = min(η⁴, m'/4), because the internal measure is known only up to infinitesimals.
- **F7.** Step 2(b): write out the limit κ → 0 with the tail Σ_{r∈𝔥∖𝒫_κ}|°M_lj(r)| → 0 (display in 1.3).
- **F8.** Part B: quote Nazarov 2000 and say that its constant does not give a better exponent.
- **F9.** N130, N134: the constant 1/130 is replaced by 1/A_δ.
- **F10.** Cite Nazarov–Nishry–Sodin 2014 and say what follows from Wang's preprint (second proof).
