Curated by Paata Ivanisvili

# INTEGRATION: target `constant-maximal-sections-2` (problem N110; 29 December 2026, PT)

Contents: (a) fields for `problems.yaml`; (b) line for `catalog/openness/D_convex.md`; (c) files; (d) what was not done; (e) every change of the sheet; (f) notes for older papers.

**Base of the sheet:** commit 7e9db6b9a, `problem.tex` md5 5de4cdc5951ea47c6aa0ea15b7ec14e8.

## (a) Fields for `problems.yaml`, entry N110

`progress: partial`, `result: partial`, `literature_status: STILL OPEN`, `solution_citation` and `target` stay as they are. `papers`: add `constant-maximal-sections-analytic`. New keywords: `real-analytic bodies`, `Wiman–Valiron method`.

`our_status` (complete new field; three places changed: end of (2), the part “Open”, the last sentence):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial; the question itself, whether a convex body that is not a ball can have constant maximal sections M_K ≡ c₁ and constant projections P_K ≡ c₂, remains open in every dimension d ≥ 3, also near the ball. (1) With sections or chords through one fixed interior point in place of the maximal sections the answer is known now, without any assumption of smoothness, symmetry or closeness to a ball: a convex body in ℝ³ is a ball if all its chords through the point have the same length and all its projections have the same area; this answers a question of Gardner, printed as Question 13 in the survey of Ryabogin, Yaskin and Zvavitch (2013). A convex body in ℝ^d, 3 ≤ d ≤ 6, is a ball if all its hyperplane sections through the point have the same volume and all its projections have the same volume; for d ≥ 7 this is proved if the body contains a ball centred at the point whose central sections have at least 2/d times the volume of those of the body. Near a ball the same holds for sections of dimension k through the point, (d−1)/2 < k ≤ d−1. Infinitesimal version: if φ is an odd C³ function on the sphere S^(d−1) and the integral of (∂_uφ)² over the great sphere orthogonal to u does not depend on u, then φ = 0. For the question itself this gives: a counterexample in ℝ³ has no interior point through which all chords have the same length. (New as far as we can tell; that a counterexample has no point through which all hyperplane sections have the same volume is contained in Makai–Martini 1996.) (2) On the question itself: no convex body with a mirror hyperplane, in particular no body of revolution, is a counterexample (every d ≥ 3), so a counterexample in ℝ³ has a chiral or S_4m symmetry group; near the ball the problem reduces at second order to one quadratic equation V_φ = const for the odd part of the support function, which has no non-linear polynomial solutions; this gives local rigidity among bodies whose support function is a spherical polynomial of bounded degree. New on 29 December 2026, for every d ≥ 3: the ball is locally unique in a class of real-analytic bodies. There are ρ_d < ∞ and ε_d > 0 such that a convex body whose support function is 1 + f on the sphere, where f extends holomorphically with |f| ≤ ε_d to the complex neighbourhood Q_{ρ_d} = {z ∈ ℂ^d : z·z = 1, |Im z| < sinh ρ_d} of the sphere, is a ball if M_K and P_K are constant on some non-empty open set of directions; the degree of f is not bounded. The main step is that V_φ = const has no non-linear odd solution that is holomorphic on Q_{ρ_d}. For every ρ > 0 the local question on Q_ρ is reduced to this equation. The number ρ_d is not computed, and nothing new is proved for bodies near the ball that are only smooth. (New as far as we can tell; two complete proofs by different methods.) (3) In every dimension d ≥ 3, in particular in ℝ³, constant projections are compatible with smaller constant maximal sections for all directions outside a set of positive but arbitrarily small measure: for every unit vector e and every δ > 0 there is a closed set 𝒟 of directions, whose complement has measure less than δ, such that for every c₁ < c₂ close enough to c₂ there is a smooth convex body of revolution with the axis ℝe, not a ball, arbitrarily close to the ball, with P_K ≡ c₂ for all directions and M_K = c₁ on 𝒟; for 3 ≤ d ≤ 6 one can take 𝒟 = {u : a₀ ≤ |⟨u,e⟩| ≤ a₁} with arbitrary 0 < a₀ < a₁ < 1 (by the paper on parts (3) and (4) this holds for every d ≥ 3). The same holds for sections and projections of every dimension k, 2 ≤ k < n, in ℝⁿ. For a body of revolution M_K = P_K at the poles and on the equator, so these bodies are not counterexamples. (New as far as we can tell.) (4) Symmetry groups of cohomogeneity at most one: let Γ be a closed group of orthogonal transformations of ℝ^d, d ≥ 3, with an orbit of codimension at most one in the unit sphere. A Γ-invariant convex body with M_K and P_K constant is a ball if d ≠ 5; for d = 5 this is proved for bodies close to the ball in the Hausdorff metric. No smoothness is assumed. The essential cases are the groups SO(3), SU(3), Sp(3), F₄ acting on the traceless Hermitian 3×3 matrices over ℝ, ℂ, ℍ, 𝕆 (dimensions 5, 8, 14, 26), where in general there is neither a mirror hyperplane nor a centre of symmetry; for SU(3) in ℝ⁸, Sp(3) in ℝ¹⁴ and F₄ in ℝ²⁶ it is enough that P_K − M_K is constant near the directions u with tr u³ = 0. For ℝ²⁶ exact computer algebra is a part of the proof. (New as far as we can tell.) Open: general bodies, also near the ball (smooth bodies, and real-analytic bodies with a complex neighbourhood smaller than Q_{ρ_d}); the smallest missing step is Lemma V (odd solutions of V_φ = const are linear), which is proved for functions that are holomorphic on Q_{ρ_d} and open for real-analytic functions with a smaller neighbourhood and for smooth functions; the infinitesimal version in (1) is the case without the term that comes from the choice of the largest section; for (1), whether the additional condition is needed for d ≥ 21 (for 7 ≤ d ≤ 20 it is not needed, by the paper on part (1)), and chords in dimension d ≥ 4; for (4), SO(3)-invariant bodies in ℝ⁵ far from the ball. Papers on all four parts final (the cases ℝ¹⁴ and ℝ²⁶ of part (4) far from the ball are not in the paper); the paper on the real-analytic case of part (2) is a draft, paper audit pending.'
```

`short_title` (complete new field):

```yaml
  short_title: 'Constant maximal sections and projections (Bonnesen): open; the ball is locally unique among bodies that are real-analytic on a fixed large complex neighbourhood of the sphere; some non-balls in ℝ³ have both outside a small set of directions; with chords (question of Gardner) or sections through a point, only balls'
