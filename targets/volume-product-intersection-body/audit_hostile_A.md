Curated by Paata Ivanisvili

# Hostile audit A: the eighth Busemann–Petty problem in ℝ³ (N113), `constructor_A.md`

Audited file: `constructor_A.md`, md5 37ffcb93feaa3850c086c29df02af498. Started 22 December 2026, 10:22 PT; first version 10:48 PT; final version: see the last line. No `blind_*` file was opened. `constructor_A2.md` was not audited (separate audit).

## 1. Verdicts

| claim | verdict |
|---|---|
| **Theorem A** (Problem 8 in ℝ³: dS_K = C·A_K⁴du implies that K is an ellipsoid) | **VALID** |
| **Theorem B** (isotropic position: S³(∫A³)⁴ ≥ 144π²|K|²(∫A⁴)³, equality only for balls) | **VALID** |
| **Proposition 1** (the opposite inequality for solutions, in every position) | **VALID**; it is the classical affine isoperimetric inequality (fix 1) |
| The table (Lemma 6) | **CORRECT**, confirmed by three own programs (Section 4) |
| The claim answers the question on the sheet and in the source | **YES**, for n = 3, in the weak sense of the source and in the original formulation of 1956 |

I found no gap. The fixes in Section 5 concern credits and wording only; no step of the proof changes.

**Novelty:** Theorems A and B: NEW AS FAR AS WE CAN TELL (Section 6). Proposition 1: known.

## 2. The question

*Source.* Alfonseca–Nazarov–Ryabogin–Yaskin (arXiv:2101.08384, pp. 1–3; checked in the TeX source): f_K(θ) = C(vol_{n−1}(K∩θ^⊥))^{n+1} for all θ, K origin-symmetric, n ≥ 3; the most general sense is "the surface area measure is absolutely continuous and its density is equal to the right-hand side"; the constant becomes C|det T|^{1−n} for TK. For n = 3 this is exactly the hypothesis of Theorem A (power 4, factor |det T|^{−2}).
*Original.* Busemann–Petty, Math. Scand. 4 (1956), p. 92 (read in the scan of the publisher): "Problem 8: Are the ellipsoids characterized by the fact that the Gauss curvature at a point of contact with a tangent plane parallel to H(u) is proportional to A(u)^{−(n+1)}?" There K has a center and n ≥ 3. For bodies with C² boundary the Gauss curvature is then positive and continuous, and S_K has the density 1/G = C·A^{n+1}. So Theorem A covers the original question for n = 3.
The statement is not empty or trivial: ellipsoids are solutions, and f_K/A_K⁴ is far from constant for other bodies (Section 4, item 4).

## 3. Line-by-line check of the proof

1. *Proposition 1.* Directions of Hölder's inequality (exponents 4/3 and 4) and of the Blaschke–Santaló inequality are right; 81·(4π/3)² = 144π². Only the inequality of Blaschke–Santaló is used, not its equality case.
2. *Linear invariance (1.2).* A_{TK}(x) = |det T|A_K(Tᵗx), h_{T^{−1}M}(u) = h_M(T^{−t}u), and the change of variables for functions of degree −3 are right. The identity ∫h_M dS_{TK} = C|det T|^{−2}∫h_M A_{TK}⁴du for all M determines S_{TK}, since differences of support functions are dense in C(S²).
3. *Isotropic position.* Exists for every body (T = M^{−1/2}, M = ∫_K xxᵗdx).
4. *(2.2).* The normalization is exact: (4π)⁷ on both sides. Both sides are scale invariant. The logic is right: (2.4) is the negation of the strict inequality, and it leads to ρ = 1.
5. *Lemma 1.* (a)–(d) are right, including the case H < L in (d). The extremal densities are those of the cylinder and of the double cone.
6. *Lemma 2.* (a) The functions ⟨·,u⟩²−1/3 span the harmonics of degree 2. (b) uses h(u)² ≥ 3q² for **every** u; min ρ = min h and max ρ = max h are right. (c) λ ≥ 1 by the correlation inequality; X = ρ²/λ ∈ [3/5,2], E(X^{5/2}−X^{3/2}) = 0, and the function is convex for X > 1/5; the chord gives λ ≤ 1.45700. (d) right. (e) the constants √2 and b = 0.86066 are right; the variance bound mm′ and the maximum over θ are right (0.06294).
7. *(4.1), (4.2).* The area formula holds for Lipschitz ρ. sec α = ρ/h(u) with h at the **normal** u, so r ≤ h(u) from Lemma 2(b) is what is needed. (1+sec α)/(1+ρ/r) ≤ 1. Right.
8. *(4.3), Lemma 3.* Even harmonics only; F_2 = (F−G)_2 when G_2 = 0. The identity for ½ω₁(x²−1)−W(x) is right; its mean is between 0 and 0.4523e, and 20·0.453²·0.0854 = 0.3505 ≤ 0.36.
9. *Lemma 4.* a ≥ 1.75b needs t ≥ −0.4, and this holds; the last bracket is ≥ 0.1179; 2+(8/3)t+t² ≤ 3.27615 at t = √2−1.
10. *Lemma 5.* Funk–Hecke with P_k(0); |P_k(0)| decreases for even k ≥ 2; right.
11. *Lemma 6 and the end.* d increases with S because the derivative is 12S+(7/6)P; S increases with r and decreases with x; r ≥ max(√0.6, √0.3·ρ). The range of ρ is [0.7745, 1.7071], inside [0.77, 1.71]: both ends are covered. D ≥ 0 and D < 0.6 are proved before the logarithm is replaced by 0.78·D (log 1.6/0.6 = 0.78334). Right.

