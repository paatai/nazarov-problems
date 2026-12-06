# VERDICT: PASS WITH MINOR REVISIONS

Audit of `paper/chemotaxis-bound/main.tex` ("On γ-uniform L^∞ bounds for a Fokker–Planck flow arising in chemotaxis-enhanced reactions"), Auditor #2. This audit is independent: `AUDIT_paper_1.md` and `/workspace/targets/` were not consulted. Sources used: the paper, the survey TeX `/workspace/data/src/P126/main.tex` (KNRY), arXiv:2004.06441v1 for page numbers, the cited literature, and my own computations.

The mathematics is correct. Every proof was checked line by line and every numerical constant recomputed (mpmath, 30 digits); no gap or wrong constant was found. Theorem A refutes exactly the bound conjectured in KNRY Remark 6.3, with the same setting, norms, time range and data class. Citations are accurate, the writing rules are satisfied, and the paper compiles cleanly. My own Fokker–Planck solver, written from scratch, reproduces the paper's peak values to within 0.15% and its other numerical claims, with the exceptions listed below. None of the revisions affects a theorem.

## Required minor revisions

1. **The abstract overstates Theorem D.** "For radial data we also prove the lower bound τ_C ≳ L²/γ" holds only under the hypothesis of Theorem D(i), εM₀L² < 4π(ω+4)γe^{γ/8}. Without it, Theorem D(ii) gives only τ_C > L²/(16(ω+4)Λ) with Λ = max{γ, 8 log⁺(εM₀L²)}. Add the qualifier, e.g. "when εM₀L² ≲ γe^{γ/8}".
2. **The caption of Table 2 states the wrong time range.** The caption says sup_{t≥T/2}, but the entries were computed over a finite window.
   - For (γ,T) = (10⁵,1) the paper's δ=0.3 entry is 0.6145. The supremum over t ≥ T/2 is the equilibrium value 0.6295 (exact value 0.62953); my run reaches 0.62945 by t = T+30s_T and 0.62953 by T+150s_T.
   - Both δ=0.3 entries at T=1 are reproduced only if the supremum is taken over T/2 ≤ t ≤ T+10s_T. With that window I get 0.6144 at γ=10⁴ (paper 0.6144) and 0.6152 at γ=10⁵ (paper 0.6145). At γ=10⁵ the running supremum first reaches 0.6145 at about t = T+10s_T.
   - Fix: state the window in the caption, or recompute over t ≥ T/2. Item (f) of Section 8 ("stays at the equilibrium level, 0.614–0.630") remains true either way, since the δ=0.3 values never exceed equilibrium.
3. **Section 8, item (d), overstates the peak time.** "In all runs … at a time t ≈ T+(0.25–1)s_T" does not hold for every run. In my runs the ring-data peak occurs at τ = (t−T)/s_T ≈ 1.63 for γ=10³ (a flat maximum), 1.18 for γ=3·10³ and 1.94 for (γ,T) = (10⁵,16). Inside the stated range are 1.00 (γ=10⁴), 0.88 (γ=10⁵, T=1) and point data (0.36 at γ=10³, 0.33 at γ=10⁴). Widen the range to about (0.25–2)s_T or qualify the claim. The radius claim r ∈ [0.707, 0.711] is confirmed.
4. **A sentence in Section 9.1 is ambiguous.** After Conjecture 9.1, "Theorem A gives the lower bounds up to constants and, for general data, the factor log γ" reads as if Theorem A supplied the log γ factor. Write "… up to constants and, for general data, up to the factor log γ".
5. **Notation clash for y₀.** y₀ is the point (R₀,0) in the proof of Theorem A (Section 5) but the squared-Bessel starting value ("from y₀ has the law of y₀/(2Γ)") in the description of solver (I) in Section 8. Rename one of them, e.g. use ℓ²/2 in Section 8.
6. **Misplaced citation of KNRY (5.4).** In §1.3, "[KNRY, (5.4)]" follows the definition of f̄. In KNRY, f̄ is defined in the unnumbered display before (5.4), and (5.4) defines Z (and W). Move the citation to follow Z(t).
7. **The far-field mesh of solver (II) needs clarifying.** Section 8 gives a "far-field mesh width γ^{-1/2} or 2γ^{-1/2}" and claims agreement with solver (I) to 0.1%. With the same type of flux on a uniform-in-r far-field mesh, my γ=10⁴ ring peak at T=1 depends on the far-field width h = c·γ^{-1/2} as follows (converged value 0.8843):

   | c | 2 | 1 | 0.5 | 0.25 | 0.125 |
   |---|---|---|---|---|---|
   | peak | 0.87236 | 0.88112 | 0.88351 | 0.88410 | 0.88425 |

   So width γ^{-1/2} gives a peak 0.36% low and 2γ^{-1/2} gives one 1.35% low. The cause is numerical diffusion accumulated during the long inward transit: the arrival variance is inflated by about γh²/(48T) relative to the true variance. The paper's (II) values agree with converged values to about 0.03%, so the description is presumably incomplete (for example, the mesh may be in r² or graded, or the values extrapolated). Specify it for reproducibility.

