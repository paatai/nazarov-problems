Curated by Paata Ivanisvili

# N213, cube, rate c d t/(2+log(1/t))^k for all p > 2 (constructor_P4.md, constructor_P4b.md): hostile audit

Audited files (folder `n213_P4_audit_version/`): `constructor_P4.md`, md5 b2bec6f896cb95a85d9e4f438d151c37 (p = 4); `constructor_P4b.md`, md5 68959c69f19d87ee4908e03cb875bb7f (all p > 2). Audit started 30 December 2026, 15:52 PT.
Independence: I audited the earlier claims W, W2, SC and STAR of N213. No blind report and no other report on P4 or P4b was opened.

## 0. Verdict table (final, 18:01 PT)

| Claim | Verdict | Remarks |
|---|---|---|
| P4, Lemma 1 (local Bochner identity, factor of the diagonal terms, 4pp′ = 1−e^(−2s)) | **VALID** | also proved another way, Section 3 (a) |
| P4, Lemma 2 (J′, J″ with r moving), Lemma 3 | **VALID** | checked with exact derivatives |
| P4, Theorem 1 (M ≤ m for all later times) | **VALID** | |
| P4, Theorem 2 (r_0 → 0, constants 3/20, 3/80) | **VALID** | |
| P4b, Lemmas 1–3 (flows, squaring, formula (3.1), max of the errors) | **VALID** | |
| P4b, Lemma 4 (four-point inequality, all sizes, s ∈ (0,1)), Lemma 5 | **VALID** | |
| P4b, Theorem 1 (ε̂ = κ(ϱ), Jensen, total time (1+A)^kτ) | **VALID** | |
| P4b, Theorem 2 (all constants) | **VALID** | |
| "New result" | **VALID WITH FIXES** | **no new rate for any p**: P4, and P4b for p ≤ 4, is item (ix) of the sheet, with the same inequalities; for p > 4 the rate is not better than that of Cortooms, for p > 8 it is weaker. Exact text: Section 2, Fix 1 and Fix 2 |
| Section 6: removal of the last logarithm | **NOT PROVED** | one missing inequality (III); it would give the linear rate for every p > 2; it passed all tests |

## 1. Step table (first complete reading, 16:05 PT; every line derived again by hand)

### constructor_P4.md (p = 4)

| Step | What I checked | Result |
|---|---|---|
| (2.1), (2.2) | N^j f = D_jf/2; D_jN^jf = D_jf; Gamma_2 = (1/16) sum over i != j + (1/4) sum_j | OK |
| Lemma 1 (a) | exchange y, y^j; E_mu Gamma(f) = E_mu Re<f,N_mu f>, also for values in a Hilbert space | OK |
| Lemma 1 (b), i != j | the factor mu(y^j)/mu(y) depends on y_j only, so N_mu^j commutes with D_i | OK |
| Lemma 1 (c), i = j | masses mp, mp': (1/16)(1/p+1/p')m = m/(16pp'); quotient 1/(4pp') = 1/(1-e^(-2s)) = 1+kappa | OK |
| Lemma 2 | J' with r' = C; coefficients (2+C)^2, 8(2+C), 8 against 16 | OK |
| Lemma 3 | <<Nv,v>> >= 0; -J' >= 4<<Gamma,v>>, so 8 kappa<<v,Gamma>> <= -2 kappa J'; Lemma 1 with s = r/2 gives kappa = 1/(e^r-1); M' <= 2 kappa M; derivative of log(1-e^(-r)) is C kappa | OK |
| Theorem 1 | M <= m(1-e^(-r))^(2/C) <= m for all later times; J <= E\|P_tau f\|^4 <= C_f e^(-4d tau); so m >= 4d | OK |
| Theorem 2 | Theorem 1 for P_tau f and r(tau); P_(r/2)\|u\|^2 >= \|P_(r/2)u\|^2; r_0 -> 0; total time (1+C/2)tau | OK |
| Theorem 2, constants | C = 2m, tau = t/(1+m), Cs >= t/2, (t/(2 sqrt e))^(1/m) >= 1/(2 sqrt e) = 0.3033; 0.1516 > 3/20; t >= 1: floor(t) >= t/2 | OK |

### constructor_P4b.md (all p > 2)

