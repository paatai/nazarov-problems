Curated by Paata Ivanisvili

# AUDIT — target `hadamard-log-power` (older form of the question of N080 = P090-Q2; 22 December 2026, PT)

Series with Hadamard gaps: the power 2 of the logarithm in place of Nazarov's power 10, for every measurable set. Main target of the same problem: `targets/rademacher-exponent-2/` (random signs).

## Verdict (22 December 2026, 04:36 PT): VERIFIED

Hostile audit A (VALID, no required fix) and blind reconstruction B (level 2, all four claims VALID with complete proofs). The status of N080 does not change: it was already solved here (`targets/rademacher-exponent-2/AUDIT.md`). This result answers the older form of its question.

**Statement on record.** Λ₀ ⊂ ℤ has Hadamard gaps with ratio q > 1 if n_{k+1} ≥ q n_k for consecutive positive elements of Λ₀ and of −Λ₀. For every q > 1 there is C(q) such that for every f ∈ L²(𝕋) with spectrum in Λ₀ and every measurable E ⊂ 𝕋 with |E| > 0
 ∫_𝕋|f|² ≤ exp(C(q) log²(2/|E|)) ∫_E|f|².
If ‖f‖ = 1, then ∫_𝕋|log|f||^p ≤ (C(q)p)^{2p} for all p ≥ 1. For Λ₀ = {2^k : k ≥ 1} the power 2 cannot be lowered, even for arcs E.
*Tool, also on record:* for every such E there is a subspace V of X = {f : spec f ⊂ Λ₀} with dim V ≤ D(q) log(2/|E|) and ∫_E|g|² ≥ ½|E|‖g‖² for all g ∈ X orthogonal to V.

Do not write: "optimal for every Hadamard spectrum" (it is proved for {2^k}; for n_k = 2^{2^k} the same example gives only about L log L, L = log(2/|E|)), "Nazarov's conjecture" (the note of 1995 asks no question about the optimal power), "sharp constant".

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 46aeea75c3501a9bcf996d0790289623 as audited; now e2384c2c07470606956502c846e2b27c with the section "After the checks" | pointer to the paper, draft 1 (`main.tex` md5 0f90649b8bc54e2039f6afd7bd7e6bff), Theorem 3, Section 7, Theorem 4 |
| `audit_hostile_A.md` | f0f828fcd9bb981be9ab42e71f088a41 | hostile audit A, 00:05 PT |
| `blind_statements_A.md` | e957bb6b38ae3db35defc13e7e0abd36 | the claims given to the readers |
| `blind_reconstruction_A.md` | 8df3136a429268a361f8f81dd555f4d8 | level 1, 00:37 PT |
| `blind_hints.md` | 60279beba07c4acf8a1ebb17ebd2e5da | hints for level 2: three lemmas, one step, one-line ideas, no proofs; 01:08 PT |
| `blind_reconstruction_B.md` | 9487671ab45a3cae1469902fd9c3e3fd | level 1 from 01:02 PT, level 2 from 03:02 PT, final 04:02 PT |
| `code_blind_B/` | — | numerical evidence only |
| `second_check_proposition_B.md` | be0ebb05fddfc43effb6de0c6db3b72e | second check of a by-product for N133 (recorded there) |

## Checks

| Statement | Hostile audit A | Blind A (level 1) | Blind B (level 2) |
|---|---|---|---|
| Inequality with the power 2, every measurable E | VALID | not reconstructed; proved if E contains arcs of length ≥ \|E\|^A that carry half of its measure; no gap found | **VALID** (Sections 8, 9) |
| Moments (C(q)p)^{2p} | VALID | equivalent to the inequality up to constants | **VALID** (Section 4) |
| No power below 2 for {2^k}, already for arcs | VALID | VALID, own proof | **VALID**, own proof (Section 5) |
| dim V ≤ D(q) log(2/\|E\|) | VALID | proved for the same sets as in the first line | **VALID** (Section 9) |

