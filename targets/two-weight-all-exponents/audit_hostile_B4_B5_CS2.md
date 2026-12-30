Curated by Paata Ivanisvili

# Hostile audit of n017 B4, B5 and CS2 (N017): polynomial tests for p ≠ 2, zeros of infinite or fractional order, certificates of Cotlar–Sadosky type

**Verdict: all seven results are VALID**, B14 with one small gap in the o-minimal part that is closed by one more word (I2). No gap in any other proof, no counterexample. To be fixed: wording and scope (I1, I3–I5). The most important point of scope: for p ≠ 2 the known theorem of Cotlar and Sadosky (n = 1) is not of the form that Theorem C7 excludes; but its form is excluded by Theorem C6, with a short proof that should be added (R1).

Texts audited (n017_B45_audit_version/): constructor_B4.md, md5 222c5c42556ec90f5f89048dfadb6e36; constructor_B5.md, md5 0b49557c400ec1790b2324b41d70d37e; constructor_CS2.md, md5 39ff3a4dc1e9da0aa4c2f15cab1f851a. Black boxes (only for the positive halves of B14): [A], Theorem 2; [B], Theorem B1 and Corollary B3 (audited by me). Automated reader. Started Wed Dec 30, 11:41 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| **Theorem B10** (p ≠ 2: polynomials times indicators never suffice for one Riesz transform) | **VALID**; the name of condition (b) to be changed (I1) |
| **Proposition B11** (p = 2: indicators alone do not suffice) | **VALID** |
| **Theorem B12** (regular zeros of infinite order, all p, one pair for all degrees) | **VALID** |
| **Theorem B13** (order m, m(p−1) or m/(p−1) not an integer) | **VALID** |
| **Corollary B14 (a)** (p = 2, n = 2) | **VALID** ([B], B3 needs a zero; the case without zeros is [A] or [B], B1: I3) |
| the addition on o-minimal structures | **VALID WITH FIXES** (I2) |
| **Corollary B14 (b)** (p ≠ 2, analytic Ω, p−1 irrational) | **VALID**, given [A], Theorem 2 |
| **Theorem C6** (any finite number of auxiliary multipliers) | **VALID** |
| **Theorem C7** (one operator, every p, every local expression) | **VALID** |
| "no criterion of this form" (CS2.0, CS2.3) | justified for the forms stated; for p ≠ 2 to be completed (R1); wording I4, I5 |

## 1. Step table

| Step | What I checked | Result |
|---|---|---|
| B4, Lemma 1; B5, Lemma 1 | finite dimension + shift invariance; windows of length d inside I; no exponent 0. C depends on Λ, D only. | OK |
| B4, (2.1), (2.2) | k = −θ2^{−k}2^{−jN}, θ ∈ [(17/16)^{−N/2},1]. | OK |
| B4, Lemma 2, T | exponents p′−1−l ≠ 0 as 0 < p′−1 < 1; (p′−1)p = p′; M^{1/p}K^{−1/2} ≤ C. | OK |
| B4, Lemma 2, T* | exponents N(p−1)+l > 0; Σσ_k2^{−kp′} = 1; ℓ² ≤ ℓ^{p′}; (p−1)p′ = p. | OK |
| B4, norm | ‖f‖ = 1, ‖R₁f‖ ≥ cM^{1/p} ≥ cK^{1/2}. | OK |
| superposition (B4.3, B5 1.3) | off-diagonal part: positive kernel, norm ≤ 1 (≤ C); local finiteness; the same polynomial class after translation; T_{a,b} = T on the l-th block for small a, large b. | OK |
| B11 | T: Σw_k4^{−k} = K; T* on 1_R: exponent 1; norm² ≥ cK. | OK |
| B5, Lemma 2 | duality to p ≥ 2; (1−p′)p = −p′, (1−p)p′ = −p; s = 1/K. | OK |
| B13 | angle arctan τ ∈ [τ/2,τ]; k ≈ h_ju_i; duality m(p−1) ↔ m/(p−1); exponents (n+m)(p−1)+l > 0. | OK |
| B5, Lemma 3 | iteration, Σq^{−l} = κ−1, g(z) ≥ κ^{−2}z, contradiction. | OK |
| B12 | f∘arctan concave near 0; O(1) ≤ C₁+n; ζ = (i+j)/λ ≤ κ/λ. | OK |
| C6, Step 1 | F = AF̃ with real A, also on −V; rows 0, 1 of A; F(x) span ℝ^{M+1}; ∫tr(PG)+∫vG₁₁ = C∫uG₀₀; (1.1), (1.2). | OK |
| C6, Step 2 | f̂ in the cone for large R; error R^{−1}∫\|N\|(1+\|x′\|)^{−L}. | OK |
| C6, Step 3 | see 2.3. | OK |
| C6, end | c₀ = 0, c₁ ≠ 0; u_Π = c\|x′\|^{n−2−a}, n−2 < a < n. | OK |
| C7, Step 1 | equidistribution in L¹(dx;C(𝕋^K)); Φ(x,0) = 0; (2.1); central limit theorem with bounded moments; covariance ½Q(ω). | OK |
| C7, Step 2 | see 2.4. | OK |

