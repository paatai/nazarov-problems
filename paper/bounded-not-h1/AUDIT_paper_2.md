Curated by Paata Ivanisvili

# AUDIT_paper_2: paper/bounded-not-h1 (N180)

Paper: "Bounded solutions of a degenerate evolution equation outside the H^1 stable manifold", main.tex, main.pdf (15 pages), STATUS.md.
Audit: 21 December 2026, 22:27 to 23:20 PT. The report of the other auditor was not opened.
md5 of main.tex at the start and at the end: f548eafaf37e4c92fe45e9a8d1295595 (no change).

## Verdict: ACCEPT WITH FIXES (FATAL 0, MAJOR 0, MINOR 10)

Every numbered statement and every remark is correct as printed, and every proof is complete. I re-derived all of them; nothing had to be repaired.
The ten issues concern credit, references and wording. The most important one is M1: the linear case of (1.1) is a classical subject
(abstract kinetic equations) that the paper does not mention.
All replacements are in code_audit2/fixes.diff (26 replacements, each old text occurs once). Tested on a copy: `patch -p1` applies, three
runs of pdflatex give no warning, no overfull or underfull box, 16 pages, all 30 references are cited.

Outside the audit proper, I found an answer to the third open question of Section 10: s_0 = 1/2 is allowed if the negative spectrum of A does
not accumulate at 0, and in general not if the spectrum accumulates at 0 from both sides (Section 6 and code_audit2/addendum_s0.md). It
has had one check only and is not in fixes.diff.

## 1. Issues (all MINOR; exact texts in Section 8)

| No. | Place | Issue | Fix |
|---|---|---|---|
| M1 | 1.6 "Linear equation"; 8.2 | For G(x) = Lx equation (1.1) is the abstract kinetic equation (Ax)' = -(1-L)x, and prescribing x_+(0) is the half-space problem with partial-range data. This theory (Beals 1979; Greenberg, van der Mee, Protopopescu 1987) covers A with spectrum on both sides of 0. The difference between data with A_+^{1/2}h in H_+ (as in Lemma 8.1) and data h in H_+ itself, which is the subject of Section 1.4, is discussed there for linear equations. The paper cites none of it. | M1a-c, 2 references |
| M2 | 1.6 "The Boltzmann equation" | For Liu and Yu the reader is only sent to "remarks". In fact Zumbrun (KRM 10 (2017), 1255-1257) disputes a resolvent estimate of that paper and concludes that its invariant manifolds are not established; Liu and Yu answered (KRM 11 (2018), 215-217). Both should be cited, in neutral words. | M2, 2 references |
| M3 | 1.6 "Definite operators" | "The stable manifold theorems for ill-posed equations that we know ... assume that the nonlinearity is of lower order." The case of equal order has been treated on the whole line with maximal regularity: Mielke 1988, Arendt-Duelli 2006 (already in the list), Pogan-Zumbrun 2018, who point out this relation themselves (Section 1.3 there). The 2018 paper of Pogan and Zumbrun is not cited at all. | M3, 2 references |
| M4 | 1.6 "The fixed-point argument" | The parameter kappa(x), and the fact that kappa(x) in Ran(A_+^{1/2}) is necessary for x in H^1, are in Pogan-Zumbrun 2019, Section 1.4, (1.12) and the text after it. The paper gives no credit for this. | M4 |
| M5 | 1.6 "Linear equation", "Definite operators" | Trace spaces and critical spaces: for injective A >= 0, Lemma 3.3 (one direction) is Di Blasio 1984, Theorem 30, with the same condition x(0)-f(0) in K_s. For G = B(x,x), A >= 0, H is the critical space in the limiting case beta = 1 of Prüss-Simonett-Wilke. Both should be said. Lunardi: the right places are 9.1.1 (stability) and 9.1.2 (saddle point). | M5a-c, 1 reference |
| M6 | Remark 8.3 | Recommended addition (c): Steps 2 to 5 of Section 8.4 work without change for the linear equation (Ax)' = -x+Lx with \|\|L\|\| as small as we like. So the obstruction of Theorem 4(b) is a linear effect, and the "regularity conditions" in abstract kinetic theory are not superfluous. | M6 |
| M7 | 1.6 "Special nonlinearities" | Two claims about the manifold of the 2019 paper on reverse norms (all small kappa occur; it contains solutions outside H^1) are given without a reason. One sentence suffices. | M7 |
| M8 | 1.6 "The Boltzmann equation" | H^s regularity in space, s < 1, for the linearized stationary equation is due to I-K. Chen, Chuang, Hsia, Su (J. Stat. Phys. 189 (2022)); the text credits only the later preprint. | M8, 1 reference |
| M9 | Abstract; 1.1 | "The steady Boltzmann equation has this form": only after reduction near an equilibrium (with nonzero characteristic speeds), and for hard spheres. | M9a, b |
| M10 | 1.2; 1.3; 1.4; 3.1 | Small points: 1/(2\|\|B\|\|) for B = 0; "graph norm" of which operator; Theorem 4(b) applies to the reduced Boltzmann equation, not to the original one (Lemma 9.1 for A and -A); reason why the value at t = 0 of f(.,omega) is f(0)(omega) for almost every omega. | M10a-d |

