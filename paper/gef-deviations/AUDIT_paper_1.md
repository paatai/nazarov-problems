# Paper audit 1 — paper/gef-deviations (independent; started 2026-12-07 18:28 UTC)

STATUS: DONE (finished 2026-12-07 19:02 UTC). Verdict: PASS WITH MINOR REVISIONS (required R1–R5; optional O1–O7).

Version audited: `main.tex` md5 55084d3c5b3480d07de07b2d683b2145 (75728 bytes), `main.pdf` md5 867caaaad9739cf68d9c5c3f144b6e00
(as recorded in `STATUS.md`; rechecked at 18:55 and 19:01 UTC, unchanged). Sources read: `targets/ROLES.md`, `targets/gef-deviations/{AUDIT,NOTE,constructor_A,
audit_hostile,blind_reconstruction,blind_statements}.md`, `paper/gef-deviations/STATUS.md`, `main.tex` (in full).

## Duty 1 — statements versus the verified list; proofs line by line

### 1a. Every main statement is inside the verified list (or is a listed BEYOND item, see Duty 2)
| Paper | Verified-list item | Where proved in the paper | Result |
|---|---|---|---|
| Thm 1.1(a),(c), (b) | t ≍ r, order r² | Cor 3.7 (positivity, (b)), Cor 4.5 (4κ/A_±), Cor 4.9 (C_hκ², BEYOND 4), Cor 3.6 (lower half of (c)) | correct |
| Thm 1.1, last sentence; constants of §5.1 | BEYOND 1 | §5.1 | correct |
| Thm 1.2(a) | r ≪ t ≪ r³, exact 4rt/A_± (and 4rt/‖Δh‖_∞ two-sided) | Cor 3.6 + Cor 4.6 | correct |
| Thm 1.2(b) | order r⁴ at t = cr³, c ≤ c₀(h,δ) | Cor 3.6 + Cor 4.6 | correct |
| Thm 1.3 | exponential-moment threshold 4/A₊, θ > 0; θ < 0 via −h | Thm 3.5 + Lemma 3.4(b); Cor 4.6 | correct |
| Cor 1.4 | failure of Tsirelson's asymptotics at t = Kr | Cor 4.5 | correct |
| Remark 1.5 | F3; BEYOND 3 | Cor 3.6 (Gershgorin version) | correct |
| Remark 3.8 | F4; BEYOND 2 | Cor 3.7(b) | correct |
| Remark 5.1 | BEYOND 5 (relies on [Kri06]) | §5.5 | correct, labelled |

Nothing in the abstract, §1 or §7 claims more than this. In particular nothing is claimed for t ≫ r³ beyond Remark 5.1, the
limits in Problem 7.1 are not claimed, and the range r/log²r ≲ t ≪ r is left open (Problem 7.4).

**G3 (θ-range).** Theorem 1.3(a) is stated for 0 < θ < 4/A₊ and (b) for θ > 4/A₊; the sentence after it gives θ < 0 with |θ| and
4/A₋ via Λ_r(θ; h) = Λ_r(−θ; −h). The proof (§5.3) uses θ/(2π) < 2/(L²A₊) with π < L² < 4π/(θA₊); this needs θ > 0, which is assumed.
Correct.

**F1–F4 are all applied.** F1: Theorem 3.3 is Seip's Theorem 1.2 verbatim (checked in the announcement, Duty 3b), with the
definitions of F²_α, set of interpolation, uniform discreteness and D⁺; the hypothesis for y + LZ² is L² > π; the proof of Lemma
3.4(b) proves boundedness of R : 𝓕 → ℓ²(Γ) from the Gershgorin upper bound (valid for every L) *before* the open mapping theorem;
uniformity over translates is the phase identity at the end of the proof. F2: Lemma 3.1 has the countable exceptional set of y, S ∈
L¹(Q), Jensen applied to the L¹ function θL²S, and Tonelli with joint measurability. F3: Remark 1.5 gives exactly
4π/(3.17A_±) ≤ liminf c_±/κ ≤ limsup C_±/κ ≤ 4/A_± for the Gershgorin-only version. F4: Remark 3.8 states the t-version for 1 ≤ t ≤ r,
r ≥ r₂(h), including the range λ_* r < t ≤ r by monotonicity, in the form t²/log(er/t) (so C′ = e).

### 1b. Proofs, line by line (every step re-derived; the decimal constants also recomputed independently, Duty 5)
- **§2.** Lemma 2.1: covariance of F_{z₀} is e^{zw̄} (expanded), modulus identity |F̂_{z₀}(z)| = |F̂(z+z₀)| from |z+z₀|² = |z|² +
  2Re(z z̄₀) + |z₀|²; E|F̂|^θ and E u = −γ/2 correct. Lemma 2.2: Σφ(a) = (2π)⁻¹∫Δφ log|F| extended from C^∞₀ to C²₀ by mollification
  (finitely many zeros in a fixed compact set, log|F| ∈ L¹_loc); ∫Δφ·½|z|² = 2∫φ; Δφ = r⁻²g_r; Fubini for E X_r = 0. Lemma 2.3:
  maximum principle. Lemma 2.4: ζ(k)/k ≤ ζ(2)/2 for k ≥ 2 gives φ(x) ≤ ζ(2)x²/(2(1−|x|)) ≤ ζ(2)x². All correct.
- **§3.** Lemma 3.1 correct (see F2). Lemma 3.2: v*Σ⁻¹v ≥ |v|²/ν₊, det Σ ≥ ν₋^N, and π⁻¹∫|v|^β e^{−|v|²/c} = c^{1+β/2}Γ(1+β/2);
  correct. Lemma 3.4(a): factorization over coordinates; 1.41344² − 1 = 0.997813 < 0.9979; j² − 1 ≥ 3 + 5(j − 2) for j ≥ 2 (equivalent
  to (j−2)(j−3) ≥ 0); bracket 4.04445 at a = 4.5 and decreasing; 4.05e^{−4.5} = 0.04499. Lemma 3.4(b): ⟨k_{w′}, k_w⟩ = K(w, w′) and
  (3.1) checked with the conjugations; D⁺(LZ²) ≤ 1/L²; R bounded, onto, open mapping, ‖b‖² = ⟨f, Σ b_w k_w⟩ ≤ M‖b‖‖Σ b_w k_w‖;
  K(z+y, w+y) = e^{i Im(zȳ)}K(z,w)e^{−i Im(wȳ)} re-derived. Correct (but see R1 for the letter M). Theorem 3.5: β_k ∈ (−2, θL²A₋],
  e^{θL²S(y)} = Π|F̂|^{β_k}e^{γβ_k/2}, Lemma 3.2, (β_k/2)log ν₊ ≤ (θL²G/2)log ν₊, the cells Lk + Q lie in D(0, R₀r + √2L) ⊂
  D(0, R₀r + 2√2L), Chernoff; B ≥ 0 because ν₋ ≤ 1 ≤ ν₊ and φ ≥ 0. Correct. Cor 3.6: 2πθ = (4/A₊)(1−δ′)/(1+δ′), N_r ≤
  π(R₀+2√2L)²r²/L² for r ≥ 1, λ₁ = 2π(R₀+2√2L)²B/(δL²); Gershgorin variant likewise. Correct. Cor 3.7: B ≤ 2.6ε + 0.42θ²L⁴G²
  (2.1ε + ε/2 + π²/24·θ²L⁴G²); (a) (4π/9)(2.6·0.045 + 0.42) = 0.7498 ≤ 0.75 and 6.75/π = 2.149 ≤ 2.2; (b) the bracket without ε_L
  equals πλ²/(1.68R₀²L²G²), 4.05/144 ≤ 1/35.5, 10.4·3.36 = 34.944 ≤ 35.5. Correct. Remark 3.8: L(λ)² ≤ max{9, 2log(144R₀⁴G²r²)}
  for t ≥ 1, L(λ)² ≤ 9 + 2log⁺(144R₀⁴G²) + 4log(r/t) ≤ C₁ log(er/t), L(λ_*)² = 9 since 2log(144/1.68²) = 7.86 < 9, and r ≥ r₂
  also gives r ≥ 6√2/R₀ for the second range. Correct.
