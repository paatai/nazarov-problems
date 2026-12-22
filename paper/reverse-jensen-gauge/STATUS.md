Curated by Paata Ivanisvili

# STATUS — paper/reverse-jensen-gauge

**Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)**

Final version of Monday 21 December 2026, 18:11 PT.

- Title: "A supermartingale proof of the reverse Jensen inequality for the conditional gauge". 13 pages, `amsart`.
- Target: `targets/reverse-jensen` (problem N174; question of Frazier, Nazarov and Verbitsky, J. Lond. Math. Soc. (2) 90 (2014), Section 1, after Theorem 1.2).
- Checks of the results: they passed the hostile audit A (VALID, six small fixes) and the blind reconstruction A, level 1 (P1–P4 VALID by a different proof); coordinator's verdict: VERIFIED (`targets/reverse-jensen/AUDIT.md`). They are recorded on the problem sheet N174.
- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed. The paper does not rely on a computation, so there is no code folder.

| File | md5 |
|---|---|
| `main.tex` | 5024d8cf2dca501fe05b02aa37267678 |
| `main.pdf` (13 pages) | bf970e246e664049adb600101d9887a9 |

## Paper audits

Both audits read the version with md5 7a714d8723ae8629c78480ed009b0404 (`main.tex`, 12 pages).

| Audit | md5 of the report | Verdict |
|---|---|---|
| `AUDIT_paper_1.md` | f5e8e66619b79462232d7c60555609c8 | ACCEPT WITH FIXES: FATAL 0, MAJOR 0, MINOR 11 (m1–m11) |
| `AUDIT_paper_2.md` | ec02db1cf87bc5cb7a7a1602fb0956a0 | ACCEPT WITH FIXES: FATAL 0, MAJOR 0, MINOR 7 (M1–M7) |

**Applied fixes: m1–m11 and M1–M5, M7.** Second metric function for the ratio of the source (m1); exponent β = n − 2 in the example of Section 1.4 (m2); points x in Theorem 2(a) (m4); killed Green function (m5); control function in the theorem of Bogdan, Hansen and Jakubowski (m6); hypotheses of Remark 3.3 (m7 with M4); publication data of Frazier–Verbitsky (m8 = M2); credits to Hansen–Netuka for Lemma 5.1 (M1) and to Kalton–Verbitsky for quasi-metric kernels (M3); letter for the jump rates in Section 6 (M5); abstract and wording (m3, m9–m11, M7). No theorem, lemma or proof was changed otherwise.

**Where the text differs from an audit:**
- M6 (two more references) is called optional by the auditor and is not in the paper.
- M1: "on E_h the function h can take the place of m in (1), with the constant 4κ²" instead of "h is itself a modifier of G on E_h", because the word modifier is not defined in the paper.
- M3: the credit stands at the place where quasi-metric kernels are mentioned, not at the beginning of the paragraph.
- m1: "the function D of Lemma 4.1 for ϱ in place of d" instead of "the metric that belongs to ϱ", because D(u,u) > 0 is possible.
- m5: the reason given by the auditor was added (Brownian motion, V not connected). m4: the order of the words is that of part (b).

Remark 3.3 (kernels) stays: both auditors checked it, audit 2 with an independent proof for arbitrary kernels.

**Section 5.1, third paragraph (transience of X), read again line by line at the merge: correct, unchanged.** If h(x) < ∞, then G(x,y) < ∞ for some y (for a limit h take y = y_j with j large); by symmetry G(·,x) is finite at y, and the argument for (26), started at y and applied to G(·,x), gives G(·,x) < ∞ almost everywhere. Since the measure is σ-finite, g = a/(1 + G(x,·)) with an integrable a > 0 (and g = 1 on the null set) has u(x) < ∞ for its potential u. The function u is excessive and Borel, so u < ∞ almost everywhere by the same argument, started at x. The potential of g1_{B_n} is at most u ≤ n on B_n; from any starting point the path meets B_n first at a point of B_n (u is right-continuous along the paths), so the bound n holds everywhere. Division by 2^n n and summation give the function g_0; the null set {u = ∞} contributes 0. Getoor and Glover (Sections 1, 2, 5) assume exactly this for Borel right processes and Borel excessive h.

## Sheet N174 (proposed, not applied)

