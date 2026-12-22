Curated by Paata Ivanisvili

# Status — paper/sqg-gradient-growth, version 3

Status: merged; final after the blind reconstruction of part 4

- Merged 10:13 PT, 22 December 2026, with all fixes of both paper audits. **Still missing: the blind reconstruction of `targets/sqg-gradient-growth-4`.** Until it is finished, the lower bound in Theorem 1 and Theorem 2 do not count as verified.
- Title: Lower bounds for gradient growth in the critical surface quasi-geostrophic equation. 23 pages.
- `main.tex` md5 `21b2a50e3eb51f19a6d9735418e26d26`, `main.pdf` md5 `913e05b07e6c5e14881181fa4d9922cf` (the PDF changes with every build).
- Problem N165, which stays partial. Target: `targets/sqg-gradient-growth-4`.
- Replaces version 2 (`main_v2.tex` md5 077bc4faf5dbc00844b0e69fe63b63f2, `main_v2.pdf` md5 45e154a8dbbdcb0b66e6dd28ef914bf9, 11 pages, record in `STATUS_v2.md`), which is the last version with all checks. **`main_v2.pdf` has to stay in this folder also later:** Remark 1.1 quotes three results whose proofs are only there.

## Paper audits (both of draft 2, `main.tex` md5 9fbc012852d9a26f7630fbd94134977d, 22 pages)
- `AUDIT_paper_3_1.md` (md5 e25dbfd1abc726b25a1cd2e337fd2be4): ACCEPT WITH FIXES, 0 fatal, 0 major, 9 minor. `code_audit_v3_1/fixes.diff` md5 715e0f6245ef9c6dc3476fbfafb1a305.
- `AUDIT_paper_3_2.md` (md5 bf8c2618b12836a5241318c06574b3a7): ACCEPT WITH FIXES, 0 fatal, 0 major, 10 minor. `code_audit_v3_2/fixes.diff` md5 60ab3ecd66e37f165b2c1ac42d10db36.

Both auditors derived every statement and every proof again and found them correct and complete. The merger is the author of audit 3_2.
**Applied:** all 19 fixes, and one wording that the hostile audit of the target asks for. The answer to every finding is in `REVISIONS.md`, section "Version 3, merged".
**Deviations from the audits:** three, all in wording (one sentence of a replacement text was wrong and is corrected; one is more precise; one point is applied to a further sentence); see `REVISIONS.md`.
One point was seen by audit 3_1 only (M3: O is a hyperbolic point only up to an error of size b). Audit 3_2 had overlooked it. The proofs use only the estimates (4.8)–(4.12), so nothing else changes.

## Results, and what covers them
| in the paper | content | checks |
|---|---|---|
| Theorem 1 | c_α M^α ≤ G(M) ≤ Ce^{CM} for every α < 2/3, on 𝕋² and ℝ² | lower bound: hostile audit VALID, both paper audits; **blind reconstruction running**. Upper bounds: known (Miao–Xue), as in version 2 |
| Theorem 2 | torus, viscosity κ: gradient ≥ cκ^{−2/3+10ε} before the time log(1/κ) | hostile audit VALID, both paper audits; **blind reconstruction running** |
| Theorem 3 | sup_t‖∇θ(t)‖_∞ ≤ G_ℝ(M)‖∇θ₀‖_∞ for periodic data of mean zero; G_𝕋(M) ≤ G_ℝ(2M) | Theorem 2 of version 2 (final); proof unchanged |
| Remark 1.1 | three facts from version 2, quoted | version 2 (final) |

A proof of a weaker result (every exponent below 3/5) by another method is in `targets/sqg-gradient-growth-3/blind_reconstruction_A.md`. It is not used here. At the time of the merge that folder contained no separate report on this proof.

## Sources
| file | md5 |
|---|---|
| `targets/sqg-gradient-growth-4/proof_A.tex` | 24a8c78163f9b2cc7f594879b2e3d167 |
| `targets/sqg-gradient-growth-4/constructor_A.md` | ec5f9fdb1d0544f0ae35fce822c92f82 |
| `targets/sqg-gradient-growth-4/audit_hostile_A.md` | 2a8d37dbfb6856014bf7f30ca4d5d5cb |
| `main_v2.tex` | 077bc4faf5dbc00844b0e69fe63b63f2 |

## Literature
References that are new against version 2, data compared with Crossref on 22 December 2026: Constantin–Majda–Tabak 1994, Denisov 2009, Dritschel 1988, Holm–Marsden–Ratiu–Weinstein 1985, Killworth–McIntyre 1985, McIntyre–Shepherd 1987, Wang–Zuo 2023; Jeong–Yao–Zhou 2025 is a preprint. Opened: Killworth–McIntyre (formula (5.15), p. 478, is the density p), McIntyre–Shepherd ((7.11) is −p), Denisov, Jeong–Yao–Zhou, Wang–Zuo, He–Kiselev, Kiselev–Nazarov. Of Dritschel only the abstract, of Holm et al. only the data. No lower bound for G was found in the literature.

## Build
pdfTeX, three runs in /tmp of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. No proof uses a computation; the scripts in `code_v3/`, `code_audit_v3_1/` and `code_audit_v3_2/` are checks. No git command that writes was run.
