Curated by Paata Ivanisvili

## Version 2.1 (04:17 PT, 22 December 2026): Huovinen's set is excluded; the paper stays FINAL

The abstract named sets of Huovinen's type as an open case, and Section 15, item (1), called Huovinen's set the natural test case. Both sentences are changed, one sentence is added after Proposition H, and a dated note at the end of item (1) states the new results. The question itself was still open then; it is answered since 29 December 2026 (no; targets/ad-regular-zbar-4). New: the version line and one entry at the end of the bibliography ([28]); the numbers of the other references are unchanged. The earlier acknowledgment is replaced.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 2.1".
Acknowledgments: standard acknowledgment sentence.
33 pages. `main.tex` md5 `be03be4f18999d5e3b3457bab1be23bd`, `main.pdf` md5 `de11b7db6203f7fd4a2724e7d32b969c`. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings and no undefined references; one overfull box of 3.09pt in Section 9.3 and one underfull vertical box, both as in version 2; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `66d643ca832cbaa175268c8d33b1aa7e`, `main.pdf` md5 `d896919dfdcfd7c910b470177fe4b722`; its record follows.

# STATUS — paper/ad-regular-zbar-kernel

## Version 2: FINAL (2026-12-09 17:07 PT; both version-2 paper audits passed with fixes; revision 1 confirmed by auditor 2 and failed by auditor 1 on one wording line; revision 2 confirmed by both: `AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 2)"; `main.tex` md5 `66d643ca832cbaa175268c8d33b1aa7e`, `main.pdf` md5 `d896919dfdcfd7c910b470177fe4b722`, 33 pp.)

## Version 2, revision 2 (17:03 PT; coordinator, one line)

- Audit 1's confirmation of revision 1 (`AUDIT_paper_1_v2.md`) returned FAIL on one wording item only; audit 2's confirmation returned PASS.
- Applied exactly (line 217): "which gives the divergence almost everywhere in Theorem~\ref{thm:C}(a) only for finite $G$;" →
  "which gives the unboundedness; it checked the divergence almost everywhere in Theorem~\ref{thm:C}(a) only for finite $G$, where it follows from the
  fixed-point criterion;".
- Rebuilt in /tmp (four pdflatex passes): 33 pp., no undefined references, no LaTeX warnings, one pre-existing 3.09pt overfull hbox.
- `main.tex` md5 `66d643ca832cbaa175268c8d33b1aa7e`, `main.pdf` md5 `d896919dfdcfd7c910b470177fe4b722`. Awaiting confirmation of revision 2 by both auditors.
## Version 2

Status: **REVISION 1 of version 2** (2026-12-10), awaiting confirmation by both paper auditors. `main.tex` md5
`a00ba68e432a8d7efa58491dc889ed3f`, `main.pdf` md5 `1efab8b75216524b6c07f6cf21518222`, 33 pp.

History:
- Draft v2 (2026-12-09): `main.tex` `8de3b34922b610c6b9830cd1cc644de7`, `main.pdf` `320c5c22f1152e6141c721eadaf3cd99`, 32 pp.
- Both paper audits returned **PASS WITH FIXES** (committed in b124b71c): `AUDIT_paper_1_v2.md` (F1–F8) and
  `AUDIT_paper_2_v2.md` (R1–R4).
- The writer ran no git command that writes and did not touch the audit files.

### Revision 1 of version 2

- Files: `main.tex` `a00ba68e432a8d7efa58491dc889ed3f` and `main.pdf` `1efab8b75216524b6c07f6cf21518222`, **33 pages**. The
  bibliography now runs onto p. 33, as in both auditors' test builds. `code/` is unchanged.
- Build: pdfTeX (TeX Live 2023), four passes in the scratch directory `/tmp/v2r1build`, each exiting 0. Only `main.pdf` was
  copied back.
  - No errors, no LaTeX warnings, and no undefined references or citations.
  - Overfull boxes: only the 3.1pt `\hbox` in the first paragraph of §9.3, unchanged from the draft. The draft's 2.3pt title-page
    `\vbox` is gone.
  - One underfull `\vbox` (badness 10000) on p. 28, the page ending with the proof of Theorem G before §12. It is not an overfull
    box.
- Numbering: every existing label keeps its number. New items are Remark 9.10 (`rem:pmid`, patterns without rotations, at the
  end of §9) and the bibliography entry [Wan97] (number 27).
