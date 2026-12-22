Curated by Paata Ivanisvili

# Hostile audit A: `targets/large-spaces-2/constructor_A.md` (problems N141, N142, N139)

Tuesday 22 December 2026, 00:06 PT. Audited file: md5 7917d7de2d61d227a11ff881c157e2e5. No `blind_*` file of the target was read. Read before the audit: the three sheets, `paper/large-spaces`, `targets/large-spaces/*` (first pass), the source
[N97] = F. L. Nazarov, *The Bang solution of the coefficient problem* (the author's file `coe.tex`, 989 lines, complete). Code and outputs: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Lemma A | **VALID** | standard |
| Theorem 1 (complex, predual 2-uniformly PL-convex) | **VALID** | new as far as I can tell in this generality; known for L¹ and for L² (see 5) |
| Example (L¹ is 2-uniformly PL-convex, k = 1/2) | **VALID** | known (Davis–Garling–Tomczak-Jaegermann 1984) |
| Theorem 1' (real, norm of power type 2) | **VALID** | as Theorem 1 |
| Corollary 1 | **VALID**; the summary at the top of the file omits a hypothesis (F1) | as Theorem 1 |
| Theorem 2 (hereditary (D)) | **VALID**; the hypothesis is much stronger than it looks (F4) | elementary, new as far as I can tell |
| Theorem 3 (almost largeness) | **VALID** | Step 1 is in the first pass; the theorem is new as far as I can tell, elementary |
| Lemmas B, B', Theorem 4 (characters) | **VALID** | known argument; it is already on the sheet N142 (F5) |
| Lemma C, "Conclusion", Theorems 5 and 6 | **VALID** | new as far as I can tell |
| Theorem 7 | **VALID** | (a) is Nazarov's; (b) new as far as I can tell |
| "N141/N142/N139: PARTIAL" | correct; none of the three questions is answered | – |

I found no gap in any proof. All fixes concern scope, credits and wording for the sheets (Section 8). Section 6 contains a strengthening found during the audit (Theorem A; author: the auditor; it needs a second reader before it is used).

## 2. The proofs, line by line

**Lemma A.** Correct; ( , ) is bilinear, |∫fψ| ≤ ‖f‖_2‖ψ‖_2. The remark for real ψ_j (‖Σ(u_j+iv_j)ψ_j‖² = ‖Σu_jψ_j‖²+‖Σv_jψ_j‖²) is correct and is used later without comment (a real Bessel system is a complex one with the same constant).

**Theorem 1.** Correct.
- Existence of the maximum: finite torus, continuity. z = y−ζ_jh does not depend on the phase of the j-th term; z+e^{it}h is a competitor for every t. So ‖z‖²+k‖h‖² ≤ mean ≤ ‖y‖².
- One functional y* for all j. ‖z‖ ≥ |y*(y)−ζ_ja_jy*(x_j)| ≥ ‖y‖−a_j|y*(x_j)|. Division by ‖y‖+‖z‖ ≤ 2‖y‖ and ‖y‖ ≤ M(Σa_j²)^{1/2} are right. Only coordinatewise maximality is used, so a local maximum suffices (used in the numerical test).
- Indices with a_j = 0 may be dropped. Countable families: a weak* cluster point of a *sequence* need not be a limit of a subsequence, but the text uses only cluster points of the numbers y*_n(x_j). Correct.
- k ≤ 1 automatically (z = 0). Order check: for Y = ℂ the theorem gives β/2, the truth is β.

**Theorem 1'.** Correct. G(t) = ‖y−th‖²−st²‖h‖² is midpoint convex: s((t_1−t_2)/2)²+s((t_1+t_2)/2)² = s(t_1²+t_2²)/2. The lower bound g(t) ≥ (y*(y−th))² ≥ ‖y‖²−2t‖y‖y*(h) holds for all real t. Convexity on [0,2] and t → 0 give ‖y−2h‖² ≥ ‖y‖²−4‖y‖y*(h)+4s‖h‖². With ‖y−2h‖ ≤ ‖y‖ the claim follows.
Sharp for Hilbert space (s = 1). For Y = L^q, 1 < q ≤ 2, s = q−1 (Ball–Carlen–Lieb), so the constant degenerates as q → 1.

**Corollary 1.** Correct. ‖Σc_jx_j‖ is the supremum over the ball of Y*, and J is onto, so M = C_0. (D) with b = e_j gives ‖x_j‖ ≥ c/C_0. λ = kc²/(2C_0³), ‖F‖_X ≤ C_0/λ. J must be linear over the scalar field.
*Remark.* (D) enters only through inf_j‖ψ_j‖_{X*} ≥ c. So in this class (D), largeness, and Nazarov's "trivial necessary condition" inf_j‖ψ_j‖_{X*} > 0 are equivalent. This should be said on the sheet.

**Example.** Σ|g_n|² ≥ 1+ρ²/4 (n = 0, 1); ρ = 1 by continuity; for ρ > 1, ρ²+½ ≥ 1+ρ²/2. The passage to L¹ uses Cauchy–Schwarz in t, Fubini and the triangle inequality for ∫(|z|,|h|/√2). Correct. So F = 4β^{−2}y*, as stated.

**Theorem 2.** Correct. (5.1): the part of J_n where |(f_n,ψ_j)| < ca_j/(2α_n) contributes at most cα_n/2; then Cauchy–Schwarz with Σ|(f_n,ψ_j)|² ≤ 1. The coefficient (G,ψ_j) is changed only while j ∈ J_n, because f_n ∈ X_{J_n}. α_{n+1}² ≤ (1−c²/4)α_n², and the sum of the norms is ≤ 32c^{−3}. Completeness of X is used once. b may have infinite support; for finitely supported b only an arbitrarily small loss occurs.

**Theorem 3.** Correct.
- Step 1: D = (closure of K) − ℝ^n_+ is closed (compact plus closed). A separating v has v_j ≥ 0 because D is unbounded below in each coordinate. (D) with b = v gives sup ≥ c. The passage from the closure of K to K costs (c/2)a_j and needs min a_j > 0.
- Step 2: S_1 by Chebyshev from Σa_j²E r_j² ≤ 1; Paley–Zygmund with factor ½; (1−c'²s/16)^N ≤ s/8.
- Step 3: for complex ξ, η the set {t ∈ ℝ : |tξ+η| < a_j} is the intersection of a line with a disc of radius a_j/|ξ|, hence an interval of length ≤ 2a_j/|ξ| ≤ 4/c'. The choice of i as the smallest good index depends only on the f_i, so t_i is independent of it. The expected mass of the exceptional set is ≤ s/4; total mass ≤ s/2.
- NT ≤ C_1c^{−3}s^{−2}log(2/s) with C_1 = 17·32·8·3: checked (c' ≤ ½, so the ceiling costs a factor 17/16). Countable systems: checked.
- Completeness is not used: the theorem holds for every normed X. This is consistent with the trivial counterexample span{ψ_j} to the normed version of N141.

**Lemma B.** Correct: the vector-valued Riemann integral exists because w ↦ F_N(·w̄) is continuous; g∗F_N lies in the finite-dimensional space E = X ∩ span{z^k : |k| ≤ deg g}; all norms on E are equivalent and E is closed in the span. F itself need not lie in X.

**Lemma B'.** Correct. Slopes: −η/m_0, then −2^{−i−1}/(m_{i+1}−m_i); the conditions m_1−m_0 ≥ m_0/η and m_{i+1}−m_i ≥ m_i−m_{i−1} are more than enough. Zygmund V (1.5) gives a non-negative integrable function with k^(0) = 1+η.

**Theorem 4.** Correct. (Λ may be any subset of ℤ; w_n → ∞ is needed only on Λ.) C' > C with the factor (1+η)² checked.

**Lemma C.** Correct; this is the main technical step.
- V_n = 2K_{2n−1}−K_{n−1} has the stated multiplier; T_n is symmetric for the bilinear pairing because the multiplier is even; (8.1) counts 4n−1 frequencies.
- Order of choices: J_t is chosen after n_1,…,n_{t−1}, and n_t after J_t. In (ii) and in the second sum of (i) one needs (8.2) with t−1 in place of t, that is, the tails beyond J_{t−1} for the frequencies n_s, s ≤ t−2. These n_s are chosen before J_{t−1}. No circularity.
- (i): V_n^(k) is nondecreasing in n, so the multiplier of D_t has values in [0,1]; it lives on n_{t−2} < |k| < 2n_{t−1} (t ≥ 3). For t' ≥ t+2 the supports are disjoint because n_{t'−2} ≥ n_t ≥ 2n_{t−1}. Factor 2 for the overlap; 2^{1/2}+96^{−1/2} = 1.517 < 2.
- (ii): 8θ²+4/3 ≤ 1.46 ≤ 2.
- (iii): w_{t−1} = θW_t is the reason for the choice of w_t; the error is ≤ (θ/2)W_1a'_j = a'_j/2; for s ≤ t−2 the bound is built into a'_j. Checked, also for t = 1.
- Numerical test for finite pieces of systems with overlapping spectra (`check_lemmaC.py`): (i) ≤ 0.86, (ii) ≤ 0.19, error ≤ 0.08 of the allowed size.

**Conclusion, Theorems 5 and 6.** Correct. The point to attack is the order of the constants: R = 2C_*, C_* = max{C,1} depends only on the *class* (β or c), and the perturbed systems depend on R and on (a_j). Since the class constant holds for all perturbed systems, there is no circularity. ∫|ψ~_j|/(1+2θ) ≥ 0.7β and the constant 3c/5 for (D) are right. ‖G‖_X ≤ 3RW_1 = 6C_*/θ.
U(𝕋) is a homogeneous Banach space in the sense used: checked for the definition with independent limits n → −∞, m → +∞ (then trigonometric polynomials are dense). For real F: T_n preserves real functions, so Theorems 5 and 7 hold with real F in hypothesis and conclusion.
*Consistency test.* For X = C(𝕋) the finite statement follows from L^∞, and Theorem 5 gives [N97], Part 3 for T = 𝕋 by a new route.

**Theorem 7.** Correct. (a) is [N97], Part 1 (Lemma 2.1 of the first paper). (b): P_d does not increase ‖·‖_U (a partial sum of P_dF is a partial sum of F); M_n > d_n, so |g|² has no frequency 2M_n; the spectra {| |k|−M_n | ≤ d_n} are pairwise disjoint; 2^{1/2}·2/π = 0.90 > ½; multiplication by z^M is an isometry of U(𝕋) because the norm uses all partial sums Σ_{k=n}^m. All used correctly.
The proof works verbatim for the space U^∞ of functions with bounded partial sums. For finite systems a solution in U^∞ gives one in U(𝕋) with a constant larger by any factor > 1 (replace F by P_dF, d large). With Theorem 5: the question, asked for all β, has the same answer for U(𝕋) and U^∞.

**Remarks in Section 8 of the report.** Remark 1 (compact metrizable abelian groups) is plausible and easy, but it is not proved; it should not go on a sheet. Remarks 2, 3: fine.

## 3. Numerics (evidence only)

`check_thm1.py`: for ℓ_1, ℓ_1.3, ℓ_2 (complex), the trace class S_1^3 and real ℓ_q, q = 1.05, 1.3, 1.7, 2, with random, sparse and nearly parallel vectors, the guaranteed inequality at coordinatewise maximal phases (signs) holds in all runs; the smallest quotient true/guaranteed is 2.0 (Theorem 1) and 1.000 (Theorem 1', q = 2, attained). `check_lemmaC.py`: see above.

## 4. What the first pass already contains

| New claim | First pass (`paper/large-spaces`, N141, N142) |
|---|---|
| Theorem 1, 1' for L², L^q | Theorem 1.6(b), (c) (real scalars, from Nazarov's theorems, with the better constant 5d^{−2} uniformly in q). The general statements are not there |
| Corollary 1: passage to infinite systems | contained in Theorem 1.7(a) (closed coefficient bodies) |
| Theorem 2 | not there. For finite systems it is new; for infinite systems it also follows from its finite form and Theorem 5.3 (sections principle) |
| Theorem 3, Step 1 | Lemma 3.1(b) (domination by convex combinations). Steps 2, 3 are new |
| Theorem 4 | not in the paper, but on the sheet N142, "The characters: yes, by convolution" (added in the second literature sweep), with proof |
| Theorems 5, 6 | not there |
| Theorem 7(a) | Lemma 2.1 |
| Theorem 7(b) | not there. (`targets/u-large-bessel/NOTE.md`, (A6), notes the opposite, easy remark: for finite systems U and the space of bounded partial sums give the same question) |

*A consequence that the report does not state:* Theorem 6 and Proposition 3.5 of the first paper give: if the finite-dimensional question FD-Q3 has a positive answer, then N141 is true for every homogeneous Banach space on 𝕋 and every Bessel system. So for these spaces the infinite-dimensional half of N141 disappears. (Complex X: the real FD-Q3 implies the complex one. View K ⊂ ℂ^m as a body K_ℝ in ℝ^{2m}.
For weights b_j, b'_j of the real and imaginary parts take f from (D) for (b_j²+b'_j²)^{1/2} and average over e^{iθ}f: d(K_ℝ) ≥ (2/π)d(K). A solution for (a_j/√2, a_j/√2) has modulus ≥ a_j. So L(K) ≤ φ*(2d(K)/π).)

## 5. Hostile points on scope; literature

1. **Scalars.** The source and the sheets N139, N141 speak of real functions ψ_j. Theorem 1 gives a *complex* functional even if all x_j are real. For real F the answer is different: [N97], Part 2, Remark 1 (real order β^{−2}), against the complex plank theorem below. As shown in Section 4, the real form of N141 implies the complex form; the converse is not known. So Theorem 1 is a result on the complex form of N141.
For real scalars only Theorem 1' is available; it does not contain L^∞, nor L^p uniformly in p, nor von Neumann algebras. "This contains the three classes known before" (Section 9 of the report) is true for complex scalars only.
2. **Hilbert spaces.** For complex Hilbert spaces more is known: K. Ball, *The complex plank problem*, Bull. London Math. Soc. 33 (2001), 433–442, Theorem 2: for unit vectors v_j and Σt_j² = 1 there is a unit vector z with |⟨v_j,z⟩| ≥ t_j for all j; no upper 2-estimate is needed. Hence L(K) = 1/d(K) for all complex ellipsoids. To be credited.
3. **L¹.** For real L¹ with the upper 2-estimate in L¹ only, the statement is Theorem 12 of K. Ball's chapter in the Handbook of the Geometry of Banach Spaces I (2001) (Nazarov's theorem and a change of density). So for Y = L¹ Theorem 1 is a short proof of a known fact.
4. **Convexity inputs, checked at the source.** Davis–Garling–Tomczak-Jaegermann, J. Funct. Anal. 55 (1984), 110–150: Corollary 4.2 (L^p, 1 ≤ p ≤ 2) and Theorem 4.3 (dual of every C*-algebra; Haagerup), with the same definition; also: a complex Banach lattice has an equivalent 2-uniformly PL-convex norm if and only if it has cotype 2, and L¹/H¹_0 has cotype 2 but no such norm
(taken from the review Zbl 0552.46012 and from arXiv:1701.03823, Section 5, which quotes the numbers; the paper itself was not accessible). Bourgain–Davis, Trans. Amer. Math. Soc. 294 (1986), 501–515, read: definition (3.2), p. 511, is the definition of the report with k = ρ²; Theorem 3.2, p. 512: L_1/Y can be renormed in this way for every reflexive subspace Y ⊂ L_1.
Lust-Piquard, J. Funct. Anal. 149 (1997), 352–376, read: Theorem 5 is for finite traces, needs the Bessel inequality in L²(τ), constant 16C²β^{−3}, and for hermitian A_j and real a_j the solution is hermitian. Theorem 1 removes the trace and the L² inequality, but its functional is not hermitian.
5. **Johnson's answer** (MathOverflow 22587): equal weights, biorthogonal functionals of norm 1, Y* of type 2. With biorthogonal functionals of bounded norm and Y* of type 2, random signs give the result for all weights. Theorem 1' needs no biorthogonal functionals, but asks for martingale type 2 of Y* (stronger than type 2 in general).
6. **Searches** (21–22 December 2026): arXiv (PL-convex 2 hits, "plank" with "cotype" 1, plank theorem 10, plank problem in math.FA 6, "coefficient problem" with Nazarov 0, upper 2-estimate 0, homogeneous Banach space on the circle 1, complex uniform convexity 3); an unrefereed preprint server, 9 queries (1 hit, on dissections of triangles); the 61 works listed as citing Ball's complex plank paper (titles); Verreault's survey (§5.3);
Crossref (3 queries); 8 web searches. No version of Theorems 1, 1', 2, 3, 5, 6, 7 was found. zbMATH and the citation lists of the 1984, 1986 and 1997 papers were not available tonight; the second sweep had searched zbMATH ("plank problem", "coefficient problem", "solid hull") with the same result.

