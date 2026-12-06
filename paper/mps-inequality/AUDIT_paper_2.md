# Audit of `paper/mps-inequality/main.tex` — Paper Auditor 2 (independent referee)

## Verdict: PASS WITH MINOR REVISIONS

Every theorem, lemma and proposition is correct, and I checked every proof line by line. The numerics I recomputed with high precision agree with the stated bounds, asymptotics and tables. The quotation, the credits and all 11 bibliography entries are accurate, and the writing rules are met. Required revisions:

* **One false statement.** Remark 2.1 suggests that C_32 jumps at Δ = 2 and Δ = 4. In fact every C_N is Lipschitz in Δ.
* **One dependent sentence.** A sentence in §6.3 repeats that claim.
* **§6.5 numerics.** One exact identity is reported as a three-decimal coincidence. Reported local optima are not the smallest values attainable.
* **Drafting switch.** The switch is still in the source.

None of these affects a theorem, the abstract or the conclusions.

Material audited: `main.tex` (461 lines), `main.pdf` (9 pages), `code/configs/*.txt`, `STATUS.md`, and `data/pdf/arch_smith.tex` for comparison. I did not read `AUDIT_paper_1.md`. All scratch work was done in `/tmp/audit2` using at most 2 cores. I ran no git write command.

---

## 1. Required revisions

### R1 — Remark 2.1, lines 159–161: false statement

Line 160 reads: "Left-continuity may fail; the computations of Section 6.3 suggest that C_32 jumps at Δ=2 and Δ=4."

This is false for every C_N, because each C_N is Lipschitz on [1, ∞). The proof follows.

Let 1 ≤ Δ < Δ′, let Λ be Δ-separated and let a ≠ 0. Put λ′_1 = λ_1 and λ′_{j+1} = λ′_j + max{λ_{j+1} − λ_j, Δ′}.

* Λ′ is Δ′-separated and has the same order as Λ, hence the same ranks.
* Since each gap is at least Δ, we have 0 ≤ λ′_j − λ_j ≤ (j−1)(Δ′−Δ).
* For |t| ≤ ½, |e(λ′_j t) − e(λ_j t)| ≤ π|λ′_j − λ_j|.
* Σ_j (j−1)|a_j| ≤ N(N−1)W(a).

Hence ρ(Λ′, a) ≤ ρ(Λ, a) + πN(N−1)(Δ′−Δ). Together with Proposition 1.1(b) this gives

  C_N(Δ) ≤ C_N(Δ′) ≤ C_N(Δ) + πN(N−1)(Δ′−Δ).

The argument does not decide left-continuity of C = inf_N C_N.

Suggested replacement for lines 159–161:

```latex
\begin{remark}
Each $C_N$ is continuous. Let $1\le\Delta<\Delta'$, let $\Lambda$ be $\Delta$-separated and $a\ne0$. Lengthening every gap of $\Lambda$ that is shorter than $\Delta'$ to $\Delta'$, keeping $\lambda_1$, gives a $\Delta'$-separated set $\Lambda'$ with the same ranks and $0\le\lambda_j'-\lambda_j\le(j-1)(\Delta'-\Delta)$. Since $|e(\lambda t)-e(\lambda' t)|\le\pi|\lambda-\lambda'|$ for $|t|\le\frac12$ and $\sum_j(j-1)|a_j|\le N(N-1)W(a)$, we get $\rho(\Lambda',a)\le\rho(\Lambda,a)+\pi N(N-1)(\Delta'-\Delta)$. Hence $C_N(\Delta)\le C_N(\Delta')\le C_N(\Delta)+\pi N(N-1)(\Delta'-\Delta)$. We do not know whether $C$ is left-continuous.
\end{remark}
```

### R2 — §6.3, line 366, last sentence

Current text: "The apparent jumps near Δ=2 and Δ=4 match the mechanism of Lemma 3.1: steps slightly below 2m stop being admissible when Δ reaches 2m."

By R1, C_32 is continuous. Replace with:

```latex
The steep increases just below $\Delta=2$ and $\Delta=4$ ($C_{32}$ itself is continuous, Remark~2.1) match the mechanism of Lemma~\ref{lem:dilation}: steps slightly below $2m$ stop being admissible as $\Delta$ approaches $2m$.
```

The data in that paragraph are consistent with continuity. For example, the values go from 0.37895 at Δ = 1.95 to 0.43095 at Δ = 2.

### R3 — §6.5, line 390

**(a) The three-decimal coincidence is an exact identity.** The paper says "and the same values, to three decimals, for Ingham-type sets {±(n+3/4) : 0 ≤ n < N/2}".

In fact {±(n+¾) : 0 ≤ n < N/2} = Λ^{1/2}_{N/2} − (N/2 − ¼) exactly. Translating by N/2 − ¼ maps the negative half onto {0, …, N/2−1} and the positive half onto {N/2+½, …, N−½}. Translation changes neither |f_{Λ,a}| nor the ranks, so ρ is translation invariant and the values are equal for every coefficient vector.

Either delete the clause or replace it with: "(the Ingham-type sets {±(n+¾) : 0 ≤ n < N/2} are translates of Λ^{1/2}_{N/2} and give the same values)".

As the identity predicts, my coefficient-only optimization from a common phase gave identical values for the two families: 1.037 for N = 16 and 1.029 for N = 32.

