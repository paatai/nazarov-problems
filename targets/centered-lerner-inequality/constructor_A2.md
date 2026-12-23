Curated by Paata Ivanisvili

# N023, second question: critical exponents of the centered maximal function for general convex bodies (constructor A, part 2)

Problem id: N023 (complement to `constructor_A.md`, md5 e2deacdf0179d8086d08aee151eef621). Started 19:50 PT, completed 21:13 PT, Monday 21 December 2026 (America/Los_Angeles).

**Question.** For a general body K the critical exponent can be larger than n/(n−2) (Zbarsky). Is there, for every body K, an exponent p_0(K) such that Lerner's inequality holds for p < p_0(K) and M_0 has nonzero fixed points in L^p for p > p_0(K)?

**Status: PROVED: the answer is NO in general.** For the cylinder K = B^{n−1} × [−1,1] ⊂ ℝⁿ, n ≥ 20000 (n large; the number is not optimized), there is an interval of exponents p for which M_0 has no nonzero fixed point in L^p(ℝⁿ) and nevertheless Lerner's inequality fails (Theorem 4).
    10|What is true for every K ⊂ ℝⁿ, n ≥ 3: the set of p for which Lerner's inequality holds is an interval (1,p_0) or (1,p_0], the set of p for which there are nonzero fixed points is an upper interval with left end q_0 (Theorem 1), and

    1 + (2/n)·q_0(K) ≤ p_0(K) ≤ q_0(K),      q_0(K) = n/α(K) ≥ n/(n−2),

where α(K) ≤ n−2 is the exponent of decay of the smallest fixed point above 1_K (Theorem 3). For balls these are equalities. Hence p_0(K) > n/(n−2) if and only if q_0(K) > n/(n−2), and for the bodies of Zbarsky's theorem (generic K, for example the cube and the cross-polytope) Lerner's inequality holds up to and beyond p = n/(n−2).
p_0 is determined by indicator functions (Proposition 2).
Not claimed: anything about p_0 < q_0 for small n (n = 3 is open), the value of p_0(K) for a K with q_0(K) > n/(n−2), or whether p_0 = q_0 for the cube.

Everything below uses only `constructor_A.md` (quoted as [A]) and classical facts that are stated where they are used.

---

## 1. Claims (exact statements)