## 6. A strengthening (Theorem A). Author: the auditor. Not yet checked by a second reader

Corollary 1 needs X ≅ Y* and ψ_j represented in Y, and for real scalars it does not even contain L^∞. Both restrictions can be removed. The argument of [N97], Part 3 (from L^∞ to C(T)) works in general.

**Setting.** X is a real or complex Banach space, x_1, x_2, … ∈ X*, ‖Σc_jx_j‖ ≤ M(Σ|c_j|²)^{1/2} for finitely supported scalars c_j, ‖x_j‖ ≥ β > 0, and Z is the closed linear span of the x_j in X*.

> **Theorem A.** Suppose that, with constants C_0:
> (a) (complex scalars) Z is isomorphic to a 2-uniformly PL-convex space (constant k); or
> (b) (real scalars) Z is isomorphic to a subspace of some L¹(ν), or to a space whose norm is 2-uniformly convex (constant s).
> Then for all b_j ≥ 0 with Σb_j² ≤ 1 there is F ∈ X with |x_j(F)| ≥ b_j for all j and ‖F‖ ≤ Cβ^{−2}, where C depends only on M, C_0 and k (or s).

*Consequences.* For x_j = (·,ψ_j), (ψ_j) a Bessel system: in the cases (a), (b), X is large if and only if (D) holds, if and only if inf_j‖ψ_j‖_{X*} > 0. So N141 and N142 have positive answers whenever the closed span of the ψ_j in X* is of this kind; no duality, no homogeneity, no representation in a predual.
Complex scalars: every X with X* isomorphic to a 2-uniformly PL-convex space: C(T), every C*-algebra, every X whose dual is a complex Banach lattice of cotype 2. Real scalars: every X with X* isomorphic to a subspace of L¹, in particular every quotient of a C(K)-space and every L¹-predual. This contains the theorems of [N97] for L^p, 2 ≤ p ≤ ∞ (L^q embeds isometrically in L¹ for 1 ≤ q ≤ 2), and for C(T), with constants that do not depend on p.

