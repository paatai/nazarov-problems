Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 2 (one credit, one on what is known). Cosmetic: 4 (one of them on the sheet N091). All theorems, lemmas and corollaries are true as printed, and all proofs are complete.

Read: `paper/nodal-lines-topology-transport/main.tex`, md5 fdd6c982f7b9a8cad367ef88ef68e3bb, and main.pdf, 18 pages (commit cf9640b52). Audit 2, started 2026-12-30 11:43 PT, finished 2026-12-30 11:57 PT. I did not open the report of auditor 1.

# N091, paper audit 2: "Large nodal lines and saddles with four long arms: topology and mass transport"

## 1. Table of the statements

| statement | verdict | what was done |
|---|---|---|
| Lemma 2.1, Theorem 1.1 | VALID | infinitely many ovals around a point; mass transport; isodiametric inequality; ν(0) < ∞ from (G2) |
| Corollary 1.2 | VALID | (2.2): plane; sphere with R < R″ < R′ < 2R < K, local limit, Fatou, transport with the area of Γ¹ |
| Theorem 1.3 | VALID | arcs around a boundary point; transport of length; boundedness from [NDB, Theorem 1(b)] |
| Lemmas 3.1–3.4, (F1)–(F4), Theorem 1.4, Corollary 1.5, Remark 3.5 | VALID | I = (0,v); exactly one merging saddle; S(D) open and bounded; |D| = ∞; constant 4π. Remark 3.5 is right: (G1) and (G2) follow from the hypotheses of [MRV23, Theorem 1.3] |
| Lemmas 4.1–4.4 | VALID | three states; block of 4×4 frequencies; parameters against equations; bridge argument; constant 1/(√(2π)σL²) |
| Lemmas 4.5, 4.6, Theorem 1.6, Remark 4.7 | VALID | coupling error L^{1−β} ≤ L^{−4−4θ}; speeds 1/3 and |y|; density |z|^{−5} against D ≤ Cλ²h; sum L^{−2−2θ} |
| Lemma 5.1 | VALID | Diff(ℝP²) ≃ SO(3); stabilizers with one and two marked points |
| Lemma 5.2 | VALID | both cases, also γ₂ = γ(g₊); see improvement a |
| Lemma 5.3 | VALID | discriminant 4, no common roots, Wronskian: 2n ≤ (k−1)(k+2) ≤ 18; own numerical test for n = 6, …, 13 |
| Theorem 1.7, Remark 5.4 | VALID | (a)–(e), 6(1−cos 0.52) = 0.793 < 0.8, extension over the simplices, ω³; arccos(5/6) = 0.5857 |
| Theorem 1.8(a) | VALID | net on S³ |
| Lemmas 6.1–6.3 | VALID | scales κ_l by the pigeonhole principle; (K+1)δ/8 > 8 |
| Lemma 6.4 | VALID | Steps 0–6 line by line; issue 5 is cosmetic |
| Theorem 1.8(b), Corollary 1.9 | VALID | ε³ = n^{−6−3δ/4} ≫ n^{−7}; Fubini; Kac–Rice; n^{−6−δ/2} |
| Section 7 | VALID | heuristics in (3) and the reason in (5): right |
| Abstract, Sections 1.1, 1.4, 1.5 | VALID WITH FIX | issues 1–4 |

## 2. The points of STATUS.md

1. **Section 6.3, Lemma 6.4** (raise, lower, raise). Correct. The sign convention for ±x_i makes sure that only the discs with i ∈ I_s matter in B(y,s+4). In Step 3 the value along the flow cannot fall to 0, because its derivative is not negative where |u| ≤ w²/16. In Step 5 the displacement is at most 3ϖ/2. At a critical time f′(z) ≥ 1, so the positive bridge breaks when t decreases; in the case of joined negative sectors the path enters and leaves U through the same arc a₁. One inequality must be strict (issue 5).
2. **Lemma 6.2.** Correct. There are K+1 graphs and at most K components, so two consecutive graphs have the same components.
3. **Lemma 5.1 and the extension.** Correct. p_σ and p_σ′ lie in the same Δ_v, so they are not antipodal, and Lemma 5.1(b) applies.
4. **Lemma 5.2, the odd line passes through the saddle.** Correct. The surgeries at y and −y are independent.
5. **Lemmas 3.3, 3.4 and [MRV23, Theorem 1.3].** Correct. The theorem is used for positive levels, as it is stated.
6. **Lemma 4.6.** Correct; on the ring of radius h the determinant is at most Cλ²h, and this gives the bound Cλ⁴ε₀h^{−2}.
7. **Credits.** Russo: I could not open the paper; the exponent −4 for his own statement is right. Rivera: correct. Häggström–Peres–Schonmann: issue 1.
8. **What is open.** Sections 1 and 7 are right, except that the second companion paper is not mentioned (issue 2).

