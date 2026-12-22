Curated by Paata Ivanisvili

# N118, part 2: blind reconstruction A2 (level 1)

**Statements:** `blind_statements_A2.md` (md5 `33e02c49e8eafa1238049942e9d1726e`), claims C1, C2, C3 and the question on the exponent 2.
**Files read for this part:** the statements file and `RULES_BLIND2.md`. The hints `blind_hints_A2.md` were not opened. From my work on part 1 I also knew the introduction of `paper/busemann-k-intersection/main.tex` (allowed) and my own report `blind_reconstruction_A.md`; no result of part 1 is used below.
After the proofs were on file (05:34 PT) I also looked at the list of statements and the review of earlier results in that paper, for Section 11.
**Not opened:** constructor files, sketches, notes, audit files, the sheet N118, other folders under `targets/`, git history.

## Verdicts

| Claim | Verdict | Level | Remark |
|---|---|---|---|
| C1 (functions, local, L^p) | **PROVED** | 1 | the proof gives the stronger bound −log R(f) ≥ c ∫ min(φ², \|φ\|^p) dσ, see (4.1) |
| C2 (star bodies, local, volume metric) | **PROVED** | 1 | from C1; no convexity, I_kK need not exist |
| C3 (L_K close to L_B) | **PROVED** | 1 | from C2; also V_k(K)/V_k(B_K) ≤ exp(−c d(K)²) for these K |
| Can the exponent 2 be smaller in C1 or C2? | **NO**, 2 is optimal in both | 1 | f = 1+εY and ρ_K = 1+εY with Y a spherical harmonic of degree 4 |

No correction of the statements is needed. All constants C, c > 0 below depend only on n and k (n ≥ 2, 0 < k < n/2) and may change from line to line.

## 1. Facts on T_k

Notation: H_m = spherical harmonics of degree m, Π_m the orthogonal projection onto H_m, ω_n = |B|, B the unit ball, ⊥ means orthogonal in L²(σ). Functions are real and even. Λ = T_k/T_k1. Note 1 < p < 2 < q, 1/p + 1/q = 1, p−1 = k/(n−k), q−1 = (n−k)/k.

**(1.1) Multipliers.** The Fourier transform of |x|^{−n+k}Y(x/|x|), Y ∈ H_{2j}, is (−1)^j 2^k π^{n/2} Γ(j+k/2)/Γ(j+(n−k)/2) · |ξ|^{−k}Y(ξ/|ξ|) (Bochner–Hecke). Hence Λ = λ_j on H_{2j} with

λ_0 = 1, λ_j = (−1)^j ∏_{i<j} (2i+k)/(2i+n−k).

As k < n−k, |λ_j| is strictly decreasing, and |λ_j| = O(j^{−(n/2−k)}). Moreover

**(1.2)** (q−1)λ_1² = ((n−k)/k)·(k/(n−k))² = p−1, and λ_2² = λ_1²((2+k)/(2+n−k))² < λ_1².

**(1.3) Level sets.** Let h ∈ L^r(S) and g(x) = |x|^{−n/r}h(x/|x|). In polar coordinates |{|g|>s}| = ω_n s^{−r}∫|h|^r dσ. We use this for r = p (n/p = n−k, g = f_[k]) and r = q (n/q = k, g = the Fourier transform of f_[k]).

**(1.4) Boundedness.** Λ is bounded L²→L^q, L^p→L² and L^p→L^q.
- *L²→L^q.* By (1.1) Λ maps L²(S) into the Sobolev space H^s(S), s = n/2−k > 0. Since k/n − (1/2 − s/(n−1)) = (n−2k)/(2n(n−1)) > 0, we have 1/q > 1/2 − s/(n−1), and H^s(S^{n−1}) ⊂ L^q.
- *L^p→L².* This is the dual statement (Λ is self-adjoint).
- *L^p→L^q.* By (1.3) f_[k] lies in weak L^p(ℝⁿ) with quasi-norm ω_n^{1/p}‖f‖_p. The Fourier transform maps L¹→L^∞ and L²→L², hence weak L^p → weak L^q for 1<p<2 (Marcinkiewicz interpolation). By (1.3) the weak L^q quasi-norm of the transform is ω_n^{1/q}‖T_kf‖_q.

