Curated by Paata Ivanisvili

# Hostile audit A of `global-solutions-she` (N214: global solutions of the stochastic heat equation / random Hamilton–Jacobi equation, weak disorder)

Audited file: `constructor_A.md`, md5 `210ea7c227a7c591c051ee8f3390dbb5` (unchanged during the audit). Quoted paper: `paper/continuous-factorization/main.tex` = [CF].
The blind reconstruction of the same target was not opened. Times in Pacific time.

## 1. Verdict

| Item | Verdict | Remarks |
|---|---|---|
| (CF1)–(CF5) | VALID as quoted | each statement is in [CF] with these hypotheses, for all pairs of endpoints and for the backward functions; I also re-read the proofs in [CF] on which they rest (Section 2) |
| Lemmas 1–4, 7, 8, Propositions 5, 6 | VALID | every inequality re-derived (Section 3) |
| **Theorem 1** and the Hamilton–Jacobi corollary | **VALID** | no change needed; the mode of convergence cannot be improved to "almost surely" for all sublinear data, see S3 |
| **Theorem 2** | **VALID** | no change needed; the scope must be described more carefully (F1): uniqueness among solutions that do not anticipate the noise, with a null set that may depend on the solution |
| **Theorem 3** | **VALID** | a conditional statement; the L¹ versions of all estimates are correct |
| Text around the theorems, credits, proposed sheet text | VALID WITH FIXES | F1–F11 (Section 7), all minor, and F12, which depends on S3; corrected sheet text in `code_audit_A/n214_text.tex` |
| Novelty | NEW AS FAR AS WE CAN TELL for the proofs of Theorems 1, 2 in continuous space and for the reduction in Theorem 3; existence is known; the statements were expected | Section 6 |

No fatal error was found. Beyond the audit, Section 5 proves four supplements (S1–S4); they are not claims of the constructor and need their own check before they are used. The most important one is **S3**: for every 0 < β² < β²_{L²} there is a smooth Ψ
with ∇Ψ → 0 such that the solutions with data 0 and Ψ do *not* approach each other almost surely as t → ∞. So the forward, almost sure reading of the conjecture is false for this forcing, and "almost sure convergence" must not simply be listed as open.

## 2. The quoted facts

| Fact | Source in [CF] | Check |
|---|---|---|
| (CF1) L¹ error ≤ C_F T^{−θ_0}, all x, y ∈ R^d, T ≥ t_0 | Theorem 1.1 (t_0 = 4^{(d+2)/(d−2)} ≥ 1) | The hypothesis is only β² < β²_{L²}. Uniformity over *all* endpoints is exact: Lemma 3.4 gives the joint law of (𝒵^{y,t}_{x,s}, Z^{T,(v)}_{x,s}, Z^{y,t,(v)}_S), so the error at (x,y) has the law of the error at displacement 0. C_F does not depend on v |
| (CF2) means 1, second moments ≤ m, rates C_A T^{1−d/2} | Lemma 3.1, Corollary 3.3 | [CF] states the bound 𝔪 = M/(1−ϱ); the exact value E_0 exp(β²∫_0^T R(X)) ≤ m is in the last display of Lemma 3.1. Both statements are formulated there for forward and backward functions, every drift, every T > 0 |
| ‖𝒵^{y,t}_{x,s}‖_{L²} depends only on t−s | Lemma 3.1(ii) | yes; bounded by e^{β²TR(0)/2} |
| (CF3) L² continuity in the drift, base point b | Proposition 5.1 (base 0) + Lemma 3.1 | Lemma 3.1 gives ⟨Z^{(a)}Z^{(b)}⟩ = E_0 exp(β²∫R(X_r+r(a−b))dr) for T ≤ ∞ and the same for the backward functions with X_u−u(a−b); so the norm depends only on a−b. The reduction in the report is correct |
| (CF4), (CF5) | Lemma 3.4; Section 2.1 | yes; v in Lemma 3.4 is arbitrary; the product formula needs b ≤ a' for the windows, which is how it is used |

I re-read the proofs of Lemmas 2.3, 3.1, 3.2, Corollary 3.3, Lemma 3.4, Propositions 4.1 and 5.1 of [CF]. Points checked by hand: p_{t/2}(y)/p_t(y)² = (4πt)^{d/2}; the bound (n+1)^{d/2} for the longest gap; the symmetrization (D−1)(D'−1) ≤ ½(D−1)²+½(D'−1)², which needs
R ≥ 0; the balance τ = t^{4/(d+2)}; the cancellation of the first-order term in the Cameron–Martin step. No error.

