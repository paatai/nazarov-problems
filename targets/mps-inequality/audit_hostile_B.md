# mps-inequality — Hostile audit B of `constructor_B.md`

Auditor role: hostile (try to find a fatal error). Date: 2026-12-09.
Audited versions (md5):
- `constructor_B.md` (307 lines) `28cf2adb36c07c40fee668156ff006f9`
- `code_B/`:
  - `bounds_check.py` `2b2381fa…`, `bounds_check.txt` `642cdc72…`
  - `constants.py` `b0cddaf0…`, `constants.txt` `19630ca5…`
  - `dual_check.py` `bef72d2d…`, `dual_check.txt` `5f47f004…`
  - `leak_growth.py` `a9deceae…`, `leak_growth.txt` `59dab53e…`
- Reference: `paper/mps-inequality/main.tex` `c1c8eb5f…`. Its definitions are f_{Λ,a}, W(a) = Σ_j|a_j|/j, ρ, C(1); Ingham is (1.2), and Question 7.1 is the one under test.

Scratch code is in `code_hostile_B/`, run under `nice -n 10` with at most 2 threads:
- `checks_elementary.py` / `.txt`: constants, Lemma 2.6, J-sums, the Hilbert sum, Li₂, the cutoffs, the Bessel constant, and Lemma R for non-polynomial H^∞ functions.
- `dual_indep.py` / `.txt`: an independent implementation of the dual functions of Theorems B, C and D with adversarial phases. It compares radial (Lemma R) and direct evaluations of the leakage.
- `dual_indep_C.py` / `.txt`: the Theorem C dual against off-coset points packed below.

## 0. Verdict

No fatal and no serious error was found. Every proof was re-derived line by line, every constant was recomputed independently, and the three steps the constructor flags as high-risk hold. The minor findings are listed in §1.

| Claim (ledger) | Verdict |
|---|---|
| B1 Lemma R (contour identity), Corollary R′ | VALID |
| B2 Lemma 2.1 (Ingham absorption) | VALID |
| B2 Lemma 2.2 (Bessel, constant 2) | VALID |
| B2 Lemmas 2.4 (MPS pieces, arbitrary ranks), 2.5 (cutoffs), 2.6 (J bounds) | VALID |
| B3 Theorem B, C_B = 251.6 | VALID |
| B4 Theorem C, "C_C = 61.9" | VALID WITH FIXES: the proof gives 61.94, not 61.9 (m1) |
| B5 **Theorem A**, ρ ≥ 1/313.5 on two-block sets; answers paper Q7.1 | VALID (313.4875 ≤ 313.5 is unaffected by m1) |
| B6 **Theorem D**, any lattice run, C_D = 260.1 | VALID |
| B7 **Corollary E**, ρ ≥ 1/(260.1k); ≥ 1/(260.1ρ) − 1 non-integer gaps | VALID |
| §7 numerics, B8 | REPRODUCED exactly; VALID WITH FIXES (wording, m4; F1 label, m5) |
| B9–B11 (sketch / failed / conjecture) | correctly labelled; not audited as theorems |
| B12 openness; novelty | CONFIRMED open; Theorem A and protected runs NEW AS FAR AS WE CAN TELL (§6) |

## 1. Findings

### Fatal
None.

### Serious
None.

### Minor
- **m1 (C_C is rounded down).**
  - Locations: line 18 ("61.9 at the top"), line 160 (Theorem C: "= 61.9 (η = 0.0335)"), line 292 (ledger B4), and §7 line 226 ("C_C = 61.93").
  - With the constant 0.8420 used in the statement, [E_η + 2(0.8420 + 2κ²η)]/(1 − 4κη) equals 61.9352 at η = 0.0335. Its minimum over η is 61.93516, at η = 0.03347.
  - `code_B/constants.py` uses the exact Hilbert constant (1 + π²/6)/π = 0.841909. That gives 61.9348, printed as 61.93.
  - Either way, "C_C = 61.9" is slightly stronger than what is proved.
  - Fix: write C_C = 61.94 (or 62) in all four places.
  - The other constants round up correctly, so Theorem A, Theorem D and Corollary E are unaffected:
    - C_B = 251.5523 at (0.0171, 0.122), minimum 251.5516;
    - C_D = 260.0688 at (0.0167, 0.1201), minimum 260.0686;
    - C_B + C_C = 313.4875 ≤ 313.5.