```

`status_refs` (one new entry; the four present ones stay):

```yaml
  - label: R. J. Gardner, Geometric Tomography, Second Edition, Corrections and Update, version 3.0 (14 September 2026); Problem 8.9, parts (ii) and (iii) “appear to be open”; part (ii) is this question
    url: https://faculty.gardner.wwu.edu/Update%20Version%203_0.pdf
    locator: p. 37
```

## (b) Line for the block P073-Q2 / P137-Q1 in `catalog/openness/D_convex.md`

- 2026-12-29 (20:20 PT): status unchanged (STILL OPEN; Gardner's update of 14 September 2026, p. 37, says that parts (ii) and (iii) of Problem 8.9 “appear to be open”, and (ii) is this question). Own partial result on sheet N110, Part B, items (vii), (viii) (`targets/constant-maximal-sections-2/AUDIT.md`; hostile audit and blind reconstruction VALID, two different proofs). For every d ≥ 3 there are ρ_d, ε_d > 0 such that a convex body with h_K = 1 + f, f holomorphic and |f| ≤ ε_d on Q_{ρ_d} = {z·z = 1, |Im z| < sinh ρ_d}, is a ball if M_K and P_K are constant on a non-empty open set of directions; odd functions that are holomorphic on Q_{ρ_d} and have constant V_φ are linear; for every ρ > 0 the local question on Q_ρ is reduced to this equation. Nothing new for smooth bodies, for small ρ and for bodies far from the ball. Paper: `paper/constant-maximal-sections-analytic` (draft).

## (c) Files (under `integration/n110/`, same relative paths as in the repository)

| File | State |
|---|---|
| `problems/N110-constant-maximal-sections-together-with-constant/problem.tex`, `problem.pdf` | new version of the sheet (13 pages) |
| `paper/constant-maximal-sections-analytic/main.tex`, `main.pdf`, `STATUS.md`, `code/` | new paper, draft 1 (19 pages) |
| `targets/constant-maximal-sections-2/AUDIT.md`, `INTEGRATION.md` | new |

To be copied by the coordinator from the shared folder to `targets/constant-maximal-sections-2/`: `n110_audit_hostile_A.md` as `audit_hostile_A.md`, `n110_blind_reconstruction.md` as `blind_reconstruction_A.md`, `n110_audit_code/` as `code_audit_A/`, `n110_blind_code/` as `code_blind_A/`. The other files of the target are in the repository.

## (d) Not done

- `problems.yaml`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md`, `catalog/openness/*` and the older papers were not touched.
- The paper audits are pending. The integrator was the hostile auditor of this target; so the integration is not a third independent reading. Statements that only one author has seen: Proposition 6.15 (second order for bodies of class C², all d, relative error), Remark 6.17, Lemma 2.7(c).
- The sheet does not mention Proposition 6.15. After the paper audits one sentence can be added at the end of item (ii): "For every $d\ge3$ and $\|f\|_{C^2}=\varepsilon$ small, $(1-C\varepsilon)\frac12V_f\le P_K-M_K\le(1+C\varepsilon)\frac12V_f$."
- The constructor's later work on smooth functions (`log_A.md`, items 19 ff.) is not used.
- In the hostile audit the locator "introduction" for Problem 8.9(ii) in arXiv:1101.3364 is wrong; it is Section 4. The file was not changed, because its md5 is quoted.

