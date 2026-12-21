# Hostile audit A — target `bang-degree` (N143, N144, N145)

Curated by Paata Ivanisvili.

Audited object: `targets/bang-degree/constructor_A.md`, md5 `4c717c823285eeaed30b966b4b23a32c`, 610 lines, v4, and `code_A/`.
Role: hostile auditor (ROLES.md). I did not read `blind_reconstruction_A.md`. I read `blind_statements_A.md` (claims B1–B10)
only to align numbering. My checks are in `code_audit_A/` (numerics are evidence only).

Status log (America/Los_Angeles):
- 2026-12-20 23:59 PST — file created; audit in progress. Sections below are filled in incrementally.
- 2026-12-21 00:09 PST — first pass by hand through §0–§5 done; interim findings appended (section "Interim findings").
- 2026-12-21 00:21 PST — literature check and the executable checks in `code_audit_A/` done; results appended.
- 2026-12-21 00:33 PST — final audit appended: items 1–10, verdicts, exact fixes F1–F4, novelty, recommended sheet wording.
  The constructor file was re-checked at 00:33 (md5 unchanged). `blind_reconstruction_A.md` now exists; I have not opened it.

**Bottom line.** No result is INVALID. VALID WITH FIXES: Prop. 5.4 (F1: invoke NSV Theorem B with any integer
n ≥ max(𝔫_f, 1), since the literal statement fails for 𝔫_f = 0; the statement of Prop. 5.4 is unchanged), Cor. 4.9(iv)
(F2, wording of "best possible distortion"), Rem. 5.3 (F3, ⌊Cen⌋ citation), and the Remark after Lemma 4.7 (F4, unproved
"exactly when"). Everything else is VALID, including the main N145 results (Lemma 4.12, Lemma 4.7, Thms 4.8 and 4.13).

## Plan
1. Reading of N145 (admissible classes, log-convexity, constants, other readings).
2. Lemma 4.12 (Claims 1, 2, gain, three ranges, constants) and Corollary 4.6 via Theorem 4.13.
3. Lemma 4.7 (window lemma), line by line.
4. Theorem 4.8, Lemma 4.1(d).
5. Proposition 4.4, Theorem 4.3.
6. Dichotomy (Corollary 4.9(iii), Theorem 4.13).
7. Corollary 4.9(iv), Corollary 5.2(b),(c).
8. Proposition 5.1, Corollary 5.2(a), Remark 5.3.
9. Propositions 5.4, 5.5.
10. Literature and novelty.

## Interim findings (00:09 PST; to be superseded by the final sections below)
- Source quotes in §0 checked against arXiv:math/0208233v2 (`version7.tex`): (1.2)–(1.8), the definition (1.6), the
  regularity definition and the N145 sentence are quoted correctly.
- Hand check, line by line, with no error found so far: Lemma 4.1(a)–(e), Lemma 4.2, Theorem 4.3, Proposition 4.4 (D_δ, H, J,
  J′), Lemma 4.5, Remark 4.10, Lemma 4.12 (Claims 1–2, gain, three ranges), Corollary 4.6, Lemma 4.7 (steps 1–4, R_L → 0),
  Theorem 4.8, Theorem 4.13.
- **Issue found (Prop. 5.4):** NSV Theorem B, as literally stated, is false when 𝔫_f = 0 (Γ(0) is undefined and the
  exponent 0 would give ‖f‖_I ≤ ‖f‖_E). Example: A(1) = 1/e, A non-decreasing, f = 1/2 + 0.3x; then 𝔫_f = 0 but
  ‖f‖_{[0,1]} = 0.8 > 0.53 = ‖f‖_{[0,0.1]}. The NSV proof uses (4.1) with n = 2𝔫_f − 1 ∈ ℕ, so it needs 𝔫_f ≥ 1; it also
  works verbatim with 𝔫_f replaced by any integer n ≥ max(𝔫_f, 1). Prop. 5.4 must invoke Theorem B in that form (the
  constructor's n = max(𝔫_f, 𝔫_g, 1) is the right quantity, but the displayed first inequality uses 𝔫_f itself).

- 00:18 PST, literature (sources downloaded to /tmp, not to the repository): [Rai1] = arXiv:2606.08183 (Def. 2.5, Lemma
  2.6, Lemma 2.8, Prop. 5.2, App. A Props. A.1, A.3), [Rai2] = arXiv:2610.21725 (Def. 2.4, Rem. 2.5, Prop. 3.3), [Rai23] =
  arXiv:2208.04006 §6.1–6.2, [RS] = arXiv:1210.5102 Prop. 3.1, Thm. 3.2: the constructor's descriptions are accurate,
  except that [Rai23, §6.1] gets ⌊Cen⌋ (with an unspecified conversion constant C), not ⌊en⌋, for complex polynomials.
  New item from my own search: Bhowmik–Pradhan, arXiv:2606.04530 (2026), use the NSV Bang degree on balls in charts of
  a quasianalytic manifold, with unspecified dilation constants (L, h); no comparison of Bang degrees under a change of
  variables. Also related but different: composition operators on Gelfand–Shilov classes (arXiv:2301.06353), which
  give lower bounds for compositions with polynomials, driven by growth at infinity.

- 00:21 PST, executable checks (all in `code_audit_A/`, run with `nice -n 10`, one core; outputs in `*_out.txt`):
  - `check_bang_sums.py`: Lemma 4.1(c) for A = j/r (r = 0.5, 1, 2; 244 values of L each): no violation. Cor. 4.9(iv)
    two-sided bounds for A = j log(j+e) at θ = e, 1.5e and 3 ≤ L ≤ 640: all hold; log N/log L = 15.157 at L = 640
    (e^e = 15.154). Lemma 4.1(d): log(N^(1.2e)/N^(e)) grows (15.9 at L = 3, 70.7 at L = 640). For
    A = j log(j+e) loglog(j+e^e): loglog N − e^e loglog L = 7.6, 2.1, 0.63, 0.07, 0.0035 at L = 3, 8, 20, 100, 1000.
  - `check_markov_chebyshev.py`: T_d^(j)(1) formula exact (sympy, d ≤ 16); Markov equality for T_d at every order;
    Nelder–Mead never beats the Markov bound; Λ(d) − 2 arcsinh(√r) d = −6.5 at d = 10^5 (O(log d)); log T_d(1+2r) − Λ(d)
    in [0, log(d+1)]; maximal Bang degree / (e^{e/r} 2 arcsinh(√r) d) = 0.9999 at d = 10^5; max of the Green function on
    ∂G_r equals arccosh(1+2r) = 2 arcsinh √r, attained at 1+r; Bernstein–Walsh on 600 random polynomials; for
    A = j log(j+e), log N_A(e^{−Λ(d)})/log Λ(d) → e^e.
  - `check_window_lemma.py`: no violation of S_{A′} ≤ S_A/q + R(L,N) over greedy-extremal and random admissible A′ for
    A = j log(j+e), j log²(j+e), j^{1.5}; the worst defect sup(S_{A′} − S_A/q) decreases with L (j log j, q = 1.5:
    0.18 at L = 10, 0.066 at L = 3000, about C/log L); control A = j: the defect tends to ≈ 0.48, not to 0, as the
    Remark after Lemma 4.7 says.
  - `check_lemma412.py`, `check_misc.py`: see item 2 and item 9 below.

---

# Final audit (00:30–00:33 PST)

Everything below was checked by hand unless marked "numerics". Numerics are evidence only. Notation follows
constructor_A.md: W_j = sup_{f∈C_A} ‖(f∘φ)^{(j)}‖, κ = max|φ′|, N_A^{(θ)}(e^{−L}) = max{N : Σ_{L<j≤N} 1/A(j) < θ}, N_A = N_A^{(e)}.

## Item 1. Reading of N145
- **Faithful.** The sheet asks for a class C_{A_φ} "depending on φ and A", in the notation of N143 (normalized, log-convex,
  M_0 = 1), containing f∘φ for all f ∈ C_A. The constructor's admissible classes (log-convex M′ with M′_0 = 1 and M′_j ≥ W_j;
  A′ may take the value +∞) are exactly these. Classes depending on f are excluded by the sheet's wording.
- **Lemma 4.1(e) is correct.** Both Bang degrees depend only on ‖f‖ = ‖f∘φ‖ (φ is a bijection of [0,1]), and the constants
  f ≡ ε lie in C_A. So a linear bound in one admissible class is equivalent to N_{A′}(ε) ≤ C N_A(ε) + C′ for all ε ∈ (0,1].
  N145 is therefore a comparison of thresholds, and the negative results are witnessed by constants. This is inherent in the
  question, not a weakness of the proof.
- **Without log-convexity N145 is trivial** (confirmed; `check_misc.py` (b)). Take M′_j = W_j for even j and
  M′_j = max(W_j, eW_{j+1}) for odd j. Then M′ ≥ W and M′_0 = 1, and every even index contributes a term ≥ e to the Bang sum,
  so 𝔫_{f∘φ} ≤ ⌊log(1/‖f‖)⌋ + 1 ≤ 𝔫_f + 1. Log-convexity, which is part of the sheet's notation, is what makes N145 meaningful.