- **m2 (wrong cross-reference).**
  - Location: line 71, "(paper (1.3); Ingham 1950)".
  - In `main.tex`, Ingham's inequality is (1.2) (`eq:ingham`); (1.3) is the explicit bound of Theorem 1.2(b).
  - Fix: "(paper (1.2); Ingham 1950; see JKSW Thm 1.4)".
- **m3 (state which Ingham inequality is used).**
  - Location: Lemma 2.1, and §0 item 1 (line 23).
  - The text is correct but should forestall the objection that Ingham needs length > 1. Only two inequalities are used:
    - Ingham's L¹–ℓ^∞ inequality. It holds at exactly T = 1/γ with constant ½ (Ingham 1950; JKSW, arXiv 2409.07093, Thm 1.4 and the paragraph after it; improved by Mordell 1957). With T = γ = 1 it reads ∫_I|f| ≥ ½ max|a_λ|, which is the paper's (1.2).
    - The *upper* L² inequality (Lemma 2.2). It holds at every length, with constant |I| + 1/γ = 2.
  - The lower L² Ingham inequality, which fails at T = 1 (paper [In1]), is never used.
  - Fix: add one sentence saying so.
- **m4 (the §7 numerics use random phases only and understate the worst case).**
  - Location: lines 211–221 and 233–236.
  - All runs use random unimodular u_n (line 211). Adversarial phases give much larger, though still admissible, values (see §4):
    - Upward leakage, u_n = (−1)^n, A = [1, a], θ = ½, at (η, ε) = (0.03, 0.25): 1.57 (a = 64) and 1.53 (a = 512), against the quoted "≤ 0.12 for M ≥ 32". At the Theorem B optimum (0.0171, 0.122) the values are 2.82 and 2.70.
    - sup|T^A| for u ≡ 1 and a = 512 reaches 6.19 (η = 0.03) and 6.46 (η = 0.0171), against "≤ 2.79".
    - Downward leakage of T^B, with alternating phases and points packed below in another coset, reaches 0.49, against "≤ 0.14".
  - Every value is within the proved bounds: L_up = 6.76 or 23.5, E_η = 33.8 or 59.0, and the Theorem C leakage bound (1.54 at η = 0.03, 1.62 at η = 0.0335).
  - Alternating phases are exactly the phase pattern of the paper's near-extremal two-block configurations (paper §6.5: consecutive phase differences ≈ π).
  - The A = [1, 16] figures depend on the phase draw: leakage 0.1427 in `leak_growth.txt` against 0.2346 and 0.5587 in `dual_check.txt` for the same block. So "saturates at 0.1427" (line 223) describes one draw.
  - Fix: say "random phases" in each statement and add the alternating-phase figures above.
- **m5 (F1 is mislabelled).**
  - Location: line 239, "F1 [proved/numerical]".
  - The log L growth formula is a heuristic (h(−r) → T^A(−1) and Σ1/s ≈ log L) confirmed numerically to three digits; no proof is given. The ledger (B8, line 298) correctly says "[numerical; analytic sketch]".
  - Fix: relabel F1 "[numerical; heuristic]".
- **m6 (unproved remark).**
  - Location: line 180, "The proof treats the blocks asymmetrically, and that is forced."
  - This is an opinion about this method, not a proved statement.
  - Fix: "and this seems necessary for this method".
- **m7 (the θ → 0 remark is ambiguous).**
  - Location: line 186.
  - Only the upward leakage of T^A, and the T₀ part of the downward leakage, carry a sine factor. The D part of Theorem C(c) does not, and it does not vanish in the integer limit; nor need it.
  - Fix: "the upward leakage of T^A (Theorem B(c)) vanishes in the integer limit".
- **m8 (§10 description of arXiv 2610.31956).**
  - Location: line 282.
  - The paper treats binary perturbations n ± δ on one unit interval, plus a section on Z ∪ (Z + δ) on two unit intervals, and it is L² only. Its being irrelevant to the question is correct.
  - Fix: reword.
