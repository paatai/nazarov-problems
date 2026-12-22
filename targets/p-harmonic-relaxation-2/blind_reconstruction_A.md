Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of the statements in `blind_statements_A.md` (problem N218)

## 0. Verdicts and routes

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (p ≥ 2: C_p n^{β_p} log(1/ε), all graphs, all data) | **VALID** | §7, from Theorem 1′ |
| Theorem 1′ (C_p n³ D^{θ_p} log(1/ε)) | **VALID** | §§3–7 |
| Theorem 2 (1 < p < 2) | **VALID**, also with n^{(2p−1)/(p−1)} D^{1/(p−1)} instead of n^{2p/(p−1)} | §§3, 4, 6, 7 |
| Theorem 3 (sharpness, every ε ∈ (0,1)) | **VALID**; the bound c_p n^{2p/(p−1)} log(1/ε) even holds for every p ∈ (1,∞) and every order of the updates | §8 |
| Theorem 4 (p = 2, every graph) | **VALID** | §9 |
| Theorem 5 (every order of updates, sweeps) | **VALID** | §3.4 |
| Theorem 6 (consensus) | **VALID**, also with C_p n³ D^{θ_p} log(1/ε) for p ≥ 2, where D is the average degree of G | §10 |

No correction of the statements is needed. All proofs below are self-contained; nothing is taken from the two preprints. All constants are independent of the graph, of the degrees, of |B| and of n; the boundary neighbours enter only through (5.2) and Step 1 of §6, where they cost nothing.

**Route.**
1. *Elliptic estimate* (Proposition 3.1). If g = h on B and 0 ≤ g − 𝓜g ≤ η on I, then max(g − h) ≤ C_p n² D^{θ_p} η (p ≥ 2), respectively ≤ C_p(n^p D η^{p−1} + η) (1 < p < 2). This is a statement without time and without randomness. For p ≥ 2 the
   proof uses the electrical network with the secant conductances (φ(∇g) − φ(∇h))/(∇g − ∇h): the potential ψ of the top set {g − h ≥ M/2} has flux 1 through each of its levels, and this controls the amount of p-harmonic flow of h (and of the flow of g − h) that can enter {ψ > r}; ordering the vertices of
   {ψ > r} by h (by g − h) then controls the sum of all conductances inside {ψ > r}.
2. *Barrier.* Let G − 𝓜G = η on I, G = h on B. Then G ≤ h + 1/4 for η = c′/(n²D^θ), and each sweep improves the inequality f ≤ G + s to f ≤ G + s − η. This is Theorem 5.
3. *Random updates without log n.* In a block of Cn steps each vertex is missed with a small constant probability. The defect s becomes a random function s_j on I. A deterministic averaging lemma (Lemma 4.1) shows that u ↦ 𝐄 exp(κ s_j(u)/η) obeys a linear
   recursion with coefficients that do not depend on the random choices. Since s_j/η may be as large as c′n², exponential moments beat the union bound over the n vertices.
4. *Lower bounds.* Path (p ≥ 3): the logarithm of the first-eigenfunction functional is a submartingale after a linear correction. Clique + path (2 ≤ p ≤ 3): a deterministic invariant, valid for every order of updates.
5. *p = 2:* dual random walk; the number of jumps is separated from the clocks.
6. *Consensus:* the energy 𝓔 satisfies 𝐄(decrease) ≥ c′𝓔^{p/(p−1)}/(n·nD^θ) for p ≥ 2; summation over dyadic energy levels gives no logarithm of n.

## 1. Notation and elementary facts

φ(s) := |s|^{p−2}s, φ(0) = 0. C, c′ > 0 denote constants that depend only on p and may change from line to line (c(·) without a prime always denotes conductances). For f: V → ℝ write ∇_{uv}f := f(u) − f(v), and for u ∈ I (for u ∈ V in §10)

  Lf(u) := Σ_{v~u} φ(∇_{uv}f).

y = 𝓜f(u) is the unique root of the strictly increasing function y ↦ Σ_{v~u} φ(y − f(v)); hence f(u) ≥ 𝓜f(u) ⇔ Lf(u) ≥ 0. Edges inside B are ignored; "edge" means an edge with at least one endpoint in I. d_u := number of neighbours of u in I; Σ_{u∈I} d_u = 2|E_I| ≤ nD, and 1 ≤ D ≤ n.
θ := θ_p. A path in G between two vertices, or from a vertex of I to B (stopped at the first vertex of B), can be taken with distinct vertices; the latter has at most n edges.

**(1.1) Secant slopes.** For (a,b) ≠ (0,0) let c(a,b) := (p−1)∫_0^1 |b + t(a−b)|^{p−2} dt. Then φ(a) − φ(b) = c(a,b)(a − b) and

  c′ (|a|+|b|)^{p−2} ≤ c(a,b) ≤ C (|a|+|b|)^{p−2}, c(a,b) = c(b,a) = c(−a,−b).

*Proof.* p ≥ 2: the upper bound is clear. Lower bound: let |a| ≥ |b|; for t ∈ [3/4,1] one has |b + t(a−b)| ≥ t|a| − (1−t)|b| ≥ |a|/2 ≥ (|a|+|b|)/4. 1 < p < 2: the lower bound (constant p−1) is clear because |b + t(a−b)| ≤ |a|+|b|. Upper bound: if |a−b| ≥ (|a|+|b|)/2 then
|φ(a)−φ(b)| ≤ 2(|a|+|b|)^{p−1} ≤ 4(|a|+|b|)^{p−2}|a−b|. If |a−b| < (|a|+|b|)/2, then a and b have the same sign and min(|a|,|b|) = (|a|+|b|−|a−b|)/2 > (|a|+|b|)/4, so |φ′| ≤ (p−1)4^{2−p}(|a|+|b|)^{p−2} on the segment. ∎

Consequences, using |a|+|b| ≥ |a−b|:

  (1.2) |φ(a) − φ(b)| ≥ c′|a−b|^{p−1} if p ≥ 2;  |φ(a) − φ(b)| ≤ C|a−b|^{p−1} if 1 < p ≤ 2.

For p = 2 put |x|^{p−2} := 1 for all x (also x = 0) and c(0,0) := 1; for p > 2 put c(0,0) := 0.

**(1.3) Properties of 𝓜.** (a) f ≤ g on the neighbours of u ⇒ 𝓜f(u) ≤ 𝓜g(u), with strict inequality if f(v) < g(v) for one neighbour v. (b) 𝓜(αf + s) = α𝓜f + s for α, s ∈ ℝ. (c) |𝓜f(u) − 𝓜g(u)| ≤ max_{v~u}|f(v) − g(v)|. (d) 𝓜f(u) depends continuously on f and does not depend on f(u).
All are immediate from the equation Σφ(y − f(v)) = 0 ((c) follows from (a), (b)).

**(1.4) Comparison.** If g ≥ 𝓜g on I, h = 𝓜h on I, g ≥ h on B, then g ≥ h on V. *Proof.* Otherwise m := min(g−h) < 0 is attained exactly on a set A ≠ ∅, A ⊂ I. For u ∈ A: g(u) ≥ 𝓜g(u) ≥ 𝓜(h+m)(u) = h(u)+m = g(u), so 𝓜g(u) = 𝓜(h+m)(u), and by the strict part of (1.3a) all neighbours of u are in A.
As G is connected, A = V, a contradiction. ∎ In particular (compare with constants) min_B f₀ ≤ h ≤ max_B f₀, so osc_V h ≤ 1 in the situation of the theorems.

**(1.5) Summation by parts.** If c(u,v) = c(v,u) are numbers on the edges, L_c f(u) := Σ_{v~u} c(u,v)∇_{uv}f, and ξ = 0 on B, then Σ_{u∈I} ξ(u) L_c f(u) = Σ_e c(e)∇_eξ ∇_ef. The same holds for any antisymmetric function F(u,v) on edges: Σ_{u∈I} ξ(u) Σ_{v~u}F(u,v) = Σ_e F(e)∇_eξ.

## 2. Reduction to decreasing profiles

