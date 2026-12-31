Curated by Paata Ivanisvili

# Paper audit 2: N054, Paper II, "Embeddings of planar flat surfaces, and when the surface determines the measure"

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue, 5 minor issues, 12 cosmetic ones. Every proof was derived again, in two passes; no theorem and no main step changes. Two statements (Lemma 3.3, Lemma 2.6(b)) need one more word in the hypothesis.

Text read: `EX/n054_paperII_audit_version/main.tex`, md5 a30441a485c0dd813080bf3e1c716a7c (1375 lines), and `main.pdf` (33 pages). Wednesday 30 December 2026, 15:13 to 15:44 PT. The report of the other auditor was not read.

## 1. Table of statements

| statement | verdict |
|---|---|
| Theorem 1.1 (= Theorem 6.1 with Lemma 4.5) | VALID |
| Theorem 1.2 | VALID |
| Theorem 1.3 (a), (b) | VALID |
| Definitions 2.1-2.4 | agree with Paper I, word for word |
| Lemma 2.5, (2.2) | VALID |
| Lemma 2.6 | (a) VALID; (b) VALID WITH FIX (issue 1) |
| Lemma 2.7; Lemma 2.8 (new) | VALID |
| Lemma 3.2 | VALID (issue 7: one reason is missing) |
| Lemma 3.3 (new: one random sequence) | VALID WITH FIX (issue 1); (a)-(d) and the use of independence checked |
| Lemma 3.4, Proposition 3.5 | VALID; all signs recomputed |
| Lemmas 4.2, 4.3, 4.5, 4.6, 4.7 | VALID |
| Lemmas 5.1, 5.2, Proposition 5.3 | VALID; flux -2 pi n, mass 2 pi m, both tests |
| Lemma 6.2, Theorem 6.1, Remark 6.3 | VALID; (E1)-(E3), Z not constant |
| Example 6.4 | VALID; (S1), (S2), (P), invariance, Jordan curve argument |
| Propositions 7.1, 7.2 (quoted) | agree with Propositions 3.1, 3.2 of I |
| Lemmas 7.3, 7.4 | VALID (issue 10: a direction is not said) |
| 7.4: (b) <=> (c) <=> (d); (b) => (a) (new, short) | VALID |
| Lemmas 8.1-8.5 | VALID; orientation, 3e and 5e, L^1 step in 8.5 |
| Proposition 9.1, Proposition 9.2 | VALID; 1/5 + 6/25 = 11/25 < 1/2; outer measure |
| Corollary 9.3, Example 9.4, Remarks 9.5, 9.6 | VALID (issue 4 on the text before 9.3) |
| Lemmas 10.1-10.4 | VALID; signs, one-sided limits (issue 5: sources for Lipschitz arcs) |
| Proposition 10.5 | VALID; 3/10 + 1/2 = 4/5, Egorov step, removable points |
| Lemma 11.1 | VALID; Hersch, limit of degree 1 |
| Lemma 11.2 (three spaces together, new) | VALID; total mass 0, distance < 3d, charging a disc |
| Lemma 11.3, Remark 11.4 | VALID |
| Lemmas 12.2, 12.3, 12.4 | VALID (issue 13: a reference); the w^2 trick is right |
| Proposition 12.5, Remark 12.6 | VALID; energy identity, (alpha), (beta), (gamma) (issue 5: source for (beta)) |
| Section 1.4, Figure 1 and caption (new) | right, two imprecise phrases (issue 17) |

GAP: none. FALSE: none of the numbered statements; two sentences outside of them are false (issues 2 and 3).

## 2. Issues

All replacements below were tested on a copy outside of the paper: each old text occurs exactly once in main.tex, and the corrected file compiles (33 pages, no undefined references).

### Minor

