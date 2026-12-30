Curated by Paata Ivanisvili

# N131, target abn-exponent-3: hostile audit of constructor_A.md

File read: md5 204960d71172b278ae9ba6470fc83860. Started 30 December 2026, 00:51 PT; finished 01:17 PT. The blind files and log_A.md were not opened. Notation as in the target.

**Verdict**

| Claim | Verdict |
|---|---|
| Theorem 1 (short intervals can be removed) | VALID |
| Corollary 2 (one interval plus q short ones, every measurable S) | VALID |
| Corollary 3 (two equal intervals plus q short ones, every measurable S) | VALID |
| Theorem 4 (weights, exact transplantation) | VALID |
| Theorem 5 (optimal shapes, uniformity) | VALID WITH FIXES (I2, I3: two sentences in the proof of (i); the statement does not change) |
| Proposition 6, and max u_S <= \|S\|/2 | VALID |

No fatal issue. All constants are independent of the positions and gaps (D1); \|S^#\| <= (1+eps)\|S\| is right; the step to measurable S has no circle in the order of the constants (D2); in Theorem 5 escaping and shrinking components are treated correctly (D3). One credit has to be added (I8). The exponent pi for all pairs is NOT proved, and the target says so.

## Table of steps (what I derived myself)

| Step | Checked | Result |
|---|---|---|
| 0, facts: 1/C <= delta <= 2/C, symmetry, dilation | delta = (1-rho)(1+rho), C = 1/(1-rho) | right |
| (N), (TN) | c_0 = 1/130, C_0 = 66; polynomials times exponentials as limits of sums with n real frequencies: the constant does not depend on the frequencies | right |
| (O), (M2) | both follow from Theorem 1.1 of the paper abn-two-intervals (complete proof there) and 1-lambda_0(T) >= c e^{-pi T} | right |
| (R) | proof on the sheet derived again: grid of length c\|S\|, S* = cells filled to more than 1-kappa, at most 2/c cells, Taylor + (TN); no positions enter; S* depends on S only | right |
| 2, constants | order: l, gamma, C_5, N_w, eta; Lambda_i, kappa, K; nu; rho. K >= 160 Lambda^2/pi; 9 kappa eps Lambda^2 T <= gamma T; (eps T/4kappa) log(pi kappa K) = C_5 T | right, depends on q, M, eps only |
| 2, clusters | M+1 radii D_0 < ... < D_M, at most M values of the number of clusters, so two consecutive ones agree | right |
| (2.3), (2.4) | other clusters have \|x\| >= K+2 because the hull of S_1 contains 0 | right |
| (3.1), (3.2) | derivative bound (pi rho T)^n (rho T)^{1/2}; n! >= (n/e)^n; set of measure >= \|E\|/2 | right |
| (3.3), (3.4) | elimination, d_s <= 2^{r-s} e^{-AT} | right |
| Lemma 1, (3.6) | the error e^{-(A+2)T} is absorbed by (3.3) | right |
| (4.1)-(4.3) | Andreief, distance formula, Hadamard; spectrum in Sigma' + (interval of length eps T) for every s and every permutation | right |
| (4.4), (4.5), conclusion | 2q(eta+A) - 2C_5 = 2q(eta-1) - 2A <= -2A; 6 gamma < eps | right |
| Lemma 2 | S does not meet [alpha,alpha+l); chain of windows with overlap l/2; induction 2*8^k + 6 <= 8^{k+1} | right |
| Cor. 2 | order of the constants: eps, then Q(q, eps) by (R), then rho(q, Q, eps') by Theorem 1; exponent eps' + eps'(1+eps') + (pi+eps')(1+eps')^3 <= pi + 13.2 eps' <= pi + eps | right (I6) |
| Cor. 3 | b <= \|Sigma'\| <= 2b; enlarged intervals have length <= (1+2eps')b; after division by 2b\|S\|: eps'/2 + eps'(1+eps') + (pi+eps')(1+eps')^2(1+2eps') <= pi + 16.2 eps' <= pi + eps; if the enlarged intervals meet, (O) for one interval of length <= 2(1+2eps')b | right |
| 6, map M | A = prod(x-a_j), B = prod(x-b_j), M = beta(A+B)/(A-B); A-B has leading coefficient 2 beta and changes sign in each gap; residues -c_k < 0 | right |
| Lemma 3(a) | residues at the zeros of M-y: E_kE_l/M'; at p_k: -1 if k = l >= 1, else 0; at infinity: only k = l = 0 contributes | right; numerically to 9e-13 |
| Lemma 3(b) | E_k/(M - conj zeta) is analytic and O(1/\|z\|) in Im z >= 0 (at p_k the pole of M cancels the pole of E_k); \|e(t(M(z)-z))\| <= 1 since Im M >= Im z | right |
| (6.1), Theorem 4 | PV_k = V_k on the range of P, so PV_k\* = PV_k\*P; {rho > lambda} is a half-line on each side; g_0^(0) = <f, V_0 1_J> = <f, 1_S> | right; also numerically |
| Lemma 4 | Section 2 with C_5 = A; no F_j are needed; int over the complement of S_1 <= delta + e^{-2AT} <= (1+1/c_0) delta | right |
| Lemma 5 | S_h minus S = at most 2M intervals of length h, each beside an interval E of length h outside S_h (4h < shortest gap); (TN) with \|I\|/\|E\| = 2; h_0 depends on S, N, eta, not on Sigma | right (I5) |
| Theorem 5(ii) | T_n -> infinity by (N); Lemma 4 twice; finitely many grid coverings; kappa(aS, b Sigma) = ab kappa(S, Sigma) | right |
| Theorem 5(iii) | (R) with b = longest component <= \|Sigma\|, then (ii) with M = Q(N, eps) | right |
| Theorem 5(i) | see D3 | right with the additions I2-I4 |
| max u_S <= \|S\|/2 | minimum principle for u_J o M - u_S (bounded below, boundary values >= 0) | right (I7) |
| (PW) implies exponent pi | int_S \|F\|^2 <= \|S\| max; then Theorem 5(ii), (iii) with kappa_{M,N} = pi | right |
| Prop. 6(a) | log of the L^2(-h,h)-valued norm is subharmonic, <= pi t \|Im z\| + O(1); constant 2/(pi h) of the disc mean; u_{S_h} decreases to u_S uniformly (Dini) | right |
| Prop. 6(b) | f(eta) = F^(eta) e(x eta), f^(y) = F(x-y), weight 1 off the interval x-S which contains 0; Theorem 4; then (a) for one interval of length t\|Sigma\| | right |
| Section 8, evidence and failed lines | stated as numerics / remarks, not as theorems | not audited |

