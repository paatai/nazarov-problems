# Paper audit 1 — continuous-factorization (N215)

- Paper: `paper/continuous-factorization/main.tex` / `main.pdf`, "The factorization formula for continuum Brownian
  polymers in the sub-ballistic range", 11 pp., commit 57eda8f.
- md5 checked at the start (2026-12-08 18:31 UTC) and again at the end (18:57 UTC); both times:
  - `main.tex` 2c03e970d891d62d7341e9194fe47bae (matches the stated value)
  - `main.pdf` 8129ee876d58cbf1fd9d84e5ec7d17d2 (matches the stated value)
- Independent of paper audit 2 (`AUDIT_paper_2.md` not read; no coordination).
- Scratch: `paper/continuous-factorization/code_audit1/` (`first_order_rerun_out.txt`, `first_order_diff.txt`,
  `pdf_compare.txt`). Builds and downloaded third-party sources are in `/tmp` only.
- Status: COMPLETE

Line numbers below refer to `main.tex` at md5 2c03e970… (line 1 = first line of the file). Result numbers are those of the
compiled paper (checked against a fresh `.aux`).

## Verdict: PASS WITH FIXES

All three main results hold as stated, with the stated constants: Theorem 1.1 (tilted factorization), Theorem 1.2 (the
HKLN formula with θ(σ), and the sub-ballistic part (b)) and Proposition 1.3 (ballistic rays). I re-derived every lemma,
proposition and remark line by line, including all eight items flagged in `STATUS.md`. The fresh build reproduces the
committed PDF exactly once the dates and ID are masked. The script reproduces its committed output byte for byte. The
author line and the writing rule are respected.

There are five required fixes. None of them affects a theorem.

1. Credit for the sub-ballistic range. The published version of [CNN22] asserts the full sub-ballistic range in
   Remark B.2, and its introduction says Theorem B.1 "shows" it. The displayed bound only gives |y−x| = o((t−s)^{3/4}).
   The abstract and "What is new" should claim a *proof* of the sub-ballistic statement, and §1.5 should say why the
   assertion is not already a result.
2. Problem 7.3 is misleading. Beyond L², the L¹ form with two overlapping infinite factors requires
   ⟨Z^t_{0,0}Z^{0,t}_0⟩ → 1. The cited preprint [Sh26, Thm 1.5] shows that this fails in the Poisson model.
3. In §1.3, the second listed "use of white noise" is worded so that it does survive time correlations.
4. The title of Remark 5.3 ("The exponent is not sharp") claims more than the remark proves.
5. At β = 0, Lemma 2.2 gives ϱ = 0, which assumption (A) excludes.

## Required fixes

**R1 (credit and novelty: the sub-ballistic range asserted in [CNN22]).** The abstract (line 38), §1.5 (line 121) and
§1.5 "What is new" (line 123) need changing. The published version of CNN22 (accepted manuscript of 1 June 2022) says in
Remark B.2: "Moreover, we can show that the error term still vanishes for starting and terminal points that can be
distant up to sub-linear scale (i.e. √T|x−y| = o(T)), provided that ℓ is chosen accordingly". Its introduction (p. 7)
says Theorem B.1 "shows that the error still vanishes up to a linear scale". The displayed bound of Theorem B.1 does not
give this (see §4 below), so the paper's reading is right. But the abstract and "What is new" call "the full
sub-ballistic statement" new without saying that CNN22 asserted it.

- Line 38 (abstract). Old:
  `For $\sigma<3/4$ the formula with a polynomial rate is due to Cosco, Nakajima and Nakashima. Our contributions are the rates for $3/4\le\sigma<1$, the full sub-ballistic statement, the exponent`
  New:
  `For $\sigma<3/4$ the formula with a polynomial rate is due to Cosco, Nakajima and Nakashima, who also assert the full sub-ballistic range. Our contributions are the rates for $3/4\le\sigma<1$, a proof of the full sub-ballistic statement, the exponent`
- Line 121 (§1.5). Old:
  `in \cite[Remark~B.2]{CNN22} they state that the range extends to $|y-x|=o(t-s)$.`
  New:
  `in \cite[Remark~B.2]{CNN22} they state that the range extends to $|y-x|=o(t-s)$, but the bound of \cite[Theorem~B.1]{CNN22} can be made small only when $|y-x|=o((t-s)^{3/4})$.`
- Line 123 (§1.5, What is new). Old:
  `the full sub-ballistic statement of Theorem~\ref{thm:hkln}(b), with the explicit bound \eqref{eq:main};`
  New:
  `a proof of the full sub-ballistic statement of Theorem~\ref{thm:hkln}(b), with the explicit bound \eqref{eq:main};`

**R2 (Problem 7.3: what remains open beyond L²).** Line 409. As posed, the problem asks whether Theorem 1.2 (the L¹
form with the overlapping infinite factors Z^∞_{x,s} and Z^{y,t}_{−∞}) holds in the whole weak-disorder region. There is
a simple necessary condition. In weak disorder the factors are non-negative and the point-to-line martingales are
uniformly integrable. Conditioning first on the noise before t and then on the noise after 0 gives
⟨Z^∞_{0,0}Z^{0,t}_{−∞}⟩ = ⟨Z^t_{0,0}Z^{0,t}_{−∞}⟩ = ⟨Z^t_{0,0}Z^{0,t}_0⟩. Since ⟨𝒵^{0,t}_{0,0}⟩ = 1, the convergence
⟨|δ^{0,t}_{0,0}|⟩ → 0 forces ⟨Z^t_{0,0}Z^{0,t}_0⟩ → 1. The paper already cites the preprint [Sh26]. Its Theorem 1.5 shows
that this fails in the Poisson environment at some weak-disorder points outside L²: there
E[W_t·W←_t∘θ] ≥ e^{ct} and E|V_t(0) − Π_t| ≥ e^{ct} − 1. Its Theorem 1.3 shows that the L^p form with disjoint windows
still holds at those points. The problem should say this and point to the disjoint-window form.

