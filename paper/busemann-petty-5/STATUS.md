# STATUS — paper/busemann-petty-5

Status: **FINAL (version 1, revision 3; 2026-12-09 20:06 PT). Paper 95. Passed both paper audits: audit 1 (`AUDIT_paper_1.md`) and audit 2 (`AUDIT_paper_2.md`) PASS WITH FIXES on version 1 → revision 1 (all 20 required fixes) confirmed PASS by both → revision 2 (four optional clarifications) confirmed PASS by both → revision 3 (one clause) confirmed PASS by both (sections "Confirmation round (revision 3)").** `main.tex` md5 `471cf8a6421ac0978aec0d906917375f`, `main.pdf` md5 `aaff4241bd9b32dc81a348d836e36ce1`, **15 pp.**

Earlier status: Status: **Revision 3 (2026-12-09 20:04 PT; coordinator, one clause), awaiting confirmation by both paper auditors.** `main.tex` md5 `471cf8a6421ac0978aec0d906917375f`,
`main.pdf` md5 `aaff4241bd9b32dc81a348d836e36ce1`, **15 pp.** Both auditors confirmed revision 2 with PASS and both proposed the same optional correction of the §7 clause
added in revision 2 (audit 1 O4, endorsed by audit 2).

## Revision 3 (2026-12-09 20:04 PT, coordinator)

Made in place from revision 2 (`main.tex` md5 `c772e961d8d288908c33310c04043729`, commit `0412635e`). Exactly one change (§7, l. 497):
"…from the conical points described in §5.4, which are among the sampled directions." → "…, which `polytope3d_all.py` samples exactly and the circle
samples of `polytope3d_check.py` approach to within 1.6·10⁻⁴ radians." Build: four passes in `/tmp/bp5-r3`, clean, 15 pages.

Status: **Revision 2 (2026-12-09 19:50 PT; coordinator, four optional clarifications), awaiting confirmation by both paper auditors.** `main.tex` md5
`c772e961d8d288908c33310c04043729`, `main.pdf` md5 `25138a5dc7c8086ff098149d0d4383c9`, **15 pp.** Both auditors confirmed revision 1 with PASS and no
required change (sections "Confirmation round (revision 1)" of `AUDIT_paper_1.md` and `AUDIT_paper_2.md`); revision 2 applies their optional wording only.

## Revision 2 (2026-12-09 19:50 PT, coordinator)

Made in place from revision 1 (`main.tex` md5 `911fa3274be5d995b36e42207f362549`, commit `9d973297`). Exactly four changes:

| source | place | change |
|---|---|---|
| audit 1, confirmation O1 | Remark 2.8, l. 230 | "…the left half of [MM12, (3)], which Martini and Mustafaev use for double cones…" → "…, whose right half Martini and Mustafaev use for double cones…" |
| audit 1 O2 = audit 2 C6.2 | §5.4, l. 456 | "refining the grid changes the values by less than 1.5·10⁻⁴" → "the last refinement of the grid changes the values by less than 1.5·10⁻⁴" |
| audit 1, confirmation O3 | §7, l. 497 | sentence added: the comments in `polytope3d_check.py`, `polytope3d_all.py` call the circles v^⊥ ridges of IK; the section function is differentiable at every u with no edge in u^⊥, and the first-order error comes from the conical points of §5.4, which are sampled |
| audit 2, confirmation C6.1 | §5.3, l. 451 | "but a restart with 600 evaluations lowers it to 7.5·10⁻³" → "whereas restarting helps: a first restart with 600 evaluations ends at 7.5·10⁻³" |

Build: four passes in `/tmp/bp5-r2`, all exit 0; 15 pages; no warnings, undefined references, overfull or underfull boxes, no "??"; pdfinfo Author
"Curated by Paata Ivanisvili". Only `main.pdf` was copied back; `code/` unchanged.

## Earlier status

Status: **Revision 1 (2026-12-10, 03:21 UTC); awaiting the confirmation round of the paper audits.** `main.tex` md5
`911fa3274be5d995b36e42207f362549`, `main.pdf` md5 `33a229b224bec8450d7304aa04eba0ce`, **15 pp.** Version 1 was audited twice
(`AUDIT_paper_1.md`, `AUDIT_paper_2.md`: both PASS WITH FIXES, no theorem changed). Every required fix of both audits is
applied. Not committed: the writer ran no git commands that write. Nothing under `targets/` or `problems/` was edited. The two
audit reports and `code_audit1/`, `code_audit2/` are unchanged: files were copied from them, not moved.

## Revision 1

"A1" and "A2" are paper audits 1 and 2; "F" marks required fixes and "S" optional suggestions. Line numbers "l." refer to the
Revision 1 `main.tex` unless marked "v1".

### Files, build and formalities

| file | md5 | notes |
|---|---|---|
| `main.tex` | `911fa3274be5d995b36e42207f362549` | 555 lines (v1: 546) |
| `main.pdf` | `33a229b224bec8450d7304aa04eba0ce` | **15 pages**, 445175 bytes (v1: 14 pages) |
| `code/` | see "Files copied into `code/`" | 21 Python scripts, 21 text outputs, 6 JSON outputs (v1: 15, 14, 6); no `__pycache__`, no `.out` |

- **Build.** pdfTeX (TeX Live, Debian), **four passes** in the fresh scratch directory `/tmp/bp5-r1-build`, each with exit
  code 0. Only `main.pdf` was copied back.
  - No LaTeX warnings, no undefined references or citations, no multiply defined labels.
  - **No overfull boxes and no underfull boxes.** An intermediate build had one underfull box in the §7 list, caused by an
    unbreakable file name; that item was reworded.
  - All 25 fonts are embedded. pdfTeX writes a creation date, so a rebuild changes the md5 of `main.pdf`.
- **PDF metadata.** Title "The fifth Busemann-Petty problem: faces of solutions and bodies of revolution", Author "Curated by
  Paata Ivanisvili". Creator, Producer, Subject and Keywords are empty.
- **Formalities.** The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and the PDF author is `pdfauthor={Curated by Paata Ivanisvili}`.
  - The acknowledgment is exactly the required sentence, unchanged from v1. It is the only place in `main.tex` and the PDF
    where a company or product name appears.
  - There are no affiliations, addresses or e-mail addresses in `main.tex`, in `code/` or in this file. All 48 files in `code/`
    were scanned, including the 13 copied ones.

### Required fixes of both audits