**Independence from [CF].** Theorems 1 (without the rate) and 2 can be obtained in the whole L² region without [CF] if φ is smooth and symmetric: [CNN22, Theorem B.1] with x = y and ℓ = T^{1/2} gives ⟨(𝒵^{0,T}_{0,0}−Z^ℓ_{0,0}Z^{0,T}_{T−ℓ})²⟩ ≤ Cℓ^{−(d−2)/2}+C(ℓ/T)^{1/2} → 0. This is (LLT), and Theorem 3 applies; from [CF] only the elementary Lemmas 3.1 and 3.4 (second moments at finite horizon, shear invariance) are then used.
So the main results do not hinge on the factorization theorem of [CF]. This should be said on the sheet (done in the corrected text, item (C)).

## 3. The proofs, line by line

**Lemma 1.** Kernels are shifts of a fixed kernel by paths ℓ that depend continuously on (x,y); the squared norms β^{2n}‖f_n‖² do not depend on (x,y), so the expansions converge uniformly and the maps are L²-continuous; Doob's theorem applies. Correct.
**Lemma 2.** (i) The Bochner integral converges because ‖Z^{z,s}_{x,S}Z^{y,t}_{z,s}‖ = ‖·‖‖·‖ (independence) is integrable in z; projection on a chaos is continuous; kernels are non-negative, so Tonelli applies; the time domains cover Δ_n(S,t) up to a null set. (ii) p_τ(z)e^{b·z−|b|²τ/2} = p_τ(z−τb), exponents telescope to b·(y−x)−|b|²(t−S)/2. (iii) correct.
**Lemma 3.** (i) correct ([CF, Remark 2.1] and a jointly measurable version of W(η_B)). (ii) Time reversal changes the drift a into −a; the 0–1 law is applied correctly: {F = 0} = {Z^∞_{z,N} = 0 for a.e. z} up to a null set because Z^{z,N}_{0,0} > 0 for a.e. z a.s., and ⟨F⟩ = 1 excludes probability one.
**Lemma 4.** (i) 1/(2T) = (1+a/T)/(2(T+a)) and 1/(2a) = (1+T/a)/(2(T+a)); δT−a|b| ≥ δ(T+a)/2 iff T ≥ a+2a|b|/δ; lower bound with |x| ≤ L(T+a), T+a ≤ 2T. Correct, with C = 2^{1+d/2}e^{r²/(2a)}/c_*. (ii) E e^{3|N|²/8} = 2^d; the exponent is 2C_ε+ε√(dT)−(δ²/4−2ε²−2ε|b|)T. Correct for *every* Ψ = o(|x|), no power is needed. (iii) Young's
inequality with exponents 2/σ, 2/(2−σ); σ/(2−σ) ≤ σ and T ≥ 1. Correct. (iv) trivial.
**Proposition 5.** |v−b| = |x−z+bT|/T. For |v−b| ≤ 1 Cauchy–Schwarz gives 2m^{1/2}C_D|v−b|^{θ_1}; for |v−b| > 1 the bound is 2m; replacing the backward function by the one with horizon s costs (mC_A)^{1/2}T^{−(d−2)/4} ≤ (mC_A)^{1/2}T^{−θ_0} (d+2 ≥ 4). So C_1 = max{C_F+(mC_A)^{1/2}, 2m^{1/2}C_D, 2m}. Uniform in x, z, b. Correct.
**Proposition 6.** Step 1: on D, |x−z+bT|/T ≤ δ+r/T; θ_1 > θ_0. Step 2: M^y/M^0 ∈ e^{−b·y}[Λ^{−1},Λ] and dq^y/dq^0 ∈ [Λ^{−2},Λ²] on D; total mass of |q^y−q^0| ≤ (Λ²−1)+2ω; since ⟨Z^{∞,(b)}_{x,s}⟩ = 1, ⟨|A^y−A^0|⟩ ≤ ‖q^y−q^0‖. Step 3 (lower bounds): the mean of q^0{Z^{∞,(b)}_{x,s} < 2κ} is ∫P(F < 2κ)dq^0 ≤ η, so the mass is ≤ ½ outside an event of
probability 2η and then A^0 ≥ κ. No ergodicity and no lower tail is used; q^0 may be any probability measure, so the bound is uniform in the data. Step 4: 3η (Markov) + 5η (Step 3) = 8η; U^y/U^0−G^y/G^0 = (ρ^y−ρ^0G^y/G^0)/U^0 is an identity. Step 5 correct. All constants depend on d, β, φ, b, r, η only.
**Lemma 7.** Five events of probability η each. Correct. **Lemma 8.** Uses only the uniform error in (CF1) and the common law F; κ_1 = κ² does not depend on y, s or the data. The case M = ∞ and the last statement are correct.
**Theorem 1.** 8η+5η = 13η. For the rate, δ_T/2 = K(T+1)^{−(1−σ)/2} fits Lemma 4(iii) at time T+1, and T ≥ 1+2|b|/δ_T for large T. γ = (1−σ)(d−2)/(2d) < θ_0 because 2d ≥ d+2. Correct.
**Theorem 2(i).** u_S(y,t) = ∫Z^{y,t}_{x,S}e^{−b·x+|b|²S/2}dx is a solution on (S,∞) and converges in L²; the integral on the right converges in L¹. Correct.
**Theorem 2(ii), Step A.** ν_s is the image of p_T(x)u(x,s)dx under x ↦ −x/T, (6.1) is correct, and with y = −Re_i: ν_s(v_i ≥ b_i+δ') ≤ e^{−R(b_i+δ')+R²/(2T)}M_T^{−Re_i}. Lemma 8 (5η), (U) (η), Markov for N_s (η), u(0,t_1) ≥ κ_2 (η): total 8η. Order of choices: η, then κ_1, κ_2, then R = R_k, then T ≥ R². Correct. The conditioning is legitimate: u(y,t_1) is a.s. a measurable function
of the 𝒜_s-measurable field u(·,s) and of the noise after s, and independent σ-fields give the product law. No tail information on u(·,s) is needed.
**Steps B, C, D.** Lemma 4(i) with a = t_1−t is used with a deterministic constant. In Step C, C = C(η) is fixed while s → −∞ and then ε_0 → 0; η → 0 comes last. In Step D the identity u(x,s) = c_s𝒢_b(x,s) holds a.s. for a.e. x by Fubini, and (G1) for both functions transports it to every t > s; so all c_s coincide. For adapted u, c is measurable with respect to the tail field at −∞. Correct.
**Theorem 3.** (a) Finite-horizon second moments are finite for every β, and the joint law in the horizon is shear invariant, so all point-to-line functions converge in L¹ with the same error g. (b) ϖ(h) → 0: for T ≤ L by conditional expectation, for T ≥ L by the triangle inequality; correct. (c) Key estimate: the two factors live on disjoint windows because τ_T ≤ T/2, so changing the drift
in one factor costs ϖ̄ times the mean 1 of the other. (d) Steps 1–5 with 𝓔'; the lower bounds use P(Z^{s+τ,(b)} < 2κ) ≤ P(F < 3κ)+g(τ)/κ. (e) Lemma 8 and Theorem 2 need only (a)–(d). Correct. In the L² region (LLT) is [CF, Proposition 4.1] with, e.g., τ = T^{1/2}.

