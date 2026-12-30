Curated by Paata Ivanisvili

# N130, paper audit 1: "A one-sided uncertainty principle for decay in distribution, III: critical distances at many scales" (version 0.96, 23 pages)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 1, cosmetic 6. All theorems, propositions, lemmas and corollaries are VALID as printed. No proof has to be changed; all fixes concern the introduction, one reference and one unused macro.

- main.tex md5 60f1a98e70b57309708b5712b4015df0, main.pdf md5 1972045cf653f324fb63f37065413d3f.
- Started 30 December 2026, 12:01 PT; finished 30 December 2026, 12:17 PT.
- The report of auditor 2 was not opened. Nothing in the paper was changed; no git command that writes was used.

## 1. What was done

Every proof was derived by hand from the text, with all constants. The points 1 to 7 of STATUS.md came first. Theorem 6.1 (Step T) was derived from the paper alone, without the sources. The quoted theorems were compared with the companion papers, the introduction with the theorems, the references with Crossref and arXiv.

## 2. The points of STATUS.md

1. **No condition on the tails: correct.** In Proposition 4.1 the depth t = T/|xi| depends on xi, but the bounds (4.3) contain only G_1(eta), G_2(eta), which do not depend on t. So the integral over all xi <= -2r costs only a constant. In Section 5 every point lies in at most four crosses Z_j, so the errors of all scales are summed.
2. **The window ends at C_0 M; r_0 >= C_0 M: correct.**
   - *Step 3 of Proposition 4.1.* The far intervals I have length C_4 M/(40v), so |eta'||eta' - eta''| <= C_4 M/20, and Sigma has density at most 40 omega/(C_4 M) in I. This adds 320 omega/C_4 <= omega to the exponent. The intervals near eta lie in an interval of length 4 C_4 M/(39|eta|), which is still inside the window. Their contribution is at most 0.361 omega/T.
   - *Step 3 of Proposition 5.2.* |t||y| <= 2.15 C_5 M/8 < C_5 M <= C_0 M.
3. **Constants of Section 5: correct.** 440^(3N) 121^(2N) = e^(27.9N) against e^(-39N) and e^(-2M+41N); the order C_2, C_3, C_4, C_5, C_0, c_0, M is consistent. C_0 has to be at least (40000 C_3)^2.
4. **Theorem 6.1 with Y >= M and the additive loss: correct.** M(kappa a/Y)^(1/2) <= (kappa a M)^(1/2) <= CL uses a <= M, which follows from (6.1). The same cut-off serves both levels, because 8m' <= ceil(8M) <= 9m'.
5. **log^4 in Theorem 1.2, weak convergence in Proposition 7.1: correct.** The last step needs only ab log^3 M/M -> 0.
6. **Bookkeeping of the groups: correct,** also if q_l + h + 2 > p_(l-1). The levels stay above 3M/4.
7. **Remarks 7.2, 9.1, 9.3:** Remark 7.2 is correct with the proof that is indicated. Remark 9.1 is a correct sketch (see O1), Remark 9.3 a correct explanation.

**Theorem 6.1 (Step T).** I derived Lemmas 6.2 to 6.9, 6.11, 6.12 and Proposition 6.10 line by line. The critical places:
- contour and exponent on the whole line in Lemma 6.6: P_eta D(xi+s) <= X eta, the term of the half-line at most 0.021 X eta/kappa, 4 pi + 1.5 <= 15, tail e^(-1.9m);
- the mass that is used up in Lemma 6.11: at least gamma u_k y_*/3 for every k with u_k > 1;
- the step from k to k+1 in Lemma 6.12: 0.545 u_k <= u_k, 4 pi + 3 gamma <= 14, S_(X+) >= 2 S_X.

No gap. So this step now has a derivation by a reader who did not use the author's text; it is not an independent second proof.

## 3. All statements