## The points that decide the validity (own derivation)

**D1. The determinant step; no constant depends on a position.** Let |S| = 1, T = |Σ′|, F extremal, F = F_0+…+F_q (F_0^ on Σ′, F_j^ on R_j), S_1 the cluster with hull ≤ Λ around 0 and S∩[−K−1,K+1] = S_1.
1. *Turán step.* On B = [−K−1,K+1] each F_j (j ≥ 1) is e(ω_jx)·(polynomial with n = ⌈νT⌉ coefficients) up to e^{−(A+2)T}, because |R_j| ≤ ρT and ρ is small compared with ν and 1/K. For a combination v of the q products, sup_B|v| ≤ (2C_1|B|/|E|)^{qn−1}·sup over {x ∈ E : |v|² ≤ 2·mean of |v|² on E}. This constant sees only qn and |B|/|E|, not the ω_j. So ‖u‖_{L²(B)} ≤ 2e^{ηT}‖u‖_{L²(E)} for all u ∈ U = span{F_j : j ∈ 𝒥} and |E| ≥ ℓ/4; the additive error is absorbed because the choice of 𝒥 gives ‖u‖_{L²(B)} ≥ e^{−AT}max|c_j|.
2. *Determinant.* For W(x,s) = det(F_i(x+s_k)), i ∈ {0}∪𝒥, Andréief's identity gives ∫|W(x,s)|²ds = (m+1)!·𝒟(x)·dist²(F_0,U; L²(w(x))), w(x) = [x,x+ℓ]. For fixed s every term of W is F_0(·+s_k)·ΠF_j(·+s_{k(j)}): exactly one factor F_0 and each F_j once. So the spectrum of W(·,s) lies in Σ′+ΣR_j = Σ′+(ONE interval of length ≤ qρT), for all s and all permutations. This is the reason why the positions ω_j drop out: they only translate the spectrum, and δ is invariant under this.
3. *Off S_1^♯.* If |x| ≤ K, x ∉ S_1^♯ = S_1+[−ℓ,0], then w(x)∩S = ∅ and F_0 ≡ F−Σ_{i∉𝒥}(F_i−u_i) mod U, so dist ≤ ‖F‖_{L²(w(x))}+q2^qe^{−AT}; integration over x gives ≤ 2ℓδ+4Kq²4^qe^{−2AT}. For |x| > K the factor φ² ≤ e^{−2C_5T} and Hadamard's inequality suffice.
4. *On S_1.* By step 1 the function 𝒟 varies on [−K,K] at most by 4^qe^{2γT} and is ≥ (4q)^{−q}e^{−2q(η+A)T}. If dist(F_0,U; L²(J)) < e^{−γT} for all windows J of a chain over S_1, then F is e^{−γT}-close to U on each of them; F is small on the first window, which lies in ℝ∖S; step 1 carries the smallness from window to window with the factor 8e^{ηT}; after at most N_w windows ∫_{S_1}|F|² ≤ C e^{−γT}, against ∫_{S_1}|F|² ≥ 1/(2M).
5. *Quotient.* δ^♯ ≤ Ce^{4γT}[e^{2γT}(δ+e^{−2AT})+e^{2q(η+A)T−2C_5T}] ≤ C′e^{6γT}δ, since 2q(η+A)−2C_5 ≤ −2A and e^{−AT} ≤ δ/c_0.
The gaps of S enter only through the choice of a radius D_i among M+1 numbers that depend on q, M, ε. There is no circle: ℓ, γ, C_5, N_w, η come first, then Λ_i, K_i, then ν, and ρ last.

**The measure of S^♯.** S^♯ = S+[−ℓ,0], ℓ = (ε/M)|S|: every component grows by ℓ, components may merge, so |S^♯| ≤ |S|+Mℓ = (1+ε)|S| and the number of components does not grow. The proof bounds δ(S_1^♯,·), and S_1^♯ ⊂ S^♯ gives δ(S^♯,·) ≤ δ(S_1^♯,·).

