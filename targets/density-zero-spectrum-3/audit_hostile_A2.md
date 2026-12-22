Curated by Paata Ivanisvili

# Hostile audit A2: `targets/density-zero-spectrum-3/constructor_A2_v2.md` (N161, indicator functions)

Audited file: `constructor_A2_v2.md`, md5 6f2236ec843005b53e631b2275573eff (frozen, `MAIN_READY_A2.txt` of 06:07 PT). Started 22 December 2026, 05:58 PT,
with the first version of the file (md5 0138a118dde4b0fed2d68ec6967f732b); its Theorem 1 was trivial, as the author now says himself.
**FIRST VERSION** (22 December 2026, 06:30 PT); the final version replaces this line.

Read: the audited file; the sheet N161; `paper/density-zero-spectrum/main.tex`, Sections 1, 2, 4, 5; `constructor_A.md`, `audit_hostile_A.md`,
`audit_hostile_B.md`, `AUDIT.md`; Nazarov–Olevskii, arXiv:1701.09114. The files `blind_*` of the target were not opened. `NOTE_indicators.md` is not
part of the audited claims. No question of this file is a solution of N161 for indicator functions, and the file does not claim one.

## 1. Verdicts

**Overall: VALID WITH FIXES** (F1–F6, all minor). No theorem is wrong.

| Claim | Verdict |
|---|---|
| Theorem 1, version 2 (free frequencies, square summable pieces) | **VALID**, not trivial. It is a statement about *all large* frequencies, not about a single function; the text must say so (F1) |
| Theorem 2 (no additive correction of finite energy) | **VALID**. Its first step is a variant of a known proposition (F2) |
| Corollary 3 (Λ+Λ is 4W-separated) | **VALID**, but **equivalent to Theorem 1 of the paper** = item (1) of the sheet (F3) |
| Remarks 1–3 | correct; Remark 3 is known (F2) |
| Remark 4 (finitely many values) | correct after a completion of the hypotheses (F5) |
| Section 3 (consequence for constructions) | one phrase is not proved and wrong as written (F4) |

**Novelty.** Theorem 1: new as far as I can tell, elementary. Theorem 2: new as far as I can tell in this form; both of its ingredients are known. Corollary 3: not new.

## 2. Required fixes (all minor)

**F1 (what "free" means; header, title of Section 1, "What it means for the tree").** Theorem 1 excludes that *every* F_k is an indicator function. It says
nothing about one function F_λ. In fact every 1_S with |S| < ∞ is of the form F_λ: take λ_1 = 1, N = (n,0,0,…) and B̂_n(x) = F̂(x+n)1_{[−1/2,1/2)}(x), F = 1_S. Then
(b) holds and Σ‖B_n‖²_{H¹} ≤ (5/4)‖F‖₂². So "no scheme with these two features gives an indicator function" has to be read as: no scheme gives an
indicator function *for all admissible frequencies*. The exact consequence of Theorem 1 is: *for given pieces B_N, not all 0, with Σ‖B_N‖²_{H¹} < ∞ there are a finite
set 𝒩 ⊂ ℤ^{(∞)}∖{0} and K < ∞ such that F_λ is not an indicator function whenever (b) holds and |N·λ| ≥ K for all N ∈ 𝒩.* (Otherwise enumerate
ℤ^{(∞)}∖{0} = {N_1,N_2,…} and choose for every k a λ^{(k)} with (b), |N_i·λ^{(k)}| ≥ k for i ≤ k, and F_{λ^{(k)}} an indicator function; this contradicts Theorem 1.)
In particular, in a sequence as in Theorem 1 only finitely many F_k are indicator functions.