In particular T_kf ∈ L^q(S) for f ∈ L^p(S), Λ acts by the multipliers λ_j (density of L² in L^p), and ∫Λf dσ = ∫f dσ.

## 2. Linear invariance

For M ∈ GL(n) put f^M(θ) = |Mθ|^{−n+k} f(Mθ/|Mθ|), that is, (f^M)_[k](x) = f_[k](Mx). Then (f^M)^{M′} = f^{MM′}, and for E = {|Mx| ≤ 1} we have ρ_E(θ) = 1/|Mθ|, so f_E = 1^M. Hence the set {a f_E} is invariant under f ↦ f^M.

By (1.3) with s = 1, ω_n‖f^M‖_p^p = |{x: |f_[k](Mx)|>1}| = |det M|^{−1}ω_n‖f‖_p^p. The Fourier transform of f_[k](Mx) is |det M|^{−1}u(M^{−T}ξ), u = (f_[k])^, so ω_n‖T_kf^M‖_q^q = |det M|·|{|u| > |det M|}| = |det M|^{1−q}ω_n‖T_kf‖_q^q. Since 1/q − 1 = −1/p:

**(2.1)** ‖f^M‖_p = |det M|^{−1/p}‖f‖_p, ‖T_kf^M‖_q = |det M|^{−1/p}‖T_kf‖_q, so R(f^M) = R(f) and dist(f^M) = dist(f).

## 3. Normal form

**Lemma 1.** There are ε_0 ∈ (0,1) and C_0 such that for every g ∈ L^p(S) with ‖g−1‖_p ≤ ε_0 there are M ∈ GL(n) and a > 0 with g^M = a(1+φ), φ ⊥ H_0⊕H_2, ‖φ‖_p ≤ C_0‖g−1‖_p.

*Proof.* Let Sym_0 be the space of symmetric n×n matrices of trace 0; X ↦ θ^TXθ is an isomorphism Sym_0 → H_2. For X ∈ Sym_0 near 0 let M = I+X and let Y ∈ H_2, regarded as a quadratic form on ℝⁿ. Substitute θ = M^{−1}ω/|M^{−1}ω|, dσ(θ) = |det M|^{−1}|M^{−1}ω|^{−n}dσ(ω), |Mθ| = 1/|M^{−1}ω|:

(3.1) ∫ g^M Y dσ = |det M|^{−1} ∫ g(ω) |M^{−1}ω|^{−k−2} Y(M^{−1}ω) dσ(ω), and ∫ g^M dσ = |det M|^{−1} ∫ g(ω)|M^{−1}ω|^{−k} dσ(ω).

The kernels are smooth in (X, ω) for X near 0. So 𝓜(X,g) = Π_2(g^{I+X}) is a C^∞ map from (a neighbourhood of 0 in Sym_0) × L^p(S) to H_2, linear in g; note that no derivative falls on g. We have 𝓜(0,1) = 0, and 1^{I+X} = |(I+X)θ|^{−n+k} = 1 − (n−k)θ^TXθ + O(|X|²), so ∂_X𝓜(0,1) is X ↦ −(n−k)θ^TXθ, an isomorphism Sym_0 → H_2. The implicit function theorem gives, for ‖g−1‖_p ≤ ε_0, a matrix X with 𝓜(X,g) = 0 and |X| ≤ C‖g−1‖_p.

Put a = ∫g^M dσ. By (3.1) |a−1| ≤ C‖g−1‖_p, so a > 0 for small ε_0. With φ = g^M/a − 1 we have Π_0φ = 0 and Π_2φ = 0. Finally ‖g^M−1‖_p ≤ ‖(g−1)^M‖_p + ‖1^M−1‖_p ≤ C‖g−1‖_p + C|X| ≤ C‖g−1‖_p by (2.1), hence ‖φ‖_p ≤ C_0‖g−1‖_p. ∎

## 4. The local inequality

**Lemma 2.** There are ε_1, c_1 > 0 such that for φ ∈ L^p(S) with φ ⊥ H_0⊕H_2 and ‖φ‖_p ≤ ε_1

**(4.1)** log R(1+φ) ≤ −c_1 ∫ min(φ², |φ|^p) dσ and log R(1+φ) ≤ −(c_1/2)‖φ‖_p².

