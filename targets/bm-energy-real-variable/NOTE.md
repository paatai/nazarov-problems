# N151 / P038-Q2 — real-variable proof of the Beurling–Malliavin energy theorem

**Update, 22 December 2026: solved, see `../beurling-malliavin-real-variable/AUDIT.md`; the missing lemma (QN) is a by-product. The text below shows the state of 8 December 2026.**

Status of the problem on 8 December: **STILL OPEN** (re-checked 2026-12-08, see §6). This note is written by the constructor run of
2026-12-08; the claim ledger of the attack is at the end of `constructor_A.md`.

## 1. Statement (P038 = Mashreghi–Nazarov–Havin, St. Petersburg Math. J. 17 (2006) 699–744, §3.4, p. 730)

Notation of [MNH, §3.4]: ω ∈ L^∞(ℝ), 0 ≤ ω ≤ 1, Ω = |log ω|, k(x) = Ω(x)/x,
dP(x) = dx/(π(1+x²)), L(Ω) = ∫ Ω dP,
E(k) = ∬_{ℝ×ℝ} ((k(x) − k(y))/(x − y))² dx dy,
L^p_ω = { f measurable : f/ω ∈ L^p(dx) }.

**Theorem (Beurling–Malliavin 1962, as quoted in [MNH, §3.4, p. 730]).** If L(Ω) < ∞ and E(k) < ∞, then for every
p ∈ [1, ∞) the space L^p_ω contains a nonzero function with spectrum of arbitrarily small width. For p = ∞: for every
ε > 0 the regularized majorant ω_ε(x) = |Ext ω|(x + iε) = exp(−(P_ε * Ω)(x)), P_ε(x) = ε/(π(x² + ε²)), is fully
admissible (for every σ > 0 it dominates a nonzero L² function with spectrum in [0, σ]); ω itself is fully admissible if
Ω ∈ Lip₁(ℝ) (Theorem BM1).

**Problem (P038-Q2, recorded in `OPEN_STATUS.md`).** Prove this theorem by the real-variable (Hilbert transform) method
of [MNH]: no potential theory, Dirichlet-integral (energy) methods, or complex analysis.

Hilbert transform with improved kernel (as in [MNH] and [Va]): hf(x) = (1/π) ∫ f(t) (1/(x−t) + t/(1+t²)) dt for f ∈ L¹(P).

## 2. The real-variable method of the seventh proof (Lipschitz Ω)

Two independent steps.

**(S1) Admissibility test — Theorem 1 [MNH, §1.14].** If 0 < ω ≤ 1, L(Ω) < ∞, h(Ω) ∈ Lip(ℝ) and
‖(hΩ)′‖_∞ < πσ, then ω is σ-admissible. Proof (§§1.9–1.13): put φ(x) = πσx + hΩ(x), s = φ − π⌊φ/π⌋ − π/2 (a bounded
saw-tooth), M = h(s), m = e^{−M}; then m²ω²e^{2πiσx} is outer, and M is bounded below up to O(log(|x|+2)) because
J₁(x) = (1/π) ∫_{|t−x|≤1} (s(t) − s(x))/(x − t) dt is bounded below whenever s = (Lipschitz) − (nondecreasing); this holds
when φ is Lipschitz and nondecreasing. [MNH, §1.11] remarks that only (hΩ)′ ≥ −πσ is tied to σ, while (hΩ)′ ≤ C with
any C suffices for the upper side. The polynomial loss is absorbed by replacing ω with ω/(x² + k²)^A (§1.13).
**Step (S1) puts its hypothesis on the majorant's Hilbert transform only; it uses no regularity of Ω.**

