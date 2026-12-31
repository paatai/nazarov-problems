Curated by Paata Ivanisvili

# STATUS — paper/leja-planar-sets

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 16:25 PT: later results; the paper stays FINAL.** Dated note added: polynomial growth is false for connected sets in general, also for the Leja sequences themselves (tau = 1): a continuum and all Leja sequences with one suitable first point (N162, theorem on connected sets on the sheet; `targets/leja-general-3/constructor_B10_v2.md`). This replaces the sentence on tau = 1 in the note of 14:38 PT below. No theorem and no proof changed. Place: Section 1.5, question (a). `main.tex` md5 1bab298dcde5abd14ff158b724336d91 (before: 8fe79af21d38fb6eb180eb04f1704a68).

**30 December 2026, 14:38 PT: later results; the paper stays FINAL and is not changed.** Not in a paper: `targets/leja-general-3/constructor_B8_v2.md` and `constructor_B9_v2.md` (sheet N162, "The best known upper bound" and "Connected sets"). (1) For all uniformly perfect sets Lambda_n <= exp(C log^2 n (1+loglog n)^7), n >= 3. It replaces exp(C log^3 n loglog n) in the note after Corollary 5. (2) For tau <= e^{-6} polynomial growth is false for tau-quasi Leja sequences of some continuum; for the Leja sequences (tau = 1) of connected sets the question is open.

**30 December 2026, 11:36 PT: a better upper bound; the paper stays FINAL.** Note added that the bound for all uniformly perfect sets is now exp(C log^3 n loglog n) (N162, theorem on the upper bound on the sheet; paper `leja-all-compact-sets`, draft at that time, final since 13:19 PT). No theorem or proof changed. Place: after Corollary 5. `main.tex` md5 8fe79af21d38fb6eb180eb04f1704a68 (before: b179713ddf4cba469234d71fd861f57e).

**30 December 2026, 10:09 PT: the general question is answered; the paper stays FINAL.** Note added that polynomial growth is false for some uniformly perfect sets in the plane (N162, Main Theorem of the sheet; paper leja-superpolynomial-uniformly-perfect). No theorem or proof changed. Places: Section 1.3 (lower bounds) and Section 1.5, question (a): the answer is no in general, yes for all finite unions of line segments, open for connected sets. The new sentences were not read by the paper auditors. `main.tex` md5 b179713ddf4cba469234d71fd861f57e (before: 1f279f2b1aa3ce13a0a3aac8ff35bf45), `main.pdf` 23 pages.

*Lebesgue constants of Leja points in the plane: sets with corners and uniformly perfect sets*. Version 1.0, 29 December 2026, 20:13 PT. Problem N162 (after V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607, Section 2); the problem stayed PARTIAL with this paper (solved since 30 December 2026, see the note above). Target: `targets/leja-general-2`. Sheet N162, results (a) and (b).

| | |
|---|---|
| Pages | 23 (audited draft: 23), 16 references (draft: 14), `amsart` |
| `main.tex` | md5 `b179713ddf4cba469234d71fd861f57e` (before the notes of 30 December 2026: `1f279f2b1aa3ce13a0a3aac8ff35bf45`; audited draft: `34faaf8dda9f57f854094d9a16e6ccd1`) |
| `main.pdf` | md5 `a8cddd2a85c75b83344b5a0ac25de5c2` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `92a65b11af3d07a4242c97f5463300e1`: ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 5 cosmetic, 6 optional); its programs were not handed over |
| Audit 2 | `AUDIT_paper_2.md`, md5 `e1d0b0e5544ad273e6fb87b388e90978`: ACCEPT WITH FIXES (0 fatal, 0 major, 4 minor, 4 cosmetic, 4 optional); programs in `code_audit2/` |
| Changes | `code_audit2/merged_fixes.diff` (audited draft against the final text) |

Both auditors derived every proof again, independently of each other. Neither found an error in a theorem or in a constant. One statement had to be made precise: in Lemma 3.1(b) the choice of the normal at a corner was made only in the proof (audit 2 no. 1; audit 1 had counted the lemma as valid). No number of a theorem, lemma or equation changed (all 95 labels were compared). The numbers of the references from [7] on changed.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## Fixes of the two paper audits

