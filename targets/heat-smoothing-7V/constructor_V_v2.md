Curated by Paata Ivanisvili

# N213, Line V: a convex functional for the heat semigroup on the cube, a four-point inequality, and what they give for tail functions

Problem: N213 (heat smoothing conjecture of Mendel and Naor, real-valued case, p > 2, on the cube). Folder `targets/heat-smoothing-7V/`. The working notes (`notes_V.md`) are not in this folder. The numerical statements of section 6 were not checked by anybody else.

**Version 2, 30 December 2026 (integrator).** Base: the audited text `constructor_V.md`, md5 7354d26472efda7d115a691f856b3675. The issues 5 and 6 of the hostile audit are carried out at the places marked [issue 5], [issue 6]; nothing else in the mathematics was changed.

**Status.** Theorems A, B and Proposition C are proved below (hostile audit VALID, blind reconstruction PROVED at level 1, see `AUDIT.md`; C uses the Heilman–Ivanisvili theorem for exponents < 2). The conjecture itself is NOT proved: Theorem B needs a positivity hypothesis (POS), which is discussed in section 6.

## 0. Notation

X = {−1,1}^n with the uniform probability measure μ, E = mean, ⟨u,v⟩ = E uv, w_S Walsh functions, N w_S = |S|w_S, P_t = e^{−tN}. For B ⊂ {1,…,n}, s_B u(x) = u(x^B), where x^B is x with the coordinates in B flipped; J_B = (1−s_B)/2, an orthogonal projection. The J_B commute. N = Σ_iJ_{i}.
A *flip generator* is 𝒩 = Σ_{B≠∅}c_BJ_B with c_B ≥ 0. R_t = e^{−t𝒩} is a symmetric Markov semigroup; all these semigroups commute. 𝒩 is *irreducible* if the B with c_B > 0 generate the group Z_2^n; then the kernel of R_t is strictly positive for t > 0.
T_d = {f : X → ℝ, f̂(S) = 0 for |S| < d}. For p > 2: q = 2p/(p−2) > 2 and r = p/2; so r = q/(q−2) and 1/r+2/q = 1. M_w = multiplication by w. For symmetric operators on L²(X), S ≤ S' means S'−S is positive semidefinite. For g : X → ℝ^K we write Sg for the action on the components, |g| for the Euclidean length.

**Definition.** For S ≥ 0 on L²(X), S ≠ 0:  **Θ_r(S) = min{ ‖w‖_r : w : X → [0,∞), S ≤ M_w }.**

**Lemma 1 (duality).** Θ_r(S) = max{ E⟨Sg,g⟩ / ‖|g|‖_q² : g : X → ℝ^{K}, g ≠ 0 }, K = |X|. If g is a maximizer with ‖|g|‖_q = 1 and w = Θ|g|^{q−2}, Θ = Θ_r(S), then ‖w‖_r = Θ, S ≤ M_w and Sg = wg.
*Proof.* If S ≤ M_w, then E⟨Sg,g⟩ ≤ E w|g|² ≤ ‖w‖_r‖|g|²‖_{q/2}. Conversely, E⟨Sg,g⟩ = Tr(SD) with D = Σ_l|g_l⟩⟨g_l|, and |g|² = ρ_D is the diagonal; every D ≥ 0 is of this form. Let D maximize Tr(SD) on the compact set {D ≥ 0, ‖ρ_D‖_{q/2} ≤ 1}; let Θ' be the maximum, so ‖ρ_D‖_{q/2} = 1. For u ∈ L²(X), τ ≥ 0 compare with D+τ|u⟩⟨u|: ⟨Su,u⟩ ≤ Θ'·(d/dτ)‖ρ_D+τu²‖_{q/2}|_{τ=0+} = Θ'E ρ_D^{q/2−1}u². So S ≤ M_w for w = Θ'ρ_D^{q/2−1}, and ‖w‖_r = Θ' because (q/2−1)r = q/2. Hence Θ' = Θ_r(S). Finally Tr((M_w−S)D) = Θ'−Θ' = 0 and M_w−S ≥ 0 give (M_w−S)g_l = 0. ∎
Θ_r is continuous in S (it is monotone and Θ_r(S+ε·1) ≤ Θ_r(S)+ε).

---------------------------------------------------------------------------------------------------
## 1. The second derivative

