Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (no fatal issue, no major issue, 12 minor and 3 cosmetic issues; all replacements tested)
Paper: `n054_paper3_audit_version/main.tex`, md5 54105e503672922cfa33724787060087, draft 0.9, 34 pages (N054, third paper).
Paper auditor 1, 30 December 2026, begun 23:18 PT; last save 23:53 PT. The report of the other auditor was not opened.

# Paper audit 1 of the third paper on N054

## Statements

Every proof was derived again; "new" = proof named as new in STATUS.md.

| Statement | Page | Result |
|---|---|---|
| Theorem 1.1 (disc), Lemmas 3.1-3.4, Prop. 3.5, 3.6, Prop. 4.1, Cor. 4.2 | 2, 9-12 | VALID |
| Lemma 4.3 (strip), Lemma 4.4 (no crossing), Lemma 4.5 (contraction), Prop. 4.6 - new | 12-13 | VALID |
| Theorem 1.2 (one atom), Remark 4.7, Prop. 4.8 | 2, 14-15 | VALID |
| Theorem 1.3 (a), (b), (c) (Section 5) | 3, 15 | VALID |
| Facts (F1)-(F8) against [I], [II] | 6-7 | agree; (F8) VALID WITH FIX (issue 7) |
| Lemma 2.2, balance point (2.8) | 8 | VALID |
| Lemma 6.2, Prop. 6.3, Lemma 6.4 | 16-18 | VALID |
| Lemma 7.1 (generating function) - new | 18 | VALID |
| Theorem 1.4, Lemma 7.2, Prop. 7.3, Section 7.4 (kernel identity (7.10)) - new | 3, 18-20 | VALID |
| Remarks 7.4, 7.5 | 21 | VALID |
| Remark 7.6 | 21 | credit: issue 12 |
| Theorem 1.5 (Section 8.1) | 3-4, 21 | VALID |
| Theorem 1.6 (Section 8.3) - new | 4, 22-24 | VALID WITH FIX (issues 8, 9: two sentences) |
| Lemma 9.1, Lemma 9.2, index instead of (P) - new | 25-26 | VALID; list of uses of (P): issue 10 |
| Theorem 1.7 (a), (b), (c), Lemma 9.3 | 4, 26 | VALID |
| Prop. 9.4, finite tests for supports that are not compact | 27 | VALID |
| Lemma 10.1 (occurrence) - new | 27-28 | VALID |
| Lemma 10.2, Theorem 1.8(a) | 4, 28-29 | VALID |
| Prop. 10.3 (Goluzin) | 29 | VALID (also numerically) |
| Theorem 1.8(b) | 4, 29-30 | VALID WITH FIX (issue 6: Y = {x_0} has to be in the statement) |
| Prop. 10.4 | 30 | VALID |
| Theorem 11.1, Lemmas 11.2, 11.3, Example 11.4 | 31-32 | VALID |
| Prop. 11.5 (free discs) - new | 33 | VALID |
| Abstract, Introduction (no second reader before) | 1-6 | wording and credits: issues 1-6, 11, 12b |

## Issues

No fatal and no major issue. 12 minor issues (1 to 12, some of them in parts a, b, c) and 3 cosmetic ones (13 to 15). Every "Old" text occurs exactly once in main.tex (md5 54105e50...); with all replacements a scratch copy compiles without warnings, 34 pages.

**1a. (minor) Abstract, main.tex l. 73.** The answer is given for connected surfaces; for several components there is only Section 11.
Old:
```
and we give an answer if the point masses are isolated points of the support.
```
New:
```
and we give an answer for connected surfaces if the point masses are isolated points of the support.
```

**1b. (minor) Abstract, main.tex l. 73.** Theorem 1.4 needs that ALL ends are isolated; if the total mass is not 0, the point oo is an end, and it is isolated only if the support is bounded.
Old:
```
For any number of point masses, if the support has area zero, there is such an embedding if and only if
```
New:
```
For any number of point masses, if the support has area zero and, in the case of a total mass different from zero, is bounded, there is such an embedding if and only if
```

**1c. (minor) Abstract, main.tex l. 73.** "For all surfaces the existence is a Borel condition" is not proved (Theorem 1.6: connected surfaces, all ends isolated), and the relative clause does not say what [N054, Theorem 3] says.
Old:
```
For all surfaces the existence is a Borel condition, which is not true if infinitely many point masses are not isolated.
```
New:
```
If all ends of the surface are isolated, the existence is a Borel condition; in general, with infinitely many point masses that are not isolated, it is not.
```

