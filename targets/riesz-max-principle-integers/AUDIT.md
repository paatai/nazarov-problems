Curated by Paata Ivanisvili

# AUDIT: maximum principle for Riesz transforms of integer order (problem N047)

All checks were made by automated readers, not by human referees. K_s(v) = v|v|^{−s−1}, R^sμ = K_s∗μ, θ(x,r) = r^{−s}μ(B(x,r)).

## Verdict: VERIFIED (hostile audit and blind reconstruction passed)

1. **Theorem M with (M1), (M2)** (sheet N047, third Theorem). Let 2 ≤ n ≤ d−2 be integers with d ≤ 11, or min(n,d−n) ≤ 3, or min(n,d−n) = 4 and d ≤ 15, or min(n,d−n) = 5 and d = 12. There is η(n,d) > 0 such that for every real s with n ≤ s < n+η there is C = C(s,d) with sup_{ℝ^d}|R^sμ| ≤ C sup_{supp μ}|R^sμ| for all μ = ρdx, ρ ≥ 0 continuous with compact support. No value of η or C.
2. **Theorem T** (sheet N047, Statement T). Let 1 < s ≤ d−2 be real, and let μ with θ ≤ 1 be reflectionless for the s-Riesz transform. If ∫_B∫_0^1 θ(x,r)² r^{−κ} (dr/r) dμ(x) < ∞ for every ball B and every κ < 2, then μ = 0.

## Who proved which form

| Statement | Constructor (constructor_A.md) | Hostile audit | Blind reader 2 (blind_reconstruction_2.md) | Third reading |
|---|---|---|---|---|
| Theorem T under (H): s ≤ 3, or s ≥ d−3, or d ≤ 11 | proved | VALID | proved | yes |
| Theorem T for all real 1 < s ≤ d−2 | no | first audit: not examined. **Second audit (audit_hostile_T.md): the statement is true, the proof in Part A is VALID WITH FIXES** (three short fixes, below) | **proved (Part A)** | yes, Part A line by line |
| Theorem T for integers 2 ≤ s ≤ d−2, no (H) | no | no | contained in Part A | also in `targets/riesz-random-zoom/blind_reconstruction_Z.md`, Sections 4 to 6 (another proof) |
| Theorem M under (H) | proved | VALID WITH FIXES | proved (another proof) | yes |
| (M1), C = C(s,d) | proved | VALID | proved | yes |
| (M1) with one constant for all s in [n,n+η) | proved | VALID | not claimed | no |
| (M2) | proved | VALID | proved | yes |

So the general form of Theorem T has one proof (blind reader 2), one hostile audit of this proof (30 December 2026, 04:42 to 04:55 PT) and one further reading (the integrator). The sheet uses the general form in Statement T; Theorem M needs Theorem T only for s = n under the condition in 1. The second audit also confirms that Parts B to E use the condition on (n,d) only in Lemma B1.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 9f222f735fb066ed0fc2282d99a30613 | first proof, 29 December 2026 (compiled 22:55 PT) |
| `audit_hostile_A.md` | 96f2d39ddaae6d1f8e71da5588d2e36b | hostile audit, 29 December, 23:04 to 23:25 PT |
| `blind_statements.md` | c10d5aee0f0ee796b938e261a551be85 | statements for the blind readers |
| `blind_reconstruction_2.md` | 7021941ed8b23b3ce79429e9d043f69a | second proof, 30 December, 01:10 to 04:29 PT, level 1 |
| `audit_hostile_T.md` | 98becb56065a86bc1ca77b67f934154e | hostile audit of Part A (Theorem T without (H)) |
| `reading_integrator.md` | | third reading of the second proof |
| `code_audit/`, `code_audit_T/`, `code_blind_2/` | | numerical controls; no proof uses them |

A first blind reader began on 29 December and did not finish; his report contains no proof.

## Issues of the hostile audit (they concern the first proof only)

| Issue (Section 7 there) | Status |
|---|---|
| 1. an exponent in the bound of (9) | harmless; correction in the audit |
| 2. citation of RSF, Lemma 4.5: β_0 ≥ cξ² is needed | correction in the audit |
| 3. [R7]: the region \|x\| > 16, \|y−z\| < τ is not treated | correction in the audit |
| 4. one constant for all s in [n,n+η) | mentioned on the sheet, marked "hostile audit only" |
| 5. Theorem T in a larger range | contained in the result of blind reader 2 |
| 6. parameters for a paper | not needed: the paper follows the second proof |

`constructor_A.md` is not changed. Read it together with Section 7 of the audit.

## Fixes of the hostile audit of Part A (second proof; complete text)

They belong to `blind_reconstruction_2.md`, which is not changed. The paper contains them.

