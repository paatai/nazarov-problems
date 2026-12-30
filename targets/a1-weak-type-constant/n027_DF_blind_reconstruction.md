Curated by Paata Ivanisvili

# N027 (dyadic weak-type inequality with A1 weights), statements D and F: blind reconstruction

Start time: Tue Dec 29 10:56:15 PM PST 2026

**Level: 1.** Read: `blind_statements_D.md` (md5 8d0affa24d653583a68175bde9c64e1a), `blind_statements_F.md` (md5 34b8ece0d412cd86026a32009020ae06), for the definitions `blind_inputs/n027_blind_statements.md` and the first page of the sheet N027 (Statement, "Previous results"). No constructor, log, note or audit file was opened.

**Result.** All eight statements are proved as stated; no constant was changed; no level 2 request.

## Status table

| Statement | Status | Level |
|---|---|---|
| D1 | PROVED | 1 |
| D2 | PROVED | 1 |
| D3 | PROVED (fact (4) used as given) | 1 |
| F, Claim 0 | PROVED | 1 |
| F, Claim 1 | PROVED | 1 |
| F, Claim 2 | PROVED | 1 |
| F, Claim 3 | PROVED | 1 |
| F, Claim 4 | PROVED | 1 |

Report completed: Tue Dec 29 11:26:24 PM PST 2026.

## Small tests (Q = 2; floating point, not part of any proof)

(a) Lower bounds g_low of g = U(·,2) from true strategies on grids of step 1/4, 1/8, 1/16: g_low(c,c) > 0 up to c = 4.25, 4.375, 4.4375; so C(2) > 4.4375.
(b) D1: certificates (C1)–(C3) found by linear programming for K = 3 and K = 6, h = ½, n = 16 (largest violation 4·10⁻¹⁴): X_0(i,j) ≥ g_low(t_i,t_j) at all grid points.
(c) D2, Step 4: for K = 16, h = ¼, n = 32 (B = 8) and for K = 8, h = ½, n = 32 (B = 16) the matrices X_k = Y_{q_k}+e_k, computed with a numerical Y_p, satisfy (C1)–(C3) ((C2) is attained with equality, (C3) holds with a margin ≥ 0.12; 2·10⁶ inequalities). The proof of (C1)–(C3) in Step 4 works for every h > 0; h = K^{−2} is needed only for e_0 ≤ Q²/K.
(d) F, Claims 0, 1: 300 random choices of n ≤ 5, t, q: the identities hold up to 10⁻¹³, the slopes of F in a do not increase (error 10⁻¹⁰), |slopes| ≤ ½.
(e) F, Claim 4 in the form C ≥ b(1+2g(a,b)/(b−a)), a < b, b ≥ C, with g_low on the finest grid and b = 4.5: C(2) ≥ 4.470. F, Claim 3 with n = 2 and g_low: C(2) ≥ 4.476 (t_1 = 4, β_1 = 4.4375). Consistent with (a); no contradiction was found.

## 0. Conventions and tools

**0.1 Data.** A *datum* at (z,w,m), z = (a,b), is a finite dyadic tree with step functions φ, ω > 0, signs ε_J, starting value y, with z_root = z, ⟨ω⟩ = w, min ω = m and w_J ≤ Qm_J for every node (w_J = ⟨ω⟩_J, m_J = min_Jω). For a node J: z_J = (a_J,b_J), a_J = −(ψ_J+φ_J), b_J = φ_J−ψ_J, x_J = φ_J = (b_J−a_J)/2. In a step one of a, b is fixed, the other one moves symmetrically: z_J = ½(z_{J₊}+z_{J₋}). At a leaf ψ ≥ 0 iff a+b ≤ 0. Put E₁ = E[ω1_{ψ≥0}], E₂ = E[|φ|ω]; the *payoff* is E₁−E₂, and V(z,w,m) is the supremum of the payoffs. Always E₂ ≥ mE|φ| ≥ m|x|, E₁ ≤ w. V(λ-multiples of ω) gives V(z,λw,λm) = λV(z,w,m). The exchange (φ,ε) → (−φ,−ε) exchanges a and b, so V is symmetric in (a,b). Write g = U(·,Q), |P| for the measure of a node relative to the root.

*Gluing.* If a set of stopping nodes {J} cuts all paths of a datum at (z,w,m), then V(z,w,m) ≥ Σ|J|V(z_J,w_J,m_J) (replace the data in the nodes J by almost optimal ones; nodes above keep w_J ≤ Qm_J). This is fact (1), iterated.

*Midpoint concavity.* A function on a segment that is bounded below and midpoint concave is concave (Bernstein–Doetsch; at the ends by dyadic points).

**0.2 The facts about U.** I use (1), (2) of file D for both files: −|x| ≤ U(z,s) ≤ s−|x|; U(z,s) = s−|x| if min(a,b) ≤ 0; concavity of V(·,·,m) along horizontal and vertical lines (w may change); U(z,s) and U(z,s)/s do not decrease in s. (They are given in D; for F they belong to the recursion proposition. Short proofs are in the appendix, so that nothing depends on the proposition.)

**0.3 Scaling.** Multiplying φ and ψ by λ > 0 maps a datum at (z,w,m) to one at (λz,w,m) with the same E₁ and with E₂ multiplied by λ. So c ↦ g(c,c) ≥ 0 does not increase for c > 0; g is continuous along the diagonal (it is concave and locally bounded in each variable, hence locally Lipschitz). So {c > 0 : g(c,c) = 0} is empty or equal to [C(Q),∞), and the infimum in the definition of C(Q) is a minimum. If C = C(Q) < ∞, then for *every* datum at ((t,t),Q,1), t > 0,

 E₁ ≤ (C/t)E₂ (0.1)

(scale by C/t and use g(C,C) = 0).

## 1. Claim D1 — PROVED (level 1)

I give a direct induction (fact (3) is not needed; with (3) one would use F_p = X_{⌈pK⌉}−pQ and Step 1). It gives a little more: U(t_i,t_j,Q) ≤ X_k(i,j) for every k.

**Step 1 (extension of the matrices to ℝ²).** Let X_k(z), z ∈ [0,B]², be the bilinear interpolation of X_k(i,j) on each square of the grid, and X_k(z) = A_k−|x| outside [0,B]². By (C1) both definitions agree on the boundary of [0,B]². The value of a bilinear interpolation at z is the mean of the values at the corners of the square for a product probability with mean z. Then:

(E1) X_k ≤ A_k−|x| (Jensen for −|x|, and (C1)).

(E2) *X_k is concave on every horizontal and vertical line, with slopes in [−½,½].* For b ∉ (0,B) X_k(·,b) = A_k−|·−b|/2. For b = (1−μ)t_j+μt_{j+1} ∈ (0,B), X_k(·,b) = (1−μ)X_k(·,t_j)+μX_k(·,t_{j+1}) is concave on [0,B] by (C1); outside [0,B] it is A_k−|x| with the slopes ½ (left) and −½ (right); at a = 0 and a = B it is concave because of (E1), with equality at these points.

(E3) *X_k ≥ Q−|x| if min(a,b) ≤ 0; X_k ≥ p_k(Q−1)−|x| everywhere.* The first part, and the second part outside (0,B)², follow from A_k ≥ Q. On the diagonal, at a = b = t_i+λh, (C2) gives X_k ≥ p_k(Q−1)+h/4−2λ(1−λ)h/2 ≥ p_k(Q−1). For 0 < a < b < B concavity in a on [0,b] gives X_k(a,b) ≥ (1−a/b)(Q−b/2)+(a/b)p_k(Q−1) ≥ p_k(Q−1)−(b−a)/2.

(E4) *If k < ℓ, P = ½(P₊+P₋), P₊−P₋ horizontal or vertical, and X_ℓ(P₊) > p_{ℓ−1}Q, then 2X_k(P) ≥ X_ℓ(P₊)+X_ℓ(P₋).*
By symmetry let P_± = (a,b_±), P = (a,b).
 (i) a ∉ (0,B): X_k(P) = A_k−|x(P)| ≥ A_ℓ−½|x(P₊)|−½|x(P₋)|.
 (ii) a ∈ [t_i,t_{i+1}], b₊ ∈ [t_j,t_{j+1}], b₋ ∈ [t_l,t_{l+1}] in [0,B]: some corner (i′,j′) of the square of P₊ has X_ℓ(i′,j′) > p_{ℓ−1}Q. All its corners (i₁,j₁) are within distance 1 of (i′,j′); so (C3) holds for (i₁,j₁) and every l₁. For fixed i₁ ∈ {i,i+1} the function (β₊,β₋) ↦ 2X_k(t_{i₁},½(β₊+β₋))−X_ℓ(t_{i₁},β₊)−X_ℓ(t_{i₁},β₋) is concave on [t_j,t_{j+1}]×[t_l,t_{l+1}] (the last two terms are affine there) and ≥ 0 at the four vertices by (C3) (X_k(t_{i₁},·) is piecewise linear, so its values at half-integer points are X̂_k). So it is ≥ 0. Take the mean over i₁ ∈ {i,i+1} with the weights of a.
 (iii) a ∈ (0,B), b_± arbitrary: let β_± be the point of [0,B] nearest to b_±. By (E2) and the definition outside, X_ℓ(a,b_±) = X_ℓ(a,β_±)−½|b_±−β_±|; so X_ℓ(a,β₊) > p_{ℓ−1}Q, and by (ii) and the slope bound 2X_k(a,b) ≥ 2X_k(a,½(β₊+β₋))−½|b₊−β₊|−½|b₋−β₋| ≥ X_ℓ(P₊)+X_ℓ(P₋).

**Step 2 (induction on the depth of the tree).** For m ≤ w ≤ Qm put H_k(z,w,m) = mX_k(z)−p_k(Qm−w).

*Claim: every datum at (z,w,m) has payoff ≤ H_k(z,w,m) for all k.* For (w,m) = (Q,1) the right side is X_k(z), and D1 follows with k = 0.

*Leaf.* w = m, the payoff is m(1_{a+b≤0}−|x|), and H_k = m(X_k(z)−p_k(Q−1)). By (E3) this is ≥ −m|x|, and it is ≥ m(Q−|x|−(Q−1)) = m(1−|x|) if min(a,b) ≤ 0, in particular if a+b ≤ 0.

*Step.* Let the children of the root have the data (z_±,w_±,m_±) and the payoffs π_±. H_k and the payoff are homogeneous in ω; so let m = m₋ = 1 ≤ m₊. Then w = ½(w₊+w₋) ≤ Q, and by the induction hypothesis, for every index r,

 π₊ ≤ m₊(X_r(z₊)−p_rQ)+p_rw₊, π₋ ≤ X_r(z₋)−p_rQ+p_rw₋, and trivially π₊ ≤ w₊. (1.1)

Fix k. We must show π₊+π₋ ≤ 2X_k(z)−2p_k(Q−w). Put u_r = X_r(z₊)−p_rQ.

*Case 1: u_k ≤ 0.* Then m₊u_k ≤ u_k, and (1.1) with r = k gives π₊+π₋ ≤ X_k(z₊)+X_k(z₋)−2p_kQ+p_k(w₊+w₋) ≤ 2X_k(z)−2p_k(Q−w) by (E2).

*Case 2: u_k > 0.* Let r ≥ k be the largest index with u_k,u_{k+1},…,u_r > 0. If r > k, then X_r(z₊) > p_rQ > p_{r−1}Q and (E4) with ℓ = r applies; if r = k, use (E2). In both cases

 2X_k(z) ≥ X_r(z₊)+X_r(z₋) > p_rQ+X_r(z₋). (1.2)

 (2a) r = K, p_r = 1. By (1.1), π₊ ≤ w₊ and π₋ ≤ X_K(z₋)−Q+w₋. So π₊+π₋ ≤ X_K(z₋)+Q−2(Q−w) ≤ 2X_k(z)−2p_k(Q−w) by (1.2), since Q−w ≥ 0.

 (2b) r < K and p_rQ < X_{r+1}(z₊) (≤ p_{r+1}Q by the choice of r). (E4) with ℓ = r+1 > k: 2X_k(z) ≥ X_{r+1}(z₊)+X_{r+1}(z₋). (1.1) with the index r+1 and m₊u_{r+1} ≤ u_{r+1} gives π₊+π₋ ≤ X_{r+1}(z₊)+X_{r+1}(z₋)−2p_{r+1}(Q−w) ≤ 2X_k(z)−2p_k(Q−w).

 (2c) r < K and X_{r+1}(z₊) ≤ p_rQ. (1.1) with r+1 for z₊: π₊ ≤ −m₊(p_{r+1}−p_r)Q+p_{r+1}w₊ = p_rw₊−(p_{r+1}−p_r)(Qm₊−w₊) ≤ p_rw₊. (1.1) with r for z₋: π₋ ≤ X_r(z₋)−p_rQ+p_rw₋. So π₊+π₋ ≤ X_r(z₋)+p_rQ−2p_r(Q−w) ≤ 2X_k(z)−2p_k(Q−w) by (1.2) and p_r ≥ p_k. ∎

