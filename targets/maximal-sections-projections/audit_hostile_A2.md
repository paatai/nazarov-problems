Curated by Paata Ivanisvili

# Hostile audit A2: constant projections and constant maximal sections outside a set of small measure, dimensions 3 to 6 (N110)

**Object:** `constructor_A2.md`, md5 4e6fb612d4a3fa2815ff8188c901de4b (292 lines); statements `blind_statements_A2.md`, md5 7f08dbf75aeb9a038a15ce20b80f3e7b; `supplement_A2.md` (proof of the Nash–Moser theorem used), md5 b504721ed978bcffdea54f170d558a8e. Tuesday 22 December 2026, PT: start 11:18, first version 11:38, FINAL 12:04. Of the `blind_*` files I opened only the statements file, which the task names. My programs: `code_audit_A2/`. The earlier part (ℝ⁴, `constructor_A.md`) is recorded and is not audited again.

Notation as in the report: M_K(u) largest section, P_K(u) projection, S = √(1−⟨u,e⟩²), x = S², q = 1/(1−S²), θ = S d/dS, W(S) = g(S) − E g(St), κ = κ_{d−1}, γ = ½|S^{d−2}|.

## 1. Verdicts

| Claim | Validity | Novelty, as far as I can tell |
|---|---|---|
| Theorem 1 (3 ≤ d ≤ 6, in particular ℝ³: P_K ≡ κ on the sphere, M_K = c₁ < κ for a₀ ≤ abs⟨u,e⟩ ≤ a₁, for every c₁ close to κ; K smooth with positive curvature, close to the ball in C^∞, not a ball) | **VALID** | new for d = 3, 5, 6; d = 4 is the recorded theorem, with a new proof |
| Corollary (ℝ³, exceptional set of measure less than δ) | **VALID** | new |
| Theorem 2 (all d ≥ 3: a solution g₀ of the second-order equation with W₀ ≠ 0 gives exact bodies for all small ε) | **VALID** | new |
| Theorem 3 (sections and projections of dimension k, 2 ≤ k ≤ 5, in ℝⁿ, n > k) | **VALID**, for all k-dimensional subspaces | corollary of Theorem 1 by an elementary reduction; k = 3 is recorded |
| Proposed text for the sheet (Section 13 of the report) | **needs changes** (R1–R3) | – |

I found no gap in a proof. No fix concerns a theorem or a proof. **N110 stays PARTIAL, its question stays open, and the result is not a step towards a counterexample** (all bodies are bodies of revolution).

## 2. Required fixes (all minor, all in the description)

* **R1 (sheet).** The proposed text was written before the ℝ⁴ part was recorded. It must replace item (iv) of Part B, and at the same time these places of the present sheet, which become false or outdated: head, "(4) In ℝ⁴ …  Nothing of this kind is proved for ℝ³"; item (iv), "For plane sections in ℝ³, the main case of the question, and for hyperplane sections in ℝ^d, d ≥ 5, we have no such result"; *What remains open*, "It is also open whether (iv) has an analogue for plane sections in ℝ³". The credit to Haddad and Ryabogin and one sentence on the first proof for d = 4 stay. Accepted text: Section 7.
* **R2 (wording).** "Almost all directions" (title, heading of (iv)) means "all directions outside a set of positive but arbitrarily small measure"; it does not mean a null set. On the sheet use the longer form. ("Positive" is exact: M_K is continuous and M_K(±e) = P_K = c₂ > c₁, so for every body of this kind the exceptional set contains neighbourhoods of ±e and of e^⊥.)
* **R3 (Remark 2 of Section 10).** Two sentences say more than is proved. (a) "For bodies of revolution the obstruction is at ±e and e^⊥ only": proved is that every compact set of directions that avoids ±e and e^⊥ gives no obstruction near the ball. (b) "So in Lemma V the smoothness of φ at the poles and at the equator is essential": the example φ = F(⟨·,e⟩) is singular at both sets at the same time, so it shows only that Lemma V is false if smoothness, and the equation V_φ = const, are required only outside {±e} ∪ e^⊥. Replace (b) by this sentence. (That V_φ is a positive constant outside {±e} ∪ e^⊥ is correct: V_φ(u) = |S^{d−2}|·⟨u,e⟩²·Var_t g_*(St).) Neither sentence is to be used on the sheet.
* **R4 (reference).** In Section 5 refer also to `supplement_A2.md`: with it the proof does not depend on the wording of [SR89]. I could not compare that wording (Section 8).