**(b) The values r_N = 1.001, 1.009, 1.010, 1.011 are not the smallest values a coefficient optimization reaches.** I used the same kind of alternating convex scheme: fix the phases b = a/|a|, minimize the L¹ norm subject to Re⟨a, b/j⟩ = 1, and update. Started from random phases, it gave the following.

* **N = 16, Λ^{1/2}_8.** ρ = 0.536449327505, against 0.564356395029 for the Table 1 optimum on {0, …, 15}. So r_16 ≤ 0.9506.
* **N = 32, Λ^{1/2}_16.** ρ = 0.498550672857, against 0.520149. So r_32 ≤ 0.9585.

Both values were confirmed to 12 digits by 20-digit mpmath quadrature and by two Gauss–Legendre resolutions. The minimizing phases are not constant: they advance by about 0.89π per index.

Below is a certificate for N = 16, normalized to W(a) = 1. With the coefficients rounded to 6 decimals it still gives ρ = 0.5364493.

| λ | a | λ | a |
|---|---|---|---|
| 0 | 0.272596 | 8.5 | −0.186505 + 0.041938i |
| 1 | −0.323066 + 0.124747i | 9.5 | 0.219451 − 0.133870i |
| 2 | 0.278422 − 0.248555i | 10.5 | −0.182496 + 0.210234i |
| 3 | −0.177429 + 0.332703i | 11.5 | 0.109261 − 0.249651i |
| 4 | 0.052156 − 0.359156i | 12.5 | −0.027405 + 0.245911i |
| 5 | 0.065210 + 0.324014i | 13.5 | −0.039795 − 0.203917i |
| 6 | −0.143017 − 0.236121i | 14.5 | 0.074838 + 0.136739i |
| 7 | 0.148531 + 0.115969i | 15.5 | −0.066150 − 0.062370i |

Either rerun N = 16, 32, 64, 128 with phase-randomized starts and report the smallest values, or state the starting points used and add "other starts give r_16 ≤ 0.951 and r_32 ≤ 0.959".

The conclusion of the paragraph ("numerically harmless") still holds, as does the remark under Question 7.1. Values near 0.95 are far from small.

### R4 — Drafting switch: lines 8–17 and the markers on lines 50, 131, 133, 208, 285, 331, 341

Delete the comment block, `\newif\ifHardy` and `\Hardytrue` (lines 8–17). Delete the `\ifHardy` and `\fi` markers, keeping the text they enclose:

* inline markers on lines 50, 208 and 341;
* line pairs 131/133 and 285/331.

§5 is verified (§4.5 below), so the switch has no remaining purpose. The PDF does not change.

---

## 2. Optional suggestions (not required)

* **O1 — lines 122–125 and 192–199.** For the family of Theorem 1.2(b), the true coefficient of log log N is 2/π², not 1/π. The reason is that ∫_{ε≤|s|≤½}|D_N| = (4/π²)log(1/ε) + O(1) for 1/N ≤ ε ≤ ½, because |sin πNs| has mean 2/π. Numerically, this tail minus (4/π²)log log N converges to −0.184 (§5.1). The stated bound with (1/π)log log N is valid, and the abstract's O(log log N) covers both. A remark could record the sharp value.
* **O2 — line 97.** [JS, Theorem 4.2] is stated for 0 < δ < δ_*, with a strict inequality. The paper's "≤" is harmless.
* **O3 — line 110.** Proposition 1.1(c) could also state that each C_N is continuous, citing R1.
* **O4 — line 455.** [JKS], [JS] and [JKSW] all cite the translation of [Na] under the English title "On a proof of the Littlewood conjecture by McGehee, Pigno and Smith". The paper uses the zbMATH title. Giving both would help readers locate the translation.
* **O5 — line 208.** Zygmund's (12.1) concerns L_n = ‖D_{2n+1}‖_1. For even N, a half-sentence noting |‖D_{N+1}‖_1 − ‖D_N‖_1| ≤ 1 would complete the citation.

---

## 3. My own proof outline, written before reading the proofs

As instructed, I wrote this outline before reading §§2–5. It is lightly reformatted here.

**Dilation identity.** Let M ⊂ ℤ, P(s) = Σ a_j e(m_j s) and Λ = gM. Then ∫_I |P(gt)| dt = (1/g)∫_{−g/2}^{g/2}|P|.

Take g = 2m − ε with 0 < ε ≤ 1. Then [−g/2, g/2] consists of 2m−1 full periods plus a leftover of length 1−ε. Split the leftover symmetrically at both ends. Modulo 1 it becomes the arc 𝕋 ∖ [−ε/2, ε/2]. Hence

  ∫_I |P(gt)| dt = (1/g)(2m‖P‖_1 − ∫_{|s|≤ε/2}|P|).

Ranks are preserved because g > 0.

**Theorem 1.2-type bound.** Take P = D_N with ‖D_N‖_1 = (4/π²)log N + O(1). Bound the tail crudely by (2/π)log cot(πε/4), using |sin πNs| ≤ 1; its true size is (4/π²)log(1/ε). Choose ε ≈ 2/log N. This gives (2/π²)log N + c·log log N + O(1), with c = 1/π from the crude bound and c = 2/π² for the truth. For general m, letting ε → 0 with log(1/ε) = o(log N) gives ρ → (4/π²)(1 − 1/(2m)).