## 4. Independent computations (`code_audit_A/`)

1. `identities.py`: all identities symbolically, all constants with an own interval arithmetic (`ival.py`): 43 of 43 checks pass.
2. `table2d.py`: Lemma 6 by branch and bound in the **two** variables (x, r), without the monotonicity argument: 0.78d − k ≥ **0.83** and k ≤ 4.955 for all √(3/5) ≤ r ≤ 0.9351, r ≤ x ≤ √(10/3)·r. The text needs only a positive number. So the margin is large.
3. `table_exact.py`: the 13 rows in exact rational arithmetic (integers only). All printed entries are correct.
4. `smooth.py`: on a smooth body that is far from an ellipsoid (f_K/A_K⁴ varies between 0.2 and 92) the factor |det T|^{−2} is confirmed at 50 points (relative error 5·10^{−13}). For ellipsoids with axes 1.6:1:0.8, 1:1:10, 1:1:0.1, 1:3:9 the two sides of Proposition 1 agree (error < 10^{−10}).
5. `bodies.py`: 22 bodies, put in isotropic position by the program, with exact areas of the sections: cube, long and flat boxes, octahedra, icosahedron, dodecahedron, cuboctahedron, rhombic dodecahedron, prisms, long and flat cylinders and double cones, long and flat ellipsoids (they become balls), perturbed balls. For each body 16 separate identities and inequalities of the proof were tested: all hold. L and J are the left and right side of (2.2); L/J = 13.9 (cube), 10.6 (octahedron), 13.4 (cylinder), 10.4 (double cone). The bounds r ≤ h and ρ ≤ (2λ)^{1/2} are attained by the cube and the cylinder, and by the octahedron and the double cone, respectively, as they must be.
6. `search.py`: 120 random polytopes with all 16 tests, 3000 more for the inequality alone, and 20 adversarial minimizations of L/J: no violation; smallest L/J = 8.89.
7. `near_ball.py`: smooth bodies that are exactly isotropic (ρ⁵ = 1+εY, deg Y = 4 or 6). L/J → 8 (degree 4) and 25.6 (degree 6) as ε → 0, as in Section 8.3 of the text. The smallest value for a convex body of this kind is **7.73**. The proof needs L/J ≥ 1.
8. `positions.py`, `box_example.py`: the position is essential. For the cube, the octahedron and four random polytopes the inequality of Theorem B **fails** in suitable other positions. Explicit example: for the box [−1,1]²×[−1/10,1/10] the quotient of the two sides is 0.80 (computed in two ways), against 1.82 in isotropic position. So Theorem B is not a trivial inequality, and the proof must use the linear invariance of the equation. It does, correctly.
9. `lemma1.py`: 200000 random profiles; the four constants of Lemma 1 are attained and never violated.
10. `dim_n.py`, `cross4.py`: the numerical remark on n = 4, 5, 6 in Section 7 is confirmed for the cube and the cross-polytope, except for one number: for the cross-polytope in ℝ⁴ the quotient is 14.33 (deterministic quadrature), not 15.5 (fix 4).

Items 5–10 are evidence. Items 1–3 confirm the computations that the proof uses.

## 5. Required fixes (wording and credits)

