Curated by Paata Ivanisvili

# REVISIONS: "Lower bounds for the variance of the number of nodal components of Gaussian fields"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 (20 pages) | d226b42da80ddc5e5eb450777a8ee399 | read completely by both paper auditors: all proofs complete and correct, 0 fatal, 0 major |
| **final** (21 pages) | 44aec3703c3846aab39f7dd8218ed8f2 | this version, 22 December 2026 |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (F1–F15, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (1–8, `code_audit2/fixes.diff`). All 23 points are applied. The table lists every change.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Abstract; Corollary 5 and the sentence after it | d ≥ 2 ("on such fields", "in all dimensions d ≥ 2") | F1 | – | A1 |
| Section 1.1 | C³ sample paths in the quoted theorem | F2 | – | A1 |
| Section 1.1, [BMM22], [BMM25] | numbers refer to the arXiv versions; version 2 given | F9 | – | A1, shortened |
| Section 1.2, definition (i) | the class C^{3+ν,3+ν} explained | F10 | – | A1 |
| Section 1.2, sums of harmonics | the reason for γ = 1 near the antipodal point | – | 1 | A2 |
| Section 1.2, after Corollary 5 | relation to Conjectures 2.21, 2.22 and Question 2.23 (3) of the paper of 2022 | F3 | – | A1, extended to rectangles; one sentence says that the question stays open for the random plane wave |
| Section 1.3, lower bounds | what is expected for the plane wave at the level 0 | F4 | 5 | A1 |
| the same | Dini derivatives, rectangles | – | 2 | A2 |
| the same, new reference [BMM20] | where the condition on the derivative is verified | F4 | – | A1 |
| the same | hypotheses of two quoted theorems (smooth kernel, decay, excursion sets) | F5 | 3 | A1 (contains A2) |
| Section 1.3, method of Nazarov and Sodin | signs at all critical points with a small value; local extrema | F6 | 4 | A1 (contains A2) |
| Section 1.4 | rank at most \|J\| | F7 | – | A1 |
| Section 1.5 (1) | Question 2.26 of the paper of 2022 | F8 | – | A1 |
| Conventions; beginning of Section 7 | on what the constants depend | F11 | – | A1 |
| Lemma 2.4, proof | marks that are not continuous | F12 | – | A1, reworded |
| Proposition 3.2, Step 2 | the count is measurable | F13 | – | A1 |
| Proposition 3.2, Step 5 | the numbers Δ_e are not unique | F14 | 8 | A1 (one sentence for both) |
| Section 7, proof of (7.1) | credit for the integral-geometric sandwich | – | 6 | A2 |
| Lemma 7.5 | 0 is a regular value of F_a, F′ and F_{a′} | F15 | 7 | A2 (contains A1) |

## Optional additions of audit 1 (checked in `SECOND_CHECK_optional.md`)

- **Included:** Theorem 4 for ellipsoids and parallelepipeds (paragraph after the theorem); squares for the random plane wave (Remark 6.1 and one sentence after Theorem 2).
- **Replaced by a citation:** dimension one. The positivity of the limiting variance is a theorem of Slud (1994). One sentence after Corollary 5, new references [Slu94], [Kra06].

## Added at the merge (asked for by no auditor)

- Section 1.3, upper bounds: the companion paper has the exponent 5/2 in RΩ for every bounded convex open set Ω (draft 1 said "also in discs"); the resulting range cR … CR^{5/2} in discs and squares; one sentence on the components of bounded size (Theorem 1.3 of the companion paper).

No theorem, constant or proof step changed. The numbers of all statements and formulas are those of draft 1; the references are renumbered (three new ones).

## Note of 22 December 2026, 19:35 PT: a note on open questions (3) and (4)

1. `main.tex`, line 208 (inserted)
```
\emph{Note added on 22 December 2026.} Questions (3) and (4) are answered in part in \cite{NVS}. For every $a$ as in Theorem~\ref{t:aniso} the quotient $R^{-3}\Var N(R;F_a)$ has a finite limit as $R\to\infty$, in discs and in squares \cite[Corollary~6]{NVS}; so the order is at most $R^3$. Under the hypothesis of Theorem~\ref{t:aniso}(a) the limit is positive, and $N(R;F_a)$ is asymptotically normal. Whether the limit is positive for every $a$ that is not constant is not known. For other spectral measures see \cite[Theorems~1, 4 and~7]{NVS}.
```
2. `main.tex`, line 895 (inserted)
```
\bibitem{NVS}
Curated by Paata Ivanisvili, \emph{The variance of the number of nodal and level components of stationary Gaussian fields}, companion paper, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `e8d924bd7191f164062c62b275a4846b`, `main.pdf` md5 `b14433121b1c5faa2e8657da365a8b2d`, 21 pages.

## 30 December 2026

Dated note after "which is not local": exponent 1+kappa in `paper/nodal-four-arms`; new reference NFA. No theorem, proof or number of a statement changed. md5 before: `main.tex` e8d924bd7191f164062c62b275a4846b; after: `main.tex` e5295a49cf98308dc1beb06e61615e31, `main.pdf` 8950c6f5dd635a7136e5300805949513.