### Optional
- Lemma 3.1: the variance inequality is in fact an equality. Optional stopping plus the scale function y^{γ/8} of the squared Bessel process give E Z²_{τ₁∧S_N} → 1. My first-passage computation gives Var τ₁ / exact value = 1.0001 at γ=10³ and 1.0002 at γ=10⁴; the inequality is all the proof needs.
- Proposition C: the proof gives 35.6, so the statement could say 36 instead of 40.
- Item (e) quotes the solver (I) ring peak at (γ,T) = (10⁵,4) as 0.8442. Table 2 has 0.8449 and I get 0.8454. The 0.14% spread is immaterial.
- The RY citations are chapter-level (Ch. II §3, Ch. V, Ch. IX). Precise statement numbers would help readers. A 1967 correction to [Mo] exists (CPAM 20, 231–236); citing it is optional, since [Mo] appears only as a comparison.

---

## 1. Proofs checked line by line, with constants recomputed

| Result | Status | Notes |
|---|---|---|
| (5)–(8): H′, b and the drift bounds | ✓ | \|H″\| ≤ γ and \|H′\|/r ≤ γ/4, so ∇H is γ-Lipschitz. (r²−r₁²)/(2r) ≥ (r−r₁)(1+r₁)/2 on [r₁,1]. 2rH′ = −γ/2 for r ≥ 1. |
| Lemma 2.1 (a)–(f) | ✓ | Pathwise uniqueness from the Lipschitz drift. Girsanov with Novikov (bounded drift) gives absolute continuity. Itô's formula gives the weak equation; uniqueness by BKRS Ch. 9. Lower semicontinuity: synchronous coupling, Gronwall e^{γt}, Fatou. Non-hitting of 0: planar BM inside B_{r₁} plus the strong Markov property. Δ\|x\| = 1/\|x\| and Δ\|x\|² = 4 give the three SDEs; β and β′ are independent by Lévy's characterization. |
| Lemma 2.2 | ✓ | (b) via the reflection principle: 4P(β_s ≥ x/2) ≤ 2e^{−x²/(8s)}. (c) e^{μ(√2β_v−μv)} = e^{θβ_v−θ²v/2} with θ = √2μ is a martingale; optional stopping. |
| Lemma 3.1 | ✓ | d(Z²) = (16−γ)Z dt + 2Z dM and d log Z = −(γ/2)Z^{-1}dt + 2√2R^{-1}dβ verified. Localization, monotone convergence, L²-bounded martingale. γ−16 = 2(ν−4). E∫R^{-2} = (2/γ) log s₀. Itô isometry gives E(ΔΘ)² = (4/γ) log s₀. |
| Lemma 4.1 (a)–(c) | ✓ | (1+r₁)/4 = 0.42678 > 0.4267. On [1,2], b ≤ 1/2 − γ/8 ≤ √2 − 0.4267γρ₊ because 0.4267ρ₊ ≤ 0.1238 < 1/8. Cases (i)–(iii) exhaust E. (ii) 1−r₁ = 0.29289 ≤ μs/2, and μ²s/16 ≥ 0.0375μ. (iii) last exit time g, time-reversed BM, Lemma 2.2(c). (b) last exit before the first hit. (c) Itô isometry and Chebyshev. |
| Theorem A | ✓ | Constants below. Strong Markov property at τ₁ with G ∈ F_{τ₁}. The lower-semicontinuity and rotation steps (Step 5) are correct. |
| Corollary B | ✓ | (4.5·10⁻⁴)^{-2} = 4.938·10⁶ and (4.9·10⁻³)^{-4} = 1.7347·10⁹, matching the stated 4.94·10⁶ and 1.74·10⁹. The logic of (b) is correct. |
| Remark 5.1 | ✓ | (R₀−1/2)² ≥ 0.4γT. ‖ρ₀‖_∞ ≥ 4/π on a disk of radius ≤ 1/2. Z^σ ≤ σ‖ρ₀‖₁² since H(0) > 0. |
| Remark 5.2 | ✓ | I₁ ≤ \|B_{r₁}\|K*²‖ρ₀‖₁²e^{−H(0)}, and log(π/2·(4.5·10⁻⁴)²) = −14.961 ≥ −15. |
| Proposition C | ✓ | max\|p′\| = 2/0.48 = 4.1667 ≤ 4.2 and max\|p″\| = 4/0.48² = 17.361 ≤ 17.5 (mollification preserves the bounds). \|Δψ\| ≤ 25.9/δ². sup_u G = 1/(πe\|z\|²) and sup_u \|∇G\| = 8/(πe²\|z\|³). Duhamel formula and integration by parts verified, signs included. Total 1/(2π) + 537.6/(πe²) + 104/(πe) = 35.4966 ≤ 35.6. |
| (S1)–(S4), Lemma 7.1 | ✓ | KNRY Theorem 3.3 with m = 2 > d/2, and KNRY (3.5). The drift bound from KNRY (4.2) gives x·∇Φ ≥ −γω/2. The truncation argument is valid. ∂_sφ + Δφ + ∇Φ·∇φ ≤ 4λ(λ\|x\|²−Λ)φ, with tail ≤ 4Λ²L^{-2}e^{−Λ}. Λ²/(4κ) ≤ Λ/16 and Λe^{−3Λ/4} ≤ 4/(3e). |
| Theorem D, Corollary E | ✓ | (i): Λ = γ. (ii): e^{Λ/8} ≥ max{1, εM₀L²}. The L²/(1024 log) remark holds since ω+4 ≤ 8. 16·5.0816 = 81.31 < 82. The example satisfies (1.5) and (1.6), and log γ ≤ L²/γ. |
| Remark 7.2 | ✓ | Both cases give x·∇Φ ≥ −2R_η²γ. Replacing ω by 4R_η² gives 64(R_η²+1) and 16π(R_η²+1). |
| §9.1 heuristics | ✓ | max F = 1.021137 at τ = 0.76495, so c_rad = 0.0771030. The point asymptotic constant 1/(16π^{3/2}) = 0.0112242 was re-derived from the log-divergent integral, with s_T/(r₁²V/2) ~ γ^{1/2}T/log. |