**D2. The step to arbitrary measurable S.** Let |S| = 1, let Σ lie in m intervals of length ≤ b, F = Σe(c_ix)G_i, G_i^ on [0,b]. Divide ℝ into cells I of length c and let S* be the union of the cells with |S∩I| > (1−κ)|I|: at most 2/c cells, |S*| ≤ |S|/(1−κ). With the Taylor polynomials of degree < n at an end point, ∫_I|G−P|² ≤ c^{2n}(n!)^{−2}∫_I|G^{(n)}|², and *the sum over ALL cells* is ≤ c^{2n}(2πb)^{2n}(n!)^{−2}‖G‖² by Plancherel. So infinitely many cells and an unbounded S cost nothing. On a cell I ⊄ S* (TN) gives ∫_I|p_I|² ≤ C(m,κ)e^{2mn log(C/κ)}∫_{I∖S}|p_I|². With n = ⌈Lcb⌉, Lc small and L large: ∫_{ℝ∖S*}|F|² ≤ Ce^{εb}δ(S,Σ). The set S* depends on S, c, κ only; the number Q = 2/c depends on m and ε only. Hence Q(q,ε) is known before ρ, and Theorem 1 may be applied with M = Q. The only property of the R_j used in (R) is |R_j| ≤ b.

**D3. Compactness in Theorem 5(i): components that escape or shrink.** Let |S_n| = |Σ_n| = 1, κ(S_n,Σ_n) → κ_{M,N} (≥ π, since intervals are allowed); the longest component of S_n begins at 0, and all end points converge in [−∞,∞].
1. *No component of positive limit length escapes.* Fix ε. Lemma 4 for (S_n,tΣ_n) has constants C(M,ε), L(M,ε) that depend neither on n nor on t. Choose t_j → ∞ along which the limsup in κ(S_n,Σ_n) is reached and the cluster S_{n,1} is constant (there are at most M clusters). Then κ(S_n,Σ_n) ≤ ε+κ(S_{n,1},Σ_n+[0,ε]) ≤ ε+κ_{M,N}(1+Nε)|S_{n,1}|, so liminf|S_{n,1}| ≥ 1−C_Nε. If ε is so small that C_Nε is less than half of the smallest positive limit length, S_{n,1} must contain every component that is not short, and its hull is ≤ L(M,ε). So these components stay at bounded places. The limit S has |S| = 1 (the short ones have total length → 0) and at most M components; touching limits are merged, so S has positive gaps, as Lemma 5 needs.
2. *Short components, near or escaping.* They are removed by Theorem 1. Its constants do not depend on positions, so it does not matter whether they converge to a point of S, to a point outside, or to ±∞. With ε_1, ε_2 fixed and n large: first Theorem 1 with exchanged roles and ε_2 (removes the short components of S_n, enlarges Σ_n by [−ε_2/N,0]), then Theorem 1 with ε_1 (removes the components of the enlarged Σ_n that come only from short ones; they have length ≤ N(o(1)+ε_2/N) ≤ 2ε_2 ≤ ρ(ε_1)/2, and the rest has measure ≥ 1/2). Total loss of exponent ≤ ε_2+2ε_1(1+ε_2) ≤ 3ε_1. The remaining sets lie in S_h, Σ_h with h = 3ε_1.
3. *Order of the limits.* First t → ∞ for fixed n (definition of κ), then n → ∞ for fixed ε_1, ε_2: κ_{M,N} ≤ 3ε_1+κ(S_h,Σ_h), h = 3ε_1. The right side contains only the FIXED limit shapes. Then ε_1 → 0 with Lemma 5: κ(S_h,Σ_h) ≤ κ(S,Σ_h)+η|Σ_h| ≤ κ(S,Σ)+η(|Σ_h|+1) for h ≤ h_0(S,Σ,η); in the first inequality h_0 must not depend on Σ_h, and it does not (it depends on S, N, η). So κ_{M,N} ≤ κ(S,Σ).
In (ii) no limit shape is needed: hulls ≤ L and a fixed grid leave finitely many coverings, and κ(S°,Σ°) ≤ κ_{M,N}|S°||Σ°|.

**D4. Theorem 4.** For real y the function h(z) = E_k(z)E_l(z)/(M(z)−y) has simple poles at the n real solutions of M = y with residues E_kE_l/M′. At p_k: M−y ~ −c_k/(z−p_k) and E_k² ~ c_k/(z−p_k)² give the residue −1 for k = l ≥ 1; for k ≠ l the pole of order at most one of E_kE_l cancels. At ∞ h = δ_{k0}δ_{l0}/z+O(z^{−2}). So the sum of the residues at the zeros of M−y is δ_{kl}. Hence Σ_kV_kV_k* = 1 and V_k*V_l = δ_{kl}. Since e(t(M(z)−z)) is bounded by 1 for Im z > 0, V_k preserves the functions with spectrum in [t,∞), t ≥ 0; so each half-line tail satisfies Σ_k∫_t^∞|g_k^|² ≤ ∫_t^∞|f^|². For t < 0 the reverse inequality holds (second half of (6.1) and Σ_k‖g_k‖² = ‖f‖²); this is why the weight has to be monotone on both sides of the base point. The base point is special because E_0 = 1: g_0^(0) = ∫_Jg_0 = ⟨f,1_J∘M⟩ = ∫_Sf. With ϱ = 1_{ℝ∖I}, 0 ∈ I, and the Phragmén–Lindelöf bound for one interval J (Prop. 6(a)), integrated over the base point in I, this gives a second, short proof of (O).

## Dependence on other results

(N), (TN): Nazarov 1993, Theorems 2.2 and 1.5 (refereed). (O) and (M2): both are contained in Theorem 1.1 of the paper abn-two-intervals (‖P_ΣP_E‖ ≤ ‖P_IP_J‖ if one set is an interval or a union of two intervals of equal length), together with 1−λ_0(T) ≥ c e^{−πT}. So nothing depends on the unrefereed preprint of Abreu and Speckbacher; they have to be credited for the case of one interval. (R): proved on the sheet; derived again in D2.

