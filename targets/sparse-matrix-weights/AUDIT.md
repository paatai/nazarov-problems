# AUDIT — sparse-matrix-weights (N031 / P114-Q2)

## Blind reconstruction, level 1 (bc-82a68797…, `blind_reconstruction.md`), finished 2026-12-07 03:00 PT — recorded by the coordinator
- **Claim 1 (linear bound under the nested-averages condition (C) and its dual): VALID**, in the stronger form ‖L_S ⊗ I₂‖ ≤ 155·√(1+C)·Q, via the
  Bickel–Culiuc–Treil–Wick testing theorem for f ↦ L_S(Vf) from L²(V) to L²(W) (radius 0, Carleson constant 72e); diagonal terms ≤ Q·v_e(I) by A₂,
  cross terms ≤ CQ·v_e(I) by (C), sparse sum ≤ 8Q·v_e(J) since ⟨Ve,e⟩ is a scalar A₂ weight with constant ≤ Q. Commuting averages and scalar
  ⟨W⟩⟨V⟩ give C = 1.
- **Claim 2 (no transference for positive operators): VALID with D = the DPTV stopping family and S = D** (that family is ½-sparse via the
  terminal grandchildren, so R ≤ 2L_S); with D = all dyadic intervals the statement given in the blind prompt is false (R1 = ∞ a.e.). This matches
  constructor A's Theorem C, which is stated for the DPTV weight with its stopping family; the imprecision was in the coordinator's prompt. Lower
  bound ‖R ⊗ I₂‖ ≥ 0.03·Q^{3/2} by testing on f = W^{−1}a₀ (all cross terms positive); on the same weight W_I V_I = Q·Id, so Claim 1 gives
  ‖L_S‖ ≤ 220Q. Numerics (evidence): ‖Rf‖/‖L_S f‖ ≈ 0.097·√Q up to Q = 1280.
Hostile audit pending.

## Hostile audit, with literature-novelty duty (bc-1fd883dd…, `audit_hostile.md`; scratch code and outputs in `code_audit/`), finished 2026-12-07 03:03 PT
Version audited: `constructor_A.md` at `3d9856b`, with `code_A/`.
- **(1) Gram identity ‖L_S‖² = ρ(G_W G_V): VALID.** Novelty: PARTLY KNOWN (elementary; the one-term case is standard).
- **(2) BCTW testing reduction to (LT); only the cross terms (X) can exceed Q²: VALID.** Optional fix: one sentence on BCTW's ℤ-indexed filtration.
  Novelty: PARTLY KNOWN (BCTW §4.3 says the same for finitely many terms; DPTV §5 uses the same diagonal/cross split).
- **(3) Theorem B under (H_C); commuting, scalar ⟨W⟩⟨V⟩, DPTV families: VALID.** Recommended strengthening: the truncated DPTV weight is
  balanced on every dyadic interval, so ‖L_F‖ ≲ Q there for every sparse family F. Novelty: NEW AS FAR AS WE CAN TELL.
- **(4) Theorem C (R ≤ 2L_S kernelwise, ‖R‖ ≳ Q^{3/2}; conditional on DPTV Lemma 5.1): VALID WITH FIXES.** Novelty: NEW AS FAR AS WE CAN TELL.
  - F1: ‖R₋₊‖ = ‖R₊₋‖ is false over DPTV's S_< = ⋃_{n>0} S_n. The generation-N halves are the Lemma 3.4 completions, which are not
    swap-symmetric; brute force at Q = 50, N = 2 gives 18.16 vs 8.69. Take Π, R₋₊, R₊₋, S_± over ⋃_{0<n<N} S_n (then the reflection proof
    is correct, and the cost is ≤ √Q in ‖Π‖), or state max(‖R₋₊‖, ‖R₊₋‖) ≥ c₀Q^{3/2} − C₀Q.
  - F2: use the truncation depth of DPTV Lemma 5.1 (≳ Q generations), not "finitely many".
  - F3: state the index sets (code_A uses generations 0..N−1, where the equality does hold).
- **(5) Numerics:** reproduced exactly. Independent brute force confirms [W]^dy = Q over all dyadic intervals, the balance, the Gram
  formula, Lemma 4.1 and the kernel domination.
