Curated by Paata Ivanisvili

# Errata to constructor_A2.md (semi-one-sided-5)

Written by the recorder, Tuesday 22 December 2026, 11:50 PT, from `audit_hostile_A2.md`, Section 8. `constructor_A2.md` is frozen (md5 a0df0bdf77ca7076fa0b05fe0dec267e) and is not changed. Proposition 5 and Corollary 5.1 are not affected.

- **G1 (important). Inequality (Z′) is false.** For K = {k}, (Z′) says ∫|v|²dμ̄ ≤ (1+2M)². For K = {600}, M = 4 and an explicit measure with 588 atoms the left side is 90.0627960… and the right side is 81; for K = {300}, M = 3.7 and 294 atoms, 71.2352631… > 70.56 (`code_audit_A2/Zprime_is_false.py`, ball arithmetic; recomputed from the description of the measures in `code_record/third_reading_A2.py`). In both examples cost² < D², so Conjecture X is not affected.
  *Consequences.* Proposition 6 along rays is a correct implication, but its hypothesis is not satisfied. Withdrawn: "Conjecture X follows from an inequality (Z′) that is much weaker than (S)" as a way to the conjecture; "numerical evidence §6" for (Z′) in the ledger (the searches used at most 7 atoms); item (L2) in Section 7. According to the audit (its Proposition B, one reader) the hypothesis fails for every mass M > 0, and no bound ∫|v|²dμ̄ ≤ Λ̃(M,|K|)² holds for all measures; then the remark with Λ̃ in (L2) is empty as well.
  *What can be used instead:* only the measures with the largest cost. If for every M > 0 at least one maximizer satisfies max_𝕋|v| ≤ Λ(M,n), then Conjecture X holds for K (Proposition 6′ of the audit; read and confirmed by the recorder).
- **G2 (Section 8).** The bound of R. Zhang, arXiv:2607.10501, is Lemma A.4 of the version of 13 October 2026, not Lemma 3.3.
- **G3 (Section 5, item 4).** For the measure of item 1 the ratio is 1.1287, the number of item 2.
- **G4** concerns Proposition 4″ in `audit_hostile_A.md`, not this file.
