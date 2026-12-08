# Target smooth-backward-uniqueness — backward uniqueness for smooth $\mathcal G$ (P134-Q2)

Status: literature verdict STILL OPEN (`catalog/openness/F_operators_pde.md`, block P134-Q2). Launched 2026-12-06.
Claim tags: [proved] (pointer to written proof, audit pending unless stated), [conditional on X], [numerical], [failed], [to prove].

## 1. Source (verbatim)
F. Nazarov, K. Zumbrun, *Instantaneous smoothing and exponential decay of solutions for a degenerate evolution equation with
application to Boltzmann's equation*, arXiv:2203.14862 (Kinet. Relat. Models 15 (2022) 729–752), §5 "Discussion and open problems",
2nd paragraph (TeX `data/src/P134/main.tex`, l. 1785–1786; v1 PDF p. 18):

> A related very interesting open problem, moving toward construction of full heteroclinic orbits, is the question of backward
> uniqueness of solutions of \eqref{maineq}, i.e., whether $L^\infty(0,+\infty)$ solutions agreeing on $t\geq t'>0$ must agree on $t>0$.

Setting (§1, l. 432–444): $\mathbb H$ separable Hilbert space; $A$ bounded self-adjoint (case of interest: one-to-one, not boundedly
invertible); (1.1) $\frac{d}{dt}(Ax)=-x+\mathcal G(x)$; (1.2) $\mathcal G\in C^\infty$, $\mathcal G(0)=0$, $\sup_x\|D_x\mathcal G\|\le\frac14$,
$\sup_x\|D^k_x\mathcal G\|<\infty$ for all $k$. Weak $L^2_{loc}$ solution: $x\in L^2_{loc}(0,\infty;\mathbb H)$, $Ax\in H^1_{loc}$, (1.1) in $L^2_{loc}$.
Remark 1.2 (l. 466–477): $\frac14$ may be replaced by any $\gamma<1$ "with essentially no change" (footnote sketch only).

