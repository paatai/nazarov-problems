Curated by Paata Ivanisvili

# Theorem R (d = 3, 1 < s < 2): blind reconstruction (level 1)

Input: `blind_inputs/n047_R_theoremR_blind_statement.md`, md5 2480ee7fb6cece42719a830f1bdf6eec, opened at 10:37 AM PT, 30 December 2026. Skeleton saved at 10:40 AM PT.
Not opened: `targets/riesz-reflectionless-middle-range/`, `n047_R10_audit_version/`, any other file with n047_R in its name, any report on the subject.
Prior knowledge: from earlier tasks (N055) I know the statements of the paper `reflectionless-cubic-identity` (list of theorems only) and the general facts on reflectionless measures. Nothing on a "Theorem R" or a certificate.

| step | status |
|---|---|
| 1. Transform of μ: bounded, constant on the support in the weak sense | PROVED |
| 2. The majorant is integrable for μ⊗μ⊗μ if the origin is a typical point | PROVED |
| 3. The integrals of G_2 and G_5 vanish | PROVED |
| 4. Positivity passes from densities to μ; μ = 0 | PROVED |
| **Theorem R** | **PROVED as stated, level 1** |

## 0. Conventions

θ(x,r) = r^{−s}μ(B(x,r)) ≤ 1; no atoms, since μ({x}) ≤ r^s. C depends on s, σ, D, η, e_0, θ, τ. K_δ(v) = v·max(|v|,δ)^{−s−1}, so K_δ = K for |v| ≥ δ and |K_δ| ≤ δ^{−s}. Dyadic shells: ∫_{|x−y|<r}|x−y|^{1−s}dμ(y) ≤ Cr, ∫_{|x|≥r}|x|^{−s−1}dμ ≤ C/r.
*Reflectionless* (Jaye–Nazarov): for Lipschitz f with compact support, ∫f dμ = 0, and Lipschitz χ with compact support, χ = 1 near supp f (the value does not depend on χ),
 ½∬K(x−y)[f(y)χ(x)−f(x)χ(y)]dμ(x)dμ(y)+∫(1−χ(x))∫K(x−y)f(y)dμ(y)dμ(x) = 0.
The exponent t = 2 of (F1) is used as "every t < 2".

## 1. The transform of μ

For y ∈ ℝ³, 0 < δ ≤ 1 let T_δ(y) = ∫[K_δ(y−x)−1_{|x|≥1}K(−x)]dμ(x). It converges absolutely (|K(y−x)−K(−x)| ≤ C|y||x|^{−s−1} for |x| ≥ 2|y|), and T_δ(y)−T_δ(z) = ∫[K_δ(y−x)−K_δ(z−x)]dμ(x).

**Lemma 1.** *There is c ∈ ℝ³ such that*
(a) ∫fT_δdμ → c∫f dμ (δ → 0) *for all Lipschitz f with compact support;*
(b) *for N ≥ 1:* sup{|T_δ(y)| : y ∈ supp μ, |y| ≤ N, 0 < δ ≤ 1} < ∞;
(c) ∫Ψ·T_δdμ → c·∫Ψdμ *for all Ψ ∈ L¹(μ;ℝ³) with bounded support.*
(This is the precise form of "the transform is constant μ-almost everywhere" that is used below; no principal value at a point is needed. Compare Jaye–Nazarov, J. Anal. Math. 135 (2018), Lemma 7.1, for (b).)

*Proof.* (a) Let supp f ⊂ B(0,n/2), n ≥ 2, E_n(y) = ∫_{|x|≥n}[K(y−x)−K(−x)]dμ(x), e_n = −∫_{1≤|x|<n}K(−x)dμ(x). As K_δ is bounded and odd,
 ∫fT_δdμ = ½∬_{B(0,n)²}K_δ(y−x)(f(y)−f(x))dμdμ+∫f(E_n+e_n)dμ → 𝓛(f) := ½∬_{B(0,n)²}K(y−x)(f(y)−f(x))dμdμ+∫f(E_n+e_n)dμ,
