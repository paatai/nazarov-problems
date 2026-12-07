# Paper audit 2 — `paper/exp-sum-zeros/`

Auditor 2 (independent; `AUDIT_paper_1.md` not read). Audited version: `main.tex` md5 b6dc0a4bf599e4f1ad8bcb1e5e4db289
(776 lines), `main.pdf` md5 f1149ceaa6b569151be3a6b123802421 (15 pp.), `STATUS.md`, `code/`.

*(Work in progress — saved early. Derivations for task 2(a)–(c) below were written before reading the paper's proofs of
Theorem 7.1(b), Remark 6.2(1) and §8; only the statements had been read.)*

## Derivations written before reading the paper's arguments

### 2(a) Theorem 7.1(b): cluster constant 0.0904

Setting: n ≥ 2, p ∈ 𝓔_n vanishes on a = (a_1,…,a_{n−1}), s_a ≤ 0.1. By Lemma 2.1(b), p = p_c = Σ c_k e^{iλ_k z}, c ≠ 0,
with distinct λ_k in the closed unit disc. Put g(w) = Φ_Λ(a_1,…,a_{n−1},w).

Centring at ā: Σ_{j<n} a_j d_j + w d_n = ā·tr Λ + Σ_{j<n}(a_j−ā)d_j + (w−ā)d_n, so with ζ = w − ā,

  g(ā+ζ) = e^{inā λ̄} · E exp(i Y_a + i ζ d_n),  Y_a = Σ_j w_j d_j,  w = (a_1−ā,…,a_{n−1}−ā, 0).

Here Σ_j w_j = 0 and ‖w‖² = (n−1)s_a² ≤ n s_a², so Lemma 4.6 / Proposition 5.7 apply with s = s_a.

* Lower bound at the centre: Prop. 5.7(c) gives |E e^{iY_a}| ≥ 1 − B(s_a), B(s) = (10/3)s²(1+e^{16s²})^{1/2}, so
  |g(ā)| ≥ |e^{inā λ̄}|(1 − B(0.1)) > 0 (B is increasing in s). In particular g ≢ 0, and Lemma 4.5 gives
  p(w) = C ∏_{j<n}(w−a_j) g(w), C ≠ 0. Hence N_p(D(ā,R)) ≤ (n−1) + N_g(D(ā,R)).
* Upper bound on |ζ| = eR: d_n is a convex combination of the λ_k, so |d_n| ≤ 1 and
  |exp(iY_a + iζd_n)| = exp(−Im Y_a − Im(ζ d_n)) ≤ e^{|ζ|} e^{−Im Y_a}. By Prop. 5.7(a) (ω = i, θ = 1),
  E e^{−Im Y_a} ≤ e^{4s_a²}. So max_{|ζ|=eR}|g(ā+ζ)| ≤ |e^{inā λ̄}| e^{eR+4s_a²}.
* Jensen's formula for g on the circle |w−ā| = eR (g(ā) ≠ 0): each zero in D(ā,R) contributes log(eR/|z−ā|) > 1, zeros
  in the annulus contribute ≥ 0, so

  N_g(D(ā,R)) ≤ log( max_{|w−ā|=eR}|g| / |g(ā)| ) ≤ eR + 4s_a² − log(1 − B(s_a)) ≤ eR + 0.04 − log(1 − B(0.1)).

Interval arithmetic (mpmath.iv, 40 digits; `/tmp/aud2/my_constants.py`): B(0.1) = 0.04914277…, and
0.04 − log(1 − B(0.1)) = 0.09039136 < 0.0904. Hence N_p(D(ā,R)) ≤ (n−1) + eR + 0.0904 for every R > 0. **Theorem 7.1(b) is
correct** (it rests on Prop. 5.7, which I check separately below). Margin: 8.6·10⁻⁶ — tight but rigorous.
For comparison, the same Jensen argument with Lemma 5.2 instead of Prop. 5.7 gives log(B_2(0.1)/β(0.1)) <
log(1.2856/0.9755) = 0.27605 < 0.28 (Theorem 7.1(a)), and log(1.1247/0.9965) = 0.12103 < 0.13 for s_a ≤ 0.05.

### 2(b) Remark 6.2(1): no other zero in D(a, 0.29√n) for every n ≥ 2

* n = 2: p ∈ 𝓔_2 with a zero; after merging, p has two frequencies (one frequency gives no zeros), and its zeros form an
  arithmetic progression of simple zeros with step 2π/|λ_1−λ_2| ≥ π (proof of Prop. 2.3). So the nearest other zero is at
  distance ≥ π > 0.29√2 ≈ 0.410. (The contour bound itself fails for n = 2: F(2) ≈ 2.64 > 1.)