max_V |f_t − h| is nonincreasing in t, for every order of updates, by (1.3c) with g = h. So τ_p(ε) is also the time after which the distance is always ≤ ε.

**Lemma 2.1.** Let |f₀ − h| ≤ δ on V, f₀ = h on B. Let f^±_t be the dynamics with the same update vertices started from f^±_0 := h ± δ1_I. Then f^−_t ≤ f_t ≤ f^+_t and f^−_t ≤ h ≤ f^+_t. Moreover f^+_t is nonincreasing in t and f^+_t ≥ 𝓜f^+_t on I for all t.
*Proof.* The inequalities follow from (1.3a) by induction. 𝓜f^+_0(u) ≤ 𝓜(h+δ)(u) = h(u)+δ = f^+_0(u) for u ∈ I. If f ≥ 𝓜f on I and f′ arises by updating f at u, then f′ ≤ f, f′(u) = 𝓜f(u) = 𝓜f′(u), and for v ∈ I∖{u}: f′(v) = f(v) ≥ 𝓜f(v) ≥ 𝓜f′(v). ∎

Because 𝓜(−f) = −𝓜f, the function −f^−_t is of the same type for −h. So all upper bounds have only to be proved for f^+, for all p-harmonic h with osc h ≤ 1 (for p ≥ 2: for arbitrary real boundary values).

## 3. The elliptic estimate, the barrier, and Theorem 5

**Proposition 3.1 (elliptic estimate).** Let h = 𝓜h on I (arbitrary real boundary values), let g: V → ℝ satisfy g = h on B and 0 ≤ g − 𝓜g ≤ η on I with η > 0, and let M := max_V(g − h) (≥ 0 by (1.4)). There is C_E = C_E(p) ≥ 1 such that
 (a) if p ≥ 2, then M ≤ C_E n² D^{θ_p} η;
 (b) if 1 < p < 2, osc_V h ≤ 1 and M ≤ 1, then M ≤ C_E (n^p D η^{p−1} + η).

The proofs are in §5 (p ≥ 2) and §6 (1 < p < 2). This section and the next one derive the dynamical theorems from it.

**Lemma 3.2 (barrier).** Let either p ≥ 2, δ > 0, η := δ/(4C_E n²D^{θ}); or 1 < p < 2, osc_V h ≤ 1, 0 < δ ≤ 1, η := c₀(δ/(n^pD))^{1/(p−1)}, where c₀ = c₀(p) ∈ (0,1/4] is so small that C_E(c₀^{p−1}+c₀) ≤ 1/4.
Then there is G: V → ℝ with G = h on B, G − 𝓜G = η on I, and h ≤ G ≤ h + δ/4.

*Proof.* Let G⁰ := h, and G^{k+1} := 𝓜G^k + η on I, G^{k+1} := h on B. Then 0 ≤ G^{k+1} − G^k ≤ η on V for all k: for k = 0 the difference is η1_I, and for k ≥ 1 it equals 𝓜G^k − 𝓜G^{k−1} ∈ [0, max(G^k − G^{k−1})] on I by (1.3a,c). Hence
G^k − 𝓜G^k = η − (G^{k+1} − G^k) ∈ [0,η] on I, so G^k satisfies the hypothesis of Proposition 3.1. For p ≥ 2 this gives G^k ≤ h + δ/4. For 1 < p < 2 note that η ≤ c₀δ ≤ δ/4 (as 1/(p−1) > 1, δ ≤ 1) and C_E(n^pDη^{p−1}+η) ≤ C_E(c₀^{p−1}+c₀)δ ≤ δ/4; if G^k ≤ h + δ/4 (true for
k = 0), then G^{k+1} ≤ h + δ/4 + η ≤ h + 1, and Proposition 3.1(b) gives G^{k+1} ≤ h + δ/4. So G^k increases to a finite limit G ≤ h + δ/4, and G = 𝓜G + η on I by continuity. ∎

**Lemma 3.3 (one sweep).** Let G, η be as in Lemma 3.2 and let s ≥ 0 be a number. If f = h on B and f ≤ G + s on V at some time, then this remains true at all later times, and after the next complete sweep f ≤ G + max(s − η, 0) on V (from then on).
*Proof.* If f ≤ G + s, then an update at u gives 𝓜f(u) ≤ 𝓜(G+s)(u) = 𝓜G(u) + s = G(u) − η + s. So f ≤ G + s persists, and after its first update in the sweep the value at u is always ≤ G(u) + s − η. On B, f = h = G. ∎

**3.4. Proof of Theorem 5.** Let |f − h| ≤ δ at some time (δ > 0; δ ≤ 1 if p < 2). By Lemma 2.1 it suffices to consider the dynamics started from h + δ1_I ≤ G + δ (and the symmetric one). After ⌈δ/η⌉ sweeps Lemma 3.3 gives f ≤ G ≤ h + δ/4. So

  (3.1) ⌈δ/η⌉ consecutive disjoint sweeps reduce the bound |f − h| ≤ δ to |f − h| ≤ δ/2 (even δ/4).

Start with δ = 1 and use (3.1) for δ_j = 2^{−j}, j = 0, …, J−1, J := ⌈log₂(1/ε)⌉ ≤ 2log₂(1/ε). *p ≥ 2:* δ/η = 4C_En²D^θ does not depend on δ, so J⌈4C_En²D^θ⌉ ≤ C n²D^θ log(1/ε) sweeps are enough. *1 < p < 2:* δ_j/η_j = c₀^{−1}(n^pD)^{1/(p−1)} 2^{j(2−p)/(p−1)} ≥ 1, and the sum of
2δ_j/η_j over j < J is a geometric sum, ≤ C(n^pD)^{1/(p−1)} 2^{J(2−p)/(p−1)} ≤ C(n^pD)^{1/(p−1)} ε^{−(2−p)/(p−1)}; finally D ≤ n gives (n^pD)^{1/(p−1)} ≤ n^{(p+1)/(p−1)}. The inequality remains true later by §2.
One sweep of the cyclic relaxation consists of n updates, and n·n²D^θ ≤ n^{β_p}, n·n^{(p+1)/(p−1)} = n^{2p/(p−1)}. ∎

(For 2 ≤ p ≤ 3: 3 + (3−p)/(p−1) = 2p/(p−1) and D ≤ n; for p ≥ 3, θ = 0. This is n³D^{θ_p} ≤ n^{β_p}.)

## 4. Random updates without a factor log n

**Lemma 4.1 (averaging lemma).** Let 1 < p < ∞. There is κ = κ(p) ≥ 1 with the following property. Let a ∈ ℝ^d, Σ_zφ(a_z) = 0. Then there are q_z ≥ 0, Σ_zq_z = 1, depending only on p and a, such that for every X ∈ ℝ^d the root Y of Σ_z φ(a_z + Y − X_z) = 0 satisfies

  exp(κ(Y − 1/4)) ≤ Σ_z q_z exp(κX_z).

*Proof.* Put b_z := (1+|a_z|)^{p−2}, q_z := b_z/Σb. Replacing X by X + s changes Y to Y + s; so we may assume Y = 1/4. Then Σφ(a_z + 1/4 − X_z) = 0 = Σφ(a_z). Let P := {z: X_z > 0}. For z ∉ P, φ(a_z+1/4−X_z) ≥ φ(a_z+1/4). Hence

  (4.1) Σ_z [φ(a_z+1/4) − φ(a_z)] ≤ Σ_{z∈P} [φ(a_z+1/4) − φ(a_z+1/4−X_z)].