## (e) The sheet N110: every changed place

In addition the first line is now a comment, as on the other sheets. Nothing was removed.

### 1. Header, line ``Our progress'', item (3)

Old:

```latex
(3)~Near the ball the problem reduces at second order to one quadratic equation, with rigidity for support functions of
bounded degree.
```

New:

```latex
(3)~Near the ball the problem reduces at second order to one quadratic equation, with rigidity for support functions of
bounded degree. New on 29~December 2026: in every dimension $d\ge3$ the support function of a counterexample cannot extend holomorphically to a certain fixed, large complex
neighbourhood of the sphere and be close to $1$ there; it is enough that $M_K$ and $P_K$ are constant on a non-empty open set of directions. For bodies near the ball that are only smooth, or real-analytic with a smaller complex
neighbourhood, the question is open.
```

### 2. Section 2, item ``Local behaviour''

Old:

```latex
functions, given by Radon-type and cosine transforms) vanish on odd perturbations, so the problem is decided at second
order.
```

New:

```latex
functions, given by Radon-type and cosine transforms) vanish on odd perturbations, so the problem is decided at second
order. For real-analytic bodies that are close to the ball on a large complex neighbourhood of the sphere this has been carried out, see (vii) in Part~B of the section \emph{Our progress}.
```

### 3. Section 2, item ``Most recent confirmation of openness''

Old:

```latex
\item \textbf{Most recent confirmation of openness:} the survey \cite{ANRY23} (2023), Problem~1 followed by ``We do not
know the answer to any of these questions even in a small neighborhood of the unit ball''; and
```

New:

```latex
\item \textbf{Most recent confirmation of openness:} Gardner's update of his book \cite{Gar26} (version 3.0 of 14~September 2026, p.~37) says about Problem~8.9 of \cite{Gar06}: ``Parts (ii) and (iii) appear to be open.''
Part~(ii) is the question of this sheet (see \cite[Section~4]{GRYZ12}). Earlier: the survey \cite{ANRY23} (2023), Problem~1 followed by ``We do not
know the answer to any of these questions even in a small neighborhood of the unit ball''; and
```

### 4. Part A, last bullet (what (A4) gives)

Old:

```latex
(A4) settles the equation without this term. With the term it is Lemma~V below, and we have no proof.
```

New:

```latex
(A4) settles the equation without this term. With the term it is Lemma~V below; we have a proof only for functions that extend holomorphically to a large complex neighbourhood of the sphere,
see (vii) in Part~B.
```

### 5. Part B, new items (vii) and (viii) (inserted before the end of the list)

Old:

```latex
Other readers, who knew only the statements, found complete proofs of all three cases. For $\R^{14}$ and $\R^{26}$ one of them has a different last step, one pointwise inequality between polynomials along the boundary curve (constant $0.9$).
\end{itemize}
```

New:

```latex
Other readers, who knew only the statements, found complete proofs of all three cases. For $\R^{14}$ and $\R^{26}$ one of them has a different last step, one pointwise inequality between polynomials along the boundary curve (constant $0.9$).

\item[(vii)] \emph{Local rigidity for real-analytic bodies with a large complex neighbourhood} (29~December 2026). Let $d\ge3$. For $\rho>0$ let
\[
Q_\rho=\{z\in\C^d:\ z_1^2+\dots+z_d^2=1,\ |\operatorname{Im}z|<\sinh\rho\},
\]
a complex neighbourhood of $S^{d-1}$. A function on $S^{d-1}$ is called \emph{holomorphic on $Q_\rho$} if it extends to a holomorphic function on $Q_\rho$. Every real-analytic function has this property for some $\rho>0$; spherical polynomials
and restrictions of entire functions on $\C^d$ have it for every $\rho$. For $\varphi\in C^1(S^{d-1})$ let
$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{|C_u|}\big(\int_{C_u}\partial_u\varphi\big)^2$, where $|C_u|$ is the measure of $C_u=S^{d-1}\cap u^\perp$; for $d=3$ this is the $V_\varphi$ of (ii). \emph{Linear} means $\varphi(\theta)=\langle b,\theta\rangle$.
\begin{theorem*}[local rigidity in the real-analytic category]
\textup{(a)} For every $d\ge3$ there is $\rho_d<\infty$ such that every odd function $\varphi$ on $S^{d-1}$ that is holomorphic on $Q_{\rho_d}$ and for which $V_\varphi$ is constant is linear. No bound for $\varphi$ is assumed.

\textup{(b)} For every $d\ge3$ there are $\rho_d<\infty$ and $\varepsilon_d>0$ such that the following holds. Let $K\subset\R^d$ be a convex body with $h_K=1+f$, where $f$ is holomorphic on $Q_{\rho_d}$ and $|f|\le\varepsilon_d$ there. If $M_K$ and $P_K$
are constant on some non-empty open subset of $S^{d-1}$, then $K$ is a ball.

\textup{(c)} Let $\rho>0$, and suppose that every odd function that is holomorphic on $Q_\rho$ and has constant $V_\varphi$ is linear. Then \textup{(b)} holds with $Q_\rho$ and some $\varepsilon(\rho,d)>0$ in place of $Q_{\rho_d}$ and $\varepsilon_d$.
\end{theorem*}
\noindent Consequently, if $\rho>\rho_d$ and $A<\infty$ are fixed, then among the bodies whose support functions are holomorphic and bounded by $A$ on $Q_\rho$ no counterexample is close to the unit ball in the Hausdorff metric.
In (iii) the degree of $f$ was bounded and $\varepsilon_L$ depended on it. Here $f$ runs through a neighbourhood of $0$ in an infinite-dimensional space, and this neighbourhood contains many bodies with constant $P_K$ that are not balls.

\emph{What this does not give.} The number $\rho_d$ is large, and the proof does not compute it. Nothing new is proved for bodies near the ball that are only smooth, and for real-analytic bodies with a smaller $Q_\rho$ part~(c) is only a reduction. So the question
of the source, which is open ``even in a small neighborhood of the unit ball'', is not answered. For smooth bodies one cannot replace ``constant'' by ``constant on an open set'': see (iv).

\emph{Idea of the proof.} For $g$ in the complex rotation group $SO(d,\C)$ with $\log\|g\|<\rho$ the image of $S^{d-1}\cap e_d^\perp$ under $g$ lies in $Q_\rho$. Integrals over these compact sets depend holomorphically on $g$, so $V_\varphi$, $P_K$ and, near the ball,
$M_K$ (a critical value, by Brunn's theorem) extend to complex directions, and an identity on an open set of real directions holds for all of them. Let $M(t)$ be the maximum of $|\varphi|$ on $\{|\operatorname{Im}z|\le\sinh t\}$. Then $\log M$ is convex; let $N(t)$ be its derivative.
Suppose that $N$ is large. As in the theory of Wiman and Valiron for entire functions, for suitable $t$ the function $\varphi$ looks near a point of maximum modulus like $e^{N\zeta}$ in one complex direction, and like a function of the scale $N^{-1/2}$ in the others. On a
suitable complex great sphere through this point $\int(\partial_u\varphi)^2$ has the size $N^{3-d/2}M^2$, but $(\int\partial_u\varphi)^2$, the term that comes from the choice of the largest section, only $N^{4-d}M^2$. If $V_\varphi$ is constant, this is a contradiction,
since $V_\varphi=O(M(1)^2)$ on the real sphere (for $d>6$ one also uses that $M$ grows fast when $N$ is large). So $N$ is bounded by a number that depends only on $d$. If $\rho_d$ is large in comparison with this number, then $\varphi$ is, up to its size, close to a spherical polynomial of bounded degree, and the theorem on polynomials in (iii), which
holds in every dimension, gives (a). For bodies one has $P_K-M_K=\frac12V_f+{}$an error of at most $C\delta^{-2}\sup|f|\int_{C_u}|\partial_uf|^2$, also in complex directions, if $f$ is holomorphic in a $\delta$-neighbourhood; here $\delta=1/N$. Constant $P_K$ makes the even part of $f$ quadratically
small. By convexity of $\log M$ the maximum $M(t)$ of $|f|$ at the radius in question is at most $\varepsilon e^{-cN}$, so all powers of $N$ are harmless, and $N$ stays bounded for every sequence of counterexamples that tends to the ball. A subsequence of the normalized functions
$f$ converges on $Q_\rho$ to an odd function with constant $V$. This gives (c), and (b) follows from (a) and (c). \hfill$\square$

There are two complete proofs by different methods. The second one was found by a reader who knew only the statements; it uses weighted norms on $Q_\rho$ and compactness, and for (a) a quadratic functional of functions of one complex variable.

\item[(viii)] \emph{Why the smooth case is different: waves of high frequency in the plane.} There are a bounded odd function $m$ on the unit circle and a real-analytic function $g$ on $\R^2$, not affine, such that $\nabla g$ is almost periodic with mean value $0$ and such that for every unit
vector $u$ the mean value of $(\partial_ug-m(u))^2$ over the line $\{y:\langle y,u\rangle=z\}$ exists and does not depend on $z$. If $m(u)=\langle p,u\rangle$ for a fixed vector $p$, there is no such $g$. This is the equation to which $V_\varphi=\mathrm{const}$ leads (by a heuristic
computation, $d=3$) for functions that look like $\varphi_0+\lambda^{-1}g(\lambda\,\cdot)$ near a point, $\lambda\to\infty$. This suggests that for smooth functions high frequencies cannot be excluded by an argument at small scales only, while in (vii) they are excluded by the equation itself.
This is not an example of a function on the sphere with constant $V_\varphi$. (These two statements on the plane were checked line by line by one reader only.)
\end{itemize}
```

