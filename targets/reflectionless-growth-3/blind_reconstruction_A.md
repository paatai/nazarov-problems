Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): k-reflectionless sums of point masses on the line (N060)

## 1. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1(a), existence and non-existence | VALID | Section 7 |
| Theorem 1(b), uniqueness up to an increasing affine map | VALID | Section 7 |
| Theorem 1(c), continuity in the weights | VALID | Section 7 |
| Theorem 1(d), finite systems: existence, uniqueness, inequality, convergence | VALID | Sections 3, 7 |
| Theorem 1, final statement (bijection) | VALID | Section 7 |
| Theorem 2, whole line | VALID | Section 8 |
| Corollary 3 | VALID | Section 9 |

No correction of the statements is needed. All proofs below are complete and use only the facts that the statements file allows.

**Status and times** (Pacific time, 22 December 2026). Start 11:36. Read: only `blind_statements_A.md` (md5 771ed7856f2b994140d0403f9009df96) and the rules. The hints file, the constructor's report, the sketch, audits, code of the folder and `reflectionless-growth-2` were not opened. Level 1 throughout. First version with complete proofs 11:44; numerical section 12:05; literature section 12:36; final version 12:37.

**Route in a few lines.** Write everything in the gaps d_i = p_{i+1} − p_i. The equations become F_i(d) = 0 with F_i homogeneous of degree −β, decreasing in d_i and increasing in all other gaps. This gives a maximum principle for ratios of gaps. The key lemma (Section 4) says more: if one passes from a linear external field to a convex one, the quotient of the gaps is monotone in the index. It is proved by a homotopy and a "stochastic monotonicity" property of the linearized system. Existence comes from finite systems with a linear confining field: neighbouring gaps are comparable with constants that depend only on the weights (Section 5), and a linear field cannot confine an infinite mass (Section 6).

## 2. The system for the gaps

Let Λ ⊂ ℤ be an interval (finite or infinite, at least two elements), w_j > 0 (j ∈ Λ), and x_j (j ∈ Λ) strictly increasing, without finite accumulation points if Λ is infinite. Gaps: d_i = x_{i+1} − x_i for i ∈ Λ′ = {i : i, i+1 ∈ Λ}. If Λ is infinite we always assume restricted growth: Σ w_j(1+|x_j|)^{−1−β} < ∞. Put φ(D;s) = D^{−β} − (D+s)^{−β} for D, s > 0, and

(2.1) F_i(d) = Σ_{j∈Λ} w_j[k(x_{i+1} − x_j) − k(x_i − x_j)] = (w_i + w_{i+1})d_i^{−β} − Σ_{j≠i,i+1} w_j φ(D_{ij}; d_i),

where D_{ij} is the distance of x_j from [x_i, x_{i+1}]: D_{ij} = d_{i+1} + … + d_{j−1} for j ≥ i+2 and D_{ij} = d_j + … + d_{i−1} for j ≤ i−1. The sum converges absolutely, since φ(D;s) ≤ βsD^{−1−β}.

φ(D;s) > 0 is strictly decreasing in D and strictly increasing in s. Hence:

(P1) F_i(sd) = s^{−β}F_i(d) for s > 0.
(P2) If d_l ≤ d′_l for all l and d_i = d′_i, then F_i(d) ≤ F_i(d′), with equality only if d = d′ (equality forces D_{ij} = D′_{ij} for all j, hence equality of all gaps).
(P3) F_i(d) ≤ (w_i + w_{i+1})d_i^{−β}.

By the criterion in the statements file, Σ w_jδ_{x_j} is k-reflectionless if and only if it has restricted growth and F_i(d) = 0 for all i ∈ Λ′ (Λ infinite).

## 3. Finite systems

Let Λ = {0, …, n}, n ≥ 1 (any finite interval is treated in the same way).

**Lemma 3.1.** The system Σ_{j≠i} w_jk(x_i − x_j) = x_i, 0 ≤ i ≤ n, has exactly one solution x_0 < … < x_n. Its gaps are the only solution d > 0 of F_i(d) = d_i, 0 ≤ i ≤ n−1.

