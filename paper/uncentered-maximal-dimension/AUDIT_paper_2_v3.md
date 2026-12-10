# Paper audit 2, version 3: `paper/uncentered-maximal-dimension/` (N029)

Title audited: "Lower bounds for uncentered maximal functions over cubes and balls: dimension-free bounds for $1<p<2$ and fractional covers touching the boundary".

- `main.tex`: md5 `80966d435276be390624359e7b24b48b`, 847 lines (read in full).
- `main.pdf`: md5 `26c995c263f7e15592ac9642d08de468`, 25 pages. This is the working-tree file. Commit `a3b57fd2` holds the PDF back on purpose ("PDF held back until both audits pass"), so `HEAD` still has the version 2 PDF.
- `STATUS.md`: md5 `82acf003c600f5f85f79014bf55c2df4`.
- Baseline for the diff: version 2, `a3b57fd2~1:main.tex`, md5 `512dbe8c52cf0969084da84646d5708d`.
- Sources compared: `targets/uncentered-maximal-dimension/AUDIT.md`, `audit_hostile_C.md` (md5 `83e991638c5474126c16189b8c14aba1`), `constructor_C.md` (`0d5a9221ccb4bf96434c02b44c407f9e`), `blind_statements_C.md`, `blind_reconstruction_C.md` (`4538f37023ae27f2ab48510f7815a1ca`).
- This audit's scripts and outputs are in `code_audit2_v3/` (16 files, each under 10 kB). I edited nothing else and ran no git write command.

## Verdict: PASS WITH FIXES

Section 6 is mathematically correct. I re-derived every step of Lemma 6.1, (6.2), Lemma 6.3, the proof of (1.3), Theorem 6.4, Corollary 6.5, Theorem 6.6, Corollary 6.7, Remark 6.8, Proposition 6.9, the remarks after it, Proposition 6.10 with Lemma 6.11, Remark 6.12 and the new consistency argument in §9, and found no gap. Several other things also check out:

- The numbering matches the map in STATUS, and every former citation of `thmCov` now points correctly to Proposition 6.10.
- The renames are complete.
- The credits and marks agree with `AUDIT.md`.
- The 19 new code files match STATUS byte for byte, and all six scripts reproduce their stored outputs in a one-thread rerun.
- The build is clean.

There are eight required fixes (eleven Old/New pairs), all local:

- **R1–R4.** Four sentences claim bounds independent of $n$ on a range of $p$ that is too large. The bound of Theorem D(c) independent of $n$ is $\frac{\lambda p}{(1+\lambda)(p-1)}$, which exceeds $1$ only for $p<1+\lambda$. Since $\gamma_n(\lambda)$ decreases to $\frac\lambda{1+\lambda}$ as $n\to\infty$, at $p=1+\lambda$ (and for $1+\lambda\le p<1/(1-\gamma_n(\lambda))$) the bound $\gamma_n(\lambda)\frac p{p-1}>1$ holds for each $n$ but its infimum over $n$ is at most $1$. Example from `consistency.txt` with $\lambda=\frac12$, $p=\frac32$: the bound is $1.352$, $1.069$ and $1.0067$ for $n=2,10,100$. Corollary 6.7(a) and Theorem D(c) ("contains $(1,1+\lambda]$") are correct as written, because they are for fixed $n$.
- **R5.** The strict inequality in Theorem 6.6 is false for $U=\emptyset$, a case the proof explicitly allows.
- **R6.** The remark after Proposition 6.9 calls the set with three holes filled an annulus. For $m=r$ the remaining hole touches the outer boundary, the interior is a disc, and Trotter's Theorem 1 applies. Hostile audit C noted exactly this (line 189 of `audit_hostile_C.md`), but the paper did not take it over.
- **R7.** The last sentence of §6.6 says that the bounds (1.3) and the consistency with Theorem G(b) were checked to 30 digits by `consistency.py`. That script checks the write-up's weaker upper bound $\frac12+\frac1{n+1}$, not the upper bound in (1.3), and it does the G(b) check in double precision on a grid. The upper bound in (1.3) is checked to 30 digits by the blind reconstruction's `constants_and_ray_lemma.py`.
- **R8.** Melas, Aldaz, and Grafakos–Kinnunen are named in the credits without bibliography entries and are described as papers "on the dimension dependence of maximal inequalities". Only Aldaz's paper is about dimension dependence: Melas finds the best weak (1,1) constant of the one-dimensional centred operator, and Grafakos–Kinnunen give sharp one-dimensional estimates for general measures. The fix below gives verified bibitems and a description that is accurate for all three ("best constants").

