Curated by Paata Ivanisvili

# AUDIT — target `riesz-null-forms-integer` (N037, N041, N045, N050, N056, N058; also N046; 22 and 30 December 2026, PT)

Continuation of `riesz-square-function` ([I]). There ∫|R^sμ|²dμ is written as a sum of non-negative square functions for d ≤ 11 and for min(s,d−s) ≤ 3 (and slightly more). Here the same is done for many more pairs (s,d), by adding kernels that do not change the triple integral. It is also proved that this method cannot reach all pairs.

**The range now (Part 3, 30 December 2026).** (s,d) is positive for all real s with min(s,d−s) ≤ 15 in every dimension, for all real 1 < s < d ≤ 58, for all integers 1 < s < d ≤ 59, and for some further pairs, which are listed in Part 3. The sheets show this range.
**The range after Part 2 (22 December 2026, 09:30 PT).** (s,d) is positive for all real s with min(s,d−s) ≤ 14 in every dimension, for all real 1 < s < d ≤ 57, for all integers 1 < s < d ≤ 59, and for some further pairs.
Part 1 (Theorems 1–6) is the record of 04:38 PT. Between the two parts the range was extended by a duality s ↔ d−s (06:50 PT: d−s ≤ 13, all real s for d ≤ 51, all integers for d ≤ 53; `targets/square-function-sio-direct/AUDIT.md`, Part 3).
**N056 (22 December 2026, 09:05 PT)** is solved for all pairs, with all homogeneous odd kernels in place of the Riesz kernels alone: `targets/homogeneous-kernels-all-pairs/AUDIT.md`. This does not change the range of positive pairs.

# Part 1: Theorems 1–6 (state of 04:38 PT)

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 96d1d9280f082fae825d4fba130ea6fe at the audit; now 0b85293272c59f8cec96ea6f1c93fda6 (new last section "Errata after the audit") | Theorems 1–3, with proofs |
| `constructor_A2.md` | 7dfffb7b1eceac96108353e47723d468 at the audit; now 2644929f5bb3337fc2486221e020dfe5 (the same) | Theorems 4–6 (limits of the method), with proofs |
| `audit_hostile_A.md` | 72bf9d88a2a8d2bd2431520454d63163 | hostile audit of `constructor_A.md` (final 04:17 PT) |
| `audit_hostile_A2.md` | 4ba8a31d5bd53f931b144e65bc45acd8 | hostile audit of `constructor_A2.md` (final 04:17 PT) |
| `blind_statements_A.md`, `blind_hints_A.md` | be61797db73eff50d1673f2b5438c36b, d7f2c4764bbbb1fe0bfc57ada8705058 | statements and hints for the second reader (hints not opened) |
| `blind_reconstruction_A.md` | d4c37c269b7c7468d7133c0bd0295f66 | blind reconstruction of Theorems 1–3, level 1 (statements only; final 03:31 PT) |
| `blind_statements_A2.md`, `blind_hints_A2.md` | dfdfa85d7b6bb4fdda06310e07639ad6, a55e3abf99fbee6739d6390c278e83fc | the same for Theorems 4–6 (hints not opened) |
| `blind_reconstruction_A2.md` | 616213b2edaaaf0e6b49859ab1056693 | blind reconstruction of Theorems 4–6, level 1 (verdict 04:07 PT; final 04:35 PT, with a literature section) |

*Programs that belong to a proof* (positivity of explicit polynomials, exact integer or rational arithmetic): `code_A/verify_alldim.py`, `code_A/verify_fd.py`, `code_A2/verify_dual.py`; the same certificates again with other methods: `code_audit_A/aud1_exact.py`, `code_audit_A/aud4_dual.py`, `code_audit_A/aud8_convert.py`; other certificates, found and verified by the second reader: `code_blind_A/verify.py`, `code_blind_A/crosscheck.py`, `code_blind_A2/verify_certificates.py`, `code_blind_A2/second_check.py`.
Everything else in the code folders is numerical evidence; no proof uses it. `code_A3/` is later work and not part of Part 1 (see Part 2).