- **§4.** Setting: recentring via Lemma 2.1(b), g̃ ≤ −A_η on D_ρ, g̃ ≤ 0 on D_{3ρ}, ‖g̃‖₁, ‖g̃‖₂. (4.2): n₀ ≤ 2ρ² + 1 ≤ 2.125ρ²,
  2√n₀ ≤ 2.9155ρ. Lemma 4.1: Bennett bounds; (P1) 9ρ²s/(2(ρ² + ρ√s)) ≥ 27s/8; (P2) x ≥ 3μ/4 gives 9μ/32, and 9ρ² ≥ 8.5ρ² ≥ 4n₀.
  Lemma 4.2: 1 − e^{−y} ≥ y − y²/2; conditional orthogonality by rotation invariance; Cauchy–Schwarz. Lemma 4.3: (a) Jensen's formula,
  integration by parts, log x + E₁(x) = −γ + Ein(x); (b) both cases, density bound 4/(πe) on {|w| ≥ ½} ⊃ {|1+w| < ½},
  (log 2)² + (4/e)(log 2 + ½)/4 = 0.9194 ≤ 0.92; (c) for circular pairs the real cross-covariance is (|c|/2)R_ω (re-derived from
  E U′V̄′ = c and E U′V′ = 0). Prop 4.4: E₁ (Markov with 2e^{−2s}, Jensen, 1.5log 2 + γ/2 = 1.32833 and s ≥ 1.34 so the factor is
  positive), E₂ (Markov with M₂, log 2 + γ/2 = 0.98176, 0.99·4π = 12.44), E₃ (conditional mean bound (1+n₀)p_<, ∫_{|z|²≥4n₀}e^{−9|z|²/32}
  = (32π/9)e^{−9n₀/8}, |Cov(ũ(z), ũ(w) | P)| ≤ 2|ϱ_T|, |ϱ_T| ≤ 2(e^{−|z−w|²/2} + √(p_<p_<)) since p_≥ > ½ on Out, ∫_Out √p_< ≤
  (64π/9)e^{−9n₀/16}, Chebyshev, 4√2 ≤ 6); P(𝒲 ∩ E₁ ∩ E₂ ∩ E₃) ≥ ¼P(𝒲). Correct. Cor 4.5: the threshold minus
  πr²[A_ηη²(s − 1.34) − 7Gη²] is positive under the stated 0.01 condition, and A_ηη²(s − 1.34) − 7Gη² = 2λ; 2.68 + log 2 = 3.373.
  Correct. Cor 4.6: order of choices (ε, η, then r₀, then λ₀ with log 4 ≤ εr₀²λ₀) is consistent; λ ≤ c₀r² gives 2λ/(A_ηη²) ≤
  ε²ρ²/18, s ≤ ε²ρ²/9, 3ρ√s ≤ ερ², n₀ ≤ ρ²(1+2ε); 2s + log 2 ≤ (1+ε)²·4λ/(A_ηη²). Correct. Lemma 4.7: P(E) ≥ E_Q[e^{−ℓ}; E],
  Jensen on Q(·|E), E_Q[ℓ_−] ≤ 1/e. Correct. Prop 4.8: (i) H(N_ℂ(0,v)|N_ℂ(0,1)) = v − 1 − log v; (ii) σ_Q² ≤ e^{−2a} + 2a³ on D_ρ,
  −log σ_Q² ≥ 2a(1 − a²e^{2a}), the annulus D_{3ρ}∖D_ρ contributes ≥ 0, the outer part ≥ −(64π/9)Ga e^{−81ρ²/32} ≥ −23Ga e^{−81ρ²/32};
  (iii) ∫|K_Q(z,w)|²dm(w) = πe^{−|z|²}Σσ_n⁴|z|^{2n}/n! ≤ π, Var log|ζ| = π²/24, π⁴e^{0.2}/24 = 4.957. Correct. Cor 4.9: f′ ≥ 0.9609,
  f(0.1) = 0.098779 > 0.096, 1 − 0.01e^{0.2} = 0.98779, Chebyshev → Q(E) → 1, Q ~ P, 8/0.9877² = 8.2005 ≤ 8.21. Correct.
- **§5.** Theorem 1.1: monotonicity of c_±, C_±; the three ranges for positivity (κ ≤ λ_*, κ ≥ 2.2R₀²G, in between by monotonicity
  since 1.68 < 2.2); (b) in both sub-ranges; (c) from Cor 3.6 and Cor 4.5; last sentence (see Duty 2, item 1). Theorem 1.2: (a) the
  lower bound needs only λ → ∞, the upper bound needs λ ≤ c₀r², and the two-sided version from max ≤ sum ≤ 2max; (b) as stated, with
  r₁ depending on (h, δ, c). Theorem 1.3: θr²n̄ = (θ/2π)X_r; (b) with δ = ½(θ − 4/A₊) gives δc₀r⁴. Cor 1.4: 4λ/A₊ < K²/2 iff
  K > 8σ‖Δh‖₂/A₊, and the Gaussian tail gives −(½ + o(1))K²r². All correct.
- **Quantifiers.** c_h explicit and C_h through fixed admissible η_± (depend only on h); λ₁(h,δ) for all r ≥ 1; λ₀, c₀, r₀ depend
  only on (h, δ); Theorem 1.3(a) for all r > 0; Cor 3.7 for the stated r-ranges. All as stated.

**Duty 1 result: no mathematical error.** The only defects in §§2–5 are notational. The letter M clashes in Lemma 3.4(b) (R1), so
the last sentence of that proof reads as if c_L depended on the number of points. Remark 5.1 also reuses γ, Euler's constant, for
Krishnapur's parameter (R2).

## Duty 2 — "Statements beyond the verified list" (blind check of each item in `STATUS.md`)
1. **Explicit c_h, C_h (§5.1) and the two-sided sentence of Theorem 1.1 — VALID.** Upper bound: C_± ≤ 8.21κ²/(A_{±,η±}²η±²) for
   κ ≤ κ_{h,±} = 0.04A_{±,η±}η±² is Cor 4.9 for ±h (its hypothesis is exactly λ ≤ 0.04A_ηη²); for κ > κ_{h,±},
   C_± ≤ 4κ/A_± ≤ (4/(A_±κ_{h,±}))κ² (Cor 4.5). Lower bound (b): for κ ≤ λ_* = 1.68R₀²G, Cor 3.7(b) with λ = κ holds for all large r
   and L(κ)² ≤ C₁ log(e/κ) (because log(e/κ) ≥ 1 and 13 ≥ max(9, 4)); for λ_* < κ ≤ 1, monotonicity and L(λ_*)² = 9 give
   c_± ≥ πλ_*²/(30.24R₀²G²) ≥ c_h ≥ c_hκ²/log(e/κ). Both constants depend only on h. Two-sided sentence: for t ∈ [κ₁r, κ₂r],
   P{r|n̄| > t} ≤ P₊(r,κ₁) + P₋(r,κ₁) ≤ 2e^{−½min c_±(κ₁)r²} ≤ e^{−¼min c_±(κ₁)r²} for large r (c_± > 0), and
   P{r|n̄| > t} ≥ P₊(r,κ₂) ≥ e^{−2C₊(κ₂)r²} for large r (C₊ ≥ c₊ > 0); r₀ does not depend on t; and a ≤ ¼c₊(κ₁) ≤ ¼C₊(κ₂) < b.
