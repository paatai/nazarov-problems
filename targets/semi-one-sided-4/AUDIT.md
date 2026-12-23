Curated by Paata Ivanisvili

# AUDIT — target `semi-one-sided-4` (N134, fourth pass; 22 December 2026, PT)

**Subject.** Nazarov's question whether the factor log(ab) in his semi-one-sided uniqueness theorem (Theorem 2.4 of the 1993 paper) can be removed, and the "missing lemma" to which it was reduced: is |ĥ(N)| ≤ Cⁿρ^ϑ if h ∈ H², ‖h‖ ≤ 1, ∫_F|h|² ≤ ρ² and h has at most n nonzero coefficients below N (the head)? For the question it is enough to know this for |F| ≥ ν with one fixed ν < 1. Earlier passes: `targets/semi-one-sided/AUDIT.md`, `targets/semi-one-sided-2/AUDIT.md`.

## Verdict (22 December 2026, 05:27 PT): VERIFIED — N134 stays PARTIAL
Let θ > 1 and R(θ) = min{r ≥ 1 : (θ−1)θ^{r−1} > 1}.
1. **The lemma holds for every lacunary head when |F| is close to 1.** If the distances of the head from N satisfy k_{i+1} ≥ θk_i, then |ĥ(N)| ≤ √2ρ^{ν−R(θ)(1−ν)}, with no dependence on n. For ⌊(3/2)^j⌋, the example that was listed as open, this gives |F| > 4/5.
2. **A new case of the question.** No logarithm is needed when the large values of f̂ on ℝ₋ lie, up to a small L² error, in a window [−Λ,0) and in any number of intervals of length at most c/a whose distances from 0 satisfy t_{i+1} ≥ θ(t_i+ℓ_i). Before, the number of scales had to be bounded.
3. **On the circle.** If f ∈ L²(𝕋) has its negative spectrum in −Q, Q lacunary with ratio θ, and vanishes on a set of measure > R(θ)/(R(θ)+1), then f = 0.

*Not claimed:* the lemma for heads with several terms in each of many scales, so the question in general; anything uniform for ½ ≤ |F| ≤ R/(R+1).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 9f295a7d9064bc86d0a50e74396211c4 (audited); 8aee92242223fcca4c53184d86100516 (now) | Theorems 1, 2, 4, Corollaries 3, 5, Proposition 6. Since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 304b317f9610950fae2b93fc16a0dae4 | hostile audit; Section 5 contains an addition (Theorem U) |
| `blind_statements_A.md` | 2b1da9137eeef7032f126d6743072f3b | T1–T4 |
| `blind_reconstruction_A.md` | 1078f382baa6b68a36eab4acfc541f9d | blind reconstruction, level 1; final, 05:40 PT. The record was made with the version of 05:25 PT (md5 97e10d2fa336825c7498b646cfe3ba64); after that Section 8 was rewritten (statement T4⁺) |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical and exact tests; no proof depends on them.

## Checks
- **Hostile audit A** (04:39–05:11 PT). Every claim VALID, every step derived again, including the reduction lemma of the paper (Lemmas 2.2 and 2.6 there). Fixes F1–F4: credits, one sentence of the proposed sheet text, bibliographic data. Tests: 468 extremal problems solved directly, 3481 random spectral sets in rational arithmetic, no violation.
- **Blind reconstruction A** (level 1; statements read at 04:40 PT, proofs complete before 05:05 PT, final 05:25 PT). T1–T4 VALID with own complete proofs, no correction of a statement. The proof of T1 is different: the bound is a quotient of two Gram determinants, the upper one estimated by degrees and the lower one by norms, and the quotient telescopes. It also shows that the separation condition for i = r is not needed and gives better constants in T3.
- **Third reading** (by the recorder, who is also the hostile auditor; after the verdict of the audit was saved). The blind reconstruction was read line by line: Lemmas 1–4, T1–T4, the truncation to finitely many intervals and the choice of θ′: correct (read at 05:12 PT, and again in the final version at 05:27 PT).

