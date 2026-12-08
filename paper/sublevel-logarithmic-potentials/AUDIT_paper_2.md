# Paper audit 2 — paper/sublevel-logarithmic-potentials

- Paper: `main.tex` / `main.pdf`, "Sublevel sets of logarithmic potentials on an interval: the sharp order", revision 0,
  commit 44485466.
- md5 checked at the start of the audit: `main.tex` 1707fb6e4fdab926eda747181ad0659b, `main.pdf`
  bfc007c37f75bb65c8455f4c14786ade (both agree with `STATUS.md`).
- Independent of paper audit 1 (not read): neither `AUDIT_paper_1.md` nor `code_audit1/` was opened.
- Status: **COMPLETE**
- Verdict: **PASS WITH FIXES** (2 required fixes, both wording: R1 label Remark 6.2 as a sketch; R2 qualify one clause of the
  abstract). No mathematical error found; Lemma 2.4 and the constant of Theorem 1.1(b) confirmed independently.

## A. Build, metadata, author line, acknowledgment

- Fresh build: `main.tex` copied alone to an empty directory under /tmp; four passes of `pdflatex -interaction=nonstopmode
  -halt-on-error` (nice 10, timeout 600), all with exit code 0.
- Log of the fourth pass: no `Warning`, no `Overfull`/`Underfull` box, no undefined reference or citation, no "Rerun"
  request (`rerunfilecheck`: "File `main.out' has not changed").
- The rebuilt PDF has the same size as the committed one (396405 bytes) and 12 pages. A byte comparison finds 68 differing
  bytes in exactly two places: the `/CreationDate` and `/ModDate` strings of the Info dictionary and the `/ID` array of the
  trailer. The PDF is therefore identical up to dates and /ID.
- Metadata (`pdfinfo`, both files): Title "Sublevel sets of logarithmic potentials on an interval: the sharp order",
  Author "Curated by Paata Ivanisvili", Creator and Producer empty, Subject and Keywords empty, letter paper, PDF 1.5.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 30), no affiliation, address or e-mail; the PDF
  title page prints "Curated by Paata Ivanisvili". The [MO] entry of the bibliography uses the same curator line.
- Acknowledgment: the unnumbered subsection "Acknowledgments" (l. 503–504) consists of the single required sentence and
  stands immediately before `\begin{thebibliography}`. It is the only place where software tools are named (see E).
- Scripts in `code/`: copied to /tmp and rerun (Python 3.12, mpmath 1.3.0, numpy 2.5; nice 10, one thread each,
  about 20 s in total). All three outputs (`check_preliminaries`, `check_lower_bound`, `check_examples`) are **byte-identical**
  to the committed `*_output.txt` files. Their content agrees with the summary in `STATUS.md` (e.g. min B/r = 2.8474,
  min(δ + 3 − mL_m) = 2.0407, Lemma 2.4 margins −1.2e−30 / 0.0082 / 0.12, Lemma 3.2 margin 6.97e−7).

Section A: **pass**.

## B. Literature, quotation, credit

