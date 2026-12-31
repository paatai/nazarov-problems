Curated by Paata Ivanisvili

# Blind reconstruction, N213, general reversible chains (N1 to N7)

| statement | verdict | level |
|---|---|---|
| N1 (negative theorem) | PROVED | 1 |
| N2 (narrow band) | PROVED | 1 |
| N3 (transfer between p and p') | PROVED, C_p = 2^{1+p-q} | 1 |
| N4 (duality) | PROVED | 1 |
| N5 (smooth coordinate laws) | PROVED (from the quoted Gaussian inequality) | 1 |
| N6 (cube, sums of squares) | PROVED | 1 |
| N7 (few levels) | PROVED, c_p = (p-1)/(5p^2) | 1 |

Input: only blind_inputs/N213_negative_level1.md (md5 d5e2d9a05217685b54dc3833c68cb0f0). No forbidden file was opened. Started: 31 December 2026, 00:13 Pacific.

## 0. Plan

- N1, N2: cycle {1..M, -1..-M} with pi(x) = beta^|x|, beta > 1; odd eigenfunctions beta^{-|x|/2} sin(x theta). A function in l^q(pi), q < 2, has exponentially small sine coefficients, so it cannot be orthogonal to a band. Hence every band space is dense in l^p(pi), p > 2.
- N3: Doob transform with a positive eta, (N+a) eta >= 0, eta >= |u|^q; the odd functions on X x {1,-1} carry N+a.
- N4: Farkas lemma on finite product sets, then compactness.
- N5: contraction principle for signs. N6: R f has degrees >= d-r.
- N7: comparison of exponential sums with polynomials, then E f_p(I-P_t)f <= C_p t E f_p N f.

## 1. Two elementary facts

(0.1) E uNv = ½Σ_{x,y}w(x,y)(u(x)−u(y))(v(x)−v(y)) for real u, v.
(0.2) Let r > 1, R(a) = |a|^{r/2−1}a. For real a, b: (4(r−1)/r²)(R(a)−R(b))² ≤ (a−b)(a_r−b_r) ≤ 2(R(a)−R(b))².
Proof of (0.2). Left, a > b: (R(a)−R(b))² = (∫_b^a(r/2)|t|^{r/2−1}dt)² ≤ (a−b)∫_b^a(r²/4)|t|^{r−2}dt = (r²/(4(r−1)))(a−b)(a_r−b_r). Right, a, b ≥ 0: (a−b)(a_r−b_r) = a^r+b^r−ab^{r−1}−ba^{r−1} ≤ a^r+b^r−2(ab)^{r/2} = (R(a)−R(b))². Right, a ≥ 0, b = −β ≤ 0: (a+β)(a^{r−1}+β^{r−1}) ≤ 2(a^r+β^r), because a^r+β^r−aβ^{r−1}−βa^{r−1} = (a−β)(a^{r−1}−β^{r−1}) ≥ 0; and 2(a^r+β^r) ≤ 2(a^{r/2}+β^{r/2})² = 2(R(a)−R(b))². The other cases follow from the symmetry. ∎

## 2. N1 and N2

**2.1. The chain.** Let b > 1, M ≥ 2, X_M = {±1,…,±M}, π(x) = b^{|x|}, w(x,x+1) = w(−x,−x−1) = b^{x+1} for 1 ≤ x < M, w(1,−1) = b/2, w(M,−M) = b^{M+1}/2; all other rates are 0. (A cycle with 2M points.) Let f be odd and put f(0) = f(M+1) = 0. Then for 1 ≤ x ≤ M
(2.1) Nf(x) = (1+b)f(x)−bf(x+1)−f(x−1).
(For 1 < x < M this is the definition. At x = 1 the edge {1,−1} gives ½(f(1)−f(−1)) = f(1), at x = M the edge {M,−M} gives (b/2)·2f(M) = bf(M).)
So for θ_j = jπ/(M+1), 1 ≤ j ≤ M, the odd function e_j with e_j(x) = b^{−x/2}sin(xθ_j), 1 ≤ x ≤ M, satisfies Ne_j = λ(θ_j)e_j, λ(θ) = 1+b−2√b cos θ, because bf(x+1)+f(x−1) = b^{−x/2}√b(sin((x+1)θ_j)+sin((x−1)θ_j)) = 2√b cos θ_j·f(x) for f = e_j, and sin(0) = sin((M+1)θ_j) = 0. λ increases on [0,π] from (√b−1)² to (√b+1)².

**2.2. Lemma (density).** Let p > 2, let J ⊂ (0,π) be a nonempty open interval and ℓ^p(π) the real space of sequences f on {1,2,…} with norm (Σ_xb^x|f(x)|^p)^{1/p}. For real G ∈ C_c(J) let f_G(x) = b^{−x/2}(2/π)∫_JG(θ)sin(xθ)dθ. These f_G form a dense linear subspace of ℓ^p(π).
Proof. |f_G(x)| ≤ Cb^{−x/2} and p > 2, so f_G ∈ ℓ^p(π). If the subspace is not dense, there is k ≠ 0 in the dual space ℓ^q(π), q = p/(p−1) < 2, with Σ_xb^xk(x)f_G(x) = 0 for all G. Put s(x) = b^{x/2}k(x). As |k(x)| ≤ Cb^{−x/q}, |s(x)| ≤ Cb^{−κx} with κ = 1/q−1/2 > 0. So S(θ) = Σ_xs(x)sin(xθ) converges absolutely, ∫_JG S dθ = 0 for all G, and S = 0 on J. But S is analytic in the strip |Im θ| < κ log b. So S = 0 on ℝ and s(x) = (2/π)∫_0^πS(θ)sin(xθ)dθ = 0 for all x. Contradiction. ∎

**2.3. Proof of N2 and N1.** Let p > 2, c > 0, δ > 0. Order of the choices: b, then m, then G, then M. Take d = 1 and b = 1+γ, γ = min(1,c/4). As (√b−1)² < 1 and (√b+1)² > 4, J = {θ ∈ (0,π) : 1 < λ(θ) < 1+min(δ,1)} is a nonempty open interval.
Let A be the operator on ℓ^p(π) defined by the right side of (2.1) for all x ≥ 1, with f(0) = 0. Shifts are bounded on ℓ^p(π), so A is bounded, and f ↦ f_p is continuous from ℓ^p(π) to ℓ^q(π). So
Q(f) = Σ_xb^xf_p(x)Af(x) / Σ_xb^x|f(x)|^p is continuous on ℓ^p(π)∖{0}.
Let g = 1_{{1,…,m}} with b^m ≥ 3. Then Ag(x) = (1+b)−b1_{x<m}−1_{x>1} for x ≤ m, so Σ_xb^xg(x)Ag(x) = b^{m+1}+b, Σ_xb^xg(x) = b(b^m−1)/(b−1) and
Q(g) = (b−1)(b^m+1)/(b^m−1) ≤ 2γ ≤ c/2.
By 2.2 there is a real G ∈ C_c(J) with f_G ≠ 0 and Q(f_G) < 3c/4. For M ≥ 2 let f_{G,M} be the odd function on X_M with
f_{G,M}(x) = b^{−x/2}·(2/(M+1))Σ_{j=1}^MG(θ_j)sin(xθ_j), 1 ≤ x ≤ M.
It is a combination of the e_j with θ_j ∈ J, so f_{G,M} ∈ Spec_N[1,1+δ] on X_M. Put f_{G,M}(x) = 0 for x > M. For M → ∞, f_{G,M}(x) → f_G(x) for every x (Riemann sums), and |f_{G,M}(x)| ≤ 2max|G|·b^{−x/2}; by dominated convergence f_{G,M} → f_G in ℓ^p(π). By (2.1), Nf_{G,M} = Af_{G,M} on {1,…,M}, and by oddness E f_pNf/E|f|^p = Q(f) for f = f_{G,M}. So for M large f = f_{G,M} is real, ≠ 0, lies in Spec_N[d,(1+δ)d] ⊂ Spec_N[d,∞), d = 1, and
E f_pNf < c·d·E|f|^p.
**This proves the main claims of N1 and N2.** ∎ (Every d > 0 is possible: multiply w by d.)

**2.4. The consequences.** (a) Let C ≥ 0, c > 0 and suppose E f_pNf+C E|f|^{p/2}N|f|^{p/2} ≥ cdE|f|^p always holds. With R = R(f) from (0.2), r = p: ||a|^{p/2}−|b|^{p/2}| ≤ |R(a)−R(b)|, so by (0.1), (0.2) E|f|^{p/2}N|f|^{p/2} ≤ E R·NR ≤ (p²/(4(p−1)))E f_pNf. Hence E f_pNf ≥ c′dE|f|^p always, with c′ = c/(1+Cp²/(4(p−1))) > 0. This contradicts 2.3.
(b) If ‖e^{−tN}f‖_p ≤ e^{−cdt}‖f‖_p for all t ≥ 0, compare the derivatives of the p-th powers at t = 0: −pE f_pNf ≤ −pcdE|f|^p. If this holds for all chains, all d and f, it contradicts 2.3.
Both arguments also work for f in the narrow band. **N1 and N2 are proved.** ∎

## 3. N3

Let p > 2, q = p/(p−1). Then pq = p+q and p−q = q(p−2) = p(2−q). Let (r,s) = (q,p) for the first claim and (r,s) = (p,q) for the exchanged claim: u ∈ Spec_N[d,∞) is real, u ≠ 0, a = ‖Nu‖_r/‖u‖_r, and we look for f with E f_sN̂f ≤ C_p·a·E|f|^s. As d > 0, Nu ≠ 0 and a > 0.

**3.1. The function η.** h = (N+a)u is ≠ 0 and ‖h‖_r ≤ 2a‖u‖_r. The operator K = a(N+a)^{−1} = ∫_0^∞ae^{−at}e^{−tN}dt has a strictly positive kernel (X is irreducible), K1 = 1, and E Kv = E v by symmetry. Let η = K(|h/a|^r) > 0. Since u = K(h/a), Jensen gives |u|^r ≤ η. So
(3.1) (N+a)η = a|h/a|^r ≥ 0, η ≥ |u|^r, E η = a^{−r}‖h‖_r^r ≤ 2^r‖u‖_r^r.

**3.2. The chain.** On X×{1,−1} let π̂(x,ε) = π(x)η(x)², ŵ((x,ε),(y,ε)) = w(x,y)η(x)η(y) for x ≠ y, ŵ((x,1),(x,−1)) = ½π(x)η(x)(N+a)η(x) ≥ 0, all other rates 0. For v: X → ℝ let Gv(x,ε) = εv(x)/η(x). Then N̂Gv = G(N+a)v. Indeed, π̂·N̂Gv at (x,1) is
Σ_yw(x,y)(η(y)v(x)−η(x)v(y))+π(x)v(x)(N+a)η(x) = π(ηNv−vNη)(x)+π(vNη+avη)(x) = π(x)η(x)(Nv+av)(x),
and π̂ = πη²; at (x,−1) use oddness. So Nv = λv implies N̂Gv = (λ+a)Gv, and f := Gu ∈ Spec_{N̂}[d+a,∞), f ≠ 0.

**3.3. Estimates.** With respect to π̂: E|f|^s = 2E η^{2−s}|u|^s and E f_sN̂f = 2E η^{2−s}u_sh ≤ 2E η^{2−s}|u|^{s−1}|h| (right sides with respect to π).
*First claim, r = q, s = p.* Where u ≠ 0, η^{2−p} ≤ |u|^{q(2−p)}, and q(2−p)+p−1 = q−1. So E f_pN̂f ≤ 2E|u|^{q−1}|h| ≤ 2‖u‖_q^{q−1}‖h‖_q ≤ 4a‖u‖_q^q. Hölder with exponents p/q, p/(p−q) gives, as q(p−2)/(p−q) = 1,
‖u‖_q^q = E(η^{2−p}|u|^p)^{q/p}η^{q(p−2)/p} ≤ (E η^{2−p}|u|^p)^{q/p}(E η)^{(p−q)/p}, so E η^{2−p}|u|^p ≥ ‖u‖_q^p(2^q‖u‖_q^q)^{−(p−q)/q} = 2^{−(p−q)}‖u‖_q^q.
*Second claim, r = p, s = q.* E η^{2−q}|u|^q ≥ E|u|^{p(2−q)+q} = ‖u‖_p^p. Hölder with exponents 1/(2−q), p/(q−1), p (the reciprocals have sum 2−q+q/p = 1) gives E f_qN̂f ≤ 2(E η)^{2−q}‖u‖_p^{q−1}‖h‖_p ≤ 4a·2^{p−q}‖u‖_p^p.
In both cases **E f_sN̂f ≤ 2^{1+p−q}·a·E|f|^s. N3 is proved with C_p = 2^{1+p−q}.** ∎
(Irreducibility is no restriction for the remark in brackets: on some component where u ≠ 0 the quotient ‖Nu‖_r/‖u‖_r is not larger than on X.)

## 4. N4

Let ℓ(z) = Σz_i, Λ = diag(λ_1,…,λ_L), ⟨·,·⟩ the scalar product of ℝ^L. Φ is symmetric and Φ(a,a) = 0. By (0.1), for every finite reversible chain
(4.1) E f_pNf+C E|f|^{p/2}N|f|^{p/2} = ½Σ_{x,y}w(x,y)Φ(f(x),f(y)).

**4.1. (F) ⇒ (U).** Let z(x) = (f_1(x),…,f_L(x)); then Nz = Λz and ℓ(z(x)) = f(x). By (4.1), (F) and (0.1) the left side of (U) is at least
½Σ_{x,y}w(x,y)⟨z(x)−z(y),g(z(x))−g(z(y))⟩ = E⟨Nz,g(z)⟩ = E Σ_iλ_iz_ig_i(z) ≥ cdE|f|^p. ∎

**4.2. (U) ⇒ (F): a strictly positive chain on product sets.** Let A ⊂ ℝ be finite, A = −A, 0 ∈ A, |A| ≥ 3, Z = A^L. Let π¹ be the uniform probability measure on Z, 𝐄 the mean over Z, 𝐄_i the mean over the i-th coordinate, 0 < κ < λ_1, N¹ = κ(I−𝐄)+Σ_i(λ_i−κ)(I−𝐄_i). This is a reversible chain on Z with rates w¹(z,z′) ≥ κπ¹(z)π¹(z′) > 0 for all z ≠ z′. As A has mean 0, 𝐄z_i = 𝐄_iz_i = 0, and 𝐄_jz_i = z_i for j ≠ i; so N¹z_i = κz_i+(λ_i−κ)z_i = λ_iz_i, that is
(4.2) Σ_{z′}w¹(z,z′)(z−z′) = π¹(z)Λz for all z ∈ Z.

**4.3. Solvability on Z.** Let K_A be the set of all g: Z → ℝ^L which satisfy the two inequalities of (F) for all z, z′ ∈ Z. Claim: (U) implies K_A ≠ ∅.
This is a finite system of linear inequalities for g. If it has no solution, the Farkas lemma gives numbers w(z,z′) = w(z′,z) ≥ 0 and ϖ(z) ≥ 0 with
½Σ_{z,z′}w(z,z′)⟨z−z′,g(z)−g(z′)⟩ − Σ_zϖ(z)⟨Λz,g(z)⟩ = 0 for all g: Z → ℝ^L,
½Σ_{z,z′}w(z,z′)Φ(ℓ(z),ℓ(z′)) − cdΣ_zϖ(z)|ℓ(z)|^p < 0.
The first line means Σ_{z′}w(z,z′)(z−z′) = ϖ(z)Λz for all z. By (4.2) both lines stay true if (w,ϖ) is replaced by (w+τw¹,ϖ+τπ¹) with small τ > 0. Now ϖ+τπ¹ > 0 on Z, so this is a finite reversible chain on Z. Its coordinate functions f_i(z) = z_i satisfy Nf_i = λ_if_i, and by (4.1) the second line contradicts (U). ∎

**4.4. K_A is compact.** For g ∈ K_A, (4.2) gives
½Σw¹(z,z′)[Φ(ℓ(z),ℓ(z′))−⟨z−z′,g(z)−g(z′)⟩]+Σπ¹(z)[⟨Λz,g(z)⟩−cd|ℓ(z)|^p] = ½Σw¹(z,z′)Φ(ℓ(z),ℓ(z′))−cdΣπ¹(z)|ℓ(z)|^p.
All brackets are ≥ 0, all weights (z ≠ z′) are > 0 and the right side does not depend on g. So the linear forms ⟨z−z′,g(z)−g(z′)⟩ and ⟨Λz,g(z)⟩, z, z′ ∈ Z, are bounded on K_A. It remains to see that g = 0 if all these forms vanish at g; then K_A is bounded, and it is closed.
Let v = g(0), g̃ = g−v. z′ = 0 gives ⟨z,g̃(z)⟩ = 0, and then ⟨z,g̃(z′)⟩ = −⟨z′,g̃(z)⟩ for all z, z′ ∈ Z. Let 0 < r ∈ A. For z = re_i this says g̃_i(z′) = −⟨z′,g̃(re_i)⟩/r. So g̃(z) = Bz with a matrix B, and ⟨z,Bz⟩ = 0 for z = re_i and z = r(e_i+e_j) shows B_ii = 0, B_ij = −B_ji. As z, −z ∈ Z, ⟨Λz,v+Bz⟩ = 0 gives ⟨Λz,v⟩ = 0 and ⟨Λz,Bz⟩ = 0. z = re_i: λ_iv_i = 0, so v = 0. z = r(e_i+e_j): λ_iB_ij+λ_jB_ji = (λ_i−λ_j)B_ij = 0, so B = 0, because the λ_i are different. Hence g = 0. ∎

**4.5. End.** If A ⊂ A′ are two such sets, restriction to A^L maps K_{A′} into K_A. The sets A are directed by inclusion and the K_A are nonempty and compact. By Tychonoff's theorem there is a compatible family g_A ∈ K_A. It defines g on ∪A^L = ℝ^L, and g satisfies (F), since every inequality in (F) involves at most two points. **N4 is proved.** ∎

## 5. N6

Let R be one of the R_i and write u′ = u∘σ_k. On the cube N = Σ_k(I−E_k), (I−E_k)u = ½(u−u′), so E ūNv = ¼Σ_kE(ū−ū′)(v−v′). For each k
|Rf−R′f′|² − Re(R²f̄−R′²f̄′)(f−f′) = (R²+R′²−2RR′)Re f̄f′ = (R−R′)²Re f̄f′.
Average, multiply by ¼ and sum over k:
(5.1) E (Rf)‾N(Rf) = Re E R²f̄Nf+¼Σ_kE(R−R′)²Re f̄f′.
(R−R′)² is invariant under σ_k and Re f̄f′ ≤ ½(|f|²+|f′|²), so the last sum is at most ¼Σ_kE(R−R′)²|f|² = E|f|²Γ(R).
If R̂(T) ≠ 0 and f̂(S) ≠ 0, then |S△T| ≥ |S|−|T| ≥ d−r. So Rf has no Walsh coefficients below degree d−r, and E (Rf)‾N(Rf) ≥ (d−r)E R²|f|². With (5.1)
(d−r)E R²|f|² ≤ Re E R²f̄Nf+E|f|²Γ(R).
Sum over R = R_1,…,R_m. **N6 is proved.** ∎

## 6. N5

Let d ≥ 1 (for d = 0 the proof is the same, with (6.1) trivial). As ψ is odd and increasing, ψ ≥ 0 on (0,∞) and E ψ(g) = 0. If ψ = 0, then μ is the unit mass at 0 and f(0) = 0; so let ψ ≠ 0. Write ψ_t = e^{−tN}ψ (one variable); ψ_t is odd, and 0 ≤ e^{−Ct}ψ ≤ ψ_t on (0,∞). From E ψ(g) = 0, e^{−Ct}‖ψ‖_2 ≤ ‖ψ_t‖_2 ≤ e^{−t}‖ψ‖_2. So C ≥ 1, and we can write s = Ct, t ≥ 0.

**6.1. The Gaussian side.** Let F(g) = f(ψ(g_1),…,ψ(g_n)), g standard Gaussian in ℝⁿ. F is bounded and ‖F‖_p = ‖f‖_{L^p(μⁿ)}. Let H_α(g) = ΠH_{α_i}(g_i) be a Hermite product of degree |α| < d. Then E F·H_α = Σ_{|S|≥d}a_SΠ_{i∈S}E ψ(g_i)H_{α_i}(g_i)·Π_{i∉S}E H_{α_i}(g_i) = 0, because for every S some i ∈ S has α_i = 0 (otherwise |α| ≥ |S| ≥ d) and E ψ(g_i) = 0. So F has no Hermite components of degree < d.
The quoted inequality holds for F: take polynomials P_k → F in L^p (they are dense, p < ∞). The orthogonal projection Q of L² onto the polynomials of degree < d maps L^p ⊂ L² continuously into a space of finite dimension, so P_k−QP_k → F−QF = F in L^p. P_k−QP_k has no components of degree < d, and e^{−tN} is a contraction of L^p. Hence
(6.1) ‖e^{−tN}F‖_p ≤ e^{−2dt/p}‖f‖_{L^p(μⁿ)}.

**6.2. Contraction principle.** e^{−tN} is the product of the one-dimensional semigroups and f is multilinear, so e^{−tN}F(g) = f(ψ_t(g_1),…,ψ_t(g_n)). Let ϑ = e^{−Ct}ψ/ψ_t where ψ_t ≠ 0, and ϑ = 0 where ψ_t = 0 (there ψ = 0 too). ϑ is even, 0 ≤ ϑ ≤ 1 and e^{−Ct}ψ = ϑψ_t.
Write g_i = ε_i|g_i| with independent signs ε_i, independent of all |g_i|. Fix the |g_i|. With c_S = a_SΠ_{i∈S}ψ_t(|g_i|), ϑ_i = ϑ(|g_i|):
f(ψ_t(g_1),…,ψ_t(g_n)) = Σ_Sc_Sw_S(ε) =: H(ε), f(e^{−Ct}ψ(g_1),…,e^{−Ct}ψ(g_n)) = Σ_Sc_SΠ_{i∈S}ϑ_i·w_S(ε) = (Π_i(ϑ_iI+(1−ϑ_i)E_i)H)(ε),
E_i = the mean over ε_i. The operators ϑ_iI+(1−ϑ_i)E_i are contractions of L^p({−1,1}ⁿ). Take L^p norms in ε, then average over |g|:
‖f(e^{−Ct}y)‖_{L^p(μⁿ)} ≤ ‖e^{−tN}F‖_p ≤ e^{−2dt/p}‖f‖_{L^p(μⁿ)} = e^{−2ds/(Cp)}‖f‖_{L^p(μⁿ)}. **N5 is proved.** ∎

## 7. N7

**7.1. Lemma.** Let d > 0, let λ_1 < … < λ_L be numbers in [d,∞), G(t) = Σ_ib_ie^{−λ_it} real and |G| ≤ 1 on [0,∞). Then |G(5L/d)| ≤ e^{−3}.
Proof. By scaling let d = 1. For L = 1, |G(5)| = |G(0)|e^{−5λ_1} ≤ e^{−5}. Let L ≥ 2, T = 5L.
*Descartes' rule:* Σ_{i≤m}b_ie^{−ν_it} ≠ 0 with ν_1 < … < ν_m has, with multiplicity, at most as many real zeros as (b_1,…,b_m) has sign changes. (Induction: multiply by e^{νt} with ν between two neighbours ν_i with b_i of different sign, differentiate, use Rolle's theorem.)
Fix nodes 0 ≤ t_1 < … < t_L < T. By this rule, for every set λ of L different exponents there are unique ℓ_j^λ ∈ V_λ = span{e^{−λ_it}} with ℓ_j^λ(t_k) = δ_{jk}, and G(T) = Σ_jG(t_j)ℓ_j^λ(T) for G ∈ V_λ. So
(7.1) |G(T)| ≤ Σ_j|ℓ_j^λ(T)|.
*Monotonicity: |ℓ_j^λ(T)| decreases if one exponent λ_i is replaced by λ_i′ > λ_i and no other exponent lies in [λ_i,λ_i′].* Let λ′ be the new set. ℓ_j^λ has the L−1 zeros t_k, k ≠ j. So these are all its zeros, they are simple, and its L coefficients are ≠ 0 with alternating signs. Its sign on (t_L,∞) is ς = (−1)^{L−j}, the same for λ and λ′; for t → ∞ the smallest exponent dominates, so ς is the sign of its coefficient. If λ_i is the m-th smallest exponent, its coefficient has the sign ς(−1)^{m−1}.
D = ℓ_j^λ−ℓ_j^{λ′} is a combination of L+1 exponentials, and the coefficient of e^{−λ_it} is that of ℓ_j^λ, so D ≠ 0. D vanishes at t_1,…,t_L. So these are all its zeros and its coefficients alternate. Let ς_D be its sign on (t_L,∞), i.e. the sign of the coefficient of its smallest exponent. λ_i is again the m-th smallest exponent, so ς_D(−1)^{m−1} = ς(−1)^{m−1} and ς_D = ς. Hence |ℓ_j^λ(T)|−|ℓ_j^{λ′}(T)| = ςD(T) > 0.
*Comparison with polynomials.* For small τ > 0 let μ_i = 1+(i−1)τ ≤ λ_i. Move μ_L to λ_L, then μ_{L−1} to λ_{L−1}, and so on; the order is preserved. So |ℓ_j^λ(T)| ≤ |ℓ_j^μ(T)|. Explicitly ℓ_j^μ(t) = e^{−(t−t_j)}Π_{k≠j}(e^{−τt}−e^{−τt_k})/(e^{−τt_j}−e^{−τt_k}). For τ → 0
(7.2) |ℓ_j^λ(T)| ≤ e^{−(T−t_j)}Π_{k≠j}|T−t_k|/|t_j−t_k|.
*Choice of the nodes.* Let t_j = L(1−cos((j−1)π/(L−1))) ∈ [0,2L], and let P(t) = T_{L−1}(t/L−1), T_{L−1} the Chebyshev polynomial. Then P(t_j) = (−1)^{L−j}, so Lagrange interpolation gives P(T) = Σ_jΠ_{k≠j}|T−t_k|/|t_j−t_k|. As T−t_j ≥ 3L and P(5L) = T_{L−1}(4) ≤ (4+√15)^{L−1} ≤ e^{2.1(L−1)}, (7.1) and (7.2) give |G(T)| ≤ e^{−3L+2.1(L−1)} ≤ e^{−3}. ∎

