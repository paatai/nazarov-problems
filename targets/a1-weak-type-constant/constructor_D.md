Curated by Paata Ivanisvili

# N027: finite certificates for upper bounds of C(Q), dyadic intervals (constructor D)

**Status: 29 December 2026, 22:13 PT.** Section 1: PROVED by hand, not yet checked by a second reader. [A] = `targets/a1-weak-type-exact/constructor_A.md`, [R] = `constructor_A_recursion.md` there, [N] = `constructor_A.md` in this folder (nondegeneracy; Corollary 2: g(c,c) ≤ η < Q/2 implies C(Q) ≤ c/(1−(2η/Q)^{1/2})²).

Notation: d = 1, multipliers ±1 (same function as for |ε_J| ≤ 1, sheet N026); z = (a,b), x = (b−a)/2, y = −(a+b)/2; V(z,w,m) = mU(z,w/m); g = U(·,Q); X_p(z) = max_{1≤s≤Q}[U(z,s)+p(Q−s)] for p ≤ 1, i.e. X_p = W_p+pQ in [R]; X_p = g for p ≤ 0. "Line" = horizontal or vertical line; "outside" = outside the open square (0,B)².

## 1. Theorem D1

**Certificates.** Let K, n ≥ 1, h > 0, B = nh, t_i = ih, p_k = k/K. A *certificate* is a family of symmetric matrices X_k(i,j), 0 ≤ k ≤ K, 0 ≤ i,j ≤ n, and numbers A_0 ≥ A_1 ≥ … ≥ A_K ≥ Q such that

(C1) X_k(i,j) = A_k−|t_i−t_j|/2 if i or j is 0 or n; X_k(i,j) ≤ A_k−|t_i−t_j|/2 always; X_k is concave in i and in j;
(C2) X_k(i,j) ≥ p_k(Q−1)−|t_i−t_j|/2+h/4 for |i−j| ≤ 1;
(C3) if 0 ≤ k < ℓ ≤ K and X_ℓ(i′,j′) > p_{ℓ−1}Q for some (i′,j′) with |i′−i| ≤ 1, |j′−j| ≤ 1, then for all l
 2X̂_k(i,(j+l)/2) ≥ X_ℓ(i,j)+X_ℓ(i,l), where X̂_k(i,·) is the linear interpolation at half-integers.

These are finitely many inequalities; if one prescribes where the condition in (C3) holds, they are linear.

**Theorem D1.** (a) *(Soundness.)* If (X_k) is a certificate, then U(t_i,t_j,Q) ≤ X_0(i,j) for all i, j. Hence C(Q) ≤ t_i/(1−(2X_0(i,i)/Q)^{1/2})² for every i ≥ 1 with X_0(i,i) < Q/2.
(b) *(Completeness.)* Let K ≥ 4, h = K^{−2}, B = nh. There is a certificate with
 X_0(i,j) ≤ U(t_i,t_j,Q)+Q²/K+Qθ^N, θ = 1−1/(2Q), N = ⌊log₄(B/(2(t_i+t_j)+2Q+1))⌋, for all i, j with N ≥ 0.
If Q is rational, there is one with rational entries and the same bound at a prescribed point (i,j).
(c) So for every c > C(Q) there is a finite certificate that proves C(Q) ≤ c. If B is so large that θ^N ≤ 1/K at t_i = t_j = the least t_i ≥ C(Q), the bound from (a) is at most (C(Q)+K^{−2})/(1−(2(Q+1)/K)^{1/2})², K > 2(Q+1).

Lower bounds have finite certificates by definition: C(Q) > c if and only if there are finite dyadic data that start at a = b = c, w = Q, m = 1 with E[ω1_{ψ≥0}] > E[|φ|ω]. So C(Q) is enclosed from both sides by finite objects, for every Q > 1.

## 2. Proof of (a)

Extend X_k bilinearly to the cells of [0,B]² and by A_k−|x| to the outside. Put F_0 = X_0 and F_p = X_ℓ−pQ for p ∈ (p_{ℓ−1},p_ℓ]. We show that (F_p) is an admissible family in the sense of [R], Section 1; then W_p ≤ F_p by [R], Theorem 10(a), and p = 0 is the claim.
(i) F_p is concave on lines: inside the square by (C1), since for fixed a the interpolation is a mean of two concave polygons; across the boundary, since X_k = A_k−|x| there and X_k ≤ A_k−|x| inside.
(ii) For min(a,b) ≤ 0: F_p = A_ℓ−|x|−pQ ≥ Q(1−p)−|x|. On the diagonal we need X_ℓ ≥ p(Q−1): outside clear; at a point with local coordinates (α,α) of a diagonal cell the interpolation of −|x| is −hα(1−α) ≥ −h/4, so (C2) is enough.
(iii) Let p < q, q ∈ (p_{ℓ−1},p_ℓ], p ∈ (p_{k−1},p_k] or p = k = 0, P = ½(P₊+P₋) on a line, say a fixed, and F_q(P₊) ≥ 0, so X_ℓ(P₊) ≥ qQ > p_{ℓ−1}Q. We need

