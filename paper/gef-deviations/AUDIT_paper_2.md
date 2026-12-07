# Paper audit 2 (independent) — paper/gef-deviations

STATUS: DONE (started 2026-12-07 18:30 UTC, finished 18:54 UTC). Verdict: PASS WITH MINOR REVISIONS (required R1–R3; optional O1–O8).

Paper audited: `main.tex` (md5 55084d3c5b3480d07de07b2d683b2145) / `main.pdf` (md5 867caaaad9739cf68d9c5c3f144b6e00), 16 pp.,
"Large and huge deviations of smooth linear statistics of zeros of the Gaussian entire function", with `STATUS.md` and `code/`.
Sources: `targets/gef-deviations/` (`NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`).
`AUDIT_paper_1.md` appeared in the folder during this audit and was not read. Scratch: `/tmp/audit2_build`, `/tmp/audit2_code`,
`/tmp/audit2_src` (third-party sources only there). Nothing else was written in the repository; no git write command was run.

## Summary
- Mathematics. Every theorem, proposition, lemma, corollary and remark of §§1–5 was checked line by line, with the focus on §4
  (well, conditional moments, change of measure, Gaussian tilt) and §5 (assembly). I found no mathematical error. Every statement
  is either within the verified list of `AUDIT.md` or one of the "beyond" items of `STATUS.md`, all of which I found correct.
  F1–F4 are applied.
- Literature (R1). Ghosh–Nishry [GN19], §8.5 of the arXiv version, states without proof an unconditional bound for smooth linear
  statistics, which at t = cr³ gives an upper bound of order e^{−c′r⁴} for the probabilities. Two sentences of §1.3 say that no
  such statement was found. `audit_hostile.md` §6 also missed this remark. The novelty of the theorems survives, but §1.3 must
  be corrected.
- Two small precision fixes: R2 (the density hypothesis of the cited interpolation theorem is checked with a half-open square,
  while the definition requires a compact set) and R3 (a numerical threshold sentence in §6 is false in the fifth digit).
- Build, PDF, metadata, numerics and bibliographic data are correct.

## Duty 1 — Statements versus the verified list; proofs line by line; F1–F4

### 1a. Main statements against `AUDIT.md` (verified items (a)–(d))
| statement | verified item | verdict |
|---|---|---|
| Thm 1.1(a): 0 < c_±(κ) ≤ C_±(κ) ≤ min{4κ/A_±, C_h κ²} | (a) | within (explicit C_h: beyond item 1) |
| Thm 1.1(b): c_±(κ) ≥ c_h κ²/log(e/κ) for 0 < κ ≤ 1 | (a) | within (explicit c_h: beyond item 1) |
| Thm 1.1(c): c_±(κ)/κ → 4/A_± and C_±(κ)/κ → 4/A_± | (a), with F3 | within |
| Thm 1.1, two-sided sentence for P{r\|n̄\| > t}, κ₁r ≤ t ≤ κ₂r | — | beyond item 1 |
| Thm 1.2(a): −(1+o(1))4rt/A_± for r ≪ t ≪ r³; two-sided with ‖Δh‖_∞ | (b) | within |
| Thm 1.2(b): (4/A_± ± δ)c r⁴ at t = cr³, c ≤ c₀(h,δ), r ≥ r₁(h,δ,c) | (b) | within |
| Thm 1.3(a),(b): Λ_r(θ) ≤ C(h,θ)(1+r)² for 0 < θ < 4/A₊; Λ_r(θ) ≥ c(h,θ)r⁴ for θ > 4/A₊ | (c) | within; θ > 0 as required. The θ < 0 sentence (via −h, with \|θ\| and 4/A₋) is the symmetric range recorded in the blind reconstruction (G3 caveat) and is stated correctly |
| Cor 1.4: Theorem T fails along t = Kr for K > 8σ‖Δh‖₂/A₊ (lower tail: A₋) | (d) | within; the explicit threshold is the elementary comparison 4Kσ‖Δh‖₂/A₊ < K²/2 |
| Remark 1.5: Gershgorin-only versions of Thm 1.1(c), 1.2(a), 1.3(a) | F3; blind G2 (factor π/3.17); constructor Prop 4.3(i) | within |
| Remark 1.5: Gershgorin-only version of Thm 1.2(b) | — | beyond item 3 |
| Remark 3.8 | F4 | beyond item 2 |
| Remark 5.1 | — | beyond item 5 |

The lemmas, propositions and corollaries of §§2–4 are the constructor's lemmas (verified by the hostile audit) in the paper's
numbering. The only quantitative change is 35.1 → 35.5 in Cor 3.7(b), recorded in `STATUS.md`. It is correct: 144/4.05 = 35.56.