- **(X), killer duty: no growth beyond Q found.** I used exact infinite-depth testing for self-similar 2×2 weights with two S-children and
  non-normal ⟨W⟩⟨V⟩ (20 parameters, optimized), and for DP26-type weights. Results: T_loc ≤ 3.8Q and (X) ≤ 12Q²⟨⟨V⟩e,e⟩, saturating up to
  Q ≈ 1.7·10⁷. Truncated DP26 weights give T_loc/[W] ≤ 1.04. Constructions with scale-dependent parameters are only partly covered, so this
  is evidence only.
- **Literature:** no lower bound ≫ Q, and no upper bound below Q^{3/2}, was found for L_S ⊗ I_d. The new relevant item is Domelevo–Petermichl,
  arXiv:2611.29784 (Nov 2026): real 2×2 martingale multipliers are ≲ Q√log Q (sharp), and 3×3 ones reach Q^{3/2}. So M1 may depend on
  the dimension and need not be linear. Recommend adding it to NOTE.md and not confining the counterexample search to 2×2.
- The blind reconstruction above reports a direct Q^{3/2} lower bound that would make Theorem C(b) unconditional. I have not checked it.

## Coordinator's conclusion (2026-12-07 03:04 PT)
- **VERIFIED (passed hostile audit and blind reconstruction), partial result for N031:** (i) linear bound ‖L_S ⊗ I₂‖_{L²(W)} ≲ (1+C)^{1/2}Q (blind:
  155√(1+C)Q) for every sparse family whenever the nested averages satisfy Re(⟨V⟩_I⟨W⟩_{I′}⟨V⟩_{I′}) ≤ CQ⟨V⟩_I for I′ ⊂ I and the dual condition —
  in particular for commuting averages and for scalar ⟨W⟩_I⟨V⟩_I, which covers the Domelevo–Petermichl–Treil–Volberg weight families; (ii) on
  the DPTV weight, with R over the DPTV stopping family, 0 ≤ Rf ≤ 2L_S f pointwise while ‖R ⊗ I₂‖ ≳ Q^{3/2} and ‖L_S ⊗ I₂‖ ≲ Q: pointwise domination by
  sparse operators does not transfer matrix-weighted bounds (conditional on DPTV Lemma 5.1, a published-preprint input; fixes applied).
- Hostile only: the Gram identity (partly known), the reduction to the cross term (X) (partly known), the strengthening on DPTV weights.
- Open: the question itself (α < 3/2 for general 2×2 and d×d weights); hostile numerics: no growth beyond Q for 2×2; the new Domelevo–Petermichl
  preprint (arXiv:2611.29784: Q√log Q for 2×2 martingale multipliers, Q^{3/2} for 3×3) suggests the answer may depend on the dimension.

## Blind reconstruction B (d = 3), level 1 (bc-cdaa6299…, `blind_reconstruction_B.md`), finished 2026-12-07 04:02 PT — recorded by the coordinator
**VALID**, no missing step: c = 1/11288 for every Q ≥ 96 (c = 1/400 for Q ≥ 1600); for d ≥ 3 use W ⊕ I_{d−3}. Construction: the 3×3 weight of
Domelevo–Petermichl §4 on their tree with two continuing grandchildren per active interval, ⟨Wz,z⟩ = z₁²/p + (z₂−bz₁)² + p(z₃−bz₂+½b²z₁)²;
S = the active intervals (exactly ½-sparse); test with f = Ve₁ = p(1,b,b²/2), g = We₃ = p(b²/2,−b,1), so ⟨f⟩_I·⟨g⟩_I = ⟨p⟩_I⟨pb²⟩_I − ⟨pb⟩_I² ≥ 0
for every I (no cancellation); ⟨L_S f, g⟩ ≥ N²/12 against ‖f‖‖g‖ ≍ √N, while [W]^{dy} ≤ 48N over all dyadic intervals. Numerics (evidence):
‖L_S‖/[W]^{3/2} ≈ 0.14 for N = 2..13. Coordinator's comparison: the same weight family and the same variance-positivity mechanism as
constructor B (§ on d ≥ 3); constants differ (constructor: 0.0215 for Q ≥ 1564). Hostile audit B pending.