*Proof.* **Parameters.** By (1.2) λ_2² = (1−4ε)λ_1² with some ε ∈ (0,1/4), depending on n, k only.

**Two scalar inequalities.** (a) There are κ ∈ (0,1) and c_κ > 0 with
|1+t|^p ≥ 1+pt+(p(p−1)/2)(1−ε)t² for |t| ≤ κ, and |1+t|^p ≥ 1+pt+c_κ|t|^p for |t| > κ.
Indeed h(t) = |1+t|^p−1−pt is strictly convex with h(0) = h′(0) = 0, so h > 0 for t ≠ 0; h(t)/t² → p(p−1)/2 at 0, and h(t)/|t|^p is continuous and positive on |t| ≥ κ with limit 1 at ±∞.
(b) There is C with |1+t|^q ≤ 1+qt+(q(q−1)/2)(1+ε)t²+C|t|^q for all real t: near 0 by Taylor's formula (q > 2), and away from 0 because the left side minus 1+qt is O(|t|^q) there.

**Splitting.** Let φ_1 = φ·1{|φ| ≤ κ}, φ_2 = φ−φ_1, A = ∫φ_1² dσ, D = ∫|φ_2|^p dσ. Then D ≤ ‖φ‖_p^p and A ≤ κ^{2−p}‖φ‖_p^p, so A and D are small with ε_1.

**Denominator.** By (a) and ∫φ = 0, ∫|1+φ|^p ≥ 1+x with x = (p(p−1)/2)(1−ε)A + c_κD ≥ 0. As log(1+x) ≥ x−x²/2,

(4.2) log‖1+φ‖_p ≥ ((p−1)/2)(1−ε)A + (c_κ/p)D − C(A²+D²).

**Numerator.** By (b) and ∫Λφ = ∫φ = 0, and by log(1+y) ≤ y,

(4.3) log‖Λ(1+φ)‖_q = log‖1+Λφ‖_q ≤ ((q−1)/2)(1+ε)‖Λφ‖_2² + C‖Λφ‖_q^q.

*The term ‖Λφ‖_2².* First, ‖Λφ_2‖_2 ≤ C‖φ_2‖_p = CD^{1/p}. Next, Π_{2j}φ_1 = −Π_{2j}φ_2 for j = 0, 1, and ‖Π_{2j}φ_2‖_2 ≤ C‖φ_2‖_1 ≤ CD^{1/p}. Since |λ_j| ≤ |λ_2| for j ≥ 2, ‖Λφ_1‖_2² ≤ λ_2²A + CD^{2/p}. Therefore, by ‖u+v‖² ≤ (1+ε)‖u‖²+(1+1/ε)‖v‖²,

‖Λφ‖_2² ≤ (1+ε)λ_2²A + CD^{2/p}.

*The term ‖Λφ‖_q^q.* By (1.4), L²→L^q for φ_1 and L^p→L^q for φ_2, ‖Λφ‖_q^q ≤ C(A^{q/2}+D^{q/p}).

With (q−1)λ_2² = (1−4ε)(p−1) and (1+ε)²(1−4ε) ≤ 1−2ε, (4.3) becomes

(4.4) log‖Λ(1+φ)‖_q ≤ ((p−1)/2)(1−2ε)A + C(D^{2/p}+A^{q/2}+D^{q/p}).

**Conclusion.** Subtract (4.2) from (4.4):

log R(1+φ) ≤ −((p−1)ε/2)A − (c_κ/p)D + C(A²+A^{q/2}) + C(D²+D^{2/p}+D^{q/p}).

All exponents in the error terms are larger than 1, because q > 2 > p. For small ε_1 the errors are at most half of the main terms, so log R(1+φ) ≤ −c_1(A+D). On {|φ| ≤ κ} we have φ² = min(φ²,|φ|^p), so A+D ≥ ∫min(φ²,|φ|^p). And ‖φ‖_p ≤ ‖φ_1‖_2+‖φ_2‖_p gives ‖φ‖_p² ≤ 2A+2D^{2/p} ≤ 2(A+D), as D ≤ 1. ∎

*Why the splitting is needed.* For p < 2, φ ∈ L^p need not be in L², and the expansion of |1+t|^p to second order fails for large t. The loss ‖φ_2‖_p² on the side of Λ is of smaller order than the gain ∫|φ_2|^p.