**The 1/(2π) bound.** In Hardy's inequality Σ|ĉ_n|/(n+1) ≤ π‖P‖_1 the constant π is sharp. Near-extremals are f_r = 1/(1 − r e(s)), with:

* ‖f_r‖_1 = (1/π)log(8/(1−r)) + o(1);
* Σ rⁿ/(n+1) = (1/r)log(1/(1−r)).

Truncate to P_{r,N} with N(1−r) → ∞. The mass of |f_r| near 0 is about (1/π)(L − log(1/ε)), where L = log(1/(1−r)). Then the dilation identity gives (2m−1)/(2mπ), which is 1/(2π) for m = 1. Hardy's sharpness directly gives C_ℤ ≤ 1/π, since the rank of n is at most n+1.

**Proposition 1.1.**

* (a) Follows from Ingham's bound ½ max|a_j| together with W(a) ≤ H_N max|a_j|.
* (b) Monotonicity follows from padding with zero coefficients and from the inclusion of the separated classes. C(Δ) ≤ C_ℤ follows from integer dilation.
* (c) Right-continuity follows from dilating by Δ′/Δ → 1.

**Comparison with the paper.**

* Lemma 3.1 is the same identity with ε replaced by 2ε, proved the same way.
* Theorem 1.2 uses the same choice ε = 1/log N and the crude tail bound. That is why the paper obtains (1/π)log log N (see O1).
* For the 1/(2π) bound, the paper uses P_N = G_N² with x_k = (k+1)^{−1/2} instead of my f_r. Its route is cleaner:
  * ∫|P_N| = H_N exactly;
  * all coefficients are positive, so the ranks are explicit;
  * S_N ≥ π log(N+1) − 8 is elementary;
  * the tail follows from |G_N(s)| ≤ 1/sin π|s|.
* My route also works. I checked it numerically (§5.4).
* Proposition 1.1 matches my outline.
* I did not anticipate the Lipschitz property of C_N. I found it while checking Remark 2.1.

---

## 4. Line-by-line verification

### 4.1 Abstract, notation, known results and statements (lines 50–145)

* **Scaling identity (1.1), lines 90–94.** Correct: substitute t = Δs. Λ ↦ ΔΛ preserves ranks, and c(Δ) = ΔC(Δ).
* **Proposition 1.1 (lines 106–112), Theorem 1.2 (lines 118–127), Remark 1.3 (lines 143–145).** All statements are correct. In Remark 1.3:
  * ⌊g⌋/g ≥ ½ for g ≥ 1;
  * for integers m_j, |∫|f_Λ| − ∫|f_M|| ≤ πε Σ|a_j|/j.
* **Abstract claims (line 50).** All are justified in the body:
  * monotone and right-continuous constant;
  * the 2/π² bound;
  * (2/π²)log N + O(log log N) for 1-separated sets, since g ≥ 1 for N ≥ 8;
  * 1/(2π);
  * failure of the diagonal-dominance step;
  * the numerical ranges 0.43 → 0.26 and gaps 1.58–1.98.
* **Scope.** The paper does not claim to answer Nazarov's question (lines 50, 73, 139).

### 4.2 Section 2, Proposition 1.1 (lines 147–161)

* **(a)** Correct.
* **(b)** Correct. Appending λ_{N+1} = λ_N + Δ with a zero coefficient keeps all ranks. For integer k ≥ Δ, kΛ has the same ranks, and periodicity gives equality of the integrals.
* **(c)** Correct. The proof is a limit of a jointly continuous integrand over the compact set I. "The same argument applies to C_N" is also correct.
* **Remark 2.1** is false (R1).

### 4.3 Section 3 (lines 163–209)

**Lemma 3.1.** Exact. The interval [−m+ε, m−ε] consists of 2m−1 periods plus two arcs that translate to {ε ≤ |s| ≤ ½}. Numerically, the two sides agree to all digits (§5.1).

**Lemma 3.2.** Checked term by term.

* [0, 1/N] contributes at most 2.
* r(s) = 1/sin πs − 1/(πs) is increasing. Indeed, (sin x/x)² ≥ cos x is equivalent to F(x) = sin x tan x − x² ≥ 0. Also F′ = sin x + sin x sec² x − 2x ≥ 2tan x − 2x ≥ 0 by the AM–GM inequality.
* Since 0 ≤ r ≤ 1 − 2/π on an interval of length ½, this part contributes at most 1 − 2/π.
* The main term is (2/π)∫_π^{πN/2}|sin u|/u du ≤ (2/π)Σ_{k=1}^{⌈N/2⌉−1} 2/(kπ) ≤ (4/π²)(1 + log(N/2)).
* The total is κ_0 = 3 − 2/π + (4/π²)(1 − log 2) = 2.4877429911.
* The tail is 2∫_ε^{½} ds/sin πs = (2/π)log cot(πε/2), and cot x ≤ 1/x.

**Theorem 1.2(b), lines 192–199.**

* ε = 1/log N ≤ ½ for N ≥ 8.
* The rank of jg is j.
* κ_0/2 + (1/π)log(2/π) = 1.1001282560 < 1.101.
* g ≥ Δ when N ≥ e^{2/(2−Δ)}.
* H_N ≥ log N.

All steps are correct.

**Theorem 1.2(a), lines 201–204.** Correct. Since log log N = o(log N), the limit is (2m−1)/(2m)·4/π².

