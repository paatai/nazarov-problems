Curated by Paata Ivanisvili

# Blind reconstruction N162: Lebesgue constants of τ-Leja sequences on uniformly perfect, uniformly disconnected sets (Claims 1, 2)

Started: 30 December 2026, 02:19 PT. Finished: 30 December 2026, 02:43 PT. Level 1. Input: `blind_inputs/n162_B3cantor_blind_statements.md` (md5 064f84c8e26e8d4532f6fcceb46ffce2), `briefs/CHECK_BRIEF.md`, `briefs/OWN_VM_RULES.md`, the sheet `problems/N162-*/problem.tex`. No other file on this target was opened.

| claim | verdict | level | where |
|---|---|---|---|
| Claim 1 | PROVED | 1 (no hints) | Sections 5–7 (with the process of Claim 2) |
| Claim 2 | PROVED | 1 (no hints) | Sections 1–4 |

## 0. Conventions

By scaling diam K = 1. C, c > 0 are constants that depend only on the constants in the two hypotheses on K (they may change); in Sections 4–6 they also depend on the number s ∈ (0,½) that is fixed in Section 4. X ≍ Y means cX ≤ Y ≤ CX. Discs and distances are Euclidean unless d is written. Ω = ℂ∖K; K is regular, because it is uniformly perfect. g is the Green function of Ω with pole ∞ (g = 0 on K), G(q,q′) the Green function of Ω∪{∞}, ω_q the harmonic measure at q ∈ Ω∪{∞}; ω_∞ = μ. B_t is planar Brownian motion. For V ∈ K and q ∈ Ω
  ∫log|Y−V|dω_q(Y) = log|q−V|−g(q). (0.1)

## 1. A tree of pieces

Let c₀ ≤ ¼ be the constant of uniform disconnectedness, r_j = 2^{−j}, δ_j = c₀r_j, j ≥ j₀, where j₀ < 0 is fixed with δ_{j₀} > 1. Two points of K are δ_j-connected if a chain of points of K with steps < δ_j joins them. The classes of level j have diameter ≤ r_j (for r_j ≤ 1 a chain cannot leave the clopen set of the hypothesis for z and r = r_j), distinct classes have distance ≥ δ_j, and for j = j₀ there is only one class, K. For a class Q let N_Q = {q: dist(q,Q) < δ_j/2}; this open set is connected, and N_Q∩N_{Q′} = ∅ for Q ≠ Q′. Let U_Q be the union of N_Q and of the bounded components of ℂ∖N_Q. It is a bounded simply connected domain, diam U_Q ≤ 2r_j, ∂U_Q is connected, and dist(∂U_Q,K) = δ_j/2, because the points of ∂U_Q ⊂ ∂N_Q have the distance δ_j/2 from Q and at least δ_j/2 from the other classes. Two sets U_Q, U_{Q′} of the same level are disjoint or nested. (If N_{Q′} lies in a bounded component of ℂ∖N_Q, then U_{Q′} ⊂ U_Q. Otherwise, if also N_Q lies in the unbounded component E of ℂ∖N_{Q′}, then N̄_Q together with a bounded component of ℂ∖N_Q is connected and does not meet N_{Q′}, so it lies in E.) The *pieces of level j* are the sets P = K∩U_Q for the maximal U_Q; we write U_P = U_Q. They form a finite partition 𝒫_j of K into clopen sets. If Q ⊂ Q^♯ are classes of the levels j+1, j, then U_Q ⊂ U_{Q^♯}; so the partitions are nested, and we speak of children, parents, descendants. A piece is considered together with its level. P^{(j)}(z) is the piece of level j that contains z.

**(1.1)** U_P∩K = P, diam U_P ≤ 2r_j, dist(∂U_P,K) = δ_j/2, ∂U_P is connected; dist(∂U_{P′},∂U_P) ≥ δ_j/4 for a child P′ of P (compare the distances from K).
**(1.2)** Points in different pieces of level j have distance ≥ δ_j. So a disc of radius Rr_j meets at most C_R pieces of level j, and a piece has at most C children.
**(1.3)** diam P ≥ cr_j; and if P ≠ K, then dist(P,K∖P) ≤ Cr_j. (Uniform perfectness at z ∈ P: with r = δ_j/4 we get a point w with c r_j ≤ |w−z| < δ_j, which is in the class of z; with r = min(1,C′r_j) a point outside P, or K∖P ≠ ∅ has distance ≤ 1 ≤ C′r_j from z.) So the same set is a piece of at most C levels.
**(1.4)** For z ≠ w let j(z,w) be the largest j with P^{(j)}(z) = P^{(j)}(w). Then cr_j ≤ |z−w| ≤ 2r_j, j = j(z,w).
**(1.5)** Let A_P = Ū_P∖⋃U_{P′}, the union over the children P′ of P. *A_P is compact and connected, it contains ∂U_P and all ∂U_{P′}, and dist(q,K) ≥ δ_j/4 for q ∈ A_P.* The last claim: a point at distance < δ_{j+1}/2 from K lies in some N_{Q′}, Q′ of level j+1. Connectedness: let A_P = A∪B with disjoint closed sets, ∂U_P ⊂ A. Each connected set ∂U_{P′} lies in A or in B; add U_{P′} to this set. We get a partition of the connected set Ū_P into two disjoint closed sets. So B = ∅.
**(1.6)** *Harnack.* If u > 0 is harmonic in {q: dist(q,A_P) < δ_j/8}, then u(q) ≤ Cu(q′) for q, q′ ∈ A_P (cover A_P by C discs of radius δ_j/32). Neighbouring sets A_P, A_{P′} have ∂U_{P′} in common; so Harnack chains can be continued through a bounded number of levels.

