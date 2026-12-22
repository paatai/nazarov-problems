Curated by Paata Ivanisvili

# N162: quasi-polynomial Lebesgue constants of Leja sequences on polygons and on all sets with doubling equilibrium measure

Problem N162 (Lebesgue constants of Leja points in the complex plane; source V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), 105699, arXiv:2111.04607, quoted as [AN]). Constructor. Started 06:58 PT, Tuesday 22 December 2026; ideas and rejected routes in `SKETCH.md`.

**STATUS: PARTIAL. PROVED (constructor's proof, not yet audited): Theorem A and Corollary B below.** For every compact K whose outer boundary Γ is uniformly perfect and carries a doubling equilibrium measure, and for every τ-Leja sequence with nodes on Γ, the Lebesgue constants grow at most like exp(C(log n)^C), the derivatives satisfy |w_n′(x_k)| ≥ ‖w_n‖_K exp(−C(log n)^C), and the nodes obey a local law in all time windows and at all scales down to n^{−C}, with a polylogarithmic error. This covers every K whose outer boundary is a Jordan polygon, in particular the boundary of a square and the closed square. Before, only subexponential bounds (Taylor–Totik, Totik) and exp(C√n log n) (this project) were known for such sets.
**Not claimed:** polynomial growth (the main question for the square stays open), uniformly perfect sets without doubling, a value of the exponent, starting points inside the hull, nodes inside the hull for τ < 1.

---

## 0. Claims

**Setting.** K ⊂ ℂ compact, Ω the unbounded component of ℂ∖K, Γ = ∂Ω, μ the equilibrium measure of K (a probability measure on Γ). D(z,r) is the open disc. We assume, with constants c_0 ∈ (0,1) and B ≥ 1:
- **(U)** for every a ∈ Γ and 0 < r ≤ diam Γ there is z ∈ Γ with c_0 r ≤ |z − a| ≤ r (Γ is uniformly perfect);
- **(D)** μ(D(a,2r)) ≤ B μ(D(a,r)) for every a ∈ Γ and 0 < r ≤ diam Γ.

(x_j)_{j≥0} is τ-Leja (0 < τ ≤ 1) if |w_j(x_j)| ≥ τ‖w_j‖_K for j ≥ 1, w_j(z) = ∏_{i<j}(z − x_i). Λ_n is the Lebesgue constant of interpolation at x_0, …, x_{n−1} on C(K).

> **Theorem A.** Let K satisfy (U) and (D), 0 < τ ≤ 1, and let (x_j) be a τ-Leja sequence of K with x_j ∈ Γ for all j ≥ 0. For every κ ≥ 1 there is C ≥ 1, depending only on K, τ and κ, such that for all n ≥ 2, with E_n := exp(C(log n)^C):
> 1. |w_n(z)| ≥ ‖w_n‖_K/E_n for every z ∈ K with |z − x_j| ≥ n^{−κ} for all j < n;
> 2. |w_n′(x_k)| ≥ ‖w_n‖_K/E_n for 0 ≤ k < n;
> 3. Λ_n ≤ E_n;
> 4. for 0 ≤ s < t ≤ n, z ∈ ℂ and r ≥ n^{−κ}, the number N of indices s ≤ i < t with x_i ∈ D(z,r) satisfies N ≤ (t−s)μ(D(z,3r)) + C(log n)^C, and the number N′ of such indices with x_i ∈ D(z,3r) satisfies N′ ≥ (t−s)μ(D(z,r)) − C(log n)^C.
>
> For τ = 1 the condition x_j ∈ Γ holds automatically for j ≥ 1 (maximum principle), so it only restricts the starting point.

> **Corollary B.** Theorem A applies to every compact K whose outer boundary Γ is a Jordan polygon (a simple closed polygonal curve): the polygon itself, the closed polygonal region, the region with holes. In particular: for the boundary of a square and for the closed square, every Leja sequence started at a boundary point has Λ_n ≤ exp(C(log n)^C).

**Claim ledger.**

| Claim | Tag |
|---|---|
| Lemma 1 (pointwise bounds from the smoothed deficit), Lemma 2 (window law) | [proved] |
| Lemma 3 (harmonic measures of nested sets as references), Lemma 4 (Robin constant bookkeeping) | [proved] |
| Lemma 5 (absorption by small discs around a net of nodes) | [proved] |
| Proposition 6 (the smoothed deficit is polylogarithmic), Theorem A | [proved] |
| Corollary B | [proved]; the local behaviour of the exterior Schwarz–Christoffel map is quoted |
| max_k log(‖w_n‖/|w_n′(x_k)|) ≤ 1.4 for n ≤ 1000 on the square | [numerical] (`code_A/leja_square.py`), not used |

---

## 1. Notation, facts, scales

**Normalization.** Scaling z ↦ λz leaves Λ_n, (U), (D) and the Leja property unchanged and changes ‖w_n‖_K/|w_n′(x_k)| by the factor λ^{±1}; claims 1 and 4 for κ follow from the normalized case with κ + 1 if n is large, and trivially for small n. So we assume cap K = 1. Then U^μ(z) := ∫log|z − x|dμ(x) = g(z) for all z ∈ ℂ, where g is the Green function of Ω with pole at ∞, extended by 0 (K is regular, see F1). For a finite signed measure σ, U^σ(z) := ∫log|z − x|dσ(x); so ΔU^σ = 2πσ. m_r is the uniform probability measure on |z| = r, and (f * m_r)(z) is the mean of f over |w − z| = r. Put D_* := diam K + 1. C, c, C_1, … denote positive constants depending only on K, τ and κ (through c_0, B, A, b, D_*, τ, κ), and log is natural.

**Facts.**
- **F1 (Hölder).** g(z) ≤ A dist(z,K)^b if dist(z,K) ≤ 1, with A ≥ 1, 0 < b ≤ 1. This holds because the boundary Γ of Ω is uniformly perfect (L. Carleson, V. Totik, Acta Sci. Math. (Szeged) 70 (2004), pp. 562–563; quoted as in [AN]). Every point of K is regular.
- **F2 (Bernstein–Walsh).** |p| ≤ ‖p‖_K e^{(deg p)g} on ℂ.
- **F3.** μ(D(w,s)) ≤ C_μ s^b for w ∈ K, 0 < s ≤ 1/2. *Proof.* A(2s)^b ≥ (g * m_{2s})(w) = ∫log max(2s,|w−x|)dμ(x) ≥ g(w) + (log 2)μ(D(w,s)) and g(w) = 0.
- **F4 (separation, [AN, Lemma 1]).** |x_i − x_j| ≥ Δ_n := c_1 n^{−1/b} for 0 ≤ i ≠ j ≤ n (the proof in [AN] uses only F2 and Cauchy's estimate, and holds in ℂ).
- **F5 (reverse doubling).** There are β ∈ (0,1] and C_β ≥ 1, depending only on c_0 and B, with μ(D(a,r)) ≤ C_β(r/r′)^β μ(D(a,r′)) for a ∈ Γ, 0 < r ≤ r′ ≤ diam Γ. *Proof.* Let M_0 = 4/c_0 and M_0r ≤ diam Γ. By (U) there is z ∈ Γ with 2r = c_0M_0r/2 ≤ |z − a| ≤ M_0r/2. Then D(z,r) is disjoint from D(a,r) and contained in D(a,M_0r), and by (D), applied k = ⌈log_2(M_0/2+1)⌉ times (radii ≤ M_0r), μ(D(z,r)) ≥ B^{−k}μ(D(z,2^kr)) ≥ B^{−k}μ(D(a,r)). So μ(D(a,M_0r)) ≥ (1+B^{−k})μ(D(a,r)); iterate.

**Deficit.** For t ≥ 0 put V_t := log|w_t| (V_0 = 0), M_t := max_K V_t, and h_t := M_t + t g − V_t. With σ_t := Σ_{i<t}δ_{x_i} − tμ,
 h_t = M_t − U^{σ_t}, Δh_t = 2π(tμ − Σ_{i<t}δ_{x_i}), h_t ≥ 0 on ℂ (F2), h_t(∞) = M_t, h_0 = 0. (1.1)
For an index k < t, V_t^{(k)} := V_t − log|· − x_k|; V_t^{(∅)} := V_t.

**Scales.** Fix κ ≥ 1 as in Theorem A and put κ_1 := max(1/b + 3, κ + 1). For n ≥ 2 put
 δ_1 := n^{−κ_1}, δ := τδ_1²/20, L_+ := log(4D_*²/δ²), L_− := log(δ_1/δ).
So c log n ≤ L_− ≤ L_+ ≤ C log n. We fix n_0 = n_0(K,τ,κ) ≥ 9 such that for n ≥ n_0:
(S1) nA(8δ_1)^b ≤ 1; (S2) 200δ_1 ≤ Δ_n; (S3) 80δ_1 ≤ 1 and nC_μ(40δ_1)^b ≤ 1; (S4) 20(n+2)δ_1 ≤ min(½,(nC_μ)^{−1/b}); (S5) L_− ≥ 2(1+log(2/τ)) and 6δ ≤ τδ_1/(2e); (S6) (δ/δ_1)(1+log(1/δ)) ≤ ½.
By (S1), n g ≤ 1 on {dist(·,K) ≤ 8δ_1}. In Sections 2–6, n ≥ n_0 is fixed. We put
 **H := max_{0≤t≤n} sup_{z∈ℂ}(h_t * m_{δ_1})(z)**, H′ := H + log n.
H is finite: h_t * m_{δ_1}(z) = M_t − ∫log max(|z−x|,δ_1)dσ_t(x) is bounded and tends to M_t at ∞.

---

## 2. Pointwise bounds and the window law

**Lemma 1.** Let 0 ≤ t ≤ n.
(a) sup_ℂ h_t * m_{δ_1} is attained on {dist(·,Γ) ≤ δ_1}, and M_t ≤ H.
(b) If |z − x_i| ≥ 2δ_1 for all i < t, then h_t(z) ≤ H, that is, |w_t(z)| ≥ ‖w_t‖_K e^{tg(z)−H}.
(c) For k < t: log(‖w_t‖_K/|w_t′(x_k)|) ≤ H + log(3δ_1) < H.
(d) For 1 ≤ j ≤ n and |z − x_j| ≤ 6δ: V_j(z) ≥ M_j − log(2/τ).

*Proof.* (a) h_t * m_{δ_1} = M_t − U^{σ_t*m_{δ_1}}, and σ_t * m_{δ_1} is supported in N := {dist(·,Γ) ≤ δ_1}. In every component of (ℂ∪{∞})∖N, U^{σ_t*m_{δ_1}} is harmonic (value 0 at ∞), so its infimum over the closure is attained on ∂N. This gives the first claim; at ∞ it gives M_t ≤ sup_{∂N}h_t*m_{δ_1} ≤ H.
(b) By (1.1), h_t is subharmonic where there are no nodes x_i, i < t, in particular in a neighbourhood of the closed disc of radius δ_1 around z. So h_t(z) ≤ h_t * m_{δ_1}(z) ≤ H. Now use V_t = M_t + tg − h_t.
(c) h_t + log|·−x_k| = M_t + tg − V_t^{(k)} is subharmonic in D(x_k,Δ_n) (F4). Its value at x_k is M_t − log|w_t′(x_k)| (g(x_k) = 0), and its mean over |z − x_k| = 3δ_1 is at most H + log(3δ_1): these z have distance ≥ 2δ_1 from all nodes (S2), so (b) applies.
(d) For |u − x_j| ≤ 6δ, Cauchy's estimate on |ζ − u| = δ_1, F2 and (S1) give |w_j′(u)| ≤ e‖w_j‖_K/δ_1. So |w_j(z)| ≥ |w_j(x_j)| − 6δe‖w_j‖_K/δ_1 ≥ (τ − τ/2)‖w_j‖_K by (S5). ∎

**Lemma 2 (window law).** Let 0 ≤ s < t ≤ n, q = t − s, z ∈ ℂ, r ≥ 10δ_1, and N(ρ) := #{s ≤ i < t : x_i ∈ D(z,ρ)}. Then
 N(0.9r) ≤ qμ(D(z,2.1r)) + 3H and N(2.1r) ≥ qμ(D(z,0.9r)) − 3H.

*Proof.* Let τ_I := σ_t − σ_s = Σ_{s≤i<t}δ_{x_i} − qμ. By (1.1), U^{τ_I} = (M_t − M_s) − h_t + h_s. Let λ := m_r − m_{2r} (centred at z), so λ(ℂ) = 0, and ψ := −(U^λ * m_{δ_1})/log 2. U^{m_r}(x) = log max(|x−z|,r), so −U^λ/log 2 = 1 for |x − z| ≤ r, = 0 for |x − z| ≥ 2r, and it lies in [0,1] in between. Hence 0 ≤ ψ ≤ 1, ψ = 1 on D(z,r−δ_1) ⊃ D(z,0.9r) and ψ = 0 outside D(z,2r+δ_1) ⊂ D(z,2.1r). By Fubini's theorem and the symmetry of the kernel,
 ∫ψdτ_I = −(1/log 2)∫(U^{τ_I} * m_{δ_1})dλ = (1/log 2)∫(h_t − h_s) * m_{δ_1}dλ.
Since 0 ≤ h * m_{δ_1} ≤ H for h ∈ {h_s,h_t} and λ is a difference of two probability measures, |∫ψdτ_I| ≤ 2H/log 2 ≤ 3H. As N(0.9r) ≤ ∫ψdΣδ_{x_i} = ∫ψdτ_I + q∫ψdμ ≤ 3H + qμ(D(z,2.1r)), and similarly from below, the lemma follows. ∎

---

## 3. Harmonic measures of nested sets as references

**Admissible sets.** An admissible set is a finite union of closed discs of positive radius and of closed ε-neighbourhoods (ε > 0) of compact sets, contained in {dist(·,K) ≤ 1}. Every boundary point of an admissible set G lies on a closed disc contained in G, so it is regular for the Dirichlet problem in the components of ℂ^∖G (ℂ^ = ℂ∪{∞}). For y ∉ G let ω_y^G be the harmonic measure at y of the component W of ℂ^∖G that contains y; it is the distribution of B_T, where B is Brownian motion from y and T < ∞ its first hitting time of G. For x ∉ ∂G put g_G(y,x) := Green function of W with pole x if x ∈ W, and 0 otherwise; g_G(y,∞) similarly. Then for x ∉ ∂G

 ∫log|z − x|dω_y^G(z) = log|y − x| + g_G(y,x) − g_G(y,∞). (3.1)

*Proof.* Let x ∈ W. The function log|·−x| + g_W(·,x) − g_W(·,∞) (the last term only if ∞ ∈ W) is harmonic in W: the singularities at x cancel, and at ∞ it tends to a finite limit. Its boundary values are log|·−x|. If x ∉ W, take log|·−x| − g_W(·,∞). ∎

**Lemma 3.** Let 1 ≤ m ≤ n, k ∈ {∅}∪{0,…,m−1}, and let G_m ⊂ G_{m−1} ⊂ … ⊂ G_0 be admissible sets with y ∉ G_0. Assume that no node x_i, 0 ≤ i < m, lies on any ∂G_j. Put ν_j := ω_y^{G_j}. Then
 M_m − V_m^{(k)}(y) ≤ (M_m − ∫V_mdν_m) + log D_* + Σ_{0≤j<m, j≠k}g_{G_j}(y,x_j) + Σ_{j=1}^{m}∫_{∂G_{j−1}∖G_j}(sup_{∂G_j}V_j − V_j)dν_{j−1}. (3.2)

*Proof.* All integrals below are finite, because the zeros of V_j are nodes. For 0 ≤ j < m, V_{j+1} = V_j + log|·−x_j|, so with J_j := ∫V_jdν_j − ∫V_jdν_{j−1}
 ∫V_mdν_m = J_m + ∫V_mdν_{m−1} = J_m + ∫log|z−x_{m−1}|dν_{m−1} + ∫V_{m−1}dν_{m−1} = … = Σ_{j=1}^mJ_j + Σ_{j=0}^{m−1}∫log|z−x_j|dν_j,
since V_0 = 0. By (3.1), ∫log|z−x_j|dν_j ≤ log|y−x_j| + g_{G_j}(y,x_j) for j ≠ k; for j = k it is ≤ log D_*, because |z − x_k| ≤ diam K + 1 on ∂G_k. By the strong Markov property at the first hitting time of G_{j−1} ⊃ G_j,
 ν_j = ν_{j−1}|_{G_j} + ∫_{∂G_{j−1}∖G_j}ω_w^{G_j}dν_{j−1}(w), so J_j = ∫_{∂G_{j−1}∖G_j}(∫V_jdω_w^{G_j} − V_j(w))dν_{j−1}(w),
which is at most the j-th term of the last sum in (3.2). Subtract Σ_{j≠k}log|y − x_j| = V_m^{(k)}(y). ∎

**Robin constants.** For an admissible G and y ∉ G let γ(G) := lim_{z→y}(g_G(z,y) + log|z−y|). Then: (R1) G ⊂ G′ implies γ(G′) ≤ γ(G); (R2) γ(G) ≥ log dist(y,G); (R3) for a disc B̄(c,δ) with 3δ ≤ |y−c| ≤ D_*, γ = log((|y−c|²−δ²)/δ) ≤ L_+. (R1) and (R2) hold because Green functions increase with the domain, and D(y,dist(y,G)) ⊂ W.

**Lemma 4.** Let G be admissible, B̄(c,δ) ⊂ G with |c − y| ≤ D_*, |c − x| ≤ D_*, y ∉ G, |x − y| ≥ 3δ, dist(x,G) ≥ δ_1. Put G′ := G∪B̄(x,δ), p := ω_y^{G′}(∂B(x,δ)), γ := g_G(y,x). Then γ/L_+ ≤ p ≤ γ/L_−, and γ(G) − γ(G′) ≥ pγ/2.

*Proof.* If x and y lie in different components of ℂ^∖G, then γ = p = 0. Otherwise let W be the component of y and u := g_W(·,x). On ∂B(x,δ), u ≥ log(δ_1/δ) = L_−, since D(x,δ_1) ⊂ W, and u ≤ g_{ℂ^∖B̄(c,δ)}(·,x) = log(|δ²−(·−c)\overline{(x−c)}|/(δ|·−x|)) ≤ log(2D_*²/δ²) ≤ L_+. In the component of ℂ^∖G′ containing y, u is harmonic with boundary values 0 on ∂G, so L_−p ≤ u(y) = γ ≤ L_+p. Moreover g_G(·,y) − g_{G′}(·,y) is harmonic there (the poles at y cancel), with boundary values g_G(·,y) on ∂B(x,δ) and 0 on ∂G; so γ(G) − γ(G′) = ∫_{∂B(x,δ)}g_G(w,y)dω_y^{G′}(w) ≥ p·½g_G(x,y) by Harnack's inequality in D(x,3δ), which contains neither y nor points of G. ∎

---

## 4. Absorption by small discs around a net

**Lemma 5.** There are M ≥ 8, C_A ≥ 64, η_0 ∈ (0,1) and c_A ∈ (0,1), depending only on c_0 and B, with the following property. Let a ∈ Γ, 0 < R ≤ diam Γ/C_A, 0 < δ ≤ R, 0 < η ≤ η_0 with η log(2MR/δ) ≤ 1, and let P ⊂ ℂ be finite such that every disc D(w,3ρ) with w ∈ Γ, 2R ≤ |w − a| ≤ MR/2 and μ(D(w,ρ)) ≥ ημ(D(a,R)) contains a point of P. Suppose μ(D(w,δ)) < ημ(D(a,R)) for these w. Let F be the union of the discs B̄(p,δ), p ∈ P, R ≤ |p − a| ≤ MR. Then Brownian motion started at any point of D̄(a,R) hits F before it leaves D(a,M²R) with probability at least c_A.

*Proof.* M := max(16/c_0,8). By (U) there is z ∈ Γ with 4R ≤ c_0MR/4 ≤ |z−a| ≤ MR/4; so D(z,R) ⊂ {3R < |·−a| < MR/2}. With Γ_mid := Γ∩{2R ≤ |·−a| ≤ MR/2}, (D) gives μ(Γ_mid) ≥ μ(D(z,R)) ≥ c μ(D(a,R)); similarly μ(D(w,R/10)) ≥ c μ(D(a,R)) for w ∈ Γ_mid. (Radii stay ≤ diam Γ if C_A is large.) So if η_0 is small, ρ(w) := inf{ρ > 0: μ(D(w,ρ)) ≥ ημ(D(a,R))} satisfies δ ≤ ρ(w) ≤ R/10 for w ∈ Γ_mid. By left-continuity, μ(D(w,ρ(w))) ≤ ημ(D(a,R)) ≤ μ(D̄(w,ρ(w))), and μ(D̄(w,ρ(w))) ≤ μ(D(w,2ρ(w))) ≤ Bημ(D(a,R)).
*Net.* By Vitali's covering lemma there are finitely many (since ρ(w) ≥ δ) points w_1,…,w_N ∈ Γ_mid such that the discs D̄(w_i,8ρ_i), ρ_i := ρ(w_i), are disjoint and Γ_mid ⊂ ∪D(w_i,64ρ_i). Put D_i := D̄(w_i,ρ_i), α_i := μ(D_i), W := Σα_i. By (D), W ≥ B^{−6}μ(Γ_mid) ≥ cμ(D(a,R)), and α_i ≤ CηW. As μ(D(w_i,1.1ρ_i)) ≥ ημ(D(a,R)), there is p_i ∈ P∩D(w_i,3.3ρ_i). For i ≠ i′: |w_i−w_{i′}| ≥ 8(ρ_i+ρ_{i′}), so |p_i−p_{i′}| ≥ 4.7(ρ_i+ρ_{i′}) ≥ 2δ, and |u−v| ≤ |p_i−p_{i′}| + 4.3(ρ_i+ρ_{i′}) ≤ 2|p_i−p_{i′}| for u ∈ D_i, v ∈ D_{i′}. All p_i satisfy R ≤ |p_i−a| ≤ MR.
*Energy.* Let λ := Σ_i(α_i/W)m_δ^{(p_i)}, m_δ^{(p)} the uniform measure on |z−p| = δ. The mutual energy ∬log(1/|u−v|) of m_δ^{(p_i)} and m_δ^{(p_{i′})} is log(1/|p_i−p_{i′}|) (mean value property, |p_i−p_{i′}| ≥ 2δ), and it is log(1/δ) for i = i′. Since log(1/|p_i−p_{i′}|) ≤ log 2 + (α_iα_{i′})^{−1}∫_{D_i}∫_{D_{i′}}log(1/|u−v|)dμdμ, and log(1/|u−v|) = log(1/(2MR)) + log(2MR/|u−v|) with the last term ≥ 0 on D̄(a,MR),
 I(λ) ≤ log(1/(2MR)) + log 2 + W^{−2}∬_{|u−a|,|v−a|≤MR}log(2MR/|u−v|)dμdμ + (max_iα_i/W)log(2MR/δ).
By F5, ∫log(2MR/|u−v|)dμ(v) ≤ ∫_0^{2MR}μ(D(u,ρ))dρ/ρ ≤ Cμ(D(u,2MR)) ≤ Cμ(D(a,R)) for u ∈ Γ, |u−a| ≤ MR, so the double integral is ≤ Cμ(D(a,R))² ≤ CW². With α_i ≤ CηW and η log(2MR/δ) ≤ 1, I(λ) ≤ log(1/R) + C. Hence cap F ≥ e^{−I(λ)} ≥ c_2R.
*Hitting.* Let λ_F be the equilibrium measure of F and u_F(w) := ∫log(2M²R/|w−z|)dλ_F(z). By Frostman's theorem u_F ≤ U := log(2M²R/cap F) ≤ C, with equality on F (F is regular). On |w−a| = M²R, u_F ≤ log 4 (M ≥ 2), and for |w−a| ≤ R, u_F(w) ≥ log M. Since cap F ≤ 2MR, U ≥ log M > log 4, and the function (u_F − log 4)/(U − log 4) is harmonic in D(a,M²R)∖F and at most the boundary values of w ↦ P_w(F is hit before D(a,M²R) is left). So this probability is ≥ (log M − log 4)/(U − log 4) ≥ c_A for |w−a| ≤ R. ∎

---

## 5. The smoothed deficit is polylogarithmic

**Proposition 6.** There is C such that H ≤ C(log n)^C for all n ≥ n_0 and all sequences as in Theorem A.

*Proof.* **Step 0 (reduction to points).** Let 1 ≤ t ≤ n and dist(z,Γ) ≤ δ_1. By F4 and (S2), at most one node x_i, i < t, has distance < 3δ from the circle |y − z| = δ_1. We claim that there is Φ with

 M_t − V_t^{(k)}(y) ≤ Φ whenever dist(y,Γ) ≤ 2δ_1, k ∈ {∅}∪{0,…,t−1}, and |y − x_i| ≥ 3δ for all i < t, i ≠ k, (5.1)

where Φ := C + C(log n)^C√H′ + (1+H)/16. Given (5.1), let |y − z| = δ_1. If |y − x_i| ≥ 3δ for all i < t, then h_t(y) = M_t + tg(y) − V_t(y) ≤ Φ + 1. Otherwise let x_k be the node with |y − x_k| < 3δ; then h_t(y) ≤ Φ + 1 + log(1/|y − x_k|). An arc of the circle |y − z| = δ_1 inside D(x_k,s), s ≤ δ_1, has diameter ≤ 2s, hence length ≤ πs, so the mean over the circle of log(1/|y − x_k|)·1{|y − x_k| < 3δ} is at most (3δ/(2δ_1))(1 + log(1/(3δ))) ≤ 1 by (S6). So h_t * m_{δ_1}(z) ≤ Φ + 2, and by Lemma 1(a), H ≤ Φ + 2. (5.2)

We prove (5.1). Write m := t and let y, k be as in (5.1). If |y − x_m| ≤ 6δ, then V_m^{(k)}(y) ≥ V_m(y) ≥ M_m − log(2/τ) by Lemma 1(d) (if k ≠ ∅, −log|y−x_k| ≥ 0 when |y − x_k| < 3δ; otherwise |y−x_k| ≤ D_* costs at most log D_*), and (5.1) holds. So let |y − x_m| > 6δ. Fix a ∈ Γ with |y − a| ≤ 2δ_1.

**Step 1 (the sets).** For i ≥ 0 let q_i := 2^i, 𝔅_i := {j ≥ 0: m − 2q_i ≤ j < m − q_i} and 𝔅_{−1} := {m−1}; at most log_2n + 2 of these blocks are not empty. Let ℓ_i := inf{r > 0: q_iμ(D(a,r)) ≥ H′} (∞ if there is no such r). ℓ_i is nonincreasing in i, and by F3, (S4) and H′ ≥ log n ≥ 1,
 ℓ_i ≥ min(½,(nC_μ)^{−1/b}) ≥ 20(n+2)δ_1. (5.3)
Let S ≥ 2 be an integer, chosen in Step 5. Block i ≥ 0 is *screened* if 2^{S+1}ℓ_i ≤ D_1 := diam Γ/C_A (C_A, M, η_0, c_A from Lemma 5); the screened blocks are those with i ≥ i_1 for some i_1. For screened i choose ρ_i ∈ [2^Sℓ_i, 2^{S+1}ℓ_i] such that no node x_l, 0 ≤ l ≤ n, satisfies ||x_l − y| − ρ_i| ≤ 6δ_1; the excluded set has length ≤ 12(n+1)δ_1 < ℓ_i. Let ρ̃_i := min{ρ_{i′}: i_1 ≤ i′ ≤ i}; then 2^Sℓ_i ≤ ρ̃_i ≤ 2^{S+1}ℓ_i, and no node satisfies ||x_l − y| − ρ̃_i| ≤ 6δ_1. Put Z_i := {z: dist(z,Γ∖D(y,ρ̃_i)) ≤ 3δ_1} for screened i and Z_i := ∅ otherwise (also for i = −1). So Z_i grows with i. Since Z_i ⊂ {|z − y| ≥ ρ̃_i − 3δ_1}, for every node x_l (0 ≤ l ≤ n) and screened i:

 either |x_l − y| > ρ̃_i + 6δ_1 and D(x_l,3δ_1) ⊂ Z_i, or |x_l − y| < ρ̃_i − 6δ_1 and dist(x_l,Z_i) ≥ 3δ_1. (5.4)

For j ∈ 𝔅_i put Z(j) := Z_i; Z(m) := ∅. Let G_m := B̄(x_m,δ) and G_j := Z(j) ∪ ∪{B̄(x_l,δ): j < l ≤ m, l ≠ k} for 0 ≤ j < m. The index j < m is *near* if x_j ∉ Z(j), and *far* otherwise. In unscreened blocks every index is near.
- (P1) G_m ⊂ G_{m−1} ⊂ … ⊂ G_0 are admissible, contained in {dist(·,K) ≤ 4δ_1}, and dist(y,G_0) ≥ 2δ; in particular y ∉ G_0. Indeed |y − x_l| ≥ 3δ for l < m, l ≠ k by (5.1), |y − x_m| > 6δ, and dist(y,Z_i) ≥ ρ̃_i − 3δ_1 ≥ ℓ_i − 3δ_1 > 2δ.
- (P2) No node lies on any ∂G_j. If j is far, x_j is interior to G_j. If j is near, dist(x_j,G_j) ≥ δ_1. This follows from (5.4), and because two nodes have distance ≥ 200δ_1 (S2).
- (P3) G_{j−1} = G_j ∪ Z(j−1) ∪ B̄(x_j,δ) for 1 ≤ j < m, j ≠ k (for far j the disc is contained in Z(j)), G_{k−1} = G_k ∪ Z(k−1), and G_{m−1} = G_m.
- (P4) For 1 ≤ j ≤ m: V_j ≤ M_j + 1 on G_{j−1} (F2, (S1)); V_j ≥ M_j − log(2/τ) on ∂B(x_j,δ) (Lemma 1(d)); V_j ≥ M_j − H on ∂Z_i for every screened i. For the last claim: by (5.4) every node has distance ≥ 3δ_1 from ∂Z_i, so h_j ≤ H there by Lemma 1(b).

**Step 2 (costs).** We apply Lemma 3. For far j the cost g_{G_j}(y,x_j) is 0. For near j ≠ k put γ_j := g_{G_j}(y,x_j) and p_j := ω_y^{G_j∪B̄(x_j,δ)}(∂B(x_j,δ)). By (P3), (P4) the j-th term of the last sum in (3.2) is at most ν_{j−1}(∂B(x_j,δ))(1 + log(2/τ)) (only for near j ≠ k, j ≤ m−1) plus ν_{j−1}(∂Z(j−1)∖G_j)(1 + H). A Brownian path from y that hits G_{j−1} first on ∂B(x_j,δ) also hits G_j∪B̄(x_j,δ) first there; so ν_{j−1}(∂B(x_j,δ)) ≤ p_j. The set ∂Z(j−1)∖G_j is not empty only if j = j_i := m − q_i ≥ 1 for a screened i, and then
 ν_{j−1}(∂Z(j−1)∖G_j) ≤ ϑ_i := P_y(Brownian motion hits Z_i before 𝒢_i), where 𝒢_i := G_{j_i}∪B̄(x_{j_i},δ) if j_i ≠ k and 𝒢_i := G_k if j_i = k:
 a path that hits G_{j−1} first at a point of ∂Z(j−1)∖G_j has hit neither G_j nor, if j ≠ k, the disc B̄(x_j,δ) ⊂ G_{j−1} before.
With M_m − ∫V_mdν_m ≤ log(2/τ) (P4), Lemma 3 gives

 M_m − V_m^{(k)}(y) ≤ C + Σ_{near j≠k}γ_j + (1+log(2/τ))Σ_{near j≠k, 1≤j<m}p_j + (1+H)Σ_iϑ_i. (5.5)

**Step 3 (the sum of squares).** For near j ≠ k, 1 ≤ j < m, Lemma 4 with G = G_j, x = x_j, c = x_m gives γ_j/L_+ ≤ p_j ≤ γ_j/L_−, and with (R1) and (P3), γ(G_j) − γ(G_{j−1}) ≥ p_jγ_j/2. Summing (all differences γ(G_j) − γ(G_{j−1}) are ≥ 0 by (R1)), with (R2), (R3) (3δ ≤ |y − x_m| ≤ D_*) and dist(y,G_0) ≥ 2δ,
 Σ_{near j≠k, 1≤j<m}p_jγ_j/2 ≤ γ(G_{m−1}) − γ(G_0) ≤ L_+ + log(1/(2δ)) ≤ 2L_+.
So Σγ_j² ≤ 4L_+² over these j; and γ_0 ≤ L_+ if 0 is near (the bound u ≤ L_+ on ∂B(x_0,δ) in the proof of Lemma 4). Let N be the number of near j < m. Then Σ_{near j≠k}γ_j ≤ √(5N)L_+, and Σp_j ≤ Σγ_j/L_−. By (S5), (5.5) becomes

 M_m − V_m^{(k)}(y) ≤ C + 2√(5N)L_+ + (1+H)Σ_iϑ_i. (5.6)

**Step 4 (the number of near nodes).** *Unscreened blocks.* If block i ≥ 0 is unscreened, r := 2^{−S−2}D_1 < ℓ_i/2, so q_iμ(D(a,r)) < H′. By (D), μ(D(a,r)) ≥ B^{−S−C}, because S + C doublings of r give a radius > diam Γ. So q_i ≤ CB^SH′, and all unscreened blocks together have at most 1 + Σq_i ≤ CB^SH′ indices.
*Screened blocks.* If j ∈ 𝔅_i is near, |x_j − y| < ρ̃_i ≤ 2^{S+1}ℓ_i. 𝔅_i is a window of length ≤ q_i. Lemma 2 with 0.9r = 2^{S+1}ℓ_i, (D) and μ(D(a,ℓ_i/2)) ≤ H′/q_i give at most
 q_iμ(D(y,2.4·2^{S+1}ℓ_i)) + 3H ≤ q_iμ(D(a,2^{S+3}ℓ_i)) + 3H ≤ B^{S+4}q_iμ(D(a,ℓ_i/2)) + 3H ≤ (B^{S+4}+3)H′
near indices in 𝔅_i (the radii are ≤ 2^{S+3}ℓ_i ≤ 4D_1 ≤ diam Γ). Hence

 N ≤ CB^S(log n)H′. (5.7)

**Step 5 (the escape probabilities).** Let i be screened with j_i = m − q_i ≥ 1, I := [m − q_i, m), P := {x_l: l ∈ I, l ≠ k} and 𝒢 := 𝒢_i. By definition 𝒢 contains all discs B̄(p,δ), p ∈ P (those with index > j_i are in G_{j_i}, and that of x_{j_i} is in 𝒢_i if j_i ≠ k). Let s_0 ≥ 1 be the smallest integer with 2^{βs_0} ≥ C_4L_+, C_4 := 40C_β(1 + 1/η_0), and for s ≥ 0
 R_s := M^{2s}2^{s_0}ℓ_i, s* := max{s: M²R_{s−1} ≤ 2^{S−1}ℓ_i} (s* := 0 if M²R_0 > 2^{S−1}ℓ_i).
So R_s ≤ 2^{S−1}ℓ_i ≤ D_1 = diam Γ/C_A for s < s*. We apply Lemma 5 for 0 ≤ s < s* with R := R_s and η := (3H+2)/(q_iμ(D(a,R_s))).
- *η is small.* As 2ℓ_i > ℓ_i, q_iμ(D(a,2ℓ_i)) ≥ H′. By F5, q_iμ(D(a,R_s)) ≥ q_iμ(D(a,2^{s_0}ℓ_i)) ≥ C_β^{−1}2^{β(s_0−1)}H′, and (3H+2)/H′ ≤ 5; so η ≤ 10C_β2^{−βs_0} ≤ 1/(4(1+1/η_0)L_+) ≤ η_0. Since log(2MR_s/δ) ≤ 2L_+ for n ≥ n_0 (increase n_0), η log(2MR_s/δ) ≤ 1.
- *The net.* Let w ∈ Γ with 2R_s ≤ |w − a| ≤ MR_s/2 and μ(D(w,ρ)) ≥ ημ(D(a,R_s)), that is, q_iμ(D(w,ρ)) ≥ 3H + 2. By F3 and (S3), q_iμ(D(w,40δ_1)) ≤ 1, so ρ > 40δ_1. Lemma 2 with the window I and r = ρ/0.9 gives at least q_iμ(D(w,ρ)) − 3H ≥ 2 indices l ∈ I with x_l ∈ D(w,2.1ρ/0.9) ⊂ D(w,3ρ). At least one of them is ≠ k, so D(w,3ρ) contains a point of P. Also q_iμ(D(w,δ)) ≤ 1 < 3H + 2.
So, by Lemma 5, from every point of D̄(a,R_s) Brownian motion hits 𝒢 before it leaves D(a,R_{s+1}) with probability ≥ c_A. Since y ∈ D̄(a,R_0) by (5.3), the strong Markov property at the exit times of D(a,R_1), …, D(a,R_{s*}) gives: Brownian motion from y leaves D(a,R_{s*}) without having hit 𝒢 with probability ≤ (1−c_A)^{s*}. To hit Z_i it has to leave D(y,ρ̃_i−3δ_1), and D(y,ρ̃_i−3δ_1) ⊃ D(a,2^{S−1}ℓ_i) ⊃ D(a,R_{s*}), because ρ̃_i − 3δ_1 ≥ 2^Sℓ_i − 3δ_1 ≥ 2^{S−1}ℓ_i + 2δ_1 by (5.3). So ϑ_i ≤ (1−c_A)^{s*}, and s* ≥ (S − 1 − s_0)/(2log_2M) − 1.
Now choose S := s_0 + 2 + ⌈C_5log_2(log n + 2)⌉ with C_5 = C_5(M,c_A) so large that (log_2n + 2)(1−c_A)^{s*} ≤ 1/16. Then Σ_iϑ_i ≤ 1/16. S and s_0 depend only on n and K, not on H. Since 2^{βs_0} ≤ 2^βC_4L_+ and L_+ ≤ C log n,

 B^S ≤ C(log n)^C. (5.8)

**Step 6 (conclusion).** By (5.6), (5.7), (5.8) and Step 5, M_m − V_m^{(k)}(y) ≤ C + C(log n)^C√H′ + (1+H)/16; this is (5.1). With (5.2), (15/16)H ≤ C + C(log n)^C√(H + log n). So H ≤ C(log n)^C. ∎

*Remark (what the bootstrap uses).* The deficit H at time ≤ n enters the bound for itself only through the window law (Lemma 2), in the form of the scale ℓ_i, and through the price 1 + H for adding the far part of Γ, multiplied by an escape probability. Both are harmless: the count of near nodes grows like H, but it enters under a square root, because by Lemma 4 the squares of the costs γ_j have the bounded sum 5L_+² = O(log²n), whatever the nodes are.

---

## 6. Proof of Theorem A

Let first 2 ≤ n < n_0. By F4, |w_n′(x_k)| ≥ Δ_n^{n−1} ≥ c, and |w_n(z)| ≥ n^{−κn} ≥ c for z as in claim 1, while ‖w_n‖_K ≤ D_*^n ≤ C. So claims 1 and 2 hold with a constant; claim 3 holds because |L_{k,n}| ≤ (D_*/Δ_n)^{n−1} on K; and claim 4 is trivial, since all counts are ≤ n. Let now n ≥ n_0, and let H be as in Section 1; by Proposition 6, H ≤ C(log n)^C. Since κ_1 ≥ κ + 1, 9δ_1 ≤ n^{−κ}.
1. If |z − x_j| ≥ n^{−κ} ≥ 2δ_1 for all j < n, Lemma 1(b) with t = n gives |w_n(z)| ≥ ‖w_n‖_Ke^{ng(z)−H} ≥ ‖w_n‖_Ke^{−H}.
2. Lemma 1(c) with t = n.
3. Let k < n, z ∈ K and r := n^{−1/b}. If |z − x_k| ≥ r, then |w_n(z)/(z − x_k)| ≤ n^{1/b}‖w_n‖_K. If |z − x_k| < r, the maximum principle in D(x_k,r) and F1, F2 give |w_n(z)/(z−x_k)| ≤ r^{−1}max_{|ζ−x_k|=r}|w_n(ζ)| ≤ n^{1/b}e^{A}‖w_n‖_K. Hence ‖L_{k,n}‖_K ≤ e^An^{1/b}‖w_n‖_K/|w_n′(x_k)| ≤ e^{A+H}n^{1/b}, and Λ_n ≤ Σ_{k<n}‖L_{k,n}‖_K ≤ e^{A+H}n^{1+1/b}.
4. Lemma 2 with r/0.9 in place of r (≥ 10δ_1): N(r) ≤ (t−s)μ(D(z,2.1r/0.9)) + 3H ≤ (t−s)μ(D(z,3r)) + 3H, and N(3r) ≥ N(2.1r/0.9) ≥ (t−s)μ(D(z,r)) − 3H.
Enlarge C once more. ∎

---

## 7. Proof of Corollary B

Let Γ be a Jordan polygon with vertices c_1, …, c_p, and K a compact set with outer boundary Γ; Ω is the unbounded domain with boundary Γ.
*(U)* For a ∈ Γ, |·−a| takes on the connected set Γ all values between 0 and max_Γ|·−a| ≥ ½diam Γ. So for 0 < r ≤ diam Γ there is z ∈ Γ with |z − a| = r/2: (U) holds with c_0 = 1/2.
*(D)* Let φ: {|w| > 1} → Ω be the conformal map with φ(∞) = ∞; it extends to a homeomorphism of the boundaries. By the Schwarz–Christoffel formula for exterior maps (T. A. Driscoll, L. N. Trefethen, *Schwarz–Christoffel Mapping*, Cambridge Univ. Press 2002, chapter on exterior maps), φ′(w) = A_0∏_{l=1}^p(1 − w_l/w)^{α_l−1}, where c_l = φ(w_l), |w_l| = 1, and α_lπ ∈ (0,2π) is the angle of Ω at c_l. So |φ′(w)| ≍ ∏_l|w − w_l|^{α_l−1} on |w| = 1, and integration near w_l gives |φ(w) − c_l| ≍ |w − w_l|^{α_l}. μ is the image under φ of the normalized arc length of |w| = 1. Hence its density with respect to arc length on Γ satisfies

 dμ/ds(z) ≍ ∏_{l=1}^p|z − c_l|^{e_l}, e_l := 1/α_l − 1 > −1. (7.1)

A measure on a polygon with a density of this form is doubling. Let d_0 be the least distance between two vertices, and let a ∈ Γ, 0 < r ≤ diam Γ. If r ≥ c d_0 (c small), then μ(D(a,r)) ≥ inf_{a′∈Γ}μ(D(a′,cd_0)) > 0 (compactness, μ has full support), and μ(D(a,2r)) ≤ 1. Let r < cd_0. Let c_l be a vertex nearest to a, d := |a − c_l|. If r ≤ d/4, the density (7.1) varies on Γ∩D(a,2r) by at most a constant factor, and the length of Γ∩D(a,ρ) is ≍ ρ for ρ ≤ 2r; so μ(D(a,2r)) ≤ Cμ(D(a,r)). If r > d/4, then D(a,2r) ⊂ D(c_l,6r), and (7.1) gives μ(D(c_l,6r)) ≤ C∫_0^{6r}s^{e_l}ds ≤ Cr^{1+e_l}, since the other vertices are at distance ≥ d_0/2. On the other side, Γ∩D(a,r) has length ≥ r, and its part in D(c_l,εr) has length ≤ Cεr; with ε small, a part of length ≥ r/2 has distance between εr and 5r from c_l, so μ(D(a,r)) ≥ cr^{1+e_l}. So (D) holds with a constant depending on Γ. ∎

For the boundary of the square, all α_l = 3/2 and e_l = −1/3: the equilibrium density is ≍ (distance to the nearest corner)^{−1/3}.

---

## 8. Checks and edge cases

1. *Which statements are uniform.* All constants depend only on K, τ and κ, not on the sequence or on x_0.
2. *τ < 1.* The proof uses the τ-Leja property only in Lemma 1(d) and F4. The nodes have to lie on Γ, because Lemma 1(a) uses that the smoothed discrepancy σ_t * m_{δ_1} is supported near Γ. For τ = 1 this holds automatically for j ≥ 1.
3. *Harmonic measures.* All sets G_j are compact and nonpolar, so Brownian motion from y ∉ G_j hits G_j almost surely, also when y lies in a bounded component of ℂ∖G_j. Then g_{G_j}(y,∞) = 0 in (3.1), which only makes the cost larger; (3.2) was derived without this term.
4. *The dropped term.* In Lemma 3 the term −g_{G_j}(y,∞) ≤ 0 is dropped. For the first few steps it is large, of size about log(1/δ); it is the gain of [AN] in a different form. The proof does not need it, because Σγ_j² is bounded.
5. *The first block.* For j = m − 1 only B̄(x_m,δ) is in G_{m−1}. The steps of unscreened blocks have no Z-set; they are few (Step 4).
6. *Consistency with known results.* On the circle and smooth curves the known bounds are polynomial, so Theorem A is weaker there. It is new for sets with corners. Totik's subexponential theorem and exp(C√n log n) are consistent with it.
7. *Numerics.* `code_A/leja_square.py` (one run, n ≤ 1000, square, τ = 1, two starting points): max_k log(‖w_n‖/|w_n′(x_k)|) ≤ 1.4, M_n ≤ 4.9. This suggests polynomial growth, which Theorem A does not prove.

---

## 9. Bearing on the question, and what stays open

The sheet asks for polynomial growth of Λ_n for uniformly perfect K ⊂ ℂ and for a substitute for the Key Lemma. For sets with doubling equilibrium measure, in particular for all K with a Jordan polygon as outer boundary, Theorem A gives |w_n′(x_k)| ≥ ‖w_n‖ exp(−C(log n)^C) and Λ_n ≤ exp(C(log n)^C). On the sheet, "nor is a bound Λ_n ≤ exp(C log^C n) known" can be restricted to general K. The substitute for the Key Lemma is Lemma 3 with Lemma 4: a reference is the harmonic measure of the discs around all later nodes, and the bookkeeping of the costs is the decrease of a Robin constant.
**Open:**
- *Polynomial growth on the square.* The loss is in Step 4 and in √(5N)L_+: the near nodes at the finest scale ℓ_i are counted only up to a polylogarithmic factor, and their costs are summed with the Cauchy–Schwarz inequality. For O(log n) one needs costs O(1) per dyadic block. With the local law of Theorem A.4 the two-reference argument of [AN] (see `leja-complex-3`, NOTE, item 6) could be tried again on the square; its costs would then be polylogarithmic, unless the error of the local law is improved to O(1) at the scale of the references.
- *Sets without doubling* (narrow inlets, comb-like uniformly perfect sets). Doubling is used in Step 4 and in Lemma 5. In an inlet the discs of the last nodes do not absorb Brownian motion, and the harmonic measure seen from the end of the inlet is spread over a large part of Γ.
- The exponent (it depends on K through B and c_0), nodes inside the hull for τ < 1, and starting points inside the hull (for τ = 1 this is probably a technical matter; not worked out).

---

## 10. Literature

- *Known for these sets.* Subexponential growth: R. Taylor, V. Totik, IMA J. Numer. Anal. 30 (2010), 462–486 (piecewise C² outer boundaries); V. V. Andrievskii, arXiv:1612.00519 (well separated, equidistributed points on quasiconformal arcs); V. Totik, J. Approx. Theory 287 (2023), 105863 (all K of positive capacity, no rate). exp(C√n log n) for all uniformly perfect K: this project. C. Pouchol, arXiv:2607.01836 (real line).
- *Searches* on 22 December 2026: one web search (Leja points, polygon, square, corner, quasicircle), in addition to the literature sweep recorded on the sheet. No bound better than subexponential for sets with corners was found.
- *Verdict.* Theorem A and Corollary B: NEW AS FAR AS WE CAN TELL.
- *Credit.* The switching of references is from [AN]. The idea of a reference that is a harmonic measure of discs around later nodes is in the remark of the blind reader of `leja-complex-3` and in `reverse_audit_3.md` (N162, idea (2)). New here: the bound Σγ_j² = O(log²n) from the Robin constant (Lemma 4), the window law from the smoothed deficit (Lemma 2), and the self-improving inequality of Proposition 6.

---

## 11. Where an auditor should attack

1. Lemma 3: the telescoping with V_{j+1} integrated against ν_j, and the strong Markov step for nested sets.
2. Lemma 4: the direction of both inequalities for p, and Harnack in D(x,3δ).
3. Lemma 5: the net from Vitali's lemma with radii depending on the point, the energy estimate with weights α_i ≤ CηW, and the comparison function in the last step.
4. Step 1 of Proposition 6: (5.4) and (P4), i.e. that V_j ≥ M_j − H on ∂Z_i for *all* j ≤ m, including nodes with index < j that are near y.
5. Step 5: the choice of η, the use of the window I = [m−q_i,m) and of at least two nodes (one may be x_k), and that the discs of all these nodes are in 𝒢.
6. The logic of the bootstrap: S and s_0 do not depend on H; ℓ_i does, and this is harmless.

---

## 12. Proposed sheet text (LaTeX)

```latex
\item \textbf{Sets with doubling equilibrium measure, in particular polygons.} \emph{Let the outer boundary $\Gamma$ of $K$ be uniformly perfect, let the equilibrium measure $\mu$ be doubling on $\Gamma$, and let $x_j\in\Gamma$ for all $j\ge0$ (automatic for $\tau=1$ and $j\ge1$). Then there is $C=C(K,\tau)$ with}
\[
|w_n'(x_k)|\ge\|w_n\|_K\exp(-C\log^Cn)\quad(k<n),\qquad\Lambda_n\le\exp(C\log^Cn)\qquad(n\ge2),
\]
\emph{and for all $0\le s<t\le n$, $z\in\mathbb C$ and $r\ge n^{-\kappa}$ the number of $x_i\in D(z,r)$ with $s\le i<t$ is at most $(t-s)\mu(D(z,3r))+C\log^Cn$ and the number of $x_i\in D(z,3r)$ is at least $(t-s)\mu(D(z,r))-C\log^Cn$ ($C$ depends also on $\kappa$).} This applies whenever $\Gamma$ is a Jordan polygon, for instance to the boundary of a square and to the closed square; before, only $\exp(C\sqrt n\log n)$ was known there.
```

*Proof in brief.* Let $H$ be the maximum over $t\le n$ and over discs of radius $n^{-C}$ of the mean of $\log\|w_t\|_K+tg-\log|w_t|$. A subharmonicity argument bounds $\log(\|w_n\|/|w_n'(x_k)|)$ by $H$, and the potentials of the discrepancy of any window of nodes are bounded by $2H$, which gives a local law with error $O(H)$. To bound $\log|w_m(y)|$ from below one goes down in the index, as in \cite{AN}, but the reference is the harmonic measure, seen from $y$, of the small discs around all later nodes. The costs $\gamma_j$ satisfy $\sum\gamma_j^2=O(\log^2n)$, because each of them lowers a Robin constant that can fall only by $O(\log n)$. By the local law and the doubling property, the last $q$ nodes screen $y$ from all but $\le H\log^Cn$ of the preceding $q$ nodes, up to an escape probability that is a negative power of $\log n$. So $H\le\frac1{16}H+C\log^Cn\,\sqrt{H+\log n}+C$, and $H\le C\log^Cn$.

---

## Errata after the audit (added by the recorder, 10:55 PT, 22 December 2026; the text above is unchanged)

Both checks (`audit_hostile_A.md`, `blind_reconstruction_A.md`) confirm Theorem A and Corollary B for all n ≥ 3. The proof needs no correction.
- **E0 (Theorem A, Corollary B, Section 6; found by the blind reader).** Read "for all n ≥ 3" for "for all n ≥ 2", or replace C(log n)^C by C(log(n+1))^C. For n = 2 the statement is false as written: log 2 < 1, so C(log 2)^C ≤ 1.004 for every C ≥ 1 and E_2 < 2.74. For example K = [−1,1], τ = 1, x_0 = 0 has Λ_2 = 3, and claim 2 fails for n = 2 on every large square. In Section 6 read "3 ≤ n < n_0".
- **E1 (Section 4, "Hitting").** Read "u_F ≤ log 4 (M ≥ 8)" for "(M ≥ 2)", because the discs of F reach the distance MR + δ from a.
- **E2 (Section 7).** "Exterior maps" is Section 4.4 of the book of Driscoll and Trefethen. The formula is not needed: by the reflection principle (φ − c_l)^{1/α_l} is analytic and injective near w_l, and this gives (7.1).
- **E3 (Section 7, case r > d/4).** The constant c in r < cd_0 depends on Γ and is so small that D(c_l,6r) meets only the two sides at c_l.
- **E4 (Section 12).** "over circles of radius n^{−C}" for "over discs of radius n^{−C}"; the smoothed potential of the discrepancy of a window has *oscillation* at most 2H, not absolute value.
- **Sheet.** Section 12 was not used. The sheet has the statement with n ≥ 3 and the proof of `blind_reconstruction_A.md`, which is shorter: it compares each dyadic block of indices with the block after it and does not need the sets Z_i.
