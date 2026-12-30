Curated by Paata Ivanisvili

# N162: blind reconstruction no. 2, level 2 (statements of the lemmas were given, no proofs)

Started 2026-12-30 09:14 PST (Pacific time). Only input on the topic: blind_inputs/n162_U_level2.md, md5 825d97344672cbd2d92ab1d26e6e0dc5.
No other file on the problem was opened. Numbering of statements and formulas as in the input file.

## Status table (kept up to date)

| statement | verdict | where |
|---|---|---|
| Lemma 1, 2, 3, 4 | PROVED | Part A |
| assertions inside Section 2, Lemma 5, (3.5) | PROVED | Part B |
| Proposition 8 | PROVED (from Lemmas 5, 7, (3.4), (3.5); the bound N <= e^{M/4} is not needed) | Part C |
| (3.1), Lemma 6, (3.2)-(3.4), zeros of w, leaves | PROVED | Part D |
| Lemma 7 | PROVED | Part E |
| Lemma 9, Proposition 10 | PROVED | Part F |
| Lemma 11, Lemma 13, (7.1), Theorem 12 | PROVED | Part G |

First pass and second pass (line-by-line re-reading, constants, toy computations: Part H) are complete. No statement of the list is false; no statement had to be changed (additions: H3).

# Part A. Lemmas 1 to 4

Harnack's inequality is used in the form: h ≥ 0 harmonic in B(a,ρ), |z−a| ≤ r < ρ ⟹ (ρ−r)/(ρ+r)·h(a) ≤ h(z) ≤ (ρ+r)/(ρ−r)·h(a). For r = ρ/2 the factor is 3. If h ≥ 0 is only known to be harmonic in B(a,ρ′) for all ρ′<ρ, or to be harmonic near the closed disc, nothing changes.

## Lemma 1: PROVED (R ≠ ∅ is tacitly assumed)

The discs B(c,d_c/4) are disjoint, more precisely |c−c′| ≥ max(d_c,d_{c′}) gives for c ≠ c′: a point of B(c′,d_{c′}/4) has distance ≥ |c−c′|−d_{c′}/4 ≥ ¾|c−c′| ≥ ¾d_c from c. So the ring {d_c/4 ≤ |z−c| ≤ 3d_c/4} lies in the closed set D := ℂ∖⋃B(c,d_c/4). On D the polynomial v has no zeros and |v| → ∞ at ∞, so m := min_D|v| is attained at a point z_0 of some circle |z−c| = d/4, d := d_c. Let v_c := v/(z−c); v_c(c) = v′(c), v_c ≠ 0 in B(c,d). On |z−c| = 3d/4 we have |v_c| = |v|/(3d/4) ≥ 4m/(3d); hence h := log|v_c|−log(4m/(3d)) is harmonic and ≥ 0 in B(c,3d/4) (minimum principle), and h(z_0) = log(4m/d)−log(4m/(3d)) = log 3. Harnack (r/ρ = 1/3, factor 2) gives h(c) ≤ 2log 3, that is |v′(c)| ≤ 9·4m/(3d) = 12m/d. So a ≤ d|v′(c)| ≤ 12m. ∎

## Lemma 2: PROVED

U := log|v|−log(a/12) is harmonic in ℂ∖R and, by Lemma 1, U ≥ 0 outside ⋃B(c,d_c/4), in particular in G_0 := {|z| > 1+d/4}. Put s := max(t,dist(ω,R)); so d ≤ t ≤ s ≤ 2. Take c ∈ R with |ω−c| = dist(ω,R) ≤ s, and ρ := s/4 ≤ ½.

(1) *A large value.* By Jensen's formula the mean of log|v| over |z−c| = ρ is log ρ+Σ_{c′≠c}log max(ρ,|c−c′|) ≥ log ρ+log|v′(c)| ≥ log(ρa/d_c) ≥ log(ρa/d). So there is z_1 with |z_1−c| = ρ and U(z_1) ≥ log(12ρ/d) = log(3s/d) > 0.

(2) *Moving outwards.* For |c′| = |ω_1| = 1 the function τ ↦ |(1+τ)ω_1−c′|² = 1+(1+τ)²−2(1+τ)Re(ω_1c̄′) is increasing on τ ≥ 0, and |z−c′| = |z||1/z̄−c′| ≤ |1/z̄−c′| for 0 < |z| ≤ 1. Write z_1 = |z_1|ω_1; |z_1| ∈ [1−ρ,1+ρ] and 1/(1−ρ) ≤ 1+2ρ. So with z_2 := (1+2ρ)ω_1 = (1+s/2)ω_1 every factor of v grows: U(z_2) ≥ U(z_1). Moreover |ω_1−z_1| = ||z_1|−1| ≤ |z_1−c| = ρ, so |ω_1−c| ≤ 2ρ and |z_2−c| ≤ 4ρ = s.

(3) *Harnack chain.* Let z_4 := (1+s/2)ω, z_3 := (1+t)ω. The points z_2, z_4 lie on |z| = 1+s/2, |z_2−z_4| ≤ s+s+s/2, so they are joined by an arc of this circle of length ≤ (π/2)(5/2)s < 4s, whose distance from ∂G_0 is ≥ s/2−d/4 ≥ s/4. With steps of length s/8 in discs of radius s/4 we get U(z_4) ≥ 3^{−32}U(z_2). From z_4 to z_3: if t ≥ s/2, the radial segment between them has length ≤ s/2 and distance ≥ s/4 from ∂G_0, so U(z_3) ≥ 3^{−4}U(z_4). If t < s/2, then s = dist(ω,R), all discs B(c′,d_{c′}/4) are outside B(ω,¾s), U ≥ 0 is harmonic in B(ω,¾s) and z_3, z_4 ∈ B̄(ω,s/2), so U(z_3) ≥ 5^{−2}U(z_4) (factor 5 to and from the centre). In all cases U(z_3) ≥ c_3U(z_2), c_3 := 3^{−36} ∈ (0,1), and U(z_3) ≥ c_3log(3s/d) ≥ c_3log(t/d). ∎

## Lemma 3: PROVED (p even, 0 < α < 1, b = cos(α/2); for (c) b ≥ 3/4, automatic since cos(1/2) > 0.87)

t ↦ cos(t/2) decreases from b to −b on (α,2π−α), and |b cosϑ_r| < b, so t_r ∈ (α,2π−α) exists uniquely and increases with r.

(a) ϑ_{p−1−r} = π−ϑ_r, so t_{p−1−r} = 2π−t_r. For a pair {r,p−1−r} put c = cos(t/2), c_r = cos(t_r/2): |e^{it}−e^{it_r}||e^{it}−e^{−it_r}| = 4|sin((t−t_r)/2)sin((t+t_r)/2)| = 2|cos t−cos t_r| = 4|c²−c_r²| = 2|c−c_r|·2|c−c_{p−1−r}|. Multiplying over the p/2 pairs, |P(e^{it})| = 2^p∏_r|cos(t/2)−b cosϑ_r| = 2^pb^p·2^{1−p}|T_p(cos(t/2)/b)|, since T_p(x) = 2^{p−1}∏(x−cosϑ_r).

(b) |P′(e^{it_r})| = lim_{t→t_r}|P(e^{it})|/|t−t_r| = 2b^p|T_p′(cosϑ_r)|·sin(t_r/2)/(2b), and |T_p′(cosϑ_r)| = p|sin(pϑ_r)|/sinϑ_r = p/sinϑ_r.

(c) sin²(t_r/2) = 1−b²cos²ϑ_r ≥ sin²ϑ_r, so d_r ≤ 1/p; d_r|P′| = b^{p−1} is (b). *Separation.* Let t(ϑ) be defined by cos(t/2) = b cosϑ; then dt/dϑ = 2b q(ϑ), q := sinϑ/sin(t/2) = σ/(σ²+β²(1−σ²))^{1/2}, σ := sinϑ, β² := 1−b². As a function of σ ∈ (0,1] q increases and q/σ decreases, q ≤ 1; and d_r = q(ϑ_r)/p.
 *Neighbours r, r+1 with ϑ_{r+1} ≤ π/2.* Here d_r ≤ d_{r+1} and q(ϑ) ≥ q(ϑ_{r+1})sinϑ/sinϑ_{r+1} on [ϑ_r,ϑ_{r+1}]. With h := π/(2p), ϑ_{r+1} = (2r+3)h:
 t_{r+1}−t_r ≥ 2b p d_{r+1}(cosϑ_r−cosϑ_{r+1})/sinϑ_{r+1} = 2bp d_{r+1}·2sin h·sin(ϑ_{r+1}−h)/sinϑ_{r+1} ≥ 2bp d_{r+1}·(2/p)·(2/3) = (8/3)b d_{r+1},
 because sin h ≥ 2h/π = 1/p and sin(ϑ−h)/sinϑ ≥ (ϑ−h)/ϑ ≥ 2/3. *The middle pair* r = p/2−1: d_r = d_{r+1}, t_{r+1}−t_r ≥ 2b q(ϑ_r)π/p = 2πb d_r. The right half is symmetric. Since t_{r+1}−t_r ≤ 2bπ/p ≤ π, the chord is 2sin((t_{r+1}−t_r)/2) ≥ (2/π)(t_{r+1}−t_r) ≥ (16b/(3π))max(d_r,d_{r+1}) ≥ 1.27max(d_r,d_{r+1}).
 *The pair 0, p−1:* the chord is 2sin t_0 = 4sin(t_0/2)cos(t_0/2) ≥ 4sinϑ_0·b cosϑ_0 = 2b sin(π/p) ≥ 4b/p ≥ 3/p > max d.
 *Arbitrary r ≠ l:* the two arcs of the circle from e^{it_r} to e^{it_l} contain the arcs from e^{it_r} to its two cyclic neighbours, so the smaller of them is at least as long as the smaller of the distances (along the circle) to the two neighbours; so |e^{it_r}−e^{it_l}| ≥ d_r, and ≥ d_l by symmetry. ∎

*Upper bound (used in Part G).* t_{r+1}−t_r ≤ 2πb max(d_r,d_{r+1}), and since q(ϑ)/q(ϑ′) ≤ max(1,sinϑ/sinϑ′), sinϑ ≤ sinϑ′+|ϑ−ϑ′| and sinϑ′ ≥ 1/p on [ϑ_0,ϑ_{p−1}], consecutive gaps satisfy (t_{r+1}−t_r) ≤ (1+2π)(t_r−t_{r−1}) and conversely; also d_{r+1} ≤ (1+π)d_r and conversely.

## Lemma 4: PROVED

