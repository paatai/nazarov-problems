Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `cauchy-pv-zero-density`, problem N054

Read: the brief `blind_statements_A.md`, `targets/ROLES.md`, `problems/N054-*/problem.tex`, and published literature. Nothing else of the repository was opened.

## 0. Verdicts
| Claim | Verdict | How |
|---|---|---|
| **C1**, h = 0 | **VALID** | own complete proof, self-contained (Section 1): entropy inequality for smooth subharmonic functions + smearing at variable scale + gluing |
| **C1**, general h and U | **VALID** | same proof, no extra work (Section 1) |
| **C2** | **VALID** | C1 (with constants h) + Tolsa, GAFA 17 (2007), Theorem 1.1 (Section 2) |
| **C5** | **VALID** | own complete proof; imported: De Giorgi's structure theorem (Section 3) |
| **C3** | **VALID** | C2 + blow-up lemma (Section 4) |
| **C4** | **VALID** | reduction to C1 with general h + Tolsa's Theorem 1.1 (Section 5) |
| **C6** | **VALID** | Section 6 |
| **C7** | **VALID with one attribution** | C1, C2, C3 not found in print; the last part of C5 (uniqueness of the positive ν for given P/Q) is exactly Proposition 5.23 of Martínez-Finkelshtein–Rakhmanov (Section 7) |
| *Beyond the claims* | *additional result, complete proof, not audited* | C1 holds for **all finite complex measures** (Theorem A, 9.2), from a localized Radó theorem (Theorem R, 9.1: f continuous, ∂̄f a complex measure ⟹ ∂̄f does not charge {f=0}); C2 holds for complex measures of finite upper density (Theorem B, 9.3) |

Level of the reconstruction: 1 (statements only). No mathematical statement had to be corrected; the only change I ask for is the attribution in C7. In C4 the hypothesis on the phase is not needed for the last assertion (Section 9). Small points that a written proof must not skip are collected in Section 8. No forbidden file was opened
and no forbidden content was seen.

Notation. B(z,r) closed disc; C_tμ(z) = ∫_{|w−z|>t} dμ(w)/(z−w); θ(z,t) = μ(B(z,t))/t; dA = area. ∂̄(1/z) = πδ_0, so ∂̄(Cμ) = πμ. For real V, ∇V is read as
the complex number V_x + iV_y = 2∂̄V = conj(2∂V). For the logarithmic potential V = log|·| * μ: 2∂V = Cμ, ∇V = conj(Cμ), ΔV = 2πμ. All the functions t ↦ C_tμ(z), t ↦ θ(z,t) are
right-continuous, so suprema and limits in t may be taken over rational t; in particular all sets below are Borel.

---

## 1. Claim C1

### 1.1 Lemma 1 (entropy inequality)
**Lemma 1.** Let W ∈ C^∞(ℂ) be real, ΔW ≥ 0, and W(z) = a log|z| + b for |z| ≥ R_0, with a > 0. Put 2πλ = ΔW dA (a positive measure of mass a). Then log|∇W| ∈ L¹(λ) and

  ∫ log|∇W| dλ ≥ a log a − a + b − min W.  (1)

(In fact equality holds after adding ∫_{min W}^∞ (N(t) − 1) dt on the right, N(t) = number of components of {W < t}.)

*Proof.* Fix R > R_0 and T = a log R + b. By the maximum principle W < T in the open disc D_R = {|z|<R}, and W ≥ T outside it.

(i) *Divergence identity.* For κ > 0 let L_κ = ½ log(|∇W|² + κ²) and p_κ = |∇W|²/(|∇W|² + κ²). On the open set G = {∇W ≠ 0} let n = ∇W/|∇W| and k = div n. Then
k|∇W| = ΔW − ⟨D²W n, n⟩ = ⟨D²W τ, τ⟩ with τ ⊥ n, |τ| = 1; so k|∇W| is bounded on G ∩ D_R. As ∇L_κ = D²W∇W/(|∇W|²+κ²),

  div(L_κ∇W) = L_κΔW + p_κ(ΔW − k|∇W|) on G, and = L_κΔW on ℂ∖G (where p_κ = 0).

Integrate over D_R; on ∂D_R ∂_nW = |∇W| = a/R, L_κ ≥ log(a/R), and ∫_{D_R}ΔW = 2πa. Since 0 ≤ p_κ ≤ 1,

  ∫_{D_R} L_κ ΔW dA ≥ 2πa log(a/R) − 2πa + ∫_{D_R∩G} p_κ k|∇W| dA.

Let κ ↓ 0. On the right use dominated convergence (p_κ → 1 on G, k|∇W| bounded); on the left L_κ decreases to log|∇W|, is bounded above on D_R, and ΔW ≥ 0: monotone convergence. Hence

  ∫_{D_R} log|∇W| ΔW dA ≥ 2πa log(a/R) − 2πa + ∫_{D_R∩G} k|∇W| dA.  (2)

(ii) *Curvature term.* By the coarea formula ∫_{D_R∩G} k|∇W| dA = ∫_ℝ ( ∫_{{W=t}∩D_R∩G} k dH¹ ) dt. By Sard's theorem almost every t is a regular value. For t > T the set {W=t}∩D_R is empty; for t < min W too.
Let t ∈ (min W, T) be a regular value. Then {W = t} ⊂ D_R is a compact smooth 1-manifold, i.e. finitely many disjoint smooth Jordan curves, and it is the boundary of the bounded non-empty open set {W < t}. Let Ω be
one of the finitely many components of {W<t}.

*Ω is simply connected.* Otherwise ℂ∖Ω has a bounded component Q; Q is compact, ∂Q ⊂ ∂Ω ⊂ {W = t}. The maximum principle in the interior of Q gives W ≤ t on Q. The set Ω∪Q is connected and open (near a point x of ∂Ω
the set {W<t} is one side of a smooth arc and the other side belongs to ℂ∖Ω, hence to Q if x ∈ Q). So W ≤ t on the domain Ω∪Q with equality at the interior points x ∈ ∂Q; by the strong maximum principle W ≡ t on Ω∪Q,
contradiction with W<t on Ω.