**Remark 3.3.** Correct, and the `\ifHardy` clause is correct as well: C_ℤ ≤ 1/π < 4/π².

### 4.4 Section 4 (lines 211–283)

**Section 4.1 and Definition 4.1.** See §6 below. Also:

* ŵ(0) = 1 and |ŵ(k)| = 1/(4k²−1) for w = (π/2)cos(πt)·1_I;
* Σ_{k≠0} 1/(4k²−1) = 1.

**Lemma 4.2.** Correct.

* ν = g dx by uniqueness of Fourier–Stieltjes coefficients. So μ = g dt + β(δ_{1/2} − δ_{−1/2}), and the atom term is −2iβ sin πξ.
* ∫_I e(−(n+θ)t) dt = (−1)ⁿ sin πθ/(π(n+θ)), so (4.2) is correct.
* Letting n → +∞ forces β = 0.
* The alternating sum gives S_N v(½) − v̂(0). Here S_N v(½) = o(log N), by the O(log N) operator norm combined with density of trigonometric polynomials, for which S_N q stays bounded.
* Σ 1/(n+θ) = log N + O(1). Hence s = g(½) = 0 and μ̂(0) = −Σ_{k≠0}(−1)^k μ̂(k).

**Theorem 4.3.** Correct.

* Weak-* compactness: ‖μ‖ ≤ B, and μ̂_n(ξ) → μ̂(ξ) because e(−ξt) ∈ C(I).
* Middle rows:
  * i_0 = ⌈M_n/2⌉ with M_n ≥ 2K+2 gives 1 ≤ i_0 − K and i_0 + K ≤ M_n;
  * the weight is at least i_0/(i_0+K) for k > 0 and greater than 1 for k < 0.
* Last row: the weight is at least ½ for m ≤ M_n. Truncate at a fixed L, then let n → ∞ and L → ∞.
* (b) follows from (a) with B = ‖μ‖.
* (c): the exponentials with distinct frequencies are linearly independent on I, so the finite moment map is onto L^∞(I). Then use DD(·, 1) ⇒ DD(·, η).
* Λ_M^θ is 1-separated: the junction gap is 1+θ.

**Remarks 4.4 and 4.5.** Correct.

* For a fixed window the middle-row argument needs no limit measure.
* For a continuous φ vanishing at ±½ with Σ|φ̂(k)| < ∞, the periodization is continuous, so Σ(−1)^k φ̂(k) = φ(½) = 0.
* 1̂_I(n+θ) = (−1)ⁿ sin πθ/(π(n+θ)) is not summable.
* Schur's test gives ‖G − Id‖ ≤ 1 − η, hence η‖a‖² ≤ ⟨Ga, a⟩ ≤ ‖φ‖_∞ ∫_I|f|².
* The Ingham sets {±(n+(1+α)/2)} agree with [JS, §2.2].

### 4.5 Section 5 (lines 285–331), content verified

**Lemma 5.1.**

* (i) and (ii) are immediate.
* (iii): S_N = Σ_{p,q≤N} 1/(√(pq)(p+q−1)) ≥ Σ F(p,q) ≥ ∫∫_{[1,N+1]²} F, because F decreases in each variable. The inner integral is 2arctan√((N+1)/x) − 2arctan(1/√x), which equals the displayed expression. Integrating gives exactly π log(N+1) − 8(1 − (N+1)^{−1/2}).
* (iv): Abel summation produces nonnegative weights summing to x_0 = 1. With |E_m(s)| ≤ 1/sin π|s| this gives 2∫_ε^{½} sin^{−2}(πs) ds = (2/π)cot πε.

**Proposition 5.2.**

* (a): the ranks are n+1 because a_n > 0, so W(a) = S_N, and H_N ≤ 1 + log N. The condition N ≥ 13 makes the denominator positive.
* (b): ε ≤ min{½, m − Δ/2} gives g ≥ Δ. The limits are taken in the right order.

**Remark 5.3.** The identity (2m−1)/(2mπ) = (π/4)·(4/π²)(1 − 1/(2m)) holds. The numbers are reproduced in §5.3.

### 4.6 Sections 6–7 (lines 333–430)

The method statements are consistent with the scripts' outputs. Every value I recomputed matches (§5.5), apart from R2, R3 and the 1.8-dilation note in §5.5.

---

## 5. Numerical evidence (high precision)

These results are evidence only. The proofs above stand on their own.

### 5.1 Theorem 1.2(b): Λ_N = g{1, …, N}, g = 2 − 2/log N, a = (1, …, 1)

**Method.** I integrated |D_N(gt)| directly over t, one Gauss–Legendre rule of 24 nodes per lobe. Lemma 3.1 was not used. Results were cross-checked against 30-digit mpmath for N = 8, 13, 32, 100 (agreement to 10^{−15}), and against the right side of Lemma 3.1 (agreement to all printed digits).

| N | g | ∫_I\|D_N(gt)\|dt | RHS of (1.3) | ρ | bound on line 198 |
|---|---|---|---|---|---|
| 8 | 1.03820 | 1.773629 | 3.398982 | 0.65258 | 1.63457 |
| 64 | 1.51910 | 2.008684 | 3.168236 | 0.42343 | 0.76180 |
| 1024 | 1.71146 | 2.566803 | 3.658723 | 0.34182 | 0.52784 |
| 16384 | 1.79390 | 3.153353 | 4.236385 | 0.30671 | 0.43656 |
| 262144 | 1.83970 | 3.741771 | 4.828685 | 0.28664 | 0.38702 |
| 1048576 | 1.85573 | 4.035442 | 5.125880 | 0.27946 | 0.36975 |
| 4194304 | 1.86885 | 4.328590 | 5.423011 | 0.27350 | 0.35563 |