Let P_0 := (72e^g)^{1/c_3}. b ≥ 1−α²/8 with α²/8 < 1/8 and log(1−x) ≥ −(9/8)x·(for 0 ≤ x ≤ 1/8), hence b^{p−1} ≥ exp(−(9/64)pα²) ≥ e^{−9/16} > ½.
For c′ ∈ R: P′(c′) = u_S(c′)v_S′(c′), so d_{c′}|v_S′(c′)| = b^{p−1}/|u_S(c′)|, and with a := min_{c′∈R}d_{c′}|v_S′(c′)|, μ := max_R|u_S| we have aμ = b^{p−1} ≥ ½. By Lemma 3(c) Lemmas 1, 2 apply to R with d = 1/p. Let t := X−1 ≥ P_0/p.
 If t ≤ 1 (note t ≥ 1/p): μ|v_S(Xω)| ≥ (aμ/12)(pt)^{c_3} ≥ P_0^{c_3}/24 ≥ e^g.
 If t > 1: for |c| = 1 the quotient |Xω−c|²/|2ω−c|² = (1+X²−2Xγ)/(5−4γ), γ = Re(ωc̄), is increasing in γ ∈ [−1,1] for X ≥ 2 (sign of the derivative: 2(2X−1)(X−2)), so |Xω−c| ≥ ((X+1)/3)|2ω−c|. As (X+1)/3 = (t+2)/3 ≥ max(1,t/3), and R ≠ ∅: μ|v_S(Xω)| ≥ ((t+2)/3)(aμ/12)p^{c_3} ≥ (tp)^{c_3}/72 ≥ e^g.
S = ∅ gives |P(Xω)| ≥ e^g.
(1.2): for c ∈ S, P′(c) = u_S^{(c)}(c)v_S(c), so d_c|u_S^{(c)}(c)| = b^{p−1}/|v_S(c)|. Since |c−c′| ≥ d_{c′} for c′ ∈ R, Lemma 1 gives |v_S(c)| ≥ a/12 = b^{p−1}/(12μ). ∎

# Part B. Section 2: the assertions inside the definitions, and Lemma 5

**Standing conditions** (they are only smallness/largeness conditions in the prescribed order): ε_0 ≤ 10^{−3}; g ≥ 10; P_0 = P_0(g) of Lemma 4 (so P_0 ≥ 72e^{10}); p ≥ p_0 with P_0/p ≤ 1/10, so 1 < X ≤ 1.1 and p log X ∈ [0.9P_0,P_0].

**B1 (sites).** d_r ≥ sinϑ_r/p ≥ sin(π/(2p))/p ≥ p^{−2}, so r_λ/p² ≤ d(c) ≤ r_λ/p. Inside a layer |c−c′| ≥ max(d(c),d(c′)) is Lemma 3(c); for layers λ < λ′, |c−c′| ≥ r_{λ′}(1−1/X) = r_{λ′}P_0/(p+P_0) ≥ r_{λ′}/p ≥ max(d(c),d(c′)). For c, c′ in the same layer p^{−2} ≤ |1−c/c′| ≤ 2.

**B2 (clusters).** If the first different digit of τ, τ′ is the i-th, |τ−τ′| differs from 8^{−i} by at most Σ_{j>i}8^{−j} = 8^{−i}/7. (2.1): for the same site |c_I−c_{I′}| ≥ (6/7)8^{−G}d(c)/10 = (6/7)s_I/ε_0; for different sites ≥ |c−c′|−(d(c)+d(c′))/70 ≥ (34/35)max(d(c),d(c′)) and s_I/ε_0 = 8^{−G}d(c)/10; for I_0 and I of kind (i) |c_I| ≥ (1−1/(70p))r_{λ(I)} ≥ ¾r_0 = ¾s_{I_0}/ε_0. The number of clusters is p2^GM+1+|𝓘_out| ≤ CM. The statement about the discs B(c_I,R_I), B(c_I,2R_I) is 2R_I+R_{I′} ≤ 3max(R_I,R_{I′}).
 *Position:* put A_μ := {ϱ_{μ−1}X^{1/4} < |z| < ϱ_μX^{−1/4}} = {X^{−1/4} < |z|/r_μ < X^{1/4}} (0 ≤ μ < M), A_{−1} := {|z| < ϱ_{−1}X^{−1/4}}, A_M := {|z| > ϱ_{M−1}X^{1/4}}. Then B(c_I,R_I) ⊂ A_{λ(I)} for all I: for kind (i) |z−c| ≤ d(c)/70+8^{−G}d(c)/40 ≤ 0.04r_μ/p, while X^{±1/4} differ from 1 by ≥ P_0/(10p); R_{I_0} = r_0/4 < r_0X^{−3/4}; for outer clusters |c_I| = |c_I−c_{I_0}| ≥ 3R_I, so |z| ≥ (2/3)|c_I| ≥ 4/3. (B.0)
 *C_1(p):* for |z| ≤ 2ε_0r_0, c ∈ Λ_λ: |log|1−z/c|| ≤ 2|z/c| ≤ 4ε_0X^{−λ}; and Σ_λX^{−λ} ≤ X/(X−1) = 1+p/P_0 ≤ 2p.

**B3 (far sites).** σ_p := p·Σ_{j≥1}(−log(1−X^{−(j−1/2)})) < ∞ depends on p, P_0 only. |log|1−x|| ≤ −log(1−|x|) for |x| < 1. Let z ∈ B(c_I,R_I). By (B.0) |z|/r_μ ≥ X^{(λ(I)−μ)−1/2} for μ < λ(I) and |z|/r_μ ≤ X^{−(μ−λ(I))+1/2} for μ > λ(I). Hence for arbitrary subsets S_μ ⊂ Λ_μ
 (B.1) Σ_{μ<λ(I)}Σ_{c′∈S_μ}|log|1−z/c′|−log(|z|/r_μ)| ≤ σ_p, Σ_{μ>λ(I)}Σ_{c′∈S_μ}|log|1−z/c′|| ≤ σ_p.
By B1, |log|u_S(c)|| ≤ 2p log p for c ∈ Λ_λ∖S; so y(λ,S) = −2λ+O(2p log p), y(λ,∅) = −2λ. (B.2)
If I is not main and 0 ≤ λ(I) < M, then |log|u_{S′}(c_I)|| ≤ C for S′ ⊂ Λ_{λ(I)}, because the distances of c_I to the sites of its layer are ≥ (6/7)8^{−G}r_{λ(I)}/(10p²). (B.3)

**B4 (levels).** Let Φ_I := Σ_{μ<λ(I)}log|P_μ(c_I)| (:= 0 for λ(I) ≤ 0). Claim, for all clusters:
 (B.4) β_I = −2λ(I)+Φ_I+O(C).
For main clusters it is the definition without O(C). Let I be another cluster, Ψ(λ′,S′) := y(λ′,S′)+Π_{(λ′,S′)}(c_I)+|λ′−λ(I)|.
 *States with j := λ(I)−λ′ ≥ 1:* Φ_I−Π_{(λ′,S′)}(c_I) = Σ_{λ′<μ<λ(I)}log|P_μ(c_I)|+log|v_{S′}(c_I)| ≥ p log X·Σ_{i=1}^{j−1}(i−½)−σ_p = (p log X/2)(j−1)²−σ_p by (B.1) (the terms log(|c_I|/r_μ) are ≥ (λ(I)−μ−½)log X > 0). So Ψ ≤ −2λ′+Φ_I−(p log X/2)(j−1)²+j+C = −2λ(I)+Φ_I+[3j−(p log X/2)(j−1)²]+C ≤ −2λ(I)+Φ_I+C.
 *States with λ′ = λ(I):* Ψ = −2λ(I)+Φ_I+O(C) by (B.2), (B.3), and Ψ(λ(I),∅) = −2λ(I)+Φ_I.
 *States with λ′ > λ(I):* Π(c_I) = Φ_I+O(C) by (B.1), (B.3) (for I_0: Π(0) = 0), so Ψ = −2λ′+(λ′−λ(I))+Φ_I+O(C) ≤ −2λ(I)+Φ_I+C.
So the maximum is −2λ(I)+Φ_I+O(C) if 0 ≤ λ(I) < M. For I_0: Ψ(0,∅) = 1, so β_{I_0} = O(C), and β_{I_0} ≥ g+C_1(p)+1. For outer I the state (M−1,∅) gives Ψ = −2(M−1)+Φ_I−log|P_{M−1}(c_I)|+1 ≥ −2M+Φ_I−C, C depending on |c_I|. This proves (B.4).

**B5 (formula for Υ).** Claim: for all states and all clusters, k := λ(I)−λ,
 (B.5) Υ_I = (p log X/2)(k^+)²+O(C(1+|k|)).
 *k ≥ 1:* then I is not a main cluster of a site in 𝒱, so Υ_I = β_I−Π(c_I)−y(λ,S) = −2k+Σ_{λ<μ<λ(I)}log|P_μ(c_I)|+log|v_S(c_I)|+O(C) by (B.4), (B.2). By (B.1) this is −2k+Σ_{λ<μ<λ(I)}p log(|c_I|/r_μ)+(p−|S|)log(|c_I|/r_λ)+O(C), and log(|c_I|/r_μ) = (λ(I)−μ)log X+e_I with |e_I| ≤ log X (λ(I) < M) or e_I = log|c_I| ≤ C (outer). So Υ_I = p log X·k(k−1)/2+O(C(1+k)).
 *k ≤ 0, I ≠ I_0 not main:* Π(c_I) = Φ_I+O(C) by (B.1), (B.3); so Υ_I = −2k+O(C). *I = I_c, c ∈ Λ_λ∖S:* see (a); 0 ≤ Υ ≤ 4p log p. *I = I_c, c ∈ 𝒱 (k ≤ 0):* Π^{(c)}(c) = Φ_I+O(C) by (B.1), B1, and log(|c|/(3s_I)) = O(C); so Υ = −2k+O(C). *I = I_0:* Π(0) = 0, Υ = β_{I_0}−y = 2λ+O(C) = −2k+O(C).

## Lemma 5: PROVED, with G_0(p) defined by G_0log 8 ≥ 2p log p+p log 2+σ_p+g

(a) For c ∈ Λ_λ∖S: Υ_{I_c} = −2λ+Σ_{λ′<λ}log|P_{λ′}(c)|−Σ_{λ′<λ}log|P_{λ′}(c)|−log|u_S(c)|+2λ+max_{Λ_λ∖S}log|u_S|, the asserted formula. The other clusters:
 (A) I not main: β_I ≥ g_I+y(λ,S)+Π(c_I)+|k|, so Υ_I ≥ g_I+|k| ≥ g+|k|.
 (B) I = I_c, c ∈ Λ_{λ′}, k = λ′−λ ≥ 1: Υ_I = −2k+Σ_{λ<μ<λ′}log|P_μ(c)|+log|v_S(c)|+max_{Λ_λ∖S}log|u_S|. In the variable z/r_λ (resp. z/r_μ) the functions u_S, v_S, P_μ have the same absolute values as those of Lemma 4, and |c| ≥ Xr_λ, |c| ≥ Xr_μ. So (1.1) gives Υ_I ≥ −2k+(k−1)g+g = k(g−2) ≥ g/2−1+k, because k(g−3) ≥ g−3 ≥ g/2−1.
 (C) I = I_c, c ∈ S (k = 0): Υ_I = log(|c|/(3s_I))−log|u_S^{(c)}(c)|+max_{Λ_λ∖S}log|u_S|, u_S^{(c)} := u_S/(1−z/c). (1.2) in the variable z/r_λ: (d(c)/|c|)|u_S^{(c)}(c)| ≤ 12max|u_S|. So Υ_I ≥ log(d(c)/(36s_I)) = log(10·8^G/(36ε_0)) ≥ G log 8 ≥ g/2−1.
 (D) I = I_c, c ∈ Λ_{λ′}, λ′ < λ: Υ_I = 2|k|+log(|c|/(3s_I))−Σ_{c′∈Λ_{λ′},c′≠c}log|1−c/c′|−Σ_{λ′<μ<λ}log|P_μ(c)|−log|u_S(c)|+max_{Λ_λ∖S}log|u_S| ≥ 2|k|+G log 8−p log 2−σ_p−2p log p ≥ 2|k|+g by B1, (B.1), (B.2) and |c|/(3s_I) ≥ 10·8^Gp/(3ε_0).