## 5. Proof of C1

Let δ ≤ 1/4 and dist(f) ≤ δ. Choose E = {|Mx| ≤ 1} and a real with ‖f−af_E‖_p ≤ 2δ‖f‖_p. Then a ≠ 0. Put g = (f/a)^{M^{−1}}. By Section 2, g−1 = ((f−af_E)/a)^{M^{−1}}, and all norms are multiplied by the same factor, so ‖g−1‖_p ≤ 2δ‖g‖_p ≤ 2δ(1+‖g−1‖_p) and ‖g−1‖_p ≤ 4δ. If 4δ ≤ ε_0, Lemma 1 gives g^{M′} = a′(1+φ) with φ ⊥ H_0⊕H_2, ‖φ‖_p ≤ 4C_0δ. If also 4C_0δ ≤ min(ε_1, 1/2), then by (2.1) and (4.1)

log R(f) = log R(1+φ) ≤ −(c_1/2)‖φ‖_p².

Also dist(f) = dist(1+φ) ≤ ‖φ‖_p/‖1+φ‖_p ≤ 2‖φ‖_p. Hence R(f) ≤ exp(−(c_1/8)dist(f)²).

*Equality.* If R(f) = 1, then φ = 0, so f = a″·1^{M″} is a multiple of some f_{E′}. Conversely R(af_{E′}) = R(1) = 1 by (2.1). ∎

## 6. Proof of C2

Let K be an origin-symmetric star body and f = f_K = ρ_K^{n−k}. Since p(n−k) = n, |K| = ω_n∫ρ_K^n dσ = ω_n‖f‖_p^p. Since ‖x‖_K^{−n+k} = f_[k](x), (1.3) with s = 1 gives V_k(K) = ω_n‖T_kf‖_q^q. For B_K the function f is the constant ‖f_K‖_p. Therefore

**(6.1)** V_k(K)/V_k(B_K) = R(f_K)^q.

**(6.2)** dist(f_K) ≤ d(K)^{1/p}: for x, y ≥ 0, |x−y|^p ≤ |x^p−y^p|, so ‖f_K−f_E‖_p^p ≤ ∫|ρ_K^n−ρ_E^n|dσ = |K△E|/ω_n.

**(6.3)** If dist(f_K) ≤ 1/8, then d(K) ≤ C dist(f_K). Let τ > dist(f_K), τ ≤ 1/4, and ‖f_K−af_E‖_p ≤ τ‖f_K‖_p. Then a > 0 (for a ≤ 0 the left side is at least ‖f_K‖_p), and af_E = f_{E′} with E′ = a^{1/(n−k)}E. By |x^p−y^p| ≤ p|x−y|(x+y)^{p−1} and Hölder's inequality with exponents p and p/(p−1),
|K△E′|/ω_n ≤ p‖f_K−f_{E′}‖_p‖f_K+f_{E′}‖_p^{p−1} ≤ pτ·3^{p−1}‖f_K‖_p^p = 3^{p−1}pτ|K|/ω_n. Let τ → dist(f_K).

Let δ_1, c be the constants of C1 and let d(K) ≤ δ := min(δ_1, 1/8)^p. By (6.2) C1 and (6.3) apply, and by (6.1)

V_k(K)/V_k(B_K) ≤ exp(−qc dist(f_K)²) ≤ exp(−c′d(K)²).

Equality gives R(f_K) = 1, so f_K = af_E, a > 0, and K = E′ is a centred ellipsoid. Conversely V_k(E) = V_k(B_E) by (6.1) and C1. ∎

## 7. Proof of C3

*Invariance.* For M ∈ GL(n): ∫_{MK}xx^Tdx = |det M|·M(∫_Kxx^Tdx)M^T and |MK| = |det M||K|, so L_{MK} = L_K. Since f_{MK} = (f_K)^{M^{−1}}, (6.1) and (2.1) show that V_k(MK)/V_k(B_{MK}) = V_k(K)/V_k(B_K); also d(MK) = d(K), and M maps centred ellipsoids to centred ellipsoids. So we may assume that ∫_Kxx^Tdx is a multiple of the identity and |K| = ω_n, B_K = B.

