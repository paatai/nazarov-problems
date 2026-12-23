Curated by Paata Ivanisvili

# Blind reconstruction A — target `bang-degree-2` (problems N144, N145)

Level 1: written from `blind_statements_A.md` and [NSV] (arXiv:math/0208233v2) alone; no other file of the folder or of the repository was opened. Started 23:33 PT, 21 December 2026; all proofs on file 00:16 PT, finished 00:18 PT, 22 December 2026.
The two comparison papers were opened after that (00:17 PT, arXiv only). No web search was made and no web copy of the repository was seen.

## Verdict table

| Claim | Verdict | Where | Remark |
|---|---|---|---|
| Theorem 1 (flat points, both parts) | **VALID**, complete proof | §1 | the first part is sharp for N = k = 1 |
| Theorem 2 (zeros) (a), (b), (c) | **VALID**, complete proof | §2 | |
| Theorem 3 (Remez with the unrounded degree) | **VALID**, complete proof | §3 | uses Theorem 1 (second part) in place of [NSV, Cor. 2.3] |
| Theorem 4 (products) | **VALID**, complete proof | §4 | |
| Theorem 5 (quotients) (a)–(d) | **VALID**, complete proof | §9 | |
| Theorem 6 (derivatives) (a), (b) | **VALID**, complete proof | §11 | |
| Theorem 7 (algebra weights) | **VALID**, complete proof | §7 | |
| Theorem 8 (lower bound for every weight, and (+)) | **VALID**, complete proof | §5 | φ ≠ x, 1−x is not needed; in (+) even 2(κ/2)^jM_j (j ≥ 1) |
| Theorem 9 (large weights) (a), (b) | **VALID**, complete proof | §6 | in (b) κ > 2+2/(ec) is enough |
| Theorem 10 (no dichotomy) (a), (b) | **VALID**, complete proof | §8 | (b) with φ = x+x(1−x)/10, liminf A(j)/j = 1/8 |
| Theorem 11 (linear combinations) | **VALID**, complete proof | §10 | |

No correction of the statements is needed. From [NSV] only the interpolation estimate (4.1) and V. A. Markov's inequality are used as black boxes; other textbook facts: Rolle, Faà di Bruno, Chebyshev, Landau, Fekete, Riesz theory of compact operators.

Throughout a_j := 1/A(j) (nonincreasing), M_j = A(1)…A(j), log-convexity in the form M_iM_j ≤ M_{i+j}.

## 1. Theorem 1

**1.1 The comparison function.** Fix N ≥ 1. h_i = (1/e)Σ_{i<j≤N} a_j, so h_N = 0 < h_{N−1} < … < h_0 and h_{k−1}−h_k = a_k/e. Let Λ : [0,h_0] → [−N,0] be continuous, Λ(h_k) = −k, and linear with slope e/a_k on [h_k,h_{k−1}] (1 ≤ k ≤ N).

**Lemma 1.1.** Let D_0,…,D_N : [0,h_0] → [0,1] be nondecreasing continuous functions with

(1.1) D_j(t) − D_j(t') ≤ A(j+1) ∫_{t'}^t D_{j+1}(s) ds for 0 ≤ t' ≤ t ≤ h_0, 0 ≤ j ≤ N−1.

Suppose either (A) D_j(0) = 0 for 0 ≤ j < N; or (B) with some L ≥ 1: A(j+1) ≤ L A(j) for 1 ≤ j ≤ N, D_j(0) ≤ (6L)^{−1}e^{j−N} for 0 ≤ j ≤ N, and D_N(t) ≤ D_N(0) + A(N+1)t. Then

(1.2) D_j(t) ≤ e^{j−1+Λ(t)} for 0 ≤ t ≤ h_j, 0 ≤ j ≤ N−1.

*Proof.* Downward induction on j.

*Start j = N−1.* On [0,h_{N−1}] = [0,a_N/e] put σ = t/a_N ∈ [0,1/e]; then Λ(t) = −N+eσ and the right side of (1.2) is e^{−2+eσ}.
Case (A): D_{N−1}(t) ≤ A(N)t = σ, and eσ ≤ e^{eσ−1} gives σ ≤ e^{−2+eσ}.
Case (B): A(N+1)t ≤ Lσ, so D_{N−1}(t) ≤ G(σ) := 1/(6eL) + ∫_0^σ min(1, 1/(6L)+Lu) du. We show G(σ) ≤ e^{−2+eσ}. Let σ_1 := (1−1/(6L))/L.
For σ ≤ min(σ_1,1/e) we have G(σ) = 1/(6eL)+σ/(6L)+Lσ²/2, and e^{−2+eσ} ≥ e^{−2}+σ/e+σ²/2. The difference is ≥ q(σ) := (e^{−2}−1/(6e)) + (1/e−1/6)σ − (L−1)σ²/2 > 0.0740+0.2012σ−(L−1)σ²/2. q is concave and q(0) > 0, so it is enough to look at the right end of a larger interval: σ ≤ min(1/L,1/e).
If L ≤ e, then at σ = 1/e: q ≥ 0.0740+0.0740−1.7183/(2e²) > 0.03. If L > e, then at σ = 1/L =: v: q > 0.0740−0.2988v+0.5v² ≥ 0.0740−0.0447 > 0. For σ_1 ≤ σ ≤ 1/e (if this interval is not empty) G has slope 1 and e^{−2+eσ} has slope e^{−1+eσ} ≤ 1, so the difference is smallest at σ = 1/e, where it equals
1/e − 1/(6eL) − 1/e + (1−1/(6L))²/(2L) ≥ L^{−1}((5/6)²/2 − 1/(6e)) > 0.

*Step from j+1 to j, 0 ≤ j ≤ N−2.* Put r := a_{j+2}/a_{j+1} ≤ 1.

(i) *On [0,h_{j+1}]:* D_j(t) ≤ r e^{j−1+Λ(t)}. By (1.1) and (1.2) for j+1, D_j(t) ≤ D_j(0) + (1/a_{j+1})∫_0^t e^{j+Λ}. On [0,h_{j+1}] we have Λ' ≥ e/a_{j+2}, so ∫_0^t e^Λ ≤ (a_{j+2}/e)(e^{Λ(t)}−e^{−N}), and D_j(t) ≤ D_j(0) + r e^{j−1}(e^{Λ(t)}−e^{−N}).
In case (A) D_j(0) = 0. In case (B) r = A(j+1)/A(j+2) ≥ 1/L, so D_j(0) ≤ r e^{j−N}/6 ≤ r e^{j−1−N}. In both cases the claim follows; since r ≤ 1 it contains (1.2) on [0,h_{j+1}].

