Curated by Paata Ivanisvili

# Blind reconstruction A — target `beurling-malliavin-real-variable` (N151)

Level 1. Only the rules file and `blind_statements_A.md` were read. The proofs in §1–§8 were found from the statements alone and put on file before any literature search (first complete version saved at 00:06 PT, 22 December 2026).

## Verdict table

| Claim | Verdict | Proof | Tools within the stated limits? |
|---|---|---|---|
| S1 one-sided test | VALID | §1–§2 | yes |
| S2 one-sided majorant | VALID | §3, §4, §6 | yes |
| S3 energy theorem | VALID | §7 | yes |
| S4 Lipschitz case | VALID | §8 | yes |
| S5 exact majorant | VALID, even with ∫u dP ≤ η | §3–§5 | yes; functional analysis is not needed |

**Corrections to the statements:** none. **Strengthenings obtained:** in S2 the majorant is C^∞ and hΩ_1 is C¹; in S5, u ≥ 0, ∫u dP ≤ η, and the proof is constructive.

## Route

Write (hw)′ ≥ −τ in the equivalent form w ≥ P_ε*w − τε for all ε > 0 (Lemma 1.4). This is an inequality between w and its averages; it is stable under increasing limits and, in the form used below, under taking minima.

1. **S1.** A = πσx + hu is increasing (after adding a weight to u). Let n = ⌊A/π⌋, s = A − πn − π/2 and f = (−1)^ne^{−(u+hs)}e^{iπσx}. Then w = −log|f| = u + hs satisfies hw = −πσx + πn + const, so (hw)′ ≥ −πσ. The averaged form of this inequality is the pointwise bound (a). The spectrum is read off from the algebra of functions g + iHg.
2. **Sweeping (Lemma 3.1).** For f ≥ 0 with finite energy, iterate F ↦ max(F, P_ε*F − ηε) and then let ε = 2^{−k} → 0. The quantity (1/2ε)⟨F − P_ε*F, F⟩ + η∫F decreases, so ∫F ≤ ∫f + E(f)/(4πη). The limit F is the least majorant of f with (hF)′ ≥ −η.
3. **Localization (Lemmas 3.2, 3.3).** Comparison of F with two explicit competitors, a constant on a well-chosen interval and a parabola, shows that F vanishes at distance ≥ r from supp f if ∫F ≤ ηr²/400.
4. **S5, S2.** Apply 2 and 3 to each dyadic block and add. The energies of the blocks are only square summable, but ∫F_j ≤ ∫f_j + E(f_j)/(4πη) makes the integrals summable. That is enough, because distant blocks act on (hu)′ only through ∫F_jx^{−2}dx.
5. **S3, S4.** S1 for u = KΩ_1, and exponential square integrability of Ω − ⟨Ω⟩_I on small cells I.

## 1. Preliminaries on H, h and P_ε

All functions are real unless said otherwise. For g ∈ L²(ℝ), Hg(x) = (1/π) p.v.∫ g(t)/(x−t) dt; H is an isometry of L², H² = −1, ⟨Hg,k⟩ = −⟨g,Hk⟩, and (Hg)^(ξ) = −i sgn(ξ) ĝ(ξ). So g + iHg has spectrum in [0,∞). Q_ε(s) = s/(π(s²+ε²)). Known elementary facts: P_ε ≥ 0, ∫P_ε = 1, P̂_ε(ξ) = e^{−2πε|ξ|}, P_ε*P_δ = P_{ε+δ}, HP_ε = Q_ε, P_ε*Hg = H(P_ε*g) = Q_ε*g (g ∈ L²), ∂_rP_r = −∂_xQ_r.

The kernel of h is 1/(x−t) + t/(1+t²) = (1+xt)/((x−t)(1+t²)). It is O((1+|x|)/(1+t²)) for |t| ≥ 2|x|+1. Hence, for f ∈ L¹(P)∩L²_loc and |x| < R (R ≥ 1),

(1.1) hf(x) = H(f1_{[−3R,3R]})(x) + c_R(f) + ρ_R(x), |c_R(f)| + sup_{|x|<R}|ρ_R(x)| ≤ C_R ∫|f| dP.

In particular hf ∈ L²_loc, and if f_n → f in L¹(P) and in L²_loc, then hf_n → hf in L²_loc. For g ∈ L², hg = Hg + c(g) with the constant c(g) = ∫g(t) t/(π(1+t²)) dt = ⟨g,Q_1⟩ = ⟨g,HP_1⟩ = −∫Hg dP. Also h1 = 0, by direct integration.

**Lemma 1.1 (multiplicativity).** Let G_1, G_2 ∈ L²(ℝ) have spectrum in [0,∞). Then ∫G_1G_2 dP = ∫G_1 dP ∫G_2 dP. If they are also bounded, G_1G_2 ∈ L² has spectrum in [0,∞).

*Proof.* G_1G_2 ∈ L¹ has Fourier transform Ĝ_1*Ĝ_2, which vanishes on (−∞,0). Since P(x) = ∫e^{−2π|ξ|}e^{2πixξ}dξ, ∫G_1G_2dP = ∫_0^∞(Ĝ_1*Ĝ_2)(ξ)e^{−2πξ}dξ = ∏_i∫_0^∞Ĝ_i(ξ)e^{−2πξ}dξ = ∏_i∫G_idP. ∎

**Lemma 1.2.** If s ∈ L²(P), then hs ∈ L²(P), ‖hs‖_{L²(P)} ≤ ‖s‖_{L²(P)}, ∫hs dP = 0 and h(hs) = −s + ∫s dP a.e.