**(S2) Nazarov's majorant — Theorem 2 [MNH, §2.1].** If Ω ≥ 0, Ω ∈ L¹(P) ∩ Lip₁(ℝ), ε > 0, there is Ω₁ with
(a) Ω₁ ≥ Ω, (b) Ω₁ ∈ L¹(P), (c) Ω₁ ∈ Lip₁(ε, ℝ), (d) hΩ₁ ∈ Lip₁(ε, ℝ). Only (a), (b), (d) are needed for (S1).
Structure of the proof:
1. Reduction §2.3–2.3.1: WLOG Ω ≡ 0 on [−R, R], ∫ Ω/t² < σ, Ω(x) < δ|x|/2.
2. Splitting §2.4: hΩ₁ = (near part) + (far part); the far part is controlled by ∫ Ω₁/(t − x)², i.e. by the
   smallness of ∫ Ω₁ dP off a compact set; the near part requires local majorants.
3. Local majorization problem §2.4.3 / main lemma §2.6: given f ≥ 0 on a bounded interval I with ‖f‖_∞ ≤ δ|I|, find
   F ∈ C^∞, F ≡ 0 off (3/2)I, F ≥ f on I, ‖F′‖_∞, ‖(h₀F)′‖_∞ ≤ Aδ, ∫ F ≤ C ∫_I f.
4. Construction §§2.6–2.7: dyadic cells a ⊂ I that are *essential* (‖f‖_{L^∞(a)} ≥ δ|a|/2); maximal essential cells;
   "tails" added to each maximal cell (§2.6.5) to get a *regularized system* τ of cells in which neighbouring cells have
   comparable lengths (Lemma 3 of [Va] = [MNH, §2.6.6]); F = Σ_{a∈τ} δ|a| φ((x − c_a)/|a|) with a fixed smooth cap φ.

## 3. Vasilyev's extension to V_β ([Va] = I. Vasilyev, Anal. PDE 17 (2024) 3355–3369; arXiv:2203.16674)

Blocks J₀ = [−2, 2), J_j = [2^j, 2^{j+1}), J_{−j} = [−2^{j+1}, −2^j) (j ≥ 1). For β ∈ (0, 1), Ω ∈ V_β if Ω is β-Hölder on
J_j with constant κ_j and Σ_j 2^{−|j|} κ_j^{1/(1−β)} < ∞; V₁ = Lip(ℝ).
* **Theorem 1 [Va].** Ω = log(1/ω) ∈ L¹(dP) ∩ V_β (some β ∈ (0, 1]) ⟹ ω is fully admissible.
* **Lemma 1 (global) [Va].** Ω ≥ 0, Ω ∈ L¹(dP) ∩ V_β ⟹ ∀ε ∃Ω₁ ≥ Ω, Ω₁ ∈ L¹(dP), HΩ₁ ∈ Lip(ε, ℝ).
* **Lemma 2 (local) [Va].** f ≥ 0 on I, f ∈ Hol_β(κ, I), ‖f‖_{L^∞(I)} ≤ δ|I|, 0 < δ ≤ 1 ≤ κ ⟹ ∃F ∈ C^∞, F = 0 off 1.5I,
  F ≥ f on I, ‖(HF)′‖_∞ ≲ δ, ∫F ≲ ∫_I f + κδ^{−β}|I|^{1−β}(∫_I f)^β.
  Proof: the same regularized system τ; the regularity-free estimate is (formula (4) of [Va])
  **∫F ≲ δ Σ_{c∈A_M} |c|² ≲ δ^{−1} Σ_{c∈A_M} ‖f‖²_{L^∞(c)}**, A_M = maximal essential cells.