## Required fixes (exact Old/New)

`code_audit2_v3/a2v3_fixes_check.py` checks the fixes and writes `a2v3_fixes_check.txt`. It confirms that each Old string occurs exactly once in `main.tex`, and still exactly once after the earlier fixes are applied. It then applies all eleven to a copy in `/tmp/a2v3_fixbuild` and builds the copy with four `pdflatex` passes. All four passes exit 0, with 0 errors, 0 warnings, 0 undefined references, 0 overfull or underfull boxes and no `??`. The patched copy has 26 pages, and the three new labels each appear twice in the PDF text (citation and bibliography). `code_audit2_v3/a2v3_report_check.py` confirms that the Old/New blocks below are character-for-character those of the script.

### R1. Abstract: range of the bounds independent of $n$
Old:
```latex
which gives explicit bounds independent of $n$ for $1<p\le1+\lambda$, and for indicators for every $p$.
```
New:
```latex
which gives explicit bounds independent of $n$ for $1<p<1+\lambda$, and for indicators for every $p$.
```

### R2. End of §1.2: same range
Old:
```latex
and when $1<p\le1+\lambda$ in general.
```
New:
```latex
and when $1<p<1+\lambda$ in general.
```

### R3. Paragraph after Theorem G: the range independent of $n$ is $p<1+\lambda$, not $p<1/(1-\gamma_n(\lambda))$
Theorem D is stated for $\lambda\in(0,1]$, so the fix also replaces "for every $\lambda>0$".

Old:
```latex
Theorem~\ref{thmDF}(c) gives explicit bounds independent of $n$ for every $\lambda>0$, but only for $p<1/(1-\gamma_n(\lambda))$, a range that shrinks to $p=1$ as $\lambda\to0$;
```
New:
```latex
Theorem~\ref{thmDF}(c) gives explicit bounds for every $\lambda\in(0,1]$, but only for $p<1/(1-\gamma_n(\lambda))$, and bounds independent of $n$ only for $p<1+\lambda$; both ranges shrink to $p=1$ as $\lambda\to0$;
```

### R4. End of Remark 6.8: same conflation
Old:
```latex
Corollary~\ref{cor:Lp}(a) does not depend on $n$, but it applies only for $p<1/(1-\gamma_n(\lambda))$.
```
New:
```latex
Corollary~\ref{cor:Lp}(a) gives the bound $\frac{\lambda p}{(1+\lambda)(p-1)}$, which does not depend on $n$ and exceeds $1$ for $p<1+\lambda$; for fixed $n$ it is non-trivial only for $p<1/(1-\gamma_n(\lambda))$.
```

### R5. Theorem 6.6: strict inequality fails for $U=\emptyset$
For non-empty $U$, which is open, $|U|>0$ and the inequality is strict. The proof's last line ("The last inequality of the theorem is (1.3)") stays valid.

Old:
```latex
\int_Uf\le\frac{t\,|U|}{\gamma_n(\lambda)}<\frac{1+\lambda}\lambda\,t\,|U| .
```
New:
```latex
\int_Uf\le\frac{t\,|U|}{\gamma_n(\lambda)}\le\frac{1+\lambda}\lambda\,t\,|U| .
```

### R6. Remark after Proposition 6.9: disc case $m=r$
For $m=r$ the hole $H_{i,\pm}$ has $x_i\in[0,1]$ or $[2m,2m+1]$, so it touches $\partial[0,L]^n$, and $(0,L)^2$ minus one such closed cell is simply connected. The mass $|V|+3$ is unchanged. The closed tiles meet the complement of the filled set, and hence the complement of $\interior V$, so they belong to $\cQ(V)$.

Old:
```latex
gives a set whose interior is homeomorphic to an annulus, and its tiling by squares touching the boundary (Trotter's Theorem~2, Section~\ref{sec:trotter})
```
New:
```latex
gives a set whose interior is homeomorphic to an annulus if $m>r$ and to a disc if $m=r$, and its tiling by squares touching the boundary (Trotter's Theorem~2, or Theorem~1 if $m=r$; Section~\ref{sec:trotter})
```

### R7. §6.6: which script checked what
What the two scripts actually check:

- `consistency.py`: the closed forms, the lower bound of (1.3) for $n<60$ and $n\in\{100,200,400,1000\}$, and the thresholds, all with `mp.dps = 30`. It checks the upper bound only as $\kappa_n\le\frac12+\frac1{n+1}$, and does the G(b) consistency in floats (`kappaG` on a 20001-point grid).
- `constants_and_ray_lemma.py`: asserts $\kappa_n\le\frac12+\frac1{2(n+1)}$ for $n\le30$ and $n\in\{50,100,200,1000\}$, and $\gamma_n(\lambda)>\frac\lambda{1+\lambda}$ on a grid, all with `mp.dps = 30`.

Old:
```latex
The closed forms, the bounds \eqref{eq:kappa}, the thresholds of Remark~\ref{rem:compare} and the consistency with Theorem~\ref{thmLam}(b) were checked to $30$ digits (\texttt{consistency.py}, hostile audit).
```
New:
```latex
The closed forms, the lower bound in \eqref{eq:kappa} and the thresholds of Remark~\ref{rem:compare} were checked to $30$ digits, and the consistency with Theorem~\ref{thmLam}(b) on a grid (\texttt{consistency.py}, hostile audit); the upper bound in \eqref{eq:kappa} and $\gamma_n(\lambda)>\frac\lambda{1+\lambda}$ were checked to $30$ digits on a grid of $n$ and $\lambda$ (\texttt{constants\_and\_ray\_lemma.py}, blind reconstruction).
```

### R8. Credits: cite the three named papers, describe them accurately, and add bibitems
I verified the bibliographic data against OpenAlex, Crossref and zbMATH Open (`code_audit2_v3/a2v3_refs.py`, output `a2v3_refs_out.txt`):

- Melas: Zbl 1055.42013, doi 10.4007/annals.2003.157.647.
- Aldaz: Zbl 1230.42025, doi 10.4007/annals.2011.173.2.10.
- Grafakos–Kinnunen: Zbl 0918.42010, doi 10.1017/s0308210500021739.

The descriptions come from the OpenAlex abstracts:

- Melas: the best constant for the weak (1,1) inequality of the one-dimensional centred operator, $C=1.5675\ldots$.
- Aldaz: the weak (1,1) constants for centred cubes tend to infinity with $d$.
- Grafakos–Kinnunen: sharp weak (1,1) and $L^p$ estimates in dimension one for uncentred maximal functions with respect to general Borel measures.

The new labels keep the alphabetical order, and `{BBP94}` is still the widest label.

R8a. Old:
```latex
the works citing three much-cited papers on the dimension dependence of maximal inequalities (by Melas, by Aldaz, and by Grafakos and Kinnunen)
```
New:
```latex
the works citing three papers on best constants in maximal inequalities (Melas \cite{Me03}, Aldaz \cite{Al11}, and Grafakos and Kinnunen \cite{GK98})
```

R8b. Old:
```latex
\bibitem[BBP94]{BBP} J.~Bergh
```
New:
```latex
\bibitem[Al11]{Al11} J.~M.~Aldaz, \emph{The weak type $(1,1)$ bounds for the maximal function associated to cubes grow to infinity with the dimension}, Ann. of Math. (2) \textbf{173} (2011), no.~2, 1013--1023.

\bibitem[BBP94]{BBP} J.~Bergh
```

R8c. Old:
```latex
\bibitem[IJN17]{IJN} P.~Ivanisvili
```
New:
```latex
\bibitem[GK98]{GK98} L.~Grafakos and J.~Kinnunen, \emph{Sharp inequalities for maximal functions associated with general measures}, Proc. Roy. Soc. Edinburgh Sect.~A \textbf{128} (1998), no.~4, 717--723.

\bibitem[IJN17]{IJN} P.~Ivanisvili
```

R8d. Old:
```latex
\bibitem[N24]{N24} Curated
```
New:
```latex
\bibitem[Me03]{Me03} A.~D.~Melas, \emph{The best constant for the centered Hardy--Littlewood maximal inequality}, Ann. of Math. (2) \textbf{157} (2003), no.~2, 647--688.

\bibitem[N24]{N24} Curated
```

## What I checked