## 3. Issues

Every old text occurs exactly once. The patched paper (18 pages) and the patched sheet (14 pages) build without warnings. All texts are in `n091_AUDIT_TT_2_code/issues.py`; `main_patched.tex` contains issues 1–5 and improvement a.

### Issue 1 (minor (credit))

**Place.** Section 1.5, "Merging of clusters".

**What is wrong.** The sentence attributes our argument to [HPS99]. In [HPS99, Section 7, Proposition 7.1] every vertex of an infinite cluster sends its mass to the only vertex of the cluster that is next to another infinite cluster (the "king"); the conclusion is that infinite clusters merge infinitely often. There is no "smaller partner in a merger" in that paper, and its clusters are infinite, while here all merging components are bounded. Common is only the principle.

paper/nodal-lines-topology-transport/main.tex, line 186. Old:

```latex
That mass transport excludes components which are never the smaller partner in a merger is an argument of H\"aggstr\"om, Peres and Schonmann \cite{HPS99} for percolation with increasing density on transitive graphs.
```

New:

```latex
An infinite component cannot send its mass to a finite distinguished part of it; with this principle H\"aggstr\"om, Peres and Schonmann \cite[Section~7]{HPS99} proved for percolation with increasing density on transitive unimodular graphs that infinite clusters merge infinitely often, in the phase in which there are infinitely many of them. Here the merging components are bounded, and the distinguished part consists of the points that are never in the smaller one of two merging components.
```

### Issue 2 (minor (state of knowledge))

**Place.** Section 1.1 after (1.1); Section 1.4 after (1.2), after Theorem 1.8 and after Corollary 1.9; References.

**What is wrong.** The second companion paper (paper/nodal-four-arms-projective-2, same day, it cites this one) has explicit exponents: $\E N_R\ge c_\delta n^2R^{-7-\delta}$ (Theorem 1.1) and $\pi_4^{(n)}(r)\ge c_\delta r^{-5-\delta}$ for $r^{5/2+\delta}\le n$ and all large $n$, even or odd (Theorem 1.3). So "not explicit" in Section 1.1 and "before, for odd $n$ it was known only for $r\le n^{c_2}$" are out of date, and the sheet N091, (11)-(13), says more than the paper. With this theorem Corollary 1.9 holds with every $C>15$: for odd $n$ and $r^{5/2+\delta}\ge n$ we have $n^{-6-\delta}\ge r^{-(5/2+\delta)(6+\delta)}$, and for even $n$ $n^{-2}\ge r^{-5-2\delta}$.

paper/nodal-lines-topology-transport/main.tex, line 71. Old:

```latex
with absolute constants $c,C>0$ that are not explicit \cite[Theorem~1.1]{FPP}.
```

New:

```latex
with absolute constants $c,C>0$ that are not explicit \cite[Theorem~1.1]{FPP}. In the lower bound every exponent $C>7$ is possible, with a constant $c$ that depends on it \cite[Theorem~1.1]{FPPb}.
```

paper/nodal-lines-topology-transport/main.tex, line 145. Old:

```latex
\emph{Fast decay.} Our next result concerns fields with fast decay of correlations.
```

New:

```latex
The exponent $C_2$ is not explicit. By \cite[Theorem~1.3]{FPPb} for every $\delta>0$ there are $c_\delta>0$ and $n_\delta$ with $\pi_4^{(n)}(r)\ge c_\delta r^{-5-\delta}$ for all $n\ge n_\delta$, even or odd, and all $r\ge1$ with $r^{5/2+\delta}\le n$.

\emph{Fast decay.} Our next result concerns fields with fast decay of correlations.
```

paper/nodal-lines-topology-transport/main.tex, line 174. Old:

```latex
before, for odd $n$ it was known only for $r\le n^{c_2}$.
```

New:

```latex
before, for odd $n$ such a bound was known only for $r\le n^{2/5-\delta}$, $\delta>0$ \cite{FPPb}.
```

paper/nodal-lines-topology-transport/main.tex, line 180. Old:

```latex
Theorem~\ref{thm:oddprob}(b) with $\delta=1$ gives $n^{-7}\ge r^{-7/c_2}$ for $r\le c_1n$.
\end{proof}
```