## 2. Claim D2 — PROVED (level 1)

**Step 1 (the box problem).** For a datum let E₁^B = E[ω1_G], where G is the union of the leaves with a+b ≤ 0 or max(a,b) ≥ B. Let V^B(z,w,m) be the supremum of the payoffs E₁^B−E₂, U^B(z,s) = V^B(z,s,1). Clearly V ≤ V^B; homogeneity, the symmetry in (a,b) and gluing hold for V^B with the same proofs. Moreover

 −m|x| ≤ V^B(z,w,m) ≤ w−m|x|, with equality on the right for z ∉ (0,B)². (2.1)

The bounds: V^B ≥ V ≥ −m|x|, E₁^B ≤ w, E₂ ≥ m|x|. Equality for min(a,b) ≤ 0: V^B ≥ V = w−m|x| (0.2). Let max(a,b) ≥ B, say b ≥ B, b ≥ a. If a = b take a tree with φ ≡ 0 (steps with Δφ = 0) and ω with mean w, minimum m: payoff w. If a < b, let k ≥ 1 and take the tree with nodes z_j = (b−2^j(b−a),b), 0 ≤ j ≤ k: for j < k the node z_j has the children (b,b) (a leaf) and z_{j+1}; z_k is a leaf. All leaves have second coordinate b ≥ B, so E₁^B = w. Put ω = m on the leaf z_k, ω = w+2^{1−k}(w−m) on the leaf child of the root, ω = w on the other leaves. The mean is w; the nodes z_j, j ≥ 1, have minimum m and mean ≤ w ≤ Qm. E₂ = m·2^{−k}·2^k(b−a)/2 = m|x|. So the payoff is w−m|x|.

For fixed m, V^B(·,·,m) is concave on {(z,w) : z ∈ line, m ≤ w ≤ Qm} for every horizontal or vertical line: midpoint concavity is gluing with m₊ = m₋ = m, and V^B is bounded below (0.1).

**Step 2 (the functions Y_p).** For 0 ≤ p ≤ 1 let Y_p(z) = sup_{1≤s≤Q}[U^B(z,s)+p(Q−s)]. Then:

(Y1) Y_p is symmetric, concave on horizontal and vertical lines, Y_p ≤ Q−|x| with equality for z ∉ (0,B)², Y_p ≥ p(Q−1)−|x|, and Y_p changes by at most ½δ if one coordinate changes by δ. — Concavity: partial supremum of a function that is concave in (z,s) along the line. The bounds: (2.1) (maximum of s+p(Q−s) at s = Q; lower bound with s = 1). Slopes: on every line Y_p is concave and equals Q−|x| near ±∞, so its slopes are in [−½,½].

(Y2) *If P = ½(P₊+P₋), P₊−P₋ horizontal or vertical, 0 ≤ q ≤ 1 and Y_q(P₊) ≥ qQ, then U^B(P,Q) ≥ ½Y_q(P₊)+½Y_q(P₋).* Since Y_p ≥ U^B(·,Q), the same lower bound holds for Y_p(P), for all p ∈ [0,1].
Proof. Let δ > 0 and s_± ∈ [1,Q] with U_± := U^B(P_±,s_±) ≥ Y_q(P_±)−q(Q−s_±)−δ. Put λ = (2Q−s₋)/s₊ ∈ [1,2Q]. Glue at P₊ the value V^B(P₊,λs₊,λ) = λU₊ and at P₋ the value U₋ = V^B(P₋,s₋,1): the mean of ω is ½(λs₊+s₋) = Q, the minimum is 1. So U^B(P,Q) ≥ ½(λU₊+U₋). Now U₊−qs₊ ≥ Y_q(P₊)−qQ−δ ≥ −δ and (λ−1)s₊ = 2Q−s₊−s₋; hence

 λU₊+U₋ = U₊+U₋+(λ−1)(U₊−qs₊)+q(2Q−s₊−s₋) ≥ Y_q(P₊)+Y_q(P₋)−2δ−2Qδ. Let δ → 0. ∎

**Step 3 (the far boundary costs little).** For r > 0 let M(r) = sup (V^B(z,w,m)−V(z,w,m))/w over z = (a,b), a,b > 0, a+b ≤ r, m ≤ w ≤ Qm. By (2.1) and V ≥ −m|x|, 0 ≤ M(r) ≤ 1, and M does not decrease.

*Claim: if 2r+2Q ≤ B, then M(r) ≤ θM(4r+6Q), θ = 1−1/(2Q).* (2.2)

Let z be as above, m = 1 (homogeneity), δ > 0, and take a datum at (z,w,1) with E₁^B−E₂ ≥ V^B(z,w,1)−δ. Put R = 2r+2Q ≤ B. On every path stop at the first node J for which one of the following holds:
 (s1) min(a_J,b_J) ≤ 0; (s2) a_J,b_J > 0 and a_J+b_J ≥ R; (s3) J is a leaf;
 (s4) a_J,b_J > 0, and the step in J leads to a child whose moving coordinate is < −(2Q+f), f > 0 the fixed coordinate.
Let π_J be the payoff E₁^B−E₂ of the part of the datum in J, normalized by |J|. Then V^B(z,w,1)−δ ≤ Σ|J|π_J, π_J ≤ V^B(z_J,w_J,m_J), and V(z,w,1) ≥ Σ|J|V(z_J,w_J,m_J) by gluing. We estimate D_J := π_J−V(z_J,w_J,m_J) (take the first of (s1)–(s4) that holds).