## 2. The deciding points, own derivation

**2.1 B10–B13 in one computation.** Let k = ±h_ju_i on the block, σ = K^{−1}Σu_i^{−p′}δ_{y_i} (K points), w = Σh_j^{−p}δ_{x_j} (K₂ ≈ K^{p/2} points), p ≥ 2. Put φ_i = u_i^{1−p′}f(y_i), ψ_j = h_j^{1−p}g(x_j). Then
  ‖f‖^p_{L^p(σ)} = K^{−1}Σ|φ_i|^p, Tf(x_j) = ±h_jK^{−1}Σφ_i, ‖Tf‖_{L^p(w)} = K₂^{1/p}|K^{−1}Σφ_i|;
  ‖g‖^{p′}_{L^{p′}(w)} = Σ|ψ_j|^{p′}, ‖T*g‖_{L^{p′}(σ)} = |Σψ_j|.
So T is the mean value of φ, multiplied by K₂^{1/p} ≈ K^{1/2}: the norm is ≈ K^{1/2}, attained for φ = 1, that is f = u^{p′−1}. If |Σφ_i| ≤ C(Σ|φ_i|²)^{1/2} (φ "lives on boundedly many points"), Hölder gives ‖Tf‖ ≤ CK^{1/2}K^{−1}K^{1/2−1/p}(Σ|φ_i|^p)^{1/p} = C‖f‖; for T* ℓ² ≤ ℓ^{p′} is enough, because p′ ≤ 2. The quadratic version follows pointwise: Σ_l|Σ_iφ_i^{(l)}|² ≤ CΣ_iΣ_l|φ_i^{(l)}|², and Σ_l|φ_i^{(l)}|² = (u_i^{1−p′})²Σ_l|f_l(y_i)|². For f = 1_Rq the sequence φ is an exponential polynomial on an interval of indices: exponents p′−1−l (B10), m(p′−1)−l (B13), or k^se^{−(p′−1)k} (B12). It lives on boundedly many points unless an exponent is 0. For exponent 0 (p = 2, q = y₁; or m(p′−1) = l) φ = 1 is a polynomial test and the norm is seen. *All places of the proofs where p ≠ 2, "not an integer", "infinite order" enter are of this kind.* Cancellation, the truncation and the position of the cubes play no role: only |k_{a,b}| ≤ |k| and "cube ∩ line = interval" are used.

**2.2 Lemma 3 (blocks for flat zeros).** Wanted: arbitrarily long stretches [z₀,z₀+κ/λ] on which f is λζ up to 1. For a concave f this holds as soon as the slope loses at most the fraction 1/κ over the length κ/slope. If this fails for all small z, then g = 1/f′ grows by the factor q > 1 over every step of length κg; a geometric series gives z ≤ κ²g(z), that is f′ ≤ κ²/z and f ≥ −κ²log(1/z)−C: a zero of finite order. Correct; no regularity beyond concavity is needed.