**Section 9 of the report, items 1–6:** all attacked, all hold.

## 4. Tests

1. *β = 0.* All partition functions are 1, 𝒢_b = e^{−b·y+|b|²t/2}, and Theorem 1 says that u(y,T)/u(0,T) → e^{−b·y} whenever the heat flow concentrates at x = −bT+o(T). True for all Ψ = o(|x|): Lemma 4(ii) does not use the noise. `code_audit_A/check_beta0.py` confirms it for six Ψ, among them ±|x|/log(2+|x|) (convergence, but only at the rate 1/log T),
 and the error T^{−(1−σ)/2} for powers. With linear growth the statement fails as it should: for f = e^{0.2|x|} the ratio tends to cosh(0.2y).
2. *Widder.* At β = 0 positive ancient solutions are u = ∫e^{−v·y+|v|²t/2}μ(dv). (U) at one time t_1 gives μ{v_i ≥ b_i+δ} = 0 and μ{v_i ≤ b_i−δ} = 0, so μ = cδ_b. This is Theorem 2, including "one time suffices" and the random c (μ may be random). Without (U), μ = δ_{b_1}+δ_{b_2} is the counterexample of Remark 1.
3. *First chaos, d = 3* (`check_first_chaos.py`, independent of the code in [CF]). The L² norm² of the first-chaos error in Proposition 5 is 1.29·T^{−1/2} for v = b, identical for b = (0.7,−0.2,0.1) and b = (9,0,0); for v ≠ b it is, at T = 10^5, at most 1.7·|v−b|^{2/3} for |v−b| ≤ 1 and at most 3.6 for |v−b| = 3 and 10. The first-chaos form of Theorem 1 tends to 0 for data of velocity b and stays
 bounded away from 0 if 𝒢_{b'} with a wrong b' is used, or for f = e^{−b·x}+e^{b·x}, which has no velocity. (The limit 0.10 for |b−b'| = 0.73 is the variance, divided by β², of the first-chaos part of ln ρ_b−ln ρ_{b'} in S3: it is positive, as Step 1 of S3 says.)
4. The lattice simulation of the report was run again from a copy: identical table. It is an illustration only.

## 5. Supplements proved in this audit (not claims of the constructor; to be checked before use)

**S1 (Theorem 2 modulo constants).** *Theorem 2(ii) holds if (G2) is required only for the profile u(·,s)/u(0,s).* Indeed fix s and put ũ(y,t) = u(y,t)/u(0,s), t ≥ s. Then ũ(·,s) is 𝒜_s-measurable and ũ(y,t) = ∫ũ(x,s)Z^{y,t}_{x,s}dx. The bound of Step A concerns ν_s(·)/N_s, and Step C concerns u(y,t)/u(0,t); both do not change if u is replaced by ũ, and Lemma 8 and Proposition 6
are applied to ũ(·,s). Step D is unchanged. This is the natural form for the Hamilton–Jacobi equation, where solutions are considered modulo additive constants (in [BK18, Conjecture 1] "time-stationary (modulo time-dependent additive constants)").