Δ := 2X_k(P)−X_ℓ(P₊)−X_ℓ(P₋) ≥ 0.

If k = ℓ, this is concavity. Let k < ℓ. If P is outside or on the boundary of the square, then 2X_k(P) = 2(A_k−|x|) ≥ 2A_ℓ−|x₊|−|x₋|. Let P be inside. As a function of b₊ outside [0,B], Δ is concave (X_ℓ(P₊) is affine there), so we may move b₊ towards the square until b₊ ∈ {0,B}, or away until P is on the boundary; X_ℓ(P₊) > p_{ℓ−1}Q remains true in the first case, because |x₊| decreases. The same for b₋. So let a ∈ I, b₊ ∈ J, b₋ ∈ L with closed grid intervals I, J, L. Δ is affine in a ∈ I and, for fixed a, concave in (b₊,b₋) ∈ J×L; so Δ ≥ its minimum over the eight corners. At one corner of I×J X_ℓ > p_{ℓ−1}Q, so (C3) holds at all four corners of I×J, with every l. Hence Δ ≥ 0. The second claim in (a) is [N], Corollary 2 (trivial if t_i > C(Q)). ∎

## 3. Proof of (b)

**3.1. The truncated function.** Let U^B, V^B be defined as U, V, but let also the leaves with max(a,b) ≥ B count as gain: V^B(z,w,m) = sup{E[ω1_G]−E[|φ|ω]}, G = {ψ ≥ 0}∪{max(a,b) ≥ B}. Then −|x| ≤ U ≤ U^B ≤ s−|x|, and U^B = s−|x| outside: for min(a,b) ≤ 0 this holds for U; if b ≥ B and a ≤ b, move a to b with probability 1−η and to b−(b−a)/η with probability η (η = 2^{−j} → 0), with ω = m on the second part: all leaves count, and the cost is m|x|. Lemma 1 of [A] holds for V^B with the same proof (splitting; concavity on lines for fixed m, also if w moves; V^B does not increase in m; U^B does not decrease in s). Let g^B, X^B_p be formed with U^B. Outside, X^B_p = Q−|x| for all p ≤ 1. So X^B_p is concave on every line with slopes in [−½,½], because these are its slopes near ±∞.

**3.2. The order property.** *If p < q ≤ 1, P = ½(P₊+P₋) on a line and X^B_q(P₊) ≥ qQ, then 2X^B_p(P) ≥ X^B_q(P₊)+X^B_q(P₋).* As X^B_p ≥ g^B (take s = Q), it is enough to show this with g^B in place of X^B_p. For q ≤ 0 it is the concavity of g^B. Let q > 0. From U^B(z,s) ≤ (s/Q)g^B(z) we get g^B(P₊) ≥ qQ and X^B_q(P₊) = g^B(P₊). Let 1 ≤ s ≤ Q, D = Q−s. The splitting of (P,Q,1) into (P₊,Q+D,1+D/Q) and (P₋,s,1) gives 2g^B(P) ≥ (1+D/Q)g^B(P₊)+U^B(P₋,s) ≥ g^B(P₊)+U^B(P₋,s)+q(Q−s). Take the maximum over s.

**3.3. The table.** Let ρ = Q/K+(K+4)h/4, e = (Q−1)ρ+h/4, e_k = e+(K−k)h/4, A_k = Q+e_k,

X_k(i,j) = X^B_{p_k−ρ}(t_i,t_j)+e_k.

(C1) is clear from 3.1. (C2): with s = 1, X^B_p ≥ p(Q−1)−|x| for p ≤ 1 (for p < 0 because g^B ≥ −|x|); so X_k ≥ (p_k−ρ)(Q−1)−|x|+e, and e = ρ(Q−1)+h/4. (C3): let X_ℓ(i′,j′) > p_{ℓ−1}Q, ℓ ≥ 1. The slopes are ≤ ½, so X^B_{p_ℓ−ρ}(t_i,t_j) > p_ℓQ−Q/K−e_ℓ−h ≥ (p_ℓ−ρ)Q, since

