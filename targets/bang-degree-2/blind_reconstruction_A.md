Curated by Paata Ivanisvili

# Blind reconstruction A — target `bang-degree-2` (problems N144, N145)

Level 1: written from `blind_statements_A.md` and [NSV] (arXiv:math/0208233v2) alone. Started 23:33 PT, 21 December 2026. WORK IN PROGRESS (saved in pieces).

## Verdict table (preliminary)

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (flat points, both parts) | VALID, complete proof | §1 |
| Theorem 2 (zeros) (a), (b), (c) | VALID, complete proof | §2 |
| Theorem 3 (Remez) | VALID, complete proof | §3 |
| Theorem 4 (products) | VALID, complete proof | §4 |
| Theorems 9, 10, 7, 8, 5, 11, 6 | in work | – |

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
