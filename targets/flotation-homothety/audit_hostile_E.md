# Hostile audit E — flotation-homothety (N123), fifth pass

Curated by Paata Ivanisvili

Audited: `constructor_E.md` (650 lines, md5 0d6998a42ca36030e8cab710408c4821 as recorded in `AUDIT.md`), with
`paper/flotation-homothety/main.tex` (version 4, read only) and `constructor_D.md` for the cited lemmas. Not read:
`blind_reconstruction_E.md`, `code_blind_E/`. My code: `code_hostile_E/` (no import from `code_E/` or `code_B/`).

Status: FINAL (2026-12-10, 12:15 UTC). The scripts in `code_hostile_E/` (about 1 minute in total, `nice -n 10`, at
most 2 threads) are `constants_hostile_E.py`, `identity_hostile_E.py` (with `geom_hostile_E.py`),
`bounds_hostile_E.py` and `two_scale_hostile_E.py`. Each has its output in the matching `*_output.txt` file.

## 0. Verdict

**VALID WITH FIXES.** I found no fatal, serious or moderate issue. Every step of Lemmas E.1–E.2, Theorem E.3,
Propositions E.4–E.5 and Theorem E.6 was re-derived line by line. Every constant of §§2–6 and every inherited constant
(Γ₃, C₃, c′₀, C′_A) was recomputed by my own interval arithmetic, and every one is confirmed. The exceptions are two
printed decimals that are rounded in the wrong direction (fixes F1, F2), with no effect on any conclusion. There are six
minor fixes in total (§2), all fully specified.

With these fixes, Theorem E.6(b) (uniform C³ local rigidity near ellipses for D ∈ (7/18, ½), neighbourhood
‖h_{AK} − 1‖_{C³} < 1.87·10⁻⁹ independent of D) is proved. Theorem E.3 is a positive answer to Problem prob:tame.

## 1. Per-claim verdicts

| claim | verdict | notes |
|---|---|---|
| Lemma E.1 (a)–(c) | VALID | (c) = lem:chordid(iv) + (b); the strip-area proof also checks. K = −K is essential (§4.1). |
| Lemma E.2 (a)–(c) | VALID | τ″ bound re-derived, including the term t·|d′| and |ϱ′| ≤ a₁ + a₃. |
| Theorem E.3 (= (T2a′) = prob:tame) | VALID | (SA) is exactly d₂ ≤ η₀, λ ≤ λ₀, so the hypotheses are those of prob:tame. K₁, K₂, K₃, C_N confirmed. |
| Proposition E.4 ((T2b) for 0 < λ ≤ sin(κ/16)) | VALID WITH FIXES | F3 (asymptotic order), F4 (range of λ versus rem:conditional). |
| (E3-2s), (E4-2s) | VALID | Step 4 (∂_uΛ, D_uΔ, convex box) re-derived. |
| Proposition E.5 (= (T1), any split) | VALID | the chain of prop:A3 with X₃, X₄ re-derived; α₀, α₃, α₄, A_<, A_>, A₀, A_q confirmed. |
| Prop E.5, Remarks 0 and 1 | VALID | Remark 0 is used with λ ≤ min(κ/2, λ₀), which (SA) gives. |
| Theorem E.6(a) | VALID WITH FIXES | F1 (a printed bound rounded up; γ_u = 2.29·10⁻⁷ unaffected). |
| Theorem E.6(b) | VALID WITH FIXES | F2 (0.349066 → 0.349067), F5 (state h_{AK} ∈ C³). |
| "rem:conditional: hypotheses and conclusion [proved]" (§7) | VALID WITH FIXES | F4: (T2b) is proved for λ ≤ sin(κ/16) only; the conclusion is proved by Theorem E.6 directly. |

## 2. Findings

No fatal, serious or moderate findings.

**Minor (all fully specified):**

- **F1** (§6, line 534). "The four entries are ≥ 10⁻², 1.4673·10⁻⁶, 7.2426·10⁻⁵ and 2.29935·10⁻⁷" is rounded up in
  the last entry. With the enclosures of all constants, 1/(4[4A_>B_>C_LK_Σ + A_qλ₁]) = 2.2993496·10⁻⁷. With the printed
  C_L = 4478.3 and the printed upper bounds of A_>, K₁, K₂, K₃, A_q it is 2.29930·10⁻⁷. *Fix:* replace "2.29935·10⁻⁷"
  by "2.2993·10⁻⁷". The admissible γ_u = 2.29·10⁻⁷ and all later steps are unaffected.