2. **Remark 3.8 — VALID.** First range t ≤ λ_*r: shown in Duty 1 (L(λ) ≤ a t-free quantity of order √log r, so one r₂(h) works for all
   t ∈ [1, r]); bound c′t²/log(er/t) with c′ = π/(3.36R₀²G²C₁). Second range λ_*r < t ≤ r: monotonicity and Cor 3.7(b) at λ_* give
   (πλ_*²/(30.24R₀²G²))r² ≥ (same)·t²/log(er/t). So the remark holds with c′ equal to the smaller of the two constants, i.e. c′ = c_h
   of §5.1; the text names only the first constant (optional O3). The closing comparison with Theorem T is correct
   (log(er/t) ≤ 1 + 2log log r for t ≥ r/log²r).
3. **Remark 1.5 — VALID (both sub-items).** (i) Gershgorin-only Theorem 1.2(b): the Gershgorin variant of Cor 3.6 gives
   −log P_±(r,λ) ≥ (4π/(3.17A_±) − δ)r²λ for λ ≥ λ₁′(h,δ), r ≥ 1; with λ = cr² this is (4π/(3.17A_±) − δ)cr⁴ once cr² ≥ λ₁′ (in fact
   for every c > 0). The upper bound of 1.2(b) (Cor 4.6) never uses Gram matrices. (ii) "Used only in the listed places": Theorem 3.3
   enters only through Lemma 3.4(b), which is used only in Cor 3.6 (main version) and in §5.3 (Theorem 1.3(a)); Cor 3.6 is used only in
   Theorem 1.1(c) (lower half), Theorem 1.2(a) and (b) (lower bounds). Every other ingredient — Cor 3.7 (Gershgorin with L ≥ 3), all of
   §4, Cor 1.4 (Cor 4.5 only), Theorem 1.3(b) (Cor 4.6), Remarks 3.8 and 5.1 — is independent of Theorem 3.3. The list in Remark 1.5
   is therefore exact.
4. **Small-κ tilt, C_±(κ) ≤ C_hκ² (Prop 4.8, Cor 4.9) — VALID.** Re-derived line by line in Duty 1 (entropy inequality, the three
   parts of Prop 4.8, the choice of a by the intermediate value theorem, Chebyshev with Var_Q X_r = O(r³) against (E_Q X_r − 2πr²λ)² of
   order r⁴, n₀/r² → η², and 8/0.9877² ≤ 8.21).
5. **Remark 5.1 — VALID, correctly labelled as relying on [Kri06, Theorem 3].** The quoted statement is Krishnapur's Theorem 3
   verbatim (Duty 3b). {±n̄ > λ} ⊂ {n(R₀r) > (λ − r²‖h‖₁/π)/‖h‖_∞}; for λ = r^β, 2 < α < β, the right side exceeds (R₀r)² + (R₀r)^α for
   large r, and Krishnapur with ρ = R₀r gives −log P_± ≥ r^{2β′} for every β′ < α, hence ≥ λ^{2−o(1)} ≫ r^{2+β} since 2β > 2 + β.
   P₋(r,λ) = 0 for h ≥ 0 and λ ≥ (r²/π)∫h since −n̄ ≤ E n(r,h). (Notation: R2.) The mathematics of the remark is right, but the
   sentence introducing it in §5.5 must mention that [GN19, §8.5] states the stronger rate λ² for all λ (R5(d)). Keeping the remark is
   reasonable, since it rests on a fully proved published theorem whereas [GN19] only says the bound "can be derived from our proof".
