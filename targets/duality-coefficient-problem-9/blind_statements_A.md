Curated by Paata Ivanisvili

# Statements for blind reconstruction: FD-Q3, target 9, constructor A

Only the setting and the claims. No proofs, no hints.

## Setting

K ⊂ B_2^m (Euclidean unit ball of R^m) is compact, convex and symmetric, |·| the Euclidean norm. d(K) = min_b max_{v∈K}Σb_j|v_j|, L(K) = max_a min{λ ≥ 0 : some v ∈ λK has |v_j| ≥ a_j for all j}; a, b run through the unit vectors with entries ≥ 0. h_K(z) = max_{v∈K}⟨v,z⟩. e = (e_j) are independent random signs. log*(m) is the number of times the logarithm has to be applied to m until the result is ≤ 1.

*You may use* (Theorem B of target 7): there is an absolute constant C such that for K with d(K) ≥ c, a ≥ 0, |a| ≤ 1, scalars z_j and 0 < V ≤ 1 some v ∈ Cc^{−6}ln(e/V)K has Σ{a_j² : |z_j+v_j| < a_j} ≤ V; in particular L(K) ≤ Cd(K)^{−6}ln(em).

## Claims

**Theorem A.** There are absolute constants ε_0, C > 0 such that for 0 < ε ≤ ε_0, all m and all K with d(K) ≥ 1−ε: L(K) ≤ C(ln(em))^{Cε}.

**Theorem B.** Correction game, 0 < η ≤ 1/2, ‖u‖ = (m^{−1}Σu_j²)^{1/2}: the state is x ∈ R^m, at the start x = 0. One move: the solver chooses β ∈ [0,∞)^m and pays ‖β‖; the adversary, who knows x and β, names u ∈ R^m with ‖|u|−β‖ ≤ η‖β‖; the solver replaces x by x+u or by x−u, as he likes. He has won when |x_j| ≥ 1 for all j. Claim: there is c(η) > 0 such that for all m every winning strategy has worst-case total cost at least c(η)(ln m)^{η²/24}. (Any exponent cη² with an absolute c > 0 counts as a full confirmation.)

**Theorem C.** For 0 < c, δ ≤ 1 there is C(c,δ) such that for all m, all K with d(K) ≥ c and all a ≥ 0 with |a| ≤ 1 there are k ≤ log*(m)+C(c,δ) and v^1 ∈ C(c,δ)K, v^i ∈ δ2^{−i}K (2 ≤ i ≤ k) with max_{i≤k}|v^i_j| ≥ a_j for all j.

**Proposition 5.** For every τ ∈ (0,1) there are ε(τ) > 0, C(τ) < ∞ such that for all m, all K with d(K) ≥ 1−ε(τ), all nonempty J ⊂ {1,…,m} and b = |J|^{−1/2}1_J: E dist((e_jb_j)_j, C(τ)K) ≤ τ.

**Proposition 7.** (a) For compact convex symmetric K_i ⊂ B_2^{m_i} let K_1∘K_2 be the convex hull of all matrices (u_jw^j_k), u ∈ K_1, w^1,…,w^{m_1} ∈ K_2. Then K_1∘K_2 ⊂ B_2^{m_1m_2} and d(K_1∘K_2) ≥ d(K_1)d(K_2). (b) If for a body K_0 and numbers q, κ, α ∈ (0,1], A ≥ 1 there are for every n bodies K^{(n)} ⊂ B_2^{m_n} with ln(em_n) ≤ A^n, d(K^{(n)}) ≥ q^n, L(K^{(n)}) ≥ (κL(K_0)^α)^n, then L(K_0) ≤ (Aq^{−6}/κ)^{1/α}.
