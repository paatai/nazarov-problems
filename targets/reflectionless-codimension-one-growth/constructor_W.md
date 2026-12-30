Curated by Paata Ivanisvili

# Constructor text W: reflectionless measures of codimension one, growth condition only

Problem N052, exponent s = d−1. Written 30 December 2026, from 02:40 PT. **Status: claim, not checked by a second reader.**

## 0. Statement

d ≥ 3, k = d−1, K(v) = v|v|^{−d}. Measures, *nice*, *reflectionless*, the field F: as in `paper/reflectionless-below-codimension-one` (called [Y]), Sections 1.1 and 2, for the exponent s = k (ε = 0).

**Theorem W.** Let μ ≠ 0 satisfy μ(B(x,r)) ≤ Λ r^{d−1} for all balls, and let μ be reflectionless for the (d−1)-Riesz transform. Then μ = c 𝓗^{d−1}|_Π with a hyperplane Π and a constant c > 0.

No lower bound for the density is assumed, and no condition on |F|. Known before (this project): AD-regular measures (`paper/flat-reflectionless-measures`), and nice measures for which |F| attains its supremum off the support ([Y], Theorem 3). The statement would answer Question 4.10 of Tolsa's survey (ICM 2026) for n = d−1. For d = 2 it is known and easy (the square of the Cauchy transform is a bounded entire function).

## 1. Facts that are used

They are in [Y] and were verified by a hostile audit and a blind reconstruction (constructor_Z2.md). ω_d is the area of the unit sphere, G = supp μ, C depends only on d. Every nice μ ≠ 0 has 0 < M = ess sup|F| < ∞; dividing μ by M we may assume M = 1. Let 𝒞 be the class of all nice reflectionless μ ≠ 0 with |F| ≤ 1 almost everywhere.

- **(F1)** Every μ ∈ 𝒞 is Λ_d-nice, Λ_d = C_0(d) ([Y], Lemma 2.2). 𝒞 is invariant under rotations, translations and μ ↦ μ_{z,ρ}, μ_{z,ρ}(A) = ρ^{−k}μ(z+ρA); the field of μ_{z,ρ} is F(z+ρ·). Off G the field is harmonic, div F = ω_d μ, curl F = 0, F = ∇u with a Lipschitz function u.
- **(F2)** *No dust* ([Y], Lemma 3.1, Corollaries 3.2, 3.3). There are L ≥ 8 and δ_0 ∈ (0,¼): if z ∈ G and μ(B(z,Lr)) ≤ δ_0 r^k, then |F^>_{z,r}| < ¼ on B(z,r), where F^>_{z,r} = F − ∫_{B(z,3r)}K(·−y)dμ(y). If x ∉ G, |F(x)| ≥ ½ and ϱ = dist(x,G), then μ(B(x,3Lϱ)) ≥ δ_0ϱ^k. |F| ≤ ½ almost everywhere on G. So sup|F| over ℝ^d∖G is the essential supremum.
- **(F3)** *Limits* ([Y], Lemma 4.1). If μ_j ∈ 𝒞 and μ_j → μ ≠ 0 weakly, then μ ∈ 𝒞 and F_j → F in L¹_loc(ℝ^d). If A ⊂ ℝ^d∖G is compact and |F| > ½ on A, then A∩G_j = ∅ for large j, and F_j → F uniformly on A with all derivatives.
- **(F4)** *Stress tensor* ([Y], Lemma 5.1 (i), ε = 0). ∫(F⊗F−½|F|²I):DX dx = 0 for all Lipschitz fields X with compact support.
- **(F5)** ([Y], Lemma 6.1.) If μ ∈ 𝒞 and |F(p)| = 1 for some p ∉ G, then μ = (2/ω_d)𝓗^k|_Π, Π ⊥ F(p), and |F| = 1 almost everywhere.

*Components.* For a unit vector e write x = y+he, y ⊥ e, F_e = F·e, F_⊥ = F−F_e e, and

 r = ½(1−|F|²) ≥ 0, g = r+|F_⊥|², N = F_⊥⊗F_⊥+rI on e^⊥, m = F_eF_⊥.