Old (the first two sentences of line 409):
`Does Theorem~\ref{thm:hkln} hold in the whole weak-disorder region of our model, where $Z^\infty_{0,0}>0$ almost surely \cite{MSZ16}? Lemma~\ref{lem:shear} still reduces the tilted statement to zero displacement in every phase.`
New:
`Does Theorem~\ref{thm:hkln} hold in the whole weak-disorder region of our model, where $Z^\infty_{0,0}>0$ almost surely \cite{MSZ16}? In weak disorder the factors are non-negative and the point-to-line martingales are uniformly integrable, so $\la Z^\infty_{0,0}Z^{0,t}_{-\infty}\ra=\la Z^t_{0,0}Z^{0,t}_0\ra$; since $\la\cZ^{0,t}_{0,0}\ra=1$, the convergence $\la|\delta^{0,t}_{0,0}|\ra\to0$ requires $\la Z^t_{0,0}Z^{0,t}_0\ra\to1$. For the Poisson environment the unrefereed preprint \cite{Sh26} shows that this fails at some weak-disorder points outside the $L^2$ region, while an $L^p$ form with factors on disjoint time windows still holds there \cite[Theorems~1.3 and~1.5]{Sh26}. Beyond the $L^2$ region the natural question is therefore the one for factors on disjoint windows, as in Corollary~\ref{cor:L2}. Lemma~\ref{lem:shear} still reduces the tilted statement to zero displacement in every phase.`
(The last sentence of line 409, "What is missing is …", stays as it is.)

**R3 (§1.3, the second use of white noise).** Line 79. The text says that none of the three listed uses survives
correlations in time. As worded, the second one does survive. For a Gaussian field with covariance C(r−r′, x−x′), second
moments are still exact functionals of two independent Brownian motions:
E_{B,B′}[exp(β²∫∫C(r−r′, B_r−B′_{r′}) dr dr′)], up to the path-dependent normalization. What white noise actually gives
(Lemma 3.1) is an exponential functional of ∫R(B_r−B′_r)dr. This is local in time and depends only on the difference
process, and it is exactly what fails under time correlations.
Old: `second moments are exact functionals of two independent Brownian motions;`
New: `second moments are exponential functionals, local in time, of the difference of two independent Brownian motions;`

**R4 (title of Remark 5.3).** Line 363. The remark proves a lower bound,
‖Z^{∞,(a)}−Z^∞‖_{L²} ≥ β(‖R‖₁|a|/(4π))^{1/2}(1+O(|a|)). So the best possible drift exponent is at most ½. It does not show
that the exponent ⅓ of Proposition 5.1 is not sharp. The last sentence of the remark and Problem 7.4 state this
correctly. Only the title overclaims.
Old: `\begin{remark}[The exponent is not sharp in $d=3$]\label{rem:lower}`
New: `\begin{remark}[A lower bound in $d=3$]\label{rem:lower}`

**R5 (Lemma 2.2 at β = 0).** Lines 176–177. Assumption (A) (line 168) requires ϱ ∈ (0,1). At β = 0, Lemma 2.2(i)
gives ϱ = β²K = 0, and so does (ii) with ϱ = β²/γ. Yet Theorems 1.1 and 1.2 are stated for β ≥ 0, and their proofs call
Lemma 2.2(ii). Proposition 5.1 also needs ϱ > 0 for p₀ = (1+ϱ^{−1})/2. The results are trivially true at β = 0, but
the lemma as stated is not.
- Line 176. Old: `If $\beta^2K<1$, then \textup{(A)} holds with $M=1$ and $\varrho=\beta^2K$.`
  New: `If $0<\beta^2K<1$, then \textup{(A)} holds with $M=1$ and $\varrho=\beta^2K$.`
- Line 177. Old: `\item[(ii)] If $\beta^2<\bL^2$, then \textup{(A)} holds: for every $\gamma\in(\beta^2,\bL^2)$ one can take $\varrho=\beta^2/\gamma$ and $M=\sup_xE_xe^{\gamma I_\infty}$, which is finite by Lemma~\ref{lem:unif}.`
  New: `\item[(ii)] If $0<\beta^2<\bL^2$, then \textup{(A)} holds: for every $\gamma\in(\beta^2,\bL^2)$ one can take $\varrho=\beta^2/\gamma$ and $M=\sup_xE_xe^{\gamma I_\infty}$, which is finite by Lemma~\ref{lem:unif}. If $\beta=0$, \textup{(A)} holds with $M=1$ and any $\varrho\in(0,1)$.`
  (Check: at β = 0, β^{2k}a_k is 1 for k = 0 and 0 for k ≥ 1, so it is at most ϱ^k for every ϱ ∈ (0,1).)

## Optional suggestions

- O1 (§2.1, line 137). Add the one-line reason why FG = Σ_n I_n(Σ_{k+m=n} g_k⊗h_m) in L²(Q): the partial sums satisfy
  ‖FG − F_K G_K‖ ≤ ‖F−F_K‖‖G‖ + ‖F_K‖‖G−G_K‖ by independence, and the projection onto each chaos is continuous.
- O2 (§1.3, line 79). The proofs also use that the noise in disjoint time windows is independent (§2.1,
  Corollary 4.2, Proposition 1.3). This is a fourth use of white noise. It would survive time correlations of finite
  range, so it could be mentioned separately from the three obstructions.
- O3 (§1.3, line 79). "For these fields the question is answered completely," → "For these fields and in this region
  the question is answered completely,". The region is stated earlier in the paragraph, so this is only for emphasis.
- O4 (Remark 5.3, line 368). "for $d=3$:" → "for $d=3$ and $\beta>0$:". At β = 0 both sides vanish.
- O5 (bibliography, line 458). Nu06 has no publisher or place. Add them before the year.
- O6 ([CNN22] numbering). The citations Theorem B.1, Remark B.2 and (4.16) match the published version, which is the
  one the bibitem cites (checked on the accepted manuscript). In arXiv v1 the shear display is numbered (4.17). No
  change is needed. A note such as "numbering of the published version" would help readers of the arXiv copy.
- O7 (`STATUS.md`, for the coordinator; no change to the paper). `STATUS.md` says that "the abstract and §1.5" mention
  [CNN22, Rem. B.2]. Only §1.5 does. After R1 the abstract will mention CNN22's assertion as well.

## 1. Statements and proofs (line by line, constants re-derived)

All statements below were checked against their proofs. "✓" means correct as written.

**§1.2 and §2.1 (setting, chaos, disjoint windows; flagged item 6).**
- R = φ∗φ̌ is even, 0 ≤ R ≤ R(0) = ‖φ‖₂², and ‖R‖₁ = (∫φ)² ✓. Since supp φ ⊂ B̄(0,ρ/2) (line 59),
  supp R ⊂ B̄(0,ρ) ✓.
- The isometry (2.1) holds for simplex-supported kernels ✓.
- Disjoint windows: in the product formula, every contraction of g̃ and h̃ integrates over a variable whose time lies in
  both (a,b) and (a′,b′) with b ≤ a′, so it vanishes ✓. Also I_{k+m}(g̃⊗h̃) = I_{k+m}(g⊗h), because sym(g̃⊗h̃) =
  sym(g⊗h) ✓.
