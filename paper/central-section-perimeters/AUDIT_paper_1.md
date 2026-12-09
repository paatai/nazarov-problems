# Paper audit 1: `paper/central-section-perimeters/`, version 1

- Auditor: paper auditor 1 (independent; no other paper audit was read).
- Audited source: commit `10a8a06e`, `main.tex` md5 `99972c417b1427ade4aaac8e8865890e`; `main.pdf` (working tree) md5
  `e4a21aaf065c30bdd6e6fb81703d3461`, 18 pp.
- Context read: `STATUS.md`, `targets/central-section-perimeters/AUDIT.md` (coordinator's verdict), `constructor_A.md`,
  `audit_hostile_A.md`, `blind_reconstruction_A.md`, `NOTE.md`.
- Scratch work: `code_audit1/` (`audit1_constants.py/.txt`, `rerun_all.sh/.txt`, `check_fixes.py/.txt`).

## Verdict: PASS WITH FIXES

The mathematics holds up: Theorems A, B, B′ and C, Lemma X with its constants, Corollaries A.1, A.2, B.1(a) and 4.3, and
the items that were not checked before. No proof gap was found. The required fixes are wording and scope corrections:

- one wrong digit;
- one inconsistent sentence about the constant;
- a missing symmetry hypothesis in Corollary B.1(b) and in the abstract;
- an abstract that overstates Corollary A.1;
- two misquoted numerical results;
- one unproved aside;
- the attribution of Gardner's formulation;
- one outdated bibliography entry.

All old texts below occur exactly once in `main.tex` (checked by `code_audit1/check_fixes.py`, output in
`code_audit1/check_fixes.txt`). Scratch copies with (i) the required fixes only and (ii) required plus optional fixes both
build cleanly: 3 passes, 0 warnings, 18 pages.

---

## Required fixes

### R1. Proof of Lemma 3.5 (`lem:K`): wrong digit in the value of B(201)

B(201) = coth(π/2) + (2+ln 403)/(201.5π) = 1.10296734415…, computed exactly with mpmath in `audit1_constants.txt` (b). So
"1.1029674…" is wrong in the 7th decimal; 1.1029674 is only a correct rounded-up upper bound. The conclusion < 1.103 is
unaffected.

Old:
```latex
so $B(l)\le B(201)=1.1029674\ldots<1.103$ for $l\ge201$.
```
New:
```latex
so $B(l)\le B(201)=1.1029673\ldots<1.103$ for $l\ge201$.
```

### R2. §1.5 (provenance paragraph): 0.2743 is attributed to Theorem A, which states 0.2772

The proof of Theorem A gives 0.27424 from δ² ≤ 0.0429. The theorem, the abstract and §1.5 (blind reconstruction) state
0.2772, which follows from the blind bound δ² ≤ 0.045356 (0.27717). The two values are consistent, since 0.2743 ≤ 0.2772.
But "which gives the constant 0.2743 in Theorem A" contradicts the statement of Theorem A.

Old:
```latex
and a slightly better pointwise bound for the weight (Lemma~\ref{lem:weight}), which gives the constant $0.2743$ in Theorem~\ref{thmA}.
```
New:
```latex
and a slightly better pointwise bound for the weight (Lemma~\ref{lem:weight}), with which the proof of Theorem~\ref{thmA} gives the constant $0.2743$; the theorem states the weaker value $0.2772$, which already follows from the blind reconstruction's bound.
```

The earlier clause of the same sentence, "its tail estimate gives 𝒦 ≤ 1.1029674 rather than the stated 1.102967", is
correct. B(201) = 1.10296734… > 1.102967, so the blind bound is too small in the 7th digit as a proved bound, and nothing
depends on this because the paper uses 𝒦 ≤ 1.103.

### R3. Corollary B.1(b): the symmetry hypothesis is missing

Theorem B, from which (b) is derived, assumes that K is origin-symmetric (`\section{Bodies of revolution}`, statement of
Theorem B). For a profile that is not even, the perimeter is ½(P[R₊] + P[R₋]), where R₊ and R₋ are the even extensions of
R restricted to [0,1] and of R(−·) restricted to [0,1]. Then per ≡ const does not reduce to the Volterra equation, so the
proof does not cover (b) without symmetry.

Old:
```latex
\item[(b)] A star body of revolution whose radial function is $C^1$ on $\Sp$ minus the two poles,
```
New:
```latex
\item[(b)] An origin-symmetric star body of revolution whose radial function is $C^1$ on $\Sp$ minus the two poles,
```

### R4. Abstract: the closeness condition is stated in absolute rather than relative form

Corollary A.1 needs ‖ρ/r − 1‖_{C²} ≤ 0.09. "Within 0.09 of a constant in C²" means ‖ρ − r‖_{C²} ≤ 0.09. For r < 1 this
is weaker than the hypothesis; for example r = 0.2 allows a relative deviation of 0.45. Perimeter is scale-covariant, so the
statement must be relative.

Old:
```latex
Consequently a body whose radial function is within $0.09$ of a constant in $C^2$ and whose central sections have equal perimeters $c$
```
New:
```latex
Consequently a body whose radial function $\rho$ satisfies $\|\rho/r-1\|_{C^2}\le0.09$ for some $r>0$ and whose central sections have equal perimeters $c$
```

### R5. Abstract: which Hausdorff-local question (ML) would settle

The paper says (ML) together with Theorem A "would settle the existence question in a Hausdorff neighbourhood of the ball"
(after Theorem C, and §8). It does not claim the uniqueness question. "The Hausdorff-local question" is ambiguous, because
two questions are defined.

Old:
```latex
that would settle the Hausdorff-local question for convex bodies.
```
New:
```latex
that would settle the Hausdorff-local existence question for convex bodies.
```

### R6. Abstract: symmetry in the C¹ case of (B)

The paper's results, and the HNRZ result as reported in RYZ and in Gardner's update, are for origin-symmetric bodies. Without
the word, "the same holds for star bodies of revolution" can be read as dropping symmetry (compare R3).

Old:
```latex
the same holds for star bodies of revolution with $C^1$ radial functions, a case due to
```
New:
```latex
the same holds for origin-symmetric star bodies of revolution with $C^1$ radial functions, a case due to
```

### R7. Remark 6.4 (`rem:foldnum`): the control experiment is misdescribed

In `code/r5_construct.py`, phase 1 is the fold [a, a+η], which uses root −1, the steep root Φ₋. Phase 2 is (a+η, 1], which
uses root +1, the small root Φ₊. The control (lines 167–176) scales `sol['X2']`, the phase-2 slope, by 1.5. The output is
"control (phase-2 slope x1.5): max_s|per-2pi| = 2.375e-02". So the steep slope was not the one scaled.

Old:
```latex
and scaling the steep slope by $1.5$ produces deviations of order $10^{-2}$.
```
New:
```latex
and scaling the slope on $(a+\eta,1]$ by $1.5$ produces deviations of order $10^{-2}$.
```

### R8. §8.1: misquoted singular-value ratio

In `code/weighted_injectivity.txt`, the case k=4, degree ≤ 16, at the edge of convexity (dev=0.99, min W̃ = 0.505) gives
s_min(T_K)/s_min(R) = 0.6093 < 0.61. The other quoted values are correct: k ≤ 12, min W̃ ≈ 0.51, and degradation of the
linearization down to 0.23.

Old:
```latex
stays above $0.61$ times that of $R$
```
New:
```latex
stays above $0.60$ times that of $R$
```

### R9. §8.2 ("Further directions"): an unproved assertion

No argument is given for "have analogues". Label it as expected rather than asserted.

Old:
```latex
Lemma~\ref{lem:diff} and Lemma~X have analogues for the X-ray transform on Grassmannians, which we have not pursued.
```
New:
```latex
Lemma~\ref{lem:diff} and Lemma~X presumably have analogues for the X-ray transform on Grassmannians; we have not pursued this.
```

### R10. §1.1 and Remark 6.5(b): attribution of "Gardner's convex formulation"

**Evidence.**
- Yaskin [Yas10, §1] quotes the book problem, with both page numbers, for origin-symmetric convex bodies (verified in the
  published text). RY13 (Question 1.1), RYZ (§3) and ANRY23 (§7, Problems 3–4) do the same.
- Gardner's own lecture slides state it for star bodies: R. J. Gardner, "Duality in convex geometry… well, geometric
  tomography, actually!", 30 April 2017, slide 21, "Two Unnatural Problems": "Problem 2. (R.J.G., 1995; G, Problem 7.6.) If
  K and L are o-symmetric star bodies in R³ whose sections by every plane through o have equal perimeters, is K = L?
  Unsolved." The slides were read through the public transcript on studyres.com.
- Gardner's update writes the problem with L₁, L₂, his notation for star bodies, and describes HNRZ as answering it "for star
  bodies of revolution in E³ with C¹ radial functions".

I could not see p. 289 of [Gar06]. The paper should therefore not call the convex version "Gardner's convex formulation".
If the book says star bodies, Theorem C answers Problem 7.6 as literally stated for star bodies with Lipschitz radial
functions. Remark 6.5(b) already makes that point for "formulations … for star bodies without regularity assumptions".

**Action.** Check the wording on p. 289 of [Gar06]. Apply (a)–(c) in either case. If the book says "star bodies", also say
in §1.1 that Problem 7.6 as stated in the book is answered negatively by Theorem C for Lipschitz radial functions, and that
it remains open for convex bodies and for C¹ star bodies.

(a) §1.1:

Old:
```latex
Gardner's book asks whether origin-symmetric convex bodies are determined by these perimeters \cite[Problem~7.6, p.~289]{Gar06} (Problem~7.5, p.~258 of the first edition, according to \cite[\S1]{Yas10}).
```
New:
```latex
Gardner's book asks whether origin-symmetric bodies in $\R^3$ are determined by these perimeters \cite[Problem~7.6, p.~289]{Gar06} (Problem~7.5, p.~258 of the first edition, according to \cite[\S1]{Yas10}). Yaskin \cite[\S1]{Yas10} and the authors quoted below state the problem for convex bodies; Gardner has also stated it for origin-symmetric star bodies \cite[Problem~2]{Gar17}.
```

(b) Remark 6.5(b):

Old:
```latex
Formulations of Gardner's question for star bodies without regularity assumptions are answered negatively by Theorem~\ref{thmC}; Gardner's convex formulation and the formulation for $C^1$ star bodies are not affected.
```
New:
```latex
Formulations of Gardner's question for star bodies without regularity assumptions, such as \cite[Problem~2]{Gar17}, are answered negatively by Theorem~\ref{thmC}; the convex formulation of \cite{Yas10,RY13,ANRY23} and the formulation for $C^1$ star bodies are not affected.
```

(c) Bibliography, new entry before [Gar26]:

Old:
```latex
\bibitem[Gar26]{Gar26} R.~J.~Gardner,
```
New:
```latex
\bibitem[Gar17]{Gar17} R.~J.~Gardner, \emph{Duality in convex geometry\ldots\ well, geometric tomography, actually!}, lecture slides, April 30, 2017.

\bibitem[Gar26]{Gar26} R.~J.~Gardner,
```

### R11. Bibliography: [GN17] is published

The paper is published as J. Geom. Anal. 28 (2018), no. 4, 3807–3828, DOI 10.1007/s12220-018-0001-y (Crossref). The
authors' initials are F. O. and R. G.

Old:
```latex
\bibitem[GN17]{GN17} F.~Goncharov and R.~Novikov, \emph{An example of non-uniqueness for Radon transforms with continuous positive rotation invariant weights}, preprint, arXiv:1709.09954.
```
New:
```latex
\bibitem[GN18]{GN17} F.~O.~Goncharov and R.~G.~Novikov, \emph{An example of non-uniqueness for Radon transforms with continuous positive rotation invariant weights}, J. Geom. Anal. \textbf{28} (2018), 3807--3828.
```

---

## What was checked

### 1. Items not checked before

- **Remark 5.10, zone-local part.** Correct. The Abel inversion, the key formula and the root selection use only values of R
  on (−s₁, s₁). This is because P(s) for s < s₁ involves R only on [−s, s], and the inversion at y < s₁ uses P on [0, y].
  The double-cone conclusion in Corollary B.1(a) follows.
- **Theorem C for general fold height a.** Correct.
  - Step 1 (the fold on [a, a+η]) and Step 2 (the smooth part) are correct. The contraction holds in the Bielecki norm.
  - Step 3 is correct: the a priori bound |R′| ≤ D_a η on (a+η, 1], and R ≤ 1 together with the lower bound in (iv).
  - (6.2) is consistent: the largest η₀ allowed is 3.7·10⁻⁷ (a = 0.3), 2.1·10⁻⁶ (a = 0.5) and 8.4·10⁻⁶ (a = 0.8)
    (`audit1_constants.txt` (h)).
  - Non-convexity follows from the downward jump of the meridian slope at a+η (u′(−) = 3.65 > u′(+) = −0.14 in the r5
    output).
- **δ² ≤ 0.0429 and 0.2743 against 0.2772.** δ² ≤ 0.0429 is correct.
  - The analytic chain gives 0.042884, the intermediate maximum is 0.042715, and a numerical maximum of
    (κ_s−1)² + (∂_ψκ_s)² gives 0.041477.
  - The stability constants are 0.274237 (δ² = 0.0429) and 0.277169 (blind bound δ² = 0.045356).
  - The theorem's 0.2772 is consistent with both; only the §1.5 sentence is inconsistent (R2).
- **Corollary 4.3.** Correct. The Taylor bounds with Hölder remainder hold:
  - 2∫₀^h(h−σ)σ^α dσ ≤ h^{2+α}, since max over α of 2/((1+α)(2+α)) is 1;
  - the second-difference bound is 2^α/((1+α)(2+α)) ≤ ½.

  The choice of h and the passage to Corollary A.1 with r = 1 are also correct. "(assume ε₂ ≤ M)" is a legitimate
  restriction on the choice of ε₂(α, M) once M > 0 (optional O5).

### 2. Lemma X

- **Multipliers.** |⟨f_k, e₀⟩|² = |d^l_{k0}(π/2)|² = ((l−k)!/(l+k)!) P_l^k(0)² = w_{(l−k)/2} w_{(l+k)/2}.
  - DLMF 14.5.1 gives P^μ_ν(0) = 2^μ π^{1/2}/(Γ(ν/2−μ/2+1) Γ(1/2−ν/2−μ/2)). This vanishes when l−k is odd and has
    modulus (l+k−1)!!/(l−k)!! otherwise, as the paper says.
  - Independently, eigenvectors of J_x in the J_z basis reproduce the multipliers for l ≤ 40 with error 1.1·10⁻¹⁵.
  - Σ_{a+b=l} w_a w_b = 1.
- **Constants.**
  - T_l² < 1.103² was checked in exact rational arithmetic for all l ≤ 200; the maximum is T₂₀₀ = 1.0903246.
  - T_l ≤ B(l) holds for 201 ≤ l ≤ 400, and B is decreasing.
  - B(201) = 1.1029673… (R1).
  - T_l increases along even and along odd l up to l = 400, towards coth(π/2) = 1.0903314.
  - The sharp-constant claims are correct, presented as "presumably", with 2π√coth(π/2) = 6.5608.
  - The values in Remark 3.6 are correct: T₀ = 1, T₁ = 0.866, T₂ = 1.058, T₄ = 1.078, T₈ = 1.087, T₄₀₀ = 1.0903297, and
    C_X′ = 4√(π(2ζ(3/2)−1)) = 14.572547.
- **The claim that the blind bound is wrong in the 7th digit.** Correct, see R2. It is immaterial because the paper uses
  𝒦 ≤ 1.103.
- **Exact computation for l ≤ 200.** Done by `writer_constants_check.py`, `h1_multipliers_constants.py` and
  `r1_multipliers.py`, and by `audit1_constants.py` with Fractions.
- **Reliance on it.** Uniqueness in Theorem A does not depend on it: with C_X′, C_X′(0.1049+0.2066) = 4.5393 < 2√(2π) =
  5.0133. The constants 0.2743 and 0.2772 do depend on it, and the paper says so (Remark 4.2).

### 3. Theorem A

- Lemma 2.5 (per = 2π + Rf + N(f)) and Lemma 2.6 (difference identity, Φ = ρκ, integration by parts on closed great
  circles) are correct. The scripts reproduce them to 1.5·10⁻¹⁶ and 1.2·10⁻⁹.
- Weight bounds |W−1| ≤ 0.1049, |∂_ψW| ≤ 0.2066 and δ² ≤ 0.0429 are correct (see §1 above).
- Funk inversion on even functions: R = 2πP_l(0) on H_l, with |P_{2a}(0)| = w_a. Hence
  ‖Rg‖_{H^{1/2}} ≥ inf_a 2π w_a (1+2a(2a+1))^{1/4} ‖g‖ = 2√(2π)‖g‖. The infimum is approached as a → ∞; f(a) decreases to
  1 and f(400) = 1.0000004. The identities of Lemma 3.7 were checked symbolically (residual 0). C_F = 1/(2√(2π)).
- Closing inequality: 2√(2π)‖g‖ ≤ ‖Δper‖ + 2π√𝒦 δ‖g‖, with √(2/π) = 0.797885 and √1.103·√0.0429 = 0.217529. This gives
  0.27424 ≤ 0.2743 and 0.27717 ≤ 0.2772.
- The computer-free route closes: 4.5393 < 5.0133, giving the constant 2.11. The "original" value 0.98474 and the constant
  13.93 are as stated.

### 4. Theorems B, B′ and C

- **Theorem B.** The P(s) formula and the Abel identity hold; scripts reproduce them to 10⁻¹²/1.8·10⁻¹⁵ and
  10⁻⁹/1.1·10⁻¹⁶. The key formula R(y) = c − (y/π)∫R′²Θ and the quadratic for R′ with roots Φ± are correct.
  - The argument starts from the first deviation point y₀. The right side of (eq:quadratic) is at most A₁hμ(h)² on [y₀, y₀+h]
    (the constant A₁ was re-derived from (eq:Theta)).
  - In case (i), C¹ makes R′(y₀) = 0, so the bracket 1 + yR′/(2R) stays near 1 close to y₀.
  - In case (ii), the bracket is at least c₀/2 almost everywhere. Either way μ(h)(c₀/2 − A₁Λh) ≤ 0 forces μ(h) = 0 for small
    h, which contradicts the choice of y₀.
  - The "locally Lipschitz" fix is correct. The double-cone example has an unbounded R′ near the pole, and the arguments only
    use absolute continuity on compact subintervals.
  - Corollary B.1(a) follows. (b) needs symmetry (R3).
- **Theorem B′.** Correct as audited; it is marked \auditonly.
- **Theorem C.** Correct for general a (see §1 above). The branches, the contraction, the a priori bound and the
  non-convexity were all checked.
  - The numbers in Remark 6.4 agree with the reruns. The revolution_branches deviations are 1.74·10⁻⁷, 5.74·10⁻⁸ and
    1.42·10⁻⁸; sup|R−1| is 0.188, 0.040 and 0.0075; min(zR)′ is −1.12, −1.04 and −1.01; for η = 0.1, sup|R−1| = 0.35.
    The fold_3d deviations are 5.4·10⁻⁵ and 1.1·10⁻⁵.
  - The r5 deviation is 7.9·10⁻⁸.
  - The control description is wrong (R7).

### 5. Scope

- Theorem A and the corollaries are C²-local. The Hausdorff-local convex case and the global questions are stated as open
  (§1, §8, §8.2).
- Remark 7.1 (polytopes) is conditional and labelled so.
- The numerics (Remarks 4.2, 6.4, 7.2 and §8.1) are presented as evidence only.
- The overclaims found are R4, R5, R6, R9 and R10.
- The novelty statement is hedged appropriately ("as far as we can tell"; HNRZ not seen).

### 6. Bibliography (checked against the sources)

| Entry | Check | Result |
|---|---|---|
| Gar06 | Problem 7.6, p. 289: page confirmed by RY13 and Yaskin; first edition Problem 7.5, p. 258 per Yaskin §1; Corollary 7.2.7 (Funk) per Yaskin §1 | correct (wording issue R10; publisher city optional O8) |
| Gar26 | "Geometric Tomography, Second Edition Corrections and Update, Version 3.0, September 14, 2026"; report on Problem 7.6, quote "The problem as stated, in all its versions, is still open." verbatim; HNRZ described as C¹ star bodies of revolution | correct |
| RY13 | Proc. AMS 141 (2013), no. 8, 2869–2874 (Crossref); Question 1.1 and the "attracted a lot of attention" quote verbatim; Theorem 2.4 as described | correct |
| RYZ13 | Springer Proc. Math. Stat. 25, 327–337; editors Bilyk, De Carli, Petukhov, Stokolos, Wick; Question 1 and §3 "Central sections" as described | correct |
| ANRY23 | De Gruyter, Adv. Anal. Geom. 9, 445–468 (Crossref); Problems 3 and 4 and the closing sentence verbatim (`data/pdf/P137.txt`, p. 22); Hausdorff distance in §2 | correct (DOI optional O9) |
| Yas10 | J. Math. Anal. Appl. 371 (2010), 447–453 (Crossref); §1 statements about the first edition, the ball case and Rusu as quoted | correct |
| Rus08 | as cited in RY13 and Yas10; Theorem 7 checked verbatim by the hostile audit (I could not access the thesis) | correct as far as checked |
| HNRZ | title as in RY13, Yas10, RYZ and Gar26; "preprint (unpublished)" | correct |
| GN17 | published J. Geom. Anal. 28 (2018), 3807–3828 | **outdated: R11** |
| Bom93 | J. Anal. Math. 61 (1993), 395–401 (from GN18's reference list); planar smooth positive weight | correct |
| Str81 | Duke Math. J. 48 (1981), no. 4, 699–727 (Crossref) | correct |
| BtD85 | GTM 98, Springer, New York, 1985 | correct |
| Gro96 | Encyclopedia Math. Appl. 61, CUP, 1996; §3.4 Funk–Hecke and reproducing kernel | correct |
| DLMF | 14.5.1 is the formula for P^μ_ν(0) | correct; release missing (optional O7; current release 1.2.8 of 2026-09-15) |

### 7. Scripts rerun

Each script was copied to `/tmp/audit1-rerun/code` and run with Python 3.12.3, numpy 2.5.5, scipy 1.18.1, sympy 1.14.0 and
mpmath 1.3.0. The long searches were not rerun. Results are in `code_audit1/rerun_all.txt`.

- **Identical to the stored outputs:**
  - `writer_constants_check`, `r1_multipliers`, `r1_quadrature_check`, `lemmaX_check`, `h1_multipliers_constants`;
  - `estimate_check`, `stability_check`, `h2_theoremA_check`, `r2_check`;
  - `revolution_check`, `r4_check`, `h3b_fold_near_equator`;
  - `r5_constants`, `r5_construct` together with the stored profile, and `fold_3d_check` (both M).
- **`h3_fold_independent`:** differs only in the file paths printed in IntegrationWarning lines.
- **`revolution_branches` (7 runs):** differs only in the per-step trace lines. The filtered summary lines are identical to
  `revolution_branches.txt`.
- **Search outputs:** `search_L*.txt` and `weighted_injectivity.txt` were checked against the text. The minimum ratio is
  0.7936, so "never below 0.79" is correct. The 0.61 claim is wrong (R8).

### 8. Formalities

- The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and the PDF metadata author is "Curated by
  Paata Ivanisvili".
- The acknowledgment reads exactly "This work was done with Grok Bot and Cursor agents."
- No company names, e-mails or URLs appear elsewhere in `main.tex`.
- Clean build in `/tmp/csp_paper1_build_t07r`: 3 pdflatex passes, exit 0, 0 warnings, 2 underfull hboxes in §9, 18 pages.
  The text of the built PDF is identical to the stored `main.pdf` (pdftotext diff).

---

## Optional suggestions (not required)

- **O1.** Remark 6.3: convexity implies, but is not equivalent to, zR′ ≥ −R.
  - Old: `Convexity, i.e. $zR'\ge-R$, excludes $\Phi_-$`
  - New: `Convexity, which implies $zR'\ge-R$, excludes $\Phi_-$`
- **O2.** §1.5: Theorem B′ assumes C¹, not "locally Lipschitz".
  - Old: ``` ``locally Lipschitz'' in \S\ref{sec:revolution} and Theorems~\ref{thmB}, \ref{thmBp} ```
  - New: ``` ``locally Lipschitz'' in \S\ref{sec:revolution} and Theorem~\ref{thmB} ```
- **O3.** Remark 6.4: the three listed deviations vary η at a fixed mesh, so "decreasing like the square of the mesh size"
  does not describe them. The second-order decrease shows under mesh refinement: N = 400 gives 2.75·10⁻⁶ and N = 1600
  gives 1.74·10⁻⁷.
  - Old: `$1.7\times10^{-7}$, $5.7\times10^{-8}$, $1.4\times10^{-8}$ (with $\sup|R-1|=0.19$, $0.040$, $0.0075$ and $\min(zR)'=-1.12$, $-1.04$, $-1.01$), decreasing like the square of the mesh size.`
  - New: `$1.7\times10^{-7}$, $5.7\times10^{-8}$, $1.4\times10^{-8}$ (with $\sup|R-1|=0.19$, $0.040$, $0.0075$ and $\min(zR)'=-1.12$, $-1.04$, $-1.01$); for $\eta=0.05$, refining the mesh by a factor $4$ lowers the deviation from $2.8\times10^{-6}$ to $1.7\times10^{-7}$, as expected for a second-order scheme.`
- **O4.** §9: the maximum Abel-identity error in `r4_check_out.txt` is 1.08·10⁻¹⁶; 3.5·10⁻¹⁷ is the first value.
  - Old: `Lemma~\ref{lem:abel} ($10^{-9}$ and $3.5\times10^{-17}$)`
  - New: `Lemma~\ref{lem:abel} ($10^{-9}$ and $1.1\times10^{-16}$)`
- **O5.** Proof of Corollary 4.3.
  - Old: `With $h=(\eps_2/M)^{1/(2+\alpha)}$ (assume $\eps_2\le M$)`
  - New: `With $h=(\eps_2/M)^{1/(2+\alpha)}$ (we may take $M>0$, and we choose $\eps_2\le M$, so that $0<h\le1$)`
- **O6.** Before Corollary 4.3: the corollary uses radial closeness, which equals Hausdorff closeness only for convex bodies.
  - Old: `The ball is also isolated, in the Hausdorff metric, among constant-perimeter bodies with a uniform bound on a Hölder norm of the second derivatives.`
  - New: `The ball is also isolated, in the sense of $(1-\eps)B\subset K\subset(1+\eps)B$, among constant-perimeter bodies with a uniform bound on a Hölder norm of the second derivatives.`
- **O7.** DLMF entry.
  - Old: `\emph{NIST Digital Library of Mathematical Functions}, F.~W.~J.~Olver et al., eds., \S14.5(i).`
  - New: `\emph{NIST Digital Library of Mathematical Functions}, F.~W.~J.~Olver, A.~B.~Olde Daalhuis, D.~W.~Lozier, B.~I.~Schneider, R.~F.~Boisvert, C.~W.~Clark, B.~R.~Miller, B.~V.~Saunders, H.~S.~Cohl and M.~A.~McClain, eds., Release 1.2.8 of 2026-09-15, \S14.5(i).`
- **O8.** Gar06: MathSciNet (MR2251886) and RY13 give the imprint as Cambridge University Press, New York. ANRY23 uses
  Cambridge, so this is optional.
  - Old: `Encyclopedia Math. Appl. \textbf{58}, Cambridge Univ. Press, Cambridge, 2006.`
  - New: `Encyclopedia Math. Appl. \textbf{58}, Cambridge Univ. Press, New York, 2006.`
- **O9.** ANRY23: add the DOI.
  - Old: `Adv. Anal. Geom. \textbf{9}, De Gruyter, Berlin, 2023, 445--468.`
  - New: `Adv. Anal. Geom. \textbf{9}, De Gruyter, Berlin, 2023, 445--468, DOI 10.1515/9783110775389-011.`
- **Other suggestions:**
  - Add a standard reference for Wigner d-functions, d^l_{k0}(π/2) and spherical harmonics (e.g. Vilenkin's book) next to
    [BtD85] in Lemma 3.3.
  - In (ML-X), say that for convex bodies that are not C², W̃ must be read as a measure, since curvature is a measure.
  - The abstract's first sentence ("Gardner asked whether an origin-symmetric convex body…") may need the same adjustment
    as R10 if the book says "star bodies".

---

## Confirmation round (revision 1)

- Revision audited: commit `ef0281a4`.
  - `main.tex` md5 `3df6f5019e1f845581e63ec0bb321f58`, verified for both the working tree and `git show ef0281a4`.
  - `main.pdf` (working tree) md5 `1cc0446c9695ddcbee30814584d711ec`, 18 pp.

### Verdict: **PASS**

### 1. My required fixes

| Fix | Status in revision 1 |
|---|---|
| R1 | applied verbatim: B(201) = 1.1029673… (Lemma 3.5) |
| R2 | resolved by the other auditor's option. Theorem A and the abstract state 0.2743. The proof ends "With the blind reconstruction's cruder bound δ² ≤ 0.045356 the same computation gives 0.27717…". §1.5 says the weight bound "improves the constant 0.2772 of the blind reconstruction to the constant 0.2743 of Theorem A". The remaining 0.2772 in §1.5 describes what the blind reconstruction proved, which is correct. No inconsistency is left. |
| R3 | resolved: "An origin-symmetric star body of revolution" in Corollary B.1(b), and "an origin-symmetric C¹ star body of revolution" in §1.2 |
| R4 | resolved: the abstract has "$\rho$ satisfies $\|\rho/r-1\|_{C^2}\le0.09$ for some constant $r>0$" |
| R5 | resolved: "(ML) … together with (A), would settle the existence question for convex bodies in a Hausdorff neighbourhood of the ball", consistent with §1.3 and §8 |
| R6 | applied verbatim |
| R7 | applied verbatim: "scaling the slope on $(a+\eta,1]$ by $1.5$" |
| R8 | resolved: "above 0.6 (the minimum over the runs is 0.609, for k = 4)", matching `weighted_injectivity.txt` (0.6093, k=4, degree ≤ 16) |
| R9 | applied verbatim |
| R10(a)–(c) | applied verbatim; [Gar17] is placed between [Gar06] and [Gar26] |
| R11 | resolved: [GN18], J. Geom. Anal. 28 (2018), 3807–3828, with the arXiv number kept (acceptable) |

The revised wording of §1.1 and Remark 6.5(b) is correct whichever class of bodies p. 289 of [Gar06] uses. The abstract's
first sentence was left as it was, which was optional.

### 2. Other changes

- **0.2743 is what the proof gives.** √1.103·√0.0429 = 0.2175286 and √(2/π) = 0.7978846. The proof's displayed bound is
  1/(2π(√(2/π) − √𝒦δ)) = 0.2742368 ≤ 0.2743. With δ² = 0.045356 it is 0.2771692, so "0.27717…" is correct. The
  ingredients are unchanged and were all verified in round 1:
  - δ² ≤ 0.0429 from Lemma 4.1 (analytic chain 0.0428836);
  - 𝒦 ≤ 1.103 from Lemma 3.5 (exact for l ≤ 200, tail bound beyond);
  - the Funk inversion constant 2√(2π) from Lemma 3.7.
- **§1.3.** "The radial functions of Theorem C are not C¹: the slope of the profile jumps from 0 to about −2/a at
  |θ₃| = a, so they violate the C² hypotheses of Theorem A". This is correct:
  - R ≡ 1 on [−a, a], and |R′ + 2/a| ≤ 1 on (a, a+η) by Theorem C(ii); numerically R′(a+) = −4.00000 for a = ½.
  - Since a < 1, cos φ = √(1−a²) > 0 at the fold circle, so the jump in R′ is a jump in ∇ρ.
- **Remark 6.4.** "for a = ½ the conditions (eq:etaconds) require η ≤ 1/(256c_a) ≈ 2.1·10⁻⁶" is correct.
  - c_{1/2} = 25·76 = 1900, and 1/(256·1900) = 2.056·10⁻⁶.
  - This is the binding condition in (6.2); the other three allow η up to 3.3·10⁻⁵, 6.6·10⁻⁵ and 3.3·10⁻⁵.
  - The quoted η values (0.002 to 0.1) are therefore indeed far outside the proved range.

### 3. Nothing else changed

`git diff --word-diff 10a8a06e ef0281a4 -- paper/central-section-perimeters/main.tex` has exactly 15 hunks:

- abstract;
- §1.1, §1.2 and the statement of Theorem A;
- Corollary B.1(b);
- §1.3 and §1.5;
- Lemma 3.5 and the end of the proof of Theorem A;
- Remark 6.4 (two edits), Remark 6.5(b);
- §8.1 and §8.2;
- [Gar17] and [GN18].

All are the announced changes and agree with `REVISIONS.md` "Version 1, revision 1". There are no other text changes.

### 4. Build

Scratch build of `git show ef0281a4:…/main.tex` in `/tmp/csp_paper1_r1_build_6fEa`:

- 3 pdflatex passes, exit 0, 0 warnings, no undefined references;
- 3 underfull hboxes (cosmetic), 18 pages;
- PDF author "Curated by Paata Ivanisvili"; empty creator and producer;
- acknowledgment exact;
- text identical (pdftotext) to the working-tree `main.pdf`.
