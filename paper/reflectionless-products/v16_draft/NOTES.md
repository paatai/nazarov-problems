# Paper v16 draft (writer v16), reflectionless-products (N060)

Curated by Paata Ivanisvili

Draft only. `paper/reflectionless-products/main.tex`, `main.pdf` and `STATUS.md` were not touched (v15 FINAL: main.tex
ce0d3c53e5850bbda567d054a64f8dc4, main.pdf 07da709cf5c6f7fc459b4a1d89f50ae3, still in place). No git write command was run.

## Files
- `v16_draft/main.tex` md5 `9bc0f95b12e9c4f7a1f115ad5dc756d8` (copied from v15 FINAL ce0d3c53…, then edited; the build needs only this file).
- `v16_draft/main.pdf` md5 `5044924b54ce3804b28c180ded3dbaa9`, **152 pages** (v15: 148).

## Build
Fresh `/tmp/refl_v16_build2_1797007913/`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode
-halt-on-error main.tex`: 0 errors, 0 warnings (the only "warning" in the log is the package name `infwarerr`), no undefined references, no `??` in
`pdftotext`, 0 overfull/underfull boxes. `pdfinfo` Author: "Curated by Paata Ivanisvili". Lines 1–75 (preamble, title, `\author{\NoCaseChange{Curated by
Paata Ivanisvili}}`, `pdfauthor`, abstract) are byte-identical to v15. Acknowledgment sentence occurs once; no URLs, no e-mail; bibliography unchanged (no
new reference; Potter's bounds are proved in two lines for nondecreasing N instead of citing a monograph).

## Sources
`constructor_R.md` (49e90af7…), `audit_hostile_R.md` (5b9ed2cd…; cosmetic fixes F1–F8 applied or moot), `blind_reconstruction_R.md` (5e7a39fa…),
`blind_statements_R.md`, coordinator's verdict "eighteenth pass" at the end of `AUDIT.md`.

## Changes
1. New Section 23 `sec:growth` "Growth on a half-line" (pp. 137–139), before the open problems (now Section 24, from p. 139). No other section number changes.
2. §1: one new results paragraph after the Section 22 paragraph; Scope: one sentence on the sixteenth version + a clause in the growth parenthetical;
   §1.13 Verification: "eighteen passes", "tenth to eighteenth", new paragraph "Results added in version 16" (hostile R, blind R level 1 with its
   packet: paper v15, blind_statements_R, role description; all three statements proved, incl. κ = β); Markers: Sections gaps–growth, versions 4 to 16;
   Organization: one sentence.
3. Section 24: intro sentence (Problem growth / Conjecture answered for regularly varying growth of index < 1+β/2 and for power growth, open in
   general); the Conjecture paragraph: what Theorems 23.2/23.4 prove, † log-energy bound, and what stays open (critical index 1+β/2 with slowly
   varying factor → 0; irregular growth; whether index 1+β occurs).
4. Abstract: unchanged (page 1 is full; not risked).

## Numbering map (constructor R item → paper)
| R item | paper | marker |
|---|---|---|
| R.0 vague limits | Lemma 23.1 `lem:vague` (blind R1 proof; F1 T ≥ max(2A,M)+1, F2 via product vague convergence of the continuous Φ_f, F3 sup_n ν_n(Q) < ∞) | none (two passes) |
| R.1 regular variation | Theorem 23.2 `thm:regvar` + eq. (23.3) `eq:potter` (Potter-type bounds proved for monotone N; F4/F5) + paragraph after it (no classification needed; 1+β not excluded; 1+β/2 attained by t_+^{β/2}dt, Thms J, X; ν_{λ,κ} not regularly varying) | none (two passes) |
| R.4(a),(b) power growth (κ ∈ [β,1+β/2)) + consequence with thm:K | Theorem 23.4 `thm:powergrowth` (proof = blind R3 windowed route, Steps 1–5′; eqs. 23.5 `eq:logeq`, 23.6 `eq:mainlower`) + paragraph after it (contains thm:S for β ≤ κ < 1+β/2 via lem:selfsim(a)) | none (two passes) |
| R.3 log-scale energy bound | Remark 23.7(a) `rem:logenergy` | † (constructor + audit only) |
| §5 missing cases | Remark 23.7(b) | none (scope statement, no claim) |
| R.2 (left end), R.5, spike heuristic | not reproduced (R.2 audited by neither check: spot check only) | — |

## Flag for the coordinator / paper auditors (overclaim avoided)
The verdict calls the blind's "stronger form of R.1 (κ = 1+σ only)" single-pass. `blind_reconstruction_R.md` (R2, last paragraph) actually concludes
κ ∈ {0, 1+σ, 1+β} with κ = 0 only for single atoms, and does **not** exclude κ = 1+β; neither does anyone else (hostile §3: "1+β only not excluded").
Its extra content over blind_statements R2 is the bookkeeping "0 < κ < 1+β ⇒ κ = 1+σ", which is part of the two-pass Theorem 23.2. So no † remark
claiming "κ = 1+σ only" was written; the paper states that index 1+β is not decided (after Thm 23.2, Remark 23.7, §24, §1.13 records the blind's form).
The only † item added is Remark 23.7(a) (R.3).