**2. (minor) Section 1.1, first paragraph, main.tex l. 85.** The question should be quoted literally, as in [I]; and the measures of Melnikov, Poltoratski and Volberg have no atoms (this matters in a paper on atoms).
Old:
```
Jaye and Nazarov \cite[Section~1.2]{JN} write about the non-negative solutions that their full characterization is still unknown, and for complex measures Melnikov, Poltoratski and Volberg \cite{MPV} ask for a full description.
```
New:
```
``The full characterization of them is still unknown'', write Jaye and Nazarov about the non-negative solutions \cite[Section~1.2]{JN}; atoms are not excluded there. For complex measures without atoms Melnikov, Poltoratski and Volberg write that ``[a] full description \dots\ remains an open problem'' \cite[Section~1]{MPV}.
```

**3. (minor) Section 1.4, main.tex l. 219.** Theorem 1.6 is also among "the results above", but Section 9 proves Theorems 1.1 to 1.5 for the double (combs have their own Theorem 1.7(c)).
Old:
```
because one of the flows has closed orbits, but the results above hold for it.
```
New:
```
because one of the flows has closed orbits, but Theorems~\ref{thm:disc} to~\ref{thm:all} hold for it.
```

**4. (minor) Section 1.6, main.tex l. 245.** Proposition 11.5 is proved only for components with a connected open part.
Old:
```
These conditions can be tested by finite systems for every single component (Proposition~\ref{prop:freedisc}).
```
New:
```
For a component whose open part $\Xo$ is connected these conditions can be tested by finite systems (Proposition~\ref{prop:freedisc}).
```

**5a. (minor) Section 1.7, main.tex l. 248.** Too strong: if $(G_N)$ with $(B_\infty)$ has no solution for one end $x_0$, another end may be sent to $\infty$, or none. The text after Theorem 1.4 says it correctly ("of this kind").
Old:
```
If one of these systems has no solution, this is a finite proof that there is no balanced embedding.
```
New:
```
If one of these systems has no solution, this is a finite proof that there is no balanced embedding of the corresponding kind.
```

**5b. (minor) Section 1.7, main.tex l. 250.** Theorem 11.1(b) is a (partial) result for any numbers of ends.
Old:
```
we have a result only if all components are almost everywhere open and at most one of them has infinitely many ends.
```
New:
```
we have a complete answer in terms of the single components only if all components are almost everywhere open and at most one of them has infinitely many ends.
```

**6. (minor) Theorem 1.8(b), main.tex l. 238.** $(G_N)$ depends on the choice of $Y$ in Section 7.1. The proof takes $Y=\{x_0\}$; the statement has to say this. With $Y=\{x_0\}$ the open part must be connected; the surfaces in the proof have this property.
Old:
```
\item[(b)] For no $N$ the solvability of the one system $(G_N)$ with \eqref{eq:Binf} implies for all surfaces as in Theorem~\textup{\ref{thm:systems}} with exactly two ends that there is
```
New:
```
\item[(b)] Let $(G_N)$ be formed with $Y=\{x_0\}$ \textup{(}Section~\textup{\ref{ss:jets})}. For no $N$ the solvability of the one system $(G_N)$ with \eqref{eq:Binf} implies for all surfaces as in Theorem~\textup{\ref{thm:systems}} with exactly two ends and with a connected open part $\Xo$ that there is
```

**7. (minor) Section 2.2, (F8), main.tex l. 309.** Here $(M,\iota)$ is connected; a solution whose surface has several components does not arise in this way.
Old:
```
All solutions off their atoms arise in this way, up to a factor $e^{i\theta}$ \cite[Theorem~1.2]{I}.
```
New:
```
All solutions off their atoms whose surface is connected arise in this way, up to a factor $e^{i\theta}$ \cite[Theorem~1.2]{I}.
```

**8a. (minor) Section 8.3, "Random polygons" (used in (D2)), main.tex l. 875.** For almost all $(y,y')$ there is a polygon from $y$ to $y'$, but the number of its sides is not bounded (the graphs in [II, Section 3.1] have countably many types). With a fixed number of sides the data (D2) need not exist, and $\cS_2\subset\cP_2$ would not follow. The rest of the proof does not change.
Old:
```
At the beginning and at the end of the polygon we also allow the constant time $0$, if the law of $x_i$ has a density.
```
New:
```
At the beginning and at the end of the polygon we also allow the constant time $0$, if the law of $x_i$ has a density. The number of the sides and their directions may depend on $\om$; then $\Om$ is divided into at most countably many measurable parts on which they are constant, and the conditions are required on every part.
```

**8b. (minor) Section 8.3, (D3), main.tex l. 890.** With 8a the number of the sides has to be bounded in (D3), so that the right side is a bounded functional; the families of [II] have this property.
Old:
```
The $u_i$ are given by closed random polygons for which the densities of the laws and the times are bounded,
```
New:
```
The $u_i$ are given by closed random polygons for which the number of the sides, the densities of the laws and the times are bounded,
```

**9. (minor) Section 8.3, after (D1), main.tex l. 881.** In (N) also the jumps of the rest, and of parts $j'>i$ (the sets $V_{k,j'}$ need not be small uniformly in $j'$), can lie in $\{|q_j|<1/i\}$, $j\le i$. So the bound $C_j$ in (D1) does not follow as it is written.
Old:
```
We take $A^{k_i}$ with $k_i\ge k(i,j)$ for all $j\le i$ and add the parts $j>i$ to the rest, whose variation still tends to $0$, since $\sum_{j>i}C_j\to0$.
```
New:
```
We choose $J_i\ge i$ with $\sum_{j>J_i}C_j\le2^{-i}$, and we take $A^{k_i}$ with $k_i\ge k(i,j)$ for all $j\le J_i$ and with a rest whose variation is $\le2^{-i}$. For $j\le i$ the jumps in $\{|q_j|<1/i\}$ belong to the part $j$, to the rest or to parts with numbers $>J_i$; so their variation is at most $C_j+2^{1-i}$, and we replace $C_j$ by $C_j+2^{1-j}$. All other jumps have a variation that tends to $0$, since $\sum_{j>i}C_j\to0$.
```

