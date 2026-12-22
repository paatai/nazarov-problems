Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): N150, statements A, H, B, C, D, E

22 December 2026 (Pacific time). Read in this folder: only `blind_statements_A.md`. Complete proofs of all statements were on file at 03:19, before any literature search; then §2 was replaced by a fully explicit construction, and the first version of §2 became the Appendix (see the disclosure in Section 9).

## 0. Verdicts and route

| Statement | Verdict | Where |
|---|---|---|
| A | **VALID** (complete proof from scratch, with explicit constructions) | §§1–4 |
| H | **VALID** (from A and a real-variable lemma) | §5 |
| B | **VALID** | §6 |
| C | **VALID** | §7 |
| D | **VALID** | §8.1 |
| E | **VALID** (also for σ ≥ 1, where both sides always hold) | §8.2 |

**Route for A.** Fix D*(Λ) < d < σ and ε = π(σ−d).
1. *Points.* There is a Lipschitz function ℓ ∈ L¹(P) with small Lipschitz constant such that intervals of length ≥ ℓ contain at most d′ < d points of Λ per unit length (§1). Each point λ is exchanged against a piece of the density d·dx near λ by adding an explicit compactly supported function ψ((z−λ)/ℓ(λ)). This gives a subharmonic function πd|y|+Σψ with mass at all points of Λ which is ≤ C ℓ on ℝ (§3).
2. *Weight.* It remains to find u ≥ Ω+Cℓ+O(1) in L¹(P) with |D|u ≥ −ε, where |D| = H d/dx. An explicit formula works (§2): v is the supremum over s of peaks of height Ω(s) with power tails (1+|x−s|/(NΩ(s)))^{−2}, and u is v averaged over the scale v. The tails are integrable, and they are so slow that v(y) ≤ C(v(x)+v(x)^{1/3}(|x−y|/N)^{2/3}); this gives |D|u ≥ −C(log N)/N−(small).
3. *Function.* The sum of the two subharmonic functions is replaced by the one with the same boundary values and all mass on ℝ, the mass outside Λ is rounded to integers, and the result is log|f| (§4).

So Ω and Λ enter one and the same construction, with D*(Λ) used only through ℓ and d.

**Tools used for A and H.** Vitali's covering lemma, explicit constructions and elementary estimates; Poisson integrals, bounded functions and their conjugates, outer functions, the Paley–Wiener theorem; Weierstrass products. No form of the first Beurling–Malliavin theorem, of the multiplier theorem or of the completeness theorem is used, and no extremal problem. (The Appendix contains a second proof of the main step by quadratic minimization.)

**Conventions.** "Interval" means bounded interval of positive length; AI is the interval with the centre of I and length A|I|. P_y(x) = y/(π(x²+y²)). C, c denote positive constants that may depend on the data that are fixed in the context. For φ ∈ C_c^∞(ℝ)
 |D|φ(x) = (1/π) PV∫(φ(x)−φ(y))(x−y)^{−2}dy; |D|φ = O(1/x²), and −∂_y(P_y∗φ)|_{y=0} = |D|φ.
For x outside supp φ, |D|φ(x) = −(1/π)∫φ(y)(x−y)^{−2}dy. Intervals of length 0 contribute nothing to Σ|I|²/(1+dist(0,I)²) and are ignored.

---

## 1. Short families and slowly varying functions

**Lemma 1.1.** Let 𝓘 be a family of pairwise disjoint intervals, c > 0.
(i) If 0 ≤ h ∈ L¹(P), A ≥ 1 and ∫_{AI}h dx ≥ c|I|² for all I ∈ 𝓘, then 𝓘 is short.
(ii) If the lengths |I|, I ∈ 𝓘, are bounded, then 𝓘 is short.
(iii) If 0 ≤ h ∈ L¹(P) is Lipschitz and sup_I h ≥ c|I| for all I ∈ 𝓘, then 𝓘 is short.
*Proof.* (i) Let η = 1/(100A) and 𝓘_1 = {I ∈ 𝓘: |I| ≥ η(1+dist(0,I))}. These intervals have length ≥ η, so only finitely many of them meet a given bounded set. If 𝓘_1 were infinite, then |I| → ∞ along 𝓘_1, AI ⊂ [−C|I|,C|I|], and for every R > 0 and all I ∈ 𝓘_1 far out ∫_{AI∖[−R,R]}h ≥ c|I|²−∫_{−R}^Rh ≥ (c/2)|I|², so ∫_{|x|>R}h dP ≥ c′ with c′ independent of R. This contradicts h ∈ L¹(P). So 𝓘_1 is finite. For I ∈ 𝓘_2 = 𝓘∖𝓘_1 the numbers 1+x² (x ∈ 10AI) and 1+dist(0,I)² are comparable. Let 𝓙 ⊂ 𝓘_2 be finite. Choose I_1 ∈ 𝓙 of maximal length, and then I_{i+1} of maximal length among the I ∈ 𝓙 with AI disjoint from AI_1,…,AI_i. Every I ∈ 𝓙 has a first i with AI ∩ AI_i ≠ ∅; then |I| ≤ |I_i| and I ⊂ 3AI_i. The intervals I with the same i are disjoint, so the sum of their |I|² is ≤ |I_i|·3A|I_i|. Hence
 Σ_{𝓙}|I|²/(1+dist(0,I)²) ≤ CΣ_i|I_i|²/(1+dist(0,I_i)²) ≤ CΣ_i∫_{AI_i}h dP ≤ C∫h dP.
(ii) If |I| ≤ L, use (i) with h = 1, A = 1, c = 1/L. (iii) Let L ≥ max(1,c) be a Lipschitz constant of h, x ∈ Ī, h(x) ≥ (c/2)|I|. Then h ≥ c|I|/4 on I ∩ {|t−x| ≤ c|I|/(4L)}, which has measure ≥ c|I|/(4L). Use (i) with A = 1. ∎

**Lemma 1.2.** Let ℬ be a family of intervals such that (α) every subfamily of pairwise disjoint members of ℬ is short, (β) for every η > 0 there is C_η with |I| ≤ η dist(0,I)+C_η for all I ∈ ℬ. Then for 0 < κ ≤ 1 the function ℓ_{ℬ,κ}(x) = sup_{I∈ℬ}(|I|−κ dist(x,I))_+ is finite, κ-Lipschitz (Lipschitz with constant κ), and belongs to L¹(P).
*Proof.* Write ℓ = ℓ_{ℬ,κ}. By (β) with η = κ/2, |I|−κ dist(x,I) ≤ (κ/2)dist(0,I)+C−κ dist(0,I)+κ|x| ≤ κ|x|+C. So ℓ is finite, and it is κ-Lipschitz as a supremum of κ-Lipschitz functions. If ℓ(x) > 0, choose I_x ∈ ℬ with |I_x|−κ dist(x,I_x) > ℓ(x)/2. Then ℓ(x) < 2|I_x| and x ∈ AI_x, A = 1+2/κ. By (β) with a small η, |I_x| ≤ η(|x|+|I_x|/κ)+C_η, hence |I_x| ≤ |x|/(40A) for |x| ≥ x_0. For 2^k ≥ x_0 let B_k = {2^k ≤ |x| < 2^{k+1}, ℓ(x) > 0}. By Vitali's lemma there is a countable family of points x_i ∈ B_k such that the intervals AI_i, I_i = I_{x_i}, are pairwise disjoint and every x ∈ B_k satisfies x ∈ 5AI_i and |I_x| ≤ 2|I_i| for some i. So
 ∫_{B_k}ℓ dP ≤ CΣ_i4|I_i|·5A|I_i|4^{−k} ≤ C_AΣ_i|I_i|²/(1+dist(0,I_i)²).
The intervals I_i of the block k lie in {2^{k−1} < |t| < 2^{k+2}}. So for each residue of k modulo 3 all the I_i together are pairwise disjoint, and the sum over them is finite by (α). As ℓ is bounded on bounded sets, ∫ℓ dP < ∞. ∎