**7.2. First claim.** We may assume that the λ_i are different: adding the f_i with equal λ_i gives L′ ≤ L levels, d/L ≤ d/L′, and ‖e^{−tN}f‖_r does not increase with t. e^{−tN} is a contraction of L^r(π), 1 ≤ r ≤ ∞. Let ‖k‖_{r′} = 1. G(t) = E k e^{−tN}f = Σ_iE(kf_i)e^{−λ_it} satisfies |G| ≤ ‖f‖_r on [0,∞), so |G(5L/d)| ≤ e^{−3}‖f‖_r by 7.1. The supremum over k gives **‖e^{−(5L/d)N}f‖_r ≤ e^{−3}‖f‖_r ≤ ½‖f‖_r.**

**7.3. Second claim, for all 1 < p < ∞.** Let t > 0, P = e^{−tN}. Its kernel satisfies π(x)P(x,y) = π(y)P(y,x) ≥ 0, Σ_yP(x,y) = 1. So I−P is the operator of a reversible chain with the rates π(x)P(x,y). By (0.1), (0.2) for this chain, 1−e^{−tλ} ≤ tλ, and (0.1), (0.2) for N, with R = R(f), r = p:
(7.3) E f_p(I−P)f ≤ 2E R(I−P)R ≤ 2tE R·NR ≤ (p²/(2(p−1)))·t·E f_pNf (for every real f).
Let t = 5L/d. Then E f_pPf ≤ ‖f‖_p^{p−1}‖Pf‖_p ≤ ½E|f|^p by 7.2, so E f_p(I−P)f ≥ ½E|f|^p and
**E f_pNf ≥ c_p(d/L)E|f|^p, c_p = (p−1)/(5p²). N7 is proved.** ∎