- **m9 (precision and wording).**
  - Lemma 2.4 setup (line 97): "continuous on the closed disc" is not needed. Only |g_j| ≤ 1 in 𝔻 is used, and that follows from Re h_j ≥ 0 (Poisson integral of |f_j|). Drop the phrase, or justify it (|f_j| is Lipschitz, so its conjugate function is continuous).
  - Theorem B: add "0 < ε ≤ 1". It is used in log(1 + i/(kε²)) ≤ 2 log(1/ε) + log(1 + i/k).
  - Line 52: "exactly the 1-separated sets with one non-integer gap" should read "at most one"; "and conjugation" is superfluous.
  - Line 79 says the Lemma R check gives "1e−13", but `dual_check.txt` gives a maximum of 3.09e−13. Lines 213 and 286 correctly say 3e−13.

Not a finding against B: the survey (arXiv 2311.17714, lines 1774–1780 of its source) bounds η√2·2^{−j/2}Σ_{r>j}2^{−r/2} = κη2^{−j}, with κ = 3.414, by "3η 2^{−j}". The constructor's Lemma 2.4(ii) correctly uses κ, and its constants are derived independently of the survey's.

## 2. Line-by-line verification of the proofs

- **Lemma 2.1.**
  - ∫_I fT = Σ a_λ∫_I e_λT, and a_λu_λ = |a_λ|, so Re of the Λ′-part is ≥ (1 − ρ₀)Σ|a_λ|w_λ.
  - The Λ″-part is ≤ max|a_λ|·L ≤ 2L∫_I|f|, by (1.2).
  - Finally |∫_I fT| ≤ ‖T‖_∞∫_I|f|. Correct.
- **Ingham at length exactly 1.**
  - JKSW Thm 1.4: for γ-separated real λ_k and T ≥ 1/γ, (1/T)∫_{−T/2}^{T/2}|Σa_ke(λ_kt)| ≥ A₁max|a_k|, and the text after it says A₁ = ½ is admissible at T = 1/γ (Ingham 1950). This is finite at the critical length, with the paper's normalisation.
  - Mordell's elementary proof pairs f with an integer-frequency dual whose sup norm is bounded via partial fractions.
- **Lemma 2.2.**
  - The Selberg majorant gives ∫_I|Σc_ke_{μ_k}|² ≤ 2Σ|c_k|², and duality gives the stated form.
  - Numerically, the largest eigenvalue of [sinc(μ_k − μ_l)] over 300 random packed 1-separated sets with m ≤ 400 is 1.9726 < 2.
- **Lemma R, Corollary R′.**
  - For h = z^k both sides equal (−1)^k sin(πs)/(π(s+k)).
  - h_ρ = h(ρ·) is analytic on a neighbourhood of the closed disc, so its Taylor series converges uniformly there.
  - The limit ρ ↑ 1 holds as stated: h_ρ → h in L¹(T), and dominated convergence applies with ‖h‖_∞r^{s−1}.
  - The branch cut of z^s on (−1, 0] corresponds to the endpoints t = ±½ of I, so e_s(t) = e(t)^s on I. The identity is specific to I = [−½, ½], which is the paper's interval.
  - Corollary R′ follows by Tonelli, using Σ_{s∈Σ}r^{s−1} ≤ Σ_k r^k when s_i ≥ i.
  - Checked with mpmath for a singular inner function, a cutoff times an exponential, and a log/rational function, at s ∈ {0.37, 1.5, 2.9, 3, 7.25}: errors ≤ 1.2e−13. The circle side and the radial side are computed independently.
- **Lemma 2.4.**
  - (i) Injectivity of R gives |Γ_j| ≤ 2^j, and each weight is ≤ 2^{−j}.
  - (ii) ‖h_r‖_2² = c₀² + 4Σ_{k≥1}|c_k|² ≤ 2‖f_r‖_2², and |1 − e^{−w}| ≤ |w| for Re w ≥ 0. Summing gives κη2^{−j/2}.
  - (iii) Concavity gives x ≤ (1 − e^{−ηx})/(1 − e^{−η}) on [0, 1], and the sum telescopes.
  - (iv) **with arbitrary rank offsets (flagged):**
    - For j < j(n), every n′ ∈ Γ_j has R(n′) < 2^{j+1} ≤ 2^{j(n)} ≤ R(n). Monotonicity of R then gives n′ < n, and g_jφ_j − 1 ∈ H^∞ has no negative frequencies, so the term vanishes.
    - For j ≥ j(n), the terms are ≤ β2^{−j}, and Σ_{j≥j(n)} β2^{−j} = 2β2^{−j(n)} < 4β/R(n).
    - Only "R strictly increasing with values in {1, 2, …}" is used, so offsets ℓ and gaps in the ranks are harmless.
    - Numerically, with R = ℓ + i (ℓ up to 3000) the relative own errors are ≤ 0.043, against 4β = 1.117 (§4).