**Constants in the proof of Theorem A (γ = 10⁸, T = 1 is the extreme case):**

| Stated | Recomputed |
|---|---|
| √w ≤ 0.034642 | 0.0346410 |
| ρ₋ ≤ 0.2426, r₁−ρ₋ ≥ 0.4646 | 0.242487, 0.464620 |
| a+α ≤ 0.278 | 0.277128 |
| γ√w ≥ 3.46·10⁶; μ ≥ 1.47·10⁶ | 3.4641·10⁶; 1.4778·10⁶ |
| 0.6/μ ≤ 1.41/(γ√w) | 0.6/0.4266 = 1.40647 |
| γw^{3/2} ≥ 4150 | 4156.9 |
| μρ₊/2 ≥ 0.2133γw ≥ 2.5·10⁴ | 25596 |
| 1/(16s) ≥ 57 | 57.87 |
| variance factor ≤ 8.000002 | 8.0000016 |
| (P1) < 0.34723 | 0.3472223 |
| (P2) < 5.91·10⁻⁴ | 5.90918·10⁻⁴ (tight but true) |
| P(G) ≥ 0.6521 | 0.652179 |
| 2e^{−49/14.4} ≤ 0.066563 | 0.0665614 |
| 1.8/(49·0.4646²) ≤ 0.170186 | 0.1701837 |
| sum ≤ 0.23675 | 0.2367451 |
| 0.6521·0.76325 ≥ 0.4977 | 0.497715 |
| (1−0.34723)(1−0.06657) ≥ 0.6093 | 0.609315 |
| \|D\| ≤ 1086.2·Tγ^{-1/2} | 64√2·12 = 1086.116 |
| \|D_rad\| ≤ 123.13·T^{1/2}γ^{-1/4} | 8√2π√12 = 123.1248 |
| 0.4970/1086.2 ≥ 4.5·10⁻⁴ | 4.5756·10⁻⁴ |
| 0.6086/123.13 ≥ 4.9·10⁻³ | 4.9427·10⁻³ |