(ii) *On [h_{j+1},h_j]:* put σ := (t−h_{j+1})/a_{j+1} ∈ [0,1/e]; then e^{j−1+Λ(t)} = e^{−2+eσ}. By (i) D_j(h_{j+1}) ≤ r e^{−2}; by (1.2) for j+1 D_{j+1}(h_{j+1}) ≤ e^{−1}; and D_{j+1} ≤ 1 grows at most with slope A(j+2) = 1/(r a_{j+1}) (by (1.1) and D_{j+2} ≤ 1). Hence D_j(t) ≤ G(σ) := r e^{−2} + ∫_0^σ min(1, e^{−1}+u/r) du.
Let σ_1 := (1−1/e)r. For σ ≤ min(σ_1,1/e), G(σ) = re^{−2}+σ/e+σ²/(2r), and e^{−2+eσ} ≥ e^{−2}+σ/e+σ²/2, so e^{−2+eσ}−G(σ) ≥ (1−r)(e^{−2} − σ²/(2r)) ≥ 0, because σ² ≤ σ_1/e = (1−1/e)r/e and (1−1/e)/(2e) = 0.1163 < e^{−2} = 0.1353.
For σ_1 ≤ σ ≤ 1/e (if not empty) G has slope 1 ≥ e^{−1+eσ}, so the difference is smallest at σ = 1/e, where it is 1/e − re^{−2} − 1/e + r(1−1/e)²/2 = r((1−1/e)²/2 − e^{−2}) > 0.06 r > 0. ∎

