Curated by Paata Ivanisvili

# Paper audit 1 — `paper/nodal-count-variance-lower`

"Lower bounds for the variance of the number of nodal components of Gaussian fields", draft 1, 20 pages.
Audited file: `main.tex`, md5 `d226b42da80ddc5e5eb450777a8ee399` (same value at the start, 22 December 2026, 03:33 PT, and at the end, 04:10 PT). `main.pdf` has the same text as a fresh compilation of this file.
This report was written before any other audit of the paper was opened.

## Verdict: ACCEPT WITH FIXES — 0 FATAL, 0 MAJOR, 15 MINOR

- **All proofs are complete and correct.** I read every proof line by line as if it were new, and Sections 3–7 a second time. No gap was found. This includes the parts that had not been checked twice before (listed in Section 2).
- **Corollary 5 answers Question 1 of Beliaev–McAuley–Muirhead 2025 as printed, for all d ≥ 2.** The printed corollary does not say d ≥ 2, but the source has no restriction on d and Theorem 4 needs it (fix F1). This is the most relevant of the minor issues. For d = 1 a short separate proof is in the optional diff.
- Quotations, citations and bibliographic data are correct. No earlier proof of the main results was found.
- The fixes concern scope, credit, hypotheses of quoted theorems and a few missing half-sentences. `code_audit1/fixes.diff` applies with `patch -p1`; the result compiles without warnings or overfull lines (21 pages).

## 1. Statement by statement

"Correct" means: statement correct as printed, hypotheses complete, proof complete and correct.