New:

```latex
Theorem~\ref{thm:oddprob}(b) with $\delta=1$ gives $n^{-7}\ge r^{-7/c_2}$ for $r\le c_1n$.
\end{proof}

If one uses \cite[Theorem~1.3]{FPPb} in place of the second bound in \eqref{eq:even}, the same proof gives every exponent $C>15$, with constants that depend on it: for $r^{5/2+\delta}\ge n$ we have $n^{-6-\delta}\ge r^{-(5/2+\delta)(6+\delta)}$.
```

paper/nodal-lines-topology-transport/main.tex, line 740. Old:

```latex
\bibitem{MN17}
```

New:

```latex
\bibitem{FPPb}
Curated by Paata Ivanisvili, \emph{Four-arm saddles of random spherical harmonics and large nodal components, II}, companion paper, 2026.

\bibitem{MN17}
```

### Issue 3 (cosmetic)

**Place.** Section 1.3, after Corollary 1.5.

**What is wrong.** [MRV23, Corollary 4.3] bounds the probability that there is a saddle with four long arms in a unit ball. The bound for the mean number, which is needed for $\chi$, is in its proof.

paper/nodal-lines-topology-transport/main.tex, line 135. Old:

```latex
$\chi(r,\ell_0)\le C/r$ for $r\ge1$ \cite[Corollary~4.3]{MRV23}.
```

New:

```latex
$\chi(r,\ell_0)\le C/r$ for $r\ge1$, by the proof of \cite[Corollary~4.3]{MRV23}.
```

### Issue 4 (cosmetic)

**Place.** Abstract, (4).

**What is wrong.** Theorem 1.7 needs $n\ge11$, Theorem 1.8(b) and Corollary 1.9 need large $n$.

paper/nodal-lines-topology-transport/main.tex, line 59. Old:

```latex
(4)~Let $n$ be odd. Almost every
```

New:

```latex
(4)~Let $n\ge11$ be odd. Almost every
```

paper/nodal-lines-topology-transport/main.tex, line 59. Old:

```latex
For the random spherical harmonic of degree $n$ this gives four arms
```

New:

```latex
For the random spherical harmonic of large odd degree $n$ this gives four arms
```

paper/nodal-lines-topology-transport/main.tex, line 59. Old:

```latex
we get a power bound at all scales and for all degrees.
```

New:

```latex
we get a power bound at all scales and for all large degrees.
```

### Issue 5 (cosmetic)

**Place.** (6.2) and proof of Lemma 6.4, Step 1.

**What is wrong.** A set of measure at most $\frac N8$ could cover the interval $(\frac N8,\frac N4)$. A strict inequality is needed, and it is true for large $n$, because $\eta$ and $K$ are fixed.

paper/nodal-lines-topology-transport/main.tex, line 592. Old:

```latex
\qquad16K\eta\le\tfrac N{16}.
```

New:

```latex
\qquad16K\eta<\tfrac N{16}.
```

paper/nodal-lines-topology-transport/main.tex, line 625. Old:

```latex
fill a set of measure at most $2K(2\rho+8\eta)\le\frac N8$.
```

New:

```latex
fill a set of measure at most $2K(2\rho+8\eta)<\frac N8$.
```

### Issue 6 (cosmetic)

**Place.** Sheet N091, item (13) and "Credit and checks of (11)--(16)".

**What is wrong.** The paper proves (13) for $n\ge11$. The credit to [HPS99] has the same defect as in issue 1.

problems/N091-…/problem.tex, line 287. Old:

```latex
The new part is topological. Let $n\ge13$ be odd.
```

New:

```latex
The new part is topological. Let $n\ge11$ be odd.
```

problems/N091-…/problem.tex, line 320. Old:

```latex
The transport argument for merging components is that of H\"aggstr\"om, Peres and Schonmann \cite{HPS99}.
```

New:

```latex
The transport argument for merging components is similar to that of H\"aggstr\"om, Peres and Schonmann \cite{HPS99} for infinite clusters.
```

Remark on issue 2: the second companion paper is itself a draft with a pending audit. No proof of this paper depends on it; it is cited only for what is known.

## 4. Sheets

- **N091**, (13), (16), the paragraph on q∗W and the ideas of the proofs agree with the paper; small changes in issue 6.
- **N088, N096, N225**: the places on π₄ and on the boundedness of nodal domains do not contradict the paper. N225, Question 5, refers correctly to N091, (16).

## 5. Sources