(b) The first two assertions are (B.5) with c := p log X/4. Third: k ≥ 0, k′ := λ(I′)−λ ≥ −1, Δ := (λ(I′)−λ(I))^+; then k′^+ ≤ k+Δ, |k′| ≤ 1+k+Δ, so by (B.5) Υ_{I′}−Υ_I ≤ (p log X/2)(2kΔ+Δ²)+C(3+2k+Δ) ≤ C(1+k)(1+Δ)².
(c) (B.4), (B.1): |Φ_I| ≤ pM(M log X+C)+σ_p ≤ CM²; β_{I_0} = O(C) was shown; y: (B.2). ∎

## (3.5): PROVED

ℓ_I(z)−ℓ_I(c_I) is a sum of terms ±(log|z−c′|−log|c_I−c′|) over sites c′ ≠ c_I: if k ≥ 1 over the ≤ pk sites of the layers λ, …, λ(I)−1 not in 𝒱; if k ≤ 0 over sites of 𝒱 in the layers μ ∈ [λ(I),λ]. By (2.1) |c_I−c′| ≥ 3R_I (c′ is the centre of a main cluster). For |z−c_I| ≤ R_I/2 a term is ≤ 1.2|z−c_I|/|c_I−c′| ≤ 0.2. *First assertion:* k ≥ 1: ≤ 0.2pk. k ≤ 0: the layer λ(I) gives ≤ 0.2p, a layer μ > λ(I) gives by |c_I−c′| ≥ c(p)r_μ at most C(p)R_I/r_μ ≤ C(p)X^{−(μ−λ(I))}; sum ≤ C.
*Second:* |z−c_I| ≤ 2s_I. Let I be of kind (i), site c. The site c′ = c gives (if I ≠ I_c) ≤ 1.2·2s_I/|c_I−c| ≤ 2.8ε_0. For c′ ≠ c, |c_I−c′| ≥ (69/70)|c−c′| ≥ (69/70)max(d(c),r_μ/p·1_{μ≠λ(I)}), so the term is ≤ 0.25ε_08^{−G}, and for μ > λ(I) even ≤ 0.25ε_08^{−G}X^{−(μ−λ(I))} (as d(c) ≤ r_{λ(I)}/p). So the total is ≤ pkε_08^{−G} for k ≥ 1 and ≤ 2.8ε_0+ε_08^{−G}p·2p for k ≤ 0: ≤ k/8, resp. ≤ 1, if G ≥ G_1(p). Outer I (k ≥ 1): |c_I−c′| ≥ 1, term ≤ 2.4s_I ≤ 0.024/p, total ≤ 0.024k. *Third:* λ(I_0) = −1, so ℓ_{I_0}(z) = β_{I_0}−Π(z) ≥ g+C_1(p)+y(λ,S)+|λ+1|−C_1(p). ∎

# Part C. Proposition 8 (Lemma 7 and the geometry (3.4) of the leaves are used; they are proved in Parts D, E)

The bound N ≤ e^{M/4} is **not** used below. Only D_J ≥ M⁴ is used.

**C0 (constants).** K_a ≥ 1: an absolute constant ≥ all C_a in Lemma 7 and (3.5) (depends on ε_0 only). θ is chosen with log(1/(2.1θ)) ≥ 2K_a+3, then g ≥ 10K_a+10. C, c, C_2, C_4, C_H, k_0: independent of M, of the state and of the time t. Add p_0 ≥ 1/ε_0, so R_I ≤ 1/(400pε_0) < 1 for outer I.

**C1 (Harnack constants).** For −1 ≤ μ ≤ M let A′_μ := {ϱ_{μ−1}X^{−1/8} < |z| < ϱ_μX^{1/8}} (no lower bound for μ = −1, no upper bound for μ = M). By (B.0) only discs B(c_J,R_J) with λ(J) = μ meet A′_μ. For a set 𝒥 of clusters let O := ℂ∖⋃_{J∈𝒥}B̄(c_J,R_J/4) and Q_μ := {ϱ_{μ−1} ≤ |z| ≤ ϱ_μ (|z| ≤ R_out for μ = M), |z−c_J| ≥ R_J/2 for all J ∈ 𝒥}.
 (H1) If h ≥ 0 is harmonic in {ϱ_μX^{−1/8} < |z| < ϱ_μX^{1/8}}, −1 ≤ μ < M, then min_{|z|=ϱ_μ}h ≥ c_p·max_{|z|=ϱ_μ}h, c_p ∈ (0,1) depending on p only.
 (H2) If h ≥ 0 is harmonic in A′_μ∩O, then max_{Q_μ}h ≤ C_H min_{Q_μ}h.
 (H3) If h ≥ 0 is harmonic in |z| < ϱ_νX^{1/8}, then max_{|z|≤ϱ_ν}h ≤ C_H min_{|z|≤ϱ_ν}h.
Proof: Harnack's inequality on a compact subset of a domain. After division by ϱ_μ, resp. r_μ (r_0 for μ = −1, nothing for μ = M) the domain is one of a finite list which does not depend on M or μ: the centres and radii of the clusters of a layer scale with r_μ, and there are finitely many choices of the subset of 𝒥 in this layer. A′_μ∩O is connected (annulus, disc or exterior domain minus finitely many disjoint closed discs). Since Q_μ∩Q_{μ+1} ⊃ {|z| = ϱ_μ}, (H2) can be chained over adjacent layers. ∎

**C2 (the function).** Induction over the visits that are not first visits. Let x_t be such a visit, the number q+1 ≤ pM of them, and suppose that the previous q took place as asserted: one in each I_c, c ∈ 𝒱(λ,S), for a state (λ,S) (q = |𝒱| < pM determines λ, and S ⊊ Λ_λ), and that for each of them the last sentence of Proposition 8 held. U: set of leaves without a node among x_0, …, x_{t−1} ("unvisited"); V: the other leaves. x_i′ (i ∈ V): the first node in E_i; x_j′ := x_j (j ∈ U); y_c: the second node in I_c, c ∈ 𝒱. Then w_t = ∏_{i∈V}(z−x_i′)∏_{c∈𝒱}(z−y_c). Put
 u := ∏_{j∈U}(z−x_j), H := log|u|, u_j := u/(z−x_j).
With F from Lemma 7 and w = a_w∏(z−x_i): F+H = −log|w_t|−log|a_w|+Σ_{c∈𝒱}log|c|. Let I* = I_{c*}, c* ∈ Λ_λ∖S, Υ_{I*} = 0 (Lemma 5(a)), and
 𝓕 := F+H−y(λ,S)−τ_{I*} = −log|w_t|+const, L_I(z) := ℓ_I(z)−y(λ,S)+τ_I−τ_{I*} (harmonic in B(c_I,R_I)).
The Leja rule says 𝓕(x_t) = m_* := min_K𝓕. 𝒥 := {J: J contains an unvisited leaf}. By induction J ∈ 𝒥 implies: J ≠ I_c for c ∈ 𝒱; λ(J) ≥ λ−1; and λ(J) ≥ λ+1 if λ ≥ 1 (a second visit took place in the layer λ−1). Lemma 7 gives:
 (C.1) for i ∈ V, i ∈ I, z ∈ E_i: 𝓕(z) ≥ L_I(z)+log(δ_I/|z−x_i′|)+H(z)−K_a, and ≤ the same with +K_a, if I ≠ I_c for all c ∈ 𝒱;
 (C.2) for j ∈ U, j ∈ J: |𝓕(x_j)−L_J(x_j)−log(δ_J|u_j(x_j)|)| ≤ K_a.
With k := λ(I)−λ, Lemma 5, (3.5) and |τ_I−τ_{I*}| ≤ K_a+|k|/4 give
 (C.3) for |z−c_I| ≤ 2s_I: L_I(z) ≥ g/2−1−2K_a+|k|/2, if I is none of the I_c with c ∈ Λ_λ∖S; L_{I*}(z) ≤ K_a;
 (C.4) |L_I(z)−Υ_I| ≤ C(1+|k|) for |z−c_I| ≤ R_I/2.

Suppose first U ≠ ∅ (the case U = ∅ is treated at the end of C7). Let x_t ∈ E_i, i ∈ I, i ∈ V, k := λ(I)−λ.

**C3 (Step 1: leaving the cluster).** *There is z_0 with (C.5) H(z_0)+L_I(z_0) ≤ m_*, where z_0 = x_t if I ∉ 𝒥, and |z_0−c_I| = R_I/2 if I ∈ 𝒥.*
By (C.1) and |x_t−x_i′| ≤ 2.1θδ_I: H(x_t)+L_I(x_t) ≤ m_*−log(1/(2.1θ))+K_a (≤ m_*). This settles I ∉ 𝒥. Let I ∈ 𝒥. H̃ := H+L_I is harmonic in B(c_I,R_I) except at the points x_j, j ∈ U∩I. Let D := B̄(c_I,R_I/2)∖⋃_{j∈U∩I}B(x_j,δ_I/4); x_t ∈ D because |x_t−x_j| ≥ 3.9δ_I−1.1θδ_I. Suppose min_DH̃ =: ν is attained at z_1 with |z_1−x_j| = δ_I/4 for some j ∈ U∩I. As the other x_{j′} have distance ≥ 3.9δ_I from x_j, the ring δ_I/4 ≤ |z−x_j| ≤ 3δ_I/4 lies in D, and H̃_j := H̃−log|z−x_j| is harmonic in B(x_j,3.8δ_I). On |z−x_j| = 3δ_I/4 we have H̃_j ≥ ν−log(3δ_I/4), so h := H̃_j−ν+log(3δ_I/4) ≥ 0 inside; h(z_1) = log 3; Harnack (r/ρ = 1/3): h(x_j) ≤ 2log 3, i.e. H̃_j(x_j) ≤ ν−log δ_I+log 12. But H̃_j(x_j) = L_I(x_j)+log|u_j(x_j)|, so (C.2) gives m_* ≤ ν+log 12+K_a ≤ H̃(x_t)+log 12+K_a ≤ m_*−log(1/(2.1θ))+2K_a+log 12 < m_* by the choice of θ (log 12 < 3), a contradiction. So the minimum over D is attained at a point z_0 of the only remaining part of ∂D, |z_0−c_I| = R_I/2, and H̃(z_0) ≤ H̃(x_t) ≤ m_*. ∎
[This is the argument of Lemma 1 with the harmonic weight L_I; it is the only place where θ must be small.]

**C4 (Step 2: a minimum of H at a hole is expensive).** *Let J ∈ 𝒥, m_J := min_{|z−c_J|=R_J/4}H, and let H ≥ m_J for R_J/4 ≤ |z−c_J| ≤ R_J/2. Then*
 (C.6) m_* ≤ m_J−log D_J+sup_{|z−c_J|≤2s_J}L_J+K_a.