By (1.1) each term on the left is ≥ c′(|a_z+1/4|+|a_z|)^{p−2} ≥ c′b_z, because |a+1/4|+|a| lies between (1+|a|)/8 and 2(1+|a|). For a term on the right put s = a_z+1/4, X = X_z > 0; by (1.1) it is ≤ C(|s|+|s−X|)^{p−2}X.
If p ≥ 2, then |s|+|s−X| ≤ 2|s|+X ≤ 2(1+|a_z|)(1+X), so the term is ≤ C b_z(1+X)^{p−2}X. If p < 2, then |s|+|s−X| ≥ max(|s|,X); for |a_z| ≥ 1 we have |s| ≥ 3|a_z|/4 ≥ 3(1+|a_z|)/8 and the term is ≤ C b_zX; for |a_z| < 1 we have b_z ≥ 2^{p−2} and the term is ≤ CX^{p−1} ≤ Cb_zX^{p−1}.
So every term on the right is ≤ C b_zω(X_z), ω(X) := X(1+X)^{p−2} for p ≥ 2, ω(X) := X + X^{p−1} for p < 2. Dividing (4.1) by Σb we get Σ_{z∈P} q_zω(X_z) ≥ c_* with c_* = c_*(p) > 0. Since ω is continuous, ω(0) = 0, and ω grows polynomially, there is κ = κ(p) ≥ 1 with ω(X) ≤ c_*e^{κX} for all X ≥ 0. Therefore
Σ_zq_ze^{κX_z} ≥ Σ_{z∈P}q_zω(X_z)/c_* ≥ 1 = exp(κ(Y−1/4)). ∎

(The essential point: the weights q do not depend on X. The true averaging weights of 𝓜 do depend on the profile, and for p > 2 they prefer the neighbours with exceptional values.)

**Proposition 4.2 (one halving, random updates).** Let G, η, δ be as in Lemma 3.2 and suppose δ/η ≥ 4κ^{−1}log(2n), δ/η ≥ 1. Let f₀ := h + δ1_I and T := min{t: f_t ≤ h + δ/2 on V}. Then 𝐄T ≤ C n δ/η.

*Proof.* Let ϱ := e^{−κ/2} − e^{−3κ/4} ∈ (0,1) and m := ⌈n log(1/ϱ)⌉ ≤ Cn. Block j consists of the times (j−1)m+1, …, jm. Let g_j := f_{jm} and let A_j ⊂ I be the random set of vertices that are not updated in block j. Then P(u ∈ A_j) = (1−1/n)^m ≤ e^{−m/n} ≤ ϱ, and A_j is independent of A_1, …, A_{j−1}.
By Lemma 2.1 f_t is nonincreasing in t. If u ∉ A_j and r is the last update time of u in block j, then g_j(u) = f_r(u) = 𝓜f_{r−1}(u) ≤ 𝓜g_{j−1}(u). If u ∈ A_j, then g_j(u) = g_{j−1}(u).

Define s_j: V → ℝ: s_0 := δ1_I; s_j := 0 on B; for u ∈ I, s_j(u) := s_{j−1}(u) if u ∈ A_j, and s_j(u) := 𝓜(G + s_{j−1})(u) − G(u) if u ∉ A_j. By induction and (1.3a), g_j ≤ G + s_j on V. The function s_j depends only on A_1, …, A_j.

Let u ∈ I∖A_j. Apply Lemma 4.1 to the neighbours z of u with a_z := (𝓜G(u) − G(z))/η (so Σφ(a_z) = 0), X_z := s_{j−1}(z)/η. The root is Y = (𝓜(G+s_{j−1})(u) − 𝓜G(u))/η, and s_j(u)/η = Y − (G(u) − 𝓜G(u))/η = Y − 1. With E_j := exp(κs_j/η) we get

  (4.2) E_j(u) = e^{κ(Y−1)} ≤ e^{−3κ/4} Σ_{z~u} q_{u,z}E_{j−1}(z), u ∈ I∖A_j,

with nonrandom weights q_{u,z}, Σ_zq_{u,z} = 1; and E_j(u) = E_{j−1}(u) for u ∈ A_j, E_j = 1 on B. Let μ_j := max{1, max_{u∈I} 𝐄E_j(u)}. Since E_{j−1} and A_j are independent, 𝐄E_j(u) ≤ e^{−3κ/4}μ_{j−1} + ϱμ_{j−1} = e^{−κ/2}μ_{j−1}. So μ_j ≤ max{1, e^{−κ/2}μ_{j−1}}, μ_0 = e^{κδ/η}, and μ_J = 1 for J := ⌈2δ/η⌉.
By Markov's inequality and the union bound P(max_I s_J > δ/4) ≤ n e^{−κδ/(4η)} ≤ 1/2. On the complement f_{Jm} ≤ G + δ/4 ≤ h + δ/2. Hence P(T > Jm) ≤ 1/2. As f_{Jm} ≤ h + δ1_I in any case, monotonicity and the Markov property give P(T > iJm) ≤ 2^{−i}, so 𝐄T ≤ 2Jm ≤ C n δ/η. ∎

The hypothesis δ/η ≥ max{1, 4κ^{−1}log(2n)} always holds in Lemma 3.2 (with δ ≤ 1 if p < 2): since C_E ≥ 1, c₀ ≤ ¼ and κ ≥ 1, δ/η = 4C_En²D^θ ≥ 4n² if p ≥ 2, and δ/η = c₀^{−1}δ^{−(2−p)/(p−1)}(n^pD)^{1/(p−1)} ≥ 4n^{p/(p−1)} ≥ 4n² if 1 < p < 2; and log(2n) ≤ n² for n ≥ 1.

## 5. Proof of Proposition 3.1(a): p ≥ 2

Let w := g − h ≥ 0, w = 0 on B, M = max w; assume M > 0. For an edge {u,v} put c(u,v) := c(∇_{uv}g, ∇_{uv}h) (secant slope, symmetric) and

  F(u,v) := φ(∇_{uv}g) − φ(∇_{uv}h) = c(u,v)∇_{uv}w, λ(u) := Σ_{v~u}F(u,v) = L_cw(u) = Lg(u) − Lh(u) = Lg(u) ≥ 0 (u ∈ I).

F(u,v) has the sign of ∇_{uv}w. By (1.1), for every edge e,

  (5.1) c′(|∇_eg|+|∇_eh|)^{p−2} ≤ c(e) ≤ C(|∇_eh|^{p−2} + |∇_ew|^{p−2}),  c(e) ≥ c′|∇_ew|^{p−2},  |F(e)| ≥ c′|∇_ew|^{p−1}.

**Step 1 (bound for λ).** With c(u) := Σ_{v~u}c(u,v) we have

  (5.2) λ(u) ≤ C(η c(u) + η^{p−1}d_u), u ∈ I.

Let Δ := g(u) − 𝓜g(u). Then 0 ≤ Δ ≤ η, and Δ ≤ g(u) − 𝓜h(u) = w(u) because g ≥ h. Since Σ_vφ(∇_{uv}g − Δ) = 0, λ(u) = Σ_v[φ(∇_{uv}g) − φ(∇_{uv}g−Δ)] ≤ (p−1)ΔΣ_v(|∇_{uv}g|+Δ)^{p−2}. If v ∈ B, then Δ ≤ w(u) = ∇_{uv}w ≤ |∇_{uv}g|+|∇_{uv}h|, and by (5.1) the
summand is ≤ C c(u,v). If v ∈ I, the summand is ≤ 2^{p−2}(|∇_{uv}g|^{p−2}+η^{p−2}) ≤ C c(u,v) + Cη^{p−2}. (Here the neighbours in B cost nothing: no dependence on |B| or on the full degrees.)

**Step 2 (two flows).** Let i_h(u,v) := φ(∇_{uv}h), i_w := F. For (i,k) = (i_h,h) and for (i,k) = (i_w,w): i(u,v) > 0 ⇔ k(u) > k(v); and the divergence Σ_{v~u}i(u,v) is ≥ 0 for u ∈ I (it is 0, respectively λ(u)). So i is a finite acyclic flow whose only sinks are in B, and it has a decomposition into finitely
many directed paths γ with weights i_γ > 0: along γ the function k is strictly decreasing, all inner vertices of γ are in I, γ ends in B, γ starts in B or at a vertex of I with positive divergence, Σ_{γ∋e}i_γ = |i(e)| for every edge e, and Σ_{γ starts at u}i_γ = Σ_{v~u}i(u,v) for u ∈ I. (Start at a source, follow edges with
positive remaining flow until B is reached, subtract the minimum; each step removes an edge or a source.) Moreover, for both flows,

  (5.3) |i(e)|^{(p−2)/(p−1)} ≤ C₀c(e),  |∇_ek|^{p−1} ≤ C₀|i(e)|.