- **Lemma 2.5.**
  - δ/(1 + z + δ) = (δ/(1+δ))Σ(−z/(1+δ))^k gives ‖v_δ − 1‖² = δ/(2+δ). This was checked numerically.
  - |v_δ| ≤ 1 by the maximum principle, since the pole −1 − δ lies outside the disc.
- **Lemma 2.6.**
  - The first bound is trivial.
  - For the second, (1 − x)^K ≤ e^{−Kx}, and ∫_{1/(K+1)}^∞e^{−Kx}dx/x = E₁(K/(K+1)) ≤ E₁(½) = 0.55977.
  - On a grid of K ∈ [0, 10⁵] and δ ∈ [10⁻⁶, 3] (mpmath quadrature), the minimum of (bound − J) is +1.1e−11.
- **Theorem B.**
  - (a) and (b) follow from Lemmas 2.4(iii)–(iv) and 2.5, with β = κη + ε/√2, so 4β = 4κη + 2√2ε.
  - (c) h = z^MT^A ∈ H^∞, and s = μ − M ≥ 1 by 1-separation.
    - |h(−r)| ≤ Σ_n r^{M−n}(1−r)/(R(n)(1−r+δ_{j(n)})), which gives the J-sum.
    - M − n_i ≥ a − i, and δ_{j(n_i)} ≥ ε²/i.
  - **J-sum (flagged).**
    - First range: J/i ≤ 1/((a−i+1)ε²) ≤ 2/((a+1)ε²), with at most (a+1)/2 terms, so the total is ≤ ε⁻².
    - Second range: k = a + 1 − i ≤ ⌊a/2⌋, and 1/i < 2/(a+1). Also Σ_{k≤m}log(1 + a/k) ≤ ∫_0^m log(1 + a/x)dx = a[t log(1+1/t) + log(1+t)] ≤ 0.95477a, since the bracket increases in t. The total is ≤ 2 log(1/ε) + 0.56 + 1.91.
    - Numerically, the J-sum (with δ = ε²/(ℓ+i), a ≤ 4000, ℓ ≤ 10⁶) is at most 0.046, 0.139, 0.233, 0.393, 0.414 of the bound for ε = 0.05, 0.12, 0.2, 0.5, 0.9. The bound is valid and loose by a factor of at least 2.4.
  - (d) is Lemma 2.1.
- **Theorem C.**
  - (b) Ŝ(−n) = u_n/R(n) + O(4κη/R(n)) by Lemma 2.4(iv) with φ_j = 1.
  - (c) T₀ part: θ + n − λ_k ≥ s + k, and Σ_{k<a}1/(s+k) ≤ 1/s + log(1 + a/s). Σ_s 1/(s(a+s)) = H_a/a, and the decreasing summand gives ≤ ∫_0^∞log(1+1/y)dy/(1+y) = Li₂(1) = π²/6. The total is (1 + π²/6)/π = 0.84191 ≤ 0.8420. The exact sums (digamma) are 0.3183 (a = 1), 0.4933 (a = 10), 0.5204 (a = 100), 0.5234 (a = 10⁴), all below the bound, which is asymptotically sharp.
  - **D part with a = |Λ₁| points (flagged).**
    - ‖D‖_2 ≤ Σ_{j≥j₀}κη2^{−j/2} = κ²η2^{−j₀/2}, with 2^{j₀} ≤ a + 1 < 2^{j₀+1}, because R ≥ a + 1.
    - Lemma 2.2 on I, with ‖D‖_{L²(I)} = ‖D‖_{L²(T)}, gives √(2a)·κ²η·√(2/(a+1)) < 2κ²η.
    - The a-dependence cancels exactly. Correct.
- **Theorem A.**
  - Normal form: α = 0, θ ∈ [0, 1), and min B ≥ M + 1 by integrality.
  - Theorem B weights 1/r_A, Theorem C weights 1/(|A| + r_B), and these are the global ranks. Adding them gives W ≤ (C_B + C_C)∫_I|f|.
  - Λ_M^θ (paper Thm 4.3) is the case A = {0, …, M−1}, B = {M, …, 2M−1}. So Q7.1, inf_M inf_a ρ(Λ_M^θ, a) > 0, is answered positively and uniformly in θ.