* n ≥ 3: Theorem 6.1(i) gives p(a+u) = C u^{n−1} φ(u); the other zeros are the zeros of φ_0(u) = e^{−iuλ̄}φ(u). The proof of
  6.1(iii) uses only n ≥ 3 at one place: ρ = (n−1)/r > 2, which holds since 2c√n < n−1 for n ≥ 3 (c = 0.29: 1.0046 < 2
  at n = 3, and (n−1)/√n increases). Every other step (|μ_k| ≤ 2 < ρ, Σμ_k = 0, Σ|μ_k|² ≤ n, the series for h,
  |e^h−1| ≤ e^{|h|}−1, the Bessel average I_0(rρ), Robbins' bound and I_0(x) ≤ e^x√(π/(8x))) is valid for every n ≥ 2.
  I re-derived: (n−1)!(n−1)^{1−n}I_0(n−1) ≤ √(2πm)e^{−m}e^{1/(12m)}·e^m√(π/(8m)) = (π/2)e^{1/(12m)}, m = n−1; and
  1−cos θ = 2sin²(θ/2) ≥ 2θ²/π² on [0,π] (Jordan). So |φ_0(u)−1| < F(n) for 0 < |u| < 0.29√n, n ≥ 3.
* Monotonicity: for n ≥ 3, n/(n−1) and √n/(n−1) decrease (d/dn[√n/(n−1)] = −(n+1)/(2√n(n−1)²) < 0) and
  1 − 2c√n/(n−1) > 0, so H̄_n and F(n) decrease. Interval arithmetic: F(3) = 0.342866… < 0.343 < 1 (also F(4) = 0.2093,
  F(63) = 0.07553 > 0.0755 > F(64) = 0.07544, consistent with the threshold n ≥ 64 in 6.1(iii)).
* Hence φ_0(u) ≠ 0 for 0 < |u| < 0.29√n (and φ_0(0) = 1). **Remark 6.2(1) is correct for every n ≥ 2** (the
  quantitative bound |φ_0 − 1| < 0.0755 of 6.1(iii) of course still needs n ≥ 64; for 3 ≤ n ≤ 63 one gets < F(n) ≤ 0.343).

### 2(c) §8: Proposition 8.1, (8.2), Question 8.2 (statements read; arguments not yet read)

**Proposition 8.1** (fixed ε > 0; (P′) for some δ ⟺ ∃K: N_p(D(z_0,r)) ≤ (n−1)+Kr for all n, p, z_0 and 1 ≤ r ≤ εn).
"⟹": K = 1/δ. "⟸": split r > 0 into four cases.
1. r < 0.26: N_p ≤ n−1 by Corollary 5.4 (Hayman's 0.025 would also do, with 0.025 in place of 0.26 below).
2. r > εn: then n−1 < r/ε, and Voorhoeve's bound (or Corollary 3.4(a) with ε′ = 1, or Nazarov's 4(n−1)+7r) gives
   N_p ≤ 2(n−1) + C_1 r < (n−1) + (1/ε + C_1) r.
3. 1 ≤ r ≤ εn: the hypothesis.
4. 0.26 ≤ r < 1 and r ≤ εn: if εn ≥ 1, monotonicity in the radius and the hypothesis at radius 1 give
   N_p ≤ (n−1) + K ≤ (n−1) + (K/0.26) r. **If εn < 1 the hypothesis says nothing at radius 1** (the range [1, εn] is
   empty); then n < 1/ε and N_p ≤ 2(n−1) + C_1 r < (n−1) + 1/ε + C_1 r ≤ (n−1) + (1/(0.26ε) + C_1) r.
So δ^{-1} = max{K/0.26, 1/(0.26ε) + C_1} works; **Proposition 8.1 is true**. A proof must treat n < 1/ε (equivalently
handle 0.26 ≤ r < 1 without using the hypothesis at r = 1 when εn < 1) — to be compared with the paper.

**(8.2) is necessary for (P)**: (P′) at r = 1 gives excess ≤ 1/δ. Also (8.1) ⟹ (8.2): r = 1 for n ≥ 1/ε, and excess
≤ (n−1) + 4/π < 1/ε + 2 for n < 1/ε (Voorhoeve). Correct ("weakest case" is informal but fine).

**Question 8.2 ⟹ (8.2)**: let N_p(D(z_0,1)) ≥ n (n ≥ 2; for n = 1 there are no zeros). Take n−1 of these zeros (with
multiplicity) as a. Then s_a² ≤ (1/(n−1))Σ|a_j − z_0|² < 1 and |ā − z_0| < 1, so D(z_0,1) ⊂ D(ā,2) and
N_p(D(z_0,1)) ≤ N_p(D(ā,2)) ≤ (n−1) + 3K. So the supremum in (8.2) is ≤ 3K. **Correct.**

**Question 8.2 ⟹ (P)?** I do not see such an implication: for r ≫ 1 a disc with (n−1)+m zeros, m ≤ n−1, need not
contain n−1 zeros of RMS spread ≤ 1 (zeros spread with uniform density in D(z_0,r) give spread ≍ r for any n−1 of them),
and covering D(z_0,r) by unit discs multiplies n−1 by the number of discs. Question 8.2 gives (P′) only for r ≤ 1
(with Theorem A for r < 0.26: N_p ≤ (n−1)+3K ≤ (n−1)+(3K/0.26)r for 0.26 ≤ r ≤ 1). Whether the paper claims more is
checked below.

**Jensen-type remark (expected form)**: for s_a ≤ 1, Prop. 5.7(a) gives the *uniform upper* bound
max_{|w−ā|=ρ}|g(w)| ≤ |e^{inā λ̄}| e^{ρ+4} (no use of the cluster being small beyond s_a ≤ 1). So by Lemma 4.5 and Jensen
centred at a point w_0 ∈ D̄(ā,1), a lower bound |g(w_0)| ≥ e^{−K′}|e^{inā λ̄}| would give
N_p(D(ā,R)) ≤ (n−1) + e(R+1) + 4 + K′, i.e. Question 8.2, whenever g ≢ 0 (Lemma 4.5 needs g ≢ 0). As an implication this
is correct. Caveat to compare with the paper: such an absolute lower bound cannot hold near configurations a with
g ≡ 0 (if any exist with s_a < 1), since g depends continuously on a; so the remark can only be a sufficient condition.
