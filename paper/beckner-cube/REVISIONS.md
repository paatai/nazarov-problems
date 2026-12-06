# beckner-cube (P117-Q1): revisions after paper audits 1 and 2

- Audited version: `main.tex` (598 lines), `main.pdf` (12 pages).
- Revised version: `main.tex` (617 lines), `main.pdf` (13 pages).
- Both audits returned PASS WITH MINOR REVISIONS, and neither found a mathematical error.
- The mathematics of the main results is unchanged. All changes concern attribution, wording, one remark, the build, and the numerical code.
- Inputs: `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, the caveat in `targets/beckner-cube/AUDIT.md` (lines 36–37), and `targets/beckner-cube/blind_reconstruction_2.md` (§5).

## 1. Nayar–Rutkowski (2023): what could be read, and what it contains

**Reference.** P. Nayar and J. Rutkowski, *A short direct proof of the Ivanisvili–Volberg inequality*, in: R. Eldan, B. Klartag, A. Litvak, E. Milman (eds.), Geometric Aspects of Functional Analysis, Israel Seminar (GAFA) 2020–2022, Lecture Notes in Math. 2327 (2023), pp. 291–296, doi:10.1007/978-3-031-26300-2_10, Zbl 1548.42048. The publisher's name is omitted here and in the paper.

**Access: only pp. 291–292 could be read.**
- There is no arXiv version (arXiv API search by authors and title).
- The chapter is not open access, according to open-access indexes and the publisher's chapter page.
- The paper is not on the first author's publication page.
- No zbMATH review text is available.
- Two open citation indexes were queried for citing works that might describe the method; none was found, and one index was rate-limited.
- What was accessible: the abstract, the reference list, and the publisher's free preview of the first two pages. These contain the introduction and the statements of Lemmas 1 and 2.
- Not accessible: Sections 2 and 3 (pp. 292–296), which contain the proofs.
- The downloaded files were kept in `/tmp`, not in the repository.

**What pp. 291–292 contain.**
- The inequality proved is exactly Corollary 1.4: Re E(f + i|∇f|)^{3/2} ≤ Re(E f)^{3/2} for all real-valued f, with the same normalization of ∇.
- **Lemma 1 ("Main Inequality")**: for all real x, y, a, b,
  2M(x,y) ≥ M(x+a, √(a²+(y+b)²)) + M(x−a, √(a²+(y−b)²)), with M = Re(x+iy)^{3/2}.
  This is the case N = 1 of the two-point inequality (1.11) for this single function, with b ≠ 0 allowed. In other words, it is the conclusion of Theorem 1.3 for M = Re(x+iy)^{3/2} and N = 1.
- How the authors describe the earlier proofs and their own:
  - the proof in [IV20] uses "very technical reasoning involving multiple term concrete polynomials with large integer coefficients";
  - [INV18] gives "a short proof of (3) using certain minimax principle", which is "quite indirect";
  - "Here we give a short and direct proof of Lemma 1."
- **Lemma 2**: if M satisfies (3) and t ↦ M(x,t) is nonincreasing for t ≥ 0, then E M(f,|∇f|) ≤ M(E f, 0). This is the tensorization principle of [IV20]. For their M, the monotonicity follows from a formula (4) in Section 2.
- **Their references**: only Beckner (1989), [IV20] and [INV18]. Neither Davis nor Barthe–Maurey is cited, nor any other stochastic-calculus reference.

**Conclusion and resulting claim.**
- [NR23] contains the two-point inequality with b ≠ 0 for the one function Re(x+iy)^{3/2}, proved by an argument its authors call direct.
- Nothing in the readable pages points to a general criterion of the type of Theorem 1.3 (infinitesimal conditions implying the two-point inequality) or to a Brownian-motion argument. Since the proof section could not be read, this cannot be excluded.
- The paper therefore says only:
  - that, as far as we can tell, Theorem 1.3 is new *as a general criterion* for b ≠ 0;
  - that for Re(x+iy)^{3/2} its conclusion is a known two-point inequality, whose case N = 1 has a short direct proof in [NR23, Lemma 1];
  - how the two routes differ, using only facts stated on the readable pages: [NR23] proves Lemma 1 directly for this particular function, whereas here the inequality is an instance of a general criterion.

## 2. Required changes

### R1 (both audits): cite Nayar–Rutkowski and reword the "direct proof" claims

Audit 1 R1 and audit 2 R1 asked for the same thing: cite [NR23] as an earlier short direct proof of the p = 3/2 case (Corollary 1.4), and reword the abstract and the "direct proof" statements. They also asked to check the method of [NR23] before keeping the claim that Theorem 1.3 is new for b ≠ 0.

What was done:
- **Abstract.** "a short direct proof of the known case p = 3/2" became "a short proof, via the criterion, of the known case p = 3/2" (audit 1's wording).
- **§1.1** (old line 55). Added "…, and a short direct proof by Nayar and Rutkowski [NR23]" (audit 2's wording).
- **§1.3.** "With J = ℝ we obtain a direct proof of the case p = 3/2" became "…another proof…".
- **Corollary 1.4.** The header now reads [IV20, INV17, NR23].
- **Paragraph after Corollary 1.4** (old line 145). It now:
  - lists [NR23] ("by a short direct argument in [NR23]");
  - says that all these proofs pass through the two-point inequality (1.11) for Re(x+iy)^{3/2}, whose case N = 1 is [NR23, Lemma 1], proved there directly for this particular function;
  - says that Theorem 1.3 gives "another proof, without duality and without computer assistance, in which this two-point inequality is an instance of a general criterion". This is the one-sentence comparison audit 1 asked for.
- **Novelty paragraph** (old line 152). "Theorem 1.3 is new for b ≠ 0" became "Also as far as we can tell, Theorem 1.3 is new as a general criterion for b ≠ 0; for the particular function Re(x+iy)^{3/2} its conclusion is the known two-point inequality discussed after Corollary 1.4, whose case N = 1 has a short direct proof in [NR23, Lemma 1]". This is close to the alternative wording in audit 2 R1.6, made cautious because the proof in [NR23] could not be read (Section 1 above).
- **Bibliography.** Added [NR23] with editors, series, volume, pages and DOI, and without the publisher's name.

### R2 (audit 1, and the caveat in `targets/beckner-cube/AUDIT.md`): Remark 5.3 and the comparison of constants

Requests:
- Audit 1 R2: Remark 5.3 is weaker than the known sharp edge-isoperimetric inequalities; say so with references, or delete it.
- The task, from the caveat in AUDIT.md and blind reconstruction 2, §5.2: the statement "larger constant" (H_k'(R_k)^{p−1} against s_{p'}^p) must be restricted to what it means. For indicator functions at μ = 1/2, the real-valued Poincaré inequality of [INV17] gives the better bound (≈ 0.773 against ≈ 0.586 at p = 3/2). Table 1's comparison must be worded accordingly.

What was done:
- **Remark 5.3 is kept.** It now says it is included "only as an illustration of (1.9); it is weaker than known results, in two ways".
  - **(a)** Since |∇(2·1_A − 1)|² = w_A, [INV17, Theorem 1.1] gives Σ_x w_A^{p/2} ≥ s_{p'}^p (1 − |1−2μ|^p) 2^n. At μ = 1/2 this is better than the bound of Remark 5.3 for every p on the grid 1.01, …, 1.99 (numerically). At p = 3/2 it gives 0.773…·2^n against (2−√2)2^n = 0.585…·2^n. For p = 3/2 and μ ≤ 1/2, the bound of Remark 5.3 is the better one exactly when μ < μ_* ≈ 0.2503; this agrees with blind reconstruction 2, §5.2.
  - **(b)** Sharp edge-isoperimetric inequalities. With h_A as in [BIM], Σ_x w_A^β = 2^n(E h_A^β + E h_{A^c}^β). The sharp bound E h_A^β ≥ μ(log₂(1/μ))^β (μ ≤ 1/2, equality for subcubes) holds by:
    - [BIM27, Theorem 1.1] for β ≥ log₂(3/2);
    - [DIR26, Theorem 1.1] for β ≥ 0.50057;
    - [DIRX26, Theorem 1.1] for β = 1/2.

    At μ = 1/2 these give Σ_x w_A^{p/2} ≥ 2^n, with equality for half-cubes: for p ≥ 2 log₂(3/2) by [BIM27], and for all 1 < p < 2 by [DIRX26] together with h_A^{p/2} ≥ h_A^{1/2} (h_A is integer-valued). This is audit 1's suggested text, extended by the [DIRX26] case.
  - The three theorem statements were read in the arXiv sources (2303.06738, 2407.12674 v2, 2602.20462; kept in `/tmp`). The journal data of [BIM27] (Trans. Amer. Math. Soc. 380 (2027), 533–552, doi:10.1090/tran/9743) were checked on the journal's page. [DIR26] is Adv. Math. 503 (2026), Paper No. 111264, as listed on arXiv. [DIRX26] is cited as a 2026 preprint.
- **Comparison of constants, new paragraph after Corollary 1.2.**
  - It states [INV17, Theorem 1.1] in full, and defines s_q and p′ there rather than only in the table.
  - For f ≥ 0 the two inequalities have the same form and H_k'(R_k)^{p−1} > s_{p'}^p, at least numerically. So "for nonnegative f the constant in (1.9) is larger".
  - "This does not make (1.9) the stronger statement in general": [INV17, Theorem 1.1] applies to functions of both signs, and E|f|^p − |E f|^p is not invariant under adding constants.
  - Example: for p = 3/2 and |A| = 2^{n−1}, [INV17] applied to 2·1_A − 1 bounds E|∇1_A|^p better than (1.9) applied to 1_A. The paragraph refers to Remark 5.3.
- **Table 1 caption.**
  - It now labels the two constants "for f ≥ 0" and "for real-valued f".
  - It says the two constants refer to inequalities of the same form only for f ≥ 0, with pointers to the discussion and to Remark 5.3.
  - It reports the ratio on a fine grid (see audit 2 O3 below).
- **Novelty paragraph.** In Corollary 1.2(b) "the new point is the constant H_k'(R_k)^{p−1}" (audit 1 O1).
- **`code/compare_constants.py`** was extended:
  - Part 2: the ratio on the grid p = 1.01, 1.02, …, 1.99, 1.995, 1.999. It is > 1 everywhere, strictly decreasing, and goes from 99.41 to 1.0008.
  - Part 3: the two set bounds for indicator functions — the values at μ = 1/2, the crossover μ_* for each tabulated p (0.25026 at p = 3/2), and the ratio of the slopes at μ = 0+.

### R3 (audit 1): mark the cut in the [IV20] quotation

Request: the quotation in §1.4 stopped in mid-sentence without an ellipsis.
What was done: it now ends "…and it creates difficulty […]" (quoted from the arXiv version of [IV20]).

### R4 (both audits): [IV17, Lemma 7] is about monotonicity of zeros, not interlacing

Request: fix the sentence after Lemma 3.2 (old line 264).
What was done: the sentence now reads "Part (c) says that H_{k−1}, H_{k−2} and, for k > 2, H_{k−3} have no zeros in [R_k, ∞). This is consistent with [IV17, Lemma 7], taken from [EM99, Theorem 3.1], which gives the number of real zeros of H_ν and states that each zero increases with ν; …". This was checked against the published text of [IV17, Lemma 7].

### R5 (audit 1): clean log after two pdflatex runs

Request: use `\texorpdfstring` in the titles of Sections 2 and 5.

What was done:
- Both titles were changed exactly as audit 1 proposed.
- The longer introduction created a second, unrelated source of a rerun warning. In the first run, citations print as "[?]", and the start of Section 3 then fell at the bottom of p. 5. In the second run the start was on p. 6, so every later label moved by a page, and "Label(s) may have changed" appeared after two runs.
- A `\clearpage` before Section 3 makes the first-run layout coincide with the final one; the final layout is unchanged.

Result: two runs in a fresh directory produce identical label data in `.aux`. The log has no warnings, no overfull or underfull boxes, and no undefined references. The document has 13 pages. The metadata are unchanged: Author "Curated by Paata Ivanisvili", Creator and Producer empty.

## 3. Optional suggestions

| Suggestion | Done? | What was done |
|---|---|---|
| Audit 1 O1 (novelty: the new point in Cor. 1.2(b) is the constant) | yes | See R2. |
| Audit 1 O2 (§1.3: name (ii) as necessary) | yes | Combined with audit 2 O1. §1.3 now says "Condition (ii) is also necessary for (1.11), already for N = 1", and "the Gaussian condition (i) together with the necessary condition (ii) implies the cube condition". |
| Audit 1 O3 (Remark 6.4 uses H_ν on ℝ) | yes | Remark 6.4 now says that H_ν there is the Hermite function on all of ℝ of [IV17, Section 1.2], equal to (1.3) on (0,∞) by Lemma 3.1(d). It justifies (log ψ)′ < 0 by H_{k−1} > 0 and T_{k−1} > 0 on ℝ for k − 1 < 0, citing [IV17, Lemmas 7 and 8]. Checked against the published text: Lemma 7 says "for k ≤ 0 … positive on the real axis"; Lemma 8 gives T_k > 0 for x ≥ L_k, with L_k = −∞ if k ≤ 0. |
| Audit 1 O4 (Remark 2.1(c) relies on a sketch) | yes | Added "(whose expansions we verified symbolically but do not derive in full)". |
| Audit 1 O5 (notation) | partly | The function Y(r,t) of §2 was renamed Q(r,t): Step 3, the drift identity (2.3), and Remark 2.1(b). The overloads of t and of s, s₀, s_{p′} were left alone; the auditor notes that none causes an error. |
| Audit 1 O6 (optimality of the constant in Cor. 1.2(b)) | yes | Added "We do not address the optimality of the constant in (1.9)." |
| Audit 1 O7 (mention recent flow methods for other cube inequalities) | no | Not required. The related-work paragraph is limited to methods for this inequality and for the Gaussian improvement. |
| Audit 2 O1 ((ii) is necessary already for N = 1) | yes | Remark 2.1(a): a = 0 and N = 1 make y ↦ M(x,|y|) midpoint concave, hence concave (it is continuous), and even, hence nonincreasing on [0,∞). Cites [INV18, p. 8, footnote 1], checked in `data/pdf/P120.txt`. |
| Audit 2 O2 (§6 pointer) | yes | Now "[INV17, (10)–(12) and Theorem 2.3]". Checked: (10) is coercivity, (11) the main inequality, (12) the definition of M; concavity and convexity are stated after (11). |
| Audit 2 O3 (Table 1 caption: monotone ratio, limit 1) | yes | "On the grid p = 1.01, 1.02, …, 1.99, 1.995, 1.999 the ratio … is strictly decreasing, from 99.4 at p = 1.01 to 1.0008 at p = 1.999; both constants tend to 1 as p → 2." Computed by `compare_constants.py`, Part 2. |
| Audit 2 O4 (guard digits in `bc_lib.H_pcfd`) | yes | See below. |
| Audit 2 O5 (say that p = 3/2 was the only known cube case) | yes | The novelty paragraph now opens: "On the cube, p = 3/2 was the only exponent in (1,2) for which (1.7) was known, as stated in the quotation above." |

**Details of audit 2 O4.** `H_pcfd` now evaluates e^{x²/4} D_ν(x) with 5 + 2⌊log₁₀|x|⌋ extra digits. Section 7 now mentions the guard digits.

All nine scripts were rerun as `python3 -B name.py > name.txt`. All exit with status 0 and print nothing to stderr. Effect on the outputs:
- Unchanged: `check_hermite`, `check_conditions`, `check_two_point`, `check_three_halves`, `check_p_gt_2`, `ito_drift`.
- `check_cube`: the largest excess changed from −2.307·10⁻²⁰ to −2.309·10⁻²⁰, as audit 2 predicted. The paper's "−2.3·10⁻²⁰" is unchanged.
- `check_duality`: noise-level values at p = 3/2 changed, and the maximum |Δ| for U₂ fell from 6·10⁻³⁷ to 1.2·10⁻³⁸. The paper's "zero (to 10⁻³⁶)" still holds.
- `compare_constants`: extended (R2). The Part 1 table is unchanged.

## 4. Other changes

- **Bibliography.** It has 14 entries, up from 10: [BIM27], [DIR26], [DIRX26], [NR23]. The widest label is now `DIRX26`.
- **Section 7, item 9.** It now also describes the grid ratio and the comparison of set bounds, including μ_* = 0.25026 at p = 3/2.
- **No change** to any statement or proof of Theorems 1.1 and 1.3, Corollaries 1.2 and 1.4, Sections 3–4, Lemma 6.1, or Proposition 6.2.
