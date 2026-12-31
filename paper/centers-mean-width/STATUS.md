Curated by Paata Ivanisvili

**31 December 2026, 14:25 PT: outdated status sentence corrected; the paper stays FINAL.** Section "Open problems", item 4: for the Steiner point and the incentre the sharp constants relative to the diameter and the circumradius are known for every d ≥ 3 since 30 December (`paper/centres-higher-dimensions`, Theorem 5, for d ≤ 7; `paper/centres-two-distances`, Theorem 1, for all d); a reference to the tables on the sheet N121. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 fe39a72b692a279abccec549297723b6, `main.pdf` md5 c5f67335410703ad0af4a221895a7003, 19 pages. Old and new text: `REVISIONS.md`.

**29 December 2026, 15:35 PT: outdated status sentence corrected.** Section "Open problems", item 3 (sharp constants for |s(K)−c(K)| relative to the mean width, the diameter and the circumradius): one sentence says that the question is answered for the mean width in every dimension and for the diameter and the circumradius if d = 2 (Theorem 6 of `paper/centres-of-convex-bodies`, version 2, paper audit pending). No theorem, proof or number of a statement changed; not read by the paper auditors. The paper stays FINAL. `main.tex` md5 a82eefe7efd94de308c0e1b259ccd4bf, `main.pdf` md5 6c59da11a6b20ee25f751aaa4f33de8a, 19 pages. Old and new text: `REVISIONS.md`.

**22 December 2026, 22:48 PT: outdated status sentences corrected.** Bibliography item [N121]: the sheet has only the ideas of the proofs of (1) and (2); the complete proofs are in `targets/centroid-circumcentre-2`, as the next sentence of the item says. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 0b02b39e02923c4d57594c425f0795bf, `main.pdf` md5 ac5cbb91c3b2b6edc7ed6bd139dab556, 19 pages. Old and new text: `REVISIONS.md`.

**22 December 2026, 15:15 PT: outdated status sentences corrected.** Section "Open problems", item 4 (answered in part); one reference. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 993c16e728221694e1e6c924ecca4d75, `main.pdf` md5 88dbead7c4c8732dbfd448d8ed8828fc, 19 pages (other md5 sums in this file are older).

## Version 1.2 (06:04 PT, 22 December 2026): dated note, two open questions of the paper are answered; the paper stays FINAL

(1) Problem 6.4 (the "missing lemma") has a positive answer for every d ≥ 3. So the sharp constant for the Steiner point and the boundary centroid relative to the directional width is B_d = (2d−3)/(2d−2) for every d ≥ 2, not attained. (2) The inequality |⟨c(∂K) − c(K), u⟩| ≤ D_d w_K(u) has a complete proof that does not quote the preprint arXiv:2611.11635 (same route), so the statements marked "conditional on (H_d)" or "(H'_d)", in particular M_d = D_d/γ_d for the mean width, hold without the condition. Source: `targets/centroid-circumcentre-2/` (`AUDIT.md`, `constructor_A.md`, `blind_reconstruction_A.md`: hostile audit and blind reconstruction positive), sheet N121, Theorems E and F.
Changed: version line; one sentence at the end of the abstract; a dated note at the end of the introduction with the statements and the idea of the proof of (1); short pointers to it in Sections 1.4, 1.6, 6.3 and 9 (items 1 and 2); one reference (sheet N121 and the target folder); the later references are renumbered.
No theorem, proof or number of a statement changed. The author line and the acknowledgment are unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** The list of claims further below describes Version 1; read "conditional" and "open" there with this note. Exact old and new text: `REVISIONS.md`, section "Version 1.2".
19 pages. `main.tex` md5 `3fcf66e0acf59e961b29fe901839564f`, `main.pdf` md5 `d4d4e24175d14926f37f7c6363c55f6f`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1.1, the text before: `main.tex` md5 `99afa3cab0278987a15696838fe83eb1`, `main.pdf` md5 `45cade5eb66dfd5b483b0d519b48fdeb`; its record follows.

