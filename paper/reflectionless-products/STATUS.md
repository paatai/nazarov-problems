# Status — paper/reflectionless-products

- Target: reflectionless-products (P111-Q2; problem N060).
  - The source is B. Jaye, F. Nazarov, M. C. Reguera and X. Tolsa, *The Riesz transform of codimension smaller than one
    and the Wolff energy*, Mem. Amer. Math. Soc. 266 (2020), no. 1293 (doi:10.1090/memo/1293), arXiv:1602.02821v2. The
    passage is in §5 "The general scheme: Finding a large Lipschitz oscillation coefficient", p. 16 of arXiv v2 (TeX
    source `data/src/P111/main.tex`, l. 514).
  - §1.1 quotes the whole passage verbatim, from "Examples of diffuse measures with restricted growth at infinity …" to
    "This, however, remains an interesting open problem." (checked against `data/src/P111/main.tex` l. 514 and
    `data/pdf/P111.txt`). The TeX reference "Theorem \ref{thm}" is printed as Theorem 4.1 (p. 14); §1.1 paraphrases it
    after the quote.
  - Every number cited from [JNRT] is a printed number of arXiv:1602.02821v2, and the bibliography entry says so: §2
    (p. 6; measures, Lip₀), §3.2 (p. 9; diffuse measures), (3.1) (absolute convergence of the pairing), §3.5 (p. 13;
    reflectionless measures), Theorem 4.1 (p. 14), §5 (p. 16). PDF page numbers equal printed page numbers in arXiv v2.
  - [JN2] numbers are those of arXiv:1507.08329v1, checked against `data/src/P104/main.tex` and `data/pdf/P104.txt`:
    Proposition 3.3 (for s ∈ (d−1, d) the only nice reflectionless measure is zero; TeX l. 383, PDF text l. 426),
    Lemma 10.1 (p. 25), Proposition 10.2 and its proof by coordinate tests, Remark 10.3 (arcsine density on a segment).
    "Nice" is defined in §2 (TeX l. 236): Λ-nice means μ(B(x,r)) ≤ Λr^s for every ball, and nice means Λ-nice for some
    Λ > 0. Since revision 1, §1.2 says exactly this.
    [JN1] (arXiv:1409.8556v1) is cited without numbers.
- Answer, with the scope of `targets/reflectionless-products/AUDIT.md` (coordinator's verdict, 2026-12-08 08:09 PT):
  **N060 is PARTIAL (modest).**
  - JNRT list examples and call a full description "an interesting open problem"; they conjecture nothing. The
    "conjectural list" (L_cat) of `catalog/papers/P111.md` and `catalog/openness/B_riesz.md` was the catalogue's inference
    (its wording has been corrected there, according to `AUDIT.md`), and the paper shows that this list is incomplete. §1.1
    says: "The passage lists examples ("include"); it gives no proofs, and it does not assert or conjecture that the list
    is complete. Accordingly, nothing in this paper disproves a conjecture of [JNRT]." The paper does not mention the
    catalogue.
  - The full description remains open. The abstract ("We do not give such a description, and the problem remains open";
    its last sentence names the full-support, half-space and gap questions as open), §1.1 ("We do not give a full description
    of the reflectionless measures"), §1.5 Scope ("This paper does not give a full description … this remains open, even
    for product measures"; full support, one-sided support, ends of gaps, mixed measures; non-product measures not
    studied) and §8 (first sentence: "A full description …, which [JNRT] call an interesting open problem, remains open,
    also for product measures"; Problems 1–5) all say this.
  - Proved: the reduction of product measures to the line (Theorem A); examples (Proposition B, folklore; Theorems C, D
    and Corollary E, new as far as we can tell but elementary); two rigidity statements (Theorem F, Proposition H) and a
    warning example (Proposition G). Mixed slab-and-hyperplane configurations are numerical evidence only (§8.2) and
    appear as Problem 4. Global uniqueness for arbitrary periodic weights appears only as Remark 4.4(b), not claimed.
- Paper: `main.tex` / `main.pdf`, revision 1, **20 pp.**, titled "Reflectionless measures for Riesz transforms of
  codimension smaller than one: product measures" (short title "Reflectionless product measures").
  - `main.tex` md5 **e35809192222fc94b2c5cf9d10759adf**, `main.pdf` md5 **3df94d5b95085339465a25632bf15b59** (revision 1).
  - Revision 0 had `main.tex` md5 690cad7f7e1f4907bfd15428962ac43e and `main.pdf` md5 dfa7fc120695d11d3f95f74708f55f83,
    also 20 pp. Revision 1 applies the three required fixes of the two paper audits (§1.2, the paragraph after
    Corollary E, Remark 4.4(a)); `REVISIONS.md` lists them with their locations. No statement, proof step or constant
    changed otherwise, and the numbering is unchanged.
  - The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart), with no affiliation, address or
    email. `\NoCaseChange` is the LaTeX kernel command; none of the existing papers defines it, and neither does this one.
    The PDF Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty; Title is the paper title. hyperref is
    loaded with `hidelinks` and `hypertexnames=false`. The preamble is that of `paper/phi-symmetric-measures/main.tex`
    (amsart, one shared counter, lettered environments `thmL` and `corL`), plus a lettered `propL` environment, with its own
    notation macros, minus the `question` and `definition` environments (unused here).
  - Built with four pdflatex passes (revision 1 as well): no warnings, no undefined references, no over- or underfull
    boxes. Auxiliary files removed. A rebuild from the same `main.tex` in /tmp gives a PDF that differs only in
    /CreationDate, /ModDate and /ID (checked again for revision 1).
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection), in the required wording; revision 1 left it, the author line and the PDF metadata
    unchanged. A search of `main.tex`, the PDF text, `code/`, `REVISIONS.md` and this file for company, product and lab
    names finds nothing else.
  - Numbering: the main results are lettered (Theorem A, Proposition B, Theorems C, D, Corollary E, Theorem F,
    Propositions G, H; stated in §1.3, proved in §§2 and 4–7). Everything else is numbered by section with one shared
    counter (equations included); Problems 1–5 are numbered separately. Remark 8.3 and §8.3 share the number 8.3.
  - Structure:
    - §1: the problem (verbatim quote, paraphrase of [JNRT, Theorem 4.1], framing), definitions (§1.2: JNRT's class,
      [JN2, Prop. 3.3], product measures, the kernel k(t) = sign(t)|t|^{−β} with k(0) = 0, the field (1.3), (H1),
      ℓ_ν, k-reflectionless), results A–H (§1.3), method and relation to earlier work (credits, §1.4), scope (§1.5),
      organization (§1.6);
    - §2: (2.1)–(2.3), Lemma 2.4, Lemma 2.5 ((2.6), (2.7)), Proposition 2.8, proof of Theorem A, Remark 2.9;
    - §3: Lemmas 3.1, 3.2 ((3.3)), 3.4, Corollary 3.5 (§3.1); Lemma 3.6, Corollary 3.7, Remark 3.8 (§3.2, periodic kernel);
    - §4: proofs of Proposition B and Theorem C, Remark 4.1, Lemma 4.2, Proposition 4.3, proofs of Theorem D and
      Corollary E, Remark 4.4;
    - §5: Lemma 5.1, proof of Theorem F, Remark 5.2;
    - §6: proof of Proposition G, Remark 6.1;
    - §7: proof of Proposition H, Remark 7.1;
    - §8: §8.1 Problems 1–5 with Lemma 8.1 and the gap paragraph; §8.2 Lemma 8.2, Remark 8.3, Lemma 8.4 and the numerical
      evidence; §8.3 numerical checks (a)–(h).