by dominated convergence with the majorant C_f|x−y|^{1−s}. 𝓛 is linear. Let ∫f dμ = 0 and take χ = 1 on B(0,n) in the definition of reflectionless. Pairs in B(0,n)² give ½∬K(x−y)(f(y)−f(x)); pairs with exactly one point outside, together with the second integral, give ∫_{|x|≥n}k dμ, k(x) = ∫K(x−y)f(y)dμ(y) = ∫[K(x−y)−K(x)]f(y)dμ(y) = O(|x|^{−s−1}), and this is −∫fE_ndμ. So 0 = −½∬_{B(0,n)²}K(x−y)(f(x)−f(y))−∫fE_ndμ = −𝓛(f). Hence 𝓛(f) = c∫f dμ.
(b) Let y_0 ∈ supp μ, |y_0| ≤ N. Call r ≤ 1 good if μ(B(y_0,4r)) ≤ 4^{s+1}μ(B(y_0,r)). For good r let f = 1 on B(y_0,r), f = 0 off B(y_0,2r), with Lipschitz constant 1/r. By (a) and since K_r−K vanishes for |v| ≥ r and |K_r−K| ≤ |v|^{−s},
 |∫fT_rdμ−c∫f dμ| = |½∬(K_r−K)(y−x)(f(y)−f(x))dμdμ| ≤ (1/r)∫_{B(y_0,3r)}∫_{|x−y|<r}|x−y|^{1−s}dμdμ ≤ Cμ(B(y_0,3r)) ≤ C∫f dμ.
Also |T_r(y)−T_r(y_0)| ≤ Cr∫max{|y_0−x|,r}^{−s−1}dμ(x) ≤ C for |y−y_0| ≤ 2r. So |T_r(y_0)| ≤ |c|+C.
For any δ let δ′ = 2^jδ be the first good radius ≤ 1 of this form; if there is none, let δ′ be the largest 2^jδ ≤ 1. For the radii 2^iδ, i < j, that are not good, θ(y_0,2^iδ) < ¼θ(y_0,2^{i+2}δ); so Σ_{i≤j}θ(y_0,2^iδ) ≤ C, and |T_δ(y_0)−T_{δ′}(y_0)| ≤ 2∫_{|y_0−x|<δ′}max{|y_0−x|,δ}^{−s}dμ(x) ≤ C. If δ′ is not good, δ′ > ½ and |T_{δ′}(y_0)| ≤ C_N trivially.
(c) Lipschitz functions with compact support are dense in L¹(μ|_{B(0,N)}); use (a) for the components and (b). ∎

## 2. The majorant is integrable if the origin is a typical point

**Choice of the origin.** Let p be a point for which (F1) holds: μ(B(p,r)) = o(r^t) as r → 0 for every t < 2; μ-almost every p is of this kind. Translate, so that p = 0. m(r) := μ(B(0,r)). So m(r) ≤ C_tr^t for r ≤ 1 and every t < 2 (C_t depends on μ, p), and m(r) ≤ r^s for all r.

**Lemma 2.** *For R > 0:*
(2.1) ∫_{B(0,R)}∫_0^{8R}(r^{−σ}μ(B(y,r)))²(dr/r)dμ(y) ≤ CR^{−2(σ−s)}m(18R);
(2.2) ∬_{B(0,R)²}|y−z|^{−e}dμdμ ≤ C_eR^{s−e}m(18R) *for* 0 ≤ e < σ;
(2.3) *for* 0 ≤ τ < 2, S_τ(R) := ∫_{|x|<R}|x|^{−τ}dμ: S_τ(R) ≤ C_tR^{t−τ} *for* R ≤ 1, τ < t < 2; S_τ(R) ≤ C_εR^{max{s−τ,0}+ε} *for* R ≥ 1, ε > 0;
(2.4) 𝒵 := Σ_{R=2^i, i∈ℤ}R^{−(A−2s)}m(18R) < ∞.
*Proof.* (2.1) is (F2) for p = 0. (2.2): e = 0 is clear (m(R)² ≤ R^sm(R)). For e > 0 and y ∈ B(0,R), ∫_{B(0,R)}|y−z|^{−e}dμ(z) ≤ C∫_0^{4R}r^{−e}μ(B(y,r))dr/r (write |v|^{−e} = e∫_{|v|}^∞r^{−e}dr/r; the part r > 2R is comparable with 2R < r < 4R). By Cauchy–Schwarz in r, with ∫_0^{8R}r^{2(σ−e)}dr/r = CR^{2(σ−e)} (here e < σ), and then in y, the left side is ≤ C(R^{−2(σ−s)}m(18R))^{1/2}(R^{2(σ−e)}m(R))^{1/2}. (2.3): sum over the shells |x| ~ 2^{−i}R; for R ≥ 1 split at |x| = 1. (2.4): for R ≤ 1 use m(18R) ≤ C_tR^t with A−2s < t < 2, possible because A−2s < 2; for R ≥ 1 use m(18R) ≤ CR^s and A−2s > s. ∎