| Statement | Verdict | What I checked in particular |
|---|---|---|
| Theorem 1, spherical harmonics | correct | special case of Theorem 8 (B): ΔK_L = −K_L gives (i), the bound for Legendre polynomials gives (ii′) with γ = ½, Q_L = 4πL²/(2n+1) |
| Theorem 2, random plane wave | correct | Theorem 8 (P), Q_L ≤ CL |
| Theorem 3, regular ensembles | correct | Theorem 8 (A), (B); the three cases γ < 1, = 1, > 1; the examples after it (Kostlan's ensemble; sums of harmonics: γ = 1 exactly, Q_L = 4πL²/D_L, also confirmed numerically) |
| Theorem 4, non-singular spectral measure | correct | Section 4 |
| Corollary 5 | correct for d ≥ 2; **d ≥ 2 has to be added (F1)** | Section 3 below |
| Four-point example after Corollary 5 | correct | A₁ ≠ A₂ almost surely, all nodal components unbounded |
| Theorem 6 (a), (b), (c) | correct | Section 7 |
| Theorem 7 | correct, and clearly marked as conditional | Section 7 |
| Lemma 2.2, the count along a path | correct | Step 1: a component can change its status only at a tangency inside a facet, also for cubes, by the tangent cone. Step 2: splitting of simultaneous events. Step 3: \|Hx\| ≤ 5ω\|x\| + 5C\|t\|, which needs only C². Step 4: all four cases for balls, cubes, level and excursion sets. (ii), (iii): loops |
| Lemma 2.3 | correct | Sard's theorem for C¹ maps between dimensions k+q−m ≤ q |
| Lemma 2.4 | correct; half a sentence missing (F12) | dimension counts for (G1), (G2); the marks used later are not continuous |
| Lemma 2.5 | correct | \|σ_i\| ≤ (17/8)\|β_i\| < 3/10, (17/8)² < 5 |
| Proposition 3.2 | correct; F13, F14 are clarifications | the four claims (3.3), Steps 4–6, c₂ = φ(½)/144; no error of order α without the factor ε appears in (5c) |
| Proposition 3.3 | correct | probabilities 5c₅ − 4c₅ = c₅; order of the choices: λ, β₀, M₀ |
| Lemmas 4.1–4.4 | correct | C₃ and all constants of Proposition 3.2 are independent of α; R₀ may depend on α |
| Lemmas 5.1–5.3 | correct | errors 0.084 and 0.136 ≤ 1/5 in Lemma 5.2, \|ζ′\| ≤ 1/7; order of the choices r_*, η, c_*, δ_*; the pattern was also computed (Section 6) |
| Theorem 8, Remark 6.1, Lemmas 6.2–6.6 | correct | uniformity over the local limits by compactness; antipodal sign: Δ at −x is σ·sgn u̇(−x) = sgn u̇(x); αQ_L ≤ ε₀ |
| Lemmas 7.1–7.5 | correct; one clause missing in Lemma 7.5 (F15) | at most 2r zeros on a circle of radius r; ‖B‖²_HS ≤ 9R‖β‖²; tail (e/4)^\|j\| for \|j\| ≥ 2R; κ = CR⁻⁴ |

## 2. Parts that were not checked twice before

According to `STATUS.md` and the `AUDIT.md` of the target these are:

1. **One inequality for all cases (Propositions 3.2, 3.3):** proof complete and correct.
2. **C² instead of C³ sample paths in Theorem 4 (one author, one second reader so far):** proof complete and correct. C² is used in three places: finite fourth moment of the spectral measure (Fatou), Step 3 of Lemma 2.2 without third derivatives, and Lemma 2.3 through Sard's theorem for C¹ maps.
3. **Lemma 2.2 for all dimensions, domains and both kinds of sets at once:** proof complete and correct.
4. **Remark 6.1 (isotropic planar fields; not in the reports):** correct. Case (P) uses only (6.1), isotropy and E F² = 1.
5. **The shorter proof of inf ν = 0 in Theorem 6 (c):** complete and correct.

The paper claims nothing beyond the verified results of parts D–G except items 2 and 4, and both are proved.

## 3. The points of the task

**The abstract lower bound** (Section 3 in draft 1, not Section 4).
*Conditional laws.* None are needed whose existence could be in doubt. In Proposition 3.3 h is independent of W, so conditioning on h is Fubini's theorem, and Var N ≥ E Var(N | h). The conditional means in the Kac–Rice formulas are given by regression of Gaussian vectors, for every value of the condition. *Measurability* of N is used but not mentioned; it is easy, because N is locally constant on an open set of full measure (F13). *Direction of the count.* Var g(p) becomes larger, so g(p) exceeds θ_p ∈ [½, 1] more often; the critical value h(p) is slightly below ℓ, and when it rises through ℓ a component is born. So the mean increases by about ε Σ θ_pφ(θ_p)⟨Bv_p, v_p⟩ ≥ ε|J|φ(½)/18. *Uniform integrability* is not needed: the variance may be assumed finite, and by Lemma 2.5 the second law has a square integrable density, so all means are finite.

**Theorem 4.** It needs only the absolutely continuous part of the spectral measure. The set E need not have interior points; Lemma 4.1 uses only that a non-zero polynomial or analytic function vanishes on a null set. Atoms and a singular part are allowed. C² sample paths suffice (Section 2, item 2). No decay of the covariance is used.

**Theorem 1.** f_n is a Gaussian vector in the space of harmonics, of dimension 2n+1. After splitting off αg, the law of g is changed by the operator 1 + εB on this space; B has rank at most |J|, and |J| is of the order αL² = ε₀L²/(1+Q_L), that is ε₀(2n+1)/(4π). The remark in Section 1.5 (1) that the method cannot give more than the order n is justified: by the Cauchy–Schwarz inequality Σ_{p,q∈J} G(p,q)² ≥ |J|²/(2n+1), so the hypothesis Σω_p ≤ |J| of Proposition 3.2 forces |J| ≤ 2(2n+1).

**Theorem 3** holds for every regular and every symmetric regular ensemble, for every γ > 0, with Q_L in place of a decay exponent. The definition agrees with Nazarov–Sodin 2020, Section 2. For the harmonics they, too, need the version with antipodal symmetry.

**Theorems 6 and 7.** Order R³: the spectral density is changed by the relative amount R^(−1/2) at bounded distance of the laws, after the projection to |j| ≤ 3R + 1; ν changes by at least c R^(−1/2), the boundary error is at most 2R. No contradiction to the isotropic case: at a = 1 the first variation vanishes. The hypothesis of Theorem 7 is open and is called open in the abstract, in Section 1.2 and in Section 1.5.

**Corollary 5 and Question 1 as printed** (arXiv:2303.07823v2):

| Beliaev–McAuley–Muirhead 2025, Theorem 3 | Corollary 5 |
|---|---|
| f stationary centred Gaussian on ℝ^d; no restriction on d is stated | Theorem 4 needs d ≥ 2 → **F1**. (For level sets the source tacitly needs d ≥ 2 as well: its Lemma 2 allows changes of the count by at most 1, but on the line a maximum creates two points.) |
| Assumption 1 (1): C³ sample paths | used only as C² |
| Assumption 1 (2): ∂^αK → 0 for \|α\| ≤ 2 | not used; it follows from K ∈ L¹ and (1) |
| Assumption 1 (3): the spectral support contains an open set or a sphere | not used; it follows from K ∈ L¹, K ≠ 0 |
| K ∈ L¹ | used only to see that the spectral measure has a density |
| closed cube [−R/2, R/2]^d, components that do not meet the boundary | open cube: the same components |
| ⋆ ∈ {ES, LS}, every ℓ ∈ ℝ | the same |
| "Is the constant σ² ≥ 0 in Theorem 3 strictly positive in general?" | yes, for all d ≥ 2 |

The quotation is verbatim, also "although we expect it to be true in general". In version 1 of the preprint the same statements are Theorem 1.7 and Question 1.8 (F9).

**Known lower bounds:**

| Source | Result | Compared with this paper |
|---|---|---|
| Nazarov–Sodin 2020 | L^σ, σ > 0 not quantified, regular ensembles and spherical harmonics, level 0 | Theorems 1, 3: explicit; at least L^(2γ) for γ < 1 |
| Beliaev–McAuley–Muirhead 2020 (Electron. J. Probab. 25, no. 93) | no variance bound; shows for certain levels that the mean density of components has a non-zero derivative (Propositions 2.20–2.22) | not cited; F4 |
| Beliaev–McAuley–Muirhead 2022, Theorem 2.7 | plane, R² (more if the spectral density is singular at 0), density bounded below near 0, further condition, only levels with non-zero derivative | Theorem 4: all levels, all d ≥ 2, no condition at the origin, but only R² for singular densities |
| the same, Theorem 2.15 | plane wave, R³ at such levels ℓ ≠ 0 | Theorem 2 is for ℓ = 0; no overlap |
| the same, Conjecture 2.21, Question 2.23 (3), Question 2.26 | R² at every level; is the variance always at least of order R²?; order for the plane wave at level 0 | **Theorem 4 proves the first one for integrable covariances and answers the second one for spectral densities \|ξ\|^(−α) near 0 (in squares). The paper does not mention this; F3, F8** |
| Beliaev–McAuley–Muirhead 2024, Theorem 1.3; Hirsch–Lachièze-Rey 2026, Theorem 5 | σ² > 0 for q∗W under strong decay and ∫q ≠ 0 | for the number of components contained in Corollary 5 |

## 4. Issues

No FATAL issue. No MAJOR issue. In every item the old text occurs exactly once in `main.tex`.

### F1 (MINOR) — Corollary 5, abstract, Section 1.2
**Scope: d ≥ 2 is missing.** Theorem 3 of the source is stated for fields on ℝ^d without a restriction on d, and Theorem 4 needs d ≥ 2. So for d = 1 the printed proof of Corollary 5 does not apply. (The statement is true there; see Section 7, item 3.)

Old (1 of 3):
```
on fields with integrable covariance is always positive; this answers a question of these authors.
```
New:
```
on such fields with integrable covariance is always positive; this answers a question of these authors.
```

Old (2 of 3):
```
Let $F$ satisfy the assumptions of \cite[Theorem~3]{BMM25}. Then the constant
```
New:
```
Let $d\ge2$, and let $F$ satisfy the assumptions of \cite[Theorem~3]{BMM25}. Then the constant
```

Old (3 of 3):
```
So the answer to Question~1 of \cite{BMM25} is affirmative. It follows
```
New:
```
So the answer to Question~1 of \cite{BMM25} is affirmative in all dimensions $d\ge2$. It follows
```

### F2 (MINOR) — Section 1.1
The quoted theorem has the hypothesis of C³ sample paths. (Its other two hypotheses follow from this and K ∈ L¹.)

Old:
```
If the covariance is integrable, they prove that the variance is
```
New:
```
If the sample paths are $C^3$ and the covariance is integrable, they prove that the variance is
```

### F3 (MINOR) — Section 1.2, after Corollary 5
**Missing relation to published statements.** Theorem 4 proves a conjecture of [BMM22] when the covariance is integrable, and answers a question asked there. This belongs to the results of the paper.

Old:
```
It follows as well that the limit law in the central limit theorem of McAuley \cite[Theorem~2.3]{McA26} is not degenerate, for these two counts. Some condition
```
New:
```
It follows as well that the limit law in the central limit theorem of McAuley \cite[Theorem~2.3]{McA26} is not degenerate, for these two counts.

Theorem~\ref{t:ns} also bears on two statements in \cite[Section~2.2]{BMM22} about planar fields whose spectral measure has near the origin a density with a positive lower bound. First, it is conjectured that under further assumptions the variance in $RD$, where $D$ is a rectangle, is asymptotic to a positive constant times $R^2$ at every level \cite[Conjecture~2.21]{BMM22}; for squares and integrable covariances this follows from \cite[Theorem~3]{BMM25} and Corollary~\ref{c:pos}. Second, if the density is $|\xi|^{-\alpha}$ near the origin, $0<\alpha<2$, then the variance is expected to be of the order $R^{2+\alpha}$ at all levels with finitely many exceptions, and it is asked whether at the exceptional levels it is still at least of the order $R^2$ \cite[Conjecture~2.22 and Question~2.23(3)]{BMM22}. By Theorem~\ref{t:ns} this is so for squares.

Some condition
```

### F4 (MINOR) — Section 1.3, bibliography
For the plane wave at the level 0 the state of knowledge is not described: [BMM25] expect that the proof of [NS20] extends to the plane. The paper of 2020 that verifies the condition on the derivative should be cited.

Old (1 of 3):
```
For the nodal level of ensembles on the sphere only the bound of \cite{NS20} was known. For planar fields
```
New:
```
For the nodal level of ensembles on the sphere only the bound of \cite{NS20} was known. For the nodal set of planar stationary fields with polynomially decaying correlations, the random plane wave included, a bound $cR^\sigma$ with some $\sigma>0$ that is not quantified is expected to follow by the same proof \cite[Section~1.2.1]{BMM25}; we know of no other lower bound for the random plane wave at the level $0$. For planar fields
```

Old (2 of 3):
```
and at least the order $R^3$ for the random plane wave at levels $\ell\ne0$ \cite[Theorem~2.15]{BMM22}. In the situation
```
New:
```
and at least the order $R^3$ for the random plane wave at levels $\ell\ne0$ \cite[Theorem~2.15]{BMM22}. The condition on the derivative is verified for certain levels in \cite{BMM20}. In the situation
```

Old (3 of 3):
```
\bibitem{BMM22}
D.~Beliaev
```
New:
```
\bibitem{BMM20}
D.~Beliaev, M.~McAuley and S.~Muirhead, \emph{Smoothness and monotonicity of the excursion set density of planar Gaussian fields}, Electron. J. Probab. \textbf{25} (2020), Paper No.~93, 37~pp.; arXiv:1905.09759.

\bibitem{BMM22}
D.~Beliaev
```

### F5 (MINOR) — Section 1.3
Hypotheses of two quoted theorems: smoothness of q in [BMM24] (derivatives up to order 4 integrable and continuous, K ∈ C¹⁰); [HLR26] treats excursion sets only.

Old:
```
was known for convolutions $q*(\text{white noise})$ if $q$ and its derivatives up to the order $2$ decay faster than $|x|^{-9d}$ and $\int q>0$ \cite[Theorem~1.3]{BMM24}, and, for kernels that decay faster still and with $\int q\ne0$, at levels that satisfy a condition from percolation theory \cite[Theorem~5]{HLR26}.
```
New:
```
was known for convolutions $q*(\text{white noise})$ with a smooth kernel $q$ if $q$ and its derivatives up to the order $2$ are $O(|x|^{-\beta})$ with some $\beta>9d$ and $\int q>0$ \cite[Theorem~1.3]{BMM24}, and, for excursion sets and for smooth kernels that decay faster still and have $\int q\ne0$, at levels that satisfy a condition from percolation theory \cite[Theorem~5]{HLR26}.
```

### F6 (MINOR) — Section 1.3
Description of the method of [NS20]: for general regular ensembles the signs at *all* critical points with small value are used, also at local extrema ("blinking circles", Section 13.6 there). Only for spherical harmonics are they saddle points (Section 14.3.1 there).

Old:
```
by the signs of $f_L$ at those saddle points of $f'$ at which $|f'|$ is small, and that a saddle at which a nodal line returns to itself contributes an additive term. They work with few saddles, which are far from each other, so that the signs are almost independent, and they find such additive terms at a positive proportion of these saddles by a combinatorial argument for independent signs.
```
New:
```
by the signs of $f_L$ at those critical points of $f'$ at which $|f'|$ is small (for spherical harmonics all of them are saddle points), and that a local extremum and a saddle at which a nodal line returns to itself contribute additive terms. They work with few critical points, which are far from each other, so that the signs are almost independent, and they find additive terms at a positive proportion of the saddles by a combinatorial argument for independent signs.
```

### F7 (MINOR) — Section 1.4
B = D⁻¹CD⁻¹ has rank at most |J|; the vectors v_p need not be independent.

Old:
```
by a positive operator $B$ of rank $|J|$ and norm at most $1$.
```
New:
```
by a positive operator $B$ of rank at most $|J|$ and norm at most $1$.
```

### F8 (MINOR) — Section 1.5 (1)
The question was asked in print.

Old:
```
(1) The order of $\Var N(f_n)$ and of $\Var N(R;F)$ for the random plane wave. The number
```
New:
```
(1) The order of $\Var N(f_n)$ and of $\Var N(R;F)$ for the random plane wave; for the latter see also \cite[Question~2.26]{BMM22}. The number
```

### F9 (MINOR) — Section 1.1, bibliography
The numbers of theorems and questions in [BMM22] and [BMM25] depend on the version of the preprint (for instance Question 1 is Question 1.8 in version 1). The version has to be given.

Old (1 of 3):
```
We start from three questions in the literature.
```
New:
```
We start from three questions in the literature. (Statements in papers that are on arXiv are quoted with the numbers of the arXiv versions; in \cite{BMM22} and \cite{BMM25} they depend on the version, which is given in the bibliography.)
```

Old (2 of 3):
```
no.~1, 105--144; arXiv:1908.10708.
```
New:
```
no.~1, 105--144; arXiv:1908.10708v2.
```

Old (3 of 3):
```
no.~1, 713--745; arXiv:2303.07823.
```
New:
```
no.~1, 713--745; arXiv:2303.07823v2.
```

### F10 (MINOR) — Section 1.2, definition (i)
The class C^(3+ν,3+ν) is not explained.

Old:
```
\item[(i)] $K_L\in C^{3+\nu,3+\nu}$ with bounds that are uniform in $L$, for some $\nu>0$;
```
New:
```
\item[(i)] $K_L\in C^{3+\nu,3+\nu}$ with bounds that are uniform in $L$, for some $\nu>0$, i.e.\ in normal coordinates the derivatives of $K_L(x,y)$ of order at most $3$ in $x$ and at most $3$ in $y$ are bounded and H\"older continuous with the exponent $\nu$, uniformly in $L$;
```

### F11 (MINOR) — Conventions, Section 7
"It is said in each section on what they depend" is not true for Sections 5 and 7.

Old (1 of 2):
```
$C$ and $c$ denote positive constants that may change from line to line; it is said in each section on what they depend.
```
New:
```
$C$ and $c$ denote positive constants that may change from line to line. It is said in the text on what they depend; if nothing is said, they are absolute.
```

Old (2 of 2):
```
Let $\cA$ be the set of all positive $a\in C^\infty(\Sph^1)$ with $a(-\omega)=a(\omega)$.
```
New:
```
Let $\cA$ be the set of all positive $a\in C^\infty(\Sph^1)$ with $a(-\omega)=a(\omega)$. In the proofs $C$ and $c$ depend on the given functions $a$, $b$ and on the set $\mathcal B$ in Lemma~\ref{l:disc}, but not on $R$, $\tau$ and $\eps$.
```

### F12 (MINOR) — Lemma 2.4, proof
In [AW09, Theorem 6.4] the marks are bounded and continuous. Later sgn η and indicators are used. The extension is routine but should be said.

Old:
```
its hypothesis that there are almost surely no degenerate zeros is (G2).
```
New:
```
its hypothesis that there are almost surely no degenerate zeros is (G2). There the marks $\Phi$ are bounded and continuous. For compact $V$ both sides of \eqref{eq:KR}, as functions of $\Phi$, are finite measures; so the formula holds for bounded and for non-negative Borel functions as well, and then for all Borel sets $V$.
```

### F13 (MINOR) — Proposition 3.2, Step 2
Measurability of the count N, needed for Lemma 2.5, is not mentioned.

Old:
```
We have $N(f_0)=X(W)$ and $N(f_1)=X(W^{\eps B})$ with the same functional $X$.
```
New:
```
We have $N(f_0)=X(W)$ and $N(f_1)=X(W^{\eps B})$ with the same functional $X$. It is measurable: the functions $u\in C^2$ with $\nabla u\ne0$ on $\{u=\ell\}\cap\overline\X$ and $\nabla_Su\ne0$ on $\{u=\ell\}\cap S$ for every facet $S$ form an open set, on which $N$ is locally constant by \eqref{eq:jump}; and $f_0$, $f_1$ are almost surely in this set, because the path $(f_t)$ is almost surely generic (Step~3) and so has no events at the times $0$ and $1$.
```

### F14 (MINOR) — Proposition 3.2, Step 5
For simultaneous events the numbers Δ_e are not unique, so EΣ_p is not well defined as it stands. Only the lower bound displayed after (3.8) is used, and this is a well-defined random variable.

Old:
```
with $x\in D(p,r_1)\cup D(\iota p,r_1)$. We claim that
```
New:
```
with $x\in D(p,r_1)\cup D(\iota p,r_1)$. (If several events have the same time, the numbers $\Delta_e$ may depend on choices. We shall bound $\Sigma_p$ from below by a sum without this ambiguity, and in \eqref{eq:near} $\E\Sigma_p$ may be replaced by the mean of this sum.) We claim that
```

### F15 (MINOR) — Lemma 7.5, last line
Lemma 7.1 needs that 0 is almost surely a regular value of F′. This is true, but not said.

Old:
```
For $R\le R_0$ this holds by Lemma~\ref{l:FK}.
```
New:
```
For $R\le R_0$ this holds by Lemma~\ref{l:FK}. (Since $1+B\ge\frac78$ and $1+\beta\ge\frac78$, the vectors $(F'(x),\nabla F'(x))$ and $(F_{a'}(x),\nabla F_{a'}(x))$ are non-degenerate; so by Lemma~\ref{l:regular} $0$ is almost surely a regular value of $F'$ and of $F_{a'}$.)
```

## 5. Sources, credit, house style

**Citations.** I opened the preprints of [BMM22], [BMM24], [BMM25], [HLR26], [KW18], [McA26], [NS09], [NS16], [NS20] and the lecture notes [Sod16], and compared every quoted statement.

| Quoted | Result |
|---|---|
| [NS20], Section 1 (quotation), Section 2 (definition of regular), main theorem | verbatim; definition and theorem agree |
| [Sod16], Theorem 1 and Question 2 | three assumptions correct; quotation verbatim (two paragraphs joined) |
| [BMM25], Theorems 3 and 4, Question 1, Corollary 2 | correct with the numbers of version 2 (F2, F9); Theorem 4 applies to F_a: its covariance is O(\|x\|^(−1/2)), which gives R^(7/2) |
| [BMM22], Theorems 2.7 and 2.15, Sections 2.3 and 4 | correct with the numbers of version 2; the credit for the second law and for the count along a path is right |
| [BMM24], Theorem 1.3; [HLR26], Theorem 5 | correct up to F5 |
| [KW18], Theorem 1.3, Lemma 3.5, Proposition 1.1; [McA26], Theorem 2.3; [NS09], Remark 1.2; [NS16] | correct |
| [NS20], method | one inaccuracy (F6) |
| [Iva], Theorem 1.1 | agrees with the present draft of the companion paper (md5 `6b700d58831568fd246594c4b835825b`); synchronize at the end |
| [AT07], [AW09], [Sze75] | numbers and statements correct from memory; books not at hand |

Bibliographic data of all journal articles were compared with the publishers' records: correct. (The pages of [Sod16], a proceedings article, and the data of the books are correct from memory.)

**Earlier work.** Searches on 22 December 2026, 03:44–03:55 PT: arXiv lists, works citing the closest papers, web. No other lower bound at level 0 and no general proof of σ² > 0 was found. A talk of M. McAuley (March 2026) states a central limit theorem with σ² > 0 for the Bargmann–Fock field and remarks that the result applies to general fields with integrable covariance; the paper behind it (arXiv:2601.04002v2) refers to [BMM22], [BMM24] and [HLR26] for the positivity. The survey of D. Beliaev (Probab. Surv. 20 (2023), 897–937; arXiv:2207.13448) attributes the bound R^σ for planar stationary fields, the plane wave included, to [NS20]; in [NS20] it is proved on the sphere. An October 2026 preprint on the unbounded component (arXiv:2610.37240) does not treat component counts. "New here, as far as we know" is fair.

**House style.** Author line and `pdfauthor` are correct; the disclosure sentence occurs exactly once, in an unnumbered Acknowledgments subsection; there are no other product, company, model or assistant names and no e-mail addresses; the first lines of `STATUS.md` and of both files in `code/` are correct. No internal jargon. The compilation (three runs) gives no warnings and no overfull lines.

## 6. Numerical checks (evidence only; no proof depends on them)

- `code/density.py`: the output file contains the numbers of Section 1.5 (2). My run with another seed (40 samples) gives −0.0069 ± 0.0007 for ε = 0.5 and −0.0240 ± 0.0007 for ε = 0.9; the paper has −0.0071 and −0.0237.
- `code_audit1/checks.py`: the claims (3.3) for 3000 random operators, Lemma 2.5, the bound for Bessel functions in Lemma 7.5, Q_L for harmonics and for sums of harmonics. No deviation.
- `code_audit1/pattern_check.py`: the function 𝗐 of Lemma 5.3 was computed. When the value at the saddle rises through 0, the count changes by +1 (from 1 to 2), for −𝗐 by −1, and by +1 for all of 200 random perturbations. This confirms the direction in Lemma 2.2 (ii), (iii).
- `code_audit1/dim_one.py`: the two formulas of the optional Remark on d = 1.

## 7. Optional additions (`code_audit1/optional.diff`, to be applied after `fixes.diff`)

These are stronger statements. They need a second check before they are used.

1. **Ellipsoids and parallelepipeds in Theorem 4.** For an invertible linear map T the field x ↦ F(Tx) has C² sample paths, and its spectral measure, the image under the transpose of T, is not singular. Its components in RD are mapped by T to those of F in T(RD). So Theorem 4 holds for T(D). Then the comparison with Beliaev–McAuley–Muirhead 2022 (F3) holds for rectangles, as in their statements.
2. **Squares in Theorem 2 and Remark 6.1.** Sections 2 and 3 include squares. In the definition of J one needs D(p, 10/s₀) ⊂ 𝕏 instead of |p| < L − 10/s₀; Lemmas 6.5 and 6.6 are unchanged.
3. **Dimension one in Corollary 5.** Let K(0) = 1, τ = −K″(0), and let N be the number of points of {F = ℓ} in an interval of length R; the count for excursion sets is N/2 up to an error of at most 1. Put Z = ∫((ℓ²−1)H₂(F) + H₂(τ^(−1/2)F′))dx. Kac–Rice and regression give E NZ = φ(ℓ)(2τ/π)^(1/2) I_R and E Z² = 2I_R with I_R = ∬((ℓ²−1)²K² + 2(ℓ²−1)K′²/τ + K″²/τ²). So Var N ≥ (τ/π)φ(ℓ)² I_R, and I_R/R → 2π∫ρ²(ℓ²−1+ξ²/τ)²dξ > 0. The complete text is in the diff. The number of crossings on the line is a classical subject; look for a reference before this is printed.

## 8. Files

| File | md5 |
|---|---|
| `code_audit1/fixes.diff` | `40e55237cecfb1cb1c0a7bab79f77997` |
| `code_audit1/optional.diff` | `0e5b20bf7ca37a9ec31f91c79e0eb9f8` |
| `code_audit1/checks.py`, `checks.txt` | `9ee4812ef5d751b8e9d33d1c3c1a3168`, `b0373224682d1f0568d72e5a138c3ea9` |
| `code_audit1/pattern_check.py`, `pattern_check.txt` | `f92988685ab6ef8444f6d5a73996300d`, `623d3d6e014b53727df1bf90be2e040b` |
| `code_audit1/dim_one.py`, `dim_one.txt` | `09d9c8f625185205a5937d3e18f80df5`, `9303b4e11e41b591f2f09cb4f3baa547` |
| `code_audit1/density_seed777.txt` | `9dc7b4c047a1ade063e2d454cfd71120` |

`main.tex` was not changed.