Neither audit asks for a change of the problem sheet. The points below also apply to its text. Each old text occurs exactly once in the version with md5 513b23f4ac42f92bffb66d2da9205b44; all replacements together were compiled on a copy (5 pages, no warnings).

| Point | Old | New |
|---|---|---|
| m6 | `If the kernel is small on each slice and bounded from` | `If, relative to a control function, the kernel is small on each slice and bounded from` |
| m8 = M2 | `in uniform domains}, arXiv:2011.04083.` | `in uniform domains}, Pure Appl.\ Funct.\ Anal.\ \textbf{7} (2022), 993--1024; arXiv:2011.04083.` |
| M1 | `with $K=4\kappa^2$. The metrization lemma` | `with $K=4\kappa^2$; this is due to Hansen and Netuka \cite[Proposition~8.1]{HN}. The metrization lemma` |
| M1, before `\bibitem{CM}` | | `\bibitem{HN} W.~Hansen, I.~Netuka, \emph{On the Picard principle for $\Delta+\mu$}, Math.\ Z.\ \textbf{270} (2012), 783--807.` |
| M3 | `for a quasi-metric kernel $K$ on a` | `for a quasi-metric kernel $K$ (a class studied before by Kalton and Verbitsky \cite{KV}) on a` |
| M3, before `\bibitem{CM}` | | `\bibitem{KV} N.~J.~Kalton, I.~E.~Verbitsky, \emph{Nonlinear equations and weighted norm inequalities}, Trans.\ Amer.\ Math.\ Soc.\ \textbf{351} (1999), 3441--3497.` |
| m1 | `(there $D(x,\cdot)/D(y,\cdot)$)` | `(there $\widetilde D(x,\cdot)/\widetilde D(y,\cdot)$, with $\widetilde D$ as in Step~1, but for $m(u)m(w)/G(u,w)$ in place of $d$)` |
| m2 | `one can take $\xi(z)=(n-2)` | `one can take $\beta=n-2$ (instead of $2\log_2K$), and then $\xi(z)=(n-2)` |
| m10 | `the infimum allows to skip` | `the infimum allows one to skip` |
| m11 | `collects in the mean at most` | `collects on average at most` |
| audit 2, Section 4 (citation index: 25 works, four from 2026) | `(three of them from 2026)` | `(four of them from 2026)` |

## Sources used

| File | md5 |
|---|---|
| `constructor_A.md` (version with the fixes F1–F5) | 88477f00588ba6116b7629acde209674 |
| `audit_hostile_A.md` | e60165e21192de4ae31d2fec3bf081fe |
| `blind_reconstruction_A.md` | 5dbf2cb153c2afb42d619e4b5e03a706 |
| `AUDIT.md` | 42666f81c7b6bc614e39b530a4af8fd1 |
| `code_audit_A/n174_text.tex` | 15a0c65d12739a5ce6f31b734047b217 |
| N174 `problem.tex` | 513b23f4ac42f92bffb66d2da9205b44 |

## Map: statements of the paper → sources

| Paper | Source |
|---|---|
| Theorem 1 (domains, 0 < α ≤ 2) | sheet, Theorem; constructor, Theorem C; blind, Section 3.2 |
| Theorem 2 (a) (right processes, excessive limits h) | constructor, Theorem C with F1, F2; blind, Sections 3.3, 3.6; sheet (i) |
| Theorem 2 (b) (exit from an open set) | constructor, E1; blind, Section 4; sheet (iii) |
| Theorem 3 (one-sided form) | constructor, Theorem B; blind, Section 2; sheet (ii) |
| Theorem 4 (example) | constructor, Proposition D; verified exactly in the audit, Section 4; sheet |
| Lemma 2.1 (supermartingale), Lemma 3.1 (tail integral) | constructor, Lemmas 1, 2 |
| Proposition 3.2 (Khas'minskii's lemma with a scale) | constructor, Theorem A and Section 3 |
| Remark 3.3 (kernels) | constructor, Remark 6.2; audit, Section 3; sheet |
| Lemma 4.1 (metrization) | constructor, Lemma 3 |
| Lemma 5.1 (Ptolemy) | FNV, Lemma 2.2; constructor, Step 2; the reduction to one case as in the blind report, Lemma 3 |
| Section 7 (second proof) | blind, Sections 1, 2, 3.5; announced on the sheet ("A second proof") |

## Fixes of the audit of the target (in the text since the first version)