6. **Novelty paragraph and "the only unconditional estimate in the range t ≳ r that we found" — VALID WITH FIXES (R5).** The
   hedged novelty of Theorems 1.1–1.3 and Cor 1.4 stands. The [GN19, §8.5] bound Cλ² − O(r² log² r) is trivial for λ ≲ r log r and
   weaker than Cor 3.6 for λ ≪ r² (λ² ≪ r²λ). It gives no lower bound for any probability. Through tail integration it gives only
   Λ_r(θ) = O(r⁴), not O(r²). So it implies none of Theorems 1.1, 1.2(a), 1.3, Cor 1.4, nor the constants of 1.2(b). The rest matches
   `audit_hostile.md` §6.3 claim by claim (order r⁴ at t = cr³ "in the spirit" of [ST05, GN19]; constants new; the part of Remark 3.8
   in Tsirelson's range weaker than Theorem T; tools standard; interpolation theorem cited). Three sentences are false as written:
   - "It was the only unconditional estimate in the range t ≳ r that we found";
   - "we found no unconditional large or huge deviation result ... other than Sodin's estimate above";
   - "although we found no explicit statement for smooth h". [GN19, §8.5] is an explicit unconditional statement for smooth φ. At
     t = cr³ it already gives the lower bound of order r⁴ for −log P, i.e. one half of the order statement in Theorem 1.2(b).

   `audit_hostile.md` §6.1 summarized [GN19] from `NOTE.md` §3 ("only conditional deviation inequalities") and missed this passage.

## Duty 3 — citations and bibliographic data

### 3a. Bibliographic data (all 18 items; sources: Crossref API, zbMATH Open API, arXiv API/e-prints, Seip's own bibliography)
The six items the writer did not check:
| Item | Paper | Independent check | Verdict |
|---|---|---|---|
| [GN18] | Constr. Approx. 48 (2018), 101–136; arXiv:1810.03268 | Crossref DOI 10.1007/s00365-018-9418-6: vol. 48, no. 1, pp. 101–136, 2018; zbMATH 1409.60079 idem; arXiv:1810.03268 e-print is this paper (file `const_approx_v2_2.tex`, same title) | correct |
| [GN19] | Comm. Pure Appl. Math. 72 (2019), 3–62; arXiv:1609.00084 | Crossref DOI 10.1002/cpa.21800: vol. 72, no. 1, pp. 3–62; zbMATH 1417.30002: 72, No. 1, 3–62 (2019); arXiv title matches | correct |
| [Se92b] | Bull. Amer. Math. Soc. (N.S.) 26 (1992), 322–328; arXiv:math/9204238 | header of the arXiv TeX ("publ: Bull. Amer. Math. Soc. (N.S.) 26(1992) no. 2, pp: 322-328"); Crossref DOI 10.1090/s0273-0979-1992-00290-2; zbMATH 0808.30019 | correct |
| [KR60] | Theory Probab. Appl. 5 (1960), 204–208 | Crossref DOI 10.1137/1105018: vol. 5, no. 2, pp. 204–208, 1960; zbMATH 0106.12005 | correct |
| [La67] | Acta Math. 117 (1967), 37–52 | Crossref DOI 10.1007/BF02395039: vol. 117, pp. 37–52, 1967; also Seip's bibliography [la] | correct |
| [NS10] | Proc. ICM (Hyderabad, 2010), Vol. III, Hindustan Book Agency, New Delhi, 2010, 1450–1484; arXiv:1003.4237 | arXiv journal-ref: "Proceedings of the International Congress of Mathematicians. Volume III, 1450-1484, Hindustan Book Agency, New Delhi, 2010"; zbMATH 1296.30005 (Vol. III, 1450–1484; co-published by World Scientific, zbMATH year 2011) | correct |

The other twelve items, rechecked in zbMATH/Crossref: [FH99] J. Phys. A 32 (1999), no. 16, 2961–2981; [HKPV09] Univ. Lecture Ser. 51,
AMS 2009; [Kri06] J. Stat. Phys. 124 (2006), [no. 6,] 1399–1423 (arXiv:math/0510588, title matches); [NSV08] Comm. Math. Phys. 284
(2008), [no. 3,] 833–865 (arXiv:0707.3863, title matches); [Nis10] IMRN 2010, no. 15, 2925–2946; [Se92a] J. Reine Angew. Math. 429
(1992), 91–106; [SW92] ibid. 107–113 (zbMATH 0745.46033 gives 107–113; Crossref gives 107–114, evidently counting a trailing page; the
paper's 107–113 is the printed range); [So00] Math. Res. Lett. 7 (2000), no. 4, 371–381 (arXiv:math/0007030); [ST04] Israel J. Math. 144
(2004), 125–149; [ST05] ibid. 147 (2005), 371–379; [Ts08] arXiv:0801.1050 and [Ts19] arXiv:1909.03238 (titles match the e-prints).
**All bibliographic data are correct.** (Optional O4: issue numbers could be added for [GN18] no. 1, [GN19] no. 1, [Se92b] no. 2,
[KR60] no. 2, [Kri06] no. 6, [NSV08] no. 3.)

### 3b. Cited statements (sources downloaded to `/tmp/audit1_src`; the survey TeX is `data/src/P067/ICM2010-final.tex`)
- **[NS10]** The quotation in §1.1 is verbatim (TeX l. 566–570). Theorem T is the survey's Theorem 1.4 (l. 546–565) word for word, with
  n̄ for n; σ² = ζ(3)/(16π). Numbering checked: §1 "Linear statistics" is the first section, theorems are numbered within sections
  (Thm 1.1 variance, 1.2 normality, 1.3 JLM, 1.4 Tsirelson), the subsubsection is §1.4.4, and `eq:var1` is equation (1.1) (no earlier
  numbered display in §1). (1.1) is stated for h ∈ C²₀ and attributed there to Forrester–Honner, as the paper says. The JLM law is
  Theorem 1.3; the case α = 2 (hole probability) is attributed to Sodin–Tsirelson III. The survey cites [Ts08] = arXiv:0801.1050v1 as
  "Tsirel". All correct.
- **[Ts19]** `sect1.tex`: (1.5) is lim_{r→∞, λ→0, λ log²r→0} (r²λ²)⁻¹ log E exp λr²(n − En) = (σ²/2)‖Δh‖²; (1.6) is
  lim_{r→∞, c→∞, c log²r/r→0} c⁻² log P{n − En ≥ cσ‖Δh‖/r} = −1/2; footnote: in [NS10, Th. 1.4] "n(r,h) is written, mistakenly,
  instead of n(r,h) − E n(r,h)"; "Detailed ... proofs are available now"; asymptotic normality stated in §1. The paper's §1.3 and §1.1
  restate these exactly. Correct.
- **[So00]** Theorem 3 (TeX l. 423–434): for φ ∈ C₀^∞(G), P(|∫φ(dn − E dn)| ≥ λ) ≤ 3e^{−2πλ/‖Δφ‖_{L¹}} for every λ > 0; the
  standing assumptions (independent complex Gaussian ω_j with mean 0 and E|ω_j|² = 1, Σ|ψ_j|² locally uniformly convergent) are as the
  paper says. The scaling remark ‖Δ(h(·/r))‖₁ = ‖Δh‖₁ and the restriction h ∈ C₀^∞ are correct.
- **[GN19]** arXiv TeX (theorems have their own counter): Theorem 3 = conditional deviation bound on the hole event, Theorem 6 =
  P{n(r) = ⌊pr²⌋} = exp(−Z_p r⁴ + O(r² log² r)) for p ∈ [0,∞)∖{1}, with the remark "Z₀ = e²/4 ... follows from the results in
  [Nishry]", Theorem 8 = bound conditional on F(p;r) = {n(r) ≤ pr²}, p ∈ [0,1), or M(p;r) = {n(r) ≥ pr²}, p > 1, of the form
  exp(−C_p λ²/𝔇(φ) + C_φ r² log² r) with 𝔇(φ) = ‖∇φ‖²_{L²}, for λ ∈ (0, C′r²), r large, φ ∈ C²₀, n(φ;r) = Σφ(z/r). The paper's
  paraphrase of these three theorems (including "do not cover p = 1" and "non-trivial only for λ ≫ r log r") is correct.
  **But the paper's account of [GN19] is incomplete.** In the Discussion, §8.5 "Large deviations for linear statistics" (TeX
  l. 2862–2879; sections: 1 Introduction, …, 8 Discussion with §§8.1–8.5), Ghosh and Nishry quote the Offord estimate and add: "The
  following bound can be derived from our proof of Theorem 8: P{|n(φ;r) − (r²/π)∫φ dm| ≥ λ} ≤ exp(−Cλ²/‖∇φ‖²_{L²} + O(r² log² r)),
  λ > 0." This bound is **unconditional**, for smooth φ. It is non-trivial for λ ≫ r log r (t ≫ r² log r), gives
  −log P ≥ c²r⁴C/‖∇h‖² − O(r² log² r) at t = cr³, and gives a λ² rate for t ≫ r³. This contradicts three sentences of §1.3 and the
  framing of §5.5 (R5). (How I found it: the read-only `git log` I ran at 18:55 to confirm that the audited files had not changed
  showed a coordinator commit message mentioning "literature correction GN19 §8.5". I did not open `AUDIT_paper_2.md` or that
  commit's diffs. I read §8.5 in the arXiv TeX myself, and also §2.4 (the proof idea for the conditional theorem) and §8.3 (the
  Zeitouni–Zelditch LDP for truncated polynomials, not the GEF). So this one finding is not independent of audit 2. My first pass over
  [GN19] had covered Theorems 1–9 and the remark on Z₀ but not the Discussion.)