*Area.* K is porous by (1.1): in every disc of radius r ≤ 1 about a point of K there is a point of some ∂U_P with distance ≥ cr from K. Hence |{q: dist(q,K) < r}| ≤ Cr^{β₁} with some β₁ > 0 (standard), and by (1.2)
  r_j²·#𝒫_j ≤ C2^{−β₁j}. (1.7)

## 2. Potential theory on the tree

**(2.1)** *Let P be a piece of level j. Then ω_q(P′) ≥ c for q ∈ A_P and every child P′ of P, and ω_q(K∖P) ≥ c for q ∈ ∂U_P, if P ≠ K.* Since K is uniformly perfect, cap(K∩B̄(z,r)) ≥ cr for z ∈ K, r ≤ 1; so for |q−z| ≤ r a Brownian motion from q meets K∩B̄(z,r) before it leaves B(z,C₁r), with probability ≥ c. Let z ∈ P′. Take r = cδ_{j+1} so small that K∩B(z,C₁r) ⊂ P′, and a point q′ ∈ ∂U_{P″} with |q′−z| ≤ r, z ∈ P″ ⊂ P′, P″ a bounded number of levels below P′. Then ω_{q′}(P′) ≥ c; continue to A_P by (1.6). For the second claim take the smallest ancestor P^♯ ≠ P of P (by (1.3) it is a bounded number of levels above P); it contains a piece P″ disjoint from P, of a level between those of P^♯ and P; apply the first claim to P″ and (1.6).

**(2.2)** *Let P be a piece, q ∈ A_P. Then g(q) ≍ μ(P). If P′ is a child of P, then μ(P′) ≥ cμ(P). If P₁ ⊂ P is k levels below P, then μ(P₁) ≤ Cθ^kμ(P), θ < 1.* For P = K, the first claim holds by compactness. Let P ≠ K, let P⁺ be its parent, τ the hitting time of ∂U_{P⁺} for B, B₀ = ∞, and h the probability that τ < T_K. Every path from ∞ to P meets ∂U_{P⁺}. So μ(P) = E[ω_{B_τ}(P);τ < T_K] ≍ h by (2.1), (1.6), and μ(P⁺) ≤ h. For q ∈ ∂U_P, g(q) = G(∞,q) = E[G(B_τ,q);τ < T_K] ≍ h, since G(q₁,q) ≍ 1 for q₁ ∈ ∂U_{P⁺}: |q₁−q| and the distances of q₁, q from K are comparable to r_j, by (1.1), and one uses the capacity density for the upper bound and (1.6) for the lower bound. This and (1.6) give the first two claims. The last one: by (2.1), (1.3) there is k₀ ≤ C such that among the descendants of P that are k₀ levels below P there are two disjoint ones; so each of them has measure ≤ (1−c)μ(P). (If P₁ = P as sets, k ≤ C.)

*The metric d.* For z ≠ w let d(z,w) = μ(P^{(j(z,w))}(z)), and d(z,z) = 0. This is an ultrametric on K (the pieces form a tree), its closed balls B_d(z,r) = {d(z,·) ≤ r} are pieces, and by (2.2)
**(2.3)** cr ≤ μ(B_d(z,r)) ≤ r for 0 < r ≤ 1; diam B_d(z,r) ≍ |z−w| if d(z,w) = r; diam B_d(z,r) ≤ C(r/r′)^C diam B_d(z,r′) for r′ ≤ r ≤ 1.
**(2.4)** d(z,w) ≍ ϱ(z,w) for the function ϱ of the statement: B(z,|z−w|)∩K contains P^{(j+C)}(z) and is contained in P^{(j−C)}(z), j = j(z,w), by (1.4) and (1.2). Moreover c|z−w|^C ≤ d(z,w) ≤ C|z−w|^c.

**(2.5) Ratios.** *Let P have level j, let u, v > 0 be harmonic in U_P∖P, continuous and 0 on P. Then u/v extends continuously to P, and on U_{P_k}, k ≥ 1, for a descendant P_k k levels below P, its values lie in an interval [m_k,M_k] with M₁ ≤ Cm₁ and M_k−m_k ≤ κ^{k−1}M₁, κ = κ(K) < 1.*
*Proof.* Let q ∈ ∂U_{P₁}. By (1.1) and Harnack u ≤ Cu(q), v ≥ cv(q) on ∂U_{P₁}; by the maximum principle in U_{P₁}∖P₁, u ≤ C(u(q)/v(q))v, and in the same way u ≥ c(u(q)/v(q))v. So M₁ ≤ Cm₁. This applied to u−m_kv ≥ 0 and M_kv−u ≥ 0 in U_{P_k} (instead of u) gives M_{k+1}−m_k ≤ C(m_{k+1}−m_k) and M_k−m_{k+1} ≤ C(M_k−M_{k+1}); add: M_{k+1}−m_{k+1} ≤ ((C−1)/(C+1))(M_k−m_k). ∎

**(2.6) Flux.** Let A ⊂ K be clopen, W ⊃ A open, W∩K = A, u harmonic in W∖A. Let flux_A(u) = (2π)^{−1}∮_γ∂_nu ds, γ a smooth cycle in W∖A around A, n the normal pointing away from A. If u ≥ 0 and u → 0 at A, then u, extended by 0, is subharmonic in W, and flux_A(u) = ν_u(A), where 2πν_u is its Riesz measure; ν_u is carried by A. We have ν_g = μ, and ν_{G(q,·)} = ω_q. *If u is as in (2.5) with v = g, then dν_u = (u/g)dμ on P*: on a small piece P_k the ratio u/g is within ε of a constant λ, so εg±(u−λg) ≥ 0, hence |ν_u(P_k)−λμ(P_k)| ≤ εμ(P_k).

