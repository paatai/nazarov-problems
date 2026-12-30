Curated by Paata Ivanisvili

# Reflectionless measures for Riesz transforms: none for exponents slightly smaller than d−1 (constructor Z, second text)

30 December 2026. Problems: N052(a) (Question 1.2(a) of Jaye–Nazarov), N047 (maximum principle). First text: constructor_Z.md (exponents slightly larger than an integer).
Tags: [proved] = complete proof in this file; nothing here is audited yet.

## 0. Result and claim ledger

**Theorem Y.** Let d ≥ 3. There is η = η(d) > 0 such that for every s with d−1−η < s < d−1 the only reflectionless measure μ for the s-Riesz transform in ℝ^d with sup_{x,r}r^{−s}μ(B(x,r)) < ∞ is μ = 0.

**Corollary Y′.** For these s the maximum principle sup_{ℝ^d}|R^sμ| ≤ C sup_{supp μ}|R^sμ| holds (μ = ρdx, ρ ≥ 0 continuous with compact support).

So for d = 3 Question 1.2(a) has the answer yes for 1 < s < 4/3+η_3 (known) and for 2−η < s < 2 (new). The known constant in the maximum principle must blow up as s ↑ d−1 (sheet N047, (B)): planar densities |y|^{s−(d−1)} have an arbitrarily small field on their support, but not zero.

The proof does not use positive quadratic forms or the regularity of supp μ. It uses: the size of the field F (normalized to be 0 on μ), its stress tensor F⊗F−½|F|²I, and compactness near a hyperplane.

| Claim | Status | Where |
|---|---|---|
| Y1. sup|F| and the growth constant of μ are comparable, uniformly as s ↑ d−1 | [proved] | Lemmas 1, 2 |
| Y2. No dust: where the field of the other masses is ≥ 1/4, supp μ has no light part | [proved] | Lemma 3 |
| Y3. Limits | [proved] | Lemma 4 |
| Y4. The stress tensor is divergence free up to an explicit error O(d−1−s) | [proved] | Lemma 5 |
| Y5. s = d−1: if |F| attains its supremum off supp μ, then μ is flat (no lower density bound) | [proved] | Proposition 6 |
| Y6. Extremal measures are close to a hyperplane at many scales and points | [proved] | Lemma 7 |
| Y7. The first order deviation is O(d−1−s), on both sides, without concentration | [proved] | Lemmas 8, 9 |
| Theorem Y | [proved] | §8 |

**Idea.** k = d−1, s = k−ε. For the constant density on a hyperplane the field is |h|^ε·sgn(h)·const at the height h: it grows slowly. A reflectionless measure for which |F| attains its maximum at a point p must be, for small ε, very close to a hyperplane around p. The stress tensor gives linear equations for the first order deviation; they are elliptic across the hyperplane, whatever supp μ looks like. The rescaled deviation r = (1−|F|²)/(2ε) ≥ 0 satisfies: r+log|h| is superharmonic in ℝ^d. Since it is ≥ log|h|, it is constant (Liouville), and then r < 0 for large |h|.

## 1. The field

Throughout d ≥ 3, k = d−1, s = k−ε with 0 ≤ ε ≤ ½ (so s ≥ 3/2), K(v) = v|v|^{−s−1} = ∇Φ(v), Φ(v) = −|v|^{1−s}/(s−1), ω_d = |S^{d−1}|. In 𝒟′(ℝ^d): div K = ε|v|^{−d+ε} if ε > 0, and div K = ω_dδ_0 if ε = 0. C, c > 0 depend only on d unless other parameters are named. A measure is *Λ-nice* if μ(B(x,r)) ≤ Λr^s for all x, r. G = supp μ. For Λ-nice μ, x ∈ ℝ^d, r > 0 and Borel sets B

(1.1) ∫_{|x−y|<r}|x−y|^{1−s}dμ ≤ CΛr, ∫_{|x−y|>r}|x−y|^{−s−1}dμ ≤ CΛ/r, ∫_B|x−y|^{1−s}dμ(y) ≤ CΛ^{1−1/s}μ(B)^{1/s}.

(The third: split at |x−y| = (μ(B)/Λ)^{1/s}.) Let Χ_N = η(·/N), η ∈ C_c^∞(B(0,2)) radial, 0 ≤ η ≤ 1, η = 1 on B(0,1). For a Lipschitz function φ with compact support put

I_N(φ) = ½∬K(x−y)[φ(x)Χ_N(y)−φ(y)Χ_N(x)]dμ(x)dμ(y) ∈ ℝ^d;

the integrand is O(|x−y|^{1−s}) near the diagonal. Let μ ≠ 0, fix a Lipschitz φ_0 ≥ 0 with compact support and ∫φ_0dμ = 1, c_N = I_N(φ_0), and

F(x) = lim_{N→∞}[∫Χ_N(y)K(x−y)dμ(y)−c_N], ⟨φF⟩ = lim_{N→∞}[I_N(φ)−c_N∫φdμ].

For N′ > N large the difference of the brackets for F is ∫(Χ_{N′}−Χ_N)(y)∫φ_0(z)[K(x−y)−K(z−y)]dμ(z)dμ(y) = O(1/N), locally uniformly in x; so F exists in L¹_loc(ℝ^d), F ∈ C^∞(ℝ^d∖G), curl F = 0, F = ∇u with u ∈ W^{1,1}_loc. In the same way ⟨φF⟩ exists; it is the regularized value of ∫φF dμ. For vector fields X put ⟨X·F⟩ = Σ_ie_i·⟨X_iF⟩.

**(1.2)** *μ is reflectionless if and only if ⟨φF⟩ = 0 for all φ.* Indeed, if ∫φdμ = 0, then I_N(φ) → −⟨R(φμ),1⟩_μ; ⟨φ_0F⟩ = 0 by definition; and φ = (φ−(∫φdμ)φ_0)+(∫φdμ)φ_0. In this case F does not depend on φ_0.

**(1.3)** *Splitting.* Let B = B(x_0,3t), supp φ ⊂ B(x_0,t), F^>(x) = F(x)−∫_BK(x−y)dμ(y) for x ∈ B(x_0,2t) (the field of the masses outside B). F^> is smooth there, |∇F^>| ≤ C∫_{|y−x_0|≥3t}|y−x_0|^{−s−1}dμ(y), and ⟨φF⟩ = ∫φF^>dμ+½∬_{B×B}K(x−y)(φ(x)−φ(y))dμdμ.

