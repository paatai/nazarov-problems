Curated by Paata Ivanisvili

# Independent blind reconstruction of `blind_statements_A2.md` (constant projections and constant central hyperplane sections in R^d)

* Statements file: md5 `8d5873e8c4ff367c4cfebd66435a5a4f`, read 08:51 PT, 22 December 2026, after `blind_reconstruction_A.md` ("report A" below) was finished.
* Level 1: no hints file and no other file of the folder was opened.
* Code in `code_blind_A2/`.

## 0. Verdicts

| statement | verdict | remarks |
|---|---|---|
| Claim 5 (3 ≤ d ≤ 6, no further hypothesis) | VALID | section 3 (max w ≥ ((d−1)/(d+1))²) together with section 9 of report A (max w smaller). An explicit iteration with rigorous interval arithmetic for one parameter, the quotient c of the two constants: 9, 11, 14, 17 parameter intervals for d = 3, 4, 5, 6. For d = 3 this is a second proof of Claim 2 of report A, independent of sections 4–7 there |
| Claim 6 (d ≥ 7, inner ball with relative section volume ≥ 2/d) | VALID | section 2; the proof of report A, section 9, with the torsional rigidity of the hemisphere; by hand for d ≥ 60, rigorous interval check of an explicit inequality for 7 ≤ d ≤ 62 |

Addition: for d = 7 the hypothesis on the inner ball is not needed (proved with the program of section 3, see section 4), and numerically it is not needed for d ≤ 10; for large d my method needs a hypothesis of this kind.

## 1. What is used from report A

Everything in sections 1 and 9 of report A holds for all d ≥ 3 and for general convex bodies. I recall the notation (k = m = d−1, S = S^{d−1}): ρ^m = 1+w with w odd, w ∈ C^{1,1}; M = max w < 1; g = |∇w|/m; a_± = 1±w; s_± = g²/a_±²; H_± = h(n(±θ))^m = a_±(1+s_±)^{−m/2} ∈ [1−M,1+M]; f = density of the surface area measure, f_± = f(n(±θ)), t_± = f_±/H_±; f(n)+f(−n) = 2c, f ≤ 2c; b_± = a_±(1+(d/m)s_±); τ = c−1 ≥ 0, and τ = 0 only for the ball; ξ(θ) = H_+−f_+. Moreover

* (1.1) for a.e. n, with θ′ the point with n(θ′) = −n: f(n) ≤ h(n)^m+2τ+ξ(θ′) and w(θ′) ≥ 1−h(n)^m (proof of Lemma 6 (i));
* (1.2) with A_± := a_±(1+s_±)^{d/m} one has (det D_±)^{1/m} = A_±t_±^{−1/m}, tr D_± = m b_±∓Δw/m (proof of (9.1)), and by Minkowski's determinant inequality A_+t_+^{−1/m}+A_−t_−^{−1/m} ≤ 2(1+dg²/(1−w²))^{1/m};
* (1.3) with P = {w > 0}, |P| ≤ |S|/2: τ|S| = ∫_P e, e = √(a_+²+g²)+√(a_−²+g²)−2 ≤ g²/(1−w²).

**Torsion.** Let u be the torsion function of the hemisphere S_+ of S (−Δu = 1, u = 0 on the boundary) and τ_m := m·avg_{S_+}u. For a Lipschitz function v which vanishes outside P, |P| ≤ |S|/2, symmetrisation gives
  (∫_P v)² ≤ (|S|τ_m/(2m))∫_P|∇v|².  (1.4)
Expand the function 1 on S_+ in Dirichlet eigenfunctions; only the zonal harmonics of odd degree j occur, with eigenvalues j(j+m−1), so τ_m ≤ β_m+(1−β_m)m/(3(m+2)), where β_m = (m+1)(avg_{S_+}x₀)² is the part of the first one. avg_{S_+}x₀ = (2/m)/B(½,m/2) and B(½,m/2) = √πΓ(m/2)/Γ((m+1)/2) > √(2π/m), hence
  β_m < (2/π)(1+1/m), τ_m ≤ (1+2β_m)/3.  (1.5)
(Numerically τ_2 = 0.7726, τ_3 = 0.750, τ_6 = 0.724, τ_{199} = 0.694.)

