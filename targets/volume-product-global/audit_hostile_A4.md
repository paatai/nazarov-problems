Curated by Paata Ivanisvili

# Hostile audit of `constructor_A4.md`: an explicit neighbourhood for the fifth Busemann–Petty problem (N112)

**State: final, 22 December 2026, 13:43 PT** (start 13:32 PT; first version with the same verdicts 13:39 PT). Audited file: md5 d9c3188ce37e09c6d514f30b4a0a1c32. No blind file was read. Own code: `code_audit_A4/`. I audited the parts A2 and A3 of this target before.

## 1. Verdicts

| claim | verdict |
|---|---|
| Lemma 7 (a), (b), (c) | VALID |
| Proposition 8 | VALID |
| the numbers R_n, ε_n (3 ≤ n ≤ 300 and n > 300) | VALID, checked again in exact rational arithmetic |
| Lemma 9 | VALID |
| **Theorem 6 (a), (b)** | **VALID** |

There is no gap in the proof. One citation has to be corrected, and the text for the sheet needs three changes (Section 5).

## 2. The points named in the task

**Lemma 7(b).** The gauge g is convex and 1-homogeneous, so Δg ≥ 0 in ℝⁿ∖{0}; as Δ(|x|G) = |x|^{−1}(Δ_SG+(n−1)G), this is (Δ_S+n−1)e^{−φ} ≥ 0. The test function f = e^φrd is ≥ 0 and Lipschitz (products of Lipschitz functions; ψ and φ are Lipschitz without smoothness of K), so it is admissible. As e^φr is a constant times e^{nφ}, ∇f = e^φr(nd∇φ+∇d); the factor n and all signs are right. Replacing a by m in E[r⟨∇ψ,∇φ⟩] ≤ 𝒫/m needs ⟨∇ψ,∇φ⟩ ≥ 0 almost everywhere, and this is part (a). The constants (ne^{2τ}−1, (2.3), max r = e^ωm) are right.

**Lemma 7(c).** ae^d = ah/ρ is a constant times r^{−1/(n−1)}. From d ≥ 0 and E a = 1: γ ≥ m^p. The mean value point lies between r and 1, and 1 ≤ max r, so the estimate has the right direction. The degrees enter with the factor −m(n−1)λ_k: the degrees 4, 8, 12, … have λ_k > 0 and help, the degrees 6, 10, … hurt with at most (n−1)|λ_6| = 15/((n+1)(n+3)). In E[(1−r)a(e^d−1)] only the set r < 1 is kept, where (1−r)/r ≤ 1/m−1. Correct.

**Proposition 8.** For η > 0 the subtraction is legitimate because 𝒫 ≥ 0. c_k is affine in m, and m ∈ [e^{−ω},1] follows from min r ≤ 1 ≤ max r; the two endpoints are (E1) and (E2). Every coefficient e^{−ω−τ}−c_k is strictly positive for each single k, and all series converge because r is Lipschitz (Σ E_k‖r_k‖² < ∞); so infinitely many degrees are no problem, and no uniform gap is needed. For n ≥ 6 (t = 0) part (b) of Lemma 7 is not used at all.

**Numbers.** For t > 0 only the degrees with |λ_k| > t are left, for the others (E2) follows from (E1). For n ≥ 7 I checked the monotonicity of E_k|λ_k| by hand (k²+7k−14 > 0 for k ≥ 2) and by exact arithmetic; for n = 6 the closed form 3(1−3y). For n > 300 every inequality of the text was checked by hand: log(n²/139)/(n−1) decreases; 0.6743 < 0.68; 0.1097 < 0.12; 12.5/n ≥ 12/n; 0.391/n ≤ 0.4/n.

**Lemma 9.** The maximum is taken over a compact set 𝒯 of positive definite maps, not over SL(n); the lemma shows that the maximum point is interior and therefore critical. Interior case: the polar decomposition of e^{vN}T stays in 𝒯 for small v. Boundary case: the direction N points into 𝒯 also if several eigenvalues are extreme, the average over the pairs (i,j) is right, and one pair with E[r₀f] ≤ 0 exists. (5.2) may be taken with a Gaussian vector because f is homogeneous of degree −1. (5.3), the constant 2/π, the power (n+2)/2 in W₁, the monotonicity of W/W₁, Chebyshev's inequality and the quotient (n−1)/(n+2) of beta functions: correct. K = TK₀ keeps max ρ/min ρ ≤ e^{τ₀+x₀}. The remark on the existence of the position for every body is correct as well.

