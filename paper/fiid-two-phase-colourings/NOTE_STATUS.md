Curated by Paata Ivanisvili

# NOTE_STATUS: agreed status of problem N193 (for the writer of this paper)

Written 07:28 PT, 22 December 2026. The same wording is on the sheet N193 and in the index entry. This file changes nothing in `main.tex`.

## Status sentence

> Solved in the literature asymptotically: the least number of colours is (1+o(1)) d/log d as d → ∞. Exact values are known only for d = 3 (Conley, Marks and Tucker-Drob) and d = 4, 6, 7, 10 (this project, with own proofs); the exact value is open for d = 5, 8, 9 and all d ≥ 11.

- The word "asymptotically" always stays.
- The results of this paper (d = 7, d = 10) are an extension. Do not write that the paper solves the question of Lyons and Nazarov, and do not write that the question is open without the words "exact value".

## Which theorem proves what (checked in the sources)

| number | upper bound | lower bound |
|---|---|---|
| all automorphisms, `\chif(T_d)` | Bernshteyn 2023, Theorem 3.9 (`Ber3`) | Rahman–Virág 2017, Theorem 2.1 (`RV`) |
| free group F_n, d = 2n, `\chiG(T_d)` | Bernshteyn 2019, Theorem 1.1 (`Ber`) | Bernshteyn 2022, Section 3, deduced from `RV` |

`Ber` and `RV` alone do not suffice: `Ber` bounds the smaller number `\chiG` from above, and `RV` bounds the larger number `\chif` from below. The abstract of `Ber` says that its bound "answers a question of Lyons and Nazarov".

## Proposed text for the paragraph "Large degree" (Section 1.2)

```latex
\emph{Large degree.} Asymptotically the question is answered in the literature: $\chif(T_d)=(1+o(1))\frac d{\log d}$ as $d\to\infty$. The upper bound follows from a theorem of Bernshteyn on Borel graphs without cycles of length at most four \cite[Theorem~3.9]{Ber3}. The lower bound follows from the theorem of Rahman and Vir\'ag \cite[Theorem~2.1]{RV} that an $\Aut(T_d)$-FIID independent set in $T_d$ has density at most $(1+o(1))\frac{\log d}d$. For the groups $\Gamma$ the upper bound was known before \cite[Theorem~1.1]{Ber}; the abstract of that paper says that this answers a question of Lyons and Nazarov. For $\Gamma=F_n$, $d=2n$, the lower bound for $\chiG(T_d)$ was deduced from \cite{RV} in \cite[Section~3]{Ber2}. See \cite[Section~1.2]{C} for details. The exact number is known for a few degrees only, and this paper is about exact values.
```

New entry for the bibliography:

```latex
\bibitem{Ber2}
A.~Bernshteyn, \emph{Borel fractional colorings of Schreier graphs}, Ann. H. Lebesgue \textbf{5} (2022), 1151--1160; arXiv:2105.11557.
```

## Reminder

Correction F1 of `targets/fiid-colouring-2/AUDIT.md` is not yet in the version of `main.tex` with md5 d5da459501dd2bca76713a83376aa5f6: in line 610 the largest spectral radius for (10,4) is about 0.976, not 0.973.