So ∂Ω is one smooth Jordan curve, with outward unit normal n = ∇W/|∇W|. There k = div n = ⟨∂_τ n, τ⟩ (because ⟨∂_n n, n⟩ = 0) is the derivative of the angle of n with respect to arc length in the counterclockwise direction,
and ∫_{∂Ω} k dH¹ = 2π (Hopf's Umlaufsatz). Different components have disjoint boundaries (t is regular, exactly one side of each boundary arc is in {W<t}). So the inner integral is 2πN(t) ≥ 2π for a.e. t ∈ (min W, T), and

  ∫_{D_R∩G} k|∇W| dA ≥ 2π(T − min W) = 2π(a log R + b − min W).  (3)

(2) and (3) give (2π)^{−1}∫ log|∇W| ΔW dA ≥ a log(a/R) − a + a log R + b − min W, which is (1). log⁺|∇W| is bounded on the support of ΔW, so (1) also shows integrability. ∎

*Check.* Uniform measure on the unit disc: W = |z|²/2 inside, log|z| + ½ outside, a = 1, b = ½, min W = 0: both sides of (1) are −½. Numerics for random mixtures of Gaussians (`code_blind_A/entropy_check.py`,
output `entropy_check.out`) confirm (1), and also the identity with the term ∫(N(t)−1)dt, with an error of order 10⁻⁴ (the quadrature error).

### 1.2 Lemma 2 (smearing at variable scale)
Fix ψ ∈ C_c^∞(ℂ), ψ ≥ 0 radial, supp ψ ⊂ B(0,1), ∫ψ dA = 1; ψ_s(z) = s^{−2}ψ(z/s). By Newton's theorem (circular means of 1/(z−·)) the function k_s := C(ψ_s dA) is

  k_s(z) = M(|z|/s)/z, M(t) = ∫_{|ζ|<t} ψ dA ∈ [0,1], M(t) = 1 for t ≥ 1, M(t) ≤ ct².

Hence k_s(z) = 1/z if |z| ≥ s; |k_s(z)| ≤ 1/|z|; |k_s(z)| ≤ c_0/s for all z.

**Lemma 2.** Let μ be a finite positive measure, E ⊂ ℂ compact, and suppose S := sup_{e∈E} sup_{t>0} (|C_tμ(e)| + θ(e,t)) < ∞. Let d(w) = dist(w,E), 0<δ<1, Φ(w) = max(δ, d(w)/2),

  μ_δ(z) = ∫ ψ_{Φ(w)}(z − w) dμ(w), f_δ = C(μ_δ) = ∫ k_{Φ(w)}(z − w) dμ(w).

Then μ_δ ∈ C^∞(ℂ), μ_δ ≥ 0, ∫μ_δ dA = μ(ℂ), and with an absolute constant c (depending on ψ only): for every z ∈ ℂ, e ∈ E with |z−e| = d(z), and ρ = max(δ, d(z)),

  |f_δ(z) − C_{4ρ}μ(e)| ≤ c Σ_{k≥0} 2^{−k} θ(e, 2^{k+2}ρ).  (4)

In particular |f_δ| ≤ (1+2c)S on all of ℂ, for every δ.

*Proof.* Smoothness: Φ ≥ δ, so all z-derivatives of ψ_{Φ(w)}(z−w) are bounded uniformly in w. The formula for f_δ is Fubini (∫ψ_s(ζ−w)|z−ζ|^{−1}dA(ζ) ≤ c/s ≤ c/δ). For (4) split the integral at |w−e| = 4ρ.

*Near part, |w−e| ≤ 4ρ.* Here |k_{Φ(w)}(z−w)| ≤ c/ρ. If |z−w| ≥ ρ/4 this is |k_s(z)| ≤ 1/|z|. If |z−w| < ρ/4 and ρ = δ: Φ(w) ≥ δ = ρ. If |z−w| < ρ/4 and ρ = d(z): d(w) ≥ d(z) − ρ/4 = 3ρ/4, so Φ(w) ≥ 3ρ/8. In both
cases |k_{Φ(w)}| ≤ c_0/Φ(w) ≤ c/ρ. So the near part is at most (c/ρ)μ(B(e,4ρ)) = 4cθ(e,4ρ).

*Far part, |w−e| > 4ρ.* |z−w| ≥ |w−e| − ρ > ¾|w−e|, while d(w) ≤ |w−e| and ρ < |w−e|/4 give Φ(w) ≤ max(ρ, |w−e|/2) ≤ ½|w−e| < |z−w|. So k_{Φ(w)}(z−w) = 1/(z−w) exactly, and
|1/(z−w) − 1/(e−w)| = |z−e|/(|z−w||e−w|) ≤ (4/3)ρ/|w−e|². Hence the far part differs from C_{4ρ}μ(e) by at most
(4/3)ρ∫_{|w−e|>4ρ}|w−e|^{−2}dμ(w) ≤ (4/3)ρ Σ_{k≥0} μ(B(e,2^{k+3}ρ))/(2^{k+2}ρ)² ≤ c Σ_k 2^{−k}θ(e,2^{k+3}ρ). ∎

(No information on μ outside E is used: a point w ∉ E is smeared at the scale of its distance to E, so whatever μ does near w — atoms, infinite density, divergent C_tμ(w) — is invisible.)

### 1.3 Proof of C1 (general h; h = 0 is a special case)
Let N be the set in C1 for the open set U and the holomorphic function h. Suppose μ(N) > 0. U is a countable union of discs B(c,ρ) with B(c,4ρ) ⊂ U, so μ(N∩B(c,ρ)) > 0 for one of them. The hypotheses are invariant under
z ↦ (z−c)/ρ (h is replaced by ρh(c+ρ·)), so we may assume: **h is holomorphic near B(0,4) and μ(N∩B(0,1)) > 0.**

*Egorov.* On N the functions G_j(z) = sup_{0<t≤1/j}(|C_tμ(z) − h(z)| + θ(z,t)) tend to 0. So there is a compact E ⊂ N∩B(0,1) with μ(E) > 0 and

  ω(r) := sup_{e∈E} sup_{0<t≤r} (|C_tμ(e) − h(e)| + θ(e,t)) → 0 as r → 0.

For t ≥ r_0 we have |C_tμ| + θ(·,t) ≤ 2μ(ℂ)/r_0, so S < ∞ in Lemma 2. Let μ_δ, f_δ be as in Lemma 2 and g_δ = f_δ − h on B(0,3). Then

 (α) |g_δ| ≤ M_0 on B(0,3), with M_0 independent of δ (Lemma 2 and boundedness of h).
 (β) q(δ) := sup{|g_δ(z)| : d(z) ≤ δ} → 0 as δ → 0. Indeed ρ = δ in (4), so |f_δ(z) − h(e)| ≤ ω(4δ) + cΣ_k 2^{−k}θ(e,2^{k+2}δ) ≤ ω(4δ) + 2cω(√δ) + 8c√δ S (terms with 2^{k+2}δ ≤ √δ, resp. > √δ), and
  |h(z) − h(e)| ≤ Cδ.

*Potential.* ∂̄g_δ = πμ_δ is real, so Re(g_δ dz) is a closed form on the disc B(0,3): d Re(g_δdz) = Re(∂̄g_δ dz̄∧dz) = Re(2iπμ_δ dA) = 0. So there is a real V ∈ C^∞ near B(0,3) (shrink 3 slightly if one wishes) with V(0) = 0, 2∂V = g_δ,
i.e. ∇V = conj(g_δ), ΔV = 4∂̄∂V = 2πμ_δ ≥ 0, and |V| ≤ 3M_0 on B(0,3).

*Gluing.* Let a = (3M_0+1)/log(5/4), Λ(z) = a log(|z|/2). Then Λ ≤ V − 1 for 0<|z| ≤ 8/5 and Λ ≥ V + 1 for 5/2 ≤ |z| ≤ 3. Let χ ∈ C^∞(ℝ) be convex and even with χ(t) = |t| for |t| ≥ 1 (mollify |t|); |χ'| ≤ 1. Put
W = ½(V + Λ + χ(V−Λ)) for 0<|z|≤3. Then W = V for |z| ≤ 8/5 and W = Λ for |z| ≥ 5/2, so W extends to a function in C^∞(ℂ), W = Λ for |z| ≥ 5/2. In the annulus
ΔW = ½[(1+χ')ΔV + (1−χ')ΔΛ + χ''|∇(V−Λ)|²] ≥ 0, and ∇W = ½[(1+χ')∇V + (1−χ')∇Λ] is a convex combination, so |∇W| ≤ M_1 := M_0 + a on ℂ (|∇Λ| = a/|z| ≤ a for |z| ≥ 8/5).

*Lower bound.* Lemma 1 with b = −a log 2 and min W ≤ W(0) = V(0) = 0, 2πλ = ΔW: ∫log|∇W|dλ ≥ a log a − a − a log 2 =: −K, **with K independent of δ.**

*Upper bound.* Let δ < 1/2 and E_δ = {d ≤ δ} ⊂ {|z| ≤ 3/2}. There λ = μ_δ dA and |∇W| = |g_δ| ≤ q(δ). A point w ∈ E is smeared at scale Φ(w) = δ inside B(w,δ) ⊂ E_δ, so λ(E_δ) ≥ μ(E). Since λ(ℂ) = a, as soon as q(δ) < 1,

  −K ≤ ∫ log|∇W| dλ ≤ μ(E) log q(δ) + a log⁺M_1.

As δ → 0 the right side tends to −∞ (q(δ) → 0, μ(E) > 0, a, M_1 fixed). Contradiction. So μ(N) = 0. ∎

Positivity of μ is used twice: the maximum principle (simply connected sublevel sets, N(t) ≥ 1 with no negative terms), and the sign of λ in the upper bound. No growth, curvature, or maximal function hypothesis is used, and no
imported theorem beyond the coarea formula, Sard's theorem, Hopf's Umlaufsatz and Egorov's theorem.

### 1.4 Attempts to refute C1 (what was tried, and why it fails)
1. *Continuous case.* If Cμ is continuous and vanishes on supp μ, then Cμ is holomorphic off its zero set, so Radó's theorem gives μ = 0. The dangerous case is a part E of μ on which Cμ = 0 while Cμ is wild near E.
2. *Exponent/Cantor type measures.* Measures of dimension in (1,2) or with density going to 0 slowly (tangent measures flat, H¹ on a line). Splitting a line of density θ into parallel lines of smaller density creates a field of size ≈ θ on
 the outer lines, which must be cancelled there by new mass. By Gauss' law the cancelling mass on the outer lines cannot be spread; the cheapest exact cancellation is by small arcs placed in a constant field F:
 (Cν + F)² = F²(z−p)/(z−q), dν = π^{−1}|F|√((p−x)/(x−q)) dx on [q,p] (suitable direction of [q,p]). On both sides |field|/|F| = √((p−x)/(x−q)), and the ν-average of log(|field|/|F|) is exactly 1 (Beta integral; ν(ℂ) = |F|(p−q)/2).
 So if a proportion m of the mass is moved, the average of log(density) is **conserved** at first order: log(1−m) ≈ −m on the main line, +1·m on the moved mass. This is what suggested the entropy inequality of Lemma 1: log(density) behaves like a
 submartingale, and a submartingale cannot go to −∞ on a set of positive measure unless its positive part explodes elsewhere.
3. *Letting the positive part explode elsewhere.* This is possible in principle for irregular μ (the complement of E may carry atoms or infinite densities). It is what Lemma 2 removes: outside E the measure is smeared at the scale of the distance
 to E, where the field is still bounded by the data on E.
4. *Fields h ≠ 0, non-compact supports, infinite logarithmic energy.* All local, removed by the gluing step.
I found no way around the argument.

---

## 2. Claim C2
**Imported theorem** (X. Tolsa, *Growth estimates for Cauchy integrals of measures and rectifiability*, GAFA 17 (2007), 605–643; numbering of the author's version): **Theorem 1.1.** *Let μ be a finite Radon measure on the complex plane and
E = {z ∈ supp μ : C_*μ(z) < ∞}. Then μ|E = μ_d + μ_r + μ_0, where μ_d = Σa_iδ_{z_i} (a_i>0), μ_r = Σ g_iH¹|Γ_i for some rectifiable curves Γ_i and non-negative g_i ∈ L¹(H¹|Γ_i), and μ_0 = Σσ_i, where the σ_i are measures with finite curvature
such that Θ_{σ_i}(z) = 0 for σ_i-a.e. z.* ("Radon measure" there = positive Radon measure; kernel 1/(ξ−z), which only changes a sign.)

**Proof of C2.** Suppose μ is finite, positive, without atoms, C(μ) exists μ-a.e. and has its values in a countable set {c_k} μ-a.e. (first case: only the value 0).
If lim C_εμ(z) exists, then C_*μ(z) < ∞ (for ε ≥ ε_0, |C_εμ(z)| ≤ μ(ℂ)/ε_0). So μ|E = μ in Theorem 1.1. No atoms: μ_d = 0. Let σ = σ_i. Since σ ≤ μ, σ = sμ with a Borel 0 ≤ s ≤ 1, and by the differentiation theorem for Radon measures
in the plane σ(B(z,r))/μ(B(z,r)) → s(z) > 0 for σ-a.e. z. So μ(B(z,r))/r = [μ(B(z,r))/σ(B(z,r))]·[σ(B(z,r))/r] → 0 for σ-a.e. z: **μ itself** has zero linear density σ-a.e. By C1 with U = ℂ and the constant function h = c_k, the set where
μ has zero linear density and C(μ) = c_k is μ-null for each k. So σ is carried by a μ-null set, σ = 0. Hence μ = μ_r. ∎

*Consequences.* If μ is purely unrectifiable, μ(Γ) = 0 for each rectifiable curve, so μ = 0. If μ(B(z,r)) = o(r) μ-a.e., then μ = 0 by C1 alone (no imported theorem needed; atoms are excluded automatically).

---

## 3. Claim C5
Let f = Cν ∈ L^p_loc, p<2; ∂̄f = πν. We use: for a finite complex measure σ, ∫_{B(z,r)}|Cσ|dA ≤ 2πr|σ|(ℂ) (5) (the integral of 1/|ζ−w| over a disc of radius r is maximal for w = centre).

### 3.1 (i) ⇒ (ii)
*Step 1: f² is holomorphic off F.* Let D be an open disc with closure in ℂ∖F and χ ∈ C_c^∞(ℂ∖F), χ = 1 near the closure of D. For a.e. ζ ∈ D both ∫d|ν|(w)/|ζ−w| and ∫_{supp χ}C_*ν(w)d|ν|(w)/|ζ−w| are finite, because |ν| and
1_{supp χ}C_*ν|ν| are finite measures. Fix such ζ, and φ(z) = χ(z)/(ζ−z). By antisymmetry, for ε>0 (absolute convergence: |φ|/ε ∈ L¹(|ν|)),

  2∫φ C_εν dν = ∬_{|z−w|>ε} (φ(z)−φ(w))/(z−w) dν(z)dν(w), and for z ≠ w:
  (φ(z)−φ(w))/(z−w) = χ(z)/((ζ−z)(ζ−w)) + (χ(z)−χ(w))/(z−w) · 1/(ζ−w).

Let ε → 0. The left side tends to 0 by dominated convergence (majorant |φ|C_*ν ∈ L¹(|ν|)). The integrand on the right is dominated by ‖χ‖_∞/(|ζ−z||ζ−w|) + Lip(χ)/|ζ−w| ∈ L¹(|ν|×|ν|), and the diagonal is |ν|×|ν|-null since ν has no atoms. So

  0 = C(χν)(ζ) f(ζ) + C(Gν)(ζ), G(w) = ∫(χ(z)−χ(w))/(z−w) dν(z) (bounded).  (6)

Let p = C((1−χ)ν), holomorphic near the closure of D. For w ∈ D, G(w) = ∫(χ(z)−1)/(z−w)dν(z) = p(w). On D: C(χν) = f − p; and C(Gν) = C(1_D pν) + hol., with C(1_D pν)(ζ) = p(ζ)C(1_Dν)(ζ) − ∫_D (p(ζ)−p(w))/(ζ−w) dν(w)
= p(ζ)f(ζ) + hol. ("hol." = a function holomorphic in D). So (6) reads f² = hol. a.e. in D. Hence there is Ψ holomorphic in ℂ∖F with f² = Ψ a.e.

*Step 2: singularities.* |Ψ|^{1/2} is subharmonic in ℂ∖F and equals |f| a.e. Let a ∈ F, |z−a| = s small, R fixed. By the mean value inequality on B(z,s/2) ⊂ B(a,2s) and (5) for ν|B(a,R) (the rest has a bounded Cauchy transform near a):
|Ψ(z)|^{1/2} ≤ (4/πs²)∫_{B(a,2s)}|f|dA ≤ C|ν|(B(a,R))/s + C_R. Since ν has no atom at a, |z−a|²|Ψ(z)| → 0 as z → a: at most a simple pole. For |z| = s large, |Ψ(z)|^{1/2} ≤ (4/πs²)·2π(s/2)|ν|(ℂ) = 4|ν|(ℂ)/s. So P := QΨ is entire and
O(|z|^{n−2}): a polynomial of degree ≤ n−2, and P = 0 if n ≤ 1. ∎

### 3.2 (ii) ⇒ (i), the bound for C_*ν, and the structure
If P = 0 then f = 0 a.e. and ν = π^{−1}∂̄f = 0. Let P ≠ 0 (so n ≥ 2). Partial fractions (simple roots, deg P < n): P/Q = Σc_k/(z−a_k), so |f| ≤ Σ|c_k|^{1/2}|z−a_k|^{−1/2} a.e.

*Circular means.* For every z and a.e. ε > 0: **C_εν(z) = (1/2π)∫_0^{2π} f(z+εe^{iθ})dθ** (7). Indeed the mean of 1/(·−w) over the circle |ζ−z| = ε is 1/(z−w) if |w−z|>ε and 0 if |w−z|<ε; Fubini is justified for a.e. ε since
∫_{B(z,R)}∫|ζ−w|^{−1}d|ν|(w)dA(ζ) < ∞, and all but countably many circles are |ν|-null. The mean of |·−a|^{−1/2} over a circle of centre z and radius ε is ≤ c|z−a|^{−1/2}: for ε ≤ |z−a|/2 trivial; for ε > |z−a|/2 it is ≤ cε^{−1/2},
because the part of the circle at distance < tε from a has measure ≤ ct. So |C_εν(z)| ≤ cΣ_k|z−a_k|^{−1/2} for a.e. ε, hence for all ε by right-continuity:

  **C_*ν(z) ≤ c Σ_k |z−a_k|^{−1/2} for every z ∉ F**, and ∫_K C_*ν d|ν| < ∞ for K ⊂ ℂ∖F compact.

*Structure.* Let D be an open disc with closure in ℂ∖(F∪{P=0}). There P/Q = g², g holomorphic and zero-free near the closure of D, and σ := f/g = ±1 a.e. in D, ∂̄σ = πν/g. Since σ is real, ∂_xσ = 2Re ∂̄σ and ∂_yσ = 2Im ∂̄σ are finite measures. So
A = {σ=1} has finite perimeter in D, σ = 2·1_A − 1. De Giorgi's theorem (e.g. Ambrosio–Fusco–Pallara, *Functions of bounded variation and free discontinuity problems*, Theorem 3.59: for a set A of finite perimeter in D, |D1_A| = H¹⌞∂*A, the reduced boundary
∂*A is countably 1-rectifiable, D1_A = n|D1_A| with n(x) the inner unit normal, and at each x ∈ ∂*A the sets (A−x)/r converge in L¹_loc to {Re(ζ n̄)>0}, the measures r^{−1}|D1_A|(x+r·) converge weakly to H¹⌞{Re(ζn̄)=0}) gives

  ν⌞D = π^{−1} g n H¹⌞∂*A, |ν|⌞D = π^{−1}|g| H¹⌞∂*A.

F∪{P=0} is finite and |ν|-null, so |ν| ≪ H¹ on a countably 1-rectifiable set.

*Principal values.* Let x ∈ ∂*A∩D. Averaging 1/(ζ−w) in ζ over B(x,r) gives 1/(x−w) for |w−x|>r and conj(x−w)/r² for |w−x| ≤ r, so

  C_rν(x) = |B(x,r)|^{−1}∫_{B(x,r)} f dA + ∫_{|η|≤1} η̄ dν_{x,r}(η), ν_{x,r}(·) = r^{−1}ν(x+r·).

As r → 0 the first term tends to the mean over B(0,1) of g(x)sgn Re(ζn̄), which is 0; ν_{x,r} → π^{−1}g(x)n H¹⌞{Re(ηn̄)=0} weakly, with weak convergence of the total variations, and the limit does not charge |η|=1, so the second term
tends to a multiple of ∫_{−1}^{1}t dt = 0. So C(ν)(x) exists and is 0 at |ν|-a.e. point. This proves (i). ∎

### 3.3 The remaining assertions
*Description of all solutions.* If ν satisfies (ii), s = Cν has s² = P/Q a.e., ∂̄s = πν. Conversely let s be measurable, s² = P/Q a.e. (so s ∈ L¹_loc) with ∂̄s = πν, ν a finite measure. Then s − Cν is entire (Weyl), and R^{−2}∫_{B(0,R)}|s−Cν|dA → 0 since
s = O(1/|z|) at ∞ (deg P ≤ n−2) and by (5). So s = Cν a.e. Moreover ν has no atoms: r^{−1}∫_{B(a,r)}|Cν − ν({a})/(ζ−a)|dA → 0 as r→0 by (5), while r^{−1}∫_{B(a,r)}|s|dA → 0 because s = O(Σ|z−a_k|^{−1/2}); so 2π|ν({a})| = 0. So ν is one of the measures
in (ii). If n ≤ 1 then P = 0 and ν = 0.

*Uniqueness for positive, compactly supported ν.* Let ν_1, ν_2 be two such measures, non-zero, with (Cν_1)² = (Cν_2)² = P/Q a.e. Let U_i = log|·|*ν_i, f_i = Cν_i = 2∂U_i. Near ∞, f_i is holomorphic, f_i = m_i/z + O(z^{−2}), m_i = ν_i(ℂ)>0, and
f_1 = ±f_2; so m_1 = m_2, f_1 = f_2 there, and U_1 − U_2 is constant there, equal to its limit 0. The U_i are in W^{1,3}_loc, hence continuous. Let W = max(U_1,U_2): subharmonic, ∇W ∈ {∇U_1,∇U_2} a.e., and ∇U_2 = ±∇U_1 a.e. Let v = W − U_1 ≥ 0, continuous with
compact support. A.e. ∇v = 0 or ∇v = 2∇W, so ∇v·∇W = ½|∇v|². Therefore ½∫|∇v|²dA = ∫∇v·∇W dA = −∫v d(ΔW) ≤ 0, v = 0, U_2 ≤ U_1. By symmetry U_1 = U_2, ν_1 = ν_2. ∎

*n = 2.* P = c ≠ 0 is a constant and c = m² > 0, m = ν(ℂ), from the behaviour at ∞. The arcsine probability measure ω of [a_1,a_2] has (Cω)² = 1/((z−a_1)(z−a_2)), so mω is a positive solution, and ν = mω by uniqueness. ∎

---

## 4. Claim C3
**Lemma 3 (blow-up).** Let μ = gH¹|E, E countably 1-rectifiable, 0<g∈L¹(H¹|E). For μ-a.e. x there is a unit vector τ such that μ_{x,r}(·) := r^{−1}μ(x+r·) → g(x)H¹|ℝτ weakly as r→0 (T). At every x where (T) holds, with n = iτ,

  ‖ (Cμ)(x+r·) − C_rμ(x) − πg(x) n̄ sgn Re(· n̄) ‖_{L¹(B(0,1))} → 0 as r → 0.  (8)

*Proof.* (T): up to an H¹-null set E is covered by countably many embedded C¹ arcs S. For H¹-a.e. x ∈ E∩S: x is a Lebesgue point of g1_E for H¹|S; μ(B(x,r)∖S) = o(r) (a finite measure which does not charge S has zero upper linear density at H¹-a.e. point of S);
and H¹|S blows up to H¹|ℝτ, τ the tangent. This gives (T). In particular μ(B(x,r))/(2r) → g(x) and S_x := sup_r μ(B(x,r))/r < ∞.

Let M>2, |ζ|<1. The part |w−x|>Mr of (Cμ)(x+rζ) differs from C_{Mr}μ(x) by at most 2r∫_{|w−x|>Mr}|w−x|^{−2}dμ ≤ cS_x/M. The part |w−x|≤Mr is C(μ_{x,r}|B(0,M))(ζ). The map η ↦ 1/(·−η) ∈ L¹(B(0,1)) is norm-continuous, so on bounded sets of
measures on B(0,M) the Cauchy transform is continuous from the weak topology to the norm of L¹(B(0,1)); the circle |η|=M is null for the limit measure; so this part tends in L¹(B(0,1)) to g(x)T_M, T_M(ζ) = ∫_{−M}^{M}dt/(ζ−tτ). Also
C_{Mr}μ(x) − C_rμ(x) = ∫_{1<|η|≤M}η^{−1}dμ_{x,r}(η) → g(x)∫_{1<|t|≤M}dt/(tτ) = 0. Finally, with ζ = τξ, T_M(ζ) = τ̄ log((ξ+M)/(ξ−M)) = −iπτ̄ sgn(Im ξ) + O(1/M) on |ξ|<1, and n̄ = −iτ̄, Re(ζn̄) = Im ξ, so T_M = πn̄ sgn Re(ζn̄) + O(1/M).
Let r → 0, then M → ∞. ∎

**Proof of C3.** Conjugating (8): ∇U(x+rζ) = conj(C_rμ(x)) + πg(x) n sgn Re(ζn̄) + o(1) in L¹(B(0,1)) (9).
(a)⇒(b): by C2, μ = gH¹|E with E countably 1-rectifiable (g = Σ_i 1_{Γ_i}g_i on ∪Γ_i, E = {g>0}). At μ-a.e. x both (T) and C_rμ(x)→0 hold, and (9) gives the convergence with V_± = ±πg(x)n.
(b)⇒(a): at μ-a.e. x (T) and the convergence in (b) hold. On each half disc (9) gives conj(C_rμ(x)) → V_+ − πg(x)n and → V_− + πg(x)n. So C_rμ(x) converges, and twice the conjugate of the limit is V_+ + V_− = 0. So C(μ)(x) = 0 and V_± = ±πg(x)n. ∎
((9) shows more: at a point where (T) holds, C(μ)(x) exists iff the blow-ups of ∇U converge, and C(μ)(x) = conj((V_+ + V_−)/2).)

---

## 5. Claim C4
Let D be an open disc as in the claim (centred at a given point), ν|D = hμ, μ ≥ 0 finite and carried by D (extended by 0), h holomorphic and zero-free near the closure of D. Then |ν| and μ are mutually absolutely continuous on D with densities bounded above and below, and μ has no atoms. For
z ∈ D let K(z,w) = (h(z)−h(w))/(z−w), K(z,z) = h'(z): bounded on D×D, holomorphic in z. Since h(w)/(z−w) = h(z)/(z−w) − K(z,w), for 0<ε<dist(z,∂D):

  C_εν(z) = h(z)C_εμ(z) − ∫_{D∖B(z,ε)}K(z,w)dμ(w) + q_1(z), q_1 = C(ν|D^c), holomorphic in D.

As ε→0 the integral tends to q_2(z) = ∫_D K(z,w)dμ(w), holomorphic in D (no atom at z). So for z ∈ D, C(ν)(z) exists iff C(μ)(z) does, and C(ν)(z) = 0 iff C(μ)(z) = H(z) := (q_2(z)−q_1(z))/h(z), **holomorphic in D**.
So C(μ) = H μ-a.e. in D. By C1 with U = D and this H, the points of D of zero linear density for μ form a μ-null set. If |ν| has zero linear density |ν|-a.e., so has μ in D, hence μ = 0, ν|D = 0, and ν = 0 (cover ℂ by countably many D).
In general C_*μ<∞ μ-a.e., so Tolsa's Theorem 1.1 applies to μ; μ_d = 0, μ_0 = 0 as in Section 2, so μ = Σg_iH¹|Γ_i, and ν|D = hμ is absolutely continuous with respect to arc length on countably many rectifiable curves. Cover ℂ by countably many D. ∎

---

## 6. Claim C6
f = Cμ = (z²−1)^{−1/2} off [−1,1] (branch ~1/z). For x ∈ (−1,1) the boundary values from the two sides are ∓i(1−x²)^{−1/2}; by (7) C_εμ(x) is the mean of f over the circle of radius ε and centre x, which tends to the mean of the two boundary values, 0.
So C(μ) = 0 on (−1,1), i.e. μ-a.e., μ has no atoms, and lim μ(B(x,r))/r = 2π^{−1}(1−x²)^{−1/2} > 0. So the conclusion of C1 fails without the density hypothesis (h = 0, U = ℂ). ∎

---

## 7. Claim C7 (literature)
Searches (Dec 21, 2026): citation lists of Tolsa–Verdera 2006, Melnikov–Poltoratski–Volberg 2008, Tolsa GAFA 2007 and Rodiac 2016, and web/arXiv searches for "Cauchy transform/principal value vanishes a.e.", "zero linear density", "reflectionless",
"critical set of a potential / Laplacian measure", "Hopf differential + measure". **I found neither C1, nor C2 without a density assumption, nor C3 in print.** What is known, precisely:

*Around C1.*
- Tolsa–Verdera (Ann. Acad. Sci. Fenn. Math. 31 (2006)): Theorem 1: μ = f dA, f ∈ L¹ complex, C(μ) = 0 a.e. on {f≠0} ⟹ f = 0. Theorem 2: μ ≥ 0, c²(μ)<∞, ∫(M_1μ)²dμ<∞ ⟹ ‖C(μ)‖² = (π²/3)∫θ²dμ + c²(μ)/6, hence uniqueness. Page 480: if C(μ) is continuous
 and supp μ compact, then C(μ) = 0 on supp μ implies μ = 0 (maximum principle).
- Melnikov–Poltoratski–Volberg (arXiv:0704.0621): Theorem 2.1 (complex, no atoms, C_*μ ∈ L¹(|μ|), C(μ)=0 μ-a.e. ⟹ μ=0), Theorem 2.3 (same with C_εμ → 0 in L¹(|μ|)), Corollary 4.4 ({C(μ)=0} is null for the absolutely continuous part of μ).
 C1 removes the maximal function hypothesis for positive measures, and is local (any part of μ, any holomorphic value h).
- *Harmonic measure.* If U is constant on supp μ (μ = harmonic/equilibrium measure) the conclusion of C1 follows from T. Wolff, *Plane harmonic measures live on sets of σ-finite length*, Ark. Mat. 31 (1993). The identity (1/2π)∫_{∂Ω}∂_ng log|∇g| ds = Σg(ξ_k) + γ_K
 (ξ_k the critical points of the Green function g) behind the Jones–Wolff theorem (Acta Math. 161 (1988)) is Lemma 1 for W = Green function; see Cufí–Tolsa–Verdera, arXiv:1809.08026, Section 1 and Section 7.3, where also the merging components of level sets are counted.
 I did not find Lemma 1 for general subharmonic W in print, but it is in the same circle of ideas and Jones–Wolff must be credited.

*Around C2.* P. Mattila (1995; quoted as Theorem 1.3 in Jones–Poltoratski, Ann. Acad. Sci. Fenn. Math. 29 (2004)), Jones–Poltoratski Theorem 1.4, Corollary 1.5, Tolsa (Proc. AMS 128 (2000)), Tolsa (GAFA 2007) Theorem 1.1, Corollary 1.2, Theorem 1.3: if C(μ) exists (or only
C_*μ<∞) μ-a.e., then μ = atoms + rectifiable part + part of zero density. Under the extra hypothesis Θ*_μ>0 μ-a.e. C2 is Tolsa's Corollary 1.2, for any values of C(μ). New in C2: the zero density part vanishes when C(μ) takes countably many values. (For μ = dA on a disc C(μ) = z̄
exists everywhere and the zero density part is everything, so some hypothesis on the values is needed.)

