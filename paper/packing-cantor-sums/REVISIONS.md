# Revisions — paper/packing-cantor-sums

## Revision 1
Written 2026-12-08, finished about 15:55 UTC by the system clock; the writer ran no git commands that write.

- Revision 0 (audited): `main.tex` md5 28eb6ace73920c8d8b934be1f24f0318 (696 lines); `main.pdf` md5
  6a02727ace0f07527c1ceabfdb3d13c8; 14 pp.
- **Revision 1: `main.tex` md5 798c03a416d40d40a05c5cda0304e672 (699 lines); `main.pdf` md5
  8d8248f7ee2871610428f4fa04581902; 15 pp.**
- Audits:
  - Paper audit 1 (`AUDIT_paper_1.md`, md5 48225d1cc789482812d8305d39eadece) returned PASS WITH FIXES, with required
    fixes R1 and R2.
  - Paper audit 2 (`AUDIT_paper_2.md`, md5 b16a657429f0068a8ac7c1d6976cced6) returned PASS WITH FIXES, with required
    Fixes 1, 2 and 3(a)–(c), all in §1.5 and the bibliography.
- Revision 1 applies every required fix, each with the auditor's exact text. No statement, proof or constant of a theorem,
  proposition, lemma, corollary or remark changed. Line numbers below refer to revision 1.

| # | Location | Change | Audit |
|---|---|---|---|
| 1 | §1.5 "Relation to earlier work", second paragraph (line 132), the sentence "Applied to $F=C_a\times C_b$, the projection theorem gives …" | "for almost every $\lambda>0$ and every pair (Remark~\ref{rem:lambda})" → "for almost every $\lambda>0$ and every pair with $d_a+d_b<1$ (Remark~\ref{rem:lambda})" | audit 1 R1 and audit 2 Fix 2, which address the same sentence. One wording is used, audit 2's, which matches Theorem A, the abstract and the text inserted next to it. Audit 1's "with $s<1$" is equivalent, since s = d_a + d_b (§1.2); R1's replacement sentence with this substitution is what the paper now reads |
| 2 | §1.5, line 132, after "In Theorem~\ref{thm:A} the parameter is the contraction ratio $b$ instead." | Inserted: "With this parameter, Peres and Solomyak \cite[Theorem~1.1(a)]{PSo} proved that $\dimH(K+C_b)=\dimH K+d_b$ for every compact set $K\subset\R$ and almost every $b\in(0,\frac12)$ with $\dimH K+d_b<1$; for $K=C_a$ this gives $\dimH(C_a+C_b)=d_a+d_b$ for every $a$ and almost every $b\in(0,b^*(a))$, as they note in their discussion of the sets $K_\gamma+K_\lambda$. Theorem~\ref{thm:A} is the analogue of this statement for packing measure." | audit 2 Fix 1 (verbatim) |
| 3 | §1.5, line 132, after "… has zero Hausdorff measure and positive and finite packing measure in its dimension." | Inserted: "They also proved results of this kind with the contraction ratio as the parameter, so that the dimension varies with the parameter: for one-parameter families of homogeneous self-similar sets on the line that satisfy a transversality condition, the packing measure in the similarity dimension is positive and finite for almost every parameter at which this dimension is less than $1$; for instance, for almost every $\lambda\in(\frac14,\frac13)$ the set of all sums $\sum_{n\ge0}a_n\lambda^n$ with $a_n\in\{0,1,3\}$ has zero Hausdorff measure and positive and finite packing measure in its dimension $\log3/\log(1/\lambda)$ (see \cite[\S\S4.1, 5]{So23})." | audit 2 Fix 3(a) (verbatim) |
| 4 | §1.5, line 132 | Deleted: "The one step that we did not find in those papers is the treatment of the exponent $s(b)=d_a+d_b$, which varies with the parameter: the localization of the parameter in Lemma~\ref{lem:interval}, the identity $2^{-k}=b^{kd_b}$ in \S\ref{subsec:proof51}, and the count of Lemma~\ref{lem:count}." Replaced by: "As in the families of \cite{PSS} just mentioned, the exponent $s(b)=d_a+d_b$ varies with the parameter; here this is handled by the localization of the parameter in Lemma~\ref{lem:interval}, the identity $2^{-k}=b^{kd_b}$ in \S\ref{subsec:proof51}, and the count of Lemma~\ref{lem:count}." | audit 2 Fix 3(b) (verbatim) |
| 5 | Bibliography, lines 690–691, between [PSo] and [TT] | New entry: "\bibitem[So23]{So23} B.~Solomyak, \emph{Notes on the transversality method for iterated function systems---a survey}, Math. Comput. Appl. \textbf{28} (2023), no.~3, Paper No.~65, \href{https://doi.org/10.3390/mca28030065}{doi:10.3390/mca28030065}." | audit 2 Fix 3(c) (verbatim) |
| 6 | Appendix A, paragraph after Table 1 (line 645), first sentence | "For the four irrational pairs with $s<0.8$, the values stay …" → "For the first four pairs of Table~\ref{tab:corr}, which are irrational with $s<0.8$, the values stay …" | audit 1 R2 (verbatim) |

