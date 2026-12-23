Curated by Paata Ivanisvili

# Hostile audit of `constructor_A5.md` (N113: an explicit neighbourhood for Problem 8)

22 December 2026, all times PT. Start 13:36, first version 13:44, final version. Audited: `constructor_A5.md`, md5 `6d53bc5bcfbf4088607c143e0be0a1df` (frozen), and Lemma 9 with its proof in `constructor_A4.md`, md5 `d9c3188ce37e09c6d514f30b4a0a1c32`; `code_A5/`. No blind file was opened for this audit. (Disclosure: earlier today the auditor wrote a blind report of this folder on another statement, Theorem 3.)

## Verdict

| Claim | Verdict |
|---|---|
| Inequality (2.3) | VALID, also for non-smooth K; the references should be more precise (F3) |
| Lemma 11 (a)–(f) | VALID |
| Proposition 12 | VALID |
| Section 4, the numbers R_n, and (4.1) | VALID; confirmed with an independent interval computation |
| Lemma 9 of `constructor_A4.md` | VALID |
| **Theorem 10 (a), (b)** | **VALID, for every n ≥ 3; no smoothness is needed** |
| Status line, comments and proposed sheet text | VALID WITH FIXES F1–F3 (wording only) |

**GO for the recorder**, with the wording in Section 7. Novelty: new as far as I can tell. The new content is in the dimensions in which Problem 8 is not yet settled for all bodies (on the present sheet 5 ≤ n < n₀).

## 1. The points I was asked to attack

**(2.3).** Three facts are used.
1. *Δh+(n−1)h is a non-negative measure, so its singular part is non-negative.* Correct: it is (n−1) times the first area measure S_1(K,·). Its absolutely continuous part has the density tr(D²h(u)|u^⊥) for almost every u.
2. *The density s of S_K is det(D²h(u)|u^⊥) almost everywhere.* Correct. Only s ≤ det is needed, and this has a short proof: at a point u of second-order differentiability (Alexandrov) every point of ∂K with a normal in the cap C_ε(u) lies in x+D²h(u)(C_ε(u)−u)+o(ε)B, so S_K(C_ε(u)) ≤ (det(D²h(u)|u^⊥)+o(1))·|C_ε(u)|. If S_K had a singular part, s would be the density of the absolutely continuous part and (2.3) would still hold; that S_K is absolutely continuous is used only in E[hs] = |K|/κ_n.
3. *Arithmetic–geometric mean* for the n−1 non-negative eigenvalues. Correct.
D is integrated against η and d, which are continuous; E|∇η|² = −∫η dΔη and −E⟨∇d,∇η⟩ = ∫d dΔη hold for Lipschitz functions, since Δη is a measure. The normalization (density with respect to nκ_nσ, s = 1 for the unit ball) is right.
I checked (2.3) for two families of non-smooth bodies in ℝ³ (`nonsmooth.py`). For the convex hull of a ball and two points the measure Δh+2h has a singular part of positive mass, on the circles that bound the normal cones of the two vertices. For a ball cut by two parallel planes it has none. The density inequality holds in both.

**The six inequalities.** I rederived every line.
- (2.1): Eh = 1 gives min h ≥ 1/R and max h ≤ R; max h = max ρ and min h = min ρ. Correct.
- (a): only E(ρ^{n−1}−1)² ≥ Var ρ^{n−1} and max h ≥ 1 are used. ‖α‖ ≤ λ_4‖r−1‖ needs r_2 = 0 and that r is even. Correct.
- (b): −∫η dD ≤ e·D(S) uses D ≥ 0 and −η ≤ e. This is the test with h−min h. Correct.
- (c): β ≥ 0 by convexity (p ≥ 1); its upper bound uses p ≤ 2, i.e. n ≥ 3, and a ≥ 1/W; ½p(p−1) = (n+1)/(n−1)². Correct.
- (d): 1−b₁ ≤ −log b₁ and (n−1)log b₁ = log c₁; Rx ≤ Rτ < 1 because x ≤ τ; log t ≤ t−1 with Eh = 1; E[hα] = E[η′α]. All directions are right.
- (e): the pointwise inequality is applied to K itself; h ≥ 1/R and d ≤ e^{d/2}(1−e^{−d}). Correct.
- (f): b₁a^p−1 ≤ (a^p−1)₊ uses b₁ ≤ 1, and d ≥ 0. Correct.

**Proposition 12.** Homogeneity: ‖η‖, ‖η′‖, ‖d‖, Y are bounded by multiples of 𝒢^{1/2}, and Λ, Z, x by multiples of 𝒢; so ξ* ≤ Φ(ξ*). W^{p−1} = R² is right. In s = ξ^{1/2} the function s²−Φ(s²) is (1−A₂)s²−A₁s−A₀. If it is positive somewhere, then A₂ < 1, and it has one positive zero; so ξ* < ξ. All terms of (C1), (C2) increase with R (2−p ≥ 0 because n ≥ 3) and with ξ. (n+1)/(2n) = 1−(n−1)/(2n). Correct.