| Item | Place | What was done |
|---|---|---|
| Audit 2 no. 1 (minor) | Lemma 3.1(b) | near a corner ν points away from the angle between the sides, ν·e_v < 0; this is now part of the statement. For an arc with a corner, (e) is false for the other normal. Lemma 3.1(e), Lemma 3.3 and the proofs did not change |
| Audit 1 no. 1 = audit 2 no. 2 (minor) | Section 1.3, General sets | the theorem of [PD] also assumes that the outer boundary is uniformly perfect, and q depends on both constants. First sentence: common text of both audits, with the ending of audit 2; second sentence: audit 1 |
| Audit 1 no. 4 = audit 2 no. 4 (minor) | Section 1.3, General sets; references | earlier results on the distribution of Leja points: text of audit 1, with the new references [Goe] and [Pr] |
| Audit 2 no. 3 (minor) | Section 1.4 | credit to Pouchol, Section 3.1, for the random choice between two reference points; in parentheses, so that the next sentence still refers to the two points |
| Audit 1 no. 2 (cosmetic) | proof of Lemma 8.3 | (8.5) is stated and proved for 0 ≤ m < N, because Section 8.5 uses it for m = N−1; "For m ∈ I let a_m" was added, since the range of a_m came from the replaced sentence |
| Audit 1 no. 3 = audit 2 no. 6 (cosmetic) | proof of Proposition 6.3 | the bound m g_K ≤ 1 is replaced by m g_K ≤ log Q; text of audit 1 |
| Audit 1 no. 5 (cosmetic) | Section 1.3, Polynomial growth | "regular K ⊂ ℝ" |
| Audit 2 no. 5 (cosmetic) | Section 5.1 | 12Δ/τ in place of 12Δ |
| Audit 2 no. 7 (cosmetic) | Section 1.4 | cost γ_m + 1/n in place of γ_m |
| Audit 1 no. 6 (cosmetic) | sheet N162, outline of the proof of (a) | which part of the measure absorbs the curvature |
| Audit 1 no. 7 = audit 2 no. 8 (sheet) | sheet N162, "Still open" and audit records | Proposition 6.3 was checked in the paper audits; paper final; text of audit 1 |
| Audit 1 optional 1 | Section 6.6, part (d) | the argument is written for the sets K_i together with the bounded components of their complements; the sets K_i themselves may separate the plane |
| Audit 1 optional 2, 3, 4 | proof of Proposition 6.2, Step 2; proof of Lemma 5.1; Section 2.2 | short reasons added (isolated points; ab ≤ ρ², ε ≤ 1, δ_1 ≤ ρ ≤ 1; S is connected) |
| Audit 1 optional 5 | after Theorem 3 | pointer to Remark 7.4 |
| Audit 1 optional 6 | Section 1.3 | "(see the references in [Ou])" for Calvi–Phung and Chkifa |
| Audit 2 optional 1 | abstract | the exception is a union of polygonal arcs and *boundaries* of convex polygons |

### Wording that differs from the reports
- [Goe]: "on quasiconformal curves and arcs" (audit 1: "curves"). The abstract of the paper says "a quasiconformal curve or arc"; the paper itself was not opened.
- [Pr] was opened for the merge (arXiv:1307.6076): Theorem 2.4 with (2.4), which the proof of Corollary 2.3 verifies for Leja points, gives the rate (log n/n)^{1/2}, because the nodes lie in K. Bibliographic data of [Goe] and [Pr]: Crossref.
- Audit 1 optional 2 is written with "would be" and "would have".
- Abstract: "a union of polygonal arcs and boundaries of convex polygons"; the order in audit 2 could be misread.

### Not applied (all optional, audit 2)
- Optional 2 ("problem sheet N162" in place of "unpublished notes" in Section 1.3): the sheet now contains only a short description of that proof; the proof is in `targets/leja-smooth-curves`.
- Optional 3 (images of Leja sequences of the disc under exterior conformal maps): these are in general not Leja sequences of the image curve; [PL] names them.
- Optional 4 (a remark on the size of the gain constant in Lemma 3.3): numerical evidence only.

Merged by paper auditor 2. Every changed place was read again in the compiled PDF, with the text before and after it.

---

## Record of the draft (29 December 2026, 19:12 PT; `main.tex` md5 `34faaf8dda9f57f854094d9a16e6ccd1`)

### Statements, proofs and checks

