# polymer-tails — locked note (N216 = P131-Q3: tails of Φ = −ln Z^∞ in weak disorder)

## 1. Source
T. Hurth, K. Khanin, B. Navarro Lameda, F. Nazarov, *On a factorization formula for the partition function of directed
polymers*, J. Stat. Phys. 190 (2023), no. 10, Paper No. 165; arXiv:2107.12738. Below "HKLN". Text used: arXiv TeX
`data/src/P131/Factorization_discrete_v2.tex` (Section 1 = lines 296–410, Section 2 = lines 436–760); catalogue entry
`catalog/papers/P131.md` (P131-Q3); openness block `catalog/openness/G_prob_comb.md` (P131-Q3, lines 558–574).

Verbatim (Section 1, concluding remark 3, p. 3 of arXiv v1; TeX lines 386–391):
> 3. It is interesting to study the probability distribution for the limiting partition function $Z := Z_{x,s}^{\infty}$
> and for $\Phi=-\ln{Z}$. Although these probability distributions are not universal, we believe that the tail
> distributions have many universal features. We conjecture that in the case when the probability distribution of $\xi$
> has compact support, the left tail of the density for $\Phi$ behaves like $\exp{[-\Phi^{1+d/2}]}$ and the right tail
> decays like $\exp{[-\Phi^{1+d}]}$. A related conjecture concerns the moments $m(l) :=\langle Z^l\rangle$ of $Z$, which we
> conjecture to grow as $\exp{[l^{1+2/d}]}$ in the limit $l\to \infty$. If the disorder $\xi$ is Gaussian, then for any
> $\beta>0$ only a finite number of moments for $Z$ is finite. Thus, one can expect exponential decay of the left tail for
> $\Phi$.

## 2. Model, notation, precise statements

**Model (HKLN Section 2, verified in the TeX, lines 442–530).** d ≥ 3. γ = discrete-time simple symmetric random walk on
ℤ^d (steps ±e_i, probability 1/(2d) each) with law P_{x,s} when γ_s = x; q_t^z := P_{0,0}(γ_t = z). Environment
(ξ(x,t))_{x∈ℤ^d, t∈ℤ} i.i.d. under Q (expectation ⟨·⟩), c(β) := ⟨e^{βξ}⟩ < ∞. Action A_s^t = Σ_{j=s}^{t} ξ(γ_j, j)
(**the starting site j = s is included**). Point-to-point and point-to-line partition functions:
Z_{x,s}^{y,t} = c(β)^{−(t−s+1)} q_{t−s}^{y−x} E_{x,s}^{y,t} e^{βA_s^t},  Z_{x,s}^{t} = Σ_y Z_{x,s}^{y,t}
= c(β)^{−(t−s+1)} E_{x,s} e^{βA_s^t}, so ⟨Z_{x,s}^t⟩ = 1. Constants: α_d := Σ_{t≥1} Σ_z (q_t^z)², λ := c(2β)c(β)^{−2} − 1.

**HKLN Theorem 2.1** (= Sinai 1995, Thm 1): if α_d λ < 1 then Z_{x,s}^t → Z_{x,s}^∞ in L²(Q) as t → ∞ (and Q-a.s.,
since t ↦ Z_{x,s}^t is a positive martingale, HKLN Remark after Thm 2.1); sup_t ⟨(Z_{x,s}^t)²⟩ < ∞.

