Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) of the statements of target `nodal-domain-tail` (N093)

22 December 2026. Started 03:23 PT, first version 04:03 PT; time of this version: see the end of the file.

Only `blind_statements_A.md` (md5 07c5b80a558e3ec68360d636076b8d07) was read in the target folder. Not opened: the constructor, audit, sketch, note and code files of the target, the sheet N093, the git history. The literature search (Section 10) was made after Sections 1–9 were on file.

## Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Proposition C: c k^{−η} ≤ P{n(𝒞) ≥ k} ≤ C k^{−η} | **VALID** | Sections 2, 3 |
| Theorem A, diameter: exponent −η | **VALID** | Sections 4–6 |
| Theorem A, volume: exponent −η/(2−η) | **VALID** | Section 7 |
| Proposition B(i): probability ≥ 1/(4R) | **VALID** (the proof gives 1/⌈R/1.9⌉) | Section 8 |
| Proposition B(ii): lower bounds R^{−1−ε}, t^{−1−ε} | **VALID** (the condition a > 0 is used only to exclude a constant field) | Section 8 |

No correction of a statement is needed. All proofs below are my own; imported facts: Rice's formula for the first two factorial moments of upcrossings, Kahane–Fernique type tails for suprema (elementary form), convergence of null arrays to Poisson processes.

**Conventions.** C, c > 0 denote constants that may change from line to line; they do not depend on R, T, k. p(u) = e^{−u²/2}; for t ≥ 1 let u(t) ≥ 0 be the level with p(u(t)) = 1/t. "Superpolynomially small" means O(R^{−N}) for every N.

## 1. Deterministic facts on sets {f(x) > h(y)}

Let f, h: ℝ → ℝ be continuous, Ω = {(x,y): f(x) > h(y)}, (x₀,y₀) ∈ Ω, G the component of Ω that contains (x₀,y₀), and I, J the projections of G to the axes.

*Exploration.* Let M₀ ≥ f(x₀), m₀ ≤ h(y₀). For k ≥ 1 let I_k be the component of {f > m_{k−1}} that contains x₀ and M_k = max(M_{k−1}, sup_{I_k}f) ("column phase"), then J_k the component of {h < M_k} that contains y₀ and m_k = min(m_{k−1}, inf_{J_k}h) ("row phase"). All sequences are monotone; write I_∞ = ∪I_k etc.

**Lemma 1.1.** G ⊂ I_∞ × J_∞.
*Proof.* Otherwise a path in G from (x₀,y₀) has a first point (x,y) outside the open rectangle I_∞ × J_∞. By symmetry let x be an endpoint of I_∞; y ∈ closure(J_∞), so h(y) ≥ m_∞ = lim m_k. The endpoints x_k of I_k on this side satisfy f(x_k) = m_{k−1} and x_k → x (or x_k = x for large k). So f(x) = m_∞ ≤ h(y), in contradiction to (x,y) ∈ Ω. ∎

**Lemma 1.2 (crosses).** Suppose that x* ∈ I′, y* ∈ J′ for intervals I′, J′, that f(x*) > h on J′ and f > h(y*) on I′. Then the cross {x*} × J′ ∪ I′ × {y*} is a connected subset of Ω. In particular, if (x*,y*) ∈ G, then I′ ⊂ I and J′ ⊂ J. (Obvious.)

**Lemma 1.3 (bounded components).** Let G be bounded. Then the exploration with M₀ = f(x₀), m₀ = h(y₀) stops after finitely many phases with I_∞ = I, J_∞ = J. M := sup_I f is attained in I, m := inf_J h is attained in J; f > m on I with equality at both endpoints, h < M on J with equality at both endpoints; and {x*} × J ⊂ G for every x* ∈ I with f(x*) = M, I × {y*} ⊂ G for every y* ∈ J with h(y*) = m.
*Proof.* By induction with Lemma 1.2, I_k ⊂ I and J_k ⊂ J, and the maximum of f over the compact interval closure(I_k) is attained in I_k, because f = m_{k−1} < f(x₀) at the endpoints; similarly for J_k. With Lemma 1.1, I_∞ = I and J_∞ = J. Between the points where two successive strict records M_k < M_{k+1} are attained there is an endpoint of I_k, where f = m_{k−1} ≤ h(y₀) < f(x₀). By uniform continuity of f on the bounded set I there are only finitely many records, and in the same way for h. So the exploration stops, and the rest is read off from the last two phases. ∎

*Monotonicity.* If f ≤ f̃ and h ≥ h̃, M₀ ≤ M̃₀ and m₀ ≥ m̃₀, then the exploration of (f̃,h̃) contains the exploration of (f,h) at every phase. We say that it is *more favourable*.

## 2. The chain and its martingale

**Definition.** States are (ξ,ζ;P,Q) with 0 ≤ ξ ≤ P, 0 ≤ ζ ≤ Q; σ = P+Q. For 0 ≤ ξ ≤ P let R_{ξ,P} ≥ 0 be the random variable with
  P(R_{ξ,P} ≤ q) = ((q+ξ)/(q+P))² (q ≥ 0).
Column phase: (ξ,ζ;P,Q) → (P,ζ;P,Q′), Q′ = max(Q,R_{ξ,P}). Row phase: (ξ,ζ;P,Q) → (ξ,Q;P′,Q), P′ = max(P,R_{ζ,Q}). The chain X₀, X₁, … alternates column and row phases with independent variables R. The states (P,Q;P,Q) are absorbing (R_{P,P} = 0); they are called *dead*.

(Meaning: P^{−1} is the rate of the obstacles for the columns at the present level, ξ^{−1} the rate at the level at which the columns were explored last; ξ = 0 means "not yet explored". Q^{−1}, ζ^{−1} are the same for the rows.)

**The function 𝒰.** Let a₀ = 1, a₁ = a₂ = 2, σ = P+Q, A = P+ζ, B = Q+ξ and
  𝒰(ξ,ζ;P,Q) = −Σ_{i,j=0}^{2}a_ia_jΓ(4−η−i−j)A^{2−i}B^{2−j}σ^{η−4+i+j}, η = (5−√(13+4√5))/2.

**Lemma 2.1.** (a) 0 ≤ 𝒰 ≤ Cσ^η, and 𝒰 = 0 exactly at the dead states. (b) 𝒰 ≥ c₀σ^η if P−ξ ≥ σ/8 or Q−ζ ≥ σ/8. (c) ∂_Q𝒰(ξ,ζ;P,Q) = Γ(6−η)(Q+ξ)²∫_P^∞(p+ζ)²(p+Q)^{η−6}dp; in particular 0 ≤ ∂_Q𝒰 ≤ Cσ^{η−1} and ∂_Q𝒰(ξ,ζ;P,Q) = ((Q+ξ)/(Q+P))²∂_Q𝒰(P,ζ;P,Q). (d) E𝒰(P,ζ;P,max(Q,R_{ξ,P})) = 𝒰(ξ,ζ;P,Q). The same holds with the roles of (ξ,P) and (ζ,Q) exchanged. So (𝒰(X_n))_n is a martingale.