**2.3 C6, Step 3.** Write B_η(a,b) = Σ_{jk}N̂_{jk}(η)a_j\overline{b_k}, μ(φ) the vector of the symbols in the direction φ. (a) says B_η(μ(ξ),μ(ξ+η)) = 0 for ξ, ξ+η in the cone. For ξ = λω(φ) the direction of ξ+η is φ+(η·τ)/λ+O(λ^{−2}). Orders λ⁰, λ^{−1}, λ^{−2}: B_η(μ,μ) = 0; (η·τ)B_η(μ,μ′) = 0; ½(η·τ)²B_η(μ,μ″) = 0 off the line η·τ(φ) = 0 (there the term δB_η(μ,μ′) is already 0 identically). The derivative of B_η(μ,μ′) = 0 in φ gives B_η(μ′,μ′) = −B_η(μ,μ″) = 0 off this line. So the Fourier transform of A_φ = μ′*Nμ′ lives on ONE line through 0, which turns with φ; since μ′(φ₀)μ′(φ₀)* lies in the span of the μ′(φ)μ′(φ)*, φ ≠ φ₀ near φ₀ (a finite-dimensional, hence closed space), it lives at 0. A_φ is a polynomial. On the vector c = μ′(φ₀) one has c₀ = 0 (the symbol of the identity is constant) and c₁ = m₁′(φ₀) ≠ 0; (b) becomes v|c₁|² ≤ A_{φ₀}: a polynomial bound. The auxiliary operators enter only through finitely many further components of c. Correct for every M.

**2.4 C7, Step 2.** After the central limit theorem 𝔼Φ(x,g_Σ) = 0 for all covariances Σ in the convex cone of the Q(ω) = (1, Re m; Re m, |m|²). In case 1 this cone has interior points, and Gaussian integrals over an open set of covariances determine the even part of Φ(x,·): it vanishes. In case 2 (Re m constant; one Riesz transform) only the variances of t−s₀s and s vary independently, because |q| is not constant (q is odd on a connected sphere, so it has a zero); this determines the part of Φ that is even in both variables. In both cases (b′), averaged over 2 or 4 points, has no Φ left, and s = 0 gives B(x,t) ≤ A(x,0) = 0. For n = 1 the sphere is not connected, |q| = 1, and the argument stops: this is where the theorem of Cotlar and Sadosky lives. Correct.

## 3. Answers to the attack points

**3.1 (1) Uniformity in the truncations, families, partial cubes.** Correct. On the diagonal blocks only |k_{a,b}| ≤ |k| is used, so the constants do not depend on a, b (also for b < 4a). A cube cuts out an interval of indices on each line, possibly empty or a part of the atoms; Lemma 1 is uniform over all intervals. A cube that meets several blocks: the off-diagonal part is a positive operator of norm ≤ C, hence bounded on L^p(ℓ²) for all functions; the diagonal part is a direct sum, and p-th powers are added over the blocks. The quadratic form is no additional condition: Lemma 1 is applied to each q_l separately and the squares are added at each output point (2.1). Different polynomials q_l, any number of them, the same cube several times: allowed.

**3.2 (2) Common points, local finiteness, one pair for all degrees.** Correct. In a block the x_j and y_i lie on different lines and are different; different blocks have distance → ∞. σ^l(ℝⁿ) ≥ K^{−1}max u_i^{−p′} is large, so z_l must be chosen after the masses; they do not depend on z_l. A ball meets finitely many blocks if |z_l| − diam_l → ∞ (one line should say this). The measures are fixed before the degree D is chosen; D enters only through the constant of Lemma 1. sup_{a,b}‖T_{a,b}‖ = ∞: the l-th block needs a ≤ a_l, b ≥ b_l with b_l → ∞ in B10; so sup is really over a, b, not attained by one pair.

**3.3 (3) Corollary B14.** *(a)* The positive half follows from [B]: for p = 2 the tests (0.1) are the tests of [B], one cube at a time; [B], Corollary B3 gives degree n+2m = 2+2m for even or odd Ω with zeros of finite order, m = Σm_i over the pairs ±θ_i; [B] allows even common point masses. It needs at least one zero; without zeros use [A], Theorem 2, or [B], Theorem B1 with P = 1 (no common point masses, degree 2) (I3). Negative half: B12, given the assumption. *(b)* Ω real-analytic without zeros is C^∞ and |Ω| ≥ c, so [A], Theorem 2 applies as stated (all p, quadratic tests on 1_R, all pairs). If Ω(θ₀) = 0: S^{n−1} is connected for n ≥ 2, so Ω does not vanish identically near θ₀; on a suitable great circle the order m is an integer ≥ 1, and m(p−1) is irrational for every such m. Correct. *o-minimal:* the statement is right, the proof has a small gap (I2): t ↦ Ω(cos t θ₀+sin t e) is definable once sin and cos near 0 are; adding exp alone does not give this, the Pfaffian closure does (it contains exp and arctan).