F1 (class of processes, Getoor–Glover for the Doob transform): Theorem 2, Sections 2.1, 5.1. F2 (meaning of the conditioning if {y} is not polar): Theorem 2 and end of Section 6. F3 (what is not done with iterates): Section 1.5. F4 (credits: Bogdan–Hansen–Jakubowski, Bogdan–Jakubowski–Sydor, Cranston–McConnell; the argument of the source can be adapted to Theorem 3): Section 1.3. F5 (search record): not for a paper. F6 (which mean stands on the right in the exit version; convention Ψ(x) = ∞; the sense of "probabilistic"; what remains): Theorem 2 (b) with the text after it, (8), Sections 1.1, 1.5.
Correction of the blind report: the symmetric case of Theorem 3 with an exact kernel is Theorem 3.1 of the source (Section 1.3).

## Deviations from the report

1. The scale lemma (Proposition 3.2) is stated only for the starting point x; the bound for other starting points is left out.
2. γ = 2/(1+‖T‖), so that one formula covers ‖T‖ = 0; the constant changes accordingly.
3. The Green function of the example is verified directly, formula (30), instead of by the resolvent formula. The formula is the same.
4. Left out: the non-symmetric version E2, the exponential tail E3, E4, the conditional form E5, the remark on the exponent 1/2, the ultrametric supplement of the audit, all numerics, the second example of the blind report.
5. "Points are polar" is replaced by G(y,y) = ∞, which is all that is used.
6. Formulas of the paper have simple numbers (1)–(33), because the quotation contains the numbers (1.7)–(1.10) of the source.
7. Added credit: Frazier–Verbitsky, arXiv:2011.04083, have the two-sided bound for Brownian motion conditioned to leave a uniform domain at a boundary point (read in the TeX source).

## Points that a referee should check first

1. Proposition 3.2: the two choices in the infimum (small steps, big steps), the use of (20) with the factor exp(λδ), and Lemma 3.1 with open tails if π has atoms on level sets of ξ.
2. Lemma 2.1 for the start at x, where Ψ(x) = ∞ but Φ(x) < ∞.
3. Theorem 3: U(w, {d(x,·) = 0}) = 0 for all w, and the direction of the triangle inequality for a non-symmetric d.
4. Theorem 2 (b): the quasi-metric belongs to the full process, the norm to the killed one.
5. Section 5.5: the facts on the Green function of the killed Brownian and stable processes, and their references.
6. Section 7: Lemma 7.1 and (33).
7. Section 5.1, third paragraph (transience of X, needed only for the exact hypotheses of the reference for the h-transform): this short argument is not in the sources. Both auditors checked it, and it was read again at the merge (see above): correct.

## Bibliography

Data checked on 21 December 2026 against the DOI registry (all entries with a DOI) and arXiv. The registry gives volume 79 for Doob 1957; the volume is 85. The source (arXiv version, TeX) was read again for the quotation and for the numbering. Not opened for this paper: Khas'minskii, Frink, Heinonen, Kechris, Dellacherie–Meyer, Doob, the book on stable processes. Getoor–Glover, Section 5, was read in an online text version: the existence of the h-transform is stated there as well known. The standing assumption of that paper is that X is transient; Section 5.1 shows in a few lines that this is automatic here. Chung–Walsh, Chapter 11, is cited too (not opened; the chapter number is taken from a paper of Fitzsimmons and Getoor, Potential Anal. 2009). Section numbers of Chung–Zhao and of the book on stable processes were checked against their tables of contents. Bogdan–Hansen–Jakubowski, Theorem 3.2, and Bogdan–Jakubowski–Sydor are quoted from the audit, which opened them. The quotation from arXiv:2011.04083 was checked in the TeX source.
Added at the merge: Hansen–Netuka (Math. Z. 270) and Kalton–Verbitsky (Trans. Amer. Math. Soc. 351), data from the DOI registry; the source credits both (end of its Section 3; Section 1). The numbers Proposition 8.1 and Corollary 8.2 are those given by Frazier and Verbitsky 2017 before their Lemma 3.4; audit 2 opened the preprint, and its text was compared at the merge: Proposition 8.1 is Lemma 5.1 for h = G(·,y). Frazier–Verbitsky on uniform domains has appeared: volume, number and pages were confirmed on the page of the journal. The definition of transience and the statement on the h-transform of a Borel right process with a Borel excessive function were compared again with the text of Getoor and Glover.
