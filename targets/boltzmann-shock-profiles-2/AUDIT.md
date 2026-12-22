Curated by Paata Ivanisvili

# AUDIT — target `boltzmann-shock-profiles-2` (N183, second proof and Gaussian tails; 22 December 2026, PT)

The record of N183 is in `../boltzmann-shock-profiles/AUDIT.md`; it covers this folder. Short form:

| file | md5 |
|---|---|
| `constructor_A.md`, audited version (06:43 PT) | 6b3b9005842b86e9eec846691e6308a6 |
| `constructor_A.md`, with the section "Errata after the audit" (07:39 PT) | 4a82449eecad89f3768375c382912ed0 |
| `audit_hostile_A.md` | 53251ff1807eb81f8f2ae6fcd9750612 |
| `blind_statements_A.md` | 71662f47c9f2f824bc5416cbae4ce222 |
| `blind_reconstruction_A.md` (state 07:27 PT) | 42d3f073b0d4ba517e970cd54aaa75c3 |

| Check | Time (PT) | Verdict |
|---|---|---|
| hostile audit A | 06:59–07:09 | Theorems 5–7, Lemma S VALID; F1 (one sentence in Remark 10.2), W1, W2 (wording) |
| blind reconstruction A, level 1 | 06:59–07:27 | Theorems 6, 7 and Proposition A PROVED; (d), (g), the lower bound of ν(f) for a.e. x and (e) for every solution as in Theorem 5(a)–(c); all of (d)–(j) if in addition ρ ∈ L²_loc(ℝ) |
| reading of the blind proof by the recorder, for the statements on every solution (`code_record/`: numerical tests of three steps, evidence only) | 07:31–07:49 | no gap |

The existence proof of this folder (Theorem 5, lattice) has no blind reconstruction of its own; it was read completely in the hostile audit and in both audits of draft 1 of `paper/boltzmann-shock-profiles`. The existence theorem itself has three other complete proofs (`../boltzmann-shock-profiles/constructor_A2.md`, two audits; `../boltzmann-shock-profiles/blind_reconstruction_A3.md`, Section 12.2; `../boltzmann-shock-profiles/blind_reconstruction_B2.md`).

`optional_lower_bound_and_entropy.tex` has not been audited and is not recorded.
