# Status — paper/dirichlet-convex

- Target: dirichlet-convex (N137 / P006-Q3). The question is the last paragraph of §6 of Nazarov and Podkorytov, *On the behavior of
  Lebesgue constants for two-dimensional Fourier sums over polygons* (Algebra i Analiz 7 (1995); St. Petersburg Math. J. 7 (1996)): are
  there absolute constants c, C with c L̃_λ(W) ≤ L_λ(W) ≤ C L̃_λ(W) for large λ, for convex W as for polygons?
  - The paragraph is quoted verbatim from the English TeX file `kkr.tex`, lines 1555–1567 (kept in /tmp only; md5 cb6810181e5f0008c6c37b22b01bcee4,
    1573 lines). The misprint [−1/2,1/2] for [−1/2,1/2]² in the last integral is pointed out.
  - Items 1) and 2) of [NP, §0] (lines 443–460) are paraphrased. They show that the W-dependent comparison for polygons was known before [NP].
    This supports the reading with absolute constants (Question 1.1), which the hostile audit confirmed as faithful.
- Answer, with the scope of `targets/dirichlet-convex/AUDIT.md` (coordinator's conclusion, 00:16 PT):
  - **NO**: the upper inequality fails for every absolute C. For the axis-parallel ellipses E_{a,1} with a > 2e^{C/0.0864},
    L_λ > C L̃_λ for all large λ (Corollary 1.4, from Theorem 1.3). VERIFIED.
  - **Open:** the lower inequality with an absolute constant, for general convex bodies (Problem 10.1). It holds with c = 1 in every case the
    paper proves.
  - New as far as we can tell (hostile audit, fix L1): for the disc, lim N^{−1/2} ∫_Q |Σ_{|k|≤N} e(k·ξ)| dξ exists (Corollary 1.5). This is the case
    m = 2, α = 0 of the Babenko–Shapiro question, which Liflyand called "the main open problem in this subject" (2006) and still unsolved (2018).
  - The abstract, §1.3, §1.4 and §10 all say this.
- Paper: `main.tex` / `main.pdf`, **19 pp.**, titled "Discrete and continuous Lebesgue constants for convex domains: an answer to a question
  of Nazarov and Podkorytov".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), with no affiliation, address or e-mail. PDF Author is "Curated by Paata
    Ivanisvili", with Creator and Producer empty.
  - Built in a scratch directory in /tmp with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. No auxiliary
    files are in the paper directory. After the revision it was rebuilt in the paper directory in the same way (clean log), and the auxiliary files
    were removed with `latexmk -c`.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered Acknowledgments).
- Written from `targets/dirichlet-convex/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md` Version 2, `audit_hostile.md`, `blind_reconstruction.md`).
  - Theorem 1.2 and its lemmas follow constructor §3 (Theorem B; Lemmas S, U, B0, B3). Theorem 1.3 follows constructor §4 (Corollary C), with the
    same constants. The hostile audit's optional O1 (constant sign of F″ on each arc), O2 (λ₁(ε, N₀, η) explicit) and O3 (the case c₀ = 0 in
    Lemma 4.2) are included.
  - Lemma 2.2 is the blind reconstruction's Lemma 8. The moment bounds in Theorem 1.2(iii) are its Lemma 7.
  - The blind reconstruction's sharper constants are not used: ρ ≥ 0.12228 log(a/b) − 0.11767, and the upper bounds 2.893 and 2.989 + 0.2901 log(a/(2b)).
  - Theorems 1.6, 1.7 and Proposition 1.8 are the constructor's Proposition D, Theorem E and Remark F. They were hostile-checked, not
    blind-reconstructed. The paper's proof of Theorem 1.6(b) is new, and its constant is stronger (item 3 below). The constant in Theorem 1.6(a)
    was sharpened in the revision (paper audit 1, O1; see `REVISIONS.md`).
  - Literature fix L1 is applied in §1.4 and §1.6: Babenko 1971/2018, Shapiro 1975 and Liflyand 2006/2018 (with verbatim quotes); Podkorytov 1977
    (for a ≥ b and λb ≥ 1), Yudin–Yudin 1977 (Cor. 2) and [LPS, Cor. 2, Prop. 1] for the order of the upper bound; the penultimate paragraph of the
    last (unnumbered) section of [LPS], "Sharpness: analysis and discussion", for the open question on the lower bound. The LPS remark is
    paraphrased, not quoted (item 10).
  - Added in the revision: Colzani–Soardi 1981 [CoS] (with Yudin [Yu75], whose bound is for balanced sets) for the classical upper orders in
    Theorem 1.7, and Gutierrez Gonzales 1993 [Gu] in §10 (L_N(W) ≥ C N^{1/2}(∫ρ^{1/2})², quoted from [Li06, Theorem 1.4]).
  - Novelty tags follow the hostile audit's table. "New as far as we can tell": Theorem 1.2(ii) with Corollary 1.5, the lower bound of Theorem 1.3, the
    negative answer (Corollary 1.4), and Theorem 1.6. Known: the order of the upper bound in Theorem 1.3, and the orders in Theorem 1.7 (for which
    "we have not found the comparison constants in the literature"). Proposition 1.8 is "elementary and probably known".