## Version 1.1 (00:57 PT, 22 December 2026): one credit added (Dutkevich, 1976); the paper stays FINAL

The sharp planar bound for the distance between the centroid and the circumcentre in terms of the circumradius was proved by Yu. G. Dutkevich in 1976 (Theorem 1), before Scott (1989). The introduction, after the quotation from Myroshnychenko, Ryabogin, Tatarko and Yaskin, and item 4 of the open problems now say so. One reference added; the later references are renumbered.
No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
18 pages. `main.tex` md5 `99afa3cab0278987a15696838fe83eb1`, `main.pdf` md5 `45cade5eb66dfd5b483b0d519b48fdeb`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1, the text before: `main.tex` md5 `9533aa7797033bf5b4ed049f94cb81bc`, `main.pdf` md5 `d36da2c1c73c5c8b0f3c8ac5d0af05c8`; its record follows. The paper stays FINAL.

# Status — paper/centers-mean-width

- Target: centers-mean-width (catalogue P139-Q3; problem N121,
  `problems/N121-other-size-functionals-and-other-pairs-of-center/problem.tex`). Source: F. Nazarov, D. Ryabogin and V. Yaskin,
  *On the maximal distance between the centers of mass of a planar convex body and its boundary*, Discrete Comput. Geom. 73
  (2025), 1016–1036, arXiv:2305.15646. §1.1 of the paper quotes verbatim from `data/src/P139/Paper.tex`:
  - lines 70 and 72 (§1, p. 1): the question "How far apart can the centers of mass … be relative to some natural linear size", and
    its context;
  - lines 706–707 ("Concluding remarks", §7, p. 18 of the arXiv version): "One can also consider other pairs of distinguished
    points and other notions of 'linear size' …".
- Answer, with the scope of `targets/centers-mean-width/AUDIT.md` ("Coordinator's conclusion", 2026-12-07 09:48 PT): **PARTIAL**.
  - Steiner point s and centroid c: |⟨s(K) − c(K), u⟩| < ((d−1)/d) w_K(u) for every d ≥ 2, sharp (thin wedges), not attained.
    Refined form for normalized bodies (⟨K, e₁⟩ = [0,1]):
    - s₁ ≤ (1+T)/2, strict if T > 0, where T is the supremum of the *smallest* maximizers of the cross-section widths;
    - c₁ ≥ τ/d for *every* maximizer τ, hence c₁ ≥ T⁺/d ≥ T/d.
    - T is defined with widths, not support functions (Remark 4.4(a): with support functions the centroid half fails for oblique
      cones).
  - Steiner point and boundary centroid:
    - B₂ = 1/2 (sharp, not attained);
    - (2d−3)/(2d−2) ≤ B_d ≤ 1 for d ≥ 3;
    - conditionally on MRTY Theorem 1.1, B_d ≤ (d−1)/d + D_d and B₃ ≤ 5/3 − √(2/3) = 0.8501701… (only "≤" for the supremum, fix F2);
    - B_d = (2d−3)/(2d−2) if the open Problem 6.4 (MLB) has a positive answer (a reduction, marked open).
  - Bodies of revolution: |⟨s − c, u⟩| < ½ w_K(u) for every direction u; the constant ½ is sharp for the direction of the axis (for u
    orthogonal to the axis the left side vanishes).
  - Mean width:
    - M_d ≥ D_d/γ_d unconditionally;
    - M_d = D_d/γ_d (strict, not attained): unconditional for d = 2 (π/12, from the refereed NRY), and conditional on MRTY Theorem 1.1
      (diameter form; arXiv v1 only, unrefereed) for d ≥ 3;
    - M₃ = 2 − (2/3)√6 = 0.3670068…, conditionally;
    - √d/6 < M_d < √(πd/2) unconditionally;
    - other size functionals (fix F1) and explicit families in ℝ³.
  - **Open:** B_d for d ≥ 3 (reduced to Problem 6.4), M_d for d ≥ 3 without MRTY, and other pairs and sizes (§9).
  - The abstract, §§1.4–1.6 and §9 all say this. Every statement that uses MRTY Theorem 1.1 for some d ≥ 3 carries
    "(Conditional on (H_d))" or "(Conditional on (H'_d))" in the statement itself: Theorem 1.2(iii), Theorem 1.4(ii), Proposition
    7.4(a),(b), the remarks after Theorems 1.2 and 1.4, and §9.
