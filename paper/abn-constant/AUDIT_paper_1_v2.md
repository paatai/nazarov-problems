Curated by Paata Ivanisvili

# Paper audit 1 — paper/abn-constant/main.tex, Section 6 (new), abstract, introduction (problem N131)

Auditor 1 (hostile). Commit audited: a7c12aa6e, `main.tex` md5 `7e66beeb0cea82d342af5e05151f3e7d`. Audit finished: 29 December 2026, 17:31 PT; additions until 17:44 PT.
Not read: `audit_hostile_A.md`, `blind_reconstruction_A.md`, `AUDIT.md` of the target, and the report of auditor 2.

## Verdict: ACCEPT WITH FIXES (all fixes minor or cosmetic)

| Statement | Verdict |
|---|---|
| Theorem 6.1 (Akhtari–Vaaler) | quoted correctly (arXiv:1810.12413, Theorem 1.1 and Corollary 1.1 opened; proof redone, D1) |
| Corollary 6.2 | correct (D2) |
| Theorem 6.3, exponent 8 log 2 | correct, all steps and constants recomputed (D3) |
| π ≤ κ* ≤ 8 log 2 | correct (lower bound: Proposition 1.1) |
| Remark 6.4(a) | correct; one half-sentence to be made precise (issue 2) |
| Remark 6.4(b) | correct; the number 9 log 2 is not proved in the paper and not in the printed statement of [Na2]. I found a complete proof (D4) |
| Corollary 6.5(a), (b) | correct, also in the degenerate cases (D5) |
| Abstract, introduction, Section 5 (changed sentences) | claims agree with what is proved |
| Sheet N131, item "Two arbitrary sets" | correct (issue 5: one word) |

## Table: place – what was checked – result

| Place | What was checked | Result |
|---|---|---|
| Theorem 6.1 | hypotheses (complex c_n, some may vanish, integers m_n); description of the proof in [AV]; "with a worse constant" for Dobrowolski–Smyth (so in the introduction of [AV]) | ok |
| (6.1) | both inequalities; sign of log W; p ≠ 0, so ∫log\|p\| > -∞ | ok |
| crossover with Nazarov's lemma | 2^{1/m} = 16e/(πm) at m = 0.1541; difference negative on [0.155, 1] | ok |
| w < 10.6 | minimum 10.589 | ok |
| Reduction to \|E\| = 1/2, ξ = 0 | dilation (Lemma 2.2(a)), modulation: E, \|Σ\|, ρ unchanged | ok |
| Fourier coefficients of G_v | v^{-1/2} f̂(n/v); G_v ∈ L¹ | ok |
| (i) | \|F_v\| ≥ 1-\|E\|/v ≥ 1/2 | ok |
| (ii) | low frequencies: 2⌊vκ^{-2}⌋ ≤ 2(1+κ)κ^{-2} ≤ 4κ^{-2}; dv = \|n\|s^{-2}ds; ≤ κ\|s\|+1 integers of one sign; 1/(κ\|s\|) ≤ κ on Σ''; mean ≤ (1+κ)²\|Σ\| | ok |
| (iii) | dv/v = ds/\|s\|; K(s) = 0 for \|s\| < 1/(1+κ), K ≤ (1+2κ)/κ ≤ 3/κ | ok |
| (iv) | Markov: 1/(1+κ) + κ/(2(1+κ)) = 1-κ/(2(1+κ)) < 1; ρ = 0; Σ of measure 0; measurability in v by Tonelli | ok |
| (v) | N_v+1 terms ↔ N = N_v in (6.1); m ≥ 1/2; 2^{1/2}·2^{1/2} = 2; R_v ∈ L² (an L¹ function with square summable coefficients) | ok |
| (6.4) → (6.3) | 4N* = 4(1+κ)³\|Σ\| + 16κ^{-2}; \|Σ\| = 2T; x ≤ κ^{-1}e^{κx}; B(κ) = 48κ^{-3}2^{16/κ²} | ok |
| Choice of κ, C ≤ 2C'+3/2 | C' < ∞ gives γ < 1 | ok |
| Corollary 6.5 | f* ≤ Φ; set E with measure exactly a (non-atomic measure, f*(a) = 0 allowed); β > 4 log 2 ⇔ 8 log 2/β < 2; uniformity in s ≥ 1 | ok |
| Quoted constants 1/130, 66, 33 of [Na, Corollary 2.3] | agree with the sheets of N130 and N134 (original not reachable) | ok |
| Bibliography | [AV], [DoS] at Crossref: volumes, issues, pages | ok |
| Novelty | one web search; Jaming 2007 and later papers use unspecified constants | "we have not found this observation" is justified |

