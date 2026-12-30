Curated by Paata Ivanisvili

# N162 (criterion with a Markov process, constructor B, fourth report): blind reconstruction

Started: Wed Dec 30 02:49:13 AM PST 2026. Finished: Wed Dec 30 02:55:43 AM PST 2026. **Claims 1 and 2 PROVED, level 1, statements unchanged.**
Input: `blind_inputs/n162_B4_blind_statements.md`, md5 8516593cbe28637ddf4213dffa8ce1b7, and my own report `n162_B3_blind_reconstruction.md` ("[B3]"). No other file of the project on N162 was opened.

| Claim | Verdict |
|---|---|
| 1 (criterion) | PROVED (Section A), level 1 |
| 2 (C^{1,a} Jordan curves) | PROVED (Section B), level 1 |
| weaker criterion | Theorem C (Section C1), PROVED; examples in C2 |
| limits of (S_e) | Proposition and example in C3: (S_e) fails for some connected Γ, for every e > 0 |

## A. Claim 1: PROVED (level 1)
Let g_K(z) ≤ H dist(z,K)^β, let Γ have (S_e), n ≥ 2, 0 ≤ k < n. T_R := hitting time of a finite set R ⊂ Γ, T_R < ∞ a.s.

**A0. Reductions** ([B3], C0; valid for every compact K with Hölder g_K). |x_i−x_j| ≥ δ := c_0n^{−1/β} for i < j ≤ n. The bound for Λ_n follows from the second inequality, and this one from D(n,x_n) ≤ C log n, where z_0 := x_k, 𝒩 := {x_j: k < j ≤ n} and
D(m,y) := Σ_{j<m, j≠k} log(|y−x_j|/|z_0−x_j|), k < m ≤ n, y ∈ {x_j : m ≤ j ≤ n}; D(k+1,y) = log|w_k(y)/w_k(x_k)| ≤ log(1/τ).

**A1. Three estimates.** Let R ⊂ 𝒩 be nonempty, Z_0 = z_0, Y := Z_{T_R}, X ∈ 𝒩∖R, r := |X−z_0|, ρ := dist(X,R), p := P(T_X < T_R), t_0 := dist(z_0,R).
(1) E[log⁺(|Y−X|/r); T_R < T_X] ≤ 1/e. *Proof.* (S_e) with S = T_R∧T_X (the value at T_X is 0): E[|Y−X|^e; T_R < T_X] ≤ r^e; and log⁺u ≤ u^e/e.
(2) p·log(1+r/t_0) ≤ C_e. *Proof.* Let Y_0 ∈ R, |Y_0−z_0| = t_0 < r. (S_e) for the point Y_0 and S = T_X∧T_R ≤ T_{Y_0}: p|X−Y_0|^e ≤ t_0^e, so p ≤ min(1,(t_0/(r−t_0))^e).
(3) **If ρ ≤ λ_0r, λ_0 := exp(−(1+log 2)/e), then E log|Y−X| ≤ log r.** *Proof.* Let Y_1 ∈ R, |Y_1−X| = ρ. By (S_e) for Y_1, started at X, S = T_R ≤ T_{Y_1}: E_X|Y−Y_1|^e ≤ ρ^e, so E_X|Y−X|^e ≤ 2ρ^e. By the strong Markov property at T_X and Jensen's inequality
E[log(|Y−X|/r); T_X < T_R] ≤ (p/e)log(2(ρ/r)^e) = p((log 2)/e − log(r/ρ)),
and by (1)'s inequality E[|Y−X|^e;T_R<T_X] ≤ r^e and Jensen on the event {T_R < T_X} of probability 1−p:
E[log(|Y−X|/r); T_R < T_X] ≤ ((1−p)/e)log(1/(1−p)) ≤ p/e.
The sum is ≤ p((1+log 2)/e − log(r/ρ)) ≤ 0. ∎