Proof. On the closed cone {x_0 ≤ … ≤ x_n} let E(x) = ½Σw_ix_i² − (1−β)^{−1}Σ_{i<j}w_iw_j(x_j − x_i)^{1−β}. E is continuous and tends to ∞ at infinity, so it has a minimum. A point with x_a = x_{a+1} for some a is not a minimum: for h = (0, 1, …, n) and small t > 0, E(x+th) − E(x) ≤ Ct − (1−β)^{−1}w_aw_{a+1}t^{1−β} < 0. So the minimum is attained in the open cone, where ∂E/∂x_i = w_i[x_i − Σ_{j≠i}w_jk(x_i − x_j)]. In the open cone E is strictly convex (−t^{1−β} is convex for t > 0), so there is exactly one critical point. Differences of consecutive equations give F_i(d) = d_i. Conversely, if F_i(d) = d_i for all i, then Σ_jw_jk(x_i − x_j) − x_i does not depend on i, and exactly one translation makes it 0. ∎

**Lemma 3.2 (comparison).** Let v_i, v′_i > 0 and let d, d′ > 0 satisfy F_i(d) = v_id_i, F_i(d′) = v′_id′_i for 0 ≤ i ≤ n−1. Then min_l(v_l/v′_l) ≤ (d′_i/d_i)^{1+β} ≤ max_l(v_l/v′_l) for all i. In particular, for given v there is at most one solution.

Proof. Let M = max_i d′_i/d_i, attained at i. By (P2), (P1): v′_iMd_i = F_i(d′) ≤ F_i(Md) = M^{−β}v_id_i, so M^{1+β} ≤ v_i/v′_i. The lower bound follows by exchanging d and d′. ∎

## 4. The key lemma: monotone quotients

**Lemma 4.1.** Let Λ = {0, …, n}, let d > 0 satisfy F_i(d) = v_id_i with 0 < v_0 ≤ v_1 ≤ … ≤ v_{n−1}, and let e > 0 satisfy F_i(e) = αe_i with a constant α > 0. Then e_i/d_i is nondecreasing in i, 0 ≤ i ≤ n−1.

Proof. *Step 1: a path.* By (P1) we may multiply e by a constant, which changes α; so let α ≥ v_{n−1}. Put v_i(t) = (1−t)v_i + tα, 0 ≤ t ≤ 1, and look for d(t) with
(4.1) F_i(d(t)) = v_i(t)d_i(t), d(0) = d.
Let Q_i = F_i/d_i, a_{il} = (d_l/d_i)∂F_i/∂d_l for l ≠ i. For a C¹ curve d(t) write ρ_i = (log d_i)′. By Euler's identity Σ_ld_l∂F_i/∂d_l = −βF_i,
(4.2) dQ_i/dt = Σ_{l≠i}a_{il}(ρ_l − ρ_i) − (1+β)Q_iρ_i, a_{il} ≥ 0.
At a solution of (4.1) Q_i = v_i(t) > 0, so the matrix on the right of (4.2) is strictly diagonally dominant and invertible. By the implicit function theorem the set of t for which (4.1) is solvable is open in [0,1] and the solution (unique by Lemma 3.2) is C¹ in t. By Lemma 3.2 d(t) stays in a fixed compact subset of (0,∞)^n, so this set is closed. Hence d(t) exists on [0,1], and d(1) = e by uniqueness. It remains to show that ρ_i(t) is nondecreasing in i for every t; then log(e_i/d_i) = ∫_0^1ρ_i dt is nondecreasing.

*Step 2: signs.* Fix t. By (4.2) and (4.1), with v_i = v_i(t) and v̇_i = α − v_i(0) ≥ 0,
(4.3) Σ_{l≠i}a_{il}(ρ_l − ρ_i) = v̇_i + (1+β)v_iρ_i.
At an index i where ρ is maximal the left side is ≤ 0, so ρ_i ≤ 0. Hence ρ_l ≤ 0 for all l. Moreover v_i is nondecreasing and v̇_i is nonincreasing in i.

