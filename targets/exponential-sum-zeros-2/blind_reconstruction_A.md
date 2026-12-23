Curated by Paata Ivanisvili

# Blind reconstruction A: zeros of sums of n exponentials in discs (N125)

## 0. Status, what was read, times

All times are Pacific time, 22 December 2026.

- Start 04:56 with `blind_statements_A.md` only (level 1).
- Level 1 version saved 06:01. It had complete reductions of Corollaries 2, 3, 4 to Theorem 1, but NOT a proof of Theorem 1. What was proved of Theorem 1 at that moment is kept in Section 6.
- `blind_hints_A.md` (level 2) opened at 06:11, 75 minutes after the start; the last 7 of these 75 minutes were a pause, not work. The proof of Theorem 1 in Section 3 was found after that (06:11–06:20), written out at 06:36, and follows the hints. So Theorem 1 is a LEVEL 2 reconstruction. The hints give the plan (divided differences with the Hermite–Genocchi formula, Cauchy estimates on two circles, centring, Mρ a small multiple of n) and pose the choice of M and ρ as a question; the formulas, the estimates, the choice of M and ρ and the case N > 2n were worked out here.
- Not opened: every other file of the folder (in particular `blind_reconstruction_B.md`), the other folders on the subject, the sheet, papers of this project, git history.
- Literature: see Section 8.
- Version with the proof of Theorem 1 saved 06:36; FINAL version 06:45.

## 1. Verdict table

| Claim | Verdict | Remarks |
|---|---|---|
| Theorem 1 | VALID (level 2) | Complete proof in Section 3, self-contained, with C = 12800. The quoted results of Tijdeman, Hayman, Khovanskii and Yakovenko are not used. |
| Corollary 2 | VALID | Any δ < 1/C. ℕ has to mean {1, 2, …}: for l = 0 the statement is false (Section 4). |
| Corollary 3 | VALID | γ = 1/C. |
| Corollary 4(a) | VALID | Same C as in Theorem 1. |
| Corollary 4(b) | VALID | Same C as in Theorem 1. |

The corollaries were reduced to Theorem 1 at level 1; with Theorem 1 proved they hold without condition. Correction to the statements: only ℕ = {1, 2, …} in Corollary 2.

## 2. Conventions and reductions

p ∈ V_Q, p ≢ 0, deg Q = n; μ_1, …, μ_n are the roots of Q with multiplicity. Zeros are counted with multiplicity.

(R1) A zero of p has multiplicity at most n−1: p solves the linear equation Q(D)p = 0 of order n, so p(z₀) = … = p^{(n−1)}(z₀) = 0 would give p ≡ 0.

(R2) Shift of the roots: e^{−az}p ∈ V_{Q(·+a)}, with the same zeros; the roots become μ_j − a.

(R3) Translation: p(· + b) ∈ V_Q.

(R4) Scaling: for Δ > 0 the function p(z/Δ) lies in the space of the polynomial with the roots μ_j/Δ, and a disc of radius r becomes a disc of radius Δr. If Δ = 0, then p = e^{μz}P with deg P ≤ n−1, and p has at most n−1 zeros in ℂ.

So for Theorem 1 we may assume Δ = 1.

## 3. Proof of Theorem 1

### 3.0 What has to be shown

Let Δ = 1. It suffices to prove:

(3.1) If N ≥ n is an integer and p has at least N zeros in a closed disc of radius r > 0, then N ≤ (n−1) + 12800 r.

Fix p, the disc and N, and choose N of the zeros in the disc, z_1, …, z_N, so that B(z) = Π_{i=1}^N (z − z_i) divides p: p = Bh with h entire, h ≢ 0. Use (R2) with a = the mean of the μ_j and (R3) with b = the mean of the chosen z_i. The means lie in the same closed discs as the points, hence we may assume

(3.2) Σ_j μ_j = 0, |μ_j| ≤ 2;  Σ_i z_i = 0, |z_i| ≤ 2r.

### 3.1 Three elementary estimates

(E1) For |u| ≤ 1/2: |log(1−u) + u| ≤ Σ_{j≥2} |u|^j/j ≤ |u|²/(2(1−|u|)) ≤ |u|². Consequence: if v_1, …, v_m ∈ ℂ, Σ v_i = 0, |v_i| ≤ a and |z| = R ≥ 2a, then