Let m := #(U∩J) ≥ 1, H_J := Σ_{j∈U∩J}log|z−x_j|, H^J := H−H_J (harmonic in B(c_J,R_J)). The x_j, j ∈ U∩J, satisfy |x_j−c_J| ≤ 1.1s_J = 4.4ε_0R_J ≤ 0.0044R_J. On |z−c_J| = R_J/2: H_J ≤ m log(0.55R_J), so h := H^J−m_J+m log(0.55R_J) ≥ 0 there and hence inside. At a point z_J with |z_J−c_J| = R_J/4, H(z_J) = m_J: H_J(z_J) ≥ m log(0.245R_J), so h(z_J) ≤ m log(0.55/0.245) ≤ 0.81m. Harnack: h(c_J) ≤ 3·0.81m, and h(x_j) ≤ 1.02h(c_J) ≤ 2.5m, so
 H^J(x_j) ≤ m_J−m log R_J+3.1m (j ∈ U∩J).
By Hadamard's inequality for the Vandermonde determinant ∏_{j≠j′}|x_j−x_{j′}| ≤ m^m(1.1s_J)^{m(m−1)} (ordered pairs in U∩J), so for some j ∈ U∩J: ∏_{j′≠j}|x_j−x_{j′}| ≤ m(1.1s_J)^{m−1}. For this j, with δ_J = s_J/D_J and log m ≤ m−1,
 log(δ_J|u_j(x_j)|) ≤ m log s_J−log D_J+0.1m+(m−1)+m_J−m log R_J+3.1m ≤ m_J−log D_J−m(log(1/(4ε_0))−4.2) ≤ m_J−log D_J,
since log 250 > 5.5. Now (C.2) at x_j is (C.6). ∎

**C5 (Step 3: lower bounds improve inwards).** Let k_+ := max(k,0), μ_0 := λ+k_+ ∈ [λ,M]. For n ≥ 0 with μ_0+n ≤ M let Ω_n := {|z| ≤ ϱ_{μ_0+n}}∖⋃_{J∈𝒥}B(c_J,R_J/4) (no restriction on |z| if μ_0+n = M; ϱ_M = ∞), and
 a_n := H(z_0)−min_{Ω_n}H.
H is harmonic near Ω_n, and H → +∞ at ∞ (U ≠ ∅), so the minimum exists; z_0 ∈ Ω_n (|z_0| ≤ ϱ_{λ(I)} by (B.0)), so a_n ≥ 0. *Claim:*
 (C.7) a_n ≤ max{(1−c_p)a_{n+1}, b_n} if μ_0+n < M; a_n ≤ b_n if μ_0+n = M; b_n := max(0, C_2(1+k_+)(1+n)²−4log M).
The minimum is attained on ∂Ω_n.
 (i) *On the circle |z| = ϱ_μ, μ := μ_0+n < M.* H is subharmonic in ℂ and |z_0| ≤ ϱ_μ, so some z′ with |z′| = ϱ_μ has H(z′) ≥ H(z_0). The function h := H−H(z_0)+a_{n+1} is ≥ 0 on Ω_{n+1}, which contains the annulus of (H1), and h(z′) ≥ a_{n+1}. So h ≥ c_pa_{n+1} on |z| = ϱ_μ, i.e. H ≥ H(z_0)−(1−c_p)a_{n+1} there, and a_n ≤ (1−c_p)a_{n+1}.
 (ii) *On a circle |z−c_J| = R_J/4, J ∈ 𝒥, λ(J) ≤ μ_0+n.* The ring R_J/4 ≤ |z−c_J| ≤ R_J/2 lies in Ω_n, so C4 applies with m_J = min_{Ω_n}H; with (C.5) and D_J ≥ M⁴:
 a_n = H(z_0)−m_J ≤ sup_{|z−c_J|≤2s_J}L_J−L_I(z_0)−log D_J+K_a ≤ C_2(1+k_+)(1+n)²−4log M.
 The last step: let k_J := λ(J)−λ ≥ −1. If k ≥ 0: by (C.4) L_J ≤ Υ_J+C(1+|k_J|), L_I(z_0) ≥ Υ_I−C(1+k), k_J ≤ k+n, and by the third part of Lemma 5(b) Υ_J−Υ_I ≤ C(1+k)(1+n)². If k < 0: −1 ≤ k_J ≤ n and L_J ≤ C(1+n)² by (C.4), Lemma 5(b); and L_I(z_0) ≥ −C: for I ∉ 𝒥 by (C.3) (z_0 = x_t), for I ∈ 𝒥 we have k = −1 and use (C.4), Υ_I ≥ 0. ∎
Iterating (C.7):
 (C.8) a_n ≤ max_{n≤n′≤M−μ_0}(1−c_p)^{n′−n}b_{n′}.
In particular, always a_n ≤ C(1+k_+)(1+n)² (since (1+n′) ≤ (1+n)(1+n′−n)).

**C6 (Step 4: k ≤ k_0, k_0 independent of M).** Let k ≥ 1, n_1 := min(1,M−μ_0), h := H−H(z_0)+a_{n_1}. Then h ≥ 0 on Ω_{n_1} ⊃ A′_{μ_0}∩O, z_0 ∈ Q_{μ_0}, h(z_0) = a_{n_1} ≤ C(1+k). By (H2) h ≤ C(1+k) on Q_{μ_0}, in particular on the circle |z| = ϱ_ν, ν := min(μ_0,M−1) ≥ λ. By the maximum principle
 H ≤ H(z_0)+C(1+k) for |z| ≤ ϱ_ν, in particular near I*.
*Upper bound for m_*:* if I* contains a visited leaf i, choose z ∈ E_i with |z−x_i′| ≥ ½diam E_i ≥ 0.9θδ_{I*}; (C.1), (C.3): m_* ≤ K_a+log(1/(0.9θ))+H(z)+K_a. If I* contains an unvisited leaf j, (C.2) and |u_j(x_j)| ≤ max_{|z−x_j|=δ_{I*}}|u|/δ_{I*} give m_* ≤ K_a+max_{|z−x_j|=δ_{I*}}H+K_a. So m_* ≤ H(z_0)+C(1+k). *Lower bound:* (C.5), (C.4), Lemma 5(b): m_* ≥ H(z_0)+L_I(z_0) ≥ H(z_0)+ck²−C(1+k). Hence ck² ≤ C(1+k), i.e. k ≤ k_0.

**C7 (Step 5: no holes near the layer λ; conclusion).** Now k ≤ k_0. By (C.8), for n ≤ 3
 a_n ≤ η_M := sup{(1−c_p)^{n′−3}C_2(1+k_0)(1+n′)²: n′ ≥ 0, C_2(1+k_0)(1+n′)² > 4log M} → 0 (M → ∞),
because only n′ ≥ c(log M)^{1/2} occur. Let n_1 := min(3,M−μ_0), h := H−H(z_0)+a_{n_1} ≥ 0 on Ω_{n_1}, h(z_0) ≤ η_M; μ_1 := μ_0+2 if n_1 = 3, μ_1 := M if n_1 < 3. Note μ_1 ≥ min(λ+2,M) ≥ λ+1.
*(α) h ≤ C_4η_M on Q_μ for λ−1 ≤ μ ≤ μ_1, and also on {|z| ≤ ϱ_λ} if λ ≥ 1.* If k ≥ −1, then z_0 ∈ Q_{λ(I)}, and at most k_0+5 applications of (H2) suffice. If k < −1, then λ ≥ 1. For λ ≥ 1 no J ∈ 𝒥 has λ(J) ≤ λ, so h is harmonic and ≥ 0 in |z| < ϱ_λX^{1/8}, and (H3) leads from z_0 to |z| = ϱ_λ and gives the second assertion; then use (H2).
*(β) No J ∈ 𝒥 has λ(J) ≤ μ_1.* Let J be such a cluster; λ−1 ≤ λ(J), so |λ(J)−λ| ≤ k_0+3. For M ≥ M_0, C_4η_M ≤ 1, so H ≤ H(z_0)+1 on |z−c_J| = R_J/2 ⊂ Q_{λ(J)}. Let j ∈ U∩J. On this circle |z−x_j| ≥ R_J/4, so by the maximum principle for the polynomial u_j: log|u_j(x_j)| ≤ H(z_0)+1−log(R_J/4). With (C.2), δ_J/R_J = 4ε_0/D_J and L_J(x_j) ≤ C (C.4):
 m_* ≤ L_J(x_j)+log(16ε_0)−log D_J+H(z_0)+1+K_a ≤ H(z_0)+C−4log M.
But m_* ≥ H(z_0)+L_I(z_0) ≥ H(z_0)−C by (C.5) and the bounds for L_I(z_0) in C5(ii) (k ≤ k_0). So 4log M ≤ C, false for M ≥ M_0.
*(γ)* So all leaves of all clusters I′ with λ(I′) ≤ μ_1, in particular with λ(I′) ≤ λ+1, have been visited before the time t. Also I ∉ 𝒥 (λ(I) ≤ μ_0 ≤ μ_1), so z_0 = x_t, and |H−H(x_t)| ≤ max(C_4η_M,η_M) ≤ 1 on Q_λ = {ϱ_{λ−1} ≤ |z| ≤ ϱ_λ} ⊃ I*. Take a leaf i′ of I* and z ∈ E_{i′} with |z−x_{i′}′| ≥ 0.9θδ_{I*}. By (C.1), (C.3)
 m_* ≤ L_{I*}(z)+log(1/(0.9θ))+H(z)+K_a ≤ log(1/(0.9θ))+H(x_t)+1+2K_a,
 m_* = 𝓕(x_t) ≥ L_I(x_t)+log(1/(2.1θ))+H(x_t)−K_a.
Hence L_I(x_t) ≤ 3K_a+1+log(7/3) ≤ 3K_a+2. If I were none of the clusters I_c, c ∈ Λ_λ∖S, then L_I(x_t) ≥ g/2−1−2K_a by (C.3), so g ≤ 10K_a+6, contrary to the choice of g. So x_t lies in I_c with c ∈ Λ_λ∖S.
*U = ∅:* then H ≡ 0, all leaves have been visited, and the computation in (γ) (with H = 0) gives the same conclusion.

**C8 (induction).** The visit number q+1 takes place in I_c, c ∈ Λ_λ∖S, all leaves of clusters with λ(I′) ≤ λ+1 having been visited. The new state is (λ,S∪{c}), or (λ+1,∅) if S∪{c} = Λ_λ; the induction hypothesis holds for it. Start: q = 0, state (0,∅), nothing visited is needed. Since K is infinite, a Leja sequence has pairwise different points and there are only N leaves, so there are infinitely many visits which are not first visits. This proves the induction for q+1 = 1, …, pM. ∎

## Proposition 8: PROVED for M ≥ M_0(ε_0,θ,g,p,G,𝓘_out); the hypothesis N ≤ e^{M/4} is superfluous

