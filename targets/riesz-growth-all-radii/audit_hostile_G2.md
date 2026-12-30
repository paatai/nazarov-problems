Curated by Paata Ivanisvili

# N055, Theorem G2 (s = 2, all large radii): hostile audit

**Verdict: VALID WITH FIXES.** One justification is missing (F1: a > 0 when s = 2; two sentences, written out in Section 3); the other points are cosmetic. No estimate, no exponent and no conclusion changes. I found no gap and no counterexample.

Audited version: constructor_G2.md, md5 9fc37ad2fd35cfe27cd51574486eba4e; frozen copy EX/n055_G2_audit_version.md. Used as checked: constructor_G.md, md5 b310cdc00297e49d5ea6b9a956a3f375 (with F1 of its audit). Started Wed Dec 30 01:12 AM PST 2026, finished Wed Dec 30 01:39 AM PST 2026. Automated reader.

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| Quoted statements for s = 2, d >= 4: (Q6) = [S2, Steps 4, 5]; (F1)-(F3); [Ref, (3.6), (3.7), 5.1, 5.2]; Calderon 1965 | VALID; each one is proved in the source in the generality needed (F4, F7 cosmetic) |
| Lemma 11.1, Proposition 11.2 (absorption with Q_R), Corollary 11.3 | VALID |
| Theorem 12.1 (small gain; β depends on d, s, C_𝔣 only) | VALID (F3 cosmetic) |
| 13.1 (parameters, Case I, first level) | VALID WITH FIXES (F1; F2, F5 cosmetic) |
| 13.2 (effective field, trace condition), 13.3 (regime D impossible) | VALID |
| Lemma 13.1, Proposition 13.2 (thinness in regime F) | VALID |
| Lemma 14.2, (14.1) (commutator, uniform for κ -> 0) | VALID |
| Proposition 14.1 (Liouville theorem on R^k, s = k >= 2) | VALID |
| Proposition 15.1, 15.2 (exponents, order of the parameters) | VALID |
| **Theorem G2** (d >= 4, s = 2: lim R^{-1-ε}μ(B(0,R)) = ∞, ε = ε(d) > 0) | **VALID WITH FIXES (F1)** |
| constructor_H.md, Section 6: (CE) and Theorem H7 | VALID WITH FIXES (H-a, H-b, both small) |

## 2. Step table

### 2.A Quotations and Section 10 (checked against the sources)

| Step | What I checked | Result |
|---|---|---|
| (Q6) = [S2, Steps 4, 5], file `constructor_S2_v2.md`, md5 61fa8500... (present in EX; the repository has version 1, md5 5ae62542..., whose Steps 4, 5 differ only in the quotation of the convolution formula) | Step 4 needs only: growth ν(B(x,r)) <= r^s, compact support, uniform bound of K_{s,δ}*ν on supp ν, weak limit V. For δ >= 1 I use abs(K_{s,δ}*ν) <= δ^{-s}ν(R^d), which contributes O(a). Triangle estimate (4): derived again, exponents 2^{2hi}2^{-j(1+h-abs κ)}. Step 5: positivity for 1 < σ <= 3 and every d > σ, lower bound c min(ξ^2, abs ξ^{-d}) for l = 0 uniform for σ in [s-h_0, s); so s = 2, d >= 4 is covered, C = C(d,s). Own test: no non-positive multiplier for d = 4 to 12, l <= 40, σ = 1.5 to 1.9999 | OK |
| second source for (Q6) | Proposition 3 of the blind text on `riesz-s2-sequence` proves the same inequality from the weak equation ½∬K·(f(x)-f(y))dνdν = ∫V·f dν (other proof, κ -> 0-) | OK |
| (F1)-(F3) = [Ref, 4.1] | stated for every non-zero 1-nice reflectionless μ and 1 < s < d, integer s included | OK |
| [Ref, (3.6), (3.7)] | Section 3 of [Ref] assumes 1 < s < D, 0 < κ <= κ_1 < 2, s+κ_1 < D, (P). For D = k+1, s = k, κ_1 = κ_* < 1: M = (k+1)/2, N = 1-κ/2 <= 2, so (P) holds; integer s allowed ((NI) is used only from Section 5 on). ρ may be signed. Own test `check_multipliers.py`: for D = k+1, s = k = 2, 3, κ = 10^{-6} to 0.99, β_l/min(ξ^2, abs ξ^{-D}) is bounded below, l = 0, 1, 2, 3, 6 | OK |
| [Ref, 5.1, 5.2] | stated for every σ > 0; used with σ = k on R^k (Lemma 7.2 of Part I) | OK |
| φ = sΦ+tΦ', U_r = -r∂_rF_r, ∫φt^{s-1} = 0 | direct | OK |
| 𝔽(R) >= c_μ | Fatou; if all U_r(x) = 0, then F_r(x) = c(x), c(x) > 0 for some x (else μ is a point mass), μ(B(x,4r)) >= c(x)r^s for all r | OK |

