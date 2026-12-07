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

- **Theorem B** (lines 326–357). Lemma 4.1 is exactly the envelope bound I used (Ψ(s) = sup_r(ψ(s + r) − r²), level-one part odd,
  E f² − E|∇f|² ≤ x² − E r²). The paper uses only the inequality Ψ(s) ≤ −H_K(d(s)) (from d(s + r) ≥ (d(s) − |r|)₊), which suffices;
  the minimisation of K(δ − u)₊ + u² (u ≥ δ gives u² ≥ δ²; on [0,δ] the minimum is at u = min{K/2, δ}) is correct. The three cases
  v ∈ [0,1/4], [1/4,3/4], [3/4,∞) coincide with mine (in the middle case δ₁ + δ₂ = 1/2 gives δ₁² + δ₂² ≥ 1/8; in the last case
  H_K(1/2) = 1/4 uses K ≥ 1). (b): same martingale 1{x₁ = x₂ = 1}, E S(g)² = 3/16 by (2.3), value 1/16, Corollary 2.3. The closing
  sentence (line 359: E|∇f|² = 1/4 on the cube versus E S(f)² = 3/16 dyadically) is correct. **Final verdict: VALID.**
- **Remark 4.2** (line 362): agrees with 1.2 (the identity |∇1_A|² = ¼w_A, E w_A ≥ 1 ⇔ |∂A| ≥ 2^{n−1}, Harper's bound at
  density 1/4 with equality for codimension-2 subcubes, and the certified bound E w_A ≥ 1 − 4M(1/4,0) ≤ 3/4). The claim that the
  proof of Theorem B(b) "uses the obstacle only at x ∈ {0,1}" is correct (only M(g,S(g)) ≥ g² − S(g)² with g ∈ {0,1} enters
  Corollary 2.3). **Final verdict: VALID.**
- **Remark 3.3** (lines 318–322): (1) "the martingales g of the proof with p = 0" are g = 2^k 1_{A_k} − 1 (K = |p| + 1 = 1 in the
  proof of Theorem A), exactly my spikes, ratio E g₋²/E g₊² = 1/(2^k − 1) → 0. Values 25/16, 5/2, 8/5 confirmed. (2) confirmed;
  "(3.3)" is applicable since 5/4 ≤ 4/3, and Theorem A(b) since 5/4 > 1. **Final verdict: VALID.**
- **Proposition 7.1** (lines 493–499): the proof is the same two-line computation (it drops the term −2b², as I did). **Final
  verdict: VALID** (optional wording point O1 on continuity of φ).
- **Section 7.1(2)** (line 488): the stated justification is exactly the homogeneity/containment argument of 1.5; the bound
  |x| ≤ 1 + 4 + 16 + 64 = 85 for all states of T₁(4,2) is stated after the proof of Theorem D(a) (line 442) and follows from
  α_j = 4^{j−1}. **Final verdict: VALID WITH FIXES** — required change R1 (the claim "Theorem D persists" is false for the first
  assertion of Theorem D(a) on bounded J; only the negative answer persists).

## Part 2. Line-by-line check of the other proofs

All verified items were re-checked line by line; no mathematical error found. Details:

- **§1.1, lines 51–92.** Normalisation ∂_j f = ½(f − f∘S_j) gives ∂_j w_S = w_S 1{j ∈ S} (used throughout). The dyadic recollection
  (25)–(27) matches the source (see Part 5). Question 1.1 (lines 83–89): see Part 4.
- **Definition 1.2 and the paragraph after it (lines 121–133).** Cube pair and dyadic pair are relaxed pairs (the latter by (2.1));
  |G| = √(y² + |∇f|²), resp. √(y² + S(f)²). Correct.
- **§2 (lines 177–260).** (2.1) checked on Walsh functions (both sides are w_S if k = max S, else 0). (2.2), (2.3) standard.
  Lemma 2.2: correct (averages in (−∞,+∞]). Corollary 2.3: d_{k+1}g = x_{k+1}a_k by (2.2) since E[d_{k+1}g|F_k] = 0; correct.
  Lemma 2.4(a): a = y = 0 gives M(x,|b|) ≤ M(x,0); with a = 0, y = |t|, b = h sgn t one gets ||t| ± h sgn t| = |t ± h|, hence midpoint
  concavity of φ(t) = M(x,|t|); the +∞ dichotomy (h = t₀ − t) is correct; the Bernstein–Doetsch argument (dyadic convex combinations,
  local lower bound L from continuity of Õ, two-sided estimate |φ(t₀ + u) − φ(t₀)| ≤ 2^{−m}(φ(t₀) − L)) is correct; even + concave ⇒
  non-increasing on [0,∞) correct. Lemma 2.4(b): Y = ½(u₊ + u₋) ≥ ‖y‖ by the triangle inequality, B = ½(u₊ − u₋); correct.
- **Lemma 3.1, Proposition 3.2 (lines 264–300).** Checked every step: E|∇f|² ≥ 2 Var f − W₁; W₁ ≤ ½(U + W)² via
  fℓ ≤ f₊ℓ₊ + f₋ℓ₋, E ℓ₊² = E ℓ₋² = W₁/2 and Cauchy–Schwarz; (c − 3/2)U² + UW − (3/2)W² ≤ −(1/6)(U − 3W)² for c ≤ 4/3;
  the reduction μ < 0 ⇒ g = f − μ uses c ≥ 0 and f₊ ≤ g₊. Correct.