**A2. The scheme.** R_n := {x_n}. For m = n−1,…,k+1 and X = x_m: R_m := R_{m+1} if dist(X,R_{m+1}) ≤ λ_0|X−z_0|, and R_m := R_{m+1}∪{X} otherwise. Let Y_m := Z_{T_{R_m}}, 𝓔_m := E D(m,Y_m).
*X not added:* D(m+1,y) = D(m,y)+log|y−X|−log r and (3) give 𝓔_{m+1} ≤ 𝓔_m.
*X added:* let Y = Y_{m+1}. On {T_R < T_X} (R = R_{m+1}): Y_m = Y, D(m+1,Y) = D(m,Y_m)+log(|Y−X|/r). On {T_X < T_R}: Y_m = X, and the Leja property of x_m, log|w_m(X)| ≥ log|w_m(Y)|−log(1/τ), means D(m,Y) ≤ D(m,X)+log(r/|Y−z_0|)+log(1/τ); so D(m+1,Y) ≤ D(m,Y_m)+log(|Y−X|/|Y−z_0|)+log(1/τ), where |Y−X|/|Y−z_0| ≤ 1+r/t_0. By (1), (2): 𝓔_{m+1} ≤ 𝓔_m+1/e+C_e+log(1/τ).
*Number of added points.* Two added points in {2^i ≤ |·−z_0| < 2^{i+1}} have distance > λ_02^i. So there are ≤ C(e) for each i and, by the separation, ≤ C log n in total.
Hence D(n,x_n) = 𝓔_n ≤ 𝓔_{k+1}+C log n ≤ C' log n. ∎

## B. Claim 2: PROVED (level 1)
**B0. Setting.** Γ = ∂Ω is a disjoint union of Jordan curves Γ_1,…,Γ_N ∈ C^{1,a}; their interiors D_i are disjoint, Ω = ℂ∖∪D̄_i. ds = arclength; γ_i: arclength parametrization of Γ_i, γ_i' ∈ C^a, |s−t| = distance along Γ_i ≍ |γ_i(s)−γ_i(t)|. **Fix β with 1 < β < 1+a.** f_X := log|·−X|. PV∫ means the limit h → 0 of the integrals over {|s−t| > h}.