## 2. Precise statement attacked
**Q2.** Let $A$ be bounded self-adjoint on a real separable $\mathbb H$ and let $\mathcal G$ satisfy (1.2). If $x_1,x_2\in L^\infty(0,\infty;\mathbb H)$ are
weak $L^2_{loc}$ solutions of (1.1) with $x_1=x_2$ a.e. on $(t',\infty)$, must $x_1=x_2$ a.e. on $(0,\infty)$?
Interpretation fixed: no smallness of $\|x_i\|_\infty$ is imposed (under global (1.2) NZ Thm 1.3 needs none); "small" versions are noted where used.
Sub-questions: (a) $A$ indefinite (kinetic multiplier $\xi_1/\langle\xi\rangle$); (b) $A\ge0$, $D\mathcal G$ not self-adjoint; (c) regularity classes of
$\mathcal G$ between Lipschitz and $C^\infty$ (C¹, C^{1,α}); (d) the Boltzmann-type case $\mathcal G(x)=B(x,x)$ (NZ Remark 1.1: (1.2) holds for small $x$).

## 3. Known results (exact statements; sources checked)
- NZ Thm 1.3 (l. 481–493): under (1.2), every weak $L^2_{loc}$ solution in $L^\infty(0,\infty)$ is $C^\infty$ on $(0,\infty)$, $|x^{(k)}(t)|\le Ct^{-k}$ ($0<t<1$),
  $\le Ce^{-ct}$ ($t\ge1$); $A$ only bounded self-adjoint (no sign). Lemma 2.3 (`2.1lem`): $\frac{d}{dt}\langle Ax,x\rangle=2\langle (Ax)',x\rangle$.
  Lemma `techlem`/Cor. `techcor` (l. 566–620): the ODE-inequality device used in all their estimates (valid for indefinite $A$).
- NZ §5 (l. 1790–1794): forward uniqueness for small $L^\infty$ solutions, Lipschitz $\mathcal G$ with small constant. NZ Lemma `Tbds` /
  Remark 3.6: linear homogeneous case ($\mathcal G=0$): uniqueness forward and backward.
- Project, verified (`targets/backward-uniqueness/AUDIT.md`, paper `paper/backward-uniqueness/main.tex` Thm 1.3 = `thm:bu`):
  (a) $A$ closed range, Lip<1 ⇒ BU; (b) $A\le0$, Lip<1 ⇒ BU (all weak solutions); (c) $A\ge0$ injective, $\mathcal G$ linear, $\|\mathcal G\|<1$ ⇒ BU;
  (d) $A\ge0$ injective, $\mathcal G\in C^2$, $D\mathcal G$ self-adjoint, $\sup\|D\mathcal G\|<1$ ⇒ BU among $C^1$ solutions (so under (1.2) with self-adjoint $D\mathcal G$).
- Project counterexamples (Lipschitz, any $\gamma$): spiral (compact diagonal $A$), transport ($A=M_s$, kinetic multiplier, compact variant). Their
  $\mathcal G$ is never differentiable at 0; spirals with finite extinction force $\int_0\beta(r)^2dr/r=\infty$ ⇒ no $C^{1,\alpha}$ (paper Prop `prop:smooth`).
- Reduction for $A\ge0$ (constructor_B R5.4): Q2 ⇐ ML (linear eq. $(Ae)'=-(I-P(t))e$, $P\in C^1$, $\|P\|\le\gamma$, non-self-adjoint, $e(b)=0$ ⇒ $e\equiv0$);
  ML fails for $P\in C^1([a,b))\cap C^\beta([a,b])$, $\beta<1$ (Prop 5.5). ML for $C^1$ $P$: open.

## 4. Case split and tractability
1. $\mathcal G$ real-analytic (uniform radius) — tractable via time-analyticity of bounded solutions; covers indefinite $A$ and bilinear $\mathcal G$.
2. $\mathcal G$ linear, $A$ indefinite — tractable (Paley–Wiener + Phragmén–Lindelöf).
3. $A\ge0$, general $C^\infty$ $\mathcal G$ ⇐ ML for $C^1$ couplings: hard (skew part of same order as principal part).
4. Indefinite $A$, general $C^\infty$ $\mathcal G$: hard. 5. $C^\infty$ counterexample: must be non-analytic and flat at $t'$ (see ledger).

## 5. Forbidden / false routes
- Log-convexity (frequency function) fails for non-self-adjoint $D\mathcal G$ even in the autonomous linear case: the skew term gives $N'\lesssim\gamma N^2$,
  which allows $N\to\infty$ in finite time. Do not try to close it with Cauchy–Schwarz alone.
- Spiral mechanisms cannot give $C^{1,\alpha}$ (paper Prop `prop:smooth`); the transport curve of Thm `thm:further`(a) is not realisable by any
  $\mathcal G$ differentiable at 0 (constructor_B P5.1).
- Entire $\mathcal G$ on $\mathbb H_{\mathbb C}$ with globally bounded $D\mathcal G$ is affine (Liouville): complex-time arguments must be local.
- Finite-dimensional or closed-range $A$: BU trivial (paper Prop `prop:closed`).

## 6. Claims ledger
- S1 [to prove] Analytic smoothing: under (1.2) and $\|D^l\mathcal G(z)\|\le C_{\mathcal G}\,l!\,\rho^{-l}$ ($l\ge2$, $\|z\|\le\|x\|_\infty$), every bounded weak solution
  is real-analytic on $(0,\infty)$, any bounded self-adjoint $A$.
- S2 [to prove] BU for such $\mathcal G$ (any $A$); S3 [to prove] bilinear $\mathcal G=B(x,x)$, small solutions (Boltzmann form).
- S4 [to prove] linear $\mathcal G$, any bounded self-adjoint $A$ (incl. indefinite, non-injective), all weak $L^2_{loc}$ solutions.
- S5 [open] ML for $C^1$ couplings ($A\ge0$); general $C^\infty$ $\mathcal G$.

## 7. Ledger updates
- 2026-12-06 — constructor A (`constructor_A.md`), all audit pending:
  - S1 → Thm A [proved]: $\|x^{(k)}(t)\|\le\sqrt2\varepsilon K\,k!\,Q^{k-1/2}k^{-3/2}t^{-k}$, $K=\frac{1+\gamma}{1-\gamma}$, $Q=40+12800\zeta(\frac32)^2K^2(\varepsilon/\rho)^2(1+C_{\mathcal G}/\rho)^2$; uses only NZ Thm 1.3 (qualitative).
  - S2 → Cor B, B′ [proved] (B′: analyticity only on a ball of radius $r$ gives uniqueness back to the time both tails enter the ball).
  - S3 → Cor C [proved]: $\mathcal G_0$ analytic near 0 with $\|D\mathcal G_0(0)\|<\frac14$; for $B(x,x)$: $\operatorname{ess\,sup}\|x_i\|<1/(48\|B\|)$.
  - S4 → Thm L [proved] (Fourier–Laplace, double-sector resolvent bound $\|(I+i\zeta A)^{-1}\|\le1/|\cos\arg\zeta|$, Phragmén–Lindelöf, Liouville).
  - New [proved]: any counterexample under (1.2) has flat extinction, $\mathcal G$ failing (2.1) near the common tail, and a $C^\infty$ linearized coupling through $t'$.
  - S5 → reduced to ML$_\infty$ [open] (linear, $C^\infty$ non-self-adjoint coupling, any sign of $A$). Conjecture D (Dini threshold) [conjecture]. No smooth counterexample found [failed].
- 2026-12-06 06:19 PT — hostile audit VALID (Remark (ii) wording fix) + blind reconstruction VALID ⇒ Theorem A, Cor. B, B′, C, Theorem L
  **verified (passed hostile audit and blind reconstruction)**; novelty NEW AS FAR AS WE CAN TELL. Paper launched (paper/smooth-backward-uniqueness/).

## Second pass (2026-12-08): verdict
Constructor B: Theorem A_M, Corollary B_M and the example class VERIFIED (hostile B + blind B); B′_M, C_M, P_M, M♯ hostile only. N181 stays PARTIAL (stronger). See AUDIT.md.