**1. minor (hypothesis).** Place: 3.3 and Lemma 2.6(b) (line 311, line 239).
$\sigma$ is a finite union of segments of orbits of $\phi$, with no condition on these orbits. The proof of 3.3(b) needs that almost every orbit of $\psi$ meets $\sigma$ only finitely often in bounded times. This is (2.2), and it holds for almost every base point only. For an exceptional orbit Lemma 3.3 is false: take a compact surface with a dense orbit $A$ of $\phi$ and change $\phi$ only on the null set $A\cup\iota A$, by a Borel bijection of $\R$, so that one segment of length 1 contains $\{\phi_sx:s>1\}$. All conditions on the surface are preserved, but this segment meets almost every orbit of $\psi$ in a dense set of times, so no polygon with a vertical side avoids it. The plates in Sections 4 to 6 go through typical points; so nothing else changes.

Replace
```latex
Let $\sigma\subset X$ be the empty set or a finite union of segments of orbits of $\phi$.
```
by
```latex
Let $\sigma\subset X$ be the empty set or a finite union of segments $\{\phi_sx:|s|\le\rho\}$ of orbits of $\phi$ of typical points $x$; so by \eqref{eq:crossings} almost every orbit of $\psi$ has only finitely many common points with $\sigma$ in bounded times.
```

Replace
```latex
If $\sigma\subset X$ is a finite union of segments of orbits of $\phi$, and if $f$
```
by
```latex
If $\sigma\subset X$ is a finite union of segments of orbits of $\phi$ of typical points, and if $f$
```

**2. minor (false sentence, not used).** Place: 6.3 (line 654).
The second test in 5.3 does not give the mean over a circle. Its result is $\int K'(a)h(b)\,d\kappa=\int h\,db$: the mean over $a=\log|q|$, for almost every argument $b$. With a mean over circles and the first test one would get only the mean 1, not that almost every $q$ has one preimage.

Replace
```latex
and the second test says that its mean over a circle is $1$.
```
by
```latex
and the second test says that for almost every argument of $q$ the mean of this number over $|q|$, with respect to $d|q|/|q|$, is $1$.
```

**3. minor (false sentence in the abstract).** Place: abstract (line 59).
The surface and the sign determine the measure only up to M\"obius maps (Theorem 1.2, Corollary 9.3, end of 11.3).

Replace
```latex
For typical measures, in the sense of Baire, the embedding is unique; so the surface and the sign determine the measure.
```
by
```latex
For typical measures, in the sense of Baire, the embedding is unique in this sense; so the surface and the sign determine the measure up to M\"obius maps.
```

**4. minor (hypothesis lost in a quotation).** Place: 9.3, before Corollary 9.3 (line 973).
Lemma 4.4 of I assumes that $(M,\iota)$ is connected, and so does Theorem 1.3(b) of I. For infinitely many components the sentence is not proved: the neighbourhoods $V_{k,j}$ in (N) can contain parts of other components, which another embedding moves away. Corollary 9.3 assumes a connected surface; so it is correct.

Replace
```latex
By \cite[Lemma~4.4]{I} (N) does not depend on the embedding; so every other embedding of the surface of an item gives again an item with the same branch.
```
by
```latex
If $(M,\iota)$ is connected, then (N) does not depend on the embedding, by \cite[Lemma~4.4]{I}, and every other embedding of the surface of such an item gives again an item with the same branch.
```

**5. minor (sources do not cover the statement).** Place: 10.3; 12.4, beginning of the proof and (beta) (line 1053, line 1296, line 1318).
"Lipschitz arcs" are defined as all bi-Lipschitz images of intervals. For them (T2) and (T3) are true, but not by the sources that are cited: [MM] proves the weak-type inequality for Lipschitz graphs, with a constant that depends on the Lipschitz constant ((T1) there holds for all rectifiable curves), and [CMM] treats Lipschitz graphs. The general case is due to G. David (Ann. Sci. Ecole Norm. Sup. (4) 17 (1984), 157-189). A bi-Lipschitz arc need not be a finite union of graphs (spirals). The paper needs only the arcs $\Gamma^n=S_n(\Gamma)$, which are graphs locally, with uniform constants, because $S_n-\mathrm{id}$ has a small Lipschitz constant. So it is enough to change the definition.