- **Other readings.** Allowing M′_0 = μ > 1 (the window then starts at log(μ/‖f‖)) changes S_{A′} by at most
  (log μ + 1)/A′(⌊L⌋+1) → 0, so §4 is unchanged. Computing both degrees in the same class is vacuous (both equal N_A(‖f‖)),
  as §7 of the constructor says. Diffeomorphisms between subintervals reduce to the same problem after affine rescaling.

## Item 2. Lemma 4.12, and Corollary 4.6 via Theorem 4.13
Checked line by line. No error.
- *Construction.* Inside the δ_0-window Ψ′ ≤ κ′ ≤ (1−η)φ′; outside it Ψ′ ≤ κ′e^{−νδ_0²} ≤ (1−η) min φ′. So θ′ ∈ (0, 1−η], and
  the Cauchy estimates give θ̂_y(r) ≤ (1−η)r + C_θr² for r ≤ r_0 = ρ_1/2.
- *Claim 1.* With u = −iv, iλΨ(x_0+h) = λκ′∫_0^{ih} e^{νv²}dv. The coefficients of E(s) satisfy b_n ≥ (λκ′)^n/n!, since E is
  e^{λκ′s} times a series with non-negative coefficients and constant term 1. Hence (d/dx)^n e^{iλΨ}(x_0) = n! b_n i^n and
  (f_j∘φ)^{(j)}(x_0) = a j! b_j ≥ κ′^j M_j e^{−E}.
- *Claim 2.* The majorant step |[h^k]e^{iλF}| ≤ [h^k]e^{λF̂} ≤ r^{−k}e^{λF̂(r)} is correct; G(k) ≥ 1 by log-convexity.
- *Gain.* m = ⌈eλ/K′⌉ satisfies j < m ≤ ηλ/(2C_θ) under the stated conditions on j_0. In log G(k) ≥ Σ_{i=m}^k log(K′i/λ), the
  dropped terms i ∈ (j, m) equal log(A(i)/A(j)) ≥ 0, and A(i) ≥ K′i for i ≥ m > j ≥ i_*. The sum dominates the integral
  because the integrand is increasing, and the boundary term at t = m − 1 is ≤ 0 because K′(m−1)/λ ≤ e. So
  log G(k) ≥ k(log(K′k/λ) − 1) for k ≥ m.
- *Three ranges.* (i) k ≤ ηλ/(2C_θ), which is ≤ λr_0 since C_θ ≥ η/(2r_0): C_θk²/λ ≤ ηk/2 and max_k(½log k − ½ηk) ≤ ½log(1/η),
  so the exponent is ≤ −E + 1 + ½log(1/η) = 0. (ii) ηλ/(2C_θ) < k ≤ λr_0: log G(k) ≥ k(log(K′η/(2C_θ)) − 1) = k(1 + C_θr_0)
  ≥ 1 + ½log k + C_θr_0k. (iii) k > λr_0: the bracket log(1/r_0) + 2 + C_θr_0 − log K′ is ≤ 0 because 2C_θ/η ≥ 1/r_0.
  k = 0: a ≤ e^{−E} ≤ 1. All conditions on j_0 hold for large j because A(j)/j → ∞.
- *Corollary 4.6 via Theorem 4.13.* For 1 < q < κ, choose η and κ′ with q < κ′ < (1−η)κ, and x_0 with φ′(x_0) = κ (φ is
  increasing, WLOG as stated in §2). Then W_j ≥ κ′^jM_je^{−E} ≥ q^jM_j for j ≥ j_2. For 1 ≤ j < j_2, W_j > 0: use f = εy^n with
  n = 1 if φ is not a polynomial and n = j if it is (a polynomial φ ∉ {x, 1−x} has degree ≥ 2). W_0 = 1. So
  c = min(1, min_{j<j_2} W_j/(q^jM_j)) > 0, and no regularity of A(j)/j is used.
- *Numerics* (`check_lemma412.py`). This is an independent implementation: Taylor series in the y-variable built from the
  closed-form series of φ^{−1}, versus the x-variable used in code_A. It reproduces the constructor's §4.11 values exactly
  (E_eff = 0.746, 1.145, 1.641, 2.294, 2.773, 3.163 and R_j = 1.384, …, 1.406 for j = 10, …, 160).
  - With slack η = 0.25 (κ′ = 1.1), the measured loss E_eff is negative and decreasing for A = j², j^{1.5}, j log²(j+e) and
    j log(j+e): E_eff(160) = −42.7, −40.0, −41.1, −31.2, against the claimed E = 1.69.
  - With η = 0.1, κ′ = 1.3 and A = j log(j+e): E_eff falls from 0.23 at j = 10 to −9.5 at j = 160 (E = 2.15).
  - Claim 1 (j! b_j ≥ (λκ′)^j) holds in every run.
  This is the lemma's mechanism: the slack (1−η)^k beats the curvature term C_θk²/λ. With η = 0.01 the loss still grows in
  the tested range, which is pre-asymptotic, as the constructor says.

## Item 3. Lemma 4.7 (window lemma)
Checked line by line. No error.
- ω(t) = Σ_{i≤ν(t)} log(t/A(i)) = ∫_0^t ν(u)du/u holds because the increments are non-increasing; the same holds for A′, which
  needs A′ non-decreasing and M′_0 = 1 (both part of admissibility). M′ ≥ cq^jM gives ω′(u) ≤ ω(u/q) + ℓ.
- Step 1: S_{A′}(L,N) = ∫_0^∞ (min(ν′(u),N) − L)_+ u^{−2}du; the integrand is 0 for u < a′, ≤ ν′(u) and ≤ N. Values A′ = +∞ are
  not counted by ν′ and contribute 0. If T ≤ a′ then S_{A′} ≤ N/T ≤ R(L,N).
- Step 2: integration by parts (d(ω′/u) = (ν′ − ω′/u)du/u), dropping −ω′(a′)/a′ ≤ 0, then v = u/q.
- Step 3: ∫_α^β ω v^{−2} = ω(α)/α − ω(β)/β + ∫_α^β ν v^{−2}, and ∫_α^β ν v^{−2} = Σ_{A(j)≤β}(1/max(α,A(j)) − 1/β)
  ≤ ν(α)/α + Σ_{α<A(j)≤β} 1/A(j).
- Step 4: split into j ≤ L (at most L terms, each < 1/α), L < j ≤ N (≤ S_A(L,N)), and j > N with A(j) = A(N) (at most ν(A(N))
  terms).
- R_L → 0 uniformly in A′. Indeed n/A(n) → 0; ω(t)/t → 0 and ν(t)/t → 0 because ν(t) ≤ j_K + t/K; α ≥ c g_{L+1} because
  a′^{L+1} ≥ M′_{L+1} ≥ cq^{L+1}M_{L+1} and c ≤ c^{1/(L+1)}; and g_n/n → ∞.
- *Numerics* (`check_window_lemma.py`). No violation of the inequality, over greedy-extremal A′ (A′ = a′ up to a touching index,
  then the smallest admissible values, scanning a′) and random admissible A′, for A = j log(j+e), j log²(j+e), j^{1.5} and
  L ≤ 3000. The worst defect sup(S_{A′} − S_A/q) decreases with L. For the control A = j it tends to (e−2)/q ≈ 0.479
  (q = 1.5), which matches the greedy computation (1/q)·max_t[e(1 − 1/t) − log t] = (e−2)/q.

## Item 4. Theorem 4.8
Checked. No error.
- q ∈ (max(1, θ/e), κ) makes e − θ/q > 0. c (Cor. 4.6) depends only on (A, φ, q) and R_L only on (A, q, c), so ε_θ depends only
  on (A, φ, θ) and the bound is uniform over admissible classes.
- Case N = ⌊L⌋ is Lemma 4.1(a). Otherwise S_A(⌊L⌋,N) = S_A(L,N) < θ (integer indices) and S_{A′}(⌊L⌋,N) < e.
- inf_{A′} N_{A′}/N_A → ∞ follows from Lemma 4.1(d) with θ ∈ (e, κe). Lemma 4.1(d) needs only A(j)/j → ∞; its proof
  (S_A(L, K(n+1)) < θ + K(n+1)/A(n+1)) is correct.

## Item 5. Proposition 4.4 and Theorem 4.3
Checked. No error.
- *Prop. 4.4.* The k-th term of Lemma 4.2 equals M_j b^j Π_{i=k+1}^j p_i with p_i = i/(A(i)br) → 0. The three cases bound the
  sum by 2 + KP; the stated D_δ = 2 + KP2^K is also valid. b ≤ κ + δ/2.
  The class A^φ_δ is non-decreasing. For j ≤ J, M^φ_j = H^j ≥ D_δ(κ+δ/2)^jM_j. For j > J, M^φ_j ≥ (κ+δ)^jM_j (using
  H ≥ (κ+δ)A(J) and A(J)^J ≥ M_J) ≥ D_δ(κ+δ/2)^jM_j ≥ W_j. Since A → ∞, A^φ_δ = (κ+δ)A eventually, and Lemma 4.1(b) gives
  N_{A^φ_δ} = N_A^{((κ+δ)e)} for ε ≤ e^{−J′}.
