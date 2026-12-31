Curated by Paata Ivanisvili

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 18, 29 December 2026, 17:44 PT).

**31 December 2026, 08:25 PT: notes on later results; the paper stays FINAL.** Sections 1.12, 24 and 24.1 called the description of the reflectionless product measures and the questions after the problem "Beyond products" open. The product measures are described by their ordered masses (`paper/reflectionless-mass-structures`); the questions beyond products are answered for every s in (d−1, d) (`paper/reflectionless-symmetry`, `paper/reflectionless-undulated-layers`); sheet N060, items (36)–(38) and (40). A description of all reflectionless measures stays open. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new sentences were not read by the paper auditors.** Exact text: `REVISIONS.md`, last section. 161 pages. `main.tex` md5 `7386df9240b6fb7451fadf2473ffc4b1` (before: `4e33c81b0af091a42b4030821cf279ae`), `main.pdf` md5 `7aca9fcd7a80f36ced184916856b6f54` (before: `a025c0c05e8dc9a7a4612675bc3ac337`). Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

**2026-12-30, 01:00 PT (only here; `main.tex` is unchanged):** Section 1 ("Scope") and Section 24 ("Open problems and mixed configurations") say that a full description of the reflectionless measures is open, "even" and "also" for product measures. For product measures this is superseded: `paper/reflectionless-mass-structures` (version 2, final, passed two independent paper audits) describes all of them by their ordered masses (sheet N060, item (36); `targets/reflectionless-full-description/AUDIT.md`). For measures that are not products the question stays open.

**Dated notes added.** 29 December 2026, 23:00 PT: one dated note after the problem "Beyond products" and one reference: the measure on two orthogonal hyperplanes (`paper/reflectionless-all-dimensions`, Theorem 1.6(b)) answers two of the open questions there for s = d−1+0.42505…. No theorem and no proof changed. 161 pages. Now `main.tex` md5 4e33c81b0af091a42b4030821cf279ae, `main.pdf` md5 a025c0c05e8dc9a7a4612675bc3ac337 (the values in the table below are those of the version before the notes).

| | |
|---|---|
| Version | 18: Theorem CF and Section 25, measures with a continuous field (problem N060) |
| Pages | 160 (version 17: 154) |
| `main.tex` | md5 5fa897e33351e774f4bc8e81bd02703f (audited draft: 72c813efac3df81a655f9b9836b45ca6) |
| `main.pdf` | md5 5c6579c02effad936c35271e67222ed1 |
| Audit 1 | `AUDIT_paper_1_v18.md`, md5 864ca9edc95317d8c55255876872007f: ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 2 cosmetic, 1 optional); program in `code_audit1_v18/` |
| Audit 2 | `AUDIT_paper_2_v18.md`, md5 d2b3d65054acdf84a52733644d4b8bee: ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 3 cosmetic, 1 optional); program in `code_audit2_v18/` |
| Sources | `targets/riesz-reflectionless-additions/`: `constructor_A.md`, `audit_hostile_BC.md`, `blind_reconstruction_BC.md`; verdicts in `AUDIT.md` there |
| Changes | `REVISIONS.md`, sections "Version 18" and "Version 18, final" |

**Fixes of the two paper audits.** (In the reports the program folders are called `riesz_code_audit1/` and `riesz_code_audit2/`.)

| Item | Place | What was done |
|---|---|---|
| Audit 1 M1 = audit 2 no. 1 (minor) | Section 25, first paragraph | the proofs use Remark 2.9(c) from Sections 2–23; text of audit 2 |
| Audit 1 M2 = audit 2 no. 2 (minor, credit) | before Lemma 25.5 | the lemma also follows from the Martin representation of [BKK, Theorems 2 and 3]; text of audit 2 with "every function … is a multiple", which is also right if the point at infinity is not accessible |
| Audit 2 no. 3 (cosmetic) | Remark 25.13(a) | Theorem I is quoted, and the form of F is derived in the right order |
| Audit 1 C1 = audit 2 no. 4 (cosmetic) | (P2) | place in [BKK] for the weak convergence |
| Audit 2 no. 5 (cosmetic) | (P1) | how [BKK, (19)] is applied |
| Audit 1 C2 (cosmetic) | abstract | "the same lower bound" replaced by the formula |
| Audit 2 no. 6 (optional) | new Remark 25.14; one sentence in Section 1.13 | applied: a continuous field implies that the measure is diffuse, so Theorem CF is about all reflectionless measures ≠ 0 with a continuous field. The proof is complete in audit 2; auditor 1 checked it in the merge, and his report has an independent argument for a stronger local bound |
| Audit 1 C3 (optional) | – | not applied: the example of the ball with an external linear field for Remark 25.13(c). Both auditors have it only with a numerical check of a classical formula, not with a proof |

No number of a theorem, lemma or equation changed (Remark 25.14 is the last numbered item of Section 25). Merged by paper auditor 1; every changed place was read again in the compiled PDF.

**What is new.** Theorem CF. Let d−1 < s < d, and let μ ≠ 0 be a *locally finite* measure with ∫_{|x|≥1}|x|^{−s−1}dμ < ∞ whose renormalized field is continuous and constant on supp μ. (i) If the field is bounded, then μ = c·m_d. (ii) Under the growth condition (G) for the α-stable process, α = d+1−s, μ = c·m_d or μ is the image of c·(x_d)_+^{(s−d+1)/2}dx under a rigid motion. (iii) The same, with a rotation, if μ is homogeneous; (G) is not needed. By Proposition 25.3 every reflectionless measure with a continuous field satisfies the hypotheses.

**Correction built in.** The blind statement had "nice" (μ(B(x,r)) ≤ Λr^s for all balls), which makes the theorem empty by Jaye and Nazarov (II, Proposition 3.3). The paper says "locally finite" and explains the difference after the theorem.

**Which proof.** That of the blind reader (Sections C.1 to C.6 of the reconstruction). It is self-contained up to four facts quoted from Bogdan, Kulczycki and Kwaśnicki (2008): the Poisson kernel and the composition rule for harmonic measures, Harnack's inequality (Lemma 3) and the uniform boundary Harnack principle (Theorem 1 in the form (44)); their Lemma 8, which the constructor used, is not needed. The step on the line does not use the results of the paper on the line, so the audit's fix C-2 is built in. The audit's fixes C-1, C-3 and C-5 are built in; the second proof for bounded fields without continuity (C-4) is not used and nothing is claimed about discontinuous fields.

---

Record of the earlier versions:

## Version 17: FINAL (2026-12-11 17:55 UTC) — drafted in `v17_draft/`, both v17 auditors confirmed revision 1 (PASS, PASS), then copied into place

Audit 1 (`AUDIT_paper_1_v17.md`): PASS (no fix), revision 1 PASS. Audit 2 (`AUDIT_paper_2_v17.md`): PASS WITH FIXES (one wording fix: only the parts of the steps giving
eq:logeq and the integrability bound avoid the bounds for N), revision 1 PASS. Both rebuilt PDFs byte-identical to the draft PDF. Final files (copied from `v17_draft/`):
`main.tex` md5 `03aa8ebaa3a769bb9db14455abbf6b3e`, `main.pdf` md5 `06380be5df0abb01736959f91e5a217c`, 154 pages. Title unchanged. Version 17 adds the nineteenth pass: the
half-line growth conjecture (ν ≠ 0 on [0,∞) with N(R) = o(R^{1+β/2}) is a single atom) and the critical-growth dichotomy.

Writer's notes (from `v17_draft/NOTES.md`, folder removed after the copy):

# Paper version 17 draft (nineteenth pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

## Files and checksums
- Base: `paper/reflectionless-products/main.tex` (version 16 FINAL), md5 b28c06d7b543bbd1530a3aa6708d6e8d (unchanged; `main.tex`, `main.pdf`, `STATUS.md` not touched).
- `v17_draft/main.tex`: md5 59549777220570dfa8596817a09eb71b
- `v17_draft/main.pdf`: md5 03c5539de176d02e9e79b1ab04f5ac99, 154 pages (version 16: 152 pages).
- Build: fresh `/tmp/v17final.*`, four pdflatex passes, `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`.
  0 errors, 0 warnings, no undefined references, no '??' in the text, no overfull/underfull boxes. Page 1 identical in text to version 16 (abstract unchanged).