### 6. Credits for Part B, end

Old:

```latex
the statements about convex bodies are new as far as we can tell (searches of 22 December 2026).
```

New:

```latex
the statements about convex bodies are new as far as we can tell (searches of 22 December 2026).
(vii) and (viii) are new as far as we can tell (searches of 29 December 2026). The method of (vii), the study of a holomorphic function near a point of maximum modulus outside an exceptional set of radii, is that of Wiman and Valiron, see \cite{Hay74};
the use of the maximum modulus in place of the power series is due to Macintyre \cite{Mac38}, and for functions in general plane domains to Bergweiler, Rippon and Stallard \cite{BRS08}.
```

### 7. What remains open: Lemma V

Old:

```latex
\noindent\emph{Still open:} the question itself, also near the ball, except for bodies with a symmetry group as in (v). For $SO(3)$-invariant bodies in $\R^5$, see (v), it is open far from the ball. The smallest missing step is
\emph{Lemma V}: if $\varphi\in C^\infty(S^2)$ is odd and $V_\varphi$ is constant, then $\varphi\in H_1$ (no solution up to degree 19 was found numerically). A quadratic functional
```

New:

```latex
\noindent\emph{Still open:} the question itself. Near the ball it is settled for bodies with a symmetry group as in (v), and for real-analytic bodies whose support functions are close to $1$ on the large complex neighbourhood $Q_{\rho_d}$ of the sphere, see (vii); it is open for bodies that are only smooth, and for real-analytic bodies whose
support functions extend only to a smaller complex neighbourhood. For $SO(3)$-invariant bodies in $\R^5$, see (v), it is open far from the ball. The smallest missing step is the equation of second order.

\smallskip\noindent\emph{Lemma V.} If $\varphi$ is an odd function on $S^{d-1}$, $d\ge3$, and $V_\varphi$ is constant, then $\varphi$ is linear. The state of this statement on 29~December 2026:
\begin{itemize}
\item \emph{Proved} for all functions that are holomorphic on $Q_{\rho_d}$, by (vii)(a), without any bound; this contains all spherical polynomials and all restrictions of entire functions on $\C^d$. It is also proved for zonal functions, because then $V_\varphi$ vanishes at the pole, and for the invariant functions in (v).
\item \emph{Open} for real-analytic functions that are holomorphic only on $Q_\rho$ with $\rho<\rho_d$. If it is true for all functions that are holomorphic on $Q_\rho$, then by (vii)(c) there is no counterexample for which $h_K-1$ is holomorphic and small on this $Q_\rho$.
\item \emph{Open} for $\varphi\in C^\infty(S^{d-1})$, already for $d=3$ (no solution up to degree 19 was found numerically). Here waves of high frequency are an additional difficulty, see (viii), and we do not know whether Lemma~V for smooth functions would settle the question for smooth
bodies near the ball.
\end{itemize}
A quadratic functional
```