(3.3) e^{−ma²/R²} ≤ Π_i |1 − v_i/z| ≤ e^{ma²/R²},

because Σ_i log(1 − v_i/z) = Σ_i (log(1 − v_i/z) + v_i/z).

(E2) Let m ≥ 1, let t = (t_1, …, t_m) be uniformly distributed on the simplex {t_i ≥ 0, Σ t_i = 1}, and let s_1, …, s_m be real, |s_i| ≤ m/2. Then

(3.4) E exp(Σ t_i s_i) ≤ exp( (1/m) Σ s_i + (1/m²) Σ s_i² ).

Proof. Let G have the Gamma distribution with parameter m, independent of t. Then G t_1, …, G t_m are independent with density e^{−x}, and E G = m. By Jensen's inequality for the expectation in G, E exp((G/m) Σ t_i s_i) ≥ E exp(Σ t_i s_i). The left side is Π_i (1 − s_i/m)^{−1}, and −log(1−u) ≤ u + u² for |u| ≤ 1/2 by (E1). ∎

(E3) For integers 0 ≤ i ≤ m, m ≥ 1: m!/(m−i)! ≥ (m/e)^i.

Proof. φ(i) = log(m!/(m−i)!) − i log(m/e) has the increments φ(i+1) − φ(i) = log((m−i)/m) + 1, which decrease in i. So φ is concave; φ(0) = 0, and φ(m) ≥ 0 because m! ≥ (m/e)^m. ∎

### 3.2 A formula for h

Let Q(ζ) = Σ_{j=0}^n q_j ζ^j, q_n = 1; a_k = p^{(k)}(0); and for 0 ≤ k ≤ n−1 let T_k(ζ) = Σ_{j=0}^k q_j ζ^{j−k−1} (the negative powers in Q(ζ)ζ^{−k−1}).

For w ∈ ℂ and f entire let L_w f = (1/2πi) ∮_{|u|=R} f(u) du / (B(u)(u−w)), R > max(|w|, 2r). This is the divided difference f[z_1, …, z_N, w]. Put Λ_w(ζ) = L_w(e^{ζ·}). Then:

(a) L_w p = h(w), by Cauchy's formula for h.

(b) L_w(u^m) = 0 for 0 ≤ m ≤ N−1 (the integrand is O(R^{−2}); let R → ∞). Hence Λ_w is entire in ζ with a zero of order at least N at ζ = 0.

(c) Hermite–Genocchi formula (valid also for coinciding nodes, by continuity): Λ_w(ζ) = (ζ^N/N!) E exp(ζ(t_0 w + Σ_{i=1}^N t_i z_i)), with (t_0, …, t_N) uniform on the simplex.

Lemma 3.2. If N ≥ n and M > 2, then for every w ∈ ℂ

(3.5) h(w) = − Σ_{k=0}^{n−1} a_k (1/2πi) ∮_{|ζ|=M} Λ_w(ζ) T_k(ζ)/Q(ζ) dζ.

Proof. p is a combination of functions z^i e^{μz}, i < n, |μ| ≤ 2, so |a_m| ≤ C_p (1+m)^n 2^m and g(ζ) = Σ_{m≥0} a_m ζ^{−m−1} converges for |ζ| > 2, uniformly on |ζ| = M. Integrating term by term, p(z) = (1/2πi) ∮_{|ζ|=M} e^{ζz} g(ζ) dζ, and applying L_w,
h(w) = (1/2πi) ∮_{|ζ|=M} Λ_w(ζ) g(ζ) dζ.
For i ≥ 0 the coefficient of ζ^{−i−1} in Qg is Σ_j q_j a_{i+j} = (Q(D)p)^{(i)}(0) = 0. So Qg equals the sum of its nonnegative powers, Qg = Σ_{k≥0} a_k [Q ζ^{−k−1}]_+. Here [Qζ^{−k−1}]_+ = 0 for k ≥ n and = Qζ^{−k−1} − T_k for k ≤ n−1. As Q ≠ 0 on |ζ| = M,
g = Σ_{k=0}^{n−1} a_k (ζ^{−k−1} − T_k/Q) on |ζ| = M.
By (b) and k ≤ n−1 ≤ N−1 the function Λ_w(ζ) ζ^{−k−1} is entire, and its integral vanishes. ∎