- Sources: `targets/reflectionless-products/constructor_S.md`, `audit_hostile_S.md`, `blind_reconstruction_S.md`, `blind_statements_S.md`, `AUDIT.md` (coordinator's verdict, nineteenth pass: VERIFIED).

## Changes
1. Section 23 (`sec:growth`): intro now says "eighteenth and nineteenth passes". New subsection `subsec:halfgrowth`:
   - `lem:logeq` (Steps 1–2 of the proof of thm:powergrowth for β ≤ κ ≤ 1+β/2; hostile fix F-a).
   - `thm:halfgrowth` (the half-line growth conjecture): ν ≠ 0 k-reflectionless on [0,∞); (i) N = o(R^{1+β/2}) ⇒ single atom; (ii) N = O(R^{1+β/2}) and not a single atom ⇒ cR^{1+β/2} ≤ N ≤ CR^{1+β/2} for large R; dichotomy N ≍ R^{1+β/2} or limsup N/R^{1+β/2} = ∞.
   - Proof (constructor S with hostile fixes): reduction (ii) ⇒ (i), translation, Theorem K gives Φ = ∞; signs of 𝒢; nonnegativity of the window energy at κ = 1+β/2 (lem:kernelG, lem:symbol(b),(d), Step 5); new left-cut window inequality `eq:leftcut` (fix F-d: labelled as new); outer term `eq:outer` with measurable Y_T and existence of T_n (fix F-c); choice T_1 = s − 1/2 (fix F-b); conclusion.
   - Scope paragraph after the theorem (consistency with t_+^{β/2}dt, Theorem J translate, Theorem X, Theorem L, Prop. G; failure of Step 2 for κ > 1+β/2).
   - `rem:blindS` (marked †): the blind's translation route (c_1(a) → −∞, window identity without left cut), and the need for ν ≠ 0.
   - rem:logenergy(b): one sentence added (both open cases settled by thm:halfgrowth).
2. Section 24 (`sec:open`): intro sentence updated; Problem prob:growth heading "answered"; Conjecture conj:growth heading "[Proved; Theorem thm:halfgrowth]"; text after it: proved, exponent sharp, stronger question answered when N = O(R^{1+β/2}); open: stronger question when limsup = ∞, index 1+β, which measures have growth ≍ R^{1+β/2} beyond the examples, explicit full description.
3. §1: results paragraph of Section 23 (one sentence replaced); Scope (seventeenth version sentence; parenthetical on growth; "growth conjecture, now proved"); Verification §1.13: "nineteen passes", "tenth to nineteenth passes", new paragraph "Results added in version 17" (hostile S: valid with fixes, presentational; blind S, level 1, packet: paper v16, constructor_R, blind_reconstruction_R, blind_statements_S and role description; both statements proved with the correction ν ≠ 0); Markers "versions 4 to 17"; Organization sentence for Section 23.
4. Abstract, title, author line, pdfauthor, acknowledgment sentence, bibliography: unchanged. No new references, no new URLs.

## New labels
`subsec:halfgrowth`, `lem:logeq`, `thm:halfgrowth`, `eq:leftcut`, `eq:outer`, `rem:blindS`.

## Markers
- `thm:halfgrowth`, `lem:logeq` (for κ = 1+β/2): unmarked (confirmed by both checks of the nineteenth pass).
- `rem:blindS`: † (describes the blind reconstruction's route; checked by that reconstruction only).
- Audit's quadrature of the symbol: mentioned with [numerical] in §1.13.


## Version 16: FINAL (2026-12-11 17:10 UTC) — drafted in `v16_draft/`, both v16 auditors confirmed revision 1 (PASS, PASS), then copied into place

Audit 2 (`AUDIT_paper_2_v16.md`): PASS (no required fix), revision 1 PASS. Audit 1 (`AUDIT_paper_1_v16.md`): PASS WITH FIXES (Fix 1: the measures attaining index 1+β/2 are
the translate by 1 of Theorem J's measure and, by Theorem X(v), Theorem X's measures; Fix 2: §1.13 no longer records the moot fixes F6–F8 as applied), revision 1 PASS. Both
rebuilt PDFs byte-identical to the draft PDF. Final files (copied from `v16_draft/`): `main.tex` md5 `b28c06d7b543bbd1530a3aa6708d6e8d`, `main.pdf` md5
`de870f3230111de75dc49802f366db34`, 152 pages. Title unchanged. Version 16 adds Section 23 (the eighteenth pass: half-line reflectionless measures — closure under vague limits
with uniformly small tails; regularly varying growth of index κ ⟹ single atom or κ ∈ {1+β/2, 1+β} (1+β not excluded); no growth ≍ R^κ for β ≤ κ < 1+β/2).

Writer's notes (from `v16_draft/NOTES.md`, folder removed after the copy):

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


## Version 15: FINAL (2026-12-11 16:12 UTC) — both v15 auditors confirmed revision 1 (PASS, PASS)

Audit 1 (`AUDIT_paper_1_v15.md`) and audit 2 (`AUDIT_paper_2_v15.md`): revision 1 PASS; both rebuilt PDFs byte-identical to the committed one. Final files: `main.tex`
md5 `ce0d3c53e5850bbda567d054a64f8dc4`, `main.pdf` md5 `07da709cf5c6f7fc459b4a1d89f50ae3`, 148 pages. Title unchanged. Version 15 adds Section 22 (the seventeenth pass:
the variational characterization of all reflectionless measures on the line, rigidity off compact sets, the product-measure consequence).

## Version 15, revision 1 (coordinator, 2026-12-11 16:08 UTC) (confirmed)

Both v15 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v15.md`, md5 91835181f9d81ad55199862be4c35720: one fix, Remark 22.5(b); audit 2 `AUDIT_paper_2_v15.md`, md5
500f9e197099759f76bafdac3ec0a980: Fix 1 marker in Section 23, Fix 2 ∫ over Ω₁ in the proof of Corollary 22.7, Fix 3 = audit 1's fix, in audit 2's equivalent wording
g(a) > g(b)). Revision 1 = 3 exact replacements. `main.tex` md5 ce0d3c53e5850bbda567d054a64f8dc4; `main.pdf` md5 07da709cf5c6f7fc459b4a1d89f50ae3, 148 pages; four clean passes.

## Version 15 (draft, awaiting two paper audits)

Writer v15, 2026-12-11. Version 15 adds Section 22 `sec:variational` (the seventeenth pass, coordinator verdict VERIFIED in `targets/reflectionless-products/AUDIT.md`):
for ν ≠ 0 with restricted growth, **k-reflectionless ⇔ window identity on every good window (one c) ⇔ window minimality on every good window (one c)** (Theorem 22.4),
and **rigidity**: two k-reflectionless measures, ν ≠ 0 not a single atom, that agree off a compact set coincide (Corollary 22.7); ℝ^d consequence (Corollary 22.9).
N060 stays PARTIAL (an explicit description remains open). No git write command was run.

**Files.** `main.tex` md5 `c90695567c25a9e0cbcb30cdda9c23fc` (834920 bytes, 4728 lines); `main.pdf` md5 `9e5a97eafdb97207717e6aaae3f87822` (1631458 bytes), **148 pages**
(v14: 143). Old version: v14 FINAL (`main.tex` 49d68b493ea3774895ab0252c0a82914, `main.pdf` 66a89c0da370f3e2b39c786e0eef054b) is in git history; backups in
`/tmp/refl_v14_backup_v15writer/` (also `STATUS.md`). No `vN/` directory, as in previous versions.

**Build.** Fresh `/tmp/refl_v15_final_A_1797004566/`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode
-halt-on-error main.tex`: 0 errors, 0 warnings (the only match of "warning" in the log is the package name `infwarerr`), no undefined or multiply defined
references, no `??` in `pdftotext`, 0 overfull/underfull boxes. A second fresh build (`/tmp/refl_v15_final_B_1797004566/`) gives a byte-identical PDF. `pdfinfo`: Author
"Curated by Paata Ivanisvili". Title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor` and the acknowledgment subsection are byte-identical to v14
(grep against the backup; the sentence occurs once). No URLs except doi.org links; no e-mail addresses; no company or model names except the acknowledgment
sentence. Bibliography unchanged (39 items, no new reference).

**Sources (md5).** `targets/ROLES.md` 75d172d33b685f923181b853a76e43d5; `constructor_Q.md` 0c15cdbe8adfa7a22b73a1f8bba756c1; `audit_hostile_Q.md`
c1aa46258142f4898561e3e83e7271c0; `blind_reconstruction_Q.md` 10a37ead1a96a74e1134d08231075c7b; `blind_statements_Q.md` e38d03940a984b855e714e9b2748aa1d;
`AUDIT.md` 5b45d495e6a82484568e198c00f8afd2 (seventeenth-pass verdict).

**Numbering map (constructor Q item -> paper).** Section 22 = `sec:variational` (pp. 132-135), subsections 22.1 `subsec:varchar`, 22.2 `subsec:rigidity`; the open
problems are now Section 23 (`sec:open`, from p. 136). (The constructor's "Theorem Q" is not called so in the paper: the paper already has a Theorem Q, `thm:Q`.)

| Q item | paper | marker |
|---|---|---|
| §1 definitions (U, 𝒥 for arbitrary c) | Section 22 intro: U^{(c)}_Ω, 𝒥^{(c)}_Ω; 𝒥^{(c)}_Ω = 𝒥_Ω in the setting of Section 20 | none |
| Lemma Q.0 (well-posedness under restricted growth) | Lemma 22.1 `lem:goodwindowRG` (F2 domination near a, b) | none (blind P1, P2) |
| Lemma Q.1 (ℓ_ν(g) = −Γ_Ω(g)) | Lemma 22.2 `lem:ellGamma` (F1: eq:farbound "of Section 3", an inequality) | none (blind P3) |
| Lemma Q.2 (two-sided first variation, directions vanishing near the endpoints) | Lemma 22.3 `lem:firstvar` | none (blind, in (c)⇒(a)) |
| Theorem Q (a)⇔(b)⇔(c), constants, single atoms (Remark Q.6) | Theorem 22.4 `thm:varchar` + sentence after it (single atoms included) | none (blind R1) |
| product-measure characterization via thm:A | sentence after Theorem 22.4 | † (audit only) |
| weak forms (b₀),(c₀) (F3 "there are") + Remark Q.3; Remark Q.5; Remark Q.4 | Remark 22.5 `rem:varchar` (a), (b), (c) | † (audit only) |
| Lemma Q.7 (far field) | Lemma 22.6 `lem:farfield` | † (audit only; the blind proved Cor. 22.7 without it) |
| Corollary Q, strong form (+ F4: ν ≠ 0 not a single atom; exception = both 0 or single atoms) + δ_{0.1}/δ_{−0.1} | Corollary 22.7 `cor:rigidity` + paragraph after it (also: ν ≠ 0 needed, 0 vs δ₀) | none (blind R2) |
| blind R2 route (Theorem F + analyticity) | Remark 22.8 `rem:blindQ` | † (reconstruction only) |
| ℝ^d consequence (F5: same hyperplanes, parallel slab, enlarged) | Corollary 22.9 `cor:rigidityRd`, formulation and proof of blind R3 (rotation, rem:reduction(b),(c), thm:F for ν = 0) + necessity paragraph | none (blind R3, audit F5) |
| "Further consequences" (two bullets), §4.3 quantile route, sign-check numerics | not reproduced (the second bullet is the "determined by its restriction" sentence after Cor. 22.7) | - |

**Changes by place.**
- Abstract: one new sentence before the last one ("For ν with restricted growth, m_{d−1}⊗ν is reflectionless iff ν has a minimality property on windows, and two
  reflectionless product measures with the same hyperplanes that agree outside a parallel slab coincide unless one is a weighted hyperplane"). Page 1 was full in v14
  (an overfull vbox of 19 pt appeared), so two existing passages were shortened without changing any claim: the clause "and they show that the local integrability
  condition holds away from the hyperplanes at which weighted hyperplanes accumulate" (superseded by the later abstract sentence that every reflectionless product
  measure satisfies it) was deleted, and the methods sentence now reads "with a balance of forces on thin slabs, a maximum principle and a Martin representation on a
  half-line" (dropped: "that comes from the convexity of an interaction energy along monotone transport", "for σ-harmonic measures").
- §1.10 (`subsec:eighthresults`): new last paragraph on Section 22 (moved there: "a full description remains open").
- §1.12 Scope: fifteenth-version sentence (characterization + rigidity; "this is not an explicit description").
- §1.13: "seventeen passes", "tenth to seventeenth"; new paragraph "Results added in version 15" (hostile Q: VALID WITH FIXES F1-F5, all applied, audit numerics
  marked [numerical]; blind Q with its packet: paper v14, constructor_N, blind_reconstruction_N, blind_statements_Q, which it reports not to have needed beyond the paper;
  all three statements proved; which items are two-pass and which carry †); Markers paragraph now Sections 11-22 (`sec:gaps`--`sec:variational`) and versions 4-15.
- Organization: sentence on Section 22.
- Section 23 (open problems), first paragraph: a variational characterization and a rigidity statement now hold (Theorems A, 22.4, Corollary 22.7); an explicit
  description, even on ℝ, remains open; "our answer to the problem of [JNRT] is partial". The internal identifier N060 is not written in the paper.

**Markers.** Dagger: the product-measure sentence after Theorem 22.4, Remark 22.5, Lemma 22.6, Remark 22.8. Unmarked: Lemmas 22.1-22.3, Theorem 22.4,
Corollaries 22.7, 22.9. No double dagger in Section 22.

**For the auditors.** (1) The abstract change touches two existing sentences (deletions only, see above), forced by the page-1 limit; check that nothing was lost
that is not stated elsewhere in the abstract. (2) Lemma 22.6 carries † although the blind's analyticity argument (Remark 22.8) gives the same nonvanishing; the
convention "used in the proof, but the corollary was reconstructed without it" was applied. (3) Corollary 22.9 is stated in the blind's R3 form (measures invariant
under translations parallel to L, a general slab {|⟨x,n⟩ − t₀| ≤ R}), with the exceptional case "the other one is 0 or a weighted hyperplane parallel to L" (blind R3;
audit F4 note). (4) Theorem 22.4 is stated for ν ≠ 0; for ν = 0 all three conditions hold with any c (sentence not added). (5) "Determined by its restriction" is
always qualified by "nonzero ... not a single atom" and "among k-reflectionless measures" (resp. among measures invariant under translations parallel to L).

## Version 14: FINAL (2026-12-11 15:08 UTC) — both v14 auditors confirmed revision 1 (PASS, PASS)

Audit 1 (`AUDIT_paper_1_v14.md`) and audit 2 (`AUDIT_paper_2_v14.md`): revision 1 PASS; both rebuilt PDFs byte-identical to the committed one. Final files: `main.tex`
md5 `49d68b493ea3774895ab0252c0a82914`, `main.pdf` md5 `66a89c0da370f3e2b39c786e0eef054b`, 143 pages. Title unchanged. Version 14 adds Section 21 (the sixteenth pass:
(H1) at a finite end of the support; every k-reflectionless measure satisfies (H1); self-similar measures; the scope of the consequences).

## Version 14, revision 1 (coordinator, 2026-12-11 14:56 UTC) (confirmed)

Both v14 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v14.md`, md5 7dc4514d2f8fdf94466f8fd066b78d82: R1–R3, the product statement of Corollary 21.7 is
audit-only; audit 2 `AUDIT_paper_2_v14.md`, md5 cfd971498a4a01d1f242175735f41ac3: Fix 1 (≤ in the proof of Corollary 21.8), Fix 2 (§1.13, the blind's files); the optional
§1.5 sentence not adopted). Revision 1 = 5 exact replacements. `main.tex` md5 49d68b493ea3774895ab0252c0a82914; `main.pdf` md5 66a89c0da370f3e2b39c786e0eef054b, 143 pages; four clean passes.

## Version 14 (draft, awaiting two paper audits)

Writer v14, 2026-12-11. Version 14 adds Section 21 `sec:edge` (the sixteenth pass, coordinator verdict VERIFIED in `targets/reflectionless-products/AUDIT.md`):
(H1-loc) at a finite end of the support lying in A' (Theorem 21.6), hence **every k-reflectionless measure satisfies (H1)** (Corollary 21.7). (H1-loc) is SOLVED; N060
stays PARTIAL (the full description remains open). No git write command was run.

**Files.** `main.tex` md5 `6f55c0d7f44a7d14016f5bf877cf6e06` (805658 bytes, 4602 lines); `main.pdf` md5 `8b433b0077a1686852a947dbe9928ebe` (1590126 bytes), **143 pages**
(v13: 139). Old version: v13 FINAL (`main.tex` c942d9e940f65881d2b9a9d24d8ebb3a, `main.pdf` 3ea6a707fa7ce40fe4e42ff64150a53a) is in git history; backups in
`/tmp/refl_v13_backup_v14writer/` (also `STATUS.md`). No `vN/` directory, as in previous versions.

**Build.** Fresh `/tmp/refl_v14_A_14394955/`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode
-halt-on-error main.tex`: 0 errors, 0 warnings (the only match of "warning" in the log is the package name `infwarerr`), no undefined or multiply defined
references, no `??` in `pdftotext`, 0 overfull/underfull boxes. A second fresh build (`/tmp/refl_v14_B_14395475/`) gives a byte-identical PDF. `pdfinfo`: Author
"Curated by Paata Ivanisvili". Title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor` and the acknowledgment sentence are byte-identical to v13
(grep against the backup; the sentence occurs once). No URLs except doi.org links; no e-mail addresses; no company or model names except the acknowledgment
sentence. Bibliography unchanged (39 items, no new reference).

**Sources (md5).** `targets/ROLES.md` 75d172d33b685f923181b853a76e43d5; `constructor_P.md` f4a811a525f579a6c3854e97f2e47b5f; `audit_hostile_P.md`
aa8a79af05a09dcc131ae9422d2a0b21; `blind_reconstruction_P.md` ba86921acc8421da46d6c5510e8cf996; `blind_statements_P.md` 4d56cc0e6321e301365a72170ac7b61b;
`AUDIT.md` 23616e442cf77fc9b97f81e9a72107ba (sixteenth-pass verdict).

**Numbering map (constructor P item -> paper).** Section 21 = `sec:edge` (pp. 127-131), subsections 21.1 `subsec:softedge`, 21.2 `subsec:H1edge`; the open
problems are now Section 22 (`sec:open`).

| P item | paper | marker |
|---|---|---|
| §1 setting (x = inf S in A', good window, F = W^Omega - c) | "Setting" paragraph of Section 21 | none |
| (4.1)-(4.2) (P' = Pi - F < 0 left of alpha) + P.4 (Pi(alpha) <= F(alpha)) | Lemma 21.1 `lem:softpush` (a),(b) | none (blind R1(ii), R2 Step 1) |
| P.3 ((E2), no stragglers) | Proposition 21.2 `prop:nostragglers`, eq. (21.3) `eq:forcebalance` | none |
| P.7 (uniqueness lemma) | Lemma 21.4 `lem:uniq` (+ "more precisely" clause: each push alone fixes c_0, as noted by the audit) | none |
| P.8 ((E1'), soft-edge density) | Proposition 21.5 `prop:softedge` | none |
| P.5 (H1-loc at a finite end in A'), Steps A-C | Theorem 21.6 `thm:H1edge` (Step B(1) with the audit's F5.2 argument for cells on both sides; F5.3 sentence after the proof) | none |
| P.5 consequence ((H1) for every k-reflectionless measure; second factor by Theorem A) | Corollary 21.7 `cor:H1all` | none |
| P.6 (self-similar) | Corollary 21.8 `cor:selfsimH1`, with the blind's direct proof (R5: kappa > beta from admissibility of the edge point; Cor. 20.9; scaling) | none |
| F5.1 scope fix | Remark 21.9 `rem:H1scope`: (a) general rule (audit) + list of statements (‡, compiled in writing); (b) the four exceptions with the counterexample t_+^{beta/2-1}dt (Proposition G) | (a) list ‡; rest none |
| P.1, P.2, §7, §9 | not reproduced (P.2 fixes F2.1, F2.2 therefore moot; §1.13 says so) | - |

**Marker changes in Section 20.** Lemma 20.4 `lem:pinned`, Lemma 20.5 `lem:semidiscrete` and Proposition 20.10 `prop:edgewall` lose their dagger (hostile audits of passes
15-16 + blind P re-proved them in the form used; coordinator verdict). Unchanged: Remark 20.7 and the converse bound in Proposition 20.2(b) keep theirs; the ‡ R^d
sentence after Corollary 20.9 is reworded (it now points to Corollary 21.7) and keeps ‡. Remark 20.11 `rem:edge` rewritten: the reduction is now proved (Props
21.2, 21.5, Thm 21.6); no longer says "(H1-loc) remains open".

**Other changes.** Abstract: last sentences now say every reflectionless product measure satisfies the local integrability condition, so it can be dropped from the
statements above; only the growth question remains open there. §1.9 (`subsec:seventhresults`): two sentences that called (H1) open replaced by Cor. 21.7 + scope (four
exceptions of Rem. 21.9(b)). §1.5 after Theorem S: "(H1) excludes no k-reflectionless measure". §1.10 summary paragraph of Section 20: new text on Section 21. §1.12
Scope: fourteenth-version sentence; "We do not know whether (H1) can fail..." removed; Theorem S now "without (H1) by Cor. 21.8". §1.13: "sixteen passes", "tenth to
sixteenth", new paragraph "Results added in version 14" (hostile P, blind P with its packet: paper v13, write-ups and blind reconstructions of passes 14-15
(constructor_N/O, blind_reconstruction_N/O), statements blind_statements_P; all five statements proved), Markers paragraph now Sections 11-21 and versions 4-14.
Organization: Section 21 sentence. Section 17 discussion after Theorem 17.18: "(H1-loc) remains open at a finite end" replaced. Section 22: intro says (H1-loc) is solved
(statement kept for reference); the (H1-loc) discussion says it holds at the ends by Thm 21.6, and the "If (H1-loc) holds, all statements..." sentence is replaced by
the scoped version; the periodic-limits sentence is put in the past; the growth-conjecture paragraph no longer mentions self-similar measures violating (H1).

**For the auditors.** (1) Lemma 21.1(a) (P' < 0 on [a, alpha)) is unmarked: constructor (4.2), audit §4, blind R1(ii). (2) Lemma 21.4 states both one-sided identities
(c_0 = -R_0, c_0 = L_0), which the proof gives and the audit noted (§6). (3) Remark 21.9(a)'s list is phrased by reference to the §1.9 list "as far as they assume (H1)
for a k-reflectionless measure", not by enumerating theorems; check that nothing there overclaims. (4) Problem 1's discussion in Section 22 still says "only under (H1)
(Lemma 3.4)" and "Without (H1), Lemma 3.4 ... is not available" (historical, about proofs; not changed). (5) The abstract sentence "Some of these measures also satisfy the
local integrability condition" (periodic measures of the nowhere-dense construction) is now an understatement, not changed.

## Version 13: FINAL (2026-12-11 13:44 UTC) — both v13 auditors confirmed revision 1 (PASS, PASS)

Audit 1 (`AUDIT_paper_1_v13.md`) and audit 2 (`AUDIT_paper_2_v13.md`): revision 1 PASS; both rebuilt PDFs byte-identical to the committed one. Final files: `main.tex`
md5 `c942d9e940f65881d2b9a9d24d8ebb3a`, `main.pdf` md5 `3ea6a707fa7ce40fe4e42ff64150a53a`, 139 pages. Title unchanged. Version 13 adds Section 20 (the fifteenth
pass: (H1) near every accumulation point of atoms strictly inside the convex hull of the support; (H1) whenever the support is unbounded on both sides).

## Version 13, revision 1 (coordinator, 2026-12-11 13:38 UTC) (confirmed)

Both v13 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v13.md`, md5 93529d5627c475e7b2acdddfa445e7b5: R1a, R1b, marker precision for the converse bound in
Proposition 20.2(b), audit only; audit 2 `AUDIT_paper_2_v13.md`, md5 bcc6ae8a06179bc0d7521770fcead7e2: one stale sentence in §1.9 still calling (H1-loc) open). Revision
1 = 3 exact replacements (R1a, R1b, audit 2's §1.9 fix). `main.tex` md5 c942d9e940f65881d2b9a9d24d8ebb3a; `main.pdf` md5 3ea6a707fa7ce40fe4e42ff64150a53a, 139 pages; four clean passes.

## Version 13 (draft, awaiting two paper audits)

Writer v13, 2026-12-11. Version 13 adds Section 20 `sec:H1near` (the fifteenth pass, coordinator verdict VERIFIED in `targets/reflectionless-products/AUDIT.md`):
every k-reflectionless nu (not a single atom) satisfies (H1-loc) at every x in A' with inf S < x < sup S, and (H1) on every compact set avoiding
A' ∩ {inf S, sup S}. N060 stays PARTIAL: (H1-loc) at a finite end of the support lying in A', and the full description, remain open. No git write command was run.

**Files.** `main.tex` md5 `1ef5d4ad3c891f6309a519d8cd2c7e5f` (776410 bytes, 4457 lines); `main.pdf` md5 `820b069b8eb02a461f5ac2abb949a41e` (1546481 bytes), **139 pages**
(v12: 131). Old version: v12 FINAL (`main.tex` 6af926be8e866a36f2b8d4c1e621c530, `main.pdf` 240030e8df284e0deaceb240e4e8cac5) is in git history; backups in
`/tmp/refl_v12_backup_v13writer/` (also `STATUS.md`, md5 e3dda8c268e1334a18dae81c49b939ce). No `vN/` directory, as in previous versions.

**Build.** Fresh `/tmp/refl_v13_build_132231/`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode
-halt-on-error main.tex`: 0 errors, 0 warnings (the only match of "warning" in the log is the package name `infwarerr`), no undefined or multiply defined
references, no `??` in `pdftotext`, 0 overfull/underfull boxes. A second fresh build (`/tmp/refl_v13_repro_132308/`) gives a byte-identical PDF. `pdfinfo`:
Author "Curated by Paata Ivanisvili". Title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor` and the acknowledgment sentence are byte-identical
to v12 (grep against the backup; the sentence occurs once). No URLs except doi.org links; no e-mail addresses; no company or model names except the acknowledgment
sentence. Bibliography unchanged (no new reference).

**Sources (md5).** `targets/ROLES.md` 75d172d33b685f923181b853a76e43d5; `constructor_O.md` 84e5977348f6f59e6145ad65c75f6e0a; `audit_hostile_O.md`
004fe6f7dd3aa9cd5d2c6c6beda5711c; `blind_reconstruction_O.md` 1b7071ca0fe69da81effc9b0bda9d50b; `blind_statements_O.md` 69433afcd56d922c30c37152d4b322c7;
`AUDIT.md` 4dc2b5d09694215cce2a79d26f28d8d7 (fifteenth-pass verdict).

**Numbering map (constructor O item -> paper).** Section 20 = `sec:H1near` (pp. 120-126), subsections 20.1 `subsec:onesided`, 20.2 `subsec:onesidedgap`,
20.3 `subsec:H1interior`; the open problems are now Section 21 (`sec:open`).

| O item | paper | marker |
|---|---|---|
| O.1 atom identities | Lemma 20.1 `lem:atomid` (+ sentence: gives Cor. `cor:atomsH1free`(a) from unmarked results; its marker is not changed) | none |
| O.2 one side suffices | Proposition 20.2(a),(b) `prop:onesided` (window choice of the blind's R2, so F2 is moot; the "e.g." clause of F1 is not reproduced) | none |
| O.4 one-sided empty intervals => (H1-loc) | Proposition 20.2(c); proof = blind R2 (disjoint empty intervals, Tonelli), not the write-up's facing/packing argument | none |
| N.11a line Riemann inequality | Lemma 20.3 `lem:riemannline` (with kappa_beta < 1/e < 1/2) | none (audit O re-checked; blind O proved it, its Lemma 0(a)) |
| N.11b pinned comparison | Lemma 20.4 `lem:pinned` (entries below a, resp. above b, allowed) | dagger (audits N and O only; blind O proved the K_N case) |
| O.5 semi-discrete window problem | Lemma 20.5 `lem:semidiscrete` (F3 applied: "unique up to equality a.e.") | dagger |
| O.6 one-sided gap law | Theorem 20.6 `thm:onesidedgap` (F5: C_* = constant of Thm 19.12 for the same delta, fixed in advance) + paragraph after it | none |
| blind R3 route | Remark 20.7 `rem:blindR3` | dagger |
| O.7 main theorem | Theorem 20.8 `thm:H1interior` | none |
| O.8 corollary | Corollary 20.9 `cor:H1compact` | none |
| R^d consequence via Theorem A | sentence after Cor. 20.9 | double dagger (added in writing) |
| O.9 no wall contact | Proposition 20.10 `prop:edgewall` | dagger |
| O.10 (conditional) | Remark 20.11 `rem:edge`: open; the reduction is described as conditional, a sketch, not used | - |
| O.3 two-atom gap identity | not reproduced (mentioned in Sec. 1.13) | - |
| O numerics | mentioned in Sec. 1.13 with `\numerical` (audit's tests) | numerical |

**Changes by place.**
- Preamble: macro `\cK`.
- Abstract: "Without periodicity, the part not carried by weighted hyperplanes is absolutely continuous, and the local integrability condition holds away from
  the hyperplanes that bound the support"; the open question is now the local integrability condition near a bounding hyperplane at which weighted
  hyperplanes accumulate (one word shorter than v12; page 1 has no overfull vbox).
- Sec. 1 intro summary: clause on Section 20. Sec. 1.9 (the "(H1) still assumed" paragraph): (H1) for every measure with no finite end of the support in A'.
  Sec. 1.10: the sentence "For non-periodic measures, (H1-loc) remains open" replaced by a new paragraph on Section 20. Sec. 1.11: method paragraph and
  novelty (literature search of audit O). Sec. 1.12 scope: thirteenth-version sentence; the (H1) question now concerns a finite end of the support in A'.
  Sec. 1.13: "fifteen passes", "tenth to fifteenth", new paragraph "Results added in version 13" (audit, fixes, audit numerics; blind packet = paper v12,
  write-ups L-N, blind reconstruction N, statements O, role description; it reports not opening the earlier write-ups; all four statements proved; which items
  are two-pass, dagger, double dagger); markers paragraph extended to Section 20 and versions 4-13. Sec. 1.14 Organization: sentence on Section 20.
- Section 17 Remark `rem:gaplawopen`; Section 18 intro; Section 19, remark after Corollary 19.14 (Theorem 20.8 covers one-sided points).
- Section 21 (open problems): intro and the (H1-loc) paragraph (holds except possibly at a finite end of the support in A'; no argument, no counterexample
  there). The statement (H1-loc) itself is kept. grep: no sentence states (H1-loc) as open in general.

**Fixes of `audit_hostile_O.md`.** F1 (e.g. clause): not reproduced. F2 (eta < delta): moot, the window is chosen as in blind R2. F3 applied (Lemma 20.5(c)).
F4 applied (Lemmas 20.3, 20.4 with proofs; v12 labels). F5 applied (Theorem 20.6, Proposition 20.2, setting of 20.2: delta fixed in advance). F6 n/a.

**Markers.** Dagger: Lemmas 20.4, 20.5, Remark 20.7, Proposition 20.10. Double dagger: the R^d sentence after Corollary 20.9. Unmarked: Lemma 20.1,
Proposition 20.2, Lemma 20.3, Theorems 20.6, 20.8, Corollary 20.9.

**For the auditors.** (1) Lemma 20.3 is unmarked (both checks of pass 15) and Lemma 20.4 carries a dagger (as stated, with entries outside [a,b], only the two
hostile audits; the blind proved the K_N case); Theorem 20.6 is unmarked since the blind proved it by another route — check against the legend. (2) Cor.
`cor:atomsH1free`(a) keeps its dagger although Lemma 20.1 now gives it from unmarked results; the legend might allow removing it (not done, it is a
statement of Section 13 with one marker for (a)-(c)). (3) The abstract now says (H1) "holds away from the hyperplanes that bound the support" (weaker than
Cor. 20.9, but shorter). (4) Proposition 20.2(b) uses L, R over the whole window and a converse with a margin d; check the iff.

## Version 12: FINAL (2026-12-11 12:24 UTC) — both v12 auditors confirmed revision 1 (PASS, PASS)

Audit 1 (`AUDIT_paper_1_v12.md`): PASS WITH FIXES (R1), revision 1 PASS. Audit 2 (`AUDIT_paper_2_v12.md`): PASS, revision 1 PASS. Both rebuilt PDFs byte-identical to
the committed one. Final files: `main.tex` md5 `6af926be8e866a36f2b8d4c1e621c530`, `main.pdf` md5 `240030e8df284e0deaceb240e4e8cac5`, 131 pages. Title unchanged.
Version 12 adds Section 19 (the fourteenth pass: no k-reflectionless measure has a singular continuous part; (H1) near two-sided points iff the atom–atom energy is
locally finite).

## Version 12, revision 1 (coordinator, 2026-12-11 12:20 UTC) (confirmed)

Audit 2 (`AUDIT_paper_2_v12.md`, md5 03238273bd29f6a49d85a774ceb8ae1c): PASS, no required fix (4 optional wording suggestions, not adopted). Audit 1
(`AUDIT_paper_1_v12.md`, md5 f5de393922c51712f08d73c447725742): PASS WITH FIXES, one required fix R1 (the clause after Corollary 19.14 saying that Theorem 19.13 gives no
density bound at one-sided points of A′ and that "we have no such reduction" is false; Theorem 19.12 needs mass of ν on both sides of a window, not near the point).
Revision 1 = R1 verbatim (the minimal correction; the optional strengthening O1–O3 is not adopted). `main.tex` md5 6af926be8e866a36f2b8d4c1e621c530; `main.pdf` md5 240030e8df284e0deaceb240e4e8cac5, 131 pages; four clean passes.

## Version 12 (draft, awaiting two paper audits)

Writer v12, 2026-12-11. Version 12 adds Section 19 (the fourteenth pass, coordinator verdict VERIFIED in `targets/reflectionless-products/AUDIT.md`):
no k-reflectionless measure has a singular continuous part. N060 stays PARTIAL: (H1-loc) for non-periodic measures and the full description remain open.

**Files.** `main.tex` md5 `f674fc416f46f33d4483db0cb9049c93` (736498 bytes, 4223 lines); `main.pdf` md5 `335171d8604b97236e42e518081b8b0d` (1487337 bytes), **131 pages**
(v11: 121). Old version: v11 FINAL (`main.tex` b126f465c2824a2386b1d59112704d2e, `main.pdf` 9456fe727c15f655b504576b1f60c050) is in git history; backups in
`/tmp/refl_v11_backup_v12writer/` (also `STATUS.md`, md5 fce7a398daa28dbe08ffb84708032819). No `vN/` directory, as in previous versions.

**Build.** Fresh `/tmp/refl_v12_final_120136/`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode
-halt-on-error main.tex`: 0 errors, 0 warnings (the only match of "warning" in the log is the package name `infwarerr`), no undefined or multiply defined
references, no `??` in `pdftotext`, 0 overfull/underfull boxes. A second fresh build (`/tmp/refl_v12_repro_*`) gives a byte-identical PDF. `pdfinfo`: Author
"Curated by Paata Ivanisvili". Title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor` and the acknowledgment sentence are byte-identical to v11
(checked by grep against the backup). No URLs except doi.org links; no e-mail addresses; no company or model names except the acknowledgment sentence.

**Sources (md5).** `targets/ROLES.md` 75d172d33b685f923181b853a76e43d5; `constructor_N.md` 65140185a05564b2f1a83ff4dc772af6; `audit_hostile_N.md`
3e34aa4e09bf6907067ef24d1b93ab55; `blind_reconstruction_N.md` b593249cbcbc947b9d93f94092983e87; `blind_statements_N.md` c97f3e887feb80f8687f8b040302043b;
`AUDIT.md` 6e2b4e985fea240b490367a8311a4588 (fourteenth-pass verdict).

**Numbering map (constructor N item -> paper).** Section 19 = `sec:nonperiodic` (pp. 110-118); open problems are now Section 20 (`sec:open`).

| N item | paper | marker |
|---|---|---|
| N.0 good windows | Lemma 19.1 `lem:goodwindow` | none (two-pass, used by R1) |
| N.1' window straddle identity/bounds | Lemma 19.2 `lem:windowstraddle`, eq. (19.3) `eq:windowstraddle` | none |
| N.1 window minimality | Theorem 19.4 `thm:windowmin` (stated for nu != 0, not a single atom) | none |
| N.2 (L1) on the line | Remark 19.6 `rem:windowL1` (with F6) | dagger |
| N.3 discrete window problems | Proposition 19.5 `prop:windowdiscrete`; (c) with the uniform hypothesis sum_{j<=n}(abs J_j^(n) - w_j) -> 0 (blind R2(c) correction) | none |
| N.4 Frostman bound | Remark 19.16(b) `rem:Nroutes` | dagger |
| N.5a, N.5b, N.5 grounded monotone harmonic measure | eq. (19.7) `eq:HMwindow`, Theorem 19.8 `thm:HMwindow` (F2 applied) | none |
| N.5' (variant, pair particle grounded) | Remarks 19.10 `rem:mergeroutes`, 19.16(b) | dagger |
| N.6, N.6' merging with walls | Theorem 19.9 `thm:mergewindow`: proof = blind R4 route (eps-atoms at the walls); write-up's Lipschitz route = Remark 19.10 (audit only) | none / dagger |
| N.7-N.10 (conditional) | omitted (mentioned in Sec. 1.13 only) | - |
| N.8a (with F1) + N.12a | Lemma 19.11 `lem:windoweq` (a) uniqueness via blind's quantile convexity, no atoms with error term eps*o(delta^{1-beta}); (b) support interval; (c) C^infty density, elliptic regularity stated with exact hypotheses, cited [Ho, Sec. 18.1]; (d) convergence | none |
| N.11 one-sided gap law | Remark 19.16(b) (statement only; F3 concerns the proof, not reproduced) | dagger |
| N.12 density bound | Theorem 19.12 `thm:densitywindow` (write-up's run-stretching proof) | none |
| N.12' | Theorem 19.13 `thm:noSC` | none |
| N.12'' | Corollary 19.14 `cor:H1atoms` | none |
| R^d consequence via Theorem A | Corollary 19.15 `cor:productnoSC` | double dagger (added in writing; neither check saw it) |
| blind R6 route (Q^(K), pseudolocality) | Remark 19.16(a) | dagger |

Audit numerics (wall_merge, wall_switch, run_stretch) are mentioned in Sec. 1.13 with `\numerical`; no new numerics.

**Changes by place.**
- Preamble: macros `\cJ`, `\cP`, `\cU`.
- Abstract: last sentence replaced (non-weighted-hyperplane part of every reflectionless product measure is absolutely continuous; the singular question
  removed from the open list; growth rates and (H1-loc) near accumulation hyperplanes remain open). Same length; page 1 has no overfull vbox.
- Sec. 1 intro summary: clause on Section 19. Sec. 1.10: new paragraph on Section 19 (with the double-dagger sentence for Corollary 19.15; "For
  non-periodic measures, (H1-loc) remains open"). Sec. 1.11: method paragraph and novelty. Sec. 1.12 scope: twelfth-version sentence; the clause "We do not
  know whether the non-atomic part ... singular part" removed; (H1) clause now mentions the atom-energy equivalence. Sec. 1.13: "fourteen passes", "tenth to
  fourteenth", new paragraph "Results added in version 12" (audit, F1 and cosmetic fixes, audit numerics; blind packet = paper v11, write-ups J-M, blind
  reconstructions K-M, statements N, role description; it reports not opening the J-M files; R2(c) corrected; R1 needs nu != 0; which items are two-pass,
  dagger, double dagger); markers paragraph extended to Section 19 and versions 4-12. Sec. 1.14 Organization: sentence on Section 19.
- Section 17, Remark `rem:gaplawopen`; Section 18 intro; new sentence after Corollary `cor:H1locperiodic` (its last statement is vacuous by Theorem 19.13).
- Section 20: intro (singular question answered negatively for all measures; (H1-loc) open for non-periodic measures); (H1-loc) paragraph (reduction to
  the atom-atom energy at two-sided points; one-sided points not covered); ninth-version paragraph (answered); discussion of Problem `prob:mixed` (no
  examples with non-purely-atomic singular part; ac and sc cannot coexist).
- grep "singular": no remaining sentence states the singular question as open.

**Fixes of `audit_hostile_N.md`.** F1 applied (Lemma 19.11(a)); F2 applied (order of the list in the ratios, proof of Theorem 19.8); F6 applied (Remark 19.6);
F3, F4, F5 concern parts of the write-up not reproduced (N.11 proof, the Lipschitz estimate of N.6'(L), Sec. 8 side claims).

**Bibliography.** One new entry [Ho]: L. Hormander, The analysis of linear partial differential operators III. Pseudo-differential operators, Classics in
Mathematics, Springer, Berlin, 2007, doi:10.1007/978-3-540-49938-1 (title, series, year and DOI checked via Crossref; Chapter XVIII "Pseudo-Differential
Operators" pp. 63-179 checked). Not verified: that the basic calculus (parametrix, pseudolocality) is in Sec. 18.1 specifically; auditors should check
the citation `\cite[\S18.1]{Ho}` or weaken it to Chapter XVIII. [NVY] (beta = 1) already present; the arXiv 2026 preprint found by the audit is not cited.

**Markers.** Dagger: Remarks 19.6, 19.10, 19.16(a),(b). Double dagger: Corollary 19.15 and its sentence in Sec. 1.10. `\numerical`: audit numerics in Sec. 1.13.

**For the auditors.** (1) The double-dagger Corollary 19.15 (images under rigid motions; Theorem A). (2) The use of the blind's routes for Theorem 19.9 and
the uniqueness in Lemma 19.11(a), with the write-up's proof of Theorem 19.12. (3) The Hormander section number. (4) The statement of Theorem 19.12 requires
nu((a,a')) > 0 and nu((b',b]) > 0; Theorem 19.13 covers one-sided points only for absolute continuity, not for the local bound.

## Version 11: FINAL (2026-12-11 10:45 UTC) — both v11 auditors confirmed revision 1 (PASS, PASS)

Audit 1 (`AUDIT_paper_1_v11.md`) and audit 2 (`AUDIT_paper_2_v11.md`): revision 1 PASS; both rebuilt PDFs byte-identical to the committed one. Final files: `main.tex`
md5 `b126f465c2824a2386b1d59112704d2e`, `main.pdf` md5 `9456fe727c15f655b504576b1f60c050`, 121 pages. Title unchanged. Version 11 adds Section 18 (the thirteenth pass:
every periodic reflectionless measure minimizes its rearrangement energy, satisfies (H1) and has a bounded-density non-atomic part; gap laws; consequences).

## Version 11, revision 1 (coordinator, 2026-12-11 10:40 UTC) (confirmed)

Both v11 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v11.md`, md5 41b001350404c42abf533dd4efb0dd76: F1–F3, F4a–i; audit 2 `AUDIT_paper_2_v11.md`, md5
8a709abbb8ace498a026ef8d4feda0c8: R1–R9); no mathematical error in Section 18. Both decided independently that the two ‡ steps (the periodicity of 𝒱 in the proof of
Lemma potential, the count of the terms in Step 2 of the proof of Lemma periodiccrit) lose their markers, since both checks of the thirteenth pass checked them.
Revision 1 = 13 exact replacements: (1)–(2) the two ‡ removed (R1, R2 = F4a, F4b); (3) §1.13, audit M (R3 ≈ F4c; audit 2's wording); (4) §1.13, blind M: "no statement
or step marked in the tenth version" (F4d); (5) §1.13, the marker history sentence (R4 ≈ F4e; audit 2's wording); (6) the legend rule for later checks (R5, audit 2's
wording, which also covers a ‡ seen by one later check becoming †; used instead of F4f); (7)–(9) the marker sentences at the starts of Sections 16–18 (R6–R8 = F4g–i;
audit 2's wording for Section 18); (10) §1.13: the blind's files include the description of its role (R9); (11) proof of Proposition 18.5: only the part on T_n is
free of (★) (F1); (12) §19.1: |S| > 0 only if the non-atomic part is nonzero (F2); (13) Remark 18.9(b): any two atoms a < b < a+1 (F3). `main.tex` md5
b126f465c2824a2386b1d59112704d2e; `main.pdf` md5 9456fe727c15f655b504576b1f60c050, 121 pages; four passes in `/tmp/refl_v11_rev1_103942`: 0 errors, 0 warnings, 0 boxes,
no '??'.

## Version 11 (draft, awaiting two paper audits)

Written by the version-11 paper writer from v10 FINAL. No git write command was run.

**Files.** `main.tex` md5 `2ee613a5b7ddb88d0444de959476d034` (675489 bytes, 3928 lines); `main.pdf` md5
`1080f5e61fb678cc0b072bd883c96139` (1397186 bytes), **121 pages** (v10: 114). Title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`,
`pdfauthor={Curated by Paata Ivanisvili}` and the single acknowledgment sentence are byte-identical to v10 (checked with grep against the backup).
Old version: as before, no `vN/` directory; v10 is in git history. Backups: `/tmp/refl_v10_backup_v11writer/{main.tex,main.pdf,STATUS.md}`
(md5 `934dcd478bc98261a6501cae65e02b57`, `4c69a685f6f3427589957031d43e88f8`, `cdd10fc027cb2b49237bc9bc36e5b0cc`).

**Build.** Two fresh directories `/tmp/refl_v11_final_{1,2}_*`, four passes each of
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`: 0 errors, 0 warnings,
0 overfull/underfull boxes, no undefined or multiply defined references, no `??` in `pdftotext`; both PDFs byte-identical
(md5 above); `pdfinfo` Author: Curated by Paata Ivanisvili.

**Sources (md5).** `targets/ROLES.md` `75d172d33b685f923181b853a76e43d5`; `constructor_M.md` `616ea16fe2d5df6f7ce838b1105bb0ae`;
`audit_hostile_M.md` `4dab58619b017e2b02997f8b6d5933b9` (VALID WITH FIXES F1–F4); `blind_reconstruction_M.md`
`c7805d1940f97cdd3e1a1f2e60c8263f` (R1–R6 all PROVED); `blind_statements_M.md` `58c79e0767f347f60567d61cd9c522e8`; `AUDIT.md`
`f8286db3f610ae1013441675b11d1485` ("Coordinator's verdict, thirteenth pass": VERIFIED).

**Numbering map** (constructor M item → paper label/number; marker). New Section 18 `sec:periodicall` "Periodic reflectionless measures";
the open-problems section is now Section 19.

| M item | Paper | Marker |
|---|---|---|
| M.0 straddle bounds X, X^± ≤ 𝒲 (= ℰ_ν) everywhere | Lemma 18.1 `lem:straddleall` | none (two-pass) |
| M.1 id minimizes ℐ_ν | Theorem 18.2(a) `thm:idmin` | none |
| M.2 reflectionless ⇔ id minimizes; "Consequently" (F2) | Theorem 18.2(b) + paragraph after it | none |
| M.3 minimizers = T with T − id const ν-a.e. (ν⋆ = ν) | Lemma 18.3 `lem:minimizersall` | none |
| blind R2/R3 route (tangent line, exact identity, straddle deficit) | Remark 18.4 `rem:tangent` | † |
| M.4 discrete approximation (F1 wording) | Proposition 18.5 `prop:discreteall` | none |
| blind R4(a): whole-sequence convergence | Remark 18.6 `rem:wholeseq` | † |
| M.5 PLG(2M/κ_β²), (H1), ν_na ≤ (2M/κ_β²)m₁ | Theorem 18.7 `thm:PLGall` | none |
| M.6′ two-point law; M.6 atom gap law; M.7 complement length | Theorem 18.8(a),(b),(c) `thm:gaplawall` | none |
| M.6′ density bound M/(2κ_β²) (audit) | Remark 18.9(a) `rem:betterconstants` | † |
| R5(c) with 2κ_β² (blind) | Remark 18.9(b) | † |
| 5.1 general periods | Corollary 18.10 `cor:periodicP` | none |
| 5.2 products in ℝ^d, rotated coordinates (F3) | Corollary 18.11 `cor:productperiodic` | none |
| 5.3 (H1-loc), singular part purely atomic | Corollary 18.12 `cor:H1locperiodic` | none |
| 5.4 limits of periodic measures (implication) | Remark 18.13 `rem:periodiclimits` | † |
| 5.5 (non-periodic ingredients) | one descriptive sentence in the (H1-loc) paragraph of §19.1 | — |
| M's numerics | not reported (they check algebra only); stated at the end of Section 18 | — |

**Changes by place.**
- Abstract: the clause "in these examples this mass has a bounded density" is replaced by the periodic statement (variational characterization; (H1);
  weighted hyperplanes isolated by slabs ∝ weight plus a bounded density); the open questions on (H1-loc) and singular mass are qualified "for a
  non-periodic second factor". Growth question unchanged.
- §1 intro (summary paragraph): one clause on the periodic results. §1.10: new last paragraph on Section 18. §1.11: new paragraph on the method with
  credits (F4). §1.12: sentence on the eleventh version; the singular-part and (H1) questions qualified "non-periodic". §1.13: "thirteen passes"; new
  paragraph "Results added in version 11" (audit, blind packet: paper v10, write-ups of passes 10–12, blind reconstructions of passes 11–12, statements;
  all items proved; no marked black boxes; single-pass items listed; history of Remark 16.4(a), Lemma 15.10, the extension after Theorem 17.18);
  markers paragraph now "Sections 11–18" and "versions 4 to 11". §1.14: sentence on Section 18.
- After Theorem S (§1), §1.9 (A′ paragraph and the "(H1) still assumed" paragraph): "(H1) excludes no periodic measure" / "applies to all periodic
  ones" / "Every periodic k-reflectionless measure satisfies (H1); whether every one does is open".
- Lemma 15.10 `lem:unique`: keeps †; ‡ removed from its proof (the transcription was checked by audit M); Fubini step written out; pointer to
  Lemma 18.3. Remark 15.14 `rem:notmin`: "fails for a given reference measure" + the converse holds with the image measure (Theorem 18.2).
  After the proof of Theorem 15.11 (slabs) and in §19.3: boundedness of ρ now from Theorem 18.7 (rests on † Theorem slabs).
- Remark 16.4 `rem:straddlebounds`: (a) first statement unmarked with history ("carried † in versions 9 and 10; now Lemma 18.1"); † kept on the
  derived atom/product/Frostman bounds and on (b); added sentence that the proof of (H1) in Section 18 uses (a) only for minimality.
- After Theorem 16.10 (LG): the continuum gap law holds for every periodic measure (Theorem 18.8).
- After Theorem 17.18 (NSfalse): extension to every minimizer now by Theorem 18.7 (unmarked; Lemma 15.10 † only for "translates").
  Remark 17.19 `rem:gaplawopen` rewritten: the three questions of v10, answered for periodic measures; open for non-periodic ones.
- Section 19: intro; (H1-loc) paragraph (holds for periodic measures; † Remark 18.13; one sentence on where periodicity enters); ninth-version
  paragraph (Theorem 18.7 for all measures of Theorem ND; non-periodic singular question open); (LG) paragraph (continuum form holds, multiple
  κ_β²/2 for the first example since ν([0,1)) = 2); Problem 2 (mixed) discussion (a non-purely-atomic singular example cannot be periodic).
- Bibliography: new [CCELM]; `thebibliography` width label JNRT → CCELM; `\newline` before the DOI of the Carrillo–Figalli–Patacchini entry
  (the wider label created an underfull line there; formatting only).

**Fixes F1–F4.** F1: Proposition 18.5 and its summary say "particles of the exact weights w_j at T_{n_k}(p_j) − c → p_j" (never "the atoms").
F2: wording after Theorem 18.2 exactly as required (class of Theorem ND without (★) = periodic reflectionless with ν_na ≠ 0; dropping
(ν⋆)_na ≠ 0 gives all). F3: Corollary 18.11 states the decomposition for O_#μ and separately for μ (hyperplanes ⟨x,n⟩ = a parallel to L, density
ρ(⟨x,n⟩)), with P = |⟨v,n⟩| (also the blind's sign remark). F4: credits at the end of Section 18 and in §1.11: McCann [Mc], [CCH, Remark 3.4]
crediting [CFP], [CCELM], [Ve, SS] for equal weights, Remark MP(c); novelty claimed only for the periodic (H1)-free statements with atoms and
their consequences, "as far as we can tell, by the literature search of the audit of the thirteenth pass". The unrefereed 2026 preprint
mentioned by the audit is not cited.

**Bibliography verification.** [CCELM] E. A. Carlen, M. C. Carvalho, R. Esposito, J. L. Lebowitz, R. Marra, "Displacement convexity and minimal fronts
at phase boundaries", Arch. Ration. Mech. Anal. 194 (2009), no. 3, 823–847, doi:10.1007/s00205-008-0190-9 — checked against the Crossref record
(published online 2008-11-12, issue 2009-12) and arXiv:0706.0133 (abstract: certain free energy functionals that are not convex in the usual sense
are strictly displacement convex under a natural change of variables; used to show that in certain cases the only critical points are minimizers).
The paper cites it only for this abstract-level claim. No other new reference.

**Markers.** Unmarked (two-pass, per the verdict): Lemma 18.1, Theorem 18.2, Lemma 18.3, Proposition 18.5, Theorems 18.7, 18.8, Corollaries
18.10–18.12, Remark 16.4(a) first statement. † (single pass): Remarks 18.4, 18.6, 18.9(a),(b), 18.13; Lemma 15.10 (general ν⋆) kept.
No new ‡. The two ‡ steps (periodicity of 𝒱 in Lemma 15.1; term count in Step 2 of Lemma 15.4) keep their markers; the text says both
thirteenth-pass checks checked them.

**Items for the paper auditors.** (1) Whether the two ‡ steps in Lemmas 15.1 and 15.4 should now lose their markers (both checks of pass 13
checked them; I kept them and say so in §1.13 and the intro of Section 18). (2) Short consequences recorded in writing and listed in §1.13
as immediate: the multiple κ_β²/2 in the (LG) paragraph of §19.1; boundedness of ρ after Theorem 15.11 and in §19.3; the energy remark in
Remark 15.14; the clause "excludes no periodic measure" after Theorem S. (3) Theorem 18.2's proof transcribes the constructor's Steps 1–5
(convexity, monotone convergence, short arcs, jumps via j^±, conclusion); Remark 18.4 summarizes the blind's identity (pairs at distance ½
handled by the phrase "an arc ... that is short for the identity"). (4) The abstract was shortened to fit page 1 (overfull vbox otherwise).

**Code.** No script copied into `code/`: M's numerics (code_M, code_hostile_M, code_blind_M) only check algebraic identities and are not cited.

## Version 10: FINAL (2026-12-11 09:20 UTC) — both v10 auditors confirmed revision 2 (PASS, PASS)

Audit 1 (`AUDIT_paper_1_v10.md`): revision 1 FAIL with one stray comma, revision 2 PASS. Audit 2 (`AUDIT_paper_2_v10.md`): revision 1 PASS, revision 2 PASS. Both rebuilt
PDFs byte-identical to the committed one. Final files: `main.tex` md5 `934dcd478bc98261a6501cae65e02b57`, `main.pdf` md5 `4c69a685f6f3427589957031d43e88f8`,
114 pages. Title unchanged. Version 10 adds Section 17 (the twelfth pass: the gap law for all discrete periodic equilibria; Theorem 17.18: (NS) fails under (H1)).

## Version 10, revision 2 (coordinator, 2026-12-11 09:15 UTC) (confirmed)

Confirmations of revision 1: audit 1 FAIL with one remaining fix (a stray comma before the parenthesis in §1.10, left by change (9)); audit 2 PASS. Revision 2 = audit 1's
fix verbatim (1 replacement). `main.tex` md5 934dcd478bc98261a6501cae65e02b57; `main.pdf` md5 4c69a685f6f3427589957031d43e88f8, 114 pages; four clean passes.

## Version 10, revision 1 (coordinator, 2026-12-11 09:02 UTC) (audit 1: one comma; audit 2: PASS)

Both v10 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v10.md`, md5 fc98ec8b695592cb236aa72a4a044946: F1–F7; audit 2 `AUDIT_paper_2_v10.md`, md5
7b159ce8735991970e8e4e10555d98de: R1a–f, R2–R5); no mathematical error in Section 17. Revision 1 = 13 exact replacements: (1)–(3) † on Lemma 17.2 (comparison
principle), Corollary 17.3 (pinned barriers), Lemma 17.11 (two rows) (F1–F3 = R1a–c); (4) §1.13: the two-pass and single-pass lists (R1d = F4; audit 2's wording, which
moves the three tools into the single-pass list and explains why the results proved with them carry no marker); (5) after Corollary 17.4: both checks confirmed the
statements, by different proofs (F5 = R1e; audit 1's wording); (6) §1.10: the comparison principle split off and marked (F6 = R1f; audit 1's wording); (7) abstract: "each
gap, divided by the period, …" (F7); (8) Remark 17.19: the continuum gap law normalized as κ_β²ν({a})/M⋆ (R2; the old bound was false numerically); (9)–(10) † on the
sharpness of κ_β in §1.10 and in the novelty paragraph (R3); (11) §1.13: the audit recomputed the worst and a sample of the suspicious values (R4); (12)–(13) ‡ on the
extension of Theorem 17.18 to every minimizer, and §1.13 lists it (R5). `main.tex` md5 876f828f23c7676eb7471dbf3188748c; `main.pdf` md5
de6c77b2fe9338d1571cd9f06a1e9184, 114 pages; four passes in `/tmp/refl_v10_rev1_090137`: 0 errors, 0 warnings, 0 boxes, no '??'.

## Version 10 (draft, awaiting two paper audits)

- Written by the paper writer (2026-12-11, finished 08:35 UTC) from the twelfth-pass sources below; **not audited**. It incorporates the
  coordinator's verdict on the twelfth pass (VERIFIED; `AUDIT.md`, "Coordinator's verdict, twelfth pass"): (NS) under (H1) is FALSE.
  New Section 17 (`sec:gaplaw`), between Section 16 and the open problems, which become Section 18.
- Files: `main.tex` md5 `49c5e905f8ab0be936400ea15d3c1428` (634,203 bytes, 3,750 lines); `main.pdf` md5 `bbb52d39d1e56129b34311b9dc88a8db`
  (1,337,866 bytes), **114 pp.** (pdfinfo; v9: 104 pp.).
- v9 backups taken before editing (v9 = git `HEAD` + this STATUS): `/tmp/refl_v9_backup_v10writer/main.tex` (md5
  `14af7aba30ed65835be1b215b6092b0b`), `main.pdf` (md5 `a9ae7f5b94144cefa2c37400e93284ae`), `STATUS.md` (md5 `3421d6ad056821cdcb8d682cfaf2a704`).
  No `v9/` directory; git history holds v9.
- Title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}` and the single acknowledgment sentence
  are unchanged (the four lines compared with the v9 backup). No other company/product/model names, no e-mails; all URLs are doi.org links.
  No git write command was run.

Sources (in `targets/reflectionless-products/` unless noted; md5s recomputed):

| file | md5 |
|---|---|
| `constructor_L.md` | `e5ae943f8474870a8acc080cf204470b` |
| `audit_hostile_L.md` | `8433fcf1afe209833f4c948000dd57d2` |
| `blind_reconstruction_L.md` | `c0f08d57acf7e56b23b23ad127ede0d0` |
| `blind_statements_L.md` | `326b4d42706124cb0d361064cccd8ef9` |
| `AUDIT.md` (twelfth-pass verdict) | `4ecd976c48c2bec0c8a7b5415bfae609` |
| `targets/ROLES.md` | `75d172d33b685f923181b853a76e43d5` |

Numbering map (Section 17; markers per the verdict: two-pass = L.1, L.1b, R2(a); L.2/R1; L.3/R2(b); L.H1, L.H/R3; L.9/R4; L.10, L.10′/R5;
L.11/R6; single pass = L.4, L.1c/L.1d as stated, the blind's stronger forms of R2(b) and R4):

| write-up item | paper | marker |
|---|---|---|
| Lemma 1.1 (equilibria = k-reflectionless configurations; discrete minimizers) | Lemma 17.1 `lem:equilibria` | none |
| L.1 comparison principle | Lemma 17.2 `lem:comparison` (§17.1) | none |
| L.1a pinned barriers | Corollary 17.3 `cor:barrier` | none (see items for the auditors) |
| L.1b uniqueness | Corollary 17.4 `cor:uniqueness` | none; credits [GK] |
| L.1c reflection | Corollary 17.5 `cor:reflection` | † |
| L.1d merge stability | Corollary 17.6 `cor:mergestab` | † |
| L.2 one-sided Riemann inequality | Lemma 17.7 `lem:riemann` (§17.2) | none; paragraph after it (sharpness; blind's route) † |
| L.3 merging lemma | Lemma 17.8 `lem:merging` (§17.3) | none; paragraph after it (blind's route; one atom = L.4) † |
| harmonic measure η | (17.9) `eq:harmonic` (§17.4) | — |
| L.H1 log-convexity | Lemma 17.10 `lem:logconvex` | none |
| L.H2 two rows | Lemma 17.11 `lem:tworows` | none |
| L.H (HM) | Theorem 17.12 `thm:HM` | none |
| blind's four-point argument | Remark 17.13 `rem:fourpoint` | † |
| L.9 merging never shrinks other gaps | Theorem 17.14 `thm:stretch` (§17.5) | none |
| blind's strict form of R4 (incl. adjacent gaps) | Remark 17.15 `rem:stretchstrong` | † |
| L.10 gap theorem | Theorem 17.16 `thm:gap` (§17.6) | none |
| L.10′ (DG_{2κ_β²}) for all weights | Corollary 17.17 `cor:DG` | none |
| L.11 (NS) fails under (H1); example | Theorem 17.18 `thm:NSfalse` (§17.7) + example paragraph | none; extension to every minimizer via Lemma `unique` †; R^d consequence via Theorem A ‡ |
| §11 "What remains" | Remark 17.19 `rem:gaplawopen` | none |
| §10 numerics + audit numerics + blind's 4.0 | Remark 17.20 `rem:gaplawnum` | [numerical] |

Other renumbering: old Section 17 → 18 (§§18.1–18.3; Lemmas `freefield`, `poly`, `slabatom` and the equations become 18.x); Problems and the
conjecture keep their own counters; new numerics item (u).

Changes by place: abstract (gap law; (H1) examples with mass on the two-sided accumulation hyperplanes, bounded density; the answered question
replaced by "whether the mass on these hyperplanes can be singular"); §1.8 sentence on ν(A′) under (H1); §1.10 (NS) sentence after Theorem ND,
end of the Section 16 paragraph, new Section 17 paragraph (with the displayed gap law); §1.11 new method/credit/novelty paragraph; §1.12
tenth-version sentence and the rewritten open list; §1.13 "twelve passes", "tenth, eleventh and twelfth", new "Results added in version 10"
paragraph (audit, blind, two-pass/one-check lists, ‡ for the R^d consequence), version-8 record ("(NS) under (H1), which was then open, is
refuted by Theorem NSfalse"), Markers paragraph "Sections gaps–gaplaw", "versions 4 to 10"; §1.14 Section 17 sentence; §15 sentence after
Corollary structureH1free ("and it is false"); Section 16 intro (pointer, results kept as in v9), after Theorem 16.12 (hypothesis holds by
Corollary 17.17, (LG) by Theorem 17.16), Remark 16.15 (the other route), Remark 16.16 (proved with 2κ_β²); Section 18: intro ((NS) false in both
forms, kept for reference; open = (H1-loc) and singular non-atomic part), (NS) discussion, (H1-loc) paragraph, the two ninth-version questions
answered, (LG) statement kept with "It holds with κ = 2κ_β² by Theorem 17.16", Problem mixed discussion, numerics intro and item (u).
`grep` for "remains open", "is open", "would refute", "would give a counterexample", "holds numerically", "missing input", "no proof": no
sentence says (NS) under (H1) or (LG) is open.

Hostile-audit fixes as applied: (1) Lemmas 16.5–16.8 and Theorem 16.12 used as verified (no "under audit"); (2) proof of Theorem 17.14, step (d):
the merged particle may lie in a coincidence block; an end point of the block other than it is moved, energy change −wδ^{1−β}/(1−β)+O(δ);
(3) step (b): pairs with difference near 1 via 𝒱(1−δ)=𝒱(δ); (4) [GK] credited at Lemma 17.2/Corollary 17.4, and Theorem `discreteunique` (†,
real-analyticity) noted as no longer needed for uniqueness; (5) Remark 17.20: double-precision (HM) values unreliable for widths ≲10⁻³ and weight
ranges ≳e^{±10} (apparent violations up to +1.43), all rechecked cases negative at 40–80 digits, the n = 173 case not rechecked.

Bibliography: no new entries ([GK] was already in v9). The audit's literature (Chebyshev systems, log-convex equilibrium densities,
Markov/Stieltjes monotonicity, circular Riesz gases) is described in the novelty paragraph without citation.

Items for the auditors: (a) Corollary 17.3 (L.1a) and Lemmas 17.2, 17.11 are unmarked as parts of the two-pass statements they serve (the verdict
names only L.4 and L.1c/L.1d as single pass); (b) the verdict's "stronger form of R2(b)": the blind's proof uses only the gap on one side, as the
write-up's L.3 already does, so the paper presents it as another route (†), not as a stronger statement; (c) the intro marker sentence of
Section 17 mirrors Section 16 (‡ steps in the proofs of Lemmas `potential` and `periodiccrit`; the periodicity of 𝒱 is used in Theorem 17.14(b));
(d) the R^d paragraph after Theorem 17.18 and its §1.10 summary are marked ‡ (Theorem A is not mentioned in the sources); (e)
`code_L/logconvex_check.txt` has no script and is neither copied nor cited.

Code: 16 files copied byte-identically (`cmp`) from `code_L/` to `code/` (no name collisions; now 153 files; 72 KB). The four scripts with
`sys.path.insert(0, "../code_J")` find `qmin.py` (already in `code/`, md5 `343c719f9f8bdd762037efd2f67a83b8`, identical to `code_J`'s).

| file | md5 |
|---|---|
| `adjacent_atoms.py` / `.txt` | `2f988be053d64fafe75197256a79fe93` / `f9b8397069bf3affae610db8d3d05a54` |
| `check_L2.py` / `.txt` | `d0e2381df49410f78fb776a0bf01bb6d` / `f630b2eff3020af1a113b16c4b457b19` |
| `hm_check2.py` / `.txt` | `dc83bea11cedcb629d71b7c28f3f46d5` / `ccdae8f5076bfaa249cda1701c84db14` |
| `hm_check3.py` / `.txt` | `016111e97f6afc587af7001f6f05f5f5` / `19d426103ed5ecd9db1a7677c1c38d89` |
| `hm_check4.py` / `.txt` | `6f300e5741c75df553fa3b7167ee0835` / `e557562488cb115520a48c08164de58b` |
| `hm_test.py` / `.txt` | `9e17fcb1eca890fa413bc8b1d2fcfbf3` / `61c4bc078e3afb658879f739e6cccbde` |
| `med_adversarial.py` / `.txt` | `03b8dab22973b9ebb3242bff27013f8c` / `be026c5e9ae72b5f23b843c462cfc5e6` |
| `stretch_test.py` / `.txt` | `93f42e0099f45063949390b045592b2d` / `5a05affdaf5b45b8ef20c0cf5178f448` |

`check_L2.txt` and `adjacent_atoms.txt` each contain one RuntimeWarning line of `qmin.py` with an absolute path.

Rerun: `check_L2.py` in `/tmp/refl_v10_rerun` (`OMP/OPENBLAS/MKL_NUM_THREADS=2 nice -n 10`), exit 0; stdout byte-identical to `check_L2.txt` with
its two warning lines removed (the warning went to stderr).

Build: fresh `/tmp/refl_v10_build_e_1796978055`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex
-interaction=nonstopmode -halt-on-error main.tex`: 0 errors, 0 warnings, 0 overfull or underfull boxes, 0 undefined references, 0 multiply
defined labels, no '??' in pdftotext output; Author 'Curated by Paata Ivanisvili', Creator and Producer empty. A second fresh four-pass build
(`/tmp/refl_v10_build_f_*`) gave the same PDF md5 `bbb52d39d1e56129b34311b9dc88a8db`.

## Version 9: FINAL (2026-12-11 07:56 UTC) — both v9 auditors confirmed revision 2 (PASS, PASS)

Audit 1 (`AUDIT_paper_1_v9.md`): revision 1 FAIL with one fix (the Theorem IP* marker), revision 2 PASS. Audit 2 (`AUDIT_paper_2_v9.md`): revision 1 PASS, revision 2
PASS. Both rebuilt PDFs byte-identical to the committed one. Final files: `main.tex` md5 `14af7aba30ed65835be1b215b6092b0b`, `main.pdf` md5
`a9ae7f5b94144cefa2c37400e93284ae`, 104 pages. Title unchanged. Version 9 adds Section 16 (the eleventh pass: the reduction of (NS) under (H1) to the gap law (LG)).

## Version 9, revision 2 (coordinator, 2026-12-11 07:50 UTC) (confirmed)

Confirmations of revision 1: audit 1 FAIL with one remaining fix (the marker sentence at the start of Section 16 must also mention the ‡ consequence of Theorem IP*
in R^d, which Section 16 does not use; `AUDIT_paper_1_v9.md` md5 007e7cc22323877180a6b10e7424c5f4); audit 2 PASS, with one optional note (§1.12 still says the ninth
version "reduces" (NS) under (H1) to (LG); `AUDIT_paper_2_v9.md` md5 7cec611d31ae0426e323ba2319f2cd89). Revision 2 = 2 exact replacements: (1) audit 1's fix verbatim;
(2) §1.12: "The ninth version shows that the gap law (LG) for finite periodic configurations, which it does not prove, would imply that the first example after
Theorem ND satisfies (H1), and so would refute the statement (NS) under (H1) (Theorem LG)." `main.tex` md5 14af7aba30ed65835be1b215b6092b0b; `main.pdf` md5
a9ae7f5b94144cefa2c37400e93284ae, 104 pages; four passes in `/tmp/refl_v9_rev2_075006`: 0 errors, 0 warnings, 0 boxes, no '??'.

## Version 9, revision 1 (coordinator, 2026-12-11 07:42 UTC) (audit 1: one more fix; audit 2: PASS)

Both v9 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v9.md`, md5 20e311e48f87839773c9a5c75ef651dc: R1–R6; audit 2 `AUDIT_paper_2_v9.md`, md5
f3a8689f66f3dffef77ac8b4d4b5fd94: R1–R4, optional O1–O8); no mathematical error. Revision 1 = 11 exact replacements: (1) Lemma 16.14: the case γ_r > 1/8 (a2 R1);
(2) §1.10: the weights add up to 1 per period (a2 R2); (3) Remark 16.16: the four equal-weight random trials (a2 R3 = a1 R3; a2's wording); (4) start of Section 16:
the two ‡ steps in the proofs of Lemmas potential and periodiccrit (a2 R4 = a1 R5; a2's wording, since the periodicity of 𝒱 is used in the energy convergence);
(5)–(6) Remark 16.16 and item (t): "two of the particles T_n(x_{n,i})" (a1 R1, R2); (7) [GK]: strictly decreasing force (a1 R4); (8) item (t): nine output files
with one warning (a1 R6); (9)–(11) "reduces to" replaced by "would follow from" / "would refute" / "would give a counterexample" in the abstract, after Theorem 16.12
and in §17.1 (a2 O4, adopted to avoid reading the reduction as an equivalence). `main.tex` md5 406947e832a21335098b69f51776fc7e; `main.pdf` md5
2021ad24032d39e8b0f1e29b491a9ea6, 104 pages; four pdflatex passes with SOURCE_DATE_EPOCH=1796791200 in `/tmp/refl_v9_rev1_074155`: 0 errors, 0 warnings, 0 boxes,
no '??'; Author 'Curated by Paata Ivanisvili'.

## Version 9 (draft, awaiting two paper audits)

- Written by the paper writer (2026-12-11, about 07:00–07:20 UTC) from the eleventh-pass sources below; **not audited**. It incorporates the
  coordinator's verdict on the eleventh pass (VERIFIED; `AUDIT.md`, "Coordinator's verdict, eleventh pass", 06:58 UTC): (NS) under (H1) is
  reduced to the finite-dimensional inequality (LG_κ), which is not proved.
- Files: `main.tex` md5 `96d2667b5eac08bb5d11b8e1480d7d2e` (579,672 bytes, 3,494 lines); `main.pdf` md5 `1f9dc0bdec5cccb2bca67929e03a1608`
  (1,251,906 bytes), **104 pp.** (pdfinfo; v8: 96 pp.).
- v8 backups taken before editing (v8 = git `HEAD`): `/tmp/refl_v8_backup_20261211_065635/main.tex` (md5 `120da43e1c13a64baec3fbc57989d51e`),
  `main.pdf` (md5 `8432fafd3b58da2edcd70af9f147d24b`), `STATUS.md` (md5 `0886a316f719ba41aaf0d980da920f08`). No `v8/` directory was created:
  the paper directory never kept old versions that way, and git history holds v8.
- Title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}` and the single acknowledgment sentence
  are unchanged (checked by diff against git `HEAD`; only their line numbers moved by 2, because of two new macro lines). No other
  company/product/model names, no e-mails; all URLs are doi.org links. No git write command was run.

### Sources

| Source | md5 | Used for |
|---|---|---|
| `targets/reflectionless-products/AUDIT.md` (eleventh pass and coordinator's verdict, lines 382–end) | `6cc370961d2ee32f79c39f6c69ef33f6` | verdict; what is two-pass, what is †; fixes F1–F7 |
| `targets/reflectionless-products/constructor_K.md` | `656e678aaf69a76ef7e8c8c0dfb7578f` | K.1, K.2, K.3, K.6(b), K.7, K.8, K.9′, K.9 failure, K.10, model problem, numerics |
| `targets/reflectionless-products/audit_hostile_K.md` | `509a0dd91708703ca29f04d3f5839644` | F1–F7, jump formula (consistency remark), what it checked, its reproduction, literature |
| `targets/reflectionless-products/blind_reconstruction_K.md` | `08f8c11dae8a142f9ce7c098d69dd541` | proofs of R1, R2 (incl. continuous mapping lemma), R5 (b)⇒(c), ρ_2 ≥ ρ_β; stronger R3; 450-config remark |
| `targets/reflectionless-products/blind_statements_K.md` | `03895627b11309cecee83d58cb6b94f1` | what the blind was given (R1–R5, R6 optional) and its packet |
| `targets/reflectionless-products/code_K/` (24 files) | see table below | item (t), Remark 16.16 |
| `targets/ROLES.md` | `75d172d33b685f923181b853a76e43d5` | writing rules |

### Numbering map (constructor K item → paper label, v9 number)

| K item | paper | marker |
|---|---|---|
| straddle function X_ν, energy 𝒲_ν | eq. (16.1) `eq:straddleX`; 𝒲_ν is renamed `\cE_\nu` (𝓔_ν), since `\cW` already denotes a class of functions in §14 | — |
| K.1 (straddle characterization) | Proposition 16.2 `prop:straddlechar`, with (16.3) `eq:PiX` (Π_ν(G) = ∫G′X_ν) | none; the jump formula after it (audit's consistency remark) † |
| K.2 (upper bounds from X ≤ 𝓔) | Remark 16.4(a) `rem:straddlebounds` (statements only, with the F1 restrictions r ≤ 1/8, \|I\| ≤ 1/16) | † |
| K.3 (Cantor obstruction) | Remark 16.4(b) | † |
| K.4 (PLG ⟹ (H1), ν_na ≤ M m₁) | Lemma 16.5 `lem:PLG` (blind's proof; credit [Ma, Chapters 2 and 8]) | none |
| blind's continuous mapping lemma | Lemma 16.6 `lem:contmap` (blind's proof; the same u.s.c.-envelope argument is Step B of K.5, checked by the audit) | none |
| K.5 / R2(a) | Lemma 16.7 `lem:discreteapprox` (blind's proof) | none |
| K.5′ / R2(b) | Lemma 16.8 `lem:PLGlimit` (blind's proof) | none |
| gap balance (5.1) | eq. (16.9) `eq:gapbalance` | none |
| K.7 / R3 (λ ≥ 1/(1+m)) | Lemma 16.10 `lem:DMP` (constructor's proof; credit [GK]) | none |
| stronger R3 (λ = 1, blind only) | Remark 16.11 `rem:DMPstrong` (proof idea of the blind) | † |
| K.6 + K.8 / R4(a),(b) | Theorem 16.12 `thm:LG`; (LG_κ) = tagged display `eq:LG` | none |
| §6 "continuum form of PLG" (hostile only) | sentence "Conversely, …" after Theorem 16.12 | † |
| K.6(b) (punctured energies) | Remark 16.13 `rem:punctured` | † |
| K.9′ / R6 (odd multiples W = (2p−1)m) | Lemma 16.14 `lem:atomgap` (constructor's proof; blind's ρ_β = (1−β)(1−7^{−β})2^{β−1} and its proof) | none, except the value of ρ_β † (the write-up's constant c_β/(2^{2−β}/(1−β)+2C_0) differs; the audit checked that one) |
| K.9′ for all multiples (F6) | paragraph after the proof of Lemma 16.14 | † |
| circularity, K.9 packing failure, depletion, model problem | Remark 16.15 `rem:circular` | the small-γ limit of ρ_2 and the packing failure † |
| K.10 and the K.8 runs | Remark 16.16 `rem:LGnum`; item (t) of §17.3 | [numerical] |
| (LG) as an open statement | §17.1, after the paragraph "Two questions about the measures of Theorem ND…" (unnumbered, in the style of (NS) and (H1-loc)) | its numerical sentence [numerical] |

Other renumbering: the old Section 16 (open problems) is now Section 17; §§16.1–16.3 → §§17.1–17.3; Lemma 16.2, Remark 16.3, Lemma 16.4
(`lem:freefield`, `rem:poly`, `lem:slabatom`) and all equations (16.x) of the old Section 16 → 17.x. Problems and the conjecture keep their
numbers (own counters). Sections 1–15 are not renumbered.

### Changes by place

1. Preamble: macros `\cE` (𝓔) and `\TT` (𝕋).
2. Abstract: one sentence after "…a slab that carries a continuous density." (the reduction to a linear gap bound in finite periodic
   configurations, which holds numerically; constant stress and discrete maximum principle).
3. §1.10: new closing paragraph on Section 16 (Proposition 16.2, Lemma 16.7, Theorem 16.12, Lemma 16.10, Remark 16.16, (LG) in §17.1).
4. §1.11: new closing paragraph (method; credits [IK], [GK], [Ma]; which parts follow the write-up and which the blind; novelty per the audit's
   literature search).
5. §1.12: one sentence on the ninth version; in the list of open questions, "(… and with it, it can if the gap law (LG_κ) holds, by Theorem 16.12)".
6. §1.13: "There were eleven passes … the tenth and eleventh passes are described below"; new paragraph "Results added in version 9" (audit:
   no fatal error, VALID WITH FIXES, what it checked, F1, F3–F7 as applied, F2 not applicable; blind: R1–R6 with its isolated packet — paper v8,
   write-up of the tenth pass and its programs, the statements, its role; did not see constructor_K, code_K, the audit, AUDIT.md or the notes —
   all proved, R3 stronger; what is two-pass and what is checked by at most one check). Markers paragraph: Sections gaps–LG, versions 4 to 9.
7. §1.14: one sentence on Section 16.
8. New Section 16 "A reduction of (NS) under the energy condition" (§§16.1–16.5, pp. 86–93), inserted before the open-problems section.
9. Section 17 intro: "after the ninth version"; (LG) concerns finite configurations and would refute (NS).
10. §17.1: in the (NS) discussion, "Theorem 16.12 reduces the existence of a counterexample to the statement (LG) below, which holds
    numerically"; after "Two questions…": lead-in, the statement (LG) (gap ≥ κ(c+c′)/(2M_n) next to particles heavier than 2^{−n},
    M_n = 2 − 2^{−n}), and its consequences ((NS) false; ν_na absolutely continuous with bounded density, |S| > 0, so (O1) answered for this
    measure; Lemma 16.10 makes (LG) the only missing input; numerics; circularity; continuum form).
11. §17.3: the intro sentence mentions item (t); new item (t) (eight scripts and sixteen outputs; the rerun).
12. Bibliography: [GK] and [IK] added (see verification below). [Ma] was already present.
13. `code/`: the 24 files of `code_K/` copied byte-identically (`cmp` clean; 113 → 137 files; all < 1 MB). `qmin.py` was already present and is
    identical to `code_J/qmin.py` (md5 `343c719f9f8bdd762037efd2f67a83b8`); the scripts insert `../code_J` into `sys.path`, which does not exist
    under `code/`, but Python also searches the script's own directory, where `qmin.py` is, so they run unchanged.

### Fixes F1–F7 of the hostile audit K (as applied)

F1: Remark 16.4(a) states the product bound for 0 < r ≤ 1/8 and the Frostman bound for |I| ≤ 1/16. F2: concerns K.2(f)(ii), which is not
reproduced (§1.13 says "one further fix concerns a bound of the write-up that is not reproduced here"). F3: Remark 16.4(b) speaks of arguments
that use only an upper bound for the straddle function. F4: Theorem 16.12(a) concerns ν = T_#ν⋆ for the limit minimizer T, which has properties
(i)–(v) of Theorem ND (the proof explains why Theorem ND holds for every minimizer). F5: Remark 16.16 says the minimum is attained at a gap
between the atom of weight 1/2, at r₁ = 0, and a particle of weight 2^{−n} (checked: the `(atoms 0,1)`/`(atoms 1,0)` labels of `k8_test.py` are
kinds, 0 = medium, 1 = r₁). F6: Lemma 16.14 for odd multiples; the general form (2 − m/μ_r) as a † paragraph. F7: [IK] credited for
Proposition 16.2, [GK] for Lemma 16.10, [Ma] for Lemma 16.5 (stated as standard).

### Bibliography verification

- [IK] J. H. Irving and J. G. Kirkwood, "The statistical mechanical theory of transport processes. IV. The equations of hydrodynamics",
  J. Chem. Phys. 18 (1950), no. 6, 817–829, doi:10.1063/1.1747782 — verified against the Crossref record of the publisher (AIP Publishing).
- [GK] A. Georgakopoulos and M. N. Kolountzakis, "On particles in equilibrium on the real line", Proc. Amer. Math. Soc. 145 (2017), no. 8,
  3501–3511, doi:10.1090/proc/13492 — verified against the Crossref record (AMS; published online 2017-02-15) and arXiv:1604.01649v1
  (abstract: equilibria of identical particles with a distance-dependent repelling force are arithmetic progressions on the circle, and on
  the line if the maximal or minimal gap is finite/positive and attained). No theorem numbers of [GK] are cited (not verified).
- [Ma] (existing): the chapter citation "Chapters 2 and 8" for Lemma 16.5. Crossref chapter DOIs of the book confirm Chapter 8 = "Energies,
  capacities and subsets of finite measure" (pp. 109–125) and Chapter 1 = "General measure theory"; Chapter 2 = "Covering and
  differentiation" is inferred from the sequence of chapter records, not read directly. Auditors may want to confirm.
- The 2023 survey mentioned by the audit's literature search is not cited.

### Items for the auditors

1. Proposition 16.2, (a)⇒(b): uses Steps 1–3 of the proof of Lemma 15.4 with the hat function χ (periodization G − c); the audit's "most
   dangerous step 3".
2. Lemma 16.6 is stated with E a Borel set of full λ-measure and continuous convergence at points of E; the proof is the blind's.
3. Lemma 16.10: the bound φ ≤ λ(1−m)/2 ≤ h_γ uses λ ≤ 1 (mean ratio 1); the domain of τ_γ is the open interval (0, 1−γ) (τ_γ(0) would be
   −Φ₁(γ) with the convention Φ₁(0) = 0; all arguments used are positive).
4. Theorem 16.12(a) is stated for an arbitrary choice of non-atoms x_{n,i} ∈ I_{n,i} and an arbitrary enumeration of the atoms; (b) uses
   r₁ = 0 nowhere (the numerics use the enumeration 0, 1/2, 1/3, 2/3, 1/4, …).
5. Lemma 16.14: the first statement is derived from the second by the reflection t ↦ −t and the case split of the write-up; the second
   statement is R6 (with the hypothesis "every other gap has ratio ≥ λ′" made explicit). The value of ρ_β is the blind's (†).
6. Remark 16.16: all numbers were rechecked against the stored outputs (n = 8–11 minima; max field residual 3.5e-10, ≤ 9.6e-12 for n ≥ 3;
   medium minimum 1.0081; PLG constants 2.128, 2.374, 2.853, 2.964; punctured energies 2.1689, 2.1874, 2.2003, 2.2094 for β = 0.5; the
   excluded run of `dg_test2_random.txt`/`dg_refine_random.txt`; `dg_refine_atom.txt` extrapolations; `dgmin_test.txt` 0.9749;
   adversarial minima 0.868, 0.768, 0.741).
7. No ‡ marker was needed in the new material: the connecting steps added in writing (normalization of the weights, the reflection, the
   distinctness of the x_{n,i} modulo 1, Theorem ND for every minimizer, which is the blind's R4.1 observation) are routine or come from
   one of the two checks; auditors may disagree.

### Code added (`code/`, byte-identical to `code_K/`)

| file | md5 |
|---|---|
| `k8_test.py` | `9d27d89b8c82109fbe98cb8b46992fa2` |
| `k8_test_b0.2.txt` | `12361ca828eac703d40b1eadc0dd05d3` |
| `k8_test_b0.5.txt` | `ba67ac2c2411a153be39d27435a094be` |
| `k8_test_b0.9.txt` | `9b1a9337eb70a2a79a8c84e8bbe71cd4` |
| `k8_test_b0.97.txt` | `7287b4dac3473f98e0fcbbcb562a8e15` |
| `dg_test.py` | `86f1a314b96b3a32759b886ce696f0ee` |
| `dg_test_run1.txt` | `e48fe1b098851993f661f30e9da0cb0a` |
| `dg_test2.py` | `ab76a49003ff3d8aede60fcc0af295b2` |
| `dg_test2_heavy.txt` | `02eb826b77c4a5211cf776b36fb987e2` |
| `dg_test2_random.txt` | `0df84990640846708b0d4ff3fb948c72` |
| `dg_test2_cantor.txt` | `e779f1cabb0bd34850246ffa5fd49e3f` |
| `dg_refine.py` | `31de06048d0b62ece953fe23fb8fb5a3` |
| `dg_refine_atom.txt` | `44b8177e638335408df0b0c36813f153` |
| `dg_refine_random.txt` | `5e770bf6eef06e800e27157165b533fd` |
| `check_medium.py` | `a80159d50d2350ae56b6539c381fa074` |
| `check_medium.txt` | `874760cb8501e2fa2ed21207be035566` |
| `dgmin_test.py` | `80244b8faeeab759abb308d13b64018b` |
| `dgmin_test.txt` | `8036883b895c6a3c54d360b39a2c05a5` |
| `dg_adversarial.py` | `7bae05286efce815d9129529243678e0` |
| `dg_adv_b05_n8.txt` | `14d2f0c4e1b928bebcbb91acc1b8c8a0` |
| `dg_adv_b09_n8.txt` | `7313157cabc7d4d08c8211c11b38fdb4` |
| `dg_adv_b09_n14.txt` | `20f6a4a94e3f2563b81cfeeb7a8bac45` |
| `k9p_check.py` | `ada8785a712609545f6e75113e899dbe` |
| `k9p_check.txt` | `527a8dd4a1ddbaad15dccbbf317fb0c4` |

Rerun (nice 10, ≤ 2 threads): copies of `qmin.py` (from `code/`), `k8_test.py`, `dg_test.py`, `dg_refine.py` in `/tmp/refl_v9_rerun`;
`python3 k8_test.py 0.5 11` (under one second) reproduced `k8_test_b0.5.txt` byte for byte (stdout; one RuntimeWarning of `qmin.py` on
stderr, as in the stored `dg_refine_*.txt` files). The other scripts were not rerun.

### Build

Fresh directory `/tmp/refl_v9_build6_*` (path in `/tmp/refl_v9_work/builddir`), four passes of
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`: 0 errors, 0 warnings,
0 overfull or underfull boxes, 0 undefined references, 0 multiply defined labels, no '??' in `pdftotext` output; Author 'Curated by Paata
Ivanisvili', Creator and Producer empty; 104 pages. `main.pdf` copied back; `main.tex` in the build directory is byte-identical to the paper's.

## Version 8: FINAL (2026-12-11 05:36 UTC) — both v8 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v8.md`): PASS — R1–R3 and O1 verbatim, R4 and R5 in the other auditor's wording correct; the 10 changes on 7 lines match the
list; the rebuilt PDF byte-identical. Audit 2 confirmation (`AUDIT_paper_2_v8.md`): PASS — F1–F6 verbatim; the other four replacements correct (the exact Λ_m checked
against Step 2); the rebuilt PDF byte-identical. Final files: `main.tex` md5 `120da43e1c13a64baec3fbc57989d51e`, `main.pdf` md5 `8432fafd3b58da2edcd70af9f147d24b`,
96 pages. Title unchanged.

## Version 8, revision 1 (coordinator, 2026-12-11 05:29 UTC) (confirmed)

Both v8 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v8.md`, md5 d1e00cc6d7e95a62af60c727eb90af26: R1–R5, optional O1–O8; audit 2 `AUDIT_paper_2_v8.md`,
md5 b429b09644880ea5b50dfb842ac97d84: F1–F6, optional suggestions); no mathematical error. Revision 1 = 10 exact replacements: (1) §1.13: the blind's packet was the
audit record up to the ninth pass, with the summaries of the unaudited eighth and ninth passes but none of their write-ups (a1 R1); (2) §1.13: Theorem A among the
blind's black boxes (a1 R2); (3) §1.13: fix F4 described correctly (a1 R3); (4) after Lemma 14.26: the decomposition holds iff ν(A″) = 0, with or without (H1); (NS)
asserts this under (H1) (a1 R4 = a2 F1; a2's wording); (5) abstract: the scope of (H1-loc) as in v7 (a2 F2); (6) §16.1: what a measure of Theorem ND would answer
(a2 F3); (7)–(8) the gaps next to heavy atoms increase with the weight (a2 F4, F5); (9) item (s): what the finite-level runs reproduce (a1 R5 = a2 F6; a2's wording);
(10) ‡ Step 2 of Lemma 15.4: Λ_m stated exactly (a1 O1). Not adopted: the remaining optional suggestions (no change of content). `main.tex` md5
120da43e1c13a64baec3fbc57989d51e; `main.pdf` md5 8432fafd3b58da2edcd70af9f147d24b, 96 pages; four pdflatex passes with SOURCE_DATE_EPOCH=1796791200 in
`/tmp/refl_v8_rev1_052830`: 0 errors, 0 warnings, 0 overfull or underfull boxes, no '??'; Author 'Curated by Paata Ivanisvili', Creator and Producer empty.

## Version 8: written, not yet audited (2026-12-10, paper writer)

- Written by the paper writer from the tenth-pass sources below; **not audited**. It incorporates the coordinator's verdict on the tenth
  pass (VERIFIED; `AUDIT.md`, "Coordinator's verdict, tenth pass"): statement (NS) without (H1) is false. The eighth and ninth passes
  (unaudited) are not used; the paper only says, in §1.13, that there were ten passes and that the eighth and ninth were not audited and
  are not used.
- Files: `main.tex` md5 `c2aa5bf7b15e9ca65f338ca1a5cf8ab4` (526,308 bytes, 3,283 lines); `main.pdf` md5 `29727609c0fdf8047ec036c6fef87afa`
  (1,169,360 bytes), **96 pp.** (pdfinfo; v7: 86 pp.).
- v7 backups taken from git `HEAD` before editing: `/tmp/refl_v7_backup_20261211_044011/main.tex` (md5 `dba85253df4256a2d16c12f68c498253`),
  `main.pdf` (md5 `0786e93f6478e2487e9b0a417ccc0cbf`), `STATUS.md` (md5 `35f3f9b7b90eb25ef450a89b376fdbf7`).
- Title unchanged: 'Reflectionless measures for Riesz transforms of codimension smaller than one: product measures and concentric spheres'.
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`; the prescribed acknowledgment
  sentence once (unnumbered Acknowledgments subsection, unchanged from v7); no other company/product/tool names (no names of numerical
  libraries either), no e-mails, no affiliations; all URLs are doi.org links (the NVY preprint is cited as arXiv:0711.0948, without a URL).

### Sources

| Source | md5 | Used for |
|---|---|---|
| `targets/reflectionless-products/AUDIT.md` (from "Tenth pass" to the end) | `05b77873a0866aeaaadfba50c3bb75c8` | verdict, what is two-pass, what is †, fixes F1–F5 |
| `targets/reflectionless-products/constructor_J.md` | `b1d23aa0799102b6bb94d8327c591ea1` | J.2, J.3, J.4, J.5/J.6, O3 example, quantile formulation, numerics |
| `targets/reflectionless-products/audit_hostile_J.md` | `1e41393fd6fff713b16b6b2192ac694d` | F1–F5, C1, C2, literature (Ventevogel, Sandier–Serfaty, Sodin–Yuditskii, NVY) |
| `targets/reflectionless-products/blind_statements_J.md` | `c80bf84470c4d703e0ae51e0424a726a` | the two statements given to the blind (R1, R2) |
| `targets/reflectionless-products/blind_reconstruction_J.md` | `91fcfd3b95397113421fbafb6721e59f` | Lemmas 1–3′, Prop. 4, Lemma 5, Thm 6, Lemma 7, Example, Remark 8(b) (followed in §15.1–15.3) |
| `targets/reflectionless-products/NOTE.md` | `f966b23291f9b325723732e5d2f38257` | definitions, status lines |
| `targets/ROLES.md` | `75d172d33b685f923181b853a76e43d5` | writing rule, author line, acknowledgment, owner directive on constants |
| `code_J/`, `code_hostile_J/`, `code_blind_J/` | see "Code added" | numerics item (s), Remark 15.15 |

Bibliographic data were checked on the publishers' pages (via doi.org) before citing: [Ve] Physica A 92 (1978), no. 3–4, 343–361,
doi 10.1016/0378-4371(78)90136-X; [SS] Probab. Theory Related Fields 162 (2015), no. 3–4, 795–846, doi 10.1007/s00440-014-0585-5, the
periodic convexity argument is **Proposition 4.3** ("Minimization in the periodic case") of the published version; [SY] J. Geom. Anal. 7
(1997), no. 3, 387–435, doi 10.1007/BF02921627; [NVY] arXiv:0711.0948 (2007), title as on the arXiv listing. No third-party paper was stored
in the repository.

### Name map

| Tenth-pass name | Paper (v8) |
|---|---|
| blind: R1 / R2, Theorem 6 (i)–(v), Example | Theorem ND (i)–(v) (§1.10) and the examples after it; proof in §15.3 |
| blind: Remark 8(a) (ℝ^d) | paragraph after Theorem ND (via Theorem A and Theorem IP*) |
| blind: Remark 8(b); constructor: J.2 with n = 1 | Theorem PS (§1.10); proof in §15.3 |
| blind: Lemma 1 (F, F₀); constructor: J.A (Ṽ) | Lemma 15.1, potential 𝒱 (`\cV`), bound (15.2) |
| blind: Π_ν(G), Lemma 2 (periodic criterion) | (15.3), Lemma 15.4 |
| blind: Lemma 3, Lemma 3′, energy 𝓔 | Lemma 15.5, energy 𝓘 (`\cI`), class 𝒯 (`\cT`), reference measure ν⋆ (`\nu_\star`) |
| blind: Proposition 4 | Proposition 15.6 |
| blind: Lemma 5 (no merging) | Lemma 15.7 |
| blind: Lemma 7 | Lemma 15.8 (= first statement of † Lemma 14.26 (Asecond), re-proved) |
| constructor: quantile class 𝒦_C, J.E, Remark J.4 (F1) | † Remark 15.9 |
| constructor: J.C2(iii) (uniqueness) | † Lemma 15.10 (proof ‡, transcribed to rearrangements) |
| constructor: J.2 (several slabs, (H1)) | † Theorem 15.11 (proof ‡, transcribed) |
| constructor: J.3 (+ F2, F3) | † Theorem 15.12 and the paragraph after it (Theorem D globally) |
| constructor: J.5, J.6 (+ F4) | † Remark 15.13 |
| constructor: O3 non-uniqueness example | † Remark 15.14 (the non-minimality argument is ‡) |
| constructor §11, hostile §7, blind numerics | [numerical] Remark 15.15 and item (s) of §16.3 |
| (NS) of v7 | (NS) of §16.1, now stated under (H1) |

### Numbering changes

- New §1.10 "Nowhere dense supports" (label `subsec:eighthresults`): Theorem ND, equation (1.7) = condition (★) (`eq:star`), Theorem PS.
  Old §§1.10–1.13 (Method, Scope, Verification, Organization) are now §§1.11–1.14. Equation numbers after (1.6) in §1 are unchanged
  (there were none after §1.9).
- New Section 15 "Measures with nowhere dense support" (`sec:nowheredense`): §15.1 (Lemma 15.1, (15.2), (15.3), Lemma 15.4), §15.2
  (Lemma 15.5, Proposition 15.6, Lemma 15.7, Lemma 15.8), §15.3 (proofs of Theorems ND and PS), §15.4 (Remark 15.9, Lemma 15.10,
  Theorems 15.11 and 15.12, Remarks 15.13–15.15). The old Section 15 (open problems) is now Section 16 (§§16.1–16.3); its numbered
  items keep their numbers (Problems 1–6 and the conjecture as before; Lemmas 15.x → 16.x, e.g. Lemma 16.4 = slabatom).
- New bibliography entries [NVY], [SS], [SY], [Ve]. New macros `\Q`, `\cV`, `\cI`, `\cT`.

### Changes, by place

1. Abstract: the open question "whether a reflectionless product measure can give positive mass to the hyperplanes at which weighted
   hyperplanes accumulate from both sides" is replaced by the construction (answer yes, for every s ∈ (d−1,d), periodic, support with empty
   interior) and the atom + slab measures; the remaining open list now asks this question only under the local integrability condition.
   Keywords: + monotone rearrangement, nowhere dense support.
2. §1.1: the list of what the class contains adds periodic mixed measures and the measures that charge the accumulation hyperplanes.
3. §1.8 end: "the question whether ν(A′) can be positive remains open also without (H1)" → "without (H1), ν(A′) can be positive (Theorem ND)".
4. §1.10 (new): Theorem ND, examples, consequence in ℝ^d, the answer to the v7 abstract question, (NS) false without (H1), open under (H1);
   Theorem PS and the answer to the periodic sub-question after Problem 4 (mixed); † summaries of Theorems 15.11 and 15.12.
5. §1.11 (Method): new paragraph on the variational construction, the credits (McCann, Carrillo–Chipot–Huang, Ventevogel, Sandier–Serfaty
   Prop. 4.3), novelty "new as far as we can tell" with the hostile audit's literature search, and the closest analogues [SY], [NVY]
   (Cauchy kernel, spectral notion; do not transfer since T*(iii) forces an atom at a bounded gap).
6. §1.12 (Scope): a sentence on the eighth version; the open list now says "under (H1)" and adds the two questions about the measures of
   Theorem ND; the mixed-configuration evidence is described as evidence on the shape of configurations whose existence is now proved.
7. §1.13 (Verification): "checked in passes … There were ten passes. The eighth and ninth passes were not audited, and nothing from them is
   used"; new paragraph "Results added in version 8" (blind's clean access and own construction, audit's checks, F1–F5 and C1, C2 applied,
   what is two-pass, what is †, what is ‡); Markers paragraph extended to §1.10, Section 15 and version 8.
8. §1.14 (Organization): Section 15 added.
9. Section 15 (new), see Numbering.
10. Section 16 intro: the remaining open questions after the eighth version: (NS) under (H1), (H1-loc), and the questions about Theorem ND.
11. (NS) restated under (H1). Discussion: the v7 form without (H1) is false by Theorem ND; Corollary 14.13 (structureH1free) keeps ν|_{A′}
    and is consistent with Theorem ND (F5: it is not called false); if a measure of Theorem ND satisfies (H1) then (NS) is false, if one fails
    (H1) then (H1-loc) is false; "We know no argument and no counterexample" now "Under (H1) …"; the nowhere-dense scenario is realized
    without (H1).
12. New paragraph after (H1-loc): the two open questions ((H1) for the examples; absolutely continuous vs singular non-atomic part), the
    † reduction to uniform finite-level bounds (F4), the [numerical] evidence.
13. Problem mixed paragraph: periodic examples now given (Theorem PS; † Theorem 15.11); the question of a singular part that is not purely
    atomic remains, with the measures of Theorem ND as candidates without (H1).
14. §16.2 (mixed configurations): intro and the last sentence updated (existence proved; † Theorem 15.11 with n = 1 gives even measures of the
    form of Lemma 16.4 (slabatom) with ρ continuous and positive; boundedness of ρ and every l not proved; no identification with the
    computed solutions).
15. Remark 4.4 (global)(b): "A possible global description, not claimed" → "A global description", with a † sentence pointing to
    Theorem 15.12 and the global form of Theorem D(ii) (F3: only over the configurations in U).
16. §16.3: intro sentence + new item (s).

### Markers

- Unmarked (both checks): Theorem ND (all parts, examples, consequence in ℝ^d), Theorem PS, Lemmas 15.1, 15.4, 15.5, 15.7, 15.8,
  Proposition 15.6, the proofs in §15.3, the Borel measurability of A″ (hostile C1), and the statement (H1) in Theorem PS (the last
  statement of Proposition FE, two-pass, applied to a measure with locally finite atoms; elementary, unmarked).
- † (hostile audit only): Remark 15.9, Lemma 15.10, Theorems 15.11 and 15.12, the paragraph after Theorem 15.12 (Theorem D globally),
  Remarks 15.13 and 15.14, and every sentence elsewhere that rests on them (§1.10, Problem mixed paragraph, §16.2, Remark global(b), the
  paragraph after (H1-loc)).
- ‡ (new in the paper; see next list).
- [numerical]: Remark 15.15, item (s), the evidence sentence after (H1-loc).

### Proof details new in the paper (‡)

1. Lemma 15.4, Step 2: the terms with |m| > M_N are handled by counting: for |m| ≥ N + R₁ the inner sums vanish, and the fewer than
   4R₁ + 2 remaining values of m contribute O(R₁²‖g‖_∞ ν(C₀)² (M_N − 1)^{−β}). The blind's Step 4 instead rewrites these terms through
   the field k(gν) on {|i(t)| > M_N + R₁} (using the mean-zero condition again). Both are elementary; Steps 1 and 3 are the blind's.
2. Lemma 15.1: 1-periodicity of 𝒱 is derived from 𝒱′ = −Φ₁ on ℝ∖ℤ (the derivative of 𝒱(·+1) − 𝒱 vanishes; the constant is 0 at −½ by
   evenness) instead of the blind's telescoping of partial sums. Strict convexity on [0,1] (from Lemma 3.6(iii)) is added; it is used only
   in the † results.
3. Lemma 15.10 (proof): the constructor's uniqueness J.C2(iii) (quantile class) transcribed to rearrangements of a general ν⋆ (strict
   convexity on the pairs y ≤ x in [0,1)²; T₁ − T₀ is ν⋆-a.e. constant).
4. Theorem 15.11 (proof): the constructor's J.2 transcribed to the reference measure ν⋆ = periodization of Σ(m₁|_{[t_{i−1},t_{i−1}+u_i]} +
   c_i δ); the slabs via IP*, T*(iii), AC* as in Theorem PS; the even case for n = 1 via Lemma 15.10 and the reflection T ↦ −T(−·).
5. Remark 15.14: T is not a minimizer because, by the (two-pass) proof of Theorem ND(iii), which does not use (★), a minimizer's image
   has non-atomic mass ½ per period (the constructor/hostile compared energies numerically).
6. Unmarked elementary bookkeeping: Theorem ND is stated with "there is T" (a minimizer) where the blind says "for every minimizer";
   the proof is for every minimizer. In Lemma 15.7 the masses are called w₁, w₂ (m₁ is the Lebesgue measure), and in Theorem 15.11 the
   slab masses are u_i.

### Discrepancies between constructor J, hostile J and blind J, and resolutions

1. Framework: the constructor minimizes over quantile functions constant on the holes of a periodic fat Cantor set C (one atom per hole);
   the blind minimizes over monotone rearrangements of any 1-periodic ν⋆ with (★). Equivalent for ν⋆ = m₁|_C + Σ_I |I| δ_{x_I}
   (Remark 15.9). Resolution: the paper follows the blind (more general, fewer ingredients), and records the quantile form as †.
2. Exclusion of unplanned atoms: the constructor's J.E works without IP* (split and push, cost o(δ^{1−β})); the blind's Lemma 5 uses IP*
   (two-pass). Resolution: the paper uses the blind's Lemma 5 (Lemma 15.7); J.E is mentioned in † Remark 15.9.
3. F1: Remark J.4's ν(A″) = 0 for purely atomic minimizers needs IP*. Resolution: stated with IP* in Remark 15.9.
4. Sandier–Serfaty: the hostile audit cites "Prop. 2.3"; in the published version (PTRF 162, 2015) the periodic convexity argument is
   Proposition 4.3 ("Minimization in the periodic case"), checked on the publisher's page. Resolution: the paper cites Proposition 4.3.
   Ventevogel treats equal particles with, among others, convex repulsive pair potentials (abstract checked); cited in that form.
5. (H1) for the atom + slab measures: the blind (Remark 8(b)) is silent; the constructor's J.2 states (H1) via FE. Resolution: Theorem PS
   states (H1) as the last statement of Proposition FE (two-pass), unmarked.
6. Symmetry: the blind does not determine the shape of the atom + slab measure; the constructor's J.2 (n = 1) is even. Resolution: the
   even case is † in Theorem 15.11, with a ‡ proof via Lemma 15.10.
7. F3: the constructor's 'Z is globally the graph' holds only over the configurations in Theorem D's box U, and real-analyticity needs the
   nondegenerate weighted-Laplacian Hessian. Resolution: the paragraph after Theorem 15.12 and the proof of Theorem 15.12.
8. F4: 'finite C' in the constructor's O3/J.5 means finitely many intervals per period. Resolution: Remark 15.13 ("each a finite union of
   intervals per period"; "finitely many slabs per period" in §1.13).
9. F5: no statement that Corollary structureH1free is false; (NS) under (H1) is open. Resolution: §16.1 and §1.13.
10. F2: Theorem J.3 credits. Resolution: the paragraph after Theorem 15.12 credits the convexity argument for unequal weights to the
    first-pass audit and the equal-weight case to [Ve] and [SS, Prop. 4.3].
11. C2 (hostile): the K-dependence of the punctured energies is of the same order as the L-dependence, so the evidence for a finite
    energy is moderate. Resolution: stated in Remark 15.15.
12. Numerics: the constructor's output `code_J/run2_b03_t05_K10.txt` is an interrupted run (KeyboardInterrupt in the L = 2 step), superseded
    by `run3_b03_t05_K10.txt`; it is not copied. `pot_b05.txt` and `pot_b08.txt` contain a floating-point warning line with an absolute
    path; copied byte-identically (the paper says the files contain a warning).

### Items for the auditors

1. Lemma 15.4, Step 2 (‡ counting of the far terms): the ranges of m and j, the bound (M_N − 1)^{−β}, and the uniformity in (x, y).
2. Theorem ND and Theorem PS and their proofs against the blind's Theorem 6 and Remark 8(b): in particular that (★) is used only in (iv),
   (v), that Theorem PS uses only (i)–(iii) of the proof, and that K = S ∩ (p, p+1) is compact (p, p+1 isolated in S).
3. The new wording of (NS) (under (H1)) and of its discussion in §16.1 (F5: Corollary structureH1free is not called false).
4. The abstract's new sentences, and the claim "for every s ∈ (d−1, d)" (β = s − d + 1 ranges over (0, 1)).
5. † transcriptions with ‡ proofs (Lemma 15.10, Theorem 15.11), the ‡ argument in Remark 15.14, and the paragraph after Theorem 15.12
   (Theorem D(ii) on all of U, map X̃ defined for y ∈ (−1, ∞)^N).
6. Bibliographic data [Ve], [SS, Proposition 4.3], [SY], [NVY], and the description of [SY] and [NVY] in §1.11.
7. The mention of the eighth and ninth passes in §1.13 (one sentence; nothing from them is used).
8. Numbers quoted in Remark 15.15 and item (s) against the copied outputs.

### Code added (copied byte-identically from the tenth-pass directories; `cmp` checked)

| File in `code/` | md5 | Origin | Rerun in writing v8 |
|---|---|---|---|
| `qmin.py` | `343c719f9f8bdd762037efd2f67a83b8` | `code_J/` (write-up) | via `pot.py` |
| `pot.py` | `a323d6d307ba27eb4ec2e233297e5f1e` | `code_J/` | `pot.py 0.5 0.5 6 10`: all `L=` lines identical to `pot_b05.txt` (22 s) |
| `run2_b05_t05_K10.txt` | `494bf9914b820e809b0f1d7e4e4c8882` | `code_J/` (output of `qmin.py`) | no |
| `run3_b03_t05_K10.txt` | `cd982918655df364f2ae1e9b94118aaf` | `code_J/` | no |
| `run3_b08_t05_K10.txt` | `b1740dbc67b24452b0f892a0fae2808e` | `code_J/` | no |
| `run3_b05_t05_K10_L7.txt` | `35cf400f5b369f49472d18cc94487ff9` | `code_J/` | no |
| `run_b05_t05.txt` | `0a4e64b6ecbbb86f9fc89359e8930a31` | `code_J/` | no |
| `pot_b05.txt` | `71e7a7155345fe5731cff2c71574bfa2` | `code_J/` (output of `pot.py`) | reproduced (above) |
| `pot_b08.txt` | `751dafbc571b603ae504c75239440ddf` | `code_J/` | no |
| `check_JB_JD.py` | `21c5b93c07942db8680c7e1bd348ab06` | `code_hostile_J/` | yes: output identical to `check_JB_JD.txt` except a RuntimeWarning line and timing (4 s) |
| `check_JB_JD.txt` | `336b1c79fdde86d611947a303a0cfadc` | `code_hostile_J/` | — |
| `finite_levels.py` | `dda31778cca034df29e9bf6256fe194a` | `code_hostile_J/` | yes: `finite_levels.py 0.5 0.5 5 10` identical to `finite_levels_b05.txt` (except timing) |
| `finite_levels_b05.txt` | `183af34977fc9f0ee686764b111d90a1` | `code_hostile_J/` | — |
| `finite_levels_b03_b08.txt` | `dfce6317e595e79491e06acfc8fe9389` | `code_hostile_J/` | no |
| `check_JE.py` | `c0581c9fdb1a7607783d3b88577d0ead` | `code_hostile_J/` | no |
| `check_JE_b05.txt` | `7c2d4d257d2e687971f025f8af80b736` | `code_hostile_J/` | — |
| `check_JE_b08.txt` | `f92f578610deaefd1cfb75d500b8b93d` | `code_hostile_J/` | — |
| `check_field_energy.py` | `849902ff1a4ba577d11c5b297ad7444e` | `code_hostile_J/` | yes: identical to `check_field_energy_b05.txt` (except timing) |
| `check_field_energy_b05.txt` | `9676e5c3a92e0d7a522a37d787f38b5e` | `code_hostile_J/` | — |
| `rearr_min.py` | `aace1d43767dba56816435643809f824` | `code_blind_J/` (blind) | yes: runs 0–3 (n = 200, 400, 800 at β = 0.5; n = 400 at β = 0.3), 23 of 24 output lines identical to the stored logs up to timing; the n = 800 line has `newton_it=121` instead of 120, all printed values identical (7 min) |
| `rearr_min_run0.log` | `f2c103f9016e08247766dd1257fca1d0` | `code_blind_J/run0.log` (renamed) | — |
| `rearr_min_run_a.log` | `06ffd6e6f8b5a9e130a0f389d6109708` | `code_blind_J/run_a.log` (renamed) | — |
| `rearr_min_run_b.log` | `d495571a7d01ea1ffa1e8924622f13d0` | `code_blind_J/run_b.log` (renamed) | — |

All files are below 2 kB except the scripts (largest 32 kB in total for the seven scripts); `code/` now has 113 files (v7: 90). The reruns were
short reproductions only (owner directive), done in `/tmp/refl_v8_rerun`.

### Build report

Four pdflatex passes in `/tmp/refl_v8_20261211_045603` with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1` (as v7), `pdflatex
-interaction=nonstopmode -halt-on-error main.tex`; only `main.pdf` copied back. Log: 0 errors, 0 warnings (no `LaTeX Warning`, no package
warning), 0 overfull and 0 underfull boxes, no undefined references or citations; no '??' in the `pdftotext` output. pdfinfo: Title as
above, Author 'Curated by Paata Ivanisvili', Creator and Producer empty, 96 pages, 1,169,360 bytes (< 4 MiB). A second build in a fresh
directory gave the same md5 (reproducible).

## Version 7: FINAL (2026-12-10 22:20 UTC) — both v7 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v7.md`): PASS — fixes 1, 3 verbatim, fix 2 in the other auditor's equivalent four-pair form (consistent with the seventh-pass
verdict); the added sign argument and the new §15 wording checked; rebuilt PDF identical to `main.pdf`; non-blocking remark: IP* and T* stay unmarked since their
proofs need only endpoints of the blind's kind and the blind proved both. Audit 2 confirmation (`AUDIT_paper_2_v7.md`): PASS — R1-alt, R2 (four pairs), O2–O7 verbatim;
the 15 replacements reproduce `main.tex` exactly; rebuilt PDF identical. Optional C1, C2 (a † before two citations of marked statements in §15) not adopted: the cited
statements are marked where they are stated, as for the other citations in §15. Final files: `main.tex` md5 `dba85253df4256a2d16c12f68c498253`, `main.pdf` md5
`0786e93f6478e2487e9b0a417ccc0cbf`, 86 pages. Title unchanged.

## Version 7, revision 1 (coordinator, 2026-12-10 22:13 UTC) (confirmed)

Both v7 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v7.md`, md5 8b850869fad34bb92a25702ab0e85924: fixes 1–3, optional 1–10; audit 2
`AUDIT_paper_2_v7.md`, md5 560629e3126699e1977afe18fbd64e27: R1 (or R1-alt), R2 (four pairs), optional O1–O8); no mathematical error. Revision 1 = 15 exact
replacements: (1) §1.9 standing assumption ν ≠ 0 (a1 fix 1 = a2 R1-alt); (2)–(5) Proposition WI two-pass only for intervals whose endpoints have finite upper
density or are screened by a gap, audit-only in its stated generality: a † sentence at line 501 and three edits of §1.12 (a2 R2, which covers a1 fix 2(a),(b));
(6) Remark 14.27: 'for the intervals described in (b)' (a1 fix 3 = a2 O2); (7) §1.2: 'every nonzero k-reflectionless measure that is not a single atom …; for a
single atom such an identity holds trivially' (a1 opt. 1); (8)–(9) the defect: 'the exact defect of Lemma 14.11' in §1.12 and A²Θg(0) in Remark 14.28(a) (a1 opt. 2
= a2 O7); (10) Remark 14.28(a): g = 1, and in some cases also g(t) = t, t² (a1 opt. 3); (11) §15: 'the field is known to be constant ν-a.e. only off A′' (a1 opt. 5);
(12) Theorem S paragraph: 'a genuine restriction on the measures to which the proof applies; whether it excludes any k-reflectionless measure is open' (a2 O3);
(13) Corollary 14.20: 'a translate of' (a2 O4); (14) line 547: 'that assume (H1)' (a2 O5); (15) proof of Proposition 14.25: the sign of c − W^Ω(b) (a2 O6). Not adopted:
a2 O1 (not needed with R1-alt); the letter S (a1 opt. 7 = a2 O8; harmless); a1 opt. 4, 6, 8, 9, 10 (no change needed). `main.tex` md5 dba85253df4256a2d16c12f68c498253;
`main.pdf` md5 0786e93f6478e2487e9b0a417ccc0cbf, 86 pages; four pdflatex passes in `/tmp/refl_v7_rev1_221236` (SOURCE_DATE_EPOCH as before): 0 errors, 0 warnings,
0 overfull or underfull boxes, no '??'; Author 'Curated by Paata Ivanisvili', Creator and Producer empty.

## Version 7: written, not yet audited (2026-12-10, paper writer)

Coordinator's note (2026-12-10 21:24 UTC): the PDF size above 1 MB is accepted — the 1 MB limit of ROLES.md concerns data files, not the papers; the build
settings are those of version 6.

- Written by the paper writer from the seventh-pass sources below; **not audited**. It incorporates the coordinator's verdict on the seventh
  pass (VERIFIED; `AUDIT.md`, "Coordinator's verdict, seventh pass"): the window arguments without the energy condition (H1).
- Files: `main.tex` md5 `041ab09f85a27e5f0003c655647b28a2` (478,487 bytes, 3,045 lines); `main.pdf` md5 `342aef49629956f76e9cedb1bb6760dc`
  (1,092,295 bytes, **above 1 MB**, see item 1 for the auditors), **86 pp.** (pdfinfo; v6: 72 pp.).
- v6 backups taken before editing, identical to git `HEAD` (checked with `git show HEAD:…`): `/tmp/refl_v7_backup/v6_main.tex` (md5
  `9c8ce8e3147f69194a8a59a2bc0d4460`), `/tmp/refl_v7_backup/v6_main.pdf` (md5 `e786678a5f3414a9f48ece75f9f53493`) and
  `/tmp/refl_v7_backup/v6_STATUS.md` (md5 `d3abb5fc85cc4726bfa236193083d6bc`). `HEAD` still holds these v6 files.
- Title unchanged: 'Reflectionless measures for Riesz transforms of codimension smaller than one: product measures and concentric spheres'
  (the new results concern k-reflectionless measures, that is, product measures).
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`, acknowledgment sentence once
  (unnumbered Acknowledgments subsection); no other company/product/tool names (also no names of numerical libraries in the paper), e-mails
  or affiliations; no new URLs (the only URLs are the `doi.org` links of v6); no new bibliography entries ([PT], [CFiP], [JN2] were present).
- No git write command was run. Writes: `main.tex`, `main.pdf`, `STATUS.md` and six new files in `code/`; scratch work only in `/tmp`.

### Sources (read only)

| file (`targets/reflectionless-products/`) | md5 |
|---|---|
| `constructor_G.md` (write-up, 791 lines) | `bf9740bdb3b502f955b068710ebef479` |
| `audit_hostile_G.md` (VALID WITH FIXES: F1–F3, optional O1–O3; no fatal, serious or moderate error) | `5bc7d0ed6fc019862370fdcc9b841d8f` |
| `blind_statements_G.md` (level 1: R1–R6) | `a0c6fd2dd85a331ca509be5eaa0a74f6` |
| `blind_reconstruction_G.md` (R1–R6 proved; isolated packet, clean access) | `58076dbf8de59a52dc640a59eb4df7de` |
| `AUDIT.md` (read from "Seventh pass (constructor G …)" to the end; unchanged during this task) | `d9e96eb9b205950ccaaf30db5f079784` |
| `NOTE.md` | `9b065861024e4b09ced8a22330328679` |
| `targets/ROLES.md` | `75d172d33b685f923181b853a76e43d5` |

Code read: `code_G/`, `code_hostile_G/`, `code_blind_G/`. Not copied: `code_G/sym_cluster.py`, `code_G/two_atom.py` and their outputs (a
numerical search for symmetric self-similar clusters that violate (H1); the paper does not quote it).

### Name map (constructor G / blind G → paper)

| constructor G | blind G | paper | marker |
|---|---|---|---|
| Lemma 2.1 (absolute convergence) | — | Lemma 14.2 (`lem:windowconv`) | † |
| extended pairing ℓ̃_ν | — | (14.3) (`eq:elltilde`), defined for mean-zero G only | † (F1 applied) |
| Lemma 2.2 (approximation) | — | Lemma 14.4 (`lem:windowapprox`) | † |
| Proposition 2.3, Definition 2.4, Lemma 2.4 | — | (1.4), (1.5) in §1.9 (`eq:WOmega`, `eq:Gamma`); Lemma 14.5(a)–(c) (`lem:windowfun`); (14.6) | † ("Lemmas 2.1–2.4 as stated") |
| Proposition 2.5 (window identity) | its own form, for windows whose endpoints are good or screened by a gap | Proposition WI (`prop:WI`), (1.6) (`eq:WIdentity`); proof §14.1 | both checks |
| Remark 2.6, paragraph after Theorem 4.3 | — | Remark 14.17 (`rem:FEfield`) | † |
| Theorem 3.1 | R1 | Theorem IP* (`thm:IPs`); proof §14.2 | both on the line; sentence in ℝ^d ‡ |
| Lemma 3.2 | — | Lemma 14.7 (`lem:windowH1free`) | none (step of the proof of IP*) |
| Corollary 3.3 | — | Corollary 14.8 (`cor:atomsH1free`) | † |
| Theorem 4.1, Corollary 4.2 | R2; T*(i),(ii) also proved (its endpoint lemma) | Theorem T* (`thm:Ts`) | both; the sentence in ℝ^d is in Corollary 4.2, no marker |
| Theorem 4.3 | — | Theorem 14.9 (`thm:fieldS`) | † |
| Theorem 5.1 | Lipschitz competitors (Remark 14.27(d)) | Theorem 14.10 (`thm:MPs`) | † (F3 applied) |
| Theorem 5.2 | R3 | Corollary AC* (`cor:ACs`) | both |
| Corollary 6.1 | R4 | Corollary M* (`cor:Ms`) | both, including the sentence in ℝ^d (verdict) |
| Corollary 6.2 | R5 (supp ν = [0,∞)) | Corollary V* (`cor:Vs`) | first statement both; second statement and sentence in ℝ^d †; an alternative step ‡ |
| Lemma 6.3 | — | Lemma 14.11 (`lem:defect`) | † |
| Corollary 6.4 | — | Corollary 14.12 (`cor:perfectH1free`) | † |
| Corollary 6.5 | — | Corollary 14.13 (`cor:structureH1free`) | † |
| Remark 6.6 | — | Remark 14.14 (`rem:gapboundH1free`) | † |
| Proposition 7.1 | R6 (case analysis) | Proposition FE (`prop:FE`); proof §14.4 | both |
| Lemma 7.2 | — | Lemma 14.15 (`lem:harnack`) | † |
| Lemma 7.3 | — | Lemma 14.16 (`lem:onesided`) | † |
| Corollary 7.4 | — | Corollary 14.18 (`cor:powersing`) | † |
| Corollary 7.5 | — | Corollary 14.19 (`cor:SH1free`) | † |
| Corollary 7.6 | — | Corollary 14.20 (`cor:locfinite`) | † |
| Remark 7.7 | — | Remark 14.21 (`rem:dirichletH1free`) | † |
| Proposition 7.8 | — | Proposition 14.22 (`prop:slowgrowth`), (14.23) | † |
| Corollary 7.9 | — | Corollary 14.24 (`cor:selfsimline`) | † (F2 applied) |
| Proposition 7.10 | — | Proposition 14.25 (`prop:straddle`) | † |
| Lemmas 8.1, 8.2 | — | Lemma 14.26 (`lem:Asecond`) | † |
| Lemma H1-loc, Lemma NS (missing) | — | (H1-loc) and (NS), now in the form ν(A″) = 0, in §15.1 | open |
| — | its routes | Remark 14.27 (`rem:blindroutes`) | † (checked by neither) |
| numerics of the three checks | | Remark 14.28 (`rem:noH1num`), item (r) of §15.3 | [numerical] |

The starred letters keep the v6 letters of the statements with (H1) (IP, T, AC′, M″, V″), which stay in the paper unchanged; WI and FE are new
letters. Existing letters, numbers, Problems 1–6 and Conjecture 1 are unchanged.

### Numbering changes (v6 → v7)

- New §1.9 "Without the energy condition" (`subsec:seventhresults`), with (1.4)–(1.6); old §1.9 Method → §1.10, §1.10 Scope → §1.11,
  §1.11 Verification → §1.12, §1.12 Organization → §1.13.
- New Section 14 "Without the energy condition" (`sec:noH1`): §14.1 window functions and the window identity, §14.2 atoms and gaps, §14.3 open
  intervals of the support, full support and half-lines, §14.4 the energy condition away from accumulation points of atoms; items (14.1) to
  Remark 14.28.
- Old Section 14 → Section 15: §14.1–§14.3 → §15.1–§15.3; Lemma 14.1 (`lem:gap`) → 15.1, Lemma 14.2 (`lem:freefield`) → 15.2, Remark 14.3
  (`rem:poly`) → 15.3, Lemma 14.4 (`lem:slabatom`) → 15.4.
- Everything else is unchanged (comparison of the `.aux` labels of v6, rebuilt from the backup with the same md5 as the v6 PDF, and v7:
  11 changed, as listed, 0 removed, 44 new).

### Which statements lost (H1), and which keep it

- Without (H1), confirmed by both checks (no marker): Proposition WI; Theorems IP* and T*; Corollaries AC* and M*; the first statement of
  Corollary V*; Proposition FE. Hence, without (H1): Theorems T, V, AC, V′, IP and R(d), Corollaries M′, AC′, M″, V″ and the first statement
  of T″, and the last statements of Propositions H and M (§1.9).
- Without (H1), audit only (†): Corollary 14.8 (atoms are admissible, W_ν = c there), Theorem 14.9 (W_ν = c at admissible points of S that
  are not gap endpoints), Theorem 14.10 (Theorem MP), Lemma 14.11, Corollaries 14.12, 14.13, 14.18–14.20 and 14.24, Remarks 14.14, 14.17 and
  14.21, Proposition 14.22, Proposition 14.25, Lemma 14.26, the second statement of Corollary T″, the second statement and the sentence in
  ℝ^d of Corollary V*; hence Theorems MP and R(a),(b), Corollaries W, W′, T′, 13.8 and 13.9, Lemma 11.12 and Remark 13.10 without (H1);
  Theorems X, X′, Z(i) and 11.17(a) and Corollaries Y and X″ apply when supp ν is [0,∞) minus finitely many bounded open intervals, since
  then (H1) holds (Corollary 14.20); Theorem S without (H1) when the atoms accumulate only at 0 (Corollary 14.19).
- Vacuous (no atom is a limit of points of the support, by IP*): Theorem R(c), Propositions 12.5 (FAT) and 12.6 (TH).
- Still assuming (H1): Lemma 3.4 (the pointwise criterion); Theorem S for κ ≥ β unless the atoms accumulate only at 0; Proposition 11.14;
  and every statement of §§1.6–1.8 and Sections 11–13 as stated (kept verbatim with its proof; the paragraph at the end of §1.9 says which
  of them now hold without (H1)). Whether every k-reflectionless measure satisfies (H1) is open; it is equivalent to (H1-loc).

### Changes from version 6

1. New §1.9 and new Section 14 (see the name map). §1.9: windows, W^Ω and Γ_Ω; Proposition WI with the mechanism and the statement that the
   write-up's form is followed (the blind's form in Remark 14.27); Theorems IP*, T*, Corollaries AC*, M*, V*, Proposition FE, each with
   comments (Problems 1 and 3 answered); a paragraph listing the † statements of Section 14; a paragraph listing which statements still
   assume (H1) and which hold without it. §14.4 starts with the convention that statements involving c assume that ν is not a single atom.
2. Abstract tail rewritten: the four conclusions (isolated weighted hyperplanes, a weighted hyperplane at a bounded gap, continuous positive
   density on open slabs, full support and half-spaces) now hold with no condition beyond the definition; earlier versions needed the local
   integrability condition; the new test functions; (H1) away from accumulation hyperplanes; open questions now: growth rates, mass on
   hyperplanes accumulated from both sides, failure of local integrability near accumulation hyperplanes.
3. Introduction: §1.1 (full support and the half-line description with finitely many gaps now unconditional, §1.9); the paragraph on
   Proposition WI's mechanism; after Proposition M (Corollary M* answers Problem 1); after Theorem S († Corollaries 14.19, 14.18); §1.6
   introduction (T and V, † X and Y without (H1)); after Theorem T (Theorem T*); §1.7 (four additions: IP*, M*, V* and † 14.20, MP and AC);
   §1.8 (four additions: M*, T*, † 14.20, ν(A′) still open without (H1)).
4. §1.10 Method: new paragraph on the proofs of §1.9 (which parts follow the write-up and which the blind; novelty with [PT], [CFiP] and
   [JN2, Proposition 3.3]). §1.11 Scope: seventh-version sentence; the open list (mass on A″, (H1) near accumulation points, growth rates, the
   field at endpoints that are limits of atoms); the items "full support" and "ends of a gap without (H1)" removed.
5. §1.12 Verification: "seven passes"; new paragraph "Results added in version 7" (audit checks and its 126-case test; F1–F3; literature
   search; what the blind was given and its isolated packet; what it proved and which paper results it used; which proofs follow it; the
   two-pass list; why WI, AC* and FE are unmarked although their proofs here use † statements; the audit-only list; Remark 14.27 checked by
   neither; the ‡ items). Markers paragraph extended to §§1.6–1.9, Sections 11–14 and versions 4 to 7. §1.13 Organization: Sections 14, 15.
6. Remarks 8.13(b) (Corollary M* settles it without (H1)), 11.13(a) (T* uses the window identity on windows that begin in the gap) and
   13.11 (by IP* and AC* all of it holds without (H1); for Corollary T′ by † Remark 14.21).
7. Section 15 (old 14): introduction; Problem 1 "Full support; answered" (M* via IP*, AC*, Proposition M; no singular k-reflectionless measure
   with full support); (NS) restated as ν(A″) = 0, with † Lemma 14.26 (equivalent to the v6 form ν(A′) = 0), † Corollary 14.13, examples
   (A″ empty) and the updated discussion; new (H1-loc) with its discussion (equivalent to (H1); † Proposition 14.25; Theorem L(i),(iii);
   † Corollaries 14.19, 14.24); Problem 2 (V*; † X″ with 14.20); Problem 3 "Gaps; answered" (T*); Problem 4 († 14.13); the growth paragraph
   after Conjecture 1 († 14.19, 14.20; the open case: κ ≥ β with atoms accumulating in (0,∞)); §15.3 introduction; new item (r).

### Code added (`code/`, byte-for-byte copies, checked with `cmp`; 90 files in `code/`, largest new file 16,880 bytes)

| file | md5 | origin | rerun (fresh `/tmp/refl_v7_rerun`, one thread, wall) |
|---|---|---|---|
| `window_defect.py` | `efd7204b0b29df5163e90c9852330790` | `code_hostile_G/` (audit) | 9 min 59.6 s |
| `window_defect_output.txt` | `5ec50b935cbb032e550d9ea0ee18aa44` | `code_hostile_G/` | identical (`cmp`) |
| `check_windows.py` | `293cf62828565b73b8006809a1cf09fb` | `code_blind_G/` (blind G) | 4.3 s |
| `check_windows_output.txt` | `e027b6655a047daefedf53644d8ae6b9` | `code_blind_G/check_windows.out` (renamed) | identical (`cmp`) |
| `check_prop78.py` | `220c785b5c929a8c19f8feddc03c3dfd` | `code_G/` (write-up) | 0.5 s |
| `check_prop78_output.txt` | `2d6e8246f32fefa4e104b8fe00540cc0` | `code_G/` | identical (`cmp`) |

Python 3.12.3, mpmath 1.3.0 (`window_defect.py`, 18 digits; `check_windows.py`, 25 digits), numpy 2.5.5 (`check_prop78.py`, double
precision). No new computations; only reproductions of stored outputs. All numbers quoted in Remark 14.28 and item (r) are in the outputs.

### Markers

- ‡ (new in the paper, seen by no check): (1) the sentence in ℝ^d of Theorem IP* and its proof (end of the proof of IP*, §14.2), as for IP
  in v6; (2) in the proof of Corollary V*, the alternative argument for the second statement (the form given by Theorem U has support
  [0,∞) if ν ≠ 0, so the first argument applies). Nothing else is ‡.
- † (audit only): the lemmas of §14.1; Corollary 14.8; Theorems 14.9, 14.10; Lemma 14.11; Corollaries 14.12, 14.13, 14.18–14.20, 14.24;
  Remarks 14.14, 14.17, 14.21; Lemmas 14.15, 14.16, 14.26; Propositions 14.22, 14.25; the second statement of Corollary T″ without (H1)
  (after T*); the second statement and the sentence in ℝ^d of Corollary V*; Remark 14.27 (checked by neither); the §1.9, §1.6–§1.8 and
  §15 sentences that rest on these carry †.
- Both checks (no marker): Proposition WI, Theorem IP* on the line, Theorem T* (with its sentence in ℝ^d from Corollary 4.2), Corollaries
  AC* and M* (with the sentence in ℝ^d), the first statement of Corollary V*, Proposition FE, and Lemma 14.7 as a step of IP*.
- [numerical]: Remark 14.28, item (r).

### Proof details new in the paper

1. ‡ Theorem IP* in ℝ^d (statement in §1.9; proof at the end of the proof of IP*): Theorem A, supp(m_{d−1}⊗ν) = ℝ^{d−1}×supp ν, and the
   restriction of m_{d−1}⊗ν to ℝ^{d−1}×{p} is ν({p}) times the surface measure.
2. ‡ Corollary V*, second statement, alternative argument (item 2 under Markers).
3. Unmarked elementary consequences, each a short deduction from verified statements; listed for the auditors:
   (a) §1.9: the statements of v6 contained in WI–V* (Theorems T, V, AC, V′, IP, R(d); Corollaries M′, AC′, M″, V″, T″ first statement; the
       last statements of Propositions H and M, since m₁ ≪ ν forces supp ν = ℝ); R(d) via AC* and IP*;
   (b) the vacuity of Theorem R(c) and Propositions 12.5, 12.6 without (H1) (by IP*), also in Remark 13.11;
   (c) (H1) holds if and only if every point of A′ has a neighbourhood of finite energy, equivalently (H1-loc) (the localization in the proof
       of FE), and "if (H1-loc) holds, all statements that assume (H1) hold for every k-reflectionless measure";
   (d) (H1-loc) at 0 for the reflectionless measures of Theorem L (Theorem L(i),(iii)); A″ is empty in the examples of Theorems C, J, L, X, Z;
   (e) "there is no singular k-reflectionless measure with full support" (Problem 1, from M*);
   (f) the "for instance" clauses in Corollaries 14.19 ([1,λ) contains finitely many atoms) and 14.24 ({1 ≤ |t| < λ} contains finitely many
       atoms), by self-similarity;
   (g) Theorem X′ in the list after Corollary 14.20, and the additions to Remarks 11.13(a) and 13.11;
   (h) Remark 14.28(b): equality in T*(i) for the measures of Theorem J "as it must by Remark J(b)";
   (i) Proposition 14.25: the straddling part of E((x−r,x+r)) is at most 2X_{(a,b]}(x), counting both orders of the pair (the constructor's
       proof wrote X_{(a,b]}(x) while its statement has 2X); the paper states the consequence as "E((x−r,x+r)) < ∞ iff both one-sided
       energies are finite".
4. Remark 14.27 is the writer's summary of the blind's routes (good and screened windows, its endpoint lemma, its maximum-principle
   competitors, its bound ρ ≤ C(t−x)^σ); marked † as checked by neither.

### Discrepancies between constructor G, the audit and the blind reconstruction, and their resolution

1. Windows: the write-up uses windows with admissible endpoints and the extended pairing on finite sums of windowed Lipschitz functions;
   the blind proved its own identity for intervals whose endpoints have finite upper density or are screened by a gap. The paper follows the
   write-up (§14.1) and says so in §1.9 and §1.10; the blind's form is in Remark 14.27.
2. F1 (ℓ̃_ν only for mean-zero G): applied in (14.3) and the sentence after it, and in the descriptions in §1.9 and §1.10.
3. F2 ((H1) for self-similar measures only when the atoms accumulate only at 0): applied in Corollary 14.24, the sentences after Corollaries
   14.19 and 14.24, the §1.9 summary, (H1-loc) and the growth paragraph in §15.1.
4. F3 (the quantile map extended to the ends of its interval by one-sided limits): applied in the proof of Theorem 14.10.
5. Optional O1 (WI also holds for a single atom), O2 (a factor ½ lost in Lemma 2.4(a)) and O3 (a cross term in Lemma 6.3 by dominated
   convergence): not adopted; WI keeps "not a single atom", as in the write-up and the blind statements.
6. R5: the write-up excludes t_+^{σ−1} by Lemma 6.3 (its defect Θg(0)); the blind by the admissibility of the endpoint 0. The paper's proof
   of the first statement of V* follows the blind (it uses only AC*, Theorem U and T*(i)); the second statement uses † Lemma 14.11, with
   the ‡ alternative.
7. R6: the write-up uses a Harnack inequality (Lemmas 7.2, 7.3); the blind a case analysis with the bound ρ ≤ C(t−x)^σ. The paper uses the
   blind's case analysis with Lemma 14.16 (write-up) in the case of an endpoint next to a gap; the blind's bound is described in Remark 14.27.
8. Theorem MP without (H1): quantile transport and Fatou (write-up, followed) versus Lipschitz competitors and weak continuity (blind,
   Remark 14.27).
9. AC*: the write-up has two proofs (via Theorem 4.3 and via Theorem 5.1), which the audit found independent; both are given (Theorem 14.9
   main, Theorem 14.10 alternative). AC* is unmarked because the blind proved all its conclusions (R3) by its own route.
10. Sentences in ℝ^d: the verdict attaches ℝ^d to R4 only; the write-up states ℝ^d forms in Corollaries 4.2, 6.1 and 6.2, and none in
    Theorem 3.1. The paper: M* and T* unmarked (verdict and Corollary 4.2), V* †, IP* ‡.
11. Constants near an atom: the paper keeps C₁ = |c| + C_F of (13.1) from v6.

### Items for the auditors

1. `main.pdf` is 1,092,295 bytes, the first PDF in the repository above 1 MB (v6: 961,462 bytes). ROLES.md asks to keep *data files* below
   1 MB; the paper PDF is not a data file, and the build settings are those of v6 (PDF 1.5, object streams), so nothing was changed.
   Please confirm.
2. The unmarked statements WI, AC* and FE, whose proofs here use † statements; §1.12 now explains this (the blind proved them without
   these statements). Please check that this is consistent with "Statements that rest on marked statements carry the same qualification".
3. The marker choices for the sentences in ℝ^d (discrepancy 10) and the ‡ alternative in V*.
4. The lists at the end of §1.9 (which statements hold without (H1), which are vacuous, which keep (H1)), and the elementary consequences
   in "Proof details new in the paper", item 3.
5. Remark 14.27 (description of the blind's routes) and the §1.12 description of what the blind was given.
6. Item (r) and Remark 14.28: all numbers are in the stored outputs (126 cases, relative error 1.56·10⁻¹⁷, quoted as 1.6·10⁻¹⁷ and 2·10⁻¹⁷;
   Θ = 44.749992169813, 16.474873499707, 6.9800805178392; 9.06·10⁻¹⁶; the Theorem J numbers; 1.2·10⁻¹⁸; 200 trials, ratio 0.0333).
7. Not touched: other papers with uncommitted changes by others in the working tree (`paper/chemotaxis-bound/`).

### Build report

Four pdflatex passes (pdfTeX 3.141592653-2.6-1.40.25, TeX Live 2023/Debian) in the fresh directory `/tmp/refl_v7_20261210_211552_a`, with
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`, so that CreationDate and ModDate are 2026-12-09 04:40:00 UTC as in v6 and the PDF is
reproducible (an independent build in `/tmp/refl_v7_20261210_211557_b` gave the same md5). Only `main.pdf` was copied back. 0 errors, 0 LaTeX,
package or pdfTeX warnings, 0 overfull or underfull boxes, no undefined references or citations, no '??' in the log or in pdftotext;
pdfinfo: Title as above, Author 'Curated by Paata Ivanisvili', Creator and Producer empty, 86 pages; the acknowledgment sentence occurs once.
The v6 source rebuilt the same way reproduces the v6 PDF md5 `e786678a5f3414a9f48ece75f9f53493`.

## Version 6: FINAL (2026-12-10 19:20 UTC) — both v6 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v6.md`): PASS — the 12 replacements applied to the audited source reproduce `main.tex` byte for byte; RF1, RF2 in the other
auditor's equivalent wording, RF3 verbatim; the new ‡ definition is more accurate; all 206 labels unchanged. Audit 2 confirmation (`AUDIT_paper_2_v6.md`): PASS —
R1, R2 and O1–O5 verbatim; the five changes from the other audit correct; the diff contains exactly the 12 replacements. Both rebuilt PDFs are byte-identical to
`main.pdf`. Final files: `main.tex` md5 `9c8ce8e3147f69194a8a59a2bc0d4460`, `main.pdf` md5 `e786678a5f3414a9f48ece75f9f53493`, 72 pages. Title unchanged.

## Version 6, revision 1 (coordinator, 2026-12-10 19:11 UTC) (confirmed)

Both v6 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v6.md`, md5 aef2cb8ba30ea7a6a3429cdb07ab3195: RF1–RF3 and optional O1–O6; audit 2
`AUDIT_paper_2_v6.md`, md5 3b09a06fcc3a77bf899f38fa1f5daa6e: R1–R2 and optional O1–O5); no mathematical error. Revision 1 = 12 exact replacements:
(1) §1.8: what C₁ depends on for an atom at p — the field value of the translate ν(·+p) instead of c (a1 RF1 = a2 R1; a2's wording); (2) item (q): the
`check_window_thmJ.py` margins are those of the sharper form with c + C_F, c < 0 (a1 RF2 = a2 R2; a2's wording); (3) §1.11: the blind's disclosure scope —
after its proofs of Theorem IP and of the gap bound (a1 RF3); (4)–(6) one-sided roundings in item (q): 34.0 → 33.9 (a1 O1a = a2 O5), 7.1·10⁻¹⁵ → 7.2·10⁻¹⁵
twice (a1 O1b, O1c); (7) after Corollary 13.8: 'or of the whole space' (a1 O2); (8) §1.11: Remark 13.7(a) (a1 O3); (9) §1.11: what blind F was given — the
absence of interior atoms (a2 O1, which also covers a1 O4); (10) the definition of ‡ (a2 O2); (11) 'up to the radii of the windows' (a2 O3); (12) \onepass on
Corollary X″ in Section 14 (a2 O4). Not adopted: a1 O5, O6 (no change proposed). `main.tex` md5 9c8ce8e3147f69194a8a59a2bc0d4460; `main.pdf` md5
e786678a5f3414a9f48ece75f9f53493, 72 pages; four pdflatex passes in `/tmp/refl_v6_rev1_191043` (SOURCE_DATE_EPOCH as in the writer's build): 0 errors,
0 warnings, 0 overfull or underfull boxes, no '??'; Author 'Curated by Paata Ivanisvili', Creator and Producer empty.

## Version 6: written, not yet audited (2026-12-10, paper writer)

- Written by the paper writer from the sixth-pass sources below; **not audited**. It incorporates the coordinator's verdict on the sixth
  pass (VERIFIED) and the coordinator's addendum of 10:13 PT, which records the clean confirmation blind F2 of Theorem I (committed in
  `f4ad510e` during this task).
- Files: `main.tex` md5 `75687543f9021192f3158b7f7343d3bc` (391,528 bytes, 2,613 lines); `main.pdf` md5 `a8ac31079f5dcae30f5a81e14b99e198`
  (960,797 bytes, below 1 MB), **72 pp.** (pdfinfo; v5: 65 pp.).
- v5 backups taken from git `HEAD` before editing: `/tmp/refl_v6_backup/main_v5.tex` (md5 `ce1c6aa0f39aae3e04a93f6739b1ef55`) and
  `/tmp/refl_v6_backup/STATUS_v5.md` (md5 `f90f32b7b97a2b5bc0de7cb714fc8409`). `HEAD` still holds these v5 files.
- Title unchanged: 'Reflectionless measures for Riesz transforms of codimension smaller than one: product measures and concentric spheres'
  (all new results concern product measures, so the title stays accurate).
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`, acknowledgment sentence once
  (unnumbered Acknowledgments subsection); no other company/product/tool names, e-mails or affiliations; the only URLs are `doi.org` links of
  DOIs (two new, for [CFiP] and [PT]); arXiv identifiers as plain text, as in v5.
- No git write command was run. Writes: `main.tex`, `main.pdf`, `STATUS.md` and ten new files in `code/`; scratch work only in `/tmp`.

### Sources (read only)

| file (`targets/reflectionless-products/`) | md5 |
|---|---|
| `constructor_F.md` | `4c3d5e23364d2cbc956162adcf27555a` |
| `audit_hostile_F.md` (VALID WITH FIXES: F1–F4, optional corollary) | `959e59e100a20fb7d009eee094ab256f` |
| `blind_statements_F.md` (level 1: R1–R3) | `c433c9a715a5fa4e2ffc84d25ca8c28a` |
| `blind_reconstruction_F.md` (R1–R3 proved; access disclosure) | `73ec1a288fd393df0b38160ff208d953` |
| `blind_statements_F2.md` (level 1: R1 only) | `09e8765ad44eff7e558ef20c6e39ecbb` |
| `blind_reconstruction_F2.md` (R1 proved; isolated packet) | `5cfbf7c3ca524fb8cd2a6e141df2e879` |
| `AUDIT.md` (coordinator; final reading, with the F2 record and the addendum) | `67253bdd76fbfadef478d207aae01166` (at the start of this task: `ed0d1a31933c0af92727d08e7c306a58`, without the F2 record) |
| `NOTE.md` (status line updated by the coordinator during this task) | `5ae8f334610d88f9447dcb7ee12ccc5a` (at the start: `08655d74fe54fc497c6d45263fe5b71f`) |
| `targets/ROLES.md` | `75d172d33b685f923181b853a76e43d5` |

Code read: `code_F/`, `code_hostile_F/`, `code_blind_F/`, `code_blind_F2/` (and `code_E/periodic_gap.py`, already in `code/` since v5).
Not used: `constructor_G.md` and `code_G/`, which belong to a later pass and appeared during this task.

### Name map (constructor F → paper)

| constructor F | paper | marker |
|---|---|---|
| Theorem I | Theorem IP (`thm:IP`), §1.8; proof §13.1 | both checks (R1) and the clean confirmation F2; the sentence in ℝ^d is ‡ |
| blind F: Lemma 1, Lemma 2, Proposition 3 | Lemma 13.2 (`lem:window`), Lemma 13.4 (`lem:average`), Proposition 13.5 (`prop:isolation`, eq. 13.6), constants (13.1) (`eq:CF`) | organization and constants of blind F; the decomposition (13.3) (`eq:windowsplit`) is common to F, blind F and F2 |
| Corollary I.1 | Corollary AC′ (`cor:ACp`) | both (R2(a)); "W_ν = c at every point of J" stays † through Remark 12.4 (`rem:AC`) |
| Corollary I.2 | Corollary M″ (`cor:Mpp`) | both (R2(b)) on the line; the sentence in ℝ^d † |
| Corollary I.3 | Corollary V″ (`cor:Vpp`) | both (R2(c)) on the line; the half-space sentence † (the blind had the line only) |
| Corollary I.4 | Corollary X″ (`cor:Xpp`) | † (audit only); the parts from X(ii) (bounded components) and X(iii) carry the marker of Theorem X |
| Corollary I.5 | Corollary 13.8 (`cor:structure`), summarized in §1.8 | † (audit only); F1 in (d) |
| Remark I.6 | Remark 13.10 (`rem:gapbound`), summarized in §1.8 | both (R3); F2 applied |
| Corollary I.7 | Corollary T″ (`cor:Tpp`) | first statement both (R2(d)); second statement (no finite union of at least two disjoint nondegenerate closed intervals) † |
| audit, optional corollary | Corollary 13.9 (`cor:perfect`) | † (proposed and proved by the audit only) |
| missing Lemma NS | statement (NS) in §14.1 | open; F3 applied in its discussion |
| blind remark: the hypothesis of Proposition TH is never satisfied | text after Corollary 12.8, end of the T′ paragraph in §1.7, Remark 13.11 (`rem:superseded`), Remark 13.7(b) | from the coordinator's "for the paper" |
| numerics of F, of the audit, of blind F and of F2 | Remark 13.12 (`rem:IPnum`), item (q) of §14.3 | [numerical] |

The constructor's "Theorem I" is renamed IP because Theorem I of the paper is the half-line identity. Existing letters, numbers, Problems 1–6
and Conjecture 1 are unchanged.

### Numbering changes (v5 → v6)

- New §1.8 "Isolated atoms" (`subsec:sixthresults`); old §1.8 Method → §1.9, §1.9 Scope → §1.10, §1.10 Verification → §1.11,
  §1.11 Organization → §1.12.
- New Section 13 "Isolated atoms" (`sec:isolated`): §13.1 Proof of Theorem IP, §13.2 Consequences; items (13.1) to Remark 13.12.
- Old Section 13 → Section 14: §13.1–§13.3 → §14.1–§14.3; Lemma 13.1 (`lem:gap`) → 14.1, Lemma 13.2 (`lem:freefield`) → 14.2,
  Remark 13.3 (`rem:poly`) → 14.3, Lemma 13.4 (`lem:slabatom`) → 14.4.
- Everything else is unchanged (comparison of the `.aux` labels of v5 and v6: 11 changed, as listed, 0 removed, 22 new).

### Changes from version 5

1. New §1.8 and new Section 13 (see the name map): Theorem IP with a sketch of the mechanism and of the difference from Proposition TH;
   Corollaries AC′, M″, V″, T″ and X″ with comments; a summary of Corollaries 13.8 and 13.9 and of Remark 13.10; (NS) as what remains
   open under (H1).
2. Proposition TH and Corollary AC1 (statements and † unchanged): after Corollary 12.8, "By Theorem IP, the hypothesis of Proposition TH is
   never satisfied, on either side of an atom; so Proposition TH is vacuous, and Corollary AC1 is superseded by Corollary AC′", plus a sentence
   on how the proof of IP differs (bound R_r by its value at r, divide by m(r) before averaging). The same is said at the end of the T′
   paragraph of §1.7 and in Remark 13.11; Remark 13.7(b) compares the two arguments.
3. (AC-atom) in §14.1 (statement kept): "Corollary AC′ proves (AC-atom), and Theorem IP proves the stronger statement that every atom is an
   isolated point of the support. With (AC-atom), Corollary M′ and Theorems V′ and X′ give Corollaries M″, V″ and X″." The v5 description of
   a putative counterexample is kept as history ("In the fifth version, a counterexample … was known to need …"), with the fat Cantor
   example; the paragraph ends with: a proof had to use more than the maximum principle, and the proof of IP uses the balance of forces on
   a window (§1.9).
4. Problem 1 (`prob:full`): title "Full support; answered under (H1)"; the discussion now says that Corollary M″ gives the answer under (H1)
   (by IP there are no atoms, and Theorem AC applies), and that without (H1) the problem is open because Lemma 3.4 is unavailable; the same
   update in the §14 introduction, in §1.1, after Proposition M, after Corollary M′ (the measures of its second statement do not exist), in
   Remark 8.13(b) and in §1.10.
5. New statement (NS) in §14.1 with its discussion: equivalent form via Corollary 13.8; it holds if A′ is countable; examples; no argument and
   no counterexample known; why the proof of IP does not apply; F3 (the vacuous clause deleted).
6. Other superseded v5 text updated: abstract tail; keywords (+ isolated atoms); §1.6 end; §1.7 introduction (the no-interior-atom assumption
   always holds); comments after Theorems V′ and X′ (their atom hypotheses can be deleted) and after Corollary T′ (accumulating atoms are
   isolated, Theorem IP); end of §1.7 ("The fifth version left open … The sixth version gives the negative answer"); §1.9 (new paragraph:
   mechanism, the new step credited to the write-up, the organization of Section 13 credited to the first blind reconstruction, novelty
   F4 with the audit's literature search, [PT] as closest work, [CFiP]); §1.10; §1.11 ("six passes"; new paragraph "Results added in
   version 6"; markers extended to §§1.6–1.8, Sections 11–13 and versions 4 to 6); §1.12; Remark 11.8(a) (Corollary V″); Remark 11.15(b)
   (by Corollary T″ both statements hold without m₁|supp ν ≪ ν, †); Proposition 12.5 comment ("By Corollary AC′, there is no such measure");
   Remark 12.9(a) (now refers to Theorem IP instead of Theorem R(c)); Problem 2 (V″, X″); Problem 3 and the paragraph after Lemma 14.1 (T″;
   endpoints in A′); Problem 4 (the singular continuous part is carried by A′, † Corollary 13.8); the growth paragraph after Conjecture 1
   († Corollary X″); §14.3 introduction; new item (q).
7. Bibliography: + [CFiP] J. A. Carrillo, A. Figalli, F. S. Patacchini, AIHP C 34 (2017) 1299–1308, doi:10.1016/j.anihpc.2016.10.004;
   + [PT] L. Prat, X. Tolsa, Ann. Acad. Sci. Fenn. Math. 40 (2015) 957–968, doi:10.5186/aasfm.2015.4055; both checked against Crossref.

### Code added (`code/`, byte-for-byte copies; 84 files in `code/`, largest new file 15,770 bytes)

| file | md5 | origin | rerun (fresh `/tmp/refl_v6_rerun_182121`, one thread, wall) |
|---|---|---|---|
| `check_window.py` | `4548adf1e872e1ed9e79507a4561aeaf` | `code_F/` (write-up) | 0.4 s |
| `check_window_output.txt` | `0aa8c3940be183e90343ed4c0353b673` | `code_F/` | identical |
| `check_hostile_F.py` | `4780d847b84fc916c634a98bb05dd3b0` | `code_hostile_F/` (audit) | parts A+D 11.7 s, B 2.3 s, C 43.4 s |
| `check_hostile_F_output.txt` | `4620500838a75273849c2cc3151002da` | `code_hostile_F/` | all numeric lines identical; the stored file also has quadrature warnings with an absolute path |
| `check_window_thmJ.py` | `5480d640bc12ee500143794b4b18dd82` | `code_blind_F/` (blind F) | 76.8 s |
| `check_window_thmJ_output.txt` | `ed93a3f2ccd492763b39a329902d4388` | `code_blind_F/` | identical |
| `check_window_lattice.py` | `d7bb0e68e0d48c99c37d1692d7a4ce54` | `code_blind_F/` | 0.4 s |
| `check_window_lattice_output.txt` | `6cbc5d6df28629738095a69443ae5ab5` | `code_blind_F/` | identical |
| `check_block_balance.py` | `ab71e66048794bd40b638835e460de12` | `code_blind_F2/` (blind F2) | 25.2 s |
| `check_block_balance_output.txt` | `f71efc463760fddd088978e555315f8d` | `code_blind_F2/check_block_balance.out` (renamed) | identical except the stored file's trailing blank line and timing lines |

`check_hostile_F.py` imports `periodic_gap.py` (in `code/` since v5, identical to `code_E/`). Python 3.12.3, numpy 2.5.5, scipy 1.18.1, mpmath
1.3.0. No new computations; only reproductions of stored outputs.

### Markers

- ‡ (new in the paper, seen by no check): the sentence in ℝ^d of Theorem IP and its proof (end of §13.1). Nothing else is ‡.
- † (one check of the sixth pass): the sentences in ℝ^d of Corollaries M″ and V″; the second statement of Corollary T″; Corollary X″;
  Corollary 13.8; Corollary 13.9; Remark 11.15(b) addition (via Corollary T″); "W_ν = c at every point" after Corollary AC′ (Remark 12.4, as
  in v5); statements resting on these carry the qualification (e.g. Problem 4, the growth paragraph).
- Verified by both checks: Theorem IP on the line (also by F2), Corollary AC′, the statements on the line of Corollaries M″ and V″, the first
  statement of Corollary T″, Remark 13.10.
- [numerical]: Remark 13.12, item (q).

### Proof details new in the paper

1. ‡ Theorem IP in ℝ^d (§1.8 statement; proof at the end of §13.1): Theorem A, supp(m_{d−1}⊗ν) = ℝ^{d−1}×supp ν, and the restriction of
   m_{d−1}⊗ν to ℝ^{d−1}×{p} is ν({p}) times the surface measure.
2. C₁ = |c| + C_F throughout §13.1 (blind F used the signed c + C_F in its Lemma 1 and Proposition 3); a harmless weakening, no marker.
3. Remark 13.10: the check that Proposition 13.5 applies with a = g (ν((0,r]) ≥ ν((g−δ,g+δ)) > 0 for r > g, δ = min(r−g, g)), the bounds
   4^β ≤ K and 2^β ≤ K, and the explicit form g ≥ (w/(K(N₀+C₁)))^{1/β} (F2); no marker.
4. Corollary 13.8(b): the proof goes through Theorem R(a) on the components of ℝ∖Ā (absolute continuity, endpoints of Λ_O Lebesgue-null,
   int S ∩ Ā = ∅); no new marker beyond the † of the corollary.
5. Remark 13.11 adds, as immediate consequences of Corollary AC′: Theorem R(c), Proposition 12.5 (FAT) and the second statement of
   Corollary M′ concern situations that do not occur; the atom hypotheses of Theorems V′ and X′ always hold; the endpoints not covered by
   Corollary T′ are the points of A′ that are limits of atoms from the side of the support (also used in §14.1 and §1.10).
6. Remark 11.15(b): both statements hold without m₁|supp ν ≪ ν, by Corollary T″ (marked †).
7. Small steps written out by the writer: the one-sided reduction in the proof of IP (the smaller of two radii); dominated convergence for
   (a/τ)^β 1_{(4a,1/2]} ≤ 4^{−β}; the converse "isolated point ⇒ atom" in Corollary AC′; J = (−n,n) in Corollary M″.

### Discrepancies between constructor F, the audit and the blind reconstructions, and their resolution

1. Constructor's Remark I.6 had a "g → 0 with the rest fixed" sentence; audit F2: state an explicit lower bound for the gap and drop the
   sentence. Applied (Remark 13.10, summary in §1.8).
2. C_F: constructor 4^β ν({½<|τ|≤1}) + (β/4)(4/3)^{1+β} ∫_{|τ|>1}|τ|^{−1−β}dν, blind (4^β+1) ν({½<|τ|≤2}) + β2^{β−1}∫_{|τ|>2}|τ|^{−1−β}dν; both
   bound |F| on [0,¼]. The paper uses the blind's (13.1); item (q) says which formula each script uses.
3. Range: g ≤ 1/16 (constructor) versus g₀ = 1/8 (blind); the paper uses 1/8. K_β = 2^β max{4^β3^{1−β}/(1−β), 2^β} (constructor) equals
   K = 8^β3^{1−β}/(1−β) (blind).
4. Signed versus absolute C₁: resolved by |c| + C_F throughout (item 2 above).
5. Averaging: the constructor averages over (0,s) and uses N₀ (admissibility of the atom); blind F averages over (a,2a) with dominated
   convergence; F2 over [s,2s]. The paper follows blind F, so the proof of IP does not use the admissibility of the atom (Remark 13.7(a));
   N₀ enters only Remark 13.10. The audit's check of the constructor's averaging step is reported in item (q).
6. Left side: reflection (constructor, blind F, paper) versus a mirror computation (F2); recorded in §1.11.
7. Constructor's I.1 includes "W_ν = c at every point of J"; the blind's R2(a) has Lebesgue-a.e. only. Kept † through Remark 12.4.
8. The ℝ^d forms: the coordinator lists that of I.2 as one-pass (†); that of I.3 is also one-pass, since the blind had only the line (†);
   the ℝ^d form of Theorem I was not stated by the constructor (‡ in the paper).
9. Audit F1 (Corollary 13.8(d)), F3 ((NS) discussion) and F4 (novelty, §1.9) applied; the optional corollary is Corollary 13.9 (†).
10. Blind F's access disclosure and the coordinator's acceptance are recorded in §1.11, followed by the outcome of F2 (main.tex line 507).

### Items for the auditors

1. The F2 sentence (`main.tex` line 507, §1.11, paragraph "Results added in version 6", beginning "This reconstruction proved Theorem IP on
   the line"): written from `blind_reconstruction_F2.md`, its record in `AUDIT.md` and the coordinator's addendum of 10:13 PT; it replaces the
   placeholder for the pending outcome. Please check its wording.
2. The ‡ sentence in ℝ^d of Theorem IP.
3. Marker choices: † on the half-space sentence of Corollary V″ (not in the coordinator's one-pass list, but the blind had only the line); †
   on Corollary 13.9 (audit proposal) and on the Remark 11.15(b) addition (it could be argued ‡); "W_ν = c at every point" kept †.
4. Remark 13.11 calls Proposition 12.5 (FAT) and Theorem R(c) vacuous as immediate consequences of Corollary AC′; the audit did not recheck
   FAT individually.
5. Item (q): precisions as in the scripts (`check_window.py`: Hurwitz weights 30 digits, rest double precision; `check_window_thmJ.py`: 15
   digits; `check_window_lattice.py`: 20 digits; `check_block_balance.py`: Hurwitz values 30 digits, direct sums double precision); all numbers
   quoted are present in the stored outputs.
6. Not touched: other papers with uncommitted changes by others in the working tree (`paper/chemotaxis-bound/`).

### Build report

Four pdflatex passes (pdfTeX 3.141592653-2.6-1.40.25, TeX Live 2023/Debian) in the fresh directory `/tmp/refl_v6_20261210_183542_a`, with
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`, so that CreationDate and ModDate are 2026-12-09 04:40:00 UTC as in v5 and the PDF is
reproducible (an independent build in `/tmp/refl_v6_20261210_183547_b` gave the same md5). Only `main.pdf` was copied back. 0 errors, 0 LaTeX,
package or pdfTeX warnings, 0 overfull or underfull boxes, no undefined references or citations, no '??' in pdftotext; pdfinfo: Title as
above, Author 'Curated by Paata Ivanisvili', Creator and Producer empty (as in v5), 72 pages; the acknowledgment sentence occurs once.

## Version 5: FINAL (2026-12-10 15:51 UTC) — both v5 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v5.md`): PASS — the 19 replacements applied to the audited source reproduce `main.tex` byte for byte; [BHS, §4.4] correct (Theorem
4.4.7 there covers −|x−y|^{1−β}). Audit 2 confirmation (`AUDIT_paper_2_v5.md`): PASS — its fixes in place (1, 4 in substance); the other changes correct; 15 changed lines;
optional note: the second \onepass in Theorem X′ is redundant (left as is). Final files: `main.tex` md5 `ce1c6aa0f39aae3e04a93f6739b1ef55`, `main.pdf` md5
`0039190ad59d2dc701277dad1bf85f26`, 65 pages. Title unchanged.

## Version 5, revision 1 (coordinator, 2026-12-10 15:46 UTC) (confirmed)

Both v5 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v5.md`: R1–R7, 17 pairs; audit 2 `AUDIT_paper_2_v5.md`: 4 fixes); no mathematical error. Revision 1 =
19 exact replacements: 'repulsion by the exterior mass' (a1 R1 = a2 #2); the multiplier c → b in Corollaries W′, M′ and proofs (a1 R2a–e); Theorem V′ needs
supp ν = [0,∞) (a1 R3a–c); the version-4 record rephrased as history (a1 R4); a1 R5 main variant — Theorem X′ and Corollary T′ were not among the blind statements and
were checked by the audit only: moved to the one-check list, \onepass on X′ (subsumes a2 #1; the coordinator's fifth-pass ledger corrected accordingly in AUDIT.md);
item (p) precision statements (a1 R6a–b; a2 #4 in substance); 'item (p) of §13.3' (a1 R7); [BHS, §4.4] twice (a2 #3). `main.tex` md5 `ce1c6aa0f39aae3e04a93f6739b1ef55`;
`main.pdf` md5 `0039190ad59d2dc701277dad1bf85f26`, 65 pages; four pdflatex passes in `/tmp/refl_v5_rev1_154523`: 0 errors, 0 warnings, 0 overfull or underfull boxes,
no '??'.

## Version 5: written, not yet audited (2026-12-10 15:20 UTC)

- Written by the paper writer from the fifth-pass sources below; **not audited**.
- Files: `main.tex` md5 `94ddd4f2b53b4027f819c5527d6f0e6b` (348,124 bytes); `main.pdf` md5 `6dfbc779aa7ffa6d0623aa6afa003b85` (899,572 bytes), **65 pp.**
  (pdfinfo; v4: 57 pp.). Build: four pdflatex passes in a fresh `/tmp/v5build`, only `main.pdf` copied back: 0 errors, 0 warnings, 0 overfull or
  underfull boxes, no undefined references, no '??'.
- Title unchanged: 'Reflectionless measures for Riesz transforms of codimension smaller than one: product measures and concentric spheres' (all new
  results concern product measures, so the title stays accurate).
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`, acknowledgment sentence once; no other
  company/product/tool names, e-mails, affiliations; the only URLs are `doi.org` links of DOIs (as in v4).

### Sources (read only)

| file (`targets/reflectionless-products/`) | md5 |
|---|---|
| `constructor_E.md` | `c25d0d56cb0ed7d8960d0cab63dce48b` |
| `audit_hostile_E.md` (VALID WITH FIXES, m1–m6) | `21c001289ef6220cd06dbbfd1f506335` |
| `blind_statements_E.md` | `b0601caa75bb293e70ef289056bc4240` |
| `blind_reconstruction_E.md` | `d35f77721e0f7da94ad8de7a103f240f` |
| `AUDIT.md` (coordinator) | `548d1ddac4d1172f9f113e191968fbff` |
| `targets/ROLES.md` | `75d172d33b685f923181b853a76e43d5` |

### Name map (constructor → paper)

| constructor | paper | marker |
|---|---|---|
| Theorem MP (blind's stronger form: max at every point of supp ν ∩ I) | Theorem MP (`thm:MP`), proof §12.1 | verified by both |
| Lemma 3.1 / blind Remark 2 (cusp) | Lemma 12.3 (`lem:cusp`) | both |
| Theorem AC0 | Theorem AC (`thm:AC`) | both; "W_ν = c everywhere on J" (blind only) is Remark `rem:AC`, † |
| Theorem S (structure) + Prop. E + blind (c′) | Theorem R (`thm:R`) (renamed: "Theorem S" is taken by self-similar measures) | both |
| Corollary W′ (with zero measure, m5) | Corollary W′ (`cor:Wp`) | both |
| FS (prob:full under (H1), Ā Lebesgue-null) | Corollary M′ (`cor:Mp`) | both |
| HL″ | Theorem V′ (`thm:Vp`) | both |
| G′ | Theorem X′ (`thm:Xp`) | both; inherits † of X(ii) bounded components and X(iii) (m4) |
| T′ ("from the side of the support", m3) | Corollary T′ (`cor:Tp`) | † inherited from Lemma `lem:dirichlet`(c) (m4) |
| Proposition TH | Proposition `prop:TH` | † (hostile only) |
| Corollary AC1 | Corollary `cor:AC1` | † (hostile only) |
| §5.1 fat-set statement | Proposition `prop:FAT` | † (coordinator lists it in neither group) |
| MP uniqueness | Remark `rem:MP`(b) | † (hostile only) |
| monotone minimality, physical reading, credits | Remark `rem:MP`(c),(d),(e) | both / m6 |
| §6 numerics, hostile and blind checks | Remark `rem:AFnum`, item (p) of §13.3 | [numerical] |

### Changes from version 4

1. New §1.7 "Atom-free intervals" (statements MP, AC, R, W′, M′, V′, X′, T′; summary of TH/AC1; (AC-atom) as the remaining question) and new
   Section 12 "Atom-free intervals" with full proofs (MP Steps 1–5 by quantile interpolation + Frostman; cusp lemma; AC; R; FAT †; W′, M′, V′, X′, T′;
   TH †, AC1 †; Remark `rem:AFnum`).
2. Superseded v4 text revised: end of §1.6 (absolute-continuity paragraph); Remark `rem:M`(b); Remark `rem:V`(a) (points to V′); Remark `rem:T`(b)
   (T′); §13 intro (prob:full status); after Problem `prob:full`: status under (H1) and the v4 "missing statement" rewritten as (AC-atom), with
   hostile m1 (strict minima dense in Ā∩J, not J) and m2 (example rebuilt with Λ(x) = |K∩(−∞,x]| for a fat Cantor set K); answer to Problem
   `prob:halfline` (V′, X′); paragraph after Lemma `lem:gap` (T′); growth paragraph (X′).
3. Abstract (tail rewritten: absolute continuity on atom-free slabs, maximum principle, V′/X′/M′ consequences, open questions now "weighted hyperplane
   in the interior of the support" and the local integrability assumption); keywords (+ maximum principle, displacement convexity); §1.8 Method
   (new paragraph with m6 credits and novelty: "ingredients known; application new as far as we can tell"); §1.9 Scope; §1.10 Verification ("five
   passes", new paragraph "Results added in version 5", markers extended to versions 4 and 5); §1.11 Organization; §13.3 intro and new item (p).
4. Bibliography: + [BHS], [CCH], [CFP], [CSW], [DOSW], [Mc], [ST].

### Code added (`code/`, byte-for-byte copies; 74 files in `code/`, largest new file 7,845 bytes)

| file | md5 | origin | rerun (1 thread, fresh `/tmp/v5time`, wall) |
|---|---|---|---|
| `periodic_gap.py` | `6abf72819d337fa2699b807a181b7f8b` | `code_E/` (constructor) | 20.9 s |
| `periodic_gap_output.txt` | `d3a8616c35feba5fcc141e2f80504ac3` | `code_E/` | rerun differs only in residual columns (≤ 1e-13 level) |
| `extrapolate.py` | `99dc115e8684e8a508b43e56834fc39c` | `code_E/` | < 0.1 s |
| `extrapolate_output.txt` | `8130ff51ed76908a1326872edcf27aae` | `code_E/` | identical |
| `gap_vs_weight.py` | `52df6cb82f119e4bc5a9dd848a240464` | `code_E/` | 15.0 s |
| `gap_vs_weight_output.txt` | `22017c0993e12d98f686a4d29389955e` | `code_E/` | differs only in residual column (≤ 4e-14) |
| `test_energy_discrete.py` | `abeae9cc58fbb1af78704f8a5d9868ac` | `code_hostile_E/` (adversarial audit) | 48.7 s |
| `test_energy_discrete_output.txt` | `b53e7bcb288b50aa45cc97c55d413c05` | `code_hostile_E/` | identical except a trailing line `DONE` in the stored file |
| `check_periodic_gap.py` | `d8c891cb82c7474af9703973c15e5583` | `code_hostile_E/` | 9.0 s |
| `check_periodic_gap_output.txt` | `2a4c9cf64d319decad881d64f890320e` | `code_hostile_E/` | identical |
| `check_thmJ_V.py` | `8f7979bdaa54e53cc8111c53f8a5e7ea` | `code_blind_E/` (blind reconstruction) | 2.8 s |
| `check_thmJ_V_output.txt` | `b46ac4196019da761abefac0a1ed46c0` | `code_blind_E/check_thmJ_V.out` (renamed) | identical |

`extrapolate.py` reads `periodic_gap_output.txt` from the working directory; `gap_vs_weight.py` imports `periodic_gap`. Not copied:
`code_hostile_E/debug_convexity.py` (debugging only). No new computations.

### Items for the auditors

1. Proof of Theorem MP, Step 4 (monotone convergence for the right derivative; the change of variables g̃ = g∘F₀) and Step 5 (closedness gives the
   blind's every-point form directly, instead of the blind's localization). Remark `rem:MP`(b) was corrected by the writer: Φ is not concave along
   linear interpolation (the kernel −|x|^{1−β} is conditionally positive definite); the text now only says the reflectionless condition is a
   first-order condition for transport.
2. Lemma `lem:cusp` is stated with o(|t−p|) (dominated convergence; the blind wrote O(|t−p|), the constructor o(r^{1−β})).
3. Proof of Corollary T′: the argument that (b, b+δ′) ⊂ supp ν was rewritten by the writer (two gap points x′ < x with support between them).
4. Theorem X′ proof relies on the constructor/audit claim that absolute continuity enters the proofs of X, Y, AH(a), Z(i) only at the start of X(ii)
   and through Theorem V (n = 0); the converse directions use that m₁|supp ≪ ν implies no interior atom (via Theorem R(d)).
5. Bibliographic details not checked by the writer: [BHS, Theorem 4.4.8] (quoted from the hostile audit); [ST] (from memory); [La] cited without
   a chapter. [Mc], [CFP], [CCH] (Remark 3.4), [CSW], [DOSW] checked against publisher/arXiv metadata.
6. Marker decisions: Proposition `prop:FAT` marked † (listed in neither verified group); Remark `rem:AC` † (blind only); uniqueness in
   `rem:MP`(b) † (hostile only); no ‡ was needed in the v5 material.
7. Remark `rem:AFnum` and item (p) quote only numbers present in the stored outputs.

## Version 4: FINAL (2026-12-10 14:00 UTC) — both v4 auditors confirmed revision 1 (PASS, PASS)

Audit 1 confirmation (`AUDIT_paper_1_v4.md`): PASS — the 11 replacements applied to the audited source reproduce `main.tex` byte for byte; the two other changes
correct (Remark 8.6(b) matches Corollary Y, reflections included; the legend sentence only extends the † and ‡ qualifications). Audit 2 confirmation
(`AUDIT_paper_2_v4.md`): PASS — its fixes in place (F3(b), F6 exactly, the rest in substance); W_ν ≡ 2/β verified (Lemma 8.3 with γ = β/2 − 1, p = −β/2, A = 0;
a direct Beta-integral check agrees). Final files: `main.tex` md5 `4dc20d0dea52b09d8bf41e707d52bdfb`, `main.pdf` md5 `e36a69ca5b91a5af231819e920bacaef`, 57 pages.
Title unchanged: 'Reflectionless measures for Riesz transforms of codimension smaller than one: product measures and concentric spheres'.

## Version 4, revision 1 (coordinator, 2026-12-10 13:55 UTC) (confirmed)

Both v4 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v4.md`: R1–R9; audit 2 `AUDIT_paper_2_v4.md`: F1–F7); no mathematical error. Revision 1 = 11 exact
replacements (each Old occurred once): Remark 11.13(b) 'W_ν ≡ 2/β on (0,∞) (Lemma 8.3(a),(c)) but W_ν(0−) = −∞' (a1 R1 constant with a2 F4 notation);
'which can be singular near 0, like the measures ν_{λ,κ} of Theorem L(ii)' (a1 R2 ≈ a2 F5); Remark 8.6(b) 'the only k-reflectionless measures' (a1 R3 = a2 F3a)
and 'a closed half-line minus one bounded open interval contained in it' (a2 F3b); §1.7 credit: Theorem U known in substance (BKK Thm 3 with Lemmas weyl and
edge), only the Choquet–Deny proof new (a1 R4 ≈ a2 F2); Remark 11.7(b) 'positive in the half-space' (a1 R5); [CLZC] arXiv order, published order L. Zhang,
C. Li, W. Chen, T. Cheng (a1 R6 ≈ a2 F7); Remark 11.20(b) computed sets listed, below-threshold only for {0, 0.5, 0.9} (a1 R7); Remark 11.22(b) '1.7·10⁻⁵ …
largest deviations at d = 0.9' (a1 R8 ≈ a2 F1); item (o) quadrature only for the two three-atom sets and one two-atom measure (a1 R9); legend: 'Statements that
rest on marked statements carry the same qualification.' (a2 F6). `main.tex` md5 `4dc20d0dea52b09d8bf41e707d52bdfb`; `main.pdf` md5
`e36a69ca5b91a5af231819e920bacaef`, 57 pages; four pdflatex passes in `/tmp/refl_v4_rev1_135414`: 0 errors, 0 warnings, 0 overfull or underfull boxes, no '??'.

# Status — paper/reflectionless-products

## Version 4: written, not yet audited (2026-12-10 05:20 PT)

- Version 4 is written by the paper writer and has **not been audited**. It adds the fourth-pass results
  (coordinator's verdict, fourth pass, in `targets/reflectionless-products/AUDIT.md`: VERIFIED; N060 PARTIAL
  (stronger)) with full proofs.
- Files:
  - `main.tex`, md5 `8c73eafba40cc524fc78d8e013a06af6` (302,621 bytes).
  - `main.pdf`, md5 `28cbabb578a8e5ef59437d124bba0d4f` (831,806 bytes), **57 pp.** according to pdfinfo (version 3: 42 pp.).
- Title: **kept**, "Reflectionless measures for Riesz transforms of codimension smaller than one: product measures
  and concentric spheres". The new results are about product measures and are covered by it, and the title
  claims no more than the paper proves. The running head and pdftitle are unchanged.
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`
  are unchanged. The acknowledgment the prescribed acknowledgment sentence occurs exactly once. No
  other company, product or tool names: a numerical library name in item (o) was removed before the final build.
  No e-mail addresses, affiliations or URLs. The DLMF entry lost its `\url` (it now says "online edition"). DOIs
  are kept as `doi:` links, as in version 3.
- Build: four pdflatex passes in the fresh directory `/tmp/rp_v4_final3_1796908765`; only `main.pdf` was copied
  back. 0 errors, 0 LaTeX warnings, no undefined references or citations, no "??" in the log or the PDF text,
  no overfull and no underfull boxes. Two layout commands are new: `\raggedbottom` in the preamble and
  `\enlargethispage{2pt}` after `\maketitle`. amsart has `\parskip=0pt`, so without them page 1 was 1.3 pt too
  high and page 10, a single paragraph with tall inline formulas, was underfull.
- No git writes. Writes only in `paper/reflectionless-products/`: `main.tex`, `main.pdf`, `STATUS.md` and 17 new
  files in `code/`. Nothing under `targets/` and none of the audit reports or audit code folders were edited.
- Owner directive on constants respected: no constants were chased, improved or re-derived. The values quoted are
  those of the source outputs, and the only computations run were the copied scripts.

### Sources (md5 at the time of writing; read only)

| File | md5 | Use |
|---|---|---|
| `targets/reflectionless-products/constructor_D.md` | `cd82679ef51310d638fb6aa3fe2a0e02` | statements and proofs of §11, with the fixes below |
| `targets/reflectionless-products/audit_hostile_D.md` | `d36ae59020d7d2eaff53de2e9b2240f7` | M1 and m1–m5 applied (table below) |
| `targets/reflectionless-products/blind_reconstruction_D.md` | `051b83c3e05eb32530afaa630f3c71d2` | adopted: proof of Theorem T(i) (window average), m₀ < 1 by log-convexity of Γ |
| `targets/reflectionless-products/AUDIT.md` | `b257bbfcc67491554ca8b98e8e6c0214` | sections "Blind reconstruction D", "Hostile audit D", "Coordinator's verdict, fourth pass" |
| `targets/reflectionless-products/blind_statements_D.md` | `7902c724db4dcf094998d12bc2adc9fa` | names R1–R6 only |
| `targets/ROLES.md` | `75d172d33b685f923181b853a76e43d5` | rules, owner directive on constants |
| `code_D/` (20 files, `__pycache__/` excluded) | `11c2fc3bfc57294dfb982af41e78d942` | md5 of the sorted `md5sum` listing |
| `code_hostile_D/` (4 files) | `cec3ffdb381e04db44dfdafd9ca92cf4` | same |
| `code_blind_D/` (4 files) | `b083c8c9e4a95eddc348a6e34c5af91a` | same; not copied |

### Map: paper (version 4) → fourth-pass items

| Paper | `constructor_D.md` | Blind | Checked |
|---|---|---|---|
| Theorem T (`thm:T`), proof in §11.4 | Theorem GAP, Corollary E | R3 | both; the blind's proof is used |
| Theorem U (`thm:U`) | Theorem HL′ | R1 | both; known for functions [BKK, Thm 3] |
| Theorem V (`thm:V`) | Theorem HL | R2 | both |
| Corollary W (`cor:W`) | Corollary GAP2 | — | both, per the coordinator's verdict |
| Theorem X (`thm:X`) | Theorem G | R4 | both, except the representation on the bounded components in (ii) and (iii): audit only (†) |
| Corollary Y (`cor:Y`) | Corollary G1 | R4 | both |
| Theorem Z (`thm:Z`), Theorem 11.17 (`thm:AH`), Lemma 11.16 (`lem:SA`) | Theorem AH, Lemma SA | R5 | both |
| Theorem 11.21 (`thm:IA`) | Theorem IA | R6, outline | audit in full, reconstruction at outline level (†) |
| Lemmas 11.1, 11.2, 11.3 (`lem:Lu`, `lem:mollify`, `lem:weyl`), 11.6 (`lem:edge`) | Lemmas 1, 2, P; edge lemma | used in R1 | audit (m1 fix) |
| Lemmas 11.9–11.12 (`lem:ext`, `lem:HS`, `lem:contfield`, `lem:dirichlet`) | Lemmas 3, HS, 4, D | — | audit; Lemma 11.12 marked (†) |
| Proposition 11.14 (`prop:selfsimedge`) | Proposition 6.1 | — | (†) |
| After Problem 1 (missing statement) | Lemma AC (missing) | — | m5 wording |

### Changes from version 3

- New §1.6 "Gaps, half-lines and finitely many gaps" with the lettered statements T, U, V, W, X, Y and Z, plus
  Theorem 11.21 in prose (†).
- New Section 11 "Gaps, half-lines and finitely many gaps" with full proofs. §11.1 covers measures to functions
  (Lemmas 11.1–11.3 and the edge Lemma 11.6), §11.2 the Martin representation (Theorems U and V), §11.3 exterior
  data (Lemmas 11.9–11.12), §11.4 gaps (Theorem T, Corollary W, Proposition 11.14), §11.5 finitely many gaps
  (Theorem X, Corollary Y), §11.6 atoms followed by a half-line (Lemma 11.16, Theorem 11.17, Theorem Z) and §11.7
  an interval, an atom and a half-line (Theorem 11.21). The old Section 11 is now Section 12.
- r_* > 2 is proved by 𝒬(2) ≥ 2^{−β}m₀ together with m₀ < 1, and m₀ < 1 is shown in two ways: directly, by
  m₀ = 𝒬(1) < 𝒬(0) = 1, and by the log-convexity of Γ (the blind's argument).
- Problem 3 (`prob:gaps`) is retitled "Gaps; answered under (H1)", and the paragraph after Lemma 12.1 now says
  what Theorem T gives and what remains open (equality at non-atom endpoints; no (H1)). Conjecture 1 and the
  stronger lower bound are stated to hold in the class of Theorem X (Theorem X(v)). Problems 1, 2 and 4 and the
  growth paragraph get the new results. The missing statement (Lemma AC) is added after Problem 1 with the
  hostile's m5 wording and its conditional consequences.
- Updated: abstract (last sentences), keywords (Martin representation, Poisson kernel), §1.1, §1.4 (sentence on
  Problem 1), §1.7 method, credits and novelty paragraph, §1.8 scope, §1.9 verification ("four passes", a part
  "Results added in version 4", the markers), §1.10 organization, Remark 8.6(b), Remark 8.13(b), the §12
  introduction, the numerics introduction and a new item (o).
- Markers (defined in the preamble and explained in §1.9): `\onepass` = (†), `\newinpaper` = (‡), `\numerical` = [numerical].
- Bibliography: added [BB], [BKK], [Bu], [CD], [CLZC], [De], [FW]; DLMF URL removed.
- Hostile fixes: M1 (credits of Lemma 11.3 to the fractional Weyl lemma [BB, p. 65], [FW, Lemma 2.6],
  [Fa, (2.5)], and of Theorem U for functions to [BKK, Theorem 3], with the Choquet–Deny route described as
  different), m1 (O_ε is an open interval, Lemma 11.2(c)), m2 ("for every sufficiently small δ > 0" in
  Theorem 11.21), m3 (constant in the half-line Poisson kernel bound), m4 (authors of [CLZC]), m5 (two
  statements about Lemma AC). In addition, in Lemma 11.9(b) the exponent of C₁ is 1+σ (the source had 1+β).

### Code inventory (new in `code/`; copied byte for byte, rerun from the fresh copy `/tmp/v4code`)

Rerun settings: one thread (`OMP_NUM_THREADS=1` and the like), 15-minute timeout per run. All 11 outputs are
identical to the source outputs and to the stored files (checked with `cmp` and md5). Run times are wall clock.

| File | md5 | Origin | Run time |
|---|---|---|---|
| `check_kernel_tail.py` | `b6fa20f3f69519148efb7bd7f9ad34ab` | `code_D/` (constructor) | 0.6 s |
| `r_star_scan.py` | `903e8c939b99acf86aae602ce4505c93` | `code_D/` (constructor) | 1.5 s |
| `atoms_halfline.py` | `5bedf8944ce7daf52c0abc5094cbbcb4` | `code_D/` (constructor) | 0.9 s, 1.2 s, 1.7 s (β = 0.3, 0.5, 0.8) |
| `interval_atom.py` | `d3583861064524c4d27f6acc1ec9830d` | `code_D/` (constructor) | 20.9 s, 20.1 s, 20.2 s (curve, β = 0.3, 0.5, 0.8); 4.8 s (conv, β = 0.5) |
| `indep_rstar.py` | `83c98283b1159e8d0d22343c6b33d7aa` | `code_hostile_D/` (adversarial audit) | 10.3 s |
| `indep_phi_poisson.py` | `f46ba561cb83d2becdd3afa603c24a70` | `code_hostile_D/` (adversarial audit) | 0.4 s |
| `check_kernel_tail_output.txt` | `b5308f3a77ffff8a4c394feddeaf8532` | = `code_D/check_kernel_tail.out` | |
| `r_star_scan_output.txt` | `de38e3bfca8d34897aef8b90fe2f0284` | = `code_D/r_star_scan.out` | |
| `atoms_halfline_b03_output.txt` | `e9d996f2d94faedb718a6c7d613e4e05` | = `code_D/atoms_halfline_b03.out` | |
| `atoms_halfline_b05_output.txt` | `a9f41bfeb3304ab9ce4f08da03534ca1` | = `code_D/atoms_halfline_b05.out` | |
| `atoms_halfline_b08_output.txt` | `116498a59b02d22bd38a5e3cbb9fff03` | = `code_D/atoms_halfline_b08.out` | |
| `interval_atom_curve_b03_output.txt` | `e9de4841cc6578cb152fb081da40d836` | = `code_D/interval_atom_curve_b03.out` | |
| `interval_atom_curve_b05_output.txt` | `0e93b38da355ee03ca0435567b91b5db` | = `code_D/interval_atom_curve_b05.out` | |
| `interval_atom_curve_b08_output.txt` | `1252c22fd6c8f4367a55353a295a2202` | = `code_D/interval_atom_curve_b08.out` | |
| `interval_atom_conv_b05_output.txt` | `fb5d80c3b4483699ea7e8bef95ef006d` | = `code_D/interval_atom_conv_b05.out` | |
| `indep_rstar_output.txt` | `132455f9e52726c941c3acae48b4f13b` | = `code_hostile_D/indep_rstar.out` | |
| `indep_phi_poisson_output.txt` | `138f331ed5095bf9fbc9da8faebca44f` | = `code_hostile_D/indep_phi_poisson.out` | |

Every run exited with code 0. `interval_atom.py` prints a floating-point warning (divide by zero in `log1p`,
line 87) on stderr in each of its four runs; stdout is unaffected and identical to the source outputs. The other
scripts in `code_D/` (`check_kernel.py`, `field_check_dps30.py`, `two_atoms.py`) and `code_blind_D/` were not
copied, and the paper quotes no value from them. All files are far below 1 MB.

### Items for the auditors

1. Theorem 11.21 (interval + atom + half-line) was checked in full by one pass only (the hostile audit); the blind
   reconstruction gave an outline. It is marked (†), with the quantifier "for every sufficiently small δ > 0".
2. Also marked (†): Lemma 11.12 (Dirichlet problem, hostile only), the representation on bounded components in
   Theorem X(ii) and Theorem X(iii) (the blind's R4 did not cover them), Proposition 11.14, Remarks 11.7(b),
   11.8(b) and 11.15(b), and the Lemma 11.12(c) and Proposition 11.14 references in Remark 11.13(b).
3. Marked (‡), my own additions that no check saw: the sentence after Lemma 11.16 (the sign pattern of ϑ read
   through Lemma 12.1), the d → 0 heuristic in Remark 11.22(a), and the Corollary Y sentence in Remark 8.6(b).
   Also mine but unmarked: the restated wording of the abstract, the introduction and §12, and the remark in
   §1.4 that Proposition M answers Problem 1 under (H1) if m₁ ≪ ν (already in the version 3 text after Problem 1).
4. Bibliography details not in the sources, supplied from memory and unverified: the titles and the issue
   numbers ("no. 1") of [BB] and [FW] (the sources give journal, volume, year and pages or article number; no
   DOIs given, none invented), and the title of the Choquet–Deny note [CD] (the sources give only C. R. Acad.
   Sci. Paris 250 (1960), 799–801). Also to check: the issue of [BKK] (omitted), its Theorem 3 (quoted from the
   hostile audit), and the author order of [CLZC] (W. Chen, C. Li, L. Zhang, T. Cheng, as in `AUDIT.md`; the
   hostile audit also mentions the order L. Zhang, C. Li, W. Chen, T. Cheng for the published version). The
   title of [De] follows `constructor_D.md`.
5. The DLMF `\url` was removed to comply with the no-URL rule. The entry now says "online edition".
6. Title kept (see above); the auditors may prefer a subtitle that mentions half-lines and gaps.
7. The proof of Theorem T(i) is the blind's (window average with ν = ν_n + ν_f). The constructor's proof is not
   reproduced.
8. Numerical item (o) and Remarks 11.20(b) and 11.22(b) quote the stored outputs. The precisions given (digits of
   the scripts: 40, 20, 20, 30; others in double precision) were read from the script sources.
9. Layout: `\raggedbottom` and `\enlargethispage{2pt}` were added to remove one overfull and one underfull vbox
   (see Build).

## Version 3: FINAL (2026-12-09 13:28 PT; both version-3 paper audits passed with fixes and both confirmed version 3, revision 1 with PASS: `AUDIT_paper_1_v3.md` and `AUDIT_paper_2_v3.md`, sections "Confirmation round (version 3, revision 1)"; `main.tex` md5 `38e02480a8f836736aee69e4205e9193`, `main.pdf` md5 `ef982c08fb0c937740525d6f2c2234aa`, 42 pp.)

### Version 3, revision 1 (confirmed; 2026-12-09 13:22 PT)

- Both version-3 paper audits returned PASS WITH FIXES (wording only). They audited `main.tex` md5
  `cdec107cf6cf0f859322115b261256b8` and `main.pdf` md5 `f1a18bd486d4239f704fd26c9d1c4c86` (42 pp.). Reports
  (committed in 6ce75b94, not edited):
  - `AUDIT_paper_1_v3.md` (F1–F4), md5 `0b04085b2ace810bd55977e2765907a5`;
  - `AUDIT_paper_2_v3.md` (R1–R4), md5 `d2aa28dd26a8399ef2f13ce612c43d17`.
- Files after revision 1:
  - `main.tex`, md5 `38e02480a8f836736aee69e4205e9193`.
  - `main.pdf`, md5 `ef982c08fb0c937740525d6f2c2234aa`.
  - **42 pp.** according to pdfinfo (unchanged).
- Build: four pdflatex passes in `/tmp/v3r1build`; only `main.pdf` was copied back. No errors, no LaTeX warnings, no
  undefined references or citations, no overfull and no underfull boxes.
- `git diff` against the audited `main.tex` changes exactly six lines, one for each fix location below, and nothing
  else.
- Unchanged: the author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, pdfauthor, and the
  acknowledgment the prescribed acknowledgment sentence
- No git writes.

### Fix table

| Audit | Item | Location | Done |
|---|---|---|---|
| 1 | F1 | Abstract, sentence on self-similar measures | Yes, F1's text. "Mild energy condition" becomes "local integrability condition", the body's name for (H1). "As conjectured in the second version" becomes "which settles, for these measures, the growth conjecture of the second version of this paper and the stronger bound asked there". The (H1) qualifier ("when the growth exponent is at least β") is kept. |
| 2 | R2 | Abstract, last sentence | Yes: "that are not self-similar" deleted. |
| 1, 2 | F2, R1 (merged) | §9, first paragraph | Yes, R1's text: "for $n\ge1$ (so that $\omega_0=2$)". F2's "(so $\omega_0=2$)" says the same. |
| 2 | R3 | §1.7 Scope | Yes, R3's text: "and not self-similar" deleted; "settles the self-similar case under (H1)" replaced by the lower bound $cR^{1+\beta/2}$ for self-similar measures, under (H1) if the exponent of self-similarity is at least β. |
| 1 | F4 | §1.6, last paragraph | Yes, F4's text: "the Poisson summation argument for $\Sigma_\lambda(1)>0$ (which we justify by Fejér's theorem)". |
| 2 | R4 | §11.3(m) | Yes, R4's text: "grid of the closed strip $\beta\le\Re z\le1+\frac\beta2$". Also, following audit 1's S2 for the same sentence, the Im z range is now the computed one, $[-10^5,-10^{-6}]$ (the script evaluates at $\kappa-\mathrm i\xi$), "which also covers $\Im z\in[10^{-6},10^5]$ since $\cB(\bar z)=\overline{\cB(z)}$". |
| 1 | F3 | §11.3(n) | Yes, F3's text: the quantity is "computed from the same two Fourier modes rather than by quadrature". |

### Optional suggestions

- Audit 1, S2: applied together with R4 (above).
- Audit 1, S1, S3, S4, S5, S6: not applied. They are optional, and the revision is limited to the required fixes.
- Audit 1, S7 (packaging, for the coordinator): the working-tree `main.pdf` is now the revision-1 PDF. `code/__pycache__/`
  (git-ignored) is left in place.
- Audit 2, S1: not adopted. It is a new result (the exponents of Theorem L(ii) fill $(1+\frac\beta2,1+\beta)$), it is
  the auditor's own argument, and the three passes did not check it.
- Audit 2, S2: superseded by F1's wording. S3 (the letter $h$) and S4 (an explanation of the λ = 1.01 exception from
  the auditor's own computations) are not applied.

### Draft flags

The eight items flagged in the draft record below were checked by both audits and need no change. Audit 1 confirms the
[La] location (Landkof (1.1.3), Chapter I, §1, p. 45) and DOI, and the reading of DLMF 5.11.9. Audit 2 says all
eight are resolved.

## Version 3: draft (awaiting paper audits; 2026-12-09 12:29 PT)

- Version 3 is written in place (`main.tex`, `main.pdf`). Version 2 was FINAL (30 pp.), and its record is kept
  unchanged below ("Version 2: FINAL").
- Files:
  - `main.tex`, md5 `cdec107cf6cf0f859322115b261256b8`.
  - `main.pdf`, md5 `f1a18bd486d4239f704fd26c9d1c4c86`.
  - **42 pp.** according to pdfinfo (version 2 had 30).
- Build: four pdflatex passes in `/tmp/v3build`; only `main.pdf` was copied back. No errors, no LaTeX warnings, no
  undefined references or citations, no overfull and no underfull boxes.
- Unchanged: the author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, pdfauthor "Curated by Paata
  Ivanisvili", the acknowledgment the prescribed acknowledgment sentence; no company names, e-mail
  addresses or affiliations.
- Changed: the title (and pdftitle) is now "… codimension smaller than one: product measures and concentric spheres"
  (flagged below).
- No git writes.

### Sources (md5)

| File | md5 | Use |
|---|---|---|
| `targets/reflectionless-products/AUDIT.md` | `9786b07904e54e06f86d28d987d6f1f2` | "Third pass", "Coordinator's verdict, third pass": VERIFIED C1/C2, C3, C5, C6 |
| `constructor_C.md` | `a69e030669a4a0c0a1e0c916a57de4ec` | statements and first proofs |
| `audit_hostile_C.md` | `c5acf0fcf217e36ebe9cc23925a9cb5c` | every fix applied (table below); m4 as a remark |
| `blind_reconstruction_C.md` | `6ee4dfc2fa03a1f05faf0ce86918ef63` | adopted: strict monotonicity of Σ_λ, Poisson summation for Σ_λ(1)>0, energy identity for C6 |
| `code_C/` (10 files) | `f05197fad6d835f1570eb7d4099c622c` | md5 of the sorted `md5sum` listing |
| `code_hostile_C/` (8 files) | `bec3da49bab466b27ac4d84968f0128b` | same |
| `code_blind_C/` (8 files) | `e6dcef116d6da892a33641087b7055fa` | same |

### Map: paper numbering (version 3) → third-pass items

| Paper | Content | Constructor C | Blind C |
|---|---|---|---|
| §1.5, Theorem N(i) | local finiteness, diffuseness (κ>κ_D), restricted growth (κ<1+β), mass R^{d−1+κ} | C1 setup | R1 |
| Theorem N(ii); Lemma 9.4, Prop. 9.5 | unique κ*(λ) ∈ (κ_H,1+β); Σ_λ strictly decreasing, Σ_λ(κ_H)>0, →−∞ at 1+β; pointwise criterion and one-sphere test | C1 | R1 (monotonicity adopted) |
| Theorem N(iii); Lemma 9.3(c) | O(d)-invariant, no translation invariance, not a rigid image of a product; Problem 5 answered | C2 | R1 |
| Lemma 9.1 (a)–(d) | sphere field φ: sphere estimate, principal value, bounds incl. \|φ^{(m)}\|≤C_m u^{−s−m} (m1), signs via subharmonicity | Lemmas 1.1–1.2 | — |
| Lemma 9.2 | Kelvin inversion: ρ^sφ(ρ)+φ(1/ρ)>0 | Lemma 1.3 | — |
| Remark 9.6 | κ_D<κ≤κ_H not reflectionless (one-sphere test) | — | — (hostile m4 only) |
| Theorem P; Lemmas 9.7–9.9, Remark 9.10 | κ* continuous, range (1,1+β), limits 1 and 1+β; growth exponents fill (d,d+β); Mellin closed form, phase Re𝓜(1+iξ)>0, Fejér/Poisson for Σ_λ(1)>0 | C3 | R2 (Poisson summation adopted, justified by Fejér) |
| Theorem Q; Remark 10.5(a),(b) | exponents of Theorem L lie in (1+β/2,1+β); D formula; Remark 8.12(b) updated | C5 | R3 |
| Theorem S; Lemmas 10.1–10.3, Remark 10.5(c) | self-similar half-line measures, (H1) if κ≥β: κ≥1+β/2, equality only for t_+^{β/2}dt; Conjecture 1 in this class; covered/uncovered cells | C6 | R4 (energy identity adopted) |
| §11.1 | Problem 5 marked answered, with what remains open; text after Problem 6 and Conjecture 1 rewritten | — | — |
| §11.3 (l), (m), (n) | third-pass numerics, evidence only | `code_C/` | `code_blind_C/` (+ `code_hostile_C/`) |

Renumbering against version 2 (`.aux` comparison; no label removed): §1.5–§1.8 of version 2 are §1.6–§1.9; old §9
(open problems, mixed configurations, numerics) is §11, with Lemmas/Remarks 9.1–9.4 now 11.1–11.4. New sections:
§9 (concentric spheres), §10 (self-similar half-line measures), §1.5 (statements of Theorems N, P, Q, S).

### Hostile fixes (`audit_hostile_C.md`)

| Fix | Where | What was done |
|---|---|---|
| m1 | Lemma 9.1(c) | states \|φ^{(m)}(u)\| ≤ C_m u^{−s−m} for u ≥ 2, m = 0, 1, 2, with proof (homogeneity of the derivatives of K) |
| m2 | Lemma 10.2, §10 | the constant of the product form of 𝓑 is h_β = (2/π)Γ(1−β)cos(πβ/2); c_β = sin(πβ/2)/π is kept for Theorem J only |
| m3 | §1.5 after Theorem S, Remark 10.5(c), abstract, §1.5 opening, §11.1 | the (H1) qualifier (needed if κ ≥ β) everywhere C6 is summarized, with the list of covered cells (finitely many atoms, bounded density, sums, Ahlfors-regular of dimension > β) and the uncovered density \|t−t_0\|^{−γ}, 1−β/2 ≤ γ < 1 |
| m4 | Remark 9.6 | included with its proof, labelled "suggested and checked by the adversarial audit of the third pass only" |
| m5 | §11.3 intro, (l)–(n) | no quote from the constructor's Mellin-quadrature offset or truncated Poisson sums, nor from the audit's direct-vs-Poisson comparison at λ=10 (9th-digit discrepancy); precisions stated as largest observed deviations between independent evaluations, not proved bounds |
| m6 | §1.6, Lemma 9.2, §10 | Kelvin inversion credited for Lemma 9.2; the product form of 𝓑 credited to the Beta difference of Lemma 8.5 and to σ-harmonicity (Remark 8.4) |

### Other changes

- Abstract, §1 opening paragraph, §1.5 (new), §1.6 (method and credit: Kelvin inversion, Riesz composition [La],
  Fejér, digamma series and Stirling [DLMF], blind arguments, "new as far as we can tell"), §1.7 (scope: Theorems Q, S
  among the rigidity statements; concentric spheres the only non-product class studied), §1.8 (three passes; third
  pass: no fatal or serious issue, m1–m6 applied, Remark 9.6 hostile-only), §1.9 (organization).
- Sentence after Theorem L: the exponent lies in (1+β/2,1+β) by Theorem Q; uniqueness and the limit λ→1 numerical.
- Remark 8.12(b): now cites Theorem Q; what is not proved is listed (uniqueness, monotonicity in λ, limit).
- Bibliography: [DLMF] and [La] added.
- New scripts in `code/` (each docstring has a "Paper numbering (version 3)" line); outputs are `.txt`. The scripts
  that write their own output now write `<name>_output.txt` (previously `_out.txt` or `.out`); the duplicates were
  removed. md5s:
  - `check_spheres_exponents.py` `2221188bab4c57458821eb8c64316959`, `_output.txt` `e24c661553f28d366463968f354169bc` (constructor)
  - `check_spheres_direct.py` `0a4630212be25dc59b2ccedb2b9010f1`, `_output.txt` `5a9ba220d58102c4081bd8827ebeab69` (hostile)
  - `check_spheres_poisson.py` `54844b4e12cb11c47f2a819ef7f808f5`, `_output.txt` `f74a886e61027e00b47327422d7ae0d9` (blind)
  - `check_halfline_symbol.py` `2dcca09ab2469b63a922014e1255ff39`, `_output.txt` `c847a9712a56cd30b2bd8f5b890c5be0` (hostile; includes two numpy warnings)
  - `halfline_poisson_tools.py` `b52949019c57b9fb2e4c5b7a2965e52f` (blind helper; its own main output is not cited)
  - `check_halfline_poisson.py` `dfedb368dcf3d687e845411d00c3f36e`, `_output.txt` `b07b6a14ef9e0762be5743992316abbd` (blind)
  - `check_selfsimilar_energy.py` `91974c20337643f83eae615e81b1a81f`, `_output.txt` `51ec1cdf08edc0acd25dfdd07c0a848e` (hostile)

### Flagged for the auditors

1. Remark 9.6 (κ_D < κ ≤ κ_H) rests on the hostile audit only; the blind reconstruction did not consider it. The
   sentence after Theorem N ("the only exponent") depends on it and says so.
2. [La]: the location of the Riesz composition formula (cited as Chapter I, §1) and the DOI were not checked against
   the book.
3. [DLMF] 5.11.9 is used for the decay of 𝓑 on vertical lines, uniformly for Re z in compact sets; check that the
   wording of Lemma 10.2 matches what 5.11.9 gives.
4. Title changed ("… and concentric spheres"); revert if the title must stay fixed.
5. Write-ups by the writer, not copied from a source: the minimum-principle argument (with ε log(R_T/\|z−β\|)) in
   Lemma 10.2; the domination bound C(1+\|i\|)(1+\|x\|^{κ−β}) in Proposition 9.5(a); the Riemann-sum limits in the
   proof of Theorem P; the restriction κ > 0 in the definition of self-similarity (δ_0 would otherwise contradict
   Theorem S).
6. Numerical only: the monotonicity of κ* in λ (Remark 9.10(b)); the uniqueness of the zero of D, its monotonicity
   and its limit 1+β/2 (Remark 8.12(b)).
7. The audit's `mellin_direct` script was not copied to `code/` (its offset is not quoted, per m5).
8. In (m), for λ = 1.01 and β ∈ {0.3, 0.5}, no sign change of D is detected on the grid; the paper says only that.

## Version 2: FINAL (2026-12-09 00:38 PT; both version-2 paper audits passed with fixes and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 03e358babd4e8695467d7a9a9c014223, `main.pdf` md5 ecd5df847dd55a6c4de08101ce49f852, 30 pp., source commit cbdcf906). History: Version 2, revision 1 — awaiting confirmation by both paper auditors (2026-12-09 00:34 PT, revision by the coordinator: audit 1 F1 (§1.7: "no fatal and no serious mathematical issue ... among nine minor fixes") and F2 (§9.3(k): the checked pairs), audit 2 Fix 1 (§1.7: two qualifications on the first-pass verification of Theorem D(iii) and Corollary E); `main.tex` md5 03e358babd4e8695467d7a9a9c014223, `main.pdf` md5 ecd5df847dd55a6c4de08101ce49f852, 30 pp.; see REVISIONS.md). History: Version 2: draft (awaiting two paper audits)

- Version 2 is written in place (`main.tex`, `main.pdf`), dated 2026-12-09. Version 1 was FINAL (20 pp.), and its
  record is kept unchanged below ("Version 1: FINAL").
- Sources:
  - `targets/reflectionless-products/AUDIT.md`, "Coordinator's verdict, second pass". VERIFIED: B1, B2, B3, B4 and B7.
  - `constructor_B.md`.
  - `audit_hostile_B.md`. Every fix is applied; see "Hostile fixes" below.
  - `blind_reconstruction_B.md`. Several of its arguments are adopted.
- Files:
  - `main.tex`, md5 `6456fde1d20cd480114a2c12c71c446c`.
  - `main.pdf`, md5 `d084f751d2a1cbeeb4feeaec2c0e9480`.
  - **30 pp.** according to pdfinfo (version 1 had 20).
- Build:
  - Four pdflatex passes in a scratch directory; only `main.pdf` is copied back.
  - No errors, no LaTeX warnings, and no undefined references or citations.
  - No overfull boxes at all (so none over 5pt), and no underfull boxes.
  - `\raggedbottom` is set from §9.3 (numerical checks) on. Under `\flushbottom` the irregular line heights of that
    list made p. 29 an underfull vbox (badness 10000).
- Unchanged from version 1:
  - the title;
  - the author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and pdfauthor "Curated by Paata Ivanisvili";
  - the acknowledgment the prescribed acknowledgment sentence;
  - no company names, e-mail addresses or affiliations.
- No git writes.

### Changes from version 1

- **Abstract.** New sentences:
  - $(x_d)_+^{(s-d+1)/2}dm_d$ is reflectionless, with the identity credited to the classical σ-harmonicity of $x_+^\sigma$;
  - a hyperplane plus a density gives a reflectionless measure that is neither absolutely continuous nor singular;
  - hyperplanes accumulating at a hyperplane;
  - rigidity on a half-space under a moment condition, and constant field a.e. ⇒ Lebesgue.

  The open questions in the last sentence are now: full support, growth rates on a half-space, and the ends of gaps.
- **§1.4 (new) "Half-lines, mixed measures and full support".** Statements of Theorems I, J, K and L and
  Proposition M, each with its consequence in $\mathbb R^d$ via Theorem A, and the comparison with Proposition G.
  Subsections renumbered:
  - old §1.4 (method) is now §1.5;
  - old §1.5 (scope) is now §1.6;
  - §1.7 Verification is a new subsection;
  - Organization is now §1.8.

  A comparison of the version 1 and version 2 `.aux` files confirms this: no label was removed, and the only
  renumbered labels are these two subsections and those of old §8.
- **§1.5 (method and credit).**
  - The classical identity is credited: [BV, §2.4], [AV, (2.15)], [AV, Difference 2.8].
  - "New as far as we can tell":
    - the reflectionless reading of the classical identity;
    - Theorem J (the balance of the Poisson-kernel density against an atom and a regular part);
    - Theorems K and L;
    - Proposition M "in this context", with Fall's theorem [Fa, Thm 1.1] also cited.
  - The Poisson kernel is credited to [BGR].
- **§1.6 Scope.** Updated: what is now proved; the open questions (full support, growth on a half-line, ends of gaps); the
  growth conjecture.
- **§1.7 Verification.** Two passes, each consisting of a hostile audit and a blind reconstruction.
  - Lists what both checks confirmed in each pass.
  - Lists what the reconstruction proved by its own arguments.
  - States the two required corrections (attribution; relation of K to F).
  - States that numerics, the conjecture and the heuristics are not proofs.
- **Organization paragraph.** Updated.
- **Remark 5.2(b) (`rem:F`).** Now refers to Theorem K for the half-line case.
- **Remark 6.1(c) (`rem:G`, new part).** Proposition G ($t_+^{\beta/2-1}$, (H1) fails, not reflectionless) is consistent
  with Theorem I ($t_+^{\beta/2}$, (H1) holds, reflectionless). These are the only two exponents with constant field on
  $(0,\infty)$ (Lemma 8.3(c)).
- **§8 (new) `sec:new`.** Full proofs, in six subsections:

  | subsection | contents |
  |---|---|
  | 8.1 | Lemma 8.1 `lem:localcrit` (local pointwise criterion) and Lemma 8.2 `lem:derivative` ($W_\nu'=L\nu$, $L$ a positive multiple of $(-\Delta)^{\beta/2}$) |
  | 8.2 | Lemma 8.3 `lem:powerfield` (closed form of $W_\gamma$, Beta form of $A(\gamma)$, zeros exactly at $\frac\beta2-1$ and $\frac\beta2$), Remark 8.4 `rem:classical`, proof of Theorem I |
  | 8.3 | Lemma 8.5 `lem:screening` (Mellin proof), proof of Theorem J, Remark 8.6 `rem:J` |
  | 8.4 | Lemma 8.7 `lem:Qmoment`, (8.8) `eq:ES`, Lemma 8.9 `lem:Egrowth`, proof of Theorem K, Remark 8.10 `rem:K` |
  | 8.5 | Lemma 8.11 `lem:geometric`, proof of Theorem L, Remark 8.12 `rem:L` |
  | 8.6 | proof of Proposition M (Fourier), Remark 8.13 `rem:M` (Fall's route) |

- **Old §8 is now §9.** Its internal numbers are shifted by one section: Lemma 9.1 (gap), Lemma 9.2 (free field),
  §9.2 mixed configurations, §9.3 numerical checks.
  - Problems 1–5 keep their numbers. Problem 1 (full support) points to Proposition M as the partial answer.
  - Problem 2 (half-line) is marked "answered".
    - Negative answer: Theorems I, J (translated) and L.
    - Positive results: Theorems F and K.
  - Problem 3 (gaps) mentions Theorems C, D, L and J; in Theorem J's example the answer is yes (Remark 8.6(b)).
  - Problem 4 (mixed) is marked "answered" by Theorem J. The v1 slab-and-atom numerics in §9.2 are kept only as evidence
    for *periodic* mixed configurations.
  - **New Problem 6** (growth on a half-line between $R^\beta$ and $R^{1+\beta/2}$) and **Conjecture 1** (= B6,
    verbatim in substance): $\nu([0,R])=o(R^{1+\beta/2})$ ⇒ single atom.
    - A sharpness remark follows, and the stronger question of whether $\nu([0,R])\ge cR^{1+\beta/2}$.
    - The formal Mellin heuristic (record P5.1) is mentioned in one sentence, labelled "not rigorous … we do not use it".
- **§9.3 numerics.** New items (i)–(k) cover Section 8; items (a)–(h) are those of version 1.
- **Bibliography.** New entries [AV], [BGR], [BV] and [Fa], with DOIs checked against Crossref.
- **Notation.** The self-similar group is called $G_\lambda$ (the record calls it $\Lambda_\lambda$), to avoid a clash
  with $\Lambda$ in the proof of Theorem K.
- Sections 2–7 are otherwise untouched, and the equation numbers of §§1–7 are unchanged.

### Numbering map (second-pass records → paper)

| record | paper |
|---|---|
| B1 (+ B1u, Lemma 1.1) | Theorem I (ii), (iii); Lemma 8.3; Remark 8.4 |
| Lemma 2.1 (screening identity) | Lemma 8.5 |
| B2 | Theorem J; Remark 8.6 |
| B3 (+ Lemma 5.0 virial identity) | Theorem K; Lemmas 8.7, 8.9; Remark 8.10 |
| B4, Lemma 4.1, Prop. 4.2 | Theorem L; Lemma 8.11 |
| Prop. 4.4 / 4.4′ ($\kappa=\beta/2$) | Theorem L(iii) and Remark 8.12(a) |
| N4 ($\kappa^*$ table, limit $\lambda\to1$) | Remark 8.12(b), §9.3(k) |
| B7 | Proposition M; Lemma 8.2; Remark 8.13 |
| B6 | Conjecture 1 (after Problem 6) |
| P5.1 (Mellin obstruction, [sketch]) | one sentence after Conjecture 1, as an unproved heuristic |
| R7b ([conditional]) | not included |
| blind R1–R5 | Theorems I, J, K, L and Proposition M |

### Hostile fixes (`audit_hostile_B.md`)

- **S1 (attribution).** Applied in §1.5 and Remark 8.4. The identity is credited to the classical σ-harmonicity of
  $x_+^\sigma$:
  - [BV] Bucur–Valdinoci, *Nonlocal diffusion and applications*, §2.4 "An s-harmonic function";
  - [AV] Abatangelo–Valdinoci, (2.15) for the half-space and Difference 2.8 for $x_+^{\sigma-1}$;
  - the blow-up remark after [AV, (2.19)].

  "What is new" is limited to the reflectionless reading.
- **m1 (B3 must not "contain Theorem F").**
  - §1.4 says Theorem K contains the case of Theorem F with support bounded on one side, "but not Theorem F itself".
  - Remark 8.10(a) gives the comparison; Remark 5.2(b) was updated.
- **m2 (B1u closure).** Both cases are closed in Lemma 8.3(c) and the proof of Theorem I(iii):
  - $\gamma=\beta-1$: the logarithmic term;
  - $\gamma<\frac\beta2-1$: the local argument of Lemma 8.1.
- **m9 (B2 proof: "every point is admissible").** Applied in the proof of Theorem J.
- **m5 (Lemma 5.0 needs $H(R)>0$).** The virial identity is stated as $E(S)=\Lambda H(S)$ for every $S>0$, with no
  quotient. The proof of Theorem K uses $H(S)>0$ only for large $S$.
- **m7 ("the exponents that occur").** §1.6 Scope and Problem 6 say "the examples known to us". P5.1 appears only as a
  labelled heuristic.
- **m3, m4, m6, m8.** Moot, because the material is not in the paper:
  - m3: a typo in the constructor's second proof of B1, which is not used;
  - m4: stale cross-references inside `constructor_B.md`;
  - m6: R7b;
  - m8: the crude `code_B` cross-checks, which are not cited.

### Item table (who checked what)

"Both" means the item, or an equivalent statement, was confirmed by the hostile audit and proved by the blind
reconstruction. "New in the paper" means the formulation or argument was written for the paper and was checked by
neither pass; it needs the paper audits.

| item in v2 | both | hostile only | blind only | new in the paper |
|---|---|---|---|---|
| Theorem I(i), (ii): restricted growth, (H1), $W\equiv-\frac2{2-\beta}$ on $[0,\infty)$ | ✓ | | | |
| Theorem I(iii): only $\gamma=\frac\beta2$ in $(-1,\beta)$ | ✓ (hostile with fix m2) | | | the write-up via Lemma 8.3(c) and Lemma 8.1 |
| Lemma 8.3 closed form of $W_\gamma$ (Gamma form) | ✓ | | | Beta form of $A(\gamma)$ and its derivation (checked numerically, new script) |
| Remark 8.4 / §1.5 attribution to classical σ-harmonicity | | ✓ (S1) | | exact references located for the paper |
| Lemma 8.5 screening identity | ✓ | | | |
| Theorem J, including uniqueness of $C=\frac{2-\beta}{2\beta}$ | ✓ (uniqueness proved by blind; hostile controls) | | | |
| Remark 8.6(b) ($W\to$ const at the gap end 0) | | ✓ | | |
| Remark 8.6(c) Poisson kernel credit [BGR] | | ✓ | | the [BGR] reference |
| Theorem K (no (H1)) | ✓ | | | write-up of Lemma 8.9 (constants, choice of scales) |
| Remark 8.10(a) relation of K and F | | ✓ (m1) | | |
| Theorem L(i): (H1) iff $\kappa>\frac\beta2$ | ✓ ($\kappa>\frac\beta2$; failure at $\kappa=\frac\beta2$) | | | failure for $\kappa<\frac\beta2$ (same computation) |
| Theorem L(ii): $\kappa\in(\beta,1+\beta)$ | ✓ (hostile: $[\beta,1+\beta)$) | | the open endpoint, $D(\beta)=1$ | |
| Theorem L(iii), Remark 8.12(a) ($\kappa\le\beta$; $\kappa=\frac\beta2$) | ✓ | boundary defect $\propto g(0)$ (numerical) | | |
| Remark 8.12(b): uniqueness and location of $\kappa^*$, $\kappa^*\to1+\frac\beta2$ | | uniqueness and location (numerical) | the limit $\lambda\to1$ (numerical) | the vague-limit consistency with Theorem I (remark only) |
| Proposition M (Fourier proof) | ✓ (result) | | the Fourier proof | |
| Remark 8.13 (Fall's route) | ✓ | | | |
| Lemma 8.1 (local pointwise criterion) | | the idea (m2(b)) | | formulation as a lemma |
| Lemma 8.2 ($W'=L\nu$) | ✓ (content) | | | the written proof |
| Remark 6.1(c) consistency with Proposition G | | ✓ (noted) | | the remark |
| Problem 6, Conjecture 1, stronger question | | | | ✓ (from the constructor; no proof claimed) |
| §9.3(i)–(k) numerics | (i), (j): blind scripts; (k): both | (j), (k): pairing scripts | (k): limit scan | (i): Beta-form script |

### Code (`code/`), new in version 2

Each script below was copied from the second-pass record. The cited outputs are stored next to each script as
`*_output.txt`. In each copied script, a one-line "Paper numbering" note was added to the docstring; this edit is
comment-only and does not change any output.

| file | provenance |
|---|---|
| `check_power_densities.py` | blind `check_R1.py`, plus part (c) from blind `pred_R1b.py` |
| `check_atom_and_density.py` | blind `check_R2.py` |
| `check_atom_and_density_pairing.py` | hostile `pairing_mixed.py` |
| `check_geometric_hyperplanes.py` | blind `check_R4.py`, plus its `low_scan` and `limit_scan` |
| `check_geometric_hyperplanes_pairing.py` | hostile `selfsimilar_check.py` |
| `check_geometric_hyperplanes_boundary.py` | hostile `kappa_half_boundary.py`, with the import renamed |
| `check_powerfield_beta_form.py` | **new** (md5 `1c0154bb122be7a1d1d3d00ec2d88263`; output md5 `8aeb5d0f147cb173edf316280b0ce7a0`) |

What `check_powerfield_beta_form.py` finds:
- the Beta and Gamma forms of $A(\gamma)$ agree up to $2.2\cdot10^{-29}$;
- the Beta form agrees with quadrature up to $2.8\cdot10^{-16}$ at 20 of the 21 points, and up to $2.04\cdot10^{-9}$ at
  $\gamma=0.2925$, $\beta=0.3$;
- on $(-1,\beta-1)$ the agreement is $5.7\cdot10^{-29}$;
- sign changes occur only at $\frac\beta2-1$, at the pole $\beta-1$, and at $\frac\beta2$.

### References checked for version 2

- **DOIs.** Checked against Crossref: [AV] 10.1007/978-3-030-18921-1_1; [BGR] 10.1090/S0002-9947-1961-0126885-4;
  [BV] 10.1007/978-3-319-28739-3; [Fa] 10.1090/proc/13021 (arXiv:1407.5934).
- **[AV] numbers.** Checked in the arXiv source of 1710.11567v3 (kept outside the repository):
  - (2.15) is the half-space statement;
  - (2.19) is followed by the blow-up sentence;
  - Difference 2.8 "Explosive solutions" contains $x_+^{s-1}$.

  The bibliography says that the numbers refer to arXiv v3.
- **[Fa] Theorem 1.1.** Checked in the arXiv source: "Every s-harmonic function in $\mathbb R^N$ is affine, and constant
  if $s\in(0,1/2]$."
- **[BV].** The section "An s-harmonic function" is Section 3.4 of arXiv:1504.08292v10. "§2.4 of the book" is taken from
  [AV]'s citation "Section 2.4 in [MR3469920]". The bibliography states both.

### Consistency with version 1

- Proposition G ($t_+^{\beta/2-1}dt$) and Theorem I ($t_+^{\beta/2}dt$) are consistent:
  - both have constant field on $(0,\infty)$;
  - only the second satisfies (H1) at 0, so only the second is reflectionless;
  - this is explained in §1.4 and in Remark 6.1(c).
- `targets/reflectionless-products/problem.tex` item (6), "a vanishing field is not enough", refers to Proposition G and
  remains correct. It was not edited.

### Flagged items (for the paper audits)

1. [BV] §2.4 (book) ↔ §3.4 (arXiv v10) relies on [AV]'s citation. The printed book was not seen.
2. [AV] "Springer INdAM Ser. 33" is not confirmed by Crossref metadata.
3. Uniqueness of $\kappa^*$, its location in $(1+\frac\beta2,1+\beta)$ and the limit $\kappa^*\to1+\frac\beta2$ are
   numerical only. The paper says so (Remark 8.12(b)).
4. The Mellin heuristic (P5.1) appears only as one sentence marked non-rigorous. R7b is not included.
5. New write-ups not checked by either pass:
   - Lemma 8.1;
   - the proof of Lemma 8.2;
   - the Beta-form derivation in Lemma 8.3(a), (c);
   - the scale-selection step in Lemma 8.9;
   - Remark 6.1(c).
6. Quadrature agreement for the Beta form is only $2.1\cdot10^{-9}$ at one point ($\gamma=0.2925$, $\beta=0.3$; hardest
   endpoint singularity). Everywhere else it is $\le3\cdot10^{-16}$.
7. Script docstrings still use the record names (R1–R5, B2–B4, "Proposition 4.4"), with a mapping line added.
8. `\raggedbottom` from §9.3 on (layout only).

## Version 1: FINAL (20 pp.) — record unchanged

- Target: reflectionless-products (P111-Q2; problem N060).
  - The source is B. Jaye, F. Nazarov, M. C. Reguera and X. Tolsa, *The Riesz transform of codimension smaller than one
    and the Wolff energy*, Mem. Amer. Math. Soc. 266 (2020), no. 1293 (doi:10.1090/memo/1293), arXiv:1602.02821v2. The
    passage is in §5 "The general scheme: Finding a large Lipschitz oscillation coefficient", p. 16 of arXiv v2 (TeX
    source `data/src/P111/main.tex`, l. 514).
  - §1.1 quotes the whole passage verbatim, from "Examples of diffuse measures with restricted growth at infinity …" to
    "This, however, remains an interesting open problem." (checked against `data/src/P111/main.tex` l. 514 and
    `data/pdf/P111.txt`). The TeX reference "Theorem \ref{thm}" is printed as Theorem 4.1 (p. 14); §1.1 paraphrases it
    after the quote.
  - Every number cited from [JNRT] is a printed number of arXiv:1602.02821v2, and the bibliography entry says so: §2
    (p. 6; measures, Lip₀), §3.2 (p. 9; diffuse measures), (3.1) (absolute convergence of the pairing), §3.5 (p. 13;
    reflectionless measures), Theorem 4.1 (p. 14), §5 (p. 16). PDF page numbers equal printed page numbers in arXiv v2.
  - [JN2] numbers are those of arXiv:1507.08329v1, checked against `data/src/P104/main.tex` and `data/pdf/P104.txt`:
    Proposition 3.3 (for s ∈ (d−1, d) the only nice reflectionless measure is zero; TeX l. 383, PDF text l. 426),
    Lemma 10.1 (p. 25), Proposition 10.2 and its proof by coordinate tests, Remark 10.3 (arcsine density on a segment).
    "Nice" is defined in §2 (TeX l. 236): Λ-nice means μ(B(x,r)) ≤ Λr^s for every ball, and nice means Λ-nice for some
    Λ > 0. Since revision 1, §1.2 says exactly this.
    [JN1] (arXiv:1409.8556v1) is cited without numbers.
- Answer, with the scope of `targets/reflectionless-products/AUDIT.md` (coordinator's verdict, 2026-12-08 08:09 PT):
  **N060 is PARTIAL (modest).**
  - JNRT list examples and call a full description "an interesting open problem"; they conjecture nothing. The
    "conjectural list" (L_cat) of `catalog/papers/P111.md` and `catalog/openness/B_riesz.md` was the catalogue's inference
    (its wording has been corrected there, according to `AUDIT.md`), and the paper shows that this list is incomplete. §1.1
    says: "The passage lists examples ("include"); it gives no proofs, and it does not assert or conjecture that the list
    is complete. Accordingly, nothing in this paper disproves a conjecture of [JNRT]." The paper does not mention the
    catalogue.
  - The full description remains open. The abstract ("We do not give such a description, and the problem remains open";
    its last sentence names the full-support, half-space and gap questions as open), §1.1 ("We do not give a full description
    of the reflectionless measures"), §1.5 Scope ("This paper does not give a full description … this remains open, even
    for product measures"; full support, one-sided support, ends of gaps, mixed measures; non-product measures not
    studied) and §8 (first sentence: "A full description …, which [JNRT] call an interesting open problem, remains open,
    also for product measures"; Problems 1–5) all say this.
  - Proved: the reduction of product measures to the line (Theorem A); examples (Proposition B, folklore; Theorems C, D
    and Corollary E, new as far as we can tell but elementary); two rigidity statements (Theorem F, Proposition H) and a
    warning example (Proposition G). Mixed slab-and-hyperplane configurations are numerical evidence only (§8.2) and
    appear as Problem 4. Global uniqueness for arbitrary periodic weights appears only as Remark 4.4(b), not claimed.
- Paper: `main.tex` / `main.pdf`, revision 1, **20 pp.**, titled "Reflectionless measures for Riesz transforms of
  codimension smaller than one: product measures" (short title "Reflectionless product measures").
  - `main.tex` md5 **e35809192222fc94b2c5cf9d10759adf**, `main.pdf` md5 **3df94d5b95085339465a25632bf15b59** (revision 1).
  - Revision 0 had `main.tex` md5 690cad7f7e1f4907bfd15428962ac43e and `main.pdf` md5 dfa7fc120695d11d3f95f74708f55f83,
    also 20 pp. Revision 1 applies the three required fixes of the two paper audits (§1.2, the paragraph after
    Corollary E, Remark 4.4(a)); `REVISIONS.md` lists them with their locations. No statement, proof step or constant
    changed otherwise, and the numbering is unchanged.
  - The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart), with no affiliation, address or
    email. `\NoCaseChange` is the LaTeX kernel command; none of the existing papers defines it, and neither does this one.
    The PDF Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty; Title is the paper title. hyperref is
    loaded with `hidelinks` and `hypertexnames=false`. The preamble is that of `paper/phi-symmetric-measures/main.tex`
    (amsart, one shared counter, lettered environments `thmL` and `corL`), plus a lettered `propL` environment, with its own
    notation macros, minus the `question` and `definition` environments (unused here).
  - Built with four pdflatex passes (revision 1 as well): no warnings, no undefined references, no over- or underfull
    boxes. Auxiliary files removed. A rebuild from the same `main.tex` in /tmp gives a PDF that differs only in
    /CreationDate, /ModDate and /ID (checked again for revision 1).
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection), in the required wording; revision 1 left it, the author line and the PDF metadata
    unchanged. A search of `main.tex`, the PDF text, `code/`, `REVISIONS.md` and this file for company, product and lab
    names finds nothing else.
  - Numbering: the main results are lettered (Theorem A, Proposition B, Theorems C, D, Corollary E, Theorem F,
    Propositions G, H; stated in §1.3, proved in §§2 and 4–7). Everything else is numbered by section with one shared
    counter (equations included); Problems 1–5 are numbered separately. Remark 8.3 and §8.3 share the number 8.3.
  - Structure:
    - §1: the problem (verbatim quote, paraphrase of [JNRT, Theorem 4.1], framing), definitions (§1.2: JNRT's class,
      [JN2, Prop. 3.3], product measures, the kernel k(t) = sign(t)|t|^{−β} with k(0) = 0, the field (1.3), (H1),
      ℓ_ν, k-reflectionless), results A–H (§1.3), method and relation to earlier work (credits, §1.4), scope (§1.5),
      organization (§1.6);
    - §2: (2.1)–(2.3), Lemma 2.4, Lemma 2.5 ((2.6), (2.7)), Proposition 2.8, proof of Theorem A, Remark 2.9;
    - §3: Lemmas 3.1, 3.2 ((3.3)), 3.4, Corollary 3.5 (§3.1); Lemma 3.6, Corollary 3.7, Remark 3.8 (§3.2, periodic kernel);
    - §4: proofs of Proposition B and Theorem C, Remark 4.1, Lemma 4.2, Proposition 4.3, proofs of Theorem D and
      Corollary E, Remark 4.4;
    - §5: Lemma 5.1, proof of Theorem F, Remark 5.2;
    - §6: proof of Proposition G, Remark 6.1;
    - §7: proof of Proposition H, Remark 7.1;
    - §8: §8.1 Problems 1–5 with Lemma 8.1 and the gap paragraph; §8.2 Lemma 8.2, Remark 8.3, Lemma 8.4 and the numerical
      evidence; §8.3 numerical checks (a)–(h).
- Written from `targets/reflectionless-products/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`; scripts from `code_A/` and `code_hostile/`. Numbering map (constructor → paper):
  - Theorem R → Theorem A. Lemma 1.0 → Lemma 2.4; Lemmas 1.1, 1.1′ → Lemma 2.5(a), (b) ((2.6), (2.7)); Proposition 1.2 →
    Proposition 2.8.
  - Lemma 2.0 → Lemma 3.1; Lemma 2.1 → Lemma 3.2; Lemma 2.2 → Lemma 3.4; Corollary 2.3 → Corollary 3.5. Lemma 2.4
    (symmetric sums) → replaced by the periodic kernel, Lemma 3.6 and Corollary 3.7. Lemma 2.5 (weak limits) → not included.
  - Proposition 3.1 and Corollary 3.2 → Proposition B. Theorem 3.3 → Theorem C (+ Remark 4.1). Theorem 3.4 → Theorem D,
    with its lattice-type step as Proposition 4.3; Lemma 3.5 → Lemma 4.2. Corollary 3.6 → Corollary E.
  - Proposition 4.1 and Corollary 4.2 → Theorem F (in the stronger form of blind H5) and Lemma 5.1.
  - Proposition 5.1 → Proposition G (+ Remark 6.1). Proposition 6.3 → Proposition H (+ Remark 7.1).
  - Lemma 6.1 → Lemma 8.1. Lemma 6.4 → Lemma 8.2. Statement (P) → Remark 8.3. Proposition 6.2 → Lemma 8.4 (the
    implication) and the numerical evidence in §8.2. Open questions → Problems 1–5.
  - Hostile §3 (global convexity) → Remark 4.4(b) (not claimed) and §8.3(c).

## Audit fixes and where they are applied
- F1 (framing): §1.1 (paragraph after the paraphrase of Theorem 4.1), abstract (first three sentences), §1.5, §8 (first
  sentence). The paper says that JNRT list examples and conjecture nothing; it does not mention the catalogue.
- F2 (context for Corollary 3.2): paragraph after Proposition B (μ_{a,b} is symmetric about each point of its support;
  [Ma, p. 283] for d = 2; "we regard Proposition B as folklore"; [SM, Theorem A] with φ = 1_{[0,1)} identifies the
  measures on ℝ in Proposition B as the symmetric measures on ℝ); abstract ("a folklore example"); §1.4 (the measures on
  the line with unequal gaps in Theorems C and D are not symmetric).
- F3 ("no finite list"): Corollary E (finitely or countably many locally Lipschitz maps from open subsets of ℝ^{M_j},
  M_j ≤ N, miss points of Z in every neighbourhood of (0,0)); the paragraph after Theorem D (invariance under translations
  and scalings of the weights; modulo these, N−1 weight ratios); Theorem D(i) (injectivity of the parametrization);
  abstract ("in a sense made precise in Corollary E").
- F4 (attribution of Proposition 4.1): §1.4, second paragraph, and Remark 5.2(a): [JN2, Proposition 10.2] with
  [JN2, Lemma 10.1]; the case d = 1 with atoms; the statement in ℝ^d needs Theorem A.
- F5 (Lemma 6.4 citation): proof of Lemma 8.2 ([Dy, Theorem 1, formulas (4) and (5)]) and the paragraph after it (the
  case N = 1 of [Ge, Theorem 5.2 and (5.5)]); §1.4, third paragraph.
- F6 (remark after Proposition 6.3): Remark 7.1(a) (the lattice δ_ℤ).
- F7 (statement (P)): Remark 8.3, proved for every j from [Dy, Theorem 1] and the discussion following it.
- F8(i) (attribution of Proposition 5.1): §1.4, second paragraph, and Remark 6.1(b) ([JN2, Remark 10.3]). F8(ii) and
  F8(iii) are not included (item 8 below).
- F9 (cosmetic): the operator norm s|z|^{−s−1} of DK(z) in the proof of Lemma 2.5; the dominating function in the proof
  of Lemma 4.2 (u^{β−1}e^{−u}/sin²θ for the integrand; with the prefactor sin θ this is the auditor's u^{β−1}e^{−u}/sin θ); Theorem F
  uses bounded clamps, so the integrands are bounded; Proposition H does not assume (H1) in its main statement.
- F10 (optional global convexity): Remark 4.4(b), explicitly "not claimed"; numerics in §8.3(c).
- Hostile §10, framing conditions 1–4: (1) §1.1; (2) Corollary E and the paragraph after Theorem D; (3) §1.2 (the class
  of diffuse measures with restricted growth; no boundedness of the Riesz transform; [JN2, Proposition 3.3]); (4) §1.4,
  §1.5 and the paragraph after Proposition B.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md` (hostile audit + blind reconstruction H1–H7 +
coordinator's verdict). "Hostile only" means VALID in the hostile audit but not among H1–H7.

| Item | Statement | Source in target files | Status |
|---|---|---|---|
| §1.1 | Verbatim quote of [JNRT, §5] (p. 16); paraphrase of [JNRT, Theorem 4.1] (p. 14); JNRT conjecture nothing | `data/src/P111/main.tex` l. 514, `data/pdf/P111.txt`; NOTE §1; hostile §9 (no "conjectur" in the TeX except an unrelated context) | checked against the source |
| §1.2 | JNRT's definitions; [JN2, Prop. 3.3]; product measures, k, field (1.3), (H1), ℓ_ν | JNRT §§2, 3.2, 3.5, (3.1); NOTE §2; constructor §1 | definitions as in the source; [JN2, Prop. 3.3] checked in P104 (item 5). Revision 1: "nice" in [JN2] is exactly μ(B(x,r)) ≤ Λr^s, which m_d violates for large r and the two examples made of hyperplanes for small r (audit 1 F1, audit 2 Fix 1) |
| Thm A | μ = m_{d−1}⊗ν diffuse; restricted growth ⟺ restricted growth of ν; ⟨R(fμ),1⟩_μ = c_{d,s} ℓ_ν(F) e_d | constructor Thm R; blind H1; hostile §1 | verified; new as far as we can tell, routine |
| Lemmas 2.4, 2.5, Prop. 2.8 | diffuseness and growth of products; local formulas (2.6), (2.7); the pairing identity | constructor Lemmas 1.0, 1.1, 1.1′, Prop. 1.2; blind H1; hostile | verified |
| Remark 2.9 | (a) parallel components vanish; (b) rigid motions; (c) translation-invariant measures are products | (a) constructor, blind H1 | (a) verified; (b), (c) elementary additions |
| Lemmas 3.1, 3.2, 3.4, Cor. 3.5 | field and its differences; truncated field (3.3); pointwise criterion under (H1); discrete measures | constructor Lemmas 2.0–2.2, Cor. 2.3; hostile | verified |
| Lemma 3.6, Cor. 3.7, Remark 3.8 | periodic kernel Φ_P (Hurwitz zeta form); equations E(q) = Σ_σ c_σ Φ_P(q − q_σ); dilations | replaces constructor Lemma 2.4; hostile `periodic_tools.py` method (A) | writer's toolbox, proved in the paper (item 3) |
| Prop. B | c m_1, c δ_p and two-weight lattices are k-reflectionless; μ_{a,b} reflectionless | constructor Prop. 3.1, Cor. 3.2; blind H2; hostile F2 | verified; folklore ([Ma, p. 283], [SM, Theorem A]) |
| Thm C | explicit three-periodic family with unequal gaps, δ ∈ (−1/4, 1/2), a = −A_2(δ), b = A_1(δ) | constructor Thm 3.3; blind H3; hostile (numerics) | verified; new as far as we can tell, elementary |
| Remark 4.1 | (a) within the three-class ansatz with δ ∈ (−1, 1/2), Theorem C lists all positive solutions; (b) limits; (c) ratios | — | writer's additions, elementary (item 3) |
| Lemma 4.2 | S(θ) = Σ n^{−β} sin nθ > 0 on (0, π), integral formula | constructor Lemma 3.5; hostile; F9 | verified |
| Prop. 4.3 | equally spaced N-periodic weights: k-reflectionless ⟺ w_{j+2} = w_j | constructor Thm 3.4 (lattice-type solutions); hostile | hostile and constructor; blind H4 gave only the dimension bound (item 2) |
| Thm D | injectivity; Z ∩ U_0 real-analytic of dimension N+1; arithmetic progressions (dimension 3 or 2); N ≥ 3 vs N = 2 | constructor Thm 3.4; blind H4; hostile F3, F9 | verified |
| Cor. E | no finite list of finitely parametrized (locally Lipschitz, ≤ N parameters) families | constructor Cor. 3.6; hostile F3 | verified with F3; formulation and Hausdorff-measure proof by the writer (item 3). Revision 1: the paragraph after it excludes countable lists only with a common bound on the number of parameters (audit 1 F3) |
| Remark 4.4 | (a) Theorem C inside Theorem D, examples with pairwise distinct weights; (b) global description | (b) hostile F10, §3 | (a) elementary; since revision 1 "pairwise distinct weights" in place of "w_1 ≠ w_2", which does not exclude translates of the measures of Theorem C (audit 1 F2); (b) not claimed, numerics only (item 4) |
| Lemma 5.1 | Q_ν(g) = 2ℓ_ν(g); for finite ν, Q_ν(g) = 0 for bounded Lipschitz g | constructor Prop. 4.1 Steps 0–1; blind H5 | verified; clamp version from blind H5 |
| Thm F | finite k-reflectionless ν ≠ 0 is c δ_p (no moment condition); slab ⇒ one hyperplane | constructor Prop. 4.1, Cor. 4.2; blind H5 (stronger); hostile F4, F9 | verified; mechanism of [JN2, Prop. 10.2] |
| Remark 5.2 | (a) attribution; (b) role of finiteness | hostile F4 | F4 applied |
| Prop. G | t_+^{β/2−1}: zero field on (0, ∞), unique exponent, ℓ_ν(g) = Θ g(0), Θ = π cot(πβ/2) B(β/2, 1−β); half-space measure in ℝ^d | constructor Prop. 5.1; blind H6; hostile F8 (Θ by brute force) | verified; phenomenon of [JN2, Remark 10.3] |
| Remark 6.1 | (a) (H1) fails near 0, ∫₀^∞\|1−u\|^{−β}u^λ du = 2B(β/2, 1−β); (b) contrast with Lemma 8.2; [JN2, Remark 10.3] | (b) hostile F8(i) | (a) writer's computation (item 3); (b) F8(i) |
| Prop. H | 1-periodic ν with W_ν constant Lebesgue-a.e. ⇒ ν = ν([0,1)) m_1 | constructor Prop. 6.3; blind H7; hostile F6, F9 | verified; new as far as we can tell, routine |
| Remark 7.1 | (a) δ_ℤ: "Lebesgue-a.e." cannot be replaced by "ν-a.e."; (b) every period P | (a) hostile F6 | (a) F6; (b) elementary (item 3) |
| Problems 1–5 | full support; one-sided support; gaps; mixed measures; beyond products | NOTE; constructor §6; `AUDIT.md` ("Open") | open |
| Lemma 8.1 | W_ν strictly decreasing on gaps, W_ν′ = −β∫\|t−τ\|^{−1−β}dν | constructor Lemma 6.1; hostile | hostile only (item 1) |
| Paragraph after Lemma 8.1 | limits at the ends of a gap; atoms give ±∞; under (H1) both limits cannot equal the constant | — | writer's, elementary (item 3) |
| Lemma 8.2 | ∫_{−1}^{1} k(x−v)(1−v²)^{β/2}dv = C_β x, C_β = πβ/sin(πβ/2) | constructor Lemma 6.4; hostile F5 | hostile only; proof via [Dy, Theorem 1], [Ge] (item 1) |
| Remark 8.3 | F_j is an odd polynomial of degree 2j+1 | constructor (P); hostile F7 | hostile only; proved from [Dy] (item 1) |
| Lemma 8.4 | slabs alternating with atoms: F_ν = 0 a.e. on (−l, l) ⇒ k-reflectionless | constructor Prop. 6.2 (the implication); hostile ("the implication is VALID") | hostile only (item 1) |
| §8.2 evidence | densities for b = 1, β ∈ {0.3, 0.5, 0.8}, l ∈ {0.05, 0.2, 0.35}, n = 6; l = 0.45 not converged; small-l heuristic | constructor Prop. 6.2, `code_A/` | evidence only; the heuristic is labelled as such |
| §8.3 | numerical checks (a)–(h) | `code/` | evidence only |

## Items flagged for the paper auditors
1. **Hostile only (not in the blind reconstruction H1–H7):** Lemma 8.1, Lemma 8.2, Remark 8.3, Lemma 8.4. Each has a full
   proof in the paper. Lemma 8.2: integration by parts reduces it to the pointwise identity of [Dy, Theorem 1, formulas (4)
   and (5)] (d = 1, α = β, p = β/2; the hypergeometric factor equals 1 and B(−β/2, 1+β/2) = −π/sin(πβ/2)). Remark 8.3:
   the same integration by parts for (1−v²)_+^{β/2}v^{2j}, and the statement after [Dy, Theorem 1] that the fractional
   Laplacian of P(x)(1−x²)_+^{β/2} is a polynomial of degree deg P on (−1, 1) (the derivation indicated in hostile F7).
   Lemma 8.4: ν satisfies (H1), F_ν = 0 a.e. on the slabs by hypothesis, and F_ν(1/2) = 0 because the reflection
   σ ↦ 1 − σ preserves ν|_{[0,1)} up to a null set while Φ_1 is odd; then Lemmas 3.4 and 3.6(v) apply. The proof of
   Lemma 8.4 is written by the writer; the constructor's Proposition 6.2 states the implication.
2. **Proposition 4.3 and Theorem D(iii)** (exact characterization w_{j+2} = w_j of the equally spaced members): from the
   constructor's proof of Theorem 3.4 and the hostile audit; the blind reconstruction proved only that these members form a
   subspace of dimension ≤ N − 1. The proof in the paper uses Lemma 4.2 and a discrete Fourier argument.
3. **Writer's additions**, each proved in the paper: the convention k(0) = 0 and the periodic-kernel toolbox (Lemma 3.6,
   Corollary 3.7, Remark 3.8) in place of the constructor's symmetric sums; Remark 2.9(b), (c); Remark 4.1(a)–(c); the
   formulation of Corollary E and its proof by Hausdorff measure; Remark 4.4(a); Lemma 5.1 in the clamp form (following
   blind H5); Remark 6.1(a); Remark 7.1(b); the paragraph after Lemma 8.1, including the statement that a positive answer to
   Problem 3 for measures satisfying (H1) would follow if W_ν had to tend to the constant at a non-atomic end of a gap; the
   formulations of Problems 1–5; the small-l heuristic in §8.2 (labelled heuristic, not used). Revision 1 corrected
   two of these passages: Remark 4.4(a) (audit 1 F2) and the last sentence of the paragraph after Corollary E (audit 1
   F3).
4. **Remark 4.4(b)** (one configuration, up to translation, for every positive periodic weight sequence): the hostile
   audit's observation (F10, sketch in its §3); stated as "not claimed", with the numerics of §8.3(c). Remark 4.4(b) (the
   equations as critical points of a periodic energy with a convex pair potential) and §1.4 (equilibrium equations of a
   periodic system of weighted particles) carry no citation. The hostile audit's literature pointers on one-dimensional
   Riesz gases (Ventevogel 1978; Sandier–Serfaty; Bétermin–Knüpfer–Nolte) were not checked here and are not cited.
5. **Citations checked only partly or differently from the audits:**
   - [JN2, Proposition 3.3]: the hostile audit (§9.2) attributes the non-existence of nice reflectionless measures for
     s ∈ (d−1, d) to "JN I (arXiv:1309.6661), Prop. 1.3". The paper cites [JN2, Proposition 3.3], checked in the source
     (see the Target bullet at the top).
   - [Dy]: the paper uses the numbering of arXiv:1103.3387v2 (Theorem 1, formulas (4) and (5), and the discussion after
     Theorem 1; checked in the arXiv PDF, kept in /tmp only), and the bibliography entry says so. The hostile audit cites
     the journal version ("(1.5)", "the remark on p. 537").
   - [Ge, Theorem 5.2 and (5.5)]: checked in a scan of the journal article (kept in /tmp only).
   - [Ma, p. 283]: checked only against the verbatim excerpt in `targets/phi-symmetric-measures/NOTE.md` (item K9) and
     hostile F2; the book itself was not accessed.
   - [KP]: cited without a theorem number, for the real-analytic implicit function theorem.
6. **Companion papers.** [RG] is `paper/reflectionless-growth/`. Its `STATUS.md` (revision 1) gives the title "Isolated
   clusters and gaps in reflectionless measures for Riesz transforms", but its `main.tex` now has "Power growth of
   reflectionless measures for Riesz transforms": the title was changed in the commit fd9acd39, and the working tree had
   further uncommitted edits to that file at the time of writing. [RG] uses the current title. The paper cites [RG] once,
   without result numbers ("The same virial mechanism is the starting point of the companion paper [RG] on nice
   reflectionless measures", §1.4), which is accurate for the current version. The title should be checked again when that
   paper is final. [SM] is `paper/phi-symmetric-measures/` (title as in its `main.tex`); only its lettered Theorem A is
   cited, with φ = 1_{[0,1)} ∈ 𝔉. Rechecked when this paper was marked final (2026-12-08 10:18 PT): [RG] (version 2) and
   [SM] are final, and the titles in their `main.tex` equal the bibliography entries.
7. **Literature statements** rest on hostile §9 (citing works of JNRT, JN I/II, ENV, Prat–Tolsa, Reguera–Tolsa,
   symmetric measures, Cauchy-transform reflectionless measures, Riesz gases): "We are not aware of other examples of
   reflectionless measures for the s-Riesz transform, s ∈ (d−1, d), in the literature" (§1.4), "new as far as we can tell"
   for Theorem A, Theorems C and D, and Proposition H (§1.4), and "Every reflectionless measure … known to us is the
   image of a product measure" (Problem 5).
8. **Not included:** hostile F8(ii) (β-harmonicity of t_+^{β/2−1}) and F8(iii) (M. Riesz's equilibrium density
   (1−v²)^{β/2−1} of an interval, with zero free field; hostile `check_interval_equilibrium.py`), since neither is used;
   constructor Lemma 2.5 (weak limits).
9. **Numerical scripts:** the source `code_hostile/periodic_tools.py` states a tail error O(M^{−3−β}); its own self-test
   shows errors of the same sign in both tails, of size 4.1·10^{−7} at M = 50 and 1.7·10^{−9} at M = 500 (β = 0.4, P = 3),
   consistent with O(M^{−2−β}) per class of atoms. The copy in `code/` states O(M^{−2−β}) and prints the self-test for
   M = 50 and 500; the scripts use M = 20000 or 6000. Only the docstring and the self-test output changed, so no number
   quoted in the paper is affected. In
   `check_periodic_families.py` the Newton loop now stops before the update once |G| < 10^{−12}; hence |G| ≤ 3.7·10^{−13}
   (the hostile run printed 3·10^{−14}), and the paper says |G| ≤ 4·10^{−13}.

## Credits (as printed in §1.4)
As in `audit_hostile.md` §11 and `AUDIT.md`: Theorem A new as far as we can tell, but routine; Proposition B folklore
([Ma, p. 283]; [SM, Theorem A] for the one-dimensional symmetric measures); Theorems C and D new as far as we can tell,
but elementary, and their measures on the line with unequal gaps are not symmetric; Theorem F uses the mechanism of
[JN2, Proposition 10.2] with [JN2, Lemma 10.1], and the clamps remove the energy hypothesis; the phenomenon of
Proposition G is pointed out in [JN2, Remark 10.3] for the arcsine density; Proposition H new as far as we can tell, but
routine; Lemma 8.2 is the case N = 1 of Getoor's formula [Ge, Theorem 5.2 and (5.5)], used in the pointwise form of
[Dy, Theorem 1]; the virial mechanism is also the starting point of [RG]; no other examples in the literature are known
to us. §1.4 also describes the equations as the equilibrium equations of a periodic system of weighted particles with
pair interaction −|t|^{1−β}.

## Audit record
- Before the paper: `targets/reflectionless-products/AUDIT.md` (hostile audit with fixes F1–F10, blind reconstruction
  H1–H7, coordinator's verdict 2026-12-08 08:09 PT): N060 PARTIAL (modest).
- Paper audits and revision 1:

| Item | File (md5) | Version | Verdict / result | Required fixes | Optional suggestions |
|---|---|---|---|---|---|
| Paper audit 1 | `AUDIT_paper_1.md` (45b7ba058df2feec6d800272d92205f6) | revision 0: `main.tex` 690cad7f…, `main.pdf` dfa7fc12… | **PASS WITH FIXES**: the mathematics is correct and complete; every result stated as proved, including flagged items 1 and 2, verified line by line; independent computations in `code_audit1/`; the nine `code/` outputs reproduced byte for byte; PDF identical after masking dates and /ID | 3 (§9), all wording: F1 (§1.2, the "nice" sentence), F2 (Remark 4.4(a), pairwise distinct weights), F3 (paragraph after Corollary E, a common bound for countable lists) | §10, four remarks |
| Paper audit 2 | `AUDIT_paper_2.md` (94ba6868f0f4f58f08768a96d4942227) | revision 0: `main.tex` 690cad7f…, `main.pdf` dfa7fc12… | **PASS WITH FIXES**: no error in any statement, proof, constant or numerical claim; analytic core re-derived independently (`code_audit2/`); framing, credits and scope accurate; the nine `code/` outputs reproduced; rebuild identical up to dates and /ID | 1: Fix 1 (§1.2, the "nice" sentence) = F1 | §5 (a)–(c) |
| Revision 1 | `REVISIONS.md` | `main.tex` e3580919…, `main.pdf` 3df94d5b…, 20 pp. | the three distinct required fixes applied with the auditors' texts verbatim; for §1.2, audit 1's text (reason in `REVISIONS.md`) | F1 = Fix 1, F2, F3 | none applied |
| Re-review 1, audit 1 | `AUDIT_paper_1.md`, appendix "Re-review of revision 1" (file md5 now 57054751e5b0fa9ac4932bc4f2abd794) | revision 1: `main.tex` e3580919…, `main.pdf` 3df94d5b… | **PASS**: the diff against ce28f89 changes exactly l. 78, 186 and 573; applying F1–F3 verbatim to the audited file gives the revised `main.tex` byte for byte; four-pass /tmp build clean, 20 pp., identical to `main.pdf` after masking dates and /ID; md5 values correct | none | §10 remarks remain optional |
| Re-review 1, audit 2 | `AUDIT_paper_2.md`, appendix "Re-review of revision 1" (file md5 now 198484ed072239defc5c024d01554b5b) | revision 1: `main.tex` e3580919…, `main.pdf` 3df94d5b… | **PASS**: the §1.2 text (audit 1's wording) is exactly the definition of [JN2] and as precise as Fix 1; F2 and F3 checked and correct; nothing else changed; clean /tmp rebuild identical to `main.pdf` up to dates and /ID; md5 values match | none | §5 remarks remain optional |

Changes in the paper (revision 1; line numbers of revision 0, unchanged in revision 1):
1. §1.2, l. 78 (audit 1 F1 and audit 2 Fix 1). The sentence now says that nice in the sense of [JN2] means
   μ(B(x,r)) ≤ Λr^s for all balls B(x,r) and some Λ > 0, and that m_d violates this bound for large r and the two examples
   made of hyperplanes for small r. Before, it said "among other things" and "for small r" for all three examples.
2. Paragraph after Corollary E, l. 186 (audit 1 F3). It now reads "no finite list of such families, and no countable list
   of such families with a common bound on the number of parameters, contains all reflectionless product measures".
3. Remark 4.4(a), l. 573 (audit 1 F2). It now uses Theorem D(ii) to obtain configurations near the lattice whose three
   weights are pairwise distinct, in place of w_1 ≠ w_2. It notes that translations and scalings preserve "two of the three
   weights in a period are equal", and it gives the weights w = (1, 1.1, 0.95) of the example in §8.3(b).

No statement, proof or constant changed, and the numbering is unchanged. (2.7) moves from p. 6 to p. 7, and §8.2 and
Lemma 8.2 from p. 17 to p. 18; every other label is on the same page as in revision 0.

## References
Nine items. Each DOI was checked against its Crossref record (2026-12-08), and each arXiv identifier and version against
the arXiv API. Revision 1 did not change the bibliography.
- [Dy] Fract. Calc. Appl. Anal. 15 (2012), no. 4, 536–555, doi:10.2478/s13540-012-0038-8; arXiv:1103.3387v2 (cited
  numbers refer to this version, as the entry says).
- [Ge] Trans. Amer. Math. Soc. 101 (1961), no. 1, 75–90, doi:10.1090/S0002-9947-1961-0137148-5.
- [JN1] J. Anal. Math. 135 (2018), no. 2, 599–638, doi:10.1007/s11854-018-0047-6; arXiv:1409.8556v1.
- [JN2] J. Eur. Math. Soc. 21 (2019), no. 2, 549–583, doi:10.4171/JEMS/844 (Crossref lists the issue date 2018-11-02;
  volume 21 is the 2019 volume); arXiv:1507.08329v1 (cited numbers refer to this version).
- [JNRT] Mem. Amer. Math. Soc. 266 (2020), no. 1293, doi:10.1090/memo/1293; arXiv:1602.02821v2 (cited numbers refer to
  this version).
- [KP] 2nd ed., Birkhäuser Advanced Texts, Birkhäuser, Boston, 2002, doi:10.1007/978-0-8176-8134-0.
- [Ma] Cambridge Studies in Advanced Mathematics 44, Cambridge University Press, 1995, doi:10.1017/CBO9780511623813.
- [RG], [SM]: companion preprints, 2026, with the titles of `paper/reflectionless-growth/main.tex` and
  `paper/phi-symmetric-measures/main.tex` (item 6).

## Reproducibility (`code/`)
Python 3.12 with mpmath 1.3, numpy and scipy; the output of each script `X.py` is `X_output.txt` next to it (the naming of
the companion papers); the directory is 88 KB. Evidence only; no proof uses it. Runtimes from one parallel run of all nine
scripts (wall clock). Both paper auditors reran all nine scripts and obtained identical outputs. Revision 1 did not change
`code/`.
- `periodic_tools.py` (0.6 s; §8.3(h)): method (B), the absolutely convergent sums of Lemma 3.1(b) with midpoint tails, and
  method (A), the Hurwitz kernel of Lemma 3.6(i) and Corollary 3.7; self-test 4.1e−07 (M = 50), 1.7e−09 (M = 500).
  From `code_hostile/periodic_tools.py`: docstrings (paper numbering, corrected tail order), a second self-test value.
- `check_three_periodic.py` (1.0 s; §8.3(a), Theorem C, Remark 4.1): 35 sample points, max |direct − zeta| = 4.85e−11;
  δ = −0.26: A_2 = +1.8386e−02; differences ≤ 6.4e−12 (B), Hurwitz fields ≤ 9.1e−13 (A); control 0.0131–0.1266; ratios
  4.5525063675, 0.4748488115, 29.9105889815 (and 0.1378601387, 148.0188506959). From `code_hostile/check_thm33.py`:
  docstrings, labels, a counter of sample points; a sample point that the source skipped (δ = 0.6) removed.
- `check_periodic_families.py` (9.4 s; §8.3(b), Theorem D, Lemma 4.2): Jacobian vs circulant ≤ 7.19e−08, eigenvalues
  match (including 0); Newton |G| ≤ 3.7e−13, Hurwitz field spread ≤ 1.0e−11, gaps 1.031067, 1.007622, 0.961312 (β = 0.3,
  N = 3, w = (1, 1.1, 0.95)); N = 2: 3.5e−12, transversal derivatives −2.9422, −4.1807; S > 0 on the grid for five β, and
  integral vs polylogarithm ≤ 1.7e−21. From `code_hostile/check_thm34.py`: A(θ) = 0 at θ ∈ 2πℤ; the integral of
  Lemma 4.2 with the substitution u = v^{1/β} (accurate also for β = 0.05); the Newton stopping rule (item 9); names.
- `check_global_uniqueness.py` (4.4 s; §8.3(c), Remark 4.4(b)): residual ≤ 3.2e−12, spread over four starts ≤ 6.6e−13,
  Hurwitz field ≤ 2.5e−10, gaps 0.199929–1.860777. From `code_hostile/check_global_convexity.py`: docstring (illustration,
  not a claim), names.
- `check_reduction_halfline_fourier.py` (29.6 s; §8.3(d), Theorem A, Propositions G and H): c_{d,s} for four (d, s) and
  Fourier coefficients of Φ_1, 12 digits each; V(1.7) for γ = λ ∓ 0.05, λ: sign change, |V(λ)| ≤ 5.5e−30; Θ vs closed
  form ≤ 6.3e−30; ℓ_ν(g) from (2.7): 16.474873 (β = 0.5), 6.980081 (β = 0.8), equal to Θ. From
  `code_hostile/check_misc.py`: 30 digits instead of 20; V by quadrature with singularity-removing substitutions; e(x) via
  Gauss hypergeometric functions (two formulas on (0, 1), continuity at 1 checked); its Lemma 6.4 and Getoor-constant
  checks removed (the next script does them more accurately).
- `check_free_field.py` (1.0 s; §8.3(e), Lemma 8.2, Proposition G): max |F(x) − C_β x| ≤ 2.9e−30 (1.1e−24 at β = 0.99);
  singular integral vs π/sin(πβ/2) ≤ 1.6e−30; logarithmic integral vs Θ: 5.6e−28, 1.9e−29. From
  `code_hostile/check_lemma64_precise.py`: the near part as a second difference evaluated with expm1/log1p, the part
  |v| > 1 in closed form.
- `check_free_field_polynomials.py` (1.0 s; §8.3(f), Remark 8.3): deviations ≤ 1.2e−30, leading coefficients +2.075986 …
  +1.492789. From `code_hostile/check_P.py`: docstring and labels.
- `slab_atom.py` (2 min 0.3 s; §8.2, §8.3(g), Lemmas 8.2 and 8.4): linearity check (C_β to ten digits); for n = 6, residuals
  ≤ 2.24e−15 (l = 0.05), 2.23e−11–1.42e−10 (l = 0.2), 3.04e−07–1.77e−06 (l = 0.35), 1.38e−04–6.59e−04 (l = 0.45, not
  converged); slab masses as in §8.2; p > 0 on the grid in all cases. From `code_A/slab_atom.py`: docstrings and labels;
  C_β printed.
- `slab_atom_check.py` (5.3 s; §8.3(g)): β = 0.5, l = 0.2, n = 6, field ≤ 6.327e−11 at five points, field of the atoms
  alone 0.906879003218261. From `code_A/slab_atom_check.py`: docstring and labels.

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on `main.tex` md5 e3580919…, `main.pdf` md5 3df94d5b…, 20 pp.).
Credit as recorded in `targets/reflectionless-products/AUDIT.md` and printed in §1.4: Theorem A new as far as we can tell, but routine; Proposition B
folklore; Theorems C, D and Corollary E new as far as we can tell, but elementary; Theorem F by the mechanism of [JN2, Proposition 10.2]; Proposition H
new as far as we can tell, but routine. The full description remains open: N060 PARTIAL (modest). Marked final 2026-12-08 10:18 PT.

(History) Revision 0 was awaiting two independent paper audits; both returned PASS WITH FIXES. Revision 1 was awaiting confirmation by both paper
auditors; both re-reviews returned PASS.

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 2b5f02bc96f4b23c9fe9e4fd338a6836 (before: 03aa8ebaa3a769bb9db14455abbf6b3e), `main.pdf` 154 pages, md5 3fdc278db7e3d46f61fa70c856085361 (before: 06380be5df0abb01736959f91e5a217c); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