**F2 (credits).**
- Ph. Jaming, M. N. Kolountzakis, *Reconstruction of functions from their triple correlations*, New York J. Math. 9 (2003), 149–164 (arXiv:math/0207051). Two functions
  f, g ≥ 0 in L¹(ℝ) have the same triple correlation if and only if ĝ = e^{2πiφ}f̂ with φ(ξ+η) = φ(ξ)+φ(η) mod 1 for ξ, η, ξ+η ∈ {f̂ ≠ 0}. Their Lemma 2.1 (φ is affine on every
  component, with one common slope, and the constants respect the addition of the components) is Remark 3. Their Proposition 2.7 (if f = 1_E and g ≥ 0 is integrable
  with the same triple correlation, then g is an indicator function) is Step 1 of Theorem 2 up to the hypotheses: here g ≥ 0 is replaced by (2.1) for four points, which
  makes the proof shorter. They also ask whether a set of finite measure is determined up to translation by its triple correlation (Problem 2(b)); a set S with a
  non-linear α as in (2.1) would be a counterexample. This question is directly related to the indicator version of N161 and should be mentioned.
- Remark 1: the known fact is Theorem B.1 of J. Bourgain, H. Brezis, P. Mironescu, *Lifting in Sobolev spaces*, J. Anal. Math. 80 (2000), 37–86 (integer-valued functions in
  W^{s,p}, sp ≥ 1, are constant; for s = 1/2, p = 2 they refer to Hardt, Kinderlehrer and Lin).
- Steps 2 and 3 (for indicator functions the L¹ norm of a difference is the square of the L² norm; subdivision of the parameter) are the mechanism of
  Steps 2 and 3 in the proof of Theorem 1 of `paper/density-zero-spectrum`. The text should say this.
- (2.1) says that α is a Freiman homomorphism of order 2. Use this name.

**F3 (Corollary 3; header, title of the corollary, `MAIN_READY_A2.txt`).** "With a weaker hypothesis" is only formally true. *Corollary 3 follows from Theorem 1 of the
paper.* Let |S| > 0, Q and λ(x) be as in the proof of Corollary 3, λ_0 = λ(0), r(x) = x − λ(x). As Q = −Q, x + (−x) = 0 + 0 is a relation in Q, so λ(x)+λ(−x) = 2λ_0
and r(x)+r(−x) = −2λ_0. Hence ρ(x) = r(x)+λ_0 is odd, and ρ(x), ρ(−x) ∈ [λ_0−W, λ_0+W] gives |ρ(x)| ≤ W′ := W−|λ_0|. So Q ⊂ Λ′+[−W′,W′] with
Λ′ = Λ−λ_0 ∋ 0, and Λ′∪(Λ′+Λ′) = Λ′+Λ′ is 4W-separated. (W′ > 0, since Q is open.) Conversely, in the only non-trivial case Λ∩[−W,W] ≠ ∅ (otherwise |S| = F̂(0) = 0)
the hypothesis of the paper says exactly: 0 ∈ Λ and Λ+Λ is 4W-separated; for λ_0 ∈ Λ∩[−W,W] the points λ_0 and 2λ_0 have distance ≤ W, so λ_0 = 0.
What is really better here is the proof (half a page, no compact group) and the generality of Theorem 2.

**F4 (Section 3).** "… must create near-coincidences … with offsets λ+λ′−λ″ that are not bounded" is not a consequence of Theorem 2. For components in
Λ+[−W,W], a relation x+y = x′+y′ in Q has an offset |λ(x)+λ(y)−λ(x′)−λ(y′)| ≤ 4W. What is unbounded is x−α(x). Replace by: "By Corollary 3, for every V > 0 and every Λ_0 with
spec 1_S ⊂ Λ_0+[−V,V] there are two distinct elements of Λ_0+Λ_0 at distance at most 4V. By Theorem 2, for every α ≠ id as in (2.1) the deviation x−α(x) has infinite
energy (2.2); in particular it is unbounded." (The same phrase stands in Section 2 of `NOTE_indicators.md`.)

