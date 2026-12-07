# Status — paper/sparse-matrix-weights

- Target: sparse-matrix-weights (N031; catalogue P114-Q2). The source is Nazarov, Petermichl, Treil and Volberg, *Convex body
  domination and weighted estimates with matrix weights*, Adv. Math. 318 (2017), 279–306 (arXiv:1701.01907).
  - The question is whether sup over ½-sparse S of ‖L_S ⊗ I_d‖_{L²(W)} ≲ [W]^α_{A₂} holds for some α < 3/2.
  - The authors' remark (§6 "Some remarks", item (i)) is quoted verbatim from `data/src/P114/main.tex`, line 2052 (p. 22 of the
    arXiv PDF). It is stated as Question 1.1.
- Answer, with the scope of `targets/sparse-matrix-weights/AUDIT.md` (coordinator's conclusion, 03:04 PT): **partial**.
  - **Linear bound under a condition on nested averages (Theorem B = Theorem 4.1).** This part is unconditional. It covers
    commuting averages, balanced averages (W_I V_I a multiple of the identity) and scalar weights.
  - **Failure of transference (Theorem C = Theorem 6.7 and Corollary 6.8).** This is *conditional on DPTV Lemma 5.1*, which the paper
    states as Hypothesis (H). On the truncated DPTV weight with [W] = Q:
    - R = R^{−+} over the stopping intervals of generations 1, …, N−1 satisfies |Rf| ≤ 2L|f| pointwise;
    - ‖R‖_W ≥ c₀Q^{3/2} − 182Q;
    - every ½-sparse operator has norm ≤ 181Q on this weight.
  - **Open:** Question 1.1 itself, for general 2×2 weights (via the cross term (X), Problem 8.1) and for d ≥ 3 (Problem 8.2). An
    unconditional Theorem C is also open (Problem 8.3).
  - The abstract, §1.3 ("We do not answer Question 1.1") and §8 all say this.
- Paper: `main.tex` / `main.pdf`, **14 pp.**, titled "Positive sparse operators and matrix weights: linear bounds for balanced weights and
  the failure of transference".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with Creator and
    Producer empty.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed
    (`latexmk -c`).
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection).
  - Files: `main.tex` md5 903250b830d913728daba8e6ace1ced0, `main.pdf` md5 64c47b5e2afd4f26a1e14f69d05052b9.
- Written from `targets/sparse-matrix-weights/`: `NOTE.md`, `constructor_A.md` (with the post-audit fixes at its end),
  `audit_hostile.md`, `blind_reconstruction.md` and `AUDIT.md`.
  - **Hostile fix F1 (index sets).** Theorem C is stated over S′_< = generations 1, …, N−1, where ‖R^{−+}‖ = ‖R^{+−}‖ holds
    (Lemma 6.5). Over S_< = generations 1, …, N, it gives only the max form (Theorem 6.7(d)). The failure of the symmetry over S_< is
    Remark 6.6.
  - **Fix F2 (truncation depth).** Lemma 6.3 shows that Hypothesis (H) forces N ≥ c₀Q.
  - **Fix F3 (index sets in the numerics).** These are stated explicitly in §7.
  - **Blind reconstruction.** The constant 155(1+γ)^{1/2} in Theorem B, and the index set for R: the DPTV stopping family, which is
    ½-sparse via the terminal grandchildren (Lemma 6.2).
  - **Hostile audit.**
    - The novelty labels (§1.4): Theorems B and C "new as far as we can tell"; the Gram identity and the testing reduction credited
      as elementary or partly known (BCTW §4.3, DPTV §5).
    - The optional sentence on BCTW's ℤ-indexed filtration, in the explanation after Theorem 3.3.
    - The recommended strengthening (Proposition 5.3), written with a complete proof.
    - DP26, added to §1.2 and §8.
    - The killer-duty numerics, in §7.4.
  - **Citation numbers corrected** with respect to the notes: NPTV Lemma 4.3 (not 4.4), NPTV Remark 4.4 (not 4.5) and IKP
    Proposition 4.7 (not 4.8).
- Not claimed:
  - The blind reconstruction's direct lower bound ‖R‖ ≥ 0.03Q^{3/2}, by testing on W^{−1}a₀. It was not checked by the hostile
    audit, so Theorem C stays conditional; the unconditional version is Problem 8.3, and Table 2 reports it as numerical evidence only.
  - The upper bound ‖R‖ ≲ Q^{3/2} from the constructor's notes. It would need a dyadic version of NPTV Lemma 5.6 that was not verified.