### 1. Consistency after the change
- **Diff.** I compared version 2 with version 3 sentence by sentence. The changes listed in STATUS ("Changes from version 2") are all present, and I found no unlisted change of substance.
- **Abstract.** It matches Theorem D and §6, apart from R1. The $2^{n/2}$ sentence is gone, as intended. The claims $\|M_1f\|_2\ge(1+\frac1{5(n+1)})\|f\|_2$, "for $p>2$ open", the covers of mass $(\kappa_n^{-1}+\eta)|U|$ and the indicator bounds for every $p$ are all correct.
- **Theorem D in §1.3.** Parts (a)–(d) are exactly Corollary 6.5, Theorem 6.6 and Corollary 6.7(a),(b). The ∗ for unbounded $U$ and the † on $\frac1{5(n+1)}$ match §6. The paragraph after Theorem D checks out:
  - "$p=2$ for every $n\ge3$" for cubes (†);
  - $\kappa_n>\frac12\ge2^{-n/2}$;
  - the intervals $[1+1.454\cdot10^{-5},1/\kappa_n]$ and $[\kappa_n,1-9\cdot10^{-6}]$;
  - the statement of Lerner's bound.
- **Problem 1.4.** The bounds $1+1.454\cdot10^{-5}\le C^{\rm cov}_n\le1/\kappa_n<2$ are correct. The remark that a bound $C<2$ would extend the range from $p<2$ to $p<\frac C{C-1}$ is correct.
- **Open problems 1–4 and §9.** The following are correct:
  - the $p=2$ window $[\frac1{5(n+1)},\sqrt2-1]$;
  - $6.9\cdot10^4$, since $C/(C-1)=68777$ for $C=1+1.454\cdot10^{-5}$;
  - Theorem D(c) trivial for $p\ge1/(1-\kappa_n)$;
  - "$c_\ball(n,p)\ge1+c(p)$ now known for $p<2$";
  - open problem 4 and §9 ("only while $p<1/(1-\gamma_n(\lambda))$", which is for fixed $n$);
  - the consistency argument (∗): $\gamma_n(\lambda)\le\frac{\lambda n}{n-1}$, $\frac p{p-1}<\frac n2$, $\frac{n^2}{2(n-1)}\le n$, Bernoulli, and $\vartheta_n(\lambda)\ge(1+\lambda)^{n-2}$ (the value at $v=1+\lambda$ in the definition of $\vartheta_n$).
- **Old Theorem D, now Proposition 6.10.** Part (a) is the old first statement and (a); part (b) is the old (d), marked †. The dropped old (b) and (c) are referenced nowhere. There are 14 references to `prop:half`, and each points to an existing part: (a) once, (b) five times, and eight without a part. They are in §1.3 (lines 158, 160), the credits (212 and four on 214), Remark 4.1 (two on 315), the proof of Theorem C(e) (463, to the openness argument in the proof of 6.10(b)), Remark 6.8 (621), the heading of the proof of 6.10 (667), Remark 6.12 (680) and open problem 3 (781).
- **Numbering.** Labels from the fresh build's `.aux`: Theorem D = `thmDF`, (1.3) = `eq:kappa`, Problem 1.4, Lemma 6.1, (6.2), Lemma 6.3, Theorem 6.4, Corollary 6.5, Theorem 6.6, Corollary 6.7, Remark 6.8, Propositions 6.9 and 6.10, Lemma 6.11, Remark 6.12. These are identical to the STATUS map, and the label `thmCov` no longer exists.
- **Renames.**
  - No `\kappa_n(\lambda)` and no $\kappa(V)$ remain. $\vartheta_n$ occurs 23 times on 13 lines: Theorem G (lines 200–204), the credits (212, 214), §9 with Remark 9.1 (761–774) and §11 (803–804).
  - The proof of Theorem C(e) uses $\zeta$ throughout (lines 441–453); no $\gamma=10^{-6}$ remains.
  - Open problem 1 uses $\Theta(V_*)$.
  - The remaining bare $\kappa$ are generic constants in open problem 1 and after Proposition 6.9.

### 2. Credits and marks against `AUDIT.md`
- **Third-pass paragraph.** It matches `AUDIT.md` and the source files:
  - the write-up's six results, proved by hand;
  - the lattice $(2/3)^n$ loss;
  - hostile C: C0–C3 valid and C4, C5 valid with fixes, i.e. "the first four results valid and the last two valid with fixes";
  - the consistency checks, the code for the $\ell^\infty$ and Euclidean norms with $\lambda\in\{1,\frac12,\frac14\}$, and the literature search;
  - the blind reconstruction: R1–R5 proved, none false, no extra hypothesis; unbounded $U$; the sharper upper bound; infinite coverage;
  - the three required changes F1a, F1b and F2.
