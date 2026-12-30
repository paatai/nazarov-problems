Curated by Paata Ivanisvili

# N138: the McGehee–Pigno–Smith inequality fails on an interval of length exactly 1 (Constructor A)

Started: Tuesday 29 December 2026, 16:13 PT. Counterexample found about 16:45 PT, full proof written 16:50 PT (terminal clock).

**Status line: DISPROVED (full answer to the question of N138: NO, one cannot take Δ = 1).**
For every ε > 0 there are a finite 1-separated set λ_1 < … < λ_N of real numbers and complex (also real) coefficients a_j with
∫_{−1/2}^{1/2}|Σ a_j e(λ_j t)| dt ≤ ε Σ |a_j|/j. The proof in Sections 2–4 is complete, elementary and self-contained.
Not claimed: the optimal rate; the special case of runs in only two cosets ℤ and ½+ℤ (see Section 7).

## 1. Claims

e(x) = e^{2πix}. "1-separated" means λ_{j+1} − λ_j ≥ 1 for all j.

**Theorem 1.** For every ε > 0 there are N ≥ 1, real numbers λ_1 < … < λ_N with λ_{j+1} − λ_j ≥ 1 for all j, and a_1, …, a_N ∈ ℂ, not all 0, with
  ∫_{−1/2}^{1/2} |Σ_{j=1}^N a_j e(λ_j t)| dt ≤ ε Σ_{j=1}^N |a_j|/j.
More precisely, there is an absolute constant C such that for every N ≥ 20 there are such λ_j and a_j with ε = C (log log N)^{−1/6}.

**Corollary 2.** (a) The same holds with real a_j. (b) The λ_j can be taken rational. (c) For Δ > 1 let c(Δ) be the best constant in Nazarov's inequality
∫_{−Δ/2}^{Δ/2}|Σa_je(λ_jt)|dt ≥ c(Δ)Σ|a_j|/j (1-separated λ_j, a_j ∈ ℂ). Then c(Δ) → 0 as Δ ↓ 1; more precisely
c(Δ) ≤ C (log log (1/(Δ−1)))^{−1/6} for 1 < Δ ≤ 1 + 1/100.

## 2. The kernel

For an integer n ≥ 1 let D_n(y) = n^{−3}(Σ_{i=0}^{n−1} e(iy))^4 = Σ_{i=0}^{4n−4} c_i e(iy). So c_i > 0, Σ_i c_i = D_n(0) = n, and
|D_n(y)| = n^{−3}(sin πny / sin πy)^4 is even and 1-periodic, |D_n| ≤ n.

**Lemma 1.** (a) ∫_0^1|D_n| ≤ 1 and ∫_0^1|D_n|² ≤ n. (b) ∫_0^1|D_n(y)||sin πy|dy ≤ 4/n. (c) ∫_η^{1−η}|D_n| ≤ 1/(24(nη)³) for 0 < η < ½.

*Proof.* (a) ∫_0^1|Σ_{i<n}e(iy)|^4dy is the number of quadruples in {0,…,n−1}⁴ with i+j = k+l, that is Σ_{|m|<n}(n−|m|)² = (2n³+n)/3 ≤ n³. So
∫|D_n| ≤ 1, and ∫|D_n|² ≤ max|D_n|·∫|D_n| ≤ n. (b) Let s = |sin πy|. As |sin πny| ≤ min(1, ns), |D_n|s ≤ n^{−3}min(n⁴s, s^{−3}). For 0 ≤ y ≤ ½ we have
2y ≤ s ≤ πy. So ∫_0^{1/2}|D_n|s dy ≤ n^{−3}(∫_0^{1/n}πn⁴y dy + ∫_{1/n}^∞(2y)^{−3}dy) = n^{−3}(πn²/2 + n²/16) < 2/n, and the integral over [½,1] is the same.
(c) By symmetry the integral is 2∫_η^{1/2} ≤ 2n^{−3}∫_η^∞(2y)^{−4}dy = 1/(24n³η³). ∎

## 3. One block

Let L ≥ 2 and n ≥ 1 be integers, 0 < a ≤ ½, η = a/2, P = L+1−a, E_L(τ) = Σ_{l=0}^{L−1}e(lτ), and
  g(τ) = D_n(Pτ+η)·E_L(τ) = Σ_{i=0}^{4n−4}Σ_{l=0}^{L−1} c_i e(iη) e((iP+l)τ).