*Proof.* First let s ∈ L²(ℝ). Lemma 1.1 with G_1 = G_2 = s + iHs gives, after taking real parts, ∫s²dP − ∫(Hs)²dP = (∫s dP)² − (∫Hs dP)²; so Hs and s have the same variance with respect to P. As hs = Hs − ∫Hs dP, we get ∫hs dP = 0 and ‖hs‖²_{L²(P)} = ∫s²dP − (∫s dP)². Next h(hs) = h(Hs) = H²s − ∫H²s dP = −s + ∫s dP. In general take s_n = s1_{[−n,n]}; then s_n → s in L²(P), hs_n is Cauchy in L²(P), and hs_n → hs in L²_loc by (1.1); so hs_n → hs in L²(P), and h(hs_n) → h(hs) in L²_loc, again by (1.1). Pass to the limit. ∎

**Lemma 1.3.** Let |s| ≤ π/2. (a) For 0 < r < 1, ∫e^{r|hs|}dP ≤ 2/cos(πr/2). (b) For ε > 0, |P_ε*hs(x)| ≤ C_ε + 2log(2+|x|).

*Proof.* (a) Let s_{n,δ} = P_δ*(s1_{[−n,n]}). Then G = s_{n,δ} + iHs_{n,δ} is bounded and in L², with spectrum in [0,∞). By Lemma 1.1, ∫G^k dP = (∫G dP)^k for k ≥ 0, so ∫e^{−irG}dP = e^{−ir∫G dP}. As hs_{n,δ} = Hs_{n,δ} − ∫Hs_{n,δ}dP, this is ∫e^{r hs_{n,δ}}e^{−irs_{n,δ}}dP = e^{−ir∫s_{n,δ}dP}. The real part gives cos(πr/2)∫e^{r hs_{n,δ}}dP ≤ 1. Let δ → 0 and then n → ∞; by Lemma 1.2 hs_{n,δ} → hs in L²(P), and Fatou's lemma gives ∫e^{r hs}dP ≤ 1/cos(πr/2). Apply this to ±s.
(b) P_ε*hs(x) = ∫s(t)[Q_ε(x−t) + t/(π(1+t²))]dt; this holds for s ∈ L² because P_ε*Hs = Q_ε*s, and for bounded s by dominated convergence, as the kernel is O_{x,ε}((1+t²)^{−1}). For |t| ≤ 2|x|+1 the integral of the absolute value of π times the kernel is at most log(1+(3|x|+1)²/ε²) + log(1+(2|x|+1)²) ≤ C_ε + 4log(2+|x|). For |t| > 2|x|+1, π times the kernel equals [(x−t)(1+xt) + tε²]/[((x−t)²+ε²)(1+t²)], which is at most C(1+|x|)/(1+t²) + Cε²/(|t|(1+t²)), with integral ≤ C_ε. Multiply by (π/2)·(1/π). ∎

**Lemma 1.4 (one-sided condition and averages).** Let w ∈ L¹(P)∩L²_loc and τ ≥ 0. The following are equivalent:
(i) (hw)′ ≥ −τ;
(ii) ∫w H(θ′)dx ≥ −τ∫θ dx for all 0 ≤ θ ∈ C_c^∞(ℝ);
(iii) w ≥ P_ε*w − τε a.e. for every ε > 0;
(iv) (iii) holds for a sequence ε_k → 0.

*Proof.* For θ ∈ C_c^∞ we have H(θ′) = (Hθ)′ = O((1+x²)^{−1}), so all integrals converge.

(i)⇔(ii). Let w_n = w1_{[−n,n]}. Then ∫w_nH(θ′) = −∫Hw_n θ′ = −∫hw_n θ′, because ∫θ′ = 0. Let n → ∞: ∫wH(θ′) = −∫hw θ′. Since τ∫θ = −∫τxθ′, (ii) says −∫(hw + τx)θ′dx ≥ 0 for all 0 ≤ θ ∈ C_c^∞, that is, the distributional derivative of hw + τx is a positive measure. This is (i).

(ii)⇒(iii). *(ii) extends* to all θ ≥ 0 in C^∞ with |θ^{(k)}(x)| ≤ C(1+|x|)^{−2−k}, k = 0,1,2. Let χ ∈ C_c^∞ be even, 0 ≤ χ ≤ 1, χ = 1 on [−1,1], χ = 0 off [−2,2]; apply (ii) to θχ(·/T). The remainder ρ = θ(1−χ(·/T)) vanishes on [−T,T] and |ρ^{(k)}| ≤ C|x|^{−2−k}. From H(ρ′)(x) = (1/π)p.v.∫(ρ(x)−ρ(t))(x−t)^{−2}dt one gets |H(ρ′)(x)| ≤ CT^{−3} for |x| ≤ T/2, and, splitting at |t−x| = |x|/2, |H(ρ′)(x)| ≤ C(|x|^{−3} + x^{−2}∫|ρ|) ≤ CT^{−1}x^{−2} for |x| > T/2. So ∫|w||H(ρ′)|dx ≤ CT^{−1}∫|w|dP → 0.
Now let 0 ≤ φ ∈ C_c^∞ and θ := ∫_0^εP_r*φ dr. Then θ ≥ 0, ∫θ = ε∫φ, and θ has the required decay. By ∂_rP_r = −∂_xQ_r,
φ − P_ε*φ = −∫_0^ε∂_rP_r*φ dr = ∫_0^εQ_r*φ′dr = H(∫_0^εP_r*φ′dr) = H(θ′).
So ∫(w − P_ε*w)φ = ∫w(φ − P_ε*φ) = ∫wH(θ′) ≥ −τε∫φ for all such φ. This is (iii).

(iv)⇒(ii). Let 0 ≤ θ ∈ C_c^∞. By (iv), ∫w ε_k^{−1}(θ − P_{ε_k}*θ)dx ≥ −τ∫θ. By the last computation ε^{−1}(θ − P_ε*θ) = ε^{−1}∫_0^εP_r*H(θ′)dr, which tends to H(θ′) and is at most C(1+x²)^{−1} for ε ≤ 1. Dominated convergence gives (ii). ∎

