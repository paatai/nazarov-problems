Curated by Paata Ivanisvili

# AUDIT — target `abn-exponent-3` (problem N131; 30 December 2026, PT)

**Subject.** The Amrein–Berthier–Nazarov inequality with the best constant C(E,Σ). Open question of the sheet: is the best exponent κ* for all pairs of sets of finite measure equal to π? Known before: π ≤ κ* ≤ 8 log 2; exponent π if one set is an interval, or a union of two intervals of equal length, or a union of boundedly many intervals that are far apart (targets `abn-constant`, `abn-exponent-2`, `sidon-spectra-uniform`, `distributional-uncertainty-3`).

## Verdict (30 December 2026, 01:19 PT): VERIFIED (hostile audit and blind reconstruction passed). N131 stays partial

Text: `constructor_A.md`, md5 204960d71172b278ae9ba6470fc83860. T = |S||Σ′|; δ(S,Σ) = 1 − ‖P_SP_Σ‖², 1/C ≤ δ ≤ 2/C.

| Claim | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| Theorem 1: q short intervals (length ≤ ρ\|Σ′\|, any positions) can be removed at the cost of e^{εT} and of a small enlargement of S | VALID | PROVED, stronger: Σ′ need not be enlarged; other, shorter proof |
| Corollaries 2, 3: exponent π for EVERY measurable S if Σ is one interval, or two intervals of equal length, plus q short intervals | VALID | PROVED |
| Theorem 4: inequalities with weights that increase away from 0 on both sides pass from one interval to finite unions | VALID | PROVED, shorter proof (one operator) |
| Theorem 5: for boundedly many components the best exponent is attained by fixed shapes, and the bounds are uniform | VALID WITH FIXES (I2, I3; the statement does not change) | PROVED |
| Proposition 6: pointwise bound if S or Σ is an interval; max u_S ≤ \|S\|/2 | VALID | PROVED; if S is an interval, the constant depends only on S, \|Σ\|, ε |

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 204960d71172b278ae9ba6470fc83860 | the audited text |
| `blind_statements_A.md` | e4dec697e65ac73091f0c96242ee09f9 | statements given to the blind reader |
| `audit_hostile_A.md` | 72ec480a690de908eee15eebd196f6a6 | hostile audit; issues I1–I9 with complete fixes (00:51–01:18 PT) |
| `blind_reconstruction_A.md` | 81e0d8fd3e4d0be334f9a753488cf526 | blind reconstruction, level 1 (00:51–01:09 PT) |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | | programs, evidence only |

## Which proof is printed (paper `paper/abn-short-intervals`, versions 1.0 and 1.1, with the same numbers; notation there: E for S)

| Statement | Proof in the paper | Source |
|---|---|---|
| Theorem 1.2 (removal of short intervals) | difference operators f(x) − e(−c_jh)f(x+h), applied n times, with a random step h | blind reconstruction, Section 1. Shorter than the determinant proof of the constructor; E is any measurable set with \|E^♯\| ≤ 2\|E\|, Σ′ is not enlarged; ρ is explicit |
| Theorem 1.1 (Corollaries 2, 3) | Lemma 2.2 (reduction), Theorem 1.2, `abn-two-intervals` | both reports; same argument |
| Lemma 2.2 (reduction to finitely many intervals) | the proof on the sheet, written out | sheet N131 (`distributional-uncertainty-3`); derived again in the hostile audit, point D2 |
| Theorem 1.4 (weights) | one transfer operator, the adjoint of u ↦ u∘B | blind reconstruction, Lemmas A and B; the density argument for H² from the constructor, Lemma 3(b) |
| Remark 4.3 (all operators V_k) | residues | constructor, Lemma 3(a) |
| Theorem 1.5(a) | comparison u_E ≤ u_J∘B | both; with the addition I7 |
| Theorem 1.5(b) | Σ an interval: L²(−h,h)-valued subharmonic function; E an interval: Theorem 1.4 | constructor, Section 8 (shorter than the harmonic-measure proof of the blind reconstruction); the constant depends on \|Σ\| only: blind reconstruction, 4(e) |
| Lemma 6.1 (localization) | power of sin(παx)/(παx), clusters by the pigeonhole principle | constructor, Lemma 4, constants simplified by the integrator |
| Lemma 6.2 (continuity) | Taylor polynomials and Turán's lemma | constructor, Lemma 5, with I5 |
| Proposition 6.3, Theorem 1.3 (optimal shapes) | one compactness statement gives (a) and (b) | scheme of the blind reconstruction (Lemma F, 5.5), with Lemma 6.1 in place of its Lemma D and Lemma 6.2 in place of its Lemma E |

