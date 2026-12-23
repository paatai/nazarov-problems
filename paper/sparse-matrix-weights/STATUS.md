# Status — paper/sparse-matrix-weights

- Target: sparse-matrix-weights (N031; catalogue P114-Q2). The source is Nazarov, Petermichl, Treil and Volberg, *Convex body
  domination and weighted estimates with matrix weights*, Adv. Math. 318 (2017), 279–306 (arXiv:1701.01907).
  - The question is whether sup over ½-sparse S of ‖L_S ⊗ I_d‖_{L²(W)} ≲ [W]^α_{A₂} holds for some α < 3/2.
  - The authors' remark (§6 "Some remarks", item (i)) is quoted verbatim from `data/src/P114/main.tex`, line 2052 (p. 22 of the
    arXiv PDF). It is stated as Question 1.1.
  - Formulation: dyadic, as in the source's §5.2 (`data/src/P114/main.tex`, line 1661, quoted in §1.1: "we deal only with dyadic
    operators, and all our A_2 and A_∞ conditions are the dyadic ones").
- Answer, with the scope of `targets/sparse-matrix-weights/AUDIT.md` (coordinator's conclusions of 03:04 PT and 04:25 PT):
  - **d ≥ 3: negative (Theorem 1 = Theorem 4.6). VERIFIED.** For all d ≥ 3 and Q ≥ 1564 there are a d×d weight with dyadic
    characteristic ≤ Q and a ½-sparse family with ‖L_S‖_W ≥ 0.043 Q^{3/2} (0.0215 before the revision of round 1); hence N_d(Q) ≍ Q^{3/2}. This is constructor B's
    Theorem D: hostile audit B "VALID WITH FIXES (wording only)", blind reconstruction B "VALID".
  - **d = 2: N₂(Q) ≥ cQ(log Q)^{1/2} (Theorem 2 = Theorem 5.3). CONDITIONAL on DP26 Lemma 10**, which the paper states as
    Hypothesis (DP) and does not reprove. This is constructor B's Theorem E: hostile audit B "VALID, conditional". The upper bound
    of DP26 Lemma 11 is reproved in the paper (Lemma 5.2, with the constant 160), so only Lemma 10 is assumed.
  - **Linear bound under a condition on nested averages (Theorem 3 = Theorem 6.1). VERIFIED**, unconditional, as in the previous
    version. It covers commuting averages, balanced averages (W_IV_I a multiple of the identity) and scalar weights.
  - **Failure of transference (Theorem 4 = Theorem 8.7 and Corollary 8.8). VERIFIED, conditional on DPTV Lemma 5.1**, which the
    paper states as Hypothesis (H), as in the previous version. On the truncated DPTV weight with [W] = Q:
    - R = R^{−+} over the stopping intervals of generations 1, …, N−1 satisfies |Rf| ≤ 2L|f| pointwise;
    - ‖R‖_W ≥ c₀Q^{3/2} − 182Q;
    - every ½-sparse operator has norm ≤ 181Q on this weight.
  - **Open:** the exponent for d = 2 (Problem 10.1); Question 1.1 with the classical characteristic, for which the weights of
    Theorem 1 have [W_N]_{A₂} ≥ 2^{N−2} (Problem 10.2); an unconditional Theorem 4 (Problem 10.3).
  - The abstract, §1.3 and §10 all say this.
- Paper: `main.tex` / `main.pdf`, **23 pp.**, titled "Positive sparse operators and matrix weights: the exponent 3/2 is sharp in
  dimension three, and linear bounds for balanced 2×2 weights".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with Creator and
    Producer empty.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection).
  - Files: `main.tex` md5 d47e5293b6ecb0d39dbbbb6a4c031cc4, `main.pdf` md5 6114672a713f11c49aadda7486ed0610 (as audited in round 0);
    after revision round 1: `main.tex` md5 aba2aa4bd3b6ea1a66c7fa940ac659ae, `main.pdf` md5 e95bae7ceb16eabff4740b2a3ef47de8.
    after revision round 2 (current): `main.tex` md5 8f263385c5f2b1875d5c1440cdff60f3, `main.pdf` md5 2adcfa13416916c9d22d4ef5c0bfd26b.
