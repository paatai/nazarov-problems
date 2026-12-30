Curated by Paata Ivanisvili

# N055, Theorem S3: hostile audit

**VERDICT: VALID WITH FIXES.** One quoted lemma has to be replaced by a proof for s = 3 (F1, complete text in Section 3); no gap and no counterexample; five cosmetic points. Object: EX/n055_S3_audit_version_2.md, md5 7e32faee71ef67757f2b1f1502ccac0a (frozen 04:48 PT; sections 1-7 were read in the first file, md5 ab66d2d2dae73b6f1c30b46c3d0741d6, and compared by diff). Start: Wednesday 30 December 2026, 04:44 PT; end: 05:15 PT. Automated reader.

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| Lemma 1.1, Lemmas 2.1, 2.2 (with all numbers) | VALID |
| Lemma 3.1, Proposition 4.1, Lemmas 5.1, 5.2, (6.4)-(6.8) | VALID |
| Theorem A (all centres) | VALID; it uses no other text of the project |
| (8.1) for s = 3 | TRUE, but the quoted source covers only s > 3: F1 (complete proof below) |
| Lemma 8.1, 8.2, 8.3 (version 2) | VALID, given (8.1) |
| **Theorem S3** | **VALID WITH FIXES (F1)** |

## 2. Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| Lemma 1.1 | dyadic shells, no atoms by (ii), (log)^{1/2}, delta -> 0 with (iii) for 2R | OK |
| 2.1 kernels | series of phi; k = phi'/(2t); phi(t_0) = a^4(3+a)/(2u^3); k(t_0) = a^2(u+2+3/u)/2 | OK |
| Lemma 2.1(a),(b) | f(q), cases q <= 1 and q >= 1; a^2 f((b+a)^2) = phi_-; a^2 f(1) convex in sigma, end values phi(t_0) and -a^4/2; second derivative (3/4)(1-(1+t)^{-4})/t; comparison at sigma = a^2 | OK |
| Lemma 2.1(c) | formula for a^2 S; monotone in a (both ranges, case 3u^{-2} > 1); S(1,1) = 37/16; slope -11/2; 37 a^{-2} b^{-4} | OK |
| 2.2 Step 0, (2.2) | Y = N_0-N = r^3 D'; N(1) <= m; jump of Y at 1; decay at infinity. (2.2) is used for a^{-4}D, which is only locally Lipschitz: enough for the partial integration | OK (cosmetic) |
| Step 1 (2.3), Step 2 (2.4) | both identities derived again, boundary terms r^{2m-2} | OK |
| Step 3 (2.5), (2.6) | sign of int D d(b^3 g'), three terms of zeta | OK |
| (2.7) | int a^{-2}dN^in = 2+n; row 2 of the table is 0.6+0.9 a_i^2 at the left end of each interval, so monotonicity of zeta gives the bound | OK (table: own program, Section 5) |
| Step 4 (2.8), (2.9) | atoms (half of the diagonal), Ybar dY = d(Y^2)/2, homogeneity W a^{m-4}, values 5/8-n, (2-m)I_1, n_1^2/2-3I_2 | OK |
| Step 5 | coefficients c_1 = 5.129... (W = 1), c_2 = 71/16, 22; 37/32+1/2 = 53/32 | OK |
| Step 6, Step 7 | q(r_0) = n_0 r_0^{-3}; numbers 1.006, 1.641, 2.984; the variational argument for n_0 = 1/4 (3/16); A(0.2) = 2.19202, A(0.15) = 2.42325, A(0.1) = 2.65120, A(0) = 3.09727 | OK |
| 3.1 (3.1)-(3.3) | G, omega = 2 pi^2, convergence of v, mean values tau_r; reduction to A >= 3/4 | OK |
| 3.2 (3.4)-(3.6) | K_r = K*phi_r, mass 1; shells; o(log) through Minkowski | OK |
| Lemma 3.1 | (a) L^3 by (H3), (b) exponent 5/2, (c) div T_r = omega nu_r V_r, uniform (ii) for nu_r, density in W^{1,3} | OK |
| Proposition 4.1 (attack points (a), (b)) | T:DX for X = -beta x in dimension 4; beta constant on B(0,delta) gives a term of the right sign, so the singularity at y is harmless; Green's formula and both cut-off errors R^{-3/2}; three coefficients; H' = 2(h-H)/t; 4r k; k >= p'^2 | OK |
| Lemma 5.1 | (1) absorption for Y, both kinds of pairs; (2) Taylor, spherical integral C r^{-3}/abs(z-z'); (3) mean square of V; H_y | OK |
| Lemma 5.2 (1), (2) | K*phi = xi K; identity for div S (gradients); X_j -> X in W^{1,3}; S -> 2T | OK |
| Lemma 5.2 (3) (attack point (c)) | difference of the two terms = int phi(h)(X(y)-X(y+h)).V(y+h); Cauchy-Schwarz on dyadic shells, r(1+log 1/r) summable; the factor 1/Lambda_* remains. X = F(v,.) enters only through DX in L^3 and abs(X(y+h)-X(y)) <= C(abs(v(y+h)-v(y))+abs(h)) | OK |
| 6.1, (6.1), (6.2) | scaling of P; constants C_* absolute; 4^{9/4} = 22.6 < 40 | OK |
| 6.2 | grad tau^eta = -s_eta K; q_y quadratic; 0 <= sigma <= 3 eps on E; sigma(0) > eps | OK |
| (6.4), (6.5), N_1 (attack point (d)) | error o(log)/Lambda_*; three cases of (6.5), completion of the square, S_1^3 <= 4(sum of cubes); support in B(0,4 Lambda); I(4 Lambda) <= 40 I(Lambda) | OK |
| N_2, N_3, (6.6), (6.7) | F is C^1, since (.)_+^2 is C^1; xi = 1 for abs(x-y) > 1; absolute convergence C a^{1/4-4}; choice of y_eps | OK |
| 6.4 (a)-(c), (6.8) | tau_K maximal for abs(z) <= K; scaling of Lemma 2.1(b); diagonal abs(x) = abs(z): -l <= S_o; square completed | OK |
| Section 7 | uniform bounds; no mass lost at 0 (factor 2+8/3 <= 5); atoms at 1; lower semicontinuity; continuity of S, S_o across b = 1+a and a = b; tails | OK |
| Lemma 8.1 | v_1 in [1,2B+1]; far part (2B+1)B^2; antisymmetry; the minimum is -(2B+1)^2 abs(chi-chi')^2, so (4B+2)^2 is enough | OK |
| 8.2 point picking, (8.2) | f <= C_0(1+abs(q)/R); number of steps C log j; D_q(1) <= 2.85+o(1); large radii C_nu(1+log j) | OK |
| 8.3 (version 2): (H1), (i), (H3) | potential of nu_j: three ranges (term with j^{-3/4}, points abs(x) >= j/4 with (8.1) at the centre x); locally uniform convergence of the inner integrals; theta <= (16/3)p(2r) | OK, given (8.1) |
| Section 2, all numbers, repeated with interval arithmetic and exact rationals (`code_n055_S3_hostile/radial_interval.py`) | ten rows of the table; W = 1.0174972...; c_1 = 5253/1024, c_2 = 71/16, 22; A(0.2) = 2.192015625, margin 0.05798; the other ranges 0.0828, 0.490, 1.387; A' affine and negative; energy 3/16 | OK |
| Lemma 2.2 as a statement (`radial_max.py`, own program: DC iteration for the maximum of right side minus left side over discrete data) | m = 0.25: -0.601, -0.526, -0.494, -0.481 on four grids (atoms cost self-energy), so the true value is about -0.45; sign change near m = 0.28 | agrees with 9.1, 9.3 |
| Algebra of 4.1 for smooth non-stationary densities without symmetry (`onecentre.py`): without (i) the proof gives int g(v-v(0))n dx + int (b/r^2) x.V n dx = [h+H]/(2 Lambda_*) + int(2br^3+2 xi r)k dr | three cases, agreement of 7 digits, k >= p'^2 | OK |
| Lemma 2.1(b), 6.4(b), monotonicity, convexity in b^{-2} (`kernels.py`, 4 million random points each) | no violation; the inequalities are sharp for b >= 1+a (x, z on one ray) | OK |

## 3. Issues with complete texts

No issue is fatal. One has to be fixed (F1), the others are cosmetic (F2-F6). The corrections of the two constructors that version 2 contains (first lines of the proof of (H3) in 8.3; "locally Lipschitz" in (2.2)) are right; I derived them again. Their check files are not on the branch and not in the shared folder, so I could not look at them.

**F1 (to be fixed; Section 8, the quotation before (8.1)).** [H4, Proposition 3.1] is stated and proved for s > 3 only. The text refers to a private note for s = 3. The statement (8.1) is true. *Replace the paragraph in parentheses after (8.1) by the following lemma* ([V2] = paper reflectionless-growth-all-radii, version 2; numbers of the audit version, md5 53bb060f...).

> **Lemma 8.0.** There are absolute constants β ∈ (0,1/4] and C such that (8.1) holds for every measure ν on ℝ⁴ with (i) and (ii), all p ∈ ℝ⁴ and 0 < r ≤ R.
> *Proof.* Let b = 7/4. C is absolute, C' may depend on ν. For p ∈ ℝ⁴ and R > 0 let ν' = χ_{p,R}ν, V_R(x) = ∫K(x-y)(χ_{p,R}(y)-χ_{p,R}(x))dν(y), h(ν') = ∬_0^∞θ_{ν'}(x,r)²r^b(dr/r)dν'(x). By (i) with X = χ_{p,R}²f, as in [V2, (7.2)], ½∬K(x-y)·(f(x)-f(y))dν'dν' = ∫V_R·f dν' for Lipschitz maps f; in particular ∫V_Rdν' = 0. V_R is bounded by (ii).
> *(1) h(ν') < ∞, and h(χ_ρν) ≤ C'ρ^{5/2} for ρ ≥ 1.* Let 0 < e_1 < min(1-A,1/8), κ_- = -2+2e_1. By (ii), ν satisfies (L1) in [V2, Theorem 1.2] with λ = 3/4, and (L2) for κ_-, because 2-2e_1-2A > 0; (L3) is (i). [V2, Proposition 7.1] with n = 4, s = 3 and κ_e = -7/4 gives the claim. Its hypotheses hold: 2 ≤ 3 < 5, 3+κ_- = 1+2e_1 > 1, κ_e < 2+κ_-, and [2+e_1,17/8] contains no integer.
> *(2) h(ν') ≤ C∫V_R·(K_{5/4}∗ν')dν', K_{5/4}(x) = x|x|^{-9/4}.* This is [V2, Proposition 4.4] in ℝ⁴ for the pair (3,5/4); (4.11) there holds by [V2, Lemma 4.5(i)], and (3+5/4)/2 = 17/8 is not an integer. J_ε = ∫V_R·F_εdν' tends to the right side, because F_ε → K_{5/4}∗ν' uniformly (ν'(B(x,r)) ≤ C'r^{3-A}, r ≤ 1, and 3-A > 2 > 5/4), and Ω_ε → 0 by (1) and dominated convergence.
> *(3) Mean.* Write V_R = V_R^0-χ_{p,R}Q_R, Q_R = ∫_{|y-p|≥4R}K(p-y)dν(y). Then |V_R^0| ≤ C(e_R+𝔇_p(R)), and |V_R^0| ≤ C𝔇_p(R) on B(p,R/2). With (2) the proofs of [V2, Lemma 4.7 (case (c)), Proposition 4.8, Corollary 4.9] apply with F = 0, 𝔈 = 𝔇_p and T = ∞. (The sum Σ8^{-Li}h(χ_{p,8^iR}ν) that is absorbed is finite by (1) for L ≥ 4; the index j there exists, because ν(B(p,8^iR)) = O(8^{9i/4}).) So h(ν') ≤ C𝔇_p(R)³R^{3+b} and ∫_{B(p,3R)}e_Rdν ≤ C𝔇_p(R)²R³.
> *(4) One centre.* Let X_p(x) = |x-p|^{-2}(x-p). Then
> (8.0) 4∫_0^∞rθ_{ν'}(p,r)²dr ≤ ∬K(x-z)·(X_p(x)-X_p(z))dν'(x)dν'(z).
> For the proof let V' = K∗ν' ∈ L²(ℝ⁴), T' = V'⊗V'-½|V'|²I and X_δ(x) = max(|x-p|,δ)^{-2}(x-p). As in 3.1(c), -(ω/2)∬K(x-z)·(X_δ(x)-X_δ(z))dν'dν' = ∫T':DX_δdx, and by the formula in 4.1(1) T':DX_δ = -2|x-p|^{-2}V_r'^2 for |x-p| > δ and -δ^{-2}|V'|² for |x-p| < δ. Since ⨍_{∂B(p,r)}V_r'dσ = θ_{ν'}(p,r), the double integral is ≥ 4∫_δ^∞rθ_{ν'}(p,r)²dr. Let δ → 0; the double integral with X_p converges absolutely, because ∫|x-p|^{-1-A}dν' < ∞.
> *(5) Centre estimate.* The right side of (8.0) is 2∫V_R·X_pdν' (cut X_p off in B(p,δ), δ → 0; same majorant). With (3) the proof of [V2, Proposition 4.11] applies for s = 3, T = ∞ (only Case 1 occurs, since 8^{-9i}ν(B(p,2·8^iR)) → 0) and gives ∫_0^Rrθ(p,r)²dr ≤ C(R𝔇_p(R))².
> *(6) Small gain.* Let 𝒫(r) = ∫_0^rr'θ(p,r')²dr' and D(r) = rθ(p,r). Then 𝒫(r) ≤ C(r𝔇_p(r))² and D(r)² ≤ C(𝒫(2r)-𝒫(r)). The proof of [V2, Lemma 4.12] with A_0 = 1, q = 2, ε_N = 0 gives (8.1). Only D(r) ≤ C'r^{1-A} is known in advance, so one takes the sums over i ≤ M there; in the summation by parts the terms with 𝒫_M and 𝒫_{M+1} have a negative sign, the bound does not depend on M, and M → ∞. ∎

**F2 (cosmetic; 8.3, (H3), points |x| ≥ j/4).** (8.2) is stated for centres |q| ≤ j. *Write* "by (8.2) and B(x,ρ) ⊂ B(0,2ρ) for ρ ≥ |x|" *in place of* "by (8.2)".

**F3 (cosmetic; Lemma 5.2).** *Add at the end of (3):* "(For r in a compact subset of (0,1] the integrals in 5.1 are bounded, by (3.2) and 3.1(b); so they are ≤ C_R(1+log(1/r)) for all r ≤ 1.)"

**F4 (cosmetic; Section 6.3, N_1).** The antisymmetry is used for a fixed ρ_1 > 0, where the double integral converges absolutely. *Add* "(ρ_1 > 0 is fixed)".

**F5 (cosmetic; Section 1).** The reference for (8.1) in the list "References" has to be changed according to F1; Theorem A does not use it.

**F6 (credit).** *Add to Section 1:* "Functions v with div(∇v⊗∇v-½|∇v|²I) = 0 whose Laplacian is a measure are studied by R. Rodiac, *Regularity properties of stationary harmonic functions whose Laplacian is a Radon measure*, SIAM J. Math. Anal. (2016), DOI 10.1137/15M1021155, arXiv:1504.07457, for n = 2; there (∂_zv)² is holomorphic, and the analogue of Theorem S3 with every exponent m < 1 is immediate."

## 4. Points that decide the validity (own derivation)

**(1) The one-centre inequality needs no regularity at y.** For X = -β(|x|)x in ℝ⁴, T:DX = (β+½rβ')|V|²-rβ'V_r². With β = b/r², b' = -2rg, the first factor is -g and the second one is 2b/r²+2g. If β is frozen on B(0,δ), this ball contributes β|V|² ≥ 0; this term may be dropped in the direction that is needed. The rest is exact: with U = v(0)-v = rW, h = ⨍W², k = ⨍W_r² the terms with h and h' add up to total derivatives, [h+H]/(2Λ_*). For a function of degree 1-A' about y (0 < A' < 1) h blows up like r^{-2A'}; so the boundary term at ρ_1 is the only place where concentration can enter. It is killed after averaging over y by (H3): ∫(h_y+H_y)(ρ_1)dν = o(log 1/ρ_1), against Λ_* ~ log(1/ρ_1). My numerical test of the algebra for three non-stationary densities agrees to 7 digits.

**(2) The linear term.** The field of ν at y is not defined pointwise. What is needed is ∫X·(V∗ϕ)dν → 0 for the logarithmic averages ϕ and for X = F(v(y),y). The polarized tensor S = V⊗V'+V'⊗V-(V·V')I gives ∫X·V'dν+∫X·Vν'dx = -ω^{-1}∫S:DX, and S → 2T in L^{3/2}_loc, X ∈ W^{1,3}; so the sum tends to 0 by stationarity. The difference of the two terms is ∫dν(y)∫ϕ(h)(X(y)-X(y+h))·V(y+h)dh; on the shell |h| ~ r it is ≤ C Λ_*^{-1}·r(log 1/r). It is summable, and 1/Λ_* → 0. That X depends on v costs only |v(y+h)-v(y)|, which is estimated by h_y. This is right.

**(3) The averaging over almost maximal points.** The weight w = χ_Λ²σ² is an increasing function of Π. Therefore the short-range part (w(y)-w(x))(Π(y)-Π(x)) has a sign, up to the cut-off error (6.5), which is quadratic in χ_Λ(y)-χ_Λ(x), hence ≤ C|x-y|²Λ^{-2}σ³. No smallness of ε and no upper bound for the number of almost maximal points is needed. The doubling (6.3) with 40 > 4^{9/4} is possible for arbitrarily large Λ.

**(4) Order of the constants.** Theorem A: C_* absolute; ε; normalization (p, R_0); Λ with C_*Λ^{-2} ≤ ε; ρ_2; ρ_1 → 0; ρ_2 → 0; the point y_ε; ε → 0. Theorem S3: A, e_1 (only for finiteness); β, C absolute; f_0, j; B absolute in 8.1; j → ∞; δ → 0. No circle.

## 5. Attempts to refute

**(a) Section 2** was repeated with interval arithmetic and exact rational numbers (`code_n055_S3_hostile/radial_interval.py`): the margin 9/4-A(1/5) = 0.05798... is positive, all other comparisons have larger margins. The lemma itself has more room: the maximum of (right side)-(left side) of (2.1) over discrete data is about -0.48 on my finest grid (`radial_max.py`), and 0 is reached only for m near 0.27-0.28.

**(b) Homogeneous examples of degree 9/4.** *Near miss.* Let E = {x_4 = 0, x' ∈ 𝒞}, 𝒞 ⊂ ℝ³ a circular cone. The positive harmonic function of ℝ⁴∖E that vanishes on E is homogeneous of a degree that increases continuously from 0 (thin cone) to 1/2 (𝒞 a half-space) and 1 (𝒞 = ℝ³). For one aperture the degree is exactly 1/4. Let v be minus this function. Then ν = -Δv/ω ≥ 0 is carried by E, ν(B(0,ρ)) = cρ^{9/4}, (ii) holds with A = 1/2, and v = 0 on E, so K∗ν = 0 at all interior points of E in the sense of principal values. But ν is not stationary: at the edge the density is like dist^{-1/2}, and the edge carries a force (with X = e constant near 0, e the axis of 𝒞, the flux of T through ∂B(0,ρ) is not 0). (iii) fails, too: ∫θ(y,r)²dν ~ r^{-1/2} near the edge. So (ii) together with a pointwise equation K∗ν = 0 on E does not give ν = 0; the weak equation (i), which sees the edges, is used in an essential way in 3.1(c).
*Cones without edges:* if E is a cone over a closed surface, v is constant, hence 0, on E, and |∂_nv| is equal on both sides; so v ≠ 0 in at least two components of ℝ⁴∖E, each with a degree 1/4; by the inequality of Friedland and Hayman the sum of the two degrees is ≥ 2. So there is none.

**(c) Planes.** A hyperplane has growth 3 > 9/4. For a density f on a hyperplane, (i) forces (-Δ)^{-1/2}f = const. on {f > 0} without edge force; f = |x|^{-3/4} does not satisfy this (potential c|x|^{1/4}). Finite unions of half-hyperplanes with constant densities have growth 3; 2-planes violate (ii) (A = 1).

**(d) Radial measures.** With X = f(r)x/r, (i) reads ∫f r^{-3}½(N(r)+N(r^-))dN = 0 for all f; so N = 0.

**(e) Products** λ⊗ℋ² (λ on ℝ², kernel x/|x|², growth ρ^{1/4}): (∂_zv)² is an entire function that is small in the mean at infinity, so it is 0. The theorem is true there for every m < 1; this is consistent with the claim.

**(f) A formal check.** For ν = ℋ³ on a hyperplane (m = 1, outside of the hypotheses, some integrals diverge logarithmically) one has v(x) = v(y) on E, W_r = 0, k_y = 0 and h = H = const; so (4.1) reads 0 ≥ -h/Λ_*, an equality in the limit. This is what one expects, because the theorem is false for m = 1.

## 6. Question, novelty, not checked

**The question.** Theorem S3 is a statement about measures on ℝ⁴. By itself it does not answer Question 10.4 for s = 3; the deduction (constructor R7, exponent 41/27 > 3/2 for all d ≥ 5) is audited by another reader. If that deduction is right, s = 3 is settled for the exponent s/2+ε. The last sentence of the question (ε = s/2) stays open.

**Novelty and credit.** A short search found no such Liouville theorem for n ≥ 3. Known: the two-dimensional theory (Rodiac 2016, see F6); for reflectionless measures of codimension one with a bounded Riesz transform the recent results of X. Tolsa (arXiv:2512.14534), which concern rectifiability and not growth. The monotonicity ρ^{-2}∫_{B_ρ}|V|² ↑ excludes only a' > 1 (m < 0). I did not find the combination of an almost maximal point with averaging in the literature.

**Not checked:** the claims in 9.1 on m = 1/3 (log.md) and 9.5; the count a' < 7/9 in Section 1. The proofs of the statements of [V2] that F1 uses were read in my audit of that paper (EX/n055_AUDIT_paper_v2_1.md).

## 7. Log

04:44 start; 04:48 change to version 2; 04:51 interval arithmetic for Section 2; 05:09 maximum of the radial functional; 05:11 kernels; 05:12 one-centre identity; 05:15 PT final text. (Times from the clock and from the files.)
