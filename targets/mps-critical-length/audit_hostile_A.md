Curated by Paata Ivanisvili

# N138 at the critical length: hostile audit A

- Audited: `constructor_A.md`, md5 `5a90e1890826f518d6e17c2c7e096356` (Theorem 1, Corollaries 1-3, Propositions 2-4), and `constructor_A2.md`, md5 `3f5d3ff121896d91c6cd0200e65cef79`
  (version of 02:22 PT; Theorems 2-5, Propositions 5, 6; added to the task at 02:15 PT). The preceding version of that file (02:09 PT, md5 `c6600f71e4a0b390504c5cbb30a01491`, without Theorem 5) was read completely too.
- Work done 01:20-02:35 PT, Tuesday 22 December 2026. No `blind_*` file of the target was opened before this report was finished. One line about the outcome of the blind reconstruction reached
  me by message (that it is positive, and that it has a constant of the form c_0 L cos α without separation); Section 4 below was found independently of its text, but not of that line.
- Code: `code_audit_A/` (own code). Third-party papers were read in /tmp only.

## 1. Verdicts
    10|
| claim | verdict |
|---|---|
| A, Theorem 1 (common half-plane, every length L > 0) | **VALID** |
| A, Corollaries 1, 2, 3 | **VALID** |
| A, Proposition 2 (elementary bound, weights by frequency) | **VALID** |
| A, Proposition 3 (sufficient window condition) | **VALID** |
| A, Proposition 4 (the condition fails for a_j ~ (-1)^j on {1,…,N}) | **VALID** |
| A2, Theorem 2 (centres and directions changing from scale to scale) | **VALID** |
| A2, Theorem 3 (one centre anywhere in the closed interval, weights by frequency) | **VALID** |
    20|| A2, Theorem 5 (superposed centres; contains Theorem 2) | **VALID** |
| A2, Theorem 4 (bounded gaps, one special centre) | **VALID** (in the version of 02:09 PT one constant was wrong; corrected in the final version) |
| A2, Propositions 5, 6 (real coefficients) | **VALID** |
| texts: status lines, §5 and §8 of A | **VALID WITH FIXES** (F1-F5: wording only) |
| what it settles | the printed question for coefficients in a common half-plane, in particular a_j = 1. **N138 stays partial:** the question is printed for all a_j ∈ C |
| novelty | new as far as I can tell; a small step beyond Nazarov's argument (one change) |

No gap was found. Theorem 1 can be strengthened, with a shorter proof (Section 4): no separation is needed and the constant is c_0 L cos α with an absolute c_0. I recommend this form for the sheet,
provided the second check covers it.

    30|## 2. Proof check of constructor_A.md

**The points of the task.**

1. *Circle of length L; are orthogonality, H^∞ and "no negative frequencies" legitimate when the λ_j are not multiples of 1/L?* Yes. The only orthogonal system used is e(st/L), s ∈ Z, in L²(I_L), and it is
   applied to |f_m| restricted to I_L, never to the exponentials e(λ_jt). h_m is the analytic completion of that restriction, so ‖h_m‖² ≤ 2‖f_m‖² on I_L and Re h_m = |f_m| a.e.; h_m ∈ H²(D) in z = e(t/L), its real
   part in D is the Poisson integral of |f_m| ≥ 0, so G_m = exp(-εH_m) ∈ H^∞(D), |G_m| = e^{-εS_m} a.e., and only the frequencies s/L ≥ 0 occur. The L² norm of f_m over I_L comes from the
   Selberg/Montgomery-Vaughan bound (constant L + 1), valid for every length and every 1-separated real set. (3.2)-(3.4) and κ = 2+√2 recomputed: correct.
   *(3.7).* G_m - 1 = Σ_{s≥0} g'_{m,s} e(st/L) converges in L²(I_L); it is multiplied by the bounded function e(λ_kt)f_mφ and integrated over I_L. This is a continuous linear functional on L²(I_L), so termwise
   integration is allowed and no periodicity of the product is used. Since supp φ ⊂ I_L, each term is φ̂(λ_k - λ_j + s/L) exactly. One-sidedness enters only as λ_k - λ_j + s/L ≥ λ_k - λ_j ≥ k - j > k/2.
    40|   The bound Σ_{s≥0} φ̂(y+s/L)² ≤ B_L²(y^{-3} + (L/2)y^{-2}) is right. (3.8) recomputed: correct, D_L depends on L only.
