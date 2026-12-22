Curated by Paata Ivanisvili

# AUDIT — target `riesz-null-forms-integer` (N037, N041, N045, N050, N056; also N046; 22 December 2026, PT)

Continuation of `riesz-square-function` ([I]). There ∫|R^sμ|²dμ is written as a sum of non-negative square functions for d ≤ 11 and for min(s,d−s) ≤ 3 (and slightly more). Here the same is done for many more pairs (s,d), by adding kernels that do not change the triple integral. It is also proved that this method cannot reach all pairs.

**Later result (22 December 2026, 06:50 PT).** The range recorded below was extended by a duality s ↔ d−s (Fourier transform of the kernels): every real s > 1 with d−s ≤ 13, all real s for d = 51, all integers for d = 53. See `targets/square-function-sio-direct/AUDIT.md`, Part 3; the five sheets show the larger range. The tables below are the state of 04:38 PT.
**N056 (22 December 2026, 09:05 PT)** is solved for all pairs, with all homogeneous odd kernels in place of the Riesz kernels alone: `targets/homogeneous-kernels-all-pairs/AUDIT.md`. This does not change the range of positive pairs.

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
Everything else in the code folders is numerical evidence; no proof uses it. `code_A3/` is later work and not part of this record.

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
