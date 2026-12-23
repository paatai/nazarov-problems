Curated by Paata Ivanisvili

# Blind reconstruction A, level 1 — semi-one-sided uniqueness, sparse heads at lacunary distances (N134)

22 December 2026, PT. Statements read at 04:40. The proofs of all claims were complete on paper before 05:05; Sections 1–7 were written after that and before any search of the literature (Section 9). Section 8, an addition, was found during that search, at 05:26–05:40; its proofs use nothing from the literature except Privalov's theorem.
Read: `blind_statements_A.md`, and of `paper/semi-one-sided` only Lemmas 2.1, 2.3 and 2.6, which the statements file names. Nothing else in this folder, in the other folders `semi-one-sided*`, on the sheet or in the git history was opened. No hints file was opened, and I did not look whether there is one.

## 1. Verdict

| Claim | Verdict | Remark |
|---|---|---|
| T1, L = 0 | **VALID** | complete own proof (Section 3) |
| T1, L ≥ 1 | **VALID** | complete own proof; the condition for i = r is not needed |
| T2, ratio θ | **VALID** | from T1 |
| T2, k_i = ⌊(3/2)^i⌋ | **VALID** | r = 4 works, r = 3 does not satisfy the hypothesis of T1 |
| T3 | **VALID** | from T1 and Lemma R. The explicit values are correct; the smaller C* = 16(R(θ)+3) log 2 and the larger c < 1/(4(R(θ)+3)) are also enough |
| T4 | **VALID** | from T2. The condition on the measure is not needed: \|{f = 0}\| > 0 is enough (Section 8, complete proof) |

No correction of a statement is needed.

**Route.** The weight ρ^{−2}χ_F + χ_{𝕋∖F} turns T1 into a question on the distance of the constant 1 from the span of a few explicit polynomials C_j. This distance is a quotient of two Gram determinants. The upper one is estimated by degrees, the lower one by norms. The quotient telescopes under the separation condition, so only r factors remain, whatever n is.

## 2. Three lemmas

Norms and scalar products are those of L²(𝕋). For linearly independent p_1, …, p_m let D(p_1,…,p_m) be the determinant of their Gram matrix. In every order
D(p_1,…,p_m) = Π_i dist(p_i, span{p_l : l < i})². (2.1)

Let u = Σ_{l≥0} u_l z^l ∈ H^∞, u_0 = 1, ‖u‖_∞ ≤ K. For j ≥ 0 let

C_j = Σ_{m=0}^{j} u_{j−m} z^m,  s(j) = (Σ_{l=0}^{j} |u_l|²)^{1/2}.

So C_0 = 1, C_j has degree j and leading coefficient 1, ‖C_j‖ = s(j), and s is nondecreasing with 1 ≤ s ≤ ‖u‖_2 ≤ K.

**Lemma 1.** Let L ≥ 0, L = k_0 < k_1 < … < k_n be integers and J = {1,…,L} ∪ {k_1,…,k_n}. Let D_L = D(C_1,…,C_L), D_0 = 1. Then

dist(1, span{C_j : j ∈ J})² ≥ D_L^{−1} Π_{i=1}^{n} s(k_i−k_{i−1}−1)² / s(k_i)².

*Proof.* The C_j are linearly independent, because their degrees are different. By (2.1) the left side is D(C_0, (C_j)_{j∈J}) / D((C_j)_{j∈J}).
Numerator: take the order C_0, C_1, …, C_L, C_{k_1}, …, C_{k_n}. The matrix of C_0,…,C_L in the basis 1, z, …, z^L is triangular with diagonal 1, so D(C_0,…,C_L) = 1. All polynomials before C_{k_i} have degree at most k_{i−1}. So the distance of C_{k_i} from their span is at least the norm of the part of C_{k_i} in the degrees k_{i−1} < m ≤ k_i. The coefficients there are u_0, …, u_{k_i−k_{i−1}−1}, and the norm is s(k_i−k_{i−1}−1).
Denominator: in the order C_1,…,C_L,C_{k_1},…,C_{k_n} the distance of C_{k_i} from the preceding span is at most ‖C_{k_i}‖ = s(k_i). ∎