**Lemma 2.** Let 𝒦 be a finite dimensional Hilbert space, 𝒩_v a self-adjoint operator on 𝒦, T_0 : L²(X) → 𝒦 linear, 𝒩 a flip generator, T_σ = e^{−σ𝒩_v}T_0e^{−σ𝒩}, S_σ = T_σ*T_σ ≠ 0 and m(σ) = ½log Θ_r(S_σ). Suppose that for σ = σ_0 the maximum in Lemma 1 is attained by a scalar function g > 0, ‖g‖_q = 1. Put w_0 = g^{q−2}, G = g^{q−1}. Then there is a C^∞ function ψ near σ_0 with ψ ≤ m, ψ(σ_0) = m(σ_0) and
  ψ''(σ_0) ≥ (1/q)·𝒮(g),  𝒮(g) = E[ (𝒩G)²/w_0 + (q−2)𝒩g·𝒩G − (q−1)w_0(𝒩g)² ].

*Proof.* Write T = T_{σ_0}, Λ² = Θ_r(S_{σ_0}), v = Tg/Λ. By Lemma 1: ‖v‖ = 1, T*v = ΛG, and
   (1.1) ‖Tu‖² ≤ Λ²E w_0u² for all u ∈ L²(X).
Let h = (𝒩g−𝒩G/w_0)/q, g_τ = g+τh and ψ(σ_0+τ) = log‖T_{σ_0+τ}g_τ‖−log‖g_τ‖_q. Then ψ ≤ m by Lemma 1, with equality for τ = 0. Note ⟨G,h⟩ = (⟨G,𝒩g⟩−⟨g,𝒩G⟩)/q = 0. Put
   Z = T(𝒩g−h)/Λ ∈ 𝒦.
Since T_σ' = −(𝒩_vT_σ+T_σ𝒩), the first two τ-derivatives of T_{σ_0+τ}g_τ at 0, divided by Λ, are
   a_1 = −𝒩_vv−Z,  a_2 = 𝒩_v²v+2𝒩_vT𝒩g/Λ+T𝒩²g/Λ−2𝒩_vTh/Λ−2T𝒩h/Λ = 𝒩_v²v+2𝒩_vZ+T(𝒩²g−2𝒩h)/Λ.
Hence (log‖T_{σ_0+τ}g_τ‖)'' = ‖a_1‖²+⟨a_2,v⟩−2⟨a_1,v⟩²
   = ‖𝒩_vv+Z‖²+‖𝒩_vv‖²+2⟨Z,𝒩_vv⟩+⟨𝒩²g−2𝒩h,G⟩−2⟨𝒩_vv+Z,v⟩²
   = 2‖𝒩_vv+Z‖²−2⟨𝒩_vv+Z,v⟩²−‖Z‖²+⟨𝒩g,𝒩G⟩−2⟨h,𝒩G⟩ ≥ −‖Z‖²+⟨𝒩g,𝒩G⟩−2⟨h,𝒩G⟩,
by the Cauchy–Schwarz inequality. (log‖g_τ‖_q)'' at 0 is (q−1)E w_0h²−q⟨G,h⟩² = (q−1)E w_0h². With (1.1) for u = 𝒩g−h:
   ψ''(σ_0) ≥ E[ −w_0(𝒩g−h)²+𝒩g𝒩G−2h𝒩G−(q−1)w_0h² ] = E[ −w_0(𝒩g)²+𝒩g𝒩G+2h(w_0𝒩g−𝒩G)−q w_0h² ].
Insert h = (w_0𝒩g−𝒩G)/(q w_0): the last two terms give (w_0𝒩g−𝒩G)²/(q w_0), and the sum is (1/q)𝒮(g). ∎

## 2. The four-point inequality