By scaling: if μ is reflectionless with the field F, then μ_{z,r}(A) := r^{−s}μ(z+rA) is reflectionless with the field F(z+r·), and the two suprema of |F| and the growth constants are the same.

**Lemma 1.** If μ ≠ 0 is Λ-nice and reflectionless, then |F| ≤ CΛ a.e.

*Proof.* Let x be a point with ∫_{|x−y|<1}|x−y|^{−s}dμ(y) < ∞ (a.e. x). For t > 0 use (1.2), (1.3) with x_0 = x and a cut-off φ, φ = 1 on B(x,t/2), |∇φ| ≤ 4/t. By (1.1) |F^>(x′)−F^>(x)| ≤ CΛ on B(x,t), and the double integral is at most (C/t)·CΛt·μ(B(x,3t)). So |F^>(x)|∫φdμ ≤ CΛ[∫φdμ+μ(B(x,3t))]. Call t *doubling* if μ(B(x,3t)) ≤ 6^{2d}μ(B(x,t/2)) and μ(B(x,3t)) > 0. For doubling t, |F^>(x)| ≤ CΛ. Consider t_i = 6^i, i ∈ ℤ, and note 3t_{i−1} = t_i/2. Since μ(B(x,R)) ≤ ΛR^s, there are doubling t_i with i arbitrarily large. If there are doubling t_i → 0, then |F(x)| ≤ limsup(|F^>(x)|+∫_{B(x,3t_i)}|x−y|^{−s}dμ) ≤ CΛ. Otherwise let t_{i_0} be the smallest one; for i < i_0, μ(B(x,3t_{i−1})) ≤ 6^{−2d}μ(B(x,3t_i)) or both are 0, so ∫_{B(x,3t_{i_0})}|x−y|^{−s}dμ ≤ CΛΣ_{j≥0}6^{(s−2d)j} ≤ CΛ, and again |F(x)| ≤ CΛ. ∎

**Lemma 2.** If μ ≠ 0 is Λ-nice and reflectionless and M = ess sup|F|, then μ(B(x,r)) ≤ C_0Mr^s for all x, r, with C_0 = C_0(d) independent of Λ and ε. In particular M > 0.

*Proof.* Let ζ be a cut-off, ζ = 1 on B(x,2r), ζ = 0 off B(x,4r), |∇ζ| ≤ 1/r. Then −∫F·∇ζ = ∫ζd(div F), and div F = ε∫|·−y|^{−d+ε}dμ(y) (ε > 0) or ω_dμ (ε = 0). For ε > 0 the right side is at least ∫_{B(x,r)}∫_{|v|<r}ε|v|^{−d+ε}dv dμ(y) = ω_dr^εμ(B(x,r)); for ε = 0 the same. The left side is at most CMr^{d−1}. As d−1−ε = s, the claim follows. ∎

So after multiplication of μ by a constant we may always assume

**(1.4)** ess sup|F| = 1, and then μ is Λ_d-nice, Λ_d := C_0(d) ≥ 1.

(If μ is multiplied by λ, F is multiplied by λ.)

## 2. No dust

For z ∈ ℝ^d, r > 0 let F^>_{z,r}(x) = F(x)−∫_{B(z,3r)}K(x−y)dμ(y), x ∈ B(z,2r).

**Lemma 3.** There are L ≥ 8 and δ_0 ∈ (0,¼), depending only on d, such that for every Λ_d-nice reflectionless μ ≠ 0, every z ∈ G and r > 0: if μ(B(z,Lr)) ≤ δ_0r^s, then |F^>_{z,r}| < ¼ on B(z,r).

*Proof.* Suppose that μ(B(z,Lr)) ≤ δ_0r^s and v := F^>_{z,r}(x_1), |v| ≥ ¼, for some x_1 ∈ B(z,r). Let z′ ∈ G∩B(z,r/2), t_i = 6^{−i−1}r, B_i = B(z′,3t_i), M_i = μ(B_i), i ≥ 0. So B_0 = B(z′,r/2) ⊂ B(z,r) and B(z′,t_i/2) = B_{i+1}. We show by induction

(2.1) M_{i+1} ≤ 6^{−2d}M_i for all i ≥ 0.

Let (2.1) hold for all smaller indices. Then t_j^{−s}M_j ≤ 6^{s}6^{(s−2d)j}r^{−s}M_0 ≤ C6^{−dj}δ_0 for j ≤ i. For x ∈ B(z′,t_i), by (1.3) and (1.1),

|F^>_{z′,t_i}(x)−v| ≤ |F^>_{z,r}(x)−F^>_{z,r}(x_1)|+∫_{B(z,3r)∖B_i}|x−y|^{−s}dμ(y) ≤ C(δ_0+1/L)+C(Σ_{j<i}t_j^{−s}M_j+r^{−s}μ(B(z,3r))) ≤ C(δ_0+1/L) ≤ 1/16,

if L is large and then δ_0 small. (For the first difference split the integral in the bound for ∇F^> at |y−z| = Lr.) Let φ = 1 on B_{i+1}, supp φ ⊂ B(z′,t_i), 0 ≤ φ ≤ 1, |∇φ| ≤ 4/t_i. By (1.2), (1.3) and (1.1)

(1/8)M_{i+1} ≤ |∫φF^>_{z′,t_i}dμ| ≤ (2/t_i)∬_{B_i×B_i}|x−y|^{1−s}dμdμ ≤ (C/t_i)M_i^{1/s}·M_i = C(t_i^{−s}M_i)^{1/s}M_i ≤ C(Cδ_0)^{1/s}M_i ≤ 6^{−2d}M_i

for small δ_0. This is (2.1). So μ(B(z′,3t_i)) ≤ 6^{−2di}μ(B(z,r)) for all z′ ∈ G∩B(z,r/2) and all i. G∩B(z,r/4) can be covered by C6^{di} such balls. Hence μ(B(z,r/4)) ≤ C6^{−di}μ(B(z,r)) for all i, so μ(B(z,r/4)) = 0, which contradicts z ∈ G. ∎