| fix | issue (v1 line) | change in Revision 1 |
|---|---|---|
| A1 F1 | AK15 locator (v1 l. 86, 152, 324, 504) | The paper now cites Theorem 3.5 (journal numbering) at l. 86, 152 and 324, in place of "Theorem 1" (arXiv numbering). The bibitem (l. 511) adds "no. 1" and arXiv:1304.3359. |
| A1 F2 | KYZ11 entry (v1 l. 528) | The bibitem (l. 535) is exactly as ruled: Adv. Math. 226 (2011), no. 6, 5320–5337; doi:10.1016/j.aim.2011.01.011; arXiv:1006.1546. §5.5 (l. 463) cites "[KYZ11, Theorem 5 of the arXiv version]". This also covers A2 S1. |
| A1 F3 | Banach–Mazur neighbourhood (v1 l. 80) | Merged with A2 F1 (see that row). |
| A1 F4 | typo (v1 l. 198) | l. 198 now reads "t ↦ \|⟨ξ, w + tv⟩\|". |
| A1 F5 | MM12 attribution (v1 l. 230) | Remark 2.8 (l. 230): its inequality is the left half of [MM12, inequality (3)], which Martini and Mustafaev use for double cones [MM12, Theorem 8]. For the Holmes–Thompson isoperimetrix they exclude cylinders with the analogous inequality for projections and maximal chords [MM12, inequality (2) and Theorem 3]. This merges the wording of A1 F5 and A2 F4. |
| A1 F6 | dependence of 𝓕_k (v1 l. 396) | l. 396: "depend on K only through R, Z and the indicated coefficients". This merges A1 F6 and A2 S5. |
| A1 F7 | five rounded-down bounds (v1 l. 445, 448, 454, 462) | The new bounds are 1.1·10⁻⁷ (l. 445), 4.1·10⁻⁶ and 7.1·10⁻¹⁰ (l. 448), 5.3·10⁻⁹ (l. 454) and 2·10⁻⁴ (l. 466). l. 448 also adds "from step 10 on" for the five-step ratios 0.23–0.24. Merged with A2 F9. |
| A1 F8 | ℝ³ values, the cylinder, c₃ and §7 (v1 l. 454, 456, 156, 491) | §5.4 is rewritten (l. 456–460, see "ℝ³ values" below). §1.4 (l. 156) now says "the sample value of the constant c₃". §7 gets new items (l. 496–498) stating which old outputs are superseded. Merged with A2 F6 and F7. |
| A1 F9 | least-squares follow-up (v1 l. 451, 483, 488) | §5.3 (l. 451) gives the reproduction, §7 is updated (l. 487, 493), and both scripts are copied into `code/`. Merged with A2 F10. Following the ruling, A1's "We read it as a local minimum" is not used. |
| A1 F10 | credit for the Spektor 2026 preprint | Added at §1.2 (l. 82), §1.4 (l. 152, 154) and in the proof of Proposition D (l. 430). §5.2 (l. 448) adds "which is the contraction rate of [Spe26, Corollary 1.5]". The bibitem Spe26 (l. 549) reads "preprint, arXiv:2607.09412, 2026". Merged with A2 F5 and F8. |
| A2 F1 | Banach–Mazur neighbourhood (v1 l. 80) | l. 80: "Since the Banach–Mazur distance is invariant under GL(n), this neighbourhood contains every ellipsoid, and the ellipsoids are the only solutions in it." |
| A2 F2 | ANRY21 locator (v1 l. 80) | l. 80: "this is the main theorem of [ANRY21, §1]". The arXiv source declares `\newtheorem*{theorem}`, so the theorem is unnumbered there (`data/src/P130/BP58-arxiv.tex`, l. 33 and 892–916). The published numbering could not be checked. |
| A2 F3 | typo (v1 l. 198) | Same change as A1 F4. |
| A2 F4 | MM12 attribution (v1 l. 230) | Same change as A1 F5. |
| A2 F5 | spectral input of Proposition D (v1 l. 152, 154) | §1.4 (l. 152): the multipliers (n−1)λ_k, k ≥ 4, are up to sign those of [ANRY21, §9]. Their largest modulus 3/(n+1), the gap 1 − 9/(n+1)² = (n−2)(n+4)/(n+1)² of the linearization of I², and the contraction rate 3/(n+1) are in the preprint [Spe26]. "What Proposition D adds is the second-order expansion of the volume product." §1.2 (l. 82) states both results. l. 154 lists "the second-order expansion of Proposition D" as new. |
| A2 F6 | the cylinder is of revolution (v1 l. 454) | l. 456: "For 15 bodies in ℝ³, all except the cylinder not of revolution". |
| A2 F7 | biased polytope values (v1 l. 454, 456, 156, 491) | Same change as A1 F8. The explanation of the bias is A2's (conical points of IK, l. 458). |
| A2 F8 | 9/(n+1)² is only an upper bound (v1 l. 456) | l. 460: Proposition D "predicts that to leading order the ratio is a weighted average of the numbers (n−1)²λ_k² over the even degrees k ≥ 4 present, hence at most 9/(n+1)², …, with equality for perturbations of degree 4". |
| A2 F9 | five rounded-down bounds (v1 l. 445, 448, 451, 462) | Same changes as A1 F7, plus 4.5·10⁻¹⁶ at l. 451 (stored value 4.441·10⁻¹⁶). |
| A2 F10 | least-squares follow-up (v1 l. 451, 483, 489) | Same change as A1 F9. |

The writer applied the same rounding rule in three more places:
- l. 445 now gives 7.8·10⁻⁸, up from 7.7·10⁻⁸ (stored 7.711·10⁻⁸, `test_rev.txt`).
- l. 458 gives the old method's control as 2.2·10⁻⁴, up from 2.1·10⁻⁴ (stored 2.120·10⁻⁴).
- The largest exponent, 0.63507, is stated as a value ("its largest value in ℝ³, 0.635"). Both audits proposed "at most 0.635",
  which is below 0.63507.

### ℝ³ values (A1 F8, A2 F6, A2 F7)

**Polytopes.** Ψ̄(K) is exact. Both audits computed Ψ̄(IK):
- A1, `polytope3d_all.txt`: N = 8·10⁵, with the vertex circles;
- A2, `santalo3d_polytopes.txt`: the second Richardson extrapolation.

The two agree to 10⁻⁵ (largest difference 9·10⁻⁶). Refining the grid changes the values by at most 6.2·10⁻⁵ within A1 and at
most 1.45·10⁻⁴ within A2 (random polytope 1); the paper says "less than 1.5·10⁻⁴". Only the four-decimal values both
computations support are quoted.