**Lemma 3.** For every flip generator 𝒩, q > 2 and g > 0 on X: 𝒮(g) ≥ 0.
*Proof.* 𝒮(g) = Σ_{B,B'}c_Bc_{B'}E t_{B,B'}, t_{B,B'} = J_BG·J_{B'}G/w_0+((q−2)/2)(J_Bg·J_{B'}G+J_{B'}g·J_BG)−(q−1)w_0J_Bg·J_{B'}g. We show E t_{B,B'} ≥ 0 for each pair.
Put m = q−1 > 1, α(ρ) = ρ−ρ^m, β(ρ) = m+1−mρ−ρ^m. At a point x with ρ = g(x^B)/g(x), ρ' = g(x^{B'})/g(x) we have J_Bg = g(1−ρ)/2, J_BG = G(1−ρ^m)/2, gG = g^q, and with u = 1−ρ, k = 1−ρ^m (u', k' for ρ')
   4t_{B,B'} = g^q[kk'+((m−1)/2)(uk'+u'k)−m uu'] = (g^q/2)[α(ρ)β(ρ')+α(ρ')β(ρ)],
because k−u = α, k+mu = β and kk'+((m−1)/2)(uk'+u'k)−muu' = ½[(k−u)(k'+mu')+(k'−u')(k+mu)].
*B = B'.* α and β are both positive on (0,1) and both negative on (1,∞); so t_{B,B} ≥ 0.
*B ≠ B'.* The group {1,s_B,s_{B'},s_Bs_{B'}} has four elements and acts freely. It is enough to sum over one orbit. Let a, b, c, d be the values of g at x, x^B, x^{B'}, (x^B)^{B'}, P = b/a, Q = c/a, κ = ad/(bc); so d/c = κP, d/b = κQ. Since a^qα(b/a) = a^{q−1}b−ab^{q−1} = −b^qα(a/b), grouping by edges gives
   (8/a^q)Σt = α(P)[β(Q)−β(κQ)]+α(Q)[β(P)−β(κP)]−Q^qα(κP)[β(1/(κQ))−β(1/Q)]−P^qα(κQ)[β(1/(κP))−β(1/P)].
Here β(Q)−β(κQ) = m(κ−1)Q+(κ^m−1)Q^m and Q^{m+1}[β(1/(κQ))−β(1/Q)] = m(1−κ^{−1})Q^m+(1−κ^{−m})Q. So the right side is bilinear in (P,P^m) and (Q,Q^m); collecting terms,
   (4/a^q)Σt = c_1PQ+c_2(PQ^m+P^mQ)+c_3P^mQ^m,
   c_1 = (m−1)κ−m+κ^{1−m},  c_2 = κ^m−1−m(κ−1),  c_3 = (m−1)κ^m−mκ^{m−1}+1.
c_1, c_2, c_3 vanish at κ = 1; c_1' = (m−1)(1−κ^{−m}), c_2' = m(κ^{m−1}−1), c_3' = m(m−1)κ^{m−2}(κ−1) are negative for κ < 1 and positive for κ > 1. So c_j ≥ 0. ∎
(For product functions g(x) = Πg_i(x_i) and two different single coordinates B, B' there is equality.) [issue 5]

**Lemma 4.** Let m be continuous on an interval and suppose that for every interior point σ_0 there is a C² function ψ ≤ m near σ_0 with ψ(σ_0) = m(σ_0), ψ''(σ_0) ≥ 0. Then m is convex.
*Proof.* Otherwise there are an affine function L and ε > 0 such that m−L+ε(σ−σ_1)² has a local maximum at an interior point σ_0. Then ψ−L+ε(σ−σ_1)² has a local maximum at σ_0, so ψ''(σ_0) ≤ −2ε. ∎

## 3. Theorem A (positive case, unconditional)

**Theorem A.** Let 𝖡 ≠ 0 be a positive semidefinite operator on L²(X) with non-negative kernel, 𝒩 a flip generator, R_t = e^{−t𝒩}, r > 1. Then t ↦ log Θ_r(R_t𝖡R_t) is convex on [0,∞).
In particular, for every weight F ≥ 0, F ≠ 0, on {−1,1}^n and every q > 2 the function
   **t ↦ log ‖R_t : L^q(μ) → L²(F dμ)‖ is convex on [0,∞).**
*Proof.* First let 𝒩 be irreducible and t > 0. Then S = R_t𝖡R_t has a strictly positive kernel. Let g be a maximizer as in Lemma 1, w = Θ|g|^{q−2}; w(x) > 0 since M_w ≥ S. A = M_w−S ≥ 0 has negative off-diagonal entries. If Au = 0, u ≠ 0, then ⟨A|u|,|u|⟩ ≤ ⟨Au,u⟩ = 0, so A|u| = 0, w|u| = S|u| > 0, and equality in the last inequality forces u to have constant sign. So ker A is spanned by one positive function; all components of g are multiples of it, and the maximum is attained by a scalar g > 0. By Lemma 2 (𝒦 = L²(X), T_0 = 𝖡^{1/2}, 𝒩_v = 0), Lemma 3 and Lemma 4 the function is convex on (0,∞), and on [0,∞) by continuity. For general 𝒩 take 𝒩+εN, ε → 0.
For 𝖡 = M_F: E F(R_tg)² = ⟨R_tM_FR_tg,g⟩, and for irreducible 𝒩 the maximum over vector valued g is attained by a scalar g, so Θ_r(R_tM_FR_t) = ‖R_t‖²_{L^q(μ)→L²(F)}; again ε → 0. ∎

---------------------------------------------------------------------------------------------------
## 4. Theorem B (tail functions, conditional)

Let f : X → ℝ, f ≠ 0, p > 2, λ ≥ 1, T_σ = P_σM_fP_{λσ}, S_σ = T_σ*T_σ = P_{λσ}M_fP_{2σ}M_fP_{λσ}.
**(POS_λ) for f:** for every σ > 0 the maximum in Lemma 1 for S_σ is attained by a scalar g > 0.

**Theorem B.** Let f ∈ T_d satisfy (POS_λ). With R = |f|^{p/2}sgn f,
   E R NR+λE|f|^{(p+2)/2}N|f|^{(p−2)/2} ≥ d E|f|^p,
and therefore  E R NR ≥ (d/(1+λ))E|f|^p,  **E|f|^{p−2}fNf ≥ (4(p−1)/(p²(1+λ)))·d·E|f|^p.**
*Proof.* m(σ) = ½log Θ_{p/2}(S_σ) is finite and continuous on [0,∞), and convex by Lemmas 2, 3, 4.
(i) m(0) = ½log‖f²‖_{p/2} = log‖f‖_p.
(ii) m(σ) ≤ log‖f‖_∞−dσ. Take the constant weight w = ‖T_σ‖²_{2→2}; so m(σ) ≤ log‖T_σ‖_{2→2} ≤ log‖P_σM_fP_σ‖_{2→2}, since P_{(λ−1)σ} is a contraction. For complex ζ let P_ζw_S = ζ^{|S|}w_S. F(ζ) = P_ζM_fP_ζ is a polynomial with ⟨F(ζ)w_A,w_B⟩ = f̂(A△B)ζ^{|A|+|B|}, which vanishes unless |A|+|B| ≥ |A△B| ≥ d; so ζ^{−d}F(ζ) is a polynomial, and for |ζ| = 1 its norm is ≤ ‖f‖_∞ because P_ζ is unitary. The maximum principle gives ‖P_σM_fP_σ‖ ≤ e^{−dσ}‖f‖_∞.
(iii) Let g = |f|^{(p−2)/2}. By Lemma 1 m(σ) ≥ ψ_0(σ) := log‖T_σg‖_2−log‖g‖_q. As fg = R, E|g|^q = E|f|^p: ψ_0(0) = ½log E|f|^p−(1/q)log E|f|^p = log‖f‖_p = m(0), and
   ψ_0'(0) = −[⟨NR,R⟩+λ⟨f²g,Ng⟩]/E R², f²g = |f|^{(p+2)/2}.
By convexity, (i) and (ii): ψ_0'(0) ≤ m'(0+) ≤ lim_{σ→∞}(m(σ)−m(0))/σ ≤ −d. This is the first claim.
Second claim: ⟨Nu,v⟩ = ¼EΣ_i(u−u^i)(v−v^i), and for x, y ≥ 0, 0 < s < 1: (x^{1+s}−y^{1+s})(x^{1−s}−y^{1−s}) = x²+y²−xy[(x/y)^s+(y/x)^s] ≤ (x−y)²; with x = |R(x)|, y = |R(x^i)|, s = 2/p this gives E|f|^{(p+2)/2}N|f|^{(p−2)/2} ≤ E|R|N|R| ≤ E R NR. The last claim is the two-point inequality (a−b)(|a|^{p−2}a−|b|^{p−2}b) ≥ (4(p−1)/p²)(|a|^{p/2}sgn a−|b|^{p/2}sgn b)². ∎
*Remarks.* 1. On the right factor any flip generator 𝒩 ≥ N (as quadratic forms on L²) may be used instead of λN; then λ⟨f²g,Ng⟩ is replaced by ⟨f²g,𝒩g⟩. On the left any self-adjoint 𝒩_v ≥ N that commutes with N is allowed; then ⟨NR,R⟩ is replaced by ⟨𝒩_vR,R⟩. (Lemma 2 alone needs no condition on 𝒩_v.) [issue 6]
2. If (POS_λ) holds for all f with a constant λ = λ(p) (or with a generator 𝒩 whose energy is ≤ C(p) times that of N), Theorem B is the heat smoothing conjecture for real functions and this p. Complex f: the same proof, with R = |f|^{p/2−1}f.
3. If all entries of S_σ are ≥ 0 for σ > 0 (and S_σ is irreducible), (POS_λ) holds as in the proof of Theorem A.

## 5. Proposition C (the hypothesis cannot be dropped for general operators)

**Proposition C.** Let q > 2. There are n, a function φ on X and a unit vector e such that for T_0 = |e⟩⟨φ|, 𝒩_v = 0, 𝒩 = N the function m of Lemma 2 is not convex.
*Proof.* S_σ = |P_σφ⟩⟨P_σφ|. For S = |φ⟩⟨φ| we have S ≤ M_w iff E φ²/w ≤ 1, and Hölder's inequality gives Θ_r(S) = ‖φ‖_{q'}², q' = q/(q−1) ∈ (1,2) (note q'/(2−q') = r). So m(σ) = log‖P_σφ‖_{q'}. If m were convex for every φ, then for φ ∈ T_D, since ‖P_σφ‖_{q'} ≤ ‖P_σφ‖_2 ≤ e^{−Dσ}‖φ‖_2, m'(0) ≤ −D, that is E|φ|^{q'−2}φNφ ≥ D E|φ|^{q'}, hence ‖Nφ‖_{q'} ≥ D‖φ‖_{q'} on T_D. This contradicts the theorem of Heilman and Ivanisvili [HI26, HI26b] for the exponent q' < 2. ∎
So for sign changing maximizers the special form T_0 = M_f (or the generators) must be used. For p > 2 the maximizing g is positive at σ = 0 (g = |f|^{(p−2)/2}); this is where p > 2 and p < 2 differ in this approach.

## 6. On (POS_λ) (numerical; not used above)

- λ = 1: false in general. For f = w_{\{1,…,n\}} one has S_σ = e^{−2nσ}·1 (all g with |g| = 1 are maximizers); near such f the maximizer has rank 2 or changes sign (about 5% of random f, n ≤ 4). m'' was nevertheless ≥ 0 in all tests (n ≤ 4).
- Fixed λ > 1: true in all tests for n ≤ 8 and λ ≥ 1.3 (about 2500 functions). False for large n: in the limit n → ∞ (symmetric functions, f = Hermite polynomial H_m) the maximizer changes sign for λ = 2 from m = 4 on, λ = 3 from m ≈ 10, λ = 4 from m ≈ 20.
- With additional long jumps, 𝒩 = λN+AΣ_jw_j(1−P_{u_j})/u_j, u_j = 2^{−j}, Σw_j < ∞ (energy ≤ C·energy of N): positive in all tests (H_m, m ≤ 24; λ = 3, A = 10, w_j = (2+j)^{−2}).
- At a maximizer g = |g|e with values in a Hilbert space the bound of Lemma 2 holds with 𝒮 replaced by a sum over 2-faces in which only the inner products of g at distance 2 enter (remark of Line W, notes_W W47); it can be negative, while m'' was positive in all examples.

## 7. Claim ledger
Lemma 1–4, Theorem A, Theorem B (under (POS_λ)): [proved]. Proposition C: [proved], conditional on the quoted theorem. Section 6: [numerical].
Checks: closed formula of Lemma 3 against direct evaluation, 2·10^5 random cases, relative error 10^{−16} (code_V/chk4.py); convexity in Theorem A and m'' ≥ (1/q)𝒮(g) against finite differences, n = 2, 3, 5, 6, about 6000 cases, no violation (code_V/weight.py); the exact formula of the proof of Lemma 2 for general g against finite differences (code_V/decomp.py).

## 8. Hardest steps for an auditor
1. The signs in a_2 and in the identity 2‖𝒩_vv+Z‖²−2⟨…⟩²−‖Z‖²+… in Lemma 2, and the use of T*v = ΛG for ⟨T(…),v⟩.
2. The passage from (1.1) (global optimality, all u of both signs) — this needs the maximum over vector valued g in Lemma 1, not only over scalar g.
3. The bilinear identity and c_1, c_2, c_3 in Lemma 3.
4. Theorem A: the maximizer is scalar and positive (Perron–Frobenius for M_w−S).