- **[Nis10]** The constant e²/4 (not the survey's 3e²/4) is confirmed by the [GN19] TeX (l. 2656 and the remark after Theorem 6).
- **[Kri06]** arXiv TeX: Theorem 3 (`thm:verylarge`; counter: Thm 1 planar, Thm 2 hyperbolic, Thm 3, Thm 4 moderate): "Fix α > 2. Then
  P[n(r) ≥ r² + γr^α] = exp(−(α/2 − 1)γ² r^{2α} log r (1 + o(1)))"; n(r) counts zeros of the planar GAF Σ a_n zⁿ/√(n!) in D(0,r).
  The paper's statement (§1.3 and Remark 5.1) is exact. Krishnapur's introduction also confirms the Sodin–Tsirelson two-sided bound
  at α = 2.
- **[Se92b]/[Se92a]/[SW92]/[La67]** Seip's announcement: dμ_α = (α/π)e^{−α|z|²}dxdy; F²_α; kernel e^{αz̄ζ}; definition of a set of
  interpolation (every ℓ² sequence is e^{−α|z_j|²/2}f(z_j)); uniformly discrete = inf_{j≠k}|z_j − z_k| > 0; D⁺ via a fixed compact I
  of measure 1 with null boundary, "proved by Landau that these limits are independent of I"; Theorem 1.2 = the paper's Theorem 3.3
  verbatim; "the sufficiency part of the theorems were obtained in collaboration with Wallstén [19]", and §3 "The sufficiency parts
  ... Details can be found in [19]", where [19] = Seip–Wallstén, Part II, and the necessity details are in Part I ([se3]). So the
  attribution in the heading of Theorem 3.3 and the sentence "the sufficiency part ... is due to Seip and Wallstén" are correct.
  Remark 2 there (the von Neumann lattice √(π/α)ℤ² is critical) agrees with the use L² > π.
- **[KR60]** (not downloadable here): the paper uses the standard Kolmogorov–Rozanov theorem (the maximal correlation of σ-fields
  generated by jointly Gaussian families equals the maximal linear correlation), in its finite-dimensional form, with Gebelein credited
  for scalars; the circular-case value ϱ_max = |c|/√(αβ) is proved in the paper (checked under Duty 1). Statement standard and correct.
- **[HKPV09], [ST04], [FH99], [NSV08], [ST05], [GN18]** are cited only for standard facts or as general references (discreteness and
  invariance of 𝒵; asymptotic normality; the variance; the JLM law; the α = 2 case; a survey); no theorem numbers are attached to
  HKPV, as `STATUS.md` says. These uses are correct.
**All cited statements are correct, with correct theorem numbers and hypotheses.**

## Duty 4 — novelty
- Wording: the paper says "As far as we can tell, Theorems 1.1–1.3 and Corollary 1.4 are new", "appear to be new", "we found no
  explicit statement for smooth h", "the only unconditional estimate ... that we found". No stronger claim appears in the abstract,
  §1.3, §1.4 or §7. Consistent with `audit_hostile.md` §6.3 (Duty 2, item 6). Two of these hedged sentences are nevertheless false
  as written, because of [GN19, §8.5] (last bullet).
- The exceptions are stated: Tsirelson's moderate deviations, Sodin's Offord-type bound, Ghosh–Nishry's conditional bounds, the
  indicator results, the interpolation theorem and the standard tools.
- My own searches (arXiv API, newest first, all dates): `abs:"Gaussian entire function" AND abs:deviation` (2 hits),
  `abs:"linear statistics" AND abs:"Gaussian analytic"` (6), `abs:"smooth linear statistics" AND abs:zeros` (7),
  `abs:"Gaussian entire" AND abs:"linear statistic"` (3), `abs:"random zeros" AND abs:"large deviation"` (3),
  `abs:"Fock space" AND abs:"linear statistics"` (2). The hits since 2023 are central limit theorems and sum rules (including the
  unrefereed 2026 preprints already screened in `audit_hostile.md`), and results on line bundles, Hardy–Szegő zeros and polyanalytic
  Ginibre processes. None states large or huge deviations for smooth statistics of GEF zeros.
- One related classical result is not mentioned: Shiffman, Zelditch and Zrebiec, *Overcrowding and hole probabilities for random
  zeros on complex manifolds*, Indiana Univ. Math. J. 57 (2008), no. 5, 1977–1997, arXiv:0805.2598 (arXiv journal reference and zbMATH
  1169.32002 agree on 1977–1997; Crossref, DOI 10.1512/iumj.2008.57.3700, gives 1977–1998; TeX read in /tmp). Their Theorem 1.5 (TeX l. 379–389; counter shared within §1: Thm 1.1, Cors 1.2, 1.3, Thm 1.4 = hole
  probability, Thm 1.5) gives, for a smooth test form φ on a compact Kähler manifold of dimension m
  and every δ > 0, P{|N⁻¹∫_{Z_{s_N}}φ − π⁻¹∫ω_h∧φ| > δ} ≤ e^{−C_{δ,φ}N^{m+1}}. That is, it is an upper bound for *macroscopic*
  deviations of smooth linear statistics, for random polynomials and sections. It is not about the GEF and has no lower bound and no
  constants, so it does not touch the paper's claims for the GEF. Citing it next to [ST05, GN19] would give a reader the closest
  analogue (optional O5).
- **[GN19, §8.5] (see Duty 3b and Duty 2, item 6).** An unconditional bound P{|n̄(r,φ)| ≥ λ} ≤ exp(−Cλ²/‖∇φ‖²₂ + O(r² log² r)),
  stated there as derivable from the proof of [GN19, Theorem 8], is in a paper the authors cite but is not mentioned. It does not
  affect the novelty of Theorems 1.1–1.3 and Cor 1.4, but it falsifies the claim that Sodin's bound was the only unconditional estimate
  found. It also falsifies "no explicit statement for smooth h" (it gives −log P ≳ c²r⁴ at t = cr³), and it gives a λ² rate for t ≫ r³,
  stronger than Remark 5.1's λ^{2−o(1)}.
- **Verdict: the main novelty claims are correctly hedged and stand. Three sentences of §1.3 and the framing in §5.5 and Problem 7.3
  must be corrected to account for [GN19, §8.5] (R5).**

## Duty 5 — numerics
Reran both scripts on a copy in `/tmp/audit1_code` (all library thread counts = 1; Python 3, NumPy 2.5.5, SciPy 1.18.1, mpmath 1.3.0).
- `check_constants.py`: 0.6 s, exit 0, **31 `[ok]` lines, 0 failures**; output byte-identical to `code/check_constants.txt`.
- `gram_eigs.py`: 10.8 s; output byte-identical to `code/gram_eigs.txt`.
- Table 1 agrees with the script output after rounding to two significant digits in every cell (all 49 cells and the 1 − ε_L column
  checked); the values at L² = 3 and n = 30, 40 are −5.3·10⁻¹⁶ and −2.1·10⁻¹⁵, correctly printed as "< 10⁻¹⁴". The text of §6 (limit
  ≈ 0.032 at L² = 3.17 against 1 − ε_L = 0.0022; local exponent 1.94 at L² = π; shift check to 14 digits) matches the output.
- The labels in `check_constants.py` follow the paper's numbering (Lemma 2.4, Lemma 3.4(a), Cor. 3.6, Cor. 3.7, Remark 3.8, §4.1,
  Lemmas 4.1, 4.3, Prop. 4.4, Cor. 4.5, Prop. 4.8, Cor. 4.9). The two "Section 7" lines are consistency checks (Gaussian rate between
  the two bounds of Theorem 1.1); §7 does not state them, which is harmless.