For i_h this is (5.1). For i_w: |F|^{p−2} = c(e)^{p−2}|∇_ew|^{p−2} ≤ C c(e)^{p−1}, and the second inequality is in (5.1).

**Step 3 (the top set).** A := {v: w(v) ≥ M/2} ⊂ I, J := Σ_{v∈A}λ(v). Then

  (5.4) J ≥ c′(M/n)^{p−1}.

Let w^♭ := (w − M/2)_+. By (1.5) and (5.1), (M/2)J ≥ Σ_uλ(u)w^♭(u) = Σ_eF(e)∇_ew^♭ ≥ c′Σ_e|∇_ew^♭|^p. On a path with at most n edges from a maximum point of w to B the numbers |∇_ew^♭| have sum ≥ M/2, so by Hölder Σ_e|∇_ew^♭|^p ≥ (M/2)^pn^{1−p}.

**Step 4 (the potential ψ).** Consider the network N_c on V with the edges e with c(e) > 0 and conductances c(e). Let K ⊃ B be the set of the vertices that are connected with B in N_c. As J > 0, there are paths γ of the flow i_w that start in A; they end in B and c > 0 on their edges, so they start in A∩K, and A∩K ≠ ∅.
Let ψ = 0 on B ∪ (V∖K), ψ = R on A∩K, L_cψ = 0 on (I∩K)∖A, where R > 0 is chosen such that μ := L_cψ|_I has total mass 1. (Then R is the effective resistance between A∩K and B.) By the maximum principle 0 ≤ ψ ≤ R, so μ ≥ 0; μ is a probability measure carried by A∩K (on V∖K, L_cψ = 0 because c = 0
on the edges between K and V∖K). By (1.5), used twice,

  (5.5) M/2 ≤ Σ_{u∈I}μ(u)w(u) = Σ_ec(e)∇_eψ∇_ew = Σ_{u∈I}ψ(u)λ(u).

*Flux through levels.* For 0 ≤ r″ < r′ ≤ R let ψ^♯ := min(max(ψ,r″),r′) − r″. As ψ^♯ = r′−r″ on supp μ and ψ^♯ = 0 on B,

  (5.6) Σ_ec(e)|∇_eψ^♯|² ≤ Σ_ec(e)∇_eψ^♯∇_eψ = Σ_{u∈I}ψ^♯(u)μ(u) = r′ − r″.

*Unit current.* c(u,v)∇_{uv}ψ is an acyclic flow of strength 1 from A∩K to B; it decomposes into paths of total weight 1, each with distinct vertices and at most n edges. So

  (5.7) Σ_ec(e)|∇_eψ| ≤ n.

*Bound for R.* Let i′(e) := Σ i_γ over the paths γ ∋ e of i_w that start in A; their total weight is J. Summing ∇ψ along the paths, JR = Σ_γ i_γ·R ≤ Σ_ei′(e)|∇_eψ| ≤ (Σ_ec(e)|∇_eψ|²)^{1/2}(Σ_ei′(e)²/c(e))^{1/2}, and Σ_ec(e)|∇_eψ|² = R. Since i′ ≤ |F| and i′ ≤ J, (5.3) gives
i′²/c ≤ C₀ i′^{2−(p−2)/(p−1)} = C₀i′^{p/(p−1)} ≤ C₀J^{1/(p−1)}i′, and Σ_ei′(e) ≤ nJ. So J²R ≤ C₀nJ^{p/(p−1)}, i.e. R ≤ C₀nJ^{−(p−2)/(p−1)}, and by (5.4)

  (5.8) R ≤ C n (n/M)^{p−2}.

**Step 5 (flow through {ψ > r}; p > 2).** Let 0 < r < R, V_r := {v: ψ(v) > r} ⊂ I, m_r := #{v: r/2 < ψ(v) ≤ r}. Let i be one of the flows i_h, i_w and let Q be the total weight of the paths γ of i that visit V_r. Then

  (5.9) Q^{(p−2)/(p−1)} ≤ 2C₀(m_r+1)/r.

*Proof.* Let γ visit V_r. Let y be the first vertex of γ after its first visit to V_r with ψ(y) ≤ r/2 (it exists, since γ ends in B), and x the last vertex of γ in V_r before y. Let γ′ be the piece of γ from x to y. Its inner vertices have r/2 < ψ ≤ r, so γ′ has at most m_r+1 edges. With r′ = r, r″ = r/2, ψ^♯(x) − ψ^♯(y) = r/2.
Let i′(e) := Σ{i_γ: e ∈ γ′}. Then i′ ≤ |i(e)|, i′ ≤ Q, Σ_ei′(e) ≤ Q(m_r+1), and by (5.6), (5.3)

  Q r/2 ≤ Σ_ei′(e)|∇_eψ^♯| ≤ (r/2)^{1/2}(Σ_ei′(e)²/c(e))^{1/2} ≤ (r/2)^{1/2}(C₀Q^{1/(p−1)}Q(m_r+1))^{1/2}.

Hence Q^{2−p/(p−1)} ≤ 2C₀(m_r+1)/r, and 2 − p/(p−1) = (p−2)/(p−1). ∎

**Step 6 (sum of the conductances inside {ψ > r}; p > 2).**

  (5.10) Σ_{e⊂V_r}c(e) ≤ C n D^θ (m_r+1)/r.

*Proof.* By (5.1) it suffices to bound Σ_{e⊂V_r}|∇_ek|^{p−2} for k = h and for k = w; let i be the corresponding flow and Q as in Step 5. Number V_r = {v_1, …, v_N}, N ≤ n, so that k(v_1) ≤ … ≤ k(v_N); for e = {v_a,v_b}, a < b, let ρ(e) := b − a. Let 1 ≤ a′ < N. Along a path γ of i the function k strictly decreases,
hence the indices of the vertices of γ that lie in V_r strictly decrease, and at most one edge of γ inside V_r joins {v_1..v_{a′}} with {v_{a′+1}..v_N}. So the sum of |i(e)| over all edges e ⊂ V_r that cross this cut is ≤ Q. Summation over a′ gives

  (5.11) Σ_{e⊂V_r}|i(e)|ρ(e) ≤ nQ, hence by (5.3) Σ_{e⊂V_r}|∇_ek|^{p−1}ρ(e) ≤ C₀nQ.

Fix a, and let b_1 < … < b_q be the indices > a of the neighbours of v_a in V_r; q = q_a. Let G_j := k(v_{b_j}) − k(v_a) ≥ 0, which is nondecreasing in j, and ρ_j := b_j − a ≥ j; T_a := Σ_jG_j^{p−1}ρ_j. At least q/2 of the indices j satisfy j > q/2; so by monotonicity and Hölder with the exponents (p−1)/(p−2), p−1,

  Σ_{j=1}^qG_j^{p−2} ≤ 2Σ_{j>q/2}G_j^{p−2} ≤ 2(Σ_{j>q/2}G_j^{p−1})^{(p−2)/(p−1)} q^{1/(p−1)} ≤ 2((2/q)T_a)^{(p−2)/(p−1)} q^{1/(p−1)} ≤ 4 T_a^{(p−2)/(p−1)} q^{(3−p)/(p−1)}.

Sum over all a with q_a ≥ 1 and use Hölder once more, and ΣT_a ≤ C₀nQ:

  Σ_{e⊂V_r}|∇_ek|^{p−2} ≤ 4(C₀nQ)^{(p−2)/(p−1)} (Σ_{a: q_a≥1}q_a^{3−p})^{1/(p−1)}.

