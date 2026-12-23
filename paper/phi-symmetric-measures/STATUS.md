# Status — paper/phi-symmetric-measures

**Text change after the final version (16:31 PT, 22 December 2026).** Four sentences (Section 1.1, the paragraph after Theorem B, and two in the section "Relation to earlier work"): the paper no longer mentions a passage that the authors of [JNT] had commented out in the TeX file of their preprint, because it is not part of their publication. Remarks on that passage elsewhere in this file belong to the version before. The disclosure sentence has the current wording ("The proofs in this paper were generated using Grok Bot using Grok Build."). No theorem, proof or number changed; the new sentences were not read by the paper auditors. `main.tex` md5 7e52623d0a35e1126a8d033605d3bb9e, `main.pdf` md5 e53e49dda002584c47eb962ae249b5e2; the md5 values elsewhere in this file belong to earlier versions.

Written 2026-12-08, finished 14:32 UTC by the system clock; revision 1 (from the two paper audits, see `REVISIONS.md`)
applied 2026-12-08, built 15:07 UTC. The writer performed no git operations.

- Target: phi-symmetric-measures (P110-Q4; problem N059).
  - Source: B. Jaye, F. Nazarov and X. Tolsa, *The measures with an associated square function operator bounded in L²*,
    Adv. Math. 339 (2018), 60–112; arXiv:1612.04754v1. Every number cited from [JNT] is a number of arXiv v1, and the
    bibliography entry says so. The numbering and pagination of the journal version were not checked.
  - The paper quotes the expectation verbatim from §4 (p. 15 of the arXiv PDF; lines 828–842 of the TeX source in
    `data/src/P110/main.tex`: the section starts at line 828, the quoted text is lines 832–842). The earlier version of the
    question for Mattila's symmetric measures (TeX lines 865–871) lies inside a commented-out passage; the paper mentions it
    only as not printed (§1.1, and "the unprinted version of the question" after Theorem B).
  - Also taken from arXiv v1 and checked in the TeX source: the cut-off functions φ (§1.3, line 229; the name "admissible"
    is the paper's, and the paper says "we call such functions admissible"); "measure" means non-negative locally finite
    Borel measure and B(x, r) is open (§2.1); I_µ(B(x, r)) = ∫φ(|x−y|/r)dµ(y) (§2.1, line 484); the power growth
    condition (4.1) (line 889); Lemma 4.1 (line 892, power growth; of Lemmas 4.1–4.4 the only one that assumes it), Lemma 4.4
    (maximal growth at infinity, lines 1003–1006, no growth hypothesis in statement or proof) and Lemma 4.6 (lines 1082–1128,
    power growth; Proposition 4.7, line 1133, also assumes it). Corrected in revision 1 (audit 1 F6, audit 2 O4): the first
    version said that Lemma 4.1 is the only lemma of §4 that assumes power growth;
    the commented-out lines 912–923 (Mattila's line classification "by repeating of the proof of Lemma 3.6 of [Mat2]").
- Answer, with the scope of `targets/phi-symmetric-measures/AUDIT.md` (coordinator's verdicts 2026-12-08 05:34 PT and,
  after blind reconstruction B, 05:48 PT): **N059 SOLVED.** The expectation of [JNT, §4] is **true for d = 1** (every
  φ ∈ 𝔉, no growth hypothesis, with the 𝒥_1 wording fix "members with 0 ∈ supp µ") and **false for every d ≥ 2** (the
  honeycomb and the three-coset lattices, for every admissible φ, under power growth; non-discrete examples for d ≥ 3).
  - Also proved: Theorem C (isolated points; discrete measures: φ-symmetry = Mattila symmetry), Theorem D (growth exponent
    s < 2 ⇒ 𝒥_d, sharp by the honeycomb), Theorem E (planar φ-symmetric measures with Gaussian growth are symmetric) and,
    conditionally on Mattila's description of planar symmetric measures, Corollary F.
  - Open (§1.6 Scope and §7): whether every planar φ-symmetric measure has Gaussian growth or is symmetric (Problem 1); the
    discrete symmetric measures in the plane (Problem 2); the non-discrete case in dimensions d ≥ 3 (Problem 3); large scales
    only on the line (Problem 4). §1.6 and §7 state all four (§1.6 since revision 1, audit 1 F5); the abstract says that a
    corrected question is proposed and open problems are listed.
- Paper: `main.tex` / `main.pdf`, **19 pp.**, titled "On the structure of φ-symmetric measures: the line, the honeycomb, and
  growth in the plane" (PDF Title with "phi").
  - **md5 (revision 1): `main.tex` 355c4ff94fc30e29380e39d0b9c1c8b1 (852 lines); `main.pdf` f6c8b613a0da35884c1d008c6409812e;
    19 pp.** The audited first version was `main.tex` 29fba21cf8adfce82f96af9c45eb93b1, `main.pdf`
    d978f08a513a018e6c2db1852d7faf05 (19 pp.); revision 1 changes seven lines of `main.tex` (`REVISIONS.md`).
  - Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart), no affiliation, address or e-mail. PDF Author
    "Curated by Paata Ivanisvili"; Creator and Producer empty. hyperref with `hidelinks` and `hypertexnames=false`. The
    preamble lines 1–5 are those of `paper/quasisymmetry-scale/main.tex`; `\NoCaseChange` is provided by the LaTeX kernel, and,
    as in the existing papers, it is not redefined.
  - Build: four pdflatex passes (in place; first version 14:31 UTC, revision 1 15:07 UTC): no warnings, no undefined references
    or citations, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents in the paper, this file and `code/` is the required last line before the
    bibliography (unnumbered Acknowledgments subsection), in the required wording.
  - Structure:
    - §1: the question (verbatim quote and location, Mattila's remarks [Ma1, p. 283] and [Ma3, §11]); precise form
      (Definition 1.1, Question 1.2, the proviso "reasonably non-degenerate"); Theorems A–E and Corollary F; relation to
      earlier work (credits, below); Scope; Organization;
    - §2: Lemmas 2.1 (shell measures; open and closed balls give the same notion), 2.2 (sign lemma), 2.3 (symmetry groups),
      2.4 (the members of 𝒥_d), 2.5 (bounded support), 2.6 (products);
    - §3 (the line): Lemma 3.1, Corollary 3.2, Propositions 3.3, 3.4, proof of Theorem A, Lemma 3.5, Corollaries 3.6, 3.7,
      Remark 3.8;
    - §4 (isolated points and discrete measures): Theorem 4.1 (theorem of supports), Lemma 4.2, Proposition 4.3,
      Corollaries 4.4, 4.5, proof of Theorem C, Remark 4.6;
    - §5 (the honeycomb and the three-coset lattices): Lemma 5.1, Proposition 5.2, Lemmas 5.3–5.5, Propositions 5.6, 5.7,
      proof of Theorem B, Remark 5.8 (D_n^+);
    - §6 (growth and the plane), its own section for Theorems D and E: §6.1 Lemma 6.1 with (6.2); §6.2 Lemmas 6.3, 6.4 with
      (6.5); §6.3 proof of Theorem D, Corollary 6.6; §6.4 proof of Theorem E, with (6.7), (6.8), Lemmas 6.9, 6.10; §6.5 proof of
      Corollary F, the converse paragraph, Corollary 6.11;
    - §7: Definition 7.1 (𝒥′_d), Question 7.2 (corrected question), Proposition 7.3, Problems 1–4;
    - Appendix A: numerical evidence.
    Theorem-like environments share the equation counter, as in the template, so equation numbers interleave with them.
- Written from `targets/phi-symmetric-measures/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction_A.md`, `blind_reconstruction_B.md`; scripts from `code_A/`, `code_blindA/` and `code_hostile/`.

## Contents and status of the results
Numbering is as in the compiled paper. "VERIFIED" means in the coordinator's verified list (`AUDIT.md`): hostile audit
together with blind reconstruction A (05:34 PT) or blind reconstruction B (05:48 PT). "Hostile only" means rated VALID by the
hostile audit but not part of a blind reconstruction. "Writer" means beyond both lists (flagged below).

| Item | Statement | Source (constructor A) | Status |
|---|---|---|---|
| §1.1 | Verbatim quote of [JNT, §4] (p. 15; TeX 828–842); commented-out question (TeX 865–871) mentioned as not printed | — | checked against `data/src/P110/main.tex` |
| Def. 1.1, Q. 1.2 | 𝔉; H_µ; symmetric points; 𝒥_d as in the quote (f may vanish); Question 1.2 | NOTE | faithful reading; "0 ∈ supp µ means f(0) > 0" is Lemma 2.4(b) |
| Thm A | φ ∈ 𝔉, µ ≠ 0 on ℝ: φ-symmetric ⇔ cδ_p, c m_1, or Σ w_nδ_{p+nh} with w_{n+2} = w_n > 0; no growth assumption | Theorem 1 (Lemmas 1.1–1.4) | VERIFIED (hostile; blind A1). Written along the blind's elementary route: Lemma 3.1, Cor. 3.2, Prop. 3.3, and Prop. 3.4 (S = ℝ) by mollification and t → 0 |
| Lemma 3.5, Cor. 3.6 | members of 𝒥_1 with 0 ∈ supp µ = measures of Thm A with 0 ∈ supp µ; Q(1) positive for every φ ∈ 𝔉 | Lemma 1.8, Corollary 1 | VERIFIED with blind A's wording fix (also the remark after Cor. 3.6: 0 and Σ_{n odd}δ_n are in 𝒥_1, δ_1 is not) |
| Thm B | d ≥ 2: µ ∉ 𝒥_d, symmetric and φ-symmetric for every bounded Borel φ with bounded support, µ(B(0,R)) ≤ CR^d; honeycomb for d = 2; purely atomic, or without atoms for d ≥ 3 | Proposition H | VERIFIED (hostile with X3; blind A3) |
| Lemma 5.1, Prop. 5.2 | rotation by 2π/3 about p ∈ A♯ preserves each coset; µ_w symmetric and φ-symmetric for all φ; growth 48(w_0+w_1+w_2)R² | Proposition H(1) | VERIFIED |
| Lemmas 5.3–5.5, Prop. 5.6 | no translate of µ_w (w not exceptional) is Σ f(e)ℋ^k\|_{V+e} with E and f symmetric; exceptional w give translates of members of 𝒥_2 | Proposition H(2) | VERIFIED; X3 applied (neither uniform discreteness nor E ∩ V = {0} is assumed; every translate) |
| Prop. 5.7 | products ν_1 = µ_w ⊗ Σ_{z∈ℤ^n}δ_z, ν_2 = µ_w ⊗ m_n | Proposition H, products | VERIFIED (hostile; blind A3). The written proof that no translate of ν_2 is in 𝒥_d (projection argument) is the writer's (item 6) |
| Remark 5.8 | D_n^+ (n odd ≥ 3) symmetric, not in 𝒥_n; [CS, Prop. 6.1, Thm 4.3]; D_n^+ a lattice for n even | hostile §4 (X5) | KNOWN (CS); the proof via W(D_n) and Lemma 2.3 is the writer's (item 7); checked exactly for n = 3 (Appendix A) |
| Thm C, Prop. 4.3 | H_µ(x,·) ≡ 0 and ∫_{B(x,r)}(x−y)dµ = 0 for r ≤ ε ⇒ x ∈ Sym(µ) | Lemma T | VERIFIED (hostile; blind A2), via [Hö, Thm 4.3.3] (Thm 4.1) and the one-sided Titchmarsh lemma (Lemma 4.2) |
| Cor. 4.4, Cor. 4.5 | isolated points are symmetric points; locally finite discrete µ: φ-symmetric ⇔ symmetric ⇔ balanced shells | Corollaries T.1, T.2 | VERIFIED ("locally finite" read as finitely many points in each bounded set, as in blind A2) |
| Remark 4.6 | φ_* = 1_{[0,1)} + ¼1_{[0,2)}, γ = π/log 2: H_µ(0,t) = 0 for all t, but 0 ∉ Sym(µ) | blind A2 (explicit counterexample) | blind A only; checked numerically (Appendix A); item 5 |
| Lemma 2.1 | shell measures ρ_x; (c) π–λ argument; (d) open/closed balls, ρ_x = 0, all ψ | Facts 0.1, §0 | routine; parts (c), (d) as written are the writer's (item 1) |
| Lemma 2.2 | sign lemma | Fact 0.2 | VERIFIED (part of Theorem 1) |
| Lemma 2.3 | symmetry groups ⇒ symmetric and φ-symmetric | Fact 0.4 | VERIFIED (part of Prop. H) |
| Lemma 2.4 | members of 𝒥_d: E + 2(y−x) ⊂ E, distinct planes, supp formula, (σ_x)_#µ = µ | Fact 0.3 | (c) VERIFIED as Fact 0.3; (a), (b) are the writer's details (item 2) |
| Lemma 2.5 | bounded support ⇒ single atom | Lemma 2.2 | VERIFIED (hostile with R2; blind A4); proof uses a point of S at maximal distance from q ∈ S (R2) |
| Lemma 2.6 | products: φ̃ ∈ 𝔉, H_µ = t^k H_ν^{φ̃}, supp, symmetric ν ⇒ symmetric µ | Lemma 2.5 | hostile only |
| Cor. 3.7 | hyperplane products ν ⊗ ℋ^{d−1}\|_V φ-symmetric with 0 ∈ supp ⇒ ∈ 𝒥_d | Lemma 2.5 with Theorem 1 | writer's statement of a consequence checked by the hostile audit (item 3) |
| Remark 3.8 | scales used; small scales do not suffice; Cor. 3.2(i) needs only large t | §1.6 | hostile only for the first parts; the last sentence is the writer's (item 4) |
| Lemma 6.1 | H_µ(x,t) = 0 on B(x_0,r) × (0,t_0) ⇒ µ = c m_d there; (a) open connected pieces, (b) flat supports | Lemma 1.5 | VERIFIED (hostile with R1; blind B1); "if µ is φ-symmetric" stated as blind B asks |
| Lemma 6.3 | half-space lemma, local and global | Lemma 2.6 | VERIFIED (hostile; blind B2) |
| Lemma 6.4 | segment lemma: density c ℋ^1 on B(y, δ/2), y ∈ Sym(µ) via Prop. 4.3 | Lemma 2.7 | VERIFIED (hostile; blind B2); δ/2 as in blind B (constructor: δ/4); the sentence after it says why Prop. 4.3 is needed |
| Thm D | liminf R^{−s}µ(B(x_0,R)) < ∞ ⇒ dim aff supp ≤ s; s < 2 ⇒ Thm A on a line, ∈ 𝒥_d if 0 ∈ supp µ; sharp by the honeycomb | Proposition D | VERIFIED (hostile; blind B3): [JNT, Lemma 4.4] needs no growth hypothesis; the translation step for the 𝒥_d conclusion was added in revision 1 (audit 1 F4) |
| Cor. 6.6 | C^{−1}r^s ≤ µ(B(x,r)) ≤ Cr^s ⇒ s = k integer, µ = cℋ^k\|_P | Corollary D′ | hostile only (with R3, Mattila's normalization) |
| Thm E | φ admissible, µ on ℝ² with µ(B(0,R)) ≤ Ce^{AR²} ⇒ µ symmetric | Theorem P | VERIFIED (hostile with X1, X2; blind B4) |
| Lemma 6.9 | u_λ ≡ 0 for all λ ≥ λ_0 ⇒ µ = c m_2 | Theorem P, case (B) | VERIFIED; X1 and X2 applied |
| Lemma 6.10 | Sym(µ) is closed | Theorem P, §3.2 | VERIFIED (part of Theorem P) |
| Cor. F | conditional on [Ma1, p. 283] and [Vi, §1]: non-atomic ⇒ cm_2, cℋ^1\|_L, or two-weight parallel lines (∈ 𝒥_2 if 0 ∈ supp); with an atom ⇒ purely atomic, balanced shells | Corollary P | conditional; VALID as an implication (hostile, K9–K10); item 8 |
| Converse after Cor. F | purely atomic with balanced shells ⇒ symmetric; class strictly larger than the atomic part of 𝒥_2 | — | writer (item 9) |
| Cor. 6.11 | ℝ^d, µ(B(0,R)) ≤ CR^s, s < 3 ⇒ µ symmetric | extension in hostile §1 | hostile only |
| §7 | Def. 7.1 (𝒥′_d), Question 7.2, Prop. 7.3 (a)–(e), Problems 1–4 | constructor §4 (corrected conjecture) | writer's formalization (item 10); open problems as instructed |
| Appendix A | exact shell sums (µ_w, controls, D_3^+), floating-point H_µ, Remark 4.6 | §5, `code_A/`, `code_hostile/` | evidence only; no proof uses it |

## Fixes and where they are applied
- X1 (cross-reference in the case u_λ ≡ 0): Lemma 6.9, last paragraph: "As in step (c′) of the proof of Lemma 6.1, µ_s = 0
  and f is almost everywhere constant".
- X2 (omitted domination line): Lemma 6.9, "Near part": on ϱ(η)/κ > s_0 the integrand is at most s_0^{−2}µ(B(x,1))ϱ(η)², so
  max{M_x, s_0^{−2}µ(B(x,1))}ϱ(η)² is the integrable majorant (∫ϱ² dη = ‖W‖_{L¹}/π).
- X3 (wording): Propositions 5.6 and 5.7(b), Lemmas 5.3–5.5 and Remark 5.8: the non-representation statements are for every
  translate and assume neither uniform discreteness nor E ∩ V = {0}.
- X4 (Huovinen description unverified): not used; Huovinen is not cited.
- X5 (credit): §1.5, see "Credits" below; also Remark 5.8 for D_n^+.
- R1 (localization of the differentiation theorems): Lemma 6.1, Step 3 ([Ma1, Theorem 2.12 and Lemma 2.13], used inside a ball;
  open versus closed balls noted). R2: Lemma 2.5 uses a point of S at maximal distance from a point q ∈ S, without
  Straszewicz or Krein–Milman. R3: Corollary 6.6 uses Mattila's normalization of the upper density, µ(S) ≤ Cℋ^s(S).
- Blind A wording fix: Lemma 3.5, Corollary 3.6 and the remark after it say "with 0 in their support" on both sides.
- Blind B notes: Lemma 6.1 states its consequences "if µ is φ-symmetric"; Lemma 6.4 gives the density on B(y, δ/2), and the
  sentence after it says that the conclusion y ∈ Sym(µ) needs the global Proposition 4.3.
- Writer's corrections while drafting (no change of content): Proposition 5.7(b) uses ℋ^k(V+e) > 0 (not "= ∞") so that k = 0 is
  covered; the Taylor step in the proof of Theorem E is written with g''(ξ_s) and the sign of g'' near s_1.
- Revision 1 (paper audits; each change, its location and its audit in `REVISIONS.md`): abstract (audit 2 fix 1, chosen over
  audit 1 F1); §1.2 after Definition 1.1 (audit 2 fix 3); §1.5 credit for [Ma2, Lemma 3.6] (audit 1 F2, alternative text,
  chosen over audit 2 fix 2); §1.6 Scope (audit 1 F5); §6.3 (audit 1 F6); proof of Theorem D (audit 1 F4); Problem 4
  (audit 1 F3).

## Credits (as printed in §1.5, per `audit_hostile.md` §4.3 and X5)
- Theorem A for φ = 1_{[0,1)} is known: [Ma1, Chapter 20, Exercise 2]. Since revision 1 (audit 1 F2), §1.5 adds that a
  commented-out passage of the TeX source of arXiv:1612.04754v1 (lines 912–923) states that it also follows by repeating the
  proof of [Ma2, Lemma 3.6], which we have not consulted; the first version said "it is obtained in the proof of [Ma2, Lemma 3.6]". For
  general φ ∈ 𝔉 without growth hypothesis: new as far as we can tell, but routine; the only further ingredient, the case
  supp µ = ℝ, also follows from [JNT, Lemma 4.6] under power growth.
- Discrete symmetric measures outside 𝒥_n were known in every odd n ≥ 3 (D_n^+ of [CS], Prop. 6.1 with Thm 4.3). The planar
  honeycomb and three-coset measures µ_w, their products (including the examples without atoms) and the negative answers to the
  question of [JNT] and to its unprinted version: new as far as we can tell, but elementary. The equilibrium of honeycomb
  vertices under radial pair interactions is called folklore.
- Theorem C: new as far as we can tell; [Ma1, Lemma 20.6] is the analogous equivalence for a class of kernels.
- Lemma 6.1: new as far as we can tell, but routine. Lemma 6.3 with R = ∞ for symmetric measures is [Ma1, Ch. 20, Exercise 3],
  and Lemma 2.5 follows from it; Lemma 6.4 (compare [Ma1, Ch. 20, Exercise 4]) and Lemma 2.6 are routine.
- Theorem D: routine consequence of [JNT, Lemma 4.4] and the observation that it needs no growth hypothesis. Corollary 6.6:
  known in substance for symmetric measures ([MP], [Ma1, Theorem 20.9]), routine for φ-symmetric measures.
- Theorem E: new as far as we can tell, the main new technical result; it adapts [JNT, Lemma 4.6] with standard techniques.
  Corollary F: conditional, routine consequence of Theorem E and [Ma2].
- [JN, Proposition 9.1 and the remark after it] (smoothly reflectionless measures are exactly the measures of the quoted form
  without E ∩ V = {0}) is cited as context for why the expectation is natural.
- The paper does not cite internal documents.

## Items flagged for the paper audits
1. Lemma 2.1(c)–(d): the π–λ argument for signed shell measures, and the equivalence of open balls, closed balls, ρ_x = 0 and
   all radial test functions. Routine; written by the writer.
2. Lemma 2.4(a)–(b): E + 2(y−x) ⊂ E, f(z + 2(y−x)) = f(z), distinctness of the planes V + e (from E ∩ V = {0}), the
   finite-union-of-cosets argument (Λ discrete, Λ/2Λ finite) and the closedness of the union of planes. Used in Lemma 3.5,
   Proposition 5.7, Corollary F and Proposition 7.3(b).
3. Corollary 3.7 (hyperplane products) as a separate statement; it combines Lemma 2.6 and Theorem A.
4. Remark 3.8, last sentence: Corollary 3.2(i) survives if φ-symmetry is assumed only for t ≥ T.
5. Remark 4.6: from blind reconstruction A; the closed form (1 + 2^{iγ})/(2 + iγ) = 0 and ∫_{B(0,r)}(0 − y)dµ =
   Re(r^{2+iγ}/(2+iγ)) are checked numerically in `code/mellin_single_point.py`.
6. Proposition 5.7(b), the ν_2 part: the projection argument (π(V+e) is a point, V = {0} × ℝ^n, π injective on E, then
   Lemma 5.3 for µ_w).
7. Remark 5.8: the W(D_n) argument (g(D_n) = D_n, g(q) − q ∈ D_n, hence site symmetry at every point, then Lemma 2.3); "D_3^+ is
   the diamond structure" is elementary and not stated in [CS]; the statement that D_n^+ is a lattice for even n is attributed
   to [CS, §6].
8. Corollary F relies on secondary statements of Mattila's description ([Ma1, p. 283] for the non-atomic case, [Vi, §1] for the
   dichotomy "discrete or continuous"), read with "discrete" implying purely atomic; [Ma2] itself was not accessed. The first
   version's phrase "obtained in the proof of [Ma2, Lemma 3.6]" (§1.5) rested on the commented-out TeX of [JNT] (lines 912–923);
   since revision 1 (audit 1 F2) §1.5 attributes the remark to that passage explicitly.
9. The converse paragraph after Corollary F.
10. §7: Definition 7.1, Question 7.2 and Proposition 7.3 (a)–(e) are the writer's formalization of the constructor's corrected
    conjecture; Problem 2's question about a non-trivial rotation about each support point, and Problem 3's remark on surfaces of
    negative curvature.
11. Lemma 6.4 is stated with δ/2 (blind B) instead of the constructor's δ/4; Step 2 of its proof (no gaps in (−δ/2, δ/2)) is
    written by the writer from the constructor's argument.
12. Citations checked only indirectly: [Hö, Theorem 4.3.3] and [KP, Theorem 2.3.5] by number (from the audits and citing
    literature, not the books); [Ma1, Lemma 20.6] (its hypothesis is truncated in the available OCR); [JN] is an unrefereed
    arXiv preprint (no published version found), used only for context in §1.5. The honeycomb "folklore" sentence has no
    citation.
13. Hostile-only items (not in a blind reconstruction): Lemma 2.6, Corollary 6.6, Corollary 6.11, and the first parts of
    Remark 3.8.

## References
Eleven items. Each DOI was checked against its Crossref record (2026-12-08), and each arXiv identifier and version against the
arXiv API.
- [CS] Commun. Number Theory Phys. 15 (2021), no. 3, 489–516, doi:10.4310/CNTP.2021.v15.n3.a2; arXiv:1802.02072v1 (cited
  numbers: §6, Prop. 6.1, Thm 4.3, checked in the arXiv version, kept in /tmp only).
- [Hö] Classics in Mathematics reprint (2003) of the second (1990) edition, doi:10.1007/978-3-642-61497-2.
- [JN] arXiv:1604.02014v1, Prop. 9.1 and the remark after it (p. 16), checked in `data/pdf/P108.txt`.
- [JNT] Adv. Math. 339 (2018), 60–112, doi:10.1016/j.aim.2018.09.025; arXiv:1612.04754v1 (checked in `data/src/P110/`).
- [KP] 2nd ed., Birkhäuser, Boston, 2002, doi:10.1007/978-0-8176-8134-0.
- [Ma1] Cambridge Studies in Advanced Mathematics 44, CUP, 1995, doi:10.1017/CBO9780511623813 (p. 283, Ch. 20 exercises,
  Theorems 2.12, 6.9, 20.9, Lemmas 2.13, 20.6 via the OCR used by the audits).
- [Ma2] Adv. Math. 115 (1995), no. 1, 1–34, doi:10.1006/aima.1995.1047 (not accessed; cited only as described in item 8).
- [Ma3] LMS Lecture Note Series 483, CUP, 2023, doi:10.1017/9781009288057; arXiv:2112.00540v3 (§11 checked in the arXiv
  version, kept in /tmp only).
- [MP] J. London Math. Soc. (2) 52 (1995), no. 3, 482–496, doi:10.1112/jlms/52.3.482.
- [Ti] Proc. London Math. Soc. (2) 25 (1926), 283–302, doi:10.1112/plms/s2-25.1.283.
- [Vi] Rev. Mat. Iberoam. 37 (2021), no. 5, 1669–1715, doi:10.4171/rmi/1245; arXiv:1906.10866v2 (§1 checked in the arXiv
  version, kept in /tmp only).

## Reproducibility (`code/`)
Python 3 with NumPy and mpmath, single-threaded; each output file is next to its script; the folder is 32 KB on disk. The scripts
are copies of the target's scripts (`check_exact.py` from `code_hostile/`, `check_honeycomb.py` from `code_A/`,
`mellin_single_point.py` from `code_blindA/`); only docstrings and printed labels were changed (to the paper's numbering), and
the outputs were regenerated on 2026-12-08: every number agrees with the earlier runs. Evidence only.
- `check_exact.py` (0.4 s; output `check_exact_output.txt`, md5 1e55baba…): exact shell sums for seven weight vectors, the
  control (one atom doubled: worst 6), D_3^+ (worst 0; 2q − 0 ∉ D_3^+), and the coset of 2v.
- `check_honeycomb.py` (42 s; output `check_honeycomb_output.txt`, md5 b14d8b7a…): floating-point H_µ for five µ_w (max
  ratio 1.05·10⁻¹²) and controls (0.354, 0.5, 0.5; 8.8·10⁻¹⁷ for form (iii) of Theorem A).
- `mellin_single_point.py` (0.1 s; output `mellin_single_point_output.txt`, md5 1a0fbd5a…): Remark 4.6 with 30 digits
  (|H_µ(0,t)| < 10⁻²⁹; shell integrals 0.0225, 0.0815, −1.47, −23.6).
- md5 of the scripts: `check_exact.py` dfcdaf6a…, `check_honeycomb.py` 37cf32fb…, `mellin_single_point.py` 956d3fdb….

## Audit record
- Before the paper: `targets/phi-symmetric-measures/AUDIT.md` (hostile audit, blind reconstructions A and B, coordinator's
  verdicts 2026-12-08 05:34 PT and 05:48 PT): N059 SOLVED.
- Paper audit 1 (`AUDIT_paper_1.md`, md5 7f0a6dd1771f7996b9ef77eda7fe83a8; 2026-12-08, about 14:30–15:05 UTC; scratch
  `code_audit1/`): **PASS WITH FIXES**. All the mathematics correct; the PDF is a byte-identical build of the audited
  `main.tex`. 6 required fixes: F1 (abstract), F2 ([Ma2, Lemma 3.6] credit), F3 (Problem 4), F4 (proof of Theorem D), F5
  (§1.6 Scope), F6 (§6.3). 6 optional suggestions, O1–O6. Items 1–13 confirmed.
- Paper audit 2 (`AUDIT_paper_2.md`, md5 defb9081764e71d0fbbe71e19fb96c56; 2026-12-08, 14:33–15:05 UTC; scratch
  `code_audit2/`): **PASS WITH FIXES**. No mathematical error; every proof re-derived. 3 required fixes: 1 (abstract), 2
  ([Ma2, Lemma 3.6] credit), 3 (§1.2, φ = 0 on (b_φ, ∞)). 4 optional suggestions, O1–O4. Items 1–13 confirmed.
- Revision 1 (2026-12-08, built 15:07 UTC): all required fixes applied with the auditors' exact texts. Where both audits address
  the same passage, one text was applied: audit 2 fix 1 for the abstract, and audit 1's alternative F2 text for the
  [Ma2, Lemma 3.6] credit. `REVISIONS.md` gives the reasons, and each change with its location.
  - Not applied: optional suggestions audit 1 O2–O6 and audit 2 O2, because the instruction for revision 1 allows no other
    change. Audit 1 O1 is covered by audit 2 fix 3, audit 2 O1 by audit 1 F6; audit 2 O3 asks for no change.
  - `STATUS.md` corrected as both audits ask (audit 1 F6, audit 2 O4): [JNT] Lemma 4.6 and Proposition 4.7 also assume power
    growth. Credits paragraph and item 8 updated for F2, and the open-problems sentence for F5.
- `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code_audit1/` and `code_audit2/` were not changed by the writer.

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on `main.tex` md5 355c4ff9…, `main.pdf` md5 f6c8b613…,
19 pp.: audit 1 — only the seven listed lines changed, byte-identical rebuild; audit 2 — its three fixes applied, the [Ma2] credit matches JNT TeX lines
912–923, clean build). Credit as recorded in `targets/phi-symmetric-measures/AUDIT.md`: N059 SOLVED (no for d ≥ 2, yes on the line); the planar
examples, Lemma T and Theorem E (= Theorem P) new as far as we can tell. Marked final 2026-12-08 07:20 PT.

(History) **Awaiting confirmation of revision 1 by both paper auditors** (`main.tex` md5 355c4ff9…, `main.pdf` md5 f6c8b613…, 19 pp.).

(History) Awaiting two independent paper audits (`main.tex` md5 29fba21c…, `main.pdf` md5 d978f08a…, 19 pp.); both audits
returned PASS WITH FIXES.