Replace
```latex
in Section~\ref{s:combs} we shall use Lipschitz arcs, that is, images of compact intervals under bi-Lipschitz maps.
```
by
```latex
in Section~\ref{s:combs} we shall use Lipschitz arcs, that is, arcs that are near each of their points the graph of a Lipschitz function over a line.
```

Replace
```latex
and let $\sigma_n=\nu_n-\widehat\nu_n$ and $\Gamma^n=S_n(\Gamma)$.
```
by
```latex
and let $\sigma_n=\nu_n-\widehat\nu_n$ and $\Gamma^n=S_n(\Gamma)$. For large $n$ the set $\Gamma^n$ is a finite union of disjoint Lipschitz arcs, with a bounded number of graphs and with bounded Lipschitz constants: short pieces of $\Gamma$ are graphs with a small Lipschitz constant, and the Lipschitz constant of $S_n-\mathrm{id}$ is at most $s_n$.
```

Replace
```latex
whose constant can be chosen uniformly for the curves $\Gamma^n$, because they are images of $\Gamma$ under maps with uniform bi-Lipschitz constants.
```
by
```latex
whose constant can be chosen uniformly for the curves $\Gamma^n$, by the remark on $\Gamma^n$ at the beginning of the proof.
```

### Cosmetic

**6. cosmetic.** Place: after Definition 2.1 (line 187). On a compact surface almost all orbits exist for all times in every direction. The rotation is needed for the first condition in (P).

Replace
```latex
(after a rotation of $dW$, so that almost all orbits exist for all times).
```
by
```latex
(almost all orbits exist for all times; the first condition in (P) below holds after a rotation of $dW$).
```

**7. cosmetic.** Place: 3.2 (line 296). A path may turn back at the end point of a segment. For l different from l' this end point is excluded by (S4), not by (P).

Replace
```latex
By (P), applied to all these points and to $\max(l,l')$, every common point $p$
```
by
```latex
By (P), applied to all these points and to $\max(l,l')$, and by (S4), applied to the end points of the segments, every common point $p$
```

**8. cosmetic.** Place: 3.4 (line 336). The proof of Proposition 3.5 uses (2.2) for the points z_j, too.

Replace
```latex
here only the null sets in (P) matter.
```
by
```latex
here only the null sets in (P) and in Lemma~\ref{lem:areas} matter.
```

**9. cosmetic.** Place: end of Section 5 (line 586). (E3) is not shown for q; it is shown for the limit in 6.2. The sentence is not used.

Replace
```latex
So $e^{-a}q$ has the properties of an embedding except that it may jump across the plates.
```
by
```latex
So $e^{-a}q$ satisfies (E2) and, except for possible jumps across the plates, (E1).
```

**10. cosmetic.** Place: proof of Lemma 7.4 (line 747). The direction of the polygon is not said. With the other direction the signs of v_phi and v_psi are wrong.

Replace
```latex
such that almost every $y$ is joined with $z_{i_0}$ by a polygon $\gamma$ in some $G^l(y,\bz_n)$.
```
by
```latex
such that for almost every $y$ there is a polygon $\gamma$ from $z_{i_0}$ to $y$ in some $G^l(y,\bz_n)$.
```

**11. cosmetic.** Place: beginning of Section 12 (line 1221). A comma is missing; without it the sentence cannot be understood.

Replace
```latex
on positive measures on Section~\ref{ss:onesided}, and on the proofs
```
by
```latex
on positive measures, on Section~\ref{ss:onesided}, and on the proofs
```

**12. cosmetic.** Place: 12.1 (line 1224). The phrase has two meanings.

Replace
```latex
if its density with respect to length is not $0$ almost everywhere on it.
```
by
```latex
if its density with respect to length is different from $0$ almost everywhere on it.
```

**13. cosmetic.** Place: proof of Lemma 12.2(a) (line 1256). Theorem 1.6(c) of [C] is a statement on two measures; the second measure has to be named.