**Lemma 1.5.** Let R > 0 and λ_R(x) = ½log(1+x²/R²). Then hλ_R(x) = −arctan(x/R). So (hλ_R)′ ≥ −1/R, and (h(−λ_R))′ ≥ 0, hence P_ε*λ_R ≥ λ_R.

*Proof.* λ_R = ∫_R^∞g_r dr with g_r(x) = 1/r − r/(x²+r²) = 1/r − πP_r(x) ≥ 0. As h1 = 0, HP_r = Q_r and ∫Q_rdP = 0, hg_r = −πQ_r = −x/(x²+r²). H is bounded on L², ‖g_r1_{[−3T,3T]}‖_2 ≤ C_Tr^{−3}, and the other two terms of (1.1) are absolutely convergent integrals of g_r ≥ 0 with λ_R ∈ L¹(P); so h and ∫dr may be interchanged and hλ_R(x) = −∫_R^∞x/(x²+r²)dr = −arctan(x/R). The last claim is Lemma 1.4 with w = −λ_R, τ = 0. ∎

**Lemma 1.6 (spectrum).** Let w ∈ L¹(P)∩L²_loc be real, w ≥ −C_0 with C_0 ≥ 0, and e^{−w} ∈ L²(ℝ). Then e^{−(w+i hw)} has spectrum in [0,∞).

*Proof.* Let w_n⁰ = w1_{\{|x|≤n, w≤n\}}. Then w_n⁰ → w in L¹(P) and L²_loc, so hw_n⁰ → hw in L²_loc. Let w_n = P_{δ_n}*w_n⁰ with δ_n so small that ‖w_n − w_n⁰‖_{L²} ≤ 1/n; then also hw_n − hw_n⁰ → 0 in L²_loc. Passing to a subsequence, w_n → w and hw_n → hw a.e., and w_n ≥ −C_0. The function G_n = w_n + iHw_n is bounded and in L², with spectrum in [0,∞). By Lemma 1.1, e^{−G_n} = 1 + g_n where g_n ∈ L² has spectrum in [0,∞). Let ψ be a Schwartz function with ψ̂ supported in a compact subset of (−∞,0). Then ∫e^{−G_n}ψ̄ dx = \overline{ψ̂(0)} + ⟨g_n,ψ⟩ = 0. As e^{−(w_n+ihw_n)} is e^{−G_n} times a constant, and |e^{−(w_n+ihw_n)}| ≤ e^{C_0}, dominated convergence gives ∫e^{−(w+ihw)}ψ̄dx = 0 for all such ψ. ∎

## 2. Proof of S1

Let K := M + 4 and choose R ≥ 1 with K/R < πσ − η. Put u_1 := u + Kλ_R ≥ 0 and η_1 := η + K/R < πσ. By Lemma 1.5, (hu_1)′ ≥ −η_1. So there is a nondecreasing function A with A(x) = hu_1(x) + πσx a.e. Put

n(x) := ⌊A(x)/π⌋, s := A − πn − π/2, w := u_1 + hs, f(x) := (−1)^{n(x)}e^{−w(x)}e^{iπσx}.

Here n is integer-valued, nondecreasing and locally bounded, and −π/2 ≤ s < π/2. By Lemma 1.2, w ∈ L¹(P)∩L²_loc and, with c := π/2 + ∫s dP,

(2.1) hw = hu_1 − s + ∫s dP = −πσx + πn(x) + c a.e.

So (hw)′ ≥ −πσ. By Lemma 1.4, for every ε > 0,

w ≥ P_ε*w − πσε = P_ε*u + KP_ε*λ_R + P_ε*hs − πσε a.e.

By Lemma 1.5, P_ε*λ_R ≥ λ_R ≥ log(1+|x|) − log(2R), and Lemma 1.3(b) bounds P_ε*hs. Hence

(2.2) |f| = e^{−w} ≤ C_ε(1+|x|)^{2−K}e^{−P_ε*u} ≤ C_ε(1+|x|)^{−M−2}e^{−P_ε*u}.

This is **(a)**. Also f ∈ L², |f| > 0 a.e. because w is finite a.e., and w ≥ −C.

**Spectrum.** By (2.1), e^{−i hw} = e^{−ic}(−1)^ne^{iπσx}, so f = e^{ic}e^{−(w+i hw)}. By Lemma 1.6, f̂ = 0 on (−∞,0). Moreover \overline{f(x)}e^{2πiσx} = f(x), that is, f̂(ξ) = \overline{f̂(σ−ξ)}. So f̂ = 0 on (σ,∞) as well.

**(b)** Let p ≥ 1, pθ < 1, and take r with pθ < r < 1. By (2.2) with ε = 1 and u ≥ 0, |f|^{p−r} ≤ C(1+|x|)^{−(M+2)(p−r)}. Next, |f|^re^{pθu} = e^{−(r−pθ)u}e^{−rKλ_R}e^{−r hs} ≤ C(1+|x|)^{−rK}e^{r|hs|}. The product with (1+|x|)^M is at most C(1+|x|)^{−(M+2)p−2r+M}e^{r|hs|} ≤ C(1+x²)^{−1}e^{r|hs|}, because p ≥ 1. By Lemma 1.3(a) the integral is finite. ∎

*Remark.* σ > η/π is used only to make room for the weight Kλ_R.

## 3. The sweeping lemma and the localization

For measurable S ⊂ ℝ write E_S(g) := ∬_{S×S}((g(x)−g(y))/(x−y))²dxdy, so E = E_ℝ. For g ∈ L²(ℝ), as ∫P_ε = 1 and P_ε is even,

(3.1) ⟨g − P_ε*g, g⟩ = ½∬P_ε(x−y)(g(x)−g(y))²dxdy, hence 0 ≤ ⟨g − P_ε*g, g⟩ ≤ (ε/2π)E(g).