## 2. Claim 6

Let M ≤ 1−2/d. In section 9.4 of report A replace the Faber–Krahn inequality by (1.4). The functions V, Z, Z̄ and the bound (9.5) for T remain the same. From ∫_P|∇V(w)|² ≤ mZ̄∫_P V(w) and (1.4), ∫_P|∇V(w)|² ≤ mZ̄²|S|τ_m/2, and then τ|S| = ∫_P e ≤ m^{−2}∫_P|∇V(w)|² gives
  **2τ ≤ τ_m Z̄²/m.**  (2.1)
So it is enough that τ_mZ̄² < 2τm for all τ ∈ (0,1) (τ ≤ M < 1 always), and by monotonicity only M = 1−2/d has to be considered.

**d ≥ 60, by hand.** Use the weight ω₁(x) = (1−x)^{−ϖ}, ϖ = (d²+1)/m². Section 9.5 of report A shows: if ν ≤ ½+2d/m² then Z̄² ≤ 4τρ_M^{2ϖ−1}, ρ_M = 1/(1−M) ≤ d/2. The condition holds: ν ≤ (d/m−½)log(6ρ_M^ϖ)/m+(d/(2m))(ρ_M^{2/m}−1), which for d = 60 is ≤ 0.047+0.063 and decreases in d. So
 τ_mZ̄²/(2τm) ≤ (2τ_m/m)(d/2)^{1+4d/m²} = τ_m·(d/(d−1))·(d/2)^{4d/(d−1)²}.
The product of the last two factors decreases for d ≥ 60, and for d = 60 it is < 1.2858; by (1.5) τ_m ≤ 0.7650 for m ≥ 59. The product is < 0.984 < 1. ∎

**7 ≤ d ≤ 62, by computer (rigorous).** `check_claim6.py` (interval arithmetic of mpmath) takes the weight ω₂ of report A, M = 1−2/d, an upper sum for τ_m, and proves τ_mZ̄² < 2τm for all τ ∈ (0,1]; output in `claim6_output.txt`. For τ → 0 the quotient is at most 0.975 (d = 7), 0.939 (d = 8), 0.915 (d = 9), 0.885 (d = 10), …, 0.77 (d = 20) including the discretisation error; in floating point it decreases when τ increases (the values near 0.985 in the output come from the choice of long τ-intervals).

Hence c = 1 and K is a ball with centre o. ∎

## 3. Claim 5, d = 3, 4, 5, 6

For M ≤ M_d := ((d−1)/(d+1))² the statement is proved in section 9 of report A. So let M ≥ M_d and τ > 0. The new points are: (a) the comparison lemma is iterated with the full determinant inequality (1.2); (b) M near 1 is possible only for certain τ.

### 3.1. Comparison, iterated

Let 𝒮(x) = ess sup{ξ(θ)⁺ : w(θ) ≥ x}, a non-increasing function on [−M,M]. By (1.1), and since f ≤ 2c,
  f_− ≤ H_−+y for all y ≥ min{2τ+𝒮(1−H_−), 2c−H_−}.  (3.1)
Put G₄ = A_++A_−−2(1+dg²/(1−w²))^{1/m}. By Bernoulli's inequality G₄ ≥ 0. (1.2) reads
  A_+(t_+^{−1/m}−1) ≤ A_−(1−t_−^{−1/m})−G₄.
Let φ(v) = 1−(1+v)^{−1/m}, Φ(z) = 1−(1+z)^{−m}; both are increasing and concave and vanish at 0. Let z = t_+^{−1/m}−1, so ξ = H_+Φ(z). Since (H_+/A_+)(A_−/H_−) = q := ((1+s_−)/(1+s_+))^{d/m+m/2},
  mH_+z ≤ E := q·y·[mφ(v)/v]−mG₄(1+s_+)^{−(d/m+m/2)}, v = y/H_−,
and therefore ξ ≤ 0 if E ≤ 0, and
  ξ ≤ H_+Φ(E/(mH_+)) if E > 0.  (3.2)
The right side is increasing in E and in H_+, E is increasing in y, and mφ(v)/v ≤ 1 is decreasing in v.

