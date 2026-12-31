Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/MASS_CONTENTS_FINAL_D.md` (md5 a3f0e7d5b5ecb76c1940522e86187a0e). Valid as it stands; the cosmetic addition F4 of the hostile audit and one sentence on related work are added and marked. Both checks: Theorem 1, Corollaries 2, 3 (the blind reader needs the hypothesis of Corollary 2 only for K = K_i). "BOUND_FINAL_D.md" is in `../../abn-exponent-4/D_bound/`, "DEFECT_FINAL_D.md" in `../../abn-exponent-4/N_noise/`; "MULTIPLIER_FINAL_D.md", "ANY_PARTNER_FINAL_D.md", "FAR_UNION_FINAL_D.md", "NEAR_MIRRORS_FINAL_A.md" are in `../../abn-exponent-5/G_far_unions/` (version 2 files); REFLECTION_RANGES and SHARP_THICKENING are in `../J_reflection_ranges/`, SMALL_PARTS in `../X_extremal_pairs/`. FINITE_CASE.md and the programs code_D/... are not published. See `../AUDIT.md`.

# N131: the exceptional set has at most as many components as the partner; contents by mass in a minimal pair (line D)

**Status.** 30 December 2026. Complete proof, no computer. Quoted: `BOUND_FINAL_D.md` ("[B]": Section 1, 2.1, 2.2, (4.6), (4.7), Lemmas 5, 8), `DEFECT_FINAL_D.md` ("[Dδ]": Lemma 8δ, (4.9δ)). Notation of [B]: Σ = K_1∪…∪K_P (P ≥ 2 clusters with disjoint hulls), h_1 = length of the hull of K_1 ≥ M = max_{i≥2}σ_i, S the partner, F_i = part of F with frequencies in tK_i, 𝓕(t) = 𝓕(t;S,Σ).

**Why it is needed.** Theorem 1(d) of [B] bounds the content of the cluster K_i by A*_+(K_i)·V(g+M)/g·|S|. A*_+ is a supremum over ALL partners. In an induction over pairs one knows A(K_i,Z) ≤ ½|K_i||Z| only if Z has at most as many components as S, but the exceptional set Z_1 in the proof of (d) is not controlled in this respect. Here it is replaced by a set with at most #S components.

Let g = g(0) be the smallest distance of two of the clusters, X = X(0) ≥ g the smallest distance of K_1 from the others, Δ = h_1−M, s = g+M, V = ((X+h_1)/(X+M))^{1/2}, δ = d(S), and (μ_δ as in [Dδ])
 E_δ(y) = min{∫_0^{s}min{y, μ_δ(1+2(a+X−g)/Δ)}da, Vs}, ζ = the largest y with gy ≤ E_δ(y); so ζ ≤ Vs/g = V(0)(g(0)+M)/g(0).

**Theorem 1.** *For every η > 0 there is an open set Z ⊃ S with:*
(a) *Z is a union of finitely many bounded open intervals, and each of them contains a component of S; so Z has at most #S components;*
(b) *|Z| ≤ (ζ+η)|S|;*
(c) *for every ε > 0 there are C, t_0 with |F_i| ≤ Ce^{εt} on ℝ∖Z for i = 1, …, P, t ≥ t_0, F ∈ 𝓕(t).*

**Corollary 2 (contents by mass).** *Let i be fixed and suppose that A(K,Z) ≤ ½|K||Z| for all finite unions K, Z with #K ≤ #K_i, #Z ≤ #S. Then A_η(Σ,S) ≤ ½|K_i|·ζ·|S| uniformly for η ∈ K_i.*

**Corollary 3 (minimal pairs).** *Suppose that A(S,T) ≤ ½|S||T| holds for all pairs with #S+#T < N, and let #S+#T = N. For every grouping of S into P ≥ 2 clusters K_1, …, K_P with disjoint hulls, and for every i,*
 A_y(S,T) ≤ ½|K_i|·V(g+M)/g·|T| ≤ ½|K_i|·((1+h_1/g)(1+h_2/g))^{1/2}·|T| *uniformly for y ∈ K_i* (h_1 ≥ h_2 = M the two largest hulls),
*and V(g+M)/g may be replaced by ζ with δ = d(T). The same for T.* [Corollary 2 with Σ = S and the partner T: #K_i < #S, so #K+#Z < N.]

## 1. The function f and the comparison

For a continuous function φ on ℝ with compact support let P[φ] be its Poisson integral in both half-planes and Λφ = −∂_yP[φ](x+i0) (distribution on ℝ); the Laplacian of P[φ] in ℂ is −2Λφ dx on ℝ. If x ∉ supp φ, then Λφ(x) = −(1/π)∫φ(y)(x−y)^{−2}dy. For v, w ∈ H^{1/2}(ℝ) let ⟨v,w⟩ = (1/2π)∬(v(x)−v(y))(w(x)−w(y))(x−y)^{−2}dxdy = ∫wΛv.

Let r > 0, 0 < κ < g/4 be small, S_a = S+(−a,a), e = ½Δ(X_{S_{2r}}−1) on ℝ∖S_{2r} as in [B], and
 p(x) = ((1+κ)e(x)−(X−g))^+ (x ∉ cl S_{2r}), ẽ = s on cl S_{4r}, ẽ = min{s,p} off cl S_{4r}, **f = ẽ−g+κ.**
So −g+κ ≤ f ≤ M+κ, f = M+κ on cl S_{4r}, f(x) < 0 for large |x|. *In every gap of S_{2r} (bounded or not) p is convex,* because X_{S_{2r}}(x) = 1+(1/π)∫u(y)(x−y)^{−2}dy is convex there ([B], (3.1)).

**Lemma 1.** *Let Ω ≥ 0 be continuous with compact support and ΛΩ ≥ f on ℝ in the sense of distributions. Let w̄ = w̄^1 be the function of [B], 4.3, for k = 1 and a given ε_1 > 0. If ϱ is small enough, then w̄ ≤ πtΩ on ℝ for all t ≥ t_0, F ∈ 𝓕(t).*
*Proof.* (i) *For all x_0: K_ϱ∗Ω(x_0)−Ω(x_0) ≤ −(λ(ϱ)/π)·inf{f(x) : |x−x_0| < ϱ}.* Let c be this infimum. P[Ω](z)+c|Im z| has the Laplacian −2(ΛΩ−c)dx ≤ 0 in the disc |z−x_0| < ϱ; its mean value there is ≤ Ω(x_0), and the mean value of |Im z| is λ/π.
(ii) Let w̄(x_0) > 0. By (4.6) and (4.7) of [B] (the latter for x_0 ∉ S_{3r}: there w̄ = w ≤ α, so α(x_0) > 0), and (1−ϱ/r)^{−2} ≤ 1+κ: K_ϱ∗w̄(x_0)−w̄(x_0) ≥ −λtf_*(x_0)−C, f_* = M on S_{3r}, f_* = min{s,p}−g off S_{3r}. [In (4.7) max{(1+ε)e−X,−g} ≤ p−g.] C does not depend on t, F.
(iii) For small ϱ < r we have f ≥ f_*(x_0)+½κ on (x_0−ϱ,x_0+ϱ) for all x_0: on cl S_{4r} f = M+κ ≥ f_*(x_0)+κ; if x_0 ∈ S_{3r}, the interval lies in S_{4r}; if x_0 ∉ S_{3r}, use that min{s,p} is uniformly continuous off S_{3r}.
(iv) Suppose that w̄−πtΩ has a positive maximum, at x_0 (w̄ is continuous and vanishes for large |x|). Then w̄(x_0) > 0 and K_ϱ∗w̄(x_0)−w̄(x_0) ≤ πt(K_ϱ∗Ω(x_0)−Ω(x_0)) ≤ −λt(f_*(x_0)+½κ). With (ii) ½κλt ≤ C, which is false for large t. ∎

## 2. The least function Ω

For B > 0 let H_B = {v ∈ H^{1/2}(ℝ) : v = 0 off (−B,B)}, and let Ω be the minimizer of ½⟨v,v⟩−∫fv over the v ∈ H_B, v ≥ 0 (it exists and is unique). For all v ∈ H_B, v ≥ 0:
 (2.1) ⟨Ω,v−Ω⟩ ≥ ∫f(v−Ω).

**(2.2) f ≤ ΛΩ ≤ f^+ on (−B,B).** The first inequality: v = Ω+φ, φ ≥ 0 in (2.1). The second one (Lewy–Stampacchia): let u minimize ½⟨v,v⟩−∫f^+v over {v ∈ H_B : v ≤ Ω}. u^+ ≤ Ω is admissible and not worse, so u ≥ 0. Put z = Ω−u ≥ 0. (2.1) with v = u gives ⟨Ω,z⟩ ≤ ∫fz; the inequality for u with v = Ω gives ⟨u,z⟩ ≥ ∫f^+z. So ⟨z,z⟩ ≤ ∫(f−f^+)z ≤ 0, u = Ω, and v = u−φ, φ ≥ 0, gives Λu ≤ f^+. ∎
So q := ΛΩ is bounded on (−B,B), and Ω is the Green potential of q for Λ on (−B,B) (logarithmic kernel). Hence Ω is continuous on ℝ, and |Ω(x)−Ω(y)| ≤ C_α|x−y|^α locally in (−B,B), for every α < 1.

**(2.3) Z := {Ω > 0}. q = f a.e. on Z, q ≤ 0 a.e. on (−B,B)∖Z, and Ω > 0 on the interior of {f > 0}.** First: v = Ω±εφ, φ ∈ C_c^∞(Z). Second: let x_0 ∉ Z be a Lebesgue point of q; the mean value of P[Ω] ≥ 0 over |z−x_0| < ϱ is Ω(x_0)−2∫k_ϱ(x−x_0)q(x)dx, k_ϱ ≥ 0, ∫k_ϱ = λ(ϱ)/2π; so −q(x_0)+o(1) ≥ 0. Third: if f > 0 near x_0 and Ω(x_0) = 0, then P[Ω] is superharmonic near x_0, ≥ 0, and 0 at x_0, so it is 0 near x_0, hence everywhere, and q = 0; but q ≥ f > 0 on S. ∎ In particular cl S_{2r} ⊂ S_{4r} ⊂ Z.

**(2.4) There is B_0, independent of B, with Ω = 0 off (−B_0,B_0) for B > B_0; and for large B ΛΩ ≥ f on all of ℝ.** Let ψ(x) = ((1−x²)^+)^{3/2}. P[ψ] is the imaginary part of −(z²−1)^{3/2}+z³−(3/2)z in ℂ_+, so Λψ = 3/2−3x² for |x| < 1 and Λψ = 3|x|(x²−1)^{1/2}−3x²+3/2 for |x| > 1. Hence Λψ ≥ ¾ for |x| ≤ ½, Λψ ≥ −3/2 for |x| ≤ 1, Λψ ≥ −(3/2)x^{−2} for |x| ≥ 1 [(1−a)^{1/2} ≥ 1−½a−½a² for 0 ≤ a ≤ 1]. Let f ≤ −½(g−κ) for |x| ≥ b, A = (g−κ)/8, ¾An ≥ M+κ, Ψ(x) = Σ_{j=1}^nA2^jbψ(x/(2^jb)). Then ΛΨ(x) = AΣ_j(Λψ)(x/(2^jb)) is ≥ ¾An ≥ M+κ for |x| ≤ b, and for every x it is ≥ −A(3/2+(3/2)(1+¼+…)) ≥ −(7/2)A ≥ −½(g−κ) [at most one term with |x| < 2^jb < 2|x|; the terms with 2^jb ≥ 2|x| are ≥ 0]. So ΛΨ ≥ f on ℝ. B_0 := 2^nb. For B > B_0 take v = min{Ω,Ψ} in (2.1) and w = (Ω−Ψ)^+: ⟨Ω,w⟩ ≤ ∫fw ≤ ⟨Ψ,w⟩, so 0 ≥ ⟨Ω−Ψ,w⟩ ≥ ⟨w,w⟩, w = 0. Thus 0 ≤ Ω ≤ Ψ. For |x| ≥ B ΛΩ(x) ≥ −(1/π)(B−B_0)^{−2}∫Ψ ≥ −½(g−κ) ≥ f(x), if B is large; near ±B Ω = 0. ∎

We fix such a B. By (2.4) and Lemma 1 w̄ ≤ πtΩ.

**(2.5) Measure.** q is bounded and O(x^{−2}), and ∫_ℝq dx = 0, because ∫P[Ω](x+iy)dx does not depend on y. By (2.3), (2.4) 0 = ∫q ≤ ∫_Zf, that is (g−κ)|Z| ≤ ∫_Zẽ dx. As in (4.9δ) of [Dδ], with G = Z: for 0 < a < s {ẽ ≥ a} ⊂ cl S_{4r}∪{x ∉ S_{2r} : X_{S_{2r}} ≥ 1+2(a+X−g)/((1+κ)Δ)}, so by Lemma 8δ ∫_Zẽ dx ≤ ∫_0^smin{|Z|,|{ẽ ≥ a}|}da ≤ |S|E_δ(|Z|/|S|)+o(1) for r, κ → 0 (the bound Vs|S| in E_δ is (4.9) of [B], from Lemma 8). [FIX MC-F4:] o(1) is uniform in Z (Z depends on r, κ): the right side contains Z only through min{|Z|,·}, and |Z| ≤ (Vs+1)|S|/(g−κ). E_δ is concave and bounded; so |Z| ≤ (ζ+η)|S| if r, κ are small. This is (b).

## 3. No islands

**Proposition 4.** *Every component of Z contains a component of S.*
*Proof.* Let I be a component of Z that contains no component of S; I is bounded. S_{4r} ⊂ Z, and every component of S_{4r} contains one of S; so I does not meet S_{4r}, and I lies in a gap (l,l′) of cl S_{4r} (possibly l = −∞ or l′ = ∞).
*(i) p ≤ g−κ on I, so f = p−g+κ on I.* As p is convex in the gap, {p > g−κ} consists of at most two intervals that are adjacent to finite ends of the gap (in an unbounded gap p is monotone and tends to 0), or it is the whole gap. If (l,l_1) is one of them, then f > 0 on (l,l_1), at l and to the left of l near l; by (2.3) (l,l_1) lies in the same component of Z as the component of S_{4r} that ends at l. So this component is not I.
*(ii) The equation on I.* Let v = Ω1_I, v_0 = Ω−v. Both are ≥ 0 and in H^{1/2} (Ω is Hölder continuous and vanishes at the ends of I). On I Λv = q−Λv_0 = h,
  **h(x) = p(x)−g+κ+(1/π)∫v_0(y)(x−y)^{−2}dy.**
h is *strictly convex* on I, because p is convex, v_0 ≥ 0 and v_0 ≠ 0. By scaling let I = (−1,1), dν = (1−y²)^{−1/2}dy.
*(iii) ∫_Ih dν = ∫_Iyh(y)dν = 0.* By the Hölder continuity v_0(y) ≤ C dist(y,I)^α, v ≤ C dist(·,∂I)^α with an α ∈ (½,1), so |h| ≤ C(1−x²)^{α−1} on I. v ∈ H^{1/2} vanishes off I and Λv = h on I, hence v(x) = ∫_IG(x,y)h(y)dy [for v ∈ H^{1/2}, v = 0 off I: ⟨v,v⟩ ≥ (1/π)∫_Iv²(1/(1+x)+1/(1−x))dx; so, as ∫h²(1−x²)dx < ∞, h is in the dual space, and it is the limit of bounded functions there] with the Green function
  G(x,y) = (1/π)arsinh(((1−x²)(1−y²))^{1/2}/|x−y|).
Let x = −1+τ, τ → 0. For fixed y G(x,y)/(2τ)^{1/2} → (1/π)((1−y)/(1+y))^{1/2}. On {|x−y| < ½τ} |h| ≤ Cτ^{α−1} and ∫G dy ≤ Cτ, so this part contributes O(τ^α) = o(τ^{1/2}). On the rest |x−y| ≥ ⅓(1+y), G ≤ C(τ(1−y²))^{1/2}/(1+y), and (1+y)^{−1/2}|h(y)| is integrable near −1, because α > ½. So by dominated convergence v(x)/(2τ)^{1/2} → (1/π)∫_Ih(y)((1−y)/(1+y))^{1/2}dy. As v ≤ Cτ^α with α > ½, the limit is 0: ∫_Ih(y)(1−y)dν = 0. In the same way at the other end ∫_Ih(y)(1+y)dν = 0.
*(iv) Contradiction.* h is strictly convex and orthogonal to 1 and y in L²(dν)-pairing. So h changes its sign at least twice [otherwise there is a linear function L ≢ 0 with hL ≥ 0], hence exactly twice, at y_1 < y_2, and h > 0 outside [y_1,y_2], h < 0 inside. So h(y)(y−y_1)(y−y_2) > 0 for y ≠ y_1, y_2, and by (iii) ∫_Iy²h(y)dν = ∫_Ih(y)(y−y_1)(y−y_2)dν > 0. The function (1−y²)_+^{1/2} is in H^{1/2}, and its Λ is 1 on I; v and this function are in H^{1/2} and vanish off I, so (dilation and mollification) they are limits in H^{1/2} of functions in C_c^∞(I); hence
  ∫_Iv dy = ⟨v,(1−y²)_+^{1/2}⟩ = ∫_Ih(y)(1−y²)^{1/2}dy = ∫_Ih(y)(1−y²)dν = −∫_Iy²h(y)dν < 0.
But v > 0 on I. ∎

So Z is open, bounded, and has at most #S components; this is (a).

## 4. End of the proofs

*(c) of Theorem 1.* Let ε > 0, ε_1 = ε. Z does not depend on ε, t, F. By Lemma 1 w̄ ≤ πtΩ = 0 on ℝ∖Z for t ≥ t_0. As S_{2r} ⊂ Z, w = w̄ = 0 there, i.e. |F_i| ≤ e^{εt} for i ≥ 2, and |F_1| ≤ |F|+Σ_{i≥2}|F_i| ≤ 1+Pe^{εt}. ∎

*Proof of Corollary 2.* Let κ′ > 0, K′ = K_i+[−κ′,κ′], x_0 ∈ ℝ, G(x) = F_i(x)φ(x−x_0), φ(x) = sin(πκ′tx)/(πκ′tx). Then G ∈ PW_{tK′}, and ∫_{ℝ∖Z}|G|² ≤ C(κ′)e^{2εt} by (c). By the definition of A(cl Z,K′), ‖G‖_2² ≤ C exp(2πt(A(cl Z,K′)+ε))∫_{ℝ∖Z}|G|², and |F_i(x_0)|² = |G(x_0)|² ≤ Ct‖G‖_2². #K′ ≤ #K_i, #(cl Z) ≤ #S, so A(cl Z,K′) ≤ ½|K′||Z| ≤ ½|K′|(ζ+η)|S|. Hence log|F_i| ≤ πt(½|K′|(ζ+η)|S|+2ε+o(1)) on ℝ, uniformly in F ∈ 𝓕(t). The same holds for S+[−h,h], Σ+[−h,h] with bounds that tend to the ones for h = 0. Let κ′, η, ε → 0 and use Lemma 5 of [B]. ∎

## 5. Remarks
(1) Only convexity of p in the gaps of S was used in Section 3; so the proposition holds for every obstacle problem of this kind with a convex function of the position in the gaps. [Added after the hostile audit, related work:] If an external field is convex on an interval I, the support of the equilibrium measure meets I in an interval (Mhaskar and Saff; E. B. Saff, V. Totik, Logarithmic potentials with external fields, Chapter IV; compare D. Benko, Acta Sci. Math. (Szeged) 70 (2004), 35–55). Here the forcing is convex only in the gaps of S, and the conclusion is that every component of {Ω > 0} contains a component of S; we did not find this statement.
(2) With (E1) of `../FINITE_CASE.md` Corollary 3 may be used in every place where "contents by mass" occur for a minimal (maximal) pair, for example in the removal criterion and in the sharper form of Case 5. For the removal criterion itself nothing is needed: {u_T ≥ v} meets every component of T in an interval, because u_T increases and then decreases on it (the two sides of a slit of the comb domain).
(3) [numerical check, code_D/obst_isl.py] The obstacle problem was solved on a grid of 2400 points for 614 random sets S with 1–5 components and random M, Δ, g, X: no island; |Z| was between 0 and .985 of the bound V(g+M)/g·|S|.