## Verdict (22 December 2026): VERIFIED
Let 1 < s < d, d an integer, s real. (s,d) is *positive* if there is a kernel B_x+N_x, N_x a null form (its sum over the three vertices vanishes), with the size bound (A2) and with multipliers b_l(τ) ≥ c_lτ²(1+|τ|)^(−N_l), b_1(τ) ≥ c_1(1+|τ|)^(−N_1).
- **Theorem 1.** (s,d) is positive (a) for every real 1 < s ≤ 13 and every d > s; (b) for every d ≤ 50; (c) for d−s ≤ 3; (d) if for one of the 14 pairs (s₁,d₁) = (15,56), (17,56), (19,56), (21,53), (23,53), …, (37,53), (43,57), (49,57) either s = s₁, d ≤ d₁, or s ≤ s₁−1, d−s ≤ d₁−s₁. Consequence for integers s: every d ≤ 52.
- **Theorem 2.** For positive pairs the theorems of [I] hold (N041, N045, N050, N056, N037; for AD-regular measures also N046), with B_x+N_x in place of B_x.
- **Theorem 3.** (i) (s,d′) positive, s < d < d′ ⟹ (s,d) positive. (ii) (s′,d′) positive, j ≥ 1 real, 1 < s′−j < d ≤ d′−j ⟹ (s′−j,d) positive.
- **Theorems 4–6.** If s ≥ 62 and d−s ≥ 36, or s ≥ 32 and d−s ≥ 60, then every kernel of order s of size ≤ C(Mμ)^(−s) (M, μ the longest and the shortest side) that is positive semi-definite and has the vertex sum c·p_s is c·K(x−y)·K(x−z). So these pairs are not positive, and there is no sequence of positive pairs with s → ∞ and d−s → ∞.

- **Hostile audit A: VALID.** One missing hypothesis (s′−j < d in Theorem 3(ii)) and four remarks on the wording; no error in a proof.
- **Blind reconstruction A (level 1): VALID**, with complete own proofs: a different notation and a different proof of Theorem 1(c) without computer, own certificates (s = 13 for all d ≥ 19; s = 15, 17, …, 47 at d = 53), an own extension of Theorem 3(ii) to 0 < j < 1, own proofs of the consequences in Theorem 2. The same missing hypothesis was found.
- **Hostile audit A2: VALID.** Three remarks on the wording.
- **Blind reconstruction A2 (level 1): VALID**, with complete own proofs (invariance of the integral by an inversion instead of polar coordinates, compactly supported regularization instead of the heat kernel, Theorem 5(ii) with one averaged test function instead of an averaged kernel) and own certificates with integer exponents (27, 19 and 6 terms). No correction.

## Who checked what
| Statement | Audit | Blind |
|---|---|---|
| Theorem 1(a)–(c) | yes, own exact program for the certificates | yes, own certificates |
| Theorem 1(d) | yes, own exact program for all 14 certificates | in part, with own certificates: integers d = 51, and d = 52 except n = 48; not the pairs with d₁ = 56, 57. For the record all 14 certificates of the constructor were also verified with the program and the criterion of the blind reconstruction (`code_audit_A/aud8_convert.py`) |
| Theorem 3 | yes | yes |
| Theorem 2: Wolff energy, zero measures, rectifiability (N041(a), (b), N045(a), N050, N056), N046 | yes | yes |
| Theorem 2: capacity form and bounded potentials (N041(c), N045(b)), criteria of N037 | yes: the proofs of [I] use only the properties of the kernel that every positive pair has | no; for the kernel of [I] see `riesz-square-function/AUDIT.md` (audit and third reading) |
| Theorems 4, 5, 6 | yes, own exact program for the certificates | yes, own certificates |