| Step | What I checked | Result |
|---|---|---|
| Lemma 2 | (F1), (F2) with a = 1+c, eps = kappa(rho); M > 0 | OK |
| Lemma 3, (F1) and (3.1) | 2M NM = N(M^2)+2Gamma(M); all three groups of terms (a^2, a, 1) recomputed | OK |
| Lemma 3, (F2) | the inequality for w'' is pointwise, P_rho keeps the order; second derivative of P_rho w; Cauchy-Schwarz with aN_mu M+2G; error a^2 kappa Gamma(M)+2 eps MG <= max(eps, a kappa) g | OK |
| Lemma 4, i = j | z <= sP/2 (convexity), Qz = 1+sinh((2s-1)y)/sinh y, both cases of s | OK |
| Lemma 4, i != j | expansion at one corner, cancellation along the edges, U and V, exponents s(eta+2) = eta and (1-s)(eta+1)-s = 1 | OK, all sizes, all s in (0,1) |
| Lemma 5 | completion of the square; <2nu+a l/q> = <2nu+ah>; middle term is a^2 times Lemma 4; 2qJ<nu> <= -J' | OK |
| 4.1 | rho_(i+1) = a_i rho, c = A a_i; x/(e^(2x rho)-1) decreases, so eps stays kappa(rho) | OK |
| 4.2, 4.3 | weight (1-e^(-2 rho))^(-1/A); J <= E\|P_sigma f\|^p <= C_f e^(-pd sigma) | OK |
| 4.4 | M_i >= \|P_(rho_1+...+rho_i)u\|^(2^i); sum of the rho_i; total time (1+A)^k tau | OK |
| Theorem 2, constants | X = m tau <= 1, log(e/X) <= km+log 2, factor e^(-k)/2 | OK |

## 2. Issues and exact text of the fixes (16:12 PT)
No mathematical error found in either file. The fixes concern what is claimed to be new.

**Fix 1 (P4, status line and Section 1).** Add after Theorem 2:
> *Relation to item (ix) of the sheet.* Theorem 1 is the case q = 2 of the inequality −(∂_t+L∂_T)log B(t,T) ≥ 2qd(1−e^(−2T))^(1/L), B(t,T) = E(P_T|P_tf|²)^q, of item (ix) (put T = r/2, L = C/2; then B = E|P_tf|²P_r|P_tf|²), and Lemma 3 is the case q = 2 of the differential inequality there. Theorem 2 has the same rate as item (ix) for p = 4, with a better constant (3/20 against 1/27). Only the form of the proof and the constant are new.

**Fix 2 (P4b, title, Section 1, last line).** Replace "No constant depends on n or d. For 2 < p ≤ 4 exactly one logarithm is lost." by
> No constant depends on n or d. For 2 < p ≤ 4 the rate is that of item (ix) of the sheet (one logarithm). For 4 < p ≤ 8 there are two logarithms, as in the bound of Cortooms (rate c_p d/(1+⌊log₂d⌋)² for all p ≥ 2, and a version with log(1/t) in his formal proofs). For p > 8 there are k ≥ 3 logarithms, and the bound of Cortooms is better for small t. So no new rate is claimed for any p. New are the proof for p > 4 by repeated squaring and averaging, without hypercontractivity and without random restrictions, and the explicit constants.

**Fix 3 (both files, optional; better for large t).** Add:
> *Remark.* For all p ≥ 2, f ∈ T_d and t ≥ 0: ‖P_(t+log(π/2))f‖_p ≤ e^(−dt/(p−1))‖f‖_p.

(Proof in Section 3 (c).) For large t this is better than the second statements of both Theorems 2. A linear rate for t ≥ 1 was known before (Meyer; Mendel and Naor), so these second statements are not new either.

**Cosmetic.** (i) P4b, 4.1: say that G_(i+1) = P_(ρ_(i+1))(a_iΓ(M_i)+2M_iG_i). (ii) P4b, Lemma 4: cite the same inequality in the paper on (ix) (Lemma 3.1 there, β = q−1). (iii) P4, Lemma 1 and P4b, Lemma 1: cite Lemma 3.2 there; it is the same inequality, because Γ_2+κΓ = Σ_(i≠j)(∂_i∂_jf)²+Γ/(1−e^(−2s)).

