Curated by Paata Ivanisvili

# STATUS: paper/riesz-square-function

Status: MERGED (both paper audits: ACCEPT WITH FIXES, all fixes applied); not final: the sentence on part A2 below is inserted when the record of `targets/riesz-null-forms-integer` on the five sheets is written.

- Title: "Riesz transforms of measures as sums of square functions". 22 pages, `amsart`, 50 references. No code: no proof uses a computation.
- Problems N037, N041, N045, N050, N056; for good pairs also another proof for N046. Target: `targets/riesz-square-function/`.
- Range of the theorems: "good" pairs only (all 1 < s < d if d <= 11; min(s,d-s) <= s_d if d >= 12, s_d decreases to 3). The larger range of `targets/riesz-null-forms-integer/` (all s if d <= 50; s <= 13 in every dimension; d-s <= 3; further rectangles) is not in the paper; the abstract and Section 1.8 name it and cite the sheets N041 and N050.
- Paper audits: `AUDIT_paper_1.md` (0 fatal, 1 major, 7 minor), `AUDIT_paper_2.md` (0 fatal, 1 major, 3 minor). The major point is the same in both: the sentences that called the other pairs open. Changes: `REVISIONS.md`.

| file | md5 |
|---|---|
| `main.tex` (1099 lines) | 207b02a18afc89837b51a798f3e8651b |
| `main.pdf` (22 pages) | d4580b9dd7b2534c7d5e9c9e609be322 |
| `AUDIT_paper_1.md` | 04bb278a261bfba8384035be28cfc99b |
| `AUDIT_paper_2.md` | d2dd8846b176a2e1a25c8dd72a81050f |
| audited draft 1, `main.tex` | 915cce38f10b568d82267c5c3ea8d36e |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no warnings, no undefined references, no overfull or underfull boxes. The md5 of the PDF changes with every build. No git command that writes was run.

## Prepared for part A2 (to be inserted after the record)

In Section 1.8, last paragraph, after "if $s$ is an integer, they even satisfy $d\ge53$.":

```latex
For some of them no such kernel exists: if $s\ge62$ and $d-s\ge36$, or if $s\ge32$ and $d-s\ge60$, then among all kernels $B_x+N_x$ that are continuous functions of $p,q,r$, homogeneous of degree $-2s$ and bounded in absolute value by a constant times $(\max\{p,q,r\}\min\{p,q,r\})^{-s}$, the trivial one, $2(s-1)K(x-y)\cdot K(x-z)$, is the only one whose form is non-negative for every $x$ \cite{N041}.
```

This is Theorem 6 with Theorem 4(ii) of `constructor_A2.md`. The paper with this sentence was built: 22 pages, no warnings.