**3.4 (4) C6, C7: class of functions, integrability, one common direction.**
- *Test functions.* The identity is used only for f with spectrum in an arbitrarily small double cone. A smaller class makes the theorem stronger. Correct.
- *Integrability of N.* It need not be assumed: if u has polynomial growth and ⟨NF,F⟩ ∈ L¹ for every f ∈ 𝒮_V (otherwise (a) has no meaning), then ∫tr(PG)+∫vG₁₁ = C∫uG₀₀ < ∞ and |N| ≤ tr P+Cu+v give (1.1), so N has polynomial growth automatically. This answers the objection that a "wild" N was excluded by definition (R2).
- *Growth of Φ in C7.* This is a real assumption. (b′) bounds Φ only from below by B−A. For expressions with |Φ| ≤ C(u|f|^p+v|Tf|^p) it is satisfied. It should be named in the text for the panel (I4).
- *One common direction.* All symbols must be C^∞ on one open set V in which ∇m₁ ≠ 0. Finitely many symbols that are smooth off closed sets without interior points satisfy this. Finitely many ROUGH symbols (smooth on no open set) are not covered; "whatever finite set of singular integrals is added" in CS2.0 is too strong (I4).
- *The gradient condition is essential.* T = H₁H₂ in ℝ² (symbol −sgn ξ₁ sgn ξ₂, locally constant), w = |x₁|^{−1/2}: with the auxiliary operator H₂ the sum of the one-dimensional certificate for (H₂f,H₁H₂f) and of C·w((H₂f)²−f²) is a certificate for unbounded w. So C6 is false without it, in agreement with the theorem of Cotlar and Sadosky for the double Hilbert transform.
- *Is "no criterion of this form" justified?* For p = 2: yes, by C6, exactly for the form stated. For p ≠ 2: C7 excludes one local expression Φ(x,f,Tf). But the L^p theorem of Cotlar and Sadosky for n = 1 has another form: a certificate for every weight pair of a family (u-boundedness in L^{p_*}, 1/p_* = |1−2/p|; the survey of Sadosky states it for one weight, Nazarov, Treil and Volberg mention it for two weights). A reader who knows it will ask. This form is excluded by C6 as well: R1.

## 4. Examples and exact computations

check_blocks (true kernels, no approximation; all intervals of atoms; for p = 2 the best constants of the tests are eigenvalues):
- **B11**, n = 2: ‖T‖² = 3.9, 8.0, 16.0, 24.0 for K = 4, 8, 16, 24; tests on 1_R for T* ≤ 3.0, tests of T with degree 0, 2, 4 ≤ 1.3, 3.5, 5.6. The test of T* on 1_R(α+βx₁) gives ‖T‖²: exactly the function that Theorem B8 of [B3] needs.
- **B13**, p = 2, m = ½, 3/2: ‖T‖² = K (K = 20, 40, 70), tests of degree 2, 4 stop at 13.8, 17.1. For m = 1, 2 the polynomials of degree ≥ m give ‖T‖² = K: consistent with [B].
- **B12**, |Ω| = e^{−1/t}: ‖T‖² = 3.1, 6.9, 10.7 for K = 6, 12, 18; in the limit case of (3.1) tests of degree 2, 4 stop at 6.5, 10.8 while ‖T‖² = K.
- **B10**, p = 3: ‖T‖ ≥ 2.0, 3.0, 4.0 for K = 4, 9, 16; quadratic tests of T: in the limit case θ = 1 they are, by 2.1, at most A_D^{1/2}, A_D = sup|Σ_Iv|²/Σ_I|v|² over all intervals and all v with the exponents ½−l, l ≤ D; computed: A_D^{1/2} = 2.4, 3.7, 4.1 for D = 0, 2, 4, independent of K. A random search over families gave less.
- *Consistency with other parts.* B10 against [A], Theorem 1 (quadratic A_p condition (0.2) and tests imply boundedness): in B10 (0.2) fails, as it must: for a cube R that contains σ, σ(R)|x−c_R|^{−n} on the points 2^je₂ is not controlled (Σ_jw_j2^{−jnp} = Σ_j2^{jp}). Against Theorem B4 (one measure doubling): both measures are atomic here. B11 against my remark R3 on part B (indicators control the local part of 𝒜_P): the local part is bounded, the tail Σ_k4^{−k}w_k·Σ_jσ_j4^{−jN} = K is not. No contradiction.

