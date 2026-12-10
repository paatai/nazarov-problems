# Constructor D (fourth pass) — uncentered-maximal-dimension (N029): Question (a) for p ≥ 2

Status (2026-12-10, final, 15:15 UTC): main target (question (a), every p) reached, using one cited published theorem
(Bourgain 1986, dimension-free L² bound for centred maximal operators); the sharp per-level (M2) remains open. All sections written.

## 0. Summary

1. **Theorem D4 (dimension-free gain for every p)** [proved, using one cited theorem: the dimension-free L² bound for the *centred* maximal
   operator of a symmetric convex body, Bourgain 1986; for Euclidean balls also Stein 1982 / Stein–Strömberg 1983]. For every n ≥ 1, every
   centrally symmetric convex body K ⊂ ℝⁿ, every 1 < p < ∞ and every 0 ≤ f ∈ L^p(ℝⁿ),

   ‖M₁f‖_p^p ≥ (1 + κ_n² / (κ_n² + 16 (p−1)² A_K²)) ‖f‖_p^p,   A_K := ‖M₀^K‖_{L²(ℝⁿ)→L²(ℝⁿ)},

   where M₁ is the uncentered and M₀^K the centred maximal operator of K. With A_K ≤ A₀ (absolute constant, Bourgain) and κ_n > 1/2:
   **c_K(n,p,1) ≥ 1 + 1/(1 + 64 A₀² (p−1)²) for all n, K, p**, so ε*_K(n,p,1) ≥ (1 + 1/(1 + 64A₀²(p−1)²))^{1/p} − 1 ≥ 1/(66 A₀² p³) (p ≥ 2).
   **Question (a) is answered for every p: ε*(n,p,1) is bounded below independently of n, for every symmetric convex body (cubes and balls
   included).** With Theorem A of the paper, ε*_cube(n,p,1) ≍_p 1 in n.
2. **Lemma D1 (the overlap of the continuous average is dimension-free in L^q)** [proved, given the cited bound]. For the third-pass coverage
   function ρ_U of the average of maximal centred bodies: ∫ρ_U^q ≤ A^q |U| whenever ‖M₀^K‖_{L^{q'}→L^{q'}} ≤ A. Duality: ∫gρ_U = ∫_U⟨g⟩_{S(c)}dc ≤ ∫_U M₀^K g.
3. **Proposition D2 (weak gain inequality at every level)** [proved, given D1]. For f ∈ C_c^+ and all but countably many t: for every Λ > 0,
   κ_n t^{-1}∫(f−t)₊ ≤ Λ|{Mf>t}∖{f>t}| + (A_K²/Λ)|{Mf>t}|. This is (M2) with an error term proportional to |{Mf > t}|.
4. **Lemma D3 (levels)** [proved, elementary]. The levels where ∫(f−t)₊ ≥ η t|{f>t}| carry at least half of ∫t^{p−2}∫(f−t)₊ dt if η(p−1) ≤ 1/2.
   (A log-derivative argument; this is what lets an error term ∝ |{f>t}| be absorbed.)
5. **Theorem D4(s), Corollary D5(s) (other exponents)** [proved, citing Stein 1982 / Bourgain 2014 / Bourgain 1986b and Carbery 1986].
   c_K(n,p,1) ≥ 1 + κ_n^s/(κ_n^s + (4(p−1)‖M₀^K‖_{L^s→L^s})^s) for every s > 1. Hence c_K(n,p,1) − 1 ≥ ½(8A_s(p−1))^{−s} for p ≥ 2,
   uniformly in n, for balls and cubes with any s > 1, and for all symmetric bodies with any s > 3/2.
6. **Proposition D6 (the coverage is unbounded)** [proved]. For K = cube and U = (0,1) × (−R,R)^{n−1}, R ≥ 1: ρ_U(y) = ½ log(1/(y₁(1−y₁)))
   when |y_j| ≤ R − 1, in every dimension. So the sharp per-level form (M2) does not follow from this transport; Theorem D4 uses only an
   integrated form.
7. **Proposition D7 (two-sided coverage ⟹ (M2))** [proved; known in substance, it is the IJN mechanism]. A measure on bodies S ⊂ Ū with
   ⟨f⟩_S ≤ t and coverage in [1, β] gives t|{Mf>t}∖{f>t}| ≥ β^{−1}∫(f−t)₊ and c_K ≥ 1 + 1/(β(p−1)); Besicovitch gives β = B(n).
8. [numerical] Exact coverage of the unit cube (coarea formula), n = 1, …, 40: E[ρ] ≈ 1, ∫ρ²/|U| ≈ 1.16–1.18, tails n-stable; and a 1D
   check of Proposition D2 on 478 levels (§6).
9. Not done / open: the sharp per-level (M2) with an absolute c; the smallest missing lemma is the two-sided coverage (TSC_β) with β free
   of n (§8). Also open: M_λ with λ < 1 (method needs S ⊂ Ū), sharp constants (not chased), (M1).

## 1. Setting and facts used from the third pass (verified, `AUDIT.md`)