**Corollary (2.2).** If x ∉ G, |F(x)| ≥ ½ and ρ = dist(x,G), then μ(B(x,3Lρ)) ≥ δ_0ρ^s.
*Proof.* Otherwise let z ∈ G, |z−x| = ρ, r = 2ρ. Then B(z,Lr) ⊂ B(x,3Lρ), so μ(B(z,Lr)) ≤ δ_0r^s, and |F(x)−F^>_{z,r}(x)| ≤ ρ^{−s}μ(B(z,3r)) ≤ δ_0 < ¼. So |F^>_{z,r}(x)| ≥ ¼, x ∈ B(z,r), a contradiction to Lemma 3. ∎

**Corollary (2.3).** |F| ≤ ½ a.e. on G. So under (1.4), sup_{ℝ^d∖G}|F| = 1.
*Proof.* Let x ∈ G be a Lebesgue point of F with |F(x)| > ½. The computation in Lemma 2 with F−F(x) in place of F gives μ(B(x,r)) ≤ Cr^{−1−ε}∫_{B(x,4r)}|F−F(x)| = o(r^s) as r → 0. So μ(B(x,Lr)) ≤ δ_0r^s for small r. The mean value over B(x,r) of |∫_{B(x,3r)}K(·−y)dμ(y)| is at most Cr^{−s}μ(B(x,3r)) → 0. Hence |F^>_{x,r}| > ¼ at some point of B(x,r), in contradiction to Lemma 3. ∎

## 3. Limits

**Lemma 4.** Let ε_j → ε in [0,½], s_j = k−ε_j, and let μ_j ≠ 0 be Λ_d-nice reflectionless measures for the exponents s_j with fields |F_j| ≤ 1 a.e. and supports G_j. Suppose μ_j → μ ≠ 0 weakly (test functions in C_c). Then μ is Λ_d-nice and reflectionless for s = k−ε, F_j → F in L¹_loc(ℝ^d), |F| ≤ 1 a.e. Moreover, if A ⊂ ℝ^d∖G is compact and |F| > ½ on A, then A∩G_j = ∅ for large j, and F_j → F uniformly on A with all derivatives.

*Proof.* Take φ_0 with ∫φ_0dμ = 1 and for μ_j the function φ_0/∫φ_0dμ_j. The errors O(1/N) in §1 are uniform in j. For fixed N, ∫Χ_N(y)K_{s_j}(·−y)dμ_j(y) → ∫Χ_N(y)K_s(·−y)dμ(y) in L¹_loc and I_N^{(j)}(φ) → I_N(φ) (the parts near the diagonal are uniformly small by (1.1)). This gives the first part; reflectionless passes to the limit by (1.2). For the second part let z_j ∈ A∩G_j, z_j → z ∈ A, along a subsequence. Choose r > 0 with B(z,2Lr)∩G = ∅ and |F| > ½ on B(z,2r) (a neighbourhood of A is as good as A). Then μ_j(B(z_j,Lr)) → 0, so |F^>_{z_j,r}| < ¼ on B(z_j,r) by Lemma 3; but F_j−F^>_{z_j,r} → 0 in L¹(B(z,r/2)), and F_j → F there. This is a contradiction. The same holds for a compact neighbourhood of A; there div and curl of F_j are smooth with uniform bounds, and L¹ convergence implies convergence of all derivatives in the interior. ∎

## 4. The stress tensor

For a Lipschitz vector field X on ℝ^d with ‖X‖_* := ess sup e^{|x|/2}(|X|+|DX|) < ∞ let 𝒮(X) = ∫(F⊗F−½|F|²I):DX dx, A:DX = ΣA_{ij}∂_jX_i.

**Lemma 5.** Let μ ≠ 0 be Λ_d-nice and reflectionless, |F| ≤ 1 a.e.
(i) |𝒮(X)| ≤ Cε‖X‖_*; in particular 𝒮(X) = 0 if ε = 0.
(ii) Let μ_j, ε_j be as in Lemma 4, ε_j > 0, ε_j → 0, and let μ_j → c_0𝓗^k|_{h=0} with h = x·e, |e| = 1, c_0 = 2/ω_d, and F_j → sgn(h)e in L¹_loc. Then 𝒮_j(X)/ε_j → −p.v.∫(X·e)h^{−1}dx, where p.v. means lim_{τ→0}∫_{|h|>τ}.

*Proof.* (i) *ε > 0.* div F = εV, V(x) = ∫|x−y|^{−d+ε}dμ(y) ∈ L¹_loc, and curl F = 0. For smooth curl-free F̃, ∂_j(F̃_iF̃_j−½|F̃|²δ_{ij}) = F̃_i div F̃. Apply this to mollifications of F, which are bounded by 1 and converge a.e., while their divergences converge in L¹_loc; we get 𝒮(X) = −∫X·F εV dx. (The weight e^{−|x|/2} allows to pass from compact supports to general X.) Use polar coordinates around y:

(4.1) 𝒮(X) = −ε∫_0^∞ρ^{−1+ε}A(ρ)dρ, A(ρ) = ∫∫_{S^{d−1}}(X·F)(y+ρω)dω dμ(y).

By (1.1) ∫_1^∞ρ^{−1+ε}|A(ρ)|dρ ≤ ∫|X(x)|∫_{|x−y|>1}|x−y|^{−s−1}dμ(y)dx ≤ C‖X‖_*. *Claim: |A(ρ)| ≤ Cρ‖X‖_* for a.e. ρ < 1.* Since |X(y+ρω)−X(y)| ≤ Cρ‖X‖_*e^{−|y|/2} and ∫e^{−|y|/2}dμ ≤ C, we may replace A(ρ) by ω_d∫X·F̄_ρdμ, F̄_ρ(y) = ⨍F(y+ρω)dω. This is the field with the kernel K̄_ρ(v) = ⨍K(v+ρω)dω instead of K (and with the same constants c_N). K̄_ρ is odd; it is the gradient of the radial function Φ̄_ρ(v) = ⨍Φ(v+ρω)dω, and by the divergence theorem

0 ≤ ∂_{|v|}Φ̄_ρ(v) = (ω_d|v|^{d−1})^{−1}⨍∫_{B(ρω,|v|)}ε|v′|^{−d+ε}dv′dω ≤ (ω_d|v|^{d−1})^{−1}∫_{B(0,|v|)}ε|v′|^{−d+ε}dv′ = |v|^{−s}.

So |K̄_ρ(v)| ≤ |v|^{−s} (and K̄_ρ is bounded near 0), and |K̄_ρ(v)−K(v)| ≤ Cρ²|v|^{−s−2} for |v| ≥ 2ρ by Taylor's formula. As K̄_ρ is odd and ⟨X·F⟩ = 0,