- Written from `targets/reflectionless-products/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`; scripts from `code_A/` and `code_hostile/`. Numbering map (constructor → paper):
  - Theorem R → Theorem A. Lemma 1.0 → Lemma 2.4; Lemmas 1.1, 1.1′ → Lemma 2.5(a), (b) ((2.6), (2.7)); Proposition 1.2 →
    Proposition 2.8.
  - Lemma 2.0 → Lemma 3.1; Lemma 2.1 → Lemma 3.2; Lemma 2.2 → Lemma 3.4; Corollary 2.3 → Corollary 3.5. Lemma 2.4
    (symmetric sums) → replaced by the periodic kernel, Lemma 3.6 and Corollary 3.7. Lemma 2.5 (weak limits) → not included.
  - Proposition 3.1 and Corollary 3.2 → Proposition B. Theorem 3.3 → Theorem C (+ Remark 4.1). Theorem 3.4 → Theorem D,
    with its lattice-type step as Proposition 4.3; Lemma 3.5 → Lemma 4.2. Corollary 3.6 → Corollary E.
  - Proposition 4.1 and Corollary 4.2 → Theorem F (in the stronger form of blind H5) and Lemma 5.1.
  - Proposition 5.1 → Proposition G (+ Remark 6.1). Proposition 6.3 → Proposition H (+ Remark 7.1).
  - Lemma 6.1 → Lemma 8.1. Lemma 6.4 → Lemma 8.2. Statement (P) → Remark 8.3. Proposition 6.2 → Lemma 8.4 (the
    implication) and the numerical evidence in §8.2. Open questions → Problems 1–5.
  - Hostile §3 (global convexity) → Remark 4.4(b) (not claimed) and §8.3(c).

## Audit fixes and where they are applied
- F1 (framing): §1.1 (paragraph after the paraphrase of Theorem 4.1), abstract (first three sentences), §1.5, §8 (first
  sentence). The paper says that JNRT list examples and conjecture nothing; it does not mention the catalogue.
- F2 (context for Corollary 3.2): paragraph after Proposition B (μ_{a,b} is symmetric about each point of its support;
  [Ma, p. 283] for d = 2; "we regard Proposition B as folklore"; [SM, Theorem A] with φ = 1_{[0,1)} identifies the
  measures on ℝ in Proposition B as the symmetric measures on ℝ); abstract ("a folklore example"); §1.4 (the measures on
  the line with unequal gaps in Theorems C and D are not symmetric).