### 3.3 The main inequality

Lemma 3.3. Let N ≥ n, M ≥ 8, ρ ≥ 4r, x := Mρ ≤ (N+1)/2 and 4Mr ≤ N+1. Then

(3.6) 1 ≤ (x^N/N!) e^E Σ_{k=0}^{n−1} k! x^{−k} 2^{k+1−n},
E = 4Nr²/ρ² + 20n/M² + x/(N+1) + (4NM²r² + x²)/(N+1)².

Proof. Let H = max_{|z|=ρ} |h|; H > 0 since h ≢ 0.

(i) Derivatives at 0. By (3.3) with v_i = z_i, a = 2r, R = ρ ≥ 4r: |B| ≤ ρ^N e^{4Nr²/ρ²} on |z| = ρ. By Cauchy's estimate for p = Bh, |a_k| ≤ k! ρ^{N−k} e^{4Nr²/ρ²} H.

(ii) T_k/Q. By (3.3) with v_j = μ_j, a = 2, m = n: |Q| ≥ M^n e^{−4n/M²} on |ζ| = M, and |Q| ≤ (M/2)^n e^{16n/M²} on |ζ| = M/2 (allowed since M/2 ≥ 4). By Cauchy's estimate on |ζ| = M/2, |q_j| ≤ (M/2)^{n−j} e^{16n/M²}. Hence for |ζ| = M
|T_k(ζ)/Q(ζ)| ≤ M^{−n} e^{20n/M²} Σ_{j=0}^k (M/2)^{n−j} M^{j−k−1} = e^{20n/M²} M^{−k−1} Σ_{j=0}^k 2^{j−n} ≤ e^{20n/M²} M^{−k−1} 2^{k+1−n}.

(iii) Λ_w. Let |ζ| = M, |w| = ρ, s_0 = Re(ζw), s_i = Re(ζz_i). Then |s_0| ≤ x ≤ (N+1)/2, |s_i| ≤ 2Mr ≤ (N+1)/2, Σ_{i=0}^N s_i = Re(ζw) ≤ x because Σ z_i = 0, and Σ_{i=0}^N s_i² ≤ x² + 4NM²r². By (c) and (3.4) with m = N+1,
|Λ_w(ζ)| ≤ (M^N/N!) exp( x/(N+1) + (x² + 4NM²r²)/(N+1)² ).

(iv) Take w with |w| = ρ and |h(w)| = H in (3.5). Since |(1/2πi)∮_{|ζ|=M} F dζ| ≤ M max|F|,
H ≤ Σ_{k<n} k! ρ^{N−k} H · M · (M^N/N!) · M^{−k−1} 2^{k+1−n} · e^E = H (x^N/N!) e^E Σ_{k<n} k! x^{−k} 2^{k+1−n}.
Divide by H. ∎

### 3.4 End of the proof of (3.1)

Put c = 1/20. Then log(1/c) = 2.9957…, and ec = 0.1359… < 1/7.

**Case 1: n ≤ N ≤ 2n.**

If r > n/6400, then N − (n−1) ≤ n+1 ≤ 2n < 12800 r, as claimed.

Let r ≤ n/6400. Choose M = √(n/r) and ρ = cn/M = c√(nr), so x = cn. The hypotheses of Lemma 3.3 hold: M ≥ 80; ρ ≥ 4r means c²n ≥ 16r, that is r ≤ n/6400; x = n/20 ≤ (N+1)/2; 4Mr = 4√(nr) ≤ n/20 ≤ N+1. Moreover
4Nr²/ρ² = 4Nr/(c²n) ≤ 3200 r,  20n/M² = 20r,  x/(N+1) ≤ c,  x²/(N+1)² ≤ c²,  4NM²r²/(N+1)² ≤ 4nr/N ≤ 4r,
so E ≤ 3224 r + 0.0525.