- **F1a, F1b, F2 in the text.** The case $s>d/2$ is in the proof of Proposition 6.9; $V$ is a union of closed cells and its interior is computed; the $p=2$ correction is in Remark 6.8, Corollary 6.7(a), Theorem D(c) and the paragraph after Theorem D.
- **Novelty.** The paper's wording ("new as far as we can tell … elementary, and it might be folklore"; constants of order $2^{-n}$, $3^{-n}$, $1/n$ or the Besicovitch constant elsewhere) matches `AUDIT.md` and hostile §6 (`1/(300n)` Muckenhoupt). The search list (works citing Le10, PD, Zb, and the three named papers) matches hostile §6, apart from R8.
- **Marks.** I went through STATUS item 3.
  - ∗ marks: unbounded $U$ (Theorem D(a), Corollary 6.5), the upper bound in the proof of (1.3), the half-space remark, upper semicontinuity, the measure-valued cover, and the consistency with G(b) (hostile only checked G(b) numerically, §4 of its report).
  - † marks: lower bound of (1.3), $\frac1{5(n+1)}$, Remark 6.8, equality for $y+r\interior K$ with $\lambda<1$, Trotter's $|V|+3$, Remark 6.12, $6.9\cdot10^4$, Proposition 6.10(b).
  - All of these are as the sources support. I found no unmarked one-pass statement of substance. The unmarked new statements are either in both passes (C0–C5 versus R1–R5) or one-line arithmetic consequences, such as the endpoint $p=1+\lambda$ for fixed $n$, which follows from the strict inequality $\gamma_n(\lambda)>\frac\lambda{1+\lambda}$.

### 3. Literature
- **The three named works.** R8 covers them; bibliographic data and content were verified as stated there.
- **Other references.** The bibliography is otherwise unchanged from version 2, and every bibitem is cited. The new sentences add uses of `IJN` (+3), `Le10` (+1) and `PD` (+1), with claims that were already in version 2: the IJN bound $1+\frac1{(p-1)B(n)}$, PD going through the Besicovitch constant, Zbarsky's centred inequality for $n\le2$, IZ for $p$ near 1, and Lerner's $1+\frac{1-\lambda}{B_n\lambda}$. I re-checked IJN, Le10, Zb and Le26 on zbMATH and Crossref; for example, Le10 is J. Anal. Math. 112 (2010) 329–349 and Zb is J. Geom. Anal. 31 (2021), no. 1, 817–824, both as in the bibitems.

### 4. Mathematics of Section 6 (referee level)
- **Lemma 6.1.** The set $\{\|y-c\|\le\delta(c)/\lambda\}$ is relatively closed and $|S_\lambda(c)|^{-1}$ is continuous, so the integrand is Borel; Tonelli gives $\int\rho=|U|$; and $B(c)\subset\overline U$.
- **(6.2).** Both sides equal $(b^n-a^n)|K|\sigma_K(A)$ on cone sets. These form a π-system that generates the Borel sets of $\R^n\setminus\{y\}$ and is σ-finite, so π–λ and monotone convergence finish the proof.
- **Lemma 6.3.**
  - If $R=\infty$, the integral diverges like $\int^\infty s^{-1}$.
  - If $R<\infty$, then $g(R)=\lambda R$ by two-sided continuity, and $g\le(1+\lambda)R-s$ on $[0,R]$.
  - I recomputed the substitution $u=\lambda t/(1+\lambda-t)$, with $t=\frac{(1+\lambda)u}{\lambda+u}$, $1+\lambda-t=\frac{\lambda(1+\lambda)}{\lambda+u}$ and $dt=\frac{\lambda(1+\lambda)}{(\lambda+u)^2}du$.
  - The equality conditions are correct.
- **Proof of (1.3).** Integration by parts gives $\kappa_n=\frac12+\int_0^1\frac{u^n}{(1+u)^2}du$. The bound $(1+u)^{-2}\ge\frac14$ and the chord bound $\frac1{1+u}\le1-\frac u2$ give the two bounds, and $\frac\lambda{1+\lambda}<\frac\lambda{\lambda+u}<1$ gives the bounds for $\gamma_n(\lambda)$. The values of $\kappa_1$, $\kappa_2$, $\kappa_3$ are correct (30-digit quadrature agrees to $2\cdot10^{-31}$).
- **Theorem 6.4.**
  - $\|y-(y+s\theta)\|=s$ uses $K=-K$; $y\in S_\lambda(y+s\theta)$ if and only if $\lambda s\le g_\theta(s)$; and $|S_\lambda|=\lambda^{-n}g^n|K|$.
  - Equality on $y+r\interior K$: $\delta=(r-s)_+$ satisfies both conditions of Lemma 6.3.
  - On a half-space the rays with $\theta_1=1$ have positive $\sigma$-measure and $R=\infty$.
