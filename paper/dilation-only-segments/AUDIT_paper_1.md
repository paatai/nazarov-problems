Curated by Paata Ivanisvili

# Paper audit 1, N104: paper/dilation-only-segments/main.tex

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 1 (a statement about the scope, not a theorem). Minor: 3. Cosmetic: 3. All theorems, lemmas and proofs are correct as printed.
main.tex md5 78b2502391b93af9e69b40a7f7e67d79, commit df0d7c180. Started 30 December 2026, 02:25 PT; finished 02:35 PT.
Independent of the second auditor; his report was not opened.

## 1. Table of statements
| Statement | Verdict |
|---|---|
| Theorem 1.2(a), (b); Theorem 1.4 | VALID |
| Remarks on n = 1 (Sections 1.4, 3) | VALID |
| Lemmas 2.1, 2.2, 2.4, 2.5; Remark 2.3 | VALID |
| Proposition 4.1 (Sections 4.1, 4.2: new text) | VALID, every step derived again |
| Remark 4.2; Lemma 5.1; Section 5.3; Remark 5.2 (a), (b) | VALID |
| Section 6.1: products | VALID |
| Section 6.2: example for (4) | VALID (change 6: open ball) |
| Section 1.5, first sentence; Section 6.1, "An instance may be chosen after A" | FALSE together, or not proved: VALID WITH FIX (change 1) |

## 2. Necessary changes (each old text occurs exactly once in its file)
### Change 1 (MAJOR: scope). Fixed families and instances chosen after A
Theorem 1.4 is about a finite family that is fixed before A. Section 6.1 allows instances "chosen after A", as in the Brunn-Minkowski argument. In that reading (i) one instance is enough: if |K minus A| > |B_0|, then |{t : t omega not in A}| > 1-u for some omega, and A violates the inequality of Theorem 1.2(a) for this omega and a large R; so "the way ... by one application to other bodies ... does not exist in the class" (Section 1.5) is false; (ii) for several copies nothing is proved, and item (1) of Section 6.2 says so. Only Theorem 1.2(b) covers instances chosen after A.

**1a. Abstract**
Old:
```latex
Then finitely many applications do not give the sharp inequality for the pair $(C,K)$, even if several affine copies of $A$ are used at the same time.
```
New:
```latex
Then finitely many applications that are fixed before $A$ is known do not give the sharp inequality for the pair $(C,K)$, even if several affine copies of $A$ are used at the same time.
```

**1b. Section 1.1, l. 64**
Old:
```latex
that finitely many of them are never enough, and that infinitely many applications
```
New:
```latex
that finitely many of them, fixed before $A$ is known, are never enough, and that infinitely many applications
```

**1c. Section 1.3, after (1.6)**
Old:
```latex
The step for the Brunn--Minkowski inequality has this form: one application, to one new body.
```
New:
```latex
The step for the Brunn--Minkowski inequality has this form: one application, to one new body, which is chosen after the given sets.
```

**1d. Section 1.5, l. 129**
Old:
```latex
For $n\ge2$ the way from \eqref{eq:lc} to \eqref{eq:sharp} by one application to other bodies, as for the Brunn--Minkowski inequality, does not exist in the class of Definitions~\ref{d:inst} and~\ref{d:copies}, and finitely many applications do not suffice either. With infinitely many instances one can derive \eqref{eq:goal}, but then for every $T$ and $w$ some of them are $w$-degenerate on $T$;
```
New:
```latex
For $n\ge2$ one application of \eqref{eq:lc} from the class of Definitions~\ref{d:inst} and~\ref{d:copies}, and also every finite number of them, is not enough for \eqref{eq:goal}, if the applications are fixed before $A$ is known. In the argument for the Brunn--Minkowski inequality the new bodies depend on the volumes of the given sets. If here the instance may depend on $A$, then one uses an infinite family, and this can be enough: a Borel set $A$ with $C\subset A\subset K$ that violates \eqref{eq:goal} also violates the inequality of one instance of Theorem~\ref{t:main}(a), for some $\omega$ and a large $R$. For infinitely many instances as in Definition~\ref{d:inst} that together give \eqref{eq:goal}, Theorem~\ref{t:main}(b) says that for every $T$ and $w$ some of them are $w$-degenerate on $T$;
```