(s1): V = V^B at z_J, so D_J ≤ 0.
(s3): a_J,b_J > 0 and a_J+b_J < R ≤ B, so the leaf is not in G, π_J = −m_J|x_J| ≤ V(z_J,w_J,m_J), D_J ≤ 0.
(s4): say a moves, f = b_J; the children have a″ < −(2Q+b_J) and a′ = 2a_J−a″. |x″|+|x′| ≥ (b_J−a″)/2+(a′−b_J)/2 = a_J−a″. By (2.1) for the children π_J ≤ w_J−m_J·½(|x″|+|x′|) ≤ w_J−½m_J(a_J+b_J+2Q) ≤ w_J−Qm_J−m_J|x_J| ≤ −m_J|x_J| ≤ V(z_J,w_J,m_J). So D_J ≤ 0.
(s2): the root has a+b ≤ r < R, so J has a parent J^ which is not a stopping node: its coordinates are > 0 with sum < R, and, if a moves, the sibling of J has a-coordinate ≥ −(2Q+b_J). So a_J ≤ 2a_{J^}+2Q+b_J and a_J+b_J ≤ 2(a_{J^}+b_J)+2Q < 2R+2Q = 4r+6Q. Hence D_J ≤ M(4r+6Q)w_J.

Let S be the union of the nodes of type (s2). We get V^B(z,w,1)−V(z,w,1)−δ ≤ M(4r+6Q)·ω(S), ω(S) = Σ_{J⊂S}|J|w_J.

*|S| ≤ ½.* The sum a+b is a martingale: Σ_J|J|(a_J+b_J+2Q) = a+b+2Q ≤ r+2Q. All terms are ≥ 0: in the cases (s2)–(s4) a_J+b_J > 0; in the case (s1) J is not the root, its parent is not a stopping node, so the coordinate that moved is ≥ −(2Q+f) and the other one is f > 0, so a_J+b_J ≥ −2Q. The terms in S are ≥ R+2Q = 2(r+2Q). So |S| ≤ ½.

As ω ≥ 1 and w ≤ Q: ω(S) ≤ w−(1−|S|) ≤ w−½ ≤ w−w/(2Q) = θw. With δ → 0 this is (2.2).

*Iteration.* Let z = (a,b), a,b > 0, r_0 = a+b, r_{ν+1} = 4r_ν+6Q; then r_ν+2Q = 4^ν(r_0+2Q). Let N ≥ 1 be as in D2, 4^N ≤ B/(2r_0+2Q+1). For ν ≤ N−1: 2r_ν+2Q ≤ 2·4^{N−1}(r_0+2Q) ≤ ½B(r_0+2Q)/(2r_0+2Q+1) ≤ B. So (2.2) can be used N times: M(r_0) ≤ θ^N. For N = 0 this is trivial, and for min(a,b) ≤ 0, V^B = V. Hence, for a, b ≥ 0 and N ≥ 0,

 U^B(z,s) ≤ U(z,s)+sθ^N ≤ U(z,Q)+Qθ^N, 1 ≤ s ≤ Q. (2.3)

**Step 4 (the certificate).** K ≥ 4, h = K^{−2}, B = nh. For 0 ≤ k ≤ K put

 e_k = Q(Q−1)/K+(Q−1)h+Qh/4+(K−k)h/4, A_k = Q+e_k, q_0 = 0, q_k = max{0, p_{k−1}−(e_k+h)/Q} (k ≥ 1),
 X_k(i,j) = Y_{q_k}(t_i,t_j)+e_k.

A_k decreases and A_k ≥ Q; 0 ≤ q_0 ≤ q_1 ≤ … ≤ q_K < 1.

(C1): by (Y1), since (t_i,t_j) ∉ (0,B)² if i or j is 0 or n.

(C2): By (Y1) X_k(i,j) ≥ q_k(Q−1)−|t_i−t_j|/2+e_k for all i, j. So we need (p_k−q_k)(Q−1) ≤ e_k−h/4. For k = 0 this is e_0 ≥ h/4. For k ≥ 1, p_k−q_k ≤ 1/K+(e_k+h)/Q, and (1/K+(e_k+h)/Q)(Q−1) ≤ e_k−h/4 is equivalent to e_k ≥ Q(Q−1)/K+(Q−1)h+Qh/4, which is true.

(C3): Let 0 ≤ k < ℓ ≤ K, X_ℓ(i′,j′) > p_{ℓ−1}Q, |i−i′| ≤ 1, |j−j′| ≤ 1, 0 ≤ l ≤ n; P₊ = (t_i,t_j), P₋ = (t_i,t_l), P = (t_i,½(t_j+t_l)). First

 2Y_{q_k}(P) ≥ Y_{q_ℓ}(P₊)+Y_{q_ℓ}(P₋). (2.4)

If q_ℓ = 0, then q_k = 0 and this is concavity. If q_ℓ > 0, then q_ℓQ = p_{ℓ−1}Q−e_ℓ−h; Y_{q_ℓ}(t_{i′},t_{j′}) > p_{ℓ−1}Q−e_ℓ, and by the last part of (Y1), Y_{q_ℓ}(P₊) ≥ Y_{q_ℓ}(t_{i′},t_{j′})−h/2−h/2 > q_ℓQ; so (2.4) follows from (Y2) with q = q_ℓ.
Next, X̂_k(i,½(j+l)) ≥ Y_{q_k}(P)−h/4+e_k: for even j+l this is clear; for odd j+l the left side is the mean of the values at two points at distance h/2 from P, plus e_k, and Y_{q_k} changes by at most ½·h/2. Since e_k−e_ℓ = (ℓ−k)h/4 ≥ h/4,

 2X̂_k(i,½(j+l)) ≥ Y_{q_ℓ}(P₊)+Y_{q_ℓ}(P₋)+2e_k−h/2 = X_ℓ(i,j)+X_ℓ(i,l)+2(e_k−e_ℓ)−h/2 ≥ X_ℓ(i,j)+X_ℓ(i,l).

So this is a certificate. By (2.3), X_0(i,j) = sup_sU^B(t_i,t_j,s)+e_0 ≤ U(t_i,t_j,Q)+Qθ^N+e_0 whenever N ≥ 0, and e_0 ≤ Q²/K, because (Q−1)h+Qh/4+Kh/4 ≤ Q/K is equivalent (multiply by K²) to Q−1+Q/4+K/4 ≤ QK, and QK−K/4 ≥ 4Q−1 ≥ 5Q/4−1 for K ≥ 4.

