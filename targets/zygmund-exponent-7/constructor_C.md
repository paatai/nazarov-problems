Curated by Paata Ivanisvili

# N133, constructor C: a third proof of the local theorem and of β* = 1 (induction on the number of frequencies)

Written 29 December 2026, 8:15–8:25 PM PT (ideas from 7 PM), without knowledge of the texts of constructors A and B. Status: complete proof (constructor's claim, not audited).

## 1. Results
𝓕_n = set of f(x)=Σ_j p_j(x)e^{iλ_jx}, λ_j ∈ ℝ distinct, p_j polynomials, Σ(deg p_j+1) ≤ n (limits of sums of n exponentials; it is enough to prove everything for n distinct frequencies).

**Theorem 1.** For every θ ∈ (0,1] there is A=A(θ) such that: if n ≥ 1, 0<ρ≤1/4, I=[a−ℓ,a+ℓ], H ⊂ I measurable, |H| ≤ ρ|I|, f ∈ 𝓕_n and |f| ≤ 1 on I∖H, then
 log|f(a)| ≤ A n^θ (nρ+1).
(Applied to every point of the middle half W of an interval J, with ρ replaced by 2ρ, this is (LF′).)

**Theorem 2.** For every θ ∈ (0,1] there is B(θ) with log C(E,Λ) ≤ B(θ)(R/|E|)^{1+θ} for all Λ ⊂ ℤ with R(Λ) ≤ R, R ≥ 1, and all measurable E ⊂ 𝕋, |E|>0. Hence β* = 1.

Only one theorem is quoted: **(T)** (Nazarov 1993, Theorem 1.5) f ∈ 𝓕_n, S an interval, G ⊂ S, |G| ≥ η|S|>0 ⇒ sup_S|f| ≤ (C_0/η)^n sup_G|f|.

Conventions: C absolute, C_θ, c_θ>0 depend on θ only; P (also P_1,P_2,…) = any quantity ≤ C_θ(log n)^{C_θ}; "n large" = n ≥ n_0(θ). Sets of measure zero are ignored.

**Idea.** Induction on n. Split the frequencies at the first scale at which no cluster contains more than (1−t_0)n of them. Before this scale f is governed by 2t_0n terms, so it is small off a set that is not much larger than H; after it every cluster has ≤ (1−t_0)n terms and the induction hypothesis applies; as (1−t_0)^θ<1−θt_0, this closes. The first part needs a set of measure (1+ε)|H|, not C|H|. This is obtained from a dichotomy: if at some scale the heights are large on a set of measure y and much smaller off a set of measure 2y, then by the induction hypothesis there are few relevant clusters (upper block), hence no loss on windows (lower block), unless the heights grow quickly with the scale; so this happens on a short range of scales only, and a short range can be crossed by an elementary filling.

## 2. Tools
**Lemma 1 (extraction).** Let g ∈ 𝓕_n have distinct frequencies, w ≥ n^{30}, c a set of frequencies of g, diam c ≤ nw, all other frequencies at distance > w from the convex hull of c; let sup_S|g| ≤ e^{C_θn} on an interval S, 1/2≤|S|≤2, t ∈ S, dist(t,∂S) ≥ n^{−20}. Let g_c be the part of g with frequencies in c, λ_c the midpoint of the hull. For n large
 (a) |g_c(t)| ≤ n·max{1, sup_{|y|≤n³/w}|g(t−y)|}; (b) |g_c(z)e^{−iλ_cz}| ≤ n²·max{1, sup_{|y|≤2n³/w}|g(t−y)|} for complex z, |z−t| ≤ 1/(nw).
*Proof.* Let χ ≥ 0 be smooth, supp χ ⊂ [−½,½], ∫χ=1, |χ̂(y)| ≤ Ce^{−√|y|}. Φ = 1_{[α−w/2,β+w/2]} ∗ (χ(·/w)/w), [α,β]=hull of c, is 1 on c and 0 at the other frequencies, so g_c=g∗φ with |φ(y)| ≤ C min(nw,1/|y|)e^{−√(w|y|)}, ∫|φ| ≤ C log n. The part |y|≥n³/w of the convolution is ≤ e^{−n}, because |g(t−y)| ≤ (C(1+|y|))^n e^{C_θn} by (T) and √(w|y|) ≥ n^{3/2}. (b): let σ=nw; e^{−vξ}χ_2(ξ), |v| ≤ 12, χ_2 smooth, =1 on [−½,½], supp ⊂ [−1,1], has an inverse Fourier transform k_v with |k_v(u)| ≤ Ce^{−√|u|}, and for g̃=g_ce^{−iλ_c·} (frequencies in [−σ/2,σ/2]) g̃(x+iy)=∫g̃(x−s)σk_{σy}(σs)ds, |y| ≤ 12/σ (∗). Use (a) for |s| ≤ n³/w and (T) for the tail. ∎

**Lemma 2 (relative constancy).** Let p be a sum of at most n exponentials with frequencies in an interval of length σ ≥ 1 with midpoint λ_c, p̃(z)=p(z)e^{−iλ_cz}. For n large and t ∈ [−1,1] outside a set of measure ≤ n^{−12}: |p̃(z)| ≤ 3|p(t)| for all complex z with |z−t| ≤ n^{−16}/σ.
*Proof.* Let r=1/σ, Q an interval of length r, M=sup_Q|p|=|p(t_*)|, t_* ∈ Q. By (∗) and (T), sup|p̃| ≤ M∫(C(1+|u|))^nCe^{−√|u|}du ≤ e^XM on the disc D(t_*,8r), X=Cn log n. By Jensen p̃ has ≤ CX zeros z_k in D(t_*,6r). Divide by the Blaschke product of a disc D(t_*,r'), 5r<r'<6r: p̃=BG, |G| ≤ e^XM, |G(t_*)| ≥ M; by Harnack for X+log M−log|G| ≥ 0, |∇log|G|| ≤ CX/r on D(t_*,2r). Hence |∇log|p̃|(z)| ≤ CX/r+Σ_k(1/|z−z_k|+C/r). If dist(t,{z_k}) ≥ r_1:=n^{−14}r, then for |z−t| ≤ n^{−2}r_1 the change of log|p̃| is ≤ n^{−2}r_1·CX(1/r+1/r_1)·C ≤ 1. The exceptional t in Q have measure ≤ CXr_1; there are ≤ 3σ intervals Q: total ≤ Cσn(log n)n^{−14}/σ ≤ n^{−12}. ∎

**Lemma 3 (shifts).** Let g ∈ 𝓕_D, integers L,m ≥ 0 with (L+1)(m+1) ≥ 8D, s_0,…,s_L ∈ ℝ, τ>0. For at least ¾ of the indices l there are a ∈ ℂ^{m+1}, |a|=1, and (c_{l'j}) with Σ|c_{l'j}|² ≤ 1 such that Σ_{j≤m}a_jg(ζ+s_l+jτ) = Σ_{l'≠l}Σ_{j≤m}c_{l'j}g(ζ+s_{l'}+jτ) for all ζ ∈ ℝ.
*Proof.* The translations on the span of the x^ke^{iλ_jx} (k ≤ deg p_j) lie in a commutative algebra of dimension ≤ D. So the map ξ ↦ Σξ_{lj}S_{s_l+jτ} has a kernel of dimension ≥ (L+1)(m+1)−D. Let Π be the orthogonal projection onto it and Π_{ll} its diagonal blocks: 0 ≤ Π_{ll} ≤ 1, Σ_l tr Π_{ll} ≥ ⅞(L+1)(m+1). So tr Π_{ll} ≥ ½(m+1) for ≥ ¾ of the l, and then Π_{ll}a=μa with |a|=1, μ ≥ ½. The vector ξ=Π(a in block l) is in the kernel, ξ_l=μa, |ξ|²=μ, so the other blocks have square norm μ−μ² ≤ μ². Divide by μ. ∎

**Lemma 4 (loss).** Let g ∈ 𝓕_D, J an interval with centre t, |H'| ≤ v|J|, |g| ≤ M on J∖H'. (i) If v<1, then |g| ≤ (C_0/(1−v))^DM on J. (ii) If 64Dv ≤ 1, then |g(t)| ≤ 3√D·M. (iii) If Theorem 1 holds (constant A) for D, and v ≤ ¼, then log(|g(t)|/M) ≤ 2+log D+65A D^{1+θ}v.
*Proof.* (i) is (T). (ii) Lemma 3 with m=0, L+1=8D, s_l independent, uniform in [0,|J|/4]: given l, the expected number of l'≠l with t+s_{l'}−s_l ∈ H' is ≤ 8D·4v ≤ ½. So with positive probability there is none and l is one of the good indices; then |g(t)| ≤ (8D)^{1/2}M. (iii) If 64Dv>1, then A D^θ(Dv+1) ≤ 65A D^{1+θ}v; otherwise (ii). ∎

## 3. Proof of Theorem 1
Fix θ. Let n_0(θ) be large; A ≥ A_0 and A := max(A_0, Cn_0), so that Theorem 1 holds for n ≤ n_0 by (T). Let n>n_0 and suppose that it holds for all n'<n (constant A) but fails for n. All conditions "n large" below are independent of A as long as A ≤ C_θn. Write ρ̂=ρ+1/n, so A n^θ(nρ+1)=A n^{1+θ}ρ̂.

**Step 0 (normalization).** Let I=[−1,1], log|f(0)| > A n^{1+θ}ρ̂, f with n distinct frequencies. By (T) sup_I|f| ≤ e^{Cn}. Let u_0 maximize (1−|u|)²log|f(u)|, d=1−|u_0|, h=log|f(u_0)| ≥ d^{−2}log|f(0)|. On I'=[u_0−d,u_0+d] ⊂ I the density of H is ≤ ρ/d, and h > A n^θ(nρ+1)/d² ≥ A n^θ(nρ/d+1). Also |f(u_0+du)| ≤ exp(h(1−|u|)^{−2}) for |u|<1. Rescale I' to [−1,1], and enlarge ρ (H stays) until h ≤ 2A n^{1+θ}ρ̂. So from now on
 (3.1) |f| ≤ 1 on [−1,1]∖H, |H| ≤ 2ρ; (3.2) h=log|f(0)|, A n^{1+θ}ρ̂ < h ≤ 2A n^{1+θ}ρ̂, h ≤ Cn (so ρ ≤ Cn^{−θ}); (3.3) |f(t)| ≤ exp(h(1−|t|)^{−2}).
Constants: t_0 ∈ (0,¼) with C_2t_0^θ ≤ θ (C_2 absolute, see Step 2), s_1=(θt_0/4)h, ε=θt_0/50. Intervals I_r={|t| ≤ 1−ε(1+r/N_1)}, 0≤r≤N_1, N_1 ≤ C_θlog²n to be chosen; I_0={|t|≤1−ε}, I_{N_1}={|t|≤1−2ε}. On I_0: log|f| ≤ C_θh.

**Step 1 (clusters, plan).** Let w_0 ≥ n^{30} be larger than the diameter of the set of frequencies, w_i=n^{−40i}w_0, 0≤i≤i_max, i_max = last i with w_i ≥ n^{30}. 𝒞_i = partition of the frequencies into maximal chains with gaps ≤ w_i; diam c ≤ nw_i, and 𝒞_{i+1} refines 𝒞_i. P_c = part of f with frequencies in c ∈ 𝒞_i, P̃_c(z)=P_c(z)e^{−iλ_cz}, m_i(t)=max_{c∈𝒞_i}log|P_c(t)|. Since P_c=ΣP_{c'} over the c' ∈ 𝒞_{i'}, c' ⊂ c, (3.4) m_{i'} ≥ m_i−log n for i' ≥ i. By Lemma 1, for t ∈ I_1 (and n^{−19} beyond), c ∈ 𝒞_i:
 (3.5) |P_c(t)| ≤ n max{1,sup_{|y|≤n³/w_i}|f(t−y)|}; so |P_c| ≤ e^{C_θh}, and |P̃_c(z)| ≤ e^{C_θh} for |z−t| ≤ 1/(nw_i).
Let T_i=8n³/w_i (≤ 8n^{−27}), J_t=J_t^i=[t−T_i/2,t+T_i/2].
Let i_a be the first level ≤ i_max at which every cluster has ≤ (1−t_0)n frequencies; if there is none, i_a=i_max+1. Then i_a ≥ 1, and for i ≤ i_*:=i_a−1 there is a cluster ĉ_i ∈ 𝒞_i with > (1−t_0)n frequencies, ĉ_i ⊃ ĉ_{i_*}.
**Proposition A.** There is U with |U| ≤ |H|+3ερ̂ such that |P_c| ≤ e^{s_1} on {|t| ≤ 1−3ε}∖U for all c ∈ 𝒞_{i_a}, if i_a ≤ i_max; and |f(0)| ≤ ne^{s_1}, if i_a=i_max+1.
*Theorem 1 follows:* if i_a ≤ i_max, let c ∈ 𝒞_{i_a}, n_c ≤ (1−t_0)n. In {|t| ≤ 1−3ε} the set U has density ≤ (2ρ+3ερ̂)/(2−6ε) ≤ ρ+6ερ̂ ≤ ¼. The induction hypothesis for e^{−s_1}P_c gives
 log|P_c(0)| ≤ s_1+A n_c^θ(n_c(ρ+6ερ̂)+1) ≤ s_1+(1−t_0)^θ(1+6ε)A n^{1+θ}ρ̂ ≤ (θt_0/4)h+(1−θt_0)(1+6ε)h ≤ (1−½θt_0)h.
As f(0)=ΣP_c(0), h ≤ log n+(1−½θt_0)h, impossible for n large since h ≥ A n^θ. If i_a=i_max+1, then h ≤ s_1+log n, impossible. ∎

**Step 2 (early levels).** *For 0 ≤ i ≤ i_*−1: |{t ∈ I_1 : m_i(t) > s_1/2}| < 1/64.*
Let v(t)=|H∩J_t|/T_i. Since ∫v ≤ |H| ≤ 2ρ, v(t) ≤ 128ρ̂ outside a set of measure < 1/64. Let v(t) ≤ 128ρ̂. On J_t, f is the sum of fewer than t_0n exponentials and of P_ĉ, ĉ=ĉ_{i_*}. By (3.5) at level i_*, P̃_ĉ ≤ e^{C_θh} on the disc of radius 1/(nw_{i_*}) ≥ n^{39}/w_i about t; on J_t (half-length 4n³/w_i) its Taylor polynomial of degree q has an error ≤ 1 if q+1=⌈C_θh/log n⌉. So f=g+err, |err| ≤ 1, g ∈ 𝓕_D, D ≤ t_0n+C_θh/log n+1 ≤ 2t_0n (n large, h ≤ Cn). For |t'−t| ≤ n³/w_i the interval of length ¾T_i with centre t' lies in J_t, |g| ≤ 2 on it off H, and Lemma 4(iii) gives log|g(t')| ≤ C+log n+65A(2t_0n)^{1+θ}·171ρ̂ ≤ C+log n+Ct_0^{1+θ}h. By (3.5) m_i(t) ≤ C+2log n+Ct_0^{1+θ}h ≤ θt_0h/8, if C_2 and n are large. ∎

**Step 3 (profiles, flat levels).** Let ε_3=ε/20, V={t : |H∩[t−s,t+s]| > (1−ε_3)2s for some s>0}. If t ∈ V, then |H∩[t,t+s]| > (1−2ε_3)s for some s>0, so by the maximal theorem for the one-sided maximal function (constant 1, rising sun lemma) |V| ≤ |H|/(1−2ε_3) ≤ |H|+6ε_3ρ̂; and almost all points of H lie in V. For 1≤r≤N_1, y>0 let
 S_i^r(y)=sup{s ≥ 0 : |{t ∈ I_r∖V : m_i(t) ≥ s}| ≥ y} (sup ∅=0); it is decreasing in y and in r, S_i^r ≤ C_θh, and by (3.4) S_{i'}^r(y) ≥ S_i^r(y)−log n for i' ≥ i.
Let y_j=2^jερ̂/4, 0≤j≤j_0, y_{j_0} ∈ [1/32,1/16); j_0 ≤ 3log n (n large); γ=s_1/(8j_0) ≥ c_θh/log n. Level i is *flat* if S_i^{N_1}(y_0) ≤ ¾s_1. Then
 (3.6) |{t ∈ I_{N_1} : m_i(t) > ¾s_1}| ≤ |V|+y_0 ≤ |H|+ερ̂. Level 0 is flat (m_0=log|f| ≤ 0 off H).
**Proposition B.** Let i_* ≥ 1 and let i' be the last flat level with i' ≤ i_*−1. Then i_*−i' ≤ P·A·n^{θ/(1+θ)}.
**Proposition C.** Let i'<i_a be flat, M=i_a−i' ≤ n². Then Proposition A holds with ¾s_1+C_θh/log n+C_θMnρ̂log³n in place of s_1.
*Proposition A follows:* take i' from B (i'=0 if i_*=0). Then M ≤ PA n^{θ/(1+θ)}+1, Mnρ̂log³n ≤ P n^{−θ²/(1+θ)}·A n^{1+θ}ρ̂ ≤ P n^{−θ²/(1+θ)}h, and for n large the sum is ≤ s_1. ∎

**Step 4 (proof of Proposition B: levels that are not flat).** The levels i with i'<i≤i_*−1 are not flat. Let m ≥ 1 be an integer, fixed in (4.6), i_b=i'+1+bm for 0≤b≤B, i_B ≤ i_*−1. We show B ≤ C_θlog²n; so i_*−i' ≤ C_θm log²n. Let B_0=C_θlog²n be a number to be fixed; we may assume B ≤ B_0. Let δ=1/(4B_0), y_j^b=(1−δ)^by_j ≥ ½y_j.
*Choice of r.* Call r ∈ {1,…,N_1−1} regular for b if S^r_{i_b}(y_j^b) ≤ S^{r+1}_{i_b}(y_j^b)+γ/10 for all j ≤ j_0. As 0 ≤ S ≤ C_θh is monotone in r, at most (j_0+1)(C_θh/γ+1) ≤ C_θlog²n values of r are not regular for b. Let N_1−1 be 4 times this number. Then some r, fixed from now on, is regular for at least ¾B of the b ∈ {1,…,B}.
*Potential.* Ψ_b=Σ_{j≤j_0}S^{r+1}_{i_b}(y_j^b) ∈ [0,(j_0+1)C_θh]; by (3.4) Ψ_{b+1} ≥ Ψ_b−(j_0+1)log n.
**Claim.** If r is regular for b+1, then Ψ_{b+1} ≥ Ψ_b+γ−(j_0+1)log n.
The claim gives ¾Bγ−B(j_0+1)log n ≤ (j_0+1)C_θh; as (j_0+1)log n ≤ γ/4 for n large, B ≤ 2(j_0+1)C_θh/γ ≤ C_θlog²n =: B_0/2. ∎
*Proof of the claim.* Since i_b is not flat, S^{r+1}_{i_b}(y_0^b) ≥ S^{N_1}_{i_b}(y_0) > ¾s_1; by Step 2, S^{r+1}_{i_b}(y_{j_0}^b) ≤ S^1_{i_b}(1/64) ≤ ½s_1. So for some j<j_0, with y=y_j^b (hence y_{j+1}^b=2y) and s=S^{r+1}_{i_b}(y):
 (4.1) S^{r+1}_{i_b}(2y) ≤ s−2γ.
Let i^+=i_{b+1}. If S^{r+1}_{i^+}((1−δ)y) ≥ s+γ (the heights grow) or S^{r+1}_{i^+}((1−δ)2y) ≥ s−γ (the larger set catches up), then the term j, resp. j+1, of Ψ grows by ≥ γ, and the claim follows by (3.4). **Suppose that both fail.** Then, r being regular for b+1, S^r_{i^+}((1−δ)2y)<s−0.9γ, i.e.
 (4.2) |P_c| ≤ e^{s−0.9γ} on I_r∖Z for all c ∈ 𝒞_{i^+}, where |Z| ≤ 2y+|V| ≤ C_θy and |Z| ≤ ¼ (note 2y<1/16 and ρ̂ ≤ 8y/ε).
*Upper block.* Let I^+ be the n^{−20}-neighbourhood of I_{r+1} and 𝓑={c ∈ 𝒞_{i^+} : |P_c|>e^{s−γ/2} somewhere on I^+}, K=|𝓑|. Then
 (4.3) K ≤ P(y/ρ̂)^{1/(1+θ)}.
Let c ∈ 𝓑 have n_c frequencies. If n_c=n, K=1. Let n_c<n, |P_c(t_1)|>e^{s−γ/2}, t_1 ∈ I^+. The interval of length ε/N_1 with centre t_1 lies in I_r, and Z has there the density ≤ v_1:=C_θyN_1/ε=Py. If v_1 ≤ ¼, the induction hypothesis gives 0.4γ ≤ A n_c^θ(n_cv_1+1). If v_1>¼, (T) on I_r gives 0.4γ ≤ Cn_c ≤ 4Cn_cv_1. So always 0.4γ ≤ A n_c^θ(Pn_cy+1) (A ≥ A_0). As γ ≥ c_θh/log n ≥ (c_θ/log n)A n^{1+θ}ρ̂, we get n^{1+θ}ρ̂ ≤ Pn_c^θ(n_cy+1): either n_cy ≥ 1 and n_c ≥ n(ρ̂/(Py))^{1/(1+θ)}, or n_cy<1 and n_c^θ ≥ n^θ·nρ̂/P ≥ n^θ/P. Now (4.3) follows from Σn_c ≤ n and y/ρ̂ ≥ ε/8.
*Choice of a point.* X={t ∈ I_{r+1}∖V : m_{i_b}(t) ≥ s−1} has |X| ≥ y; the set of t ∈ I_{r+1}∖V with m_{i^+}(t) ≥ s+γ has measure <(1−δ)y; by Lemma 2 (σ=nw_{i^+}, all c ∈ 𝒞_{i^+}) the set where |P̃_c(z)| ≤ 3|P_c(t)| for |z−t| ≤ n^{−17}/w_{i^+} fails for some c ∈ 𝒞_{i^+} has measure ≤ n^{−11} ≤ δy/2. So these conditions leave a subset of X of measure ≥ δy/2, and it contains a point t with
 (4.4) m_{i_b}(t) ≥ s−1, |P̃_c(z)| ≤ 3e^{s+γ} for |z−t| ≤ n^{40m−17}/w_{i_b}, c ∈ 𝒞_{i^+}; v:=|H∩J_t|/T ≤ min(1−ε_3, Pρ̂/y), J_t=J_t^{i_b}, T=T_{i_b}
(the mean of |H∩J_t|/T over a set of measure ≥ δy/2 is ≤ 4ρ/(δy); t ∉ V).
*Lower block.* On J_t (half-length 4n³/w_{i_b}) the Taylor polynomials of degree q at t of the P̃_c, c ∈ 𝓑, have errors ≤ 6e^{s+γ}(4n^{20−40m})^{q+1} ≤ e^{s−γ} if q+1=⌈(2γ+2)/(19m log n)⌉ ≤ γ/(m log n)+1. For c ∉ 𝓑, |P_c| ≤ e^{s−γ/2} on J_t. So f=g+err on J_t, g ∈ 𝓕_D, D=K(q+1), |err| ≤ 2ne^{s−γ/2}, and |g| ≤ 3ne^{s−γ/2}=:M on J_t∖H (s ≥ 2γ). Let Δ=max(0, sup_{|t'−t|≤T/8}log(|g(t')|/M)). By (3.5), s−1 ≤ m_{i_b}(t) ≤ log n+log(5n)+s−γ/2+Δ, so Δ ≥ γ/3 (n large). We show Δ ≤ γ/4, a contradiction.
 (4.5) *Case y ≤ n^{θ/4}ρ̂.* By (4.3) K ≤ Pn^{θ/4}, and by Lemma 4(i) on J_t Δ ≤ D log(C_0/ε_3) ≤ Pn^{θ/4}(γ/(m log n)+1) ≤ γ/4, if m ≥ P_1n^{θ/4} and n is large.
 *Case y>n^{θ/4}ρ̂.* Now v ≤ Pn^{−θ/4} ≤ 1/8. If D<n, Lemma 4(iii) (intervals of length ¾T with centre t') and (4.3), (4.4) give
 Δ ≤ 2+log n+100A D^{1+θ}v ≤ 2+log n+100A(q+1)^{1+θ}·K^{1+θ}v ≤ 2+log n+AP_2(q+1)^{1+θ}.
 Let Q=(γ/(AP_3))^{1/(1+θ)}. If q+1 ≤ Q and P_3 ≥ 16P_2, then Δ ≤ γ/4 (n large). Moreover, by γ ≤ h ≤ 2A n^{1+θ}ρ̂, D ≤ KQ ≤ P(y/ρ̂)^{1/(1+θ)}(2n^{1+θ}ρ̂/P_3)^{1/(1+θ)}<n, if P_3 is large enough compared with the P in (4.3) (y<1).
 (4.6) *Choice of m.* m=⌈P_1n^{θ/4}+2γ/Q⌉. Since γ/A ≥ c_θn^θ/log n, Q ≥ 2 for n large, so q+1 ≤ γ/m+1 ≤ Q/2+1 ≤ Q. As γ ≤ h ≤ Cn, 2γ/Q=2γ^{θ/(1+θ)}(AP_3)^{1/(1+θ)} ≤ PA n^{θ/(1+θ)}, hence m ≤ PA n^{θ/(1+θ)}. This proves the claim and Proposition B. ∎

**Step 5 (proof of Proposition C: filling).**
**Lemma 5.** Let N ≥ 8m ≥ 8, |a|=1, a ∈ ℂ^{m+1}, |Σ_{k≤m}a_ku_{j+k}| ≤ M for 0≤j≤N−m, and |u_j| ≤ M for 0≤j<4m and for N−4m<j≤N. Then |u_j| ≤ (8N+8)^{2m}M for 0≤j≤N.
*Proof.* Q(z)=Σa_kz^k=A_0Q_−(z)Q_+(z), Q_−=Π(z−z_k) over the zeros with |z_k|<1, Q_+=Π(1−z/z_k) over those with |z_k| ≥ 1. By Jensen's formula |A_0|=exp∫log|Q| ≤ (∫|Q|²)^{1/2}=1; and 1=|a| ≤ |A_0|2^m. Let S be the shift, v=A_0Q_+(S)u. Then |v_j| ≤ 2^mM for j ≤ 2m, and Q_−(S)v=Q(S)u is bounded by M. Inverting the factors S−z_k one after the other *forward* from j=0 (x_{j+1}=z_kx_j+y_j, |z_k|<1; the starting values are bounded by 4^mM) gives |v_j| ≤ 4^m(N+1)^mM, j ≤ N−m. Then Q_+(S)u=v/A_0 is bounded by 8^m(N+1)^mM; inverting the factors 1−S/z_k *backward* from j=N−2m (x_j=y_j+x_{j+1}/z_k) gives the assertion for j ≤ N−2m. ∎
*Start.* Let U'={t ∈ I_{N_1} : m_{i'}(t)>¾s_1}; |U'| ≤ |H|+ερ̂ by (3.6). Let W=w_{i'}, T_0 ∈ [½n^{−3}/W, n^{−3}/W] such that I_{N_1} is a union of intervals Q of length T_0; ε_4=ε/20; Q is bad if |U'∩Q|>(1−ε_4)|Q|; U_0=union of the bad Q, |U_0| ≤ |U'|/(1−ε_4). On a good Q and for c ∈ 𝒞_{i'} the Taylor polynomial of P̃_c of degree q at the centre has by (3.5) an error ≤ 1 for q+1=⌈C_θh/log n⌉, so by (T) |P_c| ≤ exp(¾s_1+C_θh/log n)=:e^{σ_0} on Q.
*End points.* By the maximal theorem there are p_− ∈ [−1+2ε,−1+2.5ε], p_+ ∈ [1−2.5ε,1−2ε] with |U_0∩[p_−,p_−+d]| ≤ λd, |U_0∩[p_+−d,p_+]| ≤ λd for 0<d≤2, λ=C_θρ̂.
*Induction over scales.* T_k=2^kT_0, b_k=n^4T_k, J_k=[p_−+b_k,p_+−b_k], k ≤ N_2 with T_{N_2} ≤ n^{−6}; η=ε_4/(8N_2). We construct finite unions of intervals U_k ⊂ J_k (first U_0∩J_0) with
 (P1) every component of U_k that does not touch ∂J_k has length ≥ T_k; (P2) |P_c| ≤ e^{σ_k} on J_k∖U_k for all c ∈ 𝒞_{i'};
 (P3) |U_k∩[p_−,p_−+d]| ≤ e^{2ηk}(λd+8ηT_k) ≤ 3λd for b_k≤d≤2, the same at p_+, and |U_k| ≤ e^{2ηk}(|U_0|+8ηT_k).
Step k→k+1: consider the components of J_{k+1}∖U_k (known) and of U_k∩J_{k+1} (unknown). (α) Drop the known components shorter than ηT_{k+1}: they become unknown. (β) Then fill every unknown component g of length ≤ T_{k+1} that does not touch ∂J_{k+1}; U_{k+1} is what remains. (P1) is clear. (P3): the left neighbour of a dropped component is, with at most two exceptions, a component of U_k of length ≥ T_k in J_{k+1}; so the dropped set has in [p_−,p_−+d] a measure ≤ ηT_{k+1}(2+|U_k∩[p_−,p_−+d]|/T_k), and |U_{k+1}∩[p_−,p_−+d]| ≤ (1+2η)|U_k∩[p_−,p_−+d]|+4ηT_k. (λ ≥ C/n, T_k ≤ n^{−4}d.)
*Filling g=(α,β).* On both sides of g there are known intervals J_−=[α−ηT_{k+1},α], J_+=[β,β+ηT_{k+1}]. Let y_0 be the midpoint of g, d its distance from {p_−,p_+}, say from p_−; d ≥ b_{k+1}. Let L=⌊1/(1500λ)⌋ (≥1 for n large), m=⌈8n/(L+1)⌉ ≤ C_θnρ̂, τ=ηT_{k+1}/(4m), and s_0,…,s_L independent, uniform in [0,d/4]. For fixed l the windows 𝒲_{l'}=y_0+s_{l'}−s_l+[−3T_{k+1},4T_{k+1}], l'≠l, lie in J_k∩[p_−,p_−+1.6d], to the right of p_−+0.7d; by (P1) (7T_{k+1}=14T_k) 𝒲_{l'} meets U_k with probability ≤ (4/d)·15·|U_k∩[p_−,p_−+2d]| ≤ 360λ. So with probability ≥ ¾ no 𝒲_{l'}, l'≠l, meets U_k. By Lemma 3 there are s_0,…,s_L and l with this property for which, with F=P_c and ζ=y_0−s_l+z,
 |Σ_{j≤m}a_jF(y_0+z+jτ)| ≤ (L(m+1))^{1/2}e^{σ_k} ≤ 4√n·e^{σ_k} for |z| ≤ 3T_{k+1}, |a|=1.
For y ∈ g apply Lemma 5 to u_j=F(y+(j−j_1)τ), from J_− to J_+ (each contains ≥ 4m consecutive points, N ≤ 5m/η): |F(y)| ≤ (50m/η)^{2m}·4√n·e^{σ_k}. So (P2) holds with σ_{k+1}=σ_k+C_θnρ̂ log(n/η) (nρ̂ ≥ 1).
*End, case i_a ≤ i_max.* Let N_2 be the first index with T_{N_2} ≥ n^4/w_{i_a}; so T_{N_2} ≤ 2n^{−26} and N_2 ≤ (40M+9)log_2n, log(n/η) ≤ C_θlog n. Let c' ∈ 𝒞_{i_a}, c' ⊂ c ∈ 𝒞_{i'}. If |t| ≤ 1−3ε and dist(t,U_{N_2}) ≥ n³/w_{i_a}, then Lemma 1(a) for g=P_c gives |P_{c'}(t)| ≤ ne^{σ_{N_2}}. Let U be the set of the other t, |t| ≤ 1−3ε. The components of U_{N_2} are longer than n·n³/w_{i_a} or touch ∂J_{N_2}; so |U| ≤ (1+2/n)|U_{N_2}|+n^{−20} ≤ (1+2/n)e^{ε_4/4}(|U'|/(1−ε_4)+n^{−20})+n^{−20} ≤ |U'|+3ε_4·3ρ̂+n^{−10} ≤ |H|+2ερ̂. And σ_{N_2} ≤ ¾s_1+C_θh/log n+C_θMnρ̂log²n. ∎(case 1)
*End, case i_a=i_max+1.* Now w_{i'} ≤ n^{40M+30}. Go on to T_{N_2} ∈ [½n^{−6},n^{−6}], N_2 ≤ (40M+C)log_2n. Then continue with new intervals: J_{k+1} is J_k shortened by 2d_* at both ends, d_*=ε/(100log_2n), and shifts s_l uniform in [0,d_*] (for g ⊂ J_{k+1} the windows 𝒲_{l'} lie in J_k at distance ≥ ½d_* from ∂J_k, and meet U_k with probability ≤ 15|U_k|/d_* ≤ C_θρ̂log n; so m ≤ C_θnρ̂log n); (α), (β), (P1), (P2) and |U_{k+1}| ≤ (1+2η)|U_k|+4ηT_k as before. Stop at the first k=N_3 with T_k>4ρ̂ (and use N_3 in place of N_2 in the definition of η); since ρ̂ ≤ Cn^{−θ}, T_k ≤ 8ρ̂ is much smaller than d_*, and N_3−N_2 ≤ 7log_2n, so J_{N_3} ⊃ {|t| ≤ 1−3ε}. As |U_{N_3}| ≤ 4ρ̂ (|U_0| ≤ (2+2ε)ρ̂/(1−ε_4)), U_{N_3} has only components that touch ∂J_{N_3}, and 0 is not in them. So |P_c(0)| ≤ e^{σ_{N_3}} for all c ∈ 𝒞_{i'}, |f(0)| ≤ ne^{σ_{N_3}}, σ_{N_3} ≤ ¾s_1+C_θh/log n+C_θMnρ̂log³n. This proves Proposition C, hence Theorem 1. ∎

## 4. Proof of Theorem 2 (reduction with polynomial losses)
Λ may be assumed finite. e(x)=e^{2πix}, f_t=f(·+t), H=𝕋∖E. Two known facts (R=R(Λ) ≥ 1, g ∈ L²_Λ), both from |∫_F|g|²−|F|‖g‖²| = |Σ_{λ≠λ'}…| and Σ_{λ≠λ'}|χ̂_F(λ−λ')|² ≤ R|F|: (4.1′) ∫_F|g|² ≤ (|F|+(R|F|)^{1/2})‖g‖²; (4.2′) for |E'|>0 there is V ⊂ L²_Λ, dim V ≤ 4R/|E'|, with ‖g‖² ≤ (2/|E'|)∫_{E'}|g|² for g ⊥ V.

**Proposition D (one step).** Let f ∈ L²_Λ, |E|=μ>0, |f| ≤ 1 on E, n=⌈32R/μ⌉, θ ∈ (0,1]. Then |𝕋∖E| ≤ 1/(64R), or there are E' ⊃ E and 0<g≤1 with |E'| ≥ (1+g)|E|, |f| ≤ exp(P n^{1+θ/2}g) on E', g ≥ 1/(Pn).
*Theorem 2 follows.* Let I=∫_E|f|², E_0={x ∈ E : |f|² ≤ 2I/|E|}, |E_0| ≥ ½|E|. Apply D repeatedly (to f divided by its bound). While the measure lies in [ν,2ν) we have Σg ≤ 2, so the bound for log|f| grows by ≤ P(CR/ν)^{1+θ/2}; the sum over ν=2^j|E|/2 ≤ 1 is ≤ C_θ(R/|E|)^{1+θ}. After finitely many steps |𝕋∖E_k| ≤ 1/(64R), and then by (4.1′) ‖f‖² ≤ (4/3)∫_{E_k}|f|² ≤ (4/3)(2I/|E|)exp(C_θ(R/|E|)^{1+θ}). ∎

*Proof of D.* (n ≥ 32; P, "polynomial" refer to n.) **(a) Scale.** ω=2^{−12}/n. For almost every x ∈ E let s(x)=sup{s ≤ ½ : |H∩[x−s',x+s']| ≤ 2ωs' ∀s' ≤ s}>0, σ=sup{σ' ≤ ½ : |{x ∈ E : s(x) ≥ σ'}| ≥ μ/4}. If σ=½, then |H| ≤ ω ≤ 1/(64R). Let σ<½. Then |{s ≥ σ}| ≥ μ/4, |{s ≤ σ}| ≥ ¾μ, and |H∩[x−s(x),x+s(x)]|=2ωs(x) if s(x) ≤ σ.
**(b) Relations.** Let t_1,…,t_m, m=64n, be independent, uniform in [0,σ/2], E_*={x : x+t_k ∈ E ∀k}. If s(x) ≥ σ, P(x+t_k ∉ E) ≤ 2ω; so the mean loss of {s ≥ σ} is ≤ 2ωm=2^{−5} times its measure, and |E_*| ≥ μ/8 with probability ≥ ¾. Then V from (4.2′) has dim ≤ n. Let Π be the projection of ℂ^m onto {a : Σa_kf_{t_k} ⊥ V}. For a in this space ‖Σa_kf_{t_k}‖² ≤ (2/|E_*|)∫_{E_*}|a|²Σ|f(x+t_k)|² ≤ 2m|a|². As Σ_k|(1−Π)e_k|² ≤ n=m/64, |(1−Π)e_k|² ≤ ½ for all but m/32 indices k, and then a=Πe_k has a_k ≥ ½, so dist(f_{t_k}, span{f_{t_l} : l≠k}) ≤ 4√m. By symmetry this holds for k=1 with probability ≥ ½. Translations are unitary in L²(𝕋); so for *every* fixed t ∈ [0,σ], if u is uniform in [t−σ/2,t] and t_2,…,t_m are as before, dist(f_t, span{f_{u+t_l} : 2≤l≤m}) ≤ 4√m with probability ≥ ½ (write t=u+t_1). With u uniform in [−σ/2,σ] the probability is ≥ 1/6 for every t ∈ [0,σ]. Take ⌈C log n⌉ independent copies of (u,t_2,…,t_m): there is V_* ⊂ L²_Λ, k:=dim V_* ≤ Cn log n, with
 dist(f_t,V_*) ≤ 4√m for all t ∈ [0,σ]∖𝒯, |𝒯| ≤ n^{−40}σ.
**(c) Column selection.** In L²(ν), ν=dt/σ on [0,σ]∖𝒯, consider the vectors a_λ=f̂(λ)e(λ·), λ ∈ Λ. Since f(x+t)=Σ_λe(λx)a_λ(t), the projections of the f_t to V_* give an approximation of rank ≤ k of the family (a_λ) with Hilbert–Schmidt error² ≤ 16m; so the singular values satisfy Σ_{j>k}σ_j² ≤ 16m. *There is S ⊂ Λ, |S|=k, with Σ_λdist²(a_λ,span{a_{λ'}}_{λ'∈S}) ≤ (k+1)Σ_{j>k}σ_j²* (volume sampling, Deshpande–Rademacher–Vempala–Wang): with Gram determinants G_S, Σ_{|S|=k}Σ_λG_S dist²(a_λ,span S)=(k+1)Σ_{|S'|=k+1}G_{S'}=(k+1)e_{k+1}(σ_1²,…) ≤ (k+1)Σ_{j>k}σ_j²·e_k(σ_1²,…)=(k+1)Σ_{j>k}σ_j²·Σ_{|S|=k}G_S (if e_k=0, take a spanning set S). Let P_S be the projection onto span{e(λ·)}_{λ∈S}, p_x(t)=Σ_λe(λx)(P_Sa_λ)(t). Then for every x, p_x ∈ 𝓕_k as a function on ℝ, and
 (4.4′) ∫_𝕋∫|f(x+t)−p_x(t)|²dν(t)dx ≤ (k+1)16m ≤ Cn³.
**(d) Windows.** For an interval Q let ϱ(Q)=|H∩Q|/|Q|, 5Q=concentric interval of five times the length. Consider intervals Q with |Q| ≤ σ/50 of
 type I: ω/2 ≤ ϱ(Q)<10^{−3}, ϱ(5Q) ≤ 10ϱ(Q); type II: ϱ(Q)<10^{−3}, ϱ(5Q) ≥ 2·10^{−4}.
*For almost every x ∈ E with s(x) ≤ σ there is such a Q with dist(x,Q) ≤ C(log n)|Q|.* If s(x) ≤ σ/100, let Q_0=[x−s(x),x+s(x)], ϱ(Q_0)=ω. If s(x)>σ/100, let Q_0 be an interval of length σ/50 in [x−s(x),x+s(x)] with ϱ(Q_0) ≥ ω/2 (exists by covering; ϱ(Q_0) ≤ 100ω<10^{−3}). Given Q_i with ϱ(Q_i)<10^{−3}: if ϱ(5Q_i) ≤ 10ϱ(Q_i), Q_i is of type I. Otherwise let Q_{i+1}=5Q_i if 5|Q_i| ≤ σ/50, and else let Q_{i+1} ⊂ 5Q_i be one of the five intervals of length |Q_i| with ϱ(Q_{i+1}) ≥ ϱ(5Q_i); in both cases ϱ(Q_{i+1})>10ϱ(Q_i). If ϱ(Q_{i+1}) ≥ 10^{−3}, then ϱ(5Q_i) ≥ 2·10^{−4} and Q_i is of type II. As ϱ(Q_i) ≥ 10^iω/2 this ends after ≤ C log n steps, and every step moves by ≤ 3|Q_{i+1}|.
Divide type I into the classes r/2 ≤ ϱ(Q)<r, r=2^{−l} (ω/2 ≤ r ≤ 1/500). One of the ≤ C log n classes (or type II) serves a set of x ∈ E of measure ≥ cμ/log n. By Vitali's lemma, applied to the intervals concentric with Q of length C(log n)|Q| ⊃ 5Q ∪ {x}, there are Q^1,Q^2,… (finitely many) of this class with disjoint 5Q^i and Σ|Q^i| ≥ cμ/log²n.
**(e) Filling.** Let 5Q^i=[α_i,α_i+5q_i], 5q_i ≤ σ/10; for x ∈ [α_i−σ/2,α_i] we have 5Q^i ⊂ x+[0,σ]. By (4.4′), and since the 5Q^i are disjoint,
 Σ_i (2/σ)∫_{α_i−σ/2}^{α_i}∫_{y∈5Q^i, y−x∉𝒯}|f(y)−p_x(y−x)|²dy dx ≤ Cn³.
So, except for some i with Σ|Q^i| ≤ n^{−10} in total (n^{−10} ≪ μ/log²n; the exponents can be taken as large as needed, n ≥ 32), there is x=x_i such that p(y)=p_x(y−x) ∈ 𝓕_k satisfies |f−p| ≤ n^C on 5Q^i outside a set B_i, |B_i| ≤ n^{−10}|Q^i| (Chebyshev; the y with y−x ∈ 𝒯 have in the mean over x a measure ≤ 2n^{−40}|5Q^i|). Hence |p| ≤ 2n^C on 5Q^i∖(H∪B_i).
*Type II:* this set has measure ≥ 0.19|5Q^i|; by (T) |p| ≤ e^{Cn log n} on 5Q^i, so |f| ≤ e^{Cn log n} on 5Q^i∖B_i, which contains ≥ 10^{−4}|5Q^i| of H. Adding these sets to E gives D with g=c/log²n.
*Type I, class r:* for y ∈ Q^i the interval of length 4q_i with centre y lies in 5Q^i, and H∪B_i has there the density ≤ (5/4)·10r+n^{−10} ≤ 13r<¼. Theorem 1 with θ/4 gives |p(y)| ≤ 2n^C exp(A(θ/4)k^{θ/4}(13kr+1)). As k ≤ Cn log n and nr ≥ nω/2 ≥ c, |f| ≤ exp(P n^{1+θ/4}r) on Q^i∖B_i, which contains ≥ (r/2−n^{−10})|Q^i| ≥ (r/3)|Q^i| of H. Adding these sets gives |E'∖E| ≥ crμ/log²n, i.e. D with g=cr/log²n ≥ 1/(Pn) (P n^{1+θ/4}r ≤ P n^{1+θ/2}g). ∎∎

## 5. Ledger
| Statement | Tag |
|---|---|
| Lemmas 1–5, Theorem 1 | [proved], using only (T), Jensen, Harnack, the one-sided maximal theorem with constant 1 |
| Theorem 2, β* = 1 | [proved] from Theorem 1, using in addition Vitali and the volume-sampling identity (proof included) |
| Rate: n_0(θ), A(θ) not computed; n^θ is not a power of log n | remark |
| Numerics | none used |

## 6. Points to attack
1. Step 4 is the heart. Check (4.2)–(4.4): the two failing alternatives are used on two different intervals I_r ⊃ I_{r+1} (choice of r by counting), the measure factor (1−δ)^b, and the exceptional set of Lemma 2.
2. The induction hypothesis is used four times: for the clusters after the splitting (Prop. A ⇒ Theorem 1; here the constants must be 1+O(ε)), in Step 2 (D ≤ 2t_0n), in the upper block (n_c<n) and in the lower block (D<n).
3. Lemma 4(iii) needs D<n: this is the condition on P_3 in case 2.
4. Step 5: the unknown set may grow only by the factor 1+O(ε): (α) drops known intervals shorter than η × scale with η ~ 1/(number of doublings); the price is only log(1/η) (Lemma 5). No interval is shortened by a fixed proportion per step: typical end points p_±.
5. Independence of "n large" from A: all inequalities are homogeneous in A or use A ≤ C_θn.
6. Reduction (b): the relation is obtained for every t ∈ [0,σ] outside 𝒯 by averaging over translations; (c): frequencies are chosen among those of f, so p_x is a sum with real frequencies.