*Around C3.* For measures on finitely many analytic arcs, V_+ = −V_− is the S-property: Martínez-Finkelshtein–Rakhmanov (arXiv:0902.0193), Lemma 5.14, (5.30), Lemma 5.10. The blow-up formula (8) at points with an approximate tangent is standard. The equivalence for arbitrary positive
measures needs C2 and is not in print as far as I can tell.

*Around C5.* (i)⇒(ii) is a localization of MPV, Theorem 2.2 ((C μ)² = 2C(C(μ)μ) if C_*μ ∈ L¹(|μ|)); sets of finite perimeter are used in the same way in MPV Theorems 3.1, 3.2 (C(μ) = 1, resp. z, with C_*μ ∈ L¹). For **real** measures the structure under (ii) is known in a stronger form: MFR Lemma 5.5
(a modification of Bergkvist–Rullgård, Lemma 4): (Cμ+r)² = R rational ⟹ supp μ consists of trajectories of −R dz²; R. Rodiac, *Regularity properties of stationary harmonic functions whose Laplacian is a Radon measure*, SIAM J. Math. Anal. 48 (2016), Theorems 1.1–1.5
(μ ∈ H^{−1} real, (∂_zh)² holomorphic: complete local description by analytic curves). MFR Remark 5.11: A-critical measures satisfy C(μ)=0 μ-a.e. **The uniqueness statement at the end of C5 (positive ν is determined by P/Q) is exactly MFR Proposition 5.23**, so "close to" is too weak for this part: it must
be attributed (the short energy proof in 3.3 is independent of theirs). New in C5, as far as I can tell: complex measures, the exact equivalence with local integrability of C_*ν off F, and the pointwise bound.