**10. (minor) Section 9.1, "What replaces (P)", main.tex l. 982.** The list is not complete: the proof of Lemma 2.2(c), and with it that of Lemma 6.2, uses that orbits are injective in $X$, which is false for the orbits of $\psi$ in $M_c$. The argument needs only short pieces.
Old:
```
we have used (P) only through (F1), (F6), and in the remark after Definition~\ref{def:isolated}, which is replaced by the explicit coordinates in Lemma~\ref{lem:double}.
```
New:
```
we have used (P) only through (F1), (F6), in the remark after Definition~\ref{def:isolated}, which is replaced by the explicit coordinates in Lemma~\ref{lem:double}, and in the proofs of Lemmas~\ref{lem:isolated}(c) and~\ref{lem:open}, where it is enough that short pieces of the orbits are injective in $X$; this is true for $M_c$.
```

**11. (minor) Section 1.9, "Univalent functions", main.tex l. 272.** Credit. By the review JFM 63.0291.01, and by an earlier audit in the target folder (audit_hostile_E_2.md, Step 8), explicit formulas with elliptic functions for the outside of a circle are already in [Go1] (1937).
Old:
```
The disc for the unit disc and two points is in \cite{Go2};
```
New:
```
The disc for the unit disc and two points is in \cite{Go2}, and explicit formulas with elliptic integrals for the outside of a circle are already in \cite{Go1};
```

**12a. (minor) Remark 7.6, main.tex l. 851.** Credit. Grunsky (1939) has necessary and sufficient conditions of this kind also for multiply connected domains (review JFM 65.0339.04; [BeS, Section 9] says the same). And [BeS, Section 9], which I opened, proves the sufficiency exactly by the way of Section 7.4: the inequalities give the analytic continuation of the kernel $\varphi'(z)\varphi'(\zeta)(\varphi(z)-\varphi(\zeta))^{-2}$ to the whole domain, "which shows that ... except for $z=\zeta$ we never have $\varphi(z)=\varphi(\zeta)$". This has to be said. For Burbea the reviews name an improvement of the inequalities for general domains, not the sufficiency.
Old:
```
they are the inequalities of Grunsky \cite{Gr} for $\{|z|>1\}$ and of Bergman and Schiffer \cite{BeS} for domains of finite connectivity; see also Nehari \cite{Ne}. That such inequalities are sufficient for a function to be univalent is classical for these domains, and for general domains see Burbea \cite{Bu}.
```
New:
```
they are the inequalities of Grunsky \cite{Gr} for $\{|z|>1\}$ and for domains of finite connectivity, for the latter in the form of Bergman and Schiffer \cite{BeS}; see also Nehari \cite{Ne}. That such inequalities are sufficient for a function to be univalent is classical for these domains. The proof in Section~\ref{ss:sufficient}, by the analytic continuation of the kernel $f'(x)f'(y)(f(x)-f(y))^{-2}$, follows \cite[Section~9]{BeS}. For inequalities of this kind in general domains see Burbea \cite{Bu}.
```

**12b. (minor) Section 1.8, on Theorem 1.4, main.tex l. 261.** The same credit at the place where the identity is announced.
Old:
```
This identity implies that $f$ is injective, and it does not matter whether the open part is connected.
```
New:
```
This identity implies that $f$ is injective, and it does not matter whether the open part is connected. For domains of finite connectivity this way of proof is due to Bergman and Schiffer \cite[Section~9]{BeS}.
```

**13. (cosmetic) Section 11, second paragraph, main.tex l. 1142.** Reference for the countably many components.
Old:
```
the \emph{components} $M_i$, $i\in I$, with $\mu(M_i)>0$; every
```
New:
```
the \emph{components} $M_i$, $i\in I$, with $\mu(M_i)>0$ \cite[Lemma~3.3]{II}; every
```