(F4) with X = ∇_yχ−(∂_hχ)e and X = χb gives, for every constant a, every χ ∈ C²_c with Lipschitz second derivatives, and every constant b ⊥ e ([Y], (5.4), (5.5); constants a may be subtracted from r because ∫Δχ = 0 and ∫∇χ = 0):

 (1.1) ∫[g ∂_h²χ+N:D_y²χ]dx = 0, that is, ∫(r−a)Δχ dx+∫[|F_⊥|²∂_h²χ+(F_⊥⊗F_⊥):D_y²χ]dx = 0,
 (1.2) ∫[(m·b)∂_hχ+(F_⊥·b)(F_⊥·∇_yχ)+(r−a) b·∇_yχ]dx = 0.

Moreover |N:A| ≤ k|A|g for symmetric A (operator norm), N ≥ 0, and with q = 1−|F_e|: ½q ≤ g ≤ 2q ([Y], (5.6)).

- **(F6)** *A small mean value of r excludes degenerate limits.* Let μ_j ∈ 𝒞, 0 ∈ G_j, and let the mean of r_j over B(0,1) be at most ¼ for all j. Then every weak limit μ of a subsequence is ≠ 0. If moreover 0 ∉ G = supp μ, then |F(0)| ≤ ½.
 *Proof.* If μ_j → 0 weakly, then μ_j(B(0,L)) ≤ δ_0 for large j, so |F_j^>| < ¼ on B(0,1) by (F2) with r = 1, and ∫_{B(0,1)}|F_j−F_j^>|dx ≤ Cμ_j(B(0,3)) → 0. Since r ≥ ½(1−|F|), the mean of r_j is at least ½(1−¼)−o(1) = ⅜−o(1), a contradiction. The second assertion is (F3) for a small closed ball A about 0. ∎

## 2. An estimate across the support

**Lemma 1.** Let e be a unit vector, H, R ≥ 1. With ϱ_0 = (H+R²+2)^{1/2} and a constant C = C(d,H,R), for every μ ∈ 𝒞

 ∫_{|y|≤R, −H≤h≤1/2} g dx ≤ C ∫_{|y|≤ϱ_0, 1/2≤h≤1} g dx.

*Proof.* Let a = H+R²+1, t = h+a−|y|², ψ(t) = t_+³e^{4kt}, and χ = ψ(t)χ_0(h) with a smooth χ_0, 0 ≤ χ_0 ≤ 1, χ_0 = 1 for h ≤ ½, χ_0 = 0 for h ≥ 1. On supp χ we have −a ≤ h ≤ 1 and |y|² ≤ h+a, so χ has compact support. For h ≤ ½

 ∂_h²χ = ψ″, D_y²χ = 4ψ″ y⊗y−2ψ′I.

Since N ≥ 0 and tr N = |F_⊥|²+kr ≤ kg, we get g∂_h²χ+N:D_y²χ ≥ g(ψ″−2kψ′). With λ = 4k, ψ″−λψ′ = (6t_++3λt_+²)e^{λt} ≥ 0, so 2kψ′ ≤ ½ψ″, and the integrand in (1.1) is at least ½gψ″ ≥ 0 for h ≤ ½. For ½ ≤ h ≤ 1 it is at most Cg in modulus, and there |y| ≤ ϱ_0. So (1.1) gives ½∫_{h≤1/2}gψ″dx ≤ C∫_{|y|≤ϱ_0, 1/2≤h≤1}g dx. If |y| ≤ R and −H ≤ h ≤ ½, then t ≥ 1 and ψ″ ≥ 6. ∎

(The point: a level surface of t is a graph over e^⊥, and for such surfaces the term with y⊗y has the good sign, whatever its slope is. No information on G is needed.)

## 3. Near a maximum of |F| everything is almost constant

Let 𝔉 = (2/ω_d)𝓗^k|_{h=0}; its field is sgn(h)e.

**Lemma 2.** Let μ_j ∈ 𝒞, μ_j → 𝔉 weakly, and let p_j → e be points with F_j(p_j) = (1−δ_j)e, δ_j > 0. (So δ_j → 0 by (F3).) Then r_j/δ_j → 1 and |F_{j,⊥}|²/δ_j → 0 in L¹_loc(ℝ^d).