**(2.7) The kernel J₁.** By (2.5), (2.6), dω_q = p_qdμ with p_q(w) = lim_{q′→w}G(q,q′)/g(q′), continuous in w; p_∞ = 1. For z ≠ w let
  J₁(z,w) = lim_{q→z,q′→w}G(q,q′)/(g(q)g(q′)).
By (2.5), applied in q and in q′, the limit exists, J₁ is symmetric, and
  J₁(z,w) ≍ d(z,w)^{−2}, |J₁(z,w)−J₁(z′,w)| ≤ Cd(z,w)^{−2}(d(z,z′)/d(z,w))^δ for d(z,z′) < d(z,w), (2.8)
with some δ ∈ (0,½]. *Size:* let P be the smallest common piece (level j(z,w)), P_z ≠ P_w its children that contain z, w, P′_z ∋ z a child of P_z. For q ∈ ∂U_{P′_z}, q′ ∈ ∂U_{P_w} the points q, q′ have distance ≥ cr_j by (1.1), so G(q,q′) ≍ 1, g(q) ≍ g(q′) ≍ μ(P); use (2.5) and (1.6). *Hölder bound:* z, z′ lie in the same piece k = j(z,z′)−j(z,w)−1 levels below P_z, and κ^k ≤ C(d(z,z′)/d(z,w))^δ by (2.2).

**(2.9)** *For f ∈ C(K) let Hf(q) = ∫f dω_q. If A ⊂ K is clopen, then ∬_{A×(K∖A)}J₁(z,w)(f(z)−f(w))dμ(z)dμ(w) = −flux_A(Hf).*
*Proof.* For w ∉ A, p_q(w)/g(q) → J₁(z,w) as q → z ∈ A, uniformly; so by (2.6) flux_A(H(f1_{K∖A})) = ∬_{A×(K∖A)}J₁(z,w)f(w), and with A and K∖A exchanged flux_{K∖A}(H(f1_A)) = ∬_{A×(K∖A)}J₁(z,w)f(z). The total flux of H(f1_A), which is harmonic at ∞, is 0. So flux_A(Hf) = flux_A(H(f1_{K∖A}))−flux_{K∖A}(H(f1_A)). ∎

## 3. The critical form

Let E₁(f,φ) = ½∬J₁(z,w)(f(z)−f(w))(φ(z)−φ(w))dμdμ, 𝓕₁ = {f ∈ L²(μ): E₁(f,f) < ∞}, and let 𝓢 be the space of the locally constant functions on K. (This is the trace on K of the Dirichlet form of planar Brownian motion; we do not use this.) 𝓢 is dense in 𝓕₁: the averages f_j of f over the pieces of level j satisfy E₁(f_j,f_j) ≤ CE₁(f,f), as J₁ ≍ d^{−2} and d is constant on products of different pieces, and f_j → f in L²(μ); so convex combinations of the f_j converge to f in 𝓕₁. Hence (E₁,𝓕₁) is a regular Dirichlet form on L²(K,μ), with E₁(1,·) = 0. Let A ≥ 0 be its self-adjoint operator (E₁(f,φ) = (Af,φ)), P_l = e^{−lA}, and Y the corresponding process, a symmetric pure jump process with the jump kernel J₁.

*Heat kernel (literature).* (K,d,μ) is a compact Ahlfors 1-regular metric space and J₁ ≍ d^{−1−1}; so Y is a stable-like process of order 1 ∈ (0,2). By Z.-Q. Chen, T. Kumagai, *Heat kernel estimates for stable-like processes on d-sets*, Stochastic Process. Appl. 108 (2003), 27–62, Theorem 1.1 (see also their paper in Probab. Theory Related Fields 140 (2008), 277–317, for metric spaces), P_l has a continuous density p_l(z,w) = p_l(w,z) on (0,∞)×K×K, and
  p_l(z,w) ≤ C min(1/l, l/d(z,w)²) (0 < l ≤ 1), p_l ≤ C (l ≥ 1). (3.1)
(The first paper is about closed subsets of ℝᴺ; a compact ultrametric space with (2.3) has a bi-Lipschitz image in some ℝᴺ, by J. Luukkainen, H. Movahedi-Lankarani, Fund. Math. 144 (1994), 181–193.)

**Lemma 3.1.** For z ≠ w, v = d(z,w), 0 < l ≤ v: |p_l(z,w)−lJ₁(z,w)| ≤ Cl^{1+δ}v^{−2−δ}.
*Proof.* Let D = {d(z,·) < v}, a clopen ball; w ∉ D, every point of D has distance ≥ v from every point outside D, and μ(D) ≤ v. Let τ be the exit time of Y from D. The rate at which Y leaves D is ∫_{K∖D}J₁(z′,y)dμ(y) ≤ C/v for z′ ∈ D. So P_z(τ ≤ u) ≤ Cu/v. By the Lévy system formula, applied to P_l1_B/μ(B) for balls B shrinking to w,
  p_l(z,w) = E_z∫₀^{l∧τ}Θ_{l−u}(Y_u)du, Θ_r(z′) = ∫_{K∖D}J₁(z′,y)p_r(y,w)dμ(y).