- **F2** (§6, proof of (b), line 574). "π((1 + Γ′)/(1 − Γ′))²/9 ≤ 0.349066" is false in the sixth decimal: with
  Γ′ = 2.2859·10⁻⁷ the value is 0.34906617 (π/9 = 0.34906585). *Fix:* replace "≤ 0.349066 < λ₀" by
  "≤ 0.349067 < λ₀". (The fourth-pass audit found the same kind of slip in D.8.)
- **F3** (§4, line 257). "C_L(κ) = 36.95κ⁻²(1 + O(κ³)) + O(κ^{−1/4})". The relative correction is O(κ²), not O(κ³),
  because n₂_b contains b₁² = 1 + κ²/768 + O(κ⁴). *Fix:* write "(1 + O(κ²))". The leading coefficient is confirmed:
  (n₂ₐn₂_b)^{1/4}κ² = 36.9516 at κ = 0.02, and the limit is 36.95150.
- **F4** (§0 item 3; §4 "Relation to rem:conditional"; §7 ledger row "rem:conditional"). Prop E.4 proves (T2b) only for
  0 < λ ≤ sin(κ/16) ≈ κ/16. rem:conditional states (T2b) for every 0 < λ ≤ κ/2, and it does not follow for
  sin(κ/16) < λ ≤ κ/2: E.4 with a larger κ′ would need Ĝ_k = 0 on a larger set of k. The body text (lines 260–263) says
  this, but the ledger marks all hypotheses of rem:conditional [proved]. Nothing downstream is affected, because
  Theorem E.6 does not go through rem:conditional: it covers λ > λ₁ by prop:A3 and prop:rig3. *Fix:* replace the
  ledger row by "| rem:conditional | (T1) (Prop E.5, Remark 0) and (T2a) (Thm E.3) as stated; (T2b) for
  0 < λ ≤ sin(κ/16) (Prop E.4), not for sin(κ/16) < λ ≤ κ/2; the conclusion (uniform C³ rigidity) by Theorem E.6 |
  [proved] | §§3–6 |", and in §0 item 3 write "(T2b) for 0 < λ ≤ sin(κ/16) [proved, Proposition E.4]".
- **F5** (§6, statement of E.6(b), line 541). The C³ norm presupposes h_{AK} ∈ C³. *Fix:* "If h_{AK} ∈ C³(T) and
  ‖h_{AK} − 1‖_{C³} < γ′_u = 1.87·10⁻⁹ for some A ∈ GL(2), …", as in the paper's thm:local3(a).
- **F6** (§6, lines 547–549). The constant of Prop D.7 is called C″_A, but the paper's prop:A3 and line 11 of
  `constructor_E.md` call it C′_A. *Fix:* write "C′_A (prop:A3; C″_A in `constructor_D.md`)" at its first occurrence
  in §6.

**Remarks (no fix required).**

- (i) In Lemma E.1(c) the hypothesis λ max h < min h can be weakened to 0 < λ < 1, since only |±u₁| < h(θ) is used.
- (ii) Prop E.4's single-mode lower bound shows that the order κ⁻² is optimal. The constant is not: the certified
  36.95κ⁻² is about 6.2 times the single-mode value 6κ⁻². This costs a factor of about 6 in γ_u, which is harmless.

## 3. Constants (my interval arithmetic, `code_hostile_E/constants_hostile_E.py`)

The script uses mpmath interval arithmetic (iv, 50 digits, outward rounding). arcsin, arccos and similar monotone
functions are evaluated at 60 digits and widened by 10⁻⁴⁵. It imports nothing from `code_E/` and was written from the
formulas in `constructor_E.md` and `main.tex`. The output is in `constants_hostile_E_output.txt` (86 OK, 3 FAIL; the
three FAILs are F1 and F2, the latter tested once with the printed C₃ and once with the enclosed C₃). Upper bounds are
printed values that I confirm; the enclosures are shown to 7–10 digits.