- Independence: the two variables are measurable with respect to W restricted to orthogonal subspaces ✓.
- The L² identity for FG is standard but not spelled out (O1).

**Lemma 2.2 (constants; flagged item 7).**
- g(z) = ∫₀^∞ p_{2r}(z) dr = Γ(d/2−1)|z|^{2−d}/(4π^{d/2}) ✓.
- g is radially decreasing, so ∫ g(x−z)R(z) dz ≤ R(0)∫_{B̄(0,ρ)} g. This equals
  R(0)·Γ(d/2−1)/(4π^{d/2})·2π^{d/2}/Γ(d/2)·ρ²/2 = R(0)ρ²/(2(d−2)) ✓.
- Hence β²_{L²} ≥ 1/K ≥ 2(d−2)/(R(0)ρ²) ✓ (line 76).
- a_k ≤ K^k by the Markov property ✓. Part (ii) follows from e^{γI} ≥ γ^kI^k/k! ✓. Part (iii) is a geometric series ✓.
- The β = 0 edge case is R5.

**Lemma 2.3 (uniform exponential moments).**
- The reduction to |y| ≤ ρ via the hitting time is fine, using the monotonicity of Φ_N in N ✓.
- I(0,N) ≤ R(0)η + I(η,N+η) ✓.
- For |z| ≤ 3ρ and |y| ≤ ρ: p_{2η}(z−y) = p_{2η}(z)e^{(2z·y−|y|²)/(4η)} ≤ e^{3ρ²/(2η)}p_{2η}(z) ✓.
- Absorbing S_N/2 gives S_N ≤ 2e^{γR(0)η+3ρ²/(2η)}Φ₀ ✓. Monotone convergence then completes the proof.

**Lemma 3.1 (second moments).**
- Part (i) uses (2.2) and Tonelli with φ ≥ 0, and B−B′ has the law of X ✓.
- Part (ii) uses p_r(e)p_r(e′) = p_{r/2}((e+e′)/2)p_{2r}(e−e′), the unit Jacobian of the change of variables, and
  p_{t/2}(y)/p_t(y)² = (4πt)^{d/2} ✓.
- ‖f_n‖² ≤ (tR(0))^n/n! ✓.
- The consequences, including "≤ 𝔪 under (A)", follow ✓.

**Lemma 3.2 and Corollary 3.3.**
- sup_y E_yR(X_u) ≤ ‖R‖₁(4πu)^{−d/2}. Integrating from T/k gives c₁(T/k)^{1−d/2} with
  c₁ = 2‖R‖₁/((4π)^{d/2}(d−2)) ✓.
- The k choices of l give c₁k^{d/2}T^{1−d/2} max a_{l−1}a_{k−l} ✓.
- Under (A), β^{2k}a_{l−1}a_{k−l} ≤ β²M²ϱ^{k−1} ✓. Summing gives C_A ✓.

**Lemma 3.4 and (3.1) (shear invariance).**
- f ↦ f∘S_u is unitary, and (3.1) holds via Hermite polynomials and polarization ✓.
- (a): the cross terms telescope to 0, the quadratic terms give |y|²/t, and p_t(y) = p_t(0)e^{−|y|²/(2t)} ✓.
- (b) and (c): the substitution z_j = z̃_j − r_jv turns p into p^{(v)} ✓.
- The joint law holds because the same W^{−v} is used throughout ✓.

**Proposition 4.1 (zero displacement; flagged item 7).**
- Kernels: F_n vanishes on G_n, and on E_k the kernels f_n and F_n differ only by the factor D_k ✓.
- Σ₁ (middle window):
  - The longest gap is at least t/(n+1), so (4πt)^{d/2}p_{2Δr_i} ≤ (n+1)^{d/2} ✓.
  - If τ ≤ r_j ≤ t−τ, then either r_{i−1} ≥ τ (forward chain) or t−r_i ≥ τ (backward chain) ✓.
  - Enlarging the time domain to a product of simplices is valid by injectivity and positivity ✓.
  - β^{2n}L_k(τ)a_{n−k} ≤ β²c₁M³n^{d/2}ϱ^{n−1}τ^{1−d/2}. With 2(n+1) terms this gives
    C_G = 2β²c₁M³Σ_n(n+1)^{d/2+1}n^{d/2}ϱ^{n−1} ✓.
- Σ₂ (long gap):
  - (D−1)(D′−1) ≤ ½(D−1)² + ½(D′−1)², and the weight is symmetric because R is even ✓.
  - |D_k−1| ≤ ((t/Δ)^{d/2}−1) + |ζ|²/(2Δ). Check the cases D ≥ 1 and D < 1 separately; the second uses 1−e^{−x} ≤ x ✓.
  - With h = 2τ/t ≤ ½: (1−h)^{−d/2}−1 ≤ (d/2)h(1−h)^{−d/2−1} ≤ d2^{d/2}h. Hence c₂ = d2^{d/2+1} ✓.
  - |ζ|⁴ ≤ 8(|z_k|⁴+|z_{k+1}|⁴), which gives the factor 16 ✓.
  - |u+v/2|⁴ ≤ 8|u|⁴ + |v|⁴/2 ≤ 8|u|⁴ + ρ⁴/2 ✓, and E|N(0,(r_k/2)I)|⁴ = d(d+2)r_k²/4 ✓.
  - So Σ₂ ≤ 𝔪²t^{−2}[2c₂²τ² + 32(2d(d+2)τ² + ρ⁴/2)] ≤ C_E(τ/t)² for τ ≥ 1, with C_E = 𝔪²(2c₂² + 64d(d+2) + 16ρ⁴) ✓.
- Limits: the L¹ error is at most 2(𝔪C_A)^{1/2}τ^{(2−d)/4} ✓.
- Choice of τ: with τ = t^{4/(d+2)}, τ^{1−d/2} = (τ/t)² = t^{−2(d−2)/(d+2)} and τ^{(2−d)/4} = t^{−(d−2)/(d+2)}. This gives
  C_F = (C_G+C_E)^{1/2} + 2(𝔪C_A)^{1/2} ✓.
- τ ≤ t/4 holds exactly when t ≥ t₀ = 4^{(d+2)/(d−2)}. Also t₀ ≥ 4 and τ ≥ 1, as the proposition requires ✓.

**Theorem 1.1, Corollary 4.2 and (5.1).**
- Translation, then shear: the tilted error has the law of the zero-displacement error ✓.
- Corollary 4.2: the factors are independent (disjoint windows) and the bound is (C_G+C_E)(t−s)^{−2(d−2)/(d+2)} ✓.
- (5.1): c_{−a} = c_a because R is even and −X has the law of X. Hence ‖Z^{(a)} − Z‖² = 2(m − c_a) ✓.

