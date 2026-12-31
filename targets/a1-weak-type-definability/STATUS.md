Curated by Paata Ivanisvili

# STATUS — target `a1-weak-type-definability` (N027)

State of 20:38 PT, 30 December 2026. **Result:** for d = 1 and every ε > 0 the function Q ↦ C(Q) on (1,1+ε) is not definable in any o-minimal expansion of the real field. **Checks:** two hostile audits VALID (all fixes carried out); more gaps in the proof of the second number were found and closed by the constructors after them; the complete proof is now a paper, which passed two independent paper audits (small fixes, all carried out: `AUDIT.md`, N1 to N6); the blind reconstructions are finished at level 1 for the lower bound, the upper bound, the first number, the tools and the step to non-definability (all PROVED). For the second number the statements alone gave no decision; at level 2, with own programs and with a function of his own, found by an iteration that starts from the table of the constructors, it is PROVED (P(log₂(7/4)) ≤ 1.269143, double precision). Details: `AUDIT.md`.

## How to read this folder

**The complete proof is the paper:** Curated by Paata Ivanisvili, *The best constant in the weighted weak-type inequality has no formula*, `paper/a1-weak-type-definability/main.pdf`, version 1.0, 37 pp.; paper final, passed two independent paper audits; the two numbers are computer-assisted. Its folder also has the final programs, their logs and the table `h64.bin` (`paper/a1-weak-type-definability/certificates/`), and the reports of the two paper audits. The present folder has the working texts that came before it, the programs of the constructors, the reports of the first audits and of the blind reconstructions, and the data that the paper does not use. In the texts of the constructors (`MAIN_READY_v2.txt` and others) `paper/main.tex` is this paper and `paper/certificates/` is its folder; the numbers of its theorems and formulas are the same.

**Note of 30 December 2026 (corrections of the two paper audits).** The proof of the second number in `upper_certificate_E.md` and `VERIFY_S.md`, and the first programs for it, have formal gaps at the levels 10⁻¹⁷p and 5·10⁻¹¹; the programs in the folder of the paper close them, and the number 1.26915 stays. In Lemma 5.11 of the paper a hypothesis was missing for p = 0; the corresponding formula (4.2) in `constructor_S.md` is not affected. Details: `AUDIT.md`, N1 to N6.

1. `MAIN_READY_v2.txt`: which file proves what, with md5 sums. `blind_statements.md`: the statements alone.
2. Proofs: `constructor_E.md` (lower bound; first number; step to non-definability), `constructor_S.md` (upper bound; Section 9: sharp form), `upper_certificate_E.md` with `VERIFY_S.md` (second number; the final proof is Section 6 of the paper), `upper_certificate_P.md` (second certificate for it), `constructor_P.md` (the limit problem as it was found first; background). `LEMMA_exact_growth_S.md` is not used in the final chain. The texts quote `../a1-weak-type-exact/constructor_A.md` ([A]) and `../a1-weak-type-constant/constructor_F.md` ([F]).
3. Changes: `CHANGES_after_freeze.md`, `CHANGES_v2.md` (the fixes of the audits). Readings of the constructors among themselves: `review_*.md`.
4. Reports: `n027_def_U_audit_hostile.md`, `n027_def_L_audit_hostile.md` with their programs, `n027_def_L_blind_reconstruction.md`, `n027_def_U_blind_reconstruction.md`.

## Data and programs

The function of the blind reader (level 2), `Z14.bin` (14.5 MB), is packed in `data/`. His programs are in `blind_code_U/` (commands: `README.txt`), a repeated run is in `code_integrator/blind_level2/`.

The table `h64.bin` behind the second number is in `paper/a1-weak-type-definability/certificates/`. `REPRODUCE.md` expects it as `code_E/h64.bin`. Two more tables of the constructors, which the paper does not use, are packed without loss in `data/`: `gT128.bin` (12.9 MB, second certificate) and `h96.bin` (24.0 MB, a larger lattice). `python3 data.py unpack` writes them and `Z14.bin` and checks the sha256 sums; put them where `REPRODUCE.md` expects them: `code_P/gT128.bin`, `code_A/h96.bin`. All commands and running times of the working programs: `REPRODUCE.md`. The solvers that found the tables are no part of the proof.

The official programs for the two numbers are those in `paper/a1-weak-type-definability/certificates/` (they go back to the auditor's programs in `audit_code_L/`).

## Not proved here

A closed form of a single value C(Q); formulas that hold only for Q away from 1; an equation for C(Q) without B_Q; the terms of C(Q) behind the leading one for Q → ∞; d ≥ 2; a proof without computer that P is not constant.