**Lemma A.** If X is non-increasing and 𝒮 ≤ X on [−M,M], then 𝒮(x) ≤ (𝒯X)(x) := sup of the right side of (3.2) (0 if E ≤ 0) over all w ∈ [x,M] and all g ≥ 0 with H_± ≥ 1−M, where y = min{2τ+X(1−H_−), 2c−H_−}.

So, starting from the trivial bound 𝒮 ≤ 1+M, one may apply 𝒯 any number of times; every iterate is an upper bound of 𝒮. No continuity argument and no smallness of 𝒮 is needed.

### 3.2. Integral lemma

On P, by tr D_− ≥ m(det D_−)^{1/m}, (1.2) and (3.1),
  −Δw/m² ≤ b_−−A_−t_−^{−1/m} ≤ Λ := A_−φ(y/H_−)−(A_−−b_−), y = min{2τ+X(1−H_−), 2c−H_−}.

**Lemma B.** Let V: [0,M] → [0,∞), V(0) = 0, V′ piecewise linear with upward jumps only, V″ ≥ 0 on the pieces, V′(w) ≥ (1−w²)^{−1/2}, and m(V′(w)Λ(w,g)−V″(w)g²) ≤ Z̄ for all admissible (w,g). Then 2τ ≤ τ_mZ̄²/m.

*Proof.* |∇w|² = m²g², so −Δ(V(w)) = −V′Δw−V″|∇w|² ≤ mZ̄ (an upward jump of V′ only adds a negative measure; or smooth V′ near the jump: the condition holds for all intermediate values of V′ with a large V″). Hence ∫_P|∇V(w)|² ≤ mZ̄∫_P V(w), and (1.4) gives ∫_P|∇V(w)|² ≤ mZ̄²|S|τ_m/2. By (1.3) e ≤ g²/(1−w²) ≤ |∇V(w)|²/m². So τ|S| ≤ Z̄²|S|τ_m/(2m). ∎

### 3.3. Relations between M and τ

Let θ₀ be a maximum point of w and t the angle from θ₀. As in report A, (4.2): K ⊂ {⟨x,θ₀⟩ ≥ −(1−M)^{1/m}} and w ≥ 1−(1−M)/cos^m t. Consequences:

* (l) K|θ₀^⊥ contains a ball: c ≥ l_d(M) := max_{0<u<1}(2−(1−M)/u^m)(1−u²)^{m/2} (u = cos t);
* (u) for u ⟂ θ₀, K|u^⊥ lies in the ball of radius (1+M)^{1/m}, cut at distance (1−M)^{1/m} from the centre: c ≤ u_d(M) := (1+M)[½+∫₀^Q(1−x²)^{(m−1)/2}dx/(2∫₀¹(1−x²)^{(m−1)/2}dx)], Q = ((1−M)/(1+M))^{1/m};
* (ψ) as in report A, (4.6): c−1 ≥ (1/I_m)[l(1−(1−M)/u₁^m)−∫₀^{u₁}(Σ−√(Σ²−m²l²))(1−u²)^{−1/2}du], Σ = (1−u²)^{(m−1)/2}, for all u₁ ∈ ((1−M)^{1/m},1), 0 ≤ ml ≤ Σ(u₁), I_m = ∫₀¹(1−u²)^{(m−2)/2}du. (Use 2(√(1+g²)−1) ≤ e, symmetrisation, and Σ(√(1+p²/m²)−1) ≥ lp−(Σ−√(Σ²−m²l²)).)

The bounds (l) and (ψ) are non-decreasing in M.

### 3.4. The computation

`verify_claim5.cpp` (interval arithmetic with outward rounding; roots are checked by multiplication) does the following for given d.

1. It computes an upper bound of τ for M ≥ M_d from (u), and covers this range of τ from above by intervals [τ₁,τ₂].
2. For each interval it determines M̄ such that (l), (u), (ψ) exclude all bodies with τ ∈ [τ₁,τ₂] and M ≥ M̄.
3. With τ = τ₂, M = M̄ it applies 𝒯 repeatedly to a function X which is constant on the cells of a grid (uniform in artanh w); on every cell of the (w,g)-region an upper bound of (3.2) is computed. G₄ is bounded below by its Taylor polynomial in g² (the terms of order 0 and 1 cancel exactly) or by direct evaluation. All quantities are monotone in τ and M, so the result holds for τ ∈ [τ₁,τ₂] and M ≤ M̄.
4. It constructs V, checks the hypothesis of Lemma B on every cell and checks τ_mZ̄² < 2τ₁m.
5. It stops when (ψ) at M = M_d is larger than τ₂; then all remaining bodies have M < M_d.

