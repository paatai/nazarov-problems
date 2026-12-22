Curated by Paata Ivanisvili

# Blind reconstruction S (level 1): one-sided averaged wave operators in rank three, for a singular Rajchman measure

Files read: the brief `blind_statements_S.md`, `RULES_SUPP.md`, `targets/ROLES.md`, `problems/N013-*/problem.tex`, `constructor_A.md`; sources arXiv:1504.03820v1 and arXiv:1106.5203v1 (in /tmp). Nothing else in the target folder was opened. First version 17:39 PT, final version 18:00 PT, 21 December 2026.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| S1 | **VALID.** Complete proof in Sections 1–7, one measure μ for all r ≥ 3. It gives more than the claim: U^{−n}XU^n → 0 weakly as n → +∞ *without averages*, while A_N^−(X) has two different limit points |
| S2 | **VALID**, with a remark on the wording of the source (Section 8) |
| S3 | **NEW AS FAR AS WE CAN TELL** (Section 9: searches and credits) |

**The idea.** (1) *One scale.* Let H be the sign of the frequency on a full circle (no edges). For the rank-three kernel k(ξ,ζ)=c(ζ)−c(ξ)+b(ξ)(a(ζ)−a(ξ)) the two conditions "the row sums and the column sums of the pattern vanish" hold as soon as A=Ha and B=Hb have disjoint supports, ∫b·Ha=0, and Hc=−bHa. The pattern is one-sided if â(k)b̂(−k)=0 for k<0.
This is solved explicitly with χ=sgn sin and a parity argument. (2) *No edge effects.* The pattern is placed with a very high frequency on a smooth density ρ. The only error is then of the size Hρ/ρ. The arcsine-type density P=Re[(1+ζ)(1−2ζcosδ+ζ²)^{−1/2}] lives on a short arc and has HP=0 there; multiplying the old density by such a P makes Hρ/ρ as small as we like on most of the new measure.
(3) *Rajchman.* The factors are P(nψ(x)) with a *non-linear* ψ; then all Fourier coefficients of the density change by an arbitrarily small amount, uniformly.

## 1. Notation

x∈𝕋=ℝ/2πℤ, z=e^{ix}, dm=dx/2π, e_n(x)=e^{inx}, û(n)=∫u\bar{e_n}dm, ν̂(n)=∫\bar{e_n}dν. H is the operator (Hu)^(n)=sgn(n)û(n), sgn 0=0; it is a contraction of L²(m), ∫(Hu)v dm=−∫u(Hv)dm, \bar{Hu}=−H\bar u. So H maps real functions to purely imaginary ones.
𝒲 is the space of u with ‖u‖_𝒲=Σ(1+|n|)|û(n)|<∞. It is an algebra, H maps it to itself, C^∞⊂𝒲⊂C¹. Put
 S(x',x)=(z+z')/(z−z')=−i cot((x−x')/2). Then 1/(z−z')=½\bar{z'}(S(x',x)−1), and (Hu)(x')=p.v.∫S(x',x)u(x)dm(x) for u∈𝒲. (1.1)
𝒜 is the space of kernels 𝒦(x',x)=Σ_{l,k}C_{lk}e_l(x')\bar{e_k(x)} with |||𝒦|||=Σ|C_{lk}|<∞. For a probability measure ν on 𝕋, [𝒦]_ν is the operator f ↦ ∫𝒦(·,x)f(x)dν(x) on L²(ν). So ‖[𝒦]_ν‖ ≤ |||𝒦|||, and [𝒦]_ν is compact. If u∈𝒲, then
 S(x',x)(u(x)−u(x'))∈𝒜, with norm ≤ 2‖u‖_𝒲, (1.2)
because (z+z')(z^n−z'^n)/(z−z')=(z+z')Σ_{0≤s<n}z^sz'^{n−1−s} for n>0, and similarly for n<0. For probability measures let d(ν,ν')=sup_n|ν̂(n)−ν̂'(n)|; convergence in d implies weak-* convergence. If ν=ρdm we write [𝒦]_ρ, d(ρ,·), etc.

## 2. The pattern

**Lemma 1.** There are a,b,c∈𝒲 with mean 0 such that
 (P1) Hc+bHa=0; (P2) Hc+H(ab)−aHb=0; (P3) ∫ab dm=0; (P4) â(k)b̂(−k)=0 for all k<0;
 (P5) with m_k=â(k)b̂(−k), k ≥ 1: Σ_{k≥1}m_k=0 and m_1=16i/(105π)≠0; also â(1)≠0, b̂(−1)≠0.

*Proof.* Let ζ=e^{ix}, χ(x)=sgn sin x, p=ζ(1−ζ²)²(ζ²−1/7), q=ζ²(1−ζ²)²,
 A=(1+χ)p, B=(1−χ)\bar q, a=HA, b=HB, c=−H(bA).