Let r ≤ l, z′ ∈ D. By (2.8) and (3.1)
  |Θ_r(z′)−J₁(z′,w)| ≤ ∫_{d(y,w)<v}Cv^{−2}(d(y,w)/v)^δp_r(y,w)dμ(y)+Cv^{−2}∫_{d(y,w)≥v}p_r(y,w)dμ(y) ≤ Cv^{−2}(r/v)^δ.
(In the second integral are the y ∉ D far from w, and the y ∈ D, for which J₁(z′,w)p_r has to be subtracted.) Moreover |J₁(z′,w)−J₁(z,w)| ≤ Cv^{−2}(d(z,z′)/v)^δ, and E_z[(d(z,Y_u)/v)^δ] ≤ C(u/v)^δ by (3.1). Hence p_l(z,w) = ∫₀^l{J₁(z,w)P_z(u < τ)+O(v^{−2}(l/v)^δ)}du = lJ₁(z,w)+O(lv^{−2}(l/v)^δ). ∎

**Lemma 3.2.** There is s₁ ∈ (0,½) such that ∬d(z,w)^{−2−s}|f(z)−f(w)|²dμdμ ≤ C sup|f(z)−f(w)|²/|z−w|² for 0 ≤ s ≤ s₁.
*Proof.* Let the supremum be 1. The integral over the pairs with j(z,w) = j is at most Σ_{P∈𝒫_j}μ(P)²μ(P)^{−2−s}(2r_j)² ≤ C r_j²Σ_{P∈𝒫_j}μ(P)^{−s}, and μ(P) ≥ c^{j+C} by (2.2). By (1.7) this is at most C2^{−β₁j}C₂^{sj}; sum over j. ∎

**Lemma 3.3.** For a piece P let η_P = 1_P/μ(P) and u_P(z) = ∫log|z−V|η_P(V)dμ(V), z ∈ K. Then u_P is Lipschitz on K, u_P is in the domain of A, and Au_P = 1−η_P.
*Proof.* On K∖P u_P is the restriction of a smooth function. On P we have u_P = μ(P)^{−1}(log cap K−∫_{K∖P}log|·−V|dμ(V)), because the potential of μ is constant on K; this is smooth near P. As dist(P,K∖P) > 0, u_P is Lipschitz. By Lemma 3.2 u_P ∈ 𝓕₁. By (0.1) Hu_P(q) = ∫log|q−V|η_P(V)dμ(V)−g(q). Let A₀ ⊂ K be clopen. By (2.9) and since the flux of log|·−V| around A₀ is 1_{A₀}(V), and flux_{A₀}(g) = μ(A₀),
  E₁(u_P,1_{A₀}) = −flux_{A₀}(Hu_P) = μ(A₀)−∫_{A₀}η_Pdμ.
So E₁(u_P,φ) = ∫(1−η_P)φdμ for φ ∈ 𝓢, and by density for all φ ∈ 𝓕₁. ∎

This is the exactness on which everything rests: for the critical process the function log|·−X| has the constant drift −1 away from X.

## 4. The process Z. Proof of Claim 2

For 0 < s < ½, z ≠ w and Γ_s := Γ(−1−s) = Γ(1−s)/(s(1+s)) > 0 let
  J_s(z,w) = Γ_s^{−1}∫₀^∞l^{−2−s}(lJ₁(z,w)−p_l(z,w))dl, k_X(z) = |Γ(−s)|^{−1}∫₀^∞u^{−1−s}p_u(z,X)du. (4.1)
(On A these are the operators −A^{1+s} and A^s: λ^{1+s} = Γ_s^{−1}∫₀^∞l^{−2−s}(e^{−lλ}−1+lλ)dl, λ^s = |Γ(−s)|^{−1}∫₀^∞u^{−1−s}(1−e^{−uλ})du.)

**Lemma 4.1.** There is s₀ ∈ (0,s₁] such that for 0 < s ≤ s₀ and z ≠ w: J_s(z,w) ≍ d(z,w)^{−2−s}, ∫₀^∞l^{−2−s}|lJ₁−p_l|dl ≤ (C/s)d(z,w)^{−2−s}, and k_X(z) ≍ d(z,X)^{−1−s} for z ≠ X. J_s is symmetric and continuous off the diagonal.
*Proof.* Let v = d(z,w) ≤ 1. ∫_v^∞l^{−1−s}J₁dl = J₁v^{−s}/s ≍ v^{−2−s}/s. By (3.1) ∫_v^∞l^{−2−s}p_ldl ≤ Cv^{−2−s}. By Lemma 3.1 ∫₀^vl^{−2−s}|lJ₁−p_l|dl ≤ Cv^{−2−δ}∫₀^vl^{−1−s+δ}dl ≤ Cv^{−2−s} if s ≤ δ/2. So Γ_sJ_s = v^{−2−s}(J₁v²/s+O(1)) with J₁v² ≍ 1 and an O(1) that does not depend on s; since Γ_s ≍ 1/s, the claims on J_s follow for small s. For k_X, v = d(z,X): by (3.1) the integral is at most C(∫₀^vu^{−s}v^{−2}du+∫_v^1u^{−2−s}du+1) ≤ Cv^{−1−s}. By Lemma 3.1 p_u ≥ ½uJ₁ ≥ cuv^{−2} for u ≤ cv; this gives the lower bound. ∎

**From now on s ∈ (0,s₀] is fixed**; J = J_s. Let 𝓔(f,φ) = ½∬J(f(z)−f(w))(φ(z)−φ(w))dμdμ, 𝓕 = {f ∈ L²(μ): 𝓔(f,f) < ∞} ⊂ 𝓕₁.