- Paper: `main.tex` / `main.pdf`, **18 pp.**, titled "The Steiner point, the centroid and the boundary centroid of a convex body:
  sharp width bounds".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with Creator
    and Producer empty.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography.
  - Sections:
    1. Introduction: question, notation, known results (Theorems A–C and the hypotheses (H_d), (H'_d)), main results (Theorems
       1.1–1.4), comments.
    2. Preliminaries.
    3. The Steiner point through cross-sections.
    4. Volumes of cross-sections and the centroid.
    5. Proof of Theorems 1.1 and 1.3.
    6. The Steiner point and the boundary centroid: the plane, d ≥ 3, the missing lemma.
    7. The mean width, other size functionals, explicit families in ℝ³.
    8. Numerical evidence.
    9. Open problems.

    The paper has 14 references.
- Written from `targets/centers-mean-width/`: `NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction_A.md`,
  `blind_reconstruction_B.md` and `AUDIT.md`. Also used: the problem file, the NRY TeX and the TeX of arXiv:2611.11635v1 (in /tmp).
  - Fixes applied:
    - F1 (Prop. 7.4(c)): the surface area appears only for d ≥ 3; the remark after Theorem 1.4 recalls the sharp perimeter bound of
      NRY for d = 2.
    - F2 (Theorem 1.2(iii)): the bound is strict for each body, but only "≤" is claimed for B_d; B₃ ≤ 0.8501701….
    - F3 (§8): the wedge values are 0.6666584, 0.6666658 and 0.7492384.
  - Steiner half:
    - Theorem 3.1 is the constructor's B1.
    - Lemma 3.3 and Proposition 3.4 are the constructor's Lemma B1'' + (P1), with T the supremum of the smallest maximizers.
  - Centroid half:
    - Lemma 4.1 is the constructor's B5. Corollary 4.2 and Proposition 4.3 are blind A's Lemma 2a and its Chebyshev step, valid for
      every maximizer.
  - Plane:
    - Lemma 6.1 is the constructor's Lemma B8, used both for d = 2 and in the reduction.
    - Lemma 6.2 is the constructor's (★), with a shorter proof.
  - Mean width: constructor A1–A5, checked against blind B's B1–B4.
- Not claimed:
  - whether B_d < (d−1)/d + D_d;
  - any value of B_d for d ≥ 3;
  - any answer to Problem 6.4;
  - an unconditional upper bound for M_d (d ≥ 3) better than d/((d+1)γ_d).

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md`: either "hostile + blind" or "hostile only" (the hostile
audit, `audit_hostile.md`). The codes B1–B8 and A1–A5 are those of `constructor_A.md`. "BEYOND" means beyond the verified list:
these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quotations (NRY §1, p. 1; §7, p. 18) | from the source (lines 70, 72, 706–707) |
| Thm A | NRY: in the plane, \|⟨c(∂Ω) − c(Ω), θ⟩\| ≤ w/6, ≤ diam/6, ≤ perimeter/12; all three constants are sharp (thin isosceles triangles) | KNOWN, refereed; checked in the TeX (lines 72–82, and §2 for the example) |
| (1.2), Thm B, (H_d), (H'_d) | D_d of MTY; MRTY Theorem 1.1 (width and diameter forms, optimality); its status: arXiv v1 of 8 Nov 2026, unrefereed, uses KLS localization | cited; checked in the TeX of arXiv:2611.11635v1 (Theorem 1.1, §1, §4) |
| Thm C | Minkowski–Radon: w/(d+1) ≤ ⟨c,u⟩ − min_K⟨x,u⟩ ≤ dw/(d+1). The proof, via Brunn–Minkowski, is in §7 | KNOWN (classical) |
| Lemmas 2.1–2.4, (2.1) | Equivariance under similarities. Steiner point = mean support point, with the polytope vertex formula. Concave functions. Cross-sections: continuity on (0,1), the Minkowski inclusion, a.e. differentiability, the polar formula | standard |
| Thm 3.1, Cor. 3.2 | s₁ = ∫∫Φ_d(G'_ω(t)) dt dσ_⊥(ω), with Φ_d(a) = W(π/2 + arctan a)/W(π); the planar form; triangle check | verified, hostile only (B1; the hostile audit checked it numerically to 7·10⁻¹⁴); NEW as far as we can tell |
| Lemma 3.3, Prop. 3.4 | Antipodal pairing; s₁ ≤ (1+T)/2, strict if T > 0, with T = sup of the smallest width maximizers; s₁ < 1 | verified (hostile: constructor Lemma B1'' + (P1); blind A Lemma 1 for the largest maximizers) |
| Remark 3.5 | Averaged form s₁ ≤ ½ + ½∫τ dσ_⊥; an example where this is much smaller than (1+T)/2 | BEYOND |
| Lemma 4.1, Cor. 4.2 | If w_L(ω) ≥ w_K(ω), then vol((1−λ)K + λL) ≥ (1−λ)^{n−1} vol K. Hence A(t)(τ−t)^{−(d−2)} is nondecreasing on [0,τ) for every maximizer τ | verified (hostile: B5; blind A Lemma 2a); new as far as we can tell; likely folklore |
| Prop. 4.3 | c₁ ≥ τ/d for every maximizer τ; c₁ ≥ T⁺/d ≥ T/d | verified (blind A Lemma 2a) |
| Remark 4.4 | (a) With support functions in place of widths, Prop. 4.3 fails (oblique cones). (b) c₁ ≥ T/2 fails for d ≥ 3 (wedges). (c) c₁ ≥ max{T⁺/d, 1/(d+1)} | (a) the coordinator's check of blind A §8.1; (b) follows from Lemma 5.1; (c) BEYOND (immediate) |
| Thm 1.1 (proof in §5) | \|⟨s − c, u⟩\| < ((d−1)/d) w_K(u); S_d = (d−1)/d, not attained; refined parts (a), (b) | verified, hostile + blind (B6; blind A, A2); NEW as far as we can tell |
| (5.1), Lemma 5.1, (5.2) | Wedges W_n = {\|y\| ≤ 1−t, \|z\| ≤ n² + nt}: T = 1, s₁ → 1, c₁ → 1/d; closed forms for d = 3 | limits verified (B3; blind A); the closed forms (5.2) BEYOND |
| Thm 1.3, Def. 5.2 | Bodies of revolution: \|⟨s − c, u⟩\| < ½ w_K(u) for every u; sharp for u along the axis (truncated cones F_n) | verified, hostile + blind (B4; blind A, A4); NEW as far as we can tell |
| Lemma 6.1 | Cutting at a level: ∫_{∂K}(x₁ − β) ≥ ∫_{∂Q}(x₁ − β), with Q = K ∩ {x₁ ≤ τ}; b₁ > 0 | verified, hostile only (constructor Lemma B8; for d = 2 also Thm B2, Step 3) |
| Lemma 6.2 | Planar chords: if the chord length f is nondecreasing, then ∫_{∂Q}(x₁ − ½) ≥ ∫t f'(t) dt ≥ 0 | statement verified (constructor (★), hostile: B2); this proof BEYOND (it replaces the Stieltjes integration by parts with a Chebyshev-type step) |
| Thm 1.2(i) | B₂ = ½, strict, not attained (trapezoids); b₁ ≥ T/2 in the plane | verified, hostile + blind (B2; blind A, A1); NEW as far as we can tell |
| (6.1), Prop. 6.3 | Wedges V_n = {\|y\| ≤ n(1−t), \|z\| ≤ n³ + n²t}: T = 1, s₁ → 1, b₁ → 1/(2(d−1)); hence B_d ≥ (2d−3)/(2d−2); closed forms for d = 3 | limits verified (B3; blind A, A3); the closed forms for d = 3 BEYOND |
| Thm 1.2(ii) | (2d−3)/(2d−2) ≤ B_d ≤ 1 for d ≥ 3 | verified, hostile + blind (B3 and the unconditional part of B7; blind A, A3) |
| Thm 1.2(iii) | **Conditional on (H_d):** \|⟨s − c(∂K), u⟩\| < ((d−1)/d + D_d) w_K(u); B_d ≤ (d−1)/d + D_d; B₃ ≤ 0.8501701… | verified, hostile only, with fix F2 (B7); conditional on MRTY Thm 1.1, width form |
| Remark after Thm 1.2 | The bound (iii) is ≥ 1 for d ≥ 6 (because D_d ≥ 1/6); numerically it is 0.9393… for d = 4 and 0.9923… for d = 5 | BEYOND (elementary; the values are numerical) |
| Problem 6.4, Prop. 6.5, Thm 1.2(iv) | MLB: does T = 1 imply b₁ ≥ 1/(2(d−1))? If so, then b₁ ≥ T/(2(d−1)) for all normalized bodies and B_d = (2d−3)/(2d−2), not attained | the reduction verified, hostile only (B8); MLB **open**; the reduction is NEW as far as we can tell |
| Text after Problem 6.4 | T = 1 if and only if, for all s < r < 1, some width of K_r exceeds the corresponding width of K_s | BEYOND (elementary; the constructor's (P2) in one direction) |
| Remark 6.6 | (a) MLB would be sharp (V_n). (b) Heuristic on the area density in ℝ^d. (c) Numerics | (a) from Prop. 6.3; (b) a heuristic only, not a claim; (c) numerical |
| Lemma 7.1, (7.1) | w̄(K) > γ_d diam K (strict); formula for γ_d; √(2/(πd)) < γ_d < 1/√d; γ_d√d → √(2/π) | the inequality is classical and verified (blind B, B1 = A1); the explicit bounds on γ_d BEYOND (standard) |
| Lemma 7.2 | D_d exists; f_d(ℓ_{1/2}) = 1/6, so D_d ≥ 1/6 and D₂ = 1/6; D₃ = 1 − √(2/3), attained only at λ* = √(3/2) − 1 | KNOWN (MTY, as recalled in MRTY §1); re-derived here; verified (blind B, B2) |
| Prop. 7.3 | Thin flat bodies K_ε with explicit error bounds: \|c − c(∂K_ε)\| → f_d(ℓ), diam → 1, w̄ → γ_d, R → ½ | KNOWN in substance (MRTY §4); verified (blind B, B2; hostile A2); the explicit error bounds (including the width sandwich, R and δ_ε) BEYOND |
| Thm 1.4(i),(ii) | M_d ≥ D_d/γ_d, unconditional. **Conditional on (H'_d) for d ≥ 3:** \|c(∂K) − c(K)\| < (D_d/γ_d) w̄(K), so M_d = D_d/γ_d, not attained. M₂ = π/12; M₃ = 2 − (2/3)√6 conditionally | verified, hostile + blind (A1, A2; blind B, B1–B2); immediate corollaries of known results |
| Thm 1.4(iii), proof of Thm C | √d/6 < 1/(6γ_d) ≤ M_d ≤ d/((d+1)γ_d) < √(πd/2) | verified (A3; blind B, B3); the explicit outer bounds √d/6 and √(πd/2) BEYOND (they follow from Lemma 7.1) |
| Remark after Thm 1.4 | **Conditional** on (H'_d) for all d: M_d/√d → √(π/2) lim D_d ≈ 0.2527 | hostile only (A3, the limit); uses the existence of lim D_d (MTY) |
| Prop. 7.4 | (a) Circumradius: sup = 2D_d. (b) w_p for p > −1: sup = D_d/γ_{d,p}. In both, the upper bounds are **conditional on (H'_d)** for d ≥ 3 and the lower bounds are unconditional. (c) No bound for w_min, r, w_p (p ≤ −1) or V_k^{1/k} (2 ≤ k ≤ d); in particular the volume, and for d ≥ 3 the surface area | verified, hostile only, with fix F1 (A4); immediate corollaries |
| Prop. 7.5 | ℝ³ families: cones → 1/6; double cones → \|2β−1\|/6; symmetric bodies give 0; tetrahedra T_ε → 1/3; every tetrahedron has \|⟨c − c(∂T), u⟩\| ≤ w_T(u)/6, so q(T) < 1/3; K_ε(λ*) → 2D₃ | verified (A5; blind B, B4, with its wording fix: 1/3 only for the specific family); elementary |
| §8 | Numerics: D_d, wedges, random polygons and polytopes, MLB searches | numerical evidence only |
| §9 | Open problems 1–4. Problem 1 includes the consequence "b₁ ≥ θ whenever T = 1 ⟹ B_d ≤ 1 − θ" | open; the consequence BEYOND (it follows at once from the proof of Prop. 6.5) |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Remark 3.5:
   - the averaged bound s₁ ≤ ½ + ½∫τ dσ_⊥, including the measurability of τ via Tonelli and the identity for d = 2;
   - the example K = conv(B_r ∪ (e₁ + [−e₂, e₂])), which has T = 1 and ∫τ dσ_⊥ = σ_⊥{|ω₂| > r} → 0 as r → 1.
2. Lemma 6.2, the new proof. Since χ = ρ − f' is nondecreasing, ∫(t − ½)χ = ∫(t − ½)(χ(t) − χ(½)) ≥ 0, which avoids the boundary terms of
   the Stieltjes integration by parts in constructor (★).
3. The closed forms for d = 3:
   - (5.2): s₁(W_n) = ½ + (1/π)(arcsin(n/√(2+n²)) − arcsin(1/√(2+n²))) and c₁(W_n) = (2n+1)/(6n+2);
   - after Prop. 6.3: s₁(V_n) = ½ + (1/π)(arcsin(n²/√(1+n²+n⁴)) − arcsin(n/√(1+n²+n⁴))), and the formula for b₁(V_n).
4. Remark 4.4(c): c₁ ≥ max{T⁺/d, 1/(d+1)}.
5. The remark after Theorem 1.2: the conditional bound of Theorem 1.2(iii) is ≥ 1 for d ≥ 6, since D_d ≥ 1/6 (Lemma 7.2(a)).
6. The text after Problem 6.4: T(K) = 1 if and only if, for all 0 ≤ s < r < 1, some width of K_r exceeds the corresponding width of
   K_s.
7. Lemma 7.1, the explicit bounds √(2/(πd)) < γ_d < 1/√d (via log-convexity of Γ and Cauchy–Schwarz), and hence the outer bounds
   √d/6 and √(πd/2) in Theorem 1.4(iii).
8. Prop. 7.3, the explicit error bounds:
   - |⟨c(∂K_ε), e₁⟩ − I₁/I₀| ≤ (ε² + (d−2)ε/√2)/(2I₀);
   - |u₁| ≤ w_{K_ε}(u) ≤ |u₁| + 2δ_ε with δ_ε = ε√(d−2+ε²);
   - 1 ≤ diam K_ε ≤ 1 + 2δ_ε and ½ ≤ R(K_ε) ≤ ½ + δ_ε.

   These are used in Theorem 1.4(i), in Prop. 7.4(a),(b) (lower bounds, together with dominated convergence for w_p) and in
   Prop. 7.5(e).
9. Prop. 7.5(d), the written proof of the tetrahedron bound: μ_i ≤ ½ from Σa_in_i = 0, and the ordering argument. The statement is
   verified by blind B. The strict q(T) < 1/3 follows from (7.1).
10. §9, Problem 1: if b₁ ≥ θ for every normalized body with T = 1 (θ ∈ (0, ½]), then b₁ ≥ θT for every normalized body and B_d ≤ 1 − θ.
11. Remark 6.6(b) is a heuristic explanation of why the planar proof does not extend. It is not a claim, but its formula for the
    area density of the lateral boundary should be checked, or the remark shortened.

## References
Fourteen items.
- Checked against sources kept outside the repository or in `data/src/` (git-ignored):
  - [NRY] (`data/src/P139/Paper.tex`): the quotations (lines 70, 72, 706–707), Theorem A (lines 72–82), the sharpness example
    (§2, thin isosceles triangles), and the conjecture about D_n in the concluding remarks (line 698). The bibliographic data
    agree with the MRTY bibliography and with the problem file (arXiv:2305.15646).
  - [MRTY] (the TeX of arXiv:2611.11635v1, in /tmp; the arXiv abstract page shows v1 only, submitted 8 Nov 2026):
    - Theorem 1.1 (width and diameter forms, optimality);
    - §1: the description of the MTY inequality, "D_n form an increasing sequence", D₂, D₃, lim D_n = 0.2016…;
    - §4: the extremal bodies;
    - the use of the KLS localization lemma.
- Bibliographic data checked against the MRTY bibliography:
  - [MTY]: Math. Ann. 390 (2024), 1155–1169 (MRTY adds no. 1; NRY cites arXiv:2212.14456);
  - [KLS]: Discrete Comput. Geom. 13 (1995), 541–559;
  - [CFG]: Springer, 1991.
- Bibliographic data checked against the NRY bibliography:
  - [Eg]: Compositio Math. 21 (1969), 125–136;
  - [Sc]: Quart. J. Math. Oxford Ser. (2) 40 (1989), 111–117.
- **Not checked against a source** (written from memory). These are cited only for standard facts:
  - [Sch]: Schneider's book, 2nd ed. 2014. The pinpoints Corollary 1.7.3, Sections 1.7, 4.2 and 5.4 are also from memory.
  - [Ro]: Rockafellar, *Convex Analysis*. The pinpoint Theorem 25.5 (a.e. differentiability of convex functions) is from memory.
  - [Sh68], [Sch71]: the characterization of the Steiner point; [Sh66]: the vertex formula (formula (5)); [Sch] §1.7 (definition,
    additivity, equivariance) and §5.4 (curvature centroid). Bibliographic data of [Sh68] checked by paper audit 1 (Crossref).
  - [Ra], [Gr]: Minkowski–Radon.
  - [Ga]: Brunn–Minkowski.

  Volumes, pages and pinpoints need checking.

## Reproducibility (`code/`)
`code/numerics.py` (17 kB) runs single-threaded with `python3 -B code/numerics.py`, from `paper/centers-mean-width/`, in about 38 s
(Python 3 with numpy, scipy and mpmath; seed 2026). It writes `code/numerics_output.txt`. The script is deterministic: two
reruns gave identical values, the only change being one corrected output label. It computes:
- D_d and D_d/γ_d for d = 2–6, 10, 20, 50, 100 and 200, and the e^{ct}-weight maximum 0.2016193;
- the wedges W_n and V_n in ℝ³ with 30 digits, together with exact polytope checks of the closed forms (agreement within 10⁻¹⁵);
- for 3000 random polygons: the check of Corollary 3.2, the margins in Prop. 3.4, Prop. 4.3 and Thm 1.2(i), and the largest values of
  s₁ − c₁ and s₁ − b₁;
- for 400 random polytopes in ℝ³: the check of Theorem 3.1 and the margins in Props. 3.4 and 4.3;
- the MLB searches (763 random bodies with T = 1; Nelder–Mead over prismatoids, minimum b₁ = 0.250001).

The values quoted in §8 are those of `numerics_output.txt`. No statement of the paper depends on them.

## Status
`main.tex` md5 9533aa7797033bf5b4ed049f94cb81bc, `main.pdf` md5 d36da2c1c73c5c8b0f3c8ac5d0af05c8 (18 pp.).

**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS). All required changes of both audits are applied (see
`REVISIONS.md`); auditor 2 confirmed auditor 1's attribution of the Steiner-point characterization to [Sh68, Sch71]. Every result that
depends on the unrefereed preprint arXiv:2611.11635 is labelled conditional in its statement. Marked final 2026-12-07 11:14 PT.