- Revision of the previous version (14 pp., "Positive sparse operators and matrix weights: linear bounds for balanced weights and the
  failure of transference", `main.tex` md5 903250b830d913728daba8e6ace1ced0, `main.pdf` md5 64c47b5e2afd4f26a1e14f69d05052b9), made
  after constructor B was verified:
  - New title, abstract and introduction (§1.2 with [BYY] and DP26 §4, §1.3 with Theorems 1–4, §1.4 credits and novelty).
  - New §4 (Theorem 1, with complete proofs and explicit constants), §5 (Theorem 2, conditional), Remark 6.5, §9.1 with Table 1,
    and §10 (open problems, rewritten).
  - Old §§4–8 are now §§6–10, unchanged except for numbering and cross-references to the new sections, plus: one sentence in §7.1
    identifying the DPTV stopping tree with the tree of §4; the last sentence of Remark 8.9, which now speaks of N₂(Q) (the case
    d ≥ 3 being settled); new opening paragraph of §9 and one sentence at the end of §9.5. Old Theorems B and C are Theorems 3 and 4.
  - `code/dp3_checks.py` added. `code/dptv_checks.py` only had its labels renumbered; its outputs are unchanged apart from the labels.
- Fixes of hostile audit B applied:
  - **F1.** The paper does not cite NOTE.md. It says that Theorem 1 answers the question for d ≥ 3 in the dyadic formulation and that
    d = 2 stays open (§1.3, Problem 10.1).
  - **F2 (credit and novelty, §1.4).**
    - DP26 §4: the weight W_N, the test functions, the trace formula (4.2) and [W_N] ≤ C₀N. DP26 itself takes the quadratic test vector
      from [BYY, proof of Proposition 2.9].
    - The paper's own contribution is stated as the variance observation (Lemma 4.1, Proposition 4.2) plus the explicit constants.
    - [BYY] Theorem 1.1 is cited as the classical lower bound, obtained with unipotent weights E^T D E of the same kind.
    - Cruz-Uribe's survey [CU, §4] is quoted ("This bound is also the best possible for sparse operators: see Treil and Volberg"),
      with [CU, §2] for the meaning of "sparse operators" (the L_S). The correction is neutral: [TV, Theorem 2.4] concerns the
      weight-dependent operator of §1.2.
    - For sparse integral operators with matrix kernels (the form to which NPTV §5 reduces Calderón–Zygmund operators), the
      sharpness of 3/2 follows from DPTV plus the NPTV domination; Theorem 1 concerns L_S, where that derivation is not available.
    - Novelty: "new as far as we can tell" (Theorems 1 and 2, and as before Theorems 3 and 4).
- Written from `targets/sparse-matrix-weights/`: `NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`,
  `constructor_B.md` (the version present at the time of writing, 45391 bytes), `audit_hostile_B.md`, `blind_reconstruction_B.md` and
  `AUDIT.md`.
  - Fixes of the first round (still in force): F1 (index sets: Theorem 4 over S′_<, the max form over S_<, Remark 8.6), F2 (Lemma 8.3:
    Hypothesis (H) forces N ≥ c₀Q), F3 (index sets in the numerics, §9.2–§9.4).
  - Citation numbers corrected with respect to the notes: NPTV Lemma 4.3 (not 4.4), NPTV Remark 4.4 (not 4.5) and IKP
    Proposition 4.7 (not 4.8).
- Not claimed or not used:
  - Blind reconstruction A's direct lower bound ‖R‖ ≥ 0.03Q^{3/2}, by testing on W^{−1}a₀. It was not checked by the hostile audit, so
    Theorem 4 stays conditional; Problem 10.3 asks for it, and Table 3 reports it as numerical evidence only.
  - The upper bound ‖R‖ ≲ Q^{3/2} from constructor A's notes. It would need a dyadic version of NPTV Lemma 5.6 that was not verified.
  - Blind reconstruction B's constants (c = 1/11288 for Q ≥ 96, [W]^{dy} ≤ 48N). The paper uses constructor B's constants, which hostile
    audit B re-derived (0.0215 for Q ≥ 1564, [W_N] ≤ τ_N ≤ 3.9N for N ≥ 400; doubled to 0.043 in revision round 1 by
    paper audit 2's observation (N+1)(2N+7) ≥ 2N(N+2), i.e. Λ_N ≥ N^{3/2}/3).
  - Hostile audit B's numerics on adaptive biases for d = 2 (the feedback rule a = min(1/4, 16/z)).
  - The route to the classical characteristic via the weights of [BYY] ("plausible but unchecked" in hostile audit B). It appears
    only as a question after Problem 10.2.

## Contents and status of the results
Numbering is as in the compiled paper. "VERIFIED" refers to `AUDIT.md`; "hostile" means the hostile audit only. "BEYOND" means beyond
the verified list: these items need a blind check by the paper audits. The items are numbered in the next section.

| Item | Statement | Status |
|---|---|---|
| §1.1, Question 1.1 | Verbatim quote of NPTV §6, item (i); N_d(Q) ≤ C_dQ^α with α < 3/2; dyadic setting quoted from NPTV §5.2 | from the source (lines 2052 and 1661) |
| §1.2 | Known results: BW Thm 1.4, IKP Prop. 4.7, NPTV Lemmas 5.6, 5.7 with Remark 4.4, NPTV §6(ii), TV Thm 2.4, DPTV Thm 1.1 and Lemma 5.1, DP Thms 1–2 and §4, BYY Thm 1.1 and §2.3, BCTW Thm 4.1 and the quote after Example 2.2 | checked against the sources; TV checked by paper audit 2 (see References). The BYY description is item 23 |
| §1.4 | Credits and novelty; the survey quote and its correction; sparse integral operators via DPTV + NPTV | hostile audit B (F2); the wording is item 23 |
| Lemmas 2.1–2.3, (2.3) | DPTV Lemmas 3.1–3.2 (V_I ≥ W_I^{−1}; equivalent forms of the A₂ bound; V_IW_IV_I ≤ QV_I); NPTV Lemma 4.3 ([v_e] ≤ Q); NPTV Lemma 4.1 (Σ_{S(J)} u(I) ≤ 4η^{−1}Q u(J)) | standard, cited; proofs included |
| Prop. 3.1 | Gram identity ‖L_S‖²_W = ρ(G_WG_V); invariance under W ↦ V and W ↦ A*WA | PARTLY KNOWN (elementary); hostile (1) VALID |
| Remark 3.2 | General form ‖T‖²_W = ρ(G^b_W G^a_V) for T = Σ b_k∫a_k f; ‖E_I‖²_W = ρ(W_IV_I) ≤ [W] | elementary; general form BEYOND (item 7) |
| Thm 3.3 | BCTW Thm 4.1 specialized to f ↦ L_S(U₁f) | cited; the specialization VERIFIED (blind A Claim 1, hostile (2)) |
| Thm 3.4 | max{𝔗,𝔗*} − Q^{1/2} ≤ ‖L_S‖_W ≤ (C(d)^{1/2}+3/2)(𝔗+𝔗*) + (2C(d)^{1/2}+1)Q^{1/2} | upper bound VERIFIED in substance; PARTLY KNOWN (BCTW §§4.2–4.3). BEYOND: lower bound, constants (item 4) |
| Lemma 3.5, Cor. 3.6 | ‖F_Je‖² = diagonal + 2X_J(e), diagonal ≤ 4η^{−1}Q²v_e(J); two-sided comparison of N_d and 𝒳_d | hostile (2) VALID; PARTLY KNOWN (DPTV §5). BEYOND: two-sided form, constants (item 5) |
| Remark 3.7 | 𝒳_d(Q) ≤ 64Q³, recovering N_d(Q) ≲ Q^{3/2} | BEYOND (item 6) |
| Lemma 4.1 | Unipotent weights W = E(−b)^T D(p) E(−b); f = Ve₁, g = We₃; ⟨f⟩_I·⟨g⟩_I = ⟨p⟩_I⟨pb²⟩_I − ⟨pb⟩_I² ≥ 0 | VERIFIED (hostile B (1), blind B) |
| Prop. 4.2 | ‖L_S‖_W ≥ p(R)^{−1} Σ_{I∈S(R)} \|I\|(⟨p⟩_I⟨pb²⟩_I − ⟨pb⟩_I²) for every R ∈ D | VERIFIED for R = I⁰; general R BEYOND (item 13) |
| Def. 4.3, facts (a)–(c) | DP26 §4 weight W_N on the tree I_j (N ≥ 2, c = N^{−1/2}); 3·2^N − 2 terminal intervals; every dyadic J is active, a half of an active interval, or inside a terminal interval | from DP26 §4; VERIFIED (hostile B, blind B); written proofs of (a)–(c) BEYOND (item 14) |
| Lemma 4.4 | Closed forms of ⟨p⟩_I, ⟨p^{−1}⟩_I, ⟨pu²⟩_I, ⟨u²⟩_I; ∫_K pη_K = 0; ⟨pu⁴⟩_I ≤ 12·4^{−j}⟨p⟩_I | VERIFIED (hostile B); the written proof of (5) BEYOND (item 14) |
| (4.2), (4.3) | Trace formula (from DP26 §4) and its centered average | VERIFIED (hostile B, blind B) |
| Lemma 4.5 | ‖W_J^{1/2}V_J^{1/2}‖² ≤ τ_N for every dyadic J; τ_N ≤ 11N/3 + 10√N/3 + 24; [W_N] ≤ 3.9N for N ≥ 400 | VERIFIED (hostile B re-derived the four bounds and the numerical form); the written halves case BEYOND (item 15) |
| Thm 4.6 | (1) I is ½-sparse; (2) = Lemma 4.5; (3) ‖L_I‖_{W_N} ≥ Λ_N ≥ N^{3/2}/3, Λ_N = ⅓N^{3/2}(1+O(1/N)); (4) N_d(Q) ≥ 0.043Q^{3/2} for Q ≥ 1564 and d ≥ 3 (revision round 1; was N^{3/2}/6 and 0.0215) | VERIFIED (hostile B (1): VALID WITH FIXES, wording only; blind B VALID); NEW as far as we can tell. BEYOND: the asymptotics of Λ_N and N_d(Q) ≥ 1.6·10⁻⁵Q^{3/2} for all Q ≥ 1 (item 16) |
| Remark 4.7 | Numerical sizes: [W_N]/N decreases to 2.13 at N = 65536; ‖L_I‖ ≈ 0.14[W_N]^{3/2} for N ≤ 10 | numerical (§9.1, `code/dp3_checks.py`) |
| Remark 4.8 | Classical characteristic: [W_N]_{A₂} ≥ 2^{N−2}, via J = [½ − 4^{−N}, ½ + 4^{−N}) | hostile B (formulation: "classical [W] ≥ 2^{N−2}"); the written proof BEYOND (item 17) |
| Cor. 4.9 | 𝔗(I,W_N) ≥ Λ_N; 2X_{I⁰}(e₁) ≥ (Λ_N² − 8[W_N]²)v_{e₁}(I⁰); X ≥ (N³/18 − 61N²)v for N ≥ 400; 𝒳_d(Q) ≥ 4·10⁻⁴Q³ for Q ≥ 10⁴ (revision round 1); 𝒳_d ≍ Q³ | hostile B (side claims of constructor B's Cor. 3.1 VALID); constants BEYOND (item 18) |
| Remark 4.10 | For d ≥ 3 the sum form of NPTV Lemma 5.7 does not extend to all ½-sparse families, and the product form of NPTV Lemma 5.6 is sharp up to a constant depending on d | hostile B ("the sum form fails"); the product-form sentence and the dyadic A_∞ ≤ 4[W] BEYOND (item 19) |
| Hypothesis (DP) | DP26 Lemma 10: random signs ω_k, a_k ∈ [0,¼] predictable, Z_{k+1} = (Z_k + a_k)(1 + ω_{k+1}a_k)^{1/2}, E Z_N² ≥ c_*N log N | input from DP26; not reproved; everything using it is marked conditional. The restatement is item 22 |
| Def. 5.1, (5.1) | DP26 §3.1 weight (s = 1 − 1/N, masses, p_I = (2s)^j, q_I = (2s)^jΘ_I, X_I = Θ_I^{−1/2}) | from DP26 §3.1; written form BEYOND (item 22) |
| Lemma 5.2 | [W] ≤ 160N for every choice of the a_k (the upper bound of DP26 Lemma 11, explicit) | hostile B re-checked DP26 Lemma 11 (with an unspecified C₀); the constant 160 and this proof BEYOND (item 20) |
| Thm 5.3 | Under Hypothesis (DP): ‖L_I‖_W ≥ (c_*/14)^{1/2}N(log N)^{1/2} if c_* log N ≥ 36; N₂(Q) ≥ cQ(log Q)^{1/2} with c = (c_*/28)^{1/2}/320 for Q ≥ Q₀ | VERIFIED as a conditional result (hostile B (2): "VALID, conditional" on DP26 Lemma 10); NEW as far as we can tell. BEYOND: this write-up and the constants (item 21) |
| Thm 3 = Thm 6.1 | Under (1.1) with γ: 𝔗, 𝔗* ≤ κQ with κ = 2η^{−1/2}(1+2γ(η^{−1}−1))^{1/2}, and ‖L_S‖_W ≤ K_d(η,γ)Q; ≤ 155(1+γ)^{1/2}Q for d = 2, η = ½; < 181Q for γ = 1 | VERIFIED (blind A: 155√(1+C)Q; hostile (3)); NEW as far as we can tell. BEYOND: general η and d, and the value 181 (item 3) |
| Cor. 6.2, 6.3 | Commuting averages; balanced averages W_IV_I = λ_I Id; both give γ = 1 | VERIFIED (blind A, hostile (3)) |
| Cor. 6.4 | Scalar weights: ‖L_S‖_{L²(w)} ≤ K₁(½,1)[w] < 55[w] | linear bound classical; the constant (< 54.7) BEYOND (item 3) |
| Remark 6.5 | On (W_N, I), (1.1) fails for every γ < Λ_N²/(16[W_N]²) − ½; this threshold is ≥ N/2191 − ½ ≥ [W_N]/8545 − ½ for N ≥ 400 (revision round 1) | hostile B ("the (H_C) constant is ≳ Q"); the constants BEYOND (item 19) |
| §7.1, Lemma 7.1 | DPTV construction (7.1)–(7.3) and martingale identities (7.4); α_nβ^#_n = Q, α̃_nβ̃^#_n = s_nQ, 1−q² ≤ s_n ≤ 1, 1 ≤ 2s_n − 1/r ≤ 2 | from DPTV §§4.3–4.5 (formulas cited); the written re-derivation BEYOND (item 2) |
| Def. 7.2, (7.5) | Truncated weight W_{Q,δ₀,N}: leaf weights (1±μ)w, μ = (1−1/λ)^{1/2}; identification with the proof of DPTV Lemma 3.4 | from DPTV; written form BEYOND (item 2) |
| Prop. 7.3, Cor. 7.4 | Balance on **every** dyadic J: λ_J ∈ {Q, s_nQ, 2s_n − 1/r, 1}; [W] = Q exactly; ‖L_F‖_W ≤ 181Q for every finite ½-sparse F | BEYOND (item 1; the first hostile audit's recommended strengthening); full proof; confirmed numerically (§9.2) |
| Lemma 8.1 | Π_A = ½(L_{A+} − L_{A−} + R^{−+}_A − R^{+−}_A) | elementary; hostile (4) |
| Lemma 8.2 | A, A_± ⊂ S^{(N)} are ½-sparse; kernels of R^{∓±} ≤ 2 × kernel of L_A; ‖R^{∓±}_A‖_{L²(w)} ≤ 110[w] | sparseness and kernel bound VERIFIED (blind A Claim 2, hostile (4)); 110 and A_± BEYOND (item 8) |
| Lemma 8.3 | ‖Π_A‖_W ≤ [W]^{1/2} for disjoint A; Hypothesis (H) forces N ≥ c₀Q | BEYOND (item 7) |
| Lemmas 8.4–8.5 | Map σ, W∘σ = UWU; ‖R^{−+}_A‖ = ‖R^{+−}_A‖ for σ-invariant A ⊂ gen < N, so for S′_< | VERIFIED in substance (first hostile audit, F1); this written proof BEYOND (item 9); confirmed numerically |
| Remark 8.6 | The symmetry fails over S_< (19.63 vs 10.67 at Q = 50, N = 3, δ₀ = 0.01; 18.16 vs 8.69 at Q = 50, N = 2, q = 0.3) | numerical (`code/dptv_checks.py`) |
| Hypothesis (H) | ‖Π_{S_<}‖_W ≥ c₀Q^{3/2} for suitable δ₀, N and all Q ≥ Q₀ | input from DPTV Lemma 5.1; not reproved; everything using it is marked conditional |
| Thm 4 = Thm 8.7 | (a) sparseness, \|R^{∓±}f\| ≤ 2L\|f\|, 110[w]; (b) ‖L_A‖, ‖L_{A±}‖, ‖L_F‖ ≤ 181Q; (c) ‖R^{−+}_{S′<}‖ = ‖R^{+−}_{S′<}‖; (d) under (H): max form over S_< and ‖R^{−+}_{S′<}‖ ≥ c₀Q^{3/2} − 181Q − Q^{1/2} | VERIFIED conditional on DPTV Lemma 5.1; NEW as far as we can tell. BEYOND: the max form, the constants, (b) for all F (item 10) |
| Cor. 8.8 | Under (H), for Q ≥ Q₁ = max{Q₀, (724/c₀)²}: ‖R‖_W ≥ ½c₀Q^{3/2}, ratio ≥ (c₀/362)Q^{1/2} | VERIFIED conditional; constants BEYOND (item 11) |
| Remark 8.9 | Pointwise domination does not transfer matrix-weighted bounds (under (H)); the DPTV weights are not counterexamples for L_S (unconditional) | interpretation; the last sentence BEYOND (item 12) |
| §9 | Numerics | evidence only. §9.1 and §9.2 are reproducible with `code/dp3_checks.py` and `code/dptv_checks.py`. §§9.3–9.6 are taken from `constructor_A.md` and the first hostile audit; that code is not included |
| §10 | Problems 10.1 (d = 2), 10.2 (classical characteristic), 10.3 (unconditional Theorem 4) | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
Items 1–12 are those of the previous version, renumbered. Items 13–23 are new.

1. Proposition 7.3 and Corollary 7.4: the truncated DPTV weight is balanced on every dyadic interval, with
   λ_J ∈ {Q, s_nQ, 2s_n − 1/r, 1}. Hence [W] = Q exactly, and ‖L_F‖_W ≤ K₂(η,1)Q (≤ 181Q for η = ½) for every finite η-sparse
   family F.
2. Lemma 7.1, (7.4), (7.5) and Definition 7.2 as written:
   - the re-derivation of DPTV's parameter identities, namely s_n = (1−q²)(1−q²x²)/(1−q²x)², the bounds 1−q² ≤ s_n ≤ 1 and
     1 ≤ 2s_n − 1/r ≤ 2, and the growth α_{n+1}/β_{n+1} > α_n/β_n;
   - the martingale identities;
   - the leaf weights (1±μ)w and their identification with the proof of DPTV Lemma 3.4.
3. Theorem 6.1 for general η ∈ (0,1] and general d: the formulas for κ(η,γ) and K_d(η,γ), with the evaluations
   - K₂(½,γ) ≤ 155(1+γ)^{1/2} (blind A verified 155√(1+C) for d = 2, η = ½);
   - K₂(½,1) < 181;
   - K₁(½,1) < 54.7 (Corollary 6.4).
4. Theorem 3.4:
   - the lower bound max{𝔗,𝔗*} − Q^{1/2} ≤ ‖L_S‖_W, via (3.1) and the duality ‖L_S‖_V = ‖L_S‖_W;
   - the explicit upper-bound constants;
   - the write-up of the BCTW specialization (the D^U_J = Δ^U_J identification and the ℤ-filtration sentence).
5. Corollary 3.6 in two-sided form: 𝒳_d(Q) ≤ ½(N_d(Q)+Q^{1/2})², and the equivalence N_d = O(Q^α) ⟺ 𝒳_d = O(Q^{2α}) for α ≥ 1.
6. Remark 3.7: 𝒳_d(Q) ≤ 64Q³.
7. Remark 3.2 (general Gram formula) and Lemma 8.3: ‖Π_A‖_W ≤ [W]^{1/2} for pairwise disjoint A, and the consequence that
   Hypothesis (H) forces N ≥ c₀Q.
8. Lemma 8.2: the sparseness of A_± (E_{I+} = I_{+−}, E_{I−} = I_{−−}) and the scalar bound ‖R^{∓±}_A‖_{L²(w)} ≤ 110[w].
9. Lemmas 8.4–8.5 as written:
   - the word addressing and the map σ (terminal leaves (I_ε)_{ε′−} → (I_{−ε})_{(−ε′)−}, generation-N leaves I_ε → I_{−ε});
   - σ(I_±) = σ(I)_∓, the frames (Ua, −Ub) and W∘σ = UWU;
   - the conjugation proof of ‖R^{−+}_A‖ = ‖R^{+−}_A‖ for σ-invariant A ⊂ ⋃_{n<N} S_n.
10. Theorem 8.7:
    - (b) for the families A_± and for all ½-sparse F (through item 1);
    - the max form over S_< in (d);
    - the bound over S′_< with −181Q − Q^{1/2};
    - the summary constant 182Q in Theorem 4.
11. Corollary 8.8: Q₁ = max{Q₀, (724/c₀)²}, ‖R‖_W ≥ ½c₀Q^{3/2}, and the ratio bound (c₀/362)Q^{1/2}.
12. Remark 8.9, last sentence: under (H), no argument that bounds all positive operators with kernel ≤ C·(kernel of a sparse operator)
    can give N₂(Q) = O(Q^α) with α < 3/2.
13. Proposition 4.2 for a general R ∈ D (the terms with I ⊋ R are dropped because they are nonnegative by Lemma 4.1). The paper
    uses only R = I⁰, which is the verified case.
14. Definition 4.3, facts (a)–(c), and Lemma 4.4 as written. The statements are those verified for constructor B; the written proofs
    are new, in particular:
    - fact (c) (every dyadic interval is active, a half of an active interval, or inside a terminal interval), on which Lemmas 4.5
      and 5.2 rely;
    - the proof of Lemma 4.4(5), ⟨pu⁴⟩_I ≤ 12·4^{−j}⟨p⟩_I: under p dx/p(I) and conditionally on the depth τ, the signs ε_0, …, ε_τ
      are independent and symmetric, and E(Σa_iε_i)⁴ ≤ 3(Σa_i²)².
15. Lemma 4.5, halves case as written: ⟨p⁻¹⟩_J ≤ 3/(4c2^j), ⟨pu²⟩_J ≤ cM/2, ⟨u²⟩_J ≤ 2^{−j}/3, ⟨pu⁴⟩_J ≤ (3/2)c2^{−j}(1+M), and the
    comparison with τ_N (2 + 4N ≤ 14 + 10N and ¾(N+2) − ⅔(N+2) ≤ 3(N+2)²/N − 3(N+2)²/(4N)); the monotonicity in M of the active
    bound.
16. Theorem 4.6:
    - (3) the asymptotics Λ_N = ⅓N^{3/2}(1 + O(N⁻¹)), via Σ_N = N³/6 + N² + 11N/6 − θ_N with 0 < θ_N < 2;
    - (4) N_d(Q) ≥ 1.6·10⁻⁵Q^{3/2} for all Q ≥ 1 (from N_d(Q) ≥ 1 for Q < 1564), hence cQ^{3/2} ≤ N_d(Q) ≤ C_dQ^{3/2} for all Q ≥ 1
      in Theorem 1.
17. Remark 4.8: [W_N]_{A₂} ≥ 2^{N−2}, with the explicit interval J = [½ − 4^{−N}, ½ + 4^{−N}) (⟨p⟩_J⟨p⁻¹⟩_J = ¼(2^N+1)(2^{−N}+1)) and
    ‖W_J^{1/2}V_J^{1/2}‖² ≥ ⟨p⟩_J⟨p⁻¹⟩_J from the proof of Lemma 2.2, since p = v_{e₁}.
18. Corollary 4.9: 𝔗(I,W_N) ≥ ‖F_{I⁰}e₁‖_{L²(W_N)}/‖1_{I⁰}e₁‖_{L²(V_N)} ≥ Λ_N; 2X_{I⁰}(e₁; I, W_N) ≥ (Λ_N² − 8[W_N]²)v_{e₁}(I⁰);
    X ≥ (N³/18 − 61N²)v_{e₁}(I⁰) for N ≥ 400; 𝒳_d(Q) ≥ 4·10⁻⁴Q³ for Q ≥ 10⁴ (revision round 1); with Remark 3.7, 𝒳_d(Q) ≍ Q³ for large Q.
19. Remark 4.10 and Remark 6.5:
    - Remark 4.10: in the one-weight case the A_∞ characteristics of W and W⁻¹ are at most 4[W] also in the dyadic setting
      (NPTV Remark 4.4), so for d ≥ 3 the sum form of NPTV Lemma 5.7 does not extend to all ½-sparse families, and the product form
      of NPTV Lemma 5.6 is sharp up to a constant depending on d;
    - Remark 6.5: (1.1) fails on (W_N, I) for every γ < Λ_N²/(16[W_N]²) − ½ (from 𝔗 ≤ (8(1+2γ))^{1/2}[W_N] in the proof of
      Theorem 6.1), and the threshold is ≥ N/2191 − ½ ≥ [W_N]/8545 − ½ for N ≥ 400 (revision round 1).
20. Lemma 5.2: [W] ≤ 160N for the weights of Definition 5.1 and every choice of the a_k ∈ [0,¼]. The proof uses
    tr W(x)V(y) = p(y)/p(x) + q(x)/q(y) + q(x)p(y)(b(x) − b(y))², the growth factors 3/2, 9/8 and κ = 3√3/4 of (5.1),
    |u| ≤ 4.35√N/d_I, tr(W_IV_I) < 39.1N on active intervals and < 157N on their halves, and fact (c).
21. Theorem 5.3 as written (conditional on Hypothesis (DP)):
    - Step 1: ‖L_I f‖² ≥ ∫_F q(L_I(pb) − bL_Ip)² for f = Ve₁, ‖f‖_{L²(W)} = 1;
    - Step 2: on F, L_I(pb) − bL_Ip = −√N Σ_i γ_iX_{K_i}ω_{i+1} with 1 ≤ γ_i ≤ 3;
    - Step 3: the change of measure P_a = Θ_N P and ‖L_I f‖² ≥ s^N N E_P[Θ_N Y²];
    - Step 4: the split Y = Y₁ + Y₂ (drift and martingale), E_{P_a}Y₂² ≤ 9N and E_{P_a}Y₁² ≥ E_P Z_N² ≥ c_*N log N;
    - Step 5: the constants (c_*/14)^{1/2} (under c_* log N ≥ 36), c = (c_*/28)^{1/2}/320 and Q₀ = max{320², 160(N₀+1)}.
22. Definition 5.1 and Hypothesis (DP) as written: the identification of the weight with DP26 §3.1, and the restatement of DP26 Lemma 10
    (the process Z_{k+1} = (Z_k + a_k)(1 + ω_{k+1}a_k)^{1/2}, a_k ∈ [0,¼] a function of ω_1, …, ω_k, E Z_N² ≥ c_*N log N). To be checked
    against DP26.
23. The literature statements of §1.2 and §1.4:
    - [BYY, Theorem 1.1]: for non-degenerate convolution Calderón–Zygmund operators on ℝⁿ and p ∈ (1,∞), the supremum of the L^p(W)
      norms over m×m weights with classical A_p characteristic ≤ t is ≥ ct^{1+1/(p(p−1))}, for m ≥ 3, and for m ≥ 2 if the odd part of the
      kernel is non-degenerate; weights E^T D E [BYY, §2.3]; DP26 takes its quadratic test vector from [BYY, proof of Proposition 2.9];
    - the quote from [CU, §4] and the reading of [CU, §2] (sparse operators are the L_S);
    - [TV, Theorem 2.4] concerns the weight-dependent operator f ↦ Σ⟨W⁻¹⟩_I⟨Wf⟩_I 1_{E_I}; this comes from `NOTE.md` and hostile
      audit B, without access to the article (see References);
    - for sparse integral operators with matrix kernels ‖K_I‖ ≤ |I|⁻¹, the sharpness of 3/2 can be derived from the DPTV lower bound
      for the Hilbert transform and the NPTV domination (stated without proof; "folklore" in hostile audit B).

## References
Ten items.
- Bibliographic data checked on Crossref (DOIs): [BCTW] TAMS 371 (2019), no. 9, 6213–6240; [BW] JMAA 435 (2016), no. 1, 229–243;
  [CT] IMRN 2019, no. 11, 3301–3312; [IKP] J. Lond. Math. Soc. (2) 96 (2017), no. 1, 243–270; [NPTV] Adv. Math. 318 (2017), 279–306;
  [TV] Adv. Nonlinear Stud. 25 (2025), no. 2, 285–297.
- Preprints (titles and authors checked against the arXiv TeX sources): [BYY] F. Bu, D. Yang and W. Yuan, arXiv:2609.33560 (2026);
  [CU] D. Cruz-Uribe, arXiv:2508.13352 (2025); [DP] K. Domelevo and S. Petermichl, arXiv:2611.29784 (2026, unrefereed);
  [DPTV] arXiv:2402.06961 (2024).
- Content checked against sources kept in /tmp (arXiv TeX or PDF, not in the repository), and against `data/src/P114/main.tex`:
  - [NPTV]:
    - §6, item (i) (line 2052, p. 22) and item (ii) (lines 2054–2056); §5.2 (line 1661, the dyadic setting);
    - Lemma 4.1, Lemma 4.3 (`l:vec-sc-A_2`) and Remark 4.4;
    - Lemma 5.6 (`l:L-sc`), and Lemma 5.7 (`l:L-sc-simple`, with "simple" = at most one S-child);
    - Theorem 1.1 and §2.1.
  - [DPTV] arXiv:2402.06961:
    - Theorem 1.1, Lemmas 3.1, 3.2 and 3.4;
    - §§4.3–4.5 with (4.5)–(4.10), §4.5.1 (the stopping tree) and the end of §4.5.2 (the quoted "finitely many terms");
    - Lemma 5.1 and §5.
    - The misprint in (4.15) noted in the notes is not used.
  - [BCTW] arXiv:1611.06667 (the Introduction is §0):
    - Example 1.2, and §2.1.1 with the remark after Example 2.2 (the quoted "we suspect that this is not true");
    - Definition 2.6, §3.1 and Lemma 3.6;
    - Theorem 4.1 and §§4.2–4.3 (Lemma 4.4, Theorem 4.5 and the discussion before it; cited as §§4.2–4.3 since revision round 1);
    - Theorem 5.5 and the remark after it (C(d) = e·d³(d+1)², from [CT]).
  - [DP] arXiv:2611.29784: Theorems 1 and 2; §3 and §3.1 (the 2×2 weight and the proof of the lower bound); Lemma 10 (`lem:binary`,
    Hypothesis (DP)); Lemma 11 (`lem:exampleQ`, N/8 ≤ [W] ≤ C₀N); §4 (the 3×3 weight, the test functions, the trace formula and
    [W] ≲ N). The source contains an assistance disclosure, which is not mentioned in the paper.
  - [BYY] arXiv:2609.33560: Theorem 1.1, §§2.2–2.3 (Cantor-type functions, weights E^T D E) and the proof of Proposition 2.9.
  - [CU] arXiv:2508.13352: §2 (definition of sparse operators) and §4 (the quoted sentence, citing Treil and Volberg).
  - [BW] Theorem 1.4 (arXiv numbering) and [IKP] Proposition 4.7: checked in the arXiv versions.
- [TV]: the article could not be downloaded (no arXiv version, and the publisher PDF could not be fetched). Its Theorem 2.4 (lower bound
  cQ^{3/2} for f ↦ Σ⟨W^{−1}⟩_I⟨Wf⟩_I 1_{E_I}) and the §4 example are cited from `NOTE.md` and `problem.tex`; the statement that
  Theorem 2.4 concerns this weight-dependent operator, and not L_S, is also that of hostile audit B. **Checked by paper audit 2**, which read
  the full text: Theorem 2.4 gives cQ^{3/2} over 2×2 weights with dyadic characteristic ≤ Q for this operator (E_I ⊂ I, |E_I| = ½|I|), and
  §4 is the self-similar chain construction; bibliographic data also confirmed by paper audit 1 (Crossref).

## Reproducibility (`code/`)
Both scripts use numpy only and are single-threaded. All checks pass.

`code/dp3_checks.py` (`python3 dp3_checks.py all`, about 10 s; modes `brute`, `char`, `norm`, `constants`). Output:
`code/out_dp3_checks.txt`. It checks, for the weights W_N of §4:
- brute force on the 4^N cells for 2 ≤ N ≤ 7: the closed forms of Lemma 4.4 (rounding errors ≤ 1.8·10⁻¹⁵), ⟨p(b − B_I)⟩_I = 0, (4.3) on
  active intervals and halves (relative error ≤ 1.9·10⁻¹¹), the bounds of the proof of Lemma 4.5 (ratios ≤ 0.80), [W_N] over all dyadic
  intervals (attained at I⁰), the pairing of Proposition 4.2 = Λ_N p(I⁰) to twelve digits, and ⟨p⟩_J⟨p⁻¹⟩_J ≥ 2^{N−2} (Remark 4.8);
- [W_N] for N ≤ 65536 from an exact recursion for the averages over active intervals and halves (matching the brute force to ten
  digits for N ≤ 7), τ_N and Λ_N (Table 1);
- ‖L_I‖_{W_N} from the Gram formula (Proposition 3.1) for N = 2, 4, …, 10, and densely on cells for N ≤ 4;
- the numerical inequalities of Lemma 4.5 (numerical form) and Theorem 4.6(4): max (τ_N − 11N/3 − 10√N/3) = 23.72 over
  2 ≤ N ≤ 2·10⁶, max_{N≥400} τ_N/N = 3.870, min Λ_N/(N^{3/2}/3) = 1.0013 over N ≤ 3000, and min (N^{3/2}/3)/Q^{3/2} = 0.04312 over a
  grid in [1564, 10⁹] with N = ⌊Q/3.9⌋. The proof of Theorem 4.6 does not use these computations.

`code/dptv_checks.py` (`python3 dptv_checks.py Q N q E0` with E0 = α₀/β₀; about 5 s for N = 3 and 0.2 s for N = 2). Outputs are stored
as `code/out_Q50_N3_q0.1_E100.txt` (the DPTV parameters q = 1/10, δ₀ = 0.01), `code/out_Q50_N2_q0.3_E1.txt` and
`code/out_Q1000_N3_q0.45_E4.txt`. The script builds W_{Q,δ₀,N} on the 2^{2N+3} dyadic cells and checks:
- [W] = Q over all dyadic intervals (to 9 decimals) and the balance of Proposition 7.3 (relative error ≤ 6·10⁻¹⁴);
- W∘σ = UWU (Lemma 8.4(3)), exactly in floating point;
- dense norms against the Gram formula (Proposition 3.1, Remark 3.2) for L_A, L_{A±}, R^{∓±}_A and Π_A with
  A ∈ {S^{(N)}, S_<, S′_<}, with relative error ≤ 8·10⁻¹³;
- the identity of Lemma 8.1 (exact) and the kernel bound of Lemma 8.2;
- ‖Π_{S_N}‖_W = Q^{1/2} (Lemma 8.3);
- ‖R^{−+}‖ = ‖R^{+−}‖ over S′_< (Lemma 8.5), and the asymmetry over S_< (Remark 8.6).

## Coordinator's note (2026-12-07 03:53 PT) — resolved
The deferral is resolved: constructor B was verified (AUDIT.md, 04:25 PT), and this version incorporates it (Theorems 1 and 2, §§4–5,
§10) with fixes F1–F2 of hostile audit B. Still to check in the audits: the Treil–Volberg 2025 citation, taken from `NOTE.md` without
access to the paper (item 23 and References).

## Status
**FINAL** (passed two independent paper audits; both auditors PASS in round 2 on main.tex md5 8f263385…, main.pdf md5 2adcfa13…,
23 pp.).
- Current files: `main.tex` md5 8f263385c5f2b1875d5c1440cdff60f3 and `main.pdf` md5 2adcfa13416916c9d22d4ef5c0bfd26b (23 pp.), plus
  `STATUS.md`, `REVISIONS.md`, `code/` (`dp3_checks.py` with its output, updated in round 1; `dptv_checks.py` with three outputs) and
  `code_audit2/` (audit 2's independent 2×2 checks).
- Every required change of both audits is applied: audit 1 R1–R3 and audit 2 R1, RR-R1 (R3 = RR-R1); all optional changes too.
- Theorem 1: ‖L_S‖_W ≥ 0.043 Q^{3/2} for d ≥ 3, Q ≥ 1564 (dyadic characteristic); Theorem 2 conditional on [DP26, Lemma 10];
  Theorem 4 conditional on [DPTV, Lemma 5.1].

## Audits
- 2026-12-07 05:06 PT: paper audit 1 (bc-3729efd2…) and paper audit 2 (bc-d18b4f47…) launched (time box ~3 h). Blind checks of the statements beyond the
  verified list, derived before reading the paper's proofs: audit 1 items 1–12; audit 2 items 13–23.
- 2026-12-07 05:33 PT: paper audit 2 (bc-d18b4f47…, `AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS.** Items 13–23 all VALID, derived independently
  before reading the proofs (Theorem 5.3 valid as a result conditional on [DP26, Lemma 10] only); Theorem 4.6 and the other proofs (§§2–3, 6–8)
  checked line by line; both scripts rerun single-threaded with byte-identical output; own 2×2 code (`code_audit2/`) confirms Lemma 5.2 (worst
  [W]/N = 2.58 against the bound 160) and the identities of Steps 2–3 of Theorem 5.3; clean build, current PDF, exact metadata, author line and
  acknowledgment; every locator and quotation checked, including TV (read in full — the "not rechecked" note on TV is now obsolete).
  Required R1 (line 114): "[W_N] ≤ 3.9N" needs "for N ≥ 400" (false for N = 2: [W_2] = 10.09). Optional O1–O9 (main one O1:
  Λ_N ≥ N^{3/2}/3, which doubles the constant 0.0215). To be applied together with audit 1's requests.
- 2026-12-07 05:41 PT: paper audit 1 (bc-3729efd2…, `AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS.** Items 1–12 all VALID by independent derivation;
  Theorem 1 (= Theorem 4.6 with Lemmas 4.1–4.5), Theorems 3, 4, conditional Theorem 2 and all other proofs correct as written; code reruns
  byte-identical; clean build. Required R1 (BCTW §§4.2–4.3 instead of §4.3) and R2 (state the DPTV Lemma 5.1 input at l. 124 and l. 156);
  optional O1–O4. TV content not checkable by audit 1 (publisher block); checked by audit 2.
- 2026-12-07 05:41 PT: revision round 1 applied by the coordinator (all required and all optional changes of both audits; see
  `REVISIONS.md`); constant of Theorem 1 doubled to 0.043 (audit 2, O1); `code/dp3_checks.py` updated (two checks) and rerun: output
  differs from the previous one only in the three lines of those checks. Re-reviews by both auditors launched.
- 2026-12-07 05:50 PT: re-review by paper audit 2 (round 1): all changes of both audits verified (constants 0.043, Cor. 4.9, Remark 6.5,
  fact (b)); code rerun byte-identical; clean build; PDF matches source. **One remaining required change RR-R1** (l. 161): the
  parenthetical on vector-valued sparse operators must cite [CU, §4], not "the same section" (§2). Stale STATUS notes (file md5s,
  §1.2 row on TV, BCTW locator in References) fixed. RR-R1 to be applied after audit 1's re-review returns.
- 2026-12-07 05:52 PT: re-review by paper audit 1 (round 1): all changes verified; one remaining required change R3 = audit 2's RR-R1
  (l. 161, [CU, §4]). Round 2 applied (only l. 161 changed; clean build): `main.tex` md5 8f263385…, `main.pdf` md5 2adcfa13….
  Round-2 confirmations by both auditors launched.
- 2026-12-07 05:54 PT: round-2 checks: paper audit 2 PASS, paper audit 1 PASS (only l. 161 changed; clean rebuild; PDF matches source). Paper
  marked FINAL.

**Text change after the final version (16:31 PT, 22 December 2026).** Remark after Theorem 1: the lower bound holds for dyadic cubes in ℝ^N, too (the weight depends on the first coordinate only). The disclosure sentence has the current wording ("The proofs in this paper were generated using Grok Bot using Grok Build."). No theorem, proof or number changed; the new sentences were not read by the paper auditors. `main.tex` md5 a07c1a15e8b4cdc0c01d15e9ac717a74, `main.pdf` md5 547c2fc2af2e00c81cb72c2bf4a0b334; the md5 values elsewhere in this file belong to earlier versions.