**Lemma 2.** (1) The numbers iP+l (0 ≤ i ≤ 4n−4, 0 ≤ l ≤ L−1) are different; consecutive ones differ by 1 or by 2−a, so they are 1-separated. Their number is
(4n−3)L, and the sum of the moduli of the coefficients of g is nL.
(2) |g(1−τ)| = |g(τ)|.
(3) ∫_0^δ|g(τ)|dτ ≤ 8[δ + 1/L + (a+1/n)log(L+1) + (na)^{−3}] for 0 < δ ≤ ½.
(4) ∫_δ^{1−δ}|g(τ)|²dτ ≤ n/(3δ²) for 0 < δ < ½.

*Proof.* (1) For fixed i the numbers iP+l are L consecutive elements of iP+ℤ, and (i+1)P − (iP+L−1) = P−L+1 = 2−a ≥ 3/2. The sum of the moduli is LΣc_i = nL.
(2) P(1−τ)+η = (L+1) − a + η − Pτ = (L+1) − (Pτ+η), because a−η = η. As |D_n| is even and 1-periodic, |D_n(P(1−τ)+η)| = |D_n(Pτ+η)|. Also |E_L(1−τ)| = |E_L(τ)|.
(3) Write y = Pτ+η.
*The interval 0 < τ < 1/(2P).* Here |E_L| ≤ L ≤ P and y ∈ (η, η+½) ⊂ (η, 1−η), since η ≤ ¼. So ∫_0^{1/(2P)}|g|dτ ≤ ∫_η^{1−η}|D_n(y)|dy ≤ 1/(24(nη)³) = 1/(3(na)³).
*The interval 1/(2P) ≤ τ ≤ ½.* We have |E_L(τ)| = |sin πLτ|/sin πτ, sin πτ ≥ 2τ, and Lτ = Pτ−(1−a)τ = y−η−(1−a)τ. As |sin(A−B)| ≤ |sin A|+|B|,
|sin πLτ| ≤ |sin πy| + πη + πτ, and therefore
  |E_L(τ)| ≤ (|sin πy|+πη)/(2τ) + π/2.
For m = 1, 2, … let U_m = [(m−½)/P, (m+½)/P]. On U_m, 1/(2τ) ≤ P/(2m−1), and y runs over an interval of length 1. By Lemma 1(a),(b)
  ∫_{U_m∩[0,1/2]}|g|dτ ≤ (1/P)∫_0^1|D_n(y)|[(|sin πy|+πη)P/(2m−1)+π/2]dy ≤ (4/n+πη)/(2m−1) + π/(2P).
The interval [1/(2P), δ] is covered by the U_m with m ≤ m_0, where m_0 is the largest integer ≤ Pδ+½ (if m_0 = 0, the interval is empty). Now
Σ_{m≤m_0}1/(2m−1) ≤ 1+½log(2m_0−1) ≤ 1+½log(2Pδ) ≤ 1+½log(L+1) ≤ 3/2·log(L+1) (use 2δ ≤ 1, P ≤ L+1, L ≥ 2), and m_0/P ≤ δ+1/(2P) ≤ δ+1/(2L). Hence
  ∫_{1/(2P)}^δ|g|dτ ≤ (4/n+πa/2)(3/2)log(L+1) + (π/2)(δ+1/(2L)).
Adding the two parts we get (3).
(4) On [δ,1−δ] we have |E_L(τ)| ≤ 1/sin πτ ≤ 1/(2δ). And ∫_0^1|D_n(Pτ+η)|²dτ = P^{−1}∫_η^{P+η}|D_n|²dy ≤ ((L+1)/P)n ≤ (4/3)n, because P ≤ L+1 and P ≥ L+½. ∎

*Remark (why this works).* D_n(Pτ+η) is concentrated near the points τ_m = (m−η)/P. The function E_L is of the size L only near τ = 0 and τ = 1. The peaks m = 0 and m = L+1 of
D_n(Pτ+η) are the points −η/P < 0 and 1+η/P > 1. They lie outside of (0,1), and they are invisible in (0,1) because their width 1/(nP) is small compared with η/P.
At the visible peaks E_L is bounded. So g, a function with nL coefficients of the size 1, is spread over (0,1): its L² norm on [δ,1−δ] is ≈ √n and not ≈ √(nL).