*Idea in one paragraph.* H = log|∏(z−unvisited)|. At a visit that is not a first one, the inequality "unvisited leaves were not better" says that H cannot have a minimum at a cluster J with unvisited leaves unless the level of J is higher by ≥ log D_J ≥ 4log M (Hadamard+Harnack, C4). On the other hand on every circle between two layers max H is at least the value at x_t (maximum principle), so by Harnack each layer improves a lower bound of H−H(x_t) by a factor 1−c_p. Levels grow only quadratically in the number of layers, 4log M → ∞ removes all clusters at distance ≤ c(log M)^{1/2}, so H is constant up to o(1) near the layer λ, no unvisited leaf is left there, and the levels Υ_I alone decide.

# Part D. Section 3: (3.1), Lemma 6, the zeros of w, the leaves

**D0.** ε_1 := 28ε_0log(1/ε_0); ε_0 is so small that 500ε_1 ≤ 1/100 (then Λ_1 = 1/(2ε_0) ≥ 500). M is large in this part (depending on all other constants).

**D1 ((3.1)): PROVED.** B_{I′} ⊂ B(c_{I′},R_{I′}) does not meet B(c_I,2R_I) = {|ζ| < Λ_1} for I′ ≠ I. So 𝔤 is harmonic in 1 < |ζ| < Λ_1, zero on |ζ| = 1; by 𝔤(1/ζ̄) := −𝔤(ζ) it extends to Λ_1^{−1} < |ζ| < Λ_1. The antisymmetry gives the expansion of the input file, and the coefficient of log|ζ| is (1/2π)∮∂_n𝔤 ds = ω_I. For |ζ| = r: 𝔤 = ω_Ilog r+Σ_k(r^k−r^{−k})Re(a_ke^{ikφ}); for r > 1, 𝔤 ≥ 0, so |a_k|(r^k−r^{−k}) = |(1/π)∫𝔤e^{−ikφ}dφ| ≤ 2ω_Ilog r. r → Λ_1 gives |a_k| ≤ 4ω_I(log Λ_1)Λ_1^{−k}. For 3/4 ≤ r ≤ 2: |𝔤−ω_Ilog r| ≤ 4ω_Ilog Λ_1·Σ_k(2^k+(4/3)^k)Λ_1^{−k} ≤ 14ω_I(log Λ_1)/Λ_1 ≤ ε_1ω_I. For Λ_1/32 ≤ r ≤ Λ_1/16: 𝔤/ω_I ≥ log(Λ_1/32)−4log Λ_1·Σ_k16^{−k} = (11/15)log Λ_1−log 32 ≥ 1. ∎

## Lemma 6: PROVED (for all M ≥ 1 with D_I ≥ 1)

Let Ĝ be 𝔤 (extended by reflection) on {|z−c_I| ≥ s_I/2 for all I} and, in each disc |ζ| < ½, the harmonic function with the boundary values 𝔤 on |ζ| = ½. Ĝ is continuous in ℂ, harmonic off the circles T_I := {|z−c_I| = s_I/2}, and ΔĜ = 2πσ, where σ lives on ⋃T_I and has on T_I the density (1/2π)·½·[∂_ρ^+Ĝ−∂_ρ^−Ĝ] with respect to dφ, ρ = |ζ| = ½. From D1, ∂_ρ^+Ĝ = 2ω_I+Σ_kk(2^{1−k}+2^{k+1})Re(a_ke^{ikφ}); inside Ĝ = −ω_Ilog 2+Σ_k(2^{−k}−2^k)(2ρ)^kRe(a_ke^{ikφ}), so ∂_ρ^−Ĝ = Σ_k2k(2^{−k}−2^k)Re(a_ke^{ikφ}). Hence the density is (1/2π)(ω_I+Σ_k2k2^kRe(a_ke^{ikφ})), and Σ_k2k2^k|a_k| ≤ 8ω_Ilog Λ_1·Σ_kk(2/Λ_1)^k ≤ 17ω_I(log Λ_1)/Λ_1 ≤ ω_I/2·(as Λ_1 ≥ 500, 17·6.3/500 < ½). So σ_I := σ|T_I is a positive measure of mass ω_I with density ≥ ω_I/(4π). Ĝ−∫log|·−ξ|dσ(ξ) is harmonic in ℂ and bounded near ∞ (both terms are log|z|+O(1), Σω_I = 1), so it is a constant γ.
 Divide T_I into D_I half-open arcs of σ_I-mass ω_I/D_I; the angle of each is ≤ 4π/D_I, the length ≤ 2πs_I/D_I. Choose one point z_{I,l} in each. If |z−c_I| ≥ 3s_I/4, then dist(z,T_I) ≥ s_I/4 and |log|z−ξ|−log|z−ξ′|| ≤ |ξ−ξ′|/(s_I/4) ≤ 8π/D_I on an arc. So |Σ_llog|z−z_{I,l}|−(D_I/ω_I)∫log|z−ξ|dσ_I| ≤ 8π. Moreover 0 ≤ D_I/ω_I−N_0 < 1/ω_I, and for |z| ≤ R_out |∫log|z−ξ|dσ_I| ≤ ω_Imax(|log(s_I/4)|,log(2R_out)) ≤ CMω_I, because s_I ≥ cX^{−M}. With Q_0 := ∏(z−z_{I,l}) and ≤ CM clusters: |log|Q_0|−N_0(𝔤−γ)| ≤ E on the set of the lemma, for a number E ∈ [1,CM²]. Take Q := e^{−N_0γ−2E}Q_0. ∎
[N = ΣD_I ≤ N_0+CM ≤ 2N_0, since N_0 ≥ M⁴; D_I ≥ N_0ω_I ≥ M⁴.]

**D3 (w and (3.2)): PROVED.** *h_I:* for a site c′ of a layer < λ(I), |c_I−c′| ≥ 3R_I, so P_{λ′} ≠ 0 in B(c_I,R_I) and |log|z−c′|−log|c_I−c′|| ≤ −log(1−1/3); with Lemma 5(c): |log|h_I|| ≤ |β_I|+0.41pM ≤ CM². *L_I:* (Q(ξ)−Q(z))/(ξ−z) is a polynomial in z of degree N−1 and analytic in ξ; so L_I is a polynomial of degree ≤ N−1, and the integrand is analytic in ½ < |ζ(ξ)| < R_I/s_I = Λ_1/2, so both circles give the same L_I. Since Q(ξ)−Q(z) = Q(ξ)(1−Q(z)/Q(ξ)), Cauchy's formula gives L_I = h_I−QK_I inside and −QK_I outside Γ_I. *Bound for K_I:* on Γ_I, by (3.1) and Lemma 6, |Q| ≥ exp(N_0ω_I−3E) ≥ e^{M⁴/2}. The two circles have the distance Λ_1s_I/32, so for each z one of them has distance ≥ Λ_1s_I/64 from z, and |K_I(z)| ≤ (Λ_1s_I/16)e^{CM²−M⁴/2}/(Λ_1s_I/64); the sum over ≤ CM clusters is ≤ e^{−M³}. The circles lie in B(c_I,R_I/8), so each z is inside at most one Γ_I; this gives (3.2). [𝒦 depends on the choice of circles; for a fixed choice it is analytic off the circles.]

**D4 ((3.3), (3.4)): PROVED.** For ½ < |ζ| < Λ_1/2 the only zeros of Q inside are the D_I ones on |ζ| = ½, so (1/D_I)log Q changes by 2πi around the annulus: Φ_I exists, winding number 1. Take Γ_I = {|ζ| = Λ_1/16}. In |ζ| < Λ_1/32 the function (1+𝒦)/h_I is analytic and zero-free, so it has a D_I-th root there, and (3.2) becomes (3.3). By Lemma 6
 (D.1) |log|Ξ_I|−(N_0/D_I)𝔤| ≤ (CM²+3E)/D_I ≤ CM^{−2} for 3/4 ≤ |ζ| ≤ Λ_1/32, and N_0/D_I = (1/ω_I)(1+O(M^{−4})).
With (3.1): |log|Ξ_I/ζ|| ≤ 2ε_1 for 3/4 ≤ |ζ| ≤ 2. f := log(Ξ_I/ζ) is single-valued there, and |f′(ζ)| ≤ (2/ρ)max|Re f| with ρ = 1/20 gives |f′| ≤ 80ε_1 for 0.8 ≤ |ζ| ≤ 1.9. Two points ζ, ζ′ of this annulus are joined in it by a path (radial segment, then arc on the smaller circle) of length ≤ 2.6|ζ−ζ′|. So |f(ζ)−f(ζ′)| ≤ 208ε_1|ζ−ζ′| and from Ξ_I(ζ)−Ξ_I(ζ′) = e^{f(ζ′)}[(ζ−ζ′)+ζ(e^{f(ζ)−f(ζ′)}−1)]
 (D.2) |Ξ_I(ζ)−Ξ_I(ζ′)| = (1+O(500ε_1))|ζ−ζ′|, i.e. up to a factor in [0.99,1.01].
So Ξ_I is univalent in 0.8 ≤ |ζ| ≤ 1.9. On |ζ| = 0.8 (1.9) we have |Ξ_I| < 0.9 (> 1.7), the winding numbers are 1, so by the argument principle every ξ with 0.9 ≤ |ξ| ≤ 1.7 is taken exactly once.

**D5 (zeros of w; leaves): PROVED.** *No zeros elsewhere.* If |ζ_I| ≥ Λ_1/32 for all I: Q ≠ 0 there and |Q| → ∞, so |Q| ≥ min over the circles |ζ_I| = Λ_1/32 ≥ e^{M⁴/2}, and |w| ≥ ½e^{M⁴/2}−e^{CM²} > 0. If |ζ_I| ≤ 3/4: by the maximum principle log|Q| ≤ N_0ω_I(log(3/4)+ε_1) ≤ −M⁴/5, so |w| ≥ e^{−CM²}−2e^{−M⁴/5} > 0. If 3/4 < |ζ_I| ≤ 0.8, log|Ξ_I| ≤ log 0.8+2ε_1 < 0; if 1.9 ≤ |ζ_I| ≤ Λ_1/32, by the minimum principle and (3.1) 𝔤 ≥ ω_Imin(log 1.9−ε_1,1) ≥ ω_I/2, so log|Ξ_I| > 0 by (D.1); in both cases w = h_I(Ξ_I^{D_I}−1) ≠ 0. *In 0.8 < |ζ_I| < 1.9* the zeros are the x_{I,l}, l = 0, …, D_I−1, and they are simple because Ξ_I′ ≠ 0. Their number is ΣD_I = N = deg w. They satisfy |log|ζ|| ≤ 2ε_1.
 *Leaves:* a radial segment of length 2θ/D_I about e^{2πil/D_I} is mapped by Ξ_I^{−1} to an analytic arc E_i with diam E_i ∈ [1.9θδ_I,2.1θδ_I], |z−x_i| ≤ 1.1θδ_I on E_i; |e^{2πil/D}−e^{2πil′/D}| = 2sin(π|l−l′|/D) ≥ 4|l−l′|/D gives |x_i−x_{i′}| ≥ 3.9δ_I|l−l′|. The leaves are pairwise disjoint. ∎

# Part E. Lemma 7: PROVED (C_a ≤ 8; one can even take |τ_I−τ_{I′}| ≤ |λ(I)−λ(I′)|/4)

Fix i = (I,l), z ∈ B(x_i,δ_I), D := D_I, ξ_n := e^{2πin/D}, ξ := Ξ_I(z). Quotients are understood by continuity at z = x_i, x_{i}′.

