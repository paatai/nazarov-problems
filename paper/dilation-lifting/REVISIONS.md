# Revisions — paper/dilation-lifting

## Round 1 (2026-12-07 12:26 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/dl_before_rev.tex (md5 726572534a34a98a71691c7f4a83aa7e); after: `main.tex` md5
d363057a89469acc5eb4055bff4d6b26, `main.pdf` md5 ffb9216c236d117a2eec3fe37a07f0cd (21 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 (required; F8) | Remark 6.3, last sentence | Example 8.6 certifies (ii); Cor. 8.9(ii) is a second derivation through a right extension, "not a \Mixp\ certificate for the measure of (ii)" |
| Audit 1 R2 = audit 2 R3 (required; F8; audit 1's text) | paragraph after Conjecture 8.11 | right truncations: (BG) follows from (LC) by way of a certificate for the untruncated measure; "this derivation is not a \Mixp\ certificate for the truncated measure" |
| Audit 1 R3(a)–(d) (required) | Theorem D(c); Example 8.6; Cor. 8.9(ii); after Conjecture 8.11 | numerical failures labelled "numerically" |
| Audit 1 R4 (required) | §1.5, last sentence | "a positive answer would have to use arguments outside the classes above, such as the mechanisms listed here" |
| Audit 1 R5 (required) | Theorem D(b) | "$10/11=\varphi_\kappa(G(-2))$, the value required by \BG" |
| Audit 1 R6 = audit 2 R2 (required; audit 2's text) | statement of [FGu, Theorem 2] | Ψ convex usc "on the set of all Borel probability measures on $C$" |
| Audit 2 R1(a), (b) (required) | Cor. 7.7, last sentence; paragraph after Theorem C | no attainment claimed for n-dimensional pieces (nor for per-piece δ′) |
| Audit 1 O1–O5 (optional) | §1.4; abstract; Remark 5.2; after Cor. 8.9; §10 item 5 | comparison with Theorem B; "for $\kappa>0$, answer it negatively within the precisely defined classes"; Lemma borell(b) cited; "and the elementary monotone bound"; Remark 7.9(2)(ii) wording |
| Audit 2 O1, O2 (optional) | l. 772; §1.6 | inputs include Lemma facts(b); "the certificate formulation …, with its weak duality (the duality argument itself is standard)" |
| Audit 2 O5 | `STATUS.md` references | locators checked / not inspected recorded |

Not applied (optional): audit 1 O6, O7; audit 2 O3 (attribution in Theorem 1.1), O4 (script labels). Build: three pdflatex passes, 0 warnings,
no over/underfull boxes; 21 pp.; metadata unchanged.

## Round 2 (2026-12-07 12:34 PT), after the round-1 re-reviews (audit 1 PASS; audit 2: one remaining change)
`main.tex` md5 cdf69155c2b34a497ac3c6a865dbeadd, `main.pdf` md5 2f09aecbbaf9b194b729a0ad4c303c1d (21 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 2 re-review (required) | abstract | "for $\kappa>0$, answer it negatively" → "for $0<\kappa<1$, answer it negatively" (at κ = 1 a certificate reaches (BG), Remark 7.8(a); narrows audit 1's optional O2 text) |

## Dated note, 30 December 2026, 12:29 PT (version number and status unchanged)

N104 is solved since 12:21 PT by another derivation (`paper/dilation-homogeneous`, draft; `targets/dilation-self-improvement-3/AUDIT.md`). `main.tex` md5 9ab17b2793531a05fcf76f7ec760a9e2, before 838774cf64ebb7af4cbdac877506632a. No theorem, no proof and no number of a statement changed; one reference is new. The new sentences were not read by the paper auditors.

**End of Section 1.5.** Old:

```latex
such as the mechanisms listed here.
```

New:

```latex
such as the mechanisms listed here.

\emph{Note added on 30~December 2026:} the first part of Question~\ref{q:main} has a positive answer: (1.3) follows, for all $n$, $K$ and $A$, from (1.1) in all dimensions, used only for half-space cuts of auxiliary convex bodies, where it gives the Brunn--Minkowski inequality \cite[Theorem~1.1]{Hom}. This derivation lies outside of the classes above (it uses a change of scale for the auxiliary bodies and then localization, as in (v)); it does not apply (1.1) to sets made from $A$, and it does not treat \eqref{Kk} for general $\kappa$.
```

**Section 10, problem (4).** Old:

```latex
that uses one of the mechanisms of Section~\ref{ssec:not-excluded}? A concrete test
```

New:

```latex
that uses one of the mechanisms of Section~\ref{ssec:not-excluded}? (Yes, see the note at the end of that section.) A concrete test
```

**References, new entry [Hom].** Old:

```latex
\bibitem[Kla]{Kla}
```

New:

```latex
\bibitem[Hom]{Hom} Curated by Paata Ivanisvili, \emph{The sharp dilation inequality from the dimension-free one: homogeneous measures and a converse}, companion preprint (draft), 2026.

\bibitem[Kla]{Kla}
```

## Dated note, 30 December 2026, 12:48 PT (version number and status unchanged)

`paper/dilation-homogeneous` is final (version 1.0, two independent paper audits, commit feecf0353). `main.tex` md5 f74aea12afb18da0757f68fd4f6f874c, before 9ab17b2793531a05fcf76f7ec760a9e2. One word is removed; no other change. The dated note in the text does not call that paper a draft and stays as it is.

**References, entry [Hom].** Old:

```latex
\bibitem[Hom]{Hom} Curated by Paata Ivanisvili, \emph{The sharp dilation inequality from the dimension-free one: homogeneous measures and a converse}, companion preprint (draft), 2026.
```

New:

```latex
\bibitem[Hom]{Hom} Curated by Paata Ivanisvili, \emph{The sharp dilation inequality from the dimension-free one: homogeneous measures and a converse}, companion preprint, 2026.
```

## Correction of 31 December 2026, 14:12 PT: numbers in six references to [DT]

`paper/dilation-transport` was revised after this paper had quoted it, and its numbers changed. `main.tex` md5 81912fff2cec102adc65945d8fa348f5, before f74aea12afb18da0757f68fd4f6f874c. No other change.

| Place | Old | New |
|---|---|---|
| after Theorem A | `\cite[Proposition~8.1]{DT}` | `\cite[Proposition~10.1]{DT}` |
| Section 1.6 | `\cite[Proposition~8.1, Step~1]{DT}` | `\cite[Proposition~10.1, Step~1]{DT}` |
| proof of Lemma 2.2 | `\cite[Proposition~8.1, Step~2]{DT}` | `\cite[Proposition~10.1, Step~2]{DT}` |
| proof of Proposition 3.5 | `\cite{DT} (Theorem~1.2 there)` | `\cite{DT} (Theorem~1.9 there)` |
| after Lemma 4.1 | `\cite[Proposition~8.1, Step~1]{DT}` | `\cite[Proposition~10.1, Step~1]{DT}` |
| Remark 4.3 | `\cite[Proposition~8.2]{DT}` | `\cite[Proposition~10.2]{DT}` |