| Statement | Verdict |
|---|---|
| Theorem 1.1 (removal of far parts) | VALID |
| Theorem 1.2 (uniqueness) | VALID |
| Corollary 1.3 | VALID |
| Theorem 1.4, Corollary 1.5 (long intervals) | VALID |
| Lemmas 2.1 to 2.5, Proposition 3.1 | VALID |
| Proposition 4.1 | VALID |
| Propositions 5.1, 5.2, 5.3, Sections 5.3, 5.5, 5.6 | VALID |
| Theorem 6.1, Lemmas 6.2 to 6.9, Proposition 6.10, Lemmas 6.11, 6.12 | VALID |
| Proposition 7.1, Remark 7.2 | VALID |
| Lemmas 8.1, 8.2, Sections 8.2 to 8.4 | VALID |
| Remarks 9.1, 9.2, 9.3 | correct (sketches) |

## 4. Issues

### Issue 1 (minor). Section 1.7: what is known on (Q1)

(Q1) is stated here for all large M and all exceptional sets. The quoted theorems have a, b -> infinity: Theorem C of [SHARP] needs a_j, b_j -> infinity also in its proof, and [SOU] states its results for a, b -> infinity. So "the answer to (Q1) is yes" does not follow from the quotation if |E| or |Sigma| stays bounded. For a condition on the whole line the claim is true, and Lemma 6.5 of this paper proves it. Take beta' = 1/(2C_A), alpha = 1 + |E|, rho = e^(-M), and let (1+|E|)(1+|Sigma|) <= cM. With xi_* = 0, Xi = Sigma the lemma gives that the norm of f^ on the negative half-line is at most exp(C(1 + 2 C_A c M) - M/2) -> 0. If f^ = 0 on (-infinity, xi_0), the same bound holds with Xi = [xi_0, xi_0+1). So f = 0.

Old (main.tex, line 169):

```latex
If one of the two conditions holds on the whole line, then the answer to (Q1) is yes \cite[Theorem~C]{SHARP}. If one of the two exceptional sets is an interval $(-a,0)$, then the answer is yes with a sharp constant \cite{SOU}.
```

New:

```latex
If one of the two conditions holds on the whole line, then the answer to (Q1) is yes. For $|E|,|\Sigma|\to\infty$ this is \cite[Theorem~C]{SHARP}; in general it follows from Lemma~\ref{l:period}, applied first with $\xi_*=0$ and $\Xi=\Sigma$, and then again and again with $\Xi=[\xi_0,\xi_0+1)$ and $\xi_*=\xi_0+1$, if $\hat f=0$ on $(-\infty,\xi_0)$. If one of the two exceptional sets is an interval $(-a,0)$ and $|E|,|\Sigma|\to\infty$, then the answer is yes with a sharp constant \cite{SOU}.
```

### Issue 2 (cosmetic). (1.1) is Theorem 2.2 of [N93]; Corollary 2.3 is its form for majorants

Old (main.tex, line 55):

```latex
Nazarov proved an uncertainty principle for this kind of smallness on the whole line \cite[Corollary~2.3]{N93}:
```

New:

```latex
Nazarov proved an uncertainty principle for this kind of smallness on the whole line \cite[Theorem~2.2 and Corollary~2.3]{N93}:
```

### Issue 3 (cosmetic). Morgan's paper treats x -> +-infinity, not half-lines

Old (main.tex, line 169):

```latex
For pointwise decay on half-lines see Morgan \cite{Mor}, Nazarov \cite[Section~2.3]{N93} and \cite{OSM}.
```

New:

```latex
The model for pointwise decay is Morgan's theorem \cite{Mor}. For pointwise decay on half-lines see Nazarov \cite[Section~2.3]{N93} and, with one of the two conditions in distribution, \cite{OSM}.
```

### Issue 4 (cosmetic). Section 1.6 names the constant C_0; the proof uses C_5

Old (main.tex, line 156):

```latex
We smooth $S$ with a kernel whose Fourier transform vanishes for $|y|\ge C_0M/(8r)$. Then only pairs in $E$ with $|y|<C_0M/(8r)$ are left,
```

New:

```latex
We smooth $S$ with a kernel whose Fourier transform vanishes for $|y|\ge CM/r$. Then only pairs in $E$ with $|y|<CM/r$ are left,
```