| constant | claimed | my enclosure |
|---|---|---|
| S₋ (paper) | ≥ 0.910276 | 0.910276881 |
| C_ℓ, C_α (paper) | 3.26292, 1.53800 | 3.262912444, 1.537993581 |
| δ̄, κ_t, c_τ | 0.01554, 0.01010, 1.14441 | 0.0155352887, 0.0100916080, 1.144409175 |
| K₁, K₂, K₃ | 3.72516, 4.16251, 5.50587 | 3.725158771, 4.162504182, 5.505865302 |
| C_N = max(K₁ + λ₀K₃, K₂) | 5.92751 | 5.927504892 |
| λ₁ = sin(0.091/16) | [5.68746, 5.68747]·10⁻³ | 5.687469337·10⁻³ |
| m_mid, m_hi (κ = 0.091) | ≥ 0.15787, ≥ 0.68167 | 0.1578779735, 0.6816722239 |
| (n₀ₐn₀_b)^{1/4}, (n₂ₐn₂_b)^{1/4} | 7.0, 4462.9 | 6.950091363, 4462.853764 |
| high part 4/(c₁ − πb₁/(2x_c)) | — | 8.396618864 |
| C_L(0.091) | 4478.3 | 4478.200474 |
| A_max, a_W, a_Λ | 1.24625, 4.11353, 93.09236 | 1.246244084, 4.113523242, 93.09235588 |
| e₃₀, e₃<, e₃>, e₃q | 1.40295, 0.23747, 0.63565, 2.70518 | 1.402944183, 0.2374691914, 0.6356467952, 2.705176691 |
| e₄₀, e₄<, e₄> | 2.43295, 0.02918, 0.13017 | 2.432944651, 0.02917744617, 0.1301681146 |
| α₃, α₄, α₀ | 5.45645, 31.67664, 94.77009 | 5.456440721, 31.67663653, 94.77008776 |
| A_<, A_>, A₀, A_q | 2.21998, 7.59166, 179.49268, 14.76064 | 2.219979923, 7.591657111, 179.492673, 14.76063625 |
| Remark 0: A_<, A_>, A₀ | 2.3593, 13.045, 190.76 | 2.359277682, 13.04476926, 190.7553546 |
| Remark 1: 193.2, 79.6 | 193.2, 79.6 | 193.1146322, 79.53633265 |
| C′_A (prop:A3; fourth pass, recomputed: w₀, ξ′₃ by a 400-cell α-sup, C′_E3, C′_E4) | 100.75 | 100.7496103 |
| c′₀/C′_A versus Γ₃ = 2.58·10⁻⁴ | ≥ 2.5806·10⁻⁴ | 2.580645·10⁻⁴ |
| c′₀(Θ_low + Θ_high) (prop:Cprime) | 0.4987 | 0.4986888411 |
| C₃(0.01) (lem:normalise, s = 2.284) | 122.24 | 122.2371812 (C₄ = 357.5727) |
| B_<, B_>, K_Σ | 0.112279, 1.009639, 7.91898 | 0.1122786426, 1.009638182, 7.918977393 |
| A_<B_< | 0.24926 | 0.2492563325 |
| Γ₃λ₁, c′₀/(2A₀) | 1.4673·10⁻⁶, 7.2426·10⁻⁵ | 1.467367·10⁻⁶, 7.242635·10⁻⁵ |
| 1/(4[4A_>B_>C_LK_Σ + A_qλ₁]) | ≥ 2.29935·10⁻⁷ (**F1**) | 2.2993496·10⁻⁷ |
| absorption A_<B_< + (…)γ_u | ≤ ½ | 0.4982397893 |
| Γ′ = C₃γ′_u | 2.2859·10⁻⁷ | 2.285888·10⁻⁷ (printed C₃), 2.285835·10⁻⁷ (enclosed C₃) |
| π((1+Γ′)/(1−Γ′))²/9 | ≤ 0.349066 (**F2**) | 0.3490661696 |
| largest admissible γ′_u (C₃ = 122.24, γ_u = 2.29·10⁻⁷) | 1.87·10⁻⁹ | 1.87336·10⁻⁹ |

The κ-scan of C_L (κ = 0.02 … 0.5) gives C_Lκ² = 36.959, 36.978, 37.01, 37.054, 37.084, 37.593, 41.604, with leading
coefficient 36.9515. This confirms "C_L ≈ 37κ⁻²" and F3.

## 4. Numerical checks (evidence only; `code_hostile_E/`, independent of `code_E/`)

### 4.1 Lemma E.1(c) (`identity_hostile_E.py`, output `identity_hostile_E_output.txt`)

Φ_λ is computed from its definition (eq:Phi) by 48-point Gauss–Legendre quadrature in u. The chord endpoints come from
bisection plus Newton steps, and the θ-derivative is taken spectrally (M = 1024).

- **Symmetric convex bodies far from the disc** (min ϱ between 0.13 and 0.75, h ∈ [0.62, 1.32]; λ from 0.05 up to
  0.85·min h/max h ≈ 0.83). The agreement is 2·10⁻¹³ to 2·10⁻⁹. The exception is the very elongated body S2
  (min ϱ = 0.131), where it is about 10⁻⁶, limited by the Fourier resolution of Φ_λ at M = 1024.