**1.2 Proof of Theorem 1.** For f ∈ C_A, y ∈ [0,1] put D_j(t) := M_j^{−1} max{|f^{(j)}(x)| : x ∈ [0,1], |x−y| ≤ t}. These functions are nondecreasing, continuous, ≤ 1, and satisfy (1.1) (and D_N(t) ≤ D_N(0)+A(N+1)t): if |x−y| = s ∈ [t',t], join x to the point at distance t' from y on the segment [y,x] and integrate f^{(j+1)}.
Vanishing of f^{(j)}(y), j < N, is (A); the second hypothesis of the theorem is (B). So |f(x)| ≤ D_0(|x−y|) ≤ e^{−1+Λ(|x−y|)} for |x−y| ≤ h_0, and Λ ≤ −(k−1) on [0,h_{k−1}]. This gives |f(x)| ≤ e^{−k} for |x−y| ≤ h_{k−1}. ∎

## 2. Theorem 2

**Lemma 2.1 (paths).** Let f ∈ C_A, P > 0, γ : [0,P] → [0,1] piecewise linear with |γ'| = 1, and let 0 ≤ p_0 ≤ p_1 ≤ … ≤ p_{N−1} ≤ P with f^{(j)}(γ(p_j)) = 0 (N ≥ 1). If k ∈ {1,…,N} and (1/e)Σ_{j=k}^N a_j ≥ P, then |f(γ(0))| ≤ e^{−k}.

*Proof.* Let T := p_{N−1} and define D_N := 1, D_j(t) := min(1, A(j+1)∫_0^t D_{j+1}) for t ≥ 0, j < N. By downward induction |f^{(j)}(γ(p))| ≤ M_jD_j(T−p) for 0 ≤ p ≤ p_j: indeed |f^{(j)}(γ(p))| ≤ ∫_p^{p_j}|f^{(j+1)}(γ(s))|ds, and s ≤ p_j ≤ p_{j+1} allows to use the bound for j+1 (for j = N−1 use |f^{(N)}| ≤ M_N).
The D_j satisfy (1.1) and (A). So |f(γ(0))| ≤ D_0(T), and T ≤ P ≤ h_{k−1}, hence D_0(T) ≤ e^{−1+Λ(h_{k−1})} = e^{−k}. ∎

**Corollary 2.2.** In the situation of Lemma 2.1 let |f(γ(0))| = ||f|| = e^{−l}. Then S_A(l,N) < eP. *(If N ≤ l the sum is empty. Otherwise take k = [l]+1 ≤ N; if S_A(l,N) ≥ eP, the lemma gives ||f|| ≤ e^{−[l]−1} < e^{−l}.)*

**Zeros of derivatives.** Let f have zeros ξ_1 ≤ … ≤ ξ_m (with multiplicity) in an interval J. By Rolle's theorem f^{(j)} has zeros ξ^{(j)}_1 ≤ … ≤ ξ^{(j)}_{m−j} in J with ξ^{(j)}_i ≤ ξ^{(j+1)}_i ≤ ξ^{(j)}_{i+1}. So the first zeros ξ^{(j)}_1 increase with j, and the last zeros ξ^{(j)}_{m−j} decrease with j.

**(b)** Let y be a zero of multiplicity m. Apply Theorem 1 with N = m. If m > l and S_A(l,m) ≥ e, then h_{[l]} ≥ 1 and |f| ≤ e^{−[l]−1} < e^{−l} on [0,1], a contradiction. So S_A(l,m) < e, i.e. m ≤ n_f.

**(a)** By symmetry let d = x_0 ≤ 1/2. Let N_1 be the number of zeros in [0,x_0) and N the number of all zeros. Let γ go from x_0 to 0 and then from 0 to 1; its length is 1+d. For j < N_1 let z_j be the last zero of f^{(j)} in the system built from the N_1 zeros in [0,x_0]; so x_0 ≥ z_0 ≥ z_1 ≥ … ≥ z_{N_1−1} ≥ 0.
For N_1 ≤ j < N let z_j be the first zero of f^{(j)} in the system built from all N zeros in [0,1]; so 0 ≤ z_{N_1} ≤ … ≤ z_{N−1} ≤ 1. The path γ meets z_0, z_1, …, z_{N−1} in this order. Corollary 2.2 with P = 1+d gives S_A(l,N) < (1+d)e. If d = 0 this says N ≤ n_f. ∎

**(c)** Let K := [l]. By definition n_f ≥ K. If d = 0 use (a). Let 0 < x_0 < 1, J_1 = [0,x_0], J_2 = [x_0,1], with N_1 and N_2 zeros, N = N_1+N_2 (f(x_0) ≠ 0). The path from x_0 to the other end of J_i gives, as in (a), S_A(l,N_i) < e|J_i|.
If N_1 ≤ K, then S_A(l,N_2) < e, N_2 ≤ n_f and N ≤ n_f+K; similarly if N_2 ≤ K. If N_1, N_2 > K, then, since a_j is nonincreasing,
e > Σ_{K<j≤N_1} a_j + Σ_{K<j≤N_2} a_j ≥ Σ_{K<j≤N_1} a_j + Σ_{K<j≤N_2} a_{j+N_1−K} = S_A(l,N−K), so N−K ≤ n_f. Finally K ≤ n_f. ∎

## 3. Theorem 3

Let A be regular with constant g. Put L := 2^g; then A(j+1) ≤ L A(j) for all j ≥ 1. Let f ∈ C_A, f ≠ 0, n_f finite, ν := n_f+1, μ_j := M_j/j!.

**3.1 No point is too flat.** *For every y ∈ [0,1] there is k ∈ {0,…,ν} with |f^{(k)}(y)| > (6L)^{−1}e^{k−ν}M_k.* Otherwise the second part of Theorem 1 applies with N = ν. By the definition of n_f, S_A(l,ν) ≥ e, i.e. h_{[l]} ≥ 1 (and [l]+1 ≤ ν since n_f ≥ [l]). So |f| ≤ e^{−[l]−1} < e^{−l} = ||f|| on [0,1], a contradiction.

**3.2 Interpolation.** [NSV, (4.1)]: for m ≥ 1, an interval I ⊂ [0,1], measurable E ⊂ I, |E| > 0: ||f||_I ≤ (2e|I|/|E|)^m ||f||_E + μ_{m+1}|I|^{m+1}.

**3.3 Short intervals.** Let n := n_f+C_0 with an integer C_0 = C_0(g) ≥ 1 such that 6L e^{−1.5 C_0} ≤ 1/4, and σ := g+4. Call I *short* if μ_{2n}|I|^{2n} ≤ e^{−2nσ}. Put R := μ_{2n}|I|^{2n}.

*Claim 1.* If I is short, then R ≤ e^{−4n}μ_k|I|^k for 0 ≤ k ≤ n. *Proof.* We have R/(μ_k|I|^k) = R^{(2n−k)/(2n)}·μ_{2n}^{k/(2n)}/μ_k ≤ e^{−σ(2n−k)}·μ_{2n}^{k/(2n)}/μ_k. For k ≥ 1 let a(j) := A(j)/j. Then log(μ_{2n}^{k/(2n)}/μ_k) = (k(2n−k)/(2n))·(mean of log a over (k,2n] − mean of log a over [1,k]).
For i ≤ k < j ≤ 2n regularity gives log a(j)−log a(i) ≤ g log(j/i) ≤ g log(2n/i). The mean of log(2n/i) over 1 ≤ i ≤ k is ≤ log(2n)−log k+1 (as k! ≥ (k/e)^k). So the logarithm is ≤ (2n−k)g·x log(e/x) ≤ (2n−k)g with x = k/(2n) ∈ (0,1]. Hence R/(μ_k|I|^k) ≤ e^{−(σ−g)(2n−k)} ≤ e^{−4n}.

*Claim 2.* If I is short, then R ≤ (4/15)||f||_I. *Proof.* Let c be the centre of I, P the Taylor polynomial of f at c of degree ≤ 2n−1. Then ||P||_I ≤ ||f||_I + μ_{2n}(|I|/2)^{2n} = ||f||_I+4^{−n}R. By V. A. Markov's inequality in the form |S^{(k)}(0)| ≤ (deg S)^k||S||_{[−1,1]} we get |f^{(k)}(c)| = |P^{(k)}(c)| ≤ (2(2n−1)/|I|)^k||P||_I for k ≤ 2n−1. Take k ≤ ν ≤ n from 3.1 for y = c. Then

||f||_I+4^{−n}R ≥ (6L)^{−1}e^{k−ν}M_k(|I|/(4n))^k ≥ (6L)^{−1}e^{−ν}μ_k|I|^k (k/(4n))^k ≥ (6L)^{−1}e^{−n−4n/e}μ_k|I|^k ≥ (6L)^{−1}e^{4n−2.5n}R,

by k!e^k ≥ k^k, min_{s>0}(s/(4n))^s = e^{−4n/e}, 4/e < 1.5 and Claim 1. So R ≤ 6Le^{−1.5n}(||f||_I+R/4) ≤ (1/4)||f||_I+R/16. ∎

By 3.2 with m = 2n−1 and Claim 2, for short I: ||f||_I ≤ 2(2e|I|/|E|)^{2n−1}||f||_E ≤ (4e|I|/|E|)^{2n}||f||_E.

**3.4 Long intervals.** Let ℓ_* := e^{−σ}μ_{2n}^{−1/(2n)}, so I is short iff |I| ≤ ℓ_*. If |I| > ℓ_*, divide I into ⌈|I|/ℓ_*⌉ equal intervals; their length is in [ℓ_*/2,ℓ_*]. One of them, I_1, satisfies |E∩I_1| ≥ |E||I_1|/|I|. By 3.3 ||f||_{I_1} ≤ (4e|I|/|E|)^{2n}||f||_E, and by Claim 2 for I_1
||f||_{I_1} ≥ μ_{2n}(ℓ_*/2)^{2n} = (2e^σ)^{−2n}. So 1 ≤ (8e^{1+σ}|I|/|E|)^{2n}||f||_E, and ||f||_I ≤ 1. In all cases ||f||_I ≤ (8e^{g+5}|I|/|E|)^{2(n_f+C_0)}||f||_E, and Theorem 3 holds with C = max(C_0, 8e^{g+5}). ∎

## 4. Theorem 4

||(fh)^{(j)}|| ≤ Σ_i binom(j,i)M_iM_{j−i} ≤ 2^jM_j, so fh ∈ C_{2A}. Let C be the constant of Theorem 3, C ≥ 1, δ := (4C)^{−2(n_f+C)}, and E := {x : |f(x)| ≤ δ||f||/2}. If |E| > 0, Theorem 3 with I = [0,1] gives 1 ≤ (C/|E|)^{2(n_f+C)}δ/2, so |E| < 1/4. The same holds for h with δ' = (4C)^{−2(n_h+C)}. So on a set of measure ≥ 1/2
|fh| ≥ δδ'||f|| ||h||/4. Since log(1/||f||) < n_f+1 and log(1/||h||) < n_h+1, log(1/||fh||) ≤ 2(n_f+n_h+2C)log(4C)+n_f+n_h+2+log 4 ≤ C'(n_f+n_h+1).
The Bang degree of u in C_{2A} is N_{2A}(||u||) = N_A^{(2e)}(||u||), because Σ1/(2A(j)) < e means Σ1/A(j) < 2e; and N_A^{(θ)}(ε) does not increase when ε grows. This gives the last claim. ∎

## 5. Theorem 8

Notation for §§5–8: 𝒬_j := sup{||(f∘φ)^{(j)}|| : f ∈ C^∞[0,1] real, ||f^{(i)}|| ≤ M_i for all i ≥ 0}. If A' is admissible for (A,φ), then M'_j ≥ 𝒬_j for all j. Choose x_0 with |φ'(x_0)| = κ and put y_0 := φ(x_0).

**5.1 The part (+).** Let M_j = A(1)…A(j), A nondecreasing. *Claim: 𝒬_j ≥ 2(κ/2)^jM_j for j ≥ 1* (and 𝒬_0 = M_0 = 1); this is stronger than (κ/e)^jM_j.
Let S := A(j), |s| ≤ S and f(y) := M_jS^{−j}cos(sy+τ). Then ||f^{(i)}|| ≤ M_jS^{i−j} ≤ M_i for all i, because A(i+1)…A(j) ≤ S^{j−i} for i ≤ j and A(j+1)…A(i) ≥ S^{i−j} for i > j. The function p_j(s) := e^{−isφ(x_0)}(d/dx)^j e^{isφ(x)}|_{x=x_0} is a polynomial in s of degree j with leading
coefficient (iφ'(x_0))^j (Faà di Bruno). By Chebyshev's theorem (applied to the real part after multiplication by a unimodular constant) |p_j(s)| ≥ 2^{1−j}κ^jS^j for some s ∈ [−S,S]. With a suitable phase τ, |(f∘φ)^{(j)}(x_0)| = M_jS^{−j}|p_j(s)| ≥ 2(κ/2)^jM_j. ∎

**5.2 The first part.** Let M be any positive sequence, φ a C^∞ diffeomorphism, 0 < q < κ, and suppose that for some C: 𝒬_j ≤ Cq^jM_j for all j ≥ 0. (The hypothesis φ ≠ x, 1−x is not needed.)

*An affine change.* Let S(x) := y_0+φ'(x_0)(x−x_0) and χ := S^{−1}∘φ. For x ∈ [0,1] the point χ(x) lies between x_0 and x: φ is monotone, so χ(x)−x_0 = (φ(x)−φ(x_0))/φ'(x_0) has the sign of x−x_0, and its modulus is ≤ |x−x_0| since |φ'| ≤ κ. So χ : [0,1] → [0,1], S^{−1}([0,1]) = χ([0,1]) ⊂ [0,1], χ(x_0) = x_0, χ'(x_0) = 1.

*A compact operator.* Let M̃_j := κ^jM_j, δ := q/κ < 1, and for λ > 0 let B_λ be the Banach space of all real g ∈ C^∞[0,1] with N_λ(g) := sup_j ||g^{(j)}||/(λ^jM̃_j) < ∞. If N_1(g) ≤ 1, then f := g∘S^{−1} on [0,1] satisfies ||f^{(j)}|| ≤ κ^{−j}M̃_j = M_j, and f∘φ = g∘χ. Hence ||(g∘χ)^{(j)}|| ≤ Cq^jM_j = Cδ^jM̃_j, i.e. g ↦ g∘χ is bounded from B_1 to B_δ.
The inclusion B_δ → B_1 is compact: from a sequence with N_δ(g_n) ≤ 1 choose (Arzelà–Ascoli, diagonal argument) a subsequence that converges with all derivatives uniformly to some g; then ||(g_n−g)^{(j)}||/M̃_j ≤ 2δ^j for all j and it tends to 0 for each j, so N_1(g_n−g) → 0. So T : g ↦ g∘χ is a compact operator on B_1.

*Contradiction.* The functionals ℓ_k(g) := g^{(k)}(x_0), k ≥ 0, are bounded on B_1 and linearly independent (B_1 contains all polynomials). By the chain rule T*ℓ_k = χ'(x_0)^kℓ_k + (linear combination of ℓ_i, i < k) = ℓ_k + (…), so span(ℓ_0,…,ℓ_k) ⊂ ker(T*−1)^{k+1} for every k. But T* is compact, so ∪_k ker(T*−1)^k has finite dimension (Riesz). Contradiction.
So for all q < κ and C there is j with 𝒬_j > Cq^jM_j. ∎

## 6. Theorem 9

**Lemma 6.1.** Let A, A' be positive sequences, A' nondecreasing, θ > 0, 0 < c_0 ≤ 1 and M'_j ≥ c_0θ^jM_j for all j ≥ 1. Then for integers 1 ≤ l < m: S_{A'}(l,m) ≤ θ^{−1}( S_A(l,m) + c_0^{−1/l}·l M_l^{−1/l}/e ).

*Proof.* Put b_i := 1/A'(i) (nonincreasing), β_i := 1/(θA(i)), G := c_0^{−1/l}θ^{−1}M_l^{−1/l}, so 1/M'_l = Π_{i≤l}b_i ≤ G^l. As b_l^l ≤ Π_{i≤l}b_i, x := b_l/G ∈ (0,1]. For j > l, Π_{l<i≤j}b_i = (1/M'_j)/Π_{i≤l}b_i ≤ G^lΠ_{l<i≤j}β_i/(xG)^l, so D_j := Σ_{l<i≤j}log(β_i/b_i) ≥ −l log(1/x).
By log u ≤ u−1 and summation by parts Σ_{l<i≤m}(β_i−b_i) ≥ Σ_{l<i≤m}b_i log(β_i/b_i) = Σ_{j=l+1}^{m−1}D_j(b_j−b_{j+1})+D_mb_m ≥ −l log(1/x)·b_{l+1} ≥ −lG·x log(1/x) ≥ −lG/e. ∎

(The same computation without the first l terms gives Weyl's lemma: *(6.1) if b is nonincreasing and Π_{i≤j}b_i ≤ Π_{i≤j}β_i for all j ≤ n, then Σ_{i≤n}b_i ≤ Σ_{i≤n}β_i.*)

**Proposition 6.2.** Let A be quasianalytic, A(j) ≥ cj for all large j (c > 0), sup_j A(j)/j = ∞, and let A' be nondecreasing with M'_j ≥ c_0θ^jM_j (j ≥ 1), where c_0 > 0 and (e+1/c)/θ < e. Then there is no linear bound for (A,φ,A').

*Proof.* Suppose N_{A'}(ε) ≤ CN_A(ε)+C' for all ε, C, C' ≥ 1. For large R choose j_0 with A(j_0) ≥ Rj_0; then j_0 → ∞ as R → ∞. Let l be the largest integer ≥ 0 with S_A(l,j_0) ≥ e (R large). As Σ1/A(j) = ∞, l → ∞ as R → ∞. We have N_A(e^{−l}) < j_0 and S_A(l,j_0) < e+1/A(l+1). Put m := ⌈Cj_0+C'⌉.
The linear bound gives N_{A'}(e^{−l}) < m, i.e. S_{A'}(l,m) ≥ e. On the other hand S_A(l,m) ≤ e+1/A(l+1)+(m−j_0)/(Rj_0) → e as R → ∞, and M_l ≥ c_2c^ll! ≥ c_2(cl/e)^l with c_2 = c_2(A) > 0, so lM_l^{−1/l}/e ≤ c_2^{−1/l}/c → 1/c. By Lemma 6.1 the upper limit of S_{A'}(l,m) is ≤ (e+1/c)/θ < e. Contradiction. ∎

**6.3 Proof of (b).** By 5.1, M'_j ≥ 𝒬_j ≥ (κ/2)^jM_j. With θ = κ/2 the condition of Proposition 6.2 is κ > 2+2/(ec), and this follows from κ > e+1/c. (So (b) holds even for κ > 2+2/(ec).) ∎

**Lemma 6.4.** For every φ (analytic, not x, 1−x) there is C_1 = C_1(φ) such that A(j) ≥ C_1j for all large j implies 𝒬_j ≥ c_0θ^jM_j for all j ≥ 1 with θ := (1+κ)/2 > 1 and some c_0 = c_0(A,φ) > 0.

*Proof.* Since φ' is analytic near [0,1], there is ρ ∈ (0,1] with |φ^{(k)}(x)| ≤ κk!ρ^{−(k−1)} for k ≥ 1, x ∈ [0,1]. Faà di Bruno: (f∘φ)^{(j)}(x) = Σ_{k=1}^j f^{(k)}(φ(x))B_{j,k}, B_{j,k} = (j!/k!)[h^j](Σ_{i≥1}φ^{(i)}(x)h^i/i!)^k, hence B_{j,j} = φ'(x)^j and

(6.2) |B_{j,k}| ≤ (j!/k!)[h^j](κh/(1−h/ρ))^k = (j!/k!)κ^k binom(j−1,k−1)ρ^{−(j−k)}.

*The test function.* Let 1 ≤ m < j, S := A(j). Let E be the distance in C[0,1] of t^j from span{t^{j−i} : 1 ≤ i ≤ m}. By duality there is a real measure ν on [0,S] of total variation 1 with ∫s^{j−i}dν = 0 (1 ≤ i ≤ m) and ∫s^jdν = S^jE. Let f(y) := M_jS^{−j}∫cos(s(y−y_0)−jπ/2)dν(s). As in 5.1, ||f^{(i)}|| ≤ M_jS^{i−j} ≤ M_i for all i; moreover f^{(j)}(y_0) = M_jE and f^{(k)}(y_0) = 0 for j−m ≤ k < j. So

𝒬_j ≥ κ^jM_jE − Σ_{i=m+1}^{j−1}|B_{j,j−i}|M_{j−i}.

*The sum.* Let A(k) ≥ C_1k for k ≥ j_1 and c_3 := Π_{k<j_1}min(1,A(k)/(C_1k)). Then M_{j−i} ≤ c_3^{−1}M_jC_1^{−i}(j−i)!/j!, and by (6.2) the i-th term is ≤ c_3^{−1}κ^jM_j binom(j−1,i)(κρC_1)^{−i}. Let λ := (8e³/(κρC_1))^{1/2}, C_1 so large that λ ≤ 1/4, and m := ⌈λj⌉, j ≥ 3. For i > m, binom(j−1,i) ≤ (ej/i)^i ≤ (e/λ)^i. With X := e/(λκρC_1) = λ/(8e²) < 1/2 the sum is ≤ c_3^{−1}κ^jM_jX^m.
*The distance.* If P is monic of degree m, then sup_{[0,1]}|t^{j−m}P(t)| ≥ (1−λ)^{j−m}sup_{[1−λ,1]}|P| ≥ (1−λ)^j·2(λ/4)^m ≥ 2e^{−2λj}(λ/4)^m ≥ 2(e^{−2}λ/4)^m. Since X/(e^{−2}λ/4) = 1/2, the sum is ≤ c_3^{−1}2^{−m}(e^{−2}λ/4)^mκ^jM_j ≤ κ^jM_jE/2 for j ≥ j_2(A,φ). So for j ≥ j_2
𝒬_j ≥ κ^jM_je^{−2λj}(λ/4)^{λj+1} = (λ/4)(κe^{−2λ}(λ/4)^λ)^jM_j. As C_1 → ∞, λ → 0 and κe^{−2λ}(λ/4)^λ → κ; fix C_1 so that this number is ≥ (1+κ)/2. For j < j_2 use 𝒬_j ≥ (κ/2)^jM_j > 0. ∎

**6.5 Proof of (a).** Let C_1 be as in Lemma 6.4 and also > 2/(e(κ−1)). Then (e+1/C_1)/θ < e for θ = (1+κ)/2. If A satisfies the hypotheses of (a) and A' is admissible, then M'_j ≥ 𝒬_j ≥ c_0θ^jM_j, and Proposition 6.2 with c = C_1 excludes a linear bound. ∎

## 7. Theorem 7

Put g_k := M_k/k! = Π_{j≤k}A(j)/j; by hypothesis g_{i+j} ≥ g_ig_j, in particular g_k ≥ A(1)^k.

(i) If A(j) ≤ C_2j for all j, then g_k^{1/k} ≤ C_2. (ii) If g_k^{1/k} ≤ Λ for all k and A(j_0) = Rj_0, then A(j) ≥ (R/2)j on [j_0,2j_0], so Λ^{2j_0} ≥ g_{2j_0} ≥ A(1)^{j_0}(R/2)^{j_0} and R ≤ 2Λ²/A(1). So the last two conditions are equivalent.

(iii) *A(j) ≤ C_2j implies a linear bound.* With ρ and (6.2) as above, for f ∈ C_A: ||(f∘φ)^{(j)}|| ≤ Σ_k|B_{j,k}|M_k ≤ j!max(1,C_2)^jΣ_k binom(j−1,k−1)κ^kρ^{−(j−k)} ≤ (B')^jj! with B' := max(1,C_2)(κ+1/ρ). So A'(j) := B'j is admissible. If N := N_{A'}(ε), p := [log(1/ε)], then eB' > Σ_{p<j≤N}1/j ≥ log((N+1)/(p+1)), so N ≤ e^{eB'}(p+1) ≤ e^{eB'}(N_A(ε)+1).

(iv) *sup_j A(j)/j = ∞ excludes a linear bound.* By (i), (ii) sup_k g_k^{1/k} = ∞, and by Fekete's lemma g_k^{1/k} → ∞. For 1 ≤ i ≤ j, g_i ≤ g_j/g_{j−i} = Π_{j−i<t≤j}A(t)/t ≤ (A(j)/(j−i+1))^i, so A(j) ≥ (j−i+1)g_i^{1/i}. With i = ⌈j/2⌉ this gives A(j)/j ≥ g_i^{1/i}/2 → ∞. So A(j) ≥ C_1(φ)j for all large j, and Theorem 9(a) applies. ∎

## 8. Theorem 10

**8.1 A general admissible weight.** Let φ be analytic, ρ as in (6.2), B := κ+1/ρ, and let A be any nondecreasing weight. Put g_j := M_j/j!, m_j := max_{0≤k≤j}g_k (m_0 = 1) and A'(j) := Bj m_j/m_{j−1}, so M'_j = B^jj!m_j. *A' is nondecreasing and admissible.*
Admissible: for f ∈ C_A and j ≥ 1, ||(f∘φ)^{(j)}|| ≤ Σ_{k=1}^j|B_{j,k}|M_k ≤ j!m_jΣ_k binom(j−1,k−1)κ^kρ^{−(j−k)} ≤ B^jj!m_j.
Monotone: A'(j)/B = j max(1,g_j/m_{j−1}) ≤ max(j,A(j)), because m_{j−1} ≥ g_{j−1}. If g_j ≤ m_{j−1}, then A'(j)/B = j < A'(j+1)/B. If g_j > m_{j−1}, then m_j = g_j and A'(j+1)/B = max(j+1,A(j+1)) ≥ A'(j)/B.

**8.2 Proof of (a).** Let t := 4e^{eB}, γ := 1/t. Let n_0 be a large integer, and for i ≥ 1 let a_i := n_{i−1}^{1+γ}, n_i := ⌈e^{a_i}⌉. Let A(j) := 1 for j ≤ n_0 and A(j) := a_i for n_{i−1} < j ≤ n_i. A is nondecreasing, and Σ1/A(j) = ∞, since the i-th block contributes (n_i−n_{i−1})/a_i → ∞.
*sup_k(M_k/k!)^{1/k} = ∞:* for k = ⌈n_i^{1+γ/2}⌉, M_k ≥ a_{i+1}^{k−n_i}, so (M_k/k!)^{1/k} ≥ n_i^{(1+γ)(1−n_i^{−γ/2})}/(2n_i^{1+γ/2}) → ∞.

*Claim: g_j ≤ 1 for n_i ≤ j ≤ tn_i, i ≥ 0 (n_0 large).* We have M_{n_i} ≤ (log n_i)^{n_i} (A ≤ a_i ≤ log n_i up to n_i; A = 1 up to n_0), and A = n_i^{1+γ} on (n_i,tn_i]. So
log g_j ≤ n_i log log n_i + (j−n_i)(1+γ)log n_i − j log n_i + j ≤ n_i(log log n_i + t − γ log n_i) ≤ 0, where γj ≤ n_i was used.

Hence A'(j) = Bj for n_i < j ≤ tn_i (g_j ≤ 1 = m_0). Also A'(j) = Bj for a_i < j ≤ n_i, i ≥ 1, since there g_j < g_{j−1}; and for j ≤ n_0, since g_j = 1/j!. So **A'(j) = Bj on (0,tn_0] and on (a_i,tn_i] for i ≥ 1.**

*Linear bound.* Let N := N_A(e^{−l}), N' := N_{A'}(e^{−l}), p := [l]; N ≥ p. If A'(j) = Bj on (p_1,m], p_1 ≥ p and m+1 ≥ e^{eB}(p_1+1), then S_{A'}(l,m) ≥ B^{−1}log((m+1)/(p_1+1)) ≥ e, so N' < m.
If p < n_0, take p_1 = p, m = ⌈e^{eB}(p+1)⌉ ≤ tn_0: N' ≤ e^{eB}(N+1)+1. Let n_{i−1} ≤ p < n_i, i ≥ 1. If p ≥ a_i, take again p_1 = p, m = ⌈e^{eB}(p+1)⌉ ≤ tn_i, with the same result. If p < a_i, take p_1 = ⌈a_i⌉, m = ⌈e^{eB}(p_1+1)⌉ ≤ n_i, so N' ≤ e^{eB}(a_i+2)+1;
and S_A(l,N) = (N−p)/a_i as long as N ≤ n_i, so N ≥ p+ea_i−1 ≥ a_i (p+ea_i ≤ n_i). In all cases N' ≤ CN+C' with C, C' depending only on B. ∎

**8.3 Proof of (b).** φ(x) = x+x(1−x)/10, φ' = 1.1−0.2x ∈ [0.9,1.1], φ''/2 = −1/10, κ = 1.1. Put c := 1/8, α := 1/5, q := α/c = 8/5.

*Upper bound for 𝒬_j. If A(j) ≥ cj for all j, then 𝒬_j ≤ q^jM_j.* Here |B_{j,k}| ≤ (j!/k!)[h^j](1.1h+h²/10)^k, and M_k/(c^kk!) is nondecreasing in k. So Σ_k|B_{j,k}|M_k ≤ j!·(M_j/(c^jj!))·[h^j] (1−(1.1h+h²/10)/8)^{−1}. The last function is
80/((5−h)(16+h)) = (80/21)(1/(5−h)+1/(16+h)), and its j-th coefficient is ≤ (80/21)(1/5+1/16)5^{−j} = 5^{−j} = α^j.
So a nondecreasing A' with M'_j ≥ q^jM_j for all j is admissible.

*The weights.* Let R_i ↑ ∞ and J_1 < J_2 < … be positive integers, 20 | J_i, L_0 := 0, L_i := 8R_iJ_i, J_{i+1} ≥ 2000(L_i+1), J_1 ≥ 2000. Let

A(j) := j/8 for L_{i−1} < j ≤ J_i,  A(j) := R_iJ_i for J_i < j ≤ L_i;
A'(j) := 1.6j for L_{i−1} < j ≤ J_i/20,  A'(j) := 0.08J_i for J_i/20 < j ≤ J_i,  A'(j) := 1.6R_iJ_i for J_i < j ≤ L_i.

Both are nondecreasing, A(j) ≥ j/8, liminf A(j)/j = 1/8, Σ1/A = ∞. With k = 2J_i: M_k ≥ 8^{−J_i}J_i!(R_iJ_i)^{J_i}, so (M_k/k!)^{1/k} ≥ (R_i/(8e))^{1/2}/2 → ∞.

*Admissibility.* E_j := log(M'_j/(q^jM_j)) = Σ_{s≤j}log(A'(s)/(1.6A(s))). The terms are log 8 for L_{i−1} < s ≤ J_i/20, 0 for J_i < s ≤ L_i, and log(0.4J_i/s) for J_i/20 < s ≤ J_i. Let E_{L_{i−1}} ≥ 0 (true for i = 1) and write J = J_i, L = L_{i−1}. For j = yJ ∈ (J/20,J], since the terms decrease in s,
E_j ≥ (J/20−L)log 8 + ∫_{J/20}^{yJ}log(0.4J/s)ds − log 20 = J[y(1+log(0.4/y)) − 1/20] − L log 8 − log 20. The bracket is concave in y, equal to (log 8)/20 > 0.1 at y = 1/20 and to 0.95+log 0.4 > 0.033 at y = 1. So E_j ≥ 0.033J−2.1L−3 ≥ 0. Hence E_j ≥ 0 for all j, by induction on i.

*Linear bound.* Let p := [l], N := N_A(e^{−l}) ≥ p, N' := N_{A'}(e^{−l}), L_{i−1} ≤ p < L_i, J = J_i, R = R_i, L = L_{i−1}.
(1) p+1 ≤ J/1600: on (p,J/20] A' = 1.6j, and with m = ⌈e^{1.6e}(p+1)⌉ ≤ 78(p+1) ≤ J/20 we get S_{A'}(l,m) ≥ e; N' ≤ 78(N+1).
(2) J/1600 < p+1, p ≤ 0.78J: S_{A'}(l,J) ≥ 0.22J/(0.08J) = 2.75 > e, so N' < J ≤ 1600(N+1).
(3) 0.78J < p < J: S_A(l,J) ≤ 8log(J/p) < 1.99, so N ≥ J+0.7RJ−1 (the plateau (J,8RJ] is long enough); and S_{A'}(l,J+m') ≥ m'/(1.6RJ) ≥ e for m' = ⌈1.6eRJ⌉ ≤ 7RJ, so N' ≤ J+4.4RJ+1 ≤ CN.
(4) J ≤ p < L_i: A(j) ≥ RJ for j > J, so N ≥ p+eRJ−1 ≥ RJ; and A' = 1.6j on (L_i,J_{i+1}/20] gives, with m = ⌈e^{1.6e}(L_i+1)⌉ ≤ J_{i+1}/20, N' ≤ 78(8RJ+1) ≤ CN.
So N' ≤ C(N+1) with an absolute constant C. ∎

## 9. Theorem 5

Write g_k := M_k/k!, h_i := h^{(i)}/i! (so |h_i| ≤ g_i). Expanding 1/h(x+u) = h^{−1}Σ_m(−1)^m(Σ_{i≥1}h_iu^i/h)^m and multiplying by f,

(9.1) |(f/h)^{(n)}|/n! ≤ g_n/b + Σ_{m=1}^n b^{−m−1}Σ g_{i_0}g_{i_1}…g_{i_m}, the inner sum over i_0 ≥ 0, i_1,…,i_m ≥ 1, i_0+…+i_m = n; it has binom(n,m) terms.

**(a)** a_j = A(j)/j nondecreasing means that g is log-convex: g_ig_j ≤ g_{i−1}g_{j+1} for 1 ≤ i ≤ j. Moving all but one of the indices i_1,…,i_m down to 1 and i_0 to 0, g_{i_0}…g_{i_m} ≤ g_1^{m−1}g_{n−m+1} = a_1^{m−1}g_n/(a_{n−m+2}…a_n) ≤ g_na_1^m/(a_1a_2…a_m), as a_{n−m+1+s} ≥ a_{1+s}.
So ||(f/h)^{(n)}|| ≤ M_n(1/b+2^nΣ_{m≥1}b^{−m−1}a_1^m/(a_1…a_m)) ≤ 2^nM_nQ_b. The series converges since a_j → ∞. So f/(Q_bh) ∈ C_{2A}. As |h| ≤ 1, its norm is ≥ ||f||/Q_b > e^{−(n_f+1)}/Q_b, and its Bang degree in C_{2A} is N_A^{(2e)} of its norm. ∎

**(b)** Here g_k = r^{−k}, so by (9.1) ||(f/h)^{(n)}|| ≤ n!r^{−n}b^{−1}(1+1/b)^n ≤ b^{−1}n!(2/(br))^n (b ≤ 1 because |h| ≤ 1). With C = 4, r' = br/4: ||(bf/(4h))^{(n)}|| ≤ n!r'^{−n} = M'_n. The norm of bf/(4h) is ≥ b||f||/4, so l' := log(1/||bf/(4h)||) < n_f+1+log(1/b)+log 4. If N is the Bang degree in C_{A'}, then
e/r' > Σ_{[l']<j≤N}1/j ≥ log((N+1)/([l']+1)), so N < e^{e/r'}(l'+1) ≤ e^{e/r'}(n_f+log(1/b)+4). ∎

**(c)** ||h_t|| = (1+t²)/4 ∈ [1/4,1/2], ||h_t'|| = ||h_t''|| = 1/2, so h_t, f ∈ C_A for A(j) = j, with norms ≥ 1/4 and Bang degrees ≤ N_A(1/4). q_t = t²/(x²+t²), ||q_t|| = q_t(0) = 1. Let q_t ∈ C_{A'}. From q_t = Σ(−1)^k(x/t)^{2k} near 0: M'_{2k} ≥ (2k)!t^{−2k}. From |q_t'(t)| = 1/(2t): M'_1 ≥ 1/(2t).
For k ≥ 1, A'(2k+1) ≥ (M'_{2k})^{1/(2k)} ≥ 2k/(et) ≥ 2(2k+1)/(3et). So M'_n ≥ c_1n!t^{−n} for all n ≥ 1 with c_1 = 2/(3e). By (6.1) with β_1 = t/c_1, β_j = t/j (j ≥ 2), Σ_{j≤N}1/A'(j) ≤ t(1/c_1+log N), which is < e if log N < e/t−1/c_1. So the Bang degree (l = 0) is ≥ exp(e/t−1/c_1)−1 ≥ exp(1/t) for 0 < t < t_0. ∎

**(d)** The hypothesis gives g_i ≤ H^ig_n^{i/n} for i ≤ n, so each product in (9.1) is ≤ H^ng_n, and ||(f/h)^{(n)}|| ≤ H^nM_nb^{−1}(1+1/b)^n ≤ b^{−1}(2H/b)^nM_n. So bf/(2h) ∈ C_{sA}, s = 2H/b; its norm is ≥ (b/2)||f|| > (b/2)e^{−(n_f+1)}, and its Bang degree is N_A^{(se)} of its norm.
For arbitrary A the weight A^(j) = j max_{i≤j}A(i)/i is nondecreasing, ≥ A, and M^_k/k! is a product of nondecreasing factors, so (M^_k/k!)^{1/k} is nondecreasing: H = 1. As C_A ⊂ C_{A^}, the first part applies to A^; the bound ||f|| > e^{−(n_f+1)} with n_f from C_A is unchanged. ∎

## 10. Theorem 11

**Landau's inequality.** Let u ∈ C²[0,1], ||u|| ≤ U_0, ||u''|| ≤ U_2. For x ∈ [0,1] and 0 < s ≤ 1/2 one of x±s is in [0,1], so |u'(x)| ≤ 2||u||/s+sU_2/2. With s = (||u||/U_0)^{1/2}/2 this gives ||u'|| ≤ C(U_0,U_2)||u||^{1/2}.

Let Σ|c_i| = 1, g = Σc_if_i. Then ||g^{(j)}|| ≤ M_j, g ∈ C_A. Applying Landau's inequality to g, g', …, g^{(m−2)} we get ||g^{(j)}|| ≤ C_j||g||^{2^{−j}} ≤ C_j||g||^{2^{1−m}} for 0 ≤ j ≤ m−1 (||g|| ≤ 1), with C_j depending on M_0,…,M_m. Choose i with |c_i| ≥ 1/m. Replacing f_i by g in the Wronskian multiplies it by c_i. Expanding along the row of g,
||W|| ≤ m||W(…,g,…)|| ≤ C max_{j<m}||g^{(j)}|| ≤ C||g||^{2^{1−m}}, C = C(m,A(1),…,A(m)). This is the converse inequality (for every g, so also for the minimum). In particular ||g|| > 0, and log(1/||g||) ≤ 2^{m−1}(log(1/||W||)+log C) ≤ 2^{m−1}(max(0,log(1/||W||))+C). The bound for n_g = N_A(||g||) follows by monotonicity. ∎

## 11. Theorem 6

**(a)** u := f'/A(1) satisfies ||u^{(j)}|| ≤ M_{j+1}/A(1) = A(2)…A(j+1), and ||u|| > e^{−(n+1)}. Let p := ||f'|| > A(1)e^{−(n+1)}, |f'(x)| = p. Choose the side of x on which [0,1] has length ≥ 1/2. At distance s ≤ 1/2 from x on this side |f'| ≥ p−M_2s with constant sign as long as this is positive. So 2||f|| ≥ pη−M_2η²/2 for η = min(p/M_2,1/2).
If p/M_2 ≤ 1/2: ||f|| ≥ p²/(4M_2) > (A(1)/(4A(2)))e^{−2(n+1)}. If p/M_2 > 1/2: ||f|| ≥ (p/2−M_2/8)/2 ≥ p/8 > (A(1)/8)e^{−(n+1)}. So log(1/||f||) ≤ l, and n_f ≤ N_A(e^{−l}). ∎

**(b)** ||f'|| ≥ w, so with u = f'/A(1), l_u := log(1/||u||) ≤ log A(1)+log(1/w) ≤ l−1. If N is the Bang degree of u for the weight A(·+1), then e > Σ_{l_u<j≤N}1/A(j+1) = S_A(l_u+1,N+1), so N+1 ≤ N_A(e^{−(l_u+1)}) ≤ N_A(e^{−l}). (If N = ∞, then also N_A(e^{−l}) = ∞.) ∎

## 12. Remarks and checks

1. *Where [NSV] loses the rounding.* [NSV, Cor. 2.3] gives for a zero of order N only Σ_{l+1≤j≤N}1/A(j) < e, i.e. for non-integer l the term j = [l]+1 is lost. Theorem 1 gains exactly this step: |f| is one factor e smaller than Bang's norm B_f near a flat point. In the printed proof of [NSV, Theorem A] the general case adds two sums
 with N_1−K and N_2−K terms (K = [l]) and compares them with N_1+N_2−K terms; K terms are missing. The path argument in §2 (go to the nearer end and back) repairs this at the price of the length 1+d, and (c) is what the two one-sided estimates give directly. Whether N ≤ n_f holds without a condition on x_0 is not decided here (and not claimed in the statements).
2. *Special cases.* A ≡ a constant: S_A(l,N) = (N−[l])/a, so N_A(e^{−l}) is the largest integer < [l]+ea; no composition question arises from large A(j)/j, and 7(iii) gives a linear bound. A(j) = j/r: Theorem 5(b), (c), and again 7(iii). Theorem 9(b) with A(j)/j → ∞: every c is allowed, so for κ > 2 no linear bound; Theorem 9(a) covers every κ > 1. Theorem 10(b) is consistent with Theorem 9: there c = 1/8 and κ = 1.1 < 2+2/(ec) = 7.9.
3. *Theorem 8 and [FK].* The affine map S^{−1} and the contradiction "compact operator, fixed point with derivative 1" are the idea of the proof of [Feinstein–Kamowitz, Theorem 1.2] (endomorphisms of D([0,1],M) for non-analytic algebra weights have ||φ'|| ≤ 1). §5.2 has no hypothesis on M and gives the factor q^j; compactness comes from the factor δ^j.
4. *Theorem 5 and Gröchenig–Klotz, Theorem 2.14:* that theorem is a norm control for inversion under a condition of the type of a_j → ∞; no Bang degrees occur there. Siddiqi's paper was not read; it is needed only for the comment that (d) is optimal.
5. *Numerics (evidence only).* Theorem 1: extremal system D_j = min(1,D_j(0)+A(j+1)∫D_{j+1}) for 1500 random weights, N ≤ 8: max of e^kD_0(h_{k−1}) is 1.0000 under the first hypothesis (equality for N = k = 1) and 0.993 under the second. The two scalar inequalities of Lemma 1.1 on grids; Lemma 6.1 on 4000 random pairs (A,A');
 Theorem 10(b) with J_1 = 2000, R_1 = 10: A, A' nondecreasing, E_j ≥ log 8, N' ≤ 58(N+1) for l < 20000. No violation.