**Our notation.** w(x,t) := e^{βξ(x,t)}/c(β) (i.i.d., ⟨w⟩ = 1). Z := Z_{0,0}^∞ = lim_t E_{0,0}[∏_{j=0}^t w(γ_j, j)], and
W := lim_t E_{0,0}[∏_{j=1}^t w(γ_j, j)] (the standard normalized point-to-line limit, often written W_∞), so
**Z = w(0,0)·W** and **Φ := −ln Z = −ln w(0,0) − ln W**. Compact support: a := ess inf ξ > −∞, b := ess sup ξ < ∞, a < b
(non-degenerate). Then e^{−D} ≤ w ≤ e^{D'} with D := ln c(β) − βa > 0, D' := βb − ln c(β) > 0, so tails of Φ and of
−ln W differ by bounded shifts of u.
π_d := return probability of the walk to 0. Since Σ_z (q_t^z)² = P(γ_t = γ'_t) = q_{2t}^0 (two independent walks),
α_d = Σ_{t≥1} q_{2t}^0 = π_d/(1−π_d), hence **α_d λ < 1 ⟺ (1+λ)π_d < 1** (the usual L² region, β < β_2).
Weak disorder: W > 0 Q-a.s. (equivalently, by the 0–1 law, Q(W > 0) > 0); the L² region is contained in it.

**Ambiguities and the fixed interpretation.**
1. "β small / weak disorder": we fix the HKLN regime α_d λ < 1 (all HKLN results are stated there). Statements that hold
   for every β (or throughout weak disorder) are marked as such.
2. "left tail of the density for Φ behaves like exp[−Φ^{1+d/2}]": Φ → −∞ means Z large. We read all three statements on
   the logarithmic scale, with unspecified constants depending on (d, β, law of ξ), and for **tail probabilities** rather
   than densities (no regularity of the law of Φ is known; density asymptotics would imply tail asymptotics, not
   conversely):
   - (L) ∃ 0 < c ≤ C, u_0: exp(−C u^{1+d/2}) ≤ Q(Φ < −u) ≤ exp(−c u^{1+d/2}) for u ≥ u_0;
   - (R) ∃ 0 < c ≤ C, u_0: exp(−C u^{1+d}) ≤ Q(Φ > u) ≤ exp(−c u^{1+d}) for u ≥ u_0;
     we write (R−) for the lower bound and (R+) for the upper bound;
   - (M) all moments finite and c l^{1+2/d} ≤ ln⟨Z^l⟩ ≤ C l^{1+2/d} for l ≥ l_0.
   (L) and (M) are Legendre-dual: sup_u (lu − c u^{1+d/2}) ≍ l^{1+2/d}.
3. "Z := Z^∞_{x,s}": by stationarity the law does not depend on (x,s); we take (0,0).

## 3. Known results (exact statements; verified where marked)
- HKLN: ⟨Z⟩ = 1, sup_t ⟨(Z^t)²⟩ < ∞ (Thm 2.1), correlation asymptotics of the field Z^∞ (Thm 2.4). No tail results.
- **Upper tail of W (refutes (L) and (M)).** S. Junk, H. Lacoin, *The tail distribution of the partition function for
  directed polymer in the weak disorder phase*, Comm. Math. Phys. 406 (2025), Paper No. 48; arXiv:2405.04335 (v3 TeX read
  in /tmp). Assumption: i.i.d. environment with ⟨e^{βξ}⟩ < ∞ for all β ≥ 0 (their (2.2); compact support qualifies).
  Theorem 2.1: if weak disorder holds then Q(W > u) ≍ u^{−p*(β)} (and the same for sup_n W_n and for the supremum of the
  point-to-point partition functions), where p*(β) := inf{p : sup_n ⟨W_n^p⟩ = ∞} (their (2.5)). Corollary 2.4(ii):
  p*(β) ≥ 1 + 2/d. Abstract: p*(β) ∈ [1 + 2/d, ∞) (finiteness of p* is asserted there, not re-proved in the text we read;
  an elementary proof is in constructor_A.md, Prop. C). In the L² region p* ≥ 2.
  Consequence (with w(0,0) ∈ [e^{−D}, e^{D'}]): Q(Φ < −u) = Q(Z > e^u) ≍ e^{−p* u} (exponential, not exp(−u^{1+d/2})),
  and ⟨Z^l⟩ = ∞ for l > p*. **So (L) and (M) are false**, for every β in weak disorder and every compactly supported
  non-degenerate ξ. (HKLN's remark about Gaussian ξ — finitely many finite moments — in fact holds for every such ξ.)
- **Lower tail of W.**
  - S. Junk, *New characterization of the weak disorder phase of directed polymers in bounded random environments*,
    Comm. Math. Phys. (2022); arXiv:2105.03107 (TeX read in /tmp), Thm 1.1(ii): if ξ is bounded below and weak disorder
    holds, there is ε > 0 with sup_n ⟨W_n^{−ε}⟩ < ∞.
  - P. Carmona, Y. Hu, PTRF 124 (2002), Thm 1.5 (Gaussian ξ, β small): Q(W_n < e^{−u}) ≤ c e^{−u²/c} uniformly in n
    (statement as quoted in HKNL below; **not verified by us**). Semi-discrete Gaussian analogue: T. Hurth, K. Khanin,
    B. Navarro Lameda, arXiv:2605.23222 (2026), Thm 5 (TeX read): Q(Z_0^{y,t} < e^{−u}) < c e^{−u²/c} for all t, u > 0.
    For Gaussian ξ the exponent 2 is sharp (lower the single weight ξ(0,0)), so (R) is specific to ξ bounded below.
  - For compactly supported ξ in the discrete model, a bound exp(−c u²) follows from Talagrand's convex-distance
    inequality by the Carmona–Hu argument (we know no explicit reference; constructor_A.md proves the stronger
    exp(−c u^d) (Thm B) and exp(−c u^{1+d}) (Thm D), the latter in the L² region).
- Openness block (2026-12-06): (L)/(M) refuted by Junk–Lacoin; no work addresses the right-tail prediction (R).

## 4. Case split / sub-questions
- (a) (R−): Q(Φ > u) ≥ exp(−C u^{1+d}). Route: "bad box" of side ≍ u and duration ≍ u where all weights are ≤ e^{−δ};
  downstream partition functions at the ≍ u^d exit points controlled by Markov's inequality (they are independent of
  the box). Expected to hold for every β and every non-degenerate ξ with c(β) < ∞ (compact support not needed).
- (b) (R+): best exponent γ with Q(Φ > u) ≤ exp(−c u^γ). Known: γ = 2 (concentration). Conjecture: γ = 1 + d.
  Sub-routes: (b1) worst-case spreading + Talagrand (gives γ = d); (b2) finite-horizon version Z^N with N ≲ u (gives
  γ = d+1); (b3) worst-case spreading followed by a decelerating random outward drift, paid for by a change of measure
  on walk paths (deterministic cost ≍ u), then Talagrand (gives γ = d+1 for the infinite horizon; constructor_A.md Thm D).
- (c) (L), (M): refuted (Junk–Lacoin). Self-contained elementary refutation for compactly supported ξ: "favourable thin
  tube" (radius O(1), length ≍ u) gives Q(Φ < −u) ≥ e^{−Cu} and ⟨Z^l⟩ = ∞ for large l.
- (d) Heuristic variational problem behind (R): minimal volume of an environment modification forcing every path to pay u;
  box ~ u^{d+1}; light cone ~ u^{d+1}; small mean shifts fail (escape).

## 5. Forbidden / false routes
1. Do not try to prove (L) or (M): false (Junk–Lacoin Thm 2.1; elementary tube argument).
2. Gaussian (or unbounded-below) environments: the right tail is exp(−Θ(u²)); the u^{1+d} prediction needs ξ bounded below.
3. Worst-case spreading followed by free diffusion cannot give an exponent above d: if the spreading is paid for by
   worst-case weights (budget u allows radius r ≲ u), the variance proxy of a polymer started uniformly on a ball of
   radius r and then diffusing is ≳ r^{2−d}, so concentration gives at best exp(−c u^d). (An earlier version of this note
   claimed that concentration cannot exceed exponent d at all; that is false: spreading paid for by a change of measure
   on walk paths reaches radius ≫ u, see constructor_A.md Thm D.)
4. Small mean-shift ("linear response") modifications of the environment do not make Z small: paths escape the shifted
   region at sub-u cost. Do not use them as lower-bound constructions; they only explain why concentration is not sharp.
5. The upper-bound arguments below use sup_t ⟨(Z^t)²⟩ < ∞ (L² region); outside it, second moments of finite-horizon
   partition functions grow and the overlap estimates fail.
6. Density statements: no regularity of the law of Φ is known; stay with tail probabilities.

## 6. Claims ledger
Tags: [proved] (pointer to a written proof; audit pending until AUDIT.md says VALID), [conditional on X], [numerical],
[failed], [to prove].
- L1 [known, Junk–Lacoin 2025]: (L) and (M) are false: Q(Φ < −u) ≍ e^{−p* u}, ⟨Z^l⟩ = ∞ for l > p* < ∞.
- A1 [proved; constructor_A.md Thm A] (R−): for every β with c(β) < ∞ and non-degenerate ξ,
  Q(Φ > u) ≥ ½ exp(−C u^{1+d}), C explicit (also for Z^N, N ≥ ⌈3u/δ⌉).
- A2 [proved; constructor_A.md Thm B; superseded by D] (R+ with exponent d): ξ compactly supported, α_d λ < 1:
  Q(Φ > u) ≤ 2 exp(−c u^d) for u ≥ u_0.
- A3 [proved; constructor_A.md Thm B′; superseded by D] finite horizon: for N ≤ K u,
  Q(Z^N < e^{−u}) ≤ 2 exp(−c u^{1+d}/K).
- A4 [proved; constructor_A.md Prop C] elementary refutation of (L)/(M) (Q(Φ < −u) ≥ c e^{−Cu}); weaker than L1.
- D [proved; constructor_A.md Thm D] (R+): ξ ∈ [a,b], α_d λ < 1: Q(Φ > u) ≤ 2 exp(−c u^{1+d}) for u ≥ u_D, and the
  same for Z^N uniformly in N.
- R [proved; A1 + D] statement (R) in the regime ξ ∈ [a,b], α_d λ < 1: −ln Q(Φ > u) ≍ u^{1+d}.
- G1 [open] densities (HKLN's literal wording); (R+) beyond the L² region (rest of weak disorder); (R+) for ξ bounded
  below but unbounded above; the small-β order of the constants.
All [proved] entries are pending the hostile audit and blind reconstruction (AUDIT.md).

## Corrections after the hostile audit (2026-12-07 09:36 PT)
- Carmona–Hu (PTRF 124 (2002)) Theorem 1.5 is verified (lower-tail bound with exponent 2 for Gaussian ξ in the L² region).
- Explicit exp(−cu²) lower-tail references do exist (Carmona–Hu 2002; Moreno Flores 2010; Junk–Nakajima 2025).
- Tags: Theorem B′ and the finite-horizon form of Theorem A are "partly known" (Ben-Ari 2009; Cranston–Gauthier–Mountford 2009), not "new".