**(4.2)** *Every f ∈ 𝓕 is continuous (after a change on a null set), and |f(z)−f(w)| ≤ C d(z,w)^{s/2}𝓔(f,f)^{1/2}.* For v = d(z,w), B_i = B_d(z,2^{−i}v) the averages satisfy |f_{B_i}−f_{B_{i+1}}|² ≤ C(2^{−i}v)^{−2}∬_{B_i×B_i}|f(x)−f(y)|²dμdμ ≤ C(2^{−i}v)^s𝓔(f,f); sum over i, for z and for w.
As in Section 3, (𝓔,𝓕) is a regular Dirichlet form with the core 𝓢, 𝓔(1,·) = 0. By (4.2) every point has positive capacity. So the symmetric Hunt process Z = (Z_t,P_z) of (𝓔,𝓕) (Fukushima, Oshima, Takeda, *Dirichlet Forms and Symmetric Markov Processes*, Chapters 4, 5, 7) is defined for every starting point z ∈ K, there are no nonempty exceptional sets, its semigroup T_t maps L²(μ) into 𝓕 ⊂ C(K), it is conservative, and it is a pure jump process with the jump kernel J(z,w)dμ(w), reversible with respect to μ.

**(4.3)** *If f, φ ∈ 𝓕, then f, φ are in the domain of A^{(1+s)/2}, and (A^{(1+s)/2}f,A^{(1+s)/2}φ) = 𝓔(f,φ).* For φ = f, by the spectral theorem and Tonelli (e^{−x}−1+x ≥ 0),
  Γ_s‖A^{(1+s)/2}f‖² = ∫₀^∞l^{−2−s}{(P_lf,f)−(f,f)+lE₁(f,f)}dl = ∫₀^∞l^{−2−s}½∬(lJ₁−p_l)(f(z)−f(w))²dμdμdl = Γ_s𝓔(f,f);
the last step is Fubini, justified by the second bound of Lemma 4.1. Polarize.

**(4.4)** *For a piece P, u_P (Lemma 3.3) is in the domain of the generator 𝓛 of Z, and 𝓛u_P = ψ_P := A^sη_P. The function ψ_P is bounded and continuous, and ψ_P(z) = −μ(P)^{−1}∫_Pk_V(z)dμ(V) for z ∉ P.*
*Proof.* u_P ∈ 𝓕 by Lemma 3.2, and η_P ∈ 𝓢 ⊂ 𝓕 is in the domain of A^s. As Au_P = 1−η_P and A^s1 = 0, u_P is in the domain of A^{1+s} and A^{1+s}u_P = −ψ_P. So 𝓔(u_P,φ) = −(ψ_P,φ) for φ ∈ 𝓕, by (4.3); this means 𝓛u_P = ψ_P. By the formula for λ^s, ψ_P = |Γ(−s)|^{−1}∫₀^∞u^{−1−s}(η_P−P_uη_P)du. For z ∉ P we have η_P(z) = 0; this gives the formula. |η_P−P_uη_P| ≤ C_P min(1,u), because Y leaves a ball B_d(·,r) before time u with probability at most Cu/r; so ψ_P is bounded and continuous. ∎

**Proof of Claim 2.** Take the process Z and the kernel J = J_s; by (2.4) J ≍ ϱ^{−2−s} and k_X ≍ ϱ(·,X)^{−1−s}. Let X ∈ K, let B = B_d(X,r) with r < 1 be a ball, σ the entrance time of Z into B, z ∉ B. For a piece P with X ∈ P ⊂ B the process u_P(Z_t)−∫₀^tψ_P(Z_u)du is a martingale under P_z (by (4.4) T_tu_P−u_P = ∫₀^tT_uψ_Pdu, first in L²(μ), then everywhere by continuity). Stop it at σ:
  E_z[u_P(Z_{t∧σ})]+E_z∫₀^{t∧σ}μ(P)^{−1}∫_Pk_V(Z_u)dμ(V)du = u_P(z).
Let P shrink to X. Outside B, u_P → f_X = log|·−X| and the averages of k_V → k_X uniformly. On {σ ≤ t} Z jumps into B, and by the Lévy system the law of Z_σ has a density ≤ C(r) with respect to μ on B; and u_P → f_X in L¹(B,μ), because ∫_Blog²|x−V|dμ(x) is bounded in V by (2.4), (2.3). So
  E_z[f_X(Z_{t∧σ})]+E_z∫₀^{t∧σ}k_X(Z_u)du = f_X(z) (z ∉ B, t ≥ 0). (4.5)
By the Markov property f_X(Z_{t∧σ})+∫₀^{t∧σ}k_X(Z_u)du is a martingale. Every neighbourhood of X contains such a ball. **Claim 2 is proved.** ∎

## 5. Three facts on Z

Let B = B_d(X,r), X ∈ K, 0 < r < 1; for v ∉ B and x ∈ B we have d(v,x) = d(v,X) > r. σ is the entrance time into B, T_F the hitting time of a finite nonempty set F ⊂ K.

**(5.1)** *For z ∉ B and Borel sets B′ ⊂ B: P_z(Z_σ ∈ B′, σ < T_F) ≤ (C/r)μ(B′)P_z(σ < T_F).* Z enters B by a jump, and J(v,x) ≍ d(v,X)^{−2−s} for all x ∈ B. By the Lévy system the left side is E_z∫₀^{σ∧T_F}∫_{B′}J(Z_u,x)dμ(x)du ≤ C(μ(B′)/μ(B))E_z∫₀^{σ∧T_F}∫_BJ(Z_u,x)dμ(x)du; use (2.3). (The set F is not hit at the time σ, because μ(F) = 0.)

