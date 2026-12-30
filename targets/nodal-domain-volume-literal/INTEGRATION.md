Curated by Paata Ivanisvili

# INTEGRATION of N093 (printed question), 29 December 2026, 21:28 PT

Base: branch `cursor/nazarov-48h-hunt-3ca5` at 6803ee8d2. All files are in `EX/integration/n093/` with the paths of the repository. Nothing was changed in the repository itself.

## (a) `problems.yaml`

Two complete entries N093, parsed with PyYAML, same fields as before:
- version "partial": `targets/nodal-domain-volume-literal/n093_yaml_entry_partial.yaml` (`result: partial`, `progress: partial`, `target: nodal-slit-plane` as before);
- version "disproved": `targets/nodal-domain-volume-literal/n093_yaml_entry_disproved.yaml` (`result: disproved`, `progress: full`, `target: nodal-domain-volume-literal`).

Changed fields in both: `our_status` (new first part; the old text (1), (2), ... follows unchanged), `papers` (new paper first), `short_title`, `keywords`, `status_refs` (Alexander: remark on the reflections; new: Muirhead–Vanneuville 2020, Muirhead–Severo 2024, Beliaev–Muirhead–Wigman 2021), `recorded` and `recorded_commit` (placeholder "SET AT COMMIT", please fill in). `literature_status` stays PARTIALLY SOLVED in both versions.

`short_title`, partial: Nodal domain of the origin: for general fields infinite volume with probability close to 1 and no universal tail bound; bounded in the plane cut along a ray (random plane wave); tail exponents for additive fields

`short_title`, disproved: Volume of the nodal domain of the origin: it can be infinite with probability close to 1, and no tail bound holds for all fields with (ρ1)–(ρ4), in every dimension m ≥ 2; the random plane wave stays open

With the version "disproved" use also `header_solved.tex` for the sheet (its first lines say what to replace).

## (b) Line for the block P100-Q1 of `catalog/openness/C2_nodal.md`

- 2026-12-29: status of the literature unchanged (PARTIALLY SOLVED); result of this project on the question as it is printed, hostile audit and blind reconstruction passed (sheet N093, Theorems C, D, E; `targets/nodal-domain-volume-literal/AUDIT.md`): for every $m\ge2$, $\varepsilon>0$ and $\omega(t)\to0$ there is a field with $(\rho1)$–$(\rho4)$, real-analytic paths and $\operatorname{spt}\rho=\mathbb R^m$ such that $\mathbb P\{\operatorname{vol}(G_0)=\infty\}\ge1-\varepsilon$ and $\mathbb P\{t<\operatorname{vol}(G_0)<\infty\}\ge\omega(t)$ for large $t$; for $m=2$ there are isotropic fields with $K\ge0$, $K\to0$, for which $\operatorname{vol}(G_0)$ is finite almost surely with an arbitrarily slow tail. Open: planar fields with $K\to0$ and a covariance that changes sign (random plane wave). Correction: the proof of Alexander's Theorem 3.4 needs the invariance of the law under the reflections in two orthogonal axes; the words "(plus symmetry)" in the evidence above are right.

## (c) Other places that quote Alexander's Theorem 3.4 without the reflections (not changed by me)

1. `paper/large-nodal-components-lower/main.tex`, Section 1: "If the covariance of a planar field is nonnegative and tends to $0$, all level lines are bounded by a theorem of Alexander \cite[Theorem~3.4]{Ale96}." Suggestion: insert "and if its law is invariant under the reflections in two orthogonal axes (this is used in the proof)" after "tends to $0$". No proof of that paper depends on it.
2. `catalog/recheck/LOG.md` (entry of 21 December, 22:51 PT), `sheet_update_analysis.md` (row N093) and `sweep2_C2.md`: "Theorem 3.4 needs no symmetry" follows the printed statement. I suggest a new dated line in `LOG.md` and no change of the old records.
3. `targets/nodal-domain-bounded/audit_hostile_A.md`, F5, says the same in passing; the results of that target do not use it.
4. The sheet N225 quotes the theorem for fields with the symmetries of the square; this is correct.

## (d) Files changed or created

| File | md5 | Remark |
|---|---|---|
| `problems/N093-is-the-nodal-domain-containing-the-origin-a-s-of/problem.tex` | 82603058c8a035b62509b29a5fc701f5 | base e4d92db79340558d20c8ff55ddb6eba2 |
| `problems/N093-is-the-nodal-domain-containing-the-origin-a-s-of/problem.pdf` | af77b21ab9c0032c7ad05758394b4f6a | 22 pages |
| `header_solved.tex` | c28e7f6b58497c2de24f3a5b37f1de5e | only for the version "disproved"; not a file of the repository |
| `paper/nodal-domains-infinite-volume/main.tex` | 04cfc7fefdf6b0af82b340e45736a625 | new, DRAFT, paper audit pending |
| `paper/nodal-domains-infinite-volume/main.pdf` | b885e297ccdd50727b19121c146ee3bd | 11 pages; also `STATUS.md`, `code/check_constants.py` |
| `paper/nodal-domains-bounded/main.tex` | 9a2af15d5f1b4d989304ac23441bd12c | version 1.1, base c6df25ab8d8cb91b9a7a5e55bbca34ff |
| `paper/nodal-domains-bounded/main.pdf` | eefbecce493358fa1867639e5568fe30 | 25 pages; also `REVISIONS.md`, `STATUS.md` |
| `targets/nodal-domain-volume-literal/` | | new: `AUDIT.md`, `INTEGRATION.md`, two yaml files, and unchanged copies of the constructor's text, the statements, the audit with its programs and the blind reconstruction |

`work/`, `SHEET_READY.txt`, `STARTED.txt` and `DONE.txt` are working files; do not copy them. Generated files that have to be built again: `README.md`, `REPORT.md`, `OPEN_STATUS.md`.

## (e) Not done, and open points

- The new paper has had no paper audit. Its `STATUS.md` lists seven points to attack. The first one is Lemma 5.1 (the two-scale percolation lemma), whose printed proof was read by its author and by the integrator only.
- The remark on Theorem 2.2 of Alexander (1996) has had one reader. It is in the paper (Proposition 1.4 and Section 8), on the sheet (end of Section 3.1) and behind the correction in `nodal-domains-bounded`. It should be read by a second person before anything is made public or sent to the author.
- The five changes in `paper/nodal-domains-bounded` were not read by a second person.
- The integrator is the hostile auditor of this target; there was no third independent reader.
- No new search for literature was made during the integration; the bibliographic data of the new references were checked.

## Decision (29 December 2026, 9:46 PM PT)

The version "partial" is used (panel: 1 to 2). `n093_yaml_entry_disproved.yaml` is not used. Version 1.1 of `paper/nodal-domains-bounded` waits for the paper auditors.