Opened: [FPP] (Theorems 1.1, 1.3, 1.4, Lemmas 1.6, 2.1–2.3, 7.4), [NDB] (Theorems 1, 3, 4), [MRV23] v3 (Theorem 1.3, Conjecture 1.11, Corollary 4.3), [Riv21, Lemma 4.2], [HPS99, Section 7], [EJN07, Section 1], [NS10, Question 6.2], [NS16, Section 1.1.3, Appendix B]. The data of 19 references agree with Crossref or arXiv. Not opened: [Rus78], [Ale96], [AT07], [AW09], [BMM20], [BMR20], [BLPS99], [Hag97], [Gra73], [Sma59], [Gut09], [MN17], [MK25], [BG17b], [BS07], [SW01] (only their data).

## 6. Formal points

In order: author line and PDF data, acknowledgments sentence, no e-mail addresses, no other product or company names, no undefined references, no overfull boxes. My build gives the same text as the PDF in the branch.

## 7. Optional improvement

**a.** Lemma 5.2: one sentence that shows that the changes at $y$ and at $-y$ do not interfere ($\gamma_2\ne-\gamma_1$). Line 501. Old:

```latex
Hence $\gamma_1\ne\pm\gamma(g_+)$.
```

New:

```latex
Hence $\gamma_1\ne\pm\gamma(g_+)$. The curve $-\gamma_1\subset-(E\cup U_0)$ does not meet $U_0$, so $\gamma_2\ne-\gamma_1$.
```

## 8. Log

