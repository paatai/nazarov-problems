Curated by Paata Ivanisvili

**30 December 2026, 14:17 PT: the legend of the marks; the paper stays FINAL.** Section 1.4 said that the statements marked ‡ "await audit". Both paper audits checked all statements with this mark (audit 1, verdict and the part on Section 5; audit 2, O9, which asks for this update), and since then no new one was added. No theorem, proof or number changed. `main.tex` md5 `c3aeb17cf14ff993e879f0be10af62cb` (before: `d0bd75b5dfd7f42faec82e6e062d023d`), `main.pdf` md5 `fa28013cefda9ec9b007ad6d3b2e9e0c` (changes with every build), 16 pages as before.

**Note of 29 December 2026, 21:09 PT: real-analytic functions; the paper stays FINAL.** Section 9: Lemma V is proved for all odd functions that extend holomorphically to a certain fixed, large complex neighbourhood of the sphere, in every dimension d ≥ 3, and no counterexample to the question has a support function close to 1 there: `paper/constant-maximal-sections-analytic`, Theorems 1.3 and 1.4 (final, passed two independent paper audits; problem N110, `targets/constant-maximal-sections-2/AUDIT.md`: hostile audit and blind reconstruction passed). For smooth functions Lemma V is open. New reference [RAP]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `d0bd75b5dfd7f42faec82e6e062d023d`, `main.pdf` md5 `03a4d7875794108e38003b5bf47af64b`, 16 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `59c7624ca6501180a93a2e3e1436eb5f`, `main.pdf` md5 `33e2a84f0684a268cc73b5dcd97b8498`.

**22 December 2026, 19:39 PT: a missing credit and two notes.** Section 1.2: for ℝ³ the case of equal constants is already in T. Bonnesen, Math. Ann. 95 (1926), p. 271, with a theorem of Blaschke; before, the paper credited this case only through Ryabogin, Yaskin and Zvavitch (2013) to Nazarov. The credit was asked for in the log entries of N109 (05:00 PT) and N110 (09:19 PT) and has been on the sheet N110 since then. Two dated notes give results from the sheet N110: (A1), (A2) in the paragraph "Related rigidity", and (A4) at the beginning of the section on Lemma V. Lemma V and Bonnesen’s question stay open. New references [Bon26], [N110]. The acknowledgment has the present standard sentence. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `59c7624ca6501180a93a2e3e1436eb5f`, `main.pdf` md5 `33e2a84f0684a268cc73b5dcd97b8498`, 16 pages. The text before (commit 807d3bcb): `main.tex` md5 `bbd9a1f00c70bd89150ef835094033e5`, `main.pdf` md5 `dbae3d5f0596f95ae12370e8c10933c2`. Other md5 sums and page numbers in this file are older.

# STATUS — paper/bonnesen-sections

Status: **FINAL (version 1; 2026-12-09 06:43 PT). Version 1, revision 1 passed both paper audits: audit 1 (`AUDIT_paper_1.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2.md`) PASS WITH FIXES → confirmation PASS. `main.tex` md5 bbd9a1f00c70bd89150ef835094033e5, `main.pdf` md5 dbae3d5f0596f95ae12370e8c10933c2, 16 pp. History: Version 1: draft (awaiting two paper audits)** (2026-12-09, 14:05 UTC; `main.tex` md5 99a7062e2ac64be606a33fa93c197ea4,
`main.pdf` md5 7f370bce848bf6063a9a025bd7f944b6, **15 pp.**). Not committed: the writer ran no git commands that write.