1. *A7, Lemma A, the step dim L = m.* "We also require E[|Z|⁴+|m_t|⁴ | X = x_j] ≤ C/δ. Let G_j(x) = E[|Z−m_t|² | X = x]. Every sequence x_j in Y_j has a subsequence with G_j(x_j) → dim L ≤ m, so limsup_j sup_{Y_j} G_j ≤ m. The mean of G_j is D(t_j) → m, and ∫_{Y∖Y_j} G_j dμ_0 ≤ ω(δ) with ω(δ) → 0, because |m_t|² ≤ E[|Z|² | X_r] is uniformly integrable. Hence μ_0{x in Y_j: G_j(x) ≤ m−½} ≤ 2ω(δ)+o(1). We remove this set from Y_j; then dim L = m."
2. *A8, A9: S is a set of real times and may contain no integer.* "By rescaling the limit, Lemma A holds for all times t_j with dist(t_j,S) ≤ 1; the integers i with S∩[i,i+1] not empty have density one."
3. *(A9): the sums control only t ≤ t_j+2T_j−1.* "For t ≥ t_j+2T_j−1 (≥ 3t_j−1) use ψ(x,e^{−t}) ≤ Ce^{t/8}."

Cosmetic: in A4 take t ≥ log(5N)+1, and in (c) only s > 0 is needed; in A9 choose Y ⊂ supp μ.

## Third reading of the second proof (integrator, 30 December 2026)

All parts (A to E and P) were read line by line: no gap. Three places need a word more in a paper: in (A7) the error is C_{k,N}η+Ck³/N; in C5 one needs 2a_1 < d−s, which holds for small l_0; in P5 the tails of the heights are controlled by the definition of the optimal plane, and the measures are close to a flat one at each fixed scale. The integrator took no part in either proof. He is the author of `blind_reconstruction_Z.md`.

**Added on 30 December 2026, 07:26 PT.** Both paper auditors found, independently of each other, a gap in the second proof, Part C, C5, step (2): near the diagonal the kernel of the frozen weight w_i is not bounded by the weight w^. The lemma in C5 is false for a_1 > 1/2. Repair: the measures m_i are averaged over small dilations and rotations; see `paper/riesz-max-principle-integers`, version 1.1, Section 4.5. (C6), Theorem G and Theorem M are unchanged. Theorem T (Part A) and the first proof (`constructor_A.md`) are not affected. So "no gap" above is wrong for this step. `blind_reconstruction_2.md` is not changed. (31 December 2026: `reading_integrator.md` called C5 correct; it has a note on this now.)

## Known and new

Known: 0 < s < 1 (Eiderman, Nazarov), s = 1 (`targets/riesz-reflectionless-additions`), n < s < n+η (`targets/riesz-random-zoom`), s = d−1. The blow-up scheme is due to Eiderman and Nazarov; reflectionless measures to Jaye and Nazarov. The first proof uses a theorem of Jaye, Nazarov and Tolsa (Adv. Math. 339 (2018)) and one of Edelen, Naber and Valtorta (Math. Z. 310 (2025)). New as far as we can tell: both theorems. V. Eiderman (abstract of a talk, 7 December 2026) calls the maximum principle an open problem in the general case; two searches of 29 December 2026 found nothing for integers 2 ≤ n ≤ d−2.

## What stays open (N047, 1 ≤ s < d−1)

- Integers that do not satisfy the condition in 1: s = 6 for d = 12; 5 ≤ s ≤ d−5 for 13 ≤ d ≤ 15; 4 ≤ s ≤ d−4 for d ≥ 16.
- Non-integer s with 4/3+η_d ≤ s ≤ d−1−η(d) that are not close from above to an integer satisfying the condition.

For d ≤ 11 all integer orders 1 ≤ s ≤ d−1 are settled. The problem stays partial.

## Recorded

30 December 2026, 05:10 PT. Published in commit 6c9f31e88 (05:06 PT). Entered: `problems.yaml` (N047, N052), `catalog/openness/B_riesz.md` (P118-Q1, P092-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N047 and N052 stay **partial**, literature status unchanged; no count changed.

30 December 2026, 06:15 PT. The final package (paper `riesz-max-principle-integers`, this file, sheet N047) was published in commit 502ef3c31 (05:55 PT). Entered: `papers` of N047 and N052 and `target` of N047 in `problems.yaml`, `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`.

30 December 2026, 07:26 PT. The paper `riesz-max-principle-integers` is final (version 1.1, commit 4b9a5a884, 07:23 PT). Entered: `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and the note on step (2) of C5 above. The sheet N052 names the paper (restriction (4)). `problems.yaml` does not change.
