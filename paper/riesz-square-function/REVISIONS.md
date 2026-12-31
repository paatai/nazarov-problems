Curated by Paata Ivanisvili

# Revisions — paper/riesz-square-function

## Version 1 (22 December 2026): answers to the two paper audits of draft 1

Draft 1: `main.tex` md5 915cce38f10b568d82267c5c3ea8d36e, `main.pdf` md5 5ef306340b3e391224c3d0a110c89852, 22 pages. Audit 1: `AUDIT_paper_1.md`, audit 2: `AUDIT_paper_2.md`; both ACCEPT WITH FIXES. Both auditors found all proofs complete; no theorem and no proof was changed, except for one clause in the proof of Proposition 5.2 (m5). The numbers of theorems and equations are unchanged; the bibliography has five new entries.

Version 1: `main.tex` md5 b8ca2dae8913cc8caa06d9163398a2be, `main.pdf` md5 746f7edcedb2580bce7930244a173da0, 22 pages.

| Item | Place | Change |
|---|---|---|
| 1-M1a, 2-M1 | abstract, last sentence | "and the statements above remain open, except for the last one" is replaced: "For those with d ≤ 50 or s ≤ 13 the same results follow from another quadratic form, which is not treated in this paper." |
| 1-M1b, 2-M1 | Section 1.4, after Theorem 1.4 | "both remain open for the non-integer s with …" → "are not covered by this theorem; see Section 1.8" |
| 1-M1c, 1-M1d, 2-M1 | Section 1.8 (new title: "The other pairs") | Rewritten. It says (i) for which of the other pairs the theorems also hold, with a kernel B_x+N_x and references to the sheets N037, N041, N050 (all s if d ≤ 50; s ≤ 13; further pairs); (ii) that no such kernel exists if s ≥ 62, d−s ≥ 36 or s ≥ 32, d−s ≥ 60 (Theorems 4(ii) and 6 of `targets/riesz-null-forms-integer`); (iii) what is open for the pairs that are left, including the question of N056. Everything as in `targets/riesz-null-forms-integer/AUDIT.md`, nothing is proved in the paper. |
| 1-m1, 2-F1 (same point) | Section 1.8 | The false last sentence of draft 1 is deleted. New: the trivial kernel 2(s−1)K(x−y)·K(x−z), why it is of no use, and what the proofs need (bounds of Lemma 2.1, lower bounds as in Lemma 4.5). Wording mainly from audit 2. |
| 1-m2, 2-F2 (same point) | Section 1.1 | The qualitative question (N045) is stated, with the known ranges and the quotation from [JN19, p. 4]; text of audit 1 with the reference to [ENV14, Section 22] of audit 2. The quotation was compared with the source. |
| 1-m3 | Section 1.8 | Complete list of the integer pairs that are not good. |
| 1-m4 | Section 1.5 | For 2 ≤ n ≤ d−2 part (a) is attributed to the unrefereed preprint [UR26] also here. |
| 1-m5 | proof of Proposition 5.2 | Clause added: why the limit is (M_lm). |
| 1-m6 | Section 1.1 | Quotation from [JN16, p. 3]: the bracket contains the word that is misprinted in the source ("condion"). |
| 1-m7 | Section 1.1, bibliography | Farag's second paper [Far00, Theorem 12]: all real s > 1. |
| 2-F3 | Section 1.7, bibliography | Ruiz de Villa and Tolsa [RdVT10] on principal values for non-integer s. |

New entries in the bibliography: [Far00], [RdVT10], [N037], [N041], [N050]. Data of the first two compared with Crossref and arXiv.

### Optional proposals that were not used

Audit 2, `optional_credits.diff` (Bachoc–Vallentin 2008; Bilyk, Ferizović, Glazyrin, Matzke, Park, Vlasiuk 2022; Tolsa, arXiv:2509.26547), the arXiv number of [MPV05], and the words "cone splitting" for Step 3 of Lemma 6.1; audit 1, Section 8 (one sentence on the maximum principle, cf. [JN19, p. 4]). They are correct as far as I could see; the bibliographic data were checked. `optional_range.diff` of audit 2 is superseded by the new Section 1.8. *(The three credits were added on 22 December 2026, 21:22 PT; see the end of this file.)*

## Note of 22 December 2026, 19:35 PT: a note on the remaining pairs