*Step 3: monotonicity of the rates.* Let x be the points with the gaps d(t). From (2.1),
∂F_i/∂d_l = βΣ_{j≥l+1}w_j[(x_j − x_{i+1})^{−1−β} − (x_j − x_i)^{−1−β}] for l > i,
∂F_i/∂d_l = βΣ_{j≤l}w_j[(x_i − x_j)^{−1−β} − (x_{i+1} − x_j)^{−1−β}] for l < i.
Summation over l gives
T_i(k) := Σ_{l≥k}a_{il} = β(1+β)Σ_{j≥k+1}w_j(x_j − x_k)·avg_{y∈[x_i,x_{i+1}]}(x_j − y)^{−2−β} for k > i,
S_i(k) := Σ_{l≤k}a_{il} = β(1+β)Σ_{j≤k}w_j(x_{k+1} − x_j)·avg_{y∈[x_i,x_{i+1}]}(y − x_j)^{−2−β} for k < i.
So for i < i′:
(4.4) T_i(k) ≤ T_{i′}(k) for k > i′, and S_{i′}(k) ≤ S_i(k) for k < i.

*Step 4: conclusion.* Suppose that ρ is not nondecreasing. Let M = max{ρ_l − ρ_{l′} : l ≤ l′} > 0 be attained at i < i′. Then
(4.5) ρ_l ≤ ρ_{l′} + M for l ≤ l′; ρ_l ≥ ρ_{i′} for l > i; ρ_l ≤ ρ_i for l < i′
(the last two: compare the pairs (i,l) and (l,i′) with (i,i′)).
*Jumps to the right.* We claim Σ_{l>i}a_{il}(ρ_l − ρ_i) ≤ Σ_{l>i′}a_{i′l}(ρ_l − ρ_{i′}). For i < l ≤ i′ we have ρ_l ≤ ρ_{i′} + M = ρ_i, so these terms on the left are ≤ 0. For l > i′ let g_l = min_{l′≥l}ρ_{l′} − ρ_{i′}. By (4.5) g_l ≥ 0, and g_l is nondecreasing in l, and ρ_l − ρ_i ≤ g_l + ρ_{i′} + M − ρ_i = g_l. By Abel summation and (4.4), Σ_{l>i′}a_{il}g_l ≤ Σ_{l>i′}a_{i′l}g_l ≤ Σ_{l>i′}a_{i′l}(ρ_l − ρ_{i′}).
*Jumps to the left.* We claim Σ_{l<i}a_{il}(ρ_l − ρ_i) ≤ Σ_{l<i′}a_{i′l}(ρ_l − ρ_{i′}). For i ≤ l < i′, ρ_l ≥ ρ_i − M = ρ_{i′}, so these terms on the right are ≥ 0. For l < i let h_l = ρ_i − max_{l′≤l}ρ_{l′}. By (4.5) h_l ≥ 0, h_l is nonincreasing in l, and ρ_l − ρ_{i′} ≥ max_{l′≤l}ρ_{l′} − M − ρ_{i′} = −h_l. By Abel summation and (4.4), Σ_{l<i}a_{i′l}h_l ≤ Σ_{l<i}a_{il}h_l ≤ Σ_{l<i}a_{il}(ρ_i − ρ_l).
Adding the two claims and using (4.3),
v̇_i + (1+β)v_iρ_i ≤ v̇_{i′} + (1+β)v_{i′}ρ_{i′}.
But v̇_i ≥ v̇_{i′}, and v_iρ_i − v_{i′}ρ_{i′} = v_i(ρ_i − ρ_{i′}) + (v_i − v_{i′})ρ_{i′} ≥ v_iM > 0 because v_i ≤ v_{i′} and ρ_{i′} ≤ 0. This is a contradiction. ∎