∫X·F̄_ρdμ = lim_N½∬(K̄_ρ−K)(x−y)·[X(x)Χ_N(y)−X(y)Χ_N(x)]dμ(x)dμ(y).

The bracket is at most C‖X‖_*min(1,|x−y|)(e^{−|x|/2}+e^{−|y|/2}), so by (1.1) the double integral is at most C‖X‖_*∫e^{−|x|/2}[∫_{|x−y|<2ρ}|x−y|^{1−s}dμ(y)+ρ²∫_{|x−y|≥2ρ}|x−y|^{−s−1}dμ(y)]dμ(x) ≤ Cρ‖X‖_*. This is the claim, and (4.1) gives (i).

*ε = 0.* Let F_δ = F∗ϖ_δ, μ_δ = μ∗ϖ_δ with a radial mollifier supported in B(0,δ). Then div F_δ = ω_dμ_δ, and 𝒮(X) = lim_δ(−ω_d∫X·F_δμ_δdx). Here ∫X·F_δμ_δdx = ∫X·(F∗ϖ_δ∗ϖ_δ)dμ+O(δ), and ϖ_δ∗ϖ_δ is a mean of the uniform measures on spheres of radii ρ ≤ 2δ. So the claim (which holds for ε = 0 as well: K̄_ρ(v) = K(v)1_{|v|>ρ}) shows that this is O(δ). Hence 𝒮(X) = 0.

(ii) By the claim and the bound for ρ > 1, applied to j, the parts ρ < τ and ρ > 1/τ of −𝒮_j(X)/ε_j = ∫_0^∞ρ^{−1+ε_j}A_j(ρ)dρ are at most Cτ, uniformly in j (for ρ > 1/τ by (1.1)). The part between is ∫X·F_j(x)∫_{τ<|x−y|<1/τ}|x−y|^{−d+ε_j}dμ_j(y)dx; it converges to the same expression for the limit, that is ∫(X·e)sgn(h)κ_τ(h)dx+O(τ) with κ_τ(h) = c_0∫_{y∈e^⊥,|y|²+h²>τ²}(|y|²+h²)^{−d/2}dy. This is an even function of h, 0 ≤ κ_τ ≤ C/τ, and κ_τ(h) = c_0(ω_d/2)/|h| = 1/|h| for |h| ≥ τ, since ∫_{ℝ^{d−1}}|h|(|y|²+h²)^{−d/2}dy = ω_d/2 is the solid angle of a half-space. The part |h| < τ contributes O(τ), because X is Lipschitz. Let τ → 0. ∎

**Components.** Fix a unit vector e, x = y+he, y ⊥ e. Put F_e = F·e, F_⊥ = F−F_ee and

r = ½(1−|F|²) ≥ 0, g = r+|F_⊥|² ≥ 0, m = F_eF_⊥, N = F_⊥⊗F_⊥+r·I on e^⊥.

Then F⊗F−½|F|²I = (e⊗e−½I)+[−g e⊗e+e⊗m+m⊗e+N]; the first tensor is constant. So for functions χ and constant vectors b ⊥ e

(4.2) 𝒮(χe) = ∫[−g∂_hχ+m·∇_yχ]dx, 𝒮(χb) = ∫[(m·b)∂_hχ+(Nb)·∇_yχ]dx,

(4.3) ∫[g∂_h²χ+N:D_y²χ]dx = 𝒮(∇_yχ)−𝒮((∂_hχ)e).

We have |F_⊥|² ≤ g, |m|² ≤ g, |N:D_y²χ| ≤ k|D_y²χ|g (operator norm), and 1−F_e² = |F_⊥|²+2r; so g ≤ 1−F_e² ≤ 2g, and

(4.4) ½q ≤ g ≤ 2q with q = 1−|F_e|.

## 5. Exponent d−1: an attained maximum of |F| implies flatness

**Proposition 6.** Let s = k = d−1, let μ ≠ 0 be reflectionless and Λ_d-nice, |F| ≤ 1 a.e., and suppose |F(p)| = 1 for some p ∉ G. Then μ = c_0𝓗^k|_Π with c_0 = 2/ω_d and a hyperplane Π ⟂ e := F(p), p ∉ Π.

*Proof.* Off G, div F = 0 and curl F = 0, so F is harmonic. Let O be the component of ℝ^d∖G that contains p. F·e ≤ 1 with equality at p, so F ≡ e on O.

*Step 1: O+te ⊂ O for t ≥ 0.* Let v = u−x·e, where F = ∇u. Then ∂_ev = F·e−1 ≤ 0 a.e., v is Lipschitz, and Δv = ω_dμ ≥ 0. Let B ⊂ O be a ball; v = c_B on B. On the connected open set B^+ = ∪_{t≥0}(B+te) we have v ≤ c_B, and v is subharmonic; so v ≡ c_B on B^+ by the strong maximum principle. Hence μ(B^+) = 0, B^+∩G = ∅, B^+ ⊂ O.

*Step 2: the nearest points of G lie in the direction −e.* Let x ∈ O, ϱ = dist(x,G) < ∞, z ∈ G with |z−x| = ϱ, ω = (z−x)/ϱ. We show ω = −e. For 0 < t < ϱ the point z−tω ∈ B(x,ϱ) ⊂ O has distance t to G and |F| = 1; by Corollary (2.2)

(5.1) μ(B(z,4Lt)) ≥ δ_0t^k.

