Curated by Paata Ivanisvili

# Constructor A — asynchronous ℓ^p-relaxation with boundary values: a proof of the conjecture in Question 6.2 of Amir–Nazarov–Peres (problem N218)

Written 21 December 2026, 21:16–21:26 PT.

**STATUS: PROVED [claimed; hostile audit and blind reconstruction pending].** For every p ≥ 2, every finite connected simple graph with n interior vertices, every boundary set, all boundary data and all initial profiles in [0,1], the expected time
to come ε-close (in sup norm) to the p-harmonic extension is at most C_p n^{β_p} log(1/ε), 0 < ε ≤ 1/2, β_p = max{3, 2p/(p−1)}. This is the conjecture stated after Question 6.2 of the source, with n = number of *interior* vertices, without any factor log n and
uniformly in the boundary. For p ≥ 2 the order n^{β_p} log(1/ε) is attained jointly in n and ε. For 1 < p < 2 the corresponding bound is C_p n^{2p/(p−1)} ε^{−(2−p)/(p−1)}. Further: a two-sided bound for every graph when p = 2, the same bounds for updates in an
arbitrary order, and the consensus theorem of the source without log n. Not claimed: graph-dependent two-sided bounds for p ≠ 2; a lower bound for 1 < p < 2 (this is due to Gan–Peres–Zuo); any information on the constants.

---

## 1. Claims

> **Setting.** G = (V,E) finite connected simple graph, V = I ⊔ B, I, B ≠ ∅, n = |I|, E_I = edges with both ends in I, D = max{1, 2|E_I|/n}. 1 < p < ∞. 𝓜f(u) = argmin_y Σ_{v~u}|y−f(v)|^p. Dynamics: f₀: V → [0,1]; at each time t ≥ 1 an
> independent uniform vertex u_t ∈ I is updated: f_t(u_t) = 𝓜f_{t−1}(u_t), the other values do not change. h = p-harmonic extension of f₀|_B (h = f₀ on B, h = 𝓜h on I). τ_p(ε) = min{t: max_V|f_t−h| ≤ ε}. β_p = max{3, 2p/(p−1)},
> θ_p = max{0,(3−p)/(p−1)} for p ≥ 2. C_p depends only on p.
>
> **Theorem 1.** p ≥ 2, 0 < ε ≤ 1/2: 𝐄τ_p(ε) ≤ C_p n^{β_p} log(1/ε).
>
> **Theorem 1′.** Under the same hypotheses 𝐄τ_p(ε) ≤ C_p n³D^{θ_p} log(1/ε).
>
> **Theorem 2.** 1 < p < 2, 0 < ε ≤ 1/2: 𝐄τ_p(ε) ≤ C_p n^{2p/(p−1)} ε^{−(2−p)/(p−1)}. (The proof gives C_p n^{(2p−1)/(p−1)} D^{1/(p−1)} ε^{−(2−p)/(p−1)}, which is smaller.)
>
> **Theorem 3.** p ≥ 2: there are c_p > 0, n_p such that for every n ≥ n_p there is such a graph with |I| = n, |B| = 1 for which f₀ = 1_I satisfies 𝐄τ_p(ε) ≥ c_p n^{β_p} log(1/ε) for every ε ∈ (0,1).
>
> **Theorem 4.** p = 2, t_B = max_{u∈I}E_u[H_B] (simple random walk, H_B = hitting time of B). With absolute constants, for every G and 0 < ε ≤ 1/2: (a) 𝐄τ_2(ε) ≤ C n(t_B log(1/ε) + log n) for all f₀; (b) 𝐄τ_2(ε) ≥ ¼ n(t_B + log n) for f₀ = 1_I.
>
> **Theorem 5.** Updates in an arbitrary order. A sweep is a finite interval of consecutive times in which every interior vertex is updated at least once. After k consecutive disjoint sweeps, and at all later times, max_V|f−h| ≤ ε, provided
> k ≥ C_p n²D^{θ_p} log(1/ε) (p ≥ 2), k ≥ C_p n^{(p+1)/(p−1)} ε^{−(2−p)/(p−1)} (1 < p < 2). In particular cyclic relaxation needs at most C_p n^{β_p}log(1/ε), respectively C_p n^{2p/(p−1)}ε^{−(2−p)/(p−1)}, single updates.
>
> **Theorem 6.** B = ∅, n = |V| ≥ 2, all vertices are updated (uniformly at random), T_p(ε) = min{t: max f_t − min f_t ≤ ε}. For 1 < p < ∞, 0 < ε ≤ 1/2: 𝐄T_p(ε) ≤ C_p n^{β_p} log(1/ε).

**Claim ledger.**

| id | claim | tag | where |
|---|---|---|---|
| T1, T1′ | upper bound p ≥ 2 | [proved here; audit pending] | §§3–9 |
| T2 | upper bound 1 < p < 2, with degree refinement | [proved here; audit pending] | §§3, 5–9 |
| T3 | joint lower bound p ≥ 2 | [proved here; audit pending] | §12 |
| T4 | p = 2, every graph | [proved here; audit pending] | §11 |
| T5 | arbitrary order | [proved here; audit pending] | §10 |
| T6 | consensus without log n | [proved here; audit pending] | §13 |
| X1 | sharpness of T2 in n and ε | [cited: Gan–Peres–Zuo, arXiv:2512.05424v2, Theorem 4.8; unrefereed; not re-proved here] | §15 |

**Order of the constants.** All constants depend only on p. They are chosen in this order: c_φ, C_φ (F4) → C₁ (Lemma 1) → A (Lemmas 2, 3) → C₅ (Lemma 5; it does not depend on A) → κ (Proposition 7; depends on C₅ only) → C_p. C and c denote constants that depend only on p
and may change from line to line. C_p blows up as p ↓ 2, p → 3, p ↑ 2 and p ↓ 1; at p = 2 and p = 3 it is finite, because these cases are treated separately in Lemma 1 and Lemma 2.

---

## 2. Conventions and elementary facts

Edges inside B are deleted; they influence neither the updates nor τ_p nor t_B. (The remaining graph need not be connected any more; only (F0) is used below.) d_u is the number of all neighbours of u ∈ I, d_u^I and d_u^B the numbers
of neighbours in I and in B. Σ_{u∈I}d_u^I = 2|E_I| ≤ nD, and D ≤ n. For an edge e = {u,v} with a fixed orientation ∇f_e = f(u)−f(v). A real number s with s ∉ f(V) is *crossed* by e if it lies strictly between the two values of f at the ends of e.

φ(x) := |x|^{p−2}x (φ(0) = 0). φ is odd, continuous and strictly increasing. Convention |x|⁰ = 1 for all x, also x = 0 (used only for p = 2).

**(F0)** Every u ∈ I is joined to B by a path all of whose vertices except the last one are in I (follow a path in G from u to B until it first meets B).

**(F1)** 𝓜f(u) is the unique zero of y ↦ Σ_{v~u}φ(y−f(v)) (derivative of a strictly convex function). Hence min_{v~u}f(v) ≤ 𝓜f(u) ≤ max_{v~u}f(v).

**(F2)** (monotonicity) If f ≤ g at all neighbours of u then 𝓜f(u) ≤ 𝓜g(u), with strict inequality if in addition f(v) < g(v) for one neighbour v (φ is strictly increasing).

**(F3)** 𝓜(f+c) = 𝓜f+c for constants c, 𝓜(af) = a𝓜f for a ∈ ℝ (φ is odd and homogeneous). By (F2) and (F3), |𝓜f(u)−𝓜g(u)| ≤ max_{v~u}|f(v)−g(v)|; in particular 𝓜 is continuous.

**(F4)** For every p > 1 there are 0 < c_φ ≤ C_φ < ∞ such that for all b, z ∈ ℝ, z ≠ 0,
  c_φ(|b|+|z|)^{p−2} ≤ (φ(b+z)−φ(b))/z ≤ C_φ(|b|+|z|)^{p−2}.
*Proof.* The quotient is (p−1)∫_0^1|b+sz|^{p−2}ds, homogeneous of degree p−2 in (b,z). On the compact set |b|+|z| = 1 the integral is a continuous strictly positive function: where |z| ≥ 1/2 it equals |z|^{−1}·|∫_b^{b+z}|x|^{p−2}dx|, which is continuous because
|x|^{p−2} is locally integrable (p > 1); where |z| < 1/2 < |b| the integrand is continuous and bounded away from 0 and ∞ near each point. So it lies between two positive constants. ∎

**(F5)** (a) If p ≥ 2 and s ≥ 0: φ(x)−φ(x−s) ≥ 2^{2−p}s^{p−1} for all x. (It equals (p−1)∫_{x−s}^x|y|^{p−2}dy, which is smallest when the interval is centred at 0.)
(b) If p ≥ 2: (φ(x)−φ(y))(x−y) ≥ ½(|x|^{p−2}+|y|^{p−2})(x−y)². (The difference of the two sides is ½(|x|^{p−2}−|y|^{p−2})(x²−y²) ≥ 0.)
(c) If 1 < p ≤ 2: |φ(x)−φ(y)| ≤ 2^{2−p}|x−y|^{p−1}. (For x, y of the same sign use that t^{p−1} is subadditive on [0,∞); for opposite signs |x|^{p−1}+|y|^{p−1} ≤ 2^{2−p}(|x|+|y|)^{p−1} by concavity.)

**(F6)** (comparison) Let F, H: V → ℝ with F ≥ H on B, F ≥ 𝓜F on I and H ≤ 𝓜H on I. Then F ≥ H on V.
*Proof.* Let m = min_V(F−H) and suppose m < 0. Let S = {u: F(u)−H(u) = m} ⊂ I. For u ∈ S: F(u) ≥ 𝓜F(u) ≥ 𝓜(H+m)(u) = 𝓜H(u)+m ≥ H(u)+m = F(u). So 𝓜F(u) = 𝓜(H+m)(u), while F ≥ H+m everywhere; by the strict part of (F2) F = H+m at all neighbours of u, i.e. they all lie
in S ⊂ I. Hence no vertex of S has a neighbour outside S, contradicting (F0). ∎