## 5. Local bounds and passage to the limit

**Lemma 5.1 (neighbouring gaps).** Let F_i(d) ≥ 0 for some i ∈ Λ′. If i+2 ∈ Λ, then d_{i+1} ≥ c·d_i, and if i−1 ∈ Λ, then d_{i−1} ≥ c·d_i, where c > 0 depends only on β and w_{i−1}, …, w_{i+2}.

Proof. By (2.1) (w_i+w_{i+1})d_i^{−β} ≥ w_{i+2}φ(d_{i+1};d_i), that is ψ(d_{i+1}/d_i) ≤ (w_i+w_{i+1})/w_{i+2} with ψ(r) = r^{−β} − (1+r)^{−β}, and ψ decreases from ∞ to 0. The other case is the same. ∎

**Lemma 5.2 (limits).** Let Λ = ℤ_{≥0} or Λ = ℤ, let Λ_N ↑ Λ be finite intervals containing 0, 1, let Σ_{j>0}w_j = ∞, and Σ_{j<0}w_j = ∞ if Λ = ℤ. Let d^{(N)} be the gaps of the solution of Lemma 3.1 for Λ_N, and δ^{(N)} = d^{(N)}/d_0^{(N)}. Then every subsequence has a subsequence along which δ_i^{(N)} → D_i ∈ (0,∞) for every i ∈ Λ′. The points z_j with z_0 = 0 and the gaps D_i satisfy z_j → ∞ (j → ∞), z_j → −∞ (j → −∞, if Λ = ℤ), Σw_jδ_{z_j} has restricted growth, and there is λ ≥ 0 with F_i(D) = λD_i for all i ∈ Λ′.

Proof. By (P1), F_i^{Λ_N}(δ^{(N)}) = λ_Nδ_i^{(N)} with λ_N = (d_0^{(N)})^{1+β} > 0, and λ_N ≤ w_0 + w_1 by (P3) with i = 0. By Lemma 5.1, applied at i and at i+1, δ_{i+1}^{(N)}/δ_i^{(N)} lies between two positive constants that do not depend on N (for N ≥ N(i)). So we can choose a subsequence with δ_i^{(N)} → D_i ∈ (0,∞) for all i, and λ_N → λ_∞. Let z_j^{(N)} be the points with z_0^{(N)} = 0; z_j^{(N)} → z_j.
Equation i = 0: with H(z) = | |z−1|^{−β} − |z|^{−β} |,
(5.1) Σ_{j∈Λ_N, j≠0,1}w_jH(z_j^{(N)}) ≤ w_0 + w_1.
By Fatou's lemma Σ_{j≠0,1}w_jH(z_j) ≤ w_0+w_1. H is bounded below by a positive constant on bounded subsets of ℝ∖[0,1]; since the sums of the weights are infinite and z_j is monotone, z_j → ∞ and z_j → −∞ as claimed. Since H(z) ≥ c|z|^{−1−β} for |z| ≥ 1, z > 1 or z < 0, we get restricted growth, and also Θ_N(J) := Σ_{j∈Λ_N,|j|>J}w_j|z_j^{(N)}|^{−1−β} ≤ C for J ≥ J₀ and large N. Passing to a further subsequence, Θ_N(J) → Θ(J) for every J ≥ J₀. Θ is nonincreasing; let τ = lim_JΘ(J) ≥ 0.
Fix i. For |j| > J the j-th term of F_i^{Λ_N}(δ^{(N)}) is −w_jβδ_i^{(N)}|z_j^{(N)}|^{−1−β}(1+ε), |ε| ≤ C_i/|z_j^{(N)}|, because z_i^{(N)}, z_{i+1}^{(N)} are bounded; and |z_j^{(N)}| ≥ min(|z_J^{(N)}|, |z_{−J}^{(N)}|), which tends to min(|z_J|,|z_{−J}|) as N → ∞ (only z_J if Λ = ℤ_{≥0}). Let N → ∞ and then J → ∞ in F_i^{Λ_N}(δ^{(N)}) = λ_Nδ_i^{(N)}: F_i(D) − βτD_i = λ_∞D_i. So λ = λ_∞ + βτ. ∎

