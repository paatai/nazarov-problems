Curated by Paata Ivanisvili

# N149, target szego-all-weights, constructor A: hostile audit

Audited file: EX/szego-all-weights/constructor_A.md, md5 f65642c865493b4994faca8d014317b9 (statements: blind_statements_A.md, md5 7698f8356f60edbf375d64502129ea25).
Started: Tuesday, 29 December 2026, 07:31 PM PT. The audit of constructor_A.md (everything except Claim D(3′)) was done without reading any other report on this target. Afterwards, from 09:05 PM PT and at the request of the coordinator, I read of n149_blind_reconstruction_1.md: Section 6 (all of it, D(1)–D(4)), Sections 1 and 2 (the definitions and Claim A that D(3) uses), the list of headings, and the paragraph on numerical checks in Section 7. No verdict on the constructor's claims was changed after that; only Claim D(3′), issue 10 and the parts of Section 5 that depend on it were added or changed. Not opened: n149_blind_reconstruction_2.md, n149_AUDIT_paper_*, n149_code_audit*, AUDIT.md.

## 0. Verdict per claim (FINAL)

Audited: constructor_A.md, md5 f65642c865493b4994faca8d014317b9. No fatal issue; no gap in a proof. The fixes are issues 1–10 of Section 2 (written out there): 1–3 concern scope, wording and credit, 4 is one missing phrase in the text for the sheet, 5–9 are cosmetic, 10 is a strengthening of the text (Claim D(3′)).

