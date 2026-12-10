STATUS (2026-12-10 05:22 PT): second pass VERIFIED (hostile B + blind B + level-2 blind B2): Problem prob:gauss answered positively — the Gaussian L^p Poincaré inequality with constant 1 holds in every dimension for p ∈ [p₀, 2) (Ehrhard reduction + a 1D theorem near p = 2); explicit p₀ = 2 − 10⁻⁶ one pass. N205 PARTIAL (stronger). See AUDIT.md.

STATUS (2026-12-09 06:14 PT): VERIFIED (hostile A + blind A): A2 (x_1 strict local minimizer uniformly in n; radius 1/3), A7 (κ_{p,n} = 1 near p = 2 in each fixed n), A5 (κ_p < 1 on [1, 1.1122], certified twice), A1; ceiling implicit in INV18 §3.2; Boolean case a corollary. N205 PARTIAL (modest); open: sup_n p_n < 2.
# Target poincare-cube-lp — sharp constant in the L^p Poincaré inequality on the cube, 1 < p < 2 (problem N205)

Status: STILL OPEN (literature check December 2026, `problems/N205-.../problem.tex`). Attack launched 2026-12-09.
Claim tags: [proved] (pointer to a written proof), [conditional on X], [numerical] (evidence only), [failed], [to prove].
Related: N206 (the endpoint p = 1) — not worked on here.

## 1. Source (verbatim)
P. Ivanisvili, F. Nazarov, A. Volberg, *Hamming cube and martingales*, C. R. Math. Acad. Sci. Paris 355 (2017), no. 10,
1072–1076, DOI 10.1016/j.crma.2017.09.013 (no arXiv version exists — checked with the arXiv API; text in `data/pdf/P117.txt`).
Section 4 "Questions", second paragraph, p. 1075:

> Our other question concerns the sharpness of the constant $s_{p'}$ in Theorem 1.1. We definitely know that when $p \to 1$, it
> is not sharp. This can be understood via Talagrand's inequality, see [9] or from [2], [1]. But when $p \to 2$ our constant seems
> to be pretty good.

The complete sentence beginning "But when p → 2 our constant seems to be" is: **"But when $p \to 2$ our constant seems to be
pretty good."** It is the last sentence of the paper (nothing follows before the references).
Note on the source attribution in the task message: the sentence is NOT in the companion paper *Square functions and the Hamming
cube: duality* (Discrete Analysis 2018:1, arXiv:1706.01930 = INV18); both arXiv versions v1, v2 were downloaded to /tmp and
searched. INV18 contains the same theorem (Thm 1.1) and the discussion of $c_p$ in §3.5 ("Sobolev inequalities").

Theorem 1.1 (CRAS eq. (3), p. 1073; INV18 Thm 1.1): for $1<p\le 2$, $n\ge1$, $f:\{-1,1\}^n\to\mathbb R$,
$s_{p'}(\mathbb E|f|^p-|\mathbb Ef|^p)^{1/p}\le(\mathbb E|\nabla f|^p)^{1/p}$, $p'=p/(p-1)$, $s_q$ = smallest positive zero of
${}_1F_1(-\frac q2,\frac12,\frac{x^2}2)$.

## 2. Notation and precise statement
- $\mathbb E f=2^{-n}\sum_x f(x)$; $\partial_jf(x)=\frac{f(x)-f(S_jx)}2$; $|\nabla f|^2=\sum_j(\partial_jf)^2=\sum_{y\sim x}(\frac{f(x)-f(y)}2)^2$.
- $N_\alpha={}_1F_1(-\frac\alpha2,\frac12,\frac{x^2}2)$ solves $N''-xN'+\alpha N=0$, $N(0)=1$, $N'(0)=0$; $s_\alpha$ its smallest positive
  zero; $N_2=1-x^2$, $s_2=1$; $s_\alpha$ decreasing in $\alpha$ (INV18 Lemma A.1).
- $R_p(f)=\mathbb E|\nabla f|^p/(\mathbb E|f|^p-|\mathbb Ef|^p)$ for non-constant $f$ (denominator $>0$ by strict convexity).
  $c_p=\kappa_p^p=\inf_{n,f}R_p(f)$ ($c_p$ is INV18's notation, §3.5). $\delta:=2-p$.
- **Trivial two-sided bound.** $f=x_1$: $|\nabla f|\equiv1$, $|f|\equiv1$, $\mathbb Ef=0$, so $R_p(x_1)=1$. Hence
  $$s_{p'}\le\kappa_p\le1\qquad(1<p<2),$$
  and since $s_{p'}\to1$, **$\kappa_p/s_{p'}\to1$ as $p\to2$ holds automatically.** The problem sheet's weak form ("or at least
  $\kappa_p/s_{p'}\to1$") is therefore trivial. The meaningful questions are:
  - **(Q1)** Is $\kappa_p=s_{p'}$ for $p$ close to 2?
  - **(Q2)** First-order sharpness: is $\lim_{p\to2}(1-\kappa_p)/(1-s_{p'})=1$? Here $1-s_{p'}=\sigma\delta+O(\delta^2)$,
    $\sigma=\frac12\big(e^{1/2}\int_0^1e^{-t^2/2}dt-1\big)=\frac12\big(\sqrt{e\pi/2}\,\mathrm{erf}(1/\sqrt2)-1\big)=0.2053430673\ldots$
    (`constructor_A.md` §1).
  - **(Q3)** Determine $\kappa_p$. Natural conjecture from our numerics: $\kappa_p=1$ on an interval $[p_*,2)$ (then the answer to
    Q1, Q2 is NO: $s_{p'}$ is not sharp near 2, not even to first order).
- Interpretation fixed: "for all n" (dimension-free), real-valued $f$, uniform measure, the INV gradient normalization above.

## 3. Known results (exact constants)
- $\kappa_p\ge s_{p'}$ (Thm 1.1); $\kappa_2=1$ (Poincaré); $s_{p'}\ge\sqrt{2/p'}=\sqrt{2(p-1)/p}$ (INV18 Lemma A.2, "precise when
  $p\to2$" only to zeroth order: $\sqrt{2/p'}=1-\delta/4+O(\delta^2)$ vs $s_{p'}=1-0.2053\delta+O(\delta^2)$).
- $T_p$ := best constant in $T_p\mathbb E|f-\mathbb Ef|^p\le\mathbb E|\nabla f|^p$. INV18 §3.5: $c_p\le T_p$ and $2c_p\ge T_p$ (via
  $2|x-1|^p-|x|^p+1\ge p(1-x)$). Ben-Efraim–Lust-Piquard (PTRF 141 (2008)), as quoted in INV18 (1.4):
  $\frac2\pi\|f-\mathbb Ef\|_p\le\|\nabla f\|_p$, $1\le p\le2$, i.e. $T_p\ge(2/\pi)^p$. Hence $\kappa_p^p=c_p\ge\frac12(2/\pi)^p$.
  (INV18 writes "$T_p\ge 2/\pi$" and "$T_p\ge\max\{2/\pi,s_{p'}\}$"; the correct powers are $(2/\pi)^p$, $s_{p'}^p$.)
- $T_p>0$ for all $p\ge1$ (Talagrand); $c_p=0$ for $p>2$ (INV18 (Latala)); $c_1=T_1$, conjectured $=\sqrt{2/\pi}$ (N206).
- Gaussian analogue (INV18 §3.5.2, by the CLT): $s_{p'}^p(\int|f|^p d\gamma-|\int f d\gamma|^p)\le\int|\nabla f|^pd\gamma$ on
  $(\mathbb R^n,\gamma_n)$; best constant $\kappa_p^G$ unknown. **CLT gives $\kappa_p\le\kappa_p^G$.** At $p=1$ the Gaussian sharp
  constant for $\|f-\mathbb Ef\|_1$ is $\sqrt{2/\pi}$ (Ledoux; half-space indicators).
- Upper bounds in the literature: none found beyond $\kappa_p\le1$ (OpenAlex citing works of both papers, arXiv search through
  Nov 2026; `constructor_A.md` §7). Context only: an unrefereed 2026 preprint claims the $p=1$ endpoint constant
  $\sqrt{\pi/2}$ (N206), i.e. $\kappa_1=\sqrt{2/\pi}$.
- Davis (Duke Math. J. 43 (1976)): $\|B_\tau\|_p\le s_p\|\tau^{1/2}\|_p$ sharp, $s_p>1$ for $p<2$. This is the martingale inequality
  behind the INV method, and it caps that method at $1/s_p$ (`constructor_A.md` §3).

## 4. Case split
- (A) $p\to2$: decide between $1-\kappa_p\asymp\delta$ and $1-\kappa_p=o(\delta)$ (or $\kappa_p=1$). Upper bounds need test functions
  with $R_p<1$; any **lower** bound beating $s_{p'}$ needs a new proof for all $f$, all $n$.
- (B) $p\to1$: $\kappa_p<1$ via Gaussian-limit (smoothed half-space) functions; certified on $[1,1.1122]$ (K3).
- (C) Crossover $p_*$ where test functions stop beating 1 (numerically $p_*\approx1.1156$, the 1D Gaussian crossover; finite-$n$
  symmetric classes cross at $1.075$ ($n=200$) … $1.1124$ ($n=4000$); see `constructor_A.md` §6).
- (D) Structure: local minimality of the dictator; Boolean $f$; symmetric (Gaussian-type) $f$; mixtures.

## 5. Forbidden / false routes
- Claiming "$\kappa_p/s_{p'}\to1$" as progress: trivial (§2).
- Linear $f=\sum a_ix_i$: $R_p=1/\mathbb E|f|^p\ge1$; affine $c+x_1$: $R_p=1/\varphi(c)\ge1$ (Clarkson). Small perturbations of $x_1$
  cannot beat 1 (dictator is a strict local minimizer, `constructor_A.md` §2). Products $x_1g(x')$: $R_p\ge1$ trivially.
- Two-point route with $M(x,y)=|x|^p-y^p$ (would give $\kappa_p=1$ via CRAS Thm 1.4): $M$ violates CRAS (8) at $x=0,a=1,b=-y$,
  $|y|$ small. Naive induction on dimension with hypothesis $\kappa=1$ fails for the same reason.
- Any two-point/Bellman function $M(f,|\nabla f|)$ satisfying CRAS (8) proves at most $\kappa\le1/s_p$ ($s_p$ = Davis' constant), and
  $1/s_p=1-\sigma\delta+O(\delta^2)$: the INV method can neither reach $\kappa_p=1$ nor improve $s_{p'}$ at first order
  (`constructor_A.md` §3, proved). Improving $s_{p'}$ needs information beyond the pair $(f,|\nabla f|)$.
- Davis-extremal stopped random walks $X_\tau$ beat the martingale square function but not the cube gradient: $R_p(X_\tau)\ge1$
  numerically (`constructor_A.md` §6).
- First-order-in-$\delta$ expansions of $R_p(f)$ for fixed $f$ are not uniform in $f$ (gradient spikes); they are heuristics only.
  They become rigorous in each fixed dimension by compactness (`constructor_A.md` §2b), but not uniformly in $n$.
- Numerics are evidence only; symmetric-function computations at finite $n$ are rigorous upper bounds only when evaluated exactly.

## 6. Claims ledger
(constructor A writes proofs in `constructor_A.md`; the coordinator copies verified status here.)
Status as claimed by constructor A (not yet audited or blindly reconstructed):
- K1 [proved, constructor_A §1] $1-s_{p'}=\sigma\delta+O(\delta^2)$, $\sigma=\frac12(F(1)-1)=0.2053430673\ldots$,
  $F(1)=\sqrt{e\pi/2}\,\mathrm{erf}(1/\sqrt2)$.
- K2 [proved, constructor_A §2] Dimension-free strict local minimality of $x_1$: $R_p(x_1+g)\ge1$ (equality iff $g=0$) whenever
  $\hat g(\{1\})=0$, $\|g\|_\infty\le\eta_p$, $\max|\nabla g|\le\eta_p$ ($\eta_p\ge0.43$ certified at sample $p$; $\eta=0.3$ uniformly near
  $p=2$). Second variation $\frac p2\sum_S\hat g(S)^2(|S|-(p-1)-\delta\mathbf 1_{1\in S})$.
- K2b [proved, constructor_A §2b] For each fixed $n$: $\kappa_{p,n}=1$ for $p\in[p_n,2)$ (first-order Jensen test on the $p=2$
  extremals, then K2 and compactness). So a failure of $\kappa_p=1$ near $p=2$ needs $n\to\infty$.
- K3 [proved by certified computation, constructor_A §5] $\kappa_p<1$ for all $p\in[1,1.1122]$; explicit $U(p)$, e.g.
  $U(1.1)\le0.9915$, by symmetric rational test functions on $n=1000,4000$ with interval arithmetic.
- K3b [proved, constructor_A §3] The two-point method (8) caps at $1/s_p=1-\sigma\delta+O(\delta^2)$.
- K3c [proved for $p\ge2\log_2\frac32\approx1.170$ via Kahn–Park; for $1\le p<1.170$ conditional on arXiv:2602.20462] Boolean
  ($\pm1$-valued) $f$: $R_p\ge1$. [numerical] the same for all two-valued $f$.
- K4 [numerical] $\min R_p=1$ (dictator) for $p\ge1.12$ in all tested classes: all $f$ on $n\le8$, block mixtures, symmetric $f$ up
  to $n=4000$, 1D Gaussian, stopped random walks; $p_*\approx1.1156$.
- K5 [conjecture] $\kappa_p=\min(1,\kappa_p^G)$; hence $\kappa_p=1$ on $[p_*,2)$ and Q1, Q2 have negative answers. Smallest missing
  lemma: $\mathbb E|f|^p-|\mathbb Ef|^p\le\mathbb E|\nabla f|^p$ for $p\in[p_0,2)$, all $n$, all $f$ (uniformity of K2b in $n$); it
  cannot come from (8) alone (K3b).