- F3 ("no finite list"): Corollary E (finitely or countably many locally Lipschitz maps from open subsets of ℝ^{M_j},
  M_j ≤ N, miss points of Z in every neighbourhood of (0,0)); the paragraph after Theorem D (invariance under translations
  and scalings of the weights; modulo these, N−1 weight ratios); Theorem D(i) (injectivity of the parametrization);
  abstract ("in a sense made precise in Corollary E").
- F4 (attribution of Proposition 4.1): §1.4, second paragraph, and Remark 5.2(a): [JN2, Proposition 10.2] with
  [JN2, Lemma 10.1]; the case d = 1 with atoms; the statement in ℝ^d needs Theorem A.
- F5 (Lemma 6.4 citation): proof of Lemma 8.2 ([Dy, Theorem 1, formulas (4) and (5)]) and the paragraph after it (the
  case N = 1 of [Ge, Theorem 5.2 and (5.5)]); §1.4, third paragraph.
- F6 (remark after Proposition 6.3): Remark 7.1(a) (the lattice δ_ℤ).
- F7 (statement (P)): Remark 8.3, proved for every j from [Dy, Theorem 1] and the discussion following it.
- F8(i) (attribution of Proposition 5.1): §1.4, second paragraph, and Remark 6.1(b) ([JN2, Remark 10.3]). F8(ii) and
  F8(iii) are not included (item 8 below).
