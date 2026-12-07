# Paper audit 1 — `paper/two-point-bellman/`

- Audited files: `main.tex` (md5 1c77b0387ab2adfcd8e36efa62826faf, 547 lines), `main.pdf` (md5 5ba7e7f172466fa83cfeaddbe976df63),
  `STATUS.md`, `code/exact_checks.py` (+ `.txt`).
- Auditor: paper auditor 1 (of two). Started 2026-12-07 08:05 UTC. Scratch work in `code_audit1/`.
- Status of this file: **in progress** (saved incrementally).

## Part 1. Blind checks (derivations written before reading the paper's proofs)

Procedure: I read the definitions and statements of Sections 1–2 (lines 1–165 and 175–260 of `main.tex`), then only the
statements of Theorem B (lines 107–117), Remark 3.3 (lines 318–322), Remark 4.2 (lines 361–363), Section 7.1 (lines 485–490) and
Proposition 7.1 (lines 493–495). For the three remarks and Section 7.1(2) the statement and its one-line justification are the same
text, so for these I read the justification sentence too and re-derived every claim in it from scratch. I did not read the proof of
Theorem B (lines 333–357, including Lemma 4.1), the proof of Proposition 7.1 (lines 497–499), Section 6, or the verified record
(`targets/two-point-bellman/`) before writing the derivations below.

Notation: for f on {−1,1}ⁿ with Walsh expansion f = Σ f̂(S) w_S, ∂_j w_S = w_S·1{j ∈ S} (normalisation ∂_j f = ½(f − f∘S_j)),
so E|∇f|² = Σ_S |S| f̂(S)², and E f² = Σ_S f̂(S)². Write μ = E f, L = Σ_{|S|=1} f̂(S) w_S (level one), H = Σ_{|S|≥2} f̂(S) w_S.
Then f = μ + L + H, E L² + E H² = Var f, and

  (P) E f² − E|∇f|² = μ² − Σ_{|S|≥2} (|S| − 1) f̂(S)² ≤ μ² − E H².

L is odd: L(−ε) = −L(ε), and ε ↦ −ε preserves the uniform measure.

### 1.1 Theorem B (K ≥ 1, d(x) = dist(x,{0,1}), Õ_K = x² − y² − K d(x))

**(a) Lower bound.** For the constant f ≡ x (any n ≥ 1), |∇f| = 0 and E Õ_K(f,0) = x² − K d(x). So B_K(x) ≥ x² − K d(x).

**(a) Upper bound.** K d ≥ 0, so E Õ_K(f,|∇f|) ≤ E f² − E|∇f|² ≤ μ² by (P). So B_K(x) ≤ x².

**(a) B_K(1/4) ≤ 0.** Let Ψ(t) = −K d(t) and Ψ̃(s) = sup_{h∈ℝ} [Ψ(s + h) − h²]. Since d is 1-Lipschitz and one can move from s
towards the nearest point of {0,1}, d(s + h) ≥ (d(s) − |h|)₊ with equality for a suitable sign of h, so
Ψ̃(s) = −H_K(d(s)) with the Huber function H_K(δ) = min_{0≤u≤δ} [K(δ − u) + u²] = δ² for δ ≤ K/2 and Kδ − K²/4 for δ ≥ K/2.
H_K is non-decreasing, and since K ≥ 1, H_K(δ) = δ² for δ ≤ 1/2 and H_K(δ) ≥ 1/4 for δ ≥ 1/2. By (P), pointwise
Ψ(μ + L + H) − H² ≤ Ψ̃(μ + L), and oddness of L,

  E Õ_K(f,|∇f|) ≤ μ² + E[Ψ(f) − H²] ≤ μ² + E Ψ̃(μ + L) = μ² + E ½[Ψ̃(μ + |L|) + Ψ̃(μ − |L|)]
                 ≤ μ² − inf_{v≥0} ½[H_K(d(μ + v)) + H_K(d(μ − v))].