**The numbers.** `numbers_iv.py` was written from the text of Proposition 12, with other interval arithmetic: (C1), (C2) and (4.1) hold for 3 ≤ n ≤ 60. The values agree with the 14 rows of `table8.out` within one unit of the last printed digit; `table8.py` reproduces its output. The smallest margins are at n = 3: (C2) 0.66198 < 0.66667, and in (4.1) the quotient of the two sides is 0.929. All 20 numerical bounds in the two paragraphs for large n are confirmed; they are monotone in n, so n = 45 and n = 46 suffice. The cases match: R_n = 1+4/n² for n ≥ 44, ε_n = 10/n³ for n ≥ 46.

**From the position to the Banach–Mazur distance (Lemma 9 of A4).** I rederived the proof.
- Interior case: |e^{vN}Tw| = |T_vw| with T_v ∈ 𝒯, polar coordinates and x = Ty. Correct.
- Boundary case: e^{vN}T stays in 𝒯 for small v > 0 also if several eigenvalues are extreme; the derivative is the mean over the pairs (i,j) of E[r₀f_{ij}], so one pair has E[r₀f] ≤ 0. (5.2) passes to the Gaussian mean because f and f₋ are homogeneous of the same degree −1. (5.3), the bound for the negative part (α₁y₁²+α₂y₂² ≥ (α₁α₂)^{1/2}|y|² where y₂² > y₁², and E(g_2²−g_1²)₊ = 2/π) and (5.4) are right. W/W₁ is a product of n−1 non-increasing factors; Chebyshev's inequality is used in the right direction; the quotient of the beta functions is (n−1)/(n+2).
- Convexity of K₀ is not used. `lemma9.py`: (5.3) agrees with Monte Carlo; the bound for E f/E f₋ holds in 60 cases, the smallest quotient is 1.02; for rotationally invariant two-valued r₀ the needed deformation is 0.76–0.89 of the x₀ of the lemma. So the constant is almost sharp and I see no room for a hidden error.
- The invariance of the equation: f_{TK}(u) = (det T)²f_K(Tᵗu) and A_{TK}(u) = |det T|A_K(Tᵗu) are right (check: T = λI gives λ^{n−1} in both).

## 2. Other attacks

- *Test on bodies that are not solutions* (`lemma11.py`). The equation enters Lemma 11 only through s = c₁a^{n+1} and through ‖α‖ ≤ 3Y/(n+1), α_2 = 0. If a is defined by s = c₁a^{n+1}, then (2.3), (a), (b), (e) and the forms of (c), (d), (f) before the second fact is inserted must hold for every smooth body. They hold for 537 random bodies of revolution (n = 3, 4, 5, 8, 20; max ρ/min ρ up to 1.48).
- *Consistency with the linear theory.* At the ball a perturbation of degree k would need −(k−1)(k+n−1) = (n+1)(n−1)λ_k. This holds for k = 2 and fails for even k ≥ 4. So the theorem does not contradict the linearization, and the hypothesis r_2 = 0 is necessary in (a).
- *Is the claim trivial or already on the sheet?* See Section 3.

## 3. Comparison with the local statements on the sheet N113

(Read at 13:38, md5 `a0b3a47d…`; the file changed while I was writing, md5 `e33e5cd0…` at 13:44, but the items used here did not.)

1. *The local theorem* (Alfonseca, Nazarov, Ryabogin, Yaskin 2021). Same statement, with a neighbourhood that is not explicit: the constants come from the equivalence of norms on spaces of polynomials of bounded degree, from the compactness of the Radon transform, and from Hölder estimates for second derivatives. I compared the text of arXiv:2101.08384. Theorem 10 contains it (it gives a neighbourhood in every dimension n ≥ 3), with an elementary proof.
2. *The stable form in item (ii)* (there are δ_n, c_n > 0 with a bound for the Blaschke–Santaló deficit if the density lies between C₁A_K^{n+1} and C₂A_K^{n+1}). δ_n is not explicit. Theorem 10 is about exact solutions only and gives no stability. Neither statement contains the other.
3. *Theorems 1 and 3.* For n = 3, for n = 4 and for n ≥ n₀ every solution is an ellipsoid, without closeness. So on the present sheet Theorem 10 is new only for 5 ≤ n < n₀. As n₀ is not computed, it is of use for each given n outside Theorem 1. (A constructor file for n = 5, `targets/busemann-petty-8-small-n/constructor_A2.md`, is in the audit stage; if it is confirmed, the range shrinks. The wording in Section 7 does not depend on this.)

## 4. Novelty