**F5 (Remark 4).** For functions with values in D the point 0 need not lie in {F̂ ≠ 0} (∫F = 0 is possible), and F_s^l for l ≥ 3 needs a word. Complete version:
*Let F ∈ L²(ℝ) have values in a finite set D ∋ 0, |D| = m ≥ 2, Q_0 = {F̂ ≠ 0}∪{0}, α: Q_0 → ℝ measurable, α(0) = 0, and Σ_{i≤m}α(x_i) = Σ_{i≤m}α(x_i′) whenever x_i, x_i′ ∈ Q_0 and
Σx_i = Σx_i′. If ∫|x−α||F̂|² < ∞, then α(x) = x a.e. on {F̂ ≠ 0}.* Proof: let α_m be the common value of these sums on the m-fold sum set of Q_0. Let (F^l)_s have the
transform e^{isα_m}(F^l)^ (F is bounded and vanishes off a set of finite measure, so F^l ∈ L²). By induction F_s·(F^{l−1})_s = (F^l)_s for l ≤ m, so F_s^l = (F^l)_s and P(F_s) = 0 for
P(z) = Π_{d∈D}(z−d). In Step 2 the two norms are now comparable with constants that depend on D, so v(s) ≤ C_D n v(s/n), and Step 3 is unchanged.

**F6 (small).** Corollary 3: add that α is constant on each of the disjoint intervals λ+[−W,W], hence measurable. Theorem 1: say that (b) also restricts the
set {N : B_N ≠ 0} (it holds, for instance, for |N_j| ≤ A_j and lacunary λ), and that it is used only for the convergence in L² with tails that are small uniformly in k.

## 3. Verification

### 3.1 Theorem 1

- *Convergence.* ‖B‖²_{H¹} = (1/2π)∫(1+x²)|B̂|²dx. For 1-separated points sup_xΣ_N(1+(x−x_N)²)^{−1} ≤ 4Σ_{n≥0}(1+n²)^{−1}. So the constant C does not depend on k, and the tails are small
  uniformly in k. Correct.
- *The equation.* ‖F_k²−(F_k^𝒩)²‖₁ ≤ ε(𝒩)(‖F_k‖₂+‖F_k^𝒩‖₂), bounded uniformly in k. The remaining finite sum has terms ∫gB_NB_{N′}e^{i((N+N′−M)·λ^{(k)})t}dt with gB_NB_{N′} ∈ L¹; the
  Riemann–Lebesgue lemma applies because N+N′−M is a fixed element ≠ 0. The order of the limits (k → ∞, then 𝒩 → ℤ^{(∞)}) is right.
- *Conclusion.* Σ_M|B_M(t)|² < ∞ for a.e. t. For these t the M-th Fourier coefficient of Φ(t,·)² is the absolutely convergent sum Σ_{N+N′=M}B_N(t)B_{N′}(t). There are countably many M, so Φ² = Φ a.e.
  The series of Φ converges in L²(𝕋^∞;H¹(ℝ)), so Φ(·,ω) ∈ H¹(ℝ) for a.e. ω; it is continuous, has values in {0,1} everywhere, and tends to 0. So Φ = 0. Correct.
- *Not trivial.* With square summability the F_k may be discontinuous and unbounded (for instance B_N = c_Nψ).
- *Consistency with Nazarov–Olevskii.* Their functions are indicator functions for all sufficiently fast growing (k_n), and their pieces do not depend on
  the frequencies. The theorem says that Σ‖B_N‖²_{H¹} = ∞ or that (b) fails; the bandwidth of the n-th block is of order 2ⁿ. No contradiction.
- *The tree.* That all sizes are fixed before the frequencies and that the pieces are absolutely summable is confirmed by `audit_hostile_B.md`, Section 2, items 2, 4, 5. That the function
  of the tree is not an indicator function is trivial: it is continuous.

### 3.2 Theorem 2

- *Definition.* 1_S ∈ L¹∩L², F̂ is continuous, Q is open, Q = −Q, 0 ∈ Q. α(0) = 0 is a harmless normalization (replace α by α−α(0)). Measurability of α is needed for (2.2) and has to be assumed (additive
  functions of Hamel type satisfy (2.1)).
- *Step 1.* The formula (F_s²)^ = (1/2π)F̂_s*F̂_s holds for F_s ∈ L² and every z. The value α(y)+α(z−y) is independent of y by (2.1), also for z ∉ Q; this is where four points are needed and not only the
  relation α(x+y) = α(x)+α(y) on Q. F_s² ∈ L¹ and F_s ∈ L² have the same transform, so they are equal a.e. Correct.