*Proof.* For Re z < 0 let I(z) = ∬_{p>P,q>Q}(p+ζ)²(q+ξ)²(p+q)^{z−6}dp dq. With p = P+x, q = Q+y the integrand is (x+A)²(y+B)²(σ+x+y)^{z−6}, and ∬_{x,y>0}x^iy^j(σ+x+y)^{−N}dx dy = i!j!Γ(N−2−i−j)Γ(N)^{−1}σ^{2+i+j−N}. So −Γ(6−z)I(z) is the sum in the definition of 𝒰 with z in place of η. Differentiation in Q gives (c) for Re z < 0. Both sides of (c) are analytic in {Re z < 1}∖{0}, so (c) holds for z = η. The bound follows from p+ζ ≤ p+Q, Q+ξ ≤ σ.
Let A = B = σ. As Σ_{i+j=k}a_ia_j = 1, 4, 8, 8, 4 for k = 0,…,4, and with z = −η,
 𝒰 = −σ^ηΓ(z)[z(z+1)(z+2)(z+3)+4z(z+1)(z+2)+8z(z+1)+8z+4] = −σ^ηΓ(−η)[η⁴−10η³+31η²−30η+4].
The bracket is (η²−5η+3)²−5, and η²−5η+3 = √5. So 𝒰 = 0 at the dead states.
As 0 < η < 1, Γ(4−η−k) > 0 for k ≤ 3 and Γ(−η) < 0. So all terms with i+j ≤ 3 are negative, 𝒰 is strictly decreasing in A and in B, and A, B ≤ σ. Hence 𝒰 ≥ 0 with equality only for A = B = σ, that is ζ = Q and ξ = P; and 𝒰 ≤ 4|Γ(−η)|σ^η. If P−ξ ≥ σ/8, then B ≤ 7σ/8, and 𝒰 is at least its value at A = σ, B = 7σ/8, which is c₀σ^η with c₀ > 0. This proves (a), (b).
(d) Let F(q) = ((q+ξ)/(q+P))², V(q) = 𝒰(P,ζ;P,q), W(q) = 𝒰(ξ,ζ;P,q). By (c) W′ = FV′. Integration by parts gives F(Q)V(Q)+∫_{(Q,T]}V dF = W(Q)+[F(T)V(T)−W(T)]. For fixed ξ, ζ, P and T → ∞ the terms with i ≤ 1 in V(T), W(T) are O(T^{η−1}), and in the terms with i = 2 we have B/σ = 1+O(1/T); so V(T) and W(T) are both κT^η+O(T^{η−1}) with the same κ, and F(T) = 1+O(1/T). So the bracket tends to 0. The left side tends to E V(max(Q,R)). ∎

**Lemma 2.2.** Let T ≥ σ₀ and τ = inf{n: σ_n ≥ T}. (a) P(τ < ∞) ≤ C(σ₀/T)^η and E[σ_τ^η; τ < ∞] ≤ Cσ₀^η. (b) If ξ = ζ = 0 at the start, then P(τ < ∞) ≥ c(σ₀/T)^η. (c) From every state that is reached after at least one phase, the chain is dead after two more phases with probability ≥ 4/81. (d) Given that T is crossed in a certain phase, say from (ξ,ζ;P,Q) to Q′, and given the past, Q′ ≥ 4T with probability ≥ 1/10, and P(Q′ ≥ λT | …) ≤ 2/λ for λ ≥ 1.
*Proof.* (d) Let v(q) = (P−ξ)/(q+P). Then P(R > q) = 1−(1−v)² ∈ [v,2v]. The crossing means R ≥ q₀ := T−P > Q, and q₀+P = T. So the conditional probability of {R ≥ λT} is at most 2v(λT)/v(q₀) = 2T/(λT+P) ≤ 2/λ, and for λ = 4 it is at least v(4T)/(2v(q₀)) = T/(2(4T+P)) ≥ 1/10.
(a) If Q′ ≥ 4T, then Q′−ζ ≥ 3Q′/4 ≥ σ_τ/8, so 𝒰(X_τ) ≥ c₀σ_τ^η. With (d) and η < 1: E[𝒰(X_τ) | past, crossing] ≥ cT^η ≥ c′E[σ_τ^η | past, crossing]. Optional stopping: E[𝒰(X_τ); τ ≤ n] ≤ 𝒰(X₀) ≤ Cσ₀^η.
(c) After a row phase (rows explored at the level Q, ζ = Q) the column phase leads to death with probability F(Q) = ((Q+ξ)/(Q+P))² ≥ 1/4 if Q ≥ P. If Q < P, then Q′ ≤ 2P with probability F(2P) ≥ 4/9, and then the chain is dead already or dies in the next row phase with probability ((P+Q)/(P+Q′))² ≥ 1/9.
(b) 𝒰(X₀) ≥ c₀σ₀^η by Lemma 2.1(b). By (c) the chain dies or crosses T almost surely; by (d) and 2η < 1 the variables 𝒰(X_{τ∧n}) are bounded in L². So c₀σ₀^η ≤ E[𝒰(X_τ); τ < ∞] ≤ CT^ηP(τ < ∞). ∎

## 3. Proof of Proposition C

Applying the common distribution function we may assume that α_i, γ_j are uniform on (0,1). Let (0,0) be open.

*Exploration.* As in Section 1: I = {0}, J = {0}, M = α₀, m = γ₀; column phase: I := maximal interval around 0 in {i: α_i > m}, M := max_Iα; row phase: J := maximal interval around 0 in {j: γ_j < M}, m := min_Jγ; repeat until nothing changes. If γ_{j*} = m, then the row j* is open on the new I and contains a point of 𝒞 (the point above the old maximum), so I × {j*} ⊂ 𝒞, and similarly for the columns. At the end every site (i,j) next to I × J, i ∉ I, j ∈ J, has α_i ≤ m ≤ γ_j and is closed. So I and J are the projections of 𝒞 and n(𝒞) = |I|+|J|.

*Law.* Put P = 1/m, Q = 1/(1−M). In a column phase at the level m consider one side. A new column is an obstacle (α_i < m) with probability 1/P and has α_i > 1−1/q with probability 1/q, for q ≥ Q; these events are disjoint, since 1/q ≤ 1−M < 1−m. So the obstacle comes first with probability (1/P)/(1/P+1/q) = q/(q+P). If the side was stopped before at the level m₀ = 1/ξ, the value of the stopping column is uniform on (0,m₀), independently of everything else; it is still an obstacle with probability ξ/P, and otherwise it lies in (m,m₀), gives no new maximum, and the exploration goes on. So on each side, independently, the new value of 1/(1−max α) is ≤ q with probability ξ/P+(1−ξ/P)q/(q+P) = (q+ξ)/(q+P). Hence the exploration is exactly the chain of Section 2 with the initial state (0,0;1/γ₀,1/(1−α₀)).

*Scale.* P(σ₀ > s | open) ≤ C/s, so Eσ₀^η < ∞, and σ₀ ≤ 10 has positive probability. By Lemma 2.2, P(chain reaches σ ≥ T) ≍ T^{−η} for T ≥ 1.

*Upper bound.* Let k = 2^K. Let n_i be the number of columns and rows that are examined in phases that start with σ ∈ [2^i,2^{i+1}). If the chain does not reach k and n(𝒞) ≥ k, then n_i ≥ c2^K(K−i)^{−2} for some i < K. In a phase that starts with σ < 2^{i+1} the number of examined sites is at most 2 plus the sum of two geometric variables with parameter ≥ 2^{−i−1}, conditionally on the past, and by Lemma 2.2(c) the number of phases has an exponential tail. So P(n_i ≥ L2^i | the chain reaches 2^i) ≤ Ce^{−c√L}. Therefore
 P(n(𝒞) ≥ k) ≤ Ck^{−η}+Σ_{i<K}C2^{−iη}exp(−c2^{(K−i)/2}/(K−i)) ≤ C′k^{−η}.