## Fixes of the hostile audit

| Issue | Where |
|---|---|
| I1 (infinite measure of an enlarged Σ) | void for Theorem 1.2 (Σ′ is not enlarged); one sentence in the proof of Lemma 6.1 |
| I2 (which ρ) | Proposition 6.3, Step 2: ρ_2 is the minimum over 1 ≤ q ≤ M; all parameters are fixed there |
| I3 (short components can merge) | void: in Step 3 every enlarged short component is one of the intervals R_j; Theorem 1.2 allows them to meet each other and Σ′ |
| I4 (cluster depends on t) | void: Proposition 6.3 works with sequences t_k; the groups are fixed before ε |
| I5 (\|Σ\| ≤ 1) | proof of Lemma 6.2 |
| I6 (E_* empty; ρ < 1; Σ may be enlarged) | proof of Theorem 1.1 |
| I7 (poles of B) | proof of Lemma 5.1(a) |
| I8 (credit) | Section 1.4 and Remark 4.3: Boole, Letac, Ryff, Nordgren, Rochberg, Courtney–Muhly–Schmidt; (2.2) cites `abn-two-intervals` and Abreu–Speckbacher |
| I9 ("nothing was known") | Section 1.4: "we found no earlier result" |

## Third reading by the integrator (who was the hostile auditor)

- The blind proofs that are printed (Theorem 1, Lemmas A and B) were checked line by line, with all constants: no error found. Of the other parts of the blind reconstruction, Corollaries 2, 3, 4(a), 4(e) and 5.5 were read and agree with the audit. Its Sections 4(b)–(d), 5.1–5.3 (harmonic measure, polynomial estimates, Lemmas D and E) are not used in the paper and were not checked line by line.
- New text without a second reader: the assembly in Section 6 of the paper (Lemma 6.1 with new constants, Proposition 6.3), Lemma 5.1(b), Corollary 5.2 (a short proof of the exponent π if one set is an interval; known with better constants), and the general remark after the proof of Theorem 1.1. The paper auditors should attack these first. *(Added on 31 December 2026: they did. Both auditors of `paper/abn-short-intervals`, final since 30 December 2026, derived all of this again: valid.)*
- Numerical test of the open inequality by an own program (`paper/abn-short-intervals/code/pw_test.py`; 200 random pairs for each of |E||Σ| = 4, 6, 8): log K(x)/2π − |Σ|u_E(x) is at most 0.78, not more than for an interval Σ (0.87). Evidence only.

## Known and new

Known: Nazarov's inequality and his form of Turán's lemma (1993); exponent π for one interval (Abreu–Speckbacher 2026, preprint) and for two intervals of equal length (`abn-two-intervals`); Boole's maps (1857); isometries of composition with inner functions. New as far as we can tell (short search, 30 December 2026): Theorems 1.1 to 1.5 of the paper; for Theorem 1.5 with Σ an interval the method is the classical one of Phragmén and Lindelöf.

## What is missing for κ* = π

1. The bound κ(E,Σ) ≤ π|E||Σ| for all pairs of finite unions of intervals, for example by the pointwise inequality of Proposition 6 for two general finite unions. It would give the exponent π for all Σ with boundedly many components and every measurable E (Corollary 1.7).
2. Uniformity in the number of components: constants C(N,ε) that do not depend on N.

All checks were made by automated readers.
