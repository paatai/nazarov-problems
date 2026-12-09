# Paper audit 1: `paper/bergman-angular-mass/`, version 1

- **Auditor:** paper auditor 1. I worked independently and did not read any other auditor's report.
- **Object:** `main.tex` (md5 `02c691f885a5d55a5686025119477126`) and `main.pdf` (md5 `38d55cea17ec615648d58c1496de1b90`), source commit `b5344ff4`, 11 pages.
- **Scratch files** (in `code_audit1/`):
  - `audit1_constants.py` and `.txt`: Arb ball arithmetic at 200 bits, written independently of `code/`.
  - `audit1_quadrature.py` and `.txt`.
  - `audit1_witness.py` and `.txt`.
  - `rerun_summary.txt`.
- **Equation numbers** below follow the PDF.

## Verdict: PASS WITH FIXES

Every theorem and proposition is correct as stated.

- Every constant I recomputed agrees with the paper to all printed digits.
- Every numerical claim is labelled as numerical.
- The attribution to Ortel–Smith and Marshall–Smith is honest.

Four text corrections are required; none of them changes a theorem:

- **R1 and R2:** two statements of the open range are inaccurate. In §7, "open for ε ≤ 83.70°" contradicts Theorem 2 on (83.6969°, 83.70°].
- **R3:** the switch point 96.30° in the Table 1 caption is false; the true value is 96.30300007°.
- **R4:** "(1.1)" in the MS99 quotation clashes with the paper's own (1.1).

## Required fixes

Each old text occurs exactly once in `main.tex` (checked with `grep -c -F`). With all four fixes applied, a scratch copy builds cleanly at 11 pages.

### R1. Abstract (line 48): the open range

Old:
```
These improvements are incremental, and the question for small sectors remains open.
```
New:
```
These improvements are incremental, and the question remains open for every $\eps\le83.69^\circ$.
```
**Why:** the question is open for every half-angle up to ε_C = 83.6969°, that is, for sectors of opening up to 167.39°. "Small sectors" understates the open range and does not match Theorem 2 or §7.

### R2. §7, first sentence (line 340): contradicts Theorem 2

Old:
```
The Question remains open for $\eps\le83.70^\circ$.
```
New:
```
The Question remains open for $\eps\le\eps_C$, where $\eps_C=83.6968975\ldots^\circ$ is the threshold of Theorem~\ref{thm2} with $C=g(\alpha_*)$.
```
**Why:** Theorem 1(a) gives C_00 ≤ g(α_*). Theorem 2 with C = g(α_*) then proves δ(ε) > 0 for every ε > 83.6968975…°, so the Question is settled on (83.6969°, 83.70°], and calling it open there is false. Theorem 2's own sentence "δ(ε) > 0 for every ε > 83.70°" is a correct, weaker statement and can stay.

### R3. Table 1 caption (line 125): false switch point

Old:
```
For $\eps\ge96.30^\circ$ the term
```
New:
```
For $\eps\ge96.31^\circ$ the term
```
**Why:** in Theorem 2(ii), \(|c|/(1+|c|) > 1/(2C)\) holds iff \(|\cos ε| > 1/(2C-1)\), that is, iff \(ε > π - ε_C = 90° + \arcsin(1/(2C-1))\).

- For C = 5.0543 this is 96.30300007°; for C = g(α_*) it is 96.30310243°.
- At ε = 96.30°, ball arithmetic gives \(|c|/(1+|c|) = 0.0988834 < 1/(2C) = 0.0989257\), and the same holds at 96.303° (`audit1_constants.txt`, §4).
- So the caption's claim fails on [96.30°, 96.303°]. The value 96.31° is safe for both choices of C; "for ε > π − ε_C" would also be correct.

### R4. §1.1 (line 62): equation-number clash in the MS99 quotation

Old:
```
and wrote \cite[p.~94]{MS99}: ``it is an open problem
```
New:
```
and wrote \cite[p.~94]{MS99}, where their (1.1) is this inequality: ``it is an open problem
```
**Why:** inside the quotation, "(1.1)" uses MS99's own numbering and means their univalent inequality. In this paper, (1.1) is the displayed definition of C_0 in §1.2 (`eq:C0`), so as printed the quotation points the reader to the wrong formula. The quoted words themselves match MS99 p. 94 verbatim; I checked them against the journal version.

## Optional suggestions (not required)

Each old text below is unique. With all of them applied as well, the build is clean but runs to 12 pages; S1b and S4 add the most length.