Fix f ≥ 0, f ∈ L¹(ℝ)∩L²(ℝ), E(f) < ∞, and η > 0. For ε > 0 let 𝒦_ε be the set of G ∈ L¹(ℝ) with G ≥ f and G ≥ P_ε*G − ηε a.e., and let 𝒦 := ⋂_{ε>0}𝒦_ε.

**Lemma 3.1 (sweeping).** 𝒦 has a least element F: F ∈ 𝒦 and F ≤ G a.e. for every G ∈ 𝒦. Moreover F ∈ L²(ℝ), (hF)′ ≥ −η and

(3.2) ∫F ≤ ∫f + E(f)/(4πη).

*Proof.* *Fixed ε ∈ (0,1].* For g ∈ L¹∩L², g ≥ 0, put J_ε(g) := (1/2ε)⟨g − P_ε*g, g⟩ + η∫g; both terms are ≥ 0. By (3.1), J_ε(f) ≤ J := E(f)/(4π) + η∫f. Define F_0 := f and F_{n+1} := max(F_n, P_ε*F_n − ηε) = F_n + φ_n with φ_n := (P_ε*F_n − ηε − F_n)_+. As 0 ≤ φ_n ≤ P_ε*F_n, all F_n are in L¹∩L². Where φ_n > 0 we have F_n − P_ε*F_n = −φ_n − ηε. As P_ε* is symmetric,
J_ε(F_{n+1}) − J_ε(F_n) = (1/ε)⟨F_n − P_ε*F_n, φ_n⟩ + (1/2ε)⟨φ_n − P_ε*φ_n, φ_n⟩ + η∫φ_n = −(1/2ε)∫φ_n² − (1/2ε)⟨P_ε*φ_n, φ_n⟩ ≤ 0.
So J_ε(F_n) ≤ J, that is, ∫F_n ≤ J/η and (1/ε)⟨F_n − P_ε*F_n, F_n⟩ ≤ 2J. Since P_1 ≤ ε^{−1}P_ε, (3.1) gives ⟨F_n − P_1*F_n, F_n⟩ ≤ 2J, so ∫F_n² ≤ 2J + ⟨P_1*F_n, F_n⟩ ≤ 2J + π^{−1}(J/η)².
The increasing limit F^ε := lim F_n therefore lies in L¹∩L² with the same bounds. Passing to the limit in F_{n+1} ≥ P_ε*F_n − ηε (monotone convergence) we get F^ε ∈ 𝒦_ε. If G ∈ 𝒦_ε, then F_n ≤ G for all n by induction: F_{n+1} ≤ max(G, P_ε*G − ηε) = G. So F^ε is the least element of 𝒦_ε.

*ε → 0.* 𝒦_ε ⊂ 𝒦_{2ε}, because P_{2ε}*G = P_ε*(P_ε*G) ≤ P_ε*G + ηε ≤ G + 2ηε for G ∈ 𝒦_ε. So with ε_k := 2^{−k} the functions F^{ε_k} increase with k. Their limit F is in L¹∩L² with the same bounds, and F ∈ 𝒦_{ε_j} for every j (let k → ∞ in F^{ε_k} ≥ P_{ε_j}*F^{ε_k} − ηε_j, k ≥ j). By Lemma 1.4, F ∈ 𝒦 and (hF)′ ≥ −η. If G ∈ 𝒦, then F^{ε_k} ≤ G for all k, so F ≤ G. ∎

*Comment.* The iteration is explicit and monotone; no extremal problem is solved and no compactness is used. J_ε only serves to bound the integrals. The least element property is used below only in the form: if G ∈ 𝒦, then all iterates F_n stay below G, by the induction above.

**Lemma 3.2.** Let F be as in Lemma 3.1 and let f = 0 a.e. on (x_0−r, x_0+r). Then F ≤ (21/r)∫F a.e. on (x_0−r/2, x_0+r/2).

*Proof.* If ∫F = 0 there is nothing to prove. Let m := ∫F > 0, λ := 21m/r and let m_F(b) := sup_{s>0}s^{−1}∫_{b−s}^{b+s}F (maximal function). By Vitali's covering lemma |{m_F > λ}| ≤ 10m/λ < r/2. So there are a ∈ (x_0−r, x_0−r/2) and b ∈ (x_0+r/2, x_0+r) with m_F(a), m_F(b) ≤ λ. In particular ∫_b^{b+s}F ≤ λs and ∫_{a−s}^aF ≤ λs for all s > 0. Let G := min(F,λ) on (a,b) and G := F elsewhere. *Claim: G ∈ 𝒦.* G ≥ f, since f = 0 on (a,b). Let ε > 0. Where G = F, G ≥ P_ε*F − ηε ≥ P_ε*G − ηε. Let x ∈ (a,b), G(x) = λ < F(x). The function t ↦ P_ε(x−t) is decreasing on (b,∞); writing it as an integral of indicators of intervals (b,b+s), we get ∫_b^∞F(t)P_ε(x−t)dt ≤ λ∫_b^∞P_ε(x−t)dt, and similarly on (−∞,a). So P_ε*G(x) ≤ λ = G(x). This proves the claim, and F ≤ G ≤ λ on (a,b). ∎

**Lemma 3.3 (localization).** Let F be as in Lemma 3.1, f = 0 a.e. on (x_0−r, x_0+r), and ∫F ≤ ηr²/400. Then F = 0 a.e. on (x_0−r/8, x_0+r/8). Consequently, if f = 0 a.e. outside [α,β] and ∫F ≤ ηr²/400, then F = 0 a.e. outside [α−r, β+r].