- Formalities: the author line, `pdfauthor` and the acknowledgment are unchanged. The grep for company and product names, e-mail
  patterns, URLs, `\address`, `\email` and `\thanks` again finds only the acknowledgment line.

#### Required fixes

| audit | item | location in `main.tex` | done |
|---|---|---|---|
| 1 | F1: scope of the abstract (three replacements) | abstract, sentences 2, 6 and 7 | yes. Replacements 1 and 3 as written. Replacement 2 is merged with R1: "provided in the latter case that no Moran set given by a limit of shifts of the sequence of patterns lies in a line" (R1), then "and to graph-directed sets with a graph-directed strong open set condition" (F1) |
| 2 | R1: (F3) for touching Moran sets; uniform separation for the whole span | abstract | yes, merged with F1 as above. The whole-span sentence is the same in both audits |
| 1 | F2: §1.1 "uniformly controlled overlaps" | §1.1, paragraph after Problem 1 | yes, as written |
| 1 | F3: first pass not checked; second pass confirmed Theorem A without the divergence for infinite G | §1.8, verification paragraph | yes, as written. Per the task, the sentence on the third pass now reads: "Its first blind reconstruction produced no output, so it checked nothing; a second blind reconstruction was run, and the third pass was checked by its audit and by this second reconstruction" |
| 1 | F4: Theorem E's verification level | §1.8, first and last items of the list | first item as written in F4. The last item is merged with R4 and the task's wording (next row) |
| 2 | R4: only the unboundedness in Theorem E was fully reconstructed and audited | §1.8, first and last items | yes, merged with F4. The last item is now headed "Written for this paper and checked only by the two independent paper audits of this version, which verified them in full; no pass of work checked these proofs". It lists three items: the divergence a.e. in Theorem A for infinite G (§7.1); the divergence a.e. in Theorem E (through Lemma 8.10); and the pure unrectifiability (Lemma 9.2), "which the passes treated only in outline". It keeps F4's "in a remark that it did not check in detail" and R4's description of the Theorem E combination. The second item adds that the written proofs of Lemmas 9.2 and 9.5(d) were checked only by the two paper audits |
| 1, 2 | F5 / R3: graph-directed OSC ⇒ SOSC (Wang 1997) | §15 item 3; bibliography | yes, merged. F5's sentence plus R3's disc remark and conclusion "So Theorem G holds under the graph-directed open set condition". `\bibitem{Wan97}` as in both audits |
| 1, 2 | F6 / R2: Moran patterns with linear parts ±id are covered | §15 item 2 | yes, merged. R2's inserted sentence is as written, with a reference to the new Remark 9.10. F6's last clause reads "when some linear parts are not ±id" (F6 had "are non-trivial"; R2's ±id is the exact exception). F6's added final sentence became Remark 9.10, with proof |
| 1 | F7: Theorem G, Step 2, factor 1/min_v π_v | §11, proof of Theorem G, Step 2 | yes, as written. Audit 2's S1 consequence is appended: "and S_0 in Lemma 9.5(d) is chosen with ε(S_0) < min_v π_v/2" |
| 1 | F8: §7.1 remark, "first part" of Theorem A | §7.1, paragraph after the proof of Theorem A | yes, as written |

#### Optional suggestions

| audit | item | location | done |
|---|---|---|---|
| 2 | S1: S_0 under conditioning | §11 Step 2 | yes, merged into F7 |
| 2 | S2: § mark on the divergence in Lemma 8.10 | Lemma 8.10 | yes |
| 2 | S3: state the ±id strengthening where readers see it | §1.4 after Theorem F; abstract (one sentence); Remark 9.10 | yes |
| 2 | S4: abstract first sentence | abstract | superseded by F1's required text |
| 1, 2 | O2 / S5: Theorem G under the graph-directed OSC | §1.5, paragraph after Theorem G | yes. Theorem G's statement keeps the strong form |
| 1 | O1: [CU15, Thm 4.1] credit for C(a) on rotation-free OSC sets such as T_4 | §1.8, novelty sentence | yes |
| 1 | O3: principal values under the OSC also cite Lemma 9.2 | §15, "Principal values" | yes |
| 1 | O4: the audit's proof of C(a) gives the divergence only for finite G | §1.8, second item | yes |
| 2 | S6, last nit: "checked only by the paper audits" | §1.8, last item | yes, as part of the R4 merge |
| 1, 2 | O5 / S6: N_0 = 4D² in Lemma 9.1(d); explicit coding choice in Lemma 9.4(a) | — | no; both audits call them harmless |
| 1 | O6: a reference for weak limits (Tol14 Ch. 8 or Mattila–Verdera) | — | no; I could not check the exact location |

#### Flagged items after revision 1

These are the items of the list below, plus Lemma 8.10's sentence "if B = ∞ then T*_k1 = ∞ μ_ω-a.e." (now marked §). Both paper
audits of version 2 checked all flagged items and found no mathematical error. The one gap they found was the missing conditioning
factor in the proof of Theorem G, which is now fixed by F7.

- Title: *Singular integrals with kernel z̄/z² on self-similar and Moran sets*.
- Problem N053 (question of Jaye and Nazarov) is **not** answered. Version 2 adds the following:
  - OSC self-similar sets, where pieces may touch (Theorem C, including "T_K bounded ⇔ E in a line");
  - Moran sets with uniformly separated pieces (Theorem E), and with touching pieces under a uniform strong OSC (Theorem F);
  - graph-directed sets (Theorem G);
  - the blow-up principle (Theorem D), with the whole span 𝒦 for Moran sets whose orbit closure contains a periodic
    environment (Corollary D1), almost surely for random environments (Corollary D2);
  - T*_K1 = ∞ a.e. for every G on SSC sets (Theorem A, §7.1), flagged.
- Formalities:
  - The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}` and the
    acknowledgment the prescribed acknowledgment sentence are unchanged.
  - A grep of `main.tex` for company and product names, e-mail patterns, URLs, `\address`, `\email` and `\thanks` finds only the
    acknowledgment line.

### Files and checksums (version 2 draft; `code/` unchanged in revision 1)

| file | md5 | notes |
|---|---|---|
| `main.tex` | `8de3b34922b610c6b9830cd1cc644de7` | amsart |
| `main.pdf` | `320c5c22f1152e6141c721eadaf3cd99` | **32 pages** |
| `code/touching_T4.py` | `0c7f28f729b8b1b1ed258170778d9837` | = `code_C/touching_T4.py` |
| `code/touching_T4.txt` | `c8a894ee9a59c62402fedbbef80e9cc2` | re-run; differs from `code_C` and `code_hostile_C` output only in the timing line |
| `code/touching_T4R.py` | `94c3d7d38901f2925127b028d973de1e` | = `code_C` |
| `code/touching_T4R.txt` | `08883cbb7ef192d1193d3856eb0c70da` | = `code_hostile_C` re-run |
| `code/crosscheck_T4.py` | `c7823c4388a9619aa34008f4a090b0c6` | = `code_C` |
| `code/crosscheck_T4.txt` | `31cbf91f0960b428851d8183595ec73d` | = `code_C` |
| `code/multipole_check.py` | `32cc7bb965a5efb43f08d61ba70cbab7` | = `code_hostile_C` (mpmath, 40 digits) |
| `code/multipole_check.txt` | `ac97314b9cf2f8995b9ef8ea00b9195e` | = `code_hostile_C` |
| `code/compare_bounds.py` | `9ba26b15e0dbd8f1c55b7e9893d3fc7b` | = `code_hostile_C` |
| `code/compare_bounds.txt` | `2b070c97987764c8f66715afc746a683` | = `code_hostile_C`; worst ratio 0.308 |

- The version 1 scripts in `code/` are unchanged.
- Re-run commands, each taking a few seconds, from `code/`: `python3 touching_T4.py`, `python3 touching_T4R.py`,
  `python3 crosscheck_T4.py`, `python3 multipole_check.py`, `python3 compare_bounds.py`.
- Build: pdfTeX (TeX Live 2023), four passes in the scratch directory `/tmp/v2build`, each exiting 0. Only `main.pdf` was
  copied back.
  - No undefined references or citations.
  - Overfull boxes: a 2.3pt `\vbox` (title page, output routine) and a 3.1pt `\hbox` (first paragraph of §9.3); none is over 5pt.
- PDF metadata: Title "Singular integrals with kernel conj(z)/z^2 on self-similar and Moran sets", Author "Curated by Paata
  Ivanisvili".

### Sources read (md5)

| source | md5 |
|---|---|
| `targets/ad-regular-zbar-kernel/AUDIT.md` (third pass; coordinator's verdict, third pass) | `9731965cf13f69ea5158213ed74b05b0` |
| `targets/ad-regular-zbar-kernel/constructor_C.md` (v8) | `d2aa8cd1aca96a1143b5634aca83fac8` |
| `targets/ad-regular-zbar-kernel/audit_hostile_C.md` | `4548566f7ce2a8d8fec278c863c9b089` |
| `targets/ad-regular-zbar-kernel/blind_reconstruction_C2.md` | `38dd5a9a37b8c21010ab75f7110c057d` |
| `targets/ad-regular-zbar-kernel/blind_statements_C.md` | `6b6ef7444b421ae3dfd9819408096ba2` |
| `code_C/touching_T4.py` | `0c7f28f729b8b1b1ed258170778d9837` |
| `code_C/touching_T4R.py` | `94c3d7d38901f2925127b028d973de1e` |
| `code_C/crosscheck_T4.py` | `c7823c4388a9619aa34008f4a090b0c6` |
| `code_C/touching_T4.txt` | `147a5f4f31c77f57fe016dc8ab2bca4c` |
| `code_C/touching_T4R.txt` | `ae07681170a3e7132e11b5b263d943ac` |
| `code_C/crosscheck_T4.txt` | `31cbf91f0960b428851d8183595ec73d` |
| `code_hostile_C/multipole_check.py` | `32cc7bb965a5efb43f08d61ba70cbab7` |
| `code_hostile_C/multipole_check.txt` | `ac97314b9cf2f8995b9ef8ea00b9195e` |
| `code_hostile_C/compare_bounds.py` | `9ba26b15e0dbd8f1c55b7e9893d3fc7b` |
| `code_hostile_C/compare_bounds.txt` | `2b070c97987764c8f66715afc746a683` |
| `code_hostile_C/touching_T4.txt` (= `rerun_T4.out`) | `ca7dc4b11f3bf951af0d92ce5861cae2` |
| `code_hostile_C/touching_T4R.txt` (= `rerun_T4R.out`) | `08883cbb7ef192d1193d3856eb0c70da` |
| version 1 `main.tex` (starting point) | `7b87984ead8abd55cd5768cb7e6e0ca5` |

The first blind reconstruction of the third pass (C) produced no output; there is no file for it.

### Numbering map (version 2 ↔ version 1 ↔ third-pass sources)

| version 2 | version 1 | constructor C (v8) | blind C2 (statements `blind_statements_C.md`) | hostile C |
|---|---|---|---|---|
| Theorem A (T*_K1 = ∞ a.e. for **every** G; §7.1) | Theorem A (a.e. only for finite G) | — | remark in "Discrepancies / remarks" | — |
| Theorem B (SSC, whole span) | Theorem B | — | — | — |
| Theorem C (a),(b),(c) (OSC); proof §9.5 | — | Theorem C (§§3–8) | R1 (a),(c),(d) via R6; (b) outline | valid; m1 n/a (§7 periodic paths) |
| Theorem E (uniform SSC Moran), §8 | — | Theorem E (§11) | R5 (full reconstruction) | valid |
| Theorem F (touching Moran), §9 | — | Theorem F (§11A), Lemmas F.0–F.4, 11.5′ | R6 (outline, two ⚠ steps) | valid with m1 |
| Theorem D (blow-up), §10, Lemma 10.1 | — | Theorem D (§9) | R3 | valid |
| Corollary D1 (periodic point in orbit closure) | — | Corollary D′ (§9) | R4(b) | valid |
| Corollary D2 (random environments) | — | Corollary D‴ (§9) | R4(c) | valid |
| Theorem G (graph-directed), §11 | — | Theorem C-GD (§9A) | R2 (outline) | valid with m9 (wording) |
| Proposition S (sector), §12 | Proposition C | — | — | — |
| Proposition H (Huovinen), §13 | Proposition D | — | — | — |
| §14.1 touching examples T4, T4R; Table 2 | — | §10 | — | §4 (re-run, 40-digit check) |
| Lemma 7.2 (dichotomy) | Lemma 7.2 (`lem:M1`), extended | — | — | — |
| Lemmas 8.4–8.17 | — | §11 lemmas | R5 Steps 0–4 | — |
| Lemmas 9.1–9.9 | — | §11A, F.0–F.4 | R6 Steps T0, 6.1–6.3 | m1, m4–m6 |
| Lemma 9.8 (OSC reduction) | — | §3 | R1 | m8 |

Version 1 section numbers §§2–7 are unchanged; v1 §8 (sector) is now §12, v1 §9 (Huovinen) §13, v1 §10 (computations) §14 and
v1 §11 (open problems) §15.

### Hostile-audit fixes (audit_hostile_C.md, §2)

| item | fix required | where applied in version 2 |
|---|---|---|
| m1 (the substantive fix) | Lemma F.3, Lemma 11.5′ and the proof of Theorem F only along backward paths with infinitely many special letters | §9: cones and the spiral identity are built only over *special pasts* (special blocks at levels K_i with K_{i+1} − K_i > n_0 + 1); Lemma 9.5(c),(d) uses special blocks in the past; the symmetry step changes a letter just beyond a special block, so the changed past is again special (proof of Theorem F; Lemma 9.7) |
| m2 | uniform Lipschitz constant 8C_K A/η_0 | moot: the proof here is the blind's, not the first-return one; constants written out (Lemma 9.5(b), L_η = 32c_0AΛ_0(η)) |
| m3 | rename return time; cite Kakutani | moot: no induced maps are used (natural extension of the skew product instead) |
| m4 | write out local AD-regularity, PU, finite length | Lemma 9.1(d) (volume argument) and Lemma 9.2 (written in full, flagged) |
| m5 | continuum of finite length: use Besicovitch–Federer, not Falconer | Lemma 9.2 uses Besicovitch–Federer [Mat95, Thm 18.1] and projections |
| m6 | cite Mattila Thm 6.9 for the density comparison | Lemma 8.4(b) cites [Mat95, Thm 6.9]; Lemma 9.1(d) refers to it; Lemma 9.2 uses [Mat95, Thm 15.19] for approximate tangents |
| m7 | credit [Mat82] for PU of OSC self-similar sets | §1.8 credit paragraph ("due to Mattila [Mat82], also under the OSC"); Lemma 2.13 is attributed to [Mat82] |
| m8 | bounded O: R > max_j |b_j|/(1 − r_j) strictly | Lemma 9.8 |
| m9 | C-GD wording: (ix) contradiction, (x) unions, (vii) twists only along cycles | §11 Step 3: infinite G_1 handled by an explicit argument (torsion subgroup of a finitely generated abelian group); unions omitted (listed in §15 item 3); transport only along cycles at v_1 |
| m10 | numerics labels; touching point S_1(0) = S_0(1+i) = (1+i)/4 | §14.1, Table 2, §1.8: "discretisation error bounded rigorously, rounding not bounded, confirmed independently at 40 digits"; touching point stated correctly |

### Verification levels as stated in the paper (§1.8)

- Full independent reconstruction and audit: Theorem E; Corollaries D1, D2 (through Lemma 10.1 and Theorem B).
- Audit and a detailed blind outline, written out in full here: Theorem F and Theorem C(a),(c).
- Audit and blind outline only: Theorem C(b), Theorem G, and Theorem D for non-SSC limit sets.
- Written for the paper, not checked: the divergence a.e. for infinite G in Theorem A.
- Computer-assisted: the T4/T4R integrals of §14.1.
- Known in substance: Theorem D and the Livšic steps.
- New as far as we can tell: E, F, G, C under the OSC, and "bounded ⇔ collinear".

### Flagged items for the paper auditors (§ in the paper)

1. **Theorem A, divergence a.e. for infinite G (§7.1).** Proof combines v1 Lemmas 7.2, 7.3, 7.6 and Prop. 5.7 without assuming
   T_K bounded. It was not checked by any pass.
2. **Lemma 9.2 (pure unrectifiability and total disconnectedness of touching Moran sets).** It goes through an approximate
   tangent [Mat95, 15.19, 6.2], cylinder blow-ups, portmanteau, and Besicovitch–Federer. Marked ⚠ by blind C2.
3. **Lemma 9.5(d) (the recurrence step of the Livšic lemma).** It uses backward margins max(r_{Φ_j}ρ(x), r_min^{j*_j}η_0), the
   choice of θ with κ = r_max r_min^{−θ} < 1, uniform tails ε(S), Λ_0(η) and L_η. Marked ⚠ by blind C2.
4. **Theorem C(b) (§9.5).** For finite G it uses the vector kernel k_G with Theorem F, a different route from the audited one.
   For infinite G it uses Lemma 7.7 under the OSC with [MMV96].
5. **Theorem G (§11).** Proved by the method of §9 with these changes:
   - a Markov measure from the Perron vector;
   - the strong Markov property, and a reversed chain for pasts;
   - block swaps γ ↔ γ′ in the symmetry step;
   - vertex-dependent vector kernels k_w = (k∘g)_{g∈H_w}, where the H_w are right cosets of G_1.
6. **Theorem D for OSC limit sets (§10).** It relies on Theorem C(b). Corollaries D1 and D2 use only Lemma 10.1 and Theorem B.
7. **Details written by the paper writer.** These were checked by the writer only:
   - the kernel-difference constant 4c_0 in (8.3);
   - X_ν := supp ν^ext in Lemma 9.7;
   - L_η uniform in the two-sided environment;
   - the dichotomy constant 2/δ_1, from Lemma 2.12 with c_0 = 1;
   - Remark 9.9 (an explicit witness via good triples);
   - Theorem C(c) via the Hilbert transform;
   - the identification H¹|_E/H¹(E) = natural measure by Hutchinson's W_1 contraction (Lemma 9.8; also §11 Step 1).

## Version 1 — record (FINAL; unchanged below)

Status: **FINAL** (2026-12-08 23:36 PT; passed two independent paper audits: both PASS WITH FIXES on the draft; revision 1 confirmed by auditor 2 and failed by auditor 1 on C1; revision 2 confirmed by both with PASS — `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, sections "Confirmation round 2 (revision 2)"; `main.tex` md5 7b87984ead8abd55cd5768cb7e6e0ca5, `main.pdf` md5 748522c7683377ae4b4bc00d359040f7, 18 pp., commit 151eb9fa). History: Revision 2 — awaiting confirmation by both paper auditors (2026-12-08 23:32 PT: auditor 2 PASSED revision 1; auditor 1 FAILED it on C1, the scope of the rectifiability results in §1.2, fixed verbatim with its optional sentence; `main.tex` md5 7b87984ead8abd55cd5768cb7e6e0ca5, `main.pdf` md5 748522c7683377ae4b4bc00d359040f7, 18 pp.). History: revision 1 — awaiting confirmation by both paper auditors