**Step 5 (rational certificates).** Let Q be rational and fix (i,j) =: (i₀,j₀) with N ≥ 0. Let 𝒫 be the set of the triples (ℓ,i′,j′), ℓ ≥ 1, with X_ℓ(i′,j′) > p_{ℓ−1}Q for the certificate of Step 4. Consider the following finite system for unknown symmetric matrices X_k and numbers A_k: (C1), (C2), A_0 ≥ … ≥ A_K ≥ Q; for (ℓ,i′,j′) ∈ 𝒫 all inequalities in the conclusion of (C3); for (ℓ,i′,j′) ∉ 𝒫, ℓ ≥ 1, the inequality X_ℓ(i′,j′) ≤ p_{ℓ−1}Q. It is a system of linear equations and inequalities with rational coefficients (Q, h, t_i, p_k are rational). It has a solution (Step 4), and every solution is a certificate: the condition in (C3) can hold only for triples in 𝒫. By D1, X_0(i₀,j₀) ≥ U(t_{i₀},t_{j₀},Q) for every solution. So the linear program "minimize X_0(i₀,j₀)" is feasible and bounded; hence it has an optimal solution, and also a rational one (the set of optimal solutions is a nonempty polyhedron given by rational data: the optimal value of a rational program is rational by duality). This rational certificate satisfies X_0(i₀,j₀) ≤ the value in Step 4 ≤ U(t_{i₀},t_{j₀},Q)+Q²/K+Qθ^N. ∎

## 3. Claim D3 — PROVED (level 1; uses fact (4) as given)

Let C(Q) < ∞ (otherwise there is no c > C(Q)). Let K > 2(Q+1); as Q > 1, K > 4. Put h = K^{−2}, let t_i be the least multiple of h with t_i ≥ C(Q), so t_i < C(Q)+K^{−2}. This i depends only on K and Q. Choose n so large that i ≤ n and that N = ⌊log₄(B/(4t_i+2Q+1))⌋ ≥ 0 and θ^N ≤ 1/K; this is possible since B = nh → ∞ and θ < 1.

By 0.3, U(t_i,t_i,Q) = 0. The certificate of D2 satisfies X_0(i,i) ≤ 0+Q²/K+Q/K = Q(Q+1)/K =: η₀, and η₀ < Q/2 because K > 2(Q+1). Conversely, let *only this certificate* be given: D1 gives 0 ≤ U(t_i,t_i,Q) ≤ X_0(i,i) =: η ≤ η₀ < Q/2, and (4) with c = t_i gives

 C(Q) ≤ t_i/(1−(2η/Q)^{1/2})² ≤ (C(Q)+K^{−2})/(1−(2(Q+1)/K)^{1/2})². (3.1)

(The middle term increases with η.) The right side of (3.1) tends to C(Q) as K → ∞. So for given c > C(Q) we can choose K, then n, such that it is ≤ c; the finite certificate then proves C(Q) ≤ c. If Q is rational, the certificate can be chosen with rational entries (D2, for the index (i,i)). ∎

# Statements F

## 4. Claim 0 — PROVED (level 1)

φ > 0 on [0,c), φ is concave and decreasing. The line through (t_i,φ_i) and (t_{i+1},φ_{i+1}) has the slope −q_{i+1}; so its zero is c_{i+1} = t_{i+1}+φ_{i+1}/q_{i+1} = t_i+φ_i/q_{i+1}. Hence c_i−c_{i+1} = φ_i(1/q_i−1/q_{i+1}) > 0 for 1 ≤ i ≤ n−1, and c_n = t_n+0 = c. For the uniform distribution on [0,c] the mean of φ′ is −φ(0)/c = −√Q/c, the mean of φ′² is 1/(2c). So Var(φ′) = 1/(2c)−Q/c², i.e. c = 2Q+2c²Var(φ′). ∎

## 5. Claim 1 — PROVED (level 1)

**Formulas.** On [t_{i−1},t_i], 1 ≤ i ≤ n: φ(a) = q_i(c_i−a), σ(a) = σ_i+q_i²(t_i−a). In particular

 φ_i = q_i(c_i−t_i), φ_{i−1} = q_i(c_i−t_{i−1}), σ_{i−1} = σ_i+q_i²(t_i−t_{i−1}), σ_{i−1}−q_iφ_{i−1} = σ_i−q_iφ_i. (5.1)

For 0 ≤ i ≤ n−1, c_{i+1} ≤ b ≤ c_i put ℓ(b) = σ_i−φ_i²/(b−t_i); here b−t_i ≥ c_{i+1}−t_i = φ_i/q_{i+1} > 0. By (5.1) both possible values at b = c_i, 1 ≤ i ≤ n−1, are σ_i−q_iφ_i, and the value at c_n = c is σ_{n−1}−q_nφ_{n−1} = σ_n−q_nφ_n = 0. So ℓ is a continuous nondecreasing function on [c,∞) with ℓ(c) = 0, ℓ ≥ 0, and for 1 ≤ i ≤ n

 ℓ(c_i) = σ_i−q_iφ_i. (5.2)

The first formula on t_{i−1} ≤ a ≤ t_i, b ≤ c_i is F = q_i²(c_i−a)²−(b−a)(σ_i+q_i²(t_i−a)). The terms with a² cancel; it is affine in a and in b, with

 ∂_aF = D_i(b) := σ_i+q_i²(t_i+b−2c_i), ∂_bF = −σ(a), and F(a,c_i) = −(c_i−a)(σ_i−q_i²(c_i−t_i)) = −ℓ(c_i)(c_i−a). (5.3)

The second formula is F = −ℓ(b)(b−a) for b ≥ c, a ≥ t_i, where c_{i+1} ≤ b ≤ c_i.