- Independent recomputation: `code_audit1/check_audit1.py` (output `code_audit1/check_audit1.txt`; single-threaded, 7 s, exit 0,
  all checks ok) uses other methods than `code/`: ε_L as a direct sum over ℤ² (agrees with ϑ² − 1: ε_L = 0.997772 at L² = 3.17,
  ε₃ = 0.044930, ε_L = 1 at L² = 3.1662866, sup_{a≥4.5} ε e^{a} = 4.04444 ≤ 4.05); E log|b + ζ| and Var log|b + ζ| by radial
  quadrature with the Bessel kernel instead of Jensen's formula (agreement with −γ/2 + Ein(|b|²)/2 to 10⁻¹²; largest variance π²/24 at
  b = 0, far below 2); exact Poisson tails (via incomplete gamma functions) for (P1), (P2) on a grid of (ρ², s); every decimal
  constant of Cor. 3.7, Remark 3.8, Prop. 4.4, Cor. 4.5, Prop. 4.8, Cor. 4.9, Remark 1.5 (π/3.17 = 0.99104); and my own Gram-matrix
  code (λ_min = 5.18·10⁻², 3.32·10⁻², 3.24·10⁻² at L² = 3.17, n = 12, 24, 40; exponent 1.942 at L² = π; translation invariance
  to 3·10⁻¹⁴). It also computes two numbers used under Duty 7: the Gershgorin threshold for the **hexagonal** lattice is covolume
  3.15534 < 3.16629, and L(κ)²/log(1/κ) → 4 (5.44, 4.43, 4.09 at κ = 10⁻³, 10⁻¹⁰, 10⁻⁵⁰ with R₀ = G = 1).
- The paper says (§6) that no proof depends on the numerics; this is true (checked under Duty 1: every constant used in a proof is
  also proved by hand in the text).

## Duty 6 — build, metadata, author line, names
- Scratch build (`/tmp/audit1_build`, three `pdflatex` passes): exit 0 each time; `main.log` has **no** LaTeX/package warnings, no
  undefined references or citations, no overfull or underfull boxes, no "rerun" request. 16 pages.
- The committed `main.pdf` matches the source: `pdftotext -layout` of the committed PDF and of my fresh build are identical; the two
  files have the same size (504077 bytes) and differ in 64 bytes (creation dates and the document ID). md5 sums agree with `STATUS.md`.
- Metadata (`pdfinfo` of the committed PDF): Title = the paper title; **Author "Curated by Paata Ivanisvili"; Creator and Producer
  empty**. Author line in the source: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`;
  no affiliation, address or e-mail.
- The required acknowledgment sentence, word for word as specified in the audit task (not repeated here because of the writing
  rule), is the only sentence of the (unnumbered) Acknowledgments subsection and is directly followed by the bibliography (checked
  in the source, l. 750–753, and in the PDF text, p. 15).
- Name scan of `paper/gef-deviations/` (main.tex, the PDF text, STATUS.md, code/): apart from that required sentence, no company,
  lab, product or agent name appears in the paper or its notes. (The scripts in `code/` set the usual thread-count environment variables of the numerical libraries, a
  technical identifier used the same way across the repository; not a finding.)

## Duty 7 — writing
The paper reads well. The abstract and §1 state precisely what is proved, the quoted question and Theorem T are reproduced exactly,
and every theorem says where its constants come from. The proofs are complete and the constants are explicit and checked. Remark 1.5
says exactly where the interpolation theorem is used, and the conditional Remark 5.1 is labelled in its heading. Sentences are clear,
and I found no typographical errors in the formulas, no undefined symbols, no dangling references, and no overclaiming. The defects
are one gap in the literature discussion (R5, [GN19, §8.5]), four local slips (R1–R4 below: two notation clashes, one wrong
asymptotic in an open problem, and one overstated sentence in §6), and some optional polish.

Checks on the slips:
- R1: in the proof of Lemma 3.4(b), M is first the number of points (`$\{w_1,\dots,w_M\}$ and $b\in\C^M$`) and then the open-mapping
  constant (`there is $M<\infty$`). The last sentence uses both meanings at once: "every finite subset $\{w_1,\dots,w_M\}$ ... at least
  $c_L:=M^{-2}$".
- R2: γ is Euler's constant (§2.1; used in (2.2), Lemma 2.4, Lemma 4.3, Prop 4.4), but §1.3 and Remark 5.1 also use γ for Krishnapur's
  parameter, and Remark 5.1 even says "Krishnapur's theorem with γ = 1".
- R3: Problem 7.2 says the cell side in Cor 3.7(b) is L ≈ √(2 log(1/κ)). With λ = κ, L(κ)² = max{9, 2log(144R₀⁴G²) + 4log(1/κ)}
  ~ 4log(1/κ), so L(κ) ~ 2√(log(1/κ)). My script gives L²/log(1/κ) = 5.44, 4.43, 4.09 at κ = 10⁻³, 10⁻¹⁰, 10⁻⁵⁰.
- R4: §6 says the computation "shows that Gershgorin's theorem alone cannot reach covolumes below 3.1663". The table does not show
  this. It follows from ε_L > 1 for L² < 3.16629, and it is true only for square lattices: for the hexagonal lattice, Gershgorin's row
  sum Σ_{v≠0}e^{−|v|²/2} equals 1 at covolume 3.15534 (`code_audit1/check_audit1.txt`; this agrees with the blind reconstruction).
  Since the Jensen argument works over the cell of any lattice, the general statement is false as written.

## Verdict

**PASS WITH MINOR REVISIONS.** Every theorem, proposition, lemma and corollary is correct, inside the verified list or a
blind-checked BEYOND item, and proved line by line. F1–F4 and G3 are applied. Citations and bibliographic data are right, the numerics
reproduce, and the build and metadata are clean. Required: one literature correction (R5, [GN19, §8.5]) and four local fixes
(R1–R4). None affects a theorem or proof.

Each anchor below occurs exactly once in `main.tex` (md5 55084d3c…). I applied R1–R5, and separately R1–R5 plus O1–O7, to scratch
copies (`/tmp/audit1_rev/apply.py`). Both compile with three `pdflatex` passes, with no warnings, no undefined references and no bad
boxes (16 pages with R only, 17 with R and O).

### Required changes
**R1 (Lemma 3.4(b), proof; two replacements; the letter M is reserved for the open-mapping constant).**
Replace `Hence, for a finite set $\{w_1,\dots,w_M\}$ and $b\in\C^M$,`
by `Hence, for a finite set $\{w_1,\dots,w_N\}$ and $b\in\C^N$,`
and replace `of every finite subset $\{w_1,\dots,w_M\}$ of $L\Z^2$ are at least $c_L:=M^{-2}$.`
by `of every finite subset $\{w_1,\dots,w_N\}$ of $L\Z^2$ are at least $c_L:=M^{-2}$.`

**R2 (Krishnapur's parameter clashes with Euler's constant γ; §1.3 and Remark 5.1; three replacements).**
Replace
`for fixed $\alpha>2$ and $\gamma>0$, $\log\Prob\{n(r)\ge r^2+\gamma r^\alpha\}=-(\frac\alpha2-1+o(1))\gamma^2r^{2\alpha}\log r$`
by
`for fixed $\alpha>2$ and $\tau>0$, $\log\Prob\{n(r)\ge r^2+\tau r^\alpha\}=-(\frac\alpha2-1+o(1))\tau^2r^{2\alpha}\log r$`;
replace
`for fixed $\alpha>2$ and $\gamma>0$, $\Prob\{n(\rho)\ge\rho^2+\gamma\rho^\alpha\}=\exp(-(\frac\alpha2-1)\gamma^2\rho^{2\alpha}\log\rho\,(1+o(1)))$`
by
`for fixed $\alpha>2$ and $\tau>0$, $\Prob\{n(\rho)\ge\rho^2+\tau\rho^\alpha\}=\exp(-(\frac\alpha2-1)\tau^2\rho^{2\alpha}\log\rho\,(1+o(1)))$`;
replace `Krishnapur's theorem with $\gamma=1$ and $\rho=R_0r$` by `Krishnapur's theorem with $\tau=1$ and $\rho=R_0r$`.

**R3 (Problem 7.2; L(κ)² ~ 4 log(1/κ), not 2 log(1/κ)).**
Replace
`which comes from Jensen's inequality over a cell of side $L\approx\sqrt{2\log(1/\kappa)}$ in Corollary~\ref{cor:small}(b).`
by
`which comes from Jensen's inequality over a cell of side $L(\kappa)$ in Corollary~\ref{cor:small}(b), where $L(\kappa)^2\sim4\log(1/\kappa)$ as $\kappa\to0$.`

