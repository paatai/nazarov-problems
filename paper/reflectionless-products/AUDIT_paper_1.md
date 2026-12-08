# Paper audit 1 — `paper/reflectionless-products/main.tex` / `main.pdf`

Auditor: paper auditor 1 (independent; `AUDIT_paper_2.md` not read).
Audited version: `main.tex` md5 690cad7f7e1f4907bfd15428962ac43e, `main.pdf` md5 dfa7fc120695d11d3f95f74708f55f83
(both recomputed at the start of the audit; they match `STATUS.md`). 20 pages.
Scratch files: `paper/reflectionless-products/code_audit1/`.

Status: FINAL. **Verdict: PASS WITH FIXES** (three required fixes F1–F3, all wording, none affecting a proof; §9).

## 1. Line-by-line check of the mathematics

### §2 (Theorem A)
- (2.1)–(2.3), closed form of c_{d,s}: checked (a − n/2 = (β+1)/2 with n = d−1, a = (s+1)/2).
- Lemma 2.4: checked. (i) the bound (|x'−y'|²+(t−τ)²)^{(1−s)/2} ≤ |x'−y'|^{1−s} uses 1−s<0; (ii) h(t) = c_{d,s}|t|^{−1−β}
  for |t| ≥ 1 and h bounded above and below on |t|<1: correct.
- Lemma 2.5: checked. Operator norm of DK(z) = max(1, s)|z|^{−s−1} = s|z|^{−s−1} since s > d−1 ≥ 1. The splitting into
  U×U, U^c×U, U×U^c, U^c×U^c and the identification of the mixed pieces with ∫_{U^c} ψ R(fμ) dμ are correct; the
  independence of ψ and U is correctly argued.
- Proposition 2.8: checked step by step (uniform bound C_f, limit of Λ_n for u ≠ 0 via the tail bound C_3(n−n_0)^{−β},
  the diagonal case u = 0 via oddness of K(·,0) on the shell, dominated convergence on the finite measure ν×ν on J×J).