## 3. Own derivations
**(a) Lemma 1 by another way.** Under μ_(x,s) the variables ξ_j = (y_j−e^(−s)x_j)/√σ, σ = 1−e^(−2s), are independent with mean 0 and variance 1, so the products ξ_S are orthonormal. N_μ is symmetric in L²(μ), and N_μξ_S = (|S|/σ)ξ_S [one coordinate: N_μ1 = 0, and N_μy_j = ½(1+μ(y^j)/μ(y))y_j = (y_j−e^(−s)x_j)/σ]. So for f = Σc_Sξ_S: E_μΓ(f) = σ^(−1)Σ|S||c_S|² and E_μ|N_μf|² = σ^(−2)Σ|S|²|c_S|². As E_μΣ_(i≠j)|∂_i∂_jf|² = σ^(−2)Σ|S|(|S|−1)|c_S|², this gives E_μ|N_μf|² = E_μ[Σ_(i≠j)|∂_i∂_jf|²]+σ^(−1)E_μΓ(f) = E_μΓ_2(f)+κE_μΓ(f), κ = σ^(−1)−1. Same constant. Equality in the Cauchy–Schwarz step holds only if all |S| with c_S ≠ 0 are equal.
**(b) The end of the proof of Theorem 1.** M(τ) ≤ m(1−e^(−r(τ)))^(2/C) ≤ m for all τ ≥ 0, because r(τ) > 0 for all τ ≥ 0; the comparison with J(τ) ≤ C_fe^(−4dτ) is made for τ → ∞ with fixed r_0 and C. No uniformity is needed. Correct.
**(c) Proof of the remark in Fix 3.** Let F(θ) = f(cos θ_1,…,cos θ_n) (multilinear extension) on the torus. A term f^(S)Πcos θ_j has only frequencies m with |m|² = |S|, so e^(tΔ)F is the function that belongs to P_tf, and F has no frequencies with |m|² < d. By the result on the torus in item (xii) of the sheet ("Flat space", p ≥ 2), ‖e^(tΔ)F‖_p ≤ e^(−dt/(p−1))‖F‖_p. For fixed θ, f(cos θ) is a mean of values of f, and the mean of this law over θ is uniform, so ‖F‖_p ≤ ‖f‖_p. If g = P_tf and G belongs to g, the conditional expectation of G given the signs ε_j of cos θ_j is g((2/π)ε) = (P_(log(π/2))g)(ε), so ‖P_(log(π/2))g‖_p ≤ ‖G‖_p. ∎

## 4. Numerical tests (own programs, folder n213_P4_audit_code)
`tests.py` (exact derivatives in τ, n = 2, 3, 4, functions real, complex and with values in C³, r from 10^(−3)):
- identities of Lemma 1: relative error ≤ 1.4e−10 in 3000 cases; the inequality holds in all cases;
- P4, Lemma 2 (J′, J″ with moving r): relative error ≤ 1.3e−12 in 6000 cases; P4, Lemma 3: (2κM−M′)/(2κM+M²) ≥ 6.3e−3;
- P4b, (F1): relative error ≤ 5.4e−12; (F2) for M_1, M_2, M_3 (squaring, ε̂ = κ(ϱ)): relative slack ≥ 2e−7, never negative; Lemma 5 and 4.2: (2κR−R′)/(2κR+R²) ≥ 7.8e−5;
- P4b, Lemma 4: 60000 random M > 0 with ratios up to e^40 and s in (0.001, 0.999): always positive.

`theorems.py` (minimisation over complex f ∈ T_d, n = 3, 4, 5, all d):
- P4, Theorem 1, r = 0.001 … 1.5, C = 0.3 … 40: smallest value of (left side)/(right side) 1.0127, attained by characters. Without the factor (1−e^(−r))^(2/C) the smallest quotient is 0.892 (C = 0.3) and 1.0000 (C ≥ 2). So in small dimensions the lost logarithm is not visible.
- P4b, p = 2.2, 3, 4, 5, 8, 12, 17, t = 0.003 … 3: the smallest true rate is far above Theorem 1, and Theorem 1 with the best A is above Theorem 2 in all cases (for p = 4, t = 0.003: 0.842 d, 0.052 d, 0.012 d; for p = 8: 0.578 d, 0.0057 d, 0.00055 d).

## 5. Novelty; comparison with Mendel–Naor and with the sheet
Sources: sheet N213 of 30 December 2026, items (ix), (x), (xii) and the entry on Cortooms; the project papers on (ix) (`paper/heat-smoothing-one-logarithm`) and on (x).