- F9 (cosmetic): the operator norm s|z|^{−s−1} of DK(z) in the proof of Lemma 2.5; the dominating function in the proof
  of Lemma 4.2 (u^{β−1}e^{−u}/sin²θ for the integrand; with the prefactor sin θ this is the auditor's u^{β−1}e^{−u}/sin θ); Theorem F
  uses bounded clamps, so the integrands are bounded; Proposition H does not assume (H1) in its main statement.
- F10 (optional global convexity): Remark 4.4(b), explicitly "not claimed"; numerics in §8.3(c).
- Hostile §10, framing conditions 1–4: (1) §1.1; (2) Corollary E and the paragraph after Theorem D; (3) §1.2 (the class
  of diffuse measures with restricted growth; no boundedness of the Riesz transform; [JN2, Proposition 3.3]); (4) §1.4,
  §1.5 and the paragraph after Proposition B.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md` (hostile audit + blind reconstruction H1–H7 +
coordinator's verdict). "Hostile only" means VALID in the hostile audit but not among H1–H7.

| Item | Statement | Source in target files | Status |
|---|---|---|---|
| §1.1 | Verbatim quote of [JNRT, §5] (p. 16); paraphrase of [JNRT, Theorem 4.1] (p. 14); JNRT conjecture nothing | `data/src/P111/main.tex` l. 514, `data/pdf/P111.txt`; NOTE §1; hostile §9 (no "conjectur" in the TeX except an unrelated context) | checked against the source |
| §1.2 | JNRT's definitions; [JN2, Prop. 3.3]; product measures, k, field (1.3), (H1), ℓ_ν | JNRT §§2, 3.2, 3.5, (3.1); NOTE §2; constructor §1 | definitions as in the source; [JN2, Prop. 3.3] checked in P104 (item 5). Revision 1: "nice" in [JN2] is exactly μ(B(x,r)) ≤ Λr^s, which m_d violates for large r and the two examples made of hyperplanes for small r (audit 1 F1, audit 2 Fix 1) |
| Thm A | μ = m_{d−1}⊗ν diffuse; restricted growth ⟺ restricted growth of ν; ⟨R(fμ),1⟩_μ = c_{d,s} ℓ_ν(F) e_d | constructor Thm R; blind H1; hostile §1 | verified; new as far as we can tell, routine |
| Lemmas 2.4, 2.5, Prop. 2.8 | diffuseness and growth of products; local formulas (2.6), (2.7); the pairing identity | constructor Lemmas 1.0, 1.1, 1.1′, Prop. 1.2; blind H1; hostile | verified |
| Remark 2.9 | (a) parallel components vanish; (b) rigid motions; (c) translation-invariant measures are products | (a) constructor, blind H1 | (a) verified; (b), (c) elementary additions |
| Lemmas 3.1, 3.2, 3.4, Cor. 3.5 | field and its differences; truncated field (3.3); pointwise criterion under (H1); discrete measures | constructor Lemmas 2.0–2.2, Cor. 2.3; hostile | verified |
| Lemma 3.6, Cor. 3.7, Remark 3.8 | periodic kernel Φ_P (Hurwitz zeta form); equations E(q) = Σ_σ c_σ Φ_P(q − q_σ); dilations | replaces constructor Lemma 2.4; hostile `periodic_tools.py` method (A) | writer's toolbox, proved in the paper (item 3) |
| Prop. B | c m_1, c δ_p and two-weight lattices are k-reflectionless; μ_{a,b} reflectionless | constructor Prop. 3.1, Cor. 3.2; blind H2; hostile F2 | verified; folklore ([Ma, p. 283], [SM, Theorem A]) |
| Thm C | explicit three-periodic family with unequal gaps, δ ∈ (−1/4, 1/2), a = −A_2(δ), b = A_1(δ) | constructor Thm 3.3; blind H3; hostile (numerics) | verified; new as far as we can tell, elementary |
| Remark 4.1 | (a) within the three-class ansatz with δ ∈ (−1, 1/2), Theorem C lists all positive solutions; (b) limits; (c) ratios | — | writer's additions, elementary (item 3) |
| Lemma 4.2 | S(θ) = Σ n^{−β} sin nθ > 0 on (0, π), integral formula | constructor Lemma 3.5; hostile; F9 | verified |
| Prop. 4.3 | equally spaced N-periodic weights: k-reflectionless ⟺ w_{j+2} = w_j | constructor Thm 3.4 (lattice-type solutions); hostile | hostile and constructor; blind H4 gave only the dimension bound (item 2) |
| Thm D | injectivity; Z ∩ U_0 real-analytic of dimension N+1; arithmetic progressions (dimension 3 or 2); N ≥ 3 vs N = 2 | constructor Thm 3.4; blind H4; hostile F3, F9 | verified |
| Cor. E | no finite list of finitely parametrized (locally Lipschitz, ≤ N parameters) families | constructor Cor. 3.6; hostile F3 | verified with F3; formulation and Hausdorff-measure proof by the writer (item 3). Revision 1: the paragraph after it excludes countable lists only with a common bound on the number of parameters (audit 1 F3) |
| Remark 4.4 | (a) Theorem C inside Theorem D, examples with pairwise distinct weights; (b) global description | (b) hostile F10, §3 | (a) elementary; since revision 1 "pairwise distinct weights" in place of "w_1 ≠ w_2", which does not exclude translates of the measures of Theorem C (audit 1 F2); (b) not claimed, numerics only (item 4) |
| Lemma 5.1 | Q_ν(g) = 2ℓ_ν(g); for finite ν, Q_ν(g) = 0 for bounded Lipschitz g | constructor Prop. 4.1 Steps 0–1; blind H5 | verified; clamp version from blind H5 |
| Thm F | finite k-reflectionless ν ≠ 0 is c δ_p (no moment condition); slab ⇒ one hyperplane | constructor Prop. 4.1, Cor. 4.2; blind H5 (stronger); hostile F4, F9 | verified; mechanism of [JN2, Prop. 10.2] |
| Remark 5.2 | (a) attribution; (b) role of finiteness | hostile F4 | F4 applied |
| Prop. G | t_+^{β/2−1}: zero field on (0, ∞), unique exponent, ℓ_ν(g) = Θ g(0), Θ = π cot(πβ/2) B(β/2, 1−β); half-space measure in ℝ^d | constructor Prop. 5.1; blind H6; hostile F8 (Θ by brute force) | verified; phenomenon of [JN2, Remark 10.3] |
| Remark 6.1 | (a) (H1) fails near 0, ∫₀^∞\|1−u\|^{−β}u^λ du = 2B(β/2, 1−β); (b) contrast with Lemma 8.2; [JN2, Remark 10.3] | (b) hostile F8(i) | (a) writer's computation (item 3); (b) F8(i) |
| Prop. H | 1-periodic ν with W_ν constant Lebesgue-a.e. ⇒ ν = ν([0,1)) m_1 | constructor Prop. 6.3; blind H7; hostile F6, F9 | verified; new as far as we can tell, routine |
| Remark 7.1 | (a) δ_ℤ: "Lebesgue-a.e." cannot be replaced by "ν-a.e."; (b) every period P | (a) hostile F6 | (a) F6; (b) elementary (item 3) |
| Problems 1–5 | full support; one-sided support; gaps; mixed measures; beyond products | NOTE; constructor §6; `AUDIT.md` ("Open") | open |
| Lemma 8.1 | W_ν strictly decreasing on gaps, W_ν′ = −β∫\|t−τ\|^{−1−β}dν | constructor Lemma 6.1; hostile | hostile only (item 1) |
| Paragraph after Lemma 8.1 | limits at the ends of a gap; atoms give ±∞; under (H1) both limits cannot equal the constant | — | writer's, elementary (item 3) |
| Lemma 8.2 | ∫_{−1}^{1} k(x−v)(1−v²)^{β/2}dv = C_β x, C_β = πβ/sin(πβ/2) | constructor Lemma 6.4; hostile F5 | hostile only; proof via [Dy, Theorem 1], [Ge] (item 1) |
| Remark 8.3 | F_j is an odd polynomial of degree 2j+1 | constructor (P); hostile F7 | hostile only; proved from [Dy] (item 1) |
| Lemma 8.4 | slabs alternating with atoms: F_ν = 0 a.e. on (−l, l) ⇒ k-reflectionless | constructor Prop. 6.2 (the implication); hostile ("the implication is VALID") | hostile only (item 1) |
| §8.2 evidence | densities for b = 1, β ∈ {0.3, 0.5, 0.8}, l ∈ {0.05, 0.2, 0.35}, n = 6; l = 0.45 not converged; small-l heuristic | constructor Prop. 6.2, `code_A/` | evidence only; the heuristic is labelled as such |
| §8.3 | numerical checks (a)–(h) | `code/` | evidence only |

## Items flagged for the paper auditors
1. **Hostile only (not in the blind reconstruction H1–H7):** Lemma 8.1, Lemma 8.2, Remark 8.3, Lemma 8.4. Each has a full
   proof in the paper. Lemma 8.2: integration by parts reduces it to the pointwise identity of [Dy, Theorem 1, formulas (4)
   and (5)] (d = 1, α = β, p = β/2; the hypergeometric factor equals 1 and B(−β/2, 1+β/2) = −π/sin(πβ/2)). Remark 8.3:
   the same integration by parts for (1−v²)_+^{β/2}v^{2j}, and the statement after [Dy, Theorem 1] that the fractional
   Laplacian of P(x)(1−x²)_+^{β/2} is a polynomial of degree deg P on (−1, 1) (the derivation indicated in hostile F7).
   Lemma 8.4: ν satisfies (H1), F_ν = 0 a.e. on the slabs by hypothesis, and F_ν(1/2) = 0 because the reflection
   σ ↦ 1 − σ preserves ν|_{[0,1)} up to a null set while Φ_1 is odd; then Lemmas 3.4 and 3.6(v) apply. The proof of
   Lemma 8.4 is written by the writer; the constructor's Proposition 6.2 states the implication.
2. **Proposition 4.3 and Theorem D(iii)** (exact characterization w_{j+2} = w_j of the equally spaced members): from the
   constructor's proof of Theorem 3.4 and the hostile audit; the blind reconstruction proved only that these members form a
   subspace of dimension ≤ N − 1. The proof in the paper uses Lemma 4.2 and a discrete Fourier argument.
3. **Writer's additions**, each proved in the paper: the convention k(0) = 0 and the periodic-kernel toolbox (Lemma 3.6,
   Corollary 3.7, Remark 3.8) in place of the constructor's symmetric sums; Remark 2.9(b), (c); Remark 4.1(a)–(c); the
   formulation of Corollary E and its proof by Hausdorff measure; Remark 4.4(a); Lemma 5.1 in the clamp form (following
   blind H5); Remark 6.1(a); Remark 7.1(b); the paragraph after Lemma 8.1, including the statement that a positive answer to
   Problem 3 for measures satisfying (H1) would follow if W_ν had to tend to the constant at a non-atomic end of a gap; the
   formulations of Problems 1–5; the small-l heuristic in §8.2 (labelled heuristic, not used). Revision 1 corrected
   two of these passages: Remark 4.4(a) (audit 1 F2) and the last sentence of the paragraph after Corollary E (audit 1
   F3).
4. **Remark 4.4(b)** (one configuration, up to translation, for every positive periodic weight sequence): the hostile
   audit's observation (F10, sketch in its §3); stated as "not claimed", with the numerics of §8.3(c). Remark 4.4(b) (the
   equations as critical points of a periodic energy with a convex pair potential) and §1.4 (equilibrium equations of a
   periodic system of weighted particles) carry no citation. The hostile audit's literature pointers on one-dimensional
   Riesz gases (Ventevogel 1978; Sandier–Serfaty; Bétermin–Knüpfer–Nolte) were not checked here and are not cited.
5. **Citations checked only partly or differently from the audits:**
   - [JN2, Proposition 3.3]: the hostile audit (§9.2) attributes the non-existence of nice reflectionless measures for
     s ∈ (d−1, d) to "JN I (arXiv:1309.6661), Prop. 1.3". The paper cites [JN2, Proposition 3.3], checked in the source
     (see the Target bullet at the top).
   - [Dy]: the paper uses the numbering of arXiv:1103.3387v2 (Theorem 1, formulas (4) and (5), and the discussion after
     Theorem 1; checked in the arXiv PDF, kept in /tmp only), and the bibliography entry says so. The hostile audit cites
     the journal version ("(1.5)", "the remark on p. 537").
   - [Ge, Theorem 5.2 and (5.5)]: checked in a scan of the journal article (kept in /tmp only).
   - [Ma, p. 283]: checked only against the verbatim excerpt in `targets/phi-symmetric-measures/NOTE.md` (item K9) and
     hostile F2; the book itself was not accessed.
   - [KP]: cited without a theorem number, for the real-analytic implicit function theorem.
6. **Companion papers.** [RG] is `paper/reflectionless-growth/`. Its `STATUS.md` (revision 1) gives the title "Isolated
   clusters and gaps in reflectionless measures for Riesz transforms", but its `main.tex` now has "Power growth of
   reflectionless measures for Riesz transforms": the title was changed in the commit fd9acd39, and the working tree had
   further uncommitted edits to that file at the time of writing. [RG] uses the current title. The paper cites [RG] once,
   without result numbers ("The same virial mechanism is the starting point of the companion paper [RG] on nice
   reflectionless measures", §1.4), which is accurate for the current version. The title should be checked again when that
   paper is final. [SM] is `paper/phi-symmetric-measures/` (title as in its `main.tex`); only its lettered Theorem A is
   cited, with φ = 1_{[0,1)} ∈ 𝔉. Rechecked when this paper was marked final (2026-12-08 10:18 PT): [RG] (version 2) and
   [SM] are final, and the titles in their `main.tex` equal the bibliography entries.
7. **Literature statements** rest on hostile §9 (citing works of JNRT, JN I/II, ENV, Prat–Tolsa, Reguera–Tolsa,
   symmetric measures, Cauchy-transform reflectionless measures, Riesz gases): "We are not aware of other examples of
   reflectionless measures for the s-Riesz transform, s ∈ (d−1, d), in the literature" (§1.4), "new as far as we can tell"
   for Theorem A, Theorems C and D, and Proposition H (§1.4), and "Every reflectionless measure … known to us is the
   image of a product measure" (Problem 5).
8. **Not included:** hostile F8(ii) (β-harmonicity of t_+^{β/2−1}) and F8(iii) (M. Riesz's equilibrium density
   (1−v²)^{β/2−1} of an interval, with zero free field; hostile `check_interval_equilibrium.py`), since neither is used;
   constructor Lemma 2.5 (weak limits).
9. **Numerical scripts:** the source `code_hostile/periodic_tools.py` states a tail error O(M^{−3−β}); its own self-test
   shows errors of the same sign in both tails, of size 4.1·10^{−7} at M = 50 and 1.7·10^{−9} at M = 500 (β = 0.4, P = 3),
   consistent with O(M^{−2−β}) per class of atoms. The copy in `code/` states O(M^{−2−β}) and prints the self-test for
   M = 50 and 500; the scripts use M = 20000 or 6000. Only the docstring and the self-test output changed, so no number
   quoted in the paper is affected. In
   `check_periodic_families.py` the Newton loop now stops before the update once |G| < 10^{−12}; hence |G| ≤ 3.7·10^{−13}
   (the hostile run printed 3·10^{−14}), and the paper says |G| ≤ 4·10^{−13}.

## Credits (as printed in §1.4)
As in `audit_hostile.md` §11 and `AUDIT.md`: Theorem A new as far as we can tell, but routine; Proposition B folklore
([Ma, p. 283]; [SM, Theorem A] for the one-dimensional symmetric measures); Theorems C and D new as far as we can tell,
but elementary, and their measures on the line with unequal gaps are not symmetric; Theorem F uses the mechanism of
[JN2, Proposition 10.2] with [JN2, Lemma 10.1], and the clamps remove the energy hypothesis; the phenomenon of
Proposition G is pointed out in [JN2, Remark 10.3] for the arcsine density; Proposition H new as far as we can tell, but
routine; Lemma 8.2 is the case N = 1 of Getoor's formula [Ge, Theorem 5.2 and (5.5)], used in the pointwise form of
[Dy, Theorem 1]; the virial mechanism is also the starting point of [RG]; no other examples in the literature are known
to us. §1.4 also describes the equations as the equilibrium equations of a periodic system of weighted particles with
pair interaction −|t|^{1−β}.

## Audit record
- Before the paper: `targets/reflectionless-products/AUDIT.md` (hostile audit with fixes F1–F10, blind reconstruction
  H1–H7, coordinator's verdict 2026-12-08 08:09 PT): N060 PARTIAL (modest).
- Paper audits and revision 1:

| Item | File (md5) | Version | Verdict / result | Required fixes | Optional suggestions |
|---|---|---|---|---|---|
| Paper audit 1 | `AUDIT_paper_1.md` (45b7ba058df2feec6d800272d92205f6) | revision 0: `main.tex` 690cad7f…, `main.pdf` dfa7fc12… | **PASS WITH FIXES**: the mathematics is correct and complete; every result stated as proved, including flagged items 1 and 2, verified line by line; independent computations in `code_audit1/`; the nine `code/` outputs reproduced byte for byte; PDF identical after masking dates and /ID | 3 (§9), all wording: F1 (§1.2, the "nice" sentence), F2 (Remark 4.4(a), pairwise distinct weights), F3 (paragraph after Corollary E, a common bound for countable lists) | §10, four remarks |
| Paper audit 2 | `AUDIT_paper_2.md` (94ba6868f0f4f58f08768a96d4942227) | revision 0: `main.tex` 690cad7f…, `main.pdf` dfa7fc12… | **PASS WITH FIXES**: no error in any statement, proof, constant or numerical claim; analytic core re-derived independently (`code_audit2/`); framing, credits and scope accurate; the nine `code/` outputs reproduced; rebuild identical up to dates and /ID | 1: Fix 1 (§1.2, the "nice" sentence) = F1 | §5 (a)–(c) |
| Revision 1 | `REVISIONS.md` | `main.tex` e3580919…, `main.pdf` 3df94d5b…, 20 pp. | the three distinct required fixes applied with the auditors' texts verbatim; for §1.2, audit 1's text (reason in `REVISIONS.md`) | F1 = Fix 1, F2, F3 | none applied |
| Re-review 1, audit 1 | `AUDIT_paper_1.md`, appendix "Re-review of revision 1" (file md5 now 57054751e5b0fa9ac4932bc4f2abd794) | revision 1: `main.tex` e3580919…, `main.pdf` 3df94d5b… | **PASS**: the diff against ce28f89 changes exactly l. 78, 186 and 573; applying F1–F3 verbatim to the audited file gives the revised `main.tex` byte for byte; four-pass /tmp build clean, 20 pp., identical to `main.pdf` after masking dates and /ID; md5 values correct | none | §10 remarks remain optional |
| Re-review 1, audit 2 | `AUDIT_paper_2.md`, appendix "Re-review of revision 1" (file md5 now 198484ed072239defc5c024d01554b5b) | revision 1: `main.tex` e3580919…, `main.pdf` 3df94d5b… | **PASS**: the §1.2 text (audit 1's wording) is exactly the definition of [JN2] and as precise as Fix 1; F2 and F3 checked and correct; nothing else changed; clean /tmp rebuild identical to `main.pdf` up to dates and /ID; md5 values match | none | §5 remarks remain optional |

Changes in the paper (revision 1; line numbers of revision 0, unchanged in revision 1):
1. §1.2, l. 78 (audit 1 F1 and audit 2 Fix 1). The sentence now says that nice in the sense of [JN2] means
   μ(B(x,r)) ≤ Λr^s for all balls B(x,r) and some Λ > 0, and that m_d violates this bound for large r and the two examples
   made of hyperplanes for small r. Before, it said "among other things" and "for small r" for all three examples.
2. Paragraph after Corollary E, l. 186 (audit 1 F3). It now reads "no finite list of such families, and no countable list
   of such families with a common bound on the number of parameters, contains all reflectionless product measures".
3. Remark 4.4(a), l. 573 (audit 1 F2). It now uses Theorem D(ii) to obtain configurations near the lattice whose three
   weights are pairwise distinct, in place of w_1 ≠ w_2. It notes that translations and scalings preserve "two of the three
   weights in a period are equal", and it gives the weights w = (1, 1.1, 0.95) of the example in §8.3(b).

No statement, proof or constant changed, and the numbering is unchanged. (2.7) moves from p. 6 to p. 7, and §8.2 and
Lemma 8.2 from p. 17 to p. 18; every other label is on the same page as in revision 0.

## References
Nine items. Each DOI was checked against its Crossref record (2026-12-08), and each arXiv identifier and version against
the arXiv API. Revision 1 did not change the bibliography.
- [Dy] Fract. Calc. Appl. Anal. 15 (2012), no. 4, 536–555, doi:10.2478/s13540-012-0038-8; arXiv:1103.3387v2 (cited
  numbers refer to this version, as the entry says).
- [Ge] Trans. Amer. Math. Soc. 101 (1961), no. 1, 75–90, doi:10.1090/S0002-9947-1961-0137148-5.
- [JN1] J. Anal. Math. 135 (2018), no. 2, 599–638, doi:10.1007/s11854-018-0047-6; arXiv:1409.8556v1.
- [JN2] J. Eur. Math. Soc. 21 (2019), no. 2, 549–583, doi:10.4171/JEMS/844 (Crossref lists the issue date 2018-11-02;
  volume 21 is the 2019 volume); arXiv:1507.08329v1 (cited numbers refer to this version).
- [JNRT] Mem. Amer. Math. Soc. 266 (2020), no. 1293, doi:10.1090/memo/1293; arXiv:1602.02821v2 (cited numbers refer to
  this version).
- [KP] 2nd ed., Birkhäuser Advanced Texts, Birkhäuser, Boston, 2002, doi:10.1007/978-0-8176-8134-0.
- [Ma] Cambridge Studies in Advanced Mathematics 44, Cambridge University Press, 1995, doi:10.1017/CBO9780511623813.
- [RG], [SM]: companion preprints, 2026, with the titles of `paper/reflectionless-growth/main.tex` and
  `paper/phi-symmetric-measures/main.tex` (item 6).

## Reproducibility (`code/`)
Python 3.12 with mpmath 1.3, numpy and scipy; the output of each script `X.py` is `X_output.txt` next to it (the naming of
the companion papers); the directory is 88 KB. Evidence only; no proof uses it. Runtimes from one parallel run of all nine
scripts (wall clock). Both paper auditors reran all nine scripts and obtained identical outputs. Revision 1 did not change
`code/`.
- `periodic_tools.py` (0.6 s; §8.3(h)): method (B), the absolutely convergent sums of Lemma 3.1(b) with midpoint tails, and
  method (A), the Hurwitz kernel of Lemma 3.6(i) and Corollary 3.7; self-test 4.1e−07 (M = 50), 1.7e−09 (M = 500).
  From `code_hostile/periodic_tools.py`: docstrings (paper numbering, corrected tail order), a second self-test value.
- `check_three_periodic.py` (1.0 s; §8.3(a), Theorem C, Remark 4.1): 35 sample points, max |direct − zeta| = 4.85e−11;
  δ = −0.26: A_2 = +1.8386e−02; differences ≤ 6.4e−12 (B), Hurwitz fields ≤ 9.1e−13 (A); control 0.0131–0.1266; ratios
  4.5525063675, 0.4748488115, 29.9105889815 (and 0.1378601387, 148.0188506959). From `code_hostile/check_thm33.py`:
  docstrings, labels, a counter of sample points; a sample point that the source skipped (δ = 0.6) removed.
- `check_periodic_families.py` (9.4 s; §8.3(b), Theorem D, Lemma 4.2): Jacobian vs circulant ≤ 7.19e−08, eigenvalues
  match (including 0); Newton |G| ≤ 3.7e−13, Hurwitz field spread ≤ 1.0e−11, gaps 1.031067, 1.007622, 0.961312 (β = 0.3,
  N = 3, w = (1, 1.1, 0.95)); N = 2: 3.5e−12, transversal derivatives −2.9422, −4.1807; S > 0 on the grid for five β, and
  integral vs polylogarithm ≤ 1.7e−21. From `code_hostile/check_thm34.py`: A(θ) = 0 at θ ∈ 2πℤ; the integral of
  Lemma 4.2 with the substitution u = v^{1/β} (accurate also for β = 0.05); the Newton stopping rule (item 9); names.
- `check_global_uniqueness.py` (4.4 s; §8.3(c), Remark 4.4(b)): residual ≤ 3.2e−12, spread over four starts ≤ 6.6e−13,
  Hurwitz field ≤ 2.5e−10, gaps 0.199929–1.860777. From `code_hostile/check_global_convexity.py`: docstring (illustration,
  not a claim), names.
- `check_reduction_halfline_fourier.py` (29.6 s; §8.3(d), Theorem A, Propositions G and H): c_{d,s} for four (d, s) and
  Fourier coefficients of Φ_1, 12 digits each; V(1.7) for γ = λ ∓ 0.05, λ: sign change, |V(λ)| ≤ 5.5e−30; Θ vs closed
  form ≤ 6.3e−30; ℓ_ν(g) from (2.7): 16.474873 (β = 0.5), 6.980081 (β = 0.8), equal to Θ. From
  `code_hostile/check_misc.py`: 30 digits instead of 20; V by quadrature with singularity-removing substitutions; e(x) via
  Gauss hypergeometric functions (two formulas on (0, 1), continuity at 1 checked); its Lemma 6.4 and Getoor-constant
  checks removed (the next script does them more accurately).
- `check_free_field.py` (1.0 s; §8.3(e), Lemma 8.2, Proposition G): max |F(x) − C_β x| ≤ 2.9e−30 (1.1e−24 at β = 0.99);
  singular integral vs π/sin(πβ/2) ≤ 1.6e−30; logarithmic integral vs Θ: 5.6e−28, 1.9e−29. From
  `code_hostile/check_lemma64_precise.py`: the near part as a second difference evaluated with expm1/log1p, the part
  |v| > 1 in closed form.
- `check_free_field_polynomials.py` (1.0 s; §8.3(f), Remark 8.3): deviations ≤ 1.2e−30, leading coefficients +2.075986 …
  +1.492789. From `code_hostile/check_P.py`: docstring and labels.
- `slab_atom.py` (2 min 0.3 s; §8.2, §8.3(g), Lemmas 8.2 and 8.4): linearity check (C_β to ten digits); for n = 6, residuals
  ≤ 2.24e−15 (l = 0.05), 2.23e−11–1.42e−10 (l = 0.2), 3.04e−07–1.77e−06 (l = 0.35), 1.38e−04–6.59e−04 (l = 0.45, not
  converged); slab masses as in §8.2; p > 0 on the grid in all cases. From `code_A/slab_atom.py`: docstrings and labels;
  C_β printed.
- `slab_atom_check.py` (5.3 s; §8.3(g)): β = 0.5, l = 0.2, n = 6, field ≤ 6.327e−11 at five points, field of the atoms
  alone 0.906879003218261. From `code_A/slab_atom_check.py`: docstring and labels.

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on `main.tex` md5 e3580919…, `main.pdf` md5 3df94d5b…, 20 pp.).
Credit as recorded in `targets/reflectionless-products/AUDIT.md` and printed in §1.4: Theorem A new as far as we can tell, but routine; Proposition B
folklore; Theorems C, D and Corollary E new as far as we can tell, but elementary; Theorem F by the mechanism of [JN2, Proposition 10.2]; Proposition H
new as far as we can tell, but routine. The full description remains open: N060 PARTIAL (modest). Marked final 2026-12-08 10:18 PT.

(History) Revision 0 was awaiting two independent paper audits; both returned PASS WITH FIXES. Revision 1 was awaiting confirmation by both paper
auditors; both re-reviews returned PASS.