## Issues, with the complete text of each fix

No fatal issue. I2, I3 and I8 are to be fixed (one sentence each); the others are cosmetic.

**I1 (cosmetic), Section 0.** Σ′+[0,ε|Σ′|] has infinite measure if Σ′ has infinitely many components of bounded size. *Add after the definition of δ:* "If |Σ| = ∞, δ(S,Σ) denotes the infimum of ∫_{ℝ∖S}|F|² over F ∈ PW_Σ, ‖F‖_2 = 1; it may be 0. This occurs only for the enlarged sets Σ′+[0,ε|Σ′|] in Theorem 1 and Σ+[0,ε|Σ|] in Lemma 4, and there only the inequality δ‖G‖² ≤ ∫_{ℝ∖S}|G|² is used."

**I2 (to be fixed), Section 7, proof of (i): the number ρ(ε_1).** *Replace* "where ρ(ε_1) is the number of Theorem 1 for max(M,N) and ε_1" *by* "where ρ(ε_1) is the smallest of the numbers ρ(q,M,ε_1) of Theorem 1, 1 ≤ q ≤ N, and Mε_2 ≤ 1. (Since ρ(ε_1) ≤ ε_1/2, we have ε_2 ≤ ε_1/8.) For large n the components of S_n and of Σ_n that are not short have total length ≥ 1/2, and every short component of S_n is shorter than ρ(q,N,ε_2)/2 for all q ≤ M. If there is no short component, the corresponding step is omitted."

**I3 (to be fixed), same place: merging.** After the enlargement of Σ_n by [−ε_2/N,0] components can merge. *Replace* "so its short components have now lengths ≤ 2ε_2 ≤ ρ(ε_1)/2" *by* "a component of the enlarged set that comes from short components only has length ≤ N(max. length of a short component+ε_2/N) ≤ 2ε_2 ≤ ρ(ε_1)/2 for large n; a short component that merges with one that is not short is counted as a part of it and lies in its 2ε_2-neighbourhood". The number of components does not grow, so Theorem 1 applies with q ≤ N−1.

**I4 (cosmetic), same place: the cluster.** *Replace* "(the cluster may change with t, but there are at most M of them)" *by* "(the cluster may depend on t; as there are at most M clusters, it is the same for a sequence t_j → ∞ along which t_j^{−1}log(1/δ(S_n,t_jΣ_n)) → κ(S_n,Σ_n))". One should also say that C_N = N+1 may be taken, because κ_{M,N} ≥ π.

**I5 (cosmetic), Lemma 5: |Σ| < 1.** *Add:* "For |Σ| < 1 the claim follows from (N): δ(S,Σ) ≤ 1 ≤ c_0^{−1}e^{2C_0}δ(S_h,Σ)."

**I6 (cosmetic), Corollary 2.** *Add at the beginning of the proof:* "As δ decreases when Σ grows, we may assume Σ = I∪R_1∪…∪R_q. As ρ < 1, all these intervals have length ≤ b. If S* = ∅, then δ(S*,Σ) = 1 and nothing remains to be proved."

**I7 (cosmetic), Section 8, max u_S ≤ |S|/2.** u_J∘M is not bounded near the poles p_k of M (which are boundary points). *Replace the sentence by:* "u_J∘M is positive and harmonic in ℂ∖(ℝ∖S), and u_J∘M−|Im z| is bounded near ∞. At the poles p_k ∈ ℝ∖S of M it has positive singularities. So u_J∘M−u_S is harmonic and bounded below, and its lower limits at all finite boundary points are ≥ 0; hence u_S ≤ u_J∘M. On S we have u_J∘M = (β²−M²)^{1/2} ≤ β = |S|/2."

**I8 (to be fixed), credit.** *Add to Section 6:* "The map M is Boole's (1857). After a Cayley transformation the operators V_k are a known construction, composition with a finite Blaschke product times an orthonormal basis of its model space (R. Rochberg, Pacific J. Math. 44 (1973); D. Courtney, P. S. Muhly, S. W. Schmidt, Complex Anal. Oper. Theory 6 (2012), Theorem 3.3, arXiv:1003.2806). New, as far as we know, is the use made of them here: V_01_J = 1_S, V_k*L²(S) ⊂ L²(J), and the tail inequality (6.1)." *And to Section 0:* "(O) and (M2) are contained in Theorem 1.1 of the paper abn-two-intervals; (O) is also a consequence of the theorem of Abreu and Speckbacher (preprint)."

**I9 (cosmetic), introduction.** "Nothing of the kind was known when the short intervals are not far from I" should read "we found no statement …", as on the sheet.

## Numerics (own program, folder n131_A3_audit_code, thm4.py, output thm4_out.txt)

Used only for Theorem 4 and Lemma 3, where an exact statement can be refuted by one example. K_S = ⟨1_S,Q^{−1}1_S⟩, Q = 1−Σa_i·(band I_i on L²(S)), ϱ = 1−Σa_i1_{I_i} with 1–3 nested intervals I_i ∋ 0 (not centred at 0), S a random union of 2–4 intervals with |S| = 1: 1500 cases, largest K_S/K_J = 0.99996 (the theorem says ≤ 1; more nodes change the ratios by 2e−9). Orthonormality in Lemma 3(a) and ‖f‖² = Σ‖g_k‖²: error ≤ 9e−13 in 60 cases. (6.1), both sides, all t ≥ 0 on a grid, in the same 60 cases: the largest excess of the left side is 4e−6·‖f‖²; it occurs at t = 0, where both sides are equal in theory, and it falls by the factor 4 when the step is halved, so it is the quadrature error. An earlier run of the same test (2500 cases, largest ratio 0.99998) used four threads for about three minutes, against the rule of one core; the stored run used one thread and nice 10. The numerical evidence for (PW) and (SH) in Section 8 was not run again; it is not part of the claims.