For μ = 1/4 the infimum equals 1/16: for v ∈ [0,1/4] the two distances are 1/4 ± v and the average is 1/16 + v²; for
v ∈ [1/4,3/4] they are 3/4 − v and v − 1/4 (both ≤ 1/2) and the average is 1/16 + (v − 1/2)²; for v ≥ 3/4,
d(1/4 − v) = v − 1/4 ≥ 1/2, so the average is ≥ 1/8. Hence B_K(1/4) ≤ 1/16 − 1/16 = 0.

**(a) Attainment.** f = 1{x₁ = x₂ = 1} = ¼(1 + x₁)(1 + x₂) has E f = 1/4, d(f) ≡ 0, E f² = 1/4, and (∂₁f)² = ¼·1{x₂ = 1},
(∂₂f)² = ¼·1{x₁ = 1}, so E|∇f|² = 1/4 (equivalently Σ|S| f̂(S)² = 1/16 + 1/16 + 2/16). So E Õ_K(f,|∇f|) = 0 and B_K(1/4) = 0,
attained (n ≥ 2; for n = 1 the value is 1/16 − K·½[d(1/4 + v) + d(1/4 − v)] ≤ 1/16 − K/4 < 0).

**(b) x² − y² is a two-point supersolution above Õ_K.** M₀ = x² − y² ≥ Õ_K since K d ≥ 0, and
M₀(x + a, √(a² + (y + b)²)) + M₀(x − a, √(a² + (y − b)²)) = (x + a)² + (x − a)² − 2a² − (y + b)² − (y − b)² = 2M₀(x,y) − 2b² ≤ 2M₀(x,y).

**(b) Dyadic lower bound.** Let M be any dyadic supersolution with values in (−∞,+∞] and M ≥ Õ_K (real values not needed). Take
the dyadic martingale g = 1{x₁ = x₂ = 1} (the indicator of [0,1/4) under the identification of §2): states
X₀ = 1/4, X₁ ∈ {1/2, 0}, X₂ = g ∈ {0,1}; d₁ = ±1/4, d₂ = ±1/2 on {x₁ = 1}, 0 on {x₁ = −1}. Since g ∈ {0,1}, d(g) = 0 and by (2.3)
E Õ_K(g,S(g)) = E g² − E S(g)² = (E g)² = 1/16 (directly: ½(½ − 5/16) + ½(0 − 1/16) = 1/16). Corollary 2.3 gives M(1/4,0) ≥ 1/16.
Only the values of M ≥ Õ_K at x ∈ {0,1} are used. In fact every {0,1}-valued finite dyadic martingale with mean 1/4 has dyadic value
(E g)² = 1/16.

**Conclusions.** F = B_K is real-valued (between x² − K d(x) and x²), Õ_K is continuous, and (1.1) holds with F = B_K by
definition. Every real-valued two-point supersolution M ≥ Õ_K is a dyadic supersolution, so M(1/4,0) ≥ 1/16 > 0 = B_K(1/4):
negative answer. The least value of M(1/4,0) over real-valued two-point supersolutions M ≥ Õ_K is 1/16, attained by x² − y².

Remark on the hypothesis K ≥ 1: it is used only to have H_K(δ) = δ² on [0,1/2] (and H_K ≥ 1/4 beyond); the threshold is not
claimed to be sharp. Not an issue.

