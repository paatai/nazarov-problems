# AUDIT — target turan-small-sets (W001-Q6; problem N234)

Claims (constructor_A.md, unaudited; Q6 itself is not settled): T1, C1 (local window bound; Q6 on {Λ ≤ K(n−1)} with B_K(x) = 7.2 max{√x, (Kx)^{1/3}},
ε_n = 0); T2 (sharp rate L(x) = log((1+√x)/(1−√x)) as κ → 0 in the regime Λ ≤ κ(n−1)); PV, CC, P6, P7, S, W, RF; Theorem M (any fixed number of
polynomial-like clusters at arbitrary positions, B_m(0+) = 0, ε_n = O_m(1)); P8 (lattice-centred clusters with bounded slow Lipschitz ratio); P9
(any number of bounded-size clusters on a lattice, every D; B = O(x^{1/6}), ε_n = ½ log n + O(1)); P10 (the same at arbitrary real positions with
comparable gaps; condensed write-up); E (sup form ⇔ L² concentration form, given Erdélyi's Nikolskii inequality); L0 (geometric-mean form).
Conditional: P3 (periodic case, on Nazarov's theorem on the circle, OTAA 2000), P4/P5 (E of small diameter / boundedly many intervals, on an
unrefereed 2026 preprint). Numerics (n ≤ 8): worst ratios found at most 1.151 times the polynomial value.

## Hostile audit (+ literature)
- Launched 2026-12-06 17:41 PT; finished 18:31 PT (`audit_hostile.md`; numerics in `code_audit/`). **No claim INVALID or INCOMPLETE.**
  VALID: T1, T2, PV, P6, P7 (+ remark (b)), S, W, RF, P8 and instances (a)–(c) (the multiplier bound in (c) is standard and correctly stated), E
  ((N) checked against the source), L0; P3 (conditional on Nazarov, OTAA 113 (2000)); P4, P5 (conditional on the unrefereed 2026 preprint
  arXiv:2607.10501v2, Thm 1.1). VALID WITH FIXES: C1 (F1: the consequences need min{1/8, (c/7.2)³}), CC (F2: discard the finite set {A = B = 0}),
  M (F3: use each group's lowest ACTIVE frequency), P8′ (F7: add σ ≤ 16πL₀; L₀ = 2.1), P9 (F4: c₄ = 5C₂ max{M₀, M₀²}, M₀ := K₀ + Λ₀ + 2N₀²e^{K₀};
  F5: only for fixed s₀, Λ₀, κ — constants e^{O(s₀+Λ₀)}, so not Q6 for classes whose cluster size grows as |E| → 0), P10 (F4(b), F6: define
  T = 15π/γ, γ₀ > Λ₀, x₁₀, B₁₀; condensed but checkable, reconstructed in the audit §2.16). Optional F8 (E(b) without the factor x), F9
  (citations: Nikolskii inequality (N) = Erdélyi, Sb. Math. 208 (2017) 433–464, Thm 2.1.3 = arXiv:1602.02315v1 Thm 2.3, constant π/2 from
  Denisov, Proc. AMS 144 (2016); the Borwein–Erdélyi 2006 inequality is interior-only; drop 'modulo a standard multiplier bound'; cite the 2026
  preprint as unrefereed — naming its author is allowed, the writing rule excludes only company names), F11 (rename the constant of Lemma W to C_W).
- Novelty: T1/C1, T2 (upper bound; the lower bound is classical; the interval analogue is the project's Theorem A′), PV, CC, P6, P7, S, RF,
  Theorem M, P8, P9, P10, P5: NEW AS FAR AS WE CAN TELL. E: known ingredients (Erdélyi 2017 + Chebyshev), equivalence not found stated (its L²
  form on an interval is Nazarov's 1995 remark (i)). W standard; L0 folklore-level; P3 routine corollary of Nazarov 2000; P4 a rephrasing of the
  preprint's Thm 1.1. Closest known: Nazarov 1993 (B → log A), Borwein–Erdélyi, Math. Ann. 316 (2000) (real exponents, interior point).
  **Q6 still open as far as we can tell.**

## Blind reconstructions (level 1)
- Blind A, launched 17:41 PT (bc-0548e987…, `blind_A.md`): A1 = C1 (absolute constant; 7.2 claimed), A2 = T2 (lower bound and the limit L(x)),
  A3 = E (both directions). Finished 18:01 PT: **all VALID (level 1)**; code in `code_blindA/`.
  A1 VALID: factorization P = Ce^{βz}QR around the maximum point with window 2(n−1)/Λ, sharp Remez for Q on [t₀ − δ, t₀ + δ] ∩ I with
  δ = x/(1.1u²), plus the variation of the zero-free factor; constant C = 5.9371 (interval-certified), so 7.2 holds a fortiori (≈ 5.35 as u → 0).
  A2 VALID: lower bound by Lemma poly applied to T_{n−1}(2t/(1−x) − 1), E = (1−x, 1]; upper bound by the same factorization centred at 1/2 with
  θ = √κ; the constants 6.32 and 1.17 check out exactly. A3 VALID: (b) by a level-set argument; (a) needs the WHOLE-interval Nikolskii inequality
  sup_I|P| ≤ (πn/2)‖P‖_{L²(I)} of Erdélyi, Sb. Math. 208 (2017) (arXiv:1602.02315), Theorem 2.3, resting on Denisov, Proc. AMS 144 (2016) —
  the Borwein–Erdélyi 2006 inequality for shift-invariant spaces is interior-only and does not suffice (with only Kós 2008 one gets log(2n)).
  Citation fix for Proposition E: cite Erdélyi 2017, Theorem 2.3 (and Denisov 2016).
- Blind B, launched 17:41 PT (bc-33e6a9d8…, `blind_B.md`): B1 = Theorem M, B2 = P9, B3 = P10 (optional). **Timed out at 20:41 PT without saving any
  file** (no verdict).
- Relaunched 20:42 PT at LEVEL 2 (statements of key lemmas given without proofs, as allowed after a failed level-1 attempt; incremental saving required):
  blind B1 (bc-af6d946d…, `blind_B1.md`): Lemma W, Lemma RF, Theorem M (and m = 2); blind B2 (bc-b0477403…, `blind_B2.md`): (Nik), (Mar), period Parseval
  (with the hostile audit's corrected c₄), P9. P10 not re-attempted (hostile audit reconstructed it, §2.16).
- Blind B2 finished 21:10 PT: **all VALID (level 2)** — (Nik) VALID (NT applied to the set where |f| < (2A_N)^{−(s₀−1)} sup|f|, of measure ≤ 1/2; the
  frequency bound is not needed); (Mar) VALID with its own constant M₀(s₀, Λ₀) (geometric growth of the moments, Taylor expansion and polynomial Markov on a
  short interval; the hinted formula is reproduced once Im β is bounded as well as Re β); (PP) VALID with c₄ = 2C₂M₀, better than claimed (one
  integration by parts over a full period, then Hilbert's inequality); P9 VALID (good periods carry at least half the L² mass; C1 on one of them gives
  O(x^{1/6})).
- Blind B1 finished 21:16 PT: **all VALID (level 2)** — Lemma W VALID (C_Z = 2π(1+C_H) with H normalised by 1/π; Kolmogorov for Re(Q′/Q), Chebyshev for
  Im(Q′/Q); at most N intervals); Lemma RF VALID with exactly the stated constants (an extra step bounds |Im β| by counting argument changes along a
  horizontal segment, reproducing K₀ = 13.6(n−1) + 3.81σ; the stated measure bound uses windows averaged over shifts); Theorem M VALID by induction
  (scales n·x^{−i/(2m)} leave a gap-free window; one group by C1, several groups by RF plus the induction hypothesis); m = 2 VALID with B₂(x) ≍ x^{1/12}.

## Verdict, part 1 (2026-12-06 18:33 PT; cluster results await blind B)
- **VERIFIED (hostile + blind A), partial — Q6 stays open:** C1 — for P ∈ E_n with spread Λ and |E| = x, if u = max{√x, (Λx/(n−1))^{1/3}} ≤ 1/2
  then sup_I|P| ≤ e^{7.2u(n−1)} sup_{I∖E}|P| (blind constant 5.94); hence Q6 holds on {Λ ≤ K(n−1)} with B_K(x) = 7.2 max{√x, (Kx)^{1/3}},
  ε_n = 0, and any counterexample needs Λ(P)|E| ≥ min{1/8, (c/7.2)³}(n−1) (fix F1); T2 — lim_{κ→0} limsup_n (1/(n−1)) log M_n(x; κ) =
  log((1+√x)/(1−√x)), sharp (T1 is the hostile-audited local window bound behind both); E — the sup form of Q6 is equivalent to the L²
  concentration form (via Erdélyi's 2017 whole-interval Nikolskii inequality with Denisov's constant).
- Theorem M, P9, P10 (and PV, CC, P6, P7, S, RF, P8): hostile VALID / VALID WITH FIXES; M and P9 await the level-2 blind checks B1, B2 (relaunched).

## Verdict, part 2 (21:11 PT)
- **VERIFIED (hostile, with fixes F4, F5 + blind B2 at level 2):** P9 — for fixed s₀, Λ₀, κ, any number of bounded-size clusters on a lattice,
  P = Σ_{j<m} e^{ijDt} h_j with h_j ∈ E_{s₀}, frequencies in [0, Λ₀], m − 1 ≤ κ(n − 1): sup_I|P| ≤ C√m e^{B₉(x)(n−1)} sup_{I∖E}|P| for every D > 0,
  with B₉(x) = O(x^{1/6}) (constants e^{O(s₀+Λ₀)}; not uniform in growing cluster size).

## Verdict, part 3 (21:17 PT)
- **VERIFIED (hostile, with fix F3 + blind B1 at level 2):** Lemma W, Lemma RF (relative freezing), and Theorem M — for every fixed number m of
  polynomial-like clusters at arbitrary positions, Q6 holds with some B_m(0+) = 0 and ε_n = O_m(1) (constants e^{O(m²)}, not uniform in m).
- Verified results of the target now: C1 (+ T1), T2, E (blind A); P9 (blind B2); Lemma W, Lemma RF, Theorem M (blind B1). Hostile-only: PV, CC, P6, P7,
  S, P8, P8′, P10 (P10 reconstructed by the hostile auditor), L0; conditional: P3, P4, P5.

## Second pass (constructor B, finished 2026-12-08 23:16 PT; `constructor_B.md`, md5 775f624bef123a8d872ef7fa9cbd8950, commit 91a5736b)
Target: the paper's simplest uncovered configuration, a progression of large clusters (§`sec:open`). Claims: **Lemma G** (Gaussian comparison);
**Theorem VW** (vector Lemma W: for a slow vector h = (h_j) of s-term sums with frequencies in [0, Λ], the number of irregular periods, where
‖h′‖ > K‖h‖, is at most C_V(s + Λ + 1)/θ, independent of the number m of components; common and arbitrary frequency sets); **Theorem P**
(progressions of clusters P = Σ_{j<m} e^{ijDt}h_j: one good regular period, Lemma PP and Theorem A on it, cost m(2A_N)^{s−1}); **Corollary
Q-prog** (Problem Q for dense progressions of clusters with s = o(n), every D > 0; in particular the paper's open configuration s ≍ m ≍ √n, the
whole window s/x ≪ D ≪ e^{Cs}); **Theorem G / Corollary G** (groups at arbitrary positions with gaps γ ≥ C(s + w + 1)); numerics N1–N6.
- Hostile audit B (bc-7dc03254…, `audit_hostile_B.md`, md5 95c02a4ac4e4594c94f78afb4d0ce72f), finished 23:42 PT: no fatal or serious issue,
  twelve minor fixes. Lemma G VALID (exact worst-case failure probability 0.0099 < 0.02); Theorem VW (a), (b) VALID (an adversarial search shows
  no growth in m); Theorem P VALID; Corollary Q-prog, including s ≍ m ≍ √n, VALID WITH FIXES ("m − 1 ≤ (n − 1)/c_d" is false for c_d < 1; use
  κ′ = 2/c_d, B and ε_n unchanged); Theorem G VALID; Corollary G VALID WITH FIXES (its coverage claim holds under ω_k − ω_1 ≤ κ′(k − 1)γ, not
  under Proposition P10's (n − 1)γ form when clusters are large); numerics valid as evidence. New as far as we can tell.
- Blind reconstruction B, level 2 (bc-14bda657…, `blind_reconstruction_B.md`, md5 d6be51e21d2258034a947e6a6d950744), finished 23:56 PT, from
  `blind_statements_B.md`: R1 (Lemma G, with the sharp probability 100/101) proved; R2 (Theorem VW) proved for arbitrary frequency sets by a
  different route (each h_j approximated on I by a polynomial of degree O(s + Λ + 1) with small relative error, then Lemma G and Lemma W);
  R3 (Theorem P) and R4 (Corollary Q-prog, including the open configuration s ≍ m ≍ √n for every D > 0) proved as stated; R5: Theorem G proved,
  Corollary G proved when γ ≥ γ_1 is part of the class or the gaps are strongly comparable and dense, not if read as covering every γ > 0 under
  only Λ(P) ≤ κ″(n − 1)γ (Theorem A fails there when s is unbounded). No claim false.

## Coordinator's verdict, second pass (23:58 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Problem Q holds for progressions of clusters** — Theorem P and Corollary Q-prog (with
κ′ = 2/c_d): for P = Σ_{j<m} e^{ijDt}h_j with s-term clusters h_j (frequencies in [0, κs]), dense (n ≥ c_d·ms) and s = o(n), the inequality of
Problem Q holds for every spacing D > 0 with B(x) = O(x^{1/3}) and ε_n = O(log n + s); in particular for the paper's open configuration
s ≍ m ≍ √n (the window s/x ≪ D ≪ e^{Cs}); **Theorem VW** (vector Lemma W, independent of m) and **Lemma G**; **Theorem G** (groups at arbitrary
positions with gaps γ ≥ C(s + w + 1)) and **Corollary G in the restricted form** (classes with γ ≥ γ_1, or with comparable gaps
ω_k − ω_1 ≤ κ′(k − 1)γ). NEW AS FAR AS WE CAN TELL. **N234 stays PARTIAL (stronger):** frequency sets without scale separation (e.g. quadratic
or Cantor-type) and sparse clusters with Λ < D < CΛ remain open. Paper: version 2 of `paper/turan-small-sets/`.

## Propositions P4 and P5 without a hypothesis (2026-12-22 00:40 PT)
P4 and P5 (Propositions 10.2 and 10.3 of the paper: E an interval, E a union of at most m intervals) were recorded above as conditional on the
inequality (Z) of a preprint of 2026. The sweep of 21 December 2026 observed (`catalog/recheck/sheet_update_geometry.md`, item 4) that Theorem 1 of
G. Halász (Studies in Pure Mathematics, Birkhäuser, 1983, 259–269) can be used instead: |f(0)| ≤ 30n² e^{6n√a} max_{a≤x≤a+1}|f(x)|, 0 < a ≤ 1.
- **Second check of the deduction: VALID** (`targets/halasz-gap-inequality/audit_hostile_A.md`, Section 8, md5 1635129775322c532422ac2e056b6eba). For a union E of at most m
  intervals with |E| ≤ x and η = 3(4x)^{1/m} ≤ 1/4: sup_I|P| ≤ 30n² e^{6√η n} sup_{I∖E}|P|. So for fixed m the answer to N234 is yes on this class,
  with B(x) = 6√3 (4x)^{1/(2m)} and ε_n = log(30n²). First check of the combinatorial part: `audit_hostile.md` (6 December 2026).
- With Halász's theorem P4 needs δ ≤ 1/2 in (i) and δ ≤ 1/3 in (ii); the constants are 30n² e^{6n√(δ/(1−δ))} and 30n² e^{6n√(2δ/(1−δ))}.
- Only the statement of Halász's theorem was seen (publisher's preview). A complete proof of an inequality of the same form, with a better exponent,
  is in L. Lorch, D. Russell, *On some contributions of Halász to the Turán power-sum theory, II* (Varna 1987; Sofia 1988, 297–304); it was checked.
- Direct application of the theorem at every point (same report, Section 8, improvement 2), now under "Previous results" of the sheet: it is enough that every
  point of E has a free interval J with dist(t,J) ≤ ρ|J|; the rate is 6√ρ. This replaces the sentence that many short intervals are not covered,
  which was wrong for equally spaced intervals (ρ = x/(1−x)).
- P3 (frequencies on a lattice) still rests on Nazarov's theorem of 2000, whose proof was not checked here.
- Not verified by a second person, therefore not on the sheet: the better rate (30n²)^m exp(6n√(m(m+1)x/(1−x))) for unions of at most m intervals
  (same report, Section 8, improvement 1). *(Added on 31 December 2026: such a rate, (30n²)^m e^(12m√|E| n) if (m+2)|E| ≤ 1, is on the sheet N234 since 22 December 2026. A bound of this kind for all |E| ≤ 1/2, with the rate C(m|E|)^(1/2), is Proposition 4.4 of the final paper `turan-small-sets-2`; the third paper audit derived it again: correct.)*
- Sheet N234: item (vi), md5 of `problem.tex` ba25c1c005abbbe0616a93e65bd4f212. **N234 stays PARTIAL.** The paper (version 2) is corrected separately.

## Later additions (01:41 PT, 22 December 2026)
- The paper is corrected: version 2.1 of `paper/turan-small-sets/` states Propositions 10.2 and 10.3 without a hypothesis (10.2 (i) for δ ≤ 1/2, (ii) for δ ≤ 1/3). The printed Section 10.2 was read line by line by an independent reader (`paper/turan-small-sets/READING_10_2.md`): correct; four small corrections, applied in version 2.1, revision 1 (01:53 PT). For real frequencies the inequality of Halász, with the same constants, also follows from Corollary 2.1 of Lorch and Russell, so nothing rests on his unread proof.
- Sheet N234, item (vii): a linear rate for all measurable E in the middle of I, from the inequality across a gap in the middle (`targets/halasz-gap-inequality/AUDIT.md`). N234 stays PARTIAL.
- Third pass (06:30 PT, 22 December 2026; `targets/turan-small-sets-3/AUDIT.md`): for all real frequencies the answer is yes for unions of at most m intervals with m|E| → 0, and for all measurable E if Λ|E|² = o(n). A family of counterexamples now needs Λ|E|² ≥ κn and at least c/|E| components of E. N234 stays PARTIAL.
