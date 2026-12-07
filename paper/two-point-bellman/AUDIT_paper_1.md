# Paper audit 1 — `paper/two-point-bellman/`

- Audited files: `main.tex` (md5 1c77b0387ab2adfcd8e36efa62826faf, 547 lines), `main.pdf` (md5 5ba7e7f172466fa83cfeaddbe976df63),
  `STATUS.md`, `code/exact_checks.py` (+ `.txt`).
- Auditor: paper auditor 1 (of two). Started 2026-12-07 08:05 UTC. Scratch work in `code_audit1/`.
- Status of this file: **final**.

## Verdict: PASS WITH MINOR REVISIONS

No mathematical error was found. Every proof was re-checked line by line, the five blind items were re-derived before their
proofs were read, the script reproduces its committed output, the quotation is verbatim, all pinpoints are correct, and the build
and metadata are clean. Two minor wording changes are required (R1, R2 below).

| Blind item (beyond the verified list) | Verdict |
|---|---|
| Theorem B (bounds on B_K, B_K(1/4) = 0 attained by 1{x₁ = x₂ = 1}, x² − y² a two-point supersolution above Õ_K, M(1/4,0) ≥ 1/16 for every real-valued dyadic supersolution, least value 1/16) | **VALID** |
| Remark 4.2 (edge-isoperimetry at density 1/4 not certifiable by two-point supersolutions) | **VALID** |
| Remark 3.3 ((1) c* ∈ [4/3, 8/5] via x₁ + x₂ + ½x₁x₂, no dyadic analogue; (2) the real-analytic obstacle (5/16)(t + √(t² + 1))² − y²) | **VALID** |
| Proposition 7.1 | **VALID** (optional O1) |
| §7.1 item (2) (bounded ranges J) | **VALID WITH FIXES** (R1) |