- **Theorem D.**
  - First range: J/(ℓ+i) ≤ 1/((a−i+1)ε²).
  - Second range: [2 log(1/ε) + 0.56]/(ℓ+i) ≤ [⋯]/i, and log(1 + x/k)/x decreases in x, so the bounds reduce to the case ℓ = 0.
  - Downward: the T₀ part is the same Hilbert sum with a → ℓ. The D part is ≤ 2κ(κη + ε/√2) = 23.31η + 4.83ε.
- **Corollary E.**
  - Theorem B applies to R₁ (everything else lies above it), and Theorem D or Ingham applies to R_i for i ≥ 2, where Σ_{r=ℓ+1}^{ℓ+a}1/r ≤ log(1 + a/ℓ).
  - C_B + (k−1)C_D ≤ 260.1k, and k − 1 equals the number of non-integer gaps. All three bullets follow.

## 3. Reproduction of `code_B`

All four scripts were rerun from copies in /tmp. The outputs `bounds_check.txt`, `constants.txt`, `dual_check.txt` and `leak_growth.txt` are **byte-identical** to the stored files.

Every number quoted in §7 matches the stored outputs:
- sup 2.753 (cut);
- own errors 0.127 (B) and 0.013 (C);
- cut leakage ≤ 0.1166 for M ≥ 32, ≤ 0.0633 for M ≥ 128, and 0.5587 for M = 16;
- 0.0020 / 0.0036 / 0.0193 at θ = 0.05 / 0.95 / 0.25;
- leakage of T^B ≤ 0.1324;
- the leak_growth sequences and slope 0.765 against the prediction 0.766;
- J-sum saturation values and Hilbert sums;
- 0.0528 / 0.0203 / 0.0214 / 0.0047.

## 4. Independent numerical checks (`code_hostile_B/dual_indep*.txt`)

The dual was implemented independently on a grid of 2^19 points. The h_j are analytic completions computed via the FFT, and g_j(−r) is evaluated from the power series of Σh_r. The upward leakage is computed in two independent ways: the Lemma R radial integral on 1464 graded Gauss–Legendre nodes, and the direct pairing Σ_kŜ(k) sinc(μ + k). They agree to ≤ 4.4e−9 at s ∈ {1.5, 2.25, 10.5, 77.3, 400.5}.

| setting | sup (≤ E_η) | rel. own error (≤ 4β) | leakage | radial Cor R′ | J-sum / π | proved bound |
|---|---|---|---|---|---|---|
| Thm B, (0.0171, 0.122), alt, a = 64 | 4.21 (59.0) | 0.057 (0.579) | 2.818 (θ = ½, 2^15 lattice pts) | 2.867 | 2.921 | L_up = 23.51 |
| Thm B, (0.0171, 0.122), alt, a = 512 | 4.69 | 0.061 | 2.703 | 2.887 | 2.948 | 23.51 |
| Thm B, (0.0171, 0.122), u ≡ 1, a = 512 | 6.46 | 0.048 | 0.008 | 0.013 | 2.948 | 23.51 |
| Thm B, (0.03, 0.25), alt, a = 64 / 512 | 3.43 / 3.47 (33.8) | 0.154 / 0.161 (1.117) | 1.571 / 1.528 | 1.595 / 1.581 | 1.636 / 1.623 | 6.76 |
| Thm D, (0.0171, 0.122), alt, a = 64, ℓ = 100 | 0.49 | 0.013 | up 0.295, down 0.161 | 0.767 | 0.769 | up 23.51, down 1.83 |
| Thm D, (0.03, 0.25), alt, a = 512, ℓ = 1000 | 0.41 | 0.028 | up 0.138, down 0.176 | 0.503 | 0.504 | up 6.76, down 2.75 |
| Thm C, η = 0.0335, alt, a = 500, b = 16384, off-coset τ = ½ | 3.36 (30.4) | 0.050 (0.458) | T₀ 0.5115, D 0.017 | — | — | T₀ 0.5279, D 0.780 |
| Thm C, η = 0.0335, alt, a = 10, b = 4096, τ = ½ | 5.47 | 0.065 | T₀ 0.456, D 0.017 | — | — | T₀ 0.617, D 0.745 |