Two web searches for this audit (13:42, 13:45), four searches on Problem 8 earlier today, and the text of the local theorem: I found no explicit neighbourhood for Problem 8. Two unrefereed items of 2026 are close: arXiv:2607.09412 (iterates of the intersection body operator near the ball, a different equation) and the deposit DOI 10.5281/zenodo.24842078 (an L² stability bound for Problem 5 near the ball in C², "with a non-effective radius" according to its abstract). The list of the works that cite the local theorem could not be loaded (the server refused the request); the sheet records such a check from today. *New as far as I can tell.* The arithmetic–geometric mean inequality for the radii of curvature is a standard tool; the use of the total mass of the defect is new to me.

## 5. Required fixes (wording only)

- **F1 (status, sheet text).** Problem 8 is by now also solved for n = 4 on the sheet. In the STATUS paragraph replace "For n = 3 and for n ≥ n₀ Problem 8 is solved elsewhere in this repository" by "For n = 3, n = 4 and n ≥ n₀ Problem 8 is solved elsewhere in this repository". The sheet text has to say that in the dimensions of Theorems 1 and 3 no closeness is needed. ("n ≥ 4" may stay. Do not write "n ≥ 3" with the formula for ε_n: for n = 3 the proof gives 0.009, and the formula would give 1/108 = 0.00926.)
- **F2 (sheet text, idea of the proof).** "which is bounded by n∫|∇h_K|²" is more than what is proved: Proposition 12 with ξ = 2 gives E log(h/ρ) < 2E|∇h|². Write "2n∫|∇h_K|²". "By max|1−h_K| times the total mass" holds up to a constant factor and small terms with a−1; say so.
- **F3 (black box).** "Sections 2.5 and 4.2" is too vague. The two densities are stated in D. Hug, *Absolute continuity for curvature measures of convex sets, III*, Adv. Math. 169 (2002), no. 1, 92–117 (the densities of the absolutely continuous parts of all S_r(K,·)), and, for S_{n−1}, in R. Howard, D. Hug, *Nakajima's problem: convex bodies of constant width and constant brightness*, Mathematika 54 (2007), 15–24, Lemma 2.1. Or add the short argument of Section 1, item 2.

Optional: Section 5, comment 1: for n = 4 the neighbourhood is also not smaller than the one in [A4] (1.0227 and 1.0185 in the position; 0.00625 and 0.0062 for the distance). In [A4], Section 7, the title of the paper of 2021 should be "A solution to the fifth and the eighth Busemann–Petty problems in a small neighborhood of the Euclidean ball".

## 6. Not covered

The other parts of `constructor_A4.md` (Theorem 6, Proposition 8, its numbers) are not part of this audit.

## 7. Wording that I accept on the sheet

```latex
\item[(iii)] \emph{An explicit neighbourhood.} \emph{Let $n\ge4$, and let $K\subset\R^n$ be an origin-symmetric convex body that satisfies (2) and whose
Banach--Mazur distance to the ball is at most $1+\min\{\frac1{4n(n+6)},\frac{10}{n^3}\}$. Then $K$ is an ellipsoid.} No smoothness is assumed. (In the dimensions
of Theorems~1 and~3 no closeness is needed; as $n_0$ is not known, the statement is of use for every given $n$ outside Theorem~1.) The neighbourhood in the local
theorem of \cite{ANRY21} and the number $\delta_n$ in (ii) are not explicit; on the other hand (ii) contains a stability estimate, and this statement does not.
\emph{Idea of the proof.} Near the ball there is a linear position, with control of $\max\varrho_K/\min\varrho_K$, in which $\varrho_K^{n-1}$ has no harmonic part
of degree $2$. Scale $K$ so that $h_K$ has mean $1$. The inequality between the arithmetic and the geometric mean of the principal radii of curvature gives
$\Delta h_K+(n-1)h_K\ge(n-1)b\,a^{(n+1)/(n-1)}$ in the sense of measures, where $a$ is the section function, normalized to mean $1$, and $b\le1$. Tested with
$h_K-\min h_K$, this bounds the mean of $|\nabla h_K|^2$ by twice the product of $\max(1-h_K)$ and the total mass of the difference of the two sides, up to terms
with $a-1$; these are small, because $a-1$ has only harmonics of degree at least $4$. The total mass is at most about $n$ times the mean of
$\log(h_K/\varrho_K)$, and this mean is at most twice the mean of $|\nabla h_K|^2$. So $h_K$ is constant if $\max(1-h_K)$ is small enough compared with $\frac1n$.
```
("New as far as we can tell" for this item may be added.)

## 8. Files

`code_audit_A5/numbers_iv.py`, `lemma11.py`, `lemma9.py`, `nonsmooth.py` with outputs `*.txt`. The proof of the audit uses only `numbers_iv.py` (interval arithmetic); the other three are floating-point tests.
