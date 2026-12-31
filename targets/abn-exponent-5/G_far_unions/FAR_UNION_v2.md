Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/FAR_UNION_FINAL_D.md` (md5 3d14589486991c4a14b8d15785429375). The cosmetic fix FU1 of the hostile audit D3 is carried out and marked [FIX D3-FU1]. No statement is changed. [M] is MULTIPLIER_v2.md, [AP] is ANY_PARTNER_v2.md, [Th] is THICKENING_v2.md. code_D/pgen.py and pmin.py are not in this folder. "BOUND_FINAL_D.md" is in `../../abn-exponent-4/D_bound/`, "FAR_CONTENTS_FINAL_D.md" in `../../abn-exponent-4/F_far_contents/`, "POINT_REFLECTION_FINAL_A.md" in `../../abn-exponent-4/P_point_reflection/`, "weighted_reflection.md" in `../../abn-exponent-4/R_reflection/`; the other texts of this line are in this folder. The programs named code/... and code_D/... are not in this folder. See `../AUDIT.md`.

# N131: the union of two good sets at a large distance is good (line D)

**Status.** 30 December 2026. Complete proof, no computer (a few logarithms). Quoted: `BOUND_FINAL_D.md` ("[B]", Corollary 2), `MULTIPLIER_FINAL_D.md` ("[M]", Theorem 1 and part (b) of its proof), `ANY_PARTNER_FINAL_D.md` ("[AP]", removal of a part of T in the proof of Theorem 2), and the thickening lemma of `../energy/THICKENING_FINAL_A.md` ("[Th]"): *for P = {u_T ≥ v}, 0 < 1.856γ < v: |P+[−γ/2,γ/2]| ≤ |T|v/(v−1.856γ)*. G is *good* if A*_+(G) ≤ ½|G|, so that A(G,T) ≤ ½|G||T| for every finite union T.

**Theorem A.** *Let S_0 be good, h_0 = |hull S_0|, and let C be an interval with |C| ≤ h_0, |C| ≤ 8|S_0| and dist(C,hull S_0) ≥ 4h_0. Then S_0∪C is good.*

**Theorem B.** *Let S_0 and G be good, h_0 = |hull S_0| ≥ |hull G|, 10^{−5}h_0 ≤ |G| ≤ 8|S_0|, and let the distance of the hulls be ≥ 10h_0. Then S_0∪G is good.*

**Theorem A′ (Section 5).** *Theorem A holds with dist(C,hull S_0) ≥ 2h_0, if |C| ≤ 4|S_0| instead of |C| ≤ 8|S_0|.*

There is no upper bound for the distance, no smallness, and T is arbitrary. *Corollary:* start with a good set and add successively intervals C_k with |C_k| ≤ min{h_{k−1},8|S_{k−1}|} at distances ≥ 4h_{k−1} from the hull (length h_{k−1}) of the set S_{k−1} constructed before; all sets S_k are good.

## 1. A criterion

**Lemma 1.** *Let S = S_0∪G be a finite union, G ⊂ I = [m−c,m+c], I∩S_0 = ∅, S_0 good, H ≥ |hull S|, and A_y(S,T) ≤ β|T| uniformly on G, for all T. Let b > c, γ = β/J(c,b), J(c,b) = ∫_c^b((b²−s²)/(s²−c²))^{1/2}ds, r_0 = dist(m,S_0) > c. Then for all T and x ∈ S_0*
 (1.1) A_x(S,T) ≤ |T|·[½|S_0|+(3.712|S_0|Hγ)^{1/2}+1.856Hγ+βλ], λ = min{1, (b/J(c,b))log(2b/r_0)} (λ = 0 if r_0 ≥ 2b).
*Proof.* |T| = 1. Let v > 1.856γ, P = {u_T ≥ v}. By [AP] A_x(S,T) ≤ Hv+max{0,A_x(S,P)}. By Theorem 1 of [M] for (S,P), S_1 = S_0 (contents ≤ β, since PW_{tP} ⊂ PW_{tT}), for every ε > γ/2
  A_x(S,P) ≤ A_x(S_0,P+[−ε,ε])+E^{S_0}_xψ−γu_{S_0}(x), ψ = β on I, ψ(y) = γ∫_{|y−m|}^b((b²−s²)/(s²−c²))^{1/2}ds for c < |y−m| < b, 0 elsewhere.
In part (b) of the proof there: v_1 := γu_{S_0}−E^{S_0}ψ ≥ V_0, and V_0 = −ψ on ℝ. So E^{S_0}_xψ−γu_{S_0}(x) ≤ ψ(x), also for x ∈ S_0. For |x−m| = r ≥ r_0: ∫_r^b(…)^{1/2}ds ≤ b∫_r^b(s²−c²)^{−1/2}ds ≤ b log(2b/r), so ψ(x) ≤ βλ. S_0 is good, so A_x(S_0,P+[−ε,ε]) ≤ ½|S_0||P+[−ε,ε]|, and for ε → γ/2 [Th] gives ½|S_0|v/(v−1.856γ) = ½|S_0|+½|S_0|·1.856γ/(v−1.856γ). With v = 1.856γ+(½·1.856|S_0|γ/H)^{1/2} the sum is the right side of (1.1). ∎

**Lemma 2.** *For 0 ≤ s < 1: log cot(π(1−s)/4) ≤ (π/2)s(1−s)^{−1/2}. Hence, if two clusters have hulls of lengths h_1 ≥ h_2 and distance g, then B⁺(h_1,h_2,g) ≤ ½h_2(1+h_1/g)^{1/2}.*
*Proof.* Both sides vanish at s = 0. The derivatives are (π/2)/cos(πs/2) and (π/2)(1−s/2)(1−s)^{−3/2}. As cos(πs/2) ≥ 1−s and 1−s/2 ≥ (1−s)^{1/2}, the first one is ≤ (π/2)(1−s)^{−1} ≤ the second one. B⁺ = (((g+h_1)(g+h_2))^{1/2}/π)log cot(πg/(4(g+h_2))) ([B], Corollary 2); put s = h_2/(g+h_2), 1−s = g/(g+h_2). ∎

**Lemma 3.** *J(c,b) ≥ b(log(4b/c)−1.001) if c/b ≤ 10^{−2}.* [J = b(𝐊−𝐄) with the complementary modulus c/b, 𝐊 ≥ log(4b/c), 𝐄 ≤ 1+(c/b)²log(4b/c) ≤ 1.001.] ∎

## 2. Proof of Theorem A
Scale so that h_0 = 1; σ = |C| ≤ 1, c = σ/2, p = dist(C,hull S_0) ≥ 4, H = p+2 ≥ |hull S|, B = 1000H ≥ 6000, b = B/σ. By [B], Corollary 2 and Lemma 2 β = ½ζσ, ζ = (1+1/p)^{1/2} ≤ 1.1181, is a universal bound for C. By Lemma 3 J ≥ (B/σ)(log(8B/σ²)−1.001). With ℓ = log(1/σ) ≥ 0, L_2 = log(8B)−1.001 = log(8000(p+2))−1.001 ≥ 9.77:
  γ ≤ ½ζσ²/(BL_2) ≤ 5.73·10^{−5}σ²/H, (3.712|S_0|Hγ)^{1/2} ≤ (3.712·5.73·10^{−5})^{1/2}σ ≤ .0146σ, 1.856Hγ ≤ .0002σ.
As r_0 ≥ p: λ ≤ log(2B/(pσ))/(log(8B/σ²)−1.001) = (L_1+ℓ)/(L_2+2ℓ), L_1 = log(2B/p) = log(2000(1+2/p)). This is ≤ max{½,L_1/L_2}, and L_1/L_2 decreases in p; at p = 4 it is 8.0064/9.777 < .8190. So βλ ≤ ½·1.1181·.8190σ < .4579σ, and by (1.1)
  A_x(S,T) ≤ |T|(½|S_0|+(.0146+.0002+.4579)σ) ≤ |T|(½|S_0|+.473σ), x ∈ S_0.
On C A_y(S,T) ≤ ½ζσ|T| ≤ |T|(½σ+.0591σ) ≤ |T|(½σ+.473|S_0|), because σ ≤ 8|S_0|. So A*(S) < ½|S|, with a margin. The same estimates hold for S+[−h,h], h → 0 [FIX D3-FU1: here and in Sections 3, 5 read H+2h in place of H, p−2h in place of p, hulls longer by 2h; the inequalities have a margin], with A*(S_0+[−h,h]) → A*_+(S_0) ≤ ½|S_0| in the place of ½|S_0| (in (1.1) only A*(S_0+[−h,h]) enters). So A*_+(S) ≤ ½|S|. ∎

## 3. Proof of Theorem B
h_0 = 1, h_G = |hull G| ≤ 1, σ = |G| ≥ 10^{−5}, c = h_G/2, p ≥ 10 the distance of the hulls, H = p+2, B = 1000H ≥ 12000, b = B/σ. By [B], Corollary 2 (last part) β = ½σ((p+1)(p+h_G))^{1/2}/p ≤ ½σ(1+1/p) is a universal bound for G. J ≥ (B/σ)(log(8B/(σh_G))−1.001) ≥ (B/σ)(L_2+ℓ), ℓ = log(1/σ), 0 ≤ ℓ ≤ 11.52 (σ ≤ h_G ≤ 1), L_2 = log(8000(p+2))−1.001 ≥ 10.47. So γ ≤ ½·1.1σ²/(BL_2) ≤ 5.26·10^{−5}σ²/H, and the second and third term of (1.1) are together ≤ .0141σ. Further λ ≤ log(2B/(pσ))/(L_2+ℓ) = 1−(log(4p)−1.001)/(L_2+ℓ), and
  βλ ≤ ½σ(1+1/p)(1−(log(4p)−1.001)/(L_2+11.52)).
For p = 10 this is ≤ ½σ·1.1·(1−2.687/21.991) < .4829σ [FIX D3-FU1; version 1 had 21.996]. For p ≥ 10 q(p) := (log(4p)−1.001)/(log(8000(p+2))+10.519) increases in p, so (1+1/p)(1−q(p)) decreases. So A_x(S,T) ≤ |T|(½|S_0|+(.0141+.4829)σ) = |T|(½|S_0|+.497σ) for x ∈ S_0, and on G A_y(S,T) ≤ ½σ(1+1/p)|T| ≤ |T|(½σ+.05σ) ≤ |T|(½σ+.4|S_0|). The end is the same as in Section 2. ∎

## 4. Remarks
(1) The numbers 4, 8, 10, 10^{−5} are not optimized. [numerical, code_D/pgen.py: with the exact J and ψ and the best b, (1.1) gives Theorem A for all |C| ∈ [10^{−6}h_0,h_0] from the distance .96h_0 on; code_D/pmin.py: if S_0 is an interval of length 1 and the exit from S_0 is computed exactly, from the distance .80 on, |C| ∈ [10^{−4},1].] For |C| → 0 the limit of the method is dist > ⅓h_0 ([AP], Theorem 3). (2) Theorem B says in particular: in the induction on the number of components of S ("all sets with fewer components are good") a set with a gap that is ≥ 10 times as long as the hulls on both sides, and with comparable masses, is never a minimal exception. (3) (1.1) with S_0 = S minus one group of components is a criterion for ONE set S; T has disappeared.

## 5. Proof of Theorem A′
We use the notation of Section 2 with p ≥ 2, H = p+2, B = 250H ≥ 1000, b = B/σ; ζ = (1+1/p)^{1/2} ≤ 1.2248. Again J ≥ b(log(8B/σ²)−1.001), L_2 = log(8B)−1.001 ≥ 7.986, ℓ = log(1/σ), γ ≤ ½ζσ²/(BL_2) ≤ 3.07·10^{−4}σ²/H; so the second and the third term of (1.1) are ≤ .0338σ+.0006σ.
*A better bound for ψ on S_0.* Let r_0 = p+σ/2 ≤ |x−m|, q = c/r_0 = σ/(2p+σ) ≤ 1/5. For s ≥ r_0 (s²−c²)^{−1/2} ≤ (1−q²)^{−1/2}s^{−1}, and ∫_{r}^b(b²−s²)^{1/2}s^{−1}ds = b log((b+(b²−r²)^{1/2})/r)−(b²−r²)^{1/2} ≤ b(log(2b/r)−1+(r/b)²). As (r_0/b)² ≤ 2·10^{−5}, in the proof of Lemma 1 λ may be replaced by
  λ′ = (1−q²)^{−1/2}(N+ℓ)/(L_2+2ℓ), N = log(2B/p)−1+2·10^{−5} = log(500(1+2/p))−1+2·10^{−5}.
(N+ℓ)/(L_2+2ℓ) ≤ max{½,N/L_2}; N and q decrease in p, L_2 increases; at p = 2 N/L_2 ≤ 5.9078/7.986 < .7398. So βλ′ ≤ ½·1.2248·1.0207·.7398σ < .4625σ (and ½·1.2248·1.0207·½ is smaller), and A_x(S,T) ≤ |T|(½|S_0|+(.0338+.0006+.4625)σ) = |T|(½|S_0|+.4969σ) for x ∈ S_0. On C A_y(S,T) ≤ ½ζσ|T| ≤ |T|(½σ+.1124σ) ≤ |T|(½σ+.45|S_0|), because σ ≤ 4|S_0|. The end is the same as in Section 2. ∎
