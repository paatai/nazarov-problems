# Paper audit 2, version 3: flotation-homothety (N123)

Paper auditor 2, working independently of paper auditor 1: I did not open auditor 1's report or `code_audit1_v3/`.
Written on 2026-12-09.

- Audited files: `main.tex` md5 460cec3527d33559dbd5f120512d4703 (1166 lines) and `main.pdf` md5
  066a07cd064b806c1e226700d8c02c0e (27 pp.), with source commit c0b25525. HEAD (e3d120b6) has the same files under
  `paper/flotation-homothety/`.
- Version 2 for comparison: 914bc551.
- Read in full:
  - `targets/ROLES.md`, `STATUS.md` (version-3 part), `targets/flotation-homothety/AUDIT.md` (all passes, in
    particular "Coordinator's verdict, third pass"), `constructor_C.md`, `audit_hostile_C.md`,
    `blind_reconstruction_C.md`, and `data/pdf/P144.txt` (the ANRSY paper, Theorems 1.1 and 1.2);
  - all of `main.tex`, and the text diff `git diff 914bc551 c0b25525 -- paper/flotation-homothety/main.tex` (408
    insertions, 232 deletions);
  - every file in `code/`.
- Where I worked:
  - scratch code and outputs in `code_audit2_v3/`;
  - builds in `/tmp/audit2v3_build` (as submitted) and `/tmp/audit2v3_build_fix` (fix R2);
  - script reruns in `/tmp/audit2v3_rerun`.
- Constraints kept:
  - every run used `nice -n 10`, `timeout 600` and at most two cores;
  - no git writes;
  - nothing was changed outside this file and `code_audit2_v3/`;
  - no PDF or binary file was diffed or regex-processed (only md5 checksums and `pdfinfo`/log text were used).

## Verdict: **PASS WITH FIXES**

The proofs of Theorem 1.5(a)–(c) in C⁴, of Corollary 1.6 in C⁴, and of Lemmas 5.1–5.13 and Propositions 5.10 and
5.12 are correct and complete. Every constant in Table 1 and in the text checks out, by rerunning the paper's scripts
and by my own independent computations. The paper is consistent with the record (AUDIT.md, third pass) and with ANRSY.
The author line, `pdfauthor` and the acknowledgment comply with the rules.

The four required fixes are local:
- one wrong last digit;
- one PDF hyperlink defect, which is also the only warning in the log;
- one overstated hypothesis in the abstract;
- one interval-arithmetic defect in a script whose recorded output does not change.

None of them changes a theorem, a constant used downstream, or the page count.

## Required fixes

### R1. `main.tex` line 991 (proof of Lemma 5.13, Step 4): the last digit of C₄

The interval enclosure of C₄ at s = 2.65 has upper end 357.5727253 (my `code_audit2_v3/normalise_independent.py`).
`code/chain_interval.py` prints the same bound with `%.4f`, i.e. rounded to nearest, as "C_4 <= 357.5727". The paper
copied that value, which is *below* the bound. The statement's value C₄ = 357.6 and everything downstream are
unaffected.

- Old: `gives $C_4\le357.5727$ for $s=2.65$`
- New: `gives $C_4\le357.5728$ for $s=2.65$`

### R2. `main.tex` lines 536 and 538 (the display (SA)): duplicate PDF destination

The display (SA) is an `equation` environment with `\tag{SA}`. With hyperref it still creates the anchor
`equation.5.2` (p. 13), and the real equation (5.2), `eq:rules` on p. 14, then creates the same anchor again.

