Curated by Paata Ivanisvili

# STATUS — paper/projection-body-entropy

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Entropy of random simplices and fixed points of the projection body operator near a cube". Version 1.0, final text of 29 December 2026, 19:24 PT. Problem N108; target `targets/projection-fixed-points-3`; source: Fish–Nazarov–Ryabogin–Zvavitch, Adv. Math. 226 (2011), Section 1.

| | |
|---|---|
| Pages | 27 (audited draft: 26), 24 references, `amsart`, one figure (TikZ) |
| `main.tex` | md5 `ce5e127c8e400831cfe2e23a37eb5756` (audited draft: `3e20cc2df676b3abc77405e4e7c9915b`) |
| `main.pdf` | md5 `1f1deae73bd443709129fe6c15660e4e` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `6c212c2a02f604c2a0b46e759f79f669`: ACCEPT WITH FIXES (0 fatal; 1 false sentence in a proof, marked "major in form"; 6 minor, 3 cosmetic); programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `ba46b065f82ac16826c12a2d73ca45c2`: ACCEPT WITH FIXES (0 fatal, 1 major, 4 minor, 6 cosmetic); programs in `code_audit2/` |
| Changes | `code_audit1/merged_fixes.diff` (audited draft against the final text) |

Both auditors derived every proof again, independently of each other, and found no error in a theorem or lemma. The parts that only the integrator had read (Proposition 4.3 with the weaker (A3), Section 7.3 with Lemma 7.4) are correct by both reports. Merged by paper auditor 1. No number of a theorem, lemma, remark or equation changed (99 labels compared; new are Section 10.7 and Remark 10.5). Every changed place was read again in the compiled PDF.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes; auxiliary files removed.

## Points on which the two reports differ, and what the merger found

1. **Is S(ΠK) ≤ S(K) false for general K? Audit 2 is right.** Audit 1 had accepted the text "we do not know whether it holds in general" and added a test of its own with 1600 bodies of revolution and no violation. Audit 2 (issue 1, major) proves that the inequality is false for general K, in every dimension d ≥ 3 and arbitrarily close to every body that is not a solution. The merger derived this proof again step by step and tested it with a new program, with another bump and another method (`code_audit1/check_false_inequality.py`): S(K) − S(ΠK) changes its sign between ε = 10⁻⁸ and 10⁻⁹, with the slope −0.01455 per unit of log(1/ε), and 2(q − m) = −0.01455. The programs of audit 2 were run again, for polar bumps and for zonoids: same numbers as in the report. The 1600 bodies of audit 1 have no bumps narrower than about 0.08; so there is no contradiction, and that test says nothing against the proof. For solutions the inequality stays open. No theorem and no proof of the draft is affected.
2. **The sentence on Saroglou's Theorem 1.2 in the proof of Corollary 1.4(b). Audit 1 is right.** Audit 2 lists this proof as valid. The draft said that h_{Π²K}(u) = 8|K|h_K(u) can hold for some u only if K is a prism. This is false: for a sum of four segments in general position equality holds for 23 % of random directions (`code_audit1/check_disagreements.py`). The theorem in the source is worded with the maximum over u, but its proof treats only equality for all u. For a solution this is enough; the corollary is not affected.
3. **Remark 3.2. Both are right about what they checked.** Audit 2 (valid) checked the caps |ξ_k| ≤ ε; audit 1 (to be fixed) considered round caps. The limit of 𝓘(N) is 0 for the first and log π − 1 = 0.1447 for the second (exact computation, and numerically). The text now names the caps. For the same reason the words "Both are small" in Section 1.3 were wrong; only audit 1 lists this.
4. *Different texts for the same place.* Paragraph after Lemma 2.2: text of audit 2, more precise. Corollary 1.4(c) and the sentence after it: text of audit 2, with the remark of audit 1 on d = 3. Line on S after (1.10): text of audit 2. Abstract: both reports propose longer texts; the content of both is there, in a shorter form (1917 characters; the draft had 1968, and arXiv allows 1920).

## Fixes and where they are

| Item | Place | What was done |
|---|---|---|
| Audit 2 issue 1 (major) | abstract; Section 1.2, after Theorem 1.5; Section 10.6, first lines; **new Remark 10.5 in the new Section 10.7**; Section 11(2) | the inequality is open for solutions and false for general K, with proof. Audit 2 proposed to put the remark into Section 10.1; there it would have changed the numbers of Propositions 10.1–10.4 |
| Audit 1 issue 1 (major in form) | proof of Corollary 1.4(b) | the two bodies are equal only if K is a prism |
| Audit 1 issue 2 = audit 2 issue 3 | abstract; Corollary 1.4(c) and after it; Section 9, first lines | the theorem on direct sums (DS) is a hypothesis for d ≥ 4 |
| Audit 1 issue 3 = audit 2 issue 4 | abstract; after (1.10) | S is the relative entropy of the cone measures minus log(\|K\|\|K°\|) |
| Audit 1 issue 4 | Section 1.3, first paragraph | the loss is small; the gain need not be |
| Audit 1 issue 5 | Remark 3.2 | images of the caps \|ξ_k\| ≤ ε |
| Audit 1 issue 6 = audit 2 issue 2 | after Lemma 2.2 | which densities are bounded, and which one is not |
| Audit 1 issue 8 | Figure 1 | the lines a and b meet on the side marked "to Z" |
| Audit 1 issue 9, part of audit 2 issue 1 | Section 11(2) | "zonoids of revolution"; no very narrow bumps |
| Audit 1 issue 10 | Section 7 | the two limit measures are called N̄ and N̄′ |
| Audit 2 issues 5, 6, 7, 8 (cosmetic) | before (1.7); Section 1.4; (Ab2) | box with edges parallel to the axes; "unrefereed preprint"; "generating measure"; "Corollary 2 and the sentence after it" |
| Audit 1 issue 7; audit 2 issues 9, 10, 11 | sheet N108 | see `CHANGES.md` of the merge |
| Audit 2 issues 12, 13 | `targets/projection-fixed-points-3/AUDIT.md`, `INTEGRATION.md`; this file | wording; md5 sum of `audit_hostile_A.md` |