## 8. Remarks

**What is proved.** N1 to N7 as stated, no further hypothesis is needed, no gap known to me. N5 rests on the Gaussian inequality that the task allows to use; it is not proved again here.
**More than stated.** N2 holds on the same chains as N1, for every band; N7 holds for 1 < p < ∞ and with e^{−3} instead of ½; N3 has the same constant 2^{1+p−q} in both directions; the formula (5.1) for one R is an identity, and N6 also holds for r = d.
**Not claimed.** The proof of N1 and N2 is not quantitative: 2.2 uses duality, and M has to be extremely large when E f_pNf/(d·E|f|^p) is small. I give no bound for the size of the chain. The chain has unbounded weights π, and nothing is said about the discrete cube or other product chains.
**Standard facts used.** Hahn–Banach and the dual of ℓ^p, Farkas lemma, Tychonoff's theorem, Descartes' rule for exponential sums (proof indicated in 7.1), density of polynomials in L^p of the Gaussian measure, Jensen, Hölder. No paper was used.
**Numerical checks (not part of the proofs).** N1, N2: the eigenvalue equation on X_M (error below 1e−13). For p = 8, b = 4, d = 1.7 the best quotient E f_pNf/(d·E|f|^p) found in Spec_N[d,∞) falls from 0.53 (M = 10) to 0.27 (M = 160); the value without spectral condition is about 0.26. The same happens for the band [1.7,3.4] with p = 6. For small b−1 the effect is out of reach of a computation. N3: 4000 random chains, both directions. N5: 400 random examples with ψ(x) = erf(κx/√2), C = 1+κ². N6, N7: 3000 random examples each. No violation.
Finished: 31 December 2026, 00:18 Pacific.
