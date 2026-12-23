Curated by Paata Ivanisvili

# AUDIT — target `fiid-three-colouring` (N193; 21 December 2026, PT)

**Problem.** N193: the least number χ_IID(T_d) of colours of a factor-of-IID proper colouring of the d-regular tree (Lyons–Nazarov 2009, Section 5).
**Claims.** Theorem 1: χ_IID(T_4) = χ^Γ_IID(T_4) = 3 for every group Γ that acts simply transitively on the vertices (R. Thornton, arXiv:2402.02575, Problem 4.1). Theorem 2: approximate Γ-FIID proper k-colourings of T_d force k(1−1/k)^{d/2} ≥ 1. Theorem 3: χ_IID(T_6) = 4 and χ_IID(T_5) ≤ 4.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 9275f6de307c0b1a5c7dd49f7dcedb2b (audited version); 0c404de87c9f95dfb927f045b95a6f54 (now) | the only change is the appended section "Errata after the audit" (F1–F4) |
| `audit_hostile_A.md` | 232145102756582d598dd95752ac890f | hostile audit |
| `blind_statements_A.md` | e7b9f1504986daf1e5f3665898c7e3f8 | the statements given to the blind reader |
| `blind_reconstruction_A.md` | bbc3b04b8f8caa24325821209e79f0cc | blind reconstruction, level 1 |
| `audit_extension_B.md` | 4a60b2a0b2443a6e114f49eb592381b1 (version of 23:27 PT, 21 December) | second reading of the extension to d ≤ 13; closed bound for all d. A later Section 7 (limits of the method) has one reader so far; it is not recorded here and not used in the paper |
| `code_A/`, `code_audit_A/`, `code_blind_A/`, `code_extension_B/` | | certificates and tests |

## Verdict: VERIFIED
- **Hostile audit A** (22:50 PT): Theorems 1 and 3, Lemmas 1–4, Proposition 5, Lemma 6 and the certificate VALID; Proposition 7 VALID with one missing sentence (F3); Theorem 2 VALID, but known in substance (F2); sheet text with fixes (F1, F2). The finite certificate was confirmed by an independent program in interval arithmetic and, for (d,k) = (4,3), by the closed form of Shi and Wormald; all deterministic statements passed a brute-force test on 274,000 random trees.
- **Blind reconstruction A, level 1** (bc-fa77bd0e; 22:39 PT): Theorems 1–3 VALID, no correction. The proof is different and shorter: one uniformly random order of all vertices, a closed equation x = (1−t)g(x) for the probability that a vertex is uncoloured, and the criterion xg′(x) < g(x) on (0,1], which is a polynomial inequality that can be checked by hand for (4,3), (5,4), (6,4). Theorem 2 is proved by a first moment count on random permutation graphs.
- **Reading by the recorder** (22:55 PT; the recorder is the author of the hostile audit): the blind proof was checked line by line (Sections 1–5), and the polynomial identities of its Section 3 with a computer algebra system. No objection. The sheet gives this proof in brief and mentions the first one.

## Fixes
| Fix | Content | Applied |
|---|---|---|
| F1 | the asymptotic constant is known (Rahman–Virág, Bernshteyn), so it is not open | errata; sheet |
| F2 | credit: Molloy–Reed (in Shi–Wormald II, Theorem 1.3) and Aronesty (arXiv:2612.08173) for the lower bound; Bowen, Rahman–Virág, Backhausz–Szegedy for the entropy inequality; Shi–Wormald I, (4.21)–(4.22), for the linear system; Achlioptas–Moore for the greedy rule (corrected on 22 December: it is due to Achlioptas–Molloy 1997, see the section on the paper) | errata; sheet |
| F3 | Proposition 7(b): the path stays in [0,1]^𝒯 | errata |
| F4 | rounding in `certificate.out` | errata |

## Known, new, open
- **Known:** the lower bounds; χ_IID(T_3) = 3; approximate 3-colourings of T_4, approximate 4-colourings and exact 5-colourings of T_6 (Thornton); the values for random regular graphs (Shi–Wormald); χ_IID(T_d) = (1+o(1))d/ln d, for the groups Γ and for Aut(T_d) (Bernshteyn 2019 and 2023, Rahman–Virág); the greedy algorithm with forced colours and its range (1+o(1))k ln k on random graphs (Achlioptas–Molloy, FOCS 1997).
- **New as far as we can tell:** exact FIID 3-colourings of T_4 and exact FIID 4-colourings of T_5 and T_6. This answers Thornton's Problem 4.1 and, with Bowen's theorem on weak isomorphism of Bernoulli shifts, Problem 1.1 of the AIM problem list "Descriptive graph theory" (measurable chromatic number of the shift of F₂ on 2^{F₂}: it is 3).
- **Open:** whether χ_IID(T_5) is 3 or 4; which of the two values is right for 7 ≤ d ≤ 13; the exact values for d ≥ 14.