*Proof.* (a) *Bounds.* The function q_j = 1−F_j·e is ≥ 0, and it is harmonic off G_j. Every compact subset of {h > 0} is disjoint from G_j for large j, by (F3). So Harnack's inequality along chains of balls gives q_j ≤ C_A δ_j on every compact A ⊂ {h > 0}, for j ≥ j(A). There g_j ≤ 2q_j. By Lemma 1, ∫_A g_j dx ≤ C_A δ_j for every compact A ⊂ ℝ^d and large j. After passing to a subsequence, weakly as measures on ℝ^d, g_j/δ_j → 𝔤, r_j/δ_j → 𝔯 ≥ 0, N_j/δ_j → 𝔑, and m_j/√δ_j → 𝔪 weakly in L²_loc (because |m_j|² ≤ g_j).

(b) *Off the hyperplane.* On compact subsets of {h ≠ 0} put b_j = σF_j, σ = sgn h. For large j, q = 1−b_j·e ≥ 0 is harmonic there and ∫q ≤ 2∫g_j = O(δ_j). So q/δ_j → Q, and b_{j,⊥}/√δ_j → w since |b_{j,⊥}|² ≤ 2q, locally uniformly with all derivatives (subsequence). From curl b_j = 0 and div b_j = 0: ∂_h b_{j,⊥} = −∇_y q = O(δ_j), div_y b_{j,⊥} = ∂_h q = O(δ_j). So ∂_hw = 0, div_y w = 0, D_yw is symmetric. Moreover 𝔯 = Q−½|w|², 𝔤 = 𝔯+|w|², 𝔑 = w⊗w+𝔯I, 𝔪 = w on {h ≠ 0}.

(c) *No mass on {h = 0}.* By (1.1), ∫∂_h²χ d𝔤+∫D_y²χ:d𝔑 = 0. For χ = ξ(h)φ(y), φ ≥ 0, this says that the second derivative of the image of φ𝔤 under x ↦ h is a locally finite measure. So this image has a continuous density, 𝔤({h=0}) = 0, and the formulas in (b) hold on ℝ^d with densities in L¹_loc(ℝ^d).

(d) *w is the same on both sides.* Divide (1.2) by √δ_j. The terms with F_⊥⊗F_⊥ and r are O(√δ_j). So ∫(𝔪·b)∂_hχ dx = 0, hence ∂_h𝔪 = 0 on ℝ^d and w = w(y).

(e) *Equation.* As w does not depend on h, ∫|w|²∂_h²χ dx = 0. So (1.1) gives ∫𝔯Δχ dx = −∫w_aw_b∂_a∂_bχ dx = −∫|D_yw|²χ dx, because ∂_a∂_b(w_aw_b) = |D_yw|² for div_yw = 0 and D_yw symmetric. So Δ𝔯 = −f(y) in the sense of distributions on ℝ^d, f = |D_yw|², and 𝔯 is smooth and ≥ 0.

(f) *Liouville.* The components of w are harmonic on ℝ^k, so f is subharmonic on ℝ^k. If f(y_1) > 0, then the mean of f over every ball about y_1 in ℝ^k is at least f(y_1). The mean of 𝔯 over ∂B(y_1,R) is 𝔯(y_1)−c_d∫_{B(y_1,R)}(|x−y_1|^{2−d}−R^{2−d})f dx, and this tends to −∞ as R → ∞. But 𝔯 ≥ 0. So f = 0 and w is constant. Since F_{j,⊥}(p_j) = 0 and p_j → e, w = 0. Now 𝔯 ≥ 0 is harmonic on ℝ^d, so it is constant, and 𝔯 = 𝔯(e) = Q(e) = lim q_j(p_j)/δ_j = 1.

(g) *Conclusion.* So 𝔤 = 𝔯 = 1. Off {h=0} the convergence is locally uniform. Since r_j, g_j ≥ 0 and the limits have no mass on {h=0}, r_j/δ_j → 1 and g_j/δ_j → 1 in L¹_loc(ℝ^d), and |F_{j,⊥}|² = g_j−r_j. The limit does not depend on the subsequence. ∎

