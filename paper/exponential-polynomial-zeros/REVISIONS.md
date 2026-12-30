Curated by Paata Ivanisvili

# REVISIONS — paper/exponential-polynomial-zeros

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | cc387a94b7eb6a11a18986758c6b3dd8 | 399 lines, 8 pages; read completely by both paper auditors |
| final | c7e24ec8aa58e0ae1a980cebabc01f6c | 415 lines, 9 pages (22 December 2026, 06:49 PT) |
| **final, revision 1** | c3a6fbd49d70c9e40eef78c567d8e6cc | 9 pages; this version (11:18 PT, 30 December 2026) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (M1, m1–m12, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (F1–F9, `code_audit2/fixes.diff`). These are all changes (26 replacements). No theorem and no constant changed. The only change in a proof of Section 2 is a clause in the proof of Lemma 2.4.

| Place | Change | Source | Text used |
|---|---|---|---|
| Section 1.1, after Problem 1 | ℕ = {1, 2, …} (l = 0 must be excluded) | blind reconstruction of the result, Section 4 | new |
| Section 1.1, before the second quotation | in the paper of 1993 the z_j are the zeros of a polynomial factor of p, and z ∈ [−1/2, 1/2] | A1-m1 | A1 |
| Section 1.1, last paragraph | order of the two sentences; the answer to the second question holds for all z and all zeros | A1-m1, A2-F9 | combined |
| Section 1.2, Chebyshev excess | "bounded" convex domain | A1-m2 | A1 |
| Section 1.3, after Proposition 5 | credit: Voorhoeve used (2 cos z)^(n−1) in the same way (pp. 277–278) | A1-m3 | A1 |
| **Section 1.3, "The term CΔr"** | **false sentence removed** ("For smaller r we do not know whether more than n−1 zeros are possible at all"). New: for n ≥ 3 the sum of e^(ω^k z), ω = e^(2πi/n), has n zeros in the disc of radius (2·n!)^(1/n) < π(n−1)/2, with proof; the open case is that Δr is a small multiple of n | A1-M1, A2-F1 | A1, with n ≥ 3 and the comparison with π(n−1)/2 |
| Section 1.3, "The constant" | the same function; page of Pólya's theorem (p. 287) | A1-m4 | A1 |
| Section 1.4 | definition of "order n" | A1-m5 | A1 |
| Section 1.4 | Tijdeman's Theorem 3 | A2-F5 | A2 |
| Section 1.4 | Voorhoeve's bound 2(n−1) + (4/π)Δr is his Corollary 3.1; Waldschmidt's bound is quoted by van der Poorten and by Voorhoeve | A1-m6 | A1 |
| Section 1.4 | the case l = 1 of Problem 1 was known (Hayman) | A2-F4 | A2 |
| Section 1.4 | van der Poorten, p. 28: Δr ≤ 1/8 and n ≥ 4 (before: < 1/8, n > 4) | A2-F2 | A2 |
| Sections 1.4 and 4.1 | the radius 0.3358 and the distance n/40 are proved in [ESZ] for sums of n exponentials; theorem numbers | A1-m7 | A1 |
| Section 1.4 | the thesis of Voorhoeve was not seen; Tijdeman's review of 1986 | A1-m12 | A1 |
| Section 1.4 | comparison of constants also with Khovanskii and Yakovenko (n ≤ 1.8·10⁶) | A1-m8 | A1 |
| Section 1.5 | factor 1/N!; credit to London and Schwarz | A1-m9 | A1; the credit in other words |
| Proof of Lemma 2.4 | the term (m−j) log(1−j/m) is 0 for j = m | A1 | A1 |
| Proof of Proposition 5(b) | "Now let ε → 0"; before: a wrong reason | A2-F8 | A2 |
| Remark 4.4 | the companion paper now has a note that refers to this paper | A1-m10, A2-F6 | combined |
| **Section 4.1** | the ε of the open question is at most 1/4 (Bessel function, [ESZ, Remark 6.4]); result of Claeys and Wielonsky for two frequencies of the same multiplicity; two new paragraphs | A1-M1, A2-F1, A2-F3 | A2 (1/4; A1 has 1/e) |
| Bibliography | new entries [CW], [LS], [Ti2]; source of the English quotation in [Na2] | A2-F3, A1-m9, A1-m12, A1-m11, A2-F7 | A1, A2 |
| Layout | `\enlargethispage{3pt}` on page 1 removed (not needed any more) | — | — |

Not applied: `code_audit1/optional.diff` (the order of the term CΔr for Δr ≥ θn, θ > 1/e; C = 962 with Voorhoeve's bound in place of Step 2). It is optional, has one check, and was not ordered.

## Other files changed at the merge

- `paper/exp-sum-zeros`: version 1.4, dated note; the quotation from van der Poorten corrected (abstract, Section 1.2). The constant 2/π in the bound (1.10c) of Khovanskii and Yakovenko was compared with the original and was already correct there.
- Sheet N125: link to the final paper; the same quotation corrected in three places.

## Revision 1 (11:18 PT, 30 December 2026): the question of Section 4.1 is answered; the paper stays FINAL

Section 4.1 asked whether there is an absolute ε > 0 such that p has at most n−1 zeros in every closed disc of radius εn (Δ = 1). The answer is yes: Theorem 4.1 of `paper/turan-canonical-mean` (Theorem Q of `targets/turan-constant-four-T`; hostile audit VALID, blind reconstruction PROVED with another proof, two paper audits). Auditor 1 of that paper noticed it (issue C1, `paper/turan-canonical-mean/AUDIT_paper_1.md`). No theorem, proof or number of a statement of this paper changed; the title of Section 4.1 changed. **The new sentences were not read by paper auditors.**

1. Old: `We do not know whether more than $n-1$ zeros are possible if $\Delta r$ is a small multiple of $n$; see Section~\ref{ss:open}.`
   New: `If $\Delta r\le\eps n$ with a small absolute constant $\eps>0$, then there are at most $n-1$ zeros. This was proved after the first version of this paper; see Section~\ref{ss:open}.`
2. Old: `\subsection{An open question}\label{ss:open}`
   New: `\subsection{Discs with at most \texorpdfstring{$n-1$}{n-1} zeros}\label{ss:open}`
3. Old: `\emph{Is there an absolute constant $\eps>0$ such that $p$ has at most $n-1$ zeros in every closed disc of radius $\eps n$?} Such an $\eps$ is at most $\frac14$.`
   New: `\emph{Is there an absolute constant $\eps>0$ such that $p$ has at most $n-1$ zeros in every closed disc of radius $\eps n$?} In the version of 22~December 2026 of this paper the question was open. The answer is yes: by \cite[Theorem~4.1]{CM} there is an absolute constant $\kappa_*>0$ such that $p$ has at most $n-1$ zeros in every open disc of radius $\kappa_*(n-1)$. Together with Tijdeman's bound $3(n-1)+4r$ for $r\ge\kappa_*(n-1)$ this gives another proof of Theorem~\ref{thm:main}, without an explicit constant. Every $\eps$ as in the question is at most $\frac14$.`
4. Old: `Theorem~\ref{thm:main} gives at most $(n-1)+C\eps n$ zeros in a disc of radius $\eps n$. Our proof gives the bound $n-1$ only for small $r$;`
   New: `The constant $\kappa_*$ is not explicit. The proof of Theorem~\ref{thm:main} gives the bound $n-1$ only for small $r$;`
5. Old: `they conjecture their theorem for radii $cn$ with a small constant $c$ \cite[Remark~1.3]{CW}.`
   New: `they conjecture their theorem for radii $cn$ with a small constant $c$ \cite[Remark~1.3]{CW}. For such radii the bound $n-1$ is a case of \cite[Theorem~4.1]{CM}. The conjecture says more, because their theorem contains the asymptotics of the interpolants.`
6. Old: `a positive answer would follow from the following statement: there is`
   New: `the positive answer is equivalent to the following statement, up to the value of $\eps$: there is`
7. Old: `for larger orders the text \cite[\S4.7]{Nov} describes a mechanism, and we could not complete this step.`
   New: `for larger orders the text \cite[\S4.7]{Nov} describes a mechanism, and we could not complete this step. The proof in \cite{CM} is independent of it.`
8. Old: `The best constant in Theorem~\ref{thm:main} is not known either. It lies between $1$ and $3500$.`
   New: `The best values of $\eps$ and of the constant in Theorem~\ref{thm:main} are not known. The second one lies between $1$ and $3500$.`
9. Old: `\bibitem[CW]{CW}`
   New: `\bibitem[CM]{CM} Curated by Paata Ivanisvili, \emph{The canonical mean and Tur\'an's lemma for measurable sets}, companion preprint, version~1, 2026.  \bibitem[CW]{CW}`

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes.