- **Theorem A (lines 302–316).** E g = p; on A_k, g ≥ K(2^k − 1) − |p| ≥ K2^{k−1} since K(2^{k−1} − 1) ≥ K = |p| + 1 for k ≥ 2;
  off A_k, g₋ = K − p ≤ 2|p| + 1; E Õ_c ≥ (c − 1)K²2^{k−2} − (2|p| + 1)² → ∞. The last sentence uses Lemma 2.4(a). Correct.
  (Notation: the letter K is reused here for |p| + 1 and in Theorem B for the penalty constant; see O3.)
- **Lemma 4.1** (lines 326–339): correct (see 1.6).
- **Theorem C (lines 365–402).** Padding and the dummy coordinate (1.2 for j = 1 holds since ∂₁f̃ = 0 and E[G̃₁|F₁] = E G₀ = 0).
  (i): G₀² + G₁² = (G₀^ε)² because (y + εb)² + a² = y_ε²; E G₀ = y in both cases y_ε > 0 and y_ε = 0 (then a = 0 = y + εb and
  E G₀^ε = 0); (1.2) for j = 1 (both sides εa) and for j = 1 + i (conditioning on ε and z₁..z_i). (ii): X_k = X_{k−1} + x_k a,
  E[G_k|F_k] = d_k f = x_k a by (1.2), (2.1), so ‖Y_k‖² = ‖Y_{k−1} + x_k b‖² + a², and (2.4) with N = k on each atom of F_{k−1}.
  (iii): all four implications correct; (b) ⇒ (a) uses Lemma 2.4(a) for finiteness. Correct. (Notation: f_± here denotes the two
  pairs, not positive/negative parts as in Proposition 3.2; see O3.)
- **Remark 5.1** (auditor 2's blind item; I only checked consistency): (1)–(3) correct; in (3), 𝐌(1/4,0) ≤ 1/16 by Theorem C(ii)
  applied to x² − y², and ≥ 1/16 by Theorem B(b) since 𝐌 is real-valued there.
- **Lemma 6.1 (lines 416–436).** Re-derived: Y_{j+1}² = t²4^{kj} + 4^kY_j² = t²4^{kj}(j + 1); P(A_j∖A_{j+1}) = 2^{−k(j−1)}(1 − 2^{−k});
  |X_{j−1}| ≤ t Σ_{i<j}α_i = t(2^{k(j−1)} − 1)/(2^k − 1) < tα_j, hence E|X_j| = tα_j; value t((m−1)(1 − 2^{−k}) + 1 − Λ√m). Correct.
- **Theorem D(a) (lines 438–442).** m > 16Λ²/9 ⇒ (3/4)√m > Λ ⇒ V = (3m + 1)/4 − Λ√m > 0; translation of the tree by x₀ (the moves do
  not depend on x) gives value ≥ tV − |x₀|; only the two instances (1.4) and a = b = 0 are used. Depth 1 + 3·3 = 10 and value
  13/4 − π ≈ 0.10841 for T₁(4,2), states |x| ≤ 85. Correct.
- **Remark 6.2 (lines 444–450).** Cycle: (±τY, cY), k splits, move (x, −2^k cY) to (2x,|x|) and (0, RY), R² = τ² + 4^{k+1}(1 + τ²);
  α = τ(1 − 2^{−k−1}Λ) (from (1 − 2^{−k})τ + 2^{−k−1}(2τ − Λτ)), ρ = 2^{−k−1}R; closed form of the recursion correct; with
  τ = 1/(2Λ), 2^{k+1} ≥ 4Λ: α ≥ (3/4)τ, ρ − 1 ≤ (5/8)τ² (from 4^{−k−1} ≤ 1/4 and √(1 + u) ≤ 1 + u/2), α/(ρ − 1) ≥ (12/5)Λ. Numerically
  (τ = 1/π, k = 2): α = 0.25581, ρ = 1.050192, T₁₀ = 0.657. Correct. (The remark concludes only M(0,1) = +∞; this suffices for "no
  real-valued two-point supersolution", and M ≡ +∞ follows by the split (a,b) = (0,y) and a dyadic move — fine as stated.)
- **Theorem D(b) (lines 453–467).** Checked the derivative formula on Walsh functions (E[(ξ_j − ρ)ξ_j] = 1 − ρ²), the bound
  E|Σc_j(ξ_j − ρ)| ≤ √(1 − ρ²), h = Σ_{S≠∅}|S|^{−1}ĝ(S)w_S, Σ_j E[∂_jf ∂_jh] = Σ_{S≠∅} f̂(S)ĝ(S), and
  ∫₀^∞ e^{−t}(1 − e^{−2t})^{−1/2} dt = π/2. Correct, and credited to [BELP] and [ILvHV, §§2–3].
- **Remarks 6.3–6.5, §7.1(1), (3), §7.3(2)** are auditor 2's blind items; I read them for consistency only and found nothing
  wrong (in Remark 6.4, Õ(0,0) = 0 by homogeneity, so the bound also holds at the origin).

## Part 3. Code
(in progress)

## Part 4. Labelling, credits, novelty, Question 1.1
(in progress)

## Part 5. Citations and quotation
(in progress)

## Part 6. Build, metadata, writing rule
(in progress)