**(5.2)** *There is c₃ > 0 with E_z∫₀^{σ∧T_F}k_X(Z_u)du ≥ c₃P_z(σ < T_F) for z ∉ B.* For v ∉ B: ∫_BJ(v,x)dμ(x) ≤ Cr d(v,X)^{−2−s} ≤ Cd(v,X)^{−1−s} ≤ Ck_X(v); use the Lévy system again.

**(5.3)** *For b ∈ K, 0 < v ≤ 1, d(z,b) ≤ v, the probability h(z) that Z leaves B_d(b,v) before it hits b is at most C(d(z,b)/v)^{s/2}; and E_zT_{\{b\}} ≤ C for all z.* If B_d(b,v) = K, h = 0. Otherwise h minimizes 𝓔(f,f) among the f ∈ 𝓕 with f(b) = 0 and f = 1 off B_d(b,v). The function 1−1_{B_d(b,v)} is admissible and has the energy ≤ Cv·v^{−1−s} = Cv^{−s}. So 𝓔(h,h) ≤ Cv^{−s}, and (4.2) gives the first claim. For f ∈ 𝓕 with f(b) = 0, sup|f|² ≤ C𝓔(f,f) by (4.2); so 𝓔 is coercive on these f, and the function f(z) = E_zT_{\{b\}} is the one with f(b) = 0 that satisfies 𝓔(f,φ) = ∫φdμ for all φ ∈ 𝓕 with φ(b) = 0. Hence 𝓔(f,f) = ∫f dμ ≤ C𝓔(f,f)^{1/2}, and f ≤ C.

## 6. The cost of a node

Let X ∈ K, F ⊂ K finite, nonempty, X ∉ F. For z ∈ K∖{X} let
  c(z) = c_F(X;z) = E_z log|Z_{T_F}−X|−log|z−X|.
Let D(r) be the Euclidean diameter of B_d(X,r). By (2.3) |z−X| ≍ D(v) if d(z,X) = v, and D(r) ≤ C(r/r′)^CD(r′) for r ≥ r′.

**(6.1)** *Let 0 < r < d(z,X) and let σ be the entrance time into B_d(X,r). Then c(z) = −E_z∫₀^{σ∧T_F}k_X(Z_u)du+E_z[c(Z_σ);σ < T_F].* By (4.5) and optional stopping (k_X is bounded off B_d(X,r), E_zT_F ≤ C, the density of Z_σ is bounded and log|·−X| ∈ L¹(μ)), E_zf_X(Z_{σ∧T_F}) = f_X(z)−E_z∫₀^{σ∧T_F}k_X. By the strong Markov property E_zf_X(Z_{T_F}) = E_zf_X(Z_{σ∧T_F})+E_z[c(Z_σ);σ < T_F].

**Lemma 6.1.** c(z) ≤ C(1+log⁺(d(z,F)/d(z,X))).
*Proof.* Let v = d(z,X), R = d(z,F) = d(z,b), b ∈ F, R′ = max(v,R); so d(X,b) ≤ R′. Take r = v/2 in (6.1); the first term is ≤ 0. Let z′ ∈ B_d(X,r), and V_i = 2^iR′, i ≥ 0; B_d(b,V_i) = B_d(X,V_i). By (5.3) Z, started at z′, leaves this ball before it hits b with probability at most C2^{−is/2}; if it does not, |Z_{T_F}−X| ≤ D(V_i) ≤ C2^{Ci}D(R′). So E_{z′}log|Z_{T_F}−X| ≤ log D(R′)+C. By (5.1) the conditional law λ of Z_σ given σ < T_F has a density ≤ C/r on B_d(X,r); the shell 2^{−i−1}r < d(·,X) ≤ 2^{−i}r has λ-measure ≤ C2^{−i}, and there |·−X| ≥ c2^{−Ci}D(v). So −∫log|x−X|dλ(x) ≤ −log D(v)+C. Together c(z) ≤ P_z(σ < T_F)(log(D(R′)/D(v))+C) ≤ C(1+log⁺(R/v)). ∎

**Lemma 6.2.** There is c₁ ∈ (0,1) such that c(z) ≤ 0 if d(X,F) ≤ c₁d(z,X).
*Proof.* Let u = d(X,F), and let a(v) be the supremum of c(z)⁺ over all z with d(z,X) = v (0 if there are none). As d(z,F) ≤ max(v,u), Lemma 6.1 gives
  a(v) ≤ C₅(1+log⁺(u/v)), 0 < v ≤ 1. (6.2)
Let v ≥ 2u, d(z,X) = v, r = v/2 ≥ u, and λ as above. By (6.1) and (5.2) c(z) ≤ P_z(σ < T_F)(−c₃+∫c⁺dλ). For θ ∈ (0,1), by (5.1) and (6.2),
  ∫c⁺dλ ≤ sup_{θr<v′≤r}a(v′)+(C/r)∫_{B_d(X,θr)}C₅(1+log(r/d(x,X)))dμ(x) ≤ sup_{θr<v′≤r}a(v′)+C₆θ(1+log(1/θ)).
Fix θ such that the last term is at most c₃/2, and let κ = θ/2. Then
  a(v) ≤ (sup_{κv≤v′≤v/2}a(v′)−c₃/2)⁺ for v ≥ 2u. (6.3)