**Notation.** Let 𝒴 = 𝒴(μ) = G×(0,∞). For Y = (z,ρ) ∈ 𝒴 let B(Y) = B(z,ρ), let a(Y) be the mean value of r over B(Y), and

 X(Y) = min over unit vectors e and a ∈ ℝ of the mean value over B(Y) of |r−a|+|F_⊥^e|², F_⊥^e = F−(F·e)e.

(The minimum exists. |F_⊥^e| is the distance of F from the line ℝe.) For K ≥ 2 we call Y = (z,ρ) and Y′ = (z′,ρ′) *K-neighbours* if |z−z′| ≤ K max(ρ,ρ′) and K^{−1} ≤ ρ′/ρ ≤ K.

**Lemma 3.** For all K ≥ 2 and κ > 0 there is δ = δ(d,K,κ) > 0 with the following property. If μ ∈ 𝒞 and Y ∈ 𝒴 with a(Y) ≤ δ, then X(Y) ≤ κa(Y), and |a(Y′)−a(Y)| ≤ κa(Y) for all K-neighbours Y′ of Y.

*Proof.* Otherwise there are μ_j ∈ 𝒞 for which this fails at Y_j; by scaling and translation Y_j = (0,1), and a_j := a(Y_j) → 0. By (F6) a subsequence converges to some μ ≠ 0, F_j → F in L¹_loc, and r = 0 almost everywhere in B(0,1). By (F2) B(0,1)∩G is a null set, so |F(p)| = 1 for some p ∉ G, and by (F5) μ is flat with |F| = 1. By (F6) 0 ∈ G. After a rotation μ = 𝔉. By (F3) F_j(e) → e. After rotations of μ_j that tend to the identity, F_j(p_j) = (1−δ_j)e with p_j → e, δ_j ≥ 0. If δ_j = 0, then r_j = 0 almost everywhere by (F5), and F_j = ±e′: nothing fails for this j. So δ_j > 0, and Lemma 2 applies. It gives a_j/δ_j → 1 and X(0,1)/δ_j → 0. For K-neighbours Y_j′ = (z_j′,ρ_j′) of (0,1), z_j′ ∈ G_j, a subsequence of the balls B(Y_j′) converges to a ball, and a(Y_j′)/δ_j → 1. This is a contradiction. ∎

## 4. The excess grows on the way up or on the way down

**Lemma 4.** There are numbers λ ∈ (0,¼), j_0 ∈ ℕ and X_* > 0 that depend only on d with the following property. Let μ ∈ 𝒞, (z,ρ) ∈ 𝒴, X(z,ρ) ≤ X_* and a(z,ρ) ≤ ⅛. Then (i) X(z,λρ) ≤ ¼X(z,ρ), or (ii) X(z_1,2^{−i}ρ) ≥ 4λ^{−d}X(z,ρ) for some z_1 ∈ G∩B(z,ρ/2) and some i ∈ {1,…,j_0}.

*Proof.* Let B_t = B(0,t). The number λ = λ(d) is fixed in (f) below; let M = 4λ^{−d}. Suppose that no j_0, X_* have the property. Then for every j there is μ_j ∈ 𝒞, after scaling and translation with z = 0 ∈ G_j and ρ = 1, such that X_j := X(0,1) ≤ 1/j, a(0,1) ≤ ⅛, and

 (4.1) X(0,λ) > ¼X_j, and X(z_1,2^{−i}) < M X_j for all z_1 ∈ G_j∩B_{1/2} and 1 ≤ i ≤ j.

So X_j > 0. Let (e_j,a_j) be a minimizer in the definition of X(0,1). After rotations e_j = e. As |a_j−a(0,1)| ≤ X_j, a subsequence has a_j → a_∞ ∈ [0,⅛]. Let c_j = (1−2a_j)^{1/2} → c ≥ (¾)^{1/2}. (Note a_j < ½ for large j.)