*Also:* paper audit 1 of the paper recomputed every estimate of Section 7 of draft 1 and found no gap (`paper/rademacher-fourier-exponent-two/AUDIT_paper_1.md`, Section 5).

*What the two proofs share.* Both use one non-elementary external result, Nazarov's Turán-type lemma (1993). Blind B had the hints, so the order of the argument (few bad directions, relations between a part of the shifts, 2n+1 frequencies, enlargement of the set by a fixed factor) is the same. The proofs of the steps are different:
- bad directions: a drift operator and a count of the directions in which a subgaussian map is large, in place of sup-norm estimates and Young's inequality for the frequencies near the ends of the blocks;
- relations: a random set of indices in place of the count of the possible sets;
- local approximation: divided differences in the frequency variable in place of repeated integration.

*A second proof of the last part.* Proposition 2 of `second_check_proposition_B.md` shows without the approximate spectrum that the bound for dim V implies the inequality with the power 2 (checked there by a second reader).

*Third reading (recorder, 22 December, 04:22–04:36 PT).* The recorder wrote paper audit 1 and merged the paper, so this reading is independent only for blind B. Blind B, Sections 4, 5, 8 and 9: read line by line, all inequalities and constants recomputed (the net and the Gibbs inequality in Lemma 9.1; the levels at which a block contributes in Lemma 9.2(c); the choice of b, B, θ; the choice of o after g; the good nodes and the integration over t in Lemma C; |S| against dim V_F in Lemma B; the case δ_* ≥ ¼, the covering and the multiplicity 2 in the step; the number of steps). **No error.** Section 7 of the paper was derived again completely for version 2.0: **no error.**

## Fixes

None required. Optional suggestions of audit A (Section 9): items 1 and 2 are in the paper (credit to Zygmund and dependence of the constant of 1995 on the spectrum; the explanation in Step 3 of Section 7). Not used: sharpness of the moments for {2^k}, a necessary condition on the spectrum. Item 5 is on the sheet N133.

## Known and new

- *Known:* F. Nazarov, *Summability of large powers of logarithm of classic lacunary series and its simplest consequences*, unpublished preprint, 1995 (read in the source for this record): the power 10 with a constant that depends on the spectrum; the integrability of all powers of log|f|, which had been conjectured; the remark "The power 10 isn't, of course, the best possible one, but it cannot be replaced by any number less than 2 even for arcs E", without proof. Qualitative form: Zygmund. The scheme of small shifts: Nazarov 1993.
- *New as far as we can tell:* the power 2, the bound (C(q)p)^{2p}, the bound D(q) log(2/|E|) for the bad directions. Searches: audit A, Section 6; blind B, Section 10; the recorder on 22 December, 04:30 PT (arXiv, 8 queries; Hexagon, 5; titles, sources and questions of World Research State): no result on this question.

## What stays open

- For which other spectra the power 2 is possible. It is enough that the bad directions number O(log(2/|E|)).
- The growth of C(q) as q → 1; audit A notes D(q) ≥ c/log q.
- The questions of `targets/rademacher-exponent-2/AUDIT.md` are not touched.

## Recorded

- Sheet `problems/N080-*/problem.tex`: head, previous results, new part "Series with Hadamard gaps", open questions, records.
- Paper `paper/rademacher-fourier-exponent-two`, version 2.0 (13 pages, `main.tex` md5 3d6b3b6231cb8d410e2903d074cb1106): Theorem 3 and Section 7.
- Sentences that quoted the power 10 as the best known: sheets N128 and N133, `paper/zygmund-exponent` (version 1.4), `paper/log-integrability-spectra` (version 1.2), `catalog/openness/E1_uncertainty.md` (P004-Q4, P005-Q4), `catalog/openness/C1_random_zeros.md` (P090-Q2), `targets/rademacher-exponent-2/AUDIT.md`.
- Entry for `problems.yaml` prepared for the coordinator.
