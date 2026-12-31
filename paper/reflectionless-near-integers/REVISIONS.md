Curated by Paata Ivanisvili

# REVISIONS: paper/reflectionless-near-integers

| Version | `main.tex` | Remark |
|---|---|---|
| 1 | 05dc71a7cd158b2548123c4ee0499682 | draft, 30 December 2026, 01:30 PT, 9 pages, 8 references; read by both paper auditors |
| **1.1** | 8661d1da0a9efa13d38a8af491eec90d | **final**, 30 December 2026, 02:18 PT, 9 pages, 10 references |

## Version 1 → 1.1

A1 = `AUDIT_paper_1.md`, A2 = `AUDIT_paper_2.md`. These are all changes. No theorem, lemma or formula changed, and all numbers of sections, statements and formulas are the same (compared by a program). The references [6] and [10] are new; the old numbers [6] to [8] are now [7] to [9].

| No. | Place | Change | Source |
|---|---|---|---|
| 1 | Section 2.2, proof of Lemma 2.1 | the hypothesis (1.4) of [1] enters only through [1, Lemma 3.1]; reasons why this lemma holds for the present s, also for ξ → 0 and uniformly in κ | A1 issue 1, A2 item 1; both texts joined |
| 2 | Section 1.3, first sentence | 0 < s < 1: the L² bound assumed by Prat and Tolsa is automatic for 1-nice reflectionless measures ([3, Lemma 7.1] and the T(1) theorem) | A2 item 2a; argument checked by the merger ([JN18], Lemma 7.1 and (3.16), read in the arXiv version; the article [6] was not opened) |
| 3 | References | new [6] Nazarov, Treil, Volberg | A2 item 2b |
| 4 | References, [4] | "(The question is quoted from the arXiv version.)" | A2 item 3 |
| 5 | Section 3, proof of Lemma 3.1, "Size" | the common end point is that of the shortest side and one of the two comparable sides | A1 issue 2 |
| 6 | Section 1.4 | "whereas a small value of the form means that the measure is almost homogeneous about x, also at larger distances" | A1 issue 3 |
| 7 | Sections 1.3, 1.5, source comments | carried out, because Theorem Y has passed its hostile audit and its blind reconstruction (`targets/riesz-random-zoom/AUDIT.md`, version 2): one sentence in Section 1.3, two sentences in Section 1.5, new reference [10] | A1 issue 4, A2 items 4a, 4b (A2 proposed to delete them) |
| 8 | Section 8, source comment after Proposition 8.1 | deleted; the claim in it still waits for a second reader | A2 item 4c |
| 9 | Section 1.2 | for n = 1 and d >= 3 see [1, Theorem 1] | A1 optional 1 |
| 10 | Section 1.3, maximum principle | for s > d−1 the density is assumed to be smooth in [2] | A2 optional 2 |
| 11 | Section 6, before (6.1) | Lemma 5.3 applies because s+κ/2 < n+1 | A2 optional 3 |
| 12 | Section 7, proof of Theorem 2 | \|f\| <= T | A1 optional 3, A2 optional 4 |

### Exact texts of the changes outside proofs

**2.** Old: `for $0<s<1$ and measures whose $s$-Riesz transform is bounded on $L^2(\mu)$, by Prat and Tolsa \cite{PT15};`
New: `for $0<s<1$, by Prat and Tolsa \cite{PT15} (they assume that the $s$-Riesz transform is bounded on $L^2(\mu)$; for a $1$-nice reflectionless measure this follows from \cite[Lemma~7.1]{JN18} and the $T(1)$ theorem for non-homogeneous spaces \cite{NTV});`

**6.** Old: `whereas the form vanishes only on measures that are homogeneous about~$x$.`
New: `whereas a small value of the form means that the measure is almost homogeneous about~$x$, also at larger distances.`

**7.** Section 1.3, new last sentence: `The case in which $s$ is slightly smaller than $d-1$ is treated by a different method in \cite[Theorem~1]{Y}.`
Section 1.5, old: `that are not covered by Theorem~\ref{thm:main}. Among them are the $s$ that are slightly smaller than an integer; there the factor`
New: `that are covered neither by Theorem~\ref{thm:main} nor by \cite[Theorem~1]{Y}, where $s$ is slightly smaller than $d-1$. Among them are the $s$ that are slightly smaller than an integer $2\le n\le d-2$; there the factor`

**9.** New sentence after "if $d\le11$.": `For $n=1$ and $d\ge3$ the corresponding statement is contained in \cite[Theorem~1]{CI}.`

**10.** Old: `(see \cite[Section~1]{EN18}).` New: `(see \cite[Section~1]{EN18}; for $s>d-1$ the density is assumed to be smooth there).`

### Not taken over

- A1 optional 2 and A2 optional 1 (second assertion of Lemma 5.2 for all l, or uniformly in κ): not needed after change 1.
- A2 optional 5 (file of the "unpublished text" in Section 1.4): the text is not in the repository.
- A2 optional 6 concerns `paper/reflectionless-cubic-identity`, Section 1: at its next revision.

## Note on later results (31 December 2026, 08:25 PT)

1. Section 1.5, at the end, added: "(\emph{Note added on 31 December 2026.} The answer is now known to be yes for all $1<s\le1.4012$ in every dimension $d\ge3$, and for $d=3$ also for $1.4012<s\le1.471$ (computer-assisted for $s>\frac43$); see the problem sheet N052 of this project.)"

No theorem, proof or number changed. The new text was not read by the paper auditors. 9 pages. `main.tex` md5 `81fbbe3609b998e7ce8f5676572d43b6` (before: `8661d1da0a9efa13d38a8af491eec90d`), `main.pdf` md5 `c6b68ece04dc8c443820de881b682693` (before: `272594a7aa9e0244c476a1605e04f8a1`).