(a) *The limit is flat in B_1.* By (F6) a subsequence has μ_j → μ ∈ 𝒞, F_j → F in L¹_loc. In B_1 we have r = a_∞ and F_⊥ = 0 almost everywhere, that is, F = ±ce. So in B_1 the Lipschitz function u depends only on h, u′ = ±c and u″ = ω_dμ ≥ 0. Hence u′ has at most one jump, from −c to c. If 0 ∉ G, then |F(0)| = c > ½, which (F6) excludes. So G∩B_1 = {h=0}∩B_1, μ = (2c/ω_d)𝓗^k|_{h=0} in B_1, and F = c sgn(h)e there. By (F3), every compact A ⊂ B_1∖{h=0} is disjoint from G_j for large j, and F_j → F on A uniformly with all derivatives. Every ball about a point of B_1∩{h=0} has positive μ-measure; so for every κ > 0 and large j every point of {h=0}∩B_{1/2} has a distance less than κ from G_j.

(b) *Normalized quantities.* Let b_j = F_j where F_j·e ≥ 0 and b_j = −F_j elsewhere, 𝔭_j = (r_j−a_j)/X_j and w_j = b_{j,⊥}/√X_j. The mean value of |𝔭_j|+|w_j|² over B_1 is 1. On compact subsets of B_1∖{h=0} and for large j the field b_j is ±F_j, so curl b_j = 0 and div b_j = 0. From |F_j|² = 1−2r_j we get c_j²−b_{j,e}² = X_j(2𝔭_j+|w_j|²). So Q_j = (c_j−b_{j,e})/X_j is harmonic and bounded in L¹, w_j is harmonic and bounded in L². For a subsequence Q_j → Q and w_j → w locally uniformly on B_1∖{h=0} with all derivatives, and 𝔭_j → 𝔭 = cQ−½|w|². By Fatou's lemma 𝔭 ∈ L¹(B_1), w ∈ L²(B_1). From ∂_hb_{j,⊥} = ∇_yb_{j,e} and div_yb_{j,⊥} = −∂_hb_{j,e} we get ∂_hw_j = −√X_j∇_yQ_j and div_yw_j = √X_j∂_hQ_j. So ∂_hw = 0, div_yw = 0, and D_yw is symmetric.

(c) *w is the same on both sides.* We divide (1.2) (with a = a_j) by √X_j; note m_j = F_{j,e}F_{j,⊥} = b_{j,e}b_{j,⊥}. For χ ∈ C_c^∞(B_1)
 ∫(b_{j,e} w_j·b)∂_hχ dx = −√X_j∫[(w_j·b)(w_j·∇_yχ)+𝔭_j b·∇_yχ]dx → 0.
Since b_{j,e} → c in L²(B_1) and w_j → w weakly in L²(B_1), ∫(w·b)∂_hχ dx = 0. So w = w(y) on B_1, and the components of w are harmonic for |y| < 1.

(d) *No concentration on {h=0} in B_{1/2}.* Let τ = 2^{−i} with i ≥ 3 fixed, and j ≥ i large. Cover {|h| < τ/4, |x| < ½−τ} by at most Cτ^{−k} balls B(z_l,τ), z_l ∈ G_j∩B_{1/2}, with bounded overlap; this is possible by (a). By (4.1) there are e_l, a_l such that the mean of |r_j−a_l|+|F_{j,⊥}^{e_l}|² over B(z_l,τ) is at most M X_j. The set A_l = B(z_l,τ)∩{τ/4<|h|<τ/2} has measure at least cτ^d. Taking means over A_l,
 |a_l−a_j| ≤ C M X_j+Cτ^{−d}∫_{A_l}|r_j−a_j|dx.
On A_l we have |F_j| ≥ ½. So the distance t_l of the lines ℝe_l and ℝe (as the distance of their unit vectors up to sign) satisfies t_l² ≤ C(|F_{j,⊥}^{e_l}|²+|F_{j,⊥}^{e}|²) at every point of A_l, and hence t_l² ≤ C M X_j+Cτ^{−d}∫_{A_l}|F_{j,⊥}|²dx. As |F_{j,⊥}^{e}| ≤ |F_{j,⊥}^{e_l}|+t_l, integration over B(z_l,τ) and summation over l give
 ∫_{|h|<τ/4,|x|<1/2−τ}(|r_j−a_j|+|F_{j,⊥}|²)dx ≤ C M τ X_j+C∫_{τ/4<|h|<τ/2,|x|<3/4}(|r_j−a_j|+|F_{j,⊥}|²)dx.
