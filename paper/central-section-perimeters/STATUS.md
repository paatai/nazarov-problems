# STATUS — paper/central-section-perimeters

## Version 1.1 (05:51 PT, 22 December 2026): dated note; depends on the checks of a new paper

The uniqueness question (U) of this paper has a negative answer (`targets/central-section-perimeters-2`; `paper/section-perimeters-nonuniqueness`, draft 1; hostile audit VALID, blind reconstruction and paper audits still open). The abstract, a dated note in Section 1.1, the last remark of Section 6 and Sections 8.1 and 8.2 say so now. One reference added ([NU]). The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page.
Theorems A, B, B' and C and their corollaries are not affected. No theorem, proof, number or label changed. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1". If a check of the new paper fails, restore version 1, revision 1 (md5 below).
18 pages. `main.tex` md5 `a8e83b1e4da607bfc1d3e12c5520101a`, `main.pdf` md5 `fcd15d3d077afbda3f0d06e9ce31bfc7`. Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes (two underfull lines in Section 9, as before). No git command that writes was run.

The record of version 1 follows.

Status: **FINAL (version 1; 2026-12-09 08:56 PT). Version 1, revision 1 passed both paper audits: audit 1 (`AUDIT_paper_1.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2.md`) PASS WITH FIXES → confirmation PASS. `main.tex` md5 3df6f5019e1f845581e63ec0bb321f58, `main.pdf` md5 1cc0446c9695ddcbee30814584d711ec, 18 pp. History: Version 1: draft (awaiting two paper audits)** (2026-12-09, 16:11 UTC; `main.tex` md5 99972c417b1427ade4aaac8e8865890e,
`main.pdf` md5 e4a21aaf065c30bdd6e6fb81703d3461, **18 pp.**). Not committed: the writer ran no git commands that write.

- Title: *Perimeters of central sections near the ball: local uniqueness, bodies of revolution, and non-convex examples*
- Problems: N114 (existence form) and N115 (uniqueness form) of Gardner's Problem 7.6 ([Gar06, Problem 7.6, p. 289]; [RY13,
  Question 1.1]; [RYZ13, Question 1]; [ANRY23, §7, Problems 3 and 4]). **Neither question is answered.** The paper proves
  Theorem A (C²-local uniqueness with stability constant 0.2772), Corollaries A.1 and A.2, Theorem B and Corollary B.1 (bodies of
  revolution; convex case without smoothness; C¹ case credited to HNRZ), Theorem B′ (zone-local uniqueness), and Theorem C
  (non-convex Lipschitz bodies of revolution, Hausdorff-close to B, with all section perimeters 2π). The Hausdorff-local question
  for convex bodies is reduced to the missing lemma (ML) in §8.1, which is stated as open.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The
  acknowledgment is exactly the prescribed acknowledgment sentence. There are no affiliations, addresses or e-mail
  addresses. A grep of `main.tex` and `code/` for company and product names, e-mail patterns, URLs, `\address`, `\email`,
  `\curraddr`, `\urladdr` and `\thanks` finds only the acknowledgment line. It also finds two bibliography entries: "NIST Digital
  Library of Mathematical Functions" and "University of South Carolina", the degree-granting institution of Rusu's thesis.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `99972c417b1427ade4aaac8e8865890e` | amsart, 731 lines |
| `main.pdf` | `e4a21aaf065c30bdd6e6fb81703d3461` | **18 pages** |
| `STATUS.md` | | this file |
| `code/` | see "Code" below | 20 Python scripts and 23 text outputs (one is a stored profile); text only, 140 KB in total, largest file 10.2 KB |

- Build: pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), three passes in `/tmp/csp-build`. No LaTeX warnings. No
  undefined references or citations, and no multiply defined labels. **No overfull boxes**, so none above 5pt; two overfull
  boxes of 34pt and 60pt in the first build were fixed. Two underfull `\hbox`es (badness 6428 and 10000) in the `sloppypar` list
  of §9 are cosmetic.
- PDF metadata: Title as above, Author "Curated by Paata Ivanisvili"; Creator, Producer, Subject and Keywords empty.
- No PDF, download or build product is in `code/`. Build files stay in `/tmp/csp-build`. Two downloads stayed outside the
  repository: the arXiv source of [RY13] (`/tmp/csp-src/RYversion4.tex`, md5 16959b7462a975c294c7b230dcf70817, used to quote
  Question 1.1 and §1) and the arXiv metadata of [GN17].