1. **Proposition 1 is known.** With Ω(K) = ∫f_K^{3/4}du = C^{3/4}∫A_K³du it is the affine isoperimetric inequality Ω(K)⁴ ≤ 144π²|K|² (in dimension n: Ω^{n+1} ≤ n^{n+1}κ_n²|K|^{n−1}; Blaschke, Santaló, Petty). The derivation from Blaschke–Santaló is the standard one. Replace "NEW AS FAR AS WE CAN TELL in this form" by this credit, also on the sheet.
2. **Credit for the position.** Isotropic position, and the fact that then ρ^{n+2} has no harmonic part of degree 2, are used in Section 4 and later in the source paper. Say so.
3. **Rounding in Lemma 6.** The columns "0.78 d", "k" and "difference" were computed from the unrounded s, m, q̂. From the printed rounded entries alone one gets the difference 0.2897 in the first row, not 0.29 (and in the last row m = 0.1616 instead of 0.1615). Either say this, or replace 0.29 by 0.28 in Lemma 6, in the end of the proof and in the sheet text. Any positive number is enough.
4. **Remark in "Claims" and Section 8.** "At least 10 for all polytopes that were tested" is true only for the tested ones. There are polytopes with 8.9 and smooth convex bodies with 7.73, and the limit at the ball is 8. Write "at least 7.7 in all tests". In Section 7 replace "≥ 15" for n = 4, 5, 6 by "≥ 14" (cross-polytope in ℝ⁴: 14.33); near the ball in ℝ⁴ the second-order formula of the text gives 11.7.
5. **Sheet text.** Use ρ_K as on the rest of the sheet. State the inequality of Theorem B as a result of its own. Change the last paragraph ("Still open") to n ≥ 4.

## 6. Literature

Searches on 22 December 2026, 10:25–10:43 PT: twelve arXiv queries (one timed out); DataCite (43 titles with "Busemann" and "Petty"), Crossref, HAL, figshare; five web searches; full texts of seven recent papers searched for "eighth" and "Problem 8" (among them arXiv:2408.08171, 2607.09412, 2610.05403, 2612.32832). Papers citing the source, from two other citation indexes (8 and 6 entries, together 8 different works): none claims a global result on Problem 8; the full texts of those on arXiv were searched. OpenAlex (daily limit) and Zenodo (blocked) were not accessible today.
- Only the local theorem of the source, the planar case and the bodies with symmetries (our sheet) were found. A preprint of 4 December 2026 on Problem 5 (DOI 10.5281/zenodo.24842078, abstract) says that global rigidity remains open there.
- Balestro–Martini–Teixeira (arXiv:1709.01397, Theorem 4.2) prove for smooth norms in ℝ³ that the Birkhoff normal of the unit sphere is its affine normal only for Euclidean norms. This is the equation f_K = c·h_K^{−(n+1)} (Petty), not Problem 8; areas of sections do not occur.

## 7. Wording that I accept for sheet N113

Test-compiled with the present sheet (6 pages, no errors, no overfull lines). Statement, to be added to the list in "Our progress":

```latex
\item[(iii)] \emph{Dimension three.} Every origin-symmetric convex body $K\subset\R^3$ that satisfies (2) is an ellipsoid. No smoothness and no closeness to the
ball is assumed; this answers Problem~8 for $n=3$. The proof rests on an inequality for all bodies: if an origin-symmetric convex body $K\subset\R^3$ is in
isotropic position (i.e.\ $\int_K\langle x,u\rangle^2dx$ does not depend on $u\in S^2$) and has surface area $S(K)$, then
\[
S(K)^3\Big(\int_{S^2}A_K^3\,d\sigma\Big)^4\ge144\pi^2\,\mathrm{vol}_3(K)^2\Big(\int_{S^2}A_K^4\,d\sigma\Big)^3,
\]
with equality only for balls. In other positions this inequality can fail, for example for the box $[-1,1]^2\times[-\frac1{10},\frac1{10}]$.
```

Proof, to be added after the proof of (ii):

