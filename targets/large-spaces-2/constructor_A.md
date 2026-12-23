Curated by Paata Ivanisvili

# Large spaces and the coefficient problem: duality, finite subsystems, U(T) (problems N141, N142, N139)

Target `large-spaces-2`, constructor A. Started 22:40 PT, main version complete 22:54 PT, Monday 21 December 2026. The claims were formulated by a colleague (21 December, 22:00 PT); this file contains complete proofs of all of them.
Source: F. L. Nazarov, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287 = [N97].

**STATUS: all claims of `blind_statements_A.md` are PROVED (Theorems 1, 1', 2–7, Corollary 1; Theorem 7 was added by the constructor); for the three questions of the sheets the result is PARTIAL.**
What is proved: the duality conjecture (N141) for every X that is isomorphic to a dual space Y* with Y 2-uniformly PL-convex (complex scalars) or 2-uniformly convex (real scalars); for every X if the dual condition holds hereditarily; for every X outside a set of indices
of arbitrarily small mass. Finite largeness implies largeness (N142) for the characters and every homogeneous Banach space on the circle, and, uniformly over suitable classes of systems, for all Bessel systems. The question on U(T) (N139) is equivalent to the same question for finite systems with a bound depending only on β.
Not claimed: N141 for every Banach space; N142 for a single general system; the finite problem for U(T).

---

## 1. Claims

**Setting.** (Ω, m) is a probability space, ‖·‖_2 the norm of L²(m), (f,ψ) = ∫fψ dm. A *Bessel system* is a finite or countable family (ψ_j) in L²(m) with ‖Σc_jψ_j‖_2 ≤ (Σ|c_j|²)^{1/2} for finitely supported complex (c_j). X is a Banach space,
X ⊂ L²(m) as a linear subspace, ‖f‖_2 ≤ ‖f‖_X. X is *C-large* for (ψ_j) if for all a_j ≥ 0 with Σa_j² ≤ 1 there is F ∈ X with ‖F‖_X ≤ C and |(F,ψ_j)| ≥ a_j for all j; *large* = C-large for some C. X is *finitely C-large* if every finite subsystem has the C-large property.
(D) with constant c > 0: for every finitely supported b_j ≥ 0 with Σb_j² = 1 there is f ∈ X, ‖f‖_X ≤ 1, with Σb_j|(f,ψ_j)| ≥ c.
𝕋 is the circle with normalized Lebesgue measure m. A *homogeneous Banach space on 𝕋* is a Banach space X ⊂ L²(𝕋), ‖f‖_2 ≤ ‖f‖_X, invariant under rotations, which act as isometries of X, with z ↦ f(z·) continuous from 𝕋 to X for all f ∈ X.
U(𝕋) is the space of f for which Σ_{k=n}^{m} f^(k)z^k converges uniformly as n → −∞, m → +∞, with ‖f‖_U = sup_{n≤m}‖Σ_{k=n}^m f^(k)z^k‖_∞.
A complex Banach space Y is *2-uniformly PL-convex with constant k > 0* if (1/2π)∫_0^{2π}‖z+e^{it}h‖²dt ≥ ‖z‖²+k‖h‖² for all z, h ∈ Y.

**Theorem 1.** Let Y be 2-uniformly PL-convex with constant k, (x_j) a finite or countable family in Y with ‖Σc_jx_j‖ ≤ M(Σ|c_j|²)^{1/2} for finitely supported complex (c_j), and ‖x_j‖ ≥ β > 0. Then for all a_j ≥ 0 with Σa_j² ≤ 1 there is y* ∈ Y*, ‖y*‖ ≤ 1, with |y*(x_j)| ≥ (kβ²/(2M))a_j for all j.

**Theorem 1'.** Let Y be a real Banach space with ‖(x+y)/2‖²+s‖(x−y)/2‖² ≤ (‖x‖²+‖y‖²)/2 for all x, y (s > 0). Under the same hypotheses with real c_j there is y* ∈ Y*, ‖y*‖ ≤ 1, with |y*(x_j)| ≥ (sβ²/M)a_j for all j.

**Corollary 1.** Let (ψ_j) be a Bessel system and J: X → Y* a linear bijection with ‖f‖_X/C_0 ≤ ‖Jf‖ ≤ C_0‖f‖_X and (f,ψ_j) = (Jf)(x_j), x_j ∈ Y, Y as in Theorem 1. If X satisfies (D) with constant c, then X is C-large with C = 2C_0⁴/(kc²).

**Theorem 2.** For a set J of indices let X_J = {f ∈ X : (f,ψ_j) = 0 for j ∉ J}. Suppose there is c > 0 such that for every J and every b_j ≥ 0 with b_j = 0 for j ∉ J and Σb_j² = 1 there is f ∈ X_J, ‖f‖_X ≤ 1, with Σb_j|(f,ψ_j)| ≥ c. Then X is C-large with C = 32c^{−3}.

**Theorem 3.** There is an absolute constant C_1 such that: if (ψ_j) is a (finite or countable) Bessel system, X satisfies (D) with constant c, a_j > 0, Σa_j² = 1 and 0 < s < 1, then there is F ∈ X with ‖F‖_X ≤ C_1c^{−3}s^{−2}log(2/s) and |(F,ψ_j)| ≥ a_j for all j outside a set S with Σ_{j∈S}a_j² ≤ s.

**Theorem 4.** Let X be a homogeneous Banach space on 𝕋, Λ ⊂ ℤ, and let X be finitely C-large for (z^{−n})_{n∈Λ} (so (f,z^{−n}) = f^(n)). Then X is C'-large for this system for every C' > C.

**Theorem 5.** Let X be a homogeneous Banach space on 𝕋, β ∈ (0,1], and suppose there is C such that X is C-large for every finite Bessel system in L²(𝕋) with ∫|ψ_j|dm ≥ β/2 for all j. Then X is large for every countable Bessel system with ∫|ψ_j|dm ≥ β for all j.
In particular: if for every β ∈ (0,1] U(𝕋) is C(β)-large for all finite Bessel systems with ∫|ψ_j| ≥ β, then U(𝕋) is large for every countable Bessel system with inf_j∫|ψ_j| > 0. The same holds with "Bessel system of real-valued functions" in hypothesis and conclusion.

**Theorem 6.** Let X be a homogeneous Banach space on 𝕋 such that for every c > 0 there is C(c) for which X is C(c)-large for every finite Bessel system in L²(𝕋) for which it satisfies (D) with constant c. Then X is large for every countable Bessel system for which it satisfies (D).

**Theorem 7 (converse of Theorem 5 for U(𝕋)).** If U(𝕋) is large for every countable Bessel system of real-valued functions with inf_j∫|ψ_j|dm > 0, then for every β ∈ (0,1] there is C(β) such that U(𝕋) is C(β)-large for all finite Bessel systems of real-valued functions with ∫|ψ_j|dm ≥ β.
So the question N139 is equivalent to the same question for finite systems with a bound that depends only on β.

## 2. Claim ledger

| Claim | Tag | Uses |
|---|---|---|
| Lemma A (Bessel inequality), Theorem 1, Theorem 1', Corollary 1 | [proved] | Banach–Alaoglu, Hahn–Banach |
| Example: L¹ is 2-uniformly PL-convex with k = 1/2 | [proved] here (known: Davis–Garling–Tomczak-Jaegermann 1984) | – |
| Theorem 2 | [proved] | completeness of X |
| Theorem 3 | [proved] | separation of convex sets in ℝ^m, Paley–Zygmund |
| Lemma B (weak limits), Theorem 4 | [proved] | Fourier series of convex sequences (Zygmund, Ch. V, Thm 1.5) |
| Lemma C (perturbation lemma), Theorems 5 and 6 | [proved] | de la Vallée-Poussin kernels |
| Theorem 7 | [proved] | the uniform constant for large spaces ([N97]; proof included), Fejér's lemma on ∫u(Mθ)v(θ) |

---

## 3. Proofs: preliminaries

**Lemma A.** If (ψ_j) satisfies ‖Σc_jψ_j‖_2 ≤ B(Σ|c_j|²)^{1/2} for finitely supported complex (c_j), then Σ_j|(f,ψ_j)|² ≤ B²‖f‖_2² for all f ∈ L²(m). For real ψ_j it is enough to assume the inequality for real c_j.

*Proof.* Let I be a finite set of indices and let c_j be the complex conjugate of (f,ψ_j) for j ∈ I. Then Σ_I|(f,ψ_j)|² = (f,Σ_Ic_jψ_j) ≤ ‖f‖_2·B(Σ_I|(f,ψ_j)|²)^{1/2}. For real ψ_j and c_j = u_j+iv_j, ‖Σc_jψ_j‖_2² = ‖Σu_jψ_j‖_2²+‖Σv_jψ_j‖_2². ∎

For f ∈ X with ‖f‖_X ≤ 1 this gives Σ|(f,ψ_j)|² ≤ 1. Hence the constant c in (D) satisfies c ≤ 1 (Cauchy–Schwarz). Taking b = e_j in (D) we see that sup{|(f,ψ_j)| : ‖f‖_X ≤ 1} ≥ c for every j.

---

## 4. Theorems 1, 1' and Corollary 1

**Proof of Theorem 1.** *Finite families.* Let j = 1,…,n. If a_j = 0 there is nothing to prove for this j, so we drop these indices and assume a_j > 0 for all j (if nothing is left, take y* = 0). The function ζ ↦ ‖Σζ_ja_jx_j‖ is continuous on the torus {ζ : |ζ_j| = 1}; let it attain its maximum at ζ and put y = Σζ_ja_jx_j. Fix j and let
h = a_jx_j, z = y−ζ_jh. For every real t the vector z+e^{it}h is one of the competitors, so ‖z+e^{it}h‖ ≤ ‖y‖, and by PL-convexity

  ‖z‖²+k a_j²β² ≤ ‖z‖²+k‖h‖² ≤ (1/2π)∫‖z+e^{it}h‖²dt ≤ ‖y‖².  (4.1)

In particular ‖y‖ > 0 and ‖z‖ < ‖y‖. By the Hahn–Banach theorem there is y* ∈ Y* with ‖y*‖ = 1, y*(y) = ‖y‖; it does not depend on j. Now ‖z‖ ≥ |y*(z)| = | ‖y‖−ζ_ja_jy*(x_j) | ≥ ‖y‖−a_j|y*(x_j)|, so with (4.1)

  a_j|y*(x_j)| ≥ ‖y‖−‖z‖ = (‖y‖²−‖z‖²)/(‖y‖+‖z‖) ≥ k a_j²β²/(2‖y‖).

Finally ‖y‖ ≤ M(Σa_j²)^{1/2} ≤ M. Divide by a_j.

*Countable families.* Let y*_n be the functional obtained for x_1,…,x_n. By the Banach–Alaoglu theorem the sequence (y*_n) has a weak* cluster point y* in the unit ball of Y*. For fixed j and every ε > 0 there are arbitrarily large n with |y*_n(x_j)−y*(x_j)| < ε; since |y*_n(x_j)| ≥ (kβ²/(2M))a_j for n ≥ j, the same lower bound holds for y*. ∎

**Proof of Theorem 1'.** As before let the family be finite and all a_j > 0. Choose signs ε_j ∈ {−1,1} that maximize ‖Σε_ja_jx_j‖, let y be the corresponding vector, fix j and put h = ε_ja_jx_j. From the hypothesis (applied to the pair y, y−2h, whose half-sum is y−h and half-difference h) and the maximality of y,
‖y‖² ≥ ½(‖y‖²+‖y−2h‖²) ≥ ‖y−h‖²+s‖h‖² > 0. Let y* ∈ Y*, ‖y*‖ = 1, y*(y) = ‖y‖. Consider

  g(t) = ‖y−th‖², G(t) = g(t)−st²‖h‖² (t ∈ ℝ).

The hypothesis for y−t_1h, y−t_2h reads g((t_1+t_2)/2)+s((t_1−t_2)/2)²‖h‖² ≤ (g(t_1)+g(t_2))/2. Since ((t_1+t_2)/2)²+((t_1−t_2)/2)² = (t_1²+t_2²)/2, this says that G is midpoint convex; G is continuous, so it is convex. Moreover g(t) ≥ y*(y−th)² = (‖y‖−t y*(h))² ≥ ‖y‖²−2t‖y‖y*(h), so
(G(t)−G(0))/t ≥ −2‖y‖y*(h)−st‖h‖² for t > 0. By convexity (G(2)−G(0))/2 ≥ (G(t)−G(0))/t for 0 < t < 2; let t → 0:

  ‖y−2h‖² = G(2)+4s‖h‖² ≥ ‖y‖²−4‖y‖y*(h)+4s‖h‖².

By maximality ‖y−2h‖ ≤ ‖y‖, so y*(h) ≥ s‖h‖²/‖y‖ ≥ s a_j²β²/M, and a_j|y*(x_j)| ≥ y*(h). Countable families: as in Theorem 1. ∎

**Proof of Corollary 1.** For finitely supported (c_j) and y* = Jf with ‖y*‖ ≤ 1 we have ‖f‖_X ≤ C_0 and y*(Σc_jx_j) = Σc_j(f,ψ_j) = (f,Σc_jψ_j), of modulus ≤ ‖f‖_2(Σ|c_j|²)^{1/2} ≤ C_0(Σ|c_j|²)^{1/2}. As J is onto, ‖Σc_jx_j‖ ≤ C_0(Σ|c_j|²)^{1/2}: the hypothesis of Theorem 1 holds with M = C_0.
By (D) with b = e_j there is f ∈ X, ‖f‖_X ≤ 1, |(f,ψ_j)| ≥ c, so |(Jf)(x_j)| ≥ c and ‖Jf‖ ≤ C_0; hence ‖x_j‖ ≥ β := c/C_0. Given a_j ≥ 0 with Σa_j² ≤ 1, Theorem 1 gives y* with ‖y*‖ ≤ 1, |y*(x_j)| ≥ λa_j, λ = kβ²/(2M) = kc²/(2C_0³). Then F = λ^{−1}J^{−1}y* satisfies |(F,ψ_j)| ≥ a_j and
‖F‖_X ≤ C_0/λ = 2C_0⁴/(kc²). ∎

*Real version.* If Y is as in Theorem 1' (all scalars real), the same proof gives C = C_0⁴/(sc²).

**Example (Nazarov's theorem for L^∞).** *L¹(m) is 2-uniformly PL-convex with constant k = 1/2.* Proof. For 0 ≤ ρ ≤ 1 let g(w) = (1+ρw)^{1/2} = 1+(ρ/2)w+…, |w| < 1. By Parseval's formula M(ρ) := (1/2π)∫|1+ρe^{it}|dt = Σ|g_n|² ≥ 1+ρ²/4, so M(ρ)² ≥ 1+ρ²/2. For ρ > 1, M(ρ) = ρM(1/ρ) ≥ ρ+1/(4ρ), so
M(ρ)² ≥ ρ²+1/2 ≥ 1+ρ²/2. Hence (1/2π)∫|z+e^{it}h|dt ≥ (|z|²+|h|²/2)^{1/2} for complex numbers z, h, and for z, h ∈ L¹(m), by the Cauchy–Schwarz inequality in t, Fubini's theorem and the triangle inequality in ℝ²,

  (1/2π)∫‖z+e^{it}h‖_1²dt ≥ (∫(|z|²+|h|²/2)^{1/2}dm)² ≥ ‖z‖_1²+½‖h‖_1². ∎

So Theorem 1 with Y = L¹(m), M = 1 gives, for a complex Bessel system with ∫|ψ_j| ≥ β and Σa_j² ≤ 1, a function F with ‖F‖_∞ ≤ 4β^{−2} and |(F,ψ_j)| ≥ a_j. This is [N97], Part 2 (for complex-valued F), with a proof of a few lines.
Further spaces covered by Corollary 1 (the convexity statements are published): L^p(m), 2 ≤ p < ∞ (Y = L^q, Davis–Garling–Tomczak-Jaegermann 1984); von Neumann algebras (Y the predual; Haagerup, in the same paper); the annihilator R^⊥ ⊂ L^∞ of a reflexive subspace R of L¹ (Y = L¹/R; Bourgain–Davis 1986, Theorem 3.2, after renorming);
in the real version, every X isomorphic to a 2-uniformly smooth space, for example the noncommutative L^p, 2 ≤ p < ∞ (Ball–Carlen–Lieb 1994).

---

## 5. Theorem 2: hereditary (D)

*Proof.* Let a_j ≥ 0, Σa_j² ≤ 1. We construct G_0 = 0, G_1, G_2, … in X. Given G_n, let

  J_n = {j : |(G_n,ψ_j)| < a_j}, α_n = (Σ_{j∈J_n}a_j²)^{1/2}.

If J_n is empty, G_n is a solution and we stop (put G_{n'} = G_n for n' > n). Otherwise a_j > 0 for j ∈ J_n, so α_n > 0. Apply the hypothesis with J = J_n, b_j = a_j/α_n on J_n: there is f_n ∈ X_{J_n}, ‖f_n‖_X ≤ 1, with Σ_{j∈J_n}a_j|(f_n,ψ_j)| ≥ cα_n. Let J'_n = {j ∈ J_n : |(f_n,ψ_j)| ≥ ca_j/(2α_n)}. Then
Σ_{j∈J_n∖J'_n}a_j|(f_n,ψ_j)| ≤ (c/(2α_n))α_n² = cα_n/2, hence, by the Cauchy–Schwarz inequality and Lemma A,

  cα_n/2 ≤ Σ_{j∈J'_n}a_j|(f_n,ψ_j)| ≤ (Σ_{j∈J'_n}a_j²)^{1/2}‖f_n‖_2 ≤ (Σ_{j∈J'_n}a_j²)^{1/2}.  (5.1)

Put G_{n+1} = G_n+(4α_n/c)f_n. For j ∉ J_n the coefficient (G_{n+1},ψ_j) = (G_n,ψ_j) is unchanged. For j ∈ J'_n, |(G_{n+1},ψ_j)| ≥ (4α_n/c)(ca_j/(2α_n))−|(G_n,ψ_j)| > 2a_j−a_j = a_j. So J_{n+1} ⊂ J_n∖J'_n, and by (5.1) α_{n+1}² ≤ (1−c²/4)α_n². As α_0 ≤ 1, α_n ≤ (1−c²/4)^{n/2} and

  Σ_n‖G_{n+1}−G_n‖_X ≤ (4/c)Σ_n(1−c²/4)^{n/2} = (4/c)/(1−(1−c²/4)^{1/2}) ≤ (4/c)(8/c²) = 32c^{−3}

(use 1−(1−x)^{1/2} ≥ x/2, 0 ≤ x ≤ 1). So G_n → F in X, ‖F‖_X ≤ 32c^{−3}. Let a_j > 0. Since a_j² ≤ α_n² whenever j ∈ J_n and α_n → 0, there is n(j) with j ∉ J_n for n ≥ n(j), and (F,ψ_j) = (G_{n(j)},ψ_j) has modulus ≥ a_j. ∎

*Remark.* So in a counterexample to N141 the coordinate sections X_J must have much worse constants in (D) than X.

---

## 6. Theorem 3: almost largeness for every X

*Proof for finite systems.* Let j = 1,…,n, c' = c/2.

**Step 1.** *There is a probability measure P with finite support in the unit ball B_X such that E_P|(f,ψ_j)| ≥ c'a_j for all j.* Let V = {(|(f,ψ_j)|)_j : f ∈ B_X} ⊂ [0,1]^n, let K be the convex hull of V and D = {w ∈ ℝ^n : w ≤ w' coordinatewise for some w' in the closure of K}, a closed convex set (closure of K is compact). Suppose ca ∉ D. Then there is v ∈ ℝ^n, |v|_2 = 1, with
c Σv_ja_j > sup_{w∈D}Σv_jw_j. The supremum is finite, so v_j ≥ 0 for all j. By (D) with b = v there is f ∈ B_X with Σv_j|(f,ψ_j)| ≥ c, so the supremum is ≥ c ≥ c Σv_ja_j (|v|_2 = |a|_2 = 1), a contradiction. So ca ≤ w' for some w' in the closure of K. As a_j > 0 for all j, some w'' ∈ K satisfies w''_j ≥ w'_j−(c/2)a_j ≥ c'a_j for all j.
Finally w'' is a finite convex combination of elements of V.

**Step 2 (few samples).** Let r_j(f) = |(f,ψ_j)|/a_j. For f ∈ B_X, Σ_ja_j²r_j(f)² = Σ|(f,ψ_j)|² ≤ 1 by Lemma A. So S_1 = {j : E_Pr_j² > 4/s} has Σ_{S_1}a_j² ≤ s/4. For j ∉ S_1 the Paley–Zygmund inequality gives

  P(r_j ≥ c'/2) ≥ P(r_j ≥ ½E_Pr_j) ≥ ¼(E_Pr_j)²/E_Pr_j² ≥ c'²s/16.

Let N = ⌈16c'^{−2}s^{−1}log(8/s)⌉ and let f_1,…,f_N be independent with law P. For j ∉ S_1 the probability that r_j(f_i) < c'/2 for all i is at most (1−c'²s/16)^N ≤ s/8.

**Step 3 (random coefficients).** Let t_1,…,t_N be independent, uniformly distributed on [0,T], T = 32/(c's), and independent of the f_i; let F = Σ_it_if_i. Fix j ∉ S_1. On the event that some i has r_j(f_i) ≥ c'/2, let i be the smallest such index and fix all variables except t_i. Then (F,ψ_j) = t_iξ+η with |ξ| = |(f_i,ψ_j)| ≥ c'a_j/2, and
{t ∈ ℝ : |tξ+η| < a_j} is an interval (possibly empty) of length at most 2a_j/|ξ| ≤ 4/c'. So the conditional probability of |(F,ψ_j)| < a_j is at most 4/(c'T) = s/8. Together with Step 2, P(|(F,ψ_j)| < a_j) ≤ s/4 for every j ∉ S_1, and the expected value of Σ{a_j² : j ∉ S_1, |(F,ψ_j)| < a_j} is at most s/4. Choose a realization for which this sum is at most s/4, and let S be the union of
S_1 and of the exceptional set of this realization. Then Σ_Sa_j² ≤ s/2 and

  ‖F‖_X ≤ NT ≤ 17c'^{−2}s^{−1}log(8/s)·32/(c's) ≤ C_1c^{−3}s^{−2}log(2/s), C_1 = 17·32·8·3,

because 1 ≤ c'^{−2}s^{−1}log(8/s) and log(8/s) = 2log2+log(2/s) ≤ 3log(2/s).

*Countable systems.* Choose a finite set I with Σ_{j∉I}a_j² ≤ s/2, and let A = (Σ_Ia_j²)^{1/2} ≤ 1. The finite system (ψ_j)_{j∈I} satisfies (D) with the same constant. The finite case for the numbers a_j/A gives F with |(F,ψ_j)| ≥ a_j/A ≥ a_j for j ∈ I∖S', Σ_{S'}(a_j/A)² ≤ s/2. Take S = S' ∪ I^c. ∎

*Remark.* Theorem 3 holds for all X. So N141 asks only for the passage from "all indices except a set of small mass" to "all indices".

---

## 7. Theorem 4: characters

**Lemma B.** Let X be a homogeneous Banach space on 𝕋 and let F ∈ L²(𝕋) be the weak limit in L² of functions F_N ∈ X with ‖F_N‖_X ≤ R. Then for every trigonometric polynomial g the convolution g∗F is in X and ‖g∗F‖_X ≤ R‖g‖_1.

*Proof.* The function w ↦ g(w)F_N(·w̄) is continuous from 𝕋 to X, so its Riemann integral with respect to m(dw) exists in X; its norm is at most ∫|g(w)|‖F_N(·w̄)‖_Xdm(w) = ‖g‖_1‖F_N‖_X ≤ R‖g‖_1. Because X is continuously embedded in L²(𝕋), it is equal to the L²-valued integral, that is to g∗F_N. So g∗F_N ∈ E := X ∩ span{z^k : |k| ≤ deg g}, a
finite-dimensional space, and ‖g∗F_N‖_X ≤ R‖g‖_1. The Fourier coefficients g^(k)F_N^(k) converge to g^(k)F^(k), so g∗F_N → g∗F in the finite-dimensional space span{z^k : |k| ≤ deg g}. The subspace E is closed there and all norms on E are equivalent. So g∗F ∈ E, g∗F_N → g∗F in X, and the norm inequality passes to the limit. ∎

**Lemma B'.** Let 0 ≤ d_n ≤ 1, d_n → 0 as |n| → ∞, η > 0. There is k ∈ L¹(𝕋), k ≥ 0, ‖k‖_1 = 1+η, with k^(n) ≥ d_n for all n ∈ ℤ.

*Proof.* Let D_n = sup_{|l|≥n}d_l, so D_n ↓ 0 and D_0 ≤ 1. Choose integers 0 < m_0 < m_1 < … with D_{m_i} ≤ 2^{−i−1}, and let φ be the continuous function on [0,∞) that is linear between its values φ(0) = 1+η, φ(m_i) = 2^{−i}. Its slopes are −η/m_0 on [0,m_0] and −2^{−i−1}/(m_{i+1}−m_i) on [m_i,m_{i+1}]; if m_1, m_2, … are chosen one after another large enough
(m_1−m_0 ≥ m_0/η, m_{i+1}−m_i ≥ m_i−m_{i−1}), the slopes increase and φ is convex. On [0,m_0] φ ≥ 1 ≥ D_n, and on [m_i,m_{i+1}] φ ≥ 2^{−i−1} ≥ D_{m_i} ≥ D_n. The even sequence φ(|n|) is convex for n ≥ 0 and tends to 0, so it is the sequence of Fourier coefficients of a nonnegative k ∈ L¹(𝕋) (Zygmund, *Trigonometric Series*, Ch. V, Theorem 1.5), and ‖k‖_1 = k^(0) = 1+η. ∎

**Proof of Theorem 4.** Let a_n ≥ 0 (n ∈ Λ), Σa_n² ≤ 1, C' > C, and choose η > 0 with (1+η)²C ≤ C'. As Σa_n² converges, there are w_n ≥ 1 with w_n → ∞ as |n| → ∞ and Σw_n²a_n² ≤ (1+η)². For N ≥ 1 apply finite C-largeness to {z^{−n} : n ∈ Λ, |n| ≤ N} and the numbers w_na_n/(1+η): there is F_N ∈ X, ‖F_N‖_X ≤ (1+η)C,
|F_N^(n)| ≥ w_na_n for n ∈ Λ, |n| ≤ N. As ‖F_N‖_2 ≤ (1+η)C, a subsequence converges weakly in L² to some F, and |F^(n)| ≥ w_na_n for all n ∈ Λ. Let k be the kernel of Lemma B' for d_n = 1/w_n (n ∈ Λ), d_n = 0 (n ∉ Λ), K_M the Fejér kernels, k_M = K_M∗k. The k_M are trigonometric polynomials with ‖k_M‖_1 ≤ 1+η and k_M → k in L¹(𝕋).
By Lemma B with R = (1+η)C, ‖k_M∗F−k_{M'}∗F‖_X ≤ R‖k_M−k_{M'}‖_1 → 0 as M, M' → ∞, and ‖k_M∗F‖_X ≤ R(1+η). So k_M∗F converges in X to some f with ‖f‖_X ≤ (1+η)²C ≤ C'. In L², k_M∗F → k∗F. So f = k∗F and |f^(n)| = k^(n)|F^(n)| ≥ w_n^{−1}w_na_n = a_n for n ∈ Λ. ∎

---

## 8. Theorems 5 and 6: from finite systems to infinite systems

**Notation.** For n ≥ 1 let V_n be the de la Vallée-Poussin kernel, V_n^(k) = min{1, max{0, 2−|k|/n}}; V_n = 2K_{2n−1}−K_{n−1} with Fejér kernels normalized by K_N^(k) = max{0,1−|k|/(N+1)}, so ‖V_n‖_1 ≤ 3. Put T_nf = V_n∗f. V_n is real and even, so T_n maps real functions to real functions and
(T_nf,ψ) = Σ_kV_n^(k)f^(k)ψ^(−k) = (f,T_nψ) for f, ψ ∈ L²(𝕋). Also ‖T_nf‖_2 ≤ ‖f‖_2 and T_nf → f in L².
If (ψ_j) is a Bessel system, then Σ_j|ψ_j^(k)|² = Σ_j|(z^{−k},ψ_j)|² ≤ 1 for every k, hence

  Σ_j‖T_nψ_j‖_2² ≤ Σ_{|k|<2n}Σ_j|ψ_j^(k)|² ≤ 4n.  (8.1)

**Lemma C (perturbation lemma).** Let (ψ_j)_{j≥1} be an infinite Bessel system in L²(𝕋), a_j > 0, Σa_j² ≤ 2, 0 < θ ≤ 1/8, R ≥ 1. Then there are a partition of {1,2,…} into finite sets B_1, B_2, … of consecutive integers, integers 1 ≤ n_1 < n_2 < … and numbers a'_j ≥ a_j with the following properties. Let
w_t = (1+θ)^{−t}, W_t = Σ_{s≥t}w_s = (1+θ)^{1−t}/θ, and

  ψ~_j = ψ_j for j ∈ B_1, ψ~_j = ψ_j+θη_j, η_j = T_{n_{t−1}}ψ_j, for j ∈ B_t, t ≥ 2 (η_j = 0 for j ∈ B_1).

(i) ‖Σc_jη_j‖_2 ≤ 2(Σ|c_j|²)^{1/2} for finitely supported c; so (ψ~_j/(1+2θ)) is a Bessel system.
(ii) Σ_tΣ_{j∈B_t}(2a'_j/W_t)² ≤ 2.
(iii) If F ∈ L²(𝕋), ‖F‖_2 ≤ R, and |(F,ψ~_j)| ≥ 2a'_j/W_t for all t and j ∈ B_t, then the function G = Σ_{s≥1}w_sT_{n_s}F ∈ L² satisfies |(G,ψ_j)| ≥ a_j for all j.

*Proof.* Let ε_t = ½4^{1−t}W_t². We choose J_1, n_1, J_2, n_2, … in this order, J_0 = 0. Given n_1,…,n_{t−1}, choose J_t > J_{t−1} such that

  Σ_{j>J_t}a_j² ≤ ε_{t+1},  (2R/θ)²Σ_{s≤t−1}Σ_{j>J_t}‖T_{n_s}ψ_j‖_2² ≤ ε_{t+1};  (8.2)

this is possible by (8.1). Then choose n_t ≥ 1, n_t ≥ 2n_{t−1} if t ≥ 2, such that

  ‖T_nψ_j−ψ_j‖_2 ≤ θa_j/(2R) for all n ≥ n_t and all j ≤ J_t.  (8.3)

Let B_t = {J_{t−1}+1,…,J_t} and, for j ∈ B_t, a'_j = (a_j²+(2R/θ)²Σ_{s≤t−2}‖T_{n_s}ψ_j‖_2²)^{1/2} (the sum is empty for t ≤ 2).

(ii) For t ≥ 2, (8.2) with t−1 in place of t gives Σ_{B_t}a'_j² ≤ 2ε_t = 4^{1−t}W_t². So the sum in (ii) is at most 4·2/W_1²+Σ_{t≥2}4·4^{1−t} = 8θ²+4/3 ≤ 2.

(i) Let g_t = Σ_{j∈B_t}c_jψ_j; Σ‖g_t‖_2² ≤ Σ|c_j|². We have Σc_jη_j = Σ_{t≥2}T_{n_{t−1}}g_t = Σ_{t≥2}D_tg_t+Σ_{t≥3}T_{n_{t−2}}g_t, where D_2 = T_{n_1}, D_t = T_{n_{t−1}}−T_{n_{t−2}} for t ≥ 3. The multiplier of D_t takes values in [0,1] (V_n^(k) is nondecreasing in n) and vanishes for |k| ≥ 2n_{t−1} and, if t ≥ 3, for |k| ≤ n_{t−2}. If t' ≥ t+2, then
n_{t'−2} ≥ n_t ≥ 2n_{t−1}, so the multipliers of D_t and D_{t'} have disjoint supports. So for each k at most two of the numbers (D_tg_t)^(k) are nonzero, and ‖ΣD_tg_t‖_2² ≤ 2Σ_t‖g_t‖_2² ≤ 2Σ|c_j|². For the second sum, by the Cauchy–Schwarz inequality,
‖Σ_{t≥3}T_{n_{t−2}}g_t‖_2 ≤ Σ_{t≥3}Σ_{j∈B_t}|c_j|‖T_{n_{t−2}}ψ_j‖_2 ≤ (Σ|c_j|²)^{1/2}(Σ_{t≥3}Σ_{j∈B_t}‖T_{n_{t−2}}ψ_j‖_2²)^{1/2}, and by (8.2) (with t−1 in place of t), W_t ≤ 1/θ and R ≥ 1, Σ_{j∈B_t}‖T_{n_{t−2}}ψ_j‖_2² ≤ (θ/(2R))²ε_t ≤ 4^{1−t}/8. The sum over t ≥ 3 is at most 1/96. As
2^{1/2}+96^{−1/2} < 2, the first assertion of (i) follows, and then ‖Σc_jψ~_j‖_2 ≤ (1+2θ)(Σ|c_j|²)^{1/2}.

(iii) The series for G converges absolutely in L². Let j ∈ B_t. Then

  (G,ψ_j) = Σ_sw_s(F,T_{n_s}ψ_j) = Σ_{s≥t}w_s(F,ψ_j)+w_{t−1}(F,T_{n_{t−1}}ψ_j)+E_j = W_t(F,ψ~_j)+E_j,

because w_{t−1} = θW_t (for t = 1 the middle term is absent), where E_j = Σ_{s≥t}w_s(F,T_{n_s}ψ_j−ψ_j)+Σ_{s≤t−2}w_s(F,T_{n_s}ψ_j). For s ≥ t we use (8.3) (j ≤ J_t ≤ J_s and n_s ≥ n_t), for s ≤ t−2 the definition of a'_j:

  |E_j| ≤ R[Σ_{s≥t}w_sθa_j/(2R)+Σ_{s≤t−2}w_sθa'_j/(2R)] ≤ (θ/2)W_1a'_j = a'_j/2.

So |(G,ψ_j)| ≥ 2a'_j−a'_j/2 ≥ a_j. ∎

**Conclusion common to both theorems.** *Let X be a homogeneous Banach space on 𝕋, (ψ_j) an infinite Bessel system, 0 < θ ≤ 1/8 and C_* ≥ 1 such that, for every choice of the data in Lemma C with R = 2C_*, X is C_*-large for every finite system (ψ~_j/(1+2θ))_{j≤J}. Then X is C''-large for (ψ_j) with C'' = 6C_*/θ.*

*Proof.* Let a_j ≥ 0, Σa_j² ≤ 1; replacing a_j by (a_j²+2^{−j})^{1/2} we may assume a_j > 0 and Σa_j² ≤ 2. Take the data of Lemma C for R = 2C_*. For J ≥ 1 let α_j = 2a'_j/((1+2θ)W_t), j ∈ B_t, j ≤ J; by (ii) Σα_j² ≤ 2. So there is F_J ∈ X with ‖F_J‖_X ≤ 2^{1/2}C_* ≤ R and |(F_J,ψ~_j)| ≥ (1+2θ)α_j = 2a'_j/W_t for j ≤ J, j ∈ B_t.
As ‖F_J‖_2 ≤ R, a subsequence converges weakly in L² to a function F with ‖F‖_2 ≤ R and |(F,ψ~_j)| ≥ 2a'_j/W_t for all j. By Lemma B, T_nF = V_n∗F ∈ X and ‖T_nF‖_X ≤ 3R for all n. So G = Σw_sT_{n_s}F converges in X, ‖G‖_X ≤ 3RW_1 = 6C_*/θ, and by (iii) |(G,ψ_j)| ≥ a_j for all j. ∎

**Proof of Theorem 5.** Finite systems with ∫|ψ_j| ≥ β are covered by the hypothesis. Let (ψ_j) be infinite, θ = β/8 ≤ 1/8, C_* = max{C,1}. For the systems of Lemma C, ‖η_j‖_1 ≤ ‖η_j‖_2 ≤ ‖ψ_j‖_2 ≤ 1, so ∫|ψ~_j|dm/(1+2θ) ≥ (β−θ)/(1+2θ) ≥ (7β/8)/(5/4) = 7β/10 ≥ β/2, and by (i) (ψ~_j/(1+2θ)) is a Bessel system.
By hypothesis X is C-large for its finite subsystems. So the Conclusion applies: X is C''-large, C'' = 48max{C,1}/β. If all ψ_j are real-valued, so are the ψ~_j, and it suffices to know the hypothesis for real-valued systems.
The space U(𝕋) is a homogeneous Banach space: ‖f‖_2 = lim_N‖Σ_{|k|≤N}f^(k)z^k‖_2 ≤ ‖f‖_U; rotations commute with partial sums, so they act isometrically; by the Cauchy criterion the partial sums Σ_{|k|≤N}f^(k)z^k converge to f in U(𝕋), and since z ↦ g(z·) is continuous for trigonometric polynomials g, it is continuous for all f ∈ U(𝕋); completeness is clear.
If β_0 = inf_j∫|ψ_j| > 0 (note β_0 ≤ 1), apply the first part with β = β_0 and C = C(β_0/2). ∎

**Proof of Theorem 6.** Let X satisfy (D) with constant c for the infinite Bessel system (ψ_j); c ≤ 1. Take θ = c/8 and C_* = max{C(c/2),1}. For the systems of Lemma C and finitely supported b_j ≥ 0 with Σb_j² = 1 choose f ∈ X, ‖f‖_X ≤ 1, with Σb_j|(f,ψ_j)| ≥ c. By (i) and Lemma A, Σ_j|(f,η_j)|² ≤ 4‖f‖_2² ≤ 4, so
Σb_j|(f,ψ~_j)| ≥ c−θΣb_j|(f,η_j)| ≥ c−2θ = 3c/4, and after division by 1+2θ ≤ 5/4 we get at least 3c/5 ≥ c/2. So X satisfies (D) with constant c/2 for the Bessel system (ψ~_j/(1+2θ)) and all its finite subsystems, and is C(c/2)-large for the latter. Apply the Conclusion. ∎

**Proof of Theorem 7.** *(a) The uniform constant* ([N97], Part 1). Let X be large for a system (ψ_j) and let N(a) = inf{‖F‖_X : |(F,ψ_j)| ≥ a_j ∀j} for a_j ≥ 0, Σa_j² < ∞. Then N(ta) = tN(a), and N(a) ≤ N(b) if a ≤ b. If N were unbounded on {Σa_j² ≤ 1}, choose a^{(k)} there with N(a^{(k)}) ≥ 4^k and
put a = Σ_{k≥1}2^{−k}a^{(k)}; then Σa_j² ≤ 1 and N(a) ≥ 2^{−k}N(a^{(k)}) ≥ 2^k for all k, a contradiction. So X is C-large for some C < ∞.

*(b)* Suppose that the assertion fails for some β. Then for every n ≥ 1 there is a finite real Bessel system (ψ_{n,j})_{j∈I_n} with ∫|ψ_{n,j}| ≥ β for which U(𝕋) is not n-large. Let P_df = Σ_{|k|≤d}f^(k)z^k and choose d_n such that σ_{n,j} = P_{d_n}ψ_{n,j} satisfies ∫|σ_{n,j}| ≥ β/2 for j ∈ I_n. As P_{d_n} is a contraction of L²,
(σ_{n,j})_{j∈I_n} is a real Bessel system. U(𝕋) is not n-large for it either: if ‖F‖_U ≤ n and |(F,σ_{n,j})| ≥ a_j, then (P_{d_n}F,ψ_{n,j}) = (F,σ_{n,j}) and ‖P_{d_n}F‖_U ≤ ‖F‖_U.
Choose integers M_1 > d_1, M_{n+1} > M_n+d_n+d_{n+1} and put φ_{n,j}(e^{iθ}) = 2^{1/2}cos(M_nθ)σ_{n,j}(e^{iθ}). By Fejér's lemma ∫|cos(Mθ)||v|dm → (2/π)∫|v|dm as M → ∞ for v ∈ L¹, and 2^{1/2}·2/π > 1/2, so we may choose M_n so large that ∫|φ_{n,j}|dm ≥ β/4 for j ∈ I_n.
*All φ_{n,j} together form a real Bessel system.* For fixed n and g = Σ_{j∈I_n}c_jσ_{n,j} the function |g|² is a trigonometric polynomial of degree ≤ 2d_n < 2M_n, so ‖Σ_{j∈I_n}c_jφ_{n,j}‖_2² = ∫(1+cos 2M_nθ)|g|²dm = ‖g‖_2² ≤ Σ_{I_n}|c_j|². The spectra of the φ_{n,j}, j ∈ I_n, lie in {k : | |k|−M_n | ≤ d_n}, and these
sets are disjoint for different n; so the blocks are mutually orthogonal.
By assumption U(𝕋) is large, hence by (a) C-large with some C, for the system (φ_{n,j})_{n,j}. Let n ≥ 2^{1/2}C and let a_j ≥ 0 (j ∈ I_n), Σa_j² ≤ 1. There is F, ‖F‖_U ≤ C, with |(F,φ_{n,j})| ≥ a_j for j ∈ I_n. Put H = 2^{1/2}cos(M_nθ)F = 2^{−1/2}(z^{M_n}F+z^{−M_n}F). The partial sums of z^MF are z^M times partial sums of F, so
H ∈ U(𝕋), ‖H‖_U ≤ 2^{1/2}‖F‖_U ≤ n, and (H,σ_{n,j}) = (F,φ_{n,j}). So U(𝕋) is n-large for (σ_{n,j})_{j∈I_n}, a contradiction. ∎

*Remarks.* 1. The proofs of Theorems 4–6 work on every compact metrizable abelian group (replace Fejér kernels by a sequence of nonnegative trigonometric polynomials of integral 1 that form an approximate identity, V_n by suitable trigonometric polynomials with ‖V_n‖_1 ≤ 3 that are 1 on given finite sets, and Lemma B' by Cohen's factorization theorem).
2. Where homogeneity enters: only through Lemma B. It replaces the closedness of the unit ball in L². Without a family of operators such as T_n no argument is known ([N97], Part 3: "nothing follows").
3. Why ψ_j is changed to ψ~_j: with cut-offs n_t alone the coefficient of a function ψ_j whose spectrum meets the transition zone [n_{t−1},2n_{t−1}] is not a multiple of (F,ψ_j). The perturbed system is chosen so that the error is part of the problem that is solved.

---

## 9. How the results bear on the questions of the sheets

**N141 (verbatim: "X is large iff there is a constant c > 0 such that for every sequence {b_j} of positive numbers satisfying Σb_j² = 1 one can find f ∈ X such that ‖f‖_X = 1 and Σb_j|(f,ψ_j)| ≥ c").** Corollary 1 answers it affirmatively for the class of all X isomorphic to Y*, Y 2-uniformly PL-convex (complex), or Y 2-uniformly convex (real), when the ψ_j are represented by elements of Y.
This contains, up to constants, the three classes known before (L^p-images; ellipsoids; unconditional bodies, for which (D) means that Y is isomorphic to ℓ²) and new ones (von Neumann algebras without trace, L^∞-annihilators of reflexive subspaces of L¹). In the language of the finite-dimensional core FD-Q3 of the sheet: L(K) ≤ 2/(k d(K)²) for all bodies K = {(y*(x_j))_j : ‖y*‖ ≤ 1} with such Y.
Theorems 2 and 3 hold for all X; they do not answer the question but restrict a counterexample: its coordinate sections have bad constants, and it fails only on a set of indices of small mass. *Open:* the question for all Banach spaces; the simplest missing case is Y of cotype 2 without PL-convexity, for example L¹/H¹_0 with the upper 2-estimate in Y only.

**N142 (verbatim: "it is not known whether it is always enough to check that X is large with respect to all finite subsystems of the system {ψ_j} … with uniform estimate for the norm to conclude that X is large").** Theorem 4 answers it affirmatively for the system of characters (or any subset of it) and every homogeneous Banach space on 𝕋: C(𝕋), U(𝕋), the disc algebra, C_Λ. These are the "natural test cases" named on the sheet, for the standard system.
Theorem 5 answers a uniform version: uniform largeness for the finite systems of a class that is stable under the small perturbations ψ_j → ψ_j+θT_nψ_j implies largeness for the infinite systems of the class. *Open:* a single general system, and general X.

**N139 (verbatim: whether "U(𝕋) is large with respect to a system {ψ_j} satisfying … ‖Σa_jψ_j‖_2 ≤ (Σa_j²)^{1/2} and … ∫|ψ_j|dμ ≥ β > 0").** Theorems 5 and 7 (for real-valued functions) show that the question, asked for all β, is equivalent to its version for finite systems with a bound C(β). In particular the difference between U(𝕋) and the space
of functions with bounded partial sums plays no role in N139. This does not answer the question. *Open:* the finite problem, that is, the whole analytic content of the question.

---

## 10. Literature and credit

Searches were made by the colleague on 21 December 2026 (catalog/recheck/sweep2_E2.md, blocks N139, N141, N142); nothing was found that contains the statements above for general X.

| Claim | Verdict |
|---|---|
| Theorem 1, 1' | NEW AS FAR AS WE CAN TELL in this generality. The method is Bang's maximization in the form of [N97] and Ball's plank theorems; the convexity inputs are due to Davis–Garling–Tomczak-Jaegermann, J. Funct. Anal. 55 (1984), 110–150 (L^q, preduals), Bourgain–Davis, Trans. AMS 294 (1986), 501–515, Ball–Carlen–Lieb, Invent. Math. 115 (1994), 463–482. For finite von Neumann algebras a similar result is F. Lust-Piquard, J. Funct. Anal. 149 (1997), 352–376, Theorem 5 |
| Theorem 2 | elementary; NEW AS FAR AS WE CAN TELL. The iteration is that of de Leeuw–Kahane–Katznelson and of the "sections principle" of the project's paper |
| Theorem 3 | elementary; NEW AS FAR AS WE CAN TELL |
| Theorem 4 | known to specialists for C(𝕋): the step from L^∞ to C(𝕋) by convolution is used by de Leeuw–Kahane–Katznelson (1977) and Lust-Piquard (1997, Theorem 3(d), Lemma 9); B. Maurey calls it "une formalité pour les spécialistes, par convolution". The statement for general homogeneous X was not found in print |
| Theorems 5, 6, 7 | NEW AS FAR AS WE CAN TELL. For X = C(𝕋) the infinite case is due to Nazarov ([N97], Part 3), by a different argument (a weighted sum of Bang functionals) |

---

## 11. Steps an auditor should attack hardest

1. Lemma C (i): the overlap of the multipliers of D_t, and that (8.2) for t−1 controls the block B_t with the frequencies n_s, s ≤ t−2 (order of the choices: J_{t−1} is chosen after n_{t−2}).
2. Lemma C (iii): the constant R is fixed before the construction and is a bound for ‖F‖_2; the conclusion uses R = 2C_*, where C_* depends only on β (or c), not on the perturbed system.
3. Lemma B: F itself is not in X in general; only g∗F is.
4. Theorem 3, Step 1: strict inequality a_j > 0 is used to pass from the closure of K to K.
5. Theorem 1': the constant s (not s/2) comes from the comparison of G(2) with the one-sided derivative at 0.
6. Theorem 2: after index j has left J_n its coefficient is never changed again (f_n ∈ X_{J_n}).
7. Theorem 7: the norm of U(𝕋) is the supremum over all partial sums Σ_{k=n}^m, so multiplication by z^M is an isometry. (With symmetric partial sums only, this step would fail.)

## 12. Tests

Checked by hand: Theorem 1 for one vector (Y = ℂ, x_1 = β: k = 1, the bound k β²/(2M) with M = β gives β/2 ≤ β); Theorem 1' for Hilbert space (s = 1, orthonormal x_j: the bound a_j is attained by y* = Σa_jx_j); Theorem 2 for X = L² with an orthonormal system (c = 1); Theorem 4 for X = C(𝕋), Λ = ℤ (de Leeuw–Kahane–Katznelson);
Lemma C when all ψ_j have disjoint spectra far apart (η_j = 0 or ψ_j, no error terms). A numerical test of Theorem 1 for Y = ℓ¹-type bodies and of Theorem 1' is not needed: every inequality is elementary.

---

## 13. Proposed sheet text

N141, "Our progress" (additional item):

```latex
\item[(iv)] \emph{Preduals with complex convexity.} Call a complex Banach space $Y$ $2$-uniformly PL-convex with constant
$k>0$ if $\frac1{2\pi}\int_0^{2\pi}\|z+e^{it}h\|^2dt\ge\|z\|^2+k\|h\|^2$ for all $z,h\in Y$. If $x_1,x_2,\dots\in Y$ satisfy
$\|\sum c_jx_j\|\le M(\sum|c_j|^2)^{1/2}$ and $\|x_j\|\ge\beta$, then for all $a_j\ge0$ with $\sum a_j^2\le1$ some
$y^*\in Y^*$, $\|y^*\|\le1$, has $|y^*(x_j)|\ge\frac{k\beta^2}{2M}a_j$ for all $j$. Hence \textup{(D)} implies largeness for every
$X$ isomorphic to $Y^*$ with $(f,\psi_j)=\langle Jf,x_j\rangle$, $x_j\in Y$; examples: $L^p$, $2\le p\le\infty$, von Neumann
algebras, annihilators in $L^\infty$ of reflexive subspaces of $L^1$. (Maximize $\|\sum\zeta_ja_jx_j\|$ over unimodular
$\zeta_j$ and take the norming functional.) The same holds for real $Y$ whose norm is $2$-uniformly convex.
\item[(v)] \emph{Hereditary form.} If all spaces $X_J=\{f\in X:(f,\psi_j)=0\ \forall j\notin J\}$ satisfy \textup{(D)} on $J$ with
the same constant $c$, then $X$ is $32c^{-3}$-large.
\item[(vi)] \emph{Almost largeness.} If $X$ satisfies \textup{(D)} with constant $c$ and $\sum a_j^2=1$, then for $0<s<1$ some
$F\in X$ with $\|F\|_X\le C_1c^{-3}s^{-2}\log(2/s)$ has $|(F,\psi_j)|\ge a_j$ outside a set $S$ with $\sum_{j\in S}a_j^2\le s$.
```

N142, "Our progress" (additional items):

```latex
\item[(vi)] \emph{Characters.} Let $X$ be a homogeneous Banach space on $\T$ (rotations act isometrically and strongly
continuously, $\|f\|_2\le\|f\|_X$), for example $C(\T)$, $U(\T)$, the disc algebra or $C_\Lambda$. If $X$ is finitely $C$-large for
$\{z^n:n\in\Lambda\}$, then it is $C'$-large for this system for every $C'>C$. (Weak limits, Fej\'er means and convolution with an
$L^1$ function with slowly decaying convex coefficients.)
\item[(vii)] \emph{Uniform version.} If a homogeneous $X$ is $C$-large for all finite Bessel systems with
$\int|\psi_j|\ge\beta/2$, it is large for all countable ones with $\int|\psi_j|\ge\beta$. If finite systems satisfying
\textup{(D)} with constant $c$ are solvable in $X$ with a constant $C(c)$, then \textup{(D)} implies largeness for all countable Bessel systems.
```

N139, "Our progress" (additional paragraph):

```latex
\textbf{Reduction to finite systems.} If for every $\beta\in(0,1]$ all finite real Bessel systems with $\int_\T|\psi_j|\,d\mu\ge\beta$
are solvable in $U(\T)$ with a constant $C(\beta)$, then $U(\T)$ is large for every countable real Bessel system with
$\inf_j\int_\T|\psi_j|\,d\mu>0$. The same holds for every homogeneous Banach space on $\T$ in place of $U(\T)$. Conversely, if $U(\T)$ is large for all countable real Bessel systems with
$\inf_j\int_\T|\psi_j|\,d\mu>0$, then such constants $C(\beta)$ exist. So the Problem, asked for all $\beta$, is equivalent to the
uniform problem for finite systems.
```

What remains open: N141 for spaces whose predual is not PL-convexifiable, for instance $L^1/H^1_0$ with the upper 2-estimate in the quotient norm; N142 for a single general system; the finite problem for $U(\mathbb T)$.

---

## Errata after the audit (22 December 2026, 00:14 PT)

The hostile audit (`audit_hostile_A.md`, md5 9754edd8842b541754f14767432975a6), the blind reconstruction (`blind_reconstruction_B.md`, md5 b740d16df7fc597c5aeba6ea906b6812) and a further set of independent proofs (`blind_reconstruction_A.md`, not blind, md5 5538f1d5acdcfc69cc50da1ffdf9b92b) confirm all statements of Section 1. The text above is the audited text (md5 7917d7de2d61d227a11ff881c157e2e5); no argument changes. The following corrections of scope, credit and wording apply to it.

- **F1 (STATUS paragraph; Sections 9 and 13).** "X isomorphic to a dual space Y*" has to be read as in Corollary 1: the isomorphism J satisfies (f,ψ_j) = (Jf)(x_j) with x_j ∈ Y. (Automatic if X is reflexive.)
- **F2 (Sections 4, 9 and 13; scalars).** Theorem 1 is about complex spaces; the function F that it gives is complex-valued, also if all ψ_j are real-valued. For real scalars there is only Theorem 1', which contains neither L^∞ nor L^p uniformly in p (s = q−1 for Y = L^q). So the sentence "This contains, up to constants, the three classes known before" in Section 9 is true for complex scalars only.
- **F3 (Section 10; credit).** For Y = L² much more is known for complex scalars: K. Ball, *The complex plank problem*, Bull. London Math. Soc. 33 (2001), 433–442, Theorem 2 (constant 1, no upper 2-estimate). For Y = L¹ and the upper 2-estimate in L¹ only (real scalars) the statement is Theorem 12 of Ball's chapter in the Handbook of the Geometry of Banach Spaces I (2001).
  The convexity inputs are Davis–Garling–Tomczak-Jaegermann, Corollary 4.2 and Theorem 4.3; Bourgain–Davis, Theorem 3.2; Ball–Carlen–Lieb. In Corollary 1 the condition (D) is used only through inf_j‖ψ_j‖_{X*} ≥ c, so for these X the three conditions (D), inf_j‖ψ_j‖_{X*} > 0 and largeness are equivalent.
- **F4 (Section 5, Remark).** The hypothesis of Theorem 2 is strong: with one-point sets J it contains the existence of uniformly bounded biorthogonal functions in X, and it fails for L^∞(𝕋) with the characters. The remark is correct, but it is a weak restriction on counterexamples.
- **F5 (Section 13, N142, item (vi)).** Theorem 4 was on the sheet N142 before this pass, under "Previous results" (known argument). It is not listed as progress; only the constant ("C'-large for every C' > C") is added there.
- **F6 (Section 8, Remark 1; Section 10, quotation from B. Maurey).** Not used on the sheets: no proof is given for general compact groups, and the quotation was not compared with the source.
- *Sharper forms* (all read line by line by the recorder). Theorem 1 holds with kβ²/M in place of kβ²/(2M), and Corollary 1 with C = C_0⁴/(kc²) (`blind_reconstruction_B.md`, Lemma 2.1: maximum principle for a subharmonic function). For complex scalars Theorem 2 holds with C = C_4c^{−1}log(2/c), and Theorem 3 with ‖F‖_X ≤ C_3c^{−1}s^{−1}log(2/(cs)), C_3 and C_4 absolute (`blind_reconstruction_A.md`, Section 4.3). Theorem 5 holds with every β' < β in place of β/2 and gives C'-largeness for every C' > C; similarly for Theorem 6. Both follow from one statement on stability under small perturbations (`blind_reconstruction_A.md`, Proposition K; `blind_reconstruction_B.md`, Section 10).