Replace
```latex
(iv) holds because the ends $e'$ of $Z'$ are of the form $e'=f_0\circ e$ almost everywhere with a Borel map $f_0$, by \cite[Theorem~1.6(c)]{C}.
```
by
```latex
(iv) By \cite[Theorem~1.5(b)]{C} the image of $dv/2\pi$ under the ends $e'$ of $Z'$ is a solution off its atoms, and up to a constant it has the same comb; so $e'=f_0\circ e$ almost everywhere with a Borel map $f_0$, by \cite[Theorem~1.6(c)]{C}.
```

**14. cosmetic.** Place: 12.4 (line 1334). A reference is missing.

Replace
```latex
Since $Z_n'$ and $Z_{\nu_n}$ are injective outside of null sets,
```
by
```latex
Since $Z_n'$ and $Z_{\nu_n}$ are injective outside of null sets by \cite[Lemma~3.4 and Proposition~3.6]{C},
```

**15. cosmetic.** Place: end of 12.4 (line 1338). Theorem 13.2 of [C] assumes (T0).

Replace
```latex
So \cite[Theorem~13.2(c)]{C} applies,
```
by
```latex
The comb satisfies (T) by \cite[Theorem~1.4(b)]{C}, hence also (T0) of \cite[Section~3.1]{C}. So \cite[Theorem~13.2(c)]{C} applies,
```

**16. cosmetic.** Place: 1.2 (line 112). Out of date: the sheet N054 of 15:26 PT contains the answer (Theorem 2(f), last sentence), and its list of open questions no longer contains the question. In [C] it is still open.

Replace
```latex
that was left open in \cite{C} and in the problem sheet \cite{N054}.
```
by
```latex
that was left open in \cite{C} and in earlier versions of the problem sheet \cite{N054}.
```

**17. cosmetic.** Place: 1.4 (line 118, twice). log|Z| has poles at the two points; a polygon that crosses itself does not have two sides.

Replace
```latex
is the potential of these two points, and it is harmonic on $X$.
```
by
```latex
is the potential of these two points, and it is harmonic on $X$ outside of them.
```

Replace
```latex
For planar surfaces every closed polygon that consists of pieces of orbits has two sides.
```
by
```latex
For planar surfaces every simple closed polygon that consists of pieces of orbits has two sides.
```

## 3. Quoted results, introduction, literature, sheet, formal points

**Companion papers (opened, compared with their use).**
- I: Definitions 2.1, 2.2, 2.4 are repeated word for word. Definitions 2.3, 2.5, 2.6, Theorems 1.2, 1.3(b), (c), 1.4, Lemmas 2.7, 2.9, 4.4, 6.1, Propositions 3.1, 3.2, 5.1 and Section 5.1 fit, with one lost hypothesis (issue 4). The hypotheses of Lemma 2.9 (bounded, integrable, finite variation of 1_{M_+}) are fulfilled in Lemma 10.2, those of Lemma 6.1 (norm at most 1, L at least 2) for large n in Proposition 10.5.
- [C] Definitions 1.2, 1.3, Theorems 1.4-1.6, 13.2, Proposition 1.8, Lemma 3.4, Proposition 3.6; [Glue] Section 2, Lemma 2.1, Theorem 1.3(b); [Arc] Theorem 1.1; [S], [Z] main theorems: they fit (issues 13-15 only add references).
- In the other direction: Paper I quotes Theorems 1.1, 1.2 and Example 6.4 of this paper correctly. *Remark for Paper I, not for this paper:* in its Section 12.6 (main.tex, line 1532) Theorem 1.3 is quoted for "typical solutions". Remark 11.4(3) here says that nothing is known for typical solutions with atoms. Text for Paper I: "For typical solutions without atoms, and for typical solutions off their atoms, in the sense of Baire categories, this is the case \cite[Theorem~1.3]{II}." The same words fit in its line 145.