1. `main.tex`, line 254 (inserted)
```
\emph{Note added on 22 December 2026.} Two companion papers give more. By \cite[Theorem~1.2]{SFR} such kernels $B_x+N_x$ exist for all pairs with $d\le58$ or $\min\{s,d-s\}\le14$, for all integers $s$ if $d=59$, and for all odd integers $s$ if $d=60$; so Theorems~\ref{thm:wolff} and~\ref{thm:integer}, and Theorem~\ref{thm:menger} with these kernels, hold for all these pairs \cite[Theorem~1.8 and the text after it]{SFR}. The intermediate problem of \cite[p.~3]{JN16} is solved for all $d$ and all non-integer $s\in(1,d)$ \cite[Theorem~1.1]{HKW}. As far as we know, the other questions in the last paragraph are still open for the pairs that remain.
```
2. `main.tex`, line 1009 (inserted)
```
\bibitem{HKW}
Curated by Paata Ivanisvili, \emph{Homogeneous Calder\'on--Zygmund operators of non-integer dimension and the Wolff energy}, companion preprint, 2026.

\bibitem{SFR}
Curated by Paata Ivanisvili, \emph{Square functions, Riesz transforms and all odd kernels of dimension greater than one}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `f6acf2bdb2ab09f36eb0911974dd977c`, `main.pdf` md5 `c70ae52329557955fcf868abf7f4542d`, 23 pages.

## Note of 22 December 2026, 21:22 PT: three credits

1. Section 1.7, "Positivity of quadratic forms".
   - Old: `\emph{Positivity of quadratic forms.} Balodis and C\'ordoba \cite{BC07}`
   - New: `\emph{Positivity of quadratic forms.} Functions of three points that are positive definite in two of them for every fixed third point are used in the semidefinite programming bounds for spherical codes of Bachoc and Vallentin \cite{BV08}; energies with such kernels are studied by Bilyk, Ferizovi\'c, Glazyrin, Matzke, Park and Vlasiuk \cite{BFGMPV22}. Balodis and C\'ordoba \cite{BC07}`
2. beginning of the subsection "A second proof for AD-regular measures".
   - Old: `It uses Lemma~\ref{lem:rigid} in place of Theorem~\ref{thm:JNT}. Let $\mu$ be $n$-AD-regular`
   - New: `It uses Lemma~\ref{lem:rigid} in place of Theorem~\ref{thm:JNT}, and it proceeds through the bilateral weak geometric lemma, which is defined below. For $n=d-1$ Tolsa \cite{Tol25} derives this lemma from the boundedness of the Riesz transform and a bilateral approximation by unions of parallel planes. Let $\mu$ be $n$-AD-regular`
3. bibliography, new entry.
   - Old: `\bibitem{BC07}`
   - New: `\bibitem{BV08}
C.~Bachoc and F.~Vallentin, \emph{New upper bounds for kissing numbers from semidefinite programming}, J. Amer. Math. Soc. \textbf{21} (2008), no.~3, 909--924; arXiv:math/0608426.

\bibitem{BC07}`
4. bibliography, new entry.
   - Old: `\bibitem{Cao26}`
   - New: `\bibitem{BFGMPV22}
D.~Bilyk, D.~Ferizovi\'c, A.~Glazyrin, R.~W.~Matzke, J.~Park and O.~Vlasiuk, \emph{Potential theory with multivariate kernels}, Math. Z. \textbf{301} (2022), no.~3, 2907--2935; arXiv:2104.03410.

\bibitem{Cao26}`
5. bibliography, new entry.
   - Old: `\bibitem{Tol26}`
   - New: `\bibitem{Tol25}
X.~Tolsa, \emph{Riesz transforms and the BAUPP and BWGL criteria for uniform rectifiability}, unrefereed preprint, arXiv:2509.26547 (2025).

\bibitem{Tol26}`

The sentence on Tolsa's note differs from the text proposed by audit 2: it says what the abstract of the note says.

No theorem, proof or number of a statement changed. `main.tex` md5 `0c08345c2d1ef3632b267f2f24c9afcd`, `main.pdf` md5 `fa3b549642c25fc24421a5c4758a9a43`, 23 pages.

## 30 December 2026, 21:37 PT: a dated note on the range (no change of version)

From `main.tex` md5 `0c08345c2d1ef3632b267f2f24c9afcd` to `0e791f4372df45fb0f8e94df876532f3`. The old text occurs exactly once in the old file; the new text is the old one with the note added at its end.

Old:
```latex
As far as we know, the other questions in the last paragraph are still open for the pairs that remain.
```
New:
```latex
As far as we know, the other questions in the last paragraph are still open for the pairs that remain.

\emph{Note added on 30~December 2026.} Such kernels $B_x+N_x$ exist also for all pairs with $14<\min\{s,d-s\}\le15$, for all pairs with $d\le62$, and for all integers $s$ if $d\le64$. The proof is computer-assisted, in exact rational and ball arithmetic; the present list of pairs is in \cite{N041}.
```
