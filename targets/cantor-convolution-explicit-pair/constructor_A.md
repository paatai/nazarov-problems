Curated by Paata Ivanisvili

# N189 (Target 2): a computable contraction ratio outside Shmerkin's exceptional set, and computable pairs (a*, b) with absolutely continuous μ_{a*} ∗ μ_b

**Problem:** N189 (Nazarov–Peres–Shmerkin, Israel J. Math. 187 (2012)); bears also on N190(a).
**Role:** Constructor A, Target 2 ("a computable pair").
**Times (Pacific):** first start 21:53 PT Monday 21 December 2026 (session interrupted); restarted 22:26 PT; this version completed 23:10 PT Monday 21 December 2026.

## Status: PROVED (pending hostile audit and blind reconstruction)

There is an explicit algorithm which computes a real number θ* ∈ [17/4, 19/4] (nested rational intervals of length 2^{-m-1}) such that, for **every** integer k ≥ 1, the number θ*^{k/2} passes the Erdős–Kahane test with explicit constants. Consequently a* := θ*^{-1/2} ∈ (0.458, 0.486) is a computable point of (0,1) outside the exceptional set E of Shmerkin's theorem [Shm14, Theorem 1.3], every measure μ_{a*^k} has power Fourier decay, and θ*^{k/2} is never an integer. From the source paper's own Theorem 1.1 [NPS, Thm 1.1] and Shmerkin's convolution lemma [Shm14, Lemma 2.1] we get: for every b ∈ (0,1/2) with log b/log a* ∉ ℚ and d_{a*²}+d_b > 1 — in particular **b = 1/3** — the measure μ_{a*} ∗ (μ_b ∘ S_r^{-1}) has an L² density for **every** r ≠ 0, including r = 1. Using Shmerkin's Theorem 1.3 as a black box, the same holds (absolutely continuous, fractional derivatives in L²) whenever d_{a*}+d_b > 1 and log b/log a* ∉ ℚ; in particular for b = 1/M with 3 ≤ M ≤ 536 (for example the pairs (a*,1/3), (a*,1/4)).

**Not claimed:** a closed formula for a* or θ*; that θ* is algebraic or otherwise recognizable; anything about μ_{1/3} ∗ μ_{1/4} or any other pair of reciprocals of Pisot numbers; any bound on the running time of the algorithm beyond finiteness (the sets it enumerates grow exponentially with the precision; see §4.3). The decimal digits of θ* reported in §4.4 come from running an implementation and are [numerical] until the code is checked independently. The algorithm's correctness does not depend on them.

---

## Claims (self-contained)

**Definitions.**
* For 0 < c < 1/2: μ_c = law of (1−c)Σ_{j≥0} ω_j c^j with i.i.d. fair bits ω_j ∈ {0,1}; C_c = supp μ_c; d_c = log 2/log(1/c). S_r(x) = rx. ‖x‖ = distance from x to ℤ. μ̂(ξ) = ∫e^{−2πiξx}dμ(x).
* 𝒟 = {Borel probability measures μ on ℝ: |μ̂(ξ)| ≤ C|ξ|^{−σ} for some C, σ > 0, all ξ ≠ 0} (power Fourier decay).
* (Shmerkin [Shm14, Prop. 2.2–2.3 and §3.2].) For ℓ ∈ ℕ let G_ℓ be the set of θ > 1 with
 liminf_{N→∞} (1/N) min_{t∈[1,θ]} #{n ∈ {0,…,N−1} : ‖tθ^n‖ ≥ 1/ℓ} > 1/ℓ.
 Let Ẽ = {λ ∈ (0,1) : λ^{−1} ∉ ∪_ℓ G_ℓ} and E = {λ ∈ (0,1) : λ^k ∈ Ẽ for some k ∈ ℕ = {1,2,…}}.

**Theorem A (a computable point outside E).** The algorithm of §4 outputs, for each m ≥ 0, a closed interval J_m ⊂ [17/4, 19/4] with rational endpoints, |J_m| = 2^{−m−1}, J_{m+1} ⊂ J_m. Let θ* be the point of ∩_m J_m and a* = θ*^{−1/2}. Then:
1. for every integer k ≥ 1, θ*^{k/2} ∈ ∪_ℓ G_ℓ; hence a* ∉ E;
2. for every k ≥ 1 and every homogeneous self-similar measure with contraction ratio a*^k (maps a*^k x + t_i, distinct t_i, positive weights), in particular for μ_{a*^k}, the measure belongs to 𝒟;
3. θ*^{k/2} ∉ ℤ for every k ≥ 1; hence log a*/log b ∉ ℚ for b = 1/M, every integer M ≥ 2.

Numerically: a* ∈ [(19/4)^{−1/2}, (17/4)^{−1/2}] ⊂ (0.4588, 0.4851), d_{a*} ∈ (0.8897, 0.9582), d_{a*²} = log 2/log θ* ∈ (0.4448, 0.4791).