**E1 (w near x_i).** By (D.2) ξ = ξ_l(1+κ), |κ| = (1+O(0.01))|z−x_i|/s_I ≤ 1.01/D. Put v := D log(1+κ); |v| = (1+O(0.02))|z−x_i|/δ_I ≤ 1.05. As |e^v−1| lies between |v|(2−(e^{|v|}−1)/|v|) ≥ 0.2|v| and 1.8|v|, (3.3) gives −log|w(z)|+log|z−x_i| = −log|h_I(z)|+log δ_I+O(2).

**E2 (own cluster; here it matters that the leaves are radial).** *Claim:* |Σ_{l′≠l}log(|z−x_{I,l′}|/|z−x_{I,l′}′|)| ≤ 2. Let Z := Ξ_I^{−1} (values in the ζ-plane), x_{I,l′}′ = c_I+s_IZ(r′ξ_{l′}), |r′−1| ≤ θ/D.
 (i) The derivative in ξ′ of log[(Z(ξ)−Z(ξ′))/(ξ−ξ′)] is [Z(ξ)−Z(ξ′)−Z′(ξ′)(ξ−ξ′)]/((ξ−ξ′)(Z(ξ)−Z(ξ′))). For |ξ|, |ξ′| ∈ [0.97,1.03] it is ≤ 102 in absolute value: if |ξ−ξ′| ≥ 1/50 each of the two terms 1/(ξ−ξ′), Z′(ξ′)/(Z(ξ)−Z(ξ′)) is ≤ 52 by (D.2); if |ξ−ξ′| < 1/50, |Z′| ≤ 1.02 on B(ξ′,1/20), |Z″| ≤ 34 on B(ξ′,1/50), so the numerator is ≤ 17|ξ−ξ′|². So replacing Z(ξ)−Z(·) by ξ−(·) changes the l′-th term by ≤ 102θ/D, the sum by ≤ 102θ.
 (ii) Let n := |l−l′| ≥ 1 (cyclic). |ξ_l−ξ_{l′}| ≥ 4n/D, |ξ−ξ_{l′}| ≥ (4n−1.01)/D ≥ 2.9n/D. With η := (r′−1)ξ_{l′}/(ξ−ξ_{l′}), |η| ≤ θ/(2.9n): log|ξ−ξ_{l′}|−log|ξ−r′ξ_{l′}| = −log|1−η| = Re η+O(|η|²). Since Re[ξ_{l′}/(ξ_l−ξ_{l′})] = Re[1/(e^{iψ}−1)] = −½ and |ξ_{l′}/(ξ−ξ_{l′})−ξ_{l′}/(ξ_l−ξ_{l′})| ≤ (1.01/D)/((2.9n/D)(4n/D)) ≤ 0.1D/n², we get |Re η| ≤ (θ/D)(½+0.1D/n²). Each n occurs at most twice: the sum over l′ is ≤ θ/2+Σ_n2(0.1θ/n²+θ²/(8n²)) ≤ θ. Total ≤ 103θ ≤ 2. ∎

**E3 (other clusters).** For a cluster I′ let e_{I′}(z) := Σ_{i′∈I′}log(|z−x_{i′}|/|z−x_{i′}′|), plus log(|z−c|/|z−y_c|) if I′ = I_c with c ∈ 𝒱. If |z−c_{I′}| ≥ 100s_{I′}, then by |x_{i′}−x_{i′}′| ≤ 1.1θδ_{I′}, |y_c−c| ≤ 1.1s_{I′} and |log|a/b|| ≤ |a−b|/min(|a|,|b|)
 (E.1) |e_{I′}(z)| ≤ 1.3s_{I′}/|z−c_{I′}|, and ≤ 1.2θs_{I′}/|z−c_{I′}| if I′ ≠ I_c for all c ∈ 𝒱.
For z ∈ B(c_I,2s_I), I′ ≠ I: |z−c_{I′}| ≥ 0.99|c_I−c_{I′}| ≥ 700s_{I′} by (2.1). Let T_μ := Σ_{λ(I′)=μ}e_{I′} (0 ≤ μ < M), t_* := ε_0p4^{−G}. The layer μ has p2^G clusters with s_{I′} ≤ ε_08^{−G}r_μ/(10p), r_μX^{−1/4} ≤ |c_{I′}| ≤ r_μX^{1/4}; and X^{−1/4}−X^{−1/2} ≥ 1/p, 1−X^{−1/4} ≥ 1/p. Hence
 (E.2) |T_μ(z)| ≤ t_* for |z| ≤ ϱ_{μ−1}; |T_μ(z)| ≤ t_*r_μ/|z| for |z| ≥ ϱ_μ.
Put **τ_I := Σ_{λ(I)<μ<M}T_μ(0)**. By (E.2) |τ_I−τ_{I′}| ≤ t_*|λ(I)−λ(I′)| ≤ |λ(I)−λ(I′)|/4 for G ≥ G_1(p). *Claim:* |Σ_{I′≠I}e_{I′}(z)−τ_I| ≤ 2 for z ∈ B(c_I,2s_I). Contributions:
 – layers μ < λ(I): r_μ/|z| ≤ X^{−(λ(I)−μ)+1/2}; sum ≤ 2pt_*;
 – layers μ > λ(I): T_μ is harmonic and |T_μ| ≤ t_* in |z| ≤ ϱ_{μ−1}, so by the Schwarz lemma for harmonic functions |T_μ(z)−T_μ(0)| ≤ (8/π)t_*|z|/ϱ_{μ−1} ≤ 3t_*X^{−(μ−1−λ(I))}; sum ≤ 6pt_*;
 – the layer λ(I), same site c: ≤ 1.32ε_08^{−G}Σ_{τ′≠τ}1/|τ−τ′| ≤ 1.32ε_08^{−G}Σ_{i≤G}2^{G−i}(7/6)8^i ≤ 1.32·(14/9)ε_0 ≤ 3ε_0; other sites: |c_I−c_{I′}| ≥ (34/35)d(c′), so ≤ p2^G·0.15ε_08^{−G} ≤ t_*;
 – the central cluster (I ≠ I_0): ≤ 1.3ε_0r_0/(0.9r_0) ≤ 2ε_0; the outer clusters: ≤ 1.3θ by (2.0).
For G ≥ G_1(p) (10p²4^{−G} ≤ 1/4) the sum is ≤ 2. ∎

**E4 (conclusion).** Since Σ_{c∈𝒱}log(|c|/|z−y_c|) = −Π(z)+Σ_{c∈𝒱}log(|z−c|/|z−y_c|), we have in case (a)
 F(z)+log|z−x_i′| = [−log|w(z)|+log|z−x_i|]+Σ_{l′≠l}(…)−Π(z)+Σ_{I′≠I}e_{I′}(z) = −log|h_I(z)|−Π(z)+log δ_I+τ_I+O(6),
and −log|h_I|−Π = ℓ_I. If I = I_c, c ∈ 𝒱, the term of c is −log|1−z/c|+log(|z−c|/|z−y_c|) = log(|c|/|z−y_c|) ≥ log(|c|/(3s_I)), because |z−y_c| ≤ |z−c|+|c−y_c| < 3s_I; the other terms are as before. This is (b). ∎

# Part F. Lemma 9 and Proposition 10

## Lemma 9: PROVED (with exponent 5.5·P_0M/√p)

𝔤 > 0 is harmonic in ℂ∖𝒟.
(1) *The corridor.* A cluster B_I of kind (i), site c, lies in B(c,|c|/(60p)), so its points have |arg z| ≥ α−1/(50p) > α/2 = p^{−1/2} (all sites have |arg c| > α). For x ∈ [r_0/2,1] the disc B(x,αx/5) lies in {|arg z| < α/2}, avoids B_{I_0} (x(1−α/5) > ε_0r_0) and the outer clusters (|z| ≥ 1.9). So 𝔤(x′) ≥ 𝔤(x)/3 for |x′−x| ≤ αx/10. To go from 1 to r_λ ≥ X^{−M} by steps x → x(1−α/10) one needs ≤ 1+10M log X/α ≤ 1+5MP_0/√p steps (log X ≤ P_0/p, α = 2p^{−1/2}). Hence 𝔤(r_λ) ≥ ⅓e^{−5.5MP_0/√p}𝔤(1), 0 ≤ λ < M.
(2) *The start.* 𝒟 ⊂ B(0,R_out), so 𝔤 ≥ log 2 on |z| = 2R_out. The domain {|z| > X^{−3/4}}∖⋃_{outer}B_I does not depend on M, is connected, contains 1 and the circle |z| = 2R_out, and 𝔤 is positive harmonic in it (all other clusters lie in |z| < X^{−3/4}, by (B.0)). So 𝔤(1) ≥ c, and 𝔤 ≥ c on |z−c_I| = 2s_I for outer I.
(3) *From the corridor to a cluster of the layer λ.* A′_λ∖⋃_{λ(I′)=λ}B_{I′}, divided by r_λ, is a fixed domain (independent of λ, M); it contains r_λ and the circles |z−c_I| = 2s_I, λ(I) = λ. So 𝔤 ≥ c𝔤(r_λ) on these circles. For I_0 use in the same way {|z| < ϱ_0}∖(B_{I_0}∪⋃_{λ(I′)=0}B_{I′}) (divided by r_0), which contains r_0 and |z| = 2s_{I_0}.
(4) The mean of 𝔤 over |ζ| = 2 is ω_Ilog 2. So ω_I ≥ c·exp(−5.5P_0M/√p) for all I, and N ≤ 2N_0 = 2M⁴/min ω_I ≤ exp(5.5P_0M/√p+5log M) for large M. ∎ [For 5.5P_0/√p ≤ 1/8 this is ≤ e^{M/4}.]

## Proposition 10: PROVED, with p_0 defined by 7P_0/√p_0 ≤ 1/4 (and the standing conditions)

By Proposition 8 the visit number pM is x_n, it takes place in a main cluster I° = I_{c°} of the layer M−1, the state before it is (M−1,S), S = Λ_{M−1}∖{c°}, and all leaves of clusters with λ(I) ≤ M, that is all N leaves, have been visited before the time n. So x_0, …, x_{n−1} are N first visits and pM−1 others: n = N+pM−1. As pM ≤ M⁴ ≤ N, log n ≤ log(2N) ≤ 5.5P_0M/√p+6log M.
 Now U = ∅ and F = −log|w_n|+const on the whole plane (C2 with t = n). Let i be a leaf of I_0; by Proposition 8 E_i contains exactly one node x_k = x_i′, k < n. With K_a as in C0, Lemma 7(a) at z → x_k gives
 −log|w_n′(x_k)|+const = lim_{z→x_k}(F(z)+log|z−x_i′|) ≥ ℓ_{I_0}(x_k)+log δ_{I_0}+τ_{I_0}−K_a.
Take a leaf i′ of I° (c° ∉ 𝒱) and z ∈ E_{i′} with |z−x_{i′}′| ≥ 0.9θδ_{I°}: −log‖w_n‖_K+const ≤ F(z) ≤ ℓ_{I°}(z)+log δ_{I°}+τ_{I°}+K_a−log(0.9θδ_{I°}). Subtract:
 log(‖w_n‖_K/|w_n′(x_k)|) ≥ ℓ_{I_0}(x_k)−ℓ_{I°}(z)+log δ_{I_0}+τ_{I_0}−τ_{I°}−2K_a−log(1/(0.9θ)).
