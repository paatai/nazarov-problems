Curated by Paata Ivanisvili

# Hostile paper audit 2 — paper/abn-constant, Section 6 (problem N131), abstract, introduction

Auditor 2. Started 2026-12-29 17:01 PST, finished 17:15 PST. Text audited: commit a7c12aa6e, `paper/abn-constant/main.tex`, md5 `7e66beeb0cea82d342af5e05151f3e7d`, version 2.0.
Not read: any other report on this target (`audit_*`, `blind_reconstruction_*`, `AUDIT.md`, `*_paper_1.md`).

## Verdict: ACCEPT WITH FIXES

Theorem 6.3 (exponent 8 log 2 for two arbitrary sets), Corollary 6.2, Corollary 6.5 (a) and (b), and Remark 6.4 are correct. I re-derived every line. No fatal and no major issue. Two minor issues (credit; an unproved assertion, for which I supply a full proof) and three cosmetic ones.

Sources: Akhtari–Vaaler opened (arXiv:1810.12413, TeX source, Theorem 1.1, Corollary 1.1, whole proof). Dobrowolski–Smyth opened (arXiv:1606.04376, abstract and Theorem 1). Nazarov 1993: the archive and the author's page refused access from this machine, so the primary text was NOT opened; Theorem 1.4 with the constant 16e/π was checked in a published summary (Ch. Marx, "after F. L. Nazarov", Theorem 5), the remark on w and Theorem 2.2 only in the verbatim excerpts of this project (`catalog/papers/P005.md`). Nazarov 2000: only the abstract (publisher's page). Bibliographic data of [AV], [DoS], [Na2]: Crossref, correct.

## Table: place – what was checked – result

| Place | What was checked | Result |
|---|---|---|
| Theorem 6.1 (quoted) | statement against the source: index range 0..N, zero coefficients allowed, integers of any sign | correct (Corollary 1.1 of [AV]) |
| Text after 6.1 | description of the proof in [AV]; role of [DoS] | proof correct; credit incomplete, Issue 1 |
| Corollary 6.2 | summation, sign of log W, Jensen, F of full measure, N = 0 | correct |
| Text after 6.2 | exponent N (not N+1) in Nazarov's lemma; threshold m ≥ 0.155 | correct: 2^(1/.155) = 87.52 < 89.32; log(16e/πm) − (log 2)/m is increasing up to m = log 2 and then decreasing, and positive at m = 1 |
| Theorem 6.3, reduction | dilation to |E| = 1/2; C ≤ 2C' + 3/2 needs C' < ∞ (γ < 1) | correct |
| (6.6), translation of ξ to 0 | E, |Σ|, ρ unchanged | correct |
| (i) | Fourier coefficients v^(−1/2) f̂(n/v); |F_v| ≥ 1/2 for every v ≥ 1 | correct |
| (ii) | low frequencies: ≤ 2(1+κ)κ^(−2); mean of N'' by v = n/s; count κ|s|+1 of integers of the sign of s | correct, mean ≤ (1+κ)²|Σ| |
| (iii) | dv/v = ds/|s|; K = 0 for |s| < 1/(1+κ); K ≤ (1+2κ)/κ ≤ 3/κ; R_v in L² by Riesz–Fischer | correct |
| (iv) | strict Markov inequality for N''; sum (2+κ)/(2+2κ) < 1; case ρ = 0 | correct |
| (v) | number of terms N_v+1, so exponent N_v; factor v^(1/2) ≤ 2^(1/2); constant 48 | correct |
| Integration over Σ | |Σ| ≤ κ^(−1)e^(κ|Σ|); exponent 8(1+κ)³ log 2 + 2κ; order of constants: δ, then κ, then B(κ), then A_δ | correct |
| Definition of κ*, π ≤ κ* ≤ 8 log 2 | lower bound from Prop. 1.1 | correct; 8 log 2 = 5.54518 |
| Remark 6.4(a) | exponent 2 log 2/(α(1−α)); example (1+e(t))^N | first inequality of (6.1) only, Issue 3 |
| Remark 6.4(b) | A = 9 log 2; no improvement over 8 log 2 for any α ≤ 2/3 | correct; own proof below; Issue 2 |
| Corollary 6.5(a) | existence of a set of measure exactly a, tail of f* | correct; Issue 4 (one more line) |
| Corollary 6.5(b) | convexity bound, exponents, limit s → ∞, constant 4 log 2 | correct |
| Comparison with [Na, Cor. 2.3]: 66 and 33 | consistency 33 = 66/2 | consistent, not seen in the primary source |
| Abstract, introduction, Section 5 | every changed sentence against what is proved | correct, not stronger than the theorem |
| Built PDF | undefined references | none |