- Proof of Theorem A (converse with f = a(x')G(t)): correct.
- Remark 2.9 (a)–(c): correct (c: uniqueness of Haar measure on bounded slices plus π–λ).

### §3 (one-dimensional tools)
- Absolute convergence of (1.3), Lemma 3.1, Lemma 3.2 (truncated field; (3.3) via |τ| − |t| ≥ |τ|/R for |t| < R−1 ≤ |τ|−1),
  Lemma 3.4 (pointwise criterion; the converse via the signed measure (W_ν − c)ν annihilating Lip_0), Corollary 3.5:
  checked.
- Lemma 3.6: checked. (i) the pairing of i = l with i = −l−1 and the count of the 2|j|+1 leftover terms; (ii) the
  shift identity; (iii) holomorphy on the strip D and the termwise derivative; (iv) the decomposition with the m-th
  bracket ≤ βP(mP)^{−1−β}; (v) the transport σ ↦ τ_1, τ_2 onto ν|(t−P,t), ν|(t,t+P), and the Fubini–Tonelli argument
  with symmetric partial sums. Corollary 3.7 and Remark 3.8: checked.

### §4 (Proposition B, Theorem C, Proposition 4.3, Theorem D, Corollary E)
- Proposition B: checked (E(q_0) = bΦ_{2h}(−h) = 0, E(q_1) = aΦ_{2h}(h) = 0; Lebesgue measure via ∫_0^1Φ_1 = 0).
- Theorem C: checked all four reductions Φ(−2+δ) = Φ(1+δ), Φ(2δ−1) = Φ(2+2δ), Φ(2−δ) = −Φ(1+δ),
  Φ(1−2δ) = −Φ(2+2δ), and E(q_0) = 0, E(q_1) = aA_1 + bA_2 = −E(q_2). Remark 4.1(a), (b): checked (limits δ → 1/2,
  δ → −1/4 included).
- Lemma 4.2: checked (Abel summation, Γ-integral, Fubini for ε > 0, denominator ≥ sin²θ, dominated convergence).
- **Proposition 4.3 (flagged item 2): fully verified.** The window Σ_{l=−nN}^{nN+N−1} differs from {|l−j| ≤ nN} by
  N−1 indices, all with |j−l| > nN (the paper's bound 2N+2|j| is loose but valid); the discrete Fourier expansion
  w_{j−m} − w_{j+m} = −2i Σ_r ŵ_r ω^{rj} sin(2πrm/N) is correct; partial sums along nN converge to S(2πr/N) because
  the series S converges (Lemma 4.2); S(2πr/N) ≠ 0 for 2r ≠ N by Lemma 4.2 and S(2π−θ) = −S(θ), and S(π) = 0. The
  converse direction (w_{l+2} = w_l ⇒ only r ∈ {0, N/2} occur) is also correct. So the exact characterization is
  proved in the paper; no weakening is needed.
- Theorem D: checked. (i) disjoint windows (i−1/4, i+1/4); (ii) arguments r−σ+x_r−x_σ stay in a compact subset of
  ℝ∖Nℤ; J circulant symmetric with λ_0 = 0, λ_j < 0 (term u = 1); ker(ΠJ) ∩ {ξ_0 = 0} = {0}; IFT; (iii) gaps sum to N;
  dimension count 3 (N even, including N = 2) or 2 (N odd, including N = 1); (iv) projection argument for N ≥ 3 and
  uniqueness for N = 2. One cosmetic point: to get U_0 ⊂ U one should shrink V_0' (or choose it small in the IFT)
  before shrinking V_0; the text says only "Shrinking V_0". Not a required fix.
- Corollary E: checked (Lindelöf cover, H^{N+1} of Lipschitz images of subsets of ℝ^{M_j}, M_j ≤ N, is 0; the
  projection (x,y) ↦ (x_0,y) is 1-Lipschitz). The paragraph after Corollary E overstates for countable lists (see
  fix F3 below).
- **Remark 4.4(a): inaccurate (fix F2 below).**
- Remark 4.4(b): explicitly "not claimed"; the identity Σ_r c_r E(q_r) = 0 and the convexity of −|t|^{1−β}/(1−β) on
  (0,∞) are correct. Acceptable as stated.

### §5 (Lemma 5.1, Theorem F)
- Lemma 5.1: checked ((a) the four-piece splitting; (b) e_n, c_n → ∫g dν/ν(ℝ), Q_ν(e_n) → 0, and the extension to
  bounded Lipschitz g by g e_n with Lip(g e_n) ≤ Lip(g) + ‖g‖_∞).
- Theorem F: checked. Nonpositivity of k(t−τ)[φ_R(τ) − φ_R(t)], countably many R, ν×ν concentrated on the diagonal,
  hence a single atom. No moment, energy or (H1) hypothesis is used: the stronger form is proved. The slab statement
  is correct (a product measure supported in {|x_d| ≤ T} has ν supported in [−T,T]).

### §6 (Proposition G)
- (i): both Beta-function evaluations checked (τ = tu and τ = t/u), strict monotonicity of a ↦ B(a,1−β).
- (ii): W^{(J)} = C'_J on (0,R−1); W_ε^{(J)} = C'_J − E_ε (the excised set lies in J since ε < 1 and t < R−1);
  scaling E_ε(εx) = ε^{1−β+λ}e(x) and 2 − β + 2λ = 0; the bounds 0 < e ≤ 2/β on (0,1), ≤ B(1−β, β/2) on [1,2],
  ≤ 2|λ|2^{1−λ}x^{λ−1} on [2,∞); the antisymmetric part over {x,y > δ} is absolutely convergent (x^λy^λ ≲ x^{2λ},
  2λ < −1) and vanishes; the δ-rescaling (power 2 − β + 2λ = 0); Y = Xu with 1 − β + 2λ = −1; ∫_1^{1/u} dX/X = log(1/u);
  −∂_aB = B[ψ(a+b) − ψ(a)] and ψ(1−z) − ψ(z) = π cot πz. Θ = π cot(πβ/2) B(β/2, 1−β) is correct.
- (iii): checked. Remark 6.1(a): ∫_1^∞(u−1)^{−β}u^λ du = B(β/2, 1−β) by u = 1/v, so the total is 2B(β/2,1−β): correct.

### §7 (Proposition H)
- Admissibility a.e., F̂(m) = Φ̂_1(m)ν̂_0(m) (Fubini), Φ̂_1(m) via L¹ convergence (Lemma 3.6(iv)) and
  ∫_0^∞ y^{−β} sin(ωy) dy = Γ(1−β) cos(πβ/2) ω^{β−1}; uniqueness of Fourier–Stieltjes coefficients: checked.
- Remark 7.1(a), (b): checked (W_{ν_{1/P}}(t) = P^β W_ν(Pt) + const; the change of cutoff gives a finite constant).

### §8 (Lemma 8.1, Lemma 8.2, Remark 8.3, Lemma 8.4, §8.2) — flagged item 1, all verified completely
- Lemma 8.1: checked. dist ≥ η gives admissibility; |t−τ| ≥ |τ| − |t| ≥ |τ|/2 for |τ| ≥ 2max(|a'|,|b'|) gives the
  ν-integrable majorant β·min(η^{−1−β}, (|τ|/2)^{−1−β}) (restricted growth); k'(z) = −β|z|^{−1−β} for z ≠ 0 gives the
  formula, and W_ν' < 0 since ν ≠ 0.
- Paragraph after Lemma 8.1 (writer's addition): checked. The monotone limits exist in the stated ranges and
  W_ν(a+) > W_ν(b−) strictly. If a is an atom of mass c, the field of ν − cδ_a is still decreasing on (a,b) (its
  support does not meet (a,b)), hence bounded below near a+, while c·k(t−a) → +∞; similarly at b. The last sentence is
  correctly conditional: if W_ν tended to c at every non-atomic end of a bounded gap, two non-atomic ends would give
  W_ν(a+) = W_ν(b−) = c, a contradiction.
- Lemma 8.2: checked line by line. Fubini step F(x) − F(0) = ∫_0^x G (ρ' ∈ L¹ with singularities only at ±1, so
  ∫|k(y−v)||ρ'(v)| dv is bounded for y in compact subsets of (−1,1)); dominated convergence for the principal value;
  integration by parts with ρ(v) − ρ(y) (boundary terms → 0 at ±A, O(ε^{1−β}) at y ± ε); ∂_v k(y−v) = β|y−v|^{−1−β}.
  Checked against the arXiv v2 text of [Dy]: Theorem 1, (4)–(5), with Δ^{α/2}u = A_{d,−α} p.v.∫(u(y)−u(x))|x−y|^{−d−α}dy
  and Φ = A_{d,−α}B(−α/2,p+1)π^{d/2}Γ(d/2)^{−1} ₂F₁((α+d)/2, −p+α/2; d/2; |x|²). With d = 1, α = β, p = β/2 the ₂F₁ is 1,
  π^{1/2}/Γ(1/2) = 1 and Γ(−β/2)Γ(1+β/2) = π/sin(−πβ/2). Hence G ≡ βπ/sin(πβ/2) = C_β, and F(0) = 0 by parity. Independent
  check: max|F(x) − C_β x| = 1.6·10^{−24} (β = 0.3).
- Getoor sentence: [Ge, Theorem 5.2, (5.5)] gives E_x(T) = K(α,N)(1−|x|²)^{α/2} for the exit time from the unit ball,
  checked in the OCR text of the journal article; the case N = 1 is as stated.
- Remark 8.3: checked. ρ_j = (1−v²)_+^{β/2}v^{2j} is absolutely continuous with integrable derivative, so the same
  integration by parts gives F_j' = (nonzero constant) × (fractional Laplacian of ρ_j in Dyda's normalization). The
  discussion after [Dy, Theorem 1] (arXiv v2) states that for d = 1 and a polynomial P of degree n, the fractional Laplacian
  of P(x)(1−x²)_+^{α/2} is a polynomial of degree n on (−1,1). Hence F_j' has degree exactly 2j, and F_j, which is odd, is
  an odd polynomial of degree 2j + 1. Independent check (β = 0.3, 0.8; j = 1, 2): odd polynomial fits with residuals
  1.3·10^{−25} (β = 0.3) and nonzero leading coefficients 1.034533, 0.734001 (β = 0.3), equal to the paper's script
  values. The real-analyticity of the other contributions on (−l,l) holds because the atoms and the other slabs are at
  positive distance.
- Lemma 8.4: checked line by line. (H1) holds (bounded density on the slabs; atoms at distance ≥ 1/2 − l from the slabs;
  atom–atom interaction a finite sum per period); every point is admissible; F_ν is 1-periodic and vanishes a.e. on the
  slabs, i.e. ν_ac-a.e. The reflection σ ↦ 1 − σ maps ρ1_{[0,l)}dt onto ρ(·−1)1_{(1−l,1]}dt (ρ even), and fixes δ_{1/2};
  Φ_1(σ − 1/2) = −Φ_1(1/2 − σ). So F_ν(1/2) = −F_ν(1/2) = 0 (the self-term is Φ_1(0) = 0). Lemma 3.6(v) gives
  W_ν − F_ν constant, and Lemma 3.4 concludes.
- §8.2: the conditional conclusion after the numerical evidence is correct. A solution ρ_l is automatically nonzero:
  with ρ_l = 0 the field on (−l,l) is Φ_1(t − 1/2), which vanishes there only at t = 0. So the measure has nonzero
  absolutely continuous and singular parts. The small-l heuristic is labelled as heuristic. Its scaling is correct (the
  free field of A(1−t²/l²)^{β/2} on (−l,l) is A·C_β·l^{−β}·t by Lemma 8.2). With only the atoms' field,
  E'(0) = −2β(2^{1+β}−1)ζ(1+β), it predicts a slab mass ≈ 0.062 for β = 0.3, l = 0.05, against the computed 0.0650.

### §8.3 and the numerics
- All nine scripts of `code/` were re-run from a copy in /tmp. All nine outputs are byte-identical to the stored outputs.
- Every number quoted in §8.2 and in §8.3(a)–(h) was compared with the stored outputs and matches. Examples: 35 sample
  points; 4.85·10^{−11} ≤ 5·10^{−11}; 6.4·10^{−12}; controls 0.0131–0.1266; Jacobian 7.19·10^{−8}; |G| ≤ 3.7·10^{−13};
  gaps 1.031067, 1.007622, 0.961312; −2.9422, −4.1807; spread 6.6·10^{−13}, residual 3.2·10^{−12}, gaps 0.199929–1.860777;
  Θ = 16.474873, 6.980081; 1.1·10^{−24} at β = 0.99; 1.2·10^{−30}; slab residuals ≤ 2.24·10^{−15}, 2.23·10^{−11}–1.42·10^{−10},
  3.04·10^{−7}–1.77·10^{−6}; all nine slab masses; 6.33·10^{−11} against 0.9069.

## 2. Independent computations (`code_audit1/`, mpmath, 30 digits; written without reusing `code/`)
- `indep_checks.py`: c_{d,s} by direct integration over ℝ^{d−1} for (d,s) = (2,1.3), (3,2.5), (4,3.2), (5,4.9) (agreement to
  30 digits); the ratios a/b of Remark 4.1(c) (4.5525063675, 0.47484881146, 29.910588981; the paper prints 0.4748488115 and
  29.9105889815); Θ = 16.4748735 (β = 0.5) and 6.98008052 (β = 0.8), closed form against the logarithmic integral and
  against ∫e(x)x^λ dx (agreement 7.5·10^{−7} or better, quadrature-limited); the sign change of the field at γ = λ ± 0.05;
  Remark 6.1(a) (agreement 10^{−4} at β = 0.3 and 3.5·10^{−10} at β = 0.7, quadrature-limited); Φ̂_1(m) by integration
  over a period (agreement 8.4·10^{−18} or better). The direct-series comparisons in items 2 and 3 and the quadrature in
  item 4 at β = 0.05 of this first script are inaccurate for slowly decaying terms (differences up to 0.13). They are
  superseded by the second script.
- `indep_checks2.py`: Theorem C by direct sums (central block plus Euler–Maclaurin tails): field differences 6.5·10^{−17}
  (β = 0.4, δ = 0.3), 2.3·10^{−29} (β = 0.7, δ = −0.2), 1.1·10^{−8} (β = 0.2, δ = 0.45; slow decay). The controls (a ↦ 1.3a)
  are 0.065, 0.024 and 0.018. Lemma 4.2 at β = 0.05 via u = v^{1/β}: 3.9·10^{−31}. Lemma 8.2 and Remark 8.3 as above. Theorem D:
  the eigenvalues of J are [0, −2.69037, −2.69037] (N = 3) and [0, −2.53905, −2.8021, −2.53905] (N = 4) at β = 0.3. Newton
  for N = 3, w = (1, 1.1, 0.95) gives the gaps 1.031067, 1.007622, 0.9613117, and the common value of E at the atoms is
  0 to 3.5·10^{−31}, as Remark 4.4(b) says.

## 3. Results stated as proved (check 2)
Every result stated as proved has a complete proof in the paper. I checked each of them line by line (§1). The items
outside the blind reconstruction (Lemmas 8.1, 8.2, 8.4, Remark 8.3) and the writer's additions listed in STATUS item 3
are proved correctly. This covers the convention k(0) = 0 with Lemma 3.6, Corollary 3.7 and Remark 3.8, Remark 2.9(b),
(c), Remark 4.1, the Hausdorff-measure proof of Corollary E, Lemma 5.1, Remark 6.1(a), Remark 7.1(b) and the paragraph
after Lemma 8.1; the formulations of Problems 1–5 are accurate. The one exception is the justification in Remark 4.4(a)
(fix F2).

- Proposition 4.3 / Theorem D(iii): the exact characterization w_{j+2} = w_j is proved in full; no weakening is needed.
- Theorem F holds without any moment, energy or (H1) assumption, as stated.
- Remark 4.4(b) is explicitly "not claimed", is used nowhere, and its two assertions are correct: the common value is
  0, and the pair potential is convex.
- Problem 4 and §8.2 are presented as numerical evidence only. The small-l asymptotics is labelled heuristic.

## 4. JNRT quote and framing (check 3)
- The quote in §1.1 agrees verbatim with `data/src/P111/main.tex` l. 514 (and the arXiv v2 PDF text), apart from TeX
  macros. The location is correct: §5, "The general scheme: Finding a large Lipschitz oscillation coefficient", p. 16 of
  arXiv:1602.02821v2.
- The other JNRT locations are correct: §2 p. 6, §3.2 p. 9, (3.1), §3.5 p. 13, and Theorem 4.1 on p. 14. The
  paraphrase of Theorem 4.1 is accurate: a finite measure with bounded s-densities, the testing condition for mean-zero
  f ∈ Lip_0, and the bound Σ_Q D_μ(Q)²μ(Q) ≤ Cμ(ℝ^d).
- JNRT conjecture nothing about reflectionless measures. Their source defines a Conjecture environment but never uses
  it, and the only "conjectured" in the text concerns the Mateu–Prat–Verdera characterization. The paper says this
  explicitly: "nothing in this paper disproves a conjecture of [JNRT]".
- "We do not give a full description", the scope paragraph and §8 keep the full description open, also for product
  measures.
- No overclaiming vocabulary occurs ("disprove" occurs only in the negated sentence above). The hostile audit's four
  framing conditions (§10 there) are met.
- [JN2, Proposition 3.3] is correctly numbered (JN2 PDF p. 10, TeX label `onlytrivmeas`). JN2's "nice" means only
  μ(B(x,r)) ≤ Λr^s (JN2 TeX l. 236), which is the basis of fix F1.

## 5. Credits (check 4)
- Proposition B as folklore: correct, with [Ma, p. 283] and [SM, Theorem A]. [Ma, p. 283] agrees with the verbatim
  excerpt in `targets/phi-symmetric-measures/NOTE.md` (K9: the planar two-weight line lattices among the "obvious
  examples", and no other continuous symmetric measures in ℝ²); the book itself was not accessed. [SM, Theorem A] with
  φ = 1_{[0,1)} matches `paper/phi-symmetric-measures/main.tex` (Theorem A, and Mattila symmetric = 1_{[0,1)}-symmetric).
- The JN2 mechanism for Theorem F is credited correctly. Proposition 10.2 is the virial argument with coordinate
  functions; Lemma 10.1 (p. 25) removes the mean-zero restriction; Remark 10.3 is the arcsine example. The paper states
  correctly what is new (no energy hypothesis; infinite mass of product measures).
- Getoor 1961, Theorem 5.2 and (5.5); Dyda 2012, Theorem 1, (4), (5) and the discussion after it, with arXiv v2 numbering
  declared in the bibliography. Both are credited correctly.
- "New as far as we can tell, but routine/elementary" for Theorems A, C, D and Proposition H is consistent with the
  hostile audit's §9 and §11.
- [RG] is described as "the companion paper on nice reflectionless measures" starting from the virial mechanism. This
  is accurate for the current `paper/reflectionless-growth/main.tex`, whose keywords include "virial identity".

## 6. Bibliography (check 5)
- All seven DOIs resolve (Crossref, checked during this audit). Titles, authors, journals, volumes, issues, pages and
  years match: Dyda FCAA 15(4) 536–555 (2012); Getoor TAMS 101(1) 75–90 (1961); JN1 J. Anal. Math. 135(2) 599–638 (2018);
  JN2 JEMS 21(2) 549–583 (online 2018, volume 2019); JNRT Mem. AMS 266, no. 1293 (2020); Krantz–Parks 2nd ed. (2002);
  Mattila (1995).
- arXiv:1103.3387v2, 1409.8556v1, 1507.08329v1 and 1602.02821v2 exist, and the local PDFs carry the stamps
  1602.02821v2 and 1507.08329v1. For Dyda and JN1 the paper uses the journal titles, which is appropriate.
- [RG] has the current title of `paper/reflectionless-growth/main.tex` ("Power growth of reflectionless measures for
  Riesz transforms"). [SM] has the title of `paper/phi-symmetric-measures/main.tex`.
- [KP] is cited without a theorem number for the real-analytic implicit function theorem. This is acceptable.

## 7. Author line and acknowledgment (check 6)
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no affiliation or e-mail. PDF metadata: Author "Curated by
  Paata Ivanisvili", Title = paper title, Creator and Producer empty, in both the committed and the rebuilt PDF.
- The acknowledgments section consists of exactly the prescribed sentence (main.tex l. 803). It occurs once in main.tex
  and once in the PDF text. There is no other mention of companies, products or software agents in main.tex or in the
  PDF text.

## 8. Build and checksums (check 7)
- `main.tex` was copied alone to /tmp and built with four pdflatex passes. The log has no warnings, no undefined
  references, and no over- or underfull boxes. The output has 20 pages.
- The rebuilt PDF has the same size (483032 bytes) as the committed `main.pdf`. It is byte-identical after masking
  /CreationDate, /ModDate and /ID. pdftotext output is identical.
- The md5 sums of the committed files equal those in STATUS.md (690cad7f…, dfa7fc12…).

## 9. Required fixes (all wording; none affects a proof)

**F1 — §1.2 (main.tex l. 78, end of the paragraph defining reflectionless measures).** JN2's "nice" is only the growth bound
(JN2 TeX l. 236), and m_d(B(x,r)) = ω_d r^d violates μ(B(x,r)) ≤ Λr^s for large r (s < d), not small r.
Replace
"(which requires, among other things, $\mu(B(x,r))\le\Lambda r^s$ for all balls); the three examples above all violate this bound for small $r$."
by
"(that is, $\mu(B(x,r))\le\Lambda r^s$ for all balls $B(x,r)$ and some $\Lambda>0$); the three examples above all violate this bound, $m_d$ for large $r$ and the two examples made of hyperplanes for small $r$."

**F2 — Remark 4.4(a) (main.tex l. 573).** The criterion "w_1 ≠ w_2" does not exclude Theorem C up to translation.
Translating a Theorem C measure by 1 gives the point x = (−δ, 0, δ), w = (1, a/b, 1) of Z ∩ U_0, which has w_1 ≠ w_2
(for a ≠ b). The conclusion of the remark is true, but for configurations whose three weights are pairwise distinct.
Replace the whole paragraph (a) by
"(a) For $N=3$ and small $\delta$, the measures of Theorem~\ref{thm:C}, normalized by $b=1$, are the points of $Z$ with $x=(0,\delta,-\delta)$ and $w=(a/b,1,1)$. By Theorem~\ref{thm:D}(ii), $Z\cap U_0$ is the graph of a function of $(x_0,y)\in V_0$, so near the lattice there are also reflectionless configurations whose three weights $w_0,w_1,w_2$ are pairwise distinct. Translations and scalings preserve the property that two of the three weights in a period are equal, so these configurations are not of the form in Theorem~\ref{thm:C} even after translations and scalings; \S\ref{subsec:numerics}(b) contains a numerical example ($w=(1,1.1,0.95)$)."

**F3 — paragraph after Corollary E (main.tex l. 186, last sentence).** Corollary E covers countable lists only when the
numbers of parameters are bounded by a common N. "each with a bounded number of parameters" can be read as allowing
unbounded dimensions along a countable list, and that statement is not proved.
Replace
"Since $N$ is arbitrary, no finite or countable list of such families, each with a bounded number of parameters, contains all reflectionless product measures."
by
"Since $N$ is arbitrary, no finite list of such families, and no countable list of such families with a common bound on the number of parameters, contains all reflectionless product measures."

## 10. Optional remarks (not required)
- Proof of Theorem D(ii) (l. 561): "Shrinking $V_0$, we may assume that $U_0=\dots\subset U$" also needs V_0' inside
  (−1/4,1/4)^{N−1}. Suggested wording: "Shrinking $V_0'$ and then $V_0$ (so that $X(V_0)\subset V_0'$ still holds), we may
  assume …".
- §1.3 (l. 157): "For $a,b>0$ and $\delta\in(-1,\frac12)$ the ratio $a/b$ … is the only one that makes the configuration
  reflectionless, and it is positive exactly for …" is awkward, because a/b > 0 is assumed. Suggested wording: "For
  $\delta\in(-1,\frac12)$, the configuration of Theorem~\ref{thm:C} with weights $a,b>0$ is reflectionless only if
  $a/b=-A_2(\delta)/A_1(\delta)$, and this number is positive exactly for $\delta\in(-\frac14,\frac12)$
  (Remark~\ref{rem:C})."
- §8.2, last paragraph: one could add that any such ρ_l is automatically nonzero (see §1 above), which is what makes the
  measure mixed.
- Proposition 4.3 proof: the bound 2N + 2|j| on the window mismatch is loose but valid.

## 11. Verdict
**PASS WITH FIXES.** The mathematics is correct and complete. Every result stated as proved, including the flagged
Lemmas 8.1, 8.2, 8.4, Remark 8.3 and the exact characterization in Proposition 4.3, is proved in the paper and was
verified line by line. The framing, credits, bibliography, author line, acknowledgment and build are in order.

Required are the three wording fixes F1 (§1.2, the "nice" sentence), F2 (Remark 4.4(a), pairwise distinct weights)
and F3 (paragraph after Corollary E, a common bound for countable lists), with the exact replacement texts in §9.

## Re-review of revision 1

Reviewed: revision 1, `main.tex` md5 e35809192222fc94b2c5cf9d10759adf, `main.pdf` md5 3df94d5b95085339465a25632bf15b59,
20 pp. It was compared with the audited draft (commit ce28f89, `main.tex` md5 690cad7f…). I read `REVISIONS.md`;
`AUDIT_paper_2.md` was not read. Sections 1–11 above are unchanged. Before this appendix the file had md5
45b7ba058df2feec6d800272d92205f6, the value cited in STATUS.md and REVISIONS.md.

- Diff: `git diff ce28f89 -- paper/reflectionless-products/main.tex` changes exactly three lines: l. 78 (§1.2), l. 186
  (paragraph after Corollary E) and l. 573 (Remark 4.4(a)). The file has 836 lines before and after.
- Fixes: I applied the three replacement texts of §9 (F1, F2, F3) verbatim to the ce28f89 file. Each old text occurs
  exactly once there, and the result is the revised `main.tex` byte for byte. So F1–F3 are applied exactly, and nothing
  else in `main.tex` changed: statements, proofs, constants, numbering, bibliography, author line and acknowledgment line
  are untouched. The committed PDF text shows the three new passages and none of the replaced ones.
- Other files: `code/` is unchanged since ce28f89. The other changed or added files are `main.pdf`, `STATUS.md`,
  `REVISIONS.md`, the two audit records and their scratch directories.
- Build: `main.tex` was copied alone to a fresh /tmp directory and built with four pdflatex passes, each with exit code 0.
  The final log has no warnings, no undefined references or citations, and no over- or underfull boxes; the output has
  20 pages. PDF metadata: Title = paper title, Author "Curated by Paata Ivanisvili", Creator and Producer empty. The
  rebuilt PDF has the same size as the committed `main.pdf` (483879 bytes). It is byte-identical after masking
  /CreationDate, /ModDate and /ID, and the pdftotext output is identical.
- Checksums: the md5 values of `main.tex` and `main.pdf` equal those in STATUS.md (l. 41) and REVISIONS.md.
- REVISIONS.md describes the changes accurately. The optional remarks of §10 were not applied, which is appropriate for a
  revision restricted to required fixes; none of them is needed for correctness.

**Verdict: PASS.**
