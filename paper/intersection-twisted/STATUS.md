# Status — paper/intersection-twisted

## Version 1.3 (2026-12-29 15:19 PT; a later preprint, a dead link)

§1.3 names a later preprint of Zh. Wang (29 December 2026, DOI 10.5281/zenodo.25741552, not refereed; statement read, not checked by us) with a uniform exponential rate for origin-symmetric convex bodies. The public repository github.com/aadrianvv/kiwi-math-slopdrop is no longer accessible (error 404 on 28 and 29 December 2026). The reference to it now says so; commit and date are kept. Nothing else changed. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `62bed01e667205fd50718cd148935e0d`, `main.pdf` md5 `c18d17b6694859327258c082f3063c2f`, 17 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `075f226ce4de34e7abb47ea16855ebe5`, `main.pdf` md5 `61ce8737e4b6033bb3d6623d6c94f173`; the md5 sums and page numbers further below belong to it or to older versions.

## Version 1.2 (2026-12-28 12:24 PT; source of an open question, and a later result)

**Version 1.2 (one sentence each in §1.2, §1.3 and Problem 9.1, two bibliography entries).** The question whether the iterates of every star body converge to the ball (Problem 9.1) was asked by Fish, Nazarov, Ryabogin and Zvavitch in 2010 (slides of a talk of A. Zvavitch, [Zva10], slide 30); Theorem B answers it for origin-symmetric convex bodies. A later text of A. Vázquez Velasco ([Vaz26], 18 December 2026, not refereed; proof read by one automated reader, no gap found) proves convergence in fixed coordinates, with the exact rate, for these bodies. No theorem, proof or number changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`, section "Version 1.2". `main.tex` md5 `075f226ce4de34e7abb47ea16855ebe5`, `main.pdf` md5 `61ce8737e4b6033bb3d6623d6c94f173`, 17 pages; clean log. The paper stays FINAL.

## Version 1.1 (2026-12-22 02:13 PT; credit to the second version of a cited preprint)

**Version 1.1 (credit and dates in §1.3, two bibliography entries, standard acknowledgment sentence).** The scalar case T = c·Id of Theorem A is stated and
proved in the second version of arXiv:2611.23812 (Lin and Tang, 15 December 2026, unrefereed), Theorem 1.1 with (7.31); the paper now says so. New in the
paper, as far as we can tell: the twisted case, Propositions 4.1 and 4.3 with Corollary 4.4, Theorems B, C, D and Lemma 6.5. Dates: version 1 of the
preprint 18 November 2026 (credited before), this paper 7 December 2026, version 2 of the preprint 15 December 2026. No theorem, proof or number changed.
Exact old and new text: `REVISIONS.md`, section "Version 1.1". `main.tex` md5 `cac2251558806bc37739ba106adf9ba0`, `main.pdf` md5 `94e48963bca1c252e3a840bc3dfcb2c9`, 17 pages; clean log.
The paper stays FINAL.

## Record of version 1

- Target: intersection-twisted (P068-Q1 / P076-Q1; problem N107). The question is whether the intersection body operator I has
  fixed or periodic points other than the class of the Euclidean ball in the space 𝕊_d of origin-symmetric star bodies modulo
  GL(d), d ≥ 3. It is from Fish, Nazarov, Ryabogin and Zvavitch, *The unit ball is an attractor of the intersection body
  operator*, Adv. Math. 226 (2011), no. 3, 2629–2642 (arXiv:1003.4056), whose abstract attributes it to Lutwak.
  - The paper quotes it verbatim from the published text `data/pdf/P076.txt` (p. 2630), with two omissions marked [...]. It is on
    p. 2 of the arXiv version (`data/src/P068/main.tex`).
  - Also checked against `P076.txt`: the abstract sentence attributing the question to Lutwak; the remark that every class in
    𝕊_2 is fixed (p. 2630); Theorem 1 and the Corollary on p. 2631, both quoted; the citation of the linear rule; the
    Funk–Hecke multipliers (2.1).
- Answer, with the scope of `targets/intersection-twisted/AUDIT.md` (coordinator's conclusion, 12:28 PT):
  - **Yes.** For n ≥ 3, every star body K with I^m K = TK, for some m ≥ 1 and T ∈ GL(n), is a centred ellipsoid (Theorem A). No
    symmetry is assumed. This uses the published theorem of Milman, Shabelman and Yehudayoff (MSY, Invent. Math. 2025, Thm 1.1).
  - Theorem A is a short consequence of known results:
    - The monotonicity of β(K) = |IK|/|K|^{n−1} (Lemma 3.1) is known in substance: Wei–Wang–Lu 2015, Thm 4.2 at i = 0 once its
      indices are corrected, and Lin 2026, inequality (7.3).
    - The scalar case T = c·Id follows at once from Lin 2026 Thm 1.2 together with MSY. It is stated and proved in version 2 of that
      preprint (Lin and Tang, 15 December 2026), Theorem 1.1 with (7.31).
    - We found no statement of Theorem A itself; Spektor (2026) calls the scalar case m ≥ 3 open.
  - New as far as we can tell: Propositions 4.1 and 4.3 and Corollary 4.4 (twists), Theorems B, C and D (dynamics), and
    Lemma 6.5 (smoothing).
  - **Open:** Problem 9.1 (no escape: is liminf_j d_BM(I^j K, B_n) < ∞ for every star body?), which is equivalent to global
    attraction for all star bodies. Problems 9.2–9.4 (rates, convex bodies without symmetry, lingering) are also open.
  - The abstract, §1.2–§1.3 and §9 all say this.
- Paper: `main.tex` / `main.pdf`, **16 pp.**, titled "Periodic and twisted fixed points of the intersection body operator, and its
  dynamics on convex bodies".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with
    Creator and Producer empty.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. The auxiliary files were
    written outside the repository, so none are in this directory.
  - The only mention of companies or software agents is the required last line before the bibliography.
  - Sections:
    1. Introduction: the quote, Question 1.1, Theorems A–D, Corollary 1.2, §1.3 "What is known and what is new".
    2. Preliminaries.
    3. The monotone quantity and periodic points.
    4. Twisted equations.
    5. Dynamics on origin-symmetric convex bodies.
    6. Dynamics on star bodies.
    7. What the monotone quantity does not detect.
    8. Numerical evidence.
    9. Open problems, with "no escape" (Lemma M) first.
- Written from `targets/intersection-twisted/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`, `blind_statements.md`) and `problems/N107-fixed-and-periodic-points-of-the-intersection-bo/problem.tex`.
  - Fixes from the audits are applied:
    - F1: I respects null sets (Remark 3.3, paragraph "Null sets").
    - The blind's correction of constructor Prop. 4.2: the dilate is fixed by λ, and the volume of the solutions by T
      (Prop. 4.3(b), (c)).
    - F4: constructor §6.5(c)–(d) is retagged as a heuristic. Remark 7.5 says that it is not used anywhere. It also says that the
      cylinder/disc family is not invariant and that the leading-order model is not accurate. No model constant is stated.
    - F5: "the model improves as r → 0" is dropped. §8.2 uses exact Banach–Mazur distances.
  - FNRZ's printed decay order k^{−(d−2)} of the Funk–Hecke multipliers (the blind's side remark) is mentioned neutrally after
    Lemma 2.9. The paper uses only the bound k^{−(n−2)/2}.
  - The literature tags follow `AUDIT.md` (§1.3 of the paper).
  - Not claimed: constructor §6.5(c)–(d) (approximate 2-cycles, V*, E* ≈ 0.925, β → 3.85) and `NOTE.md` C10. Remark 7.5 is
    explicitly a heuristic, and the lingering question is Problem 9.4.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md`: the hostile audit and the blind reconstruction T1–T6.
