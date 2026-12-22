Curated by Paata Ivanisvili

# N188: the correlation-dimension identity fails for non-homogeneous self-similar measures, even for Hausdorff measures and even if every pair of contraction ratios is incommensurable

Problem: N188 (Nazarov–Peres–Shmerkin 2012, §5, "General self-similar sets"). Role: constructor A, eighteenth pass.
Started 19:45 PT, 21 December 2026; this version 20:15 PT. This file contains parts 1–3 of the task; part 4 (optional items) is in `constructor_A2.md`.

**Status: PROVED (constructor's claim, not yet audited).** The identity D(μ∗S_λμ′)=min(D(μ)+D(μ′),1) for the correlation dimension, asked for all λ≠0 and arbitrary self-similar measures without resonance, is **false** if "without resonance" means that log λ_i/log λ′_j∉ℚ for some pair i,j (the reading under which it is true for sets and for the Hausdorff dimension of measures), and it is still false if log λ_i/log λ′_j∉ℚ for *every* pair i,j. Counterexamples: strongly separated systems, explicit ratios and weights; both measures can be normalized Hausdorff measures (Theorems 2 and 3′); λ=1, and then a dense set of λ (Proposition 4). For every q∈(1,∞) there are such examples for the L^q dimension (Theorem 1, second part).
*Not claimed:* the exact value of D(μ∗μ′) in the examples; failure when there is no exact multiplicative relation Πλ_i^{n_i}=Πλ′_j^{m_j} (in all examples there is one; without such relations and under a Diophantine condition the identity is a theorem of Shmerkin and Usuki, 2026 preprint); novelty of the elementary tools (Lemmas A and B are standard).

## Claims

**Setting.** For a finite Borel measure ν on ℝ and a map h put hν=ν∘h^{−1}, B(x,r)=[x−r,x+r], S_λ(x)=λx. For q>1 let 𝒞_ν^{(q)}(r)=∫ν(B(x,r))^{q−1}dν(x), and let D_q^−(ν) ≤ D_q^+(ν) be the lower and upper limits, as r→0, of log 𝒞_ν^{(q)}(r)/((q−1)log r); D_q(ν) is the common value if they agree. For q=2 write 𝒞_ν, D_±, D: this is the correlation dimension. A self-similar measure μ is given by finitely many maps f_i(x)=λ_ix+t_i, 0<λ_i<1, and weights p_i>0, Σp_i=1: μ=Σp_if_iμ. "Strongly separated" means that the images f_i(E) of the attractor E are pairwise disjoint (and there are at least two maps).

**Theorem 1 (some pair incommensurable).** Let μ be the self-similar measure of x/3, (x+2)/3, x/4+3/8 with the weights 19/40, 19/40, 1/20, and μ′ the Cantor measure (x/3, (x+2)/3, weights ½, ½). Both systems are strongly separated and log 4/log 3∉ℚ. Then D(μ), D(μ′) exist, D(μ)+D(μ′)=1.349…>1, but
 D_+(μ∗μ′) ≤ log(3200/1083)/log 3=0.98616…<1.
More generally, for every q∈(1,∞) there is ε_0(q)>0 such that for the weights ((1−ε)/2, (1−ε)/2, ε), 0<ε<ε_0(q), one has D_q^+(μ∗μ′)<1<D_q(μ)+D_q(μ′).

**Theorem 2 (Hausdorff measures, some pair incommensurable).** Let E be the attractor of x/3, (x+2)/3, cx+t, where 0<c ≤ 1/100, log c/log 3∉ℚ, [t,t+c]⊂(1/3,2/3). Let s=dim E, let μ be the normalized measure ℋ^s|_E, and let μ′ be the normalized Hausdorff measure on the middle-third Cantor set C. Then D(μ)+D(μ′)=dim E+dim C>1, but D_+(μ∗μ′)<1 (at most 0.9953).

**Theorem 3 (all pairs incommensurable).** Let μ be the self-similar measure of x/16, x/16+1/2, x/36+1/4, x/36+3/4 with the weights ½16^{−σ}, ½16^{−σ}, ½36^{−σ}, ½36^{−σ}, where σ>0 is defined by 16^{−σ}+36^{−σ}=1, and let μ′ be the self-similar measure of x/24, x/24+1/2 with the weights ½, ½. Both systems are strongly separated; log 16/log 24 and log 36/log 24 are irrational. Then D(μ)=2σ, D(μ′)=log 2/log 24, D(μ)+D(μ′)=0.6567…<1, and
 D_+(μ∗μ′) ≤ D(μ)+D(μ′)−log(9/8)/(2 log 24)=0.6382….

**Theorem 3′ (Hausdorff measures, all pairs incommensurable).** Let E, E′ be the attractors of the two systems of Theorem 3 and let μ, μ′ be the normalized Hausdorff measures on E, E′ (in their dimensions). Let s=dim E, that is 2·16^{−s}+2·36^{−s}=1 (s=0.4412…), and δ=2·16^{−s}−2·36^{−s}=0.1770…. Then D(μ)+D(μ′)=dim E+dim E′=0.6593…<1, and
 D_+(μ∗μ′) ≤ dim E+dim E′−log(9(1−δ²)/8)/(2 log 24)=0.6457….

**Proposition 4 (many λ).** Let (μ,μ′) be one of the pairs of Theorems 1, 2, 3, 3′, with ratios λ_i, λ′_j, and let t_0<min(D(μ)+D(μ′),1) be the stated upper bound for D_+(μ∗μ′).
 (a) D_+(μ∗S_λμ′) ≤ t_0 for all λ=±λ_{i_1}⋯λ_{i_m}/(λ′_{j_1}⋯λ′_{j_n}), m,n ≥ 0. These λ are dense in ℝ.
 (b) D_−(μ∗S_λμ′) ≤ t_0 for all λ in a dense G_δ subset of ℝ∖{0}.
So the identity fails for a dense set of λ, and for the lower dimension even for a residual set of λ. (For Lebesgue-almost every λ it is true, by the classical projection theorem.)

**Proposition 5 (slices).** For the same pairs let A=supp μ, B=supp μ′. There is a line ℓ, not parallel to the axes, with dim_H((A×B)∩ℓ)>max{dim_H(A×B)−1,0}.

| Claim | Tag |
|---|---|
| Lemma A (a sub-system bounds D_q^+ from above), Lemma B (D_q for strong separation) | [proved], standard; full proofs in §1 |
| Theorems 1, 2, 3, 3′ | [proved], §§2–4; self-contained except for the standard facts 0<ℋ^s(E)<∞, dim E=s for strongly separated systems (Hutchinson), used in Theorems 2, 3′ and Proposition 5 only |
| all numerical constants | [proved] by exact rational or interval arithmetic, `code_A/verify_constants.py`; block structure of Theorem 3 checked exactly for n=2,4,6, `code_A/check_blocks.py` |
| Proposition 4 | [proved], §5; the parenthesis (almost every λ) is quoted, not used |
| Proposition 5 | [proved], §6 |
| values of 𝒞_ν at several scales | [numerical], §7, agree with the theorems; not used in the proofs |

## 1. Two standard lemmas

Words: for w=i_1…i_n put f_w=f_{i_1}∘⋯∘f_{i_n}, λ_w=λ_{i_1}⋯λ_{i_n}, p_w=p_{i_1}⋯p_{i_n}; for the empty word f_∅=id, λ_∅=p_∅=1. w^− is w without its last letter. For measures, κ ≥ κ′ means κ(A) ≥ κ′(A) for all Borel sets A. If κ ≥ κ′ ≥ 0 then hκ ≥ hκ′ and ∫φdκ ≥ ∫φdκ′ for Borel φ ≥ 0, and convolution with a positive measure preserves the inequality.

**Lemma A.** Let ν be a probability measure supported on an interval J of length L>0, let q>1, let K be a finite non-empty index set, h_k(x)=ρ_kx+c_k with 0<ρ_k<1, q_k>0 (k∈K; the maps h_k need not be distinct), and suppose that
 (1) ν ≥ Σ_{k∈K}q_kh_kν.
Let T be the unique real number with Σ_kq_k^qρ_k^{−T}=1. Then T ≥ 0 and 𝒞_ν^{(q)}(Lr) ≥ (ρ_min r)^T for 0<r<1, where ρ_min=min ρ_k. Consequently D_q^+(ν) ≤ T/(q−1).

*Proof.* The function T↦Σq_k^qρ_k^{−T} is continuous and strictly increasing from 0 to ∞, so T is well defined. Total masses in (1) give Σq_k ≤ 1, hence q_k ≤ 1 and Σq_k^q ≤ 1; so T ≥ 0.
Let 0<r<1. For words H=k_1…k_m over K put h_H, ρ_H, q_H as above, and let 𝒲_r={H: ρ_H ≤ r<ρ_{H^−}} (m ≥ 1). The lengths of words in 𝒲_r are bounded, since ρ_H ≤ (max ρ_k)^m. Claim:
 (2) Σ_{H∈𝒲_r}q_H^qρ_H^{−T}=1, (3) ν ≥ Σ_{H∈𝒲_r}q_Hh_Hν.
Let 𝒲^n consist of the words of 𝒲_r of length ≤ n and of all words H of length n with ρ_H>r. Then 𝒲^0={∅}, 𝒲^n=𝒲_r for large n, and 𝒲^{n+1} arises from 𝒲^n when each H∈𝒲^n with ρ_H>r is replaced by the words Hk, k∈K. For H one has q_H^qρ_H^{−T}=Σ_kq_{Hk}^qρ_{Hk}^{−T} by the choice of T, and q_Hh_Hν ≥ Σ_kq_{Hk}h_{Hk}ν by (1). So both statements hold for 𝒲^n, by induction, and hence for 𝒲_r.
For H∈𝒲_r the probability measure h_Hν is supported on the interval h_H(J), whose length is ρ_HL ≤ rL. If x∈h_H(J), then h_H(J)⊂B(x,Lr), so ν(B(x,Lr)) ≥ q_H by (3) (one term). Using (3) once more,
 𝒞_ν^{(q)}(Lr)=∫ν(B(x,Lr))^{q−1}dν(x) ≥ Σ_{H∈𝒲_r}q_H∫ν(B(x,Lr))^{q−1}d(h_Hν)(x) ≥ Σ_{H∈𝒲_r}q_H^q.
Finally ρ_H>ρ_min r for H∈𝒲_r and T ≥ 0, so (2) gives 1 ≤ (ρ_min r)^{−T}Σ_Hq_H^q. This is the asserted bound. For Lr<1 divide log 𝒞_ν^{(q)}(Lr) ≥ T log(ρ_min r) by (q−1)log(Lr)<0 and let r→0. ∎

(If several maps h_k coincide, the lemma is applied after adding their weights; this increases Σq_k^qρ_k^{−T} and so decreases T. This is where exact overlaps enter.)

**Lemma B.** Let μ be the self-similar measure of a strongly separated system (λ_i,t_i,p_i), and q>1. Then D_q(μ) exists and equals τ/(q−1), where Σ_ip_i^qλ_i^{−τ}=1.

*Proof.* D_q^+(μ) ≤ τ/(q−1) by Lemma A with q_i=p_i, h_i=f_i, J the convex hull of E (E is not a point). For the converse let δ>0 be the smallest distance between two of the sets f_i(E). Let 0<r<1 and let 𝒲_r be the set of words w over the index set of μ with λ_w ≤ r<λ_{w^−}. As in Lemma A (now with equality), μ=Σ_{w∈𝒲_r}p_wf_wμ and Σ_{w∈𝒲_r}p_w^qλ_w^{−τ}=1, τ ≥ 0. Let w≠w′ be in 𝒲_r. Neither is a prefix of the other; if u is their longest common prefix, then f_w(E)⊂f_u(f_i(E)), f_{w′}(E)⊂f_u(f_j(E)) with i≠j, and λ_u ≥ λ_{w^−}>r, so the distance of f_w(E) and f_{w′}(E) is at least λ_uδ>rδ. So E is the disjoint union of the sets f_w(E), w∈𝒲_r, μ(f_w(E))=p_w, and for x∈f_w(E) one has μ(B(x,rδ/2)) ≤ p_w. Hence 𝒞_μ^{(q)}(rδ/2) ≤ Σ_{w∈𝒲_r}p_w^q ≤ r^τΣ_{w∈𝒲_r}p_w^qλ_w^{−τ}=r^τ, because λ_w ≤ r and τ ≥ 0. So D_q^−(μ) ≥ τ/(q−1). ∎

## 2. Theorem 1

*Separation.* The three maps send [0,1] to [0,1/3], [2/3,1], [3/8,5/8], and 1/3<3/8, 5/8<2/3. So E⊂[0,1] and the images are disjoint. log 4/log 3∉ℚ since 4^a≠3^b for positive integers a, b.

*The bound.* Let 0 ≤ ε<1, let μ have the weights (1−ε)/2, (1−ε)/2, ε, and let g_0(x)=x/3, g_2(x)=(x+2)/3, ν=μ∗μ′. Then
 (4) μ ≥ ((1−ε)/2)(g_0μ+g_2μ), μ′=½(g_0μ′+g_2μ′).
If X∼μ and Y∼μ′ are independent, then g_aμ∗g_bμ′ is the law of (X+a)/3+(Y+b)/3=k_{(a+b)/2}(X+Y), k_d(x)=(x+2d)/3. So g_aμ∗g_bμ′=k_{(a+b)/2}ν, and the pairs (a,b)=(0,2) and (2,0) give the same map. Convolving the two relations in (4),
 (5) ν ≥ (1−ε)(¼k_0ν+½k_1ν+¼k_2ν).
All three maps have the ratio 1/3, and ν is supported on [0,2]. By Lemma A, D_q^+(ν) ≤ T_q(ε)/(q−1), where (1−ε)^q(2·4^{−q}+2^{−q})3^{T_q(ε)}=1, that is
 (6) T_q(ε)=[−log(2·4^{−q}+2^{−q})+q log(1/(1−ε))]/log 3.

*q=2, ε=1/20.* (19/20)²(3/8)=1083/3200, so D_+(ν) ≤ log(3200/1083)/log 3. This is less than 1 because 3200<3249=3·1083; its value is 0.986167….
D(μ)=τ with 2(19/40)²3^τ+(1/20)²4^τ=1 (Lemma B). For τ=0.7 the left side is 0.980…<1, so D(μ)>0.7, and D(μ′)=log 2/log 3>0.63 (from 2·4^{−1}·3^{τ′}=1). So D(μ)+D(μ′)>1.33; the interval computation gives 0.718128…+0.630929…=1.349058….

*General q.* The numbers ¼, ½, ¼ are not all equal and x↦x^q is strictly convex, so by Jensen's inequality (2·4^{−q}+2^{−q})/3>(1/3)^q, i.e. −log(2·4^{−q}+2^{−q})<(q−1)log 3. So T_q(0)/(q−1)<1, and T_q(ε)/(q−1)<1 for small ε by continuity. By Lemma B, D_q(μ)=τ_ε/(q−1), where F(ε,τ_ε)=1, F(ε,τ)=2((1−ε)/2)^q3^τ+ε^q4^τ. F is continuous on [0,1)×ℝ and strictly increasing in τ, and F(0,τ_0)=1 for τ_0=(q−1)log 2/log 3; since F(0,τ_0−η)<1<F(0,τ_0+η) for η>0, we get τ_ε→τ_0 as ε→0. So D_q(μ)+D_q(μ′)→2 log 2/log 3=1.26…>1 as ε→0. Both strict inequalities therefore hold for all small ε>0. ∎

*Remark (one measure, many q).* For the fixed weights 19/40, 19/40, 1/20 formula (6) gives a bound below 1<D_q(μ)+D_q(μ′) for q=2, 3, 5, 10, 100 (0.9862, 0.9149, 0.8333, 0.7528, 0.6845), and the limit as q→∞ of the bound is (log 2+log(20/19))/log 3=0.677….

*What goes wrong.* The part of μ that is carried by the two maps of ratio 1/3 has mass (1−ε)^n at level n; for the Hausdorff dimension it is invisible. But the L² norm at scale 3^{−n} of this part of ν is larger, by an exponential factor, than what the identity permits.

## 3. Theorem 2

The images of [0,1] are [0,1/3], [2/3,1], [t,t+c], pairwise disjoint, so the system is strongly separated, s is defined by 2·3^{−s}+c^s=1, 0<ℋ^s(E)<∞ and dim E=s (Hutchinson 1981). Since ℋ^s(f_i(A))=λ_i^sℋ^s(A) and E is the disjoint union of the sets f_i(E), the measure ℋ^s|_E satisfies ℋ^s|_E=Σλ_i^sf_i(ℋ^s|_E); so μ is the self-similar measure with the weights 3^{−s}, 3^{−s}, c^s (the self-similar probability measure is unique). In the same way μ′ is the Cantor measure. By Lemma B, D(μ)=s, because Σλ_i^{2s}λ_i^{−s}=Σλ_i^s=1, and D(μ′)=log 2/log 3=dim C.
Put d=log 2/log 3. From 2·3^{−s}=1−c^s<1 we get s>d, so D(μ)+D(μ′)=dim E+dim C>2d>1.
Put ε=c^s. Then 3^{−s}=(1−ε)/2, so (4) holds and (5), (6) apply with this ε: D_+(μ∗μ′) ≤ [log(8/3)+2 log(1/(1−ε))]/log 3. This is less than 1 if and only if (1−ε)²>8/9, i.e. ε<1−(8/9)^{1/2}=0.05719…. Since s>d and c ≤ 1/100, ε=c^s<c^d ≤ 100^{−log 2/log 3}=0.05471…<0.05719…. (By hand: 3^{4.19}<100, so 100^{−d}=2^{−log 100/log 3}<2^{−4.19}<0.0548, and 0.0548<1−0.943<1−(8/9)^{1/2}.) With ε ≤ 0.05472 the bound is at most 0.99524. ∎
(Admissible c exist: e.g. c=1/100, since 100^a≠3^b.)

## 4. Theorems 3 and 3′

*Systems.* For e∈{0,1} let a_e(x)=x/16+e/2, b_e(x)=x/36+1/4+e/2, g_e(x)=x/24+e/2. The images of [0,1] are [0,1/16], [1/4,5/18], [1/2,9/16], [3/4,7/9] for the first system and [0,1/24], [1/2,13/24] for the second; so both are strongly separated. If 16^m=24^n or 36^m=24^n with integers m,n ≥ 0, comparing the powers of 2 and 3 gives 4m=3n, 0=n, resp. 2m=3n, 2m=n, so m=n=0. So both logarithmic ratios are irrational. But
 (7) 16·36=24².

*Weights.* Give a_0,a_1 the weight p_a>0 and b_0,b_1 the weight p_b>0, 2p_a+2p_b=1, and let g_0,g_1 have the weight ½. Let μ, μ′ be the self-similar measures and τ=D(μ), τ′=D(μ′)=log 2/log 24 (Lemma B). Put
 𝐀=2p_a²16^τ, 𝐁=2p_b²36^τ; 𝐀+𝐁=1 by definition of τ; δ=𝐀−𝐁.

**Proposition 3″.** If |δ|<1/3, then D_+(μ∗μ′) ≤ τ+τ′−log(9(1−δ²)/8)/(2 log 24)<τ+τ′.

*Theorem 3 follows:* for p_a=½16^{−σ}, p_b=½36^{−σ} one has 2p_a+2p_b=1, and for τ=2σ both 𝐀 and 𝐁 are ½; so D(μ)=2σ and δ=0. *Theorem 3′ follows:* as in §3 the normalized Hausdorff measures are the self-similar measures with p_a=16^{−s}, p_b=36^{−s} and with weights ½,½ (24^{−s′}=½), D(μ)=s, 𝐀=2·16^{−s}, 𝐁=2·36^{−s}, δ=0.17701…<1/3. The numerical values are certified in `code_A/verify_constants.py`: σ=0.219347…, 2σ+τ′=0.656798…, log(9/8)/(2 log 24)=0.018530…, difference 0.638267…; s=0.441217…, s+τ′=0.659321…, gain 0.013522…, difference 0.645799….

*Proof of Proposition 3″.* **Step 1 (the product system).** Let π=μ×μ′ on ℝ². For a pair (φ,g) with φ∈{a_0,a_1,b_0,b_1}, g∈{g_0,g_1} let (φ×g)(x,y)=(φ(x),g(y)), with weight p_φ/2. Then π=Σ_{(φ,g)}(p_φ/2)(φ×g)π. A word of length n over the 8 pairs is a pair (w,v) of words of the same length n; its weight is p_w2^{−n}. If 𝒫 is a finite prefix-free set of such words, then
 (8) π ≥ Σ_{(w,v)∈𝒫}p_w2^{−|w|}(f_w×g_v)π.
Indeed let N be the maximal length in 𝒫. Then π=Σ_{|U|=N}(weight of U)·Uπ over all words U of length N; each U has at most one prefix in 𝒫, and for W∈𝒫 the words U with prefix W contribute exactly (weight of W)·Wπ.

**Step 2 (return words).** A word w over {a_0,a_1,b_0,b_1} has a *type* ξ(w)∈{a,b}^{|w|}. Let S(w) be the number of letters of type a minus the number of letters of type b. Let ℛ be the set of words w of length ≥ 1 with S(w)=0 and S(w′)≠0 for every non-empty proper prefix w′ of w. ℛ is prefix-free. Its words have even length 2k; let N_k be the number of types ξ∈{a,b}^{2k} of words in ℛ. These are the first-return paths of length 2k of simple random walk, and
 (9) Σ_{k ≥ 1}N_kx^k=1−(1−4x)^{1/2}, 0 ≤ x ≤ ¼.
(Such a path is an up-step, a Dyck path of length 2k−2 and a down-step, or its mirror image. So the sum is 2xc(x) with the Catalan generating function c(x)=(1−(1−4x)^{1/2})/(2x). The series has positive coefficients and converges at x=¼.)
For w∈ℛ of length 2k, λ_w=16^{−k}36^{−k}=24^{−2k} by (7), and p_w=(p_ap_b)^k.

**Step 3 (homotheties).** Let M ≥ 1 and 𝒫_M={(w,v): w∈ℛ, |w|=|v|=2k ≤ 2M}. 𝒫_M is prefix-free, because ℛ is. For (w,v)∈𝒫_M, f_w(x)+g_v(y)=24^{−2k}(x+y)+f_w(0)+g_v(0). So the push-forward of (f_w×g_v)π under (x,y)↦x+y is h_{w,v}ν, where ν=μ∗μ′ and h_{w,v}(z)=24^{−2k}z+f_w(0)+g_v(0). From (8),
 (10) ν ≥ Σ_{k=1}^MΣ_{w∈ℛ,|w|=2k}Σ_{|v|=2k}(p_ap_b)^k4^{−k}h_{w,v}ν.

**Step 4 (exact overlaps in the first letter).** Let w∈ℛ have type ξ and digits e_1…e_{2k} (the j-th letter is a_{e_j} or b_{e_j}, according to ξ_j), and let v=g_{e′_1}…g_{e′_{2k}}. Then
 f_w(0)=Σ_{j=1}^{2k}λ_{w_1…w_{j−1}}(e_j/2+¼·1[ξ_j=b]), g_v(0)=Σ_{j=1}^{2k}24^{−(j−1)}e′_j/2,
and λ_{w_1…w_{j−1}} depends on ξ only. The terms with j=1 contribute (e_1+e_1′)/2+¼·1[ξ_1=b]. Therefore, if ξ, e_2,…,e_{2k}, e′_2,…,e′_{2k} are fixed, the map h_{w,v} depends on (e_1,e′_1) only through e_1+e_1′∈{0,1,2}; these values occur 1, 2, 1 times, and the four weights in (10) are equal. So (10) reads
 (11) ν ≥ Σ_{k=1}^MΣ_ξΣ_{(e_j,e′_j)_{j ≥ 2}}Σ_{m=0}^2c_m(p_ap_b)^k4^{−k}h^{(k,ξ,e,e′,m)}ν, (c_0,c_1,c_2)=(1,2,1),
with maps h of ratio 24^{−2k}. For given k there are N_k types and 4^{2k−1} choices of (e_j,e_j′)_{j ≥ 2}.

**Step 5 (the exponent).** ν is supported on [0,2]. By Lemma A (q=2), D_+(ν) ≤ T_M, where T_M is the solution of G_M(T)=1,
 G_M(T)=Σ_{k=1}^MN_k4^{2k−1}(1+4+1)(p_ap_b)^{2k}4^{−2k}24^{2kT}=(3/2)Σ_{k=1}^MN_k(p_ap_b)^{2k}24^{2kT}.
By (7), 𝐀𝐁=4(p_ap_b)²(16·36)^τ=4(p_ap_b)²24^{2τ}, and 24^{2τ′}=4. So (p_ap_b)²24^{2T}=(𝐀𝐁/4)24^{2(T−τ)}=𝐀𝐁·24^{2(T−τ−τ′)}. With z=24^{T−τ−τ′},
 G_M(T)=Φ_M(z), Φ_M(z)=(3/2)Σ_{k=1}^MN_k(𝐀𝐁z²)^k.
As M→∞, Φ_M(z) increases to Φ(z)=(3/2)(1−(1−4𝐀𝐁z²)^{1/2}) for 0 ≤ z ≤ 1, by (9); here 4𝐀𝐁=(𝐀+𝐁)²−(𝐀−𝐁)²=1−δ² ≤ 1. Φ is strictly increasing on [0,1], and Φ(z_*)=1 if and only if (1−(1−δ²)z_*²)^{1/2}=1/3, i.e. z_*²=8/(9(1−δ²)); this is <1 because |δ|<1/3. Let z_*<z ≤ 1. Then Φ(z)>1, so Φ_M(z)>1 for some M, hence T_M<τ+τ′+log z/log 24 and D_+(ν) ≤ τ+τ′+log z/log 24. Let z↓z_*: D_+(ν) ≤ τ+τ′+log z_*/log 24=τ+τ′−log(9(1−δ²)/8)/(2 log 24). ∎

*Remark.* Without the overlaps of Step 4 the factor 3/2 would be missing, and for δ=0 the equation Φ=1 would have the root z=1, i.e. exactly the expected exponent τ+τ′: the tilted walk is recurrent, so the sub-system of return words carries the whole L² spectrum, and any exact overlap gives a strict gain. In Theorem 3′ the tilted walk has the drift δ≠0 and the gain 3/2 from the overlaps beats the loss 1−|δ|. For the truncation at length n=2M the bounds T_M in Theorem 3 are 0.65324 (n ≤ 6), 0.64768 (n ≤ 8), 0.63975 (n ≤ 20), 0.63835 (n ≤ 50). In Theorem 3′ they are 0.66077 (n ≤ 6, no gain yet), 0.65522 (n ≤ 8), 0.64728 (n ≤ 20), 0.64588 (n ≤ 50). (For n ≤ 6 both values were also obtained by brute force, listing all maps h_{w,v} in rational arithmetic and adding the weights of equal maps.)

## 5. Proposition 4

*An inequality.* Write ν_λ=μ∗S_λμ′, for arbitrary self-similar measures μ, μ′. If κ ≥ c·hκ′ with c>0 and h(x)=ρx+b, ρ>0, then 𝒞_κ(ρr) ≥ c²𝒞_{hκ′}(ρr)=c²𝒞_{κ′}(r), so D_±(κ) ≤ D_±(κ′). For finite words w, v: μ ≥ p_wf_wμ and f_wμ is a translate of S_{λ_w}μ, so ν_λ ≥ p_w·(translate of S_{λ_w}(μ∗S_{λ/λ_w}μ′)), and D_±(ν_λ) ≤ D_±(ν_{λ/λ_w}). Similarly μ′ ≥ p′_vg_vμ′ gives ν_λ ≥ p′_v·(translate of μ∗S_{λλ′_v}μ′), and D_±(ν_λ) ≤ D_±(ν_{λλ′_v}). Together:
 (12) D_±(ν_λ) ≤ D_±(ν_{λ_0}) whenever λ=λ_0λ_w/λ′_v.

*(a)* For λ_0=1 this is the assertion for λ>0. In all four examples μ′ is symmetric: μ′ is the law of Σ_{j ≥ 0}ρ^jη_j with independent η_j uniform on {0,c}, so S_{−1}μ′ is a translate of μ′, ν_{−λ} is a translate of ν_λ, and the assertion for −λ follows. *Density:* in all examples there are i,j with log λ_i/log λ′_j∉ℚ. With α=|log λ_i|, β=|log λ′_j| the set {mβ−nα: m,n ≥ 0} is dense in ℝ: given x and η>0, there are arbitrarily large n for which nα+x is within η of βℤ, and for large n the corresponding multiple of β is non-negative. So the numbers λ_i^n/λ_j′^m are dense in (0,∞).

*(b)* Let Λ be the set in (a) and let R>0 be the diameter of supp μ′. For λ_1∈Λ and n ≥ 1 choose r=r(λ_1,n)∈(0,1/n) with 𝒞_{ν_{λ_1}}(r) ≥ r^{t_0+1/n}; this is possible since D_+(ν_{λ_1}) ≤ t_0. Let U_n=⋃_{λ_1∈Λ}{λ: |λ−λ_1|<r(λ_1,n)/R}; U_n is open and dense. By Baire's theorem ⋂U_n∖{0} is a dense G_δ set. Let λ belong to it. For every n there is λ_1∈Λ with |λ−λ_1|R<r=r(λ_1,n). For x,x′∈ℝ and y,y′∈supp μ′, |x+λ_1y−x′−λ_1y′| ≤ r implies |x+λy−x′−λy′| ≤ 2r; so 𝒞_{ν_λ}(2r) ≥ 𝒞_{ν_{λ_1}}(r) ≥ r^{t_0+1/n}. As r(λ_1,n)→0, D_−(ν_λ) ≤ t_0. ∎

(For almost every λ: if D(μ), D(μ′) exist, then D_−(μ×μ′) ≥ D(μ)+D(μ′), and the potential-theoretic proof of Marstrand's projection theorem gives D_−(ν_λ) ≥ min(D(μ)+D(μ′),1) for a.e. λ; the opposite inequality for D_+ is elementary and holds for all λ. See the comment after Theorem 1.1 in Nazarov–Peres–Shmerkin.) The same proof gives Proposition 4 for D_q^± in the setting of the second part of Theorem 1.

## 6. Proposition 5

For strongly separated self-similar sets dim_H(A×B)=dim A+dim B.
*Theorems 1 and 2.* A=E contains the Cantor set C=B (E is closed and invariant under g_0, g_2). For ℓ={(x,x)}, (E×C)∩ℓ={(x,x): x∈C} has dimension d=log 2/log 3>0. Here dim E<1, because 1/3+1/3+1/4<1, resp. 2/3+c<1. So d>dim E+dim C−1.
*Theorems 3 and 3′.* a_0b_0(x)=x/576+1/64, b_0a_0(x)=x/576+1/4, g_0g_0(x)=x/576, g_0g_1(x)=x/576+1/48. With ρ=1/576 and K={Σ_{j ≥ 0}ρ^jω_j: ω_j∈{0,1}}, the attractor of the first two maps is F_1=(15/64)K+1/(64(1−ρ))⊂E, that of the last two is F_2=(1/48)K⊂E′. So F_1=mF_2+n with m=45/4 and n=9/575, and for ℓ={(my+n,y): y∈ℝ} the set (E×E′)∩ℓ contains a similar copy of K. Its dimension is at least log 2/log 576>0, while dim E+dim E′−1<0. ∎

## 7. Numerical check (evidence only, not used)

The outputs of all scripts are saved in `code_A/output.txt`.

`code_A/experiment_C_nu.py` computes 𝒞_ν(3^{−n}), n=1,…,10, for ν=μ∗S_λμ′ in Theorem 1 (atoms at scale 3^{−12}, FFT on a grid). Slopes of log 𝒞_ν against log r, fitted on the finer half of the scales; the identity predicts 1 for every λ:

| λ | 1 | 1/3 | 1/4 | 3/4 | 1/2 | √2/2 | 0.8137 | π/4 |
|---|---|---|---|---|---|---|---|---|
| fitted slope | 0.935 | 0.934 | 0.978 | 0.980 | 0.969 | 0.987 | 0.989 | 0.987 |

At λ=1 the local slopes are 0.895, 0.921, 0.926, 0.929, 0.934, 0.938, 0.939, 0.938, 0.927 (the last one is affected by the grid): clearly below 1 and below the proved bound 0.98617, so the true value is smaller than the bound. For λ=1/4, 3/4 (in the set Λ of Proposition 4) the drop appears with a small prefactor and is not yet visible at these scales.

`code_A/experiment_theorem3.py` computes 𝒞_ν(24^{−n/2}), n=1,…,11, for the systems of Theorems 3 and 3′ (all sums of cylinder positions at contraction ≤ 24^{−6}). Slopes over a factor 24² in r (7 consecutive windows, coarse to fine):

| system, λ | slopes over 24² |
|---|---|
| Theorem 3 (D(μ)+D(μ′)=0.6568, proved bound at λ=1: 0.6383), λ=1 | 0.549 0.604 0.611 0.622 0.617 0.628 0.629 |
| same, λ=2/3 (in Λ) | 0.601 0.615 0.612 0.636 0.630 0.631 0.629 |
| same, λ=0.7613 | 0.620 0.643 0.654 0.671 0.664 0.663 0.665 |
| same, λ=0.8911 | 0.640 0.665 0.661 0.668 0.658 0.665 0.664 |
| same, λ=√2/2 | 0.608 0.629 0.644 0.662 0.657 0.657 0.655 |
| Theorem 3′ (0.6593, proved bound at λ=1: 0.6458), λ=1 | 0.553 0.603 0.613 0.624 0.620 0.633 0.632 |
| same, λ=0.8911 | 0.640 0.664 0.664 0.670 0.662 0.669 0.667 |

At λ=1 the slopes are below the proved bound, for the "generic" λ they are at the value predicted by the identity.

## 8. What is now known about the question on the sheet

Theorem 1.1 of Nazarov–Peres–Shmerkin says D(μ_a∗S_λμ_b)=min(d_a+d_b,1) for all λ≠0 if log b/log a∉ℚ. The source notes that its proof extends "to the restrictions of Hausdorff measure to pairs C, C′ of homogeneous self-similar sets satisfying the strong separation condition" and then says: "we do not know if Theorem 1.1 is valid for measures on arbitrary self-similar measures" (sic). It leaves the non-resonance condition for this case implicit. For sets, the authors' own condition is Peres–Shmerkin, Theorem 2: "there exist j,j′ such that log(|r_j|)/log(|r′_{j′}|) is irrational"; "algebraically resonant" means that all these ratios are rational. The sheet states the question with "for some i,j".

1. *Hausdorff and packing dimension of the measures:* yes, under "some pair", for all λ≠0 (Hochman–Shmerkin 2012, Theorem 1.4, under separation; Bárány–Käenmäki–Pyörälä–Wu, Theorem 1.5, without separation; for the packing dimension note that self-similar measures are exact dimensional, so the upper bound min(dim μ+dim μ′,1) is elementary).
2. *Correlation dimension, "some pair":* **no**. Theorem 1. By Theorem 2 this is so already for the restrictions of Hausdorff measure to pairs of self-similar sets with strong separation, i.e. for the class just quoted when the word "homogeneous" is dropped. For L^q with any fixed q∈(1,∞): no (Theorem 1, second part).
3. *Correlation dimension, "every pair":* **no**. Theorems 3 and 3′.
4. *Correlation dimension and L^q, no exact relation, quantified:* yes (Shmerkin–Usuki 2026, Theorem 1.1, unrefereed): open set condition and |Σn_ilog λ_i−Σm_jlog λ′_j| ≥ c_0N^{−K} for infinitely many N and all 0 ≤ n_i,m_j ≤ N, not all zero. Consistent with 2 and 3: their condition excludes the relations 1/3=1/3 and (1/16)(1/36)=(1/24)² used here.
5. So the question as printed on the sheet ("log|λ_i|/log|λ′_j|∉ℚ for some i,j") has a negative answer for the correlation dimension, and a positive one for the Hausdorff dimension. The correct reading of "without resonance" for the correlation dimension must exclude (at least some) exact relations Πλ_i^{n_i}=Πλ′_j^{m_j}. For two homogeneous systems this is the same as log λ/log λ′∉ℚ.

*What remains open.* (i) Whether the absence of exact relations Πλ_i^{n_i}=Πλ′_j^{m_j}, (n,m)≠0, n_i,m_j ≥ 0, suffices for the identity, without a Diophantine condition. (ii) Which exact relations are harmful, for given ratios, weights and λ. (iii) Arbitrary overlaps in the individual systems. (iv) The values of D(μ∗S_λμ′) in the resonant examples. See `constructor_A2.md` for (i) and (ii).

## 9. Literature

*Read:* Shmerkin–Usuki completely (v1, 41 pp.); the relevant sections of the others. *Searched:* the lists of the 36 works citing Nazarov–Peres–Shmerkin, the 16 citing Galicer et al., the 49 citing Shmerkin's survey and the 2 citing Shmerkin–Usuki (OpenAlex, 21 December 2026); keyword searches (non-homogeneous, resonance, counterexample, L^q, correlation dimension) in the full texts of 15 of them and of Wu (Ann. of Math. 2019), Corso–Shmerkin 2024 and Shmerkin's L^q survey (arXiv:1907.07121); the list of all arXiv papers of Shmerkin; four web searches for failure of the identity for non-homogeneous measures. One automatic search summary asserted, without a source, a negative answer by "Shmerkin and Wang"; no such paper is among the arXiv papers of Shmerkin, and none of the documents returned contains such a statement, so I regard this as an error of the search engine (an auditor may want to repeat this check).

1. **P. Shmerkin, S. Usuki, arXiv:2611.00962v1 (31 Oct 2026).** Theorem 1.1 is the positive result in 4 above; (1.2) is the L^q identity, (1.3) is the slicing bound dim_B((A×B)∩ℓ) ≤ max{dim_H(A×B)−1,0}. Remark 1.4: "For homogeneous systems with contractions λ, λ′, the condition follows from an elementary argument whenever log λ/log λ′∉ℚ. […] It is plausible that (1.3) holds assuming only that ∏_{i∈I}λ_i^{n_i}≠∏_{j∈J}(λ′_j)^{m_j} (1.4) for all n∈ℕ_0^I and m∈ℕ_0^J with (n,m)≠0. Equivalently, no nonempty compositions from the two systems have the same contraction ratio." So the sentence is about slices, not about (1.2) (the sheet should say so). §7.1: "A necessary condition for Definition 7.1 is" (7.1), which is (1.4) again; Definition 7.1 is the *Diophantine condition*, so nothing is said about necessity for (1.2) or (1.3); and at the end of §7.1, "the latter can fail whenever α_i=β_j for even one pair i,j", where "the latter" is again Definition 7.1. **Nowhere do they say that (1.2) or (1.3) is false when exact relations exist, or that incommensurability of some or of all pairs is not enough.** They do not mention the question of Nazarov–Peres–Shmerkin (that paper is not in their bibliography).
2. **P. Shmerkin, Ann. of Math. 189 (2019), arXiv:1609.07802.** Theorem 7.2: the L^q identity for two homogeneous systems with log λ_2/log λ_1∉ℚ. Non-homogeneous measures occur only as single measures (§6.4, Theorem 6.6). No remark on convolutions of non-homogeneous measures.
3. **M. Hochman, P. Shmerkin, Ann. of Math. 175 (2012), arXiv:0910.1956.** §1.2 on Nazarov–Peres–Shmerkin: "all contracting maps have the same contraction ratio (while these assumptions are quite special, in this case they also establish a stronger result using correlation dimension rather than Hausdorff dimension)". Theorem 1.4 is for the (exact) dimension of Gibbs measures. No remark that the stronger result fails in general.
4. **Y. Peres, P. Shmerkin, Ergodic Theory Dynam. Systems 29 (2009), arXiv:0705.2628.** Sets only (Theorem 2 with "there exist j,j′"; Theorem 4: converse).
5. **D. Galicer, S. Saglietti, P. Shmerkin, A. Yavicoli, Nonlinearity 29 (2016), arXiv:1504.04893,** §2.2: "The assumption that each rule is homogeneous is critical for our method, and it would be interesting to know whether it can be dropped (we recall that for Hausdorff dimension there are similar results which do not require homogeneity, see [15, 7])." Open question, no counterexample.
6. **P. Shmerkin, survey "Projections of self-similar and related fractals" (2015), arXiv:1501.00875,** §4.1, on D_q(Π_αμ)=min(D_qμ,1) for all α for planar homogeneous measures with an irrational rotation: "the analog of Theorem 4.1 holds for arbitrary self-similar measures (of irrational type) in the plane, at the price of replacing L^q dimension by Hausdorff dimension. […] The problem of whether Theorem 4.1 remains valid in this setting, for any values of q, remains open." The planar analogue of our question; see `constructor_A2.md`.
7. **B. Bárány, A. Käenmäki, A. Pyörälä, M. Wu, arXiv:2308.11399,** Theorem 1.5: Hausdorff (exact) dimension only; no L^q statement.
8. **P. Shmerkin, B. Solomyak, arXiv:1406.0204,** after Theorem 1.5: the Hausdorff version "holds for more general, not necessarily homogeneous self-similar measures. In the homogeneous case, the analogous result for correlation rather than Hausdorff dimension was established in [18]". No statement on the non-homogeneous correlation dimension.
9. **A. Algom, M. Hochman, M. Wu, arXiv:2410.19648 (Proc. London Math. Soc. 2026),** introduction, on slices: "The extension of Furstenberg's conjecture to the non-homogeneous case is entirely open. It might be expected to hold under the natural arithmetical condition, namely when span_ℚ{log α_i}∩span_ℚ{log β_j}={0}". So a condition of this type is regarded as natural for slices; failure without it is not discussed.
10. **S. Usuki, arXiv:2501.13729,** Theorem 1.7: for families of Möbius maps, two of which share a fixed point and carry almost all of the weight, the expected formula for the L^q dimension of the stationary measure fails for large q, although the one for the Hausdorff dimension holds. This is the closest known relative of the mechanism here (a small sub-system dominates the L^q norm); single measures, no convolutions.

11. **A. Algom, F. Rodriguez Hertz, Z. Wang, arXiv:2609.36035 (Sep 2026),** introduction: Peres–Shmerkin "proved the expected dimension formula under arithmetic non-resonance: if Φ,Ψ are self-similar IFSs and log|f_i′|/log|g_j′|∉ℚ for some f_i∈Φ and g_j∈Ψ". So "non-resonance" for non-homogeneous systems is understood as "some pair", as on the sheet. On Nazarov–Peres–Shmerkin they quote only the homogeneous theorem.

**Verdict.** Theorems 1–3′ and Propositions 4, 5: NEW AS FAR AS WE CAN TELL. No source records that the correlation-dimension or L^q identity fails for non-homogeneous measures under incommensurability of some pair or of every pair. The proofs are short; the tools (counting coincidences in an exactly self-similar sub-system; L^q norms see exponentially small parts of a measure) are standard. An expert may regard Theorem 1 as easy once the question is asked in this form.

## 10. Where an auditor should attack

1. Lemma A: that repeated maps are allowed, that (3) is an inequality between measures preserved under iteration, and the sign of T.
2. Step 3 of §4: 𝒫_M is prefix-free in the *product* alphabet, and both words have the same length 2k and the same ratio 24^{−2k}.
3. Step 4: that all four weights are equal and that λ_{w_1…w_{j−1}} does not depend on the digits.
4. Step 5: the bookkeeping of the powers of 4 and 24, the limit M→∞, and 4𝐀𝐁=1−δ².
5. Theorem 2: identification of the normalized Hausdorff measure with the natural self-similar measure; the inequality 100^{−log 2/log 3}<1−(8/9)^{1/2} (0.0547 against 0.0572, a small margin).
6. §8: the reading of the question. The source does not write down the non-resonance condition for the non-homogeneous case.

## 11. Proposed text for the sheet (LaTeX)

```latex
% preamble: \newtheorem*{theorem*}{Theorem}; the last entry belongs to the bibliography
\section{Our progress}
\textbf{For the correlation dimension the answer is negative} under the
non-resonance condition ``$\log\lambda_i/\log\lambda'_j\notin\mathbb Q$ for some
$i,j$'', under which the identity is true for sets \cite{PS} and for the Hausdorff
dimension of measures \cite{HS,BKPW}. It is still negative if
$\log\lambda_i/\log\lambda'_j\notin\mathbb Q$ for \emph{all} $i,j$, and in both cases
the measures can be normalized Hausdorff measures on strongly separated sets.
Write $D_+$ for the upper correlation dimension.

\begin{theorem*}
\textup{(1)} Let $\mu$ be the self-similar measure of $x/3$, $(x+2)/3$, $x/4+3/8$ with
weights $\frac{19}{40},\frac{19}{40},\frac1{20}$, and $\mu'$ the Cantor measure. Then
$D(\mu)+D(\mu')>1.3$, but $D_+(\mu*\mu')\le\log(3200/1083)/\log3<0.987$. For every
$q\in(1,\infty)$ there are weights $(p,p,1-2p)$ for which the $L^q$ dimensions satisfy
$D_q^+(\mu*\mu')<1<D_q(\mu)+D_q(\mu')$.

\textup{(2)} Let $E$ be the attractor of $x/3$, $(x+2)/3$, $cx+t$ with $0<c\le1/100$,
$\log c/\log3\notin\mathbb Q$, $[t,t+c]\subset(\frac13,\frac23)$, and let $\mu,\mu'$ be the
normalized Hausdorff measures on $E$ and on the middle-third Cantor set $C$. Then
$D(\mu)+D(\mu')=\dim E+\dim C>1$, but $D_+(\mu*\mu')<1$.

\textup{(3)} Let $E$, $E'$ be the attractors of $x/16$, $x/16+\frac12$, $x/36+\frac14$,
$x/36+\frac34$ and of $x/24$, $x/24+\frac12$, and let $\mu,\mu'$ be the normalized
Hausdorff measures. All ratios $\log16/\log24$, $\log36/\log24$ are irrational,
$D(\mu)+D(\mu')=\dim E+\dim E'=0.6593\ldots<1$, but $D_+(\mu*\mu')\le0.6458$.

\textup{(4)} In all these examples $D_+(\mu*(\mu'\circ S_\lambda^{-1}))\le D_0$ for a dense
set of $\lambda$, and $D_-(\mu*(\mu'\circ S_\lambda^{-1}))\le D_0$ for a residual set of
$\lambda$, with a constant $D_0<\min(D(\mu)+D(\mu'),1)$ that depends on the example.
\end{theorem*}

\emph{Proof in brief.} If $\nu\ge\sum_kq_k\,\nu\circ h_k^{-1}$ with affine maps $h_k$ of
ratios $\rho_k$, then $D_+(\nu)\le T$, where $\sum_kq_k^2\rho_k^{-T}=1$; weights of equal
maps are added first. (1), (2): the two maps of ratio $\frac13$ give, for
$\nu=\mu*\mu'$, $\nu\ge(1-\varepsilon)(\frac14k_0\nu+\frac12k_1\nu+\frac14k_2\nu)$,
$k_d(x)=(x+2d)/3$, where $\varepsilon$ is the weight of the third map; so
$D_+(\nu)\le(\log\frac83+2\log\frac1{1-\varepsilon})/\log3$, which is $<1$ for
$\varepsilon<1-\sqrt{8/9}$. (3): $16\cdot36=24^2$, so the words of the first system with
equally many letters of ratio $\frac1{16}$ and $\frac1{36}$ have the same contraction as
the words of the same length of the second system. Take the first-return words; in their
first letters there is an exact overlap with multiplicities $1,2,1$. With
$\delta=2\cdot16^{-s}-2\cdot36^{-s}$ the equation for $T$ becomes
$\frac32\bigl(1-\sqrt{1-(1-\delta^2)24^{2(T-s-s')}}\bigr)=1$, which gives
$T=s+s'-\log(9(1-\delta^2)/8)/(2\log24)$.

\emph{What this means.} The correlation dimension sees exponentially small parts of the
measure; an exactly resonant sub-system of zero $\mu\times\mu'$-measure can dominate it. So
``without resonance'' must exclude exact relations
$\prod\lambda_i^{n_i}=\prod(\lambda'_j)^{m_j}$. If this is done in a quantitative way, the
identity is true (\cite[Theorem~1.1]{ShU}, unrefereed preprint). The same examples violate
the slicing bound $\dim((A\times B)\cap\ell)\le\max\{\dim(A\times B)-1,0\}$.

\emph{Novelty.} No source known to us records these examples. A related mechanism for
stationary measures of M\"obius systems is in \cite[Theorem~1.7]{Us}.

\emph{What remains open.} Whether the absence of exact relations suffices, without a
Diophantine condition; arbitrary overlaps. (The sentence ``It is plausible that (1.3)
holds assuming only \ldots'' in \cite{ShU} refers to the slicing bound, which is their
(1.3); the $L^q$ identity is (1.2).)

\bibitem{Us} S.~Usuki, \emph{On the $L^q$ dimension of stationary measures for M\"obius
iterated function systems}, arXiv:2501.13729 (2025).
```

## Errata after the audit (21 December 2026, PT)

The text above is unchanged (its md5 was 695db88dd32cd87719bf6c2f197005ba). F1–F6 are the fixes of `audit_hostile_A.md`, Section 5. They concern the wording and the hypotheses in the proposed sheet text and the literature; no theorem, proposition or proof changes. The status line at the top ("not yet audited") is superseded by `AUDIT.md`, and Section 11 by the sheet N188, where all points below are applied.

1. (F1) *Section 11, "What this means".* "must exclude exact relations" is too strong. Read: "must exclude at least some exact relations Πλ_i^{n_i}=Πλ′_j^{m_j}", as in Section 8, item 5. For a relation such as 1/3=1/3 with one map of ratio 1/3 on each side and otherwise independent ratios (for instance {1/3,1/4} against {1/3,1/5}) nothing is proved.
2. (F2) *Section 11, first paragraph.* Add: "All examples contain an exact relation Πλ_i^{n_i}=Πλ′_j^{m_j}, (n,m)≠0; they say nothing about systems without such relations."
3. (F3) *Section 11, "What this means".* The positive theorem needs a separation hypothesis. Read: "If all exact relations are excluded in a quantitative (Diophantine) way, the identity is true under the open set condition (Shmerkin–Usuki, Theorem 1.1, unrefereed preprint)."
4. (F4) *Section 11, "Proof in brief".* Add the hypotheses of Lemma A: ν is a probability measure with compact support, and there are finitely many maps h_k(x)=ρ_kx+c_k with 0<ρ_k<1, q_k>0.
5. (F5) *Statements of openness on the sheet.* The sentence "It is plausible that (1.3) holds assuming only …" of Shmerkin and Usuki is about slices, not about the L^q identity, which is their (1.2); "bare non-resonance" is no longer open for the correlation dimension. Both corrected on the sheet.
6. (F6) *Section 9, two additions.* (a) Shmerkin, Ann. of Math. 189 (2019), remark d) after Corollary 8.3, on slices of planar self-similar sets: "However, the homogeneity assumption is likely an artifact of the proof." So "no remark" in item 2 is right only for convolutions, and the expectation in print was that homogeneity can be dropped. (b) B. Bárány, I. Kolossváry, S. Troscheit, arXiv:2509.07888, §1.2.2: an analytic system with strong exponential separation for which the natural measure "exhibits a dimension drop of the L^q dimension for large q", because two maps have a common fixed point. This is a relative of item 10.
7. (From `blind_reconstruction_A.md`, Section 8.) *Novelty for large q.* For the measures of Theorem 2 and all large q the failure follows at once from Shmerkin 2019, Lemmas 1.7 and 1.8. If D_q(μ∗S_{−1}μ′)=1 for all q, then every set {(x,y)∈E×C: x−y=a} has upper box dimension at most dim E+dim C−1<dim C; but for a=0 this set contains {(x,x): x∈C}. And S_{−1}μ′ is a translate of μ′. We found this stated nowhere. So the new content is the case q=2 and every fixed q>1, and the case in which all pairs are incommensurable.
8. *Status of the claims.* Checked twice (hostile audit and blind reconstruction): Theorems 1, 2, 3; Proposition 3″ and Theorem 3′ (they were not among the statements given to the blind reconstruction, which found and proved them as Extra 1 of its Section 6); Proposition 4(a) for λ=±3^k (Theorems 1, 2) and λ=±24^k (Theorems 3, 3′), k∈ℤ; Proposition 5 for Theorems 1, 2. Hostile audit only: the rest of Propositions 4 and 5.