**Corollary 1.3.** Let 0 < κ ≤ 1, A_0 ≥ 1.
(i) If Ω ≥ 0 is Lipschitz and in L¹(P), then Ω(x) = o(|x|) as |x| → ∞, and there is a κ-Lipschitz ℓ ∈ L¹(P) with ℓ ≥ A_0(1+Ω).
(ii) If 0 ≤ w ∈ L¹(P), there is a κ-Lipschitz ℓ ≥ 1 in L¹(P) such that ∫_Iw dx ≤ |I|² for every interval I that contains a point x with |I| ≥ ℓ(x).
(iii) If D*(Λ) < d′, there is a κ-Lipschitz ℓ ≥ A_0 in L¹(P) such that #(Λ∩I) ≤ d′|I| for every interval I that contains a point x with |I| ≥ ℓ(x)/2.
*Proof.* (i) If Ω(s_k) ≥ η|s_k|, |s_k| → ∞, 0 < η < 1, we may assume that the intervals I_k with centre s_k and length η|s_k| are pairwise disjoint. By Lemma 1.1(iii) they form a short family, but |I_k|²/(1+dist(0,I_k)²) ≥ c: contradiction. For the second part replace Ω by 1+Ω, so Ω ≥ 1. Let ℬ = {[s−Ω(s)/2,s+Ω(s)/2]: s ∈ ℝ}. (α) holds by Lemma 1.1(iii), (β) by Ω(s) = o(|s|). Take ℓ = A_0ℓ_{ℬ,κ/A_0}.
(ii) Let ℬ = {I: ∫_Iw > |I|²}. (α) is Lemma 1.1(i). If (β) fails, there are η > 0 and I_n ∈ ℬ with |I_n| > η dist(0,I_n)+n, so |I_n|² < ∫_{|t|<C|I_n|}w dt = o(|I_n|²): contradiction (∫_{|t|<T}w = o(T²) by dominated convergence). Take ℓ = 1+ℓ_{ℬ,κ}.
(iii) Let ℬ = {I: #(Λ∩I) > d′|I|}. A long family of disjoint members of ℬ would give D*(Λ) ≥ d′; so (α) holds. *Proof of (β).* Suppose that there are η ∈ (0,1) and I_n ∈ ℬ with |I_n| > η dist(0,I_n)+n. Fix D*(Λ) < d_1 < d_2 < d′. *Claim:* after a reflection and for infinitely many n there are intervals [a_n,b_n], a_n ≥ 0, with b_n−a_n → ∞, b_n−a_n ≥ (η/2)a_n and #(Λ∩[a_n,b_n]) ≥ d_2(b_n−a_n). This is clear if 0 is not in the interior of infinitely many I_n. Otherwise let −p_n < 0 < q_n be the end points of I_n; we may assume q_n ≥ p_n, so q_n → ∞. If #(Λ∩[0,q_n]) ≥ d_2q_n infinitely often, we are done. If not, #(Λ∩[−p_n,0]) ≥ d′(p_n+q_n)−d_2q_n ≥ d′p_n+(d′−d_2)q_n; this is ≥ d_2p_n and tends to ∞, so p_n → ∞, and the claim holds on the left side. If (a_n) is unbounded, a subsequence of the [a_n,b_n] is pairwise disjoint, and it is long because |I|²/(1+a_n²) ≥ c. If a_n ≤ a for all n, then #(Λ∩[0,b_n]) ≥ d_2(b_n−a) and we can choose n_1 < n_2 < … such that b_{n_{k+1}} ≥ 2b_{n_k} and #(Λ∩(b_{n_k},b_{n_{k+1}}]) ≥ d_1(b_{n_{k+1}}−b_{n_k}); this family is long. In both cases D*(Λ) ≥ d_1: contradiction. Take ℓ = A_0+2ℓ_{ℬ,κ/2}: if x ∈ I ∈ ℬ, then ℓ(x) ≥ A_0+2|I|. ∎

**1.4. Counting.** Let ℓ ≥ 1 be ¼-Lipschitz in L¹(P). Put x_0 = 0, x_{j+1} = x_j+ℓ(x_j) for j ≥ 0 and choose x_{j−1} < x_j with x_j−x_{j−1} = ℓ(x_{j−1}) for j ≤ 0 (possible, since t ↦ t+ℓ(t) is an increasing homeomorphism of ℝ). As ℓ ≥ 1, the intervals I_j = [x_j,x_{j+1}) cover ℝ. On I_j, ¾ℓ(x_j) ≤ ℓ ≤ (5/4)ℓ(x_j), and |I_j| = ℓ(x_j). So if a multiset S satisfies #(S∩I_j) ≤ Cℓ(x_j) for all j, then
 (1.1) Σ_{λ∈S}ℓ(λ)/(1+λ²) ≤ C∫ℓ dP < ∞
(1+t² is comparable on I_j to 1+x_j², since ℓ(x) = o(|x|)).

---

## 2. An explicit majorant

For u ∈ C²(ℝ)∩L¹(P) put |D|u(x) = (1/π)∫_0^∞(2u(x)−u(x+r)−u(x−r))r^{−2}dr; the integral converges absolutely.

**Proposition 2.1.** Let Ω ≥ 0 be Lipschitz and in L¹(P), and let ε > 0. There are a constant C_Ω and a function u ∈ C²(ℝ)∩L¹(P), u > 0, with
 u ≥ Ω−C_Ω and |D|u ≥ −ε on ℝ.
The function u is given by the formulas (2.1), (2.2).

*Construction.* Replacing Ω by 1+Ω we may assume Ω ≥ 1. Let L ≥ 1 be a Lipschitz constant of Ω, ⟨x⟩ = 1+|x|, and let N ≥ 100, R ≥ 1 be numbers to be chosen (N depends on ε only, R on N and Ω). For |s| ≥ R put h_s = Ω(s) and
 b_s(x) = h_s(1+|x−s|/(Nh_s))^{−2}, ψ_s(x) = min(⟨x⟩/⟨s⟩,⟨s⟩/⟨x⟩)², c_s = ψ_sb_s,
 (2.1) v(x) = sup_{|s|≥R}c_s(x).
Let 0 ≤ η ∈ C_c^∞(−1,1), ∫η = 1, and
 (2.2) u(x) = 2∫η((x−y)/v(y))dy.
(Each value Ω(s) is spread to a peak with a power tail of width Nh_s; the exponent 2 makes the tails integrable, and at the same time they are so slow that v cannot increase too fast away from any point, see (2.4).) The constants C below are absolute.

**2.1. Properties of v.** Let θ_R = sup_{|s|≥R}Ω(s)/⟨s⟩; θ_R → 0 as R → ∞ by Corollary 1.3(i). We take R so large that θ_R ≤ 1/(8N).
(a) 0 < v(x) ≤ θ_R⟨x⟩, and v ≥ Ω for |x| ≥ R. Indeed c_s(x) ≤ θ_R⟨s⟩ψ_s(x) ≤ θ_R⟨x⟩ (consider ⟨x⟩ ≤ ⟨s⟩ and ⟨x⟩ > ⟨s⟩), and c_x(x) = Ω(x).
(b) v is Lipschitz with constant 4/N. Indeed |b_s′| ≤ 2/N and |ψ_s′| ≤ 2ψ_s/⟨x⟩ a.e., so |c_s′| ≤ 2/N+2c_s/⟨x⟩ ≤ 2/N+2θ_R ≤ 4/N.
(c) *Growth.* If r = |x−y| ≤ ⟨x⟩/2, then
 (2.3) v(x) ≥ ¼v(y)(1+r/(Nv(y)))^{−2}, and therefore
 (2.4) v(y) ≤ 16v(x)+3v(x)^{1/3}(r/N)^{2/3}.
Proof. Let A = 1+|y−s|/(Nh_s), so b_s(y) = h_sA^{−2} ≤ h_sA. Then b_s(x) ≥ h_s(A+r/(Nh_s))^{−2} = b_s(y)(1+r/(Nh_sA))^{−2} ≥ b_s(y)(1+r/(Nb_s(y)))^{−2}. As ⟨y⟩/⟨x⟩ ∈ [½,3/2], ψ_s(x) ≥ ¼ψ_s(y). With t = b_s(y), ψ = ψ_s(y) ≤ 1, ρ = r/N we have ψt(1+ρ/t)^{−2} ≥ ψt(1+ρ/(ψt))^{−2}. So c_s(x) ≥ ¼c_s(y)(1+r/(Nc_s(y)))^{−2}. The function q ↦ q(1+ρ/q)^{−2} = q³/(q+ρ)² is increasing, so the supremum over s gives (2.3). If r ≤ Nv(y), then (2.3) gives v(y) ≤ 16v(x). If r > Nv(y), then v(x) ≥ ¼v(y)(2r/(Nv(y)))^{−2} = N²v(y)³/(16r²).
(d) *Integral.* For fixed N, ∫v dP → 0 as R → ∞. Proof. Let R be so large that Nh_s ≤ |s|/8 for |s| ≥ R. *First,*
 (2.5) ∫c_s dP ≤ CNh_s²/s².
On |x−s| ≤ |s|/2 use ψ_s ≤ 1, ∫b_sdx = 2Nh_s². For |x−s| > |s|/2 we have b_s(x) ≤ N²h_s³/|x−s|²; on |x| ≤ 2|s| use ψ_s ≤ (⟨x⟩/⟨s⟩)², which gives CN²h_s³s^{−4}∫_{|x|≤2|s|}dx; on |x| > 2|s| use |x−s| ≥ |x|/2, which gives CN²h_s³∫_{|x|>2|s|}x^{−4}dx. Both are ≤ CN²h_s³/|s|³ ≤ CNh_s²/s². *Second,* let k ≥ 0 and S_k = {s: |s| ≥ R, 2^k ≤ |s| < 2^{k+1}}. By Vitali's lemma there are countably many s_i ∈ S_k such that the intervals J_i = (s_i−Nh_{s_i},s_i+Nh_{s_i}) are pairwise disjoint and for each s ∈ S_k there is i with |s−s_i| ≤ N(h_s+h_{s_i}), h_s ≤ 2h_{s_i}. Write h = h_{s_i}. Since q ↦ q(1+a/q)^{−2} is increasing and 1+|x−s_i|/(Nh) ≤ 4+|x−s|/(Nh) ≤ 4(1+|x−s|/(2Nh)),
 b_s(x) ≤ 2h(1+|x−s|/(2Nh))^{−2} ≤ 32b_{s_i}(x),
and ψ_s ≤ 4ψ_{s_i} because ⟨s⟩/⟨s_i⟩ ∈ [½,2]. So sup_{s∈S_k}c_s ≤ 128Σ_ic_{s_i}. *Third,* Ω ≥ h/2 on |t−s_i| ≤ h/(2L), an interval contained in J_i ⊂ {2^{k−1} < |t| < 2^{k+2}}; so h² ≤ 2L∫_{J_i}Ω dt, and h²/s_i² ≤ CL∫_{J_i}Ω dP. Summing (2.5) over i and k we get ∫v dP ≤ CNL∫_{|t|≥R/2}Ω dP → 0.

**2.2. Properties of u.** If |x−y| ≤ v(y) or |x−y| ≤ 2v(x), then ½v(x) ≤ v(y) ≤ 2v(x) by (b). In particular the integrand in (2.2) vanishes for |x−y| > 2v(x). Since v is locally bounded away from 0 and ∞, u ∈ C^∞. For m = 0, 1, 2
 u^{(m)}(x) = 2∫_{|x−y|≤2v(x)}q^{−m}η^{(m)}((x−y)/q)|_{q=v(y)}dy.
If we replace q = v(y) by q = v(x), the integral becomes 2v(x) for m = 0 and 0 for m = 1, 2. The derivative of the integrand in q is ≤ C v(x)^{−m−1} for ½v(x) ≤ q ≤ 2v(x), and |v(y)−v(x)| ≤ (4/N)·2v(x). So
 (2.6) |u(x)−2v(x)| ≤ (C/N)v(x), |u′(x)| ≤ C/N, |u″(x)| ≤ C/(Nv(x)).
Let N ≥ C. Then v ≤ u ≤ 3v. So u ∈ L¹(P), and u ≥ Ω for |x| ≥ R; hence u ≥ Ω−C_Ω with C_Ω = max_{|x|≤R}Ω.

**2.3. The bound for |D|u.** Let x ∈ ℝ, v = v(x). By (a), Nv ≤ ⟨x⟩/8. We estimate 2u(x)−u(x+r)−u(x−r) from below.
- 0 < r < v: by (2.6) it is ≥ −C r²/(Nv). Contribution to ∫…r^{−2}dr: ≥ −C/N.
- v < r < Nv: by (2.6) it is ≥ −C r/N. Contribution ≥ −C(log N)/N.
- Nv < r < ⟨x⟩/2: by (2.4) it is ≥ −3(v(x+r)+v(x−r)) ≥ −C(v+v^{1/3}(r/N)^{2/3}). Contribution ≥ −C(v·(Nv)^{−1}+v^{1/3}N^{−2/3}(Nv)^{−1/3}) = −2C/N.
- r > ⟨x⟩/2: here |x−y| > ⟨x⟩/2 implies ⟨y⟩ ≤ 3|x−y| for y = x±r. Contribution ≥ −∫_{|x−y|>⟨x⟩/2}u(y)(x−y)^{−2}dy ≥ −C∫u dP.
So
 (2.7) |D|u(x) ≥ −C(1+log N)/N−C∫v dP for all x ∈ ℝ.
Choose first N so large that the first term is ≥ −ε/2, and then R so large that the second one is ≥ −ε/2 (by (d)). ∎
(*Remark.* The estimates for r < Nv are two-sided, and 2u(x)−u(x+r)−u(x−r) ≤ 2u(x) ≤ 6v for r > Nv. So also |D|u ≤ C(1+log N)/N. Thus Ω_1 = u+C_Ω ≥ Ω satisfies |Ω_1′| ≤ ε and ||D|Ω_1| ≤ ε if N and then R are large; the upper bounds are not needed below.)

**2.4. The subharmonic function V.** Let u be as in Proposition 2.1, U(x,y) = (P_y∗u)(x) for y > 0, and
 V(x+iy) = ε|y|−U(x,|y|) for y ≠ 0, V(x) = −u(x) for x ∈ ℝ.
*V is continuous and subharmonic in ℂ, and harmonic off ℝ.* Continuity is clear. For φ ∈ C²(ℝ) with compact support −∂_yP_y∗φ = P_y∗(|D|φ). Write u = χu+(1−χ)u with a cut-off χ near a given point; for the second part ∂_yP_y∗((1−χ)u) extends continuously to y = 0 near that point. So −∂_yU(x,y) → |D|u(x) as y → 0+, locally uniformly. Hence ∂_yV(x,0+) = ε+|D|u(x) ≥ 0, and by Green's formula in the two half-planes ∫VΔΦ dxdy = 2∫(ε+|D|u(x))Φ(x,0)dx ≥ 0 for 0 ≤ Φ ∈ C_c^∞(ℂ). ∎

(A second, independent proof of Proposition 2.1 by quadratic minimization is given in the Appendix.)

---

## 3. Local replacement of the points of Λ

**Lemma 3.1.** There is an absolute constant C such that for every K ≥ 4 there is a function ψ: ℂ → [−∞,∞), bounded above, equal to 0 for |z| ≥ 12K, continuous off 0, with ψ(z)−log|z| bounded near 0, such that in the sense of distributions
 (1/2π)Δψ = δ_0−φ(x)dx⊗δ_0(y)+η, η ≥ 0, 0 ≤ φ ≤ ½1_{[−1,1]}+CK^{−3}1_{[−10K,10K]}.
*Proof.* Let A(z) = log|z|−½∫_{−1}^1log|z−t|dt. Then (1/2π)ΔA = δ_0−½1_{[−1,1]}dx⊗δ_0(y), A is bounded above, and for |z| ≥ 2, A(z) = Re(z^{−2}/6+…), so |A| ≤ C|z|^{−2}, |∇A| ≤ C|z|^{−3}. Let χ be a smooth radial cut-off, χ = 1 for |z| ≤ ½, χ = 0 for |z| ≥ 1. Then Δ(χ(z/K)A) = χ(z/K)ΔA+e with e supported in K/2 ≤ |z| ≤ K and |e| ≤ C(K^{−1}K^{−3}+K^{−2}K^{−2}) = C_1K^{−4}.
Let p(x,y) = 100−30|y|+2y²−x², and Γ = max(p,0) for |y| ≤ 7.5, Γ = 0 for |y| > 7.5. As p ≤ 100−225+112.5 < 0 for |y| = 7.5, Γ is continuous. Off ℝ, Γ is locally the maximum of 0 and a function with Laplacian 2, so ΔΓ ≥ 0 there. For |y| < 7.5, p > 0 implies |x| < 10 and |y| < 5 (p(0,5) = 0 and p decreases in |y| for |y| < 7.5). On |z| < 1, p > 0, so ΔΓ = 2 off ℝ there. On ℝ, ΔΓ has the singular part −60·1_{|x|<10}dx⊗δ_0(y). So 0 ≤ Γ ≤ 100, Γ = 0 for |z| ≥ 12.
Put ψ(z) = χ(z/K)A(z)+½C_1K^{−2}Γ(z/K). Off ℝ, Δψ ≥ e+½C_1K^{−2}·K^{−2}·2·1_{|z|<K} ≥ 0. On ℝ the singular part of Δψ is 2πδ_0−π1_{[−1,1]}dx−30C_1K^{−3}1_{|x|<10K}dx. ∎

**Proposition 3.2.** Let D*(Λ) < d < ∞ and A_0 ≥ 1. There are a ¼-Lipschitz function ℓ ≥ A_0 in L¹(P), a function ψ as in Lemma 3.1 (with some K) and a constant C_* such that
 V_Λ(z) = πd|y|+S(z), S(z) = Σ_{λ∈Λ}ψ((z−λ)/ℓ(λ))
is a locally finite sum, V_Λ is subharmonic in ℂ, its Riesz measure (1/2π)ΔV_Λ is ≥ Σ_{λ∈Λ}δ_λ, and S(x) ≤ C_*ℓ(x) for x ∈ ℝ. Moreover Σ_λ∫_ℝ|ψ((x−λ)/ℓ(λ))|dP(x) < ∞.
*Proof.* Choose d′ > 0 with D*(Λ) < d′ < d, then K so large and then κ ≤ 1/(100K) so small that
 (3.1) d′(1+κ)/(1−κ)+C′d′K^{−2} ≤ d,
where C′ is an absolute constant that is fixed below. Let ℓ be the function of Corollary 1.3(iii) for d′, κ, A_0. If |x−λ| ≤ aℓ(λ) and aκ < 1, then ℓ(x)/(1+aκ) ≤ ℓ(λ) ≤ ℓ(x)/(1−aκ), so λ ∈ I := [x−aℓ(x)/(1−aκ),x+aℓ(x)/(1−aκ)]; for a ≥ ½, |I| ≥ ℓ(x)/2, and x ∈ I, so
 (3.2) #{λ ∈ Λ: |x−λ| ≤ aℓ(λ)} ≤ 2ad′ℓ(x)/(1−aκ) (½ ≤ a ≤ 12K).
With a = 12K: the sum S is locally finite, and S(x) ≤ (sup ψ)^+·C_Kd′ℓ(x). The Riesz measure of V_Λ is Λ+(d−ρ)dx⊗δ_0(y)+(a positive measure), where by Lemma 3.1 and (3.2) with a = 1 and a = 10K
 ρ(x) = Σ_λℓ(λ)^{−1}φ((x−λ)/ℓ(λ)) ≤ ((1+κ)/(2ℓ(x)))·2d′ℓ(x)/(1−κ)+CK^{−3}(2/ℓ(x))·40Kd′ℓ(x) ≤ d
by (3.1) with C′ = 80C. So V_Λ is subharmonic (it is continuous with values in [−∞,∞), so it coincides everywhere with the subharmonic function defined by its distributional Laplacian). Finally ∫|ψ((x−λ)/ℓ(λ))|dx = ℓ(λ)∫|ψ(x)|dx, and for |λ| large the support of this function lies in |x| > |λ|/2, because ℓ(λ) = o(|λ|). By Corollary 1.3(iii) with I = I_j ∋ x_j, |I_j| = ℓ(x_j), we have #(Λ∩I_j) ≤ d′ℓ(x_j), and (1.1) gives the last statement. ∎

---

## 4. Proof of Statement A

Let Ω, Λ, σ, M be as in A. Choose d with D*(Λ) < d < σ, ε = π(σ−d). Let ℓ, S, V_Λ, C_* be as in Proposition 3.2 (A_0 = 1). For M_1 ≥ 1 (chosen in 4.3) the function
 w(x) = Ω(x)+C_*ℓ(x)+M_1log(2+x²)
is Lipschitz, ≥ 0 and in L¹(P). Let u be the function of Proposition 2.1 for w (in place of Ω) and ε, so u ≥ w−C_w, and let V be the function of 2.4.

**4.1. Boundary values.** V_tot = V+V_Λ is subharmonic in ℂ. Let v = V_tot|_ℝ. Then on ℝ
 (4.1) v = −u+S ≤ −w+C_w+C_*ℓ = C_w−Ω(x)−M_1log(2+x²),
and v ∈ L¹(P), because u ∈ L¹(P) and S ∈ L¹(P) (Proposition 3.2). Define
 Ṽ(x+iy) = πσ|y|+(P_{|y|}∗v)(x) for y ≠ 0, Ṽ(x) = v(x) for x ∈ ℝ.
*Claim 1. Ṽ is subharmonic in ℂ and harmonic off ℝ; its Riesz measure (carried by ℝ) is ≥ Σ_{λ∈Λ}δ_λ.*
Proof. First, V_tot ≤ Ṽ off ℝ. Indeed V(z) = ε|y|+P_{|y|}∗(V|_ℝ)(x) by definition. In the upper half-plane ψ is subharmonic, bounded above, tends to 0 at ∞, is continuous up to ℝ∖{0}, and near 0 the functions ψ and P_y∗(ψ|_ℝ) both equal log|z|+O(1) (note log|z| = P_y∗log|·|(x)). By the maximum principle with one exceptional boundary point ψ(z) ≤ P_{|y|}∗(ψ|_ℝ)(x) off ℝ. Scale, translate and sum over λ (the sum over λ of the Poisson integrals converges absolutely by the last statement of Proposition 3.2).
Next, v is upper semicontinuous and locally bounded above, so limsup_{z→x}Ṽ(z) ≤ v(x) for x ∈ ℝ: Ṽ is upper semicontinuous. For x ∈ ℝ, r > 0: Ṽ(x) = V_tot(x) ≤ mean of V_tot over |z−x| = r ≤ mean of Ṽ over |z−x| = r. So Ṽ is subharmonic.
Finally let N > 0 and E_N(z) = Σ_{λ∈Λ,|λ|≤N}log|z−λ|. Since the Riesz measure of V_tot is ≥ Λ, V_tot = V^N+E_N with V^N subharmonic. Since E_N(z) = P_{|y|}∗(E_N|_ℝ)(x) off ℝ, the function Ṽ^N built from V^N in the same way satisfies Ṽ^N = Ṽ−E_N off ℝ, V^N ≤ Ṽ^N off ℝ, and by the same argument Ṽ^N is subharmonic. So the Riesz measure of Ṽ is ≥ Σ_{λ∈Λ,|λ|≤N}δ_λ for every N.

**4.2. Rounding.** By Claim 1 the Riesz measure of Ṽ is Λ+ν with a positive locally finite measure ν on ℝ. Let n(t) = ν((0,t]) for t ≥ 0, n(t) = −ν((t,0]) for t < 0, s(t) = ⌊n(t)⌋−n(t) ∈ (−1,0], and let Z be the measure d⌊n(t)⌋, a locally finite sum of point masses with positive integer weights. So ds = Z−ν. Put
 L(z) = −∫s(t)Re[1/(t−z)−t/(1+t²)]dt = −∫s(t)Re[(1+tz)/((t−z)(1+t²))]dt, z ∉ ℝ.
The integral converges absolutely and
 (4.2) |L(x+iy)| ≤ C(log(2+|x|)+log(1/|y|)+1) for 0 < |y| ≤ 1, with an absolute constant C.
(For |t−x| < |x|/2+1 we have |x| ≤ 2|t|+2, so the kernel is ≤ C/|t−z|; for the other t, |t−z| ≥ c(1+|t|+|x|) and the kernel is ≤ C(1+|t|(1+|x|))/((1+t²)(1+|t|+|x|)).) If s has compact support, then L(z) = ∫log|z−t|ds(t)+const; so in general (1/2π)ΔL = Z−ν in ℂ (for |z| < N split s into its parts on |t| < N and |t| ≥ N; the second part gives a harmonic function in |z| < N). Hence Ṽ+L has the distributional Laplacian 2π(Λ+Z). Let g_0 be an entire function with the zero multiset Λ+Z (Weierstrass). Ṽ+L−log|g_0| is locally integrable with Laplacian 0, so it is a.e. equal to a harmonic function Re G_0, G_0 entire. Therefore f_0 = g_0e^{G_0} is an entire function, f_0 ≠ 0, which vanishes on Λ, and
 (4.3) log|f_0(z)| = πσ|y|+(P_{|y|}∗v)(x)+L(z) for z ∉ ℝ.

**4.3. The bound on ℝ.** log|f_0| is subharmonic, so for x ∈ ℝ log|f_0(x)| is at most the mean of (4.3) over the circle |z−x| = 1. The mean of L is ≤ C log(2+|x|) by (4.2). By (4.1)
 P_{|y|}∗v ≤ C_w−P_{|y|}∗Ω−M_1P_{|y|}∗log(2+x²), and P_y∗log(2+x²) = log|x+iy+i√2|² ≥ log(2+x²).
Let L_Ω ≥ 1 be a Lipschitz constant of Ω. For 0 < y ≤ 1 and x′ ∈ ℝ put a = Ω(x′)/L_Ω; then Ω(x′+s) ≥ (Ω(x′)−L_Ω|s|)_+ gives
 (P_y∗Ω)(x′) ≥ Ω(x′)−L_Ω∫_{|s|<a}|s|P_y(s)ds−Ω(x′)∫_{|s|>a}P_y(s)ds ≥ Ω(x′)−C L_Ω(1+log(1+a)) ≥ Ω(x′)−C_Ωlog(2+|x′|),
where C_Ω depends only on Ω. Together, with |Ω(x′)−Ω(x)| ≤ L_Ω for |x′−x| ≤ 1,
 log|f_0(x)| ≤ C−Ω(x)−(2M_1−C′_Ω)log(2+|x|), x ∈ ℝ,
where C′_Ω depends only on Ω (not on M_1; the constant in (4.2) is absolute), and C may depend on everything. Choose M_1 ≥ (M+C′_Ω)/2 at the beginning. Then
 (4.4) |f_0(x)| ≤ C_1(1+|x|)^{−M}e^{−Ω(x)} for all x ∈ ℝ. In particular f_0 ∈ L²(ℝ), since M ≥ 1.

**4.4. The spectrum.** Let F(z) = −∫s(t)[1/(t−z)−t/(1+t²)]dt in ℂ_+. Then Re F = L and Im F = −∫s(t)y|t−z|^{−2}dt ∈ [0,π]. A function with bounded imaginary part in the disc belongs to H² of the disc; so (after a conformal map) L is in ℂ_+ the Poisson integral of its boundary values, which are in L¹(P). By (4.3), log|f_0(z)e^{iπσz}| = P_y∗(v+L|_ℝ)(x) in ℂ_+, and v+L|_ℝ = log|f_0| a.e. on ℝ (let y → 0). So f_0e^{iπσz} is an outer function in ℂ_+ with boundary values in L²(ℝ), hence it belongs to H²(ℂ_+). In the same way (apply this to the conjugate function z ↦ conj f_0(z̄)) f_0e^{−iπσz} ∈ H²(ℂ_−). By the Paley–Wiener theorem the spectrum of f_0 is contained in [−σ/2,σ/2]. The function f(x) = C_1^{−1}e^{iπσx}f_0(x) has all properties required in Statement A. ∎

---

## 5. Statement H

**Lemma 5.1.** Let 0 ≤ w ∈ L¹(P) and Φ(x,y) = ∫w(t)((x−t)²+y²)^{−1}dt, y > 0. There is a 1-Lipschitz function Y ≥ 0 in L¹(P) such that Φ(x,y) < 1 for all x ∈ ℝ and y > Y(x).
*Proof.* *Step 1.* Φ is finite, continuous, decreasing in y. As (x−t)²+η²x² ≥ c_η(x²+t²), Φ(x,η|x|) → 0 as |x| → ∞ for every η > 0; and Φ(x,y) → 0 as y → ∞, uniformly for bounded x. So ℓ_1(x) = sup{y > 0: Φ(x,y) ≥ 1} (sup ∅ = 0) is bounded on bounded sets and o(|x|). Put Y(x) = sup_s(ℓ_1(s)−|x−s|)_+. Then Y is finite and 1-Lipschitz, Y ≥ ℓ_1, Y(x) = o(|x|), and Φ(x,y) < 1 for y > Y(x).
*Step 2. If Y(x) > 0, then Φ(x,Y(x)) ≥ 1/3.* Let 0 < q < 1. There is s with ℓ_1(s)−|x−s| > qY(x), and then y with Φ(s,y) ≥ 1, y > |x−s|, y ≥ qY(x). As (x−t)²+y² ≤ 2(s−t)²+3y², Φ(x,qY(x)) ≥ Φ(x,y) ≥ 1/3. Let q → 1.
*Step 3. Y ∈ L¹(P).* Choose R so that for |x| ≥ R: Y(x) ≤ |x|/8, and ∫w(t)(x−t)^{−2}dt over {|t| ≤ |x|/2 or |t| ≥ 2|x|} is ≤ 1/12 (it is ≤ C∫w(t)(x²+t²)^{−1}dt). Let T > R, E = {R < |x| < T, Y(x) > 0}. By Step 2
 (5.1) ∫_{|x|/2<|t|<2|x|}w(t)((x−t)²+Y(x)²)^{−1}dt ≥ 1/4 for x ∈ E.
For t ∈ ℝ let N(t) = ∫Y(x)((x−t)²+Y(x)²)^{−1}dx over x ∈ E, |t|/4 < |x| < 4|t|. *Claim:* ∫_EYN dP ≤ 42∫_EY dP. Let N = N_a+N_b, where N_a is the part over {Y(x) ≤ 2Y(t)}. Let t ∈ E. If |x−t| ≤ Y(t)/2, then Y(x) ≥ Y(t)/2 and the integrand is ≤ 2/Y(t); if |x−t| > Y(t)/2 and Y(x) ≤ 2Y(t), it is ≤ 2Y(t)(x−t)^{−2}. So N_a(t) ≤ 2+8 = 10. If Y(x) > 2Y(t), then |x−t| ≥ Y(x)−Y(t) ≥ Y(x)/2. So, exchanging the integrals and using 1+t² ≥ (1+x²)/16,
 ∫_EYN_b dP ≤ ∫_E[∫_{|t−x|≥Y(x)/2}(Y(x)/2)Y(x)(x−t)^{−2}·16/(π(1+x²))dt]dx = ∫_E32Y(x)/(π(1+x²))dx = 32∫_EY dP.
Let E_g = {x ∈ E: N(x) ≤ 84}. By the claim ∫_{E∖E_g}Y dP ≤ ½∫_EY dP, so ∫_EY dP ≤ 2∫_{E_g}Y dP. Next, for all t ∈ ℝ
 (5.2) N_g(t) := ∫Y(x)((x−t)²+Y(x)²)^{−1}dx over S_t = E_g∩{|t|/2 < |x| < 2|t|} is ≤ 336.
Indeed let S_t ≠ ∅ and let t′ be a point of the closure of S_t nearest to t. For x ∈ S_t, |x−t′| ≤ 2|x−t|, so N_g(t) ≤ 4∫_{S_t}Y(x)((x−t′)²+Y(x)²)^{−1}dx. If t_k ∈ S_t, t_k → t′, then S_t ⊂ {|t_k|/4 < |x| < 4|t_k|}, so this integral with t_k in place of t′ is ≤ N(t_k) ≤ 84. Use Fatou's lemma. Now multiply (5.1) by Y(x) and integrate dP over E_g. As 1+t² ≤ 4(1+x²) for |t| < 2|x|,
 ¼∫_{E_g}Y dP ≤ ∫w(t)·4/(π(1+t²))·N_g(t)dt ≤ 1344∫w dP.
So ∫_EY dP ≤ C∫w dP with C independent of T, and Y ∈ L¹(P). ∎

**Corollary 5.2.** Let F be an entire function of exponential type with w := log^+|F| ∈ L¹(P). There is a Lipschitz function Ω ≥ 0 in L¹(P) with log^+|F| ≤ Ω on ℝ.
*Proof.* There is a ≥ 0 with log|F(z)| ≤ a|y|+(P_{|y|}∗w)(x) for y ≠ 0 (textbook: Phragmén–Lindelöf principle and Poisson majorants for functions of exponential type). Let x_0 ∈ ℝ, r > 0. The mean of this inequality over the disc |z−x_0| < r gives
 log|F(x_0)| ≤ ar+∫w(t)κ_r(x_0−t)dt, κ_r(q) = (πr²)^{−1}∫∫_{|z|<r}P_{|y|}(x−q)dxdy.
For |q| ≤ 2r integrate first in x: κ_r(q) ≤ 2r/(πr²) ≤ 10r/(π(q²+r²)). For |q| > 2r, |x−q| ≥ |q|/2 and κ_r(q) ≤ 4r/(πq²) ≤ 5r/(π(q²+r²)). So log^+|F(x_0)| ≤ ar+4rΦ(x_0,r). With Y from Lemma 5.1 take r = 1+Y(x_0): log^+|F| ≤ (a+4)(1+Y) =: Ω. ∎

**Proof of Statement H.** Let F, Λ, σ, M be as in H, Ω as in Corollary 5.2, and f the function of Statement A for Ω, Λ, σ, M. Since max(1,|F|) = e^{log^+|F|} ≤ e^Ω, |f(x)|max(1,|F(x)|) ≤ (1+|x|)^{−M}. ∎

---

## 6. Statement B

We prove a little more, which is needed for D.

**Proposition 6.1.** Let f ∈ L²(ℝ), f ≠ 0, have spectrum in an interval of length σ, let ℓ ≥ 1 be Lipschitz and in L¹(P), and let Λ_ℓ be the multiset of the real parts a of all zeros a+ib of f with |b| ≤ ℓ(a) (zeros are repeated according to multiplicity). Then D*(Λ_ℓ) ≤ σ.
(B follows: if f vanishes on Λ, then Λ ⊂ Λ_ℓ for ℓ = 1, and D* is monotone.)
*Proof.* We may assume that the spectrum lies in [−σ/2,σ/2]. Then |f(x+iy)| ≤ C_fe^{πσ|y|}, C_f ≥ 1, and log|f| ∈ L¹(P) (textbook, since f e^{iπσz} ∈ H²(ℂ_+)). Λ_ℓ is locally finite. Suppose D*(Λ_ℓ) > σ. Then there are d > σ and a long family 𝓘 with #(Λ_ℓ∩I) ≥ d|I| for I ∈ 𝓘. Choose δ ∈ (0,1) with c_0 := (1−δ)d−(1+δ)σ > 0.
*A test function.* Let c = 2δ^{−2}, b = 4√c, q(x) = 1−c((|x|−1)_+)², p(x,y) = q(x)−b|y|+cy². For |y| = b/(2c), p ≤ 1−b²/(4c) = −3. Let G = max(p,0) for |y| ≤ b/(2c) and G = 0 for |y| > b/(2c). G is continuous with compact support, 0 ≤ G ≤ 1. Off ℝ, G is locally the maximum of 0 and the function p with Δp = q″+2c ≥ 0; so ΔG ≥ 0 off ℝ. On ℝ, ΔG has the singular part −2b1_{q>0}dx⊗δ_0(y), and {q > 0} ⊂ {|x| < 1+δ}. So ∫_ℝG dx ≤ 2(1+δ); the total mass of ΔG off the singular part is 2b|{q>0}| ≤ 8b (since ∫ΔG = 0); and G(x,y) ≥ 1−b|y| for |x| ≤ 1.
*The estimate.* Let I = (α−r,α+r) (up to end points) and G_I(z) = G((z−α)/r). Let U(z) = log|f(z)|−πσ|y| ≤ log C_f; (1/2π)ΔU = Σδ_{z_k}−σdx⊗δ_0(y), z_k the zeros of f. From ∫UΔG_I = ∫G_IΔU
 2πΣ_kG_I(z_k)−2πσ∫_ℝG_I dx ≤ 8b log C_f+(2b/r)∫_{(1+δ)I}log^−|f|dx.
If sup_Iℓ ≤ δr/b, then every zero z_k = a_k+ib_k with a_k ∈ I, |b_k| ≤ ℓ(a_k) has G_I(z_k) ≥ 1−δ, so the left side is ≥ 2π[(1−δ)d·2r−(1+δ)σ·2r] = 4πc_0r. Hence there are r_0 and c_1 > 0 with
 (6.1) ∫_{(1+δ)I}log^−|f|dx ≥ c_1|I|² if I ∈ 𝓘, |I| ≥ r_0, sup_Iℓ ≤ (δ/2b)|I|.
All other I ∈ 𝓘 satisfy sup_Iℓ ≥ c_2|I|, c_2 = min(δ/(2b),1/r_0) (recall ℓ ≥ 1). The intervals with (6.1) form a short family by Lemma 1.1(i), the others by Lemma 1.1(iii). So 𝓘 is short: contradiction. ∎

---

## 7. Statement C

Let Ω ≥ 0 be Lipschitz and in L¹(P), σ > 0. Put m = 240 and B = σ/6. By Corollary 1.3(i) there is ℓ ∈ L¹(P), κ-Lipschitz with κ = 1/(4m), such that ℓ ≥ A_0(1+Ω) with A_0 = max(1,1/B,20/σ). Let x_j, I_j be the points and intervals of 1.4 for ℓ, ℓ_j = ℓ(x_j), N_j = ⌈Bℓ_j⌉ ≤ 2Bℓ_j. For i = 0,…,m−1 let Λ_i consist of the points x_j, j ≡ i mod m, x_j with multiplicity N_j.

*Claim: D*(Λ_i) ≤ 5B/m < σ/m.* The numbers ℓ_j,…,ℓ_{j+m} differ from ℓ_j by a factor between ¾ and 4/3 (each step changes ℓ by a factor in [1−κ,1+κ], and (1−κ)^m ≥ 1−κm = ¾, (1+κ)^m ≤ e^{1/4} < 4/3). So x_{j+m}−x_j ≥ (¾)mℓ_j. Let J be an interval and let j_1 < … < j_q be the j ≡ i mod m with x_j ∈ J. Then
 #(Λ_i∩J) = Σ_{p≤q}N_{j_p} ≤ Σ_{p<q}2B·(4/(3m))(x_{j_{p+1}}−x_{j_p})+2Bℓ_{j_q} ≤ (8B/(3m))|J|+2B sup_Jℓ.
Suppose that 𝓙 is a family of pairwise disjoint intervals J with #(Λ_i∩J) ≥ (5B/m)|J|. Then sup_Jℓ ≥ (1/m)|J|, and 𝓙 is short by Lemma 1.1(iii). This proves the claim.

By (H), applied to Λ_i and σ/m, there are f_i ∈ L²(ℝ), f_i ≠ 0, with spectrum in [0,σ/m], which vanish on Λ_i. So |f_i(z)| ≤ C_ie^{2π(σ/m)|y|} in ℂ, C_i ≥ 1. Let x ∈ I_j, i ≡ j mod m. f_i has a zero of order ≥ N_j at x_j. By the Schwarz lemma (or Jensen's formula) in the disc |z−x_j| < eℓ_j, since |x−x_j| ≤ ℓ_j,
 |f_i(x)| ≤ e^{−N_j}C_ie^{2πσeℓ_j/m} ≤ C_i exp(−σℓ_j(1/6−2πe/240)) ≤ C_ie^{−σℓ_j/12} ≤ C_ie^{−Ω(x)},
because Ω(x) ≤ ℓ(x)/A_0 ≤ (5/4)ℓ_jσ/20 ≤ σℓ_j/12. Put f = (ΠC_i)^{−1}f_0f_1⋯f_{m−1}. Every x ∈ ℝ lies in some I_j, so |f| ≤ e^{−Ω} on ℝ. f is a product of nonzero entire functions, so f ≠ 0; f ∈ L²(ℝ), and its spectrum lies in [0,σ/m]+…+[0,σ/m] = [0,σ]. ∎

(Only (H), the Schwarz lemma and Lemmas 1.1, 1.2 are used. So the two theorems are equivalent by elementary arguments: Proposition 2.1, which is a form of the first theorem, implies the hard half of the second one by §§3, 4, and this section is the converse.)

---

## 8. Statements D and E

**8.1. Statement D.** *(ii) ⇒ (i).* Let σ′ > σ, choose σ″ ∈ (σ,σ′), and Λ, ℓ, c from (ii) for σ″, so D*(Λ) ≤ σ″ < σ′. Let L ≥ 1 be a Lipschitz constant of ℓ. By Statement A with Ω = K_1ℓ (K_1 is chosen below) there is f ∈ L²(ℝ), f ≠ 0, with spectrum in [0,σ′], vanishing on Λ, |f| ≤ e^{−K_1ℓ} on ℝ. Fix x ∈ ℝ, r = ℓ(x), and let λ_1,…,λ_N be the points λ ∈ Λ with |x−λ| < r. The function h(z) = f(z)/Π(z−λ_i) is entire, so log|h(x)| is at most its mean over |z−x| = 2r, where |z−λ_i| ≥ r. Since f ∈ H²(ℂ_+) and f(z)e^{−2πiσ′z} ∈ H²(ℂ_−),
 log|f(z)| ≤ 2πσ′|y|+(P_{|y|}∗log|f|)(Re z) ≤ 2πσ′|y|−K_1(P_{|y|}∗ℓ)(Re z).
Let z = x+2re^{iϑ}. We have ℓ ≥ r/2 on |t−x| ≤ r/(2L), and P_{|y|}(Re z−t) = |y|/(π|z−t|²) ≥ 2r|sin ϑ|/(9πr²) there. So (P_{|y|}∗ℓ)(Re z) ≥ (r/2)(r/L)·2|sin ϑ|/(9πr) = r|sin ϑ|/(9πL). Take K_1 = 9πL(4πσ′+π/2). Then log|f(z)| ≤ −(π/2)r|sin ϑ| on the circle, and the mean of the right side is −r. Hence log|h(x)| ≤ −r−N log r, i.e.
 |f(x)| ≤ e^{−ℓ(x)}Π_{λ∈Λ,|x−λ|<ℓ(x)}|x−λ|/ℓ(x) ≤ ω(x)/c.
So cf has the properties required in (i).

*(i) ⇒ (ii).* Let σ′ > σ, and let f be as in (i): f ≠ 0, spectrum in [0,σ′], |f| ≤ ω on ℝ. Then w = log^−|f| ∈ L¹(P). Let ℓ be the function of Corollary 1.3(ii) for w and κ = ¼, and Λ = Λ_ℓ as in Proposition 6.1. So D*(Λ) ≤ σ′. Let x ∈ ℝ, r = ℓ(x) ≥ 1. The interval (x−r,x+r) has length ≥ ℓ(x), so ∫_{x−r}^{x+r}w ≤ 4r², and there is t with |t−x| < r and w(t) ≤ 2r, that is, |f(t)| ≥ e^{−2r}. Also log|f(z)| ≤ C+2πσ′|y| in ℂ.
 *(a) Number of zeros.* By Jensen's formula in the disc |z−t| < 12r, f has at most Cr zeros in |z−t| < 6r, hence in |z−x| < 5r.
 *(b) Lower bound.* Let z_k = a_k+ib_k be the zeros of f in D = {|z−x| < 2r}, and 𝔅 the Blaschke product of D with these zeros. h = f/𝔅 has no zeros in D, log|h| ≤ C+4πσ′r ≤ C_2r in D by the maximum principle, and |h(t)| ≥ |f(t)| ≥ e^{−2r}. The function C_2r−log|h| is positive and harmonic in D, |t−x| < r, so by Harnack's inequality C_2r−log|h(x)| ≤ 3(C_2r+2r). At the centre x of D the Blaschke factor of z_k has modulus |x−z_k|/(2r). So
 |f(x)| ≥ e^{−C_3r}Π_{z_k∈D}|x−z_k|/(2r).
If |b_k| > ℓ(a_k), then |x−z_k| ≥ |b_k| > ℓ(a_k) ≥ r−¼·2r = r/2; by (a) these factors together contribute at least 4^{−Cr}. If |b_k| ≤ ℓ(a_k), then a_k is a point of Λ with |x−a_k| < 2r and |x−z_k| ≥ |x−a_k|. All factors |x−λ|/(2r) with |x−λ| < 2r are ≤ 1, so
 (8.1) |f(x)| ≥ e^{−C_4ℓ(x)}Π_{λ∈Λ,|x−λ|<2ℓ(x)}|x−λ|/(2ℓ(x)), x ∈ ℝ, C_4 ≥ 2.
 *(c) End.* Let ℓ̃ = C_4ℓ ≥ 2ℓ, a Lipschitz function ≥ 1 in L¹(P). Replacing 2ℓ(x) by ℓ̃(x) in (8.1) makes the right side smaller (the old factors decrease, the new ones are ≤ 1). As ω ≥ |f|, (ii) holds with Λ, ℓ̃ and c = 1. ∎
 *(d) For E we note:* #{λ ∈ Λ: |x−λ| < 2ℓ(x)} ≤ Cℓ(x) for x ∈ ℝ. Indeed such a λ is the real part of a zero with |b_k| ≤ ℓ(a_k) ≤ (3/2)r, so |x−z_k| < 5r; use (a).

**8.2. Statement E.** *(ii) ⇒ (i).* Let σ′ > σ, σ″ ∈ (σ,σ′), and Z from (ii) for σ″. Let w(n) = log(1/ω(n)) for n ∈ ℤ∖Z and w̄ = Σ_{n∈ℤ∖Z}w(n)1_{[n−1/2,n+1/2)} ∈ L¹(P). Let ℓ be the function of Corollary 1.3(ii) for w̄, κ = ¼. For K_3 > 0 let E = {n ∈ ℤ∖Z: w(n) > K_3ℓ(n)}. *Claim: D*(E) ≤ 12/K_3.* Let x_j, I_j be as in 1.4. The interval I_j′ = [x_j−½,x_{j+1}+½) has length ℓ(x_j)+1 ≤ 2ℓ(x_j), so ∫_{I_j′}w̄ ≤ 4ℓ(x_j)², while each n ∈ E∩I_j contributes more than K_3·¾ℓ(x_j). So #(E∩I_j) ≤ 6|I_j|/K_3. If J is an interval, at most two of the I_j that meet J are not contained in J, and their length is ≤ (4/3)sup_Jℓ. So #(E∩J) ≤ (6/K_3)(|J|+(8/3)sup_Jℓ). If #(E∩J) ≥ (12/K_3)|J| for all members of a disjoint family, then sup_Jℓ ≥ (3/8)|J|, and the family is short by Lemma 1.1(iii). This proves the claim.
D* is subadditive: if d_i > D*(Λ_i) and #((Λ_1∪Λ_2)∩I) ≥ (d_1+d_2)|I| for all members of a family of disjoint intervals, each I satisfies #(Λ_1∩I) ≥ d_1|I| or #(Λ_2∩I) ≥ d_2|I|, so the family is a union of two short ones. Hence D*(Z∪E) ≤ σ″+12/K_3 < σ′ for K_3 large. Statement A gives f ∈ L²(ℝ), f ≠ 0, with spectrum in [0,σ′], f = 0 on Z∪E and |f| ≤ e^{−K_3ℓ}. For n ∈ Z∪E, f(n) = 0 ≤ ω(n); for the other n, |f(n)| ≤ e^{−K_3ℓ(n)} ≤ e^{−w(n)} = ω(n).

*(i) ⇒ (ii).* Let σ′ > σ and f as in (i): |f(n)| ≤ ω(n) for n ∈ ℤ. Apply 8.1 (i) ⇒ (ii), (a)–(d), to f (with |f| in place of ω): this gives ℓ (¼-Lipschitz, ≥ 1, in L¹(P)) and Λ with D*(Λ) ≤ σ′ such that (8.1) and (d) hold. For λ ∈ Λ let n(λ) be the integer with λ ∈ [n(λ)−½,n(λ)+½), and Z = {n(λ): λ ∈ Λ} ⊂ ℤ.
 *D*(Z) ≤ σ′.* Let d > d_1 > D*(Λ) and let 𝓙 be a disjoint family with #(Z∩J) ≥ d|J|. The J with |J| ≤ q := max(1,d_1/(d−d_1)) form a short family. For |J| > q let J^+ be the interval with the same centre and length |J|+1; then #(Λ∩J^+) ≥ #(Z∩J) ≥ d|J| ≥ d_1|J^+|. Order these J from left to right; the J^+ with even number are pairwise disjoint, and so are those with odd number. So both families {J^+} are short, and 𝓙 is short.
 *The sum.* Let n ∈ ℤ∖Z. Then |n−λ| ≥ ½ for all λ ∈ Λ. By (8.1) ω(n) ≥ |f(n)| > 0 and
 log(1/ω(n)) ≤ C_4ℓ(n)+Σ_{λ∈Λ,½≤|n−λ|<2ℓ(n)}log(2ℓ(n)/|n−λ|).
Σ_nℓ(n)/(1+n²) ≤ C∫ℓ dP < ∞. In the double sum, ℓ(n) ≤ 2ℓ(λ) and |n−λ| < 4ℓ(λ) (ℓ is ¼-Lipschitz: ℓ(λ) ≥ ℓ(n)−¼·2ℓ(n)), and 1+λ² ≤ C(1+n²). For fixed λ, Σ_{n:½≤|n−λ|<4ℓ(λ)}log(4ℓ(λ)/|n−λ|) ≤ Cℓ(λ). So the double sum, with the weights 1/(1+n²), is ≤ CΣ_{λ∈Λ}ℓ(λ)/(1+λ²). By (d) and |I_j| = ℓ(x_j) < 2ℓ(x_j) we have #(Λ∩I_j) ≤ Cℓ(x_j), so this is finite by (1.1). ∎
(The hypothesis σ < 1 was not used. For σ ≥ 1 both (i) and (ii) hold for every ω: sin(πx)-type functions vanish on ℤ, and Z = ℤ has D*(ℤ) = 1.)

---

## 9. Checks and remarks

- *The strict inequality in A and H is necessary.* Λ = ℤ, σ = 1 = D*(ℤ), Ω = 0: a function f ∈ L²(ℝ) with spectrum in [0,1] that vanishes on ℤ is 0 (all Fourier coefficients of f̂ on [0,1] vanish).
- *Special cases.* Λ = ∅ in A is the first Beurling–Malliavin theorem for Lipschitz weights; then §3 is not needed and ε = πσ. Ω = 0 is the hard half of the second theorem; then w = C_*ℓ+M_1log(2+x²). Λ = ∅ in H is the multiplier theorem. If Λ is one point of multiplicity N, then ℓ is bounded and only constants change.
- *Where the hypotheses enter.* Ω ∈ L¹(P) and "Lipschitz" enter through θ_R → 0 and through h² ≤ 2L∫_{J}Ω in 2.1(d). D*(Λ) < σ enters only through Corollary 1.3(iii) and ε = π(σ−d) > 0.
- *Why the tails in §2 have the exponent 2.* With tails (1+·)^{−γ}, (2.4) holds with the exponent γ/(1+γ) < 1 in place of 2/3; this makes ∫_{Nv}^∞ converge in 2.3 and removes the logarithmic divergence that every fixed small Lipschitz constant would give. Integrability of the tails needs γ > 1.
- *No circularity.* The proof of A uses Sections 1–4 only; H uses A and Lemma 5.1; B uses Section 1 and log|f| ∈ L¹(P); C uses (H) as a hypothesis; D and E use A and Proposition 6.1.
- *Numerical tests* (not used in the proofs; scripts outside the repository). (1) Explicit majorant (2.1), (2.2) for peaks of height a·2^j at the distances 2^j from one point, j = 2,…,10 (the critical case with many scales): for N = 10, 30, 100 the minimum of |D|u was −0.35, −0.10, −0.05, i.e. −(0.7…1.1)(1+log N)/N; for N = 300 the term with ∫u dP dominates, as (2.7) allows. (2) End-to-end test of §4 with Λ = ∅ (majorant from the Appendix, rounding of the measure, product over about 11 000 and 15 000 zeros): log|f| ≤ −u−0.2log(2+x) in one example, and ≤ −u+4.2log(2+x) in an example with Lipschitz constant about 4; this is the loss predicted in 4.3. (3) Lemma 3.1: K⁴max|e| = 8.4…8.5 for K = 6,…,96. (4) Appendix: |D|u(e^t) = Tg(t) and ∫gTg = X(g)²−m²/π up to about 2·10^{−6}; in the discrete obstacle problem (A.9) holds and the two branches of (A.10) both occur (for large data the minimizer jumps to the branch m ≥ m_+).
- *Corrections to the statements:* none needed. In E the hypothesis σ < 1 can be dropped. In D(ii) one can always take c = 1.
- *Disclosure.* Nothing else in this folder or in the two related folders was opened, and the sheet of N150 was not opened. The classical dictionary (multipliers correspond to functions u with |D|u ≥ −ε; finite energy of Ω(x)/x) was known to me from general knowledge of the subject. Complete proofs of all six statements were on file at 03:19, with the Appendix in the place of §2. I started the literature search at 03:20. The explicit construction in §2 was found at 03:23, after the first search results were on my screen; these contained the statement of the key theorem of the paper [MNH] below, the remark that its proof avoids extremal problems, and one paragraph that describes its dyadic regularization with "tails" of large cells. I did not read that proof. The construction in §2 is a different one (a supremum of peaks with power tails, no dyadic partitions), but the reader should not count §2 as independent of the literature; the Appendix is.

## 10. Literature (searched 03:20–03:25, after complete proofs were on file)

- *The statements A, H, B are known as statements.* B and the case Ω = 0 of A are the second Beurling–Malliavin theorem (Acta Math. 118, 1967), Λ = ∅ in A and H is the first theorem and the multiplier theorem (Acta Math. 107, 1962). The general case of A follows from these theorems by multiplying two functions with spectra in short intervals. So the content of A and H is the proof.
- *The joint problem.* J. Mashreghi, F. Nazarov, V. Havin, *Beurling–Malliavin multiplier theorem: the seventh proof*, St. Petersburg Math. J. 17 (2006), 699–744 [MNH], §3.3: "It would be interesting to find an approach to the admissibility problem suitable for the two classes of majorants, either positive as in Theorem BM1, or vanishing on a discrete set as in Theorem BM2." Statement A with the proof of §§1–4 treats both classes, and majorants of mixed type, in one construction; Statement D characterizes the majorants that are admissible for all σ′ > σ.
- *Theorem 2 of [MNH]:* for 0 ≤ Ω ∈ Lip ∩ L¹(P) and ε > 0 there is Ω_1 ≥ Ω in L¹(P) such that Ω_1 and its Hilbert transform are Lipschitz with constant ε. The remark after (2.7) gives this theorem with a different and shorter construction; for A only the lower bound for |D|u is needed.
- *Other approaches to both theorems.* N. Makarov, A. Poltoratski, *Beurling–Malliavin theory for Toeplitz kernels* (arXiv:math/0702497), prove general versions of both, with a multiplier theorem (finite weighted Dirichlet norm) as a separate step; they call the first theorem "(so far) a necessary step in the proof of BM2". Lecture notes of A. Limani (arXiv:2604.24900) formulate the first theorem as an obstacle-type problem and use Hörmander's method. B. Khabibullin and coauthors (arXiv:2204.11603, 2210.09406) treat entire functions with given zeros and bounds by balayage, in other formulations. I found no single proof of both theorems, and no source for the implication C or for the characterizations D and E.
- *Extent of the search.* Three web searches, seven queries to the arXiv interface, and text searches in [MNH], in the paper of Makarov and Poltoratski and in the lecture notes; so the statements "I found no …" are not proofs of novelty. No page with text of this repository appeared.

---

## Appendix. A second proof of the main step by quadratic minimization

This was my first proof (on file at 03:19). It gives a function u with the same properties in the weak sense, for even data (apply it to w(x)+w(−x)); with the function V of A.7 it can be used in §4 instead of Proposition A.1.

**Proposition A.1.** Let w ≥ 0 be even, Lipschitz and in L¹(P), and let ε > 0. There are a constant C_w and an even function u ≥ 0 with u ≥ w−C_w a.e., ∫u(x)x^{−2}dx < ∞, and
 (A.1) ∫u|D|φ dx ≥ −ε∫φ dx for all φ ∈ C_c^∞(ℝ), φ ≥ 0.

**A.1. The spaces.** For real functions let ⟨u,v⟩ = (1/2π)∫∫(u(x)−u(y))(v(x)−v(y))(x−y)^{−2}dxdy, ‖u‖² = ⟨u,u⟩. Then ⟨u,φ⟩ = ∫u|D|φ dx for φ ∈ C_c^∞(ℝ), u ∈ L²(ℝ), ‖u‖ < ∞. Let O_n = {e^{−n} < |x| < e^n} and 𝓔_n = {u ∈ L²(ℝ): u even, u = 0 a.e. outside O_n, ‖u‖ < ∞}. For u ∈ 𝓔_n
 (A.2) ‖u‖² ≥ (1/π)∫_{O_n}u(x)²∫_{|y|>e^n}(x−y)^{−2}dy dx ≥ c_n∫u²dx,
so 𝓔_n is a Hilbert space with the norm ‖·‖.

**A.2. Logarithmic coordinates.** Let k(r) = cosh r/sinh²r, j(r) = coth r−sgn r, b(r) = 1/(1+cosh r). For real functions g, h with compact support put
 Q(g,h) = (1/2π)∫∫(g(t)−g(s))(h(t)−h(s))k(t−s)dsdt, B(g,h) = (1/π)∫∫g(t)h(s)b(t−s)dsdt,
 J(g,h) = (1/π)lim_{δ→0}∫∫_{|s−t|>δ}h(t)g(s)j(s−t)dsdt.

**Lemma A.2.** Let u, φ ∈ 𝓔_n, u(x) = |x|g(log|x|), φ(x) = |x|^{−1}h(log|x|). Then ∫φ dx = 2∫h dt, ∫u x^{−2}dx = 2∫g dt, and
 (A.3) ½⟨u,φ⟩ = Q(g,h)+B(g,h)−J(g,h)−(2/π)∫h(t)∫_t^∞g(s)ds dt.
*Proof.* The first two formulas are the substitution |x| = e^t. Let first g, h ∈ C_c^∞(ℝ). For x = e^t > 0 and even u
 |D|u(x) = (1/π)PV∫_0^∞(u(x)−u(y))[(x−y)^{−2}+(x+y)^{−2}]dy = (1/π)PV∫(g(t)−e^rg(t+r))k(r)dr =: Tg(t)
(substitute y = xe^r and use 2(1+e^{2r})e^r(1−e^{2r})^{−2} = k(r)). Since e^r−1 = sinh r+(cosh r−1), (e^r−1)k(r) = coth r+cosh r/(1+cosh r) = 2·1_{r>0}+j(r)−b(r). Hence
 Tg(t) = (1/π)PV∫(g(t)−g(t+r))k(r)dr+(1/π)∫g(t+r)b(r)dr−(1/π)PV∫g(t+r)j(r)dr−(2/π)∫_t^∞g(s)ds,
and ½⟨u,φ⟩ = ½∫φ|D|u dx = ∫h Tg dt, which is (A.3). In general let g_η, h_η be mollifications. For functions supported in [−n−1,n+1] the norms ‖u‖+‖u‖_{L²} and Q(g,g)^{1/2}+‖g‖_{L²} are equivalent, with constants depending on n, and similarly for φ and h, because x = ±e^t is a smooth change of variables on this set and k(r) is comparable to r^{−2} for bounded r. Mollification converges in these norms, and both sides of (A.3) are continuous in them (see (A.5) for J). ∎

**A.3. Estimates.** For g ≥ 0 put X(g) = (Q(g,g)+B(g,g))^{1/2} and m(g) = ∫g dt. Since (a−b)²+2ab = a²+b² and k, b ≥ c on [−1,1], X(g)² ≥ c∫∫_{|t−s|<1}(g(t)²+g(s)²)dsdt, so
 (A.4) ‖g‖_{L²} ≤ C X(g) for g ≥ 0.
b is integrable, j(r)−r^{−1}1_{|r|<1} is integrable, and the truncated Hilbert transform is bounded in L². So |B(g,h)|+|J(g,h)| ≤ C‖g‖_{L²}‖h‖_{L²}, |Q(g,h)| ≤ Q(g,g)^{1/2}Q(h,h)^{1/2}, and with an absolute constant C_0
 (A.5) |Q(g,h)|+|B(g,h)|+|J(g,h)| ≤ C_0X(g)X(h) for g, h ≥ 0.
j is odd, so J(g,g) = 0; and ∫g(t)∫_t^∞g(s)dsdt = ½m(g)². So for u = |x|g(log|x|) ∈ 𝓔_n, g ≥ 0, and φ = u/x², i.e. h = g,
 (A.6) ½⟨u,u/x²⟩ = X(g)²−m(g)²/π.
(The operator |D| in the variable t is a positive operator minus an integration; the integration produces the negative term.)

**A.4. The data.** Let G(t) = e^{−t}w(e^t). For t ≥ 0, G is bounded and |G′| ≤ |w′|+G, so there is L ≥ 1 with G ≤ L, |G′| ≤ L on [0,∞); and ∫_0^∞G dt = ∫_1^∞w x^{−2}dx < ∞. For R ≥ 1 and n > log R+2 put
 G_R(t) = G(t)min(1,(t−log R)_+), G_{R,n}(t) = G_R(t)min(1,(n−t)_+).
These functions have Lipschitz constant ≤ 3L. For a function 0 ≤ g ≤ L with Lipschitz constant 3L we have k(r) ≤ C r^{−2} and
 ∫∫_{g(s)≤g(t)}(g(t)−g(s))²(t−s)^{−2}dsdt ≤ ∫∫min(9L²,g(t)²(t−s)^{−2})dsdt = 12L∫g dt,
and B(g,g) ≤ C∫g² ≤ CL∫g. So X(G_{R,n})² ≤ C L∫G_R dt → 0 as R → ∞, uniformly in n. We fix R so large that
 (A.7) δ² := sup_n{(C_0²/4)X(G_{R,n})²+ε∫G_{R,n}dt} satisfies δ² < πε²/4.
Let w_n(x) = |x|G_{R,n}(log|x|) ∈ 𝓔_n (a Lipschitz function with compact support in O_n), 0 ≤ w_n ≤ w.

**A.5. Minimization.** Let 0 ≤ s ≤ 1 and 𝒦_s = {v ∈ 𝓔_n: v ≥ s w_n a.e.}, a nonempty closed convex set. The functional v ↦ ∫v dx is bounded on 𝓔_n by (A.2), so ∫v dx = ⟨e_n,v⟩ with e_n ∈ 𝓔_n. Let u_s be the projection of −εe_n onto 𝒦_s, i.e. the minimizer of ½‖v‖²+ε∫v dx on 𝒦_s. Then
 (A.8) ⟨u_s,v−u_s⟩+ε∫(v−u_s)dx ≥ 0 for all v ∈ 𝒦_s.
*(a) Continuity in s.* Use (A.8) for s with v = u_{s′}+(s−s′)w_n ∈ 𝒦_s, and for s′ with v = u_s+(s′−s)w_n, and add: ‖u_s−u_{s′}‖² ≤ (s−s′)⟨u_s−u_{s′},w_n⟩. So ‖u_s−u_{s′}‖ ≤ |s−s′|‖w_n‖. By (A.2), m(s) := ½∫u_sx^{−2}dx is a continuous function of s; and u_0 = 0, m(0) = 0.
*(b) The identity.* Let θ(x) = e^{−2n}x^{−2} on O_n, so 0 ≤ θ ≤ 1. On O_n θ coincides with a bounded Lipschitz function, so θv ∈ 𝓔_n for v ∈ 𝓔_n. Both functions u_s±θ(u_s−sw_n) belong to 𝒦_s. So (A.8) gives
 (A.9) ⟨u_s,(u_s−sw_n)x^{−2}⟩+ε∫(u_s−sw_n)x^{−2}dx = 0.
*(c) The estimate.* Write u_s = |x|g(log|x|), so g ≥ sG_{R,n} ≥ 0 and m = m(s) = ∫g dt. Divide (A.9) by 2 and use Lemma A.2 with h = g−sG_{R,n}, (A.6) and (A.5). The last term of (A.3) for the pair (g,sG_{R,n}) has a favourable sign: −½⟨u_s,sw_nx^{−2}⟩ ≥ −C_0X(g)X(sG_{R,n}). So
 X(g)²−m²/π+εm ≤ C_0X(g)X(sG_{R,n})+ε∫sG_{R,n}dt ≤ X(g)²+δ²,
that is
 (A.10) εm(s)−m(s)²/π ≤ δ² for 0 ≤ s ≤ 1.
By (A.7) the numbers m with εm−m²/π ≤ δ² form two disjoint sets {m ≤ m_−}, {m ≥ m_+}, m_± = (π/2)(ε±(ε²−4δ²/π)^{1/2}), m_− < m_+. As m(s) is continuous and m(0) = 0, m(1) ≤ m_− ≤ 2δ²/ε. The first inequality in (c) for s = 1 also gives X(g) ≤ C with C independent of n.

**A.6. The limit n → ∞.** Let g_n be the function g of A.5(c) for s = 1. By (A.4) (g_n) is bounded in L²(ℝ). Let g be a weak limit of a subsequence. Then g ≥ G_R a.e. and ∫g dt ≤ 2δ²/ε. Put u(x) = |x|g(log|x|). So u is even, ∫u x^{−2}dx ≤ 4δ²/ε < ∞, u ≥ 0, and u ≥ w for |x| ≥ eR. Hence u ≥ w−C_w with C_w = max_{|x|≤eR}w.
*Proof of (A.1).* Let 0 ≤ φ ∈ C_c^∞(ℝ∖{0}). Since the functions u_n := |x|g_n(log|x|) are even, we may assume that φ is even. For large n, u_n+φ ∈ 𝒦_1, so (A.8) gives ∫u_n|D|φ dx ≥ −ε∫φ dx. Let a be large. For |x| > e^a we have |D|φ(x) ≤ 0 (x is outside supp φ). For |x| < e^{−a}, ∫_{|x|<e^{−a}}u_n||D|φ| ≤ Ce^{−2a}∫u_nx^{−2}dx ≤ Ce^{−2a}. So
 ∫_{e^{−a}<|x|<e^a}u_n|D|φ dx ≥ −ε∫φ dx−Ce^{−2a}.
Let n → ∞ and then a → ∞ (|D|φ = O(x^{−2}), and ∫u x^{−2}dx < ∞): (A.1) holds for φ. For a general 0 ≤ φ ∈ C_c^∞(ℝ) let χ ∈ C_c^∞(−1,1), 0 ≤ χ ≤ 1, χ = 1 near 0, and χ_η(x) = χ(x/η), 0 < η < 1. By scaling ||D|(φχ_η)(x)| ≤ C min(1/η,η/x²) ≤ C′η/x². So |∫u|D|(φχ_η)dx| ≤ C′η∫u x^{−2}dx → 0 as η → 0, and (A.1) for φ(1−χ_η) gives (A.1) for φ. ∎

**A.7. The subharmonic function V.** Let u be as in Proposition A.1 and U(x,y) = (P_y∗u)(x), y > 0. We may use φ = P_y(x−·) in (A.1): the functions φχ(·/N) have |||D|(φχ(·/N))|(s)| ≤ C_{x,y}/(1+s²) uniformly in N ≥ 1, and converge. So −∂_yU(x,y) = ∫u(s)|D|[P_y(x−·)](s)ds ≥ −ε, i.e. y ↦ εy−U(x,y) is nondecreasing on (0,∞). Define
 V(x+iy) = ε|y|−U(x,|y|) for y ≠ 0, V(x) = lim_{y→0+}(εy−U(x,y)) ∈ [−∞,0] for x ∈ ℝ.
*V is subharmonic in ℂ, and V = −u a.e. on ℝ.* Indeed V is the limit, decreasing as δ ↓ 0, of the functions V_δ(x+iy) = ε(|y|+δ)−U(x,|y|+δ). These are continuous in ℂ, harmonic off ℝ, symmetric in y, and ∂_yV_δ(x,0+) = ε−∂_yU(x,δ) ≥ 0; so they are subharmonic. ∎