- *Thm 4.3.* Lemma 4.2 with α(κr + C_φr²) ≤ ½ gives |(f∘φ)^{(j)}| < j!r^{−j}. Then apply Lemma 4.1(c) with α = 1/r, and
  L ≤ ⌊L⌋ + 1 ≤ N_A + 1.

## Item 6. Dichotomy and the remaining gap
Correct.
- Thm 4.3 covers every A with sup_k(M_k/k!)^{1/k} < ∞. This includes some A with A(j)/j unbounded (sparse spikes followed
  by long plateaus). Thm 4.13 covers A(j)/j → ∞.
- So, within "A(j)/j bounded or → ∞" and φ ∉ {x, 1−x}, a linear bound holds iff sup A(j)/j < ∞. For φ ∈ {x, 1−x}, A′ = A works.
- Remark 4.10's reduction (almost increasing ⟹ bounded or → ∞) is correct.
- The gap is exactly the quasianalytic A with sup_k(M_k/k!)^{1/k} = ∞ and liminf A(j)/j < ∞. Neither argument applies
  there: the positive part needs M_k ≤ α^kk! for all k, and R_L does not tend to 0 along the returns. The constructor states
  this correctly.

## Item 7. Corollary 4.9(iv), Corollary 5.2(b),(c)
- *4.9(iv).* The comparison 1/(t log t) − e/(t² log² t) ≤ 1/(t log(t+e)) ≤ 1/(t log t) and the integral bounds are correct.
  So m^{e^θ} − 1 ≤ N_A^{(θ)}(e^{−L}) < (m+1)^{e^{θ+η_m}}, and both bounds are ~ L^{e^θ}. The exponent statements follow:
  liminf ≥ γ for every admissible class, and limit γ_δ for the class of Prop. 4.4. The j log j log log j case is the same.
  Numerics: the bounds hold for θ = e, 1.5e and 3 ≤ L ≤ 640, and log N/log L → e^θ. For j log j log log j,
  loglog N − e^e loglog L = 7.6, 2.1, 0.63, 0.07, 0.0035 at L = 3, 8, 20, 100, 1000.
- *Wording issue in 4.9(iv) (and §7, N145 item 5).* "N_{A′} = N_A^{γ(φ)+o(1)} is the best possible distortion" suggests a
  single admissible class with exponent γ + o(1). What is proved: every admissible class has liminf ≥ γ, and for each δ some
  class has limit γ_δ ↓ γ. A single class attaining γ is not proved (a diagonal choice δ_j → 0 might work, but that needs an
  argument). See fix F2.
- *5.2(b),(c).* The upper bound Λ ≤ d log(2d²/A(1)) is correct. For the lower bound with j = ⌊d/log d⌋ (resp. ⌊d/log² d⌋),
  each of the first j terms is ≥ log(½log d) for large d; then apply Cor. 4.9(iv). Correct.
  Numerics (A = j log(j+e), d ≤ 10^6): log N_A(e^{−Λ(d)})/log Λ(d) = 15.154 = e^e. log Λ/log d = 0.96 at d = 10^6: Λ is
  of order d/√(log d), so the o(1) is negative and slow, consistent with d^{e^e+o(1)}.

## Item 8. Proposition 5.1, Corollary 5.2(a), Remark 5.3
- *Prop. 5.1.* Correct.
  - V. A. Markov's inequality holds with equality for T_d at every order at once, and
    T_d^{(j)}(1) = Π_{i<j}(d²−i²)/(2i+1) (checked symbolically for d ≤ 16). Transport to [0,1] gives the factor 2^j.
  - The normalization ‖P‖_{C_A} := max_j ‖P^{(j)}‖/M_j = 1 is a legitimate reading of N143(a). Without a normalization there
    is no bound (sheet example εx); with it the answer is exactly N_A(e^{−Λ_A(d)}), attained by e^{−Λ}T_d(2x−1).
  - Numerics: Nelder–Mead never beats the Markov bound.
- *Cor. 5.2(a).* Correct.
  - The terms ℓ_i decrease, so Λ = Σ(ℓ_i)_+; c_i ∈ [−3/(2i), 0]; ∫_0^1 F_+ = 2 artanh √(r/(1+r)) = 2 arcsinh √r
    (antiderivative checked).
  - Independent check: Λ(d) is the log of the largest term of T_d(1+2r) = Σ_j r^j 2^j T_d^{(j)}(1)/j!. Hence
    0 ≤ log T_d(1+2r) − Λ(d) ≤ log(d+1), and log T_d(1+2r) = 2d arcsinh √r + O(1).
  - Numerics: Λ(d) − 2d arcsinh √r = −6.5 at d = 10^5, and (maximal Bang degree)/(e^{e/r} 2 arcsinh √r d) = 0.9999.
  - G_r normalization: the level sets of g are |z| + |z−1| = cosh g; the convex function |z| + |z−1| attains its maximum
    1 + 2r on the stadium at −r and 1 + r, so max_{G_r} g = 2 arcsinh √r (confirmed numerically on ∂G_r). Bernstein–Walsh
    gives the upper bound and |T_d(−2r−1)| = cosh(d g(−r)) the lower bound: 2d arcsinh √r − log 2 ≤ β_d ≤ 2d arcsinh √r.
- *Rem. 5.3.* The mathematics is correct (Lemma 4.1(c) with L = 𝔅_f).
  - Citation inaccuracy: [Rai23, §6.1] obtains ⌊Cen⌋ for complex polynomials on the disc (C an unspecified conversion
    constant), not ⌊en⌋.
  - For real polynomials on [−1,1] it obtains ⌊en²⌋ for the μ-degree, with the 2μ-degree in [2⌊en²⌋, 2⌊en²⌋+1].
  - See fix F3.

## Item 9. Propositions 5.4, 5.5
- *Prop. 5.4, classes and Bang-degree steps.* Correct.
  - Leibniz with M_kM_{j−k} ≤ M_j gives 2^jM_j. With m_k log-convex, Σ m_k m_{j−k} ≤ (j+1)m_j, and A^× is non-decreasing.
  - Lemma 4.1(a),(b) and S_{A^×} ≥ (m+1)/(m+2)·S_A give the Bang-degree bounds.
  - Part (c) and the two bullets hold: γ = 1 for the Cauchy class, γ ≤ 2 for j log(j+e).
- *Prop. 5.4, gap (fixable; the statement is unchanged).* The proof applies NSV Theorem B with exponent 2𝔫_f.
  - Read literally, Theorem B is false when 𝔫_f = 0. Example: A(j) = j/e (γ = 1) and f = ½ + 0.3x give 𝔫_f = 0 and
    ‖f‖_{[0,1]} = 0.8 > 0.53 = ‖f‖_{[0,0.1]} (`check_misc.py` (a)). Moreover Γ(0) is undefined.
  - The NSV proof (§4) uses (4.1) with n = 2𝔫 − 1, and Lemma 4.3 needs 𝔫 ≥ 1 (e^{0.9n} > 9/4). It runs verbatim with 𝔫
    replaced by any integer n ≥ max(𝔫_f, 1): the only use of the definition of 𝔫 is min B_f > e^{−𝔫−1} ≥ e^{−n−1}, and the
    Bang function built from derivatives up to order n is larger.
  - So Theorem B holds in the form ‖f‖_I ≤ (Γ(2n)|I|/|E|)^{2n}‖f‖_E for every integer n ≥ max(𝔫_f, 1). With this form the
    small-value-set argument works with n = max(𝔫_f, 𝔫_g, 1). See fix F1.
- *Prop. 5.5.* Correct.
  - f′/A(1) ∈ C_{A_{+1}}.
  - The shift identity S_{A_{+1}}(L′,N) = S_A(L′+1, N+1) holds; also checked on 200 random A (`check_misc.py` (c)).
  - ‖f‖ ≤ ‖f′‖ when f vanishes somewhere, and Lemma 4.1(c) gives the Cauchy-class bound.

## Item 10. Literature
- *The constructor's citations* were checked against the downloaded sources (kept in /tmp, not in the repository). They are
  accurate, except the ⌊Cen⌋ point in item 8.
  - [NSV]: Theorem B and (1.7).
  - [Rai1]: Def. 2.5, Lemma 2.6(3), Rem. 2.7, Lemma 2.8, Prop. 5.2 (a = 2(d+1)^{d+1}/(d−1)^{d−1}·max(diam K,1) ≈ 2e²(d+1)²),
    and App. A, Props. A.1 and A.3 (exponent e^{ae±1}).
  - [Rai2]: Def. 2.4, Rem. 2.5, Prop. 3.3 (weight 2μ).
  - [Rai23]: §6.1–6.2 (factor 10 in §6.2).
  - [RS]: Prop. 3.1 (factor ρ_g(1+ρ_fC_g)) and Thm. 3.2.
  - Minor: [Rai1]'s Bang degree starts at ⌈log(1/b)⌉ + 1 and NSV's at ⌊log(1/‖f‖)⌋ + 1; they differ only for integer L, which
    is harmless here.