**(F7)** The p-harmonic extension h exists (the convex continuous function Σ_e|∇f_e|^p of the values on I tends to ∞ at infinity by (F0), so it has a minimizer, and at a minimizer h(u) = 𝓜h(u) for u ∈ I) and is unique by (F6). If the boundary data lie in [0,1] then 0 ≤ h ≤ 1 (compare with constants).

**(F8)** (coupling) If f ≤ g on V and both are updated at the same vertices then the order is preserved (F2). Since h and h±δ are unchanged by updates on I and f = h on B: if |f−h| ≤ δ on V at some time then this holds at all later times. (For u ∈ I: 𝓜f(u) ≤ 𝓜(h+δ)(u) = h(u)+δ, and likewise from below.)

---

## 3. A counting lemma (p > 2)

ϑ := (p−2)/(p−1) ∈ [0,1), so 1−ϑ = 1/(p−1).

**Lemma 1.** Let p > 2, F: I → ℝ, Q > 0, and let 𝓔 ⊂ E_I be a set of edges with ∇F_e ≠ 0 such that for almost every s ∈ ℝ
  Σ_{e∈𝓔, e crosses s} |∇F_e|^{p−1} ≤ Q.  (3.1)
Then Σ_{e∈𝓔}|∇F_e|^{p−2} ≤ C₁ n D^{θ_p} Q^ϑ.

*Proof.* Write ℓ_e = |∇F_e|. The set of levels crossed by e is an open interval of length ℓ_e.

*Case p ≠ 3.* For γ ∈ {2^j: j ∈ ℤ} let 𝓔_γ = {e ∈ 𝓔: γ ≤ ℓ_e < 2γ} and let N_γ(s) be the number of e ∈ 𝓔_γ crossing s. By (3.1), N_γ(s) ≤ Qγ^{−(p−1)} for a.e. s; if γ^{p−1} > Q this is < 1, so N_γ = 0 a.e. and 𝓔_γ = ∅. Let V_γ(s) = #{u ∈ I: |F(u)−s| < 2γ}. If
e ∈ 𝓔_γ crosses s, both its ends are counted in V_γ(s). The graph is simple, so k vertices span at most k² edges, and N_γ(s) ≤ V_γ(s)². Therefore N_γ(s) = N_γ(s)^{1/2}N_γ(s)^{1/2} ≤ (Qγ^{−(p−1)})^{1/2}V_γ(s). Since ∫V_γ(s)ds = 4γn,
  γ·#𝓔_γ ≤ Σ_{e∈𝓔_γ}ℓ_e = ∫N_γ(s)ds ≤ 4γn(Qγ^{−(p−1)})^{1/2}, i.e. #𝓔_γ ≤ 4nQ^{1/2}γ^{−(p−1)/2}.  (3.2)
Also #𝓔_γ ≤ |E_I| ≤ nD/2.  (3.3)
We have Σ_{e∈𝓔}ℓ_e^{p−2} ≤ Σ_γ(2γ)^{p−2}#𝓔_γ, the sum over dyadic γ with γ^{p−1} ≤ Q.
 – p > 3: by (3.2) the sum is ≤ CnQ^{1/2}Σ_{γ≤Q^{1/(p−1)}}γ^{(p−3)/2} ≤ CnQ^{1/2+(p−3)/(2(p−1))} = CnQ^ϑ (geometric series with a positive exponent), and θ_p = 0.
 – 2 < p < 3: put γ₀ = (Q/D²)^{1/(p−1)}. For γ ≤ γ₀ use (3.3): Σ_{γ≤γ₀}(2γ)^{p−2}nD/2 ≤ CnDγ₀^{p−2} = CnD^{1−2ϑ}Q^ϑ. For γ > γ₀ use (3.2): CnQ^{1/2}Σ_{γ>γ₀}γ^{−(3−p)/2} ≤ CnQ^{1/2}γ₀^{−(3−p)/2} = CnQ^ϑD^{(3−p)/(p−1)}. Here 1−2ϑ = (3−p)/(p−1) = θ_p.

*Case p = 3.* Now ϑ = 1/2, θ_p = 0, and (3.1) reads Σ_{e crosses s}ℓ_e² ≤ Q. Put q = Q^{1/2} and μ(s,a) = #{u ∈ I: |F(u)−s| ≤ a}. For s ∈ ℝ let a(s) be the least a ∈ {2^j: j ∈ ℤ} with a·μ(s,2a) ≥ q. It exists: the function a ↦ aμ(s,2a) is non-decreasing, it is < q for
a < q/n, and ≥ q for large a.
 (α) For a.e. s the number N(s) of edges of 𝓔 crossing s is ≤ 8Q/a(s)². Let a = a(s). By (3.1) at most Q/(a/2)² of these edges have ℓ_e ≥ a/2. If ℓ_e < a/2, both ends of e are within distance a of s, so there are at most μ(s,a)² such edges; as a/2 does not have the property defining a(s),
 (a/2)μ(s,a) < q, i.e. μ(s,a)² < 4Q/a².
 (β) ∫_ℝ a(s)^{−2}ds ≤ 80n/q. For u ∈ I let g_u = a(F(u)), J_u = [F(u)−2g_u, F(u)+2g_u]; then #{w ∈ I: F(w) ∈ J_u} ≥ q/g_u. Choose u_1 with the smallest g, then u_2 with the smallest g among those u for which J_u is disjoint from J_{u_1}, and so on. This gives u_1,…,u_k such that the J_{u_i} are
 pairwise disjoint and every J_u meets some J_{u_i} with g_{u_i} ≤ g_u. By disjointness Σ_i q/g_{u_i} ≤ n. Let s ∈ ℝ, a = a(s). As μ(s,2a) > 0 there is u ∈ I with |F(u)−s| ≤ 2a. As [F(u)−4a, F(u)+4a] ⊃ [s−2a, s+2a], we get 2a·μ(F(u),4a) ≥ 2a·μ(s,2a) ≥ q, so g_u ≤ 2a. For the index i belonging
 to this u: g_{u_i} ≤ g_u ≤ 2a and |F(u)−F(u_i)| ≤ 2g_u+2g_{u_i} ≤ 8a, so |s−F(u_i)| ≤ 10a. Hence a(s)^{−2} ≤ max_i min{4g_{u_i}^{−2}, 100|s−F(u_i)|^{−2}}, and ∫min{4g^{−2},100x^{−2}}dx = 80/g. So ∫a^{−2} ≤ Σ_i80/g_{u_i} ≤ 80n/q.
 Consequently Σ_{e∈𝓔}ℓ_e = ∫N(s)ds ≤ 8Q·80n/q = 640nQ^{1/2}. ∎

---

## 4. Stability in the sup norm, p ≥ 2

**Lemma 2.** Let p ≥ 2. There is A = A(p) ≥ 1 with the following property. Let h be p-harmonic on I, let F: V → ℝ satisfy F = h on B, and suppose that for some λ > 0
  0 ≤ s_u ≤ λ for all u ∈ I, where s_u := F(u)−𝓜F(u).
Then 0 ≤ F−h ≤ A n²D^{θ_p}λ on V.

*Proof.* F ≥ h by (F6). Put g := F−h ≥ 0; g = 0 on B.

**4.1 The defect q.** For u ∈ I let q_u := Σ_{v~u}φ(F(u)−F(v)). Since Σ_{v~u}φ(F(u)−s_u−F(v)) = 0, with x_v = F(u)−F(v) we have q_u = Σ_{v~u}[φ(x_v)−φ(x_v−s_u)] ≥ 0. By (F5a)
  q_u ≥ 2^{2−p}d_u s_u^{p−1}.  (4.1)
By (F4) with b = x_v−s_u, z = s_u, and |x_v−s_u|+s_u ≤ |x_v|+2s_u,
  q_u ≤ C( s_u w_u + d_u s_u^{p−1} ), w_u := Σ_{v~u}|F(u)−F(v)|^{p−2}.  (4.2)
Write w_u = w_u^I+w_u^B for the contributions of the neighbours in I and in B.

**4.2 A linear equation for g.** For an edge e with ∇g_e ≠ 0 let a_e := (φ(∇F_e)−φ(∇h_e))/∇g_e > 0 (note ∇F_e−∇h_e = ∇g_e). For an edge with ∇g_e = 0 let a_e := 1+|∇F_e|^{p−2}. In all cases
  a_e ≥ ½|∇F_e|^{p−2} and a_e ≥ 2^{2−p}|∇g_e|^{p−2}:  (4.3)
for ∇g_e ≠ 0 these are (F5b) with x = ∇F_e, y = ∇h_e, and (F5a) with x = ∇F_e, s = ∇g_e (orient e so that ∇g_e > 0). For u ∈ I, since h is p-harmonic at u,
  Σ_{v~u}a_{uv}(g(u)−g(v)) = Σ_{v~u}[φ(F(u)−F(v))−φ(h(u)−h(v))] = q_u.  (4.4)
Consider the electrical network on G with conductances a_e > 0 and B grounded. By (F0) the operator f ↦ (Σ_v a_{uv}(f(u)−f(v)))_{u∈I} on functions vanishing on B is positive definite; let 𝒢(x,u) be its inverse (Green function). It is symmetric, non-negative, and 𝒢(x,u) ≤ 𝒢(u,u) (maximum
principle for the function 𝒢(·,u), which is harmonic off u and vanishes on B); R_u := 𝒢(u,u) is the effective resistance between u and B. As q_u ≥ 0,
  g(x) = Σ_{u∈I}𝒢(x,u)q_u ≤ Σ_{u∈I}R_u q_u, x ∈ I.  (4.5)
*Thomson's principle:* R_u ≤ Σ_eθ_e²/a_e for every unit flow θ from u to B.

**4.3 Edges to the boundary.** If u has neighbours in B, the unit flow θ_{uv} = a_{uv}/Σ_{v′∈B}a_{uv′} (v ∈ B) gives R_u ≤ (Σ_{v∈B,v~u}a_{uv})^{−1}. By the first part of (4.3), R_uw_u^B ≤ 2. Moreover 𝓜F(u) ≥ 𝓜h(u) = h(u), so s_u ≤ F(u)−h(u) = g(u), and |∇g_{uv}| = g(u) for v ∈ B; by the second part of
(4.3) a_{uv} ≥ 2^{2−p}s_u^{p−2}, so R_ud_u^Bs_u^{p−2} ≤ 2^{p−2}. With (4.2) and s_u ≤ λ:
  R_uq_u ≤ Cλ + C R_u ( s_uw_u^I + d_u^Is_u^{p−1} ).  (4.6)