| claim | hostile audit | blind reconstruction | on the sheet, item (8) |
|---|---|---|---|
| Theorems 1, 2 (= T1) | VALID | VALID | in the proof |
| Corollary 3 (= T2) | VALID | VALID | (a), complete proof |
| Theorem 4 (= T3) | VALID | VALID | (b), with the constants of the blind reconstruction |
| Corollary 5 (= T4) | VALID | VALID | (c), complete proof |
| Proposition 6 (one step for a block of head terms) | VALID | – | no |

## Fixes
| Fix | Content | Status |
|---|---|---|
| F1 | credits for Corollary 5: Douglas–Shapiro–Shields 1970, Jöricke 1983, Anderson–Clunie 1984, Havin–Jöricke 1994, Abakumov 1995, Aleksandrov 1996–1997 | errata E1; on the sheet: Douglas–Shapiro–Shields, Jöricke, Anderson–Clunie |
| F2 | the rotation argument in item (7) is older than Kozma–Olevskii 2013 | sheet: "Previous results" and credit of (7) corrected. **The paper (version 3) still has the old credit**, line 252 of `main.tex`. *Later:* corrected in version 4 (Section 1.5 names Douglas–Shapiro–Shields, H. S. Shapiro and Jöricke) |
| F3 | exact lacunarity condition for the intervals | errata E2, sheet |
| F4 | bibliographic data | errata E3 |

## Known and new
- *Known:* the dual extremal problem (prediction theory with missing observations); uniqueness for negative spectra −Q on all sets of positive measure if q_{j+1} is a multiple of q_j (Jöricke 1983), and for functions that vanish on an interval if Q has density zero (Anderson–Clunie 1984); no pseudocontinuation of lacunary series across the whole circle (Douglas–Shapiro–Shields 1970).
- *New as far as we can tell:* the bound for lacunary heads, the new case of the question, and 3. for lacunary Q that are not divisibility chains. The proofs are short and elementary. The step that was missing in the first pass: each correction of the dual function is confined to the gap between two head positions.

*Literature, both checks.* Auditor and blind reconstructor found Jöricke's paper independently. The reconstructor could not read A. B. Aleksandrov, *Gap series and pseudocontinuations. An arithmetic approach* (Algebra i Analiz 9 (1997), no. 1, 3–31), and asked that somebody look at it before the novelty of 3. is stated. The auditor has read it (introduction and all theorems): it treats equality a.e. on the whole circle or on an arc, not sets of positive measure, and leaves open even there whether every Hadamard lacunary set has the property. So the reservation is settled.

## Additions that are not part of the verified record
(i) Theorem U (`audit_hostile_A.md`, Section 5, with proof): in 3. every set of positive measure is enough. It was found by the auditor. *Confirmed after this record:* Section 8 of the blind reconstruction (T4⁺, 05:26–05:40 PT) states and proves the same theorem independently. It is Corollary H.1 of the final paper `paper/semi-one-sided`, which passed two paper audits, and the sheet N134 names it with the paper. It has no consequence for the question itself.
(ii) Blind reconstruction, Section 8 in the version of 05:25 PT, with a short proof by differences: every set of positive measure is enough if infinitely many integers M divide all but finitely many of the q_j (a slight extension of Jöricke's case). Read by the recorder: correct. It is contained in (i).

## What stays open
The question; the lemma for heads with several terms in each of many scales (far spectral sets with several short intervals per scale, or with intervals much longer than 1/a, at many scales); lacunary heads with small ratio for ½ ≤ |F| ≤ R/(R+1). The obstruction for blocks is described in Section 5 of `constructor_A.md` and in `SKETCH.md`.

## Record
Sheet N134: status line, "Previous results" (Kozma–Olevskii item), items (4) and (8), proof of (8), credits of (7) and (8), "Still open", references. Openness file `catalog/openness/E1_uncertainty.md` (P005-Q5), index entry, log and progress entries handed over. *Status:* partial, by the wording on the sheet: the problem asks for an absolute constant, or at least for an exponent o(ab log ab), for all f; the new case needs a condition on the spectral set.
*Outdated sentences in version 3 of the paper* (`paper/semi-one-sided/main.tex`; true when written, not changed): line 252 (credit of the rotation), end of line 865, line 956 ("For general sets F, even of measure close to 1, we do not know …"), line 965 (the example ⌊(3/2)^j⌋). The results of this pass are not in version 3; they are in version 4 (final since 22 December 2026, 06:28 PT).