- **S1. Abstract (line 48), δ(ε) notation.** The abstract uses δ(ε) first for the univalent Marshall–Smith constant and then for the infimum over all f, which is a different quantity.
  - Old: `Marshall and Smith proved that $\int_{f^{-1}(\Sigma_\eps)}|f|\dd A\ge\delta(\eps)\|f\|_1$ for every univalent`
    New: `Marshall and Smith proved that for every $\eps>0$ there is $\delta_{\mathrm u}(\eps)>0$ with $\int_{f^{-1}(\Sigma_\eps)}|f|\dd A\ge\delta_{\mathrm u}(\eps)\|f\|_1$ for every univalent`
  - Old: `and asked, as did Nazarov and Sodin, whether univalence can be dropped.`
    New: `and asked, as did Nazarov and Sodin, whether univalence can be dropped, that is, whether the best constant $\delta(\eps)$ over all $f\in L^1_a$ with $f(0)=0$ is positive.`
- **S2. Abstract (line 48), "show no sign".** This is stronger than §8 supports: the minima are still decreasing, and at 30° a \((\log n)^{-q}\) decay fits about as well as a positive limit.
  - Old: `Numerical experiments, which are evidence only, show no sign that $\delta(\eps)$ vanishes.`
  - New: `Numerical experiments, which are evidence only, do not decide the question: the polynomial minima still decrease slowly at the largest degrees computed.`
- **S3. Theorem 2 (line 109), "that is".** The two ranges are not the same: ε > 83.70° corresponds to an opening of 167.40°, while 167.394° corresponds to ε = 83.697°.
  - Old: `Hence $\delta(\eps)>0$ for every $\eps>83.70^\circ$, that is, for every sector of opening larger than $167.394^\circ$.`
  - New: `Hence $\delta(\eps)>0$ for every $\eps>83.70^\circ$, and indeed for every sector of opening larger than $167.394^\circ$.`
- **S4. §1.3 (line 100), "the integral operator used in the proof".** Two operators are used. g(α) is the exact norm of the operator of (2.2), used in part (a). By (2.9) it is only a lower bound for the norm of the operator of (2.3), used in part (b); equality is certified only for α ∈ {1, 1.14, α_*} (Remark 2.11).
  - Old: `of the integral operator used in the proof (Remark~\ref{rem:exact})`
  - New: `of the integral operator used in the proof of part~(a), and a lower bound for the norm of the operator used in part~(b) (Remark~\ref{rem:exact})`
- **S5. §3 (line 284).** The claim is proved only within the linear program, so it should say so.
  - Old: `symmetry gives nothing beyond Theorem~\ref{thm2}, since`
  - New: `symmetry gives the linear program of Remark~\ref{rem:LP} nothing beyond Theorem~\ref{thm2}, since`
- **S6. §8 (line 389).** Two different "best-found" degree-16 values, 2.1354 and 2.145773, appear in one paragraph.
  - Old: `gives best-found values $1.6641$`
  - New: `gave, before the rerun described below, best-found values $1.6641$`
- **S7. Remark 6.1 proof (line 331).** The recursion uses \(n_{j-1}\) at j = 1, but \(n_0\) is never defined.
  - Old: `Put $s_0=\frac12$. Given`
  - New: `Put $s_0=\frac12$ and $n_0=0$. Given`
- **S8. Bibliography, DLMF (line 419).**
  - Old: `Chapter~15, \texttt{https://dlmf.nist.gov/15}.`
  - New: `Chapter~15, \texttt{https://dlmf.nist.gov/15} (accessed December 2026).`
- **S9. The witness C_00 ≥ 2.1457.** It could be certified, for example by computing the θ-integral of |Re p| exactly (from roots) and bounding the radial quadrature error rigorously; it could then be stated as a theorem. As it stands it is correctly labelled numerical.
- **S10. Markers.** This audit independently confirmed several marked statements:
  - (∗): Theorem 1(b) and Remark 2.11 for α ∈ {1, 1.14, α_*};
  - (†): Remark 2.12 (C_00 > π/2) and Proposition 3 (second part);
  - (‡): Table 1, the cross-check values 2.05809, 2.29057 and 2.31772, and the witness 2.1457.

  The writer may update these markers once both paper audits are in.

## What I checked

### 1. Theorem 1(a) and (b)

**Part (a).** I re-derived \(C_{00} \le g(α) = 2(α+1)G_α(1) = 2(α+1)Γ(α)/Γ(1+α/2)^2\) from three ingredients: the reproducing formula (2.2) with f(0) = 0, the column integral of Lemma 2.5, and Euler's transformation followed by Gauss summation. In ball arithmetic:

- g(1) = 16/π;
- g(1.14) = 5.0542274131… < 5.0543;
- g(1.140780061) = 5.05422633173… < 5.0542264. The paper defines α_* as this rational number in Theorem 1(a), so every statement about g(α_*) matches what the script certifies.

For inf g:

- I checked the paper's reductions by hand:
  - g ≥ 5.707 on (0, 0.45], since Γ(1.45) = 0.88566… and Γ is decreasing on [1, 1.46];
  - for α ≥ 0.45, the ratio g(α+2)/g(α) = 4α(α+3)/(α+2)² is at least 1 (I checked this identity at several points).
- My own mean-value bisection with a digamma enclosure of g′/g, over 157 pieces, gives g ≥ 5.0542262499 on [0.45, 2.45].
- The exact minimizer is α\* = 1.14078006059…, with g(α\*) = 5.05422633173227963….
- So inf g ∈ [5.0542262499, 5.0542263318], as the paper states.

**Part (b).** I re-derived Lemma 2.8, both (2.9) and (2.10). I checked the closed forms of the three Cauchy–Schwarz integrals against quadrature at x = 0.5 (`audit1_quadrature.txt`, item (b)). I checked the convexity tail argument by hand.

My certificate uses the same 4000 pieces of [0, 0.95] as the paper but a different enclosure, so it is independent of the paper's ball-evaluation method:

- On each piece [a, b], I bound each ₂F₁ factor by monotonicity in x; I checked the sign pattern of the Taylor coefficients for this.
- The one negative Taylor coefficient of F(c, −β/2) is absorbed by a linear term cβ(b − a).
- Everything is computed with Arb at 200 bits.

Results:

| α | β | max of the bound B on [0, 0.95] | 2G_α(1) |
|---|---|---|---|
| 1.14 | 3.1 | < 2.335153 | 2.361789 |
| 1.140780061 | 3.1 | < 2.334470 | 2.360927 |
| 1 | 2.9 | < 2.486268 | 8/π = 2.546479 |