Let F̄_t(z) be the mean of F over ∂B(z,t). As K̄_t(v) = K(v)1_{|v|>t}, for a.e. t < ϱ, ∫_{t<|y−z|<ϱ}K(z−y)dμ(y) = F̄_t(z)−F̄_ϱ(z) (replace ϱ by a nearby radius if necessary), so this integral is at most 2 in modulus. For y ∈ G we have |y−x| ≥ ϱ, that is ⟨ω,y−z⟩ ≥ −|y−z|²/(2ϱ). With (1.1) it follows that ∫_{B(z,ϱ/2)}|⟨ω,y−z⟩||y−z|^{−k−1}dμ(y) < ∞. This integral is invariant under dilations about z. So if t_i → 0 and μ_{z,t_i} → μ′ weakly, then μ′ is supported in the hyperplane ω^⊥, and μ′ ≠ 0 by (5.1). By growth μ′ = f𝓗^k|_{ω^⊥}, f ∈ L^∞. By Lemma 4 μ′ is reflectionless with a field F′, |F′| ≤ 1, and F′ = e on {x·ω < 0}, because the balls B(x,ϱ), rescaled at z, fill this half-space. Let S_ω be the reflection in ω^⊥. For y, z′ ∈ ω^⊥ we have ω·K(z′−y) = 0; so the constants c_N for μ′ are orthogonal to ω, and F′(S_ωx) = S_ωF′(x). Hence F′ = e−2(e·ω)ω on {x·ω > 0}, and ω_dμ′ = div F′ = −2(e·ω)𝓗^k|_{ω^⊥}. So f = c′ := −2(e·ω)/ω_d is a positive constant. For the constant density c′ the symmetric truncations of K∗μ′ converge to ½ω_dc′sgn(x·ω)ω, so F′ = ½ω_dc′sgn(x·ω)ω+b with a constant vector b, and 0 = ⟨φF′⟩ = b∫φdμ′; so b = 0. On {x·ω < 0} we get e = −½ω_dc′ω. Hence ω = −e.

*Step 3: O is a half-space.* For x ∈ O let ϱ(x) = dist(x,G); by Step 2 x−ϱ(x)e ∈ G. If x, x+v ∈ O, v ⟂ e, then x+v−ϱ(x+v)e ∉ B(x,ϱ(x)), so ϱ(x)² ≤ |v|²+ϱ(x+v)²; by symmetry |ϱ(x+v)²−ϱ(x)²| ≤ |v|². Dividing a segment into n equal parts we see that ϱ is constant on horizontal segments in O. As ϱ(x) > 0, such a segment never leaves O. So x+e^⊥ ⊂ O and x−ϱ(x)e+e^⊥ ⊂ G; with Step 1, O = {h > h_0}, h = x·e, and Π := {h = h_0} ⊂ G.

*Step 4: the other side.* With the notation of §4, r = 0, F_⊥ = 0, g = 0 and m = 0 for h > h_0. Let φ(y) = exp(−(1+|y|²)^{1/2}); then |∇φ| ≤ φ and |D²φ| ≤ φ in the operator norm, and ζ∇φ, ζ′φe have finite norms ‖·‖_*. Let G_φ(h) = ∫g(y+he)φ(y)dy ∈ L^∞(ℝ). By (4.3) with χ = ζ(h)φ(y) and Lemma 5(i) with ε = 0: ∫G_φζ″dh = −∫P_φζdh for all ζ ∈ C_c^∞(ℝ), where |P_φ| ≤ kG_φ. So G_φ ∈ W^{2,∞}_loc, |G_φ″| ≤ CG_φ, and G_φ = 0 for h > h_0. By uniqueness for ordinary differential inequalities G_φ ≡ 0. Hence g = 0 a.e., so F = ±e a.e., u depends only on h, u′ = ±1, and u″ = ω_dμ ≥ 0. Since u′ = 1 for h > h_0 and Π ⊂ supp u″, u′ = −1 for h < h_0, and μ = (2/ω_d)𝓗^k|_Π. ∎

## 6. Extremal measures and flatness at many scales

Suppose that Theorem Y is false. Then there are ε_j ↓ 0 and measures μ_j ≠ 0, reflectionless for s_j = k−ε_j and nice. By (1.4) and Corollary (2.3) we may assume sup_{ℝ^d∖G_j}|F_j| = 1; μ_j is Λ_d-nice.

**(6.1) The supremum may be assumed to be attained, |F_j(0)| = 1 and dist(0,G_j) = 1.** Fix j. Choose x_i ∉ G_j with |F_j(x_i)| → 1 and rescale: μ^i = (μ_j)_{x_i,ϱ_i}, ϱ_i = dist(x_i,G_j). By Corollary (2.2) μ^i(B(0,3L)) ≥ δ_0. A weak limit μ^∞ ≠ 0 is reflectionless with |F^∞| ≤ 1 (Lemma 4), supp μ^i∩B(0,1) = ∅, so the fields converge near 0 and |F^∞(0)| = 1. As supp μ^∞ ≠ ∅ and dist(0,supp μ^∞) ≥ 1, one more dilation gives dist = 1. We take this measure as μ_j.

**(6.2) Limit.** By Corollary (2.2) μ_j(B(0,3L)) ≥ δ_0. After rotations we may assume F_j(0) = e for all j, and after passing to a subsequence μ_j → μ_0 ≠ 0 weakly. By Lemma 4 and Proposition 6 μ_0 = c_0𝓗^k|_Π, Π ⟂ e, and F_j → F_0 = ±e. Let z_j ∈ G_j, |z_j| = 1. If a limit point of z_j were not in Π, then |F_0| = 1 near it, a contradiction to Lemma 4. So dist(0,Π) ≤ 1, and it is ≥ 1 because μ_0(B(0,1)) = 0. Hence Π = {x·e = −1} and z_j → −e. **From now on we translate everything by e:** p := e is the point with F_j(p) = e, dist(p,G_j) = 1, and with h = x·e, x = y+he, μ_j → 𝔽 := c_0𝓗^k|_{h=0}, z_j → 0.

Let 𝖽 be a metric for the weak convergence on the compact set of all Λ_d-nice measures with exponents in [k−½,k].

**(6.3)** There is η_1 = η_1(d) > 0 with the following property. Let μ be reflectionless, Λ_d-nice, |F| ≤ 1, for an exponent in [k−η_1,k], and 𝖽(μ,𝔽) < η_1. Then in A_1 = {|x| ≤ 100, |h| ≥ 1/100} there are no points of supp μ, and |F−sgn(h)e| ≤ 1/100 there. (Otherwise there is a sequence that converges to 𝔽, in contradiction to Lemma 4.) We also take η_1 < 𝖽(0,𝔽).

**(6.4) Harnack.** Let q_j = 1−F_j·e ≥ 0. Off G_j, ΔF_j = ∇div F_j = ε_j∇V_j, and |∇V_j(x)| ≤ C∫|x−y|^{−s_j−2}dμ_j ≤ C dist(x,G_j)^{−2}. So for a ball with B(x,2r)∩G_j = ∅: sup_{B(x,r)}q_j ≤ C_H(inf_{B(x,r)}q_j+ε_j). Along a chain of ν such balls: q_j ≤ C_H^ν(q_j(start)+νε_j). Note q_j(p) = 0.