- Not used: `constructor_B.md`, an unaudited new attack that appeared in the target folder while this paper was being written.
  - It claims N_d(Q) ≍ Q^{3/2} for d ≥ 3 and N₂(Q) ≳ Q(log Q)^{1/2}, on Domelevo–Petermichl-type weights.
  - If it passes the protocol, the following need revision: Problems 8.1 (its second question) and 8.2; the sentence "The general
    question remains open"; §1.2; and the remark on (log Q)^{1/2} in §7.4.

## Contents and status of the results
Numbering is as in the compiled paper. "VERIFIED" refers to `AUDIT.md`; "hostile" means the hostile audit only. "BEYOND" means beyond
the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1, Question 1.1 | Verbatim quote of NPTV §6, item (i); the question N_d(Q) ≤ C_dQ^α with α < 3/2 | from the source (line 2052, p. 22) |
| §1.2 | Known results: BW Thm 1.4, IKP Prop. 4.7, NPTV Lemmas 5.6, 5.7 with Remark 4.4, NPTV §6(ii), TV Thm 2.4, DPTV Thm 1.1 and Lemma 5.1, DP Thms 1–2, BCTW Thm 4.1 and the quote after Example 2.2 | checked against the sources, except TV (see References) |
| Lemmas 2.1–2.3, (2.3) | DPTV Lemmas 3.1–3.2 (V_I ≥ W_I^{−1}; equivalent forms of the A₂ bound; V_IW_IV_I ≤ QV_I); NPTV Lemma 4.3 ([v_e] ≤ Q); NPTV Lemma 4.1 (Σ_{S(J)} u(I) ≤ 4η^{−1}Q u(J), by Jensen and Doob) | standard, cited; proofs included (used in the blind's proof of Claim 1) |
| Prop. 3.1 | Gram identity ‖L_S‖²_W = ρ(G_WG_V); invariance under W ↦ V and W ↦ A*WA | PARTLY KNOWN (elementary); hostile (1) VALID |
| Remark 3.2 | General form ‖T‖²_W = ρ(G^b_W G^a_V) for T = Σ b_k∫a_k f; ‖E_I‖²_W = ρ(W_IV_I) ≤ [W] | elementary; general form BEYOND (used for the numerics and in Lemma 6.3) |
| Thm 3.3 | BCTW Thm 4.1 specialized to f ↦ L_S(U₁f): bound (C(d)^{1/2}+½)(𝔗₁+𝔗₁*)+𝔗₂+𝔗₂*, C(d) = e·d³(d+1)² | cited; the specialization (complexity 0, radius 0, D^U_J = Δ^U_J classes, ℤ-filtration via BCTW Example 1.2) VERIFIED (blind Claim 1, hostile (2)) |
| Thm 3.4 | max{𝔗,𝔗*} − Q^{1/2} ≤ ‖L_S‖_W ≤ (C(d)^{1/2}+3/2)(𝔗+𝔗*) + (2C(d)^{1/2}+1)Q^{1/2} | upper bound VERIFIED in substance (hostile (2), blind); PARTLY KNOWN (BCTW §4.3). BEYOND: the lower bound and the explicit constants |
| Lemma 3.5, Cor. 3.6 | ‖F_Je‖² = diagonal + 2X_J(e), diagonal ≤ 4η^{−1}Q²v_e(J); 𝒳_d ≤ ½(N_d+Q^{1/2})², N_d ≤ (2C(d)^{1/2}+3)(8Q²+2𝒳_d)^{1/2} + (2C(d)^{1/2}+1)Q^{1/2}; N_d = O(Q^α) ⟺ 𝒳_d = O(Q^{2α}) | hostile (2) VALID ("only (X) can exceed Q²"); PARTLY KNOWN (DPTV §5 split). BEYOND: the two-sided form and the constants |
| Remark 3.7 | 𝒳_d(Q) ≤ 64Q³, recovering N_d(Q) ≲ Q^{3/2} | BEYOND |
| Thm B = Thm 4.1 | Under (1.1) with γ: 𝔗, 𝔗* ≤ κQ with κ = 2η^{−1/2}(1+2γ(η^{−1}−1))^{1/2}, and ‖L_S‖_W ≤ K_d(η,γ)Q; ≤ 155(1+γ)^{1/2}Q for d = 2, η = ½; < 181Q for γ = 1 | VERIFIED (blind: 155√(1+C)Q; hostile (3)); NEW as far as we can tell. BEYOND: general η and d, and the value 181 |
| Cor. 4.2, 4.3 | Commuting averages; balanced averages W_IV_I = λ_I Id; both give γ = 1 | VERIFIED (blind, hostile (3)) |
| Cor. 4.4 | Scalar weights: ‖L_S‖_{L²(w)} ≤ K₁(½,1)[w] < 55[w] | linear bound classical; the constant (< 54.7) BEYOND |
| §5.1, Lemma 5.1 | DPTV construction (5.1)–(5.3) and martingale identities (5.4); α_nβ^#_n = Q, α̃_nβ̃^#_n = s_nQ, 1−q² ≤ s_n ≤ 1, 1 ≤ 2s_n − 1/r ≤ 2 | from DPTV §§4.3–4.5 (formulas cited); the written re-derivation BEYOND |
| Def. 5.2, (5.5) | Truncated weight W_{Q,δ₀,N}: leaf weights (1±μ)w, μ = (1−1/λ)^{1/2}; identification with the proof of DPTV Lemma 3.4 | from DPTV; written form BEYOND |
| Prop. 5.3, Cor. 5.4 | Balance on **every** dyadic J: λ_J ∈ {Q, s_nQ, 2s_n − 1/r, 1}; [W] = Q exactly; ‖L_F‖_W ≤ K₂(η,1)Q (≤ 181Q for ½-sparse F) for every finite sparse F | BEYOND (the hostile audit's recommended strengthening, "implicit in DPTV, not stated there"); full proof in the paper; confirmed numerically (§7.1) |
| Lemma 6.1 | Π_A = ½(L_{A+} − L_{A−} + R^{−+}_A − R^{+−}_A) | elementary; hostile (4) |
| Lemma 6.2 | A, A_± ⊂ S^{(N)}-families are ½-sparse (E_I = I_{+−} ∪ I_{−−}); kernels of R^{∓±} ≤ 2 × kernel of L_A; ‖R^{∓±}_A‖_{L²(w)} ≤ 110[w] | sparseness and kernel bound VERIFIED (blind Claim 2, hostile (4)); the constant 110 and the A_± sparseness BEYOND |
| Lemma 6.3 | ‖Π_A‖_W ≤ [W]^{1/2} for disjoint A; Hypothesis (H) forces N ≥ c₀Q | BEYOND (the paper's form of hostile fix F2) |
| Lemmas 6.4–6.5 | Map σ (word addresses, signs flipped, U = a₀a₀* − b₀b₀*): σ(I_±) = σ(I)_∓ below generation N, frames (Ua, −Ub), W∘σ = UWU; ‖R^{−+}_A‖ = ‖R^{+−}_A‖ for σ-invariant A ⊂ gen < N, so for S′_< | VERIFIED in substance (hostile F1: the reflection proof is correct over 0 < n < N); this written proof BEYOND; confirmed numerically |
| Remark 6.6 | The symmetry fails over S_< (19.63 vs 10.67 at Q = 50, N = 3, δ₀ = 0.01; 18.16 vs 8.69 at Q = 50, N = 2, q = 0.3) | numerical (hostile F1 found the second pair; the first is from `code/`) |
| Hypothesis (H) | ‖Π_{S_<}‖_W ≥ c₀Q^{3/2} for suitable δ₀, N and all Q ≥ Q₀ | input from DPTV Lemma 5.1; not reproved; everything using it is marked conditional |
| Thm C = Thm 6.7 | (a) sparseness, |R^{∓±}f| ≤ 2L|f|, 110[w]; (b) ‖L_A‖, ‖L_{A±}‖, ‖L_F‖ ≤ 181Q; (c) ‖R^{−+}_{S′<}‖ = ‖R^{+−}_{S′<}‖; (d) under (H): max{‖R^{−+}_{S<}‖, ‖R^{+−}_{S<}‖} ≥ c₀Q^{3/2} − 181Q and ‖R^{−+}_{S′<}‖ ≥ c₀Q^{3/2} − 181Q − Q^{1/2} | VERIFIED conditional on DPTV Lemma 5.1 (hostile (4) with fixes F1–F3; blind Claim 2); NEW as far as we can tell. BEYOND: the max form, the explicit constants, and (b) for all F (via Prop. 5.3) |
| Cor. 6.8 | Under (H), for Q ≥ Q₁ = max{Q₀, (724/c₀)²}: ‖R‖_W ≥ ½c₀Q^{3/2}, ‖L_F‖_W ≤ 181Q, ratio ≥ (c₀/362)Q^{1/2}; ‖R‖_{L²(w)} ≤ 110[w] | VERIFIED conditional (as Thm C); constants BEYOND |
| Remark 6.9 | Meaning: pointwise domination does not transfer matrix-weighted bounds (under (H)); the DPTV weights are not counterexamples for L_S (unconditional, Cor. 5.4); kernel-only arguments cannot give α < 3/2 (under (H)) | interpretation; the last sentence BEYOND |
| §7 | Numerics | evidence only. §7.1 is reproducible with `code/dptv_checks.py`. §§7.2–7.5 are taken from `constructor_A.md` (§7.2, Tables 1–2 and the 3.71Q bound), `audit_hostile.md` (§7.4) and the constructor's TV computations (§7.5); that code is not included |
| §8 | Problems 8.1 (general 2×2 case via (X)), 8.2 (d ≥ 3, in light of DP26), 8.3 (unconditional Theorem C) | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Proposition 5.3 and Corollary 5.4: the truncated DPTV weight is balanced on every dyadic interval, with
   λ_J ∈ {Q, s_nQ, 2s_n − 1/r, 1}. Hence [W] = Q exactly, and ‖L_F‖_W ≤ K₂(η,1)Q (≤ 181Q for η = ½) for every finite η-sparse
   family F. This is the "balanced on every dyadic interval" strengthening, written with a complete proof.
2. Lemma 5.1, (5.4), (5.5) and Definition 5.2 as written:
   - the re-derivation of DPTV's parameter identities, namely s_n = (1−q²)(1−q²x²)/(1−q²x)², the bounds 1−q² ≤ s_n ≤ 1 and
     1 ≤ 2s_n − 1/r ≤ 2, and the growth α_{n+1}/β_{n+1} > α_n/β_n;
   - the martingale identities;
   - the leaf weights (1±μ)w and their identification with the proof of DPTV Lemma 3.4.
3. Theorem 4.1 for general η ∈ (0,1] and general d: the formula for κ(η,γ) and K_d(η,γ), with the evaluations
   - K₂(½,γ) ≤ 155(1+γ)^{1/2} (the blind verified 155√(1+C) for d = 2, η = ½);
   - K₂(½,1) < 181;
   - K₁(½,1) < 54.7 (Corollary 4.4).
4. Theorem 3.4:
   - the lower bound max{𝔗,𝔗*} − Q^{1/2} ≤ ‖L_S‖_W, via (3.1) and the duality ‖L_S‖_V = ‖L_S‖_W;
   - the explicit upper-bound constants;
   - the write-up of the BCTW specialization (the D^U_J = Δ^U_J identification and the ℤ-filtration sentence).
5. Corollary 3.6 in two-sided form: 𝒳_d(Q) ≤ ½(N_d(Q)+Q^{1/2})², and the equivalence N_d = O(Q^α) ⟺ 𝒳_d = O(Q^{2α}) for α ≥ 1.
6. Remark 3.7: 𝒳_d(Q) ≤ 64Q³.
7. Remark 3.2 (general Gram formula) and Lemma 6.3: ‖Π_A‖_W ≤ [W]^{1/2} for pairwise disjoint A, and the consequence that
   Hypothesis (H) forces N ≥ c₀Q.
8. Lemma 6.2: the sparseness of A_± (E_{I+} = I_{+−}, E_{I−} = I_{−−}) and the scalar bound ‖R^{∓±}_A‖_{L²(w)} ≤ 110[w].
9. Lemmas 6.4–6.5 as written:
   - the word addressing and the map σ (terminal leaves (I_ε)_{ε′−} → (I_{−ε})_{(−ε′)−}, generation-N leaves I_ε → I_{−ε});
   - σ(I_±) = σ(I)_∓, the frames (Ua, −Ub) and W∘σ = UWU;
   - the conjugation proof of ‖R^{−+}_A‖ = ‖R^{+−}_A‖ for σ-invariant A ⊂ ⋃_{n<N} S_n.
10. Theorem 6.7:
    - (b) for the families A_± and for all ½-sparse F (through item 1);
    - the max form over S_< in (d);
    - the bound over S′_< with −181Q − Q^{1/2};
    - the summary constant 182Q in Theorem C.
11. Corollary 6.8: Q₁ = max{Q₀, (724/c₀)²}, ‖R‖_W ≥ ½c₀Q^{3/2}, and the ratio bound (c₀/362)Q^{1/2}.
12. Remark 6.9, last sentence: under (H), no argument that bounds all positive operators with kernel ≤ C·(kernel of a sparse operator)
    can give α < 3/2.

## References
Eight items.
- Bibliographic data checked on Crossref (DOIs): [BCTW] TAMS 371 (2019), no. 9, 6213–6240; [BW] JMAA 435 (2016), no. 1, 229–243;
  [CT] IMRN 2019, no. 11, 3301–3312; [IKP] J. Lond. Math. Soc. (2) 96 (2017), no. 1, 243–270; [NPTV] Adv. Math. 318 (2017), 279–306;
  [TV] Adv. Nonlinear Stud. 25 (2025), no. 2, 285–297.
- Content checked against sources kept in /tmp (arXiv TeX or PDF, not in the repository), and against `data/src/P114/main.tex`:
  - [NPTV]:
    - §6, item (i) (line 2052, p. 22) and item (ii) (lines 2054–2056);
    - Lemma 4.1, Lemma 4.3 (`l:vec-sc-A_2`) and Remark 4.4;
    - Lemma 5.6 (`l:L-sc`), and Lemma 5.7 (`l:L-sc-simple`, with "simple" = at most one S-child);
    - Theorem 1.1 and §2.1.
  - [DPTV] arXiv:2402.06961:
    - Theorem 1.1, Lemmas 3.1, 3.2 and 3.4;
    - §§4.3–4.5 with (4.5)–(4.10), and the end of §4.5.2 (the quoted "finitely many terms");
    - Lemma 5.1 and §5.
    - The misprint in (4.15) noted in the notes is not used.
  - [BCTW] arXiv:1611.06667 (the Introduction is §0):
    - Example 1.2, and §2.1.1 with the remark after Example 2.2 (the quoted "we suspect that this is not true");
    - Definition 2.6, §3.1 and Lemma 3.6;
    - Theorem 4.1 and §4.3;
    - Theorem 5.5 and the remark after it (C(d) = e·d³(d+1)², from [CT]).
  - [DP] arXiv:2611.29784 (unrefereed preprint, Nov. 2026): Theorems 1 and 2 (real 2×2: CQ(1+log Q)^{1/2} for all |ε_I| ≤ 1, and
    cQ(log Q)^{1/2} for alternating signs; real 3×3: cQ^{3/2}), and §3.
  - [BW] Theorem 1.4 (arXiv numbering) and [IKP] Proposition 4.7: checked in the arXiv versions.
- [TV]: the article could not be downloaded (no arXiv version, and the publisher PDF could not be fetched). Its Theorem 2.4 (lower bound
  cQ^{3/2} for f ↦ Σ⟨W^{−1}⟩_I⟨Wf⟩_I 1_{E_I}) and the §4 example are cited from `NOTE.md` and `problem.tex`. **Not rechecked.**

## Reproducibility (`code/`)
`code/dptv_checks.py` (numpy, single-threaded; `python3 dptv_checks.py Q N q E0` with E0 = α₀/β₀). It runs in about 5 s for N = 3 and
0.2 s for N = 2. Outputs are stored as `code/out_Q50_N3_q0.1_E100.txt` (the DPTV parameters q = 1/10, δ₀ = 0.01),
`code/out_Q50_N2_q0.3_E1.txt` and `code/out_Q1000_N3_q0.45_E4.txt`. All checks pass. The script builds W_{Q,δ₀,N} on the 2^{2N+3}
dyadic cells and checks:
- [W] = Q over all dyadic intervals (to 9 decimals) and the balance of Proposition 5.3 (relative error ≤ 6·10⁻¹⁴);
- W∘σ = UWU (Lemma 6.4(3)), exactly in floating point;
- dense norms against the Gram formula (Proposition 3.1, Remark 3.2) for L_A, L_{A±}, R^{∓±}_A and Π_A with
  A ∈ {S^{(N)}, S_<, S′_<}, with relative error ≤ 8·10⁻¹³;
- the identity of Lemma 6.1 (exact) and the kernel bound of Lemma 6.2;
- ‖Π_{S_N}‖_W = Q^{1/2} (Lemma 6.3);
- ‖R^{−+}‖ = ‖R^{+−}‖ over S′_< (Lemma 6.5), and the asymmetry over S_< (Remark 6.6).

## Status
**Awaiting two independent paper audits.**

## Coordinator's note (2026-12-07 03:53 PT)
Paper audits deferred: constructor B (`targets/sparse-matrix-weights/constructor_B.md`, unaudited) claims that the exponent 3/2 is
sharp for d ≥ 3 (dyadic characteristic) and a Q√log Q lower bound for d = 2 (conditional); its hostile audit and blind reconstruction are running.
If it is verified, the paper will be revised (main results, §8) before the two paper audits; otherwise the audits start on this version.
To check in the audits: the Treil–Volberg 2025 citation is taken from `NOTE.md` without access to the paper.

