Curated by Paata Ivanisvili

# N181: backward uniqueness fails for smooth nonlinearities (coordinator's sketch, unverified)

Source question (N181): F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), Section 5: for d/dt(Ax) = −x + G(x) with A bounded self-adjoint and G as in (1.2), must bounded
solutions on (0,∞) that agree on [t′,∞) agree on (0,∞)? The sheet has the positive answer for quasi-analytic G. The sketch below gives a negative answer for C^∞ (even Gevrey) G.

## Mechanism
A non-normal chain has a large pseudospectrum, so a tiny, smooth, time-dependent perturbation can turn a slowly decaying state into a fast decaying one.

**Blocks.** H_0 = ⊕_k E_k, dim E_k = d_k, orthonormal basis φ_{k,1},…,φ_{k,d_k}. A = ⊕ μ_k^{−1} I, μ_k = μ_0(1 + c/8)^k. S = ⊕ S_k, S_k φ_{k,j} = φ_{k,j+1} (j < d_k), S_k φ_{k,d_k} = 0, ‖S‖ ≤ 1.
P(t) = cS + R(t), 0 < c small (c ≤ γ/2).

**Gaussian states.** F_k(s) = exp(−s²/(2L_k)), L_k = 64 d_k, and
v_k(t) = e^{−μ_k(t−τ_k)} Σ_{j=1}^{d_k} F_k^{(d_k−j)}(s) φ_{k,j},  s = cμ_k(t−τ_k).
Then A v_k′ = −(I − cS) v_k + c q_k(s) ⟨v_k, φ_{k,d_k}⟩ φ_{k,1}, with q_k = F_k^{(d_k)}/F_k = ± L_k^{−d_k/2} He_{d_k}(s/√L_k).
Since He_d(x) = E (x + iZ)^d (Z standard normal), |F^{(j)}/F| ≤ (|s|/L + √(j/L))^j ≤ (5/8)^j for |s| ≤ L/2 and j ≤ d. So the error is exponentially small in d_k, while the decay rate of v_k,
−(d/dt) log⟨v_k, φ_{k,d_k}⟩ = μ_k(1 + c s/L_k), rises from μ_k(1 − c/2) to μ_k(1 + c/2) as s goes from −L_k/2 to L_k/2. |v_k| is comparable with its last coordinate, which never vanishes.

**Passing from block k to block k+1.** T_k = L_k/(cμ_k), τ_{k+1} − τ_k = (3/8)(T_k + T_{k+1}), σ_k = τ_k + (3/8)T_k, θ_k = min(T_k, T_{k+1})/8. On [σ_k − θ_k, σ_k + θ_k] block k has rate ≥ μ_k(1 + c/4), block k+1 has rate
≤ μ_{k+1}(1 − c/4) ≤ μ_k(1 − c/8). Normalize amplitudes a_k so that the last coordinates of a_k v_k and a_{k+1}v_{k+1} agree at σ_k. Before σ_k block k+1 is exponentially smaller, after σ_k block k is.
e(t) = Σ a_k χ_k(t) v_k(t), where χ_{k+1} is switched on in [σ_k − θ_k, σ_k − θ_k/2] and χ_k is switched off in [σ_k + θ_k/2, σ_k + θ_k].

**The perturbation.** R(t) is a sum of rank-one operators: η_k(t) c q_k(s) φ_{k,1} ⊗ φ_{k,d_k} (η_k = 1 on supp χ_k), and for the switches
χ_{k+1}′ a_{k+1} A v_{k+1}(t) ⊗ φ_{k,d_k} / (a_k⟨v_k(t), φ_{k,d_k}⟩) and χ_k′ a_k A v_k(t) ⊗ φ_{k+1,d_{k+1}} / (a_{k+1}⟨v_{k+1}(t), φ_{k+1,d_{k+1}}⟩).
All have norm ≤ C κ^{d_k}, κ < 1, and each time derivative costs a factor C_m μ_k. With d_k = k² the bounds μ_k^m κ^{d_k} → 0 for every m, and Σ T_k < ∞, so t_* = lim σ_k is finite and R extends by 0 to a C^∞ function past t_*.
e decays like exp(−C Σ_{j<k} d_j), so e is flat at t_* and vanishes afterwards. Start with a large first index k_0 (R small), put τ_{k_0} = 0 at t = 0, so that e(0) ≠ 0.

**Nonlinear version.** H = ℝ ⊕ H_0, A′ = 1 ⊕ A, x = (y, u), G(y,u) = (0, Ψ(y) θ(u)), Ψ(e^{−t}) = P(t), θ(u) = u for |u| ≤ r, θ bounded and smooth with bounded derivatives, |θ| ≤ 2r. x_2 = (e^{−t}, 0), x_1 = (e^{−t}, δ e(t)).
‖DG‖ ≤ C‖P‖_∞ + 2r‖Ψ′‖_∞, small. (For y ≤ e^{−t_*}, including y ≤ 0, Ψ = cS.)

**Gevrey classes.** d_k = μ_k^α with α < 1 close to 1 (Σ d_k/μ_k < ∞), cut-offs of Gevrey order s′ > 1 close to 1: order 1/α + s′ − 1. No factorial is lost in q_k because it is a polynomial of degree d_k in s with L_k ~ d_k, and
e^{D(t)} with quadratic D has m-th derivative ≤ (Cμ_k)^m (1 + m/d_k)^{m/2} e^{D}.

## Further questions, only after Theorems 1–3 are written completely
1. **Sharpness.** The sheet's positive theorem covers classes C{M} with (M_l/l!) log-convex and Σ M_{l−1}/M_l = ∞. Does uniqueness fail in every non-quasi-analytic class with (M_l/l!) log-convex? With exact switches of length θ_k the construction seems to need
   Σ a_l log(1/a_l) < ∞, a_l = M_{l−1}/M_l (all Gevrey classes and much more). To reach Σ a_l < ∞ let the remains of block k be switched off gradually until t_* and not inside the k-th interval. If this works, one gets: uniqueness in C{M} if and only if C{M} is quasi-analytic.
2. **Which A?** The construction uses an A with eigenvalues of growing multiplicity. Can one treat every bounded self-adjoint A whose positive spectrum accumulates at 0 (for instance A = diag(2^{−n}), chains running through different eigenvalues), or at least characterize a large natural class? If the positive part of A has closed range, or A ≤ 0, uniqueness is trivial or known; check.
3. If DG is symmetric (G a gradient) and A ≥ 0, backward uniqueness holds by log-convexity: one paragraph, with the exact smoothness needed, only as a remark.