**Lemma 7.** There is θ_0 = θ_0(d) > 0 such that for every η ∈ (0,η_1) and all j ≥ j_0(η): 𝖽((μ_j)_{z,r},𝔽) < η for all z ∈ G_j with |z| ≤ ε_j^{−θ_0} and all r ∈ [ε_j^{θ_0},ε_j^{−2θ_0}].

*Proof.* Put T_j = ε_j^{−2θ_0}. *(a) z = z_j, 1 ≤ r ≤ T_j.* For r in a bounded interval [1,R] the claim is true for large j, since z_j → 0, μ_j → 𝔽 and 𝔽_{0,r} = 𝔽 up to the factor r^{ε_j}. Let R_j be the supremum of all R ≤ T_j such that the claim holds for all r ∈ [1,R]; so R_j → ∞. Suppose R_j < T_j for infinitely many j. Then 𝖽((μ_j)_{z_j,R_j},𝔽) = η by continuity in r. Let ν be a weak limit of ν_j = (μ_j)_{z_j,R_j}; 𝖽(ν,𝔽) = η, so ν ≠ 0. By (6.3) the points z_j+re, 1 ≤ r ≤ R_j, can be joined to p by a chain of at most C(1+log R_j) balls as in (6.4) (radii comparable to r). So q_j(z_j+re) ≤ CR_j^{C_1}ε_j ≤ Cε_j^{1−2C_1θ_0} → 0, if θ_0 is small. Hence F_ν(te)·e = 1 for 0 < t ≤ 1 (near te the fields converge by (6.3)), and by Proposition 6 ν = c_0𝓗^k|_{h=h′}. If h′ ≠ 0, then ν_{0,t} → 0 as t → 0; but 𝖽(ν_{0,t},𝔽) ≤ η < 𝖽(0,𝔽) for t ≤ 1. So h′ = 0 and ν = 𝔽, a contradiction to 𝖽(ν,𝔽) = η.

*(b) General z.* |z−z_j|/T_j → 0 uniformly; so, by (a) for all η′ > 0, sup{𝖽((μ_j)_{z,r},𝔽): |z| ≤ ε_j^{−θ_0}, κT_j ≤ r ≤ T_j} → 0 for every fixed κ > 0. If the claim fails for infinitely many j, choose z = z′_j for which it fails and let r_j ∈ [ε_j^{θ_0},T_j] be the infimum of all ϱ such that 𝖽((μ_j)_{z′_j,r},𝔽) < η for r ∈ [ϱ,T_j]. By continuity in r, 𝖽((μ_j)_{z′_j,r_j},𝔽) = η, and T_j/r_j → ∞. By (a), by the first sentence of (b) and by (6.3) for the scales r ≥ r_j at z′_j, the points z′_j+re, r_j ≤ r ≤ T_j, can be joined to p by a chain of at most C(1+log(T_j/r_j)+log T_j) ≤ C(1+θ_0 log(1/ε_j)) balls (up to the height T_j over z_j, then to z′_j+T_je, then down). So q_j(z′_j+r_je) ≤ Cε_j^{1−C_1θ_0} → 0 for small θ_0. For a weak limit ν of (μ_j)_{z′_j,r_j} we get F_ν(e) = e, hence ν = c_0𝓗^k|_{h=h′} by Proposition 6. Since 0 belongs to the supports of the rescaled measures, Lemma 4 gives 0 ∈ supp ν (otherwise |F_ν| = 1 near 0). So h′ = 0, ν = 𝔽, a contradiction. ∎

## 7. The first order deviation is O(ε_j)

From now on e, h, y are as in (6.2), and r_j, g_j, m_j, N_j, q_j are the quantities of §4 and (6.4) for F_j. o(1) means a quantity that tends to 0 as j → ∞, uniformly in the other variables. Note 0 ≤ g_j ≤ 1−F_{j,e}² ≤ 1.

**Lemma 8.** Let y_0 ∈ e^⊥, φ(y) = exp(−(1+|y−y_0|²)^{1/2}), H ≥ 1, τ ≥ 1. Then

∫_{−H}^{τ−1}∫g_jφ dy dh ≤ Ce^{C(H+τ)}{∫_{τ−1}^{τ}∫g_jφ dy dh+ε_j}.

*Proof.* Let t = h+H+1, λ = (2k)^{1/2}, ζ(h) = t_+³e^{λt}χ(h) with a smooth χ, χ = 1 for h ≤ τ−1, χ = 0 for h ≥ τ. Use (4.3) with χ replaced by ζ(h)φ(y). Lemma 5(i) for the measure translated by y_0 bounds the right side by Cε_je^{C(H+τ)}. On the left |N_j:D²φ| ≤ kg_jφ, as |D²φ| ≤ φ. For h ≤ τ−1, ζ″ = (6t_++6λt_+²+λ²t_+³)e^{λt} ≥ 2kζ. Hence k∫_{h≤τ−1}∫g_jφζ ≤ ∫_{τ−1}^τ∫g_jφ(|ζ″|+kζ)+Cε_je^{C(H+τ)}. On [−H,τ−1] we have ζ ≥ 1. ∎

Put Y_j = 4log(1/ε_j).

**Lemma 9.** (i) sup{|h(z)|: z ∈ G_j, |y(z)| ≤ 3Y_j, |z| ≤ ε_j^{−θ_0}} → 0. (ii) For all H, R there is C_{H,R} with ∫_{|h|≤H,|y|≤R}g_jdx ≤ C_{H,R}ε_j for all j ≥ j(H,R).

*Proof.* By Lemma 7 (for every η) and Lemma 4 there are η_j → 0 such that for all z ∈ G_j with |z| ≤ ε_j^{−θ_0} and r ∈ [½,ε_j^{−θ_0}] and in the region A_{z,r} = {|x−z| ≤ 100r, |h−h(z)| ≥ η_jr}

(7.1) A_{z,r}∩G_j = ∅ and |F_j−sgn(h−h(z))e| ≤ η_j on A_{z,r}; and every ball B(x,η_jr) with |x−z| ≤ 100r, h(x) = h(z), contains points of G_j.