p and q vanish of order two at the jumps ζ=±1 of χ. So A, B are C¹ with piecewise smooth derivative, Â(n),B̂(n)=O(|n|^{−3}), and A,B∈𝒲; hence a,b,c∈𝒲. χ has only odd frequencies, χ̂(s)=2/(πis) (s odd). p has only odd frequencies, all >0; \bar q has only even frequencies, all <0.
*Means.* Â(0)=(χp)^(0)=Σ_sp̂(s)χ̂(−s)=−(2/(πi))Σ_sp̂(s)/s=−(2/(πi))∫_0^1p(t)dt/t=−(2/(πi))∫_0^1(1−t²)²(t²−1/7)dt=0, as ∫_0^1(1−t²)²dt=8/15, ∫_0^1t²(1−t²)²dt=8/105. B̂(0)=−(χ\bar q)^(0)=0 by parity. So Ha=A, Hb=B, and a, b, c have mean 0.
*(P4).* Let k>0. If k is even, then B̂(k)=0 (χ\bar q has odd frequencies only, \bar q negative ones only). If k is odd, then Â(−k)=p̂(−k)=0 (χp has even frequencies only). So Â(−k)B̂(k)=0, and â(−k)b̂(k)=−Â(−k)B̂(k)=0.
*(P3).* AB=(1−χ²)p\bar q=0 a.e., and Σ_kâ(k)b̂(−k)=−Σ_kÂ(k)B̂(−k)=−∫AB dm=0.
*(P1).* ∫bA dm=Σ_ksgn(−k)B̂(−k)Â(k)=−Σ_{k>0}Â(k)B̂(−k)=−∫AB dm=0, by (P4). So Hc=−H²(bA)=−bA=−bHa.
*(P2).* Write a=a_++a_−, b=b_++b_− (positive and negative frequencies), Q=a_+b_−+a_−b_+. Then 0=AB=(a_+−a_−)(b_+−b_−)=a_+b_++a_−b_−−Q. So Q has the positive part a_+b_+, the negative part a_−b_− and mean 0, and H(ab)=a_+b_+−a_−b_−+HQ=2a_+b_+−2a_−b_−=aHb+bHa. With (P1) this is (P2).
*(P5).* The sum is 0 by (P3), (P4). â(1)=Â(1)=p̂(1)=−1/7; b̂(−1)=−B̂(−1)=(χ\bar q)^(−1)=Σ_kq̂(k)χ̂(k−1)=(2/(πi))Σ_kq̂(k)/(k−1)=(2/(πi))∫_0^1q(t)t^{−2}dt=(2/(πi))·8/15. The product is m_1. ∎

## 3. A density whose conjugate function vanishes where it lives

**Lemma 2.** For every L ≥ 1 and 0<ε<1 there are P∈C^∞(𝕋), P>0, ∫P dm=1, and a closed arc J such that m(J) ≤ 1/L, ∫_JP dm ≥ 1−ε, P ≥ L on J, |HP| ≤ 1 on J.

*Proof.* Let G(ζ)=(1+ζ)(1−ζe^{iδ})^{−1/2}(1−ζe^{−iδ})^{−1/2} (principal branches), |ζ|<1. G(0)=1, G∈H^p for p<2, and G is continuous on the closed disc without the points e^{±iδ}. On ζ=e^{iw}, G²=(1+cos w)/(cos w−cos δ). So for |w|<δ G is real, and positive because G(1)>0; for δ<|w| ≤ π, Re G=0.
Hence Re G is the Poisson integral of P_0(w)=1_{|w|<δ}((1+cos w)/(cos w−cos δ))^{1/2} ≥ 0, ∫P_0dm=Re G(0)=1, and P_0 ≥ cot(δ/2) on |w|<δ. For r<1 let P(w)=Re G(re^{iw}). Then P>0, P∈C^∞, ∫P dm=1, and HP(w)=i Im G(re^{iw}), as G(0) is real. Choose δ with cot(δ/2) ≥ 2L, δ/π ≤ 1/L; then J=[−δ',δ'], δ'<δ, with
∫_JP_0dm ≥ 1−ε/2. As r → 1, G(re^{iw}) → P_0(w) uniformly on J, so r close to 1 will do. ∎

## 4. Lemmas

Let ψ(x)=x+½sin x, a diffeomorphism of 𝕋, ½ ≤ ψ' ≤ 3/2. For n∈ℤ and a function u on 𝕋, u(nψ) and u(n·) denote x ↦ u(nψ(x)) and x ↦ u(nx).

**Lemma 3.** Let g∈C^∞(𝕋), Σ|û(k)|<∞, n → ∞. Then, uniformly on 𝕋,
(a) H(g·u(n·))=û(0)Hg+g·(Hu)(n·)+o(1); (b) H(g·u(nψ))=û(0)Hg+g·(Hu)(nψ)+o(1); (c) sup_{l∈ℤ}|(g·u(nψ))^(l)−û(0)ĝ(l)| → 0.
*Proof.* (a) For k≠0, ‖H(ge_{kn})−sgn(k)ge_{kn}‖_∞ ≤ 2Σ_{|l|≥n}|ĝ(l)|. Multiply by |û(k)| and sum. (b) Let k>0, N=kn, l ≤ 0. The phase Φ=Nψ(x)−lx has Φ' ≥ ½(N+|l|), |Φ''|,|Φ'''| ≤ N; two integrations by parts give |(ge^{iNψ})^(l)| ≤ C_g(N+|l|)^{−2}. So ‖H(ge^{iNψ})−ge^{iNψ}‖_∞ ≤ 2Σ_{l≤0}C_g(N+|l|)^{−2} ≤ C_g'/N.
For k<0 use complex conjugation. Multiply by |û(k)| and sum. (c) It suffices that sup_l|∫ge^{i(Nψ−lx)}dm| → 0 as |N| → ∞ (N=kn, k≠0). The second derivative of Φ=Nψ−lx is −½N sin x. The set |sin x| ≤ κ contributes ≤ C_gκ. On each of the two remaining intervals |Φ''| ≥ λ:=½|N|κ, so Φ' is monotone, |Φ'|<λ^{1/2} on an interval
of length ≤ 2λ^{−1/2}, and on the (at most two) other intervals one integration by parts gives ≤ 3λ^{−1/2}, because 1/Φ' is monotone and bounded by λ^{−1/2} there. So all integrals of e^{iΦ} over subintervals are ≤ 8λ^{−1/2}, and those of ge^{iΦ} are ≤ C_gλ^{−1/2} (van der Corput). Take κ=|N|^{−1/3}. ∎