We divide by X_j and let j → ∞; on the set on the right the convergence in (b) is uniform. So
 limsup_j∫_{|h|<τ/4,|x|<1/2−τ}(|𝔭_j|+|w_j|²)dx ≤ C M τ+C∫_{τ/4<|h|<τ/2,|x|<3/4}(|𝔭|+|w|²)dx.
The right side tends to 0 as τ = 2^{−i} → 0, because 𝔭 ∈ L¹(B_1) and w ∈ L²(B_1). Therefore 𝔭_j → 𝔭 in L¹(B_t) and w_j → w in L²(B_t) for every t < ½.

(e) *Equation.* We divide (1.1) (with a = a_j) by X_j and let j → ∞. By (d), for χ ∈ C_c^∞(B_{1/2}), ∫𝔭Δχ dx+∫[|w|²∂_h²χ+(w⊗w):D_y²χ]dx = 0. As in Lemma 2 (e), Δ𝔭 = −|D_yw|² in B_{1/2}.

(f) *Conclusion.* By (b), ∫_{B_1}|w|²dx and ∫_{B_1}|𝔭|dx are at most |B_1|. The function w(y) is harmonic, so |w|+|D_yw|+|D_y²w| ≤ C for |y| ≤ ½; then |∇𝔭| ≤ C on B_{1/4}. So the mean of |𝔭−𝔭(0)|+|w−w(0)|² over B_λ is at most C_1λ for all λ ≤ ¼, C_1 = C_1(d). Now fix λ = min{¼,1/(16C_1)}·½. Compare: let a′ = a_j+X_j𝔭(0), and let e′ be the direction of c_je+√X_j w(0). The distance of F_j from the line ℝe′ is at most |b_j−(b_{j,e}/c_j)(c_je+√X_jw(0))| = √X_j|w_j−(b_{j,e}/c_j)w(0)|. By (d), X(0,λ)/X_j is at most the mean over B_λ of |𝔭_j−𝔭(0)|+|w_j−(b_{j,e}/c_j)w(0)|², which tends to the mean of |𝔭−𝔭(0)|+|w−w(0)|² ≤ C_1λ < ¼. This contradicts (4.1). ∎

## 5. End of the proof of Theorem W

Fix λ, j_0, X_* from Lemma 4 and K = max{2^{j_0},4}/λ. *Neighbours* are K-neighbours. For Y, Y′ ∈ 𝒴(μ) let dist(Y,Y′) be the smallest n for which there is a chain Y = Y_0, Y_1, …, Y_n = Y′ of successive neighbours. It is finite: go up from (z,ρ) to a scale ≥ |z−z′|, change the point, go down.

**(5.1) Growth.** Let μ ∈ 𝒞, Y ∈ 𝒴, and suppose that X(Y′) ≤ X_* and a(Y′) ≤ ⅛ for all Y′ with dist(Y,Y′) ≤ 1. Then there is a neighbour Y_1 of Y with X(Y_1) ≥ 4X(Y).
*Proof.* Let Y = (z,ρ) and Y^+ = (z,ρ/λ), a neighbour of Y. Since B(Y) ⊂ B(Y^+), X(Y) ≤ λ^{−d}X(Y^+). Apply Lemma 4 to Y^+. In case (i), X(Y^+) ≥ 4X(Y), and we take Y_1 = Y^+. In case (ii) there is Y_1 = (z_1,2^{−i}ρ/λ), |z_1−z| < ρ/(2λ), with X(Y_1) ≥ 4λ^{−d}X(Y^+) ≥ 4X(Y); and Y_1 is a neighbour of Y. ∎

**(5.2) Change of a in one step.** There is C_2 = C_2(d) such that for neighbours Y, Y′ there is Y″ with dist(Y,Y″) ≤ 3, B(Y)∪B(Y′) ⊂ B(Y″) and |a(Y)−a(Y′)| ≤ C_2X(Y″).
*Proof.* Take Y″ = (z,(K²+K)ρ), and compare a(Y), a(Y′) with the optimal constant for Y″. ∎

**Lemma 5.** There is t_∞ = t_∞(d) > 0 such that for every μ ∈ 𝒞 and Y_0 ∈ 𝒴 with a(Y_0) ≤ t_∞ we have a(Y) ≤ 2a(Y_0) for all Y ∈ 𝒴.