- **Corollary 6.5.** This is the blind reconstruction's Whitney discretisation.
  - The maximal good dyadic cubes partition $U$; the chain argument uses $\inf_P\delta\ge\delta(y)-h_P$.
  - (i) $B(c)\subset Q_P$; (ii) the side of $Q_P$ is at most $2\delta(c)+3h_P\le(1+\frac32\eps)2\delta(c)$; (iii) $z_{c_P}\in Q_P$.
  - The total mass is at most $\kappa_n^{-1}(1+\eta\kappa_n)|U|$.
  - Only $|U|<\infty$ is used, so unbounded $U$ is fine (∗).
- **Theorem 6.6.** $U$ is open (here $\lambda>0$ is needed), $\langle f\rangle_{S_\lambda(c)}\le M_\lambda f(z_c)\le t$, and the chain $\gamma\int_Uf\le\int f\rho=\int_U\langle f\rangle\le t|U|$ holds. The only defect is R5.
- **Corollary 6.7.**
  - $M_\lambda\le M_1$ gives finite level sets, and $M_\lambda f\ge f$ a.e. by Lebesgue differentiation. Lemma 2.2 with $C=1/\gamma$ gives (a).
  - For $p=2$: with $x=\frac1{2(n+1)}\le\frac14$ and $1+\sqrt{5/4}<\frac52$, we get $\eps^*\ge\frac{2x}5=\frac1{5(n+1)}$.
  - For (b): the Remark 2.3 computation gives $1+\frac{\gamma^p}{p-1}$.
- **Remark 6.8.**
  - The comparison with IJN holds if and only if $p(1-\kappa_n)<1-B(n)^{-1}$.
  - $p=2$ works for $n\ge3$: $2\kappa_3-1=0.1589>\frac18$, and $\frac1{2(n+1)}>2^{-n}$ for $n\ge4$; it fails for $n=2$ ($0.2274<\frac14$), consistent with "$n\ge3$".
  - The thresholds are $2.0806$ ($n=3$) and $2.1027$ ($n=10$).
- **Proposition 6.9.**
  - The interior of $V$ is computed correctly and $\delta(y)=d=r-\frac12$.
  - For $s\le d/2$: $c_i<m+r$, the other coordinates contribute at most $\max(0,s-\frac12)\le d-s$, and Lipschitz gives the lower bound, so $\delta(c)=d-s$ exactly.
  - For $s>d/2$: the three subcases give $\delta(c)<s$.
  - Hence the equality conditions hold on every ray.
- **Upper semicontinuity (∗).** $\delta(c)\ge\frac38\delta(y)$, so the integrand is dominated by $(\frac34\delta(y))^{-n}\one_U$; the indicator of a closed cube is upper semicontinuous; reverse Fatou applies; and the conclusion $C\ge1/\kappa_n$ follows. Trotter's $|V|+3$ is correct apart from R6.
- **Proposition 6.10 and Lemma 6.11.** These are unchanged except for the dropped parts, and I re-read them.
  - $|\widehat P\setminus N(P)|=(2^n-2^{n/2})\ell^n<|\widehat P\setminus U|$, so $N(P)\not\subset U$.
  - The sets $R\cap U$ and $P$ are disjoint, which gives the mass $\le2^{n/2}|U|$.
  - For (b): the enlargement argument shows $U$ is relatively open, and both cases of the conclusion are correct.
- **Remark 6.12 (†).** The translated cube contains $0$ if and only if $\max_ic_i\le a/2$. The integral equals $2^{-n}\int_0^{1/2}\frac{nm^{n-1}}{(1-m)^n}dm=2^{-n}\kappa_n$, via $c=au$, the law of $\max u_i$ and $m=t/2$.