## Does this answer the question of the sheet?

No. The question (Nazarov 1993; sheet N131) is the best exponent for ALL pairs of sets of finite measure, κ* = π or not. The target proves the exponent π for every measurable E if Σ lies in one interval, or in two intervals of equal length, plus boundedly many short intervals (length ≤ ρ(q,η)b) at arbitrary positions. New compared with the sheet: no distance condition for the short intervals; and for boundedly many components the question is reduced to fixed shapes and t → ∞ (Theorem 5). Still open: two intervals of different comparable lengths, three intervals, an unbounded number of components of Σ, hence κ* itself. ρ is not explicit in the statement. The proof gives D_{i+1} ≤ C(q,ε)M²D_i², so log K ≤ 2^M·log(C M²), and ρ is about exp(−exp(cM)) with M = Q(q,η), where Q itself is exponential in 1/η: the short intervals must be extremely short. The status paragraph of the target says all this correctly.

## Novelty and credit (short search, 30 December 2026)

Queries: Amrein–Berthier–Nazarov inequality with unions of intervals; follow-ups of Abreu–Speckbacher; time-band limiting with several intervals; Boole maps and isometries. Found: Abreu–Speckbacher (arXiv:2607.19192, one interval), Zelent (arXiv:2610.01299, October 2026, stability of the same inequality for a fixed product |E||Σ|), Kovrijkine 2001 (n intervals of equal length, constant doubly exponential in n), eigenvalue bounds for multiband prolate matrices (arXiv:2610.32082, one time interval). In their abstracts and main theorems I found none of Theorem 1, Corollaries 2, 3, Theorem 4, Theorem 5. The tools are known and have to be credited: Nazarov's Turán lemma with arbitrary real frequencies and his Theorem 2.2; sinc^k multipliers; Andréief's identity; Boole's map; the isometries V_k (I8). "New as far as we can tell" is a fair label for the three statements; the search was short and cannot exclude an older source for Theorem 4.

## Proposed text for the sheet N131

(a) Three new items at the end of the list in "Our progress". The proposed text was compiled in a copy of the current sheet (md5 6f2a2384c71d9d19dd12efae3049d8d5) without errors or undefined references.

```latex
\item (New as far as we can tell, 30~December 2026.) \emph{Short intervals at arbitrary positions do not change the exponent.} For every integer $q\ge1$ and every $\eta\in(0,1]$ there are $\rho\in(0,1)$ and $C<\infty$, depending only on $q$ and $\eta$, with the following property. Let one of the two sets, say $\Sigma$, be contained in $\Sigma_0\cup R_1\cup\dots\cup R_q$, where $\Sigma_0$ is an interval of length $b$, or a union of two intervals of length $b$ at any distance, and $R_1,\dots,R_q$ are intervals with $|R_j|\le\rho b$ at arbitrary positions. Then, for every measurable $E$ with $|E|<\infty$,
\[C(E,\Sigma)\le Ce^{(\pi+\eta)b|E|},\qquad\text{respectively}\qquad C(E,\Sigma)\le Ce^{2(\pi+\eta)b|E|}.\]
If $\Sigma$ contains the interval $\Sigma_0$, the exponent $\pi b|E|$ in the first bound cannot be lowered. In particular, for unions $\Sigma$ of two intervals of lengths $a<b$ let $\pi\sigma(a/b)$ be the best factor of $|E||\Sigma|$ in the exponent that holds for \emph{all} distances and all $E$. Then $\sigma\ge1$ (touching intervals), and $\sigma(a/b)\to1$ when $a/b\to0$; by the item on two intervals also when $a/b\to1$.
\item (New as far as we can tell, 30~December 2026.) \emph{One interval with a weight.} Let $E$ be a finite union of intervals, $J$ an interval with $|J|=|E|$, and let $\varrho\colon\R\to[0,\infty]$ be nondecreasing on $(0,\infty)$ and nonincreasing on $(-\infty,0)$. If $K<\infty$ and $|\hat g(0)|^2\le K\int_\R|\hat g|^2\varrho$ for all $g\in L^2(J)$, then $|\hat f(0)|^2\le K\int_\R|\hat f|^2\varrho$ for all $f\in L^2(E)$. (For $\varrho=1-\mathbf 1_I$ with an interval $I\ni0$ this is a pointwise form of the theorem for one interval.)
\item (New as far as we can tell, 30~December 2026.) \emph{For boundedly many intervals the best exponent is attained by fixed shapes.} For finite unions of intervals let $\kappa(E,\Sigma)=\limsup_{\tau\to\infty}\tau^{-1}\log C(E,\tau\Sigma)$, and let $\kappa_{M,N}$ be the supremum of $\kappa(E,\Sigma)$ over all $E,\Sigma$ with $|E|=|\Sigma|=1$ and at most $M$, respectively $N$, components. This supremum is attained, and for every $\eta>0$ there is $C(M,N,\eta)<\infty$ with $C(E,\Sigma)\le C(M,N,\eta)e^{(\kappa_{M,N}+\eta)|E||\Sigma|}$ for all $E,\Sigma$ with at most $M$, $N$ components. If $\kappa_{M,N}=\pi$ for all $M$ ($N$ fixed), then for every $\eta>0$ there is $C(N,\eta)<\infty$ with $C(E,\Sigma)\le C(N,\eta)e^{(\pi+\eta)|E||\Sigma|}$ for all $\Sigma$ with at most $N$ components and every measurable $E$ with $|E|<\infty$.
```