- Title: *Constant maximal sections and constant projections: mirror symmetry and perturbations of the ball*
- Problem: N110, Bonnesen's question: is a convex body in R^d, d ≥ 3, whose maximal section function M_K and projection function
  P_K are both constant necessarily a ball? ([NRZ13, §1], [ANRY23, §7, Problem 1].) The question is **not** answered. The paper
  proves Theorem 3.1 (pointwise M_K ≡ P_K forces a ball; known in substance), Theorems A–D and Corollary E, and isolates Lemma V as
  the open problem. The numerics (no approximate solution up to degree 19) are presented as evidence only.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The
  acknowledgment is exactly the prescribed acknowledgment sentence. There are no affiliations, addresses or e-mail
  addresses. A grep of `main.tex` and `code/` for company and product names, e-mail patterns, URLs, `\address`, `\email`,
  `\curraddr` and `\thanks` finds only the acknowledgment line.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `99a7062e2ac64be606a33fa93c197ea4` | amsart, 734 lines |
| `main.pdf` | `7f370bce848bf6063a9a025bd7f944b6` | **15 pages** |
| `STATUS.md` | | this file |
| `code/` | see "Code" below | 11 Python scripts, 2 shell scripts, 14 output files; text only, about 80 KB in total |

- Build: pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), three passes in `/tmp/bonnesen-build`. No LaTeX warnings, no
  undefined references or citations, **no overfull boxes** (so none above 5pt). One underfull `\hbox` (badness 1014) in the
  computations list of §10, cosmetic.
- PDF metadata: Title "Constant maximal sections and constant projections: mirror symmetry and perturbations of the ball", Author
  "Curated by Paata Ivanisvili"; Creator, Producer, Subject and Keywords empty.
- No PDF, download or build product is in `code/`. The one third-party source used (`data/src/P073/NRZMBall2.tex`) was read in place.

## Contents (paper numbering)

- §1: Question 1.1; known facts (§1.2); Theorems A–D, Corollary E, Lemma V (§1.3); credits, novelty and verification (§1.4).
- §2: Lemma 2.1 (planar area formula); norms, the operators R, Q, 𝒞, Funk–Hecke (2.3); Lemma 2.4 (properties of V_f and B);
  Lemma 2.5 (linear algebra on great spheres).
- §3: Theorem 3.1 (pointwise M_K ≡ P_K ⟹ ball, d ≥ 3, no regularity); Remark 3.2 (route through CK ⊆ ΠK); Remark 3.3 (d = 2).
- §4: Lemmas 4.1–4.2; proof of Theorem A; Remark 4.3 (S_{2n}, d ≥ 4, NRZ bodies of revolution); Proposition 4.4 (non-ball
  constant-brightness bodies of revolution).
- §5: Lemma 5.1 (convexity), Lemma 5.2 (exact projection formula), Lemma 5.3 (sections), proof of (1.2) = Theorem B(a),
  Corollary 5.4, Theorem 5.5 (second-order system = Theorem B(b)), Lemma 5.6 (V ≡ 0), Corollary 5.7 (reflection);
  §5.5: Lemma 5.8 (C² bounds for the radial function), Corollary 5.9 (central sections).
- §6: Lemmas 6.1–6.5, proof of Theorem C (with β_L), Remark 6.6.
- §7: proof of Theorem D, Remark 7.1 (κ_L).
- §8: proof of Corollary E; Remark 8.1 (conditional on Lemma V for C³ functions), Remark 8.2 (individual bodies), Remark 8.3
  (existence direction, heuristic).
- §9: Proposition 9.1 (tensor Funk identity (9.2) and equation (9.3) = (E)), Proposition 9.4 (mean of V_φ), §9.2 heuristics,
  §9.3 numerics (Table 1), Remark 9.5 (conditional local theorems; not proved), Remark 9.6 (higher dimensions).
- §10: computations (each script, its source pass, and the numbers quoted).

## Numbering map (paper ↔ verification passes)