*Related open question.* MFR Conjecture 5.13: every positive reflectionless μ of finite energy is A-critical for some polar set A. C1/C2 give the first step for all positive μ (rectifiability, absolute continuity), not the conjecture.

*Other recent papers seen, no overlap:* arXiv:2609.32179 (reflectionless measures in the sense of Jaye–Nazarov, growth hypotheses), arXiv:2608.17838 (oscillation of the density of harmonic measure at points of vanishing density).

## 8. Points that a written proof must not skip
1. In Tolsa's Theorem 1.1 the zero density is that of σ_i, not of μ. To apply C1 one needs zero density of μ at σ_i-a.e. point: differentiation of σ_i ≤ μ (Section 2).
2. In C5 (i)⇒(ii) f = Cν is a priori only in weak L²; f² ∈ L¹_loc is not known in advance. The argument must be done at fixed ζ (as in 3.1), not by testing ∂̄(f²).
3. In C5 the total variation |ν|(B(z,r)) need not be O(r) uniformly (sets of finite perimeter A can have large perimeter in small discs), so the bound for C_*ν must come from the circular mean formula (7), not from growth of |ν|.
4. In Lemma 1 the critical points of W may be degenerate or fill sets of positive area; the regularization κ and Sard's theorem take care of this. No Morse assumption is needed.