### 2.B Section 11 (cubic estimate with an effective far field)

| Step | What I checked | Result |
|---|---|---|
| T, M, a, t as in Part I, 5.1 | Part I proves a > 0 with 4.2(c), and 4.2(c) needs κ_0 < 2(k-s), which is empty for s = k | small gap, see F1 |
| 𝔇_T | 𝔇_T(r) <= C𝔇_T(8r) (8r <= T/4), 𝔇_T(λr) <= Cλ𝔇_T(r): the shells beyond T/4 are bounded by the term (r/T)θ(0,T/2) | OK |
| 11.1, G_δ = S_δ-F-q_δ | (F2) with x' = 0; K_δ = K for abs y >= T/8, abs x <= T/16, δ < T/16; q_δ -> q by testing with one f, ∫f dμ ≠ 0; uniform bound of G_δ | OK |
| 11.1, V and ∫V dν = 0 | first term converges uniformly (error Cδ/R); V tested against 1 | OK |
| (11.1) | near part: (C/R)∫_{abs(x-y)<2R}abs(x-y)^{1-s}dμ+CR^{-s}μ(B(0,4R)); far part: error CR∫_{4R<=abs y<T/8}abs y^{-s-1}dμ <= C𝔇_T(R); bookkeeping V = V^{00}-χ_R(Q_R+(q+F-q')) | OK |
| abs V <= C | q+∫_{4R<=abs y<T/8}K(-y)dμ = S_{4R}(0)-∫_{abs y<4R}K_{4R}(-y)dμ, bounded by C independent of R, T | OK |
| (11.2), basic example | abs F(x) <= Ca abs x for abs x <= T/16 | OK |
| 11.2 (i), (11.3) | F_τ = F_R+∫_τ^R U; Σ2^{-ls}2^l converges since s > 1; U_τ[χ_{8R}μ] = U_τ for abs x <= 3R, τ <= R (support B(0,7R)) | OK |
| 11.2 (ii), vector Q_R | see 4.1 below | OK |
| 11.2 (iii), absorption | see 4.1 below; far terms Σ_i8^{-Λi}(8^iR/T)^{2Λ}T^s <= C(R/T)^ΛT^s, no logarithm is lost because log_8Q >= 2Λ | OK |
| 11.3 (a) | exponents -Λ+4+(s+2) < 0; last term against (c_μRT^{-1-s})^3R^s: quotient (R/T)^{Λ-3-s}T^{3s}, small for R <= T^{1-ε'}, also for R < 1; C does not depend on μ, only T_0 does | OK |
| 11.3 (b) | θ(p,r) <= 2^sθ(x,2r); Σ2^{-ls}(l+log(R/r))^{1/2}; ∫_{B(p,r)}G^2dμ <= 𝔽(8R) since B(x,4R) lies in B(0,6R) | OK |

### 2.C Section 12 (small gain)

| Step | What I checked | Result |
|---|---|---|
| choice of r_* | Y_* is finite (θ <= 1); half of the supremum is enough; r_* < ρ/K for C_2 > 2K^s | OK |
| (12.2), (12.3) | the scales above ρ give C(r'/ρ)𝔇^e(ρ) <= (C/C_2)D_*(r_*/r')^{A_2}; 𝔣(r') <= 𝔣(ρ) | OK |
| (a) heavy radii | lower bound at one of the scales 2^{1-l}τ, upper bound at K_2τ/8 with K_2^{-A_2} <= K_2^{-s/6}: this is where β <= s/6 is used, so K_2 does not depend on β | OK |
| (b), (12.4) | U[χ_{r'}μ] = U for abs x < r_*, scales <= K_2r_*/8, r' >= K_2r_* | OK |
| (c), (d) | factor e for r' <= 𝖫r_*; pigeonhole over J_0 scales | OK |
| (e) | K_1^{A_2-s} <= K_1^{-2s/3}; annuli disjoint for K_3 >= 2^{J_0}K_1; number >= c_6/β; upper bound with exponent s-3A_2 = 3β, (r''/r_*)^{3β} = e^3 | OK |
| β independent of later parameters | see 4.2 below | OK |

### 2.D Section 13 (two levels)

| Step | What I checked | Result |
|---|---|---|
| parameters | order d -> C_𝔣(d,s) -> β -> ε_* = β/4, g = 1+β/12 -> ε_1 -> ε_2, ε_3, Λ, η, I, Λ_0 -> a', ε_4 -> T; no circle | OK |
| Case I | ρ = T^{5/6}/8 <= t: aρ <= Mρ^{-s}, 𝔇_T(ρ) <= CMρ^{-s}; M >= cT^{10/9}, and 1+β/12 <= 37/36 < 10/9; the case a = 0 (t = ∞) belongs here, see F1 | OK |
| first level, (5.2), (5.3) | 𝔽(ρ) <= C(aρ)^2M; last term (ρ/T)^ΛT^s against (aρ)^2M >= cT^{-2s}: Λ > 6s/ε_1; (11.4) with R = 16ρ needs 𝔽(128ρ), so the range is ρ <= T^{1-ε_1/2}/128 (enough, since r <= T^{1-ε_1} later); (log)^{1/3}(ρ/r)^{2/3} <= C(ρ/r)^{5/6} | OK, see F2 |
| (13.1) | c_μ <= C(at)^3t^2, a <= C/T: t^5 >= cT^3, t^2/T >= cT^{1/5} | OK |
| Part I, 5.2, 6.1-6.3 for s = 2 | read again with s = k = 2: the integrality of s enters only through the trace bound (k+1 eigenvalues in Part I). Now p = k+2: sum of the k+2 smallest eigenvalues >= (k+2-s-1)a = a, needs k+2 <= d, that is d >= 4. s > 1 is used in 6.1 (m^{1/s}), 6.3 (ii) (Σ2^{i(1-s)}); 6.3 (ii) needs sε_1 <= (s-1)ε_0 = 1/6; t_+ <= T_1 needs ε_1+ε_2 <= 1/6 | OK |
| 13.2 (B), trace | dim L_1 = k+1 exactly: its eigenvalues are the k+1 smallest ones, sum >= (k+1-s-1)a = 0; so α_{k+1} >= 0, α_1 >= -(α_2+...+α_{k+1}) >= -kλa | OK |
| 13.2 (B), field | see 4.3 below; three ranges of R; C_0 = C_0(d,s) because T^{ε_1} absorbs the constant of 6.3 | OK |
| 𝔣 admissible | non-decreasing; each of the four pieces r, r^2, min(r,cr^2), const satisfies 𝔣(λr) <= λ^2𝔣(r); 𝔣 <= Ca(2r+T^{4ε_1-1}t^2) <= C(d,s) | OK |
| 13.3 | (t_3/t)^4 = T/t; Mt_3^{-s} = at_3^2/T; λt_3 = (t_3^2/T)(t_3/t_2)^{s+1}; t_3 <= T^{7/8} <= T^{9/10}; Theorem 12.1 at r = 1; arithmetic 9β/8-β/2 = 5β/8 > β/12 | OK |
| 13.1 (a), (b) | T^{2ε_1-1}ρ^2 <= 4T^{-ε_1}λρ on ρ <= 4T_2; T^{4ε_1-1}t_2^2 <= T^{4ε_1-ε_*}λt_2; (b) needs 𝔽(128ρ), 128ρ <= 2^9T_2 | OK |
| 13.1 (c) | first doubling index i <= C/ε_3 from t_2; ρ_i <= Ct_2 <= T_2 since T_2/t_2 >= T^{ε_*-3ε_1}; at_2^2/T <= T^{-ε_*}ϖt_2 | OK |
| 13.2 (thinness), 6.2 inside L_1 | n in N_2: n·(q+𝐀x) = n·A_0(x_{N_2}-b_2); error ar^2/T <= T^{-3ε_1}ϖr; gain (t_2/r)^{(s+1)/3} per step | OK |
| 13.2 (thinness), 6.3 inside L_1 | ∇Ψ in L_1, so the large eigenvalues on N_1 do not enter; barrier: Ψ < 0 for r <= abs x <= 2r because abs x_{N_1} <= CT^{ε_1-1}r^2 (first level); far charges: ϖt_2^{s+1}T_2^{-s} = (at_2^2/T)(t_2/(λT))^{s-1}T^{3sε_1}, needs ε_* >= 6ε_1; result T^{5ε_1}t_2^2/(λT) | OK |
| dim L_2 <= k | α_{k+1} = ϖ is in N_2 since η < 1 | OK |

### 2.E Section 14 (Liouville theorem on R^k, s = k >= 2)

| Step | What I checked | Result |
|---|---|---|
| 14.1 | K_k*q = -c_R R q: K_k = -(k-1)^{-1}∇abs x^{1-k}, order 1 < k; W: order 1-κ, c_4 = π^{k/2}2^{1-κ}/(Γ((k-1+κ)/2)(k+κ-1)) bounded above and below for κ <= κ_* < 1; a_κ = σ^{-κ/6}b | OK |
| 14.2, identity | bracket in Q_x is (κ/2)(y-x)·∇w(x)+O(abs(y-x)^2), odd leading term, principal value; ∫Q_xq = T_κ with truncation abs(x-y) > ϵ; I_x = (κ/2)∫(w(y)-w(x))abs(y-x)^{-k-1}dy, orders 1-(1-κ) = κ, both signs negative, c_6 > 0 bounded below; ½C_{k,κ} ~ κ | OK |
| 14.2, (7.3) | q -> q-q(x): ∫_{abs(z-x)<R'}(abs(y-z)^{1-s'}-abs(x-z)^{1-s'})dz = O(R'^{k-s'}) -> 0 since s' = k+κ > k; harmonics of S^{k-1} are restrictions of harmonics of S^k; symmetrized kernel: the three majorants derived again (on the diagonal order s'-1 < k), the logarithm at infinity for abs y <= abs z/2 is harmless | OK |
| 14.2, coercivity | Lemma 7.2 and 7.3 of Part I do not contain s; error Cκ^2/c(k,κ) = O(κ) times 𝓔 is covered by the second term of (7.2). Own test `n055_G2_audit_code/check_Tkappa_integer.py` (k = s = 2, five densities, κ = 0 to 0.9): renormalized part > 0, T_κ/I_κ between 229 and 911, no decay for κ -> 0 (evidence only) | OK |
| Lemma 14.2 | see 4.4 below | OK |
| Calderon | PNAS 53 (1965), 1092-1099, Theorem 2: h even, homogeneous of degree -k-1, ∇X in L^r, 1/q = 1/p+1/r, 1 < p, q < ∞. Here h = ∂_i(x_j abs x^{-k-1}) is even, r = p = 3, q = 3/2; no local term, since the boundary terms on abs(x-y) = ϵ vanish by parity | OK |
| (14.1) | see 4.4 below; C_8 depends on k, κ_* only (factor 1/(1-κ_*) from the v-integral) | OK |
| 14.4 (a) | algebra with χ^2X; V^χ bounded: near part needs A_1 < 1, far part a' > 0 | OK |
| 14.4 (b), (14.3) | (L2') at ρ = 1 and ρ = 16; F_1 <= C; ∫(r^{-k}ω(B(y,r)))^2dω <= C(1+log(1/r)); ∫ω_σ^3 by Gaussian shells, the shells 2^l√σ > 1 by e^{-c/σ} | OK |
| 14.4 (c), (14.4) | formula for J_u with sign; V'_u = -c_R{[R,χ]ν'_u+RJ_u(ν')-J_u(Rν')}; ∂_i[R_j,χ] = [∂_iR_j,χ]-(∂_iχ)R_j bounded on L^3 (Calderon with r = ∞, or elementary); Beta integral with logarithm | OK |
| 14.4 (d) | Z_σ-formula; (1+log)^{1/3+2/3}; 2g(σ)∫_0^σ(1+log(1/u))^{2/3}u^{-1/2}du; v-integral uniform for κ <= κ_* | OK |
| 14.5 | I_κ[ω_τ] >= cI_κ(2τ); absorption with ϖ-exponent 1/3 and γ_0 <= 1/6; start κ < 2γ_0 by (14.3); steps 2γ_0; scaling of (L1), (L2'), (L3) under ν^ρ | OK |
| (14.5) | κ_*/3 from ∫_0^{abs z^2}σ^{-1+κ_*/6}dσ | OK |
| 14.6 | sign of (7.6) with X = ∇ω_τ; div K_k = -abs v^{-k-1}, coefficient 1 in (7.8); ∬abs(ω(x)-ω(y))^3abs(x-y)^{-k-1} >= cI_e; C_13 depends on k only, so k -> γ_1 -> κ_* -> γ_0, no circle | OK |
| 14.7 | whole of 7.8 derived again for β = 1/2: V = -c_R R n_1 in L^3, V = V^χ a.e. on {n_1 > 0}; Fatou for the monotone part; L^1 convergence of the other part by (14.5); pointwise inequality in the three cases; -∫(1-χ)n𝓛φ | OK |
| 7.9, β = 1/2 | Poisson kernel for 0 < β < 1; mean over R; growth k-a' | OK |

### 2.F Section 15 (compactness, end)

| Step | What I checked | Result |
|---|---|---|
| h_2 | h_2 = T^{7ε_1}t_2(t_2/(λT)) <= T^{7ε_1-ε_*}t_2; h_2 >= t^2/T >= cT^{1/5} | OK |
| choice of r_j | near-supremum on [h_2,t_2]; from 13.1(a): (t_2/r_j)^{s-a'} >= cT^{ε_4}; (15.1) from ϖt_2 <= 2T^{-ε_4}𝔇^e(r_j)(r_j/t_2)^{a'} | OK |
| (15.2) | (11.4) with R = ρr_j, 11.3(a) at 8ρr_j <= t_2 with a fixed ε'; C independent of ρ, j; scaling U_r[χ_ρν_j](x) = U_{rr_j}[χ_{ρr_j}μ](r_jx)/𝔇^e(r_j), quotient 𝔽(ρr_j)/(r_j^s𝔇^e(r_j)^3) | OK |
| non-triviality | field part <= CT^{-ε_4}𝔇^e(r_j); 2^{-i_0}𝔇_T(2^{i_0}r_j) <= 2^{1-i_0(1+a')}𝔇^e(r_j) | OK |
| support | distance <= w_2/r_j <= T^{-ε_1} for scaled points in B(0,T^{ε_1}J_j); L_2 depends on j, rotate for each j | OK |
| (L1), (L2') for the limit | lower semicontinuity; Φ, χ radial, so U_r[.] on R^k is the restriction | OK |
| (L3) | (5.4) split at nr_j; constant vector q'+∫_{nr_j<=abs y<T/8}K(-y)dμ; remainder Cρ_1n^{-1}𝔇_T(nr_j)+𝔣((ρ_1+2)r_j); q_j^n bounded (only the components in R^k matter); q = 0 from (L1) with doubling radii | OK |
| 15.2 | see 4.5 below | OK |
| "all large R" | contradiction for every sequence T with μ(B(0,T)) <= C_*T^{1+β/12}; so the limit is ∞ at the exponent 1+β/12 itself | OK |

### 2.G Theorem H7 and (CE) of `constructor_H.md` (first independent reading)

| Step | What I checked | Result |
|---|---|---|
| (CE), inequality used | Proposition 3 of the blind text (V bounded, weak equation) for ν = χ_Rμ, V = V^0+qχ_R; near part of V^0 <= Cη(1+log(1/η))^{1/2}[𝔇(R)+G_(R)], the rest <= C_η𝔇(R) | OK |
| (CE), vector q | ∫V dν_j = 0: abs(q_j)^2M(R_j) <= Q∫abs(V^0)^2dν_j; q_R-q_{R_j} = -∫_{8R<=abs y<8R_j}K(-y)dμ <= C_Q𝔇(R_j) by the geometric growth below R_j | OK |
| (CE), left side | 𝔽_p(R/2) contains scales t in (R/8,R/2], where U_t[χ_Rμ] ≠ U_tμ; these scales give <= C𝔇(R)^2M(R/2) | OK after H-a |
| (CE), absorption | weights 8^{-(s+4)i}, Q >= 8^{2(s+4)}, then η; sum finite since 𝔽 <= CR^s; exponent -(s+4)+2+(s+1) = -1 | OK |
| H7 | same scheme as Theorem 12.1 without far field; r_* need not exist as a maximum; the constant in (a) contains K^{-A}, so β <= s/6 has to be assumed first | OK after H-b |
| Corollary of H7 | (g+1)(1+A)/(s+1) >= 1 gives g >= (s-A)/(1+A); at A = s/3 this is 2s/(s+3) | OK |


## 3. Issues (fatal / to be fixed / cosmetic) with complete fixes

No fatal error was found. One justification is missing (F1, two sentences); all other points are cosmetic.

**F1 (to be fixed; Section 11, first line, and 13.1).** "There the condition *s not an integer* was not used" is not right for the statement a > 0: Part I, 5.1, proves it with 4.2(c), and 4.2(c) needs an exponent 0 < κ_0 < 2(k-s), which does not exist for s = k. *Complete fix.* Add to 13.1, before Case I: "If a = 0, put t = ∞. Then μ lives on the closed ball of radius T/8, F = 0, and (11.2) holds with q' = q and 𝔣(r) = MT^{-s-1}r (this function is admissible, since M <= CT^s). Case I applies word for word, because 𝔣(ρ) <= Mρ^{-s}; it gives M >= cT^{10/9}, a contradiction for large T. So a > 0 and t < ∞ for all large T of the sequence." (Or: μ(R^d) = ∞ by the theorem of [S2], limsup R^{-4/3}μ(B(0,R)) = ∞.)

**F2 (cosmetic; 13.1).** (5.2), (5.3) are obtained for t <= ρ <= T^{1-ε_1/2}/128, not /16, because (11.4) with R = 16ρ contains 𝔽(128ρ). They are used only for ρ <= T^{1-ε_1}.

**F3 (cosmetic; 12.1).** Step (a) is used twice, for c_2 = 1 in (b) and for c_2/e with c_2 = c_4/4 in (e). Say: "first K_2, c_3 for the constant 1, then c_4, J_0, c_2 = c_4/4, then the larger K_2 and the smaller c_3 for the constant c_2/e; the c_3 in (b) is the first one."

**F4 (cosmetic; 14.3).** Quote exactly: A. P. Calderon, Proc. Nat. Acad. Sci. USA 53 (1965), 1092-1099, Theorem 2 (h even and homogeneous of degree -k-1, ∇X in L^r, 1/q = 1/p+1/r, 1 < p, q < ∞), with r = p = 3, q = 3/2, h = ∂_i(x_j abs x^{-k-1}). In 14.4 (c), ∂_i[R_j,χ] = [∂_iR_j,χ]-(∂_iχ)R_j; for smooth χ this is elementary.

**F5 (cosmetic).** Lemma 6.1 of Part I is used at both levels of Section 13 in its corrected form (F1 of the audit of Part I: m_l <= δ_0 2^{-2sl}).

**F6 (cosmetic).** ϖ is λa in Sections 13, 15 and a weight in 14.3; A_0 is a constant in Part I, 7.3, and a matrix in 13.2; c_μ in 13.3 is μ(B(0,1)), elsewhere the lower bound of 𝔽.

**F7 (cosmetic; (Q6)).** [S2] assumes the uniform bound for δ <= 4R. For δ in (0,1) only: for δ >= 1, abs(K_{s,δ}*ν) <= δ^{-s}ν(R^d), so these δ contribute O(a) to X_a.

**Fixes for `constructor_H.md`, Section 6 (not used in G2, since Theorem 12.1 has its own complete proof).**
**H-a (to be fixed, small).** In (CE), U_t[χ_Rμ] = U_tμ on B(0,R/2) only for t <= R/8. Add: "for R/8 < t <= R/2, abs(U_tμ) <= C𝔇(R) on B(0,R/2); these scales give at most C𝔇(R)^2M(R/2)."
**H-b (cosmetic).** The maximum point r_* need not exist (M_p is only left-continuous); take a point with Y(r_*) >= ½ sup Y. Assume β <= s/6 from the beginning, so that K does not depend on β.

## 4. The decisive points, own derivations

**4.1. Proposition 11.2: the constant vector Q_R.** R_i = 8^iR <= T/64, G = Σ_i8^{-Λi}𝔽(R_i) (a finite sum of finite numbers). Q_R is constant in x and not small by itself; only three facts are used.
(1) At the first index j with μ(B(0,R_{j+1})) <= Qm_j the condition ∫V_{R_j}dν_{R_j} = 0 reads Q_{R_j}m_j = ∫V^{00}_{R_j}χ_{R_j}dμ-∫χ_{R_j}^2(q+F-q')dμ. By Cauchy-Schwarz and μ(B(0,2R_j)) <= Qm_j: abs(Q_{R_j})^2 <= C_Q{m_j^{-1}∫_{B(0,2R_j)}e_{R_j}^2dμ+𝔇^e(R_j)^2}. The far field enters only through abs(q+F-q') <= 𝔣(R_j) on E; no bound for q or q' is needed.
(2) Q_R-Q_{R_j} = ∫_{4R<=abs y<4R_j}K(-y)dμ. Below R_j the masses grow at least by the factor Q >= 8^{s+1} per step, the densities at least by 8, so the last shell dominates: the difference is <= C_Q𝔇_T(R_j).
(3) μ(B(0,2R)) <= Q^{1-j}m_j. Hence abs(Q_R)^2μ(B(0,2R)) <= C_QQ^{-j}{η^2𝔽(R_{j+1})+C_η𝔇^e(R_j)^2m_j}.
At the radius R_i this gives G <= η^2[C8^Λ+C_Q8^ΛΣ_{j>=0}(8^Λ/Q)^j]G+(claimed terms). Order: Λ, then Q = 8^{2Λ}, then η. If R_{j+1} > T/64, then μ(B(0,2R)) <= C_Q(R/T)^{log_8Q}T^s, and the sum over i of these terms is C(R/T)^{2Λ}T^sΣ_i8^{Λi} <= C(R/T)^ΛT^s. So the proposition holds for every admissible pair (𝔣,q'), with C = C(d,s,C_𝔣,Λ).

**4.2. Theorem 12.1: β before the other parameters.** List of the constants: C_𝔣 -> C_a (11.3(a) with ε' = 1/10, Λ = Λ(s)) -> K_2, c_3 for c_2 = 1 (they use only 0 < s/6 <= A_2) -> c_4 = c(c_3/C_a)^{1/3} -> J_0 (from c_4 and the constant C_b of (12.3), C_b does not grow with C_2) -> c_2 = c_4/4 -> K_2, c_3 for c_2/e -> K_1 (K_1^{2s/3} >= 4e/c_2) -> c_5 = c_3c_2^3/2 -> K_3 = max(K_2, 2^{J_0}K_1) -> c_6 = 1/(2log K_3) -> C_2 (finitely many lower bounds: 2K_2^s, 4e/c_4, 8e/c_4) -> c_7 = c_5c_6/(e^3C_aC_b^3), β < c_7. None of them contains β, T, μ, λ, ε_1, a' or ε_4. μ enters only in "T >= T_0(μ)" (through c_μ in 11.3(a)), and T_0 does not depend on 𝔣. In 13.2 C_0 = C_0(d,s) because the constant of 6.3, which depends on μ and ε_1, is multiplied by T^{ε_1-1} and majorized by T^{2ε_1-1}. So C_𝔣 = C_𝔣(d,s) and β = β(d). The counting: every annulus costs at least c_5D_*^3r_*^s in 𝔽(𝖫r_*), there are about 1/β of them, and all scales up to 𝖫r_*, 𝖫 = e^{1/β}, together cost at most Ce^3D_*^3r_*^s.

**4.3. 13.2 (B): field and trace.** For orthonormal e_1, ..., e_p: Σ<𝐀e_i,e_i> = ∫_{abs y>=T/8}(p-(s+1)abs(Pŷ)^2)abs y^{-s-1}dμ >= (p-s-1)a. With s = k: p = k+2 gives α_{k+2} >= a/(k+2), so at most k+1 eigenvalues are below η^2a; this is where d >= k+2 = 4 enters. p = k+1 gives only α_1+...+α_{k+1} >= 0; hence α_{k+1} = λa >= 0 and α_1 >= -kλa, that is abs(A_0) <= kλa on L_1 (λ = 0: A_0 = 0). With q_{N_1} = -𝐀b_1, for x in E∩B(0,2R),
 q+F(x)-q_{L_1} = 𝐀(x_{N_1}-b_1)+A_0x_{L_1}+(F(x)-𝐀x).
Second term <= 2kλaR. Third term <= CaR^2/T <= Ca min(R,T^{2ε_1-1}R^2) (R <= T/32). First term: R < t_+: <= saY_1(2t_+) <= aT^{2ε_1-1}t_+^2 for large T; t_+ <= R <= T^{1-ε_1}/2: <= sa min(Y_1(2R),3R), since abs b_1 <= CT^{ε_1/2}t <= t_+ <= R; R > T^{1-ε_1}/2: use abs(q_{N_1})+abs F <= CaR, and min(R,T^{2ε_1-1}R^2) = R there. So (11.2) holds on the whole range R <= T/32, and this is needed, because 11.2 sums over all scales up to T/64.

**4.4. 14.3: uniformity for κ -> 0.** The direct estimate of Part I has the weight (u/v)^{m_1}, m_1 = κ/3 for s = k, so its constant is ~1/κ. The new estimate gains a power of u/v that does not depend on κ. Let u <= v, X_j = ∂_jω_v, f = ω_u-ω_v. In B(u,v) = Σ∫∂_iω_u(∂_iR_jω_u)X_j only the part quadratic in f could contain two high frequencies. With G_i = ∂_if and R_j* = -R_j,
 I := ∫G_iX_jR_jG_i = -∫R_j(X_jG_i)G_i, so 2I = -∫G_i[R_j,X_j]G_i, and [R_j,X_j]∂_if = [R_j∂_i,X_j]f-R_j((∂_iX_j)f).
Calderon's theorem gives norm(...)_{3/2} <= C norm(∇X)_3 norm(f)_3: the derivative of one factor f is moved to X. So abs I <= Cg(u)·v^{-1}b(v/2)·∫_{u/2}^v b dy/y, with g(u) = u^{-1/2}b(u) once and not twice. In the double sum over u ~ 2^{-i}τ, v ~ 2^jτ (i, j >= 0): du gives 2^{-i}τ, g(u) gives (2^{-i}τ)^{-1/2}, dv gives (2^jτ)^{(1-κ)/2}/(1-κ_*), v^{-1} gives (2^jτ)^{-1}; with β_l <= C(2^lτ)^{κ/6}A_l the powers of τ cancel (½-(1+κ)/2+κ/2 = 0) and the weight is at most 2^{-i/2-j/2-jκ/6}. The sum over l has i+j+3 terms. So (14.1) holds with exponent 1/3 and C_8 = C_8(k,κ_*). The size is tested in `n055_G2_audit_code/check_commutator.py` (torus, three densities, u/v down to 1/256): abs B/(right side) <= 0.08, while abs B/(g(u)^2g(v)) decreases about like (u/v)^{1/2}.
Consequence for 14.5: C_11 and hence γ_0 do not depend on κ. The start needs only ∫_0^1σ^{γ_0-κ/2}(1+log(1/σ))dσ/σ < ∞ for one κ in (0,2γ_0), which is (14.3), and (14.3) is the only place where (L2') is used. The coercivity 7.3 is uniform by Lemma 7.2 (I derived its proof again: absorption of the pairs that are not good, δ_n -> 0, linearization, T_∞ constant); the exponent κ' occurs there only in the factor r^{-κ'}, 0 <= κ' <= 1/4.

**4.5. Exponents, 13.3 and 15.2.** Everything is linear in the exponents (base T): x = log t, α = log a <= -1, m = log M = α+3x, l = log λ <= 0, y = log t_2 = x-l/3.
*D (l+1 < ε_*+y):* z = log t_3 = (3x+1)/4, m = α+4z-1. 12.1 at t_3 gives α >= 1-ε_*-(8/3-β)z. So m >= (4/3+β)z-ε_*, and α <= -1 gives z >= (2-ε_*)/(8/3-β). Hence m >= 1+9β/8-2ε_* = 1+5β/8. For β = 0 and ε_* = 0 this is exactly 1: without 12.1 regime D gives nothing.
*F (l+1 >= ε_*+y):* c <= C(ϖt_2)^3h_2^2 up to T^{3σ_0}: 3(m-2y)+2(2y-l-1) >= -3σ_0. Two lower bounds for l+1: ε_*+y (regime F), and m+2-3y (α <= -1). The first gives 3m >= 4y+2ε_*-3σ_0, the second m >= 4-4y-3σ_0. The sum: m >= 1+ε_*/2-3σ_0/2 = 1+β/8-3σ_0/2.
*Order:* ε_* = β/4 is fixed by β; g = 1+β/12; the losses must satisfy 3σ_0/2 < β/24, σ_0 = ε_4+a'+14ε_1/3 < β/36. With ε_1 <= ε_*/100 the last term is <= 7β/600; then a', ε_4 are chosen. 15.1 holds for every fixed a', ε_4 > 0 and large T, so nothing has to be chosen again. The two minima were computed again in exact arithmetic (`n055_G2_audit_code/check_exponents.py`, vertices of the two polygons, β = 1/3, 1/10, 1/50): F gives exactly 1+β/8, D gives more than 1+5β/8.

**4.6. Attempts to refute.** (a) μ = cH^2 on a 2-plane: 𝔇^e ~ c, 𝔽(R) ~ c^3R^2, so 11.2, 11.3, 12.1 hold with the right order, and the theorem is trivial. No other non-zero nice reflectionless measure for s = 2 is known to me, so the theorem itself cannot be tested further. (b) 14.1, sharpness: Lebesgue measure on R^k satisfies (L1), (L2') with a' = 0 and (L3) as a principal value at infinity, so a' > 0 is necessary. The equilibrium density (1-abs x^2)_+^{-1/2} on a disc in R^2 satisfies (L1) (A_1 = 1/2), and its field vanishes at every point inside the disc; but (L3) fails for X(x) = x near the disc (½∬abs(x-y)^{-1}dνdν > 0), and (L2') fails at the edge. So the weak form (L3) for all test fields is essential, and the proof uses it in 14.4 (a). (c) An inner density that grows exactly like (ρ/r)^{s/3} makes 𝔽 logarithmically divergent; this is the mechanism of 12.1. I found no contradiction.

## 5. Relation to the question of the sheet; novelty and credit

**(1) The question.** Sheet N055, "Precise restatement": 1 < s < d-1, μ nice, reflectionless, μ ≠ 0; is there ε > 0 with μ(B(0,R)) >= R^{s/2+ε} for all large R; ideally ε = s/2. Theorem G2 (after F1) answers the first form for s = 2 with YES, for every d with s < d-1, that is d >= 4: ε = β(d)/12 > 0 depends only on d, not on μ or Λ; it is not explicit. The radius from which the bound holds depends on μ. Together with Theorem G and the sheet the first form is then settled for all s in (1,3), s < d-1, integer or not; in d = 4 this is the whole range of the question. *Open:* s = 3 (d >= 5) and all larger integers for all large R, the non-integer s > 3 that Theorem G and its remark do not cover, and the strong form ε = s/2 (maximal growth) for s = 2 and in general. G2 says nothing about flatness (Tolsa's question).

**(2) Novelty and credit.** Two web searches (30 December 2026) found no result on Question 10.4; the source [JN19, Section 10] is the latest statement of it, and arXiv:2609.32179 (2026) assumes a lower bound of the growth instead of proving one. *Credit to be given:* Jaye and Nazarov (reflectionless measures, (F1)-(F3), the question); the cubic inequality (Q6) from `riesz-s2-sequence` and [Ref]; Theorem H7 (small gain) and Lemma H1 (dust lemma) from `constructor_H.md`; Calderon 1965; Landkof (mean value inequality). New as far as I can see: the effective far field (Section 11), the two levels (Section 13), the Liouville theorem for s = k with the uniform commutator bound (Section 14). The search is short.

**(3) Not checked.** The proofs in [JN18] behind (F1)-(F3); the proof of [Ref, Theorem 4] itself (verified earlier; I read Sections 3, 4, 5.1, 5.2 for the statements used); Sections 7 and 8 of Part I beyond the steps that Section 14 and 15 use (audited: VALID). No blind report and no other audit of G2 was opened. The repository was only read.