**Lemma W.** Let W : Z → ℝ be convex, with Lipschitz constant L on {z ∈ Z : ‖z‖ ≤ M+1}, and let κ > 0. For scalars a_j > 0, Σa_j² ≤ 1, let S' = {Σζ_ja_jx_j : |ζ_j| ≤ 1} and S = {Σζ_ja_jx_j : |ζ_j| = 1}. Suppose that for all such (a_j), all y = Σζ_ja_jx_j ∈ S and all j, with h = ζ_ja_jx_j:
(complex) (1/2π)∫W(y−h+e^{it}h)dt ≥ W(y−h)+κa_j²; (real) the function t ↦ W(y−th)−κa_j²t² is convex on [0,2].
Then for all b_j ≥ 0 with Σb_j² ≤ 1 there is F ∈ X with |x_j(F)| ≥ b_j for all j and ‖F‖ ≤ 4(L+1)/κ.

*Proof.* C_2 depends only on L. The tails of the sums are uniformly small, so S' is a norm compact convex subset of Z, ‖·‖ ≤ M on S', and S is the continuous image of a compact product.
*Step 1 (functions with gradients in X).* For every δ ∈ (0,1) there is V_δ(y) = max_{(f,c)∈G}(Re y(f)−c), y ∈ X*, G ⊂ X×ℝ finite, ‖f‖ ≤ L+1, with |V_δ−W| ≤ C_2δ on S'. Indeed, let E = span{x_1,…,x_n}, n so large that the sums Σ_{j>n}ζ_ja_jx_j have norm ≤ δ. For e ∈ E, ‖e‖ ≤ M, let ℓ_e be a subgradient of W|_E at e:
W(e') ≥ W(e)+ℓ_e(e'−e) on E, ℓ_e real-linear, ‖ℓ_e‖ ≤ L. ℓ_e = Re e*, e* linear over the scalar field, ‖e*‖ ≤ L. Since E ⊂ X* is finite-dimensional, E* = X/E_⊥, so there is f_e ∈ X, ‖f_e‖ ≤ L+1, with e'(f_e) = e*(e') for e' ∈ E (Helly). The function A_e(y) = Re y(f_e)−ℓ_e(e)+W(e) is ≤ W on E and equal to W at e.
Take the maximum of A_e over a finite δ-net of {e ∈ E : ‖e‖ ≤ M}; on E ∩ {‖·‖ ≤ M} it lies between W−2Lδ and W. Every point of S' has distance ≤ δ from this set, and all functions are Lipschitz with constant ≤ L+1.
*Step 2 (one functional).* Let δ_1 ≥ δ_2 ≥ … → 0, p_m = 1/(m(m+1)), V = Σ_mp_mV_{δ_m}. V is finite, convex and continuous on X*. Let it attain its maximum over S at y = Σζ_ja_jx_j. Let (f_m,c_m) be a pair at which the maximum in V_{δ_m}(y) is attained, and F = Σp_mf_m ∈ X, ‖F‖ ≤ L+1. Fix j and h = ζ_ja_jx_j, and suppose that 4C_2δ_m ≤ κa_j² for all m ≥ m_j.
Complex case: let z = y−h. For every m the mean over t of V_{δ_m}(z+e^{it}h) is ≥ V_{δ_m}(z) (convexity), and for m ≥ m_j it is ≥ V_{δ_m}(z)+κa_j²−2C_2δ_m ≥ V_{δ_m}(z)+κa_j²/2. Since z+e^{it}h ∈ S, V(y) ≥ V(z)+κa_j²/(2m_j). Also V_{δ_m}(z) ≥ V_{δ_m}(y)−Re h(f_m), so V(z) ≥ V(y)−Re h(F). Hence a_j|x_j(F)| ≥ κa_j²/(2m_j).
Real case: for every m, V_{δ_m}(y−th) ≥ V_{δ_m}(y)−th(f_m). Let φ(t) = W(y−th)−κa_j²t². For ε = C_2δ_m: φ(0) ≤ V_{δ_m}(y)+ε, φ(1) ≥ V_{δ_m}(y)−h(f_m)−ε−κa_j², and φ(2) ≥ 2φ(1)−φ(0). So V_{δ_m}(y−2h) ≥ W(y−2h)−ε = φ(2)+4κa_j²−ε ≥ V_{δ_m}(y)−2h(f_m)+2κa_j²−4ε, which for m ≥ m_j is ≥ V_{δ_m}(y)−2h(f_m)+κa_j².
Summing, V(y) ≥ V(y−2h) ≥ V(y)−2h(F)+κa_j²/m_j, so again a_j|x_j(F)| ≥ κa_j²/(2m_j).
*Step 3 (choice of a_j and δ_m).* Enlarging the b_j we may assume b_j > 0, Σb_j² ≤ 2. Choose integers m_j ≥ 1, m_j → ∞, with Σm_j²b_j² ≤ 4, and a_j = m_jb_j/2. For each m only finitely many j have m_j ≤ m; let δ_m be the minimum of 1/(m+1) and of the numbers κa_j²/(4C_2+4) with m_j ≤ m. Then δ_m decreases to 0 and 4C_2δ_m ≤ κa_j² for m ≥ m_j. By Step 2, |x_j(F)| ≥ κa_j/(2m_j) = κb_j/4. The element (4/κ)F has the required properties. (Finite families: the same with m_j = 1.) ∎