- *Step 2.* (F(·+s))^(x) = e^{isx}F̂(x), so G_s = F_{−s}(·+s). For {0,1}-valued f, g: |f−g| = |f−g|². Correct.
- *Step 3.* min(4,u²) ≤ 2|u|; dominated convergence with the majorant 2|β||F̂|²; v(s) ≤ |s|·v(s/n)/(|s|/n) → 0. e^{iβ} = e^{i√2β} = 1 implies β = 0. Correct.
- *Another way to see it.* By (2.2), ∫v(r)r^{−2}dr < ∞, so for a.e. t the function s ↦ G_s(t) lies in H^{1/2}_loc(ℝ); it is {0,1}-valued, hence constant by Theorem B.1 of Bourgain, Brezis and Mironescu.
- *When does it say something?* If every α with (2.1) is linear (for instance if ℝ∖Q is a null set), it only says 1_S ∉ H^{1/2}. The content lies in spectra with an additive block structure. No indicator function
  with a non-linear α is known to me; see F2.

### 3.3 Corollary 3 and the remarks

The proof is correct: distinct elements of Λ differ by more than 4W, λ(x) is unique, sums differ by at most 4W, |x−α(x)| ≤ 2W. Comparison with the sheet: F3. Remark 2: v is
continuous, v(s_0) > 0 and v(nr) ≤ n v(r) give v(r) ≥ c|r|; correct (for α ≠ id). Remark 3: correct, α is measurable, so Jensen's equation gives an affine function.

## 4. Literature

Searches of 22 December 2026: arXiv (17 queries: indicator functions and spectrum, Freiman homomorphisms, homometric sets, covariogram, integer-valued Sobolev functions, annihilating pairs, works of A. Olevskii and
S. Kislyakov), OpenAlex (works citing the source), zbMATH, Crossref, DataCite, one further preprint archive, web. Found: the two references of F2. Nothing on free frequencies for indicator
functions, and nothing equivalent to Theorem 2. T. Keleti and M. N. Kolountzakis (Online J. Anal. Comb. 1 (2006)) still call Problem 2(b) of Jaming and Kolountzakis open.

## 5. Wording that I accept for the sheet

(Notation of the sheet: F̂(ξ) = ∫F(t)e^{−itξ}dt. New references: [JKo] Jaming–Kolountzakis, [BBM] Bourgain–Brezis–Mironescu.)