**Theorem 6(b).** The invariance under linear maps is correct; e^{x₀} = R_n/(1+ε_n) > 1.

## 3. Own tests (evidence; `code_audit_A4/`)

- `check_numbers.py`: all conditions for 3 ≤ n ≤ 300 in exact rational arithmetic, with one-sided rational bounds for roots and π (the constructor used ball arithmetic; that output was reproduced too). Largest left sides of (E2): 0.99156, 0.99596, 0.99229, 0.99668 for n = 3, …, 6, and 0.99494 for n = 7, the worst case for n ≥ 7. All margins in (5.5) are positive.
- `lp.py`: Proposition 8 without its proof and without t: for given R the three inequalities of Lemma 7 are a linear program in ‖r_k‖² and 𝒫. For R = R_n it has only the solution r = 1 (floating point, degrees up to 600, for n ≤ 6 also up to 1500). The largest R for which this is true is 1.0036, 1.0186, 1.0338, 1.0442, 1.0516 for n = 3, …, 7; so in these dimensions the numbers of the theorem are nearly the best that Lemma 7 can give.
- `radon.py`: Lemma 7 does not need n ≥ 3, and for n = 2 there are solutions that are not ellipses, the Radon curves. On six of them, in the position r_2 = 0, the identity in (a) holds with a relative error ≤ 10^{−4} and the inequalities (a), (b), (c) hold. In (c) the quotient of the two sides tends to 1 when the curve tends to a circle, as it must, because for n = 2 the degree 6 has no gap. This is a test on true solutions.
- *n = 2 as a control:* (E1) reads R² < 1 and fails. So the criterion does not prove a false statement in the plane.
- `polytopes.py`, `edges.py`: the two inequalities for all convex bodies in the proof of Lemma 7 on 24 random polytopes in ℝ³. For a polytope (Δ_S+2)g is a positive measure on the arcs over the edges; the quadrature agrees with this exact formula. (One value −4·10^{−5} in `polytopes.txt` is a quadrature error of nearly cancelling terms; compare the last line of `edges.txt`.)
- `lemma9.py`: (5.3), (5.4) and the final inequality by quadrature, 15000 cases with n = 3, 4, 7, 30, 200, also with many equal extreme eigenvalues: the quotients are ≥ 1.0003 and tend to 1 for A → D. For 120 zonal functions r₀ per case the maximum point of F stays inside the bound x₀.

## 4. Novelty, and comparison with the sheets

| | neighbourhood | problems | what is assumed | what else |
|---|---|---|---|---|
| Alfonseca, Nazarov, Ryabogin, Yaskin (2021) | exists for every n ≥ 3, not explicit | 5 and 8 | nothing on smoothness | |
| sheet N112, item (xi) | exists, "δ is not computed" (compactness) | 5 and 8 | nothing on smoothness | an inequality for all bodies near the ball, with stability |
| sheet N112, theorem for n ≥ n₀ | all bodies | 5 | n ≥ n₀, n₀ not computed | |
| **Theorem 6** | **1+1/(90n²), for n ≥ 7 1+3/(5n²)** | **only 5** | nothing on smoothness | elementary |

- *New:* the explicit size of the neighbourhood, in every dimension n ≥ 3, and an elementary proof. The qualitative statement is not new. The paper of 2021 uses several times that δ is "small enough", with constants from a maximal function and from a contraction in L²; it gives no number.
- *Not new for large n:* for n ≥ n₀ Theorem 6 is contained in the theorem on all bodies. It is of interest for n < n₀.
- *For N113 nothing changes:* Theorem 6 says nothing about Problem 8.
- *Search* (13:39–13:42 PT): the text of arXiv:2101.08384; eight arXiv queries; two web searches; the ten works that cite the paper of 2021 (OpenAlex); Spektor, arXiv:2607.09412 (the equation I²K = cK, not Problem 5); eight folders on Problem 5 in the public notes cited on the sheet as [OMN26] (only the statements read: regularity, special classes; no neighbourhood). The deposit of F. de Melo of 4 December 2026 (DOI 10.5281/zenodo.24842078) says in its abstract that its local stability bound has "a non-effective radius"; I read only this abstract, the file was not accessible. A local result on the *dual* fifth problem was announced in 2025 (abstract of a talk); it is a different equation.
- **Verdict: NEW AS FAR AS I CAN TELL** (the explicit radius and the method). The first step of the proof, 1−e^{−d} ≤ ⟨∇ψ,∇φ⟩ and its integrated form, is in `targets/busemann-petty-5-linear/constructor_A.md`, Propositions 2 and 3, as the file says.