- Title: *Singular integrals with kernel z̄/z² on self-similar sets*
- Problem: N053 (P094-Q1; question of Jaye and Nazarov, IMRN 2018, §1). The question is **not** answered. The paper excludes
  SSC self-similar sets, for all kernels in span{z̄/z², z/z̄², 1/z, 1/z̄}, in particular every k_t. Still open: non-self-similar
  AD-regular sets, and self-similar sets with touching pieces (§11).
- History:
  - Draft: commit 36780a8d, `main.tex` b8aa2cebde7c68624e15e389c96f51b5, 17 pp.
  - Paper audits 1 and 2: PASS WITH FIXES, with no error in Theorems A, B or Propositions C, D.
  - Revision 1: every required fix of both audits applied; see `REVISIONS.md`.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The
  acknowledgment is exactly the prescribed acknowledgment sentence. There are no affiliations, addresses or e-mail
  addresses. A grep of `main.tex` for company and product names, e-mail patterns, URLs, `\address`, `\email` and `\thanks` finds
  only the acknowledgment line.

### Files and checksums (revision 1)

| file | md5 | notes |
|---|---|---|
| `main.tex` | `c105cadb1560e628f7ba9ce39844a158` | amsart |
| `main.pdf` | `686572e4b0d443e2391a018f3e0cfcaf` | **18 pages** |
| `REVISIONS.md` | | each fix: audit item, location, old → new, deviations |
| `code/` | unchanged | `indep_cm.py`, `ssc_tools.py`, `twisted_scan.py` and outputs |

