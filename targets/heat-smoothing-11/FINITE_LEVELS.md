Curated by Paata Ivanisvili

# N213, constructor A: reversible chains with finitely many levels, and exact monotone fields

Wednesday 30 December 2026, 23:20 PT. **Final version, 31 December 2026** (integrator). Base: the audited text, md5 0777ef4933482fea289b128e9407ae19. The fixes of the hostile audit (`audit_hostile_2.md`, I6) stand at the marks [Fix …], additions of the integrator at the marks [I]. Checks: `AUDIT.md`.

Setting: finite set X, N generator of a reversible chain with rates w_xy = w_yx ≥ 0 and measure π, P_t = e^{−tN}, norms in L^p(π); a_p = |a|^{p−2}a; f = Σ_{λ∈Λ}f_λ, Nf_λ = λf_λ, |Λ| = L, d = min Λ > 0. ⟨·,·⟩ = L²(π).
No constant independent of L exists for all chains (`COUNTEREXAMPLE_GENERAL.md`). Here: explicit constants that depend only on L (and p), not on the levels, the chain or d.

## 1. L levels, all p
> **Theorem F.** (a) ‖P_{5L/d}f‖_p ≤ ½‖f‖_p for all 1 ≤ p ≤ ∞. (b) For 2 ≤ p < ∞: ⟨f_p,Nf⟩ ≥ c_p(d/L)‖f‖_p^p with c_p = (4(p−1)/p²)·2^{1−2p}/5.

*Proof.* (a) Let λ_1,…,λ_L be the levels, Q_i = e^{1−λ_i/d} ∈ (0,1], b_m = e^mP_{m/d}f = Σ_iQ_i^mf_i (m = 0,1,2,…). By Newton interpolation at the nodes Q_i, for X ∈ {Q_1,…,Q_L}: X^m = Σ_{j=0}^{L−1}D_j∏_{i≤j}(X−Q_i), D_j = [Q_1,…,Q_{j+1}]X^m = h_{m−j}(Q_1,…,Q_{j+1}) (complete homogeneous polynomial), so 0 ≤ D_j ≤ C(m,j). The coefficients of ∏_{i≤j}(X−Q_i) have absolute sum ≤ 2^j. Hence ‖b_m‖_p ≤ Σ_{j<L}2^jC(m,j)·max_{k<L}‖b_k‖_p, and ‖b_k‖_p ≤ e^k‖f‖_p because P_t is a contraction. So
 ‖P_{m/d}f‖_p ≤ e^{L−1−m}Σ_{j<L}2^jC(m,j)‖f‖_p. For m = 5L: Σ_{j<L}2^jC(5L,j) ≤ 2^{L−1}(5e)^L, so the factor is ≤ (1/(2e))(10e^{−3})^L < ½.
(b) *Low energy lemma, all t > 0, p ≥ 2:* ‖f−P_tf‖_p^p ≤ 2^{p−1}t·(p²/(4(p−1)))⟨f_p,Nf⟩. With Φ(a) = |a|^{p/2−1}a: |a−b|^p ≤ 2^{p−2}(Φ(a)−Φ(b))² and (a−b)(a_p−b_p) ≥ (4(p−1)/p²)(Φ(a)−Φ(b))². Let (X_0,X_t) be the stationary chain. By Jensen ‖f−P_tf‖_p^p ≤ E|f(X_0)−f(X_t)|^p ≤ 2^{p−2}E(Φ(f(X_0))−Φ(f(X_t)))² = 2^{p−1}⟨Φ(f),(1−P_t)Φ(f)⟩ ≤ 2^{p−1}t⟨Φ(f),NΦ(f)⟩ ≤ 2^{p−1}t(p²/(4(p−1)))⟨f_p,Nf⟩.
With t = 5L/d and (a), ½‖f‖_p ≤ ‖f−P_tf‖_p. ∎
[Fix I6] The factor in (a) is at most (1/(2e))·10e^{−3} < .0916 for every L. With ‖f−P_tf‖_p ≥ .908‖f‖_p the same proof gives c_p = (8(p−1)/(5p²))·(.454)^p in place of (8(p−1)/(5p²))·(.25)^p.
[B] The blind reader (`blind_reconstruction_negative.md`, Section 7) has the factor e^{−3} in (a), and (b) for all 1 < p < ∞ with c_p = (p−1)/(5p²): with P = P_{5L/d} one has E f_pPf ≤ ½E|f|^p, so ½E|f|^p ≤ E f_p(1−P)f ≤ (p²/(2(p−1)))(5L/d)E f_pNf.
[I] For p > 2 and many levels a better bound is known: ⟨f_p,Nf⟩ ≥ c_pdL^{−(1−2/p)}‖f‖_p^p (`NO_FIELD_AND_SPEEDS.md`, Section 3b).
[I] On the cube, for functions with spectrum in [d,d+m], a rate c(p,X)·d/m was known before, also for values in a K-convex space X: A. Eskenazis, P. Ivanisvili, Polynomial inequalities on the Hamming cube, Theorem 10.