2. *(3.5) and the targets 1/j.* |f_m| ≤ 2^m·2^{-m} = 1; on [0,1], x ≤ (1-e^{-εx})/(1-e^{-ε}) by concavity; Σ_m(e^{-εS_m} - e^{-εS_{m-1}}) telescopes to 1 - e^{-εS_{-1}} ≤ 1. Correct. In (3.6) all blocks occur
   and all terms are ≥ 0, so M_k ≥ 1/k. With targets c_j/j, c_j ≥ 0 bounded below, the same works; with sign-changing targets it does not.
3. *Numerics.* Section 5.
4. *Literature.* Section 7.
5. *Outdated sentences.* Section 9.

**The seven points of §7 of constructor_A.md.** 1, 2: see above. 3: φ̂ = ψ̂(L·)² ≥ 0 because ψ is real and even; supp φ ⊂ [-L/2, L/2]; φ̂(0) = 1. Correct. 4: the order of choices is ψ, then A_L, B_L, D_L, then ε, then c(L,α);
nothing depends on N, Λ, a. Correct. 5: correct (Selberg's constant X + 1/δ with δ = 1). 6: consistent with integer Dirichlet kernels, dilations λ_j = gj (1 < g < 2) and the Bonami-Révész examples, which concern the share
    50|of the total mass near 0 and not its size. 7: Proposition 4 is uniform in the windows because only A and B enter; Σ_n(-1)^nφ̂(n) = φ_c(1/2) + φ_c(-1/2) = 0 has the right sign convention: for a continuous φ_c supported in
[-1/2,1/2] the periodization at t = 1/2 has the two terms φ_c(±1/2), both 0.

**Proposition 2.** The integral of h(t)e(μt) is (i/(πμ))(1 - sinc μ); recomputed. The maximum of sinc on [1,∞) is 0.1284 at x = 2.4590, so κ_0 > 0.87. The first bound needs no separation.

**Proposition 3.** (a), (b), (3.4) use |u_j| = 1 only; the bound for F_* uses ‖φ_m‖_∞ ≤ A; the error estimate uses the decay of each φ̂_m separately. Correct. That the window may depend on the block m but not on k is
used correctly.

## 3. Proof check of constructor_A2.md

    60|**Theorems 5 and 2.** Φ_{m,i} = (φf_{m,i})*μ_i vanishes outside I because supp φ ⊂ [-ρ,ρ] and supp μ_i ⊂ [-1/2+ρ,1/2-ρ]. |Σ_iΦ_{m,i}| ≤ AM·A_m and A_m ≤ Σ_{J_m}1/j ≤ 1. (2.1): Selberg on the translated interval I - τ of length 1, Minkowski in τ,
Cauchy-Schwarz over at most K pieces; correct. The completion is applied to A_m, so (2.2), (2.3) follow as in the first report. (2.4) is Fubini plus the substitution t = s + τ; correct for every real y, in particular y = λ_k + s, where only |μ̌_i| ≤ M is
used. (2.5): the terms with i(j) = i(k) carry the common factor μ̌_{i(k)}(λ_k), so they add up to μ̌_{i(k)}(λ_k)X_k with X_k ≥ 1/k real; correct. (2.6): recomputed, D = 16KAκ + √(20K)κ²B. (2.7): for each b at most d pairs at distance d straddle b; the three
partial sums are ≤ C_1/b, 2C_1/b, 6B'/b; at most K of the numbers b lie in a dyadic block, so ΣΣ ≤ 2K(3C_1+6B'). These terms are absorbed by Ingham's inequality max|a_k| ≤ 2∫_I|f| for 1-separated frequencies on an interval of length 1 (Ingham 1950;
quoted as Theorem 1.4 in arXiv:2409.07093, constant 1/2 at the critical length). This is where separation and the length 1 enter. The conclusion follows with ε = min{1, c₀cos α/(2MD)}. Theorem 2 is μ_i = δ_{τ_i}. The example δ_τ + δ_{-τ} is right.

