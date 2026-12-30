Curated by Paata Ivanisvili

# AUDIT — target `duality-coefficient-problem-9` (problems N141 and N142; 30 December 2026, PT)

**Subject.** FD-Q3 asks for a bound of L(K) by a function of d(K) alone, for symmetric convex bodies K in the Euclidean unit ball of ℝ^m. It is equivalent to the conjecture of N141, and a positive answer would settle N142 (target 8). For d(K) ≥ 1−ε the sheet had L(K) ≤ C(ln(em))^{Cε}. This target determines what the method behind this bound can give, and adds three facts of another kind. **FD-Q3 stays open**, also for d(K) ≥ 1−ε with one fixed small ε. Status of both problems: PARTIAL, unchanged.

## Verdict (03:24 PT, 30 December 2026): VERIFIED (hostile audit VALID, blind reconstruction PROVED at level 1)

| Claim | Hostile audit | Blind reconstruction | Paper |
|---|---|---|---|
| Theorem A: d(K) ≥ 1−ε ⇒ L(K) ≤ 5(ln(em))^{550ε} | VALID | PROVED, level 1; L(K) ≤ 120(ln(em))^{30ε}, ε ≤ 2^{−51} | Theorem 1(a), Corollary 2 |
| Theorem B: the correction game costs at least c(η)(ln m)^{η²/24} | VALID | PROVED, level 1, same exponent | Theorem 1(b) |
| Theorem C: log*(m)+C(c,δ) vectors | VALID | PROVED, level 1, with k ≤ log*(m)+1 | Theorem 4 |
| Proposition 5: most sign vectors are close to a multiple of K | VALID | PROVED, level 1 | Proposition 5 |
| Proposition 6: the noise can be made almost linear | VALID | not in the statements file | not used |
| Proposition 7: d(K₁∘K₂) ≥ d(K₁)d(K₂); tensor powers | VALID | PROVED, level 1 | Proposition 6 |

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 42115041ffc12b02d50d15c92ea325c5 | audited text (identical with n141_A9_audit_version.md) |
| `blind_statements_A.md` | 4ed79dd4cef01f35b30fc5bc67cf1fb7 | statements given to the blind reader |
| `audit_hostile_A.md` | 4dba41b4ed99be4ceb117f85e9fa4c3e | hostile audit, final 2:19 PT |
| `blind_reconstruction_A.md` | 05f5c40a11230990f69f07183cd1b5b5 | blind reconstruction, finished 02:50 PT |
| `note_auditor_theorem_C.md` | 4f4e0495b2b1bcdfe28e0f1227ff3b31 | short note: Theorem C gives no bound for L(K) at present (no claim) |
| `log_A.md` | f7c346667eaf768f2f7c47b75c3b9fb8 | log of the constructor |
| `../duality-coefficient-problem-8/second_reading_E_2.md` | c3c7e92040df48aa648db057ba73be24 | second reader of the two proofs of target 8: both VALID; joint form |

## Issues of the hostile audit

| Issue | Content | Carried out |
|---|---|---|
| 1 | "sharp for the method" needs an upper bound that is a strategy in the game | the proof of the blind reader is a strategy in the game; the paper states Theorem 1(a) for the game |
| 2 | two supplies from the same set | not needed; the blind proof of Theorem B is used |
| 3 | a constant in Theorem C | not needed; the blind proof is used |
| 4 | Proposition 7(b): the numbers must depend on d(K₀) only. Both paper audits added: the bodies are needed for infinitely many n only; with "for all n" the case n = 1 forces A ≥ ln(em₁), and the statement has no content | paper, Proposition 6(b) and the sentences after it; sheet, item (xxiii) |
| 5 | s_j = 1 if v_j = 0 | paper, Section 6, Step 5 |
| 7 (credit) | Spencer's balancing games | cited in the paper and on the sheet N141 |

## Third reading by the integrator

The integrator took no part in the checks. He derived every step of the blind texts 2.1–2.5 again (constants included) and found no error. The proofs in the paper follow them.
**New in the paper:** Theorem 3, for all real and complex Banach spaces. It joins the fine step of the blind reader (Lemma 2 of 2.5, extended to complex scalars by the convexity argument of the second reader's Lemma S) with the frame of Theorem E⁺ of target 8. The exponents are 33ε and 66ε (second reader: 170ε and 340ε). Theorem E⁺ itself was checked by two readers; the joined text was derived again in both paper audits (30 December 2026), no gap.

## Credits

The exponent Cε for d(K) ≥ 1−ε was found three times independently: blind reader and hostile auditor of target 8, constructor of this target. Theorem 1(b), Theorem 4 and Propositions 5, 6 of the paper are new as far as we can tell. Tools: potentials in the spirit of Bang; Mendelson and Vershynin 2003 (entropy and combinatorial dimension), Elton 1983, Talagrand 1992; the logarithmic bound of target 7.

All checks were made by automated readers.

## Recorded

30 December 2026. Published in commit 50bea60e9 (03:34 PT) and entered at 03:58 PT in `problems.yaml` (N141, N142), `catalog/openness/E1_uncertainty.md` (P014-Q3, P014-Q4), `catalog/recheck/LOG.md`, `PROGRESS.md` and `STATE.md`. 04:31 PT: the paper `coefficient-problem-corrections` is final (version 1.1, commit ed8edce63). N141 and N142 stay **partial**; no count changed. In part (b) of `INTEGRATION.md` the words "before, the exponent had to be greater than 2" are not right: γ = C√ε was known (Theorem 8(a) of `paper/coefficient-problem-banach`).