- 2026-12-30 11:43 PT: branch fetched, files copied, skeleton written.
- 11:44 PT, Sections 1.1-1.4 read (statements 1.1-1.9); the elementary remarks there (convergence of the integral with (log r)^(-1-eps), unbounded nodal line => unbounded nodal domain, proof of Corollary 1.9) are correct. To check against the sources: [FPP] Theorems 1.1, 1.3, 1.4, [NDB] Theorems 1, 3(a), 4, [MRV23] Conjecture 1.11, Corollary 4.3, Theorem 1.3, [NS10], [NS16], [SW01].
- 11:44 PT, Section 2 complete: Lemma 2.1 (a), (b); Theorem 1.1 (transport, isodiametric inequality, (2.1)); Corollary 1.2 ((2.2), plane and sphere, R<R''<R'<2R<K, Fatou); Theorem 1.3 (arcs, transport of length): derived again, correct. The exponent -4 for Russo's own statement: right.
- 11:45 PT, Section 3 complete: Lemma 3.1 (Jordan curve), (F1)-(F4), Lemma 3.2, Lemma 3.3 (I=(0,v), K compact, exactly one merging saddle), Lemma 3.4 (S(D) open and bounded, transport with (F3)), Theorem 1.4 (4 pi int r chi), Corollary 1.5; Lemma 4.1 (states): derived again, correct. NOTE: Remark 3.5 says that Corollary 1.5 holds for all fields of [MRV23, Theorem 1.3] with (F1); Theorem 1.1 also needs (G1), (G2): check against MRV23.
- 11:46 PT, Section 4 complete: Lemma 4.2 (block 4x4, generalized Vandermonde), the path f_t (3 equations/3 parameters, pairs 6/5), Lemma 4.3 (extremum, bridge), Lemma 4.4 (constant 1/(sqrt(2 pi) sigma L^2)), coupling (variance L^{2-2 beta}, eps_0=L^{-4-3 theta}), Lemma 4.5 (speeds 1/3 and |y|), Lemma 4.6 (density h^{-5}, D <= C lambda^2 h, net, sum over h: L^{-2-2 theta}), Theorem 1.6: derived again, correct.
- 11:47 PT, Section 5 complete: odd nodal line, Lemma 5.1 (Diff(RP^2) ~ SO(3), stabilizers, both parts), Lemma 5.2 (also the case gamma_2 = gamma(g_+); -gamma_1 does not meet U_0, so the surgeries at y and -y are independent), Lemma 5.3 (discriminant 4, Wronskian: 2n <= (k-1)(k+2) <= 18), Section 5.4 ((a)-(e); 6(1-cos 0.52) = 0.793 < 0.8; p_sigma; extension over triangles and 3-simplices; omega^3), Theorem 1.7, Remark 5.4 (arccos 5/6 = 0.5857): derived again, correct.
- 11:48 PT, Section 6.1-6.3 (points 1, 2 of STATUS): Theorem 1.8(a); Lemma 6.1; Lemma 6.2 (scales kappa_l: K+1 graphs, at most K components, 3 - Lambda(K kappa + 4 eta) >= 1); (6.2); Lemma 6.3 ((K+1) delta/8 > 8); Lemma 6.4, Steps 0-6 line by line (measure of the distances strictly < N/8 because the disc about y does not count; sign convention for +-x_i; u' >= 0; r(t) <= 3/2 varpi; both cases at a critical time; first and last point on a_1; back to g): derived again, correct.
- 11:49 PT, Theorem 1.8(b) (event E, eps^3 = n^(-6-3 delta/4) >> n^-7, independence of f', regular family, tan phi, Kac-Rice, n^(-6-delta/2)): correct. Section 7: heuristics in (3) right. ALL PROOFS OF THE PAPER HAVE NOW BEEN READ LINE BY LINE; no error found. NOTE: abstract, (4) "Let n be odd" needs n >= 11 (Theorem 1.7), and "for all degrees" means n >= n_0. Next: quoted statements.
- 11:49 PT, companion papers: [FPP] Theorems 1.1, 1.3, 1.4, Lemmas 1.6, 2.1-2.3, 7.4, (Q3): quoted correctly; [NDB] Theorems 1(b), 3(a), 4: quoted correctly.
- 11:50 PT, [MRV23] v3 opened: Theorem 1.3 (l<0, D4-symmetric, Assumption 1.1): (F2) correct; Conjecture 1.11: correct; Corollary 4.3 bounds the PROBABILITY of an R-saddle in a unit ball, not the mean number; the mean number is bounded in its proof => ISSUE (cosmetic): "by the proof of". Remark 3.5: (G1), (G2) follow from Assumption 1.1 and the D4-symmetry (a relation a G + b.grad G + c G_11 = 0 would give atoms), so the remark is right. [Riv21, Lemma 4.2]: correct.
- 11:51 PT, [NS10, Question 6.2], [NS16, Section 1.1.3, Appendix B] opened: correct. Bibliographic data of 19 references compared with Crossref/arXiv: correct ([BG17b] v3 is of June 25, 2026).
- 11:52 PT, [HPS99] opened (Sections 6, 7): Proposition 7.1 sends the mass of an infinite cluster ("kingdom") to its only contact point ("king"); result: infinite clusters merge infinitely often. There is no "smaller partner in a merger" there => ISSUE (minor, credit), Section 1.5: the sentence on HPS99 describes our argument, not theirs.
- 11:52 PT, [EJN07, Section 1] opened: "Odd eigenfunctions have exactly one odd component of the nodal set": citation correct. Next: the sheets.
- 11:53 PT, sheet N091, items (11)-(16) and credits read: (13) and (16) agree with the paper ((13) says n >= 13, the paper proves n >= 11); the credit to HPS99 has the same defect as in the paper. NOTE: (11), (12) (companion paper II, same day) give explicit exponents 5 and 7; the introduction of this paper still says "not explicit" and "for odd n it was known only for r <= n^{c_2}".
- 11:53 PT, companion paper II (nodal-four-arms-projective-2): Theorem 1.1 (E N_R >= c n^2 R^(-7-delta)), Theorem 1.3 (pi_4 >= c r^(-5-delta) for r^(5/2+delta) <= n, all n). It cites this paper; this paper does not cite it => ISSUE (minor): Section 1.1 "not explicit", (1.2) and "before, for odd n it was known only for r <= n^{c_2}". With II, Corollary 1.9 holds with every C > 15.
- 11:54 PT, own test of Lemma 5.3 (n091_AUDIT_TT_2_code/jets.py; 4 points in general position, on a great circle, on a parallel; d* >= 2/n): smallest singular value > 0.001 for n = 10, 11, 13 (degenerate for n = 6 on a great circle). Consistent.
- 11:54 PT, build: 18 pages, no warnings, same text as the PDF in the branch; metadata, acknowledgments, names, no e-mail addresses: in order.
- 11:55 PT, sheets N088, N096, N225 (places on pi_4 and on boundedness): no contradiction to the paper; N225, Question 5, refers correctly to item (16) of N091. Small point in Lemma 6.4, Step 1: "measure at most N/8" does not give s in an interval of length N/8; in (6.2) "16 K eta < N/16" gives it (cosmetic). Now: exact texts of the corrections.
- 11:56 PT, patched paper (18 pages) and patched sheet N091 (14 pages) build without warnings; numbering of companion paper II checked in its PDF. Next: final form of the report.
- 11:57 PT: final form of the report.