- *Independent search* (web and arXiv, full texts read where relevant). Queries: "Bang degree" with composition,
  diffeomorphism, change of variables, invariance, product, derivative, polynomial degree, Markov; lower bounds and sharp
  constants for composition in Denjoy–Carleman classes. Additional items found:
  - Bhowmik–Pradhan, arXiv:2606.04530 (2026). They use the NSV Bang degree on balls in charts of quasianalytic manifolds,
    with unspecified dilation constants (L, h) from the chart changes, and a multivariate Theorem B after Jaye–Mitkovski.
    There is no comparison of Bang degrees under a change of variables.
  - Composition operators on Gelfand–Shilov classes, arXiv:2301.06353. They give lower bounds for compositions with
    polynomials, driven by growth at infinity; a different setting.
  - [Rai1, Cor. 1.15]: a Markov-type inequality with a shifted weight, not a rule for the Bang degree.
- *Result of the search.* No published lower bound of the form W_j ≥ q^jM_j and no change-of-variables statement for the Bang
  degree were found.
- *Limits.* Search engines and arXiv only; the classical monographs (Mandelbrojt, Komatsu, Dyn'kin) were not searched in full
  text.

## Verdicts

| Result | Verdict |
|---|---|
| Lemma 4.1(a)–(e) | VALID |
| Lemma 4.2 | VALID |
| Theorem 4.3 | VALID |
| Proposition 4.4 | VALID |
| Lemma 4.5 | VALID (superseded by Lemma 4.12) |
| Corollary 4.6 (via Thm 4.13: no regularity) | VALID |
| Lemma 4.7 | VALID |
| Theorem 4.8 | VALID |
| Corollary 4.9(i), (ii), (iii) | VALID |
| Corollary 4.9(iv) | VALID WITH FIXES (F2, wording only) |
| Remark 4.10 | VALID |
| Lemma 4.12 | VALID |
| Theorem 4.13 | VALID |
| Proposition 5.1 | VALID (under the stated normalization ‖P‖_{C_A} = 1) |
| Corollary 5.2(a), (b), (c) | VALID |
| Remark 5.3 | VALID WITH FIXES (F3, citation only) |
| Proposition 5.4 | VALID WITH FIXES (F1, one proof step; statement unchanged) |
| Proposition 5.5 | VALID |
| Remark 5.6 | VALID |
| Remark after Lemma 4.7 | VALID WITH FIXES (F4, wording only) |

No result is INVALID.

## Exact fixes
- **F1 (Prop. 5.4, proof).**
  - Replace: "If |E_f| > 1/3, Theorem B with I = [0,1] gives ‖f‖ ≤ (Γ(2𝔫_f)/|E_f|)^{2𝔫_f}‖f‖_{E_f} ≤ (Γ(2n)/|E_f|)^{2n}η‖f‖ <
    (3Γ(2n))^{2n}η‖f‖ = ‖f‖. This uses that Γ(·) is non-decreasing and Γ(2n)/|E_f| ≥ 1."
  - By: "If |E_f| > 1/3, apply Theorem B with I = [0,1] in the form valid for every integer n ≥ max(𝔫_f, 1). Its proof in
    [NSV, §4] runs verbatim with 𝔫_f replaced by such n; read literally, Theorem B fails for 𝔫_f = 0 (A(j) = j/e,
    f = ½ + 0.3x, E = [0, 0.1]). This gives ‖f‖ ≤ (Γ(2n)/|E_f|)^{2n}‖f‖_{E_f} ≤ (Γ(2n)/|E_f|)^{2n}η‖f‖ < (3Γ(2n))^{2n}η‖f‖ = ‖f‖."
- **F2 (Cor. 4.9(iv), wording).**
  - Replace: "So γ(φ) is the sharp exponent: N_{A′} = N_A^{γ(φ)+o(1)} is the best possible distortion, and it is a power > 1
    unless φ ∈ {x,1−x}."
  - By: "So γ(φ) is the sharp exponent: no admissible class has a smaller limiting exponent, every exponent γ′ > γ(φ) is
    attained by an admissible class, and γ(φ) > 1 unless φ ∈ {x,1−x}."
  - In §7, N145 item 5, replace "the best distortion is N_{A′} = N_A^{γ+o(1)}" by "every admissible class has
    liminf log N_{A′}/log N_A ≥ γ, and every exponent > γ is attained".
- **F3 (Rem. 5.3 and §6, citation).**
  - Replace "For complex polynomials Bernstein's inequality on the disc gives ⌊en⌋" by "For complex polynomials Bernstein's
    inequality on the disc gives ⌊Cen⌋, with C a conversion constant".
  - Make the same change in the §6 bullet "⌊en⌋ for complex polynomials".
- **F4 (Remark after Lemma 4.7, wording).**
  - Replace "the defect is o(1) exactly when A(j)/j → ∞" by "the defect is o(1) when A(j)/j → ∞; for A(j) = j it is not:
    the greedy class gives defect (e−2)/q + o(1)".
  - The "only if" for general A with A(j)/j ↛ ∞ is not proved. The remark is not used anywhere.
- *Optional, not required:* in Prop. 4.4, D_δ = 2 + KP already suffices.

## Novelty assessment
My own assessment, after the independent search in item 10:
- Lemma 4.1: elementary. Part (b) is known in other notation ([Rai1, Lemma 2.6(3)], [Rai2, Rem. 2.5]).
- Lemma 4.2, Thm 4.3: standard (Faà di Bruno with majorants). The Bang-degree consequence is immediate; folklore level.
- Prop. 4.4: standard technique. The sharp geometric factor (κ+δ)^j under A(j)/j → ∞ alone was not found stated; folklore
  level.
- Lemmas 4.5 and 4.12, Cor. 4.6, Rem. 4.10: new as far as we can tell. No lower bound for the composition operator
  f ↦ f∘φ on normalized Denjoy–Carleman classes was found; the qualitative theory is blind to factors q^j. The device
  (positivity after the rotation s = ih, plus slack η) is simple and effective.
- Lemma 4.7: new as far as we can tell (classical ingredients).
- Thm 4.8, Cor. 4.9(ii)–(iv), Thm 4.13: new as far as we can tell. This is the main contribution: the first lower bound for
  the Bang degree under a change of variables, with the sharp threshold κe and the dichotomy.
- Prop. 5.1, Cor. 5.2: elementary consequences of V. A. Markov and Bernstein–Walsh. Not found stated; low novelty.
- Rem. 5.3: trivial.
- Prop. 5.4: standard Remez-to-product technique. Not found for the Bang degree; modest novelty.
- Prop. 5.5: elementary ([Rai1, Lemma 2.8] plus the mean value theorem).

## Recommended sheet wording (VALID results only; statements of fixed results in their corrected form)
The "verified" status prefix used on other sheets requires a passed blind reconstruction too. Use it only if that check
passes.

**N145.**
- Our progress line: `\textbf{Our progress:} [verified (passed hostile audit and blind reconstruction);] partial: answered under the natural reading when $A(j)/j$ is bounded or tends to $\infty$ --- see the section ``Our progress''.`
- Section text:
```latex
\emph{Reading.} $\mathfrak n_f$ depends only on $\|f\|_{[0,1]}=\|f\circ\varphi\|_{[0,1]}$, and the constants $f\equiv\varepsilon$
lie in $\mathcal C_A$. So the question asks for a normalized logarithmically convex class $\mathcal C_{A'}$ ($A'$ non-decreasing,
$M'_0=1$) containing $\mathcal C_A\circ\varphi$ (an \emph{admissible} class) with $N_{A'}(\varepsilon)\le C\,N_A(\varepsilon)+C'$
for $\varepsilon\in(0,1]$. Here $N^{(\theta)}_A(\varepsilon)$ is the largest $N$ with $\sum_{\log(1/\varepsilon)<j\le N}1/A(j)<\theta$,
and $N_A=N^{(e)}_A$. Without logarithmic convexity of $\mathcal C_{A'}$ the question is trivial. Let $\kappa=\max_{[0,1]}|\varphi'|$;
then $\kappa=1$ iff $\varphi\in\{x,1-x\}$.
\begin{itemize}
\item \textbf{Analytic-type classes.} If $M_k\le\alpha^kk!$ for all $k$, the class $M'_j=j!\,r^{-j}$, $r=r(\alpha,\varphi)>0$, is
admissible and $\mathfrak n_{f\circ\varphi}<e^{e/r}(\mathfrak n_f+2)$.
\item \textbf{Classes with $A(j)/j\to\infty$} (no further assumption on $A$; quasianalyticity only makes the degrees finite).
For every $\delta>0$ some admissible class has $N_{A'}(\varepsilon)=N_A^{((\kappa+\delta)e)}(\varepsilon)$ for small $\varepsilon$.
Conversely, for every $\theta<\kappa e$ there is $\varepsilon_\theta=\varepsilon_\theta(A,\varphi,\theta)>0$ such that every
admissible class satisfies $N_{A'}(\varepsilon)\ge N^{(\theta)}_A(\varepsilon)$ for $0<\varepsilon\le\varepsilon_\theta$. Thus the
Bang degree is invariant exactly up to the change of threshold $e\mapsto\kappa e$. If $\varphi\notin\{x,1-x\}$ then
$\inf_{A'}N_{A'}(\varepsilon)/N_A(\varepsilon)\to\infty$ as $\varepsilon\to0$ (infimum over admissible classes), so no linear bound
holds in any admissible class.
\item \textbf{Dichotomy.} If $\sum1/A(j)=\infty$, $\varphi\notin\{x,1-x\}$, and $A(j)/j$ is bounded or tends to $\infty$, then a
linear bound holds iff $\sup_jA(j)/j<\infty$.
\item \textbf{Example.} For $A(j)=j\log(j+e)$, $N^{(\theta)}_A(e^{-L})\sim L^{e^\theta}$. Every admissible class has
$\liminf_{\varepsilon\to0}\log N_{A'}(\varepsilon)/\log N_A(\varepsilon)\ge e^{e(\kappa-1)}$, and every exponent larger than
$e^{e(\kappa-1)}$ is attained by some admissible class.
\item \textbf{Tools.} (i) Extremal functions $f_j=a\,\mathrm{Re}(i^{-j}e^{iA(j)\theta})$ with
$(f_j\circ\varphi)^{(j)}(x_0)\ge\kappa'^{\,j}M_je^{-E}$, $E=1+\frac12\log\frac1\eta$, for every $\kappa'<(1-\eta)\kappa$ and large
$j$; they rely on positivity after the rotation $s=ih$. (ii) A window lemma: if $A(j)/j\to\infty$, then
$\sum_{L<j\le N}1/A'(j)\le q^{-1}\sum_{L<j\le N}1/A(j)+o(1)$ as $L\to\infty$, uniformly over all non-decreasing $A'$ with
$M'_j\ge c\,q^jM_j$.
\item \textbf{Open.} Quasianalytic $A$ with $\sup_k(M_k/k!)^{1/k}=\infty$ but $\liminf_jA(j)/j<\infty$; optimal constants in the
analytic case.
\end{itemize}
```
- Previous results: optionally add [Rai1, Prop. 5.2] and [Rai2, Prop. 3.3] (dilated-weight upper bounds for polynomial maps,
  no lower bounds). Optionally note that the qualitative composition theory (Rainer–Schindl) is insensitive to factors q^j.

**N143.**
- Our progress line: `\textbf{Our progress:} [verified (passed hostile audit and blind reconstruction);] answered under two natural normalizations --- see the section ``Our progress''.`
- Section text:
```latex
Let $T_d$ be the Chebyshev polynomial, $\|P\|_{\mathcal C_A}:=\max_{j\ge0}\|P^{(j)}\|_{[0,1]}/M_j$, and $N_A(\varepsilon)$ the largest
$N$ with $\sum_{\log(1/\varepsilon)<j\le N}1/A(j)<e$, so that $\mathfrak n_f=N_A(\|f\|_{[0,1]})$.
\begin{itemize}
\item \textbf{Exact answer in a fixed class.} For every non-decreasing $A$ and $d\ge1$,
\[
\max\{\mathfrak n_P:\ P\ \text{real polynomial},\ \deg P\le d,\ \|P\|_{\mathcal C_A}=1\}=N_A\big(e^{-\Lambda_A(d)}\big),\qquad
\Lambda_A(d)=\max_{0\le j\le d}\sum_{i=0}^{j-1}\log\frac{2(d^2-i^2)}{(2i+1)A(i+1)},
\]
attained by $e^{-\Lambda_A(d)}T_d(2x-1)$. The proof is V.~A.~Markov's inequality, which is sharp for $T_d$ at every order at once.
\item \textbf{Asymptotics.} In the Cauchy class $A(j)=j/r$, $\Lambda(d)=2\,\mathrm{arcsinh}(\sqrt r)\,d+O(\log d)$, so the maximum is
$e^{e/r}\big(2\,\mathrm{arcsinh}(\sqrt r)\,d+O(\log d)\big)$. Here $2\,\mathrm{arcsinh}\sqrt r=\max_Gg$, where $g$ is the Green
function of $\mathbb C\setminus[0,1]$ and $G$ is the closed $r$-neighbourhood of $[0,1]$. For $A(j)=j\log(j+e)$ the maximum is
$d^{\,e^e+o(1)}$; for $A(j)=j\log(j+e)\log\log(j+e^e)$ it is $\exp\big((1+o(1))(\log d)^{e^e}\big)$.
\item \textbf{Normalization $\|P\|_G=1$} (then $P\in\mathcal C_{j/r}$ by Cauchy's estimates, and $\mathfrak n_P$ is computed in
$\mathcal C_{j/r}$). The maximum of $\mathfrak n_P$ over $\deg P\le d$ is $N_{j/r}(e^{-\beta_d})$, where
$\beta_d:=\max_{\deg P\le d}\mathfrak B_P([0,1],G)$ satisfies $2d\,\mathrm{arcsinh}\sqrt r-\log2\le\beta_d\le2d\,\mathrm{arcsinh}\sqrt r$.
The leading constant $e^{e/r}\,2\,\mathrm{arcsinh}\sqrt r$ is the same.
\item \textbf{Part (b), two-sided.} If $\|f\|_G=1$ then $e^{e/r}\lfloor\mathfrak B_f\rfloor-1\le\mathfrak n_f<e^{e/r}(\lfloor\mathfrak B_f\rfloor+1)$,
with $\mathfrak B_f=\mathfrak B_f([0,1],G)$; so $\mathfrak n_f/\mathfrak B_f\to e^{e/r}$.
\end{itemize}
```
- Previous results: add Rainer, Nonlinear Anal. 237 (2023), §6.1 (arXiv:2208.04006). With the weight adapted to the
  polynomial (μ_j = n², M_0 = ‖p‖), it gets the degree ⌊en²⌋ for real polynomials on [−1,1], and ⌊Cen⌋ for complex
  polynomials on the disc, C a conversion constant. §6.2 bounds an analytic degree by 10 times the μ-degree. Then soften the
  sheet's sentence "Neither paper bounds the Bang degree of a polynomial by its degree"; it remains true for [Rai1], [Rai2].
- Optional: after the sheet's quotation of Theorem B, add "(valid with 2𝔫_f replaced by 2n for every integer
  n ≥ max(𝔫_f, 1); read literally it fails when 𝔫_f = 0)".

