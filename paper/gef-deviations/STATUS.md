# Status — paper/gef-deviations

- Target: gef-deviations (P067-Q8; problem N078). The question is the remark of Nazarov and Sodin, *Random complex zeroes and random
  nodal lines* (ICM 2010, arXiv:1003.4237), §1.4.4, that there had been no results about large or huge deviations of smooth linear
  statistics of the zeros of the Gaussian entire function when t is comparable to or much larger than r. The sentence is quoted
  verbatim from `data/src/P067/ICM2010-final.tex`, lines 566–570. Theorem T of the paper is the survey's Theorem 1.4 (Tsirelson;
  lines 546–565), restated with the centred statistic n̄(r,h), as Tsirelson's own correction in arXiv:1909.03238, §1 requires. The
  variance formula (1.1) of the paper is the survey's (1.1) (`eq:var1`, line 217).
- Answer, with the scope of `targets/gef-deviations/AUDIT.md` (coordinator's conclusion, 2026-12-07 09:54 PT): **N078 PARTIAL.**
  - (a) t ≍ r: log P{±r n̄(r,h) > t} ≍ −r². For t = κr: c_±(κ) ≤ liminf ≤ limsup ≤ min(4κ/A_±, C_hκ²), with c_±(κ) ≳ κ²/log(e/κ)
    for small κ, and c_±(κ)/κ, C_±(κ)/κ → 4/A_± as κ → ∞ (Theorem 1.1).
  - (b) r ≪ t ≪ r³: log P{±r n̄ > t} = −(1+o(1))·4rt/A_± and log P{r|n̄| > t} = −(1+o(1))·4rt/‖Δh‖_∞. At t = cr³ with small c the
    order is r⁴, with constants (4/A_± ± δ)c (Theorem 1.2).
  - (c) The cumulant generating function at speed r² is O(r²) for 0 < θ < 4/A₊ and at least of order r⁴ for θ > 4/A₊ (Theorem 1.3).
  - (d) Tsirelson's Gaussian asymptotics fail at t = Kr for large K (Corollary 1.4).
  - Sharp constants 4/A_± rest on the published interpolation theorem of Seip and Seip–Wallstén (J. Reine Angew. Math. 429 (1992)),
    stated as Theorem 3.3 with its exact hypotheses. They are stated as theorems, not as conditional results, following the policy
    in `AUDIT.md`. Remark 1.5 says exactly where the theorem is used. It also says that Gershgorin's theorem alone (L² = 3.17) gives
    the same statements with constants within the factor π/3.17 = 0.991.
  - **Open** (Section 7): the rate function for fixed κ, and the factor log(e/κ) for small κ. Also open: lower bounds for the
    probabilities, and the sharp constants, for t = cr³ with large c and for t ≫ r³, and the range r/log²r ≲ t ≪ r.
  - The abstract, §1.2–1.3 and §7 all say this.
- Paper: `main.tex` / `main.pdf`, **16 pp.**, titled "Large and huge deviations of smooth linear statistics of zeros of the Gaussian
  entire function". md5: `main.tex` 55084d3c5b3480d07de07b2d683b2145, `main.pdf` 867caaaad9739cf68d9c5c3f144b6e00.
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with Creator
    and Producer empty (checked with pdfinfo).
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography.
- Written from `targets/gef-deviations/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md` (all proofs), `audit_hostile.md` (fixes F1–F4
  and the literature check), `blind_reconstruction.md` and `blind_statements.md`.
  - The proofs follow the constructor. Numbering map, constructor → paper:
    - §1 → §2;
    - Lemmas 2.1, 2.2, 2.3 → Lemmas 3.1, 3.2, 3.4 (with Theorem 3.3); Theorem 2.4 → Theorem 3.5;
    - Corollary 2.5 → Corollary 3.6; Corollary 2.6 → Corollary 3.7 and Remark 3.8;
    - Lemmas 3.1–3.3 → Lemmas 4.1–4.3; Proposition 3.4 → Proposition 4.4; Corollaries 3.5, 3.6 → Corollaries 4.5, 4.6;
    - Lemma 3.7 → Lemma 4.7; Proposition 3.8 → Proposition 4.8; Corollary 3.9 → Corollary 4.9;
    - Theorem 4.1 → Theorem 1.1; Theorem 4.2 and the remark after it → Theorem 1.2; Proposition 4.3 → Theorem 1.3;
    - Corollary 4.4 → Corollary 1.4; Remark 4.5 → Remark 5.1.
  - Fixes of `audit_hostile.md` applied:
    - F1: Theorem 3.3 states the exact Seip / Seip–Wallstén theorem. Lemma 3.4(b) proves that the restriction map is bounded (by
      the Gershgorin upper bound) before applying the open mapping theorem, and that the bound is uniform over translates.
    - F2: Lemma 3.1, S(y) is finite outside a countable set of y.
    - F3: Remark 1.5 gives the Gershgorin-only bounds 4π/(3.17A_±) ≤ liminf c_±(κ)/κ ≤ limsup C_±(κ)/κ ≤ 4/A_±.
    - F4: Remark 3.8 states the bound for 1 ≤ t ≤ r with h-dependent constants, via monotonicity.
  - Literature tags follow `audit_hostile.md` §6: the main results are "new as far as we can tell". The exceptions are stated in
    §1.3: the standard tools; the cited interpolation theorem; the part of Remark 3.8 inside Tsirelson's range, which is weaker
    than Theorem T; and the order r⁴ at t = cr³, which is in the spirit of known macroscopic results for n(r).
  - Constants are the constructor's, with one change. Corollary 3.7(b) uses ε_L ≤ 4.05e^{−L²/2}, which the constructor proves in
    its Lemma 2.3(1), giving 35.5 where the constructor wrote 4.1 and 35.1.
- Not claimed: anything for t ≫ r³ beyond Remark 5.1. That remark relies on Krishnapur's overcrowding theorem, is labelled as such,
  and is not re-proved. No lower bounds for the probabilities for large c at t = cr³.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the coordinator's conclusion in `AUDIT.md` (hostile audit and blind
reconstruction). "BEYOND" means beyond the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote; Theorem T (= [NS10, Thm 1.4]) with n̄ in place of n, as in [Ts19, §1]; variance (1.1); reading of "t comparable to r" as a deviation λ = t/r of n̄ | from the source |
| Thm 1.1 | t = κr: (a) 0 < c_± ≤ C_± ≤ min{4κ/A_±, C_hκ²}; (b) c_± ≥ c_hκ²/log(e/κ) for κ ≤ 1; (c) c_±/κ, C_±/κ → 4/A_±; two-sided consequence for κ₁r ≤ t ≤ κ₂r | verified (constructor Thm 4.1 with F3; hostile; blind G1). BEYOND: the explicit c_h, C_h of §5.1, and the two-sided sentence (immediate from (a)) |
| Thm 1.2 | (a) r ≪ t ≪ r³: −(1+o(1))4rt/A_± and −(1+o(1))4rt/‖Δh‖_∞; (b) t = cr³, c ≤ c₀(h,δ): (4/A_± ± δ)cr⁴ | verified (constructor Thm 4.2 and the remark after it; hostile; blind G2) |
| Thm 1.3 | Λ_r(θ) ≤ C(h,θ)(1+r)² for 0 < θ < 4/A₊; Λ_r(θ) ≥ c r⁴ for θ > 4/A₊; θ < 0 via −h | verified (constructor Prop. 4.3; blind G3, which also records the symmetric range for θ < 0) |
| Cor 1.4 | Theorem T fails along t = Kr for K > 8σ‖Δh‖₂/A₊ | verified (constructor Cor. 4.4; blind G3) |
| Remark 1.5 | Heuristic for 4/A_±; where Theorem 3.3 is used; Gershgorin-only versions: Thm 1.1(c) (F3), Thm 1.2(a) with factor π/3.17, Thm 1.3(a) for θ < 4π/(3.17A₊), Thm 1.2(b) with (4π/(3.17A_±) − δ)cr⁴ | Thm 1.1(c), 1.2(a), 1.3(a) versions verified (F3; blind G2; constructor Prop. 4.3(i)). BEYOND: the Thm 1.2(b) version, and the claim that Theorem 3.3 is used only in the listed places |
| §1.3 | Known results: Tsirelson's (1.5), (1.6); Sodin's Offord-type bound and its consequence P{\|n̄\| ≥ λ} ≤ 3e^{−2πλ/‖Δh‖₁}; Ghosh–Nishry Thms 3, 6, 8 (conditional bounds); indicator statistics (JLM law, Sodin–Tsirelson, Nishry, Krishnapur); novelty paragraph | statements checked in the source TeX (see References); novelty as in `audit_hostile.md` §6 |
| Lemmas 2.1–2.4 | One-point law and translations; identity X_r = ∫g_r(u + γ/2) and E n(r,h) = (r²/π)∫h; A_± > 0; φ(x) = log Γ(1+x) + γx ≤ ζ(2)x² for \|x\| ≤ 1/2 | standard; verified (constructor §1 and the proof of its Theorem 2.4; hostile) |
| Lemma 3.1 | Jensen over a lattice cell, E e^{θX_r} ≤ sup_y E e^{θL²S(y)} | verified (constructor Lemma 2.1 with F2) |
| Lemma 3.2 | Gaussian density bound E∏\|V_j\|^{β_j} ≤ (ν₊/ν₋)^N ∏ ν₊^{β_j/2}Γ(1+β_j/2) | verified (constructor Lemma 2.2) |
| Thm 3.3 | Seip; Seip–Wallstén: interpolation for F²_α iff uniformly discrete and D⁺ < α/π | cited; statement and definitions checked in Seip's announcement (arXiv:math/9204238, Theorem 1.2) |
| Lemma 3.4 | (a) Gershgorin: ε_L = ϑ(L²/2)² − 1, ε_L < 1 for L² ≥ 3.17, ε_L ≤ 4.05e^{−L²/2} for L ≥ 3, ε₃ ≤ 0.045; (b) λ_min ≥ c_L > 0 for L² > π, uniformly over translates | verified (constructor Lemma 2.3 with F1) |
| Thm 3.5 | Theorem A: log E e^{θX_r} ≤ N_r B(L,θ) for θ < 2/(L²A₊), Chernoff bound | verified (constructor Thm 2.4) |
| Cor 3.6 | −log P_± ≥ (4/A_± − δ)r²λ for λ ≥ λ₁, r ≥ 1; Gershgorin version with 4π/(3.17A_±) | verified (constructor Cor. 2.5) |
| Cor 3.7 | (a) λ ≥ 2.2R₀²G: −log P_± ≥ πr²λ/(9G); (b) λ ≤ 1.68R₀²G: −log P_± ≥ πλ²r²/(3.36R₀²G²L(λ)²) | verified (constructor Cor. 2.6); constant 35.5 in place of 35.1 (see above) |
| Remark 3.8 | log P{±r n̄ > t} ≤ −c′t²/log(er/t) for 1 ≤ t ≤ r, r ≥ r₂(h) | hostile-audited (F4). BEYOND |
| Lemmas 4.1–4.3 | Poisson tails (P1), (P2); the well event; one-point facts (mean, Var log\|b+ζ\| ≤ 2, Kolmogorov–Rozanov with ϱ_max for circular pairs) | verified (constructor Lemmas 3.1–3.3); [KR60] cited |
| Prop 4.4 | The well: P{X_r ≥ A_ηπρ²(s − 1.33) − 7πGρ² − 6πGR₀r − 12.5G − 3} ≥ ¼e^{−n₀(2s + log 2)} | verified (constructor Prop. 3.4) |
| Cors 4.5, 4.6 | limsup r^{−2}(−log P_±) ≤ 4λ/A_±; −log P_± ≤ (4/A_± + δ)r²λ for λ₀ ≤ λ ≤ c₀r² | verified (constructor Cors. 3.5, 3.6) |
| Lemma 4.7 | Entropy inequality log P(E) ≥ log Q(E) − (H(Q\|P) + e^{−1})/Q(E) | verified (constructor Lemma 3.7) |
| Prop 4.8, Cor 4.9 | Gaussian tilt: H ≤ 2a²n₀, E_Q X_r, Var_Q X_r ≤ 5G²R₀³r³; limsup r^{−2}(−log P₊) ≤ 8.21λ²/(A_η²η²) for λ ≤ 0.04A_ηη² | verified by the hostile audit (constructor Prop. 3.8, Cor. 3.9); see item 4 below |
| §5.1–5.4 | Proofs of Theorems 1.1–1.3 and Corollary 1.4 from the corollaries | verified (constructor §4); explicit constants BEYOND (item 1) |
| Remark 5.1 | Relies on [Kri06, Thm 3]: −log P_±(r, r^β) ≥ λ^{2−o(1)} ≫ r²λ for β > 2; P₋ = 0 for h ≥ 0 and λ ≥ (r²/π)∫h | conditional on the cited theorem (statement checked in Krishnapur's TeX); labelled in the paper; BEYOND |
| §6 | Smallest eigenvalues of lattice Gram matrices (Table 1), translation invariance check | numerical evidence only |
| §7 | Problems 7.1–7.4 | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. The explicit constants of Theorem 1.1 in §5.1: c_h = min{π/(3.36R₀²G²C₁), πλ*²/(30.24R₀²G²)} with λ* = 1.68R₀²G and
   C₁ = 13 + 2log⁺(144R₀⁴G²); C_h = max_± max{8.21/(A_{±,η±}²η±²), 4/(A_±κ_{h,±})} with κ_{h,±} = 0.04A_{±,η±}η±². Also the
   two-sided consequence in the last sentence of Theorem 1.1, with a = ¼min_± c_±(κ₁) and b = 2C₊(κ₂).
2. Remark 3.8: log P{±r n̄(r,h) > t} ≤ −c′t²/log(er/t) for r ≥ r₂(h) and 1 ≤ t ≤ r. This is the hostile audit's F4 version of the
   constructor's summary of Corollary 2.6. It is not blind-checked.
3. Remark 1.5:
   - the Gershgorin-only version of Theorem 1.2(b), with lower bound (4π/(3.17A_±) − δ)cr⁴;
   - the statement that Theorem 3.3 is used only for the sharp constants listed there, so that all other statements are proved
     without it.
4. The small-κ upper bound C_±(κ) ≤ C_hκ² (Proposition 4.8, Corollary 4.9) was verified by the hostile audit. The blind
   reconstruction's G1 proved the upper bound 4κ/A_± by its own construction and does not contain this tilt argument.
5. Remark 5.1: the consequence of Krishnapur's theorem for t = r^{1+β}, β > 2, and P₋(r,λ) = 0 for h ≥ 0. This relies on a cited
   theorem and is labelled as such in the paper.
6. §1.3, "What is new": the novelty statements ("as far as we can tell") and the two qualifications, as summarized from
   `audit_hostile.md` §6. Corrected in round 1 after both paper audits: the unconditional bound stated without proof in [GN19, §8.5]
   (missed by `audit_hostile.md`) is now cited in §1.3, §5.5 and Problem 7.3; Sodin's bound is no longer called the only unconditional
   estimate; at t = cr³ only the matching lower bound for the probabilities and the constants (4/A_± ± δ)c are claimed as new.

## References
Eighteen items.
- Checked against sources (arXiv TeX kept in /tmp, not in the repository; the ICM TeX is in `data/src/P067/`):
  - [NS10] (`data/src/P067/ICM2010-final.tex`): the quote (lines 566–570); Theorem 1.4 (lines 546–565) with σ² = ζ(3)/(16π); the
    variance (1.1) (line 217); the JLM law as Theorem 1.3 (`thm-JLM`, line 469), its case α = 2 attributed to Sodin–Tsirelson III,
    and Krishnapur's overcrowding asymptotics. The survey writes 3e²/4 for Nishry's hole constant (line 507). The paper uses e²/4,
    which is the constant of [Nis10] as quoted in the [GN19] TeX (line 2656: log P(n(r) = 0) = −(e²/4)r⁴ + o(r⁴)), and agrees with
    Z₀ = e²/4 in the remark after [GN19, Theorem 6].
  - [Ts19] (arXiv:1909.03238, `sect1.tex`, lines 60–102): (1.5) and (1.6) exactly as restated in §1.3 (limits r → ∞, θ → 0,
    θ log²r → 0, and r → ∞, c → ∞, c log²r/r → 0); asymptotic normality; the footnote that n(r,h) in [NS10, Th. 1.4] should be
    n(r,h) − E n(r,h); "Detailed ... proofs are available now".
  - [So00] (arXiv:math/0007030): Theorem 3 (two-sided, φ ∈ C^∞₀(G), bound 3e^{−2πλ/‖Δφ‖_{L¹}}) and the standing assumptions on
    Σω_jψ_j.
  - [GN19] (arXiv:1609.00084; global theorem counter): Theorem 3 (hole event), Theorem 6 (P{n(r) = ⌊pr²⌋}), Theorem 8 (events
    F(p;r), M(p;r)). The bound exp(−C_pλ²/‖∇φ‖₂² + C_φr²log²r) holds for λ ∈ (0, C′r²) and r large.
  - [Kri06] (arXiv:math/0510588): Theorem 3, the planar overcrowding asymptotics for fixed α > 2 and γ > 0.
  - [Se92b] (arXiv:math/9204238): normalization of F²_α, the definition of sets of interpolation, D⁺, and Theorem 1.2. The
    sufficiency parts are attributed there to joint work with Wallstén.
  - [Ts08] (arXiv:0801.1050): downloaded; cited as the original announcement, as in [NS10].
- Bibliographic data checked against the bibliographies of the ICM TeX and of the [GN19] TeX:
  - [FH99] J. Phys. A 32 (1999), no. 16, 2961–2981;
  - [Kri06] J. Stat. Phys. 124 (2006), 1399–1423;
  - [NSV08] Comm. Math. Phys. 284 (2008), 833–865;
  - [Nis10] IMRN 2010, no. 15, 2925–2946;
  - [ST04] Israel J. Math. 144 (2004), 125–149; [ST05] Israel J. Math. 147 (2005), 371–379;
  - [So00] Math. Res. Lett. 7 (2000), no. 4, 371–381;
  - [HKPV09] Univ. Lecture Ser. 51 (2009).
  - [Se92a], [SW92]: J. Reine Angew. Math. 429 (1992), 91–106 and 107–113, as recorded in `AUDIT.md` and `blind_reconstruction.md`.
- Not independently checked in this session: the journal data of [GN18], [GN19], [Se92b], [KR60], [La67] and the proceedings data
  of [NS10]. Issue numbers that could not be confirmed were omitted. The HKPV book was not inspected, so no lemma or chapter
  numbers of it are cited.

## Reproducibility (`code/`)
Both scripts run single-threaded (thread counts of the linear-algebra backend set to 1).
- `code/gram_eigs.py`, about 12 s; output in `code/gram_eigs.txt`. It computes the smallest eigenvalue of the Gram matrix of the
  n × n section of Lℤ² for the values of L² and n in Table 1, and the Gershgorin bound 1 − ε_L. It checks translation invariance
  of the spectrum (shift 0.37 + 1.21i, L² = 3.3, n = 12; agreement to 14 digits) and the local decay exponent 1.94 at L² = π.
- `code/check_constants.py`, about 1 s; output in `code/check_constants.txt`. All 31 checks pass. Labels refer to the paper's
  numbering. It checks every numerical constant used in:
  - Lemmas 2.4 and 3.4(a): ε_L at L² = π, 3.17, 3.2, 4, 9; the threshold 3.1662866; the hand bound 1.41344² − 1 < 0.9979; the
    analytic constant 4.0445; ε₃ = 0.04493;
  - Corollaries 3.6–3.7 and Remark 3.8;
  - Lemmas 4.1 and 4.3(b), including a Monte Carlo evaluation of Var log|b+ζ|, as evidence only;
  - Proposition 4.4 (E1–E3) and n_*(G), Corollary 4.5, Proposition 4.8, Corollary 4.9.

## Status
**Both paper audits PASS WITH MINOR REVISIONS** (audit 1: R1–R5; audit 2: R1–R3); revised in round 1 (see `REVISIONS.md`): current
`main.tex` md5 f81b998390fdf66ea031b1971e4ecbe0, `main.pdf` md5 48053ab65985d50d79e9817c9150e933 (17 pp.). Literature correction: the
unconditional bound stated without proof in [GN19, §8.5] is now cited (§1.3, §5.5, Problem 7.3); the novelty statements (item 6 above) are
amended accordingly. Re-review round 1: audit 2 PASS; audit 1 asked for one digit in §6 (3.1662866 → 3.1662865), applied in round 2
(`main.tex` md5 fb3c4b63b1cc60b17208c67b5341ffef, `main.pdf` md5 79c8dc8e4750c812f54e2cbb04007abe); audit 1's confirmation running.