The sum in (3.6) is at most 2 (n−1)! x^{1−n}. For n = 1 it equals 1. For n ≥ 2 the ratio of the term k = n−1−i to the last term is (x/2)^i (n−1−i)!/(n−1)!, which by (E3) with m = n−1 is at most (e x/(2(n−1)))^i = (ec n/(2(n−1)))^i ≤ (ec)^i ≤ 7^{−i}, and Σ 7^{−i} = 7/6.

As N!/(n−1)! = n(n+1)⋯N ≥ n^{N−n+1}, (3.6) gives
1 ≤ 2 x^{N−n+1} ((n−1)!/N!) e^E ≤ 2 c^{N−n+1} e^{3224 r + 0.0525}.
Taking logarithms, N−n+1 ≤ (log 2 + 0.0525 + 3224 r)/2.9957 ≤ 1/4 + 1077 r. Since N−n+1 ≥ 1, this forces 1077 r ≥ 3/4, so 1/4 ≤ 359 r and N−n+1 ≤ 1436 r. This is (3.1).

**Case 2: N > 2n.** We show N ≤ 1000 r, which is stronger than (3.1). Suppose N > 1000 r. Choose M = 8, x = cN, ρ = cN/8. The hypotheses of Lemma 3.3 hold: ρ ≥ 4r means N ≥ 640 r; x = N/20 ≤ (N+1)/2; 4Mr = 32r ≤ N+1. With r ≤ N/1000 and n ≤ N/2,
4Nr²/ρ² = 102400 r²/N ≤ 0.1024 N,  20n/M² ≤ 0.15625 N,  x/(N+1) + x²/(N+1)² ≤ 0.0525,  4NM²r²/(N+1)² ≤ 256 r²/N ≤ 0.0003 N,
so E ≤ 0.26 N + 0.0525.
For k ≤ n−1: k! x^{−k} ≤ (k/x)^k ≤ (n/(cN))^k ≤ (1/(2c))^k = 10^k (with 0⁰ = 1), so the sum in (3.6) is at most 2^{1−n} Σ_{k<n} 20^k ≤ 2^{1−n} 20^n/19 ≤ 10^n ≤ 10^{N/2}.
Finally x^N/N! ≤ (ecN/N)^N = (ec)^N. So the right side of (3.6) is at most
(ec · √10 · e^{0.26})^N e^{0.0525} ≤ (0.56)^N · 1.06 < 1,
because 0.13592 · 3.16228 · 1.29694 = 0.5574…. This contradicts (3.6). ∎

This proves (3.1), and with it Theorem 1 with C = 12800.

### 3.5 Remarks on the proof

1. Role of the centring. Without Σ μ_j = 0 and Σ z_i = 0 the first-order terms would remain in (3.3) and (3.4), and the exponent E would contain n/M + Nr/ρ + Mr. Under Mρ = cn this sum is at least of order √(nr), not r. With the centring only the second-order terms n/M², Nr²/ρ², M²r²/N remain, and the choice M² = n/r, ρ² = c²nr makes all three O(r) when N ≤ 2n.
2. The coefficient 1 in front of n−1 comes from x^{N−n+1}(n−1)!/N! ≤ c^{N−n+1}: every zero beyond the (n−1)-st costs a factor c.
3. Case 1 with N = n contains the small-disc statement: for r ≤ 1/6400 (and Δ = 1) there are at most n−1 zeros. So no additive constant is left in (3.1).
4. The proof does not use that the roots are simple.

## 4. The corollaries

C is the constant of Theorem 1.

**Corollary 2.** Put μ_k = iλ_k, |μ_k| ≤ 1, and Q = Π(ζ − μ_k); p ∈ V_Q also when some λ_k coincide. Theorem 1 with Δ = 1, r = δl, δ < 1/C, l ≥ 1 gives at most (n−1) + Cδl < (n−1) + l zeros. ∎
Remark (l = 0). A disc of radius 0 is a point, and p = (e^{iz/(n−1)} − 1)^{n−1}, n ≥ 2, is a sum of n exponentials with 0 ≤ λ ≤ 1 and has a zero of multiplicity n−1 = l+n−1 at 0. So l ≥ 1 is needed.