*Remarks.* For complex f use real and imaginary parts in (a) only; (b) is stated for real f. The upper bounds of M, R (c(L) ≲ (log L)^{−2}) show that some dependence on L is necessary.

## 2. Exact monotone fields
> **Lemma 1.** Let p > 2, φ_p = arccos(1−2/p), |φ| ≤ φ_p, W(z) = Σw_λz_λ with complex w_λ. The field h_λ(z) = Re(e^{iφ}w̄_λ|W|^{p−2}W) satisfies ⟨z−z′,h(z)−h(z′)⟩ ≥ 0 for all z,z′ ∈ ℝ^L. For p = 4, φ = π/3 its derivative satisfies ⟨e,Dh(m)e⟩ = 2[Re(e^{iπ/6}W(m)W̄(e))]².

*Proof.* The left side is Re[e^{iφ}·conj(W−W′)(|W|^{p−2}W−|W′|^{p−2}W′)] ≥ 0: this is the known accretivity |Im(…)| ≤ ((p−2)/(2√(p−1)))Re(…) and tan φ_p = 2√(p−1)/(p−2). For p = 4: Re[e^{iπ/3}(2|W|²|D|²+W²D̄²)] = |W|²|D|²(1+cos(2ψ+π/3)), ψ = arg(WD̄). ∎
So g = |s|^{p−2}s·(1,…,1)−Σ_kc_kh^{(k)}, c_k ≥ 0, always satisfies (1') with C = 0, s = Σz_λ. For W = Σe^{−ζλ}z_λ this is the contractivity of P_ζ in the sector. For p = 4 and one W the identity in Lemma 1 is the general solution of "(1a) with one square" [algebra; from a working note, not audited].

## 3. Two levels, p = 4: closed form
> **Theorem 2.** For all reversible chains and all real f = f_λ+f_{λ′}, 0 < λ ≤ λ′:  ⟨f³,Nf⟩ ≥ .32·λ‖f‖_4^4. The field is g_μ(z) = s³−2|W|²Re(e^{iπ/3}w̄_μW), W = af+(iκ/r)φ, where (after scaling λ = 1, λ′ = r) f = s, φ = (N−1)f = (r−1)z_r, a² = (1+√3)/4, κ = (1−a⁴)/(√3a³).

*Proof.* (1') holds by Lemma 1 (C = 0). It remains to show ⟨Λz,g(z)⟩ ≥ .32s⁴. In terms of functions Σμz_μ = f+φ and W(Λz) = a(f+φ)+iκφ. Put φ = rtf, f = 1: W = a+iκt, W(Λz) = a+rt(a+iκ), and
 Q(t) = 1+rt−2|W|²Re[e^{iπ/3}W·conj(W(Λz))] = Q_0(t)+rQ_1(t),
 Q_0 = 1−(a²+κ²t²)(a²−√3aκt),  Q_1 = t−(a²+κ²t²)·t·[a²+√3aκ+(κ²−√3aκ)t].
With x = a² and √3a³κ = 1−x² =: y one gets a²+√3aκ = 1/x and
 Q_1 = t²·{(√3aκ−κ²)x−(κ²/x)t+(√3aκ−κ²)κ²t²}.
The discriminant of {…} vanishes iff κ/x = 2(√3aκ−κ²)√x, i.e. √3 = 8x²−2, i.e. x = (1+√3)/4. So Q_1 ≥ 0, and since r ≥ 1, Q ≥ Q_0+Q_1 =: q. Here y = (6−√3)/8 and
 q(t) = y+yt+(y−2y²/(3x²))t²+((y³−y²)/(3x⁴))t³+(y³/(3x⁴)−y⁴/(9x⁶))t⁴ = .53349+.53349t+.12676t²−.20337t³+.14391t⁴.
As .20337² < 4·.12676·.14391, the last three terms are ≥ 0, so q ≥ .6y > .32 for t ≥ −.4. For t = −u < 0, q = F(u) is convex in u, F(.62) > .3211, F′(.62) > −.0047, F′(.65) > 0, so F ≥ .3211−.0047·.23 > .32 on (0,.85] and F is increasing after .65. ∎

*Remarks.* (a) z = (z_1,z_r) is arbitrary in ℝ², also for f = 0 (then Q ≥ 0 by homogeneity). (b) With W optimised for each r one obtains exactly the values of the semidefinite programme for all cubic fields: .3906 (r = 1), .4000 (1.05), .4244 (1.2), .4596 (1.5), .4946 (2), .5277 (3), .5678 (10), .5823 (∞) [numerical, code/oneW.py], so for two levels ONE functional W is optimal among cubic fields.
(c) L levels merging to one point (Jordan block), best cubic field [numerical, code/cubicJ.py; confirmed by the auditor with another program]: .391, .363, .311, .295, .271, .261, .245 for L = 2,…,8: consistent with c(L) → 0.