Recorded on the sheet N193 (partial) at 22:58 PT, 21 December 2026.

## Extension to all degrees: VERIFIED (23:27 PT, 21 December 2026)
| Statement | First proof | Second, independent check |
|---|---|---|
| χ_IID(T_d) ≤ χ_IID(T_(d+1)) ≤ χ_IID(T_d) + 1 | `audit_hostile_A.md`, A3 | `audit_extension_B.md`, Section 1 (complete proofs) |
| χ_IID(T_d) ∈ {4,5} for 7 ≤ d ≤ 9 and χ_IID(T_d) ∈ {5,6} for 10 ≤ d ≤ 13 | `audit_hostile_A.md`, A4: certificates for (9,5) and (13,6), with Proposition 7 of `constructor_A.md` | `audit_extension_B.md`, Section 2: both certificates confirmed by a different program. For d ≤ 12 also from the polynomial criterion with (d,k) = (9,5), (12,6) (Sturm chains in `code_blind_A/verify_exact.py`; exact root counts and Bernstein coefficients by the recorder) |
| χ_IID(T_d) ≤ k for all k ≥ 3 and 3 ≤ d ≤ 1 + k ln k | `audit_extension_B.md`, Section 4 (total positivity; 3 ≤ k < 2500 by computer, k ≥ 2500 by estimates) | read line by line by the recorder; in addition an independent and shorter proof by the recorder (`paper/fiid-three-colouring`, Section 3.4: 6 ≤ k ≤ 99 in integer arithmetic, k ≥ 100 by estimates, k = 3, 4, 5 directly) |

Both proofs of the last line use the criterion x g′(x) < g(x) (Theorem A of `blind_reconstruction_A.md`), which the recorder has read line by line. Both paper auditors have checked it as well.
Added to the sheet N193 as item (3) at 23:27 PT. The asymptotic form (1+o(1))d/ln d of the last bound is due to Bernshteyn: for the groups Γ in Adv. Math. 353 (2019), and for Aut(T_d) by Theorem 3.9 in Invent. Math. 233 (2023). It is optimal (Rahman–Virág). New is the explicit condition for every d.

## Paper `paper/fiid-three-colouring`: FINAL (00:41 PT, 22 December 2026)
- Paper audit 1: ACCEPT WITH FIXES (0 fatal, 2 major, 8 minor); md5 bcc99b05cfe4ab3f26223e0177194637. Paper audit 2: ACCEPT WITH FIXES (0 fatal, 0 major, 7 minor); md5 1f434b44d502b0d11dfa5a18ff48e075. No error in a statement or proof. All fixes are applied (`REVISIONS.md`). `main.tex` md5 04aaae7dd6634bfa250ea3216bee0326, 13 pages.
- Both audits found two missing credits, in the paper and on the sheet: Bernshteyn's theorem of 2023 for Aut(T_d), and Achlioptas–Molloy 1997 for the greedy algorithm and its range. The sheet N193 was corrected at 00:41 PT.
- The paper contains Theorem A of the blind reconstruction, the bound for all degrees with the shorter proof, the values for d ≤ 12 and the lower bound. It does not contain χ_IID(T_13) ≤ 6 (sheet only).

## Second reading of Theorems B and C and of two certificates (added 06:23 PT, 22 December 2026)
- `catalog/recheck/second_readings_small_A.md`, Section 5: Theorem B VALID (own complete check); Theorem C (limits of the greedy method) VALID with one fix: the weights w_t must be 0 for types that cannot occur, a > d−(k−c); the program uses this already. The certificates (16,7) and (20,8) are confirmed by a second program. So χ_IID(T_d) ≤ 7 for d ≤ 16 and χ_IID(T_d) ≤ 8 for d ≤ 20.
- These statements are now on the sheet N193, in item (3) and in the paragraph on the limits of the methods.
- The values for d = 7 and d = 10 (4 and 5 colours) are recorded in `targets/fiid-colouring-2/AUDIT.md`. They do not contradict Theorem C, which assumes that every chosen vertex takes a uniformly random free colour. *(Corrected on 22 December 2026, 22:21 PT; before: "which concerns rules that use all colours alike", which was too strong.)*
- Outdated in the final paper `paper/fiid-three-colouring/main.tex` (not changed): Theorem `t:small` (columns d = 7, 8, 9 and d = 10, 11, 12), the sentence after it on the ranges of Shi and Wormald, Corollary `c:free` (n = 5), and open question (2) for d = 7 and d = 10. All these statements are still true, but no longer the best known ones. *(Done on 22 December 2026, 19:35 PT: dated note in question (2); the other sentences are true and stay.)*