Here (all C independent of M)
 – ℓ_{I_0}(x_k) = β_{I_0}−Π(x_k) ≥ (g+C_1(p)+1)−C_1(p) > 0 (B4);
 – Υ_{I°} = 0 because c° is the only site of Λ_{M−1}∖S; so ℓ_{I°}(z) ≤ y(M−1,S)+K_a ≤ −2(M−1)+2p log p+K_a by (3.5), (B.2);
 – |τ_{I_0}−τ_{I°}| ≤ K_a+M/4;
 – log δ_{I_0} = log(ε_0r_0)−log D_{I_0} ≥ log ε_0−M log X−log N ≥ −C−P_0M/p−5.5P_0M/√p−5log M.
So the right-hand side is ≥ 2M−M/4−7P_0M/√p−5log M−C ≥ (3/2)M−5log M−C ≥ M for M ≥ M_0. ∎

*Remark (where the exponent comes from).* The first two lines contain the mechanism: |w_n| at the central cluster is smaller by e^{−2M} than at the last main cluster, whereas log n is only O(P_0M/√p) because of the corridor.
*Lebesgue constant.* If |w_n′(x_k)| ≤ n^{−A}‖w_n‖_K and |w_n(z)| = ‖w_n‖_K, then Λ_n ≥ |w_n(z)|/(|w_n′(x_k)||z−x_k|) ≥ n^A/diam K.

# Part G. Lemma 11, Lemma 13, Theorem 12

**G0 (local tools, valid for every 𝓘_out).** M large. "r is served at z" means: there is z′ ∈ K with the stated bounds for |z−z′|.
 *(G1) One cluster.* z ∈ E_{I,l}, 0 < r ≤ s_I: there is z′ ∈ K∩B(c_I,1.1s_I) with θr/10 ≤ |z−z′| ≤ r; for 8δ_I ≤ r ≤ s_I even |z−z′| ≥ r/5. Proof: r ≤ 8δ_I: E_{I,l} is connected and contains a point at distance ≥ 0.9θδ_I from z, so it contains z′ with |z−z′| = min(r,0.9θδ_I). r ≥ 8δ_I: n := ⌊r/(8δ_I)⌋ ∈ [1,D_I/8], z′ := x_{I,l′}, |l−l′| = n; by D5 and (D.2) |z−z′| ∈ [3.8nδ_I,6.6nδ_I], and n ≥ r/(16δ_I).
 *(G2) A Cantor family:* clusters with centres c+dτ/10, τ ∈ 𝒯_{G′} := 𝒯 with G′ digits, and radii s = ε_08^{−G′}d/10. If z lies in one of them and s ≤ r ≤ 100d, there is z′ ∈ K in the family with min(ε_0/6,10^{−4})·r ≤ |z−z′| ≤ r. Proof: ρ_i := 8^{−i}d/10. For 1 ≤ i ≤ G′ the cluster whose first different digit is the i-th has all its points at distances in [0.85ρ_i,1.15ρ_i] from z (s = ε_0ρ_{G′} ≤ ε_0ρ_i). Use i = 1 for 1.15ρ_1 ≤ r ≤ 100d (0.85ρ_1 ≥ 0.01d), i for 1.15ρ_i ≤ r ≤ 1.15ρ_{i−1} = 9.2ρ_i, and (G1) with r replaced by s for s ≤ r ≤ 1.15ρ_{G′} = 1.15s/ε_0.
 *(G3) A layer.* z in a cluster of the site c ∈ Λ_λ, 40d(c) ≤ r ≤ r_λ: there is z′ in a main cluster of the same layer with 0.05r ≤ |z−z′| ≤ r. Proof: Λ is symmetric to ℝ, so let c = r_λe^{it_a}, a ≤ p/2−1. Let φ := r/(2r_λ) ∈ [20d_a,½]. By Part A (c), d_{a+1} ≤ d_asinϑ_{a+1}/sinϑ_a ≤ 3d_a (or d_{a+1} = d_a), t_{a+1}−t_a ≤ 6πd_a ≤ φ. Let b > a be the largest index with t_b−t_a ≤ φ; b ≤ p−2 because t_{p−1}−t_a ≥ π−t_0 > ½ (t_0 ≤ α+π/p). So φ < t_{b+1}−t_a ≤ (1+1+2π)(t_b−t_a) ≤ 8.3(t_b−t_a). For c_b := r_λe^{it_b}: |c_b−c| ∈ [0.98(t_b−t_a)r_λ,(t_b−t_a)r_λ] ⊂ [0.059r,r/2]. Points of I_{c_b} are within 10^{−4}|c_b−c| of c_b, and |z−c| ≤ d(c)/60 ≤ r/2400.
 *(G4) Many layers.* z in the layer λ, or z ∈ I_0 and then r_λ := r_0; 10r_λ ≤ r ≤ 2: there is z′ in a main cluster with 0.3r ≤ |z−z′| ≤ r. Proof: |z| ≤ 1.01r_λ ≤ 0.101r. Let λ′ < M be maximal with r_{λ′} ≤ r/2; as X ≤ 1.1 and r_{M−1} = X^{−1} ≥ 0.9, r_{λ′} ≥ 0.45r. For z′ ∈ I_{c′}, |c′| = r_{λ′}: |z−z′| ∈ [0.445r−0.101r,0.505r+0.101r].

## Lemma 11: PROVED, κ_a¹ := min(θ/10,ε_0/50,10^{−4})

*Statement (*):* for every 𝓘_out, every z ∈ K in a cluster of kind (i) or (ii) and 0 < r ≤ 2 there is z′ ∈ K with κ_a¹r ≤ |z−z′| ≤ r. Kind (i), site c, layer λ: use (G1) for r ≤ s_I, (G2) with d = d(c), G′ = G for s_I ≤ r ≤ 100d(c), (G3) for 40d(c) ≤ r ≤ r_λ, the point of (G3) for r_λ in place of r for r_λ ≤ r ≤ 10r_λ (ratio ≥ 0.005), (G4) for 10r_λ ≤ r ≤ 2. (If 40d(c) > r_λ, (G2) reaches up to 2.5r_λ; this does not occur for p ≥ 40.) Central cluster: (G1) for r ≤ s_{I_0} = ε_0r_0; for s_{I_0} ≤ r ≤ 10r_0 the point of (G1) for s_{I_0} (distance ≥ ε_0r_0/5 ≥ ε_0r/50); (G4) for r ≥ 10r_0. If 𝓘_out = ∅, then K ⊂ {|z| < 1}, diam K < 2, and (*) is the lemma. The constant depends on ε_0, θ only. ∎

## Lemma 13: PROVED (0 < η ≤ 1/5, 8η ≤ diameter of each arc of K′; w.l.o.g. κ′ ≤ 1)

*Construction.* Given A, let p be even, p ≥ p_0 and 5.5P_0/√p ≤ 1/(4A); G := G(p) := max(G_0,G_1). ρ := η²κ′/20, a_0 ∈ K′ arbitrary, T(ζ) := a_0+ρζ, K′_ρ := T^{−1}(K′). Let 𝒵 be a maximal subset of K′_ρ∖B(0,3) with mutual distances ≥ 1; it is finite (n_s points). The outer clusters are, for c ∈ 𝒵, the Cantor families (G2) with d = 1 and G′ digits: centres c+τ/10, radii ε_08^{−G′}/10. *Admissible for large G′:* |c_I| ≥ 3−1/70; s_I ≤ 1/(100p); (2.1): same site as in B2; different sites, distance ≥ 34/35 and s_I/ε_0 ≤ 1/80; outer–inner: distance ≥ 1.9, s_I/ε_0 ≤ 1. (2.0): the same site gives ≤ ε_08^{−G′}Σ_{τ′≠τ}1/|τ−τ′| ≤ (14/9)ε_0 (E3), the other sites, resp. for inner I all sites, give ≤ n_s2^{G′}·ε_08^{−G′}/10·(35/34) ≤ n_s4^{−G′}ε_0. So (2.0) holds for G′ large. [This is why single circles along the arcs would not do: Σ s/|c−c′| would grow like the logarithm of their number.] Now 𝓘_out is fixed; let K be the set of Section 3 with M ≥ M_0 so large as needed below, n := N+pM−1, K″ := T(K): a finite union of disjoint analytic arcs; n ≥ A.
 *(ii)* The Leja sequences of K″ are the T-images of those of K, w_n scales by ρ^n and w_n′ by ρ^{n−1}. By Proposition 10, |w_n′(x_k)| ≤ ρ^{−1}e^{−M}‖w_n‖_{K″} for some k < n, and n^A ≤ exp(M/4+6A log M) ≤ ρe^M for large M.
 *(i)* A point of K″ is within ρ of a point of T(𝒵) ⊂ K′ or of a_0. A point z_1 ∈ K′ with |T^{−1}z_1| ≥ 3 has T^{−1}z_1 within 1 of 𝒵, so it is within 2ρ of K″; if |T^{−1}z_1| < 3 it is within 4ρ of K″. So the Hausdorff distance is ≤ η′ := 4ρ = η²κ′/5 ≤ η.
 *(iii), η ≤ r ≤ diam K″.* z_1 ∈ K′, |z−z_1| ≤ η′; r_1 := r−2η′ ∈ (0,diam K′]; z_1′ ∈ K′ with κ′r_1 ≤ |z_1−z_1′| ≤ r_1; z′ ∈ K″ with |z′−z_1′| ≤ η′. Then |z−z′| ≤ r and |z−z′| ≥ κ′r−2η′(1+κ′) ≥ κ′r(1−2η′(1+1/κ′)/η) ≥ (1−η)κ′r, since 2η′(1+1/κ′) = (2/5)η²(κ′+1) ≤ η².
 *(iii), r ≤ η.* Let z = T(ζ), R := r/ρ. *ζ in an inner cluster:* (*) serves R ≤ 2, and the point for R = 2 serves 2 ≤ R ≤ 100. *ζ in an outer cluster:* (G1) for R ≤ s_I, (G2) with d = 1 for s_I ≤ R ≤ 100. *100 ≤ R ≤ η/ρ:* z is within ρ of a point z_1 ∈ K′ (as in (i)). The arc of K′ containing z_1 has diameter ≥ 8η, so it contains a point at distance > r from z_1, hence by connectedness z_2 with |z_2−z_1| = r/2; take z′ ∈ K″ with |z′−z_2| ≤ 4ρ. Then |z−z′| ∈ [r/2−5ρ,r/2+5ρ] ⊂ [0.45r,0.55r]. So (iii) holds with κ_a := κ_a¹/50, absolute. ∎

## Section 7: PROVED

