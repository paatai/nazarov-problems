# Paper audit 1: `paper/turan-constant/`, "On the sharp constant in Turán's lemma for exponential sums"

Auditor: paper auditor 1 (independent; no other paper audit was read). Date: 2026-12-06.

Audited: `main.tex` (662 lines), `main.pdf` (14 pages), `code/` (five scripts with outputs), `STATUS.md`. Verification record:
`targets/turan-constant/AUDIT.md`. Sources: `data/pdf/P004*` (page images of Nazarov's note, pp. 117–119);
`data/pdf/arch_paper.tex` (the 1992 preprint version of [Na2]); the Geijsel report (CWI repository, item 7106) and Friedland's
preprint (arXiv:2606.24823), both downloaded to `/tmp`. All scratch work was done in `/tmp/audit1`.

## 1. Summary

The paper takes up Nazarov's parenthetical remark ([Na1], p. 119 of the Russian original) that the exact constant in his
inequality (*) "is unknown even for two intervals". For `p ∈ E_n` (n real frequencies) and intervals `J ⊂ I` with
`|I| = r|J|`, it studies the following quantities:

- `M_n(r)`, the largest possible ratio `sup_I|p| / sup_J|p|`;
- `A_n = sup_r M_n(r)^{1/(n−1)}/r`, the best constant in (1.1) for n terms;
- `A_∞ = limsup_n A_n`.

Results:

1. **n = 2.** Proposition 1.1 gives the exact ratio for every frequency gap: `M_2(r) = 2r − 1` and `A_2 = 2`.
2. **Small spread.** Theorem A and Corollary A1: if `Λ|I| ≤ κ(n−1)`, the constant is
   `A(κ) = 4exp{κ(8.7 + (2/π)log(1 + 1/(4κ)))}`, which tends to 4.
3. **Fixed ratio.** Theorem A′: in the same regime the fixed-r growth rate is `ρ(r)`.
4. **Near the polynomial limit.** Theorem B: the polynomial value `T_{n−1}(2r−1)` is the exact local extremal value. The
   second-order deficit is `γ_n(x)σ²`, and Remark 5.1 shows the remainder is `O(σ⁴)`.
5. **One far frequency.** Proposition 6.1, Example 6.2 and Corollary 6.3 treat a cluster plus one far frequency.
6. **The polynomial value is exceeded.** Proposition H: for every n ≥ 3 the polynomial value is exceeded for r close to 1,
   and `M_3(r) − 1 ≥ 1.19 (r−1)^{2/3}`. Certified examples are given for n = 3, 4, 5.
7. **Open questions.** Four are stated. The main one, whether `A_∞ = 4`, is not claimed to be solved.

**Assessment.** I found no mathematical error. I checked every proof line by line, including:

- the writer's new `O(σ⁴)` argument in Remark 5.1;
- all numerical constants and ranges (the Proposition H range `h ≤ 0.0065 < h_1 = 0.0065276…`);
- the certification method for Table 1.

The scripts reproduce their stored outputs byte for byte, and my own independent evaluation agrees with Table 1. The
Russian quotation and its location are exact. The build, PDF metadata, author line and writing rule are in order.

The required revisions concern the account of what was already known:

1. **Missing classical credit.** The paper gives the classical range as `4 ≤ A_∞ ≤ 4e`. It credits the (n−1)-exponent
   power-sum inequality only to Nazarov's statement [Na2, (1.2)]. Yet the page it cites, [Ge, p. 1], records Dancs (1958)
   (exponent n−1) and Makai (1959) / de Bruijn (1960) (the best possible constant). So `A_∞ ≤ 2e` is classical.
2. **The ratios r ≤ 2 are classical.** The sharp Makai–de Bruijn constant gives
   `sup_I|p| ≤ e(4|I|/|J|)^{n−1} sup_J|p|` whenever `|I| ≤ 2|J|`, for all real frequencies (proof in R2 below). So the
   conjectured constant 4 is classical for ratios at most 2, and the question `A_∞ = 4` concerns only `|I| > 2|J|`. The
   sentences in §1.3 and §8 that describe the open regime are therefore inaccurate.
3. **An uncited preprint.** A recent, closely related preprint (R. Zhang, arXiv:2607.10501) proves, for arbitrary real
   frequencies, an extrapolation bound on the Chebyshev scale. It implies `limsup_n M_n(r)^{1/(n−1)} ≤ ρ(r)^4` for every r.

None of this affects the correctness of Theorems A, A′, B and Proposition H. As far as I can tell it does not affect their
novelty either. It does change how the paper must describe the known bounds and the open problem.

## 2. FINAL VERDICT: **PASS WITH MINOR REVISIONS**

## 3. Required changes

### R1. Credit the classical (n−1)-exponent and sharp forms of Turán's first main theorem; correct the classical range

[Ge, p. 1] states Satz VII with the factor `(n/(2e(m+n)))^n`, cited by the paper. It then continues (checked on the page
image; the words are verbatim, the formulas are transcribed into plain text):

> "In 1958 I. Dancs [2] proved that the factor (n/(2e(m+n)))^n in (1.1) may be replaced by (1/2e)(n/(2e(m+n)))^{n−1}. In
> 1959 E. Makai [3] and in 1960 N.G. de Bruijn [4] found independently the best possible value for this constant, viz.
> {Σ_{j=0}^{n−1} 2^j binom(m+j, j)}^{−1}."

With the choices of Appendix A, Dancs's form gives `|p(x_0)| ≤ 2e(2er)^{n−1} sup_J|p|`. Hence `A_n ≤ (2e)^{n/(n−1)}` and
`A_∞ ≤ 2e`, which is classical. The current text says only that Satz VII "has the exponent n instead of n−1". It derives
`A_∞ ≤ 2e` only from Nazarov's form (A.1), and labels `4 ≤ A_∞ ≤ 4e` the classical range. Required edits:

(a) **(1.4)** (lines 96–98). Replace `4\le A_\infty\le4e` by `4\le A_\infty\le2e`, and add after the display: "where
$A_\infty\le2e$ comes from the forms of Tur\'an's first main theorem with the exponent $n-1$ recalled next."

(b) **Line 100.** Replace the first four sentences ("Nazarov \cite[(1.2)]{Na2} states … uniformly in $r$
(Appendix~\ref{app:turan}).") by:

> Tur\'an's first main theorem \cite[Satz~VII]{Tu1} bounds $|S_0|$, where $S_k=\sum_jb_jz_j^k$ and $|z_j|\ge1$, by
> $\max_{m<k\le m+n}|S_k|$ times the factor $(2e(m+n)/n)^n$. Dancs \cite{Da} replaced this factor by
> $2e\,(2e(m+n)/n)^{n-1}$, and Makai \cite{Ma} and de Bruijn \cite{dB} found independently the best possible factor
> $\sum_{j=0}^{n-1}2^j\binom{m+j}{j}$; see \cite[p.~1]{Ge}. Nazarov \cite[(1.2)]{Na2} states the inequality in the
> form~\eqref{eq:powersums}. With the exponent $n-1$ each of these forms gives $A_\infty\le2e$: Dancs's form gives
> $A_n\le(2e)^{n/(n-1)}$, and \eqref{eq:powersums} gives $A_n\le2e\,n^{1/(n-1)}$. We include the short derivation in
> Appendix~\ref{app:turan}, since we did not find this consequence for~\eqref{eq:turan} stated explicitly.

In the same paragraph, replace "We are not aware of any improvement of~\eqref{eq:range} or of $A_\infty\le2e$." by "We are
not aware of any improvement of $A_\infty\le2e$."

(c) **Appendix A.** After the Satz VII paragraph, before "We did not check the page numbers…", insert:

> Dancs \cite{Da} (see \cite[p.~1]{Ge}) replaced the factor $(n/(2e(m+n)))^n$ in Satz~VII by
> $\frac1{2e}(n/(2e(m+n)))^{n-1}$. With the same choices this gives $|p(x_0)|\le2e(2er)^{n-1}\sup_J|p|$, so
> $A_n\le(2e)^{n/(n-1)}$ and again $A_\infty\le2e$. The best possible factor, found by Makai \cite{Ma} and de Bruijn
> \cite{dB}, is $\{\sum_{j=0}^{n-1}2^j\binom{m+j}{j}\}^{-1}$.

Also retitle Appendix A, for example "Turán's first main theorem and the bounds 4e and 2e".

(d) **Remark 4.2** (line 328). Replace "As $5.431<2e$, in this regime Theorem~A also improves the bound
$A_n\le2e\,n^{1/(n-1)}$ of Appendix~\ref{app:turan}, for every $n$." by:

> As $5.431<2e$, in this regime Theorem~A improves the classical bound $A_\infty\le2e$. For moderate $n$ the sharp constant
> of Makai and de Bruijn gives smaller values; for instance it gives $A_{10}<4.35$ and $A_{200}<5.35$.

The current sentence is literally true about (A.1), but it suggests that Theorem A beats the classical bounds for every n.
I computed what the Makai–de Bruijn factor gives, `sup_r M_n(r)^{1/(n−1)}/r`, in exact integer arithmetic. It increases to
`2(n−1)/((n−1)!)^{1/(n−1)}` as `r → ∞`. That limit is 4.3403 for n = 10, 5.3400 for n = 200 and 5.4309 for n = 5000;
it reaches 5.431 only for n of order 5000.

(e) **Bibliography** (data from [Ge, p. 20]; please check against the journal):

```latex
\bibitem[Da]{Da} I.~Dancs, \emph{On an extremal problem}, Acta Math. Acad. Sci. Hungar. \textbf{9} (1958), 309--313.
\bibitem[dB]{dB} N.~G.~de Bruijn, \emph{On Tur\'an's first main theorem}, Acta Math. Acad. Sci. Hungar. \textbf{11} (1960), 213--216.
\bibitem[Ma]{Ma} E.~Makai, \emph{The first main theorem of P.~Tur\'an}, Acta Math. Acad. Sci. Hungar. \textbf{10} (1959), 405--411.
```

### R2. State the classical consequence for |I| ≤ 2|J| and restate the open regime

**Claim.** For every `p ∈ E_n`, `n ≥ 2`, and all intervals `J ⊂ I` with `|I| ≤ 2|J|`,
`sup_I|p| ≤ e(4|I|/|J|)^{n−1} sup_J|p|`. That is, `M_n(r) ≤ e(4r)^{n−1}` for `1 ≤ r ≤ 2`.

**Proof** (to be added to Appendix A):

> Let $1\le r\le2$, keep the choices above, and put $K=n-1$ and $s=m+1$. Then $1\le s\le\lceil K(r-1)\rceil\le K$ and
> $s<K(r-1)+1$. By the Makai--de Bruijn bound and $\sum_{j=0}^{K}\binom{m+j}{j}=\binom{K+s}{K}$,
> \[
> |p(x_0)|\le\sum_{j=0}^{K}2^j\binom{m+j}{j}\sup_J|p|\le2^K\binom{K+s}{K}\sup_J|p| .
> \]
> Moreover $\binom{K+s}{K}\le(1+\frac sK)^K(1+\frac Ks)^s$ and $(1+\frac sK)^K<(r+\frac1K)^K\le e\,r^K$. Since
> $x\mapsto(1+K/x)^x$ is increasing and $s\le K$, also $(1+\frac Ks)^s\le2^K$. Hence $|p(x_0)|\le e\,(4r)^{n-1}\sup_J|p|$.
> For every fixed $r>1$ the same computation gives
> $\limsup_{n}M_n(r)^{1/(n-1)}\le2r^r/(r-1)^{r-1}$. This is less than $4r$ for $r<2$ and less than $2er$ for all $r$, and
> $2(r/(r-1))^{r-1}$ increases to $2e$ as $r\to\infty$.

I checked each step. I also checked in exact integer arithmetic, for all n ≤ 60 and n ∈ {80, 100, 150, 200, 300}, that
`Σ_{j<n} 2^j binom(k+j, j) ≤ (4(1 + k/(n−1)))^{n−1}` at every breakpoint `r_k = 1 + k/(n−1)`, k = 0, …, n−2. So the factor
e can apparently be dropped, but the clean proof gives e.

Required text changes:

- **§1.2**, after the text of R1(b), add: "The sharp form also gives the conjectured constant for ratios at most $2$: if
  $|I|\le2|J|$, then $\sup_I|p|\le e\,(4|I|/|J|)^{n-1}\sup_J|p|$ for every $p\in\cE_n$ (Appendix~\ref{app:turan}). Thus
  the question whether $A_\infty=4$ concerns only ratios $|I|/|J|>2$."
- **§1.3, line 171.** Replace "For $\Lambda(p)|I|\ge\kappa(n-1)$ we know nothing better than the bounds derived from
  Tur\'an's inequality" by "For $\Lambda(p)|I|\ge\kappa(n-1)$ and $|I|>2|J|$ we know nothing better than the bounds
  derived from Tur\'an's first main theorem (Appendix~\ref{app:turan})".
- **§8, line 582.**
  - Replace "The open regime is $\Lambda(p)|I|\ge\kappa(n-1)$ with $\kappa>0$ fixed; there the best known bounds are
    $A_n\le4e$ and $A_n\le2e\,n^{1/(n-1)}$ (Appendix~\ref{app:turan})." by "The open regime is
    $\Lambda(p)|I|\ge\kappa(n-1)$ with $\kappa>0$ fixed and $|I|>2|J|$; there the best known bounds are those of
    Appendix~\ref{app:turan}, which give $A_\infty\le2e$."
  - Replace "Between these two ranges we know nothing better than Tur\'an's bounds." by "Between these two ranges, and for
    $|I|>2|J|$, we know nothing better than the bounds of Appendix~\ref{app:turan}."
- **Question 8.1.** Add: "By Appendix~\ref{app:turan} the inequality holds, with $e$ in place of $e^{o(n)}$, uniformly for
  $1\le r\le2$; so it suffices to consider $r\ge2$."
- **Question 8.2.** Note that for `r ≤ 2` the answer is positive by Appendix A, or restrict the question to `r > 2`.

### R3. Cite and compare the 2026 extrapolation preprint

Zhang, *Optimal extrapolation bounds for sparse Fourier sums*, arXiv:2607.10501 (v1 July 2026; v2 October 2026), studies
`g(t) = Σ_{j≤k} v_j e^{iλ_j t}` with arbitrary real `λ_j`. Its Theorem 1.1 (v2) states
`|g(x)| ≲ k e^{4k·arcosh x} ‖g‖_{L²[−1,1]}` for `x ≥ 1`. Version 1 had `k² e^{3√2 k·arcosh x}`. It also states the matching
Chebyshev lower bound (Proposition 4.3 of v2), proved with the confluent sums `T_{k−1}((e^{iεt}−1)/(iε))`; these are the
paper's Lemma 2.1. In its outer-regime argument it records the Makai–de Bruijn constant.

Since `‖g‖_{L²[−1,1]} ≤ √2 sup_{[−1,1]}|g|`, and `arcosh(2r−1) = log ρ(r)`, it follows that `M_n(r) ≤ C n ρ(r)^{4n}`.
Hence `limsup_n M_n(r)^{1/(n−1)} ≤ ρ(r)^4` for every r ≥ 1, for all frequency configurations. This rate tends to 1 as
`r → 1`, whereas every bound in Appendix A has rate at least 2. It is better than the classical rate
`2r^r/(r−1)^{r−1}` only for r very close to 1 (about `r < 1.008`), and it does not improve `A_∞ ≤ 2e`. It is directly
comparable with Theorem A′, where the exponent 4 becomes the sharp exponent 1 in the polynomial-like regime.

Required edits:

- **§1.4**, after the sentence on Borwein–Erdélyi, add:

  > For arbitrary real frequencies, a recent preprint of Zhang \cite{Zh} proves $|p(x)|\le Cn\,e^{4n\,\mathrm{arcosh}\,x}
  > \|p\|_{L^2[-1,1]}$ for $x\ge1$. This gives $M_n(r)\le C'n\,\rho(r)^{4n}$ and
  > $\limsup_nM_n(r)^{1/(n-1)}\le\rho(r)^4$ for every $r\ge1$, a growth rate that tends to $1$ as $r\to1$. It does not
  > improve $A_\infty\le2e$. In the regime of Theorem~A$'$ the exponent $4$ can be replaced by $1$.

- **Line 171** (after R2): add "(for $r$ very close to $1$ the growth rate of \cite{Zh} is better)".
- **Bibliography:**
  `\bibitem[Zh]{Zh} R.~Zhang, \emph{Optimal extrapolation bounds for sparse Fourier sums}, preprint, arXiv:2607.10501 (2026).`

## 4. Optional suggestions

- **O1 (§1.1, line 79).** "So the remark says that the optimal constant in~\eqref{eq:turan} is unknown" → "We read the
  remark as saying that the optimal constant in~\eqref{eq:turan} is unknown". The remark concerns (*), where complex
  frequencies are allowed; "even for two intervals" restricts E, not the frequencies.
- **O2.** I checked the [Na2] numbering against the 1992 preprint version of [Na2] in the project, not against the journal
  version: §1.1, (1.2), Lemma 1.3, Theorem 1.5 with 316, Case 1 with 154 and Cartan's lemma. If the journal version can be
  consulted, confirm it.
- **O3 (Proposition 6.1).** The cluster condition `|Ω−λ_c||J| ≥ (2n−1)π + δ|J|` can be weakened to
  `≥ 2(n−1)π + δ|J|`; the proof only uses `|Ω−λ| ≥ 2(n−1)π/|J|`. Adjust Corollary 6.3, §8 and Question 8.2 accordingly, or
  explain the choice.
- **O4 (line 169).** "if the distance $\omega$ from the far frequency $\Omega$ to every frequency of the cluster satisfies
  $\omega|J|\ge2(n-1)\pi$" → "if $|\Omega-\lambda|\,|J|\ge2(n-1)\pi$ for every active frequency $\lambda$ of the cluster".
  ω denotes `|Ω − λ_c|` later.
- **O5 (Example 6.2, last sentence).** κ already denotes the spread parameter: write "for any fixed $\beta<B+1$".
- **O6 (Appendix A, Satz VII).** Geijsel states Satz VII for integers `m ≥ −1`; the case `m = −1` is trivial. Writing
  "m ≥ 0" is harmless, but "as quoted" suggests a verbatim quotation.
- **O7 ([Ge]).** The title page spells the author "J.M. Geysel"; the repository record has "Geijsel, J.M.". Consider adding
  "(Geysel on the title page)".
- **O8 (build).** From a clean directory, the second pdflatex pass still leaves the hyperref outline warning ("Rerun to get
  outlines right"). The third pass is clean. Load `bookmark`, or say "three passes" in `STATUS.md`.
- **O9 (related work).** Possible further citations:
  - Chen–Price, *Estimating the frequency of a clustered signal* (ICALP 2019, arXiv:1904.13043), Lemma 8.5 and
    Remark 8.6: the edge-growth question that [Zh] answers.
  - G. Kós, *Two Turán type inequalities*, Acta Math. Hungar. 119 (2008), 219–226.
  - The sharp Remez inequality for trigonometric polynomials: Tikhonov–Yuditskii, arXiv:1809.09726 (Constr. Approx. 2020),
    and Erdélyi, arXiv:1809.07466. The periodic, integer-frequency analogue of the two-set question is solved there.
  - Nazarov's complete Turán lemma on the circle (2000).
- **O10 (Theorem A′ discussion).** With R2 in place, the fixed-r rates can be compared:
  - polynomial-like regime: `ρ(r)` (Theorem A′);
  - all frequencies: `≤ min{ρ(r)^4, 2r^r/(r−1)^{r−1}}` ([Zh], Makai–de Bruijn).

  A natural sharpened form of Question 8.1 is whether `limsup_n M_n(r)^{1/(n−1)} = ρ(r)` for every r.

## 5. Record of checks

### 5.1 Mathematics

Every proof was read line by line. Items marked "certified" were also re-run (§5.4).

- **Proposition 1.1 (n = 2).** The reduction to `q = Re(ξp) = R cos(Λt/2 − φ)` is correct. So is the bound via
  `d(v) = dist(v, π/2 + πZ)`: `w ≥ ω`, `d ≤ min{w + c, π/2}`, and `F` is nonincreasing. Equality for
  `sin(Λ(t − a)/2)` holds when the intervals share an endpoint. Monotonicity of `g_r`, `g_r(0+) = 2r − 1`, the strict
  inequality, `M_2(r) = 2r − 1` and `A_2 = 2` are all correct.
- **Lemmas 2.1–2.3.**
  - Chebyshev's inequality: the signs of the Lagrange basis at the extremal nodes and `Σ|ℓ_j(x)| = T_m(x)` are correct.
  - Polynomial limits: `|u_ε − t| ≤ εt²/2`, `|u_ε| ≤ |t|`, and `ρ(r)/r ↑ 4` are correct.
  - Langer (a), the strip count `n − 1 + ΛΔ/(2π)`, matches [Na2, Lemma 1.3].
  - Langer (b), the bound `π(n−1)`: the Rolle induction on real exponential sums is correct.
  - The Hadamard form with `E_1` is valid in the genus-0 case as well.
- **Theorem A and Corollary A1.**
  - Reductions: monotone in n, and the right-hand side is nondecreasing in n.
  - Near/far split at `W = L/(2θ)`; `N ≤ n − 1 + ΛW/π`.
  - Lemma 4.1 (Stieltjes integration by parts) and (4.4) are correct. Also
    `osc_I log|R| ≤ θ²W²Σ_W/(1−θ) ≤ θ²(n−1)/(1−θ) + θΛL/(π(1−θ))`.
  - Vertical-argument bound: the increments of `e^{βz}`, Q and R and Lemma 2.3(b) give
    `2y|Re β| ≤ π(n−1+N) + Σ_W y²`, hence `|Re β| ≤ (π(n−1+N)Σ_W)^{1/2}`. AM–GM then gives (4.5).
  - Window zeros: `|y − z_j| ≥ d_j/2`, `min{1+2r, 1+2L/d_j}`, and the order-statistic bound `d_(i) ≥ π(i−n+1)/Λ`.
    The charging scheme is correct.
  - The integral bound `M log(1 + b/M) + b log(1 + M/b) ≤ b(1 + log(1 + 1/(4θ)))` holds with `M/b = 1/(4θ)`.
  - Constants: `3√π + 1 = 6.317 < 6.32 ≤ 6.4`; `(log 4 + 3)/π + 3/(2√π) = 2.2425 < 2.25 ≤ 2.3`; `6.4 + 2.3 = 8.7`.
  - θ ranges over (0, 1/2]. Remark 4.3 covers θ ∈ (1/2, 1] by Turán's lemma (`6.4θ ≥ 1`). Remark 4.2:
    `A(0.105) < 4e` and 5.431 with θ = 0.00555 (certified).
- **Theorem A′.** The choice `s = max{1, 1/2 + r/(ρ−1)}` gives the factor `≤ ρ(r)` for `d_j ≥ sℓ`, and Q₁ is bounded by
  `ρ(r)^{N_1}`. The constant `c(r, θ)` is assembled correctly from (4.4), (4.5) and (Q′). With `θ = √κ` the error tends
  to 0. The reduction to exactly n active frequencies is legitimate because the bound is monotone in the number of terms
  at fixed `ΛL ≤ κ(n−1)`. The lower bound comes from Lemma 2.1.
- **Theorem B(a).**
  - Step 1: the divided-difference basis is entire (Hermite–Genocchi) and triangular with respect to the exponentials;
    `G(0)` is invertible (a row-rescaled Vandermonde matrix); the weights are analytic; `w_j(0; ·) = ℓ_j`.
  - Step 2: in `L_λ = D^n + (σ²/2)D^{n−2} + Σ_{k≥3} a_k D^{n−k}` (using `Σλ = 0`), `|a_k| ≤ 2^nσ^k`. `R_P` satisfies
    `D^nR_P = −D^{n−2}P`. The residual is `O(σ³‖P‖)`; Grönwall on the convex set U then gives (5.6).
  - Step 3: `δ′ = O(σ²)`, then (5.7), with `δ_j = R_{ℓ_j} − L[R_{ℓ_j}]` real.
  - Step 4: `p_{n−1} = 2^{n−2}` and `p_{n−2} = 0`. `t^{n+1} − L[t^{n+1}] = ω(t)(t + c)` with `c = Σy_j = 0`; with
    `ω = 2^{1−m}(t²−1)U_{m−1}` this gives `g = −t(t²−1)U_{n−2}/(n(n+1)) = −2γ_n`. The sign rule for `|α + z|` gives (5.9).
  - Step 5: `F − T` vanishes at the nodes, with `(F−T)′ = O(σ²)`. Near interior nodes `|F| ≤ 1 + O(σ⁴)` (the quadratic
    `−αu² + Cσ²|u|`). At the endpoints `F ≤ 1` using `T′(1) = m²`. The imaginary part is `O(σ³)`, so
    `sup_J|f_λ| ≤ 1 + O(σ⁴)`. The lower bound is correct.
- **Remark 5.1 (the new `O(σ⁴)` proof): correct.**
  - For real x and real λ, conjugation maps `E_λ` onto `E_{−λ}` and fixes the real nodes. By uniqueness of the
    reproducing weights, `w_j(−λ; x) = conj(w_j(λ; x))`; this extends to all small λ by continuity, since the weights
    are analytic through coincidences.
  - `S(λ; x) = Σ|w_j|` is real-analytic near `{0} × K`, because `w_j(0; x) = ℓ_j(x) ≠ 0` for x > 1. It is even in λ, so
    the Taylor expansion has no cubic term.
  - The quadratic term `−γ_nσ²` agrees with (5.9). The remainder is `O(σ⁴)` uniformly on compact K.
  - The same argument gives `f_{−λ} = conj(f_λ)` on R, so `Re f_λ(x) = T − γ_nσ² + O(σ⁴)`.
  - The numerics in `check_theorem_B.txt` (ratio `(T−S)/(γ_nσ²)` within 4·10⁻⁴; σ⁴ coefficient nearly constant) are
    consistent.
- **Theorem B(b).** The normalization `σ ↦ σ|J|/2` and the symmetry `t ↦ −t` are correct. On `[1+η, x_0]`, (5.9) with
  `γ_n > 0` gives `S ≤ T(x) ≤ T(x_0)`. On `(1, 1+η]` continuity gives `S < T(x_0)`. Fewer active frequencies are handled
  by `T_{k−1} ≤ T_{n−1}`.
- **Proposition 6.1.** The kernel `K = χ_1 * … * χ_{n′}` with `a_k = π/ξ_k ≤ 1/(n−1)` has support in J, and `K̂` vanishes
  at `±ξ_k`, which gives (i). Parts (ii) and (iii) follow. The corrected cluster form (`(2n−1)π + δ|J|`) is valid; see O3.
- **Example 6.2.** `0.4Ω = 3π` and `2.4Ω = 18π`, so `|p(1−u)|² − (1−c)² ≤ u(−2 + 4c + 2c²Ω²)` and
  `−2 + 0.16 + 1.7765 = −0.0635 < −0.063`. Then `sup_J|p| = 0.96` and
  `1.44 = 1.4·0.96 + 2.4·0.04 > 1.384`. The ε-perturbation in `E_3` is correct.
- **Corollary 6.3.** Correct: `2B + 1 ≤ 3B`, with Corollary A1 applied to q.
- **Proposition H and Lemma 7.1.**
  - `|p_h|² = a² + (2a/3)cos(Ωu) + 1/9`. In the case `u ≥ G/s`, `a(2+h) = −2/3 + G + 4h/3 + h²`.
  - In the case `h ≤ u < G/s`, the identity `1 − |p_h|² = (4/9 + 2δ/3)(1 − cos ϑ) − 2δ − δ²` holds. The sufficient
    condition `1 − cos ϑ ≥ 9δ/2` holds: `ϑ < 15/(4s) < 5.681`; Jordan's inequality covers `ϑ ≤ π`; and
    `1 − cos 5.681 > 0.175 > 0.0526` covers `ϑ > π` (monotone in h).
  - (a): `T_2(1+h) = 1 + 4h + 2h²`; `4h^{1/3} + 2h^{4/3} = 0.74895 < 0.75` at h = 0.0065, and `h_1 = 0.0065276…`.
  - (b): `m√(2h) < 0.1415`, `cosh x − 1 ≤ (x²/2)cosh x`, `1.0101`, and `(0.75/1.0101)³ = 0.4093 > 0.16`.
  - `(3/4)·2^{2/3} = 1.1906 ≥ 1.19`.
- **§7.2 certification method.** Rigorous. The Lipschitz bound `Lip = Σk|a_k| + Λ|b| ≥ sup_J|q′|` uses `|u_ε| ≤ |t| ≤ 1`
  and `|u_ε′| = 1`. With N cells of half-width 1/N, the cushion `Lip/N ≤ 10⁻⁴` bounds `sup_J|q|` rigorously. The lower
  bound `|q(x_0)|` and the rational `T_{n−1}(x_0)` are evaluated in ball arithmetic from exact decimal inputs. The
  floating-point search plays no role in the verification. `Λ|J| = 11.38 < 4π` (r = 1.06) and `44.52 ≥ 4π` (r = 1.015)
  are correct.
- **§8.** The implications stated (a positive answer to Q8.3 gives `A_∞ ≤ 4`, hence `= 4`; Q8.1 implies Q8.2;
  `E_{m+1} ⊂ Z_m(Λ)` by Lemma 2.3) are correct. R2 changes the description of the open regime.
- **Appendix A.** The derivation is correct: `t_{m+1} = β`, `t_{m+n} ≥ α`, `S_k = p(t_k)`,
  `m + n − 1 < (n−1)r`, `m + n < nr`. Both consequences of (A.1) and of Satz VII are correct, but the account is
  incomplete (R1, R2).
- **Verification record.** The paper agrees with `targets/turan-constant/AUDIT.md`: Proposition 6.1 is stated in its
  corrected form, the Proposition H range is `h ≤ 0.0065`, and the Turán remark for θ ∈ (1/2, 1] is included.

### 5.2 Quotation, location, Turán forms, citations

- **Quotation.** The Russian quotation in §1.1 matches the page image `data/pdf/P004_pg-3.png` (p. 119 of the Russian
  original) verbatim, including the inequality (*). It is the sentence that introduces (*). The English translation is
  accurate.
- **p. 117.** Havin's first question states Turán's lemma with `(4e|I|/|J|)^{n−1}`.
- **p. 118.** The constant 315 is announced. [Na2, Theorem 1.5] has 316 (checked in the preprint version).
- **[Na1].** Zap. Nauchn. Sem. POMI 201 (1992), 117–123. The English translation is J. Math. Sci. 78 (1996), no. 2,
  195–198. Note that `catalog/papers/P004.md` gives an incorrect translation page range; the paper is right.
- **[Na2].** Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5 (1994), no. 4, 663–717. Its (1.2) gives
  both forms of (A.1), and §1.1 indicates the 4e derivation (checked in the preprint version).
- **[Ge].** The title page reads "Z.W. 1968-013, July 1968". The Satz VII quotation on p. 1 is correct (apart from O6).
  The same page contains the Dancs / Makai / de Bruijn statements (R1).
- **[Fr].** arXiv:2606.24823 (June 2026). The quoted sentence "No sharpness is claimed for the absolute constant in the
  algebraic base." is verbatim.
- **[BE], [La], [Le], [Tu1], [Tu2], [Iv].** Bibliographic data are correct. [Tu2] is cited only via "see also". [Iv]
  matches the title of `paper/abn-constant/main.tex` and uses the required author form.
- **Known range.** It is not `4 ≤ A_∞ ≤ 4e` but `4 ≤ A_∞ ≤ 2e` (Dancs 1958). Moreover `A = 4` holds classically for
  `|I| ≤ 2|J|` (R2).

### 5.3 Novelty

I used web searches, arXiv queries, citation-database queries and the citing works of Nazarov's 1996 and 2000 Turán-lemma
papers. Search terms included: the sharp constant in Turán's lemma; two intervals; exponential sums with real frequencies;
the confluent/Chebyshev extremal; Remez-type inequalities for exponential sums; Turán–Nazarov constants.

- I found no work determining or improving `A_∞` or `A_n`, and none proving an analogue of Theorem A, A′, B or
  Proposition H.
- Closely related works not cited: Dancs, Makai and de Bruijn (R1); Zhang 2026 (R3); and, optionally, Chen–Price, Kós,
  and the sharp trigonometric Remez inequalities (O9).
- Friedland 2026 explicitly makes no sharpness claim. Brudnyi–Yomdin and the other Turán–Nazarov literature use
  unspecified absolute constants.
- The novelty claim "as far as we can tell" is reasonable once R1–R3 are made.

### 5.4 Build, code, metadata, writing rule

- **Build.** `main.tex` was copied to `/tmp/audit1/build` and compiled with pdflatex from a clean directory.
  - All three passes exit 0.
  - After pass 3 the log has no errors, warnings, overfull or underfull boxes, or undefined references. After pass 2
    only the outline-rerun warning remains (O8).
  - The output has 14 pages and its text is identical to the repository `main.pdf` (`pdftotext` comparison).
- **PDF metadata (repository and rebuilt).**
  - Title: "On the sharp constant in Turán's lemma for exponential sums".
  - Author: "Curated by Paata Ivanisvili".
  - Creator and Producer: empty. There is no XMP stream; the only extra key is the standard pdfTeX banner.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` renders without capitalization on the title page
  and in the running heads. There is no address, e-mail or affiliation.
- **Code.** Re-run from copies in `/tmp/audit1/code`, single core.
  - `certify_counterexamples.py` (6.5 s), `check_constants.py` and `check_prop_H.py` reproduce their stored `.txt` outputs
    byte for byte.
  - Independent spot check (`/tmp/audit1/spot_check.py`: my own mpmath evaluation, dense grid with local refinement) of
    all eight rows of Table 1: `sup_J|q| ≈ 1.0000005 … 1.0000072` (row r = 1.025: 1.089238), below the certified upper
    bounds. `|q(x_0)|` agrees with the certified lower bounds to 6–7 digits. The ratios are 1.0410, 1.0176, 1.0140,
    1.0079, 1.1005, 1.0058, 1.1350 and 1.0697, all at least the table values.
  - The Makai–de Bruijn computations behind R1(d) and R2 are in `/tmp/audit1/mdb_check.py` (exact integers).
- **Writing rule.** All files in `paper/turan-constant/` (`main.tex`, `STATUS.md`, `code/*`) and the PDF text were
  scanned case-insensitively for technology-company, AI-lab and product names and e-mail domains. The only occurrence is
  the required acknowledgment line, which is the single line of the Acknowledgments section, placed just before the
  bibliography, with the exact required wording. The software named in §7.2 (open-source ball-arithmetic and
  multiprecision libraries) is not a company product.

## Re-review

**Date:** 2026-12-06.

**Scope.**
- I re-read the revised `main.tex` (726 lines), `main.pdf` (16 pages), `REVISIONS.md` and the changed scripts in `code/`.
- I compared the revision sentence by sentence with the version I audited (commit 864bbac).
- I did not read the other paper audit.
- Scratch files for this re-review are in `/tmp/audit1_rr`. The scratch directory of the first review has since been
  cleared.

### Final verdict: **PASS**

All three required items are resolved. The new proofs in Appendix A are correct, and every changed passage is accurate.
No new error was introduced. The suggestions at the end are optional.

### R1 (Dancs, Makai and de Bruijn; classical range): resolved

- **(a)** (1.4) now reads `4·2^{−1/(n−1)} ≤ A_n ≤ c_n < 2e` (n ≥ 2) and `4 ≤ A_∞ ≤ 2e`, with
  `c_n = 2^{n/(n−1)}(n−1)/((n−1)!)^{1/(n−1)}`. This is stronger than what I asked for.
- **(b)** §1.2 now credits Satz VII, Dancs's factor, and the sharp factor `P_{m,n}` of Makai and de Bruijn, displayed as
  (1.3), with the right attributions and the reference [Ge, p. 1]. The old "4 ≤ A_∞ ≤ 4e" is gone, and the paragraph ends
  "We are not aware of any improvement of A_∞ ≤ 2e."
- **(c)** Appendix A is retitled and divided into subsections. Satz VII is now stated for m ≥ −1, as in [Ge], and the
  appendix says that the Dancs and Makai–de Bruijn statements are quoted from [Ge, p. 1].
- **(d)** Remark 4.2 no longer suggests that Theorem A beats the classical bound for every n. Its new wording (Theorem A
  improves `A_∞ ≤ 2e`, and improves `A_n ≤ c_n` only when `c_n > 5.431`, that is, only for n ≥ 4308) is correct.
- **(e)** The bibliography entries [Da], [Ma] and [dB] agree with their DOI records in volume, issue, year and pages.

New derivations, checked line by line:
- **Discretization (A.2).**
  - The bounds `m+1 ≤ ⌈(n−1)(r−1)⌉` and `m+n−1 < (n−1)r` are correct.
  - The choice of m is optimal among equally spaced nodes. If `t_k = x_0 − kδ` and `t_{m+1}, …, t_{m+n} ∈ J`, then
    `(m+1)δ ≥ x_0−β` and `(m+n)δ ≤ x_0−β+|J|`. These are compatible only if `m+1 ≥ (n−1)(x_0−β)/|J|`.
- **(A.3) and `c_n < 2e`.**
  - `P_{m,n} ≤ (2^n−1)·binom(m+n−1, n−1)`, with `binom(m+n−1, n−1) ≤ (m+n−1)^{n−1}/(n−1)!`.
  - Then `M_n(r)^{1/(n−1)}/r < c_n`.
  - Stirling's lower bound gives `c_n ≤ 2e·(4/(2π(n−1)))^{1/(2(n−1))} < 2e`.
- **Numerical values** (independent computation with 50 significant digits):
  - `c_2 = c_3 = 4`, `c_10 = 4.68780` and `c_100 = 5.29970`.
  - `c_4307 = 5.4309990 < 5.431 < c_4308 = 5.4310002`, and `c_n` is nondecreasing for 2 ≤ n ≤ 5000.
  - `A(0.0303) = 5.43478 < 2e < A(0.0304) = 5.43997`, and `A(0.105) = 10.8181 < 4e`.
- **`A_3 = 2√2`.**
  - For `1+(k−1)/2 < r ≤ 1+k/2` we have `m(r) = k−1` and `P_{k−1,3} = 2k²+4k+1 = T_2(k+1)`.
  - Since `r > (k+1)/2`, `M_3(r)^{1/2}/r < 2√(2(k+1)²−1)/(k+1) < 2√2`.
  - Lemma 2.2 gives `A_3 ≥ 4·2^{−1/2} = 2√2` and `M_3(1+k/2) ≥ T_2(k+1)`.
  - So `A_3 = 2√2` and `M_3(1+k/2) = T_2(k+1)` are correct. The identities `P_{m,2} = 2m+3` and
    `P_{m,3} = T_2(m+2)` are correct as polynomial identities.
- **Dancs's form** gives `2e(2er)^{n−1}` because `m+n < nr`. This is correct.

### R2 (the bound `e(4r)^{n−1}` for |I| ≤ 2|J|): resolved; the new proof checked in full

The proof in Appendix A, "Ratios at most 2", is correct. Each step:
- `s = m+1` satisfies `1 ≤ s ≤ ⌈K(r−1)⌉ ≤ K` (since r ≤ 2) and `s < K(r−1)+1`.
- Since `2^j ≤ 2^K` and by the hockey-stick identity `Σ_{j=0}^{K} binom(m+j, j) = binom(m+K+1, K) = binom(K+s, K)`, we get
  `P_{m,n} ≤ 2^K binom(K+s, K)`.
- `binom(K+s, K) ≤ (1+s/K)^K (1+K/s)^s` is the standard bound `binom(a+b, a) ≤ (a+b)^{a+b}/(a^a b^b)`.
- `(1+s/K)^K < (r+1/K)^K = r^K(1+1/(rK))^K ≤ e^{1/r} r^K ≤ e r^K`.
- `x ↦ x log(1+K/x)` has derivative `log(1+K/x) − K/(x+K) > 0`. So `(1+K/s)^s ≤ 2^K` for `s ≤ K`.
- The points `x_0 ∈ J` and the case r = 1 are trivial.

The fixed-ratio bound (A.4) is also correct:
- Since `s < s_*` and both factors are monotone, `M_n(r) ≤ 2^K (r+1/K)^K (1+K/s_*)^{s_*}`. Taking the (n−1)-th root gives
  `2r^r/(r−1)^{r−1}` in the limit.
- `2(1+1/a)^a` (a = r−1) is increasing in a > 0, equals 4 at a = 1 and tends to 2e. So the bound is below 4r for r < 2
  and below 2er for every r.
- The chain proving `ρ(r) < 2r^r/(r−1)^{r−1}` uses `(1+√x)² ≤ 2(1+x)`, then `log(1+u) > u/(1+u)` (strict), then
  `1+y ≤ e^y`. Each step is correct, and the endpoints agree with `ρ(r)/r = (1+√(1−1/r))²`.

The text changes are in place:
- (1.5) and the sentence after it;
- "By (1.5), the new information concerns ratios |I|/|J| > 2" before Theorem A;
- the last paragraph of §1.3;
- the paragraph after Question 8.1, where the open regime is now `Λ(p)|I| ≥ κ(n−1)`, κ > 0 fixed, r > 2;
- the sentence after Question 8.2.

The paper says that for r ≤ 2 the constant 4 *suffices*, not that it is sharp. That is the right wording, since for
r ≤ 2 the polynomial lower bound is only `ρ(r)/r < 3`.

### R3 (Zhang, arXiv:2607.10501): resolved

I re-read the current version (v2, updated 2026-10-13; the arXiv record lists no later version). The paper's sentence
matches its Theorem 1.1:
- `|g(x)| ≲ k e^{4k·arcosh x} ‖g‖_{L²[−1,1]}` for x ≥ 1;
- k terms with arbitrary real frequencies;
- the exponent is optimal up to a constant factor, by Chebyshev polynomials (Proposition 4.3).

The consequences the paper states are correct:
- `M_n(r) ≤ C′n ρ(r)^{4n}`, via `‖g‖_{L²} ≤ √2 sup_J|g|` and `arcosh(2r−1) = log ρ(r)`;
- the rate tends to 1 as r → 1;
- this rate is better than `2r^r/(r−1)^{r−1}` only for r < 1.00865 (computed crossover), which the paper calls "r very
  close to 1";
- it does not improve `A_∞ ≤ 2e`.

The bibliography entry has the correct author, title and number.

### Novelty restatements

- **Theorem A and Corollary A1 are new only for r > 2: accurate.**
  - For r ≤ 2 the paper says that (1.5) "for large n, is stronger than Theorem A and Corollary A1". That is true, and if
    anything cautious.
  - Theorem A's bound is never below `(4r)^{n−1}`.
  - The sharp classical bound `P_{m(r),n}` is at most `(4r)^{n−1}` for every 1 < r ≤ 2, in my exact-integer checks for
    n ≤ 60 and n ∈ {80, 100, 150, 200, 300} (§3, R2).
  - So for |I| ≤ 2|J| Theorem A does not improve the classical bound for any n in that range.
- **Theorem A′ is new for every r > 1: accurate.**
  - The only fixed-ratio bounds known for arbitrary real frequencies are `2r^r/(r−1)^{r−1}` (proved in Appendix A to
    exceed ρ(r)) and `ρ(r)^4 > ρ(r)`.
  - So the value ρ(r) in the polynomial-like regime does not follow from either.
- **Proposition 1.1 does not follow from the classical results: accurate.**
  - By the optimality of the discretization noted above, the sharp factor `P_{m,2} = 2m+3` gives exactly
    `M_2(r) ≤ 2⌈r⌉−1`.
  - This equals 2r−1 only at integer r, and `sup_r (2⌈r⌉−1)/r = 3` (approached as r ↓ 1) gives only `A_2 ≤ 3`.
  - The identity `M_2(r) = 2r−1` at non-integer r, the value `A_2 = 2` and the exact ratio `g_r(Λ|J|/4)` for each gap do
    not follow.
  - The paper credits the integer case to (1.3) with Lemma 2.2 and claims no novelty for Proposition 1.1, which it calls
    elementary. That is a fair statement.

### Other changed passages

- **Abstract.** The new sentence (Makai–de Bruijn: a constant below 2e for every n, `2√2` for n = 3, `e(4|I|/|J|)^{n−1}`
  for |I| ≤ 2|J|) and the restated open question are correct.
- **§1.3.**
  - `A(κ) < 2e` for κ ≤ 0.0303 is correct, since A is increasing.
  - The 5.431 comparison and "for each fixed n ≤ 4307 … below 5.431" are correct.
  - The values 8 and `3+2√2 < 5.83` after Theorem A′ are correct.
- **Proposition 6.1, Corollary 6.3, Example 6.2 and Question 8.2.**
  - The weakened cluster condition `2(n−1)π + δ|J|` matches the proof: `|Ω−λ| ≥ |Ω−λ_c| − δ ≥ 2(n−1)π/|J|`.
  - The §8 range and the upper limit in Question 8.2 were changed consistently.
  - Example 6.2 now uses τ, and "already for n = 3" is right, since the example lies in `E_3`.
- **§7.2 and Tables 1–2.**
  - The two new rows match the script.
  - `certify_counterexamples.py` certifies ratios ≥ 1.035960 (n = 3) and ≥ 1.080125 (n = 4) at r = 1.025.
  - My own floating-point evaluation on 4·10⁶ points of J gives `sup_J|q| ≈ 0.9999997` and `1.0000030`, and ratios
    1.03606 and 1.08023, consistent with the certified bounds.
  - The remark on where Proposition 6.1 applies is still correct, and so is "exceeded by less than 14%".
- **§8.**
  - The sharpened fixed-ratio question and the bound `min{ρ(r)^4, 2r^r/(r−1)^{r−1}}` are correct.
  - The remark after Question 8.4 (for n = 3 the identity holds at r ∈ {3/2, 2, 5/2, …}) follows from Appendix A.
- **Citations and wording.**
  - [TY] is described correctly, and its data agree with the DOI record.
  - The [Ge] spelling note and the wording "We read the remark as saying" are fine.

### Build, code, metadata, writing rule

- **Build.**
  - Fresh build of `main.tex` in an empty directory under `/tmp`, run on 2 cores.
  - After the second pdflatex pass the log has no warnings, no overfull or underfull boxes and no undefined references.
    A third pass leaves the `.aux` file unchanged.
  - 16 pages; the text is identical to the repository PDF.
- **Metadata.** `pdfinfo` on both PDFs: Title as in the paper, Author "Curated by Paata Ivanisvili", Creator and Producer
  empty. The author block has no address or e-mail.
- **Scripts.** `check_constants.py` (all checks certified) and `certify_counterexamples.py` (10 examples, 7.4 s)
  reproduce their stored outputs byte for byte.
- **Writing rule.** `main.tex`, the PDF text, `REVISIONS.md`, `STATUS.md` and `code/*` contain no company, AI-lab or
  product names other than the single acknowledgment line.

### Optional suggestions (not required)

- **P1 (§1.2, line 98).** "Turán's lemma is a consequence of his first main theorem on power sums \cite[Satz~VII]{Tu1}"
  sits uneasily with Appendix A, which notes that Satz VII as quoted (exponent n) does not give (1.1) uniformly in r.
  Suggested wording: "Tur\'an's lemma is a consequence of his first main theorem on power sums \cite[Satz~VII]{Tu1}, in
  the form with the exponent $n-1$ recalled in~\eqref{eq:powersums}."
- **P2 ([Zh]).** Cite "arXiv:2607.10501v2". The constant 4 is from v2; v1 had `k² e^{3√2 k·arcosh x}`.
- **P3 (line 185).** Replace `\mathrm{arcosh}` by the operator `\arccosh` defined at line 35 and used in §7.
- **P4 (Remark 4.2).** The threshold n ≥ 4308 is correct for `c_n`, but conservative for what (A.3) actually gives.
  - As r → ∞ the bound (A.3) tends to `2(n−1)/((n−1)!)^{1/(n−1)} = 2^{−1/(n−1)} c_n`.
  - This limit is 4.3403 for n = 10 and 5.3400 for n = 200, and it first exceeds 5.431 at n = 5064.
  - In my exact checks (n = 3, 5, 10, 20, 50, 100, 200, 1000, 5000) the supremum over r is this limit.
  - A parenthetical remark would suffice.
- **P5 (novelty paragraph).** One could note that for n = 3 and r ∈ {3/2, 2, 5/2, …} the conclusion of Theorem B(b)
  holds for all p, by Appendix A. This does not affect the novelty of Theorem B.