**Corollary 3.** For j ≤ n−1 the right side is ≤ 0. Let j ≥ n and R = |z − z_j|. By the ordering, the closed disc with centre z and radius R contains z_1, …, z_j. If R = 0, then z is a zero of multiplicity ≥ j ≥ n, against (R1). If R > 0, Theorem 1 with Δ = n−1 gives j ≤ (n−1) + C(n−1)R, that is R ≥ (j−(n−1))/(C(n−1)). So γ = 1/C. ∎ (If p̃ has only finitely many zeros, the statement concerns the existing z_j.)

**Corollary 4(a).** If d = 0, U has at most one point and (R1) applies. If d′ = 0, then p = e^{μz}P, deg P ≤ n−1, and p has at most n−1 zeros in ℂ (this also covers d = ∞ with 0·∞ = 0). If d = ∞ and d′ > 0, nothing is to be shown. If d, d′ > 0 and d < ∞, take u ∈ U and a root μ of Q: U lies in the closed disc of radius d about u, and all roots lie in the closed disc of radius d′ about μ. Theorem 1 gives (n−1) + Cdd′. ∎

**Corollary 4(b).** Let N(s) be the number of zeros in |z − z_0| ≤ s. Jensen's formula gives m(t_2) − m(t_1) = ∫_{t_1}^{t_2} N(s) ds/s; this also holds when p(z_0) = 0 (divide by (z−z_0)^k) and when there are zeros on the two circles. By Theorem 1, N(s) ≤ (n−1) + CΔs, and integration gives the claim. ∎
Conversely, 4(b) gives N(t) ≤ ∫_t^{et} N(s) ds/s ≤ (n−1) + (e−1)CΔt, so 4(b) is equivalent to Theorem 1 up to the constant.

## 5. Special and degenerate cases checked

- n = 1: p = ce^{μz} has no zeros; the bound is CΔr ≥ 0.
- n = 2: p = e^z − e^{−z}, Δ = 1, has 1 + 2⌊r/π⌋ zeros in |z| ≤ r. So C ≥ 2/π.
- Δ = 0, d = 0, d′ = 0: see (R4) and Section 4.
- Multiple roots of Q and multiple zeros of p: covered, because (3.5) uses only Q(D)p = 0 and divided differences at a multiset.
- r → 0: M = √(n/r) → ∞ is allowed.

## 6. State at the end of level 1 (before the hints)

Proved without the hints: the reductions of Section 2, the corollaries given Theorem 1, and the following partial results on Theorem 1. They are only summarized here, because nothing in Sections 3 and 4 uses them.

(i) Collinear roots: C = 2/π. After rotation and shift the roots are real in an interval of length ≤ 2Δ. On a horizontal line every function Im(e^{iα}p(x+ib)) is a real exponential polynomial of order n in x and has at most n−1 zeros or vanishes identically; so the variation of arg p along a horizontal segment without zeros of p is at most (n−1)π (integrate the number of zeros over α). The argument principle for a long rectangle around the strip |Im z| ≤ r′, r′ ↓ r, gives at most (n−1) + 2Δr/π zeros in the strip.

(ii) (3/2)(n−1) + CΔr, by Rolle's theorem for the variation of the argument on the three sides of a triangle around the disc.

(iii) (n−1) + (2/π)Lr, L = the length of a polygonal path through all roots, by the same Rolle argument on a circle; L ≤ C√n Δ for the best path. This has the form of the quoted bound of Khovanskii and Yakovenko.

(iv) At most n−1 zeros in every disc of radius ρ₀/Δ, ρ₀ > 0 absolute. The determinant that decides whether n zeros are possible is, up to a nonzero factor, ∫_{U(n)} exp(tr(ZUMU*)) dU with Z = diag(z_i), M = diag(μ_j) (Harish-Chandra–Itzykson–Zuber formula), and concentration of measure on U(n) shows that this integral is not 0 when |z_i| ≤ ρ₀, |μ_j| ≤ 1.

What was missing at level 1: a bound (n−1) + O(1 + Δr) for roots that are spread in two dimensions. Rolle-type arguments on a closed curve need one order of the roots, and its path length is of order √n Δ. The idea that closes the gap is the averaging over the simplex in (E2), which sees the N zeros and the point w only through their mean and their quadratic mean.

## 7. Numerical checks (evidence only, no part of a proof)

