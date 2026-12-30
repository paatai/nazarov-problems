Curated by Paata Ivanisvili

# N149, all weights: an exact local condition (constructor A)

Started 2026-12-29 17:42 PT. Problem: problems/N149-… (Jacobi counterpart of Simon's higher-order Szegő conjecture).

Status line: NOT PART OF THE REPORT: working notes, partly superseded; the report is constructor_A.md.

## Plan
1. Circle: complete proof of the local condition (Theorem D of the by-product), checked critically.
2. Line: value function on the class of half-line matrices; minimizer of Λ_A with given first coefficients; local estimate; theorem.
3. Explicit form of Ψ_A; examples; ℓ^p question for all weights.
4. Literature.

## Log
- 2026-12-29 17:42 PT: read briefs, sheet N149, Sections 0, 1, 12 of the by-product.

## Working notes 1 (2026-12-29 18:17 PT) [heuristic until proved below]
Notation: d = deg A, σ spectral measure of J, m(λ)=∫dσ/(x−λ), ξ = (1/π) arg m(x+i0) ∈ [0,1] (Krein), dν_A = A√(4−x²)dx/2π, F_A eigenvalue cost, Φ polynomial of the sum rule (Φ' = polynomial part of A√(λ²−4)).
- (N1) EXACT FORMULA: Λ_A(J) = const − ½∫(ξ−1_{x>0})Φ' dx + ∫_{-2}^2 (−log sin πξ) dν_A + ½∫_{|x|>2} F_A |dξ|.
  The linear term depends only on the first d+2 coefficients; the other two terms are CONVEX in ξ; fixing the first n coefficients of J is a LINEAR constraint on ξ (moments of ξ of order < n). Outside [−2,2] ξ takes the values 0,1 only (jumps at poles and zeros of m).
- (N2) Window: the local term has d+1 consecutive entries of dj, so the state has L = d = deg A entries (same length as b(S)).
- (N3) Critical points: cot πξ = P/(A√(4−x²)), P = −Φ' + (deg ≤ d−1); m* = (P+A√(λ²−4))/(2ρ), 4ρη = P²−A²(λ²−4); equivalently, for the matrix continued by the free one to the left, f = B/A_B with |A_B|² = W_A+|B|², W_A = 4sin²θ A(2cos θ), deg B ≤ d−1, A_B may have real zeros in the disc (= eigenvalues).
- (N4) If A(±2) ≠ 0: near J_0 the Lagrangian is minimized by "no eigenvalues", so convexity gives existence, uniqueness, and the lower bound also against competitors WITH eigenvalues. The line version works (to be written out).
- (N5) If A vanishes at 2 (or −2): in the scaling limit (KdV energy, A=(2−x)^2, V = −2(log(X³+c))'') the critical points with given data (V,V') are NOT unique: the Jacobian is −144(4X³+c)/(X³+c)^4, it changes sign in the regular region if c>0. So the minimizer can jump (cut locus). Ψ_A is then not continuous; the statement needs care for zeros at ±2.

## Working notes 2 (2026-12-29 18:30 PT) [sketch; proofs to be written out]
Numerics (KdV limit of A=(2−x)^2) confirm (N5): in a small sector of the data there are three critical points and the energies of two of them cross. So the TRUE value function has a cut locus if A(2)A(−2)=0.

WAY OUT: use another potential. For a probability measure σ on ℝ (compact support, any spectrum) let F⁰(σ) = ∫_{-2}^2 −log(2πσ'/√(4−x²)) dν_A ("entropy only, eigenvalues cost nothing"); convex. V_-(s) = min F⁰ over all σ with the first d = deg A coefficients s = (q_0,p_1,…,q_{k−1},p_k), k = d/2.
- (N6) F⁰(J) = const + ℓ(ξ) + ∫ −log sin πξ dν_A − ½∫_{|x|>2} A√(x²−4) |Δ| dx, and t(J) + F⁰(J^{(1)}) = the same with + instead of −. Here ℓ linear, Δ = ξ − 1_{x>0} outside [−2,2]. Both are convex in ξ, constraints linear.
- (N7) e(s, next pair) := t + V_-(s') − V_-(s) satisfies e ≥ 0, sum telescopes, and with V_+(s) = min over s-data of t+F⁰(J^{(1)}), G = V_+ − V_- ≥ 0, Ψ = next pair of the minimizer of V_+:
   c|next − Ψ(s)|² ≤ e,  G(s) ≤ e,  e ≤ G(s) + C|next − Ψ(s)|²   near J_0.
  Hence for EVERY polynomial A ≥ 0:  Λ_A(J) < ∞ ⟺ dj → 0 and Σ_n ( |next_n − Ψ_A(s_n)|² + G_A(s_n) ) < ∞.
- (N8) If A(±2) ≠ 0 then G_A = 0 near 0: one-term condition as expected.
- (N9) For A(2)A(−2) = 0: G_A(s) counts the eigenvalues ("Σ F_A(b_j) − F_A(a_j)") of the minimizers. With Ψ^∞ = next pair of the minimizer among J with spectrum in [−2,2] the condition Σ|next − Ψ^∞(s_n)|² < ∞ is SUFFICIENT for every A; it is also necessary if Claim E: |Ψ_A − Ψ^∞|² ≤ C G_A near 0. Claim E holds in the KdV limit for A=(2−x)^2; general case open at the moment.
So the line version WORKS for all A (with the extra term G_A if A vanishes at 2 or −2).

## Working notes 3 (2026-12-29 18:44 PT) [plan of the final text]
Final form of the main theorem (algebraic version). WLOG all zeros of A lie in [−2,2] (comparison of weights), d = deg A = 2k.
 s = (q_0,p_1,…,q_{k−1},p_k) near the free data. ρ_s = unique maximizer of ∫log(ρ/A)dν_A − L_s(ρ) over polynomials ρ ≥ 0 on ℝ, deg ≤ d (L_s moment functional). KKT: σ_s = A√(4−x²)/(2πρ_s) dx + masses at real zeros of ρ_s has the data s and minimizes F⁰. J_s its matrix, Ψ_A(s) = its next pair, g_A(s) = Σ F_A(eigenvalues of J_s) − Σ F_A(eigenvalues of J_s^{(1)}) ≥ 0 (= 0 near the free data if A(±2) ≠ 0).
 THEOREM: J ∈ 𝒥: Λ_A(J)<∞ ⟺ p_n→1, q_n→0, Σ_n |(q_{n+k},p_{n+k+1}) − Ψ_A(q_n,p_{n+1},…,p_{n+k})|² < ∞ and Σ_n g_A(q_n,…,p_{n+k}) < ∞.
 Proof ingredients (all short): (S1) t + F⁰(σ_1) = F⁰(σ) + D(ξ); (S2) F⁰ = S(ξ) − ½ℓ(ξ) − ½D(ξ); midpoint convexity of −log sin πξ (gain π²/8 |ξ¹−ξ²|²); bathtub bound (∫_out A|Δ|)² ≤ C∫_out A√(x²−4)|Δ|; Boole's identity to compare D(J^{(1)}) ≤ C·D(J).
 Claim E (pointwise |Ψ_A−Ψ^∞|² ≤ C G_A) is FALSE in general (already for (2−x)^2 very near the threshold), so the second term cannot be removed pointwise.
Classification of weights with an ℓ^p characterization (to be proved): "(r2) and dj ∈ ℓ^r" is exact for some r iff (a) no zeros in [−2,2]; (b) all zeros double (r=4); (c) zeros exactly ±2 with equal multiplicity μ (r=μ+2); (d) only zero 2 (or only −2) with multiplicity 4 (r=6). New: (d) positive, and all negative cases not covered by Theorems 3, 7, 18.
