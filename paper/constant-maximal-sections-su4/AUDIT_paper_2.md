Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 3. Cosmetic: 4 (one of them on the sheet). All theorems, lemmas and corollaries are true as printed, and the proof of Theorem 1.1 is complete and does not need a computer. The fixes concern one sentence of the abstract, two older facts that the introduction does not tell, and the origin of Corollary 1.4.

Read: `EX/integration/n110v2/paper/constant-maximal-sections-su4/main.tex`, md5 47dbb2680d9e5c6b8767df95b68f2486, and main.pdf, 10 pages; sheet N110 of the same folder, items (xvi), (xvii) and the changed paragraphs. Audit 2, started 2026-12-30 10:21 PT, finished 2026-12-30 10:35 PT. I did not open the report of auditor 1, and I did not use code/check_identities.py.

# N110, paper audit 2: "Convex bodies with SU(4)-symmetry, constant maximal sections and constant projections"

## 1. Table of the statements

| statement | verdict | what was done |
|---|---|---|
| Section 2.1, (2.1), (2.2), ΔΠ = 0 | VALID | own exact computation; W = W(D₃), chamber X > Y > |Z|; tr x³ = 3XYZ, so symmetric means XYZ = 0 |
| Section 2.2, (2.3), Lemma 2.4 | VALID | 0 is an inner point, the normal lies in 𝔱, densities ρ¹⁴ and ρ², Π² of degree 12 |
| Lemma 2.5 (Harish-Chandra) | VALID | constant 1!2!3! = 12, polynomials of degree ≤ 5; tested with φ = t⁸ and |t| by Haar sampling |
| Section 2.3, (2.6), Lemmas 2.7, 2.8 | VALID | slices; even part of μ, μ ≤ 2c₂σ/κ₁₄; Brunn–Minkowski |
| Lemma 3.2 | VALID | second-order zero on |X| = |Y|, V locally Lipschitz, div V = ΠΔΥ♯ |
| Lemma 3.3 | VALID | perspective of the strictly convex function 1/(t₁⋯t_k); case of equality |
| Proposition 3.4, (3.6)–(3.8) | VALID | by hand and by own exact computation; C¹ across Z = 0; equality; (3.5) tested for 1.6 million pairs, half of them near the walls |
| Lemma 3.9 | VALID | by hand and exactly: J = 64/63 − 26√2/105 = 0.66569; ∫g dσ = 3.92689 by an independent quadrature |
| Lemma 4.1, (4.2)–(4.4) | VALID | 6/5 = 12·24/240; jump 240; a₀,…,a₈ exactly; period π; (4.2) for the ball at 4 directions, 12 digits |
| Theorem 1.1 (Section 5), Corollary 1.2 | VALID | all four steps; see section 3 below |
| Theorem 1.3 (Section 6) | VALID | types A, D (odd), E₆, multiplicities, dimensions 9, 24, 27, 25, 45, 42, 78; factors with −1 ∈ W; reduction to one factor |
| Corollary 1.4 | VALID | true; it does not need Theorem 1.1, issue 3 |
| Section 1.4, (1.5) | VALID | Cauchy's formula and the divergence theorem; a function that is concave on E is useless: right |
| Section 7 (1) | VALID | general γ: own exact computation; the Hankel determinant is γ(5γ−1)(5γ−2)/432, so 2/5 is the exact threshold; mean value positive for γ < 4.8288 |
| Section 7 (2), (3) | VALID; the local statement in (2) as far as described in section 3 | see section 3 below; issues 5, 6 are cosmetic |
| Sheet (xvi) | (a) and polar groups VALID; (b) as far as described in section 3 | both theorems, dimensions, proof in brief: agree with the paper; issue 7 is cosmetic |
| Sheet (xvii) | VALID | derived again: V_φ(u_β) = 2‖Q(β)‖², exponential type 2Λ/e, Bernstein, c′J₀(σ) > 0; the example has Λ = (e/2)j₀,₁ = 3.2685 |
| Sheet, changed paragraphs | VALID | summary, "How checked", "Still open", list of papers, references: correct |

## 2. Issues