*Bathtub estimate.* Now L_K²/L_B² = ∫_K|x|²dx/∫_B|x|²dx, and ∫_B|x|² = nω_n/(n+2). Let m = |K∖B| = |B∖K|. Then

∫_K|x|² − ∫_B|x|² = ∫_{K∖B}(|x|²−1) + ∫_{B∖K}(1−|x|²) ≥ ∫_{B∖K}(1−|x|²) ≥ ω_n∫_0^{m/ω_n}(1−(1−u)^{2/n})du ≥ m²/(nω_n).

(Among subsets of B with volume m the last integral is smallest for the outer shell; with u = 1−|x|^n and (1−u)^{2/n} ≤ 1−2u/n.) Hence

**(7.1)** |K△B|/|K| = 2m/ω_n ≤ 2 ( (n²/(n+2)) (L_K²/L_B² − 1) )^{1/2}.

(In particular L_K ≥ L_B always.) If L_K ≤ (1+η)L_B with small η, then d(K) ≤ |K△B|/|K| ≤ δ with the δ of C2. So C2 applies: V_k(K) ≤ exp(−cd(K)²)V_k(B_K) ≤ V_k(B_K), and V_k(K) = V_k(B_K) only for centred ellipsoids. ∎

## 8. The exponent 2 is optimal in C1 and in C2

Fix Y ∈ H_4, Y ≠ 0. For C1 take f_ε = 1+εY; for C2 take K_ε with ρ = 1+εY (a smooth body, convex for small ε), so f_{K_ε} = (1+εY)^{n−k}.

**Deficit.** In both cases the function is 1+εh_ε with h_ε bounded in every C^m(S), uniformly in ε; Λh_ε is then bounded as well. So log‖1+εh_ε‖_p = ε∫h_ε + O(ε²), log‖1+εΛh_ε‖_q = ε∫h_ε + O(ε²), and −log R ≤ Cε². (For f_ε the exact second order term is ((p−1)−(q−1)λ_2²)‖Y‖_2²ε²/2.)

**Distance.** *Claim.* Let r > 0, s ≥ 1 and F_ε = 1+bεY+O(ε²) uniformly on S, b ≠ 0. Then inf_N‖F_ε−(θ^TNθ)^{−r}‖_{L^s(σ)} ≥ cε for small ε > 0, N running over the positive definite matrices.
*Proof.* Otherwise there are ε_i → 0 and N_i with ‖F_{ε_i}−h_i‖_s = o(ε_i), h_i = (θ^TN_iθ)^{−r}. Then h_i → 1 in L^s, so θ^TN_iθ → 1 in measure. On the finite dimensional space of quadratic forms, convergence in measure is convergence of the coefficients, so X_i := N_i−I → 0, and h_i = 1−rθ^TX_iθ+O(|X_i|²) uniformly. The projections Π_m are bounded on L^s. Applying Π_0+Π_2 gives r|X_i| ≤ C|X_i|²+Cε_i²+o(ε_i), so |X_i| = o(ε_i). Applying Π_4 gives bε_iY = o(ε_i), a contradiction. ∎

- *C1.* For a > 0, af_E = (θ^TNθ)^{−(n−k)/2} for some N; for a ≤ 0, ‖f_ε−af_E‖_p ≥ ‖f_ε‖_p, as f_ε > 0. The claim with r = (n−k)/2, s = p gives dist(f_ε) ≥ cε.
- *C2.* |K△E|/ω_n = ∫|ρ_K^n−ρ_E^n|dσ, ρ_K^n = 1+nεY+O(ε²), ρ_E^n = (θ^TNθ)^{−n/2}. The claim with r = n/2, s = 1 gives d(K_ε) ≥ cε.

If C1 or C2 held with an exponent s < 2, we would have cε^s ≤ Cε² for all small ε > 0, which is false. So 2 is the smallest possible exponent, even for smooth convex bodies K. ∎

## 9. Remarks

1. Where the neutral directions go: by (1.2) the second variation of log R vanishes exactly on H_0⊕H_2. These are the tangent directions of the orbit {af_E}. Lemma 1 removes them, and the gap λ_2² < λ_1² gives strict negativity on H_4, H_6, …
2. The first bound in (4.1) is stronger than the quadratic one: on the set {|φ| ≥ 1} the deficit controls ∫|φ|^p, and not only its power 2/p > 1.
3. Evenness is used: odd harmonics do not occur, and T_kf is real.
4. The argument is local. It says nothing about star bodies far from all ellipsoids.