**Proposition 5.1 (flagged item 1).**
- Reduction: m − c_a ≤ |Δ_L| + C_AL^{1−d/2}. This uses ⟨(Z^∞ − Z^L)²⟩ = m − E₀e^{β²I(0,L)}, because ⟨Z^∞Z^L⟩ = ⟨(Z^L)²⟩,
  and the drifted remainder is non-negative ✓.
- Cameron–Martin for X = √2B̂ with drift a: D_L = exp(½a·X_L − ¼|a|²L), Y = ½a·X_L and σ² = |a|²L/2 ✓.
- Symmetry step: (I(0,L), Y) and (I(0,L), −Y) have the same law because R is even, so E₀[e^{β²I(0,L)}Y] = 0. The
  expectation is integrable by Hölder ✓.
- Hölder with p₀ = (1+ϱ^{−1})/2 and q₀ = p₀/(p₀−1). Lemma 2.2(iii) with κ = p₀ gives E e^{p₀β²I} ≤ M/(1−p₀ϱ) =
  2M/(1−ϱ) = M₀, since 1 − p₀ϱ = (1−ϱ)/2 ✓.
- Pointwise, |e^{Y−σ²/2} − 1 − Y| ≤ ½e^{|Y|}(σ²+Y²) ✓.
- For σ ≤ 1: ‖e^{|Y|}‖_{2q₀} ≤ (2e^{2q₀²σ²})^{1/(2q₀)} ≤ 2^{1/(2q₀)}e^{q₀} and ‖σ²+Y²‖_{2q₀} ≤ σ²(1 + ‖N₁²‖_{2q₀}).
  With Cauchy–Schwarz this gives c₀ = ½·2^{1/(2q₀)}e^{q₀}(1 + ‖N₁²‖_{2q₀}) ✓.
- Hence |Δ_L| ≤ ½M₀^{1/p₀}c₀|a|²L whenever |a|²L ≤ 2 ✓.
- Choose L = |a|^{−4/d}. Then |a|²L = L^{1−d/2} = |a|^{2(d−2)/d} ≤ 1, so K₅ = ½M₀^{1/p₀}c₀ + C_A and
  C_D = (2K₅)^{1/2} ✓. The exponent is (d−2)/d ✓.

**Remark 5.2.**
- Without the symmetry step, |Δ_L| ≤ C|a|L^{1/2}. Then L = |a|^{−2/(d−1)} gives the exponent (d−2)/(2(d−1)), and the
  stated θ(σ) follows ✓.

**Remark 5.3 (flagged item 2).**
- e^a_k = ⟨g^{(a)}_k, g_k⟩ by Lemma 3.1(i). With ‖g^{(a)}_k‖² = ‖g_k‖² = e_k, Cauchy–Schwarz gives e^a_k ≤ e_k ✓.
- Every term of m − c_a = Σβ^{2k}(e_k − e^a_k) is non-negative, so m − c_a ≥ β²(e₁ − e₁^a) ✓.
- d = 3: ∫₀^∞ p_{2u}(z−ua) du = e^{a·z/2}∫₀^∞ (4πu)^{−3/2}e^{−|z|²/(4u)−u|a|²/4} du = e^{(a·z−|a||z|)/2}/(4π|z|) ✓.
- Symmetrizing with R even gives cosh(a·z/2). Expanding,
  1 − cosh(a·z/2)e^{−|a||z|/2} = |a||z|/2 + O(|a|²|z|²), so e₁ − e₁^a = ‖R‖₁|a|/(8π) + O(|a|²) ✓.
- Hence ‖Z^{(a)} − Z‖ ≥ β(‖R‖₁|a|/(4π))^{1/2}(1+O(|a|)) ✓.
- The title overclaims (R4). The constant agrees with check (4) of the script (§7).

**Theorem 1.2.**
- The bracket has L¹ norm at most 2𝔪^{1/2}C_D|v|^{(d−2)/d}, so C′ = 2𝔪^{1/2}C_D ✓ (flagged item 7).
- (a): |v| ≤ (t−s)^{σ−1}, so θ(σ) = min{(d−2)/(d+2), (1−σ)(d−2)/d} with constant C_F+C′. For d = 3 this is
  min{1/5, (1−σ)/3} ✓.
- (b): the bound is C_F(t−s)^{−(d−2)/(d+2)} + C′ε^{(d−2)/d} → 0 ✓.
- The sentence after Proposition 1.3, c_∞(v) ≤ C′|v|^{(d−2)/d}, holds by the same Cauchy–Schwarz bound ✓.

**Proposition 1.3 (ballistic rays).**
- Truncation at ℓ = T/3 costs 4(𝔪C_A)^{1/2}ℓ^{(2−d)/4}, twice ✓.
- The two pairs are independent (disjoint windows), and their laws do not depend on x, s, t (translation) ✓.
- Since (d−2)/4 ≥ (d−2)/(d+2) and T ≥ 1: C₃ = C_F + 8·3^{(d−2)/4}(𝔪C_A)^{1/2} ✓ (flagged item 7).
- Positivity:
  - ⟨(F₁G₁−F₂G₂)²⟩ = 2(m−c_v)(m+c_v), and m − c_v ≥ (β²/2)‖g₁^{(v)} − g₁‖² ✓.
  - g₁^{(v)}(r,w) = γ_r(rv−w) and g₁(r,w) = γ_r(−w), using that p_r is even ✓.
  - By Plancherel, (2π)^{−d}∫|φ̂|²e^{−r|k|²}|e^{ik·rv}−1|² dk > 0, because φ̂(0) = ∫φ > 0 ✓.
  - Positivity uses β > 0 exactly where the hypothesis is stated (0 < β² < β²_{L²}, line 110). The sentence on line 115
    explains why β = 0 must be excluded ✓.

## 2. Completeness and upstream fixes

- **Upstream fixes listed in `STATUS.md`:** all are applied.
  - β > 0 in Proposition 1.3 and §6 ✓.
  - The credits to CNN22, CC18, CCM20 and Sh26 are present (see R1 for one wording issue) ✓.
  - The better exponent (d−2)/d, with the constructor's exponent kept as Remark 5.2 ✓.
  - The threshold t₀ ✓.
  - The bibliographic corrections: MSZ16 in ECP, Ju25 in JEMS, Ki97 DOI ✓.
- **Nothing beyond the verified scope is left unchecked.** Every item marked BEYOND, and all eight flagged items, were
  re-derived here (§1 above). The paper contains no other result.
