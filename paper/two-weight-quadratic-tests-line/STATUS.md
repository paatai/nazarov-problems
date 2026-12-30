Curated by Paata Ivanisvili

# STATUS: "Quadratic tests for Calderón–Zygmund operators on the line with two weights", version 1.01

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

Version 1.01, 30 December 2026, 09:40 PT: version 1.0 (01:55 PT; both paper audits merged) with one dated note before the Acknowledgments. Problem N017. Target: `two-weight-general-kernels-lp`.

| | |
|---|---|
| Pages | 15, 22 references, one figure |
| `main.tex` | md5 `ac577f884d5e3e1849ef4286d902b85a` |
| `main.tex` of version 1.0 | md5 `c77f74545263b57efe55e5d1bad83205` |
| `main.pdf` | md5 `d412e1b7720a28b027740344305b4fd2` (contains a time stamp) |
| `main.tex` of version 0.9, the object of both audits | md5 `7ee221316a5f23594905f14702ad395b` |
| `AUDIT_paper_1.md` | md5 `1506cc643b7fbfae6adbefe049feb330`; no fatal or major issue, 2 minor and 2 cosmetic changes; programs in `code_audit1/` (cleaned versions of the tests, with more examples) |
| `AUDIT_paper_2.md` | md5 `41aa99f3f62a2a9dcedb8ed71ed51d95`; no fatal or major issue, 2 minor and 4 cosmetic changes |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull boxes |

Both auditors derived every step of every proof again. No number of a statement or equation has changed.

## Fixes of the paper audits (version 0.9 to version 1.0)
A1 = audit 1, A2 = audit 2, with the number of the change. Exact old and new texts: `REVISIONS.md`.