## Issues

**1. (minor) Remark 6.4(b): "one can take A = 9 log 2" has no proof and no exact reference.** The theorem of [Na2] is printed with an unspecified absolute constant (abstract: ‖p‖_{L^q(T)} ≤ e^{A(n-1)μ(T∖E)}‖p‖_{L^q(E)}, μ(E) ≥ 1/3, 0 ≤ q ≤ 2; for q = 2 it is quoted in the form of the remark by Borichev, Sodin and Weiss, arXiv:1701.03407, Theorem 10); the constant depends on the proof, which most readers cannot open. The claim is true: D4 below is a complete proof.
(I do not know whether the inductive step in [Na2] itself leaves the constant unchanged; the step in D4 does.) Either insert D4 as a proposition (text in LaTeX below, issue 1a; recommended), or say that the proof is omitted. Minimal replacement of the last sentence of the remark:

```latex
If one starts from \eqref{eq:turan}, one can take $A=9\log2=6.23\ldots$: we have $\frac{2\log2}{t(1-t)}\le9\log2$ for $\frac13\le t\le\frac23$, and the inductive step can be arranged in such a way that it does not change the constant. We do not use this and omit the details.
```

**2. (cosmetic) Remark 6.4(a), "best possible for m = 1".** This is true for the first inequality in (6.1). In the second one, which is used in the proof of Theorem 6.3, the factor 2^N is far from optimal for m = 1: Cauchy–Schwarz gives (N+1)^{1/2}. The last sentence of (a) can be replaced by a fact. In the proof with |E| = 1/2 one needs a bound |p̂(0)|² ≤ Ce^{Bn}∫_F|p|² for all p with n terms and all |F| ≥ 1/2; the extremal polynomials of Theorem 4.1 for s = π (consecutive frequencies, F a half circle) have maximum T_{n-1}(√2) ≥ ½(1+√2)^{n-1} for n odd; one of their coefficients is at least 1/n times this number, and after multiplication by a character it is p̂(0); so B ≥ 2 log(1+√2), and n ≈ 2T gives an exponent ≥ 4 log(1+√2) = 3.525… > π. Replace "The constant $2^{1/m}$ in … leads to $\pi$." by

```latex
The constant $2^{1/m}$ in the first inequality of \eqref{eq:turan} is best possible for $m=1$, as $f(t)=(1+e^{2\pi it})^N$ shows. For the second inequality and $m=\frac12$, which we use, we do not know the best constant. With $|E|=\frac12$ the method cannot give the exponent $\pi$: the extremal polynomials in Theorem~\ref{thm:TY} with $s=\pi$, for which $F$ is a half circle and the frequencies are consecutive, show that one cannot get less than $4\log(1+\sqrt2)=3.525\ldots$ in this way.
```

**3. (cosmetic) Text before Corollary 6.5: "improves the constants".** The exponents 66 and 33 are improved, not the factor 1/130: with the constants of the proof A_δ is astronomically large (δ = 1 needs κ ≤ 0.06, so B(κ) > 2^{4000}), and for small ab Nazarov's bound is better. Replace the first sentence by

```latex
Theorem~\ref{thm:general} also improves the exponents in Nazarov's theorem on the distribution of $|f|$ and $|\hat f|$ \cite[Corollary~2.3]{Na}; the factor $A_\delta^{-1}$ in the next statement is much smaller than his factor $\frac1{130}$, so the gain is for large $ab$.
```

**4. (cosmetic) Theorem 6.3 and the abstract** would gain from one clause that the bound is asymptotic, for the same reason. After Theorem 6.3 add:

```latex
The proof gives an explicit but very large constant $A_\delta$; so \eqref{eq:general} is better than Nazarov's bound $130e^{66|E||\Sigma|}$ only if $|E||\Sigma|$ is large.
```

**5. (cosmetic, sheet N131)** "Hence Φ and Ψ cannot decay like …" needs f ≠ 0. Replace "Hence $\Phi$ and $\Psi$ cannot decay" by

```latex
Hence, if $f\ne0$, then $\Phi$ and $\Psi$ cannot decay
```