| Range | Known before | P4, P4b |
|---|---|---|
| all p ≥ 2 | Meyer; Mendel–Naor, Lemma 5.4: c_p d min(t,t²) | better for small t |
| all p ≥ 2 | Cortooms, Theorem 1: ((p−1)/(256p²)) d t/(1+⌊log₂d⌋)²; formal proofs, real f, t ≤ 1: (1+log₂(1/t))² in place of (1+⌊log₂d⌋)² | same number of logarithms for 4 < p ≤ 8, **more** for p > 8 |
| 2 < p ≤ 4 | item (ix): d t/(27 log(e/t)), also with values in a Hilbert space | **same rate**, better constant |

- **P4 is not a new theorem.** Its Theorem 1 is Lemma 5.1 of the paper on (ix) for q = 2, its Lemma 3 is Theorem 1.2 there for q = 2, its Lemma 1 is Lemma 3.2 there. The same holds for P4b with k = 1 (Lemma 4 there = Lemma 3.1).
- **New in P4b** is Lemma 3 (squaring), so that the method works for p > 4 on the cube. The sheet says in (ix): "On the cube our method gives nothing for p > 4". This sentence should be changed, but the rate is not better than that of Cortooms for any p > 4.
- The sentence "only logarithms are missing" is true for every p > 2, but it was true before (Cortooms).

**Text for the sheet (item (ix), at the end):**
> *Addition.* The method can be iterated on the cube. Let 2^k < p ≤ 2^(k+1), k ≥ 1. For all tail functions f of level d, also with values in a Hilbert space, ‖e^(−tΔ)f‖_p ≤ exp(−d t/(4[e(2+log(1/t))]^k))‖f‖_p for 0 < t ≤ 1. The proof studies E M_k^(p/2^k), where M_1 = e^(−ρ_1Δ)|e^(−sΔ)f|² and M_(i+1) = e^(−ρ_(i+1)Δ)(M_i²). For p ≤ 4 this is the bound above. For 4 < p ≤ 8 it has two logarithms, like the bound of Cortooms, and for p > 8 it is weaker than that bound. So this is another proof, without hypercontractivity and random restrictions, but not a better rate. For p = 4 the first bound of (ix) holds in the form exp(−(3/20) d t/(2+log(1/t))).

## 6. The last logarithm (state 18:01 PT)
**Status.** I have NO proof that the last logarithm can be removed. I have one inequality, (III) below, that would remove it for **every** p > 2 (proved implication), and that passed all my tests. The tests are limited: small n, symmetric functions, and Gauss space.

### 6.1 Where the logarithm is lost, and the missing inequality
In P4 (and in the paper on (ix)) the loss 2κ(r)M comes from Cauchy–Schwarz at a fixed point x. For q = p/2 < 2 the paper on (ix) and P4b also throw away a positive term, â²·(left side of Lemma 4 of P4b), â = 1+slope. For q = 2, the case of P4, this term is zero. For q < 2 it seems to have the same size as the loss. Example with one coordinate: E[K^(q−2)(P_ρΓ(h))²]−E[K^(q−1)P_ρΓ_2(h)] ≤ C·(left side of Lemma 4), K = P_ρh², h > 0, holds numerically with C → 1/(4(q−1)) for ρ → 0, so **no factor 1/ρ**. Hence a slope that depends only on q may be enough, in place of the slope log(1/t). For p ≥ 4 one has to use several powers r ≤ 3/2 instead of squares.

**Inequality (III).** Let p > 2, k ≥ 1, r = (p/2)^(1/k) ≤ 3/2. There are numbers c, λ that depend only on r and k such that for all n, all ρ > 0 and all f (real or complex) the following holds. Let M_1 = P_(ρ+cs)|P_sf|², M_(i+1) = P_(ρ_i(s))(M_i^r), ρ_i(s) = λ^i((1+c)/c)(ρ+cs), i = 1, …, k−1. Then (log E M_k^r)″ ≥ 0 at s = 0.

