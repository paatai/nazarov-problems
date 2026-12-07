# AUDIT_paper_2 — paper/sphere-skeletons (independent paper audit 2 of 2)

Status line: COMPLETE (2026-12-07, 20:13–20:50 UTC). Verdict: PASS WITH MINOR REVISIONS. There are eight required changes (R1–R8), all local fixes of wording, credit, citations or one proof step; no theorem changes. Audited version: `main.tex` md5 `5f52cbdcbf8932a19133e6c3e270a29b`, `main.pdf` 21 pages. The other paper audit was not read.

Sources used: `targets/ROLES.md`; `targets/sphere-skeletons/` (`NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`, run summaries `code_A/out/*.json`); `paper/sphere-skeletons/STATUS.md`, `main.tex`, `main.pdf`, `code/`. Third-party sources were downloaded to `/tmp` only. Scratch work is in `/tmp/audit2/`.

## Summary

- I checked every proof line by line and found no mathematical error in any numbered result. Every theorem, proposition, lemma and corollary is within the verified list. Lemma P is stated as Conjecture 3.1, and Corollary 3.2 is stated and used as conditional. Fixes F1–F6 of the hostile audit and the nondegeneracy correction of the blind reconstruction are applied.
- Of the 13 statements beyond the verified list, ten are valid as written. Three need a fix: the description of the literature in §1.4 (R1, R2), the flow-box step in the proof of Corollary 3.2 (R7), and the closing remark of §9 (R8).
- Citations: the bibliographic data are correct. Four citation problems need fixing: the credit for the refined zero bounds (R1), the cross-reference "(and the remark after it)" (R2), a pointer to Hatcher (R5) and one to Diestel (R6). In the same paragraph of §1.4, R3 corrects a misstatement: the critical points of the Platonic configurations are stagnation points of the vortex flow, not vortex equilibria.
- Numerics: both scripts in `code/` reproduce their committed outputs exactly, and an independent Monte Carlo agrees with Table 1. One sentence of §8 contradicts the run data: clustering produces fewer maxima, not more (R4).
- Build and hygiene: pass.

## Duty 1 — statements, proofs, verified list

Mapping to the claims ledger of `NOTE.md` §6 and the claim table of `audit_hostile.md`:

| paper | content | verified source | my verdict |
|---|---|---|---|
| Thm 1.4(a)–(c) | $S=N+M-2$; $K_A$ connected, faces = basins (open discs); area $4\pi/N$ | L1; hostile Thm 1(a)–(c); HPZ Prop. 1 for (c) | correct |
| Thm 1.4(d),(e) | isthmus ⇔ loop saddle; 2-edge cuts ⇔ parallel edges of $G_A$; degree-1 vertex, $\operatorname{Area}(D)=2\theta/N$ | L2; hostile Thm 1(d),(e) with F1, F2 | correct; F1 (the component $K''$) and F2 (distinct directions, Lemma 2.3(b)) applied |
| Thm 1.4(f) | loop components contain points of $A$; degree 2 ⇒ $N=2$; degree 3 ⇒ isthmus | L3 (degree clauses); first clause is a statement beyond the list (item 2) | correct |
| Prop 1.5 | a.e. configuration nondegenerate | L0a; Sun 2013 Thm 1.4 | correct (short direct proof also checked) |
| Prop 1.6 | realisation principle | L4 | correct |
| Conj 3.1, Cor 3.2 | no persistent saddle connection ⇒ a.e. Morse–Smale | L0b (conditional), F3 | stated as conjecture and conditional corollary; F3 applied (covering indexed by the connection); see R7 |
| Lemmas 2.1–2.5, 4.1–4.4 | formulas, linear part of $Y_A$, behaviour near $A$, limits of separatrices, sides of edges, graph structure | constructor_A §§0–2 as audited | correct |
| Thm 1.7(a),(b), Lemmas 5.1–5.2 | fixed-point formulation; $\det\operatorname{Hess}=\varphi_0^2(1-\lvert R'\rvert^2)$, $\operatorname{tr}=-2\varphi_0$ | L5; blind correction | correct, including $\infty\in A$ (F4); "nondegenerate" is in Thm 1.7(b) and Lemma 5.2, and Remark 5.3 gives the degenerate maximum |
| Thm 1.7(c), Lemma 5.4 | at most $2N-4$ nondegenerate maxima; $M\le2N-4$, $S\le3N-6$, $M+S\le5N-10$ | L5; hostile Thm 4 with F6 | correct; F6 (multiplicativity of local degrees, $g(\mathcal A_j)\subset\mathcal A_j$) applied |
| Thm 1.7(d), Lemmas 6.1–6.2, (7.1) | sharpness for $N=3,4,6,12$ | L5; constructor_A Lemma 3.3 | correct; Hessian values reproduced by `code/check_exact.py` |
| Thm 1.8(a),(b) | $\mathcal T_1$, $\mathcal T_2$ | L6 | correct |
| Thm 1.8(c) | figure-eight and theta realised; $\mathcal T_3$ within the six maps | L7 | correct (see item 8 below) |
| Thm 1.9 | dipoles, Platonic duals, petals, nested bouquets | L8 with F4, F5 | correct; F4 (zero at $\infty$) used in §§6–7; F5 (petals not nested) proved via sector adjacency and the zero rays |
| Conj 9.1, Q 9.3, Q 9.4 | open problems | L7′, L9 (conjecture), L10 (numerical) | posed as conjecture or question, not claimed |

Points checked in detail: the zero at $\infty$ in Lemma 5.1 ($\deg p=N-1$, leading term of $Np-zp'$ is $z^{N-1}$, $R(\infty)=0$, $\deg R=N-1$), and its use for $\{t,-t,\infty\}$ and for the petals. The petal computation: the root $\rho_0>\sqrt m$, $\max\rho^{m-2}(m-\rho^2)=2(m-2)^{(m-2)/2}$ at $\rho^2=m-2$, and $\lvert R'(s_k)\rvert=\rho_0^2-m+1$. Non-nesting of petals. Lemma 5.4 (immediate basins, Fatou, local degrees, Riemann–Hurwitz). Lemma 5.5 (regular value, winding $-1$ at infinity and $-k_p$ at poles, $n_+-n_-=n-1$). The Liouville argument in Thm 1.4(f), using $X_A=-\nabla_SU_A$ with $\operatorname{div}_SX_A=N/2$ off $A$. The nested-bouquet order via $\Theta_k$.

## Duty 2 — the 13 statements beyond the verified list (`STATUS.md`)

1. Lemma 2.3(b), arrival directions via the polar ODE: VALID. The equation for $\varphi(r)$ has a right side that is real-analytic and bounded on $[-r_0,r_0]\times\mathbb R$, so solutions exist, are unique and depend continuously on $\varphi_0$. This gives the homeomorphism from $\partial D_i$ to the circle of directions.
2. Thm 1.4(f), first clause: VALID. A component $\Omega$ of $S^2\setminus\overline{e_s}$ is flow-invariant. If it contained no point of $A$, the flow would be complete on $\overline\Omega$, would map $\Omega$ injectively into itself, and would multiply areas by $e^{Nt/2}$, which is impossible.
3. Corollary 3.2, written proof (including the CFL03 citation and the $N\le2$ remark): VALID WITH A FIX (R7). The citation of CFL03 is accurate (see Duty 3), and the paper first moves the saddle to the origin and its eigenlines to the axes, as Theorem 1.1 there requires. The $N\le2$ remark is correct. The gap: after perturbing $A$, the square $\mathcal B$ is no longer a flow box in the paper's sense. Orbits of $Y_A$ through points of $\Sigma$ near its ends can leave $\mathcal B$ through a side parallel to the orbits, so "after crossing $\Sigma$ it leaves $\mathcal B$ through the exit side" is not justified for them. Shrinking $\Sigma$ to a compact arc in the interior of $\mathcal B$ repairs this.
4. Remark 5.3 (degenerate maximum): VALID. By hand: $\operatorname{Re}\log(1-2z^2-3z^4)=-2\operatorname{Re}z^2-5\operatorname{Re}z^4+O(\lvert z\rvert^6)$ and $-2\log(1+\lvert z\rvert^2)=-2\lvert z\rvert^2+\lvert z\rvert^4+O(\lvert z\rvert^6)$, and the sum is $-4x^2-4x^4+32x^2y^2-4y^4+O(\lvert z\rvert^6)$. The script reproduces $t^4(-4x^4+32x^2y^2-4y^4)-4t^2x^2$, together with $R(0)=0$ and $R'(0)=-1$. For $\lvert y\rvert\le1/4$, $-4x^2+32x^2y^2\le-2x^2$, so the bound $-x^2-2y^4$ holds for small $z\ne0$.
5. Lemma 5.5 (winding count): VALID; see Duty 1.
6. Remark 5.6(a),(c): VALID. Part (a) applies LSL15 Theorem 1.1 exactly as stated there (at most $3(n-1)$ zeros with $\lvert r'\rvert>1$ and at most $2(n-1)$ with $\lvert r'\rvert\le1$). Part (c) is Euler's formula for simple plane graphs. For credit, see R1 and optional O4.
7. Antipodal pairs are not Morse–Smale: VALID. For $A=\{1,-1\}$, $R(z)=-z$, so every point of the imaginary axis is critical. The critical points are not isolated, hence degenerate, and $A$ is not Morse–Smale.
8. Six-map case analysis, Figure 1, `six_maps.py`: VALID. The rerun output is identical to the committed one. My own enumeration agrees: one map with $M=1$ and five with $M=2$, with (vertex degrees; face lengths) $(4;1,1,2)$, $(3,3;2,2,2)$, $(2,4;1,2,3)$, $(3,3;1,1,4)$, $(1,5;1,1,4)$, $(1,5;1,2,3)$. Figure 1 matches. One trivial step is omitted: the two faces of the figure-eight bounded by one loop are equivalent (optional O5).
9. Petals, adjacency of ends via the $2m$ invariant sectors: VALID. That the other loops lie outside each petal follows from adjacency, together with the facts that $C_j\setminus\{0\}$ is connected, disjoint from $C_k$ and contains $s_j$ on a ray that lies in the component containing $\infty$.
10. Nested bouquet, cyclic order via $\Theta_k$: VALID. The wording of Theorem 1.9(d) could be made unambiguous (optional O8).
11. Statements of §1.4: the LSL description needs a fix (R1, R2). The rest is acceptable. The Kid99 statements agree with the hostile audit's reading of the thesis (L9 of `audit_hostile.md`): Proposition 4.1 gives at most $(N-1)^2+1$ stagnation points and 1, 3 or 5 for three vortices. I could not re-read the thesis because the university library returned HTTP 403. The CGS18 phrase is an acceptable paraphrase (optional O1).
12. Remark 1.3(a),(b): VALID. Reflections preserve the uniform law and map $K_A$ onto $K_{gA}$, so the realised oriented types are closed under mirror images. Part (b) is Proposition 1.6.
13. §9: Remark 9.2 VALID (its parenthetical undersells it, optional O6). Discussion after Question 9.3 VALID (degree 1 is omitted, optional O7). Question 9.4 VALID. The closing remark needs a fix (R8): the skeleton is defined only for Morse–Smale configurations (Definition 1.2, Remark 1.3(b)), and almost sure Morse–Smale is the open problem of §9. So "the average degree of the vertices of $K_A$ tends to infinity in probability" needs the qualifier. The probabilistic content is correct: $P(2(N+M-2)/M\le L)\le\mathbb E[M](L-2)/(2(N-2))\to0$ by HPZ Theorem 4.

## Duty 3 — citations and bibliographic data

- NSV07 Questions 12.5 and 12.6: the quotation is verbatim, compared with `data/src/P037/section12.tex` and the PDF (printed pages 50–51).
- HPZ21 (arXiv:1704.08238v2 source): the §1.1 quotation is verbatim. Proposition 1 holds for any $n$ distinct points. Theorem 4 is $n/(C\log n)\le\mathbb E[N]\le Cn/\log n$. Their proof of Proposition 1 uses Liouville's theorem, so "like theirs, is based on Liouville's formula" is correct.
- Sun15 (arXiv:1303.5349) Theorem 1.4: correct; Prop 1.5 is a special case.
- CGS18 Theorem 2: stated in terms of the components $\rho_m$ of the state in the basis adapted to $n_0$. It is equivalent to the paper's criterion ($2\lvert c_2\rvert<N\lvert c_0\rvert$ ⇔ $\sqrt{2s-1}\rho_{s-2}<\sqrt s\rho_s$).
- KhN06 (arXiv:math/0401188 and the published text): Theorem 1 ($\le5n-5$) is correct. **Proposition 1 already gives at most $2n-2$ zeros with $\lvert r'\rvert\le1$, and the proof of their Main Lemma gives at most $3n-3$ zeros with $\lvert r'\rvert>1$ for regular $r$.** Their proof applies Fatou's theorem to the holomorphic second iterate $Q$.
- LSL15: Theorem 1.1 is as quoted in Remark 5.6(a). LSL write that "the first part of this theorem was already stated in [KhN06, Theorem 1 and Proposition 1]", and that their proof "avoids a subtle inaccuracy" concerning regularity, that is, zeros with $\lvert r'\rvert=1$. The paper's sentence ("gave a new proof … and stated the refined bounds") credits the refined bounds to the wrong paper: R1. The reference "(and the remark after it)" points to the paragraph after Theorem 1.7, which LSL do not imply (it contains the degenerate-maximum example). What LSL imply is Remark 5.6(a): R2.
- Kid99: title, degree and year confirmed through the adviser's CV (Ph.D., Aerospace Engineering, USC, 1999). For the content, see item 11 above. KiN00: correct.
- Milnor, 3rd edition, Theorem 8.6: this is Fatou's theorem (the immediate basin of an attracting cycle contains a critical point), confirmed by several independent citing sources. Lemma 5.4 applies it to $Q$ of degree $n^2\ge4$.
- CFL03 (preprint copy): Theorem 1.1 assumes $F_\lambda(0)=0$ and a splitting independent of $\lambda$. Remark 1 says that if $F$ is analytic in both variables, the invariant manifold is analytic in both variables. This is correctly cited and correctly prepared (the change of coordinates is in the text).
- Hatcher, Proposition 2B.1: part (b) gives the Jordan curve theorem (two components). Neither the proposition nor the text after it nor the §2.B exercises state that every point of $Z$ lies on the boundary of both components. The clause follows from part (a) in three lines: R5.
- Diestel, 5th edition: Lemma 4.2.2 is as in (P3). Theorem 4.2.9 is Euler's formula for **connected** plane graphs, $n-m+\ell=2$, not $V-E+F=1+c$. The paper applies Euler's formula only to connected multigraphs ($\Gamma$ in the proof of Theorem 1.4(e), and $\Theta_k$ in §7): R6.
- Mohar–Thomassen §3.2 contains the rotation principle (Theorem 3.2.4), with the Euler-genus criterion for the sphere. Confirmed through two citing sources; the book itself was not accessed.
- Palis–de Melo, Chapter 2 (Hartman–Grobman, stable manifold theorem) and Chapter 4 (Morse–Smale stability): correct. Peixoto 1962: correct.
- Bibliographic data checked against Crossref: HPZ21 (49(1), 287–321), KhN06 (134(4), 1077–1085), LSL15 (15(3), 439–448), CGS18 (51(16), 165202), Sun15 (25(1), 269–280), KiN00 (140(1–2), 95–125), Pei62 (1(2), 101–120), NSV07 (17(3), 887–935), CFL03 (52(2), 329–360). All correct. Book data (Diestel, Hatcher, Milnor, Mohar–Thomassen, Palis–de Melo) are correct. The project papers Iva1 and Iva3 have the required author line and their correct titles.

## Duty 4 — novelty

Consistent with `audit_hostile.md` §4. The paper says that $(N-1)^2+1$ (Kidambi) already gives $5N-10$ for $N=3,4$. It credits HPZ for Theorem 1.4(c), Sun for Proposition 1.5, CGS18 for the local criterion and Peixoto for Proposition 1.6, and calls Theorem 1.4(a) and Theorem 1.8(a),(b) direct or elementary. It claims only "as far as we can tell" novelty for Theorem 1.7(c) with $N\ge5$, Theorem 1.4(f), Theorem 1.8(c) and Theorem 1.9, and it flags that the Platonic critical points may be in the point-vortex literature. No overclaim, except that the credit for the refined bounds must go to Khavinson–Neumann (R1). "A sharp linear bound" in §1.1 is acceptable but could say where it is attained (optional O3).

## Duty 5 — code and numerics

- `code/check_exact.py` rerun (5 min 24 s): output identical to `code/check_exact.txt`. The values match the paper: tetrahedron edge-midpoint eigenvalues $-\sqrt3-1$, $\sqrt3-1$, face $-1$; octahedron $-4$, $1$, face $-3/2$; icosahedron $-\tfrac{11\sqrt5}{5}-3$, $\tfrac{11\sqrt5}{5}-3$, face $-3$; Remark 5.3; the $N=3$ family; the dipole $N=5$, $r=1/2$; petals $\lvert R'(\rho_0)\rvert=\rho_0^2-m+1$. One output line is printed unsimplified (optional O9).
- `code/six_maps.py` rerun: output identical to `code/six_maps.txt`.
- Table 1 agrees with the constructor's run summaries (`code_A/out/u3–u8.json`): histograms, sample counts, rejected counts 0, 0, 1, 1, 40, 63 (the $N=5$ rejection is a clustered sample, `c5.json`), and no loop saddles. The second-program counts and the best-$M$ row agree with `audit_hostile.md` §3. Only $N=4,6,12$ reach $2N-4$.
- Independent Monte Carlo with my own code (critical points from $R^*(R(z))=z$, Newton polishing, classification by $\lvert R'\rvert$; uniform samples, seeds 11, 12 and 21; scripts in `/tmp/audit2/mc/`). For $N=3$: $M=2$ in 881 of 20000 samples (paper: 833, a difference of about 1.2 standard deviations), with no rejections. For $N=4$: $\{1:18209,\,2:1771,\,3:17,\,4:3\}$ (paper: $\{1:18214,\,2:1766,\,3:16,\,4:4\}$), with no rejections. For $N=5$: $M\ge2$ in 440 of 2988 accepted out of 3000 samples, that is 14.7% (paper: 14.0%). This is evidence, not proof.
- Error in §8: "clustering produces more maxima" is contradicted by the data. The clustered runs `code_A/out/c3.json`, `c4.json`, `c5.json` give $M\ge2$ in 1 of 10000, 113 of 10000 and 280 of 9999 accepted samples for $N=3,4,5$, against 833 of 20000, 1786 of 20000 and 2104 of 15000 uniform samples. The second program points the same way: with 30% clustered samples it found $M\ge2$ in 80 of 3000 ($N=3$) and 123 of 2000 ($N=4$), below the uniform rates. My own clustered sample was inconclusive because my double-precision root finder rejected most clustered configurations, so I do not use it. See R4.

## Duty 6 — build and hygiene: PASS

- Three `pdflatex` passes in a scratch copy: exit code 0. The final pass has no LaTeX, package or pdfTeX warnings, no overfull or underfull boxes, and no undefined references or citations. 21 pages.
- The rebuilt PDF has extracted text identical to the committed `main.pdf`; the binaries differ only in 58 bytes of dates and document ID. The `main.tex` md5 matches.
- PDF metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty. `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` renders uncapitalised.
- The required acknowledgment sentence is present verbatim as the only text of the Acknowledgments, directly before `\begin{thebibliography}`. No other company, lab, product or agent name occurs in `main.tex` or in the PDF text.

## Duty 7 — writing quality

The paper is clear and well organised. Definitions precede use, proofs are complete, and the conditional status of Corollary 3.2 and of the open problems is stated each time. A scan of the PDF text found no doubled words or common misspellings. The paragraph "Relation to known results" (§1.4) is long and dense. After R1–R3 it is accurate, and splitting it after the Kidambi sentence would help, but this is optional. Smaller wording points are in O1–O8.

## Required changes (exact replacement text; each old string occurs exactly once in `main.tex`)

All replacements R1–R8 and O1–O8 were applied together to a scratch copy (`/tmp/audit2/patched/`). Each old string occurred exactly once, and the patched paper compiles in three passes without warnings (21 pages).

**R1 (§1.4, credit for the refined bounds).** Replace (the old string starts with the semicolon after $z\mapsto\overline{r(z)}$)

```tex
; Luce, S\`ete and Liesen~\cite{LSL15} gave a new proof, which handles the zeros with $|r'|=1$ carefully, and stated the refined bounds of at most $2n-2$ zeros with $|r'|\le1$ and at most $3n-3$ zeros with $|r'|>1$.
```

by

```tex
. They also proved that at most $2n-2$ of these zeros satisfy $|r'|\le1$~\cite[Proposition~1]{KhN06}, and their proof gives at most $3n-3$ zeros with $|r'|>1$ when no zero has $|r'|=1$. Luce, S\`ete and Liesen~\cite[Theorem~1.1]{LSL15} gave a new proof, which avoids an inaccuracy in the original treatment of zeros with $|r'|=1$, and stated the bound of at most $3n-3$ zeros with $|r'|>1$ for every $r$.
```

**R2 (§1.4, cross-reference).** Replace `(and the remark after it)` by `(and, for every configuration, the bounds in Remark~\ref{rem:general}(a))`.

**R3 (§1.4, Platonic configurations).** Replace

```tex
The critical points of the Platonic configurations are equilibria of identical vortices and may be known in the point-vortex literature, which we have not searched exhaustively.
```

by

```tex
The Platonic configurations are equilibria of identical point vortices, and their stagnation points, which are the critical points of $U_A$, may be known in the point-vortex literature, which we have not searched exhaustively.
```

**R4 (§8, clustering).** Replace

```tex
a random subset of a uniform sample is shrunk towards one of its points; clustering produces more maxima.
```

by

```tex
a random subset of a uniform sample is shrunk towards one of its points. Clustered samples have fewer maxima than uniform ones; for instance, for $N=5$ the first program found $M\ge2$ in $280$ of $9999$ accepted clustered samples and in $2104$ of $15000$ uniform samples.
```

**R5 ((P1), Hatcher).** Replace

```tex
and every point of $Z$ lies on the boundary of both~\cite[Proposition~2B.1]{Hat02}.
```

by

```tex
and every point of $Z$ lies on the boundary of both. The first statement is~\cite[Proposition~2B.1(b)]{Hat02}. The second follows from~\cite[Proposition~2B.1(a)]{Hat02}: if a point $q\in Z$ had a neighbourhood $O$ disjoint from a component $W$ of $S^2\setminus Z$, then for an open arc $\beta\subset Z\cap O$ containing $q$ the set $S^2\setminus(Z\setminus\beta)$ would be connected, but $W$ would be a nonempty, proper, open and closed subset of it.
```

**R6 ((P3), Diestel).** Replace

```tex
Euler's formula $V-E+F=1+c$ holds for a multigraph embedded in $S^2$ with $V$ vertices, $E$ edges, $F$ faces and $c$ components~\cite[Theorem~4.2.9]{Die17}.
```

by

```tex
Euler's formula $V-E+F=2$ holds for a connected multigraph embedded in $S^2$ with $V$ vertices, $E$ edges and $F$ faces~\cite[Theorem~4.2.9]{Die17}.
```

and, in the proof of Theorem 1.4(e), replace `it has $1+1-3+3=2$ faces` by `it has $2-3+3=2$ faces`.

**R7 (proof of Corollary 3.2, flow box).** Replace

```tex
By continuity, for $A$ in a small connected neighbourhood $\mathcal V_1\subset\mathcal V$ of $A_1$, the square $\mathcal B$ is a flow box for $Y_A$ with the same transversal $\Sigma$, $U_A<U_A(q)-\eta/2$ on the exit side and $U_A>U_A(q)-\eta/2$ on $\Sigma$.
```

by

```tex
Shrinking $\Sigma$, we may assume that it is a compact arc in the interior of $\mathcal B$ with $q$ in its relative interior. By continuity, for $A$ in a small connected neighbourhood $\mathcal V_1\subset\mathcal V$ of $A_1$, every orbit of $Y_A$ through a point of $\Sigma$ crosses $\Sigma$ transversally and then leaves $\mathcal B$ through the exit side without meeting $\Sigma$ again, $U_A<U_A(q)-\eta/2$ on the exit side, and $U_A>U_A(q)-\eta/2$ on $\Sigma$.
```

The next sentence ("Then an orbit of $Y_A$ crosses $\Sigma$ at most once: …") stays as it is.

**R8 (§9, closing remark).** Replace

```tex
By Markov's inequality, the average degree $2S/M=2(N+M-2)/M$ of the vertices of $K_A$ therefore tends to infinity in probability as $N\to\infty$.
```

by

```tex
By Markov's inequality, $2(N+M-2)/M$, which is the average degree $2S/M$ of the vertices of $K_A$ when $A$ is Morse--Smale, therefore tends to infinity in probability as $N\to\infty$.
```

## Optional changes

- **O1 (§1.4, CGS18).** Replace `an equivalent local criterion for maxima, in terms of the coefficients of the Majorana polynomial, appears` by `an equivalent local criterion for maxima, stated in terms of the components of the spin state in the basis adapted to the point (equivalently, the leading coefficients of the Majorana polynomial in a chart centred at the point), appears`.
- **O2 (§1.4, method of Khavinson–Neumann).** Replace `by applying Fatou's theorem to the anti-holomorphic map $z\mapsto\overline{r(z)}$` by `by applying Fatou's theorem to the second iterate of the anti-holomorphic map $z\mapsto\overline{r(z)}$`.
- **O3 (§1.1).** Replace `a sharp linear bound on the number of its vertices and edges` by `a linear bound on the number of its vertices and edges that is attained for $N=3,4,6,12$`.
- **O4 (Remark 5.6(a), credit).** Replace `Theorem~1.1 of~\cite{LSL15} states that` by `Theorem~1.1 of~\cite{LSL15}, which gives a corrected proof of bounds of Khavinson and Neumann~\cite{KhN06}, states that`.
- **O5 (six maps, case $k=1$ with two loops).** Replace `if it is bounded by one loop, it has one corner.` by `if it is bounded by one loop, it has one corner, and the two faces bounded by one loop are exchanged by a homeomorphism that swaps the loops.`
- **O6 (Remark 9.2).** Replace `(Theorem~\ref{thm:structure}(f) gives $k\ge1$ for loops)` by `($k\ge1$ because a component of $S^2\setminus C$ is a nonempty open set and $K_A$ has empty interior; for loops this is also Theorem~\ref{thm:structure}(f))`.
- **O7 (after Question 9.3).** Replace `(a vertex of degree $2$ without a loop is cut off by its two edges,` by `(a vertex of degree $1$ is cut off by an isthmus, a vertex of degree $2$ without a loop is cut off by its two edges,`.
- **O8 (Theorem 1.9(d)).** Replace `the two ends of $C_k$ are separated at the vertex exactly by the ends of $C_1,\dots,C_{k-1}$` by `one of the two arcs into which the two ends of $C_k$ cut the cyclic order at the vertex contains exactly the ends of $C_1,\dots,C_{k-1}$`.
- **O9 (`code/check_exact.py`, cosmetic).** The line for $i y_0$ in the $N=3$ family prints `I*(-sqrt(2 - 3*t**2) + conjugate(sqrt(2 - 3*t**2)))` instead of `0`. Declaring `t` positive with $t^2<2/3$, or simplifying with that assumption, would print `0`.

Final verdict: PASS WITH MINOR REVISIONS — required changes R1–R8 (exact text above); optional changes O1–O9.

## Re-review (round 1)

Checked on 2026-12-07 at 21:00 UTC. Pre-round source `/tmp/ss_before_rev.tex` (md5 `5f52cbdcbf8932a19133e6c3e270a29b`); new `main.tex` md5 `3851a49defb7aaf65a716a345df516d3`, `main.pdf` md5 `e79b5b8604f8082e5cddf3437ef22ce3`. The other paper audit was not read.

- Diff: exactly 11 source lines changed (69, 151, 232, 334, 336, 384, 387, 478, 516, 698, 753), all listed in `REVISIONS.md` Round 1. Nothing else changed.
- My R2, R3, R4, R5, R6 (including "$2-3+3=2$") and R8 are inserted verbatim.
- §1.4 merge (my R1 with the other audit's R5): correct. The two Khavinson–Neumann sentences are my R1. The account of the gap agrees with Luce–Sète–Liesen's own description: in part (2) of the Main Lemma, regularity of $r(z)-\bar z$ is assumed to carry over to $1/r(1/w)-\bar w$, which can have a zero with derivative of modulus 1. A minor, non-blocking point: the pointer "[LSL15, Theorem~1.1]" fits the new proof and the stated bound; the gap itself is discussed in LSL's introduction.
- Corollary 3.2 merge (the other audit's R2 with my R7): correct, and stronger than my R7. Taking $\Sigma$ to be a compact real-analytic arc makes the crossing points $u(A),v(A)$, and hence $\Delta$, real-analytic in $A$; the earlier smooth $\Sigma$ did not give this, and I had missed it. Transversality for $A$ near $A_1$ and the exit through the exit side without meeting $\Sigma$ again give "an orbit crosses $\Sigma$ at most once", since $U_A$ decreases along orbits.
- The other audit's R1 ("if and only if" in Theorem 1.7(b) and Lemma 5.2) is correct: a nondegenerate critical point is a maximum or a saddle, and the trace is negative, so $\det>0$ means a maximum and $\det<0$ a saddle. The remark that "nondegenerate" cannot be dropped stays correct.
- The other audit's R3 (the paragraph after Corollary 3.2 replacing the first-variation expectation) is accurate and agrees with the failed first-order Melnikov route in the claims ledger (L11).
- The other audit's R4 ("Proposition~4.3 of~\cite{Kid99} … nondegenerate stagnation points for three vortices") is consistent with the hostile audit's report of the three-vortex counts. I could not check the proposition number myself: the thesis is not accessible from here (the library returns 403 or an empty page).
- The other audit's O1 ("a linear bound …, attained for $N=3,4,6,12$") is fine.
- Build: three `pdflatex` passes in a scratch copy (`/tmp/audit2/rr1/build`), exit code 0. The final pass has no LaTeX or package warnings, no undefined references, and no overfull or underfull boxes in any pass. 21 pages.
- The committed PDF matches the source: the rebuilt PDF has identical extracted text and the same size (493143 bytes), and the 64 differing bytes are only `/CreationDate`, `/ModDate` and the trailer `/ID`.
- Unchanged: metadata (Author "Curated by Paata Ivanisvili", empty Creator and Producer), the author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and the required acknowledgment sentence as the only text directly before `\begin{thebibliography}`. No other company, lab, product or agent name occurs in the source.

Re-review verdict (round 1): PASS.

## Re-review (round 2)

Checked on 2026-12-07 at 21:06 UTC. Pre-round source `/tmp/ss_before_r2.tex` (md5 `3851a49defb7aaf65a716a345df516d3`, the round-1 source); new `main.tex` md5 `7f1e0d2d97ff5b2b4bcfe9795b0962e6`, `main.pdf` md5 `9057780d406a64a4547025e7fa73d496`.

- Diff: the only change is in §1.4 (line 232), "when no zero has $|r'|=1$." → "when no zero has $|r'|=1$ and $r(\infty)\ne\infty$.", as listed in `REVISIONS.md` Round 2.
- The amendment is accurate. For $r=p/q$ in lowest terms, $r(\infty)\ne\infty$ means $\deg p\le\deg q=n$. In that case all $n$ poles are finite and $r$ is bounded near $\infty$, so for regular $f=r-\bar z$ the winding on a large circle is $-1$. The argument principle then gives $n_+-n_-=n-1$, and with $n_-\le2n-2$ this yields $n_+\le3n-3$; Luce–Sète–Liesen's Step 1 reproduces this. Only the case $\deg p>\deg q$ uses $w=1/z$. There the new zero $w=0$ of $1/r(1/w)-\bar w$ can be singular although $f$ is regular, as in their example $z+1/z-\bar z$, which is the gap described in the next sentence. The stated condition is sufficient, if slightly conservative, and the sentence is consistent with the parenthetical that follows it.
- Build: three `pdflatex` passes in a scratch copy, exit code 0. The final pass has no warnings and no undefined references, and no pass has overfull or underfull boxes. 21 pages.
- The committed PDF matches the source: the rebuilt PDF has identical extracted text and the same size (493109 bytes), and the 68 differing bytes are only `/CreationDate`, `/ModDate` and the trailer `/ID`.
- Unchanged: metadata (Author "Curated by Paata Ivanisvili", empty Creator and Producer), the author line, and the required acknowledgment sentence directly before the bibliography.

Re-review verdict (round 2): PASS.