The limit is 2/π² = 0.20264, and convergence is slow. Inequality (1.3) holds at every tested N, including N = 10, 16, 32, 128, …, 65536.

Lemma 3.2 holds at every tested N. For example, at N = 4194304, ‖D_N‖_1 = 7.169715 ≤ 8.668026, and the tail is 0.91975 ≤ 1.44475.

Second-order term:

* With c = 2/π², the remainder ∫ − (2/π²)log N − c·log log N takes the values 1.204, 0.877, 0.770, 0.726, 0.702, 0.686 along the rows above. It approaches the predicted limit 0.605, with a correction of order (log log N)/log N.
* The tail minus (4/π²)log(1/ε) converges to −0.1845. This supports O1.
* ‖D_N‖_1 − (4/π²)log N converges to 0.98943.

### 5.2 Theorem 1.2(a): m = 2, 3, with g = 2m − 2/log N

| m | limit | N = 64 | 1024 | 16384 | 262144 | 4194304 |
|---|---|---|---|---|---|---|
| 2 | 0.30396 | 0.50325 | 0.43022 | 0.39741 | 0.37858 | 0.36631 |
| 3 | 0.33774 | 0.52522 | 0.45671 | 0.42549 | 0.40755 | 0.39586 |

These values were cross-checked against mpmath at g = 3.7 and g = 5.5.

### 5.3 Proposition 5.2: Hardy family P_N = G_N², with 2N−1 frequencies

**Method.** Coefficients by FFT convolution. The dilated integral was computed in closed form as ∫_I|G_N(gt)|² = H_N + 2Σ_d b_d sin(πdg)/(πdg), where b_d = Σ_k x_k x_{k+d}. Cross-checked against 30-digit mpmath for N = 5, 13, 40 at g = 1, 1.5, 1.9.

| N | S_N | π log(N+1) − 8 | ρ_a = H_N/S_N | bound (a) | ρ_b, g = 1.9 | bound (b) |
|---|---|---|---|---|---|---|
| 64 | 9.783694 | 5.114224 | 0.484877 | 1.008732 | 0.304063 | 0.944563 |
| 10³ | 17.888305 | 13.704493 | 0.418456 | 0.577019 | 0.246273 | 0.458060 |
| 10⁴ | 24.996675 | 20.935452 | 0.391556 | 0.487706 | 0.224691 | 0.357736 |
| 10⁶ | 39.411770 | 35.402710 | 0.365189 | 0.418485 | 0.204006 | 0.280011 |
| 4·10⁶ | 43.764022 | 39.757879 | 0.360548 | 0.407512 | 0.200390 | 0.267690 |

The limits are 1/π = 0.31831 and 1/(1.9π) = 0.16753. At N = 64 and g = 1.8, ρ_b = 0.301244. All values in Remark 5.3 are confirmed: 0.3652, 0.2040, 0.4849 and 0.3012.

Lemma 5.1 checks:

* (i) min a_n > 0 at every tested N.
* (iv) holds for ε ∈ {0.01, 0.05, 0.1, 0.25, 0.5}.
* The bounds hold at g = 1.25, 1.5, 1.8 and 1.95 as well.

### 5.4 All Δ ∈ [1, 2), and my independent route

For each Δ ∈ {1, 1.25, 1.5, 1.75, 1.9, 1.99}, I minimized over admissible steps g ∈ [Δ, 2) on a 400-point grid.

* **Arithmetic-progression family, N = 262144.** 0.2853 for Δ ≤ 1.9 and 0.3084 at Δ = 1.99.
* **Hardy family, 262143 frequencies.** 0.2107 for Δ ≤ 1.9 and 0.2255 at Δ = 1.99.

These are explicit upper bounds for C_N(Δ), consistent with the limits 0.2026 and 0.1592.

My own family a_n = rⁿ, computed by direct 30-digit quadrature, gives the following values of ρ:

| 1 − r | 10^{−2} | 10^{−4} | 10^{−8} | 10^{−16} | limit |
|---|---|---|---|---|---|
| g = 1.9 | 0.3338 | 0.2516 | 0.2096 | 0.1885 | 1/(1.9π) = 0.1675 |
| g = 1 | 0.4594 | 0.3902 | 0.3542 | 0.3363 | 1/π = 0.3183 |

This confirms the 1/(gπ) mechanism with a different family.

### 5.5 Reproduction of §6

**Table 1.** I re-integrated all 8 rows from `configs/mps_N*.txt` and `configs/int_N*.txt` at two quadrature resolutions.

* ρ: 0.42709, 0.35907, 0.33102, 0.31474, 0.29570, 0.28439, 0.27085, 0.26263.
* Consecutive integers: 0.62560, …, 0.46242. All of these are at least 1/π.
* Minimum gaps 1.580–1.665; maximum gaps 1.751–1.977.

All values match. The stated value C_32(Δ) ≤ 0.31474 for Δ ≤ 1.641 is also confirmed.

