Curated by Paata Ivanisvili

## 3.4 Proof of Corollary 4

Normalize l = 1, h = d, s_1 + s_2 = 1, s_1 ≥ s_2, T = |Σ|, δ = δ(S,Σ). The proofs in Section 3.2 do not use the conditions on (s_2,h) before the last lines; they give for every h > 0, with C = C(h),
  log(1/δ) ≤ πT·max{ s_1 + s_2/(4h), s_2(1+1/(2h)) } + C log(2+T)  (Cases 1, 2 of Theorem U),
  log(1/δ) ≤ πT·max{ [V(h)+π(2s_1−½)]/(2π), V(h)/(π(1+(½−s_2)/(1+h))) } + C log(2+T)  (Cases 1, 2 of Theorem U′).
Since S lies in an interval of length 1+h, Theorem 5 and the asymptotics for two intervals give log(1/δ) ≤ π(1+h)T + C log(2+T). Let ρ(s_2,h) be the minimum of the two maxima and of 1+h. For h ≤ .08, ρ ≤ 1.08; for h ≥ ¼ the exponent is π by Theorem 2. For .08 ≤ h ≤ ¼, ρ was computed on the grid s_2 = 0, .00025, …, ½ and 4000 values of h in [.08,.3] in geometric progression with ratio 1.00033: the maximum is 1.0920, at s_2 = .0535, h = .092. The functions involved have s_2-derivatives at most 1+1/(2h) ≤ 7.25 and (log h)-derivatives at most 3.2 in absolute value on this region, so between grid points ρ changes by less than .002. Hence ρ < 1.10. ∎

## 3.5 Proof of Theorem 5 (one interval)

Let first Σ be a finite union of N intervals, |Σ| = 2β, m the map of Lemma 1 of Section 3.1, I = [−β,β], Σ = m^{−1}(I). Put e_0 = 1, e_k(ξ) = √c_k/(ξ−μ_k), 1 ≤ k < N.
*(i)* Σ_{m(ξ)=y}e_k(ξ)e_l(ξ)/m′(ξ) = δ_kl for real y. The left side is the sum of the residues of R = e_ke_l/(m−y) at the N zeros of m−y. The other residues: at ∞, −1 for k = l = 0 and 0 otherwise; at μ_j, 1/(m−y) has a simple zero with 1/(m−y) ~ −(ξ−μ_j)/c_j, so the residue is −1 if k = l = j and 0 otherwise. The sum of all residues is 0.
*(ii)* So (U_kg)(ξ) = e_k(ξ)g(m(ξ)), 0 ≤ k < N, are isometries of L²(ℝ) with orthogonal ranges and ΣU_kU_k* = 1 (N functions, N preimages), and 1_ΣU_k = U_k1_I.
*(iii)* Let 0 ∈ J, f ∈ L²(J), F = f^. (U_k*F)(y) = Σ_{m(ξ)=y}e_k(ξ)F(ξ)/m′(ξ), the sum over all N roots of m(ξ) = y in ℂ, is an entire function of y (the sum is symmetric in the roots, and a root tends to a pole μ_j only if y → ∞). As |Im ξ| ≤ |Im y| with the same sign for every root, and 0 ∈ J, the exponential bounds of F in the two half-planes pass to U_k*F (for large |y| the roots are simple and e_k/m′ is bounded at them). By the Paley–Wiener theorem U_k*F = f_k^ with f_k ∈ L²(J).
*(iv)* ∫_Σ|F|² = Σ_k‖1_IU_k*F‖² = Σ_k∫_I|f_k^|² ≤ ‖P_IP_J‖²Σ_k‖f_k‖² = ‖P_IP_J‖²‖f‖². General Σ: approximation as in Section 5 of 3.1. ∎

## 3.6 Proof of Proposition 6

Let 0 < s, σ < 1, S = ∪_{j<M}(j+[0,s]), Σ = ∪_{k<N}(k+[0,σ]). Let p = Σ_{k<N}c_ke^{2πikx}, ∫_0^1|p|² = 1, with ∫_{[0,1]∖[0,s]}|p|² = δ_N(s) minimal. Let G ∈ L² have its spectrum in [0,σ], ‖G‖ = 1 and ∫_{ℝ∖[0,M]}|G|² = δ′_M → 0 as M → ∞. F = pG has its spectrum in Σ. Since σ ≤ 1, Σ_j|G(x+j)|² = 1 for every x; so ‖F‖ = 1 and ∫_{ℝ∖S}|F|² ≤ δ_N(s) + ‖p‖_∞²δ′_M ≤ δ_N(s) + Nδ′_M. Hence limsup_{M→∞}δ(S,Σ) ≤ δ_N(s) = e^{−Nγ(s)(1+o(1))}, N → ∞ (Slepian 1978, discrete prolate sequences), and γ(s) ≥ πs. So for M large (depending on N) log C(S,Σ) ≥ (π−o(1))Ns = (π/σ−o(1))·s|Σ|. Here S consists of M intervals of length b = s at distances 1−s ≥ Ks if s ≤ 1/(K+1). With constants K, C independent of M the theorem would give log C(S,Σ) ≤ (π+η)s|Σ| + O(1), which is false for σ < π/(π+η) and N → ∞. ∎

## 3.7 A side result: exit times are completely monotone in the gaps

u_S(x) = mean exit time of the Cauchy process from S (Λu_S = 1 on S, u_S = 0 off S). (Heuristic remark, not used in this report: for Σ an interval, log C(S,Σ) ≈ 2π|Σ|·max u_S for a fixed finite union S.)
**Lemma CM.** Let S′ ⊂ (−∞,0], S″ ⊂ [0,∞) be finite unions of bounded intervals, S_h = S′ ∪ (S″+h), h > 0. For x ∈ S′ the function h ↦ u_{S_h}(x) is completely monotone on (0,∞), in particular convex and non-increasing; the same holds for u_{S_h}(x+h), x ∈ S″.
*Proof.* Let G′, G″ be the Green operators of Λ on S′, S″ (positive kernels, independent of h), J_h the operator with kernel 1/(π(h+z−y)²), y ∈ S′, z ∈ S″. With u′ = u_{S_h}|_{S′} and u″(z) = u_{S_h}(z+h) the equation Λu = 1 becomes u′ = G′1 + G′J_hu″, u″ = G″1 + G″J_h^Tu′. Iteration gives u′ = Σ_{n≥0}(G′J_hG″J_h^T)^n(G′1 + G′J_hG″1), a convergent series of non-negative terms. As (h+z−y)^{−2} = ∫_0^∞te^{−t(z−y)}e^{−th}dt with z−y ≥ 0, all kernels are completely monotone in h; products, positive combinations and pointwise limits of completely monotone functions are completely monotone. ∎