- **What remains open (abstract, §1.3, §7):** the paper says consistently that time-correlated fields, non-Gaussian
  fields and weak disorder beyond L² are open. Two places need correcting:
  - The second item of the §1.3 list of white-noise uses (R3).
  - Problem 7.3, which as posed asks for an L¹ statement that a simple first-moment identity rules out wherever
    ⟨Z^t_{0,0}Z^{0,t}_0⟩ does not tend to 1. Sh26 shows that this happens in the Poisson model (R2).
  - Problems 7.1, 7.2 and 7.4 are accurately posed.
- **Flagged item 5 (three uses of δ-correlation in time).**
  - Use 1 (⟨Z⟩ = p_{t−s}) and use 3 (shear invariance) are genuine and fail under time correlations ✓.
  - Use 2 is mis-worded (R3).
  - Independence of disjoint windows is a further use (O2).
  - Problem 7.1 is right on all three points:
    - The annealed kernel replaces p_{t−s} ✓.
    - Under S_u the covariance becomes C(r−r′, (x−x′)+(r−r′)u), that is, "C(r, x+ru)" ✓.
    - The suggested first step (a zero-displacement factorization uniform over the family C(r, x+rv), |v| ≤ v₀, with
      continuity in v) is a reasonable reduction ✓.
- **`STATUS.md` accuracy:** one inaccuracy (O7). Otherwise its numbering table, constants and claims match the paper.

## 3. Question and scope

- The quote (§1.1, lines 52–55) matches `data/src/P131/Factorization_discrete_v2.tex`, lines 375–381, remarks 1 and 2 ✓.
- Its location, "Section 1, remarks 1 and 2, p. 3 of the arXiv version", is right. I compiled the source in `/tmp`: it
  gives 32 pages, as in the arXiv listing, and the remarks are on p. 3 ✓.
- Display (1.1) restates Theorem 2.3 of the source (lines 646–660) ✓. The condition α_dλ < 1 (source lines 513 and 529)
  is Sinai's L² condition ✓.
- The attributions on line 50 (Sinai, Thm 2; Kifer, Thm 6.1, "similar formula") follow source line 664 ✓.
- Scope: the paper claims only a partial answer.
  - §1.3 restricts it to Gaussian fields that are white in time and compactly correlated in space, d ≥ 3, open L² region.
  - The abstract's last sentence and the opening of §7 list what is open.
  - "Answered completely" on line 79 is qualified by "For these fields" (O3) ✓.

## 4. Credits and novelty

- **σ < 3/4 and Remark B.2.** The abstract and §1.5 credit σ < 3/4 to [CNN22, Thm B.1], and §1.5 credits the stated
  extension to [CNN22, Rem. B.2] ✓.
  - Sources: arXiv v1 (the only arXiv version), compiled in `/tmp`, and the accepted manuscript of the published
    article (dated 1 June 2022, Meiji University institutional repository, CC BY-NC-SA).
  - Theorem B.1 is the same in both versions. The published Remark B.2 asserts the sub-linear range (quoted in R1).
- **Computation.** Write D = |y−x| and T = t−s. The right side of Theorem B.1 is
  Cℓ^{−(d−2)/2} + C(1 + D²/T)e^{cℓD²/T²}(ℓ/T)^{1/2}.
  - Its middle part is ℓ^{1/2}D²/T^{3/2}.
  - If D ≥ cT^{3/4} along a sequence, every choice of ℓ leaves the bound at least min{Cℓ^{−(d−2)/2}, Cc²ℓ^{1/2}}, which
    is bounded below.
  - If D⁴/T³ = ε_T → 0, then ℓ = min{ε_T^{−1/2}, T^{1/2}} makes the bound tend to zero.
  - So the bound gives exactly |y−x| = o((t−s)^{3/4}), which matches the paper's "for every σ < 3/4". CNN22's assertion
    of the sub-linear range is not supported by their displayed bound, hence R1.
- **Shear invariance.**
  - [CC18, (4.1.5)] is the shear identity for the Poisson environment. In the compiled arXiv source, label eq:CMBB is
    (4.1.5), in Chapter 4 ✓.
  - [CNN22, (4.16)] is correct in the published numbering: (4.16)(i) states E^{t,z}_{0,0}[Φ_t] =(d) E^{t,0}_{0,0}[Φ_t]
    "from shear-invariance property of white noise". In arXiv v1 it is (4.17); see O6. My 18:42 log entry is superseded.
- **Flagged item 3.** At x = y the bound is Cℓ^{−(d−2)/2} + C(ℓ/T)^{1/2}.
  - The choice ℓ = T^{1/(d−1)} gives T^{−(d−2)/(2(d−1))} for the squared L² error.
  - So the exponent is (d−2)/(4(d−1)) in L². It is the same in L¹ once the finite-horizon factors are replaced by the
    limits, which costs ℓ^{−(d−2)/4} = T^{−(d−2)/(4(d−1))}.
  - The hedge "as far as we can see" is appropriate. This exponent is smaller than (d−2)/(d+2) for every d ≥ 3 (1/8
    against 1/5 in d = 3).
- **Flagged item 4 (descriptions of the literature)**, each checked against the source:
  - [Si95, Thm 2]: factorization for ‖y−x‖ ≤ A√(n−k), read in the journal's open archive ✓.
  - [Ki97, Thm 6.1]: the publisher blocks automated access, so not verified directly. The description (continuous
    space-time, diffusive scale) agrees with HKLN (source line 664), HKN26a (arXiv source, line 322) and HKN26b (lines
    239–247). The parenthetical "(Gaussian, white in time, fast-decaying spatial covariance)" on line 79 rests on these
    secondary sources.
  - [Va06, Thm 2.9]: compiled from the arXiv source. It is the local limit theorem for Brownian polymers in a Poisson
    environment, with d ≥ 3, λ₂(β) < λ(d) (the L² condition), |y−x| ≤ A√t and no rate ✓.
  - [CCM20, Lemma 2.3]: compiled from the arXiv source; the label lem:cvL2sharp is 2.3. It has β ∈ (0, β_{L²}),
    sup_{|x|≤A} L¹ convergence at (ε^{−2}t, ε^{−1}x) and no rate, for the mollified-noise model of this paper ✓.
  - [HKN26a]: semi-discrete model, small β, any sub-ballistic scale, polynomial rate ✓.
  - [HKN26b]: describes white-in-time behaviour as a technical condition, and remarks that in continuous space non-zero
    slopes follow from shear invariance ✓.
  - [Ju25], [JL26]: discrete, beyond L² (Ju25) and in the whole weak-disorder regime (JL26), per the arXiv abstracts ✓.
  - [Sh26] (read in full, 20 pp.): Theorem 1.3 gives the tilted factorization for all endpoints with disjoint windows
    in L^p, in weak disorder, without rate, and the untilted one for |x| ≤ ε_t t. Corollary 1.4 gives infinite factors
    in L^{p/2}. Theorem 1.5 is the L¹ counterexample. The method is shear invariance plus Cameron–Martin. §1.5, "What is
    new" and Problem 7.2 describe it accurately; Theorem 1.5 is missing from Problem 7.3 (R2).
  - [GRZ18, Mu22]: effective diffusivity for noise mollified in time and space ✓.
  - [MSZ16]: weak disorder means Z^∞ > 0 almost surely ✓.