The monotonicity claims used in (P2) hold: T⁻¹ log(γT/2) is decreasing because log(γT/2) > 1, and γ^{-1/2} log(γ/2) is decreasing because log(γ/2) > 2. Also s₀ < 1+νT ≤ γT/2.

## 2. Match with KNRY Remark 6.3 and the other quotations

- **Verbatim.** The quotation of Remark 6.3 matches the survey TeX (lines 2439–2462) word for word, including the displayed formulas and "We can not show this …". The same holds for the quotations of Theorem 1.1, the p. 5 notation sentence and the "We believe …" passage, (4.11), (5.1), (5.2), Theorem 3.1/(3.2), Theorem 6.2/(6.15), (6.8), and the p. 6 non-radial passage. The footnote's report of "H(x) ≈ −(γπ/2) log|x|" (p. 6) is accurate; the survey indeed has this inconsistency with (4.11) and (4.2).
- **Page and equation numbers.** All checked against arXiv v1: Theorem 1.1 and the half-time definition (p. 5), the footnote (p. 6), Theorem 3.1 (p. 11), Theorem 3.3 (p. 12), (4.11) (p. 16), (5.1) (p. 17), (5.2) (p. 18), (6.8) (p. 30), Theorem 6.2 (p. 31), and Remark 6.3 (pp. 32–33). Also (1.4)–(1.7), (3.1), (3.5), (4.2), (4.10), Proposition 4.3, (5.3), (5.8), (6.9) and (6.14), Section 7, and t₁₃. KNRY does say its proof of Theorem 3.1 is "very close to" / "almost identical to" [CL, Theorem 5]. "Z₁, Z₂ = Q₁, Q₂ of (6.8)–(6.9)" is the correct identification.
- **Setting.** Both concern the planar flow (5.1) with H from (4.11), f = ρe^{−H} solving (5.3), and times t ≥ 1. Theorem A treats each fixed T ∈ [1, 10⁻⁴γ^{1/2}], which suffices to refute a bound claimed for all t ≥ 1.
- **Norms.** ‖f(t)e^H‖_∞ = ‖ρ(t)‖_∞ and ‖f₀e^H‖₁ = ‖ρ₀‖₁. Theorem A bounds ‖P_Tρ₀‖_∞ from below for probability densities ρ₀, which is exactly the inequality the remark proposes, with C independent of γ.
- **Class of data.** The counterexamples, for instance normalized indicators of B_δ(y₀) or of a thin annulus, are bounded, compactly supported and nonnegative. Radial ones exist for (ii). They therefore lie in L¹∩L^∞ as in (Q), and f₀ ∈ L^∞ ∩ L²(e^H) as in Theorem 6.2. The refutation applies within KNRY's own class.
- **Consequences.** Remark 5.1 correctly explains why there is no contradiction with Theorem 6.2. Remark 5.2 correctly shows that the route of Remark 6.3 can at best halve the log γ coefficient.

## 3. Citations