### 8. Audit records

Old:

```latex
\texttt{targets/maximal-sections-cartan/AUDIT.md} (Part~B, (v), (vi); the complete proofs are in the same folder).\\
```

New:

```latex
\texttt{targets/maximal-sections-cartan/AUDIT.md} (Part~B, (v), (vi); the complete proofs are in the same folder), \texttt{targets/constant-maximal-sections-2/AUDIT.md} (Part~B, (vii), (viii); the complete proofs are in the same folder).\\
```

### 9. Papers

Old:

```latex
(\texttt{paper/constant-projections-maximal-sections/main.pdf}, 25~pp.; paper final, passed two independent paper audits).\par}
```

New:

```latex
(\texttt{paper/constant-projections-maximal-sections/main.pdf}, 25~pp.; paper final, passed two independent paper audits).\\
Paper on Part~B, (vii), (viii): Curated by Paata Ivanisvili, \emph{Real-analytic perturbations of the ball with constant maximal sections and constant projections}
(\texttt{paper/constant-maximal-sections-analytic/main.pdf}, 19~pp.; draft of 29~December 2026, paper audit pending). It contains complete proofs of (vii) and (viii).\par}
```

### 10. Bibliography, new entry [BRS08]

Old:

```latex
\bibitem[Car39]{Car39}
```