**N144.**
- Our progress line: `\textbf{Our progress:} [verified (passed hostile audit and blind reconstruction);] partial: product and derivative rules; sums need a lower bound for $\|f+g\|$; quotients not addressed --- see the section ``Our progress''.`
- Section text:
```latex
Let $N^{(\theta)}_A(\varepsilon)$ be the largest $N$ with $\sum_{\log(1/\varepsilon)<j\le N}1/A(j)<\theta$, and $N_A=N^{(e)}_A$.
\begin{itemize}
\item \textbf{Products.} Let $f,g\in\mathcal C_A$ be nonzero, with $A$ extended as in \cite[(1.7)]{NSV}. Put
$n=\max(\mathfrak n_f,\mathfrak n_g,1)$, $\Gamma(m)=4e^{4+\gamma(m)}$ and $\Lambda=\mathfrak n_f+\mathfrak n_g+2+4n\log(3\Gamma(2n))$.
Then $\|fg\|_{[0,1]}>e^{-\Lambda}$, and $fg\in\mathcal C_{2A}$ with $\mathfrak n^{(2A)}_{fg}\le N^{(2e)}_A(e^{-\Lambda})$. If $A(j)/j$ is
non-decreasing, then also $fg\in\mathcal C_{(1+1/j)A}$ with
$\mathfrak n_{fg}\le N_A^{(e(1+1/(\lfloor\Lambda\rfloor+1)))}(e^{-\Lambda})$. In a regular class
$\Lambda\le C_\gamma(\mathfrak n_f+\mathfrak n_g+1)$ with $C_\gamma=2+4\log(12e^{4+\gamma})$. This gives a linear rule in the Cauchy
class $A(j)=j/r$, and $\mathfrak n_{fg}\le(\mathfrak n_f+\mathfrak n_g)^{e^e+o(1)}$ for $A(j)=j\log(j+e)$. The proof uses Theorem~B in
the form valid for every integer $n\ge\max(\mathfrak n_f,1)$ in place of $\mathfrak n_f$; read literally, Theorem~B fails when
$\mathfrak n_f=0$.
\item \textbf{Derivatives.} If $f\in\mathcal C_A$, $f\not\equiv0$, vanishes somewhere on $[0,1]$, then $f'/A(1)\in\mathcal C_{A_{+1}}$,
where $A_{+1}(j)=A(j+1)$, and $\mathfrak n^{(A_{+1})}_{f'/A(1)}=N_A(e^{-(L'+1)})-1\le N_A(e^{-(\mathfrak n_f+2+\log^+A(1))})-1$, where
$L'=\log(A(1)/\|f'\|)$. The vanishing hypothesis cannot be dropped (example $\frac12+\varepsilon x$).
\item \textbf{Sums.} No rule is possible without a lower bound for $\|f+g\|$ (example $f=x$, $g=-x+\varepsilon x^2$ above).
\textbf{Quotients:} not addressed.
\item \textbf{Change of variables.} See N145: under a real-analytic diffeomorphism $\varphi$ the Bang degree is invariant exactly up
to the change of threshold $e\mapsto\kappa e$, $\kappa=\max|\varphi'|$.
\end{itemize}
```

