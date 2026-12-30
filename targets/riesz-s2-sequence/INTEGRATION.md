Curated by Paata Ivanisvili

# INTEGRATION of N055 (theorem for 1 < s ≤ 3), 29 December 2026, 22:43 PT

Base: branch `cursor/nazarov-48h-hunt-3ca5`, commit 2a1b7ae2d. Everything is in `EX/integration/n055/` with the paths of the repository. Nothing was changed in the repository.

## (a) `problems.yaml`
`EX/integration/n055/yaml_changes.yaml`: complete new `our_status`, `short_title`, `keywords` for N055; `recorded` and `recorded_commit` are placeholders. Status stays partial, literature status stays STILL OPEN. N052, N047, N051: no field and no sentence changes. One word in a text that is still pending for the sheet N052 (N052-1 of the merger of `paper/reflectionless-all-dimensions`): replace "For $s>2$ see also" by "See also".

## (b) Line for the block P104-Q3 of `catalog/openness/B_riesz.md`
- 2026-12-29, 22:18 PT: status unchanged (STILL OPEN). **The case \(s=2\) for a sequence of radii, by this project** (hostile audit and blind reconstruction VALID; `targets/riesz-s2-sequence/AUDIT.md`; sheet N055): for \(1<s\le3\), every \(d>s\) and every nonzero nice reflectionless \(\mu\), \(\limsup_{R\to\infty}R^{-2s/3}\mu(B(0,R))=\infty\); for \(s=2\) this is the exponent \(\frac43>\frac s2\). So for a sequence of radii the bound \(R^{s/2+\varepsilon}\), \(\varepsilon=\varepsilon(s)>0\), holds for all \(s\in(1,d-1)\), integer or not. Question 10.4 asks for all large \(R\) and is not affected.

## (c) Files
| File | md5 | Remark |
|---|---|---|
| `problems/N055-growth-at-infinity-of-nonzero-reflectionless-mea/problem.tex` | eea929bdb0a75195e7cca71c09a976a9 | base 422d593b55a52099c006b0ac629d55c1; contains the pending corrections N055-1 to N055-3 |
| `problems/N055-growth-at-infinity-of-nonzero-reflectionless-mea/problem.pdf` | 7e9cc085d6acce9413f5d54bd88b9fa1 | 12 pages |
| `targets/riesz-s2-sequence/` | | new: constructor, statements, audit, blind reconstruction (unchanged copies), `code_audit_S2/`, `code_blind_S2/`, `AUDIT.md`, this file |

Not for the repository: `yaml_changes.yaml`, `PROPOSAL_paper.md`, `SHEET_READY.txt`, `STARTED.txt`, `DONE.txt`, `work/`. Generated files to be built again: `README.md`, `REPORT.md`, `OPEN_STATUS.md`.

## (d) Open points
- **Addition B** (all large R, every g < 2s/(s+3)): not on the sheet. After a positive second reading: `python3 work/addition_B.py problem.tex new.tex` (tested, 13 pages), `work/addition_B_yaml.yaml`, and the row in `AUDIT.md`.
- There is no paper yet. `PROPOSAL_paper.md` recommends a short paper of its own and has the exact notes for two older papers.
- The integrator is the blind reader of this target.
- No new literature search was made during the integration.

## (e) Addition B and the paper, 29 December 2026, 23:23 PT

The second reading of Addition B is positive (`second_reader_addition_B.md`: VALID, nothing to repair). So the first item of (d) is settled:
- `problems/N055-growth-at-infinity-of-nonzero-reflectionless-mea/problem.tex`: new theorem on all large radii in the subsection "The orders 1<s<=3", with an outline; new md5 12f42863f46e7d3a030227037b3088ea, base eea929bdb0a75195e7cca71c09a976a9, 13 pages.
- `problems.yaml`: `EX/integration/n055/final_B/yaml_changes_B.yaml` replaces `yaml_changes.yaml`.
- `AUDIT.md`: Addition B, the second reader, the paper.
- New paper `paper/reflectionless-growth-small-order` (draft when this was written; final since 30 December 2026, version 1.1, two independent paper audits). It contains both theorems.
- Dated notes for two older papers: `EX/integration/n055/final_B/DONE_B.txt`.

Second line for the block P104-Q3 of `catalog/openness/B_riesz.md`:
- 2026-12-29, 23:13 PT: status unchanged (STILL OPEN). **Larger exponents for all large radii, \(s=2\) and \(s=3\), by this project** (proof found in the blind reconstruction, second reader VALID; `targets/riesz-s2-sequence/AUDIT.md`, Addition B; sheet N055): for \(1<s\le3\), every \(d>s\) and every nonzero nice reflectionless \(\mu\), \(R^{-g}\mu(B(0,R))\to\infty\) as \(R\to\infty\) for every \(g<\frac{2s}{s+3}\); for \(s=2\) every \(g<\frac45\) (before: \(g<\frac15\)), for \(s=3\) every \(g<1\) (before: \(g<0.0105\)). Question 10.4 asks for an exponent above \(\frac s2\) and stays open for these \(s\).