| Paper | Target | Proof in the paper | Who had read this proof before the paper audits |
|---|---|---|---|
| Theorem 1 | Theorems 1, 3, 6 | constructor's proof, written once for curved sides and F ⊂ Γ (Sections 4–6); the far references (Section 3) are constructed in a new way | hostile auditor: the constructor's version. Lemmas 3.3–3.5: only the integrator |
| Corollary 2 | Corollary 2 and examples of Theorems 3, 6 | from Theorem 1 | same |
| Proposition 6.3 | not in the target | by-product of the integrator: the proof of Theorem 1 with other parameters | only the first reader |
| Theorem 3 | Theorem 1′ | constructor's Section 7′, shortened with the new far references (Lemma 7.1 is new) | hostile auditor: the constructor's version |
| Remark 7.4 | not in the target | observation of the first reader | the first reader and the integrator; not on the sheet |
| Theorem 4 (i)–(iii) | Theorem 4 | blind reconstruction, Part I (exponent 4) | the integrator line by line; the hostile auditor read the constructor's proof with the exponent 8 |
| Theorem 4 (iv) | constructor, Section 9, Step 1 and Remark 1 | constructor's argument, with the bound of (i)–(iii) | hostile auditor; not among the statements for the blind reader |
| Corollary 5 | Corollary 5 | from Theorem 4 | same as Theorem 4 |
| Section 9.1 | constructor, 10.1, in a stronger form | constructor's idea, complete proof by the first reader | the first reader and the integrator |

Both paper auditors have now derived all of these proofs again. Before that, every statement of Theorems 1, 3, 4 (i)–(iii) and of the corollaries had been proved twice, by the constructor and by the blind reader, with different proofs (Theorem 4 and Corollary 5 with the exponent 8 by the constructor and 4 by the blind reader). For Theorem 3 (i) the target has a weaker form, for z ∈ Γ; the form for all z ∈ K is written only in the paper.

### Reading before the audits
A first reader, who saw only the text of the paper, derived every estimate in Sections 2–8 and in Proposition 6.3 again: no fatal error; 8 points to be fixed and 23 cosmetic points. They are in the audited draft, except for two cosmetic points (the prescribed sentence in the Acknowledgments; [AN] also defines G with the distance 2δ). Report: `READING_0.md`, programs in `code_reading/`. This reading is not one of the two paper audits; the auditors did not open it before their reports were finished.

### What is new in the paper compared with the target
1. Lemma 3.3: near a corner v a part of the harmonic measure of y + hν is replaced, ω at v − ρe/2 instead of ω at v − ρe. This replaces the constructor's Lemmas 3–5, 7 and Section 8.4 and the explicit conformal map in the hostile auditor's second proof. Lemmas 3.4 and 3.5 are sums over dyadic scales, as in that second proof.
2. The far measure is not discretized; the initial value ∫h_m dπ is estimated with the bound λ(D(x,s)) ≤ C(s/ρ)^{1/2} (Lemma 5.1).
3. The gap has the factor 4/5 in place of e^{−1/5}, so that Lemma 4.1 serves for nodes on the side and for nodes inside a polygon close to the side.
4. Proposition 6.3 and Remark 7.4.
5. One descent lemma (Lemma 2.3) for both parts of the paper, with the moved mass θ_j in place of the number of switches.

The draft listed ten points that an auditor should attack. Report 1 answers them one by one at the end of its Section 1; report 2 treats the statements that few readers had seen in its Section 3. No gap was found.

### Sources

| Source | md5 |
|---|---|
| `targets/leja-general-2/constructor_A.md` | 68dcd414f313483fe4bb28aafc45578a |
| `targets/leja-general-2/audit_hostile_A.md` | 7616c76472c67f5f564e8b222a219c31 |
| `targets/leja-general-2/blind_reconstruction_A.md` | d8389e455380c002ce6e8310528c0463 |
| `targets/leja-general-2/blind_statements_A.md` | 11e45ccb3faabb8f7eacb646219ddc6e |

`constructor_A2.md` (unfinished) was not used.

### References
Opened by the writer or an auditor: Andrievskii–Nazarov, Pouchol (v2), Andrievskii 2017, Białas-Cież–Kosek–Stawiska, Ounaïes, Pritsker 2011 (all from arXiv) and the three papers of this project. Seen only as an abstract or through quotations: Totik 2023 (the writer also saw Theorem 1 and excerpts), Taylor–Totik 2010, Götz 2001, Carleson–Totik 2004 (quoted as in Andrievskii–Nazarov; Section 2.2 contains a proof). Not opened: Garnett–Marshall 2005 (the content of Theorem III.9.2 and Corollary III.9.3 was confirmed from lecture notes; audit 1 derived (2.1) from Beurling's projection theorem), Pommerenke 1979, Białas-Cież–Calvi 2012.

**Note, 30 December 2026.** Of the open question (a), polygons with a re-entrant corner and the letter T are settled, with polynomial growth, in `paper/leja-graphs-cantor` (N162; hostile audit and blind reconstruction, the main claim at level 2); cusps stay open. (`main.tex` was not changed then; since 10:09 PT the note in Section 1.5 says this, too.)