---

## Adjudication of blind A on B10(a) (2026-12-21 01:00–01:27 PST)

Read after my audit was recorded: `blind_reconstruction_A.md` (md5 40bba7c2de99b1a525f25b348debc2f0) and `code_blind_A/`.
I re-read the arXiv source of NSV (kept in /tmp): §2 (Lemma 2.1, Cor. 2.3), §3 (proof of Theorem A) and §4 (Lemma 4.3,
Claims 4.8 and 4.10). I also read Rainer's Theorem B.1 and its proof (arXiv:2606.08183, App. B, Lemma "l:lb"). My checks:
`code_audit_A/check_adjudication_b10.py`, output in `check_adjudication_b10_out.txt`.

Notation: L_f := log(1/‖f‖). The NSV (floor) degree is 𝔫_f = N_A(e^{−L_f}); its sum runs over j ≥ ⌊L_f⌋+1. The ceiling degree
is 𝔫^⌈⌉_f := N_A(e^{−⌈L_f⌉}); its sum runs over j ≥ ⌈L_f⌉+1. It equals Rainer's D_μ(‖f‖). Always 𝔫_f ≤ 𝔫^⌈⌉_f, with equality
when L_f ∈ ℤ.

**Summary.**
- The blind's point (ii) is correct, and its intermediate-claim counterexample holds.
- My F1 does not survive as worded. The corrected form is Theorem B′ below: NSV's proof gives (1.8) for every integer
  n ≥ max(𝔫^⌈⌉_f, 1).
- Prop. 5.4 as stated (floor degree, general regular classes, constant depending only on γ) is NOT PROVED. It is not refuted
  either.
- The ceiling-degree form is VALID. The floor form is VALID in the Cauchy class (constant 13C_1). More generally, the floor
  form is VALID in every class with K_A < ∞, with constant (2K_A+1)C_γ (K_A is defined in §2). This includes
  A(j) = j log(j+e), where the constructor's bullet survives as stated.

### 1. Point (ii): the gap in NSV's proof of Theorem B (and of Theorem A)
- **Cor. 2.3 is an integer statement.** Its proof picks points x_j with B_f(x_j) = e^{−j} for the integers L ≤ j ≤ N, and
  applies Lemma 2.1 with q = j on each step.
  - For real L, the same argument gives
    (⌈L⌉−L)/A(⌈L⌉) + Σ_{⌈L⌉<j≤N} 1/A(j) < e, using Lemma 2.1 at x_{⌈L⌉} with q = ⌈L⌉ for the first, partial step.
  - Read with real L, the printed sum Σ_{L+1≤j≤N} runs over j ≥ ⌈L⌉+1. That reading is true, but it is the ceiling sum.
- **Claim 4.10 uses it for the floor degree.** The proof says: "using Corollary 2.3 ... and the definition of the Bang
  degree 𝔫, we obtain B_f(c_I) ≥ min B_f > e^{−𝔫−1}". It starts from max B_f ≥ ‖f‖ = e^{−L_f}.
  - The definition (1.6) sums over j ≥ ⌊L_f⌋+1, but Cor. 2.3 controls only j ≥ ⌈L_f⌉+1 (or the fractional sum above).
  - So the proof gives min B_f > e^{−N−1} for N = 𝔫^⌈⌉_f, or for the fractional degree, and not for N = 𝔫_f unless
    L_f ∈ ℤ.
  - Rainer's proof of his Theorem B.1 (Lemma "l:lb") makes exactly this step correctly: it starts the chain at
    j_0 = ⌈log(M_0/b_0)⌉.
- **The blind's counterexample to the intermediate claim holds** (verified exactly and in part 2 of the script).
  - Take A ≡ 1/e (M_j = e^{−j}, γ = 0) and f = 0.99e^{−2}(1 + x + x²/2).
  - ‖f‖ = 0.3350, ‖f′‖ = 0.2680 ≤ e^{−1}, ‖f″‖ = 0.1340 ≤ e^{−2}, f‴ = 0, so f ∈ C_A.
  - L_f = 1.0938, 𝔫_f = 1 (because 1/A(2) = e), and the ceiling and fractional degrees are both 2.
  - Since f ≥ f′ ≥ f″ > 0 on [0,1], B_f = f there, and min B_f = f(0) = 0.133982 < e^{−2} = 0.135335.
  - Theorem B is not violated by this f, since max f/min f = 2.5.
  - Random test (part 3): in C_{1/e}, 543 of 3000 random polynomials violate min B_f > e^{−𝔫_f−1}. None violates the
    fractional or the ceiling form. No floor violation was found for A = j or A = j log(j+e).
- **Theorem B itself** (floor degree, 𝔫_f ≥ 1, non-integer L_f): neither the blind nor I found a counterexample, and I found
  no proof.
- **Theorem A has the same gap in print** (§3). The proof obtains "1 > (1/e)Σ_{j=K_f+1}^N M_{j−1}/M_j, K_f = ⌊|log‖f‖|⌋" from
  level crossings of the pasted function b_f, which start at b_f(0) ≥ ‖f‖ = e^{−L_f}.
  - The only crossing property stated is "b_f(x+h) < e^{−j+1} provided that b_f(x) ≤ e^{−j} and ehA(j) ≤ 1". It bounds the
    length of the crossings from e^{−j+1} to e^{−j} for j ≥ ⌈L_f⌉+1.
  - It says nothing about the partial crossing from e^{−L_f} to e^{−⌈L_f⌉}. So the term j = ⌊L_f⌋+1 = ⌈L_f⌉ (for
    L_f ∉ ℤ) is not justified.
  - Hence the printed proof gives Theorem A for 𝔫^⌈⌉_f, not for 𝔫_f. No proof in this target uses Theorem A; only sheet
    sentences quote it.

### 2. F1, Theorem B′, and the repair through ⌈L_f⌉
- **My F1 does not survive as worded.** F1 said NSV's proof runs verbatim for every integer n ≥ max(𝔫_f, 1). The step
  min B_f > e^{−n−1} is exactly the one that fails: in the example of §1, n = 1 = max(𝔫_f, 1) and min B_f < e^{−2}.
  - My item 9 located the only use of the definition of 𝔫 correctly. But I accepted NSV's derivation of min B_f > e^{−𝔫−1}
    from Cor. 2.3 without noticing that it needs L_f ∈ ℤ.
  - My item 10 remark "[Rai1]'s Bang degree starts at ⌈log(1/b)⌉+1 and NSV's at ⌊log(1/‖f‖)⌋+1; they differ only for
    integer L, which is harmless here" is wrong twice. The two coincide for integer L and differ for non-integer L, and the
    difference is this gap.
  - Rainer's Remark 2.7, which identifies NSV's degree with D_μ(‖f‖/M_0), is likewise exact only for integer
    log(M_0/‖f‖).
- **Theorem B′ (corrected F1).** Let f ∈ C_A, f ≢ 0, with 𝔫^⌈⌉_f < ∞. Then for every integer n ≥ max(𝔫^⌈⌉_f, 1), every
  interval I ⊂ [0,1] and every measurable E ⊂ I with |E| > 0,
  ‖f‖_I ≤ (Γ(2n)|I|/|E|)^{2n}‖f‖_E.
  For ‖f‖ < 1 and n = 𝔫^⌈⌉_f this is [Rai1, Thm B.1] with m = 1.
  - *Proof.* Put f̃ := e^{L_f−⌈L_f⌉}f. It lies in C_A (the factor is ≤ 1), ‖f̃‖ = e^{−⌈L_f⌉} is an integer level, and
    𝔫_f̃ = 𝔫^⌈⌉_f.
  - Cor. 2.3 with the integer L = ⌈L_f⌉ and N = n+1 gives min B_f̃ > e^{−n−1}. Otherwise Σ_{⌈L_f⌉<j≤n+1} 1/A(j) < e,
    contradicting n+1 > 𝔫_f̃.
  - Claim 4.10 then holds for f̃ with 𝔫 replaced by n. One takes k ≤ n, and the bound e^{n+1+(2n−1)/e} ≤ e^{(2+1/e)n}
    uses n ≥ 1.
  - Claim 4.8, Lemma 4.3 (via e^{0.9n} > 9/4, n ≥ 1), Cor. 4.6 and the dyadic extension (4.13) use only n, γ(2n) and
    ‖f̃‖ ≤ 1.
  - Both sides of (1.8) are homogeneous of degree 1 in f. □
