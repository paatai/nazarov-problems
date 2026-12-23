Curated by Paata Ivanisvili

# Blind reconstruction A — target `quasiperiodic-halos` (problem N223)

Level 1: written from `blind_statements_A.md` alone; no other file of the folder and no problem sheet was opened. Started 22:56 PT, complete proof written down 23:03 PT, finished 23:19 PT, 21 December 2026.

## Verdict table

| Claim | Verdict | Remark |
|---|---|---|
| Theorem: ‖R_N‖ ≥ c (log N)² for all N ≥ N_0(F,c_0,s) | **VALID**, complete proof in §§1–5 | No correction needed. The proof gives slightly more: c depends only on s; F and c_0 enter only N_0. |

Black box used: [JKS, Theorem 1.1 (iii)], only for integer frequencies, where the classical theorem of McGehee, Pigno and Smith is enough. Standard: Erdős–Turán inequality.

## 0. Idea

Sum over R_N along the lattice lines parallel to a primitive vector w ∈ Z² with |w| ≈ N^{1−κ} and w·θ within N^{−2κ} of an integer (κ > 0 small). Along such a line k·θ mod 1 is nearly constant, = u say, so the line meets R_N
essentially where F > u: this is either empty or, unless u is within N^{−κ/2} of the maximum of F on the line, a set with at least N^{κ/2} lattice points (F is Lipschitz). Since k·θ is equidistributed, all but a proportion N^{−κ/2} of the
lines are of the good kind. The Littlewood-type inequality with weights 1/(j+1), applied across the lines and then on each line, gives log(N^{κ/2})·log(N^{κ/2}), no matter in which order good and bad lines occur.

## 1. Conventions