### 5. Code
- **Files.** `code/` has 163 files, none of 1 MB or more (the largest is 147737 bytes), and no `__pycache__`. The md5s of the 19 new files equal the STATUS table. The new files are byte-identical to `code_blind_C/` and `code_hostile_C/`.
- **Reruns.** `code_audit2_v3/a2v3_rerun.sh` ran from a fresh copy in `/tmp/a2v3_rerun`, with one thread (`OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`), `nice -n 10`, `timeout 300` each, and no bytecode. The environment was Python 3.12.3, numpy 2.5.5, scipy 1.18.1, mpmath 1.3.0. All runs exited 0 with empty stderr, and no run was skipped.

  | script | wall time | result |
  |---|---|---|
  | `constants_and_ray_lemma` | 2.0 s | byte-identical |
  | `consistency` | 3.1 s | byte-identical |
  | `cover_2d` | 30.1 s | byte-identical |
  | `whitney_check` | 26.4 s | byte-identical |
  | `rho_rays` | 51.8 s | byte-identical |
  | `run_rho` | 283.4 s, under the 300 s cap | all 38 records identical apart from the `"sec"` timing field; the final total time line differs (283.2 against 283.0) |

  The `run_rho` comparison is `a2v3_compare_run_rho.py` / `.txt`. The total wall time was about 397 s, in line with STATUS (398 s).
- **Tracing every number in §6.6, Remark 6.8, Theorem D(a) and the open problems against the stored outputs.** All of them match.

  | number in `main.tex` | stored output |
  |---|---|
  | $\rho=\kappa_n$ to about $10^{-16}$ at the cube centre and for $(r,m)=(1,1),(1,3),(2,2),(3,5)$ ($n=2$) and $(1,1),(2,3)$ ($n=3$) | `rho_rays.txt`: $|\rho-\kappa|\le1.11\cdot10^{-16}$ |
  | $1.0820$, $1.0856$, $1.0358$; $1.1885$, $1.1559$ | `rho_rays.txt`: 1.081985, 1.085613, 1.035831; 1.188476, 1.155881 |
  | 400 profiles for each of 15 pairs, minimal ratio $1.000000000$ | `constants_and_ray_lemma.txt`: $n\in\{1,2,3,5,10\}\times\lambda\in\{0.05,0.3,1\}$ |
  | within $1.5\cdot10^{-14}$ ($\ell^\infty$), at most $4\cdot10^{-6}$ above (Euclidean) | `run_rho.txt`: maximum $1.43\cdot10^{-14}$ over 20 records; $1.08\cdot10^{-8}$ to $3.58\cdot10^{-6}$ over 18 records |
  | 454336 squares, $1.8514|V|$, $2.1549$, $1.1724$ | `cover_2d.txt`: 454336, 1.85142, 2.15494, 1.17239 |
  | 18510 and 36984 squares, $1.6908$ and $1.3445$ | `whitney_check.txt` |
  | $p<2.08$ ($n=3$), $p<2.10$ ($n=10$), $2\kappa_3-1=0.158\ldots$ | `consistency.txt`: 2.0805669, 2.1026645, 0.158883 |
  | $C^{\rm cov}_2\le1.6294\ldots$, $C^{\rm cov}_3\le1.7258\ldots$ | `constants_and_ray_lemma.txt`: 1.629445677, 1.725799633 |

  The attribution in the last sentence of §6.6 is inaccurate (R7).

### 6. Build and formalities
- **Build.** Four `pdflatex` passes in a fresh `/tmp/a2v3_build` all exit 0, with 0 errors, 0 warnings (LaTeX, package or class), 0 undefined references or citations, 0 overfull or underfull boxes and no `??`; the PDF has 25 pages. The text of the fresh PDF (`pdftotext`) is identical to that of the working-tree `main.pdf`.
- **Author and acknowledgement.** The author line reads exactly "Curated by Paata Ivanisvili", in `\author` and in the PDF Author metadata. The sentence "This work was done with Grok Bot and Cursor agents." occurs exactly once, in the `.tex` and in the PDF.
- **Other formalities.** No other company names, no URLs, emails or affiliations. `\raggedbottom` causes no layout problem.

## Optional suggestions (not required)
1. **(1.3).** The display in §1.3 has no marks, while its proof marks the lower bound † and the upper bound ∗. Consider "(lower bound †, upper bound ∗)" after the display.
2. **Credits, third pass.** "proved all six with no extra hypothesis": the blind reconstruction received five statements (R1–R5) that together cover the six results. Consider "proved all of them (five statements covering these six results)".
3. **"its coverage does not depend on $n$"** (after Theorem 6.4). The coverage bound $\kappa_n$ does depend on $n$; what is meant is that it stays above $\frac12$. Consider "its coverage stays above $\frac12$ in every dimension".
4. **Open problem 1.** The family $\nu_c$ should be measurable in $c$. The countable cover then comes from rounding each cube up to a rational cube; the discretisation of Corollary 6.5 is specific to maximal centred cubes. Also, "Version 2 of this paper asked…" could be "The question whether $C^{\rm cov}_n$ is bounded independently of $n$ is answered by Corollary 6.5".
5. **Notation.**
   - §1.3 writes $dc/|S(c)|$, while §6 has $S_\lambda(c)$.
   - The weights $\lambda_j$, $\lambda_P$ in Theorem D(a) and Corollary 6.5 share their letter with the parameter $\lambda$ of parts (b)–(d). The letter follows Definition 1.1, so this is acceptable, but $w_j$ would be cleaner.