- **The repair at L′ = ⌈L_f⌉ is exactly this proof, and it is complete for the ceiling form.**
- **No comparison of 𝔫^⌈⌉_f with 𝔫_f is uniform in γ.** The blind's family (verified in part 4) is A(1) = A(2) = 0.3,
  A(j) = 0.3(j/2)³ for 2 ≤ j ≤ J, and A(j) = A(J)j/J for j ≥ J.
  - The piecewise linear extension has γ = 4.75 for every J.
  - For f ≡ e^{−1.5}, the floor degree is 1, while the ceiling degree is e^{5.3}, e^{26.3}, e^{254} and e^{2245} for
    J = 10, 30, 100 and 300.
  - So 𝔫^⌈⌉_f ≤ C(γ)(𝔫_f+1) is false. This family does not refute Prop. 5.4: its f is constant. Moreover, every f in the
    family with 1 < L_f < 2 has m_2 = M_2/2 = 0.045 < e^{−2}/2 < ‖f‖/2, so (4.1) with n = 1 gives
    ‖f‖ ≤ 2(2e/|E|)‖f‖_E.
- **With a constant depending on A, the comparison works.** Put K_A := sup_{m≥0} N_A(e^{−m−1})/(N_A(e^{−m})+1). Every level is
  attained by a constant function, so 𝔫^⌈⌉_f ≤ K_A(𝔫_f+1) for all f ∈ C_A, and K_A is the best such constant.
  - **Cauchy classes, K_A ≤ 6 for every r** (the blind's argument; checked). From the harmonic-sum bounds (B9, Lemma 4.1(c)):
    - For L ∈ (m, m+1) with m ≥ 1: 𝔫^⌈⌉ < e^{e/r}(m+2) ≤ 3e^{e/r}m ≤ 3(𝔫+1).
    - For m = 0: 𝔫 ≥ e^{e/r−1} − 1 (because H_N ≤ 1 + log N), and 𝔫^⌈⌉ < 2e^{e/r} ≤ 2e(𝔫+1).
    - Numerically (part 5), the maximum of ceiling/(floor+1) over 12 values r ∈ {0.05, …, 100} and
      L ∈ {k/6 : 1 ≤ k ≤ 360} is 3.0. Integers L are shifted up by 10^{−9}, and the degrees are computed exactly.
  - **Analytic type, A(j) ≤ αj:** K_A ≤ 2e^{αe}. Indeed Σ_{m+1<j≤K} 1/A(j) ≥ α^{−1}log((K+1)/(m+2)), so
    N_A(e^{−m−1}) + 1 < (m+2)e^{αe} ≤ 2e^{αe}(m+1) ≤ 2e^{αe}(N_A(e^{−m}) + 1), using N_A(e^{−m}) ≥ m.
  - **A = j log(j+e): K_A < ∞.** For m ≥ 3, the two-sided bounds of Cor. 4.9(iv) give
    (N_A(e^{−m−1})+1)/(N_A(e^{−m})+1) ≤ (m+2)^{e^{e+η}}/m^{e^e}, with η = e/((m+2)log²(m+2)). The logarithm of the right
    side tends to 0, and m ≤ 2 is three finite cases.
    - Numerically (part 6) the ratio is 1121 at m = 0, 150 at m = 1, 46 at m = 2, 3.6 at m = 10 and 1.0002 at m = 10^5.

### 3. Which forms of Proposition 5.4 are fully proved
Everything in Prop. 5.4 except the lower bound ‖fg‖ > e^{−Λ} is VALID as before:
- fg ∈ C_{2A};
- fg ∈ C_{A^×} when A(j)/j is non-decreasing;
- the step from ‖fg‖ ≥ e^{−Λ*} to the two degree bounds, for any Λ* ≥ 0.

The lower bound uses Theorem B with exponent 2n, n = max(𝔫_f, 𝔫_g, 1). That is the floor normalization, which §1 shows is
not established.

- **(a) General regular classes, floor degree, constant depending only on γ: NOT PROVED (open).**
  - The failing step is the application of Theorem B in the proof of Prop. 5.4 when L_f or L_g ∉ ℤ.
  - The missing lemma, as the blind says: for regular C_A and f ∈ C_A with 𝔫_f ≥ 1,
    |{|f| ≤ τ‖f‖}| ≤ Γ′τ^{1/(C_γ(𝔫_f+1))}.
  - No counterexample to the statement is known.
- **(b) Ceiling degree: VALID.** Exact statement (Prop. 5.4 with 𝔫^⌈⌉ in n and Λ):
  - Let f, g ∈ C_A be nonzero, with A extended as in [NSV, (1.7)] and 𝔫^⌈⌉_f, 𝔫^⌈⌉_g < ∞.
  - Put n := max(𝔫^⌈⌉_f, 𝔫^⌈⌉_g, 1) and Λ := 𝔫^⌈⌉_f + 𝔫^⌈⌉_g + 2 + 4n log(3Γ(2n)).
  - Then ‖fg‖ > e^{−Λ}, fg ∈ C_{2A}, and 𝔫^{(2A)}_{fg} ≤ N_A^{(2e)}(e^{−Λ}).
  - If A(j)/j is non-decreasing, also fg ∈ C_{A^×} and 𝔫^{(A^×)}_{fg} ≤ N_A^{(e(1+1/(⌊Λ⌋+1)))}(e^{−Λ}).
  - In a regular class, Λ ≤ C_γ(𝔫^⌈⌉_f + 𝔫^⌈⌉_g + 1) with C_γ = 2 + 4log(12e^{4+γ}).
  - *Proof:* the constructor's proof with Theorem B′ (applied with this n) in place of Theorem B, and with
    "log(1/‖f‖) < 𝔫_f + 1" replaced by "log(1/‖f‖) ≤ ⌈L_f⌉ ≤ 𝔫^⌈⌉_f" (Lemma 4.1(a) at the integer level ⌈L_f⌉). No
    separate case 𝔫^⌈⌉ = 0 is needed: Theorem B′ allows n = 1 there.
  - *The blind's proof (its §8.1–8.2), checked step by step:*
    - Theorem B′ by rescaling to the integer level ⌈L_f⌉: correct.
    - Sublevel bound |E_τ(f)| ≤ Γτ^{1/(2n)} = 1/4 for τ = (4Γ)^{−2n}: correct.
    - Its separate case 𝔫^⌈⌉_f = 0 (then L_f = 0 and A(1) ≤ 1/e, so |f| ≥ ‖f‖ − |x−x*|/e and the measure is ≤ τ): correct,
      though Theorem B′ also covers it.
    - A common point outside both sublevel sets gives ‖fg‖ ≥ τ²‖f‖‖g‖: correct.
    - L_f ≤ ⌈L_f⌉ ≤ 𝔫^⌈⌉_f: correct.
    - Its constant C_γ = 1 + 4log(16e^{4+γ}): correct.
- **(c) Cauchy class A(j) = j/r, floor degree: VALID.** Exact statement:
  - For every r > 0 and nonzero f, g ∈ C_{j/r}, ‖fg‖ > e^{−13C_1(𝔫_f+𝔫_g+1)}.
  - Here 𝔫^{(A^×)}_{fg} < e^{2e/r}(13C_1(𝔫_f+𝔫_g+1) + 1) (A(j)/j is constant, so A^× applies), and also
    𝔫^{(2A)}_{fg} < e^{2e/r}(13C_1(𝔫_f+𝔫_g+1) + 1).
  - C_1 = 2 + 4log(12e^5) is the constructor's constant (γ = 1). The blind's 1 + 4log(16e^5) also works.
  - *Proof (the blind's):* combine (b) with 𝔫^⌈⌉ ≤ 6(𝔫+1) from §2. This gives
    C_1(6(𝔫_f+1) + 6(𝔫_g+1) + 1) ≤ 13C_1(𝔫_f+𝔫_g+1). Then N^{(θ)}_{j/r}(e^{−L}) < e^{θ/r}(⌊L⌋+1) with θ ≤ 2e.
  - Checked step by step: B9 bounds, the cases m ≥ 1 and m = 0, and the arithmetic.
- **(a_K) Floor degree with constant depending on A: VALID.**
  - If K_A < ∞, then Λ (as in (b)) ≤ C_γ(K_A(𝔫_f+1) + K_A(𝔫_g+1) + 1) ≤ (2K_A+1)C_γ(𝔫_f+𝔫_g+1). Prop. 5.4 then holds for
    the floor degrees with C_γ replaced by (2K_A+1)C_γ.
  - Special cases: (c) (K_A ≤ 6, uniformly in r); every analytic-type regular class (K_A ≤ 2e^{αe}); and A = j log(j+e)
    (absolute K_A).
  - For A = j log(j+e), the constructor's bullet 𝔫^{(A^×)}_{fg} ≤ (𝔫_f+𝔫_g)^{e^e+o(1)} holds as stated. Indeed
    Λ ≥ 𝔫_f + 𝔫_g → ∞, so the threshold e(1 + 1/(⌊Λ⌋+1)) → e, and the constant (2K_A+1)C_γ is absorbed into the o(1) by
    the Cor. 4.9(iv) bounds.

### 4. Revised verdicts and exact fixes
These supersede the corresponding entries above:
- the "Bottom line" paragraph near the top, both its "No result is INVALID" and its Prop. 5.4 clause;
- the item 9 bullet "Prop. 5.4, gap";
- the item 10 remark on Rainer's normalization;
- the verdict row for Prop. 5.4;
- fix F1;
- the N144 "Products" item and the optional N143 Theorem B remark in "Recommended sheet wording".

All other verdicts are unchanged.

| Result | Verdict |
|---|---|
| Prop. 5.4 as stated (floor degrees, n = max(𝔫_f, 𝔫_g, 1); parts (a)–(c)) | INVALID as proved. The failing step is the application of Theorem B when log(1/‖f‖) or log(1/‖g‖) ∉ ℤ. The statement is open. What survives is fg ∈ C_{2A} (and fg ∈ C_{A^×}) plus the next three rows. |
| Prop. 5.4 with ceiling degrees, form (b) of §3 | VALID WITH FIXES (F1′) |
| Prop. 5.4, Cauchy-class bullet | VALID WITH FIXES (F5: C_1 → 13C_1) |
| Prop. 5.4, j log(j+e) bullet | VALID as stated (via K_A < ∞) |

- **F1′ (replaces F1).**
  - In Prop. 5.4, insert before "n:=": "write L_f := log(1/‖f‖) and 𝔫^⌈⌉_f := N_A(e^{−⌈L_f⌉}) (the Bang degree computed from
    the integer level ⌈L_f⌉; 𝔫_f ≤ 𝔫^⌈⌉_f, with equality if L_f ∈ ℤ), and likewise for g;".
  - Replace 𝔫_f, 𝔫_g by 𝔫^⌈⌉_f, 𝔫^⌈⌉_g in the definitions of n and Λ and in (c).
  - Append to (c): "If N_A(e^{−m−1}) ≤ K(N_A(e^{−m}) + 1) for all m ≥ 0, then Λ ≤ (2K+1)C_γ(𝔫_f + 𝔫_g + 1)."
  - In the proof, replace "Theorem B with I = [0,1] gives ‖f‖ ≤ (Γ(2𝔫_f)/|E_f|)^{2𝔫_f}‖f‖_{E_f} ≤" by "Theorem B′ with
    I = [0,1] gives ‖f‖ ≤ (Γ(2n)/|E_f|)^{2n}‖f‖_{E_f} ≤", and delete "This uses that Γ(·) is non-decreasing and
    Γ(2n)/|E_f| ≥ 1."
  - Replace "With log(1/‖f‖) < 𝔫_f + 1 (Lemma 4.1(a))" by "With log(1/‖f‖) ≤ ⌈L_f⌉ ≤ 𝔫^⌈⌉_f (Lemma 4.1(a))".
  - Add Theorem B′ with the proof of §2 (or cite [Rai1, Thm B.1] for ‖f‖ < 1).
  - In the proof of (c), add the K-bound: 𝔫^⌈⌉_f ≤ K(𝔫_f + 1). Then K = 6 for A = j/r (§2), and K_A < ∞ for j log(j+e)
    (§2).
- **F5 (Cauchy bullet).** Replace "𝔫^{(A^×)}_{fg} < e^{2e/r}(C_1(𝔫_f+𝔫_g+1)+1)" by
  "𝔫^{(A^×)}_{fg} < e^{2e/r}(13C_1(𝔫_f+𝔫_g+1)+1)".
- **Constructor's N144 summary (line 606):** after "Product rule via Theorem B (Prop. 5.4)", insert "(in general for the
  degree computed from ⌈log(1/‖f‖)⌉; for 𝔫_f itself when K_A < ∞)". The rest of the line ("linear in the Cauchy class,
  polynomial in j log j") stays true after F1′ and F5.

