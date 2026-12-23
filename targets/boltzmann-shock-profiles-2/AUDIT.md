Curated by Paata Ivanisvili

# AUDIT — target `boltzmann-shock-profiles-2` (N183, second proof and Gaussian tails; 22 December 2026, PT)

The record of N183 is in `../boltzmann-shock-profiles/AUDIT.md`; it covers this folder. Short form:

| file | md5 |
|---|---|
| `constructor_A.md`, audited version (06:43 PT) | 6b3b9005842b86e9eec846691e6308a6 |
| `constructor_A.md`, with the section "Errata after the audit" (07:39 PT) | 4a82449eecad89f3768375c382912ed0 |
| `audit_hostile_A.md` | 53251ff1807eb81f8f2ae6fcd9750612 |
| `blind_statements_A.md` | 71662f47c9f2f824bc5416cbae4ce222 |
| `blind_reconstruction_A.md`, version of 07:27 PT, read for the record; in git | 59725f2497044f6985321e2e1d49df3d |
| `blind_reconstruction_A.md`, final version of 07:31 PT (new: 6.1(b), Section 7) | 42d3f073b0d4ba517e970cd54aaa75c3 |

| Check | Time (PT) | Verdict |
|---|---|---|
| hostile audit A | 06:59–07:09 | Theorems 5–7, Lemma S VALID; F1 (one sentence in Remark 10.2), W1, W2 (wording) |
| blind reconstruction A, level 1 | 06:59–07:27 | Theorems 6, 7 and Proposition A PROVED; (d), (g), the lower bound of ν(f) for a.e. x and (e) for every solution as in Theorem 5(a)–(c); all of (d)–(j) if in addition ρ ∈ L²_loc(ℝ) |
| reading of the blind proof by the recorder, for the statements on every solution (`code_record/`: numerical tests of three steps, evidence only) | 07:31–07:49 | no gap |
| reading of the new step 6.1(b) of the final version (boundedness of ρ for every solution, without ρ ∈ L²_loc) by the recorder | 09:33–09:40 | complete and correct |

The existence proof of this folder (Theorem 5, lattice) has no blind reconstruction of its own; it was read completely in the hostile audit and in both audits of draft 1 of `paper/boltzmann-shock-profiles`. The existence theorem itself has three other complete proofs (`../boltzmann-shock-profiles/constructor_A2.md`, two audits; `../boltzmann-shock-profiles/blind_reconstruction_A3.md`, Section 12.2; `../boltzmann-shock-profiles/blind_reconstruction_B2.md`).

`optional_lower_bound_and_entropy.tex` has not been audited and is not recorded.

*Correction, 09:46 PT:* until now the table of files listed the md5 of the final version of `blind_reconstruction_A.md` for the version of 07:27 PT. See "Correction" in `../boltzmann-shock-profiles/AUDIT.md`.

*Added, 10:16 PT:* the statement on every profile (Theorem 5 of `paper/boltzmann-shock-profiles`, Theorem 2 of the sheet N183; not Theorem 5 of `constructor_A.md`, which is the existence theorem) has one proof and three complete line-by-line readings (the reading of the recorder in the table above, `AUDIT_paper_1_v3.md` and `AUDIT_paper_2_v3.md` of the paper; the recorder and paper auditor 1 are the same reader), but no hostile audit and no blind reconstruction.

*Added, 22 December 2026, 17:21 PT:* the paragraph "Added, 10:16 PT" is outdated: the statement on every profile has passed a hostile audit and two independent blind reconstructions, see "Statement F" in `../boltzmann-shock-profiles/AUDIT.md`. The removal of the hypothesis ρ ∈ L²_loc (6.1(b)) was not part of these checks. It has a second, independent proof now (`../boltzmann-shock-profiles/blind_reconstruction_F1.md`, Section 8).