**Optional items that were applied:** Section 1.4, Problem 4.4 of [Gar06] and one sentence on Bourgain–Lindenstrauss and Weil (audit 1, no. 5; audit 2, no. 5); (F) in Section 2.2, "orthogonal maps, which act transitively" in place of "rotations", because the rotations have two orbits for n = 2 (audit 1, no. 3; needed for a complete proof in that case).
**Small additions of the merger:** Remark 10.5: why K₀ can be close to the ball ([SZ17, Theorem 1.1]), Minkowski's theorem for K_w, |det| ≤ 2ε for two vertices near ±x₁, headings; Section 1.4: "Problem 12.9 of [Lut93]", since another book is now quoted just before.
**Optional items that were not applied:** audit 1, nos. 1, 2, 6, 7; audit 2, nos. 2, 3, 4, 6 and Ortega-Moreno–Schuster in no. 5 (not needed for the paper); audit 2, no. 1 (the functional R in every dimension). The last item is correct (the merger derived it too) and useful: "R(f) ≥ 0 for all f, with equality only for f = c|Ax|^(−d−1)" would be sufficient in every dimension, and the example of Remark 10.5 does not refute it. It is new material, so it was left for a later version.

---

## Record of the draft (29 December 2026, 17:45 PT; `main.tex` md5 `3e20cc2df676b3abc77405e4e7c9915b`), shortened

| Source, folder `targets/projection-fixed-points-3/` | md5 |
|---|---|
| `constructor_A.md` | `9135b1ba8c18a678fe2944ab786b908e` |
| `audit_hostile_A.md` (all claims VALID) | `2719f6199c62b9d3c01ed66deeaef294` (the draft gave another sum, of a file that is not in the repository) |
| `blind_reconstruction_A.md` (level 1, all claims PROVED) | `67a06eb7d6a60683d8bf6424c56dddf8` |
| `constructor_A2.md` (not checked) | not used |

`code/test_monotone_revolution.py`, md5 `d17d14fc563db9eb6af5ad3a0aebe366`: evidence only, written by the integrator; 1499 zonoids of revolution, 3 ≤ d ≤ 8, no violation of S(ΠK) ≤ S(K). They have no very narrow bumps, and the inequality is false for general K (Remark 10.5).

### What is new

- **Theorem 1.1.** Solutions of Π²K = cK whose surface area measure has a positive continuous density have at least a fixed Banach–Mazur distance from the cube (every d ≥ 3) and, for d = 3, from every prism. No input from preprints.
- **Theorem 1.2.** Exact identity for the entropies of a facet and of a vertex of a random simplex; for solutions the two sides change their sign if K is replaced by ΠK. **Theorem 1.3.** Near the cube the entropy of the facet is the larger one.
- **Corollary 1.4 (conditional).** Compactness of the set of unknown solutions. (a), (b) assume Theorem 1 of O. Abas, DOI 10.5281/zenodo.25693580; (c) for d ≥ 4 also Corollary 2 of DOI 10.5281/zenodo.25693637 and the theorem on direct sums of the sheet N108 (E1 of `targets/projection-fixed-points-petty`).
- **Theorem 1.5.** Reduction of the global question to S(ΠK) ≤ S(K) for solutions (open); (b) is conditional on Abas; second variation at the ball. **Remark 10.5.** For general K the inequality is false (paper audit 2).
- **Section 10.** For d = 3: form with two random triangles, three necessary conditions, a short proof of a known local theorem, an inequality for separated bumps.

The choice of the proofs from the constructor and from the blind reconstruction is recorded in `targets/projection-fixed-points-3/AUDIT.md`.

### Literature

Opened by the integrator and by both paper auditors: both preprints of Abas; Saroglou–Zvavitch arXiv:1511.03381; Ivaki arXiv:1610.03796, 1610.07331; Saroglou arXiv:1409.4347; Paouris–Werner arXiv:0909.4361; Milman–Shabelman–Yehudayoff arXiv:2408.08171, Section 9.2; Fish–Nazarov–Ryabogin–Zvavitch arXiv:1003.4056; Böröczky–Lutwak–Yang–Zhang (journal version). Not opened: Weil 1971, Schneider 1987, Lutwak's survey, the books of Schneider, Gardner, Cover–Thomas and Schneider–Weil; their statements are quoted from papers that were opened. The text of Vázquez is not public any more. Lutwak 1996: bibliographic data only.