## 9. Beyond the claims: C1 holds for all complex measures
*This section is not part of C1–C7. It is an additional result found during the reconstruction, with a complete proof that uses C1 (positive measures, general h). It has not been audited by anybody else.*

### 9.1 Theorem R (localized Radó theorem)
**Theorem R.** Let Ω ⊂ ℂ be open, f ∈ C(Ω) and ∂̄f = πν in 𝒟'(Ω), where ν is a complex measure with locally finite variation. Then |ν|({f = 0}) = 0. (Apply it to f − h: ν does not charge {f = h} for h holomorphic in Ω.)

*Proof.* It suffices to show ν|E = 0 for each compact E ⊂ {f=0}. For a bounded open D ⊃ E with closure in Ω let 𝒫(D) = {ψ ∈ C_c^∞(D;ℂ) : Re ψ ≥ 0 in D, Re ψ ≥ 1 on E}, a non-empty convex set.

*Step 1. If g ∈ L^∞(D), |g| ≤ 1, and ∂̄(fg) = πμ in 𝒟'(D) with a positive Radon measure μ, then μ(E) = 0.* Let G = fg, E ⊂ D' ⋐ D, D' open, μ' = μ|D' (finite). H := C(μ') − G is holomorphic in D'. Let e ∈ E, m(r) = sup_{B(e,r)}|f| → 0. Testing ∂̄G = πμ with
a cut-off χ (= 1 on B(e,r), supported in B(e,2r), |∂̄χ| ≤ 1/r) gives πμ(B(e,r)) ≤ 4πr m(2r), so μ(B(e,r)) = o(r). The mean of 1/(·−w) over B(e,r) is 1/(e−w) for |w−e|>r and conj(e−w)/r² for |w−e|≤r, so
C_rμ'(e) = mean_{B(e,r)}(C(μ')) + O(μ'(B(e,r))/r) = mean_{B(e,r)}(H + G) + o(1) → H(e), because |mean G| ≤ m(r). So every e ∈ E belongs to the exceptional set of C1 for the positive measure μ', U = D' and the holomorphic function H. By C1, μ(E) = 0.

*Step 2 (duality). inf_{ψ∈𝒫(D)} ∫_D |f||∂̄ψ| dA = 0.* Suppose the infimum is α > 0. Then the convex set {f∂̄ψ : ψ ∈ 𝒫(D)} ⊂ L¹(D) does not meet the open ball of radius α, and by Hahn–Banach there is g ∈ L^∞(D), ‖g‖_∞ = 1, with −Re∫_D g f ∂̄ψ dA ≥ α for all ψ ∈ 𝒫(D).
In other words, T := ∂̄(fg) satisfies Re⟨T,ψ⟩ ≥ α on 𝒫(D). If ψ_0 ∈ C_c^∞(D) and Re ψ_0 ≥ 0, then ψ + tψ_0 ∈ 𝒫(D) for all t>0, so Re⟨T,ψ_0⟩ ≥ 0. Taking ψ_0 = ±iη, η real, ⟨T,η⟩ is real; taking ψ_0 = η ≥ 0, ⟨T,η⟩ ≥ 0. So T = πμ with a positive Radon measure μ,
and π∫η dμ ≥ α for all real η ∈ 𝒫(D); letting η decrease to 1_E, πμ(E) ≥ α > 0. This contradicts Step 1.

*Step 3 (bounded test functions).* Let D_j = {dist(·,E) < 1/j}, j large, and by Step 2 ψ_j ∈ 𝒫(D_j) with ∫|f||∂̄ψ_j|dA ≤ j^{−2}. The function Θ_j(w) = jw/(1+jw) is holomorphic for Re w > −1/j, Θ_j(0) = 0, and for Re w ≥ 0: |Θ_j(w)| ≤ 1,
|Θ_j'(w)| = j|1+jw|^{−2} ≤ j, |1−Θ_j(w)| = |1+jw|^{−1} ≤ (1+j Re w)^{−1}. So χ_j := Θ_j∘ψ_j ∈ C_c^∞(D_j), |χ_j| ≤ 1, |1−χ_j| ≤ 1/(1+j) on E, and ∂̄χ_j = Θ_j'(ψ_j)∂̄ψ_j gives ∫|f||∂̄χ_j|dA ≤ 1/j.

*Step 4.* For φ ∈ C_c^∞(Ω): π∫φχ_j dν = −∫f∂̄(φχ_j)dA = −∫fφ∂̄χ_j dA − ∫fχ_j∂̄φ dA. The first integral is ≤ ‖φ‖_∞/j, the second ≤ ‖∂̄φ‖_∞∫_{D_j}|f|dA → ‖∂̄φ‖_∞∫_E|f|dA = 0. On the left χ_j → 1_E everywhere, |χ_j| ≤ 1: the limit is π∫_Eφ dν.
So ∫_E φ dν = 0 for all φ, ν|E = 0. ∎

(For f = 0 ν-a.e. this is Radó's theorem. The positivity needed in Lemma 1 is created by the dual function g; the original ν is arbitrary.)

### 9.2 Theorem A (C1 for complex measures)
**Theorem A.** Let ν be a finite complex Borel measure on ℂ, U open, h holomorphic in U. The set N of z ∈ U such that |ν|(B(z,r)) = o(r), C(ν)(z) exists and C(ν)(z) = h(z) is |ν|-null. *In particular ν = 0 if |ν| has zero linear density |ν|-a.e. and C(ν) = 0 |ν|-a.e. (or C(ν) takes only
countably many values |ν|-a.e.).*

*Proof.* Suppose |ν|(N) > 0. Normalize as in 1.3: h holomorphic near B(0,4), E ⊂ N∩B(0,1) compact, |ν|(E)>0, ω(r) → 0 (θ defined with |ν|). Use Lemma 2 with δ = 0: d(w) = dist(w,E),

  ν_0 = ν|E + (∫_{ℂ∖E}ψ_{d(w)/2}(·−w)dν(w)) dA, f_0(z) = ∫_E dν(w)/(z−w) + ∫_{ℂ∖E}k_{d(w)/2}(z−w)dν(w) (principal values for z ∈ E).

The bumps live in ℂ∖E, so ν_0|E = ν|E; |ν_0|(ℂ) ≤ |ν|(ℂ); f_0 = C(ν_0) a.e. (Fubini), so ∂̄f_0 = πν_0. For z = e ∈ E: k_{d(w)/2}(e−w) = 1/(e−w) as d(w) ≤ |e−w|, so f_0(e) = C(ν)(e) = h(e). Off E f_0 is smooth, and the proof of (4) (only |ν| enters, ρ = d(z)>0) gives
|f_0(z) − C_{4ρ}ν(e)| ≤ cΣ_k 2^{−k}|ν|(B(e,2^{k+2}ρ))/(2^{k+2}ρ) for |z−e| = d(z). So f_0(z) − h(e) → 0 uniformly as d(z) → 0, and f_0 is **continuous on ℂ**. Theorem R for f = f_0 − h in {|z|<3} gives |ν|(E) = |ν_0|(E) = 0, a contradiction. ∎

*Consistency.* For ν = u dA, u ∈ L¹, |ν|(B(z,r)) = O(r²) a.e., so Theorem A contains Tolsa–Verdera, Theorem 1, and MPV, Corollary 4.4. *Consequence for C4:* its last assertion holds for every finite complex ν; the hypothesis on the phase is superfluous there.

### 9.3 Theorem B (structure for complex measures of finite upper density)
**Theorem B.** Let ν be a finite complex measure without atoms, C(ν) exists |ν|-a.e. and takes countably many values |ν|-a.e. (e.g. 0), and limsup_{r→0}|ν|(B(z,r))/r < ∞ for |ν|-a.e. z. Then |ν| is absolutely continuous with respect to H¹ restricted to a countable union of rectifiable curves.

*Proof.* By Theorem A |ν| is carried by the set F where C(ν) exists and 0 < limsup|ν|(B(z,r))/r < ∞. By the standard density theorems F is σ-finite for H¹ and |ν|⌞F ≪ H¹. Split F = F_r ∪ F_u into a countably rectifiable and a purely unrectifiable part and suppose |ν|(F_u)>0. Then there is a compact E ⊂ F_u with
|ν|(E)>0, H¹(E)<∞ and S = sup_{e∈E}sup_t(|C_tν(e)| + |ν|(B(e,t))/t) < ∞. By Lemma 2 (for ν; f_δ(z) = f_0(z) if δ ≤ d(z)/3) f_0 is bounded a.e., ∂̄f_0 = πν_0, ν_0|E = ν|E. Now repeat Steps 1–4 of 9.1 for f_0 with the weight |f| replaced by the constant 1:
*Step 1':* if |g| ≤ 1 in D and ∂̄g = πμ, μ ≥ 0, then μ(B(z,r)) ≤ Cr near E and, by averaging, C_*μ' is bounded on E. By Tolsa's Theorem 1.1, μ'|E = Σg_iH¹|Γ_i + Σσ_i (no atoms). The first part vanishes on the purely unrectifiable E; σ_i(E) = 0 since H¹(E)<∞ and σ_i has zero linear density. So μ(E) = 0.
*Steps 2, 3:* there are χ_j ∈ C_c^∞(D_j), |χ_j| ≤ 1, χ_j → 1_E everywhere, ∫|∂̄χ_j|dA → 0. *Step 4:* π∫φχ_jdν_0 = −∫f_0φ∂̄χ_j − ∫f_0χ_j∂̄φ → 0, because f_0 is bounded and E has area 0. So ν|E = 0, a contradiction. ∎

For positive ν the finiteness of the upper density follows from C_*ν<∞ (Tolsa 2007). For complex ν I do not know whether it can be removed; this is the only difference between C2 and its complex version.

### 9.4 Remarks
1. *Weaker density hypothesis in C1.* By Tolsa's Theorem 1.1, for positive μ, at μ-a.e. point where C(μ) exists the density exists and is 0, or positive and finite, or the point is an atom. So "zero linear density" in C1 may be replaced by liminf_{r→0}μ(B(z,r))/r = 0.
2. *Lemma 1 as an identity.* a log a − a + b − min W + ∫_{min W}^∞(N(t)−1)dt = ∫log|∇W|dλ (the only inequality in the proof is N ≥ 1; the set {∇W=0} carries no λ because D²W = 0 a.e. on it). For generic W the last integral is Σ(W(saddle) − W(minimum)) over the pairs given by merging of sublevel components.
3. *Shorter organization of all proofs.* In Step 1 of 9.1 the field G = fg satisfies |G| ≤ |f| with f continuous, so one can mollify at a constant scale instead of using Lemma 2. So the logical order Lemma 1 → Step 1 → Theorem R → (Lemma 2 with δ=0) → Theorem A proves C1 and its complex version together.
4. *Literature for Section 9 (quick search only).* Radó's theorem and variants (J. Král for harmonic functions; |∂̄f| ≤ K|f| off {f=0}, arXiv:0708.1726) concern the case ∂̄f = 0, or ∂̄f controlled by f, off {f=0}. I did not find Theorem R. For the divergence operator alone the analogous locality is false: G. Alberti, S. Bianchini, G. Crippa,
 *Structure of level sets and Sard-type properties of Lipschitz maps*, Ann. Sc. Norm. Super. Pisa (2013), Section 5 (bounded planar b with bounded divergence, div b ≠ 0 on {b=0}). There is no conflict: ∂̄f controls divergence and curl, and in their example the curl is not a measure and b is not continuous. A systematic search is needed before any claim of novelty.

## 10. Files
- `code_blind_A/entropy_check.py`, `entropy_check.out`: Lemma 1 for 8 random mixtures of Gaussians, with the exact count of merging sublevel components; agreement up to about 4·10⁻⁴.
- `code_blind_A/smearing_check.py`, `smearing_check.out`: estimate (4) of Lemma 2 for atomic measures with many atoms extremely close to E; the ratio of the two sides stays below 8 in all runs.
- `code_blind_A/duality_check.py`, `duality_check.out`: the minimization problem of Step 2 of Theorem R on generations n = 1, 2, 3 of a 4-corner Cantor set of dimension 1.32 (values at admissible test functions, so upper bounds). Quotient (complex test functions)/(real cut-offs) = 0.748, 0.715, 0.691;
 on a finer grid (385², n = 3, separate run) 0.626. The decrease is slow, as expected (Lemma 1 suggests a rate of order 1/n). This illustrates Step 2, it does not test it at large n.
- `code_blind_A/checks_C5_C3.py`, `checks_C5_C3.out`: a complex example (n=2, arcsine measure plus a circle) and a positive example (n=4, two intervals) for C5, principal values 0; signs and constants in C3.
Numerics are evidence only; no proof uses them.