## 2. Proofs: what was re-derived

| Statement | Result |
|---|---|
| Weak solutions, measurability, traces | The definition is used consistently. G∘x is measurable (G is Lipschitz on the range, or by the equation). Traces: X_s has continuous representatives for s > 1/2; for bounded solutions only the weak limit of x_+ is used (8.1), and A_+^{1/2}x_+ converges in norm (8.2). All limits are taken outside null sets where this is needed. Correct. |
| Lemma 2.1 | Correct, also if the left side is a priori infinite. The constant before the last estimate is the sharp one of Frank-Seiringer (their (1.4) with N = 1, p = 2). |
| (2.1)-(2.3) | Correct. |
| Lemma 3.1 | (i)-(iv) correct. (iii) needs no integrability of k. In (iv) the factor 2 is right because 2s-1 < 1. |
| Lemmas 3.2, 3.3 | Correct. (Sf)° = k_a * f° for a > 0; for a < 0 the factor c_s is needed because S f(0) differs from f(0). |
| Lemma 4.1 | All four parts and all constants correct, in particular ((1+g)/(2(1-g)))^2 N^2/t in (ii) and (1+g)^2/(2(1-g)eps) N^2 in (iv), g = gamma. |
| Lemma 5.1 | Correct. C^2 is what is needed: the increment of DG(x_j)-DG(x) is split so that only boundedness and pointwise continuity of D^2G are used. The remainder is uniform in theta in [0,1] by the sequence argument. |
| 6.1, order of the constants | s, then l, then mu; the norm of SL is < 1. For A >= 0 or L = 0 no restriction on s. Correct. |
| Theorem 3 (a), (b), (c), first statement | Correct. (b) does not need smallness in K_1. 6.3: the orthogonal extension commutes with L because L* also maps Z into Z. The submanifold is complemented, X_s being a Hilbert space. |
| Theorem 1 | Correct for every c < (1-\|\|DG(0)\|\|)/\|\|A\|\|: gamma is chosen first, then r(gamma), then beta. |
| Theorem 2, Corollary 1.1 | Correct, with the printed constants. |
| Proposition 1.2 | Correct: 2\|\|B\|\| sup\|x\| <= (1+C delta)(R^2+C delta^2)^{1/2}, and the integral of \|x_n'\|^2 over (0,2^-n) is >= c for all large n. |
| Lemma 8.1, uniqueness, Remark 8.2 | Correct. |
| Theorem 4(a) | First case: correct. Second case: the four kernel estimates, log 2 + 2 < e, (3+alpha/eps)gamma <= 1/2, the approximation by A_n and the a priori bound N < oo are correct. |
| Theorem 4(b), Remark 8.3 | Correct, also on (0,T) and for bounded solutions of any size. (8.8): q >= 2/3 for k < n; 4*16^{-(2j-1)} <= 2^{-j} for j >= 1. Step 4: the bracket is >= (log n)/4 exactly from n = 16 on. |
| Lemma 9.1, Corollary 1.3 | Correct; (H1)-(H5) are quoted correctly from version 2 of the preprint. |

