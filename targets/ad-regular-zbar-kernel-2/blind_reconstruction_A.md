Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — AD-regular measures and the kernel K(z) = z̄/z² (ad-regular-zbar-kernel-2)

Protocol. From the target folder only `blind_statements_A.md` was read (md5 b208c6ef8d27370248403f9b9bc85c1d). No other file on this topic, no sheet and no git history was read; no hint was asked for or received. The proofs below were written before any literature search. Times are Pacific time, 22 December 2026. First version with all proofs: 03:18 PT. Literature: 03:22–03:26 PT. Final version: 03:54 PT. Changes since the first version: a badly written display in the proof of Lemma 6 and small clarifications in Lemmas 7, 9, 10 and Section 7.6; the wording correction for Corollary E with the proof for Huovinen's own sets; Sections 10 and 11. The argument of every proof is unchanged.

## 0. Verdicts

| Statement | Verdict | Main tool |
|---|---|---|
| Theorem A (concentric circles) | **VALID** (complete proof) | explicit field of one circle |
| Theorem B (conservation law; (a), (b), (c)) | **VALID** (complete proof) | invariance under C ↦ C + const, blow-up at Lebesgue points |
| Theorem C (blow-up theorem) | **VALID** (complete proof, modulo the cited theorem of David and Semmes BWGL ⇒ UR and the existence of David's cubes) | h is a covariance: h_Q = −(3/π²)Cov_Q(u,C); martingale identity; curvature positivity of K for flat triples; compactness |
| Theorem D (no piecewise C¹ limits) | **VALID** (complete proof) | (b) + blow-up at vertices |
| Corollary E | **VALID** (complete proof, from C and D); the name of the sets has to be corrected, see below | description of W(μ) |

**One correction, of wording only.** The sets described in Corollary E (perpendicular segments) are not the sets of Huovinen's paper (Proc. Amer. Math. Soc. 129 (2001)). There all segments are horizontal: each segment is doubled by a small vertical shift, then it is subdivided and every second piece is removed. The hypothesis on W(μ) holds for both constructions (Section 8), so the corollary is true for both. All other statements are correct as they stand.

Remarks:

- Theorem B(b) holds at ν-almost every point at which ν has a tangent line measure; so it holds for every rectifiable reflectionless ν, not only for arcs (Section 4).
- In Theorem D the constancy of h is used only to see that the pieces are straight segments of two perpendicular directions and that the density is constant. The vertices are excluded by (1) alone.
- If an AD-regular μ is not UR, W(μ) need not contain a measure that is not UR: the non-flat scales of μ may be very sparse (for the sets in Corollary E all elements of W(μ) are UR). So Theorem C cannot be reduced to the study of the limits alone. The proof below is an estimate for μ; the limits are used only in Lemma 10.

**Route for Theorem C.** Let u_r, C_r be the mollified fields of μ. For a cube Q let F_Q, c_Q be their means and h_Q = −(3/π²)Cov_Q(u_r,C_r). (1) |h_Q| ≤ C for every AD-regular μ, by the conservation law. (2) The decomposition of a covariance over the children gives E_Q[h_{Q′}] = h_Q + (3/π²)E_Q[(F_{Q′}−F_Q)(c_{Q′}−c_Q)]. The increments of F are square summable, because T_K is bounded. So Σ|Δh|² ≤ C(1+(Σ|Δc|²)^{1/2}). (3) Σ|Δc|² is the energy of the Cauchy transform, i.e. a curvature integral. The symmetrisation of K is ≥ the squared Menger curvature for flat triples. Hence Σ|Δc|² ≤ C(1+Y), where Y is the (normalised) number of non-flat cubes. (4) If all reflectionless ν ∈ W(μ) with constant h are lines, then by compactness every non-flat cube has an increment of F or h that is ≥ η in its neighbourhood. So Y ≤ C(1+(1+Y)^{1/2}), Y ≤ C, and μ is UR by the bilateral weak geometric lemma.

## 1. Fields

Notation: k(z) = 1/z, K(z) = z̄/z². Both are odd, |k(z)| = |K(z)| = 1/|z|, |∇k|, |∇K| ≤ C/|z|². B = B(x,r), λB = B(x,λr), ⨍ is a mean with respect to dA. C, c > 0 are constants that depend only on the AD-constant C₀ (in Section 7 also on the norm C₁ of T_K); their value may change. For an AD-regular ν with support E we have ν(B(z,r)) ≤ Cr for all z ∈ ℂ, r > 0, and |{z ∈ B(x,r) : dist(z,E) < t}| ≤ Crt for 0 < t ≤ r (cover E∩B(x,2r) by ≤ Cr/t discs of radius t).

As distributions ∂̄(1/z) = πδ₀. The function z̄/z is bounded, and its pointwise derivatives ∂̄(z̄/z) = 1/z and ∂(z̄/z) = −K are locally integrable; so they are also the distributional derivatives. Hence ∂̄K = −∂̄∂(z̄/z) = −∂(1/z).

**Lemma 1.** Let ν be AD-regular with support E, κ ∈ {k,K} and G(z) = ∫[κ(z−w)+1_{|w|>1}κ(w)]dν(w) (so G = C_ν or u_ν). The integral converges absolutely for z ∉ E, and G ∈ L^p_loc for p < ∞. For every disc B = B(x,r) let G(B) = ⨍_B G dA. Then
(a) ⨍_B|G−G(B)|^p dA ≤ A_p with A_p = A_p(C₀) (p < ∞);
(b) for every y ∈ B: G(B) = ∫_{ℂ∖2B}[κ(y−w)+1_{|w|>1}κ(w)]dν(w) + ∫_{2B}1_{|w|>1}κ(w)dν(w) + O(1);
(c) if B′ = B(x′,r′) ⊂ B, then |G(B)−G(B′)| ≤ C(1+log(r/r′));
(d) ∂̄C_ν = πν, ∂̄u_ν = −∂C_ν.
(a)–(c) hold also for G*φ_τ in place of G, if 0 < τ ≤ r (resp. τ ≤ r′) and φ_τ is a mollifier supported in B(0,τ).

*Proof.* For |w| > 2|z|, |κ(z−w)+κ(w)| = |κ(w)−κ(w−z)| ≤ C|z|/|w|²; this gives the convergence at infinity. For z, y ∈ B, ∫_{ℂ∖2B}|κ(z−w)−κ(y−w)|dν(w) ≤ Cr∫_{ℂ∖2B}|x−w|^{−2}dν(w) ≤ C. For z ∈ B, ∫_{2B}|z−w|^{−1}dν(w) ≤ CΣ_{j≥−2}{1 : B(z,2^{−j}r)∩E ≠ ∅} ≤ C(1+log⁺(r/dist(z,E))), and the L^p mean of the right side over B is ≤ A_p by the area estimate. This proves (a) and (b). (c) follows from (b) for a point y ∈ B′. (d) follows from the formulas for ∂̄k and ∂̄K and Fubini's theorem. For the mollified functions replace B by 2B. ∎

**The two brackets.** For functions u, C ∈ L³_loc with ∂̄u = −∂C put

  Λ₁(u,C) = ∂̄(uC)+½∂(C²), Λ₂(u,C) = ∂̄(uC²)+⅓∂(C³).

For a constant a: Λ₁(u,C−a) = Λ₁(u,C) − a(∂̄u+∂C) = Λ₁(u,C), and Λ₂(u,C−a) = Λ₂(u,C) − 2aΛ₁(u,C) + a²(∂̄u+∂C) = Λ₂(u,C) − 2aΛ₁(u,C). If u, C are smooth and ∂̄C = πm, the product rule gives

(1.1) Λ₁(u,C) = πum, Λ₂(u,C) = 2πuCm.

Reflectionless means Λ₁(u_ν−λ,C_ν) = 0; λ is unique because Λ₁(u−b,C)−Λ₁(u,C) = −bπν.

**Lemma 2.** Let ν be reflectionless, x ∈ E, 0 < r (≤ diam E), B = B(x,r). Then |⨍_B u dA| ≤ C(C₀). Hence ‖u‖_{L^p(B)} ≤ C_pr^{2/p}.

*Proof.* Let ū = ⨍_Bu, a = C_ν(B), and φ ∈ C_c^∞(B), 0 ≤ φ ≤ 1, φ = 1 on ½B, |∇φ| ≤ C/r. By Λ₁(u,C−a) = 0, 0 = ∫u(C−a)∂̄φ+½∫(C−a)²∂φ. Since ∫(C−a)∂̄φ = −π∫φdν, we get π|ū|∫φdν ≤ ∫|u−ū||C−a||∂̄φ|+½∫|C−a|²|∂φ| ≤ Cr by Lemma 1(a). And ∫φdν ≥ ν(½B) ≥ cr. ∎

**Lemma 3 (scaling and limits).** (a) If ν is AD-regular, x ∈ ℂ, s > 0, then ν_{x,s} is AD-regular with the same constant, C_{ν_{x,s}}(z) = C_ν(x+sz)+const, u_{ν_{x,s}}(z) = u_ν(x+sz)+const. If ν is reflectionless with (2) for a function h, then so is ν_{x,s}, with u(x+s·) and h(x+s·).
(b) Let ν_n be AD-regular with constant C₀, 0 ∈ supp ν_n, diam supp ν_n → ∞. A subsequence converges weakly to a measure ν ≠ 0. ν is AD-regular with constant C₀ and unbounded support, 0 ∈ supp ν, and the supports converge locally in the Hausdorff sense. Let G_n be the field (κ = k or K) of ν_n, or its convolution with φ_{τ_n}, τ_n → 0, and let b_n be constants such that ⨍_{B(0,1)}(G_n−b_n) is bounded. Then for a further subsequence G_n−b_n → G−b in L^p_loc for all p < ∞, where G is the field of ν and b a constant.
(c) If in (b) the ν_n are reflectionless with u_n, then u_n → u in L^p_loc for a subsequence, and ν is reflectionless with this u. If Λ₂(u_n,C_{ν_n}) = −(2π³/3)h_nν_n with |h_n| ≤ C, then h_nν_n converges weakly (for the subsequence) to hν, Λ₂(u,C_ν) = −(2π³/3)hν.

*Proof.* (a) Substitute w = x+sw′; the kernels are homogeneous of degree −1 and ν_{x,s} = s^{−1}(image of ν). Both sides of (1), (2) get the factor s. (b) ν_n(B(0,R)) ≤ CR gives a weakly convergent subsequence. For x ∈ supp ν there are x_n ∈ supp ν_n, x_n → x, and the inequalities for ν_n(B(x_n,r)) pass to the limit (use slightly smaller and larger discs). If y_n ∈ supp ν_n, y_n → y, then ν(B(y,2ε)) ≥ limsup ν_n(B(y_n,ε)) ≥ ε/C₀, so y ∈ supp ν; this gives the Hausdorff convergence. For the fields, replace 1_{|w|>1} by a smooth cutoff; this changes G_n by bounded constants. Write κ = κ^ε+(κ−κ^ε), where κ^ε is smooth and κ^ε = κ for |z| ≥ ε, |κ^ε| ≤ C/|z|. The part with κ^ε converges locally uniformly, since the tails ∫_{|w|>R}|κ(z−w)+κ(w)|dν_n ≤ C|z|/R are uniformly small. The other part is bounded by C∫_{|z−w|<ε}|z−w|^{−1}dν_n(w) ≤ C(1+log⁺(ε/dist(z,E_n)))1_{dist(z,E_n)<ε}, whose L^p(B(0,R))-norm is ≤ C(R,p)ε^{1/p}. Mollification with τ_n → 0 does not change the limit. (c) By Lemma 2 the means of u_n over B(0,1) are bounded, so (b) applies, and products converge in L¹_loc. ∎

By (b), every element of W(μ) is AD-regular with constant C₀, has unbounded support, and 0 is in its support.

**Lemma 4 (lines).** Let L = e^{iα}ℝ, θ₀ > 0, ν⁰ = θ₀H¹|_L. On the side e^{iα}{Im z > 0} (upper sign) and on the other side (lower sign),

  C_{ν⁰} = ∓πiθ₀e^{−iα}+const, u_{ν⁰} = ∓πiθ₀e^{−3iα}+const.

ν⁰ is reflectionless with u = ∓πiθ₀e^{−3iα} (no additional constant), and it has the constant h = θ₀²e^{−4iα}.

*Proof.* Let n = ie^{iα} (normal), δ_L = H¹|_L. For a function f that is equal to constants f_± on the two sides, ∂̄f = ½n(f₊−f₋)δ_L and ∂f = ½n̄(f₊−f₋)δ_L. For g = ∓πiθ₀e^{−iα}, v = ∓πiθ₀e^{−3iα} this gives ∂̄g = πθ₀δ_L = πν⁰, ∂g = −πθ₀e^{−2iα}δ_L, ∂̄v = πθ₀e^{−2iα}δ_L = −∂g. So C_{ν⁰}−g is entire, and then also u_{ν⁰}−v is entire. By Lemma 1(a) their mean oscillation on every disc is ≤ C, so their derivatives vanish (Cauchy's estimate on B(z,R), R → ∞), and they are constant. Let C = g and u = v+b. The functions vg = −π²θ₀²e^{−4iα} and g² = −π²θ₀²e^{−2iα} are constant. So Λ₁(v+b,g) = b∂̄g = bπν⁰, and reflectionless means b = 0. Finally Λ₂(v,g) = g²∂̄v+⅓g²∂g = ⅔g²∂̄v = −⅔π³θ₀³e^{−4iα}δ_L = −(2π³/3)θ₀²e^{−4iα}ν⁰. ∎

**Lemma 5 (regular points).** Let ν be reflectionless, x ∈ supp ν, and suppose that ν_{x,s} → θ₀H¹|_{e^{iα}ℝ} weakly as s → 0. Then lim_{s→0}⨍_{B(x,s)}u dA = 0. If (2) holds with h ∈ L^∞(ν) and x is a Lebesgue point of h with respect to ν, then h(x) = θ₀²e^{−4iα}.

*Proof.* Every sequence s_n → 0 has a subsequence as in Lemma 3(c) for ν_{x,s_n}. The limit is reflectionless with u^{lim} = lim u(x+s_n·), so u^{lim} = ∓πiθ₀e^{−3iα} by Lemma 4, and ⨍_{B(0,1)}u^{lim} = 0. At a Lebesgue point, h(x+s_n·)ν_{x,s_n} → h(x)θ₀H¹|_L weakly; compare with Lemma 4. ∎

## 2. Theorem A

**One circle.** Let σ be the uniform measure of mass 1 on |w| = r. For |z| > r, K(z−w) = (z̄−w̄)z^{−2}Σ_{n≥0}(n+1)(w/z)^n; the mean of w^n is 0 for n ≥ 1, the mean of w̄w^n is r² for n = 1 and 0 otherwise. So

(2.1) ∫K(z−w)dσ(w) = z̄/z² − 2r²/z³ = (|z|²−2r²)/z³ for |z| > r.

For |z| < r, K(z−w) = (z̄−w̄)w^{−2}Σ(n+1)(z/w)^n, and all means are 0; the integral is 0. For |z| = |w| = r, z̄−w̄ = r²(1/z−1/w), so

(2.2) K(z−w) = −r²/(zw(z−w)).

With w = ze^{iθ}: K(z−w) = −(r²/z³)·1/(e^{iθ}(1−e^{iθ})) = −(r²/z³)(e^{−iθ}+½+(i/2)cot(θ/2)). The set |z−w| > ε is symmetric in θ, so the principal value exists and is

(2.3) p.v.∫K(z−w)dσ(w) = −r²/(2z³) for |z| = r.

**The criterion.** Let |z| = r_i. The other circles have a positive distance from z, and Σm_j < ∞; so the sum over j ≠ i converges absolutely, and (2.1)–(2.3) give

  p.v.(K*μ)(z) = z^{−3}[Σ_{j>i}m_j(r_i²−2r_j²) − ½m_ir_i²].

This is 0 on every circle if and only if ½m_ir_i² = Σ_{j>i}m_j(r_i²−2r_j²) for all i. (The hypothesis r_{i+1} ≤ qr_i is not needed for this.)

**μ_*.** Here r_i = x^i, m_i = 2πx^i. The condition is ½ = Σ_{n≥1}(x^n−2x^{3n}) = x/(1−x)−2x³/(1−x³). Multiplying by 2(1−x³): 2x+2x²+2x³−4x³ = 1−x³, i.e. x³−2x²−2x+1 = 0, i.e. (x+1)(x²−3x+1) = 0. x = (3−√5)/2 is a root of x²−3x+1. So the principal value is 0 at every point of every circle, i.e. μ_*-almost everywhere.

*AD-regularity.* The support is the union of the circles and {0}, with diameter 2. Let |z| = x^i. If s ≤ x^i, then B(z,s) meets no circle outside |w| = x^i (x^{i−1}−x^i = 1.618…x^i > s), it contains an arc of length between cs and Cs of |w| = x^i, and it meets the inner circles (total length < 2πx^i·0.62) only if s > x^i−x^{i+1} = 0.618…x^i. If x^i < s ≤ 2, then B(z,s) ⊂ B(0,2s), so μ_*(B(z,s)) ≤ Σ_{x^j<2s}2πx^j ≤ Cs; and B(z,s) contains an arc of length ≥ cx^i if s ≤ 2x^i, and the disc B(0,s/2), which contains a circle of radius ≥ xs/2, if s ≥ 2x^i. For z = 0 the claim is clear.

*L²-boundedness.* Let σ_i = H¹ on |w| = x^i, and let T^{ij}_ε be the truncated operator from L²(σ_j) to L²(σ_i). For i = j, (2.2) gives |T^{ii}_εf(z)| = |∫_{|z−w|>ε}(z−w)^{−1}(r/w)f(w)dH¹(w)|, r = x^i. Truncated Cauchy integrals on a circle are uniformly bounded on L² (Hilbert transform), with a bound that does not depend on the radius. For i ≠ j, |z−w| ≥ (1−x)max(x^i,x^j), so the Hilbert–Schmidt norm of T^{ij}_ε is ≤ 2π(x^ix^j)^{1/2}/((1−x)max(x^i,x^j)) ≤ Cx^{|i−j|/2}. By Schur's lemma the matrix (x^{|i−j|/2}) is bounded on ℓ². So T_K is bounded on L²(μ_*). **Theorem A is valid.** ∎

(μ_* is UR: its support together with the segment [0,1] is an AD-regular continuum. For Theorem C this is no contradiction.)

## 3. Theorem B (a)

Let ν be reflectionless, E = supp ν, Λ = Λ₂(u,C_ν). Off E, C_ν is holomorphic, u is smooth and ∂̄u = −∂C_ν; so Λ = 0 off E. Let x ∈ E, B = B(x,r), φ ∈ C_c^∞(B), a = C_ν(B). By Λ₂(u,C) = Λ₂(u,C−a), Hölder's inequality, Lemma 1(a) and Lemma 2,

(3.1) |⟨Λ,φ⟩| ≤ ∫|u||C−a|²|∂̄φ|+⅓∫|C−a|³|∂φ| ≤ Cr²‖∇φ‖_∞.

Now let φ ∈ C_c^∞(ℂ) and 0 < ε < 1. Let {x_j} be a maximal ε-separated subset of E∩{dist(·,supp φ) ≤ ε}, and let χ_j ∈ C_c^∞(B(x_j,2ε)), |∇χ_j| ≤ C/ε, 0 ≤ χ_j ≤ 1, Σχ_j = 1 in a neighbourhood of E∩supp φ. Then ⟨Λ,φ⟩ = Σ_j⟨Λ,φχ_j⟩, and by (3.1)

  |⟨Λ,φχ_j⟩| ≤ Cε²(ε^{−1}sup_{B(x_j,2ε)}|φ|+‖∇φ‖_∞) ≤ C∫_{B(x_j,ε/2)}(|φ|+Cε‖∇φ‖_∞)dν,

because ν(B(x_j,ε/2)) ≥ cε. The discs B(x_j,ε/2) are disjoint. Summing and letting ε → 0 we get |⟨Λ,φ⟩| ≤ C∫|φ|dν. So Λ extends to a bounded functional on L¹(ν): Λ = gν with ‖g‖_∞ ≤ C(C₀). Put h = −(3/(2π³))g. ∎

## 4. Theorem B (b), (c)

**(b)** Let supp ν∩U = Γ be a C¹ arc. For x ∈ Γ and small r both ν(B(x,r)) and H¹(Γ∩B(x,r)) are comparable to r, locally uniformly. So ν = θH¹|_Γ in U with θ bounded above and below on compact parts of Γ (differentiation of measures). At H¹-almost every x ∈ Γ, x is a Lebesgue point of θ (for H¹|_Γ) and of h (for ν). Since Γ is C¹, ν_{x,s} → θ(x)H¹|_{e^{iα(x)}ℝ} at such x. Lemma 5 gives h(x) = θ(x)²e^{−4iα(x)}. ∎

The same proof works for every ν = θH¹|_F with a rectifiable set F, because then ν has a tangent line measure at ν-almost every point. In particular it works for a locally finite union of C¹ arcs, whatever the intersections of the arcs are.

**(c)** Let S = {0 ≤ Re z < 1} and let 𝔪 = ν|_S, of mass D > 0. We have Σ_n1/(ζ−n) = π cot πζ (symmetric summation), Σ_n(ζ−n)^{−2} = π²/sin²πζ, and K(ζ) = 1/ζ − 2i(Im ζ)/ζ². So

  C_ν(z) = π∫cot π(z−w)d𝔪(w)+const, u_ν(z) = π∫cot π(z−w)d𝔪(w) − 2iπ²∫Im(z−w)/sin²π(z−w)d𝔪(w)+const.

Both functions have the period 1. As Im z → ±∞, cot πz → ∓i and the second integral tends to 0 exponentially. So C_ν → C_± and u → u_± uniformly, C₊−C₋ = u₊−u₋ = −2πiD =: j. For a function f of period 1 and f ∈ L¹_loc with limits f_± and η(y) = 1 for |y| ≤ R, η = 0 for |y| ≥ R+1, test ∂̄f with ψ(Re z)η(Im z), where ψ ∈ C_c^∞(ℝ), Σ_nψ(·+n) = 1. As Σψ(·+n) = 1, the terms with ψ′ cancel, and for R → ∞

  ⟨∂̄f,ψη⟩ → (i/2)(f₊−f₋), ⟨∂f,ψη⟩ → −(i/2)(f₊−f₋).

Let C_m = (C₊+C₋)/2, u_m = (u₊+u₋)/2. From (1): 0 = (uC)₊−(uC)₋−½(C₊²−C₋²) = u_mj+C_mj−C_mj = u_mj; so u_m = 0. From (2), with ∫_S h dν = I and u_± = ±j/2:

  −(2π³/3)I = (i/2)[(uC²)₊−(uC²)₋−⅓(C₊³−C₋³)] = (i/2)[(j/2)(C₊²+C₋²)−(j/3)(C₊²+C₊C₋+C₋²)] = (i/2)(j/6)(C₊−C₋)² = ij³/12 = −(2π³/3)D³,

since j³ = (−2πiD)³ = 8π³iD³. So I = D³. If ν = θH¹ on a locally finite union of C¹ arcs, then h = θ²e^{−4iα} ν-almost everywhere by (b), so the mean of θ²e^{−4iα} over a period is D³/D = D², and D³ ≤ ∫_Sθ²dν ≤ (ess sup θ)²D. **Theorem B is valid.** ∎

## 5. Reflectionless measures on a line

**Lemma 6.** Let ν be AD-regular with unbounded support, reflectionless, and supp ν ⊂ L for a line L. Then ν = DH¹|_L for a constant D > 0.

*Proof.* By rotation and translation (K(e^{iβ}z) = e^{−3iβ}K(z)) let L = ℝ. Then ν = θ(t)dt with θ ∈ L^∞, θ ≥ 0. For z ∉ ℝ, K(z−t) = 1/(z−t)−2iy/(z−t)², y = Im z; so u_ν = C_ν+2iyC_ν′ and u = C+2iyC′−λ with C = C_ν. Here |yC′| ≤ ∫|y|θ(t)|z−t|^{−2}dt ≤ C, and yC′(t+iy) → 0 for almost every t as y → 0 (Lebesgue points; the kernel y/(z−t)² has integral 0 and is dominated by the Poisson kernel). The boundary functions C(·±iε) converge in L^p_loc(ℝ), p < ∞, to C_± = f∓πiθ, where f is real (principal value).
Let φ ∈ C_c^∞(ℂ). Off ℝ, Λ₁(u,C) = 0 pointwise, so there uC∂̄φ+½C²∂φ = ∂̄(uCφ)+½∂(C²φ). For a function G with compact support, ∫_{y>ε}∂̄G dA = −(i/2)∫_ℝG(t+iε)dt and ∫_{y>ε}∂G dA = (i/2)∫_ℝG(t+iε)dt, and in {y < −ε} the signs are opposite. Hence, with u = C−λ+2iyC′ and ε → 0,

  0 = ⟨Λ₁(u,C),φ⟩ = −lim∫_{|y|>ε}(uC∂̄φ+½C²∂φ)dA = (i/2)∫_ℝφ{(½C₊²−λC₊)−(½C₋²−λC₋)}dt = (i/2)∫_ℝφ(C₊−C₋)(f−λ)dt = π∫_ℝφθ(f−λ)dt.

So θ(f−λ) = 0 almost everywhere; in particular λ is real, because θ > 0 on a set of positive measure. Consider g = (C−λ)² in the upper half-plane ℍ. Its boundary values (f−λ)²−π²θ²−2πiθ(f−λ) are real almost everywhere, and g(·+iε) converges to them in L¹_loc. So w = Im g is harmonic in ℍ, and w(·+iε) → 0 in L¹_loc(ℝ); by the interior estimate |∇w(t+iε)| ≤ Cε^{−1}⨍_{B(t+iε,ε/2)}|w| the odd reflection of w is harmonic in ℂ. By Lemma 1, ⨍_{B(0,R)∩ℍ}|g| ≤ C(1+log R)² for large R. So the reflected function is constant, hence w = 0. Then g is a real holomorphic function on ℍ, so it is constant, and C is constant on ℍ. Hence C₊ = f−πiθ is constant, θ = D almost everywhere, and D > 0. ∎

## 6. Theorem D

Let ν, h₀, X be as in Theorem D, E = supp ν. By (b), θ² = |h₀| and e^{−4iα} = h₀/|h₀| almost everywhere on E∖X; note h₀ ≠ 0 since θ > 0. So θ = D := |h₀|^{1/2} almost everywhere. α is continuous on arcs, so e^{−4iα} = h₀/D² everywhere on E∖X. Hence α ∈ α₀+(π/2)ℤ, and α is constant on every arc. After a rotation (which multiplies h by a constant of modulus 1) let α₀ = 0. So every point of E∖X has a neighbourhood in which E is a horizontal or vertical segment.

**Vertices.** (i) *A cone.* Let Ω ⊂ {1,i,−1,−i} be non-empty and ν^Ω = DΣ_{ω∈Ω}H¹|_{ωℝ₊}. Claim: if ν^Ω is reflectionless, then Ω = {1,−1} or Ω = {i,−i}. By Lemma 5, u*(z) := lim_{s→0}⨍_{B(z,s)}u_{ν^Ω}dA is equal to the same number λ at all points z ≠ 0 of the half-lines. For t > 1 the substitution w = tw′ gives u_{ν^Ω}(tz)−u_{ν^Ω}(z) = ∫_{1/t<|w|≤1}K(w)dν^Ω(w) = D(log t)Σ_{ω∈Ω}ω^{−3}, since K(ωρ) = ω^{−3}/ρ. For z ∈ Ω this must be 0 for all t. As ω^{−3} = ω for ω⁴ = 1, Σ_{ω∈Ω}ω = 0; so Ω is {1,−1}, {i,−i} or {1,i,−1,−i}. In the last case ν^Ω is the sum of D H¹ on ℝ and on iℝ. By Lemma 4 (α = 0 and α = π/2) u_{ν^Ω} is, up to a constant, ∓πiD (above/below ℝ) plus ±πD for Re z < 0 / Re z > 0. So u* = const−πD at z = 1 and u* = const+πD at z = −1, a contradiction.
(ii) *Local structure of E.* A component of E∖X is a segment (possibly infinite). No point e ∈ E∖X is an endpoint of such a segment, because then ν_{e,s} would converge to a cone with one half-line, which is reflectionless by Lemma 3; this contradicts (i). So the components of E∖X are open segments, half-lines or lines whose endpoints lie in X. Consider those that meet B(0,R). There are finitely many with both endpoints in B(0,2R), because X∩B(0,2R) is finite and two points are the endpoints of at most one segment. The others contain disjoint segments of length ≥ R in B(0,3R), and ν(B(0,3R)) ≤ CR, so there are at most C of them. So E is a locally finite union of segments, half-lines and lines with endpoints in X.
(iii) *Points of X.* Let e ∈ X∩E. e is not isolated in E. So near e the set E consists of finitely many segments from e, in different directions from {1,i,−1,−i}, and ν_{e,s} → ν^Ω. By Lemma 3 ν^Ω is reflectionless, and by (i) there are exactly two segments, in opposite directions.
So E is locally a segment at each of its points; therefore every component of E is a full line, horizontal or vertical. Two perpendicular lines would meet in a point where E is not a segment. So E is a union of parallel lines L₁,…,L_m, and m is finite because ν(B(z,R)) ≤ CR for all R. Say all are horizontal. By Lemma 4 and Lemma 5, λ = u*(z) = const−πiD(number of lines below z − number of lines above z) for z ∈ L_j. For the top line and the bottom line the bracket is m−1 and −(m−1). So m = 1. Hence ν = DH¹|_L, and h₀ = D²e^{−4iα} by Lemma 4. **Theorem D is valid.** ∎

## 7. Theorem C

Let μ be AD-regular, E = supp μ, and let T_K be bounded on L²(μ). We assume

(H) every reflectionless ν ∈ W(μ) with constant h is supported by a line,

and prove that μ is UR. This is Theorem C in the second formulation, and the first one is its contrapositive. By Lemma 6, (H) means that these ν are of the form DH¹|_L.

### 7.1 Cubes and mollified fields

*David's cubes* (G. David; M. Christ; see David–Semmes, *Analysis of and on uniformly rectifiable sets*, 1993). There are C₂ ≥ 1, γ ∈ (0,1) depending on C₀, and for every integer k with 2^{−k} ≤ diam E a partition 𝒟_k of E into Borel sets such that, with ℓ(Q) = 2^{−k} for Q ∈ 𝒟_k: (D1) cubes of different generations are nested or disjoint; (D2) C₂^{−1}ℓ(Q) ≤ μ(Q) ≤ C₂ℓ(Q), diam Q ≤ C₂ℓ(Q); (D3) μ{y ∈ Q : dist(y,E∖Q) ≤ tℓ(Q)} ≤ C₂t^γℓ(Q) for 0 < t ≤ 1. Let x_Q ∈ Q and B_Q = B(x_Q,4C₂ℓ(Q)).

Let φ ∈ C_c^∞(B(0,1)) be radial, φ ≥ 0, ∫φ = 1, φ_r(z) = r^{−2}φ(z/r). For r > 0 let C_r = C_μ*φ_r, u_r = u_μ*φ_r, μ_r = μ*φ_r. These are smooth functions, ∂̄C_r = πμ_r, ∂̄u_r = −∂C_r. For Q ∈ 𝒟 with ℓ(Q) ≥ r and a function g put

  E_Q[g] = μ(Q)^{−1}∫_Q∫g(y+rv)φ(v)dA(v)dμ(y).

These are the conditional expectations of the function (y,v) ↦ g(y+rv) on E×B(0,1) with the measure μ×φdA. In particular E_Q = Σ_{Q′}(μ(Q′)/μ(Q))E_{Q′} for the children Q′ of Q. Let

  F_Q = E_Q[u_r], c_Q = E_Q[C_r], h_Q = −(3/π²)E_Q[(u_r−F_Q)(C_r−c_Q)].

(For μ = DH¹ on a line of direction α one finds h_Q = D²e^{−4iα}, because C_r and u_r are then −πiDe^{−iα}m and −πiDe^{−3iα}m with a function m that is uniformly distributed on [−1,1].)

**Lemma 7.** Let ℓ(Q) ≥ r, let ψ be a Lipschitz function and M_ψ = sup_{B_Q}|ψ|+ℓ(Q)Lip(ψ). With constants C independent of r:
(a) |c_Q−C_μ(B_Q)| ≤ C, |F_Q−u_μ(B_Q)| ≤ C (means over B_Q);
(b) |E_Q[ψ(C_r−c_Q)]|+|E_Q[ψ(u_r−F_Q)]|+|E_Q[ψ(u_r−F_Q)(C_r−c_Q)]| ≤ CM_ψ; in particular |h_Q| ≤ C;
(c) |F_R−F_Q|+|c_R−c_Q| ≤ C(1+log(ℓ(Q)/ℓ(R))) for R ⊂ Q, and ≤ C(A) if ℓ(R) = ℓ(Q), dist(R,Q) ≤ Aℓ(Q);
(d) E_Q|u_r−F_Q|² ≤ C.

*Proof.* Let c̃ = C_μ(B_Q), F̃ = u_μ(B_Q), ℓ = ℓ(Q). We prove (b) first with c̃, F̃ in place of c_Q, F_Q; then ψ = 1 gives (a), and (a) gives (b).
Let d(y) = dist(y,E∖Q) for y ∈ Q (d = ∞ if Q = E). By Lemma 1, |C_r−c̃|+|u_r−F̃| ≤ C(1+log(ℓ/r)) on the r-neighbourhood of Q. If ℓ ≤ 20r, this is ≤ C and there is nothing to prove; let ℓ > 20r. By (D3) the set Q_∂ = {y ∈ Q : d(y) ≤ 20r} has measure ≤ C(r/ℓ)^γℓ. So its contribution to the integrals over Q is ≤ CM_ψ(1+log(ℓ/r))²(r/ℓ)^γℓ ≤ CM_ψμ(Q).
For y ∈ Q∖Q_∂ let ρ(y) = min(d(y),ℓ)/20 ≥ r. By the covering lemma choose y_i ∈ Q∖Q_∂, ρ_i = ρ(y_i), such that the discs B(y_i,ρ_i/5) are disjoint and the discs B(y_i,ρ_i) cover Q∖Q_∂. As ρ is Lipschitz with constant 1/20, the discs B_i = B(y_i,4ρ_i) have bounded overlap, and B_i∩E ⊂ Q. Let χ_i ∈ C_c^∞(B(y_i,2ρ_i)), 0 ≤ χ_i ≤ 1, |∇χ_i| ≤ C/ρ_i, Σχ_i ≤ 1 on Q, Σχ_i = 1 on Q∖Q_∂. It remains to estimate the integrals with the weights χ_i(y).
Let c_i, F_i be the means of C_μ, u_μ over B_i, and let ψ_i = χ_iψ; ‖∇ψ_i‖_∞ ≤ CM_ψ/ρ_i. By (1.1) and partial integration

  2π∫ψ_i(u_r−F_i)(C_r−c_i)μ_rdA = −∫(u_r−F_i)(C_r−c_i)²∂̄ψ_i − ⅓∫(C_r−c_i)³∂ψ_i,
  2π∫ψ_i(C_r−c_i)μ_rdA = −∫(C_r−c_i)²∂̄ψ_i,
  π∫ψ_i(u_r−F_i)μ_rdA = −∫(u_r−F_i)(C_r−c_i)∂̄ψ_i − ½∫(C_r−c_i)²∂ψ_i.

By Lemma 1(a) all these integrals are ≤ CM_ψρ_i in modulus. By Lemma 1(c), |c_i−c̃|+|F_i−F̃| ≤ C(1+log(ℓ/ρ_i)). Expanding (u_r−F̃)(C_r−c̃) around F_i, c_i we obtain

  |∫ψ_i(u_r−F̃)(C_r−c̃)μ_rdA| ≤ CM_ψρ_i(1+log(ℓ/ρ_i))²,

and similar bounds for the other two integrals. The integral ∫ψ_i(z)g(z)μ_r(z)dA(z) = ∫∫ψ_i(y+rv)g(y+rv)φ(v)dA(v)dμ(y) differs from the one with χ_i(y)ψ(y+rv) by at most C(r/ρ_i)(1+log(ρ_i/r))²M_ψρ_i ≤ CM_ψρ_i, if we expand around F_i, c_i first (|C_r−c_i|+|u_r−F_i| ≤ C(1+log⁺(ρ_i/r)) on B(y_i,3ρ_i)). Finally Σ_iρ_i(1+log(ℓ/ρ_i))² ≤ CΣ_{n≥0}(1+n)²μ{y ∈ Q : d(y) ≤ C2^{−n}ℓ} ≤ CΣ_n(1+n)²2^{−nγ}ℓ ≤ Cμ(Q). This proves (b).
(c) follows from (a) and Lemma 1(c) (compare both discs with a common larger disc). (d) For |v| ≤ 1, |(K*φ_r)(ζ+rv)−K(ζ)1_{|ζ|>4r}| ≤ Cr/(|ζ|+r)². So for y ∈ Q, u_r(y+rv) = ∫_{2B_Q,|y−w|>4r}K(y−w)dμ(w)+(a term with oscillation ≤ C on Q). The L²(μ)-norm of the integral is ≤ C₁μ(2B_Q)^{1/2}. ∎

### 7.2 The martingale identity

Let P ∈ 𝒟, J ≥ 1, 2^{−J}ℓ(P) ≥ r. For y ∈ P and 0 ≤ j ≤ J let Q_j(y) ∋ y be the cube with ℓ = 2^{−j}ℓ(P), and F_j = F_{Q_j(y)}, c_j, h_j in the same way. (F_j) and (c_j) are martingales, so

(7.1) E_PΣ_{j<J}|F_{j+1}−F_j|² ≤ E_P|u_r−F_P|² ≤ C, E_PΣ_{j<J}|c_{j+1}−c_j|² = E_P|c_J−c_P|² =: V_J(P).

For a cube Q with children Q′ the covariance decomposes: Cov_Q = E_Q[Cov_{Q′}]+E_Q[(F_{Q′}−F_Q)(c_{Q′}−c_Q)]. Therefore

(7.2) E_Q[h_{Q′}] = h_Q+(3/π²)E_Q[(F_{Q′}−F_Q)(c_{Q′}−c_Q)].

As |h| ≤ C, E_Q|h_{Q′}−h_Q|² = E_Q|h_{Q′}|²−|h_Q|²−2Re(h̄_QE_Q[h_{Q′}−h_Q]) ≤ E_Q|h_{Q′}|²−|h_Q|²+CE_Q[|F_{Q′}−F_Q||c_{Q′}−c_Q|]. Summing over the generations and using (7.1) and the Cauchy–Schwarz inequality,

(7.3) E_PΣ_{j<J}|h_{j+1}−h_j|² ≤ C(1+V_J(P)^{1/2}).

### 7.3 The energy of the Cauchy transform

For distinct points x, y, w let a = x−y, b = y−w, f = w−x. For an odd kernel κ, the sum of κ(x₁−x₂)·conj κ(x₁−x₃) over the six orders of the points is

  S_κ = −2Re[κ(a)κ̄(b)+κ(b)κ̄(f)+κ(f)κ̄(a)] = |κ(a)|²+|κ(b)|²+|κ(f)|²−|κ(a)+κ(b)+κ(f)|².

For κ = 1/z this is c(x,y,w)², the square of the Menger curvature (Melnikov). Let 𝓛 be the longest side.

**Lemma 8.** (a) |S_K|+S_{1/z} ≤ C/𝓛². (b) If the angle between the lines through the shortest and through the longest side is ≤ arctan ¼, then S_K ≥ S_{1/z}.

*Proof.* Both expressions are invariant under rotations and homogeneous of degree −2. So let f = −1, a+b = 1, |a| ≤ |b| ≤ 1; a = p+it. |b| ≤ 1 and |a| ≤ |b| give 0 ≤ p ≤ ½. Let q = ab = a−a², X = Re q = p(1−p)+t², e = 1−2p; Im q = te, e² = 1−4X+4t². Since 1/a+1/b−1 = (1−q)/q and |a|²+|b|² = 1−2p(1−p)+2t²,

  S_{1/z} = (|a|²+|b|²+|q|²−|1−q|²)/|q|² = (|a|²+|b|²−1+2X)/|q|² = 4t²/|q|².

Since ā = a−2it, b̄ = b+2it: K(a)+K(b)−1 = (āb²+b̄a²−q²)/q² = (1−q)/q+2it(a−b)/q². Put d = a−b = −e+2it. Then

  S_K = S_{1/z}−4t²|d|²/|q|⁴+(4t/|q|⁴)Im[d(q̄−q̄²)],

and Im[d(q̄−q̄²)] = t[e²(1−2X)+2X−2X²+2t²e²]. With |q|² = X²+t²e² and |d|² = e²+4t² this gives

(7.4) S_K = (4t²/|q|⁴)(7X²−20Xt²−t²+12t⁴).

(a) |b| ≥ ½, so |q| ≥ |a|/2, |t| ≤ |a| ≤ 2|q|, |X| ≤ |q|; so |S_K| ≤ Ct²/|q|² ≤ C. (b) Let |t| ≤ p/4. As X ≥ p(1−p) ≥ p/2, t² ≤ p²/16 ≤ X²/4, and t² ≤ p²/16 ≤ X/16 because p² ≤ p/2 ≤ X. So 7X²−20Xt²−t²+12t⁴−|q|² ≥ 6X²−20Xt²−2t² ≥ (6−5/4−1/2)X² ≥ 0. ∎

*Flatness.* For x ∈ E, t > 0 let b(x,t) = inf_𝓵 t^{−1}[sup_{y∈E∩B(x,t)}dist(y,𝓵)+sup_{y∈𝓵∩B(x,t)}dist(y,E)] (𝓵 lines), t_k = 2^{−k}, and fix ε₀ > 0. For J ≥ 1 let

  Y_J = sup R^{−1}∫_{B(x₀,R)}#{k : 2^{−J}R ≤ t_k ≤ 8R, b(x,t_k) > ε₀}dμ(x), A_J = sup R^{−1}∫∫∫_{Σ(x₀,R,2^{−J}R)}S_{1/z}dμ³,

where the suprema are over x₀ ∈ E, 0 < R ≤ 8C₂diam E, and Σ(x₀,R,ρ) is the set of triples in B(x₀,R) with mutual distances > ρ. (The lower bound μ(B(x,t)) ≥ ct holds for t ≤ C diam E with a smaller constant.) Clearly Y_J ≤ C(J+4). Also A_J ≤ CJ, because for fixed x and dyadic values s ≤ 𝓛 of the shortest and the longest side the integral of 𝓛^{−2} over (y,w) is ≤ Cs/𝓛. For the same reason Y_{J+m} ≤ Y_J+Cm, A_{J+m} ≤ A_J+Cm.

**Lemma 9.** There is ε₁ = ε₁(C₀) > 0 such that for ε₀ ≤ ε₁: A_J ≤ C(1+Y_J), and V_J(P) ≤ C(1+Y_J) for all P, J with 2^{−J}ℓ(P) ≥ r.

*Proof.* *Symmetrisation.* Let B = B(x₀,R), ρ = 2^{−J}R, and let κ_ρf(x) = ∫_{|x−y|>ρ}κ(x−y)f(y)dμ(y), κ ∈ {1/z,K}. Then

(7.5) ∫_B|κ_ρ1_B|²dμ = (1/6)∫∫∫_{Σ(x₀,R,ρ)}S_κdμ³+O(R).

Indeed the left side is the integral of κ(x−y)·conj κ(x−w) over |x−y| > ρ, |x−w| > ρ. The part with |y−w| ≤ ρ is O(∫∫_{|x−y|>ρ}ρ|x−y|^{−2}) = O(R), since there |x−w| ≥ ½|x−y|. The rest is symmetric.
*β-numbers.* Let β(x,t)² = inf_𝓵 t^{−3}∫_{B(x,t)}dist(y,𝓵)²dμ(y), and let 𝓵_k(x) be a minimising line for t = t_k. We use three facts for t ≤ C diam E.
(β1) If β(x,t_k) is small, then dist(y,𝓵_k) ≤ Cβ(x,t_k)^{2/3}t_k for y ∈ E∩B(x,t_k/2): if min(dist(y,𝓵_k),t_k) = s, then points of B(y,s/2) have distance ≥ s/2 from 𝓵_k, and μ(B(y,s/2)∩B(x,t_k)) ≥ cs, so s³ ≤ Cβ(x,t_k)²t_k³; in particular s < t_k.
(β2) The angle between 𝓵_k and 𝓵_{k+1} is ≤ C(β(x,t_k)+β(x,t_{k+1})): by AD-regularity there are discs of radius ct_k about x and about a point y′ ∈ E with c′t_k ≤ |x−y′| ≤ t_{k+1}/2, 4c ≤ c′; averaging over the two discs one finds in each of them a point whose distances from both lines are ≤ C(β(x,t_k)+β(x,t_{k+1}))t_k.
(β3) β(x,t)² ≤ Ct^{−1}∫∫∫S_{1/z}dμ³ over the triples in B(x,t) with mutual distances ≥ c₃t. Choose y₁,y₂,y₃ ∈ E∩B(x,t/2) with mutual distances ≥ 4c₃t and let z_i ∈ E∩B(y_i,c₃t), 𝓵 the line z₁z₂. For w ∈ E∩B(x,t) at distance ≥ c₃t from z₁ and z₂, dist(w,𝓵) = ½c(w,z₁,z₂)|w−z₁||w−z₂| ≤ 2t²c(w,z₁,z₂). If |w−z₁| < c₃t, use the line z₂z₃: dist(w,𝓵) ≤ dist(w,z₂z₃)+Cdist(z₁,z₂z₃) ≤ Ct²(c(w,z₂,z₃)+c(z₁,z₂,z₃)); similarly for z₂. Square, integrate over w, and average over z₁,z₂,z₃.
*The bad triples.* By (7.5), the L²-bound for T_K and Lemma 8, ∫∫∫_ΣS_{1/z} ≤ ∫∫∫_ΣS_K+C∫∫∫_{Σ∩𝓑}𝓛^{−2} ≤ CR+C∫∫∫_{Σ∩𝓑}𝓛^{−2}dμ³, where 𝓑 is the set of triples for which the angle in Lemma 8(b) is > φ₁ = arctan ¼. Let x be the common point of the shortest side [x,y] and the longest side [x,w], and let i ≤ j with t_{i+2} ≤ |x−w| < t_{i+1}, t_{j+2} ≤ |x−y| < t_{j+1}. Then 2ρ < t_j ≤ t_i ≤ 8R.
(𝓑₁) Triples for which b(x,t_k) > ε₀ for some k ∈ [i,j]. For fixed x and k, ∫_{|x−y|<t_{k+1}}dμ(y)∫_{|x−w|≥t_{k+2}}|x−w|^{−2}dμ(w) ≤ C. So this part is ≤ CRY_J.
(𝓑₂) Triples with b(x,t_k) ≤ ε₀ for all k ∈ [i,j]. Then β(x,t_k) ≤ Cε₀ for these k. By (β1) the direction of [x,y] differs from that of 𝓵_j by ≤ Cε₀^{2/3}, and the direction of [x,w] from that of 𝓵_i by ≤ Cε₀^{2/3}. If ε₀ is small, (β2) gives Σ_{i≤k≤j}β(x,t_k) ≥ c. So n := j−i ≥ n₀ := c/ε₀, and 1 ≤ C(n+1)Σ_{i≤k≤j}β(x,t_k)². For fixed x, i, j the integral of 𝓛^{−2} over (y,w) is ≤ C2^{−n}. So this part is at most

  C∫_BΣ_{n≥n₀}Σ_{j−i=n}2^{−n}(n+1)Σ_{i≤k≤j}β(x,t_k)²dμ(x) ≤ C(Σ_{n≥n₀}(n+1)²2^{−n})∫_BΣ_{2ρ<t_k≤8R}β(x,t_k)²dμ(x) ≤ C2^{−n₀/2}R(A_J+C),

where the last step is (β3): each triple is counted for boundedly many k, the triples lie in 9B and have mutual distances ≥ cρ. (If 9R exceeds the admissible range, 9B∩E = E is covered by the ball with the maximal radius.)
Together A_J ≤ C(1+Y_J)+C2^{−n₀/2}(A_J+C). For small ε₀ the last term is absorbed, since A_J < ∞. This proves the first claim.
*V_J(P).* Let ρ = 2^{−J}ℓ(P). By Lemma 7(a) and Lemma 1(b), for x ∈ P with Q = Q_J(x), c_J(x)−c_P = ∫_{2B_P∖2B_Q}dμ(w)/(x−w)+O(1) = (1/z)_ρ1_{2B_P}(x)+O(1). So V_J(P)μ(P) ≤ 2∫_{2B_P}|(1/z)_ρ1_{2B_P}|²dμ+Cμ(P) ≤ C(1+A_{J+C})μ(P) by (7.5). ∎

### 7.4 Compactness

For Q ∈ 𝒟 and N ≥ 1 let Win_N(Q) be the set of all R ∈ 𝒟 with 2^{−N}ℓ(Q) ≤ ℓ(R) ≤ 2^Nℓ(Q) and dist(R,Q) ≤ 2^Nℓ(Q).

**Lemma 10.** Assume (H). For every ε₀ > 0 there are N ≥ 1, η > 0, κ₀ > 0 with the following property. Let x ∈ Q ∈ 𝒟_k, t_k ≤ κ₀diam E, r ≤ κ₀t_k and b(x,t_k) > ε₀. Then there are R₁, R₂ ∈ Win_N(Q) with |F_{R₁}−F_{R₂}|+|h_{R₁}−h_{R₂}| ≥ η.

*Proof.* Otherwise there are x_n ∈ Q_n, s_n = ℓ(Q_n), r_n with s_n/diam E → 0, r_n/s_n → 0, b(x_n,s_n) > ε₀, such that all differences |F_R−F_{R′}|, |h_R−h_{R′}| (computed with r = r_n) are ≤ 1/n for R, R′ ∈ Win_n(Q_n). By Lemma 3(b), for a subsequence μ_{x_n,s_n} → ν ∈ W(μ), and the functions C^n(z) = C_{r_n}(x_n+s_nz)−c_{Q_n}, u^n(z) = u_{r_n}(x_n+s_nz)−F_{Q_n} converge in L^p_loc to C_ν−a and u := u_ν−λ (the means over B(0,1) are bounded by Lemma 7(a) and Lemma 1(c)). We may also assume h_{Q_n} → h₀. Let μ^n = μ_{x_n,s_n}*φ_{r_n/s_n}. By (1.1), Λ₁(u^n,C^n) = πu^nμ^n and Λ₂(u^n,C^n) = 2πu^nC^nμ^n. We show that for every Φ ∈ C_c^∞(B(0,A))

(7.6) ∫Φu^nμ^ndA → 0, ∫Φu^nC^nμ^ndA → −(π²/3)h₀∫Φdν.

Then Λ₁(u,C_ν) = 0 and Λ₂(u,C_ν−a) = −(2π³/3)h₀ν; so ν is reflectionless with constant h₀. By (H) and Lemma 6, ν = DH¹|_L with 0 ∈ L, and by the convergence of the supports b(x_n,s_n) → 0, a contradiction.
Let Φ_n(z) = Φ((z−x_n)/s_n) and let k′ be a large integer. Let 𝓡 be the set of the cubes R with ℓ(R) = 2^{−k′}s_n that meet B(x_n,(A+1)s_n). For large n, 𝓡 ⊂ Win_n(Q_n), and Σ_{R∈𝓡}μ(R) ≤ C_As_n. The integrals in (7.6) are s_n^{−1}Σ_{R∈𝓡}μ(R)E_R[Φ_n(u_{r_n}−F_{Q_n})] and s_n^{−1}Σ_{R∈𝓡}μ(R)E_R[Φ_n(u_{r_n}−F_{Q_n})(C_{r_n}−c_{Q_n})]. Write Φ_n = Φ_n(x_R)+ψ_R; then M_{ψ_R} ≤ C2^{−k′}‖∇Φ‖_∞ in Lemma 7 for R. We have |F_R−F_{Q_n}| ≤ 1/n and |c_R−c_{Q_n}| ≤ C_A(1+k′) by Lemma 7(a) and Lemma 1(c). So

  E_R[Φ_n(u−F_{Q_n})] = Φ_n(x_R)(F_R−F_{Q_n})+E_R[ψ_R(u−F_R)]+(F_R−F_{Q_n})E_R[ψ_R] = O(1/n)+O(2^{−k′}),
  E_R[Φ_n(u−F_{Q_n})(C−c_{Q_n})] = Φ_n(x_R)[−(π²/3)h_R+(F_R−F_{Q_n})(c_R−c_{Q_n})]+O((1+k′)2^{−k′})+O((1+k′)/n)

by Lemma 7(b). As h_R → h₀ uniformly for R ∈ 𝓡 and s_n^{−1}Σ_RΦ_n(x_R)μ(R) = ∫Φdμ_{x_n,s_n}+O(2^{−k′}), let first n → ∞ and then k′ → ∞. ∎

### 7.5 Neighbouring cubes

For a function g on 𝒟 let |∂g_S|² = Σ|g_{S′}−g_S|² over the children S′ of S.

**Lemma 11.** Let 𝒫 be a finite set of cubes of the same generation, with |g_P−g_{P′}| ≤ C₄ for P, P′ ∈ 𝒫, and let G ≥ 0, A ≥ 1. Then Σ|g_R−g_{R′}|²μ(R) ≤ C(A,C₄)[Σ_S|∂g_S|²μ(S)+Σ_{P∈𝒫}μ(P)], where the first sum is over all pairs R, R′ ⊂ ∪𝒫 with ℓ(R) = ℓ(R′), dist(R,R′) ≤ Aℓ(R), at most G generations below 𝒫, and S runs through the cubes in ∪𝒫 at most G−1 generations below 𝒫.

*Proof.* Let R^{(i)} be the i-th ancestor of R (R^{(0)} = R), and let n be the smallest number with R^{(n)} = R′^{(n)} or R^{(n)}, R′^{(n)} ∈ 𝒫. Then |g_R−g_{R′}| ≤ Σ_{i=1}^n(|∂g_{R^{(i)}}|+|∂g_{R′^{(i)}}|)+C₄1{R^{(n)} ≠ R′^{(n)}}, and (Σ_{i≤n}a_i)² ≤ 2Σ_{i≤n}i²a_i². For i ≤ n, R and R′ lie in different cubes R^{(i−1)} ≠ R′^{(i−1)}. So every point of R has distance ≤ C(A)2^{−(i−1)}ℓ(R^{(i−1)}) from E∖R^{(i−1)}. By (D3) the union of these R in a given child of S = R^{(i)} has measure ≤ C(A)2^{−iγ}μ(S). Hence Σ_Rμ(R)Σ_{i≤n}i²|∂g_{R^{(i)}}|² ≤ C(A)Σ_S|∂g_S|²μ(S)Σ_ii²2^{−iγ}. The terms with R′ are treated in the same way (each R′ occurs for ≤ C(A) cubes R, and μ(R) ≤ Cμ(R′)). The pairs with R^{(n)} ≠ R′^{(n)} are near the boundary of their cubes in 𝒫; by (D3) their contribution is ≤ C(A)C₄²Σ_i2^{−iγ}Σ_{P∈𝒫}μ(P). ∎

### 7.6 End of the proof

Let 0 < ε₀ ≤ ε₁ and take N, η, κ₀ from Lemma 10. The property in Lemma 10 remains true if N is increased, so we may assume 2^N ≥ C₂. C_N denotes constants depending on N, η, κ₀ and C₀, C₁. Let x₀ ∈ E, R ≤ κ₁diam E with κ₁ = 2^{−N−14}κ₀, J ≥ 1, and r = 2^{−2N−10}κ₀2^{−J}R. Let 𝒫 be the set of the cubes P with ℓ(P) = 2^{N_1}R′, where R′ ∈ [8R,16R) is a power of 2, N₁ = N+10, that have distance ≤ ℓ(P) from B(x₀,R). The number of these cubes is ≤ C. If x ∈ B(x₀,R), 2^{−J}R ≤ t_k ≤ 8R, b(x,t_k) > ε₀ and x ∈ Q ∈ 𝒟_k, then all cubes of Win_N(Q) are contained in ∪𝒫 and lie at most J₁ := J+2N+20 generations below 𝒫, and by Lemma 10 two of them satisfy |F_{R₁}−F_{R₂}|+|h_{R₁}−h_{R₂}| ≥ η. We connect R₁ and R₂ with their ancestors R₁*, R₂* of side 2^Nℓ(Q), which satisfy dist(R₁*,R₂*) ≤ Cℓ(R₁*). Each cube S belongs to at most C_N of the windows. So by Lemma 11 (for g = F and g = h; the hypothesis on 𝒫 holds by Lemma 7), (7.1), (7.3) and μ(S′) ≥ cμ(S) for children,

  η²∫_{B(x₀,R)}#{k : 2^{−J}R ≤ t_k ≤ 8R, b(x,t_k) > ε₀}dμ(x) ≤ C_N[Σ_S(|∂F_S|²+|∂h_S|²)μ(S)+R] ≤ C_NΣ_{P∈𝒫}(1+V_{J₁}(P)^{1/2})μ(P)+C_NR.

By Lemma 9, V_{J₁}(P) ≤ C(1+Y_{J₁}) ≤ C_N(1+Y_J). So, if Y_J′ is the supremum in the definition of Y_J restricted to R ≤ κ₁diam E, Y_J′ ≤ C_N(1+Y_J)^{1/2}. A ball of radius R > κ₁diam E is covered by C_N balls of radius κ₁diam E, and there are ≤ C_N additional values of k; so Y_J ≤ C_N(1+Y_J′). Hence Y_J ≤ C_N(1+(1+Y_J)^{1/2}). As Y_J < ∞, Y_J ≤ C_N with a constant that does not depend on J (nor on r). Let J → ∞:

  ∫_{B(x₀,R)}#{k : t_k ≤ R, b(x,t_k) > ε₀}dμ(x) ≤ C(ε₀)R for all x₀ ∈ E, R ≤ diam E, 0 < ε₀ ≤ ε₁.

Since b(x,t) ≤ 2b(x,t_k) for t_{k+1} ≤ t ≤ t_k, the set {(x,t) : b(x,t) > ε} is a Carleson set for every ε > 0. This is the *bilateral weak geometric lemma* (BWGL). By [David–Semmes, *Analysis of and on uniformly rectifiable sets*, Part I, Theorem 2.4] an AD-regular set is uniformly rectifiable if and only if it satisfies the BWGL. So μ is UR. **Theorem C is valid.** ∎

## 8. Corollary E

Let every ν ∈ W(μ) have the property of Theorem D, and let T_K be bounded on L²(μ). If μ were not UR, Theorem C would give a reflectionless ν ∈ W(μ) with constant h whose support is not contained in a line; by Theorem D it is a line, a contradiction. An AD-regular UR set is rectifiable, so it is not purely unrectifiable.

**The sets with perpendicular segments** (as described in the statement). Let l_k be the length of the segments of stage k, l_k = l_{k−1}/N_k, let 𝒮_k be the set of these segments, and E_k = ∪𝒮_k. The total length H¹(E_k) = l₀ does not change, and H¹|_{E_k} converges weakly to a measure μ that gives the mass l_k to the descendants of every S ∈ 𝒮_k, since for a Lipschitz function f the integrals over E_k and E_{k+1} differ by ≤ Cl_{k+1}l₀Lip(f). The descendants of S lie within distance l_{k+1} of S if N_j ≥ 2. Segments of 𝒮_k with the same parent are parallel at distances that are multiples of l_k; segments with different parents have a distance ≥ cl_{k−1} for large k. So for x ∈ E = supp μ and l_k ≤ s < l_{k−1} the disc B(x,s) meets the descendants of at most C(1+s/l_k) segments of 𝒮_k, and it contains the descendants of at least c·s/l_k of them if s ≥ Cl_k, and a piece of mass ≥ cl_k if s < Cl_k. So μ is AD-regular.
Let x_n ∈ E, s_n → 0 and μ_{x_n,s_n} → ν. Choose k = k(n) with l_k ≤ s_n < l_{k−1}, and pass to a subsequence with s_n/l_k → 𝒜 ∈ [1,∞], l_{k−1}/s_n → 𝒷 ∈ [1,∞]. As N_k = (s_n/l_k)(l_{k−1}/s_n) → ∞, at least one of the limits is ∞. Let S_n ∈ 𝒮_{k−1} be the segment whose descendants contain x_n.
– 𝒜 = 𝒷 = ∞: in the scale s_n, S_n has length → ∞, its children have length → 0 and constant density along S_n, and all other segments of 𝒮_{k−1} are at distance → ∞. So ν is H¹ on a line or on a half-line.
– 𝒜 < ∞: the children of S_n become segments of length 1/𝒜 at the distances m/𝒜 (m ∈ ℤ) from each other, perpendicular to a line and centred on it; their number tends to ∞ on at least one side; the grandchildren have length → 0. So ν is H¹ on such an array, infinite in one or in both directions.
– 𝒷 < ∞: the same with S_n and its siblings (their number N_{k−1} → ∞): an array of segments of length 𝒷 at distance 𝒷.
In all cases supp ν is a closed locally finite union of disjoint segments, half-lines or lines. It is locally a C¹ arc off the set of the endpoints, which is closed and discrete.

**Huovinen's sets** (Proc. Amer. Math. Soc. 129 (2001), 3345–3351). I₀ = {[0,1]}; for odd n, I_n consists of the segments J and J+iδ_n, J ∈ I_{n−1}, where δ_n = λ_{n−1}/m_n and λ_n is the length of the segments in I_n; for even n every J ∈ I_{n−1} is replaced by the right halves of its m_n equal parts, so λ_n = λ_{n−1}/(2m_n), with gaps of length λ_n. The m_n increase rapidly (m_{n+1} > m_n², in particular), and μ is the limit of ½H¹ (n odd) and H¹ (n even) on the union of I_n; it is AD-regular. The characteristic lengths are strongly separated: for odd n, λ_{n+1}/δ_n = m_n/(2m_{n+1}) → 0 and δ_{n+2}/λ_{n+1} = 1/m_{n+2} → 0. Let s_k → 0. After passing to a subsequence there are four cases. If s_k ~ δ_n (n odd), the limit is ½H¹ on two parallel lines or on two parallel half-lines. If s_k ~ λ_n (n even), it is H¹ on a periodic row of intervals on one line, with gaps of the same length, infinite in one or in both directions. If s_k lies strictly between these lengths (all ratios → 0 or ∞), it is ½H¹ or H¹ on a line or a half-line. So again supp ν is a closed locally finite union of disjoint segments, half-lines or lines, and the hypothesis holds. **Corollary E is valid.** ∎

(Theorem D shows directly that none of the arrays is reflectionless with constant h: the endpoints of the segments are not allowed.)

## 9. Tests on special cases

- *Constants.* For a line, h_Q = −(3/π²)(−πiD)²e^{−4iα}E[m²] = D²e^{−4iα} with E[m²] = 1/3; this agrees with Lemma 4, with Theorem B(b) and with D³ in Theorem B(c).
- *Array of unit segments* {m}×[−½,½], density 1 (a limit in the construction with perpendicular segments). D = 1, α = π/2, e^{−4iα} = 1, θ = 1: the mean of θ²e^{−4iα} is 1 = D². So Theorem B(c) alone does not exclude this array, and h could be constant. It is excluded by the endpoints (Theorem D (ii)).
- *Circles.* For μ_* the bracket Λ₂ is −(2π³/3)hμ_* with h = e^{−4iα}, α = arg z+π/2, whose integral over each circle is 0. This is consistent with ∫u_rC_rμ_rdA = 0, which holds for every compactly supported μ by (1.1) (the integrals of ∂̄(u_rC_r²) and ∂(C_r³) vanish).
- *Sharpness of Lemma 8(b).* For s = |a| → 0 and angle φ, S_K/S_{1/z} → 7cos²φ−sin²φ: 7 for flat triples and −1 for φ = π/2. So K has no global positivity, and the number of non-flat cubes must appear in Lemma 9.

## 10. Numerical checks (evidence only; no proof depends on them)

Files in `code_blind_A/`, one process at a time, low priority.

1. `circles.py`, output `circles.out`. Direct quadrature. (2.1), the vanishing inside, and (2.3) for 200 random circles and points: relative errors ≤ 5·10^{−16}, 8·10^{−17}, 2·10^{−12}. For μ_* (40 circles) the principal value at random points of the circles 0,…,11 is ≤ 1.3·10^{−11}; the largest single term is π. For 300 random families of 8 circles the principal value agrees with z^{−3}[Σ_{j>i}m_j(r_i²−2r_j²)−½m_ir_i²] up to 4·10^{−13}/r_i.
2. `symmetrization.py`, output `symmetrization.out`. 4·10⁵ random triples with side ratios down to 10^{−3}: the permutation identities, S_{1/z} = c(x,y,w)², and (7.4) hold up to rounding errors; min S_K/S_{1/z} = 5.7 for |t| ≤ p/4 (Lemma 8(b) claims ≥ 1); max|S_K|𝓛² = 7.7. Also the sum of K(x₁−x₂)/(x₁−x₃) over the six orders is 0; this is the algebraic form of ∫u_rC_rμ_rdA = 0.
3. `covariance.py`, output `covariance.out` (Gaussian mollifier). |∫u_rC_rdμ_r| ≤ 4·10^{−4}∫|u_rC_r|dμ_r for a random discrete measure. On a segment with density 1.7 and direction 0.6, h_Q near the centre is −1.998−1.831i; the value for the full line is D²e^{−4iα} = −2.131−1.952i (the difference is the influence of the ends and of the finite r). For the four corner Cantor set and for the set of perpendicular segments with N = 4, sup_Q|h_Q| stays below 0.06 and 0.55, while Var(C_r) grows by 0.50 and by 2.5 per generation.
4. `covariance_deep.py`, output `covariance_deep.out`. For the perpendicular segments with 4, 5, 6 generations, max|h_Q| over all cubes is 0.505, 0.545, 0.548 (attained at the central generations); this is the saturation predicted by Lemma 7.

## 11. Literature (after the first version, 03:22–03:26 PT)

- B. Jaye, F. Nazarov, *Three revolutions in the kernel are worse than one*, arXiv:1307.3678 (read). It contains the field of a circle (2.1) and the vanishing inside (proof of their Lemma 3.1), and the consequence that the area measure of a disc is reflectionless. Their purely unrectifiable measure with bounded T_K is not AD-regular, and they say that they could not construct an AD-regular one. Theorem A (circles), the bracket (2), the function h, and Theorems C and D are not in this paper.
- P. Huovinen, *A nicely behaved singular integral on a purely unrectifiable set*, Proc. Amer. Math. Soc. 129 (2001), 3345–3351. The publisher's file could not be downloaded; the construction in Section 8 is quoted from the text of the paper as displayed by a search engine. The kernel there is Re z/|z|²−(Re z)³/|z|⁴, not K. According to Jaye and Nazarov, Huovinen's thesis (1997) proves for K: if the lower density is positive and finite and the principal value exists almost everywhere, then the measure is rectifiable. This concerns principal values, not L²-boundedness.
- Related method: B. Jaye, F. Nazarov, *Reflectionless measures and the Mattila–Melnikov–Verdera uniform rectifiability theorem*, arXiv:1307.1156, and *Reflectionless measures for Calderón–Zygmund operators* I, II, arXiv:1409.8556, 1507.08329 (abstracts only). The scheme "bounded operator, blow-up, reflectionless measure" is theirs. The additional property "constant h" and the covariance argument were not found.
- Imported theorems, checked in secondary sources: BWGL ⇔ UR is [David–Semmes 1993, Part I, Theorem 2.4]; the cubes (D1)–(D3) with ratio ½ and small boundaries are in the same book and in M. Christ's paper on the T(b) theorem.

**Literature verdict.** (2.1) is known; Theorems A–D and Corollary E were not found in print. Only the papers named in the statements file and the abstracts above were looked at, so this is not a complete search. No text from a public copy of the repository was seen.