- **Non-symmetric bodies** (odd modes 1, 3, 5). The symmetric form of E.1(c) fails by 0.11, about the size of Φ_λ′
  itself. The general form Φ_λ′ = ½h′ℓ(u₁) − [𝒢(u₁) − 𝒢(0)]/(2λ), with 𝒢(u) = ½[R(β₊(u)) − R(β₋(u))], holds to
  2·10⁻¹³. So the hypothesis K = −K is used, and correctly (it makes 𝒢(θ,0) = 0).

### 4.2 The closed formula for N‴ (Theorem E.3, Step 1; Lemma E.2(a))

N′ from (3.1) is compared with the spectral derivative of N = Φ_λ(1+f) − Φ_λ(1) − L_λf, where Φ_λ comes from
quadrature and L_λ from 64-point Gauss–Legendre quadrature. N‴ = (I) + (II) + (III), computed with τ′, T, τ″, B′, B″
from Lemma E.2(a), is compared with the spectral second derivative of (3.1). The identity T = τ′ − 1 is asserted
pointwise.

On four families (low modes; low plus mode 26; modes 20 and 26; a strongly nonlinear body with d₂ ≈ 0.7, far outside
(SA)) and λ = 0.4, 0.1, 0.03, the relative errors are:

- 10⁻¹⁰ to 4·10⁻⁸ for N′ and 10⁻⁹ to 3·10⁻⁷ for N‴;
- up to 3·10⁻⁵ for the family with amplitudes 3·10⁻⁶, where N ≈ 10⁻¹¹ and floating-point cancellation sets the level.

So the formula of Step 1 is an exact identity, not a small-data approximation.

### 4.3 The inequalities of Lemma E.2(b)–(c) and Theorem E.3 (`bounds_hostile_E.py`, output `bounds_hostile_E_output.txt`)

The test uses seven families of π-periodic f scaled to d₃ = 0.01, including two families with a mode 2, which E.3
allows since it does not assume (N):

- random low modes;
- mode 4 plus a mode near 1/λ;
- a pair of modes near 1/λ;
- a pair of modes near 3/λ;
- mode 2 plus a mode near 1/λ;
- a large mode 2 carrying d₁ plus a mode near 2/λ carrying d₃;
- broadband spectra up to 3/λ.

It takes λ = 0.4, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005, both endpoints, and grids of at least 24 points per period of the
highest mode. The largest ratios to the proved bounds are:

- 0.900 for |T|, 0.872 for |τ″|, 0.978 for |B′| and 0.966 for |B″|. The maxima occur at λ = λ₀, where the bounds,
  which use |u′| ≤ λ₀a₁, are nearly sharp.
- **0.113 for ‖N‴‖ against (K₁d₁d₃ + K₂d₂²)/λ + K₃d₁d₃.**
- 0.446 for ‖N‴‖/[(d₁d₃ + d₂²)/λ]. This ratio saturates as λ → 0 (0.362, 0.419, 0.437, 0.446 at λ = 0.05 … 0.005 for
  the pair near 1/λ) instead of growing.

This agrees with the constructor's figures (0.893, 0.863, 0.966, 0.956 and 0.449).

### 4.4 Kernels of Proposition E.4 (κ = 0.091; same script, Part B)

- **Step 2 kernels.** The kernel of k ↦ max{0, 1 − |k|β₀/a} has minimum ≥ 2.6·10⁻⁷ > 0 and mean 1 for a ∈ {1, 3, 6}
  and λ ∈ {λ₁, 0.004, 0.0031, 0.00125}, all with non-integer a/β₀. Samples of a convex function form a convex sequence,
  so the Pólya/Young criterion applies to every a/β₀; integrality plays no role.
- **True norms versus Carlson.** The true norm of T₂ (L¹ norm of the periodic kernel, by FFT) is 1035.7, 1181.3 and
  1150.3 at λ = λ₁, 0.0025 and 0.00125. The Carlson values are 1417.1, 1387.4 and 1382.2, and the certified bound is
  4462.9. For T₀ the true norm is 1.9, the Carlson value 2.80 and the certified bound 7.0.
- **Single modes.** The single-mode lower bounds max_{|k|>N₀} 1/|m_k| are 579.9, 667.0, 702.1 and 694.1 at
  λ = λ₁, 0.0025, 0.00125 and 0.0005, approaching 6/κ² = 724.6 (the optimality remark in §4).

### 4.5 The two-scale estimates (E3-2s), (E4-2s) (`two_scale_hostile_E.py`, output `two_scale_hostile_E_output.txt`)

The quantities are:

- X₃ = ‖(Φ_λ − Φ₀)″‖, from quadrature values and a spectral second derivative;
- X₄ = osc(𝓔 − Ψ₂), with 𝓔 = λ⁻²(Φ_λ − Φ₀) and Ψ₂ = h³Ξ(θ,0)/6 (lem:psi2).