**Well defined, continuous.** Let 0 ≤ a ≤ b. If b ≤ c, then b ≤ c_i for all i and the first formula applies. If c_{i+1} ≤ b ≤ c_i, b ≥ c, the second formula applies for a ≥ t_i and the first one for a ≤ t_i (then a ∈ [t_{j−1},t_j] with j ≤ i, b ≤ c_i ≤ c_j). So all points are covered. Overlaps: two first formulas meet for a = t_i and agree, since φ, σ are continuous. Two second formulas meet for b = c_i and agree, since ℓ is well defined. A first formula (index j) and a second one (index i) meet either for a = t_i, j = i, where −(σ_i−φ_i²/(b−t_i))(b−t_i) = φ_i²−(b−t_i)σ_i, or for b = c_{i+1}, j = i+1, where they agree by (5.3). For a = 0 the first formula gives Q−b/2 (φ(0)² = Q, σ(0) = ½), and so does the second one (i = 0: −(½−Q/b)b). So F is well defined, and continuous, being given by continuous functions on finitely many closed sets. On the diagonal F(b,b) = φ(b)² for 0 ≤ b ≤ c, and F(b,b) = 0 for b ≥ c.

**Concavity.** By symmetry it is enough to show that for fixed b ∈ ℝ the function a ↦ F(a,b) is concave on ℝ. For b ≤ 0 it is Q−|a−b|/2. Let b > 0. It is continuous; we list its slopes from left to right.

*a < 0:* the slope is ½.

*0 < a < b.* If b ≤ c, the slopes on the intervals (t_{i−1},t_i)∩(0,b) are D_i(b). If c_{i+1} ≤ b ≤ c_i and b ≥ c, the slopes are D_1(b),…,D_i(b) on (0,t_1),…,(t_{i−1},t_i) and ℓ(b) on (t_i,b). They do not increase:
 – First slope: for b ≤ c_1, ½−D_1(b) = σ_1+q_1²t_1−D_1(b) = q_1²(2c_1−b) > 0. For b ≥ c_1 the first slope is ℓ(b) = ½−Q/b < ½.
 – D_i(b) ≥ D_{i+1}(b) if 1 ≤ i ≤ n−1, t_i ≤ b ≤ c_{i+1}: put u = b−t_i. By (5.1), D_i(b) = σ_i+q_i²u−2q_iφ_i, and (with σ_i = σ_{i+1}+q_{i+1}²(t_{i+1}−t_i), φ_i = q_{i+1}(c_{i+1}−t_i)) D_{i+1}(b) = σ_i+q_{i+1}²u−2q_{i+1}φ_i. So D_i(b)−D_{i+1}(b) = (q_{i+1}−q_i)(2φ_i−(q_i+q_{i+1})u) ≥ 0, because u ≤ φ_i/q_{i+1}.
 – D_i(b) ≥ ℓ(b) if c_{i+1} ≤ b ≤ c_i, i ≥ 1: D_i(b)−ℓ(b) = q_i²u−2q_iφ_i+φ_i²/u = (q_iu−φ_i)²/u ≥ 0.

*a > b.* Now b is the smaller variable, F(a,b) = F(b,a). Write β = b for the fixed smaller variable. If β ∈ [t_{i−1},t_i], β ≤ c, the slope in a is −σ(β) for β < a < c_i. For a > β in (c_{j+1},c_j), where j ≤ i−1 if β ≤ c, and c ≤ c_{j+1} in any case, the second formula gives the slope

 −ℓ(a)−(a−β)φ_j²/(a−t_j)² = −σ_j+φ_j²(β−t_j)/(a−t_j)², (5.4)

which does not increase in a since β ≥ t_j. These slopes fit together continuously: by (5.1) φ_j/(c_j−t_j) = q_j and φ_{j−1}/(c_j−t_{j−1}) = q_j, so at a = c_j (j ≥ 1) the value from the left is −σ_j+q_j²(β−t_j), and from the right −σ_{j−1}+q_j²(β−t_{j−1}) = −σ_j+q_j²(β−t_j); and at a = c_i, β ∈ [t_{i−1},t_i], the value from the right is −σ_{i−1}+q_i²(β−t_{i−1}) = −σ(β). So on a > b the slope does not increase.

*At a = b.* For b ∈ (t_{i−1},t_i], b ≤ c: the slope from the left is D_i(b) = σ(b)−2q_iφ(b), from the right −σ(b). Since |φ′| ≥ q_i on (b,c), σ(b) = ∫_b^cφ′² ≥ q_i∫_b^c|φ′| = q_iφ(b); so D_i(b) ≥ −σ(b). For b > c the slope from the left is ℓ(b) ≥ 0, from the right −ℓ(b) by (5.4). So the slope does not increase at a = b either, and a ↦ F(a,b) is concave. ∎

*Consequence.* F(a,b) ≥ −|x| everywhere: for 0 < a ≤ b, F(0,b) = Q−b/2 and F(b,b) ≥ 0 give F(a,b) ≥ (1−a/b)(Q−b/2) ≥ −(b−a)/2. (5.5)

## 6. Claim 2 — PROVED (level 1; the recursion proposition is not used)

Let F ≥ S at all points with a, b > 0. I use of F only: F is concave in a and in b, F = Q−|x| if min(a,b) ≤ 0, F ≥ −|x| (5.5), and F(c,c) = 0.

*Claim: every datum at (z,w,m) has payoff ≤ mF(z).* For (w,m) = (Q,1) this gives g ≤ F. Induction on the depth of the tree.

*Leaf.* w = m; the payoff is m(1_{a+b≤0}−|x|). If min(a,b) ≤ 0, mF(z) = m(Q−|x|) ≥ m(1−|x|). If a,b > 0, the payoff is −m|x| ≤ mF(z).

*Step.* If min(a,b) ≤ 0, the payoff is ≤ w−m|x| ≤ m(Q−|x|) = mF(z). Let a, b > 0. Let the children have the data (z_±,w_±,m_±) and the payoffs π_±; z = ½(z_++z_-), and z_+−z_- is horizontal or vertical. By homogeneity and up to the names let m = m₋ = 1 ≤ m₊. Then ½(w₊+w₋) = w ≤ Q, w₋ ≤ Q. By induction π₊ ≤ m₊F(z₊), π₋ ≤ F(z₋).

(i) *m₊ = 1 or F(z₊) ≤ 0.* Then π₊ ≤ F(z₊), and ½(π₊+π₋) ≤ ½(F(z₊)+F(z₋)) ≤ F(z).