- **Own literature search.** I listed, via OpenAlex, the works from 2022 on that cite HKLN (3: HKN26a, HKN26b, JL26),
  CNN22 (44), CCM20 (40) and Va06 (32). I also ran arXiv searches for: "factorization formula" with polymer; "local
  limit theorem" with polymer; "point-to-point" with "stochastic heat equation"; "sub-ballistic"; and "shear invariance"
  with polymer.
  - The only continuum candidates are Wang (arXiv:2402.06874) and Comets–Cosco–Mukherjee (GFF fluctuations, d ≥ 3).
    Wang only invokes [CNN22, Rem. B.2]; Comets–Cosco–Mukherjee works at the diffusive scale.
  - Junk (AoP 2025) and Junk–Nakajima (2025) are discrete.
  - I found no earlier continuum result with rates for 3/4 ≤ σ < 1, and no proof of the full sub-ballistic range.
- **Verdict on "new as far as we can tell":**
  - Justified for the rates for 3/4 ≤ σ < 1, the exponent (d−2)/(d+2) at zero displacement, and Proposition 1.3.
  - Justified for Theorem 1.2(b) once it is phrased as a proof of a statement asserted by CNN22 (R1).
  - Theorem 1.1 is correctly presented as a direct consequence of known shear invariance and Proposition 4.1, with
    Sh26 credited for the Poisson analogue.

## 5. Bibliography

I checked authors and titles against the arXiv API, and journal, volume, issue, year, pages and DOI against Crossref.

| Key | Check |
|---|---|
| CC18 | preprint 2018, arXiv:1805.10899; authors and title ✓ |
| CCM20 | J. Stat. Phys. 179(3) (2020) 713–728, doi:10.1007/s10955-020-02539-7 ✓ |
| CNN22 | Stochastic Process. Appl. 151 (2022) 127–173, doi:10.1016/j.spa.2022.05.010 ✓ |
| GRZ18 | Comm. Math. Phys. 363(2) (2018) 351–388, doi:10.1007/s00220-018-3202-0 ✓ |
| HKLN23 | J. Stat. Phys. 190(10) (2023) Paper No. 165, doi:10.1007/s10955-023-03172-w ✓ |
| HKN26a, HKN26b | arXiv:2605.09377 and arXiv:2605.23222, titles and authors ✓ |
| Ju25 | J. Eur. Math. Soc., online 2025, doi:10.4171/jems/1650 ✓ |
| JL26 | arXiv:2611.02998 (2 Nov 2026), title and authors ✓ |
| Ki97 | Probab. Theory Related Fields 108(1) (1997) 29–65, doi:10.1007/s004400050100 ✓ |
| MSZ16 | Electron. Commun. Probab. 21 (2016) 1–12, doi:10.1214/16-ECP18 ✓ |
| Mu22 | Ann. Appl. Probab. 32(3) (2022) 2028–2062, doi:10.1214/21-AAP1727 ✓ |
| Nu06 | 2nd ed., 2006, doi:10.1007/3-540-28329-3 ✓ (no publisher, O5) |
| PT26 | companion preprint, cited on line 56 ✓ |
| Sh26 | open-access repository record 24847035, 4 Dec 2026, author and title ✓ |
| Si95 | Fund. Math. 147(2) (1995) 173–180, doi:10.4064/fm-147-2-173-180 ✓ |
| Va06 | Ann. Inst. H. Poincaré Probab. Statist. 42(5) (2006) 521–534, doi:10.1016/j.anihpb.2005.08.002 ✓ |

- **Theorem and equation numbers:**
  - HKLN Thm 2.3 ✓.
  - CNN22 Thm B.1, Rem. B.2 and (4.16) match the published version ✓ (O6).
  - CCM20 Lemma 2.3 and Va06 Thm 2.9 match the arXiv versions ✓.
  - Si95 Thm 2 ✓.
  - CC18 (4.1.5) ✓.
  - Nu06 §1.1.2 (the product formula) ✓.
  - Ki97 Thm 6.1 is taken from HKLN and not verified directly.
- Every bibitem is cited, and every citation resolves.

## 6. Author line, acknowledgment, writing rule

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is on line 32, and `pdfauthor={Curated by Paata Ivanisvili}`,
  `pdfcreator={}`, `pdfproducer={}` are on line 5 ✓.
- `pdfinfo` on both the committed and the fresh PDF gives Author "Curated by Paata Ivanisvili" and empty Creator and
  Producer ✓. The PDF text shows the author line on p. 1 ✓.
- The acknowledgment (lines 416–417) is the only mention of software agents in the paper and reads exactly: "This work
  was done with Grok Bot and Cursor agents." ✓
- I searched case-insensitively for a list of technology-company, AI-lab and AI-product names, and for an e-mail
  pattern, in `main.tex`, the `pdftotext` of `main.pdf`, `STATUS.md`, `code/first_order.py` and
  `code/first_order_out.txt`. The only hits are that acknowledgment line in `main.tex` and in the PDF ✓.
- No e-mail address appears anywhere ✓.

## 7. Compilation, PDF comparison, code

- **Build:** fresh `/tmp` copy, four pdflatex passes. The log is clean: no warnings, no undefined references, no over-
  or underfull boxes. The PDF has 11 pages ✓.
- **PDF comparison:** the fresh md5 differs from the committed one. After masking /CreationDate, /ModDate and /ID, the
  two files are byte-identical (431290 bytes each) ✓. Output in `code_audit1/pdf_compare.txt`.
- **PDF metadata:** Title "The factorization formula for continuum Brownian polymers in the sub-ballistic range" ✓;
  Author as above ✓; Creator and Producer empty ✓; 11 pages ✓.
- **Script:** `code/first_order.py` rerun from a copy in `/tmp` (Python 3.12.3). Its output is byte-identical to
  `code/first_order_out.txt` and it runs in 2.6 s, consistent with "about three seconds" ✓. Outputs in
  `code_audit1/first_order_rerun_out.txt` and `first_order_diff.txt`.