**Lemma 2.** Let r ≥ 1 and k_i − k_{i−1} > k_{i−r} for all r < i ≤ n. Then Π_{i=1}^{n} s(k_i)/s(k_i−k_{i−1}−1) ≤ K^r.

*Proof.* Let a = log s; a is nondecreasing and 0 ≤ a ≤ log K. For i > r we have k_i−k_{i−1}−1 ≥ k_{i−r}, so a(k_i−k_{i−1}−1) ≥ a(k_{i−r}); for i ≤ r we use a ≥ 0. So the logarithm of the product is at most Σ_{i=1}^{n} a(k_i) − Σ_{i=1}^{n−r} a(k_i) (the second sum is empty if n ≤ r). At most r terms remain, each at most log K. ∎

**Lemma 3.** If u has no zeros in the disc and L ≥ 1, then D_L ≤ 4^L K⁴.

*Proof.* Let 1/u = Σ_{j≥0} q_j z^j, q_0 = 1, and p = Σ_{m=0}^{L} \bar{q_m} z^m. For 1 ≤ j ≤ L, ⟨C_j, p⟩ = Σ_{m=0}^{j} u_{j−m} q_m = 0, the coefficient of z^j in u·u^{−1}. So p spans the orthogonal complement of the L-dimensional space span{C_1,…,C_L} in the space of polynomials of degree ≤ L, and dist(1, span{C_1,…,C_L}) = |⟨1,p⟩|/‖p‖ = 1/‖p‖. Since D(C_0,…,C_L) = 1, (2.1) gives D_L = ‖p‖² = Σ_{j≤L} |q_j|².
The function log(K/|u|) is harmonic in the disc and nonnegative, with the value log K at 0. By Harnack's inequality it is at most 3 log K on |z| = ½; so |1/u| ≤ K² there. Parseval's identity on this circle gives Σ_j |q_j|² 4^{−j} ≤ K⁴, hence Σ_{j≤L} |q_j|² ≤ 4^L K⁴. ∎

## 3. Proof of T1

**Lemma 4.** In setting (S) let J = {1,…,L} ∪ {k_1,…,k_n} and K = ρ^{−(1−ν)}. There is an outer function u with u(0) = 1, ‖u‖_∞ ≤ K and

|ĥ(N)| ≤ √2 ρ^ν / dist(1, span{C_j : j ∈ J}).

*Proof.* Choose a measurable F_0 ⊂ F with |F_0| = ν. Let v be the outer function with |v| = ρ^{−1} on F_0 and |v| = 1 on 𝕋∖F_0, v(0) > 0. Then v ∈ H^∞, v(0) = exp ∫log|v| = ρ^{−ν}. Let u = v/v(0); so |u| ≤ ρ^{−1+ν} = K.
Let g = z^{−N}h on 𝕋. So ĝ(q) = ĥ(N+q), and for q < 0 we have ĝ(q) ≠ 0 only if −q ∈ J. Moreover

‖gv‖² = ρ^{−2}∫_{F_0}|h|² + ∫_{𝕋∖F_0}|h|² ≤ 2.

For m ≥ 0 the Fourier coefficient of gv at −m is Σ_{q≤−m} ĝ(q) v̂(−m−q) = v(0) Σ_{j∈J∪{0}, j≥m} ĝ(−j) u_{j−m}, a finite sum. This is v(0) times the coefficient of z^m in P = Σ_{j∈J∪{0}} ĝ(−j) C_j. By Bessel's inequality v(0)²‖P‖² ≤ 2. As C_0 = 1, ‖P‖ ≥ |ĝ(0)|·dist(1, span{C_j : j ∈ J}). Since ĝ(0) = ĥ(N), the claim follows. ∎

**Proof of T1.** Under the hypothesis of T1, k_i − k_{i−1} > κ_{i−r} = k_{i−r} for i > r. By Lemmas 4, 1 and 2

|ĥ(N)| ≤ √2 ρ^ν · D_L^{1/2} · K^r.

If L = 0, this is √2 ρ^{ν−r(1−ν)}. If L ≥ 1, then D_L^{1/2} ≤ 2^L K² by Lemma 3 (an outer function has no zeros), and we get √2·2^L ρ^{ν−(r+2)(1−ν)}. ∎