## 4. Proof of Theorem 1

*From (−½,½) to (0,1).* With τ = t+½ we have Σa_je(λ_jt) = Σa_je(−λ_j/2)e(λ_jτ). The moduli of the coefficients do not change. So we may replace (−½,½) by (0,1).

*Definition.* Let 0 < α ≤ ½ and let K ≥ 3 be an integer. For k = 1, …, K let L_k = 2^k, a_k = α/k, n_k = ⌈k/α²⌉, and let g_k be the function g of Section 3 with
L = L_k, n = n_k, a = a_k, P_k = L_k+1−a_k. Let R_1 = 0 and R_{k+1} = R_k+(4n_k−4)P_k+L_k. For signs σ_k = ±1 let
  f_σ(τ) = Σ_{k=1}^K σ_k n_k^{−1} e(R_kτ) g_k(τ).
The frequencies of the k-th summand lie in [R_k, R_{k+1}−1], and R_k and R_{k+1}−1 are the smallest and the largest of them. So by Lemma 2(1) the set Λ of all frequencies is 1-separated,
and every frequency occurs in one summand only.

*The right-hand side.* Let M = Σ_{k=1}^K 1/n_k. As k/α² ≤ n_k ≤ 2k/α², (α²/2)log K ≤ M. The first k blocks have together at most
Σ_{j≤k}4n_jL_j ≤ 4n_kΣ_{j≤k}2^j ≤ 8n_kL_k elements. So every λ in the k-th block has a rank ≤ 8n_kL_k, and by Lemma 2(1)
  W := Σ_{λ∈Λ}|a_λ|/rank(λ) ≥ Σ_k n_k^{−1}·n_kL_k/(8n_kL_k) = M/8.

*The two ends.* Let 0 < δ < ½. For every choice of the signs, by Lemma 2(2),(3),
  ∫_{(0,δ)∪(1−δ,1)}|f_σ| ≤ 16Σ_k n_k^{−1}[δ + 2^{−k} + (a_k+1/n_k)log(2^k+1) + (n_ka_k)^{−3}].
Here log(2^k+1) ≤ 2k log 2 ≤ (7/5)k (as 2^k+1 ≤ 4^k), so (a_k+1/n_k)log(2^k+1) ≤ (7/5)(α+α²) ≤ 3α; and n_ka_k ≥ 1/α, so (n_ka_k)^{−3} ≤ α³ ≤ α. Moreover
Σ_kn_k^{−1}2^{−k} ≤ α²Σ_k2^{−k} ≤ α² ≤ 2M/log K. Therefore the ends contribute at most 16M(δ+4α+2/log K).

*The middle.* We take the mean over the 2^K choices of the signs. By Lemma 2(4)
  Mean_σ ∫_δ^{1−δ}|f_σ|² = Σ_k n_k^{−2}∫_δ^{1−δ}|g_k|² ≤ Σ_k n_k^{−2}·n_k/(3δ²) = M/(3δ²).
So there is a choice of σ with ∫_δ^{1−δ}|f_σ| ≤ (∫_δ^{1−δ}|f_σ|²)^{1/2} ≤ M^{1/2}/δ.

*Conclusion.* For this σ
  ∫_0^1|f_σ| / W ≤ 8·16(δ+4α+2/log K) + 8/(δM^{1/2}) ≤ 128(δ+4α+2/log K) + 12/(δα(log K)^{1/2}).