```latex
\smallskip
\noindent\emph{Proof of} (iii). Let $\E$ be the mean over $S^2$, $\rho=\rho_K$, $h=h_K$, $A=A_K$, $V=S(K)/4\pi$ and $J=\log\E A^4-\frac43\log\E A^3$. The displayed
inequality says that $\log V-\frac23\log\E\rho^3\ge J$.

\emph{Step 1: a solution satisfies the opposite inequality in every position.} If $dS_K=CA^4d\sigma$, then $V=C\,\E A^4$ and $\E\rho^3=C\,\E(hA^4)$. By H\"older's
inequality and the Blaschke--Santal\'o inequality $\E A^3\le(\E\,hA^4)^{3/4}(\E h^{-3})^{1/4}\le(\E\,hA^4)^{3/4}(\E\rho^3)^{-1/4}$, hence
\begin{equation}\tag{4}
\log V-\tfrac23\log\E\rho^3\le J .
\end{equation}
(This is the affine isoperimetric inequality for $K$, because $\int f_K^{3/4}d\sigma=C^{3/4}\int A^3d\sigma$.) Equation (2) is invariant under linear maps, so we may
take $K$ in isotropic position, as in \cite{ANRY21}, with $\E\rho^2=1$. We show that for \emph{every} body in this position (4) forces $\rho=1$; this proves both statements.

\emph{Step 2: bounds in isotropic position.} Put $\lambda=\E\rho^5/\E\rho^3$ and $r^2=\frac35\lambda$. The density $f_u$ of $\langle x,u\rangle$, $x$ uniform in $K$, is
even with variance $\lambda/5$, and $f_u^{1/2}$ is concave. Comparison with the uniform density and with the density of a double cone gives
$r\le h\le(\frac{10}3)^{1/2}r$, so $r\le\rho\le(2\lambda)^{1/2}$, and $\frac1{12}\le f_u(0)^2\lambda/5\le\frac9{40}$. From this one gets $1\le\lambda\le1.4571$,
$e:=\E(\rho-1)^2\le0.0854$, and, for $t=A/\pi-1$, $-0.3915\le t\le\sqrt2-1$ and $\E t^2\le0.063$; hence $J\le3.28\,\E t^2$. Isotropy says that $\rho^5$ has no
harmonic part of degree~$2$.

\emph{Step 3: left side.} If $\alpha$ is the angle between $w\in S^2$ and the normal at $\rho(w)w$, then $V-1=\E[\rho^2(\sec\alpha-1)]$, $|\nabla\rho|=\rho\tan\alpha$ and
$\sec\alpha=\rho/h\le\rho/r$. So $V-1\ge\E|\nabla\omega(\rho)|^2$ with $\omega(x)=2\sqrt{r(r+x)}$. On even functions the eigenvalues of $-\Delta$ are $0,6,20,\dots$; so
$V-1\ge20\operatorname{Var}\omega(\rho)-14\,\|\omega(\rho)-\omega(1)-\frac1{24}(\rho^5-1)\|^2$ with the norm of $L^2(S^2)$, normalized measure.

\emph{Step 4: right side.} $t$ is the mean of $y=\rho^2-1$ over great circles; this operator has the eigenvalues $-\frac12,\frac38,-\frac5{16},\dots$ on the harmonics of
degree $2,4,6,\dots$; so $\E t^2\le\frac9{64}\|y\|^2+\frac7{64}\|y-\frac16(\rho^5-1)\|^2$. Also $\log\E\rho^3\le\E[(\rho-1)^2(\rho+\frac12)]$.

\emph{Step 5: conclusion.} All these terms are of the form $\E[(\rho-1)^2(\,\cdot\,)]$, up to $20(\E\omega(\rho)-\omega(1))^2\le0.36\,e$. With
\begin{gather*}
S=\tfrac{2\sqrt r}{\sqrt{r+\rho}+\sqrt{r+1}},\quad P=1+\rho+\rho^2+\rho^3+\rho^4,\quad d=20S^2-0.36-14\big(S-\tfrac P{24}\big)^2,\\
k=\tfrac23(\rho+\tfrac12)+3.28\big(\tfrac9{64}(\rho+1)^2+\tfrac7{64}(\rho+1-\tfrac P6)^2\big)
\end{gather*}
we get $V-1\ge\E[(\rho-1)^2d]$ and $\frac23\log\E\rho^3+J\le\E[(\rho-1)^2k]$. For $\rho\in[0.77,1.71]$ and $r\ge\max(\sqrt{3/5},\sqrt{3/10}\,\rho)$ one has $k\le4.96$ and
$0.78\,d-k\ge0.28$ (a table with $13$ intervals, checked in interval arithmetic and in exact rational arithmetic). So (4) gives $\log V\le4.96\,e<\log1.6$, then
$\log V\ge0.78(V-1)$, and $\E[(\rho-1)^2(0.78\,d-k)]\le0$. Hence $\rho=1$. \hfill$\square$
```

Novelty line for the sheet: "(iii) is new as far as we can tell (searches of arXiv, Crossref, DataCite, HAL and the web, December 2026); inequality (4) for solutions is the classical affine isoperimetric inequality, and the use of the isotropic position is from \cite{ANRY21}."
Progress line: "partial result --- in $\R^3$ every body satisfying (2) is an ellipsoid; in every dimension $n\ge3$ every body of revolution satisfying (2) is an ellipsoid, and so is every body invariant under $O(p)\times O(q)$, $p+q=n$." The label "verified" may be used only after the blind reconstruction is also VALID.
Last paragraph: "Still open: the problem for $n\ge4$, for bodies without such symmetries."

## 8. Files

`code_audit_A/`: `ival.py`, `identities.py`, `table2d.py` (output of both: `identities_and_table.txt`), `table_exact.py/.txt`, `bodies.py/.txt`, `search.py` (`search_1.txt`, `search_2.txt`), `smooth.py/.txt`, `near_ball.py/.txt`, `positions.py/.txt`, `box_example.py/.txt`, `lemma1.py/.txt`, `dim_n.py/.txt`, `cross4.py/.txt`.

Final version: 22 December 2026, 10:48 PT.