**Remarks.** (a) For L ≥ 1 only the conditions with i > r were used. So T1 holds without the condition k_r − k_{r−1} > L. (b) If n = 0, then the factor K^r is absent. For n < r it is K^n. (c) If the condition for i = r is used too, then the bound for L ≥ 1, n ≥ r improves by the factor 1/s(L) ≤ 1. (d) With r = n the hypothesis holds for all heads if L = 0, so the bound √2 ρ^{ν−n(1−ν)} is true for every set of n heads. (e) For ρ = 1 the bounds are trivial, since |ĥ(N)| ≤ 1.

## 4. Proof of T2

(1) Let r = R(θ), L = 0. For i > r, k_i − k_{i−1} ≥ (θ−1)k_{i−1} ≥ (θ−1)θ^{r−1}k_{i−r} > k_{i−r}. For i ≤ r we have k_i − k_{i−1} > 0 = κ_{i−r}, with k_0 = 0. So T1 applies with this r.

(2) Let k_i = ⌊(3/2)^i⌋, that is, 1, 2, 3, 5, 7, 11, 17, 25, 38, …. These numbers increase strictly: (3/2)^{i+1} − (3/2)^i = ½(3/2)^i ≥ 1 for i ≥ 2, and k_1 < k_2. For i ≥ 5 let y = (3/2)^{i−4} ≥ 3/2. Then

k_i − k_{i−1} > (3/2)^i − 1 − (3/2)^{i−1} = (27/16)y − 1 ≥ y ≥ k_{i−4},

because (11/16)y ≥ 33/32 > 1. So T1 applies with r = 4 and L = 0. (With r = 3 the condition fails for i = 5: 7−5 = 2 = k_2.) ∎

## 5. Proof of T4

Let R = R(θ). We may assume ‖f‖ ≤ 1 and |{f = 0}| < 1. Let F = {f = 0} and choose ν with R/(R+1) < ν < 1, ν ≤ |F|. Then η := ν − R(1−ν) = (R+1)ν − R > 0.

*All coefficients f̂(−q_i) vanish.* Fix i. For n > i (if Q is finite, take n equal to the last index, or n = i if i is the last index) let T_n = Σ_{j>n} f̂(−q_j)z^{−q_j} and h = z^{q_n}(f − T_n). Then h ∈ H², ‖h‖ ≤ 1, and h = −z^{q_n}T_n on F. So ∫_F|h|² ≤ ‖T_n‖² ≤ ρ_n² with some 0 < ρ_n ≤ 1, ρ_n → 0 (for finite Q every ρ_n ∈ (0,1] is allowed).
Let N = q_n − q_i. If p < N and ĥ(p) ≠ 0, then p = q_n − q_j with i < j ≤ n, that is, N − p = q_j − q_i. So we are in setting (S) with L = 0 and the heads k_l = q_{i+l} − q_i, 1 ≤ l ≤ n−i, k_{n−i} = N. For b' ≥ b > q ≥ 0 we have (b'−q)/(b−q) ≥ b'/b; so k_{l+1} ≥ θk_l. By T2, |f̂(−q_i)| = |ĥ(N)| ≤ √2 ρ_n^η → 0.
(If i is the last index of a finite Q, there are no heads and N = 0. Then h = z^{q_i}f ∈ H² vanishes on F, which has positive measure, and so f = 0 at once.)

*End.* So f̂(m) = 0 for all m < 0, that is, f ∈ H². Since f = 0 on a set of positive measure, f = 0. ∎

## 6. Proof of T3

Let r = R(θ) and M = r+3. We prove T3 with any c < 1/(4M) and with C* = 16M log 2.

Since (θ−1)θ^{r−1} > 1, there is θ' ∈ (1,θ) with (θ'−1)θ'^{r−1} > 1. Suppose that f ≠ 0. The hypothesis is homogeneous, so let ‖f‖ = 1. By Lemma R(i) there are E_k with |E_k| ≤ a_k and ∫_{ℝ∖E_k}|f|² = α_f(a_k) → 0. By Lemma R(ii) it is enough to show for every fixed λ ∈ ℝ that

∫_{E_k} f(x)e(−λx)dx → 0 (k → ∞). (6.1)

