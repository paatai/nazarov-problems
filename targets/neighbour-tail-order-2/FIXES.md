Curated by Paata Ivanisvili

# N066, target neighbour-tail-order-2: corrections of the audits and where they were carried out

The audited texts `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md` are unchanged. The corrected texts are `constructor_A_v2.md`, `constructor_A2_v2.md`, `constructor_A3_v2.md`. They were made by the program `apply_fixes.py`, which contains every old and every new text and
stops if an old text does not occur exactly once. No statement of a theorem changed, except that a constant is now defined in Theorem 4. "Must" = required by the auditor, "cosmetic" = proposed.

## constructor_A.md (hostile audit `audit_hostile_A.md`, Section 6)
| no. | kind | place (line of the audited text) | what was changed |
|---|---|---|---|
| 1 | must | 4.6, lines 221-222; used also in 6.8 and 7.5 | new paragraph on measurability: all events are analytic sets, so Fubini's theorem can be used and P* = P in all theorems |
| 2 | must | summary, line 10; sheet text, line 821 | "still has to travel a distance >= 1" replaced by "the remaining part has diameter >= 1" (a remaining part of length >= 1 and diameter < 1 is not covered) |
| 3 | cosmetic | 7.7, line 621 | "stop" in 7.7-7.9 means a stop in a slow interval |
| 4 | cosmetic | 7.0, line 491 | Lemma 9(i) holds up to the distance 100 rho_0 |
| 5 | cosmetic | Lemma 15(a), line 514 | r_a is at least 8 Delta later than the beginning of its slow interval |
| 6 | cosmetic | 7.5, line 586 | reason for the bound of the standard deviations |
| 7 | cosmetic | Theorem 2 from Theorem 3, line 56 | the deduction is written out as a new section 7.10 (text of the audit, Section 5) |
| N1 | integrator | Section 9, item 4 | dated remark: the statement on the lower bound exp(-CR^{14/5}) is out of date (Theorem 5) |

## constructor_A2.md (hostile audit `audit_hostile_A2.md`, Section 2; all cosmetic)
| no. | place | what was changed |
|---|---|---|
| 1 | Theorem 4 | C_1 is defined (constant of Lemma 7 of the first text) |
| 2 | Section 1, "Comparison" | the rate is linear in T only for M^{C_4} <= T <= e^M |
| 3 | Section 3.1 | why C_4 >= 2C_6'+1 is enough |
| 4 | Section 5.2 | why the slow eigendirections at two times of different slow intervals can be compared |
| 5 | Section 6.2(c) | the case abs(u(0)-u_0) < 1 |
| 6 | Section 10, item (3) | passage to the limit at the point q', where U = -M |
| 7 | Section 11, first paragraph | order of the constants |
| 8 | Section 15 (sheet text) | another letter for D_z; "for R >= 1, C, c absolute"; the upper bound rests on two texts |

## constructor_A3.md (hostile audit `audit_hostile_A3.md`, Section 6)
| no. | kind | place (line of the audited text) | what was changed |
|---|---|---|---|
| 1 | must | 3.3, line 60 | new paragraph on measurability (Borel numbering of the saddles, separatrices, legs and stops) |
| 2 | wording | Section 8, line 125 | what is known for separatrices that are slow close to their end (Theorem 1 only) |
| 3 | discussion | Section 8, line 127 | what else has to be improved for the exponent 8/5: threshold T >= CK^{90} from the number of slow intervals |
| 4 | cosmetic | 3.3, line 57 | definition of the slow intervals for u > 0 |
| 5 | cosmetic | 3.1, line 37 | T >= K^{50} is used, too |
| 6 | cosmetic | Section 5, line 91 | why the saddle and its separatrix depend analytically on the parameter |
| 7 | cosmetic | Section 11, line 145 (sheet text) | wording of the comparison with a fixed point |

*The sentences "No outside audit yet" and "Two readers checked ..." in the heads of the texts are those of the constructor at the time of writing; the present state is in AUDIT.md.*