## 5. Required fixes

1. **Citation (Section 7).** The title is "*A* solution to the fifth and the eighth Busemann–Petty problems in a small neighborhood of the Euclidean ball".
2. **Sheet, statement.** Do not write only "Banach–Mazur distance at most 1+1/(90n²)": in the survey [ANRY23] of the same authors this distance is the *logarithm* of the factor, and with that convention the statement would be a different one. Write the inclusion B ⊂ TK ⊂ (1+1/(90n²))B.
3. **Sheet, idea of the proof.** (i) "By a linear map one can remove the part of degree 2" is true for every body; what is needed is that the image stays near the ball (Lemma 9). (ii) "bounds ‖r−1‖² by the mean of d times the oscillation of r" leaves out the first term of Lemma 7(c), which is where the degree 6 and the number 15/((n+1)(n+3)) enter.
4. **Sheet, context.** Say that for n ≥ n₀ the statement is contained in the theorem on all bodies, and that it concerns Problem 5 only.

None of these concerns the proof.

## 6. Accepted wording (LaTeX)

```latex
\item[(xiii)] \emph{An explicit neighbourhood of the ellipsoids.} \emph{Let $n\ge3$, let $K\subset\R^n$ be an origin-symmetric convex body that satisfies (1), and let $B$ be the unit ball. If
$B\subset TK\subset\bigl(1+\frac1{90n^2}\bigr)B$ for some linear map $T$, then $K$ is an ellipsoid. For $n\ge7$ the factor $1+\frac3{5n^2}$ is enough.} No smoothness is assumed. That some
neighbourhood has this property is the theorem of \cite{ANRY21}; neither there nor in item~(xi) is its size computed. For $n\ge n_0$ the statement is contained in the theorem on all bodies above.
\emph{Idea of the proof.} By an extremal choice of $T$ one reaches a position, still near the ball, in which $r=\varrho_K^{n-1}/\int\varrho_K^{n-1}d\sigma$ has no part of degree~$2$. Let
$\varphi=\log\varrho_K$, $\psi=\log h_K$, $d=\psi-\varphi\ge0$, and let $a(u)$ be the mean of $r$ over $S^{n-1}\cap u^\perp$, so that $h_Ka$ is constant. Convexity gives $1-e^{-d}\le\langle\nabla\psi,\nabla\varphi\rangle$ almost
everywhere. With the weight $ra$ the right-hand side has the integral $-\frac1{n-1}\sum_{k\ge4}k(k+n-2)\lambda_k\|r_k\|^2$, where $r_k$ is the part of $r$ of degree $k$ and $\lambda_k$ the multiplier of $r\mapsto a$ on it; the degrees $4,8,12,\dots$ have the good sign. So the mean of $d$
is bounded by the degrees $6,10,14,\dots$ of $r$; for $n\le5$ the high degrees are absorbed by a second inequality, for $\int|\nabla r|^2$, which also follows from convexity. The equation, tested with
$r-1$, bounds $\|r-1\|^2$ by $\frac{15}{(n+1)(n+3)}\|r-1\|^2$ plus the mean of $d$ times the oscillation of $r$, with factors that depend only on $n$ and $\max\varrho_K/\min\varrho_K$. Near the
ball the constants add up to less than $1$, so $r=1$.
```

## 7. Remarks (no change needed)

1. The factor in the final step is a sum of two constants, one of the size 15/((n+1)(n+3)) and one of the size (max r/min r−1)·90/n². For n → ∞ this gives the limit R^{n−1} < (1/90−o(1))n², as stated in Section 6 of the file.
2. For n = 3 the neighbourhood is small because of Lemma 7(b); `lp.py` shows that a better choice of t does not help.
3. With Theorem E of `busemann-petty-5-reductions` a solution in ℝ³ that is not an ellipsoid has a distance (as a factor) between 1.0013 and 1.3 from the ellipsoids. This sentence is correct and useful for the sheet.