**The operators of one scale.** Let ρ∈C^∞, ρ>0, ∫ρ dm=1; θ∈C^∞(𝕋), 0 ≤ θ ≤ 1; q=θρ^{−1/2}; n ≥ 1. Put a_*=q a(n·), b_*=q b(n·), c_*=q²c(n·) (elements of 𝒲),
 k_*(x',x)=c_*(x)−c_*(x')+b_*(x')(a_*(x)−a_*(x')), 𝒦_*=S k_*∈𝒜 (by (1.2)).
By (1.1) and S(x',x)=−S(x,x'), for f∈L²(ρdm)=L²(m) (first for smooth f, then by continuity)
 [𝒦_*]_ρf=H(c_*ρf)+b_*H(a_*ρf)−(c_*+a_*b_*)H(ρf), (4.1)
 ∫𝒦_*(x',x)f(x')ρ(x')dm(x')=H(c_*ρf)+H(a_*b_*ρf)−a_*H(b_*ρf)−c_*H(ρf) (as a function of x). (4.2)
The adjoint of [𝒦_*]_ρ in L²(ρdm) maps f to the complex conjugate of (4.2) with \bar f in place of f.

**Lemma 4 (uniform bound).** If |Hρ| ≤ ρ on supp θ, then ‖[𝒦_*]_ρ‖ ≤ C_0, where C_0 depends only on ‖a‖_∞,‖b‖_∞,‖c‖_∞.
*Proof.* *Claim:* ∫_{supp θ}|Hg|²ρ^{−1}dm ≤ 12∫|g|²ρ^{−1}dm for g∈L²(m). F=ρ+Hρ is the boundary value of an analytic function, smooth up to the boundary, F(0)=∫ρ dm=1, and Re F=ρ>0 on 𝕋 (Hρ is imaginary), hence Re F>0 in the disc; so 1/F is analytic and smooth up to the boundary too. Let g be a real trigonometric polynomial, Hg=ig̃, 𝒢=g+ig̃ (analytic, 𝒢(0)=ĝ(0)∈ℝ). Then ∫𝒢²F^{−1}dm=ĝ(0)² ≥ 0.
Write F=|F|e^{iϕ}, |ϕ|<π/2, v=cosϕ/|F|=ρ/|F|². As Re(𝒢²/F)=|F|^{−1}[(g²−g̃²)cosϕ+2gg̃ sinϕ], we get ∫g̃²v dm ≤ ∫g²v dm+2∫|gg̃||F|^{−1}dm. Here v ≤ 1/ρ and |F|^{−2}=v/ρ. So with s²=∫g̃²v dm, t²=∫g²ρ^{−1}dm: s² ≤ t²+2ts, hence s ≤ (1+√2)t. For complex g add the inequalities for the real and the imaginary part; then use density.
On supp θ, |F|²=ρ²+|Hρ|² ≤ 2ρ², so v ≥ 1/(2ρ); and 2(1+√2)² ≤ 12. This is the claim.
Now q²ρ=θ² ≤ 1. (i) ∫|b_*H(a_*ρf)|²ρ dm ≤ ‖b‖_∞²∫|H(a_*ρf)|²dm ≤ ‖b‖_∞²∫|a_*ρf|²dm ≤ ‖a‖_∞²‖b‖_∞²∫|f|²ρ dm. (ii) ∫|(c_*+a_*b_*)H(ρf)|²ρ dm ≤ ‖c+ab‖_∞²∫θ⁴ρ^{−1}|H(ρf)|²dm ≤ 12‖c+ab‖_∞²∫|f|²ρ dm. (iii) |∫H(c_*ρf)hρ dm|=|∫θ²c(n·)f H(hρ)dm|
≤ ‖c‖_∞(∫|f|²ρ dm)^{1/2}(∫θ⁴ρ^{−1}|H(hρ)|²dm)^{1/2} ≤ √12‖c‖_∞‖f‖‖h‖, norms in L²(ρdm). Add (i)–(iii). ∎

**Lemma 5 (slow functions).** Fix ρ, θ and φ∈C^∞. As n → ∞, uniformly on 𝕋,
 [𝒦_*]_ρφ=−q²(c+ab)(n·)H(ρφ)+o(1), and (4.2) with f=φ equals −q²c(n·)H(ρφ)+o(1).
*Proof.* By Lemma 3(a), H(c_*ρφ)=q²ρφ(Hc)(n·)+o(1), b_*H(a_*ρφ)=q²ρφ(bHa)(n·)+o(1), a_*H(b_*ρφ)=q²ρφ(aHb)(n·)+o(1), H(a_*b_*ρφ)=q²ρφ(H(ab))(n·)+o(1), because c, a, b, ab have mean 0. Insert this in (4.1), (4.2) and use (P1), (P2). ∎