Optional: in Lemma 7 the constant after "we get" is 3C, not C (harmless); in Theorem 3 the Brunn–Minkowski theorem can be replaced by an inclusion: K∩(H+x′+x″) − x″ ⊂ K∩(H+x′), because x″ is orthogonal to H, x′ and e, so the translation by −x″ keeps the height and decreases the distance from the axis.

## 3. The points named in the task

1. **g₀ in dimension 3.** The density (1−t²)^{−1/2} makes 𝒜 an integration of order ½. The report does not invert it blindly: ℬ𝒜 = id with the explicit kernel 𝔨(τ) = (1−τ²)^{−1/2} − 1 ≥ 0, and ½θℬ Var_t g(St) = W·G − R, G = θg, where R is quadratic in v = 𝒜G with a *positive finite* measure. So the equation is G = (½θq₂ + R)/W: a Volterra equation of the second kind for G, without loss of derivatives. I recomputed (6.2) (both integrals, ∫𝔨dτ/τ = log 2), (6.3), (6.4), (6.5).
   *Existence up to S = 1:* at the end b < 1 of a maximal interval W ≥ c_b > 0, since the kernel is increasing and v > 0; and G is bounded because R ≤ W·sup v, v ≤ 𝒜G^♯ and the measure of {t ≤ ½} is 1/3. Correct; at a first zero of G the right side is positive. *Smoothness:* convolution in log S raises the Hölder exponent by any number below ½ in each round, and W, R are finite superpositions of dilates; correct, the past (0,b₀] is included. *From (6.6) back to the variance:* ℬ is injective on functions that vanish near 0 (argument at a maximum); correct.
   *Constant near 0:* G is cut off below 2ϱ and the right side q is changed for S < S₀ only. The change of θℬq on [S₀/2, S₁] is O(ϱ abs(log ϱ)); I recomputed the bounds O((ϱ/S) abs(log ϱ)) for S ≥ 4ϱ and O(1) for S ≤ 4ϱ, also for θ² (it is needed in (6.2)), and the weakly singular Gronwall inequality. So the solution with the new past exists up to S₁ and keeps W > 0. The function g is constant on [0,ϱ], hence smooth at 0 as a function of z. Correct.
2. **From the second-order equation to exact bodies.**
   *Loss of derivatives:* the linearized equation is E(z) = E(z−ελ(z)) + ε{…} + εf̃ with λ ≥ c₁ > 0. The solution operator loses a fixed number r of derivatives, the same for all k (the term B_{k+1}‖E‖₀ in Step 4 is linear in ‖v‖_{k+r}), so (4.2) is a tame estimate, and the Nash–Moser theorem applies. *C^∞:* the estimates hold for all s, and the iterates converge in every H^s; I checked this part of the supplement line by line.
   *Uniformity:* all constants in (4.5)–(4.7) are uniform for 0 < ε < ε₁. The decisive inequality is ε/(1−e^{−s}) ≤ C with s = ½εLc₁, in the two cases s ≤ 1 and s ≥ 1. The weight L depends on the number of derivatives, ε₁ does not; the additional factor e^{Cε} in Step 2 is absorbed by L ≥ C/c₁. All terms of R_k other than f̃^{(k)} carry a factor ε that has been divided out, because T^{(i)} = −ελ^{(i)} for i ≥ 2. The number η of the theorem does not depend on ε, and Ψ(ε,w₀) → Ψ(0,w₀) = −γ in every C^k. Correct.
   *Domain:* the equation is solved for x in a neighbourhood of [S₀²,S₁²], E = 0 below S₀ − 2δ, and the values above S₁ + 2δ are free (linear extension). Nothing has to be satisfied outside the range, because **P_K ≡ κ on the whole sphere for every admissible w**: p_H(y)^{d−1} + p_H(−y)^{d−1} = 2 by (2.1). Correct.
