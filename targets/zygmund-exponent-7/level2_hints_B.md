Curated by Paata Ivanisvili

# N133, level 2 hints for Claim 6 (Theorem LF1): statements only, in the order of use

E_q = exponential sums with at most q real frequencies; Ē_q = closure under locally uniform limits (e(λx)T(x)∈Ē_q if T is a polynomial, deg T<q). L=log(en). C, C_i, c_0: absolute constants.

**A(n)** = least number ≥1 such that for 1≤m≤n, g∈Ē_m, I an interval, H⊂I, |H|≤|I|/100: |g|≤1 on I∖H ⇒ log sup_{I*}|g| ≤ A(n)(m|H|/|I|+1). (By (K3) A(n)≤6n.)

**Proposition 0.** If 0<δ≤1/10, 0<η≤δ/100, n≥n_0(δ,η), then A(n) ≤ n^{20η}max{n^δ, A([n^{1−δ/2}])}.

**Lemma 1.** Q∈Ē_q, J an interval, |J|=ℓ. (a) |Q|≤1 on J∖H, |H|≤ℓ/(64q) ⇒ |Q|≤2√q on the middle half of J. (b) |Q(y)|² ≤ (16q/dist(y,∂J))∫_J|Q|². (c) |Q(y)|² ≤ C(q³/ℓ)∫_J|Q|², y∈J.

**Lemma 2.** Claim 5, also for P∈Ē_q.

**Lemmas 3, 4.** Let f∈E_n, |f(y)|≤(C_0(1+|y|))^n on ℝ, n≥n_1(C_0), |y|,|z|≤3, 0<a≤1.
(3) Let σ≥n⁴, aσ≥n⁴, S a set of frequencies of f, its hull of length ≤nσ and at distance ≥σ from the other ones, f_S the part of f in S. Then |f_S(y)| ≤ CL·sup_{[y−a,y+a]}|f| + e^{−n²}.
(4) Let the frequencies lie in [Λ_0−ω,Λ_0+ω], aω≥n⁴, |f|≤e^B on [z−a,z+a], B≥0, 0<h≤1/(2ω), κ≥1. Then there is a polynomial T, deg T<κ, with |f(y)−e(Λ_0y)T(y)| ≤ Ce^B(hω)^κ for |y−z|≤h.

**Setting.** p∈E_n, |p|≤1 on I∖H, I=[−5/2,5/2], |H|=5ρ, 0<ρ≤1/100. X=max{n^δ, A([n^{1−δ/2}])}, J_0=⌈1/η⌉, N_*=n^{−9η}/ρ. Blocks of Part(σ): maximal groups of frequencies with consecutive gaps ≤σ. p_S = part of p in S, m_S=#S, cont(σ,λ) = block of Part(σ) containing λ. B(r)=[x−r,x+r].
Aim: log sup_{I*}|p| ≤ n^{19η}X(nρ+1). One may assume that the left side is ≥n^{19η}X and that ρ≤n^{−10η}/X.

**Typical point.** There is x∈I*∖H with (T1) |H∩B(r)|≤C_5ρr for 0<r≤2; (T2) |p_S(x)| ≥ e^{−C_6m_SL}sup_I|p_S| for all blocks S of all Part(σ), σ>0.
Fix x; u(r)=log sup_{B(r)}|p|, u_+=max{u,0}. So u(0+)≤0.

**Scales.** Top scale: some r_1∈[1,3/2) with u(r_1+η/16)−u(r_1) ≤ n^{η/2}u(r_1). Interior scales: all r≤r_1e^{−X}. D(r)=u(r)−u_+(re^{−X}). D^up(r)=u(re^X)−u(r), but D^up(r_1)=u(r_1+η/16)−u(r_1).
**Levels.** σ_j(r)=e^{2^{j+1}X}/r, 0≤j≤J_0+1; σ_{−1}(r)=e^{−X/2}/r.
**Charges.** λ is charged at r if r=r_1 or #cont(σ_{J_0+1}(r),λ) ≥ 2#cont(σ_{−1}(r),λ). Ch(r) = number of charged λ. For interior scales with s_{i+1}≤s_ie^{−X}: Σ_iCh(s_i) ≤ C(η)nL.
Also: if a_1>b_1≥a_2>b_2≥…, b_i≤a_ie^{−X}, then Σ_i#{λ: #cont(σ_{J_0+1}(b_i),λ) ≥ 2#cont(σ_{−1}(a_i),λ)} ≤ C(η)nL.

**One step (Prop. 9).** Rel(r) = set of the blocks S of Part(σ_0(r)) with sup_{B(r')}|p_S| ≥ e^{u(r)−D(r)/4}; r'=3r/2 for interior r, r'=r_1+η/32 for r=r_1. K(r) = number of blocks of Part(σ_{J_0+1}(r)) that contain an element of Rel(r).
If D(r)<C_7L or K(r)<N_*, then D(r) ≤ n^{6η}X(ρCh(r)+1) or D(r) ≤ n^{−η}D^up(r).

**Jump (Lemma 8).** If D(r)≥C_7L and K=K(r)≥1, put σ_*=σ_{J_0+1}(r). There is an integer ν≥0 such that (A) for some r''<n⁴/σ_*: u(r)−u_+(r'') ≤ C_82^νL, and #cont(σ_*,λ) < 2^{ν+1} ≤ #cont(n⁴/r'',λ) for at least K2^ν/(2L) of the λ; or (B) u(r) ≤ C_82^νL and K2^ν ≤ 2nL.

**Long ranges (Prop. 10).** Let a be interior, s_i=ae^{−(i−1)X}, k≥1, b=s_{k+1}, and for i≤k: u(s_i)>0, D(s_i) ≤ max{2n^{6η}X, n^{−η}D^up(s_i)}. Suppose that #cont(σ_{J_0+1}(s_k),λ) ≥ 2#cont(σ_{−1}(a),λ) for at most c_0/ρ of the λ. Let D_1=u(a)−u_+(b). Then, for every length k,
(a) D_1 ≤ C_9(n^{8η}X+n^{−η}D^up(a)), or
(b) D_1≥C_7L, at least N_* blocks S of Part(σ_0(s_k)) have sup_{B(3a/2)}|p_S| ≥ e^{u(a)−D_1/4}, and all of these have m_S ≥ D_1/(C_7L). (Then the jump lemma holds with r=a, σ_*=σ_0(s_k), D_1 for D(r), and K = the number of these blocks.)