| paper | constructor A | blind reconstruction A | hostile audit A |
|---|---|---|---|
| Theorem 3.1 | Theorem 1 (§2) | R1 | §1: VALID; novelty corrected (S1) |
| Lemma 2.5 | Theorem 1, Step 5 | Lemma L (§0) | §1, Steps 4–5 |
| Theorem A(a),(b); Lemmas 4.1–4.2 | Theorem 2, Corollary 2.1 | R2 | §2: VALID |
| Theorem A(c) | Corollary 2.2 | R2 and `check_R2_groups.py` | §2: VALID |
| Proposition 4.4 | Proposition 2.3 | — | §3: VALID |
| Lemma 5.2 | Lemma 4.1 | 3.2 | §4 |
| Lemma 5.3 | (Lemma 4.3 is a different, polar-coordinate argument) | 3.3 | §4, m1 (for the constructor's version) |
| (1.2) = Theorem B(a) | Proposition 4.4 | 3.4 | §4: VALID WITH FIXES (m1) |
| Theorem 5.5 = Theorem B(b) | Theorem 4.5 | 3.6 | §4 |
| Lemma 5.6 | Lemma 4.6 | 3.5 | §4 |
| Corollary 5.7 | Corollary 4.7 | — | §4 |
| Lemma 5.8, Corollary 5.9 | Lemmas 4.2–4.3 (bounds asserted there) | — | m1 (outline of the bounds) |
| Lemmas 6.1–6.5, Theorem C | §5, (B1)–(B5), Theorem 5.1 | R4 (4.1–4.3, F8) | §5: VALID |
| Remark 6.6(1) | — | R4, consistency check | — |
| Theorem D, Remark 7.1 | Theorem 6.1 | R5 | §6: VALID (m3) |
| Corollary E | §8.1 | R6 | §7: VALID WITH FIXES (m2) |
| Remark 8.1 | §8.1, Theorem 7.2(a) | — | m2(a) |
| Remarks 8.2, 8.3 | §8; §7(iii) | — | — |
| Proposition 9.1, (9.3) | Lemma 7.1; §7(i) (E) | — | §7: VALID |
| Proposition 9.4 | §7(ii) | — | §7: VALID |
| §9.2 | §7(iv) | — | m4 |
| §9.3, Table 1 | numerical probe of Lemma V (§7) | — | m4 (wording) |
| Remark 9.5 | Theorem 7.2 (conditional) | — | not audited (labelled conditional) |

## Hostile audit fixes (all applied)

| fix | where in the paper |
|---|---|
| S1 (Theorem 1 is known in substance) | §1.2, the sentence before Theorem 3.1, Remark 3.2, §1.4; citations [Pet52, p. 60], [Mar89], [MM96], [GG99, §2] |
| m1 (C² bounds for the radial function) | Lemma 5.8 with a full proof (Gauss map is a C² diffeomorphism; bounds for its inverse through the 0-homogeneous extension; Taylor argument for (c)), and Corollary 5.9. Theorem B is proved without ρ_K (blind proof), so no other statement depends on these bounds. The nit O(t²) → O(t²/s²) concerns the constructor's polar-coordinate proof, which the paper does not use |
| m2(a) (Lemma V needed for C³ functions) | Remark 8.1, including the alternative "smooth into C^∞(S²)" |
| m2(b) (drop ‖f_{ε,e}‖ = O(ε^{2j})) | the proof of Corollary E uses only f̃_ε = ε^N φ_N + O(ε^{N+1}) (in C³; only the C² norm enters) and (1.2); the even part is handled at order N by the P-equation |
| m2(c) (non-existence form) | Corollary E and the abstract |
| m2(d) (tag) | not applicable; the paper has no tags |
| m3 (B(f_o, f_e) ≡ 0) | Lemma 2.4(c); used in Theorem 5.5 and Theorem D |
| m4 ("numerically and heuristically expected to fail") | §9.2, verbatim |
| m5 (Theorem A as an observation) | §1.3 ("elementary ... possibly folklore") and §1.4 |

Blind reconstruction adopted where simpler, as requested: Theorem B with only ‖f‖_{C²} ≤ ε and an absolute constant in O(ε³)
(Lemma 5.3, proof of (1.2)); Theorems C, D and Corollary E follow R4–R6. §1.4 of the paper states which proof is followed.

## Item table (verification source)

Key: "both" = confirmed by the hostile audit A and by the blind reconstruction A; "hostile-only" (marked † in the paper);
"blind-only"; "new in the paper" (statements marked ‡) = written by the writer and checked by neither pass.

| paper item | source | proof followed in the paper |
|---|---|---|
| Theorem 3.1 | **both**; novelty: KNOWN in substance (hostile S1) | constructor, Steps 1–6; Step 5 via Lemma 2.5 |
| Lemma 2.5 | **both** | constructor/blind (same argument) |
| Remark 3.2 (CK ⊆ ΠK route) | **hostile-only** (S1 text) | — |
| Remark 3.3 (d = 2, constant width) | **new in the paper** (one line) | — |
| Theorem A(a),(b), Lemmas 4.1–4.2 | **both** | constructor |
| Theorem A(c) (chiral or S_{4m}) | **both** | classification of mixed groups as in blind R2, citing [GB85] |
| Remark 4.3 | S_{2n} facts: **both** (blind R2; hostile `misc_checks.py`). The d ≥ 4 sentence and the sentence on the NRZ bodies: **new in the paper** | — |
| Proposition 4.4 † | **hostile-only** | constructor (Proposition 2.3) |
| Lemma 2.4(a),(b) | **both** | — |
| Lemma 2.4(c), B(f_o, f_e) ≡ 0 | **hostile-only** (m3) | — |
| Lemma 2.4(d), explicit bound 2π‖f−g‖_{C¹}‖f+g‖_{C¹} | continuity used by blind R5–R6; the explicit constant is **new in the paper** | writer |
| Lemmas 2.1, 5.1, 5.2 | **both** (standard) | blind |
| Lemma 5.3 (sections, ‖f‖_{C²} only) | **blind-only** | blind 3.3; explicit constants c₀, C₁, C₂ and the localization of α* written out by the writer |
| (1.2) = Theorem B(a) | **both** | blind 3.4; the three ranges of t and C₀ = 216 C₂ written out by the writer |
| Corollary 5.4 ‡ (|t* − m_f| ≤ Cε^{3/2}, formula for M_K) | **new in the paper**; numerically consistent with `defect_check.py` and `check_R3_defect.py` (t* ≈ m_f(u)) | writer |
| Theorem 5.5 = Theorem B(b) | **both** | blind 3.6 |
| Lemma 5.6 | **both** | blind 3.5 (= constructor 4.6) |
| Corollary 5.7 † | **hostile-only** | constructor |
| Lemma 5.8 ‡ (radial function in C²) | **new in the paper** (full proof of the hostile's m1 outline) | writer, after m1 |
| Corollary 5.9 ‡ | **new in the paper** | writer |
| Lemmas 6.1–6.5, Theorem C | **both** | blind R4 (null-cone criterion) |
| Remark 6.6(1) (Clebsch–Gordan) | **blind-only** | — |
| Remark 6.6(2) ‡ (even L) | **new in the paper** | writer |
| Theorem D | **both** | blind R5, with m3 |
| Remark 7.1 (κ_L > 0; κ₃ ≈ 2.83) | κ_L > 0: **hostile-only** (§6 (5)); κ₃ numerical (`indep_topdegree.py`) | — |
| Corollary E | **both** | blind R6 (explicit normalization); statement per m2(c) |
| Remark 8.1 | **hostile-only** (m2(a)); no proof claimed | — |
| Remarks 8.2, 8.3 | constructor §8 and §7(iii); heuristic, not audited | — |
| Proposition 9.1, (9.3) † | **hostile-only** (statements) | **new proof in the paper**: divergence theorem on the two hemispheres instead of the constructor's distributional argument |
| Proposition 9.4 † | **hostile-only** (formula). The derivation through the O(3)-invariant measure on orthonormal pairs, "positive for k ≥ 2" and "≥ 15/2 for odd k ≥ 3" are **new in the paper** | writer |
| §9.2 heuristics | constructor §7(iv), wording per m4 | heuristic |
| §9.3, Table 1 | constructor numerics; s = 2, L ≤ 11 reproduced by the writer | evidence only |
| Remark 9.5 | constructor Theorem 7.2, stated as an expected implication only | not proved |
| Remark 9.6 | **new in the paper** (scope statement) | — |

## Code

Sources: constructor `code_A/` (`defect_check`, `topdegree_check`, `vformula_check`, `multipliers`, `lemmaV_search`, the two run
scripts, the four results files); hostile `code_hostile_A/` (`indep_defect`, `indep_topdegree`, `misc_checks`); blind `code_blind_A/`
(`check_R2_groups`, `check_R3_defect`, `check_R4_topdegree`). Copies are byte-identical to the sources. `multipliers.txt` was
produced by the writer (the constructor stored none); it equals the hostile's `rerun_multipliers.out` (hostile's copy) apart from its timing lines.

Stored outputs are named `.txt` in the repository (renamed from `.out`, which `.gitignore` excludes outside `targets/`; contents unchanged). Reproducibility (writer, in `/tmp/bonnesen-rerun`): `python3 X.py > X.txt` for the ten scripts with stored outputs gives files
identical byte for byte to the stored ones (a few minutes in total). Lemma V search: `python3 lemmaV_search.py L 2 6` for
L = 3, 5, 7, 9, 11 gives RESULT lines identical to `lemmaV_results_s2.txt`. The larger runs (L up to 19; `run_lemmaV.sh`,
`run_lemmaV_s2.sh`) were not rerun.

| file | md5 |
|---|---|
| `check_R2_groups.py` / `.txt` | `00fd39a721dce210c9cbbd761cadacfb` / `7a0cfa9491dc64661c4e4c6270064231` |
| `check_R3_defect.py` / `.txt` | `e7d5f6fdebe8a97f947f108d890f9293` / `e34fa2ba61059a6e5e113ca701c2ef67` |
| `check_R4_topdegree.py` / `.txt` | `d44fe3d2e85c670cb208d5a19af97226` / `b6cc0509b72f1de20d507fb35f0cba26` |
| `defect_check.py` / `.txt` | `ea3841071c3d618897f88435ef5b18d1` / `6a568662c6ce16a16be8cf4bdc022e60` |
| `indep_defect.py` / `.txt` | `9fbe26214991816dd6072e7bff291573` / `19b7231661fae2ce973d9de439115671` |
| `indep_topdegree.py` / `.txt` | `f32006574a962bd7f4d05f8d300d96d2` / `939af8fe49225e00817346b0fcab6b84` |
| `misc_checks.py` / `.txt` | `f5d8457ade897adb2d880445b7486072` / `5b24a5b7dba3477f35124e62b0b508c3` |
| `multipliers.py` / `.txt` | `ecc26eb21fe03a16ab4dcee6653a0a38` / `7144c9a18368717a8c32e67356cba586` |
| `topdegree_check.py` / `.txt` | `66f36bed8afab70a964ede1c1f1782df` / `89f3611624e77ba54b2e482dbe43e704` |
| `vformula_check.py` / `.txt` | `987a0bafb601ca5efd3e17fa42397ae6` / `dadcde355fe1ab6fc2ad808f1c1e057d` |
| `lemmaV_search.py` | `72ff09932506011412968c1ff3a313d7` |
| `run_lemmaV.sh`, `run_lemmaV_s2.sh` | `7953613e264a3a58cf5a827e012c1082`, `54b888fcc742aeac412173bb26c235f7` |
| `lemmaV_results_s0.txt`, `_s1.txt`, `_s1_large.txt`, `_s2.txt` | `9070302e89b83a2484256ef8205fcebf`, `d8282e77b9dcc0a944361a829821ac9d`, `c56027aa7c9649d9394118c1e0942a0e`, `15699ba82d61447086bcbb21187432ca` |

## Flagged items (for the paper auditors)

1. **New material (‡), checked by neither pass**, and not used in the proofs of Theorems A–D or Corollary E: Corollary 5.4,
   Lemma 5.8, Corollary 5.9, Remark 6.6(2). Also new: the proofs (not the statements) of Propositions 9.1 and 9.4, the bounds
   "positive for k ≥ 2" and "≥ 15/2 for odd k ≥ 3" in Proposition 9.4, and the explicit constants in Lemma 2.4(d), Lemma 5.3 and
   the proof of (1.2).
2. **§5.5 is optional.** Lemma 5.8 is there because the hostile audit asked for the C² bounds on the radial function. Theorem B
   is proved without the radial function (blind proof), so §5.5 could be dropped or kept as a cross-check.
3. **Book locators not checked against the books**: [Gar06, Thm 3.3.6] (Aleksandrov's projection theorem), [Gar06, Cor 7.2.7]
   (Funk's section theorem), [Sch14, Thm 1.7.1, Cor 1.7.3, Thm 7.1.1, Thms 8.2.2 and 8.1.1], [Gro96, §3.4], [ABR01, Ch. 5],
   [BF87, §68]; [GB85] is cited without a locator. Not seen: Petty's thesis (p. 60 as given by the hostile audit and Makai–Martini),
   Martini 1989 (the characterization CK = ΠK iff ellipsoid is taken from Gardner–Giannopoulos §2, as in the hostile audit),
   Blaschke 1916. The ANRY23 locator "pp. 21–22 of the authors' preprint" and Gar26 ("Version 3.0, September 14, 2026") are as
   in `problem.tex`.
4. **Bibliographic data checked online** (journal metadata): NRZ13, NRZ14, ANRY23, RYZ12 (year corrected to 2012), MM96, Mar89,
   How06, Kle69, GG99 (pages corrected to 593–614). Book data (editions, series numbers, years) not checked.
5. **Novelty wording** follows the audit verdict: Theorem 3.1 known in substance; Theorem A new as far as we can tell but plausibly
   folklore; (1.2), the system, Theorems C, D and Corollary E new as far as we can tell; Proposition 9.1 new as far as we can tell
   in this application. The auditors should confirm the §1.4 wording.
6. **Numerics** are evidence only: Table 1 lists local minima (upper bounds); κ₃ ≈ 2.83 is a numerical minimum over 40 starts.
   Remark 8.3 and §9.2 are heuristic and labelled so; Remark 9.5 states implications without proof.

## Sources read (md5)

- `targets/ROLES.md` 29591905c29f7e8ce274ec770f358e29
- `targets/bonnesen-constant-sections/AUDIT.md` a97f82e9ee3a720f14050135d06ca074 ("Coordinator's verdict")
- `targets/bonnesen-constant-sections/NOTE.md` acfdd7b0d7a13bf7dfd31cfb3cc2b6d7
- `targets/bonnesen-constant-sections/constructor_A.md` 682f2a930cb15c231b5ce922ca5a6338
- `targets/bonnesen-constant-sections/audit_hostile_A.md` 2adbc57c3c9d6790101a1ab89811f841
- `targets/bonnesen-constant-sections/blind_reconstruction_A.md` ab3a86d477089a5db4eeb0dddad9e3cb
- `targets/bonnesen-constant-sections/blind_statements_A.md` dec7c67efcb419dc76136bd6ce916e5c
- `problems/N110-constant-maximal-sections-together-with-constant/problem.tex` f61a3b62a0acce0bfa17bc142c1b7dd7
- `data/src/P073/NRZMBall2.tex` 48728fdef05d1ca27646bfd8e3790515 (NRZ13, Theorem 1)
- house style: `paper/ad-regular-zbar-kernel/main.tex` 7b87984ead8abd55cd5768cb7e6e0ca5

No git commands that write were run. Files were written only in this folder (`main.tex`, `main.pdf`, `STATUS.md`, `code/`) and
in `/tmp`.