Every old text occurs exactly once. The patched paper (10 pages) and the patched sheet (22 pages) build without warnings. The texts are in `n110_AUDIT_su4_2_code/issues.py`; `main_patched.tex` contains issues 1–6 and the optional sentence a.

### Issue 1 (minor)

**Place.** Abstract.

**What is wrong.** "The proof uses only directions for which it is known" is true for the sections only. The projections are used in all directions $u\in S(E)$: Theorem 1.1 assumes that $P_K$ is constant on all of $S(E)$, and Lemma 2.7 needs this.

constant-maximal-sections-su4/main.tex, line 44. Old:

```latex
The proof uses only directions for which it is known.
```

New:

```latex
For the sections, the proof uses only directions for which it is known.
```

### Issue 2 (minor)

**Place.** Section 1.1, last paragraph.

**What is wrong.** Two older facts are missing. (i) No body of revolution is a counterexample; this is the simplest consequence of the argument with the mirror hyperplane, and the paper does not say it. (ii) The last sentence mentions a centre of symmetry, but the reader is not told why it matters: with a centre of symmetry constant $P_K$ alone is sufficient, by the projection theorem of Aleksandrov. Both sentences are in the companion paper [Sym, Section 1.1].

constant-maximal-sections-su4/main.tex, line 62. Old:

```latex
So $c_1=c_2$, and $K$ is a ball. The bodies in this paper have in general neither a mirror hyperplane nor a centre of symmetry.
```

New:

```latex
So $c_1=c_2$, and $K$ is a ball. In particular no body of revolution is a counterexample. If $K$ has a centre of symmetry and $P_K$ is constant, then $K$ is a ball by Aleksandrov's projection theorem \cite[Theorem~3.3.6]{Gar06}. The bodies in this paper have in general neither a mirror hyperplane nor a centre of symmetry.
```

### Issue 3 (minor)

**Place.** Section 1.2, before Corollary 1.4.

**What is wrong.** Corollary 1.4 does not use the new Theorem 1.1, because $\dim E=15>8$. For $d\le8$ the only irreducible factors with $-1\notin W$ are $SO(3)$ (dimension 5) and $SU(3)$ (dimension 8), and all others are covered by [Sym, Theorem 1.1]. So the corollary follows from [Sym] and the classification. The paper should say so; otherwise the reader takes it for a consequence of the new theorem.

constant-maximal-sections-su4/main.tex, line 97. Old:

```latex
So Theorem~\ref{t:polar} has the following consequence.
```

New:

```latex
So Theorem~\ref{t:polar} has the following consequence. It does not need Theorem~\ref{t:main}: up to dimension $8$ the results of \cite{Sym} are sufficient.
```

### Issue 4 (cosmetic)

**Place.** Section 1.2, paragraph on polar actions, and References.