* **Lemma 4 [Va] (Hadamard–Landau type).** For c ∈ A_M: ‖f‖²_{L^∞(c)} ≲ δ ∫_c f + κ (∫_c f)^β (δ|c|)^{1−β}.
* **Theorem 2 [Va] (sharpness).** For each β ∈ (0, 1) there are ω with log(1/ω) ∈ L¹(dP) and
  2^{−|j|}κ_j^{1/(1−β)} ≍ 1 that are not BM majorants (via Borichev's "contagious smallness" construction).

V_β does not contain general finite-energy Ω (finite energy allows Ω that is essentially unbounded on every interval,
e.g. Σ 2^{−n} (log log (1/|x − q_n|))₊ cut off suitably).

## 4. Exactly where regularity of Ω is used

| Step | [MNH] (Lipschitz, constant k) | [Va] (V_β) |
|---|---|---|
| (U1) admissibility test (S1) | none (hypothesis on hΩ₁) | none (Theorem B) |
| (U2) sublinear growth sup_{J_j} Ω ≤ δ 2^{|j|} for large |j| | §2.3: Ω(x)/x ≤ 5√k (∫_x^∞ Ω/t²)^{1/2} | formula (7)–(8): Hölder on J_n + small ∫Ω dP |
| (U3) height² ≲ area on maximal essential cells | §2.5.4, (2.14): ‖f‖²_∞ ≤ 2k ∫_I f | Lemma 4 |
| (U4) summation over blocks | ∫F_j ≤ C(k, δ) ∫_{I_j} f | formula (9): Hölder's inequality against Σ 2^{−|j|}κ_j^{1/(1−β)} |
| regularized system, caps, ‖(HF)′‖ ≲ δ, far field | regularity-free | regularity-free |

So the whole method reduces to one quantity: the *Nazarov cost* δ Σ_{c∈A_M(Ω,δ)} |c|²/(1 + dist(c, 0))², which
(U3)–(U4) bound by ∫Ω dP plus a regularity term. Finite energy E(Ω/x) < ∞ gives L²-type (H^{1/2}) control of the
oscillation of Ω only, not pointwise control, so (U2)–(U3) fail for Ω itself; for p = ∞ the statement concerns
Ω_ε = P_ε * Ω, which is smooth and satisfies the Harnack inequality Ω_ε(y) ≥ Ω_ε(x)/3 for |x − y| ≤ ε.

## 5. Case split and route (details and results in `constructor_A.md`)

* Necessary condition for any majorant (Lemma N of `constructor_A.md`): if Ω₁ ∈ L¹(P), hΩ₁ is Lipschitz and
  (hΩ₁)′ ≤ C₁, then Ω₁ ≤ P_y * Ω₁ + C₁y for all y > 0; with a two-sided bound, |P_y * Ω₁ − Ω₁| ≤ ‖(hΩ₁)′‖_∞ y
  (real-variable proof via ∂_y P_y * g = −∂_x of the conjugate Poisson integral).
* Route taken, with outcomes:
  (i) make (U2)–(U4) regularity-free, giving the Nazarov cost criterion: done.
  (ii) bound the Nazarov cost of Ω_ε by the energy: **impossible**. Proposition B gives a finite-energy sum of
  logarithmic spikes for which no majorant with (hΩ₁)′ bounded above exists.
  (iii) change the test so that hΩ₁ may jump by multiples of π (Theorem 1′: integer logarithmic pieces = real zeros)
  and identify the missing lemma: done, see §7.
* The split suggested in `OPEN_STATUS.md` (a V_β part plus a part of small energy) fails for the reason in (ii). The
  small-energy part can be a sum of log-spikes with Σ_j h_j² = ∞ (h_j = height/position of the j-th spike), and
  then no majorant usable in Theorem 1 exists, however small its energy.

Forbidden/false routes: using the Dirichlet integral of the harmonic extension or potential theory (this is the
classical proof); claiming admissibility of ω itself under finite energy (the theorem is for ω_ε or L^p_ω).

## 6. Openness re-check (2026-12-08; searches newer than 2026-12-06)

* arXiv API, `all:Beurling AND all:Malliavin`, sorted by submission date: newest entry 2026-11-26 ("Radial
  Beurling–Malliavin multipliers: a characterization and sharp logarithmic criteria"); nothing after 2026-12-06.
* OpenAlex, works citing [MNH] (W1608799198): 40 results, newest 2026-11-26 (same radial preprint); nothing after
  2026-12-06.
* OpenAlex full-text search "Beurling-Malliavin", publication date ≥ 2026-11-01: 9 results; none gives a real-variable
  proof of the energy theorem (titles concern radial multipliers, Dunkl/Fourier uncertainty, number theory).
* Verdict: **STILL OPEN**, as recorded in `OPEN_STATUS.md` (P038-Q2).

## 7. Results of this run (statements, proofs and the claims ledger in `constructor_A.md`)

| Result | Status |
|---|---|
| Lemmas 1–2: Nazarov cost criterion (N_δ(Ω) < ∞ for all δ ⇒ ω fully admissible), no regularity used | [proved] (cites [Va, Lemma 3], [MNH, Theorem 1]) |
| Theorem A: one-sided class V_β^→ (Ω may jump up; decrease to the right bounded by κ_j(y − x)^β with Σ 2^{−\|j\|}κ_j^{1/(1−β)} < ∞) ⇒ ω fully admissible. V_β^→ strictly contains V_β and contains continuous finite-energy Ω outside Lip ∪ ⋃_β V_β (Example E2) | [proved] |
| Proposition B: finite-energy Ω ∈ L¹(P) (log-spikes of height 2^j j^{−1/2} spread over j/4 log-scales) with no Ω₁ ∈ L¹(P), Ω₁ ≥ Ω_ε − C, (hΩ₁)′ ≤ C₁. So "majorant + Theorem 1" (the method of [MNH] and [Va]) cannot prove the energy theorem | [proved] |
| Theorem 1′: quantized test, hΩ₁ − g ∈ πℤ with ‖g′‖_∞ < πσ ⇒ σ-admissible (a special case of the criterion of [MNH, §3.5.4]) | [proved] |
| Theorem D and Example C: log-spike superpositions with a drift bound, plus V_β^→ parts, are fully admissible (ω and every ω_ε) by real-variable means; this covers the weight of Proposition B | [proved] |
| Theorem R: (QN) ⟺ p = ∞ energy theorem | ⇒ [proved]; ⇐ [sketch], cites [MNH, §3.5.4] and [BH] |
| Proposition F: no local quantized lemma with absolute constants (dense fractional log-spikes); the local constant must be ≳ (log(1/(δε)))^{1/3} | [proved] |
| Lemma H: Σ_j 4^{−\|j\|} E_{2J_j}(Ω) ≲ E(Ω/x) + L(Ω)² (Hardy-type comparison) | [proved]; version for Ω_ε [sketch] |
| (QN-loc′): local lemma (caps + integer log pieces) with constant K_ε(δ), δK_ε(δ) → 0; implies (QN) when ess sup_{J_j} Ω_ε = o(2^{\|j\|}) | [conjecture]; implication [sketch] |

**Missing lemma.** The missing lemma is a real-variable proof of (QN): for every η > 0 there are C < ∞,
Ω₁ ∈ L¹(P) with Ω₁ ≥ P_ε * Ω − C, and a Lipschitz g with ‖g′‖_∞ ≤ η, such that hΩ₁ − g ∈ πℤ a.e. (QN) is equivalent
to the p = ∞ theorem, and Proposition B shows that its integer part cannot be dropped. The local estimate to attack is
(QN-loc′), together with an extraction step for tall logarithmic spikes. The problem remains **open**.

## References
* [MNH] J. Mashreghi, F. L. Nazarov, V. P. Havin, Beurling–Malliavin multiplier theorem: the seventh proof, Algebra i
  Analiz 17 (2005), no. 5, 3–68; St. Petersburg Math. J. 17 (2006), 699–744.
* [Va] I. Vasilyev, A generalization of the Beurling–Malliavin majorant theorem, Anal. PDE 17 (2024), 3355–3369;
  arXiv:2203.16674.
* [BH] A. D. Baranov, V. P. Havin, Admissible majorants for model subspaces and arguments of inner functions (cited in
  [MNH, §3.5.4] for the necessity of the congruence (3.4); not consulted).
* [BM1] A. Beurling, P. Malliavin, On Fourier transforms of measures with compact support, Acta Math. 107 (1962).
* [Koo] P. Koosis, The Logarithmic Integral II, Cambridge Univ. Press, 1992.