**The data for Lemma R(iii).** Let f_λ(x) = f(x)e(−λx); then f̂_λ(ξ) = f̂(ξ+λ). Let I_i = [t_{k,i}, t_{k,i}+ℓ_{k,i}], a = Ma_k and Λ = Λ_k + |λ|.
*A finite union.* If there are infinitely many i, then the sets ⋃_{i>i_0} I_i decrease to a null set as i_0 → ∞: either all I_i are {0}, or t_{k,i} → ∞ because t_{k,i+1} ≥ θ(t_{k,i}+ℓ_{k,i}). As f̂ ∈ L², there is i_0 = i_0(k) such that the integral of |f̂|² over ⋃_{i>i_0}(−I_i) is at most e^{−(C+1)a_kΛ_k}.
Let Σ_far = (−∞,−Λ) ∩ ⋃_{i≤i_0}(−I_i−λ), a set of finite measure. If ξ < −Λ and ξ ∉ Σ_far, then η = ξ+λ < −Λ_k, and η ∉ −I_i for i ≤ i_0. So with

δ := α_f(a_k) + ∫_{ℝ_−∖Σ_k}|f̂|² + e^{−(C+1)a_kΛ_k} > 0

we have ∫_{ℝ∖E_k}|f_λ|² + ∫_{(−∞,−Λ)∖Σ_far}|f̂_λ|² ≤ δ, and e^{Ca_kΛ_k}δ → 0. Let k be so large that δ ≤ ½, L := ⌊4aΛ⌋ ≥ 1, ρ² := (5/3)δ ≤ 1, and (θ−θ')Λ_k ≥ (θ−1)|λ|.

Lemma R(iii) for f_λ, a = Ma_k, E = E_k (|E_k| ≤ a_k ≤ a), Λ, Σ_far and δ gives ω, F, ℳ, h, D, B. Let ν = 1 − 1/(2M). Then |F| ≥ 1 − ω|E_k| ≥ 1 − a_k/(2Ma_k) = ν. Let {k_1 < … < k_n} = {|m| : m ∈ ℳ} and N = D ≥ 1. Then k_1 > L, k_n ≤ N, L ≤ N, and h has below N only the coefficients at N − k_i and those in the block N−L, …, N−1. So (S) holds, and ĥ(N) = B̂(L).

**The heads are lacunary.** Since k_l ≥ L+1 > 4aΛ and ω ≥ 1/(4a), we have k_lω > Λ. Since −k_lω ∈ Σ_far, there is i(l) ≤ i_0 with k_lω − λ ∈ I_{i(l)}. *Different l have different i(l):* if k ≠ k' are integers and kω−λ, k'ω−λ lie in one I_i, then ω ≤ ℓ_{k,i} ≤ c/a_k < 1/(4Ma_k) ≤ ω, a contradiction. *i(l) increases:* t_{k,i+1} ≥ t_{k,i}+ℓ_{k,i} for all i. So with i = i(l)

k_{l+1}ω − λ ≥ t_{k,i(l+1)} ≥ t_{k,i+1} ≥ θ(t_{k,i}+ℓ_{k,i}) ≥ θ(k_lω − λ),

that is, k_{l+1}ω ≥ θk_lω − (θ−1)λ ≥ θ'k_lω, because (θ−θ')k_lω ≥ (θ−θ')Λ_k ≥ (θ−1)|λ|. So k_{l+1} ≥ θ'k_l. Hence for i > r

k_i − k_{i−1} ≥ (θ'−1)θ'^{r−1}k_{i−r} > k_{i−r}.

**End.** By T1 in the form of Remark (a), with ν − (r+2)(1−ν) = 1 − (r+3)/(2M) = ½,

|B̂(L)| = |ĥ(N)| ≤ √2·2^L·ρ^{1/2} ≤ √2·2^{4Ma_k(Λ_k+|λ|)}(5δ/3)^{1/4}.

With the last inequality of Lemma R(iii) and δ ≤ e^{−Ca_kΛ_k} for large k,

log|∫_{E_k}f(x)e(−λx)dx| ≤ O(1) + ½ log a_k + 4M(log 2)a_k|λ| − (C/4 − 4M log 2)a_kΛ_k → −∞,

because C > 16M log 2, a_k → ∞ and Λ_k → ∞. This is (6.1). So f = 0, a contradiction. ∎

**The explicit values in the statement.** Let θ'' = (1+θ)/2 and r_0 = min{r ≥ 2 : (θ''−1)θ''^{r−1} > 2}. The number (θ−1)θ^{r−1} increases with θ, so r_0 ≥ R(θ'') ≥ R(θ). Hence 1/(8(r_0+3)) < 1/(4(R(θ)+3)) and 16(r_0+3)θ'' log 2 ≥ 16(R(θ)+3) log 2. So the values c = 1/(8(r_0+3)) and C* = 16(r_0+3)θ'' log 2 are admissible.
**Imported.** Only Lemma R. Its parts are Lemmas 2.1(ii), 2.3 and 2.6 (with u = u_3 = ¼) of the paper; I compared the statements word by word. The proof of Lemma 2.6 uses Lemma 2.2 there, which I did not read, because it is not named in the statements file.

## 7. Tests (evidence only)

`code_blind_A/check_T1.py`, output `check_T1.txt`.
- A. For F a union of 1 or 3 arcs, ν = 0.9 and 0.97, ρ = 0.1 and 0.001, and 12 sets of heads (L = 0, 1, 2), 96 cases in all, the supremum of |ĥ(N)| under ρ^{−2}∫_F|h|² + ∫_{𝕋∖F}|h|² ≤ 2 was computed from the inverse of a Toeplitz matrix, for h of degree at most N+14. It never exceeds the bound of T1; the largest quotient is 0.895.
- B. For 20 000 random pairs of a polynomial u and a set of heads: dist·K^r ≥ 1 and dist ≥ the product in Lemma 1.

*Degenerate cases checked by hand:* n = 0; n < r; ρ = 1; ν − r(1−ν) ≤ 0 (the bound is then at least √2 and trivial); θ = 2 (R = 2, not 1, because the inequality in the definition is strict); finite Q; intervals I_i of length 0; t_{k,1} = 0; λ of both signs.

## 8. The condition on the measure in T4 can be dropped (addition, not part of the claims)

**T4⁺.** Let θ > 1 and Q be as in T4. If f ∈ L²(𝕋), f̂(−m) = 0 for every integer m ≥ 1 with m ∉ Q, and |{f = 0}| > 0, then f = 0 almost everywhere.

*Idea.* In T4 the set F is fixed while ρ → 0. For a fixed F the numbers s(k) are close to their largest possible value K as soon as k is large compared with log(1/ρ). So heads at such distances cost almost nothing. If this regime is not reached, then the negative part of f has exponentially small coefficients, and f is analytic in an annulus.

Let F = {f = 0} and ν = |F|; we may assume 0 < ν < 1. For 0 < ρ < 1 let Y = log(1/ρ), K = e^{(1−ν)Y}, and let u be the outer function of Lemma 4 with F_0 = F. So log|u| = Y(χ_F − ν) on 𝕋.

**Lemma 5.** For every ε > 0 there are A_ε and Y_ε, depending only on F and ε, such that s(k) ≥ ½√ν·K e^{−εY} whenever Y ≥ Y_ε and k ≥ A_εY.

*Proof.* Let P_t be the Poisson kernel. As t → 1, P_t∗χ_F → 1 almost everywhere on F. So there is t < 1 with |{P_t∗χ_F ≥ 1−ε}| ≥ ν/2. Since u is outer, log|u(te(x))| = Y(P_t∗χ_F(x) − ν), and

Σ_l |u_l|²t^{2l} = ∫|u(te(x))|²dx ≥ (ν/2)K²e^{−2εY}.

Let A_ε = 2ε/log(1/t) and k ≥ A_εY. Then Σ_{l>k}|u_l|²t^{2l} ≤ t^{2k}‖u‖² ≤ K²e^{−4εY}, and this is at most (ν/4)K²e^{−2εY} if e^{−2εY} ≤ ν/4. So s(k)² ≥ Σ_{l≤k}|u_l|²t^{2l} ≥ (ν/4)K²e^{−2εY}. ∎

**Lemma 6.** There are A, B, Y_0 ≥ 1, depending only on F and θ, with the following property. In setting (S) with this F, with L = 0, n ≥ 1 and k_{i+1} ≥ θk_i: if Y ≥ Y_0 and k_1 ≥ AY, then |ĥ(N)| ≤ Bρ^{ν/2}.

*Proof.* Let r = R(θ), ε = ν/(2r), A = (A_ε+1)θ/(θ−1), Y_0 = max(1, Y_ε). With k_0 = 0 we have k_i − k_{i−1} ≥ (1−1/θ)k_i ≥ (1−1/θ)k_1 ≥ (A_ε+1)Y for all i ≥ 1. So k_i−k_{i−1}−1 ≥ A_εY, and s(k_i−k_{i−1}−1) ≥ ½√ν·K e^{−εY} by Lemma 5. For i > r we also have s(k_i−k_{i−1}−1) ≥ s(k_{i−r}), as in Section 4. In the product Π_i s(k_i−k_{i−1}−1)/s(k_i) of Lemma 1 we use the first bound for i ≤ r and the second for i > r. Then all but m := min(n,r) factors of the denominator cancel, and these are at most K. So dist ≥ (½√ν·e^{−εY})^m ≥ (½√ν)^r ρ^{rε} = (½√ν)^r ρ^{ν/2}. Lemma 4 gives |ĥ(N)| ≤ √2(2/√ν)^r ρ^{ν/2}. ∎

*Proof of T4⁺.* Let ‖f‖ ≤ 1, c_j = f̂(−q_j), T_n = Σ_{j>n}c_jz^{−q_j} and τ_n = ‖T_n‖ for n ≥ 0. If τ_n = 0 for some n (in particular if Q is finite), then z^{q_n}f ∈ H², or f ∈ H² if n = 0. This function vanishes on F, so f = 0. Assume now that τ_n > 0 for all n. Then Y_n := log(1/τ_n) ≥ 0 is nondecreasing and Y_n → ∞.

(a) Let 1 ≤ i ≤ n. As in Section 5, h = z^{q_n}(f−T_n) and N = q_n−q_i give setting (S) with ρ = τ_n, ĥ(N) = c_i and the heads q_{i+l}−q_i, 1 ≤ l ≤ n−i. These grow at least by the factor θ, and the smallest one is q_{i+1}−q_i ≥ (θ−1)q_i.

(b) For i = n there are no heads and N = 0. The proof of Lemma 4 holds in this case too, with distance 1, and gives |c_n| ≤ √2τ_n^ν. So τ_{n−1}² = |c_n|²+τ_n² ≤ 3τ_n^{2ν}, hence Y_{n−1} ≥ νY_n − 1 for n ≥ 1.

(c) *The c_i decay exponentially.* Let A' = A/(θ−1) and i ≥ 1. Let n ≥ i−1 be the least index with A'Y_n > q_i.
- If n = i−1, then |c_i| ≤ τ_{i−1} < e^{−q_i/A'}.
- If n ≥ i, then A'Y_{n−1} ≤ q_i, and Y_{n−1} ≥ νY_n − 1 > νq_i/A' − 1 by (b).
 For n = i this gives |c_i| ≤ τ_{i−1} = e^{−Y_{n−1}}. For n = i+1, (b) gives |c_i| ≤ √2τ_i^ν = √2e^{−νY_{n−1}}.
 For n ≥ i+2 we apply Lemma 6 with ρ = τ_{n−1}. This is possible, since the smallest head is at least (θ−1)q_i ≥ (θ−1)A'Y_{n−1} = AY_{n−1}, and Y_{n−1} ≥ Y_0 if q_i is large. So |c_i| ≤ Be^{−νY_{n−1}/2}.

In all cases |c_i| ≤ B'e^{−cq_i} for all large i, with c = ν²/(2A') > 0.

(d) So Σ_jc_jz^{−q_j} is analytic in |z| > e^{−c}, and φ(z) = Σ_jc_jz^{−q_j} + Σ_{m≥0}f̂(m)z^m is analytic in the annulus e^{−c} < |z| < 1. At almost every point of F it has the angular limit f = 0. By Privalov's uniqueness theorem, applied in a sector of the annulus, φ = 0. The numbers f̂(m), m ∈ ℤ, are the Laurent coefficients of φ. So f = 0. ∎

*Remarks.* (1) The constants depend on F and not only on |F|. So this argument does not improve T1–T3, where F varies. (2) Test: `code_blind_A/check_T4_fixed_set.py`, output `check_T4_fixed_set.txt`. For F a union of 1 or 3 arcs, ν = 0.15, 0.3, 0.6, and six heads with ratio 1.5, the loss log(1/dist)/log(1/ρ) is at most 0.28 for k_1 ≈ Y/4 and at most 0.002 for k_1 ≈ 4Y. The bound used in T1 allows 3(1−ν).

(3) *Meromorphic comparison functions.* Let Q be as in T4 and infinite, T(z) = Σ_jc_jz^{−q_j} with Σ|c_j|² < ∞, and g_1, g_2 ∈ H^∞, g_2 ≢ 0. If T = g_1/g_2 almost everywhere on a set F ⊂ 𝕋 with |F| > 0, then c_j = 0 for all large j.

T4⁺ is contained in this, since every function in H² is a quotient of two bounded ones, and since a function in z^{−q}H² that vanishes on F is 0. *Proof.* It is the proof of T4⁺ with the following changes. Again let ν = |F| < 1 (if |F| = 1, replace F by a smaller set).
- *Normalization.* If g_2 has a zero of order k at 0, multiply the equation by z^k, move the terms with q_j ≤ k to the right side, and replace q_j by q_j − k; the ratios do not decrease. So we may assume g_2(0) ≠ 0, and by scaling also |g_2| ≤ 1 and Σ|c_j|² ≤ 1.
- *The function h.* Let h = z^{q_n}(g_1 − g_2Σ_{j≤n}c_jz^{−q_j}) ∈ H². Then ‖h‖ ≤ C := ‖g_1‖_∞ + 1 for all n, and |h| = |g_2T_n| on F, where T_n = Σ_{j>n}c_jz^{−q_j}. So ρ^{−2}∫_F|h|² + ∫_{𝕋∖F}|h|² ≤ 1+C² for ρ = τ_n.
- *Lemma 4.* Let v, u be as there, U = g_2u = Σ_lU_lz^l, and form C_k and s(k) with U in place of u. For 0 ≤ m ≤ q_n−q_i the coefficient of hv in the degree q_n−q_i−m is −v(0) times the coefficient of z^m in Σ_{i≤j≤n}c_jC_{q_j−q_i}; the term z^{q_n}g_1v has only degrees ≥ q_n. So |c_i|·dist(C_0, span{C_{q_j−q_i} : i<j≤n}) ≤ (1+C²)^{1/2}ρ^ν.
- *Lemma 1.* Now C_0 = U_0 = g_2(0) ≠ 0, and the same proof gives dist(C_0, …) ≥ |g_2(0)|·Π_i s(k_i−k_{i−1}−1)/s(k_i). We have s(k) ≤ ‖U‖ ≤ K.
- *Lemma 5.* For the fixed t the function x ↦ g_2(te(x)) has finitely many zeros. So |g_2(te(x))| ≥ δ > 0 outside a set of measure ν/4, and Σ_l|U_l|²t^{2l} ≥ (ν/4)δ²K²e^{−2εY}. So s(k) ≥ c_1Ke^{−εY} for Y ≥ Y_ε, k ≥ A_εY, with c_1 > 0 depending on F, ε, g_2.
- *Lemma 6 and (a)–(c)* hold with other constants, which depend on F, θ, g_1, g_2. In (b) this reads |c_n| ≤ const·τ_n^ν and Y_{n−1} ≥ νY_n − const. If all τ_n > 0, the result is |c_i| ≤ B'e^{−cq_i} for all large i, with c > 0.
- *End.* T is analytic in |z| > e^{−c}, also at ∞, and Tg_2 − g_1 = 0 in the annulus e^{−c} < |z| < 1 by Privalov's theorem. So T = g_1/g_2 continues T to a meromorphic function on the sphere, that is, T is a rational function of 1/z, without pole at 1/z = 0. Its Taylor coefficients satisfy a linear recurrence of finite order, and q_{j+1}−q_j → ∞. So c_j = 0 for large j. ∎

The second part of `check_T4_fixed_set.txt` tests this variant for a g_2 with two zeros in the disc: the loss is at most 0.36 for k_1 ≈ Y/4 and at most 0.011 for k_1 ≈ 4Y.

## 9. Literature

The search began at 05:12, after the first version of this file was saved. No text from an older public copy of this repository appeared.

**T4 and T4⁺.** The nearest results that I found:
- *Zygmund* (Trigonometric Series I, p. 206), as quoted in J.-P. Kahane, *Lacunary Taylor and Fourier series*, Bull. Amer. Math. Soc. 70 (1964), 199–213, second part, III: if a series with Hadamard gaps coincides on a set E of positive measure with a function that is analytic in a neighbourhood of E, then it is analytic. In T4⁺ the comparison function is analytic on one side only.
- *B. Jöricke*, Pseudocontinuation and properties of analytic functions on boundary sets of positive measure, Zap. Nauchn. Sem. LOMI 126 (1983), 88–96; I read the original. Theorem 1 there, for one variable: let Φ(z) = Σ a_kz^{n_k} be analytic in the disc, where n_{k+1} = α_kn_k with *integers* α_k ≥ 2. If Φ coincides on a set of positive measure, in the sense of angular limits, with a function analytic outside the disc, then Φ is analytic in a larger disc. The proof uses differences Φ(ze^{iπh}) − Φ(ze^{−iπh}). For Q with q_j | q_{j+1} this contains T4⁺: take Φ(z) = Σ_jf̂(−q_j)z^{q_j} for |z| < 1 and G(z) = −Σ_{m≥0}f̂(m)z^{−m} for |z| > 1; for almost all z ∈ {f = 0} they have equal angular limits at the conjugate point. So Φ extends to a bounded entire function, Φ = Φ(0) = 0, G = 0 and f = 0.
- *R. G. Douglas, H. S. Shapiro, A. L. Shields*, Ann. Inst. Fourier 20 (1970), 37–76, Theorem 2.5.5: a function in H² with Hadamard gaps and infinitely many non-zero coefficients is cyclic for the backward shift. By their description of the cyclic vectors this is Remark (3) for F = 𝕋. *E. Abakumov* (Michigan Math. J. 42 (1995), 277–299) and *A. B. Aleksandrov*, Lacunary series and pseudocontinuations (1996), J. Math. Sci. 92 (1998), 3550–3559, extend this to other sets of exponents (finite unions of Hadamard sets, Λ(1)-sets) and to annuli; the coincidence is assumed almost everywhere on the whole circle. (For the first paper I rely on the introduction of the second one.) The second paper says of the method of differences that it was developed "only for some special Hadamard lacunary sets", and that "it is not clear whether this method can be applied to some irregular Hadamard lacunary sets".
- *A. B. Aleksandrov*, Gap series and pseudocontinuations. An arithmetic approach, Algebra i Analiz 9 (1997), no. 1, 3–31; I read the introduction, the statements and the list of open questions of the original. It treats coincidence on the whole circle or on an arc, under conditions on residue classes, and for pseudocontinuations without a growth condition. Sets of positive measure are not considered. On p. 6 the author says that it is not known whether every Hadamard set has the property (R), that is, whether a power series with these exponents and such a pseudocontinuation through the whole circle is analytic in a larger disc. T4⁺ and Remark (3) do not answer this question, because they need the class H² or bounded characteristic.

**T1, T2.** The condition for r = 1, that is k_i > 2k_{i−1}, and a constant independent of the number of terms are familiar from Paley's theorem on lacunary coefficients (see Fournier, arXiv:1407.1458, Theorems 1.1 and 3.1). There the L¹ norm on the whole circle is used, and no smallness on a part of the circle appears. The infimum in Lemma 4 is a weighted prediction problem with additional known values. I found no bounds for it that are uniform in the number of these values.

**T3.** Nazarov's one-sided theorem (1993), as quoted in Kulikov–Nazarov–Sodin, arXiv:2306.14013, Section 1.1, has an exceptional set of finite measure. I found no source for lacunary exceptional sets of infinite measure.

**Verdict.** T1, T2, T3: new as far as I can tell. T4, T4⁺ and Remark (3): new as far as I can tell for general ratios and sets of positive measure. For q_j | q_{j+1} they follow from Jöricke's theorem, and for F = 𝕋 Remark (3) is the theorem of Douglas, Shapiro and Shields.