6. **§11 bullet for the third hostile audit.** "$30$-digit checks … of the consistency with Theorem G(b)": the G(b) check is in double precision (see R7). Consider "$30$-digit checks of the constants, bounds and thresholds …, and grid checks of the lattice corner sums and of the consistency with Theorem G(b)".
7. **"reverse inequalities of Stein and Herz type"** (credits) is named without references. This is acceptable as a description of the search, or add the standard references.
8. **For the coordinator, not the paper.** STATUS lists hostile W1 as "not applied", but the text after Proposition 6.9 has W1's wording ("a cube up to a fraction $2n/L^n$ of its volume").

## Confirmation of revision 1

**Result: PASS.**

Revision 1 is commit `9040152d`. The PDF is held back from the commit by design.

- New `main.tex`: md5 `5e61daf2dacc1af292ab447aa34b8d91`, identical to the commit.
- Working-tree `main.pdf`: md5 `8a4b7e91407de63f52fb294a2f2fed89`, 26 pages.
- Audited source: commit `a3b57fd2`, md5 `80966d435276be390624359e7b24b48b`.

The check is `code_audit2_v3/a2v3_confirm_rev1.py`, with output `a2v3_confirm_rev1.txt`. It reads the audited source with `git show`, which is read-only.

**(a) My fixes are in place.** R1, R2, R3, R5, R6, R7 and R8a–R8d were applied exactly, as the Old/New pairs of this report. R4 was applied in substance, through audit 1's wording of the same sentence in Remark 6.8.

**(b) The two changes worded by audit 1 are correct.**
- *Remark 6.8.* The new sentence reads: "Corollary 6.7(a) gives the bound $\frac{\lambda p}{(1+\lambda)(p-1)}$ in every dimension, which exceeds $1$ only for $p<1+\lambda$; the bound $\gamma_n(\lambda)\frac p{p-1}$ exceeds $1$ only for $p<1/(1-\gamma_n(\lambda))$."
  - Corollary 6.7(a) gives $c_K(n,p,\lambda)\ge\gamma_n(\lambda)\frac p{p-1}>\frac{\lambda p}{(1+\lambda)(p-1)}$ for every $n$.
  - $\frac{\lambda p}{(1+\lambda)(p-1)}>1$ if and only if $p<1+\lambda$.
  - $\gamma_n(\lambda)\frac p{p-1}>1$ if and only if $p<1/(1-\gamma_n(\lambda))$.
  - This says what R4 asked for.
- *After Theorem 6.4.* The new sentence reads: "the average is not optimal, but its coverage exceeds $\frac12$ in every dimension". This is correct. The sentence is about $\rho_U$ (cubes, $\lambda=1$; the line gives $\log2$), and $\rho_U\ge\kappa_n\ge\frac12+\frac1{4(n+1)}>\frac12$ on $U$ for every $n$, by Theorem 6.4 and (1.3). It also removes the loose wording I raised in optional suggestion 3.
- Both sentences render correctly in the PDF.

**(c) Nothing else changed.** Applying the twelve replacements listed in STATUS to the audited source reproduces the new `main.tex` byte for byte (md5 `5e61daf2…`). The replacements are applied in order, and each Old occurs exactly once when it is applied. The twelve are:
- my R1, R2, R3 and R5–R8d (ten pairs);
- audit 1's Remark 6.8 sentence in place of R4;
- audit 1's coverage sentence.

**(d) Build.** A fresh four-pass `pdflatex` build in `/tmp/a2v3_confirm_rev1` gives:
- exit 0 in all four passes;
- 0 errors, 0 warnings, 0 undefined references or citations, 0 overfull and 0 underfull boxes;
- no `??`;
- 26 pages.

The `pdftotext` output of the fresh PDF is identical to that of the working-tree `main.pdf`. The new labels [Al11], [GK98] and [Me03] each appear twice in the PDF text (citation and bibliography).

The optional suggestions not taken (1, 2, 4–8) remain optional, and none of them affects correctness.