ρQ−(Q−1)ρ = ρ = Q/K+h/4+(K−1)h/4+h, i.e. ρQ = Q/K+e_1+h.

By 3.2 (levels p_k−ρ < p_ℓ−ρ), 2X^B_{p_k−ρ}(P) ≥ X^B_{p_ℓ−ρ}(P₊)+X^B_{p_ℓ−ρ}(P₋) at the true midpoint P. Interpolation at a half-integer lowers a concave function with slopes in [−½,½] by at most h/4. So 2X̂_k(P) ≥ X_ℓ(P₊)+X_ℓ(P₋)+2(e_k−e_ℓ)−h/2 ≥ X_ℓ(P₊)+X_ℓ(P₋), because e_k−e_ℓ ≥ h/4. So this is a certificate, and

X_0−g^B = e_0 = (Q−1)[Q/K+(K+4)h/4]+(K+1)h/4 ≤ Q²/K for h = K^{−2}, K ≥ 4.

(Here (K+4)h/4 ≤ 1/(2K), (K+1)h/4 ≤ 5/(16K), and (Q−1)(Q+½)+5/16 ≤ Q².)

**3.4. Truncation.** *Lemma A.* Let ω be a dyadic step weight on I with [ω] ≤ Q, and let E be a union of nodes with |E| ≤ 4^{−N}|I|. Then ω(E) ≤ θ^Nω(I). *Proof.* Induction on N. Let N ≥ 1 and let J be the maximal nodes with |E∩J| > 2·4^{−N}|J|. They cover E, |∪J| ≤ |I|/2, and |E∩J| ≤ 4^{−(N−1)}|J| (look at the parent). As ω ≥ ω(I)/(Q|I|), ω(∪J) ≤ ω(I)−ω(I)/(2Q) = θω(I). In each J use the case N−1. ∎

*Claim:* U^B(z₀,s) ≤ U(z₀,s)+sθ^N, N = ⌊log₄(B/(2(a₀+b₀)+2Q+1))⌋. Take data for U^B that are optimal up to ε ≤ ¼. Follow them until the first exit from (0,B)², at nodes e with probability π_e, position z_e and w_e, m_e ≥ 1; let J be the leaves inside. With v = Σπ_e(w_e−m_e|x_e|)−Σ_Jπ_Jw_J|x_J| we have v ≥ U^B(z₀,s)−ε ≥ −|x₀|−ε. The gain in v is ≤ s, so its cost is ≤ s+|x₀|+ε. Let E₂ be the set of the nodes e with min(a_e,b_e) > 0 (so max(a_e,b_e) ≥ B). If we continue the data for U, a node e ∉ E₂ gives w_e−m_e|x_e| again (up to any small error) and e ∈ E₂ at least −m_e|x_e|. So U(z₀,s) ≥ v−Σ_{E₂}π_ew_e. It remains to estimate |E₂|. Only one coordinate changes in a step, so at an exit with a_e < 0 we have b_e > 0 and |x_e| ≥ |a_e|/2; so the mean of a^−+b^− over all e and J is at most twice the cost, and the mean of a⁺+b⁺ is at most a₀+b₀+2(s+|x₀|+ε) ≤ 2(a₀+b₀)+2Q+1. On E₂ a⁺+b⁺ ≥ B. So |E₂| ≤ 4^{−N}, and Lemma A gives the claim. ∎

Together with 3.3 this is the first statement of (b). *Rational entries:* for every ℓ let M_ℓ be the set of the points (i′,j′) with X_ℓ(i′,j′) > p_{ℓ−1}Q in this certificate. Consider the system: (C1), (C2), X_ℓ ≤ p_{ℓ−1}Q outside M_ℓ, and the inequality in (C3) for all k < ℓ, all l and all (i,j) that have a neighbour in M_ℓ. This is a finite system of linear inequalities with rational coefficients for the X_k(i,j) and A_k; every solution is a certificate, and there is a solution. By (a) X_0(i,j) is bounded below on the set of solutions. So its minimum is attained, and it is attained at a rational point. ∎

**Proof of (c).** Let t_i be the least grid point ≥ C(Q), so U(t_i,t_i,Q) = 0. Choose B (depending on K) with θ^N ≤ 1/K at this point. By (b) X_0(i,i) ≤ (Q²+Q)/K, and (a) gives the bound, which tends to C(Q) for K → ∞. ∎