Attempts at a counterexample. Corollary 6.2: 1500 random polynomials (dense, sparse, lacunary, and (z−z_0)^N) with the worst set F of measure 0.1, 0.25, 0.5, 0.75, 1; equality only for (z−z_0)^N and m = 1 (`sidon_code_audit2/n131_checks.py`). Theorem 6.3: T → 0 gives C → 1, no conflict; E or Σ with infinitely many components is covered, because only |E|, |Σ| enter.

## Issues

**Issue 1 (minor, credit).** Section 6, sentence after Theorem 6.1, and introduction, last paragraph. The text says that Dobrowolski and Smyth proved an estimate of this type "with a worse constant". This hides that their estimate is already sufficient for Theorem 6.3. Theorem 1 of [DoS]: M(f) ≥ 2^(−(k−2)) max|c_n| for k monomials, that is max|c_n| ≤ 2^(N−1) M(f). Hence Σ|c_n| ≤ (N+1)2^(N−1) M(f), which has the same exponential rate 2^N as Corollary 6.2; the factor N+1 goes into A_δ. So the exponent 8 log 2 follows from the paper of 2017.
Replacement of "For sparse polynomials an estimate of this type, with a worse constant, was proved before by Dobrowolski and Smyth \cite{DoS}.":

```latex
For sparse polynomials an estimate of this type was proved before by Dobrowolski and Smyth \cite[Theorem~1]{DoS}: $\max_n|c_n|\le2^{N-1}M(f)$ for $N\ge1$. Since $\sum_n|c_n|\le(N+1)\max_n|c_n|$, their estimate would also be sufficient for Theorem~\ref{thm:general}; the additional factor $N+1$ changes only the constant $A_\delta$. We use the inequality of \cite{AV} because it gives \eqref{eq:turan} without such a factor.
```

Replacement in the introduction ("The proof is Nazarov's, with a bound for the coefficients of sparse polynomials by Akhtari and Vaaler \cite{AV} in place of his Tur\'an lemma."):

```latex
The proof is Nazarov's, with a bound for the coefficients of sparse polynomials by Mahler measures (Dobrowolski and Smyth \cite{DoS}, Akhtari and Vaaler \cite{AV}) in place of his Tur\'an lemma.
```

**Issue 2 (minor).** Remark 6.4(b). "If one starts from (6.1), one can take A = 9 log 2" is asserted without proof, and a reader who has only the abstract of [Na2] cannot check it. The assertion is true; a complete proof (it does not use [Na2]) is given below, Section "Own derivation", item 4. Also "With the estimate used there one needs A ≥ 24" is an evaluation by the writer, and it should be marked as such or dropped. Replacement of the last three sentences of (b):

```latex
But this does not improve $8\log2$. The proof in \cite{Na2} is an induction that starts from an estimate for $\frac13\le|F|\le\frac23$. If one starts from \eqref{eq:turan}, one can take $A=9\log2=6.23\ldots$, because $\frac{2\log2}{t(1-t)}\le9\log2$ for $\frac13\le t\le\frac23$. Here is the induction step in a form that does not change $A$. Let $t=1-|F|<\frac13$ and write $p(x)=p_0(2x)+e^{2\pi ix}p_1(2x)$, where $p_i$ has $n_i$ terms and $n_0+n_1=n$. Let $u$ and $v$ be the measures of the sets $G_0$ and $G_1$ of all $w\in\R/\Z$ for which none, respectively exactly one, of the two solutions of $2x=w$ lies in $F$; then $u+\frac v2=t$ and $u+v\le2t<\frac23$. Put $a=e^{-An_0(u+v)}$, $a'=e^{-An_0u}$, $b=e^{-An_1(u+v)}$, $b'=e^{-An_1u}$ and $r=(aa'bb')^{1/2}=e^{-Ant}$. By induction on the diameter of the set of frequencies, $p_0$ and $p_1$ satisfy the inequality for the complements of $G_0\cup G_1$ and of $G_0$. If, say, $b\ge r$, the identity $\int_F|p|^2=\int_{G_2}(|p_0|^2+|p_1|^2)+\frac12\int_{G_1}|p_0\pm e^{2\pi ix}p_1|^2$ (with $G_2$ the rest) and the inequality $(\alpha-\beta)^2\ge(1-\lambda)\alpha^2-(\frac1\lambda-1)\beta^2$ with $\lambda=\frac{1-b}{1+b-2r}$ reduce the claim $\int_F|p|^2\ge r\int_0^1|p|^2$ to $a+a'b-r(1+a+a'+b)+2r^2\ge0$; the left side is at least $(1-s)(\sqrt a-\sqrt{a'b})^2+s(1-a')(1-b)$ with $s=\sqrt{aa'b}$.
```