- **Problem 7.4 numbers:**
  - Q_tilt·√t = 0.03500, 0.03507, 0.03510 and 0.03513 for t = 10², …, 10⁵. This supports "⟨δ̃²⟩ ≈ 0.035β²t^{−1/2}" ✓.
  - The coefficient ‖R‖₁/(2π) = (π/6)²/(2π) ≈ 0.0436 equals 4D₁(v)/|v| at first order: D₁(v) ≈ ‖R‖₁|v|/(8π). For
    example D₁(0.05) = 5.408·10⁻⁴, against 5.454·10⁻⁴ from the linear term.
  - Check (2) of the script (Q → 4D₁(v) along rays) is consistent with this.
  - The suggested exponents, ¼ at zero displacement and (1−σ)/2 for ½ < σ < 1, follow from taking square roots ✓.
- **Remark 5.3 numbers:** the remark contains no numerics. Its constant ‖R‖₁/(8π) is analytic, and the real-space
  formula for D₁ in the script expands to (a/2)∫₀¹s²R(s) ds = a‖R‖₁/(8π) ✓.
- **Labelling:** Problem 7.4 says "this is evidence only, and no proof depends on it", and the script's docstring says
  "evidence only, not proof" ✓.
- `code/` also contains a `__pycache__/` directory (timestamp 18:43). It is git-ignored (`.gitignore`, line 10) and is
  not part of the commit.

## Progress log
- 18:31 md5 checked; report started.
- 18:38 First line-by-line pass of §§1–7 done (all proofs re-derived; candidate issues noted: title of Remark 5.3,
  §1.3 wording of the second use of white noise, β = 0 edge case in Lemma 2.2, CNN22 equation number).
- 18:39 Fresh /tmp build: 4 passes, clean log, 11 pages; PDF identical to the committed one after masking
  /CreationDate, /ModDate, /ID.
- 18:42 CNN22 arXiv source (only version v1) compiled in /tmp: Theorem B.1 and Remark B.2 match; the shear-invariance
  display is (4.17)(i) there, not (4.16); published text not reachable on the publisher's site.
- 18:46 CCM20 Lemma 2.3, Va06 Thm 2.9 and Si95 Thm 2 read and confirmed; Ki97 not accessible (publisher blocks automated
  access); secondary descriptions agree.
- 18:49 Accepted manuscript of CNN22 found: (4.16) is correct in the published numbering, so the candidate fix on the
  equation number is withdrawn. The published Remark B.2 and introduction assert the sub-linear range, which the bound
  of Theorem B.1 does not give (R1).
- 18:51 Own literature search done (citing works of HKLN, CNN22, CCM20, Va06; arXiv keyword searches): nothing earlier
  found. Sh26 Theorem 1.5 identified as relevant to Problem 7.3 (R2).
- 18:55 Script rerun identical; writing-rule check clean; HKLN source compiled (remarks on p. 3).
- 18:58 Report written; status COMPLETE.

## Re-review of revision 1

- Revision: commit 891b809 ("paper revision 1"). HEAD has since moved to 05113801, which changes only top-level files
  and nothing in `paper/continuous-factorization/`.
- md5 checked at the start of the re-review and again at the end (19:22 UTC), both times as stated:
  - `main.tex` 8c3d1489d0c29255d154da5416a74263
  - `main.pdf` 07fde04473a6e4750103690818990db1
- Read: `REVISIONS.md`, `STATUS.md` and the diff. `AUDIT_paper_2.md` was still not read, and there was no coordination.
- Scratch: `code_audit1/rr1_checks.txt` (replay of the listed replacements, PDF comparison, label comparison). Builds
  and third-party sources are in `/tmp` only.

### Verdict: PASS

All five required fixes are applied, either in my wording or in a replacement text. I checked each replacement: it is
correct and at least as accurate as mine. The optional changes introduce no error and change no statement, proof or
constant.

The other checks also pass:
- Only the passages listed in `REVISIONS.md` changed, and the numbering is unchanged.
- The PDF rebuilds cleanly to 12 pages and matches the committed one up to dates and /ID.
- `code/` is unchanged, and the md5 values in `STATUS.md` match.

No required fix remains.

### Diff check
- `git diff 57eda8f -- paper/continuous-factorization/main.tex` has 9 hunks and changes 12 lines (38, 79, 121, 123,
  138, 176, 177, 363, 368, 409, 428 and 458): 12 insertions and 12 deletions, so every other line keeps its number.
  The word diff has 35 changed segments, each inside one of the 14 items of `REVISIONS.md`.
- **Replay.** `REVISIONS.md` lists 15 old→new pairs (all text before "Suggestions for STATUS.md only"). Applying them to
  the audited draft reproduces the revised `main.tex` byte for byte, and each old text occurs exactly once in the draft.
  So nothing outside the listed passages changed.
- Elsewhere in the paper directory since 57eda8f:
  - added: the two audit reports, their scratch files and `REVISIONS.md`;
  - changed: `STATUS.md` and `main.pdf`;
  - nothing else.

### My required fixes
- **R1, abstract (line 38):** my text, verbatim ✓.
- **R1, "What is new" (line 123):** my text, verbatim ✓.
- **R1, the §1.5 sentence on [CNN22, Remark B.2] (line 121):** replaced by the other audit's text, "… but the right side
  of the bound of [CNN22, Theorem B.1] is, for every horizon, at least a positive constant times
  min{1, |y−x|²(t−s)^{−3/2}}, so it tends to zero only if |y−x| = o((t−s)^{3/4})". **This replacement is correct and at
  least as accurate as mine.** Proof of the bound:
  - Write T = t−s, D = |y−x| and ℓ for the horizon. In the paper's variables, the right side of Theorem B.1 is
    Cℓ^{−(d−2)/2} + C(1+D²/T)e^{cℓD²/T²}(ℓ/T)^{1/2}.
  - If ℓ ≤ 1, the first term is at least C. If ℓ ≥ 1, the second term is at least C·(D²/T)·T^{−1/2} = C·D²T^{−3/2}.
  - So the right side is at least C·min{1, D²T^{−3/2}} for every ℓ. It can tend to zero only if D = o(T^{3/4}).

  My text ("can be made small only when …") made the same claim without the bound; the replacement also gives the reason.