*Lower bound.* For k ≤ 10 the probability is bounded below by a positive constant. Let k > 10, start with σ₀ ≤ 10, and let τ be the time of crossing T = k. By Lemma 2.2(d), with conditional probability ≥ 1/10 the crossing value, say Q′, is ≥ 4k. The rows were stopped at a level ζ < k or are not yet explored. So in the next row phase the first row side passes its old obstacle with probability ≥ 3/4 and then passes k more rows with probability ≥ (1−1/(4k))^k ≥ 3/4. So P(n(𝒞) ≥ k) ≥ cP(τ < ∞) ≥ c′k^{−η}. ∎

*Remark.* The same computation shows that −η is an eigenvalue condition: 𝒰 with another exponent z has the value −Γ(−z)[(z²−5z+3)²−5]σ^z at the dead states. The other roots are 1.493…, 3.507…, 4.842….

## 4. Gaussian preliminaries

*Normalization and parameters.* Multiplying F by a constant we assume ∫q_i² = 1. Let r_i be the covariance of g_i, λ_i = ∫(q_i′)² and c_i = √λ_i/(2π). λ_i > 0, since a constant q_i ∈ L² vanishes. r_i(t) → 0 for |t| → ∞, and |r_i(t)| < 1 for t ≠ 0: otherwise q_i(·+t) = ±q_i, |q_i| is periodic and not in L²∖{0}. So there is a number ρ_* < 1 with
 |r_i(t)| < ρ_* for |t| ≥ 1 and −r_i(t) < ρ_* for all t (i = 1,2).
(No sign condition is needed; for a covariance like cos(t)e^{−t²} the second condition matters.)
Fix ε ∈ (0,η/20). Put ε₂ = ε(1−ρ_*)/(40(1+ρ_*)), ε₁ = ε₂/40, ε₃ = ε₂/100, H = R^{ε₁}, B = R^{ε₂}; R → ∞.