| no. | source | class | place (page of version 1.0) | change |
|---|---|---|---|---|
| 1 | A1.2 | minor (credit) | Section 1.1 (p. 1) | Hilbert transform, p = 2: a Muckenhoupt condition and tests in [LSSUT, L, Hy]; the tests alone: Sawyer and Wick |
| 2 | A2 optional 2 | optional | Section 1.3, after Theorem 1.2 (p. 2) | the global tests characterize the boundedness, too (the form of [HV, Conjecture 4.2]) |
| 3 | A2.4 | cosmetic (credit) | Section 1.4, first paragraph (p. 2) | [AST26] improves the theorem of [SW25] |
| 4 | A2 optional 1, A1 optional 1 | optional (credit) | Section 1.4, last paragraph (p. 3) | the new step is easy for real-valued kernels; the case p = 2, u = v = 1 is in the companion paper |
| 5 | A2 optional 3 | optional (credit) | Section 1.5 (p. 3) | the local two-weight Tb theorem on the line of Sawyer, Shen and Uriarte-Tuero is named |
| 6 | A1 optional 2 | optional | proof of Lemma 4.1, Step 1 (p. 7) | why countably many intervals are enough |
| 7 | A2.2 | minor | proof of Proposition 4.2 (p. 8) | the hypothesis f in L^2 of Lemma 4.1 is checked in the second application |
| 8 | A1.3 | cosmetic | Lemma 5.1 (p. 9) | b is a Borel function and may be infinite on a null set |
| 9 | A2.6 | cosmetic | Lemma 7.1 (p. 12) | the lemma is used for p = 2, too |
| 10 | A1.4 | cosmetic | Section 7.2, after (7.3) (p. 12) | (5.2) and (5.3) are trivial for u = v = 1, so the proof includes p = 2 |
| 11 | A2.5, A1 optional 3 | cosmetic | Section 8.1, first paragraph (p. 13) | where the order of the line is used; a constant function has no or many zeros |
| 12 | A1.1, A2.1 | minor | Section 8.1, before Proposition 8.1 (p. 14) | degree bounded; the example is on the line |
| 13 | A1.1, A2.1 | minor | Proposition 8.1 (p. 14) | the functional with x^j in place of x: all p other than 2 are covered |
| 14 | A1.1, A2.1 | minor | proof of Proposition 8.1 (p. 14) | the exponent theta = j(p'-1) |
| 15 | A1.1, A2.1 | minor | proof of Proposition 8.1 (p. 14) | the same |
| 16 | A1.1, A2.1 | minor | proof of Proposition 8.1 (p. 14) | why P(1) is not 0, now for all p other than 2 |
| 17 | A2.3 | cosmetic | Section 8.2 (p. 14) | [GK, Theorem 1.3(ii)] is stated for the truncations T_a |
| 18 | A2 optional 3 | optional (credit) | References (p. 15) | new entry [SSU] |

**Not applied:** audit 1, optional 4 (it would repeat in Section 1.4 a sentence of Section 1.3). Everything else in both reports is applied, also the optional items.

**Read again in the PDF after the changes:** the whole paper, pages 1 to 15.

## How often the statements were checked

| Statement | Hostile audit | Blind reconstruction | Two paper audits |
|---|---|---|---|
| Theorem 2.4 (p = 2), given Theorem 1.1 of the companion paper | VALID | taken as given | VALID, VALID |
| Proposition 4.2 (Tb theorem) | VALID | not given to the blind reader | VALID; VALID with fix 7 |
| Theorem 1.1 (all kernels) | VALID | not given to the blind reader | VALID, VALID |
| Theorem 1.2 (non-degenerate kernels) | VALID | PROVED (another organization of the change of measure) | VALID, VALID |
| Proposition 8.1 (model) | VALID | not given to the blind reader | VALID as printed in version 0.9 (both); the stronger form of version 1.0 has a proof in both reports |

**Dependence.** The only ingredient that is not proved in the paper is Theorem 1.1 of `paper/two-weight-general-kernels` for n = 1. Its hostile audit and its blind reconstruction are passed (30 December 2026, 01:28 PT; see `targets/two-weight-general-kernels/AUDIT.md`). That paper is final, too (version 1.0, two independent paper audits merged on 30 December 2026). For real kernels Theorem 2.4 is also Corollary 5.5 of arXiv:2612.37913 (not refereed), and real kernels are enough here.

Not opened by either auditor: [GCRF], [Si], [LSSUT], [L], [Hy], [NTV]; the texts of [MZ], [Mu], [AST25] and [AST26] (abstract or bibliographic record only); of [SW27] and of the new reference [SSU] only the abstract was read. They are used as known facts or as background.

## Record of version 0.9 (draft, 30 December 2026, 00:12 PT)

| Source | md5 |
|---|---|
| `two-weight-general-kernels-lp/constructor_A.md` (version 2) | `635cbec7f122c3b1536cec595a62cb90` |
| `n017_lp_audit_hostile.md` | `e09307a8ce4b5748efaf481c527dcf35` |
| `n017_lp_blind_reconstruction.md` | `c074524435a93df9fb8407522b72b034` |

Differences against the audited working text, which only the integrator had read in version 0.9. Both paper auditors have now derived them again:

1. Kernels: the paper works with kernels that vanish unless a ≤ |x−y| ≤ b (class K_*), the working text with bounded kernels of bounded range. This class is closed under suppression and contains all k_{a,b}.
2. Lemma 2.2 (Hardy's inequality, atoms allowed) has a complete proof; part (c) is the text of the hostile audit, issue 4.
3. Lemma 5.3 (selection of u): minimax theorem with u+ε in the denominator, in place of a separation argument with infinite values.
4. Lemma 2.3 is proved again for one fixed kernel, because the companion paper states it with a supremum over a, b.
5. Notation in Section 4: λ, D, ω of the paper are κ, d, ρ of the working text; κ is a kernel in the paper.

## The note of version 1.01

The section "Note added on 30 December 2026" says that the question in the section on higher dimensions (n ≥ 2, p ≠ 2) is answered in `paper/two-weight-indicator-tests` (target `two-weight-all-exponents`), with global tests. It also adds a missing credit: quadratic tests and the quadratic A_p condition are due to Vuorinen (found by paper audit 1 of `two-weight-indicator-tests`). Three bibliography items, [IT], [V16] and [V17], are new. No theorem, proof or number has changed. **Condition:** enter this version only after the checks of that target are complete; until then version 1.0 stays valid.