**Proposition 3.** ∭MM(x_1,x_2,x_3)dμ³ < ∞ *(sum over all orders of the three points).*
*Proof.* Let |x_1| ≤ |x_2| ≤ |x_3| = R; we sum over dyadic values of R, or of ρ = |x_2|; replacing R by a comparable dyadic number changes the bounds by constants.
*(I) |x_2| ≥ R/8, |x_1| ≥ R/16.* The two shortest sides have a common vertex y; let r_1 = |y−u| ≤ r_2 = |y−v|, u, v the other points. With a_i = 2^{−iσ}μ(B(y,2^{i+1})), summation over r_1 ~ 2^i, r_2 ~ 2^j, i ≤ j, gives
 ∬(r_1r_2)^{−σ}(r_1/r_2)^ηdμ(u)dμ(v) ≤ CΣ_{i≤j}2^{−η(j−i)}a_ia_j ≤ C_ηΣ_ja_j² ≤ C∫_0^{8R}(r^{−σ}μ(B(y,r)))²dr/r (r_2 ≤ 2R).
Integrate over y and use (2.1): the part belonging to R is ≤ CR^{−b_0−2(σ−s)}m(18R) = CR^{−(A−2s)}m(18R). The sum is ≤ C𝒵.
*(II) |x_2| ≥ R/8, |x_1| < R/16.* By (2.2) with e = e_0 the part belonging to R is ≤ CR^{−A+τ+e_0}S_τ(R)·R^{s−e_0}m(18R) = CR^{−A+τ+s}S_τ(R)m(18R). For R ≤ 1 this is ≤ C_tR^{−A+s+2t}; the exponent is positive for t close to 2, because A < 2+2s < 4+s. For R ≥ 1 it is ≤ C_εR^{max{3s,2s+τ}−A+ε}, and 3s < A, τ < A−2s; so the exponent is negative for small ε. Both sums converge.
*(III) |x_2| = ρ < R/8.* Since θ > s, ∫_{|x_3|>8ρ}|x_3|^{−θ}dμ ≤ Cρ^{s−θ}. There remains ρ^{s−A}∬q dμdμ over |x_2| ~ ρ, |x_1| ≤ |x_2|. If |x_1| ≥ |x_2|/8, (2.2) gives ≤ Cρ^{s−A}·ρ^{e_0}ρ^{s−e_0}m(18ρ) = Cρ^{−(A−2s)}m(18ρ), as in (I). If |x_1| < |x_2|/8, we get ≤ ρ^{s−A+τ}S_τ(ρ)m(2ρ), as in (II). ∎

*Where the hypotheses enter:* D > s: large R in (I) and (II); D < (2+2s)/3 (A−2s < 2) and (F1): small R; τ < A−2s: large R in (II), and τ < 2: S_τ < ∞; e_0 < σ: near coincidences of two points in (II), (III); η > 0: near coincidences in (I); θ > s: far point in (III). The condition e_0 ≥ s is not used.

## 3. The integral of every single term vanishes

The origin is as in Section 2. MM is a symmetric function of the three points, so |G_2(x;y,z)|, |G_2(x;z,y)|, |Φ(x,y;z)|, |Φ(x,z;y)| ≤ C·MM, and by Proposition 3 all four functions are absolutely integrable with respect to μ³ := μ⊗μ⊗μ. (Points with a coordinate 0 or with two equal points form a μ³-null set, because μ has no atoms.)