**1a. (optional insert) Proposition with proof for Remark 6.4(b).** Place it at the end of Section 6, before the acknowledgments, with the sentence "Finally we prove the statement on $9\log2$ in Remark~\ref{rem:constant}(b)." in front of it; then it is Proposition 6.6 and all old numbers stay. In the text of issue 1 replace "that it does not change the constant. We do not use this and omit the details." by "that it does not change the constant, see Proposition~\ref{prop:largeF}. We do not use this." Complete text:

```latex
\begin{proposition}\label{prop:largeF}
Let $p$ be a trigonometric polynomial with $n$ terms, and let $F\subset\R/\Z$ be measurable with $|F|\ge\frac13$. Then
\[
\int_0^1|p|^2\le2^{9n(1-|F|)}\int_F|p|^2 .
\]
\end{proposition}

\begin{proof}
Let $A=9\log2$ and $m=|F|$. If $\frac13\le m\le\frac23$, then \eqref{eq:turan} with $N=n-1$ and $\frac1m\le2^{2/m}$ give $\int_0^1|p|^2\le\bigl(\sum|c_j|\bigr)^2\le2^{2n/m}\int_F|p|^2$, and $\frac{2\log2}m\le A(1-m)$. Let $m>\frac23$ and $\eps=1-m<\frac13$. We use induction on the difference $L$ of the largest and the smallest frequency of $p$. If $L=0$, then $|p|$ is constant, and $\frac1m\le e^{A\eps}$. Let $L\ge1$. We write $p(t)=P_0(2t)+e^{2\pi it}P_1(2t)$, where $P_0$ and $P_1$ have $n_0$ and $n_1$ terms, $n_0+n_1=n$ (if $P_j=0$, then $n_j=0$). For $P_0$ and $P_1$ the difference of the frequencies is at most $L/2$. Let $S_i$, $i=0,1,2$, be the set of all $u\in\R/\Z$ for which exactly $i$ of the two solutions $t$ of $2t=u$ lie in $F$, and $s_i=|S_i|$. Then $\eps=s_0+\frac12s_1$ and $|S_2|=1-s_0-s_1\ge1-2\eps\ge\frac13$. Let $x_j,z_j\ge0$, $x_j^2=\int_{S_1}|P_j|^2$, $z_j^2=\int_{S_2}|P_j|^2$ and $N_j=\int_0^1|P_j|^2$. The values of $p$ at the two solutions are $P_0(u)\pm\omega P_1(u)$ with $|\omega|=1$, so
\[
\int_F|p|^2=\int_{S_2}(|P_0|^2+|P_1|^2)\dd u+\frac12\int_{S_1}|P_0+\omega(u)P_1|^2\dd u\ge z_0^2+z_1^2+\tfrac12(x_0-x_1)^2=:\Delta .
\]
Let $a_j=e^{An_js_0}$ and $k_j=e^{An_js_1}$. By the induction hypothesis for the sets $S_2$ and $S_1\cup S_2$ (or by the first case) $N_j\le a_jk_jz_j^2$ and $N_j\le a_j(x_j^2+z_j^2)$; moreover $x_j^2+z_j^2\le N_j$. Let $\kappa=(k_0k_1)^{1/2}$. Since $a_0a_1\kappa=e^{An\eps}$ and $\int_0^1|p|^2=N_0+N_1$, we have to show that
\begin{equation}\label{eq:step}
N_0+N_1\le a_0a_1\kappa\,\Delta .
\end{equation}

\emph{A lemma.} \emph{If $K_j\ge1$ and $0\le x_j\le(K_j-1)^{1/2}z_j$ for $j=0,1$, then $\sum_j(x_j^2+z_j^2)\le(K_0K_1)^{1/2}\bigl(z_0^2+z_1^2+\frac12(x_0-x_1)^2\bigr)$.} Let $K=(K_0K_1)^{1/2}$ and, without loss of generality, $K_0=K\rho$, $K_1=K/\rho$ with $1\le\rho\le K$. Let $q$ be the right side minus the left side. If $K_0=1$, then $x_0=x_1=0$ and $q=0$. If $K_1=1<K_0$, then $x_1=0$, $z_0^2\ge x_0^2/(K^2-1)$ and $q\ge\frac{K(K-1)}{2(K+1)}x_0^2\ge0$. If $K_1>1$, then $z_j^2\ge x_j^2/(K_j-1)$ gives $q\ge\alpha x_0^2+\beta x_1^2-Kx_0x_1$ with $\alpha=\frac K2-1+\frac{K-1}{K\rho-1}$ and $\beta=\frac K2-1+\frac{\rho(K-1)}{K-\rho}=\frac K2+\frac{K(\rho-1)}{K-\rho}>0$, and
\[
\alpha\beta-\frac{K^2}4=\frac{K^2(K-1)(\rho-1)^2}{2(K\rho-1)(K-\rho)}\ge0 .
\]
So $q\ge0$.
```
```latex

\emph{Proof of \eqref{eq:step}.} Let $l_j=(k_j-1)^{1/2}z_j$, $u_j=(a_jk_j-1)^{1/2}z_j$ and $y_j=\min\{x_j,l_j\}$. Then $x_j\le u_j$ and $N_j\le a_j(y_j^2+z_j^2)$. If $|y_0-y_1|\le|x_0-x_1|$, then the lemma with $K_j=k_j$, applied to $y_j$ and $z_j$, gives \eqref{eq:step}. Otherwise we may assume that $y_0<y_1$. Then $x_0>y_0=l_0$. We use $N_0\le a_0k_0z_0^2=u_0^2+z_0^2$ and $N_1\le a_1(y_1^2+z_1^2)$. If $u_0\le y_1$, then $x_0\le u_0\le y_1\le x_1$, and the lemma with $K_0=a_0k_0$, $K_1=k_1$, applied to $u_0,y_1$ and $z_0,z_1$, gives $N_0+N_1\le a_1a_0^{1/2}\kappa\,\Delta$. Now let $l_0<y_1<u_0$. We show that
\[
\Theta:=a_0a_1\kappa(z_0^2+z_1^2)-a_0k_0z_0^2-a_1(y_1^2+z_1^2)\ge0 .
\]
For fixed $z_0$ and $y_1$ this is nondecreasing in $z_1$, so we may assume that $y_1=l_1$, and then $a_1(y_1^2+z_1^2)=a_1k_1z_1^2$. For fixed $z_1$ the number $\Theta$ is an affine function of $z_0^2$, and the condition $l_0<l_1<u_0$ means that $z_0^2$ lies between $l_1^2/(a_0k_0-1)$ and $l_1^2/(k_0-1)$. At the first end point $u_0=l_1$, and the lemma with $K_0=a_0k_0$, $K_1=k_1$ gives $a_0k_0z_0^2+k_1z_1^2\le a_0^{1/2}\kappa(z_0^2+z_1^2)$, hence $\Theta\ge0$. At the second end point $l_0=l_1$, and the lemma with $K_j=k_j$ gives $k_0z_0^2+k_1z_1^2\le\kappa(z_0^2+z_1^2)$, hence $\Theta\ge0$. If $k_0=1$, the second end point is $+\infty$, but then the coefficient $a_0(a_1\kappa-1)$ of $z_0^2$ in $\Theta$ is not negative.
\end{proof}
```
(The two code blocks form one text. Checked: the identity for αβ-K²/4 with a computer algebra system; inequality (step) by a random search with 8·10⁷ samples, `sidon_code_audit1/turan_large_sets_induction.py`, maximum of log(left/right) = -7·10⁻¹⁰.)