This is also true if u has no neighbour in B. By (4.1), s_u^{p−2} = (s_u^{p−1})^ϑ ≤ C(q_u/d_u)^ϑ, and d_u^I ≤ d_u, so
  d_u^Is_u^{p−1} ≤ C s_u d_u^I d_u^{−ϑ} q_u^ϑ ≤ C s_u (d_u^I)^{1−ϑ}q_u^ϑ.  (4.7)
Let I_+ = {u ∈ I: q_u > 0}. From (4.5)–(4.7), with s_u ≤ λ,
  max_V g ≤ Cnλ + CλΣ_{u∈I_+}R_u( w_u^I + (d_u^I)^{1−ϑ}q_u^ϑ ).  (4.8)

**4.4 The descending chain.** If F(x) > F(z) for an edge {x,z}, write it as e = (x→z) and put J_e := (F(x)−F(z))^{p−1}. For u ∈ I let ι_u be the sum of J_{(u→z)} over the lower neighbours z of u, and ι_u^− the sum of J_{(x→u)} over the higher neighbours x. Then q_u = ι_u−ι_u^−, so
  ι_u = ι_u^−+q_u.  (4.9)
Let I* = {u ∈ I: ι_u > 0}. If ι_u = 0 then ι_u^− = q_u = 0; hence I_+ ⊂ I*. If (x→z) is an edge with z ∈ I then ι_z ≥ ι_z^− > 0, so z ∈ I*. Therefore the following Markov chain X on I* ∪ B is well defined: from u ∈ I* it jumps to the lower neighbour z with probability J_{(u→z)}/ι_u; the vertices of B are
absorbing. F strictly decreases along X until absorption, so X is absorbed in B after at most n steps and visits every vertex of I* at most once. For y, u ∈ I* let ρ_y(u) be the probability that the chain started at u visits y (ρ_y(y) = 1).
The expected number of passages of the chain started at u through e = (y→z), θ_e = ρ_y(u)J_e/ι_y, is a unit flow from u to B. By (4.3) a_e ≥ ½|∇F_e|^{p−2} = ½J_e^ϑ. Thomson's principle gives, for u ∈ I*,
  R_u ≤ 2Σ_{y∈I*}ρ_y(u)²ι_y^{−2}Σ_{z}J_{(y→z)}^{2−ϑ} ≤ 2Σ_{y∈I*}ρ_y(u)²ι_y^{−ϑ},  (4.10)
because 2−ϑ ≥ 1 implies Σ_zJ_{(y→z)}^{2−ϑ} ≤ (Σ_zJ_{(y→z)})^{2−ϑ} = ι_y^{2−ϑ}. Insert (4.10) into (4.8):
  max_V g ≤ Cnλ + CλΣ_{y∈I*}ι_y^{−ϑ}(A_y+D_y), A_y := Σ_{u∈I*}ρ_y(u)²w_u^I, D_y := Σ_{u∈I_+}ρ_y(u)²(d_u^I)^{1−ϑ}q_u^ϑ.  (4.11)

**4.5 A measure on descending paths.** Let 𝐏 be the finite measure on descending paths that is the sum of
 (i) q_u times the law of the chain started at u, for every u ∈ I_+;
 (ii) J_{(b→u)} times the law of the path which starts at b, steps to u and then follows the chain started at u, for every edge (b→u) with b ∈ B, u ∈ I, F(b) > F(u) (then u ∈ I*).
*Claim.* For y ∈ I* the 𝐏-mass of the paths that visit y is ι_y; for every edge e = (y→z) with y ∈ I the 𝐏-mass of the paths that use e is J_e.
*Proof.* Induction along decreasing values F(y). A path visits y if it starts at y (mass q_y, type (i)), or arrives through an edge (x→y); these possibilities are disjoint. If x ∈ I the mass arriving through (x→y) is J_{(x→y)} by the induction hypothesis, if x ∈ B it is J_{(x→y)} by (ii). The total is q_y+ι_y^− = ι_y by
(4.9). By the Markov property the mass that leaves through (y→z) is ι_y·J_{(y→z)}/ι_y. ∎
Counting only the paths of type (i) that visit y we get
  Σ_{u∈I_+}q_uρ_y(u) ≤ ι_y.  (4.12)

**4.6 The sum D_y.** If p = 2 then ϑ = 0 and D_y ≤ Σ_ud_u^I ≤ nD = nD^{θ_2}. If p > 2, then ρ_y² ≤ ρ_y^ϑ, and Hölder's inequality with exponents 1/ϑ and 1/(1−ϑ) and (4.12) give D_y ≤ (Σρ_y(u)q_u)^ϑ(Σ_ud_u^I)^{1−ϑ} ≤ ι_y^ϑ(nD)^{1/(p−1)} ≤ ι_y^ϑ nD^{θ_p}. The last step: for 2 < p ≤ 3,
(nD)^{1/(p−1)} = nD^{θ_p}(D/n)^ϑ and D ≤ n; for p > 3, (nD)^{1/(p−1)} ≤ n^{2/(p−1)} ≤ n.

**4.7 The sum A_y.** If p = 2 then w_u^I = d_u^I and A_y ≤ nD. Let p > 2. Edges with ∇F_e = 0 do not contribute to w^I. For e = (x→z) ∈ E_I both ends are in I*; put ρ_e := max{ρ_y(x), ρ_y(z)}. Every edge of E_I occurs in A_y for its two ends, so
  A_y ≤ 2Σ_{e∈E_I,∇F_e≠0}ρ_e²|∇F_e|^{p−2}.  (4.13)
