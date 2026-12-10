# Paper audit 1, version 4: `paper/uncentered-maximal-dimension/`

Audited files:

- `main.tex`, md5 `0282c9e2fd1a67803bc5fb89f45503fd` (commit `e1dc2e5b`, 1070 lines).
- `main.pdf`, md5 `ac87ba2f910dd145b1fbc2a43b6c9687` (32 pages).
- `STATUS.md`, section "Version 4".
- Sources in `targets/uncentered-maximal-dimension/`: `constructor_D.md`, `audit_hostile_D.md`, `blind_statements_D.md`, `blind_reconstruction_D.md`, and `AUDIT.md` ("Coordinator's verdict, fourth pass"). Their md5s match `STATUS.md`.

My scripts and their outputs are in `code_audit1_v4/`. Nothing else in the repository was modified, and no git write command was run.

## Verdict: PASS WITH FIXES

I found no mathematical error in Section 7, in Theorem E, or in the new ‡ sentence of Remark 10.1. There are eight required fixes, all local:

- **R1–R4: markers.** Two statements were checked only by the hostile audit and need a dagger: the bound \(\varepsilon^*_K(n,p,1)\ge1/(66A_0^2p^3)\) (in Theorem E(b) and Corollary 7.7) and the statement for classes of bodies in Corollary 7.7. The credits sentence then needs adjusting.
- **R5: Proposition 7.10(iii).** The hypothesis should hold almost everywhere. The paper's own two-sided coverage only gives it a.e.
- **R6: one sentence after Theorem H.** As written it states a negative result that is not proved and that open problem 5 calls open.
- **R7: bibliography.** [Al18] is a published paper, not a preprint.
- **R8: one number in the numerical paragraph.** It is rounded in the wrong direction for a lower bound.

`code_audit1_v4/check_fixes.py` confirms three things:

1. Each Old string occurs exactly once in `main.tex`, and still exactly once when the fixes are applied in order.
2. A copy with all eight fixes builds cleanly: four pdflatex passes in a fresh `/tmp` directory, 0 errors, 0 warnings, 0 undefined references, 0 overfull or underfull boxes, no `??`, 32 pages.
3. The daggers appear where intended in the PDF.

Output: `code_audit1_v4/check_fixes_out.txt`, ending in `ALL OK`.

## Required fixes (exact Old/New; each Old occurs exactly once in `main.tex`)

**R1. Theorem E(b), dagger on the \(\varepsilon^*\) bound.** In the v3 precedent, the hostile-audit-only bound \(\varepsilon^*_K(n,2,1)\ge\frac1{5(n+1)}\) carries † in the introduction theorem (Theorem D(c)) as well as in Section 6. The Old string spans two lines.

Old:
```latex
\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3}.
\]
```
New:
```latex
\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3}\ \text{\auditonly}.
\]
```

**R2. Corollary 7.7, dagger on the \(\varepsilon^*\) bound** (two lines; the display ends with a comma here).

Old:
```latex
\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3},
\]
```
New:
```latex
\eps^*_K(n,p,1)\ge\frac1{66A_0^2p^3}\ \text{\auditonly},
\]
```

**R3. Corollary 7.7, dagger on the statement for classes.**

Old:
```latex
for every $K\in\mathfrak F$ and every $p\ge2$.
```
New:
```latex
for every $K\in\mathfrak F$ and every $p\ge2$ \auditonly.
```

**R4. Credits, fourth pass: explain the two new daggers.**

Old:
```latex
so they are marked \auditonly; the bound for $\eps^*_K(n,p,1)$ in Corollary~\ref{cor:everyp} follows from the bound for $c_K(n,p,1)$ by the elementary inequality written out there.
```
New:
```latex
so they are marked \auditonly. So are the bound for $\eps^*_K(n,p,1)$ and the statement for classes of bodies in Corollary~\ref{cor:everyp}, which the hostile audit checked and which follow from the bound for $c_K(n,p,1)$ and from Theorem~\ref{thm:everyp}(b) by the elementary inequalities written out there.
```

Reason for R1–R4. The paper's convention is that an unmarked statement was covered by both passes. The credits themselves say the blind reconstruction was given Corollary 7.7 only "for \(c_K(n,p,1)\)". In the sources:

- The \(\varepsilon^*\) bound appears in `constructor_D.md` (lines 15 and 149) and was checked by the hostile audit (`audit_hostile_D.md`, line 91 and fix F4). It does not occur in `blind_statements_D.md` or `blind_reconstruction_D.md`.
- The class statement \(c_K-1\ge\frac12(8A_s(\mathfrak F)(p-1))^{-s}\) appears in `constructor_D.md` (lines 25 and 175) and was checked by the hostile audit (line 99, "D5(s) … Correct"). The blind reconstruction mentions the \(L^s\) results only "for context only (not used)" (line 287) and does not derive this bound.

So both statements are hostile-audit-only, which is †. "Elementary" is not a marker category. `STATUS.md`, item (1), asked the auditors to confirm or † them, and my answer is †. Both are true; I re-derived them (Section 1.7 below) and checked them numerically.

**R5. Proposition 7.10(iii): almost everywhere.** The paragraph after the proof says that a two-sided coverage with \(1\le\psi\le\beta\) *a.e.* on \(U\) "satisfies (i)–(v)". With (iii) read as "everywhere on \(E\)", that claim is false as written. The proof uses (iii) only inside \(\int_E(f-t)\le\int_E(f-t)\psi\), so the a.e. version suffices and is strictly more general. The Section 6 average still satisfies it, since \(\rho\ge\kappa_n\) everywhere on \(U\).

Old:
```latex
\item[(iii)] $\psi\ge1$ on $E$;
```
New:
```latex
\item[(iii)] $\psi\ge1$ a.e.\ on $E$;
```

**R6. Sentence after Theorem H.** "Theorem E does not extend to \(\lambda<1\)" reads as a negative result. The paper proves only that the *proof* does not extend (Remark 7.8(1)). Whether bounds independent of \(n\) hold for fixed \(\lambda<1\) and \(p\ge1+\lambda\) is open problem 5. Remark 10.1 and the end of Section 10 say this correctly.

Old:
```latex
Theorem~\ref{thmAll} does not extend to $\lambda<1$.
```
New:
```latex
The proof of Theorem~\ref{thmAll} does not extend to $\lambda<1$ (Remark~\ref{rem:limits}); whether $\eps^*_K(n,p,\lambda)$ is bounded below independently of $n$ for fixed $\lambda<1$ and $p\ge1+\lambda$ is open (Section~\ref{sec:open}).
```

**R7. Bibliography [Al18].** Crossref and the arXiv record give J. Math. Anal. Appl. 467 (2018), no. 1, 585–600, DOI 10.1016/j.jmaa.2018.07.027.

Old:
```latex
\emph{Variations on the Boman covering lemma}, preprint (2018), arXiv:1812.01876.
```
New:
```latex
\emph{Variations on the Boman covering lemma}, J. Math. Anal. Appl. \textbf{467} (2018), no.~1, 585--600; arXiv:1812.01876.
```

**R8. chain_2d paragraph.** `code/chain_2d_out.txt`, line 36, prints the minimum ratio as `4.346`, which is below the paper's "at least 4.35".

Old:
```latex
the ratio in the first inequality of Proposition~\ref{prop:gain} was at least $4.35$.
```
New:
```latex
the ratio in the first inequality of Proposition~\ref{prop:gain} was at least $4.34$.
```

## 1. Mathematics of Section 7 (checked line by line by hand)

Script checks of every algebraic step are in `code_audit1_v4/section7_algebra_checks.py`, which uses sympy and mpmath at 30 digits. Its output, `section7_algebra_checks_out.txt`, ends in `ALL OK`.

**1.1 Setting.** The facts imported from Section 6 are used correctly:

- the transport identity, with \(\int\rho=|U|\);
- \(\rho\ge\kappa_n\) on \(U\);
- \(z_c\in S(c)\setminus U\);
- \(S(c)\subset\overline U\), because the interior of \(S(c)\) lies in \(U\) by the definition of \(\delta\).

\(A_{K,s}\ge1\) holds, since \(M_0g\ge|g|\) a.e. by Lebesgue differentiation along \(x+rK\).

**1.2 Lemma 7.1.** Correct.