By (6.2) a ≤ C₇ := C₅(1+log(1/κ)) on [κu,1]. By (6.3) and induction on k ≥ 1, a(v) ≤ (C₇−kc₃/2)⁺ for v ≥ 2κ^{−(k−1)}u: for k = 1 the interval [κv,v/2] lies in [κu,1], and for the step from k to k+1 it lies in [2κ^{−(k−1)}u,1]. For k ≥ 2C₇/c₃ we get a(v) = 0. So c₁ = κ^{k−1}/2 with this k. ∎

In words: a node X at which the reference point z has a positive cost cannot be much closer to F than to z.

## 7. Proof of Claim 1

Let (x_j) be a τ-Leja sequence of K, ‖·‖ the maximum norm on K, h_m = log‖w_m‖−log|w_m| ≥ 0 on K, h₀ = 0. As |w_m(x_m)| ≥ τ‖w_m‖ > 0, the x_j are distinct, and h_m(x_m) ≤ log(1/τ) for m ≥ 1. C depends only on K.

**Proposition 7.1.** For all N ≥ 1 and y ∈ K∖{x₀,…,x_{N−1}}, with D_N(y) = min_{j<N}d(y,x_j) ≤ 1:
  log(‖w_N‖/|w_N(y)|) ≤ C(1+log(1/τ))(1+log(1/D_N(y))).
*Proof.* Let M ∈ K with |w_N(M)| = ‖w_N‖; we may assume y ≠ M. We define finite sets F_N ⊂ F_{N−1} ⊂ … ⊂ F₀ by F_N = {M} and, for j = N−1,…,0,
  F_j = F_{j+1}∪{x_j} if c_j := c_{F_{j+1}}(x_j;y) > 0, F_j = F_{j+1} if c_j ≤ 0.
(x_j ∉ F_{j+1}, since F_{j+1} consists of M and of some x_i, i > j.) Let S be the set of the j with c_j > 0, and let π_j be the law of Z_{T_{F_j}} under P_y, a probability measure on F_j. For j ∈ S we have T_{F_j} = min(T_{F_{j+1}},T_{\{x_j\}}); so π_j({b}) ≤ π_{j+1}({b}) for b ∈ F_{j+1}, that is,
  π_j−π_{j+1} ≤ π_j({x_j})δ_{x_j} (j ∈ S), π_j = π_{j+1} (j ∉ S). (7.1)
Let a_j = log‖w_{j+1}‖−log‖w_j‖. Then h_{j+1}(z)−h_j(z) = a_j−log|z−x_j|, and ∫log|z−x_j|dπ_{j+1}(z) = log|y−x_j|+c_j. Therefore
  h_N(y) = Σ_{j<N}(a_j−log|y−x_j|) = Σ_{j<N}∫(h_{j+1}−h_j)dπ_{j+1}+Σ_{j<N}c_j
   = ∫h_Ndπ_N−∫h₀dπ₁+Σ_{j=1}^{N−1}∫h_jd(π_j−π_{j+1})+Σ_{j<N}c_j.
All these integrals are finite: h_j is finite at M and at the x_i with i > j. (h_{j+1} is integrated with respect to π_{j+1}, which lives on M and x_i, i ≥ j+1; here h_{j+1}(x_{j+1}) is finite too.) Now h_N(M) = 0, h₀ = 0, h_j ≥ 0, and by (7.1) ∫h_jd(π_j−π_{j+1}) ≤ h_j(x_j) ≤ log(1/τ) for j ∈ S, j ≥ 1. So
  h_N(y) ≤ #S·log(1/τ)+Σ_{j∈S}c_j. (7.2)
*The number of the elements of S.* By Lemma 6.2 d(x_j,F_{j+1}) > c₁d(x_j,y) for j ∈ S. So if i > j are in S and d(y,x_i), d(y,x_j) ∈ (2^{−k−1},2^{−k}], then d(x_i,x_j) > c₁2^{−k−1}. By (2.3) there are at most C such j for every k, and only 0 ≤ k ≤ log₂(1/D_N(y)) occur. Hence #S ≤ C(1+log(1/D_N(y))).
*The sum of the costs.* Let R_j = d(y,F_j). By Lemma 6.1 c_j ≤ C(1+log⁺(R_{j+1}/d(y,x_j))) = C(1+log(R_{j+1}/R_j)) for j ∈ S. The sum of the logarithms is log(R_N/R₀) ≤ log(1/D_N(y)), as R_N ≤ 1 and R₀ ≥ min(R_N,D_N(y)). So Σ_{j∈S}c_j ≤ C(1+log(1/D_N(y))). Insert this in (7.2). ∎

**Lemma 7.2.** There are b, c > 0 depending only on K with |x_i−x_m| ≥ cτn^{−1/b} for 0 ≤ i < m < n. Moreover, with η_n = cn^{−1/b}, |w_m(q)| ≤ e‖w_m‖ for m ≤ n and dist(q,K) ≤ η_n.
*Proof.* By (2.2) g(q) ≤ C dist(q,K)^b for dist(q,K) ≤ 1: q lies in some A_P with P of level j, 2^{−j} ≍ dist(q,K), and g(q) ≤ Cμ(P) ≤ Cθ^j. The second claim is the Bernstein–Walsh inequality |w_m(q)| ≤ ‖w_m‖e^{mg(q)}. By the Schwarz lemma |w_m(q)| ≤ e‖w_m‖|q−x_i|/η_n for |q−x_i| ≤ η_n, i < m. With q = x_m, |w_m(x_m)| ≥ τ‖w_m‖, we get |x_m−x_i| ≥ τη_n/e. ∎