New:

```latex
\bibitem[BRS08]{BRS08} W.~Bergweiler, P.~J.~Rippon, G.~M.~Stallard, \emph{Dynamics of meromorphic functions with direct or logarithmic singularities}, Proc. London Math. Soc. (3) \textbf{97} (2008), no.~2, 368--400, DOI
10.1112/plms/pdn007; arXiv:0704.2712.
\bibitem[Car39]{Car39}
```

### 11. Bibliography, new entries [GRYZ12], [Hay74]

Old:

```latex
\bibitem[HC57]{HC57}
```

New:

```latex
\bibitem[GRYZ12]{GRYZ12} R.~J.~Gardner, D.~Ryabogin, V.~Yaskin, A.~Zvavitch, \emph{A problem of Klee on inner section functions of convex bodies}, J. Differential Geom. \textbf{91} (2012), no.~2, 261--279, DOI
10.4310/jdg/1344430824; arXiv:1101.3364.
\bibitem[Hay74]{Hay74} W.~K.~Hayman, \emph{The local growth of power series: a survey of the Wiman--Valiron method}, Canad. Math. Bull. \textbf{17} (1974), no.~3, 317--358, DOI 10.4153/CMB-1974-064-0.
\bibitem[HC57]{HC57}
```

### 12. Bibliography, new entry [Mac38]

Old:

```latex
\bibitem[MM96]{MM96}
```

New:

```latex
\bibitem[Mac38]{Mac38} A.~J.~Macintyre, \emph{Wiman's method and the `flat regions' of integral functions}, Quart. J. Math. Oxford Ser. \textbf{9} (1938), 81--88, DOI 10.1093/qmath/os-9.1.81.
\bibitem[MM96]{MM96}
```

## (f) Notes for older papers and sheets

New reference for the three papers:

```latex
\bibitem[RAP]{RAP}
Curated by Paata Ivanisvili, \emph{Real-analytic perturbations of the ball with constant maximal sections and constant projections}, companion paper, 2026.
```

1. **`paper/bonnesen-sections/main.tex`**, Section 9, first paragraph, after "Lemma~V itself is still open.":

```latex
\emph{Note added on 29 December 2026:} for every $d\ge3$ the statement of Lemma~V is true for all odd functions on $S^{d-1}$ that extend holomorphically to a certain fixed, large complex neighbourhood of the sphere, and there is no counterexample to Question~\ref{q:main} whose support function is close to $1$ on this neighbourhood \cite{RAP}. For smooth functions Lemma~V is still open.
```

2. **`paper/constant-projections-maximal-sections/main.tex`**, Section 1.4, after "for polynomials on $\bS^2$ this is impossible \cite[Theorem~C]{CS}.":

```latex
(Note added on 29 December 2026: it is also impossible, for every $d\ge3$, for functions that extend holomorphically to a certain fixed, large complex neighbourhood of the sphere \cite[Theorem~1.3]{RAP}.)
```

3. **`paper/ball-chords-brightness/main.tex`**, last section, after "Must a smooth odd function $\ph$ with constant $V_\ph$ be linear?":

```latex
(Note added on 29 December 2026: yes, if $\ph$ extends holomorphically to a certain fixed, large complex neighbourhood of the sphere \cite[Theorem~1.3]{RAP}; in general this is open.)
```

4. **Sheet N109**, list of open points, item (c), after "no body of revolution other than the ball has this property" (optional):

```latex
, and no body other than the ball whose support function is close to $1$ on a certain large complex neighbourhood of the sphere
```

Written 29 December 2026, 20:19 PT.
