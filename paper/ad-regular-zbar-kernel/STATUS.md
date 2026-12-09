# STATUS — paper/ad-regular-zbar-kernel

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
  acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." There are no affiliations, addresses or e-mail
  addresses. A grep of `main.tex` for company and product names, e-mail patterns, URLs, `\address`, `\email` and `\thanks` finds
  only the acknowledgment line.

## Files and checksums (revision 1)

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

## Numbering map (paper ↔ verification passes)

| paper | constructor B (v3) | blind B2 / blind B (level 1) | hostile B |
|---|---|---|---|
| Theorem A (finite G; witness; T*1 = ∞ a.e.) | Theorem B | L1–L6, Theorem B (§§2–8) | valid |
| Theorem A (any G) | Theorem B∞ | M1–M3 (§§9–11) | valid |
| Theorem B | Corollaries B′, 6.4 | Corollary B′ (§8, repaired), M4 (§12) | valid |
| Proposition C | Proposition 5.1 | level 1: S1 | valid |
| Proposition D | Huovinen discussion | level 1: S5 (SSC subsets only) and Prop. 6.2 (k_{−1} on rotation-free SSC sets) | §3 (flatness; frozen H_m) |
| Lemma 3.1, Remark 3.2 | CM criterion with rotations | L1, L1′ (vector form) | valid (scalar K) |
| §§4–7 lemmas | cones, rigidity, Livšic | L2–L6, Lemma R, M1–M4 | valid |

## Item table (verification source)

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

## Remaining uncertainties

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

## Sources read (md5)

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