The test covers four families (low modes; mode 4 plus a mode near 1/λ; a pair near 1/λ; a pair near 3/λ), λ = 0.1,
0.05, 0.025, and four splits: f_< = f, f_< = 0, and V_{N₀}f with κ = 0.091 and κ = 0.5. In all 48 cases the ratios
are ≤ **0.582 for (E3-2s)** and ≤ **0.272 for (E4-2s)**, compared with 0.621 and 0.344 reported by the constructor.
Steps 1–4 hold without (N) and without the equation, as claimed.

## 5. Literature and novelty

Searches: web searches on the homothety conjecture for bodies of flotation, local rigidity, densities near ½ and
Radon limits; the full texts of ANRSY (journal and preprint versions), Zawalski arXiv:2507.11850 and the 2026
Concordia manuscript (Rodriguez Marcondes–Stancu); and OpenAlex lists of all works citing ANRSY (W4406357177: 4
works) and of works since 2024 citing Schütt–Werner 1994 (W2032231817: 15 works).

- **Alfonseca–Nazarov–Ryabogin–Stancu–Yaskin**, Rev. Un. Mat. Argentina 69 (2026) 93–108, Theorem 1.1. For every
  compact I ⊂ (0, ½) there is γ(I) such that origin-symmetric K with (1−γ)B ⊂ K ⊂ (1+γ)B and K^D = λK, D ∈ I, is an
  ellipse. γ degenerates as I approaches ½ (the paper's rem:multipliers explains why their method cannot give
  uniformity). Their Theorem 1.2 (non-symmetric counterexamples with D → ½) shows that symmetry is essential, which
  matches §4.1.
- **Schütt–Werner** (Geom. Dedicata 49 (1994)), **Stancu** (Bull. LMS 38 (2006), C⁴ bodies) and **Werner–Ye**
  (Indiana Univ. Math. J. 60 (2011)) concern the convex floating body for small δ, i.e. D → 0, not D → ½.
- **Olovyanishnikov** (Uchen. Zap. Leningrad. Gos. Univ. 83 (1941)) characterises ellipsoids by central symmetry of all
  sections that cut a fixed volume ratio (n ≥ 3), and by a translation property of parallel sections (Thm 5.6 of the
  2025 survey "Classes of homothetic convex sets", Extracta Math.). Neither is a local rigidity statement near D = ½.
- **Huang–Slomka–Werner** treat Ulam floating bodies, a different notion.
- **Zawalski** (arXiv:2507.11850, 2025) studies homothety between the body of flotation and the body of buoyancy
  (ellipse under a 1/3 affine-arc-length condition). The 2026 Concordia manuscript (Rodriguez Marcondes–Stancu) treats
  very small densities. **FRSY** (arXiv:2610.10229) is about determining bodies by section functions. The remaining
  citers (a 2026 paper on triangular width, surveys, fractal Zindler curves, gravitational illumination bodies) are
  unrelated.
- No work found gives local rigidity near ellipses with a neighbourhood uniform as D → ½ in any C^m with m < 4. The
  paper v4 itself lists the C³ question as open (main.tex lines 1460 and 1497).

**Labels.**

- Theorem E.6(b), uniform C³ local rigidity for D ∈ (7/18, ½) with ‖h_{AK} − 1‖_{C³} < 1.87·10⁻⁹: **NEW AS FAR AS WE
  CAN TELL**. It answers the C³ question stated as open after prob:m2. prob:m2 itself (C²) remains open, as do non-smooth
  Radon limits.
- Theorem E.3, a positive answer to prob:tame: **NEW AS FAR AS WE CAN TELL**. It is a technical estimate; the problem is
  the project's own.
- Proposition E.4: **NEW AS FAR AS WE CAN TELL** as a statement. The tools are classical (Pólya's criterion,
  Bohr–Favard, Carlson's inequality ‖φ̌‖₁ ≤ (‖φ‖₂‖φ′‖₂)^{1/2}, Poisson periodisation).
- Proposition E.5 and (E3-2s), (E4-2s): **NEW AS FAR AS WE CAN TELL** (technical).
- Lemma E.1: an elementary consequence of lem:chordid(iv). Its rotation form, ∫_{τ⁻}^{τ⁺}h′ϱ = ½[R(τ⁺) − R(τ⁻)], is
  a one-line first-variation identity: **NEW AS FAR AS WE CAN TELL, elementary**.

Overall: an incremental but real step. N123 stays PARTIAL (stronger): it is not solved, because uniform rigidity in C²,
non-smooth Radon limits and the global symmetric conjecture remain open.