K ⊂ ℝⁿ centrally symmetric convex body, ‖·‖ = ‖·‖_K, 𝒦 = {c + rK : c ∈ ℝⁿ, r > 0}, ⟨g⟩_S = |S|^{−1}∫_S g.
- M f(x) = M₁f(x) = sup{⟨|f|⟩_S : S ∈ 𝒦, x ∈ S} (uncentered); M₀^K g(x) = sup_{r>0}⟨|g|⟩_{x+rK} (centred).
- A_K = ‖M₀^K‖_{L²→L²} ∈ [1, ∞). (Finite for each n by the Hardy–Littlewood maximal theorem; bounded independently of n and K by
  Bourgain's theorem, §3.)
- κ_n = ∫₀¹ n u^{n−1}/(1+u) du; ½ + 1/(4(n+1)) ≤ κ_n ≤ ½ + 1/(2(n+1)) (paper eq. (kappa)). In particular κ_n > ½.
- For an open U ⊊ ℝⁿ with |U| < ∞: δ(c) = min{‖c − z‖ : z ∉ U} (attained, 1-Lipschitz, > 0 exactly on U); for c ∈ U,
  S(c) = c + δ(c)K and z_c ∉ U with ‖c − z_c‖ = δ(c); the coverage function ρ_U(y) = ∫_U 1_{S(c)}(y) |S(c)|^{−1} dc
  (this is ρ_{U,K,1} in the paper's notation; the paper reserves ρ_U for K = [−1,1]ⁿ).

Facts (paper `main.tex`, Section sec:cover, λ = 1; verified by hostile audit C and blind reconstruction C):
- (T1) Lemma lem:transport: (c,y) ↦ 1_{S(c)}(y)|S(c)|^{−1} is Borel on U × ℝⁿ, ∫ρ_U = |U|, and ∫ gρ_U = ∫_U ⟨g⟩_{S(c)} dc for Borel g ≥ 0.
- (T2) S(c) ⊂ Ū (its interior {‖y − c‖ < δ(c)} lies in U by the definition of δ, for every K), z_c ∈ S(c); hence ρ_U = 0 off Ū.
- (T3) Theorem thm:coverage with λ = 1: ρ_U(y) ≥ γ_n(1) = κ_n for every y ∈ U.
- (T4) Lemma lem:density: c_K(n,p,1) = inf{‖Mf‖_p^p/‖f‖_p^p : f ∈ C_c^+, f ≠ 0}.

## 2. The coverage function is dimension-free in L^q

**Lemma D1** [proved]. Let 1 < q < ∞, q' = q/(q−1), and suppose ‖M₀^K g‖_{q'} ≤ A‖g‖_{q'} for all g ∈ L^{q'}(ℝⁿ). Then for every open
U ⊊ ℝⁿ with |U| < ∞,

  ∫_{ℝⁿ} ρ_U^q ≤ A^q |U|,  and for every Λ > 0:  ∫_U (ρ_U − Λ)₊ ≤ A^q |U| / Λ^{q−1}.

*Proof.* For c ∈ U the body S(c) = c + δ(c)K is a dilate of K centred at c, with δ(c) > 0; hence ⟨g⟩_{S(c)} ≤ M₀^K g(c) for g ≥ 0.
Fix N > 0 and put ρ_N = min(ρ_U, N), a Borel function with 0 ≤ ρ_N ≤ ρ_U and ρ_N ≤ N, so ∫ρ_N^q ≤ N^{q−1}∫ρ_U = N^{q−1}|U| < ∞
and ρ_N^{q−1} ∈ L^{q'} (as (q−1)q' = q). By (T1) with g = ρ_N^{q−1},

  ∫ ρ_N^q ≤ ∫ ρ_N^{q−1} ρ_U = ∫_U ⟨ρ_N^{q−1}⟩_{S(c)} dc ≤ ∫_U M₀^K(ρ_N^{q−1})(c) dc ≤ |U|^{1/q} ‖M₀^K(ρ_N^{q−1})‖_{q'}
     ≤ A |U|^{1/q} ‖ρ_N^{q−1}‖_{q'} = A |U|^{1/q} (∫ρ_N^q)^{1/q'}

(Hölder on U; (q−1)q' = q). Since 0 ≤ ∫ρ_N^q < ∞, dividing gives (∫ρ_N^q)^{1/q} ≤ A|U|^{1/q}. Let N → ∞ (monotone convergence).
Finally (ρ − Λ)₊ ≤ ρ (ρ/Λ)^{q−1} pointwise (both sides vanish or ρ > Λ), so ∫_U(ρ_U − Λ)₊ ≤ Λ^{1−q}∫ρ_U^q. ∎

With q = q' = 2: **∫ρ_U² ≤ A_K²|U| and ∫_U(ρ_U − Λ)₊ ≤ A_K²|U|/Λ.**

Remark. ρ_U is in general unbounded (Proposition D6), so no L^∞ bound is available; L² (or any L^q, q > 1) is exactly what the centred
maximal theorem gives, and it is what the argument below needs. The *uncentered* maximal operator could not be used here: its L^q norms
grow exponentially in n (NOTE §3). The point is that the bodies S(c) are centred at the transport variable c.

## 3. The cited theorem (exact statement and hypotheses)

**Theorem (Bourgain 1986).** There is an absolute constant A₀ such that for every n ≥ 1 and every centrally symmetric convex body
K ⊂ ℝⁿ, the centred maximal operator M₀^K g(x) = sup_{r>0} |rK|^{−1} ∫_{rK} |g(x − y)| dy satisfies ‖M₀^K g‖_{L²(ℝⁿ)} ≤ A₀ ‖g‖_{L²(ℝⁿ)}.
J. Bourgain, *On high-dimensional maximal functions associated to convex bodies*, Amer. J. Math. 108 (1986), no. 6, 1467–1476.
(The operator norm is invariant under K ↦ TK, T ∈ GL(n), by the change of variables x ↦ Tx; Bourgain's proof puts K in a suitable position,
the statement holds for every K. Hypotheses: K compact, convex, with non-empty interior, K = −K. Nothing else.)
Related, not needed: L^p, p > 3/2, every symmetric convex body (Bourgain, Israel J. Math. 54 (1986) 257–265; Carbery, Bull. AMS 14 (1986)
269–273); Euclidean balls, every p > 1 (Stein, Bull. AMS 7 (1982) 359–376; Stein–Strömberg, Ark. Mat. 21 (1983) 259–269); cubes, every p > 1
(Bourgain, Israel J. Math. 203 (2014) 275–293). For balls and cubes either of these also suffices in Lemma D1.

So A_K ≤ A₀ for every n and K. (For n fixed, A_K < ∞ by the classical maximal theorem, so Theorem D4 below is unconditional for each fixed n
with constant depending on A_K; the citation is used only to make it uniform in n.)

## 4. The weak gain inequality and the main theorem

Notation for f ∈ C_c^+, f ≠ 0, t > 0: U_t = {Mf > t}, E_t = {f > t}, φ(t) = |E_t|, Φ(t) = ∫(f − t)₊ = ∫_t^∞ φ, D(t) = |U_t ∖ E_t|.

**Preliminaries for f ∈ C_c^+** [proved]. (a) Mf is continuous: lower semicontinuity — if x ∈ S = c + rK with ⟨f⟩_S > s, then
S' = c + r'K, r' > r close to r, has ⟨f⟩_{S'} ≥ (r/r')ⁿ⟨f⟩_S > s and contains a neighbourhood of x. Upper semicontinuity — let x_k → x,
S_k = c_k + r_kK ∋ x_k, ⟨f⟩_{S_k} ≥ s − 1/k with s > 0; r_k is bounded since ⟨f⟩_{S_k} ≤ ‖f‖₁/(r_kⁿ|K|); if r_k → 0 along a subsequence then
⟨f⟩_{S_k} → f(x) by uniform continuity, so Mf(x) ≥ f(x) ≥ s (a body c + rK ∋ x with r → 0 has average → f(x)); otherwise a subsequence has
c_k → c, r_k → r > 0, x ∈ c + rK, and ⟨f⟩_{c+rK} = lim⟨f⟩_{S_k} ≥ s (∫_{c+rK}f is continuous in (c, r) as |∂K| = 0).
(b) Mf ≥ f everywhere (shrink bodies around x), so E_t ⊂ U_t. (c) If supp f ⊂ RK, a body containing x and meeting supp f has radius
≥ (‖x‖ − R)/2, so Mf(x) ≤ ‖f‖₁ 2ⁿ/((‖x‖ − R)ⁿ|K|) → 0: U_t is bounded for t > 0. For 0 < t < max f, U_t ≠ ∅ and U_t ≠ ℝⁿ.
(d) ∂U_t ⊂ {Mf = t} (continuity), and the sets {Mf = t} are disjoint, so |∂U_t| = 0 for all but countably many t.
(e) Layer cake: ‖Mf‖_p^p − ‖f‖_p^p = ∫₀^∞ p t^{p−1} D(t) dt (both norms finite, E_t ⊂ U_t), and
J := ∫₀^∞ t^{p−2}Φ(t) dt = ‖f‖_p^p/(p(p−1)) (Tonelli: ∫₀^{f(x)} t^{p−2}(f(x) − t) dt = f(x)^p/(p(p−1))).

**Proposition D2 (weak gain at each level)** [proved]. Let f ∈ C_c^+, 0 < t < max f, |∂U_t| = 0. Then for every Λ > 0

  κ_n Φ(t)/t ≤ ∫_{U_t∖E_t} ρ_{U_t} ≤ Λ D(t) + (A_K²/Λ) (φ(t) + D(t)).

*Proof.* Write U = U_t, E = E_t, ρ = ρ_U. For c ∈ U, z_c ∈ S(c) and z_c ∉ U, so ⟨f⟩_{S(c)} ≤ Mf(z_c) ≤ t. By (T1) (with g = f and g = 1;
both integrals are finite, ∫fρ ≤ ‖f‖_∞|U|):

  ∫ f ρ = ∫_U ⟨f⟩_{S(c)} dc ≤ t|U| = t ∫ρ,  i.e.  ∫ (f − t)₊ ρ ≤ ∫ (t − f)₊ ρ.

Right side: ρ = 0 off Ū (T2), |∂U| = 0, (t − f)₊ = 0 on E and 0 ≤ (t − f)₊ ≤ t on U ∖ E (f ≥ 0); so it is at most t∫_{U∖E}ρ.
Left side: (f − t)₊ vanishes off E ⊂ U, and ρ ≥ κ_n on U (T3); so it is at least κ_nΦ(t). This is the first inequality.
For the second, ρ ≤ Λ + (ρ − Λ)₊, so ∫_{U∖E}ρ ≤ Λ|U∖E| + ∫_U(ρ − Λ)₊ ≤ ΛD + A_K²|U|/Λ by Lemma D1 (q = 2), and |U| = φ + D since E ⊂ U. ∎

So at each level, |{Mf>t}∖{f>t}| ≥ (κ_nΦ(t)/t − (A_K²/Λ)φ(t))/(Λ + A_K²/Λ): a gain of IJN type minus an error ∝ |{f > t}|. The error kills
the gain at levels where Φ(t) ≪ tφ(t) (e.g. just below the top of a flat-topped f). The next lemma shows those levels are negligible in L^p.

**Lemma D3 (levels)** [proved]. Let f ∈ C_c^+, f ≠ 0, p > 1, and 0 < η ≤ 1/(2(p−1)). Let G = {t > 0 : Φ(t) ≥ η t φ(t)}. Then
∫_G t^{p−2}Φ(t) dt ≥ J/2.

*Proof.* Let T = max f; Φ > 0 on (0,T), Φ = 0 on [T,∞), so only (0,T) matters. Φ(t) = ∫_t^∞ φ is Lipschitz with Φ' = −φ a.e.
Put ψ(t) = t^{p−1}Φ(t), locally absolutely continuous on (0,T) with ψ'(t) = t^{p−2}Φ(t)[(p − 1) − tφ(t)/Φ(t)] a.e. On B = (0,T)∖G we have
tφ/Φ > 1/η, so ψ' < −m t^{p−2}Φ with m = 1/η − (p−1) ≥ p − 1 > 0; on G, ψ' ≤ (p−1)t^{p−2}Φ (φ ≥ 0). For 0 < a < b < T:

  ψ(b) − ψ(a) = ∫_a^b ψ' ≤ (p−1)∫_{G∩[a,b]} t^{p−2}Φ − m ∫_{B∩[a,b]} t^{p−2}Φ.

Since ψ(b) ≥ 0 and ψ(a) ≤ a^{p−1}‖f‖₁ → 0 (a → 0), letting a → 0, b → T gives m J_B ≤ (p−1) J_G, where J_B, J_G are the integrals of
t^{p−2}Φ over B and G ∩ (0,T). As m ≥ p − 1, J_B ≤ J_G, so J_G ≥ (J_B + J_G)/2 = J/2. ∎

**Theorem D4 (main)** [proved, given Lemma D1]. For every symmetric convex body K ⊂ ℝⁿ, 1 < p < ∞ and 0 ≤ f ∈ L^p(ℝⁿ):

  ‖M₁f‖_p^p ≥ (1 + κ_n² / (κ_n² + 16(p−1)²A_K²)) ‖f‖_p^p.

*Proof.* By (T4) it suffices to take f ∈ C_c^+, f ≠ 0. Fix p and put ε = κ_n/(4(p−1)), Λ = A_K²/ε = 4(p−1)A_K²/κ_n, and
η = 2ε/κ_n = 1/(2(p−1)). For all but countably many t ∈ (0, max f), Proposition D2 gives (Λ + ε)D(t) ≥ κ_nΦ(t)/t − εφ(t).
If t ∈ G (Lemma D3 with this η), then εφ(t) = (κ_nη/2)φ(t) ≤ κ_nΦ(t)/(2t), hence D(t) ≥ κ_nΦ(t)/(2t(Λ + ε)). For t ∉ G use D(t) ≥ 0.
By (e) and Lemma D3,

  ‖Mf‖_p^p − ‖f‖_p^p ≥ ∫_G p t^{p−1} · κ_nΦ(t)/(2t(Λ+ε)) dt = (κ_n p/(2(Λ+ε))) ∫_G t^{p−2}Φ ≥ κ_n p J/(4(Λ+ε)) = κ_n ‖f‖_p^p/(4(p−1)(Λ+ε)).

Finally 4(p−1)(Λ + ε) = 16(p−1)²A_K²/κ_n + κ_n, so the gain factor is κ_n²/(16(p−1)²A_K² + κ_n²). ∎

**Corollary D5** [proved, citing Bourgain 1986]. For every n, every symmetric convex body K and every p > 1:
c_K(n,p,1) ≥ 1 + 1/(1 + 64A₀²(p−1)²), and ε*_K(n,p,1) ≥ (1 + 1/(1 + 64A₀²(p−1)²))^{1/p} − 1 > 0, which does not depend on n or K.
For p ≥ 2 this is ≥ x/(p(1+x)) with x = 1/(1 + 64A₀²(p−1)²), hence ≥ 1/(66A₀²p³) (as A₀ ≥ 1).
*Proof.* κ_n > ½ gives κ_n²/(κ_n² + 16(p−1)²A_K²) ≥ (1/4)/(1/4 + 16(p−1)²A₀²) (the map s ↦ s/(s + a) is increasing), and A_K ≤ A₀ (§3).
For the last bound, (1+x)^{1/p} ≥ 1 + x/(p(1+x)) by concavity, and 2 + 64A₀²(p−1)² ≤ 66A₀²p². ∎

Consequences for the problem.
- Question (a), λ = 1, is answered for every p ∈ (1,∞): ε*_K(n,p,1) stays bounded below as n → ∞, for every symmetric convex body
  (cubes, balls, cross-polytopes, …), with a lower bound independent of K as well. IJN's gain 1/((p−1)B(n)) decays exponentially.
- Cubes: with Theorem A of the paper (ε*_cube(n,p,1) is non-increasing in n and ≤ (p/(p−1))^{1/p} − 1), the limit
  ε*_cube(∞,p,1) := lim_{n→∞} ε*_cube(n,p,1) exists and lies in [(1 + 1/(1 + 64A₀²(p−1)²))^{1/p} − 1, (p/(p−1))^{1/p} − 1]; in particular it is
  positive for every p > 1.
- p = 2: ε*_K(n,2,1) ≥ √(1 + 1/(1+64A₀²)) − 1 for all n, replacing 1/(5(n+1)) for large n.
- For 1 < p < 2 combine with Theorem DF(c): c_K(n,p,1) ≥ max{κ_n p/(p−1), 1 + κ_n²/(κ_n² + 16(p−1)²A_K²)}.

## 5. Variants, limits of the method, and the two-sided coverage mechanism

**Theorem D4(s) (other exponents)** [proved, given the cited bounds]. Let 1 < s < ∞ and A_{K,s} := ‖M₀^K‖_{L^s(ℝⁿ)→L^s(ℝⁿ)}. Then for
every 1 < p < ∞ and 0 ≤ f ∈ L^p(ℝⁿ)

  ‖M₁f‖_p^p ≥ (1 + κ_n^s / (κ_n^s + (4(p−1)A_{K,s})^s)) ‖f‖_p^p.

(s = 2 is Theorem D4.) *Proof.* Let q = s' = s/(s−1), so q' = s, q − 1 = 1/(s−1) and q(s−1) = s. Lemma D1 with this q gives
∫_U(ρ_U − Λ)₊ ≤ A_{K,s}^q|U|/Λ^{q−1}. In Proposition D2 this replaces A_K²/Λ by ε := A_{K,s}^q/Λ^{q−1}, with the same proof:
κ_nΦ/t ≤ ΛD + ε(φ + D). In the proof of Theorem D4 choose ε = κ_n/(4(p−1)), i.e. Λ = (4(p−1)A_{K,s}^q/κ_n)^{s−1}, and η = 1/(2(p−1));
the rest is unchanged and gives the gain κ_n/(4(p−1)Λ + κ_n), where 4(p−1)Λ = (4(p−1))^s A_{K,s}^s κ_n^{1−s}. ∎

**Corollary D5(s)** [proved, citing Stein 1982 / Bourgain 2014 / Bourgain 1986b, Carbery 1986]. Put A_s(𝔉) = sup{A_{K,s} : n ≥ 1, K ∈ 𝔉}.
For p ≥ 2, c_K(n,p,1) − 1 ≥ ½ (8 A_s(𝔉) (p−1))^{−s} for every n and K ∈ 𝔉, whenever A_s(𝔉) < ∞; this holds for
𝔉 = Euclidean balls and every s > 1 (Stein; Stein–Strömberg), 𝔉 = cubes and every s > 1 (Bourgain 2014), and 𝔉 = all symmetric convex
bodies and every s > 3/2 (Bourgain, Israel J. Math. 54; Carbery). So for balls and cubes the gain decays like (p−1)^{−1−o(1)} as p → ∞,
for general bodies like (p−1)^{−3/2−o(1)}; the conjectural (M2) route would give (p−1)^{−1}, and for cubes the truth is at most (p−1)^{−1}
(paper, Theorem A). *Proof.* With κ_n > ½ and x = 2^{−s} ≤ y = (4(p−1)A_s)^s (p ≥ 2, A_s ≥ 1): κ_n^s/(κ_n^s + (4(p−1)A)^s) ≥ x/(x + y)
≥ x/(2y) = ½(8(p−1)A)^{−s}. ∎ (As s → 1 the constants A_s blow up, so s = 1 is not available; that would be the (M2) rate.)

**Proposition D6 (the coverage is unbounded, even for bounded U)** [proved; numerically confirmed]. Let K = [−1,1]ⁿ, R ≥ 1 and
U = (0,1) × (−R,R)^{n−1}. For y ∈ U with |y_j| ≤ R − 1 (j ≥ 2),

  ρ_U(y) = ½ log (1/(y₁(1 − y₁))).

Hence ρ_U is unbounded on U (as y₁ → 0), ∫₀¹ ρ(y₁)² dy₁ = (8 − π²/3)/4 = 1.1775…, and |{y₁ ∈ (0,1) : ρ > λ}| = 1 − √(1 − 4e^{−2λ})
≤ 4e^{−2λ} for λ ≥ log 2.
*Proof.* Write d(c₁) = min(c₁, 1 − c₁). For c ∈ U, δ(c) = min(d(c₁), min_{j≥2}(R − |c_j|)) ≤ d(c₁) ≤ ½. If y ∈ S(c), then |c_j| ≤ |y_j| + δ(c)
≤ R − ½, so R − |c_j| ≥ ½ ≥ d(c₁) and δ(c) = d(c₁). Conversely, if c₁ ∈ (0,1) and ‖y − c‖_∞ ≤ d(c₁), then |c_j| ≤ R − ½, so c ∈ U,
δ(c) = d(c₁) and y ∈ S(c). Hence ρ_U(y) = ∫₀¹ ∫_{ℝ^{n−1}} 1(|y₁ − c₁| ≤ d(c₁)) Π_{j≥2} 1(|y_j − c_j| ≤ d(c₁)) (2d(c₁))^{−n} dc' dc₁
= ∫₀¹ 1(|y₁ − c₁| ≤ d(c₁)) (2d(c₁))^{−1} dc₁. For h = y₁ ≤ ½ the admissible c₁ form [h/2, (1 + h)/2] (for c₁ ≤ ½: c₁ − h ≤ c₁ always, h − c₁ ≤ c₁
iff c₁ ≥ h/2; for c₁ ≥ ½ ≥ h: c₁ − h ≤ 1 − c₁ iff c₁ ≤ (1 + h)/2), so ρ = ∫_{h/2}^{1/2} dc₁/(2c₁) + ∫_{1/2}^{(1+h)/2} dc₁/(2(1 − c₁))
= ½ log(1/h) + ½ log(1/(1 − h)); h ≥ ½ by symmetry. The integral uses ∫₀¹ log²h = 2 and ∫₀¹ log h log(1 − h) = 2 − π²/6; the level set is
{h(1 − h) < e^{−2λ}}. ∎

So Lemma D1 cannot be upgraded to L^∞ for this average: the pointwise IJN step (overlap ≤ β) is not available from the transport, and
only integrated forms of (M2) follow from it. The unboundedness is a feature of the average, not of the problem: the slab {0 < y₁ < 1}
is tiled by the unit cubes [0,1] × (k + [0,1]^{n−1}), k ∈ ℤ^{n−1}, each touching ∂U, with overlap 1 a.e.

**Proposition D7 (two-sided coverage gives (M2))** [proved; this is the mechanism of IJN §2, isolated]. Let f ∈ C_c^+, t > 0 with
|{Mf = t}| = 0 (all but countably many t), U = U_t, E = E_t, D = |U∖E|. Let ν be a Borel measure on 𝒦 (identified with {(c,r)} ⊂ ℝⁿ × (0,∞))
with ψ_ν(y) := ∫ 1_S(y) dν(S), such that (i) ⟨f⟩_S ≤ t for ν-a.e. S; (ii) ψ_ν = 0 a.e. off U; (iii) ψ_ν ≥ 1 on E; (iv) ψ_ν ≤ β a.e. on U∖E;
(v) ∫ψ_ν < ∞. Then t D ≥ Φ(t)/β. If such ν exists for all such t, then ‖M₁f‖_p^p ≥ (1 + 1/(β(p − 1)))‖f‖_p^p.
*Proof.* By Tonelli, ∫fψ_ν = ∫∫_S f dν ≤ t∫|S| dν = t∫ψ_ν < ∞, so ∫(f − t)ψ_ν ≤ 0, i.e. ∫_E (f − t)ψ_ν ≤ ∫_{U∖E}(t − f)ψ_ν ≤ tβD by (ii), (iv).
The left side is ≥ ∫_E(f − t) = Φ(t) by (iii). Integrating p t^{p−1}D(t) ≥ p t^{p−2}Φ(t)/β and using (e) of §4 gives the L^p bound. ∎
IJN take ν = counting measure on a Besicovitch subfamily of {S : ⟨f⟩_S = t}; then (i)–(v) hold with β = B(n) (bodies with average t lie
in {Mf ≥ t}; (iii) is their property 3), recovering A(n,p,1)^p ≥ 1 + 1/((p−1)B(n)); for cubes B(n) ≥ 2ⁿ. The transport ν = κ_n^{−1}|S(c)|^{−1}dc
(image under c ↦ S(c)) satisfies (i), (ii), (iii), (v) and the L² substitute ∫ψ_ν² ≤ (A_K/κ_n)²|U| of (iv) (Lemma D1), but not (iv) (D6).

**Remark D8 (what is not covered)** [proved where stated].
(1) λ < 1. For M_λ the bodies S_λ(c) = c + λ^{−1}δ(c)K are still centred at c, so Lemma D1 holds verbatim for ρ_{U,K,λ}, and
ρ_{U,K,λ} ≥ γ_n(λ) on U (thm:coverage). What fails is (T2): S_λ(c) contains a neighbourhood of z_c ∈ ∂U, so in general S_λ(c) ⊄ Ū and
ρ_{U,K,λ} puts mass (at most (1 − γ_n(λ))|U|, but in general positive) outside Ū; in Proposition D2 the right side becomes
t∫_{ℝⁿ∖E}ρ_{U,K,λ}, which is not controlled by D(t) = |U∖E|. So Theorem D4 says nothing about question (b).
This is as it must be for λ → 0 (balls, n ≥ 3, p > n/(n−2): c(n,p,0) = 1 by the superharmonic fixed point).
(2) The centred operator enters only as an *upper* bound for the overlap of the transport, never as a minorant of M₁ (which would be
useless: M₀ has fixed points).
(3) The level-set route alone (Lemma lem:levelset with a constant C) cannot give all p (paper, Open Problem 2). Theorem D4 combines
levels through Lemma D3, as that remark anticipates; the inequality used at a single level (D2) is weaker than (M2).

## 6. Numerics (evidence only) — `code_D/`

`cube_coverage.py` computes ρ_U for U = (0,1)ⁿ, K = [−1,1]ⁿ exactly up to quadrature via the coarea formula (δ = ℓ^∞-distance to the
complement, |∇δ| = 1 a.e., {δ = r} = ∂[r, 1−r]ⁿ):
ρ(y) = ∫₀^{1/2} (2r)^{−n} Σ_i [1(y_i ≤ 2r) + 1(1 − y_i ≤ 2r)] Π_{j≠i} |[r, 1−r] ∩ [y_j − r, y_j + r]| dr,
with Gauss–Legendre (24 nodes in log r) on each interval between the breakpoints {y_j/2, (1 − y_j)/2}. Single thread, 39 s in total.
Output `cube_coverage_out.txt`:
- centre values equal κ_n to 10 digits for n = 1, 2, 3, 5, 10, 20, 40 (e.g. n = 40: 0.5062480493 = κ₄₀); n = 1 agrees with D6's formula
  to 10 digits at y = 0.01, 0.1, 0.3, 0.5 [numerical];
- Monte Carlo over y uniform in (0,1)ⁿ (N = 40000 for n = 1 down to N = 3000 for n = 40):

| n | E[ρ] (exact value 1) | E[ρ²] | E[(ρ−2)₊] | E[(ρ−3)₊] | max ρ seen |
|---|---|---|---|---|---|
| 1 | 1.0006 ± 0.0021 | 1.1833 | 0.0195 | 0.0031 | 5.98 |
| 2 | 1.0031 ± 0.0020 | 1.1742 | 0.0171 | 0.0023 | 5.73 |
| 3 | 0.9979 ± 0.0023 | 1.1603 | 0.0165 | 0.0024 | 6.22 |
| 5 | 1.0010 ± 0.0029 | 1.1729 | 0.0183 | 0.0025 | 7.16 |
| 10 | 0.9995 ± 0.0040 | 1.1627 | 0.0168 | 0.0024 | 4.60 |
| 20 | 1.0000 ± 0.0052 | 1.1595 | 0.0157 | 0.0022 | 4.20 |
| 40 | 0.9982 ± 0.0076 | 1.1680 | 0.0183 | 0.0034 | 5.00 |

[numerical] For the cube, ∫ρ²/|U| ≈ 1.16–1.18 for all tested n (the n = 1 value is (8 − π²/3)/4 = 1.1775), far below the bound A_K² of
Lemma D1, and the tails E[(ρ − Λ)₊] do not grow with n. ρ is unbounded (D6), but its distribution looks essentially independent of n.
This suggests (not proved) that for cubes Lemma D1 holds with a small explicit constant without citing Bourgain's theorem.

`check_D2_1d.py` (output `check_D2_1d_out.txt`, 2 s) is a sanity check of Proposition D2 in dimension 1. It uses 60 random piecewise
power-type bumps, half with flat tops, on a grid of 1600 cells in [−4, 4], an exact discrete uncentered maximal function, and 10 levels each.
Levels where {Mf > t} reaches the edge of the grid are skipped, which leaves 478 levels; there ρ_U is given in closed form on each component
(D6 with n = 1). Results: max[∫(f−t)₊ρ − ∫(t−f)₊ρ] = −1.8·10⁻⁴ ≤ 0, and min ∫_{U∖E}ρ / (κ₁Φ(t)/t) = 2.46 ≥ 1 [numerical]. A first run that
did not skip the truncated levels "failed", because of the truncation, not the inequality.

## 7. Novelty remarks

- IJN (IMRN 2017, no. 8, 2464–2479) prove A(n,p,λ) > 1 with ε decaying exponentially in n and say so explicitly; the paper (v3, Theorem DF)
  gives n-free bounds only for p < 2 (more precisely p < 1/(1 − κ_n)) and lists the case p ≥ 2 as open (Open Problem 2, which also says
  "as far as we know, there is no lower bound independent of n" for p > 2). A quick web search (2026-12-10) found nothing more.
- New here, as far as we can tell: (1) the duality observation that the third-pass transport has overlap controlled in L^q by the
  *centred* maximal operator, because each S(c) is centred at its transport variable (Lemma D1); (2) the level-combination Lemma D3, which
  absorbs an error proportional to |{f > t}|; (3) Theorem D4 / D4(s), a dimension-free lower bound for the uncentered operator for every
  p > 1 and every symmetric convex body, with the structural form c_K − 1 ≥ κ_n^s/(κ_n^s + (4(p−1)‖M₀^K‖_s)^s). Each ingredient is
  elementary given the cited theorem, so a version may be folklore; the auditor should check the literature on reverse L^p
  inequalities for maximal operators (Lerner; Melas–Nikolidakis–Stavropoulos; works citing IJN) before the claim of novelty is made.
- The heavy input is Bourgain's dimension-free L² theorem; it is used as a black box, only through Lemma D1.

## 8. Remaining open items; the smallest missing lemmas

1. **(M2) with an absolute constant** (the sharp per-level form; paper Open Problem 2) remains open. By Proposition D7 the smallest
   missing lemma is: *(TSC_β) for every n, every open U ⊂ ℝⁿ with |U| < ∞, there is a Borel measure ν on bodies S ∈ 𝒦 with S ⊂ Ū and
   S ∩ (ℝⁿ∖U) ≠ ∅, such that 1 ≤ ψ_ν ≤ β a.e. on U, with β independent of n* (bodies meeting U^c have ⟨f⟩_S ≤ t when U = U_t; this gives
   (M2) with c = 1/β and c_K(n,p,1) ≥ 1 + 1/(β(p−1))).
   Evidence for: n = 1 (the closed components of U, β = 1); U a slab or an open cube (a tiling by cubes touching ∂U, resp. the closed
   cube itself, β = 1); Lemma D1 gives the L² form of (TSC) with constant A_K/κ_n for the canonical average, and the numerics show that its
   distribution is n-stable for the cube.
   Evidence against / difficulty: Besicovitch selection costs B(n) ≥ 2ⁿ for cubes; the canonical average is unbounded near flat pieces
   of ∂U (D6), so a proof needs a selection adapted to ∂U; already for boxes with incommensurable sides a tiling by cubes touching ∂U
   overlaps, and we did not determine the best β there. A measure as in (TSC_β) has coverage ≥ 1 on U and mass ∫ψ_ν ≤ β|U|, so it is a
   pointwise-overlap strengthening of the covering problem behind C^cov_n (paper Problem 1). We did not find a counterexample.
2. **λ < 1** (question (b)): not addressed; the method needs S ⊂ Ū (Remark D8(1)).
3. **The decay in p.** D4(s) gives c_K − 1 ≳ (p−1)^{−s}, s > 1 for balls and cubes; the (M2) rate (p−1)^{−1} needs item 1. Sharp
   constants not chased (owner directive).
4. **(M1)** (a kernel with coverage κ > ½ uniformly in n; paper Problem 1): not addressed.

## 9. Ledger

| Item | Statement | Status | Depends on |
|---|---|---|---|
| D1 | ∫ρ_U^q ≤ A^q|U| if ‖M₀^K‖_{q'} ≤ A; ∫_U(ρ_U − Λ)₊ ≤ A^q|U|/Λ^{q−1} | [proved] | T1 (paper lem:transport) |
| cited | ‖M₀^K‖_{L²} ≤ A₀ absolute, all n, all symmetric K (Bourgain, Amer. J. Math. 108 (1986)) | published theorem | — |
| D2 | κ_nΦ(t)/t ≤ ∫_{U∖E}ρ ≤ ΛD + (A_K²/Λ)(φ + D) | [proved] | D1, T1–T3 |
| D3 | levels with Φ ≥ ηtφ carry ≥ J/2 if η(p−1) ≤ ½ | [proved] | — |
| D4 | ‖M₁f‖_p^p ≥ (1 + κ_n²/(κ_n² + 16(p−1)²A_K²))‖f‖_p^p | [proved] | D2, D3, T4 |
| D5 | c_K(n,p,1) ≥ 1 + 1/(1 + 64A₀²(p−1)²); ε* ≥ 1/(66A₀²p³): question (a) answered for all p, all K | [proved] | D4 + Bourgain 1986 |
| D4(s), D5(s) | c_K − 1 ≥ κ_n^s/(κ_n^s + (4(p−1)A_{K,s})^s); balls/cubes: ≳_s (p−1)^{−s} for every s > 1 | [proved] | D1, D3 + Stein / Bourgain 2014 / Carbery |
| D6 | slab-type U: ρ = ½log(1/(y₁(1−y₁))), unbounded | [proved], [numerical] check | — |
| D7 | two-sided coverage (TSC_β) ⟹ (M2) with c = 1/β ⟹ c_K ≥ 1 + 1/(β(p−1)) | [proved], known in substance (IJN §2) | — |
| D8 | λ < 1 not covered; M₀ only as an upper bound | [proved] (remarks) | — |
| §6 | cube coverage, n ≤ 40: E[ρ] ≈ 1, E[ρ²] ≈ 1.17, tails n-stable | [numerical] | `code_D/cube_coverage.py` |
| §6 | 1D check of D2 on 478 levels: transport inequality ≤ −1.8·10⁻⁴, D2 ratio ≥ 2.46 | [numerical] | `code_D/check_D2_1d.py` |
| open | (M2) with absolute c, i.e. (TSC_β) with β free of n | [open] | — |
| open | λ < 1; sharp constants; (M1) | [open] | — |