| body | Ψ̄(K) | Ψ̄(IK), A1 | Ψ̄(IK), A2 | quoted | margin |
|---|---|---|---|---|---|
| cube | 0.60793 | 0.806218 | 0.806220 | 0.8062 | 0.1983 |
| octahedron | 0.60793 | 0.729002 | 0.729004 | 0.7290 | 0.1211 |
| cuboctahedron | 0.75991 | 0.857533 | 0.857536 | 0.8575 | 0.0976 |
| hexagonal prism | 0.68392 | 0.868881 | 0.868879 | 0.8689 | 0.1850 |
| random polytopes 0–5 | 0.64477–0.70349 | | agree to 9·10⁻⁶ | margins only | 0.1286–0.1733 |

**The other five bodies.** Only A1 computed them (`smooth3d_check.txt`, 1/N extrapolation); the paper attributes them in §5.4
and §7. Ψ̄(K) is from the closed form.

| body | Ψ̄(K) | Ψ̄(IK), A1 | quoted | margin |
|---|---|---|---|---|
| ℓ₁.₂ | 0.8230453 | 0.890828 | 0.8908 | 0.0678 |
| ℓ₁.₅ | 0.9554169 | 0.974569 | 0.9746 | 0.01915 |
| ℓ₃ | 0.9554169 | 0.977425 | 0.9774 | 0.0220 |
| ℓ₆ | 0.8230453 | 0.913607 | 0.9136 | 0.0906 |
| cylinder | 0.75 | 0.896249 | 0.8962 | 0.1462 |

For the cylinder there are two cross-checks. The paper's revolution code gives 0.8962440 (`lyapunov_test.json`); the paper
says the two agree to 10⁻⁵. A2's closed-form cylinder value is 0.89624934 (`code_audit2/santalo_check.txt`, not copied).

**Margins reconciled.** The two audits' figures refer to different sets:
- A2's "at least 0.097" is the minimum over the ten polytopes (the cuboctahedron, 0.0976 in both audits).
- A1's "0.0191" is the minimum over all 15 bodies: the ℓ₁.₅-ball, 0.974569 − 0.9554169 = 0.019152. The fourth decimal of that
  margin is not determined at the accuracy of the extrapolation, so the paper says it "exceeds 0.019".
- The random-polytope margins, 0.1286–0.1733, are quoted as "between 0.12 and 0.18". A1's proposed "0.13 and 0.17" does not
  enclose them.

**Statistics.**
- The largest deficit ratio is 0.69119 (octahedron), quoted as 0.691, so c₃ ≈ 0.69.
- The largest exponent is 0.63507 (octahedron), quoted as 0.635.
- Bias of the old grid method: from +0.00136 (prism) to +0.00821 (octahedron) for the polytopes, quoted as "1.3·10⁻³ to
  8.3·10⁻³"; from +8.5·10⁻⁵ (ℓ₃) to +6.6·10⁻⁴ (ℓ₁.₂) for the other five bodies, quoted as "8·10⁻⁵ to 7·10⁻⁴".
- The new ball control, 4·10⁻⁶, is A1's (`polytope3d_check.txt`: 0.9999967 at N = 8·10⁵).

**Superseded outputs.** §7 (l. 496) states which outputs the new values replace. The files themselves are unchanged.
- `santalo_3d.txt` and `santalo_3d.json`: the values for the 15 bodies. The ball and ellipsoid controls stay, as controls of
  the old method.
- `deficit_ratio_check.txt`: line 7.
- `writer_checks.txt`: lines 14, 15, 18–27 and 32.

**Mechanism.** A1's F8 text and the docstring of `polytope3d_all.py` speak of "ridges" of IK over the great circles v^⊥. The
paper does not use that description:
- Across v^⊥ the section function is C¹, since a vertex crossing contributes a term of order t₊².
- By Lemma 2.2 the kinks are at the directions u with an edge in u^⊥. A1's samples of the circle intersections include these
  directions, so A1's values are unaffected.

The paper uses A2's description, conical points of IK.

### Least-squares restarts (A1 F9, A2 F10)

| statement in §5.3 (l. 451) | value | source |
|---|---|---|
| n = 3: a restart from the end point reaches the ball | after 57 evaluations, residual 2.2·10⁻¹⁶ | both audits (the original record says 64) |
| n = 4: single runs of 3000 and 6000 further evaluations | 5.936·10⁻³ and 5.418·10⁻³ | A1 (equal to the original record) and A2 |
| n = 4: a restart with 600 evaluations | 7.549·10⁻³ | both audits |
| n = 4: a second restart, from that point | the ball after 47 evaluations (1.1·10⁻¹⁶) | A2 |
| T from the bodies of both end points, 40 steps | 3.360·10⁻⁸ (n = 3) and 8.861·10⁻¹² (n = 4) | A2; A1 has 3.696·10⁻⁵ after 10 steps for n = 4 |

The v1 reading "local minimum" is removed: "So neither run stopped at a local minimum of the penalized problem."

### Proposition D literature (A1 F10, A2 F5, A2 F8)

- **ANRY21 §9**, read in the arXiv source (`BP58-arxiv.tex`, l. 892–916). The operator is
  𝔐Z_m = −(n−1)𝓡Z_m = −(n−1)(−1)^{m/2}·1·3⋯(m−1)/((n−1)(n+1)⋯(n+m−3))·Z_m for even m ≥ 4, and 0 otherwise; it is shown to be
  "a strong contraction". This is the paper's formula for (n−1)λ_k, with the opposite sign.
- **Spe26**, checked by the writer on arXiv.
  - Title as in the bibitem.
  - Theorem 1.2: the linearization of I at the ball multiplies degree-d harmonics by (n−1)μ_d, with (n−1)μ₄ = 3/(n+1). The
    multipliers σ_d of I² decrease strictly for d ≥ 4, and the gap is (n−2)(n+4)/(n+1)².
  - Corollary 1.5: in an H^s-neighbourhood of the ball the non-ellipsoidal part contracts with ratio at most 3/(n+1) + o(1) per
    application of I.
  - It is cited neutrally as a preprint. Both audits report that it does not treat the volume product.
- **Placement.**
  - l. 82: the known results.
  - l. 152: the credit, and the sentence that the second-order expansion is new.
  - l. 154: the novelty list and the search list.
  - l. 430: "see also" in the proof of Proposition D.
  - l. 448: the rate in §5.2.
  - l. 460: Proposition D as an upper bound.
  - l. 549: the bibitem.

### Optional suggestions

Applied:
- **A1 S1 = A2 S4** (abstract, l. 50): "… with a real-analytic meridian is an ellipsoid; so is one whose meridian is a Radon
  curve". The Radon case has its own proof.
- **A1 S2** (§5.6, l. 466): "with u normal to the plane through the origin and an edge, so that the edge lies in u^⊥".
- **A1 S5, applied in §7 instead of the script** (l. 496): §7 says that the error estimate in the docstring of `santalo_3d.py`
  does not hold for polytopes. The original script stays byte-identical.
