Curated by Paata Ivanisvili

# Sketch 2 — the full question of N187 (working notes, 21/22 December 2026, Pacific time)

Status of this file: ideas and plan; the proofs go to `constructor_A2.md`.

## Plan that seems to solve the version with a general inner product, for ALL frequency sets

Goal (GIP): for every finite multiset Ξ of N reals there is an inner product ⟨·,·⟩_* on H(Ξ) with
C^{-1}‖v‖²_{L²(I)} ≤ ⟨v,v⟩_* ≤ C‖v‖²_{L²(3I)} and a ⟨·,·⟩_*-orthonormal basis bounded by C on I.

1. Potential theory (obstacle problem). P(ζ)=∏(ζ−ξ), Ψ=c|Im ζ| − log|P|, s* = largest subharmonic minorant of Ψ,
   V = Ψ − s* ≥ 0. Ω = {t∈ℝ: V(t)>0}. Then:
   - Riesz measure of s* is σ with 0≤σ≤(c/π)dt, σ=0 on Ω, total deficit = N, so |Ω| ≤ πN/c;
   - at every β∈ℝ∖Ω: V(β+iy) ≤ c|y|.
   So every point outside Ω is a perfect place to split the frequency set, and |Ω| ≤ CN.
2. Entire function Θ = P·E, zeros of E = atomization of σ+(c/π)dt. |Θ| ≤ Ce^{2c|y|} (bounded on ℝ),
   |Θ(β+iy)| ≥ c'e^{c|y|} above β∉Ω (away from the atoms).
3. Multipliers m_i = 1 on Ξ_i, = 0 on the other groups (with multiplicity), type 2c, Σ|m_i|² ≤ C on ℝ:
   m = χ − Θ·(Cauchy transform of ∂̄χ/Θ), χ a cut-off depending on Re ζ, moving in the gap.