### B.1 The quotation and the pages cited from [BNS]
Both versions of [BNS] were downloaded to /tmp only: the journal PDF (open access on the journal site; 15 pages,
printed pp. 44–58) and the arXiv source of math/0301217 (`bern8.tex`).
- §1.1 quotation: compared word by word with the journal text of §6.2 "Potential theory approach", which is entirely on
  **p. 57**. It is verbatim: "A minute's reflection suggests …", the second paragraph ("Let u be a subharmonic function …
  such that u|_E ≤ −δ."), the Problem (italic in the journal; `\emph` in the paper), and "An 'ideal' lower bound … by means
  of potential theory." The journal uses single quotes around ideal and asymptotic, as the paper does. The arXiv source
  (l. 732–753) reads "A minute reflection" and uses double quotes; the sentence after the quotation records the first
  variant correctly. The disc question ("One can also ask a similar question replacing the unit interval by the unit disk.")
  is at the top of **p. 58**, as cited in §1.4 Scope and Question 4.
- p. 46 (§2): polynomial spreading lemma with δ ≥ δ_0 > 0, 0 < c_0 ≤ c < 1, 0 < ε < (1−c)/(2−c), |E| < κ(δ_0, ε, c_0),
  ‖P‖_E ≤ e^{−δn} ⇒ ‖P‖_I ≤ e^{−cδn} for |I| ≤ |E|^{1/(2−c)+ε}; for intervals E "(2.2) can be significantly improved to
  |I| ≤ |E|^{c+ε}". This is what §1.4 says.
- p. 47: "ideal statement" ‖P‖_I ≤ ‖P‖_E^c‖P‖_{[−1,1]}^{1−c} for intervals E ⊂ I ⊂ [−1,1] with |I| ≤ |E|^c2^{1−c}, "This is too
  good to be true." Correctly reported in §1.4 and Remark 6.3.
- p. 50 (§3): comparison lemma, |𝓔_P(tδ)| ≥ |𝓔_P(δ)|^{t+γ} for δ ≥ δ_0, 0 < t_0 ≤ t < 1, 0 < γ < 1 − t when |𝓔_P(δ)| is
  (δ_0, γ, t_0)-sufficiently small, with 𝓔_P(δ) as in Remark 6.3. Correctly reported.
- The bibliography entry says that page numbers refer to the journal version; all cited pages (46, 47, 50, 57, 58) are
  printed pages of the journal version.

### B.2 Classical ingredients and their citations
- **Ransford's book [Ra].** The book is not openly accessible here, so the five numbers could not be checked against the
  book itself. Each was checked against independent secondary citations (papers that quote the statement next to the
  number): Theorem 2.3.1 = maximum principle for subharmonic functions on a domain, limsup ≤ 0 at every boundary point
  (three sources); Theorem 3.1.2 = p_μ subharmonic on ℂ, harmonic off supp μ, p_μ = μ(ℂ)log|z| + O(1/|z|) (three sources);
  Theorem 3.3.4 = Frostman's theorem, p_ν ≥ I(ν) = log cap on ℂ for the equilibrium measure, in the same sign convention
  as the paper's U^μ (four sources); Corollary 5.2.4 = cap[a,b] = (b−a)/4 and Theorem 5.3.2(c) = cap K ≥ |K|/4 for compact
  K ⊂ ℝ (one source quoting both, a second source confirming that Theorem 5.3.2(a), p. 138, is the continuum bound
  cap ≥ diam/4, which fits the labelling (c) for the real-line part). All five numbers are consistent with these sources.
  Only 2.3.1 and 3.1.2 are used in proofs ((P2), (P1)); the other three appear only in the sentence after Lemma 2.3 and in
  Remark 2.5. The paper's use of 2.3.1 is correct: (P2) applies it to each component of a bounded open set.
- **Bernstein–Walsh inequality (Lemma 2.2).** Classical; the paper proves it (see C.1) rather than citing it, so no
  citation issue arises.
- **Green function of a slit domain.** Lemma 2.1 gives the Green function of ℂ̂ ∖ [0,1] with pole at ∞ in closed form and
  proves its properties; the Green-function identity for ℂ̂ ∖ [m²,1] in Remark 4.12 is stated as checkable and not used
  (I verified it, C.4).
- **Cartan-type lemma (Remark 6.1 only).** The estimate |{y ∈ ℝ : U^ν(y) < M log(H/e)}| ≤ 4H is a weak form of Cartan's
  lemma (the set is covered by discs with radii summing to ≤ 2e·H/e), and also follows from cap ≥ |·|/4. It is used only in
  the sketch.
- **Remez-type inequalities.** [ELS, Theorem 2.1] was read in a copy posted on an author's page (rendered page images,
  journal pp. 366–367): for μ a probability measure with compact support, c ∈ ℝ and E_{μ,c} = {x ∈ [−1,1] : P_{μ,c}(x) ≤ 0},
  m_1(E_{μ,c}) ≥ 2 − s implies max_{[−1,1]} exp(P_{μ,c}) ≤ (√2+√s)/(√2−√s), with the extremal cases identified. The paper's
  description ("the sharp upper bound for max_{[−1,1]}(U^μ+C) … when U^μ+C ≤ 0 on a subset of measure at least 2−s") is
  accurate (it is the logarithm of that bound). [Br] matches its arXiv abstract ("estimating their supremum over a ball by
  their supremum over a measurable subset of the ball"); [An1], [An2] are cited by title/subject only, which is adequate.
- **Incomplete polynomials (Remark 4.12).** [MS] was read in a copy posted on an author's page. Example 1 ("Incomplete
  Polynomials of Lorentz", w(x) = x^{θ/(1−θ)}, Σ = [0,1]) starts at the foot of p. 75; (3.4) on p. 76 gives
  μ_w(x)dx = (1/((1−θ)πx))·√((x−θ²)/(1−x))dx, supp = [θ²,1]. With θ = m this is exactly the density of ν_m/(1−m) in
  Remark 4.12 and Lemma 4.2(a). On p. 72, MS say that for this weight "as shown in [5] and [14], the set 𝒮 is the subinterval
  [θ², 1]"; their [5] is Kemperman–Lorentz 1979 (= [KL]) and [14] is Saff–Varga, TAMS 249 (1979) (= [SV]). So
  "(see [MS, p. 72])" is accurate; (3.2)–(3.3) on p. 76 repeat the attribution. [Lo], [KL], [SV] were not read; their
  bibliographic data agree with MS's reference list and with the DOI records.

### B.3 Bibliography
`code_audit2/doi_check.py` queries the DOI metadata record of each of the ten DOIs (output
`code_audit2/doi_check_output.txt`, bibliographic fields only). Every DOI resolves to the cited work, and authors, title, journal or book, volume, issue,
first page (and last page where recorded) and year agree with the entry: [An1] 45(1) 35–46, 2001; [BNS] 95(1) first page 44,
2004; [Br] 149(2) first page 511, 1999; [ELS] 25(2) 365–383, 1994; [KL] 82(1) 13–26, 1979; [Lo] book chapter pp. 289–302,
1977; [MS] 1(1) 71–91, 1985; [Ra] monograph 1995; [ST] Grundlehren volume, 1997; [SV] 249(1) 163–186, 1979. The arXiv
identifiers math/0301217 (BNS; journal ref. Math. Scand. 95 (2004), 44–58), math/9903199 (Brudnyi; Ann. of Math. (2) 149
(1999), no. 2, 511–533) and math/0601680 (Andrievskii; Surveys in Approximation Theory 2 (2006), 1–52) were checked
against the arXiv API. The journal PDF of [BNS] ends on p. 58, confirming the page range 44–58. [An2] has no DOI (correctly
none is given). [MO] is the FINAL companion `paper/mini-observations/`; its title matches.

### B.4 The companion paper [MO]
`paper/mini-observations/main.tex` (FINAL) was compiled in /tmp to read its numbering (theorem counter within sections):
§2 contains the harmonic-summand example (Conventions), Proposition 2.1 (½log(4x(1−x))), Theorem 2.2 (no κ(c)|E|^c; bound
(2.1) for δ > (log 2)/c), Corollary 2.3 (loss at least of order (log(1/|E|))^{1−c}), Remark 2.4 (mechanism: interval
[0, x_0] with x_0 ∈ [2m/e, 2m]) and Remark 2.5 (polynomials, |𝓔_Q(tδ)| ≤ e(4/n)^{1−t}|𝓔_Q(δ)|^t, |𝓔_Q(δ)| ≤ 2e^{1−nδ}). Every
statement the paper attributes to [MO] (§1.2, §1.3 after Cor. 1.3, Remark 4.13, Remark 6.3) is what [MO] says. In
particular "For p = 0 and δ > (log 2)/c, Corollary 1.3 is contained in [MO, Theorem 2.2]" is correct: there
|F_{cδ}| ≤ e(2m)^{1−c}|E|^c with |E| ≤ e^{1−(δ+A)/m} → 0 as m → 0. [MO] left |E|^{c+ε} open and did not investigate the
log-corrected form (its "Scope and novelty"), as §1.2 says.

### B.5 Own literature search and credit
- Searches for later work on the BNS potential-theory Problem (phrases from §6.2, "spreading lemma" for potentials, two-level
  Remez comparisons for potentials) found nothing beyond [BNS] itself and the companion [MO]. An open citation index lists
  four works citing [BNS] (a discrete Remez inequality, L^p-Carleman classes, identity principles for Bernstein
  quasianalytic functions, zero sets of multivariate polynomials); none treats the Problem.
- Credit is fair: the Problem and the expectation |E|^{c+ε} (with the comparison-lemma route) are credited to BNS; the
  measures of Theorem 1.1(b) are credited to Mhaskar–Saff, Lorentz, Kemperman–Lorentz, Saff–Varga (checked above); the
  method of Theorem 1.1(a) is called classical, and Theorem 1.4(a) elementary. The novelty claim ("as far as we can tell")
  is consistent with my search.

Section B: **pass** (Ransford numbers consistent with secondary sources only; book not accessed).

## C. Independent re-derivation of the core

I worked through every proof from the statements, before comparing with the upstream files. Notation as in the paper:
u = U^μ + C admissible (μ ≥ 0 compactly supported, μ(ℂ) ≤ 1, u ≤ 0 at every point of [0,1]), F_t(u) = {x ∈ [0,1] : u(x) ≤ −t},
φ(t) = t^c(log(1/t))^{−2(1−c)} on (0, e^{−2}].

### C.1 Preliminaries (Lemmas 2.1–2.3)
- **Lemma 2.1.** For w = J(v) = (v+v^{−1})/2, |v| = r > 1: w ∓ 1 = (v ∓ 1)²/(2v), so |w−1| + |w+1| = (|v−1|² + |v+1|²)/(2r) = r + 1/r and
  g = log|J^{−1}(w)|, harmonic off [0,1]. |w| ≤ (r + 1/r)/2 ≤ r gives g ≥ log|2z−1|. With p ∈ [0,1] nearest to z, d = |z−p|:
  |w−1| + |w+1| ≤ 2 + 4d, g ≤ arccosh(1+2d) ≤ 2√d because cosh x ≥ 1 + x²/2. Correct (sharp at the endpoints, z = 1 + d).
- **Lemma 2.2 (Bernstein–Walsh).** s = u − (m_0+η)g is subharmonic on the bounded domain G_r = {|z|<r} ∖ [0,1]; at ζ ∈ [0,1],
  limsup s ≤ u(ζ) ≤ 0 (u usc, g ≥ 0 continuous); on |ζ| = r, s(ζ) ≤ m_0 log(r+r_0) + C − (m_0+η)log(2r−1) → −∞. (P2) gives s ≤ 0;
  η → 0. The case μ = 0 is included. Only the bounded-domain maximum principle is used (upstream fix S-F1 applied). Correct.
- **Lemma 2.3 (arcsine).** By the affine change of variables it suffices to treat [−1,1]; with (a + a^{−1})/2 = y,
  (e^{iφ}−a)(e^{iφ}−a^{−1}) = e^{iφ}(2cos φ − 2y), and Jensen's formula (also for |b| = 1) gives U(y) = −log 2 + log|a|, |a| =
  e^{arccosh max{1,|y|}}. Correct.

### C.2 Lemma 2.4 (flagged: the writer's replacement for cap K ≥ |K|/4 and Frostman's theorem)
Re-derived in full; **correct**.
- σ(x) = |K ∩ (−∞,x]| is nondecreasing and 1-Lipschitz, σ = 0 left of min K, σ = k right of max K. For t ∈ (0,k] the set
  {σ ≥ t} is closed, nonempty and bounded below, so τ(t) = min{σ ≥ t} exists; σ(τ(t)) = t (otherwise continuity gives points
  to the left with σ > t); every left neighbourhood (τ(t)−h, τ(t)] meets K in positive measure (σ(τ(t)−h) < t), so τ(t) ∈ K as
  K is closed; τ(0) = min K ∈ K. τ is nondecreasing, hence Borel, and ν = τ_*λ_{[0,k]} is a Borel probability measure on K.
- For z ∈ ℂ, x = Re z: |z − τ(t)| ≥ |x − τ(t)| ≥ |σ(x) − σ(τ(t))| = |σ(x) − t|. The right-hand integrand is λ_{[0,k]}-integrable with
  integral U^{λ_{[0,k]}}(σ(x)) = log(k/4) (Lemma 2.3, σ(x) ∈ [0,k]); the left-hand integrand is bounded above; so the
  comparison of integrals is legitimate and U^ν(z) ≥ log(k/4) for **every** z ∈ ℂ, with no exceptional set. This global form is
  exactly what Lemma 3.1 needs (h ≤ 1 everywhere, so Φ ≥ −δ near K).
- It is the dual of the classical contraction proof (push the arcsine measure back along the generalized inverse of the
  1-Lipschitz map σ that collapses the gaps). It implies the classical inequality: I(ν) = ∫U^ν dν ≥ log(k/4), so
  cap K ≥ |K|/4, hence Remark 2.5 ("a form of the classical inequality") is accurate. For an interval K, τ is affine, ν is the
  arcsine law of K and equality holds on K.
- Numerically (D.1): equality on K up to 1e−28 for one interval; strictly positive minimum margins 0.34–4.3 for unions of
  2, 3, 10, 40 random intervals, two tiny far-apart intervals and a 32-interval fat Cantor stage, on and off ℝ.

### C.3 Lemma 3.1, Lemma 3.2 and Theorem 1.1(a) with κ = 4^{−c}e^{−2/δ_0}/32
- **Lemma 3.1.** k ≤ ℓ ≤ R−ℓ gives θ ∈ [0,1] (θ ≤ 1 ⇔ k ≤ 4ℓ). For y ∈ I ∖ K: h = (log(R−ℓ) − U^ν)/log(4(R−ℓ)/k) ≤ 1 by
  Lemma 2.4, so Φ = M − (M+δ)h ≥ −δ on ℂ; on |ζ−y| = R, |ζ−t| ≥ R−ℓ for t ∈ K gives h ≤ 0, Φ ≥ M, and u(ζ) ≤ 2√R = M by Lemma 2.2
  (dist(ζ,[0,1]) ≤ R); at ζ ∈ K, limsup(u − Φ) ≤ u(ζ) + δ ≤ 0. (P2) on D ∖ K, then U^ν(y) ≤ log ℓ gives h(y) ≥ θ. Correct.
- **Lemma 3.2.** With R = Λ^{−2}, M = 2/Λ: t log²(1/t) is increasing on (0,e^{−2}] (derivative L(L−2), L = log(1/t) ≥ 2), so
  kΛ² ≤ 4e^{−2} < 1 and ℓ ≤ κ_1Λ^{−2}(kΛ²)^c ≤ κ_1R ≤ R/2. The target θ ≥ (M+cδ)/(M+δ) follows from θ ≥ c + 2/(Λδ_0), since
  (M+cδ)/(M+δ) = c + (1−c)M/(M+δ) ≤ c + M/δ_0. Bounding log(4(R−ℓ)/k) ≤ log(4R) + Λ with log(4R) ≤ 0, and log((R−ℓ)/ℓ) ≥
  log(R/2) + log(1/ℓ), the requirement becomes log(1/ℓ) ≥ cΛ + 2/δ_0 + c log 4 + log 2 + (1−c)·2 log Λ, i.e. exactly
  ℓ ≤ κ_1k^cΛ^{−2(1−c)} with log(1/κ_1) = 2/δ_0 + c log 4 + log 2, κ_1 = 4^{−c}e^{−2/δ_0}/2. Correct, constant included.
- **Theorem 1.1(a).** φ is increasing (log-derivative c/t + 2(1−c)/(t log(1/t)) > 0), φ(t)/t = (t log²(1/t))^{−(1−c)} is
  nonincreasing and → ∞, hence φ is subadditive (countable families by continuity), and φ ≤ 1. Good 8-adic intervals:
  |E ∩ I| > 0 and |I| ≤ (κ_1/2)φ(|E ∩ I|); [0,1] is not good. (i) at a density point x of E (not an 8-adic endpoint),
  t_n ≥ |I_n|/2 and φ(t_n)/t_n ≥ 4/κ_1 eventually, so I_n is good; maximal good intervals have disjoint interiors and cover a.e.
  point of E, so Σ|E ∩ I| = |E|. (ii) the parent is not good and φ is increasing: |I| > (κ_1/16)φ(|E ∩ I|). (iii) a compact
  K ⊂ E ∩ I with φ(|K|) ≥ φ(|E ∩ I|)/2 (inner regularity and continuity) gives |I| ≤ κ_1φ(|K|), so Lemma 3.2 puts I inside
  F_{cδ}(u). Summing and using subadditivity: |F_{cδ}(u)| ≥ (κ_1/16)φ(|E|). The constant is κ = κ_1/16 = 4^{−c}e^{−2/δ_0}/32
  (factor ½ from the definition of "good", ⅛ from the parent), as stated in Theorem 1.1(a), the two-sided display and the
  abstract. **Correct.**
- Remark 3.4 is accurate (δ ≥ δ_0 is used only in (1−c)M/(M+δ) ≤ M/δ_0; the threshold e^{−2} does not involve δ_0).

### C.4 Section 4 and Theorem 1.1(b) (flagged constant (e⁴/4)^c(δ+3)^{2(1−c)})
- **Identities and Lemma 4.2.** (4.1) follows from m = (R−1)/(R+1). The density of λ̃_m is m/(πx√((1−x)(x−m²))) (substitution
  s = 1/x), so ν_m has density √(x−m²)/(πx√(1−x)) ≥ 0 and mass 1−m. log|z − 1/s| = log|z| + log|s − 1/z| − log s gives (4.4) with
  c_2 = U^{λ_{[1,m^{−2}]}}(0) = log((1−m²)/(4m²)) + log R (arccosh((1+m²)/(1−m²)) = log R). On [m²,1] both arcsine potentials are
  constant and U^{μ_m} = −C_m; on (0,m²) Lemma 2.3 gives (4.3). Correct.
- **Lemma 4.5.** x = ((1−m²)/4)(R+R^{−1}−ρ−ρ^{−1}) = ((1−m²)/4)(R−ρ)(Rρ−1)/(Rρ); 2m²/x = 2ρ(R−1)²/Q; the identity
  ρ(R²−1)² − (R²+1)Q = R(R²+1)(ρ²+1) − 4R²ρ = R[(Rρ−1)² + (R−ρ)²] checks, so the second arccosh equals log Y, Y = (Rρ−1)/(R−ρ) > 1,
  and ψ' = 1/ρ − m(R²−1)/Q = −R(ρ−1)²/(ρQ). u_m is continuous, strictly increasing on (0,m²], −∞ at 0, 0 at m²; F_t(u_m) =
  [0, x_t(m)]. Correct.
- **Lemma 4.8, Proposition 4.10.** u_m − m log x = (1+m)log ρ − 2m log(Rρ−1) + m log(4R/(1−m²)), 4R/(1−m²) = 4/(1−m)² = (R+1)²,
  (1−m)(Rρ−1) = (1+m)ρ − (1−m), giving (4.9); Θ' = (1−m²)(ρ−1)/(ρ((1+m)ρ−(1−m))) ∈ [0, (1−m)/ρ]; Θ(1) = −2m log m;
  e^{−Θ(R)/m} = A_m; R − ρ ≤ 4R²x/((1−m²)(R−1)) = 2(1+m)x/(m(1−m)²) ≤ 12x/m (equality of the constant at m = ½). Monotonicity of Θ
  gives A_me^{−t/m} ≤ x_t ≤ m²e^{−t/m} for **all** t > 0, and then the factor exp(12e^{−t/m}). log R ∈ [2m, 2m/(1−m²)] gives
  ((1+m)/m)log R ∈ [2,4], so 4e^{−4}m² ≤ A_m ≤ 16e^{−2}m², A_m/m² → 4e^{−2}, A_{1/2} = 4·3^{−3}. Correct.
- **The flagged constant (recomputed).** f_m ≤ m²e^{−cδ/m} and s_m ≥ A_me^{−δ/m} ≥ 4e^{−4}m²e^{−δ/m} give
  f_m/s_m^c ≤ (e⁴/4)^c m^{2(1−c)} (the factors e^{−cδ/m} cancel exactly). L_m = log(1/s_m) ≤ δ/m + 2 log(1/m) + log(e⁴/4), so
  mL_m ≤ δ + 2m log(1/m) + m log(e⁴/4) ≤ δ + 2/e + ½ log(e⁴/4) = δ + 2.0427… < δ + 3; since s_m < 1, L_m > 0 and m < (δ+3)/L_m.
  Hence f_m ≤ (e⁴/4)^c(δ+3)^{2(1−c)} s_m^c L_m^{−2(1−c)} for **every** m ∈ (0,½]: (4.11) and the constant of Theorem 1.1(b) are
  **correct**. The threshold s ≤ (4/27)e^{−2δ} is s_{1/2} ≥ A_{1/2}e^{−2δ}. Numerically (D.2, on the Green-function form
  u_m = g_{Ω_m}(·,∞) − m g_{Ω_m}(·,0), Ω_m = ℂ̂ ∖ [m²,1], i.e. the family suggested for this audit, which coincides with the
  paper's family): over 280 triples c ∈ {0.05, 0.25, 0.5, 0.75, 0.95}, δ ∈ {10^{−3}, …, 100}, m ∈ [10^{−6}, ½], the ratio
  r = f_m/(s_m^cL_m^{−2(1−c)}) never exceeds 0.514·B; max(mL_m − δ) = 0.9548 = ½log(27/4) (attained at m = ½), far below 3;
  s_{1/2} ≥ (4/27)e^{−2δ} at the seven values δ ∈ {10^{−3}, …, 100}.
- **Steps 2 and 3.** (m,x) ↦ u_m(x) is continuous on {0 < m ≤ ½, 0 < x < m²} (both arccosh arguments are > 1 there) and strictly
  increasing in x, so m ↦ s_m is continuous; s_m ≤ m²e^{−δ/m} → 0 and s_{1/2} ≥ (4/27)e^{−2δ}; the intermediate value theorem
  gives every s ∈ (0, (4/27)e^{−2δ}] (upstream fix S-F3). m(s) → 0 as s → 0; s_m = (1+o(1))A_me^{−δ/m}, f_m = (1+o(1))A_me^{−cδ/m},
  mL_m → δ, and the ratio → (4e^{−2})^{1−c}δ^{2(1−c)} = (2δ/e)^{2(1−c)}. Correct. Numerically, at m = 10^{−6} the relative
  deviation of r from the limit is about 5.5·10^{−5}(1−c)/δ (it comes from mL_m − δ ≈ 2m log(1/m)): 4e−5 at c = ¼, δ = 1, and at
  most 5.4% over δ ≤ 5, the worst case being the smallest δ = 10^{−3}. Bisection in m reproduces s_m = s for log s down to
  −2000, with r ≤ B.
- **Remark 4.12.** The identification with [MS, (3.4)] (θ = m) is correct (B.2), and independently: u_m ≤ 0 on [0,1], u_m = 0 on
  [m²,1], ν_m/(1−m) a probability measure on [m²,1] are the Saff–Totik variational conditions for Q = −(m/(1−m))log x, which
  determine the extremal measure uniquely. U^{μ_m} = (1−m)(U^{ν_m/(1−m)} − Q) on (0,1] checks. The stated (unused) identity
  u_m = g_m(·,∞) − m g_m(·,0) holds: the difference is harmonic on Ω_m ∖ {0,∞} with removable singularities at 0 and ∞ and zero
  boundary values on the regular slit; numerically the quadrature of U^{μ_m} + C_m and the Green form agree to 4e−40 at real and
  complex points (D.2).

### C.5 Corollaries 1.2, 1.3, Theorem 1.4, the two-sided display, Remark 6.3
- **Corollary 1.2.** With y = log(1/s) ≥ 2: y^{2(1−c)} ≤ y² and max_v v²e^{−εv/2} = (4/(eε))² give y^{2(1−c)}e^{−εy} ≤
  (4/(eε))²s^{ε/2} ≤ κ for s ≤ s_0 = min{e^{−2}, (e²ε²κ/16)^{2/ε}}. Correct, for every ε > 0.
- **Corollary 1.3.** C_1(log(1/s))^{p−2(1−c)} → 0; log(e/s) ≤ 2 log(1/s) for s ≤ 1/e turns the log-corrected bound into the excluded
  case p = 1−c with constant κ'2^{c−1}. The remark "for p = 0 and δ > (log 2)/c … contained in [MO, Theorem 2.2]" is correct (B.4).
- **Theorem 1.4(a).** 1 − (1−z)^n has leading coefficient of modulus 1 and zeros 1 − ω^j, so u = U^μ, μ a probability measure;
  F_t = [0,x_t], (1−x_t)^n = 1 − e^{−nt}; δ = −n^{−1}log(1−q), q = (1−a)^n, gives x_δ = a; Bernoulli (1−q)^c ≤ 1 − cq and
  cq ≥ (1−2a)^n give x_{cδ} ≤ 2a. The consequences for ψ, κ and (for ε < 1−c) s_0 follow, and δ → 0 as a → 0 by Theorem 1.1(a).
  Correct (D.3: max |F_{cδ}|/a = 1.9989 over c ∈ {0.01, 0.3, 0.99}, a ∈ {0.4, 0.1, 10^{−3}, 10^{−5}}).
- **Theorem 1.4(b)** follows from the asymptotic part of Theorem 1.1(b) with δ = δ_0, E = F_{δ_0}(u_{m(s)}), s → 0. Correct.
- **Two-sided display** for Φ_{c,δ}(s): lower constant κ(δ_0 = δ) = e^{−2/δ}/(32·4^c), upper constant B, range
  0 < s ≤ min{e^{−2}, (4/27)e^{−2δ}}. Correct.
- **Remark 6.3.** n^{−1}log|P(2x−1)| is admissible; after the affine map, |E'| = |E|/2 ≤ e^{−2} and the strict inequality
  |I'| < κ_1φ(|E'|) allows a compact K ⊂ E' with |I'| ≤ κ_1φ(|K|); Lemma 3.2 applies. The comparison inequality for 𝓔_P follows from
  Theorem 1.1(a) with |𝓔_P(tδ)| = 2|F_{tδ}(u)|. Both statements are correct (P should be nonzero; trivial).

### C.6 Remarks 6.1–6.2 (sketches) and Question 1 (not claimed)
- **Remark 6.1** is labelled: §1.3 says "A second argument, which we only sketch (Remark 6.1)", and the remark ends "We do not give
  the details, and nothing in this paper depends on this remark." Its stated ingredients are consistent: the circle mean is
  a(y) = ∫log max(D, |y−ζ|)dμ + C, which is 1/D-Lipschitz; a ≤ 2√D on [0,1] by Lemma 2.2; N = a − u = ∫log⁺(D/|y−ζ|)dμ ≥ 0; the
  Cartan-type estimate is a weak form of Cartan's lemma. Only the title "a second proof" could mislead (optional O1).
- **Remark 6.2 is not labelled as a sketch inside the remark.** It asserts that "Corollary 1.2 … can also be derived from the
  comparison lemma of [BNS]" and compresses a multi-step argument (reduction to max u = 0, atomization, principle of descent,
  exceptional sets B_n, exponents t = c + ε/3, γ = ε/3) that the paper does not prove; only the Credits paragraph of §1.4 says the
  route is "outlined". Required fix R1. The content is plausible (the reduction checks: with M_0 = max_{[0,1]}u ∈ (−cδ, 0],
  δ' = δ + M_0 > (1−c)δ and c' = (cδ + M_0)/(δ + M_0) ≤ c), and upstream rates constructor B's proof VALID. Of the three "harmless
  slips" of [BNS] it lists, I confirmed two in the source (the remainder bound (|I|/2)^{k+1}·‖P^{(k+1)}‖/(k+1)! is a bound on I,
  not on [−1,1]; "|I| ≤ 1/N" for N-adic children of [−1,1], which have length 2/N); the third ("a factor 2 is missing in one
  estimate") is not located precisely by the remark (optional O5).
- **Question 1** (a bound uniform in δ > 0) is only asked: §1.4 Scope says "we do not decide whether a lower bound uniform in all
  δ > 0 … holds", the paragraph after Theorem 1.1 says only "uniform in δ ≥ δ_0", and nothing in the abstract or the theorems
  claims more. The consistency claims in Question 1 (ratio → (2/e)^{2(1−c)} along the examples) check.

Section C: **all main results correct**; Lemma 2.4 and the constant (e⁴/4)^c(δ+3)^{2(1−c)} confirmed; one labelling fix (R1).

## D. Own numerical spot checks (`code_audit2/`, evidence only)
All scripts use fixed seeds, run at nice 10 on one core, and write small text outputs.
- **D.1** `check_lemma24.py` → `check_lemma24_output.txt`: U^ν − log(|K|/4) at real and complex sample points (on K, in the
  gaps, outside, near the axis) by tanh-sinh quadrature in the angle variable (30 digits), for seven compact sets. One
  interval: min −7.5e−28, max on K 8.7e−29 (equality up to quadrature error). Unions of 2, 3, 10, 40 random intervals, two tiny
  far-apart intervals, fat Cantor stage 5: minimum margins 0.337, 0.474, 0.651, 0.489, 4.32, 0.470 (all > 0). The pointwise
  inequality |x − τ(t)| ≥ |σ(x) − t| on 20000 samples: min −4.9e−32 (rounding). All passed.
- **D.2** `check_examples_audit2.py` parts (1)–(2) → `check_examples_audit2_output.txt` (40 digits): the Green-function form
  versus direct quadrature of U^{μ_m} + C_m for m ∈ {½, 0.2, 0.05} at real and complex points: max difference 4.0e−40; ν_m(ℂ) =
  1 − m to 6e−62; u_m = 0 on sample points of [m²,1] to 2e−41; u_m increasing and negative on (0,m²). Proposition 4.10 holds at
  all 296 computed x_t (tolerance relative to |log x_t|, the bisection precision). Theorem 1.1(b): max r/B = 0.5138,
  max(mL_m − δ) = 0.9548; convergence to (2δ/e)^{2(1−c)} (e.g. c = ¼, δ = 1: 2.1644, 0.72637, 0.63113 at m = ½, 10^{−2}, 10^{−6};
  limit 0.63111); Theorem 1.1(a) with δ_0 = δ holds on every triple with s_m ≤ e^{−2}; s_{1/2} ≥ (4/27)e^{−2δ}.
- **D.3** parts (3)–(4): solving s_m = s by bisection in m (c, δ) ∈ {(½,1), (0.1,0.05), (0.9,20)}, log s from log((4/27)e^{−2δ})
  down to −2000: |log s_m − log s| ≤ 2e−29 and r ≤ B in all 12 cases; Theorem 1.4(a) examples as in C.5; Lemma 3.1 on 168 random
  configurations (discrete potentials with 3–24 atoms, half on [0,1] and half near it, mass in [½,1], normalized to maximum 0 on
  the grid; δ ∈ {½, 2}; K = F_δ(u) ∩ I on a 200001-point grid, |I| ≤ 0.2, R uniform in [2ℓ, 1]): max over I of
  u − (M − (M+δ)θ) = −0.498 (bound holds with margin).
- `doi_check.py` → `doi_check_output.txt` (B.3).

## E. Name scan
`main.tex`, the text of the committed PDF, `STATUS.md`, all of `code/`, and this report and `code_audit2/` were scanned (case
insensitive) for the names of companies, labs, products and software agents and for e-mail addresses. In `main.tex` and in the PDF
text, such names occur only in the required acknowledgment sentence (`main.tex` l. 504, immediately before
`\begin{thebibliography}`), once each; no other mention of software tools appears in the paper (no mention of code, scripts,
numerical libraries or computers). No e-mail address occurs in any of the scanned files. `STATUS.md` and `code/` name only the
numerical libraries used (no company names). PDF metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty. The
author line is exactly "Curated by Paata Ivanisvili". Pass.

## F. `STATUS.md`, item by item
- Target and source: correct (journal and arXiv data; §6.2 on p. 57; arXiv TeX l. 732–753 matches the downloaded source;
  disc question on p. 58). Page citations: all five checked (B.1).
- Answer and scope: as in `AUDIT.md` (coordinator's verdict on Theorem S, 13:43 PT): N146 SOLVED with the sharp order at fixed c
  and δ, lower constant in (c, δ_0), upper constant in (c, δ); Theorem S′ unverified and appears only as Question 1. The paper
  claims exactly this (C.6).
- Paper data: revision 0, 12 pp., md5 values, author line, metadata, hyperref options, numbering scheme (shared equation counter
  within sections; Questions numbered separately): all confirmed. Build: confirmed independently (A). Structure and page ranges
  (§1 pp. 1–4, §2 pp. 4–5, §3 pp. 5–6, §4 pp. 6–10, §5 p. 10, §6 pp. 10–11, §7 p. 11) and the numbers Lemma 2.1–Remark 6.3,
  (3.3), (4.1)–(4.11): confirmed from the aux file of my build.
- Sources and numbering map: consistent with the upstream files I consulted (`AUDIT.md`, the two hostile audits' fix lists).
  The md5 values of the five upstream verification files (constructor B, the two hostile audits, the two blind
  reconstructions) agree with the prefixes recorded in `AUDIT.md` (fef02414, fb080644, 757b4e98, 1b0c4b64, 1038478e).
- Upstream fixes, `audit_hostile_N146.md` §7: F1 (null sets in B_n) applied in Remark 6.2; F2 (attribution) applied in Remark 4.12,
  §1.4 and the abstract, and verified against [MS] (B.2); F3 (related work [ELS], [Br]) applied in §1.4, [ELS] verified; F4 (no
  "answers the question as posed"): the phrase does not occur, wording is accurate; F5 (journal page numbers; arXiv variant)
  applied; F6 not applicable. `audit_hostile_N146_S.md` §9 and `AUDIT.md`: F1 (η-trick) Lemma 2.2; F2 (all t > 0, general δ, limit)
  Proposition 4.10 and Theorem 1.1(b); F3 (continuity of m ↦ s_m) Step 2; F4 (δ-dependence of the upper constant) Theorem 1.1(b),
  the display, Scope, Question 1; F5 (log-space numerics) `code/check_lower_bound.py`; F6 (Ransford numbers) Remark 2.5, with the
  caveat of B.2. All applied.
- Contents table: every "verified" / "proved in the paper" entry is borne out by my re-derivation (C).
- Flagged items: (1) Lemma 2.4 correct (C.2). (2) Constants of Theorem 1.1(b) correct and numerically confirmed (C.4, D.2).
  (3) Writer's formulations (s_0, Corollary 1.3 for all p < 2(1−c), general ψ, Theorem 1.4(b), Remark 3.4, Remark 6.3) all correct
  (C.3–C.5). (4) Remark 6.1: labelled and unused; fine. (5) Remark 6.2: a sketch, but not labelled as one in the remark → R1.
  (6) Citations: confirmed; I additionally read [ELS, Theorem 2.1] and [MS, pp. 72, 75–76]. (7) Ransford: book not accessed by me
  either; all five numbers consistent with secondary sources (B.2). (8) Identity of Remark 4.12 verified (C.4); Remark 4.13
  labelled heuristic and unused. (9) Omissions are harmless.
- Credits, references (12 items, DOIs, arXiv identifiers), reproducibility (`code/` 48 KB, byte-identical reruns, runtimes
  consistent): confirmed.

## G. Fixes

### Required
- **R1 (Remark 6.2 must be labelled as a sketch).** `main.tex` l. 473 and the last sentence of l. 474.
  - Old: `\begin{remark}[the route suggested in~\cite{BNS}]\label{rem:route}`
  - New: `\begin{remark}[the route suggested in~\cite{BNS}; a sketch]\label{rem:route}`
  - Old (end of l. 474): `This route gives no information on the logarithmic factor.`
  - New: `This route gives no information on the logarithmic factor. We only outline this argument; nothing in this paper
    depends on this remark.`
- **R2 (abstract: the δ_0-dependence of the threshold is unavoidable only for ε < 1 − c).** For ε ≥ 1 − c the bound
  |F_{cδ}| ≥ |E| ≥ |E|^{c+ε} is trivial, so the abstract's unqualified claim is false in that range (Theorem 1.4(a) is correctly
  qualified). `main.tex` l. 37.
  - Old: `holds for $|E|$ small depending on $c$, $\varepsilon$ and $\delta_0$; the dependence on $\delta_0$ cannot be removed;`
  - New: `holds for $|E|$ small depending on $c$, $\varepsilon$ and $\delta_0$; for $\varepsilon<1-c$ the dependence on
    $\delta_0$ cannot be removed;`

### Optional
- **O1.** For symmetry with R1: l. 465 `\begin{remark}[a second proof]\label{rem:second}` → `\begin{remark}[a second proof; a
  sketch]\label{rem:second}`, and in §1.5 "remarks on a second proof, on the route suggested in~\cite{BNS}, and on polynomials"
  → "sketches of a second proof and of the route suggested in~\cite{BNS}, and remarks on polynomials".
- **O2 (notation).** δ_0 denotes both the threshold in Theorem 1.1(a), Corollary 1.2, Theorem 1.4, Lemma 3.2 and Remarks 3.4,
  6.1–6.3, and the unit point mass at 0 in μ_m = mδ_0 + ν_m (l. 133, l. 299) and "the atom mδ_0" (l. 133, l. 450); the proof of
  Theorem 1.4(b) uses both meanings. Context disambiguates, but a different symbol for point masses (e.g. a bold δ, introduced
  in §1.2 where δ_a is defined) would help.
- **O3 (notation).** R is the radius Λ^{−2} in §3 and (1+m)/(1−m) in §4; Remark 4.13 uses both (it disambiguates explicitly).
  Renaming one of them would avoid the clash.
- **O4.** Remark 2.5 could add that Lemma 2.4 also implies cap K ≥ |K|/4 (I(ν) ≥ log(|K|/4)), which makes "a form of the classical
  inequality" precise.
- **O5.** Remark 6.2: say where in [BNS] the factor 2 is missing, or drop that item.
- **O6 (trivial).** Theorem 1.4(a): the instance ψ(s) = κs^c(log(1/s))^{−2(1−c)} is not defined at s = 1; "ψ defined on (0, s_1]
  for some s_1 > 0" suffices. Remark 6.3: "a nonzero polynomial". §1.4, "Relation to the polynomial lemmas": add "with
  |P| ≤ e^{−δn} on E ⊂ I and δ ≥ δ_0" after "for every measurable E with |E| ≤ 2e^{−2}".

## Verdict
**PASS WITH FIXES** — two required fixes (R1, R2), both wording; no mathematical error was found. Theorem 1.1(a) with
κ = 4^{−c}e^{−2/δ_0}/32, the writer's Lemma 2.4, Theorem 1.1(b) with the writer's constant (e⁴/4)^c(δ+3)^{2(1−c)} and threshold
(4/27)e^{−2δ}, the limit (2δ/e)^{2(1−c)}, Corollaries 1.2–1.3 and Theorem 1.4 were re-derived independently and are correct.

## Confirmation round (revision 1)

- Revision 1, commit ced3116a. md5 checked: `main.tex` c20309c00fe36f407fc6477ae105fd59, `main.pdf`
  546ed67c61ef1d2f2f2f11aa73783fb4. Both agree with the task statement and `REVISIONS.md`, and the working tree equals ced3116a.
  `REVISIONS.md` records this report as md5 2b0a1534…, which is my final revision-0 report.
- Read: `REVISIONS.md` and `git diff 44485466 ced3116a` of `main.tex` only (21 lines added, 17 removed). The other audit's report
  was not read beyond the quotations in `REVISIONS.md`. The diff contains exactly the changes listed there.

### (1) My required fixes
- **R1: applied.** The title of Remark 6.2 is `[the route suggested in~\cite{BNS}; a sketch]`, my exact text. The closing
  sentence is "We only outline this argument; the details are not given, and nothing in this paper depends on this remark."
  This is my sentence plus the other audit's clause, which is fine.
- **R2: applied.** My qualifier "for ε < 1−c" appears verbatim. The clause now forms its own sentence: "A polynomial example shows
  that for ε < 1−c the dependence on δ_0 cannot be removed." This is accurate, since Theorem 1.4(a) is the example
  n^{−1}log|1−(1−z)^n|. The preceding "Consequently" sentence now lists only consequences of Theorem 1.1 (Corollaries 1.2 and 1.3).

### (2) The other changes
Each change was checked against the revision-0 text and my re-derivations. None alters a statement, Lemma 2.4 (statement or
proof), any computation of Section 4, or the constant (e⁴/4)^c(δ+3)^{2(1−c)} and threshold (4/27)e^{−2δ} of Theorem 1.1(b).
Sections C.2 and C.4 of this report therefore apply unchanged.
- **Ransford citations.** Theorem 3.1.2 is kept. The other four are replaced by §2.3 (maximum principle), Chapter 5 (capacity
  of a segment), p. 138 (cap K ≥ |K|/4 on ℝ) and §3.3 (Frostman). These locations are coarser than the theorem numbers but
  consistent with my B.2 evidence: Theorem 2.3.1 is in §2.3, Corollary 5.2.4 in Chapter 5, Theorem 5.3.2 on p. 138, and
  Theorem 3.3.4 in §3.3. I did not re-open the publisher's preview pages. Of these facts, only (P1) and (P2) are used in proofs.
- **Proof of Theorem 1.4(a).** For Theorem 1.1(a) the proof now takes s′ = e^{−2} and extends ψ by 1 on (e^{−2}, 1]. Then ψ maps
  (0,1] to (0,∞) and ψ(s)/s → ∞. The examples have |F_δ(u)| = a ≤ e^{−2}, where ψ = κφ, so they violate the bound of
  Theorem 1.1(a) with constant κ. The conclusion is unchanged and correct; the statement is untouched.
- **Point masses.** The notation δ_{{a}} ("the unit point mass at a") is used at all seven occurrences (l. 59, 134 twice, 300,
  451, 460, 475). No other Dirac subscript remains, and every remaining δ_0 is the threshold. This settles my O2.
- **Remark 4.13.** "the radius Λ^{−2} = (log(1/|K|))^{−2}" is correct (R = Λ^{−2} in Lemma 3.2). This settles my O3.
- **P ≢ 0** (§1.4, Remark 6.3): correct.
- **Remark 2.5.** Both new sentences are correct. First, U^ν ≥ log(|K|/4) on ℂ and ν(K) = 1 give I(ν) ≥ log(|K|/4), hence
  cap K ≥ |K|/4. Second, σ is 1-Lipschitz with σ(K) = [0, |K|], since σ(τ(t)) = t with τ(t) ∈ K (C.2). This settles my O4.
- **Cartan reference for Remark 6.1.** The DOI record matches the new entry [Ca]: Henri Cartan, Ann. Sci. École Norm. Sup. (3)
  45 (1928), 255–346, doi:10.24033/asens.786. I read Théorème III on printed p. 273 of the openly accessible scan. It says that
  points M with MP_1 × ⋯ × MP_n ≤ hⁿ lie in at most n discs whose radii sum to 2eh, and the article credits the original
  statement to P. Boutroux. Taking h = H/e and n equal atoms of mass M/n gives the estimate stated in Remark 6.1, so "cf." is
  appropriate.
- **The missing factor 2 in [BNS].** Remark 6.2 now places it "in the bound for the remainder set in the proof of the comparison
  lemma". I confirmed this in both the arXiv source and the journal text: summing |F ∩ J_α| ≤ |J_α|ξ^{p^{−1}−1} over disjoint
  J_α ⊂ [−1,1] gives |F| ≤ 2ξ^{p^{−1}−1}, but the 2 is not printed. This settles my O5.
- **Range of ε for the BNS spreading lemma** (§1.4): "for 0 < ε < (1−c)/(2−c)" agrees with p. 46.
- **Suppressing the engine banner.** The PDF now has no PTEX keys, checked in the raw bytes and in all decompressed streams.
- **Remark 6.1 title and §1.5 wording:** my O1 texts. **§1.4 hypotheses:** my O6 text, with a comma in place of "with"; it is
  consistent with Remark 6.3.
- No error and no overclaim was introduced.

### (3) Build and reproducibility
- Fresh build: `main.tex` alone in an empty /tmp directory, four pdflatex passes (nice 10, timeout 600), all with exit code 0.
- Final log: no warnings, no overfull or underfull boxes, no undefined references or citations, no errors. The only "Rerun"
  string is the package description, and rerunfilecheck reports that `main.out` has not changed.
- The PDF has 398211 bytes and 12 pages. It is identical to the committed `main.pdf` except for 70 bytes in /CreationDate,
  /ModDate and /ID.
- Metadata: Title is the paper title and Author is "Curated by Paata Ivanisvili"; Creator, Producer, Subject and Keywords are
  empty.
- All 36 label numbers are identical to my revision-0 build. The page shifts are exactly those in `REVISIONS.md`. The
  bibliography has 13 entries.
- The author line (l. 31) and the acknowledgment (l. 504–505, immediately before `\begin{thebibliography}` at l. 507) are
  unchanged.
- Name scan of the revised `main.tex`, the revised PDF text, `STATUS.md` and `REVISIONS.md`: the acknowledgment names occur once
  each, only in the acknowledgment sentence. No e-mail addresses and no other such names occur.
- The three scripts in `code/` were rerun on /tmp copies (nice 10, one thread; 9 s, 5 s and 6 s). All outputs are byte-identical
  to the committed ones, and `code/` is unchanged between the two commits.

### Verdict (revision 1)
**PASS.** Both required fixes are correctly applied. Every other change is correct, and no statement, proof of a main result or
constant that I re-derived has changed. The build is clean and reproducible. Nothing remains to fix.
