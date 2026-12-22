Curated by Paata Ivanisvili

# Blind reconstruction A, level 1 — semi-one-sided uniqueness, sparse heads at lacunary distances (N134)

22 December 2026, PT. Statements read at 04:40. The proofs of all claims were complete on paper before 05:05; this file was written after that and before any search of the literature (Section 8).
Read: `blind_statements_A.md`, and of `paper/semi-one-sided` only Lemmas 2.1, 2.3 and 2.6, which the statements file names. Nothing else in this folder, in the other folders `semi-one-sided*`, on the sheet or in the git history was opened. No hints file was opened, and I did not look whether there is one.

## 1. Verdict

| Claim | Verdict | Remark |
|---|---|---|
| T1, L = 0 | **VALID** | complete own proof (Section 3) |
| T1, L ≥ 1 | **VALID** | complete own proof; the condition for i = r is not needed |
| T2, ratio θ | **VALID** | from T1 |
| T2, k_i = ⌊(3/2)^i⌋ | **VALID** | r = 4 works, r = 3 does not satisfy the hypothesis of T1 |
| T3 | **VALID** | from T1 and Lemma R. The explicit values are correct; the smaller C* = 16(R(θ)+3) log 2 and the larger c < 1/(4(R(θ)+3)) are also enough |
| T4 | **VALID** | from T2 |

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

## 8. Literature

The search began at 05:12, after the first version of this file was saved. No text from an older public copy of this repository appeared.

**T4.** The nearest source is B. Jöricke, *Pseudocontinuation and properties of analytic functions on boundary sets of positive measure*, Zap. Nauchn. Sem. LOMI 126 (1983), 88–96; I read the original. Theorem 1 there, for one variable: let Φ(z) = Σ a_k z^{n_k} be analytic in the disc, where n_{k+1} = α_k n_k with *integers* α_k ≥ 2. If Φ coincides on a set of positive measure, in the sense of angular limits, with a function analytic outside the disc, then Φ is analytic in a larger disc. The paper adds that for one variable another proof follows from an argument of H. S. Shapiro (Publ. Ramanujan Inst. 1 (1969), 179–182).

*What this gives for T4.* If q_j divides q_{j+1} for all j, then T4 holds for every set {f = 0} of positive measure. Indeed, let Φ(z) = Σ_j f̂(−q_j)z^{q_j} for |z| < 1 and G(z) = −Σ_{m≥0} f̂(m)z^{−m} for |z| > 1. At \bar z they have equal angular limits for almost all z ∈ {f = 0}. So Φ is analytic in |z| < 1+ε, Φ = G in the annulus by Privalov's theorem, and Φ extends to a bounded entire function. Hence Φ = Φ(0) = 0, G = 0 and f = 0.

*What it does not give.* General ratios q_{j+1}/q_j ≥ θ are not covered. A. B. Aleksandrov, *Lacunary series and pseudocontinuations* (1996; J. Math. Sci. 92 (1998), 3550–3559), says of this method that it was developed "only for some special Hadamard lacunary sets", and that "it is not clear whether this method can be applied to some irregular Hadamard lacunary sets". His own theorem on Λ(1)-sets and the theorems of Douglas–Shapiro–Shields (1970) and Abakumov (1995) assume coincidence almost everywhere on the whole circle.

*Not read.* A. B. Aleksandrov, *Gap series and pseudocontinuations. An arithmetic approach*, St. Petersburg Math. J. 9 (1998), 1–20: the text was not accessible. I read only a review and the theorem quoted in arXiv:0704.2789 (Theorem 2.2). They concern conditions on residue classes, and coincidence on the whole circle or on an arc. A Hadamard sequence can meet every residue class of every modulus infinitely often, so conditions of this kind do not cover all Q in T4. Somebody should look at this paper before the novelty of T4 is stated in print.

**A remark on the measure condition in T4 (not part of the claims).** *If infinitely many integers M divide all but finitely many of the q_j, then T4 holds for every set F = {f = 0} of positive measure.* Proof. Let g(x) = f(x+1/M) − f(x). Then ĝ(m) = (e(m/M)−1)f̂(m), so g has only finitely many negative frequencies. It vanishes on F ∩ (F−1/M), and the measure of this set tends to |F| as M → ∞. So g = 0 for all large M of this kind, that is, f̂(m) = 0 unless M divides m. For m ≠ 0 take such an M > |m|; then f̂(m) = 0. So f is constant, and f = 0. ∎ This is the method of differences of the paper of Jöricke. For example, for q_j = 2^j the threshold R(2)/(R(2)+1) = 2/3 is not needed. So the condition in T4 is not sharp for such Q, and T4 is of interest for the other ones.

**T1, T2.** The condition for r = 1, k_i > 2k_{i−1}, and a constant that does not depend on the number of terms are familiar from Paley's theorem on lacunary coefficients (see Fournier, arXiv:1407.1458, Theorems 1.1 and 3.1). There the L¹ norm on the whole circle is used, and no smallness on a part of the circle appears. The infimum in Lemma 4 is a weighted prediction problem with additional known values. I found no bounds for it that are uniform in the number of these values.

**T3.** Nazarov's one-sided theorem (1993), as quoted in Kulikov–Nazarov–Sodin, arXiv:2306.14013, Section 1.1, has an exceptional set of finite measure. I found no source for lacunary exceptional sets of infinite measure.

**Verdict.** T1, T2, T3: new as far as I can tell. T4: new as far as I can tell for general ratios, with the reservation on the unread paper; for q_j | q_{j+1} it is contained, without the condition on the measure, in Jöricke's theorem.