*Proof of Theorem A.* (a) Let |||·||| be the norm, C_0^{−1}‖·‖ ≤ |||·||| ≤ C_0‖·‖ on Z. W = |||·|||², L = 2C_0²(M+1), κ = kC_0^{−2}β². (b), 2-uniformly convex norm: W = |||·|||²; t ↦ |||y−th|||²−st²|||h|||² is convex (proof of Theorem 1'), κ = sC_0^{−2}β².
(b), i : Z → L¹(ν) with C_0^{−1}‖z‖ ≤ ‖iz‖_1 ≤ C_0‖z‖: the functions g_j = ix_j satisfy ‖Σc_jg_j‖_1 ≤ C_0M|c|. By the little Grothendieck theorem (K. Ball, Handbook I, "Convex geometry and functional analysis", Theorem 16) there is φ ≥ 0, ∫φdν = 1, such that ‖Σc_jg_j/φ‖_{L²(φdν)} ≤ K|c|, K = K(C_0M). Put W(z) = ∫s(iz/φ)φdν, s(u) = u arctan u−½log(1+u²) (Nazarov's functional).
As |s'| ≤ π/2, L = (π/2)C_0. For y ∈ S and t ∈ [0,2] the function u_t = i(y−th)/φ has norm ≤ K in L²(φdν), because its j-th coefficient is (1−t)ζ_ja_j. So the second derivative of W(y−th) in t is ∫(ih/φ)²(1+u_t²)^{−1}φdν ≥ (∫|ih|dν)²/∫(1+u_t²)φdν ≥ β²a_j²/(C_0²(1+K²)), and κ = β²/(2C_0²(1+K²)). ∎

*Checks.* X = C(T), X* = M(T): [N97], Part 3, with β^{−2} in place of β^{−3}. X = K(ℓ²), X* = S_1: compact operators, in agreement with Lust-Piquard's Theorem 3(d). X = c_0, X* = ℓ¹: an infinite family with ‖x_j‖ ≥ β and an upper 2-estimate does not exist (Pitt), no conflict. The disc algebra with the characters: Z = L¹/H¹_0 is not PL-convexifiable, so the theorem says nothing.

*Side remark on N139.* Theorem A(b): U(𝕋) is large for every real Bessel system with inf_j∫|ψ_j| > 0 whose closed span in U(𝕋)* is isomorphic to a subspace of L¹; for instance if ‖f‖_{L¹} ≤ C‖f‖_{U(𝕋)*} on the span. By Kislyakov's correction theorem this holds if ‖f‖_q ≤ C'‖f‖_1 on the span for some q > 1 (approximate sgn f by g ∈ U(𝕋), ‖sgn f−g‖_2 ≤ δ, ‖g‖_U ≤ C log(1/δ), and use Hölder's inequality with q, q'), for instance if all spectra lie in one Λ(q)-set.
So the difficulty of N139 is in systems on whose span the norm of U(𝕋)* is much smaller than the L¹-norm.

## 7. Honest status of the sheets (without Theorem A)

- **N141: open, PARTIAL.** Positive for all X as in Corollary 1 (complex scalars: predual 2-uniformly PL-convex; real scalars: predual 2-uniformly convex), besides the classes of the first pass; hereditary (D) and almost largeness for all X; for homogeneous spaces on 𝕋 only the finite-dimensional question is left. *Open:* the finite-dimensional core FD-Q3 (real and complex), N142, hence N141. Missing test cases: preduals of cotype 2 without PL-convexity (L¹/H¹_0 with the upper 2-estimate in the quotient norm only); for real scalars all preduals that are not 2-uniformly convexifiable (L¹ is Nazarov's theorem; subspaces of L¹: Theorem A, to be checked).
- **N142: open, PARTIAL.** New: the uniform version for homogeneous spaces (Theorems 5, 6). The characters were settled before by a known argument. *Open:* a single general system, already for homogeneous X; general X.
- **N139: open, PARTIAL.** New: only a reduction. The question, asked for all β, is equivalent to the uniform question for finite systems, and it has the same answer for U(𝕋) and for the space of functions with bounded partial sums. Nothing is gained on the analytic content. *Open:* a bound C(β) for finite systems.

## 8. Required fixes (all minor, fully specified)

- **F1.** Summary of the report and sheet text: after "isomorphic to a dual space Y*" add "in such a way that (f,ψ_j) = ⟨Jf,x_j⟩ with x_j ∈ Y". (Automatic if X is reflexive.)
- **F2.** State the scalar field: Theorem 1 is about complex spaces and complex F. For real scalars only Theorem 1'. Delete or restrict "contains the three classes known before". Examples in the real case: L^p and non-commutative L^p, 2 ≤ p < ∞, with constants that depend on p.
- **F3.** Credits: [N97]; Ball 2001 (complex plank theorem; Handbook, Theorem 12); Davis–Garling–Tomczak-Jaegermann, Corollary 4.2 and Theorem 4.3; Bourgain–Davis, Theorem 3.2; Ball–Carlen–Lieb; Lust-Piquard, Theorem 5. Say that (D) is used only through inf_j‖ψ_j‖_{X*} ≥ c.
- **F4.** Theorem 2 on the sheet needs the remark that its hypothesis is strong: with one-point sets J it contains the existence of uniformly bounded biorthogonal functions in X, and it fails for L^∞(𝕋) with the characters (take for J a finite lacunary set and equal weights: Σ_J b_j|f^(j)| ≤ C|J|^{−1/2}‖f‖_∞ for f with spectrum in J). So "a counterexample must have coordinate sections with bad constants" is not a strong restriction.
- **F5.** N142, proposed item (vi) (characters): do not enter it under "Our progress"; it is on the sheet under "Previous results". Only "C'-large for every C' > C" may be added there.
- **F6.** Do not put on the sheets: Remark 1 of Section 8 (compact groups; no proof given) and the quotation from Maurey's survey.

## 9. Accepted wording for the sheets

**N141.** Head line "Our progress", after "… (2 ≤ p ≤ ∞);": *"second pass: for complex scalars, (D) implies largeness for all dual spaces X = Y\*, with ψ_j represented in Y, whose predual Y is 2-uniformly PL-convex (L^p, von Neumann algebras, annihilators in L^∞ of reflexive subspaces of L¹); for every X, (D) implies largeness outside a set of indices of arbitrarily small mass;"*. Status word: partial. New items after (iii):

```latex
\item[(iv)] \emph{Preduals with complex convexity} (complex scalars, complex-valued $F$). Call a complex Banach space $Y$
\emph{$2$-uniformly PL-convex} with constant $k>0$ if
$\frac1{2\pi}\int_0^{2\pi}\|z+e^{it}h\|^2dt\ge\|z\|^2+k\|h\|^2$ for all $z,h\in Y$. Let $x_1,x_2,\dots\in Y$ satisfy
$\|\sum c_jx_j\|\le M(\sum|c_j|^2)^{1/2}$ and $\|x_j\|\ge\beta$. Then for all $a_j\ge0$ with $\sum a_j^2\le1$ some $y^*\in Y^*$,
$\|y^*\|\le1$, has $|y^*(x_j)|\ge\frac{k\beta^2}{2M}\,a_j$ for all $j$. Hence \textup{(D)} implies largeness for every $X$ that is
isomorphic to $Y^*$ in such a way that $(f,\psi_j)=\langle Jf,x_j\rangle$ with $x_j\in Y$; here \textup{(D)} is used only through
$\inf_j\|\psi_j\|_{X^*}>0$, so for these $X$ the two conditions are equivalent. Examples of $Y^*$: $L^p(\mu)$, $2\le p\le\infty$, and all von Neumann
algebras (convexity of the predual: \cite[Corollary~4.2, Theorem~4.3]{DGT}), and the annihilator in $L^\infty$ of a reflexive subspace of $L^1$
\cite[Theorem~3.2]{BD}. For real scalars the same holds, with $\frac{s\beta^2}M\,a_j$, if
$\|\frac{x+y}2\|^2+s\|\frac{x-y}2\|^2\le\frac12(\|x\|^2+\|y\|^2)$ in $Y$, for example for $L^p$ and the non-commutative $L^p$, $2\le p<\infty$ \cite{BCL}.
\item[(v)] \emph{Hereditary form.} For a set $J$ of indices let $X_J=\{f\in X:(f,\psi_j)=0\ \forall j\notin J\}$. If all $X_J$ satisfy
\textup{(D)} for the indices in $J$ with the same constant $c$, then $X$ is $32c^{-3}$-large. (This hypothesis is strong; for the characters it fails in $L^\infty(\T)$.)
\item[(vi)] \emph{Almost largeness.} Let $X$ satisfy \textup{(D)} with constant $c$, and let $a_j>0$, $\sum a_j^2=1$, $0<s<1$. Then some
$F\in X$ with $\|F\|_X\le C_1c^{-3}s^{-2}\log\frac2s$, $C_1$ absolute, has $|(F,\psi_j)|\ge a_j$ for all $j$ outside a set $S$ with
$\sum_{j\in S}a_j^2\le s$.
\item[(vii)] \emph{Homogeneous spaces.} If FD-Q3 has a positive answer, then \textup{(D)} implies largeness for every homogeneous Banach space
on $\T$ and every Bessel system (see N142, item (vi)).
```

Proof sketches: (iv) "Choose unimodular ζ_j that maximize ‖Σζ_ja_jx_j‖ and let y\* be a norming functional of the maximal sum y. If h = a_jx_j and z = y−ζ_jh, then ‖z+e^{it}h‖ ≤ ‖y‖ for all t, so ‖z‖²+k‖h‖² ≤ ‖y‖², while ‖z‖ ≥ ‖y‖−a_j|y\*(x_j)|. This is Bang's argument; infinite systems follow by weak\* compactness." (v), (vi): one sentence each (repair the bad indices by elements of X_J; minimax theorem, independent samples and random coefficients).
Credits: "In (iv) the cases L^p, 2 ≤ p ≤ ∞, are Nazarov's [N97] (for real F), the case of a finite von Neumann algebra and the Bessel condition in L²(τ) is Lust-Piquard's [LP, Theorem 5]; for complex Hilbert spaces Ball's complex plank theorem [BallC] gives the better constant β and needs no upper estimate, so L(K) = 1/d(K) for complex ellipsoids. In this generality (iv)–(vii) are new as far as we can tell; the proofs are short."
"Open": replace by "FD-Q3 and N142, hence N141 itself, for real and for complex scalars; a counterexample must avoid the classes in (ii) and (iv)". In "Related question" add: "By (iv) the answer to Ball's question is yes for complex Y with an equivalent 2-uniformly PL-convex norm, in particular for complex Banach lattices of cotype 2, and for real Y with an equivalent norm of power type 2."

**N142.** New item (vi) (none for the characters):

```latex
\item[(vi)] \emph{A uniform version for homogeneous spaces.} Let $X$ be a homogeneous Banach space on $\T$ (rotations act isometrically and
strongly continuously, $\|f\|_2\le\|f\|_X$), and $\beta\in(0,1]$. If $X$ is $C$-large, with one constant $C$, for all finite Bessel systems in
$L^2(\T)$ with $\int_\T|\psi_j|\ge\frac\beta2$ for all $j$, then $X$ is large for all countable Bessel systems with $\int_\T|\psi_j|\ge\beta$ for all $j$. Likewise, if for
every $c>0$ there is $C(c)$ such that $X$ is $C(c)$-large for every finite Bessel system for which it satisfies the dual condition of N141 with constant $c$, then
$X$ is large for every countable Bessel system for which it satisfies that condition. So a counterexample with homogeneous $X$ needs a system whose finite parts can be solved with one constant, while no
single constant works for the finite parts of all its small perturbations.
```

Proof sketch: "Cut the index set into finite blocks B_t and choose cut-off frequencies n_1 < n_2 < … such that a weighted sum G = Σ(1+θ)^{−t}T_{n_t}F of de la Vallée-Poussin means has coefficients (G,ψ_j) equal, up to small errors and a factor, to the coefficients of F for the perturbed functions ψ_j+θT_{n_{t−1}}ψ_j, j ∈ B_t. These form again a Bessel system up to a factor 1+2θ; solve the problem for its finite parts and take a weak limit F."
Status word: partial. Under "Previous results", characters: "C'-large for every C' > C" may be added.

**N139.** New paragraph "Reduction to finite systems" after Corollary 3:

```latex
\textbf{Reduction to finite systems.} The Problem, asked for all $\beta$, is equivalent to its uniform version for finite systems: $U(\T)$ is large for every
countable real Bessel system with $\inf_j\int_\T|\psi_j|\,d\mu>0$ if and only if for every $\beta\in(0,1]$ there is $C(\beta)$ such that for every finite real Bessel
system with $\int_\T|\psi_j|\,d\mu\ge\beta$ and all $a_j\ge0$ with $\sum a_j^2\le1$ some $F$ with $\|F\|_U\le C(\beta)$ has $|(F,\psi_j)|\ge a_j$ for all $j$. In particular
the answer does not change if $U(\T)$ is replaced by the space of functions with bounded partial sums. This does not touch the analytic difficulty of the Problem.
```

Proof sketch: "'If': the perturbation argument of N142, item (vi). 'Only if': if the finite statement fails for some β, take finite systems of trigonometric polynomials for which U(𝕋) is not n-large, shift them to disjoint frequency bands by the factors √2 cos(M_nθ), and use the uniform constant of a large space for the union." Status word: partial.