**Setting.** As in [A]: a *body* K ⊂ ℝⁿ is compact, convex, K = −K, with nonempty interior; A_r f(x) = |rK|^{-1}∫_{x+rK}f; M_0 = M_0^{(K)} = sup_{r>0}A_r. *Lerner's inequality holds for (p,K)* if there is A > 1 with ‖M_0 f‖_p ≥ A‖f‖_p for all 0 ≤ f ∈ L^p(ℝⁿ).
    20|A *nonzero fixed point in L^p* is a function 0 ≤ f ∈ L^p(ℝⁿ), f ≠ 0, with M_0 f = f a.e. Put

    P(K) = {p ∈ (1,∞) : Lerner's inequality holds for (p,K)},      p_0(K) = sup P(K),
    Q(K) = {p ∈ (1,∞) : M_0 has a nonzero fixed point in L^p(ℝⁿ)},   q_0(K) = inf Q(K)   (inf ∅ = ∞).

> **Theorem 1.** Let K ⊂ ℝⁿ be a body.
> (a) If p ∈ P(K) and 1 < p' < p, then p' ∈ P(K); if the constant for p is A, then A^{p/p'} is a constant for p'.
> (b) v_K := sup_{N≥1} M_0^N 1_K is a fixed point of M_0, 0 < v_K ≤ 1, and p ∈ Q(K) if and only if v_K ∈ L^p(ℝⁿ). If p ∈ Q(K) and p' > p, then p' ∈ Q(K).
> (c) p_0(K) ≤ q_0(K). If n ≥ 3, then n/(n−2) ≤ p_0(K) ≤ q_0(K); for balls both are equal to n/(n−2). If n ≤ 2, then p_0(K) = q_0(K) = ∞.
    30|
So the question above asks whether p_0(K) = q_0(K) for every K.

> **Proposition 2 (indicator functions decide).** For 1 < p < ∞ and N ≥ 1 let R_N(p) = inf{‖M_0^N 1_E‖_p^p/|E| : E ⊂ ℝⁿ measurable, 0 < |E| < ∞}. Then p_0(K) = sup{p > 1 : lim_{N→∞}R_N(p) = ∞} (= 1 if there is no such p).

> **Theorem 3.** Let n ≥ 3, let K ⊂ ℝⁿ be a body and a_K(R) = inf_{x∈RK}v_K(x), R > 0.
> (a) The limit α(K) = lim_{R→∞} −log a_K(R)/log R exists and 0 ≤ α(K) ≤ n − 2. For balls α(K) = n − 2.
> (b) q_0(K) = n/α(K) and p_0(K) ≥ 1 + 2/α(K) = 1 + (2/n)q_0(K) (with n/0 = 2/0 = ∞). More precisely, for every ε > 0 there is C = C(K,ε) with C^{−1}|x|^{−α(K)−ε} ≤ v_K(x) ≤ C|x|^{−α(K)+ε} for |x| ≥ 1, x ∉ K.
> (c) The following are equivalent: (1) Lerner's inequality holds for (n/(n−2),K); (2) p_0(K) > n/(n−2); (3) q_0(K) > n/(n−2); (4) α(K) < n − 2;
> (5) for a linear image K' of K in isotropic position (∫_{K'}x_ix_jdx = cδ_{ij}) and h(x) = |x|^{2−n} there are x ≠ 0 and r > 0 with A_r^{(K')}h(x) > h(x).
>
> Condition (5) holds for generic K (Zbarsky), for example for the cube and the cross-polytope in ℝⁿ, n ≥ 3; for these bodies Lerner's inequality holds for all 1 < p < 1 + 2/α(K), and 1 + 2/α(K) > n/(n−2).

> **Theorem 4.** Let n ≥ 20000 and K = B^{n−1} × [−1,1] = {(y,t) ∈ ℝ^{n−1}×ℝ : |y| ≤ 1, |t| ≤ 1}. Then
>
>     p_0(K) ≤ (n−1)/(n−3) < q_0(K).
>
> (More precisely n−3 ≤ α(K) ≤ n−2−δ_n with (n−1)δ_n > 2, and 1 + 2/α(K) ≤ p_0(K) ≤ 1 + 2/(n−3), q_0(K) = n/α(K).) So for every p with (n−1)/(n−3) ≤ p < q_0(K) the operator M_0 has no nonzero fixed point in L^p(ℝⁿ), and Lerner's inequality fails for (p,K). Hence there is no exponent p_0 such that Lerner's inequality holds for p < p_0 and M_0 has nonzero fixed points in L^p for p > p_0.

The upper bound in Theorem 4 is a special case of the following.

    50|> **Proposition 5 (products).** Let K_1 ⊂ ℝ^d and K_2 ⊂ ℝ^m be bodies, K = K_1 × K_2 ⊂ ℝ^{d+m}, 1 < p < ∞. If Lerner's inequality fails for (p,K_1), then it fails for (p,K). Hence p_0(K_1×K_2) ≤ min(p_0(K_1), p_0(K_2)). If d ≥ 3, then Lerner's inequality fails for (p, B^d × K_2) for all p ≥ d/(d−2).

## 2. Claim ledger

| claim | status |
|---|---|
| Theorem 1 | [proved], Section 4 |
| Proposition 2 | [proved], Section 5 |
| Theorem 3 | [proved], Section 6 (for the cube and the cross-polytope (5) is checked in 6.10; for generic K it is cited from Zbarsky) |
| Proposition 5 | [proved], Section 7 |
| Theorem 4 | [proved], Sections 7 and 8 |
| p_0 < q_0 for the cylinder B^{n−1}×[−1,1] already for n ≥ 13 | [numerical], Section 9; not used |

    60|## 3. Facts used from [A]

(A1) [A, 3.1–3.4]: M_0^N f is measurable, for N ≥ 1 lower semicontinuous; M_0^N is monotone, positively homogeneous, sublinear; M_0 h ≥ h a.e.; covariance: M_0^{(K)}(f∘Φ) = (M_0^{(LK)}f)∘Φ for Φ(x) = Lx + b, and M_0^{(ρK)} = M_0^{(K)}. In particular P(K), Q(K) are the same for K and for all its linear images, and M_0 commutes with translations and dilations.
(A2) [A, 3.5]: ‖M_0 f‖_p ≤ B_{n,p}‖f‖_p, 1 < p < ∞.
(A3) [A, Lemma 4.1]: if for some N ≥ 1 ‖M_0^N f‖_p ≥ 2‖f‖_p for all 0 ≤ f ∈ L^p, then Lerner's inequality holds for (p,K).
(A4) [A, Lemma 4.2]: if |{M_0^N 1_E ≥ a}| ≥ b|E| for all E with 0 < |E| < ∞, then ‖M_0^N f‖_p^p ≥ a^p b‖f‖_p^p for all 0 ≤ f ∈ L^p, 0 < p < ∞.
(A5) [A, Lemma 5.1]: for M > 1 and 0 < |E| < ∞ there are disjoint B_i = x_i + ρ_iK with |E∩B_i| = |B_i|/M and Σ|B_i| ≥ 5^{−n}M|E|.
(A6) [A, Lemmas 6.1, 6.2]: every body has a linear image in normal position, n^{−1/2}B ⊂ K ⊂ n^{1/2}B; for such K the convolution powers k^{(j)} of k = |K|^{−1}1_K satisfy k^{(j)} ≤ C_1j^{−n/2} everywhere and k^{(j)}(z) ≥ c_1j^{−n/2} for |z| ≤ c_2j^{1/2}, with constants depending only on n.
(A7) [A, Lemma 7.1]: if V_N = Σ_{j=0}^N A_s^j1_{E'}, 0 < |E'| < ∞, and V_N ≤ D < ∞ a.e. on E', then M_0^N1_{E'} ≥ V_N/D a.e.
    70|(A8) [A, Proposition 7.2]: let n ≥ 3; if E' ⊂ x + ρK, |E'| = m|ρK| > 0, then M_0^N1_{E'} ≥ c_*m^{(n−2)/n} a.e. on x + ρK for N = 2⌈C_*m^{−2/n}⌉; c_*, C_* depend only on n. As the iterates increase a.e., the same holds for all larger N.
(A9) [A, Theorem 2 and Section 9]: n ≥ 3: (1,n/(n−2)) ⊂ P(K); for balls Lerner's inequality fails for p ≥ n/(n−2). n ≤ 2: P(K) = (1,∞).

## 4. Proof of Theorem 1

(a) Let 0 ≤ f ∈ L^{p'}(ℝⁿ), θ = p'/p ∈ (0,1), g = f^θ. Then g ∈ L^p and ‖g‖_p^p = ‖f‖_{p'}^{p'}. By Jensen's inequality A_r(f^θ) ≤ (A_r f)^θ for all r, so M_0 g ≤ (M_0 f)^θ. Hence
A^p‖f‖_{p'}^{p'} = A^p‖g‖_p^p ≤ ‖M_0 g‖_p^p ≤ ∫(M_0 f)^{θp} = ‖M_0 f‖_{p'}^{p'}.

(b) Let v_N = M_0^N1_K, N ≥ 1. v_1 ≥ 1_K a.e., so v_2 = M_0v_1 ≥ M_01_K = v_1 everywhere, and by induction v_{N+1} ≥ v_N everywhere for N ≥ 1. So v := v_K = lim v_N is lower semicontinuous, 0 ≤ v ≤ 1, v = 1 a.e. on K, and by monotone convergence

    (4.1)   A_r v = lim_N A_r v_N ≤ lim_N v_{N+1} = v   everywhere, for all r > 0.

    80|So M_0 v ≤ v everywhere, and M_0 v ≥ v a.e.; v is a fixed point. For every x, v(x) ≥ A_r v(x) > 0 if r is large. If v ∈ L^p, then p ∈ Q(K).
Conversely let 0 ≤ f ∈ L^p, f ≠ 0, M_0 f = f a.e. The function M_0 f is lower semicontinuous and positive everywhere, so it has a positive minimum c on K, and f ≥ c1_K a.e. Hence f = M_0^N f ≥ c v_N a.e. for all N (note that M_0^N f = f a.e. by induction), so f ≥ cv a.e. and v ∈ L^p.
Since 0 ≤ v ≤ 1, v ∈ L^p implies v ∈ L^{p'} for p' > p.

(c) If p ∈ Q(K), then a nonzero fixed point in L^p shows p ∉ P(K), and by (a) P(K) ⊂ (1,p); so p_0(K) ≤ p. Taking the infimum, p_0(K) ≤ q_0(K). The remaining statements follow from (A9) and from Korry's example min(1,|x|^{2−n}) ∈ L^p, p > n/(n−2), for balls. ∎

## 5. Proof of Proposition 2

If p ∈ P(K) with constant A, then ‖M_0^N1_E‖_p^p ≥ A^{Np}|E|, so R_N(p) → ∞. So p_0(K) ≤ sup{…}.

Conversely let lim_N R_N(p) = ∞ and 1 < p' < p. We show p' ∈ P(K). Fix p' < p'' < p. For every E with 0 < |E| < ∞, since M_0^N1_E ≤ 1,

    90|    R_N(p)|E| ≤ ∫_0^1 pt^{p−1}|{M_0^N1_E > t}|dt ≤ sup_{0<t<1}t^{p''}|{M_0^N1_E > t}|·p/(p−p''),

so with C_N := R_N(p)(p−p'')/(2p) → ∞ there is t = t_E ∈ (0,1) with |{M_0^N1_E > t}| ≥ C_Nt^{−p''}|E|.
Let 0 ≤ f ∈ L^{p'}, u = M_0^N f, F(s) = |{f > s}| < ∞, H(s) = |{u > s}|. For i ∈ ℤ with F(2^i) > 0 apply this to E = {f > 2^i}, call the number t_i, and let l(i) ≥ 0 be the integer with 2^{−l(i)−1} < t_i ≤ 2^{−l(i)}. As u ≥ 2^iM_0^N1_E, we get with k(i) = i − l(i) − 1

    H(2^{k(i)}) ≥ H(2^it_i) ≥ C_Nt_i^{−p''}F(2^i) ≥ C_N2^{l(i)p''}F(2^i),
    2^{k(i)p'}H(2^{k(i)}) ≥ 2^{−p'}C_N2^{l(i)(p''−p')}·2^{ip'}F(2^i).

For given k and l there is at most one i with k(i) = k, l(i) = l. Summing over i,

    Σ_i2^{ip'}F(2^i) ≤ (2^{p'}/C_N)Σ_k2^{kp'}H(2^k)·Σ_{l≥0}2^{−l(p''−p')}.
   100|
Since F and H are nonincreasing, ‖f‖_{p'}^{p'} = p'∫_0^∞s^{p'−1}F(s)ds ≤ 2^{p'}Σ_i2^{ip'}F(2^i) and Σ_k2^{kp'}H(2^k) ≤ C(p')‖u‖_{p'}^{p'}. So ‖f‖_{p'}^{p'} ≤ (C(p',p'')/C_N)‖M_0^N f‖_{p'}^{p'}, and for N large ‖M_0^N f‖_{p'} ≥ 2‖f‖_{p'} for all 0 ≤ f ∈ L^{p'}. By (A3) p' ∈ P(K). ∎

## 6. Proof of Theorem 3

Let n ≥ 3, p_1 = n/(n−2), v = v_K, a = a_K.

**6.1. Properties of a; part (a).** (i) a is nonincreasing and 0 < a ≤ 1 (v is lower semicontinuous and positive). (ii) *a(RR') ≥ a(R)a(R') for all R, R' > 0*: v ≥ a(R)1_{RK}, so by (4.1) v ≥ M_0^Nv ≥ a(R)M_0^N1_{RK} = a(R)v_N(·/R) everywhere (N ≥ 1); let N → ∞ and take x ∈ RR'K.
(iii) If 0 ≤ w is a function with A_rw ≤ w everywhere for all r > 0, and w ≥ b a.e. on RK, then w(x) ≥ b for every x in the interior of RK (use small r).
(iv) *Lower bound:* by (A8) with E' = K ⊂ RK, v ≥ c_*R^{−(n−2)} a.e. on RK, R ≥ 1; by (iii), a(R) ≥ c_*(2R)^{−(n−2)} for R ≥ 1.
(v) *Averages:* for x ∈ RK, RK ⊂ x + 2RK, so |RK|^{−1}∫_{RK}v ≤ 2ⁿA_{2R}v(x) ≤ 2ⁿv(x). Hence |RK|^{−1}∫_{RK}v ≤ 2ⁿa(R).

By (ii) the function φ(τ) = −log a(e^τ) ≥ 0, τ ≥ 0, is subadditive, and it is nondecreasing. By Fekete's lemma φ(τ)/τ → α(K) := inf_{τ>0}φ(τ)/τ. By (iv) 0 ≤ α(K) ≤ n − 2. Moreover

    (6.1)   a(R) ≤ R^{−α(K)} for R > 1;    for every α' > α(K) there is c = c(K,α') > 0 with a(R) ≥ cR^{−α'} for R ≥ 1.

For the unit ball v ≤ min(1,|x|^{2−n}), because this function u satisfies u ≥ 1_B and M_0u ≤ u (superharmonicity); so a(R) ≤ R^{2−n} and α(B) ≥ n − 2. This proves (a).

**6.2. The bound for q_0 in (b).** Let α' > α(K). For ‖x‖_K ≥ 1, v(x) ≥ a(‖x‖_K) ≥ c‖x‖_K^{−α'}. So v ∉ L^p if α'p ≤ n, and by Theorem 1(b) q_0(K) ≥ n/α'. Let α' → α(K).

**6.3. An exponential bound.** Let K be in normal position. There are C_3, c_3 > 0 depending only on n with

    (6.2)   k^{(j)}(z) ≤ C_3j^{−n/2}exp(−c_3|z|/j^{1/2})   for all z ∈ ℝⁿ, j ≥ 1.

*Proof.* Recall from the proof of [A, Lemma 6.2]: f = k^{(j)}, F = f(0) = max f, S = {f ≥ F/e} is a body, F|S| ≤ e, S ⊃ c_2j^{1/2}B, F/e ≥ c_1j^{−n/2}, F ≤ C_1j^{−n/2}, and f(z) ≤ Fe^{−‖z‖_S} for z ∉ S. Hence f(z) ≤ Fe^{1−‖z‖_S} for all z. Moreover |S| ≤ e/F ≤ c_1^{−1}j^{n/2}. If x ∈ S, then S contains the convex hull of x and
{z ⊥ x : |z| ≤ c_2j^{1/2}}, a cone of volume n^{−1}ω_{n−1}(c_2j^{1/2})^{n−1}|x|. So |x| ≤ j^{1/2}/c_3 with c_3 = c_3(n) > 0, that is S ⊂ c_3^{−1}j^{1/2}B and ‖z‖_S ≥ c_3|z|/j^{1/2}. ∎

**6.4. Main lemma.** *Let α' > α(K) and α'/(2+α') < γ < α'/2. There are c_♯ > 0 and, for every m ∈ (0,1], an integer N(m) such that for every measurable E ⊂ K with |E| = m|K|*

    M_0^{N(m)}1_E ≥ c_♯m^γ   a.e. on K.

*Proof.* The hypotheses and the claim do not change if K is replaced by a linear image (v_{LK}(Lx) = v_K(x)); so let K be in normal position. C, c > 0 denote constants that may depend on K, α', γ, but not on m and E. For E ⊂ K, |E| = m|K|, put

    dens(x,ρ) = |E ∩ (x+ρK)|/|ρK|,    Z = Z(E) = sup{ρ²dens(x,ρ) : x ∈ ℝⁿ, ρ > 0},    L(m) = 1 + log(1/m).

*Step 0: 2^{2−n}m ≤ Z ≤ m^{2/n}.* For x ∈ K, K ⊂ x + 2K, so dens(x,2) = 2^{−n}m. And dens(x,ρ) ≤ min(1,mρ^{−n}), so ρ²dens(x,ρ) ≤ m^{2/n} (distinguish ρ ≤ m^{1/n} and ρ > m^{1/n}).

*Step 1 (all targets at once, one fixed step). With N_0(m) = 2⌈C_*/m⌉: M_0^{N_0(m)}1_E ≥ cm/(Z·L(m)) a.e. on K.*
Let s = m^{1/2} ≤ 1, T = A_s, V_N = Σ_{j=0}^NT^j1_E, N = N_0(m) = 2J, J = ⌈C_*s^{−2}⌉. For j ≥ 1, T^j1_E(x) = ∫_Es^{−n}k^{(j)}((x−z)/s)dz. Split E according to i ≤ |x−z|/(sj^{1/2}) < i+1, i = 0, 1, …; since B ⊂ n^{1/2}K, the i-th part is contained in x + ρ_iK, ρ_i = (i+1)sj^{1/2}n^{1/2}, and
|E ∩ (x+ρ_iK)| ≤ Zρ_i^{−2}|ρ_iK| = Z|K|ρ_i^{n−2}. By (6.2)

    T^j1_E(x) ≤ C(sj^{1/2})^{−n}Σ_{i≥0}e^{−c_3i}Zρ_i^{n−2} ≤ CZ(sj^{1/2})^{−2}Σ_{i≥0}(i+1)^{n−2}e^{−c_3i} ≤ CZ/(mj).

Hence V_N ≤ 1 + C(Z/m)(1 + log N) ≤ D := C(Z/m)L(m) everywhere (recall Z/m ≥ 2^{2−n}). On the other hand, as in the proof of [A, Proposition 7.2] (only s ≤ 1 and the normal position of K are used there), for y, z ∈ K and J ≤ j ≤ 2J one has s^{−n}k^{(j)}((y−z)/s) ≥ c, so V_N(y) ≥ cJ|E| ≥ cm^{−1}m|K| ≥ c for y ∈ K. By (A7) M_0^N1_E ≥ V_N/D ≥ cm/(Z L(m)) a.e. on K.

*Step 2 (one good ball). Choose x ∈ ℝⁿ, ρ > 0 with ρ²dens(x,ρ) ≥ Z/2 and let η = dens(x,ρ) ∈ (0,1]. Then ρ² ≥ Z/(2η) ≥ Z/2 and ρ ≤ 4. There are c_5 = c_5(K,α') ∈ (0,1] and an integer N_2(m), not depending on E, such that: if M_0^{N'}1_{E∩(x+ρK)} ≥ b a.e. on x + ρK for some N' ≥ 1, b > 0, then M_0^{N'+N_2(m)}1_E ≥ c_5bρ^{α'} on K.*
The first inequalities are clear (η ≤ 1). Since η ≤ mρ^{−n}, mρ^{2−n} ≥ ηρ² ≥ Z/2 ≥ 2^{1−n}m, so ρ^{n−2} ≤ 2^{n−1} and ρ ≤ 2^{(n−1)/(n−2)} ≤ 4. For N ≥ 1, M_0^{N'+N}1_E ≥ bM_0^N1_{x+ρK} = b·v_N((·−x)/ρ) everywhere. As x + ρK meets K, ‖x‖_K ≤ 1 + ρ, and for y ∈ K we get ‖(y−x)/ρ‖_K ≤ (2+ρ)/ρ ≤ 6/ρ. Moreover ρ ≥ (Z/2)^{1/2} ≥ (2^{1−n}m)^{1/2} =: ρ_m.
By (6.1) v(w) ≥ a(max(‖w‖_K,1)) ≥ 2κ(w) with κ(w) := (c/2)max(‖w‖_K,1)^{−α'}, a continuous function. The sets {w : v_N(w) > κ(w)}, N ≥ 1, are open (v_N is lower semicontinuous), increase with N and cover the compact set (6/ρ_m)K. So there is N_2(m) with v_{N_2(m)} > κ on (6/ρ_m)K, and for y ∈ K we get
v_{N_2(m)}((y−x)/ρ) ≥ (c/2)(6/ρ)^{−α'}. This proves Step 2.

*Step 3 (induction on the scale of m).* Let θ = α'/2 − γ > 0 and τ = γ(1 + 2/α') − 1 > 0. Fix η_0 ∈ (0,1] with c_52^{−α'/2}η_0^{−θ} ≥ 1. We show, with c_♯ > 0 chosen below independently of k: 

P(k): *there is N̂_k such that M_0^{N̂_k}1_E ≥ c_♯m^γ a.e. on K for all m ∈ (2^{−k},1] and all E ⊂ K with |E| = m|K|.*

P(1) holds by (A8) if c_♯ ≤ c_*2^{−(n−2)/n}. Let P(k) hold, k ≥ 1, and let m ∈ (2^{−k−1},2^{−k}], E ⊂ K, |E| = m|K|, and Z, x, ρ, η as above.

- *Z < m^{2γ/α'}.* By Step 1, a.e. on K, M_0^{N_0(m)}1_E ≥ cm^{1−2γ/α'}/L(m) = cm^{−τ}L(m)^{−1}·m^γ ≥ c_♯m^γ, if c_♯ ≤ c·inf_{0<m≤1}m^{−τ}/L(m).
- *η < 2m.* Then Z ≤ 2ηρ² ≤ 64m, and Step 1 gives M_0^{N_0(m)}1_E ≥ c/(64L(m)) ≥ c_♯m^γ, if c_♯ ≤ (c/64)inf_{0<m≤1}m^{−γ}/L(m).
- *Z ≥ m^{2γ/α'} and η ≥ η_0.* By (A8) the hypothesis of Step 2 holds with b = c_*η_0^{(n−2)/n} and N' = 2⌈C_*η_0^{−2/n}⌉. Since ρ^{α'} ≥ (Z/2)^{α'/2} ≥ 2^{−α'/2}m^γ, Step 2 gives M_0^{N'+N_2(m)}1_E ≥ c_5c_*η_0^{(n−2)/n}2^{−α'/2}m^γ ≥ c_♯m^γ on K, if c_♯ is small.
- *Z ≥ m^{2γ/α'} and 2m ≤ η < η_0.* Since η ≥ 2m > 2^{−k}, P(k) (with (A1)) gives the hypothesis of Step 2 with b = c_♯η^γ, N' = N̂_k. As ρ² ≥ Z/(2η), Step 2 gives on K

      M_0^{N̂_k+N_2(m)}1_E ≥ c_5c_♯η^γ(Z/(2η))^{α'/2} = c_♯·c_52^{−α'/2}η^{−θ}·Z^{α'/2} ≥ c_♯Z^{α'/2} ≥ c_♯m^γ.

The iterates increase a.e., N_0(m) and N_2(m) can be replaced by their values for m = 2^{−k−1} (ρ_m decreases with m), so P(k+1) holds with a finite N̂_{k+1} and the same c_♯. ∎

**6.5. The bound for p_0 in (b).** Let 1 < p < 1 + 2/α(K). Choose α' > α(K) with p < 1 + 2/α' and then γ with α'/(2+α') < γ < min(α'/2, 1/p). Let M ≥ 2 and N = N(1/M) from 6.4. By (A5), covariance and monotonicity |{M_0^N1_E ≥ c_♯M^{−γ}}| ≥ Σ|B_i| ≥ 5^{−n}M|E| for every E with 0 < |E| < ∞, so by (A4)
‖M_0^N f‖_p^p ≥ c_♯^p5^{−n}M^{1−pγ}‖f‖_p^p for all 0 ≤ f ∈ L^p. Since pγ < 1, the constant is ≥ 2^p for M large, and p ∈ P(K) by (A3). So p_0(K) ≥ 1 + 2/α(K).

**6.6. Lemma (a discrete Alexandrov–Bakelman–Pucci estimate).** *Let K be in normal position, x_0 ∈ ℝⁿ, ϱ > 0, G = {|x−x_0| < ϱ}, 0 < ς ≤ ϱ, and let F ⊂ ℝⁿ be measurable, |F| < ∞. Let W: ℝⁿ → [0,∞) be bounded and measurable, W = 0 off G, and suppose that for every x ∈ G with W(x) > 0 there is r = r(x) ∈ [ς,ϱ] with*

    (6.3)   W(x) ≤ A_rW(x) + r²A_r1_F(x).

*Then sup W ≤ C_6ϱ|F|^{1/n} with C_6 = C_6(n).*

*Proof.* Let h = sup W > 0, Ĝ = {|x−x_0| < 3n^{1/2}ϱ} (so x + rK ⊂ Ĝ for x ∈ G, r ≤ ϱ), h_1 = h/(24n^{1/2}ϱ), ϵ ∈ (0,1). For a slope p ∈ ℝⁿ, |p| < h_1, let Λ_p = sup_{y∈Ĝ}(W(y) − p·(y−x_0)) and L_p(y) = Λ_p + p·(y−x_0); so L_p ≥ W on Ĝ. Since W > 3h/4 at some point of G, Λ_p > h/2,
while W(y) − p·(y−x_0) ≤ h/8 for y ∈ Ĝ∖G. Choose x_p ∈ Ĝ with L_p(x_p) ≤ W(x_p) + min(ϵς²,h/8). Then W(x_p) − p·(x_p−x_0) > 3h/8, so x_p ∈ G and W(x_p) > 0. Let r_p = r(x_p) and e_p = r_p²(A_{r_p}1_F(x_p) + ϵ). By (6.3)

    (6.4)   A_{r_p}(L_p − W)(x_p) = L_p(x_p) − A_{r_p}W(x_p) ≤ ϵς² + r_p²A_{r_p}1_F(x_p) ≤ e_p.

*Claim: if |p|, |q| < h_1 and x_q ∈ x_p + ¼r_pK, then |q − p| ≤ Ce_p/r_p.* Let D = L_q − L_p, an affine function with gradient q − p. D(x_q) ≤ W(x_q) + ϵς² − L_p(x_q) ≤ ϵς² ≤ e_p. On Ĝ, −D = L_p − L_q ≤ L_p − W, so D^− ≤ L_p − W and by (6.4) A_{r_p}(D^−)(x_p) ≤ e_p. Let ω = (q−p)/|q−p| and h_K(ω) = max_{z∈K}ω·z ≥ n^{−1/2}, attained at −z* (z* ∈ K).
The points z ∈ ¾z* + ¼K ⊂ K satisfy ω·z ≤ −½h_K(ω), and they form a part of K of proportion 4^{−n}. Writing y = x_p + r_pz and x_q = x_p + r_pz_q, z_q ∈ ¼K, we get for these z: ω·(y−x_q) ≤ r_p(−½ + ¼)h_K(ω) ≤ −r_p/(4n^{1/2}), so D(y) ≤ e_p − |q−p|r_p/(4n^{1/2}).
Hence e_p ≥ A_{r_p}(D^−)(x_p) ≥ 4^{−n}(|q−p|r_p/(4n^{1/2}) − e_p), which proves the claim.

Apply 3.6 of [A] (Vitali) to the sets x_p + (r_p/20)K, |p| < h_1: there are countably many slopes p_i for which the sets x_{p_i} + (r_{p_i}/20)K are disjoint and such that every x_p lies in some x_{p_i} + ¼r_{p_i}K. By the claim the ball {|p| < h_1} is covered by the balls of centre p_i and radius Ce_{p_i}/r_{p_i}. Write x_i, r_i for x_{p_i}, r_{p_i}. For y ∈ x_i + (r_i/20)K,
A_{r_i}1_F(x_i) ≤ 2ⁿA_{2r_i}1_F(y) ≤ 2ⁿM_01_F(y). Therefore, by disjointness and (A2) for the exponent n ≥ 2,

    ω_nh_1ⁿ ≤ CΣ_i(e_{p_i}/r_i)ⁿ = CΣ_ir_iⁿ(A_{r_i}1_F(x_i)+ϵ)ⁿ ≤ C∫_{Ĝ}(M_01_F + ϵ)ⁿ ≤ C(|F| + ϵⁿ|Ĝ|).

Let ϵ → 0: h ≤ Cϱ|F|^{1/n}. ∎

**6.7. Lemma (upper bound for v where v does not oscillate).** *Let K be in normal position, α(K) > 0, κ = 1/(8n^{1/2}). For every C_7 ≥ 1 there is C_8 = C_8(n,C_7) such that: if R = ‖x_0‖_K ≥ 2, ϱ = κR and v ≤ C_7v(x_0) on {|x−x_0| < 2ϱ}, then v(x_0) ≤ C_8a(R/2).*

*Proof.* C, c > 0 depend on n and C_7. Let λ = v(x_0), b_0 = C_7λ, B_1 = {|x−x_0| < ϱ}, B_2 = {|x−x_0| < 2ϱ}. As |z| < 2ϱ implies ‖z‖_K ≤ n^{1/2}|z| < R/4, we have 3R/4 ≤ ‖x‖_K ≤ 5R/4 on B_2; in particular B_2 ∩ K = ∅.
*Approximation of v by walks with steps ≥ ς.* For ς > 0 let w_0 = 1_K, w_{N+1} = max(1_K, sup_{r≥ς}A_rw_N), u_ς = lim_N w_N (an increasing limit; A_rw_N(x) is continuous in (x,r), so everything is measurable). By monotone convergence

    (6.5)   u_ς = max(1_K, sup_{r≥ς}A_ru_ς)   everywhere.

By induction w_N ≤ max(1_K,v) (recall v = 1 a.e. on K and A_rv ≤ v), so u_ς ≤ v off K and a.e. on K. As ς decreases to 0, u_ς increases to a function w with A_rw ≤ w for all r > 0 and w ≥ 1_K; so v_N ≤ w for all N ≥ 1 by induction, v ≤ w, and w = v off K. Fix ς ∈ (0,ϱ] so small that u := u_ς satisfies u(x_0) ≥ ¾λ.
For x ∉ K with u(x) > 0 the supremum in (6.5) is attained at some r = r(x) ∈ [ς,∞): A_ru(x) is continuous in r, and by 6.1(v)

    (6.6)   A_ru(x) ≤ A_rv(x) ≤ |rK|^{−1}∫_{(‖x‖_K+r)K}v ≤ 2ⁿ((‖x‖_K+r)/r)ⁿa(‖x‖_K+r) → 0   (r → ∞),

because a(R') ≤ R'^{−α(K)} → 0.

Let ψ(x) = λ/2 + b_0|x−x_0|²/ϱ² and W = (u−ψ)_+ on B_2, W = 0 off B_2. On B_2∖B_1, u ≤ v ≤ b_0 ≤ ψ, so W = 0 off B_1. Also W ≤ b_0 and W(x_0) ≥ λ/4. Let c_9 = (8nC_7)^{−1/2} ≤ n^{−1/2}.

*Case 1: there is x ∈ B_1 with W(x) > 0 and r(x) > c_9ϱ.* Then λ/2 < u(x) = A_{r(x)}u(x) ≤ Ca(R/2) by (6.6), since ‖x‖_K ≤ 5R/4, r(x) > c_9κR and ‖x‖_K + r(x) ≥ R/2.

*Case 2: r = r(x) ≤ c_9ϱ for all x ∈ B_1 with W(x) > 0.* Then x + rK ⊂ B_2. Let F = {y ∈ B_2 : u(y) > λ/4}. On B_2, u − ψ ≤ W, and on B_2∖F, u − ψ ≤ −λ/4 and W = 0; so u − ψ ≤ W − (λ/4)1_{B_2∖F} on B_2. Since K is symmetric, A_r(|·−x_0|²)(x) = |x−x_0|² + r²|K|^{−1}∫_K|z|²dz ≤ |x−x_0|² + nr². Hence

    W(x) = u(x) − ψ(x) ≤ A_ru(x) − A_rψ(x) + nb_0r²/ϱ² ≤ A_rW(x) − (λ/4)(1 − A_r1_F(x)) + nb_0r²/ϱ².

If A_r1_F(x) ≤ ½, then W(x) ≤ A_rW(x) − λ/8 + nC_7λc_9² = A_rW(x). If A_r1_F(x) > ½, then W(x) ≤ A_rW(x) + 2nb_0ϱ^{−2}r²A_r1_F(x). So W/(2nb_0ϱ^{−2}) satisfies the hypotheses of 6.6 with G = B_1, and λ/4 ≤ sup W ≤ 2nb_0ϱ^{−2}·C_6ϱ|F|^{1/n}, that is |F| ≥ cϱⁿ ≥ c|2RK|.
As F ⊂ B_2 ⊂ 2RK and v ≥ u > λ/4 on F, 6.1(v) gives a(2R) ≥ 2^{−n}|2RK|^{−1}∫_{2RK}v ≥ cλ, so λ ≤ Ca(2R) ≤ Ca(R/2). ∎

**6.8. The upper bounds for v and q_0 in (b).** If α(K) = 0, then q_0(K) = ∞ by 6.2. Let α = α(K) > 0 and let K be in normal position. Put b(R) = sup_{‖x‖_K≥R}v(x); b is nonincreasing, and b(R) ≥ a(R) ≥ cR^{−(n−2)}, R ≥ 1.
*If R ≥ 2 and b(R/2) ≤ C_7b(R), then b(R) ≤ 2C_8a(R/2) with C_8 = C_8(n,2C_7).* Indeed choose x_0 with R_0 = ‖x_0‖_K ≥ R and v(x_0) ≥ ½b(R). On {|x−x_0| < 2κR_0} we have ‖x‖_K ≥ 3R_0/4 ≥ R/2, so v ≤ b(R/2) ≤ 2C_7v(x_0) there, and by 6.7 v(x_0) ≤ C_8a(R_0/2) ≤ C_8a(R/2).
Now let 0 < ε < 1, C_7 = 2^{n/ε}, k ≥ 1. If b(2^{i−1}) > C_7b(2^i) for all integers i with (1−ε)k < i ≤ k, then, as there are at least εk − 1 such i and b ≤ 1, c2^{−(n−2)k} ≤ b(2^k) ≤ C_7^{1−εk} = C_72^{−nk}, which is impossible for k ≥ k_0(K,ε). So for k ≥ k_0 there is i ∈ ((1−ε)k,k] with b(2^{i−1}) ≤ C_7b(2^i), and (if also (1−ε)k_0 ≥ 1) by (6.1)

    b(2^k) ≤ b(2^i) ≤ Ca(2^{i−1}) ≤ C2^{−α(i−1)} ≤ C2^{−α(1−ε)k}.

Hence v(x) ≤ C(K,ε)‖x‖_K^{−(1−ε)α} for ‖x‖_K ≥ 1, x ∉ K. The lower bound in (b) is (6.1). As v ≤ 1, v ∈ L^p whenever (1−ε)αp > n; so q_0(K) ≤ n/((1−ε)α) for every ε, and with 6.2 q_0(K) = n/α(K). This and 6.5 prove (b). ∎

**6.9. (1) ⟹ (4).** Suppose α(K) = n − 2; let p = p_1. By (6.1) a(R) ≤ R^{−(n−2)} for R > 1.
*|{v > λ}| ≤ C_Kλ^{−p} for 0 < λ < 1, with C_K = 2ⁿ|K|c_*^{−p}.* Let R > 2, F = {x ∈ RK : v(x) > λ}, |F| > 0. By (4.1) v ≥ M_0^Nv ≥ λM_0^N1_F, and by (A8) v ≥ λc_*(|F|/|RK|)^{1/p} a.e. on RK (recall 1/p = (n−2)/n). By 6.1(iii) λc_*(|F|/|RK|)^{1/p} ≤ a(R/2) ≤ (R/2)^{−(n−2)} = 2^{n−2}(|K|/|RK|)^{1/p}.
So |F| ≤ (2^{n−2}/(λc_*))^p|K| = C_Kλ^{−p}. Let R → ∞.

Let S(R) = ∫_{RK}v^p. By 6.1(iv) v(x) ≥ c‖x‖_K^{−(n−2)} for ‖x‖_K ≥ 1, and (n−2)p = n, so S(R) → ∞ as R → ∞. For R ≥ 1,
S(R) ≤ ∫_0^1pλ^{p−1}min(|RK|, C_Kλ^{−p})dλ ≤ |RK|(R^{−(n−2)})^p + C_Kp∫_{R^{−(n−2)}}^1λ^{−1}dλ = |K| + C_Kp(n−2)log R.
Therefore liminf_{R→∞}S(3R)/S(R) = 1; otherwise S(3^kR_0) would grow exponentially in k.
Let f_R = v1_{RK}. Then M_0 f_R ≤ M_0 v ≤ v everywhere. If ‖x‖_K > 3R, then x + rK meets RK only for r ≥ ‖x‖_K − R ≥ (2/3)‖x‖_K, so by 6.1(v) and a(R) ≤ R^{−(n−2)}
M_0 f_R(x) ≤ (2‖x‖_K/3)^{−n}|K|^{−1}·2ⁿa(R)|RK| ≤ 3ⁿR²‖x‖_K^{−n}. Hence ∫_{‖x‖_K>3R}(M_0 f_R)^p ≤ C R^{2p}R^{n−np} = C, since 2p + n − np = n − (n−2)p = 0. So

    ‖M_0 f_R‖_p^p/‖f_R‖_p^p ≤ (S(3R) + C)/S(R),

and the lower limit as R → ∞ is 1: Lerner's inequality fails for (p_1,K).

**6.10. (4) ⟺ (5), and the examples.** Let K be isotropic, ∫_Kx_ix_jdx = cδ_{ij}, h(x) = |x|^{2−n}. (The criterion (5) is implicit in Zbarsky's proof.)
*Not (5) ⟹ not (4).* Let A_rh ≤ h on ℝⁿ∖{0} for all r > 0. Choose C with Ch ≥ 1 on K∖{0}. Then u = min(1,Ch) satisfies A_ru ≤ u for all r and u ≥ 1_K a.e., so v ≤ Ch off 0, a(R) ≤ C'R^{2−n}, and α(K) = n − 2.
*(5) ⟹ (4).* Let A_rh(x_1) > h(x_1); by homogeneity we may assume |x_1| = 1. Since h ∈ L¹_loc, A_rh is continuous, and A_r(h1_{|·|≤R_*}) ≤ |rK|^{−1}∫_{|ζ|≤R_*}|ζ|^{2−n}dζ → 0 as R_* → 0. So there are γ_1 > 0, R_* ∈ (0,1) and a relatively open neighbourhood I of x_1 in S^{n−1} with A_r(h1_{|·|>R_*}) ≥ 1 + γ_1 on I.
Now the arguments of 8.1 and 8.3 (they use only that K is isotropic) apply with these R_*, I, γ_1 in place of R_* = 1/(10d^{1/2}), the I of 8.3 and 0.2, and with Λ = 2n, Q = Λ/R_*: for g = v∗ϕ_ϵ (ϕ_ϵ a mollifier with small support, g = 1 near 0) and m(R) = min_{|x|=R}g we get m(QR) ≥ (1 + ½γ_1σ(I))Q^{−(n−2)}m(R) for all R > 0
(here (1−Λ^{−2})(1+Λ^{−1})^{−n} ≥ ½ for n ≥ 3 was used). As in 8.4 it follows that α(K) ≤ n − 2 − log(1 + ½γ_1σ(I))/log Q < n − 2.
*Examples.* Let K be the cube [−1,1]ⁿ or the cross-polytope {Σ|x_i| ≤ 1}, n ≥ 3; both are isotropic. Let U be uniform in K and κ_4 = E U_1⁴ − 3E U_1²U_2². By Taylor's formula, the symmetries of K and Δh = 0, for x ≠ 0 and r → 0

    A_rh(x) = h(x) + (r⁴/24)·(3E[U_1²U_2²]Δ²h(x) + κ_4H(x)) + O(r⁶) = h(x) + (r⁴/24)κ_4H(x) + O(r⁶),    H = Σ_i∂_i⁴h.

κ_4 ≠ 0: for the cube κ_4 = 1/5 − 3/9 < 0; for the cross-polytope E U_1⁴ : E U_1²U_2² = 4! : (2!)² = 6 : 1, so κ_4 > 0. H is harmonic off 0 and homogeneous of degree −n−2; the spherical means of a harmonic function on ℝⁿ∖{0} have the form a_1 + a_2|x|^{2−n}, so the spherical means of H are 0. H is not 0, because H(e_1) = (n−2)(n−1)n(n+1) + (n−1)·3n(n−2) > 0.
So H takes both signs on S^{n−1}, κ_4H(x) > 0 for some x, and (5) holds.

**6.11. End of the proof of (c).** (4) ⟹ (2) by (b), since 1 + 2/α(K) > 1 + 2/(n−2) = n/(n−2). (2) ⟹ (1) by Theorem 1(a). (1) ⟹ (4) is 6.9. (3) ⟺ (4) since q_0(K) = n/α(K). (4) ⟺ (5) is 6.10. For generic K see Zbarsky, arXiv:1908.08487v1, Theorem 3(2). ∎

*Remark.* For balls the bound 1 + 2/α(K) is n/(n−2), so (b) contains the inequality of [A, Theorem 1] and is sharp for balls. The two cases of the induction in 6.4 are the two ways to hit a set E: Step 1 uses the ordinary random walk, which sees all of E, Step 2 uses the best strategy (choice of radii) for one ball.

## 7. Proof of Proposition 5

Let ε > 0 and choose u ≥ 0, ‖u‖_{L^p(ℝ^d)} = 1, with U := M_0^{(K_1)}u, ‖U‖_p ≤ 1 + ε. By (A2) and |M_0u − M_0u'| ≤ M_0|u − u'| we may assume that u is bounded with compact support. For τ > 0 let Φ_τ(y) = sup_{r≥τ}A_r^{(K_1)}u(y). Then Φ_τ ≤ U ∈ L^p and Φ_τ ≤ |τK_1|^{−1}‖u‖_1 → 0 as τ → ∞, so
G(τ) := ∫Φ_τ^p → 0 as τ → ∞ (dominated convergence), and G ≤ (1+ε)^p.
   180|For T > 0 let f_T(y,t) = u(y)1_{TK_2}(t), (y,t) ∈ ℝ^d×ℝ^m; ‖f_T‖_p^p = T^m|K_2|. For K = K_1×K_2

    A_r^{(K)}f_T(y,t) = A_r^{(K_1)}u(y)·|(t+rK_2) ∩ TK_2|/|rK_2|.

- *‖t‖_{K_2} ≤ T:* M_0f_T(y,t) ≤ U(y).
- *T < ‖t‖_{K_2} ≤ 3T:* only r ≥ ‖t‖_{K_2} − T contribute, so M_0f_T(y,t) ≤ Φ_{‖t‖−T}(y).
- *‖t‖_{K_2} > 3T:* only r ≥ ‖t‖_{K_2} − T ≥ (2/3)‖t‖_{K_2} ≥ 2T contribute, and the quotient of volumes is ≤ (T/r)^m, so M_0f_T(y,t) ≤ (3T/(2‖t‖_{K_2}))^mΦ_{2T}(y).

Integrating, with m|K_2|ϱ^{m−1}dϱ for the measure of {‖t‖_{K_2} ∈ dϱ},
   190|
    ‖M_0f_T‖_p^p ≤ T^m|K_2|(1+ε)^p + m|K_2|(3T)^{m−1}∫_0^{2T}G(τ)dτ + C(m,p,K_2)T^mG(2T) = T^m|K_2|((1+ε)^p + o(1))   (T → ∞),

because G(τ) → 0 implies ∫_0^{2T}G = o(T); in the last term mp > m was used. So inf‖M_0f‖_p/‖f‖_p ≤ 1 + ε for every ε > 0, and Lerner's inequality fails for (p,K). The other statements follow by symmetry and from (A9) for B^d. ∎

## 8. Proof of Theorem 4

Let d = n − 1, D = n − 2 = d − 1, n ≥ 20000. By Proposition 5 with K_1 = B^d, Lerner's inequality fails for (p,K) for all p ≥ d/(d−2) = (n−1)/(n−3). So p_0(K) ≤ (n−1)/(n−3), and it remains to show q_0(K) > (n−1)/(n−3).

**8.1. Normalization.** By (A1) we may replace K by its linear image

   200|    K = {(y,t) ∈ ℝ^d×ℝ : |y| ≤ (d+2)^{1/2}, |t| ≤ 3^{1/2}}.

It is isotropic: |K|^{−1}∫_Kx_ix_jdx = δ_{ij} (a uniform point of ϱB^d has variance ϱ²/(d+2) in each coordinate, a uniform point of [−b,b] has variance b²/3). Let v = v_K, let ϕ ≥ 0 be a C^∞ function with support in ½B, ∫ϕ = 1, and g = v∗ϕ. Then
- g ∈ C^∞(ℝⁿ), 0 < g ≤ 1, all derivatives of g are bounded, and g = 1 on B (since v = 1 a.e. on K ⊃ 3^{1/2}B);
- A_rg = (A_rv)∗ϕ ≤ g for all r > 0, by (4.1);
- g is superharmonic: by Taylor's formula and isotropy A_rg(x) = g(x) + (r²/2)Δg(x) + O(r³), so Δg ≤ 0.

Let m(R) = min_{|x|=R}g. By the minimum principle m(R) = min_{|x|≤R}g, so m is nonincreasing; m(1) = 1. Moreover

   210|    (8.1)   g(x) ≥ m(R)(R/|x|)^{n−2}   for |x| ≥ R > 0

(compare g with the harmonic function m(R)((R/|x|)^{n−2} − (R/R')^{n−2}) on R < |x| < R' and let R' → ∞).

**8.2. Lemma (gain in one jump).** *Let x = (y,t), |x| = 1, 1.1 ≤ D^{1/2}|t| ≤ 1.5, r = |y|/(d+2)^{1/2}, R_* = 1/(10d^{1/2}). Then for h(x') = |x'|^{2−n}1_{|x'|>R_*}: A_rh(x) ≥ 1.2.*

*Proof.* Put z = D^{1/2}|t| ∈ [1.1,1.5], so |y|² = 1 − z²/D ≥ 1 − 2.25/D ≥ 0.9998. A uniform random point of x + rK is (y',τ), where y' is uniform in the ball B(y,|y|) ⊂ ℝ^d and τ is uniform in [t − 3^{1/2}r, t + 3^{1/2}r], independent. We use three facts about y'.

(i) E|y'|^{2−d} = |y|^{2−d}. (Mean value property of the harmonic function |·|^{2−d} on the balls B(y,c|y|), c < 1; let c → 1, monotone convergence.)
(ii) E|y'|^{4−d} = (6/(d+2))|y|^{4−d}. Indeed Δ|·|^{4−d} = 2(4−d)|·|^{2−d} is harmonic off 0, and for a function f with Δf harmonic near a closed ball B(y,ϱ) the mean over the sphere of radius σ ≤ ϱ is f(y) + σ²Δf(y)/(2d), so the mean over the ball is f(y) + ϱ²Δf(y)/(2(d+2)). With ϱ = c|y|, c → 1:
|y|^{4−d}(1 + 2(4−d)/(2(d+2))) = (6/(d+2))|y|^{4−d}.
   220|(iii) E|y'|^{2−d}1_{|y'|≤R_*} ≤ (ω_d|y|^d)^{−1}∫_{|ζ|≤R_*}|ζ|^{2−d}dζ = (d/2)R_*²|y|^{−d} = (1/200)|y|^{−d}.

Let Y = 10|y|/(d+2)^{1/2} and 𝒢 = {R_* < |y'| ≤ Y}. By (i)–(iii), since |y'|^{2−d}1_{|y'|>Y} ≤ Y^{−2}|y'|^{4−d},

    (8.2)   E|y'|^{2−d}1_𝒢 ≥ |y|^{2−d}(1 − (6/(d+2))|y|²/Y² − 1/(200|y|²)) ≥ |y|^{2−d}(1 − 0.06 − 0.0051) ≥ 0.93|y|^{2−d}.

On 𝒢 the condition |x'| > R_* holds for x' = (y',τ). Let b = 3^{1/2}r − |t|. We have
D^{1/2}b = 3^{1/2}|y|(D/(d+2))^{1/2} − z ≥ 1.7320·0.9999·0.9999 − 1.5 ≥ 0.23 (D/(d+2) = 1 − 3/(n+1) ≥ 0.99985), so [−b,b] ⊂ [t − 3^{1/2}r, t + 3^{1/2}r]. On 𝒢, substituting τ = |y'|σ and using (1+σ²)^{−D/2} ≥ e^{−Dσ²/2} and P(|N(0,1)| > ξ) ≤ e^{−ξ²/2},

    ∫_{t−3^{1/2}r}^{t+3^{1/2}r}(|y'|² + τ²)^{−D/2}dτ ≥ |y'|^{1−D}∫_{|σ|≤b/Y}e^{−Dσ²/2}dσ ≥ |y'|^{2−d}(2π/D)^{1/2}(1 − e^{−Db²/(2Y²)}).
   230|
Here D^{1/2}Y ≤ 10, so Db²/(2Y²) = D(D^{1/2}b)²/(2(D^{1/2}Y)²) ≥ D·0.0529/200 ≥ 5.28, and the last bracket is ≥ 0.99. Altogether, since n − 2 = D and 1/(2·3^{1/2}r) = (d+2)^{1/2}/(2·3^{1/2}|y|),

    A_rh(x) ≥ (1/(2·3^{1/2}r))·E[1_𝒢∫(|y'|²+τ²)^{−D/2}dτ] ≥ 0.99·0.93·(2π(d+2)/(12D))^{1/2}·|y|^{1−d} ≥ 0.92·(π/6)^{1/2}·|y|^{−D}.

Finally |y|^{−D} = (1 − z²/D)^{−D/2} ≥ e^{z²/2} ≥ e^{0.605} ≥ 1.831 and (π/6)^{1/2} ≥ 0.7236. So A_rh(x) ≥ 0.92·0.7236·1.831 ≥ 1.218. ∎

**8.3. One step of the iteration.** Let Λ = 2n and Q = Λ/R_* = 20nd^{1/2}. *Claim: m(QR) ≥ 1.012·Q^{−(n−2)}m(R) for every R > 0.*

*Proof.* Replacing g by g(R·/R_*) (this keeps all properties of g that are used below: A_rg ≤ g for all r, smoothness, positivity, superharmonicity) we may assume R = R_*; we have to show m(Λ) ≥ 1.012(R_*/Λ)^{n−2}m(R_*).
   240|Let μ_0 = m(R_*)R_*^{n−2}. By (8.1) g(x') ≥ μ_0|x'|^{2−n} for |x'| ≥ R_*. So g ≥ μ_0 on the unit sphere S^{n−1}, g ≥ μ_0h on ℝⁿ, and by 8.2, for x ∈ I := {(y,t) ∈ S^{n−1} : 1.1 ≤ D^{1/2}|t| ≤ 1.5}, g(x) ≥ A_rg(x) ≥ μ_0A_rh(x) ≥ 1.2μ_0.
Let σ be the normalized surface measure on S^{n−1}, χ: S^{n−1} → [0,1] continuous, χ ≤ 1_I, and

    U_χ(x) = ∫_{S^{n−1}}(|x|² − 1)|x − ξ|^{−n}(1 + 0.2χ(ξ))dσ(ξ),   |x| > 1.

This is the solution of the exterior Dirichlet problem (Kelvin transform of the Poisson integral): U_χ is harmonic in |x| > 1, extends continuously to |x| = 1 with boundary values 1 + 0.2χ, tends to 0 at infinity, and U_0(x) = |x|^{2−n}. Since g > 0 is superharmonic and g ≥ μ_0(1 + 0.2χ) on S^{n−1}, the minimum principle gives g ≥ μ_0U_χ for |x| ≥ 1. Let χ increase to the indicator function
of the interior of I. For |x| = Λ, as |x − ξ| ≤ Λ + 1,

    g(x) ≥ μ_0[Λ^{2−n} + 0.2σ(I)(Λ²−1)(Λ+1)^{−n}] = μ_0Λ^{2−n}[1 + 0.2σ(I)(1−Λ^{−2})(1+Λ^{−1})^{−n}].

   250|Here (1+Λ^{−1})^{−n} ≥ e^{−n/Λ} = e^{−1/2} ≥ 0.606, so (1−Λ^{−2})(1+Λ^{−1})^{−n} ≥ 0.6. *σ(I) ≥ 0.1:* the density of the last coordinate under σ is c_n(1−ξ²)^{(n−3)/2}, c_n = π^{−1/2}Γ(n/2)/Γ((n−1)/2) ≥ (D/(2π))^{1/2} (log-convexity of Γ: Γ(ϑ+½)² ≤ Γ(ϑ)Γ(ϑ+1) with ϑ = n/2 − 1). With ξ = z/D^{1/2}, and since (n−3)/2 ≤ D/2,

    σ(I) ≥ 2(2π)^{−1/2}∫_{1.1}^{1.5}(1−z²/D)^{D/2}dz ≥ 0.7978·0.4·(1−2.25/D)^{D/2} ≥ 0.319·e^{−1.125−2.54/D} ≥ 0.319·0.324 ≥ 0.1

(log(1−ϑ) ≥ −ϑ−ϑ² for 0 ≤ ϑ ≤ 1/2). So g(x) ≥ μ_0Λ^{2−n}(1 + 0.2·0.1·0.6) = 1.012μ_0Λ^{2−n} for |x| = Λ. ∎

**8.4. Conclusion.** Let δ_n = log(1.012)/log Q and β = n − 2 − δ_n. By 8.3 and m(1) = 1, m(Q^k) ≥ Q^{−βk}, k = 0, 1, 2, … . If |x| ≥ 1 and Q^{k−1} ≤ |x| < Q^k, k ≥ 1, then g(x) ≥ m(|x|) ≥ m(Q^k) ≥ Q^{−β}|x|^{−β}. Moreover g(x) = ∫ϕ(z)v(x−z)dz ≤ (max ϕ)∫_Kv(x−z)dz = (max ϕ)|K|A_1v(x) ≤ (max ϕ)|K|v(x), because ½B ⊂ K.
So v(x) ≥ c|x|^{−β} for |x| ≥ 1, hence α(K) ≤ β, v ∉ L^p for βp ≤ n, and q_0(K) ≥ n/β (Theorem 1(b); the upper bounds of Theorem 3 are not needed here).
Now n/β > (n−1)/(n−3) if and only if (n−1)β < n(n−3) = (n−1)(n−2) − 2, that is, (n−1)δ_n > 2. Since Q ≤ 20n^{3/2} and log 1.012 ≥ 0.0119, (n−1)δ_n ≥ 0.0119(n−1)/(3 + 1.5 log n); this is increasing in n for n ≥ 20000 and at n = 20000 it is ≥ 0.0119·19999/17.9 ≥ 13 > 2. So q_0(K) > (n−1)/(n−3) ≥ p_0(K).
Finally α(K) ≥ n − 3: the function ũ(y,t) = min(1,(|y|/(d+2)^{1/2})^{2−d}) satisfies ũ ≥ 1_K and A_r^{(K)}ũ ≤ ũ (superharmonicity in ℝ^d), so v ≤ ũ and a_K(R) ≤ R^{2−d} = R^{−(n−3)}, R ≥ 1. The relations 1 + 2/α(K) ≤ p_0(K) and q_0(K) = n/α(K) are Theorem 3(b). ∎

**Remark (why it works).** Two different mechanisms decide the two exponents. The function min(1,|y|^{2−d}), d = n − 1, does not depend on t; it is a fixed point of M_0 on ℝⁿ which is not in L^p(ℝⁿ), but its truncations in t are almost fixed in L^p as soon as p > d/(d−2). This gives p_0(K) ≤ (n−1)/(n−3) = 1 + 2/(n−3). On the other hand every fixed point in L^p must be integrable near infinity in all directions,
and the best decay is |x|^{−α(K)}, where α(K) = n − 2 for the ball. For the cylinder a suitable jump (radius of the ball factor equal to |y|) from directions with D^{1/2}|t| ∈ [1.1,1.5] increases the chance to come close to the origin by a factor which stays > 1.2 as n → ∞ (its limit is (π/6)^{1/2}e^{z²/2}, z = D^{1/2}|t| < 3^{1/2}), so that α(K) ≤ n − 2 − c/log n, while only α(K) < n − 2 − 2/(n−1) is needed.

## 9. Numerical evidence (not used in any proof)

*One jump (`code_A/A2_jump.py`, output `code_A/A2_jump.out`).* For the normalized cylinder the average A_r|·|^{2−n}(x) of Lemma 8.2 (without the cut-off) was computed by one-dimensional quadrature, z = D^{1/2}|t|:

| n | z=0 | z=0.8 | z=1.1 | z=1.3 | z=1.5 |
|---|---|---|---|---|---|
| 11 | 0.839 | 1.062 | 1.245 | 1.272 | 1.081 |
| 51 | 0.756 | 1.029 | 1.327 | 1.586 | 1.752 |
| 1001 | 0.725 | 0.999 | 1.329 | 1.689 | 2.218 |
| 20000 | 0.724 | 0.997 | 1.325 | 1.685 | 2.229 |
| limit (π/6)^{1/2}e^{z²/2} | 0.724 | 0.997 | 1.325 | 1.685 | 2.229 |

With the cut-off |y'| > R_* the values for n = 20000 are 1.322 (z = 1.1) and 2.224 (z = 1.5); Lemma 8.2 claims ≥ 1.2.

*The exponent α(K) of the cylinder B^{n−1}×[−1,1].* Put d = n − 1, z = d^{1/2}|t|/|y| and use radii r = c|y|/(d+2)^{1/2} for the normalized cylinder. The factor |y|^{2−d} is treated exactly (mean value property), so only the law of (|y'|,t') under the weight |y'|^{2−d}/|y|^{2−d} is needed; writing α = d − 2 + λ, we have p_0(K) < q_0(K) as soon as some strategy gives λ < 1 − 2/d.

(i) *A fixed simple strategy, Monte Carlo* (`code_A/A2_population_check.c`, output `code_A/A2_population_check.out`; 10⁵ walkers with resampling, 500 steps): c = 1 if 1.15 ≤ z ≤ 1.75, and c = 0.25 otherwise. No maximum is taken, so there is no systematic bias. Control: for the ball the same strategy must give λ = 1.

| n | λ | 1 − 2/d | α(K) ≤ | n − 2 | λ < 1 − 2/d |
|---|---|---|---|---|---|
| 12 | 0.822 | 0.818 | 9.822 | 10 | no |
| 13 | 0.814 | 0.833 | 10.814 | 11 | yes |
| 15 | 0.813 | 0.857 | 12.813 | 13 | yes |
| 20 | 0.805 | 0.895 | 17.805 | 18 | yes |
| 50 | 0.796 | 0.959 | 47.796 | 48 | yes |
| ball, n = 13 | 1.000 | | 11.000 | 11 | |
| ball, n = 20 | 1.001 | | 18.001 | 18 | |

(ii) *Maximum over 0.15 ≤ c ≤ 1.15, deterministic* (`code_A/A2_alpha_cylinder.py`, output `code_A/A2_alpha_cylinder.out`): the smallest α for which the max-linear iteration h ↦ max_cA_{r(c)}h, h = |x|^{−α}χ(|t|/|y|), does not decay. It gives n − 2 − α = 0.12, 0.15, 0.17, 0.18, 0.18, 0.19, 0.19, 0.19, 0.20, 0.21, 0.21 for n = 4, 5, 7, 9, 10, 11, 12, 13, 15, 20, 31. The maximum creates a bias of the size of the discretization error:
the same method for the ball gives 0.03 (n = 13) and 0.05 (n = 20) instead of 0 (`code_A/A2_ball_control.py`, output `code_A/A2_ball_control.out`), so only (i) should be used to judge small n.

So for the cylinder p_0(K) < q_0(K) seems to hold for all n ≥ 13. The proof of Theorem 4 loses constants generously; we did not try to reduce 20000.

## 10. What stays open

1. *Small dimensions.* Is p_0(K) = q_0(K) for all K ⊂ ℝ³? The mechanism of Theorem 4 needs a subspace of dimension ≥ 3 and is not available for n = 3 (all marginals of K on proper subspaces live in dimension ≤ 2, where p_0 = ∞). For n = 3 we only know 1 + (2/3)q_0(K) ≤ p_0(K) ≤ q_0(K).
2. The value of p_0(K) for any K with q_0(K) > n/(n−2), for example the cube; is p_0 = q_0 for the cube, or for all K close to a ball?
3. Zbarsky's Question 4 (if q_0(K) = n/(n−2), is K an ellipsoid?) is, by Theorem 3(c), equivalent to each of the following: if Lerner's inequality fails for (n/(n−2),K), is K an ellipsoid? If K is isotropic and A_r^{(K)}|·|^{2−n} ≤ |·|^{2−n} for all r > 0, is K a ball?
4. We do not claim that α(K) > 0, that is q_0(K) < ∞, for every K ⊂ ℝⁿ, n ≥ 3.

## 11. Literature

The question is a combination of two questions of S. Zbarsky (J. Geom. Anal. 31 (2021), 817–824; arXiv:1908.08487v1, Introduction): "It is natural to ask what is the maximal p_0(K) for which if 1 < p < p_0(K) then (2) holds. Similarly, we can ask what is the least q_0(K) for which if q_0 < p then M has a fixed point in L^p."
He proves q_0(K) > n/(n−2) for generic K. It is remarked in several papers (Ivanisvili–Zbarsky, Pérez Lázaro, Zbarsky) that the absence of fixed points does not imply Lerner's inequality; for balls the endpoint p = n/(n−2) is an example (project's earlier note, and [A, Section 9]). We did not find an example with an interval of exponents, nor any result on p_0(K) for n ≥ 3.
The searches are those of [A, Section 13]; the works citing Zbarsky's paper (two were found) do not treat p_0(K) or q_0(K).

Related notions, not used: the scaling exponent of the fundamental solution of a fully nonlinear (for example Pucci) operator plays the role of α(K) in the theory of extremal elliptic operators (S. N. Armstrong, B. Sirakov, C. K. Smart, Comm. Pure Appl. Math. 64 (2011), 737–777). Discrete Alexandrov–Bakelman–Pucci estimates are known for difference operators
(H. J. Kuo, N. S. Trudinger, Math. Comp. 55 (1990), 37–53) and for processes with bounded measurable increments (Á. Arroyo, P. Blanc, M. Parviainen, Ann. Inst. H. Poincaré C Anal. Non Linéaire 40 (2023), 215–258). Lemma 6.6 is a version for averages over x + rK with r depending on x and with |F| (not the measure of a neighbourhood of F) on the right side; a short complete proof is given because we do not know a reference with these hypotheses.
(These three papers were not read for this report; only their bibliographic data were checked.)

*Verdict.* Theorem 1(a),(b): easy; not found in the literature in this form. Theorem 3, Theorem 4, Propositions 2 and 5: NEW AS FAR AS WE CAN TELL.

## 12. The steps an auditor should attack hardest

1. Proposition 5 and its use for B^{n−1} × [−1,1] (the region ‖t‖ > T; that G(τ) → 0 is enough).
2. Lemma 8.2: the facts (i)–(iii) about a uniform point of the ball B(y,|y|) whose boundary contains the origin; the direction of all inequalities; the final number 1.218.
3. Section 8.3: g is a mollification of v_K, superharmonic because K is isotropic; (8.1); the comparison with U_χ; Q includes the factor 1/R_*.
4. Lemma 6.4, Step 3: the constant c_♯ is the same for all k; the four cases cover everything; Step 2(b) has N_2(m) independent of E.
5. Lemma 6.6: the claim |q − p| ≤ Ce_p/r_p, and the covering of the ball of slopes.
6. Lemma 6.7: Case 2, the inequality for W; Case 1, the use of 6.1(v); the approximation u_ς ↑ v off K. Section 6.8: the choice of a good scale.
Theorem 4 depends only on Theorem 1, Proposition 5 and Section 8, not on Section 6.

## 13. Proposed sheet text (LaTeX)

```latex
\begin{theorem*}
Let $n\ge3$ and let $K\subset\R^n$ be a centrally symmetric convex body. Let $p_0(K)$ be the supremum of the exponents $p$ for which Lerner's inequality
$\|M_0f\|_p\ge A\|f\|_p$ holds with some $A>1$, and $q_0(K)$ the infimum of the exponents $p$ for which $M_0$ has a non-zero fixed point in $L^p(\R^n)$. Then
Lerner's inequality holds for all $1<p<p_0(K)$, and
\[
1+\tfrac2n\,q_0(K)\le p_0(K)\le q_0(K),\qquad q_0(K)\ge\tfrac n{n-2}.
\]
In particular $p_0(K)>\frac n{n-2}$ if and only if $q_0(K)>\frac n{n-2}$, and this is equivalent to Lerner's inequality for $p=\frac n{n-2}$.
For $K=B^{n-1}\times[-1,1]$ and all sufficiently large $n$ ($n\ge20000$ suffices)
\[
p_0(K)\le\frac{n-1}{n-3}<q_0(K),
\]
so for $\frac{n-1}{n-3}\le p<q_0(K)$ there are no non-zero fixed points in $L^p(\R^n)$ and Lerner's inequality fails.
\end{theorem*}

\noindent\emph{Idea.} If $f(y,t)=\min(1,|y|^{2-d})$, $d=n-1$, then $M_0f=f$ for the cylinder; $f$ is not in $L^p(\R^n)$, but its truncations in $t$ show that Lerner's
inequality fails for $p\ge\frac d{d-2}$. On the other hand every fixed point in $L^p$ dominates a multiple of $v=\lim M_0^N1_K$, and for large $n$ suitable
radii in suitable directions give $v(x)\ge c|x|^{-\beta}$ with $\beta<n-2-\frac2{n-1}$, so $v\notin L^p$ for $p\le\frac n\beta$, where $\frac n\beta>\frac{n-1}{n-3}$.
The questions about $p_0(K)$ and $q_0(K)$ are from \cite{Zb}. Whether $p_0(K)=q_0(K)$ for all $K\subset\R^3$, or for the cube, is open.
```

## Errata after the audit (21 December 2026, 23:31 PT)

The hostile audit (`audit_hostile_A.md`, Part II) and the blind reconstruction (`blind_reconstruction_A2.md`, level 1) found no mathematical error. The text above is unchanged (md5 before this section: 7ede316cf8f14b9b45417c6c9f6b222d); it is to be read with the following corrections. The status line "not yet audited" is superseded by `AUDIT.md`.

- **G1.** Lines 10, 25, 34, 55, 68, 77, 89, 101, 112, 269, 278, 289, 298, 309, 319, 329 and 339 of the raw file begin with a stray line number and a bar. These are not part of the text or of the formulas.
- **G2.** Theorem 1(b): that the limit of the iterates M_0^N 1_K is a fixed point, and that it is minimal up to a factor, is due to Zbarsky (arXiv:1908.08487, Section 2). The exponents p_0(K), q_0(K) and the inequality q_0(K) ≥ n/(n−2), with strict inequality for generic K, are his as well.
- **G3.** Section 11: to the works that cite Zbarsky's paper add J. Wu, arXiv:2612.32660v1 (19 December 2026), which cites it in passing.
- **G4.** Sheet text: q_0(K) = ∞ if M_0 has no nonzero fixed point in any L^p, p < ∞ (that this never happens is not claimed); "is open" in the last sentence reads "is not known to us".
- **G5.** The paragraph "What remains" of `constructor_A.md`, Section 15, is replaced on the sheet by the questions on p_0(K) for bodies with q_0(K) > n/(n−2), on p_0 = q_0 for the cube and for n = 3, and by Zbarsky's Question 4.
- **Addition (blind reconstruction, 2.3).** The set of exponents for which the inequality holds is open. So the inequality holds if and only if p < p_0(K).