### Checks by the writer
- Each original string occurred exactly once in revision 0. After the edits, a whitespace-normalized comparison finds every
  replacement text of audit 2 (Fixes 1, 2, 3(a), 3(b), 3(c)) and audit 1's R2 verbatim in `main.tex`. For R1, the paper has
  audit 1's sentence with "with $s<1$" replaced by "with $d_a+d_b<1$", as explained in change 1. `diff` against revision
  0 shows changes only on lines 132 and 645 and the three new lines 690–692 of the bibliography.
- [So23], bibliographic data, checked on Crossref (doi:10.3390/mca28030065): "Notes on the Transversality Method for
  Iterated Function Systems—A Survey", Boris Solomyak, Mathematical and Computational Applications 28, issue 3,
  article 65, published 2023-05-04. This agrees with the entry.
- [So23], content of the cited sections, checked on the journal's open-access PDF (kept in /tmp only):
  - §4.1: Λ_λ = {Σ_{n≥0} a_nλ^n : a_n ∈ {0,1,3}}, s_λ = log 3/|log λ|, and subcritical λ ∈ (1/4, 1/3). The survey says:
    "It was shown by Y. Peres, K. Simon, and the author [29], using another version of transversality, that for
    Lebesgue-a.e. λ in this range the Hausdorff measure is zero, whereas the packing measure is positive and finite."
  - §4.2: the families {λx + d_j} have the contraction ratio λ as parameter, with similarity dimension log m/(−log λ).
  - §5: "In [29], Peres, Simon, and the author studied families of homogeneous self-similar IFSs with overlaps on the line.
    It was shown that under the transversality condition in the 'subcritical' parameter region, the packing measure of
    the attractor in its dimension is positive and finite for almost every parameter."
  - [29] of the survey is [PSS] (Israel J. Math. 117 (2000), 353–379).
- [PSo], checked on a public copy of the journal PDF (kept in /tmp only):
  - Theorem 1.1(a): K is compact, and J is an interval on which the family {C_λ} satisfies strong separation. For almost
    every λ ∈ J with dim_H K + dim_H C_λ < 1, dim_H(K + C_λ) = dim_H K + dim_H C_λ.
  - Their K_λ = {(1−λ)Σ a_nλ^n : a_n ∈ {0,1}} is the paper's C_λ, and strong separation holds for every λ < ½.
  - In the discussion of Figure 1, "Theorem 1.1(a) says that in this region for a.e. point on each horizontal line, (and so
    by symmetry, every vertical line), dim_H(K_γ+K_λ) = dim_H K_γ + dim_H K_λ."
  - Their §2 ("Absolutely continuous convolutions and proof of Theorem 1.1") contains "we need to restrict the measure µ
    to a fixed cylinder set W of the order N_I". This confirms the paper's existing pointer "the device of [PSo, §2]".
- Build: four pdflatex passes, in /tmp and then in place. There are no warnings, no undefined references and no over- or
  underfull boxes, and the auxiliary files are removed. The result has 15 pp.
  - The PDF CreationDate is 2026-12-08 15:50:15 UTC. A rebuild with `SOURCE_DATE_EPOCH=1796745015` and
    `FORCE_SOURCE_DATE=1` reproduces md5 8d8248f7ee2871610428f4fa04581902.