- The fresh build's log has the warning `pdfTeX warning (ext4): destination with the same identifier
  (name{equation.5.2}) has been already used, duplicate ignored`, issued at the shipout of p. 14. It is the only
  warning in the log.
- As a result, the three links `\eqref{eq:rules}` (lines 772, 898 and 900) jump to (SA) instead of (5.2).

Fix:
- Old (line 536): `\begin{equation}\label{eq:SA}\tag{SA}`
- New (line 536): `\begin{equation*}\label{eq:SA}\tag{SA}`
- Old (line 538): `\end{equation}`
- New (line 538): `\end{equation*}`

I tested this in `/tmp/audit2v3_build_fix`:
- the four passes exit 0 and the log has no warnings;
- the PDF still has 27 pp.;
- every label number and page in `main.aux` is unchanged, including `eq:SA` = (SA) with anchor `AMS.1` and
  `eq:rules` = 5.2 with anchor `equation.5.2`.

### R3. `main.tex` line 51 (abstract): the hypothesis of the curvature identity

The abstract says that the identity is "valid for every body with a $C^3$ support function". Lemma 5.5 is stated and
proved only for K ∈ 𝒦(r,R,𝗋₋,𝗋₊), i.e. origin-symmetric bodies with 𝗋 = h + h″ ≥ 𝗋₋ > 0, and with h ∈ C³. Φ₀
and ψ are defined only for such bodies.

- Old: `together with an exact identity, valid for every body with a $C^3$ support function, for the product`
- New: `together with an exact identity, valid for every origin-symmetric convex body with a $C^3$ support function and positive radius of curvature, for the product`

### R4. `code/chain_interval.py` lines 37–40 (helper `_mono`, used for γ₀ = arccos(h₋/R_x) and β₀/λ = arcsin(λ₀)/λ₀)

The comment and README line 52 say that the endpoint values are computed with 60 digits and "widened by 10⁻³⁵".
In fact the subtraction and addition of 10⁻³⁵ happen *after* the `with mp.workdps(60)` block, at the global 53-bit
precision with rounding to nearest.

- The widening is therefore lost, and the "enclosure" is a zero-width 53-bit point.
- For γ₀ and for arcsin(2/5) and arcsin(½) that point lies *above* the true value, so the lower endpoint is wrong:
  γ₀ is returned as 0.199579764922801744519…, against the true 0.199579764922801739453….
- `code_audit2_v3/mono_rounding_test.py` shows this; its output is in `mono_rounding_test_output.txt`.

The paper (§5.10) claims outward rounding for these computations, so the code must be fixed:

Old:
```python
    with mp.workdps(60):
        ya, yb = f(mpf(x.a)), f(mpf(x.b))
    lo_, hi_ = (ya, yb) if increasing else (yb, ya)
    return iv.mpf([lo_ - mpf('1e-35'), hi_ + mpf('1e-35')])
```

New:
```python
    with mp.workdps(60):
        ya, yb = f(mpf(x.a)), f(mpf(x.b))
        lo_, hi_ = (ya, yb) if increasing else (yb, ya)
        lo_, hi_ = lo_ - mpf('1e-35'), hi_ + mpf('1e-35')
    return iv.mpf([lo_, hi_])
