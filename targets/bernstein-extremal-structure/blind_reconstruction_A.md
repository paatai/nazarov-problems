Curated by Paata Ivanisvili.

# Blind reconstruction A (level 1) — target `bernstein-extremal-structure`, problem N155

**Compliance.** I read only `targets/ROLES.md`, `targets/bernstein-extremal-structure/blind_statements_A.md`, the problem sheet
`problems/N155-*/problem.tex`, and published literature (kept in /tmp). I did not list or open any other file of
`targets/bernstein-extremal-structure/`, any other folder under `targets/`, `STATE.md` or `PROGRESS.md`, and I did not use the git history.
I do not know the method of the original proof.

## Verdict table

| Claim | Verdict | Where |
|---|---|---|
| B1 | VALID (known; cited, and also proved here from Jackson's theorem) | §9, §11 |
| B2 | VALID (own complete proof) | §§1–4 |
| B3 | VALID (own complete proof; even v' > 0) | §§3–4 |
| B4 | VALID (own complete proof) | §5 |
| B5 | VALID (own complete proof of (i), (ii), (iii)) | §6 |
| B6 | VALID (own complete proof) | §8 |
| B7 | VALID (own complete proof, including the last sentence) | §7, §11 |
| B8 | VALID (own complete proof) | §8 |
| B9 | VALID as far as I can tell: nothing found in print that contains or implies B2–B8 | §11 |

No claim needed a correction (remarks on the statements: §12; the route in one paragraph: §13).

---

## 0. Notation, standard facts, elementary properties of solutions

k = [p/2], so 2k < p < 2k+2; σ = (−1)^k; s = sin(πp/2). Since πp/2 ∈ (kπ,(k+1)π), σs = |s| > 0.
ℍ_r = {Re z > 0}, Q = {Re z > 0, Im z > 0}. C denotes constants that may change from line to line.
P[f](x+iy) = (y/π)∫ f(t)dt/((t−x)²+y²) is the Poisson integral.

**Dictionary.** φ(z) = −iψ(iz) (Re z ≥ 0), ψ(z) = iφ(−iz) (Im z ≥ 0). For x > 0: φ(−ix) = −iψ(x), hence

(0.1) cos φ(−ix) = cosh ψ(x) = cosh u cos v + i sinh u sin v, and (−ix)^p = e^{−iπp/2}x^p, Im(−ix)^p = −s x^p.

ψ is called *symmetric* if ψ(−z̄) = −conj ψ(z), i.e. φ(z̄) = conj φ(z); on ℝ this says that u is odd and v is even.

**Definition.** Let L > 0. A *solution with constant L* is an analytic ψ: ℍ → ℍ, continuous on the closed half-plane, with ψ(0) = 0, (EQ), and
ψ(iy)/(iy) → 1 as y → +∞.

**Standard facts used.**
- (S1) *Chebyshev alternation.* If V ⊂ C[a,b] is a real Haar space of dimension n and f ∈ C[a,b]∖V is real, there is exactly one best approximant v_0 ∈ V and there are
  n+1 points t_0 < … < t_n of [a,b] at which f − v_0 = ±‖f−v_0‖ with alternating signs. Used for V = polynomials of degree ≤ d on [0,1] (dimension d+1).
- (S2) *Herglotz.* If ψ: ℍ → ℍ is analytic and continuous on the closed half-plane, v = Im ψ|_ℝ, then ∫v/(1+t²) < ∞ and
  ψ(z) = αz + b + (1/π)∫(1/(t−z) − t/(1+t²))v(t)dt, α = lim ψ(iy)/(iy) ≥ 0, b = Re ψ(i). (The representing measure is lim_{ε→0}(1/π)Im ψ(t+iε)dt = v dt/π by
  locally uniform convergence.) Every analytic f: ℍ → closure of ℍ satisfies |f(z)| ≤ C_f(1+|z|²)/Im z, because |1/(t−z) − t/(1+t²)|(1+t²) = |(1+tz)/(t−z)| = |z + (1+z²)/(t−z)| ≤ 2(1+|z|²)/Im z.
  Also ∫_ℝ(1/(t−z) − t/(1+t²))dt = iπ for z ∈ ℍ.
- (S3) *Jensen's formula.* (S4) If H is entire of exponential type ≤ 1 and |H| ≤ B on ℝ, then |H(z)| ≤ Be^{|Im z|} (Phragmén–Lindelöf; Boas, *Entire functions*, Thm 6.2.4).
- (S5) Schwarz reflection; extended maximum principle: a bounded harmonic function whose boundary limits lie in [A,B] at all boundary points except one (here ∞) has values in [A,B].

**Lemma 0.** Let ψ be a solution with constant L.
(a) For x ≠ 0: 0 < v(x) < π, u(x) has the sign of x, and |sinh u(x)| ≥ |x|^p/L.
(b) ψ is injective on ℝ.
(c) ψ extends analytically to a neighbourhood of ℝ∖{0}, and Im sinh ψ(x) > 0 for x ≠ 0.
(d) ψ(z) = z + b + (1/π)∫(1/(t−z) − t/(1+t²))v(t)dt; so Im(ψ(z) − z) = P[v](z) ∈ [0,π] on ℍ, b = 0 if ψ is symmetric, and
 |Re(ψ(z) − z)| ≤ C(1 + log(2+|z|)) + 2log⁺(1/Im z), z ∈ ℍ.

*Proof.* (a) v ≥ 0 on ℝ by continuity. By (EQ) sin v(x) ≠ 0 for x ≠ 0, so on (0,∞) the continuous function v avoids πℤ; as v(0) = 0 and v ≥ 0, 0 < v < π there; the same on (−∞,0).
Then sin v ∈ (0,1] and (EQ) gives the rest. (b) Im cosh ψ(x) = sinh u sin v = sgn(x)|x|^p/L is strictly increasing. (c) On Q ∪ (0,∞) the function cosh ψ(z) − (i/L)z^p is continuous,
analytic in Q and, by (EQ), real on (0,∞); so it extends across (0,∞) by reflection, hence so does cosh ψ. Im sinh ψ(x) = cosh u sin v > 0, so cosh has a local analytic inverse at ψ(x) and
ψ = (local inverse)∘cosh ψ extends. For x < 0 use cosh ψ(z) + (i/L)(−z)^p. (d) The representation is (S2) with α = 1. If ψ is symmetric, ψ(i) is purely imaginary, so b = Re ψ(i) = 0. Let z = x+iy.
For y ≥ 1: the kernel is |1+tz|/(|t−z|(1+t²)); for |t| ≥ 2|z|+2 it is ≤ 2(1+|t||z|)/(|t|(1+t²)), whose integral over this range is ≤ C; for |t| < 2|z|+2 it is ≤ 1/|t−z| + |t|/(1+t²)
with |t−z| ≥ max(1,|t−x|), whose integral is ≤ C log(2+|z|). For 0 < y < 1: ∂_y Re(ψ−z) = −(1/π)∫2y(t−x)((t−x)²+y²)^{−2}v(t)dt has absolute value ≤ ∫_ℝ2y|τ|(τ²+y²)^{−2}dτ = 2/y;
integrate from y to 1. ∎

**Lemma 1 (from ψ to F).** Let ψ be a *symmetric* solution with constant L and φ(z) = −iψ(iz). Then F_L(z) := z^p + σL|s|cos φ(z), Re z ≥ 0, extends to an even entire function, real on ℝ,
of exponential type ≤ 1. For y ≥ 0

(0.2) φ(y) = y + P[v](iy) ∈ ℝ, σ(F_L(±y) − y^p) = L|s|cos φ(y), and ‖|x|^p − F_L‖_ℝ = L|s|.

There are 0 = y_0 < y_1 < … with φ(y_j) = jπ, y_j = jπ − P[v](iy_j) ∈ ((j−1)π, jπ) for j ≥ 1, σ(F_L(±y_j) − y_j^p) = (−1)^jL|s|. In particular **L|s| ≥ A(p)**.

*Proof.* F_L is continuous on {Re z ≥ 0} and analytic in ℍ_r. By (0.1) and (EQ), for x > 0, Im F_L(−ix) = −sx^p + σL|s|sinh u sin v = −sx^p + σ|s|x^p = 0; since φ(z̄) = conj φ(z), F_L is
real on the whole imaginary axis and on [0,∞). Reflection in the imaginary axis, F_L(z) := conj F_L(−z̄) for Re z ≤ 0, gives an entire function; with F_L(z̄) = conj F_L(z) this is F_L(−z) = F_L(z).
By Lemma 0(d), |Im φ(z)| = |Re ψ(iz)| ≤ |Im z| + C(1+log(2+|z|)) + 2log⁺(1/Re z), so |F_L(z)| ≤ C(2+|z|)^C(1+|Re z|^{−2})e^{|Im z|} for Re z ≠ 0. log|F_L| is subharmonic, so the area mean over D(z,1)
gives |F_L(z)| ≤ C(2+|z|)^Ce^{|Im z|} for all z: exponential type ≤ 1. φ(y) = −iψ(iy) = Im ψ(iy) = y + P[v](iy) by Lemma 0(d) and symmetry, which gives (0.2) with "≤" in the last formula.
φ is continuous, φ(0) = 0, φ(y) → ∞; put y_j = min{y ≥ 0: φ(y) = jπ}; these increase by the intermediate value theorem. 0 < P[v](iy) < π for y > 0 by Lemma 0(a). Finally F_L competes in the definition of A(p). ∎

**Lemma 2 (Descartes' rule).** Let f(t) = Σ_{i≥0}b_it^{β_i} be a finite sum, or an infinite one with β_i ↑ ∞ such that it and all its termwise derivatives converge absolutely and locally uniformly on (0,∞); real b_i, not all 0,
β_0 < β_1 < … real. If the sequence (b_i) (zeros discarded) has V < ∞ sign changes, f has at most V zeros in (0,∞), counted with multiplicity.

*Proof.* Induction on V. If V = 0, f ≠ 0 on (0,∞). If V ≥ 1, take β strictly between two consecutive (nonzero-coefficient) exponents at which the sign changes. g(t) = t^{β+1}(t^{−β}f)' = Σ(β_i−β)b_it^{β_i} has V−1 sign changes.
By Rolle's theorem with multiplicities, if f has at least n zeros then g has at least n−1; so n − 1 ≤ V − 1. ∎

---

## 1. The polynomials

By uniqueness P_n is real and even, so E_{2m+1} = E_{2m}, P_{2m+1} = P_{2m}, and P_{2m}(x) = q(x²) where q is the best approximant of t^{p/2} on [0,1] of degree ≤ m, with the same error. Let m ≥ k+1. I treat two families at once.

- **Family I**: ℓ = m+1, M = E_{2m}(p), P = P_{2m}.
- **Family II**: ℓ = m, M any number > E_{2m−2}(p), P(x) = q(x²) with q chosen as follows. For c ∈ ℝ let e(c) = min over r of degree ≤ m−1 of ‖t^{p/2} − ct^m − r‖_{C[0,1]}. e is convex, hence continuous, e(0) = E_{2m−2}(p), and
 e(c) ≥ |c|dist(t^m,𝒫_{m−1}) − ‖t^{p/2}‖ → ∞. So there is c with sgn c = σ(−1)^m and e(c) = M. Let q = ct^m + r_c with r_c optimal.

Write P(x) = Σ_{j=0}^m a_jx^{2j} and G(z) = σ(P(z) − z^p)/M for Re z ≥ 0; ε_j := σ(−1)^ja_j.

**Lemma 3.** In both families:
(i) |G| ≤ 1 on [0,1], and |G| = 1 on [0,1] exactly at ℓ+1 points 0 = y_0 < y_1 < … < y_ℓ = 1, where G(y_j) = (−1)^j.
(ii) G' ≠ 0 on (0,∞)∖{y_1,…,y_{ℓ−1}}, and (−1)^ℓG(x) → +∞ as x → +∞. (iii) σ(−1)^ℓa_m > 0. (iv) ε_0 = M > 0. In family I, ε_j > 0 for j ≤ k and ε_j < 0 for k+1 ≤ j ≤ m. In family II there is j_0 ∈ {k,…,m−1} with
ε_j ≥ 0 for j ≤ k, ε_j ≤ 0 for k < j ≤ j_0, ε_j ≥ 0 for j > j_0.

*Proof.* By (S1) (dimension m+1 in family I; dimension m, function t^{p/2} − ct^m, in family II) t^{p/2} − q(t) takes the values ±M alternately at ℓ+1 or more points of [0,1]. At least ℓ−1 of them are in (0,1), and there
g(t) = (p/2)t^{p/2−1} − Σ_{j=1}^m ja_jt^{j−1} vanishes. The exponents of g in increasing order are 0,…,k−1, p/2−1, k,…,m−1 (m+1 of them; p/2−1 ∈ (k−1,k)). Let ω_i, i = 0,…,m, be the signs of the coefficients in this order: ω_{j−1} = −sgn a_j for 1 ≤ j ≤ k, ω_k = +,
ω_j = −sgn a_j for k+1 ≤ j ≤ m. Put ω̃_i = (−1)^{i−k}ω_i. Then ω̃_k = +, ω̃_{j−1} = sgn ε_j for 1 ≤ j ≤ k, and ω̃_j = −sgn ε_j for j ≥ k+1. Let V be the number of sign changes of (ω_i); V ≤ m, and V = m iff all ω_i ≠ 0 and ω alternates, iff ω̃ ≡ +. By Lemma 2, V ≥ ℓ−1.

Family I: V = m, so ω̃ ≡ +: this is (iv) for j ≥ 1, and ε_m < 0 is (iii). Family II: a_m = c, so ε_m = σ(−1)^mc > 0, which is (iii), and ω̃_m = −; so V ≠ m, V = m−1 = ℓ−1, and at most one ω_i vanishes.
If no ω_i vanishes, exactly one pair of neighbours (i_*,i_*+1) has equal signs, and ω̃ is constant on {i ≤ i_*} and on {i > i_*}, with opposite signs. As ω̃_k = + and ω̃_m = −, k ≤ i_* < m, ω̃ = + up to i_* and − after it; put j_0 = i_*.
If exactly one ω_{i_*} vanishes, then i_* ≠ k, m and the remaining signs alternate; so ω̃ is constant on {i < i_*} and on {i > i_*}, and if both sets are nonempty the two signs are opposite (ω_{i_*−1} = −ω_{i_*+1} and the parities of i_*±1 agree). i_* = 0 is impossible since ω̃_k ≠ ω̃_m; so k < i_* < m, ω̃ = + before i_* and − after it; put j_0 = i_*.
In both cases this is (iv) for j ≥ 1.

In both cases V = ℓ−1, so by Lemma 2 g has at most ℓ−1 zeros in (0,∞); hence exactly ℓ−1, all simple and in (0,1), and these are the interior points where |t^{p/2}−q| = M; so there are exactly ℓ+1 such points in [0,1] and 0, 1 are among them. In terms of x = √t this is (i) up to a common sign and the first part of (ii).
On [y_{ℓ−1},∞) G is strictly monotone, G(y_{ℓ−1}) = −G(1), so G(x) tends to sgn(G(1))·∞; as 2m > p, G(x) ~ σa_mx^{2m}/M, so sgn G(1) = sgn(σa_m) = (−1)^ℓ. By alternation G(y_j) = (−1)^{ℓ−j}G(1) = (−1)^j. In particular σa_0/M = G(0) = 1, i.e. ε_0 = M. ∎

**Lemma 4.** For y > 0, Im G(iy) = −|s|y^p/M < 0; and G(Q) ∩ [−1,1] = ∅.

*Proof.* P(iy) is real and Im(iy)^p = sy^p; so Im G(iy) = −σsy^p/M. Let τ ∈ (−1,1), f = G − τ. By Lemma 3 the zeros of f on [0,∞) are τ_1 < … < τ_ℓ, one in each (y_{j−1},y_j), all simple; f(0) = 1−τ > 0; f ≠ 0 on the positive imaginary axis. Take R large and ε small and let 𝒞 be the positively oriented
boundary of {z ∈ Q: |z| < R} minus the discs D(τ_j,ε). (f is continuous on the closure and analytic near it except at 0, where f is continuous and ≠ 0; so the argument principle applies.) Change of arg f along 𝒞:
on the real segments 0; on each small half-circle, traversed clockwise, exactly −π (half of the change over the full circle, by the symmetry f(z̄) = conj f(z)), in total −ℓπ; on |z| = R, 0 ≤ arg z ≤ π/2, f = (σa_m/M)z^{2m}(1+o(1)), so mπ + o(1);
on the segment from iR to 0, Im f < 0 except at the end point 0 where f > 0, so arg f stays in [−π,0], ends at 0, and at iR, f(iR) = (σa_m(−1)^m/M)R^{2m}(1+o(1)) where σa_m(−1)^m has the sign (−1)^{ℓ+m}: arg f(iR) = −(ℓ−m)π + o(1) (recall ℓ−m ∈ {0,1}); the change is (ℓ−m)π + o(1).
The sum is o(1), hence 0. So f has no zeros in Q. Thus G(Q)∩(−1,1) = ∅; G(Q) is open, so ±1 ∉ G(Q). ∎

**Lemma 5.** There is a unique continuous φ_m: closure(Q) → {Im w ≥ 0}, analytic in Q, with φ_m(Q) ⊂ ℍ, cos φ_m = G, φ_m(0) = 0. It is real on [0,1]; and

(1.1) 0 ≤ Re φ_m(z) − 2ℓ Re arcsin z ≤ π for z ∈ Q.

*Proof.* w ↦ e^{iw} is a covering ℍ → 𝔻∖{0} and ζ ↦ (ζ+1/ζ)/2 is a bijection 𝔻∖{0} → ℂ∖[−1,1]; so cos: ℍ → ℂ∖[−1,1] is a covering. Q is simply connected, so by Lemma 4 G|_Q has a lift φ_m: Q → ℍ, unique up to adding 2πn.
*Continuity at the boundary* (this argument is used again below): let z_0 be a boundary point. cos^{−1}(G(z_0)) is a discrete set, invariant under 2πℤ; for small ε the discs of radius ε around its points are disjoint and there is δ > 0 such that cos w ∈ D(G(z_0),δ) implies that w is in one of these discs (cos is a proper map
of ℂ/2πℤ to ℂ). For small r, Q∩D(z_0,r) is connected and G maps it into D(G(z_0),δ); so φ_m maps it into one disc. As ε is arbitrary, φ_m has a finite limit at z_0. So φ_m extends continuously, φ_m(0) ∈ 2πℤ, and we normalize φ_m(0) = 0.

*Boundary values.* On [0,1], cos φ_m = G ∈ [−1,1], so φ_m is real; by reflection it is analytic on (0,1), and φ_m' ≥ 0 there because Im φ_m > 0 above and = 0 on (0,1). G maps each [y_j,y_{j+1}] homeomorphically onto [−1,1], so φ_m maps it homeomorphically onto an interval [nπ,(n+1)π]; as φ_m is nondecreasing and φ_m(0) = 0,
φ_m(y_j) = jπ, φ_m(1) = ℓπ. On (1,∞), G is real and |G| > 1; writing φ_m = ξ+iη this gives sin ξ sinh η = 0, η ≠ 0, so ξ ∈ πℤ and by continuity Re φ_m = ℓπ on [1,∞). For z = iy, y > 0, −sin ξ sinh η = Im G(iy) < 0 with η ≥ 0; so η > 0, sin ξ > 0; ξ(y) avoids πℤ for y > 0 and tends to 0 as y → 0; so 0 < Re φ_m(iy) < π.

*Boundedness.* As z → ∞ in closure(Q), |G| → ∞, so Im φ_m → ∞ and −iφ_m = log(2G) − log(1+e^{2iφ_m}) for continuous branches on {z ∈ closure(Q): |z| > R}; so Re φ_m = −arg G + O(1) = −2m arg z + O(1) is bounded there, hence bounded on Q.
arcsin maps Q conformally onto {0 < Re w < π/2, Im w > 0}, is continuous on the closure, real on [0,1], with real part π/2 on [1,∞) and 0 on iℝ_+. Let h_m = Re φ_m − 2ℓRe arcsin z. φ_m − 2ℓarcsin is real on (0,1), so by reflection h_m(z̄) := h_m(z) is harmonic and bounded in ℍ_r∖[1,∞), continuous on its closure, with
boundary values 0 on both sides of [1,∞) and Re φ_m(iy) ∈ [0,π) on the imaginary axis. By (S5) 0 ≤ h_m ≤ π. ∎

---

## 2. The scaling limit

Let N = 2m, Φ_m(z) = φ_m(z/N), extended to ℍ_r∖[N,∞) by Φ_m(z̄) = conj Φ_m(z); λ_m = N^pM_m; P*_m(z) = N^pP(z/N), an even real polynomial of degree 2m. Then

(2.1) P*_m(z) = z^p + σλ_m cos Φ_m(z), Re z ≥ 0, z ∉ (N,∞).

**Lemma 6.** Let m → ∞ through a sequence, in family I or II, with λ_m bounded. Then along a subsequence λ_m → λ ∈ (0,∞), P*_m → F_* locally uniformly in ℂ, Φ_m → φ locally uniformly in ℍ_r, where F_* is entire, even and real,
F_*(z) = z^p + σλcos φ(z) in ℍ_r, φ extends continuously to {Re z ≥ 0}, φ(0) = 0, φ(z̄) = conj φ(z), and 0 ≤ Re φ(z) − Re z ≤ π. The function ψ(z) := iφ(−iz) is a **symmetric solution with constant L = λ/|s|**, and Im(ψ(z)−z) ∈ [0,π].

*Proof.* Put H_m(z) = Φ_m(z) − 2ℓarcsin(z/N), analytic in ℍ_r∖[N,∞), real on (0,N), with 0 ≤ Re H_m ≤ π by (1.1). So |H_m'(z)| ≤ C/dist(z, iℝ∪[N,∞)). The Re H_m form a normal family of harmonic functions; as Im H_m = 0 on (0,N), a subsequence of H_m converges locally uniformly in ℍ_r. Since 2ℓ/N = ℓ/m → 1,
2ℓarcsin(z/N) → z. So Φ_m → φ along a subsequence and 0 ≤ Re φ(z) − Re z ≤ π in ℍ_r. We may also assume λ_m → λ ∈ [0,∞).

*Bounds near the imaginary axis.* Let |z| ≤ R, N ≥ 2R+2, x = Re z > 0. Integrating H_m' from 1 to 1+iIm z to z gives |Im H_m(z)| ≤ C_R(1+log⁺(1/x)). Also |2ℓarcsin(z/N)| ≤ C_R. By (2.1) and evenness, |P*_m(z)| ≤ C_R(1+|Re z|^{−C_R}) for |z| ≤ R, Re z ≠ 0, uniformly in m. So log⁺|P*_m| ≤ C_R(1+log⁺(1/|Re z|)), and since
log⁺|P*_m| is subharmonic the area mean over D(z,1) bounds P*_m uniformly on |z| ≤ R−1. By Montel a further subsequence converges locally uniformly in ℂ to an entire function F_*, even and real, and (2.1) gives F_* = z^p + σλcos φ in ℍ_r.
If λ were 0, the even entire function F_* would be equal to z^p on ℍ_r; so z^p would extend to an even entire function, which is false because p is not an even integer. So λ > 0.

*Boundary values.* cos φ = σ(F_* − z^p)/λ is continuous on {Re z ≥ 0}; by the continuity argument of Lemma 5 so is φ. cos φ(0) = lim σP*_m(0)/λ_m = lim G_m(0) = 1, so φ(0) ∈ 2πℤ. Moreover cos Φ_m(x) = σ(P*_m(x)−x^p)/λ_m → G_*(x) := σ(F_*(x)−x^p)/λ uniformly on [0,1], and G_*(0) = 1. Choose δ > 0 with G_* > 1/2 on [0,δ]; for large m, cos Φ_m > 0 on [0,δ]; as Φ_m is real and continuous there and Φ_m(0) = 0,
|Φ_m| < π/2 on [0,δ]; so |φ| ≤ π/2 on (0,δ] and φ(0) = 0.

*The map ψ.* ψ is continuous on the closed upper half-plane, ψ(0) = 0, symmetric, Im ψ(z) − Im z = Re φ(−iz) − Re(−iz) ∈ [0,π]; so ψ: ℍ → ℍ and ψ(iy)/(iy) → 1 (ψ(iy) is purely imaginary by symmetry). For x > 0, by (0.1), sinh u sin v = Im cos φ(−ix) = (σ/λ)Im(F_*(−ix) − (−ix)^p) = σsx^p/λ = |s|x^p/λ, because F_*(−ix) is real. For x < 0 use
u(−x) = −u(x), v(−x) = v(x). So (EQ) holds with L = λ/|s|. ∎

For later use: with F_*(z) = Σa*_jz^{2j}, ε*_j := σ(−1)^ja*_j = lim ε_j(P*_m), and for x > 0

(2.2) λ Re cosh ψ(x) = Σ_jε*_jx^{2j} − σcos(πp/2)x^p, λ Im cosh ψ(x) = |s|x^p, ε*_0 = λ.

Family I: ε*_j ≥ 0 for j ≤ k, ε*_j ≤ 0 for j > k. Family II: after passing to a subsequence, there is j_0 ∈ {k,k+1,…}∪{∞} with ε*_j ≥ 0 for j ≤ k, ≤ 0 for k < j ≤ j_0, ≥ 0 for j > j_0. Hence, by Lemma 2,

(2.3) Re cosh ψ has at most one zero on (0,∞) in family I and at most two in family II. (Note Re cosh ψ(x) = 0 iff v(x) = π/2.)

---

## 3. Behaviour at infinity up to the real axis; univalence

**Lemma 7.** Let ψ be a symmetric solution with constant L such that v − π/2 has a constant (weak) sign on (x_0,∞) for some x_0 > 0. Then v(x) → v_∞ ∈ {0,π} as x → ±∞, and for |x| ≥ T_0

(3.1) |v(x)−v_∞| + |v'(x)| ≤ C|x|^Ce^{−|x|}.

With κ = v − v_∞ (even, integrable) and z → ∞ in the closed upper half-plane, uniformly,

(3.2) ψ(z) = z + iv_∞ + (1/π)∫κ(t)dt/(t−z) = z + iv_∞ − (1/(πz))∫κ + O(|z|^{−3}). In particular ψ(z)/z → 1.

*Proof.* Let χ = ψ − z. *(1) Upper and lower bounds for Re ψ off the axis.* Let x ≥ x_0+2, x ≥ 1, 0 < y ≤ 1. In ∂_yRe χ(x+iy) = −(1/π)∫2y(t−x)((t−x)²+y²)^{−2}v(t)dt we may replace v by w = v or w = v − π/2, so that 0 ≤ w ≤ π/2 for |t−x| ≤ 1. The parts t > x and t < x of the integral over |t−x| ≤ 1 have opposite signs and each is
at most (1/π)(π/2)∫_0^12yτ(τ²+y²)^{−2}dτ ≤ 1/(2y); the part |t−x| > 1 is at most 2∫_1^∞2yτ^{−3}dτ ≤ 2. So |∂_yRe χ| ≤ 1/(2y) + 2, and with Lemma 0(d) at height 1,

(3.3) |Re ψ(x+iy) − x| ≤ C log(2+x) + ½log(1/y), x ≥ max(x_0+2,1), 0 < y ≤ 1.

*(2) The function K.* K(z) = cosh ψ(z) − (i/L)z^p is real on (0,∞), so it extends to an analytic function on ℍ_r with K(z̄) = conj K(z); K(x) = Re cosh ψ(x) = cosh u cos v. Let x_1 be large. By (3.3) |K(z)| ≤ Ce^{x_1}x_1^C|Im z|^{−1/2} on D(x_1,1)∖ℝ; |Im z|^{−1/2} is integrable, so area means give |K| ≤ Ce^{x_1}x_1^C on D(x_1,½)
and |K'| ≤ Ce^{x_1}x_1^C on D(x_1,¼).

*(3) Lower bound on the axis.* Let z_1 = x_1+iη, η = x_1^{−B}. By (3.3) Re ψ(z_1) ≥ x_1 − C log x_1 − (B/2)log x_1, so |cosh ψ(z_1)| ≥ sinh Re ψ(z_1) ≥ ¼e^{x_1}x_1^{−C−B/2} and
|K(x_1)| ≥ |K(z_1)| − η sup|K'| ≥ ¼e^{x_1}x_1^{−C−B/2} − Cx_1^p − Ce^{x_1}x_1^{C−B}. Fix B > 4C; then for large x_1, cosh u(x_1) ≥ |K(x_1)| ≥ e^{x_1}x_1^{−C'}. By (EQ), sin v(x) = x^p/(L sinh u(x)) ≤ Cx^Ce^{−x}. As v is continuous with values in (0,π), v → 0 or v → π, and |v−v_∞| ≤ (π/2)sin v for large x.
*(4) Derivative.* ψ'sinh ψ = K' + (ip/L)x^{p−1} on (0,∞), so v' = Im[(K' + (ip/L)x^{p−1})/sinh ψ] = [−K'cosh u sin v + (p/L)x^{p−1}sinh u cos v]/|sinh ψ|², |sinh ψ| ≥ sinh u, whence |v'| ≤ |K'|coth u · sin v/sinh u + px^{p−1}/(L sinh u) ≤ Cx^Ce^{−x}. This is (3.1); v is even.

*(5) Expansion.* By Lemma 0(d), ∫(1/(t−z) − t/(1+t²))dt = iπ and evenness of κ, ψ(z) − z − iv_∞ = 𝒞κ(z) := (1/π)∫κ(t)dt/(t−z). From 1/(t−z) = −1/z − t/z² − t²/z³ + t³/(z³(t−z)) and evenness of κ, 𝒞κ(z) = −(1/(πz))∫κ − (1/(πz³))∫t²κ + z^{−3}𝒞[t³κ](z). It remains to see that 𝒞f, f = t³κ, is bounded for |z| ≥ T_0+3, Im z > 0
(then also on ℝ by continuity). If Im z ≥ 1, |𝒞f| ≤ ∫|f|. If 0 < y < 1 then |x| ≥ T_0+1, and |𝒞f(z)| ≤ ∫_{|t−x|≥1}|f| + 2sup_{|t|≥T_0}|f'| + |f(x)||∫_{−1}^1dτ/(τ−iy)| ≤ C, the last integral being bounded by π. ∎

**Lemma 8 (univalence).** Let ψ be a solution with ψ(z)/z → 1 as z → ∞ in the closed half-plane. Then ψ is univalent in ℍ; γ = ψ(ℝ) is a simple curve tending to ∞ at both ends, γ ⊂ {0 ≤ Im w < π}; ψ(ℍ) is the component of ℂ∖γ containing {Im w ≥ π}.

*Proof.* f = 1/(ψ+i) is analytic in ℍ, continuous on the closed half-plane including ∞, f(∞) = 0, f ≠ 0 elsewhere; by Lemma 0(b) f is injective on ℝ∪{∞}. So J = f(ℝ∪{∞}) is a Jordan curve. By the argument principle (after a Möbius map of ℍ onto the disc, on circles of radius r → 1) the number of solutions in ℍ of f = ω, ω ∉ J, is the winding number of f|_{ℝ∪∞} around ω: 0 outside J
and a constant equal to ±1 inside J, hence +1. f(ℍ) is open and contains no point outside J, so it does not meet J. So f: ℍ → int J is bijective; since 0 ∈ J, ω ↦ 1/ω − i maps int J onto a component of ℂ∖γ. γ ⊂ {0 ≤ Im w < π} by Lemma 0(a), so {Im w ≥ π} is a connected set disjoint from γ, and it meets ψ(ℍ) because Im ψ(iy) → ∞. ∎

---

## 4. Monotonicity of v for family I; proof of B2 and B3

**Proposition 9.** Let ψ be a limit obtained from family I by Lemma 6. Then v' > 0 on (0,∞), v(0) = 0 and v(x) → π as x → ±∞.

*Proof.* Let Γ(x) = cosh ψ(x), x > 0; real-analytic with values in ℍ. By (2.2)
Re Γ/x^p = λ^{−1}Σε*_jx^{2j−p} − const has derivative λ^{−1}Σ(2j−p)ε*_jx^{2j−p−1}, in which every term is ≤ 0 (ε*_j ≥ 0 if 2j < p, ≤ 0 if 2j > p) and the term j = 0 is −px^{−p−1} < 0. As Im Γ = x^p/L,

(4.1) cot arg Γ(x) = L Re Γ/x^p has a strictly negative derivative on (0,∞); so arg Γ ∈ (0,π) has a strictly positive derivative, i.e. Im(Γ'/Γ) > 0.

In the same way (d/dx)(Re Γ'/x^{p−1}) = λ^{−1}Σ_{j≥1}2j(2j−p)ε*_jx^{2j−p−1} ≤ 0, and Im Γ' = px^{p−1}/L > 0; so

(4.2) α(x) := arg Γ'(x) ∈ (0,π) is nondecreasing.

Let ϑ(x) = arg sinh ψ(x) ∈ (0,π) (Lemma 0(c)); cot ϑ = tanh u cot v. Since ψ' = Γ'/sinh ψ, v' = (|Γ'|/|sinh ψ|)sin(α−ϑ), α−ϑ ∈ (−π,π); so sgn v' = sgn(α−ϑ).

*Where v < π/2.* Let X = sup{x > 0: v < π/2 on (0,x)} ∈ (0,∞]. At a point x_1 ∈ (0,X) with v'(x_1) = 0 we have 0 < Im Γ'(x_1) = u'(x_1)cosh u sin v, so u'(x_1) > 0, and −ϑ'(x_1)/sin²ϑ = u'(x_1)cot v/cosh²u > 0, so ϑ'(x_1) < 0 and

(4.3) (α−ϑ)'(x_1) > 0 at every zero x_1 of v' in (0,X).

Suppose v'(x_2) ≤ 0 for some x_2 ∈ (0,X). As v(0) = 0 < v(x_2) there is x_3 ∈ (0,x_2) with v'(x_3) > 0. Let x_1 be the first point of (x_3,x_2] where v' ≤ 0. Then v'(x_1) = 0, α−ϑ > 0 on [x_3,x_1) and = 0 at x_1, so (α−ϑ)'(x_1) ≤ 0, contradicting (4.3). So v' > 0 on (0,X).

*Where v ≥ π/2.* If X < ∞ then Re Γ(X) = 0 and by (4.1) Re Γ < 0 on (X,∞), i.e. v > π/2 there. On [X,∞): cot v ≤ 0, so cot arg Γ = coth u cot v ≤ tanh u cot v = cot ϑ, i.e. arg Γ ≥ ϑ; and Im(Γ'/Γ) > 0 gives α > arg Γ. So α > ϑ and v' > 0.

*Limit.* v is strictly increasing on [0,∞), 0 < v < π, and v = π/2 at most once; so Lemma 7 applies and v_∞ ∈ {0,π}; as v increases from 0, v_∞ = π. ∎

**Proof of B2.** By B1, for n = 2m: λ_m = (2m)^pE_{2m}(p) → μ(p) and P*_m → F locally uniformly (family I). By Lemma 6 F = z^p + σμ(p)cos φ on ℍ_r, and by continuity on {Re z ≥ 0}, with ψ a symmetric solution with constant L_0 = μ(p)/|s|. By Proposition 9 and Lemma 7 ψ(z)/z → 1 in the closed half-plane; Lemma 8 gives univalence, the simple curve and the region above it.
Lemma 0(a) gives u > 0, 0 < v < π on (0,∞). For p = 1, sgn(x)|x|^p = x, so this is the printed Conjecture 7.1 (with the letter φ there denoting ψ). ∎ (§9 shows that B1 itself follows from the same lemmas, so nothing rests on the citation.)

**Proof of B3.** Monotonicity and limits: Proposition 9 (even v' > 0 on (0,∞)). With v_∞ = π, κ = −ρ, (3.2) is the claimed formula with c_1 = (1/π)∫ρ > 0. On the real axis u(x) = Re ψ(x) = x + c_1/x + O(x^{−3}), x → +∞, so by (EQ) sin ρ(x) = x^p/(L_0 sinh u(x)) = (2/L_0)x^pe^{−x}(1 + O(1/x)), and ρ = sin ρ(1 + O(ρ²)). ρ is even. ∎

---

## 5. Uniqueness: two lemmas and the proof of B4

**Lemma 10 (same L).** Let ψ_1, ψ_2 be solutions with the same constant L. Then ψ_1 − ψ_2 = az/N(z) with a ∈ ℝ and an analytic N: ℍ → ℍ. If (a) both are symmetric, or (b) v_1(x), v_2(x) → π as x → ±∞, then ψ_1 = ψ_2.

*Proof.* D = ψ_1 − ψ_2. For real x ≠ 0 let X(x) = ∫_0^1sinh(ψ_2(x)+τD(x))dτ, so that D(x)X(x) = cosh ψ_1(x) − cosh ψ_2(x), which is **real** by (EQ). For x > 0 the points ψ_1(x), ψ_2(x) lie in the convex set {Re w > 0, 0 < Im w < π}, for x < 0 in {Re w < 0, 0 < Im w < π}; on both sets Im sinh w = cosh(Re w)sin(Im w) > 0. So X(x) ∈ ℍ for all x ≠ 0.
Let θ = arg X: ℝ∖{0} → (0,π); by Lemma 0(c) it is real-analytic. Put

 N(z) = exp((1/π)∫_ℝ(1/(t−z) − t/(1+t²))θ(t)dt), z ∈ ℍ.

Im log N = P[θ] ∈ (0,π), so N: ℍ → ℍ. Near x_0 ≠ 0 let θ̂ be the analytic extension of θ; Im(log N − iθ̂) is harmonic in a half-disc and has boundary values 0; by reflection log N, and N, extend analytically across ℝ∖{0}, and arg N(x) = θ(x), so N(x)/X(x) > 0. Therefore T := DN = (DX)(N/X) is real on ℝ∖{0} and extends by T(z̄) = conj T(z) to an analytic function on ℂ∖{0}.

*T is a Laurent polynomial.* By (S2), |T(z)| ≤ C(1+|z|²)²/|Im z|². On |z| = R, |z²−R²| = 2R|Im z|, so |(z²−R²)²T(z)| ≤ 4CR²(1+R²)² there (by continuity also at ±R). If T = Σa_nz^n, the n-th Laurent coefficient of (z²−R²)²T is a_{n−4} − 2R²a_{n−2} + R⁴a_n; so |a_{n−4} − 2R²a_{n−2} + R⁴a_n| ≤ 4C(1+R²)²R^{2−n}. Dividing by R⁴ and letting R → ∞ gives a_n = 0 for n ≥ 3; letting R → 0 gives a_{n−4} = 0 for n ≤ 1.
So T = Σ_{n=−2}^2a_nz^n, a_n ∈ ℝ.

*Behaviour at 0 and ∞.* D(iy) = o(y) as y → ∞ and |N(iy)| ≤ Cy for y ≥ 1, so a_2 = 0. As y → 0, D(iy) → 0. Moreover

(5.1) log|N(iy)| = (1/π)∫_0^∞ [t(1−y²)/((t²+y²)(1+t²))](θ(t)−θ(−t))dt.

There is δ > 0 such that v_1, v_2 < π/2 on (−δ,δ); there Re sinh w = sinh(Re w)cos(Im w) has the sign of x on the segment between ψ_1(x) and ψ_2(x); so θ(t) < π/2 < θ(−t) for 0 < t < δ. So for 0 < y < 1 the part of (5.1) over (0,δ) is ≤ 0 and the part over (δ,∞) is ≤ ∫_δ^∞dt/(t(1+t²)). So N(iy) is bounded as y → 0, T(iy) → 0, and a_{−2} = a_{−1} = a_0 = 0. Hence T = az.

(a) If both are symmetric, X(−x) = −conj X(x), θ(−t) = π − θ(t), and the substitution t → −t gives log N(−z̄) = conj(log N(z)) + iπ, i.e. N(−z̄) = −conj N(z). So T(−z̄) = conj T(z) = T(z̄): T is even and a = 0.
(b) If v_1, v_2 → π at ±∞ then, since |sinh u_i(x)| ≥ |x|^p/L → ∞ (Lemma 0(a)) and cot arg sinh w = tanh(Re w)cot(Im w), the values of sinh on the segment have arguments tending to π as x → +∞ and to 0 as x → −∞; so θ(t) − θ(−t) → π as t → ∞. Let 0 < ε < 1 and let t_0 be such that θ(t)−θ(−t) ≥ (1−ε)π for t ≥ t_0. For y > 1, (5.1) gives
log|N(iy)| ≤ C − (1−ε)∫_{t_0}^∞(t/(1+t²) − t/(t²+y²))dt ≤ C − (1−ε)log y. So |T(iy)| = o(y)·O(y^{−1+ε}) = o(y^ε), and a = 0.
In both cases D = 0. ∎

**Lemma 11 (zero counting).** Let F_1 be entire of exponential type ≤ 1, real on ℝ, M_1 = ‖|x|^p − F_1‖_ℝ < ∞, and suppose that for a fixed sign σ' and points 0 = y_0 < y_1 < …

(5.2) σ'(F_1(±y_j) − y_j^p) = (−1)^jM_1 for all j ≥ 0, and limsup_{j→∞}(y_j − (j−1)π) < π/2.

If F_2 is entire of exponential type ≤ 1 and ‖|x|^p − F_2‖_ℝ ≤ M_1, then F_2 = F_1. In particular M_1 = A(p) and F_1 is the unique best approximant.

*Proof.* First let F_2 be real on ℝ. H = σ'(F_1 − F_2) is of exponential type ≤ 1, |H| ≤ 2M_1 on ℝ, and with y_{−j} := −y_j, (−1)^jH(y_j) = M_1 − (−1)^jσ'(F_2(y_j) − |y_j|^p) ≥ 0 for all j ∈ ℤ. Suppose H ≢ 0. *Claim: for each J, H has zeros ζ_j ∈ [y_j,y_{j+1}], −J ≤ j < J, such that every zero is listed at most as often as its multiplicity.*
Let g be a polynomial with g(y_j) = (−1)^j, |j| ≤ J; H + εg has a zero in each (y_j,y_{j+1}); let ε → 0 along a sequence along which these zeros converge, and use Hurwitz. So for j ≥ 0, |ζ_j| ≤ y_{j+1} and |ζ_{−j−1}| ≤ y_{j+1}; only ζ_0, ζ_{−1} can be 0. By Jensen's formula (with c z^{m_0} the leading term of H at 0) and (S4)

 m_0log R + Σ_{0<|ζ|<R}log(R/|ζ|) + log|c| = (1/2π)∫_0^{2π}log|H(Re^{iϑ})|dϑ ≤ log(2M_1) + 2R/π.

Hence 2Σ_{j≥0, y_{j+1}<R}log(R/y_{j+1}) ≤ 2R/π + C. By (5.2) there are a ∈ (0,1/2) and j_1 with y_{j+1} ≤ π(j+a) for j ≥ j_1. Take R = π(n+a), n → ∞. The term j = 0 contributes 2log n + O(1); the terms 1 ≤ j < j_1 differ by O(1) from 2log((n+a)/(j+a)); so the left side is at least
 2log n + 2Σ_{j=1}^n log((n+a)/(j+a)) − C = 2log n + 2[n log(n+a) − logΓ(n+1+a)] − C ≥ 2log n + 2n − (2a+1)log n − C
by Stirling's formula. So (1−2a)log n ≤ C for all n, which is false. So H ≡ 0.

For general F_2 put F_2 = A + iB with A(z) = (F_2(z)+conj F_2(z̄))/2, B = (F_2(z) − conj F_2(z̄))/(2i), entire of exponential type ≤ 1, real on ℝ; ‖|x|^p − A‖ ≤ M_1, so A = F_1; then at ±y_j, M_1² ≥ |y_j^p − F_2|² = M_1² + B², so B(±y_j) = 0 for all j; B is bounded on ℝ, and it has two zeros of modulus y_{j+1} for every j ≥ 0;
the same Jensen count gives B ≡ 0. ∎

**Proof of B4.** Let ψ, L be as in B4: ψ is a solution with constant L and v → π at ±∞. ψ^*(z) := −conj ψ(−z̄) is a solution with the same L (u^*(x) = −u(−x), v^*(x) = v(−x)) and v^* → π. By Lemma 10(b) ψ^* = ψ: ψ is symmetric. By Lemma 1, F_L is entire of exponential type ≤ 1, real, ‖|x|^p − F_L‖ = L|s|, and σ(F_L(±y_j) − y_j^p) = (−1)^jL|s| with
y_j − (j−1)π = π − P[v](iy_j) = P[π−v](iy_j) → 0, because π − v is bounded and tends to 0 at ±∞. Lemma 11 gives L|s| = A(p) = μ(p), i.e. L = L_0. The map of B2 is a solution with constant L_0 and v → π, so ψ is equal to it by Lemma 10(b). ∎

---

## 6. Proof of B5

Let 𝒮_L be the class in B5: symmetric solutions with constant L and ψ(z)/z → 1 in the closed half-plane.

**(i)** If ψ ∈ 𝒮_L, Lemma 1 gives L|s| ≥ A(p) = μ(p) = L_0|s|. So 𝒮_L = ∅ for L < L_0.

**(ii)** The map of B2 is in 𝒮_{L_0} (Lemma 7, Proposition 9), and Lemma 10(a) gives uniqueness.

**(iii)** Let L > L_0. *Existence.* For m ≥ k+1 let M_m = L|s|(2m)^{−p}. By B1, (2m)^pE_{2m−2}(p) → μ(p) = L_0|s| < L|s|; so M_m > E_{2m−2}(p) for large m and family II of §1 is defined with M = M_m; λ_m = (2m)^pM_m = L|s| for all m. Lemma 6 gives a symmetric solution ψ_L with
constant L. By (2.3) v = π/2 at most twice on (0,∞), so v − π/2 has a constant sign on some (x_0,∞), and Lemma 7 applies: ψ_L(z)/z → 1 in the closed half-plane, so ψ_L ∈ 𝒮_L, and v → v_∞ ∈ {0,π}. If v_∞ = π, B4 would give L = L_0. So v → 0 as x → ±∞ (exponentially fast, by (3.1)).
*Uniqueness*: Lemma 10(a). *Univalence, simple curve, region above it*: Lemma 8. ∎

*Remark.* The proof of (i) and of the uniqueness in (ii), (iii) uses only ψ(iy)/(iy) → 1. So in B5 the normalization "ψ(z)/z → 1 in the closed half-plane" may be replaced by the radial one: for L ≥ L_0 the only symmetric solution with ψ(iy)/(iy) → 1 is the one listed, and it satisfies ψ(z)/z → 1 automatically.

---

## 7. Proof of B7

Let L > L_0, ψ = ψ_L, φ_L(z) = −iψ_L(iz), so that F_L(z) = z^p + σL|s|cos φ_L(z). By Lemma 1, F_L extends to an even entire function, real on ℝ, of exponential type ≤ 1, ‖|x|^p − F_L‖_ℝ = L|s|, and there are 0 = y_0 < y_1 < … with y_j ∈ ((j−1)π, jπ) for j ≥ 1 and

 |y_j|^p − F_L(±y_j) = −σ(−1)^jL|s| = (−1)^{j+[p/2]+1}‖|x|^p − F_L‖_ℝ, j ≥ 0.

The type is exactly 1: for x > 0, by (0.1), |F_L(−ix)| ≥ L|s||cosh ψ(x)| − x^p ≥ L|s|sinh u(x) − x^p, and u(x) = x + O(1/x) by (3.2). (φ_L is strictly increasing on [0,∞): φ_L' ≠ 0 on (0,∞) by univalence, φ_L is real there and φ_L(y) → ∞; so y_j is the only point with φ_L = jπ and the y_j are all the points of [0,∞) where |x^p − F_L| = ‖·‖.)
F_L is not a best approximant, because L|s| > L_0|s| = μ(p) = A(p). Note that y_j − (j−1)π = π − P[v](iy_j) → π because v → 0: the points y_j are close to jπ, not to (j−1)π. The comparison with Lubinsky's text is in §11.

*Last statement.* Let F_1 be entire of exponential type ≤ 1, real on ℝ, with ‖|x|^p − F_1‖ =: M_1 < ∞, and suppose there are 0 = y_0 < y_1 < … with |y_j|^p − F_1(±y_j) = (−1)^{j+[p/2]+1}M_1 for all j ≥ 0 and limsup(y_j − (j−1)π) < π/2. This is (5.2) with σ' = σ. By Lemma 11, F_1 is the unique best approximant, F_1 = F.
Conversely F satisfies these conditions, with limsup = 0 (Lemma 1 and v → π). (Reality of F_1 on ℝ is needed only to write the alternation; if F_1 is not assumed real, F_1 = A + iB as in Lemma 11, and the alternation at ±y_j with ‖|x|^p−F_1‖ = M_1 forces B(±y_j) = 0, hence B = 0.) ∎

---

## 8. Proofs of B6 and B8

**B6.** By uniqueness (B1), F is even and real on ℝ, so F(−ix) is real for real x. Suppose φ is analytic in Re z > 0, continuous on Re z ≥ 0, F(z) = z^p + σμ(p)cos φ(z), and put u+iv = ψ(x) = iφ(−ix). Then φ(−ix) = −iψ(x), cos φ(−ix) = cosh ψ(x), and the imaginary part of F(−ix) = (−ix)^p + σμ(p)cosh ψ(x) is
0 = −sx^p + σμ(p)sinh u(x)sin v(x); so sinh u sin v = |s|x^p/μ(p) for all x > 0, for *every* such φ. If also L sin v sinh u = x for all x > 0 with a real L, then L|s|x^p = μ(p)x for all x > 0; x = 1 gives L|s| = μ(p), and x = 2 gives 2^p = 2, p = 1. So for p ≠ 1 there is no such pair (L,φ). ∎

**B8.** Let φ(z) = −iψ(iz) for the map ψ of B2; ρ = π − v; by (0.2) φ(y) = y + P[v](iy) = y + π − q(y), q(y) = P[ρ](iy) = (2/π)∫_0^∞ yρ(t)dt/(t²+y²). ρ is bounded and continuous, ρ' = −v' < 0 on (0,∞) (Proposition 9), ρ(∞) = 0; integrating by parts,

 q(y) = (2/π)∫_0^∞arctan(t/y)v'(t)dt, q'(y) = −(2/π)∫_0^∞ t v'(t)dt/(t²+y²) < 0, q''(y) = (2/π)∫_0^∞ 2ty v'(t)dt/(t²+y²)² > 0 (y > 0),

where ∫_0^∞v' = π. So on (0,∞) φ' = 1 − q' > 1 and φ'' = −q'' < 0: φ is a strictly increasing and **strictly concave** homeomorphism of [0,∞). By (0.2), ||y|^p − F(y)| = μ(p)|cos φ(y)| = μ(p) exactly when φ(y) ∈ πℤ; so the points are x_k = φ^{−1}(kπ), k ≥ 0, x_0 = 0.
From φ(x_k) = kπ: x_k − (k−1)π = q(x_k). For k ≥ 1 this is strictly decreasing in k, since q is strictly decreasing and x_k strictly increasing, and it tends to 0. Since φ increases by π on each [x_k,x_{k+1}] and is strictly concave, x_{k+1} − x_k < x_{k+2} − x_{k+1} (k ≥ 0); and x_{k+1} − x_k = π + q(x_{k+1}) − q(x_k) → π.
By B3 at z = iy, φ(y) = −iψ(iy) = y + π − c_1/y + O(y^{−3}), i.e. q(y) = c_1/y + O(y^{−3}). So x_k = (k−1)π + O(1/k), 1/x_k = 1/((k−1)π) + O(k^{−3}), and x_k = π(k−1) + c_1/(π(k−1)) + O(k^{−3}) for k ≥ 2. ∎

---

## 9. B1 from the same lemmas

B1 is classical and may be cited (see §11). It also follows from the above, with Jackson's theorem as the only further input; no lemma of §§0–5 up to Lemma 11 uses B1.

*Upper bound.* Let r = ⌈p⌉ − 1. |x|^p has a continuous r-th derivative on [−1,1], a constant times |x|^{p−r}(sgn x)^r, which is Hölder continuous of order p − r ∈ (0,1]. Jackson's theorem, E_n(f) ≤ C_rn^{−r}ω(f^{(r)},1/n) for f ∈ C^r[−1,1], n > r, gives n^pE_n(p) ≤ C_p.

*Convergence.* So λ_m = (2m)^pE_{2m}(p) is bounded. From every sequence m → ∞ Lemma 6 (family I) extracts a subsequence with λ_m → λ ∈ (0,∞), P*_m → F_*, and a symmetric solution ψ with constant λ/|s| for which v → π (Proposition 9). By Lemma 1, ‖|x|^p − F_*‖_ℝ = λ and σ(F_*(±y_j) − y_j^p) = (−1)^jλ with y_j − (j−1)π = P[π−v](iy_j) → 0; so by
Lemma 11, λ = A(p) and F_* is the only entire function of exponential type ≤ 1 with ‖|x|^p − F_*‖_ℝ = A(p). So λ and F_* do not depend on the subsequence: (2m)^pE_{2m} → A(p) ∈ (0,∞), and (2m)^pP_{2m}(z/(2m)) → F locally uniformly in ℂ. For n = 2m+1, E_n = E_{2m}, P_n = P_{2m}, n/(2m) → 1, so n^pE_n → A(p) and
n^pP_n(z/n) = (n/2m)^pP*_m(2mz/n) → F(z) locally uniformly. ∎

---

## 10. Numerics (evidence only; no step of the proofs uses them)

`code_blind_A/check_families.py` computes the polynomials of §1 (families I and II, m = 24) by an exchange algorithm for p ∈ {0.3, 0.5, 1, 1.5, 1.9, 2.5, 3, 3.7, 4.5, 5}. Seen: the sign pattern of Lemma 3(iv); (EQ) to relative accuracy 1e−10 or better; v strictly increasing for family I for every p; for family II at most two crossings of π/2 and, for
the runs in which the transition lies in the window [0,14], v → 0 after one maximum.

`code_blind_A/solve_limit_equation.py` solves (EQ) directly on the half-line, *without polynomials*, for v with v(∞) = π and **L unknown** (Gauss–Newton, piecewise linear v). It returns, with residual ≤ 1e−11: p = 1: L = 0.280170 (Bernstein's constant is μ(1) = 0.2801694990…, and |s| = 1); p = 0.5: L|s| = 0.348648; p = 1.5: L|s| = 0.178360; p = 3: L|s| = 0.591105
(the polynomial values (2m)^pE_{2m} at m = 24 are 0.280093, 0.348616, 0.178279, 0.590823, in the same order). This supports B2 and B4 (no polynomial enters this computation). From the same solution for p = 1: c_1 = 2.7213, x_k − π(k−1) = 1.2033, 0.6006, 0.3761, 0.2685, 0.2073, … (k = 1,2,…), gaps 1.2033, 2.5389, 2.9170, 3.0340, 3.0804, …, and k³(x_k − π(k−1) − c_1/(π(k−1))) stays bounded (−2.13, −1.54, −1.30, …, −0.93 for k = 2,…,9): B8.
With L = rL_0 given and v(∞) = 0 it converges for r = 3, 2, 1.5 (p = 1), and y_j − π(j−1) increases towards π (r = 3: 2.562, 2.783, 2.890, …, 3.054 for j = 1,…,9): B5(iii), B7.

`code_blind_A/check_bandlimit.py` tests the entire functions of B2 and B7 for p = 1, using only the v computed from (EQ): if F_L is entire of exponential type 1, then for |ξ| > 1 the Fourier transform of L cos φ_L(|x|) = F_L − |x| must be that of −|x|, i.e. 2/ξ². With a Gaussian window the computed values at ξ = 1.3, 1.5, 2, 3, 5 agree with 2/ξ² (with the window correction) to about 1e−5 or better
for L = L_0, 1.5L_0, 2L_0 and 3L_0. So numerically F_L is band-limited to [−1,1] while |x| − F_L equioscillates with amplitude L > μ(1): this is the phenomenon in B7.

`code_blind_A/check_lemmas.py` tests Lemmas 3–5 for m = 7, p ∈ {0.5, 1, 3, 4.5}, in family I and in family II with M = 1.05, 1.5, 6 times E_{2m−2}: the coefficient signs are as in Lemma 3(iv), G stays away from [−1,1] on a grid of the quadrant, and Re φ_m − 2ℓRe arcsin z lies in [0,π] on the grid (inequality (1.1)).

---

## 11. B9: literature check

*Consulted (the parts relevant here; exact versions)*: NPVY, arXiv:0903.3652v1 (published in Constr. Approx. 29 (2009) 23–39); D. S. Lubinsky, *On the Bernstein constants of polynomial approximation*, Constr. Approx. 25 (2007) 303–366, in the author's preprint dated November 14, 2005 (numbering below is that of the preprint; it agrees with the numbers (1.6)–(1.8), Theorem 1.2(b) quoted in the brief);
D. S. Lubinsky, *Scaling limits of polynomials and entire functions of exponential type* (2017), author's version; A. Eremenko, P. Yuditskii, *Uniform approximation of sgn x by polynomials and entire functions*, J. Anal. Math. 101 (2007), arXiv:math/0604324; *Polynomials of the best uniform approximation to sgn(x) on two intervals*, J. Anal. Math. 114 (2011), arXiv:1008.3765;
*Comb functions*, Contemp. Math. 578 (2012), arXiv:1109.1464; F. Pausinger, *Elementary solutions of the Bernstein problem on two intervals*, J. Math. Phys. Anal. Geom. 8 (2012) 63–78; M. Revers, Results Math. 73 (2018), arXiv:1801.05008, and Results Math. 76 (2021), doi 10.1007/s00025-021-01408-3.

**What is in print.**
1. *B1*: existence of μ(p), and μ(p) = A(p): Bernstein (1914 for p = 1; 1938). Uniqueness of F, locally uniform convergence n^pP_n(z/n) → F, evenness: Lubinsky 2007, Theorem 1.1 (1.2) and Theorem 1.2, valid for all p > 0 not an even integer in the uniform norm.
2. *Alternation of F*: Lubinsky 2007, Theorem 1.2(b): there are 0 = y*_0 < y*_1 < … (1.6) with y*_j ∈ [(j−1)π, jπ] (1.7) and |y*_j|^α − H*(±y*_j) = (−1)^{j+⌈α/2⌉}‖|x|^α − H*‖_∞ (1.8), where the exponent contains "the least integer exceeding α/2", i.e. [α/2]+1 — the same sign as in B7. So the part "x_k ∈ [(k−1)π, kπ]" of B8 is known; the monotonicity of the gaps
 and of x_k − π(k−1), the limit 0 and the expansion are not stated there (Theorem 3.3, (3.12)–(3.14), gives only the limits of the scaled points, the same inclusion, and two-sided comparability of distances between zeros and alternation points).
3. *Characterization*: Lubinsky's Remark (b) after Theorem 1.2: "Note that we do not have a complete characterization in the uniform norm at present – we established that the best approximant satisfies an alternation theorem, but did not prove that the alternation conditions characterize H*. We believe that together with the condition ‖|x|^α − H*(x)‖_{L_∞(ℝ)} < ∞ they do."
 Also after Theorem 3.2: "We believe the conditions in (IV) characterize H_{∞,α} and 'almost' have a proof." **B7 shows that this belief is false for every α > 0 that is not an even integer**: F_L (L > L_0) is entire, even, of exponential type 1, has finite norm ‖|x|^α − F_L‖, and satisfies (1.6), (1.7), (1.8) with H* replaced by F_L. It also gives the missing condition: with limsup(y_j − (j−1)π) < π/2 the characterization is true.
4. *Structure, polynomial level, a > 0*: NPVY, Theorem 5.1: for 0 < a < 1 the best polynomial on [−1,−a]∪[a,1] is z^p + (−1)^{[p/2]}E cos φ_m, φ_m conformal from the quadrant onto a region bounded on the left by a curve with E sin u(y) sinh v(y) = |sin(πp/2)|y^p (5.3). For a = 0 nothing is proved: "we can follow the same program in the most intriguing case a = 0 … we … just formulate corresponding conjecture in Appendix 1".
 Note that (5.3) has the *power* y^p on the right: this supports the correction of (7.6) made in the brief.
5. *sgn(x) and comb functions*: Eremenko–Yuditskii 2007, 2011 treat sgn(x) with a gap; there the boundary curve is explicit. *Comb functions* contains no statement on |x|^p (in the arXiv version NPVY appears only in the bibliography). Pausinger treats |x| on two intervals (polynomials, elementary cases).
6. *Openness*: Lubinsky 2017, Problem 2.2: "Give an explicit description of the function H*_α." I found no later answer.

**Searches done (Dec 21, 2026).** Citing works listed by OpenAlex for NPVY (6 works), Lubinsky 2007 (24), *Comb functions* (45) and Eremenko–Yuditskii 2007 (63): all titles returned, and abstracts or full texts of those that could be relevant. Among the recent ones: M. J. Colbrook, C. Drysdale, arXiv:2610.31546 (convex approximation; limit theorem and existence only); *Unimodality of a ratio of Bernstein approximation constants*,
doi 10.5281/zenodo.24280405 (values of the constants, no structure of F); M. I. Ganzburg, arXiv:2103.09376, and D. V. Gorbachev, arXiv:2607.02669 (limit theorems); J. Ortega-Cerdà, D. Radchenko, K. Seip, *Paley–Wiener extremals via conformal maps*, arXiv:2612.21879 (a conformal map attached to a *different* extremal problem, point evaluation in Paley–Wiener spaces; it does not treat |x|^p and does not cite NPVY).
arXiv listing searches ("Bernstein constant"; exponential type + uniform approximation; conformal map + best approximation) and eight web searches (Lubinsky 2007 and 2017; Conjecture 7.1 and the structure of the extremal function; nonlinear Hilbert transform equation; characterization by alternation; asymptotics of alternation points; alternation criteria on the whole axis; two-interval problem).

**Verdict on B9.** I found nothing in print that contains or implies B2–B8, apart from the known pieces listed in 1, 2 and 4. As far as I can tell B2–B5, B7 and the quantitative part of B8 are new, and B7 answers negatively a question left open (with the opposite expectation) by Lubinsky. Limits of this check: I read the preprint, not the journal version, of Lubinsky's 2007 paper, and I had no access to Bernstein's 1938 paper or to the
Russian-language literature beyond what the citation indexes show.

---

## 12. Remarks on the statements

1. No claim needs a correction. The replacement of x by sgn(x)|x|^p in (7.6) is necessary for p ≠ 1 (B6) and agrees with NPVY's own (5.3).
2. B5 holds with the weaker normalization ψ(iy)/(iy) → 1 (remark in §6); then ψ(z)/z → 1 in the closed half-plane is a conclusion.
3. B3 can be strengthened: v' > 0 on (0,∞); and φ(z) = −iψ(iz) is strictly concave on (0,∞) (§8), which is what gives the monotone gaps in B8.
4. In B7 the constant π/2 is what the zero count of Lemma 11 gives; I do not claim that it is sharp. B7 should quote Lubinsky's Remark (b), since it disproves the belief stated there.
5. B1 is not needed as an external input: §9 derives it from the lemmas and Jackson's theorem.
6. NPVY's sentence that the asymptote v → π belongs to the curve is a real condition: by B5 the equation and the normalizations φ(0) = 0, φ(z) ~ z alone do not determine (L,φ); there is a one-parameter family L ≥ L_0. So Conjecture 7.1 as printed (p = 1) is true, but its conditions become a characterization of F only together with v → π (B4) or with the minimality of L (B5).

## 13. Route of the proof in one paragraph

Two families of even polynomials (the best approximants, and Zolotarev-type polynomials with one alternation point less and a prescribed larger amplitude) are treated together. Descartes' rule gives their alternation points and the signs of all coefficients; the argument principle shows that G = σ(P − z^p)/M omits [−1,1] in the open quadrant, so arccos G is a well-defined map φ_m with 0 ≤ Re φ_m − 2ℓRe arcsin z ≤ π. This inequality gives compactness, the normalization ψ(z) ~ z and (EQ) in the scaling limit.
The sign pattern makes x ↦ cosh ψ(x) a convex curve with increasing argument, and comparing it with the hyperbolas v = const gives v' > 0 for the extremal function. Univalence follows from (EQ), because Im cosh ψ is strictly increasing on ℝ. Uniqueness for a fixed L is a linear Riemann–Hilbert argument: (cosh ψ_1 − cosh ψ_2)/(ψ_1 − ψ_2) has values in ℍ on ℝ∖{0}, so ψ_1 − ψ_2 = az/N with a Nevanlinna function N, and a = 0 by symmetry or by v → π. The value L = L_0 follows from Jensen's formula and alternation.