**Other sources.**
- Opened (all or the relevant part): [MPV], [JN], [Raj], [CH2], [HL], [Nta], [AB]; of [MM] the abstract and the main statements; the introduction of David's paper (issue 5).
- Could not be opened: [VG], [AS], [Ahl], [Hel], [He], [Hil], [Cou], [CH1]; of [CMM] only the abstract. What is used from them is standard (measurable Riemann mapping theorem, regularity of weakly harmonic maps into spheres, Hersch's lemma, L^2 bound on Lipschitz graphs with complex valued functions). For [VG] two later papers (arXiv:2407.02334, arXiv:2201.12227) confirm the attribution, for [AS] the paper [CH2] and arXiv:1405.5816, both with the place Theorem IV.2B, p. 199.
- The bibliographic data were compared with Crossref for [AB], [CH1], [CH2], [CMM], [Cou], [JN], [MM], [MPV], [Raj], [VG]: correct. Those of the books, [He] and [Hil] were not compared. arXiv:2612.41680 is right for [HL], with title and authors.

**Introduction and credits.** Both [MPV] ("A full description of this class ... remains an open problem") and [JN] ("The full characterization of them is still unknown") say what 1.1 claims. The attributions in 1.5 are right: [AB] for (a) <=> (c), [VG] for (d), the scheme of Hilbert and Courant, minimizer and conjugate function in [Raj], the condition for a unique conformal structure in [CH2], "one class or continuum many" in [HL]. Theorem 1.3(b) answers open question (5) in Section 13.7 of [C]; for the sheet see issue 16. Two short searches gave no earlier version of Theorems 1.1-1.3 for surfaces without charts; the closest classical data are pairs of transverse measured foliations on topological surfaces.

**Sheet N054.** The new version (15:26 PT, md5 128e7988bde13af4f80c0b52105d6555 of problem.tex) contains the results in Theorem 2(e) and (f). They agree with Theorems 1.1, 1.2 and 1.3. The space S_0 is only in the paper.

**Formal points.** First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments sentence: yes, word for word. No e-mail address, no other product or company name. 161 labels, no undefined or double reference, no "??", every item of the bibliography is cited. main.pdf has the text of main.tex (compared with a new compilation, 33 pages). Figure 1 is right (sign +1 on the left, flux with either sign in the middle).

## 4. Optional improvements (none is needed)

1. 1.3: "we do not know which surfaces *with two or more ends* have an embedding that satisfies these equations". With one end one sends it to infinity, and no equation remains.
2. Remark 9.6: put "under this assumption" into the sentence in italics; read alone, it forgets that all embeddings are assumed to be equivalent.
3. Example 9.4(2): quote Theorem 1.3(c) of I instead of Theorem 1.3.
4. 1.4: "at the images of $x_1$ and $x_2$ *in $X$*".
5. Figure 1, right: say in the caption that the radial segments do not belong to the image.
6. 7.4, last step of (b) => (a): "maps two disjoint small *neighbourhoods* onto the same disc".
7. Preamble: `\providecommand{\NoCaseChange}[1]{#1}`. Without it main.tex does not compile with an older LaTeX (tested with the format of 2021-11-15); with this line it does.
8. 1.5: quote [AS] with the place, Theorem IV.2B.
9. 1.5: one sentence on measured foliations (J. Hubbard and H. Masur, *Quadratic differentials and foliations*, Acta Math. 142 (1979), 221-274): two transverse measured foliations on a topological surface are the classical form of these data.
10. A reference to G. David (issue 5), if all bi-Lipschitz arcs are to be kept.

## 5. What was done

Pass 1: all proofs derived again, line by line, beginning with the new text (Lemma 3.3, Lemma 2.8 and 7.4, Sections 10 and 11, Section 1.4 and Figure 1). Pass 2: second reading of the proofs in Sections 2 to 12, with all signs, constants and exponents computed a second time. Attempts to break the statements: exceptional orbits (found issue 1), disconnected surfaces (issue 4), atoms of the approximating measures near the arcs in Proposition 10.5 (they are cut away by chi_n), measures with total mass 0, non-measurable sets of pairs in Proposition 9.2, base points on the plates. No numerical experiment was needed. Nothing was changed in the folder of the paper.