**Table 2.** For N = 8, …, 256, the best value found (`configs/lw_N*.txt`), the best uniform dilation with its step, and ‖D_N‖_1 are all reproduced. For example, for N = 256: 2.03141, then 2.21151 at g = 1.814, then 3.23681.

**Table 3.** I solved an independent linear program. Its variables are an even window on max(128, 8M) cells with |φ| ≤ B, together with |φ̂| majorants, and it maximizes η. It reproduces:

* every entry of the columns B = 1, 1.5, 2, 8 for M = 4, …, 64 (for example −1.806, 0.150, 0.159, 0.202 at M = 64);
* the refinement 0.3261 at K = 512.

I did not recompute the complex-window column.

**§6.5.**

* ρ({0..15}) = 0.56436 and ρ({0..31}) = 0.52015.
* The 1.8-dilations give r_16 = 0.677, where the paper's 0.674 is a better local optimum, and r_32 = 0.645, as in the paper.
* For the two-block sets see R3.

---

## 6. Nazarov's step and the hypotheses of the obstruction (against `arch_smith.tex`, lines 95–276)

* **Section 4.1 (lines 215–222) matches the TeX file.**
  * The labels λ_{J+1} < … < λ_{J+N} use J = J_δ.
  * The window is φ = (π/2)(c∗ψ). The TeX file has "\ph=\frac\pi 2\ph*\psi" on line 104, and the paper correctly calls this a misprint.
  * φ̂(λ) = cos(πλ)ψ̂(λ)/(1−4λ²).
  * The diagonal-dominance inequality (4.1) is stated for every finite 1-separated Λ, with η = η(δ).
  * The three ingredients are correct: |ψ̂| ≤ 1 − 3η for |λ| ≥ 1, Σ_{k≠0} 1/(4k²−1) = 1, and decay of φ̂ for j < (1−η)j_0.
  * The supremum over unimodular b_j equals the left side of (4.1).
  * The final constant is c(Δ) ≥ 2εη/(3π(J+1)), where 2/π comes from |φ| ≤ π/2 and 1/(J+1) from the labels.
* **The paper adds two qualifiers, both correct.** First, "|φ| ≤ π/2 if ψ ≥ 0". Second, "for |λ| ≥ 1", where the bound on ψ̂ is used. Both are what the argument actually needs.
* **Definition 4.1 is exactly (4.1) at Δ = 1.** With j = J + i, multiplying (4.1) by j_0 gives the weights (J+i_0)/(J+i).
* **The hypotheses of Theorem 4.3 are what the argument would need at Δ = 1.**
  * Windows are supported in I. The normalization φ̂(0) = 1 is without loss, since B is arbitrary.
  * J ≥ 0 and η > 0 are arbitrary.
  * Measures with bounded total variation cover windows with bounded sup-norm.
  * The uniformity in ‖φ‖_∞ ≤ B covers Λ-dependent windows with controlled norm.
  * Part (c) shows that the norm bound cannot be dropped.
  * The paper correctly limits the scope to "one step of one proof" (line 139). Theorem 4.3 does not exclude other arguments.

---

## 7. Quotation, credits and bibliography

* **Quotation (lines 64–68).** Verbatim from `arch_smith.tex` lines 73–93, including "Koniagin", "Pinio" and "essentially more general result". Only TeX macros differ. The provenance note on line 71 is accurate: refs [1] and [2] in the file are Konyagin and McGehee–Pigno–Smith. The quotation opens §1 of the file.
* **Credits.** All accurate.
  * MPS (1981) and Konyagin (1981), independently.
  * Ingham (1950) for (1.2), in the formulation of [JKSW, §1].
  * Ingham (1936) for the L² counterexample, with the sets of [JS, §2.2].
  * Hardy's inequality with the sharp constant π ([Du], Corollary to Theorem 3.15, p. 48).
  * Hudson–Leckband for the Besicovitch mean.
  * [JKS] Theorem 1.1(iii): T ≥ 72, the constant 1/122 and Σ_{k=1}^N |a_k|/(k+1) with 1-based indices, exactly as on line 97. Hence C(Δ) ≥ 1/244.
  * [JS] Theorem 4.2: δ^{15/2}.
  * The question is listed as open in [JKS], [JKSW] and [JS].
  * Zygmund II.(12.1) for the Lebesgue constants.
* **Bibliography (lines 435–458).** I checked all 11 entries against DOI metadata, zbMATH and the published versions: authors, titles, journals, volumes, issues, years and pages. All are correct. [Na] uses the zbMATH title; see O4. [Du] and [Zy] omit the publishers, which is acceptable.

---

## 8. Writing rules, metadata and compilation

* **Sole author is Paata Ivanisvili.** This holds for `\author` (line 44), `pdfauthor` (line 6) and the PDF Author field. The PDF Creator and Producer fields are empty.
* **The tools used are named only in the acknowledgment sentence on line 433.** That is the last line of text before the bibliography. I do not repeat the names here, per the house rule. A case-insensitive search of `paper/mps-inequality/` (`main.tex`, `STATUS.md`, `code/`) found no other company or product name.
* **Compilation.** A copy compiled in `/tmp/audit2/build` with pdflatex over three passes. There were no errors, no warnings, and no undefined references or citations. The output has 9 pages, and its text is identical to the shipped `main.pdf`.

---

## Re-review of the revision

### Final verdict: PASS WITH MINOR REVISIONS