| Claim | Verdict | Fixes | Rests on |
|---|---|---|---|
| A (minimizers σ_s, Ψ_A, g_A) | **VALID** | 2, 3 | nothing from this project |
| B (main theorem, Theorem II.11, all A ≥ 0, all J ∈ 𝒥, both directions) | **VALID** | 2, 4, 7, 9 | Denisov's theorem; semicontinuity of the entropy |
| C (one sufficient condition, Theorem II.12) | **VALID WITH FIXES** (one count) | 5 | as B |
| D(1), D(2), D(4) (equations, moments, A = x²) | **VALID** | – | – |
| D(3) (linear part, A(±2) ≠ 0; constructor's Prop. II.14) | **VALID** | – | – |
| **D(3′)** (new claim: Ψ_A is differentiable at the free state with linear part (r2) for EVERY A, also if A(2)A(−2) = 0; proof: blind reconstruction 1, Section 6, D(3)) | **VALID**, no gap | 10 (text can be strengthened) | Claim A only; audit in Section 3.4 |
| E (classification, Theorem III.1) | **VALID** as stated, that is, for the form "(r2) and one exponent r" | 1 | [I, Theorems 1(b), 2, Prop. 7.2], [III, Theorem 1.2, Prop. 5.2, 11.2] |
| F ((2−x)⁴, Theorem III.9) | **VALID** | 6, 8 | [III, Theorem 1.5(b)], [II, Lemma 5.2] |
| G (circle, Theorem I.3) | **VALID** | 3 | Rakhmanov, Geronimus |

Claims E and F are proved relative to the quoted theorems of the project papers I–III. I compared every quotation with its source and read the proof of [III, Theorem 1.5(b)] (Sections 3, 6, 8 of that paper) without finding an error; the other quoted proofs were not re-audited here.

## 1. Table "step – what was checked – result"

"OK" means: re-derived by me on paper, hypotheses checked where the step is used.

| Step | What I checked | Result |
|---|---|---|
| I.0, (I.1) | Schur step, log(1+a̅_0 z f_1) analytic, γ_j depends on a_0..a_j only | OK |
| Lemma I.1(a) | Hessian eigenvalues of −log(1−|ω|²) (both ≥ 2), frequencies of B̄A_B(f−f_B) are ≥ 1 | OK, also for W with zeros on the circle |
| Lemma I.1(b) | continuity of B ↦ A_B (also if A_B gets zeros on the circle), injectivity, properness, invariance of domain | OK |
| Lemma I.2 | lower bound: e_W = F(f̃)−F(f*) ≥ ‖D(f̃−f*)‖² ≥ D(0)²|σ|²; upper bound: competitor f*+σz^LD²/D(0)², segment stays in 1−|ω|² ≥ W/2C_1 | OK; numerically quotient ≥ 1.00 |
| Theorem I.3 | w ↔ f_0, Rakhmanov, telescoping, weak lower semicontinuity | OK, both directions |
| Lemma II.0 | A with zeros off [−2,2], non-monic A; needs only that all but finitely many eigenvalues are near ±2 | OK |
| Lemma II.1 | Krein function, moments ↔ χ_j, every ξ with values in [0,1] is admissible | OK |
| Lemma II.2, (2.1) | branch of √(λ²−4) on both sides, sign of f·B outside, skew-symmetry of the Hilbert transform | OK |
| Lemma II.3 | (2.2), (2.3); the sign of D; t depends on 2k+2 entries | OK; sum rule reproduced to 1e−14 with eigenvalues |
| Lemma II.4 | interlacing, infinitely many eigenvalues, ∞−∞ avoided | OK |
| Prop. II.5(a),(b) | L_s > 0 on the cone (uses p_j > 0, moments ≤ 2k), semicontinuity, uniqueness | OK |
| Prop. II.5(c) | KKT; compact base (1+x²)^k, point at ∞ excluded by deg ρ_s = 2k; masses at zeros of A in [−2,2]; converse part | OK |
| Prop. II.5(d) | continuity of σ_s, hence of Ψ_A, also at states where mass points appear or disappear | OK; test 11 |
| Lemma II.6 | (4.1); (b) lower bound of sin πξ_s; (c) no eigenvalues if A(±2) ≠ 0 | OK |
| Lemma II.7, II.8 | exponents; Boole's identity, x < 5, x−q_0 < 5.5 < 6 ≤ 8p_1², layer-cake with φ increasing | OK (constant 96 correct) |
| Prop. II.9(i) | (6.1) e = [F⁰(σ̃)−V(s)]+D(ξ̃), both terms ≥ 0 | OK |
| Prop. II.9(ii) | ξ_m = ½(ξ̃+ξ_s) gives a probability measure with data s (a.c. spectrum outside [−2,2] is allowed in II.5(a)); δ_d, δ_{d+1} | OK |
| Prop. II.9(iii) | 0 ≤ ξ_s+τδ ≤ 1, window of σ^{[1]} is w, f'(0) = 0, bound of f'' | OK |
| Theorem II.11 | see Section 3 | OK, both directions, all A ≥ 0 |
| Theorem II.12 | same with measures on [−2,2]; one count to be corrected (issue 5) | OK |
| (9.1)–(9.5), II.13–II.15 | re-derived; (11.1) re-derived and tested; Lyapunov function U^{3/2} | OK |
| D(3′): blind reconstruction 1, Section 6 | energy bound ≤ Cε², A−ρ_s = O(ε), mass points at and beyond ±2 tested against B, B divides the limit, recursion from orthogonality, uniformity in the direction | OK for every A; Section 3.4, test 14 |
| Lemma III.2, III.3 | glueing; [I, Prop. 7.2] quoted correctly | OK |
| Lemma III.4 | full derivation, resonance 4θ_0 only at θ_0 = π/2 with coefficient 0 | OK; test 3 |
| Lemma III.5, III.6 | growth in R; Wiener norm recursion; truncation; Hölder; r < 2 included | OK |
| Lemma III.8 | Case 1 = [I, Thm 2]; Case 2: gauge factor, C_2 independent of ν | OK; test 8 |
| Theorem III.9 | Steps 1–4, see Section 3 | OK, given [III, Thm 1.5(b)], [II, Lemma 5.2] |
| III.6 | case distinction complete: all multiplicities equal to r−2; then 2, or no interior zero; ±2 both or one; [III, Prop. 11.2] for μ ≥ 6 | OK |

Order of the constants in Theorem II.11: A → 𝒰 (deg ρ_s = 2k, ‖J_s‖ ≤ 5/2, σ_s({|x| ≥ 2}) ≤ ½) → c_0 (Lemma II.6(b)) → 𝒲 (|κ| so small that |δ| ≤ ¼min(ξ_s,1−ξ_s); hypotheses of Lemma II.8 for J̃) → C → n_0 (depends on J). No circularity.

## 2. Issues (fatal / to be fixed / cosmetic), with the text of every fix

No fatal issue. Three items to be fixed concern scope, wording and credit, not the proofs.

**1. (to be fixed – scope of Claim E) "Where is it possible? … exactly if …"** (header, IV.1 item 1, consequence (ii) after Theorem III.1). Theorem III.1 excludes only the literal form "(r2) and dj ∈ ℓ^r" with ONE exponent. The sheet asks for "(r2) and ℓ^p conditions with exponents given by the multiplicities", which also allows several conditions for filtered sequences, as in Theorem 12 of the sheet (multiplicities 1 and 2 on the circle). The theorem says nothing about those. Fix (replace item 1 of IV.1):
"*Where does the literal form suffice?* Theorem III.1: '(r2) and dj ∈ ℓ^r' with a single exponent r is a characterization exactly for the weights (a)–(d). This does not exclude a characterization by (r2) and several conditions b_i(S)dj ∈ ℓ^{r_i}. For zeros of different multiplicities at 2 and −2 such a characterization is conceivable; it is not decided here."
(Evidence that this is not an empty remark: Section 4, test 12, for A = (2−x)⁴(2+x)².)

**2. (to be fixed – wording "explicit")** Ψ_A, g_A, V, e are given by a convex problem in 2k+1 variables; they are algebraic (semialgebraic) functions, in closed form only up to solving (9.4) for k = 1. Replace "explicit nonlinear recursion", "explicit nonnegative terms", "explicit function e(w)" by "algebraic, computable". And state next to Theorem II.11: "That Λ_A(J) < ∞ is equivalent to the convergence of a series of nonnegative local terms was known (NPVY, Corollaries 3.3 and 3.4); new is that the local term is comparable to |(q_{n+k},p_{n+k+1})−Ψ_A(s_n)|², up to g_A."

**3. (to be fixed – credit)** Add to IV.2: "*The recursion on the circle.* For W > 0 the homeomorphism in Lemma I.1(b) (one rational extension for each choice of the zeros) was conjectured and in part proved by T. T. Georgiou (1983, 1987) and proved by C. I. Byrnes, A. Lindquist, S. V. Gusev, A. S. Matveev, IEEE Trans. Automat. Control 40 (1995), 1841–1857 (Main Theorem, Corollaries 2.2–2.4). The recursion a_{n+L} = Ψ_W(a_n,…,a_{n+L−1}) is the restriction of the fast filtering algorithm, a rational dynamical system in (α(t),γ(t)), γ(t) = L consecutive Schur parameters ((2.17), (2.22) there; C. I. Byrnes, A. Lindquist, T. McGregor, ibid. 36 (1991), 563–579), to the leaf with fixed zeros. Here W may vanish on the circle, and the decay is no longer exponential. *Point masses.* Minimizers of the form P/Q dx + (singular part on the zeros of Q) are in J. Karlsson, A. Lindquist, A. Ringh, Integral Equations Operator Theory 84 (2016), 395–418, Theorems 5.1 and 5.2 (compact sets)."

**4. (small, to be fixed) LaTeX text of Theorem 19:** Ψ_A and g_A are defined only near the free coefficients. After the display add: "(the sums are over all large $n$, for which the arguments are close to the free coefficients)".

**5. (cosmetic) Theorem II.12:** "proved as Prop. II.5" is right except for one count: ρ ∈ 𝒞_1 may have simple zeros at ±2, so ρ^•_s has at most k+1 (not k) different zeros in [−2,2]. The masses are determined by the moments of order ≤ k, and these are data because k ≤ 2k.

**6. (cosmetic) Theorem III.9, Step 4:** the measure of [III, Remark 2.4] is not carried by the spectrum of J_x but by the smallest interval that contains it (density √(y²−4)·#{E_i beyond y} for |y| > 2). Write: "a positive measure carried by [−3,3]". The estimate A_2 ≤ 625A on [−3,3] is what is used.

**7. (cosmetic) Prop. II.9(ii), "both matrices have norm ≤ 3":** reason: for x ≥ 3 |m_1(x)| ≤ 1/(x−5/2) ≤ 2, so −1/m̃(x) = x−q_0+p_1²m_1(x) ≥ 3−q_0−2p_1² > 0 near the free window; the same on the left.

**8. (cosmetic) Numbers:** "quotients between 0.3 and 1.5" (check_edge4) are sample values. The infimum of H_A/N_6 for A = (2−y)⁴ is at most 0.0066 (test 4c).

**9. (cosmetic) Order:** Section II.11 stands before II.10, Prop. II.15 before II.14.

**10. (strengthening, not an error)** By D(3′) the restriction A(2)A(−2) ≠ 0 for the linear part can be dropped. In the header, in Claims 1 and 4 and in IV.1 item 2 delete "if A(2)A(−2) ≠ 0", respectively "for A(2)A(−2) = 0 we have not proved this", and cite blind reconstruction 1, Section 6, D(3). In the text of Theorem 19 replace the last sentence by: "\emph{For every $A$ the function $\Psi_A$ is differentiable at the free coefficients, and its linear part is the continuation of $dj$ by the recursion $b(S)x=0$; so the linear part of the first condition is \textup{(r2)}. If $A(\pm2)\ne0$, then $g_A=0$ near the free coefficients, and the second condition is void.}"

## 3. Own derivation of the deciding points

### 3.1 The one-step identity and Theorem II.11 (Claims A, B)

Let m = ∫dσ/(x−λ), πξ = arg m(x+i0), B = A√(λ²−4) ~ λ^{d+1}, K = ∫dν/(λ−x).
*(i)* K = ½(Φ'−B): both sides are O(1/λ), bounded near ±2, with the same jump −iA√(4−x²) on (−2,2). So the principal value of K is ½Φ' on [−2,2] and ½(Φ'−B) outside.
*(ii)* log|m| = p.v.∫(ξ−ξ_0)(y)dy/(y−x) on [−2,2] (since |m_0| = 1 there), hence ∫log|m|dν = ∫(ξ−ξ_0)·p.v.K dy = ½ℓ−½∫_{|y|>2}(ξ−1_{y>0})B dy. For y > 2: ξ−1 ≤ 0, B > 0; for y < −2: ξ ≥ 0, B < 0. So the last term is +½D with D = ∫_{|y|>2}|B||ξ−1_{y>0}|dy ≥ 0.
*(iii)* πσ' = |m| sin πξ and p_1²|m|²σ_1' = σ' give F⁰(σ) = S−½ℓ−½D and F⁰(σ_1) = F⁰(σ)+2ν̄ log p_1+ℓ+D. With t := −2ν̄ log p_1−ℓ: **t+F⁰(σ_1) = F⁰(σ)+D.** ℓ contains χ_0,…,χ_{2k+1} only, so t depends on (q_0,p_1,…,q_k,p_{k+1}).
*(iv)* Outside [−2,2] ξ switches at the poles b and zeros a of m, so D = ΣF_A(b)−ΣF_A(a) and Λ_A(J) = t+Λ_A(J^{(1)}).

*One step.* V(s) = min F⁰ over the measures with data s. Let J̃ have the first row (q_0,p_1) of the window w and J̃^{(1)} = J_{s'}. By (iii) e(w) = t(w)+V(s')−V(s) = [F⁰(σ̃)−V(s)]+D(J̃), two nonnegative terms.
Lower bound: F⁰ is, up to affine terms, the convex functional S with S'' ≥ π²ν, and ½(ξ̃+ξ_s) is again admissible with data s. So ∫|ξ̃−ξ_s|²dν ≤ (4/π²)(F⁰(σ̃)−V(s)). The two free moments χ_{2k}, χ_{2k+1} of ξ̃−ξ_s are integrals against A and xA (this uses that A is monic of degree 2k and that the lower moments agree); inside [−2,2] Cauchy–Schwarz costs ∫A²/ν' < ∞, outside Lemma II.7 costs (D(J̃)+g_A(s))^{1/2}. Hence |y−Ψ_A(s)|² ≤ C(e(w)+g_A(s)).
Upper bound: change ξ_s on [−2,2] by δ = κA√(4−x²), κ polynomial, so that the window becomes w. This is admissible, because sin πξ_s ≥ c_0A√(4−x²). D does not change, F⁰ changes by O(|κ|²), since F⁰ is minimal at ξ_s on the segment ξ_s+τδ (no linear term) and S'' = O(|κ|²) there. So e(w) ≤ g_A(s)+C|y−Ψ_A(s)|².
And g_A(s') = D(J̃^{(1)}) ≤ 96D(J̃) ≤ 96e(w) by Boole's identity.

*Both directions.* If Λ_A(J) < ∞, then Σ_{n_0≤n<N}e(w_n) = Λ_A(J^{(n_0)})−Λ_A(J^{(N)})+V(s_N)−V(s_{n_0}) ≤ Λ_A(J^{(n_0)})−V(s_{n_0}), because Λ_A(J^{(N)}) ≥ F⁰(σ_N) ≥ V(s_N). No lower bound of Λ_A by 0 is needed. Conversely Σe(w_n) < ∞ bounds Λ_A of the truncated matrices, whose tail is J_0 with Λ_A(J_0) = 0, and lower semicontinuity finishes the proof. Eigenvalues are never estimated separately. The class is right: Λ_A(J) < ∞ gives σ' > 0 a.e. on [−2,2], σ_ess(J) = [−2,2] for J ∈ 𝒥, so Denisov's theorem applies; in the other direction p_n → 1, q_n → 0 implies J ∈ 𝒥.

This is a complete proof; it does not use [I]–[III] nor the sum rule of NPVY.

### 3.2 Claim F, the weight (2−y)⁴: where the two exponents come from

*Exact low-order terms (own computation from t(w), test 9).* Insert x_j = v(j)+(−1)^jr(j) with slowly varying v, r. The quadratic part of H_A is ½∫|v''''|²+…, plus 128 r² per entry (256 r² per site; A(−2) = 256). The part of the cubic term that is linear in r is **16 r(v')²** per site plus terms with more derivatives; the terms r v² and r v v' are absent. This agrees with the cubic symbol on the sheet (tangent case, normalized measure on {Σφ_i ∈ πℤ}): 3·(−1/12)A(−2)tan(φ_1/2)tan(φ_2/2) = −16φ_1φ_2+…. In v alone the forms of degree 3, 4, 5 vanish at (0,…,0) exactly to the orders 6, 4, 2. So Steps 1 and 2 of the proof are confirmed by a method that does not use the Geronimus relations.
*Consequence.* A minimizing r is −(v')²/32+…, so what is needed is (S−1)v ∈ ℓ⁴. With N_6(v) = ‖(S−1)⁴v‖_2²+‖v‖_6⁶, Gagliardo–Nirenberg gives ‖(S−1)v‖_4⁴ ≤ CN_6(v) (¼ = ¾·(1/6)+¼·½), with equality of the scaling. This is why multiplicity 4 is the last case; for μ ≥ 6 [III, Prop. 11.2] applies.
*Lower bound.* H_A(x) = ∫A dϖ_x with a positive measure on [−3,3], and (4−y²)⁴ ≤ 625(2−y)⁴ there, so [III, Theorem 1.5(b), m = 2] controls ‖(S²−1)⁴x‖_2² and ‖x‖_6⁶. Only r is not controlled (the factor (S+1)⁴ is lost); it is recovered from ‖∇H_A(x)‖_2² ≤ CH_A(x), because P_π∇H_A(x) = A(J_0)r+16(v')²-type terms+O(δ)(‖r‖_2+‖u‖_2)+O(‖x‖_6³), A(J_0) ≥ c on the frequencies of r. OK.
*Upper bound.* H_A(x) ≤ 2H_A(v)+C‖x−v‖_2², ‖x−v‖_2 ≤ C‖(S−1)⁴x‖_2; the forms of degree 3–5 in v by Hölder with 1/p_i = (2+γ_i)/12, γ_i ≤ 3, Σγ_i = 12−2s (monomials with larger exponents are reduced by Σφ_i = 0). OK.

### 3.3 Claim E: the logic of "only if"

Let the equivalence hold with r. (1) A zero 2cosθ_0 ∈ (−2,2) of multiplicity 2m forces r = 2m+2: for r > 2m+2 a wave of amplitude t and length R/t opens a gap of length ~t, H_A ~ Rt^{2m+1}, while N = O(t^{2m+1}) uniformly in R; for r < 2m+2 the Schur functions f_t (peaks of width t at ±θ_0) give H_A ≤ Ct^{2m+1}, ‖x‖_1 ≤ C, ‖x‖_2² ≥ ct, so ‖x‖_r^r ≥ ct^{r−1}. (2) A zero at ±2 of multiplicity μ forces r = μ+2 (constant coefficients shift one edge). So all multiplicities are equal to r−2 =: μ. (3) μ ≥ 4 and an interior zero: if A(2) ≠ 0 or A(−2) ≠ 0, a quadratic resonance [I, Theorem 2]; if A(2) = 0, a slow wave cos νX with bounded cost in N multiplies the potential at 2cosθ_0 by the phase e^{−2iG}, G' = ½cot(θ_0/2)f, and ‖(ge^{−2iG})^{(m)}‖_2 ~ ν^{m−1} → ∞ because m ≥ 2. I re-derived the averaging: in the A_n-equation the non-oscillating coefficient of f is (1+cosθ_0)/(2sinθ_0) = ½cot(θ_0/2) (q contributes 1, p contributes cosθ_0), that of g is ie^{iθ_0}/sinθ_0; the terms with e^{−4iθ_0n} have the coefficient −2cosθ_0 ḡ, which is 0 exactly when they do not oscillate. (4) μ ≥ 4 and no interior zero: both ends (then (c)), or one end; μ ≥ 6 is excluded by [III, Prop. 11.2], μ = 4 is Claim F. The list is complete.

### 3.4 Claim D(3′): Ψ_A is differentiable at the free state for every A, with linear part (r2)

Object: blind reconstruction 1, Section 6, D(3). Setting: A monic, A ≥ 0, all zeros in [−2,2] (also at ±2), A = B², deg B = k, b(ζ) = ζ^kB(ζ+1/ζ). Claim: Ψ_A(s) = s⁰-value + L(s−s⁰)+o(|s−s⁰|), L = continuation of (x_1,…,x_{2k}) by b(S)x = 0. My check, line by line (ε = |s−s⁰|, σ_s = (A/ρ_s)σ_0+σ_s^s, w = A/ρ_s, G(h) = h−1−log h):

1. *Hypotheses.* Every real zero of A has even multiplicity, so B is a real polynomial; |b|² = A on the circle fixes b up to ±ζ^j. Used about σ_s: minimality among ALL compactly supported measures with data s, σ_s → σ_0 weakly with supports in a fixed compact set, continuity of Ψ_A (Claim A). No assumption on A(±2). OK.
2. *Energy bound* ∫G(w)dν+∫A dσ_s^s ≤ Cε². The left side is F⁰(σ_s)−𝒢_s(A) (exact identity, ρ = A is admissible). The competitor (1+f)σ_0, f = Σ_{j≤2k}L_s(P_j)P_j, has exactly the moments of s up to order 2k and is ≥ 0 for small ε; |f| ≤ Cε. OK.
3. *κ := A−ρ_s = O(ε).* On an interval without zeros of A, G(w) ≥ ¼(w−1)², w−1 = κ/ρ_s; norms on a finite-dimensional space. OK. (By-product: ρ_s is Lipschitz at s⁰, although its zeros are only Hölder continuous.)
4. *Mass points* (at zeros of A, at ±2, or outside [−2,2] near ±2) and the set {w > 2}: call this part β ≥ 0. Then ∫B²dβ ≤ 4·(energy) ≤ Cε², and β(ℝ) → 0, because β sits in small closed neighbourhoods of the zeros of A and σ_0 has no atoms. So ∫|B|dβ ≤ (∫B²dβ)^{1/2}β(ℝ)^{1/2} = o(ε). This is the decisive point for A(2)A(−2) = 0: tested against multiples of B the masses are negligible, although their total mass itself need not be O(ε). OK.
5. *Limit.* On {w ≤ 2}, B(w−1)/ε is bounded in L²(σ_0) and tends to κ_∞/B off the zeros of A (κ/ε → κ_∞ along a subsequence). So κ_∞/B ∈ L²(σ_0). At an interior zero of B a missing order j ≥ 1 gives |x−x_i|^{−2j}, at ±2 |x∓2|^{−2j+1/2}; both are not integrable. Hence κ_∞ = Bκ_1, deg κ_1 ≤ k, and ε^{−1}(∫Bh dσ_s−∫Bh dσ_0) → ∫hκ_1dσ_0 for all polynomials h. OK.
6. *Recursion.* For h = P_l, l = k+1, k+2, the right side is 0 by orthogonality, and BP_l = Σ_{i=0}^{2k}b_iP_{l−k+i}. With ε^{−1}∫P_jdσ_s → x_j (first order perturbation theory, j ≤ 2k) this gives Σ_ib_ix_{1+i} = Σ_ib_ix_{2+i} = 0, b_{2k} = 1. The limits x_{2k+1}, x_{2k+2} of ε^{−1}∫P_jdσ_s exist: Step 3 of the text gets them from ρ_sσ_s = ν (then ε^{−1}(∫Aq dσ_s−∫Aq dσ_0) = ∫(κ/ε)q dσ_s → ∫κ_∞q dσ_0, division by A); they also follow from the two equations, since b_{2k} = 1. OK.
7. *From moments to coefficients and uniformity.* ∫P_jdσ = dj_j+O(|(dj_1,…,dj_j)|²) is a polynomial identity; with y → 0 (continuity) it gives |y| ≤ Cε and then y = εLx+o(ε). The limit does not depend on the subsequence, and every sequence s_n → s⁰ has a subsequence with convergent directions; so the o(ε) is uniform in the direction (Fréchet differentiability). OK.

**Verdict: VALID, no gap, no fix.** For k = 0 the claim is trivial. No rate is claimed; scaling suggests an error of relative size ε^{1/(μ+1)} for a zero of multiplicity μ at ±2, in agreement with test 14 for μ = 2. An independent check for A = (2−x)² by hand: linearizing (9.4) at λ = 2 gives Re(λ−2) = 2(p_1−1)−(3/2)q_0, and (9.5) then gives q_1 = 4(p_1−1)−q_0, which is x_3−2x_2+x_1 = 0.

## 4. Numerical tests with own programs (folder n149_audit_code; code_A was not used)

Evidence only; no verdict depends on them. Outputs: out_test*.txt. (At the end I also reran the constructor's programs check_step, check_part3, check_edge4: the outputs agree with the stored ones, apart from the header line.)

| Test | What | Result |
|---|---|---|
| 1 | sum rule Λ_A(J) = Σt(w_n) with t from (2.3), 7 weights, up to 4 eigenvalues outside [−2,2] | relative difference ≤ 1e−14 |
| 2 | minimizer in Krein's variable (Newton for P in ξ = arg(P+B)/π, not the roots of ρ_s); ρ_s ≥ 0, (9.2), (9.3); one-step bounds II.9 on random windows | x², (x−1)², x⁴, (x−1)⁴, x²(x−1)², (2−x)², (2−x)⁴: e > 0; |y−Ψ|²/(e+g) ≤ 4.1; (e−g)/|y−Ψ|² ≤ 10, for (2−x)⁴ ≤ 39; g(s')/e ≤ 3.3 (proved: 96). stopped before (4−x²)² and (2−x)²x⁴, which are not evaluated |
| 3 | Lemma III.4, 5 angles (also π/3, π/2, 2π/3), f and g both present | error O(t), first order confirmed |
| 4, 4b, 4c | Claim F, adversarial minimization of H_A/N_6, starts from KdV solitons | minimum 0.0065–0.0071 for 28 to 180 natural widths, no decrease with the length |
| 5 | Theorem II.11 on sequences of known status: A = x⁴, p_n = 1−(c/4)q_n²; A = x², (x−1)² at n^{−s} | only c = ½ is summable; threshold s = ¼; both as proved in [I] |
| 6 | Claim D: (11.1), (9.4), (9.5), linear part | remainder/R³ ≤ 0.97; (9.4), (9.5) to 1e−12 (2e−7 at double roots) |
| 7 | circle, 7 weights, among them W_A for A = 2−x and A = 4−x², |a_i| up to 0.6 | e_W/(D(0)²∏(1−|a_i|²)²|a_L−Ψ|²) ≥ 1.00, as proved; Lukic's sequence is found divergent |
| 8 | Lemma III.8, Case 2, A = ((x²−1)(4−x²))⁴ | at t = 0.005 H_A/N grows from 1.3 (ν = 0) to 6.9 (ν = 32); N/t⁵ stays bounded as t → 0 for fixed ν |
| 9 | symbolic: Theorem III.9, Steps 1, 2; Remark 2 in II.8 | orders 6, 4, 2 exact; coupling 16 r(v')²; Jacobian correct |
| 10 | brute force: minimize Σt(w_n) over 20, 40, 80 free sites | converges to Ψ_A and V for 5 interior weights |
| 11 | continuity of Ψ_A, V, g_A on paths through the appearance of a mass point | jumps halve with the step |
| 12 | A = (2−x)⁴(2+x)² (no single exponent, Theorem III.1): N = ‖(S−1)⁴(S+1)²x‖_2²+‖x‖_6⁶+‖(S−1)⁴x‖_4⁴ | H_A/N between 0.0006 and 33 for lengths 176 to 1000: consistent with a characterization by two exponents (issue 1); not a proof |
| 13 | A = (2−x)², q_n = 2(p_n−1) = ±½n^{−s}; one soliton | threshold s = ¼ for both signs; g_A(s_n) = 0 in all these examples, the first series alone detects the divergence |
| 14 | Claim D(3′), fixed directions, ε = 1e−2 … 1e−5 | (2−x)²: relative error → 0 (0.128, 0.053, 0.023, 0.010; about ε^{1/3}), |A−ρ_s|/ε bounded, remainder mod B → 0, also with a mass point outside [−2,2]; (4−x²)², one direction with a mass point, ε = 1e−2, 1e−3: 0.044, 0.005. Then stopped. Random directions (test 6): (4−x²)²: 0.56, 0.11, 0.08; (2−x)⁴: 4.9, 2.6, 2.0 for ε = 1e−2, 1e−3, 1e−4; decreasing, slowly, as the scaling ε^{1/(μ+1)} predicts |

Remarks. (1) A = 2−x and A = 4−x² from my task are negative outside [−2,2] on one or both sides; Theorem II.11 does not apply to them, so they were tested on the circle only. (2) I found no example in which the second series in (7.1) decides; whether it can be omitted is not known to me. (3) Two anomalies were errors of my own root detection; they were traced and repaired.

## 5. Does it answer the question of the sheet; what stays open

*The source.* NPVY contains no numbered question. After the Lemma with the expansion of H_A the authors write that they believe that the condition (r2), ⟨A(J_0)dj,dj⟩ < ∞, "should play an important role in a counterpart of Simon's conjecture". The question on the sheet (characterize Λ_A(J) < ∞ by (r2) and ℓ^p conditions, "or, where this is impossible, find the condition that has to replace them") is the formulation of this project. NPVY themselves call their Theorem 1.4 "a kind of existence theorem", and their Corollaries 3.3 and 3.4 already contain an exact, local, nonnegative criterion for every A, without a description of the density.
*What Theorem II.11 adds.* It is exact for every polynomial A ≥ 0 and every J ∈ 𝒥, it is local (2k+2 consecutive entries), and it says what the density measures: the squared distance of the next pair (q_{n+k},p_{n+k+1}) from the value prescribed by one algebraic recursion, plus g_A if A(2)A(−2) = 0. For every A the linearization of this recursion at the free coefficients is (r2) (Claim D(3′)). In this sense it is a complete answer to the second alternative of the sheet, and it makes the belief of the authors precise: (r2) is the linear part of the exact condition, for every A; if A(2)A(−2) = 0, the series Σg_A(s_n) has to be added. The proof is short, self-contained and correct.
*Reservations.* (a) The condition is implicit. It does not show by itself which decay is needed; to get ℓ^p conditions one has to analyse the recursion (done here only for A = x² and for W = 1−cosθ). For interior zeros of multiplicity ≥ 6 and dj ∉ ℓ⁶ an explicit form (a decomposition, or ℓ^p conditions for corrected sequences) is still unknown. (b) For A(2)A(−2) = 0 there is a second series; whether the one-term condition with Ψ^•_A (Theorem II.12) is necessary is open. (Corrected on 29 December, 09:08 PM PT: the linear part of Ψ_A is (r2) also in this case; this was listed here as open, and it is proved in blind reconstruction 1, see Section 3.4.) (c) Theorem III.1 answers the first alternative only for conditions with one exponent (issue 1). For zeros exactly at 2 and −2 with multiplicities μ_+ ≠ μ_- (one of them may be 0) scaling suggests that (r2) together with "slow part of dj in ℓ^{μ_++2}, part at frequency π in ℓ^{μ_-+2}" is exact if and only if |μ_+−μ_-| ≤ 4 [heuristic; it contains Claim F and Prop. 11.2 of III]. (d) Weights with odd multiplicity at ±2 (Kupin's even m) are covered on the circle only.
*Recommendation.* The status "exact condition for all weights (algebraic recursion up to an ℓ² error)" is justified. "Complete solution" should be used only with this explanation; the search for ℓ^p-type forms stays open for the weights named in (a) and (c).

## 6. Novelty and credit

Searched on 29 December 2026 (web search and full texts): NPVY (arXiv math/0311469v3, TeX source), Denisov–Kupin (arXiv math/0404506: Lemma 2.2, Theorem 2.3), Golinskii–Zlatoš, Breuer–Simon–Zeitouni (Theorems 3.5, 3.6), Du 2023, the 2026 preprints on the conjecture of Lukic (one of them, arXiv 2601.12332, is withdrawn; search engines still quote it as a proof), and the literature on rational covariance extensions.
*Known:* the existence of a nonnegative local density (NPVY; Denisov–Kupin; "abstract gems" in BSZ); the minimizers with prescribed numerator W, their uniqueness and the parametrization by the first coefficients, for W > 0 (Georgiou; Byrnes–Lindquist–Gusev–Matveev 1995); the recursion itself as a dynamical system for the Schur parameters (same paper, (2.17)); the dual functional ∫P log Q−⟨c,Q⟩ and singular parts on the zeros of Q (Byrnes–Gusev–Lindquist, Karlsson–Lindquist–Ringh). The systems-theory references for the recursion are missing in the report (issue 3).
*Not found in print:* the two-sided comparison of the step of the sum rule with |a_{n+L}−Ψ_W|² (Lemma I.2, Prop. II.9), Theorems I.3, II.11, II.12, the use of Krein's function to make both F⁰ and its stripped version convex, the classification III.1, the case (2−x)⁴, and the counterexamples of Lemma III.8 for general position of the interior zeros. New as far as I can tell.

## Log
- 07:31 PM PT start, inputs copied, sheet and statements read.
- 07:38 PM PT first complete reading of Parts I-IV, line by line. State: Part I (circle) and Part II (Claims A-D) re-derived on paper, no gap found; Part III: logic of the reductions re-derived, quoted lemmas of [I]-[III] still to be compared with their sources.
- 07:51 PM PT own programs (folder n149_audit_code): test 1 (sum rule with eigenvalues, t(w) from (2.3)): agreement to 1e-14 for 7 weights; test 2 (minimizer in Krein's variable; one-step bounds of II.9) fine for the interior weights so far; test 3 (Lemma III.4 at 5 angles, with the gauge factor): error O(t). Source NPVY (arXiv v3, TeX) compared with the sheet: quotation and definitions correct. Papers [I], [III] compared: quoted statements correct (one wording slip in III.9, Step 4).
- 08:09 PM PT test 4 (Claim F, adversarial minimization of H_A/N_6 for A=(2-y)^4, starts from KdV solitons): the minimum is about 0.0065 and does not decrease when the length grows from 28 to 180 natural widths (constructor's samples: 0.3-1.5; so its constant is only a sample value, the claim c>0 is supported). Upper quotients up to about 5.
- 08:37 PM PT tests 5-7: Theorem II.11 on sequences of known status (A=x^4 with the resonance term c=0,1/2,1; A=x^2 and (x-1)^2 at the threshold n^{-1/4}): correct in both directions; Claim D(4) and (9.4),(9.5) confirmed; circle: proved lower bound e_W >= D(0)^2 prod(1-|a|^2)^2 |a_L-Psi|^2 holds (quotient >= 1.00) for 7 weights and |a_i| up to 0.6; Lukic's counterexample is recognized as divergent. (One anomaly for A=(2-x)^2 was a bug in my root detection; repaired.)
- 08:38 PM PT interim verdict written (section 0)
- 08:40 PM PT test 8 (Lemma III.8, Case 2, A=((x^2-1)(4-x^2))^4 and A=((x-2cos1)(4-x^2))^4): the lower bound of H_A/N grows with nu (1.3 -> 6.9 at t=0.005), N stays bounded: the new counterexample works. Literature: BLGM 1995 (Byrnes-Lindquist-Gusev-Matveev) read: the recursion of Psi_W on the circle is their fast-filtering dynamical system on a leaf with fixed zeros; not credited by the constructor.
- 08:42 PM PT test 9 (symbolic, own window functional): for A=(2-y)^4 the forms of degree 3,4,5 vanish at (0,..,0) exactly to the orders 6,4,2 (Theorem III.9, Step 1); the part of the cubic form linear in the component r at frequency pi is 16 r (v')^2 + higher derivatives, no terms r v^2, r v v' (Step 2); Remark 2 in II.8: Jacobian formula correct.
- 08:51 PM PT test 10 (brute force minimization of sum t(w_n) over 20/40/80 free sites): converges to Psi_A and V of the Krein route for x^2, (x-1)^2, x^2(x-1)^2, x^4, (x-1)^4. Test 11: Psi_A, V, g_A continuous across the transitions with mass points. Precedent for 'P/Q dx + singular part on the zeros of Q': Karlsson-Lindquist-Ringh 2016, Theorems 5.1, 5.2.
- 08:55 PM PT sections 1, 2, 3 written
- 09:07 PM PT FINAL verdict written in Section 0. Read (with permission of the coordinator, after the end of the own audit): blind reconstruction 1, md5 ece4d8dc994acedec3001de9010d97a3, Section 6 and Sections 1, 2, the headings and the paragraph on numerical checks (see the note at the top).
- 09:09 PM PT D(3') audited: VALID (Section 3.4); Sections 0, 1, 2 (issue 10), 4, 5(b) updated
- 09:09 PM PT header: exact statement of what was read of blind reconstruction 1; [II, Lemma 5.2] compared again with its source (correct, proof valid for every A >= 0)
- 09:13 PM PT finished: Section 0 FINAL, Claim D(3') VALID, Section 5(b) corrected, Section 4 filled in; own background runs stopped