## 3. Is the main observation already known?

The observation: H^s, 1/2 < s < 1, is still inside L^infinity, invariant under (A d/dt+1)^{-1} and under B, and does not force kappa into Ran(A_+^{1/2}).

- *A >= 0, linear:* known. x is in H^s(0,T;H) if x(0)-f(0) in K_s, a real interpolation space (Di Blasio 1984, Theorem 30; Di Blasio, Adv. Differential Equations 6 (2001), Theorem 7.1, also for weak solutions).
- *A >= 0, B(x,x):* known in a stronger form. All small data in H are allowed (Da Prato-Lunardi 1988; Lunardi, Section 9.1). In terms of critical spaces, a bilinear term of order beta < 1 has the critical space of index 2 beta - 1; the present equation is the excluded limit beta = 1 with critical space H, and K_s is subcritical.
- *A indefinite, linear:* solvability for data in the completion of H_+ under |A_+^{1/2}.| is due to Beals; for data in H_+ one needs conditions on L.
- *A indefinite, nonlinear:* H^1 (Pogan-Zumbrun 2019, who write "any s >= 1"), weighted H^1 on the line (Pogan-Zumbrun 2018), maximal regularity for center manifolds (Mielke).

I found no version with 1/2 < s < 1 for indefinite A, and no statement about solutions outside H^1. OpenAlex lists no work citing Nazarov-Zumbrun and ten citing Pogan-Zumbrun 2019; none of them treats the question.
So the claims in "What is new" can stay as they are. The method is standard, and with M1, M3, M4, M5 the paper says so clearly.

## 4. Sources opened

Nazarov-Zumbrun (preprint, complete; numbering and the quoted paragraph also compared with the accepted version); Pogan-Zumbrun 2019 stable manifolds (v2, Sections 1-5) and reverse norms (complete); Pogan-Zumbrun 2018 (introduction, function spaces); Zumbrun 2017 (complete) and the reply of Liu-Yu 2018 (complete); Zumbrun's survey of 2018 (in part); Frank-Seiringer (Theorem 1.1); H. Chen (Theorems 1, 3); Kawagoe (v3, Theorem 1.1); Chen-Hsia-Kawagoe-Su (Lemma 1.10); Chen-Chuang-Hsia-Su (Theorem 1.8); Shatah-Zeng (introduction, Theorem 2.1); Bernhoff-Golse (Section 2, in part); Métivier-Zumbrun (Proposition 3.1, Section 4: the bounded bilinear form for hard spheres is there); Di Blasio 1984 (Theorem 30, poor scan) and 2001 (Theorem 7.1); Prüss-Simonett-Wilke (Section 2.1); Arendt-Duelli and ElBialy (introductions); Karabash 2009 and two dissertations on abstract kinetic equations (1985, 1986).
Known only from abstracts or tables of contents: Lunardi's book (Sections 9.1.1 and 9.1.2 exist with these titles), Petzeltová-Staffans ("fully nonlinear", Hilbert space: confirmed by the abstract), Mielke 1987 and 1988, the monograph of Greenberg, van der Mee and Protopopescu, Beals 1979 (as described by Karabash and by Hangelbroek).
Bibliographic data of all entries, old and new, agree with Crossref or, for the preprints, with arXiv (exceptions: Golse 2008 and the last page of Nazarov-Zumbrun are not in Crossref; not checked again).

## 5. Tests on explicit diagonal examples (evidence only; code_audit2/, output in outputs.txt)