**4.1. Truncation.** Let χ be a smooth even function, χ = 1 on [−½,½], χ = 0 outside [−1,1], q_i^H = q_iχ(·/H) and g_i^H = ∫q_i^H(t−s)dW_i(s). The values of g_i^H on two sets of distance > 2H are independent. g_i−g_i^H and its derivative have variances at most CH^{1−2β}. With κ = H^{−(β−1/2)/2} the probability that |g_i−g_i^H| > κ somewhere on [−R²,R²] is at most CR²exp(−cH^{β−1/2}), superpolynomially small. (Here β > ½ is used. For a stationary process d with Var d, Var d′ ≤ s² we have sup_{[0,1]}|d| ≤ |d(0)|+∫₀¹|d′| and E exp(c(∫₀¹|d′|)²/s²) ≤ C by Jensen's inequality.) The variances v_H of g_i^H satisfy 1−CH^{1−2β} ≤ v_H ≤ 1, and the covariances converge to r_i uniformly with their derivatives up to the order 6, because (q_i^H)^{(j)} → q_i^{(j)} in L² for j ≤ 3. Changes of a level u ≤ log R by O(κ), or of the variance by O(H^{1−2β}), change p(u) by a factor 1+o(1).

**Lemma 4.2.** Let g be one of ±g₁^H, ±g₂^H and c_g = c₁ or c₂. (a) P(max_Δg > u) ≤ (c_g(1+o(1))ℓ+C/u)p(u) for all intervals Δ of length ℓ and all u ≥ 1. (b) For every fixed C₁, P(max_Δg > u) = (1+o(1))c_gℓp(u), uniformly for B/C₁ ≤ ℓ ≤ C₁B and R^{−3} ≤ p(u) ≤ R^{−ε/2}. (c) For u, u′ ≥ 1 and ℓ ≥ 1, P(max_Δg > u, min_Δg < −u′) ≤ Cℓ²(u+u′)⁶exp(−(u²+u′²)/(2(1+ρ_*)))+Cℓ²e^{−c(u+u′)⁴}.
*Proof.* (a) By Rice's formula the number N_u of upcrossings of u in Δ has the mean ℓ(2π)^{−1}(λ_H/v_H)^{1/2}e^{−u²/(2v_H)} ≤ (1+o(1))c_gℓp(u); and P(max_Δg > u) ≤ P(g(0) > u)+EN_u.
*Two-point bound.* Let D, D′ be intervals of length ≤ 1, s, s′ ∈ {±1}, and let the correlation of sg(t) and s′g(t′) be at most ρ ∈ [0,1) for t ∈ D, t′ ∈ D′. Then
 P(max_Dsg > u, max_{D′}s′g > u′) ≤ C(u+u′)⁶exp(−(u²+u′²)/(2(1+ρ)))+Ce^{−c(u+u′)⁴}. (4.1)
Indeed, sup|g′| ≤ (u+u′)² on D ∪ D′ up to probability Ce^{−c(u+u′)⁴}. Then there are points of a grid of mesh (u+u′)^{−3} with sg(t) > u−(u+u′)^{−1}, s′g(t′) > u′−(u+u′)^{−1}. For a Gaussian pair (X,Y) with variances ≤ 1 and correlation ≤ ρ, P(X > u, Y > u′) ≤ P(uX+u′Y > u²+u′²) ≤ exp(−(u²+u′²)/(2(1+ρ))).
(c) is (4.1) with s = 1, s′ = −1, since the correlation of g(t) and −g(t′) is < ρ_* for all t, t′ and large R.
(b) *Lower bound.* Let δ > 0 be small and fixed, D an interval of length δ. For s < t in D, w = t−s, the conditional mean of g′(t) given g(s) = g(t) = u is ur′(w)/(v_H+r(w)) ≤ −cuw, and that of g′(s) is ≤ Cuw in absolute value; the conditional variances are ≤ Cw² (Taylor expansion of r up to the order 4). So E[g′(s)^+g′(t)^+ | g(s) = g(t) = u] ≤ C(1+u)w²e^{−cu²}. The density of (g(s),g(t)) at (u,u) is ≤ Cw^{−1}e^{−u²/(2v_H)}. By Rice's formula for the second factorial moment E[N_u(D)(N_u(D)−1)] ≤ Cδ³(1+u)e^{−cu²}p(u) = o(p(u)). Hence P(max_Dg > u) ≥ P(N_u(D) ≥ 1) ≥ (1−o(1))δc_gp(u).
Take n ~ ℓ/(δ+δ²) such intervals D_j ⊂ Δ with gaps δ². Then P(max_Δg > u) ≥ ΣP(max_{D_j}g > u)−Σ_{i<j}P(both). The pairs at distance < 1 contribute at most Cδ^{−2}ℓ(log R)^Cp(u)^{2/(1+ρ′)} with ρ′ = ρ′(δ) < 1; the pairs at distance in [1,2H] at most C_δℓH(log R)^Cp(u)^{2/(1+ρ_*)}; the pairs at larger distance are independent and contribute at most (Cℓp(u))². As p(u) ≤ R^{−ε/2}, H = R^{ε₁} and ε₁ < (ε/2)(1−ρ_*)/(1+ρ_*), all this is o(ℓp(u)). So the probability is at least (1−o(1))c_gℓp(u)/(1+δ), and δ is arbitrary. ∎

**Lemma 4.3 (good event).** There is an event 𝒢 with P(𝒢^c) ≤ CR^{−10} on which for g = g₁^H, g₂^H: (i) |g|, |g′| ≤ log R on [−R²,R²]; (ii) if R^{ε/2} ≤ t ≤ R² and g < u(t) on an interval in [−R²,R²], or g > −u(t) on it, then its length is at most tR^{ε₃}; (iii) for R^{ε/2} ≤ t ≤ R² and every interval of length 8tR^{ε₃} in [−R²,R²], at most B^{1/20} of its unit cells [j,j+1] contain a point with |g| ≥ u(t).
*Proof.* (i) Gaussian tails. (ii) An interval of length ½tR^{ε₃} contains at least ctR^{ε₃}/B intervals of length B/2 at mutual distances > 2H, and on each of them max g > u(t) with probability ≥ cB/t. So the probability of g < u(t) on the interval is at most exp(−cR^{ε₃}); take the union over a polynomial number of intervals and values of t. (iii) Divide the cells into ≤ 2H+3 residue classes in which the events are independent; each has probability ≤ C/t, so a class contains more than R^{2ε₃} cells of this kind only with probability ≤ exp(−R^{2ε₃}). (2H+3)R^{2ε₃} ≤ B^{1/20}. ∎

## 5. Theorem A, diameter: upper bound

As (−g₁,−g₂) has the law of (g₁,g₂), P(diam G₀ > R) = 2P(F(0) > 0, diam G₀ > R). In this section f = g₁^H and h = −g₂^H−2κ. By 4.1, {F > 0} ∩ [−R²,R²]² ⊂ {f(x) > h(y)} up to a superpolynomially small probability.
*Notation.* For levels M > 0 > m let P = 1/p(m), Q = 1/p(M), σ = P+Q. Let T₀ = R^ε, U₀ = u(T₀). The *boosted exploration* from (x₀,y₀) is the exploration of Section 1 with M₀ = max(f(x₀),U₀), m₀ = min(h(y₀),−U₀). It "reaches T" if σ ≥ T after some phase.

**5.1. Large diameter implies large σ.** Let F(0) > 0 and diam G₀ > R. A path in G₀ joins 0 to the circle |z| = R/2 inside the disc. By Lemma 1.1, I_∞ or J_∞ contains an interval of length ≥ R/4 in [−R/2,R/2] with an end at 0, and on it f > m_∞ or h < M_∞. So on 𝒢 the boosted exploration from 0 reaches T_end := R^{1−ε}.

**Lemma 5.2 (number of relevant points).** Follow the boosted exploration until it reaches T_end or stops. In a column phase call *relevant* the two endpoints of I_k (where f = m_{k−1}) and, if M_k > M_{k−1}, one point of I_k with f = M_k; similarly in the row phases. The coordinates x₀, y₀ of the starting point are also relevant. On 𝒢 all relevant points have coordinates in [−R²,R²], and their number is at most B^{1/10}.
*Proof.* Consider the phases that start with σ ∈ [T,2T), T = 2^j. By 4.3(ii) the explored intervals have length ≤ 2TR^{ε₃}. At the first of these phases P ≥ T/2 or Q ≥ T/2; let Q ≥ T/2 (the other case is symmetric). Then the new values of M in these phases are values f(x) ≥ u(T/2) at points at distance ≤ 2TR^{ε₃} from the start, so these points lie in at most B^{1/20} unit cells. Between the points of two successive records there is an endpoint of some I_k, where f ≤ −U₀; so by |f′| ≤ log R at most 2(log R+1) of these points lie in one cell. If a column phase, not the first one, gives no new M, then the next row phase changes nothing and the exploration stops. So there are at most 5B^{1/20}(log R+2) phases of this kind. Sum over the O(log R) values of j. ∎

**5.3. Random grid and independence.** Let w₁, w₂ be independent, uniform on [0,B), and independent of W₁, W₂. Divide the x₁-axis into the blocks w₁+[kB,(k+1)B), and the x₂-axis in the same way with w₂. The *core* of a block is the set of its points at distance ≥ √B from the complement. As √B > 2H, the restrictions of f (of h) to the cores are independent and, given w, identically distributed up to translation. For a core of the first axis let S = max f, s = min f; for the second axis S′ = max h, s′ = min h.
*Core chain* from (x₀,y₀): the levels start with M = max(U₀,S) and m = min(−U₀,s′), where S and s′ belong to the blocks that contain x₀ and y₀; these two blocks never stop the exploration. Blocks are examined outward from them. In a column phase at the level m each side is examined until a block with s ≤ m ("obstacle") occurs; M becomes the maximum of M and of S over all examined blocks, the obstacles included. Row phases: obstacles are blocks with S′ ≥ M, and m becomes the minimum of m and s′.
*Claim.* If all relevant points of the boosted exploration lie in cores, then the core chain is more favourable (its M is larger, its m is smaller, after every phase). Indeed, let m̂ ≤ m be the levels before a column phase. If the endpoint r of I_k lies in the core of the block j, then f > m on the blocks between x₀ and r, so the core chain is not stopped before the block j on this side; and the new maximum is attained in the core of an examined block.
For given W a fixed point is outside the cores with probability 2B^{−1/2}. So on 𝒢, by Lemma 5.2, all relevant points lie in cores with conditional probability ≥ 1−2B^{1/10−1/2} ≥ ½. Therefore
 P(the boosted exploration reaches T) ≤ 2P(the core chain reaches T)+CR^{−10} (T ≤ T_end), (5.1)
and the same holds for events that involve explorations from two points.

**5.4. One step.** Let t ≥ T₀ and U = u(t). *Step chain* with base t: start with M = U, m = −U, that is P = Q = t, and with four sides of fresh blocks. A column block is an obstacle at the level m if s ≤ m **and S ≤ U**; a row block is an obstacle at the level M if S′ ≥ M and s′ ≥ −U. Otherwise as the core chain. This is more favourable than the core chain with the same levels.
Let a(m) = P(s ≤ m, S ≤ U), b(z) = P(S > z), z ≥ U. In a column phase from the level m₀ to m < m₀ the block at which a side was stopped is still an obstacle with probability a(m)/a(m₀) (its S is ≤ U and gives nothing); in each new block "obstacle" and "S > z" are disjoint events. So for one side
 P(max S > z) = (1−a(m)/a(m₀))·b(z)/(a(m)+b(z)); for a fresh side the first factor is 1. (5.2)
Let Λ₀ be fixed. For P = 1/p(m) ∈ [t,Λ₀t] we have P(s ≤ m, S > U) ≤ CB²(log R)³t^{−2/(1+ρ_*)}+… by 4.2(c), and this is o(B/t), since B(log R)³t^{−(1−ρ_*)/(1+ρ_*)} → 0 for t ≥ R^ε. So by Lemma 4.2, with c = c₁ and uniformly in t ∈ [T₀,R²], ξ ≤ P in [t,Λ₀t], a(m) = (1+o(1))cB/P, b(u(q)) ≤ (1+o(1))cB/q for all q ≥ t, with equality up to 1+o(1) for q ≤ R^{5/2}. With ξ = 1/p(m₀) (ξ = 0 for a fresh side), (5.2) gives
 P(new value of 1/p(M) from one side > q) ≤ (P−ξ)/(q+P)+o(1)P/(q+P) (q ≥ t). (5.3)
For row phases the same holds with c₂ in place of c₁; the constant cancels. (This is why the two processes may have different λ_i.)

**Lemma 5.5.** There is C_* such that for every Λ₀ ≥ 2 there is R₀(Λ₀) with the following property. For R ≥ R₀, t ∈ [T₀,R²] and 1 ≤ Λ ≤ Λ₀ let τ be the first phase after which the step chain with base t has σ ≥ Λt. Then E[σ_τ^η; τ < ∞] ≤ C_*t^η.
*Proof.* For Λ ≤ 2 nothing is to prove. Let X_n = (ξ,ζ;P,Q) be the state in the notation of Section 2 (ξ, ζ = 0 for fresh sides). For n < τ all entries are 0 or in [t,Λ₀t]. For a column phase, by monotonicity of 𝒰 in Q,
 E[𝒰(X_{n+1}) | past] = 𝒰(P,ζ;P,Q)+∫_Q^∞P(1/p(M′) > q)∂_q𝒰(P,ζ;P,q)dq.
By (5.3) the tail is at most 1−((q+ξ)/(q+P))²+o(1)P/(q+P). So by Lemma 2.1(c),(d) the conditional expectation is at most 𝒰(X_n)+o(1)∫_Q^∞P(q+P)^{−1}(q+P)^{η−1}dq ≤ 𝒰(X_n)+o(1)(Λ₀t)^η. The proof of Lemma 2.2(c) and (5.3) show that after the first phase the chain dies within two phases with probability ≥ 4/81−o(1); so the number of phases before τ has a bounded mean. Hence E[𝒰(X_τ); τ < ∞] ≤ 𝒰(X₀)+o(1)CΛ₀^ηt^η ≤ C′t^η for R ≥ R₀(Λ₀).
Finally the argument of Lemma 2.2(d),(a) applies: by (5.2) and the two-sided estimate of b, the ratio of the tails at q and q′ ≥ q is, up to the factor 1+o(1), that of 1/(q+P) and 1/(q′+P) (the factor 1−a(m)/a(m₀) cancels). So given a crossing of T′ = Λt, the new value is ≥ 4T′ with probability ≥ 1/11 and ≥ λT′ with probability ≤ 3/λ. This gives E[𝒰(X_τ) | past, crossing] ≥ cE[σ_τ^η | past, crossing]. ∎

**Proposition 5.6.** For every ε there is R₀ such that for R ≥ R₀ and T₀ ≤ T ≤ R² the core chain from a given point reaches T with probability at most R^{2ε}T^{−η}. More precisely, there is a process of levels λ₀ < λ₁ < … (possibly dying), adapted to the examined blocks, which is more favourable than the core chain and satisfies E[λ_{i*}^η; alive] ≤ R^{ε}T₀^η, where i* is the first i with λ_i ≥ T.
*Proof.* Choose Λ₀ with log C_*/log Λ₀ ≤ ε/8. Let λ₀ be the larger one of 1/p(M), 1/p(m) at the start of the core chain. By 4.2(a), P(λ₀ > t) ≤ CB/t for t ≥ T₀, so Eλ₀^η ≤ CT₀^η. Given the blocks examined so far and λ_i, raise both levels to P = Q = λ_i, regard all four sides as fresh (the unexamined blocks are independent of the past), and run the step chain with base λ_i until σ ≥ min(Λ₀λ_i,T) or death; in the first case λ_{i+1} := σ. All this is more favourable. By Lemma 5.5, E[λ_{i+1}^η; alive | past] ≤ C_*λ_i^η, and i* ≤ 3 log R/log Λ₀ =: n for a process that is alive. So E[λ_{i*}^η; alive] ≤ C_*^nCT₀^η ≤ R^{ε}T₀^η, and Markov's inequality gives the first claim. ∎

By 5.1, (5.1) and 5.6, P(diam G₀ > R) ≤ CR^{2ε−η(1−ε)}+CR^{−10}. As ε is arbitrary,
 **limsup_{R→∞} log P(diam G₀ > R)/log R ≤ −η.** (5.4)

## 6. Theorem A, diameter: lower bound

Now f = g₁^H, h = −g₂^H+2κ, so that {f(x) > h(y)} ∩ [−R²,R²]² ⊂ {F > 0} up to a superpolynomially small probability.

**6.1. Annuli.** Let Λ₀ be a large integer, K a constant (chosen below), ϖ = c₂/c₁, 0 < ε′ < ε(1−ρ_*)/(1+ρ_*), ρ₀ a multiple of B with ρ₀ ~ R^{ε′}, ρ_i = Λ₀^iρ₀. In this section H and B are defined as in Section 4 with ε′ in place of ε; then Lemma 4.2(b) holds for p(u) ≤ R^{−ε′/2}, and B ≪ ρ₀. Level v_i: c₁ρ_ip(v_i) = K. The i-th annulus consists of the columns with ρ_i ≤ |x| ≤ ρ_{i+1} and of the rows with ρ_i ≤ ϖ|y| ≤ ρ_{i+1}. It is divided into blocks of length B (columns) and B/ϖ (rows), with cores as before; the rest is called *strips*. By Lemma 4.2, for blocks of both kinds and u in the relevant range, P(core maximum > u) and P(core minimum < −u) are both (1+o(1))c₁Bp(u), because c₂B/ϖ = c₁B.
*Event 𝒮_i* (determined by the cores of the i-th annulus): explore the four half-annuli outward from |x| = ρ_i, ϖ|y| = ρ_i with the initial levels M = v_i, m = −v_i, alternating column and row phases; a side passes blocks until the first obstacle (core minimum of f ≤ m, resp. core maximum of h ≥ M), and M, m are changed by the extremes of the *passed* blocks. 𝒮_i means that at the end all blocks of the annulus are passed and M ≥ v_{i+1}, m ≤ −v_{i+1}.

**Lemma 6.2.** There are absolute constants K, c > 0 such that for every large Λ₀: liminf_{R→∞} inf_iP(𝒮_i) ≥ cΛ₀^{−η} (inf over i with ρ_i ≤ R²).
*Proof.* *Limit.* Give a column block at the position x with core maximum S > v_i the mark b = c₁ρ_ip(S) ∈ [0,K], and one with core minimum s < −v_i the mark a = c₁ρ_ip(s). By Lemma 4.2(b),(c) a block has a mark b ≤ y with probability (1+o(1))yB/ρ_i, the same for a, and both kinds with probability o(B/ρ_i). The same holds for the rows. So the point processes of (x/ρ_i, mark) converge, uniformly in i, to independent Poisson processes with intensity 1 on [1,Λ₀] × [0,K], one for each half-annulus and each kind. 𝒮_i is determined by the order of the positions and of the marks, so P(𝒮_i) converges to the probability of the analogous event 𝒮 for the Poisson processes.
*Poisson model.* On a half-line the first obstacle with mark < a comes before the first record with mark < b with probability a/(a+b), and the mark of the obstacle at which a side was stopped is uniform. So the exploration in the infinite half-lines [1,∞) is the chain of Section 2 with P = 1/a, Q = 1/b, started from (0,0;1/K,1/K), σ₀ = 2/K. Let L ≥ 1, T = Λ₀/(8L), and let τ be the crossing time of T. By Lemma 2.2, P(τ < ∞) ≥ c(σ₀/T)^η. As in the upper bound of Section 3, P(τ < ∞, some explored length > LT) ≤ Ce^{−c√L}(σ₀/T)^η. By Lemma 2.2(d) and symmetry we may fix L (absolute) such that with probability ≥ c(σ₀/T)^η: T is crossed, all explored lengths are ≤ LT = Λ₀/8, and the crossing value, say Q′, is ≥ 4T.
Then the following happens with conditional probability ≥ c(L) > 0. The rows were stopped at a level ζ < T; both sides pass their old obstacles (probability ≥ (3/4)²); up to Λ₀ there is no further obstacle with mark < 1/Q′ ≤ 1/(4T) (≥ e^{−4L}); and a record with mark a″ < 1/(4T) occurs in the rows of [Λ₀/2,Λ₀], which have not been explored before (≥ 1−e^{−L}). In the next column phase the level is ≤ 1/(4T), the old obstacles are at a level 1/ξ with ξ < T, so they are passed with probability ≥ (3/4)², and there is no other obstacle up to Λ₀ with probability ≥ e^{−4L}. Now everything is explored, and both final levels have marks ≤ 1/(4T) = 2L/Λ₀. With K := 2L this is K/Λ₀, i.e. M ≥ v_{i+1}, m ≤ −v_{i+1}. ∎

**6.3. Start and strips.** Let p(v_*) = R^{−2ε}, 𝒟 = {f(0) ≥ v_*, f > −v_* on [−ρ₀,ρ₀]} ∩ {h(0) ≤ −v_*, h < v_* on ϖ|y| ≤ ρ₀}. Then v_* ≥ v₀, and by (4.1) P(f(0) ≥ v_*, min_{[−ρ₀,ρ₀]}f ≤ −v_*) ≤ Cρ₀(log R)^CR^{−4ε/(1+ρ_*)} = o(P(f(0) ≥ v_*)) by the choice of ε′. So P(𝒟) ≥ ½P(f(0) ≥ v_*)·½P(h(0) ≤ −v_*) ≥ R^{−5ε}.
Let bad_i be the event that f ≤ −v_i somewhere on the column strips or h ≥ v_i somewhere on the row strips of the i-th annulus. The strips have total length ≤ CΛ₀ρ_iB^{−1/2}, so P(bad_i) ≤ C(Λ₀)KB^{−1/2}.
*Independence.* The events 𝒟, 𝒮₀, 𝒮₁, … are independent, because the cores have distance ≥ √B > 2H from the ends of their annulus. bad_i is independent of the events 𝒮_j, j ≠ i, and for i ≥ 1 of 𝒟; for i = 0 it is independent of {f(0) ≥ v_*} ∩ {h(0) ≤ −v_*}, which contains 𝒟 and has probability ≤ 4P(𝒟). Let n be the number of annuli that are used, n = O(log R/log Λ₀). Then
 P(𝒟 ∩ ⋂_{j<n}𝒮_j ∩ ⋃_{i<n}bad_i) ≤ Σ_i 4(P(bad_i)/P(𝒮_i))·P(𝒟)Π_jP(𝒮_j) ≤ C(Λ₀)(log R)B^{−1/2}P(𝒟 ∩ ⋂𝒮_j).

**6.4. Gluing.** *On 𝒟 ∩ ⋂_{j<n}(𝒮_j∖bad_j) the component G of {f(x) > h(y)} with 0 ∈ G has projections I ⊃ [−ρ_n,ρ_n], J ⊃ [−ρ_n/ϖ,ρ_n/ϖ].* Claim by induction: there are x* with |x*| ≤ ρ_i and y* with ϖ|y*| ≤ ρ_i such that M := f(x*) ≥ v_i, m := h(y*) ≤ −v_i, f > m for |x| ≤ ρ_i, h < M for ϖ|y| ≤ ρ_i, and the cross {x*}×{ϖ|y| ≤ ρ_i} ∪ {|x| ≤ ρ_i}×{y*} lies in G. For i = 0 take x* = y* = 0. Step: carry out the exploration of 𝒮_i, but with the levels M, m, which are at least as extreme as ±v_i. By induction over the phases, the blocks passed in the exploration of 𝒮_i satisfy f > m (resp. h < M) also for the present levels, on the cores by definition and on the strips because bad_i does not occur. So the cross can be extended over these blocks inside G (Lemma 1.2), and the new extremes are at least as extreme as in 𝒮_i. At the end of 𝒮_i this is the claim for i+1.

So with ρ_n ≥ 2R(1+ϖ), n ≤ (log R)/log Λ₀+C, for large R
 P(F(0) > 0, I₀ ⊃ [−2R,2R], J₀ ⊃ [−2R,2R]) ≥ ½R^{−5ε}(½cΛ₀^{−η})^n−R^{−10} ≥ R^{−η−6ε−C/log Λ₀}, (6.1)
where I₀, J₀ are the projections of G₀ (the crosses that are used lie in [−R²,R²]², so their union belongs to G₀). As ε is arbitrarily small and Λ₀ arbitrarily large, **liminf_{R→∞} log P(diam G₀ > R)/log R ≥ −η.** With (5.4) the first limit of Theorem A is proved.

## 7. Theorem A, volume

### 7.1. Upper bound: two-point estimate

**Lemma 7.1.** For every ε there is R₀ such that for R ≥ R₀ and z = (x,y) with R^{4ε} ≤ |x|, |y| ≤ R
 P(F(0) > 0, z ∈ G₀) ≤ R^{Cε}|x|^{−η}|y|^{−η} (C absolute).
*Proof.* Let r₁ = min(|x|,|y|), r₂ = max(|x|,|y|), T = r₁R^{−2ε} ≥ T₀, T″ = r₂R^{−ε}. We use the notation of Section 5. Let z ∈ G₀. If every path in G₀ from 0 to z leaves [−R²,R²]², then diam G₀ ≥ R²; by (5.4) this has probability ≤ R^{−2η+ε} ≤ R^{ε}(r₁r₂)^{−η}. Otherwise f(x′) > h(y′) along a path from 0 to z. By Lemma 1.1, for the boosted exploration from 0, I_∞ contains the interval between 0 and x and J_∞ the interval between 0 and y; so on 𝒢 we have P_∞ ≥ |x|R^{−ε}, Q_∞ ≥ |y|R^{−ε}, and the exploration from 0 reaches T″ (≥ T). In the same way the exploration from z reaches T. By (5.1) for two starting points it is enough to bound the probability that the core chain from 0 and the core chain from z reach T and that the one from 0 reaches T″.
Let (λ_i^0), (λ_i^z) be the processes of Proposition 5.6 with the target T, and λ^0, λ^z their values at i*. In a phase with levels P, Q < T every new block is an obstacle with probability ≥ cB/T, and by the proof of Lemma 5.5 the number of phases of one step has an exponential tail. So up to a superpolynomially small probability both processes examine only blocks at distance ≤ TR^{ε} = r₁R^{−ε} from their starting points before they stop. As |x|, |y| ≥ r₁, these are disjoint sets of columns and disjoint sets of rows. So, given the grid, the two processes (killed when they leave these neighbourhoods) are independent, and by Proposition 5.6
 E[(λ^0)^η+(λ^z)^η; both alive] ≤ 2·R^{2ε}·R^{2ε}T^{−η}.
Now let λ = max(λ^0,λ^z), raise the levels to P = Q = λ, take four fresh sides for the exploration from 0, and skip the blocks that have been examined by one of the two processes: they are treated as passed, which is favourable, and their extremes are already contained in λ. The remaining blocks are independent of the past. Continuing the process of Proposition 5.6 with the target T″ we get
 P(T″ is reached | past) ≤ R^{ε}(λ/T″)^η.
Altogether the probability is at most R^{Cε}T^{−η}T″^{−η}+CR^{−10}+R^{−2η+Cε} ≤ R^{C′ε}(r₁r₂)^{−η}. ∎

Integrate over [−R,R]². For min(|x|,|y|) < R^{4ε} and r₂ = max(|x|,|y|) we use P(z ∈ G₀) ≤ P(diam G₀ ≥ r₂) ≤ C_εr₂^{−η+ε}. With G₀ ⊂ [−R,R]² if diam G₀ ≤ R, this gives
 E[vol(G₀); diam G₀ ≤ R] ≤ 2∬R^{Cε}|x|^{−η}|y|^{−η}dx dy+CR^{4ε}R^{1−η+ε} ≤ R^{2−2η+C′ε}.
Hence, with t = R^{2−η+2C′ε},
 P(vol(G₀) > t) ≤ P(diam G₀ > R)+t^{−1}R^{2−2η+C′ε} ≤ R^{−η+ε}+R^{−η−C′ε},
and **limsup_{t→∞} log P(vol(G₀) > t)/log t ≤ −η/(2−η)** because ε is arbitrary.

### 7.2. Lower bound: few large components

Let 0 < ε < η/10, Q_R = [0,R]², and for z with F(z) > 0 let G_z be its component and I_z, J_z the projections. Let 𝒵 be the set of z ∈ Q_R with F(z) > 0, I_z ⊃ [0,R], J_z ⊃ [0,R], diam G_z ≤ R^{1+ε}. By stationarity, (6.1) and (5.4), for z ∈ Q_R and large R
 P(z ∈ 𝒵) ≥ P(F(0) > 0, I₀, J₀ ⊃ [−R,R])−P(diam G₀ > R^{1+ε}) ≥ R^{−η−ε²}−R^{−(1+ε)(η−ε²)} ≥ ½R^{−η−ε²}. (7.1)
*Number of components.* Let G ≠ G′ be two components of {F > 0} with diameters ≤ R^{1+ε} whose projections I, J, I′, J′ contain [0,R]; let M, m, M′, m′ be their levels as in Lemma 1.3 (for f = g₁, h = −g₂). Then I and I′ are the components of {g₁ > m}, {g₁ > m′} that contain [0,R], and similarly J, J′.
If M = M′, say m ≤ m′, then I′ ⊂ I, so a maximizer x* ∈ I′ is also a maximizer on I; J = J′, and {x*} × J ⊂ G ∩ G′ by Lemma 1.3, which is impossible. So different components have different M; let M′ < M. If m′ < m, then I ⊂ I′ and M ≤ M′, a contradiction; if m = m′, then I = I′ and M = M′, a contradiction. So m < m′, I′ ⊂ I, and between a maximizer for I′ and one for I there is an endpoint of I′, where g₁ = m′ ≤ min_{[0,R]}(−g₂).
Let u = u(R^{1−ε}) and let 𝒜 be the event that max_{[0,R]}g₁ ≥ u, min_{[0,R]}(−g₂) ≤ 0 and |g₁′| ≤ log R on [−2R^{1+ε},2R^{1+ε}]; P(𝒜^c) ≤ CR^{−10} by Section 4. On 𝒜 all maxima M are ≥ u and are attained at points of [−2R^{1+ε},2R^{1+ε}]; between any two of these points g₁ takes a value ≤ 0. So at most log R+1 of them lie in one unit cell, and the number 𝒦 of the components satisfies 𝒦 ≤ (log R+1)·#{unit cells in this interval with max g₁ ≥ u}. By Rice's formula E[𝒦; 𝒜] ≤ C(log R)R^{1+ε}R^{−1+ε} ≤ R^{3ε}.
*Conclusion.* Let v = R^{2−η−5ε}. The points of 𝒵 that lie in components of volume < v cover at most the area 𝒦v. So
 R²P(vol(G₀) ≥ v) ≥ E|{z ∈ Q_R: vol(G_z) ≥ v}| ≥ E|𝒵|−vE[𝒦; 𝒜]−R²P(𝒜^c) ≥ ½R^{2−η−ε²}−R^{2−η−2ε}−1 ≥ ¼R^{2−η−ε²}.
Hence P(vol(G₀) ≥ v) ≥ ¼R^{−η−ε²} with v = R^{2−η−5ε}, and **liminf_{t→∞} log P(vol(G₀) > t)/log t ≥ −η/(2−η)**. This completes the proof of Theorem A. ∎

## 8. Proposition B

**Lemma 8.1.** Let f ∈ C¹(ℝ²), ∇f ≠ 0 on Z = {f = 0}, p ∉ Z, r > 0, and e a unit vector. Then there is a point z ∈ [p,p+re] every neighbourhood of which meets a component of ℝ²∖Z of diameter ≥ r.
*Proof.* Z is a closed one-dimensional C¹ submanifold; its components are Jordan curves and closed (as sets) unbounded curves. Only finitely many Jordan curves ⊂ Z lie in a given disc: otherwise points on infinitely many different curves would accumulate at a point of Z, near which Z is a single arc. Let D₀ be the component of p. If diam D₀ ≥ r take z = p. Otherwise D₀ is bounded, its boundary consists of finitely many Jordan curves in Z, and D₀ ⊂ int(J₀) for the outer one, diam J₀ = diam D₀ < r. Let D₁ be the component of ℝ²∖Z that is adjacent to J₀ from outside. If diam D₁ < r, then D₁ lies inside its outer boundary curve J₁, which surrounds J₀, and so on. All curves J_i surround p and have diameter < r, so they lie in the disc B(p,r) and are different; hence the procedure stops with a curve J ⊂ Z, p ∈ int(J), diam J < r, such that the component D adjacent to J from outside has diameter ≥ r. The point p+re is not in the closed inner domain of J. Let z be the last point of the segment in this closed domain. Then z ∈ J, and every neighbourhood of z meets D. ∎

**Proof of (i).** Let f = F|_Π. Almost surely the hypotheses of Lemma 8.1 hold, and F(0) ≠ 0. Take p = 0, r = R, e = e₁, and N = ⌈R/1.9⌉ closed balls B_i ⊂ ℝ^m of radius 1 with centres (1.9i−0.95)e₁, i = 1,…,N. Every point of [0,Re₁] is an interior point of one of them. So at least one B_i meets a component D of Π∖Z(f) of diameter ≥ R, and D is contained in a component of ℝ^m∖Z(F). By stationarity 1 ≤ N·P(B(0,1) meets a component of diameter ≥ R). Since N ≤ R/1.9+1 ≤ 1.53R for R ≥ 1, the probability is ≥ 1/(1.53R) ≥ 1/(4R). ∎

**Proof of (ii).** F has C^∞ (even analytic) sample functions, because the spectral measure μ has compact support. *Nondegeneracy:* for different points p₁,…,p_N the 3N variables F(p_j), ∇F(p_j) are linearly independent. Otherwise Σ_j(c_j+i d_j·ω)e^{ip_j·ω} = 0 for μ-almost all ω, with real (c_j,d_j) ≠ 0. By isotropy this holds on a circle |ω| = ρ, ρ ∈ [a,b], first almost everywhere, then everywhere. Put ω = ρ(cos θ,sin θ) and continue analytically to θ = θ₀+is, that is ω = ρ(cosh s·e+i sinh s·e^⊥) with e = (cos θ₀,sin θ₀), e^⊥ = (−sin θ₀,cos θ₀). Then |e^{ip_j·ω}| = exp(−ρ sinh s·p_j·e^⊥). Choose θ₀ such that the numbers p_j·e^⊥ are different. As s → ∞ the term with the smallest p_j·e^⊥ dominates all others exponentially; so its coefficient c_j+iρ(cosh s·d_j·e+i sinh s·d_j·e^⊥) tends to 0, which gives d_j·e = d_j·e^⊥ = 0 and c_j = 0. Remove this term and repeat.
In particular (F,∇F)(x) has a bounded density, so almost surely ∇F ≠ 0 on Z(F) (Bulinskaya), and (i) applies with m = 2.

*Thin corridors.* Let 0 < w < 1/4 and let 𝒯_x(w) be the event that a component D of ℝ²∖Z(F) of diameter ≥ 8 meets B(x,1) and that D ∩ B(x,4) contains no disc of radius w. **Claim:** P(𝒯_x(w)) ≤ C_Nw^N for every N.
Let x = 0 and 𝓜 = ‖F‖_{C²(B(0,5))}; P(𝓜 > w^{−1/8}) is O(w^N) for all N. Let 𝓜 ≤ w^{−1/8} and let 𝒯₀(w) occur, F > 0 on D. D contains a path γ in {1 ≤ |z| ≤ 3} that joins the two circles. Let p ∈ γ. The disc B(p,w) is not contained in D; so d = dist(p,∂D) < w, d = |p−z| with z ∈ Z, B(p,d) ⊂ D. Since B(p,d) touches Z at z, ∇F(z) = ge with e = (p−z)/d and g > 0. On the ray z+te we have F ≥ gt−𝓜t²/2 > 0 for 0 < t < 2g/𝓜, so the point q = z+t₀e with t₀ = min(g/𝓜,½) lies in D ∩ B(0,3.9), and F(q) ≥ gt₀/2. But dist(q,∂D) < w as well, so F(q) ≤ w𝓜. Hence g ≤ 2𝓜√w (for small w), and
 |F(p)| ≤ w𝓜, |∇F(p)| ≤ g+w𝓜 ≤ 3𝓜√w for all p ∈ γ.
Let N ∈ ℕ and p_j ∈ γ with |p_j| = 1+2j/N, j = 1,…,N. Move p_j to a nearest point p̂_j of a square grid of mesh √w. Then |F(p̂_j)| ≤ C𝓜w, |∇F(p̂_j)| ≤ C𝓜√w, and |p̂_i−p̂_j| ≥ 1/N for small w. For fixed points the vector (F(p̂_j),∇F(p̂_j))_j has a density bounded by C_N, uniformly on the compact set of configurations with mutual distances ≥ 1/N. So the probability of these inequalities is ≤ C_N(𝓜w)^N(𝓜√w)^{2N}, and there are ≤ (C/w)^N configurations of grid points. With 𝓜 ≤ w^{−1/8} the sum is at most C_Nw^{2N−N−3N/8} = C_Nw^{5N/8}. This proves the claim.

*Diameter.* Let R ≥ 8, w = R^{−ε/4}, and let 𝓑 be the union of the components of diameter ≥ R. By (i), 𝓑 meets the unit disc with probability ≥ 1/(4R). Outside 𝒯₀(w) the set 𝓑 ∩ B(0,4) then contains a disc of radius w. By stationarity
 16πP(0 ∈ 𝓑) = E|𝓑 ∩ B(0,4)| ≥ πw²(1/(4R)−P(𝒯₀(w))) ≥ cR^{−1−ε/2}.
0 ∈ 𝓑 means diam G₀ ≥ R. Replacing R by 2R and adjusting the constant for small R we get P(diam G₀ > R) ≥ c_εR^{−1−ε} for all R ≥ 1.
*Volume.* Let 0 ∈ 𝓑 and suppose that no 𝒯_x(w), x ∈ ℤ², |x| ≤ R, occurs; the exceptional probability is ≤ CR²·C_Nw^N, smaller than any power of R. For 1 ≤ k ≤ R/40 the connected set G₀ contains a point at the distance 10k from 0, so it meets B(x_k,1) for some x_k ∈ ℤ² with ||x_k|−10k| ≤ 2^{−1/2}. The discs B(x_k,4) are disjoint and each contains a disc of radius w that lies in G₀. So vol(G₀) ≥ cRw² = cR^{1−ε/2}. Hence P(vol(G₀) ≥ cR^{1−ε/2}) ≥ c′R^{−1−ε/2}, which gives P(vol(G₀) > t) ≥ c_εt^{−1−2ε} for t ≥ 1 and all small ε. ∎

*Remark.* The bound a > 0 is used only through ρ > 0 (F is not constant). (ii) holds for every isotropic planar field with a compactly supported spectral measure different from a point mass at 0.

## 9. Tests, special cases, weakest points

*Programs* (`code_blind_A/`, evidence only). `check_function_U.py`: the identity of Lemma 2.1(d) for 200 random states by quadrature, largest relative error 6·10^{−13}; 𝒰 ≥ 0; the quartic equation at η. `lattice_mc.py`: (1) for 20 000 random 25×25 environments the exploration gives the same projections as a breadth-first search of the cluster; (2) 4·10⁶ samples of the exact chain: P(σ reaches T)·T^η = 0.6816, 0.6823, 0.6825, 0.6836, 0.6842, 0.6841, 0.6832 for T = 10², …, 10⁸ (statistical errors 0.0006–0.0018).

*Special and degenerate cases.* (1) The statement of Theorem A does not depend on the ratio of the λ_i: in a column phase only the ratio of the rates of obstacles and records matters, and both have the factor c₁. (2) Equal variances are necessary for the exponent: with ∫q₁² ≠ ∫q₂² the levels p(u) of the two processes scale differently, and the ratio of the rates in the rows is a power of the ratio in the columns; this is another chain, which I did not study. (3) If β ≤ ½, the integrals ∫q_i² may diverge; for ½ < β < 1 the covariance may decay only like |t|^{1−2β}; the decay enters only through 4.1. (4) If q_i is such that −r_i(t) is close to 1 for some t, then a high maximum comes with a deep minimum nearby. This is harmless, because the two levels of the chain are comparable during one step (5.4); without the restarts of 5.6 it would not be. (5) In Proposition C, P{n ≥ 1} = ½, so the bounds are not vacuous for small k. (6) Proposition B(i) for F(x) = ξ₁cos x₁+ξ₂sin x₁ with independent standard normal ξ₁, ξ₂: the components are strips of infinite diameter, and the probability is 1. An example with small diameters of all components in the plane would contradict Lemma 8.1; the lemma does not use that the field is Gaussian.

*Weakest points of my proofs, and why they hold.*
1. *Analytic continuation in Lemma 2.1.* The double integral diverges for z = η; all identities are used in the form of finite sums of Gamma functions, and (c), (d) are proved for these sums.
2. *Independence of the blocks (5.3).* The grid is random and independent of the field, so that the relevant points, whose number is at most B^{1/10}, avoid the strips of relative width B^{−1/2}. Without the bound on the number of phases this would not work.
3. *Uniformity in the step (5.4, 5.5).* The errors o(1) are uniform for all levels between t and Λ₀t, and Λ₀ is fixed before R → ∞. The constant C_* of one step does not depend on Λ₀; this is what makes the exponent sharp.
4. *Overshoot.* A record can jump over many scales; the tail 1/λ of the jump and η < 1 keep E[σ_τ^η] finite.
5. *Strips in the lower bound (6.3).* Each event 𝒮_i has a probability that is bounded below by a constant depending only on Λ₀; so the conditional probability of a bad strip stays O(B^{−1/2}).
6. *Two-point estimate (7.1).* The two explorations are independent only up to the scale r₁; from r₁ to r₂ only one of them is used.

## 10. Literature

(to be written after the search)

Version of 04:14 PT, 22 December 2026.