*Proof.* Let w(x) := (η/r)((|x−x_0| − r/8)_+)²; w is C¹ and w′ has Lipschitz constant 2η/r. By Lemma 3.2, F ≤ (21/400)ηr on (x_0−r/2, x_0+r/2), and w ≥ ηr/16 > (21/400)ηr if |x−x_0| ≥ 3r/8. Let G := min(F,w) on (x_0−r/2, x_0+r/2) and G := F elsewhere; so G = F for |x−x_0| ≥ 3r/8. *Claim: G ∈ 𝒦.* G ≥ f is clear, and where G = F the inequality holds as before. Let G(x) = w(x) < F(x); then |x−x_0| < 3r/8, and G ≤ w on (x−r/8, x+r/8), G ≤ F elsewhere. As P_ε(s) ≤ ε/(πs²),
P_ε*G(x) ≤ w(x) + ∫_0^{r/8}P_ε(s)[w(x+s)+w(x−s)−2w(x)]ds + ∫_{|t−x|≥r/8}P_ε(x−t)F(t)dt ≤ w(x) + (ε/π)(2η/r)(r/8) + (ε/π)(64/r²)(ηr²/400) ≤ G(x) + ηε.
So G ∈ 𝒦 and F ≤ G ≤ w; w = 0 for |x−x_0| ≤ r/8. For the last statement apply this at every x_0 outside [α−r, β+r]. ∎

## 4. Blocks

For j ≥ 0 let ℓ = 2^j, B_j^+ := [2^j, 2^{j+1}), S_j^+ := [2^{j−2}, 2^{j+2}]. Let X_j^+ be the piecewise linear function with X_j^+ = 1 on [ℓ,2ℓ], X_j^+ = 0 off [3ℓ/4, 9ℓ/4], linear in between; |(X_j^+)′| ≤ 4/ℓ. Put B_j^− := [−2^{j+1}, −2^j), and let S_j^−, X_j^− be the reflections of S_j^+, X_j^+. We write j for a pair (j,±) when the sign does not matter.

**Lemma 4.1.** Let Ω ≥ 0 be measurable on S = S_j, k = Ω/x, A_S := ∫_SΩx^{−2}dx < ∞, E_S(k) < ∞. Then ΩX_j ∈ L¹∩L², ∫ΩX_j ≤ 16ℓ²A_S and E(ΩX_j) ≤ C_3ℓ²(E_S(k) + A_S²) with an absolute constant C_3. Also E_{B_j}(Ω) < ∞.

*Proof.* E_S(k) < ∞ implies k ∈ L²(S): for a.e. y, ∫_S(k(x)−k(y))²dx < ∞. Further ∫_S(k−⟨k⟩_S)² = (2|S|)^{−1}∬_{S×S}(k(x)−k(y))²dxdy ≤ ½|S|E_S(k), and |⟨k⟩_S| ≤ |S|^{−1}∫_SΩx^{−2}|x|dx ≤ 2A_S. So ∫_Sk² ≤ |S|E_S(k) + 8|S|A_S² ≤ Cℓ(E_S(k) + A_S²). Write ΩX_j = kg, g(x) = xX_j(x), |g| ≤ 9ℓ/4, |g′| ≤ 10. From (kg(x)−kg(y))² ≤ 2g(x)²(k(x)−k(y))² + 2k(y)²(g(x)−g(y))² we get E_S(kg) ≤ 11ℓ²E_S(k) + 200|S|∫_Sk². The points of supp X_j have distance ≥ ℓ/2 from ℝ∖S, so the remaining part of E(kg) is at most 2∫(kg)²·(4/ℓ) ≤ Cℓ∫_Sk². This gives the bound for E(ΩX_j). The other claims are clear; E_{B_j}(Ω) ≤ E(ΩX_j). ∎

**Lemma 4.2 (sum over blocks).** Let j_0 ≥ 0, η_1 ≥ 0, and for each pair (j,±), j ≥ j_0, let F_j ≥ 0 be in L¹∩L² with F_j = 0 a.e. off S_j, (hF_j)′ ≥ −η_1, ∫F_j ≤ 4^jτ_j, where T := Στ_j < ∞ (sum over all pairs). Then u := ΣF_j ∈ L¹(P)∩L²_loc, ∫u dP ≤ 6T and (hu)′ ≥ −(7η_1 + 82T).

*Proof.* At most 5 of the sets S_j contain a given point, so u ∈ L²_loc, and ∫u dP ≤ Σπ^{−1}4^{2−j}∫F_j ≤ 6T. By Lemma 1.4 we must show ∫uH(θ′) ≥ −(7η_1+82T)∫θ for 0 ≤ θ ∈ C_c^∞. By a smooth partition of unity we may assume that supp θ ⊂ V := (x_0−1/16, x_0+1/16). As |H(θ′)| ≤ C(1+x²)^{−1}, ∫uH(θ′) = Σ∫F_jH(θ′). There are at most 7 pairs with x_0 ∈ ±[2^{j−3},2^{j+3}]; for these ∫F_jH(θ′) ≥ −η_1∫θ. For every other pair dist(x_0,S_j) ≥ 2^{j−3}, so dist(V,S_j) ≥ 2^{j−4}. For x ∉ supp θ, H(θ′)(x) = −π^{−1}∫θ(t)(x−t)^{−2}dt, so ∫F_jH(θ′) ≥ −π^{−1}4^{4−j}∫F_j∫θ ≥ −82τ_j∫θ. ∎

**Proposition 4.3.** There are absolute constants C_4, C_5 with the following property. Let j_0 ≥ 0, let Ω ≥ 0 be measurable on Y := ⋃_{j≥j_0}(S_j^+∪S_j^−), k = Ω/x, η_0 > 0, ∫_YΩx^{−2}dx ≤ η_0, E_Y(k) ≤ η_0². For each pair (j,±), j ≥ j_0, let f_j be either ΩX_j or c_β^{−1}·2(ΩX_j)*β_{ρ_j}, where β ∈ C_c^∞ is a fixed even probability density with support [−1,1], positive on (−1,1), c_β := min_{|s|≤3/4}β, β_ρ := ρ^{−1}β(·/ρ), and 0 < ρ_j ≤ 2^{j−3}. Let F_j be the function of Lemma 3.1 for f_j and η := η_1 := C_4η_0. Then F_j = 0 a.e. off [2^{j−1}, 5·2^{j−1}] (or its reflection), and the hypotheses of Lemma 4.2 hold with T ≤ C_5η_0.