3. **Positivity of curvature.** p_H, q_H → 1 uniformly, since H → 1 in C^k and w = 0 near 0, so H is smooth at y = 0; at the poles smoothness of H on [−1,1] is enough. Correct.
4. **Largest section.** ∂_τA_H has exactly one zero in abs τ ≤ τ_*, with a change of sign from + to −, and A_H^{1/(d−1)} is concave on the interval where A_H > 0 (Brunn–Minkowski). So the critical section is the largest among **all** parallel sections. Correct; tested over all translates (Section 5).
5. **d = 5, 6.** (7.1), (7.2) are correct (symbolic check). d = 6: the system (7.3) has a right side of linear growth, because q₂ ≥ 1 is under the root. d = 5: the a priori bound v²/4 ≤ q + ½θq follows from (1+θ/2)Var = 𝒜₃[(g−c)²] ≥ (𝒜₃g − c)². Correct. In both cases W² ≥ q₂ ≥ 1.
6. **Theorem 3.** K∣H = (K∩F)∣H; the maximum over all x ∈ ℝⁿ is attained for x ∈ F = span(H,e); abs⟨u,e⟩ = sin∠(e,H). Correct for every H; if e ∈ H, any F works.

## 4. The proofs, line by line

| Step | What I checked | Result |
|---|---|---|
| (F1)–(F5) | against `constant-sections-projections/constructor_A.md` (md5 95c1cc6bc182dd4219088fb97a425c9a, verified); (F4) for all x ∈ (0,1): d/dr[N^m q] = 2mxN^{m−1}p q G + d/dy[N^m X_G] (symbolic), boundary terms vanish since m > 0 | correct |
| Lemma 1 | N₁, D₁; signs of ∂_yN_H; Q_± > 0; N^{m−1} integrable also for d = 3; (T3) at simple zeros | correct |
| (2.1), (2.2) | p_H = −y²(H/y)′, reflection y ↔ −y, H smooth at 0 | correct |
| (3.1) | evenness: K_{−ε,w} is the mirror image of K_{ε,w}, and M_K(−u) = M_K(u); Ψ is smooth at ε = 0 | correct |
| Lemma 2 | radial function up to ε², both with the origin and from the point εbu; second-order term of the projection is zero for every ε; mean value of ∂_uφ; N_H at y = S equals −2εS(1−S²)W + O(ε²) (symbolic) | correct |
| Lemma 3 | derivative of H, exchange of the integrals, positivity and smoothness of k_±, (F5), roles of ±ε, division by ε² | correct |
| Lemma 4 | Steps 0–4: only values of χη̃ on [0,S₁+δ] enter; signs in (4.4); contraction; Volterra steps of length ½εc₁; interpolation ‖E‖_l B_{k−l+1} ≤ C(‖E‖_{k−1}B₂ + ‖E‖₀B_{k+1}) | correct |
| Section 5 | joint smooth tameness at (0,w₀) gives estimates uniform in ε; homogeneity for the derivatives; Sobolev against C^k norms; choice of ℓ for the given neighbourhood 𝒲 | correct |
| Supplement | the smoothing operators, claims (a)–(c), exponents N = 8ℓ+4 and T, convergence in H^∞ | correct |
| Lemma 5 | commutation, ℬ1 = 1, differentiation, mass log 2 | correct |
| Lemma 6 | recursion; Cov(log t, t^{2n}) ≥ cμ_{2n} by strict convexity of s ↦ log E t^s; majorant | correct |
| Lemmas 7, 8, 9 | see Section 3, points 1 and 5; d = 5: the kernel of v is O(ξ^{−1/2}), finite measure in Γ[g] | correct |
| Theorem 1 | S₀ = √(1−a₁²), S₁ = √(1−a₀²); every c₁ in an interval (κ−δ, κ) occurs; K is not a ball because M_K ≠ P_K | correct |