All four required revisions R1–R4 are made correctly. The new Remark 2.1 is proved, and its bound is sharper than the one I proposed. I found no new mathematical error in any changed passage. Every changed number that I re-ran or recomputed independently agrees with the paper, and a copy compiles cleanly.

One trivial inconsistency remains, and the revision introduced it: two entries of Table 2 contradict the new rounding rule on line 328 (N1 below). It affects no theorem, conclusion or other table entry, and it can be fixed by changing two digits.

Material re-reviewed:

* `main.tex` (454 lines, md5 fbb5600d…) and `main.pdf` (10 pages, md5 f630d1d4…);
* `REVISIONS.md`;
* `code/`.

All md5 sums listed in `REVISIONS.md` match. I compared the source word by word with the version I audited (461 lines, md5 cfe35873…) and read every changed passage. I did not read `AUDIT_paper_1.md`. Scratch work was done in `/tmp/audit2r` on at most 2 cores. I ran no git write command and edited only this file.

### Required revision

**N1 — Table 2, lines 370 and 372, against the rounding rule on line 328.** Line 328 says that every value of ρ or of ∫_I|f_{Λ,a}| reported in §6 is attained by an explicit configuration, hence is an upper bound, "and is rounded up in the last digit shown".

The column ‖D_N‖_1 consists of such values: Λ = {1, …, N} and a = (1, …, 1), which give upper bounds for L_N(1). Two of its six entries are rounded down:

* N = 8: ‖D_8‖_1 = 1.8323840768…, printed 1.83238 (rounded up: 1.83239).
* N = 32: ‖D_32‖_1 = 2.3940528382…, printed 2.39405 (rounded up: 2.39406).

I confirmed both values by 25-digit mpmath quadrature and by closed-form integration over the lobes of the Dirichlet kernel. The other four entries (2.11317, 2.67497, 2.95589, 3.23681) are correct under either rounding. The docstring of `verify_tables.py` says that ‖D_N‖_1 is rounded to nearest, but the paper does not say so.

Either fix works:

* Print 1.83239 and 2.39406. This is preferred, since every entry is then an upper bound.
* On line 328, change "Ratios and differences are rounded to the nearest digit" to "Ratios, differences and the column $\|D_N\|_1$ of Table 2 are rounded to the nearest digit".

### Status of R1–R4

* **R1, Remark 2.1 (lines 146–156): resolved.** The false sentence about jumps is gone. The new remark proves, for 1 ≤ Δ < Δ′,

  C_N(Δ) ≤ C_N(Δ′) ≤ (Δ/Δ′)C_N(Δ) + N(1 − Δ/Δ′) ≤ C_N(Δ) + N(Δ′ − Δ).

  I checked each step:
  * κΛ, with κ = Δ′/Δ, is Δ′-separated and has the same ranks, so W(a) is unchanged.
  * ∫_I|f_{κΛ,a}| = κ⁻¹∫_{κI}|f_{Λ,a}|.
  * On κI ∖ I, a set of length κ − 1, |f_{Λ,a}| ≤ Σ|a_j| ≤ N·W(a).
  * The last inequality uses C_N(Δ) ≥ 0 and 1 − Δ/Δ′ = (Δ′ − Δ)/Δ′ ≤ Δ′ − Δ.

  The Lipschitz constant N is better than the πN(N−1) I suggested. The remark correctly leaves open whether C is left-continuous.
* **R2, §6.3 (line 359): resolved.** It now reads "The steep increases just below Δ=2 and Δ=4 …", followed by "By Remark 2.1, C_32 itself is continuous."
* **R3, §6.5 (line 383): resolved.**
  * Part (a). Ingham's sets {±(n+(1+α)/2) : 0 ≤ n < N/2} are now stated to be translates of Λ^α_{N/2}, together with the translation invariance of ρ. With the definition on lines 124 and 247, the identity is exact: the sets equal Λ^α_{N/2} − (N/2 − 1 + (1+α)/2). The range 0 < α < ½ matches Remark 4.5 (line 277).
  * Part (b). The paper now reports, from six random-phase starts, r_16 ≤ 0.9506, r_32 ≤ 0.9585, r_64 ≤ 0.9634 and r_128 ≤ 0.9670. For N = 16 and 32 these optima are slightly better than mine; N = 64 and 128 are new. The starting points behind r_N = 1.001, 1.009, 1.010, 1.011 are now stated.
  * The added explanation of the near-π phase steps is correct. Since Λ^{1/2}_{N/2} ⊂ ½ℤ, f is 2-periodic, and multiplying a_j by e(½λ_j) turns f(t) into f(t + ½), which replaces I by I + ½.
* **R4, drafting switch: resolved.** No `\newif`, `\ifHardy`, `\Hardytrue` or orphan `\fi` remains, and §5 (lines 280–324) is now unconditional.

The optional items:

* O2 (strict δ < δ_*, line 86), O4 (both titles of [Na], lines 60 and 448) and O5 (odd and even N for Zygmund's (12.1), line 203) are applied correctly.
* O1 and O3 were declined with reasons. Both were optional, and the stated bounds remain valid.

### Other changed passages

I read every passage in the word diff. Besides the items above, these were:

* the abstract (line 39), Proposition 1.1(c) (line 99) and line 120;
* Remark 4.5 (line 277);
* the opening of §5 (line 282), the proof of Proposition 5.2(a) (line 313) and Remark 5.3 (line 323);
* the §6 introduction and method (lines 328 and 331), Tables 1 and 2, and §6.2–§6.5;
* the bibliography.

All are correct apart from N1. The details follow.

* **Rounding.**
  * Every ρ or ∫_I|f| value in Table 1, in Table 2 (best found and best dilation), in §6.3 and in Remark 5.3 is the logged 12-digit value rounded up. For example: 0.427094866926 → 0.42710, 0.262634079610 → 0.26264, 0.3651885 → 0.3652, 0.204006 → 0.2041.
  * Ratios and differences are rounded to nearest: 0.683, …, 0.568 in Table 1 and 0.912, …, 0.908 in Table 2.
  * The bounds r_N ≤ 0.9506, … are rounded in the safe direction.
* **Statements derived from the stored configurations.**
  * The exact minimum gaps are 1.580039 for N = 8 and 1.641315 for N = 32. These support "1.58-separated" (Question 7.2) and "C_32(Δ) ≤ 0.31475 for Δ ≤ 1.641" (§6.3).
  * The largest phase spread in Table 1 is 4.16·10⁻³ radians (N = 24), within the stated 4.2·10⁻³ (line 356).
  * The interior gaps in Table 2 lie in [1.755, 1.973], consistent with "between 1.75 and 1.98" (line 362).
  * All 17 stored §6.3 configurations are exactly Δ-separated. Those for Δ = 1.95, 1.96 and 1.97 are arithmetic progressions with step Δ. The set for Δ = 1.98 has gaps 3.72555–3.93054, consistent with "between 3.726 and 3.931".
* **Method text (line 331).**
  * The multi-start values 0.31653, 0.30523 and 0.29576 are in `search_small.txt` and `search_large.txt`. The continuation values for N = 48 and 64 are in `continuation.txt`.
  * As `REVISIONS.md` says, the N = 32 continuation log is not stored. I reproduced the run: `continuation.py`, seeded with `configs/mps_N24.txt`, gives 0.314743 with gaps in [1.6413, 1.9215] for all eight seeds. That is exactly the Table 1 entry.
  * Storing that log would be good practice but is not required.
* **Writing rules.**
  * The tools are still named only in the acknowledgment sentence (line 426), which is the last line of text before the bibliography.
  * No other company or product name occurs in `main.tex`, `REVISIONS.md`, `STATUS.md` or `code/`.
  * The publisher added to [Du] (line 430) is a book publisher, which the house rule does not cover.
  * The PDF Author field is Paata Ivanisvili, and the Creator and Producer fields are empty.

### Numerics re-run

I ran the following on one core from a copy of `code/` in `/tmp`, so nothing was written to the repository. Afterwards I checked that `code/` is unchanged.

* `verify_tables.py` (10 s): output byte-identical to `verify_tables.txt`.
* `hardy_family.py`: output byte-identical to `hardy_family.txt`.
* `two_block.py` (3 min 43 s): log identical to `two_block.txt` apart from timings. The regenerated `configs/twoblock_N{16,32,64,128}.txt` are byte-identical to the stored files.
* `families.py ingham 0.6`: output identical to `fam_ingham60.txt` apart from timings. The ratios 0.989, 0.995, 0.998 and 1.001 follow from it.
* `continuation.py`: see the method text above.

I also checked the numbers with my own code instead of `core.py`. It uses:

* adaptive Gauss–Kronrod quadrature split at the minima of |f|²;
* exact decimal gaps;
* closed-form integration over the Dirichlet lobes;
* 30-digit mpmath tanh–sinh quadrature with Newton-refined minima.

Results:

* All values of Table 1, Table 2, §6.3, §6.5 and Remark 5.3 are reproduced.
* For §6.5, I get r_N = 0.950549, 0.958475, 0.963385 and 0.966975, and median phase steps of 0.891π, 0.945π, 0.973π and 0.987π.
* For the best-found entries of Table 2, mpmath agrees with the logged 12-digit integrals to within 10⁻¹² for N = 8, 16, 32, 64 and 128. For N = 32, for example, it gives 1.59928667567739 against the logged 1.599286675677.
* My Gauss–Kronrod values were low by up to 4·10⁻¹⁰ on these configurations, whose |f| has minima as small as 10⁻⁸. mpmath sides with the paper's graded quadrature, so the claim on line 328 of agreement to within 10⁻¹² holds.

### Compilation

A copy compiled in `/tmp/audit2r/build` with pdflatex over three passes. There were no errors, no warnings, no overfull or underfull boxes, and no undefined references or citations. The output has 10 pages, no "??" appears, and its text (via pdftotext) is identical to the shipped `main.pdf`.

### Addendum: N1 has been applied

After I wrote this re-review, commit c364e6a changed the two Table 2 entries on lines 370 and 372 to 1.83239 and 2.39406. This is the preferred fix for N1. I checked the following:

* This is the only change to `main.tex` since the version re-reviewed above. The new md5 is 9980951a…, and `code/` is unchanged.
* A copy compiles cleanly in `/tmp/audit2r/build2`: three passes, no warnings, no overfull or underfull boxes, 10 pages.
* Its text is identical to the new `main.pdf` (md5 3d8b3789…). It differs from the re-reviewed version only in those two numbers.

All six ‖D_N‖_1 entries are now upper bounds rounded up, as the rule on line 328 states.

**Verdict for the current version: PASS.**