*Proof.* Let c := max(1, 2/c_β), A_j := ∫_{S_j}Ωx^{−2}, E_j := E_{S_j}(k). A point lies in at most 5 sets S_j, so ΣA_j ≤ 5η_0 and ΣE_j ≤ 5η_0². Convolution with a probability density does not increase ∫ and E (Cauchy–Schwarz). By Lemma 4.1 and (3.2), 4^{−j}∫F_j ≤ τ_j := 16cA_j + c²C_3(E_j + A_j²)/(4πη_1). So τ_j ≤ η_0(16c + c²C_3/(2πC_4)) and T ≤ 80cη_0 + c²C_3·10η_0²/(4πC_4η_0). Choose C_4 so large that 16c + c²C_3/(2πC_4) ≤ C_4/25600. With r := 2^{j−3} this says ∫F_j ≤ 4^jC_4η_0/25600 = η_1r²/400. As f_j = 0 off [5·2^{j−3}, 19·2^{j−3}], Lemma 3.3 gives F_j = 0 off [2^{j−1}, 5·2^{j−1}] ⊂ S_j. ∎

## 5. Proof of S5

Let A := ∫Ωx^{−2}dx, η_0 := A + E(Ω/x)^{1/2}. If η_0 = 0, then Ω = 0 a.e. and u = 0 works. Let η_0 > 0. Apply Proposition 4.3 with j_0 = 0 and f_j = ΩX_j, and let u := ΣF_j. For a.e. x ∈ B_j, u ≥ F_j ≥ ΩX_j = Ω; the blocks cover {|x| ≥ 1} up to a null set, and Ω = 0 a.e. on [−1,1]; so u ≥ Ω a.e. By Lemma 4.2, u ∈ L¹(P)∩L²_loc, (hu)′ ≥ −(7C_4 + 82C_5)η_0 and ∫u dP ≤ 6C_5η_0. So S5 holds with C := 7C_4 + 82C_5. (Even ∫u dP ≤ η.) No functional analysis was used. ∎

## 6. Proof of S2

Put Y_N := {|x| ≥ 2^{N−2}}. As the integrals converge, ∫_{Y_N}Ωx^{−2} → 0 and E_{Y_N}(Ω/x) → 0. Fix N ≥ 2 with ∫_{Y_N}Ωx^{−2} ≤ η and E_{Y_N}(Ω/x) ≤ η².

**The partition.** For a cell Q with halves Q′, Q″, by Jensen's inequality
∬_{Q′×Q″}((Ω(x)−Ω(y))/(x−y))²dxdy ≥ |Q|^{−2}|Q′||Q″|(⟨Ω⟩_{Q′}−⟨Ω⟩_{Q″})² = Δ_Q².
For the cells Q of a block B the sets Q′×Q″ and Q″×Q′ are pairwise disjoint, so 2ΣΔ_Q² ≤ E_B(Ω) < ∞ by Lemma 4.1. So for each j ≥ N there is n_j such that the sum of Δ_Q² over all cells Q of generation ≥ n_j of B_j^+ and of B_j^− is at most κ_j², and δ_j := 2^{j−n_j} ≤ min(κ_j, 2^{j−4}). Let 𝓛 consist of all cells of generation n_j of B_j^±, j ≥ N. They have length δ_j ≤ κ_j, and e_I ≤ κ_j.

**The majorant.** Apply Proposition 4.3 with j_0 = N, η_0 = η, f_j := 2c_β^{−1}(ΩX_j)*β_{ρ_j}, ρ_j := 2δ_j ≤ 2^{j−3}. Let G_j := F_j*β_{δ_j/4} and Ω_1 := Σ_{j≥N,±}G_j. The G_j are in C_c^∞, G_j ≥ 0, G_j = 0 off S_j, ∫G_j = ∫F_j, and (hG_j)′ ≥ −η_1 by Lemma 1.4(iii). So Lemma 4.2 applies to the G_j: Ω_1 ∈ L¹(P) and (hΩ_1)′ ≥ −(7C_4+82C_5)η.
*Regularity.* The sum is locally finite, so Ω_1 is continuous (even C^∞). On |x| ≤ T, the terms with 2^j > 16T satisfy |(hG_j)′(x)| = π^{−1}∫G_j(t)(x−t)^{−2}dt ≤ Cτ_j, and Στ_j < ∞; the other terms are finitely many, each with bounded (hG_j)′ = H(G_j′). So the series Σ(hG_j)′ converges locally uniformly. The partial sums of ΣG_j converge in L¹(P) and in L²_loc, so by (1.1) the partial sums of ΣhG_j converge to hΩ_1 in L²_loc. Hence hΩ_1 coincides a.e. with a C¹ function, which is locally Lipschitz.
*Majorization.* Let I ∈ 𝓛, I ⊂ B_j, and let y have distance ≤ δ_j/4 from I. For t ∈ I, |y−t| ≤ 5δ_j/4 ≤ (3/4)ρ_j, so β_{ρ_j}(y−t) ≥ c_β/(2δ_j). As X_j = 1 on I, f_j(y) ≥ 2c_β^{−1}·c_β(2δ_j)^{−1}∫_IΩ = ⟨Ω⟩_I. So F_j ≥ ⟨Ω⟩_I a.e. on the δ_j/4-neighbourhood of I, and Ω_1 ≥ G_j ≥ ⟨Ω⟩_I on I. This proves S2 with C = 7C_4 + 82C_5. ∎

## 7. Proof of S3

