Curated by Paata Ivanisvili

# Revisions — paper/jacobi-higher-order-szego

## Version 1.1 (22 December 2026, 12:44 PT): a dated note; the paper stays FINAL

Before: `main.tex` md5 46313e319d855798f3564dbb7a6d77b7, `main.pdf` md5 59e01906d6eb45dfa09426f14efbb9ca, 24 pages, 24 references. After: `main.tex` md5 5ad688826e5865fda66e0f1215e7e064, `main.pdf` md5 3a31bde3d6722fc857a0c41b6ee82f12, 24 pages, 25 references. The exact change is `note_v1.1.diff`; `patch -R -p1 < note_v1.1.diff` restores the old `main.tex` (tested).
No theorem, no proof, no number of a statement and no older sentence was changed. The new sentences were not read by the paper auditors.

| Outdated place | Reason | Change |
|---|---|---|
| Section 1.6 ("This is open even for one zero of multiplicity 4 at a point x_0 ≠ 0") | known now if A(±2) ≠ 0: for all J if the zeros in (−2,2) have multiplicity at most 4; for dj ∈ ℓ⁶ if they have arbitrary multiplicities | note at the end of the section |
| Section 10, items 1 and 2 (general coefficients; whether (1.10) is right for all α → 0; a formulation in p_n and q_n; eigenvalues outside [−2,2]) | the same results; for one zero of multiplicity 4 in (−2,2) the condition is written out in p_n and q_n | note at the beginning of the section |
| References | | new entry [II] |

Section 10, items 3 and 4, and the sentence on multiplicities larger than 6 in item 2 are not affected (for α ∉ ℓ⁶).

Text of the notes:

> \emph{Note added in version~1.1 (22 December 2026).} For $A(\pm2)\ne0$ the problem has been solved in part since: an exact condition is known for all $J\in\cJ$ if all zeros of $A$ in $(-2,2)$ have multiplicity at most $4$ \cite[Theorem~2]{II}, and for all $J$ with $\ddj\in\ell^6$ if these zeros have arbitrary multiplicities \cite[Section~1.7]{II}.

> \emph{Note added in version~1.1 (22 December 2026).} Items~1 and~2 have been answered in part since, see the note in Section~\ref{ss:open}; in particular, if $A$ has only one zero in $[-2,2]$, which is in $(-2,2)$ and has multiplicity $4$, then the condition is known for all $J\in\cJ$, in terms of $p_n$ and $q_n$ \cite[Corollary~1.1]{II}.

> Curated by Paata Ivanisvili, \emph{A Jacobi counterpart of Simon's higher-order Szeg\H{o} conjecture, II}, companion paper, 2026 (\path{paper/jacobi-higher-order-szego-2/main.pdf} in the same repository).

Sources: `paper/jacobi-higher-order-szego-2` (version 1, final): Theorem 2, Corollary 1.1, Section 1.7. The statement on dj ∈ ℓ⁶ is Theorem 15 of the sheet N149 (hostile audit and blind reconstruction, both VALID; `targets/jacobi-higher-order-general/AUDIT.md`). It is cited by the section and not by a theorem number, because version 2 of the second paper will contain it as a theorem. Version 2 should keep the numbers Theorem 2, Corollary 1.1 and Section 1.7.
