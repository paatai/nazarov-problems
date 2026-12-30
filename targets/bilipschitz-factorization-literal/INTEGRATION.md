Curated by Paata Ivanisvili

# INTEGRATION of N082 (printed question: yes), 29 December 2026, 21:05 PT

Base: branch `cursor/nazarov-48h-hunt-3ca5` at 6803ee8d2. All files below are in `EX/integration/n082/` with the paths of the repository. Nothing was changed in the repository itself.

## (a) `problems.yaml`
The complete new entry N082 is the file `targets/bilipschitz-factorization-literal/n082_yaml_entry.yaml` (parsed with PyYAML; same fields as before). Changed fields: `our_status`, `papers`, `target`, `progress: full`, `result: solved`, `short_title`, `keywords`, `recorded`, `recorded_commit`. For `recorded` I took the time of commit 45ed658a9; please correct it if another moment counts. `status_refs` is unchanged. `literature_status` stays STILL OPEN, because the literature has no answer.

`short_title`: Quasiconformal factorization F = φ·(U∘h) of Nazarov, Polterovich and Sodin: the map h can be chosen C¹ with ‖Dh − I‖ ≤ C‖q‖

## (b) Line for the block P034-Q2 of `catalog/openness/C2_nodal.md`
- 2026-12-29 (20:35 PT): **own result (status of the literature unchanged; label of N082: solved).** The question as it is printed in NPS, Section 7.1, has the answer yes: for real q with ‖q‖ ≤ ε₀ every solution F ≢ 0 is F = φ·(U∘h) with U harmonic, h a C¹ diffeomorphism of 𝔻, ‖Dh − I‖ ≤ C‖q‖, and a positive function φ, |φ − 1| ≤ C‖q‖; ε₀ and C are absolute. The "Statement" of this block asks in addition that φ solves the same equation; this condition is not in the source. That version stays open for φ chosen after F: constants below 1 + c‖q‖log(1/‖q‖) are excluded, and for φ given before F every constant and each one-sided bound is excluded. Two hostile audits VALID, blind reconstruction (level 1) PROVED with a third, shorter proof. `targets/bilipschitz-factorization-literal/AUDIT.md`, `targets/bilipschitz-factorization-3/`; paper `paper/bilipschitz-factorization-perturbative` (draft).

## (c) Older papers and sheets that call the question open
1. **`paper/bilipschitz-factorization` (final, v2.2).** The last sentence of the abstract is no longer true for the printed question. A ready version 2.3 is in the output folder (20 pages, `main.tex` md5 894436388e6dd372417ca9f112f69108; abstract 1873 characters). Five sentences and one reference changed, no theorem, proof or number. Its problem (Lip) has the answer yes by the new theorem; (BL) and (C¹) of that paper, where φ is a solution, stay open. Old and new text: `paper/bilipschitz-factorization/changes_v2.3.txt`. For `REVISIONS.md` and `STATUS.md`: "Version 2.3 (29 December 2026): the question as it is printed in NPS has been answered since, positively (`paper/bilipschitz-factorization-perturbative`, Theorem 1.1); dated notes in the abstract, in Section 1 and in Section 9. The new sentences were not read by the paper auditors; the paper stays FINAL."
2. **`paper/local-asymmetry-sharp` (final, v1.3).** Section 1.7, paragraph "Bi-Lipschitz factorization", says "As far as we know, it is open". A ready version 1.4 with one dated note and reference [Iv4] is in the output folder (22 pages, `main.tex` md5 42b3868ef16d9de496b249ecd6c30f26). For `REVISIONS.md` and `STATUS.md`: "Version 1.4 (29 December 2026): dated note in Section 1.7: the question of a bi-Lipschitz factorization has the answer yes. No theorem, proof or number changed."
3. **Sheet N081** (not changed by me): "The existence of a bi-Lipschitz factorization (problem N082) and the analogue in higher dimensions …" → "The existence of a bi-Lipschitz factorization (problem N082; answered positively on 29 December 2026) and the analogue in higher dimensions …".
4. Generated files (`README.md`, `REPORT.md`, `OPEN_STATUS.md`): the row of N082; the label of `targets/nodal-bilipschitz/` in `REPORT.md` uses the old short title.

## (d) Files changed or created
- `problems/N082-…/problem.tex`, `problem.pdf`: 12 pages, md5 af39a488dcddc20320eff807f64884d1; based on the coordinator's version a6530c44. Changes: stronger form of Theorem P after the theorem; outline of the third proof; wording of the checks; (A9) in the stronger form is now proved in the paper; reference to the paper.
- `paper/bilipschitz-factorization-perturbative/`: `main.tex` (md5 692be9ccacfb47deea024ff8b0448ee1), `main.pdf` (22 pages), `STATUS.md`, `code/check_identities.py`. New.
- `paper/bilipschitz-factorization/`: `main.tex`, `main.pdf`, `changes_v2.3.txt`; `paper/local-asymmetry-sharp/`: `main.tex`, `main.pdf`. New versions, see (c).
- `targets/bilipschitz-factorization-literal/`: `AUDIT.md` (replaces the short first version), `INTEGRATION.md`, `n082_yaml_entry.yaml`.
- `work/` contains working files; do not copy it.

## (e) Not done, and open points
- The paper has had no paper audit. Its merged proofs were read by the integrator only; `STATUS.md` of the paper lists the points to attack. The integrator was also the hostile auditor of constructor B.
- The K-quasiconformal form of the result on large potentials (Theorem 4.5) has had no second reader.
- `variants.md` and `../bilipschitz-factorization-3/version_solution.md` contain further statements without outside check; they are not used.
- The journal version of NPS was not available; the quotation follows the arXiv versions 1 and 2.