**G_5.** Exchange the names of x and y: ∭Φ(x,y;z)dμ³ = ∭Φ(y,x;z)dμ³ = −∭Φ(x,y;z)dμ³. By absolute integrability this is allowed (Fubini), so ∭Φ(x,y;z)dμ³ = 0, and in the same way ∭Φ(x,z;y)dμ³ = 0.

**G_2.** *For μ⊗μ-almost every (y,z): J(y,z) := ∫Y(y,z)·[K(y−x)−K(z−x)]dμ(x) = 0. Hence ∭G_2dμ³ = 0.*
Here the two parts Y·K(y−x) and Y·K(z−x) need not be integrable separately, neither at x = y, x = z nor at infinity, and Y may be singular at y = z and unbounded; only the combination is controlled by MM. So one has to truncate.
*Proof.* By Fubini, J is defined by an absolutely convergent integral for μ⊗μ-almost every (y,z). Let N ≥ 1 and let g be a bounded Borel function with g(y,z) = 0 unless |y|, |z| ≤ N and |Y(y,z)| ≤ N. For 0 < δ ≤ 1 put
 I_δ = ∬g(y,z)Y(y,z)·[T_δ(y)−T_δ(z)]dμ(y)dμ(z).
*(i) I_δ → 0.* Ψ_1(y) = ∫gY dμ(z) and Ψ_2(z) = ∫gY dμ(y) are bounded functions with bounded support, and I_δ = ∫Ψ_1·T_δdμ−∫Ψ_2·T_δdμ → c·∫Ψ_1dμ−c·∫Ψ_2dμ = 0 by Lemma 1(c), because both integrals are ∬gY dμdμ.
*(ii) I_δ → ∬gJ dμdμ.* We have I_δ = ∭gY·[K_δ(y−x)−K_δ(z−x)]dμ(x)dμ(y)dμ(z), absolutely convergent for fixed δ (the bracket is bounded, and O(|x|^{−s−1}) at infinity, uniformly for |y|, |z| ≤ N). If |x−y| ≥ δ and |x−z| ≥ δ, the integrand is gG_2; this part tends to ∭gG_2dμ³ by dominated convergence with the majorant C‖g‖_∞MM. On the rest |K_δ| ≤ δ^{−s}, so for fixed (y,z)
 ∫_{|x−y|<δ or |x−z|<δ}|K_δ(y−x)−K_δ(z−x)|dμ(x) ≤ 2δ^{−s}{μ(B(y,δ))+μ(B(z,δ))} = 2θ(y,δ)+2θ(z,δ) ≤ 4.
By (F1) with t = s < 2 this tends to 0 for μ⊗μ-almost every (y,z). As |gY| ≤ N‖g‖_∞ has bounded support, the contribution of the rest to I_δ tends to 0 by dominated convergence.
From (i), (ii): ∬gJ dμdμ = 0. Take g = sgn(J)·1_{|y|,|z|≤N, |Y|≤N}: J = 0 almost everywhere on this set; let N → ∞. ∎

*Remark.* (F1) is used here a second time: if μ had positive upper s-density on a set of positive measure, the bound for the truncated part would only be of order 1, not o(1). With (F1) only the weak convergence of T_δ (Lemma 1) is needed, no principal values.

**Consequence.** ∭b(x;y,z)dμ³ = 0, and ∬|b(x;y,z)|dμ(y)dμ(z) < ∞ for μ-almost every x.

## 4. Positivity for μ, and the conclusion