What the table shows:
- No observed quantity exceeds its proved bound.
- For alternating phases the actual leakage almost equals the radial integral of Corollary R′, which almost equals the J-sum. So the chain leakage ≤ Corollary R′ ≤ J-sum is essentially sharp for this dual. The only slack is the elementary estimate of the J-sum by L_up, about a factor of 8 at ε = 0.122. This supports the constructor's remark (line 230) that a sharper J-sum estimate would lower C_B.
- The T₀ bound of Theorem C is attained up to about 3%.
- The `Thm C` rows in `dual_indep.txt` place Λ₁ in the coset of θ + B, so they test only the D part (the T₀ part vanishes there). The off-coset test is `dual_indep_C.txt`.

## 5. Attempts to break the argument (all failed)

1. **Rank offsets and gaps in Lemma 2.4(iv).** The proof uses only that R is strictly increasing and integer-valued. Numerically, with R = ℓ + i and ℓ up to 3000, the relative own errors stay below 4β.
2. **Upward leakage with coherent phases.** u_n = (−1)^n makes z^Mf_j coherent along the radius, which nearly saturates Corollary R′ and the J-sum. L_up still has a margin of about 8.
3. **Sparse and real neighbours.** These stay within the bounds:
   - 300 reals with gaps 1 + Exp(0.02) above the run (Theorem B);
   - ℓ ∈ {100, 1000, 3000} reals packed below and 1000 above (Theorem D).
4. **Downward leakage with packed off-coset points and coherent phases.** The T₀ part reaches 97% of its bound, so the bound is asymptotically sharp but valid. The D part stays at ≤ 6% of its bound.
5. **Lemma R beyond polynomials.** A singular inner function with an essential singularity on T, and products with the cutoffs, satisfy the identity to 1e−13.
6. **Ingham at T = 1, and the paper's normalisation.** This is a published theorem with constant ½ (§2). The failure of the L² inequality at T = 1 is irrelevant, because only an L² upper bound is used.
7. **Constants.**
   - Recomputed with mpmath, plus a numpy grid search over η ∈ [0.005, 0.07] and ε ∈ [0.05, 0.25]. The minima are C_B 251.5516, C_C 61.9352, C_D 260.0686 (only m1 is off).
   - The derived constants check out: κ = 3.414214, 2κ² = 23.3137, √2κ = 4.8284, (1 + π²/6)/π = 0.841909, 0.954771 ≤ 0.955, E₁(½) = 0.559774.

## 6. Novelty and openness

Sources read:
- Nazarov's St. Petersburg paper (English TeX in `data/pdf/arch_smith.tex`). It handles T > 1 with windows and diagonal dominance; there is no Ingham-absorption, run-wise or two-coset argument.
- Konyagin 1981 and MPS: integer frequencies only.
- JKS (Δ ≥ 72), JS (C(1+δ) ≥ cδ^{15/2}), and JKSW (2409.07093: gaps → ∞; T = 1/γ "an open question").
- The survey 2311.17714 (proof in §3, and its open problems): T = 1 is listed as open, with no two-coset result.
- Hudson–Leckband: the mean over the whole line, not an interval.
- Erdélyi, arXiv 1006.4323: sup-norm bounds on short intervals, not relevant.

Web searches on 2026-12-09 covered:
- MPS with non-integer frequencies and unions of two arithmetic progressions at the critical length;
- the Littlewood L¹ problem for 1-separated real frequencies on an interval of length 1;
- Z ∪ (Z + θ) L¹ bounds;
- Nazarov T = 1.

They returned only the items above.

Recent arXiv items (sources only in /tmp):
- 2612.11148: integer polynomials with |a_k| ≥ 1;
- 2610.14981: uses JKS at T ≥ 72;
- 2610.31956: L² only (m8).

None addresses the weighted L¹ inequality at T = 1.

Conclusions:
- **Novelty: Theorem A, the protected-run principle (Theorems B–D) and Corollary E are new as far as we can tell.** The mechanism (an MPS dual on one run, upward leakage via the radial identity with cutoffs at z = −1, cross-block errors absorbed in ℓ¹ by Ingham's ℓ^∞ bound) does not appear in these sources.
- **Openness:** Nazarov's question C(1) > 0 remains open. Theorem A covers only sets with at most one non-integer gap, and Corollary E degrades with the number of runs. The constructor states this correctly (lines 32–37 and 270–271).