**1e. Section 6.1, l. 375**
Old:
```latex
An instance may be chosen after $A$, for example with parameters that depend on $|A|$ as in the argument for the Brunn--Minkowski inequality, as long as $C'$ lies in the core for all $A\in\cA$.
```
New:
```latex
In Theorem~\ref{t:main}(b) an instance may be chosen after $A$, for example with parameters that depend on $|A|$ as in the argument for the Brunn--Minkowski inequality, as long as $C'$ lies in the core for all $A\in\cA$; the reason is that $A_1$ satisfies the inequalities of all instances that are not $w$-degenerate on $T$. In Theorem~\ref{t:copies} the finite family is fixed before $A$ is known. Instances with several copies that are chosen after $A$ form in general an infinite family, and they are not covered, see (1) in Section~\ref{ss:notcovered}.
```

**1f. Sheet N104, summary (l. 49-50)**
Old:
```latex
Finitely many such applications are never enough, even
if several affine copies of $A$ are used in one application (Theorem~B). This contains the step that works for the Brunn--Minkowski inequality: one application to other bodies.
```
New:
```latex
Finitely many such applications, fixed before $A$ is known, are never enough, even
if several affine copies of $A$ are used in one application (Theorem~B). In the step that works for the Brunn--Minkowski inequality the new bodies are chosen after the given sets; for applications that are chosen after $A$ there is a result only for one copy of $A$ (Theorem~A(b)).
```

**1g. Sheet N104, "What is covered" (l. 185)**
Old:
```latex
instances that are chosen after $A$, and products of instances.
```
New:
```latex
instances with one copy of $A$ that are chosen after $A$ (in Theorem~A(b)), and products of instances.
```

### Change 2 (minor). Limits
The example R -> infinity consists of degenerate instances, and these DO give (1.5); they are not excluded by Theorem 1.2(b).

**2. Section 6.1, l. 375**
Old:
```latex
Limits of instances, such as $R\to\infty$ in Theorem~\ref{t:main}(a), are covered by Theorem~\ref{t:main}(b), because $A_1$ satisfies all inequalities of the sequence;
```
New:
```latex
Passages to the limit, as for $R\to\infty$ in Theorem~\ref{t:main}(a), are covered by Theorem~\ref{t:main}(b) for sequences of instances that are not $w$-degenerate on $T$, because $A_1$ satisfies all inequalities of such a sequence;
```

### Change 3 (minor, credit)
NSV state the inequality for a closed set E in a compact convex set, with log-concave measures in a remark (arXiv version, pp. 2, 7). The paper uses it for Borel sets in open, possibly unbounded convex sets. Fradelizi's Theorem 1 is for Borel sets and all s-concave probabilities, s <= 1, so also for s = 0.

**3. Section 1.1, l. 50**
Old:
```latex
Nazarov, Sodin and Volberg \cite{NSV} proved that for bounded $K$ with interior points
```
New:
```latex
Nazarov, Sodin and Volberg \cite{NSV} proved (for closed sets; for Borel sets and all log-concave probability measures see \cite[Theorem~1]{Fra}) that for bounded $K$ with interior points
```