**R4 (§6; the table does not show the Gershgorin limit, and 3.1663 holds only for square lattices; hexagonal: 3.1553).**
Replace
`This is consistent with Theorem~\ref{thm:seip}, by which lattices of covolume $L^2$ are sets of interpolation exactly when $L^2>\pi$, and it shows that Gershgorin's theorem alone cannot reach covolumes below $3.1663$.`
by
`This is consistent with Theorem~\ref{thm:seip}, by which lattices of covolume $L^2$ are sets of interpolation exactly when $L^2>\pi$. For the square lattices $L\Z^2$, Gershgorin's theorem alone gives no uniform positive lower bound when $L^2<3.1663$, since then $\eps_L>1$.`

**R5 (literature: the unconditional bound of [GN19, §8.5]; five places).**
(a) §1.3, "Conditional deviation inequalities". Replace
`These bounds are conditional, are non-trivial only for $\lambda\gg r\log r$, and do not cover $p=1$; no lower bounds are given.`
by
`These bounds are conditional, are non-trivial only for $\lambda\gg r\log r$, and do not cover $p=1$; no lower bounds are given. Ghosh and Nishry also note \cite[\S8.5]{GN19} that the unconditional bound $\Prob\{|\nbar(r,\varphi)|\ge\lambda\}\le\exp(-C\lambda^2/\|\nabla\varphi\|_{L^2}^2+O(r^2\log^2r))$, $\lambda>0$, can be derived from their proof of \cite[Theorem~8]{GN19}; it is non-trivial for $\lambda\gg r\log r$, that is, for $t=r\lambda\gg r^2\log r$, and it gives no lower bounds.`
and replace `(Theorem numbers of \cite{GN19} refer to the arXiv version.)`
by `(Theorem and section numbers of \cite{GN19} refer to the arXiv version.)`

(b) §1.3, "An Offord-type estimate". Replace
`It was the only unconditional estimate in the range $t\gtrsim r$ that we found.`
by
`Apart from the bound of \cite[\S8.5]{GN19} quoted below, which is non-trivial only for $t\gg r^2\log r$, it was the only unconditional estimate in the range $t\gtrsim r$ that we found.`

(c) §1.3, "What is new" (two replacements). Replace
`we found no unconditional large or huge deviation result for smooth linear statistics of the zeros of the Gaussian entire function other than Sodin's estimate above.`
by
`we found no unconditional large or huge deviation result for smooth linear statistics of the zeros of the Gaussian entire function other than Sodin's estimate and the bound of \cite[\S8.5]{GN19} above, and the latter is weaker than Corollary~\ref{cor:sharp} for $t\ll r^3$.`
and replace
`The order $r^4$ at $t=cr^3$ (Theorem~\ref{thm:huge}(b)) is in the spirit of the known macroscopic results for $n(r)$ \cite{ST05,GN19}, although we found no explicit statement for smooth $h$; the constants $(4/A_\pm\pm\delta)c$ appear to be new.`
by
`The order $r^4$ at $t=cr^3$ (Theorem~\ref{thm:huge}(b)) is in the spirit of the known macroscopic results for $n(r)$ \cite{ST05,GN19}, and a lower bound of order $c^2r^4$ for $-\log\Prob\{\pm r\,\nbar(r,h)>cr^3\}$ follows from the bound of \cite[\S8.5]{GN19}; the matching upper bound and the constants $(4/A_\pm\pm\delta)c$ appear to be new.`

(d) §5.5, before Remark 5.1. Replace
`The following remark shows that this is not sharp there. It relies on a theorem of Krishnapur, which we have not re-proved.`
by
`This is not sharp there: the bound of \cite[\S8.5]{GN19} quoted in \S\ref{sec:known} gives $-\log P_\pm(r,\lambda)\ge C\lambda^2/\|\nabla h\|_{L^2}^2-O(r^2\log^2r)$, and the following remark derives $-\log P_\pm(r,\lambda)\ge\lambda^{2-o(1)}$ from a published theorem of Krishnapur, which we have not re-proved.`

(e) Problem 7.3 (two replacements). Replace `we only know that the order is at least $r^4$ (Corollary~\ref{cor:sharp})`
by `we only know that the order is at least $r^4$ (Corollary~\ref{cor:sharp} and \cite[\S8.5]{GN19})`, and replace
`for $t\gg r^3$, Remark~\ref{rem:krishnapur} gives an upper bound for the probabilities, but we have no lower bounds.`
by
`for $t\gg r^3$, \cite[\S8.5]{GN19} and Remark~\ref{rem:krishnapur} give upper bounds for the probabilities, but we have no lower bounds.`

After R5, `STATUS.md` BEYOND item 6 should record the [GN19, §8.5] correction.

### Optional changes
- **O1 (§1.3; Remark 5.1 is such a transfer).** Replace `do not transfer to $h\in C^2_0$, whose fluctuations are of order $1/r$.` by
  `do not transfer to $h\in C^2_0$, whose fluctuations are of order $1/r$, except for the crude consequence of \cite{Kri06} in Remark~\ref{rem:krishnapur}.`
- **O2 (Lemma 3.4(b); I in the definition of D⁺ is compact).** Replace `a translate of the square $[0,\rho)^2$` by
  `a translate of the square $[0,\rho]^2$`.
- **O3 (Remark 3.8; say which c′).** Replace `\cdot\frac{t^2}{\log(er/t)}$. In the range` by
  `\cdot\frac{t^2}{\log(er/t)}$. So the remark holds with $c'$ the smaller of the two constants, which is $c_h$ of \S\ref{sec:proof-large}. In the range`
- **O4 (issue numbers, as already given for [FH99], [Nis10], [So00]).** Insert `no.~1, ` before the pages of [GN18] and [GN19],
  `no.~2, ` for [Se92b] and [KR60], `no.~6, ` for [Kri06], and `no.~3, ` for [NSV08].
- **O5 (closest analogue on compact manifolds).** Insert, at the end of the "Indicator statistics" paragraph (before the blank line
  preceding `\emph{What is new.}`), the sentence
  ` For random polynomials and sections of line bundles on compact K\"ahler manifolds, Shiffman, Zelditch and Zrebiec \cite[Theorem~1.5]{SZZ08} proved upper bounds $e^{-C_{\delta,\phi}N^{m+1}}$ for macroscopic deviations of smooth linear statistics.`
  and, before `\bibitem[Ts08]{Ts08}`, the item
  `\bibitem[SZZ08]{SZZ08} B. Shiffman, S. Zelditch and S. Zrebiec, \emph{Overcrowding and hole probabilities for random zeros on complex manifolds}, Indiana Univ. Math. J. \textbf{57} (2008), no.~5, 1977--1997; arXiv:0805.2598.`
