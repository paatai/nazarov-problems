Curated by Paata Ivanisvili

# Revisions of `paper/ball-chords-brightness`

## Final version, 22 December 2026, 10:21 PT (17 pages)

**Fixes of paper audit 1 (`code_audit1/fixes.diff`, all applied)**
- F1: the unit ball is written with a blackboard letter (B is also a tensor).
- F2: Section 6.3 (i): J(Q,a_Q) is positive and increasing.
- F3: Section 7: the auxiliary number eps' stays on the left and is removed after the minimization in alpha.
- F4: Section 5.3, table, n = 4: 273.3, 347.9, 368.9.
- F5: credit for bodies with two constant section functions (Gardner-Volcic 1994; Gardner's book, Section 7.2).
- F6: reference to a preprint of A. Zvavitch (August 2026) on simultaneous comparisons.
- F7: an unused environment removed.

**Fixes of paper audit 2 (`code_audit2/fixes.diff`, all applied)**
- 1: new letter for the constant in (2.2); it looked like the radial function.
- 2: "These results are new as far as we can tell."
- 3: Makai-Martini, Proposition 1, added for constant width with an equichordal point.
- 4: clearer sentence on two arbitrary bodies in Section 1.3.
- 5, 6: the same points as F4 and F2.
- 7: Section 7, p = n: how Theorem 1.2(b) is applied.
- 8, 9: labels [Hug09] and [RYZ13].

**Additions (proposed in audit 1, checked completely by the merger as second reader; see STATUS.md)**
- Theorem 1.2(a) now holds for 3 <= d <= 20 (before: 3 <= d <= 6); the hypothesis on the inner ball is needed only for d >= 21. New: Lemma 3.1(c), the number lambda_n and (3.3), the first bound in Lemma 3.2, Section 5.5 with Lemma 5.4, the program `code/dimensions_7_20.py`.
- Theorem 1.4 now includes k = (d-1)/2 (before: Remark 7.1). Section 7 uses (7.1) instead of 2p > n; Remark 7.1 states what the proof gives for smaller k.
- Abstract, Sections 1.2, 1.4, 5.3, 5.4 and 9 are adapted.

## Draft 1, 22 December 2026, 08:27 PT (15 pages)

`main.tex` md5 c1174dfedaac8f312f9aaa8522ca4f62.