(If the authors prefer a short remark, it is enough to delete the sentence with 24 and to write "by the same induction one can take".)

**Issue 3 (cosmetic).** Remark 6.4(a): "The constant 2^{1/m} in (6.1) is best possible for m = 1" is true only for the first inequality in (6.1). For m = 1 the second member with the L² norm is far from sharp, since Σ|c_n| ≤ (N+1)^{1/2}‖f‖_2. Replacement:

```latex
The constant $2^{1/m}$ in the first inequality of \eqref{eq:turan} is best possible for $m=1$, as $f(t)=(1+e^{2\pi it})^N$ shows.
```

**Issue 4 (cosmetic).** Proof of Corollary 6.5(a): the existence of a set of measure exactly a, which is the point where the older text failed, should get its one-line reason. Replacement of the first three sentences:

```latex
(a) Let $f^*$ be the nonincreasing right-continuous rearrangement of $|f|$. Then $f^*\le\Phi$. Let $y=f^*(a)$. Since $f\in L^2$, all sets $\{|f|>\eta\}$ with $\eta>0$ have finite measure, and therefore $|\{|f|>y\}|\le a\le|\{|f|\ge y\}|$. As Lebesgue measure has no atoms, there is a set $E$ with $\{|f|>y\}\subset E\subset\{|f|\ge y\}$ and $|E|=a$. The function $|f|\one_{\R\setminus E}$ has the rearrangement $x\mapsto f^*(a+x)$, so $\int_{\R\setminus E}|f|^2=\int_a^\infty(f^*)^2\le\int_a^\infty\Phi^2$.
```

**Issue 5 (cosmetic).** Proof of Theorem 6.3, step (iii): "If $N_v<\infty$, let $P_v$ be …" leaves open whether this case occurs. Replacement:

```latex
By (ii), $N_v<\infty$ for almost every $v$. For these $v$ let $P_v$ be the sum of the terms $\hat G_v(n)e^{2\pi int}$ with $n=0$ or $n/v\in\Sigma$, and let $R_v=G_v-P_v$.
```

## Own derivation of the decisive steps

1. *Corollary 6.2.* Σ binom(N,n) = 2^N gives log W ≤ N log 2 + ∫_F log|f| + ∫_{F^c} log|f|, and |f| ≤ W gives ∫_{F^c} log|f| ≤ (1−m) log W for either sign of log W. So m log W ≤ N log 2 + ∫_F log|f|. The integral over F is finite because log|f| is integrable for f ≠ 0.

2. *The exponent.* With |E| = α, |Σ| = T/α, the polynomial P_v has N+1 terms, N ≤ (1+κ)³T/α + O_κ(1), and it equals −R_v on a set of measure ≥ 1−α. So |f̂(0)|² ≤ C_κ 2^{2N/(1−α)}ρ², exponent 2 log 2/(α(1−α)) ≥ 8 log 2 with equality at α = 1/2. The mean number of n with n/v ∈ Σ, |n/v| > κ^(−2): for fixed s the condition n/s ∈ [1,1+κ] leaves at most κ|s|+1 integers, each with weight |n|/(κs²) ≤ (1+κ)/(κ|s|); the product is (1+κ)(1+1/(κ|s|)) ≤ (1+κ)². All constants are uniform in E, Σ, f and ξ. Then ∫_Σ over ξ costs |Σ| ≤ κ^(−1)e^(2κT).