*Proof.* For n ∈ ℕ, t > 0 and ε ∈ (0,1] let 𝒬(n,t,ε) be the statement: *for all μ ∈ 𝒞 and Y_0 ∈ 𝒴 with a(Y_0) ≤ t, |a(Y)−a(Y_0)| ≤ εa(Y_0) if dist(Y_0,Y) ≤ n.* Let t_* > 0 be so small that Lemma 3 holds for K, κ = 1 and all values a ≤ 4t_*, and that 4t_* ≤ min{⅛,X_*}. So

 (5.3) a(Y) ≤ 4t_* implies X(Y) ≤ a(Y) ≤ min{⅛,X_*}.

*Step.* Let n ≥ 20 be even, t ≤ t_*, and let 𝒬(n,t,ε) hold with some ε ≤ 1. Let a_0 := a(Y_0) ≤ t/(1+ε). If dist(Y_0,Y) ≤ n, then a(Y) ≤ (1+ε)a_0 ≤ t; so 𝒬(n,t,ε) can be applied at Y, and we get a ≤ (1+ε)²a_0 ≤ 4a_0 ≤ 4t_* at all pairs at a distance ≤ 2n from Y_0. Let dist(Y_0,Y) ≤ 3n/2+3. All pairs at a distance ≤ n/2−3 from Y satisfy (5.3), so (5.1) can be used n/2−4 times, starting from Y. It gives a pair Y* with 4^{n/2−4}X(Y) ≤ X(Y*) ≤ a(Y*) ≤ 4a_0. So X(Y) ≤ 4^{5−n/2}a_0. By (5.2) along a chain of at most 3n/2 steps, for dist(Y_0,Y) ≤ 3n/2,
 |a(Y)−a_0| ≤ (3n/2)C_2 4^{5−n/2}a_0 =: ε_n a_0.
So 𝒬(n,t,ε) with ε ≤ 1 implies 𝒬(3n/2,t/(1+ε),ε_n) (if ε_n ≤ 1).

*Iteration.* Choose an even n_0 ≥ 20 so large that ε_n ≤ 1 for all n ≥ n_0. Let κ = 2^{1/n_0}−1 and t_0 = min{t_*,½δ(d,K,κ)} with δ from Lemma 3. Along a chain of at most n_0 steps from Y_0 with a(Y_0) ≤ t_0, Lemma 3 gives a ≤ (1+κ)^{n_0}a(Y_0) = 2a(Y_0) ≤ δ(d,K,κ), step by step; and a ≥ 0. So 𝒬(n_0,t_0,1) holds. Let n_{i+1} be the largest even number ≤ 3n_i/2 (so n_{i+1} ≥ 5n_i/4) and t_1 = t_0/2, t_{i+1} = t_i/(1+ε_{n_{i−1}}) for i ≥ 1. Then 𝒬(n_i,t_i,ε_{n_{i−1}}) holds for all i ≥ 1. Since Σε_{n_i} < ∞, t_∞ := inf t_i > 0. If a(Y_0) ≤ t_∞, then a(Y) ≤ 2a(Y_0) whenever dist(Y_0,Y) ≤ n_i, for every i. ∎

*Proof of Theorem W.* Let μ be as in the theorem, normalized so that μ ∈ 𝒞 and ess sup|F| = 1. By (F2) there are p_i ∉ G with |F(p_i)| → 1. Let ϱ_i = dist(p_i,G), z_i ∈ G, |z_i−p_i| = ϱ_i. By (F2) the measures μ_{p_i,ϱ_i} have mass at least δ_0 in B(0,3L); let μ′ ≠ 0 be a weak limit. B(0,1) does not meet the supports, so the fields converge near 0, |F′(0)| = 1, and by (F5) |F′| = 1 almost everywhere. So the mean of r over B(p_i,2ϱ_i) tends to 0, and a(z_i,ϱ_i) → 0. Hence there is Y_0 ∈ 𝒴(μ) with a(Y_0) ≤ min{t_∞,t_*}. By Lemma 5, a(Y) ≤ 2t_* for all Y ∈ 𝒴. By (5.3) and (5.1), applied n times from any Y ∈ 𝒴, 4^nX(Y) ≤ X_* for all n. So X(Y) = 0 for all Y ∈ 𝒴.