## 5. Issues, with the exact text of each fix (fatal: none)

**I1 (to be fixed, name; B4.0, Theorem B10 (b)).** "The quadratic A_p condition with absolute values holds" reads like condition (0.2) of Part A, which together with the tests implies boundedness; (0.2) fails here. Write: "(b) The quadratic tests on 1_R hold even for the positive operators with the kernels |k(x,y)|, |k(y,x)|. (This is weaker than the quadratic A_p condition (0.2) of Part A, which has |x−y|^{−n} in the place of |k| and fails for this pair.)"

**I2 (to be fixed, small gap; B5.0, regularity condition).** Replace the first sentences by: "*The regularity condition in (a)* holds for every Ω that is definable in an o-minimal expansion of the real field, for example in ℝ_{an,exp}: functions that are obtained from restricted analytic functions (analytic near a compact box, restricted to it), exp and log by finitely many algebraic operations and compositions. Proof: the Pfaffian closure of such an expansion is o-minimal (Speissegger, J. reine angew. Math. 508 (1999), 189–211); it contains exp and arctan, hence log and the restrictions of sin, cos to bounded intervals, so t ↦ log|Ω_{θ₀,e}(t)| is definable in it. …" (The old text adds only exp; and "all functions built from analytic functions, exp and log" would include e^{−1/t²}sin(1/t), which is not definable and has no regular zero on that side.)

**I3 (to be fixed, reference; B5.4 (a)).** Replace "If all zeros have finite order, this is [B], Corollary B3" by: "If Ω has no zero, [A], Theorem 2 applies (D = 0). If Ω has zeros and all have finite order, this is [B], Corollary B3".

**I4 (to be fixed, scope; CS2.0, CS2.3).** (a) In CS2.0 replace "whatever finite set of singular integrals is added:" by "whatever finite set of homogeneous multiplier operators is added whose symbols are smooth near one common direction in which the symbol of T is not constant:". (b) In "Not excluded" add: "(5) Auxiliary operators whose symbols are not smooth near any common direction." (c) In CS2.3 (ii) after "no local expression Φ(x,f,Tf)" insert "(measurable in x, continuous in the values, of polynomial growth: |Φ(x,z)| ≤ c(x)(|z|^κ+|z|^L))", and add the sentence of R1.

**I5 (to be fixed, not used; CS2.2, last remark).** The Beurling–Ahlfors transform is not a real operator (its symbol \bar ξ/ξ is even and not real). Write: "If |m| is constant and m is not (for example m(ω) = e^{iω₁}), …; for the Beurling–Ahlfors transform the same holds with |Tf|² = (Re Tf)²+(Im Tf)²."

**I6 (cosmetic).** B5.2: "is one of the sequences" → "is a linear combination of the sequences". B4.3, B5 1.3: add "and so that the l-th configuration lies outside the ball of radius l". B4.5 (1): the kernel is x₁(x₁²+|x′−y′|²)^{−(n+1)/2}, the Poisson kernel of ℝ^{n+1}_+ for measures over a hyperplane of ℝⁿ.