**What is wrong.** For reducible actions the product structure of the orbits is Theorem 4 of [Dad85], and the reducible polar representations are classified by Bergmann. $G$ itself need not be a product (Dadok's example: $Spin(7)$ on $\mathbb R^7\oplus\mathbb R^8$).

constant-maximal-sections-su4/main.tex, line 81. Old:

```latex
By a theorem of Dadok \cite[Proposition~6]{Dad85} there is a symmetric space
```

New:

```latex
By a theorem of Dadok \cite[Theorem~4 and Proposition~6]{Dad85} there is a symmetric space
```

constant-maximal-sections-su4/main.tex, line 81. Old:

```latex
they matter only up to isometries and up to their orbits.
```

New:

```latex
they matter only up to isometries and up to their orbits. The group $G$ itself need not be a product; the reducible polar representations are classified in \cite{Ber01}.
```

constant-maximal-sections-su4/main.tex, line 409. Old:

```latex
\bibitem[Bon26]{Bon26}
```

New:

```latex
\bibitem[Ber01]{Ber01}
I.~Bergmann, \emph{Reducible polar representations}, Manuscripta Math. \textbf{104} (2001), no.~3, 309--324.

\bibitem[Bon26]{Bon26}
```

### Issue 5 (cosmetic)

**Place.** Section 7, (2).

**What is wrong.** The local statement is a theorem without a proof in this paper. The sentence should have a reference and say so.

constant-maximal-sections-su4/main.tex, line 397. Old:

```latex
This method also shows that $K$ is $O(E)$-invariant if
```

New:

```latex
This method also shows, see \cite{N110} (we do not give the proof here), that $K$ is $O(E)$-invariant if
```

### Issue 6 (cosmetic)

**Place.** Section 7, (3).

**What is wrong.** There are partial results near the ball; [Sym, Section 1.3] lists them.

constant-maximal-sections-su4/main.tex, line 399. Old:

```latex
Bonnesen's question is open in every dimension $d\ge3$, also for bodies near the ball.
```

New:

```latex
Bonnesen's question is open in every dimension $d\ge3$, also for bodies near the ball; for partial results near the ball see \cite[Section~1.3]{Sym}.
```

### Issue 7 (cosmetic)

**Place.** Sheet N110, item (xvi), "What is excluded now, in short".

**What is wrong.** The same point as in issue 3.

problems/N110-…/problem.tex (n110v2), line 421. Old:

```latex
no counterexample is invariant under a non-trivial compact connected group with a polar action. In every
```

New:

```latex
no counterexample is invariant under a non-trivial compact connected group with a polar action; for this the results in (ix) are sufficient. In every
```

## 3. The points named in the task

**Identities.** `identities.py` (exact) and `numeric.py` are written without the program of the author. A first run of the test of (3.5) gave one positive value. It was an error of my difference quotient, which crossed a wall (distance 4·10⁻⁷, step 10⁻⁶). With such points excluded there is no positive value.

**From bodies in E⊕F to E.** The proof never applies a theorem to a single slice. It integrates over y: P_K is the integral of P_{K_y}, and A_K(u,0) is an integral of f, both linear. The hypothesis on P_K gives a bound for μ, the integral of the surface area measures. So the normals of almost every slice are regular almost everywhere, although a single slice need not have constant P. The hypothesis on M_K enters only through f. This is correct, also for the limits at the boundary of Ω.

**Degenerate orbits.** Walls: boundary points on the walls form a null set (bi-Lipschitz radial projection). Normals on the walls form a null set only because P_K is constant (Lemma 2.7), and the paper uses exactly this. V = 0 on the walls, so the divergence theorem gives nothing there. At X = Y = |Z|, the orbits of ±diag(3,−1,−1,−1), g tends to −∞; the integrals converge because Π²g = ΠΥ♯ is bounded. At diag(1,1,−1,−1), where Y = Z = 0, g is continuous. The set tr u³ = 0 is Z = 0 in the chamber; there g is C¹, and this is used in Step 3.

**"Constant near one orbit" ⟹ "ball".** This is not a theorem of the paper; it is quoted in Section 7 (2), and it is (xvi)(b) on the sheet. I read Lemma 59 of A16 and (S1) of the hostile audit. M_K is C⁴ near the orbit by the envelope formula, so P_K = g + M_K is C⁴ there. The functional ℓ₀ of order 4 gives 0 on P_K − A_K(·,0) for every invariant body, because its kernel is linear on the chambers. The rest is A16, and the case of equality gives radial normals. These steps are correct. The two polynomial inequalities of A16 (computer, exact arithmetic) I did not verify again.

**Abstract, introduction, title.** The question of [ANRY23] and the sentence of [NRZ13] are quoted exactly. The title promises nothing that is not proved. Section 1.1 and the abstract say clearly that the question is open. Missing: bodies of revolution and Aleksandrov's theorem (issue 2). Polar groups: [Sym], [N110] and Dadok are credited.

**Polar representations.** Dadok's Proposition 6 covers all polar representations of connected groups. For reducible ones his Theorem 4 (ii) gives the product of the orbits. Bergmann's paper classifies the reducible ones; the proof does not need it, but it should be cited (issue 4).

## 4. Sources

Opened: [ANRY23] (authors' version, Section 7), [NRZ13] (arXiv, p. 2), [RYZ12] (authors' version, Question 10 and the remark after it), [Dad85] (text through a search service: Theorems 4, 5, Proposition 6), [Sym] (Theorems 1.1, 1.2, Corollary 1.3), [N110] (Theorems 39, 58, (S1)). Data compared with Crossref: [Bon26], [CDKW14], [Dad85], [IZ80], [KZ23], [MZB17], [NRZ13], [NRZ14], [RYZ12], Bergmann. Not opened: [Bon26], [Bou68], [Gar06], [Hel78], [HC57], [Sch14], [NRZ14] and the text of [CDKW14], [KZ23], [MZB17]. Types and multiplicities were compared with my own knowledge of the classification and with the dimensions.

## 5. Formal points

In order: author line and PDF data, acknowledgments sentence, no e-mail addresses, no other product or company names, no undefined references, no overfull boxes. My build gives the same text as the frozen PDF.

## 6. Optional improvement

**a.** Section 3.1: one sentence for the reader who wants to test $g$: it is not bounded. Line 229. Old:

```latex
because $\Pi^2g=\Pi\Us$ is bounded on $S(\ft)$.
```

New:

```latex
because $\Pi^2g=\Pi\Us$ is bounded on $S(\ft)$. (The function $g$ itself is not bounded on $S(E)$: by \eqref{e:g} it tends to $-\infty$ at the orbits of $\pm\frac1{\sqrt{12}}\diag(3,-1,-1,-1)$, where $X=Y=|Z|$.)
```

## 7. Log

- 2026-12-30 10:21 PT: rules read, branch fetched, md5 confirmed, skeleton written.
- 10:22 PT, Sections 1.1-1.5, 2.1, 2.2 read; checked by hand: symmetric <=> tr u^3 = 0, (1.5), coordinates (2.1), differences, Pi, W = W(D_3), chamber X>Y>|Z|, 0 in int L, nu_x in t; list of Theorem 1.3 against the types A_n (n>=2), D_n (n odd), E_6 and the dimensions 9, 24, 27, 25, 45, 42, 78; d<=4 elementary: correct so far. To check: all quotations.
- 10:22 PT, Lemma 2.4 (densities rho^14, rho^2, Pi^2 of degree 12), Lemma 2.5 (constant 1!2!3!, degree <= 5 polynomials), Section 2.3 (slices, (2.6)), Lemma 2.7 (even part, mu <= 2c_2 sigma/kappa_14), Lemma 2.8: correct.
- 10:23 PT, Lemma 3.2 ((b): second-order zero on |X|=|Y|; (c): div V = Pi Delta Upsilon#), Lemma 3.3 (perspective of (t_1...t_k)^{-1}, equality case), Proposition 3.4, Steps 1 and 2: (3.6)-(3.8) derived by hand, all coefficients right (5/6+1/6; 5/6+1/6; 3/4+1/4). Own computer check follows.
- 10:23 PT, Proposition 3.4, Steps 3 and 4 (C^1 across Z=0, equality only for multiples), Lemma 3.9 (I_12, I_14, 143 s^2-32, factor 8, both substitutions, b(p)), Lemma 4.1, Step 1 (6/5 = 12*24/240) and first half of Step 2: correct by hand.
- 10:24 PT, Lemma 4.1, Steps 2, 3 (period pi; jump 240; (1-k^2)(9-k^2)(25-k^2)a_k = 240/pi), Section 5 (all four steps; normal in the same chamber; |V| bounded gives absolute convergence; B backwards; equality), Section 6 (types, multiplicities, dimensions, A_2 / A_3 with m=2): correct by hand. Theorem 1.1 and Corollary 1.2 are proved, if the quoted fact "c_1=c_2 implies ball" is as quoted.
- 10:25 PT, Section 7 (1): form of Pi g, normalization p(X,0)=0, general gamma, threshold 2/5 (Hankel matrix: gamma(5 gamma - 2)/72 >= 0), mean value positive for gamma < 4.8286: correct. Section 7 (2) (local form) and (3) still to be checked against the sources.
- 10:26 PT, own exact computation (n110_AUDIT_su4_2_code/identities.py, sympy): (2.1), (2.2), Delta Pi = 0, tr x^3 = 3XYZ, (3.6), (3.7), (3.8), the gamma family, J = 64/63 - 26 sqrt2/105 = 0.66569, the zeta integral, the operator, a_0..a_8, 6/5, 5040: all right.
- 10:27 PT, own numerical tests (numeric.py): (3.5) for 1.6 million pairs, half of them near the walls: no positive value (a first run gave one positive value; it was the difference quotient across a wall, gap 4e-7 < step 1e-6; such points are now excluded); (4.2) for the ball at 4 directions: 12 digits; integral of g = 3.92689 both ways; Lemma 2.5 with phi = t^8 and |t| by Haar sampling: agreement within 1.6 standard errors.
- 10:27 PT, "constant near one orbit => ball" (Section 7 (2), a quoted remark, no theorem of the paper uses it): read Lemma 59 of A16 and (S1) of the hostile audit. The argument is right: M_K is C^4 near Gq by the envelope formula, so P_K = g + M_K is too; the functional l_0 of order 4 kills P_K - A_K(.,0) for EVERY invariant body, because its kernel is linear on the chamber; the rest is A16; the equality case gives radial normals. It rests on the computer certificate of A16, as the paper says.
- 10:28 PT, quotations: [ANRY23, Section 7, Problem 1] (authors' version opened): exact, and the survey says "We do not know the answer to any of these questions even in a small neighborhood of the unit ball", which supports Section 7 (3); [NRZ13, p. 2]: exact.
- 10:28 PT, [RYZ12, Question 10 and the remark after it] (authors' version): "If the inner section function and the brightness function ... are both equal to the same constant, then the answer is known to be affirmative"; credit correct (proof communicated by Nazarov).
- 10:29 PT, [Sym] Theorems 1.1, 1.2, Corollary 1.3 and [N110, Theorem 39] (constructor_A9.md): say what is quoted, also with F != {0}; SO(3) and F_4 computer-assisted: right. The remark on SU(4) as first case of rank >= 3 with -1 not in W: consistent. Observation: [Sym] tells the reader that no body of revolution is a counterexample and what a centre of symmetry gives (Aleksandrov); this paper mentions the centre of symmetry without a reason.
- 10:29 PT, [Dad85] (full text through a text service): Proposition 6 covers all polar representations of connected groups (for reducible ones through his Theorem 4(ii): the orbits are those of H_1 x H_2), Theorem 5: an orbit meets the section in one W-orbit. So Section 1.2 is right; fixed vectors (E_0) are split off separately, as the paper does (Dadok's "symmetric space representation" is semisimple). Bergmann 2001 (classification of the reducible polar representations) is not cited. Observations: (i) Corollary 1.4 needs only [Sym], not Theorem 1.1; (ii) abstract: "the proof uses only directions for which it is known" is true for M_K only.
- 10:30 PT, sheet, item (xvi): both theorems, dimensions (9,14,20; 24,35; 27,44; 25,49; 45,91; 42,78), X=x_1+x_2, Y=x_1+x_3, Z=x_1+x_4, properties (1)-(3), proof in brief: agree with the paper and are correct. Bergmann: Manuscripta Math. 104 (2001), no. 3, 309-324 (Crossref).
- 10:30 PT, sheet, item (xvii) derived again: V_phi(u_beta) = 2||Q(beta)||^2, exponential type 2 Lambda/e, Bernstein, angle <= sigma|x| < pi, mean value c' J_0(sigma) > 0, end of the proof at r=0; example (J_0(tau)=0, oddness, cross term 0, Lambda = e j/2 = 3.2685): correct. Changed paragraphs of the sheet (summary, "How checked", "Still open", papers, references): correct.
- 10:32 PT, bibliography against Crossref: [Bon26], [CDKW14], [Dad85], [IZ80], [KZ23], [MZB17], [NRZ13], [NRZ14], [RYZ12] correct ([HC57]: only the reprint is registered). (g is unbounded below near the orbit of diag(3,-1,-1,-1); this is harmless, because Pi^2 g is bounded and Lemma 2.7 gives absolute convergence.)
- 10:33 PT, build: 10 pages, no warnings, same text as the frozen PDF; metadata, acknowledgments, names, no e-mail addresses: in order. All proofs checked, and all quotations whose sources I could open (section 4); no error in a statement or proof. Now the exact texts of the corrections.
- 10:35 PT: final form of the report. (In the first version of the log the lemmas and formulas of Sections 1 to 3 had wrong numbers; they were corrected with main.aux.)