## 6. A linear field cannot confine an infinite mass

**Lemma 6.1.** Let Λ = ℤ_{≥0} or ℤ, let z_j be as in Section 2 with z_0 = 0, z_j → ∞ (j → ∞), restricted growth and Σ_{j≥0}w_j = ∞. If F_i(D) = λD_i for all i ∈ Λ′, i ≥ 0, then λ ≤ 0.

Proof. Summing F_0, …, F_{i−1} we get λz_i = Σ_jw_j[k(z_i − z_j) + k(z_j)] for i ≥ 0. Multiply by w_i and sum over 0 ≤ i ≤ n. The terms with 0 ≤ j ≤ n give Σ_{i,j≤n}w_iw_jk(z_i−z_j) = 0 and W_nS_n, where W_n = Σ_{i=0}^nw_i, S_n = Σ_{j=1}^nw_jz_j^{−β}. For j > n, k(z_i−z_j)+k(z_j) = z_j^{−β} − (z_j−z_i)^{−β} ≤ 0. For j < 0, k(z_i−z_j)+k(z_j) = (z_i+|z_j|)^{−β} − |z_j|^{−β} ≤ 0. Hence
(6.1) λm_n ≤ S_n, m_n = W_n^{−1}Σ_{i=0}^nw_iz_i.
Suppose λ > 0. Restricted growth gives S_n = o(z_n): S_n ≤ Σ_{j≤J}w_jz_j^{−β} + z_nΣ_{j>J}w_jz_j^{−1−β} (sums over j ≥ 1). Let G(R) = Σ_{j≥0,z_j≤R}w_j and fix K > 2^{1/β}.
Case 1: G(z_n/K) ≤ W_n/2 for infinitely many n. For these n, m_n ≥ z_n/(2K), and (6.1) contradicts S_n = o(z_n).
Case 2: G(z_n/K) > W_n/2 for all n ≥ n_0, z_{n_0} > 0. For R ∈ [z_n,z_{n+1}), n ≥ n_0, G(R) = W_n < 2G(z_n/K) ≤ 2G(R/K). So G(K^mR_0) ≤ 2^mG(R_0) with R_0 = z_{n_0}, and Σ_{z_j≥R_0}w_jz_j^{−β} ≤ Σ_{m≥0}G(K^{m+1}R_0)(K^mR_0)^{−β} ≤ 2G(R_0)R_0^{−β}Σ_m(2K^{−β})^m < ∞. So S_n is bounded. But m_n → ∞, because m_n ≥ R(W_n − G(R))/W_n → R for every R. This contradicts (6.1). ∎

## 7. Proof of Theorem 1

Let D(w) denote gaps normalized by D_0 = 1. For n ≥ 1 let δ^{(n)} be the normalized gaps of the solution of Lemma 3.1 for Λ_n = {0, …, n}: δ_i^{(n)} = (x_{i+1}^{(n)}−x_i^{(n)})/(x_1^{(n)}−x_0^{(n)}).

**(a), existence.** If Σw_j = ∞, Lemma 5.2 (Λ = ℤ_{≥0}) gives, along a subsequence, δ^{(n)} → D̂ with F_i(D̂) = λD̂_i, λ ≥ 0, and Lemma 6.1 gives λ = 0. The points z_j with the gaps D̂_i tend to ∞, there is restricted growth, and F_i(D̂) = 0 for all i, so Σw_jδ_{z_j} is k-reflectionless.
**(a), non-existence.** If Σw_j < ∞ and such points existed, we would have a finite k-reflectionless measure with infinitely many atoms, against the quoted fact.