**S2 (one-sided conditions on the data; the class of [Li26]).** *f = e^{−W} has velocity b if W is measurable, locally bounded and (b = 0) liminf_{|x|→∞}W(x)/|x| ≥ 0; or (b ≠ 0) W(x) = b·x+o(|x|) in the cone K = {|x/|x|+b/|b|| ≤ r_0} for some r_0 > 0, and liminf_{R→∞}inf_{|θ|=1, |θ+b/|b||>r}W(Rθ)/R > −|b| for every r > 0.* So Theorem 1 covers the class 𝓑(b) of [Li26, (3.3)].
*Proof.* b = 0: W ≥ −ε|x|−C_ε for every ε > 0, so the numerator of ω^0_{T,δ} is at most 2^d exp(C_ε+2ε²T−δ²T/4) as in Lemma 4(ii), while M^0_T ≥ (2πT)^{−d/2}e^{−ℓ²/(2T)}∫_{B(0,ℓ)}f. b ≠ 0: the part of the numerator in K is at most 2^d exp(|b|²T/2+C_ε+ε|b|T+2ε²T−δ²T/4). Outside K, W ≥ −(|b|−c)|x|−C for some c ∈ (0,|b|), and E e^{λ|N|} ≤ C_d(1+λ)^{d−1}e^{λ²/2} bounds that part
by C(1+T)^d exp((|b|−c)²T/2). If B(−bT,ϱ_1T) ⊂ K, then M^0_T ≥ exp(|b|²T/2−C_ε−ε(|b|+ϱ_1)T)·P(|N| ≤ ϱ_1√T). Choose ε small. ∎

**S3 (almost sure convergence as t → ∞ fails for some sublinear Ψ).** *Let 0 < β² < β²_{L²} and y ≠ 0. There is Ψ ∈ C^∞(R^d) with ∇Ψ(x) → 0 as |x| → ∞, so Ψ(x) = o(|x|), such that the solutions Φ_Ψ, Φ_0 with initial data Ψ and 0 satisfy
limsup_{n→∞, n∈N} |[Φ_Ψ(y,n)−Φ_Ψ(0,n)]−[Φ_0(y,n)−Φ_0(0,n)]| = ∞ almost surely.* (By Theorem 1 the same expression tends to 0 in probability.)

*Idea.* At time t the data Ψ look like a linear function v(t)·x with v(t) → 0 very slowly. For fixed v ≠ 0 the difference between the profiles of 𝒢_v and 𝒢_0 is a stationary process in t with unbounded fluctuations. If v(t) decreases slowly enough, large fluctuations occur at infinitely many times.

*Step 1. Let ρ_v(t) = 𝒢_v(y,t)/𝒢_v(0,t). For every v ≠ 0 and M, P(|ln ρ_v(0)−ln ρ_0(0)| > M) > 0.* Write G^{z,(a)} = Z^{z,0,(a)}_{−∞} and suppose that |ln ρ_v(0)−ln ρ_0(0)| ≤ M a.s. Then a.s.
 (a) G^{y,(v)}G^{0,(0)} ≤ e^{M'}G^{0,(v)}G^{y,(0)} and (a') G^{0,(v)}G^{y,(0)} ≤ e^{M'}G^{y,(v)}G^{0,(0)}, M' = M+|v||y|.
By the Cameron–Martin theorem both hold a.s. with W replaced by W^h = W+⟨h,·⟩, h ∈ L²(R×R^d). Let h be supported in the times (−1−ε,−1), 0 < ε ≤ 1, with h̃ = φ∗h bounded, and let B, B' be independent backward Brownian paths with (endpoint, drift) = (z,a), (z',a'). With w(B) = exp(β∫h̃(r,B_r)dr) the Feynman–Kac formula gives
 ⟨G^{z,(a)}[W^h]G^{z',(a')}[W^h]⟩ = E[w(B)w(B')exp(β²∫_{−∞}^0R(B_r−B'_r)dr)] ∈ [1,C_*]·E^{z,a}[w]E^{z',a'}[w], C_* = e^{2β²R(0)}m:
first for a finite horizon S, then for S → −∞ (before time −2 the shifted functions form an L²-bounded martingale); the lower bound is R ≥ 0; for the upper bound ∫_{−1−ε}^0R ≤ 2R(0), and, given the positions at time −1−ε, the expectation of the exponential of the remaining integral is ⟨Z^{x,(a)}_{−∞}Z^{x',(a')}_{−∞}⟩ ≤ m. So (a) implies
E^{y,v}[w]E^{0,0}[w] ≤ C E^{0,v}[w]E^{y,0}[w], C = C_*e^{M'}. Take h(r,x) = (βε)^{−1}1_{(−1−ε,−1)}(r)k(x) with k ∈ C_c(R^d) and let ε → 0: w(B) → exp((φ∗k)(B_{−1})). The functions φ∗k, k ∈ C_c, are dense in C_0(R^d) for the uniform norm: a finite measure μ that annihilates them satisfies \hat φ(−ξ)\hat μ(ξ) = 0, and \hat φ is analytic and not 0, so μ = 0.
So w may be replaced by e^{g(B_{−1})}, g ∈ C_c(R^d). With g = ln(1+λF), F ∈ C_c, F ≥ 0, λ → ∞, and since B_{−1} is normal with mean z−a and covariance I,
 (b) ⟨F⟩_{y−v}⟨F⟩_0 ≤ C⟨F⟩_{−v}⟨F⟩_y, ⟨F⟩_c := ∫F(x)p_1(x−c)dx,
and by approximation (b) holds for F = δ_0+e^{α+|z|²/2}δ_z, for which ⟨F⟩_c = (2π)^{−d/2}e^{−|c|²/2}(1+e^{α+z·c}). With A = z·y, B = −z·v this reads
 (c) (1+e^{α+A+B})(1+e^α) ≤ C'(1+e^{α+B})(1+e^{α+A}) for all α ∈ R, z ∈ R^d.
If v is not a positive multiple of y, there is z with A, B > 0, and by scaling z both can be made arbitrarily large. For α = −(A+B)/2 the left side is at least e^{(A+B)/2} and the right side at most 4C'e^{|A−B|/2}; so e^{min(A,B)} ≤ 4C', a contradiction. If v = cy, c > 0, use (a') in the same way: it gives (1+e^{α+B})(1+e^{α+A}) ≤ C'(1+e^{α+A+B})(1+e^α);
choose z with A = −A' < 0 < B and put α' = α−A'; this is (c) for α', A', B, again a contradiction. ∎
*Step 2.* Let X_i = ln ρ_v(t+τ_i)−ln ρ_0(t+τ_i) and p = P(|X_1| > M+2) > 0. Replacing −∞ by the horizon t+τ_i−L changes X_i by more than 1 with a probability q_L → 0 that does not depend on t, i; for gaps τ_{i+1}−τ_i > L the truncated variables are independent. So P(|X_i| ≤ M for i = 1,…,n) ≤ (1−p+q_L)^n+nq_L. Hence for every n and ε' there are integers 0 = τ_1 < … < τ_n such that for all t this
probability is at most (1−p/2)^n+ε'.
*Step 3.* Let e be a unit vector and v_k = e/k. By Steps 1, 2 choose n_k and integers 0 = τ_{k,1} < … < τ_{k,n_k} with P(|ln ρ_{v_k}−ln ρ_0| ≤ k at all times t+τ_{k,i}) ≤ 2^{−k} for every t. We choose 1 ≤ R_0 < R_1 < … and put Ψ(x) = a(|x|)e·x, a smooth, a = 1/k on [2R_{k−1},R_k], a monotone on [R_k,2R_k] with |a'(r)|r ≤ Ck^{−2}, a = 0 near 0; so ∇Ψ → 0. Given R_{k−1}, let f_k = e^{−Ψ} for
|x| ≤ 2R_{k−1} and f_k = e^{−v_k·x} for |x| > 2R_{k−1}; it has velocity v_k (Lemma 4(ii)). By Theorem 1, applied to f_k and to the data 1, there is an integer t_k ≥ k such that at every integer time t ≥ t_k, with probability at least 1−2^{1−k}/n_k, the logarithm of the ratio (value at y)/(value at 0) differs by at most ½ from ln ρ_{v_k}(t) for the solution u_k with data f_k, and from ln ρ_0(t) for the solution with data 1.
Then choose R_k ≥ 3R_{k−1} so large that at the times t_k+τ_{k,i}, i ≤ n_k, replacing f_k by e^{−Ψ} changes ln u_k(y,·) and ln u_k(0,·) by at most ¼ with probability at least 1−2^{1−k}/n_k. This is possible, whatever Ψ will be outside B(0,R_k), because both functions are at most e^{|x|} there, ∫_{|x|>R}e^{|x|}p_t(z−x)dx → 0 as R → ∞, and u_k > 0 a.s. So with probability at least 1−5·2^{−k} there is a time
n ∈ {t_k+τ_{k,i}} at which the expression in S3 is at least k−3/2. By the Borel–Cantelli lemma this happens for all large k. ∎

*Consequences.* (1) Theorem 1 is optimal in its mode of convergence. (2) The sentence "approach each other … as t → ∞" of the conjecture is true in probability and false almost surely, if all Ψ of sublinear growth are admitted. The almost sure statements that may still be true, and are open here: the pullback form (data given at time −T, T → ∞; this is how [BK18, p. 7] describe the principle), and t → ∞ for
|Ψ(x)| ≤ c(1+|x|)^σ. (3) The proof works for data b·x+Ψ and b·x (use v_k+b and b; shears fix time 0, so Step 1 is the same).

**S4 (locally uniform convergence).** *Under the hypotheses of Theorem 1, for every r and for continuous versions, sup_{|y|≤r}|u(y,t)/u(0,t)−𝒢_b(y,t)/𝒢_b(0,t)| → 0 in probability, and the same for the logarithms.*
*Proof.* Let V_t(y) = u(y,t)/M^0_t(f) = ∫F_t(x)Z^{y,t}_{x,t−1}dx with F_t = u(·,t−1)/M^0_t(f), which is independent of the noise after t−1. (i) From |ζ|² ≤ (1+2/(t−1))|x−ζ|²+((t+1)/2)|x|² we get p_{t−1}(x−ζ) ≤ 3^{d/2}e^{|x|²/4}p_{t+1}(ζ) for t ≥ 2, and M^0_{t+1}(f) ≤ CM^0_t(f) for large t (proof of Lemma 4(i), z = 0, a = 1); so ⟨F_t(x)⟩ ≤ Ce^{|x|²/4}. (ii) For q ≥ 2 and |y|,|y'| ≤ r,
‖Z^{y,t}_{x,t−1}−Z^{y',t}_{x,t−1}‖_{L^q} ≤ C|y−y'|^{1/3}e^{−|x|²/3}. By hypercontractivity it is enough to take q = 2 with β√(q−1) in place of β. With h = y−y' and b a standard Brownian bridge, ‖𝒵^{y}−𝒵^{y'}‖²_{L²} = 2E[exp(β²∫_0^1R(√2b_r)dr)−exp(β²∫_0^1R(√2b_r+rh)dr)]; dropping r ∈ (1−ε,1) costs Cε, and on (0,1−ε) the two laws differ in total variation by at most C|h|ε^{−1/2} (Cameron–Martin
for the bridge, shift rh continued linearly to 0); ε ~ |h|^{2/3} gives C|h|^{2/3}. (iii) By Minkowski's inequality and Kolmogorov's criterion (q > 6d) the L^q norm of ‖V_t‖_{C^{1/12}(B(0,r))}, given F_t, is at most C∫F_t(x)e^{−|x|²/3}dx, whose mean is at most C∫e^{|x|²/4−|x|²/3}dx < ∞. So V_t is tight in C^{1/12}(B(0,r)); the same holds for 𝒢_b(·,t)/𝒢_b(0,t), whose law does not depend on t. Since V_t(0) is
bounded below in probability (Proposition 6, Step 4), pointwise convergence in probability on a finite net gives the claim. For the logarithms one needs inf_{|y|≤r}𝒢_b(y,0) > 0 a.s.: by Jensen's inequality 𝒵^{y,0}_{x,−1} ≥ exp(βΓ(x,y)−½β²R(0)) with the Gaussian field Γ(x,y) = I_1(f_1^{x,−1;y,0}), which has a continuous version, and 𝒢_b(y,0) = ∫𝒢_b(x,−1)Z^{y,0}_{x,−1}dx. ∎

*Not proved, only a possible route:* for β small (depending on d) hypercontractivity gives (CF1)–(CF3) in L^p for large p with the same rates; together with Kolmogorov's criterion in the drift, a union bound over |x| ≤ KT and the lower tails of [CCM20, Theorem 1.3] this should give, for smooth radial φ, almost sure pullback attraction for all b and all sublinear data at once, and uniqueness for almost every fixed ω. I have not written this out.

## 6. What the source asks, what is settled, novelty

**The source** ([HKNN, Section 1, pp. 2–3], read in the TeX file; the quotation on the sheet is exact): "For a fixed value of the average velocity b …, with probability one there exists a unique (up to an additive constant) global solution. This means that solutions starting from two different initial conditions … approach each other up to an additive constant as t → ∞, provided Ψ_1(x,0) and Ψ_2(x,0) are functions of sublinear growth."
No forcing is specified; the mode of convergence is not specified. For the weak-disorder case the authors have in mind the parabolic Anderson model on Z^d. Khanin and Li (Phil. Trans. R. Soc. A 380 (2022), 20210081, Section 1) state the principle in the strong form "not in the distributional sense but almost surely".

| Part of the conjecture | Settled by Theorems 1–2 (Gaussian forcing, white in time, white noise mollified in space by a bounded kernel φ ≥ 0 of compact support; d ≥ 3; β² < β²_{L²}) | Not settled |
|---|---|---|
| existence, velocity b | yes, every b (known before: b = 0 [Ki97, Theorem 2.7], [CCM20], [CNN22]; every b, every dimension [Li26, Theorem 3.1]) | – |
| uniqueness | for each fixed b, among positive solutions that do not anticipate the noise, sublinear corrections at one time; up to a random constant factor | uniqueness for a.e. fixed ω (anticipating solutions); all b at once |
| attraction | all Ψ = o(\|x\|), every b, in probability, rate for powers | almost surely in the pullback form; almost surely as t → ∞ for powers (false for some Ψ = o(\|x\|), S3) |
| region of β | whole L² region | rest of weak disorder: by Theorem 3 the local limit theorem at zero displacement suffices |
| other forcings | – | correlated in time; non-Gaussian; lattice models: there only b = 0, small β, \|ln f\| ≤ c\|x\|^{1−ε} is known [HKN26a] |

**Searches** (21 December 2026): arXiv by author (Khanin, Navarro Lameda, Junk, Lacoin, Bakhtin, L. Li, Dunlap, Janjigian, Rassoul-Agha, Cosco, Nakajima, Nakashima, Mukherjee, Gerolla) and by topic (about 35 queries); works citing [HKNN] (3), [BK18] (34), [HKN26a] (0), and arXiv:2307.05097 (10); web searches; one open preprint repository (partly unavailable). Opened and read: [HKNN] §1, [BK18] §2, [HKN26a] §§1–2, [Li26] §§1–3, [Ch26] §1,
[JL26] §1, [JKKM26] Theorem 4.3, Lemma 6.2, [COTX24] Theorem 5.14, [CCM20] §1, [CNN22] §1.4 and Theorem B.1, [Ki97] §2 (Theorem 2.7, Remark 2.8), Khanin–Li 2022 §1.

| Result | Verdict |
|---|---|
| Theorem 1, Corollary | PARTLY KNOWN in special classes, NEW AS FAR AS WE CAN TELL as stated. Known: random data that are stationary in space, square integrable and independent of the noise [Ki97, Theorem 2.7]; data bounded in mean square [JKKM26, Lemma 6.2], [Ch26, Theorem 1.7], [COTX24, Theorem 5.14] (in law); macroscopic data [CCM20], [DGRZ21]; lattice, b = 0, \|ln f\| ≤ c\|x\|^{1−ε} [HKN26a, Theorem 2]. Announced: [BK18, p. 7], [HKN26a]. For b = 0 and σ < 1/2 the necessary factorization is already in [CNN22, Theorem B.1] |
| Theorem 2(i) | KNOWN (b = 0: [Ki97], [CCM20], [CNN22]; general b by shear invariance; [Li26, Theorem 3.1]) |
| Theorem 2(ii) | NEW AS FAR AS WE CAN TELL (closest: [HKN26a, Theorem 3], time-stationary solutions on Z^d, b = 0; [Ch26, Theorem 1.2], [JKKM26, Theorem 4.3(c)], uniformly bounded second moments) |
| Theorem 3 | NEW AS FAR AS WE CAN TELL; that the results should extend beyond the L² region by way of local limit theorems is suggested in [HKN26a, remark 4 after Theorem 3] |
| S3 | not found in the literature |

**The literature named in the task.** Junk (J. Eur. Math. Soc. 2025, arXiv:2307.05097) and [JL26, Theorem 1]: local limit theorem for polymers on Z^d beyond L², respectively in the whole weak-disorder phase, for |x| = O(√n); for |x| = o(n) and β < β_c it is stated as a conjecture there, and for tilted walks the critical point may be smaller. So on the lattice Theorem 3 has no
direct analogue: its proof needs shear invariance. No statement on global solutions. Dunlap–Graham–Ryzhik (Comm. Math. Phys. 2021), Bakhtin–Li, Bakhtin–Cator–Khanin, Janjigian–Rassoul-Agha–Seppäläinen (arXiv:2211.06779 = [JRS22]), [Li26, Theorems 3.2, 3.3]: d = 1, by ordering or by polymers in the strong disorder regime. Dunlap–Gu: periodic Burgers flow; a quenched local limit
theorem for stochastic flows (arXiv:2105.07907), another equation. Groathouse–Janjigian–Rassoul-Agha (Trans. Amer. Math. Soc. 2025, arXiv:2306.17714): existence of generalized Busemann functions, hence in effect of global solutions, for polymers on lattices in all dimensions; no uniqueness or attraction. Hurth–Khanin–Navarro Lameda: [HKN26a] and its companion arXiv:2605.09377; no continuous-space
sequel was found. None of these contains Theorem 1, 2 or 3.

In d = 1 the principle is known almost surely ([BCK14], [BL19], [JRS22], [Li26]). [JRS22] show that synchronization holds simultaneously for all slopes outside a random set that is at most countable, and almost surely empty or almost surely dense. So "one null set for all b" may need exceptional b and should be formulated with care.

## 7. Fixes (all minor; exact replacement text)

**F1** (Section 1, the paragraph "These are the statements of the conjecture on the sheet …" up to "is also asked)."; the same for the first two sentences of Section 7). Replace by: "For this forcing and each fixed b the theorems give the existence of a global solution with average velocity b; its uniqueness, up to a random constant factor, among the solutions that do not anticipate the noise (the exceptional null set may depend on the solution);
and attraction of all data b·x + sublinear, in probability, for each y. They do not give uniqueness for almost every fixed realization of the noise without the non-anticipation hypothesis, almost sure convergence, or one null set for all b."
**F2** (Section 7, Open, item (3)). Replace by: "(3) almost sure convergence, in the pullback form for all sublinear Ψ, or as t → ∞ for |Ψ(x)| ≤ c(1+|x|)^σ; one exceptional null set for all b (this is how [HKN26a, Introduction] states the conjecture; [BK18, Conjecture 1] asks, for every b, for a unique solution that is time-stationary modulo additive constants); uniqueness for almost every fixed ω". The same change in the claim ledger and in "Not claimed".
**F3** (Section 8, "Existence"). Replace "uniqueness and attraction only in d = 1 [Li26, Theorem 3.2]" by "uniqueness only in d = 1 [Li26, Theorem 3.2]; for data in a class 𝓑(b), tightness of the time-averaged laws in every dimension and almost sure pullback attraction in d = 1 [Li26, Theorem 3.3]". The same in Section 12.
**F4** (Section 8, Verdict, last sentence). Replace by: "Uniqueness from the growth at one single time we have not seen even as an announcement. That the results should hold in the L² region, and that local limit theorems give hope for all of weak disorder, is said in [HKN26a, remark 4 after Theorem 3]; the reduction to one point by shear invariance is new as far as we can tell."
**F5** (Section 8, Kifer). Replace "(Theorem 2.7 according to our helper search, … [HKN26a, pp. 3–4])" by "(Theorem 2.7, checked in the paper: random initial data that are stationary in space, square integrable and independent of the noise; convergence in probability to E f(0) times the stationary solution; small coupling)".
**F6** (Section 12, "This is Kifer's continuous setting."). Replace by: "For smooth φ this is a special case of Kifer's setting." (Kifer assumes a covariance that is smooth in space and has small, decaying correlations.)
**F7** (Sections 1, 12: "smooth in space"). Replace by "mollified in space": φ is only bounded and measurable.
**F8** (Section 12, Remark (1), last sentence). Replace by: "For polymers on Z^d in discrete time and an i.i.d. environment this local limit theorem is known in the whole weak-disorder phase \cite{JL26}, but the reduction uses shear invariance, so it does not give Theorems A and B on the lattice."
**F9** (Section 12, definition of a positive global solution). Add that u(·,s) is jointly measurable in (x,ω), and say "up to a (random) additive constant". Say in which sense Φ_b has velocity b: (Φ_b(x,t)−b·x)/|x| → 0 in probability as |x| → ∞, because the law of Z^{x,t,(b)}_{−∞} does not depend on x.
**F10** (credits). Add: existence for b = 0 is due to [Ki97] (see also [CCM20], [CNN22]); [DGRZ21] = A. Dunlap, Y. Gu, L. Ryzhik, O. Zeitouni, Arch. Ration. Mech. Anal. 242 (2021), 827–873, arXiv:1808.07557: for small β and forcing *correlated in time*, a stationary solution and attraction of macroscopic data; [Dun20] = A. Dunlap, Nonlinearity 33 (2020), 6480–6501: stationary solutions in d = 2, 3; [CNN22, Theorem B.1]
for the factorization in the range |y−x| = o(T^{3/4}).
**F11** (Remark 4 in Section 6). After "Lemmas 2 and 3 and (LLT)" add "invariance of the law under time reversal, and the L¹-continuity in the drift at finite horizons". In Theorem 1 say that C_η depends also on c, σ, b, r, d, β, φ.
**F12** (sheet, "Precise restatement"; only after S3 has been checked independently). After the conjecture add: "The source does not say in which sense the solutions approach each other. As $t\to\infty$ this cannot be almost sure convergence for all $\Psi_i$ of sublinear growth; the natural readings are convergence in probability, or almost sure convergence when the data are given at time $-T$ and $T\to\infty$."

## 8. Files, log, unfinished

`code_audit_A/n214_text.tex`: corrected sheet text (compiled in a copy of the sheet under /tmp). `code_audit_A/check_beta0.py`, `check_first_chaos.py` with their outputs.
Log (PT): 15:29 start; 15:33 first version; 15:33–15:52 sources and searches; 15:41–15:43 tests; 15:47–15:55 S1–S4 and this version; 15:56–16:00 sheet text and second reading of this file, text compiled in two variants (without and with the OPTIONAL parts), 7 pages, no overfull boxes, no undefined references.
Reference codes are those of the report; [BCK14], [BL19], [HKNN], [HKN26a] = \cite{BCK}, \cite{BL1}, \cite{HKNN}, \cite{HKN26} on the sheet.
Not done: S1–S4 have been checked by me only; the route for small β at the end of Section 5 is not written out; the full text of the preprint on the Poisson environment (Remark 4 of the report) was not checked, and the report claims nothing from it.
