Curated by Paata Ivanisvili

# Blind statements D: finite certificates for upper bounds of C(Q) (N027, d = 1)

Setting and claims only. The constructor's proof is in `constructor_D.md`; do not open it.

**Setting.** Dyadic intervals, multipliers ε_J = ±1, Q > 1. Data: a finite dyadic tree on I with step functions φ, ω > 0, ψ = y+Σε_JΔ_Jφ, ⟨φ⟩ = x, ⟨ω⟩ = w, min ω = m, and ⟨ω⟩_J ≤ Q min_J ω for every node J. V(z,w,m) = sup{E[ω1_{ψ≥0}]−E[|φ|ω]}, where z = (a,b), a = −(y+x), b = x−y (so x = (b−a)/2, y = −(a+b)/2; a step changes only one of the numbers a, b). U(z,s) = V(z,s,1), 1 ≤ s ≤ Q; C(Q) = inf{c > 0 : U(c,c,Q) = 0}.

**Facts that may be used.** (1) V(z,w,m) = mU(z,w/m). If (z,w) = ½(z_1+z_2,w_1+w_2), z_1−z_2 is horizontal or vertical, m = min(m_1,m_2), w ≤ Qm, m_i ≤ w_i ≤ Qm_i, then V(z,w,m) ≥ ½ΣV(z_i,w_i,m_i). (2) −|x| ≤ U(z,s) ≤ s−|x|, with equality on the right if min(a,b) ≤ 0; for fixed m the function V is concave along horizontal and vertical segments, also if w changes along them; U(z,s) and U(z,s)/s do not decrease in s. (3) *Least family.* Let (F_p)_{0≤p≤1} be functions on ℝ² such that (i) F_p is concave on horizontal and vertical lines; (ii) F_p ≥ Q(1−p)−|x| if min(a,b) ≤ 0, and F_p ≥ −p if a = b > 0; (iii) F_p(P)+pQ ≥ qQ+½F_q(P₊)+½F_q(P₋) whenever 0 ≤ p < q ≤ 1, P = ½(P₊+P₋), P₊−P₋ is horizontal or vertical, F_q(P₊) ≥ 0. Then U(z,Q) ≤ F_0(z). (4) If 0 < c and U(c,c,Q) ≤ η < Q/2, then C(Q) ≤ c/(1−(2η/Q)^{1/2})².

**Certificates.** K, n ≥ 1, h > 0, B = nh, t_i = ih, p_k = k/K. A certificate is a family of symmetric matrices X_k(i,j), 0 ≤ k ≤ K, 0 ≤ i,j ≤ n, and numbers A_0 ≥ … ≥ A_K ≥ Q such that
(C1) X_k(i,j) = A_k−|t_i−t_j|/2 if i or j is 0 or n; X_k(i,j) ≤ A_k−|t_i−t_j|/2 always; X_k is concave in i and in j;
(C2) X_k(i,j) ≥ p_k(Q−1)−|t_i−t_j|/2+h/4 for |i−j| ≤ 1;
(C3) if 0 ≤ k < ℓ ≤ K and X_ℓ(i′,j′) > p_{ℓ−1}Q for some (i′,j′) with |i′−i| ≤ 1, |j′−j| ≤ 1, then 2X̂_k(i,(j+l)/2) ≥ X_ℓ(i,j)+X_ℓ(i,l) for all l; X̂_k(i,·) is the linear interpolation at half-integers.

**Claim D1.** For every certificate U(t_i,t_j,Q) ≤ X_0(i,j) for all i, j.

**Claim D2.** Let K ≥ 4, h = K^{−2}, B = nh, θ = 1−1/(2Q). There is a certificate with
X_0(i,j) ≤ U(t_i,t_j,Q)+Q²/K+Qθ^N, N = ⌊log₄(B/(2(t_i+t_j)+2Q+1))⌋, for all i, j for which N ≥ 0.
If Q is rational, then for every such (i,j) there is a certificate with rational entries that satisfies this bound at (i,j).

**Claim D3.** Hence for every c > C(Q) there is a finite certificate from which C(Q) ≤ c follows by D1 and (4). If t_i is the least grid point ≥ C(Q) and B is so large that θ^N ≤ 1/K for (i,i), the resulting bound is at most (C(Q)+K^{−2})/(1−(2(Q+1)/K)^{1/2})², for K > 2(Q+1).
