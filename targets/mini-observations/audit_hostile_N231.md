# Hostile audit (second pass) — N231: constructor B, `constructor_B_N231.md`

Role: hostile auditor (`targets/ROLES.md`). Fresh agent, 2026-12-08. No git write commands were run; the only files written are
this one and the scratch folder `code_hostile_N231/`. File written incrementally; the verdict table (§0) is filled in last.

**Version audited.** `targets/mini-observations/constructor_B_N231.md` at commit `80a14858` (message "mini-observations N231:
constructor B (natural bounded version answered yes; sharp Orlicz condition; audit pending)"), md5
`14301ecfeafd2060e3cb99452caf3fb3` — verified at the start of the audit (`md5sum`, `git log`), 562 lines.

**Inputs read.** `targets/ROLES.md`; the audited file (all 562 lines); `catalog/openness/W001_unsolved_page.md`, block W001-Q3
(lines 110–145); `paper/mini-observations/main.tex`, abstract item (4), §"Almost periodicity at the centre of the disc" (lines
519–694: the question, Definitions, Lemma lem:ap, Proposition prop:onesided, Lemma lem:outer, Theorem thm:ap, Proposition
prop:apmean, the Remark on unboundedness, Scope and novelty); `targets/mini-observations/AUDIT.md` (item O5); `problems.yaml`,
entry N231 (lines 5004–5029); `code_B_N231/` (script and output).

---

## 0. Verdicts (summary; details in §3–§8, fixes in §9, novelty in §10)

| Result (constructor's numbering) | Verdict | Novelty |
|---|---|---|
| Interpretation (natural version: k ∈ ℤ, A(𝔻), sup_k ‖f_k‖_∞ < ∞, Bohr, every ζ) | VALID | — |
| (T), Lemma 2.1 (Parseval) | VALID (notation fix N1) | KNOWN |
| Corollary 2.2 (M_k(a_{k+n}a_{−k}) = Σ a_λ² e^{inλ}) | VALID | KNOWN (Bohr convolution theorem) |
| Lemma 2.3 (uniqueness) | VALID | KNOWN |
| Lemma 2.4 (countable spectrum ⇒ C(K), K metrizable) | VALID | KNOWN |
| Lemma 3.1 (bounded pointwise limits in H^∞) | VALID | KNOWN |
| Lemma 3.2 (fibrewise F. and M. Riesz) | VALID WITH FIXES (N2 measurability class; N3 wording/citation) | KNOWN (de Leeuw–Glicksberg 1963, Thm 3.1; Forelli 1967) |
| Proposition 3.3 (no moving atoms) | VALID | NEW AS FAR AS WE CAN TELL (short corollary of dLG) |
| Theorem 1 (spectral rigidity) | VALID | NEW AS FAR AS WE CAN TELL |
| Theorem A (natural version: YES) | VALID WITH FIXES (N4: citation for scalar Bohr AP in (c); self-contained replacement given) | NEW AS FAR AS WE CAN TELL |
| Remark 5.1 | VALID | — |
| Theorem A′ (∫ log⁺ sup_k \|f_k*\| < ∞ suffices) | VALID (cosmetic N5) | NEW AS FAR AS WE CAN TELL |
| Remark 6.1 (Smirnov class) | VALID (modulo the two classical facts, as tagged) | NEW AS FAR AS WE CAN TELL |
| Theorem B (sharpness on the Orlicz scale) | VALID | NEW AS FAR AS WE CAN TELL (re-tuning of O5) |
| Lemma 7.1 | VALID | KNOWN |
| Theorem C (averages of bounded W-/B-AP families) | VALID | NEW AS FAR AS WE CAN TELL (probably folklore) |
| Lemma 7.2 (one-sided definitions agree) | VALID (optional N6) | NEW AS FAR AS WE CAN TELL (probably folklore) |
| Corollary C (bounded W/B versions, k ∈ ℤ and k ≥ 0; analyticity not needed) | VALID | NEW AS FAR AS WE CAN TELL |
| Remarks 8.1–8.4 (incl. no H^∞-norm upgrade) | VALID (cosmetic N7) | 8.4: NEW AS FAR AS WE CAN TELL |
| R1–R3 (§8.6) | correctly tagged open/conjecture; not used | — |

**Overall: VALID WITH FIXES.** No gap; all fixes are minor and fully specified (§9). Theorem A answers the natural
(uniformly bounded, two-sided, Bohr) version of N231 **positively**. Recommendation and consequences for `problems.yaml`,
the paper and the openness file: §11. The blind reconstruction required by `targets/ROLES.md` is still pending.

---

## 1. Source and interpretation

**Source text.** The paper cites an archived copy of Nazarov's page (16 June 2010). I fetched the raw HTML of that archived
copy (URL as listed in `catalog/papers/W001.md`; stored outside the repository in `/tmp`). Problem 3 reads, in
substance: *f_k analytic in the unit disc and continuous up to the boundary; the sequence (f_k(z))_k is almost periodic for
every z on the unit circle; must (f_k(0))_k be almost periodic?* No index set, no uniform bound and no notion of almost
periodicity are specified. The paper's quotation (§"Almost periodicity at the centre of the disc") agrees with it.

**Interpretation used by the constructor** (lines 28–42): f_k ∈ A(𝔻), k ∈ ℤ, sup_k ‖f_k‖_∞ < ∞, Bohr almost periodicity
on every ζ ∈ 𝕋, conclusion at the centre. This is exactly the "natural version" left open by the project:
- the openness block W001-Q3 (`catalog/openness/W001_unsolved_page.md`, lines 110–145) records the natural form (two-sided,
  uniformly bounded, Bohr) as STILL OPEN and names the key difficulty as boundary spectra that vary with ζ;
- the paper's abstract, item (4) (`main.tex` lines 56–60), says "the version with k ∈ ℤ and uniformly bounded f_k remains
  open", and Scope and novelty (lines 684–687) says "The natural version of the question, with k ∈ ℤ and
  sup_k max_{𝔻̄} |f_k| < ∞, remains open as far as we know";
- `AUDIT.md`, item O5, and `problems.yaml`, N231: "the literal question is false …; the natural bounded version remains open".

The strengthenings in Theorem A (a.e. ζ instead of every ζ; H^∞ instead of A(𝔻); conclusion at every z ∈ 𝔻, in L^p and
locally uniformly) only make the positive answer stronger; for f_k ∈ A(𝔻) the Borel representative f_k* of line 152 is
the restriction f_k|_𝕋 at every point, so the hypothesis of Theorem A is implied by that of the natural version.
The one-sided Bohr reading (k ≥ 0, bounded) is false (z^k; the paper's Proposition prop:onesided), the unbounded reading is
false (O5). The constructor's claim in §8.7 that every reading is now decided, except the refinements R1–R3 of §8.6, is
correct as far as the readings in the paper and the openness block go. (A further reading not mentioned anywhere — weak
almost periodicity in the sense of Eberlein — is not a standard meaning of "almost periodic" and is ignored.)

**Verdict on the interpretation: VALID.**

---

## 2. Numerics (evidence only)

**Rerun of `code_B_N231/`.** The constructor's script writes its output next to itself, which would overwrite an existing
file; I therefore ran a byte-identical copy, `code_hostile_N231/rerun_identity_check.py` (numpy 2.5.5, mpmath 1.3.0,
`nice -n 10`, one thread, 0.87 s). Its output `code_hostile_N231/rerun_identity_check_out.txt` is byte-identical to
`code_B_N231/identity_check_out.txt` (`diff` empty): part (1) the product-mean identity (2.1) with K = 2·10^5, agreement
~2·10^{-4}; part (2) the harmonic family has ĉ_{−1}(−1) = 1; part (3) (6.1) for Φ(t) = t/log(e + t), s = 0, l ≤ 12, every
term equal to 2^{-l} (sum 0.999756).

The constructor's part (1) uses a trigonometric polynomial, so it cannot see a failure caused by infinitely many
frequencies. I wrote independent checks, `code_hostile_N231/hostile_checks.py` → `hostile_checks_out.txt` (13 s):

- **(A) Corollary 2.2 for a genuinely limit-periodic, complex, non-even sequence with infinitely many frequencies:**
  a_k = e^{ikθ₀} c_{ν(k)} (k ≠ 0), a_0 = 0, θ₀ = 0.7317, c_l = 0.3^l × (random complex). The symmetric means with
  K = 2^{21} of a_{k+n} a_{−k} agree with Σ_λ a_λ² e^{inλ} (coefficients from the FFT of the 2^{16}-periodic truncation,
  sup error ≤ 0.3^{16}) to 3·10^{-8}–6·10^{-8} for n ∈ {0, 1, 3, −5}; the "wrong" pairing M(a_{k+n} a_k), predicted to be
  Σ_λ a_λ a_{−λ} e^{inλ} = 0 because 2θ₀ ∉ 2πℤ[1/2], is ≤ 3·10^{-7} in modulus. So the squares a_λ² (not |a_λ|², not a_λ a_{−λ})
  appear, as claimed.
- **(B) Remark 8.4:** |ψ_l(w_l)| = 1; |ψ_l(1)| = cos(1/(2l))^{l⁴} is below e^{−l²/8} for l ∈ {1, 2, 3, 4, 6, 8};
  ‖ψ_l‖_{L²(𝕋)} = 0.71, 0.37, 0.25, 0.19, 0.13, 0.094 (≈ 0.75/l). So the integers 2^M are L²-almost periods of k ↦ f_k
  (as Theorem A(a) predicts) while ‖f_q − f_0‖_∞ = 1 for every q ≥ 1.
- **(C) Theorem B construction for Φ(t) = √t, l ≤ 3, s ∈ {0, log 2}** (2^{22}-point grid, C^∞ plateau, analytic completion
  by FFT): ∫ψ_l ≥ μ_l/2; ∫h_l dm = ls to 10^{-6}; max h_l ≤ 2βl/μ_l; max |Re F_l − h_l| ≤ 2·10^{-12}; φ_l(0) = e^{ls};
  ∫Φ(log⁺ max_{l≤3} |φ_l|) dm = 0.545 (s = 0), 0.562 (s = log 2), below the bound Φ(0) + Σ_{l≤3} μ_l Φ(2βl/μ_l) = 0.875;
  and ∫ log⁺ max_{l≤3} |φ_l| dm = 5.853 ≥ Σ_{l≤3} (ls + l(1 − μ_l)) = 5.836 (s = 0), 10.070 ≥ 10.062 (s = log 2), as in the
  "Consistency" paragraph.
- **(D) Divisibility obstruction behind the sanity check after Proposition 3.3:** with B the Blaschke factor at 1/2,
  e^{iθ} = B and w = B³, the function w e^{−inθ} = B^{3−n} has all negative Fourier coefficients ≤ 2·10^{-16} for
  n ∈ {0, 2, 3} and a negative coefficient of modulus 0.75 for n ∈ {4, 5}: a single moving frequency violates the hypothesis
  of Proposition 3.3 for large n, exactly as claimed.

No numerical check disagrees with any claim of the audited file.

---

## 3. Line-by-line: §2 (almost periodic sequences) and §3 (disc, torus, no moving atoms)

**(T)** (lines 76–79). |Σ_{k=j}^{j+L−1} e^{ikλ}| = |e^{iLλ} − 1|/|e^{iλ} − 1| ≤ 2/|1 − e^{iλ}|; uniform convergence of
window means of a trigonometric polynomial to p_0; M(Pe_{−λ}) = p_λ; M(PQ̄) = Σ p_λ q̄_λ (constant term of PQ̄). Both kinds
of averages are windows ([−K, K] on ℤ, [0, K) on ℕ₀). **VALID.**

**Lemma 2.1 (Parseval)** (lines 80–93). Checked: ‖·‖_2 is a seminorm (Minkowski for each 𝔐_K, then limsup); the bound
limsup_K |𝔐_K(xȳ) − 𝔐_K(P_NQ̄_N)| ≤ ‖x − P_N‖_2‖y‖_2 + ‖P_N‖_2‖y − Q_N‖_2 follows from
xȳ − P_NQ̄_N = (x − P_N)ȳ + P_N(ȳ − Q̄_N) and Cauchy–Schwarz; ‖y‖_2 < ∞ and sup_N ‖P_N‖_2 < ∞. (i): every limit point of
𝔐_K(xȳ) lies within ε_N of M(P_NQ̄_N) for every N, so the bounded sequence 𝔐_K(xȳ) has a single limit point. (The text
says "both limsup_K and liminf_K" for a complex sequence; read "every limit point". Cosmetic.) (ii): |x_λ − (P_N)_λ| ≤
‖x − P_N‖_2 ‖e_λ‖_2; Parseval for trigonometric polynomials makes ((P_N)_λ)_λ Cauchy in ℓ²(𝕋_λ); its ℓ² limit equals the
pointwise limit (x_λ)_λ, which therefore has countable support, and Σ|x_λ|² = lim M(|P_N|²) = M(|x|²) by (i) with y = x,
Q_N = P_N. (iii): ℓ² convergence of both coefficient families. The hypothesis holds for Bohr AP sequences (‖·‖_2 ≤ sup) and,
by Lemma 7.1(a), for bounded W-/B-AP sequences. *Notation:* in (iii) ȳ_λ must mean \overline{y_λ} (not the coefficient
(ȳ)_λ = \overline{y_{−λ}} of the sequence ȳ), and in line 93 "(Q̄_N)_λ" must mean \overline{(Q_N)_λ}; the proof of
Corollary 2.2 uses the notation (ȳ)_λ for the other object and is consistent with this reading. **VALID** (fix N1 of §9,
notation only).

**AP(ℤ) is a closed conjugation-, translation-, reflection- and modulation-invariant subalgebra** (lines 95–96). **VALID.**

**Corollary 2.2** (lines 97–108). Lemma 2.1(iii) is applied to x = a(· + n) and to ȳ with y = a(−·), both in AP(ℤ):
M(xy) = M(x \overline{ȳ}) = Σ_λ x_λ \overline{(ȳ)_λ}, and (ȳ)_λ = M(ȳ e_{−λ}) = \overline{M(y e_λ)} = \overline{y_{−λ}}, so
M(xy) = Σ_λ x_λ y_{−λ}. The shift changes a symmetric mean by at most 2|n| sup|a|/(2K+1), so x_λ = e^{inλ}a_λ; the
reflection j = −k gives y_{−λ} = a_λ exactly. Hence M_k(a_{k+n}a_{−k}) = Σ_λ a_λ² e^{inλ}, absolutely convergent since
Σ|a_λ|² = M(|a|²) ≤ sup|a|². Note that the symmetric averages are essential for the reflection step (with one-sided
averages y would not even be defined); the corollary is only used on ℤ. Numerically confirmed in part (A) of §2 with an
infinite spectrum. **VALID.**

**Lemma 2.3 (uniqueness)** (lines 112–121). v = |u|² ∈ AP(ℤ), M(v) = Σ|u_λ|² = 0 by Lemma 2.1. The set B of common
δ-almost periods of the frequencies is relatively dense: each t ∈ ℤ lies in a cell (of the finite cover of 𝕋^J) met by the
orbit, t − m_r ∈ B, so every interval of length ℓ = max m_r − min m_r meets B. The estimate
sup_k |v_{k+τ} − v_k| < η/6 + Σ|c_j|δ + η/6 < η/2 for τ ∈ B is right (Σ_j|c_j|δ < η/6). So v > η/2 on k₀ + B, and every
window of ℓ + 2 consecutive integers contains a point of k₀ + B; with v ≥ 0, M(v) ≥ η/(2(ℓ + 2)) > 0. **VALID.**

**Lemma 2.4** (lines 123–144). K = Hom(Γ, 𝕋) is closed in the metrizable compact 𝕋^Γ (Γ countable). (i) The characters of
the compact group K = Γ̂ are the evaluations (Pontryagin duality); a nontrivial character of K/H with H = cl ι(ℤ) would be an
evaluation at some γ ≠ 0 with e^{ikγ} = 1 for all k, impossible. (ii) Stone–Weierstrass on the evaluations. (iii) Total
boundedness of the translates of an AP sequence (finite-dimensional for trigonometric polynomials, stable under uniform
limits); every subsequential uniform limit u of a(· + k_j) has u_λ = x(λ)a_λ (λ ∈ Γ), u_λ = 0 (λ ∉ Γ) because
M(a(· + k)e_{−λ}) = e^{ikλ}a_λ and the mean is sup-norm continuous; Lemma 2.3 then forces a single limit; A(x) := u(0) is
independent of the sequence (interleaving), A∘ι = a, sup|A| = sup|a|; continuity by the diagonal choice of k_n (possible by
(i) and the definition of A(x_n)). All steps checked. **VALID.**

**Borel representatives** (lines 152–153). g*(ζ) := lim_N g((1 − 1/N)ζ) where the limit exists, 0 elsewhere: the
convergence set of a sequence of continuous functions is Borel and the limit is Borel; Fatou gives a.e. agreement with the
non-tangential limit; (gh)* = g*h* where both limits exist. For g ∈ A(𝔻), g* = g|_𝕋 everywhere. **VALID.**

**Lemma 3.1** (lines 154–162). ∫G_K* ζ^p dm = (z^pG_K)(0) = 0 for p ≥ 1 (Cauchy/Poisson representation of H^∞ by boundary
values); dominated convergence with the bound C; a bounded function with vanishing negative coefficients is the boundary
function of P[g] = Σ_{j≥0} ĝ(j)z^j ∈ H^∞ (Fatou); G_K(z) = ∫G_K* P_z dm → ∫gP_z dm. Only a.e. convergence on 𝕋 and the
uniform bound are used. **VALID.**

**Lemma 3.2 (fibrewise F. and M. Riesz)** (lines 164–180). This is the crux of the whole file; I checked it in detail.
- *Statement.* R complex Borel on 𝕋 × 𝕋_λ, R̂(j, n) = 0 for j ≤ −1 and all n ∈ ℤ, A Borel with **every** horizontal section
  A^λ m-null; conclusion |R|(A) = 0. The quantifier "every λ" is what is needed: the proof uses m(A^λ) = 0 for τ-a.e. λ,
  where τ is the λ-marginal of |R| and may be singular, so "Lebesgue-a.e. λ" would not suffice. Proposition 3.3 verifies
  the hypothesis for every λ (see below).
- *Disintegration.* The cited Ambrosio–Fusco–Pallara Thm 2.28 gives conditional probability measures σ_λ with
  λ ↦ σ_λ(B) **τ-measurable** (measurable for the τ-completion), not necessarily Borel as written in lines 170–171. Nothing
  in the proof needs Borel: g_p is then τ-measurable and bounded, g_p dτ is a complex measure, and
  ν(A) = ∫σ_λ(A^λ)dτ(λ) holds with a τ-measurable integrand. (A Borel choice also exists, via regular conditional
  probabilities on Polish spaces; the constructor's second citation, Bogachev II, Ch. 10, can serve for that version.)
  Fix N2 of §9.
- *Fourier step.* With h = dR/dν, |h| ≡ 1, and F(ζ, λ) = ζ^p h(ζ, λ) e^{−inλ}:
  ∫e^{−inλ}g_p dτ = ∫ζ^p e^{−inλ} dR = R̂(−p, n) = 0 (ζ̄^{−p} = ζ^p; −p ≤ −1). All Fourier–Stieltjes coefficients of g_p dτ
  vanish, so g_p = 0 τ-a.e.; Y₀ is a countable intersection of τ-full sets. Correct.
- *One-variable theorem.* κ_λ = h(·, λ)σ_λ has κ̂_λ(n) = ∫ζ̄^n dκ_λ = 0 for n ≤ −1, which is literally the hypothesis
  of Rudin, *Real and Complex Analysis*, 3rd ed., Thm 17.13 (∫e^{−int}dμ = 0 for n = −1, −2, …); the parenthetical remark
  about reflected measures (lines 177–178) is unnecessary but harmless. |κ_λ| = σ_λ because |h| = 1. Correct.
- *Conclusion.* ν(A) = ∫_{Y₀} σ_λ(A^λ) dτ(λ) = 0. Correct.

  **VALID WITH FIXES** (N2: "Borel" → "τ-measurable" in lines 170–171, or cite Bogachev for a Borel version; the proof is
  otherwise complete).

**Comment after Lemma 3.2** (lines 182–187). "absolutely continuous conditional measures; *equivalently* quasi-invariant
under the rotations": the proof gives σ_λ ≪ m; quasi-invariance needs σ_λ ~ m. This also holds, since κ_λ = φ_λ dm with
φ_λ ∈ H¹, φ_λ ≢ 0, hence φ_λ ≠ 0 m-a.e., but "equivalently" is loose: for a general measure, σ_λ ≪ m is weaker than
quasi-invariance. Attribution: the statement of Lemma 3.2 is a special case of de Leeuw–Glicksberg, *Quasi-invariance and
analyticity of measures on compact groups*, Acta Math. 109 (1963) 179–205, Theorem 3.1. There, G = 𝕋 × 𝕋_λ,
ψ(j, n) = j and the one-parameter subgroup is t ↦ (e^{it}, 1). Their "analytic" means vanishing coefficients where
ψ < 0, and their conclusion that analytic measures annihilate Borel sets meeting every orbit coset in a null set is the
statement of the lemma. It is also contained in F. Forelli, *Analytic and quasi-invariant measures*, Acta Math. 118
(1967) 33–59 (the year 1967 is correct; "to be checked" in the references can be removed). Fix N3 of §9 (wording and
citation only).

**Proposition 3.3** (lines 189–212). Checked step by step.
- (a) Wiener's formula for atoms via the normalized Dirichlet kernel; dominated convergence (|D_N|/(2N+1) ≤ 1, pointwise
  limit 1_{s=0}); each Cesàro term is Borel in ζ and continuous in λ, so b is Borel on 𝕋 × 𝕋_λ. Correct.
- (b) For finite Φ, Σ_{λ∈Φ}|b(ζ, λ)| ≤ ‖ρ_ζ‖ ≤ 1 pointwise, so Σ_{λ∈Φ}∫|b(·, λ)|dm ≤ 1 and fewer than q points have
  ∫|b| > 1/q. Λ₀ = {λ : ∫|b(·, λ)| dm > 0} is countable. (No measurability of ζ ↦ ‖ρ_ζ‖ is needed.) Correct.
- (c) Borel measurability of ζ ↦ ∫F dρ_ζ for continuous F (trigonometric polynomials, then uniform limits), the Riesz
  representation, and the functional monotone class extension to bounded Borel F (closure under bounded pointwise limits by
  dominated convergence in each ρ_ζ, then in m and in R). R̂(j, n) = ∫ζ̄^j ρ̂_ζ(n) dm is the j-th coefficient of
  ζ ↦ ρ̂_ζ(n), zero for j ≤ −1. Correct.
- (d) G = {λ ∉ Λ₀, b ≠ 0} is Borel; **every** horizontal section is null (∅ for λ ∈ Λ₀, null by the definition of Λ₀
  otherwise), which is exactly the quantifier needed by Lemma 3.2. Then 0 = ∫1_G b̄/|b| dR = ∫Σ_{λ∉Λ₀}|b(ζ, λ)| dm. Correct.
- *Adversarial test.* Families of discrete measures with moving atoms and Fourier coefficients analytic in the parameter
  exist for one sign of n: the Clark measures of θ(z) = z^N, μ_α = N^{-1}Σ_{ζ^N = α} δ_ζ, have μ̂_α(−N) = α (analytic in α)
  but μ̂_α(N) = ᾱ (coefficient 1 at index −1). So they violate the hypothesis for n = N, as they must. The same happens
  for the Blaschke example of §2(D). The proposition really needs "for every n ∈ ℤ", and Theorem 1 supplies it (Step 2,
  both signs of n).

  **VALID.**

**Sanity check after Proposition 3.3** (lines 214–220). ρ̂_ζ(1) = ζ̄ for δ_{arg ζ}; in the converse, b(·, λ) = w*1_{θ=λ} is
the bounded a.e. limit of Cesàro means of functions with vanishing negative coefficients, hence an H^∞ boundary function; it
vanishes on {θ ≠ λ}, so either m{θ ≠ λ} = 0 or b(·, λ) = 0 a.e., i.e. m{θ = λ} = 0 (w* ≠ 0 a.e.); with θ ∈ Λ₀ a.e. this
forces θ to be a.e. constant. **VALID.**

---

## 4. Theorem 1 (spectral rigidity), constructor §4

Statement (lines 226–228): ‖g_k‖_∞ ≤ 1, (g_k*(ζ))_{k∈ℤ} AP for a.e. ζ ⇒ Λ₀ := {λ : m{a(·, λ) ≠ 0} > 0} countable and
spec(a^ζ) ⊂ Λ₀ for a.e. ζ.

- *Step 0.* "AP for a.e. ζ" means the bad set lies in a null set, which lies in a Borel null set. Countably many radial
  limits exist a.e. So a Borel E of full measure exists, and |g_k*| ≤ 1 on E. Correct.
- *Step 1 (joint measurability in (ζ, λ)).* F_K is a finite sum of products of a Borel function of ζ and a continuous
  function of λ, hence Borel on 𝕋 × 𝕋_λ, and it converges at **every** (ζ, λ) (to a(ζ, λ) on E × 𝕋_λ by Lemma 2.1(ii), to 0
  off E). So a is Borel, and so is b = a². This is the measurability that Proposition 3.3 needs, and it holds without any
  completion issue. Correct.
- *Step 2 (analyticity).* On E all g_k* are radial limits, so G_{K,n}* = (2K+1)^{-1}Σ_{|k|≤K} g_{k+n}* g_{−k}* there, which
  converges to c_n(ζ) = M_k(a^ζ_{k+n}a^ζ_{−k}) by Corollary 2.2; ‖G_{K,n}‖_∞ ≤ 1; Lemma 3.1 gives vanishing negative
  coefficients of c_n, for **every** n ∈ ℤ (G_{K,n} is analytic for every n, positive or negative). Each c_n is Borel (a
  pointwise limit on E of Borel functions, 0 off E). Correct.
- *Step 3 (the measure).* ρ_ζ = Σ_λ a(ζ, λ)²δ_λ: purely atomic, ‖ρ_ζ‖ = Σ|a|² ≤ 1 (Lemma 2.1(ii)), ρ̂_ζ(n) = c_{−n}(ζ)
  (Borel, vanishing negative coefficients), defined for **every** ζ (ρ_ζ = 0 off E, consistent with c_n = 0 off E).
  *Passage from a² to the support of a:* distinct λ are distinct atoms, so ρ_ζ({λ}) = a(ζ, λ)², and a² ≠ 0 ⟺ a ≠ 0.
  There is no cancellation issue: the squares are never summed at the same point. So Λ₀ of Proposition 3.3 is the Λ₀ of the
  theorem, and the conclusion transfers verbatim.

*Is the "analyticity claim" right?* The claim is that ζ ↦ ρ̂_ζ(n) has vanishing negative coefficients for every n, not that
ζ ↦ a(ζ, λ) "moves analytically". As a hostile check: for each fixed λ, ζ ↦ a(ζ, λ) is itself an H^∞ boundary function
(Lemma 3.1 applied to (2K+1)^{-1}Σ f_k e^{−ikλ}). But that alone cannot give a countable Λ₀, since a moving atom has
a(·, λ) = 0 a.e. for each fixed λ. The measure Σ_λ a(ζ, λ)δ_λ need not be finite (Σ|a_λ| may diverge), and the spectral
measure Σ|a|²δ_λ is not analytic. The squares are therefore the right object, and "Why the squares" (lines 252–255) is
accurate.

**Theorem 1: VALID.**

---

## 5. Theorem A (natural version) and Remark 5.1, constructor §5

- *Definitions* (lines 268–271). X-valued AP in Bochner's sense (relatively compact translates in ℓ^∞(ℤ; X)); bounded
  linear maps preserve it. Fine as a definition. The sentence "for X = ℂ it agrees with the definition of §1, see e.g.
  [Bes, Ch. I]" cites a source that treats functions on ℝ, not sequences. The direction Bohr ⇒ Bochner is proved inside
  Lemma 2.4(iii). The direction Bochner ⇒ Bohr (uniform limit of trigonometric polynomials) is used in exactly one place:
  to read the conclusion of (c), obtained as the image of an L¹-valued Bochner-AP sequence under a bounded functional, as
  Bohr AP in the sense of §1. The equivalence on ℤ is classical (Bochner's theorem holds on any abelian group), but no
  correct reference is given.
- *Fix N4 (fully specified; it makes (c) self-contained and removes the citation).* For z ∈ 𝔻 put
  G_z(x) := ∫ A^ζ(x) P_z(ζ) dm(ζ), x ∈ K. G_z is continuous on K by dominated convergence (|A^ζ| ≤ 1, A^ζ continuous for
  ζ ∈ E′), and G_z(ι(k)) = ∫ f_k* P_z dm = f_k(z) (Poisson representation, A^ζ(ι(k)) = f_k*(ζ) on E′). Hence
  (f_k(z))_k = G_z ∘ ι is Bohr AP by Lemma 2.4(ii). This is Remark 5.1 with P_z dm in place of dm. Alternatively, keep the
  proof and cite a source for Bochner's criterion on ℤ or on discrete abelian groups.
- *Proof, line by line* (lines 273–292). E′ ⊂ E Borel, full measure, with a(ζ, λ) = 0 for λ ∉ Λ₀ (from Theorem 1); Γ =
  ⟨Λ₀⟩ countable; Lemma 2.4(iii) applies since Λ₀ ⊂ Γ. Measurability of ζ ↦ A^ζ(x) through one sequence ι(k_j) → x
  (Borel on E′, 0 off E′). Continuity of 𝒜: K → L^p by dominated convergence (sequential continuity suffices: K
  metrizable). Uniform continuity of a continuous map on a compact group (standard). 𝒜(ι(k)) = f_k* in L^p.
  (a): ‖Y(y) − Y(y′)‖ = sup_k ‖𝒜(ι(k) + y) − 𝒜(ι(k) + y′)‖_p < ε for y − y′ ∈ U, so Y is continuous; the n-th translate
  of (f_k*)_k is Y(ι(n)) because ι is a homomorphism; Y(K) compact. (b): ‖P[φ]‖_{C(|z|≤r)} ≤ ((1+r)/(1−r))‖φ‖_1 and
  P[f_k*] = f_k. (c): the coefficient computation uses F_K from Theorem 1 with m(E) = 1 and |F_K| ≤ 1, and a(·, λ) = 0
  a.e. for λ ∉ Λ₀ by the definition of Λ₀. "In particular" for A(𝔻): f_k* = f_k|_𝕋 everywhere. All correct.

**Theorem A: VALID WITH FIXES** (N4: the single citation [Bes, Ch. I] for sequences, replaced by the four-line argument above;
no mathematical gap).

**Remark 5.1** (lines 294–299). G(x) = ∫A^ζ(x)dm continuous, G(ι(k)) = f_k(0), Lemma 2.4(ii). The "equivalently" sentence:
ζ ↦ a^ζ takes values in the closed subspace {a ∈ AP(ℤ) : a_λ = 0 for λ ∉ Γ}, isometric to C(K) (Lemma 2.4(iii)), hence
separable. The map is Borel for the norm (‖a^ζ − B∘ι‖_∞ = sup over a countable dense subset of K of |A^ζ − B|), and its
Bochner integral has coordinates ∫f_k* dm = f_k(0). Writing AP_{Λ₀}(ℤ) (spectrum in Λ₀) instead of AP_Γ(ℤ) needs the
Bochner–Fejér approximation theorem to know that a^ζ lies in the closed span of {e_λ : λ ∈ Λ₀}; with Γ in place of Λ₀ the
remark is self-contained. Cosmetic. **VALID.**

---

## 6. Theorem A′, Remark 6.1, Theorem B, constructor §6

**Theorem A′** (lines 304–327).
- *Step 1.* M is Borel and finite a.e.; log⁺M ∈ L¹ makes the outer function w well defined, |w| = exp(−P[log⁺M]) ≤ 1,
  |w*| = min(1, 1/M) a.e. Then (wf_k)* = w*f_k* a.e. and |g_k*| ≤ 1 a.e., so ‖g_k‖_∞ ≤ 1. The sequence w*(ζ)a^ζ is AP, and
  spec(c·a) = spec(a) for c ≠ 0, with w* ≠ 0 a.e. Correct.
- *Step 2.* ψ_j* = A^ζ(ι(k_j)) − A^ζ(ι(k′_j)) → 0 on E′; |ψ_j*| ≤ 2M; log⁺(2M) ≤ log 2 + log⁺M; Jensen for ψ_j ≢ 0 (the
  indices with ψ_j ≡ 0 are excluded automatically by |ψ_j(0)| ≥ δ); Fatou gives ∫log⁻|ψ_j*| → ∞. Correct.
- *Step 3.* The claim gives differences → 0, not the existence of lim_j f_{k_j}(0). The missing sentence is the Cauchy
  argument: if (f_{k_j}(0))_j were not Cauchy, there would be j_s, j′_s → ∞ with |f_{k_{j_s}}(0) − f_{k_{j′_s}}(0)| ≥ ε,
  and applying the claim to the two subsequences (both converge to x under ι) gives a contradiction. Fix N5 of §9, one
  sentence. Continuity of B by the same diagonal argument as in Lemma 2.4. Correct.
- *Step 4.* φ(u) = (u + z)/(1 + z̄u) is an automorphism with φ(0) = z, smooth on 𝔻̄, mapping radii to curves that meet 𝕋
  non-tangentially, so (f_k∘φ)* = f_k*∘φ a.e. The push-forward of m by φ|_𝕋 is P_z dm, so φ|_𝕋 preserves null sets, the
  hypothesis "AP a.e." transfers, the new majorant is M∘φ a.e., and ∫log⁺(M∘φ) dm = ∫log⁺M · P_z dm. Correct.

**Theorem A′: VALID** (N5 cosmetic).

**Remark 6.1** (N⁺). w f_k ∈ N⁺ with bounded boundary values is in H^∞ by Smirnov's theorem; N⁺ is an algebra, so
ψ_j ∈ N⁺; Jensen holds in N⁺ (inner–outer factorization). Correctly tagged "[proved modulo these two classical facts]";
both facts are standard (e.g. Garnett, Ch. II, or Duren, *Theory of H^p spaces*, Ch. 2). **VALID.**

**Theorem B** (lines 332–356).
- (6.1) is achievable: μΦ(2βl/μ) = 2βl·Φ(t)/t with t = 2βl/μ → ∞.
- Arcs: 2^{−l} + μ_l ≤ 2^{−l} + 4^{−l} < 2^{−l+1}, so J_l lies strictly before J_{l−1}; m(J_l) = μ_l (normalized measure).
- h_l = −l + c_lψ_l with c_l = l(1 + s)/∫ψ_l ≤ 2βl/μ_l (∫ψ_l ≥ μ_l/2); ∫h_l dm = −l + l(1 + s) = ls; h_l ≤ 2βl/μ_l;
  h_l = −l off J_l.
- φ_l = e^{F_l}, F_l = ĥ_l(0) + 2Σ_{n≥1}ĥ_l(n)z^n ∈ A(𝔻) (absolutely summable coefficients); Re F_l = h_l on 𝕋 since
  ĥ_l(−n) = \overline{ĥ_l(n)}; φ_l(0) = e^{ls}. Numerically confirmed for Φ = √t, l ≤ 3 (§2(C)).
- *Boundary.* S_M (f_k(ζ) if 2^M ∤ k, 0 if 2^M | k) is 2^M-periodic because ν(k) < M is determined by k mod 2^M;
  sup_k |f_k(ζ) − S_M(k)| = sup_{l≥M+1}|φ_l(ζ)| = e^{−M−1} once M ≥ l₀ (ζ ∉ J_l for l > l₀; f_0 = 0 = S_M(0)).
  Limit-periodic at every ζ. Correct.
- *Majorant.* log⁺ sup_k|f_k| ≤ Σ_l (2βl/μ_l)1_{J_l} (off ∪J_l the sup is e^{−1} < 1); monotonicity of Φ and (6.1) give
  ∫Φ(log⁺ sup_k |f_k|) dm ≤ Φ(0) + 1. Correct.
- *Centre.* s = 0: (1 − δ_{k0}) is not Bohr AP (it differs from the constant 1 by δ_{k0}, which has all Bohr coefficients 0
  and is nonzero; Lemma 2.3). s = log 2: f_k(0) = 2^{ν(k)+1}, and the density 2^{−v−1} of {ν(k) = v} gives
  K^{-1}Σ_{1≤k≤K} 2^{ν(k)+1} ≳ log₂K. So ‖b‖_B = ∞ for every two-sided b agreeing with it on k ≥ 1, and also
  ‖·‖_{B,+} = ∞ (intrinsic one-sided sense). Not B-AP in either sense, since ‖a − P‖_B < 1 would force ‖a‖_B < ∞.
  Correct.
- *Consistency paragraph.* ∫_{J_l} h_l = ls + l(1 − μ_l); confirmed numerically (§2(C)).

**Theorem B: VALID.** (It is a re-tuning of the project's own construction (Theorem thm:ap / Proposition prop:apmean), which
passed hostile audit and blind reconstruction as O5; the new content is only the choice (6.1) of the arc lengths.)

---

## 7. Weyl and Besicovitch versions, constructor §7

**Seminorms** (lines 364–370). Same as the paper's (`main.tex` lines 543–544: first powers, symmetric means, windows); the
intrinsic one-sided versions and the quadratic versions are as stated; ‖·‖_B ≤ ‖·‖_W because a symmetric or initial mean is
one window mean. **VALID.**

**Lemma 7.1** (lines 372–390). (a) "Only if": r is the nearest-point retraction onto D̄(0, C) (1-Lipschitz); a = r∘a, so
|a − r∘P| ≤ |a − P| and ≤ 2C; ‖a − r∘P‖²_{B²} ≤ 2C‖a − P‖_B; Fejér on 𝕋^J gives Q with ‖Q‖_∞ ≤ C + η and
‖r∘P − Q‖_∞ ≤ η. (b) For L ≥ L₀ every window mean of a is within ε of that of P, which converge uniformly to p_0. Hence
oscillation ≤ 4ε, uniform Cauchy in L uniformly in j, and a j-independent limit. (c) |xy − PQ| ≤ sup|x||y − Q| +
‖Q‖_∞|x − P| with ‖Q‖_∞ ≤ C_y + ε from (a). (d) ‖·‖_2 = ‖·‖_{B²} ≤ ‖·‖_{W²}. All correct, for ℤ and ℕ₀. **VALID.**

**Theorem C** (lines 392–421). Checked in full; the proof is a clean Hilbert-space argument.
- Λ₀ countable: Σ_{λ∈Φ}∫|a(·, λ)|²dP ≤ 1 for finite Φ. (The text says "exactly as in Proposition 3.3(b)", where |b| plays
  the role of |a|²; fine.)
- Step 2: S and the Λ₀-sum are 𝓕⊗𝓕-measurable on Ω′ × Ω′ (limits of finite sums of products; countable absolutely
  convergent sums by Cauchy–Schwarz with Σ|a|² ≤ 1). For fixed ω ∈ Ω′ the set {ω′ : D(ω, ω′) ≠ 0} lies in a countable
  union, over the countable set spec(a^ω) ∖ Λ₀, of P-null sets {a(·, λ) ≠ 0} with λ ∉ Λ₀. Tonelli then gives D = 0
  P⊗P-a.e. Correct; this is the step that replaces Theorem 1 and does not need analyticity.
- Step 3: Fubini for each fixed window (bounded integrands); x^ω\overline{x^{ω′}} is bounded W-AP with mean
  S_n = Σ_{λ∉F_n} a(ω, λ)\overline{a(ω′, λ)} (Lemma 2.1(iii) with the coefficients a(ω, λ)1[λ ∉ F_n] of x^ω); δ_L → 0
  pointwise (Lemma 7.1(b)), measurable as a countable sup, bounded by 2(1 + n)²; on N × Ω and Ω × N everything is 0 by the
  conventions x^ω = 0, a(ω, ·) = 0. sup_j ∫∫W_{j,L} ≤ ∫∫|S_n| + ∫∫δ_L. A.e. S_n = D + Σ_{Λ₀∖F_n} = Σ_{Λ₀∖F_n} a\bar a, so
  |S_n| ≤ r_n(ω)r_n(ω′) and ‖b − P_n‖²_{W²} ≤ (∫r_n dP)² → 0 (dominated convergence, r_n ≤ 1, r_n → 0 pointwise).
  Besicovitch: same with 𝔐_K. Coefficients: Fubini for 𝔐_K and dominated convergence. Correct.

**Theorem C: VALID.**

**Remark after Theorem C** (lines 423–426). Ω = 𝕋, a^ζ = (ζ^k): b = δ_{·0}, not Bohr AP, ‖δ_{·0}‖_W = 0. **VALID.**

**Lemma 7.2** (lines 427–453).
- (i) Fewer windows on ℕ₀; K^{-1}Σ_{0≤k<K} ≤ ((2K+1)/K)·(2K+1)^{-1}Σ_{|k|≤K}. Correct (and needs no boundedness of ã).
- (ii, Weyl). The common 2^{−i}-almost periods of P_1, …, P_i form a relatively dense set (proof of Lemma 2.3), so T_i can
  be chosen; x_k ≤ y_{k+T_i} + 2^{−i} on block i; the window decomposition (at most three short pieces, each ≤ CL₀, plus
  the fixed initial part ≤ CT_{i₀}) gives ‖ã − P_r‖_W ≤ 2^{1−r} + ε. Checked. Correct.
- (ii, Besicovitch). M(|P_i − P_r|) ≤ ‖P_i − a‖_{B,+} + ‖a − P_r‖_{B,+} (the mean of a Bohr AP sequence is also its
  initial one-sided mean); the choice T_{i−1} ≥ 2^{i}C_iL_i makes a short partial block contribute at most 2^{−i_K}K;
  the final bound (3·2^{−r} + 2^{−r})/2 = 2^{1−r} is right. *Remark:* here ã_k = P_i(k) on block i, and sup_i ‖P_i‖_∞ need
  not be finite, so the extension may be **unbounded**. This is harmless for the statement (the paper's one-sided
  definition does not require a bounded extension, and Corollary C uses (ii) only for its conclusion). If a bounded
  extension is wanted, choose P_i by Lemma 7.1(a) (on ℕ₀) with ‖P_i‖_∞ ≤ sup|a| + 1 and ‖a − P_i‖_{B²,+} < 2^{−i}; then
  |ã| ≤ sup|a| + 1. Fix N6 of §9 (optional, one sentence).

  **VALID** (N6 optional).

**Corollary C** (lines 455–463). Only the Poisson representation f_k(0) = ∫f_k* dm of bounded harmonic functions and the
uniform bound are used. Measurability: f_k* Borel. One-sided case: hypothesis converted by 7.2(i), conclusion by 7.2(ii).
The constructor's claim that **analyticity is not needed** is correct: Theorem C is a statement about averages of bounded
measurable families, and the harmonic example (z^k, z̄^{|k|}) has centre δ_{k0}, which is Weyl and Besicovitch AP
(‖δ_{·0}‖_W = 0), consistent with this. The same proof gives the conclusion at every z ∈ 𝔻 (use P_z dm as the probability
measure). **VALID.**

The paragraph after Corollary C (lines 465–468) is accurate: the bounded W/B versions with k ≥ 0, which the paper's Scope
and novelty (`main.tex` lines 686–687) lists as open, follow from Corollary C. Since Theorem C is elementary, this part of the
paper's openness statement was an oversight, independently of Theorem A.

---

## 8. Remarks of constructor §8 and the claims ledger §9

- **8.1** (two-sidedness): correct. One detail: for a = (ζ^k)_{k∈ℤ}, M_k(a_{k+n}a_k) = ζ^n M_k(ζ^{2k}) = ζ^n·1[ζ² = 1],
  so it vanishes for every ζ ≠ ±1 (a.e.), not "identically". Cosmetic (N7). Numerics §2(A) confirm the general formula
  Σ_λ a_λa_{−λ}e^{inλ}.
- **8.2** (analyticity): c_n(ζ) = ζ^n for the harmonic family; R = uniform measure on the diagonal, R̂(j, n) = δ_{j+n,0}.
  Correct.
- **8.3** (the bound): correct summary.
- **8.4** (no H^∞-norm upgrade): every estimate checked (d_l(ζ) ≥ |θ| − 1/l by the triangle inequality on 𝕋;
  cos x ≤ e^{−x²/2} on |x| ≤ π/2; the total-boundedness argument). Numerics §2(B). **VALID.**
- **8.5** (literature pointers): see §10 below for the outcome.
- **8.6** (R1–R3): correctly tagged [conjecture] / [open, not attacked]; the reduction claimed in R1 ("only Step 1 uses
  the majorant") is right: log⁺|ψ_j| ≤ log 2 + log⁺|f_{k_j}| + log⁺|f_{k′_j}|, and Step 4 needs
  ∫log⁺|f_k*|P_z dm ≤ ((1 + |z|)/(1 − |z|))∫log⁺|f_k*| dm. Nothing in R1–R3 is used elsewhere.
- **8.7** and **§9 (ledger)**: the ledger matches the body. Row 15 ("analyticity is used exactly once") is fair: the other
  uses of the H^∞ hypothesis (Poisson representation) hold for bounded harmonic functions.

---

## 9. Fixes (all minor and fully specified; none affects a statement)

| # | Where | Fix |
|---|---|---|
| N1 | Lemma 2.1(iii), line 82, and line 93 | Write \overline{y_λ} and \overline{(Q_N)_λ} instead of ȳ_λ and (Q̄_N)_λ, to avoid confusion with the coefficient (ȳ)_λ = \overline{y_{−λ}} used in Corollary 2.2. In (i) read "every limit point" for "limsup and liminf" of a complex sequence. |
| N2 | Lemma 3.2, lines 170–171 | "λ ↦ ∫F dσ_λ is Borel" → "is τ-measurable" (this is what Ambrosio–Fusco–Pallara Thm 2.28 gives); the rest of the proof is unchanged (g_p is τ-measurable, g_p dτ is a complex measure, ν(A) = ∫σ_λ(A^λ)dτ). Alternatively keep "Borel" and rely on regular conditional probabilities on Polish spaces (Bogachev II, Ch. 10). |
| N3 | Comment after Lemma 3.2, lines 182–187, and references | Replace "equivalently it is quasi-invariant" by "and, since κ_λ = φ_λ dm with 0 ≢ φ_λ ∈ H¹, the σ_λ are even equivalent to m, i.e. R is quasi-invariant under the rotations". Cite de Leeuw–Glicksberg, Acta Math. 109 (1963) 179–205, **Theorem 3.1**: a φ-analytic measure is absolutely continuous in the direction of φ; with ψ(j, n) = j and φ(t) = (e^{it}, 1), "null in the direction of φ" means exactly that every horizontal section is m-null. Forelli: Acta Math. 118 (1967) 33–59 (year confirmed). Remove "(Citation details to be checked …)" and "(year to be checked)". |
| N4 | Theorem A, lines 268–269 and (c) | [Bes, Ch. I] treats ℝ, not ℤ. Either cite a source for Bochner's criterion on ℤ (or on discrete abelian groups), or prove (c) as in Remark 5.1: G_z(x) := ∫A^ζ(x)P_z(ζ)dm(ζ) is continuous on K, G_z(ι(k)) = f_k(z), so (f_k(z))_k = G_z∘ι is Bohr AP by Lemma 2.4(ii). The coefficient formula in (c) is unchanged. |
| N5 | Theorem A′, Step 3, line 321 | Add: "(f_{k_j}(0))_j is Cauchy: otherwise two subsequences of (k_j), both converging to x under ι, would contradict the claim." |
| N6 | Lemma 7.2(ii, Besicovitch), line 445 (optional) | If a bounded extension is wanted, choose P_i by Lemma 7.1(a) on ℕ₀ with ‖P_i‖_∞ ≤ sup|a| + 1 and ‖a − P_i‖_{B²,+} < 2^{−i}; as written, the extension may be unbounded, which the statement allows. |
| N7 | §8.1, line 476 | "vanishes identically for z^k" → "vanishes for every ζ ≠ ±1". |

---

## 10. Novelty

**Searches.** Web searches in this audit (exact strings, run on 2026-12-08):
1. `almost periodic functions depending holomorphically on a parameter Fourier exponents independent of the parameter Bohr
   spectrum analytic family`. Hits: the survey of S. Favorov and A. Rashkovskii, "Almost periodicity in complex analysis"
   (arXiv math/0701817).
   It covers holomorphic AP functions on tube domains, whose exponents do not depend on Im z; that is the classical Bohr
   fact for strips, and it assumes almost periodicity *inside*, which is exactly what N231 does not give. Also arXiv
   2512.05800 (Montel's theorem for analytic AP functions on half-planes; joint AP of families) and a 2024 survey of AP
   functions with parameters (AP uniformly in the parameter). None transfers AP from the boundary to the interior.
2. `average over a parameter of almost periodic sequences not almost periodic example "Bochner integral" non-separable AP
   space strongly measurable`. Only generic Bochner/Pettis material.
3. `de Leeuw Glicksberg "Quasi-invariance and analyticity of measures on compact groups" Acta Math 109 1963`. I read the
   paper's text: Main Theorem, Proposition 2.3, and Theorem 3.1, whose consequence "Borel subsets of G that intersect each
   coset of φ(ℝ) in a set of linear measure zero" are null for analytic measures is Lemma 3.2.
4. `Forelli "Analytic and quasi-invariant measures" Acta Mathematica 118 1967`. Acta Math. 118 (1967) 33–59; contains the
   dLG theorem as the special case of a one-parameter subgroup of a compact abelian group.
5. `sequence of bounded analytic functions in the disc almost periodic on the boundary circle then almost periodic at the
   center f_k(0)`. Brudnyi–Kinzebulatov on holomorphic semi-almost periodic functions (arXiv 0911.0954 and the related
   St. Petersburg Math. J. paper), arXiv 2305.10870 (boundary behaviour of H^∞), Pacific J. Math. 51 (1974) 301
   (pointwise bounded approximation). None addresses the question.
6. `convolution theorem almost periodic functions mean value M_t f(s-t) g(t) Fourier exponents product of coefficients
   a_lambda b_lambda Bohr`. arXiv 0805.0284, Theorem 3.1 (4b), states the discrete form
   lim N^{-1}Σ_n f(n)g(m − n) = Σ_k a_k b_k e^{2πiλ_k m} and refers to Bohr's "folded functions". This is (2.1) with g = f
   after k ↦ −k. (That paper's arXiv comment says its general limit interchange is not justified. For Bohr AP sequences
   the statement is classical, and Corollary 2.2 proves it completely anyway, so this does not matter here.)

arXiv API (exact queries, run on 2026-12-08): `abs:"almost periodic" AND abs:"F. and M. Riesz"` → 0 results;
`abs:"almost periodic" AND abs:"bounded analytic" AND abs:"sequence"` → 0 results; `id_list=math/9501211` → Asmar and
Montgomery-Smith, *Analytic measures and Bochner measurability*, Bull. Sci. Math. 122 (1998) 39–66, a new proof of
Forelli's theorem (related to Lemma 3.2 only).
Earlier in this audit, before the notes were condensed, I also ran three arXiv API queries (0 hits, 10 unrelated hits,
0 hits) and web searches on: Nazarov's page and problem 3; Helson–Lowdenslager (F. and M. Riesz for ordered duals,
Acta Math. 99 (1958)); pointwise and weakly almost periodic Banach-valued sequences; integrals of measurable families of
Besicovitch AP functions; analytic families of discrete measures; and online mathematics Q&A. Their exact strings were not kept,
and none found the question or Theorems 1, A, A′, B, C. The constructor's §0 searches agree.

| Result | Novelty verdict | Basis |
|---|---|---|
| (T), Lemma 2.1 (Parseval), Lemma 2.3 (uniqueness) | KNOWN | Classical (Bohr, Besicovitch Ch. I–II; for sequences, e.g. the arithmetic-function literature); proofs are standard. |
| Corollary 2.2 (squares of coefficients) | KNOWN | Bohr's convolution ("Faltung") theorem M_t f(s − t)g(t) = Σ a_λ b_λ e^{iλs} with g = f; it is Parseval applied to f(s − ·) and ḡ. A discrete statement appears in arXiv 0805.0284, Thm 3.1 (see the caveat under search 6). The *use* of the reflected product to make the identity analytic in ζ is new as far as we can tell. |
| Lemma 2.4 | KNOWN | AP sequences with spectrum in a countable group = continuous functions on its dual (Bohr compactification); standard. |
| Lemma 3.1 | KNOWN | Standard H^∞ facts. |
| Lemma 3.2 | KNOWN | de Leeuw–Glicksberg 1963, Theorem 3.1; Forelli 1967; another proof by Asmar–Montgomery-Smith 1998. The self-contained proof via disintegration is a standard argument (it is the dLG §7 idea). |
| Proposition 3.3 | NEW AS FAR AS WE CAN TELL | Not found; a short corollary of dLG Thm 3.1. |
| Theorem 1 | NEW AS FAR AS WE CAN TELL | Not found. Closest classical fact: exponents of holomorphic AP functions on a strip are independent of the height (assumes AP inside). |
| Theorem A | NEW AS FAR AS WE CAN TELL | Answers the open natural version of W001-Q3; no literature on the problem was found (§0 of the audited file, searches 1, 2, 5, arXiv queries). |
| Theorem A′, Remark 6.1 | NEW AS FAR AS WE CAN TELL | Not found. |
| Theorem B | NEW AS FAR AS WE CAN TELL | A re-tuning of the project's O5 construction. |
| Lemma 7.1 | KNOWN | Standard (truncation and Fejér approximation). |
| Theorem C | NEW AS FAR AS WE CAN TELL (probably folklore) | Not found stated; it is a short Hilbert-space argument. |
| Lemma 7.2 | NEW AS FAR AS WE CAN TELL (probably folklore) | Not found stated. |
| Corollary C | NEW AS FAR AS WE CAN TELL | Elementary consequence of Theorem C; it contradicts the paper's claim that these versions are open. |
| Remark 8.4 | NEW AS FAR AS WE CAN TELL | Elementary. |

---

## 11. Overall verdict and recommendation

**Overall: VALID WITH FIXES.** I found no mathematical gap. The two points touching proofs (N2, the measurability class in the
disintegration; N4, the citation for scalar Bohr almost periodicity in Theorem A(c)) are fixed in one or two sentences each
(§9), and both have a fully self-contained replacement. Every limit interchange in the file was checked: dominated
convergence in Lemma 3.1, Proposition 3.3(a, c), Theorem A and Theorem C; Fubini/Tonelli in Proposition 3.3(c) and Theorem
C; Fatou in Theorem A′. So were the measurability claims (joint Borel measurability of a(ζ, λ) in Theorem 1, Step 1;
P⊗P-measurability in Theorem C), the quantifiers ("every λ" in Lemma 3.2 and Proposition 3.3(d); "every n ∈ ℤ" in
Theorem 1, Step 2), and the cited theorems: the F. and M. Riesz convention (Rudin, *Real and Complex Analysis*, Thm 17.13);
dLG Thm 3.1; disintegration; Pontryagin duality; Kronecker-type relative density in Lemma 2.3. Numerics agree (§2).

**Does Theorem A answer N231's natural version?** Yes. The natural version recorded as open by the project (k ∈ ℤ,
f_k ∈ A(𝔻), sup_k ‖f_k‖_∞ < ∞, (f_k(ζ))_k Bohr AP for every ζ ∈ 𝕋) is implied by Theorem A, which proves more: a.e. ζ,
H^∞, every z ∈ 𝔻, AP of k ↦ f_k* in L^p and locally uniform AP in 𝔻. Together with O5 (the literal question is false
without a uniform bound) and the one-sided counterexample z^k, every reading of the question is decided. Theorem A′ and
Theorem B give the sharp size condition (∫ log⁺ sup_k |f_k*| dm < ∞, sharp on the Orlicz scale). Corollary C decides the
bounded Weyl and Besicovitch versions for k ∈ ℤ and k ≥ 0, positively and without analyticity. Only the refinements R1–R3
of §8.6 remain open.

**Consequences for the records (proposals; per `targets/ROLES.md` nothing is to be marked verified before the blind
reconstruction has passed):**
1. `problems.yaml`, N231. After a passing blind reconstruction, `our_status` should become something like: "verified (passed
   hostile audit and blind reconstruction) — the literal question is false (limit-periodic construction, O5); the natural
   bounded version (k ∈ ℤ, sup_k ‖f_k‖_∞ < ∞, Bohr) is TRUE (spectral rigidity of analytic families via a fibrewise F. and
   M. Riesz theorem); sharp size condition ∫ log⁺ sup_k |f_k*| dm < ∞; bounded Weyl/Besicovitch versions true without
   analyticity". With this, `progress: partial → full` and `result: partial → solved` (precedent: 25 entries with
   literature_status STILL OPEN, progress full, result solved, e.g. N024). `literature_status` stays **STILL OPEN**, since
   the solution is unpublished and none was found in the literature; `solution_citation` stays empty. Until the blind
   reconstruction passes, the entry should keep its current status, perhaps with a note "natural version: positive answer
   by constructor B, passed hostile audit 2026-12-08, blind reconstruction pending".
2. `paper/mini-observations/main.tex` must be corrected whatever happens to Theorem A. Abstract item (4), lines 59–60
   ("the version with k ∈ ℤ and uniformly bounded f_k remains open"), and Scope and novelty, lines 684–687, are wrong
   once Theorem A is verified. The clause "and so do the uniformly bounded versions with k ≥ 0 for the notions of Weyl and
   Besicovitch" is wrong already: Corollary C is elementary and does not depend on Theorem A. The second comment of Scope
   and novelty (lines 691–694, averages of AP sequences need not be AP) is right for Bohr but should say that for Weyl and
   Besicovitch the averages *are* AP (Theorem C).
3. `catalog/openness/W001_unsolved_page.md`, W001-Q3: literature status unchanged (STILL OPEN). A project note should record
   that the "key difficulty" (boundary spectra varying with ζ) is resolved by Theorem 1, so the Bochner-integral reduction
   recorded there now goes through.
4. `targets/mini-observations/AUDIT.md`, item O5: its conclusion "natural bounded version open" needs the same update after
   the blind reconstruction.

**Recommendation.** Accept Theorems 1, A, A′, B, C and Corollary C with fixes N1–N7, and send the file to the blind
reconstruction. The constructor's §8.7 proposal is correct in substance. One more refinement could be listed in §8.6:
almost periodicity of k ↦ f_k in the weak topology of A(𝔻), or against singular measures on 𝕋. Theorem A(a) gives it
against absolutely continuous measures, and Remark 8.4 shows that norm almost periodicity fails.

---