**End of the proof of Claim 1.** Let n ≥ 2, 0 ≤ k < n, β = cτn^{−1/b} the lower bound of Lemma 7.2, ε = β/(4n). Since K is uniformly perfect, there is y ∈ K with cε ≤ |y−x_k| ≤ ε. For j ≠ k, |y−x_j| ≥ β−ε ≥ β/2. By (2.4) D_n(y) ≥ c(cε)^C ≥ (cτ/n)^C. So by Proposition 7.1 |w_n(y)| ≥ ‖w_n‖(cτ/n)^{C(1+log(1/τ))}. On the other hand
  |w_n(y)| = |y−x_k|∏_{j≠k}|y−x_j| ≤ ε∏_{j≠k}|x_k−x_j|(1+ε/|x_k−x_j|) ≤ ε e^{nε/β}|w_n′(x_k)| ≤ |w_n′(x_k)|.
Hence |w_n′(x_k)| ≥ n^{−C′}‖w_n‖ with C′ = C′(K,τ). For z ∈ K, |w_n(z)|/|z−x_k| ≤ e‖w_n‖/η_n: this is clear if |z−x_k| ≥ η_n, and otherwise it follows from the maximum principle for w_n/(·−x_k) in the disc |q−x_k| ≤ η_n and Lemma 7.2. So
  Λ_n = max_{z∈K}Σ_{k<n}|w_n(z)|/(|z−x_k||w_n′(x_k)|) ≤ n·(e/η_n)·n^{C′} ≤ C″n^{C″}.
**Claim 1 is proved.** ∎ (If diam K ≠ 1, w_n′ and w_n scale with different powers; this changes only the constant.)

*Remark.* The proof gives more: |w_N(y)| ≥ ‖w_N‖(c·dist(y,{x₀,…,x_{N−1}}))^{C(1+log(1/τ))} for all N ≥ 1 and all y ∈ K, with C, c depending only on K. So Λ_n ≤ C(K,τ)n^{C(K)(1+log(1/τ))}.

## 8. Summary, facts used, points for a hostile reader

*Main idea.* On K the operator A of the critical form (the trace of planar Brownian motion, kernel ≍ ϱ^{−2}) satisfies A log|·−X| = 1−δ_X/μ exactly. Therefore A^{1+s}log|·−X| = −A^sδ_X/μ = k_X > 0 off X, for every s ∈ (0,1): a drift of one sign comes for free. The only thing to prove is that −A^{1+s} generates a Markov process; this is true for small s, because its kernel is A's own kernel (times ϱ^{−s}) plus a term O(s ϱ^{−2−s}). For Claim 1 the process gives the reference measures: the law of Z at the hitting time of a set F of nodes. The process hits points, because its order 1+s is larger than the dimension 1 of (K,ϱ,μ). Only nodes with a positive cost are put into F; by Lemma 6.2 there are at most C log(1/D_N(y)) of them, so τ < 1 needs no extra argument.

*Facts used from the literature.* Uniformly perfect sets have cap(K∩B̄(z,r)) ≥ cr and are regular (Pommerenke, Arch. Math. 32 (1979), 192–199); (0.1) and the Riesz measures of G(q,·), g; the Bernstein–Walsh inequality; the theory of regular Dirichlet forms (Fukushima, Oshima, Takeda): existence of the process, Lévy systems, no exceptional sets if all points have positive capacity; the upper heat kernel bounds (3.1) of Chen and Kumagai (their lower bounds are not used). Everything else is proved above.

*Points to check first.*
1. Lemma 3.3: Au_P = 1−η_P, by the flux formula (2.9). It uses that u_P is Lipschitz (the potential of μ is constant on K) and Lemma 3.2 (K has upper box dimension < 2).
2. Lemma 3.1 (|p_l−lJ₁| ≤ Cl^{1+δ}ϱ^{−2−δ}) and Lemma 4.1: this is where s has to be small. The Hölder continuity (2.8) of J₁ comes from the boundary Harnack principle (2.5), which is elementary on this tree.
3. (4.3), (4.4): the form of Z agrees with that of A^{1+s} on 𝓕, and only this is used, not that 𝓕 is the whole domain of A^{(1+s)/2}.
4. Where the ultrametric is used: J(v,·) is comparable to a constant on a ball B_d(X,r) that does not contain v. Hence the entrance law into the ball has a density ≤ C/r (5.1), and the entrance rate is ≤ Ck_X(v) (5.2). These two facts give (6.3).
5. Lemma 6.2: the induction over the shells d(z,X) = v. The starting constant C₇ and the step c₃/2 do not depend on F, X, v.
6. Proposition 7.1: the cost at the index j is taken with the set F_{j+1}, before x_j is added; so x_j ∉ F_{j+1} and all integrals are finite.

*Numerical evidence* (`n162_B3cantor_blind_code/`, four-corner Cantor sets, coarse model with 4⁵ cells): for the ratios 0.1, 0.2, 0.25, 0.3 the kernel of −A^{1+s} is positive for s up to at least 0.4, 0.1, 0.05, 0.01 and becomes negative somewhere for larger s; so "s small" is needed. For Leja sequences (τ = 1, 4⁷ points, ratios 0.1, 0.3, 0.45, N ≤ 1500) the quotient of log(‖w_N‖/|w_N(y)|) and 1+log(1/dist(y,nodes)) stays below 1.7 and does not grow with N, as Proposition 7.1 predicts. No proof depends on this.

*Not checked:* novelty and credit; no second reader has gone through this report. No hints were asked for or read.