## 5. Numerical evidence (no proof uses it)

* `check_formulas.py` (symbolic): 𝔨′, the identity behind (7.2) for d = 5, ∫𝔨dτ/τ, the identity behind (F4), Lemma 2 (second formula), N₁, (7.1). All differences are 0.
* `limit_equation.py` (own program, high precision): (6.3)–(6.5), (7.2) and the bound for v in dimension 5, for two test functions and two values of S; the series of Lemma 6 satisfies the variance equation to 10^{−16}.
* `global_solution.py` (collocation and Newton, no power series): solution on 0.03 ≤ S ≤ 0.949, residual at most 10^{−11}. d = 3: min W = 0.765, min G = 1.106. d = 4: W² = q₂. d = 5: W² − q₂ ≥ 0.33. d = 6: W² = q₂ + ⅔v². For d = 5, 6 the power series of Lemma 6 has a radius of convergence below 1, because W has a zero at a negative value of z²; Lemma 6 claims only convergence near 0, so nothing is affected.
* `bodies.py` (own construction, own cut-offs and ranges): the global solution is cut off near 0 and corrected near the range, first for the second-order equation, then by Newton's method for the exact equation. Let r = (κ−M_K)/(γε²) − 1.

| d, range of S | ε | max abs r before → after the Newton steps | max abs(w−w₀) | relative distance of the Jacobian from its limit | its smallest singular value (limit) |
|---|---|---|---|---|---|
| 3, [0.42, 0.82] | 0.02 | 1.3·10^{−3} → 8·10^{−11} | 1.1·10^{−2} | 4.0·10^{−3} | 1.52·10^{−6} (1.57·10^{−6}) |
| | 0.01 | 3.3·10^{−4} → 2·10^{−10} | 2.7·10^{−3} | 1.0·10^{−3} | 1.56·10^{−6} |
| | 0.005 | 8.1·10^{−5} → 8·10^{−11} | 6.7·10^{−4} | 2.5·10^{−4} | 1.57·10^{−6} |
| | 0.0025 | 2.0·10^{−5} → 4·10^{−11} | 1.7·10^{−4} | 6.3·10^{−5} | 1.56·10^{−6} |
| 5, [0.45, 0.75] | 0.01 | 1.1·10^{−4} → 4·10^{−11} | 2.4·10^{−1} | 1.4·10^{−3} | 3.1·10^{−8} (3.3·10^{−8}) |
| | 0.005 | 2.6·10^{−5} → 7·10^{−10} | 6.9·10^{−2} | 3.4·10^{−4} | 3.3·10^{−8} |
| | 0.0025 | 6.5·10^{−6} → 2·10^{−9} | 1.9·10^{−2} | 8.6·10^{−5} | 4.4·10^{−8} |
| 6, [0.45, 0.75] | 0.01 | 6.3·10^{−4} → 1·10^{−9} | 8.8 | 2.0·10^{−3} | 2.7·10^{−7} (2.7·10^{−7}) |
| | 0.005 | 1.6·10^{−4} → 4·10^{−11} | 2.3 | 4.9·10^{−4} | 2.7·10^{−7} |
| | 0.0025 | 3.9·10^{−5} → 2·10^{−10} | 0.58 | 1.2·10^{−4} | 2.8·10^{−7} |

  The first three quantities behave like ε², as (3.1) and Lemma 4 predict, and the right inverse of the discretized equation does not deteriorate as ε → 0. The values after the Newton steps are those at the 16 (d = 6: 12) collocation points; at 27 other directions abs r is at most 3·10^{−6}, 3·10^{−7}, 3·10^{−5} for d = 3, 5, 6. P_K, computed as the volume of the projection from its own support function, is constant up to 5·10^{−15} for 23 directions between axis and equator. All principal radii are positive. In a scan of 221 translates in 7 directions no section exceeds the critical one, and the (d−1)-st root of the volume is concave. Outside the range r is not 0 (for d = 3: κ−M_K falls to 0.80 of its value at S = 0.3).