- **R2, Problem 7.3 (line 409):** my text, verbatim, and the last sentence ("What is missing is …") is kept ✓. The new
  §1.5 description of [Sh26] (the other audit's text) cites the same Theorem 1.5, and the two passages agree.
- **R3, §1.3 (line 79):** replaced by the other audit's "four places" text, whose second item is my wording verbatim.
  **This replacement is correct and at least as accurate as mine.** It adds the independence of the noise in disjoint
  time windows (§2.1) as a fourth use, which also covers my optional O2. Both of its claims are correct:
  - The first three uses fail under correlations in time: the annealed kernel, the locality in time of second moments,
    and shear invariance.
  - The fourth survives only for windows farther apart than the range of the correlations, because uncorrelated jointly
    Gaussian restrictions are independent.
- **R4, title of Remark 5.3 (line 363):** replaced by "[An upper bound for the drift exponent in $d=3$]".
  **This replacement is correct and at least as accurate as mine** ("A lower bound in $d=3$").
  - For β > 0 the remark proves ‖Z^{∞,(a)}−Z^∞‖_{L²} ≥ β(‖R‖₁|a|/(4π))^{1/2}(1+O(|a|)), so no exponent above ½ is
    possible.
  - The new title names what is bounded, and it agrees with the remark's last sentence and with Problem 7.4.
  - It no longer suggests that the exponent ⅓ is not sharp.
- **R5, Lemma 2.2 (lines 176–177):** my text, verbatim ✓.

The other audit's required fixes also changed the §1.5 sentence on [Sh26] (line 121). I checked it against [Sh26,
Theorems 1.3 and 1.5] ✓:
- Theorem 1.3 covers the whole weak-disorder region in L^p for some p > 1, with factors on disjoint windows. It gives the
  tilted factorization for all endpoints and the untilted one for |y−x| = o(t−s), without rates.
- Theorem 1.5 shows, for d ≥ 3, that the L¹ form with two infinite, overlapping factors fails at some weak-disorder
  points outside the L² region.

### Optional changes
None of them introduces an error or changes a statement, proof or constant.
- **O1, §2.1 (line 138):** the sentence on the L² convergence of the product series is my O1, and the argument is
  correct. Independence gives ‖(F−F_K)G‖ = ‖F−F_K‖‖G‖ and ‖F_K(G−G_K)‖ = ‖F_K‖‖G−G_K‖, and the projection onto each
  chaos is continuous.
- **O3, line 79:** "For these fields and in this region" ✓.
- **O4, line 368:** "for $d=3$ and $\beta>0$:" only qualifies the remark, since at β = 0 both sides vanish. No constant
  changed ✓.
- **O5, line 458:** the publisher and place of [Nu06] are added. Edition, series, year and DOI are unchanged ✓.
- **[CNN22] numbering note (line 428):** "Theorem and equation numbers are those of the published version; its (4.16) is
  (4.17) in the arXiv version." This matches what I found: (4.16) in the accepted manuscript and (4.17) in arXiv v1 ✓.
- **Kifer's setting (line 79):** the parenthetical "(Gaussian, white in time, fast-decaying spatial covariance)" was
  removed. What remains, "the continuous setting of Kifer [Ki97], to which [HKLN] compare their formula", is correct ✓.
  - The full text of [Ki97] was readable this time. Its forcing is a mean-zero, temporally and spatially homogeneous
    C³-valued Brownian motion with sufficiently fast decreasing spatial covariance, in d ≥ 3. That is Gaussian and white
    in time, so the removed parenthetical was also accurate, and either version is correct.
  - His Theorem 6.1 is an L¹ factorization, under small coupling, uniformly for |y−x| ≤ R(t−s)^{1/2}, with no rate. This
    confirms the unchanged descriptions in §1 (line 50) and §1.5 (line 121): "diffusive scale, without a rate".
  - The abstract's "which is the continuous setting of Kifer" is accurate as a description of the type of model. Kifer
    also assumes spatial C³ regularity, which the paper's bounded φ does not need; no change is needed.

### Numbering
I compared the fresh `.aux` with that of the audited draft. Both have 48 `\newlabel` entries: 43 labels and 5
`tocindent` entries.
- All 43 labels keep their number, anchor and order, and all 17 bibliography keys are identical ✓.
- The only changed title field is that of Remark 5.3 (R4).
- Three labels moved one page later because of the added text: Corollary 3.3 (p. 6→7), Corollary 4.2 (p. 8→9) and
  Problem 7.2 (p. 10→11).

### Compilation
- I built a fresh `/tmp` copy of `main.tex` on its own with four pdflatex passes; all exited 0.
- The log is clean: no warnings, no undefined references or citations, no over- or underfull boxes ✓.
- The PDF has 12 pages ✓. Title and Author are as before, and Creator and Producer are empty ✓.
- The fresh md5 (c11823cb…) differs from the committed one only in /CreationDate, /ModDate and /ID. After masking these,
  the two files are byte-identical (433869 bytes each) ✓.

### `code/`
- `git diff 57eda8f HEAD -- paper/continuous-factorization/code/` is empty.
- `first_order.py` (1942b7bd…) and `first_order_out.txt` (acdd07bd…) have the same md5 values as in 57eda8f.
- The directory holds only these two files: the ignored `__pycache__/` noted in §7 is gone ✓.

### `STATUS.md`
- The revision md5 values at lines 110–111 and 281–282 are 8c3d1489d0c29255d154da5416a74263 and
  07fde04473a6e4750103690818990db1, the same as on disk ✓. The audited-draft values at lines 65–66 and 284–285 are also
  correct ✓.
- The md5 it records for this report (8387f883b9d872d55c32d7c0548a7dae) matched the file before this section was
  appended ✓.
- Its summary of R1–R5 and its table of the chosen texts agree with `REVISIONS.md` and with the diff ✓.
- Optional; no action needed: "48 labels" (line 60) counts the 5 `tocindent` entries, so there are 43 labels.

### Writing rule
- The author line (line 32) and `pdfauthor` (line 5) are unchanged and exactly as required ✓.
- In `main.tex` and in the text of the PDF, the only mention of software agents is the final acknowledgment line ✓.
- I scanned `main.tex`, the PDF text, `STATUS.md`, `REVISIONS.md` and `code/`. They contain no other company, lab or
  product name and no e-mail address ✓.

### Remaining required fixes
None.

### Re-review log
- md5 of the revision files checked against the stated values; `REVISIONS.md` read.
- Diff, word diff and replay of the listed replacements checked.
- Each changed passage checked for content: R1–R5, the [Sh26] sentence and the optional items, including [Ki97] in full.
- Fresh build, PDF comparison, label comparison, `code/`, `STATUS.md` and the writing rule checked.
- 19:22 UTC md5 values re-checked; section appended; verdict PASS.