4. With kernels supported in [−2c,2c]: Σ‖v_i‖²_{L²(I')} ≤ C‖v‖²_{L²(3I)} and ‖Σv_i‖²_{L²(I)} ≤ CΣ‖v_i‖²_{L²(I')}
   (both from Plancherel and Σ|m_i|² ≤ C). So ⟨v,v⟩_* = Σ‖v_i‖²_{L²(I')} is admissible.
5. Each group: n_i points in an interval of length L_i, Σ L_i ≤ CN. Theorem 1 of part A (Bessel constant C(1+L_i/n_i),
   and C_1(B)² ≤ C·B) gives a basis with sup² ≤ C(1+L_i/n_i). The average of sup² over all N functions is
   ≤ (C/N)Σ(n_i+L_i) ≤ C. Theorem 2 of part A (absorption) finishes.

## The version with a weight (bounded change of density)

Two groups at any distance: Theorem 1 applied to the pair (v_1,v_2) of components in L²(3I). Many groups: not clear yet.

## Notes on the weighted version (22 December, 00:15 PT)

- Proved (goes to constructor_A3.md): for ALL Ξ with N points one weight w_N (analytic, double exponential decay, depends only on N)
  and an L²(w_N)-orthonormal basis with sup_I ≤ C (log log N)^4. Tools: fine groups of Theorem 6 (they control the components
  on I), coarse groups = components of the union of the intervals of radius C log N (n_c + log N) about the fine groups, contour shift
  by c/log N for the cross terms, Theorem 1 inside the coarse groups, absorption.
- Why O(1) is hard by this method. A group of n frequencies reaches, near the end points (depth d), the local frequencies n/√d. For a
  weight w = e^{-φ} let τ_k be the length on which φ grows from 2^k to 2^{k+1}; Στ_k ≤ 1. Groups of size 2^k decouple from others only at
  distances ≥ C 2^k/τ_k (at best 2^k/√τ_k). With M ~ log N size classes of equal mass one has τ_k ~ 1/M for most k: for these classes
  every weight looks like a sharp cut-off up to the relative distance ~√M. For a sharp cut-off the components of a basis function
  in groups at distance D are ~ (sizes)/D; the sum over dyadic scales of D is Σ_j ρ_j (ρ_j = local densities), logarithmic if the phases
  line up at one x ∈ I. On average over the groups this is bounded for each fixed x (Montgomery–Vaughan), and with sup_x inside
  the average it is a statement of Carleson type (first order in the coupling). So a uniform bound for the weighted version seems
  true, but needs a Carleson-type maximal estimate or a new choice of the basis.
- Useful identities for w = 1_{[α,β]}: (∂_x+∂_y)K_H(x,y) = K_H(x,β)K_H(β,y) − K_H(x,α)K_H(α,y) (Christoffel–Darboux);
  d/dβ dist²_{L²[α,β]}(Γ,H) = |(Γ−PΓ)(β)|²; hence E_β |⟨Γ,K_β(·,β)⟩|² ≤ C‖Γ‖² for Γ supported inside.
- Numerics (/tmp, coupl.py idea): for P_{n-1} ⊕ e^{iDx}P_{m-1} in L²(−1,1), f ⊥ second summand, ‖f‖=1: sup_f |f_2(x)|² ≈ n²m/(3D²)
  at interior points x (n,m ≤ 64, D = 4…16 times (n+m)).

## Further notes on the weighted version (22 December, 00:20–00:50 PT) — ideas that do not give a complete proof yet

1. *Bounded groups are harmless.* If all groups of Theorem 6 (ε = ½) have at most n_* points, one fixed weight w ∈ C_c^∞(3I), w = 1 on [−½,3/2], works with a
   constant C(n_*): for v ∈ H(Ξ_c), u ∈ H(Ξ_{c'}) at distance D only the frequencies |ζ| ≥ D of w matter, so |⟨v,u⟩_w| ≤ C(p,n_*) D^{−p}‖v‖_{L²(I)}‖u‖_{L²(I)};
   the Gram operator relative to ⊕(H_c,L²(I)) is bounded above and below and has polynomial decay in the index distance, and so has its power −1/2 (Jaffard).
   (Not written up. The loss in constructor_A3 comes only from groups of unbounded size.)
2. *Separated single frequencies and the sharp cut-off w = 1_{[α,β]}.* [diag(ξ), G] has rank 2, hence [diag(ξ), f(G)] is a superposition of rank-2 terms, and
   (f(G)e(x))_l = f(G)_{ll}e_l(x) + ∮ β_z(l) Σ_{c≠l} γ_z(c)e^{iξ_c x}/(ξ_l−ξ_c) dz. So the Löwdin basis has bounded average of sup² by the Carleson–Hunt theorem (one application
   for each z, no multilinear terms), if the gaps are ≥ K. This shows that sharp cut-offs are not an obstacle by themselves.
3. *Useful exact statements.* Let the groups G_i be cut at points of E_a (type a) and let T f = (f_i). (i) With multipliers that are flat to order Q on Ξ (use Θ^Q) and a cut-off χ
   living at depth ≥ ε ≫ aQ: ∫χ|f|² = Σ∫χ|f_i|² + O((CaQ/ε)^Q)·(norms on the support of χ'), uniformly in the number of groups. (ii) For w' ≤ w and k_x = (evaluation at x)
   ∈ ⊕(H(G_i),w'): |k_x|² − ‖T*k_x‖² = Σ_i K^{w'}_{H(G_i)}(x,x) − K^{w}_{H(Ξ)}(x,x). (iii) For any fixed subspace, the operator S^β = (Gram matrix on [α,β])^{-1} satisfies
   dS^β/dβ = −κ_βκ_β^*, so ∫κ_βκ_β^*dβ ≤ S^{β_0}: edge kernels are bounded on average over the position of the edge, with the right scaling on every spectral shell.
4. *Plan: recursion in the density.* A coarse group of N points and length AN is cut at type a = A^{−1/2} into groups of average relative length ≲ A^{1/2}. Take in every H(G_i) the
   functions with small mass near the end points; they are almost orthogonal for different i. The orthogonal complement R has to satisfy K_R(x,x) ≤ N A^{−c} for all x ∈ I; then Theorem 1 costs only
   A^{−c}polylog(A) on R, and the recursion A → A^{1/2} has summable errors, which would give an absolute constant.
   *Where it fails at present:* (a) K_R(x,x) ≤ N A^{−c} for ALL x ∈ I is false for sharp cut-offs when the G_i are themselves dense periodic sets (K jumps when an end point passes a period);
   smooth weights cure this only where w is not small. (b) The corrections that make the pieces exactly orthogonal are small in L², but their sup norms are controlled only if the reproducing kernels of
   large groups are localized in frequency (small group next to a composite large group). *Smallest missing statement:* for a group Z cut at type a from its neighbours, the component of
   K_Z(·,x), x ∈ I, in a subgroup of m points has L²(I)-norm ≤ C m^{1/2}·polylog. A counterexample to this statement would be the natural start for a negative answer in the weighted form.