**(7.1) Comparison with any solution.** Let p_0 < p_1 < … → ∞ and let Σw_jδ_{p_j} be k-reflectionless, D_i = (p_{i+1}−p_i)/(p_1−p_0). Then δ_i^{(n)} ≥ D_i for all n ≥ i+1.
Proof. Fix n and restrict to the first n+1 points. By F_i(D) = 0, F_i^{Λ_n}(D_0,…,D_{n−1}) = v_iD_i with v_i = D_i^{−1}Σ_{j>n}w_j[(p_j−p_{i+1})^{−β} − (p_j−p_i)^{−β}] (after the normalization p_1 − p_0 = 1), that is v_i = βΣ_{j>n}w_j·avg_{y∈[p_i,p_{i+1}]}(p_j−y)^{−1−β}. So 0 < v_0 ≤ … ≤ v_{n−1} < ∞. The gaps δ^{(n)} satisfy F_i^{Λ_n}(δ^{(n)}) = αδ_i^{(n)} with a constant α > 0. By Lemma 4.1 δ_i^{(n)}/D_i ≥ δ_0^{(n)}/D_0 = 1. ∎

**(b).** Let D be the normalized gaps of any solution. By (7.1) and the convergence along the subsequence, D̂_i ≥ D_i for all i, and D̂_0 = D_0 = 1. Since F_0(D̂) = 0 = F_0(D), the equality case of (P2) gives D̂ = D. So the normalized gaps are unique, which is (b): q_j = a + bp_j with b = (q_1−q_0)/(p_1−p_0), a = q_0 − bp_0. ∎

**(d).** Existence and uniqueness for finite n is Lemma 3.1. The inequality is (7.1) with D = the gaps of P(w). By Lemma 5.2, Lemma 6.1 and (b), every subsequence of δ^{(n)} has a subsequence that converges to P_{i+1}(w)−P_i(w) for every i. Hence the whole sequence converges. ∎
(Lemma 4.1 also shows that δ_i^{(n)} is nonincreasing in n: the first n+1 points of x^{(n+1)} satisfy F_i^{Λ_n} = v_id_i with v_i = 1 + βw_{n+1}avg_{[x_i,x_{i+1}]}(x_{n+1}−y)^{−1−β}, which is nondecreasing in i.)

**(c).** Let w^{(m)} → w coordinatewise, all sums infinite. For fixed n, δ_i^{(n)} depends continuously on (w_0,…,w_n) (implicit function theorem with (4.2), and uniqueness). By (d), for n ≥ i+1, limsup_m(P_{i+1}−P_i)(w^{(m)}) ≤ lim_mδ_i^{(n)}(w^{(m)}) = δ_i^{(n)}(w); let n → ∞. So limsup_mP_j(w^{(m)}) ≤ P_j(w) for every j. Let z_j* be the limits along a subsequence for which all P_j(w^{(m)}) converge; 1 ≤ z_j* ≤ P_j(w) for j ≥ 1. The equation i = 0 is Σ_{j≥2}w_jη(P_j(w)) = w_0+w_1 with η(z) = (z−1)^{−β} − z^{−β}, which is continuous and strictly decreasing from [1,∞) to (0,∞], η(1) = ∞. The same equation holds for w^{(m)}, and Fatou's lemma gives Σ_{j≥2}w_jη(z_j*) ≤ w_0+w_1 = Σ_{j≥2}w_jη(P_j(w)). As η(z_j*) ≥ η(P_j(w)) for each j and the sums are finite, z_j* = P_j(w) for all j ≥ 2. So P_j(w^{(m)}) → P_j(w). ∎

**Bijection.** The map is well defined by (a) and the affine invariance, and injective because the measure determines its atoms in increasing order and their masses. It is onto: a k-reflectionless measure whose support is infinite, bounded below and without finite accumulation points is Σ_{j≥0}w_jδ_{p_j} with p_0 < p_1 < … → ∞, w_j > 0; Σw_j = ∞ by (a), and p_j = p_0 + (p_1−p_0)P_j(w) by (b). ∎

## 8. Proof of Theorem 2