- Not included:
  - The constructor's Theorem A (polygons; conditional on the polygon-lebesgue lemmas): its inputs were not mapped precisely to [CP].
  - Theorem G (boundaries made of segments and C^∞ arcs). The stadium and circular-segment numbers (ratio about 1.09–1.10) appear in §9 as evidence.
  - The blind reconstruction's supplement ρ(t,1)/log t → Γ(¾)/(2Γ(¼)), which is not hostile-checked. It appears only as a heuristic (§9) and as a
    question (Problem 10.3).

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the coordinator's conclusion in `AUDIT.md` (hostile audit and blind reconstruction).
"Hostile-checked" means hostile-checked, not blind-reconstructed. "BEYOND" means beyond the verified list: these items need a blind check by the
paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1–1.2, Question 1.1 | Definitions; verbatim quote (lines 1555–1567) and misprint; reading with absolute constants; λ₀ may depend on W | from the source; reading faithful (hostile audit) |
| Thm 1.2 (§4) | Centred ellipses: (i) λ^{−1/2}L̃_λ → (2/π)∫_Q A; (ii) λ^{−1/2}L_λ → Λ(E) = ∫_Q E\|Σ_n A(ξ+n) cos 2πθ_n\| dξ; (iii) Λ > Λ̃ and S/√6 ≤ Λ ≤ S/√2 | axis-parallel ellipses, the disc included: **verified** (Theorem B; blind's Theorem A and Lemma 7). Other orientations: hostile-checked only, BEYOND (item 1) |
| Lemma 2.1 | Zero sets of nonzero real-analytic functions on connected open sets are null | the identity theorem used by the constructor and hostile-checked; the written proof is BEYOND (item 6, routine) |
| Lemma 2.2, (2.2) | Lattice sums of an even, nonincreasing f: ∫f − f(0) ≤ Σ_j f(y₀+j) ≤ ∫f + f(0) | blind's Lemma 8; verified |
| Lemma 3.1 | Smoothing: (a) Poisson; (b) ‖D_λ − P_λ‖_{L²(Q)} ≤ C_W(ελ + λ^{2/3})^{1/2}; (c) count of lattice points within ε of ∂(λW) | constructor's Lemma S; verified. The second statement of (c) (#(ℤ² ∩ ∂(λW)) ≤ C_W λ^{2/3}) is BEYOND (item 7, one line) |
| Lemma 3.2 | Non-stationary phase; equidistribution via Fejér means | Lemma U; verified |
| Lemmas 4.1, 4.2 | Bessel form of D̃_λ with C₁ = C_J/(π√(2π)), C₂ = C_J/(2π³); non-degeneracy of Σ c_n h(·+n) | Lemmas B0, B3; verified |
| Remark 4.3 | Open domains or weight ½ on ∂(λE) change L_λ by O(λ^{1/3}) | BEYOND (item 7) |
| Remark 4.4 | Off-centre ellipses: exact linear relations between the phases, Step 4 does not apply | remark, no claim |
| Thm 1.3 (§5) | ρ(a,b) exists, depends on a/b only, and max{1, 0.0864 log(a/(2b))} ≤ ρ ≤ 3.12 + 0.434 log⁺(a/(2b)); (5.1), (5.2): 1.8006√b ≤ Λ̃ ≤ 3.0058√b | **verified** (Corollary C; blind Claim C; same constant π/(4√3 B(½,¼)) = 0.086468) |
| Cor 1.4 | The answer to Question 1.1 is negative | **verified** |
| Cor 1.5 | The disc limit exists and exceeds lim λ^{−1/2}L̃_λ(B) = 1.9049… | **verified** (Theorem B(ii) with a = b; novelty per L1). BEYOND: invariance under \|k\| < λ and weight ½ on the circle (item 7) |
| §1.6, §5.2 | lim λ^{−1/2}L_λ(E_{a,b}) ≥ (2/(π√6)) b^{1/2} log(a/(2b)) | intermediate step of the verified proof (S ≥ (2b^{1/2}/π) log(a/(2b)), Λ ≥ S/√6) |
| Thm 1.6(a), (6.1), (6.2) | Every centred ellipse: 1 < ρ(E) ≤ 1.1108 + 0.4432(a/b)^{1/2} (stated as 1.12 + 0.45√(a/b); before the revision 1.1108 + 0.5947(a/b)^{1/2}, stated as 1.12 + 0.60√(a/b)); 1.8006√b ≤ Λ̃ ≤ 3.5745√b | Proposition D(a) and D2: hostile-checked only, BEYOND (item 2). The sharper constant 0.45 (revision, paper audit 1's O1) awaits re-check by both referees |
| Thm 1.6(b), Lemma 6.1, √2 example | Badly approximable β = v₂/v₁: ρ(E) ≥ (a/b)^{1/4}/(28(1+C_v)^{3/2}) if (a/b)^{1/2} ≥ 4/\|v₁\|, C_v = 3/(γ\|v₁\|); dispersion lemma (Dirichlet's theorem); β = √2 with γ = (2√2+½)^{−1}, applicable for a/b ≥ 48 | constructor's Proposition D(b) was hostile-checked with the weaker constant (28(2C_v+2)^{3/2})^{−1}. The constant (1+C_v)^{3/2}, Lemma 6.1 as written and the example are BEYOND (item 3) |
| Thm 1.7 (§7) | C^∞ convex W of positive curvature: (a) lim inf λ^{−1/2}L̃_λ ≥ (2ρ_min)^{1/2}; (b) lim inf λ^{−1/2}(L_λ − L̃_λ) ≥ 0; (c) lim sup λ^{−1/2}(L_λ − L̃_λ) ≤ (2ρ_max/π)^{1/2}; ratio in [1, 1 + (ρ_max/(πρ_min))^{1/2}] | Theorem E: hostile-checked only, BEYOND (item 4) |
| (7.1), (F6), (7.2) | Hessian of h; two-term asymptotics of 1̂_W (classical: Hlawka, Herz), with a derivation sketch checked against the disc; the kernel expansion | (F6) is classical and cited; the written derivations are BEYOND (item 4) |
| Prop 1.8 (§8) | L̃_λ(W) ≤ ∫_{[0,1)²} L(λW − τ) dτ for every bounded measurable W | Remark F: hostile-checked only, BEYOND (item 5) |
| Remark 1.9 | Other readings: W-dependent constants, constants depending on regularity, the lower inequality, integer λ and open domains | restates the results; BEYOND (item 8) |
| §9, Tables 1–2 | Numerical evidence (model limits, direct values, disc to λ = 1600, a/b to 1024, a rotated ellipse, stadiums) | evidence only. Table 1 and the other runs are from the constructor's and the hostile auditor's programs. Table 2 is reproduced by `code/direct.py` |
| §10 | Problems 10.1–10.5 | open. BEYOND: the polygon consequence in Problem 10.1 (item 9). Problem 10.3 states the blind's slope as a question only |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Theorem 1.2 for centred ellipses that are not axis-parallel (hostile-checked as Theorem B, not blind-reconstructed). Theorem 1.6 uses it.
2. Theorem 1.6(a), with the bounds (6.1) and (6.2) for Λ̃ in every orientation (hostile-checked as Proposition D(a) and D2). In the revision the
   constant 0.60 became 0.45 (polar coordinates instead of the bound |y₁| ≥ c or |y₂| ≥ c); to be re-checked.
3. Theorem 1.6(b), hostile-checked as Proposition D(b) only in a weaker form:
   - the constant (a/b)^{1/4}/(28(1+C_v)^{3/2}), where the constructor had (28(2C_v+2)^{3/2})^{−1}, under the hypothesis (a/b)^{1/2} ≥ 4/|v₁|;
   - Lemma 6.1, the dispersion lemma via Dirichlet's theorem, with the bound 1/(γJ);
   - the example β = √2: γ = (2√2+½)^{−1}, applicable for a/b ≥ 48 with v = (1, √2)/√3.
4. Theorem 1.7 (hostile-checked as Theorem E), with these written arguments:
   - the derivation of (7.1);
   - the derivation sketch of (F6) (divergence theorem, then stationary phase with uniform remainders), including the signs e(3/8), e(1/8) and its
     check against the disc;
   - the expansion (7.2) with c₊ = −e(1/8)ρ(ω_ξ)^{1/2}/(2π|ξ|^{3/2}) and c₋ = e(3/8)ρ(−ω_ξ)^{1/2}/(2π|ξ|^{3/2});
   - the 1/δ-Lipschitz property of S_δ (via the nearest-point projection onto a disc), the four-phase ray argument in (b), and the Hessian argument
     in (c).
5. Proposition 1.8 and the remark after it (hostile-checked as Remark F).
6. Lemma 2.1: the written proof (a nonvanishing directional derivative of the least order, Rolle's theorem and Fubini's theorem).
7. Boundary conventions:
   - the second statement of Lemma 3.1(c);
   - Remark 4.3;
   - hence the parts of Corollary 1.5 about |k| < λ and weight ½, and Remark 1.9(4).
8. Remark 1.9, items (1)–(3). Item (1) for polygons rests on [NP, §0, items 1) and 2)].
9. Problem 10.1: the lower inequality with c = 1 holds for polygons with no two sides parallel, from [CP, Corollary 7.8] (L_λ = L̃_λ + ∬_Q|Σ_Γ ε_Γ B_Γ|
   + O_W(log λ log log λ)) and [CP, Lemma 6.5] (L̃_λ = (2s/π³) log²λ + O_W(log λ)). Both are in the FINAL paper `paper/polygon-lebesgue` and were
   blind-checked VALID by its paper audits; only the combination is new here.
10. §1.6: the paraphrase of the remark in the penultimate paragraph of the last (unnumbered) section of [LPS], "Sharpness: analysis and
    discussion" (the writer could not open the full text; paper audit 2 read the open-access article and corrected the location; see References).

## References
Twenty-five items.
- Checked against sources kept in /tmp (not in the repository):
  - [NP]: `kkr.tex` (md5 cb6810181e5f0008c6c37b22b01bcee4, 1573 lines), archived copy of 22 March 2023 of the first author's web page. The quote is
    at lines 1555–1567 and items 1), 2) at lines 443–460, with the §6 title. Line numbers are those of this file. The printed translation was not
    compared, so the paper gives no page numbers.
  - [Ba] and [Li18]: the English texts in Eurasian Math. J. 9 (2018), no. 4. They give the quote from §2, Remark 2 of Babenko's preprint, and
    Liflyand's 2018 preface ("the main open problem posed in this work … yet remains unsolved"; the question on the limit of Λ(N, α)/N^{(m−1)/2−α};
    [8] there is [Sh], and (3.1) there is the two-sided bound).
  - [Li06]: the survey PDF. Checked: the quote in §0.6, the quote after Theorem 2.2 (where [Ba2] is [Ba]), Theorems 1.1, 1.2 (Podkorytov's bound)
    and 2.2, and Theorem 6.1 (Podkorytov's convex sets with Lebesgue constants of order log^p N for every p > 2). Its reference list was used for
    the data of [Il], [IA], [Sh], [Yu75], [YY], [Po77], [Po84] and [LRZ]. In the revision also checked: §1.2 (Yudin's bound for balanced sets with
    boundary of finite upper Minkowski measure), Theorem 1.3 (Liflyand), Theorem 1.4 ([Gu], with the square of ∫ρ^{1/2}), Theorems 4.1 ([CoS])
    and 4.2 ([LRZ]). Its translation pages for [Yu75] (369–374) are wrong: corrected to no. 3, 233–235 (DOI 10.1007/BF01149012; the table of
    contents of Mat. Zametki 17, no. 3, gives 401–405 for the original; [CoS] cites 233–235).
  - [CP]: the compiled PDF of `paper/polygon-lebesgue` (md5 2f104c7e…, FINAL). Checked: the title, and the statements and numbering of Lemma 6.5
    and Corollary 7.8.
- Bibliographic data checked on Crossref (DOIs resolve to the cited works): [Ba] 10.32523/2077-9879-2018-9-4-22-60; [Li18]
  10.32523/2077-9879-2018-9-4-79-81; [Li06] 10.61091/ojac-105 (no. 1, pp. 1–112); [Sh] 10.1016/0021-9045(75)90012-X; [LPS]
  10.1007/s10958-026-08673-z (published online 22 October 2026). Also checked on Crossref: [He] Ann. of Math. 75 (1962), no. 1, 81–92; [Hl]
  Monatsh. Math. 54 (1950), no. 1, 1–36.
  - [LRZ]: zbMATH gives J. Fourier Anal. Appl. 2, no. 3, 287–301 (1996), as do [Li06] and the paper; Crossref dates the issue June 1995.
- [LPS]: the full text was not accessible to the writer (an automated access check blocked it), who took the locations and the content of the
  remark from `audit_hostile.md` (literature table and fix L1). Paper audit 2 read the open-access article: the labels Corollary 2 and
  Proposition 1 are correct, but the sections are not numbered ("Introduction", "Upper estimates", "Sharpness: analysis and discussion"), so
  "end of §2" was wrong. The remark is the penultimate paragraph of the last section; the reviser checked this in the article's text and
  corrected the paper. The paper paraphrases the remark without quotation marks.
- [CoS] (added in the revision): DOI 10.1090/S0002-9947-1981-0617555-7, zbMATH 0503.42019, and the article itself (an archived copy of the
  publisher's PDF): Trans. Amer. Math. Soc. 266 (1981), no. 2, 617–627; Theorem 1 (p. 621) and Example 1 (p. 619), the indicator function of a
  bounded open set whose boundary has finite upper Minkowski measure. The DOI record's title has "of the N-dimensional torus"; the article,
  zbMATH and [Li06] have "on the", which the paper uses.
- [Gu] (added in the revision): zbMATH 0831.42004 and the reference list of [Li06]; no DOI found. The paper itself was not available; §10 quotes
  the bound as stated in [Li06, Theorem 1.4].
- Textbooks: [SW] Ch. VII, Cor. 2.6 (Poisson summation; the paper adds the elementary proof for C_c^∞, so nothing depends on the exact numbering);
  [Ti] Thm 5.9 (van der Corput, as in the hostile audit); [KN] Ch. 2, Thm 2.5 (Erdős–Turán); [Wa] §7.21 and [DLMF] §§10.14, 10.17 (J₁ bounds
  and Hankel's expansion); [SW] Ch. IV §3 (Fourier transform of the disc); [St] Ch. VIII §1.3 and [Hö] Thm 7.7.5 (stationary phase with uniform
  remainders). The numbers are standard; they were not re-checked against the books, which were not available.

## Reproducibility (`code/`)
Python 3 with numpy 2.5.5, scipy 1.18.1 and mpmath 1.3.0. Single-threaded. Each file is below 5 kB.
- `code/constants.py` (output `code/constants.txt`, a few seconds) recomputes every constant of §§5, 6 and 9 with 30-digit mpmath:
  - B₀ = B(½,¼) = 5.24411510858, 4√2B₀/π² = 3.00571265385 and 4√2/π = 1.80063263231;
  - the lower slope π/(4√3B₀) = 0.0864683233814;
  - the upper-bound terms 2.30940107676, 2.79198853866 (from 16ζ(3)/π² = 1.94870125174), 1.10265779084, 1.11072073454, 2.0033514015 and
    0.433037125188, with the constant term 3.1142;
  - 8B₀/(2^{1/4}π²) = 3.57441487361; the angular integral ab²∫₀^{2π}(a²cos²s + b²sin²s)^{−3/2}ds for a/b = 1, 4, 64, 1024 (6.28318530718 = 2π,
    4.28921088758, 4.00246366504, 4.00001491121); the tail constant 2/√π = 1.1283791671, 0.443129674492 and 3.5745√6π = 27.5068462075
    (revision; before it, the tail constant 1.5141455257 and 0.59463572591);
  - γ(√2) = 0.300442209645, against min_{q ≤ 20000} q‖q√2‖ = 0.343145750508;
  - Λ̃(E_{t,1}) for t = 1, 4, 16, 64, 256, 1024 (1.90494313668, …, 2.96989020754), and the disc value by an independent polar formula;
  - the heuristic constants 2√2/π^{3/2} = 0.507949087474 and √π/(2B₀) = Γ(¾)/(2Γ(¼)) = 0.168994560017.
- `code/direct.py` (output `code/direct.txt`, 19 s) recomputes all 24 entries of Table 2:
  - L_λ from the closed-form column sums, with FFTs in ξ₁ and the midpoint rule at eightfold oversampling;
  - L̃_λ from G(X) = ∫₀^X |J₁|, computed exactly from the zeros of J₁, with composite Gauss–Legendre quadrature in the angle.
  - All 24 values agree with the table to within 2·10⁻⁴.
  - Checks in the output: brute force at λ = 6.37 agrees to 10⁻⁴ in relative terms (absolute difference 4.4·10⁻⁴). Going from eightfold to sixteenfold oversampling changes L_λ by at most
    1.5·10⁻⁴ (relative); fourfold oversampling differs by up to 6·10⁻⁴. 2000 and 4000 panels for L̃_λ agree to 8 digits.
- The remaining numbers of §9 (Table 1, the disc to λ = 1600, a/b = 256 and 1024, the rotated ellipse, stadiums) are taken from the outputs of the
  constructor's and the hostile auditor's programs, as recorded in `constructor_A.md` and `audit_hostile.md`. They were not recomputed here.

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 000ea833…, main.pdf md5 eabbffc6…, 19 pp.,
including the strengthened Theorem 1.6(a), re-derived by both referees). Both paper audits: PASS WITH MINOR REVISIONS. All required
changes are applied (audit 1 R1–R4, audit 2 R1–R2; audit 1's R2 and audit 2's R1 merged into one sentence). Optional: audit 1 O1, O3–O7 and
audit 2 O1–O4, O7 applied; audit 1 O2, O8 and audit 2 O5, O6 declined. One statement is strengthened and must be re-checked: Theorem 1.6(a),
constant 0.60 → 0.45. The reviser also corrected the translation pages of [Yu75]. `main.pdf`: 19 pp.

## Audits
- 2026-12-07 01:22 PT: paper audit 1 (bc-550fe7f1…) and paper audit 2 (bc-aad91364…) launched (time box ~3 h, incremental saving). Blind checks of the
  statements beyond the verified list, derived before reading the paper's proofs: audit 1 items 1, 2, 3, 6; audit 2 items 4, 5, 7, 8, 9, 10.
- 2026-12-07 01:50 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS**, no proof gap. Blind checks, derived before reading the
  proofs: items 4 (Theorem 1.7), 5 (Prop. 1.8), 7 (boundary conventions), 8 (Remark 1.9 (1)–(3)), 9 (Problem 10.1 via [CP]) VALID; item 10 ([LPS]
  paraphrase) VALID WITH FIXES (location only; the published article is open access and was read). Constants, quotations, build, PDF, metadata
  fine; `constants.py` reproduces; `direct.py` and all 24 entries of Table 2 spot-checked. Required (both l. 185): R1 the remark is at the end of
  [LPS]'s last (unnumbered) section "Sharpness: analysis and discussion", not "§2" (replacement sentence in the report); R2 state Podkorytov's
  bound with a ≥ b and λb ≥ 1 (false for small λb without them; no result depends on it). Optional O1–O7. Paper audit 1 pending.
- 2026-12-07 02:14 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS**. Blind checks, derived before reading the proofs:
  items 1 (Theorem 1.2 for every orientation), 2 (Theorem 1.6(a), (6.1), (6.2)), 3 (Theorem 1.6(b), Lemma 6.1, the √2 example), 6 (Lemma 2.1) VALID.
  Other proofs, constants, the [NP] quotation, metadata, acknowledgment fine; clean build, bit-identical rebuild; both scripts reproduce. Required:
  R1 (l. 681) the window [0.0864, 0.434] bounds the limiting slope, not finite-t increments; R2 (l. 184) [LPS] location (= audit 2's R1; also in
  STATUS.md); R3 (l. 184) Yudin's upper bound covers balanced sets only — add Colzani–Soardi 1981 or restrict the credit; R4 (ll. 697, 699, 708;
  bibliography) cite Gutierrez Gonzales 1993 (L_N ≥ C N^{1/2}∫ρ^{1/2}, as quoted in Liflyand's survey). Optional O1–O8. Reviser launched.
- 2026-12-07 02:39 PT: revisions applied (`REVISIONS.md`): audit 1 R1–R4 and audit 2 R1–R2 (the [LPS] location as one sentence: penultimate
  paragraph of the last, unnumbered section; Podkorytov's bound for a ≥ b, λb ≥ 1; Yudin for balanced sets plus Colzani–Soardi [CoS]; the
  Gutierrez Gonzales bound [Gu] quoted from [Li06, Theorem 1.4], where the integral ∫ρ^{1/2} is squared); optional audit 1 O1, O3–O7 and audit 2
  O1–O4, O7 applied, audit 1 O2, O8 and audit 2 O5, O6 declined; strengthened for re-check: Theorem 1.6(a), 1.12 + 0.45√(a/b) (was 0.60),
  `code/constants.py` rerun; [Yu75] translation pages corrected (233–235); [CoS], [Gu], [Yu75] data verified (see `REVISIONS.md`); clean
  three-pass build; main.tex md5 000ea833fd9f7934056fb1c0faf75301, main.pdf md5 eabbffc6cd6d582d819e1cd70a422479 (19 pp.). Awaiting confirmation
  by both referees.
- 2026-12-07 02:56 PT: paper audit 1 re-review (round 1, main.tex md5 000ea833…): **PASS** — Theorem 1.6(a) with 0.45 VALID (key estimate derived first:
  ∫_{R²∖Q} h⁻³ ≤ 2∫g⁻³ ≤ 4π/(ab²), giving ρ ≤ π/(2√2) + (√π/4)√(a/b) ≈ 1.1107 + 0.4431√(a/b); proof matches, roundings safe, numerics agree,
  `constants.py` reproduces); [Gu]: the survey prints the integral squared, so the reviser is right (the auditor's first-power quotation was wrong;
  either form is safe for sets inside the square), use in Problems 10.1–10.2 consistent; [CoS], [Gu], [Yu75] correct; clean build, PDF current,
  metadata fine. Paper audit 2 re-review pending.
- 2026-12-07 02:58 PT: paper audit 2 re-review (round 1, main.tex md5 000ea833…): **PASS** — Theorem 1.6(a) with 0.45 fully justified (key bound
  ∫_{R²∖Q} h⁻³ ≤ 4π/(ab²) derived first by a linear change of variables; numerically the largest value is 8√2 ≈ 11.31 < 4π); required changes of
  both reports applied correctly ([LPS] sentence matches the article; Podkorytov's bound with a ≥ b, λb ≥ 1; [CoS], [Gu], [Yu75] accurate);
  clean build, PDF bit-identical to a rebuild, metadata fine, `constants.py` reproduces. Status: **FINAL** (passed two independent paper audits).

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 4160fa1ca8362491f2788b01761a62fc (before: 000ea833fd9f7934056fb1c0faf75301), `main.pdf` 19 pages, md5 718476ae40cf4556b16fb467221d25b6 (before: eabbffc6cd6d582d819e1cd70a422479); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
