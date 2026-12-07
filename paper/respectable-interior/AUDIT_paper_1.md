# Paper audit 1 — `paper/respectable-interior/` (IN PROGRESS)

Auditor: paper auditor 1 (independent; `AUDIT_paper_2.md` not read). Started 2026-12-07 06:34 UTC.
Audited version: `main.tex` md5 16aa988f47c4d93b53e6a199ca776408 (819 lines), `main.pdf` md5 d134a56012a6a679c8d7fb8107f1a51a
(both checksums confirmed at the start of the audit).

## Progress log
- 06:34–06:50: read `targets/ROLES.md`, `STATUS.md`, `targets/respectable-interior/AUDIT.md`, `NOTE.md`; paper §§1–6 read
  line by line; BNP TeX §5 (lines 1169–1402) and the arXiv v1 PDF (page 24) compared with the quotation.
- Statements of Lemma 7.1, Proposition 7.2, Question 8.1 and Proposition 8.2 extracted (statements and the definitions of
  §7 only); their proofs NOT read yet — own derivations follow first.

## Own derivations (written BEFORE reading the paper's proofs of §§7–8)

### 2(a) Lemma 7.1, Proposition 7.2, Remark 7.3 (order > k)
Setting (paper l. 603–607, BNP §6): for Φ ∈ L^p(M_n), 1 ≤ k ≤ n, H^{k}_Φ F = P_-(ΦF) on H^q(S_2^{n,k}); order = least k with
‖H^{k}_Φ‖ = d_Φ; ‖H^{k}_Φ‖ is nondecreasing in k (pad with zero columns), and ‖H^{n}_Φ‖ = d_Φ [BNP Thm 6.1], so
"order > k" ⟺ ‖H^{k}_Φ‖ < d_Φ.

*Lemma 7.1.* For F = [F_1,…,F_k] put vec F = (F_1;…;F_k) ∈ H^q(C^{nk}). Pointwise |vec F(ζ)|_{C^{nk}} = ‖F(ζ)‖_{S_2}, so vec is
an isometry of H^q(S_2^{n,k}) onto H^q(C^{nk}) (also of L^2(S_2^{n,k}) onto L^2(C^{nk}), commuting with P_-, which acts
entrywise), and vec(ΦF) = (I_k⊗Φ) vec F. Hence vec ∘ H^{k}_Φ = H_{I_k⊗Φ} ∘ vec and ‖H^{k}_Φ‖ = h_{I_k⊗Φ}.
Distance: if Q is a best approximant of Φ then I_k⊗Q ∈ H^p(M_{nk}) and ‖(I_k⊗(Φ−Q))(ζ)‖ = ‖(Φ−Q)(ζ)‖, so d_{I_k⊗Φ} ≤ d_Φ;
conversely for any Q̃ ∈ H^p(M_{nk}) its (1,1) block Q̃_{11} ∈ H^p(M_n) and compression gives
‖(I_k⊗Φ − Q̃)(ζ)‖ ≥ ‖(Φ − Q̃_{11})(ζ)‖, so d_{I_k⊗Φ} ≥ d_Φ. **VALID.**

*Proposition 7.2.* Openness: Φ ↦ I_k⊗Φ is a linear isometry L^p(M_n) → L^p(M_{nk}), and by Lemma 7.1
O_{>k} = {Φ : I_k⊗Φ weird}, the preimage of the open weird set of L^p(M_{nk}) (Lemma 2.1(d)). (Directly: both Φ ↦ ‖H^{k}_Φ‖
and Φ ↦ d_Φ are 1-Lipschitz, since ‖AF‖_{S_2} ≤ ‖A‖‖F‖_{S_2}.) Density: V_r acts by composition and a scalar factor, so
I_k⊗(Φ + εV_rW) = I_k⊗Φ + εV_r(I_k⊗W). If W ∈ O_{>k}, then I_k⊗W is weird in L^p(M_{nk}), and Theorem A in L^p(M_{nk})
(stated and proved for arbitrary sizes) gives r_0 with I_k⊗Φ + εV_r(I_k⊗W) weird for r ∈ (r_0,1), i.e.
‖H^{k}_{Φ+εV_rW}‖ < d_{Φ+εV_rW}, i.e. Φ + εV_rW ∈ O_{>k}, at L^p-distance ε‖W‖_p from Φ. So O_{>k} is empty or open and
dense. (For k = n the set is empty by BNP Thm 6.1; the statement is then trivially true.) **VALID.**

*Remark 7.3 (U ⊕ 0 ∈ L^p(M_n), n ≥ 2, has order exactly 2).* Order > 1: U ⊕ 0 is weird (Thm 2.5 + Lemma 2.2(a)), and order 1
⟺ respectable. Order ≤ 2: always ‖H^{2}_Φ‖ ≤ d_Φ (subtract a best approximant; QF ∈ H^2 columnwise; Hölder). For the lower
bound take F = Ψ (2×2, from B = Ψ*Ψ), padded with n−2 zero rows. Pointwise ‖Ψ(ζ)‖²_{S_2} = tr(Ψ*Ψ) = tr B = 1, so
‖F‖_{L^q(S_2)} = 1 for every q ∈ (2,∞]. Moreover Ψ*U* = Ψ^{-1}AU* = Ψ^{-1}zQ ∈ H^∞_0(M_2), so UΨ = (Ψ^{-1}zQ)* has entries in
conj(zH^∞) ⊂ H^2_-; hence H^{2}_{U⊕0}F = (UΨ; 0) and ‖H^{2}_{U⊕0}F‖_2² = ∫tr(Ψ*U*UΨ) = ∫tr B = 1 = d_{U⊕0}. So the order is
exactly 2 — with an explicit maximizing vector, for every p ∈ [2,∞) including p = 2, and without BNP Thm 6.1 (alternatively:
BNP Thm 6.1 for the 2×2 function U plus padding by zero rows). **VALID.**