- check_spaces.py (Lemmas 2.1, 3.1, 3.2 with closed formulas for exponential sums): 4000 random cases, all quotients left/right <= 1. H_s and the sharp constant approach each other as s -> 1 (0.0040160 and 0.0040089 at s = 0.999).
- check_manifold.py (Theorems 1-3, Lemma 4.1): A = diag(2^-k;-2^-n), N = 5 to 40 scales of each sign, B = linear functional times a Hilbert matrix that couples everything, with and without a linear part. For kappa = beta * sum a_k^{1/2} e_k: sup|x| and [x]_{3/4} do not depend on N, ||x'|| grows like N^{1/2} and stays between the two bounds of (6.2) (for example 0.2237 in [0.1959, 0.2604] for N = 40), decay at the rate (1-gamma)/||A||. The bounds of Theorem 2 hold with room.
- check_large_and_traces.py: Proposition 1.2 with 2||B||sup|x| <= 1.598, 1.134, 1.014 for R = 1.5, 1.1, 1.01, and int_0^{2^-n}|x_n'|^2 tending to a positive constant as n grows; the example of Theorem 4(b): 8 n^{1/2} c_n >= 10 for n >= 16, sum c_n^2 = 4.6, 11.7, 16.6, 18.9 for N = 10, 100, 1000, 4000; (8.8) without exception for spread spectral measures; Theorem 4(a), second case, with data in the borderline class for up to 80 scales: sup|x| <= 2|h|.
- check_linear_obstruction.py: the same for M6.

## 6. Addendum: the number s_0 (third open question of Section 10)

Complete proofs in code_audit2/addendum_s0.md; one check only.

- **A.** If sigma(A) ∩ (-eps,0) = ∅ for some eps > 0, one can take s_0 = 1/2 in Theorem 3 for every G. Reason: on {a < 0} the operator S gains one derivative, so 1-SL is bijective on X_s because it is on X_1 and because the part with a >= 0 is a contraction.
- **B.** Let A = diag(1;2^-k;-2^-n). For every m in (0,1) there are a self-adjoint L with ||L|| = m and s_1 > 1/2 such that for G(x) = Lx and 1/2 < s <= s_1 some x != 0 in X_s solves (1.1) with kappa(x) = 0. So (a) and (b) of Theorem 3 fail for these s; the first statement of the theorem does not. Reason: for well separated scales kappa is an upper triangular Toeplitz operator whose symbol cos((2V/pi) artanh z), V = artanh m, has the zero r_0 = tanh(pi^2/(4V)) in the disc.
- Numerical test (check_s0.py, exact solutions in high precision, m = 0.99): the smallest value of |kappa|/[x]_s decreases per scale by the factor 0.7728 (predicted 0.7702) and 0.8336 (predicted 0.8314) for ratio R = 100 of the scales, and does not decrease to 0 above the threshold.
  If the same negative spectral values are moved into [-1,-1/2] (check_s0_onesided.py), the smallest value stays near 0.38 for N = 6, 12, 18, 24 already at s = 0.51; in the two-sided case it is 0.044, 0.011, 0.0031, 0.00087 there, and at s = 0.7 it stabilizes near 0.05.

If B is confirmed, the restriction s > s_0 in Theorem 3 is not an artefact of the method. Before the authors use A or B, both need a second check. The present text of Section 10 ("We do not know") is fine as it stands.

## 7. Paper against the sheet; writing; house rules

- The paper goes beyond the sheet in these points, all with complete proofs in the paper: the rate c < (1-||DG(0)||)/||A||, s_0 = 1/2 for A >= 0, the two-sided bound (6.2), the explicit constants in Theorem 2, uniqueness for a given trace, Remarks 8.2 and 8.3. STATUS.md lists them.
- Abstract and introduction claim nothing beyond the theorems (except the wording M9).
- Clear, short, no undefined symbols, no unused parts. Author line, Acknowledgments sentence (once), PDF metadata: as required. No other tools, companies or addresses.
- The current main.tex compiles without warnings (15 pages). The paper does not depend on any computation.

## 8. Exact replacement texts (the same as in fixes.diff and make_fixes.py)

Every old text occurs exactly once in main.tex. Line numbers refer to main.tex.

**M1a** (line 163)

old:

```latex
\emph{Linear equation.} For $\cG=0$ the bounded solutions
```

new:

```latex
\emph{Linear equations.} For $\cG=0$ the bounded solutions
```

**M1b** (line 163)

old:

```latex
and the point of Theorem~\ref{thm:exist} is that it holds for every $\cG$. The boundedness of
```

new:

```latex
and the point of Theorem~\ref{thm:exist} is that it holds for every $\cG$. If $\cG(x)=Lx$ is linear, then \eqref{eq:main} is an abstract kinetic equation $(Ax)'=-(1-L)x$, and a solution with prescribed $x_+(0)$ is a solution of a half-space problem with partial-range data. The theory of these problems includes operators $A$ whose spectrum accumulates at $0$ from both sides; see Beals \cite{Be} and the monograph of Greenberg, van der Mee and Protopopescu \cite{GMP}. Usually one works in the completion of $\HH$ in the norm $||A|^{1/2}\,\cdot\,|$, as in Lemma~\ref{lem:L2} below, or one assumes that $L$ is compact and satisfies a regularity condition with respect to $A$; compare Remark~\ref{rem:example}(c). The boundedness of
```

**M1c** (line 494)

old:

```latex
For linear equations such data are used in \cite[Proposition~3.10]{NZ}.
```

new:

```latex
For linear equations such data are used in \cite{Be} and in \cite[Proposition~3.10]{NZ}.
```

**M2** (line 171)

old:

```latex
Liu and Yu \cite{LY} study invariant manifolds for hard spheres in a weighted supremum norm in position and velocity; compare the remarks in \cite[Section 1.4.1]{PZ1} and \cite[Section 4]{PZ3}.
```

new:

```latex
Liu and Yu \cite{LY} study invariant manifolds for hard spheres in a weighted supremum norm in position and velocity. Zumbrun \cite{Zu} disputes a resolvent estimate that is used there; see also the reply \cite{LY2} of Liu and Yu, and \cite[Section~4]{PZ3}.
```

**M3** (line 169)

old:

```latex
In $x'=-A^{-1}x+A^{-1}\cG(x)$ both parts have the same order. An unrefereed preprint
```

new:

```latex
In $x'=-A^{-1}x+A^{-1}\cG(x)$ both parts have the same order. On the whole line such problems have been treated with maximal regularity: Mielke \cite{Mi2} constructs center manifolds for quasilinear elliptic equations in cylindrical domains, Arendt and Duelli \cite{AD} solve quasilinear parabolic and elliptic equations on the line, and Pogan and Zumbrun \cite{PZ2} construct center manifolds for \eqref{eq:Q} in weighted $H^1$ spaces. An unrefereed preprint
```

**M4** (line 165)

old:

```latex
Our starting point is that the argument also works for $\frac12<s<1$, and that
```

new:

```latex
The parameter $\kappa(x)$ is taken from \cite{PZ1} as well: it is used there instead of $x_+(0)$, because $\kappa(x)\in\Ran(A_+^{1/2})$ is necessary for $x\in H^1(0,\infty)$ \cite[Section~1.4]{PZ1}. Our starting point is that the argument also works for $\frac12<s<1$, and that
```

**M5a** (line 163)

old:

```latex
For $A\ge0$, fractional Sobolev regularity in time for data in interpolation spaces such as $\cK_s$ is classical; see Di Blasio \cite{DB}.
```

new:

```latex
For injective $A\ge0$ and $\frac12<s<1$ it is classical that the solution of $(Ax)'=-x+f$ with $f\in H^s(0,T;\HH)$ belongs to $H^s(0,T;\HH)$ if $x(0)-f(0)\in\cK_s$; see Di Blasio \cite[Theorem~30]{DB}. So the spaces $\cK_s$ are the usual trace spaces, and Lemma~\ref{lem:equiv} is a version of this fact for indefinite $A$.
```

**M5b** (line 169)

old:

```latex
see Da Prato and Lunardi \cite{DPL} and Lunardi \cite[Section~9.1]{Lu}. The same reduction applies
```

new:

```latex
see Da Prato and Lunardi \cite{DPL} and Lunardi \cite[Section~9.1.1]{Lu}. For $\cG(x)=B(x,x)$ this is a limiting case in the theory of critical spaces of Pr\"uss, Simonett and Wilke \cite{PSW}, who consider $u'+Su=F(u,u)$ with a bounded bilinear map $F$ from the domain of $S^\beta$ to the ground space and $\beta<1$. Here $S=A^{-1}$, the ground space has the norm $|A\,\cdot\,|$, and $\beta=1$. As $\beta\to1$ the critical space of initial data becomes $\HH$; the spaces $\cK_s$ with $s>\frac12$ are subcritical. The same reduction applies
```

**M5c** (line 169)

old:

```latex
it is a statement on the stable manifold of a saddle point. See also
```

new:

```latex
it is a statement on the stable manifold of a saddle point, see \cite[Section~9.1.2]{Lu}. See also
```

**M6** (line 610)

old:

```latex
The proof uses the well-known fact that this triangular truncation of a bounded matrix is not bounded on $\ell^2$.
```

new:

```latex
The proof uses the well-known fact that this triangular truncation of a bounded matrix is not bounded on $\ell^2$.

(c) The obstruction is present already for linear equations. Let $\eps\ne0$ and $\cG(x)=Lx$ with $Lx=\eps\sum_{n\ge1}\sum_{k\ge1,\,k\ne n}\frac{\ip x{e_k}}{n-k}\,f_n$, so that $\|L\|\le\pi|\eps|$. The same proof, with $E_0$ replaced by $1$ and $\delta^2$ by $\eps\delta$, shows that for $\delta\ne0$ the vector $\delta\sum_{k\ge1}\eta_ke_k$ is not the trace of a bounded solution on any interval $(0,T)$. So, if the spectrum of $A$ accumulates at $0$ from both sides, the half-space problem for $(Ax)'=-(1-L)x$ is in general not solvable in $\HH$ for all data in $\HH_+$, no matter how small $\|L\|$ is.
```

**M7** (line 167)

old:

```latex
On this manifold $\kappa(x)$ takes all values in a neighbourhood of $0$ in $\HH_+$. So the manifold
```

new:

```latex
On this manifold $\kappa(x)$ is a $C^1$ function of $h=x_+(0)$ whose derivative at $h=0$ is the identity, so it takes all values in a neighbourhood of $0$ in $\HH_+$; and $\kappa(x)\in\Ran(A_+^{1/2})$ if $x\in H^1(0,\infty)$. So the manifold
```

**M8** (line 171)

old:

```latex
For the stationary equation in bounded convex domains, $f$ has $s$ derivatives in $L^2$ with respect to the space variable for all $s<1$, also in the weakly nonlinear case and for sufficiently regular boundary data, by an unrefereed preprint of Kawagoe \cite{Ka}; for the linearized equation $H^1$ regularity can fail
```

new:

```latex
For the stationary linearized equation in a bounded convex domain whose boundary has positive Gaussian curvature, and for sufficiently regular boundary data, $f$ has $s$ derivatives in $L^2$ with respect to the space variable for all $s<1$, by I-K.~Chen, Chuang, Hsia and Su \cite{CCHS}. An unrefereed preprint of Kawagoe \cite{Ka} removes the curvature condition and includes the weakly nonlinear equation. For the linearized equation $H^1$ regularity can fail
```

**M9a** (line 44)

old:

```latex
The steady Boltzmann equation has this form with $\cG(x)=B(x,x)$, where $B$ is bounded and bilinear.
```

new:

```latex
The steady Boltzmann equation with hard spheres can be reduced to this form near an equilibrium, with $\cG(x)=B(x,x)$ and a bounded bilinear map $B$.
```

**M9b** (line 66)

old:

```latex
The steady Boltzmann equation with hard spheres can be written in this form \cite{MZ,PZ1}.
```

new:

```latex
The steady Boltzmann equation with hard spheres can be reduced to this form near an equilibrium \cite{MZ,PZ1}; see Sections~\ref{ss:boltz} and~\ref{s:boltz}.
```

**M10a** (line 73)

old:

```latex
for the smallest number $b$ such that $|B(u,v)|\le b|u||v|$ for all $u,v$.
```

new:

```latex
for the smallest number $b$ such that $|B(u,v)|\le b|u||v|$ for all $u,v$; if $B=0$, then $1/(2\|B\|)$ means $\infty$.
```

**M10b** (line 111)

old:

```latex
let $\cK_s=\Ran(A_+^{s-1/2})\subset\HH_+$, with the graph norm. These are Hilbert spaces
```

new:

```latex
let $\cK_s=\Ran(A_+^{s-1/2})\subset\HH_+$, with the graph norm of the inverse operator $A_+^{1/2-s}$. These are Hilbert spaces
```

**M10c** (line 240)

old:

```latex
and its value at $0$ is $f(0)(\omega)$. So we can argue
```

new:

```latex
and its value at $0$ is $f(0)(\omega)$, because both numbers are limits of the averages $\ell^{-1}\int_0^\ell f(t,\omega)\,dt$ along a sequence $\ell\to0$. So we can argue
```

**M10d** (line 144)

old:

```latex
For the steady Boltzmann equation $\sigma(A)=[-1,1]$. So by Theorem~\ref{thm:data}(b) the boundedness of the collision operator alone does not give a full stable manifold for this equation.
```

new:

```latex
For the steady Boltzmann equation $\sigma(A)=[-1,1]$, and by Lemma~\ref{lem:cong}, applied to $A$ and to $-A$, the spectrum of the operator in the reduced equation of Section~\ref{s:boltz} accumulates at $0$ from both sides as well. So by Theorem~\ref{thm:data}(b) the boundedness of the bilinear map in the reduced equation alone does not give a full stable manifold.
```

**bib Be** (line 673)

old:

```latex
\bibitem{BG}
```

new:

```latex
\bibitem{Be}
R.~Beals, \emph{An abstract treatment of some forward-backward problems of transport and scattering}, J. Funct. Anal. \textbf{34} (1979), no.~1, 1--20.

\bibitem{BG}
```

**bib CCHS** (line 676)

old:

```latex
\bibitem{CHKS}
```

new:

```latex
\bibitem{CCHS}
I-K.~Chen, P.-H.~Chuang, C.-H.~Hsia and J.-K.~Su, \emph{A revisit of the velocity averaging lemma: on the regularity of stationary Boltzmann equation in a bounded convex domain}, J. Stat. Phys. \textbf{189} (2022), no.~2, Paper No.~17; arXiv:2011.00180.

\bibitem{CHKS}
```

**bib GMP** (line 700)

old:

```latex
\bibitem{Iv}
```

new:

```latex
\bibitem{GMP}
W.~Greenberg, C.~van~der~Mee and V.~Protopopescu, \emph{Boundary Value Problems in Abstract Kinetic Theory}, Operator Theory: Advances and Applications \textbf{23}, Birkh\"auser, Basel, 1987.

\bibitem{Iv}
```

**bib LY2** (line 709)

old:

```latex
\bibitem{Lu}
```

new:

```latex
\bibitem{LY2}
T.-P.~Liu and S.-H.~Yu, \emph{Letter to the editors in chief}, Kinet. Relat. Models \textbf{11} (2018), no.~1, 215--217.

\bibitem{Lu}
```

**bib Mi2** (line 718)

old:

```latex
\bibitem{NZ}
```

new:

```latex
\bibitem{Mi2}
A.~Mielke, \emph{Reduction of quasilinear elliptic equations in cylindrical domains with applications}, Math. Methods Appl. Sci. \textbf{10} (1988), no.~1, 51--66.

\bibitem{NZ}
```

**bib PZ2** (line 727)

old:

```latex
\bibitem{PZ3}
```

new:

```latex
\bibitem{PZ2}
A.~Pogan and K.~Zumbrun, \emph{Center manifolds for a class of degenerate evolution equations and existence of small-amplitude kinetic shocks}, J. Differential Equations \textbf{264} (2018), no.~11, 6752--6808; arXiv:1612.05676.

\bibitem{PZ3}
```

**bib PSW** (line 730)

old:

```latex
\bibitem{SZ}
```

new:

```latex
\bibitem{PSW}
J.~Pr\"uss, G.~Simonett and M.~Wilke, \emph{Critical spaces for quasilinear parabolic evolution equations and applications}, J. Differential Equations \textbf{264} (2018), no.~3, 2028--2074; arXiv:1708.08550.

\bibitem{SZ}
```

**bib Zu** (line 734)

old:

```latex
no.~3, 373--393.

\end{thebibliography}
```

new:

```latex
no.~3, 373--393.

\bibitem{Zu}
K.~Zumbrun, \emph{$L^\infty$ resolvent bounds for steady Boltzmann's equation}, Kinet. Relat. Models \textbf{10} (2017), no.~4, 1255--1257; arXiv:1612.06916.

\end{thebibliography}
```