**B1. Trace of the Brownian motion.** For U ∈ {Ω,D_1,…,D_N} let P_U(ζ,w) be the density of harmonic measure, and for z ≠ w in Γ k_1(z,w) := Σ_U ∂_{n_z}P_U(z,w) (inner normals; sum over the two components at z).
(K1) k_1 is symmetric, k_1 ≥ c > 0, and k_1(z,w) = (2/(π|z−w|²))(1+O(|z−w|^a)) for z, w on one Γ_i.
(K2) For bounded φ that is C^{1,a'} near z (or has integrable singularities elsewhere): A_1φ(z) := Σ_±∂_nHφ(z) = PV∫(φ(w)−φ(z))k_1(z,w)ds(w), Hφ = bounded harmonic extension to ℂ∖Γ.
(K3) A_1f_X(z) = −∂_ng_Ω(z) ≤ −c_0 < 0 for all z ≠ X in Γ.
*Proof.* k_U = (1/2π)∂_{n_z}∂_{n_w}G_U is symmetric. By Kellogg–Warschawski the Riemann map Φ: D_i → 𝔻 is C^{1,a} up to the boundary with Φ' ≠ 0, and k_{D_i}(z,w) = |Φ'(z)Φ'(w)|/(π|Φ(z)−Φ(w)|²) (on the circle the inner normal derivative of the Poisson kernel is 1/(π|z−w|²)). The same for the exterior map of Γ_i; and k_Ω differs from the kernel of the exterior of Γ_i on Γ_i×Γ_i by a bounded function (the paths that hit another Γ_j first). This is (K1); the lower bound is Hopf's lemma and compactness. (K2) is the classical formula for −|∂_θ| on the circle, transported by Φ; the PV in θ and in s agree, because the two symmetric neighbourhoods differ by sets of length O(h^{1+a}), where the integrand is O(h^{−1}). (K3): Hf_X = f_X−g_Ω in Ω, = f_X in D_i; the normal derivatives of f_X from the two sides cancel; ∂_ng_Ω is continuous and positive. ∎

**B2. A local stable kernel.** κ(z,w) := |s−t|^{−1−β} if z = γ_i(s), w = γ_i(t), |s−t| < ℓ_0 (ℓ_0 ≤ ¼ of all lengths), and 0 otherwise. A_2φ(z) := PV∫(φ(w)−φ(z))κ(z,w)ds(w).
(K4) There are c_1, c > 0: A_2f_X(z) ≤ −c|z−X|^{−β} if |z−X| ≤ c_1, and |A_2f_X(z)| ≤ C if |z−X| ≥ c_1.
*Proof.* On the line: PV∫_ℝ(log|t|−log|s|)|t−s|^{−1−β}dt = −c_β|s|^{−β}, where (put s = 1, and t → 1/t for |t| > 1)
−c_β = ∫_0^1 log t·(1−t^{β−1})[(1−t)^{−1−β}+(1+t)^{−1−β}]dt < 0, because β > 1; the integral converges, because β < 2.
Let X = γ_i(0), z = γ_i(s), |s| small, and q(t) := (γ_i(t)−γ_i(0))/t = ∫_0^1γ_i'(ut)du. Then f_X(γ_i(t)) = log|t|+h(t), h = log|q|, q' = (γ_i'−q)/t. So |h(t)| ≤ C|t|^a, |h'(t)| ≤ C|t|^{a−1}, and |h'(t)−h'(t')| ≤ C|t|^{−1}|t−t'|^a for |t−t'| ≤ |t|/2. Hence, as a < β < 1+a,
|A_2(h∘γ_i^{−1})(z)| ≤ C|s|^{−1}∫_0^{|s|/2}u^{1+a−1−β}du + C∫_{|s|/2}^{ℓ_0}u^{a−1−β}du ≤ C|s|^{a−β}.
The cut-off at ℓ_0 changes the integral for log|t| by O(1+|log|s||). Together A_2f_X(z) ≤ −c_β|s|^{−β}+C|s|^{a−β}+C(1+|log|s||). For |z−X| ≥ c_1, f_X is C^{1,a} near z with uniform bounds. ∎

**B3. The generator.** K_ε := k_1+εκ, Aφ(z) := PV∫(φ(w)−φ(z))K_ε(z,w)ds(w) = A_1φ+εA_2φ. By (K3), (K4), for ε small (fixed from now on)
(B1) Af_X(z) ≤ −c_2|z−X|^{−β} for all z ≠ X in Γ, c_2 = c_2(ε) > 0.
(For |z−X| ≥ c_1: ≤ −c_0+εC. For |z−X| < c_1: ≤ −c_0−εc|z−X|^{−β}.) Moreover K_ε is symmetric and
(B2) c_3|z−w|^{−1−β} ≤ K_ε(z,w) ≤ C_3|z−w|^{−1−β} for all z ≠ w in Γ (near the diagonal by κ, elsewhere by k_1 ≥ c).

**B4. Powers.** Let φ_X := |·−X|^e. There is e_0 > 0 such that for 0 < e ≤ e_0
(B3) Aφ_X(z) ≤ −½ec_2|z−X|^{e−β} for all z ≠ X in Γ.
*Proof.* Let r = |z−X|, L(w) = f_X(w)−f_X(z). As e^u−1 ≤ u+u²(1+e^u), Aφ_X(z) ≤ φ_X(z)[eAf_X(z)+e²Q], Q := ∫L²(1+e^{eL})K_ε(z,w)ds(w). For |w−z| ≤ r/2: |L| ≤ 2|w−z|/r, contribution ≤ Cr^{−2}r^{2−β}. For |w−z| > r/2: L⁺ ≤ log(3|w−z|/r), contribution ≤ Cr^{−β} for e ≤ ½; and L⁻ ≠ 0 only for |w−X| < r, contribution ≤ Cr^{−1−β}∫_{|w−X|<r}log²(r/|w−X|)ds ≤ Cr^{−β}. So Q ≤ Cr^{−β}, and e_0 := min(½,c_2/(2C)). ∎

**B5. The process.** Γ is a compact 1-set, K_ε is symmetric and satisfies (B2) with 1 < β < 2. By Z.-Q. Chen and T. Kumagai (Stochastic Process. Appl. 108 (2003), 27–62, Theorem 1.1) the form ℰ(u,v) = ½∬(u(z)−u(w))(v(z)−v(w))K_ε ds ds with domain ℱ = {u ∈ L²(ds): ℰ(u,u) < ∞} is a regular Dirichlet form, and it has a Hunt process Z (right-continuous, strong Markov, quasi-left-continuous) that can start at every point of Γ, with a jointly continuous transition density p_t(z,w) and p_t(z,w) ≍ min(t^{−1/β}, t|z−w|^{−1−β}) for 0 < t ≤ 1.
*Every point is hit.* u_1(z,w) := ∫_0^∞e^{−t}p_t(z,w)dt is continuous and positive on Γ×Γ, because 1/β < 1. Let X ≠ z, B_h = Γ∩B̄(X,h), T_h its hitting time. The strong Markov property gives ∫_{B_h}u_1(z,w)ds = E_z[e^{−T_h}∫_{B_h}u_1(Z_{T_h},w)ds], so E_ze^{−T_h} ≥ ∫_{B_h}u_1(z,·)ds / sup_{y∈B_h}∫_{B_h}u_1(y,·)ds → u_1(z,X)/u_1(X,X) for h → 0. T_h increases to some T ≤ T_X, and Z_T = lim Z_{T_h} = X on {T < ∞} by quasi-left-continuity; so T = T_X,
(B4) T_h ↑ T_X, and E_ze^{−T_X} ≥ c > 0 for all z, X. So P_z(T_X ≤ t_0) ≥ c' for some t_0, c' > 0 and all z, X, hence P_z(T_X > jt_0) ≤ (1−c')^j, and T_X < ∞ a.s.

**B6. Dynkin's formula.** Let ψ ∈ C^{1,a}(Γ). Then the integrals over {|s−t| > h} converge to Aψ uniformly (errors ≤ C(h^{1+a−β}+h^a)), so Aψ is bounded and continuous, and ℰ(ψ,v) = −∫v·Aψ ds for v ∈ ℱ, by the symmetry of K_ε. So ψ is in the domain of the L²-generator, and P_tψ = ψ+∫_0^tP_sAψ ds; both sides are continuous in z, so this holds at every point. By the Markov property ψ(Z_t)−∫_0^tAψ(Z_s)ds is a martingale under every P_z.

**B7. The supermartingale property.** Let 0 < e ≤ e_0, X ∈ Γ, 0 < η < ¼, r > 0. Let ψ_r := χφ_X+(1−χ)(ηr)^e, where χ is a smooth function of |·−X|²/(ηr)² with χ = 1 for |·−X| ≥ ηr, χ = 0 for |·−X| ≤ ηr/2. Then ψ_r ∈ C^{1,a}(Γ), ψ_r = φ_X outside B(X,ηr), 0 ≤ ψ_r ≤ (ηr)^e inside. For |z−X| > r, by (B3) and (B2),
Aψ_r(z) ≤ Aφ_X(z)+∫_{B(X,ηr)}ψ_rK_ε(z,w)ds ≤ |z−X|^{e−β}(−½ec_2+Cη^{1+e}) ≤ 0, if η is small.
Let z ≠ X, S ≤ T_X a stopping time, r < |z−X|, T_r the hitting time of Γ∩B̄(X,r). By B6 and optional stopping E_zψ_r(Z_{S∧T_r∧t}) ≤ ψ_r(z) = |z−X|^e; let t → ∞ (Fatou). On {S < T_r} ψ_r(Z_S) = |Z_S−X|^e, so E_z[|Z_S−X|^e; S < T_r] ≤ |z−X|^e. For r → 0, T_r ↑ T_X by (B4), so {S < T_r} increases to {S < T_X}; on {S = T_X} the value is 0. By monotone convergence E_z|Z_S−X|^e ≤ |z−X|^e. This is (S_e). ∎

**B8. Conclusion.** g_Ω is C^{1,a} up to Γ, so g_K = g_Ω is Lipschitz near K, and Claim 1 applies. **Claim 2: PROVED.** The exponent e depends on Γ; no value is computed.
*Remark (what is needed from Γ).* The proof uses: a uniform gain ∂_ng_Ω ≥ c_0 > 0 of the trace process, and a small perturbation that hits points and is superharmonic for f_X at small scales. At a corner the gain ∂_ng_Ω behaves like d^{π/α−1} and is not comparable with 1/d, so this simple perturbation does not work there.

## C. A weaker criterion
**C1. Theorem C.** Let K be compact with g_K Hölder continuous, 0 < τ ≤ 1, and let (x_j) be a τ-Leja sequence of K. Suppose there are e ∈ (0,1], C_1 ≥ 1, κ ≥ 0, C_0 ≥ 0 and a number
(C1) λ ∈ (0,1) with λ ≤ λ_0(e,κ,C_1) := exp(−(1+κ+log(1+2C_1))/e)
such that for every n ≥ 2 there is a set E_n ⊂ ℂ (it need not lie in K) with x_0,…,x_n ∈ E_n, and a right-continuous strong Markov process Z on E_n that hits every x_j (j ≤ n) almost surely from every starting point, with the following two properties for X ∈ {x_0,…,x_n}:
(W1) for z ∈ {x_0,…,x_n}∖{X}, r := |z−X|, σ := inf{t: |Z_t−X| ≤ λr} and every stopping time S:
 E_z[|Z_S−X|^e; S < σ] ≤ r^e(1+κP_z(σ ≤ S)+ε_n), ε_n := C_0(log n)/n;
(W2) for all w ∈ E_n and all stopping times S ≤ T_X: E_w|Z_S−X|^e ≤ C_1|w−X|^e.
Then Λ_n ≤ Cn^C and |w_n'(x_k)| ≥ n^{−C}max_K|w_n| for n ≥ 2, 0 ≤ k < n.

(S_e) implies this with E_n = Γ, C_1 = 1, κ = C_0 = 0, because S∧σ ≤ T_X. So three things are new: *a loss that is a bounded multiple κ of the probability to come λ-close to X is allowed* (that is, a bounded loss each time the distance to X decreases by the factor λ); after that only the weak estimate (W2) with a constant C_1 is needed; an additive error (log n)/n for each node is allowed, so scales that carry less than about 1/n of the equilibrium measure do not matter. And the process may live on a larger set than K.

*Proof.* The scheme of A2 with λ in place of λ_0. Notation of A1, Y = Z_{T_R}, ρ = dist(X,R).
(1') (W2) with S = T_R∧T_X gives E[|Y−X|^e; T_R < T_X] ≤ C_1r^e, so E[log⁺(|Y−X|/r); T_R < T_X] ≤ C_1/e.
(2') (W2) for the point Y_0 ∈ R nearest to z_0 gives P(T_X < T_R) ≤ min(1,C_1(t_0/(r−t_0))^e), so P(T_X < T_R)log(1+r/t_0) ≤ C.
(3') Let ρ ≤ λr, Y_1 ∈ R, |Y_1−X| = ρ, π := P(σ ≤ T_R). For w = Z_σ: |w−X| ≤ λr, so by (W2) for Y_1 (T_R ≤ T_{Y_1})
E_w|Y−X|^e ≤ E_w|Y−Y_1|^e+ρ^e ≤ C_1(2λr)^e+(λr)^e ≤ (1+2C_1)(λr)^e.
With Jensen's inequality on {σ ≤ T_R} and on {T_R < σ} (probability 1−π), and (W1) with S = T_R:
E log(|Y−X|/r) ≤ π[(1/e)log(1+2C_1)+log λ] + ((1−π)/e)log((1+κπ+ε_n)/(1−π))
 ≤ π[(1+κ+log(1+2C_1))/e+log λ]+ε_n/e ≤ ε_n/e.
So a node that is not added costs ≤ ε_n/e, all together ≤ C_0(log n)/e; an added node costs ≤ C by (1'), (2'); and ≤ C log n nodes are added. ∎

**C2. Sets that are covered.**
(a) *The line.* If all nodes lie on ℝ: E_n = ℝ, Z = Brownian motion, e = 1. |Z_t−X| is a nonnegative martingale up to T_X, so (S_1) holds on ℝ. This gives polynomial bounds for τ-Leja sequences of every compact K with Hölder g_K and nodes on ℝ (known: Andrievskii–Nazarov, arXiv:2111.04607, with better exponents).
(b) *Subsets.* If Γ' is any set with (S_e), then the conclusion of Claim 1 holds for **every** compact K with Hölder continuous g_K and every τ-Leja sequence of K with all nodes in Γ'. With Claim 2: all uniformly perfect compact subsets (for example Cantor sets) of a finite disjoint union of C^{1,a} Jordan curves none of which lies inside another one; and of a finite disjoint union of C^{1,a} arcs, because such arcs are contained in disjoint C^{1,a} Jordan curves (close each arc by a C^∞ arc that runs at a small distance on one side of it, and round the ends).
(c) *Truncation.* One may replace (S_e) by processes that satisfy it only up to the error ε_n; for instance finite Markov chains on a grid of mesh n^{−A} that contains the nodes.

**C3. (S_e) is not true for all uniformly perfect sets.**
**Proposition.** Let Γ = ∂Ω = ∂K be compact, g_K Hölder continuous, Γ not contained in a line, and ω the equilibrium measure. If Γ has (S_e) for some e > 0, then ω(B(z,s)) ≥ cs³ for all z ∈ Γ, 0 < s ≤ 1, with c > 0.
*Proof.* Let z ∈ Γ, s small, S := inf{t: |Z_t−z| ≥ s} < ∞ a.s., ν := law of Z_S, U^ν(X) := ∫log|w−X|dν(w), V := log cap K. As ∫log|w−X|dω(X) = V for all w ∈ Γ, ∫(log|z−X|−U^ν(X))dω(X) = V−V = 0.
*On B(z,s):* U^ν ≤ log diam Γ, and ω(B(z,t)) ≤ Ct^β; so with ω_s := ω(B(z,s)) ∫_{B(z,s)}(U^ν(X)−log|z−X|)dω ≤ Cω_s log(2/ω_s).
*Outside:* S ≤ T_X, so W := |Z_S−X|/|z−X| has E W^e ≤ 1, and log|z−X|−U^ν(X) = −E log W ≥ (1/e)E[W^e−1−log W^e] ≥ c_eE min(1,(log W)²).
*Geometry:* there are s_0, c_Γ > 0 with ω{X ∈ Γ: |X−z| > s_0, |log(|w−X|/|z−X|)| ≥ c_Γ|w−z|} ≥ c_Γ for all z ≠ w in Γ. Otherwise there are z_j, w_j for which this measure with c_Γ = 1/j tends to 0; for a subsequence z_j → z, w_j → w. If w ≠ z, then |w−X| = |z−X| for ω-almost all X ∉ B̄(z,s_0); if w = z and (w_j−z_j)/|w_j−z_j| → θ, then Re(θ̄(X−z)) = 0 for these X. So Γ = supp ω ⊂ B̄(z,s_0) ∪ (a line). If this happens for a sequence s_0 → 0, then Γ without one point lies in a line; Γ has no isolated points (they would be irregular), so Γ lies in a line, a contradiction.
For s < s_0, |Z_S−z| ≥ s. By Fubini c s² ≤ ∫_{Γ∖B(z,s)}(log|z−X|−U^ν)dω ≤ Cω_s log(2/ω_s), so ω_s ≥ c's³. ∎
**Example.** K = [0,1]² without the open channels C_j = {|x−2^{−j}| < 16^{−j}, 1−20·4^{−j} < y ≤ 1}, j ≥ 3 large. K and Γ = ∂K are connected, so Γ is uniformly perfect and g_K is Hölder continuous. At the bottom z_j of C_j, with s_j = 4^{−j}: ω(B(z_j,s_j)) ≤ C exp(−c s_j/16^{−j}) = C exp(−c/s_j), since a Brownian path has to go through a channel of width 2·16^{−j} and length ≥ s_j. So Γ has (S_e) for no e > 0.
Hence (S_e) can at best be expected for sets whose equilibrium measure has a polynomial lower bound; the additive error in (W1) is the natural way around this for finite n.

**C4. Relation to polygons.** In my report [B3] the process for polygons is log-superharmonic and satisfies (W2), but not (W1): near a vertex Z can jump from a small scale into the neighbourhood of X, and the excess in (W1) is then not small compared with e·log(1/λ) times the probability of the approach. There the rule "add X if and only if it costs something" and an estimate of the total cost replace (3'). Whether polygons have (S_e) for another process is not decided here.

## D. What a second reader should check first
(1) A1(3): the two uses of Jensen's inequality and the strong Markov property at T_X. (2) (K3) and (B1): the uniform gain c_0 of the trace process pays for the bounded errors of εA_2; near X the sign of A_2f_X comes from β > 1. (3) B7: Dynkin's formula is used only for ψ_r ∈ C^{1,a}, β < 1+a. (4) C1(3'): the choice (C1) of λ. (5) C3: the identity ∫(log|z−X|−U^ν(X))dω = 0.
Quoted: Andrievskii–Nazarov (separation lemma), Kellogg–Warschawski, Hopf's lemma, Chen–Kumagai 2003 (existence of the process and heat kernel bounds). No numerical tests were made for this report.