If p ≥ 3, the last sum is ≤ n. If 2 < p < 3, then Σ_aq_a ≤ |E_I| ≤ nD and by Jensen the last sum is ≤ n^{p−2}(nD)^{3−p} = nD^{3−p}. In both cases its power 1/(p−1) is ≤ n^{1/(p−1)}D^θ. So Σ_{e⊂V_r}|∇_ek|^{p−2} ≤ C nD^θQ^{(p−2)/(p−1)}, and (5.9) gives (5.10). ∎

(The monotonicity of G_j is what avoids a factor (log D)^{1/2} at p = 3: Hölder with the weights ρ(e) alone would produce Σ1/ρ.)

**Step 7 (the main sum).**

  (5.12) Σ_{u∈I}ψ(u)c(u) ≤ C n²D^θ.

*Proof.* With ψ_*(e) := min(ψ(u),ψ(v)) for e = {u,v} we have Σ_{u∈I}ψ(u)c(u) = Σ_ec(e)(ψ(u)+ψ(v)) = Σ_ec(e)(2ψ_*(e)+|∇_eψ|) ≤ 2Σ_{e⊂I}c(e)ψ_*(e) + n by (5.7); the edges to B have ψ_* = 0. For p = 2: c ≡ 1, ψ ≤ R ≤ Cn by (5.8), so the sum is ≤ C|E_I|n + n ≤ Cn²D, and θ_2 = 1.
Let p > 2, r_j := R2^{−j}, M_j := #{v: r_{j+1} < ψ(v) ≤ r_j}, j ≥ 0; ΣM_j ≤ n. If e ⊂ I and r_{j+1} < ψ_*(e) ≤ r_j, then M_j ≥ 1 and e ⊂ V_{r_{j+1}}. By (5.10) with r = r_{j+1}, m_r = M_{j+1}, the edges with this j contribute to Σc(e)ψ_*(e) at most r_j·CnD^θ(M_{j+1}+1)/r_{j+1} = 2CnD^θ(M_{j+1}+1).
Only the j with M_j ≥ 1 occur; there are at most n of them, so the total is ≤ 2CnD^θ(n+n). ∎

(The restriction to the levels with M_j ≥ 1, and the number m_r instead of n in (5.9), remove the factor log that a naive dyadic sum would give.)

**Step 8 (end).** By (5.5), (5.2), (5.12), (5.8) and Σd_u ≤ nD,

  M/2 ≤ CηΣ_uψ(u)c(u) + Cη^{p−1}RΣ_ud_u ≤ C₁ηn²D^θ + C₁η^{p−1}n^pD M^{−(p−2)}.

If the first term is ≥ M/4, we are done. Otherwise M^{p−1} ≤ 4C₁n^pDη^{p−1}, so M ≤ C(n^pD)^{1/(p−1)}η, and (n^pD)^{1/(p−1)} ≤ n²D^θ: for 2 ≤ p ≤ 3 the quotient n²D^θ/(n^pD)^{1/(p−1)} equals (n/D)^{(p−2)/(p−1)} ≥ 1; for p ≥ 3, (n^pD)^{1/(p−1)} ≤ n^{(p+1)/(p−1)} ≤ n². ∎

## 6. Proof of Proposition 3.1(b): 1 < p < 2

w, F, c(e), λ are as in §5 (c(e) is defined whenever (∇_eg,∇_eh) ≠ (0,0); F(e) = 0 otherwise). λ(u) = Lg(u) ≥ 0, Δ(u) := g(u) − 𝓜g(u) satisfies 0 ≤ Δ(u) ≤ min(η, w(u)), and 0 < M ≤ 1, osc_V h ≤ 1.

**Step 1.** *There is Λ = Λ(p) ≥ 1 such that w(u) ≥ Λη implies λ(u) ≤ Cη^{p−1}d_u + ½Σ_{v∈B,v~u}F(u,v).* We have λ(u) = Σ_v[φ(∇_{uv}g) − φ(∇_{uv}g−Δ)], Δ = Δ(u). For v ∈ I the summand is ≤ CΔ^{p−1} ≤ Cη^{p−1} by (1.2). Let v ∈ B, s := ∇_{uv}g, W := w(u); then ∇_{uv}h = s − W and F(u,v) = φ(s) − φ(s−W).
By (1.1) for 0 < Δ ≤ W

  (φ(s) − φ(s−Δ))/(φ(s) − φ(s−W)) ≤ C(Δ/W)·((|s|+|s−W|)/(|s|+|s−Δ|))^{2−p} ≤ C(Δ/W)(4W/Δ)^{2−p} ≤ C(Δ/W)^{p−1},

because |s|+|s−W| ≤ 2(|s|+W), |s|+|s−Δ| ≥ (|s|+Δ)/2 and (|s|+W)/(|s|+Δ) ≤ W/Δ. For Λ large the right side is ≤ CΛ^{−(p−1)} ≤ ½.

**Step 2 (energy).** Let w′ := (w − Λη)_+, M′ := max w′. If M ≤ 2Λη we are done; so let M > 2Λη, M′ ≥ M/2. By (1.5) and Step 1,

  Σ_eF(e)∇_ew′ = Σ_uλ(u)w′(u) ≤ Cη^{p−1}MΣ_ud_u + ½Σ_{u∈I,v∈B,u~v}F(u,v)w′(u).

F(e)∇_ew′ ≥ 0 for every edge, and for v ∈ B it equals F(u,v)w′(u). So the last term can be absorbed:

  (6.1) Σ_eF(e)∇_ew′ ≤ C η^{p−1} n D M.

**Step 3 (a monotone path).** *From every u ∈ I there is a path to B with distinct vertices along which h is nonincreasing.* Let S be the set of vertices that can be reached from u by paths along which h is nonincreasing and whose vertices, except possibly the last one, are in I. Suppose S∩B = ∅ and let v ∈ S minimize h on S. No neighbour of v has a smaller value of h (it would be in S),
so by Lh(v) = 0 all neighbours have the value h(v); they are in S and are again minimizers. By connectivity S = V, a contradiction. Deleting loops keeps the monotonicity.

**Step 4.** Take such a path from a maximum point of w to B; it has at most n edges, and Σ|∇_eh| ≤ 1 along it. Let X := Σ|∇_ew′| over its edges; X ≥ M′ ≥ M/2. On an edge with ∇_ew′ ≠ 0,

  F(e)∇_ew′ = c(e)|∇_ew||∇_ew′| ≥ (p−1)(2|∇_eh|+|∇_ew|)^{p−2}|∇_ew||∇_ew′| ≥ (p−1)(2|∇_eh|+|∇_ew′|)^{p−2}|∇_ew′|²,

because c(e) ≥ (p−1)(|∇_eg|+|∇_eh|)^{p−2}, |∇_ew′| ≤ |∇_ew|, and x ↦ x(2b+x)^{p−2} is nondecreasing on (0,∞) for b ≥ 0. By Cauchy–Schwarz, (6.1), and Hölder (Σx_i^{2−p} ≤ n^{p−1}(Σx_i)^{2−p} for at most n terms)

  X² ≤ C η^{p−1}nDM · Σ(2|∇_eh|+|∇_ew′|)^{2−p} ≤ C₂ η^{p−1} n^pD M (2+X)^{2−p}.

If X ≤ 1, then M²/4 ≤ X² ≤ 3C₂η^{p−1}n^pDM, so M ≤ 12C₂n^pDη^{p−1}. If X > 1, then (2+X)^{2−p} ≤ 3X^{2−p}, 1 < X^p ≤ 3C₂η^{p−1}n^pDM, and since M ≤ 1 we get M ≤ 1 ≤ 3C₂n^pDη^{p−1}. ∎

## 7. Proof of Theorems 1, 1′ and 2

Let τ := τ_p(ε), J := ⌈log₂(1/ε)⌉ ≤ 2log₂(1/ε), δ_j := 2^{−j}, and S_j := min{t: |f_t − h| ≤ δ_j on V}; S_0 = 0 since f₀, h ∈ [0,1], and τ ≤ S_J. By the strong Markov property, Lemma 2.1 (applied at time S_j with δ = δ_j to both f^+ and f^−) and Proposition 4.2,

  𝐄(S_{j+1} − S_j) ≤ 2·C n δ_j/η_j, η_j from Lemma 3.2 for δ = δ_j.