```

With this change, `chain_interval_output.txt` is byte-identical to the recorded one
(`code_audit2_v3/chain_interval_fixedmono.py` differs from the original only in these lines and in its output path).
So no number in the paper changes. Only the md5 of `code/chain_interval.py` recorded in STATUS.md must be updated.

## Note for the coordinator (not a text fix)

The commit c0b25525 ("source; PDF held until final") still contains the version-2 `main.pdf` (md5
b735ff4080ed49bac4fbb146d51a9540, 22 pp.). The audited 27-page PDF (066a07cd…) exists only in the working tree.
After the fixes, rebuild and commit the new PDF. After R2, the sentence of STATUS.md l. 763, "The log has no errors or
warnings", becomes true. It is not true for the 066a07cd… build.

## Optional suggestions

- **S1.** In `code/chain_interval.py` lines 233, 241 and 245, print C₄, C₉ and C₅ rounded *up* (as `rup` does for
  Table 1) instead of with `%.4f`/`%.6e`, so that the recorded output can be quoted directly. If this is adopted, the
  output file and its md5 change.
- **S2.** STATUS.md l. 971 (and l. 989) quote "C₄ ≤ 357.5727", "C₉ ≤ 1.738959·10⁸" and "C₅ ≤ 1393.8879". These
  are rounded to nearest and lie slightly below the enclosures, which are 357.5727253, 1.738959268·10⁸ and
  1393.887933. Rounded up they are 357.5728, 1.738960·10⁸ and 1393.8880. The paper itself uses only 357.6 and
  1.739·10⁸ apart from R1, and γ ≥ 1.15·10⁻¹⁴ is unaffected.
- **S3.** In `code/chain_interval.py` line 247, ε = 1/9 is passed as a float (about 6·10⁻¹⁸ below 1/9) into a bound
  that needs an upper bound for ε. Use `I(1) / I(9)` inside `run`. The margin is irrelevant (0.34926 against the
  claimed 0.35).
- **S4.** §5.10, line 1034, says that the script "checks every numerical inequality used in Sections 5.5–5.8". The
  inequality δ̄_b < 1 of line 918 is printed (≤ 0.0065 and ≤ 0.0097) but not asserted. Add `assert hi(d['db']) < 1`.
- **S5.** §1.4, line 155, says "with $e_1$ of order $F'^2+|F''|$". The term −2h′FF′/(F²𝗋) of e₁ is of order
  |h′F′|. This is harmless in this informal paragraph, but "of order $F'^2+|F''|+|h'F'|$" would be exact.

## Record of checks

### 1. Mathematics (by hand; the symbolic parts with sympy in `code_audit2_v3/symbolic_checks.py`)

- **Set-up, (SA) and Table 1 constants independent of λ₀.**
  - From (SA) it follows that h_t, 𝗋_t ∈ [1−η₀, 1+η₀], |h_t′| ≤ η₀ and K_t ∈ 𝒦(h₋, R_x, 𝗋₋, 𝗋₊).
  - R_x ≤ 1.01005, F₋ = 0.9801, F₊ ≤ 1.02015, Q₋ ≥ 0.90474 and Q₊ ≤ 1.10523. ✓
- **Lemma 5.1 (chord bounds).** For |u| ≤ u₀ ≤ C₊, arccos is S₋⁻¹-Lipschitz on [−C₊, C₊], and the derivative rules
  (5.2) hold: β_θ = b/(PS) = 1 + U/(PS), β_u = −1/(PS), and D_θU = V − P₁β_θS, with D_θS, D_θC, U and V as
  printed. ✓ (sympy)
- **Lemma 5.2 (Φ_λ − Φ₀ = λ²𝓔_λ).** This is Taylor's formula with integral remainder for ℓ in u, with the
  substitution u = λv. ✓
- **Lemma 5.3 (first variation, C² only).** C¹ dependence of β₊ᵗ and b_t, the formula for 𝓛_λ, and d/dt Φ₀ = f +
  f(·+π/2). ✓
- **Lemma 5.4 (multipliers).** m_k ≥ 16β₀²/π² on S_low (6 ≤ |k| ≤ π/β₀, k ≡ 2 mod 4), including kβ₀ = π. ✓
- **Lemma 5.5 (curvature identity; "Lemma I").**
  - ϰ[z] = det(z′,z″)/det(z,z′)³, det(y,y′) = g², det(y′,y″) = g² + 2g′² − gg″, det(x,x′) = 𝗋h and det(x′,x″) = 𝗋².
  - h⁴(g² + 2g′² − gg″) = F²h𝗋(1+e₁), and q∘ψ = F⁴/(q(1+e₁)). ✓ (sympy)
  - 1 + e₁ > 0. ✓
  - F ∈ C² for h ∈ C³. ✓
- **Lemma 5.6 (C_* ≤ 0.6069).** c₁ = sin2γ₀/(2γ₀) and L_φ = R²/(𝗋₋r). The computed value is 0.60689…, below the
  quoted 0.6069. ✓
- **Lemma 5.7 (C_S ≤ 7.8273).** The projection Π removes the modes 0, ±2, with ‖Πg‖ ≤ 4‖g‖ by (5.1), and Πg = 4f + f″
  for every constant κ. ✓
- **Lemma 5.8 (Ξ = −1/(PS³); "Lemma X").**
  - The printed ∂_θΞ, ∂_θ²Ξ and ∂_u²Ξ equal D_θΞ, D_θD_θΞ and D_uD_uΞ (the sympy differences are 0).
  - At the disc the first two vanish, and ∂_u²Ξ = (Ξ^B)″ = −3(1+4u²)(1−u²)^(−7/2).
  - ξ₁ and ξ₂ are the monomial sums Σ η₀^(deg−1) sup|coefficient|, and ξ₁ has the stated closed form.
  - ξ₃ follows from the mean value theorem on the convex box 𝔅 = [𝗋₋,𝗋₊] × [−η₀,η₀]² × I_α, with the factor 1/S₋
    for α = arccos. ✓
- **Lemma 5.9 ("Lemma E").** (E2), (E3) and (E4), with C_E2, C_E3 (the larger of the two values is used), C_E4 and
  M₄^B = 6(1+4u₀²)(1−u₀²)^(−7/2). ✓
- **Proposition 5.10 ("Proposition A").**
  - Steps 1–3, with ψ a bijection of ℝ, and Lemma 5.5 applied at ψ(θ).
  - C_A = C_S·A₄ with A₁–A₄, E₁, δ_max and κ₃ as printed.
  - The enclosures are 189.22 and 310.03, against the quoted 189.3 and 310.1. ✓
- **Lemma 5.11 ("Lemma R′", C² only).**
  - The endpoint geometry (a)–(e) uses only (SA).
  - In (c), (τ_t^∓)′ − 1 = (U ∓ λtf′)/(PS).
  - In (d), |1/(PS) − 1/S^B| ≤ (κ_S d₁ + d₂)/(𝗋₋S₋²), which gives C_w. ✓
- **Proposition 5.12 ("Proposition C′").**
  - Schur's test for N₂, with norm 2(β₀ + C_αd₁)(1−δ_b)^(−1/2).
  - The duality on S_low with ‖w‖ ≤ π²/(16β₀²).
  - Θ_low, Θ_high and n₁₂, with the code formulas equal to the paper's.
  - σ₀² = π²/96 − 11/128, σ₁² = 3/8 + 4σ₀², σ_a² = (π²/3 − 3)/128 and σ_b² = 1/8 + 4σ_a² (sympy).
  - The contraction constants are 0.4987 and 0.4965 < 1. ✓
- **Lemma 5.13 (normalisation).**
  - The winding-number argument: |Υ − Υ₀| ≤ ϱe^ϱ/3 < ϱ/(2e^ϱ) ≤ |Υ₀| for ϱ ≤ 0.03, and Υ₀ has degree −1.
  - The Cauchy estimates, the Faà di Bruno formula with the Bell recurrence, and (5.6).
  - The bound is monotone in η (W₀/η and W_s/η are non-decreasing).
  - The only uses are with η < γ ≤ 0.01. ✓
- **Theorem 1.5 (§5.8).**
  - (a): d₂ ≤ C_Aλ²d₄ ≤ 189.3 · 1.37·10⁻⁴ λ² = 0.0259341λ² < 0.026λ².
  - (b): 357.6 · 3.8·10⁻⁷ = 1.35888·10⁻⁴ < 1.37·10⁻⁴, and λ ≤ π((1+Γ)/(1−Γ))²/9 ≤ 0.34926 < 0.35 ≤ λ₀ for D > 7/18.
  - (c): 357.6 · 1.95·10⁻⁷ < 7.0·10⁻⁵, 310.1 · 7.0·10⁻⁵ = 0.021707 < 0.02173, and λ ≤ 0.47766 < ½ for D > 0.348. ✓
- **Corollaries (§5.9).** Corollary 1.6 has a full C⁴ proof. Corollary 1.7 applies ANRSY Theorem 1.1 within its
  hypotheses: a compact I ⊂ (0,½), K′ origin-symmetric with K′^D = λK′ for D ∈ I, and
  (1−γ_I)B ⊂ K′ ⊂ (1+γ_I)B. ✓
- **The C^m remark (m ≥ 4) and Remark 6.2.**
  - "holds verbatim with the C^m norm for every m ≥ 4" ✓.
  - Remark 6.2(i): γ = 2·10⁻⁶/C₉ ≥ 1.15·10⁻¹⁴, and the minimum with 0.06 is inactive because that proof uses η < γ.
  - Remark 6.2(ii) agrees with the version-2 text.
  - Remark 6.2(iii) marks the blind's constants as unchecked and unused. ✓

### 2. Interval arithmetic

- **`code/constants_c4.py` is rigorous.**
  - It uses mpmath `iv` with outward rounding.
  - P ∈ [𝗋₋, 𝗋₊] and P₁, P₂ ∈ [−η₀, η₀] are enclosed.
  - The α-range [arccos C₊ − 10⁻¹², π − arccos C₊ + 10⁻¹²] is cut into 400 cells, and each cell maximum is converted
    to float with the factor (1 + 10⁻¹²).
  - `code_audit2_v3/enclosure_endpoints.py` checks in exact rational arithmetic that the floating-point box encloses
    the true ranges for both λ₀, with margins of 10⁻¹² for α. ✓
- **`code/chain_interval.py` is rigorous except for `_mono` (R4).**
  - The Bell recurrence and the Cauchy estimates are correct.
  - The float inputs 0.4, 0.026 and 0.01 enter on the conservative side.
  - The exception is ε = 1/9 (S3).
- **Independent re-enclosure of ξ₁, ξ₂ and ξ₃** (`code_audit2_v3/xi_independent.py`).
  - Method: the paper's printed formulas; interval arccos C₊ by bisection with the interval cosine; 1000 α-cells × 2
    P-cells; 30 digits.

    | Quantity | λ₀ = 2/5: mine | λ₀ = 2/5: Table 1 | λ₀ = ½: mine | λ₀ = ½: Table 1 |
    |---|---|---|---|---|
    | ξ₁ | 3.395341 | 3.3954 | 5.045242 | 5.0453 |
    | ξ₂ | 5.498518 | 5.5007 | 8.383926 | 8.3880 |
    | ξ₃ | 99.639 | 100.87 | 211.784 | 214.65 |

  - For λ₀ = 2/5, the four suprema in ξ₃ are at most 33.196, 7.757, 1.666 and 51.906, against the quoted 33.29, 7.83,
    1.67 and 52.87.
  - The table's values are upper ends rounded up.
  - All values are confirmed. ✓
- **Independent normalisation constants** (`code_audit2_v3/normalise_independent.py`).
  - C₄ ≤ 357.572726 (s = 2.65, W_s ≤ 0.428798), C₉ ≤ 1.738959268·10⁸ (s = 2.80) and C₅ ≤ 1393.888 (s = 2.742).
  - Monotone in η on the grid 10⁻⁴, …, 10⁻².
  - All products and λ-bounds as in §1 above. ✓

### 3. Reruns of `code/`

All eight scripts were rerun in a copy under `/tmp/audit2v3_rerun`, with `constants_c4.py` run for both λ₀. All nine
recorded outputs were reproduced byte for byte, and every md5 equals the one in STATUS.md:

| Output | md5 |
|---|---|
| `chain_interval_output.txt` | b55057a2… |
| `constants_c4_output.txt` | ee3235e7… |
| `constants_c4_lam05_output.txt` | 29668bf9… |
| `identity_symbolic_output.txt` | 67c7914b… |
| `numerics_c4_output.txt` | c94e9278… |
| `xi_fd_check_output.txt` | eb65f78f… |
| `xi_sampling_check_output.txt` | d1f91d51… |
| `test_radon_output.txt` | 261cb282… |
| `constants_local_output.txt` | af113509… |

- `constants_local.py` is labelled in the README as the version-2 script, kept for the record and not used in
  version 3.
- Every constant quoted in the paper agrees with these outputs (Table 1 rounded in the safe direction) except the
  digit of R1.
- The values in §6.4 and Remark 6.5 agree with `numerics_c4_output.txt` and `test_radon_output.txt`.

### 4. Consistency

- **Abstract, §1 and Theorem 1.5 agree:**
  - D ∈ (7/18, ½) with γ = 3.8·10⁻⁷;
  - C_A ≤ 189.3, c₀′ = 0.026 and the factor 357.6;
  - λ < 0.35;
  - the variant (c): D ∈ (0.348, ½) with γ = 1.95·10⁻⁷.
- **Abstract, ANRSY.** The abstract describes ANRSY Theorem 1.2 (asymmetric solutions with D → ½ and λ → 0)
  correctly.
- **Credits, §1.7.** The lists of hostile-only items (the normalisation constants, γ ≥ 1.15·10⁻¹⁴ for m = 9, and the
  C⁴ statement on the subinterval) and of blind-only items match the third-pass verdict in AUDIT.md.
- **Verification paragraph, §5.10.** It names exactly the two certified families (ξ₁–ξ₃ and C₄, C₉).
- **Open problems.** Problems 6.3–6.4 and Remark 6.5 (m = 3, with heuristics labelled as such) are consistent with the
  theorem.
- **Leftovers of the version-2 C⁹ proof** (m = 9, ε = 1/25, D > 23/50, the interpolation, the minimum with 0.06)
  appear only in historical text: the paragraph after Theorem 1.5, §1.7 and Remark 6.2. C₉ itself is a current
  statement of Lemma 5.13, used only by Remark 6.2(i).
- **References.** All cross-references and the sixteen citations resolve, with no undefined references in the log.

### 5. Author line, acknowledgment, names

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 44), `pdfauthor={Curated by Paata Ivanisvili}`
  (line 7), and `pdfinfo` Author "Curated by Paata Ivanisvili". ✓
- The acknowledgment (lines 1108–1109) matches the prescribed sentence character for character. ✓
- There are no other company or product names, no e-mail addresses and no affiliations or addresses anywhere in
  `main.tex` or in the PDF metadata. ✓

### 6. Fresh build (`/tmp/audit2v3_build`)

- Settings: pdfTeX 1.40.25 (TeX Live 2023), `SOURCE_DATE_EPOCH=1796789400` and `FORCE_SOURCE_DATE=1`, four passes of
  `nice -n 10 timeout 600 pdflatex -interaction=nonstopmode main.tex`. Every pass exits 0.
- The output is `main.pdf` with 27 pages, md5 066a07cd064b806c1e226700d8c02c0e, identical to the submitted PDF.
- The log has no errors, no undefined references or citations, no overfull or underfull boxes and no rerun request.
- It has exactly **one warning**: the pdfTeX duplicate destination `equation.5.2` (fix R2).
- With R2 applied the log is clean and the PDF still has 27 pp.

## Confirmation round (version 3, revision 1)

Paper auditor 2, 2026-12-09. Audited: source commit 40ddfec3 (STATUS e7cfdc68), with `main.tex` md5
abbcc99a2476c24970b0ffb612e66b9b, and the working-tree `main.pdf`, md5 dda3b16f1dc5921607d0362f96b3a06b. Sources
read: `REVISIONS.md` ("Version 3, revision 1") and the text diff
`git diff c0b25525 40ddfec3 -- paper/flotation-homothety/main.tex paper/flotation-homothety/code/`. No PDF was diffed.
No git writes were made, and only this section was added.

### Verdict: **PASS**

### Item-by-item check

- **R1 (l. 991): applied exactly.** `$C_4\le357.5727$` became `$C_4\le357.5728$`, and nothing else on the line
  changed.
- **R2 (l. 536 and l. 538): applied exactly.** The (SA) display is now `\begin{equation*}\label{eq:SA}\tag{SA}` …
  `\end{equation*}`. This is also the other auditor's Fix 2.
- **R3 (l. 51, abstract): applied exactly, with my wording.** The text now reads "valid for every origin-symmetric
  convex body with a $C^3$ support function and positive radius of curvature, for the product". This is also the
  other auditor's Fix 3.
- **R4 (`code/chain_interval.py`, `_mono`): applied exactly.**
  - The widening now happens inside `with mp.workdps(60):`, and the function returns `iv.mpf([lo_, hi_])`.
  - The committed file (md5 81acd1ab082d882bab0817413c232be8) is identical to my tested copy
    `code_audit2_v3/chain_interval_fixedmono.py`, except for that copy's output path.
  - The comment in `_mono` and README l. 52 ("widened by 10⁻³⁵") are now true.
- **Fix 1 (§1.7, l. 164): no error.** I checked every statement against `targets/flotation-homothety/AUDIT.md` and
  against the pass records it cites:
  - "three passes, each with a hostile audit of the proofs and a blind reconstruction of the main claims without
    access to their proofs": true. The passes had the hostile audit and the level-1 blind; hostile B and blind B,
    level 1; and hostile C and blind C, level 2, the last working from `blind_statements_C.md` only.
  - "the first pass gave" Theorem 1.1, Corollaries 1.2–1.4 and Sections 2–4, "the second the $C^9$ result of
    Remark 6.2(i)" (that is, Theorem B), and "the third" Theorem 1.5 and Sections 5.2–5.10: these match AUDIT.md.
  - In the third pass the hostile audit "re-enclosed the computer-assisted constants with its own interval
    arithmetic": true (`audit_hostile_C.md` §3.2–3.3, its own evaluator on mpmath `iv`).
  - "its corrections that concern this paper are applied here": true. AUDIT.md says "all fixes … §2 are to be
    applied", and with R4 the last open part of m7 is now applied.
  - "the blind reconstruction proved Theorem 1.5(a)–(c) and Propositions 5.10 and 5.12, partly by different
    arguments": true. AUDIT.md lists C4(a), C4(b), Prop C′ and Prop A as all proved, together with the variant
    λ ≤ ½, which is (c).
  - "Only the hostile audit checked the constants $C_4$ and $C_9$ …, the constant of Remark 6.2(i) and the $C^4$ form
    of Corollary 1.7": these are exactly AUDIT.md's three "hostile only" items.
  - The parenthetical "the blind reconstruction proved a smaller constant than $C_4$ for $\eta\le10^{-2}$" is
    supported by `blind_reconstruction_C.md` §5 (C₄ ≤ 117.2 at η₀ = 10⁻², l. 414 and l. 417). AUDIT.md records only
    the headline value 95.19 for η ≤ 10⁻⁴; that is no contradiction.
  - "No pass checked the $C^4$ form of Corollary 1.6, whose proof is that of its $C^9$ form, checked by the hostile
    audit of the second pass": true. The third pass did not claim C⁴ (C1). Hostile audit B found (C1) "VALID WITH
    FIXES", and blind B did H1 and H2 only.
  - The paragraph compiles cleanly, and every reference in it resolves.
- **Nothing else changed.** Within `main.tex` and `code/`, the diff c0b25525..40ddfec3 changes exactly five lines of
  `main.tex` (l. 51, l. 164, l. 536, l. 538 and l. 991) and one hunk of `code/chain_interval.py` (+3/−2). No other
  file in `code/` changed. 40ddfec3..e7cfdc68 changes only one line of STATUS.md.
- **Build (`/tmp/audit2v3r1_build`, from `git show 40ddfec3:…/main.tex`).**
  - Settings: `SOURCE_DATE_EPOCH=1796791200` and `FORCE_SOURCE_DATE=1`, four passes of
    `nice -n 10 timeout 600 pdflatex -interaction=nonstopmode`. Every pass exits 0.
  - The log has no warnings of any kind (no duplicate destination), no errors, no undefined references or citations
    and no overfull or underfull boxes.
  - The PDF has 27 pages, and its md5 dda3b16f1dc5921607d0362f96b3a06b equals the working-tree `main.pdf`.
- **Rerun of `code/chain_interval.py` (from `git archive 40ddfec3`, with the old output file deleted first).**
  - Exit 0, ending "all checks passed".
  - The output md5 is b55057a220fc6f6fdcedc79201a8113b, byte-identical to the recorded `chain_interval_output.txt`.

### Record note for the coordinator (not a paper fix)

- STATUS.md l. 958 still lists the old md5 8220895b2648478d67b2e5d087c542ab for `code/chain_interval.py`. The
  revision-1 file has md5 81acd1ab082d882bab0817413c232be8, the update my R4 asked for. The output md5 b55057a2… is
  unchanged.
- As planned, the 27-page PDF dda3b16f… is so far only in the working tree.