## Own derivations of the decisive steps

**D1. Akhtari–Vaaler.** Let P = Σ_{n=0}^N c_n z^{m_n}, m_0 = 0 (a monomial factor does not change M). Mahler: M(P') ≤ m_N M(P). So the polynomial Σ_{n≥1} (m_n/m_N)c_n z^{m_n} with N terms has measure ≤ M(P), and so has Σ_{n<N}(1-m_n/m_N)c_nz^{m_n} (reversed polynomial). Induction on N: (m_n/m_N)|c_n| ≤ C(N-1,n-1)M(P), (1-m_n/m_N)|c_n| ≤ C(N-1,n)M(P); the sum is |c_n| ≤ C(N,n)M(P). Zero coefficients do no harm (M of the zero polynomial is 0). ∎

**D2. Corollary 6.2.** W = Σ|c_n| ≤ 2^N M(f), so log W ≤ N log 2 + ∫_F log|f| + ∫_{F^c} log|f| ≤ N log 2 + ∫_F log|f| + (1-m) log W. The number ∫_F log|f| is finite. Divide by m; Jensen for the probability measure dt/m on F. ∎

**D3. Theorem 6.3.** Take |E| = 1/2, |Σ| = 2T, ξ = 0, v uniform on [1,1+κ]. The periodization G_v of f(v·) vanishes on F_v, |F_v| ≥ 1/2, and Ĝ_v(n) = v^{-1/2}f̂(n/v).
Frequencies: E_v#{n ≠ 0: n/v ∈ Σ, |n/v| > κ^{-2}} = κ^{-1}∫_{Σ''} Σ_{n/s∈[1,1+κ]} |n|s^{-2} ds ≤ κ^{-1}∫_{Σ''}(κ|s|+1)(1+κ)|s|^{-1} ds ≤ (1+κ)²|Σ|.
Remainder: E_v Σ_{n≠0, n/v∉Σ} v^{-1}|f̂(n/v)|² = ∫_{Σ^c}|f̂|²K ≤ (3/κ)ρ². So some v has N_v ≤ (1+κ)³|Σ| + 4κ^{-2} and ‖R_v‖² ≤ 12κ^{-2}ρ². On F_v: P_v = -R_v. By D2 with m ≥ 1/2: |f̂(0)| = v^{1/2}|P̂_v(0)| ≤ √2·2^{2N_v}(2∫_F|R_v|²)^{1/2}; squaring: |f̂(0)|² ≤ 4·2^{4N_v}·12κ^{-2}ρ².
The exponent is 4 log 2·(1+κ)³·2T = 8(1+κ)³ log 2·T. Integration over ξ ∈ Σ costs |Σ| ≤ κ^{-1}e^{2κT}. ∎
For |E| = α the same computation has m ≥ 1-α, N ≈ T/α: exponent 2 log 2/(α(1-α)), minimal at α = 1/2.

**D4. Remark 6.4(b).** (Base) (6.1) gives ∫|p|² ≤ 2^{2n/m}∫_F|p|², i.e. the claim with A for |F| = m iff A ≥ 2 log 2/(m(1-m)); the maximum over [1/3, 2/3] is 9 log 2. (Step) see issue 1a: splitting the frequencies into even and odd ones doubles the measure of the complement at most, the two parts have n_0+n_1 = n terms, and the two bounds combine to the geometric mean e^{A(n_0+n_1)(s_0+s_1/2)} without loss of a constant. This confirms A = 9 log 2.
Transfer to Theorem 6.3: with |E| = α ≤ 2/3 one has n ≈ T/α, 1-|F| ≤ α, so the exponent is A for every α, as the remark says; 9 log 2 > 8 log 2, so there is no gain. The number 24 for the original proof could not be checked.

**D5. Corollary 6.5.** (a) If f*(x) > y, then x < |{|f|>y}| ≤ |{Φ>y}|, so Φ(x) > y; hence f* ≤ Φ. |{|f| > f*(a)}| ≤ a ≤ |{|f| ≥ f*(a)}|, so there is E of measure exactly a between these sets, and ∫_{E^c}|f|² = ∫_a^∞(f*)². (With E = {|f| > Φ(a)}, whose measure can be less than a, this would fail; the paper is right to avoid it.)
(b) With Ba^p = B'b^{p'} = s: ab = s/β, both integrals are ≤ Ce^{-2s} for s ≥ 1, and (a) gives A_δ^{-1}e^{-(8 log 2+δ)s/β}‖f‖² ≤ 2Ce^{-2s}; if β > 4 log 2, choose δ < 2β-8 log 2 and let s → ∞. ∎

## Does Section 6 answer the question of the sheet?
No. The question is the optimal exponent for two general sets; the section proves π ≤ κ* ≤ 8 log 2, and it says so. The method is Nazarov's with one new input; the credit in the text is fair.

## What I did not check
The originals [Na] (remark on w, Corollary 2.3) and [Na2] (not reachable from my machine: the author's page and the web archive refuse automated requests); the old Sections 1–5 except for the changed sentences and the lemmas that Section 6 uses (Lemmas 2.1, 2.2, Proposition 1.1). (I compiled `main.tex`: 10 pages, no warnings.)

## Patches
The fixes 1–4 with the optional Proposition 6.6 are in `sidon_code_audit1/n131_fixes.diff`, fix 5 in `sidon_code_audit1/sheets_fixes.diff` (`patch -p1` in the root of the repository; tested with a dry run). The patched paper was compiled in a scratch directory (three runs): no errors, warnings, undefined references, overfull or underfull boxes; 11 pages, all old numbers unchanged.