If K → ∞ with fixed α and δ, the upper limit is ≤ 128(δ+4α), and this is arbitrarily small. This proves the first statement. For the second one let
α = δ = ½(log K)^{−1/6} (for K ≥ 3 this is < ½). Then the quotient is at most C(log K)^{−1/6}. The number of elements of Λ is at most 8n_KL_K ≤ 16Kα^{−2}2^K ≤ 2^{C'K}. Given N ≥ 20,
choose the largest K with 2^{C'K} ≤ N (if K < 3, there is nothing to prove, since the quotient is ≤ 1 for one frequency); then log K ≥ c log log N. If Λ has fewer than N elements, add
frequencies above Λ with coefficients 0 (or very small ones). ∎

## 5. Proof of Corollary 2

(a) Let f = Σa_je(λ_jt) on I = (−½,½) be as in Theorem 1. For |ω| = 1 let f_ω(t) = ½(ω̄f(t)+ conj(ω̄f(−t))) = ΣRe(ω̄a_j)e(λ_jt). Then ∫_I|f_ω| ≤ ∫_I|f|, and the mean of
Σ|Re(ω̄a_j)|/j over ω is (2/π)Σ|a_j|/j. So for some ω the real coefficients Re(ω̄a_j) have a quotient ≤ (π/2)ε.
(b) Take α rational; then all a_k, P_k, R_k and all frequencies are rational.
(c) Let f_σ be the function of Section 4 with N frequencies and quotient ≤ C(log K)^{−1/6}; it is a trigonometric sum on ℝ with |f_σ| ≤ Σ|a_λ| = Σ_kL_k ≤ 2^{K+1}. The interval of length Δ
with the same centre as (0,1) contains besides (0,1) a set of measure Δ−1. If Δ−1 ≤ 2^{−K−1}, then the integral over the longer interval is at most ∫_0^1|f_σ|+1, and
1/W ≤ 8/M ≤ 16/(α²log K) = 64(log K)^{−2/3}. For given Δ take the largest K with 2^{−K−1} ≥ Δ−1. ∎

## 6. Claim ledger

| Claim | Status |
|---|---|
| Lemma 1, Lemma 2 | [proved], Sections 2, 3; tested numerically in `code_A/lemma_check.py` (all quotients left side/right side ≤ 1) |
| Theorem 1 (C(1) = 0, rate (log log N)^{−1/6}) | [proved], Section 4 |
| Corollary 2 (real coefficients; rational frequencies; c(Δ) → 0) | [proved], Section 5 |
| The block function g has bounded L¹ norm and L² norm ≈ √n on [δ,1−δ] | [numerical], `code_A/one_block_check.py` (values ≈ 1 and ≈ 0.7√n), agrees with Lemma 2 |
| The exponent 1/6 is not optimal | [heuristic]; see `constructor_A2.md` |

## 7. How the result bears on the question of the sheet

The source (Nazarov 1995, p. 107) says about his inequality on intervals of length Δ > 1: "Unfortunately, we do not know whether one can take Δ = 1." Theorem 1 answers this
question: one cannot, C(1) = 0. This is the full question of the sheet (all 1-separated real λ_j, all complex a_j, interval of length exactly 1, absolute constant). It also
answers the first part of Question 2 of the survey of Jaming and Saba ("Is the condition T > 1 necessary in Nazarov's Theorem"): yes, as they conjectured. For the second part ("what is the right
behaviour of the constants") we get only c₁(Δ−1)³ ≤ c(Δ) ≤ C(log log(1/(Δ−1)))^{−1/6} (the lower bound is (B4) of the sheet).

*Consistency with the positive results of the sheet.* Theorem A: the coefficients of f_σ have arguments that do not lie in an arc shorter than π. (v): the k-th block consists of 4n_k−3 runs, and
W/(260.1·#runs) is far below ∫|f|. Theorem D and (B1): for every coset there are arbitrarily long stretches outside of it with gaps 1. Theorem E: many changes of the coset occur between the ranks r and 2r.
Theorem F: the residues of the runs in one block are iP_k ≡ −ia_k (mod 1), and n_ka_k ≥ 1/α, so they go around the circle. Theorem 1 shows that the restrictions in D–F cannot be dropped altogether.

*What is special about the gaps.* All gaps are 1 or 2−a_k with a_k = α/k → 0. The proof needs Σ_k a_k = ∞ together with a_k log L_k small. For runs in finitely many fixed cosets (for example in
ℤ and ½+ℤ) the jumps do not tend to 0, and this construction gives nothing. The case of two cosets stays open here.

## 8. Literature

Read: the sheet with its reference list; Jaming–Saba, survey, arXiv:2311.17714 (Section 2.2 and the questions in Section 5); Jaming–Kellay–Saba, arXiv:2303.10919; Jaming–Kellay–Saba–Wang, arXiv:2409.07093
("its validity for T = 1/γ is an open question"). Searched on 29 December 2026: web searches for the critical length, "T > 1 necessary", counterexamples to Nazarov's inequality; found only the statements
that the case is open. A preprint of October 2026 (arXiv:2610.14981) uses the inequality for T ≥ 72 only. Ingham's counterexample at the critical length concerns the L² norm (one junction n ± 1/4) and does not give
an L¹ counterexample: by (iv) of the sheet the L¹ inequality holds for two runs. Verdict: Theorem 1 is NEW AS FAR AS WE CAN TELL.
Credit: the use of a Dirichlet-type kernel sampled at a grid whose largest peaks fall outside of the interval is elementary; Rademacher signs and orthogonality are standard.

## 9. Steps that an auditor should attack hardest

1. Lemma 2(3), the estimate |sin πLτ| ≤ |sin πy|+πη+πτ and the sum over the U_m: is the logarithm really multiplied only by a+1/n?
2. Lemma 2(3), first interval 0 < τ < 1/(2P): here |E_L| ≈ L, and everything depends on the fact that the peak of D_n lies outside (0,1) and has the small tail 1/(3(na)³).
3. Lemma 2(2): the symmetry uses 2η = a and that L+1 is an integer.
4. The ranks: every λ in the k-th block has rank ≤ 8n_kL_k, so W ≥ M/8.
5. The order of the choices: first α, δ (small), then K → ∞; M ≥ (α²/2)log K → ∞ with α fixed.
6. Corollary 2(c): the interval of length Δ has the same centre as (0,1).

## 10. Proposed sheet text (LaTeX)

```latex
\noindent\textbf{Literature status:} SOLVED (negative answer), see Theorem G.

\subsection*{The critical length: the answer is no}
\begin{theoremG}
For every $\varepsilon>0$ there are real numbers $\lambda_1<\dots<\lambda_N$ with $\lambda_{j+1}-\lambda_j\ge1$ and $a_1,\dots,a_N\in\C$, not all $0$, such that
\[\int_{-1/2}^{1/2}\Bigl|\sum_{j=1}^Na_je(\lambda_jt)\Bigr|\,dt\le\varepsilon\sum_{j=1}^N\frac{|a_j|}j .\]
One can take $\varepsilon=C(\log\log N)^{-1/6}$ with an absolute constant $C$. The $a_j$ can be real and the $\lambda_j$ rational. Consequently $C(1)=0$, and the best constant $c(\Delta)$ in Nazarov's inequality tends to $0$ as $\Delta\downarrow1$.
\end{theoremG}
\noindent\emph{Idea of the proof.} Replace $[-\frac12,\frac12]$ by $(0,1)$. For $0<a\le\frac12$ let $P=L+1-a$ and
$g(\tau)=D_n(P\tau+\frac a2)\sum_{l=0}^{L-1}e(l\tau)$ with $D_n(y)=n^{-3}\bigl(\sum_{i<n}e(iy)\bigr)^4$. The frequencies $iP+l$ form $4n-3$ runs of $L$ consecutive elements with gaps
$2-a$ between the runs, and $\sum|\mathrm{coefficients}|=nL$. The first factor is concentrated near the points $(m-\frac a2)/P$. The two peaks at which the second factor is of order $L$ ($m=0$ and $m=L+1$)
lie outside of $(0,1)$ at the distance $\frac a{2P}$, and they are not visible in $(0,1)$ if $na$ is large. At all other peaks the second factor is bounded, up to a term that contributes $O((a+\frac1n)\log L)$ to $\int_0^1|g|$.
So $\int_0^1|g|\le C(1+(a+\frac1n)\log L)$, and $\int_\delta^{1-\delta}|g|^2\le C_\delta n$, much less than the usual order $nL$. Now take $L_k=2^k$, $a_k=\alpha/k$, $n_k\approx k/\alpha^2$ for $k\le K$, put the blocks $g_k$ one after the
other, and let $f=\sum_k\pm n_k^{-1}e(R_k\tau)g_k(\tau)$. With $M=\sum_{k\le K}1/n_k\approx\alpha^2\log K$ the right-hand side of the inequality is at least $M/8$. For suitable signs
$\int_\delta^{1-\delta}|f|\le C_\delta\bigl(\sum_kn_k^{-2}n_k\bigr)^{1/2}=C_\delta M^{1/2}$, and the ends contribute at most $C(\delta+\alpha+\frac1{\log K})M$. Let $K\to\infty$ and then $\alpha,\delta\to0$.
```