- Build: pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023), three passes in `/tmp`. No warnings, no undefined references or
  citations, no overfull or underfull boxes.
- PDF metadata: Title "Singular integrals with kernel conj(z)/z^2 on self-similar sets", Author "Curated by Paata Ivanisvili",
  Creator and Producer empty.
- Statement numbering is identical to the draft (the `.aux` label numbers agree).
- No cited number changed, so the scripts were not rerun. On the draft, both auditors and the writer reproduced all four outputs
  byte for byte. Commands, run inside `code/`:
  - `python3 indep_cm.py` (~2 s);
  - `python3 twisted_scan.py T3 8` (~35 s);
  - `python3 twisted_scan.py H7 5` (~4 min);
  - `python3 twisted_scan.py Sq4 7` (~4 min).

### Numbering map (paper ↔ verification passes)

| paper | constructor B (v3) | blind B2 / blind B (level 1) | hostile B |
|---|---|---|---|
| Theorem A (finite G; witness; T*1 = ∞ a.e.) | Theorem B | L1–L6, Theorem B (§§2–8) | valid |
| Theorem A (any G) | Theorem B∞ | M1–M3 (§§9–11) | valid |
| Theorem B | Corollaries B′, 6.4 | Corollary B′ (§8, repaired), M4 (§12) | valid |
| Proposition C | Proposition 5.1 | level 1: S1 | valid |
| Proposition D | Huovinen discussion | level 1: S5 (SSC subsets only) and Prop. 6.2 (k_{−1} on rotation-free SSC sets) | §3 (flatness; frozen H_m) |
| Lemma 3.1, Remark 3.2 | CM criterion with rotations | L1, L1′ (vector form) | valid (scalar K) |
| §§4–7 lemmas | cones, rigidity, Livšic | L2–L6, Lemma R, M1–M4 | valid |