So in every ball B(z,ρ), z ∈ G, F is parallel to a fixed vector and |F| is constant almost everywhere; for ρ → ∞ we get F = ±ce almost everywhere on ℝ^d with a constant c > 0 (as F ≠ 0). Then u depends only on h, u′ = ±c, and u″ = ω_dμ ≥ 0 is not 0. So u′ jumps once, from −c to c, and μ = (2c/ω_d)𝓗^k|_Π. ∎

## 6. A shorter proof of [Y], Theorem 1 (exponents slightly smaller than d−1)

Let ε_j → 0, s_j = d−1−ε_j, and let μ_j ≠ 0 be nice and reflectionless for s_j. As in [Y], Section 7, first two paragraphs, one may assume that |F_j| ≤ 1, F_j(e) = e, dist(e,G_j) = 1 and μ_j → 𝔉. **Only bounded scales are needed from here on;** [Y], Lemma 7.1, Lemma 8.1 and Lemma 8.2 (i) can be omitted.

(a) q_j = 1−F_j·e ≥ 0, q_j(e) = 0 and |Δq_j| ≤ Cε_j dist(·,G_j)^{−2} off G_j. By Harnack's inequality q_j ≤ C_Aε_j on every compact A ⊂ {h > 0} for large j.

(b) (1.1) now holds up to an error of at most C_χ ε_j ([Y], (5.5) and Lemma 5.1 (i)). The proof of Lemma 1 gives ∫_{|y|≤R, −H≤h≤1/2}g_jdx ≤ C(∫_{|y|≤ϱ_0, 1/2≤h≤1}g_jdx+ε_j). So ∫_Ag_jdx ≤ C_Aε_j for every compact A ⊂ ℝ^d and large j. This is [Y], Lemma 8.2 (ii).

(c) [Y], Section 9 (a) to (c) and (9.3), without change: 𝔥 = 𝔯+log|h| satisfies Δ𝔥 = −|D_yw(y)|² ≤ 0 on ℝ^d and 𝔥 ≥ log|h|, and 𝔥 is smooth.

(d) *End.* The mean of the superharmonic function 𝔥 over ∂B(0,R) is at most 𝔥(0). The mean of log|h| over ∂B(0,R) is log R+c_d. For large R this is a contradiction. (No Liouville theorem, no discussion of |D_yw|².) ∎

## 7. Known and new

Known: everything in Section 1 ([Y], with the credits given there: Jaye and Nazarov for the field, the convergence theorem and the Collapse Lemma); the AD-regular case of Theorem W. New as far as the author can tell: Lemma 1 (test functions supported in a paraboloid), Lemma 3, the dichotomy of Lemma 4 together with the chain argument of Section 5, and Theorem W for measures without a lower density bound. The dichotomy replaces an improvement of flatness; the usual lemma of this kind needs a lower density bound to exclude that energy concentrates near the support, and here such a concentration is used, because it makes the excess larger at a smaller scale.

Theorem W contains the AD-regular case, and its proof does not use `paper/flat-reflectionless-measures`. A literature search has not been made for Theorem W yet.

## 8. Points that a checker should attack

1. Lemma 1 for arbitrary μ ∈ 𝒞 (no closeness to a plane is assumed): the sign of ψ″N:(y⊗y), and tr N ≤ kg.
2. Lemma 2 (c): no mass of 𝔤 on {h=0}; (f): the constant vector w is 0 because F_{j,⊥}(p_j) = 0.
3. Lemma 3: the limit has r = 0 almost everywhere in B(0,1); that G has measure 0 there; (F6).
4. Lemma 4 (a): the plane passes through 0; (d): the covering, the comparison of e_l with e, and that i may be taken arbitrarily large (this is why (4.1) is assumed for all i ≤ j); (f): C_1 does not depend on M, so λ is fixed before M = 4λ^{−d}.
5. Section 5: the order of the choices (λ, M, j_0, X_*, K, C_2, t_*, n_0, t_0), and the use of 𝒬(n,t,ε) at other pairs than Y_0.
6. Whether the class 𝒞 is closed under all limits that are used (bounds Λ_d depend only on |F| ≤ 1).