(For fixed η′ > 0 in place of η_j this follows for large j from Lemma 7 and Lemma 4 by contradiction, as in (6.3); then let η′ → 0 slowly.) With z = z_j → 0 it follows that |h(z)| ≤ C(η_jY_j+o(1)) for z ∈ G_j, |y(z)| ≤ 8Y_j, |z| ≤ ε_j^{−θ_0}. Let τ_j = 2+C_2η_jY_j with C_2 so large that this is ≤ τ_j/8 for large j. Then e^{Cτ_j} = ε_j^{−o(1)}.

*Step 1.* For |y| ≤ 7Y_j, τ_j−1 ≤ h ≤ 4τ_j the point x = y+he has distance ≥ cτ_j from G_j; it can be joined to p by C(1+log(Y_j+τ_j)) balls as in (6.4) (from p up to the height Y_j+τ_j, horizontally, down). So q_j(x) ≤ (Y_j+τ_j)^{C}ε_j = ε_j^{1−o(1)}. For |y_0| ≤ 4Y_j the part |y−y_0| > 3Y_j of ∫g_jφdy is at most Ce^{−2Y_j} ≤ ε_j². So by (4.4) and Lemma 8 with τ = τ_j, H = 4τ_j

(7.2) ∫_{|h|≤4τ_j}∫g_jφ dy dh ≤ ε_j^{1−o(1)} for |y_0| ≤ 4Y_j.

*Step 2.* Let |y(x)| ≤ 3Y_j+1, |h(x)| ≤ 3τ_j, ϱ = dist(x,G_j) ≥ ½, and let z ∈ G_j be a nearest point. By the last part of (7.1) with r = ϱ, |h(x)−h(z)| ≥ (1−o(1))ϱ. So by (7.1) F_j is close to σe on B(x,¼) with one sign σ. Then q = 1−σF_j·e ≥ 0, |Δq| ≤ Cε_j there, and by the mean value property, (4.4) and (7.2) with y_0 = y(x), q ≤ C(∫_{B(x,1/4)}q+ε_j) ≤ ε_j^{1−o(1)} on B(x,1/8). So also |F_{j,⊥}|² ≤ g_j ≤ ε_j^{1−o(1)} at x.

*Step 3.* Let h_* = 2τ_j and a_±(y) = u_j(y±h_*e), |y| ≤ 3Y_j. By Step 2 |∇_ya_±| ≤ ε_j^{1/2−o(1)}, so a_±(y) = a_±(0)+o(1). Let z = y+h(z)e ∈ G_j, |y| ≤ 3Y_j, |z| ≤ ε_j^{−θ_0}. By (7.1) with r = 1 and |F_j| ≤ 1, u_j(z±e) = u_j(z)+1+o(1). The points z±te, 1 ≤ t ≤ 5τ_j/2, have distance ≥ ½ from G_j by (7.1) with r = t, so by Step 2 ±∂_hu_j = 1+O(ε_j^{1−o(1)}) there, and u_j(z±te) = u_j(z)+t+o(1). Hence a_+(y) = u_j(z)+h_*−h(z)+o(1), a_−(y) = u_j(z)+h_*+h(z)+o(1), and h(z) = ½(a_−(0)−a_+(0))+o(1). For z = z_j → 0 the left side is o(1). This proves (i).

*Step 4.* By (i) and Lemma 7, for |y| ≤ 2Y_j and 1 ≤ h ≤ 3Y_j the point y+he has distance ≥ ch from G_j (j large). So for |y| ≤ 2Y_j, 1 ≤ h ≤ H it can be joined to p by C_H(1+log(1+|y|)) balls as in (6.4) (from p up to the height 1+|y|, horizontally, down), and q_j ≤ C_H(1+|y|)^{C_H}ε_j there. With y_0 = 0 the part |y| > 2Y_j of ∫g_jφdy is ≤ ε_j². Hence ∫_1^H∫g_jφ dy dh ≤ C_Hε_j, and by Lemma 8 with τ = 2, ∫_{−H}^1∫g_jφ dy dh ≤ C_Hε_j. ∎

## 8. The limit and the end of the proof

**Limits.** By Lemma 9(ii), after passing to a subsequence, g_j/ε_j → 𝔤, r_j/ε_j → 𝔯 and (N_j)_{ab}/ε_j → 𝔑_{ab} weakly as measures on ℝ^d; 𝔤, 𝔯 ≥ 0, |𝔑| ≤ C𝔤. The functions m_j/√ε_j are bounded in L²_loc, since |m_j|² ≤ g_j; let them converge weakly to 𝔪.

*(a) Off the hyperplane.* Let A ⊂ {h > 0} or A ⊂ {h < 0} be compact, σ = sgn h, b_j = σF_j. For large j, A has a neighbourhood with a fixed distance from G_j, b_j → e there, and q_j = 1−b_j·e ≥ 0 satisfies Δq_j = O(ε_j), ∫q_j = O(ε_j) (by (4.4)). So q_j = O(ε_j) with all derivatives, and |b_{j,⊥}|² ≤ 1−(b_j·e)² ≤ 2q_j = O(ε_j); Δb_j = σε_j∇V_j = O(ε_j) with all derivatives. For a subsequence q_j/ε_j → Q and b_{j,⊥}/√ε_j → w, with all derivatives, locally uniformly on {h ≠ 0}. From curl b_j = 0: ∂_hb_{j,⊥} = −∇_yq_j = O(ε_j), so ∂_hw = 0, and D_yw is symmetric. From div b_j = σε_jV_j: div_yb_{j,⊥} = σε_jV_j+∂_hq_j = O(ε_j), so div_yw = 0. So on each side w = w_±(y), with div w_± = 0 and Dw_± symmetric. Moreover r_j = ½(1−|b_j|²) = q_j−½q_j²−½|b_{j,⊥}|², so 𝔯 = Q−½|w|² ≥ 0, 𝔤 = 𝔯+|w|², 𝔑 = w⊗w+𝔯I and 𝔪 = w on {h ≠ 0}.

*(b) No mass on {h = 0}.* Divide (4.3) by ε_j and use Lemma 5(ii); X = ∇_yχ has no e-component. For all χ ∈ C_c^∞(ℝ^d)

(8.1) ∫∂_h²χ d𝔤+∫D_y²χ:d𝔑 = p.v.∫∂_hχ h^{−1}dx = −∫log|h| ∂_h²χ dx.