### 5. Recommended sheet wording (supersedes the N144 "Products" item and the optional N143 remark above)
**N144**, product item:
```latex
\item \textbf{Products.} Let $f,g\in\mathcal C_A$ be nonzero, with $A$ extended as in \cite[(1.7)]{NSV}. Write
$L_f=\log(1/\|f\|_{[0,1]})$ and let $\mathfrak n^{\lceil\rceil}_f:=N_A(e^{-\lceil L_f\rceil})$ be the Bang degree computed from the integer
level $\lceil L_f\rceil$ (Rainer's normalization; $\mathfrak n_f\le\mathfrak n^{\lceil\rceil}_f$, with equality if $L_f\in\mathbb Z$).
Put $n=\max(\mathfrak n^{\lceil\rceil}_f,\mathfrak n^{\lceil\rceil}_g,1)$, $\Gamma(m)=4e^{4+\gamma(m)}$ and
$\Lambda=\mathfrak n^{\lceil\rceil}_f+\mathfrak n^{\lceil\rceil}_g+2+4n\log(3\Gamma(2n))$. Then $\|fg\|_{[0,1]}>e^{-\Lambda}$, and
$fg\in\mathcal C_{2A}$ with $\mathfrak n^{(2A)}_{fg}\le N^{(2e)}_A(e^{-\Lambda})$. If $A(j)/j$ is non-decreasing, then also
$fg\in\mathcal C_{(1+1/j)A}$ with $\mathfrak n_{fg}\le N_A^{(e(1+1/(\lfloor\Lambda\rfloor+1)))}(e^{-\Lambda})$. In a regular class
$\Lambda\le C_\gamma(\mathfrak n^{\lceil\rceil}_f+\mathfrak n^{\lceil\rceil}_g+1)$ with $C_\gamma=2+4\log(12e^{4+\gamma})$. If moreover
$N_A(e^{-m-1})\le K(N_A(e^{-m})+1)$ for all $m\ge0$, then $\Lambda\le(2K+1)C_\gamma(\mathfrak n_f+\mathfrak n_g+1)$. This holds with
$K=6$ in every Cauchy class $A(j)=j/r$ ($\gamma=1$), which gives the linear rule
$\mathfrak n_{fg}<e^{2e/r}\big(13C_1(\mathfrak n_f+\mathfrak n_g+1)+1\big)$ in the class $(1+1/j)A$. It holds with an absolute $K$ for
$A(j)=j\log(j+e)$, which gives $\mathfrak n_{fg}\le(\mathfrak n_f+\mathfrak n_g)^{e^e+o(1)}$. The proof uses \cite[Theorem~B]{NSV} in the
form its proof establishes: (1.8) with $2\mathfrak n_f$ replaced by $2n$ for every integer $n\ge\max(\mathfrak n^{\lceil\rceil}_f,1)$
(apply the proof to $e^{L_f-\lceil L_f\rceil}f$; cf.\ \cite[Theorem~B.1]{Rai1}). \emph{Open:} whether the regular-class bound holds
with $\mathfrak n_f,\mathfrak n_g$ and a constant depending only on $\gamma$. The two degrees are not comparable uniformly in $\gamma$.
```
- N144 "Our progress" line: `partial: product rule (in general for the degree computed from $\lceil\log(1/\|f\|)\rceil$; for $\mathfrak n_f$ itself in the Cauchy class and for $j\log(j+e)$), derivative rule; sums need a lower bound for $\|f+g\|$; quotients not addressed`.
  The "verified" prefix applies to these corrected statements: the blind reconstruction proved them, and this adjudication
  checked them.

**N143**, replacing the parenthetical after the quotation of Theorem B in "In the source":
```latex
(As printed, Theorem~B fails when $\mathfrak n_f=0$: for $A(j)=j/e$, $f=\frac12+0.3x$ and $E=[0,0.1]$ one has $\mathfrak n_f=0$ but
$\|f\|_{[0,1]}=0.8>0.53=\|f\|_E$. Moreover, the proofs of Theorems~A and~B in \cite{NSV} treat $\log\|f\|^{-1}_{[0,1]}$ as an integer.
In general they prove both theorems with $\mathfrak n_f$ replaced by the Bang degree with $\lceil\log\|f\|^{-1}_{[0,1]}\rceil$ in place of
$\log\|f\|^{-1}_{[0,1]}$ in (1.6) (Rainer's normalization), and Theorem~B with $2\mathfrak n_f$ replaced by $2n$ for every integer $n$
at least this degree and at least $1$. In the proof of Claim~4.10 the intermediate bound $\min B_f>e^{-\mathfrak n_f-1}$ fails, e.g.\
for $M_j=e^{-j}$ and $f=0.99e^{-2}(1+x+x^2/2)$. Whether the theorems hold as stated when $\mathfrak n_f\ge1$ and
$\log\|f\|^{-1}_{[0,1]}\notin\mathbb Z$ is not settled here.)
```
**N145** (optional): in the Precise restatement, change "By Theorems~A and B of \cite{NSV}, $\mathfrak n_f$ bounds" to "By
Theorems~A and B of \cite{NSV} (proved there when $\log\|f\|^{-1}_{[0,1]}$ is an integer; see N143), $\mathfrak n_f$ bounds". No N145
result uses Theorem A or B.