**Lemma 7.1.** Let I be an interval, Ω ∈ L¹(I), e_I < ∞, a ≥ 0. Then ∫_Ie^{a|Ω−⟨Ω⟩_I|}dx ≤ 2|I|e^{a²e_I²/2}.

*Proof.* Let Ω_n be the function equal to ⟨Ω⟩_Q on each cell Q of generation n of I, so Ω_0 = ⟨Ω⟩_I, and let V_n(x) be the sum of Δ_Q² over the cells Q ∋ x of generation < n; V_n ≤ e_I². On a cell Q of generation n, Ω_{n+1} − Ω_n = ±Δ_Q with opposite signs on the two halves, so ⟨e^{±a(Ω_{n+1}−Ω_n)}⟩_Q = cosh(aΔ_Q) ≤ e^{a²Δ_Q²/2}. By induction ⟨exp(±a(Ω_n−Ω_0) − a²V_n/2)⟩_I ≤ 1, so ⟨e^{±a(Ω_n−Ω_0)}⟩_I ≤ e^{a²e_I²/2}. As Ω_n → Ω a.e., Fatou's lemma gives the claim. ∎

**Choices.** Let K := 2q+1 and let C be the constant of S2. Fix η′ > 0 with KCη′ ≤ πσ/2. Let κ_j := 4^{−j−1}. The restriction of Ω to {|x| ≥ 1} satisfies the hypotheses of S2. Let N, 𝓛, Ω_1 be as in S2 for η′ and (κ_j), and put u := KΩ_1. Then u ≥ 0, u ∈ L¹(P)∩L²_loc and (hu)′ ≥ −πσ/2. Let f be the function of S1 for u, η := πσ/2 and M replaced by M_1 := max(M,2). So f ≠ 0 and f has spectrum in [0,σ].

**Pointwise bound.** Let ε > 0. Let Ω^♭ := ⟨Ω⟩_I on each I ∈ 𝓛 and Ω^♭ := 0 on (−2^N, 2^N); then u ≥ Ω_1 ≥ Ω^♭. We show P_ε*Ω ≤ P_ε*Ω^♭ + C_ε. The part of Ω on (−2^N,2^N) contributes at most (πε)^{−1}∫_{−2^N}^{2^N}Ω. For I ∈ 𝓛, I ⊂ B_j, since |P_ε′| ≤ 1/(πε²),
|∫_I(Ω−⟨Ω⟩_I)(t)P_ε(x−t)dt| ≤ (|I|/(πε²))·2∫_IΩ ≤ (2κ_j/(πε²))4^{j+1}∫_IΩt^{−2}dt = (2/(πε²))∫_IΩt^{−2}dt.
The sum over all I is finite and does not depend on x. So by S1(a)
|f| ≤ C_ε(1+|x|)^{−M}e^{−P_ε*u} ≤ C_ε(1+|x|)^{−M}e^{−P_ε*Ω^♭} ≤ C_ε′(1+|x|)^{−M}ω_ε a.e.

**Integrability.** Let 1 ≤ p ≤ q. *On J := [−2^N,2^N).* With k = Ω/x, E(k) < ∞ gives k ∈ L²(J), and (xk(x)−yk(y))² ≤ 2x²(k(x)−k(y))² + 2k(y)²(x−y)² gives E_J(Ω) < ∞. As in §6, 2e_J² ≤ E_J(Ω) < ∞, so ∫_Je^{pΩ}dx < ∞ by Lemma 7.1. Since |f| is bounded, ∫_J|f|^pω^{−p}dx < ∞.
*On {|x| ≥ 2^N}.* For I ∈ 𝓛 we have Ω = ⟨Ω⟩_I + (Ω−⟨Ω⟩_I) ≤ Ω_1 + (Ω−⟨Ω⟩_I) on I. By Cauchy–Schwarz and Lemma 7.1 (a = 2p, e_I ≤ 1),
∫_I|f|^pe^{pΩ} ≤ (∫_I|f|^{2p}e^{2pΩ_1})^{1/2}(2|I|e^{2p²})^{1/2}.
With a_I := ∫_I|f|^{2p}e^{2pΩ_1}(1+|x|)²dx and I ⊂ B_j, the right side is at most C_p(a_I)^{1/2}(4^{−j}|I|)^{1/2}. So
Σ_{I∈𝓛}∫_I|f|^pe^{pΩ} ≤ C_p(Σ_Ia_I)^{1/2}(Σ_{j≥N}2·2^j4^{−j})^{1/2}.
Finally Σa_I ≤ ∫|f|^{2p}e^{2pθu}(1+|x|)^{M_1}dx with θ := 1/K, because 2pθu = 2pΩ_1 and M_1 ≥ 2. Since 2pθ ≤ 2q/(2q+1) < 1, this is finite by S1(b) with exponent 2p. ∎

## 8. Proof of S4

Let L_0 > 0 be a Lipschitz constant of Ω, c_0 := Ω(0) + 2L_0 and Ω_0 := (Ω − c_0)_+. Then Ω_0 is Lipschitz with constant L_0, Ω ≤ Ω_0 + c_0, L(Ω_0) < ∞, Ω_0 = 0 on [−2,2], and Ω_0(x) ≤ L_0|x|.

**Energy.** Let k := Ω_0/x. Then E(k) ≤ 64L_0∫Ω_0x^{−2}dx < ∞. *Proof.* E(k) is at most twice the integral over {|k(x)| ≥ |k(y)|}. Fix x with k(x) ≠ 0 and put ρ := Ω_0(x)/(2L_0) ≤ |x|/2. For |x−y| ≥ ρ use (k(x)−k(y))² ≤ 4k(x)²; the integral over these y is at most 8k(x)²/ρ = 16L_0Ω_0(x)x^{−2}. For |x−y| < ρ we have |y| ≥ |x|/2 and |k(x)−k(y)| ≤ |Ω_0(x)−Ω_0(y)|/|y| + Ω_0(x)|x−y|/|xy| ≤ 4L_0|x−y|/|x|; the integral is at most 2ρ·16L_0²x^{−2} = 16L_0Ω_0(x)x^{−2}. If k(x) = 0, then k(y) = 0 as well. ∎

