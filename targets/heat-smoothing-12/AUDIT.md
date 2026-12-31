Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-12` (N213; product spaces, Poisson space, a short proof of a known rate; 31 December 2026, PT)

**Subject.** The heat smoothing conjecture of Mendel and Naor for p > 2: ‖e^{−tΔ}f‖_p ≤ e^{−c_p dt}‖f‖_p for functions f on the cube without Walsh terms of degree less than d. These texts treat the same question on all products of probability spaces and on Poisson space.

## Verdict: VERIFIED (hostile audit: all claims VALID, two of them WITH FIXES, all fixes applied, no gap; blind reconstruction: all statements PROVED, one of them at level 2). N213 stays PARTIAL.
**The conjecture for the cube and a fixed p > 2 stays open. No rate on the cube is improved.**

## 1. Claims and checks
Hostile = `audit_hostile.md` (01:03–01:18 PT). Blind = `blind_reconstruction.md` (01:03–03:34 PT). Level 1 = only the statements were known. Level 2 = two intermediate statements without proofs were given on request.

| Claim | Text | Hostile audit | Blind reconstruction | Sheet |
|---|---|---|---|---|
| the full rate on the cube gives the full rate on every product space, same constant c_0(p), 1 < p < ∞ | T7, (a) | VALID | PROVED, level 1 | (xxiii)(a) |
| the same for Poisson space, constant c_0 | T7, (b) | VALID (Issue 1: a definition) | PROVED, level 1 | (xxiii)(b) |
| compact abelian groups, constant c_0/4 | T7, (c) | VALID | not in the statements | (xxiii)(c), **two readers** (hostile auditor, integrator) |
| back to the cube: c_0 ≥ ε(1−ε)c from the powers of one space, c_0 ≥ c/(2 log 2) from Poisson space | T7, (d) | VALID | not in the statements | (xxiii)(d), **two readers** (hostile auditor, integrator) |
| the same with c/2 in place of ε(1−ε)c | T7, end of the proof of (d), [I] | found later | PROVED by one more reader, who got only the question (04:00 PT) | (xxiii)(d), **two readers** (integrator, one more reader) |
| ‖P_tf‖_p ≤ e^{−d(t−t_p)}‖f‖_p, t_p = π(p−2)/(2√(p−1)) | T8, (a) | VALID | PROVED, level 1 | (xxiv)(a) |
| product spaces, 2^k < p ≤ 2^{k+1}: exp(−c_p dt/(1+log(1/t))^k) | T8, (b) | VALID | 2 < p ≤ 4: PROVED, level 2; p > 4: PROVED, level 1, with the power 2 | (xxiv)(b), (c) |
| the energy form for 2 < p ≤ 4: d/log(ed) | T8, (b) | VALID WITH FIXES (Issue 2) | PROVED, level 2, with an absolute constant | (xxiv)(b) |
| Poisson space with logarithms | T8, (c) | VALID | PROVED (level 1 for p > 4, level 2 for 2 < p ≤ 4) | (xxiv) |
| the rate d/(1+log d)² on the cube for every p > 2 (known, Cortooms; only the proof is ours) | Z8 | VALID WITH FIXES (Issues 2, 3: references and one line) | PROVED, level 1, by another proof and on every product space | (xxv) |
| the power 2 of log(1/t) for every p > 2 on every product space | `blind_reconstruction.md`, Theorem A | not treated in the report | the blind reader's own theorem | (xxiv)(c); for p > 8 **two readers** (blind reader, integrator) |

**Third reading (integrator).** I read T7, T8, Z8, and Theorem A of the blind reader with Lemmas 1, 2 and (4.1)–(4.3) line by line and found no gap. `MAIN_T.md`, Section 4, I did not derive again. `code_integrator/check_T.py`: no violation. I compiled the formal proofs of the product theorem of Cortooms (Section 3).

## 2. Fixes and where they are
Issue 1 (definition of the rate for unbounded N) and Issue 5 (where the constant is the same) in `THEOREM_T7_equivalence.md`; Issue 2 (energy form, with (5.1)–(5.3)) and Issue 4 (proof of the sector for product spaces) in `THEOREM_T8_product_spaces.md`; Issue 3 (two references, one inequality) in `THEOREM_Z8.md`. The texts of the fixes are copied from the report. Marks: [Fix …] = auditor, [I] = integrator. `MAIN_T.md` is unchanged except for a note at the beginning; T8 uses its Section 4(a), (b), (e).
**A shorter way to the energy form** (blind reader, (4.3) with t = 1/d): Re E|f|^{p−2}f̄(1−P_t)f ≤ (p²/(2(p−1)))·t·Re E|f|^{p−2}f̄Nf. So the bound for ‖P_{1/d}f‖_p gives the bound for the energy at once, without two cases.

## 3. Correction of the texts on what is new (integrator, 31 December 2026)
The frozen text T8 called (b), (c) new for general factors, and the reports did not object. This is too much. **On product spaces a rate with two logarithms was known:** the formal proofs that accompany B. Cortooms, Hexagon preprint 2612.03357, version 2 of 17 December 2026, contain for all products of probability spaces and all p ≥ 2 the rate (p−1)d/(65536p²(1+⌊log₂d⌋)²), also for the energy form, and for the norms also for values in a Hilbert space (theorems `coordinateBound`, `coordinateHilbertBound`, stated for abstract independent coordinates; the step to product measures is a written argument of the author). Record: `code_integrator/formal_check_coordinateBound.md`. By the limit of T7, (b), this gives the same rate on Poisson space.
New as far as we can tell (short searches of the hostile auditor and of the integrator, 31 December 2026): the equivalence T7; T8(a) in its generality; one logarithm for 2 < p ≤ 4 on product spaces other than the cube and on Poisson space; for p > 4 there the bounds for the norms with log(1/t) in place of log d. In Z8 only the proof is new.

## 4. Not part of this record
T7, Corollary 3, the remarks on (SHARP) and (star)_p; the corollary and Section 5 of `MAIN_T.md`; the programs in `code/`. Theorem A of the blind reader is not in the hostile report.

## 5. Other records that change
Sheet N213, item (xxi)(c), and `targets/heat-smoothing-11/NO_FIELD_AND_SPEEDS.md`, Theorem 5: the statement (H_α) on tori for one α < 1 implies the conjecture. By T7, (c), the converse is true, too, for all 0 < α ≤ 2. So this is an equivalence for every α < 1. A dated note is in `targets/heat-smoothing-11/AUDIT.md`. The papers in the repository contain no sentence that becomes wrong (search in all papers on heat smoothing; the sentences on equivalent forms and on commuting involutions in `heat-smoothing-reversible-chains` were read again).

## 6. Credits
P.-A. Meyer; M. Mendel, A. Naor (question; Lemma 5.4); S. Heilman, E. Mossel, K. Oleszkiewicz (d = 1 for all symmetric Markov semigroups with a spectral gap, Theorems 1.17, 1.18); A. Eskenazis, P. Ivanisvili (Polynomial inequalities on the Hamming cube, Section 3: short proofs with complex analysis for fixed times); B. Cortooms (the rate with two logarithms, on the cube and on product spaces); S. Heilman, P. Ivanisvili, preprints (no linear rate for 1 < p < 2); V. Liskevich, M. Perelmuter (the sector); M. Donsker, S. Varadhan; J. von Neumann (fair signs from a biased coin).

## 7. Files
| File | md5 of the final version | md5 of the audited text |
|---|---|---|
| `THEOREM_T7_equivalence.md` | ff6f5be926d944df45700492b1908be3 | b0e47133e855d4eb9cf8af15d8b78270 |
| `THEOREM_T8_product_spaces.md` | 570c86fc87d6ddf7b7f1aaf01d7b2398 | fefb50f5806b604b7ac9f7232c6144a2 |
| `THEOREM_Z8.md` | 44f99195971a9bf2ed7842855ce03e25 | 167961f4cea5525e8e8591adf644763c |
| `MAIN_T.md` | e9166dd619c3aca02e55f80c794ca920 | 86851ff91f27cdcac3eca4fe96e1155a |

| Report, input or record | md5 |
|---|---|
| `audit_hostile.md` | a44999443d0a54ddfbc1132489c71c8e |
| `blind_reconstruction.md` | 5d3c2066d711b6f01e5913bc43046c44 |
| `blind_statements_level1.md` | e82f3e0e28ce82821a2b5ef070263be8 |
| `blind_statements_level2.md` | d71f6a97ae6fe2706857582c31904f61 |
| `code_integrator/formal_check_coordinateBound.md` | b8564cc468f9a6b6985fce84ab7e9a49 |

Recorded: 04:08 PT, commit {{COMMIT}}.