(ii) *F(z₊) > 0 and g(z₊) ≤ 0.* Since U does not decrease in s, π₊ ≤ V(z₊,w₊,m₊) = m₊U(z₊,w₊/m₊) ≤ m₊g(z₊) ≤ 0 < F(z₊). Again ½(π₊+π₋) ≤ ½(F(z₊)+F(z₋)) ≤ F(z).

(iii) *g(z₊) > 0.* Put p = g(z₊)/Q; 0 < p ≤ 1, as g ≤ Q. Since U(z₊,s)/s does not decrease in s, π₊ ≤ m₊U(z₊,s₊) ≤ m₊(s₊/Q)g(z₊) = pw₊ with s₊ = w₊/m₊ ≤ Q. Moreover π₋ ≤ V(z₋,w₋,1) = U(z₋,w₋) and w₊ = 2w−w₋ ≤ 2Q−w₋. Hence

 ½(π₊+π₋) ≤ ½[p(2Q−w₋)+U(z₋,w₋)] = ½g(z₊)+½[U(z₋,w₋)+p(Q−w₋)] ≤ ½g(z₊)+½X_p(z₋) ≤ S(z) ≤ F(z).

This proves the claim. So g ≤ F on ℝ². Finally 0 = −|x| ≤ g(c,c) ≤ F(c,c) = 0, so g(c,c) = 0 and C(Q) ≤ c. ∎

*Remark.* So Claim 2 holds for every function F with the four properties listed at the beginning, not only for the functions F of Claim 1.

## 7. Claim 4 — PROVED (level 1; before Claim 3, because Claim 3 uses it)

Let C = C(Q) < ∞ (for C(Q) = ∞ there is nothing to prove). I show more:

*If a < b, b > 0, then E₁ ≤ (C/b)E₂ for every datum 𝔡 at ((a,b),Q,1).* (7.1)

(7.1) implies Claim 4: let 0 ≤ a < b, b ≥ C. As E₂ ≥ |x| = ½(b−a), every payoff is E₁−E₂ ≤ −(1−C/b)E₂ ≤ −½(1−C/b)(b−a); take the supremum. For a = b: g(b,b) = 0 as b ≥ C.

**Proof of (7.1).** Let 𝔡 have the values E₁, E₂. Idea: build from 𝔡 a datum at ((b,b),Q,1) in which 𝔡 is reached with probability 2^{−k} but with weight ρ^k𝔡, ρ := 2−1/Q > 1, and apply (0.1). Let k ≥ 1 and

 a′ = b+(b−a)/(2^k−1) > b, y_j = a′−2^j(a′−b), 0 ≤ j ≤ k; y_0 = b, y_k = a, y_j = ½(a′+y_{j+1}).

*Tree:* for 0 ≤ j < k the node N_j = (y_j,b) has the children (a′,b), a leaf, and N_{j+1} = (y_{j+1},b) (a horizontal step). In N_k = (a,b) continue with 𝔡. *Weight:* ω = ρ^j on the leaf child of N_j; in N_k the weight of 𝔡 multiplied by ρ^k. Then N_j has mean Qρ^j and minimum ρ^j: this is true for j = k, and if it is true for j+1, the mean in N_j is ½(ρ^j+Qρ^{j+1}) = ½ρ^j(1+2Q−1) = Qρ^j, the minimum min(ρ^j,ρ^{j+1}) = ρ^j. So all conditions w ≤ Qm hold, and we have a datum at ((b,b),Q,1).

On the leaves (a′,b), a′+b > 0, so ψ < 0, and |φ| = ½(a′−b). The leaf child of N_j has probability 2^{−j−1}. With θ = ρ/2 = 1−1/(2Q) the new datum has

 E₁′ = θ^kE₁, E₂′ = θ^kE₂+Σ_{j=0}^{k−1}2^{−j−1}ρ^j·½(a′−b) ≤ θ^kE₂+¼(a′−b)/(1−θ) = θ^kE₂+½Q(b−a)/(2^k−1).

By (0.1) with t = b, E₁′ ≤ (C/b)E₂′. Divide by θ^k: E₁ ≤ (C/b)[E₂+½Q(b−a)/((2^k−1)θ^k)]. Since (2θ)^k = ρ^k → ∞, the last term tends to 0 as k → ∞. ∎

*Remark.* (7.1) contains C(Q) ≥ 2Q: for a = 0, (A2) gives data with E₁ → Q, E₂ → b/2.

## 8. Claim 3 — PROVED (level 1)

Put L_i(β) = φ_i²−(β−t_i)σ_i, 0 ≤ i ≤ n−1. *Claim:* g(t_i,c_{i+1}) ≥ L_i(c_{i+1}) for i = 0,1,…,n−1. (8.1)

*i = 0:* t_0 = 0, g(0,β) = Q−β/2 = L_0(β) for β ≥ 0.

*i−1 → i, 1 ≤ i ≤ n−1.* We know g(t_{i−1},c_i) ≥ L_{i−1}(c_i). On the horizontal line b = c_i consider t_{i−1} < t_i < c_i. By (5.1), as in (5.3), L_{i−1}(c_i) = −ℓ(c_i)(c_i−t_{i−1}) and L_i(c_i) = −ℓ(c_i)(c_i−t_i): indeed L_i(c_i) = φ_i²−(c_i−t_i)σ_i = (c_i−t_i)(q_iφ_i−σ_i), L_{i−1}(c_i) = (c_i−t_{i−1})(q_iφ_{i−1}−σ_{i−1}), and σ_{i−1}−q_iφ_{i−1} = σ_i−q_iφ_i = ℓ(c_i). Since g(c_i,c_i) ≥ 0 and g is concave in a,

 g(t_i,c_i) ≥ ((c_i−t_i)/(c_i−t_{i−1}))·g(t_{i−1},c_i) ≥ −ℓ(c_i)(c_i−t_i) = L_i(c_i).

By hypothesis g(t_i,β_i) ≥ L_i(β_i) for some β_i ∈ [0,c_{i+1}]. As β_i ≤ c_{i+1} < c_i, L_i is affine and g(t_i,·) is concave, g(t_i,β) ≥ L_i(β) for all β ∈ [β_i,c_i], in particular for β = c_{i+1}. This is (8.1) for i.