Apply Lemma 5.2 with Λ = ℤ, Λ_N = {−N, …, N}. It gives points z_j → ±∞ (j → ±∞) with restricted growth and F_i(D) = λD_i for all i ∈ ℤ, λ ≥ 0. By Lemma 6.1 (which uses only the indices i ≥ 0 and the infinite mass on the right) λ = 0. So Σ_{j∈ℤ}w_jδ_{z_j} is k-reflectionless. ∎

## 9. Proof of Corollary 3

Choose an isometry of ℝ^d that maps L + tv to ℝ^{d−1}×{t}. It maps Σw_jℋ^{d−1}|_{L+p_jv} to m_{d−1}⊗Σw_jδ_{p_j}. The s-Riesz transform commutes with isometries (translations and rotations/reflections act on the vector values by the linear part), so the property "reflectionless" is preserved. By the quoted fact the measure is reflectionless if and only if Σw_jδ_{p_j} is k-reflectionless. Theorem 1(a) with a translation gives existence with p_0 = 0; by Theorem 1(b) two such sequences satisfy q_j = a + bp_j, and p_0 = q_0 = 0 gives a = 0. ∎

## 10. Numerical checks (evidence only, no part of a proof)

`code_blind_A/check_A.py`, output `check_A.txt`. The finite systems are solved to relative residuals below 2·10^{−13}.
- β ∈ {0.1, 0.5, 0.9}, 26 weights, log-uniform in [e^{−3}, e^{3}], six samples each, n = 3, 6, 12, 25: δ_i^{(n)} is nonincreasing in n in every case, and the quotients δ_i^{(n)}/δ_i^{(n′)} (n < n′) are strictly increasing in i in every case.
- Lemma 4.1 with 15 gaps and random nondecreasing v (log-uniform in [e^{−3}, e^{3}]): e_i/d_i is increasing in all 20 cases. Control: with the same values v_i in random order the monotonicity fails (largest decrease by a factor 13 for β = 0.2 and 2.3 for β = 0.7). So the monotonicity of v is really used.
- w = (1,1,1,…), β = 1/2, n = 25, …, 400: δ_i^{(n)} decreases to a limit (i = 1: 0.88729, 0.88297, 0.88061, 0.87930, 0.87856), and the coefficient λ_n of the linear field decreases slowly (0.98, 0.85, 0.74, 0.64, 0.56), in agreement with λ_n → 0.

## 11. Literature

Searched 12:35–12:36, after the proofs of the three reports had been written; four searches and the texts they returned. No text from a copy of this repository appeared in the results.

Verdict: I did not find the statements in the literature (a short search, not a proof of novelty). The closest texts:
- B. Jaye, F. Nazarov, M. C. Reguera, X. Tolsa, The Riesz transform of codimension smaller than one and the Wolff energy, arXiv:1602.02821: for s ∈ (d−1,d) the measures m_d, ℋ^{d−1}|_L and Σ_{j∈ℤ}ℋ^{d−1}|_{L+jv} are given as examples of reflectionless measures, and a full description of the reflectionless measures is called "an interesting open problem".
- A. Georgakopoulos, M. N. Kolountzakis, On particles in equilibrium on the real line, Proc. Amer. Math. Soc. 145 (2017): identical particles on the whole line, repelling force a strictly decreasing function of the distance, finite one-sided forces. If a gap of maximal or minimal length exists, the configuration is an arithmetic progression (Theorem 1). This is the maximum principle for the gaps, here (P2) of report A.
- arXiv:2610.06944 (October 2026): identical particles, force |t|^{−s} with 1 < s ≤ 2: every equilibrium is an arithmetic progression. The proof uses recurrence of a random walk with long-range jumps. The paper says that s ≤ 1 is not covered.
In our problem 0 < β < 1: already for equally spaced points the one-sided forces are infinite and only their differences converge, and the corresponding random walk on equally spaced points is transient (jump probabilities of order |j|^{−1−β}). I found nothing on prescribed unequal masses on a half-line (Theorem 1) or on the whole line (Theorem 2).