**(7.1): such η_{j+1} exists.** Otherwise there are compact K̃_m, m = 1, 2, …, with Hausdorff distance ≤ 1/m from K^{(j)} and Leja sequences (x̃^{(m)}_t) of K̃_m with |w̃_{n_j}′(x̃_k^{(m)})| > 2n_j^{−j}‖w̃_{n_j}‖_{K̃_m} for all k < n_j. Pass to a subsequence with x̃^{(m)}_t → x_t for 0 ≤ t < n_j; x_t ∈ K^{(j)}. The polynomials w̃_t converge uniformly on bounded sets, t ≤ n_j, and by Hausdorff convergence ‖w̃_t‖_{K̃_m} → ‖w_t‖_{K^{(j)}}. So |w_t(x_t)| = ‖w_t‖_{K^{(j)}} for 1 ≤ t < n_j, and x_0, …, x_{n_j−1} can be continued to a Leja sequence of K^{(j)}. In the limit |w_{n_j}′(x_k)| ≥ 2n_j^{−j}‖w_{n_j}‖ for all k < n_j, and ‖w_{n_j}‖_{K^{(j)}} > 0 since K^{(j)} is infinite: contradiction to (ii) for K^{(j)}.

## Theorem 12: PROVED

K^{(0)} = [0,1] is an analytic arc and uniformly perfect with κ^{(0)} = ½ (take |z−z′| = min(r,½)). Inductively Lemma 13 applies to K^{(j)}, and K^{(j+1)} is uniformly perfect with κ^{(j+1)} := min((1−η_{j+1})κ^{(j)},κ_a). So κ^{(j)} ≥ min(½,κ_a)∏_{i≥1}(1−η_i) ≥ (7/8)min(½,κ_a) =: κ_∞, because Σ_{i≥1}η_i ≤ Σ_{i≥1}2^{−i−3} = 1/8.
 *Convergence.* The Hausdorff distance of K^{(j)} and K^{(j+1)} is ≤ η_{j+1} and η_{i+1} ≤ η_i/4, so (K^{(j)}) is a Cauchy sequence of non-empty compact sets in a bounded region; it converges to a compact set K, and dist(K,K^{(j)}) ≤ Σ_{i>j}η_i ≤ (4/3)η_{j+1} ≤ 2η_{j+1}.
 *K is uniformly perfect with κ_∞.* Let z ∈ K, 0 < r ≤ diam K. Choose z_j ∈ K^{(j)}, z_j → z, r_j := min(r,diam K^{(j)}) → r, z_j′ ∈ K^{(j)} with κ_∞r_j ≤ |z_j−z_j′| ≤ r_j. A limit point z′ ∈ K of (z_j′) satisfies κ_∞r ≤ |z−z′| ≤ r.
 *Leja sequences.* Let (x_t) be any Leja sequence of K. For every j ≥ 1, (7.1) with K̃ = K gives min_{k<n_j}|w_{n_j}′(x_k)| ≤ 2n_j^{−j}‖w_{n_j}‖_K, n_j ≥ j. Given A, for j ≥ max(A+1,2) this is ≤ n_j^{−A}‖w_{n_j}‖_K, and n_j → ∞. The bound for Λ_n is the remark in Part F. κ_∞ depends on ε_0, θ only, so it is absolute. ∎

# Order of all constants

1. c_3 = 3^{−36} (Lemma 2). 2. ε_0: ε_0 ≤ 10^{−3}, 500·28ε_0log(1/ε_0) ≤ 1/100. 3. K_a = K_a(ε_0): Lemma 7, (3.5) (8 is enough); no dependence on θ, g, p, G, M, 𝓘_out. 4. θ < 1/100 with log(1/(2.1θ)) ≥ 2K_a+3. 5. g ≥ 10K_a+10. 6. P_0 := (72e^g)^{1/c_3}. [κ_a depends on ε_0, θ only.] 7. In Lemma 13: A. 8. p even, p ≥ p_0 := smallest number with p_0 ≥ 1/ε_0, P_0/p_0 ≤ 1/10, 7P_0/√p_0 ≤ 1/4; in Lemma 13 also 5.5P_0/√p ≤ 1/(4A). X = 1+P_0/p, α = 2p^{−1/2}. 9. G ≥ max(G_0(p),G_1(p)). 10. ρ, 𝒵, G′, i.e. 𝓘_out (depends on K′, η, p, G). 11. The constants C, c, c_p, C_H, C_2, k_0, C_4 of Part C (depend on 2.–10., not on M, λ, S, t). 12. M ≥ M_0, last. In Theorem 12 the steps j = 1, 2, … are done one after the other: p, G, 𝓘_out, M (hence n_j) of the step j are chosen after η_j, and η_{j+1} after n_j.
Nothing in Section 4 depends on M except through "M ≥ M_0": the only quantities that grow are D_J ≥ M⁴ (used as log D_J ≥ 4log M → ∞) and the number of layers, over which only geometrically convergent maxima (C.8) are taken.

# Part H. Second pass

**H1 (dependence of the constants in Part C).**

| constant | where | depends on | not on |
|---|---|---|---|
| K_a (= 8) | (C.1)–(C.3), Lemma 7, (3.5) | ε_0 | θ, g, p, G, 𝓘_out, M, λ, S, t |
| c_p | (H1) | p, P_0 (ratio X^{1/8} of an annulus) | G, 𝓘_out, M, μ, 𝒥 |
| C_H | (H2), (H3) | ε_0, p, P_0, G, 𝓘_out (finite list of scaled domains) | M, μ, 𝒥, t |
| C, c in Lemma 5(b), (3.5), (C.4) | Part B | ε_0, g, p, G, max{abs. value of c_I: I outer} | M, λ, S |
| C_2 | (C.7) | the previous line, K_a | M, λ, S, t, I, J |
| k_0 | C6 (there C also contains log(1/(0.9θ))) | c_p, C_H, C_2, c, θ | M |
| η_M → 0 | C7 | c_p, C_2, k_0 and M | λ, S, t |
| C_4 | C7(α) | C_H, k_0 (C_4 = C_H^{k_0+6}) | M |
| M_0 | C7, Part D, Part F | all of the above, θ; needs C_4η_M ≤ 1, 4log M > C, and the inequalities of Part D | – |

**H2 (points re-derived in the second pass).**
 1. *Boundary points in Harnack chains.* In C3 the point z_0 lies on |z−c_I| = R_I/2, while the function h of C5–C7 is only known to be ≥ 0 outside the smaller discs B(c_J,R_J/4). This is why the minimum in C4, C5 is taken over the complement of the discs of radius R_J/4: then z_0, and all circles |z−c_J| = R_J/2, are interior points at distance ≥ R_J/4 from the holes.
 2. *(C.7)(i)* needs a_{n+1} ≥ 0 and only compares values on one circle; it uses no information on H outside Ω_{n+1}. *(C.7)(ii)* uses that m_J is the minimum over the whole ring, which is true because it is the minimum over Ω_n.
 3. *Leaves of clusters I_c, c ∈ 𝒱.* Lemma 7(b) gives only a lower bound for F there. It is used only for the leaf of x_t itself (C3, case I ∉ 𝒥, and C7(γ)), where a lower bound is what is needed. Upper bounds are used only at I* and at unvisited leaves, and none of these belongs to I_c, c ∈ 𝒱.
 4. *First second visit (state (0,∅)).* Then nothing is known about 𝒥; J may even be the central cluster (k_J = −1). All estimates of C5–C7 allow k_J = −1, k = −1.
 5. *Last layers.* If μ_0+n = M, Ω_n is unbounded, but H → +∞ at ∞, so its minimum lies on a hole. If I is an outer cluster, then μ_0 = M and only this case occurs. For λ = M−1 the assertion of Proposition 8 is that all leaves have been visited; this is C7(β) with μ_1 = M.
 6. *Schwarz lemma in E3.* It can be replaced by Harnack: t_*±T_μ ≥ 0 in |z| < ϱ := ϱ_{μ−1}, so with r = |z|/ϱ: |T_μ(z)−T_μ(0)| ≤ min(2t_*,4t_*r/(1−r)) ≤ 6t_*r. Only the numerical factor in G_1(p) changes.
 7. *Order p, G.* G_0(p) and G_1(p) use only 2p log p, p log 2, σ_p, g, p²4^{−G}, p²8^{−G}; no constant C (which may depend on G) enters. So there is no circle.

**H3 (changes and additions with respect to the list of statements).** No statement had to be changed. Additions: R ≠ ∅ in Lemma 1; Proposition 8 holds without the hypothesis N ≤ e^{M/4}; the exponent of Lemma 9 is 5.5P_0M/√p; in Lemma 7 |τ_I−τ_{I′}| ≤ |λ(I)−λ(I′)|/4 (no C_a needed); p_0 also ≥ 1/ε_0, 8η ≤ diameters of the arcs in Lemma 13.

**H4 (numerical sanity checks; they are not part of any proof).** Code: code_n162_U_blind_2/ (three short programs). The true constants (P_0 = (72e^g)^{1/c_3}) are out of reach, so these are toy parameters; they test signs, normalisations and the mechanism.
 1. *lemma34_check.py:* p = 8, 32, 128, 512: d_r|P′(e^{it_r})| = b^{p−1} up to 5·10^{−12}; min |e^{it_r}−e^{it_l}|/max(d_r,d_l) ≥ 4.2; the quotient in (1.2) was ≤ 0.32 for random and for consecutive S (bound: 12).
 2. *levels_bruteforce.py:* all states and clusters, with two outer clusters, for (p,X,M,G) = (6,20,3,1), (6,7,4,2), (8,12,3,3). The formula of Lemma 5(a) for c ∈ Λ_λ∖S holds to 10^{−15}; for all other clusters min(Υ_I−|k|) > 0; growth in k ≥ 1 quadratic, linear for k ≤ 0, as in (B.5).
 3. *toy_greedy.py:* the zeros of w are computed from Q = h_I on every cluster, the leaves are the radial arcs, and a greedy sequence is run on five points of each leaf. (p,X,M,G,ε_0,θ,g) = (6,7,3,1,0.03,0.005,6), N = 12389, four random x_0; also (6,7,3,1,0.05,0.01,5), N = 33149, and (6,20,2,1,0.05,0.01,6), N = 30615. In all runs the first pM visits which are not first visits were: six in the main clusters of layer 0, then six in layer 1, then six in layer 2 (M = 3), exactly one per main cluster. For M = 3, at every second visit in layer 0 the layers −1, 0, 1 had been visited completely, while up to 18 leaves of layer 2 were unvisited: this is exactly the last sentence of Proposition 8. (For M = 2, X = 20, N = 30615, two second visits in layer 0 came while 6 leaves of layer 1 were unvisited. This is no contradiction: 4log M must beat a constant of size p log X, see C7(β); it shows that D_J → ∞ is really needed.)
 4. At the last second visit the quantity F(z)+log|z−x_i′|−ℓ_I(z)−log δ_I of Lemma 7(a) varied over all clusters and leaves by less than 0.5, and it was larger by ≥ 0.3 on the clusters I_c, c ∈ 𝒱 (Lemma 7(b)).

**H5 (scope).** Everything needed for Theorem 12 is proved above from the construction. Used from the literature, all standard: Harnack's inequality; Jensen's formula; Hadamard's determinant inequality; Liouville's theorem; the argument principle; ω_I = (1/2π)∮_{∂B_I}∂_n𝔤 ds for the harmonic measure from ∞; monotonicity of Green functions. Nothing is claimed here about novelty or about the relation to the question of the source.