### 1b. §§2–3, line by line
- Lemma 2.1 (covariance K, |K| = e^{−|z−w|²/2}, E|F̂|^θ = Γ(1+θ/2) for θ > −2 and +∞ otherwise, E u = −γ/2, translation
  invariance), Lemma 2.2 (Green's identity, E n(r,h) = (r²/π)∫h dm, E|X_r| < ∞), Lemma 2.3 (A_± > 0: ∫Δh = 0 and Δh ≢ 0),
  Lemma 2.4 (φ convex, φ(0) = φ′(0) = 0, φ ≤ ζ(2)x² on |x| ≤ 1/2 from the series Σ_{k≥2}(−1)^k ζ(k)x^k/k): correct.
- Lemma 3.1 (Jensen over a lattice cell): correct. It contains the F2 sentence (for y outside a countable set, y + LZ² avoids
  the zeros, so S ∈ L¹(Q) a.s.).
- Lemma 3.2 (density bound (πν₋)^{−n}e^{−|w|²/ν₊}, Gaussian moment integral): correct.
- Theorem 3.3: compared with the TeX of [Se92b], Theorem 1.2. It has the same normalization dμ_α = (α/π)e^{−α|z|²}dm, the same
  definition of a set of interpolation, uniform discreteness, D⁺(Γ) < α/π, and the definition of D⁺ (compact I of measure 1 with
  null boundary; Landau's independence of I). The sufficiency part is attributed to Seip–Wallstén as in [Se92b, §1]. Correct (F1).
- Lemma 3.4(a): the Gershgorin argument and ε_L = ϑ(L²/2)² − 1 are correct. The bound j² − 1 ≥ 3 + 5(j−2) holds because
  (j−2)(j−3) ≥ 0. I hand-checked the bracket value 4.0445 at a = 4.5, the bound 1.41344² − 1 < 0.9979 at L² = 3.17 and
  ε₃ ≤ 0.045. The exact threshold where ε_L = 1 is L² = 3.1662866 (computed with 30-digit arithmetic).
- Lemma 3.4(b): the hypothesis L² > π is verified (see R2 for a precision fix). The restriction map is shown to be bounded using
  the Gershgorin upper bound, which holds for every L > 0; this is the sentence F1 asked for. The open mapping theorem then gives
  the lower Riesz bound c_L = M^{−2}. Translation invariance follows from K(z+y, w+y) = e^{iIm(z ȳ)}K(z,w)e^{−iIm(w ȳ)}, i.e. a
  unitary diagonal conjugation; I checked the phases. Correct.
- Theorem 3.5 (Theorem A), Cor 3.6 (sharp slope, L² ↓ π), Cor 3.7(a),(b): correct. I re-derived the constants
  2.6ε_L + 0.42θ²L⁴G², π²/24 ≤ 0.42, 0.75R₀², 10.4·3.36 = 34.944 ≤ 35.5 and λ ≤ 1.68R₀²G ⇒ θ ≤ 1/(L²G).

### 1c. §4 (focus), line by line
- Setting: recentring at w₀ (Lemma 2.1(b)) and admissible η are correct. In (eq:n0), n₀ ≤ ρ² + 3ρ√s + 1 ≤ 2ρ² + 1 ≤ 2.125ρ²
  because ρ² ≥ 8, and 2√n₀ ≤ 2√2.125 ρ = 2.9155ρ. Ψ is defined on a set of full measure under both laws used (P and Q).
- Lemma 4.1 (Poisson tails). (P1): x ≥ 3ρ√s, μ ≤ ρ² and √s ≤ ρ/3 give x²/(2(μ + x/3)) ≥ 27s/8. (P2): |z|² ≥ 4n₀ gives
  x ≥ 3|z|²/4 and exponent ≥ 9|z|²/32; and 4n₀ ≤ 8.5ρ² < 9ρ². Correct.
- Lemma 4.2 (well event): P{|ξ| ≤ e^{−s}} = 1 − exp(−e^{−2s}) ≥ e^{−2s}/2. Given W, T is independent of (ξ_n)_{n<n₀}.
  E[|P̂|² | W] ≤ e^{−2s}p_<, and Cauchy–Schwarz holds on W. Correct.
- Lemma 4.3: (a) the formula and the range; (b) Var log|b+ζ| ≤ 2; (c) Kolmogorov–Rozanov (the maximal correlation of jointly
  Gaussian vectors is the largest canonical correlation), and in the circular scalar case ϱ_max = |c|/√(αβ). Correct.
- Proposition 4.4 (the well). Conditional first and second moments given W are computed correctly: T̂ is centred and
  conditionally independent of P̂, so cross terms vanish, and E[|Φ̂|² | W] ≤ 2e^{−2s} on D_ρ. Each of the three events fails with
  conditional probability ≤ 1/4, which gives the factor 1/4.
  - Interior: Markov, then Jensen for log; constant (3/2)log 2 + γ/2 = 1.3283 ≤ 1.33.
  - Annulus: g̃ ≤ 0 there; constant log 2 + γ/2 = 0.9818.
  - Outside: conditional mean and variance given (ξ_n)_{n<n₀}, using (P2), Lemma 4.3(b),(c) and the decay of |K|. The two
    conditions defining n_*(G) are exactly the ones the Chebyshev step uses.
  The constants 7πGρ², 6πGR₀r, 12.5G and 3 were re-derived (e^{−9/8} = 0.325, 4√2 ≤ 6). Correct.
- Cor 4.5 (fixed deviations) and Cor 4.6 (growing deviations): the parameter choices respect 1.34 ≤ s ≤ ρ²/9 and n₀ ≥ n_*(G);
  the limsup bound 4λ/A_η + η²(3.4 + 14G/A_η) and the bound (4/A_± + δ)r²λ for λ₀ ≤ λ ≤ c₀r² follow. Correct.
- Lemma 4.7 (change of measure): log P(E) ≥ log Q(E) − (H(Q|P) + e^{−1})/Q(E), by Jensen on E_Q[log(dP/dQ) | E] and
  x log x ≥ −e^{−1}. Correct.
- Proposition 4.8 (the tilt):
  - (i) H(Q|P) = n₀(e^{−2a} − 1 + 2a) ≤ 2a²n₀.
  - (ii) σ_Q² = e^{−2a} + (1 − e^{−2a})p_≥. On D_ρ, p_≥ ≤ e^{−2s} = a², so −log σ_Q² ≥ 2a − log(1 + 2a³e^{2a}) ≥ 2a(1 − a²e^{2a}).
    On D_{3ρ}, g̃ ≤ 0 and 0 ≤ −log σ_Q² ≤ 2a. Outside D_{3ρ}, −log σ_Q² ≤ 2a·p_< ≤ 2ae^{−9|z|²/32}, which gives the
    error term 23Gae^{−81ρ²/32} (64π/9 = 22.34).
  - (iii) Var_Q X_r ≤ 5G²R₀³r³, via Kolmogorov–Rozanov and the decay of the kernel.
  All correct.
- Cor 4.9 (small fixed deviations): Q is equivalent to P (Gaussian product laws differing in finitely many coordinates). The
  constants were checked: f(0.1) = 0.09878, min f′ = 0.961, 8/0.98779² = 8.199 ≤ 8.21, and λ ≤ 0.04A_ηη² with ε ≤ 0.2.
  Correct; this is the full check of the small-κ tilt bound requested in `STATUS.md`.
- θ-range: exponential moments are taken only with θ > 0 (Theorem 3.5, Cor 3.6, 3.7, Thm 1.3(a)); θ < 0 is reduced to −h.
  The Li₂ covariance formula is not used anywhere in the paper; variances go through Lemma 4.3(b),(c).

### 1d. §5 (assembly)
- §5.1 (Thm 1.1). C_h, κ_{h,±} and c_h are as displayed. Part (a): three ranges of κ, joined by monotonicity. Part (b): two cases;
  L(λ_*)² = 9 because 2 log(144/1.68²) = 7.86 < 9, and κ²/log(e/κ) ≤ 1 for κ ≤ 1. Part (c). The two-sided sentence holds with
  a = ¼ min_± c_±(κ₁) and b = 2C₊(κ₂); it uses c_± ≤ C_± < ∞ and C₊ > 0, both available. Correct.
- §5.2 (Thm 1.2): Cor 3.6 and Cor 4.6 with λ = t/r, respectively λ = cr²; the quantifiers (c₀ from Cor 4.6, r₁ from r₀, λ₀, λ₁)
  are in the right order; the two-sided statement uses max ≤ sum ≤ 2 max and log 2 = o(rt). Correct.
- §5.3 (Thm 1.3): (a) choose π < L² < 4π/(θA₊), then Theorem 3.5 with ν₋ = c_L; (b) Λ_r(θ) ≥ θc₀r⁴ + log P₊(r, c₀r²) ≥ δc₀r⁴.
  Correct. §5.4 (Cor 1.4) and §5.5 (Remark 5.1): correct (see Duty 2).

### 1e. F1–F4
- F1 applied: exact statement (Theorem 3.3), hypothesis L² > π verified in Lemma 3.4(b), restriction-map sentence present, and
  the wording "its hypotheses are verified in Lemma 3.4" (Remark 1.5) matches the `AUDIT.md` policy "cited theorem, hypotheses
  verified". R2 is a small precision fix inside this verification.
- F2 applied (Lemma 3.1).
- F3 applied: Remark 1.5 gives 4π/(3.17A_±) ≤ liminf c_±/κ ≤ limsup C_±/κ ≤ 4/A_±; Thm 1.1(c) is attributed to Lemma 3.4(b).
- F4 applied: Remark 3.8 has h-dependent constants and treats λ_*r < t ≤ r by monotonicity.

## Duty 2 — "Statements beyond the verified list" (`STATUS.md`), checked blind

1. **Explicit c_h, C_h, and the two-sided sentence of Thm 1.1 — VALID.** c_h = min{π/(3.36R₀²G²C₁), πλ_*²/(30.24R₀²G²)} and
   C_h = max_± max{8.21/(A_{±,η±}²η±²), 4/(A_±κ_{h,±})} follow from Cor 3.7(b), Cor 4.9 and Cor 4.5 exactly as in §5.1.
2. **Remark 3.8 — VALID.** Case t ≤ λ_*r: L(λ)² ≤ max{9, 2 log(144R₀⁴G²r²)} because t ≥ 1, so r ≥ 2√2L/R₀ for r ≥ r₂(h). Also
   L² ≤ 9 + 2log⁺(144R₀⁴G²) + 4 log(r/t) ≤ C₁ log(er/t). Case λ_*r < t ≤ r: monotonicity in λ. The comparison with Theorem T is
   correct (log(er/t) ≲ log log r for t ≥ r/log²r). The constant that is proved is the minimum of the two case constants, i.e.
   c_h; the text names only the first one (O4).
3. **Gershgorin-only version of Thm 1.2(b) — VALID.** Cor 3.6 with L² = 3.17 fixed (ε_L < 0.9979, so ν₋ = 1 − ε_L > 0) gives
   −log P ≥ (4π/(3.17A_±) − δ)r²λ for λ ≥ λ₁′(h,δ); take λ = cr². The upper bound in 1.2(b) does not use interpolation (Cor 4.6).
   The claim that Theorem 3.3 is used exactly in the listed places is also correct: it enters only through Lemma 3.4(b), which is
   used only in Cor 3.6 (L² ↓ π) and in the proof of Thm 1.3(a); Cor 3.7, Remark 3.8 and §4 use L ≥ 3 and Lemma 3.4(a) only.
4. **Small-κ tilt bound (Lemma 4.7, Prop 4.8, Cor 4.9, and C_h) — VALID**, checked completely (§1c above).
5. **Remark 5.1 (Krishnapur) — VALID, and correctly marked.** Its title is "Relies on [Kri06, Theorem 3]", and the preceding
   sentence says "It relies on a theorem of Krishnapur, which we have not re-proved". The theorem number (arXiv version) and
   statement were checked in the source. The reduction is correct: |n(r,h)| ≤ ‖h‖_∞ n(R₀r), |E n(r,h)| ≤ (r²/π)‖h‖₁, the
   threshold exceeds (R₀r)² + (R₀r)^α for large r since β > α, and the conclusion is −log P_±(r, r^β) ≥ r^{2β′} for β′ < α.
6. **Novelty wording — NEEDS CHANGE (R1).** The style ("As far as we can tell", two qualifications, standard tools, interpolation
   theorem attributed) agrees with `audit_hostile.md` §6. However, [GN19, §8.5] contradicts two sentences of §1.3 (Duty 4).

## Duty 3 — Citations and bibliographic data (sources in /tmp/audit2_src only)
Statements checked in the sources' TeX:
- [NS10] (`data/src/P067/ICM2010-final.tex`): the quoted passage (lines 566–570) is verbatim. Theorem T is the survey's
  Theorem 1.4 (theorem counter: variance 1.1, normality 1.2, JLM 1.3, Tsirelson 1.4), with σ² = ζ(3)/(16π). The variance formula
  is the survey's (1.1); the JLM law is Theorem 1.3; α = 2 is attributed to Sodin–Tsirelson III. Minor: between Theorem 1.4 and
  the quoted passage the survey has two short paragraphs, so "Right after the theorem" (§1.1) is slightly inaccurate (O1).
- [Ts19] (arXiv:1909.03238): (1.5) and (1.6), with the limits exactly as restated in §1.3; real compactly supported C² h;
  σ = (1/4)√(ζ(3)/π); footnote "n(r,h) is written, mistakenly, instead of n(r,h) − E n(r,h)". Correct. The source contains no
  large-deviation statement.
- [Ts08] = arXiv:0801.1050 = the survey's `\cite{Tsirel}`. Correct.
- [So00] (arXiv:math/0007030): Theorem 3, φ ∈ C₀^∞(G), bound 3e^{−2πλ/‖Δφ‖_{L¹}}, two-sided, under the standing assumptions
  quoted in the paper. Correct; the consequence is restricted to h ∈ C₀^∞, as required. GN19 quotes this estimate in the textbook
  form with π instead of 2π; the paper's 2π is Sodin's.
- [GN19] (arXiv:1609.00084v2): the `thm` counter is not shared. Theorem 3 (hole event), Theorem 6
  (P{n(r) = ⌊pr²⌋} = exp(−Z_p r⁴ + O(r² log² r)), p ∈ [0,∞) \ {1}) and Theorem 8 (F(p;r), M(p;r), λ ∈ (0, C′r²), r large) are
  as described in §1.3. Not mentioned in the paper: §8.5 "Large deviations for linear statistics" (source lines 2862–2877), see
  Duty 4 and R1.
- [GN18] (arXiv:1810.03268): survey; its deviation inequalities for linear statistics are conditional (Coulomb gases on F_p(R),
  GEF on the hole event). No unconditional statement for smooth statistics of the GEF zeros.
- [ST05] (arXiv:math/0312258): Theorem 1, e^{−Cr⁴} ≤ p(r) ≤ e^{−cr⁴}; Theorem 2, P{|n(r)/r² − 1| ≥ δ} ≤ e^{−c(δ)r⁴}, for n(r)
  only. Matches the attribution in §1.3 and the phrase "results for n(r)".
- [Nis10]: the GN19 TeX (line 2656) states log P{n(r) = 0} = −(e²/4)r⁴ + o(r⁴). The paper's e²/4 and attribution are correct.
- [Kri06] (arXiv:math/0510588): `thm:verylarge` is Theorem 3, "Fix α > 2. Then P[n(r) ≥ r² + γr^α] =
  e^{−(α/2−1)γ²r^{2α} log r (1+o(1))}". Correct as used in §1.3 and Remark 5.1.
- [Se92b] (arXiv:math/9204238): see Theorem 3.3 above. Correct, except for the half-open square in Lemma 3.4(b) (R2).
- Not cited, checked for completeness: Nishry–Wennman (arXiv:2009.08774) proves only conditional (hole-event) large deviation
  upper bounds for linear statistics; citing it is not necessary.

Bibliographic data (Crossref and zbMATH Open records, and the bibliographies of the source TeX files):
- [GN18] Constr. Approx. 48 (2018), no. 1, 101–136, DOI 10.1007/s00365-018-9418-6; arXiv:1810.03268. Confirmed.
- [GN19] Comm. Pure Appl. Math. 72 (2019), no. 1, 3–62, DOI 10.1002/cpa.21800. Confirmed.
- [Se92b] Bull. Amer. Math. Soc. (N.S.) 26 (1992), no. 2, 322–328, DOI 10.1090/S0273-0979-1992-00290-2 (zbMATH 0808.30019). Confirmed.
- [KR60] Theory Probab. Appl. 5 (1960), no. 2, 204–208, DOI 10.1137/1105018. Confirmed.
- [La67] Acta Math. 117 (1967), 37–52, DOI 10.1007/BF02395039 (also in Seip's bibliography). Confirmed.
- [NS10] zbMATH 1296.30005: Proceedings of the ICM 2010, Hyderabad, Vol. III, 1450–1484 (joint edition dated 2011 by zbMATH; the
  New Delhi edition is usually dated 2010). Volume and pages confirmed; the paper's form is acceptable.
- Also confirmed: [Se92a] J. Reine Angew. Math. 429 (1992), 91–106; [SW92] ibid. 107–113 (zbMATH 0745.46033; Crossref lists
  107–114, presumably counting a final page); [Kri06] J. Stat. Phys. 124 (2006), no. 6, 1399–1423; [NSV08] Comm. Math. Phys. 284
  (2008), no. 3, 833–865; [FH99] J. Phys. A 32 (1999), no. 16, 2961–2981; [Nis10] IMRN 2010, no. 15, 2925–2946; [ST05] Israel
  J. Math. 147 (2005), 371–379; [So00] Math. Res. Lett. 7 (2000), no. 4, 371–381; [ST04] Israel J. Math. 144 (2004), 125–149;
  [HKPV09] AMS Univ. Lecture Ser. 51 (2009).
- Every item could be confirmed.

## Duty 4 — Novelty
The paper uses only "As far as we can tell" and "appear to be new"; the tools are called standard and the interpolation theorem
is attributed. This matches `audit_hostile.md` §6 (NEW AS FAR AS WE CAN TELL, with the r⁴ qualification). My independent re-read
of GN19 found an item that `audit_hostile.md` §6 and `NOTE.md` §3 ("only conditional deviation inequalities") missed.

In §8.5 of the arXiv version, GN19 writes: "The following bound can be derived from our proof of Theorem [8]",
P(|n(φ;r) − (r²/π)∫φ dm| ≥ λ) ≤ exp(−Cλ²/‖∇φ‖²_{L²} + O(r² log² r)), λ > 0, for φ ∈ C²₀. This has two consequences:
- It is an unconditional deviation estimate for smooth statistics in the range t ≳ r (non-trivial for t ≫ r² log r). So "It was
  the only unconditional estimate in the range t ≳ r that we found" and "we found no unconditional large or huge deviation result
  ... other than Sodin's estimate" are inaccurate.
- At λ = cr² it gives −log P ≥ Cc²r⁴/‖∇h‖₂² − O(r² log² r), i.e. the upper bound for the probabilities of order e^{−c′r⁴} in
  the regime of Thm 1.2(b). So "we found no explicit statement for smooth h" is inaccurate.

What is not affected. The remark is unproved, its exponent is quadratic in λ, and it gives no lower bound for the probabilities.
It is consistent with the paper: for λ ≪ r² its exponent is far below 4r²λ/A_±. Theorems 1.1, 1.2(a), 1.3 and Corollary 1.4, the
lower bound in 1.2(b) and the constants (4/A_± ± δ)c remain new as far as I can tell. After R1 the novelty paragraph is
accurate.

## Duty 5 — Numerics
- `code/check_constants.py` (0.6 s) and `code/gram_eigs.py` (12 s) were rerun single-threaded in `/tmp/audit2_code`. Both
  outputs are byte-identical to the committed `check_constants.txt` and `gram_eigs.txt`; 31/31 checks pass.
- Every entry of Table 1 (7 rows × 7 columns, including 1 − ε_L) agrees with `gram_eigs.txt` after rounding. The entries
  "< 10^{-14}" correspond to computed values −5.3e−16 and −2.1e−15 (rounding level). The §6 text agrees with the output: local
  exponent 1.942 between n = 30 and 40 at L² = π; limit ≈ 0.032 at L² = 3.17 versus 1 − ε_L = 0.0022; translation check equal to
  14 digits (0.16736382268218 twice).
- Constants checked by hand, independently of the script: ε_L at 3.17, 1.41344² − 1 < 0.9979, 4.0445, ε₃ ≤ 0.045,
  2/(1 − 0.045) ≤ 2.1, π²/24 ≤ 0.42, 0.7498 ≤ 0.75, 144/4.05 ≥ 35.5, 10.4·3.36 = 34.944, 2 log(144/1.68²) = 7.86 < 9, 27/8,
  2√2.125 = 2.9155, (3/2)log 2 + γ/2 = 1.3283, log 2 + γ/2 = 0.9818, 0.99·4π = 12.44, e^{−9/8} = 0.325, 4√2 ≤ 6,
  2.68 + log 2 = 3.373, 64π/9 = 22.34, π⁴e^{0.2}/24 = 4.957, f(0.1) = 0.09878, min f′ = 0.961, 8/0.98779² = 8.199, and
  3.36·9 = 30.24. All correct.
- Minor (O6): `check_constants.py` mixes 30-digit and double-precision arithmetic, while §6 says "with 30-digit arithmetic". The
  check labelled "Remark 1.5 / Cor. 3.6" is `check(..., True, ...)`, so it always passes.

## Duty 6 — Build, PDF, metadata, names
- Scratch copy `/tmp/audit2_build`, three `pdflatex -interaction=nonstopmode` passes: exit code 0 each time. `main.log` contains
  no warning, no undefined reference or citation, and no overfull or underfull box (the only match of "warning" is a package
  banner). 16 pages.
- Committed PDF versus my rebuild: same size (504077 bytes) and identical `pdftotext -layout` output. The files differ in 68
  bytes, all inside `/CreationDate`, `/ModDate` and the trailer `/ID`. So the committed PDF matches the source.
- `pdfinfo`: Title as in the paper; Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no affiliation, address or e-mail.
- The required acknowledgment line (verbatim as specified in the task) is the last line before `\begin{thebibliography}`, under
  `\subsection*{Acknowledgments}`. A case-insensitive search of `main.tex`, `STATUS.md`, `code/*` and the PDF text for company,
  lab, product and agent names finds no other occurrence (`STATUS.md` only mentions that the required line exists).

## Duty 7 — Writing quality
The paper is written in precise, plain mathematical English. Statements carry full quantifiers and explicit constants. The
dependence on the Seip–Wallstén theorem and on Krishnapur's theorem is flagged where it is used. Proofs are complete and
readable, and the numerics section says that no proof depends on it. Apart from R1 (literature) and R3 (one numerical sentence)
I found no overclaiming. Small wording points are listed as O1–O8.

## Required changes (exact replacement text)
All R and O replacements below were test-applied to a scratch copy (`/tmp/audit2_rtest`). Each old string occurs exactly once in
`main.tex`. Three pdflatex passes of the revised copy give no warning, no undefined reference and no overfull or underfull box,
and the paper is still 16 pages.

**R1 (§1.3: an unconditional bound in [GN19] is not mentioned; three places).**
(a) Paragraph "An Offord-type estimate", last sentence. Replace
`It was the only unconditional estimate in the range $t\gtrsim r$ that we found.`
by
`Apart from the remark of Ghosh and Nishry quoted in the next paragraph, it was the only unconditional estimate in the range $t\gtrsim r$ that we found.`

(b) Paragraph "Conditional deviation inequalities". Replace
`These bounds are conditional, are non-trivial only for $\lambda\gg r\log r$, and do not cover $p=1$; no lower bounds are given.`
by
`These bounds are conditional, are non-trivial only for $\lambda\gg r\log r$, and do not cover $p=1$; no lower bounds are given. In their concluding discussion \cite[\S8.5]{GN19} they also state, without proof, that their argument gives the unconditional bound $\Prob\{|\nbar(r,\varphi)|\ge\lambda\}\le\exp(-C\lambda^2/\|\nabla\varphi\|_{L^2}^2+O(r^2\log^2r))$ for $\varphi\in C^2_0$ and $\lambda>0$. For $\lambda=cr^2$, that is, $t=cr^3$, this is an upper bound of order $\exp(-Cc^2r^4/\|\nabla h\|_{L^2}^2)$ for the probabilities in Theorem~\ref{thm:huge}(b).`
and, in the same paragraph, replace
`(Theorem numbers of \cite{GN19} refer to the arXiv version.)`
by
`(Theorem and section numbers of \cite{GN19} refer to the arXiv version.)`

(c) Paragraph "What is new". Replace
`we found no unconditional large or huge deviation result for smooth linear statistics of the zeros of the Gaussian entire function other than Sodin's estimate above.`
by
`the only unconditional large or huge deviation results for smooth linear statistics of the zeros of the Gaussian entire function that we found are Sodin's estimate and the remark of Ghosh and Nishry above, both of which are upper bounds for the probabilities.`
and replace
`The order $r^4$ at $t=cr^3$ (Theorem~\ref{thm:huge}(b)) is in the spirit of the known macroscopic results for $n(r)$ \cite{ST05,GN19}, although we found no explicit statement for smooth $h$; the constants $(4/A_\pm\pm\delta)c$ appear to be new.`
by
`The order $r^4$ at $t=cr^3$ (Theorem~\ref{thm:huge}(b)) is in the spirit of the known macroscopic results for $n(r)$ \cite{ST05,GN19}, and for smooth $h$ an upper bound of this order for the probabilities is stated, without proof, in \cite[\S8.5]{GN19}; the matching lower bound for the probabilities and the constants $(4/A_\pm\pm\delta)c$ appear to be new.`
(Correspondingly, item 6 of the "beyond" list in `STATUS.md` should mention GN19 §8.5.)

**R2 (Lemma 3.4(b): the density hypothesis must be checked with a compact I, as in the definition of D⁺ after Theorem 3.3).**
Replace
`It is uniformly discrete, and a translate of the square $[0,\rho)^2$ contains at most $(\rho/L+1)^2$ points of $\Gamma$, so $D^+(\Gamma)\le1/L^2<1/\pi$.`
by
`It is uniformly discrete, and, taking $I=[0,1]^2$, a translate of $\rho I=[0,\rho]^2$ contains at most $(\rho/L+1)^2$ points of $\Gamma$, so $D^+(\Gamma)\le1/L^2<1/\pi$.`
(A closed interval of length ρ contains at most ⌊ρ/L⌋ + 1 ≤ ρ/L + 1 points of LZ, so the bound is unchanged.)

**R3 (§6: the Gershgorin threshold sentence is false for 3.1662866 < L² < 3.1663, and the threshold comes from the formula for
ε_L, not from the eigenvalue computation).** Replace
`This is consistent with Theorem~\ref{thm:seip}, by which lattices of covolume $L^2$ are sets of interpolation exactly when $L^2>\pi$, and it shows that Gershgorin's theorem alone cannot reach covolumes below $3.1663$.`
by
`This is consistent with Theorem~\ref{thm:seip}, by which lattices of covolume $L^2$ are sets of interpolation exactly when $L^2>\pi$. The Gershgorin bound $1-\eps_L$ of Lemma~\ref{lem:gram}(a) is positive if and only if $L^2>3.1662866\ldots$, so Gershgorin's theorem alone gives no lower bound at or below this covolume.`
(Check: ε_L = 1.0000039 at L² = 3.16628, 0.9999979 at 3.16629, 0.9999919 at 3.1663; 30-digit computation.)

## Optional changes
- **O1** (§1.1). Replace `Right after the theorem, Nazarov and Sodin write` by `A few lines after the theorem, Nazarov and Sodin write`.
- **O2** (Remark 1.5; Theorem 1.3(a) is not a lower bound for −log P). Replace
  `The interpolation theorem is used exactly for the sharp constant $4/A_\pm$ in the lower bounds for $-\log\Prob$: in the lower bound for $c_\pm(\kappa)/\kappa$ in Theorem~\ref{thm:large}(c), in the lower bounds in Theorem~\ref{thm:huge}(a),(b), and in Theorem~\ref{thm:cgf}(a).`
  by
  `The interpolation theorem is used only for the sharp constant $4/A_\pm$: in the lower bound for $c_\pm(\kappa)/\kappa$ in Theorem~\ref{thm:large}(c), in the lower bounds for $-\log\Prob$ in Theorem~\ref{thm:huge}(a),(b), and for the full range $0<\theta<4/A_+$ in Theorem~\ref{thm:cgf}(a).`
- **O3** (abstract; the non-sharp bounds use only Gershgorin). Replace
  `The upper bounds for the probabilities come from Jensen's inequality over a cell of a lattice of covolume slightly larger than $\pi$, combined with the theorem of Seip and Wallst\'en on sets of interpolation for the Fock space.`
  by
  `The upper bounds for the probabilities come from Jensen's inequality over a cell of a lattice; for the sharp constants the covolume of the lattice is taken slightly larger than $\pi$, which is possible by the theorem of Seip and Wallst\'en on sets of interpolation for the Fock space.`
- **O4** (Remark 3.8). Replace `which gives the bound with $c'=\pi/(3.36R_0^2G^2C_1)$.` by
  `which gives the bound with $c'=\pi/(3.36R_0^2G^2C_1)$ in this case.` After the displayed chain of the second case (ending
  `\cdot\frac{t^2}{\log(er/t)}$.`), add:
  `So the remark holds with $c'=\min\{\pi/(3.36R_0^2G^2C_1),\,\pi\lambda_*^2/(30.24R_0^2G^2)\}$, the constant $c_h$ of \S\ref{sec:proof-large}.`
- **O5** (§1.4). Replace
  `the function $u$ is at most $-s+O(1)$ on average over the disc $D(rw_0,\eta r)$, while`
  by
  `the average of $u$ over the disc $D(rw_0,\eta r)$ is at most $-s+O(1)$ with conditional probability at least $3/4$, while`.
- **O6** (§6 and code). Replace `verifies with $30$-digit arithmetic the numerical constants used in the proofs.` by
  `verifies the numerical constants used in the proofs, partly in $30$-digit arithmetic and partly in double precision.` In
  `check_constants.py`, replace the always-true check "Remark 1.5 / Cor. 3.6" by a real one (e.g. `math.pi / 3.17 >= 0.991`) or
  print it as information only.
- **O7** (Problem 7.3, consistent with R1). Replace
  `For $t=cr^3$ with large $c$ we only know that the order is at least $r^4$ (Corollary~\ref{cor:sharp});`
  by
  `For $t=cr^3$ with large $c$ we only know that $-\log\Prob$ is at least of order $cr^4$ (Corollary~\ref{cor:sharp}), and at least of order $c^2r^4$ if one uses the remark in \cite[\S8.5]{GN19}, which is stated there without proof;`
- **O8** (Remark 5.1). Replace `So the linear law of Theorem~\ref{thm:huge}(a) fails for $t=r^{1+\beta}$, $\beta>2$.` by
  `So the linear law of Theorem~\ref{thm:huge}(a) does not extend to $t=r^{1+\beta}$, $\beta>2$.`

VERDICT: PASS WITH MINOR REVISIONS — required R1 (mention the unconditional bound of [GN19, §8.5] and correct the three novelty
sentences of §1.3), R2 (closed square [0,ρ]² in Lemma 3.4(b)), R3 (exact Gershgorin threshold sentence in §6); optional O1–O8.

## Re-review (round 1)
Checked 2026-12-07, 19:06–19:10 UTC. Inputs: `REVISIONS.md` (Round 1); the pre-round source `/tmp/gd_before_rev.tex` (md5
55084d3c5b3480d07de07b2d683b2145, the version audited above); the new `main.tex` (md5 f81b998390fdf66ea031b1971e4ecbe0) and
`main.pdf` (md5 48053ab65985d50d79e9817c9150e933). All three hashes were confirmed. `AUDIT_paper_1.md` was not read.

**Diff.** 16 lines changed, each a one-line replacement. Nothing else changed: theorem statements, proofs (apart from notation in
Lemma 3.4(b)), the acknowledgment block and the bibliography are untouched.

**1. [GN19, §8.5] (my R1 merged with auditor 1's R5).** All inequality directions are correct.
- Offord paragraph (l. 177). "Non-trivial only for t ≫ r² log r" is right: λ² must dominate r² log² r, so λ ≫ r log r, and
  t = rλ.
- Conditional-bounds paragraph (l. 183).
  - P{|n̄(r,φ)| ≥ λ} ≤ exp(−Cλ²/‖∇φ‖²_{L²} + O(r² log² r)) is exactly the GN19 statement (source lines 2875–2877).
  - "Can be derived from their proof of [GN19, Theorem 8]" is correct. The source says "from our proof of Theorem
    \ref{thm:devs_in_emp_meas}", and under the global `thm` counter that label is Theorem 8 (Theorems 1–9 mapped to labels).
  - "It gives no lower bounds" is correct.
  - At λ = cr²: P{±r n̄ > cr³} ≤ P{|n̄| ≥ cr²} ≤ exp(−Cc²r⁴/‖∇h‖² + O(r² log² r)), an upper bound of the stated order.
- "What is new" (l. 187).
  - "The latter is weaker than Corollary 3.6 for t ≪ r³" is correct. Corollary 3.6 gives −log P_± ≥ (4/A_± − δ)r²λ, the GN19
    bound gives −log P_± ≥ Cλ²/‖∇h‖² − O(r² log² r), and Cλ² ≪ r²λ when λ = t/r ≪ r².
  - The second sentence ("follows from the bound stated in [GN19, §8.5]") is correct; "without proof" is said in the paragraph
    above.
- §5.5 (l. 707).
  - −log P_± ≥ Cλ²/‖∇h‖² − O(r² log² r) is the correct consequence. It exceeds the linear bound (4/A_± − δ)r²λ when λ ≫ r², so
    "This is not sharp there" is supported.
  - The Krishnapur remark stays marked as relying on [Kri06] ("which we have not re-proved").
  - `\S\ref{sec:known}` resolves to §1.3.
- Problem 7.3 (l. 743). "At least of order cr⁴ (Corollary 3.6), and at least of order c²r⁴ if one uses the remark in
  [GN19, §8.5], which is stated there without proof" has the correct direction. "For t ≫ r³, [GN19, §8.5] and Remark 5.1 give
  upper bounds for the probabilities" is correct.

**2. Lemma 3.4(b).**
- My R2 appears verbatim (l. 354).
- Auditor 1's rename is consistent: w_M → w_N and C^M → C^N (l. 350, 362). M now denotes only the open-mapping constant
  (c_L := M^{−2}).

**3. §6 (l. 730).** The threshold 3.1662866… is correct (30-digit computation, main audit). The added "for the square lattices
LZ²" and "no uniform positive lower bound" are correct and more precise than my R3.

**4. Krishnapur's γ → τ (l. 185, 710) and Problem 7.2 (l. 739).**
- The rename is complete: no Krishnapur γ is left, and τ is not used elsewhere. The statement is otherwise unchanged.
- Problem 7.2: L(κ)² = max{9, 2 log(144R₀⁴G²/κ²)} = 4 log(1/κ) + O(1), so L(κ)² ~ 4 log(1/κ) is correct (the old
  L ≈ √(2 log(1/κ)) was off by a factor √2).

**5. Optional edits.** All correct:
- abstract, "Moreover" (l. 61);
- Remark 1.5, "4π/(3.17A_±) ≥ 0.991·4/A_±" (π/3.17 = 0.99104), and my O2 verbatim (l. 162);
- my O1 (l. 95), O5 (l. 194) and O8 (l. 710) verbatim;
- §1.3, "except for the crude consequence of [Kri06] in Remark 5.1" (l. 185).

**Build and metadata.**
- Three pdflatex passes in `/tmp/audit2_rr/build`: exit code 0. The log has no warning (only package banners), no undefined
  reference and no overfull or underfull box. 17 pages.
- Committed PDF versus rebuild: same size (506432 bytes) and identical `pdftotext -layout` output. The 70 differing bytes are all
  in `/CreationDate`, `/ModDate` and `/ID`, so the committed PDF matches the source.
- `pdfinfo`: Title unchanged; Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- The `\author` line is unchanged. The acknowledgment block (the required line, a blank line, `\begin{thebibliography}`) is
  identical to the pre-round source. The inserted text contains no company or product name.

Optional, cosmetic: the paragraph header "Conditional deviation inequalities." (l. 179) now also covers the unconditional bound of
[GN19, §8.5]; it could read "Deviation inequalities of Ghosh and Nishry."

VERDICT (round 1): PASS.