(b) The sentence after the list becomes: "In the statements on separated pieces, on the reduction and on short intervals the roles of $E$ and $\Sigma$ can be exchanged, since $C(E,\Sigma)=C(\Sigma,-E)$."

(c) In "What remains open", replace the text from "The answer is yes, with an arbitrary second set" to "... a union of boundedly many intervals." by:

```latex
The answer is yes, with an arbitrary second set, if one of the two sets is an interval, or a union of two intervals of equal length, in both cases also together with boundedly many much shorter intervals at arbitrary positions, or a union of boundedly many intervals that are far apart compared with their lengths. The question is open already for sets $\Sigma$ that consist of two intervals of different comparable lengths $a<b$, or of three intervals, at distances comparable to their lengths, with an arbitrary set $E$ (for lengths $a<b$ the theorem on two intervals gives only the exponent $\frac{2b}{a+b}\pi$); by the last items one may assume that $E$ is a union of boundedly many intervals, that both shapes are fixed, and that $|E||\Sigma|\to\infty$.
```

(d) After remark (c) in "Remarks on two general sets":

```latex
(d) \emph{A pointwise inequality that would suffice for boundedly many intervals: not proved.} For a finite union $E$ of intervals let $u_E$ be the positive harmonic function in $\C\setminus(\R\setminus E)$ that vanishes on $\R\setminus E$ and satisfies $u_E(z)=|\operatorname{Im}z|+O(1)$ at $\infty$. Boole's map of $E$ gives $u_E\le\frac12|E|$ on $E$. Suppose that for all finite unions $E,\Sigma$ and $\eta>0$ there is $C$ with $|f(t)|^2\le Ce^{2\pi\tau|\Sigma|u_E(t)+\eta\tau}\int_{\R\setminus E}|f|^2$ for all $t\in E$, $\tau\ge1$ and all $f\in L^2(\R)$ with $\hat f=0$ outside $\tau\Sigma$. Then $\kappa_{M,N}=\pi$ for all $M,N$, and so $C(E,\Sigma)\le C(N,\eta)e^{(\pi+\eta)|E||\Sigma|}$ for all $\Sigma$ with at most $N$ components and every measurable $E$ with $|E|<\infty$. This implication is proved, and so is the inequality if $E$ or $\Sigma$ is an interval; in general it is supported only by numerical tests.
```

(e) Bibliography:

```latex
\bibitem{Roc} R.~Rochberg, \emph{Linear maps of the disk algebra}, Pacific J.\ Math.\ \textbf{44} (1973), 337--354.
\bibitem{CMS} D.~Courtney, P.~S.~Muhly, S.~W.~Schmidt, \emph{Composition operators and endomorphisms}, Complex Anal.\ Oper.\ Theory \textbf{6} (2012), no.~1, 163--188, DOI 10.1007/s11785-010-0075-4, arXiv:1003.2806.
```

(f) Proofs, before "Remarks on two general sets":