*Claim.* For every s ∉ F(V): Σ_{e∈E_I, e crosses s}J_eρ_e² ≤ 5ι_y.  (4.14)
*Proof.* A descending path crosses the level s through at most one edge. Let X be distributed according to 𝐏. For a path of type (i) let 𝓕_k = σ(type, X_0,…,X_k), k ≥ 0; for a path of type (ii) the same with k ≥ 1 (the first step belongs to the type). Let M_k := 𝐏(X visits y | 𝓕_k), a bounded martingale with final value
1{X visits y} (for a finite measure, conditional expectations and Doob's inequality are those of the normalized measure). By the Markov property, if X_k ∈ I*, then M_k = 1 if y ∈ {X_0,…,X_k}, and M_k = ρ_y(X_k) otherwise; in both cases M_k ≥ ρ_y(X_k).
 – Upper ends. By 4.5 the mass of the paths using e = (x→z) is J_e. So Σ_eJ_eρ_y(x)² = 𝐄[ρ_y(x)²; X crosses s through some e = (x→z) ∈ E_I] ≤ 𝐄 sup_kM_k² ≤ 4𝐄[1{X visits y}²] = 4ι_y, by Doob's L² maximal inequality and 4.5.
 – Lower ends. By the Markov property at the passage through e = (x→z), the mass of the paths that use e and visit y at z or later is J_eρ_y(z). For different e crossing s these sets of paths are disjoint, and all these paths visit y. So Σ_eJ_eρ_y(z)² ≤ Σ_eJ_eρ_y(z) ≤ ι_y.
Since ρ_e² ≤ ρ_y(x)²+ρ_y(z)², (4.14) follows. ∎
For j = 0,1,2,… let 𝓔_j = {e ∈ E_I: ∇F_e ≠ 0, 2^{−j−1} < ρ_e ≤ 2^{−j}}. By (4.14), Σ_{e∈𝓔_j crosses s}|∇F_e|^{p−1} ≤ 4^{j+1}·5ι_y for all s ∉ F(V). Lemma 1 (applied to F|_I, 𝓔_j and Q = 20·4^jι_y) gives Σ_{e∈𝓔_j}|∇F_e|^{p−2} ≤ CnD^{θ_p}4^{jϑ}ι_y^ϑ. Edges with ρ_e = 0 do not matter. So by (4.13)
  A_y ≤ 2Σ_{j≥0}4^{−j}·CnD^{θ_p}4^{jϑ}ι_y^ϑ ≤ CnD^{θ_p}ι_y^ϑ, because ϑ < 1.

**4.8 End of the proof.** By 4.6 and 4.7 every y ∈ I* contributes at most CnD^{θ_p} to the sum in (4.11); there are at most n such y. So max g ≤ Cnλ+Cn·nD^{θ_p}λ ≤ An²D^{θ_p}λ. ∎

---

## 5. Stability in the sup norm, 1 < p < 2

**Lemma 3.** Let 1 < p < 2. There is A = A(p) ≥ 1 with the following property. Let h be p-harmonic on I with 0 ≤ h ≤ 1 on V, let F = h on B, F ≤ h+1 on V, and 0 ≤ s_u := F(u)−𝓜F(u) ≤ λ for all u ∈ I. Then 0 ≤ F−h ≤ A n^pD λ^{p−1} ≤ A n^{p+1}λ^{p−1} on V.

*Proof.* F ≥ h by (F6). Let g = F−h ∈ [0,1], g = 0 on B, δ := max g, and assume δ > 0. Define q_u and, for edges with ∇g_e ≠ 0, a_e as in 4.1, 4.2 (for the other edges a_e := 1). As there, Σ_{v~u}a_{uv}(g(u)−g(v)) = q_u on I (edges with ∇g_e = 0 contribute 0 to both sides). By (F5c) every neighbour v of u contributes to
q_u = Σ_v[φ(x_v)−φ(x_v−s_u)] a number in [0, 2λ^{p−1}]. By (F4) with b = ∇h_e, z = ∇g_e, and |∇h_e|, |∇g_e| ≤ 1,
  a_e ≥ c_φ(|∇h_e|+|∇g_e|)^{p−2} ≥ c_φ2^{p−2} ≥ c₀ := c_φ/2 if ∇g_e ≠ 0.  (5.1)

**5.1 Upper bound for the energy.** Let g̃ := (g−δ/2)_+. It vanishes on B, and 0 ≤ g̃ ≤ δ/2. Summation by parts gives
  S := Σ_ea_e∇g_e∇g̃_e = Σ_{u∈I}q_ug̃(u).  (5.2)
All terms of S are ≥ 0, since t ↦ (t−δ/2)_+ is non-decreasing. Let S^B be the part of S from edges between I and B, S^I the rest. For e = {u,v}, v ∈ B, the term is a_eg(u)g̃(u) ≥ c₀(δ/2)g̃(u) (both sides vanish if g(u) ≤ δ/2). So S^B ≥ (c₀δ/2)Σ_ud_u^Bg̃(u).
If 2λ^{p−1} > c₀δ/4 then δ < (8/c₀)λ^{p−1} and the lemma holds with A ≥ 8/c₀. Otherwise the neighbours in B contribute to the right side of (5.2) at most 2λ^{p−1}Σ_ud_u^Bg̃(u) ≤ (c₀δ/4)Σ_ud_u^Bg̃(u) ≤ S^B/2, and the neighbours in I at most 2λ^{p−1}(δ/2)Σ_ud_u^I ≤ λ^{p−1}δnD. Hence S^I+S^B/2 ≤ nDδλ^{p−1} and
  S ≤ 2nDδλ^{p−1}.  (5.3)

**5.2 A path along which h does not increase.** Let v₀ ∈ I with g(v₀) = δ. *Claim:* there are distinct v₀, v₁,…,v_k with v_{i−1} ~ v_i, v_i ∈ I for i < k, v_k ∈ B, h(v₀) ≥ h(v₁) ≥ … ≥ h(v_k); so k ≤ n.
*Proof.* Let S₀ be the set of vertices of I that can be reached from v₀ by a path in I along which h does not increase, m = min_{S₀}h, S_m = {u ∈ S₀: h(u) = m}. If some u ∈ S_m has a neighbour v with h(v) < m, then v ∉ I (otherwise v ∈ S₀, contradicting the choice of m); so v ∈ B and we append v. Otherwise h(v) ≥ m = h(u) = 𝓜h(u) for all
neighbours v of all u ∈ S_m; since Σ_{v~u}φ(m−h(v)) = 0 and all terms are ≤ 0, h(v) = m for all these v. If one of them is in B, append it. If not, they all belong to S₀, hence to S_m; so S_m has no neighbour outside S_m ⊂ I, contradicting (F0). Removing loops makes the vertices distinct and keeps the monotonicity. ∎

**5.3 Lower bound for the energy.** For i = 1,…,k let t_i = |g̃(v_{i−1})−g̃(v_i)|, b_i = h(v_{i−1})−h(v_i) ≥ 0. Then Σt_i ≥ g̃(v₀)−g̃(v_k) = δ/2 and Σb_i ≤ 1. Let t_i > 0 and e = {v_{i−1},v_i}. Then |∇g_e| ≥ t_i, and by (5.1), since t ↦ t(b+t)^{p−2} is non-decreasing on (0,∞) for b ≥ 0 (its derivative is (b+t)^{p−3}(b+(p−1)t)),
  a_e∇g_e∇g̃_e ≥ c_φ(b_i+|∇g_e|)^{p−2}|∇g_e|·t_i ≥ c_φ(b_i+t_i)^{p−2}t_i².
Let K = {i: t_i > 0, b_i ≥ t_i}, K′ = {i: t_i > 0, b_i < t_i}. One of Σ_Kt_i, Σ_{K′}t_i is ≥ δ/4. Recall 2^{p−2} ≥ 1/2.
 – If Σ_Kt_i ≥ δ/4: on K (b_i+t_i)^{p−2} ≥ (2b_i)^{p−2} ≥ ½b_i^{p−2}. By the Cauchy–Schwarz inequality (δ/4)² ≤ Σ_Kb_i^{p−2}t_i²·Σ_Kb_i^{2−p}, and by Hölder's inequality Σ_Kb_i^{2−p} ≤ k^{p−1}(Σb_i)^{2−p} ≤ n^{p−1}. So S ≥ (c_φ/32)n^{−(p−1)}δ².
 – If Σ_{K′}t_i ≥ δ/4: on K′ (b_i+t_i)^{p−2} ≥ ½t_i^{p−2}, and S ≥ (c_φ/2)Σ_{K′}t_i^p ≥ (c_φ/2)n^{−(p−1)}(δ/4)^p ≥ (c_φ/32)n^{−(p−1)}δ², because δ ≤ 1 and p ≤ 2.
With (5.3): (c_φ/32)n^{−(p−1)}δ² ≤ 2nDδλ^{p−1}, i.e. δ ≤ (64/c_φ)n^pDλ^{p−1}. Finally D ≤ n. ∎

---

## 6. The barrier

From now on h is p-harmonic on I with 0 ≤ h ≤ 1, and A = A(p) is the constant of Lemma 2 (p ≥ 2) or Lemma 3 (p < 2). For 0 < δ ≤ 1 define λ = λ(δ) and R = R(δ) by
  p ≥ 2: λ := δ/(4An²D^{θ_p}), R := δ/λ = 4An²D^{θ_p};
  p < 2: λ := (δ/(4An^pD))^{1/(p−1)}, R := δ/λ = (4An^pD)^{1/(p−1)}δ^{−(2−p)/(p−1)}.
In all cases R ≥ 4n².  (6.1)
(For p < 2: 1/(p−1) > 1, A, D ≥ 1, δ ≤ 1 and p/(p−1) > 2.)

**Lemma 4.** For 0 < δ ≤ 1 there is F: V → ℝ with F = h on B, F = 𝓜F+λ on I and h ≤ F ≤ h+δ/4 on V.

*Proof.* Let F₀ = h+δ on I, F₀ = h on B, and F_{k+1} = min{𝓜F_k+λ, h+δ} on I, F_{k+1} = h on B. Then F₁ ≤ F₀, and by (F2) F_{k+1} ≤ F_k for all k. By induction F_k ≥ h, because 𝓜F_k+λ ≥ 𝓜h+λ ≥ h on I. So F_k decreases to a function F with h ≤ F ≤ h+δ, F = h on B, and by continuity of 𝓜, F = min{𝓜F+λ, h+δ} on I.
Let u ∈ I, s_u = F(u)−𝓜F(u). Clearly s_u ≤ λ. If F(u) = 𝓜F(u)+λ then s_u = λ. If F(u) = h(u)+δ then 𝓜F(u) ≤ 𝓜(h+δ)(u) = h(u)+δ = F(u). So 0 ≤ s_u ≤ λ. For p < 2 also F ≤ h+δ ≤ h+1. Lemma 2, respectively Lemma 3, and the choice of λ give F−h ≤ δ/4 < δ. Hence on I the minimum is
never attained by h+δ, and F = 𝓜F+λ. ∎

---

## 7. One update above the barrier

**Lemma 5.** Let p > 1. There is C₅ = C₅(p) with the following property. Let u ∈ I, F: V → ℝ, δ > 0, c: V → [0,δ], m := 𝓜F(u), y := 𝓜(F+c)(u)−m. Let r ≥ 16, λ̂ := δ/r, and for v ~ u let b_v := m−F(v), k_v := (|b_v|+λ̂)^{p−2}. Then 0 ≤ y ≤ δ, and if y ≥ δ/8,
  y^r Σ_{v~u}k_v ≤ C₅ Σ_{v~u}k_vc(v)^r.

*Proof.* 0 ≤ y ≤ δ by (F2), (F3). Let y ≥ δ/8, k = Σ_{v~u}k_v, S = {v ~ u: c(v) < y−λ̂}.

*Case 1: Σ_{v∈S}k_v ≤ k/2.* Then Σk_vc(v)^r ≥ (k/2)(y−λ̂)^r. Here λ̂/y ≤ 8/r ≤ 1/2, and 1−x ≥ e^{−2x} for 0 ≤ x ≤ 1/2, so (y−λ̂)^r ≥ y^re^{−2r·8/r} = e^{−16}y^r. The inequality holds with constant 2e^{16}.

*Case 2: Σ_{v∈S}k_v > k/2.* By the definition of m and y, Σ_{v~u}φ(b_v+y−c(v)) = 0 = Σ_{v~u}φ(b_v), so
  Σ_{v~u}[φ(b_v+(y−c(v)))−φ(b_v)] = 0.
The term of v has the sign of y−c(v), and by (F4) its modulus lies between c_φψ(|b_v|,|y−c(v)|) and C_φψ(|b_v|,|y−c(v)|), where ψ(b,t) := t(b+t)^{p−2} for t > 0, ψ(b,0) := 0. For fixed b ≥ 0, ψ is non-decreasing in t (see 5.3; this holds for all p > 1). For v ∈ S we have y−c(v) > λ̂, hence ψ(|b_v|,y−c(v)) ≥ ψ(|b_v|,λ̂) = λ̂k_v.
Comparing the positive and the negative terms,
  C_φΣ_{v: c(v)>y}ψ(|b_v|,c(v)−y) ≥ c_φΣ_{v∈S}λ̂k_v ≥ c_φλ̂k/2.  (7.1)
Let c(v) > y and ζ := (c(v)−y)/λ̂ > 0. Then ψ(|b_v|,ζλ̂) ≤ (1+ζ)^pλ̂k_v: if p ≥ 2, |b_v|+ζλ̂ ≤ (1+ζ)(|b_v|+λ̂) gives ψ ≤ ζλ̂(1+ζ)^{p−2}k_v; if p < 2 and ζ ≥ 1, |b_v|+ζλ̂ ≥ |b_v|+λ̂ gives ψ ≤ ζλ̂k_v; if p < 2 and ζ < 1, monotonicity gives ψ ≤ ψ(|b_v|,λ̂) = λ̂k_v. Let
C_K := sup_{ζ≥0}(1+ζ)^pe^{−ζ/2} < ∞. On the other hand ζ/r = (c(v)−y)/δ ∈ [0,1] and y ≤ δ, so c(v)^r = y^r(1+(c(v)−y)/y)^r ≥ y^r(1+ζ/r)^r ≥ y^re^{ζ/2}, because 1+x ≥ e^{x/2} on [0,1]. Hence ψ(|b_v|,c(v)−y) ≤ C_Kλ̂k_vc(v)^ry^{−r}. Insert this into (7.1): y^rk ≤ (2C_φC_K/c_φ)Σ_vk_vc(v)^r.
So C₅ := max{2e^{16}, 2C_φC_K/c_φ} works. ∎
(C₅ depends on p only: not on r, δ, F, c or the degree of u. If all neighbours are in B and c = 0 on B, then y = 0 and there is nothing to prove.)

---

## 8. A weight with controlled range

**Lemma 6.** Let K(u,v) = K(v,u) > 0 be given for all edges {u,v}, and M_u := Σ_{v~u}K(u,v), u ∈ I (all neighbours, also those in B). There is ν: I → [1, n^{n−1}] with
  Σ_{u∈I,u~v}ν_uK(u,v)/M_u ≤ 2ν_v for all v ∈ I.

*Proof.* Number I = {1,…,n} so that M₁ ≤ … ≤ M_n. Let ν₁ = 1, ν_{i+1} = ν_i·min{M_{i+1}/M_i, n}. Then ν is non-decreasing, 1 ≤ ν ≤ n^{n−1}, and ν_i/M_i is non-increasing in i. Fix v = j and a neighbour i ∈ I of j.
 – If i > j, or if i < j and ν_{l+1}/ν_l = M_{l+1}/M_l for all i ≤ l < j, then ν_i/M_i ≤ ν_j/M_j. All these i together contribute at most (ν_j/M_j)Σ_iK(i,j) ≤ ν_j, by the symmetry of K.
 – Otherwise i < j and ν_{l+1} = nν_l for some i ≤ l < j. Then ν_j ≥ nν_i, and ν_iK(i,j)/M_i ≤ ν_i ≤ ν_j/n. There are at most n−1 such i; together they contribute at most ν_j. ∎

---

## 9. One scale, and the proof of Theorems 1, 1′ and 2

**Proposition 7.** There is κ = κ(p) ≥ 4 such that for every 0 < δ ≤ 1 the dynamics f_t started from f₀ = h+δ on I, f₀ = h on B satisfies, with r := κR(δ),
  P( max_V(f_t−h) > δ/2 ) ≤ 1/4 for all t ≥ 3nr.

*Proof.* Let λ, R, F be as in Section 6. r ≥ 16n² ≥ 16 by (6.1), and λ̂ := δ/r = λ/κ. Let c_t := (f_t−F)_+ on V. It vanishes on B. By (F8) f_t ≤ h+δ, and F ≥ h, so 0 ≤ c_t ≤ δ. Let K(u,v) := (|F(u)−F(v)|+λ)^{p−2}, M_u and ν as in Lemma 6, S_t := Σ_{u∈I}ν_uc_t(u)^r, 𝒩 := Σ_{u∈I}ν_u ≤ n^n.

**9.1 Effect of one update.** Suppose u is updated at time t+1. Let y_u := 𝓜(F+c_t)(u)−𝓜F(u) ∈ [0,δ]. As f_t ≤ F+c_t, f_{t+1}(u) = 𝓜f_t(u) ≤ 𝓜F(u)+y_u = F(u)−λ+y_u. So c_{t+1}(u) ≤ (y_u−λ)_+, and, since y_u ≤ δ,
  c_{t+1}(u)^r ≤ y_u^r(1−λ/y_u)_+^r ≤ y_u^re^{−rλ/y_u} ≤ e^{−rλ/δ}y_u^r = e^{−κ}y_u^r (and c_{t+1}(u) = 0 if y_u = 0).  (9.1)
If y_u < δ/8, then c_{t+1}(u)^r ≤ (δ/8)^r. Let y_u ≥ δ/8 and apply Lemma 5; here m = 𝓜F(u) = F(u)−λ, b_v = F(u)−F(v)−λ. Put Δ_v := |F(u)−F(v)|+λ. Then
  Δ_v/(3κ) ≤ |b_v|+λ̂ ≤ 2Δ_v.  (9.2)
The upper bound is clear (λ̂ ≤ λ). If |F(u)−F(v)| ≥ 2λ, then |b_v| ≥ ½|F(u)−F(v)| ≥ Δ_v/3. If |F(u)−F(v)| < 2λ, then Δ_v < 3λ and |b_v|+λ̂ ≥ λ/κ > Δ_v/(3κ). From (9.2), in both cases p ≥ 2 and p < 2, replacing the weights k_v = (|b_v|+λ̂)^{p−2} by K(u,v) = Δ_v^{p−2} in the weighted mean Σk_vc^r/Σk_v changes it by a factor at
most (6κ)^{|p−2|}. So Lemma 5 gives
  y_u^r ≤ C₅(6κ)^{|p−2|}M_u^{−1}Σ_{v~u}K(u,v)c_t(v)^r.  (9.3)

**9.2 The recursion.** The vertex updated at time t+1 is uniform in I and independent of f_t. By 9.1, by c_t = 0 on B and by Lemma 6,
  E[S_{t+1} | f_t] ≤ S_t − S_t/n + n^{−1}Σ_{u∈I}ν_u[ (δ/8)^r + e^{−κ}C₅(6κ)^{|p−2|}M_u^{−1}Σ_{v∈I,v~u}K(u,v)c_t(v)^r ] ≤ (1−1/n)S_t + n^{−1}(δ/8)^r𝒩 + n^{−1}·2e^{−κ}C₅(6κ)^{|p−2|}S_t.
Choose κ = κ(p) ≥ 4 so large that 2e^{−κ}C₅(6κ)^{|p−2|} ≤ 1/4; this is possible because C₅ does not depend on κ. Then
  E[S_{t+1} | f_t] ≤ (1−3/(4n))S_t + n^{−1}(δ/8)^r𝒩.  (9.4)
Since S₀ ≤ δ^r𝒩, iteration gives E S_t ≤ (1−3/(4n))^tδ^r𝒩 + (4/3)(δ/8)^r𝒩. For t ≥ 3nr, (1−3/(4n))^t ≤ e^{−9r/4} ≤ 8^{−r} (9/4 > log 8 = 2.079…). So E S_t ≤ 3(δ/8)^r𝒩.

**9.3 Conclusion.** If max_Vc_t > δ/4 then S_t > (δ/4)^r, because ν ≥ 1. By Markov's inequality P(max c_t > δ/4) ≤ 3·2^{−r}𝒩 ≤ 3·2^{−16n²}n^n ≤ 3·2^{−15n²} ≤ 1/4. If max c_t ≤ δ/4 then f_t ≤ F+δ/4 ≤ h+δ/2. ∎

**Proof of Theorems 1, 1′, 2.** Let T(δ) := ⌈3nκR(δ)⌉, 0 < δ ≤ 1. *Claim:* if max_V|f_{t₀}−h| ≤ δ, then, conditionally on the past up to time t₀, P(max_V|f_{t₀+T(δ)}−h| ≤ δ/2) ≥ 1/2.
Indeed f_{t₀} ≤ f^+ := h+δ1_I (both equal h on B). Let both profiles evolve with the same update vertices; the order is preserved (F8), and by Proposition 7 P(max(f_{t₀+T(δ)}−h) > δ/2) ≤ 1/4. The profile 1−f_t evolves by the same dynamics by (F3), its limit is 1−h, which again has values in [0,1]; so P(min(f_{t₀+T(δ)}−h) < −δ/2) ≤ 1/4.
The quantity max|f_t−h| is non-increasing in t (F8). So after a failed block of length T(δ) the hypothesis of the claim still holds and the claim can be applied again. The number of blocks until max|f−h| ≤ δ/2 is stochastically dominated by a geometric variable with mean 2. As f₀, h ∈ [0,1], we can start with δ = 1 and use
δ = 2^{−j}, 0 ≤ j < N := ⌈log₂(1/ε)⌉:
  𝐄τ_p(ε) ≤ Σ_{j=0}^{N−1}2T(2^{−j}).
*p ≥ 2.* T(δ) ≤ 12κAn³D^{θ_p}+1 does not depend on δ, and N ≤ 2log₂(1/ε) as ε ≤ 1/2. This is Theorem 1′. As D ≤ n and 3+θ_p = β_p, Theorem 1 follows. (For 2 ≤ p ≤ 3: 3+(3−p)/(p−1) = 2p/(p−1).)
*p < 2.* With ϱ := (2−p)/(p−1) > 0, T(δ) ≤ 3κn(4An^pD)^{1/(p−1)}δ^{−ϱ}+1 ≤ Cn^{(2p−1)/(p−1)}D^{1/(p−1)}δ^{−ϱ}, since 1+p/(p−1) = (2p−1)/(p−1). The sum over j is geometric: Σ_{j<N}2^{jϱ} ≤ C2^{Nϱ} ≤ C(2/ε)^ϱ. So 𝐄τ_p(ε) ≤ Cn^{(2p−1)/(p−1)}D^{1/(p−1)}ε^{−ϱ} ≤ Cn^{2p/(p−1)}ε^{−ϱ}, as D ≤ n. ∎

---

## 10. Arbitrary order of the updates: proof of Theorem 5

**Proposition 8.** Let 0 < δ ≤ 1 and let max_V|f−h| ≤ δ at some time. After the next k := ⌈R(δ)⌉ consecutive disjoint sweeps max_V|f−h| ≤ δ/4.

*Proof.* Let λ, F be as in Section 6, so kλ ≥ δ and (k−1)λ < δ. For j = 0,…,k let H_j := min{h+δ, F+δ−jλ} on I and H_j := h on B. We show by induction that f ≤ H_j on V after the j-th sweep (for j = 0: at the beginning), and at all later times. For j = 0, H₀ = h+δ on I because F ≥ h.
Let 0 ≤ j ≤ k−1 and suppose f ≤ H_j on V at some time. Update any u ∈ I. Since f ≤ h+δ on V, the new value is ≤ 𝓜(h+δ)(u) = h(u)+δ. Since δ−jλ > 0, f = h = F ≤ F+δ−jλ on B, so f ≤ F+δ−jλ on V, and the new value is ≤ 𝓜F(u)+δ−jλ = F(u)+δ−(j+1)λ, because F = 𝓜F+λ on I. So the new value is ≤ H_{j+1}(u) ≤ H_j(u). Hence f ≤ H_j
is preserved by all updates, and every vertex that has been updated at least once satisfies f(u) ≤ H_{j+1}(u) from then on. After a complete sweep f ≤ H_{j+1} on V.
After k sweeps f ≤ F+δ−kλ ≤ F ≤ h+δ/4 on I. Applying this to 1−f and 1−h we get the lower bound. ∎

**Proof of Theorem 5.** Start with δ = 1 and use Proposition 8 for δ = 4^{−i} as long as 4^{−i} > ε. For p ≥ 2 the number of sweeps is at most (1+log₄(1/ε))(4An²D^{θ_p}+1) ≤ C_pn²D^{θ_p}log(1/ε). For p < 2 it is at most Σ_{i:4^{−i}>ε}(R(4^{−i})+1) ≤ C(n^pD)^{1/(p−1)}ε^{−ϱ} ≤ Cn^{(p+1)/(p−1)}ε^{−ϱ} (geometric series).
Additional sweeps do no harm by (F8). A cycle of cyclic relaxation is a sweep of n updates, and n·n²D^{θ_p} ≤ n^{β_p}, n·n^{(p+1)/(p−1)} = n^{2p/(p−1)}. ∎

---

## 11. p = 2, every graph: proof of Theorem 4

For p = 2, 𝓜f(u) = Pf(u) := Σ_vP(u,v)f(v), P(u,v) = 1/d_u for v ~ u. Let ψ(u) := E_u[H_B] for u ∈ V (ψ = 0 on B), so ψ = 1+Pψ on I and 1 ≤ ψ ≤ t_B on I.

**(a)** Let g_t := |f_t−h|; g_t ≤ 1, g_t = 0 on B, and an update at u gives g_{t+1}(u) ≤ Pg_t(u), because h is harmonic. Let χ := 1+ψ/t_B; so 1 ≤ χ ≤ 2, χ = 1 on B, and Pχ = 1+(ψ−1)/t_B = χ−1/t_B on I. Let r ≥ 1. By Jensen's inequality for the probability weights P(u,v)χ(v)/Pχ(u),
  (Pg(u))^r = (Pχ(u))^r( Σ_v[P(u,v)χ(v)/Pχ(u)]·g(v)/χ(v) )^r ≤ (Pχ(u))^{r−1}Σ_vP(u,v)χ(v)(g(v)/χ(v))^r.
Divide by χ(u)^r and use χ(v)/χ(u) ≤ 2 and Pχ(u)/χ(u) = 1−1/(t_Bχ(u)) ≤ 1−1/(2t_B):
  (g_{t+1}(u)/χ(u))^r ≤ 2e^{−(r−1)/(2t_B)}Σ_vP(u,v)(g_t(v)/χ(v))^r.
Take r := 1+4t_B; the factor in front is 2e^{−2} < 0.28. Let ν_u := min{d_u,n} and S_t := Σ_{u∈I}ν_u(g_t(u)/χ(u))^r. For v ∈ I: Σ_{u∈I,u~v}ν_uP(u,v) ≤ #{u ∈ I: u ~ v} ≤ min{d_v,n} = ν_v. Since the updated vertex is uniform and independent of f_t and g_t = 0 on B,
  E[S_{t+1} | f_t] ≤ (1−1/n)S_t+(0.28/n)S_t = (1−0.72/n)S_t.
S₀ ≤ n·n. If max g_t > ε then S_t > (ε/2)^r (ν ≥ 1, χ ≤ 2). Hence P(τ_2(ε) > t) ≤ n²(2/ε)^re^{−0.72t/n}. With t₀ := (n/0.72)(2log n+r log(2/ε)) we get 𝐄τ_2(ε) = Σ_{t≥0}P(τ_2(ε) > t) ≤ t₀+1+Σ_{i≥0}e^{−0.72i/n} ≤ t₀+Cn. As t_B ≥ 1, r ≤ 5t_B and log(2/ε) ≤ 2log(1/ε), this is ≤ Cn(t_Blog(1/ε)+log n). ∎(a)

**(b)** f₀ = 1_I, h = 0. *First bound.* Let P_I be the restriction of P to I×I and 𝒢 = Σ_{k≥0}P_I^k (convergent by (F0)); Σ_u𝒢(x,u) = ψ(x). Choose x with ψ(x) = t_B and let W_t = Σ_{u∈I}𝒢(x,u)f_t(u) ∈ [0,t_B]. An update at u changes f(u) by P_If(u)−f(u), so
E[W_{t+1}−W_t | f_t] = −n^{−1}Σ_u𝒢(x,u)((Id−P_I)f_t)(u) = −n^{−1}f_t(x) ≥ −1/n. Hence E W_{τ∧t} ≥ W₀−E[τ∧t]/n for τ = τ_2(ε). Let t → ∞ (τ < ∞ a.s. by (a), W is bounded): E W_τ ≥ t_B−𝐄τ/n. At time τ all values on I are ≤ ε, so W_τ ≤ εt_B. So 𝐄τ_2(ε) ≥ (1−ε)nt_B.
*Second bound.* A vertex of I that has not been updated yet has the value 1 > ε. So τ_2(ε) is at least the time at which all n vertices have been chosen, and 𝐄τ_2(ε) ≥ nH_n ≥ n log n, H_n = 1+1/2+…+1/n.
For ε ≤ 1/2 the two bounds give 𝐄τ_2(ε) ≥ ½(½nt_B+n log n) ≥ ¼n(t_B+log n). ∎

---

## 12. The joint lower bound: proof of Theorem 3

In both examples |B| = 1, the boundary value is 0, h = 0 and f₀ = 1 on I.

**(12.0)** *At all times f_t is p-superharmonic, f_t ≥ 𝓜f_t on I, and f_{t+1} ≤ f_t; moreover f_t > 0 on I.* Induction: 𝓜f₀ ≤ 1 = f₀ on I. If f_t ≥ 𝓜f_t on I and u is updated, then f_{t+1} ≤ f_t; for v ∈ I, v ≠ u: 𝓜f_{t+1}(v) ≤ 𝓜f_t(v) ≤ f_t(v) = f_{t+1}(v), and 𝓜f_{t+1}(u) = 𝓜f_t(u) = f_{t+1}(u) (there are no loops). Positivity: in both
graphs every u ∈ I has a neighbour in I, where f_t > 0, and all values are ≥ 0; so Σ_vφ(0−f_t(v)) < 0 and 𝓜f_t(u) > 0.

**(a) 2 ≤ p ≤ 3 (β_p = 2p/(p−1)).** Let n be large, m = ⌊n/2⌋. The graph: a clique K on m vertices, one of them called v₀, and a path v₀,v₁,…,v_L = b with L = n−m+1; B = {b}. Then |I| = m+(L−1) = n. Fix t and write f = f_t, s_u = f(u)−𝓜f(u) ≥ 0, q_u = Σ_{v~u}φ(f(u)−f(v)) ≥ 0. Summing q over K∪{v₁,…,v_j}, 0 ≤ j ≤ L−1, all inner
edges cancel (φ is odd), and we get φ(f(v_j)−f(v_{j+1})). So this is non-decreasing in j and at least q_K := Σ_{u∈K}q_u = φ(f(v₀)−f(v₁)) ≥ 0. Therefore f(v₀) = Σ_{j=0}^{L−1}(f(v_j)−f(v_{j+1})) ≥ L q_K^{1/(p−1)}.  (12.1)
By (4.1) (valid for every f with f ≥ 𝓜f at u), q_u ≥ 2^{2−p}(m−1)s_u^{p−1} for u ∈ K. As p−1 ≥ 1, Hölder's inequality and (12.1) give
  Σ_{u∈K}s_u ≤ m^{1−1/(p−1)}(Σ_{u∈K}s_u^{p−1})^{1/(p−1)} ≤ m^{1−1/(p−1)}(2^{p−2}q_K/(m−1))^{1/(p−1)} ≤ C m^{1−2/(p−1)}f(v₀)/L,  (12.2)
  s_u ≤ C m^{−1/(p−1)}f(v₀)/L for each u ∈ K.  (12.3)
Let M = max_Kf = f(u*). By (12.1) f(v₁) ≤ f(v₀) ≤ M, so all neighbours of u* have values ≤ M; there are d ∈ {m−1,m} of them. Put s = s_{u*} ≤ Cn^{−1−1/(p−1)}M; so s ≤ M/4 for n ≥ n_p. Let k be the number of neighbours v of u* with f(v) < M/2. From 0 = Σ_{v~u*}φ(M−s−f(v)) ≥ kφ(M/4)−dφ(s) we get k ≤ d(4s/M)^{p−1} ≤ d/4 for n ≥ n_p.
So at least 3d/4 neighbours of u* have f ≥ M/2; at most one of them is not in K (namely v₁, if u* = v₀); adding u* itself, #{v ∈ K: f(v) ≥ M/2} ≥ 3(m−1)/4 ≥ m/2 for m ≥ 3. Hence
  X_t := Σ_{u∈K}f_t(u) ≥ mM/4.  (12.4)
An update at u ∈ K lowers X by s_u, other updates do not change X. By (12.3), (12.4) s_u/X_t ≤ 1/2 for n ≥ n_p, and −log(1−x) ≤ 2x on [0,1/2]. So by (12.2), (12.4), and m, L ≥ n/3,
  E[log X_t−log X_{t+1} | f_t] ≤ n^{−1}Σ_{u∈K}2s_u/X_t ≤ n^{−1}·2C m^{1−2/(p−1)}(M/L)·4/(mM) ≤ C n^{−2−2/(p−1)} = C n^{−2p/(p−1)}.  (12.5)
Let τ = τ_p(ε). Summing (12.5) up to τ∧t: E[log X₀−log X_{τ∧t}] ≤ Cn^{−2p/(p−1)}E[τ∧t]. The left side increases with t; let t → ∞. Since X₀ = m and X_τ ≤ mε, log(1/ε) ≤ Cn^{−2p/(p−1)}𝐄τ. ∎(a)

**(b) p ≥ 3 (β_p = 3).** The path b = v₀,v₁,…,v_n, B = {b}. Vertices have degree ≤ 2, so 𝓜f(v_j) = ½(f(v_{j−1})+f(v_{j+1})) for 1 ≤ j < n (by symmetry and uniqueness of the minimizer) and 𝓜f(v_n) = f(v_{n−1}), for every p. By (12.0) j ↦ f_t(v_j) is concave on {0,…,n} and f_t(v_n) ≥ f_t(v_{n−1}); so it is non-decreasing, and
f_t(v_j) ≥ (j/n)M, M := f_t(v_n) = max f_t. Let θ = π/(2n), ω_j = 2 for j < n, ω_n = 1, and X_t := Σ_{j=1}^nω_j sin(jθ)f_t(v_j). The operator P = 𝓜 with zero boundary value at v₀ is symmetric with respect to the weights ω (= degrees), and P sin(·θ) = cos θ·sin(·θ): for j < n by the addition theorem, for j = n because
sin((n−1)θ) = cos θ = cos θ sin(nθ). Hence E[X_{t+1} | f_t] = X_t−(1−cos θ)X_t/n. Since sin x ≥ 2x/π on [0,π/2], X_t ≥ Σ_{j<n}2(j/n)(j/n)M ≥ nM/8 for n ≥ 2. One update changes X_t by at most 2M, i.e. by a fraction x ≤ 16/n ≤ 1/2 if n ≥ 32, and −log(1−x) ≤ x+x² ≤ 2x. So
  E[log X_t−log X_{t+1} | f_t] ≤ 2(1−cos θ)/n ≤ θ²/n = π²/(4n³).
As in (a), log(1/ε) ≤ (π²/(4n³))𝐄τ_p(ε), because X_τ ≤ εX₀. ∎ (This example and this bound are valid for every p > 1.)

---

## 13. Consensus without boundary: proof of Theorem 6

Now B = ∅, |V| = n ≥ 2, D := max{1,2|E|/n} ≤ n. (F1)–(F5) and Lemma 1 (with V in place of I and E in place of E_I) are available: they do not use the boundary. ℰ(f) := Σ_{e∈E}|∇f_e|^p, q_u := Σ_{v~u}φ(f(u)−f(v)), w_u := Σ_{v~u}|f(u)−f(v)|^{p−2} (p > 2), m := max{1, 2/(p−1)}.

**Lemma 9 (drop of the energy).** Updating f at u lowers ℰ by at least c|q_u|(|q_u|/d_u)^{1/(p−1)} if 1 < p ≤ 2, and by at least c|q_u|min{|q_u|/w_u, (|q_u|/d_u)^{1/(p−1)}} if p > 2 and q_u ≠ 0 (then w_u > 0).
*Proof.* Replacing f by −f we may assume q := q_u > 0. Let x_v = f(u)−f(v), H(s) = Σ_{v~u}|x_v−s|^p, 𝒬(s) = Σ_{v~u}φ(x_v−s) = −H′(s)/p. 𝒬 is continuous and strictly decreasing, 𝒬(0) = q, 𝒬(s*) = 0 for s* = f(u)−𝓜f(u) > 0. The drop is H(0)−H(s*) = p∫_0^{s*}𝒬 ≥ p(q/2)σ, where σ ∈ (0,s*) is defined by 𝒬(σ) = q/2. Now
q/2 = Σ_v[φ(x_v)−φ(x_v−σ)]. For p ≤ 2 this is ≤ 2d_uσ^{p−1} by (F5c). For p > 2 it is ≤ C(σw_u+d_uσ^{p−1}) as in (4.2). Solve for σ. ∎

**Proposition 10.** If osc f ≤ 1 then the sum over u ∈ V of the drops in Lemma 9 is at least c n^{−m}ℰ(f)^{p/(p−1)}.
*Proof.* Σ_uq_u = 0 because φ is odd; put Q := Σ_u(q_u)_+, so Σ_u|q_u| = 2Q; assume Q > 0. For s ∉ f(V), summing q_u over {u: f(u) > s} the edges inside this set cancel, and
  Σ_{e crosses s}|∇f_e|^{p−1} = Σ_{u: f(u)>s}q_u ≤ Q.  (13.1)
Integrating in s: ℰ(f) = Σ_e|∇f_e|^{p−1}|∇f_e| ≤ Q·osc f ≤ Q.  (13.2)
 – p ≤ 2: by Hölder's inequality 2Q = Σ|q_u| ≤ (Σ|q_u|^{p/(p−1)}d_u^{−1/(p−1)})^{(p−1)/p}(Σd_u)^{1/p}, and Σd_u ≤ n²; so the sum of the drops is ≥ c(2Q)^{p/(p−1)}n^{−2/(p−1)}, and m = 2/(p−1).
 – p > 2: Lemma 1 with 𝓔 = {e: ∇f_e ≠ 0} and (13.1) gives Σ_uw_u = 2Σ_e|∇f_e|^{p−2} ≤ CnD^{θ_p}Q^ϑ ≤ Cn^mQ^ϑ (1+θ_p = m). Let V₁ be the set of u with q_u ≠ 0 at which the minimum in Lemma 9 is the first term, V₂ the set of the other u with q_u ≠ 0. One of them satisfies Σ_{V_i}|q_u| ≥ Q. If i = 1, the Cauchy–Schwarz inequality gives
 Σ_{V₁}q_u²/w_u ≥ Q²/Σw_u ≥ cn^{−m}Q^{2−ϑ}, and 2−ϑ = p/(p−1). If i = 2, Hölder's inequality as above gives Σ_{V₂}|q_u|^{p/(p−1)}d_u^{−1/(p−1)} ≥ Q^{p/(p−1)}n^{−2/(p−1)} ≥ n^{−m}Q^{p/(p−1)}.
In all cases the sum of the drops is ≥ cn^{−m}Q^{p/(p−1)} ≥ cn^{−m}ℰ(f)^{p/(p−1)} by (13.2). ∎

**Proof of Theorem 6.** Let osc f₀ ≤ 1. By (F1) osc f_t is non-increasing. Put a := 1/(p−1), y_t := Eℰ(f_t). The updated vertex is uniform in V and independent of f_t, so Proposition 10 and Jensen's inequality (x^{1+a} is convex) give y_{t+1} ≤ y_t−c′y_t^{1+a}, c′ = cn^{−1−m}. If y_{t+1} > 0 then 0 ≤ c′y_t^a < 1 and
y_{t+1}^{−a} ≥ y_t^{−a}(1−c′y_t^a)^{−a} ≥ y_t^{−a}(1+ac′y_t^a) = y_t^{−a}+ac′. So y_t^{−a} ≥ ac′t, i.e. y_t ≤ (Cn^{1+m}/t)^{p−1} for t ≥ 1, whatever y₀ is. Two vertices where f_t attains its maximum and minimum are joined by a path with at most n−1 edges; by Hölder's inequality (osc f_t)^p ≤ n^{p−1}ℰ(f_t). Therefore
  P(osc f_t > 1/2) ≤ 2^pn^{p−1}y_t ≤ 2^p(Cn^{2+m}/t)^{p−1} ≤ 1/2 for t ≥ T := ⌈C′n^{2+m}⌉, and 2+m = β_p.
By (F3) the same is true, with osc f_t > ω/2, for profiles with osc f₀ ≤ ω. As in Section 9, the expected time to halve the oscillation is at most 2T, and 𝐄T_p(ε) ≤ 2T⌈log₂(1/ε)⌉ ≤ C_pn^{β_p}log(1/ε). ∎

---

## 14. Edge cases and sanity checks

- *n = 1.* D = 1, E_I = ∅. The single interior vertex reaches its limit at its first update, 𝐄τ ≤ 1 ≤ C log(1/ε) for ε ≤ 1/2. In Lemma 2, A_y = D_y = 0; in Lemma 6, ν = 1.
- *Interior components.* I may be disconnected; Lemmas 2 and 3 are used on all of I at once. (F0) is all that is used.
- *Zero gradients.* Vertices with ι_u = 0 have q_u = 0 and do not occur in (4.8). For p > 2 edges with ∇F_e = 0 carry no flow and do not occur in w^I; for p = 2 they are counted in d_u^I (convention |0|⁰ = 1) and A_y ≤ Σd_u^I takes them into account.
- *Large boundary.* |B| and the numbers d_u^B occur only in 4.3 and 5.1, where they cancel.
- *Lemma 2, sharpness.* Path with one end in B and h = 0: D ≤ 2 and F−h is of order n²λ. Clique of size n/2 with a path of length n/2 to B, h = 0, 2 < p < 3: F−h is of order n^{1+2/(p−1)}λ = n^{2+θ_p}λ. So the powers of n in Lemma 2 cannot be lowered.
- *Theorem 2, sharpness in ε for fixed n.* The example with |I| = |B| = 2 quoted in the source has τ_p(ε) ≥ c_pε^{−(2−p)/(p−1)}.
- *Star with centre in B, p = 2.* t_B = 1; Theorem 4(a) gives Cn(log(1/ε)+log n); the exact value is nH_n. So the summand log n is needed, and the ε-dependence in 4(a) is not sharp for this graph.
- *ε close to 1.* For the path in 12(b) and every ε < 1, 𝐄τ_p(ε) ≥ nH_n (every vertex must be updated once), while n^{β_p}log(1/ε) → 0 as ε ↑ 1. So Theorem 1 cannot hold for all ε ∈ (0,1); one can replace log(1/ε) by log(2/ε) and allow all ε ∈ (0,1).
- *Numerics (evidence only, done before this file was written).* The inequalities (4.5), (4.10), (4.12), (4.14), the bounds for A_y and D_y and the conclusion of Lemma 2 were tested on 2,117 random instances with multi-scale data (p = 2.3, 2.7, 3, 3.5, 5; n ≤ 25) without a violation. A second reader of an earlier version tested Lemmas 5 and 6 and Lemma 9
 and found ratios in Lemma 5 up to 24 (p = 6), bounded in r.

---

## 15. Match with the question

Verbatim (source: G. Amir, F. Nazarov, Y. Peres, arXiv:2508.19411v1, Section 6): "**Question 6.2.** Given 1 < p < ∞, what can be said about the asymptotics of τ*_p(ε)? For p > 2, we expect that there are absolute constants C_p, β*_p such that for every connected graph G = (V∪B,E) with |V| = n inner vertices, every initial profile f₀: V∪B → [0,1] and
every ε > 0, 𝔼[τ*_p(ε)] < C_p n^{β*_p} log(1/ε); we conjecture that this holds with β*_p = β_p. For 1 < p < 2, a simple examples with |V| = |B| = 2 shows that the dependence on ε is not logarithmic: […] τ*_p(ε) ≥ c_p ε^{(p−2)/(p−1)}, where c_p > 0 depends only on p."

| words of the source | status |
|---|---|
| "for every connected graph G with \|V\| = n inner vertices, every initial profile" , "C_p n^{β*_p} log(1/ε)", "β*_p = β_p", p > 2 | **answered: yes** (Theorem 1), for 0 < ε ≤ 1/2, the range used in all theorems of the source. For ε near 1 the inequality as printed is false for a trivial reason (Section 14); with log(2/ε) it holds for all ε ∈ (0,1). The constants depend on p, as the notation C_p says |
| is β_p, and the factor log(1/ε), best possible? | yes, jointly in n and ε, for every p ≥ 2 (Theorem 3) |
| "what can be said about the asymptotics", 1 < p < 2 | worst case over all graphs with n inner vertices: upper bound n^{2p/(p−1)}ε^{−(2−p)/(p−1)} (Theorem 2). A lower bound of the same order is Theorem 4.8 of Gan–Peres–Zuo (arXiv:2512.05424v2; graphs with at most N vertices altogether, hence at most N inner vertices). So the worst-case order is known for every p ∈ (1,∞) |
| "what can be said about the asymptotics", for a given graph | p = 2: exact order n(t_B+log n) for fixed ε (Theorem 4). **Open for p ≠ 2**; this is Question 6.2 of Gan–Peres–Zuo. For p = 2 the joint dependence on ε for a given graph is not determined |

So the conjecture is proved, and the worst-case form of the question is answered for all p. What stays open is the finer, graph-dependent asymptotics for p ≠ 2, and the behaviour of the constants as p → 1, 2, 3.
Theorem 6 improves Theorem 1.2(b) of the source (𝔼τ_p(ε) ≤ C_pn^{β_p}log(n/ε)) by removing log n; this was not asked.

---

## 16. Literature and novelty

*Read:* the source (v1); Gan–Peres–Zuo, arXiv:2512.05424v2 (Theorems 1.2, 1.3, 4.2, 4.8, Propositions 1.6, 5.1, Remark 5.6, Section 6); C. Gan, arXiv:2609.03856 (abstract, introduction, main theorems); the project's earlier paper on this problem.
*Searched (6 and 21 December 2026):* arXiv listings and API (math.PR, math.OC, cs.DS, cs.MA, cs.SI), web, Crossref, Zenodo, for: randomized coordinate descent / nonlinear Gauss–Seidel and the p-Laplacian, ℓ^p-regression, opinion dynamics with stubborn agents, Nash-type inequalities without logarithm. Nothing on log-free bounds for p ≠ 2.

| claim | verdict |
|---|---|
| Theorem 1, 1′ | NEW AS FAR AS WE CAN TELL. Known: C_pN^{β_p}log(N/ε), N = \|V\|+\|B\| (Gan–Peres–Zuo, Theorem 1.2); C_pn^{β_p}log(2n/ε) with n interior (the project's earlier paper); without log n only for p = 2 and for interior degrees ≤ 2 (ibid.) |
| Theorem 2 | known with N = \|V\|+\|B\| in place of n (Gan–Peres–Zuo, Theorems 1.2, 1.3); new: interior count, uniformly in B |
| Theorem 3 | for fixed ε known (Gan–Peres–Zuo, Theorem 4.2; Amir–Nazarov–Peres); jointly for p ≥ 3 and log(1/ε) ≤ cn² in the project's earlier paper; new: all ε ∈ (0,1), and 2 ≤ p < 3 |
| Theorem 4 | (b) is Gan–Peres–Zuo, Proposition 5.1(b); (a) improves their 4t_Bn log(N/ε), and it is never worse, up to an absolute constant, than the project's earlier bound 2n Tr(𝒢)⌈log₂(1/ε)⌉ (𝒢 as in 11(b)): Tr 𝒢 ≥ t_B because 𝒢(x,u) ≤ 𝒢(u,u), and Tr 𝒢 ≥ n because 𝒢(u,u) ≥ 1; (a) is new as far as we can tell |
| Theorem 5 | new as far as we can tell |
| Theorem 6 | p = 2: Elboim–Peres–Peretz (Random Structures Algorithms 65 (2024), 857–895, Theorem 2.1(b)); p ≠ 2: new as far as we can tell |

*Credit for the methods.* Energy method, extremal graphs and the exponents: Amir–Nazarov–Peres; reduction to superharmonic profiles and restarts: Elboim–Peres–Peretz, Gan–Peres–Zuo. The new ingredients are the sup-norm stability estimate (Lemma 2) with the descending chain and Doob's inequality, the barrier F, and the L^r-estimate with r ≈ δ/λ.

---

## 17. The steps an auditor should attack hardest

1. Section 4.7: the claim (4.14), in particular the use of Doob's inequality for the upper ends x (the event "X visits y after x" is *not* the event "X uses e and visits y").
2. Section 4.3: that the edges to B cost only O(λ) per vertex, for arbitrary |B|.
3. Lemma 1 for p = 3 (no logarithm), and the exponent of D for 2 < p < 3.
4. Section 5.1: absorption of the boundary edges for p < 2.
5. Proposition 7: κ is chosen after C₅; the replacement of k_v by the symmetric weight K(u,v); the size n^n of the total weight against 2^{−r}, r ≥ 16n².
6. Section 12(a): (12.4) and the exponent in (12.5).

---

## 18. Proposed sheet text (LaTeX)

```latex
\textbf{Answer: the conjecture is true.} Let $n=|V|$ be the number of inner vertices, $\beta_p=\max\{3,\frac{2p}{p-1}\}$. For every $p\ge2$ there is $C_p$ such that for every finite connected graph, every boundary set, every $f_0$ with values in $[0,1]$ and every $\epsilon\in(0,\frac12]$
\[ \E[\tau_p^*(\epsilon)]\le C_p\,n^{\beta_p}\log\tfrac1\epsilon . \]
More precisely, $n^{\beta_p}$ can be replaced by $n^3D^{\theta_p}$, $\theta_p=\max\{\frac{3-p}{p-1},0\}$, where $D$ is the maximum of $1$ and the average degree inside $V$. For every $p\ge2$ and $n\ge n_p$ there are a graph with $n$ inner vertices and one boundary vertex and an $f_0$ with
$\E[\tau^*_p(\epsilon)]\ge c_pn^{\beta_p}\log\frac1\epsilon$ for all $\epsilon\in(0,1)$. For $1<p<2$,
\[ \E[\tau_p^*(\epsilon)]\le C_p\,n^{\frac{2p}{p-1}}\epsilon^{-\frac{2-p}{p-1}} ; \]
by the lower bound of Gan, Peres and Zuo this is sharp in $n$ and $\epsilon$. For $p=2$ and every graph, $\E[\tau^*_2(\epsilon)]\le Cn(t_B\log\frac1\epsilon+\log n)$, where $t_B$ is the maximal expected hitting time of $B$ by simple random walk, and for fixed $\epsilon$ the supremum over $f_0$ is of the
order $n(t_B+\log n)$. The upper bounds also hold for updates in an arbitrary order (for example cyclic relaxation). For the dynamics without boundary the factor $\log n$ in Theorem~1.2 of the source can be removed.

\emph{Proof in brief.} (1) If $F=h$ on $B$ and $0\le F-\mathcal MF\le\lambda$ inside, then $F-h\le C_pn^2D^{\theta_p}\lambda$ ($p\ge2$). For the proof $F-h$ is written with the Green function of the network with conductances $(\phi(\nabla F)-\phi(\nabla h))/\nabla(F-h)$; the effective resistances are bounded by the flow of a
Markov chain that descends along $F$, and the sums that occur are controlled by a counting argument for edges crossing a level and by Doob's maximal inequality. For $p<2$ a truncation argument gives $C_pn^{p+1}\lambda^{p-1}$. (2) Hence there is $F$ with $F=\mathcal MF+\lambda$ inside and $h\le F\le h+\delta/4$, with
$\delta/\lambda\approx n^2D^{\theta_p}$. (3) For $c_t=(f_t-F)_+$ a weighted sum $\sum_u\nu_uc_t(u)^r$ with $r\approx\delta/\lambda$ decreases by a factor $1-\frac{c}{n}$ per step in expectation, so after $Cnr$ steps $f_t\le h+\delta/2$ with probability $\ge\frac34$. Restarting on dyadic scales gives the theorem.

\emph{Still open:} graph-dependent two-sided bounds for $p\ne2$; the dependence of the constants on $p$.
```

---

## Errata after the audit (21 December 2026, 23:55 PT)

Required by `audit_hostile_A.md`; no proof is affected. The text above is unchanged.

1. *Theorem 5 (Section 1).* The range 0 < ε ≤ 1/2 has to be added. For p ≥ 2 the statement is false for ε close to 1: on the path of Section 12(b) with f₀ = 1_I the sweep v_n, …, v_1 leaves the value 1 at v_n.
2. *Section 15, table, first row.* "The range used in all theorems of the source" is wrong. Correct: 0 < ε ≤ 1/2 is the range of the theorems of the source for 1 < p < ∞ (Theorems 1.2(b), 1.9(b)); Theorem 1.3(a) (p = ∞) is stated for 0 < ε < 1 with log(2/ε), and Theorem 1.7 gives no range.
3. *Section 18.* "Finite connected graph" means "finite connected *simple* graph", as in the source. For multigraphs the bounds are false.
4. *Section 18.* "The upper bounds also hold for updates in an arbitrary order" is to be replaced by the statement of Theorem 5: the bound counts sweeps, that is, consecutive blocks of updates that contain every inner vertex.
5. *Sections 1, 15, 18, sharpness for 1 < p < 2.* This is now Theorem 7 of `constructor_A2.md`. A lower bound of the same form, with the number of all vertices, was proved earlier by Gan, Peres and Zuo (arXiv:2512.05424v2, Theorem 4.8, unrefereed).
6. *Section 18, consensus.* For p = 2 the bound without log n was known (Elboim–Peres–Peretz, Theorem 2.1(b)).
7. *Section 1, "C_p blows up as …".* This is a statement about the constants that the proof produces; they also grow as p → ∞. Nothing is known about the best constants.