Every statement on the sheets has at least two complete checks (constructor's proof not counted; for the last-but-one line the second check is the one of [I]).
The record was written by the auditor. He read both blind reconstructions after his own reports were final, recomputed the range of pairs, and reran the exact programs of the second reader with the same results.

**One check only, not on the sheets:** Remark in Section 5 of `audit_hostile_A2.md` (averaging over similarities); the criterion of Section 7.1 of `audit_hostile_A.md`; the pairs d = 51, s ≤ 47 of the blind reconstruction (for some real s between 18 and 43 not contained in Theorem 1; with them all d ≤ 51 would be settled for real s); all numerical indications where the method ends.

## Required fixes and where they are applied
Audit A, F1 (hypothesis), F2, F3, F5: errata of `constructor_A.md`. F4 (B_x+N_x instead of B_x): sheets N037 and N041. Audit A2, F1–F3: errata of `constructor_A2.md`.
*Added in the third reading:* "positive semi-definite" in Theorems 4–6 means non-negative for real functions of any sign. For the applications it would be enough that the form is non-negative (with a lower bound) for positive measures. Such kernels are not excluded by Theorem 6. The sheets say "positive semi-definite"; sheet N041 mentions the difference.

## Recorded: all five remain partial, with the range in the header
| Problem | Answered completely | Open |
|---|---|---|
| N041, N045, N056 (non-integer s) | d ≤ 50; in every dimension s ≤ 13 and d−s ≤ 3; the pairs (d) of Theorem 1 | d ≥ 51, s > 13, d−s > 3, minus the pairs (d) and minus d−s ≤ s_d of [I] (3 < s_d ≤ 3.19…) |
| N050 (integers n) | d ≤ 52; in every dimension n ≤ 13 and d−n ≤ 3; the pairs (d) | d ≥ 53, n ≥ 14, d−n ≥ 4, minus the pairs (d); the first open one is (20,53); there only sets whose lower density vanishes almost everywhere (by N046) |
| N037 (integers m, dimension n) | the same with (m,n) for (n,d) | the same; there only measures that are not AD-regular (by N046) |

*The method* (positive semi-definite three-point kernels) is undecided for d ≥ 51 and: s ≥ 62, 3 < d−s < 36; 32 ≤ s < 62, 3 < d−s < 60; 13 < s < 32, d−s > 3 (minus the settled pairs). Theorem 6 is no evidence against the statements of the problems.
Literature status of all five problems: unchanged. In each sheet the range is set by the macros `\provedrange`, `\openrange`.

## Known and new
New as far as we can tell: null forms in the identity for ∫|R^sμ|²dμ, the change of dimension and order with a real parameter, Theorems 1 and 2 for the new pairs, Theorems 4–6. Known: d−1 < s < d (Jaye–Nazarov–Reguera–Tolsa), s = d−1 (Nazarov–Tolsa–Volberg), AD-regular measures (N046, solved in the literature for all pairs). Farag (1999, 2000) proved that the symmetrization of the Riesz kernels of order m > 1 is never a non-negative function of the points; this is a different statement. The duality used for Theorem 4 is the one of three-point bounds (Bachoc–Vallentin, Cohn–Woo). Integration over fibres of positive definite functions is classical (Matheron).

---

# Part 2: orders and codimensions up to 14; all integers for d ≤ 59, all real s for d ≤ 57 (verified 22 December 2026, 09:21 PT)

| Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| **Theorem 12** (`constructor_A5.md`): (s,d) is positive for every real s > 1 and every integer d > s with s ≤ 14 or d−s ≤ 14 | A5, 08:54 PT: VALID (F1–F5: wording) | A5, 09:11 PT: VALID, own complete proof with another kernel |
| **Theorem 13** (`constructor_A6.md`): (i) (s₁,60) is positive for the odd s₁ from 17 to 43; (ii) (n,d) for all integers 1 < n < d ≤ 59; (iii) (s,d) for all real 1 < s < d ≤ 57 | A6, 09:13 PT: VALID (F1–F4: wording) | A6, 09:21 PT: VALID, own certificates |
| The pairs (49,65), (61,76) of `constructor_A3.md` (input of Theorem 13(ii), (iii); only (49,65) is needed) | A6: VALID, own exact program | black box there. For this record the two certificates were also verified with the program of the second reader (`code_audit_A6/aud7_cross.py`) |
| Duality from the larger to the smaller order for every kernel with (A1), (A2) (`constructor_A4.md`, Theorem 8(a); input of Theorem 12) | read line by line in A5: correct | black box there. The theorem on record (`square-function-sio-direct`, Part 3) needs finite sums of monomials. See the remark below |
| Consequences for the problems (Theorem 2 of Part 1: N041, N045, N050, N037, N046; for N058 `square-function-sio-direct`, Part 2) | VALID | not part of the statements; they hold for every positive pair, as recorded there |

*Remark (no gap from the second black box).* Theorem 13 uses only the duality for finite sums of monomials. In Theorem 12 the orders s ≤ 14 are proved without duality in `constructor_A5.md`; for d−s ≤ 14 the second reader's kernel of order 14 is a finite sum of monomials (with half-integers among the exponents) and positive in every dimension d ≥ 15, so the duality on record gives (d−14,d) for every d ≥ 16, and Theorem 3(ii) gives the rest.

## Files of Part 2
| File | md5 | Remarks |
|---|---|---|
| `constructor_A3.md` | bb80e3b63cb53e2498fc6141d6200ad6 | used: the certificates of its Table 4. All five were verified in audit A6; Theorem 7 there is contained in Theorem 12 except for the pairs from (49,65), (61,76). Its sheet text is outdated |
| `constructor_A4.md` | f705cbcf31f027bd0d56bc262a8cf8cd | used: Theorem 8, Lemmas 4–7. Not recorded: Theorem 11 (see "One check only") |
| `constructor_A5.md` | babf545c40a9f93de68f10782085f62e | audited version 2a6d49a15ef953ca0acefcdf28a8ecfe; after that only "Errata after the audit" was added |
| `constructor_A6.md` | 4df64667d76ba2dda9d1fc6877b8b2a7 | audited version cdec3fae960b76faefb4111bd3fc7260; the same |
| `audit_hostile_A5.md`, `audit_hostile_A6.md` | ac82f034bec34ab22cc170b4aa825cc9, 485acc9f73d9b9e8e383e933a7d80256 | final |
| `blind_statements_A5.md`, `blind_statements_A6.md` | 6d3165f1142352f1a0de3576751ea75a, 7d8aac817ccd991be0ac4457ee7e0026 | level 1: statements and black boxes (hints not opened) |
| `blind_reconstruction_A5.md`, `blind_reconstruction_A6.md` | 5e03bb7c6439ce3d90b07101390dd08a, b91aaceb13aad8c4423fb4157e76f963 | final |

*Programs that belong to a proof:* `code_A5/verify_order14.py` (it imports `code_A/verify_alldim.py`), `code_A6/verify_fd.py`, `code_A3/verify_strip.py` (exact rational arithmetic). The same certificates with other methods: `code_audit_A5/aud1_exact.py`, `aud2_certificate.py`; `code_audit_A6/aud1_forms60.py`, `aud2_a3pairs.py`, `aud3_rays.py`, `aud7_cross.py`; ranges: `code_audit_A6/aud5_ranges.py`. Of the second reader: `code_blind_A5/verify14.py` (exact and ball arithmetic with error bounds), `code_blind_A6/verify60.py` (exact). Everything else is numerical evidence.

## The checks
- **Hostile audit A5.** Every step derived again: integration over one more variable, the multipliers in all dimensions, the step from j = 1 to real j ≥ 1, the codimension through □ⁿ. Own exact program for the form of order 15. A formula that explains the effect: the multipliers of the integrated kernel in dimension d are non-negative combinations of those of the given kernel in dimension d+1. Quadrature of the kernels, also at points where the form of order 15 has negative multipliers.
- **Blind reconstruction A5.** Another route: one explicit kernel of order 14, with integers and half-integers among the exponents, that is positive in every dimension; its positivity is proved in exact and ball arithmetic. Then duality for □ʲB and change of dimension.
- **Hostile audit A6.** Own exact program for the seven forms (own polynomials W_k, Bernstein subdivision in place of Sturm sequences, a second proof for l ≥ 60), and for all five certificates of `constructor_A3.md`. Quadrature of the kernels and of the dual kernels. Test of the size bound on degenerate triangles in exact arithmetic. Bookkeeping: open at d = 60 are exactly n = 18, 20, …, 42.
- **Blind reconstruction A6.** Seven own certificates in dimension 60 (s = 17, 19, 21, 31, 33, 35, 37), found and verified with own programs; the other seven orders by duality.
- **Third reading** (22 December 2026, 09:22–09:30 PT; the reader is the auditor and the recorder): both blind reconstructions completely, no gap. New programs: `code_audit_A6/aud7_cross.py` (exact: the certificates of the second reader with the program of the audit and conversely; the ranges from eight forms and their duals), `code_audit_A5/aud7_second_kernel.py` (second kernel of order 14: sum over the vertices exact; multipliers certified positive at 6960 points; a test, not a proof).

## Fixes required by the audits
| No. | Fix | Where it is done |
|---|---|---|
| A5: F1, F3, F5 | limits of the orders; multipliers of the integrated kernel; import of a program | errata 1, 4, 6 of `constructor_A5.md` |
| A5: F2, F4 | N058 added; macros and numbers of the sheets | errata 3, 5; all sheets |
| A6: F1, F4 | the pairs of `constructor_A3.md`; H ≥ 2 | errata 1, 4 of `constructor_A6.md` |
| A6: F2, F3 | N058 added; one joint change of the sheets | errata 2, 3; all sheets |

## Recorded: no status changes
| Problem | Answered completely | Open |
|---|---|---|
| N041, N045 (non-integer s) | d ≤ 57; in every dimension s ≤ 14 and d−s ≤ 14 | d ≥ 58, s > 14, d−s > 14, minus the further pairs |
| N050 (integers n) | d ≤ 59; in every dimension n ≤ 14 and d−n ≤ 14 | d ≥ 60, n ≥ 15, d−n ≥ 15, minus the further pairs; first d = 60, n = 18, 20, …, 42; only sets whose lower density vanishes almost everywhere (by N046) |
| N037 (extension 1 < m < n−1; solved in the literature for m = n−1) | the same with (m,n) for (n,d) | the same; only measures that are not AD-regular (by N046) |
| N058 (direct proofs) | both ranges | as N041; for integers as N050 |
| N046 (solved in the literature for all pairs) | own addition: an independent proof for d ≤ 59 and for min(n,d−n) ≤ 14 | — |
| N056 (solved for all non-integer s, `homogeneous-kernels-all-pairs`) | no change; the sheet states a smaller range for the Riesz transform alone, which stays correct | — |

*Further pairs:* s ≤ 48, d−s ≤ 16; s ≤ 15, d−s ≤ 49; s = 16 or 49, d ≤ 65; s ≤ 60, d−s ≤ 15; s = 15 or 61, d ≤ 76; d = 60 and s odd, 17 ≤ s ≤ 43; d = 58 and k ≤ s ≤ k+1 for an odd k from 15 to 41.
*Limits of the method:* as in Part 1. Undecided are for example all orders from 15 to 30 in high dimensions. This is no evidence against the statements of the problems.

**One check only, not on the sheets:** Theorem 11 of `constructor_A4.md` (no positive pair with s ≥ 61, d−s ≥ 32; it follows from Part 1, Theorem 6, by duality); further real s for d = 58 (`audit_hostile_A6.md`, Section 4); all numerical remarks on where the method ends. The second reader reports a very small positive margin for the order 15 with exponents in ¼ℤ (not verified).

## Known and new
New as far as we can tell: Theorems 12 and 13 and their consequences for the pairs that were open before. Known: as in Part 1; that integration over additional variables preserves positive definite functions is classical (Matheron). For AD-regular measures (N046) the statements are known for all pairs from a preprint of 2026; only the proof is new. *Search:* during the two audits (22 December 2026, 08:36–09:13 PT; web and arXiv: Riesz transforms with Wolff energy, with rectifiability in codimension > 1, three-point forms): the questions for non-integer s ∈ (1,d−1) and for sets of finite measure without regularity are still stated as open.

## Record of Part 2
Recorded on 22 December 2026, 09:30 PT, by the auditor: sheets N037, N041, N045, N046, N050, N058; one line in each of the six blocks of `catalog/openness/B_riesz.md`. On N041 the description of the kernels is shorter now: the eight forms (49,65), (s₁,60) replace the 14 pairs of Theorem 1(d), which are contained in the new range.
Outdated descriptions in papers (no theorem changes): `paper/riesz-square-function/main.tex`, l. 250–252 (final paper); `paper/square-function-riesz-all-odd-kernels/main.tex` and `paper/homogeneous-kernels-wolff-energy/main.tex`, l. 158 (smaller range, correct). *(Done on 22 December 2026, 19:35 PT: dated note at the end of Section 1.8 of that paper.)*

# Part 3: orders and codimensions between 14 and 15, in every dimension; computer-assisted (text P15 of constructor P1; 30 December 2026)

## Verdict: VERIFIED (hostile audit: all statements VALID, text with fixes, all carried out; blind reconstruction: PROVED at level 1, with another certificate)
| Statement (`constructor_P1_order15_v2.md`) | Hostile audit (15:14–15:49 PT) | Blind reconstruction (15:14–20:22 PT, level 1) |
|---|---|---|
| **Theorem 1.** (s,d) is positive for all real s > 1 and integers d > s with s ≤ 15 or d−s ≤ 15 | VALID, given Theorem 3 of `constructor_A.md` and Theorem 8(a) of `constructor_A4.md` | PROVED from his own Proposition 4 |
| **Proposition 7** (blind statements: Proposition 4): one kernel of order 15 that is positive in every dimension d ≥ 16 | VALID; the finite computation was repeated completely with own programs, from the definition of the kernel | PROVED with **another kernel**: 308 terms with complex exponents, own programs |
| Lemmas 3 to 6 (bounds, dual kernels, multipliers, criterion) | VALID, derived again | own versions, PROVED |
| **Corollary 2** (N041, N045 for s ∉ ℤ; N037, N050 for integers) | VALID, given Theorem 2 of `constructor_A.md` | PROVED from Theorem 1 |

So the new range has two proofs with two independent certificates. The duality and the change of dimension (`constructor_A4.md`, `constructor_A.md`) are common to both.

**What the computer certifies.** The kernel is B = VL with 153 rational numbers β_k(u,v), exponents in ½ℤ (`code_P15/form15.json`). (1) *Exact rational arithmetic:* the sum of B over the three vertices is 28p₁₅, and the linear conditions (E1), (E2) hold. (2) *Exact polynomials and ball arithmetic (FLINT/Arb, 220 bits):* a function Φ_n(τ) is positive for all n ≥ 0 and all τ ≠ 0. For |w| ≥ 20, w = (n−5)/2+iτ/2, this is an expansion in |w|^{−1/2} with a proved remainder on two compact charts that contain |w| = ∞; for |w| ≤ 20 one has n ≤ 45, and finitely many intervals are treated. The dimension d does not enter: if all multipliers are positive, the kernel is positive in every d ≥ 16.

| Program | Whose | Content | Result |
|---|---|---|---|
| `code_P15/verify15.py 20 123` | constructor | (1) and (2) | all checks passed (constructor, auditor, integrator; less than a minute) |
| `code_audit_P15/kernel.py`, `region_a_poly.py`, `region_a.py`, `region_b.py` | hostile auditor | (1) and (2) from the definition, other remainder, other intervals | positive: 968 rectangles, 22 111 intervals |
| `code_audit_P15/other_orders.py` | hostile auditor | kernels of the orders 5, 7, 9, 11, 13 from scratch, exact | confirms the method and the range up to 13 |
| `code_blind_P15/verify_all.py certificate.json 1` | blind reader | his kernel: exact conditions, ball arithmetic (one part in double precision with an error allowance) | verified, about 18 minutes |

## The range now
(s,d) is positive for all real s with min(s,d−s) ≤ 15 in every dimension, for all real 1 < s < d ≤ 58, for all integers 1 < s < d ≤ 59, and for these further pairs: s ≤ 48, d−s ≤ 16 (s real); s = 16, d ≤ 65; s = 49, d = 65; d = 60 and s odd. (d = 58 for all real s: `paper/square-function-riesz-all-odd-kernels`, Theorem 1.2.)
| Problem | Answered | Open |
|---|---|---|
| N041, N045 (s ∉ ℤ) | d ≤ 58; s ≤ 15; d−s ≤ 15; d−s ≤ 16 with s ≤ 48 | all other s ∉ ℤ with d ≥ 59 |
| N050, N037 (integers n; for N037 (m,n) in place of (n,d)) | d ≤ 59; n ≤ 15; d−n ≤ 15; n = 16, d ≤ 65; d−n = 16, n ≤ 49; d = 60, n odd | all other n with d ≥ 60; the first are d = 60, n = 18, 20, …, 42; there only sets whose lower density vanishes almost everywhere (by N046) |
| N058 (direct proofs without compactness), N056 (the Riesz transform alone), N046 (second proof) | the same ranges | as before, for the smaller open range |
**All labels stay as they are** (N041, N045, N050 partial). The theorem is no evidence for order 16: in this class of kernels the best margin at order 16 is negative (numerical).

## The fixes of the hostile audit
| Issue | Content | Carried out |
|---|---|---|
| 1 (completeness) | proof of the constants of Stirling's remainder, which were only quoted | `constructor_P1_order15_v2.md`, Section 4, Part 2 |
| 2 (cosmetic) | the proofs are complete in the text | ledger |
| 3 | which places on the sheets change, and which do not | 26 replacements on N037, N041, N045, N046, N050, N056, N058; item (ζ) on N041. On N041, N045 and N050 the further pairs are now listed exactly |

**Integrator (third reader):** read the text and both reports; derived again Section 5 (all pairs from one kernel), Lemma 6 and the case distinction between |w| ≤ 20 and |w| ≥ 20; ran `verify15.py` again (all checks passed). No error found. There is no paper for this part: the paper `square-function-riesz-all-odd-kernels` has the complete proof for min(s,d−s) ≤ 14; its dated note comes with the next package.

## Files of Part 3
| File | Content |
|---|---|
| `constructor_P1_order15_v2.md` | the text with the fixes (md5 049d20da091990384e2a785250976829): **use this one** |
| `constructor_P1_order15.md` | the audited text (md5 10f0d437a996449b88e790420acb85dc) |
| `audit_hostile_P15.md`, `code_audit_P15/` | hostile audit (md5 01f770fcd06a997e387269a38c65c87f), programs and outputs |
| `blind_statements_P15.md` | statements for the blind reader (md5 6791c58fb0ff01ab78f7525231a95fcc) |
| `blind_reconstruction_P15.md`, `code_blind_P15/` | blind reconstruction (md5 0f44e5c071c112adb3a51ec50dacf4ce), certificate (md5 cf83580b9f7bc6d09cc3e6ea2f21fda4), programs, output |
| `code_P15/` | certificate, verifier, two outputs, tests (`code_P1/` in the text) |

## Record of Part 3
Published at 21:10 PT in commit 6cc54e208, with the sheets N037, N041, N045, N046, N050, N056, N058. Entered at 21:14 PT: `problems.yaml` (the same problems), `catalog/openness/B_riesz.md`, `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. The dated notes in the six papers that quote the old range are not entered yet; they come with the next package. No label and no count changed.