### Item table (verification source)

Key: "both" = hostile audit B and blind reconstruction; "hostile-only"; "blind-only"; "new in the paper" = written by the
writer. "Paper audits" = paper audits 1 and 2 of the draft, which checked every item below unless noted.

| paper item | source |
|---|---|
| Theorem A, L²-unboundedness (finite and any G) | **both** |
| Theorem A, witness with ε_w = id | **both**. The refinement "S_w a homothety" is **blind-only** (B2 §8 steps 3–4 with k = K) |
| Theorem A, T*_K1 = ∞ a.e. (finite G) | **both** |
| Theorem A, principal values fail a.e. | **both**. Since revision 1 it is **credited as known**: Huovinen's thesis via the JN quote, or [JM21, Thm 1.1], with [Mat82] and a zero–one law (§11 item 3, from paper audit 2); [CU15, Thm 3.6] under stronger separation |
| Theorem B, finite G | **blind-only** for the vector-kernel proof used. The hostile checked the capture-word route, Remark 6.4 (†) |
| Theorem B, any G | **both** |
| Proposition C | **both** |
| Remark after Prop. C (π/3 vs 2π/3; not necessary) | **new in the paper**, numerical; labelled as numerical in rev. 1 |
| Proposition D, first part (any similarities) | **hostile** (flatness argument, used in the paper). Blind level 1 proved only the SSC case, by a different argument. (H1)–(H3) and Lemma 9.1 are written out in the paper; paper audit 1 checked them against the journal PDF |
| Proposition D, second part (frozen H_m) | **both** (hostile §3.3; blind level 1 Prop. 6.2 for rotation-free SSC sets). The SSC check via the rectangle Q and the null-set details are new details |
| Lemmas 2.4, 2.7, 2.8, 2.11, 2.13 | **both**; constants re-derived by the writer and rechecked by the paper audits |
| Lemma 2.12 | **both** (in the passes' forms). The draft's inclusion was false (paper audit 2); rev. 1 has the corrected constant 2c₀/δ₁ |
| Remark 2.6 | **new in the paper**; correct per both paper audits; unused |
| Lemma 3.1 | scalar K: **both**; vector form: **blind-only** (L1′) |
| Lemmas 4.1, 4.2 | **both**. Lemma 4.1(d) was corrected in rev. 1 (finitely many Y_m only for m < 0; paper audit 1) |
| Lemmas 5.1–5.4, 5.6; Prop. 5.7 | **both** |
| Lemma 5.5 (support rigidity) | **blind-only** |
| Remarks 5.8, 6.4, 7.8 (†) | **hostile-only** |
| Lemmas 6.1, 6.2, Cor. 6.3 | for K with W_0: **both**; W_id form and general k: **blind-only** |
| Lemmas 7.2, 7.3, 7.6, 7.7 | **both** |
| Table 1 | the hostile's independent code, re-run identically by the writer and by both paper auditors |
| §10 energy ratios | the constructor's numerics, re-run identically; heuristic only |
| §11 item 3 (zero–one law) | **new in rev. 1**, from paper audit 2's text; checked by the writer |

### Remaining uncertainties

1. **David 2001** is still unread by anyone. The sentence agrees with two secondary sources (paper audit 1, S6). Its optional
   refinement was not applied.
2. **[CU15, Theorem 4.1]** (the OSC extension, "for fixed points lying in the open set") and the numbers Cor. 5.2 and
   Thms 3.3/3.5/3.6 are taken from the paper auditors' reading of arXiv:1309.6242. The bibliography says the numbering is that
   of the arXiv version; I did not check it myself.
3. **Theorem numbers in books.** Hurewicz–Wallman Thm II 2 and Ch. IV, and Mattila 1995 Thm 15.19, were confirmed by both paper
   auditors through citing literature, not from the books themselves.
4. **A1-S7 rewording.** I wrote "For H¹|_E with 0 < H¹(E) < ∞ (and, in [CMT20], for every measure of linear growth)". The CMPT12
   hypothesis is from memory of its abstract; paper audit 1 checked Chu17, CMT19 and CMT20.
5. **The paper-audit sentence in §1.5** (no error in Theorems A, B, Propositions C, D; factor 2 in Lemma 2.12) describes the audits
   of the draft. The auditors should confirm the wording.
6. **Numerics.** The bounds exclude rounding, and all numerical statements are now labelled as numerical.

### Sources read (md5)

- `targets/ROLES.md` 29591905c29f7e8ce274ec770f358e29
- `targets/ad-regular-zbar-kernel/AUDIT.md` 9c615b466aa92ead168d48d093e1c0fa
- `targets/ad-regular-zbar-kernel/NOTE.md` fd67490a8154d800f0babde93ae95d02 (§§1–3)
- `targets/ad-regular-zbar-kernel/constructor_B.md` 9b991bbf3167026f0c016d3174db845c (v3)
- `targets/ad-regular-zbar-kernel/blind_reconstruction_B2.md` 6d9a999835228b08742d93b36dc3da4a
- `targets/ad-regular-zbar-kernel/blind_reconstruction_B.md` 63ada2d3eaaa0acdb0fd4926aaba944f
- `targets/ad-regular-zbar-kernel/audit_hostile_B.md` 58f4bbce9bd1a0ed5db1a9a04f3c3948
- `problems/N053-an-ad-regular-purely-unrectifiable-measure-with/problem.tex` 0f11ee140ace4e68e655f75684257735
- `data/src/P094/ThreerotationsJulyPV.tex` 008567a2270e782c8c6b7c8d97a7ddec
- `paper/ad-regular-zbar-kernel/AUDIT_paper_1.md`, `AUDIT_paper_2.md` (revision 1)
- house style: `paper/bounded-onb-exponentials/main.tex`

No git commands that write were run. Files were written only in this folder (`main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`)
and in `/tmp`.

## Version 2.2 (29 December 2026)

Four dated notes and one reference: the question of Jaye and Nazarov for the kernel is answered (no) in `paper/ad-regular-zbar-rigidity`. No statement, proof or number changed. `main.tex` md5 `a244a1cdea9d5fec1ae561498129b1a2`, `main.pdf` md5 `f45990503abc37b838dfe3d72d698dbc`.

**2026-12-30, 00:12 PT, version 2.2 corrected:** `main.tex` md5 `4024fff64c797515d781f7be4aa9958f`, `main.pdf` md5 `7299f1c90ee00ad8cb91292d5ddfb166`, 33 pages. One sentence of Section 1 is corrected: boundedness of T_μ(1) off the support implies boundedness of T_μ on L²(μ), but is not equivalent to it for a fixed measure, as the source says. No proof uses this sentence. The overfull line of 3.09pt in Section 9.3 is gone (one place where the line may break); two spacing commands on page 1 keep the paper at 33 pages. Build: no errors, no warnings, no overfull boxes. Exact texts: `REVISIONS.md`. The corrected sentence was proposed by the merger of `paper/ad-regular-zbar-rigidity`; it was not read by the auditors of this paper.

**2026-12-30, 00:15 PT, version 2.2, abstract:** `main.tex` md5 `be03be4f18999d5e3b3457bab1be23bd`, `main.pdf` md5 `de11b7db6203f7fd4a2724e7d32b969c`, 33 pages. The last two sentences of the abstract said that the question of Jaye and Nazarov remains open for AD-regular sets without a self-similar structure; they say now that this paper does not decide it and that it has been answered since. Build: no errors, no warnings, no overfull boxes. Exact texts: `REVISIONS.md`. The new sentences were not read by the auditors of this paper.