### Change 4 (minor, sheet)
The exceptions (not full and delta' near 0; infinite families with several copies) are missing in this summary.

**4. Sheet N104, start of "Our progress" (l. 131)**
Old:
```latex
for $n\ge2$ applications of (1.1) and (1.2) to other bodies and measures do not give (1.3), unless they look like segments.
```
New:
```latex
for $n\ge2$ applications of (1.1) and (1.2) to other bodies and measures, within the classes described below, do not give (1.3), unless they are degenerate, for example close to segments.
```

### Changes 5-7 (cosmetic)
5: for radius 0 the last sentence of Theorem 1.2(b) fails. 6: K' must be open. 7: number of the inequality.

**5. Section 1.4, l. 99**
Old:
```latex
let $T\subset\Omega$ be a closed ball.
```
New:
```latex
let $T\subset\Omega$ be a closed ball of positive radius.
```

**6. Section 6.2, example**
Old:
```latex
let $W$ be a small ball around $0$ in the hyperplane $v^\perp$
```
New:
```latex
let $W$ be a small open ball around $0$ in the hyperplane $v^\perp$
```

**7. code/test_three_intervals.py, l. 2**
Old:
```latex
random test of inequality (2.5)
```
New:
```latex
random test of inequality (2.4)
```

## 3. Checks, section by section
**Section 1.2, 1.3 (derived again).** (1.4) <=> C in A_delta (split of a segment at x); A_0 in cal A; (1.3) gives |A|^{1/n} >= u|K|^{1/n} = |A_0|^{1/n}. K' minus A' is the disjoint union of M' and K' ∩ P^{-1}(K minus A), because D' avoids P^{-1}(K minus C); so (1.6) with beta as defined. Correct.
**Section 2.1.** (2.2), (2.3): correct, also for sigma on a lower dimensional affine subspace.
**Lemma 2.1.** (a) correct. (b): reverse Fatou, the exceptional theta (point x) is a null set, equality case of the triangle inequality with |y| = s > 0, the point theta = 1-delta is x-hat: correct.
**Lemma 2.2.** Three cases for J (both ends in I; end piece; empty) are complete because C'' is not empty and does not meet J. Algebra: d >= Delta - b^{delta'}(1-(1-Delta)^{1-delta'}) >= 1-(1-Delta)^{delta'} >= delta' Delta: correct. J may be unbounded; covered by the second case. Remark 2.3: correct.
**Lemma 2.4.** Existence of the dividing hyperplane (also if F_i misses the cell), martingale argument, dim Z_infinity <= 1, densities on fibres for dim E = 1, case dim E^perp = 1: correct.

**Lemma 2.5.** If the line R omega_0 is not in V, it meets V only in x_0 and S_1 misses V for small theta: correct; otherwise 0 is in V, dx = z^{m-1}dz dxi, midpoint log-concavity of h and z_2^2 > z_1z_3 with m >= 2: correct, strict.
**Section 3 (Theorem 1.2(a)).** t omega not in K for t < 0 because theta_0 < pi/2; core inclusion; limit delta(1-s); monotone weight t^{n-1}; integration over omega: correct. n = 1: beta = 1-e^{-delta(1-s)} = nu(B_0): correct.
**Section 4, reductions.** rho not carried by a line (closed sets T minus L^w); relative interior points of supp rho lie in int T by strict convexity of the ball; b_k = 0, 1 excluded; N_k >= 2; open needles lie in K'_k: correct.
**Section 4.1 (new text), derived again.** Step 1: dist(x-hat, L) = |x-hat - x| dist(0,L)/|x|; G contains B_0 ∩ L; number of balls (diam T < u-s < 1): correct. Step 2: compactness for lines near 0; J disjoint from C'' and Q because J lies in int T; equal lengths and equidistant centres (slabs of equal width, line not parallel); Cauchy-Schwarz over the needles; semicontinuity for the open set int S_2 and the compact S_1, S_3; order of the limits (k, then theta' to theta): correct.
**Section 4.2 (new text), derived again.** Step 1: P c = P y is harmless because P c is not in K minus C; covering number (1+2r/eps)^n <= (3/eps)^n. Step 2: correct. Step 3: upper semicontinuity of the length in the closed set B_0; (i) Lemma 2.1(b) at x_k in T; (ii) the half-line v+r omega crosses |x| = u once (convexity of the norm), strict inequality, |Pc-v| <= |Pc-Py|+2; (iii) point q_k also if P y_k is unbounded. Step 4: both inequalities l_2 < l_1 and l_1 < l_2 on the same subsequence: correct.
**Section 4.3.** Compactness of the set R, no atoms, final inequality: correct. Remark 4.2: correct.

**Section 5, derived again.** Reductions (b = 0, b = 1, new K' = relative interior of the support in K'); atoms; O_j open; non-onto maps avoided by x outside of their hyperplanes: correct. Lemma 5.1: pairwise different points x-hat'', at most 2m points on the sphere, Q(G) contains Q(B_0) ∩ I_sigma: correct. Section 5.3: tightness passes to almost every measure of both decompositions; P_j injective on J_sigma; the image plane contains 0; S_i closed, the end points of J are null: correct. Remark 5.2 (a), (b): correct, also the changed Lemma 2.1(a) and the constant case.
**Section 6.1, products.** Correct (one coordinate moves; C' in the product of its projections).
**Section 6.2, example.** Recomputed: f concave; sqrt(u^2-h^2)-sqrt(1-h^2) decreases in h^2, so |x| <= 1 also for l = 1-u; shares e^{-kappa l} and e^{-kappa l/delta'}; equality in (1.2), so beta = nu(B_0): correct.
**Interpretation (Sections 1.5, 6.1, abstract): PROBLEM.** Theorem 1.4 is about a finite family that is fixed before A. Section 6.1 says "An instance may be chosen after A, for example with parameters that depend on |A|". Then the family is infinite. For Definition 1.1 Theorem 1.2(b) still applies, for Definition 1.3 nothing is proved. Moreover ONE instance chosen after A is enough: if |K minus A| > |B_0|, then for some omega |{t : t omega not in A}| > 1-u, and the instance of Theorem 1.2(a) with this omega and a large R is violated by A. So the first sentence of Section 1.5 ("the way ... by one application to other bodies, as for the Brunn-Minkowski inequality, does not exist in the class of Definitions 1.1 and 1.3") is false in the reading that Section 6.1 allows. See change list.

## 4. References, quotations, credits
- **BN** (not opened: the server of the Zapiski did not answer): the quotation, with "opposit", p. 55 and the numbers (1.1), (1.3), agrees word for word with the sheet; Theorem 1.1 as on the sheet.
- **Fra** (opened, arXiv:0807.0080): Theorem 1 with delta = 2/(t+1), s = 1/n gives (1.3); "simultaneously and independently" is said there on p. 6. Correct.
- **NSV** (opened, arXiv:math/0108212): see change 3. Title and data correct.
- **DF**, Section 6.2 (repository): one application of (1.1) after an interval has been inserted at a point of the core; the description in Sections 1.1 and 6.2(3) is correct, also "the definition of A_delta may not be used" for its main theorem. **DL**: "cores known in advance and extensions of the measure" agrees with its Theorems B, C.
- **Bor, KLS, Kla, LS** (not opened): data agree with the sheet; used for standard facts only. All 9 references are cited.
- "New as far as we know" is worded with care; the tools are credited.
- **Program:** `test_three_intervals.py` run again: 168780 triples, no violation, as in STATUS.md; it is not used in a proof.
- **Test of the changes:** all changes to main.tex (1a-1e, 2, 3, 5, 6) applied to a copy: it compiles without warnings.
- **Formal points:** three runs: 11 pages, no undefined references, one overfull vbox of 2.95 pt; pdfauthor, title page, acknowledgments sentence correct; no other names, no e-mail addresses.

## 5. Sentences about this paper on the sheet N104
Definitions, Theorem A (a), (b), Theorem B, the remark on n = 1, the outlines of the proofs, the list "Not covered" and the data of the paper (11 pp., draft) agree with the paper. To be changed: 1f, 1g, 4. (The status label was not examined.)

## 6. Optional items
1. Title: segments are other bodies, and they do help; "only segments help" or "applications to other bodies" would be more exact.
2. Section 1.5: "This is the known proof" -> "This is in essence the known proof" (as on the sheet).
3. Lemma 2.2: say that J may be unbounded.
4. Section 4.1, Step 1: say that eps, and so C_p, does not depend on k.
5. Section 6.1: "all convex sets K'" -> "all open convex sets K'".