The tail condition \((1-x_2)^{α-1} \le 2G_α'(x_2)\) at x₂ = 0.95 is certified in all three cases, with values 0.65744 ≤ 0.79590, 0.65590 ≤ 0.79361, and 1 ≤ 1.31600. This confirms C_0 ≤ g(1.14) < 5.0543 and C_0 ≤ 16/π.

The paper's printed bounds 2.3352 and 2.4874 lie above my maxima, as they should. My centred polar quadrature reproduces the cross-check values Φ = 2.05809, 2.29057 and 2.31772.

Remark 2.6: the two terms 5.58677… and 5.61132… are confirmed, and so is 3(1 + 0.786) = 5.358.

### 2. The δ(ε) formula and the thresholds

I re-derived Theorem 2 from (L1) and (L2), with the four-atom extremal measure of Remark 3.1 (masses and both constraints checked exactly). Thresholds, as certified ball enclosures:

| Quantity | Value |
|---|---|
| ε_C, C = 5.0543 | 83.69699993445° |
| ε_C, C = g(α_*) | 83.69689756507° |
| Opening, C = 5.0543 | 167.393999869° (so "larger than 167.394°" is correct) |
| Threshold of (1.2), C = 5.0543 | 84.35035860°, a gain of 0.65° |
| Threshold of (1.2), C = 7 | 85.91438322° |
| Huang plus duality, C = 7 | 85.58827421° |
| η | < 6.30300007° |
| Proposition 3, arccos(1/5.0543) | 78.58866103° |
| ε_C, C = 2.135 | 72.19307400° |
| δ(π/2) ≥ 1/(2g(α_*)) | 0.0989271… > 0.098927 |

### 3. The one-line proof that (i) ≥ (1.2)

The difference (i) − (1.2) equals \(c\,(t-1+1/C)/(1-c)\) with t = tan(ε/2); this holds identically, to within 3·10⁻⁵² over 2000 random (C, ε). It is non-negative because t ≥ (√(1+4C²) − 1)/(2C) ≥ 1 − 1/C. The proof is correct.

I re-derived (1.2) itself from the Ortel–Smith inequality (apply it to −f with C ≥ C_00); this is consistent with the paper.

### 4. Theorem 2 and Table 1

All 13 printed entries are certified to be at most the exact bound. Using C = g(α_*) instead of 5.0543 raises the entries by at most 1.78·10⁻⁶, consistent with the caption's "less than 2·10⁻⁶". The caption's 96.30° claim is wrong (R3).

### 5. The witness C_00 ≥ 2.1457

My own evaluation of `c00_lower_deg16_coeffs.txt` computes the θ-integral of |Re p| exactly via companion-matrix roots and uses two Gauss–Legendre radial rules. Both give the ratio **2.1457727**. The paper labels the witness numerical in §1.3, §7 and §8, which is correct.

### 6. Propositions 3 and 5

- **Proposition 3:** both parts were re-derived; the symmetric-sector bound and the real-coefficient reflection argument are correct.
- **Proposition 5:**
  - (a): the infimum is attained by compactness of the unit sphere of a finite-dimensional space, using lower semicontinuity from Fatou's lemma. For δ_n ↓ δ, the paper uses three steps:
    - the dilations converge, f_ρ → f in L¹, by Scheffé's lemma;
    - the Taylor polynomials of f_ρ converge to f_ρ uniformly on the closed disk;
    - g ↦ μ_g(Σ_ε) is continuous in L¹ at f, because f⁻¹(∂Σ_ε) is null.
  - (b): the sub-mean-value estimate, normal families, the doubling bound ‖f‖_{L¹(rD)} ≥ 1/M, and Fatou's lemma.
  - Both arguments are correct.

### 7. ε ≤ 30° cannot be reached by linear-moment arguments

This is **proved** (Proposition 4), and δ_lin is defined precisely. I re-derived the proof and checked the moments in ball arithmetic:

- The three-arc measure (density 1/π on three arcs of length π/3) is a probability measure that gives no mass to I_{π/6}.
- Its first moment vanishes, which is (L1).
- Its image modulo π is uniform, so ∫|cos(φ+β)| dν = 2/π ≥ 1/C for every β whenever C ≥ π/2, which is (L2).

The scope "whatever the value of C_00" is correct, since C_00 ≥ π/2.

### 8. The linear-programming thresholds

All are labelled numerical: "Numerically (linear programming, §4)", "The linear program (numerical)", and the caption of Table 2. `lp_cap_check.txt` and `linear_cap.txt` reproduce them.

### Other proofs

- Lemmas 2.1, 2.4 and 2.5 and the proof of Theorem 1(a): correct.
- Remark 2.12: correct. D′(0) = −4/15, and the first variation of ‖f_t‖₁ vanishes.
- Remark 6.1: correct conditional on (H), apart from the missing n₀ (S7).
- Proposition 7.1 (a)–(c): correct; (c) uses the Herglotz lower bound.

### Citations and scope

- **Huang 1993.** The statement (H) is given exactly as MS99 p. 95 quotes it; I verified this against the journal PDF. Remark 6.1 is headed "conditional on (H)", and no proved claim uses it. The value 85.59° is labelled as derived by the authors.
- **Axler.** Used only for the historical bound C_0 < 7, which is quoted via OS88, and for a speculation flagged with †. Nothing proved rests on it.
- **Attribution.** Theorem 2 is titled "the sharp form of the Ortel–Smith bound". §1.4 credits OS88 §2, the second alternative of Lemma 1, with the core argument, says that most of the gain comes from the constant, and calls the results "modest and incremental". Lemma 2.5 is credited to Liu15. There is no novelty overclaim.
- **Bibliography.** I checked the entries against these sources:

  | Entries | Checked against |
  |---|---|
  | OS88, MS99, Liu15, NPS05, FR74, HKZ00 | Crossref |
  | NS04 | arXiv math/0410341 |
  | Hu94 | RIMS Kôkyûroku 882 contents (pp. 125–131) |
  | Hu93 | MS99's reference list |

  All match.
- **Quotations.** The quotations of MS99 p. 94 and NS04 §1 are verbatim.
- **Scope.** The title, the abstract and §1.4 do not claim to solve the Question. The remaining inaccuracies are R1 and R2.

### Scripts

All 18 non-long scripts in `code/` were rerun in a `/tmp` copy, and every output is byte-identical to the stored `.txt` file (see `rerun_summary.txt`).

The long optimizations, `c00_lower.py` and `c00_lower_deg16.py` were not rerun. Instead, I evaluated their stored witnesses with my own quadrature, which locates the sector-boundary crossings on each circle by bisection (`audit1_witness.txt`):

| ε | Degree | Ratio | Table 3 entry |
|---|---|---|---|
| 90° | 24 | 0.384286 | 0.3843 |
| 60° | 32 | 0.168988 | 0.1690 |
| 45° | 128 | 0.077296 | 0.0774 |
| 30° | 96 | 0.034271 | 0.0343 |

Every ratio is at most its table entry, as rounding up requires.

### Formalities

- Clean build in `/tmp/audit1-build`: 11 pages, no errors, no undefined references, no overfull boxes. There are two cosmetic underfull hboxes in the §9 file list.
- The author line and the PDF Author field are exactly "Curated by Paata Ivanisvili".
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- No company names appear beyond the mandated acknowledgment. OpenAlex is a bibliographic database, which is acceptable.

### Not checked

- **OS88.** The publisher's PDF was behind a bot check, so I could not read it. I checked the paper's account of OS88 pp. 500–501 and of (1.2) against the hostile audit's quotation, and re-derived (1.2) from it; everything is consistent.
- **Axler 1988 and Huang 1993.** Not accessed; nothing proved depends on either.