**Proved: (III) implies the conjecture of Mendel and Naor for this p, with a linear rate.** (III) for P_sf and ρ+cs in place of f and ρ shows that log J, J(s) = E M_k^r, is convex on [0,∞). By Jensen J(s) ≤ E|P_sf|^p ≤ C_fe^(−pds) for f ∈ T_d. So log J(s)+pds is convex and bounded above, hence non-increasing, and J(s) ≤ e^(−pds)J(0) ≤ e^(−pds)E|f|^p. By Jensen J(s) ≥ E|P_Sf|^p, S = s+(ρ+cs)+Σρ_i(s). Let ρ → 0: S = C_ps with C_p = (1+c)(1+λ+…+λ^(k−1)). So **‖P_tf‖_p ≤ e^(−dt/C_p)‖f‖_p for all t ≥ 0.** ∎

**Tests for k = 1** (`first.py`, `firstn2.py`, `herm.py`, `gauss1.py`): largest slope c* found for which convexity can fail below c*.

| p = 2q | cube, all f (complex for n ≤ 3, real for n = 4) | cube, n = 5 / 30 / 70, symmetric, ρ = 0.001 | Gauss space, degrees ≤ 40 | complex Gaussians f = exp(−αx²/2+bx), exact, ρ → 0 |
|---|---|---|---|---|
| 2.5 | 0 | 0.43 / 0.54 / 0.61 | 0.63 | 1.18 |
| 3 | 0 | 1.13 / 1.63 / 1.92 | 1.05 | 2.36 |
| 3.5 / 3.8 / 3.94 | 0 (p = 3.5) | – | – | 5.7 / 14.7 / 52.8 |

So c* seems finite for p < 4 and grows like 1.5/(2−q) for q → 2. **Warning:** c* grows slowly with n on the cube. The numbers stay below the value for Gaussians, but they do not exclude a growth like log n.

**Tests for the complete chain** (`full3.py`): p = 2.5 (k = 1, c = 1.5), p = 3 (k = 1, c = 3), p = 4.5 (k = 2, c = 3, λ = 3), p = 6.64 (k = 4, r = 1.35, c = 3, λ = 3), ρ = 0.002 and 0.05, complex f, n = 4 (all functions), n = 12 and 40 (symmetric), with local minimisation. The smallest value of (log J)″, divided by its natural size, was −2·10^(−9), which is roundoff near characters (there it is exactly 0). No violation. *Control* (`ctrl.py`): with slopes that are too small (p = 3, c = 0.5 or 0.8; p = 2.5, c = 0.2; p = 4.5, c = 0.3, λ = 1; p = 6.64, c = 0.1, λ = 1) the same search finds clearly negative values (−240 to −9900) at once. So the test can detect a failure.

**What a proof needs.** (a) Do not use Cauchy–Schwarz at fixed x; keep the variance in x and the term of Lemma 4. (b) A version of the integration by parts of item (x) without the chain rule. (c) First test case: k = 1, p = 3, Gauss space, then the cube.

### 6.2 A weaker statement: one logarithm for all p > 2
**Inequality (I).** Let 1 < r ≤ 3/2 and k ≥ 1. There is λ_0 = λ_0(r,k), independent of n, such that for λ ≥ λ_0, ρ > 0, every M > 0 and **every real function V** on the cube the following holds. Let M_1 = M, M_1′ = −V, M_1″ = −N²M+2NV+(V−NM)²/M, and M_(i+1) = P_(ρ_i)(M_i^r), where ρ_i has the value ρλ^(i−1) and the slope λ^i (i = 1, …, k−1). Then the second derivative of J = E M_k^r is ≥ 0.

*Meaning.* M_1″ is the equality case of (F2) with a = 1, ε = 0, V = NM+2G. V is arbitrary, so (I) also contains J″J ≥ J′² (replace V by V−θM). In Gauss space the analogue for heat flows is known (iterated averages, item (x)); on the cube it was open because the chain rule is missing.

**Proved: (I) implies one logarithm.** Let 2r^k = p.
(1) Let (M_1,G) be the (a,ε)-flow of P4b, Lemma 2: M_1 = P_ϱ|P_τf|², a = 1+A, ε = κ(ϱ), ϱ = ρ_0+Aτ. Let ρ_i = λ^i(a/A)ϱ, i = 1, …, k−1, so ρ_i has the slope λ^i·a and the value λ^(i−1)ρ with ρ = λ(a/A)ϱ. By (I), scaled by a, J″J−J′² ≥ −4εJ·E[α_1G], where α_1 ≥ 0 is the derivative of J with respect to M_1.
(2) −J′ ≥ 2E[α_1G], because a heat flow at any level only decreases J (Jensen). So R = −J′/J satisfies R′ ≤ 2κ(ϱ)R, **with κ(ϱ) of the first level only**.
(3) Sections 4.2–4.4 of P4b then give ‖P_(Λ(1+A)τ)f‖_p ≤ exp(−d∫_0^τ(1−e^(−2As))^(1/A)ds)‖f‖_p, Λ = 1+λ+…+λ^(k−1). With A = 1+log(1/t): ‖P_tf‖_p ≤ exp(−c_p d t/(2+log(1/t)))‖f‖_p for 0 < t ≤ 1. ∎