### Required changes
- **R1 (`main.tex` line 488, §7.1(2)).** "Theorem D persists whenever 0 is an interior point of J" is false as stated for the first
  assertion of Theorem D(a): if J is bounded, the constant sup_{x∈J}|x| is a real-valued two-point supersolution above |x| − Λy on
  J × [0,∞) (both sides of (29) are equal), so "there is no real-valued two-point supersolution M ≥ Õ" and "M(x,0) = +∞" fail. What
  persists is the negative answer to Question 1.1 for |x| − (π/2)y and F(x) = |x|, which is exactly what the rest of the sentence
  proves (the hostile audit's recommendation R2 was worded this way). Replace
  "If $f$ is required to take values in $J$ and $M$ is defined on $J\times[0,\infty)$, Theorem~\ref{thm:D} persists whenever $0$ is
  an interior point of $J$: with $\Lambda=\pi/2$ and"
  by
  "If $f$ is required to take values in $J$, $M$ is defined on $J\times[0,\infty)$ and \eqref{eq:29} is required whenever
  $x\pm a\in J$, then the negative answer of Theorem~\ref{thm:D} for $|x|-\frac\pi2y$ and $F(x)=|x|$ persists whenever $0$ is an
  interior point of $J$ (part (a) itself does not if $J$ is bounded, since then the constant $\sup_{x\in J}|x|$ is a real-valued
  two-point supersolution above $|x|-\Lambda y$): with $\Lambda=\pi/2$ and"
  (the rest of the sentence unchanged). Check afterwards that the build stays free of overfull boxes.
- **R2 (`main.tex` line 170, last sentence of "Related work").** The novelty sentence "The results of this paper are new as far as
  we can tell, except for Theorem~\ref{thm:D}(b) and the facts quoted from \cite{BD,Da,Wa}." omits known items that the paper itself
  credits elsewhere (Lemma 2.4(b) = [INV, Corollary 2.3]; the sufficiency direction of Lemma 2.2, Corollary 2.3 and Remark 2.5, from
  [IV], [INV]; Harper's inequality in Remark 4.2; the standard Lemma 3.1). Replace it by: "The results of this paper are new as far
  as we can tell, except for Theorem~\ref{thm:D}(b), the sufficiency direction (Lemma~\ref{lem:tree}, Corollary~\ref{cor:dyadic} and
  Remark~\ref{rem:structure}; see \cite{IV,INV}), Lemma~\ref{lem:structure}(b), which is \cite[Corollary~2.3]{INV}, the standard
  Lemma~\ref{lem:fourier}, and the facts quoted from \cite{BD,Da,Ha,Wa}."

### Optional suggestions
- **O1 (line 494, Proposition 7.1).** φ is not assumed continuous (the hypothesis only makes φ − t² midpoint concave), while
  Question 1.1 is posed for continuous Õ. Consider "In particular, if $\phi$ is continuous, Question~\ref{q:main} has a positive answer
  for $\Ot$ and $F=\phi$" (or note that the conclusion of Question 1.1 holds in any case).
- **O2 (line 91).** Lemma 2.4 gives continuity in y only, and "any regularity of M" is broader than what is shown. Consider:
  "Neither the monotonicity required in the footnote nor the smoothness used there to derive it needs to be imposed: for every
  real-valued $M\ge\Ot$ satisfying \eqref{eq:29}, $y\mapsto M(x,y)$ is continuous and non-increasing (Lemma~\ref{lem:structure})."
- **O3 (notation).** K is both the penalty constant of Theorem B and the local constant |p| + 1 in the proof of Theorem A (line 303);
  f_± denotes the two pairs in the proof of Theorem C (line 375) but positive/negative parts in Proposition 3.2; d(·) = dist(·,{0,1})
  sits next to the martingale differences d_k in the proof of Theorem B(b) (line 355); φ (Lemma 4.1) versus ϕ (Remark 3.3(2),
  Proposition 7.1). Renaming the local K and f_± (e.g. K' and f^{(±)}) would avoid confusion.
- **O4 (line 488, end).** "Theorem A uses unbounded martingales" could add: "and Theorem A(b) does fail for bounded J, since
  $c\sup_{x\in J}x_+^2-y^2$ is then a real-valued two-point supersolution above $\Ot_c$."
- **O5 (code).** `exact_checks.py` prints "E[G_j|F_j] = E[d_j f|F_j]" while it checks E[G_j|F_j] = E[∂_j f|F_j] (the two right-hand
  sides agree by (2.1)); printing ∂_j would match (1.2).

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

- `taskset -c 0 python3 code/exact_checks.py`: 4.95 s, exit 0, ends with "all assertions passed"; the output is identical to the
  committed `code/exact_checks.txt` (diff empty). I read the relevant parts of the script: `tree_value` implements the split
  (children (x,2y) and the stopped leaf (x,0) with value |x|) and the dyadic move exactly as in §6; `build_pair` implements the
  concatenation of Theorem C(i) (G₀, G₁ proportional to G₀^ε, padding), and §2 of the script checks (1.2) exactly against
  `partial(f,…)` = ∂_j f (the printed label "E[d_j f|F_j]" is the same quantity by (2.1)); §3 asserts the quadratic-form identities,
  the spike values against the lower bound (c − 1)K²2^{k−2} − (2|p| + 1)², the example ratio 8/5, and min ratio ≥ 4/3 in the
  exhaustive searches; §4 the values 1/4, 1/4, 1/4, 0 of 1{x₁ = x₂ = 1} for n = 2, 3, 4, E S(g)² = 3/16 and the grid minimum 1/8 of
  H_K(δ₁) + H_K(δ₂). "max |f| = 85" is checked at the leaves; the bound for all intermediate states follows since the X_k are
  conditional expectations of the leaf values. Remark 6.5's −9.733 is reproduced. No issue.
- My own checks (`code_audit1/blind_numerics.py`, output `blind_numerics.txt`, single core, evidence only): maximising
  E Õ_K(f,|∇f|) over E f = 1/4 (K = 1) gives sup ≈ 0 for n = 2, 3 at the indicator of a codimension-2 subcube, and negative values
  for n = 4 (local search); minimising E|∇f|²/E f₊² over mean-zero f gives 1.6000 for n = 2, 3, 4 (consistent with c* ≤ 8/5 and
  with the lower bound 4/3; it even suggests c* = 8/5, which the paper correctly leaves open in §7.3(3)); 0 ≤ φ − (5/4)t₊² ≤ 5/8 on a
  grid of [−50,50] (max 0.62497).

## Part 4. Labelling, credits, novelty, Question 1.1

- **Question 1.1 (lines 83–92)** is a faithful reading: it is the exact cube analogue of the dyadic converse that the source states
  just before the quotation ("Conversely, suppose that (26) holds for all g and some F. Then there exists U(p,q) such that (24), (25)
  are satisfied and U(p,0) ≤ F(p)", source p. 8), the source's "real valued Õ" is kept and continuity is added (this only strengthens
  negative answers, as the paper says), and M real-valued is the natural reading (it matches the locked `NOTE.md` §2). The footnote's
  monotonicity is automatic by Lemma 2.4(a), so the answer does not depend on whether it is required. The answer "negative" is
  stated exactly as proved (three independent counterexample pairs (Õ, F), each with Õ continuous and F real-valued).
- **Verified versus beyond-the-list items.** The paper does not overstate the verified results. The items beyond the verified list
  that I was assigned (Theorem B, Remarks 3.3 and 4.2, Proposition 7.1, §7.1(2)) all have complete proofs in the paper, and my blind
  checks confirm them, with the one wording fix R1.
- **Credits.** Ben-Efraim–Lust-Piquard for Theorem D(b) (lines 164, 170, 454; also via [INV, (3)]), the semigroup proof credited to
  [ILvHV, §§2–3]; Bernstein–Doetsch (line 245, proof included); Davis and Wang (lines 170, 472); Harper (line 362); [INV, Corollary 2.3]
  for the vector form (lines 81, 259); [INV, Lemma 2.2] for the quantifiers in (29) (line 81) and for the bound in §7.3(2); [IV] for
  sufficiency (lines 73, 170, 259). All local credits are correct.
- **Novelty wording.** "As far as we can tell, the necessity question has not been addressed before: we found no discussion of it in
  the works citing [INV] or [INVc]" (line 170) is backed by the documented searches (catalogue block P120-Q4: citing works of P120 = [INV]
  and P117 = [INVc], two full-text searches; hostile audit: 7 + 9 citing works). However, the global sentence "The results of this
  paper are new as far as we can tell, except for Theorem D(b) and the facts quoted from [BD, Da, Wa]" (line 170) omits known items
  that the paper itself credits elsewhere: Lemma 2.4(b) = [INV, Corollary 2.3], the sufficiency direction (Lemma 2.2, Corollary 2.3,
  Remark 2.5; [IV], [INV]), Harper's inequality in Remark 4.2 [Ha], and the standard Lemma 3.1. → required change R2.
- **Open questions** (§7.3) are phrased as questions, and the bounds stated there are consequences of the source (auditor 2 checks
  them). Remark 3.3(1) and §7.3(3) leave c* open, correctly.

## Part 5. Citations and quotation

- **Quotation (lines 67–79) and footnote 1 (line 81)** compared programmatically with the source TeX
  `data/src/P120/ivanisvili2017.tex` (lines 505–516) after normalising whitespace, `\bigl`/`\bigr` and labels: identical, the only
  differences being `\ref{opa21}`, `\ref{opa22}` printed as (28), (29), `\cite{IVVO}` printed as [11], and `Corollary~\ref{selfimpr}`
  printed as Corollary 2.3, which are the numbers in the compiled source.
- **Pinpoints**, checked on the source PDF (arXiv:1706.01930v2 = Discrete Analysis 2018:1, 18 pp., `data/pdf/P120.pdf`):
  Section 3.1 starts on p. 7 ✓; (27), (28), (29), (30), the quotation and footnote 1 on p. 8 ✓; "(29) clearly implies (25)" on p. 9 ✓;
  Corollary 2.3 = vector form (20) on p. 6, proved there from (17) and monotonicity of the particular M ✓ (matches Remark 2.5);
  Lemma 2.2 on p. 5 states (17) for all x, a, b ∈ ℝ, y ≥ 0 and M ≥ ((α − 1)/(αβ))(|x|^β − y^β/s_α^β) with equality at y = 0 ✓ (supports
  line 81 and §7.3(2)); (41) on p. 11 defines c_p as the best constant in c_p(E|f|^p − |Ef|^p) ≤ E|∇f|^p ✓; Theorem 1.1 on p. 2 defines
  s_{p'} ✓; (3) on p. 2 is the Ben-Efraim–Lust-Piquard bound ✓; (5) and the following sentence on p. 3 (Davis; transfer to dyadic
  martingales with mean zero) ✓; Theorem 3.1 on pp. 8–10 considers functions with values in a convex set J ✓; [11] of the source is
  Ivanisvili–Volberg, "Poincaré inequality 3/2 on the Hamming cube" ✓ = [IV]; the source's normalisation ∂_j f = ½(f − f∘S_j) (p. 1)
  agrees with the paper's.
- **Bibliography** (lines 513–545): ten items; [INV] and [Da] agree with the source PDF and its reference list ([8] = Davis, Duke
  43 (1976) 697–704). [DIRX]: checked on arXiv:2602.20462 (dated February 24, 2026; authors P. Durcik, P. Ivanisvili, J. Roos,
  X. Xie; title as cited): Theorem 1.3 is ‖∇f‖₁ ≥ ‖f − Ef‖₁ for f: {0,1}ⁿ → {0,1} in the same half-difference normalisation, and the
  proof goes through the Kahn–Park induction with a one-variable Bellman function B and a two-point inequality G[B](x,y) ≥ 0 — exactly
  as described in line 170. [INVc]: `data/pdf/P117.txt` is C. R. Acad. Sci. Paris, Ser. I 355 (2017) 1072–1076, and its Theorem 2.3
  is the vector form (14) for y, b ∈ ℝ^N ✓ (line 259). The unpublished status of [ILvHV] agrees with the catalogue
  (`catalog/openness/G_prob_comb.md`, block P120-Q1). The remaining data ([BELP], [Wa], [BD], [Ha], [IV]) agree with my knowledge of
  these publications.

## Part 6. Build, metadata, writing rule

- Three `pdflatex` passes on a copy in `/tmp`: exit 0; the log of the third pass contains no warning of any kind (no undefined
  citations/references, no over- or underfull boxes; the second pass had only the hyperref outline rerun note). The committed
  `main.pdf` is byte-identical to the fresh build after removing /CreationDate, /ModDate and /ID: **the committed PDF is current**.
  No auxiliary files in the paper folder.
- PDF metadata (pdfinfo): Title correct; Author exactly "Curated by Paata Ivanisvili"; Creator and Producer empty; 11 pages.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 35), rendered uncapitalised on p. 1 and in the running
  heads; no address/e-mail.
- Acknowledgment (lines 510–511): exactly the required sentence. A case-insensitive scan of `main.tex`, the PDF text, `STATUS.md` and
  `code/` for company, product and AI names finds nothing else.

---

## Re-review (round 1)

- Re-reviewed files: `main.tex` md5 04dc9894d11d5ad07aee0f1585b45408, `main.pdf` md5 dea744187b57ba67cc71ebddcf84f37f (12 pp.),
  `REVISIONS.md`, `STATUS.md`. Started 2026-12-07 09:03 UTC. Status of this section: **in progress**.

### A. Independent derivations of the two strengthened claims (written before reading the new text)

**(S1) Restricted moves, Theorem D.** Claim as announced: if (29) is required only for |b| ≤ y, every M ≥ |x| − Λy satisfying it
is ≡ +∞ (so the least such function, and a fortiori 𝐌, is ≡ +∞). Derivation. Let M: ℝ × [0,∞) → (−∞,+∞], M ≥ |x| − Λy, satisfy
(29) for all x, a ∈ ℝ, y ≥ 0 and |b| ≤ y. Both instances (1.4) (b = 0, and (a,b) = (0,y)) and the trivial move a = b = 0 satisfy
|b| ≤ y, so the proof of Theorem D(a) (Lemma 2.2 along T_t(m,2) translated to (x₀,0)) applies verbatim: M(x₀,0) ≥ tV − |x₀| for all
t > 0, hence M(x₀,0) = +∞ for every x₀. For y > 0 the split at (x,y), which has |b| = y, gives 2M(x,y) ≥ M(x,2y) + M(x,0) = +∞, and
M(x,2y) > −∞, so M(x,y) = +∞. Hence M ≡ +∞. Lemma 2.4(a) is not needed (its proof uses a = y = 0 with b ≠ 0, i.e. |b| > y). The
same two steps give M ≡ +∞ in Theorem A (dyadic spikes give M(p,0) = +∞, then the split). The pointwise infimum of functions
satisfying (28) and any family of instances of (29) satisfies them again, so "the least such function" is well defined and is ≡ +∞.
Adding the requirement that M be non-increasing in y only shrinks the class. **Expected verdict: correct, if stated this way.**

**(S2) Remark 6.4 with the sharp bound.** Claim as announced: for Õ_η(x,y) = √(x² + η²) − (π/2)y (η > 0),
E Õ_η(f,|∇f|) ≤ √((E f)² + η²) for all f. Derivation. Let u(t) = √(t² + η²): convex and 1-Lipschitz, with derivative
σ(t) = t/√(t² + η²) ∈ (−1,1). The tangent line at f(x), evaluated at E f, gives u(E f) ≥ u(f(x)) + σ(f(x))(E f − f(x)) for every
x; averaging, E u(f) − u(E f) ≤ E[(f − E f)·σ(f)]. The proof of Theorem D(b) gives, for every g: {−1,1}ⁿ → ℝ,
E[(f − E f)g] ≤ (π/2)‖g‖_∞ E|∇f|: with h = Σ_{S≠∅}|S|^{−1}ĝ(S)w_S one has E[(f − E f)g] = Σ_{S≠∅} f̂(S)ĝ(S) = Σ_j E[∂_jf ∂_jh] ≤
E[|∇f||∇h|] and |∇h| ≤ ∫₀^∞ |∇P_t g| dt ≤ (π/2)‖g‖_∞ (the bound |∇P_tg| ≤ e^{−t}(1 − e^{−2t})^{−1/2}‖g‖_∞ holds for every g; the
choice g = sgn(f − E f) is used only at the end of that proof). With g = σ(f), ‖g‖_∞ ≤ 1:
E u(f) − (π/2)E|∇f| ≤ u(E f) = √((E f)² + η²). Equality for constants, so F(x) = √(x² + η²) = Õ_η(x,0) is the best possible bound.
(The same argument works for every convex 1-Lipschitz u.) Since Õ_η ≥ |x| − (π/2)y, Theorem D(a) excludes every real-valued
two-point supersolution above Õ_η; so Question 1.1 has a negative answer for the real-analytic Õ_η and its best bound F = Õ_η(·,0).
**Expected verdict: correct.**

### B. Comparison with the revised text

- **Scope of the revision.** `diff` against the audited version (`git show 0d2701a:…/main.tex`, md5 1c77b038…) changes exactly
  the 21 lines listed in `REVISIONS.md` (91, 170, 303, 305, 311, 313, 321, 374, 376, 381, 383, 407, 409, 472, 476, 486, 488, 494,
  498, 501, 506); 547 lines before and after. The author line and the acknowledgment line are unchanged.
- **(S1) §7.1(1), l. 486.** The paper argues differently from my (S1): it starts the trees at (x,y) instead of first proving
  M(x,0) = +∞ and then splitting. I checked its argument. Definition 2.1 allows any starting point, and Lemma 2.2 needs (29) only
  at the nodes used. *Theorem A(b):* the tree of Corollary 2.3 for g (moves (a_k,0)) started at (p,y) has
  Y_{k+1} = (a_k² + Y_k²)^{1/2}, hence ends at (g,(S(g)² + y²)^{1/2}); Õ_c(x,(s² + y²)^{1/2}) = Õ_c(x,s) − y², so
  M(p,y) ≥ E Õ_c(g,S(g)) − y² → +∞. Only b = 0 is used, so in fact every dyadic supersolution above Õ_c is ≡ +∞. *Theorem D:*
  started at (x,y), the moves of T_t(m,2) (a = tα_j, splits (0,Y), stops) and the alive/dead events do not depend on y, and the
  x-coordinates are x + those of the tree from (0,0). On A_j the y-coordinate after the j-th dyadic move is
  2^{k(j−1)}(jt² + y²)^{1/2} (induction: Y_{j+1}² = t²4^{kj} + 4^kY_j²); dead branches end with Y = 0; Pr(A_m) = 2^{−k(m−1)}. So
  E Y_N = (mt² + y²)^{1/2} ≤ t√m + y, E|X_N| ≥ t(3m+1)/4 − |x| (Lemma 6.1, k = 2), and the value is ≥ tV − |x| − Λy with
  V = (3m+1)/4 − Λ√m > 0 for m > 16Λ²/9. Letting t → ∞ gives M(x,y) = +∞. All moves have b = 0 or |b| = y. The list of
  exceptions is complete: the only uses of Lemma 2.4(a) inside negative results are the last sentence of the proof of
  Theorem A(b) (l. 315) and l. 442. Remark 5.1(3) also cites Lemma 2.4(a), but it concerns 𝐌, which satisfies (29) in full.
  Remark 6.2 uses the move (x,−y) (|b| = y), and Remarks 3.3(2), 4.2 and 6.3 and Theorem B(b) use only dyadic moves. Adding
  "non-increasing in y" only shrinks the class. **Verdict on (S1): VALID.** (The shorter route of my (S1), via M(x,0) = +∞ and
  one split, would also do; no change needed.)
- **(S2) Remark 6.4, l. 476.** The paper's proof: t ↦ √(t² + η²) is 1-Lipschitz (its derivative t/√(t² + η²) has modulus < 1),
  so √(f² + η²) ≤ √((E f)² + η²) + |f − E f| pointwise. Taking expectations and using E|f − E f| ≤ (π/2)E|∇f|, which is how
  the paper describes Theorem D(b) (l. 164) and what its proof shows (l. 454), gives E Õ_η(f,|∇f|) ≤ √((E f)² + η²). Constants give equality.
  This is shorter than my tangent-line argument and needs only the inequality as stated. **Verdict on (S2): VALID.** (The
  sentence "For instance, Õ_η …" follows the sentence on 1-homogeneous obstacles, but Õ_η is an instance of the first sentence
  of the remark (κ = 1, Λ = π/2, C = 0), not a homogeneous one. This was already so in the audited version and is not misleading.)
- **`code/exact_checks.py`**, rerun with `taskset -c 0`: exit 0, 4.93 s wall, "all assertions passed", output byte-identical to
  the committed `code/exact_checks.txt` (md5 9a974dae…). The code diff against the audited version only renames: the comment
  and printed label now say "E[G_j|F_j] = E[partial_j f|F_j]" (the function `partial` computes ½(f − f∘S_j)), the variable `dj`
  is now `pj`, and the local constant K is now R. So my O5 is applied correctly.