3. *Corollary 6.5(b).* Left side of (a): ≤ C e^(−2s); right side: ≥ A_δ^(−1) exp(−(8 log 2+δ)s/β)‖f‖². If β > 4 log 2, choose δ with (8 log 2+δ)/β < 2 and let s → ∞. The constant C contains (s/B)^(−(p−1)/p), bounded for s ≥ 1 because p > 1 (and p' > 1).

4. *Remark 6.4(b): A = 9 log 2 is right.* Claim: if A ≥ (3/2) log 3 and ∫_F|p|² ≥ e^(−Ant)∫_0^1|p|², t = 1−|F|, holds for all p with n terms and all F with 1/3 ≤ t ≤ 2/3, then it holds for all t ≤ 2/3.
Induction on the diameter d of the set of frequencies. d = 0: 1−t ≥ e^(−At) on [0,2/3] by concavity of log(1−t)+At. Let d > 0, t < 1/3. After multiplication by a character write p(x) = p_0(2x) + e(x)p_1(2x); the frequency sets of p_0, p_1 have diameter ≤ d/2. For w ∈ ℝ/ℤ let G_2, G_1, G_0 be the sets where 2, 1, 0 solutions x of 2x = w lie in F; u = |G_0|, v = |G_1|; u+v/2 = t, u+v ≤ 2t < 2/3. Then
 Q := ∫_F|p|² = ∫_{G_2}(|p_0|²+|p_1|²) + ½∫_{G_1}|p_0 ± e(x)p_1|² ≥ x_2 + y_2 + ½(√x_1−√y_1)², where x_i = ∫_{G_i}|p_0|², y_i = ∫_{G_i}|p_1|², X = ∫|p_0|², Y = ∫|p_1|².
By induction x_2 ≥ aX, x_1+x_2 ≥ a'X, y_2 ≥ bY, y_1+y_2 ≥ b'Y with a = e^(−An_0(u+v)), a' = e^(−An_0u), b, b' in the same way with n_1. Let r = √(aa'bb') = e^(−Ant). Since r² ≤ ab, one of a, b is ≥ r, say b ≥ r. For 0 < λ ≤ 1, (√x_1−√y_1)² ≥ (1−λ)x_1 − (1/λ−1)y_1, so
 2Q ≥ [(1+λ)a+(1−λ)a']X + [(1+1/λ)b−(1/λ−1)]Y (use y_1 ≤ Y−y_2).
With λ = (1−b)/(1+b−2r) ∈ (0,1] the second bracket is 2r (if b = 1 let λ → 0; then a+a' ≥ 2√(aa') ≥ 2r). The first bracket is ≥ 2r if and only if (a+a'−2r)(1+b−2r) ≥ (1−b)(a'−a), that is h(r) := a+a'b−r(1+a+a'+b)+2r² ≥ 0. Let s = √(aa'b). Then r ≤ s ≤ (aa'b)^(1/4) ≤ (1+a+a'+b)/4, and h decreases on this range, so h(r) ≥ h(s) = (1−s)(√a−√(a'b))² + s(1−a')(1−b) ≥ 0. ∎
Start of the induction from (6.1): ∫_0^1|p|² ≤ W² ≤ 2^(2(n−1)/m)m^(−1)∫_F|p|² ≤ 2^(2n/m)∫_F|p|², m = 1−t, and 2 log 2/m ≤ At with A = 9 log 2, because t(1−t) ≥ 2/9 on [1/3,2/3]. Result: ∫_F|p|² ≥ 2^(−9n(1−|F|))∫_0^1|p|² for all |F| ≥ 1/3. This is a self-contained proof of the case q = 2 of the theorem in [Na2] with an explicit constant; the authors may use it.

5. *Novelty.* One search (improved exponent, explicit constant, Amrein–Berthier–Nazarov, 2024–2026): recent papers (arXiv:2504.13746, 2502.13786, 2502.14411) quote Nazarov's bound with unspecified constants. Nothing with an exponent below 10.6 for two arbitrary sets was found.