*Conclusion.* For i = n−1: c_n = c, and L_{n−1}(c) = −ℓ(c)(c−t_{n−1}) = 0 by (5.2). So g(t_{n−1},c) ≥ 0, where 0 ≤ t_{n−1} < c. If C(Q) < c, then Claim 4 with a = t_{n−1}, b = c would give g(t_{n−1},c) ≤ −½(1−C(Q)/c)(c−t_{n−1}) < 0, a contradiction. So C(Q) ≥ c. ∎

## 9. Notes

**Dependence.** D1: only the definitions (neither (2) nor (3) is used). D2: facts (1), (2), and D1 for the rational certificates. D3: D1, D2 and fact (4). F: Claim 2 uses the monotonicity of U(z,s) and U(z,s)/s; Claim 4 uses only gluing and scaling; Claim 3 uses Claim 4, concavity of g and g ≥ −|x|. Facts (1), (2) are proved in the appendix. **The only quoted fact is (4), used in D3; I did not reprove it.**

**Main ideas.** D1: bilinear extension; induction on the tree with the bounds mX_k(z)−p_k(Qm−w), and the case distinction by the first index r+1 with X_{r+1}(z₊) ≤ p_{r+1}Q. D2: stop the martingale at the far boundary and give it there the best possible value; the functions sup_s[U^B(z,s)+p(Q−s)] at shifted levels q_k = p_{k−1}−(e_k+h)/Q plus a decreasing shift e_k form a certificate; the sum a+b grows by the factor 4 with probability ≤ ½, so at most the part θ of the weight reaches the next scale. F, Claim 4: a chain of k dyadic steps carries the weight fraction θ^k to (a,b) at a cost O(2^{−k}), and 2θ > 1. F, Claim 3: concavity along the lines a = t_i and b = c_i, and a contradiction to Claim 4 at the point (t_{n−1},c).

**Slightly stronger than stated.** U(t_i,t_j,Q) ≤ X_k(i,j) for all k in D1. In D2, N may be replaced by the largest N with 2·4^{N−1}(t_i+t_j+2Q) ≤ B+2Q. (7.1): E₁ ≤ (C(Q)/max(a,b))E₂ for all data at ((a,b),Q,1). Claim 2 holds for every F that is concave in a and in b, equals Q−|x| for min(a,b) ≤ 0, is ≥ −|x| and vanishes at (c,c).

**Conventions that I fixed.** C(Q) = ∞ is allowed in F, Claims 3, 4 (then both are trivial). "min" in the definition of C(Q) is justified in 0.3 if C(Q) < ∞.

## Appendix. Short proofs of the facts (2) (for completeness)

"Splitting with φ constant" means steps with Δφ = 0; with them ω can be given any mean w and minimum m, m ≤ w ≤ Qm (one step: ω = 2w−m and ω = m).

(A1) *Bounds.* E₂ ≥ m|x|, E₁ ≤ w give V ≤ w−m|x|. For V ≥ −m|x| let a ≤ b (symmetry). If a = b take φ constant: payoff ≥ 0. If a < b take the tree and the weight of Section 2, Step 1 (nodes (b−2^j(b−a),b), leaf children (b,b) with φ = 0, last leaf with ω = m and probability 2^{−k}): E₂ = m|x|, E₁ ≥ 0.

(A2) *V = w−m|x| if min(a,b) ≤ 0.* Let a ≤ b, a ≤ 0. If a = b take φ constant; ψ = −a ≥ 0, payoff w. If a < b take the tree that moves b: nodes z_j = (a,a+2^j(b−a)), 0 ≤ j ≤ k, the children of z_j are the leaf (a,a) and z_{j+1}. On the leaves (a,a): φ = 0, ψ = −a ≥ 0. With the weight of Section 2, Step 1 (ω = m on z_k): E₂ = m|x|, E₁ ≥ w−2^{−k}m. Let k → ∞.

(A3) *Concavity:* gluing with m₊ = m₋ = m, and the lower bound in (A1).

(A4) *V(z,w,m) does not increase in m ∈ [w/Q,w]; so U(z,s)/s = V(z,w,w/s)/w does not decrease in s.* Let a datum at (z,w,m) be given and w/Q ≤ m′ < m. From the root go down to a leaf L, always to a child with the smaller mean w_J; then w_J ≤ w ≤ Qm′ on this path. Split L with φ constant into pieces of relative measure ½, ¼, …, 2^{−k}, 2^{−k}; put ω = m′ on the last piece, ω = w_L+2^{1−k}(w_L−m′) on the first one, ω = w_L on the others. The mean on L is w_L; the smaller nodes in L that contain the last piece have mean ≤ w_L ≤ Qm′; the nodes on the path have minimum m′ and w_J ≤ Qm′; all other nodes are unchanged. This is a datum at (z,w,m′) with the same payoff, since φ, ψ are constant on L.

(A5) *V(z,w,m) does not decrease in w ∈ [m,Qm].* Let a datum at (z,w,m) be given, w < w′ ≤ Qm. Choose w′_J from the root downwards: w′_root = w′; if w_J ≤ w′_J ≤ Qm_J, choose w′_{J±} ∈ [w_{J±},Qm_{J±}] with mean w′_J; this is possible because the means of the lower and of the upper bounds are w_J ≤ w′_J and ½Q(m_{J₊}+m_{J₋}) ≥ Qm_J ≥ w′_J. In a leaf L we have ω = w_L = m_L and w_L ≤ w′_L ≤ Qw_L. If φ_L = 0, split L once, ω = w_L and ω = 2w′_L−w_L. If φ_L ≠ 0, continue the tree in L as in (A2) by moving the larger one of a_L, b_L: leaf children with φ = 0 and ψ = ψ_L+|φ_L|, and a last leaf of relative measure 2^{−k} with φ = 2^kφ_L; put ω = w_L on the last leaf and ω = w̃ on the rest of L, where w̃ ≥ w′_L makes the mean on L equal to w′_L. In all cases the minimum on L is still w_L, the nodes in L that contain the last leaf have means ≤ w′_L ≤ Qw_L, and the nodes J above L have the old minimum m_J and the mean w′_J ≤ Qm_J. So we have a datum at (z,w′,m). In L, E₂ is unchanged (|φ_L|w_L), and E₁ decreases by at most 2^{−k}w_L (if ψ_L ≥ 0, then ψ ≥ 0 on L outside the last leaf). Let k → ∞. ∎