- With `\fixedpairfalse`, the build takes four clean passes and gives 11 pp., as in revision 0. All edits are outside the
  `\iffixedpair` blocks.
- Unchanged:
  - all 53 label numbers (theorems, sections, equations, Table 1), compared between the `.aux` files of the two
    revisions;
  - lines 1–60 (preamble, author line, metadata, abstract);
  - the acknowledgment line;
  - `code/`.

### Optional suggestions not applied
The instructions for revision 1 allow only the required fixes, so these are not applied:
- audit 1 O1–O8. O1 would align the §7 sentence "for four irrational pairs with $s<0.8$" with R2. That sentence is
  accurate as it stands, since it does not say "the four".
- audit 2 O1–O4.

## Version 1.1 (23:26 PT, 21 December 2026): credit

Reason: `catalog/recheck/paper_credit_updates_B.md`.

1. Section 1.5. Inserted: "For irrational $\theta$, Anttila and Fraser \cite[Theorem~2.1]{AF} (unrefereed preprint) proved that $C_a+\lambda C_b$ has Assouad dimension $1$ for every $\lambda\ne0$; so, if $d_a+d_b<1$, the quotients $\nu(B(x,r))/r^{d_a+d_b}$ of the measure $\nu=\mu_a*\mu_b$ are unbounded in $x\in C_a+C_b$ and $0<r<1$, but this does not decide the question, because the packing measure depends on the lower densities of $\nu$ at typical points."
2. Acknowledgments. Old: "This work was done with ..." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
3. Version line "Version 1.1, 21 December 2026" on the first page; bibliography as described in `STATUS.md`.

md5: `main.tex` a9b546860b5de23076a6422fc83ab359, `main.pdf` f8ca43ffc67bb2ecf51379aa14918d4e. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (01:57 PT, 22 December 2026): a note on pairs with a very Liouville ratio (sheet N191, item (10)); the paper stays FINAL

Reason: order of the coordinator of 22 December 2026 (second part of the status sentences that recent results made outdated); list `outdated_N191.md`; `targets/packing-cantor-sums-2/AUDIT.md`; sheet N191, item (10).

1. Version line on the first page.
   - Old: `\date{Version 1.1, 21 December 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Section 6, paragraph after the proof of Proposition 6.4.
   - Old: `since they form a null set, and we do not know the answer for any of them; a proof of $\cP^s(C_a+C_b)>0$ for such a pair by Lemma~\ref{lem:criterion}(i) would have to use the lower limit, not a bound valid for all small $r$. So a proof of a positive answer for every irrational $\theta$ cannot rest on bounds for $\cE$ that are uniform in the scale.`
   - New: `since they form a null set, and we do not know the answer for any explicit one; a proof of $\cP^s(C_a+C_b)>0$ for such a pair by Lemma~\ref{lem:criterion}(i) has to use the lower limit, not a bound valid for all small $r$. So a proof of a positive answer for every irrational $\theta$ cannot rest on bounds for $\cE$ that are uniform in the scale. (Note added in version~1.2, December 2026: for every $a$ the set of all $b\in(0,b^*(a))$ such that $\alpha$ is irrational, $\beta(\alpha)=\infty$ and $\cP^s(C_a+C_b)>0$ is comeager in $(0,b^*(a))$ \cite[item~(10)]{N191}. Hence $\beta(\alpha)=\infty$ alone does not force the packing measure to vanish.)`
3. Bibliography, new entry.
   - Old: `\bibitem[NPS]{NPS}`
   - New: `\bibitem[N191]{N191}
Curated by Paata Ivanisvili, \emph{Packing measure of $C_a+C_b$ in the subcritical case}, problem sheet N191 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[NPS]{NPS}`

No theorem, proof or number of a statement changed; the acknowledgment is unchanged.

md5: `main.tex` e537bc1e88ae40d3fbf6adb88dd4fb4d, `main.pdf` 8f51f68968c3686944d4e4a89e71defd. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