"BEYOND" means beyond the verified list; these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1, Question 1.1 | Verbatim quote (FNRZ p. 2630); reformulation: I^m L = TL forces L to be an ellipsoid? | from the source |
| Lemma 2.2 | I is well defined on star bodies; R_0 g is continuous and even; monotonicity; homogeneity; IB_n = ω_{n−1}B_n | standard |
| Lemma 2.3, Cor. 2.4 | Linear rule I(AK) = \|det A\|A^{−t}IK [Gar06, Thm 8.1.6], with a prism proof; I^m(AK) = c A^{(m)} I^m K; β(AK) = β(K) | standard; verified (constructor Lemma 2.1, Lemma 2(a)) |
| Lemma 2.5, Cor. 2.6, Lemma 2.7 | ∫f R_0 g = ∫g R_0 f (slab proof); Lutwak's identity Ṽ_1(K, IL) = Ṽ_1(L, IK) [Lut88]; dual Minkowski inequality with equality case | standard; verified (constructor Lemmas 2.2–2.4) |
| Lemma 2.8 | Banach–Mazur facts: (a) symmetry, invariance, submultiplicativity; (b) d(IK, IL) ≤ d(K, L)^{n−1}; (c) \|log β(K) − log β(L)\| ≤ n(n−1) log d(K, L); (d) uniform convergence of radial functions gives d → 1; (e) d(K, B_n) via ellipsoids | (b), (c) verified (constructor Lemma 2(b), (c)); (a), (d), (e) elementary |
| (H1)–(H7), Lemma 2.9 | Spherical harmonics; v_{n,2l} ≤ ((n−1)/(1+2l))^{(n−2)/2}; R is a contraction on L² with Rg = Σ μ_{n,k} g_k; R is injective on even functions | standard (blind's (R1)–(R4)); the written proofs, and the remark that for n = 3 the exponent is sharp, are BEYOND (item 4) |
| Lemma 3.1 | \|IK\|^n ≤ \|K\|^{n−1}\|I²K\|, with equality iff I²K = cK (n ≥ 2) | KNOWN in substance ([WWL15, Thm 4.2] at i = 0 with corrected indices; [Lin26, (7.3)]); verified (T1, hostile) |
| Remark 3.2 | n = 2: ρ_{I²K}(u) = 2(ρ_K(u) + ρ_K(−u)); equality in Lemma 3.1 iff K = −K (then c = 4) | BEYOND (item 1) |
| Theorem A, Cor. 1.2 | n ≥ 3: I^m K = TK ⇒ K is a centred ellipsoid; [B_d] is the only fixed and the only periodic point in 𝕊_d | short consequence of known results (the scalar case is Lin26 + MSY); verified (T2, hostile) |
| Remark 3.3 | Borel version up to null sets: measurability, symmetry of the incidence measure for Borel functions, null sets, positivity of \|I^j K\|, then [MSY25, Remark 1.4] | verified with fix F1; the written measure-theoretic details are BEYOND (item 8) |
| Prop. 4.1 | n ≥ 2, without MSY: (a) I^m K = TK ⇒ I²K = cK; (b) I²K = TK ⇒ I²K = \|det T\|^{1/n}K; (c) I²K = cRK, R ∈ O(n) ⇒ RK = K and R(IK) = IK | NEW as far as we can tell (for T = c·Id and every m, (a) is in [Lin26, Thm 1.2], applied to I^{2m}K = c′K); verified (T3; hostile for (c)) |
| Lemma 4.2 | I^m(AB_n) = c_m(A) A^{(m)} B_n, with c_m(A) = ω_{n−1}^{e_m}\|det A\|^{f_m} | verified (T4) |
| Prop. 4.3 | (a) solutions are exactly the AB_n with T = c_m(A)A^{(m)}VA^{−1}, V ∈ O(n); (b) a solution exists iff T = λA^{(m)}VA^{−1}; sAB_n is a solution iff s^N = λ/c_m(A); (c) the volume of every solution is ω_n ω_{n−1}^{−n/(n−2)} \|det T\|^{1/N}, and λ = \|det T\|^{1/n} for even m | NEW as far as we can tell; verified in the blind's corrected form (T4, hostile) |
| Cor. 4.4 | (a) even m: T is diagonalizable over ℂ with all eigenvalues of modulus \|det T\|^{1/n}; (b) odd m: T is congruent to an orthogonal matrix, and its cosquare is similar to an orthogonal one; (c) a definite symmetric part gives admissibility for odd m; (d) T = [[1,2],[0,−1]]⊕1 | NEW as far as we can tell; (a)–(c) and (d) for odd m verified (constructor consequences (i)–(iii), T4, hostile); (d) for even m BEYOND (item 2) |
| Lemma 5.1 | If [L] is an accumulation point of an orbit, then L is a centred ellipsoid, liminf d(K_j, B_n) = 1 and β(K_j) ↑ β(B_n) | verified (step 3 of Theorem B and the proof of Theorem C; T5, T6) |
| Lemma 5.2 | Origin-symmetric K that is not an ellipsoid: β(K_j) < β(K_{j+1}) for all j (via: IK′ an ellipsoid ⇒ K′ an ellipsoid) | BEYOND (item 3) |
| Theorem B | n ≥ 3, K an origin-symmetric convex body: d_BM(I^j K, B_n) → 1 and β(I^j K) ↑ β(B_n); the same if some iterate is an origin-symmetric convex body; strict increase if K is not an ellipsoid | NEW as far as we can tell; verified (T5, hostile) without the strictness clause, which is BEYOND (item 3) |
| Theorem 6.1 | [FNRZ11, Thm 1], stated with a uniform δ_n | cited; statement checked in `P076.txt` |
| Theorem C | An orbit with an accumulation point in 𝒮_n converges to the ball | NEW as far as we can tell; verified (T6, hostile) |
| Lemmas 6.2–6.4 | Compactness in C(S^{n−1}) for s > (n−1)/2; D_{1/2}(φ∘g) ≤ Λ²D_{1/2}(g) (n ≥ 3, Dirichlet principle); D_1(φ∘g) ≤ Λ²D_1(g) (rotations and Lagrange's identity) | standard facts (S1)–(S4) (the blind's proofs); the written proofs, for C¹ functions φ and with the constant Λ² in Lemma 6.4 (the blind had n(n−1)Λ²/2), are BEYOND (item 4) |
| Lemma 6.5 | Smoothing: {ρ_{I^p L} : B_n ⊆ L ⊆ MB_n} is relatively compact in C(S^{n−1}), with p = 3 for n = 3 and p = 2 for n ≥ 4 | NEW as far as we can tell; verified (constructor Lemma 6.1; T6 in the strong form; hostile) |
| Theorem D | n ≥ 3, any star body: d_BM(I^j K, B_n) → 1 or → ∞ | NEW as far as we can tell; verified (T6, hostile) |
| Remark 6.6 | The set of classes whose orbits converge is open in 𝒮_n and contains every class with an origin-symmetric convex representative | BEYOND (item 5) |
| Lemma 7.1 | Lower bounds for d_BM of bodies between B_n and B_n ∪ Z(r, ℓ), and between ωB_n and ωB_n ∪ D(R, t) | verified (constructor §6.5(b)) |
| Lemma 7.2 | (a) exact section volumes of Z(r, ℓ); (b) the bound min{ω_{n−1}r^{n−1}/\|u_n\|, C_n r^{n−2}ℓ}, with C_n = 2√2 ω_{n−2} + √2 ω_{n−1} | (a) verified (constructor §6.5(a)); (b) BEYOND (item 6) |
| Prop. 7.3 | Spike bodies: β(K_ε) ≥ β_0 while d(K_ε, B_n) → ∞ and d(IK_ε, B_n) → ∞ | verified (constructor §6.4, hostile); the explicit upper bound for max ρ_{IK_ε} via Lemma 7.2(b) is BEYOND (item 6) |
| Prop. 7.4 | K_ε = B_n ∪ Z(ε, 1/ε): β(K_ε) → β(B_n) and β(IK_ε) → β(B_n), while d(K_ε, B_n) ≥ 1/(3ε) | BEYOND (item 7); this is the hostile audit's constructive note (§2.13, item 4), with a direct proof that does not use Busemann's intersection inequality |
| Remark 7.5 | Needle/disc alternation | heuristic, explicitly not used (F4); no claim |
| §8, Tables 1–2 | Lemma 3.1, Lutwak's identity and the linear rule on 14 bodies in ℝ³; orbits of B_3 ∪ Z(r, ℓ) with exact d_BM | evidence only; the reduction of d_BM to P = diag(a, a, c) is BEYOND (item 9) |
| Problems 9.1–9.4 | No escape (Lemma M); rates; convex bodies without symmetry; lingering | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Remark 3.2 (n = 2): ρ_{I²K}(u) = 2(ρ_K(u) + ρ_K(−u)). Hence I²K = cK forces c = 4 and K = −K, so equality in Lemma 3.1 holds
   iff K is origin-symmetric.
2. Corollary 4.4(d) for even m: T² = Id and |det T| = 1, so I^m K = TK has a solution for every even m (by Cor. 4.4(a)).
3. Lemma 5.2 and the strictness clause of Theorem B. This includes the step "IK′ is a centred ellipsoid and K′ is
   origin-symmetric ⇒ K′ is a centred ellipsoid", which uses the injectivity of R on even functions (Lemma 2.9(c)).
4. The written proofs of the harmonic-analysis facts:
   - Lemma 2.9(a), the product bound for v_{n,2l}, and the remark after it: for n = 3 the exponent is sharp, since
     v_{3,2l} = binom(2l, l)4^{−l};
   - Lemma 2.9(b), (c);
   - Lemma 6.2 (compactness);
   - Lemma 6.3: Dirichlet principle, Steps 1–3, for C¹ functions φ via the extension φ̃;
   - Lemma 6.4 with the constant Λ² instead of the blind's n(n−1)Λ²/2.
5. Remark 6.6: the basin of attraction of the ball is open in (𝒮_n, d_BM).
6. Lemma 7.2(b), with the constant C_n = 2√2 ω_{n−2} + √2 ω_{n−1}, and its use in Prop. 7.3 for max ρ_{IK_ε} ≤ C′_n ε^{−1/n}.
7. Proposition 7.4: for K_ε = B_n ∪ Z(ε, 1/ε), β(K_ε) → β(B_n) and β(IK_ε) → β(B_n), while d_BM(K_ε, B_n) ≥ 1/(3ε). The proof of
   |I²K_ε| → |I²B_n| uses Jensen's inequality (Rw)^k ≤ R(w^k).
8. Remark 3.3, the measure-theoretic details:
   - Borel measurability of u ↦ ∫_{S_u} F (via reflections E(u));
   - the symmetry μ = μ′ of the incidence measure, which extends Lemma 2.5 to Borel functions;
   - positivity of |I^j K|;
   - the reading of [MSY25, Remark 1.4].
9. §8.2 (numerics only): the exact Banach–Mazur distance of an axisymmetric body to B_3 is a one-parameter minimization over
   P = diag(a, a, c). The admissible set is convex in P and invariant under the rotations about the x_3-axis.

## References
Twenty-two items (nineteen in version 1; [LT26] is new in version 1.1, [Vaz26] and [Zva10] in version 1.2).
- Checked against sources kept outside the repository (arXiv text in /tmp), or against `data/` in the repository:
  - [FNRZ11] (`data/pdf/P076.txt`, published text):
    - the quote and the abstract;
    - Theorem 1 and the Corollary (p. 2631);
    - the remark on 𝕊_2;
    - the linear rule cited as [Gardner, Thm 8.1.6];
    - Funk–Hecke (2.1) with [Groemer, Lemma 3.4.7], and the display after it.
  - [FNRZ10] (`data/src/P068/main.tex`, arXiv:1003.4056): the question on p. 2.
  - [MSY25] (arXiv:2408.08171):
    - Theorem 1.1 and Remark 1.4 (bounded Borel sets, up to null sets);
    - §1: Busemann's theorem cited as [Gardner, Thm 8.1.10], and Busemann's intersection inequality cited as
      [Gardner, Cor. 9.4.5], with its equality case for star bodies (Petty);
    - the bibliography entries for [Bus49], [Bus53], [Gar06], [Gro96] and [Lut88].
  - [LT26] (arXiv:2611.23812v2): Theorems 1.1 and 1.2, (7.13), (7.31), Lemma 8.1 (checked for version 1.1).
  - [Lin26] (arXiv:2611.23812v1): (1.6) (I_{n−1} is a multiple of I²), (1.12) (the functional E_m), Theorem 1.2, Lemma 7.1 and
    inequality (7.3) in its proof. At m = n − 1, E_{n−1} is a constant multiple of β^{1/n}.
  - [Spe26] (arXiv:2607.09412): the two quotations, from §1.3 and §6.2.
  - [WWL15] (text of the published article): Theorem 4.2 with (4.3)–(4.5), the definition (2.8), the dual Minkowski inequality
    (2.9) and the identity (3.1). As printed, (4.3) uses W̃_{n−i−1} with the exponent i. Since (3.1) only gives
    W̃_i(Q, Ψ_i K) = W̃_i(K, Ψ_i Q), the proof works with W̃_i and the exponent n − i − 1.
  - [SZ17] (arXiv:1511.03381): inequality (1) (Schneider's inequality, with the references [Sch1] = [Sch87] and
    [Sc2, p. 570] = [Sch14]) and Theorem 1.3.
  - [AK15] (arXiv:1304.3359): Theorem 2.
  - [LX25] (arXiv:2510.26381): title and authors only. The paper says only that it studies related lower-order operators.
- Bibliographic data checked on Crossref:
  - [MSY25] Invent. Math. 241 (2025), no. 2, 509–558.
  - [WWL15] Ann. Polon. Math. 113 (2015), no. 3, 243–253.
  - [SZ17] J. Funct. Anal. 272 (2017), no. 2, 613–630.
  - [AK15] Canad. J. Math. 67 (2015), no. 1, 3–27.
  - [FNRZ11] Adv. Math. 226 (2011), no. 3, 2629–2642.
  - [LZ97] J. Differential Geom. 47 (1997), no. 1, 1–16.
  - [Lut88] Adv. Math. 71 (1988), no. 2, 232–261.
  - [Sch87] Results Math. 11 (1987), no. 1–2, 165–185.
- Bibliographic data taken from the bibliography of MSY ([14], [15]); Crossref lists only the reprints in Busemann's Selected
  Works:
  - [Bus49] Proc. Nat. Acad. Sci. U.S.A. 35 (1949), 27–31.
  - [Bus53] Pacific J. Math. 3 (1953), 1–12.
- Not inspected; cited as quoted by the sources above or as standard:
  - [LZ97]: the full text was not accessible. It is cited only for the mechanism, as reported by the hostile audit, and without a
    proposition number.
  - [Gar06]: Thm 8.1.6 (FNRZ cite it in the 1995 edition), Thm 8.1.10 and Cor. 9.4.5 (MSY cite them in the 2006 edition).
  - [Gro96], Lemma 3.4.7, as cited by FNRZ.
  - [Sch14]: p. 570 as cited by SZ; §1.8 for Blaschke's selection theorem (standard).
  - [Joh48] and [SW71], Chapter IV §2: standard.

## Reproducibility (`code/`)
Both scripts are single-threaded numpy; total run time is about 1.5 min. Outputs are in `code/*_out*.txt`, and every number in §8
of the paper is taken from them.
- `code/lemma1_check.py`: `python3 lemma1_check.py fine`, about 76 s; output `lemma1_check_out.txt`.
  - Fourteen bodies in ℝ³: Q = |IK|³/(|K|²|I²K|) is 1 to ten digits for the ball and the ellipsoid, and lies in
    [0.8088, 0.9910] for the others.
  - Lutwak residual ≤ 2.3·10⁻¹³ (smooth bodies) and ≤ 2.1·10⁻⁴ (non-smooth bodies).
  - Linear rule and β(AK) = β(K): ≤ 1.5·10⁻¹⁴ (smooth) and ≤ 7.5·10⁻⁴ (non-smooth).
  - A coarse-grid chain β(K) ≤ β(IK) ≤ β(I²K), not reported in the paper.
- `code/orbit_dbm.py`: `python3 orbit_dbm.py 0.03 0.925 0.95` and `python3 orbit_dbm.py 0.1 0.6 0.925`, about 9 s each; outputs
  `orbit_dbm_out.txt` and `orbit_dbm_out_r0.1.txt`.
  - Orbits of B_3 ∪ Z(r, ℓ), with ℓ = E0/(1.5 r²), on a grid of 6000 colatitudes.
  - Exact d_BM to B_3. Checks: a spheroid gives 1.000000 and the cylinder B_2 × [−1, 1] gives 1.414214 (= √2).
  - Table 2 and the statements in §8.2 match the output.

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews asked for the same single change and stated PASS once it is
applied; applied verbatim in round 2 — the only change; main.tex md5 9ff3bba6…, main.pdf md5 923ff9a4…, 17 pp.). All required
changes of both audits are applied (see `REVISIONS.md`). Credit as recorded: Lemma 3.1 known in substance (Wei–Wang–Lu 2015; Lin 2026), the
scalar case a consequence of Lin + MSY; Theorems B–D and the twisted case new as far as we can tell. Marked final 2026-12-07 14:06 PT.