Result: **complete for d = 3, 4, 5, 6** (outputs `claim5_d3.txt`, …, `claim5_d6.txt`; grids 1600×280, 1000×240, 1600×280, 2400×320; between half a minute and three minutes on one core).

| d | number of intervals [τ₁,τ₂] | range of τ covered | largest M̄ | largest value of τ_mZ̄²/(2τ₁m) |
|---|---|---|---|---|
| 3 | 9 | [0.0016, 0.292] | 0.9231 | 0.988 |
| 4 | 11 | [0.00081, 0.501] | 0.9818 | 0.972 |
| 5 | 14 | [0.00042, 0.650] | 0.9966 | 0.976 |
| 6 | 17 | [0.0002, 0.756] | 0.9994 | 0.970 |

The values near 1 are caused by the choice of long intervals and by the discretisation; in floating point (`explore_all_M.py`) the quotient is ≤ 0.48 (d = 3), ≤ 0.40 (d = 4), ≤ 0.42 (d = 5), ≤ 0.47 (d = 6) for all possible (M,τ). For smaller τ (ψ) gives M < M_d.

So τ > 0 is impossible, c = 1 and K is a ball with centre o. ∎

## 4. Remarks

1. *Claim 6 without the inner ball.* The method of section 3 can be applied for every fixed d. In floating point (`explore_all_M.py`) the quotient τ_mZ̄²/(2τm) stays below 1 for all possible M if 7 ≤ d ≤ 10 (largest values about 0.5 for d = 7, 8 and 0.9 for d = 10), so for these d I expect the statement without any hypothesis on an inner ball. **For d = 7 this is proved:** `verify_claim5.cpp` is complete also for d = 7 (18 intervals, grid 3600×400, output `dim7_all_M.txt`), so for d = 7 the hypothesis on the inner ball can be omitted. For d = 20 the quotient exceeds 1 for M near 0.999: for large d bodies with a thin spike (M near 1, τ very small) are not excluded by this method, and a hypothesis as in Claim 6 (or a localised version of Lemma B) is needed.
2. *The constant 2/d.* For the argument of section 2 the exact threshold is, in floating point, 1−M ≥ 1.95/d (d = 7), 1.81/d (d = 10), 1.46/d (d = 20), 1.12/d (d = 50).
3. *Report A, Claim 1.* The announcement of this task mentioned a proof of the statement on equal chords (Claim 1 of `blind_statements_A.md`) without a computer. The statements file A2 does not contain it, and I did not find such a proof. What I can say: the analogues of Lemmas A and B for k = 1, d = 3 are f_− ≤ 2h_−−1+2τ+𝒮(1−h_−), 𝒮(x) = ess sup{(2h_+−1−f_+)⁺ : φ ≥ x}, and −ΔV(φ) ≤ Z̄, V(0) = 0, V′ ≥ 1 ⇒ 2τ ≤ (4log²2−6log2+3)Z̄² = 0.7629 Z̄² (from e ≤ 2φ²+|∇φ|² and V(φ)* ≤ Z̄u on the hemisphere, u = log(1+cos t)). In floating point V(φ) = φ is already sufficient for c ≤ 1.3 (quotient 0.763 for c → 1, 0.61 for c = 1.15, 0.82 for c = 1.3), and a better V for all c (at most 0.95). So a proof by hand would have to establish two explicit inequalities in two variables; I did not do this. The proof in report A is complete, but uses the computer.
4. The proofs use only: K convex, ρ^{d−1}(θ)+ρ^{d−1}(−θ) = const, S_K+S_{−K} = const·σ.

## 5. Log (Pacific times, 22 December 2026)

* 08:51 statements file read (report A was finished before).
* 08:57 Claim 6 checked for small d; 09:01–09:12 Claim 5 complete for d = 4, 5, 6 and 3.
* 09:21 d = 7 complete without the hypothesis on the inner ball; report closed.
* No other file of the folder was opened, no git command was used, no literature search beyond the one described in report A.