**Blind verdict (before comparison): VALID.** (Comparison with the paper's proof: see 1.6.)

### 1.2 Remark 4.2 (edge-isoperimetry at density 1/4)

For f = 1_A, ∂_j f(x) ∈ {0, ±½} with (∂_j f(x))² = ¼ iff 1_A(S_j x) ≠ 1_A(x); summing over j, |∇f|² = ¼ w_A. If |A| = 2^{n−2},
E f = E f² = 1/4 and d(f) = 0, so E Õ_K(f,|∇f|) = ¼ − ¼ E w_A ≤ B_K(1/4) = 0, i.e. E w_A ≥ 1. Since E w_A = 2|∂A|/2ⁿ (each boundary
edge is counted from both endpoints), |∂A| ≥ 2^{n−1}. This is Harper's bound |∂A| ≥ |A|(n − log₂|A|) at |A| = 2^{n−2}, with
equality for codimension-2 subcubes. (The argument of 1.1 in fact gives a self-contained proof: for Boolean f with mean 1/4,
|H| ≥ d(1/4 + L) pointwise, so E H² ≥ 1/16 and E|∇f|² ≥ E L² + 2E H² = 3/16 + E H² ≥ 1/4.)

Certification: if M is a two-point supersolution for which (30) holds for f = 1_A and M(x,y) ≥ x² − y² for x ∈ {0,1}, then
¼ − ¼ E w_A = E[f² − |∇f|²] ≤ E M(f,|∇f|) ≤ M(1/4,0), i.e. E w_A ≥ 1 − 4M(1/4,0). The dyadic argument of 1.1(b) uses M ≥ Õ only at
points with x ∈ {0,1} (and only that M is a dyadic supersolution), so M(1/4,0) ≥ 1/16 and the certified bound is at most
E w_A ≥ 3/4, i.e. |∂A| ≥ (3/4)·2^{n−1}, not sharp. The phrase "can certify, via (30), at most" is accurate (whatever (30) yields is
this bound). **Blind verdict: VALID.**

### 1.3 Remark 3.3

(1) Mean-zero dyadic martingales: E S(g)² = E g² − (E g)² = E g₊² + E g₋². The spikes g_k = (2^k − 1)·1_{[0,2^{−k})} − 1_{[2^{−k},1)}
have mean 0, E g₊² = (2^k − 1)²2^{−k}, E g₋² = 1 − 2^{−k}, ratio E g₋²/E g₊² = 1/(2^k − 1) → 0; so E S(g)² ≥ c E g₊² fails for every
c > 1 (to be compared with "the martingales g of the proof with p = 0" once the proof of Theorem A is read).
Example: f = x₁ + x₂ + ½x₁x₂ takes the values 5/2, −1/2, −1/2, −3/2; E f = 0, E f₊² = (25/4)/4 = 25/16,
E|∇f|² = 1 + 1 + 2·¼ = 5/2, ratio 8/5. Within the family x₁ + x₂ + b x₁x₂ (0 < b < 2) the ratio is 8(1 + b²)/(2 + b)², minimised at
b = 1/2 with value 8/5. The lower bound 4/3 is Proposition 3.2 (checked in Part 2). So c* ∈ [4/3, 8/5]. **VALID.**

(2) Put s = t + √(t² + 1) = e^{arcsinh t} > 0, so φ(t) = (5/16)s². For t ≥ 0: s² − 4t² = 1 + 2t(√(t² + 1) − t) = 1 + 2t/(t + √(t² + 1))
∈ [1, 2), so φ(t) − (5/4)t² ∈ [5/16, 5/8). For t < 0: s = 1/(|t| + √(t² + 1)) ∈ (0,1), so φ(t) ∈ (0, 5/16). Hence
0 ≤ φ − (5/4)t₊² ≤ 5/8 (indeed strictly). φ is real-analytic (t² + 1 > 0), so Õ = φ(x) − y² is real-analytic. Then
E Õ(f,|∇f|) ≤ E Õ_{5/4}(f,|∇f|) + 5/8 ≤ 2(E f)₊² + 5/8 by Proposition 3.2 with c = 5/4 ≤ 4/3, and every dyadic supersolution M ≥ Õ is
≥ Õ_{5/4}, so by Theorem A(b) (c = 5/4 ∈ (1,4/3]) none is real-valued. Negative answer for Õ and F = 2x₊² + 5/8. **VALID.**

### 1.4 Proposition 7.1

Hypothesis with n = 1: for x, a ∈ ℝ the function f(±1) = x ± a has E f = x and |∇f|² ≡ a², so ½(φ(x + a) + φ(x − a)) − a² ≤ φ(x)
(equivalently ψ = φ − t² is midpoint concave). Then for M = Õ:
M(x + a, √(a² + (y + b)²)) + M(x − a, √(a² + (y − b)²)) = φ(x + a) + φ(x − a) − 2a² − 2y² − 2b² ≤ 2φ(x) − 2y² − 2b² ≤ 2M(x,y).
So Õ is a real-valued two-point supersolution, M = Õ ≥ Õ, and M(·,0) = φ = F. Note that only n = 1 is used, so the hypothesis is
weaker than (1.1) with F = φ, and F = φ is the least admissible F (constants give E Õ(f,0) = φ(E f)).
Small point: φ is not assumed continuous (ψ midpoint concave need not be continuous), while Question 1.1 is posed for continuous Õ;
"positive answer" is therefore meaningful as stated only when φ is continuous (otherwise it holds in the sense that the
conclusion of Question 1.1 holds). Optional wording fix (O-list). **Blind verdict: VALID.**

### 1.5 Section 7.1(2) (bounded ranges J)

Setting: f takes values in an interval J, M is defined on J × [0,∞), and (29) is required when x ± a ∈ J.
- Theorem B: B_K^J ≤ B_K and 1{x₁ = x₂ = 1} is J-valued when J ⊇ [0,1], so B_K^J(1/4) = 0; the dyadic martingale of 1.1(b) has
  states in {1/4, 1/2, 0, 1} ⊂ J; x² − y² restricted to J × [0,∞) is still a two-point supersolution. So Theorem B persists. ✓.
- Theorem D: the moves of a two-point tree are homogeneous: the tree with parameters (t a_k, t b_k) started at (0,0) has states
  (tX_k, tY_k), and Õ(tx,ty) = tÕ(x,y), so its value is t(13/4 − 2Λ) = t(13/4 − π) at Λ = π/2 (Lemma 6.1 with (m,k) = (4,2)).
  The X_k form a martingale, so max_k |X_k| = max |X_N| (= 85 for t = 1, to be checked in Section 6 and the code). If
  85t < dist(0, ℝ∖J), all states have x-coordinate in (−dist, dist) ⊆ J, the strict inequality being needed when J is open. So any
  M ≥ Õ on J × [0,∞) satisfying the two instances (1.4) at the nodes has M(0,0) ≥ t(13/4 − π) > 0 = F(0), F(x) = |x| being the best
  bound for J-valued f as well (constants; Theorem D(b)). So the **negative answer** persists. ✓.
- **However, the first assertion of Theorem D(a) does not persist**: for bounded J the constant M ≡ sup_{x∈J}|x| is a real-valued
  two-point supersolution above |x| − Λy on J × [0,∞) (both sides of (29) are equal), so "there is no real-valued two-point
  supersolution M ≥ Õ" and "M(x,0) = +∞" are false on bounded J. The sentence "Theorem D persists whenever 0 is an interior point of
  J" therefore overstates; what persists is the negative answer to Question 1.1 for |x| − (π/2)y and F(x) = |x| (the following
  clause of the sentence shows that this is what is meant). Same remark for Theorem A: for bounded J, C − y² with
  C = c·sup_J x₊² is a real-valued two-point supersolution above Õ_c, so the paper's "Theorem A uses unbounded martingales" is
  correct and cannot be strengthened to "Theorem A(b) persists".
- **Blind verdict: VALID WITH FIXES** (one wording fix; see R-list).

### 1.6 Comparison with the paper's proofs
(to be filled in after reading lines 326–357 and 497–499)

## Part 2. Line-by-line check of the other proofs
(in progress)

## Part 3. Code
(in progress)

## Part 4. Labelling, credits, novelty, Question 1.1
(in progress)

## Part 5. Citations and quotation
(in progress)

## Part 6. Build, metadata, writing rule
(in progress)