**14. (cosmetic) Preamble, main.tex l. 6.** pdfTeX reports the destination equation.7.5 five times: the links to $(G_N)$, $(B_\infty)$, $(B)$ (own tags) and to (7.5) lead to one place.
Old:
```
\usepackage[hidelinks]{hyperref}
```
New:
```
\usepackage[hidelinks,hypertexnames=false]{hyperref}
```

**15a. (cosmetic) Preamble, main.tex l. 58.** Unused.
Old:
```
\DeclareMathOperator{\Var}{Var}
```
New:
```
(delete the line)
```

**15b. (cosmetic) Preamble, main.tex l. 60.** Unused.
Old:
```
\DeclareMathOperator{\Res}{Res}
```
New:
```
(delete the line)
```

**15c. (cosmetic) Section 4.2, first paragraph, main.tex l. 504.** Language.
Old:
```
allows to treat all of them at the same time.
```
New:
```
allows us to treat all of them at the same time.
```

## Runs and own computations

| Run | Result |
|---|---|
| `code/check_generating.py` of the paper | same output as `check_generating.txt` (exact symmetry; error of the order 3) |
| (G_N) for X = {\|z\|>1}, Y = {oo}: matrix l[r_A(T)]_l for t = z+e/z+d/z^2, N = 10 | symmetric; largest singular value 0.50, 0.52, 0.92, 0.91 for univalent t (the last two are boundary cases: 0.978, 0.976 for N = 40), 2.59 for z+1.1/z; for z+0.2/z+0.41/z^2, just not univalent, 0.97 for N = 10 and 1.09, 1.22, 1.37 for N = 20, 30, 40: Grunsky's inequality |
| (G_N) for the disc, x_0 = 0, second end x_1 = r (0.3, 0.6), Y = {x_0}, with the functionals at x_1 and their Gram matrix; 600 random univalent f, N = 1, 2, 4, 6 | norm at most 1, values up to 1.000000 (worst case with 50 digits: 0.9999999998); 1.77 and 1.45 (N = 6) for two functions that are not univalent |
| Identity (4.1), theta = 0, disc with ends 0 and r, 18 functions f = 1/z+ez, \|e\| <= 1, with the omitted ellipse | both sides equal to 1e-7 or better |
| (4.3) for the same surface: \|oint P dIm Q\| = pi R | 15 digits, r = 0.2, 0.5, 0.8; the boundary curve of S+lambda K is simple (Prop. 4.6) |
| Prop. 10.3: 180000 random univalent f with f(0) = oo (Pick maps), r = 0.3, 0.5, 0.8 | max \|c-centre\|/radius = 1.00000, never larger; ascent reaches the right end up to 3e-4, 1.3e-3, 2.6e-2 |
| Prop. 10.3 against Goluzin's inequality in the form [AH, (1.3)] | equal, 12 digits, r = 0.2, 0.45, 0.8; I_1, I_3 to 1e-24 |
| Lemma 10.2(b) with Loewner's formulas, t_0 = 5 | Re(a_3 - 5a_2^2/6) = 1.00009079985952 = 1+2e^{-10} |
| Remark in Section 4.4: range of c_0c_1/kappa, disc with ends 0 and 1/2 (30 Pick maps, 16 directions) | widths between 1.848 (real direction) and 2.006 (imaginary direction): not a disc |
| All replacements of the section "Issues" applied to a scratch copy | every old text occurs once; no warning, 34 pages |

By hand: all expansions, signs and constants in (2.8), (3.4), (3.5), (4.1)-(4.3), (6.1)-(6.4), (7.3), (7.8)-(7.10), (8.1), Lemma 9.1, Lemma 9.3, (9.1), (10.1)-(10.4), Lemma 11.2, Example 11.4, (11.2), (11.3); the numbers of zeros of the quadratic differentials (2 in Section 4.4, 3 and 0 in Section 10.4).

## Novelty, credit, references

**Sources opened and compared:** [JN] (arXiv:1409.8556, Section 1.2), [MPV] (arXiv:0704.0621, Section 1), [AH] (arXiv:math/0406347), [BeS] (numdam), [I] and [II] (versions 1.0, md5 4c799aa8..., 94f0c1fc...), [Co] (version 1.2, also the version with the dated notes; same numbering), sheet N054 (newest version). By reviews only (zbMATH/JFM): [Go1] 63.0291.01, [Gro] 57.0402.01 and 58.0365.01, [Gr] 65.0339.04, [FS] 59.0347.04, [Bu] Zbl 0596.30029, [Sh] Zbl 1119.30014. Not opened: [Go2], [Ne], [ON], [AhB], [Fe], [Ke], [BCR]. The bibliographic data of all articles agree with Crossref or zbMATH; title, authors and year of the three books are right, too.