*p ≥ 2:* δ_j/η_j = 4C_En²D^θ, so 𝐄τ ≤ C n³D^{θ_p} J ≤ C n³D^{θ_p}log(1/ε). This is **Theorem 1′**, and **Theorem 1** follows from n³D^{θ_p} ≤ n^{β_p}.

*1 < p < 2:* δ_j/η_j = c₀^{−1}(n^pD)^{1/(p−1)}2^{j(2−p)/(p−1)}, and the geometric sum over j < J gives

  𝐄τ ≤ C n (n^pD)^{1/(p−1)} ε^{−(2−p)/(p−1)} = C n^{(2p−1)/(p−1)}D^{1/(p−1)}ε^{−(2−p)/(p−1)} ≤ C n^{2p/(p−1)}ε^{−(2−p)/(p−1)}.

This is **Theorem 2** (with a refinement in D). ∎

*Degenerate situations.* n = 1: D = 1, one update at the single interior vertex gives f = h, so τ ≤ 1; the bounds are true. Zero differences: for p > 2 edges with ∇g = ∇h = 0 have c(e) = 0; they carry no flow and are removed from N_c in Step 4 of §5. For p < 2 they carry F = 0 and are not used. Boundary edges: (5.2) and Step 1 of §6 are exactly the places where
the full degrees could enter; there Δ(u) ≤ w(u) is used. The constants do not depend on |B|, because only d_u (interior neighbours) and n occur.

## 8. Theorem 3 (sharpness)

Here |B| = 1, f₀ = 1 on I, f₀ = 0 on B, so h = 0 and τ_p(ε) = min{t: max_I f_t ≤ ε}.

**8.1. p ≥ 3: the path.** Let V = {0,1,…,n}, B = {0}, edges {k−1,k}, n ≥ 2. For 1 ≤ k < n, 𝓜f(k) = (f(k−1)+f(k+1))/2, and 𝓜f(n) = f(n−1), for every p. By §2, f_t ≥ 𝓜f_t and f_t ≥ 0; so f_t is concave on {0,…,n}, f_t(n) ≥ f_t(n−1), hence f_t is nondecreasing in k. An update at u therefore gives a new value ≥ ½f_t(u):
for u < n it is ≥ f_t(u+1)/2, and for u = n it is f_t(n−1) ≥ ((n−1)/n)f_t(n) by concavity and f_t(0) = 0. In particular f_t(n) > 0 for all t.

Let χ(k) := sin(πk/(2n)), ρ := cos(π/(2n)). Then 𝓜χ = ρχ on {1,…,n}. Let S_t := Σ_{k=1}^n deg(k)χ(k)f_t(k) > 0. With the reversibility of simple random walk (deg(k)-symmetry of the matrix of 𝓜 on I, zero values at 0),

  𝐄[S_t − S_{t+1} | f_t] = (1/n)Σ_kdeg(k)χ(k)(f_t − 𝓜f_t)(k) = (1/n)Σ_kdeg(k)f_t(k)(χ − 𝓜χ)(k) = ((1−ρ)/n)S_t.

Since S_t/2 ≤ S_{t+1} ≤ S_t and log(1−x) ≥ −(2log2)x on [0,½], 𝐄[log S_{t+1} − log S_t | f_t] ≥ −(2log2)(1−ρ)/n ≥ −2/n³. So log S_t + 2t/n³ is a submartingale with bounded increments. If 𝐄τ = ∞ nothing has to be proved; otherwise optional stopping at τ = τ_p(ε) gives 𝐄log S_τ ≥ log S_0 − 2𝐄τ/n³. But S_τ ≤ εS_0. Hence

  (8.1) 𝐄τ_p(ε) ≥ (n³/2)log(1/ε) for every ε ∈ (0,1) and n ≥ 2 (every p ∈ (1,∞) on this graph).

**8.2. Clique and path; every p ∈ (1,∞) and every order of updates.** Put q := p − 1 > 0. Let n ≥ 12, m := ⌈n/2⌉ ≥ 6, ℓ := n − m + 1 ≥ 2. The graph consists of a complete graph K on m vertices, one of them called x, and a path b = y_0, y_1, …, y_ℓ = x; B = {b}, |I| = m + ℓ − 1 = n. K′ := K∖{x}. Let

  α := 2/(ℓ(m−1)^{1/q}), ĝ := 1 on K′, ĝ(y_j) := (1−α)j/ℓ (0 ≤ j ≤ ℓ), P := ⌊m/6⌋, ζ := (3/m)^{1/q}α.

ζ ≤ C n^{−1−2/q} = C n^{−(p+1)/(p−1)}; for n ≥ n_p we have α < 1, (3/m)^{1/q} ≤ ½ and ζ ≤ ½.

*Claim.* Let n ≥ n_p, s > 0. If f ≥ sĝ on V (f(b) = 0), then after at most P further updates, in any order, f ≥ s(1−ζ)ĝ.

*Proof.* Let e(z) := (s − f(z))_+ for z ∈ K′, and let U be the set of the z ∈ K′ that have been updated since the start; e = 0 outside U and |U| ≤ m/6. We show that during these updates

  (8.2) f(y_j) ≥ s(1−α)j/ℓ (0 ≤ j ≤ ℓ), and e(z)^q ≤ β := 3(αs)^q/m, i.e. e(z) ≤ ζs ≤ αs/2 (z ∈ K′).

An update at y_j, 0 < j < ℓ, gives the mean of two values (for every p) and preserves (8.2). Update at x: let y_* := s(1−α). By (8.2), Σ_{v~x}φ(y_* − f(v)) ≤ φ(s(1−α)/ℓ) − (m−1)φ(αs/2) ≤ 0, because (m−1)^{1/q}α/2 = 1/ℓ. So the new value at x is ≥ y_*. Update at z ∈ K′: by monotonicity the new value is ≥ s − e₀, where e₀ ≥ 0 is
determined by replacing f(x) by s(1−α) and f(z′) by s − e(z′):

  Σ_{z′∈K′∖{z}} φ(e₀ − e(z′)) = φ(αs − e₀) ≤ (αs)^q.

The z′ ∉ U contribute e₀^q each; the z′ ∈ U contribute at least −β each. So (m − 2 − m/6)e₀^q ≤ (αs)^q + (m/6)β, and as m − 2 − m/6 ≥ m/2, e₀^q ≤ (2/m)(αs)^q + β/3 = β. This proves (8.2), and (8.2) implies f ≥ s(1−ζ)ĝ. ∎

Start with f₀ = 1_I ≥ ĝ. By the Claim max_If_t ≥ (1−ζ)^{⌈t/P⌉} ≥ e^{−2ζ⌈t/P⌉} for all t and *for every order of updates*. Also every vertex of I must be updated at least once before max f_t ≤ ε < 1. With x₀ := log(1/ε)/(2ζ): τ ≥ n, and max f_τ ≤ ε gives ⌈τ/P⌉ ≥ x₀, τ ≥ P(x₀−1). If x₀ ≥ 2 then τ ≥ Px₀/2 ≥ nx₀/48
(P ≥ m/12 ≥ n/24); if x₀ < 2 then τ ≥ n ≥ nx₀/2. So

  (8.3) τ_p(ε) ≥ (n/(96ζ))log(1/ε) ≥ c_p n^{2p/(p−1)}log(1/ε) for every ε ∈ (0,1), every order of updates, every p ∈ (1,∞), n ≥ n_p,

since 1 + (p+1)/(p−1) = 2p/(p−1). (8.1) for p ≥ 3 and (8.3) for 2 ≤ p ≤ 3 prove **Theorem 3**. ∎

## 9. Theorem 4 (p = 2)

For p = 2, 𝓜f(u) is the mean of f over the neighbours of u. For ε ∈ (0,½], let H_B be the hitting time of B; t_B ≥ 1.