- **A1 S6** (§5.3, l. 451): "a penalty for h″+h < 0 at 400 points". Verified in `newton_rev.py`, where `a2 = np.linspace(0,
  np.pi/2, 400)`.
- **A2 S1**: merged into A1 F2.
- **A2 S2** (l. 58): "(equation tag renamed)". Verified in `BP58-arxiv.tex` (l. 314–322): the quoted problem contains no
  reference, and its equation label `as1` becomes (BP5).
- **A2 S3** (l. 74): the opening words "Lastly, it is worthwhile mentioning", verified by the writer in the arXiv HTML of MSY25
  (§9.2).
- **A2 S5**: merged into A1 F6.
- **A2 S7** (Corollary 2.7(b), l. 226): one w with F(B, w) a point, which exists for almost every w by almost-everywhere
  differentiability and [Sch14, Corollary 1.7.3]. The same claim was adjusted in 2.7(c) ("a unit vector w ∈ H chosen as in
  (b)") and in Remark 2.8 ("as in the proof of Corollary 2.7(b)").
- **A2 S8** (§6, l. 474): the linearized Lemma F is now proved by the multipliers: f + (n−1)𝓡f = const multiplies degree k by
  1 + (n−1)λ_k, which vanishes only for k = 2. The unproved clause "Its smooth solutions are analytic" is removed. The remark
  that the Taylor recursion of the ODE system terminates after the quadratic term is kept; A1 S4 derived that recursion.
- **A2 S9** (§6, l. 476): "is stated for n ≥ 4 and fails in general for n = 3 [AK15, Remark 3.6]". This uses the journal
  numbering from A1's reading; A2 gave the arXiv "Remark 1".
- **A2 S10** (§5.5, l. 463): "Numerically, the answer is also negative for convex bodies of revolution close to the ball."

Skipped:
- **A1 S3 = A2 S6** (a reference for "the ℓ_{3/2}-ball in ℝ³ is not a zonoid"): no locator could be checked against a source
  here, and A1's "[Sch14, §3.5 and its notes]" is unverified. The example stays as stated.
- **A1 S4** (the explicit Taylor recursion for the linearized Lemma F): superseded by the multiplier proof of A2 S8.
- **A1 S5 in the script itself**: it was applied in §7 instead (above), so that the original script stays unchanged.

The writer also added one provenance sentence to §1.4 (l. 156): two further audits of a first version led to the corrected
ℝ³ values, the citation corrections and the reproduced restarts, and their scripts are in §7.

### Files copied into `code/`

The 13 files were copied with `cp -p`, unchanged. Their labels in §7 are "(paper audit 1)" and "(paper audit 2)".

| file | origin | md5 |
|---|---|---|
| `polytope3d_check.py` | `code_audit1/` | `71f4655f7dfad5807cb200cf05c4860f` |
| `polytope3d_check.txt` | `code_audit1/` | `ae80a7440329dfa9c4f19e7c60300faf` |
| `polytope3d_all.py` | `code_audit1/` | `1e12ebb19435a5be1d3727d1b6ced199` |
| `polytope3d_all.txt` | `code_audit1/` | `3f673aa88d1c649b8d92dd425193a267` |
| `smooth3d_check.py` | `code_audit1/` | `1e71146b263f4d2cec0624009f22a965` |
| `smooth3d_check.txt` | `code_audit1/` | `e024a36bc6eea671f58f4c25135bf5ec` |
| `ls_followup_check.py` | `code_audit1/` | `70b37378533c2fa3be5d10bb04d29d7d` |
| `ls_followup_check.txt` | `code_audit1/` | `9e3602d6e0b83f77000b36e0100c7a78` |
| `santalo3d_polytopes.py` | `code_audit2/` | `097b78acde43ffed2025edf3768a4732` |
| `santalo3d_polytopes.txt` | `code_audit2/` | `8975a74bde919760af186231ffa1f807` |
| `santalo3d_polytopes_fine_random_polytope_1.txt` | `code_audit2/` | `d6aa9df39a6c768f4d673cc69f5cd466` |
| `ls_restart.py` | `code_audit2/` | `5a46a0d2de038fb48fd223ce712cf7a5` |
| `ls_restart.txt` | `code_audit2/` | `b6f01037b5095e3ee3805aee0418d554` |

- **Rerun from inside `code/`.** The writer reran all six scripts in a copy of `code/` with the 13 files added
  (`/tmp/bp5-r1-run/code`), single-threaded, six in parallel. `santalo3d_polytopes.py` was run twice: without arguments, and
  with `fine random_polytope_1 128 512`.
  - Wall times under that load: `polytope3d_check.py` 100 s, `smooth3d_check.py` 150 s, `santalo3d_polytopes.py` (both runs)
    157 s, `ls_restart.py` 372 s, `polytope3d_all.py` 404 s, `ls_followup_check.py` 413 s. So §7's "longest runs" sentence
    stands.
  - All outputs are byte-identical to the stored ones except `ls_restart.txt`, line 14: 8.860·10⁻¹² against the stored
    8.861·10⁻¹², the rounding-level difference A2 reported.
  - No bytecode was written.
- **Not copied:**
  - A1's `check_fixes`, `conjS_sample_check`, `propD_check` and `verify_numbers`;
  - A2's `kink_check`, `propD_check`, `santalo3d_refine*` and `santalo_check`.

  The paper quotes no number that only these files contain.

### For the confirmation round

1. **AK15 numbering.** The journal numbering "Theorem 3.5" and "Remark 3.6" comes from A1's reading of the published version,
   which the writer did not see. A2 quoted the arXiv numbering (Theorem 1, Remark 1).
2. **§5.3 merges both reproductions** (table above). The second run is now said not to have stopped at a local minimum, against
   A1's proposed wording.
3. **§5.4 rewrite.** Please check:
   - the attribution of the polytope values to both audits and of the other five bodies to A1;
   - "less than 1.5·10⁻⁴" and "agree to 10⁻⁵";
   - "exceeds 0.019";
   - the conical-point explanation, and that A1's "ridges" wording is not used.
4. **Writer-initiated changes:** the rounding at l. 445 and 458; "largest value 0.635"; the a.e. adjustment in Corollary 2.7(c)
   and Remark 2.8; the provenance sentence in §1.4.
5. **Spektor's statements and title** were checked on arXiv by the writer. The new §1.2 sentence says that the linearization of
   I multiplies even harmonics by (n−1)λ_k. This is the computation in the proof of Proposition D.

### Version 1 flagged items, updated

- Item 1 ("not seen by the writer").
  - AK15 is now cited in the journal numbering, from A1. KYZ11 Theorem 5 is in the arXiv numbering, verified by both audits.
  - The writer has now checked the MSY25 §9.2 sentence and Spe26 on arXiv.
- Item 2 (the KYZ11 arXiv number) is **resolved**. A1 checked the arXiv record and the DOI metadata: arXiv:1006.1546 is Kim,
  Yaskin and Zvavitch. The other attribution in `targets/intersection-twisted/audit_hostile.md` is wrong.
- Item 3 (the restart was not reproduced) is **resolved** by `ls_followup_check.py` and `ls_restart.py`.
- Item 7: c₃ ≈ 0.69, not 0.67.
- The record below refers to v1 line numbers and v1 locators. Where it differs from this section, this section applies.

---

## Version 1 record

Version 1 status (superseded): Version 1 (draft, 2026-12-10, 01:25 UTC). `main.tex` md5 `acb3b45dc8d9e1ca294b4bb3d2bbfc88`,
`main.pdf` md5 `f3bec709d01d1fe8ac8ea54cc48ab7b6`, 14 pp.

- Title: *The fifth Busemann–Petty problem: faces of solutions and bodies of revolution*
- Problem: N112, the fifth Busemann–Petty problem: if h_K(θ)·vol_{n−1}(K ∩ θ^⊥) is constant, must K be an ellipsoid?
  ([ANRY21, §1, Problem 5]; equivalently IK = CK°). **The problem is not solved** (verdict PARTIAL (modest) in `AUDIT.md`).
  **N113 (the eighth problem): no progress is claimed.** The relations in Remark 4.1 are labelled known in substance. The paper proves:
  - Theorem A (restated as Theorem 2.4): the kink-balance identity. Every face is a point or a translate of an explicit
    (n−1)-dimensional strictly convex zonoid, and a facet with normal u occurs iff σ_u{ω_u > 0} > 0.
  - Theorem B: for n ≥ 4, solutions that are bodies of revolution are strictly convex (Theorem A + [AK15, Theorem 1]).
  - Theorem C: bodies of revolution in R⁴.
    - (a), (b): the support-function expansions at the equatorial and polar normals, with curvature radii Z²/R and R²/Z at
      points where the meridian is twice differentiable.
    - (c): a meridian that is C^∞ near the pole and the equator has infinite-order contact with E_{R,Z} there.
    - (d): a real-analytic meridian gives E_{R,Z}. (e): a Radon meridian gives E_{R,Z}.
  - Proposition D, **[formal]**: the second-order expansion of Ψ(IK) − Ψ(K) at the ball has positive coefficients.
  - Conjecture S (Ψ(IK) ≥ Ψ(K)) is supported by **[numerical]** evidence: 271 computed cases, 266 of them distinct.
- Credited:
  - known: polytopes [Cam99, Zha99] and double cones [MM12, Theorem 8];
  - known in substance: cylinders (Brunn, Remark 2.8), "the equator is not a ridge" ([AK15, Theorem 1] + (1.1)), and Remark 4.1(a)–(c);
  - the Banach–Mazur question of §5.5 is from [KYZ11].
- Open (§6): Lemma F; n = 3 (a polar disc with an equatorial ridge); curvature for n ≥ 5; odd n and n ≥ 6; regularity
  (strict convexity and C¹) of general solutions; Conjecture S and its quantitative form; the problem itself.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The
  acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." It is the only place in `main.tex` and
  the PDF text where a company or product name appears; there are no affiliations, addresses or e-mail addresses.

## Sources (md5)

| source | md5 | use |
|---|---|---|
| `targets/busemann-petty-5-8/AUDIT.md` | `3e9b5399fa3fae5673dab6499fef48cb` | coordinator's verdict (N112 PARTIAL (modest); N113 no progress); list of fixes |
| `targets/busemann-petty-5-8/NOTE.md` | `fdcdd2f4bca637c4288fe391d94a4723` | problem, literature, results table, Lemma F |
| `targets/busemann-petty-5-8/constructor_A.md` | `a8cf70e6205359e1eedd20ff713304a2` | original write-up ("C" below) |
| `targets/busemann-petty-5-8/audit_hostile_A.md` | `912cb03fb34aeff130ba779da899d9d1` | hostile audit; every fix applied (table below) |
| `targets/busemann-petty-5-8/blind_reconstruction_A.md` | `a926475c32e722f482e89311296b7964` | blind reconstruction ("R" below); adopted arguments (below) |
| `targets/busemann-petty-5-8/blind_statements_A.md` | `18a098b5af7dfb4b7e59b2c7ff96b470` | statements R1–R6 given to the blind pass |
| `problems/N112-the-fifth-busemann-petty-problem/problem.tex` | `586b8bb5f26369656c822f512520e169` | problem source; MSY quotation (§1.1); bibliographic data |
| `data/src/P130/BP58-arxiv.tex` | `b238a3e28ad1a0e0e7bdf381b474c22d` | ANRY21 arXiv source: Problem 5 quotation, (1.1), [ANRY21, Theorem 1]; Bir35, FNRZ11 data |
| `paper/projection-body-fixed-points/STATUS.md` | `a1eb5d548eb0baf9c03470e2a3e6dd02` | house style (this file) |
| `paper/projection-body-fixed-points/main.tex` | `5551037452e18bcca0cd0db5039bd6e1` | house style |
| `paper/central-section-perimeters/main.tex` | `3df6f5019e1f845581e63ec0bb321f58` | house style |
| `code_A/`, `code_hostile_A/`, `code_blind_A/` | per file, see Code | scripts copied into `code/` |

Bibliographic data (20 entries, all cited):
- from `problem.tex`: ANRY21, ANRY23, BP56, Day47, Lut93 and MSY25;
- from the hostile audit: AK15, Cam99, MM12 and KYZ11 (KYZ11 without its arXiv number; see Flagged items);
- from the blind reconstruction: MdP14, Caf90a and Caf90b; from `constructor_A.md`: Zha99 and Pet85;
- from `BP58-arxiv.tex` (commented bibitems): Bir35 and FNRZ11 (FNRZ11 is also identical to the entry in other papers in `paper/`);
- as in other papers in `paper/`: Sch14, Gar26 and Bus49.
- Written from memory: the editors of ANRY23 (Koldobsky and Volberg), "Vol. A" in Lut93 and the proceedings title in Pet85.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `acb3b45dc8d9e1ca294b4bb3d2bbfc88` | amsart, house style, 546 lines |
| `main.pdf` | `f3bec709d01d1fe8ac8ea54cc48ab7b6` | **14 pages**, 434618 bytes |
| `STATUS.md` | | this file |
| `code/` | see "Code" | 15 Python scripts, 14 text outputs, 6 JSON outputs; no `.out`, no `__pycache__` |

- **Build.** pdfTeX (TeX Live, Debian), **four passes** in the scratch directory `/tmp/bp5-build`, each with exit code 0. Only
  `main.pdf` was copied back.
  - No LaTeX warnings, no undefined references or citations, no multiply defined labels.
  - **No overfull boxes** and no underfull boxes. All fonts are embedded.
  - pdfTeX writes a creation date into the PDF, so a rebuild changes the md5 of `main.pdf`.
- **PDF metadata.** Title "The fifth Busemann-Petty problem: faces of solutions and bodies of revolution", Author "Curated by
  Paata Ivanisvili". Creator, Producer, Subject and Keywords are empty.
- **Numbering.** Theorem-like environments share the equation counter within each section.
  - Theorems A, B, C and Proposition D carry letters. Conjecture S and Lemma F ("open") are unnumbered.
  - (BP5) is a tagged display.

## Contents and numbering map

Paper ↔ original write-up (`constructor_A.md`, "C") ↔ blind reconstruction ("R") ↔ hostile verdict.

| paper | content | C | R | hostile verdict | status in paper |
|---|---|---|---|---|---|
| (BP5), (1.1) | problem; IK = CK° | NOTE §1 | — | — | quoted from [ANRY21, §1, §2] |
| Thm A = Thm 2.4, (1.2), (1.3) | kink-balance identity; faces are points or translates of strictly convex zonoids | Thm 1.2 | R1 | VALID WITH FIXES (M1) | new as far as we can tell |
| Lemma 2.2, (2.1), (2.3) | one-sided derivatives of the section function | Lemma 1.1 | R1 (map φ_t adopted) | VALID | elementary; new as far as we can tell |
| Rem. 2.5 | cube | Rem. 1.3 | — | VALID | closed form checked by the writer |
| Cor. 2.6 | no faces of dimension 1, …, n−2; non-exposed faces | Thm 1.2(ii) | R1 | M1 applied | new as far as we can tell |
| Cor. 2.7 | exclusions (a)–(e) | Cor. 1.4, Rem. 2.5 | R1 (polytopes) | VALID; credit S1, S2; (d) from M7 | (a) [Cam99, Zha99]; (b) [MM12, Thm 8]; (c) known in substance; ‡ proofs of (b), (c) via Thm A |
| Rem. 2.8 | Brunn argument for cylinders | — | — | S2 | known in substance |
| Cor. 2.9 | C¹ ⇒ strictly convex; strictly convex ⇒ ω_u = 0 a.e. | Cor. 1.5 | R1 | VALID; Mo2 | elementary proof added |
| Cor. 2.10 | revolution: only polar facets; polar facet ⟺ equatorial ridge; r_F = (4/π) Z tan ν₀ (n = 3) | Cor. 1.6 (n = 3) | — | VALID WITH FIXES (M3); general n from S3 | new as far as we can tell |
| Rem. 2.11 | what Thm A leaves for n = 3 | Cor. 1.6 text | — | M7 | "one scalar condition" |
| Lemma 3.1, (3.2), (3.3) | section function; Volterra form; formal n ↓ 2 limit | Lemma 3.1, (3.1) | R3 (n = 4) | VALID | standard computation; n ↓ 2 remark formal |
| Lemma 3.4 | Birkhoff-conjugate pairing | Lemma 3.2 | — | VALID | new as far as we can tell |
| Lemma 3.5, (3.6) | even dimensions: local form | Lemma 3.3 | — | VALID | new as far as we can tell |
| Prop. 3.7 | endpoint identities | Prop. 3.4 | R3 (n = 4) | VALID | new as far as we can tell |
| Thm B, §3.2 | strict convexity, n ≥ 4 | Thm 3.5(b) (n = 4 only) | R3 (n = 4) | VALID; S3 | Thm A + [AK15]; key step known in substance |
| Lemma 3.8, (3.9) | R⁴ reduction HG = ZR³s; no ridge | Thm 3.5, (3.2) | R3 | VALID | |
| Lemma 3.10 | curvature from the support function (flat point allowed) | — | R3 (the κ > 0 / κ = 0 argument) | M2 | R's argument, stated as a lemma |
| Thm C(a), (b) | curvature radii Z²/R and R²/Z | Thm 3.5(a), (c) | R3 | VALID; (c) VALID WITH FIXES (M2) | new; R's proofs adopted |
| Lemmas 3.11, 3.12 | jet structure; relations (i)_k, (ii)_k | Thm 3.6 proof | R4 | VALID WITH FIXES | form from R; support coefficients affine only for k ≥ 2 |
| Thm C(c), (d) | infinite-order contact; analytic case | Thm 3.6 | R4 | VALID WITH FIXES (M2) | positive-curvature hypothesis dropped (R) |
| Thm C(e) | Radon meridians | Prop. 3.8 | R5 | VALID | R's proof adopted |
| Rem. 3.13 | why the method stops | Rem. 3.7; "Why only n = 4" | — | no claim | item (2) is a formal count, stated as such |
| Prop. D, §4 | second-order expansion of Ψ | Prop. 2.7 | R6 | VALID WITH FIXES (M4) | **[formal]**; new as far as we can tell |
| Conj. S, §4 | Santaló monotonicity of I; consequences | Conj. S | — | correctly labelled; M5 | conjecture |
| Rem. 4.1 | (a) BP8 regularity, (b) BP5 + BP8, (c) K and K° both BP5 | Prop. 2.1, 2.2, Cor. 2.3, 2.4 | R2 | VALID; Mo3 | known in substance; no progress on BP8 |
| §5.1–5.4 | model, iteration, least squares, volume product | §4 | — | VALID WITH FIXES (M6) | **[numerical]** |
| §5.5 | Banach–Mazur distance | Prop. 2.6 | — | VALID as labelled; Mo1 | **[numerical]**; question from [KYZ11] |
| §5.6 | checks of the proofs | — | R1, R3, R4, R6 scripts | hostile scripts | **[numerical]** / exact computer algebra |
| Lemma F, §6 | flat perturbations in R⁴ | Lemma F (§6) | — | — | **open**; linearized version from C §3, checked by the hostile |
| §7 | computations | — | — | — | file list |

## Hostile fixes (`audit_hostile_A.md`)

Line numbers refer to `main.tex` (546 lines).

| fix | item | where applied |
|---|---|---|
| S1 | polytopes known for all n ≥ 3: Campi (n = 3), Zhang (n ≥ 4) | abstract (l. 50); §1.2 (l. 84); §1.4 (l. 152); Cor. 2.7(a) (l. 217); bib Cam99 |
| S2 | double cones known [MM12, Thm 8]; cylinders known in substance (Brunn) | abstract; §1.2 (l. 84); §1.4 (l. 152); Cor. 2.7(b), (c) (ll. 218–219); Rem. 2.8 (l. 230), with [MM12, Theorem 3] and [MM12, inequality (3)] |
| S3 | strict convexity for all n ≥ 4 via Thm A + [AK15, Thm 1]; "equator not a ridge" known in substance | abstract; §1.2 (l. 86); Thm B (l. 114); §1.4 (ll. 152, 154); §3.2 (l. 324); §6 "Dimension three" (l. 472) |
| Mo1 | Banach–Mazur question from [KYZ11], with their Thm 5 | §1.4 (l. 152); §5.5 (l. 459) |
| Mo2 | elementary proof of C¹ ⇒ strictly convex | Cor. 2.9 proof (l. 238) |
| Mo3 | Cor. 2.4 of C known in substance (the MSY Cor. 1.2 step) | Rem. 4.1(c) (l. 438), with "see also [Gar26, Problem 8.7]" (the hostile read Gar26 in full) |
| M1 | non-exposed faces | Cor. 2.6 proof (l. 211) |
| M2 | possible flat point at the pole | Lemma 3.10 (l. 343); proof of Thm C(b) (l. 364); proof of Thm C(c) uses (a), (b) for positive curvature (l. 367) |
| M3 | face classification for bodies of revolution | Cor. 2.10 proof (l. 248): countably many facets, then rotation invariance |
| M4 | Prop. D is a formal second-order expansion, not local monotonicity | Prop. D tagged [formal], with the explanation after it (ll. 135–144); §4 title |
| M5 | Conjecture S ⇒ MSY only for origin-symmetric convex bodies | §1.3 (l. 148); §4 (l. 435) |
| M6 | c₃ ≈ 0.67 (deficit ratio), not 0.62 (which is the exponent q) | §5.4 (l. 456): 0.670 (octahedron), 0.601, 0.392, 0.282, 0.216 for revolution, q ≤ 0.613 |
| M7 | "one scalar relation"; facets are translates of zonoids; ℓ_{3/2} facet excluded for n = 4 | Rem. 2.11 (l. 256); Thm A (l. 95) and l. 112; Cor. 2.7(d) (l. 220) |

Blind items adopted (all named in §1.4):
- the map φ_t(y) = y − t⟨y,w⟩u in the proof of Lemma 2.2;
- the proofs of Theorem C(a), (b): no smoothness is needed for the expansion in (a), a flat point is allowed in (b), and "twice
  differentiable at a point" replaces C²;
- the positive-curvature hypothesis of C's Theorem 3.6 is redundant;
- the form of the jet recursion (Lemmas 3.11, 3.12) and its exact computer-algebra check (`r4_jets.py`);
- the proof of Theorem C(e);
- the regularity-free Petty theorem [MdP14, Theorem 1.1], and Caffarelli's results in the form stated in [MdP14] (Remark 4.1(a), (b)).

## Writer's checks and corrections

- Re-derived by the writer:
  - Lemma 2.2, Theorem 2.4, Corollaries 2.6, 2.7 (including both ‡ proofs) and 2.10 (including r_F);
  - Lemmas 3.1, 3.5 and 3.8, Theorem C(a)–(e), and Proposition D.
- `writer_checks.py` checks, in closed form:
  - c_n;
  - (3.9) and Theorem C(a) for the ellipse (H·G − ZR³s = 0);
  - the multipliers λ_k;
  - Remark 2.5 and the radius in Corollary 2.10.

  It also extracts every summary number of §§5.2–5.5 from the JSON files.
- The closed form A(θ_t) = (4 − |ε|)√(2 + ε²) of Remark 2.5 also matches exact convex-hull section areas of the cube at
  t = 0, ±0.05, 0.2, −0.3 and 0.5, to about 10⁻¹⁵. This was a one-off check outside the repository, so the paper says "small |t|".
- Lemma 3.11: the support-function Taylor coefficients are affine in a_k only for k ≥ 2, because the k = 1 dependence goes
  through r_e = −1/(2a₁). The lemma is stated that way, and the k = 1 values come from Theorem C(a), (b).
- Numbers in the sources corrected in the paper (§5.4, §5.2):
  - C §4.3 reports "Ψ(IK) > Ψ(K) in all 256 bodies-of-revolution cases; the smallest margin is 7.1·10⁻⁶". The value 7.1·10⁻⁶ is
    the minimum within `santalo_random` only. Over all 256 cases the minimum is **3.8·10⁻⁷**, for the band ε = 2·10⁻⁴, w = 0.08
    in R³ from `lyapunov_test`, whose own deficit is 4.5·10⁻⁷.
  - "271/271" counts the cylinder and the double cone in R³ and R⁴ twice: they appear in both `lyapunov_test` and
    `santalo_random`, with identical values. It also counts the R³ cylinder in both codes. So there are 252 distinct
    bodies-of-revolution cases and **266 distinct pairs of a body and a dimension**; the paper gives both counts.
  - `code_A/README.md` says "every iterate is convex to 10⁻⁸". The stored data show that the discrete test passes after 5 and
    after 40 steps in all 30 runs. At step 0 it fails for seven starting bodies in each dimension, among them the non-convex
    bump. The paper says this.

## Code (`code/`; rerun for this paper)

Every script was rerun single-threaded in `/tmp/bp5-run`. The longest were `r4_jets.py` (about 11 min) and `rev_iterate.py`
(about 10 min). Every output that existed before is byte-identical to the stored one in `code_A/`, `code_hostile_A/` or
`code_blind_A/`, with one exception: `lyapunov_test.json`, where two numbers differ by at most 3.7·10⁻¹⁶ relative. The rerun
copy is the one included. `test_rev.txt` (the printed output of `test_rev.py`) and `writer_checks.txt` are new.

| script (source) | md5 | output (md5) |
|---|---|---|
| `rev_tools.py` (C; module, no output) | `71e8cb8f57bbe1e21e7ca9cb51f3d5b6` | — |
| `test_rev.py` (C) | `1a7092b7f151c38803b78275ae90755c` | `test_rev.json` (`c217b93dc4d491edba123f1546fc4374`), `test_rev.txt` (`cc25351fdffd430ae7ae8b3b7957613f`) |
| `rev_iterate.py` (C) | `ff7b1c77e9c88ada3506d2575ed7d1b0` | `rev_iterate_3_4.txt` (`32b1d06b594cbafad241e240756eaad1`), `rev_iterate_3.0_4.0.json` (`67e254b32fa2bcb5fe71eb3291e69bb4`) |
| `newton_rev.py` (C) | `fe9ed43460cefa7f59072d60d2b4286f` | `newton_rev.txt` (`f3c561fc16fe8426ae8219f8ec27b120`), `newton_rev.json` (`20c095d87b018e3f71d028bb9e056d77`) |
| `lyapunov_test.py` (C) | `a7c1c217bc5644b9dc1c1596a51dc143` | `lyapunov_test.txt` (`b198f2a5a2c3fa40ce0e241ce5fe6275`), `lyapunov_test.json` (`da58934748d9d6d7ae1cf391abb3dd3a`; rerun) |
| `santalo_random.py` (C) | `f219a7ff44f62e4f20a339d47ca2676c` | `santalo_random.txt` (`cf1034cf681c552d1d7ec865dff46c36`), `santalo_random.json` (`6efb6deebacb25e7729143e44d6fc77e`) |
| `santalo_3d.py` (C) | `508bcf6264bda2b298b0c51c94a12b25` | `santalo_3d.txt` (`05d2259d3405f91ba5feece62d797f0c`), `santalo_3d.json` (`4ee9401c2119cf08a5328180924dc194`) |
| `kink_formula_check.py` (hostile) | `acca839e8c92740c7a7e583311262bdf` | `kink_formula_check.txt` (`4acbc1fa768f00bfa3fd4d8d597db6cf`) |
| `jet_recursion_check.py` (hostile) | `60166e2aeaa40e16c826e472916f6b90` | `jet_recursion_check.txt` (`3409d05480657f667a708bd1c5a3ef38`) |
| `deficit_ratio_check.py` (hostile; one line changed: reads the JSON files from its own directory instead of `../code_A/`) | `370301e649e22933248d8a49d871a980` | `deficit_ratio_check.txt` (`75aa22b7a8efc3b9e0ac674f333f9cf6`) |
| `r1_check.py` (blind) | `45bcbcdf91a9f5aeb46f3f80acfad3ab` | `r1_check.txt` (`c7ded3b66948096eea0eb8e4950abee1`) |
| `r3_reduction_check.py` (blind) | `b2ec073332b702fcc1da2e6bbd92bab5` | `r3_reduction_check.txt` (`7c9b0730cf213cf1ac61c9bfe1c24446`) |
| `r4_jets.py` (blind) | `221bd8cee08b602d420b23802d8dbff1` | `r4_jets.txt` (`f44dbd22d8cd7f4d79c8f746f2140b4e`) |
| `r6_check.py` (blind) | `91e45cafded002c9032cb51026f8c79b` | `r6_check.txt` (`e03c7b5098b2b56c34dafdbee5cf71ba`) |
| `writer_checks.py` (this paper) | `4987fd34c26ba3019d02161b18dc4fa0` | `writer_checks.txt` (`8f220b91a5a68038aeff45fe6ad3f3c8`) |

Not copied:
- `code_A/README.md`, superseded by the corrections above;
- `code_A/newton_rev_restart.txt`, which has no script;
- the hostile's rerun directory `code_hostile_A/rerun_A/`.

## Flagged items

1. **Not seen by the writer.** These are cited as quoted or described by the audits or the sources:
   - AK15 (Theorem 1), MM12 (Theorems 3 and 8, inequality (3)), Cam99 (abstract), Zha99, KYZ11 (Theorem 5) and Gar26
     (Problem 8.7);
   - MdP14 (Theorem 1.1 and its use of Caffarelli), Pet85, Caf90a and Caf90b;
   - MSY25: Theorem 1.1 and Corollary 1.2, and the §9.2 quotation, which is taken from `problem.tex`;
   - FNRZ11, Bus49, Lut93, Day47, Bir35, BP56 and ANRY23.

   ANRY21 was read in its arXiv source. The Sch14 locators (Theorem 1.7.2, Corollary 1.7.3) are standard and are used the same way
   in other papers in `paper/`.
2. **KYZ11 arXiv number.** The hostile audit gives arXiv:1006.1546, but `targets/intersection-twisted/audit_hostile.md` (l. 418)
   attributes the same number to Koldobsky–Yaskin–Zymonopoulou. The bibitem therefore has no arXiv number.
3. **Least-squares restart not reproduced.** The follow-up computation for the two stalled runs (`code_A/newton_rev_restart.txt`:
   one run reaches the ball after a restart, the other stalls at residual 8.1·10⁻³ and its convex body is iterated to the ball
   by T) has no stored script. It was not rerun and is not included; §5.3 says so.
4. **Source numbers corrected:** the smallest margin (3.8·10⁻⁷, not 7.1·10⁻⁶), the 266 distinct cases among the 271, and the
   convexity test at step 0 (details above).
5. **Hostile S3, wrong parenthetical (not used).** The hostile writes that in R³, I(cylinder) "has a cylindrical equatorial band",
   citing the closed form 1/cos α.
   - That closed form holds for normals within π/4 of the axis, so it describes a **polar facet** of I(cylinder).
   - Near the equator, A(α) sin α < 4 = A(π/2) for α < π/2, so there is no band.
   - The paper does not repeat the claim. The n = 3 case is open either way.
6. **‡ items** (written for the paper; checked by the writer only): the proofs of Corollary 2.7(b) (double cones: the face
   [p, b]) and 2.7(c) (oblique cylinders: the face b + [−v, v]) via Theorem A. Both statements are also known (S2).
7. **Numerical only:**
   - Conjecture S in 271 cases (266 distinct);
   - the iteration and least-squares searches find only the ball;
   - the Banach–Mazur counterexample near the ball (§5.5);
   - c₃ ≈ 0.67 and the other deficit ratios.
8. **Formal only:**
   - Proposition D;
   - the n ↓ 2 limit after (3.3);
   - Remark 3.13(2), a count that is not written out.
9. **Open:**
   - Lemma F;
   - n = 3 (a polar disc with an equatorial ridge);
   - curvature for n ≥ 5;
   - odd n and n ≥ 6;
   - strict convexity and C¹ regularity of general solutions;
   - Conjecture S and its quantitative form;
   - the fifth problem itself.

## Page count (version 1)

14 pages (`main.pdf`, md5 `f3bec709d01d1fe8ac8ea54cc48ab7b6`; `main.tex` md5 `acb3b45dc8d9e1ca294b4bb3d2bbfc88`). Revision 1: 15 pages
(`main.pdf` md5 `33a229b224bec8450d7304aa04eba0ce`; `main.tex` md5 `911fa3274be5d995b36e42207f362549`).