‖t‖ is the distance from t ∈ ℝ to ℤ (no confusion with ‖R‖). If θ is Diophantine with (c_0,s), then also with (c_0,s') for every s' ≥ s; so we assume **s ≥ 1**. Also c_0 ≤ dist(θ,Z²) < 1.
F has Lipschitz constant ≤ L, supp F ⊂ {|x| ≤ A}, F = 1 on {|x−x_0| ≤ r}; we may assume L ≥ 1, A ≥ 1, 0 < r ≤ 1. Put

κ := 1/(10 s(s+1)) ∈ (0,1/20],  Q := N^{1−κ},  η := N^{−2κ},  P := N^{κ/2},  K := ⌊N^{1/2}⌋.

"N large" means N ≥ N_0(A,L,r,c_0,s). C, C_1, … are absolute constants.

**(1.1)** Let n_1 < … < n_J be integers and a_1,…,a_J ∈ ℂ. Then ∫_0^1 |Σ_j a_j e(n_j t)| dt ≥ (1/122) Σ_{j=1}^J |a_j|/(j+1).
(This is [JKS, Theorem 1.1 (iii)] with l_j = n_j and T = 72: |n_j−n_k| ≥ |j−k|, and the integrand has period 1.) In particular, for a set S of m ≥ 1 integers

**(1.2)** ∫_0^1 |Σ_{n∈S} e(nt)| dt ≥ (1/122) Σ_{i=1}^m 1/(i+1) ≥ (1/122) log((m+2)/2).

## 2. Lower bound through a lattice direction

For w ∈ Z² and n ∈ ℤ let det(w,k) := w_1k_2−w_2k_1 and ℓ_n := {k ∈ Z² : det(w,k) = n}.

**Lemma 1.** Let R ⊂ Z² be finite, w ∈ Z² primitive, P ≥ 1. Let J be the number of n with ℓ_n∩R ≠ ∅ and J_b the number of n with 1 ≤ #(ℓ_n∩R) < P. Then

‖R‖ ≥ 122^{−2} · log((P+2)/2) · log((J+2)/(J_b+2)).

*Proof.* Choose w' ∈ Z² with det(w,w') = 1. Then (w,w') is a basis of Z², every k is k = lw+nw' with n = det(w,k), and ξ ↦ (α,β) = (w·ξ, w'·ξ) is a measure preserving automorphism of ℝ²/Z². With A_n(α) := Σ_{l : lw+nw' ∈ R} e(lα),
‖R‖ = ∫_0^1∫_0^1 |Σ_n A_n(α) e(nβ)| dβ dα. Let n_1 < … < n_J be the integers n with ℓ_n∩R ≠ ∅. By (1.1) for each α, and then (1.2),

‖R‖ ≥ (1/122) Σ_{j=1}^J (1/(j+1)) ∫_0^1 |A_{n_j}(α)| dα ≥ 122^{−2} Σ_{j : #(ℓ_{n_j}∩R) ≥ P} (1/(j+1)) log((P+2)/2).

The last sum runs over J−J_b of the indices 1,…,J, so it is at least Σ_{j=J_b+1}^J 1/(j+1) ≥ log((J+2)/(J_b+2)). ∎

## 3. Equidistribution and the choice of w

**Lemma 2.** There is an absolute C_1 with the following property. Let d ≥ 1 be an integer, K' ≥ 1 real, B = I_1×I_2 where I_i is a block of K_i ≥ K' consecutive integers, and let Γ ⊂ ℝ/ℤ be an arc. Then

| #{k ∈ B : d k·θ mod 1 ∈ Γ} − |Γ| K_1K_2 | ≤ D(K',d) K_1K_2,  D(K',d) := C_1 c_0^{−1} d^s K'^{−1/(2s)}.

*Proof.* For an integer m ≥ 1 one of the coordinates satisfies ‖mdθ_i‖ ≥ dist(mdθ,Z²)/√2 ≥ c_0(md)^{−s}/√2. Since |Σ_{k∈I_i} e(kφ)| ≤ min(K_i, 1/(2‖φ‖)), we get |Σ_{k∈B} e(m d k·θ)| ≤ K_1K_2 (md)^s/(c_0K').
By the Erdős–Turán inequality the left side divided by K_1K_2 is ≤ C(1/H + Σ_{m=1}^H (1/m)(md)^s/(c_0K')) ≤ C(1/H + (dH)^s/(c_0K')) for every integer H ≥ 1 (s ≥ 1 was used in Σ_{m≤H} m^{s−1} ≤ H^s). Take H = ⌊K'^{1/(2s)}⌋. ∎

**Lemma 3.** For N ≥ N_0(c_0,s) there is a primitive w ∈ Z² with Q/2 ≤ |w| ≤ Q and ‖w·θ‖ ≤ η.

*Proof.* Let B_0 := {w ∈ Z² : Q/2 < w_1, w_2 ≤ 7Q/10}; for w ∈ B_0 we have Q/2 ≤ |w| ≤ Q. Let S_d be the number of w ∈ B_0 with ‖w·θ‖ ≤ η whose two coordinates are divisible by d, and Y := N^{3κ}.

*Case d ≤ Y.* The vectors w/d run through a product of two blocks of K_1, K_2 consecutive integers, Q/(6d) ≤ Q/(5d)−1 ≤ K_i ≤ Q/(5d)+1 (N large). By Lemma 2, |S_d − 2ηK_1K_2| ≤ D_dK_1K_2 with
D_d = D(Q/(6d),d) ≤ 6C_1c_0^{−1}Y^{s+1}Q^{−1/(2s)} = 6C_1c_0^{−1}N^{3κ(s+1)−(1−κ)/(2s)}. Here 3κ(s+1) = 12/(40s), (1−κ)/(2s) ≥ 19/(40s) and 2κ ≤ 4/(40s), so D_d ≤ 6C_1c_0^{−1}N^{−3/(40s)} η ≤ η/100 for N large. Hence

S_1 ≥ 1.99η(Q/5−1)²,  Σ_{2≤d≤Y} S_d ≤ 2.01η Σ_{2≤d≤Y}(Q/(5d)+1)² ≤ 2.01η[(π²/6−1)Q²/25 + Q(1+log Y) + Y].

*Case d > Y.* S_d = 0 if d > 7Q/10, and otherwise S_d ≤ (Q/(5d)+1)² ≤ Q²/d². So Σ_{d>Y} S_d ≤ 2Q²/Y = 2N^{−κ}ηQ².

The number of primitive w ∈ B_0 with ‖w·θ‖ ≤ η is at least S_1 − Σ_{d≥2} S_d ≥ (ηQ²/25)(1.99 − 2.01·0.645 − o(1)) > 0. ∎

## 4. Few lines carry few points of R_N

Fix N large, w from Lemma 3, R := R_N, and define ℓ_n, J, J_b as in Lemma 1 with P = N^{κ/2}. Call ℓ_n *bad* if 1 ≤ #(ℓ_n∩R) < P.

**Lemma 4.** J ≥ rN|w|/2, and J_b ≤ C(F,c_0,s) N^{−κ/2} · N|w|.

*Proof of the bound for J.* Let n be an integer with |n − det(w,Nx_0)| ≤ rN|w|/2; there are at least rN|w|−1 such n. The real line {x : det(w,x) = n} has distance ≤ rN/2 from Nx_0, so it meets the disc {|x−Nx_0| ≤ rN} in a segment of length ≥ √3 rN ≥ |w| (N large).
The points of ℓ_n are spaced by |w| on this line, so some k ∈ ℓ_n lies in the disc. Then F(k/N) = 1 > {k·θ}, so k ∈ R.

*Proof of the bound for J_b.* Let δ ∈ [−1/2,1/2) with δ ≡ w·θ (mod 1); |δ| ≤ η. Put

ρ := P(|δ| + L|w|/N) ≤ 2L N^{−κ/2},  τ := 3AN|δ|/|w| ≤ 6A N^{−κ},  λ := 2τ+ρ+L|w|/N ≤ (12A+3L) N^{−κ/2}.

Let ℓ_n be a bad line.

(a) *For every k ∈ ℓ_n: F(k/N) ≤ {k·θ} + ρ.* If k ∉ R, this holds without ρ by the definition of R. Let k ∈ R, u := {k·θ}, and σ ∈ {1,−1} with σδ = |δ|. Let j ≥ 1 be the least integer with k+jσw ∉ R. The j points k, k+σw, …, k+(j−1)σw belong to ℓ_n∩R, so j < P. We have
(k+jσw)·θ ≡ u+j|δ|. If u+j|δ| ≥ 1, then F(k/N) ≤ 1 ≤ u+j|δ| ≤ u+ρ. If u+j|δ| < 1, then {(k+jσw)·θ} = u+j|δ|, and k+jσw ∉ R means F((k+jσw)/N) ≤ u+j|δ|; hence F(k/N) ≤ u+j|δ|+jL|w|/N ≤ u+ρ.

(b) For y ∈ ℝ² let f(y) := max_{v∈ℝ} F(y+vw). As a maximum of L-Lipschitz functions, f is L-Lipschitz; it is constant on lines parallel to w. *For every k ∈ ℓ_n with |k| ≤ 2AN, the number k·θ mod 1 lies in [f(k/N)−λ, f(k/N)+λ] ∪ [−λ, λ] (mod 1).*

Choose k_1 ∈ ℓ_n∩R, u := {k_1·θ}, and let f_n be the common value of f(k/N), k ∈ ℓ_n. Then u < F(k_1/N) ≤ f_n and |k_1| ≤ AN. Let f_n be attained at the point (k_1+vw)/N, v ∈ ℝ. This point is in supp F, so |v||w| ≤ 2AN. Let j be an integer with |j−v| ≤ 1/2 and k_2 := k_1+jw. Then
|j||w| ≤ 2AN+|w|/2 ≤ 3AN, so |jδ| ≤ τ, and F(k_2/N) ≥ f_n − L|w|/N. By (a), f_n ≤ {k_2·θ}+ρ+L|w|/N, where k_2·θ ≡ u+jδ.
If 0 ≤ u+jδ < 1, then {k_2·θ} = u+jδ ≤ u+τ, so f_n−τ−ρ−L|w|/N ≤ u < f_n. If not, then u < τ or u ≥ 1−τ.
Now let k ∈ ℓ_n, |k| ≤ 2AN. Then k = k_1+iw with |i||w| ≤ 3AN, so k·θ ≡ u+iδ with |iδ| ≤ τ. In the first case k·θ mod 1 lies in [f_n−2τ−ρ−L|w|/N, f_n+τ], in the second case in [−2τ,2τ]. This proves (b).

(c) *Counting.* A bad line contains some k_1 ∈ R, |k_1| ≤ AN, and then all points k_1+iw with |i| ≤ AN/|w|. These are at least AN/|w| points of ℓ_n in {|k| ≤ 2AN}. Different lines are disjoint, so by (b) J_b·AN/|w| ≤ #E, where E is the set of k ∈ Z², |k| ≤ 2AN, with k·θ mod 1 ∈ [f(k/N)−λ, f(k/N)+λ] ∪ [−λ,λ].
Cover {|k| ≤ 2AN} by at most (5AN/K)² squares B of K×K consecutive integer points. On B the function f(k/N) varies by at most √2LK/N ≤ 2LN^{−1/2}. So for k ∈ E∩B the number k·θ mod 1 lies in a union of two arcs, depending only on B, of total length ≤ 4λ+4LN^{−1/2}. By Lemma 2 with d = 1

#(E∩B) ≤ K²(4λ + 4LN^{−1/2} + 2D(K,1)),  D(K,1) ≤ 2C_1c_0^{−1}N^{−1/(4s)}.

Therefore J_b ≤ (|w|/(AN))·25A²N²·(4λ+4LN^{−1/2}+2D(K,1)) = 25A·N|w|·(4λ+4LN^{−1/2}+2D(K,1)). Since κ/2 ≤ 1/(40s), all three terms in the last bracket are ≤ C(F,c_0,s)N^{−κ/2}. ∎

## 5. Conclusion

By Lemma 4, (J+2)/(J_b+2) ≥ c(F,c_0,s)N^{κ/2} for N large. Lemma 1 with P = N^{κ/2} gives

‖R_N‖ ≥ 122^{−2}·((κ/2)log N − log 2)·((κ/2)log N − C(F,c_0,s)) ≥ (κ/488)² (log N)² for all N ≥ N_0(F,c_0,s).

This is the Theorem, with c = (κ/488)², κ = 1/(10 s(s+1)), s ≥ 1. ∎

## 6. Remarks and special cases

1. **Where the hypotheses enter.** *Diophantine:* only through Lemma 2 (equidistribution of k·θ mod 1 with a power saving, for all k in squares of side N^{1/2}, and for multiples of d ≤ N^{3κ} in the choice of w). *Lipschitz:* in (a), (b) and in the variation of f on the squares.
 *Plateau F = 1:* only in the bound J ≥ rN|w|/2.
2. **Degenerate θ.** Vectors such as (√2,0), (√2,√2), (√2,1/2) satisfy the hypothesis with s = 1 although 1, θ_1, θ_2 are linearly dependent over ℚ; the proof covers them without change, since Lemma 2 needs only one coordinate of mdθ to be far from ℤ for each m. Vectors θ ∈ ℚ² are excluded by the hypothesis.
3. **Role of the Diophantine condition.** For θ = 0 one has R_N = Z² ∩ N·{F > 0}, and {F > 0} can be any bounded open set (with a plateau inside it). Then the share of bad lines tends to 0 as N → ∞, but possibly slower than any power of N, and then Lemma 1 does not give (log N)². So the condition is not decorative for this method.
4. **The edge of the halo.** F may vanish to any order at the edge of its support, and the first lines met by R_N may contain single points. This does not matter: Lemma 1 uses only the numbers J and J_b, not the order of the lines.
5. **Hölder functions.** If |F(x)−F(y)| ≤ L|x−y|^a with 0 < a ≤ 1, replace L|w|P/N by L(|w|P/N)^a, L|w|/N by L(|w|/N)^a and LK/N by L(2K/N)^a in Lemma 4. This gives J_b ≤ C N^{−aκ/2}·N|w| and the Theorem with c = c(s,a).
6. **Plateau not needed.** If only F ≥ h > 0 on {|x−x_0| ≤ r}, then by Lemma 2 at least a share h/2 of the lattice points of {|x−Nx_0| ≤ rN} lies in R_N (N large), and a line contains at most 3rN/|w| of them; so J ≥ (πh/6)·rN|w|(1−o(1)), and the rest is unchanged. So F ≢ 0 suffices.
7. Nothing is proved for general sets between two discs; the choice of w uses the quasi-periodic structure.

## 7. Numerical checks (evidence only; the proof does not use them)

* ‖R_N‖/(log N)² by a two-dimensional FFT (grid with at least 4 times as many points per direction as the side of the square containing R_N), θ = (√2,√3), N = 8, 16, 32, 64, 128, 256: square pyramid F: 2.20, 1.81, 1.66, 1.57, 1.58, 1.59; radial trapezoid: 2.09, 1.81, 1.77, 1.83, 1.98, 2.21; radial C^∞ bump, exponentially flat at the edge: 1.97, 1.75, 1.74, 1.84, 2.08, 2.45.
* Lemma 4 on complete sets: N = 1600, w = (172,139), θ = (√2,√3): about 1.06·10⁶ non-empty lines, 1.4 % of them with fewer than 4 points; at N = 50 the share was 10 %.
* Lemma 4 at large scale, exact integer arithmetic for k·θ, N = 10⁸ and N = 10¹², |w| ≈ N^{0.7}, N^{0.75}, P = 12, 30; θ = (√2,√3), (√2,0), (√2,1/2); three functions F (radial trapezoid, exponentially flat bump, maximum of 25 random cones and a plateau): 18 runs with 6000 random lines each. The share of bad lines among the
 non-empty ones was ≤ 0.012 and always below P|w|/N; no violation of (a) or (b).

## 8. Sources

* Ph. Jaming, K. Kellay, C. Saba, arXiv:2303.10919v2, checked at 23:08 PT, after the proof was written down. Theorem 1.1 (iii) reads as in the statements file: real λ_1 < … < λ_N with |λ_k−λ_ℓ| ≥ |k−ℓ|, complex a_k, T ≥ 72 ⇒ (1/T)∫_{−T/2}^{T/2}|Σa_ke^{2iπλ_kt}|dt ≥ (1/122)Σ|a_k|/(k+1).
 Their Theorem B (McGehee, Pigno, Smith, Ann. of Math. 113 (1981), 613–618): for integers n_1 < … < n_N, ∫_{−1/2}^{1/2}|Σa_ke^{2iπn_kt}|dt ≥ (1/30)Σ|a_k|/k. This is all that is used here.
* Erdős–Turán inequality, in the form: for x_1,…,x_M ∈ ℝ/ℤ, an arc Γ and an integer H ≥ 1, |#{i : x_i ∈ Γ} − M|Γ|| ≤ C(M/H + Σ_{m=1}^H (1/m)|Σ_i e(mx_i)|).
* Literature: no web search engine was used. Listing queries on arXiv for the key terms (23:16 PT) showed no paper on Lebesgue constants of quasi-periodic sets. No text of an older copy of the repository was seen.