- \(S(c)\) is centred at \(c\), so \(\langle g\rangle_{S(c)}\le M_0g(c)\).
- \(M_0g\) is lower semicontinuous, hence Borel.
- The truncation \(\rho_N\) makes \(\int\rho_N^q\le N^{q-1}|U|\) finite. That justifies the division, and monotone convergence finishes the first bound.
- \(\|\rho_N^{q-1}\|_{q'}=(\int\rho_N^q)^{1/q'}\) holds because \((q-1)q'=q\).
- The tail bound \((\rho-\Lambda)_+\le\rho(\rho/\Lambda)^{q-1}\) holds pointwise, including where \(\rho=\infty\).
- The credit to the Boman covering lemma is apt: duality turns an \(L^{q'}\) bound for the maximal operator into an \(L^q\) bound for the overlap.

**1.3 Level sets, "all but countably many \(t\)", and (7.3).** These hold for \(f\in C_c^+\).

- (F1) and (F3) of Section 3 carry over to every \(K\) with the same proof, because \(\mathcal K\) is translation invariant. So \(M_1f\) is uniformly continuous and \(\partial U_t\subset\{M_1f=t\}\). These sets are disjoint, so at most countably many have positive measure.
- \(E_t\subset U_t\), and \(|U_t|<\infty\).
- For \(0<t<\max f\), \(U_t\) is open, non-empty and \(\ne\mathbb R^n\).
- The layer cake formula with Tonelli gives \(\int_0^\infty pt^{p-1}D\,dt=\|Mf\|_p^p-\|f\|_p^p\), using \(\{Mf>t\}\supset\{f>t\}\).
- \(\int_0^a t^{p-2}(a-t)\,dt=\frac{a^p}{p(p-1)}\) gives \(J=\|f\|_p^p/(p(p-1))\). Script check passed.
- The density reduction (Lemma "density") is legitimate, since \(M_1\) is sublinear and bounded on \(L^p\).

**1.4 Proposition 7.4.** Correct.

- \(\int f\rho\le t|U|=t\int\rho<\infty\) allows the subtraction.
- On the right side, \(\rho=0\) off \(\overline U\) and \(|\partial U|=0\) restrict the integral to \(U\setminus E\), with \((t-f)_+\le t\).
- On the left side, \((f-t)_+\) vanishes off \(E\subset U\), and \(\rho\ge\kappa_n\).
- The second inequality is \(\rho\le\Lambda+(\rho-\Lambda)_+\) together with Lemma 7.1 at \(q=2\).
- The starred remark that \(|\partial U_t|=0\) can be dropped is correct: \(\rho=0\) a.e. off \(U\) because \(S(c)\setminus U\subset c+\delta(c)\partial K\) is null.

**1.5 Lemma 7.5 (†).** Correct.

- For \(0<t<T=\max f\), \(\Phi(t)>0\), and \(\int_0^T h\,t^{p-2}\Phi\,dt=\int t^{p-1}m\,dt=\|f\|_p^p/p=(p-1)J\).
- Markov's inequality on \(\{h>1/\eta\}\) gives the bound. For \(t\ge T\), \(t\in G\).

**1.6 Theorem 7.6, first proof.** Correct, and every identity was checked by script:

- \(\eta=2\varepsilon/\kappa_n=\frac1{2(p-1)}\) and \(\varepsilon/\eta=\kappa_n/2\).
- On \(G\), off a countable set, \(D\ge\kappa_n\Phi/(2t(\Lambda+\varepsilon))\).
- The levels with \(t\ge\max f\) are trivial, and the levels outside \(G\) contribute \(D\ge0\).
- \(4(p-1)(\Lambda+\varepsilon)=16(p-1)^2A_K^2/\kappa_n+\kappa_n\), giving gain \(\kappa_n^2/(\kappa_n^2+16(p-1)^2A_K^2)\).
- In part (b), with \(q=s'\), the error term is \(A^{s'}\Lambda^{1-s'}\). The stated \(\Lambda\) makes it equal to \(\varepsilon\), because \((s-1)(1-s')=-1\), and \(4(p-1)\Lambda=(4(p-1)A)^s\kappa_n^{1-s}\).

**1.6′ Theorem 7.6, second proof (∗).** Correct.

- \(\kappa_n\Phi\le\|\rho\|_{s'}I^{1/s}\le A|U_t|^{1/s'}I^{1/s}\) holds for every \(t\), with no exceptional set.
- Exponent split: \((p-1)/s'+(p-1-s)/s=p-2\) (script check).
- Hölder's inequality in \(t\), then Tonelli on \(\{(x,t):f(x)<t<Mf(x)\}\).
- \((t-a)^s\le t^s\) gives \(\kappa_n\le(p-1)A\,X^{1/s'}(X-1)^{1/s}\), that is, \(X^{s-1}(X-1)\ge\tau\).
- The case split \(X\ge2\) / \(X<2\) gives \(X-1\ge\tau/(\tau+2^{s-1})\). The script checks this at the exact root, by bisection, for \(s\in\{1.01,1.2,1.5,2,3,5,10,30\}\) and \(\tau=10^k\) with \(|k|\le8\).
- For \(s=2\), \(X\ge1+\tau/(1+\tau)\), using \(1+2\tau\le(1+\tau)^2\).

**1.7 Corollary 7.7.** True. Script checks:

- the \(c_K\) bounds, by monotonicity of \(x/(x+a)\) and \(\kappa_n>\frac12\);
- \((1+x)^{1/p}-1\ge x/(p(1+x))\ge1/(66A_0^2p^3)\) for every \(p>1\) and \(A_0\ge1\). I proved this by hand, and the script checks it on the grid \(A\in\{1,1.5,3,10,140\}\), \(p\in\{1+10^{-k}\ (k\le8),1.5,2,3,10,100,10^4\}\);
- the class inequality \(\kappa^s/(\kappa^s+(4(p-1)A)^s)\ge\frac12(8A(p-1))^{-s}\) for \(p\ge2\), \(A\ge1\) and \(\kappa>\frac12\). I proved this by hand (it is \(x/(x+y)\ge x/(2y)\) for \(x\le y\)), and the script checks it for \(s\in\{1.01,1.5,2,4\}\), \(p\in\{2,2.5,5,50\}\), \(A\in\{1,2,50\}\) and \(\kappa\in\{0.5000001,0.6,1\}\);
- the limits at \(\kappa=\frac12\), where factor 1 gives \(1/(1+4A^2(p-1)^2)\) and factor 16 gives \(1/(1+64A^2(p-1)^2)\).

The class statement is applied correctly: \(s=1+\delta\) gives the order \((p-1)^{-1-\delta}\) for balls and cubes. For the markers see R2–R4.

**1.8 After Corollary 7.7.** Theorem E(c) and the sentence after the corollary are consistent. The interval in "a limit between this number and \((\frac p{p-1})^{1/p}-1\)" is non-empty because \(1+x_p\le\frac p{p-1}\) (script check).

**1.9 Remark 7.8.** Correct. For \(\lambda<1\), \(z_c\) is interior to \(S_\lambda(c)\), so \(S_\lambda(c)\not\subset\overline U\) in general, which breaks the first step of Proposition 7.4.

**1.10 Proposition 7.9.** Correct.

- \(\delta(c)\le h(c_1)\le\frac12\).
- The converse direction uses \(|y_j|\le R-1\), so \(R-|c_j|\ge\frac12\ge h(c_1)\).
- The one-dimensional integral equals \(\frac12\log\frac1{y_1(1-y_1)}\), checked by quadrature to \(4\cdot10^{-31}\).
- \(\int_0^1(\cdot)^2=2-\pi^2/12\) and \(\int_0^1\log u\log(1-u)=2-\pi^2/6\) (script checks).
- The tiling remark about the slab is correct.
- Wording only: the claim "\(y\in B(c)\) for some \(c\in U\) if and only if …" has a stray quantifier; see the optional suggestions.

**1.11 Proposition 7.10 (†).** Correct, with (iii) read a.e. (R5).

- Tonelli with (i) and (v) gives \(\int(f-t)\psi\le0\).
- (ii) restricts the integral to \(U\).
- (iv) and \(0\le t-f\le t\) on \(U\setminus E\) give \(\le t\beta D\).
- The layer cake formula then gives \(1+\frac1{\beta(p-1)}\).
- The next paragraph is correct: the Section 6 average satisfies (i), (ii), (iii) and (v), and a two-sided coverage satisfies (i)–(v) when \(|\partial U|=0\), because \(S\not\subset U\) and \(S\subset\overline U\) force \(S\) to meet \(\partial U\subset\{Mf\le t\}\).

**1.12 Daggers on Lemma 7.5 and Proposition 7.10.** Both are correct. Neither was among the blind statements, and neither is used by the second proof. Lemma 7.5 is used only in the first proof.

## 2. Bourgain's theorem: exact statement and use

Theorem 7.2 states that there is an absolute \(A_0\) with \(\|M_0g\|_2\le A_0\|g\|_2\) for every \(n\), every centrally symmetric convex body \(K\) and every \(g\in L^2\), where \(M_0\) is the centred operator over all dilates. I checked this against [DGM, Theorem 5.1] in the arXiv version 1602.02015. DGM state: "There exists a universal constant \(\kappa_2\) such that for every integer \(n\ge1\) and every symmetric convex body \(C\subset\mathbb R^n\), \(\|M_Cf\|_2\le\kappa_2\|f\|_2\)." Their \(M_C\) is the centred average of \(|f|\) over \(x+tC\) for all \(t>0\) (their (.M)). This is exactly the paper's statement, with no normalisation of \(C\).

The explicit "\(\kappa_2<2+137<140\)" is in DGM's second proof of Theorem 5.1, which supports "below 140 (†)". The \(GL(n)\) invariance argument in the paper is correct, including the Jacobians in the \(L^s\) norms.

Crossref confirms the [Bo86a] data: Amer. J. Math. 108 (1986), no. 6, from p. 1467, DOI 10.2307/2374532. DGM's reference list matches [Bo86a], [Bo86b], [Bo14], [Ca86], [St82] and [SS83]. I could not open the AJM abstract itself (JSTOR returned 403).

**Use.** Bourgain's theorem enters only through \(A_K\le A_0\) in Theorem E(b), Corollary 7.7 and the ‡ sentence of Remark 10.1. It bounds the overlap from above in Lemma 7.1 and is never used as a minorant (Remark 7.8(2)).

The \(L^s\) facts quoted after Theorem 7.2 are standard:

- \(s>\frac32\) for all bodies [Bo86b, Ca86];
- all \(s>1\) for balls [St82, SS83];
- all \(s>1\) for cubes [Bo14].

They are used only in the class statement.

## 3. Consistency of Theorem E, version-3 statements, open problem 5, title

- **Theorem E and Section 7.** Theorem E(a) is Theorem 7.6(a) with the factor 16. Theorem E(b) is the first part of Corollary 7.7, and E(c) is the remark after it. The abstract's formula and its \(\frac1{66A_0^2p^3}\) for every \(p>1\) match. (The abstract carries no markers anywhere, which follows the v3 precedent.)
- **Superseded v3 statements.** These are revised: the discussion after Theorem D (line 158, "Theorem E below removes this restriction"); Remark 6.8 (`rem:compare`, line 643, "there Theorem 7.6 gives a bound independent of \(n\)"); open problem 2, which now asks for the limit and the order in \(p\); and the end of Section 10 (line 969, "Theorem E itself applies only to \(\lambda=1\)").
- **Remaining issue.** Only the sentence after Theorem H (line 229) is inconsistent with open problem 5 (R6).
- **Open problem 5.** It agrees with Theorem D(c) (independent of \(n\) only for \(p<1+\lambda\)) and with Remark 7.8.
- **Title.** "dimension-free bounds for every \(p\)" is accurate for \(\lambda=1\) (Theorem E). "fractional covers touching the boundary" refers to Theorems B, C and D. The PDF metadata title matches.

## 4. The chain_2d numerical remark

I checked every number in the paragraph against `code/chain_2d_out.txt`:

- 26 levels with \(|U_t|\ge30\) cells;
- minimum sampled coverage \(0.6178>\kappa_2=0.6137\);
- \(\max\int\rho^2/|U_t|=1.257\);
- \(L^p\) ratios from \(1.4218\) to \(6.1579\);
- the two positive transport excesses, \(+0.0015\) and \(+0.0012\), at \(|U|=44\) and \(30\) cells.

The one exception is the "at least 4.35" claim, since the output prints \(4.346\) (R8).

**Attribution to the grid model.** `code_audit1_v4/chain_2d_transport_identity.py` replays `chain_2d.py` with the same random-number sequence. At each processed level it evaluates the exact transport identity \(Q=\int_U(\langle f\rangle_{S(c)}-t)\,dc\) by midpoint quadrature, which needs no Monte Carlo. It uses exact averages over continuum squares from the summed-area table and the same \(\delta\). Output (`chain_2d_transport_identity_out.txt`): "levels: 26; levels with MC excess > 0: 2; levels with identity Q > 0: 2; levels with some <f>_S(c) > t: 26".

- \(Q>0\) exactly at the two flagged levels (\(+0.00174\) and \(+0.00237\)), and \(Q\) agrees with the Monte Carlo excess elsewhere. So the excesses are not sampling error.
- On every level, some continuum squares \(S(c)\) have \(\langle f\rangle_{S(c)}>t\): between 7% and 74% of \(c\). The model takes \(M_1\) over grid-aligned squares only, so its \(U_t\) is smaller than the true level set, and the hypothesis \(\langle f\rangle_{S(c)}\le t\) of the continuum argument fails in the model.

The paper's attribution "to the grid model" is therefore accurate, and the section is labelled "evidence only". No claim depends on it.

## 5. Markers

- **Missing daggers.** R1–R4 add the three missing daggers and adjust the credits.
- **Existing markers.** These are consistent with the sources: † on Lemma 7.5 and Proposition 7.10; ∗ on the factors 1 and 2 in Theorem 7.6 and on the second proof; ∗ on the \(4A_0^2\) bound in Corollary 7.7; ∗ on the remark that \(|\partial U_t|=0\) can be dropped; † on "below 140".
- **Credits sentence.** "Both inequalities of Proposition 7.4 occur in its proof" is slightly loose but harmless; see the optional suggestions.
- **New ‡ sentence in Remark 10.1.** It reads: "this range becomes \(\lambda>2(1+x_p)^{-1/(np)}-1=1-\frac2{np}\log(1+x_p)+O(n^{-2})\)". It is correct:
  - \((\frac{1+\lambda}2)^{np}(1+x_p)>1\iff\lambda>2(1+x_p)^{-1/(np)}-1\);
  - the expansion error is \(O(n^{-2})\) for fixed \(p\). This is a Taylor expansion of \(\exp(-\log(1+x_p)/(np))\); the script checks it for \(n\in\{10,10^2,10^3,10^4\}\) and \(p\in\{1.5,2,10\}\) with \(A_0=140\), where \(n^2\cdot\)error is at most \(4.6\cdot10^{-12}\);
  - the substitution of Corollary 7.7 for [IJN] in Theorem H(a) is legitimate, because \(x_p\) depends only on \(p\).

  ‡ (new in the write-up) is the right marker.

## 6. Build and formalities

- **Build.** Four pdflatex passes in a fresh `/tmp/umd-audit1-v4-build`, on a copy identical to `main.tex`: 0 errors, 0 warnings, 0 undefined references or citations, 0 overfull or underfull boxes, no `??`, 32 pages. That is the page count of the committed `main.pdf`.
- **Author fields.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 49), and `pdfauthor={Curated by Paata Ivanisvili}` (line 6). The PDF metadata shows Author "Curated by Paata Ivanisvili".
- **Acknowledgment.** "This work was done with Grok Bot and Cursor agents." occurs exactly once (line 1010). "Grok" and "Cursor" occur nowhere else.
- **Other identifying information.** No e-mail addresses, no `\url`, no http(s) or www strings, and no affiliations. The only links are the two DOIs ([Bo86a], [DGM18]).

## 7. Bibliography

These entries were checked online through Crossref, arXiv and DGM's reference list:

- [Bo86a], [Bo86b], [Bo14], [Ca86], [St82], [SS83] and [DGM18] are correct.
- [Al18] is published (R7). Crossref also lists a one-page corrigendum, J. Math. Anal. Appl. 475 (2019), 641. It does not concern anything the paper uses, which is only the general mechanism.
- [Bj88] is correct but lacks the pages, 52–68 (DOI 10.1007/BFb0081242).
- [DGM18] lacks the pages, 1–198.

The last two are optional additions.

## 8. Optional suggestions (not required)

1. **Proposition 7.9, proof.** Replace "We claim that \(y\in B(c)\) for some \(c\in U\) if and only if" with "We claim that, for \(c\in\mathbb R^n\), \(c\in U\) and \(y\in B(c)\) if and only if". The "for some" quantifier does not fit the free variable \(c\) on the right.
2. **After Proposition 7.10.** "The hypothesis \(|\{Mf=t\}|=0\) is needed there only to construct that family" could say "only to verify (ii) for that family".
3. **Credits.** "Both inequalities of Proposition 7.4 occur in its proof" could be "follow in one line from steps of its proof". The blind's proof has the first inequality and the Hölder version, not the \(\Lambda\)-split second inequality verbatim.
4. **Open problem 2.** "By Proposition 7.10 it would follow" gives the gain inequality for \(f\in C_c^+\) and almost every \(t\), which suffices for the \(L^p\) bound. Adding "for \(f\in C_c^+\) and almost every \(t\)" would match the paragraph after Proposition 7.10.
5. **Notation.** `\pp^{1/p}-1` (line 831) renders as \(\frac p{p-1}^{1/p}\). `\big(\pp\big)^{1/p}-1` would be clearer.
6. **Spelling.** "centred" and "centered" are both used, for example "centred maximal operator" in the abstract and "centered operator" in Section 1. Pick one.
7. **Bibliography.** Add pages 52–68 to [Bj88] and 1–198 to [DGM18].
8. **Remark 7.8(1).** "Theorem 7.6 says nothing about \(M_\lambda\) for \(\lambda<1\)" could add "except through Theorem H(a) (Remark 10.1)", to match the ‡ sentence.

## 9. Scripts (`code_audit1_v4/`, each file < 1 MB)

- `section7_algebra_checks.py` and `section7_algebra_checks_out.txt`: symbolic and 30-digit checks of every algebraic step of Section 7 and of the Remark 10.1 threshold. Ends in `ALL OK`.
- `chain_2d_transport_identity.py` and `chain_2d_transport_identity_out.txt`: replay of `chain_2d.py` with the exact transport identity (27 s).
- `check_fixes.py` and `check_fixes_out.txt`: Old uniqueness for R1–R8, the fixed copy, the four-pass build and the log and PDF checks. Ends in `ALL OK`.

## Confirmation of revision 1

**Verdict: PASS.**

Checked files:

- `main.tex`, md5 `64708b39340e64ae2c0a954125f362c0`. It is identical to commit `43a7709c`.
- Working-tree `main.pdf`, md5 `dbb4bbfd27203ff420d66f277665b438`, 32 pages.
- The comparison base is commit `e1dc2e5b` (md5 `0282c9e2…`).

Script: `code_audit1_v4/confirm_rev1.py`. Its output, `confirm_rev1_out.txt`, ends in `ALL OK`. I ran no git write command. `main.pdf` differs from HEAD only because the PDF is held back, as the commit message says.

**(a) My fixes are in place.**

- R1–R6 and R8 are applied exactly. Each New string occurs exactly once in the new `main.tex`.
- R7 is in place in substance. The other auditor's R9 replaces the same Old string with a fuller entry. Crossref confirms its additions: DOI 10.1016/j.jmaa.2018.07.027, and the corrigendum in J. Math. Anal. Appl. 475 (2019), no. 1, 641 (DOI 10.1016/j.jmaa.2019.02.060).
- The two fixes the audits share are identical: audit 2's R7 equals my R5, and audit 2's R14 equals my R8. Audit 2's R1 has the same Old string as my R6, and the coordinator used my wording.

**(b) The other changes are correct.**

- **Remark 6.8.** It now cites Corollary 7.7. That is right: the bound independent of \(n\) comes from Corollary 7.7 (Theorem 7.6 with \(\kappa_n>\frac12\) and \(A_K\le A_0\)), not from Theorem 7.6 alone.
- **Credits sentence.** It is accurate. `blind_reconstruction_D.md` proves \(\kappa_n\int(f-\lambda)_+\le\int_U(f-\lambda)_+\rho_U\le\int_U(\lambda-f)_+\rho_U\) at line 127, in its proof of Theorem 7.6. It proves the tail bound \(\int_U(\rho_U-\Lambda)_+\le A^q|U|/\Lambda^{q-1}\) at lines 114–117 (its R1).
  - The first inequality of Proposition 7.4 follows from the first of these, since \((t-f)_+\le t\,\one_{U\setminus E}\) on \(U\).
  - The second inequality follows from the tail bound, since \(\rho\le\Lambda+(\rho-\Lambda)_+\).
- **cube_coverage.** "\(n\in\{1,2,3,5,10,20,40\}\)" matches `code/cube_coverage_out.txt`, where the centre value equals \(\kappa_n\) to 10 digits for exactly these \(n\).
- **check_r4_slab.** `code/check_r4_slab.txt` supports every number:
  - \(n=2\): maximum difference \(5.67\cdot10^{-4}\le6\cdot10^{-4}\);
  - \(n=3\), adaptive grid: maximum \(5.21\cdot10^{-5}\le6\cdot10^{-5}\);
  - \(n=3\), uniform grid: up to \(2.55\cdot10^{-2}\), that is, "about \(3\cdot10^{-2}\)";
  - outside the stated region: \(0.0206\) to \(0.0451\).
- **Proposition 7.9, quantifier.** "a point \(c\) satisfies \(c\in U\) and \(y\in B(c)\) if and only if …" is now correct, and the rest of the proof reads unchanged. It matches my optional suggestion 1 in substance.
- **Parentheses.** `(\frac p{p-1})^{1/p}-1` is correct, and matches my optional suggestion 5.
- **Bibliography.** Each entry agrees with Crossref:
  - [Bj88]: pages 52–68, DOI 10.1007/BFb0081242;
  - [DGM18]: pages 1–198;
  - [SS83]: DOI 10.1007/BF02384314, Ark. Mat. 21, pp. 259–269. Crossref gives the issue as "1-2", so dropping "no. 2" is right;
  - [Bo86a]: title "On High Dimensional Maximal Functions Associated to Convex Bodies".

**(c) Nothing else changed.** Applying exactly the 18 listed replacements to the `e1dc2e5b` text reproduces the new `main.tex` byte for byte. Each Old string occurred exactly once when applied. The replacements are:

- my R1–R6 and R8;
- audit 2's R9 in place of my R7;
- audit 2's R2–R6, R8 and R10–R13.

In total, 17 lines changed, and the file still has 1070 lines.

**(d) Build.** A fresh `/tmp/umd-audit1-v4-rev1-*` directory, with four pdflatex passes, all exiting 0:

- 0 errors, 0 warnings, 0 undefined references or citations, 0 overfull or underfull boxes;
- no `??`;
- 32 pages.

Its pdftotext output (176,948 characters) is identical to that of the working-tree `main.pdf`. pdfinfo Title, Author ("Curated by Paata Ivanisvili") and Pages agree.

## Confirmation of revision 2

**Verdict: PASS.**

Checked files:

- `main.tex`, md5 `421f239b68ff08be1600b5727804b26c`. It is identical to commit `a5faad62`.
- Working-tree `main.pdf`, md5 `d4542fce2e09b3e8b628a1c97562e606`, 32 pages.
- The comparison base is revision 1, commit `43a7709c` (md5 `64708b39…`).

Script: `code_audit1_v4/confirm_rev2.py`. Its output, `confirm_rev2_out.txt`, ends in `ALL OK`. I ran no git write command.

**The change is correct.** In my R6 sentence after Theorem H, "for fixed \(\lambda<1\)" now reads "for fixed \(\lambda\in(0,1)\)".

- The paper defines \(\lambda S\) for \(\lambda\in[0,1]\) (Section 1.1), so "\(\lambda<1\)" included \(\lambda=0\).
- At \(\lambda=0\) the question is not open for balls. By Section 1.2, \(\varepsilon^*_{\mathrm{ball}}(n,p,0)=0\) for \(p>\frac n{n-2}\). For any fixed \(p>1\) this holds for all large \(n\), so no bound independent of \(n\) exists at \(\lambda=0\).
- The new wording agrees with open problem 5 ("For fixed \(\lambda\in(0,1)\) and \(p\ge1+\lambda\)").

**Nothing else changed.** `git diff 43a7709c a5faad62` touches one line of `main.tex`. The Old string occurs exactly once in revision 1, the New string exactly once in revision 2, and revision 1 with this single replacement equals revision 2 byte for byte.

**Build.** A fresh `/tmp/umd-audit1-v4-rev2-*` directory, with four pdflatex passes, all exiting 0:

- 0 errors, 0 warnings, 0 undefined references or citations, 0 overfull or underfull boxes;
- no `??`;
- 32 pages.

Its pdftotext output (176,953 characters) is identical to that of the working-tree `main.pdf`, and contains "for fixed λ ∈ (0, 1) and p ≥ 1 + λ is open". pdfinfo Title, Author and Pages agree.