```latex
\subsection*{Indicator functions: two restrictions}
The following results do not decide whether $1_S$ can have a spectrum of uniform density zero.

\smallskip\noindent\textbf{(a) Additive corrections of the frequencies.} \emph{Let $0<|S|<\infty$ and $U=\{\xi:\widehat{1_S}(\xi)\ne0\}$. Let $\alpha:U\to\R$ be
measurable, $\alpha(0)=0$, and
$\alpha(\xi_1)+\alpha(\xi_2)=\alpha(\xi_3)+\alpha(\xi_4)$ whenever $\xi_i\in U$ and $\xi_1+\xi_2=\xi_3+\xi_4$. If
$\int_U|\xi-\alpha(\xi)|\,|\widehat{1_S}(\xi)|^2\,d\xi<\infty$, then $\alpha(\xi)=\xi$ for almost every $\xi\in U$.}

\noindent\emph{Proof.} Let $F_s$ and $G_s$, $s\in\R$, have the transforms $e^{is\alpha}\widehat{1_S}$ and $e^{is(\xi-\alpha)}\widehat{1_S}$. In
$\widehat{F_s^2}(\zeta)=\frac1{2\pi}\int\widehat F_s(\xi)\widehat F_s(\zeta-\xi)\,d\xi$ the phase $\alpha(\xi)+\alpha(\zeta-\xi)$ does not depend on $\xi$, and it is $\alpha(\zeta)$ if
$\zeta\in U$. Since $1_S^2=1_S$, we get $\widehat{F_s^2}=\widehat F_s$, so $F_s$ is an indicator function. So is $G_s(t)=F_{-s}(t+s)$. Hence
$v(s-r):=\|G_s-G_r\|_2^2=\|G_s-G_r\|_1$, and $v(s)\le n\,v(s/n)$ by the triangle inequality. Since $|e^{iu}-1|^2\le\min(4,u^2)\le2|u|$, the integrability condition and dominated convergence give
$v(r)/r\to0$ as $r\to0$. So $v(s)=0$ for all $s$, and $\alpha(\xi)=\xi$ almost everywhere.~$\square$

\noindent For $\alpha=0$ this is the known fact that $1_S\notin H^{1/2}(\R)$ \cite[Theorem~B.1]{BBM}. It contains (1) below: we may assume $0\in\Lambda$, and $\alpha(\xi)$ is the point of $\Lambda$ with
$|\xi-\alpha(\xi)|\le W$. (The separation of $\Lambda+\Lambda$ is all that is used.) That $F_s$ is an indicator function is a variant of \cite[Proposition~2.7]{JKo}: $F_s$ and $1_S$ have the same triple
correlation. Whether two sets of finite measure with the same triple correlation are translates of each other seems to be open \cite[Problem~2]{JKo}.

\smallskip\noindent\textbf{(b) Free frequencies.} For finitely supported $n\in\Z^\N$ and $\lambda\in\R^\N$ let $n\cdot\lambda=\sum_jn_j\lambda_j$. \emph{Let $f_n\in H^1(\R)$ be functions, not all $0$, with
$\sum_n\|f_n\|_{H^1}^2<\infty$. Let $\lambda^{(k)}\in\R^\N$ be such that $|n\cdot\lambda^{(k)}|\to\infty$ as $k\to\infty$ for every $n\ne0$, and such that for every $k$ the numbers
$n\cdot\lambda^{(k)}$ with $f_n\ne0$ have mutual distances at least $1$. Then the series $F_k(t)=\sum_nf_n(t)e^{i(n\cdot\lambda^{(k)})t}$ converge in $L^2(\R)$, and only finitely many $F_k$ are indicator functions.}

\noindent\emph{Proof.} The separation gives $\|\sum_nf_ne^{i(n\cdot\lambda^{(k)})t}\|_2^2\le C\sum_n\|f_n\|_{H^1}^2$, uniformly in $k$. Suppose that $F_k^2=F_k$ for infinitely many $k$. Test this with
$g(t)e^{-i(m\cdot\lambda^{(k)})t}$, $g\in C_c(\R)$, and let $k\to\infty$. By the Riemann--Lebesgue lemma $f_m=\sum_{n+n'=m}f_nf_{n'}$ for all $m$. So
$\Phi(t,\theta)=\sum_nf_n(t)e^{in\cdot\theta}$ satisfies $\Phi^2=\Phi$ on $\R\times\mathbb T^\N$. For almost every $\theta$ the function $\Phi(\cdot,\theta)$ is in $H^1(\R)$. So it is
continuous, tends to $0$ and has only the values $0$ and $1$; hence $\Phi=0$ and all $f_n=0$.~$\square$

\noindent So a construction with pieces of bounded bandwidth, in which the frequencies may be taken arbitrarily large after all other choices, does not give indicator functions. (In the proof of the theorem above the
pieces are even absolutely summable, and $F$ is continuous.) This says nothing about a single indicator function: every $1_S$ is a sum $\sum_{m\in\Z}f_m(t)e^{imt}$ with $\sum_m\|f_m\|_{H^1}^2<\infty$.
```

## 6. Optional remarks (mine; not needed)

1. *H^{1/2} in Theorem 1.* H¹ is used for the convergence and for Φ(·,ω) ∈ H¹. If the supports of the functions B̂_N(·−N·λ^{(k)}) are disjoint for every k (up to null sets), then Σ_N∫(1+|x|)|B̂_N(x)|²dx < ∞ is enough, since then
   Φ(·,ω) ∈ H^{1/2}(ℝ) for a.e. ω and a {0,1}-valued function in H^{1/2} is constant. This is the exact analogue of (2.2).
2. *Finitely many values.* The version in F5 improves Corollary 5.4 of the paper: for |D| = m it is enough that distinct elements of the m-fold sum set of Λ∪{0} differ by more than 2mW.