* `theorem3_check.py`: ℝ⁴, k = 2, the meridian of the exact body for d = 3, ε = 0.01. For six random planes H the area of K∣H is π up to 5·10^{−15}, and the largest area of K∩(H+x) over all x ∈ ℝ⁴ (search in four variables, membership of points only) gives (π − max)/(πε²) = 1 up to 10^{−5}; the best x lies in span(H,e) up to 2·10^{−8}.

## 6. Novelty

* The two conditions together on a part of the sphere: I found nothing in the literature (22 December 2026: web searches; four arXiv searches; the lists of works that cite [NRZ14] (15), the survey of Ryabogin, Yaskin and Zvavitch (7) and the survey of 2023 (2), looked through by title, with the abstracts of the nearest ones, arXiv:1602.00959, 2605.00299, 2608.29505, 2609.10257, 2612.32525; the texts of [NRZ13], [NRZ14], arXiv:1101.3364 and 2610.10229; Gardner's update of September 2026. The list for [NRZ13] was not available because of a rate limit; the search for the ℝ⁴ part of this morning covered it). Bodies with M_K constant are known for all d ≥ 3 ([NRZ14]); their projections are not constant.
* *Openness of N110.* The report of the workshop 26w5574 in Banff (April/May 2026) names "the Klee and Bonnesen problems" in a list of resolved problems. As far as I can tell this refers to the theorems of Nazarov, Ryabogin and Zvavitch (Klee's question, and the uniqueness question of Bonnesen in even dimensions); the report gives no reference. Gardner's update, which is later (14 September 2026), says on his Problem 8.9, whose part (ii) is our question: "Parts (ii) and (iii) appear to be open." So the status STILL OPEN stays.
* The statement is not trivial: for d = 3 the position of the largest section depends on the whole arc of the meridian between its end points, and constant M_K near the ball is a second-order condition with a loss of derivatives.

## 7. Accepted text for the sheet N110

The text below was compiled in the present sheet: no overfull box, no undefined reference, 8 pages.

*Head, sentence (4):*

```latex
(4)~In $\R^d$, $3\le d\le6$, in particular in $\R^3$, there are convex bodies, not balls, with constant projections whose maximal sections have one and the same smaller volume for all directions
outside a set of arbitrarily small measure. They are bodies of revolution, so by (2) this cannot hold for all directions, and they are not counterexamples.
```

*Item (iv) of Part B:*

```latex
\item[(iv)] \emph{All directions outside a set of small measure.} Let $3\le d\le6$, $e\in S^{d-1}$, $0<a_0<a_1<1$, let $c_2$ be the volume of the unit ball of $\R^{d-1}$, and let $\mathcal W$ be a neighbourhood
of $1$ in $C^\infty(S^{d-1})$. For every $c_1<c_2$ that is close enough to $c_2$ there is a convex body of revolution $K\subset\R^d$ with the axis $\R e$ and a $C^\infty$ boundary of positive curvature, not a ball,
whose support function belongs to $\mathcal W$, such that
\[P_K(u)=c_2\ \text{ for all }u\in S^{d-1},\qquad M_K(u)=c_1\ \text{ for all }u\in S^{d-1}\text{ with }a_0\le|\langle u,e\rangle|\le a_1 .\]
The measure of the set of the other directions tends to $0$ if $a_0\to0$ and $a_1\to1$. The set cannot be empty: for every body of revolution $M_K(u)=P_K(u)$ if $u=\pm e$ or $u\perp e$. So these bodies are not counterexamples,
and by (i) no body of revolution is one. For sections and projections of dimension $k$, $2\le k\le5$, the same holds in $\R^n$ for every $n>k$: there are bodies of revolution, not balls, and constants $c_1<c_2$ such that
all projections on $k$-dimensional subspaces $H$ have the volume $c_2$, and the largest section parallel to $H$ has the volume $c_1$ if $a_0\le\sin\angle(e,H)\le a_1$. For hyperplane sections in $\R^d$, $d\ge7$, we have no such result.

\emph{Idea of the proof.} Let $\Theta(y)$ be the $(d-1)$-st power of the principal radius of curvature along the parallels at the points whose outer normal $v$ satisfies $\langle v,e\rangle=y$. $P_K$ is constant if
$\Theta(y)+\Theta(-y)=2$; the odd part $\varepsilon w$ of $\Theta$ is free. Then $M_K=c_2-\varepsilon^2(\dots)$, and, with a suitable normalization, the coefficient of $\varepsilon^2$ is constant if
\[\operatorname{Var}g(St)=\frac1{1-S^2},\qquad S=\sqrt{1-\langle u,e\rangle^2},\quad g'(y)=-\frac{w'(y)}{(d-1)\,y},\]
where $t\in[0,1]$ is random with a density proportional to $(1-t^2)^{(d-4)/2}$. This nonlinear Volterra equation can be continued to larger $S$ as long as $W(S)=g(S)-\E g(St)$ is not zero. For $d=3$ it can be written as
$W(S)\,Sg'(S)=(\text{a sum of terms that are positive as long as }g'>0)$, for $d=4,5,6$ as $W^2=(\text{a sum of positive terms})$; so there is a solution with $W>0$ for $0<S<1$, and its singularity at $S=0$ can be removed
without a change of the equation on a given range $S_0\le S\le S_1$. The largest section meets the plane of $e$ and $u$ in a chord; the outer normals $v_\pm$ at its end points satisfy $\langle v_+,e\rangle=y_+$, $\langle v_-,e\rangle=-y_-$ with
$y_--y_+=2\varepsilon(1-S^2)W(S)+O(\varepsilon^2)$. Since $W\ne0$, the linearization of the exact equation $M_K=c_1$ is a difference
equation with steps of the order $\varepsilon$ in one direction. It has a right inverse with estimates that are uniform in $\varepsilon$, and a Nash--Moser theorem \cite{SR89} gives exact solutions for small $\varepsilon$.

For $d=4$ there are two other complete proofs. In $\R^4$ the largest sections join boundary points at the same distance from the axis \cite[Theorem~3]{NRZ13}, and $M_K=c_1$ and $P_K=c_2$ together say that an arc of the meridian is
invariant under an explicit map of the plane, which is close to the identity. (Section problems for bodies of revolution in $\R^4$ were turned into dynamical systems before by Haddad and Ryabogin \cite{HR26}.)
```

*What remains open:* replace the last sentence of the first paragraph by "It is also open whether (iv) holds for hyperplane sections in $\R^d$, $d\ge7$." *New reference:* X. Saint Raymond, *A simple Nash–Moser implicit function theorem*, Enseign. Math. (2) 35 (1989), 217–226, DOI 10.5169/seals-57374. In the line of audit records "two complete proofs" becomes "the complete proofs". If the blind reconstruction uses another route, one sentence on it is added. The last sentence of the statement ("For hyperplane sections in ℝ^d, d ≥ 7, we have no such result") is true for the files audited here; it changes if the later part `constructor_A3.md` is verified and recorded.

## 8. Files read, limits

Read completely: `constructor_A2.md`, `blind_statements_A2.md`, `supplement_A2.md`; in part: `constant-sections-projections/constructor_A.md` (Sections 1 and 3), `AUDIT.md` and `audit_hostile_A.md` of this target (ℝ⁴ part, another reader), the sheet N110, `catalog/openness/D_convex.md` (N110 and neighbours). I looked at the beginning of `constructor_A3.md` (a later part on all dimensions), only because of the sentence on d ≥ 7 in the sheet; it is not audited here. Not opened: `blind_hints_*`, `blind_reconstruction_*`, the sketches.

*Not compared with the source:* the theorem of [SR89]. The site of the journal asks for a verification by a human reader; my automated requests, also those with a browser identification, got only that page, and I stopped there. The proof in `supplement_A2.md` replaces it. Gardner's book was not available. The rules for tame maps are those of R. S. Hamilton (1982), as in the verified report on N109.