- **O6 (abstract; Theorem 1.3(a) needs the upper tail bound for all t, including t ≫ r³, which the preceding sentences do not
  state).** Replace `Consequently, the cumulant generating function`
  by `Moreover, the cumulant generating function`.
- **O7 (Remark 1.5; π/3.17 = 0.99104).** Replace `=0.991\cdot\frac4{A_\pm}` by `\ge0.991\cdot\frac4{A_\pm}`.

VERDICT: PASS WITH MINOR REVISIONS (required R1–R5; optional O1–O7).

## Re-review (round 1)
Checked 2026-12-07, 19:06–19:10 UTC. New `main.tex` md5 f81b998390fdf66ea031b1971e4ecbe0 and `main.pdf` md5
48053ab65985d50d79e9817c9150e933 (both confirmed). The pre-round source `/tmp/gd_before_rev.tex` has md5 55084d3c…, the version
audited above. I read `REVISIONS.md` and `STATUS.md`; I did not open `AUDIT_paper_2.md`.

**Diff.** Sixteen lines changed, each replaced one-for-one: lines 61, 95, 162, 177, 183, 185, 187, 194, 350, 354, 362, 707, 710, 730,
739 and 743. The preamble, the acknowledgment and the bibliography are byte-identical to the pre-round source.

**[GN19, §8.5] (lines 177, 183, 187, 707, 743).** I re-read §8.5 in the arXiv TeX (l. 2862–2879). It fixes φ ∈ C²₀ at the start, the
bound is two-sided for λ > 0, it "can be derived from our proof of Theorem 8", and no proof is given. §8 (Discussion) is the last
section before the appendix. So "In their concluding discussion … they also state, without proof" is accurate. The direction of every
inequality is right. The bound is an upper bound for the probabilities, that is, a lower bound for −log P:
- l. 183: "an upper bound of order exp(−Cc²r⁴/‖∇h‖²) for the probabilities in Theorem 1.2(b)" is correct, since
  P{±n̄ > cr²} ≤ P{|n̄| ≥ cr²}. "Non-trivial only for λ ≫ r log r, that is, t ≫ r² log r" is also correct.
- l. 177: the bound is indeed "quoted in the next paragraph"; the conditional-bounds paragraph follows directly.
- l. 187: "both are upper bounds for the probabilities" is correct, and so is "the latter is weaker than Corollary 3.6 for t ≪ r³"
  (Cλ² ≪ r²λ for λ ≪ r²). "An upper bound of this order for the probabilities follows from [GN19, §8.5]; the matching lower bound
  for the probabilities and the constants … appear to be new" is correct: the lower bound for the probabilities is Corollary 4.6.
- l. 707: −log P_± ≥ Cλ²/‖∇h‖² − O(r² log² r) is correct.
- l. 743: "−log P is at least of order cr⁴ (Corollary 3.6), and at least of order c²r⁴ if one uses the remark in [GN19, §8.5]" is
  correct, and for t ≫ r³ both sources indeed give only upper bounds for the probabilities.

**§6 (line 730).** The sentence is correct except for one digit. ε_L = 1 exactly at L² = 3.16628655129571… I computed this with 40-digit
arithmetic, once through θ₃ and once by direct summation over ℤ². Read as a truncated expansion, "3.1662866…" is wrong in the eighth
significant digit, so the "if and only if" fails for 3.16628655… < L² ≤ 3.1662866. The rounded values "3.16629" (line 348) and
"3.1662866" (`code/check_constants.txt`) are fine; the problem is the ellipsis. The rest of the sentence is correct, since ε_L is
strictly decreasing in L. Fix: replace `$L^2>3.1662866\ldots$` by `$L^2>3.1662865\ldots$` (the anchor occurs once).

**Other inserted text.** All correct:
- Lemma 3.4(b) (l. 350, 354, 362): N is now the point count and M only the open-mapping constant. I = [0,1]² is compact, of measure
  1, with a null boundary, as Theorem 3.3 requires. A translate of [0,ρ]² contains at most (⌊ρ/L⌋+1)² ≤ (ρ/L+1)² points.
- Krishnapur's parameter is τ in all three places (l. 185, 710). Problem 7.2 (l. 739) matches my R3 word for word.
- Abstract: "Moreover". l. 95: "A few lines after the theorem" is right; in the survey the quotation starts five lines after the end of
  Theorem 1.4.
- Remark 1.5 (l. 162): the list of uses of Theorem 3.3 matches my Duty 2, item 3. The uses are the lower half of Theorem 1.1(c), the
  lower bounds in Theorem 1.2(a),(b), and the full θ-range in Theorem 1.3(a). "≥ 0.991" is also right.
- l. 185: the sentence on the Krishnapur transfer is right.
- §1.4 (l. 194): "with conditional probability at least 3/4" is right. In the proof of Proposition 4.4,
  E₁ = {∫|Φ̂|² dμ₁ ≤ 8e^{−2s}} has conditional probability at least 3/4 given the well event, and on E₁ the average of ũ is at most
  −s + (3/2) log 2.
- Remark 5.1 (l. 710): "does not extend to t = r^{1+β}" is right.

**Build and metadata.** I built a scratch copy with three `pdflatex` passes. Each pass exited 0, and the log has no warnings, no
undefined references and no overfull or underfull boxes; 17 pages. The committed PDF matches the source: `pdftotext` output is
identical, the file size is the same (506432 bytes), and 68 bytes differ (dates and the document ID). The metadata are unchanged:
Title, Author "Curated by Paata Ivanisvili", empty Creator and Producer, and the same `\author` and `pdfauthor` lines. The required
acknowledgment sentence is unchanged and still directly precedes the bibliography (now on p. 16).

**`STATUS.md` item 6** records the correction accurately. [GN19, §8.5] is cited in §1.3, §5.5 and Problem 7.3, Sodin's bound is no
longer called the only unconditional estimate, and at t = cr³ only the matching lower bound and the constants are claimed as new.

RE-REVIEW VERDICT (round 1): one remaining change. In §6, replace `$L^2>3.1662866\ldots$` by `$L^2>3.1662865\ldots$` (the threshold is 3.16628655…). Everything else passes.

## Re-review (round 2)
Checked 2026-12-07, 19:12–19:13 UTC. New `main.tex` md5 fb3c4b63b1cc60b17208c67b5341ffef and `main.pdf` md5
79c8dc8e4750c812f54e2cbb04007abe (both confirmed). The pre-round source `/tmp/gd_before_rr1.tex` has md5 f81b9983…, the round-1 version.

- **Diff.** The only change is the digit on line 730: `$L^2>3.1662866\ldots$` became `$L^2>3.1662865\ldots$`. Applying exactly
  that replacement to the pre-round source reproduces the new `main.tex` byte for byte. The new value is a correct truncation of
  3.16628655129571…
- **Build.** I built a scratch copy with three `pdflatex` passes. Each exited 0, and the log has no warnings, no undefined references
  and no overfull or underfull boxes; 17 pages.
- **PDF.** The committed PDF matches the source: `pdftotext` output is identical, the size is the same (506432 bytes), and 66 bytes
  differ (dates and the document ID). Its text differs from the round-1 PDF only in this digit.
- **Metadata.** Unchanged: Title, Author "Curated by Paata Ivanisvili", empty Creator and Producer, and the same `\author` and
  `pdfauthor` lines.

RE-REVIEW VERDICT (round 2): PASS.