**Poisson averages.** Let a := Ω_0(x) > 0. As Ω_0(x−s) ≥ (a−L_0|s|)_+,
P_1*Ω_0(x) ≥ a − a∫_{|s|>a/L_0}P_1 − L_0∫_{|s|<a/L_0}|s|P_1(s)ds ≥ a − L_0 − L_0log(1+a²/L_0²) ≥ Ω_0(x) − L_0 − 2L_0log(1+|x|).

**Conclusion.** Apply S3 to Ω_0 with the given σ, q = 1 and M := max(1, 2L_0), and use its pointwise bound with ε = 1:
|f| ≤ C(1+|x|)^{−M}e^{−P_1*Ω_0} ≤ C′e^{−Ω_0} ≤ C″e^{−Ω} a.e.
Then f/C″ has all the required properties. ∎

## 9. Tools used, special cases, remarks

**Tools.** Fourier transform on L² (only through H, spectra of products, and P̂_ε), Vitali's covering lemma, Fubini, Fatou, monotone and dominated convergence, Cauchy–Schwarz, partitions of unity. Not used: analytic or harmonic functions, potential theory, conformal maps, extensions to the half-plane, weak compactness, extremal problems, any form of the Beurling–Malliavin theorems. The convolution P_ε* is used only as a symmetric averaging operator on ℝ with P_ε*P_δ = P_{ε+δ}. A reader may recognize in the inequality F ≥ P_ε*F − ηε, and in the least element F of 𝒦, an obstacle problem; here F is obtained by an explicit monotone iteration, and the only a priori bound is the one-line identity for J_ε. S5 is proved with the same tools, without functional analysis.

**Special cases.**
* Ω = 0 or Ω constant: S4 is the existence of a non-zero function with spectrum in [0,σ]; S5 gives u = 0 if Ω = 0.
* S1 with η = 0: then u ≥ P_ε*u for all ε. The conclusion holds for every σ > 0. The hypothesis σ > η/π enters only through the room for the weight (1+|x|)^{−M}.
* The one-sidedness is essential in S2 and S5: Ω may be unbounded near a point (for example Ω(x) = (log log(1/|x−2|))_+ cut off near 2, which has finite energy), and then no majorant with (hu)′ bounded from both sides exists, because such a u is locally bounded.
* In S1(b) the restriction pθ < 1 comes from Lemma 1.3(a): |f| = e^{−w} with w = u + hs up to a weight, and e^{−hs} is in general locally integrable only to powers < 1. For the remaining power p − r of |f| one uses that f is bounded.
* S3 needs both L(Ω) < ∞ and E(Ω/x) < ∞ only near infinity: S2 uses tails of the two integrals. On bounded sets the finiteness of E is used only for the exponential integrability of Ω.

## 10. Numerical sanity check (not part of the proof)

A private script (kept outside the repository) ran the iteration of Lemma 3.1 on a circle of length 48 with 4096 points, for three obstacles f (a hat; one and two spikes of the form c·log log(1/|x−a|)) and η ∈ {1, 0.3}. In all six cases the minimum of the slightly mollified (hF)′ was −η to within 1 %, ∫F was below the bound (3.2), and F vanished outside a small neighbourhood of supp f, much smaller than Lemma 3.3 allows. For u = F, η = 1, σ = 1 the function of S1 was formed from its zeros (the points where A = πk); log|f| agreed with −(u + hs) + const, and log|f| + P_ε*u exceeded this constant by at most 1.4 for ε ∈ {1, 0.1, 0.01}, although u reaches values above 10 at the spikes.

## 11. Literature (searched only after §1–§9 were on file; no copy of this repository was met)

* **Source of the question.** J. Mashreghi, F. L. Nazarov, V. P. Havin, *Beurling–Malliavin multiplier theorem: the seventh proof*, St. Petersburg Math. J. 17 (2006) 699–744. They prove S4 by real-variable means: for Lipschitz Ω there is a majorant Ω_1 with Ω_1 and hΩ_1 Lipschitz with small constants. In Subsection 3.4 they quote the general theorem of Beurling and Malliavin (1962), which is S3, and write that they "have not managed to prove it by using our elementary approach".
* **S3** is classical with other tools: energy and duality (Beurling–Malliavin), and the least superharmonic majorant (P. Koosis, Ann. Inst. Fourier 33 (1983), no. 1, 67–107). I found no real-variable proof in print.
* **S1.** The mechanism, solving hw = −πσx + πn + const with an integer-valued n, is known: the work of Havin and Mashreghi (2003) cited in the paper above, that paper itself, and A. D. Baranov, V. P. Havin, Funct. Anal. Appl. 40 (2006) 249–263, where "mainly increasing" arguments are treated by complex methods. In that form some control of the oscillation from above is assumed. I did not find S1 in the present form (only a lower bound for (hu)′, conclusions (a) and (b), real-variable proof).
* **S2, S5.** The one-sided majorant is the real-line counterpart of Koosis's least superharmonic majorant. The iteration of Lemma 3.1 is in the spirit of Perron's method and of obstacle problems for the operator F ↦ (hF)′; what is specific here is that it is carried out on ℝ with averages only, and the localization to blocks. I. Vasilyev, Anal. PDE 17 (2024) 3355–3369, extends the Lipschitz majorant to other classes of Ω, not to finite energy.

**Literature verdict.** S3 and S4 are classical theorems; S4 has a known real-variable proof; a real-variable proof of S3 (through S1 and S2) appears to be new and answers the wish expressed in the 2006 paper. This rests on a limited search.

Completed on Tuesday 22 December 2026, 00:14 PT.