**(a)** Let f₀: V → ℝ, f₀ = h on B, |f₀ − h| ≤ 1 (this contains f₀: V → [0,1]). Let (Z_i)_{i≥0} be simple random walk from u, independent of the u_t. Fix t. Define N_0 := 0, X_s := Z_{N_s}, N_s := N_{s−1} + 1 if u_{t−s+1} = X_{s−1}, and N_s := N_{s−1} otherwise (s = 1, …, t). By induction on t, f_t(u) = E^Z[f₀(X_t)] and h(u) = E^Z[h(X_t)]
(E^Z: expectation over Z for fixed u_1, …, u_t). A vertex of B is never left. Hence |f_t(u) − h(u)| ≤ P^Z(X_t ∈ I), and for every integer k ≥ 1

  P^Z(X_t ∈ I) ≤ P_u(H_B > k) + P^Z(N_t < k, X_t ∈ I) =: a + b_u.

Let k := ⌈2t_B⌉⌈log₂(2/ε)⌉. By Markov's inequality and the Markov property a ≤ ε/2. While the walk is in I, the event u_{t−s+1} = X_{s−1} has probability 1/n independently of the past (u_{t−s+1} is independent of Z and of u_t, …, u_{t−s+2}). So 𝐄b_u ≤ P(Bin(t,1/n) < k) ≤ exp(−t/(8n)) if t ≥ 2nk. With t := ⌈2nk + 8n log(4n/ε)⌉ this is
≤ ε/(4n), and P(max_{u∈I}b_u > ε/2) ≤ n(2/ε)(ε/(4n)) = ½. So P(τ_2(ε) > t) ≤ ½, for every such initial profile. As |f_t − h| ≤ 1 persists, the Markov property gives 𝐄τ_2(ε) ≤ 2t. Finally k ≤ C t_Blog(1/ε) and log(4n/ε) ≤ log n + 3log(1/ε) ≤ log n + 3t_Blog(1/ε), so 2t ≤ C n(t_Blog(1/ε) + log n) with an absolute C. ∎

**(b)** f₀ = 1_I, h = 0. F_t := 𝐄f_t satisfies F_{t+1} − F_t = (1/n)(𝓜F_t − F_t) on I, F_t = 0 on B, and F_t → 0 exponentially fast (𝓜 restricted to I is a substochastic matrix from whose every state B can be reached). Summation over t shows that v := Σ_{t≥0}F_t satisfies v − 𝓜v = n on I, v = 0 on B, i.e. v(u) = nE_u[H_B].
Choose u with E_u[H_B] = t_B, and τ := τ_2(ε). Since 0 ≤ f_t ≤ 1, and f_τ ≤ ε1_I, linearity, monotonicity and the strong Markov property give

  n t_B = 𝐄Σ_{t<τ}f_t(u) + 𝐄Σ_{t≥τ}f_t(u) ≤ 𝐄τ + ε n t_B, so 𝐄τ ≥ (1−ε)n t_B ≥ n t_B/2.

Moreover each vertex of I must be updated at least once before τ (its value is 1 > ε before). By the coupon collector problem 𝐄τ ≥ nΣ_{i≤n}1/i ≥ n log n. The mean of the two bounds gives 𝐄τ ≥ ¼n(t_B + log n). ∎

For fixed ε, (a) and (b) give the exact order n(t_B + log n) of sup_{f₀}𝐄τ_2(ε), with constants that depend on ε only.

## 10. Theorem 6 (consensus)

Now B = ∅, V = I, n = |V| ≥ 2, D := 2|E|/n ≤ n, 1 < p < ∞. 𝓔(f) := Σ_e|∇_ef|^p, λ(u) := Lf(u), Δ(u) := |f(u) − 𝓜f(u)|, 𝓙 := Σ_u(λ(u))_+ = ½Σ_u|λ(u)| (as Σλ(u) = 0). osc f_t is nonincreasing in t, and so is 𝓔(f_t).

**Lemma 10.1.** (i) An update at u lowers 𝓔 by at least c′|λ(u)|Δ(u). (ii) |λ(u)| ≤ CΔ(u)Σ_{v~u}(|∇_{uv}f|+Δ(u))^{p−2}.
*Proof.* By symmetry let λ(u) ≥ 0; y₀ := 𝓜f(u), a_v := y₀ − f(v), Ψ(s) := Σ_vφ(a_v+s) = Σ_v[φ(a_v+s) − φ(a_v)]. Then Ψ is increasing, Ψ(0) = 0, Ψ(Δ) = λ(u), and 𝓔 decreases by p∫_0^ΔΨ(s)ds ≥ p(Δ/2)Ψ(Δ/2). By (1.1), φ(a+s) − φ(a) is comparable with s(|a+s|+|a|)^{p−2}, and |a+s|+|a| is comparable with |a|+Δ for s ∈ {Δ/2, Δ};
so Ψ(Δ/2) ≥ c′Ψ(Δ). This is (i). (ii) follows from (1.1) for s = Δ, since |a_v+Δ|+|a_v| is comparable with |∇_{uv}f|+Δ. ∎

**Lemma 10.2.** Let 𝓓(u) be the decrease of 𝓔 caused by an update at u. Then Σ_u𝓓(u) ≥ c′𝓙^{p/(p−1)}/Θ, where Θ := (nD)^{1/(p−1)} for p < 2 and Θ := nD^{θ_p} for p ≥ 2.
*Proof.* Let first |λ(u)| ≤ C deg(u)Δ(u)^{p−1} for all u in a set V₂. Then 𝓓(u) ≥ c′|λ(u)|^{p/(p−1)}deg(u)^{−1/(p−1)} on V₂, and by Hölder (Σ_{V₂}|λ|)^{p/(p−1)} ≤ (Σdeg)^{1/(p−1)}Σ_{V₂}|λ|^{p/(p−1)}deg^{−1/(p−1)}, so Σ_{V₂}𝓓 ≥ c′(Σ_{V₂}|λ|)^{p/(p−1)}(nD)^{−1/(p−1)}. For 1 < p ≤ 2 we may take V₂ = V by Lemma 10.1(ii), and we are done
(for p = 2, (nD)^{1/(p−1)} = nD^{θ_2}). Let p > 2, κ(u) := Σ_{v~u}|∇_{uv}f|^{p−2}. By Lemma 10.1(ii) |λ(u)| ≤ C(Δκ(u) + deg(u)Δ^{p−1}), so V = V₁∪V₂ with |λ(u)| ≤ CΔ(u)κ(u) on V₁. There Σ_{V₁}𝓓 ≥ c′Σ_{V₁, λ≠0}λ²/κ ≥ c′(Σ_{V₁}|λ|)²/Σ_Vκ.

*Σ_Vκ = 2Σ_e|∇_ef|^{p−2} ≤ C nD^θ𝓙^{(p−2)/(p−1)}.* This is Step 6 of §5 for the acyclic flow i(u,v) = φ(∇_{uv}f), k = f, with V in place of V_r: i decomposes into paths of total weight 𝓙 (sources where λ > 0, sinks where λ < 0), f strictly decreases along the paths, so (5.11) holds with Q = 𝓙, and the rest of the proof of Step 6 is
unchanged.

One of the sums Σ_{V₁}|λ|, Σ_{V₂}|λ| is ≥ 𝓙. Hence Σ𝓓 ≥ c′min{𝓙^{2−(p−2)/(p−1)}/(nD^θ), 𝓙^{p/(p−1)}/(nD)^{1/(p−1)}}; both powers of 𝓙 are p/(p−1), and (nD)^{1/(p−1)} ≤ nD^θ for p ≥ 2 (for p ≤ 3 the quotient nD^θ/(nD)^{1/(p−1)} is (n/D)^{(p−2)/(p−1)} ≥ 1; for p ≥ 3 (nD)^{1/(p−1)} ≤ n^{2/(p−1)} ≤ n). ∎

**Proof of Theorem 6.** Let osc f₀ ≤ 1 and T := min{t: osc f_t ≤ ½}. We show 𝐄T ≤ Cn²Θ. For t < T: 𝓔(f_t) = Σ_uλ(u)(f_t(u) − min f_t) ≤ 𝓙, so

  𝐄[𝓔(f_t) − 𝓔(f_{t+1}) | f_t] = (1/n)Σ_u𝓓(u) ≥ c′𝓔(f_t)^{p/(p−1)}/(nΘ);