### 2(b) Proposition 8.2 (2×2 p-badly approximable weird G)
Claim: ‖G − (Φ_0 − Q)‖_∞ ≥ ½ ess inf ρ, ρ = ‖G(·)‖, for every Q ∈ H^p(M_2). My derivation gives the stronger constant 1.
Assume c := ess inf ρ > 0 (otherwise trivial).
1. By Lemma 6.2, s_0(G) = s_1(G) = ρ a.e., so |G(ζ)x| = ρ(ζ)|x| for x ∈ C².
2. By BNP Thm 6.1, ‖𝐇_G‖ = d_G = ‖G‖_p; a maximizing vector F ∈ H^q(S_2^2), ‖F‖_q = 1, exists (Lemma 2.1(e) applied to
   H_{I_2⊗G} via Lemma 7.1; weak-* for q = ∞). Then d_G = ‖P_-(GF)‖_2 ≤ ‖GF‖_2 = ‖ρ‖F‖_{S_2}‖_2 ≤ ‖ρ‖_p‖F‖_q = d_G, so
   GF ∈ H^2_-(M_2); both columns F_1, F_2 lie in K := {f ∈ H^q(C²) : Gf ∈ H^2_-(C²)}.
3. F_1, F_2 are linearly independent over C: if F = f w^t (f ∈ H^q(C²), w ∈ C² constant), then
   d_G = ‖𝐇_G F‖_2 = |w|‖H_G f‖_2 ≤ |w| h_G ‖f‖_q = h_G ‖F‖_q = h_G < d_G. Hence some f = aF_1 + bF_2 ≠ 0 has f_1(0) = 0.
4. Put Ξ := f (Gf)* = f · conj(Gf)^t. Since conj(Gf) ∈ H^2_0(C²) and f ∈ H^q, Ξ ∈ H^{p'}_0(M_2) (1/q + 1/2 = 1/p'), with
   ‖Ξ(ζ)‖_{S_1} = |f||Gf| = ρ|f|², tr(GΞ) = |Gf|² = ρ²|f|². Further ⟨Q,Ξ⟩ = 0 for Q ∈ H^p, and
   ⟨Φ_0,Ξ⟩ = ∫ z̄ Ξ_{11} dm = (Ξ_{11})^(1) = 0, because Ξ_{11} = f_1 · conj((Gf)_1) is a product of two functions vanishing at 0.
5. With Y := G − (Φ_0 − Q): ∫ρ²|f|² = ⟨Y,Ξ⟩ ≤ ‖Y‖_∞ ∫ρ|f|², so ‖Y‖_∞ ≥ ∫ρ²|f|² / ∫ρ|f|² ≥ ess inf ρ.
The "Consequently" part: G := Φ − Q is p.b.a. and weird (Lemma 2.1(b)) and G − (Φ_0 − Q) = Φ − Φ_0. So the statement of
Prop. 8.2 holds, even with ½ replaced by 1. Sanity check: for G = tU, K ⊃ {Ψv : v ∈ C²}; by Nehari–Page the bound says
‖H_U − t^{-1}H_{Φ_0}‖_{H²→H²_-} ≥ 1, consistent with H_U attaining its norm 1 on a 2-dimensional subspace and H_{Φ_0} having
rank one. **Statement VALID (constant improvable to 1)**; comparison with the paper's proof below.

### Comparison with the paper's proofs (read after the derivations above)
- Lemma 7.1 (l. 613–615): same proof (vec; I_k⊗Q; compression). Agrees. VALID.
- Prop. 7.2 (l. 621–623): same proof (preimage of the open weird set under the isometry Φ ↦ I_k⊗Φ; Theorem A for I_k⊗W in
  M_{nk}). Agrees. VALID.
- Remark 7.3 (l. 626–627): uses BNP Thm 6.1 for the 2×2 function U plus zero rows — my alternative route; the upper bound
  ‖H^{2}‖ ≤ d is implicit in the monotonicity sentence of l. 607. Agrees. VALID. (Optional: explicit maximizing vector Ψ.)
- Prop. 8.2 (l. 647–664): steps 1–3 as mine (maximizing vector F of 𝐇_G, the space K_G, dim K_G ≥ 2, x ∈ K_G with x_1(0) = 0);
  the last step differs: Yx ∈ H² and Gx ∈ H²_-, then a triangle inequality gives (c − δ)‖x‖_2 ≤ ‖Yx‖_2 ≤ δ‖x‖_2, i.e.
  δ ≥ c/2. Correct. Since Yx ⊥ Gx in L²(C²), ‖Gx‖²_2 ≤ ‖Yx‖²_2 + ‖Gx‖²_2 = ‖(Y−G)x‖²_2 ≤ δ²‖x‖²_2 gives δ ≥ c directly —
  the constant ½ can be replaced by 1 (agrees with my dual-test-function derivation). VALID (constant not sharp in the proof).

## Preliminary findings (to be completed)
- Quotation of the BNP Remark: matches `data/src/P045/newestlpap.tex` lines 1392–1402 word for word (`\be` = `\infty`),
  equation number (5.5) and page 24 of arXiv:0805.4366v1 confirmed in the local PDF.
- §2 (Lemmas 2.1, 2.2, Theorem 2.5 with the two patches and the implicit step F ∈ H^∞), §3 (Möbius covariance, Remark 3.4),
  §4 (Lemmas 4.2–4.4, Propositions 4.5–4.7, Theorem 4.8), §5 (Theorem A, Corollary B), §6 (Lemmas 6.1–6.2, Theorem C,
  Corollary 6.3, Remark 6.4): no error found so far; details below once written.
