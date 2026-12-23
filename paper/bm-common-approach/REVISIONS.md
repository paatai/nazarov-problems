Curated by Paata Ivanisvili

# Revisions of paper/bm-common-approach

## Final version (22 December 2026, 04:40 PT)
Two paper audits of draft 1 (`main.tex` md5 `fc4f957e4cc33a319c7f786bef125906`), both ACCEPT WITH FIXES (FATAL 0, MAJOR 0; MINOR 8 and 8): `AUDIT_paper_1.md` (A1), `AUDIT_paper_2.md` (A2). All fixes are applied. No statement and no constant has changed; one proof (Theorem 1.5) has a different normalization. 24 pages, 37 references (draft: 24 pages, 33 references).

| Finding | Answer | Place |
|---|---|---|
| A1-M1: "products of majorants of the two classes" is not exact: the second factor in (1.3) is not the indicator function of ℝ∖Λ | Done, wording of A1; "the same construction" in place of "the same formula" | abstract, before Theorem 1.6 |
| A1-M2: weights and zeros do not enter (1.6) "in the same way" | Done, text of A1: a Lipschitz weight enters only through L, the set Λ through L and through the measure | Section 1.5 |
| A1-M3, A2-M4: Redheffer's problem of a direct proof of Theorem BM2 without the multiplier theorem | Done, text of A1. Compared with [Kh2, p. 41] | Section 1.6 |
| A1-M4, A2-M2: the quotation begins on p. 728 | Done; confirmed in the source (p. 729 begins with "the special form ω = χ") | Section 1.1 |
| A1-M5: Theorem 1.2 is not new as a statement either | Done | after Theorem 1.2 |
| A1-M6: "complex analysis is replaced by real-variable arguments" is true for [Iv2] and not for this paper | Clause deleted | Section 1.7 |
| A1-M7: Khabibullin's remark says "with some reductions" | Done; Theorem 1.5 is called a precise form of the remark | Section 1.6 |
| A1-M8: in [Kh1] the function of the Cartwright class is not constructed | Done ("finds"; half a sentence on [Kh1]). "That we found one first finds" became "that are known to us one first finds" | Section 1.6 |
| A2-M1: [Be] has appeared | Done; confirmed with Crossref. The label is now [Be1] | references |
| A2-M3: for Ω = 0 the dual criterion of [KTK] includes the critical length, up to one point of Λ | Done. [KTK] treats every σ > 0; a bounded function that vanishes on Λ gives, after division by z − λ, a square integrable one that vanishes on Λ∖{λ} | Section 1.8(a) |
| A2-M5: Koosis assumes even continuous weights | Done; confirmed in [Ko1] | Section 1.6 |
| A2-M6: Cohen's multiplier theorem in several variables; radial functions | Done; [Co, Theorem 1.4], [Be2] and [We] compared with the texts | Section 1.8(d), references |
| A2-M7: normalization ∫\|f̂_i\|dξ ≤ 1, so that the proof of Theorem 1.5 needs only the Schwarz lemma and covering arguments | Done; checked: f̂_i ∈ L² has compact support, so it is integrable, and \|f_i(z)\| ≤ ∫\|f̂_i(ξ)\|e^{−2πξ Im z}dξ | Section 12 |
| A2-M8: Bourgain's way from subharmonic to entire functions | Done; confirmed in [Co, § 2.1] | Section 1.6 |
| A1, optional (a): c = 1 in Theorem 1.6(ii) | One sentence after the theorem; see `SECOND_CHECK_optional.md` | after Theorem 1.6 |
| A1, optional (b): four formula numbers are not used | Not changed, so that the formula numbers in the audits and in STATUS.md stay valid | – |
| A1, optional (c): the survey of Belov and Havin | Added, [BeHa, § 1.5] | Section 1.6 |
| A1, Section 6: DOI of [BNS] | Added | references |

The same corrections on the sheet N150: pages 728–729; Khabibullin's "with some reductions"; Cohen; publication data of [Be1]; the wording of A1-M1 and A1-M2; the dual criterion at the critical length. In `targets/bm-common-approach/AUDIT.md`: the wording of A1-M1 and the state of the paper.

## Draft 1 (22 December 2026, 03:35 PT)
`main.tex` md5 `fc4f957e4cc33a319c7f786bef125906`, `main.pdf` md5 `705a5643453a09790d9289b6eb6676e0`. Its sources and its deviations from the reports of the targets are listed in STATUS.md.