**Lemma 4.** *Let x ≠ 0 with ∬|b(x;y,z)|dμ(y)dμ(z) < ∞. Then* (∫h(x,y)dμ(y))² ≤ ∬b(x;y,z)dμ(y)dμ(z).
*Proof.* Let κ ∈ C_c(ℝ³∖{0,x}), 0 ≤ κ ≤ 1, 4d_0 = dist(supp κ,{0,x}) > 0, 𝒦 = {dist(·,supp κ) ≤ d_0}, a compact set.
*(a) On the diagonal.* Let e′ = max{e_0,σ−η,0} < σ. *For y ≠ z in 𝒦: |b(x;y,z)| ≤ C_{𝒦,x}|y−z|^{−e′}.* The norms of x, y, z lie between two positive constants, and |x−y|, |x−z| ≥ d_0; so only |y−z| can be small. In the first region either all distances are ≥ min{d_0,|y−z|} with |y−z| = r_1, r_2 ≥ d_0, which gives (r_1r_2)^{−σ}(r_1/r_2)^η ≤ C|y−z|^{η−σ}, or r_1 ≥ d_0, and MM is bounded. In the two other regions the only factor that can be large is |x_2−x_3|^{−e_0}, |x_1−x_2|^{−e_0}, respectively.
*(b) Mollification.* Let ϖ_ε be a standard mollifier, ε < d_0, μ_κ = κμ, ρ_ε = μ_κ∗ϖ_ε ∈ C_c(ℝ³∖{0,x}), ρ_ε ≥ 0, supp ρ_ε ⊂ 𝒦. By hypothesis ∬k ρ_ε(y)ρ_ε(z)dydz ≥ 0, k(y,z) = b(x;y,z)−h(x,y)h(x,z). k is continuous for y ≠ z, and |k| ≤ C|y−z|^{−e′} on 𝒦². For δ > 0 let ω_δ(v) be continuous, 0 for |v| ≤ δ, 1 for |v| ≥ 2δ. Then ∬kω_δ(y−z)ρ_ερ_ε → ∬kω_δ(y−z)dμ_κdμ_κ (ε → 0), as ρ_εdy → μ_κ weakly. Since e′ < 3, (|·|^{−e′}1_{|·|≤2δ})∗ϖ_ε∗ϖ_ε(−·) ≤ C|·|^{−e′}1_{|·|≤2δ+2ε}; so
 ∬|k|(1−ω_δ(y−z))ρ_ερ_ε ≤ C∬_{|y−z|≤2δ+2ε}|y−z|^{−e′}dμ_κdμ_κ.
The energy ∬|y−z|^{−e′}dμdμ over bounded sets is finite by (2.2), because e′ < σ, and the diagonal is a null set; so this is small for small δ, ε. Hence ∬k dμ_κdμ_κ ≥ 0.
*(c)* Take κ = κ_j ↑ 1 on ℝ³∖{0,x}. On the right ∬bκ_jκ_jdμdμ → ∬b dμdμ by dominated convergence; on the left ∫h(x,y)κ_jdμ ↑ ∫h(x,y)dμ. ∎

**Theorem R is PROVED as stated.** Suppose μ ≠ 0. Choose the origin as in Section 2. By Section 3 and Lemma 4
 0 = ∭b(x;y,z)dμ³ = ∫[∬b(x;y,z)dμ(y)dμ(z)]dμ(x) ≥ ∫(∫h(x,y)dμ(y))²dμ(x).
As h > 0 and μ(ℝ³∖{0,x}) = μ(ℝ³) > 0, the inner integral is positive for every x ≠ 0; so the right side is > 0. This is a contradiction. Hence μ = 0. ∎

## 5. Remarks on the statement

1. *No correction is needed.* The borders of the regions (R/8, R/16, |x_2|/8) and the exponents fit together: a coincidence x_1 ≈ x_2 cannot occur in the second region (|x_1| < R/16 ≤ |x_2|/2), x_2 ≈ x_3 not in the third one (|x_2| < R/8), and x_1 ≈ x_2 not in its second part. Any other fixed ratios would do as well.
2. *Not used:* e_0 ≥ s (0 ≤ e_0 < σ is enough), and the positivity for functions ρ that change sign.
3. *Sharp places of the argument:* A−2s < 2 is needed exactly for the small scales at the origin (m(R) = o(R^t), t < 2 only), A−2s > s for the large ones (m(R) ≤ R^s). At τ = A−2s or e_0 = σ the estimates of (II), (III) fail.
4. (F1) is used three times: at the origin, for S_τ, and in the truncation of G_2. (F2) is used for (2.1), (2.2), also near the diagonal in Lemma 4.
5. The theorem is conditional: it does not say for which s a certificate (Y,Φ,h) exists. I did not examine that.