**R1 (should be added to CS2; mine, not audited). The L^p form of the criterion.** For p > 2 the theorem of Cotlar and Sadosky for the Hilbert transform is not one identity but a family of quadratic certificates. Let q = p/(p−2). *Condition (CS_p):* for every g ≥ 0 with ∫g^qv dx ≤ 1 there are h ≥ 0 with ∫h^qu dx ≤ 1 and a certificate (0.1) for the pair (hu,gv). With a uniform C it implies ∫|Tf|^pv ≤ C^{p/2}∫|f|^pu for the test functions f of the certificates (duality of L^{p/2}(v), Hölder); for n = 1, T = H it is equivalent to this inequality (factorization of Maurey and Rubio de Francia, then the case p = 2). *Proposition.* Let n ≥ 2, T = T₁, ω₀ ∈ V, Π as in Theorem C6, p > 2, ∫u(1+|x′|)^{−L}dx < ∞ for some L. If (CS_p) holds, with any finite sets of auxiliary operators that are smooth on V and with constants that may depend on g, then v = 0. So (CS_p) fails for u = v = |x|^{−a}, n−2 < a < n, for n = 2 even for u = v = 1, although T is bounded on L^p(u).
*Proof.* By Hölder's inequality with the exponents q, q′ = p/2, ∫hu(1+|x′|)^{−L′}dx ≤ (∫h^qu)^{1/q}(∫u(1+|x′|)^{−L′p/2}dx)^{2/p} < ∞ for large L′. Theorem C6 for (hu,gv): ∫_{Π^⊥}(gv)(x′,x″)dx″ is bounded by a polynomial in x′, for every admissible g. If v ≠ 0, there are c > 0 and a bounded set E, |E| > 0, with c ≤ v ≤ 1/c on E, and E′ ⊂ Π, |E′| > 0, bounded, with |{x″ : (x′,x″) ∈ E}| ≥ c for x′ ∈ E′. Let g(x) = α(x′)1_E(x)1_{E′}(x′), α ∈ L^q(E′) unbounded, with small norm. Then ∫g^qv ≤ 1, but ∫(gv)dx″ ≥ c²α(x′) on E′ is not bounded. ∎ (For p < 2 use T*, p′.)
*Sentence for the panel text:* "(iii) The known L^p version of the criterion for the Hilbert transform (for every g in the unit ball of L^{p/(p−2)}(v) there are h in the unit ball of L^{p/(p−2)}(u) and a quadratic certificate for the weights hu, gv) also fails for n ≥ 2, for the same weights."

**R2 (optional; CS2.0).** The assumption ∫|N|(1+|x|)^{−L}dx < ∞ can be replaced by "⟨NF,F⟩ ∈ L¹ for all f ∈ 𝒮_V" if ∫u(1+|x|)^{−L}dx < ∞: in Step 1 tr(NG) = Σ_i⟨NF^{(i)},F^{(i)}⟩ is integrable with integral 0, so (1.1) holds and gives the assumption.

**R3 (optional; CS2.0).** *Complex operators.* For a complex symbol m write T = T_r+iT_i with the real operators T_r, T_i (symbols ½(m(ξ)+\overline{m(−ξ)}), (1/2i)(m(ξ)−\overline{m(−ξ)})). A certificate for ∫|Tf|²v, f real, has diag(Cu,−v,−v,0,…); it is a certificate for T_r and for T_i, with the other one as an auxiliary operator. So C6 covers every T whose symbol is smooth near ±ω₀ and has a tangential gradient ≠ 0 at ω₀ (then one of T_r, T_i has), for example the Beurling–Ahlfors transform.

## 6. The question of the sheet; literature

**What the results mean for the sheet N017.** (1) *One Riesz transform, p = 2:* B11 answers the question that my reports on parts B and B3 left open: indicators alone do not suffice; so Theorem B8 (1_R and (x₁−c)1_R) is sharp in the choice of the test functions. (2) *p ≠ 2:* B10 excludes polynomials of any fixed degree for one Riesz transform; a characterization for it stays open (candidates 1_R, 1_R|y₁−c|^{p′−2}(y₁−c), only necessary so far). (3) *Degenerate kernels, p = 2:* in the plane, for even or odd smooth symbols that are definable in an o-minimal structure, it is decided when polynomials suffice. (4) *Analogue of the Cotlar–Sadosky criterion:* the two natural extensions of its form, and with R1 also its L^p form, are impossible in ℝⁿ, n ≥ 2, for every operator with a non-constant smooth homogeneous symbol. This is a negative answer for these forms, not for "an analogue" in an unspecified sense; the last sentence of the panel text says so.