**Theorem 3.** Both signs of τ checked: T̂(λ) = e(λτ)(1 - ∫χ'(±s)e(λs)ds)/λ, |r| ≤ min(1, C_χ/λ), |T̂(0)| ≤ π. At most R + 1 indices j ≥ 2 have λ_j - λ_1 < R. Correct, also at τ = ±1/2.

**Theorem 4.** Interior k ≥ 2: C_0c₀cos α/2 - 4 = 4. Special k with λ_k ≥ R: cos α/(2G) - cos α/(8G) ≥ cos α/(4G). For special k all terms of (2.5) come from other intervals, so |R_k| is part of the sum (2.7); the sums over interior and special k are two parts of
one sum over pairs, so C_0MC_R once is enough. The remaining at most R + 2 indices cost (C + c_1(R+2))max|a_k|. Correct. The shift to λ_1 = 0 multiplies μ_i by a unimodular function and does not change the hypotheses.

**Proposition 5.** |g| is even because the v_j are real; the two reflected intervals cover [-1/2-|τ|, 1/2+|τ|] for |τ| ≤ 1/2. Correct.

**Proposition 6.** Correct. The constant 1/2 can be replaced by 2/π: apply the inequality for real coefficients to Re(e^{-iθ}a_j) and average over θ, since the mean of |cos| is 2/π. So (2/π)C_R ≤ C(1) ≤ C_R.

**§6-8.** The table agrees with the theorems. The items marked heuristic in §7 are not claims and were not checked. The numerics of §8 are not used.

## 4. A stronger form of Theorem 1 with a shorter proof (the auditor's)
    80|
> **Theorem 1⁺.** There is an absolute constant c_0 > 0 such that for all L > 0, N ≥ 1, all real λ_1 < … < λ_N (no separation), all θ ∈ R and all a_j ∈ C with b_j := Re(e^{-iθ}a_j) ≥ 0,
>   ∫_{-L/2}^{L/2} |Σ a_j e(λ_jt)| dt ≥ c_0 L Σ_j b_j/j.
> In particular the left side is ≥ c_0 L cos α Σ|a_j|/j if all arguments of the a_j ≠ 0 lie within α < π/2 of θ. (c_0 = 1/7000 is admissible.)

The factor L is right (N = 1), and so is the first power of cos α up to the constant (a_1 = e^{iα}, a_2 = e^{-iα}, λ_2 - λ_1 → 0).

*Proof.* **(i) Reductions.** Put t = Ls: the frequencies become Lλ_j, so L = 1, I = [-1/2,1/2]. Let f = Σa_je(λ_j·) and f̃(t) = (e^{-iθ}f(t) + \overline{e^{-iθ}f(-t)})/2 = Σ b_je(λ_jt); then ∫_I|f̃| ≤ ∫_I|f|. Let n_j = ⌊λ_j⌋, let
m_1 < … < m_R be the distinct values of n_j and B_r = Σ_{n_j=m_r} b_j. If n_j = m_r then r ≤ j, so W := Σ_r B_r/r ≥ Σ_j b_j/j.
    90|
**(ii) The McGehee-Pigno-Smith function of the integers m_r.** Let κ = 2+√2, 0 < ε ≤ 1, ρ(n) = #{r : m_r < n}. There is F ∈ L^∞(I), |F| ≤ 2/ε, such that P(n) := ∫_I F(t)e(nt)dt satisfies
  P(m_r) = 1/r + E(m_r),  P(n) = E(n) for the other n ∈ Z,  |E(n)| ≤ 4κε/(ρ(n)+1).                                              (4.1)
Indeed let J_q = {r ≤ R : 2^q ≤ r < 2^{q+1}}, f_q = Σ_{r∈J_q} e(-m_rt)/r; then |f_q| ≤ 1, ‖f_q‖_2² ≤ 2^{-q}. Let h_q be the analytic completion of |f_q| on R/Z (Re h_q = |f_q|, ‖h_q‖_2 ≤ √2‖f_q‖_2, frequencies ≥ 0),
G_q = exp(-εΣ_{l>q}h_l), F = Σ_q f_qG_q. As in (3.4), (3.5): ‖G_q-1‖_2 ≤ κε2^{-q/2} and |F| ≤ 2/ε. E(n) = Σ_q∫f_q(G_q-1)e(nt)dt, and the term q vanishes unless m_r ≥ n for some r ∈ J_q, because otherwise all its
frequencies -m_r+s+n (s ≥ 0) are > 0; in the remaining terms 2^{q+1} > r ≥ ρ(n)+1, and each is ≤ ‖f_q‖_2‖G_q-1‖_2 ≤ κε2^{-q}. The sum over these q is ≤ 4κε/(ρ(n)+1).

**(iii) A multiplier of positive type.** φ(t) = 2(1-2|t|) on I. Then φ̂(y) = ∫_Iφ(t)e(yt)dt = (sin(πy/2)/(πy/2))² ≥ 0 and Σ_{n∈Z} φ̂(y-n) = φ(0) = 2 for y ∈ R (Fourier series at t = 0 of the 1-periodic extension of φ(t)e(yt)).

**(iv) Pairing.** The 1-periodic extension of f̃φ is continuous with Fourier coefficients g_n = Σ_jb_jφ̂(λ_j-n) ≥ 0, Σg_n < ∞. So ∫_I f̃φF = Σ_n g_nP(n) = Σ_r g_{m_r}/r + Σ_n g_nE(n). If n_j = m_r then 0 ≤ λ_j-m_r < 1 and
   100|φ̂(λ_j-m_r) ≥ 4/π²; since all terms are ≥ 0, the first sum is ≥ (4/π²)W. For the second let n_j = m_r. If n ≥ m_r - r/2, then ρ(n)+1 ≥ r/2 (at most m_r-n of the m_s lie in [n,m_r)), and these n contribute at most (2/r)·2 to
Σ_nφ̂(λ_j-n)/(ρ(n)+1). If n = m_r-i with i > r/2, then φ̂(λ_j-n) ≤ 4/(π²i²), and Σ_{i>r/2}i^{-2} ≤ 2/r (compare with 1/(i-1/2) - 1/(i+1/2)). So Σ_nφ̂(λ_j-n)/(ρ(n)+1) ≤ (4+8/π²)/r < 5/r and |Σg_nE(n)| ≤ 20κεW.
With ε = 1/(10π²κ) this is (2/π²)W. Hence (2/π²)W ≤ |∫_I f̃φF| ≤ 2·(2/ε)∫_I|f̃|, that is ∫_I|f| ≥ εW/(2π²) = W/(20π⁴κ) ≥ W/7000. ∎

*Remarks.* (1) Only integer orthogonality is used; no L² inequality for real frequencies, no window depending on L. (2) The two ingredients are the classical dual function for integers and the constructor's idea of a multiplier
of positive type; the transfer to the integers ⌊λ_j⌋ and the symmetrization f̃ are mine (the symmetrization is also the proof of Proposition 6). (3) Corollaries 1-3 follow with c(L,α) = c_0 L cos α; Corollary 2 with
c_0(L-2|τ|)cos α. (4) The argument says nothing for coefficients of both signs: then the terms of the first sum in (iv) no longer have one sign.

## 5. Numerics (evidence only)

   110|- `dual_check.py` (N = 64; six sets: integers, dilation 1.9, dyadic runs with jumps 1/2, random gaps, clusters with wide gaps, growing gaps; L = 1, 0.37, 0.1, √2): sup|F| ≤ 4.6 (bound 1/(1-e^{-ε}) ≥ 10.5), no negative frequencies
  (≤ 1e-8, aliasing), |G_m| = e^{-εS_m}, k·M_k ≥ 1, k|E_k| ≤ 1.34 (bound D_Lε ≥ 15), k·Re P_k ≥ 0.81.
- `transfer_check.py` (A), `alias_check.py`: identity (3.7) with non-periodic products, for (k,m) = (4,0), (8,1), (16,2), (32,3) and the same 24 cases. In 21 cases the relative error is ≤ 3e-4. In the other three the
  smallest values are below 1e-12 and the relative error is of order 1; this is the discretization: the discrete G_m has spurious negative frequencies, the difference decreases when the grid is refined, and with these
  frequencies removed the two sides agree to 1e-17 (tested for L = 1, growing gaps).
- `transfer_check.py` (B), `unseparated_check.py`: the dual function of Section 4: (ρ(n)+1)|E(n)| ≤ 0.18 (bound 1.37 at ε = 0.1), Σ_nφ̂(λ_j-n)/(ρ(n)+1) ≤ 2.3/r (bound 4.82/r), k·Re∫e(λ_kt)Fφ ≥ 0.42; ratios for clustered, repeated
  and random frequencies without separation ≥ 0.51.
- `try_to_violate.py`, attempt to violate Theorem 1 (R = ∫_{I_L}|f| / Σ|a_j|/j). (1) a_j = 1, six families, L = 1, 0.5, 0.1, N = 16,…,1024: R/L ≥ 0.359, slowly decreasing for dilations with step just below 2/L (the limit is 2/π² there).
  (2) a_j ≥ 0, minimized over the coefficients and all gaps ≥ 1: min R/L = 0.715, 0.536, 0.427, 0.359, 0.315, 0.286 for N = 2, 4, 8, 16, 32, 64, the same for L = 1, 0.5, 0.2 up to 2 %: the separation constraint is inactive and the
  problem is scale invariant, as Theorem 1⁺ predicts. (3) |arg a_j| ≤ 1.2: min R/(L cos α) ≥ 0.68. (4) Control: for α = π/2 and L = 1/2, a_j = (-1)^{j-1}binom(n,j-1), λ_j = j gives R = 7e-2, 2e-2, 1e-3, 5e-6 for n = 4, 8, 16, 32.
  So for L < 1 the half-plane condition cannot be dropped: |f| = (2|sin πt|)^n there, exponentially small against Σ|a_j|/j. No violation found.
- `a2_check.py`, attempt to violate Theorems 2, 3, 5 and Proposition 5 (minimization over moduli and gaps, N = 8, 16, 32, 64; opposite directions on consecutive dyadic blocks, centre 1/2, signs of cos(2πλτ), real coefficients): all ratios
  ≥ 0.39. These are local minima only (for real coefficients the starts with random signs end above the value 0.29 of nonnegative coefficients at N = 64). No violation found.

## 6. What the result says about the printed question
   120|
The source (Nazarov 1995, §1, archived draft lines 73-93) prints: "We are going to show that the same inequality is true for arbitrary exponential polynomial p(t) = Σ a_je^{2πiλ_jt} with real exponents λ_j ∈ R satisfying λ_{j+1}-λ_j ≥ 1 if we
replace the integral over [-1/2,1/2] by that over I = [-Δ/2,Δ/2] with any Δ > 1, the constant c in the right hand part depending on Δ only (unfortunately I don't know whether it is possible to take Δ = 1)." The inequality is the one
with Σ|a_j|/j and a_j ∈ C. So the printed question is C(1) > 0 for **all** complex coefficients. It has no "in particular" part; the sentence "In particular, is ∫|Σe(λ_jt)| ≥ c log N" stands only in the restatement of our sheet.
- *Settled:* the inequality at Δ = 1 (and on every shorter interval) for all coefficients in a common half-plane, with the factor cos α; in particular Littlewood's case a_j = 1, for which even divergence was not known.
- *Open:* all a_j ∈ C. By Proposition 6 of A2 this is the same as the case of real coefficients of both signs.
- *Status:* partial, because the question is asked for arbitrary complex coefficients.

## 7. Literature and novelty

   130|Read: Nazarov's draft (§1), arXiv:2303.10919 (introduction, appendix), arXiv:2311.17714 (§4.2, §5), arXiv:2409.07093 (introduction), arXiv:0711.0676 (Theorems 2 and 5; quoted correctly: take E = {1/4 ≤ |s| ≤ 1/2}, p = 1), arXiv:1006.4323 and
Borwein-Erdélyi 1997 (sums on short arcs: bounds exp(-c/length), no log N), arXiv:2602.16482. Searches (arXiv, web, 22 December 2026): Littlewood problem with real frequencies, critical length, nonnegative coefficients, positive definite, short
intervals, Hudson-Leckband, Ingham at the critical length. Hudson-Leckband concerns the mean over long intervals. The papers of 2023-2025 state T = 1 as open and do not single out nonnegative coefficients. Classical relatives: for nonnegative
coefficients and weights by frequency the statement is elementary (Proposition 2; compare the integrability theorems for sine series with b_n ≥ 0). I found neither Theorem 1 nor Corollary 1.

Verdict: **new as far as I can tell**; the step beyond Nazarov is small and should be described as such: his construction (after McGehee-Pigno-Smith) with a window of positive type. A2: Theorems 2 and 5 new as far as I can tell (same method); Theorem 3 and
Propositions 5, 6 are elementary.

## 8. Fixes

   140|F1. (A: title, status line, §1 heading of Corollary 1, §5, §8) "Littlewood part of Nazarov's question", "the 'in particular' question": the source has no such part. Write "the Littlewood case a_j = 1 of the question" and say that the restatement is ours.
F2. (A, §8) Delete "(Constructor A of the second 24-hour run; audit pending.)".
F3. (A, §8) "which forces Δ > 1": write "this is the step where he uses Δ > 1".
F4. (A, §5) "The critical length matters only for other phases": heuristic; write "for these coefficients the length plays no role".
F5. (A, §5, Open) Replace the description of the open cases by Proposition 6 of A2: the open case is that of real coefficients of both signs.
F6. (A2) "exactly d pairs": "at most d pairs"; the Q_i are nonempty; the letter C_R is used for two different constants ((2.7) and Proposition 6).
F7. (optional) State Theorem 1 in the form of Section 4; replace 1/2 by 2/π in Proposition 6.

   150|All fixes are minor; none touches a proof.

## 9. Sentences that become outdated

`paper/mps-inequality/main.tex` (md5 `2295cd4fda7e8f4e21ef5a9d6232027d`; Theorem 1.2(b) = ll. 184-188, Question 9.6 = ll. 967-969):
- ll. 967-971, Question 9.6 "Does L_N(1) → ∞? Is L_N(1) ≥ c log N?": **answered, yes to both.** The comment after it (L_N(1) ≥ 1/2, and the two bounds H_N/(260.1k), H_N/(272.68(b+1)) for a = (1,…,1)) is superseded.
- l. 939 (after Question 9.2) "in the Littlewood case a = (1,…,1) … this seems to be the first open case": no longer open for a = (1,…,1) nor for coefficients in a half-plane; Question 9.2 itself stays open.
- l. 45 (abstract) "This question remains open" and l. 68 "The question in parentheses is open … We do not answer it in general": still true for general coefficients, but the positive answer for coefficients in a half-plane should be added.
- l. 851, l. 919 (and the last sentence of the abstract): "compatible both with C(1) > 0 and with C(1) = 0". The minimizers found have coefficients with a common phase to within 5.1·10^{-3}; for such coefficients the ratio is bounded below
  for every N by Theorem 1. So these configurations can never show C(1) = 0; a counterexample must have coefficients that are not in a half-plane.
- ll. 184-188, Theorem 1.2(b): true. It can now be completed: c_0 log N ≤ L_N(1) ≤ (2/π²)log N + O(log log N). Likewise ll. 856-857 (numerics of the Littlewood case).

Sheet N138: ll. 28-32 (head); ll. 45-52 ("In particular …" is ours, not the source's); l. 62 ("for T = 1 and real frequencies nothing is known"); l. 84 ("so a bound c log N at Δ = 1 would force c ≤ 2/π²": the bound now holds, and its constant is ≤ 2/π²);
ll. 97-99 ("and its Littlewood case; we do not even know whether the infimum … tends to infinity"); ll. 107-110 (numerics, as above). Sheets N132, N133: they do not mention the question; nothing becomes outdated.

`catalog/openness/E1_uncertainty.md`: l. 328 ("for T = 1 and real frequencies, nothing"), l. 339 ("need room T - 1 > 0"); the literature status STILL OPEN (l. 318) stays. `catalog/papers/P007.md`: l. 18 (the bracket "In particular …" is answered and is not in the
source), l. 20. `problems.yaml` ll. 4340-4341 and the generated tables: by the new record. Dated logs need no change.

## 10. Accepted wording

> *Theorem.* There is an absolute constant c_0 > 0 such that for all L > 0, all real λ_1 < … < λ_N, all ω ∈ C with |ω| = 1 and all a_j ∈ C with Re(\bar ω a_j) ≥ 0,
> ∫_{-L/2}^{L/2}|Σ a_je^{2πiλ_jt}|dt ≥ c_0 L Σ_j Re(\bar ω a_j)/j. In particular the inequality in Nazarov's question holds at Δ = 1, with the constant c_0 cos α, for all coefficients whose arguments lie in an arc of length 2α < π, and
> ∫_{-1/2}^{1/2}|Σ_{j≤N}e^{2πiλ_jt}|dt ≥ c_0 log N. For general complex coefficients the question remains open.

with the proof of Section 4, or Theorem 1 as stated in constructor_A.md with its proof. Credit: "The proof follows Nazarov's (after McGehee-Pigno-Smith) with one change: a multiplier of positive type. For general coefficients he needs a window that makes a
weighted matrix diagonally dominant, and this is where he uses Δ > 1." Novelty: "new as far as we can tell".

> *Reduction.* Let C_R be the best constant for real coefficients at Δ = 1. Then (2/π)C_R ≤ C(1) ≤ C_R. So the open case is that of real coefficients of both signs.
> *Linear phases.* If a_j = ω v_je^{-2πiλ_jτ} with v_j ∈ R of any sign, |ω| = 1 and 0 < |τ| ≤ 1/2, the inequality holds at Δ = 1 with the constant c(1+2|τ|)/2, where c(Δ) is the best constant for the length Δ > 1.

Theorems 2-5 of A2 as stated there. Not acceptable: "solves Nazarov's question", "the Littlewood part of Nazarov's question", "solved".