**Why the loss in Lemma 3 of P4b should disappear.** The term a²κ(ρ)P_ρΓ(M) comes from Cauchy–Schwarz at a fixed point x. If one conditions on the inner point y instead, G drops out completely, and Var(N_μM/M | y) = κ(ρ)Γ(M)/M² exactly when K^(q−1) is constant (for one coordinate: E[t] = 1, E[t²] = 4/σ−3 for the ratio t of the kernel, σ = 1−e^(−2ρ)). So the factor 1/ρ cancels; what remains is of the order of the variation of log K and competes with the positive term of Lemma 4, which P4b does not use.

**Tests** (`crit.py`, `hard2.py`; exact minimisation over V by linear algebra). For two averages let c* be the smallest slope for which J″ ≥ 0 for all M, V.

| r, q (p = 2rq) | ρ | n = 1 | n = 4, all functions | n = 15, symmetric | n = 40, symmetric |
|---|---|---|---|---|---|
| 1.5, 1.5 (4.5) | 0.003 | 1.1313 | 1.1313 | 1.1313 | 1.1313 |
| 1.5, 1.5 (4.5) | 0.1 | 0.6289 | 0.6289 | 0.6288 | 0.6288 |
| 1.3, 1.7 (4.42) | 0.003 | 1.4953 | 1.4953 | 1.4953 | 1.4953 |

In these tests c* does not depend on n. Product functions seem to be extremal, and (I) should follow from the case n = 1 by a tensorisation that I do not have. For r = q = 1.8, c* grows for ρ → 0 (7.0 at ρ = 0.01, 18.8 at 0.0001), so powers near 2 should be avoided. With 3 and 4 powers (r = 1.5: p = 6.75 and 10.1; r = 1.3: p = 5.7), λ = 3 and 6, ρ = 0.001 and 0.05, n = 1, 2, 3 (all functions) and n = 12, 30 (symmetric) the minimum of J″ was positive in all cases.
In Gauss space, for Gaussian M and quadratic V/M, everything can be computed exactly (`gaussI.py`): the largest c* on a grid is 1.150 for r = q = 1.5 (the value for one coordinate on the cube with ρ → 0 is also 1.15), 0 for r = q = 1.2, and 707 (still growing with α) for r = 2, q = 1.5. This suggests that the squares in P4b cannot be kept and that one needs powers below 2.

### 6.3 A way that does not work
The proof of the theorem in Gauss space (item (xii)) uses norms of holomorphic functions with a path of weights. I tried paths of weights on a planar domain that start at the two-point measure. For atomic weights the needed convexity fails by an amount that grows like n (tested up to n = 14). For smooth weights the Green potential of two poles must have a saddle point, and there the sufficient condition that I derived fails (this calculation is not written down here and not checked by anybody). So I do not see how to carry this proof over to the cube.

## 7. Final statements (CHECK_BRIEF)
1. *Does the theorem answer the question of the sheet?* No. The question is the linear rate c_p d t for p > 2 on the cube; P4 and P4b have logarithms. Both texts say so correctly.
2. *Novelty and credit.* No new rate. P4, and P4b for p ≤ 4: the project's own theorem, item (ix). For p > 4: the bounds of Cortooms (preprint 2612.03357v2, Theorem 1, and the version with log(1/t) in his formal proofs, which we have not checked) have two logarithms, P4b has k ≥ 2. The comparison of quadratic forms used in (ix) for the form d/log(ed) is also due to Cortooms. I did not search for papers that cite these sources.
3. *Proved in this report:* the remark in Fix 3 (Section 3 (c), with the theorem on the torus), and the two implications in 6.1 and 6.2. *Only numerical:* the inequalities (III) and (I). *False:* nothing in P4 or P4b.