## Hostile audit B, with literature-novelty duty (bc-95e3725f…, `audit_hostile_B.md`; scratch code in `code_auditB/`), finished 2026-12-07 04:24 PT
Version audited: `constructor_B.md` of 2026-12-07 11:45 UTC (44061 bytes), with `code_B/`.
- **(1) Theorem D (d ≥ 3, dyadic): N_d(Q) ≥ 0.0215·Q^{3/2} for Q ≥ 1564: VALID WITH FIXES (wording only).** I re-derived every step:
  - the variance identity ⟨Ve₁⟩_I·⟨We₃⟩_I = p_I²·Var_{p,I}(b) ≥ 0 (every cross term ≥ 0, for any family);
  - ½-sparseness and the closed forms of Lemma 2.1;
  - [W]^dy ≤ τ_N ≤ 3.9N (N ≥ 400) over all dyadic intervals;
  - Λ_N ≥ N^{3/2}/6, the Q ≥ 1564 conversion, W ⊕ I_{d−3}, and the dyadic upper bound.

  No mathematical error.
  - F1: the sentence after Theorem D must not cite NOTE §2. NOTE locks d = 2, which Theorem D does not settle.
  - F2: add credit (DP26 §4's weight, test pair and trace formula; the same unipotent mechanism as in arXiv:2609.33560) and the novelty caveat
    below.
- **(1) Corollary 3.1 side claims ((X) fails in d = 3; the (H_C) constant is ≳ Q; the sum form fails; T_loc ≥ N^{3/2}/6): VALID.**
- **(2) Theorem E (d = 2): N₂(Q) ≥ c·Q√(log Q): VALID, conditional** on DP26 Lemma 10 (`lem:binary`) and Lemma 11 (`lem:exampleQ`).
  The transfer is complete, and Lemma 12 is re-proved in B. I re-checked Lemma 11's short proof, so in effect only the Bellman Lemma 10 is assumed.
- **Numerics: VALID.** B's tables reproduce. Independent code agrees to 10 digits: brute force for N ≤ 7 over all dyadic levels, exact moments
  for N ≤ 4096, and the 2×2 identities under four bias policies. The best constant bias is reproduced exactly. A simple feedback rule
  a = min(1/4, 16/z) beats it by 8 standard errors at N = 4096, which confirms that adaptive biases help.
- **Formulation:** dyadic, as in P114 §5 (l. 1660).
  - Theorem D answers the source's general-d question negatively for every d ≥ 3.
  - NOTE's locked d = 2 question stays open: α*₂ ∈ [1, 3/2], and Theorem E rules out α = 1 conditionally.
  - The classical characteristic is open: this weight has classical [W] ≥ 2^{N−2}. A route via the classical unipotent weights of
    arXiv:2609.33560 is plausible but unchecked.
- **Novelty: NEW AS FAR AS WE CAN TELL**, as a short corollary of DP26 §4 (searches listed in `audit_hostile_B.md` §6).
  - Caveat: Cruz-Uribe's survey (arXiv:2508.13352) says the 3/2 exponent "is also the best possible for sparse operators", citing Treil–Volberg 2025.
    Their Theorem 2.4 is for the weight-dependent L̃_{E,W}, not for L_S. B must cite and correct this.
  - For convex-body sparse operators (|φ_Q| ≤ 1), sharpness is folklore (DPTV plus P114's domination).

## Coordinator's conclusion on constructor B (2026-12-07 04:25 PT)
- **VERIFIED (passed hostile audit and blind reconstruction): for every d ≥ 3 the exponent 3/2 is sharp** for the positive sparse operator in the
  dyadic formulation of P114 §5–§6: there are 3×3 weights W (embedded as W ⊕ I_{d−3}) with [W]^{dy}_{A₂} ≤ Q and ½-sparse families S with
  ‖L_S ⊗ I_d‖_{L²(W)} ≥ cQ^{3/2} (constructor: c = 0.0215 for Q ≥ 1564; blind: c = 1/11288 for Q ≥ 96). So no estimate ≲ [W]^α with α < 3/2 holds
  for d ≥ 3: N031 is answered NEGATIVELY in dimensions d ≥ 3. Mechanism: the weight and test pair of Domelevo–Petermichl (DP26, §4); for the
  positive operator the pairing is a variance, so nothing cancels. Novelty: new as far as we can tell (fixes F1–F2 applied: credit DP26 §4, BYY;
  correct the survey sentence).
- Conditional (hostile VALID as a conditional result): for d = 2, N₂(Q) ≥ cQ√log Q, conditional on DP26 Lemma 10 — the linear bound fails.
- Open: the case d = 2 (is α < 3/2 possible? DP26 suggests Q√log Q); the classical (non-dyadic) characteristic.