**Corollary A (from the source paper's Theorem 1.1).** Let b ∈ (0,1/2) with log b/log a* ∉ ℚ and log 2/log θ* + d_b > 1. Then for every real r ≠ 0, μ_{a*} ∗ (μ_b ∘ S_r^{−1}) is absolutely continuous with a density in L²(ℝ). This applies to b = 1/3, and to every b ∈ [0.2870, 1/2) with log b/log a* ∉ ℚ.

**Corollary B (from Shmerkin's Theorem 1.3).** Let b ∈ (0,1/2) with log b/log a* ∉ ℚ and d_{a*} + d_b > 1. Then for every real r ≠ 0, μ_{a*} ∗ (μ_b ∘ S_r^{−1}) is absolutely continuous with fractional derivatives in L² (in particular with an L² density), and C_{a*} + rC_b has positive Lebesgue measure. This applies to b = 1/M for every integer 3 ≤ M ≤ 536.

**Allowed black boxes.** [NPS, Theorem 1.1 and (1.2)]; [Shm14, Lemma 2.1, Proposition 2.3, Theorem 1.3 with its proof's definition of E]; the energy formula [Mat95, Lemma 12.12]. Everything else is proved below.

---

## Claim ledger

| # | Claim | Tag |
|---|---|---|
| L1 | Explicit Erdős–Kahane covering (Lemma 1) | [proved] §1 |
| L2 | Good parameters: power decay and membership in G_ℓ (Lemma 2) | [proved] §2 |
| L3 | Measure bounds for the coverings (Lemma 3) | [proved] §3; constants certified by `code_A/check_constants.py` (interval arithmetic) |
| P4 | The algorithm converges to a point outside the bad open set U (Proposition 4) | [proved] §4 |
| A | Theorem A (1)–(3) | [proved] §5, using [Shm14, Prop. 2.3] only for the general measures in (2) |
| CA | Corollary A | [proved] §6, using [NPS, Thm 1.1] and [Shm14, Lemma 2.1] (both refereed) |
| CB | Corollary B | [proved] §6, using [Shm14, Thm 1.3] (refereed) |
| N | First decimal digits of θ* (§4.4) | [numerical] |
| R | Power decay for an explicit algebraic a < 1/2 is out of reach of present methods (§7) | heuristic remark with precise implications, not a theorem |

---

## 1. An explicit Erdős–Kahane covering

Fix real numbers 1 < φ_0 < φ_1 and put
 A = 1.5φ_1 + 0.5, K = φ_1 + 1 + (φ_1 + 0.5)(1 + A), ε_0 = 1/(2K), P = (φ_1+1)(φ_1²+1).
Fix δ = 1/1000 and for N ≥ 2 let β_N = ⌈δ(N+1)⌉ − 1 (the largest integer < δ(N+1)) and ρ_N = (1+A)/(2φ_0^{N−1}).

**Definition.** For N ≥ 2 let
 E_N = {φ ∈ [φ_0, φ_1] : there is t ∈ [1, φ] with #{0 ≤ n ≤ N : ‖tφ^n‖ ≥ ε_0} < δ(N+1)}.
Let M_N be the set of integer sequences (m_0, …, m_N) with 1 ≤ m_0 ≤ φ_1 + 1/2, 1 ≤ m_1 ≤ φ_1² + 1/2, all m_n ≥ 1, for which there is a set T ⊂ {0, …, N−2} with |T| ≤ 3β_N such that, writing Δ_n = m_{n+2} − m_{n+1}²/m_n,
 |Δ_n| < 1/2 for n ∉ T, and |Δ_n| ≤ K/2 for n ∈ T.
Let F_N = ∪_{(m_n) ∈ M_N} [m_N/m_{N−1} − ρ_N, m_N/m_{N−1} + ρ_N].

M_N is finite and can be listed by a finite computation (choose m_0, m_1, T, and at each n ∈ T one of the at most K+1 admissible integers; off T the next term is forced). F_N is a finite union of closed intervals with rational endpoints whenever φ_0 is rational, and with explicitly computable endpoints in general.

**Lemma 1.** (a) E_N ⊂ F_N. (b) #M_N ≤ P·Σ_{j=0}^{3β_N} C(N−1, j)(K+1)^j. (c) Leb(F_N) ≤ #M_N·(1+A)φ_0^{1−N}.

*Proof.* (a) Let φ ∈ E_N and t a witness. For 0 ≤ n ≤ N let m_n be the integer nearest to tφ^n (either one in case of a tie) and ε_n = tφ^n − m_n, so |ε_n| ≤ 1/2. Since tφ^n ≥ 1, m_n ≥ 1. Since t ∈ [1, φ], tφ ∈ [φ, φ²] and φ ≤ φ_1, we have m_0 ≤ φ_1 + 1/2 and m_1 ≤ φ_1² + 1/2.

*Bounds on ratios.* Put X = tφ^n ≥ 1. Then m_{n+1} ≤ φX + 1/2. If X < 3/2 then m_n ≥ 1 and m_{n+1}/m_n ≤ 1.5φ + 0.5. If X ≥ 3/2 then m_n ≥ X − 1/2 > 0 and m_{n+1}/m_n ≤ g(X) := (φX + 1/2)/(X − 1/2); g'(X) = −(φ+1)/(2(X−1/2)²) < 0, so g(X) ≤ g(3/2) = 1.5φ + 0.5. Hence m_{n+1}/m_n ≤ A. Also m_{n+1}/(tφ^n) = (φX − ε_{n+1})/X ≤ φ + 1/(2X) ≤ φ + 1/2.

*The basic identity.* Since tφ^{n+1} = φ·tφ^n,
 m_{n+2} = φ(m_{n+1} + ε_{n+1}) − ε_{n+2}, and φ = (m_{n+1} + ε_{n+1})/(m_n + ε_n).
Hence φ − m_{n+1}/m_n = (m_nε_{n+1} − m_{n+1}ε_n)/(m_n(m_n + ε_n)) and
 Δ_n = m_{n+2} − m_{n+1}²/m_n = (φε_{n+1} − ε_{n+2}) + (m_{n+1}/(tφ^n))·(ε_{n+1} − (m_{n+1}/m_n)ε_n),
using m_n + ε_n = tφ^n. With the ratio bounds and φ ≤ φ_1,
 |Δ_n| ≤ φ|ε_{n+1}| + |ε_{n+2}| + (φ + 1/2)(|ε_{n+1}| + A|ε_n|) ≤ K·max(|ε_n|, |ε_{n+1}|, |ε_{n+2}|).   (1.1)

*The set T.* Let B = {0 ≤ n ≤ N : |ε_n| ≥ ε_0} = {n ≤ N : ‖tφ^n‖ ≥ ε_0}; by assumption |B| < δ(N+1), so |B| ≤ β_N. Let T = {n ∈ {0,…,N−2} : {n, n+1, n+2} ∩ B ≠ ∅}; then |T| ≤ 3|B| ≤ 3β_N. For n ∉ T, all three |ε| are < ε_0 = 1/(2K), and (1.1) gives |Δ_n| < 1/2. For every n, (1.1) and |ε| ≤ 1/2 give |Δ_n| ≤ K/2. So (m_0, …, m_N) ∈ M_N.

*Location of φ.* φ − m_N/m_{N−1} = (m_{N−1}ε_N − m_Nε_{N−1})/(m_{N−1}·tφ^{N−1}), so
 |φ − m_N/m_{N−1}| ≤ (|ε_N| + (m_N/m_{N−1})|ε_{N−1}|)/(tφ^{N−1}) ≤ (1/2)(1 + A)/φ_0^{N−1} = ρ_N,
using t ≥ 1, φ ≥ φ_0. Hence φ ∈ F_N.

(b) There are at most (φ_1 + 1/2)(φ_1² + 1/2) ≤ P choices of (m_0, m_1). Given T with |T| = j, the sequence is determined step by step: for n ∉ T, m_{n+2} is the unique integer (if any) at distance < 1/2 from m_{n+1}²/m_n; for n ∈ T it lies in a closed interval of length K, hence takes at most ⌊K⌋ + 1 ≤ K + 1 values. Summing over T ⊂ {0,…,N−2} with |T| = j ≤ 3β_N gives (b).

(c) Each interval of F_N has length 2ρ_N = (1+A)φ_0^{1−N}. □

**Corollary 1 (explicit exponential bound).** For all N ≥ 2,
 #M_N ≤ P·exp(N[0.020445 + 0.003003·log(K+1)]), hence Leb(F_N) ≤ Q·e^{−cN},
with Q = P(1+A)φ_0 and c = log φ_0 − 0.020445 − 0.003003·log(K+1).

*Proof.* If N ≤ 999 then β_N = 0, the sum in Lemma 1(b) equals 1, and the claim is trivial. If N ≥ 1000 then J := 3β_N ≥ 3 and J ≤ 3δ(N+1) = 0.003(N+1) ≤ 0.003003N. Using Σ_{j≤J} C(n,j) ≤ (en/J)^J for 1 ≤ J ≤ n, and that J ↦ (en/J)^J is increasing for J ≤ n (its logarithmic derivative is log(n/J) ≥ 0), with n = N − 1 < N:
 Σ_{j≤J} C(N−1,j)(K+1)^j ≤ (K+1)^{0.003003N}·(e/0.003003)^{0.003003N} = (K+1)^{0.003003N} e^{0.003003(1+log(1/0.003003))N},
and 0.003003(1 + log(1/0.003003)) = 0.0204448549… ≤ 0.020445 (certified in `check_constants.py`). Then Lemma 1(c). □

## 2. Good parameters

Call φ ∈ [φ_0, φ_1] **good** (for the data φ_0, φ_1, δ = 1/1000 and a threshold N_0 ≥ 2) if φ ∉ F_N for all N ≥ N_0. By Lemma 1(a), if φ is good then
 for all N ≥ N_0 and all t ∈ [1, φ]: #{0 ≤ n ≤ N : ‖tφ^n‖ ≥ ε_0} ≥ δ(N+1).   (2.1)

**Lemma 2.** Let φ satisfy (2.1). Then:
(a) φ ∈ G_ℓ for every integer ℓ ≥ max(⌈1/ε_0⌉, 1001);
(b) φ ∉ ℤ;
(c) if moreover φ > 2, then μ_{1/φ} ∈ 𝒟; explicitly, |μ̂_{1/φ}(ξ)| ≤ ((1 − 1/φ)|ξ|)^{−σ} for (1 − 1/φ)|ξ| ≥ φ^{N_0+1}, with σ = δ·log(1/cos(πε_0))/log φ.

*Proof.* (a) For N ≥ N_0 + 1 apply (2.1) to N − 1: for every t ∈ [1,φ], #{0 ≤ n ≤ N−1 : ‖tφ^n‖ ≥ ε_0} ≥ δN. Since 1/ℓ ≤ ε_0, the same count with threshold 1/ℓ is ≥ δN. So the liminf in the definition of G_ℓ is ≥ δ = 1/1000 > 1/ℓ.
(b) If φ = M ∈ ℤ, then t = 1 ∈ [1,φ] gives ‖tφ^n‖ = 0 for all n, contradicting (2.1).
(c) Let c = 1/φ. Since μ_c is the law of (1−c)Σω_jc^j with independent ω_j, μ̂_c(ξ) = Π_{j≥0}(1 + e^{−2πi(1−c)c^jξ})/2 and |μ̂_c(ξ)| = Π_{j≥0}|cos(π(1−c)c^jξ)|. The function is even, so let ξ > 0 with (1−c)ξ ≥ φ^{N_0+1}; write (1−c)ξ = tφ^N with t ∈ [1, φ) and N ≥ N_0 + 1. The factors with j = N − n, 0 ≤ n ≤ N, are |cos(πtφ^n)| = cos(π‖tφ^n‖), and the other factors are ≤ 1. Since cos is decreasing on [0, π/2], |μ̂_c(ξ)| ≤ cos(πε_0)^{#{n≤N: ‖tφ^n‖ ≥ ε_0}} ≤ cos(πε_0)^{δ(N+1)}. As (1−c)ξ < φ^{N+1}, N + 1 > log((1−c)ξ)/log φ, which gives the bound. □

## 3. The families and their measure

Let I = [17/4, 19/4] and, for k ≥ 1, π_k(θ) = θ^{k/2}. For each k apply §1–2 with
 φ_0^{(k)} = (17/4)^{k/2}, φ_1^{(k)} = (19/4)^{k/2}, δ = 1/1000, N_0(k) = 40·2^{k−1},
and write A_k, K_k, ε_0^{(k)}, P_k, Q_k, c_k, M_N^{(k)}, F_N^{(k)} for the corresponding objects. For a closed interval [x − ρ, x + ρ] let 2[x−ρ, x+ρ] denote the open interval (x − 2ρ, x + 2ρ), and let 2F_N^{(k)} be the union of the doubled intervals. Define the open set
 U = ∪_{k≥1} ∪_{N ≥ N_0(k)} π_k^{−1}(2F_N^{(k)}) ⊂ (0, ∞).

**Lemma 3.** (a) For all k ≥ 1: c_k ≥ 0.69k and Q_k ≤ 4e^{3.84k}. (b) For every Borel S ⊂ (0,∞) and k ≥ 1, Leb(I ∩ π_k^{−1}(S)) ≤ 4.36·Leb(S). (c) Leb(I ∩ U) ≤ 2.7·10^{−9}. (d) For L ≥ 5 put y_L = e^{3.84 − 0.69(L+1)} and τ̄(L) = 70·y_L/(1 − y_L). Then Leb(I ∩ (U ∖ U_L)) ≤ τ̄(L), where U_L = ∪_{k≥1} ∪_{N_0(k) ≤ N ≤ L} π_k^{−1}(2F_N^{(k)}) (a finite union: only k with N_0(k) ≤ L occur).

*Proof.* (a) For k ≤ 60 this is a finite interval-arithmetic computation (`code_A/check_constants.py`, all 120 inequalities certified). For k ≥ 61: K_k + 1 = 1.5φ_1² + 3.25φ_1 + 2.75 ≤ 7.5φ_1² = 7.5(19/4)^k, so c_k ≥ (k/2)log(17/4) − 0.020445 − 0.003003(log 7.5 + k log(19/4)) ≥ 0.71877k − 0.0265 ≥ 0.69k. Also P_k(1 + A_k) = 1.5(φ_1+1)²(φ_1²+1) ≤ 4φ_1^4 for φ_1 ≥ (19/4)^{1/2} (the ratio 1.5(1+1/φ)²(1+1/φ²)/4 is decreasing in φ and equals 0.966 at φ = (19/4)^{1/2}), so Q_k ≤ 4φ_1^4φ_0 = 4exp(k(2log(19/4) + (1/2)log(17/4))) ≤ 4e^{3.84k}, as 2log(19/4) + (1/2)log(17/4) = 3.83975….
(b) On I, d(θ^{k/2})/dθ = (k/2)θ^{k/2−1} ≥ min((1/2)(19/4)^{−1/2}, 1) ≥ 1/4.36 (k = 1 gives the minimum 0.2294…; for k ≥ 2 the derivative is ≥ 1 since θ ≥ 1). So π_k is a C¹ bijection from I onto its image with inverse Lipschitz constant ≤ 4.36.
(c) By (b), Lemma 1(c) and Corollary 1, Leb(I ∩ π_k^{−1}(2F_N^{(k)})) ≤ 4.36·2·Q_ke^{−c_kN}. Summing over N ≥ N_0(k) ≥ 40 and k ≥ 1 gives at most Σ_k 8.72·Q_ke^{−40c_k}/(1 − e^{−c_k}) ≤ 2.6957·10^{−9} (certified in `check_constants.py`, with the tail k > 60 bounded through (a)).
(d) A pair (k, N) with N ≥ N_0(k) that does not occur in U_L has N ≥ L + 1. So the measure is at most Σ_k Σ_{N ≥ L+1} 8.72·Q_ke^{−c_kN} ≤ Σ_k 8.72·4e^{3.84k}e^{−0.69k(L+1)}/(1 − e^{−0.69}) ≤ 70·Σ_{k≥1} y_L^k = τ̄(L), since 8.72·4/(1 − e^{−0.69}) = 69.98… ≤ 70. □

## 4. The algorithm

### 4.1 Description
*Data:* I = [17/4, 19/4]; the finite sets U_L of Lemma 3(d) (each is a finite union of open intervals with endpoints (x ± 2ρ_N^{(k)})^{2/k}, x = m_N/m_{N−1} rational, clipped to (0, ∞); for k = 1, 2 the endpoints are rational); the explicit function τ̄.

*Step 0.* J_0 = I (length 1/2).
*Step i → i+1* (i ≥ 0). Let J', J'' be the left and right closed halves of J_i (length 2^{−i−2} each).
1. Let L_i be the least integer L ≥ 39 with τ̄(L) ≤ 2^{−i−6}|J_i|.
2. Compute rational numbers ũ', ũ'' with Leb(J' ∩ U_{L_i}) ≤ ũ' ≤ Leb(J' ∩ U_{L_i}) + 2^{−i−6}|J_i|, and likewise ũ'' for J''. (List the finitely many intervals of U_{L_i}; compute each endpoint to within 2^{−p} by a rational number; enlarge each interval by 2^{−p} on both sides; compute exactly the measure of the intersection of J' with the union of the enlarged rational intervals. With n_i intervals this overestimates by at most n_i·2^{2−p}; take p with n_i·2^{2−p} ≤ 2^{−i−6}|J_i|.)
3. J_{i+1} = J' if ũ' ≤ ũ'', otherwise J_{i+1} = J''.

Each step is a finite computation, the J_i are nested closed intervals with rational endpoints and |J_i| = 2^{−i−1}, so θ* = ∩_i J_i is a computable real number.

### 4.2 Correctness

**Proposition 4.** θ* ∉ U.

*Proof.* Let v_i = Leb(J_i ∩ U)/|J_i|. By Lemma 3(c), v_0 ≤ 2·2.7·10^{−9}. At step i, by Lemma 3(d) and the choice of L_i, Leb(J ∩ U) ≤ Leb(J ∩ U_{L_i}) + 2^{−i−6}|J_i| for J ∈ {J', J''}. Hence
 Leb(J_{i+1} ∩ U) ≤ min(ũ', ũ'') + 2^{−i−6}|J_i| ≤ (ũ' + ũ'')/2 + 2^{−i−6}|J_i|
 ≤ (Leb(J' ∩ U) + Leb(J'' ∩ U))/2 + 2^{−i−6}|J_i| + 2^{−i−6}|J_i| = Leb(J_i ∩ U)/2 + 2^{−i−5}|J_i|.
Dividing by |J_{i+1}| = |J_i|/2 gives v_{i+1} ≤ v_i + 2^{−i−4}. So v_i ≤ v_0 + 1/8 < 1/4 for all i.
Suppose θ* ∈ U. U is open, so (θ* − r, θ* + r) ⊂ U for some r > 0; θ* ∈ J_i and |J_i| → 0, so J_i ⊂ U for large i, i.e. v_i = 1. Contradiction. □

### 4.3 Cost
For N ≤ 999 we have β_N = 0, so M_N^{(k)} consists of at most P_k "forced" sequences, each determined by (m_0, m_1) through m_{n+2} = nearest integer to m_{n+1}²/m_n. Since τ̄(L) ≈ 70e^{3.84 − 0.69(L+1)}, step i needs L_i ≈ 2.01i + 20, so the first ≈ 490 steps (≈ 147 decimal digits) use only forced sequences, and only the families k with 40·2^{k−1} ≤ L_i (k ≤ 5 for L_i ≤ 999). Beyond that, M_N contains sequences with a few free steps and the enumeration grows like N^{3β_N}(K+1)^{3β_N}. The algorithm is finite at every step but not efficient.

### 4.4 Digits (numerical illustration) and what they do not show
`code_A/compute_theta.py` implements §4.1 for all steps whose truncation level satisfies L_i ≤ L_MAX ≤ 999 (forced sequences only): forced sequences with exact integer arithmetic, endpoints (x ± 2ρ)^{2/k} enclosed by 1100-bit interval arithmetic and converted exactly to rationals, measures computed exactly with fractions, and the enclosure error checked against the slack 2^{−i−6}|J_i|. Run with L_MAX = 319 (families k = 1, 2, 3; 14000 intervals meet I; 79 s): **150 steps**, the computed part of the bad set never meets J_i, and the rule always keeps the left half. So θ* ∈ [17/4, 17/4 + 2^{−151}] (log: `code_A/compute_theta_log.txt`). [numerical]

This is what one should expect and it carries no information about θ*. In the range accessible to direct computation (N ≤ 999) the bad set is a union of tiny neighbourhoods of the limits of finitely many forced sequences m_{n+2} = round(m_{n+1}²/m_n) (numbers such as 2+√6 = 4.449…, (5+√17)/2 = 4.561…, 2+√7 = 4.645…, reached with error ≈ φ^{−N}). None of them is near 17/4, so the rule "left half on ties" keeps the left endpoint. The algorithm moves away from 17/4 only if 17/4 ∈ U, which can be detected only at levels N where the sets M_N contain non-forced sequences (N ≥ 1000) and is out of reach computationally. **We do not know whether θ* = 17/4.** If it were, Theorem A would say that μ_{4/17} has power Fourier decay and that a* = 2/√17 ∉ E; we do not expect this and do not claim it. For a rational parameter φ = 17/4, runs of good indices force 4^L | m_s (§7.4), and it appears that witnesses t with only O(log N) bad indices exist, which would put 17/4 into F_N^{(2)} for N of order 10^7; this is a heuristic, not a proof. Theorem A does not depend on any of this: θ* is a well-defined computable real for which (1)–(3) hold.

## 5. Proof of Theorem A

By Proposition 4, θ* ∉ U, so for every k ≥ 1 and every N ≥ N_0(k), π_k(θ*) = θ*^{k/2} ∉ 2F_N^{(k)} ⊇ F_N^{(k)}. Since θ* ∈ I, θ*^{k/2} ∈ [φ_0^{(k)}, φ_1^{(k)}]. So φ_k := θ*^{k/2} is good for the k-th family, and (2.1) holds for φ_k with N_0 = N_0(k).

(1) By Lemma 2(a), θ*^{k/2} ∈ ∪_ℓ G_ℓ for every k ≥ 1. With λ = a* = θ*^{−1/2}: (a*^k)^{−1} = θ*^{k/2} ∈ ∪_ℓ G_ℓ, so a*^k ∉ Ẽ for every k ∈ ℕ, i.e. a* ∉ E.

(2) For k ≥ 1, a*^k ∉ Ẽ, so [Shm14, Proposition 2.3] gives the claim for every homogeneous self-similar measure with ratio a*^k. For μ_{a*^k} itself this is Lemma 2(c), since φ_k = 1/a*^k > 2.

(3) By Lemma 2(b), θ*^{k/2} ∉ ℤ for all k ≥ 1. If log a*/log(1/M) = s/t with integers t ≥ 1, s (M ≥ 2), then s ≥ 1 and θ*^t = M^{2s} ∈ ℤ, contradicting k = 2t. □

## 6. Proof of the corollaries

**Splitting.** For 0 < a < 1/2, splitting the digits of μ_a into even and odd positions,
 (1−a)Σ_jω_ja^j = (1/(1+a))·[(1−a²)Σ_iω_{2i}(a²)^i] + (a/(1+a))·[(1−a²)Σ_iω_{2i+1}(a²)^i],
with independent brackets distributed as μ_{a²}. Hence μ_a = (μ_{a²}∘S_{1/(1+a)}^{−1}) ∗ (μ_{a²}∘S_{a/(1+a)}^{−1}).

**Corollary A.** Let a = a*, b and r ≠ 0 be as stated. Put σ = μ_{a²}∘S_{1/(1+a)}^{−1} and η = (μ_{a²}∘S_{a/(1+a)}^{−1}) ∗ (μ_b∘S_r^{−1}), so that μ_a ∗ (μ_b∘S_r^{−1}) = σ ∗ η.
* σ ∈ 𝒟: σ̂(ξ) = μ̂_{a²}(ξ/(1+a)), and μ_{a²} = μ_{1/θ*} ∈ 𝒟 by Theorem A(2) with k = 2.
* η = (μ_{a²} ∗ (μ_b∘S_λ^{−1}))∘S_{a/(1+a)}^{−1} with λ = r(1+a)/a ≠ 0. Since log b/log a² = (1/2)log b/log a ∉ ℚ, [NPS, Theorem 1.1] (stated for all 0 < a, b < 1 and all λ ≠ 0) gives that the lower correlation dimension of ν^λ_{a²,b} = μ_{a²} ∗ (μ_b∘S_λ^{−1}) equals min(d_{a²} + d_b, 1) = 1, because d_{a²} = log 2/log θ* and log 2/log θ* + d_b > 1. Lower correlation dimension is invariant under scaling, so dim_2 η = 1. (By [NPS, (1.2)], equivalently I_s(η) < ∞ for every s < 1.)
* [Shm14, Lemma 2.1(1)]: if ν ∈ 𝒟 and dim_2 μ = 1 then ν ∗ μ has an L² density (indeed fractional derivatives in L²). With ν = σ, μ = η we are done.
(For the reader: the lemma is a two-line computation. If |σ̂(ξ)| ≤ C|ξ|^{−t}, then ∫|σ̂η̂|² ≤ 2 + C²∫_{|ξ|≥1}|ξ|^{−2t}|η̂(ξ)|²dξ ≤ 2 + C²c(1−2t)^{−1}I_{1−2t}(η) < ∞ by the energy formula I_s(η) = c(s)∫|ξ|^{s−1}|η̂(ξ)|²dξ, 0 < s < 1 [Mat95, Lemma 12.12]; then Plancherel.)
* Range of b: log 2/log θ* ≥ log 2/log(19/4) = 0.444854…; d_b > 1 − 0.444854… = 0.555146… holds for b > 2^{−1/0.555146…} = 0.286910…, so every b ∈ [0.2870, 1/2) with log b/log a* ∉ ℚ qualifies; for b = 1/3, d_{1/3} = 0.6309… > 0.5552 and log(1/3)/log a* ∉ ℚ by Theorem A(3). □

**Corollary B.** [Shm14, Theorem 1.3]: there is E ⊂ (0,1) of zero Hausdorff dimension (the set E of the Claims box, defined in the proof in [Shm14, §3.2]) such that if λ_1 ∉ E, log λ_2/log λ_1 ∉ ℚ, F_i ∈ HOM_{λ_i} satisfy the strong separation condition and s(F_1) + s(F_2) > 1, then μ_1 ∗ (S_rμ_2) is absolutely continuous with fractional derivatives in L² for every r ≠ 0, where μ_i is the uniform self-similar measure of F_i. Take λ_1 = a* (∉ E by Theorem A(1)), λ_2 = b, F_1 = {a*x, a*x + 1 − a*}, F_2 = {bx, bx + 1 − b}: the first-level images [0, a*] and [1 − a*, 1] are disjoint because a* < 1/2 (likewise for b), the similarity dimensions are d_{a*}, d_b, and the uniform measures are μ_{a*}, μ_b. Fractional derivatives in L² mean ∫|ξ|^{t}|ν̂(ξ)|²dξ < ∞ for some t > 0, which implies ν̂ ∈ L². The support of an absolutely continuous measure has positive Lebesgue measure, and supp(μ_{a*} ∗ (μ_b∘S_r^{−1})) = C_{a*} + rC_b.
Range of M: d_{a*} ≥ 2log 2/log(19/4) = 0.889708…, so d_{a*} + d_{1/M} > 1 if log 2/log M > 0.110292…, i.e. M < 2^{1/0.110292…} = 536.29…; this holds for all 3 ≤ M ≤ 536 (values checked with 30-digit arithmetic). log(1/M)/log a* ∉ ℚ by Theorem A(3). □

## 7. Why not an explicit algebraic a? (remarks; R in the ledger)

1. *Pisot and Salem.* If 1/a is a Pisot number, μ̂_a(ξ) ↛ 0; reciprocals of Salem numbers are in E as well ([Kah71], see [Shm14, after Prop. 2.3]).
2. *Explicit power decay known so far is for absolutely continuous measures.* The explicit examples of power decay for homogeneous self-similar measures (Dai–Feng–Wang [DFW07]; Streck [Str26]) have maximal Garsia entropy h_λ(ν) = log M_λ, which forces absolute continuity [Str26, Cor. 1.8]. For μ_a with a < 1/2 and two digits, h ≤ log 2 < log(1/a) ≤ log M_a, so these criteria never apply.
3. *An obstruction for algebraic a.* Let 1/a = θ > 2 be algebraic and suppose μ_a ∈ 𝒟. Evaluating at ξ_n = θ^n/(1−a) gives Π_{j=0}^{n}|cos(πθ^j)| ≤ C'θ^{−σn}, i.e. the sequence θ^j mod 1 stays away from ℤ at a positive rate. For θ = √6 (all conjugates outside the unit disk, θ² ∈ ℤ) this says that Π_{m≤n}|cos(π√6·6^m)| decays exponentially, a statement about the base-6 digits of √6: up to a sparse set of very long runs, a positive proportion of the windows of digits of √6 must differ from 00…0 and 55…5. The best known results on digits of algebraic irrationals give only ≫ n^{1/d} nonzero digits among the first n (Bailey–Borwein–Crandall–Pomerance and successors), so this is out of reach. For general algebraic θ the analogous statement about ‖θ^j‖ is a form of Mahler's problem. Only logarithmic decay is known for algebraic non-Pisot, non-Salem parameters (Varjú–Yu [VY22]; Bufetov–Solomyak). This is why the explicit pair is replaced by a computable one.
4. *Rational a.* For a = p/q with gcd(p,q) = 1 and p ≥ 2 (so 1/a = q/p), a run of good indices of length L starting at index s in the Erdős–Kahane recursion forces p^L | m_s (when ε_0(p+q) < 1 the relation p·m_{n+1} − q·m_n = qε_n − pε_{n+1} becomes p·m_{n+1} = q·m_n exactly), which gives at least logarithmic decay; power decay would again need control of the multiplicative behaviour of p^j modulo q^n (Mahler's 3/2 problem area). Not pursued.

## 8. Bearing on the sheet

The sheet (N189, "What remains open") lists "every explicitly given pair, since no explicit point of (0,1)∖E is known". Theorem A gives a **computable** point a* ∉ E, and Corollaries A–B give concrete pairs (a*, 1/3), (a*, 1/4), …, (a*, 1/536) for which the answer to the question of the sheet is **yes** (absolute continuity for λ = 1 and indeed for every λ ≠ 0), with log b/log a* irrational and d_{a*} + d_b > 1. This removes "no explicit point outside E is known" in the computable sense; it does not touch pairs in E×E (pairs of Pisot reciprocals such as (1/4, 1/3)), which remain open. For N190(a) it gives Leb(C_{a*} + C_{1/M}) > 0 for 3 ≤ M ≤ 536; this was already covered (non-constructively) by Shmerkin's theorem, so for N190 the only new aspect is computability of a*.

## 9. Literature

*Read:* [NPS] (Thm 1.1, Thm 4.1, §5); [Shm14] in full (arXiv v2): Lemma 2.1, Prop. 2.2–2.3, Thm 1.3 and its proof; abstracts and relevant statements of [DFW07], [Str26] (Theorem 1.2, Theorem 1.7, Corollary 1.8 in arXiv:2303.07785), [Sol21] (Fourier decay for self-similar measures, arXiv:1906.12164), Mosquera–Shmerkin (Ann. Acad. Sci. Fenn. 43 (2018)), Baker–Banaji (arXiv:2602.05593), the Math. Ann. 2025 paper on van der Corput for self-similar measures (it states: "the only concrete examples of polynomial Fourier decay in the fully self-similar setting were given by Dai–Feng–Wang and Streck"); Peres–Schlag–Solomyak, "Sixty years of Bernoulli convolutions", §6.
*Searched:* web search for computable/explicit parameters with power Fourier decay and effective Erdős–Kahane arguments (3 phrasings), explicit polynomial decay for homogeneous self-similar measures (2 phrasings); the citing works listed in the project sweeps (catalog/recheck/sweep2_G.md).
*Verdict:* Theorem A and the corollaries: **NEW AS FAR AS WE CAN TELL**. Shmerkin [Shm14, after Prop. 2.3] states that no explicit element of (0,1)∖E appears to be known; later papers repeat that the only concrete polynomial-decay examples are those of Dai–Feng–Wang and Streck (absolutely continuous cases). We found no computable or effective version of the Erdős–Kahane argument producing a specific parameter.
*Credit:* the counting argument is Erdős' and Kahane's, in the form of Peres–Schlag–Solomyak [PSS00, Prop. 6.1] and Shmerkin [Shm14, Prop. 2.2]; the deduction of absolute continuity is Shmerkin's [Shm14] (and uses the source paper's Theorem 1.1). What is new is making the covering explicit for all the families θ^{k/2} at once and choosing a point outside all coverings by a convergent bisection procedure.

## 10. What an auditor should attack

1. Lemma 1(a): the identity for Δ_n, the ratio bound A (cases X < 3/2 and X ≥ 3/2), and the claim |Δ_n| < 1/2 off T (strictness, ties in the nearest integer).
2. Corollary 1: the binomial estimate for N ≥ 1000 (J ≤ 0.003003N, monotonicity of (en/J)^J), and the trivial case N ≤ 999.
3. Lemma 3: the certified constants (run `check_constants.py`), the Jacobian bound, the tail τ̄(L) (which pairs (k,N) are missing from U_L).
4. Proposition 4: the induction v_{i+1} ≤ v_i + 2^{−i−4} and the use of openness of U (doubled intervals).
5. Theorem A(1): the exact definition of E in [Shm14] (k ranges over ℕ = {1,2,…}); A(3): from θ*^t ∈ ℤ to a contradiction.
6. Corollary A: that [NPS, Thm 1.1] is stated for all 0 < a, b < 1 and all λ ≠ 0 with the lower correlation dimension; the splitting identity; scaling invariance.
7. Corollary B: hypotheses of [Shm14, Thm 1.3] (HOM, SSC, uniform measures); the range of M.

## 11. Proposed sheet text (LaTeX)

```latex
\paragraph{A computable pair (Constructor A, December 2026; pending audit).}
Let $G_\ell$, $\widetilde E$ and $E$ be the sets of \cite[Prop.~2.2--2.3, \S3.2]{Shm14}, so that
Shmerkin's theorem applies whenever one contraction ratio lies outside $E$.
\begin{quote}\textbf{Theorem.} There is an explicit bisection algorithm computing
$\theta^*\in[17/4,19/4]$ such that $\theta^{*k/2}\in\bigcup_\ell G_\ell$ for every $k\ge1$.
Hence $a^*=\theta^{*-1/2}\in(0.458,0.486)$ is a computable point of $(0,1)\setminus E$, every
$\mu_{a^{*k}}$ has power Fourier decay, and $\theta^{*k/2}\notin\mathbb Z$ for all $k$. Consequently
$\mu_{a^*}*(\mu_b\circ S_r^{-1})$ is absolutely continuous (with $L^2$ density) for every $r\neq0$
whenever $\log b/\log a^*\notin\mathbb Q$ and $d_{a^*}+d_b>1$; for instance for $b=1/M$,
$3\le M\le536$.\end{quote}
\emph{Proof in brief.} For each $k$ an explicit Erd\H{o}s--Kahane count covers the set of
$\varphi\in[(17/4)^{k/2},(19/4)^{k/2}]$ for which some $t\in[1,\varphi]$ has fewer than
$(N+1)/1000$ indices $n\le N$ with $\|t\varphi^n\|\ge\varepsilon_0$ by finitely many intervals
of total length $\le 4e^{3.84k-0.69kN}$. The pull-backs to $\theta$ have total measure
$<3\cdot10^{-9}$, and a bisection that keeps the half with the smaller computed bad measure
converges to a point outside all of them. For $b=1/3$ the conclusion follows from
\cite[Thm.~1.1]{NPS} and \cite[Lemma~2.1]{Shm14} by splitting $\mu_{a^*}$ into its even and
odd digits; in general from \cite[Thm.~1.3]{Shm14}.
\emph{Novelty and credit.} The counting is Erd\H{o}s--Kahane's \cite{PSS00}; absolute continuity
is Shmerkin's argument. Shmerkin noted that no explicit point of $(0,1)\setminus E$ seemed to be
known; the theorem gives a computable one. No closed formula for $a^*$ is claimed.
\emph{What remains.} Pairs in $E\times E$, in particular all pairs of reciprocals of Pisot
numbers such as $(1/4,1/3)$; an explicit (closed-form) point of $(0,1)\setminus E$.
```
Bibliography entries (checked): [NPS] Israel J. Math. 187 (2012) 93–116, arXiv:0905.3850. [Shm14] P. Shmerkin, On the exceptional set for absolute continuity of Bernoulli convolutions, Geom. Funct. Anal. 24 (2014) 946–958, arXiv:1303.3992. [PSS00] Y. Peres, W. Schlag, B. Solomyak, Sixty years of Bernoulli convolutions, Progr. Probab. 46 (2000) 39–65. [Mat95] P. Mattila, Geometry of Sets and Measures in Euclidean Spaces, Cambridge Univ. Press 1995. [DFW07] X.-R. Dai, D.-J. Feng, Y. Wang, J. Funct. Anal. 250 (2007) 1–20, DOI 10.1016/j.jfa.2007.02.005. [Str26] L. Streck, Math. Proc. Cambridge Philos. Soc. 180 (2026) 145–190, DOI 10.1017/S0305004125000350, arXiv:2303.07785. [VY22] P. Varjú, H. Yu, Fourier decay of self-similar measures and self-similar sets of uniqueness, Anal. PDE 15 (2022). [Kah71] J.-P. Kahane, Mém. Soc. Math. France 25 (1971) 119–122. [Sol21] B. Solomyak, Fourier decay for self-similar measures, Proc. Amer. Math. Soc. 149 (2021), arXiv:1906.12164.

The proofs in this section were generated using Grok Bot using Grok Build.

## Errata after the audit

Appended by the recorder, 2026-12-22 00:09 PT. The text above is unchanged (md5 before this section: a270417ff278b80ad96c238ccfaad805). No erratum touches the proof of Theorem A or of the corollaries. Sources: `audit_hostile_A.md` (H), `blind_reconstruction_A.md` (B).

1. **§9, §11, credit (H).** The bisection is not new. Read instead: "New, as far as we can tell, is only the statement: the Erdős–Kahane coverings for all families θ^{k/2} together have computable measure, so a general principle applies to the exceptional set E." The principle is a theorem of Schnorr (Z. Wahrscheinlichkeitstheorie verw. Geb. 14 (1969) 27–35; Rute, arXiv:1812.03375, Proposition 4). The same bisection was used by Lerma (1996) for powers of a real number modulo 1, and by Turing and Becher–Figueira (2002) for normal numbers.
2. **§4.4, second paragraph (H).** Delete "we do not expect this" and the sentence on witnesses t with only O(log N) bad indices for φ = 17/4. The evidence points in the other direction: an exact search gives at least N/3 bad indices for all t and 2 ≤ N ≤ 31, and a probabilistic model suggests θ* = 17/4. Read instead: "We do not know whether θ* = 17/4. A probabilistic model suggests that it is; this would mean power Fourier decay of μ_{4/17}, which we cannot prove."
3. **Wording (H).** "Explicit" (algorithm, pair, point) means "computable" throughout. The 150 computed steps only reproduce the left end point 17/4 of the starting interval.
4. **§8, N190(a) (H).** For 3 ≤ M ≤ 7 the statement Leb(C_{a*}+rC_{1/M}) > 0 follows already from the thickness criterion. Only 19 ≤ M ≤ 536 lie outside the thickness range for every θ* ∈ [17/4, 19/4].
5. **Theorem A (2) (H, B).** The self-similar measure must come from at least two maps.
6. **Bounds for a* (B).** "0.4588 < a*" alone gives only 3 ≤ M ≤ 533 in Corollary B. Write 0.45883 < a*. The proof in §6 uses θ* ≤ 19/4, that is a* ≥ 0.458831…, so the range 3 ≤ M ≤ 536 is right.
7. **Rational end points (H).** §1: "whenever φ_0 is rational" → "whenever φ_0 and φ_1 are rational". §4.1: "for k = 1, 2" → "for k = 2".
8. **§4.4, examples of limits (H).** Replace "2+√6 = 4.449…, (5+√17)/2 = 4.561…, 2+√7 = 4.645…" by "(5+√13)/2 = 4.302…, 2+√7 = 4.645…".