The bibliographic data were checked with Crossref and the publisher records:
- **[KNRY]** JEMS 25 (2023), no. 7, 2641–2696 (DOI 10.4171/JEMS/1247; Crossref's "issued" date of 2022 is the online date); arXiv:2004.06441.
- **[CL]** Duke Math. J. 81 (1995), no. 1, 135–157.
- **[GJY]** Bernoulli 9 (2003), no. 2, 313–349.
- **[KR1]** CPDE 37 (2012), no. 2, 298–318.
- **[KR2]** J. Math. Phys. 53 (2012), no. 11, article 115609.
- **[Mo]** CPAM 17 (1964), 101–134.
- **[BKRS]** AMS Surveys and Monographs 207 (2015). Its Chapter 9, "Uniqueness of solutions to Fokker–Planck–Kolmogorov equations", supports the use in Lemma 2.1(b).
- **[RY]** 3rd ed., Grundlehren 293, 1999. The cited chapters fit their uses: Ch. II §3 exponential martingales and hitting times, Ch. V planar BM, Ch. IX SDEs.

The squared-Bessel facts attributed to [GJY] are correct: |X|²/2 is BESQ of dimension 2−γ/4, and its hitting time of 0 is distributed as y/(2·Gamma(γ/8)). [KR1] and [KR2] are cited as earlier work, as in KNRY. No citation is missing or misattributed.

## 4. Writing rules

- **Author.** `\author{Paata Ivanisvili}` is the only author, and the PDF Author field reads Paata Ivanisvili. The Creator and Producer fields are empty (`pdfcreator={}`, `pdfproducer={}`, `\pdfsuppressptexinfo=-1`).
- **Company names.** A search of the source and of the PDF text finds them only in the final acknowledgment line (l. 612), which reads exactly "This work was done with Grok Bot and Cursor agents." The publisher of [RY] is omitted. The "American Mathematical Society" in [BKRS] is a learned society, not a company. No software or vendor names appear.

**PASS.**

## 5. Compilation

`cp -r` to a private /tmp directory, then `latexmk -pdf`: exit code 0, no LaTeX warnings, no overfull or underfull boxes, no undefined references. The result has 13 pages, and its `pdftotext` output is identical to that of the shipped `main.pdf`. **PASS.**

## 6. Independent numerical simulation (evidence only)

**Method.** I wrote the solver from scratch without using the authors' code. It is a finite-volume scheme in r for (5.1) with angular Fourier modes k (k = 0 for ring data):
- **Fluxes.** Scharfetter–Gummel (exponentially fitted) fluxes with B(x) = x/(eˣ−1), so that e^H is an exact discrete equilibrium.
- **Time stepping.** BDF2 with constant step dt = s_T/nt, started by 10 backward-Euler substeps. The tridiagonal systems are solved with LAPACK `dgttrf`/`dgttrs`.
- **Mesh.** Graded mesh: at most 2.5·10⁻⁴ at the rim, growing linearly to (1–4)·10⁻³ in the plateau and to c·γ^{-1/2} in the far field, with c ∈ {0.125, 0.25, 0.5}. The domain is [0, ℓ+12] with a no-flux outer boundary.
- **Data.** Unit mass in the cell at ℓ, with ℓ² = 1 + T(γ−8)/2.
- **Point data.** Modes k = 0..K are summed at θ = 0, with K ≈ 10V^{-1/2} at γ=10³ and 7V^{-1/2} at γ=10⁴. Truncation is verified: modes 65–96 at γ=10³ contribute < 10⁻²⁷. I₁ is computed via Parseval.
- **Accuracy.** Mass is conserved to within 3·10⁻¹¹. Peaks are taken over [T−8s_T, T+30s_T] as in the paper.

**Arrival statistics (absorbing boundary at r = 1).** E τ₁ = 0.99998 (γ=10³) and 1.000001 (γ=10⁴), against the exact value 1. Var τ₁ / [4(s₀²−1)/(ν²(ν−4))] = 1.0001 and 1.0002. This confirms Lemma 3.1, with equality, and the synchronous arrival at the heart of the mechanism.

**Peaks at T = 1 (the "eq." column is the exact max e^H/‖e^H‖₁).**

| γ | eq. (paper) | eq. (mine) | paper ring (I)/(II) | my ring | τ_peak | paper point (I)/(II) | my point | e^{H(0)} max I₁, paper → mine |
|---|---|---|---|---|---|---|---|---|
| 400 | 0.5346 | 0.53459 | 0.5347 | 0.53472 | 3.57 | – | – | – |
| 10³ | 0.570 | 0.56968 | 0.5892 / 0.5893 | 0.58924 | 1.63 | 2.770 / 2.768 | 2.7669 → 2.7677 (finer) → 2.7679 (extrapolated); τ = 0.36 | ring 0.047 → 0.0470; point 0.379 → 0.3792 |
| 3·10³ | 0.597 | 0.59692 | – | 0.69862 | 1.18 | 5.152 / 5.150 | – | – |
| 10⁴ | 0.615 | 0.61451 | 0.8842 / 0.8843 | 0.88410 (c=0.25), 0.88425 (c=0.125) | 1.00 | 10.225 / 10.225 | 10.220; τ = 0.33 | ring 0.372 → 0.3717; point 1.95 → 1.953 |
| 10⁵ | 0.630 | 0.62953 | 1.4736 / 1.4738 | 1.47384 (c=0.25), 1.47401 (c=0.5) | 0.88 | 38.02 / – | – | ring 1.87 → 1.870 |

**Dependence on T at γ = 10⁵ (ring).** T = 4: 0.8454 (paper (I) 0.8442, Table 2 0.8449). T = 16: 0.6356 (paper 0.6352, close to equilibrium 0.6295). Every peak radius I recorded lies in [0.7071, 0.7110], at the rim, as claimed.

**Growth.**
- **Ring.** Local exponents 0.1762 (10³→10⁴) and 0.2219 (10⁴→10⁵); the paper gives 0.176 and 0.222. ring/γ^{1/4} = 0.105, 0.088, 0.083, decreasing toward c_rad = 0.0771.
- **Point.** Local exponent 0.568 (10³→10⁴), consistent with the paper's "about 0.57", and point/γ^{1/2} increases (0.0875 → 0.102).
- **Equilibrium.** The transient burst exceeds the γ-free equilibrium level, which is at most 2/π, by a factor of 2.3 for ring data at γ = 10⁵ and 17 for point data at γ = 10⁴. This supports the mechanism of Theorem A and Conjecture 9.1 at moderate γ.

**Table 2 reproduction.** Columns are the global peak, then the supremum over |x| < r₁−δ for δ = 0 / 0.01 / 0.03 / 0.1 / 0.3, computed over T/2 ≤ t ≤ T+10s_T; see revision 2.

| (γ,T) | paper | mine |
|---|---|---|
| (10⁴,1) | 0.8844 / 0.8838 / 0.8650 / 0.8295 / 0.7270 / 0.6144 | 0.8841 / 0.8838 / 0.8652 / 0.8307 / 0.7295 / 0.6144 |
| (10⁵,1) | 1.4746 / 1.4740 / 1.4046 / 1.2822 / 0.9547 / 0.6145 | 1.4740 / 1.4740 / 1.4078 / 1.2819 / 0.9562 / 0.6152 |
| (10⁵,4) | 0.8449 / 0.8449 / 0.8293 / 0.8010 / 0.7179 / 0.6295 | 0.8454 / 0.8454 / 0.8306 / 0.8014 / 0.7187 / 0.6295 (window T+30s_T) |

For δ ≥ 0.01 the differences of up to about 0.3% come from where the cell centres fall relative to r₁−δ in the steep boundary layer; at (10⁵,1) they change by up to 1% between my two meshes. The open-disk supremum (δ = 0) agrees with the global peak to within 0.06%, confirming the paper's 0.1% claim.

**Conclusion of the numerics.** They support all qualitative and quantitative claims of Section 8 except the three presentational points in revisions 2, 3 and 7. As the paper itself says, these computations cannot reach γ ≥ 10⁸ and play no role in the proofs.

## Re-review of the revision

**Final verdict: PASS.** This supersedes the verdict at the top of this file, which applied to the original version. All seven required revisions are correctly made, and the changed passages introduce no error that affects any statement. Every number I re-ran from `code/` reproduces to all printed digits, and the revised paper compiles cleanly. One last-digit inconsistency in Table 2 remains (remark 1 of Section 5 below); fixing it is optional.

**What was reviewed.** I reviewed:
- the revised `main.tex` (644 lines, md5 cd217b8db8b79aa53f00f86ea55e2697), compared word by word with the version audited above;
- `REVISIONS.md`;
- the whole of `code/`: README, both solvers, drivers and outputs.

`AUDIT_paper_1.md` and `/workspace/targets/` were not consulted, including the two `targets/` files that `code/README.txt` names as provenance. The diff shows that no theorem, lemma, proposition, proof or constant changed, so the mathematical verification above stands.

### 1. The seven required revisions

| # | Required change | Revised text and check | Status |
|---|---|---|---|
| 1 | Qualify the Theorem D claim in the abstract | l. 43: "… for the chemotactic half-time when εM₀L² < 20πγe^{γ/8} (in their notation)". Since ω = ‖η‖₁/π ≥ 1, this implies the hypothesis εM₀L² < 4π(ω+4)γe^{γ/8} of Theorem D(i). It is also the paper's own condition (4) (l. 219). | Done, correct |
| 2 | State the true time window of Table 2 | l. 545: supremum over T/2 ≤ t ≤ T+10s_T, with the ratio to the global peak defined. Item (f), l. 565, now reads "does not exceed the equilibrium level … consistent with … Proposition C" and adds the values over T+30s_T and T+100s_T: 0.6294 and 0.6295. My first-audit values were 0.62945 and 0.62953. | Done, correct (see remark 1) |
| 3 | Widen the peak-time range in item (d) | l. 563: τ ∈ [0.2, 0.4] for point data and τ ∈ [0.8, 2] for ring data, with extremes 1.6 (γ = 10³) and 2.0 ((γ,T) = (10⁵,16)), and r ∈ [0.707, 0.712]. I checked every run with γ ≥ 10³ in the output files: ring τ runs from 0.82 to 1.97, point τ from 0.22 to 0.36, and radii from 0.7070 to 0.7112. My own runs (ring 1.63, 1.18, 1.94; point 0.36, 0.33) also fall inside. Excluding γ = 400 is necessary: its ring peak is at τ = 3.51 and its point peak at r = 0.7135. | Done, correct |
| 4 | Section 9.1: "up to the factor log γ" | l. 587, verbatim. | Done |
| 5 | Remove the y₀ notation clash | l. 522: "its hitting time of 0, started from ℓ²/2, has the law of ℓ²/(4Γ)". Rechecked: Y = \|X\|²/2 satisfies dY = (2−γ/4)dt + 2√Y dW, so Y is a squared Bessel process of dimension 2−γ/4, and its hitting time of 0 from y has the law y/(2Γ_{γ/8}). | Done, correct |
| 6 | Move the [KNRY, (5.4)] citation | l. 121: the citation now follows Z(t), and f̄ is defined after it. | Done |
| 7 | Specify the solver (II) far-field mesh | l. 522 now specifies solver (II) completely (Section 2 below). It explains what I observed: the far-field fluxes are central wherever the cell Péclet number is at most 1.8, which removes the numerical diffusion I measured. The paper says that with exponentially fitted fluxes everywhere the peak would be 0.35% and 1.3% low; my own measurement was 0.36% and 1.35%. | Done, correct |

### 2. The new and changed passages

- **Solver (II), l. 522.** Every stated parameter matches the code in `radial_fp.py`, `point_fp.py` and `inside_rim.py`:
  - a disk of radius ℓ+10+4√T with a no-flux boundary;
  - a rim cell width of 0.05γ^{-1/2}, a growth factor of 1.03, and width caps 0.004, 0.002, 0.005 and h_far;
  - central fluxes where r > 3/2 and the jump of log r + H between neighbouring cells is at most 1.8;
  - Alexander's two-stage L-stable SDIRK, with mass conserved to 10⁻¹¹ (the outputs show at most 6.7·10⁻¹²);
  - ⌈7V^{-1/2}⌉ angular modes (⌈6V^{-1/2}⌉ at γ = 3·10⁴), which gives K = 45, 71, 120 and 168, as in the outputs;
  - the per-run time steps, values of h_far, and time windows.

  The accuracy claims agree with `out_mesh_study_II.txt` and `out_mesh_study_1e6_II.txt`:
  - for γ ≤ 10⁵, refinement changes the values by at most 0.014%;
  - h_far = 2γ^{-1/2} lowers them by 0.147% (γ = 10⁴) and 0.210% (γ = 10⁵);
  - at γ = 10⁶, halving h_far raises the value by 0.239% and halving dt lowers it by 0.162%.

  At γ = 10⁶ the reported value therefore relies on two errors partly cancelling, which the paper discloses. A rough extrapolation, assuming second-order convergence in time, gives about 2.536 for the converged solver (II) value, consistent with solver (I)'s 2.5364.
- **Code paragraph, l. 524.** Accurate. `README.txt` maps every number of Sections 8 and 9 to a command and an output file, and every number I spot-checked is where it says. The paragraph contains no names.
- **Table 1.** Every entry equals the corresponding output to the printed digits. Item (a) holds: the largest difference between the two solvers is 0.09%, for point data at γ = 10³ (2.7703 against 2.7678).
- **Table 2.** The caption is correct and the entries equal `out_table2_II.txt`. The one last-digit inconsistency is described in remark 1 of Section 5.
- **Item (f).** Correct. Over the long windows the δ = 0.3 suprema level off at the discrete equilibrium of the scheme. I re-ran it: 0.6145105 and 0.6295303, against the exact values 0.6145069 and 0.6295291. These exceed the exact values by a few 10⁻⁶. The paper's "does not exceed" refers to the Table 2 window and four-digit values, where it is true.
- **Section 9.1 additions, ll. 572–587.** All numbers verified:
  - c_rad = 0.077103 and max F = 1.021137;
  - the ring factors are 1.3589, 1.1468, 1.0748 and 1.0403, printed as 1.36, 1.15, 1.07 and 1.04;
  - the point model exceeds the computed point peaks by 11.1–12.8%;
  - the computed peak divided by γ^{1/2} log γ/(16π^{3/2}) falls monotonically from 1.130 to 0.905.

  I recomputed the point-model maxima with my own code (integration in log u, independent of `model_check.py`): 3.0860, 11.5334, 42.708 and 156.011 at γ = 10³, …, 10⁶, matching to 5 digits. The new sentence saying that the constants of Conjecture 9.1 come from the model alone is accurate, and is the right way to present them.
- **Other edits.** These are accurate and introduce no error:
  - l. 59: the quotations are verbatim "up to punctuation at the end of displayed formulas";
  - l. 193: "conjecturally log γ";
  - l. 572: "captures the trends";
  - l. 602: "grows at least like γ^{1/2}", supported by item (g).

### 3. Re-runs from `code/`

I copied `code/` to `/tmp/audit2_bc8165/rr/code`, deleted the cached `__pycache__` kernels, and ran it with numba 0.68.1, numpy 2.5.5 and scipy 1.18.1. Every value agrees with the shipped output files to all printed digits.

| Command | Result |
|---|---|
| `run_equilibrium_II.py`, `run_discrete_equilibrium_II.py` | 0.53459 … 0.63437; discrete equilibria 0.6145105 and 0.6295303 |
| `run_table1_ring_II.py 1e3 1e4` | 0.58930 (τ = 1.61) and 0.88428 (τ = 1.00); \|mass−1\| ≤ 5.9·10⁻¹² |
| `run_table1_point_II.py 2 1e3 3e3` | 2.7678 (K = 45, τ = 0.35, r = 0.7112) and 5.1497 (K = 71) |
| `inside_rim.py 1e4` | Table 2 row (10⁴,1): 0.8844, 0.8838, 0.8650, 0.8295, 0.7270, 0.6144 |
| `radial_fp.simulate`, five mesh-study cases | γ = 10⁴ with exponentially fitted fluxes everywhere: 0.88113 (h_far = γ^{-1/2}) and 0.87238 (2γ^{-1/2}); γ = 10⁴ hybrid: 0.88298 (2γ^{-1/2}) and 0.88424 (dt halved); γ = 10⁵ hybrid with 2γ^{-1/2}: 1.47068 |
| `run_table1_I.py ring`, `extra`, `point` | all 15 solver (I) peaks with their peak times and radii: ring 0.53471 … 2.53641; extra runs 0.69871, 1.35396, 0.78995; point 2.77031 … 140.28143 |
| `run_refinement_I.py` | largest change 1.7·10⁻⁴ (point data, γ = 10⁴, grid halved) |
| `model_check.py` | every line as shipped |

At γ = 10⁶ solver (I) prints a numpy overflow warning in `expm1`. It is harmless: x/(eˣ−1) then evaluates to 0, which is the correct limit for very large x.

### 4. Compilation and writing rules

I compiled a copy of `main.tex` in `/tmp/audit2_bc8165/rr/build` with `latexmk -pdf`:
- three pdflatex passes, exit status 0;
- no LaTeX warnings, no overfull or underfull boxes, and no undefined references;
- 13 pages;
- PDF metadata: Author "Paata Ivanisvili", with Creator and Producer empty;
- the pdftotext output of my build is identical to that of the shipped `main.pdf`.

The only author is Paata Ivanisvili. The only company names are in the acknowledgment line "This work was done with Grok Bot and Cursor agents." (l. 614).

### 5. Remaining remarks (optional, none blocking)

1. **Last digit of one Table 2 entry.** At (γ,T) = (10⁵,1), δ = 0.3, the printed 0.6145 is the value 0.614459 at the run's last time step, t = 1.089521. That step lies 0.39 of a time step (0.008 s_T) beyond T+10s_T = 1.089452. The cause is that `inside_rim.py` takes ⌈(T+10s_T)/dt⌉ steps and masks only t ≥ T/2.
   - Over the caption's window exactly, the value is 0.614378 (`out_table2_windows_II.txt` and my re-run), which prints as 0.6144. The supremum is still rising at the window end, by 8·10⁻⁵ per step.
   - The gap is one unit in the fourth decimal, below the table's stated time-step accuracy. The ratio (0.417) and item (f) are unchanged.
   - To fix it, print 0.6144, or say that the window ends at the first time step at or after T+10s_T.
   - `REVISIONS.md`'s statement that 0.614378 reproduces the printed 0.6145 is off by this digit. The other two δ = 0.3 entries, 0.6144 and 0.6295, are the same under both conventions.
2. **Window in "Data and reported quantity."** That paragraph gives the window [T−8s_T, T+30s_T] without saying that it applies to solver (I). The windows of solver (II) are stated later, in the solvers paragraph. Every peak lies inside all of these windows, so no number depends on this; "(solver (I))" could be added.
3. **README provenance.** `code/README.txt` (lines 24 and 28) points to files under `targets/` that do not accompany the code folder. If the folder is published, these pointers will be dead links.