**Lemma 6 (one-sidedness).** Fix ρ, θ and l,l'∈ℤ, and put β(R)=([𝒦_*]_ρe_{R+l},e_{R+l'})_{L²(ρdm)}. As n → ∞:
(a) sup_{R≥0}|β(R)| → 0; (b) max_{0≤R≤N_0}|β(−R)| → 0 for every fixed N_0; (c) if l=l'=0, then (1/2n)Σ_{R=0}^{2n−1}β(−R) → −m_1∫θ²ρ dm.
*Proof.* Let H_R be the operator (H_Ru)^(s)=sgn(s+R)û(s); then e_{−R}H(e_Ru)=H_Ru. With g=ρe_l, h=ρ\bar{e_{l'}}, (4.1) gives β(R)=∫[H_R(c_*g)+b_*H_R(a_*g)−(c_*+a_*b_*)H_Rg]h dm. Expanding in Fourier series,
 ∫b_*H_R(a_*g)h dm=Σ_{k,k'}â(k)b̂(k')Σ_s(qg)^(s)sgn(s+kn+R)(qh)^(−s−(k+k')n).
(qg)^ and (qh)^ decrease rapidly, so sup_{t∈ℤ∖0}Σ_s|(qg)^(s)||(qh)^(−s−tn)| → 0, and the terms with k'≠−k give o(1), *uniformly in R∈ℤ*. In the same way, uniformly in R, ∫H_R(c_*g)h dm=o(1) and ∫(c_*+a_*b_*)H_Rg·h dm=o(1), because c and ab have mean 0 (only the zero frequency of c(n·), (ab)(n·) could contribute more than o(1)).
By (P4) and â(0)=0 there remains
 β(R)=Σ_{k≥1}m_kΣ_s(qg)^(s)(qh)^(−s)sgn(s+kn+R)+o(1), uniformly in R∈ℤ. (4.3)
If R ≥ 0 (or R ≥ −N_0), the sign is +1 for all k ≥ 1 and s>−n (or s>−n+N_0), so β(R)=(Σ_{k≥1}m_k)∫q²gh dm+o(1)=o(1) uniformly: this is (a) and (b). (c) Let R=rn with κ ≤ r ≤ 2−κ, |r−1| ≥ κ. In β(−R) the sign is sgn(k−r) unless |s| ≥ κn. So β(−R)=Σ_{k≥1}m_ksgn(k−r)·∫q²ρ²dm+o_κ(1); here q²ρ²=θ²ρ, and
Σ_{k≥1}m_ksgn(k−r) is Σm_k=0 for 0<r<1 and −m_1+Σ_{k≥2}m_k=−2m_1 for 1<r<2. As β is bounded uniformly in R and n by (4.3), averaging over 0 ≤ R<2n and then κ → 0 gives ½(−2m_1)∫θ²ρ dm. ∎

**Lemma 7 (continuity in the measure).** For 𝒦,𝒦'∈𝒜 the norms (on L²(ν)) of [𝒦]_ν, [𝒦]_ν[𝒦']_ν^*, [𝒦]_ν^*[𝒦']_ν depend continuously on the probability measure ν in the weak-* topology. Moreover ([𝒦]_νe_s,e_t)_{L²(ν)}=Σ_{l,k}C_{lk}∫e_{l−t}dν∫e_{s−k}dν; so |([𝒦]_νe_s,e_t)_{L²(ν)}−([𝒦]_{ν'}e_s,e_t)_{L²(ν')}| ≤ 2|||𝒦|||d(ν,ν') for all s,t∈ℤ,
and if ν̂(n) → 0, then ([𝒦]_νe_R,e_R) → 0 as |R| → ∞.
*Proof.* As ‖[𝒦]_ν‖ ≤ |||𝒦||| for all ν, we may assume that C, C' are finite matrices, |l|,|k| ≤ D. Let J_ν:ℂ^{2D+1}→L²(ν), J_νw=Σw_le_l, and Γ_ν=J_ν^*J_ν, the matrix with the entries ∫e_k\bar{e_l}dν. Then [𝒦]_ν=J_νCJ_ν^*, so the three operators are J_νMJ_ν^* with M=C, CΓ_νC'^*, C^*Γ_νC', and
‖J_νMJ_ν^*‖=‖Γ_ν^{1/2}MΓ_ν^{1/2}‖ (polar decomposition of J_ν). Γ_ν is continuous in ν. The other statements are obvious. ∎

## 5. The construction

ρ_0=1, N'_0=1, and all sums over i<1 are 0. Suppose that the stages 1,…,j−1 are done. In particular ρ_{j−1}∈C^∞ is positive, ∫ρ_{j−1}dm=1, and we have a_i,b_i,c_i∈𝒲, 𝒦_i∈𝒜 (i<j), N'_{j−1}, and "safety radii" r_1,…,r_{j−1}>0. Let 𝐚^{(j−1)}=Σ_{i<j}a_i, 𝐛^{(j−1)}=Σ_{i<j}b_i, 𝐜^{(j−1)}=Σ_{i<j}(c_i−a_i𝐛^{(i−1)}); these are C¹ functions; Lip is the Lipschitz constant. *Stage j:*

1. Let ω_j=4^{−j}/(8(C_0+1)(1+max_{i<j}|||𝒦_i|||)), and let D_j ≥ j be such that for all i<j the part of the series of 𝒦_i outside {|l|,|k| ≤ D_j} has norm ≤ ω_j. Put C_1=1+‖c‖_∞+‖ab‖_∞ and Λ_j=1+Lip 𝐚^{(j−1)}+Lip 𝐛^{(j−1)}+max_{i<j}‖ρ_i‖_∞^{1/2}.
2. *L_j.* Take P_j, J_j from Lemma 2 with ε=2^{−j−2} and L=L_j ≥ 2^{j+2} so large that, with ϱ_j=inf ρ_{j−1}>0,
 (1+max_{|l|≤D_j}‖H(ρ_{j−1}e_l)‖_∞)/(L_jϱ_j)+1/L_j ≤ ω_j/(4C_1) and Λ_j(L_jϱ_j)^{−1/2} ≤ 2^{−j−1}. (5.1)
 Let κ_j∈C^∞(𝕋), 0 ≤ κ_j ≤ 1, supp κ_j⊂J_j, ∫κ_j²P_jdm ≥ 1−2^{−j−1}.
3. *n'_j.* Put ρ_j=Z_j^{−1}ρ_{j−1}P_j(n'_jψ), Z_j=∫ρ_{j−1}P_j(n'_jψ)dm, θ_j=κ_j(n'_jψ), q_j=θ_jρ_j^{−1/2}, E_j={x: n'_jψ(x)∈J_j}⊃supp θ_j. If n'_j is large enough, then
 (5.2) ½ ≤ Z_j ≤ 2, d(ρ_j,ρ_{j−1}) ≤ 2^{−j}min(1,r_1,…,r_{j−1}), ∫θ_j²ρ_jdm ≥ 1−2^{−j};
 (5.3) |H(ρ_je_l)| ≤ (ω_j/(2C_1))ρ_j on E_j for |l| ≤ D_j; in particular |Hρ_j| ≤ ρ_j on supp θ_j;
 (5.4) sup q_j ≤ 2^{−j}/Λ_j.
 Indeed Z_j → 1 and (5.2) follow from Lemma 3(c) (for the last statement with u=κ_j²P_j, l=0). On E_j, Z_jρ_j=ρ_{j−1}P_j(n'_jψ) ≥ L_jρ_{j−1} ≥ L_jϱ_j. By Lemma 3(b), Z_jH(ρ_je_l)=H(ρ_{j−1}e_l)+ρ_{j−1}e_l(HP_j)(n'_jψ)+o(1), and |HP_j| ≤ 1 on J_j. Dividing we get (5.3) from (5.1). On E_j, q_j² ≤ 1/ρ_j ≤ 2/(L_jϱ_j), which gives (5.4).
4. *n_j.* Let a_j=q_ja(n_j·), b_j=q_jb(n_j·), c_j=q_j²c(n_j·), and k_j, 𝒦_j=Sk_j as in Section 4 (with ρ_j, θ_j, n_j). For i ≤ j write β_i^ν(R;l,l')=([𝒦_i]_νe_{R+l},e_{R+l'})_{L²(ν)}, β_i^ν(R)=β_i^ν(R;0,0). If n_j>N'_{j−1} is large enough, then
 (5.5) ‖[𝒦_j]_{ρ_j}e_l‖ ≤ ω_j and ‖[𝒦_j]_{ρ_j}^*e_l‖ ≤ ω_j in L²(ρ_jdm) for |l| ≤ D_j;
 (5.6) |β_j^{ρ_j}(R;l,l')| ≤ 2^{−j−1} for all R ≥ 0, |l|,|l'| ≤ j, and |β_j^{ρ_j}(−R)| ≤ 2^{−j−1} for 0 ≤ R ≤ N'_{j−1};
 (5.7) |(1/2n_j)Σ_{R=0}^{2n_j−1}β_j^{ρ_j}(−R)+m_1∫θ_j²ρ_jdm| ≤ 2^{−j−1}, and (1/2n_j)Σ_{R=0}^{2n_j−1}|β_i^{ρ_j}(−R)| ≤ 2^{−i−1} for i<j;
 (5.8) (used only for the rank) for h=e_l, |l| ≤ j, 0<|s| ≤ j, let I_j^ν(f)=∫fθ_jρ_j^{1/2}h\bar{e_{sn_j}}dν. Then, up to errors ≤ C2^{−j} (C independent of j): I_j^{ρ_j}(1)=0, I_j^{ρ_j}(𝐚^{(j)})=â(s)∫θ_j²hρ_jdm, I_j^{ρ_j}(𝐛^{(j)})=b̂(s)∫θ_j²hρ_jdm,
 I_j^{ρ_j}(𝐜^{(j)})=−â(s)∫θ_j²𝐛^{(j−1)}hρ_jdm, I_j^{ρ_j}(𝐜^{(j)}+𝐚^{(j)}𝐛^{(j)})=b̂(s)∫θ_j²𝐚^{(j−1)}hρ_jdm.
 (5.5) follows from Lemma 5 and (5.3), as q_j² ≤ 1/ρ_j. (5.6) and the first part of (5.7) are Lemma 6. For the second part, 𝒦_i and ρ_j do not depend on n_j, and β_i^{ρ_j}(−R) → 0 as R → ∞ by Lemma 7. (5.8): each of the functions f is a function not depending on n_j plus, respectively, 0, a_j, b_j, c_j−a_j𝐛^{(j−1)}, c_j+a_jb_j+b_j𝐚^{(j−1)};
 the first part contributes o(1) as n_j → ∞ (Riemann–Lebesgue); a_jθ_jρ_j^{1/2}=θ_j²a(n_j·), b_jθ_jρ_j^{1/2}=θ_j²b(n_j·); the terms with c_j, a_jb_j are ≤ C sup q_j ≤ C2^{−j}; and ∫θ_j²Wh a(n_j·)\bar{e_{sn_j}}ρ_jdm → â(s)∫θ_j²Whρ_jdm for a continuous W not depending on n_j.
5. *N'_j>2n_j* is so large that (1/N'_j)Σ_{R=0}^{N'_j−1}|β_i^{ρ_j}(−R)| ≤ 2^{−i−1} for all i ≤ j (Lemma 7).
6. *r_j∈(0,2^{−j})* is so small that for every probability measure ν with d(ν,ρ_j) ≤ r_j
 (5.9) ‖[𝒦_j]_ν‖ ≤ C_0+1; ‖[𝒦_j]_ν[𝒦_i]_ν^*‖ ≤ 4^{−j} and ‖[𝒦_j]_ν^*[𝒦_i]_ν‖ ≤ 4^{−j} for i<j;
 (5.10) |β_i^ν(R;l,l')−β_i^{ρ_j}(R;l,l')| ≤ 2^{−j−1} for i ≤ j and *all* R,l,l'∈ℤ; |∫θ_j²dν−∫θ_j²ρ_jdm| ≤ 2^{−j}; |I_j^ν(f)−I_j^{ρ_j}(f)| ≤ 2^{−j} for the finitely many f,h,s in (5.8).
 For (5.10) use Lemma 7 and the fact that finitely many continuous functions are integrated. For (5.9), by Lemma 7 it is enough that the inequalities are *strict* for ν=ρ_jdm. There ‖[𝒦_j]‖ ≤ C_0 by Lemma 4 and (5.3). If 𝒦_i has the coefficients C_{lk}, then [𝒦_j]^*[𝒦_i]f=Σ_{l,k}C_{lk}(f,e_k)[𝒦_j]^*e_l and
 [𝒦_j][𝒦_i]^*f=Σ_{l,k}\bar{C_{lk}}(f,e_l)[𝒦_j]e_k. So by (5.5) and the choice of D_j both norms are ≤ |||𝒦_i|||ω_j+C_0ω_j<4^{−j}.

**The measure.** By (5.2) the sequences ρ̂_j converge uniformly on ℤ. So ρ_jdm converges weak-* to a probability measure μ, and d(μ,ρ_i) ≤ Σ_{j>i}2^{−j}r_i ≤ r_i for all i. *Hence (5.9) and (5.10) hold for ν=μ, for every j.*
*μ is a Rajchman measure:* μ̂ is the uniform limit of the sequences ρ̂_j∈c_0(ℤ). In particular μ has no atoms (Wiener).
*μ is singular:* ψ' ≥ ½, so m(E_j) ≤ 2m(J_j) ≤ 2/L_j ≤ 2^{−j}, and μ(E_j) ≥ ∫θ_j²dμ ≥ 1−2^{1−j} by (5.2), (5.10). So E=∩_n∪_{j≥n}E_j has m(E)=0 and μ(E)=1.

## 6. The operator and its averages

By (5.4) the series 𝐚=Σa_j, 𝐛=Σb_j, 𝐜=Σ(c_j−a_j𝐛^{(j−1)}) converge uniformly. Put
 𝐤(x',x)=𝐜(x)−𝐜(x')+𝐛(x')(𝐚(x)−𝐚(x')), K=[𝐤]_μ (integral operator on L²(μ) with a bounded continuous kernel).
As 𝐤(x',x)=𝐜(x)−(𝐜+𝐚𝐛)(x')+𝐛(x')𝐚(x), rank K ≤ 3. Let 𝐤^{(j)} be the same expression with 𝐚^{(j)},𝐛^{(j)},𝐜^{(j)}. Expanding, 𝐤^{(j)}−𝐤^{(j−1)}=k_j+r_j, where k_j(x',x)=c_j(x)−c_j(x')+b_j(x')(a_j(x)−a_j(x')) and
 r_j(x',x)=b_j(x')(𝐚^{(j−1)}(x)−𝐚^{(j−1)}(x'))−a_j(x)(𝐛^{(j−1)}(x)−𝐛^{(j−1)}(x')). (6.1)
(This is what the term −a_j𝐛^{(j−1)} in 𝐜 is for.) Since |cot(t/2)| ≤ 2/|t| for |t| ≤ π, |S(x',x)(u(x)−u(x'))| ≤ 2Lip u; so |S r_j| ≤ C2^{−j} by (5.4), and 𝓔=Σ_j[S r_j]_μ converges in the Hilbert–Schmidt norm.

**Lemma 8.** Let Y_j=[𝒦_j]_μ. The series Y=Σ_jY_j converges strongly on L²(μ).
*Proof.* By (5.9), ‖Y_j‖ ≤ C_0+1 and ‖Y_jY_i^*‖,‖Y_j^*Y_i‖ ≤ 4^{−max(i,j)} for i≠j. For finitely many g_j∈L²(μ), ‖ΣY_j^*g_j‖² ≤ Σ‖Y_j^*g_j‖²+2Σ_{i<j}|(Y_iY_j^*g_j,g_i)| ≤ CΣ‖g_j‖². By duality Σ_j‖Y_jf‖² ≤ C‖f‖². Hence ‖Σ_{n<j≤n'}Y_jf‖² ≤ Σ_{n<j≤n'}‖Y_jf‖²+2Σ_{j>n}j4^{−j}‖f‖² → 0. ∎

By (1.1), (1.2) the kernel 𝐤^{(n)}(x',x)/(z−z')=½\bar{z'}(S−1)𝐤^{(n)} is continuous; let X^{(n)} be its operator on L²(μ). Then X^{(n)}U−UX^{(n)}=[𝐤^{(n)}]_μ and X^{(n)}=½U^{−1}(Σ_{j≤n}(Y_j+[S r_j]_μ)−[𝐤^{(n)}]_μ). So X^{(n)} converges strongly to the bounded operator
 X=½U^{−1}(Y+𝓔−K), and XU−UX=K. (6.2)

**The future.** Let l,l'∈ℤ. For R∈ℤ, (U^{−R}XU^Re_l,e_{l'})=(Xe_{R+l},e_{R+l'})=½((Y+𝓔−K)e_{R+l},e_{R+l'+1}). As μ is a Rajchman measure, e_{R+l} → 0 weakly in L²(μ) for |R| → ∞ (test with trigonometric polynomials); so (Te_{R+l},e_{R+l'+1}) → 0 for every compact T. 𝓔, K and all Y_j are compact. Let M ≥ |l|+|l'|+1. For j>M and all R ≥ 0,
|(Y_je_{R+l},e_{R+l'+1})|=|β_j^μ(R;l,l'+1)| ≤ 2^{−j} by (5.6), (5.10). So limsup_{R→+∞}|(U^{−R}XU^Re_l,e_{l'})| ≤ ½Σ_{j>M}2^{−j} for every such M; the limit is 0. The operators U^{−R}XU^R are uniformly bounded, and trigonometric polynomials are dense in L²(μ). Hence
 **U^{−n}XU^n → 0 weakly as n → +∞, without averages**; in particular A_N^+(X) → 0.

**The past.** (A_N^−(X)1,\bar z)=(1/N)Σ_{R=0}^{N−1}(Xe_{−R},e_{−R−1})=½(1/N)Σ_{R=0}^{N−1}((Y+𝓔−K)e_{−R},e_{−R}). Fix M and let j>M.
* *N=2n_j.* The compact operator Σ_{i≤M}Y_i+𝓔−K contributes o(1) as j → ∞. For M<i<j the mean of |β_i^μ(−R)| over 0 ≤ R<N is ≤ 2^{−i} by (5.7), (5.10). For i>j, R<2n_j<N'_j ≤ N'_{i−1}, so |β_i^μ(−R)| ≤ 2^{−i} by (5.6), (5.10). For i=j, (5.7), (5.10) and (5.2) give the mean −m_1+O(2^{−j}). So limsup_j|(A^−_{2n_j}(X)1,\bar z)+½m_1| ≤ 2^{−M} for every M:
 the limit is −½m_1=−8i/(105π)≠0.
* *N=N'_j.* In the same way, now with step 5 for M<i ≤ j and with (5.6) for i>j (R<N'_j ≤ N'_{i−1}), (A^−_{N'_j}(X)1,\bar z) → 0.

So A_N^−(X) does not converge in the weak operator topology. This is S1 for r=3, up to the statement that rank K is not smaller than 3.

*Cross-check with the Fejér kernel.* By the formula in Section 5 of `constructor_A.md` A_N^+−A_N^− has, up to O(1/N), the kernel \bar zF_N(x−x')𝐤(x',x). On one scale and for N=tn this gives on the pair (1,\bar z) the value Σ_{k≥1}(1−k/t)_+m_k; for t=2 it is ½m_1, in agreement with 0−(−½m_1), and for t → ∞ it tends to Σm_k=0.

## 7. The rank

**rank K=3.** We show that {1,𝐚,𝐜} and {1,𝐛,𝐜+𝐚𝐛} are linearly independent in L²(μ). Fix h=e_l and s≠0. By (5.4) (‖ρ_j‖_∞^{1/2} ≤ Λ_i for i>j) replacing 𝐚,𝐛,𝐜 by 𝐚^{(j)},𝐛^{(j)},𝐜^{(j)} changes I_j^μ by at most CΣ_{i>j}sup q_i·‖ρ_j‖_∞^{1/2} ≤ C2^{−j}. Moreover ∫θ_j²W_jhρ_jdm → ∫Wh dμ if W_j → W uniformly, W continuous (∫θ_j²ρ_jdm → 1, ρ_jdm → μ weak-*). So (5.8), (5.10) give, as j → ∞,
 I_j^μ(1) → 0, I_j^μ(𝐚) → â(s)∫h dμ, I_j^μ(𝐛) → b̂(s)∫h dμ, I_j^μ(𝐜) → −â(s)∫𝐛h dμ, I_j^μ(𝐜+𝐚𝐛) → b̂(s)∫𝐚h dμ. (7.1)
Since â(1)≠0 and b̂(−1)≠0, (7.1) with h=1 shows that neither 𝐚 nor 𝐛 is constant μ-a.e. Let α𝐜+α_0+γ𝐚=0 μ-a.e. By (7.1) with s=1, ∫(γ−α𝐛)h dμ=0 for all h=e_l, so α𝐛=γ μ-a.e.; hence α=0, γ=0, α_0=0. Let α(𝐜+𝐚𝐛)+α_0+γ𝐛=0 μ-a.e. By (7.1) with s=−1, α𝐚=−γ μ-a.e.; hence α=γ=α_0=0. ∎
(Second proof: Bessonov, arXiv:1106.5203v1, Theorem 1: if U_1,U_2 are singular unitary operators, A is bounded and rank(AU_1−U_2A) ≤ 2, then W_+(α)−W_−(α) → 0 weakly for every s-regular summation method; the Cesàro method is one of them. In our example this fails, so rank K ≥ 3. By the same theorem, rank three is the smallest possible in S1.)

**Higher rank, same μ.** Let r>3. Take disjoint closed arcs I, I' with interiors of positive μ-measure. As μ has no atoms, the C^∞ functions supported in I span an infinite-dimensional subspace of L²(μ). So there are u_1,…,u_{r−3}∈C^∞ supported in I, linearly independent modulo span{1,𝐚,𝐜}, and v_1,…,v_{r−3}∈C^∞ supported in I', linearly independent modulo span{1,𝐛,𝐜+𝐚𝐛}.
The kernel Σ_sv_s(x')u_s(x)/(z−z') is C^∞, because I∩I'=∅. Let X' be its operator on L²(μ): it is compact, and X'U−UX' has the kernel Σ_sv_s(x')u_s(x). So (X+X')U−U(X+X') has rank exactly r. As X' is compact and e_R → 0 weakly for |R| → ∞, U^{∓n}X'U^{±n} → 0 weakly as n → ∞. So A_N^+(X+X') → 0, and A_N^−(X+X') does not converge. **This proves S1.** ∎

*Remark.* With Cf=\bar f, CUC=U^{−1}, and CXC has the roles of past and future interchanged.

## 8. S2: what it answers

*Wording of the source* (Bessonov–Kapustin, arXiv:1504.03820v1, p. 4): "The last assertion of the Theorem about Rajchman measures leads us to a stronger version of the above Conjecture. Namely, if the spectral measure of U_1 is absolutely continuous with respect to a certain Rajchman measure on the circle, then one can expect that the sequence (1) weakly tends to zero, that is, that we can get the convergence even without averaging."
Here (1) is U_2^nXU_1^{−n}−U_2^{−n}XU_1^n, and "the above Conjecture" (p. 2) assumes that U_1,U_2 are unitary with singular spectral measures and that K=XU_1−U_2X has finite rank. So the source calls it a "stronger version of the Conjecture" and says "one can expect"; the sheet should keep this wording (it is suggested, not stated as a separate numbered conjecture).
* In S1 take U_1=U_2=U. U^{−n}XU^n → 0, but U^nXU^{−n} does not converge, even in the mean. So U^nXU^{−n}−U^{−n}XU^n does not tend to 0, and neither do its Cesàro means: they are A_N^−−A_N^+, and on the pair (1,\bar z) they tend to −½m_1≠0 along N=2n_j. The stronger version is therefore false for every rank r ≥ 3, also with averages. (For rank two it is true by the source: every rank-two commutator (·,\bar{u_1})v_1−(·,\bar{u_2})v_2 on L²(μ) with nonzero u_1,v_1,u_2,v_2 satisfies its condition (3), p. 5, and for such commutators the last assertion of its Theorem gives convergence to 0 without averages.)
* Item (c) of the sheet: *yes*, one averaged wave operator can exist without the other if the commutator has rank three; three is the smallest possible rank (Bessonov). Item (d): the version without averages for Rajchman measures is false for every rank ≥ 3.
* Not answered by S1: items (a), (b), (e). In S1 the measure is special; nothing is claimed for every singular Rajchman measure.

## 9. S3: literature

*Searched* (17:40–17:46 PT): OpenAlex lists of works citing Kapustin 2005 (6), Kapustin 2010 (7), Kapustin 2012 (5), Bessonov 2012 (4), Bessonov–Kapustin 2016 (0); OpenAlex full-text searches (averaged wave operators, singular spectrum, finite-rank commutators, Rajchman measures, one-sided existence); ten arXiv listing queries (averaged wave operators; wave operators with singular spectrum, Rajchman, Cesàro; singular unitary and commutator;
authors Kapustin, Bessonov); three web searches (English and Russian). The only papers on the subject are the ones already quoted in the sheet, and V. Kapustin, *Commutators on L²-spaces*, Publ. Inst. Math. (Beograd) 97 (111) (2015), 125–137, which mentions past and future averages, but no result for rank ≥ 3. No statement about existence of exactly one averaged wave operator and no counterexample for Rajchman measures was found.
*Verdict:* S1 and Lemmas 1, 4–6 in this combination: **new as far as we can tell**. *Not checked in full text:* Kapustin 2010 (only quoted), the works citing it on model spaces and quantum walks (title and abstract level).
*Credits:* the conjecture and rank one: Kapustin; rank two: Kapustin 2012 (no convergence) and Bessonov 2012 (difference → 0); the Rajchman version: Bessonov–Kapustin. The form of 𝐤 with the correction −a_j𝐛^{(j−1)} is taken from `constructor_A.md`. Classical tools: the argument with 𝒢²/F in Lemma 4 is the Helson–Szegő argument; Lemma 8 is a simple case of the Cotlar–Stein lemma; the arcsine-type density in Lemma 2 is the classical equilibrium density of an arc;
van der Corput's estimate; oscillation of a non-linear phase as a source of Rajchman measures.

## 10. Numerical checks (evidence only; `code_blind_S/`)

* `check_pattern.py`: (P1), (P2) up to 2·10^{−7}; ‖pattern on the circle‖=3.24; row and column sums 0; (Te_R,e_R)=0 for all R ≥ 0 and R ≤ −8, and ≠0 for −7 ≤ R ≤ −1; m_1=0.048504i.
* `check_onescale_density.py`: densities as in Lemma 2 with δ=0.3, 0.1, 0.03: |Hρ|/ρ ≤ 0.073, 0.044, 0.037 on supp θ; ‖[𝒦_*]_ρ‖=13.92 in all three cases (uniform, Lemma 4; `check_algebra.py`: this is the norm of the pattern on the line, at quasi-momentum ½); ‖[𝒦_*]_ρ1‖, ‖[𝒦_*]_ρ^*1‖ ≤ 0.08.
* `check_limits.py`: for n=320, 1280, 5120: β(−1.5n)=0.0104−0.0290i, −0.0002−0.0356i, −0.0357i, limit −2m_1∫θ²ρ=−0.0357i; mean over R<2n: −0.0175i for n=5120, limit −0.0178i; max_{0≤R≤3n}|β(R)|=1.6·10^{−4}, 5.7·10^{−6}, 2.4·10^{−7}. sup_l|(P(n'ψ))^(l)−δ_{l0}|=0.71, 0.34, 0.15, 0.07 for n'=8, 64, 512, 4096 (Lemma 3(c)).
* `check_lemma5_grid.py`: Lemma 5 for φ=1, ρ=(1+½cos x)P(64ψ)/Z, cot(δ/2)=4.9: the L²(ρ) norms of the two remainders are 0.0111, 0.0220 (n=3840), 0.0014, 0.0025 (n=15360), 0.0004, 0.0006 (n=40960; the grid must have about 70 or more points per period of the pattern, with 26 points aliasing spoils the result). The main terms are 0.0019, 0.0122 for cot(δ/2)=4.9 and 0.0006, 0.0040 for cot(δ/2)=15.4: they decrease like 1/L, as (5.3) says.
* `check_two_stages.py`: the same with a first stage at frequency 3: the products ‖Y_2Y_1^*‖, ‖Y_2^*Y_1‖ for two consecutive stages. For the small parameters that fit on a grid they decrease in the expected way, but they are only moderately small: with cot(δ/2)=4.9, n_2=3840: 0.22, 0.54; cot(δ/2)=4.9, n_2=15360: 0.08, 0.47; cot(δ/2)=15.4, n_2=15360: 0.08, 0.21 (‖Y_1‖, ‖Y_2‖ are of order 10). This is far from the regime L_j ≫ 1/ω_j of the construction, so it illustrates (5.9) but does not test its size.
* `check_algebra.py`: (6.1), XU−UX=K and rank 3 for random data, errors ≤ 4·10^{−14}.

## 11. What a referee should check first

(4.1)/(4.2) with the signs in (P1), (P2); the claim in Lemma 4 (a two-weight bound that is uniform in ρ); (5.3): L_j is chosen *after* ρ_{j−1} and D_j; the uniformity in R in (4.3) and in (5.10) (this is where the Rajchman-type closeness in d, not only weak-* closeness, is used); the order of the choices L_j, κ_j, n'_j, n_j, N'_j, r_j.