and by Hölder on a path between a maximum and a minimum point 𝓔(f_t) ≥ 2^{−p}n^{−(p−1)} =: e₀. For i ≥ 0 let N_i be the number of t < T with 2^ie₀ ≤ 𝓔(f_t) < 2^{i+1}e₀. These t form an interval, and the total decrease of 𝓔 from its first element on is ≤ 2^{i+1}e₀. Hence 𝐄N_i · c′(2^ie₀)^{p/(p−1)}/(nΘ) ≤ 2^{i+1}e₀, 𝐄N_i ≤ C nΘ(2^ie₀)^{−1/(p−1)}, and

  𝐄T = Σ_i𝐄N_i ≤ C nΘ e₀^{−1/(p−1)} ≤ C n²Θ.

(No logarithm of n: the energy decays faster than exponentially while it is large.) n²Θ ≤ n^{β_p}: for p < 2, n²(nD)^{1/(p−1)} ≤ n^{2+2/(p−1)} = n^{2p/(p−1)}; for p ≥ 2, n²Θ = n³D^{θ_p}. Since 𝓜(αf+s) = α𝓜f+s, the same bound holds for the time in which the oscillation drops from ≤ δ to ≤ δ/2, for every δ > 0. By the strong Markov property
𝐄T_p(ε) ≤ C n^{β_p}⌈log₂(1/ε)⌉ ≤ C n^{β_p}log(1/ε). ∎

## 11. Numerical checks (`code_blind_A/`)

The checks are not used in the proofs. The complete output is in `code_blind_A/results.txt`.

* `test_elliptic.py` (Proposition 3.1). h and the barrier G (G − 𝓜G = η) are computed by Newton steps. p ∈ {2, 2.2, 2.5, 3, 4}: 240 solves on paths, clique + path, path–clique–path with n ≤ 32 and boundary values of size 0, 1, 10², 10⁴ (η = 1), and 3900 solves on random graphs with n ≤ 14, up to 5 boundary vertices and boundary values of
  random signs and sizes between 10^{−2} and 10^5. The largest value of max(G − h)/(n²D^{θ_p}η) was 1.0000 (n = 1, and the path for p ≥ 3; the path gives exactly n²η). On the first group of graphs (n ≥ 4) the largest values for p = 2, 2.2, 2.5 were 0.67, 0.76, 0.87.
  For p ∈ {1.3, 1.6, 1.9} (n ≤ 12, osc h ≤ 1, η^{p−1}n^pD ∈ (10^{−3},1), 399 converged solves) the largest value of max(G − h)/(η^{p−1}n^pD + η) was 0.53.
* `test_network.py` (the inequalities of §5, p ∈ {2.2, 2.6, 3, 4}; 4887 graphs with n ≤ 15, among them graphs with 150 boundary vertices; boundary values of sizes between 10^{−2} and 10^4). 2Σψλ/M was always ≥ 1, as (5.5) says. Largest values: R/(n(n/M)^{p−2}) = 0.46 (5.8); Q^{(p−2)/(p−1)}r/(m_r+1) = 1.99 for both flows and all levels r (5.9), with
  Q replaced by the larger number "inflow into {ψ > r} plus sources in {ψ > r}"; Σψ(u)c(u)/(n²D^θ) = 0.65 (5.12); M/(n²D^θη) = 1.000.
* `test_lemmas.py` (Lemma 4.1). Random sampling followed by a local search for violations, d ≤ 200, entries between 10^{−3} and 10^3, p ∈ {1.2, 1.5, 1.8, 2, 2.5, 3, 4, 6}. The largest value of Y − κ^{−1}log Σq_ze^{κX_z} was 0.173 for κ = 5, 0.046 for κ = 20, 0.013 for κ = 80 (the lemma claims ≤ 1/4 for large κ).
  The same script checks the clique + path graph with random, cyclic and greedy orders: (1 − max over the clique)·n^{(p+1)/(p−1)}/(number of sweeps) stays bounded (≤ 10.6 for p = 2, ≤ 3.7 for p = 2.5, ≤ 2.0 for p = 3; n ≤ 24), as (8.3) requires.
* `test_dynamics.py` (Monte Carlo, few repetitions). Largest mean of τ/(n³D^{θ_p}log(1/ε)) over paths, cliques with paths and random graphs, n ≤ 10, ε ∈ {0.5, 0.05}: 1.44 for n = 1 (this is 1/log 2), and between 0.6 and 1.3 for n ≥ 2, without growth in n, for p ∈ {2, 2.4, 3, 5}. For p ∈ {1.5, 1.8} the ratio of Theorem 2 was ≤ 0.84. Theorem 4: the ratios of τ to the two
  bounds were ≤ 1.44 (upper bound) and ≥ 0.55 (lower bound) on 12 random graphs. Theorem 6: ratios ≤ 0.25 for p ∈ {1.5, 2, 2.5, 3, 5}, n ≤ 8.

*Triviality check.* The statements are neither trivial nor contradictory: Theorem 3 shows that n^{β_p}log(1/ε) cannot be improved for p ≥ 2, Theorem 4(b) that the additive term n log n is needed for p = 2, and for ε ↑ 1 the right side of Theorem 1 tends to 0 while τ_p(ε) ≥ 1 is possible, so a restriction like ε ≤ 1/2 is necessary.

## 12. Literature

* G. Amir, F. Nazarov, Y. Peres, arXiv:2508.19411v1 (no boundary). Theorem 1.2(b): 𝐄τ ≤ C_p n^{β_p}log(n/ε) for the time to consensus, and the exponent β_p is optimal. Question 6.2 asks for the case with boundary values; for p > 2 they conjecture 𝐄τ_p(ε) < C_p n^{β_p}log(1/ε), where n is the number of *inner* vertices.
  Theorem 1 is exactly this conjecture (for ε ≤ 1/2; for ε ↑ 1 the inequality is false for trivial reasons). Theorem 6 removes the log n in their Theorem 1.2(b). (For p = 2 and B = ∅ a bound without log n was known: Elboim, Peres, Peretz, Random Structures Algorithms 65 (2024), as quoted in both preprints.)
* C. Gan, Y. Peres, J. Zuo, arXiv:2512.05424v2 (3 November 2026, unrefereed), Theorems 1.2, 1.3: with n = |V| = |I| + |B| and D = average degree of the whole graph, 𝐄τ_p(ε) ≤ C_p n^{β_p}ε^{−(2−p)/(p−1)} for 1 < p < 2 and 𝐄τ_p(ε) ≤ C_p n^{β_p}log(n/ε) for p ≥ 2; lower bounds of order N^{β_p} at ε = 1/2 for p ≥ 2, and jointly in N and ε for
  1 < p < 2, for every order of updates. They write that they "do not claim an |I|-only bound when the boundary can be arbitrarily larger than the interior" and that it is not settled whether the logarithmic factor in the worst-case bound for p ≥ 2 can be removed. Proposition 1.6: 𝐄τ_2(ε) ≤ 4t_B|I|log(n/ε), and ≥ max{(1−ε)t_B|I|/2, |I|H_{|I|}} for f₀ = 1_I.
* C. Gan, arXiv:2609.03856 (September 2026) treats special families of graphs without boundary, up to logarithmic factors; it does not contain the statements treated here.
* So, relative to these sources, new are: log(1/ε) in place of log(n/ε) for p ≥ 2 (Theorems 1, 1′, 6); all upper bounds in terms of |I| and the interior average degree only (Theorems 1, 1′, 2); the lower bound jointly in n and ε for p ≥ 2 (Theorem 3); the additive form t_Blog(1/ε) + log n for p = 2 (Theorem 4(a)); the bound for arbitrary sweeps without log n (Theorem 5).
  Theorem 4(b) is contained, up to constants, in their Proposition 1.6. A short web search on 21 December 2026 found no other source.