### Issue 5 (cosmetic). Language

Old (main.tex, line 131):

```latex
Another case are \emph{critical chains}: suppose
```

New:

```latex
Another case is that of \emph{critical chains}: suppose
```

### Issue 6 (cosmetic). [Mal] has a new title and is accepted (as quoted in part I)

Old (main.tex, line 863):

```latex
\bibitem{Mal} B.~Malman, \emph{Spectral clumping for functions decreasing rapidly on a half-line}, arXiv:2310.20188 (2023).
```

New:

```latex
\bibitem{Mal} B.~Malman, \emph{Spectral clumping for functions and distributions decreasing rapidly on a half-line}, Amer. J. Math., to appear; arXiv:2310.20188.
```

### Issue 7 (cosmetic). The macro \supp is not used

Old (main.tex, line 34):

```latex
\DeclareMathOperator{\supp}{supp}
```

New:

```latex
(delete the line)
```

## 5. Optional improvements

**O1.** Remark 9.1: with the bound as printed, the sum over n of the squared norms outside of the intervals diverges like the sum of 1/n. The true size has a factor 1/n (from Mehler's formula; test for n = 5, 20, 80: the quotient is between 0.99 and 1.32), and then the sum converges.

Old (main.tex, line 844):

```latex
for every $\eta>0$ we have $|f_1(-n+\tau)|\le C_\eta e^{-(2\pi-\eta)n|\tau|}$ for
```

New:

```latex
for every $\eta>0$ we have $|f_1(-n+\tau)|\le\frac{C_\eta}ne^{-(2\pi-\eta)n|\tau|}$ for
```

**O2.** Quote the question of the source, as in part II.

Old (main.tex, line 59):

```latex
Then he asked what happens if the smallness is known only on a half-line \cite[end of Section~2.3]{N93}.
```

New:

```latex
Then he asked: ``What happens if the condition of fast distribution decrease is one-sided (i.e., it holds only on one of the semiaxis)?'' \cite[end of Section~2.3]{N93}.
```

**O3.** Section 1.6: where f^ minus the transform of the far part is small.

Old (main.tex, line 162):

```latex
is analytic in the lower half-plane, and on $\Rm$ it is small outside of $\Sigma$.
```

New:

```latex
is analytic in the lower half-plane, and on $(-\infty,-\frac65r)$ it is small outside of $\Sigma$.
```

All replacements were built together in a copy: 23 pages, no undefined references, no overfull boxes.

## 6. Quoted results and literature

| Item | What I compared | Result |
|---|---|---|
| [SHARP] Corollary B | companion paper | the same statement |
| [SHARP] Theorem C, [SOU] | companion papers | Issue 1 |
| [OSU2] Theorem 1.2, Section 1.3; [OSU] | companion papers | correct; (Q1) is slightly stronger here than there |
| [N93] | as quoted in parts I, II and in [SHARP]; the article itself was not opened | Issues 2, 3 |
| [BE], [LO], [Mor] | Crossref | correct |
| [Mal] | arXiv, list of accepted papers of the journal | Issue 6 |

A short search (30 December 2026) found no other quantitative theorem with two one-sided conditions in distribution.

## 7. The sheet N130

The sheet still has the older forms (Theorems I, K, P, Q, Corollaries M, R: window up to M^3, log^5, a condition on X). They are weaker than the theorems of the paper and do not contradict them. When the paper is final, the sheet should name the paper, replace M^3 by C_0 M, delete the condition log_2 X <= e^(sqrt M), write log^4, and say that Theorem 6.1 was derived again in the paper audit. The exact texts belong to the merge.

## 8. Formal points

- Own build (three runs): 23 pages, no undefined references, no overfull or underfull boxes; the text is identical with main.pdf.
- First line, author line and pdfauthor "Curated by Paata Ivanisvili"; the sentence "The proofs in this paper were generated using Grok Bot using Grok Build." is in the Acknowledgments. No other product names, no e-mail addresses, no comments in the source except the first line.
- The abstract has 1482 characters. All ten references are cited. check_constants.py was run: all bounds are satisfied.