```latex
\smallskip\noindent\emph{Proof of the statement on short intervals.} Let $\delta(E,\Sigma)=1-\|P_\Sigma P_E\|^2$, as in the reduction.
\emph{Claim.} For all integers $q,M\ge1$ and $\varepsilon\in(0,1]$ there are $\rho\in(0,1)$ and $C<\infty$, depending only on $q,M,\varepsilon$, with the following property. Let $E$ be a union of at most $M$ intervals, $0<|\Sigma'|<\infty$, let $R_1,\dots,R_q$ be intervals with $|R_j|\le\rho|\Sigma'|$, $\Sigma=\Sigma'\cup R_1\cup\dots\cup R_q$, and $E'=E+[-\frac\varepsilon M|E|,0]$. Then $|E'|\le(1+\varepsilon)|E|$ and
\[\delta(E,\Sigma)\ge C^{-1}e^{-\varepsilon|E||\Sigma'|}\,\delta\bigl(E',\,\Sigma'+[0,\varepsilon|\Sigma'|]\bigr).\]
\emph{The claim gives the statement.} By the reduction we may replace $E$ by a union of at most $Q_0$ intervals, where $Q_0$ depends only on $q$ and $\eta$, not on $\rho$. Then we use the claim with $M=Q_0$, $\Sigma'=\Sigma_0$ and a small $\varepsilon$, and the theorem for one interval, or for two intervals of equal length, for the set $\Sigma_0+[0,\varepsilon|\Sigma_0|]$.

\emph{Proof of the claim.} Let $|E|=1$, $T=|\Sigma'|$, $\ell=\varepsilon/M$, $\gamma=\varepsilon/16$, and let $f$ be extremal for $\delta=\delta(E,\Sigma)$: $\|f\|_2=1$, $\hat f=0$ outside $\Sigma$, $\int_{\R\setminus E}|f|^2=\delta$. By \cite[Theorem~2.2]{N93}, $\delta\ge\frac1{130}e^{-AT}$ with $A=132$. We may assume that $T$ is large and $\delta\le e^{-2\gamma T}$. Constants $c,C>0$ depend only on $q,M,\varepsilon$.

\emph{(1) A cluster.} For $D>0$ join neighbouring components of $E$ whose gap is shorter than $D$. The number of the clusters does not increase with $D$ and lies between $1$ and $M$. So among $M+1$ radii that grow as fast as we like, two consecutive ones give the same clusters. Hence there are $\Lambda$ and $K$ from a finite list that depends only on $q,M,\varepsilon$, with $K$ as large as we like in terms of $\Lambda$, and a union $E_1$ of components of $E$ such that, after a translation, $E_1\subset[-\frac\Lambda2,\frac\Lambda2]$, $E\cap[-K-1,K+1]=E_1$ and $\int_{E_1}|f|^2\ge\frac1{2M}$.

\emph{(2) Tur\'an's lemma.} Let $B=[-K-1,K+1]$ and $f=f_0+\dots+f_q$, where $f_0$ has its spectrum in $\Sigma'$, $f_j$ in $R_j$, and $\sum_j\|f_j\|_2^2=1$. Removing indices one by one we find $\mathcal J\subset\{1,\dots,q\}$ such that $\|\sum_{\mathcal J}c_jf_j\|_{L^2(B)}\ge e^{-AT}\max|c_j|$ for all $c$, and such that every $f_i$ with $i\ge1$, $i\notin\mathcal J$, has in $L^2(B)$ at most the distance $2^qe^{-AT}$ from $U=\operatorname{span}\{f_j:j\in\mathcal J\}$. If $\rho$ is small, then $f_j$, $j\ge1$, differs on $B$ by at most $e^{-(A+2)T}$ from an exponential times a polynomial with at most $\nu T$ coefficients, with $\nu$ as small as we like. The constant in \cite[Theorem~1.5]{N93} does not depend on the frequencies. So for every $\theta>0$, if $\rho\le\rho(\theta,q,M,\varepsilon)$ and $T$ is large,
\[\|u\|_{L^2(B)}\le2e^{\theta T}\|u\|_{L^2(G)}\qquad\text{for all $u\in U$ and all measurable $G\subset B$ with $|G|\ge\ell/4$.}\]

\emph{(3) A determinant.} Let $m=|\mathcal J|$ and $W(t,s)=\det(f_i(t+s_k))$, $i\in\{0\}\cup\mathcal J$, $0\le k\le m$, $s\in[0,\ell]^{m+1}$. Then $g(t)=\int|W(t,s)|^2ds$ is $(m+1)!$ times the Gram determinant of $f_0$ and the $f_j$, $j\in\mathcal J$, in $L^2(t,t+\ell)$. So $g(t)\le(m+1)!\int_t^{t+\ell}|f_0|^2$ for all $t$, and $g=(m+1)!\,\mathcal D\,d^2$ for $|t|\le K$, where $\mathcal D(t)$ is the Gram determinant of the $f_j$, $j\in\mathcal J$, and $d(t)$ the distance of $f_0$ to $U$. Every term of $W$ contains $f_0$ once and every $f_j$ once. So for every $s$ the spectrum of $W(\cdot,s)$ lies in the sum of $\Sigma'$ and one interval of length at most $q\rho T$, which does not depend on $s$; the positions of the $R_j$ only translate it. Let $\varphi(t)=(\frac{\sin\pi\alpha t}{\pi\alpha t})^k$ with $\alpha k\le\frac12\varepsilon T$, where $\alpha$ and $K$ are such that $\varphi\ge e^{-\gamma T}$ on $[-3\Lambda,3\Lambda]$ and $|\varphi|\le e^{-C_5T}$ for $|t|\ge K$, $C_5=q(A+1)+A$. Let $E_1'=E_1+[-\ell,0]\subset E'$ and $\delta'=\delta(E_1',\Sigma'+[0,\varepsilon T])$. The definition of $\delta'$, applied to $\varphi W(\cdot,s)$ (a translation of the spectrum does not matter), and integration over $s$ give
\[\delta'\int_\R\varphi^2g\le\int_{\R\setminus E_1'}\varphi^2g.\]

\emph{(4) End.} If $|t|\le K$ and $t\notin E_1'$, then $[t,t+\ell]$ does not meet $E$. As $f_0\equiv f-\sum_{i\ge1,\,i\notin\mathcal J}f_i$ modulo $U$, we get $d(t)\le\|f\|_{L^2(t,t+\ell)}+q2^qe^{-AT}$ there. So the right side is at most $C\max_{|t|\le K}\mathcal D\cdot(\delta+e^{-2AT})+Ce^{-2C_5T}$. By (2), on $[-K,K]$ we have $\max\mathcal D\le4^qe^{2q\theta T}\min\mathcal D$ and $\min\mathcal D\ge ce^{-2q(A+\theta)T}$. Moreover, $d\ge e^{-\gamma T}$ on an interval of length $\ell/4$ in $[-3\Lambda,3\Lambda]$. Otherwise $f$ is $2e^{-\gamma T}$-close to $U$ in $L^2$ on each window of a chain of windows of length $\frac34\ell$ with overlaps $\frac12\ell$ that covers $E_1$ and has at most $10M^2/\varepsilon$ members. The first window over each component of $E_1'$ does not meet $E$, so $\|f\|_{L^2}\le\delta^{1/2}\le e^{-\gamma T}$ there. By (2) the smallness passes from one window to the next with a factor $8e^{\theta T}$. For small $\theta$ and large $T$ this contradicts $\int_{E_1}|f|^2\ge\frac1{2M}$. So the left side is at least $c\,\delta'e^{-4\gamma T}\min\mathcal D$. We divide, with $q\theta\le\gamma$, and use $e^{-AT}\le130\,\delta$ and $2q(A+\theta)-2C_5\le-2A$: $\delta(E',\Sigma'+[0,\varepsilon T])\le\delta'\le Ce^{6\gamma T}\delta\le Ce^{\varepsilon T}\delta$. $\square$

\smallskip\noindent\emph{Proof of the statement with a weight.} Let $\beta=\frac12|E|$, $J=[-\beta,\beta]$, and let $m$ be Boole's map of $E$ as in Step~1 (with $E$ in place of $\Sigma$): $m(t)=t+d-\sum_{k=1}^{n-1}c_k/(t-\mu_k)$, $c_k>0$, $E=m^{-1}(J)$ up to end points, and $\operatorname{Im}m(z)\ge\operatorname{Im}z$ for $\operatorname{Im}z>0$. Let $e_0=1$, $e_k(t)=c_k^{1/2}/(t-\mu_k)$ and $V_kg=e_k\cdot(g\circ m)$. For real $y$ the sum of all residues of $e_ke_l/(m-y)$ gives
\[\sum_{m(t)=y}\frac{e_k(t)e_l(t)}{m'(t)}=\delta_{kl}\qquad(0\le k,l\le n-1);\]
indeed, the only other residues are $-1$ at $\mu_k$ if $k=l\ge1$, and the one at $\infty$ if $k=l=0$. As $dy=m'\,dt$ on each branch, the $V_k$ are isometries of $L^2(\R)$ with orthogonal ranges, $\sum_kV_kV_k^*=1$, and $V_k^*L^2(E)\subset L^2(J)$. (For finite Blaschke products this construction is known, see \cite{Roc} and \cite[Theorem~3.3]{CMS}.) For $\tau\ge0$ and $\operatorname{Im}z>0$ we have $|e^{2\pi i\tau(m(z)-z)}|\le1$. So $V_k$ maps the functions with spectrum in $[\tau,\infty)$ into themselves, and by complex conjugation also those with spectrum in $(-\infty,-\tau]$. Hence, for $f\in L^2(E)$ and $g_k=V_k^*f$,
\[\sum_k\int_\tau^\infty|\hat g_k|^2\le\int_\tau^\infty|\hat f|^2,\qquad\sum_k\int_{-\infty}^{-\tau}|\hat g_k|^2\le\int_{-\infty}^{-\tau}|\hat f|^2\qquad(\tau\ge0).\]
The sets $\{\varrho>\lambda\}$ are unions of two such half-lines, up to the point $0$; so $\sum_k\int|\hat g_k|^2\varrho\le\int|\hat f|^2\varrho$. Finally $\hat g_0(0)=\langle f,V_0\mathbf 1_J\rangle=\int_Ef=\hat f(0)$. $\square$

\smallskip\noindent\emph{Proof of the statement on fixed shapes.} \emph{(a) Localization.} If $E$ has at most $M$ components, there is a union $E_1$ of components of $E$ with a hull of length at most $L(M,\varepsilon)|E|$ and $\delta(E,\Sigma)\ge C(M,\varepsilon)^{-1}e^{-\varepsilon|E||\Sigma|}\delta(E_1,\Sigma+[0,\varepsilon|\Sigma|])$: this is the proof of the claim with $\varphi f$ in place of $\varphi W$. \emph{(b) Continuity.} Let $E$ be a fixed finite union of closed intervals with positive gaps, $E_h=E+[-h,h]$. For all $N$ and $\eta>0$ there are $h_0,C$, depending on $E,N,\eta$ only, with $\delta(E,\Sigma)\le Ce^{\eta|\Sigma|}\delta(E_h,\Sigma)$ for $0<h\le h_0$ and all $\Sigma$ with at most $N$ components. Indeed, beside each of the intervals of length $h$ that form $E_h\setminus E$ there is an interval of length $h$ outside $E_h$; on the union of the two an extremal function for $\delta(E_h,\Sigma)$ is, up to $e^{-(A+1)|E||\Sigma|}$, an exponential sum to which Nazarov's lemma applies. \emph{(c) The uniform bound.} If it fails for some $\eta$, there are pairs with $|E_n|=1$ and $T_n=|\Sigma_n|\to\infty$ that violate it with constants tending to $\infty$. We apply (a) to $E_n$ and then to $\Sigma_n$, and cover the two sets, the second one divided by $T_n$, by the intervals of a fixed fine grid. So infinitely many of these pairs are compared with $(E^\circ,T_n\Sigma^\circ)$ for one fixed pair of shapes, whose measures are as close to $1$ as we like; this contradicts the definition of $\kappa_{M,N}$. The last sentence of the statement follows with the reduction to finitely many intervals. \emph{(d) The supremum is attained.} Let $|E_n|=|\Sigma_n|=1$, $\kappa(E_n,\Sigma_n)\to\kappa_{M,N}$, and let all end points converge in $[-\infty,\infty]$. By (a), $\kappa(E_n,\Sigma_n)\le\varepsilon+\kappa_{M,N}(1+N\varepsilon)|E_{n,1}|$ for a cluster $E_{n,1}$ of $E_n$ with a bounded hull. So for small $\varepsilon$ and large $n$ all components of $E_n$ whose lengths do not tend to $0$ belong to $E_{n,1}$ and stay, after a translation, in a bounded interval; the same holds for $\Sigma_n$. Let $E,\Sigma$ be the unions of their limits; $|E|=|\Sigma|=1$. The components whose lengths tend to $0$ are removed by the claim, first from $E_n$, then from $\Sigma_n$; it is essential here that $\rho$ does not depend on their positions. For every $\varepsilon_1>0$ this gives $\kappa_{M,N}\le3\varepsilon_1+\kappa(E_h,\Sigma_h)$ with $h=3\varepsilon_1$. By (b), used for $E$ and for $\Sigma$, $\kappa_{M,N}\le\kappa(E,\Sigma)$. $\square$
```