## Contents (paper numbering)

- §1: §1.1 the questions (E) and (U) with the quotations; §1.2 known results (Funk; HNRZ as reported; Rusu; Yaskin; Ryabogin–Yaskin;
  Gardner's update); §1.3 Theorem A, Corollaries A.1–A.2, Theorem B, Corollary B.1, Theorem B′, Theorem C; §1.4 method; §1.5
  credits, novelty and verification; §1.6 organization.
- §2: notation, (2.1) geodesic derivatives, (2.2) H^s norms, (2.3) Wallis-type bounds with proof, (2.4) perimeter formula;
  Lemma 2.5 (decomposition, N ≥ 0, N = ∫ m f), Lemma 2.6 (difference identity, weight W = ∫Φ), Remark 2.7 (convexity ⟺ ρκ ≥ 0;
  gauge path).
- §3: SS² ≅ SO(3), (3.1); Peter–Weyl and Schur orthogonality; (3.2); Lemma 3.3 (the e₀ blocks are spherical harmonics in ge₃);
  Lemma 3.4 (multipliers |⟨f_k,e₀⟩|² = w_{(l+k)/2} w_{(l−k)/2}, via DLMF 14.5.1); **Lemma X** (sharp form
  ‖IF‖²_{H^{1/2}} ≤ 4π²𝒦(‖F‖² + ‖∂_ψF‖²), sharpness); Lemma 3.5 (coth(π/2) ≤ 𝒦 ≤ 1.103, C_X ≤ 6.5989); Remark 3.6 (𝒦 presumably
  coth(π/2); the original constant 14.572547; I is not bounded from L² to H^{1/2}); Lemma 3.7 (‖Rh‖_{H^{1/2}} ≥ 2√(2π)‖h‖, sharp,
  C_F = 0.19947).
- §4: Lemma 4.1 (weight bounds: δ² = 0.0429, |W−1| ≤ 0.1049, |∂_ψW| ≤ 0.2066); proof of Theorem A (0.2743 from δ² = 0.0429;
  0.27717 ≤ 0.2772 from the blind reconstruction's δ² = 0.045356); Remark 4.2 (margins; closes up to about 0.37 numerically; the
  original closing value 0.984740 and stability constant ≈ 13.9); proofs of Corollaries A.1 and A.2; Corollary 4.3 (Hausdorff-local
  isolation under a Hölder bound on second derivatives along great circles); Remark 4.4 ((a) C^{1,1}, not used; (b) C² threshold,
  heuristic and numerical only).
- §5: axis through the origin; Lemma 5.1 (P(s) formula), (5.2), (5.3) bounds on Θ, Lemma 5.4 (Abel identity), (5.5), Proposition
  5.6 (key formula (5.7), with converse; K ∩ zone ⊂ R(0)B), (5.8) derivative of J, proof of Theorem B ((5.9) quadratic, cases (i),
  (ii)), proof of Corollary B.1 (convex ⟹ zR nondecreasing ⟹ (ii) with c₀ = 1; C¹ away from the poles), Remark 5.10 (blind's
  second proof for convex bodies, plus its zone-local extension ‡), proof of Theorem B′.
- §6: §6.1 the equation, (6.1) G′, roots Φ±; §6.2 construction with explicit conditions (6.2) on η, Step 1 (invariance and the a
  priori bound), Step 2 (Bielecki-norm contraction, global on [0,1]) ‡, Step 3 (properties; (zR)′ < 0 on the fold); Remark 6.3
  (structure of the solutions), Remark 6.4 (numerical confirmation), Remark 6.5 (consequences).
- §7: Remark 7.1 (polytopes; **conditional**), Remark 7.2 (numerical evidence; convexity tolerance −10⁻² stated).
- §8: §8.1 slope bound (8.1), corrugated bodies, **Missing lemma (ML)** (open), the reduction of the Hausdorff-local existence
  question to (ML), (ML-X), Lemma 8.2 (gauge-path weight), Boman and Goncharov–Novikov, numerical support for (ML-X), Proposition
  8.3 (infinitesimal ⟹ local rigidity), FIO remark (not checked); §8.2 global questions.
- §9: computations (each script, its source, and the numbers quoted).

## Numbering map (paper ↔ verification passes)

| paper | constructor A | blind reconstruction A | hostile audit A |
|---|---|---|---|
| Lemma 2.5 | Lemmas 1.1, 1.2 | — | item 1: VALID |
| Lemma 2.6 | Lemma 1.3 | R2, Step 1 | item 1: VALID |
| Remark 2.7 | Remark 1.5 | — | item 1 |
| §3.1–3.2, Lemmas 3.3–3.4 | §2 (Peter–Weyl, multipliers) | R1, Steps 1–2 | item 2: VALID (Wigner d check) |
| Lemma X (sharp form) | Lemma X (constant 14.57) | Theorem R1, Steps 3–4 | item 2: VALID for 14.57 |
| Lemma 3.5 | — | R1, Step 5 | — |
| Remark 3.6 | §2 (constant 14.57) | R1 (sharp constant) | item 2 |
| Lemma 3.7 | Lemma 3.1 (C₁ = 0.2125) | Lemma F | item 3; m2 (true C₁ = 0.19947 numerically) |
| Lemma 4.1 | Lemma 3.2 (η = 0.318) | R2, Step 2 | item 3 |
| Theorem A | Theorem A, Corollary A.2 | Theorem R2, Step 3 | item 3: VALID WITH FIXES (m1, m3); m2 |
| Remark 4.2 | m2 discussion; §10 | R2 Step 3; `r2_check` | m2 |
| Corollary A.1 | Corollary A.1 | corrected "in particular" of R2 | m1 |
| Corollary A.2 | Proposition 4.2 | R3 | item 4: VALID |
| Corollary 4.3 | Corollary A.3 (C^{2,α} bound) | — | item 3: VALID |
| Remark 4.4 | §3 Remarks (i), (ii) | — | m7 |
| Lemma 5.1, Lemma 5.4, Proposition 5.6 | Lemma 7.1 and converse | Lemmas 4.1, 4.2, Proposition 4.3, Lemma 5.1 | item 6: VALID WITH FIXES (m4) |
| Theorem B (i), (ii); zone-local | Theorem B | Theorem 4.4 (C¹, s₁ = 1) | item 6 |
| Corollary B.1(a) | §7 (convex ⟹ (ii), c = 1) | Theorem 4.5 (s₁ = 1) | item 6 |
| Corollary B.1(b) | — | R4 verdict ("C¹ away from the poles suffices") | — |
| Remark 5.10 | — | Theorem 4.5 (proof) | — |
| Theorem B′ | Theorem B′ (§7) | — | item 6 |
| Theorem C, §6 | Theorem C (§7) | R5, Lemma 5.2 (a = ½) | item 7: VALID WITH FIXES (m5) |
| Remarks 6.3, 6.5 | §7 consequences | R4/R5 summary | item 7; item 10 |
| Remark 6.4 | §10 (fold numerics) | R5 numerics | item 9; `h3`, `h3b` |
| Remark 7.1 | §8 (A9) | — | item 8; m9 |
| Remark 7.2 | §10.4 | — | m6 |
| §8.1: (ML), (ML-X), Lemma 8.2, Proposition 8.3 | §6, Lemma 6.1, Proposition 6.2 | — | spot check: VALID; FIO remark a sketch |
| §1.5 | §11 | Notes for the coordinator | §N |

Not used in the paper: constructor Lemma 1.4 (quadratic part), Proposition 4.1 (Taylor induction; Rusu's theorem is cited
instead), Proposition 5.1 (finite-dimensional theorem), §9 (false routes).

## Hostile audit fixes (all applied)

| fix | where in the paper |
|---|---|
| m1 (Corollary A.1: rename r = c/2π; C² norm convention) | Corollary A.1 and proof: `r_c = c/2π`; "admissible" norms defined before Corollary A.1 |
| m2 (thin margin; print exact value) | Remark 4.2 prints 0.984740 and the original stability constant ≈ 13.9; Theorem A now uses the sharp constants (0.2772) |
| m3 (notation clashes C₁, z_*) | C_F (Funk), A₁ (Theorem B), A₂, A₃ (Theorem B′); fold height a, deviation point y₀ |
| m4 ("locally Lipschitz") | Lemmas 5.1, 5.4, Proposition 5.6, (5.8), Theorem B; proof of Corollary B.1(a) with the double-cone example; §1.5 |
| m5 (write out local existence and the a priori bound in Theorem C) | §6.2 Step 1 is the a priori bound with explicit constants; Step 2 replaces local existence and continuation by a global contraction on the explicit invariant set 𝒮, which also gives local existence |
| m6 (convexity tolerance in the search) | Remark 7.2(a) |
| m7 (heuristic tag) | Remark 4.4(b): "heuristically and numerically only" |
| m8 (HNRZ credit; no change needed) | §1.2, §1.5, Corollary B.1 discussion: C¹ case credited to HNRZ as reported in [RYZ13, §3] and [Gar26]; the Yaskin reading (ball case only) is mentioned |
| m9 (polytopes label) | Remark 7.1 kept conditional |

## Blind reconstruction items adopted

| item | status in the paper |
|---|---|
| Sharp Lemma X: constant 2π√𝒦, coth(π/2) ≤ 𝒦 ≤ 1.103, C_X ≤ 6.60 | **adopted after verification** (Lemma X, Lemma 3.5): exact T_l recomputed for l ≤ 400 by the writer, multipliers checked against Wigner's formula for l ≤ 60. The original 14.57 is kept in Remark 3.6 and suffices for uniqueness (Remark 4.2). The blind's bound "𝒦 ≤ 1.102967" is off in the 7th digit (B(201) = 1.1029673); the paper uses 1.103 |
| Stability constant ≤ 0.2772 | Theorem A states 0.2772; the proof also gives 0.2743 from the writer's δ² = 0.0429 |
| C¹ away from the poles suffices | Corollary B.1(b) |
| Corollary A.1 corrected: the ball is (c/2π)B | Corollary A.1 |
| Second proof for convex bodies | Remark 5.10, with a zone-local extension (‡) |
| Fixed-point construction for Theorem C | the device behind §6.2 Step 2, extended to all a ∈ (0,1) with explicit conditions (6.2) (‡) |

## Item table (verification source)

Key: "both" = confirmed by the hostile audit A and by the blind reconstruction A; "hostile-only" (marked † in the paper);
"blind-only"; "new in the paper" (marked ‡) = written by the writer and checked by neither pass.

| paper item | source | proof followed in the paper |
|---|---|---|
| (2.3) Wallis-type bounds | used by the blind (R1 Step 5) and in the constructor's 14.57 bound (hostile item 2) | ratio proof written out by the writer; checked numerically for a ≤ 5000 (`writer_constants_check`) |
| Lemma 2.5 † | **hostile-only** | constructor |
| Lemma 2.6 | **both** | blind R2 Step 1 / constructor Lemma 1.3 |
| Remark 2.7 † | **hostile-only** | constructor Remark 1.5 |
| Lemmas 3.3, 3.4 | **both** | blind Steps 1–2, DLMF 14.5.1 for P_l^k(0) |
| Lemma X, sharp form and sharpness | **blind-only** (hostile verified the 14.57 version) | blind R1 |
| Lemma 3.5 | **blind-only**, rechecked by the writer (`writer_constants_check`) with the 7th-digit correction | blind R1 Step 5 |
| Remark 3.6 (14.572547; growth like l^{1/4}) | constant 14.572547: **hostile** (`h1`) and constructor. Growth: the constructor's §2 remark (the loss in the fibre frequency is real). The explicit ratio 2π(√(1+l(l+1)) w_l)^{1/2} is a one-line consequence of Lemma 3.4, written by the writer. 𝒦 = coth(π/2) "presumably": numerical | — |
| Lemma 3.7 (sharp C_F) | **blind-only** (hostile: numerical value 0.19947 only, m2) | blind Lemma F |
| Lemma 4.1: separate bounds 0.1049, 0.2066 | **blind-only** (`r2_check`) | blind scaled variables |
| Lemma 4.1: δ² ≤ 0.0429 ‡ | **new in the paper** (the blind's chain gives 0.045356, which suffices for 0.2772) | writer |
| Theorem A (uniqueness) | **both** | blind R2 (constants), constructor (structure) |
| Theorem A, constant 0.2772 | **blind-only** | blind R2 Step 3 |
| Remark 4.2 | numbers from `writer_constants_check`, `h1`, `r2_check`, `stability_check` | — |
| Corollary A.1 | **both** (blind correction; hostile m1) | blind |
| Corollary A.2 | **both** | connectedness argument (blind R3 / constructor Proposition 4.2) |
| Corollary 4.3 † (statement); proof ‡ | statement: **hostile-only** (the constructor's version assumes a C^{2,α} bound). **New proof in the paper** by second differences along great circles, with a hypothesis implied by the constructor's | writer |
| Remark 4.4 | constructor remarks; (b) heuristic per m7 | — |
| Lemma 5.1, Lemma 5.4, Proposition 5.6 (both directions) | **both** | blind R4 (Θ notation) and constructor Lemma 7.1; continuity of P via (5.2) and the derivative (5.8) written out by the writer |
| Theorem B(i), s₁ = 1 | **both** (also HNRZ, as reported) | constructor's quadratic estimate (5.9) |
| Theorem B(ii), and the zone-local forms of Theorem B | **hostile-only** (stated in §1.5, not marked in the theorem) | constructor |
| Corollary B.1(a), s₁ = 1 | **both** | via (ii) with c₀ = 1; second proof in Remark 5.10 |
| Corollary B.1(a), zone-local (double cone) | **hostile-only** | via Theorem B(ii) |
| Corollary B.1(b) | **blind-only** (observation); proof via Theorem B(i) | — |
| Remark 5.10, s₁ = 1 | **blind-only** | blind Theorem 4.5 |
| Remark 5.10, zone-local extension ‡ | **new in the paper** | writer |
| Theorem B′ † | **hostile-only** | constructor; written out by the writer |
| Theorem C, statement | **both** (hostile for general fold height, also by an independent implementation; blind for a = ½) | — |
| Theorem C, proof for general a with (6.2) ‡ | **new in the paper** (the blind used the contraction for a = ½; the constructor used local existence and continuation) | writer, after blind R5 and hostile m5 |
| Remark 6.3 | constructor (descriptive) | — |
| Remark 6.4 | stored outputs of `revolution_branches`, `fold_3d_check`, `h3`, `h3b`, `r5_construct`; all reproduced by the writer | evidence |
| Remark 7.1 (polytopes) | **conditional**; constructor and hostile (m9) read Yaskin's Case 1 the same way | not proved |
| Remark 7.2 | constructor numerics, tolerance per m6 | evidence only |
| (8.1), (ML), (ML-X) | constructor §6; hostile spot check | (ML) is open |
| Lemma 8.2 †, Proposition 8.3 † | **hostile-only** (spot check) | constructor |
| FIO remark after Proposition 8.3 | constructor sketch; **not checked** (stated as such) | — |

## Code

Sources: constructor `code_A/` (`sphere_tools`, `lemmaX_check`, `estimate_check`, `stability_check`, `revolution_check`,
`revolution_branches`, `fold_3d_check`, `weighted_injectivity`, `harmonic_search` and its four `search_L*` outputs); hostile
`code_hostile_A/` (`h1_multipliers_constants`, `h2_theoremA_check`, `h3_fold_independent`, `h3b_fold_near_equator`); blind
`code_blind_A/` (`r1_multipliers`, `r1_quadrature_check`, `r2_check`, `r4_check`, `r5_constants`, `r5_construct`, and the profile
`r5_profile_z0_0.5_eta_0.01.txt`); writer `writer_constants_check.py` (new). All copies are byte-identical to the sources (checked
with `cmp`). Stored outputs are named `.txt` (renamed from `.out`; the blind's were already `_out.txt`). `h2_theoremA_check.py`
puts `../code_A` on its import path; in `code/` the import falls back to the local `sphere_tools.py`. `r5_construct.py` writes
its profile file to the working directory.

Reproducibility (writer, in `/tmp/csp-rerun`):

- The 14 scripts `lemmaX_check`, `estimate_check`, `stability_check`, `revolution_check`, `h1`, `h2`, `h3`, `h3b`, `r1_multipliers`,
  `r1_quadrature_check`, `r2_check`, `r4_check`, `r5_constants` and `r5_construct` reproduce their stored outputs byte for byte.
  The one exception is `h3`, whose output differs only in the file paths printed in its warning messages. Total time 258 s.
- For `revolution_branches.py`, the seven runs listed in its output (`a eta N` = 0.5 0.05 400; 0.5 0.05 1600; 0.3 0.01 1600;
  0.5 0.01 1600; 0.8 0.01 1600; 0.5 0.002 1600; 0.5 0.1 1600) give summary lines identical to the stored ones.
- `fold_3d_check.py` was run on the saved 0.5 0.05 1600 profile with M = 400000 and M = 1600000. Its output is identical to the
  stored output once the two hand-written header lines are added.
- `writer_constants_check.py` (exact parts in rational arithmetic) reruns in 11 s with byte-identical output.
- Not rerun: `harmonic_search.py` (long local optimizations) and `weighted_injectivity.py`.

| file | md5 |
|---|---|
| `writer_constants_check.py` / `.txt` | `a5bb8b2cda6b699e3653c6c1362400e1` / `d9fec8ba477c8c00021e229d7bda4e8a` |
| `sphere_tools.py` | `a8da6d1143b24bc12562cf579c363e2c` |
| `lemmaX_check.py` / `.txt` | `b5c1b58d1f83602038a0593e379fb796` / `dfd0cfd7c77738eabe57f761ca11c6bb` |
| `estimate_check.py` / `.txt` | `c2bd9b7708412425d0363c981c9ab430` / `77d9a3382a7f88e20d0aa10277e3679b` |
| `stability_check.py` / `.txt` | `53a348fd54bdbdce3737949391869d8c` / `ab784f6b1d13caec1619bffbca889df2` |
| `revolution_check.py` / `.txt` | `f6df3ff71de129727ec2ed276b1de984` / `c49e717ab82ab8a54b8b28d774b36371` |
| `revolution_branches.py` / `.txt` | `0306ac89005e551f0198a537c868c449` / `310b60e94a8a89d9cbc020d6339d0542` |
| `fold_3d_check.py` / `.txt` | `b882da61df0bda4e1557f83d86c40c59` / `8cebd6bacb78b86f0f41e1bd2f63f48f` |
| `weighted_injectivity.py` / `.txt` | `9ab963e7da92111b9d437cc970c4fc2e` / `852b1975fd7d884ab304c708fcc1fcf3` |
| `harmonic_search.py` | `a46fbfb4c3a80149eb5759afd5689d3d` |
| `search_L6.txt`, `search_L12a.txt`, `search_L12b.txt`, `search_L16.txt` | `bbcdbe6c5059e995cf71dd01082cd648`, `a4c36e57e994c2977fe18df85d1e78ba`, `9c52164af889927fe5651f8666f2c306`, `7d75a2f4fb2356b1eb13907595c16e59` |
| `h1_multipliers_constants.py` / `.txt` | `4128c6017b80a1e9d18251de63b8da04` / `1b33318240dc187a62d081c5a60da2fd` |
| `h2_theoremA_check.py` / `.txt` | `a69a3c1264d73599db220d775679480e` / `dcb3bd9a8c4a2338b460e5b3b6654298` |
| `h3_fold_independent.py` / `.txt` | `fcdd76f90b28b7a17e3165294b89fef4` / `6d30d8b6af434c22ea5072ac69e0d306` |
| `h3b_fold_near_equator.py` / `.txt` | `8959329e1b54ef62775d8682d1b7387d` / `7d99b269642fb543cfcbb10eaf8001de` |
| `r1_multipliers.py` / `_out.txt` | `f1e47b4a6bc12abede999ab1399e8209` / `fb9c4c041feb44d2b324ca5779a6f5d6` |
| `r1_quadrature_check.py` / `_out.txt` | `6a8cc938057b2d08e209b6f2cbeb9dcd` / `e6214f094f419221705ce3cef5da7485` |
| `r2_check.py` / `_out.txt` | `b67bc3de5b967f9d49fb7d58457382d7` / `55c27ed98e37943664372278ab48531d` |
| `r4_check.py` / `_out.txt` | `959935982a9f55556c50f7957c2e71ab` / `8aed4827181378e31194d4d0ba6baa2d` |
| `r5_constants.py` / `_out.txt` | `86196e37eb6147f047c81c93c04c8593` / `6cf89c305c229546c4e5d1c6a8b1bb73` |
| `r5_construct.py` / `_out.txt` | `b76dfe000a58808d0fa93b76fbd533a3` / `50df20e3f491bdfb5d07ce7cf8cd8d92` |
| `r5_profile_z0_0.5_eta_0.01.txt` | `ddfaa1bbd7ead675120973004a0f8285` |

## Flagged items (for the paper auditors)

1. **New material (‡), checked by neither pass:**
   - the zone-local extension in Remark 5.10;
   - the global contraction for general a with the explicit conditions (6.2) in §6.2;
   - the bound δ² ≤ 0.0429 in Lemma 4.1, which gives 0.2743;
   - the second-difference proof of Corollary 4.3, whose statement differs slightly from the audited one.

   Theorem A as stated (0.2772) rests on the blind's δ² = 0.045356. Also written out by the writer: the ratio proofs of (2.3),
   the continuity of P via (5.2), the justification of (5.8), and the details of the proof of Theorem B′.
2. **Errors in the passes, corrected in the paper:**
   - The blind's tail estimate gives 𝒦 ≤ B(201) = 1.1029673, not "≤ 1.102967". The paper uses 𝒦 ≤ 1.103, so C_X ≤ 6.5989.
   - The blind's weight bound is valid but cruder than necessary: 0.045356 against the numerical maximum 0.041477.
3. **One finite computation enters a proof:** T_l² < 1.103² for l ≤ 200 (Lemma 3.5). It was checked in exact rational arithmetic
   by `r1_multipliers.py` (l ≤ 200) and `writer_constants_check.py` (l ≤ 400). Theorem A as a uniqueness statement does not depend
   on it, since the 14.57 route closes: 4.5393 < 5.0133 (Remark 4.2).
4. **HNRZ not seen.** The C¹ case of Theorem B is credited to [HNRZ] as reported in [RYZ13, §3] and [Gar26]. [Yas10, §1] describes
   only the ball case, and §1.5 discusses both readings. The 2008 talk abstracts (Ryabogin; Fu–Howard) and a 2023 colloquium
   abstract (Alfonseca) were not accessible; §1.5 says so.
5. **Conditional or heuristic items:**
   - Remark 7.1 (polytopes) is conditional on Yaskin's Case 1 using Q only through analyticity.
   - Remark 4.4(a), the C^{1,1} extension, is not proved and not used.
   - The FIO remark after Proposition 8.3 is not checked.
   - Remark 4.4(b) and all numerics are evidence only.
6. **Bibliographic data not checked against the sources:**
   - Taken from memory: [Str81] (Duke 48, 699–727); the chapters of [BtD85]; the equation number DLMF 14.5.1; the editors of
     [RYZ13]; the series data of the books.
   - [GN17] is cited as an arXiv preprint; its journal publication, if any, was not checked.
   - The first-edition locator "Problem 7.5, p. 258" is taken from [Yas10, §1].
   - "p. 22 of the authors' preprint" for [ANRY23] and "Version 3.0, September 14, 2026" for [Gar26] are as in `NOTE.md`.
   - Publisher names appear in the bibliography as in other papers of the series.
7. **Statement choices the auditors may want to confirm:**
   - Theorem A states 0.2772 although the proof gives 0.2743.
   - (ML) is phrased with C² regularity, so it does not rely on the unwritten C^{1,1} extension.
   - Corollary 4.3 assumes a Hölder bound for (ρ∘γ)″ along great circles instead of a C^{2,α} norm bound. This is weaker, so the
     statement is stronger.
   - The marker convention leaves Theorem B unmarked although its case (ii) and its zone-local forms are hostile-only; §1.5 says
     this explicitly.
8. **Numbers quoted in the paper and not produced by a stored script:** none. The "about 0.37" closing threshold is from
   `r2_check` (0.3674); a writer check in `/tmp` gave 0.369 with 𝒦 = coth(π/2).

## Sources read (md5)

- `targets/ROLES.md` 29591905c29f7e8ce274ec770f358e29
- `targets/central-section-perimeters/AUDIT.md` ef8295c05784beae340d743dd9af941c ("Coordinator's verdict")
- `targets/central-section-perimeters/NOTE.md` 5e732bfdbcac96ec75e69831efaecea0
- `targets/central-section-perimeters/constructor_A.md` 83e93521d40c4f05a2b22e4e1c22343f
- `targets/central-section-perimeters/audit_hostile_A.md` 83dd53ed524383b062f037e11231f22e
- `targets/central-section-perimeters/blind_reconstruction_A.md` 7e329bc8b925f85fc20dfd0b400e3f23
- `targets/central-section-perimeters/blind_statements_A.md` 808f9ac499c31681ce22e8e2795b4c9d
- `problems/N114-gardner-s-problem-7-6-existence-constant-perimet/problem.tex` 3f379d1f54521b5b7d8608c1e65d952e
- `problems/N115-gardner-s-problem-7-6-uniqueness/problem.tex` 11f6eb6231e2ae1f0d8bd3aee2db3f41
- house style: `paper/bonnesen-sections/main.tex` bbd9a1f00c70bd89150ef835094033e5
- outside the repository: arXiv source of [RY13], `/tmp/csp-src/RYversion4.tex` 16959b7462a975c294c7b230dcf70817