Take χ = ζ(h)φ(y), φ ≥ 0, and let 𝔤_φ, 𝔑_φ be the images on ℝ_h of φ𝔤 and of D²φ:𝔑. Then (𝔤_φ+(∫φ)log|h|)″ = −𝔑_φ is a locally finite measure. So 𝔤_φ+(∫φ)log|h|dh has a continuous density, 𝔤_φ({0}) = 0, and 𝔤({h = 0}) = 0. Hence also 𝔯 and 𝔑 have no mass on {h = 0}, and the formulas in (a) hold for them as measures on ℝ^d, with densities in L¹_loc(ℝ^d).

*(c) w is the same on both sides.* Divide the second equation in (4.2) by √ε_j: ∫(m_j·b/√ε_j)∂_hχdx = O(√ε_j), because |N_j| ≤ Cg_j. So ∂_h𝔪 = 0 in 𝒟′(ℝ^d), and w_+ = w_− =: w(y) on ℝ^k.

**The equation.** Insert (a) in (8.1). As w does not depend on h, ∫|w|²∂_h²χdx = 0; and ∫log|h|Δ_yχdx = 0. So with 𝔥 := 𝔯+log|h| ∈ L¹_loc(ℝ^d)

∫𝔥Δχdx = −∫w_aw_b∂_a∂_bχdx = −∫|D_yw|²χdx,

since ∂_a∂_b(w_aw_b) = ∂_a(w_b∂_bw_a) = ∂_aw_b∂_bw_a+w_b∂_b div w = |D_yw|² by div w = 0 and the symmetry of Dw. So

(8.2) Δ𝔥 = −|D_yw(y)|² in 𝒟′(ℝ^d), 𝔥 ≥ log|h| a.e.

In particular 𝔥 is smooth (after a change on a null set).

**Contradiction.** The components of w are harmonic on ℝ^k (div w = 0, Dw symmetric), so f := |D_yw|² is subharmonic on ℝ^k. Suppose f ≢ 0. Then there are R_1, c_1 > 0 with ⨍_{|y|<R}f dy ≥ c_1 for R ≥ R_1. By (8.2) and Green's formula in B(0,R) (d ≥ 3), the mean of 𝔥 over ∂B(0,R) is 𝔥(0)−c_d∫_{B(0,R)}(|x|^{2−d}−R^{2−d})f dx ≤ 𝔥(0)−cc_1R² for large R. But it is at least the mean of log|h|, which is ≥ log R−C. This is impossible for large R. So f ≡ 0 and 𝔥 is harmonic on ℝ^d. The negative part satisfies ⨍_{B(0,R)}𝔥^− ≤ ⨍_{B(0,R)}(log|h|)^− ≤ C/R, so ⨍_{B(0,R)}|𝔥| ≤ 𝔥(0)+C, and by the gradient estimate for harmonic functions 𝔥 is constant. This contradicts 𝔥 ≥ log|h| as |h| → ∞. ∎ (Theorem Y)

**Proof of Corollary Y′.** The reduction on the sheet N047 (Eiderman–Nazarov; Jaye–Nazarov): if for some s ∈ (1,d−1) the only nice reflectionless measure is 0, then the maximum principle holds for s. ∎

## 9. Remarks, attack points, text for the sheets

**R1 (check on the model).** For the constant density on {h = 0} and s = k−ε: F = c|h|^ε sgn(h)e. With c = 1 this gives r/ε → −log|h|, w = 0, 𝔥 = 0: a solution of (8.2) that violates 𝔥 ≥ log|h| for |h| > 1. This is the whole reason for the theorem: |F| cannot stay below its value at one point. The model also confirms Lemma 5(ii): here 𝒮(X) = ½∫|h|^{2ε}∂_hX_e dx = −ε∫|h|^{2ε−1}sgn(h)X_e dx, and 𝒮(X)/ε → −p.v.∫X_e h^{−1}dx.

**R2 (relation to the bound C*(d,s) ≥ c/(d−1−s) on the sheet N047).** The density |y|^{−ε} on the hyperplane has growth s, |F| ~ 1 off the plane, and a field of size O(ε) on its support. So quantitative constants must blow up. There is no contradiction to Theorem Y, which is about the field exactly 0.

**R3 (other integers).** For k ≤ d−2 and s = k−ε the divergence of F is (d−1−s)V with d−1−s not small, the strong maximum principle for |F| fails, and Proposition 6 has no analogue. So only the integer d−1 is covered. (To the right of the integers 2 ≤ n ≤ d−2 see constructor_Z.md.)

**R4 (by-product for s = d−1).** Proposition 6: a nonzero reflectionless measure for the (d−1)-Riesz transform with μ(B(x,r)) ≤ Cr^{d−1} (no lower bound) is flat if |F| attains its supremum off supp μ. For AD-regular measures flatness is known without this assumption (sheet N051, Theorem A).

**Where to attack.**
1. Lemma 3: the induction (2.1); the constants L, δ_0 must not depend on ε.
2. Lemma 5(i): |K̄_ρ| ≤ |K| for s < d−1 (spheres through the singularity), and the use of ⟨X·F⟩ = 0; Lemma 5(ii): the interchange of limits.
3. Proposition 6, Step 2 (blow-up at a touching point without lower density) and Step 4 (the ODE across supp μ).
4. Lemma 7: number of Harnack balls against the power ε^{1−C_1θ_0}; the position h′ of the limit plane.
5. Lemma 9: τ_j = 2+C_2η_jY_j with an unknown rate η_j → 0; e^{Cτ_j} = ε_j^{−o(1)}; Step 3 (heights tend to 0 over the distance log(1/ε_j)).
6. §8(b), (c): no concentration on the hyperplane; w_+ = w_−.

**Credit.** Strong maximum principle for |∇u| and the equation div(2∇u⊗∇u−|∇u|²I) = 0 for s = d−1: Jaye–Nazarov (d = 2) and the paper "Flat" of this project (AD-regular measures); touching balls: Vihtilä, Nazarov–Tolsa–Volberg. New as far as we can tell: Lemma 3, Lemma 5 for s < d−1, Proposition 6 without lower density, the passage across supp μ by (4.3), and Theorem Y.

**Text for the sheet N052 (a):** "**Theorem.** Let d ≥ 3. There is η = η(d) > 0 such that for d−1−η < s < d−1 every reflectionless measure for the s-Riesz transform with μ(B(x,r)) ≤ r^s is 0. So for d = 3 the question is open only for 4/3+η_3 ≤ s ≤ 2−η." **N047:** "The maximum principle holds for these s; the best constant is at least c/(d−1−s) there."