`code_blind_A/check_main_estimate.py`, output `check_main_estimate.txt` (written after the proof, same numbering as Section 3):
- formula (3.5) for random p, simple and double roots, N = n and N > n: relative error below 2·10^{−26};
- the bound for T_k/Q in Lemma 3.3 (ii): largest quotient 0.008 (≤ 1 expected);
- (3.4), left side computed exactly from complete homogeneous symmetric polynomials, |s_i| up to m/2: holds in all cases, largest log-difference −0.0005;
- the bound for Λ_w in Lemma 3.3 (iii): holds, largest log-difference −1.16;
- the sum in (3.6) divided by its last term, Case 1, n ≤ 4000: at most 1.05 (≤ 2 used);
- the right side of (3.6) with the parameters of Section 3.4 (Case 1: n ≤ 20000; Case 2: n ≤ 1000, N ≤ 1000n; r up to 0.9999 times the bound that the case excludes): always < 1, and the hypotheses of Lemma 3.3 hold each time;
- the numerical constants of Section 3.4, recomputed (exact fractions where possible): all confirmed.

`code_blind_A/explore_excess.py`, output `explore_excess.txt` (from level 1): n ∈ {6, 10, 16, 24}, four root configurations, n−1 prescribed zeros in four patterns in |z| ≤ r, r ∈ {1, 3, 6}; all zeros in |z| ≤ r counted by the argument principle with 120 digits. The excess over n−1 is 0 except for n = 6, r = 6 (at most 2) and n = 10, r = 6 (at most 1). This is consistent with Theorem 1 and says nothing about the size of the best C.

## 8. Literature (searched 06:40–06:42, after the proofs of Sections 3 and 4 had been saved)

Ten web searches and the texts they returned. No text from a copy of this repository appeared in the results.

Verdict: I did not find Theorem 1, that is (n−1) + CΔr with an absolute constant C, in the literature. This is a short search, not a proof of novelty. The closest results, with n the number of exponentials counted with multiplicity:

- R. Tijdeman, On the number of zeros of general exponential polynomials, Indag. Math. 33 (1971): 3(n−1) + 4Δr (corollary (2.3)); at most n−1 zeros if Δr ≤ min(n^{−2}, 24^{−2}) (Theorem 2); at most (1+ε)n zeros if Δr/n is small in terms of ε (Theorem 3).
- M. Waldschmidt (1974): 2(n−1) + 5Δr, and M. Voorhoeve, On the oscillation of exponential polynomials, Math. Z. 151 (1976), 277–294: 2(n−1) + (4/π)Δr. Both as quoted in A. J. van der Poorten, On the number of zeros of functions, Enseign. Math. 23 (1977); I did not see the originals.
- W. K. Hayman, Differential inequalities and local valency, Pacific J. Math. 44 (1973), Theorem 7: at most n−1 zeros in a disc of radius Δ^{−1} max(0.025, 0.15 n^{−1/2}). This confirms the quotation in the statements file.
- A. Khovanskii, S. Yakovenko, Generalized Rolle theorem in ℝⁿ and ℂ, J. Dynam. Control Systems 2 (1996), 103–123, Theorem 2: for a bounded convex domain U and a spectrum Λ, at most (n−1) + s zeros in U with the "Chebyshev excess" s ≤ (1/π) L(Λ) diam U ≤ (2/π)(√#Λ + 1) diam Λ diam U. This also confirms the quotation.
- Later papers with a constant larger than 1 in front of n: A. Brudnyi, Bernstein type inequalities for quasipolynomials, J. Approx. Theory 112 (2001), quotes 4(n−1) + 3Δr; arXiv:2606.24823 (June 2026), Lemma B.1, has C(n + Δr).

Two remarks for the record.

1. Section 3.4 of the paper of Khovanskii and Yakovenko says: "It is not clear for the moment whether the Chebyshev excess indeed increases to infinity as #Λ → ∞." Corollary 4(a) answers this: the excess is at most C diam Λ diam U for every n. It does not increase to infinity when diam Λ and diam U stay bounded.
2. A possible misreading. Formula (3.4) of the same paper quotes from Voorhoeve the bound (n−1) + (1/π) diam U diam Λ. This is a bound for the excess s, not for the number of zeros; for the number of zeros it means 2(n−1) + O(diam U diam Λ). So it is weaker than Theorem 1.
