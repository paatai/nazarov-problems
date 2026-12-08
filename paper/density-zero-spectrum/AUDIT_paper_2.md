# Paper audit 2 — `paper/density-zero-spectrum/main.tex` (Spectra on separated skeletons and a question of Nazarov and Olevskii)

**Status:** IN PROGRESS (verdict pending).

Auditor: paper auditor 2 (independent of paper auditor 1; `AUDIT_paper_1.md` not read).

## Phase 1 — referee reading from the paper alone (notes, to be consolidated)

Read all of `main.tex` (Sections 1–8, bibliography) before any project note. Numbering below is that of the PDF (checked in the
`.aux` of a clean rebuild): Lemma 2.1–2.3, Lemma 3.1, Cor 3.2, Prop 3.3, Cor 3.4, Lemma 3.5, Cor 3.6, Remark 3.7, Lemma 4.1,
Prop 4.2, Lemma 5.1, equation (5.2), Cor 5.3–5.6, Remarks 5.7–5.9, Lemma 6.1, Cor 6.2, 6.3, Remark 6.4, Props 7.1–7.5,
equation (7.6), Problems 1–3.

Re-derived line by line (all correct as written unless noted):
- Lemma 5.1 (blocks h_μ): Cauchy–Schwarz domination by (Σ|f_λ(x)|²)^{1/2}(Σ|g_λ(x)|²)^{1/2} ≤ 2W‖F‖‖G‖, uniform tails, L¹
  domination by Σ‖f_λ‖‖g_{μ−λ}‖ ≤ ‖F‖‖G‖; (c) Fubini with the a.e. single-block property; (d) since at most one H_μ(ξ) is
  nonzero for each ξ and the sum vanishes, every H_μ ≡ 0. Correct.
- Theorem 1, Step 1: for μ ∈ Λ+Λ and U = μ+(−2W,2W), any ν ∈ Λ with ν+[−W,W] meeting U has |ν−μ| < 3W, so ν = μ by the
  4W-separation of Λ ∪ (Λ+Λ); hence F̂ = (e_μ f_μ)^ = H_μ a.e. on U, both vanish off Ū, so h_μ = f_μ (continuity). For
  γ ∈ Λ∖(Λ+Λ): every H_μ vanishes on γ+[−W,W], so f_γ = 0 and both sides of (5.2) vanish. Correct.
- Steps 2–3: Φ_x² and Φ_x have the same coefficients, so Φ_x ∈ {0,1} a.e.; |Φ_x−Φ_y| ∈ {0,1} gives
  ‖Φ_x−Φ_y‖_{L¹(K)} = ‖Φ_x−Φ_y‖²_{L²(K)} = Σ|f_λ(x)−f_λ(y)|² ≤ (2πW)²(2W)‖F‖²|x−y|² = 8π²W³|S||x−y|²; a map into L¹(K)
  with ‖Φ_x−Φ_y‖ ≤ C|x−y|² is constant (subdivision); constant L² amplitudes vanish. Constant 8π²W³ checked. Correct.
- Lemma 4.1: (a) |ι(d)| ≥ k_{j0} − Σ_{j<j0}2nA_jk_j; with n = 2 and (S1), k_{j0}−4r_{j0} > 4W; Box_{2A} = Box_A + Box_A. (b) the
  count 3ℓ/k_J + 1 ≤ 4ℓ/k_J of the points h ∈ Λ_{≥J} (spacing > k_J/2) in an interval of length < 3ℓ/2, each contributing
  ≤ 2WC_J. (c) k_J ≥ cJC_J and k_J > 4(r_J+W). Correct.
- Lemma 6.1 (zero-one law): Z = {Φ=0} equals T^J × N_J up to a null set for every J, so Z is independent of every cylinder;
  π–λ theorem; m(Z) = m(Z)². Correct.
- Theorem 2: coefficient of Φ_xΨ_x at n ∈ Box_{2A} equals h_{ι(n)}(x) (bijection of pairs, injectivity of ι on Box_{2A});
  zero-one law ⇒ for every x all f_λ(x) = 0 or all g_λ(x) = 0; zeros of a nonzero f_{λ0} are countable; entire g_λ vanishing
  on a co-countable set vanish. Uses only (S1); no ℚ-independence. Correct. Cor 6.2 (Λ = −Λ), Cor 6.3 (measure-preserving
  τ(t,θ) = (t,θ+θ_t), Fubini) correct.
- Lemma 3.1, Cor 3.2, Prop 3.3: (A2) via u = e^{2πiNt/p}·conj(g_α) (no negative coefficients, vanishes on E of positive measure)
  and the F. and M. Riesz/Privalov uniqueness theorem; B is a countable union of G_δ sets. Cor 3.4 correct.
- Lemma 3.5, Cor 3.6, Remark 3.7: all arithmetic checked ((1+η_1)·8W ≤ 9W; (33/32)·8j²A_j ≤ 9j²A_j; Σ1/(16j²) = π²/96 < 1/8;
  r_J ≤ (9/8)A_{J−1}k_{J−1} ≤ k_J/8; C_J/k_J ≤ k_1^{−1}Π(3j²)^{−1}; k_J−4r_J ≥ (4d+2)k_{J−1}/(4d+1); the variant
  k_2 ≥ max{(8d+1)k_1, 9W}; the 2j+1 intervals in [k_{j+1}/2, 2k_{j+1})). Correct.
- Prop 4.2 and Cor 5.3 (dilation s = 4W, W′ = 1/4, ν̂(ξ) = ν̂′(ξ/s)): correct. Cor 5.4–5.6, Remark 5.7, Remark 5.9: correct.
- Prop 7.2: every step checked (c_N = 4^N/binom(2N,N) ≤ 2√N; cos^{2N}(πd) ≤ e^{−π²d²N}; ‖x−y‖ ≥ σ/3 on J′; the threshold
  liminf n_N/N ≥ π²σ²/(9 log(3A/σ)) = 2ε_E(σ); liminf over integers of |Q∩[−N,N+1)|/N ≤ 2d_*(Q); Fatou). Correct.
- Prop 7.3 (circle iteration), Prop 7.4 (norm identity), Prop 7.5 (fourth-moment criterion: Steps 1–7, including
  4δ_1+√δ_2 ≤ C_0W_JV_J‖F‖²/w with W_J/w ≤ 1/8, and the final constant 8CC_0C_NC_JW|S|W_J e^{…}/k_J): correct.