## 10. Numerical tests (evidence only)

`code_blind_A2/test_local.py`, output `test_local_output.txt` (zonal functions with spherical harmonics up to degree 998, except the test on the circle).
- Second variation: (q−1)λ_1²/(p−1) = 1 to 12 digits, and −log R(1+εY)/ε² for zonal Y ∈ H_4 agrees with the formula in Section 8 (6 pairs (n, k)).
- 4501 functions in the normal form of Lemma 1 with ‖φ‖_p < 0.35, smooth ones and narrow spikes or dents with |φ| up to 26.5: always R < 1. The smallest value of −log R/‖φ‖_p² for the five pairs (n, k) is between 0.067 and 0.134 (the limit for εY, zonal Y ∈ H_4, is between 0.071 and 0.162); the smallest value of −log R/∫min(φ²,|φ|^p) is between 0.053 and 0.116.
- C1 directly, for n = 2 and even functions on the circle that are not zonal (k = 0.3, 0.5, 0.8; 880 functions, relative perturbations up to 15.4): the distance is bounded from above by minimization over a and E. Always R < 1, and −log R/dist² ≥ 0.076.
- Bodies with a spike, an equatorial fin or a dent: V_k(K)/V_k(B_K) < 1; an ellipsoid with axes 1:2 gives 1.00000000.
- (7.1): the quotient of the two sides is at most 0.46 for 8000 bodies in dimensions 3 and 5.
- A first version of test 2 omitted the factor det M in the normalization and gave quotients near 0.0004. After the correction the moments ∫φ and ∫φY vanish to 10^{−10}.

## 11. Literature

Searched on arXiv and on the web after 05:34 PT. I did not find C1, C2 or C3, nor any version of V_k(K) ≤ V_k(B_K) with a remainder term. No result came from a copy of this repository. The closest sources (for Yaskin I read Theorem 5 with its proof and the statement of Theorem 2; for the other papers only the abstracts and the main statements):
- V. Yaskin, *On a generalization of Busemann's intersection inequality*, J. Funct. Anal. (2024), arXiv:2208.03882. **Theorem 5** is the local theorem for real 0 < k < n/2 when K is close to the ball in the *Banach–Mazur distance*, with equality only for centred ellipsoids. There K is uniformly close to an ellipsoid, and the statement has no remainder term. His proof uses the same multipliers and the same gap; the isotropic position makes the H_2 part small, and the second order expansion is made for uniformly small φ. His Theorem 2 gives the bound L^p→L^q of (1.4) by Stein interpolation. New in C1–C3: the distance is L^p or volume, so large deviations on small sets are allowed (this needs the splitting in Lemma 2 and the normal form in L^p), the remainder is quadratic, and C1 allows functions that change sign.
- M. Christ, *A sharpened Hausdorff–Young inequality*, arXiv:1406.1210, Theorems 1.1–1.3. The same scheme for the Hausdorff–Young inequality on ℝⁿ: a quadratic remainder in the L^p distance to the extremizers, 1 < p < 2, the exponent 2 optimal, and a splitting of the perturbation at a small threshold. A record of C1 should cite it for the method. C1 does not follow from it, because the functions f_[k] are only in weak L^p.
- M. Christ, *On an extremization problem concerning Fourier coefficients*, arXiv:1506.00153: quadratic stability near ellipsoids for indicator functions, for another functional.
- S. Spektor, arXiv:2607.09412 (2026), k = 1: spectrum of the squared intersection body operator at the ball, neutral directions H_2, gap on H_4, and local stability of the equation I²K = cK in a Sobolev norm. I found no volume inequality in it.
- (7.1) is an elementary stability form of the standard fact L_K ≥ L_B.

## 12. Time line (22 December 2026, Pacific time)

- 05:23 statements of part 2 read; proof plan. 05:26–05:32 tests. 05:34 first version with complete proofs on file (level 1, no hints, no literature search before this time). 05:34–05:40 literature search (Section 11). 05:44 test on the circle added; final reading; the proofs are unchanged since 05:34. FINAL.