**Literature.** Five search queries (and those of my earlier reports), no earlier result for B10–B14, C6, C7. Related, to be quoted: (i) Nazarov, Treil, Volberg (arXiv:math/9711209, Section 8; J. Amer. Math. Soc. 12 (1999)) on the theory of Cotlar and Sadosky: "it seems impossible to provide in their frame the treatment of general Calderón-Zygmund operator between two weighted spaces"; C6 makes this precise. The sheet quotes only NTV 2008 ("No generalization … is known"). (ii) L^p and product versions: Cotlar and Sadosky 1983 (Zygmund conference), 1990 (Contemp. Math. 107), described in C. Sadosky, Rev. Un. Mat. Argentina 49 (2008), no. 2, 133–142. (iii) For the Poisson integral the necessity of the dual test function t^{p−1} instead of 1: Sawyer 1988; B10, B11 use this mechanism. (iv) p ≠ 2: scalar tests fail for one Riesz transform with doubling measures (arXiv:2308.15739); this concerns scalar, not quadratic tests. Two automatic search summaries attributed B10 to arXiv:2612.37913 or to Sawyer; I looked at the text of the preprint: its example (Section with dσ = du δ₀(dt), dω = t^{p−1}du dt) is about Poisson conditions, and tests on indicators fail there. "New as far as we know" is adequate.

## 7. Not checked

[A], Theorem 2 and [B], Corollary B3 as such (black boxes; [B] audited by me); part CS (Theorems C1–C5) beyond its statements; Speissegger's theorem (statement read, proof not); the original papers of Cotlar and Sadosky on L^p (only the survey named above); the theorem that T is bounded on L^p(A_p weight) (classical). R1–R3 are my own additions and have not been audited by anyone. The computations illustrate, they prove nothing.

## 8. Log
- 11:42 PT. Skeleton saved.
- 11:43 PT. B4 read completely, first derivation of Lemma 1, Lemma 2 (T, T*, norm), superposition, p < 2, Proposition B11: no error found.
- 11:44 PT. B5 read completely, first derivation: Lemma 1, Lemma 2 (both cases of p, powers of K), 1.3, Theorem B13 (duality, angles, exponents), Lemma 3 (iteration), Theorem B12, Corollary B14 (a), (b), o-minimal argument: no error in the proofs. To be fixed (wording): "functions built from analytic functions, exp and log" is too wide (sin(1/t)); case "no zero" in (a) is not [B], Corollary B3.
- 11:46 PT. CS2 read completely, first derivation: C6 Step 1 (independence over R, F = A F~, spanning, G >= 1, (1.1), (1.2)), Step 2 (restriction to the plane), Step 3 (expansion in 1/λ, (1.3), closure at η₀·τ = 0, polynomial), conclusion; C7 Step 1 (equidistribution, (2.1), central limit theorem, (2.2)), Step 2 (both cases): no error found. To be fixed (not used in the proofs): the remark on Beurling–Ahlfors (its symbol does not satisfy m(−ξ) = conj m(ξ)); panel text (ii) without the growth assumption on Φ.
  Next: second pass with the attack points, exact numerical checks of the blocks of B10–B13 and of a certificate situation, search.
- 11:49 PT. Second pass. check_blocks.py (exact kernels): B11: |T|² = 4, 8, 16, 24 for K = 4, 8, 16, 24, tests on 1_R <= 3.0, tests of T on polynomials <= 5.6, the affine test of T* gives |T|²; B13 (m = 1/2, 3/2): |T|² = K, tests of degree <= 4 stop at 17.1; m = 1, 2: polynomials see the norm; B12 (exp(-1/t)): |T|² grows like 0.6K, tests saturate (limit case 6.5, 10.8 for degree 2, 4); B10, p = 3: norm K^(1/2).
  FOUND (small gap): B14, o-minimal part: Ω(cos t θ₀ + sin t e) need not be definable in t if one adds only exp; one needs arctan too (Pfaffian closure). FOUND (scope of C7): the known L^p version of Cotlar and Sadosky (n = 1) is a family of quadratic certificates, not one local expression; C6 excludes this form too (short proof, to be added). Consistency: for T = H_1 H_2 in the plane (symbol locally constant) a certificate with ONE auxiliary operator exists for unbounded weights: the hypothesis "gradient ≠ 0" of C6 is essential.
- 11:53 PT. Report written; R1 (L^p form of the certificate) proved, R2, R3 added; literature checked in the texts (two automatic search summaries were wrong). Report read once more; small corrections (3.3, 3.4, I1, R1, R3, Section 6).
- Finished Wed Dec 30, 11:53 PT 2026.
