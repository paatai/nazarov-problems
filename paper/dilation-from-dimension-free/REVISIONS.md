Curated by Paata Ivanisvili

# REVISIONS: "From the dimension-free dilation inequality to the sharp one: an obstruction and a sufficient property"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1, first form | d50bbea706641136df1bf9b151f9fef4 | the version announced for the audits; replaced at 05:53 PT |
| draft 1 | 9796681a3834044759782e6331dcbc8d | adds Remark 6.2 and one sentence in Section 1.4 that refers to it; read completely by both paper auditors (0 fatal, 0 major) |
| **1.0, final** | f161e92aab79110cdac5b593064abed9 | 06:59 PT, 22 December 2026 |
| 1.1, draft | d40664d063a7a4eba59505930c5a2699 | 21:36 PT, 29 December 2026; additions read by both auditors of version 1.1 |
| **1.1, final** | 245b622e1932af6b1fb7d9856a2ac65b | 23:10 PT, 29 December 2026 |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (MINOR 1, MINOR 2, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (F1-F5, `code_audit2/fixes.diff`). All 7 points are applied. The two patches do not overlap. These are all changes.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Abstract, third sentence | the remark of Bobkov and Nazarov is reported as it stands: it is not clear whether (1.3) can be derived from (1.1), and the difference seems to be very similar to that between the two forms of the Brunn-Minkowski inequality | - | F2 | A2 |
| Section 1.1 | the quoted sentence is on p. 55 of the Zapiski version, not on pp. 54-55 | - | F1 | A2 (A1 also found it on p. 55) |
| Section 2.1, second paragraph | measures that are carried by a smaller convex set K': point masses are treated separately, and K' may be taken relatively open | MINOR 1 | - | A1 |
| Section 5.1, measurability | the quadruples with y = z do no harm for x in A; two connecting words changed | noted as correct (1.1, item 3) | F3 | A2 |
| Section 5.5 | the inequality for the sets of Section 4 is quoted from Section 4.2, where it was proved for these sets, and not from Theorem 1.1, which only says that suitable sets exist | - | F4 | A2 |
| Remark 6.2 | volumes in different dimensions: the volume of the complement is taken in the dimension of K^R | MINOR 2 | - | A1 |
| Remark 6.4 | the sets are those of Section 5.5 (M so large that Lemma 4.1 holds), not of Section 4.1 (any M >= 4) | - | F5 | A2 |

The two texts of A1 were checked again at the merge. For Section 2.1: if a log-concave measure on K is not a point mass, then it is carried by the relative interior of the convex set where its density is positive, and this set lies in K, because K is open and convex and has full measure. So K' may be taken relatively open. For Remark 6.2: with |K^R \ A^R| = |K \ A| and |K^R \ A^R_delta| <= |K \ A_delta| the inequality (1.1) gives the linear inequality in the limit |K^R| -> infinity.

No theorem, proof or constant changed. There are no optional additions.

# Version 1.1 (draft, 21:36 PT, 29 December 2026): changes against version 1.0 (`main.tex` f161e92aab79110cdac5b593064abed9)

`main.tex` of version 1.1: d40664d063a7a4eba59505930c5a2699. No statement, proof or number of version 1.0 was changed. These are all changes.

| Place | Change |
|---|---|
| Title page | `\date{Version 1.1, 29 December 2026}` |
| Abstract | "the last step is the known sharp inequality itself, so we do not obtain a new derivation" becomes "the last step is the known sharp inequality; we quote it and also give a proof by localization, following Fradelizi. So this is not a new derivation." |
| Section 1.4, second paragraph of "The sufficient property" | three new sentences on Section 7 after "which we quote." |
| Section 7 | new: Lemma 7.1, Theorem 7.2, Proposition 7.3, Remark 7.4, equation (7.1) |
| References | two new entries, [KLS] and [LS]; volume, issue and pages compared with the Crossref records |

# Version 1.1 (final, 23:10 PT, 29 December 2026): changes against the draft of version 1.1 (`main.tex` d40664d063a7a4eba59505930c5a2699)

`main.tex` of the final version 1.1: 245b622e1932af6b1fb7d9856a2ac65b. A1 = `AUDIT_paper_v1.1_1.md`, A2 = `AUDIT_paper_v1.1_2.md`; O = optional. These are all changes. No number of a statement, equation or section changed.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Section 1.4 | "we prove (1.3) for the operation without quoting this theorem" instead of "a proof of the second statement"; the second statement of Theorem 1.4 also contains (1.2), which is quoted from Nazarov, Sodin and Volberg | F2 | 1 | A1, "this theorem" for "it" |
| Section 7, first paragraph | the same correction | F2 | 1 | A1 |
| Section 7, after the display | "with a slightly different summation in dimension one": the two cases are Fradelizi's as well | - | 2 | A2 |
| Section 7.2 | the case s = 0 of the localization theorem | C1 | - | A1 |
| Theorem 7.2, head | references to the theorems of Bobkov-Nazarov and Fradelizi | C2 | - | A1 |
| Section 7.2, last paragraph | credit: Bobkov and Nazarov, Section 3, for the reduction to dimension one; Case 1 is in both papers. The sentence on the lemma for two integrals is replaced, because an open set in the place of A is not enough by itself | F1 | 3 | A1 |
| Proposition 7.3 | "for all n, K and A as in Definition 1.2"; (1.3) is false for every n >= 1 in all four cases | - | 4, O1 | A2 |
| Proof of Proposition 7.3, without (P) | new example for n = 1 (the old one, the core for n = 1, says nothing there) | - | O1 | A2; the two properties are written out, and one sentence on measurability is added |
| Proof of Proposition 7.3, (P) without (M) | the last step: a line on which P is not constant is mapped onto a line | C4 | - | A1 |
| Remark 7.4 | C = 1 - delta, with the reason; "for cores of almost full measure" | C3 | O2 | A1 |

## Dated note, 30 December 2026, 12:29 PT (version number and status unchanged)

N104 is solved since 12:21 PT by another derivation (`paper/dilation-homogeneous`, draft; `targets/dilation-self-improvement-3/AUDIT.md`). `main.tex` md5 f0fae4c4085b9a741f6abfdee80519ef, before 245b622e1932af6b1fb7d9856a2ac65b. No theorem, no proof and no number of a statement changed; one reference is new. The new sentences were not read by the paper auditors.

**End of Section 1.4.** Old:

```latex
Our results say nothing about arguments that use such relations.
```

New:

```latex
Our results say nothing about arguments that use such relations.

\emph{Note added on 30~December 2026:} the question on a direct derivation is answered in part: \eqref{eq:df}, used for half-space cuts of other convex bodies in all higher dimensions, gives the Brunn--Minkowski inequality for convex bodies, with the exponent $1/n$ by a change of scale, and from it \eqref{eq:sharp} for all $n$, and no other inequality is used \cite[Theorem~1.1]{Hom}. But \eqref{eq:df} is not applied to sets made from $A$, and the last step is the known reduction to segments; so a derivation that does not repeat a known proof of \eqref{eq:sharp} is still not known.
```

**References, new entry [Hom].** Old:

```latex
\bibitem[Kec]{Kec}
```

New:

```latex
\bibitem[Hom]{Hom} Curated by Paata Ivanisvili, \emph{The sharp dilation inequality from the dimension-free one: homogeneous measures and a converse}, companion preprint (draft), 2026.

\bibitem[Kec]{Kec}
```

## Dated note, 30 December 2026, 12:48 PT (version number and status unchanged)

`paper/dilation-homogeneous` is final (version 1.0, two independent paper audits, commit feecf0353). `main.tex` md5 7293a2f1b5705ff6c26be8b1e38b4945, before f0fae4c4085b9a741f6abfdee80519ef. One word is removed; no other change. The dated note in the text does not call that paper a draft and stays as it is.

**References, entry [Hom].** Old:

```latex
\bibitem[Hom]{Hom} Curated by Paata Ivanisvili, \emph{The sharp dilation inequality from the dimension-free one: homogeneous measures and a converse}, companion preprint (draft), 2026.
```

New:

```latex
\bibitem[Hom]{Hom} Curated by Paata Ivanisvili, \emph{The sharp dilation inequality from the dimension-free one: homogeneous measures and a converse}, companion preprint, 2026.
```