**Quotations of [I], [II], [Co], [N054]:** all numbers of theorems, lemmas and sections were checked; they exist and say what is used, with the restriction in issue 7.

**The question of the source:** literal text in [JN, Section 1.2]: "The full characterization of them is still unknown" (measures are non-negative there; atoms are not excluded). [MPV, Section 1]: "A full description of this class and the (disjoint) class of reflectionless measures remains an open problem" (complex measures without atoms). See issue 2.

**Credits:** Theorem 1.1 for finitely connected plane domains: Goluzin 1937, confirmed by the review and by an earlier audit in the target folder that read Sections 7 to 10 of the paper. Prop. 10.3: the inequality of Goluzin (1943) as quoted in [AH, (1.3)] is the disc (10.4), compared to 12 digits; issue 11. Inequalities (G_N): Grunsky 1939 (also finite connectivity), Bergman and Schiffer 1951; the way of proof of Section 7.4 is that of [BeS, Section 9]; issues 12a, 12b.

**Short search** (Crossref, zbMATH, web; no proof of novelty): nothing found on balanced embeddings, on the question which surfaces carry solutions with atoms, or on a set of values (f''/2f')(p_j) that is not convex. For systems of functionals there is a large literature (for example D. V. Prokhorov, Math. USSR-Sb. 71 (1992), on the values f(z),...,f^(n)(z) at one point). The sentence "New are here, as far as we know, ... Our searches were short." is appropriate.

## Formal points

- main.tex md5 54105e503672922cfa33724787060087 as announced; a scratch compilation gives the same text as main.pdf, 34 pages; no undefined reference, no overfull box, no missing citation, every bibliography entry is cited; all fonts Type 1 and embedded.
- First page and pdfauthor: "Curated by Paata Ivanisvili". Sentence in the acknowledgments: "The proofs in this paper were generated using Grok Bot using Grok Build." No other name of a company or product, no e-mail address.
- Four warnings "destination with the same identifier equation.7.5" (issue 14); two unused operators (issue 15).
- Titles and versions of [I], [II], [Co], [N054] in the bibliography are right.

## Optional improvements

1. Theorem 1.2, last sentence: name one solution, "one of them is $Z_\lambda$ of Theorem 1.1(c) with $\lambda=-(p+p')/(p-p')$, if $p\ne p'$".
2. Section 4.4: give a number for the numerical remark, for example "for the unit disc with the ends $0$ and $\frac12$ its width is about $1.85$ in the real and $2.01$ in the imaginary direction".
3. Section 11, after the proof of Theorem 11.1: the newest sheet states (Theorem 4(g)) that components with infinitely many ends can hinder one another. If that part has its audits, replace "one has to expect that the components influence each other" by "the components can influence each other \cite[Theorem~4(g)]{N054}".
4. Proof of Lemma 4.4: after "The measure of $Y_x$ tends to $0$ as $\kappa\to0$" add "[it is at most $4l\kappa$, by (S2) and (S4)]".
5. End of the proof of Lemma 7.1: "For $y=y'$ the sum in (7.3) is holomorphic near $(0,0)$, as a power series that converges for some $u,v\ne0$; so it is symmetric, too."
6. Remark 7.6: inequalities of this kind on finite Riemann surfaces are in M. Schiffer and D. C. Spencer, Functionals of Finite Riemann Surfaces, Princeton 1954 (quoted by V. Singh, Ann. Acad. Sci. Fenn. A I 310 (1962)).
7. Section 1.8, "the classical problem of the first coefficient": a reference would help, H. Groetzsch, Ueber das Parallelschlitztheorem der konformen Abbildung schlichter Bereiche, Ber. Verh. Saechs. Akad. Wiss. Leipzig 84 (1932), 15-36 (the disc of the values a_1, also for infinite connectivity; review JFM 58.0364.02).
8. Theorem 1.4: one sentence for the reader who thinks of measures: "the end $\infty$ is isolated if and only if the support is bounded".
9. STATUS.md says that Goluzin 1937 was not read; an earlier audit in the target folder (audit_hostile_E_2.md, Step 8) did read Sections 7 to 10.
10. Title: the question is stated by Jaye and Nazarov (and, for complex measures, by Melnikov, Poltoratski and Volberg); "in a question of Jaye and Nazarov" would be exact.

## Sections (log)

**23:20 Sections 1 (theorems 1.1, 1.2), 2, 3, 4.1 read line by line (main.tex l.78-500).** Definitions compared with [I, Section 2] and the statements quoted from [I] (Theorems 1.2, 1.4, Lemmas 4.1, 4.4, Prop. 3.1, 3.2).
Section 2: isolated ends (Re m, Im m not 0), Lemma 2.2(a)-(c), value -mc/alpha of the force, balance point in both cases, agrees with [I, Theorem 1.4]. VALID.
Section 3: Lemma 3.1 (index of (0,oo) equal for all Z in E), 3.2, 3.3 (Poincare for odd functions, density), 3.4 (k divergence free, ik = grad Phi, Phi odd), Prop. 3.5, (3.5), Prop. 3.6 (translation invariance of a finite signed measure; Z_theta(x_0) = oo by the lift of a small loop). VALID.
Section 4.1: (4.1) recomputed with all signs; Corollary 4.2 (delta real, >= 0; uniqueness on the boundary). VALID.

**23:23 Section 2.2 compared with the sources; Sections 4.2, 4.3, 4.4, 5 read line by line (l.503-635).** (F1)-(F5) compared with the text of [II] (Theorem 1.1, Lemmas 4.2, 6.2, 7.3, proof in Section 6.2) and [I] (Prop. 3.1, 3.2, Theorem 1.2): agree; (F4) for general sequences follows from the proof of [II, Lemma 6.2] with h=1. (F8): "All solutions off their atoms arise in this way" holds for solutions with a connected surface only (minor wording).
Section 4.2, new proof: Lemma 4.3 (windows at s_0=0, N=10; Fubini with length >= r in B(z,2r); case 4r >= diam), Lemma 4.4 (mean over the rotations of the n-th roots of unity, n*area(N_r) -> 0, Fatou, then (F2) for the fixed embedding zeta_{lambda(y)}^{-2}), Lemma 4.5 (sign constant along orbits, connected cover), Prop. 4.6 (Lipschitz map k, conformal derivative, area formula). All VALID. No gap found.
Proof of Theorem 1.2: omitted area (pi/2)R(1-|lambda|^2) recomputed, derivative -1/pi int mu w^{-3} and w^{-4} recomputed. VALID. Prop. 4.8 VALID. Section 5 (Theorem 1.3) VALID.

**23:25 Sections 6 and 7 read line by line (l.636-853).**
Prop. 6.3: all boundary terms, signs and the symmetry (6.1), the area identity (6.2) recomputed: VALID. Lemmas 6.2, 6.4 VALID.
Lemma 7.1: rederived (residues at the pole of r and at H=w; symmetry because the series is holomorphic at (0,0)): VALID. The program code/check_generating.py was run, output identical with the .txt file (symmetric; order 3).
Section 7.2: equivalence of (G_N) with a positive semidefinite hermitian form (scaling argument) VALID; Lemma 7.2 (B_infty), (B) VALID; truncation orders 2N+1 sufficient.
Theorem 1.4, sufficiency: Steps 1-5 checked, in particular the well defined antilinear map T, the symmetry of Gamma, the expansion (7.9), the limit of Laurent coefficients, components with constant f. VALID, no gap found.
Own test (X = {|z|>1}, where (G_N) must be Grunsky's inequality): matrix symmetric, largest singular value 0.50, 0.52, 0.92, 0.91 for univalent t = z+e/z+d/z^2 and 2.59 for z+1.1/z; agrees.

**23:26 Section 8 and Theorems 1.4-1.6 read line by line.** Section 8.1: both directions VALID (density in (F4) by total energy, Mazur, closed graph). Section 8.3: data (D1)-(D5) checked one by one; constant in (8.1) from the area theorem recomputed (2*pi/rho^2 + 2*int + 2*int); the negation of (D5) gives a balanced embedding by Theorem 1.3; every isolated end is in the list (flux argument); (D3) is bounded by Cauchy's inequality; P_1, P_2 analytic and disjoint. Theorem 1.6 VALID. The restriction that S_iso is not shown to be Borel is stated.

**23:28 Section 9 read line by line and compared with paper [Co] (same version as in the repository, main.tex 82d35071...).** Quoted statements [Co, Def. 1.1, 1.2, Theorems 1.4, 1.5, Prop. 1.8, 1.11, 3.5, 12.1, 13.8, Lemmas 3.1, 3.2, 9.2] exist with these numbers and say what is used.
Lemma 9.1: (S1)-(S4) along phi (fold: s' = s + 2(H(w)-H_0), levels equal) and along psi (dL singular, |D_r| = o(r), delta for closed orbits in (S2)), connectedness, residues m_j and -m, (N): VALID. Lemma 9.2 VALID. "What replaces (P)": index = signed number of crossings: VALID (finitely many crossings in X, differentiability at typical crossing points, injectivity along orbits). Lemma 9.3: k(a) recomputed: VALID. Theorem 1.7(a)-(c) VALID. Prop. 9.4: k_0 >= -L_1, factor 2: VALID; finite tests for non compact support VALID.

**23:28 Use of (P) in [I], [II] checked for Section 9.** [I, Section 4] says "Condition (P) is not used" (Theorem 1.2(a), so (F8)); [I, Prop. 3.1, 3.2] and [II, Lemma 7.3] are stated for every flat surface with a half-turn; the proofs of [II, Lemma 3.3] and [II, Lemma 6.2] use (S) and connectedness only. The text after Lemma 9.2 is right, up to a small omission (issue 10).

**23:29 Section 11 read line by line (second reading of a part that had none).** Theorem 11.1 (a), (b), Lemma 11.2 (constants r/2, r/3, r/6, 36/r^2; linear system for lambda recomputed), Lemma 11.3, Example 11.4 (Pick function: f = r z + 2r(1-r) z^2 + ..., ratio 2(1-r)): VALID. Prop. 11.5: B_delta is a hermitian form in A, w_0 bounded by A = q_0^{-2}, comparison (11.3) for all polynomials, Runge with H and a closed disc in f(X^o): VALID.
Small remark: that the invariant sets are unions of countably many components is [II, Lemma 3.3]; no reference is given.

**23:32 Section 10 read line by line; own numerical test.** Lemma 10.1 (new proof F = h F_0): signs at the folds, simple poles at the midpoints, |nu_Gamma| = |F||dz|/pi, cut-off estimate C(sum|E_i| + N kappa), (10.3), orbits stay in compact sets, (10.2): VALID. Lemma 10.2 (b_1 = -a_2/2, b_3 = -a_3/2 + 3a_2^2/8, 6b_3 + b_1^2 = -3(a_3 - 5a_2^2/6), exponent 10): VALID. Theorem 1.8(a): expansion of p_j c_j(f) recomputed: VALID.
Prop. 10.3: eta, kappa and 2 kappa = (3-4E/K)/(r(1-r^2)) recomputed; integrals I_1, I_3 checked to 1e-24. Own test (goluzin_test.py): 180000 random univalent f with f(0)=oo (compositions of Pick maps): max |c - centre|/radius = 1.00000 for r = 0.3, 0.5, 0.8, never larger; ascent reaches the right end (-2.9962 of -2.9959; -1.2868 of -1.2854; 1.506 of 1.532). VALID.
Theorem 1.8(b): coefficients of (G_N) in C(r, pi, L)[c, conj c], definability, monodromy, formula for dK/dl: VALID, with Y = {x_0} (this choice is made in the proof, but not in the statement). Prop. 10.4 VALID; counts of zeros (3 and 0; 2 in Section 4.4) recomputed.

**23:33 Introduction, abstract, literature section compared with the sources.** Opened: [JN] arXiv:1409.8556 (Section 1.2: "The full characterization of them is still unknown", measures there are non-negative and may have atoms), [MPV] arXiv:0704.0621 (Section 1: "A full description of this class ... remains an open problem", for complex measures WITHOUT atoms), sheet N054 (newest version: Theorem 3(a) agrees with the sentence on the Borel condition; Theorem 4 agrees with Theorems 1.1-1.8 of the paper; the interval of the example in the sheet is the one of Prop. 10.3 after the automorphism (r-z)/(1-rz), recomputed), [I], [II], [Co].

**23:35 Credits for Theorem 1.1 checked by the reviews in zbMATH/JFM (originals not opened).** JFM 63.0291.01 (Goluzin 1937): exact ranges of a_1 (parallel slit maps) and, "durch geeignete Transformationen", of f''(z)/f'(z) and f(z), for finitely connected domains; the transformations "operieren mit Quadratwurzeln"; so the sentence on [Go1] is supported. The review adds that explicit formulas are given for the exterior of the unit circle, with elliptic functions; so the case of Prop. 10.3 seems to be in [Go1] already, not only in [Go2] (Minor issue). JFM 57.0402.01, 58.0365.01 (Groetzsch, Verschiebung I, II): discs for w(z_1), log w(z_1), auxiliary map branched at z_1 and oo (0 and z_1); bibliographic data right.

**23:36 References.** Crossref/zbMATH: all bibliographic data of [AH], [AhB], [BeS], [Bu], [FS], [Gr], [Gro], [Go1], [Go2], [JN], [MPV], [Ne], [ON], [Sh] agree. [AH] opened (arXiv:math/0406347): Goluzin's inequality of 1943 as quoted there is the disc of Prop. 10.3 (with F(z)=f(1/z), zF''/F' = -2-2rc; compared for r = 0.2, 0.45, 0.8, 12 digits). An earlier audit in the target folder (audit_hostile_E_2.md, Step 8) did read Goluzin 1937, Sections 7-10, and confirms the credit for Theorem 1.1, and that the outside of a circle with elliptic integrals is there, too. Not opened by me: [Go1], [Go2], [Gro], [BeS], [Bu], [Gr], [Ne], [ON], [Sh], [Ke], [BCR], [Fe], [FS], [AhB].

**23:39 Own test of the numerical remark in Section 4.4** (twoatoms_test.py; disc with the ends 0 and r = 1/2, 30 Pick maps, L-BFGS, 16 directions): widths of the range of c_0c_1/kappa between 1.848 (real direction; right end 20/9 from f = 1/z+z) and 2.006 (imaginary direction); so it is not a disc. The remark is confirmed; the paper gives no number and no program for it (optional improvement).

**23:41 Credits for the inequalities (G_N).** JFM 65.0339.04 (review of Grunsky 1939): necessary AND sufficient conditions for |z|>1, and "Aehnliche Bedingungen ergeben sich fuer die schlichte Abbildung mehrfach zusammenhaengender Gebiete". So Remark 7.6 should not give the case of finite connectivity to Bergman and Schiffer alone (minor issue). The reviews of Burbea 1985 (Zbl 0596.30029) mention an improvement of the inequalities for general domains, not the sufficiency (minor issue). JFM 59.0347.04 (Fekete-Szegoe): max|b_5| = 1/2 + e^{-2/3}, which is the formula used in Lemma 10.2 for mu = 1/4; consistent.
Use of (P): the injectivity of orbits is also used in Lemma 2.2(c) and, through it, in Lemma 6.2; the list in Section 9.1 omits this (harmless; text proposed).

**23:42 Two small points in Section 8.3 found on a second reading.** (1) The graphs of [II, Section 3.1] have countably many types with different numbers of sides; for almost all (y,y') there is a polygon, but no bound for the number of its sides. So in (D2) the number of the sides must be allowed to depend on omega; the definition of a random polygon does not say this. The rest of the proof is not affected. (2) In (D1) the jumps of the "rest" may lie in {|q_j|<1/k}, too; so C_j has to be replaced by C_j + 2^{-j} and k_i has to be so large that the rest is at most 2^{-i}. Both are minor.

**23:45 Statement table and list of issues saved; all replacements tested.** Second pass over the new proofs (4.2, 7, 8.3, 9.1, 10.1, 11.5) begun.

**23:47 [BeS] opened (numdam, CM_1951__8__205_0).** Section 9 gives "a new and shorter proof" of the sufficiency of Grunsky's conditions for finitely connected domains: they imply that U(z,zeta) = phi'(z)phi'(zeta)/(phi(z)-phi(zeta))^2 - 1/(z-zeta)^2 has an analytic continuation to B x B, so phi never takes a value twice. This is the idea of Section 7.4 (kernel identity). The paper does not claim the idea as new, but it does not name the source; issue 12a, 12b. A generalization of the inequalities to finite Riemann surfaces is in Schiffer and Spencer, Functionals of Finite Riemann Surfaces, 1954 (quoted by V. Singh, Ann. Acad. Sci. Fenn. 310 (1962), p. 1; the book was not opened).

**23:48 Own tests of Section 4.1 and (4.3).** area_test.py: identity (4.1), theta = 0, disc with the ends 0 and r, Z from f = 1/z + e z, |e| <= 1, with the area of the omitted ellipse: 18 cases, both sides agree to 1e-7 or better (this checks the factor 2 pi, the sign and the term a(Z)). omitted_test.py: |oint P dIm Q| = pi R to 15 digits for r = 0.2, 0.5, 0.8, that is (4.3); the boundary curve of S+lambda K is simple, so Prop. 4.6 is confirmed there.

**23:51 Own test of (G_N) with a second end** (GN_test.py; disc, x_0 = 0, x_1 = r = 0.3 and 0.6, Y = {x_0}, functionals [g]_{x_0,l}, g(r)-g(0), g'(r), g''(r)/2 with their Gram matrix): for 600 random univalent f with f(0)=oo the norm of the form is at most 1 for N = 1, 2, 4, 6, with values up to 1.000000 (one group, r = 0.3 and N = 6, is badly conditioned: 1.02 in double precision; the worst case repeated with 50 digits gives 0.9999999998); for 1/z+1.1z and 1/z+0.3z+0.45z^2, which are not univalent, it is > 1 (1.77 and 1.45 for N = 6). This confirms (6.1), (6.2), (7.3) and the form of (G_N), including S_A at the points of E_N.

**23:53 Second pass finished** (new proofs in 4.2, 7, 8.3, 9.1, 10.1, 11.5 read again with the question "what is assumed silently?"). Result: only the two points in the data (D1), (D2), (D3) of Section 8.3 (issues 8a, 8b, 9), the list of the uses of (P) (issue 10) and the choice of Y in Theorem 1.8(b) (issue 6). All replacements were applied to a scratch copy and compiled: no warning, 34 pages. The paper folder was not changed.
