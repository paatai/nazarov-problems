# Target gef-normality — asymptotic normality of linear statistics of GEF zeros for rough test functions (P064-Q1/Q2/Q3 = P067-Q1/Q2/Q3)

Status: literature verdict STILL OPEN for all three (`catalog/openness/C1_random_zeros.md`, blocks P064-Q1/Q2/Q3).
Locked note. Claim tags: [proved] (pointer to written proof), [conditional on X], [numerical], [failed], [to prove].

## 1. Source (verbatim)
**P064.** F. Nazarov, M. Sodin, *Fluctuations in random complex zeroes: asymptotic normality revisited*, IMRN 2011, no. 24,
5720–5759, arXiv:1003.4251. TeX `data/src/P064/main.tex`. §1.4 "Few questions", p. 4 (TeX l. 369–376):
> We do not know whether asymptotic normality holds for all functions $h\in C^1_0$, or whether the condition
> $R^\alpha\sigma(R,h)\to\infty$ is already sufficient for asymptotic normality of linear statistics associated with a
> $C^\alpha_0$-function. Also, we believe that the assertion of Theorem~\ref{thm_normality} can be extended to functions
> $h\in C^{\alpha}\cap L^2_0$ with $-1<\alpha<0$ but our current techniques seem insufficient to handle this case properly.

**P067.** F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, Proc. ICM 2010 (Hyderabad), Vol. III,
1450–1484, arXiv:1003.4237. TeX `data/src/P067/ICM2010-final.tex`, §1.3.3 "Comments and questions", p. 6 (l. 370–376): the
same sentences, with "$r^{2\alpha}\operatorname{Var} n(r,h)\to\infty$". In P067 the theorem being extended includes $\alpha=0$:
"$C^0_0$ = bounded compactly supported measurable functions" (l. 309–317).

## 2. Precise statements (notation fixed here)
$F(z)=\sum_k\zeta_kz^k/\sqrt{k!}$ (GEF), $\mathcal Z_F$ its zero set (intensity $1/\pi$), $F^*(z)=e^{-|z|^2/2}F(z)$,
$\bar U=\log|F^*|+\gamma/2$ (mean zero). For real $h\in L^1\cap L^2(\mathbb R^2)$: $n(R,h)=\sum_{a\in\mathcal Z_F}h(a/R)$,
$\bar n=n-\mathbb E n$, $\sigma(R,h)^2=\operatorname{Var}n(R,h)$, $\hat h(\lambda)=\int h(x)e^{-2\pi i\langle\lambda,x\rangle}dA(x)$.
"Normal" = $\bar n(R,h)/\sigma(R,h)\Rightarrow N(0,1)$ as $R\to\infty$. $C^\alpha_0$ ($0<\alpha\le1$): compactly supported,
$[h]_\alpha=\sup_{x\ne y}|h(x)-h(y)|/|x-y|^\alpha<\infty$. $C^0_0$: bounded measurable compactly supported.
- **Q1.** Is every real $h\in C^1_0$, $h\not\equiv0$, normal?
- **Q2.** For $0<\alpha\le1$ (and, in the P067 framing, $\alpha=0$): does $R^\alpha\sigma(R,h)\to\infty$ imply normality for real
  $h\in C^\alpha_0$? (For $\alpha>1$ the answer is trivially yes: NS Cor. 1.3.)
- **Q3.** $C^\alpha$ for $-1<\alpha<0$ is not defined in the sources. Three readings are fixed. Here $p:=2/|\alpha|\in(2,\infty)$, and
  $\sigma>R^{-\alpha+\epsilon}$ for all large $R$ is NS's hypothesis.
  - (Z) [literal; the openness block's reading]: $h\in L^2\cap B^\alpha_{\infty,\infty}(\mathbb R^2)$ (Hölder–Zygmund, defined by Littlewood–Paley
    pieces), compactly supported. Does $\sigma>R^{-\alpha+\epsilon}$ imply normality?
  - (L): the same with $C^\alpha$ replaced by $L^p$.
  - (wL): the same with $C^\alpha$ replaced by the weak space $L^{p,\infty}$.
  
  Both $L^p$ and $L^{p,\infty}$ embed in $B^{-2/p}_{\infty,\infty}=B^\alpha_{\infty,\infty}$; also $|x|^\alpha\psi\in L^{p,\infty}$. Scaling: the
  natural threshold for $L^p$-type $h$ is $\sigma\approx R^{2/p}=R^{-\alpha}$.

## 3. Known results (verified in the TeX)
- NS Thm 1.1 [thm_variance] (P064 l. 293–302): $\operatorname{Var}n(R,h)=R^2\int|\hat h|^2M(\lambda/R)\,dA$, where
  $M(\lambda)=\pi^3|\lambda|^4\sum_{a\ge1}a^{-3}e^{-\pi^2|\lambda|^2/a}\simeq\min(|\lambda|^4,1)$. Eq. [eq_variance] (l. 305–308) gives $\sigma\gtrsim c(h)R^{-1}$.
- NS §2.2 corollaries: [cor_Var_A] $V\lesssim R^2\|h\|_2^2$; [cor_Var_B] $V\lesssim R^{-2}\|\Delta h\|_2^2$;
  [cor_Var_C] $V\gtrsim R^{-2}\|\Delta(h*\chi_R)\|_2^2$; [remark-var] $\operatorname{Var}\int g\,U\lesssim\|g\|_2^2$ (l. 634–680).
- NS Thm 1.2 [thm_normality] (l. 346–353): $h\in C^\alpha_0$, $\alpha>0$, and $\sigma(R,h)>R^{-\alpha+\epsilon}$ for all large $R$ imply normality.
  Cor 1.3: normal whenever $\alpha>1$. Footnote (l. 318–323): the Sodin–Tsirelson CLT ($C^2_0$) extends to $W^2_2$.
- NS §4 [lemma_estimate_h_g], [lemma_L2estimate_h_g] (l. 1040–1110). With $h_L=h*\chi_R$ and $h_H=h-h_L$:
  $\|h_H\|_\infty\lesssim\|h\|_{C^\alpha}R^{-\alpha}$, $\|\Delta h_L\|_\infty\lesssim\|h\|_{C^\alpha}R^{2-\alpha}$, $\|h_H\|_2^2\lesssim R^{-2}V$, $\|\Delta h_L\|_2^2\lesssim R^2V$.
- NS §5 [thm-abnormal] (l. 1692–1775): $|x|^\alpha\psi$ with $0<\alpha<1$ has $R^\alpha\sigma\to$ a positive limit and is abnormal; $\log^-|x|$ is abnormal (l. 1651–1690).
- P063 = Nazarov–Sodin, *Clustering of correlation functions for random complex zeroes*, CMP 310 (2012), arXiv:1005.4113.
  Numbering follows the arXiv TeX (`data/src/P063/main.tex`):
  - Thm 1.3 [thm-multipl]: $\rho_k\le C_k$.
  - Thm 1.4 [thm_main]: additive clustering.
  - Claim 3.3 [claim-key] (l. 893–909): exponential decorrelation of functionals $\sum[\alpha_if(z_i)+\beta_if'(z_i)]$ over two
    groups at distance $d\ge\Delta(k)$.
  - Claims 4.1–4.4: truncated functions; $|s_k(h)|\le C_k\|h\|_\infty^kA(\mathrm{spt}\,h)$.
  - Thm 1.5 [thm_norm]: bounded $h$ with $\sigma\ge R^\delta$ is normal (uses Janson 1988).
- Krishnapur–Yogeshwaran 2026 (Indian J. Pure Appl. Math., arXiv:2411.08848v2): their Hölder-class CLT still needs
  $\operatorname{Var}\ge CL^{-2\alpha+\varepsilon}$. Zhu–Guo arXiv:2610.23697 prove sum rules, not a CLT.
- Openness block's own reduction: $h\notin W^2_2$ implies $R\sigma\to\infty$, so Q1 is Q2 at $\alpha=1$ restricted to $C^1$. Test case:
  $|x|\psi$ with $\sigma^2\asymp R^{-2}\log R$.

## 4. Case split / sub-questions
- **S1 (Q2 for all $\alpha\in[0,1]$, hence Q1).** Target: the variance-controlled cumulant bound
  $|\kappa_k(n(R,h))|\le C_k[h]_\alpha^{k-2}R^{-\alpha(k-2)}\sigma^2$.
  Route: NS low/high split, plus a mixed clustering lemma for joint cumulants of the potential $\bar U$ and the zero counting
  measure (Lemma M). Steps: weighted Kac–Rice formula; Gaussian density comparison driven by P063 Claim 3.3; log-singularity
  majorant; Ursell induction; Hölder trick. Tractable.
- **S2 (Q1, $W^2_2$ part).** Sodin–Tsirelson plus the NS footnote, or the S1 machinery plus truncation of $\Delta h$.
- **S3 (Q3 (L), (wL)).** Truncation at height $R^{2/p}$, the zeros-only cumulant bound in $L^k$, and Janson 1988. Tractable.
- **S4 (Q3 (Z)), disproof.** $B^\alpha_{\infty,\infty}$ allows bumps $A\cos(Nx_1)\phi(Rx)$ with $A=N^{|\alpha|}\gg R^{|\alpha|}$. At scale $R$ their
  statistic is a sum over $O(1)$ zeros with asymptotically i.i.d. phases, hence non-Gaussian. A line singularity $|x_2|^\beta$
  keeps $\sigma\ge R^{-\alpha+\epsilon}$ at every $R$.
- **S5 (sharpness of (wL)).** $|x|^{-s}\psi$, $0<s<1$: abnormal with $\sigma\asymp R^s$.

## 5. Forbidden / false routes
- **NS Bernstein blocks at the critical scale.** They need a block size $s$ with $s=o(R^\alpha\sigma)$ and $s\gg\sqrt{\log R}$ (almost
  independence). When $R^\alpha\sigma\to\infty$ slowly, the block containing the worst singularity carries a fixed fraction of the
  variance and Lindeberg fails.
- **Cumulant bounds through $\|h\|_\infty$ or $\|h\|_k$ alone** (P063 Claim 4.4 type). These give $|\kappa_k|\lesssim R^2\|h\|^k$, which
  ignores hyperuniformity ($\sigma^2\ll R^2\|h\|_2^2$). They are useless unless $\sigma\ge R^\delta$.
- **Finite-range approximation of $F^*$ with range $\sqrt{\log R}$.** It loses log powers at $\sigma=R^{-\alpha}\cdot$(slowly growing).
- **Q2 counterexamples from sparse point singularities $\sum c_j|x-x_j|^\alpha\psi_j$ with $R^\alpha\sigma\to\infty$** (the openness block's
  suggested angle). These are excluded if S1 holds.
- **Q3 (Z) by truncation at height $R^\gamma$.** This fails: a $B^\alpha_{\infty,\infty}$ function can put height $\gg R^{|\alpha|}$ at scale $1/R$, and
  truncating it removes most of the variance.
- **$M\le 1/\pi$ is false.** Numerically $\max\pi M\approx1.039$. Use only $M\simeq\min(|\lambda|^4,1)$ and $M(\infty)=1/\pi$.

## 6. Claims ledger (initial)
- C1 [to prove] Lemma M (mixed clustering). For bounded compactly supported real $g,\phi$ and $k\ge2$:
  $|\kappa_k(\int g\bar U\,dA+\sum_a\phi(a))|\le C_k(\|g\|_k^k+\|\phi\|_k^k)$, with $C_k$ absolute.
- C2 [to prove] Theorem C. Let $0\le\alpha\le1$ and $h\in C^\alpha_0$ real. Then
  $|\kappa_k(n(R,h))|\le C_k[h]_\alpha^{k-2}R^{-\alpha(k-2)}\sigma^2$ for $k\ge3$, so $R^\alpha\sigma\to\infty$ implies normality. This would answer Q2 for
  $\alpha\in(0,1]$; at $\alpha=0$ (with $[h]_0:=2\|h\|_\infty$) it gives: bounded $h$ with $\sigma\to\infty$ is normal.
- C3 [to prove] Corollary (Q1). Every real compactly supported Lipschitz $h\not\equiv0$, in particular every $h\in C^1_0$, is normal.
- C4 [to prove] Theorem L. For $2<p<\infty$, $h\in L^p$ compactly supported and $\liminf R^{-2/p}\sigma>0$ imply normality.
  Theorem wL. $h\in L^{p,\infty}$ compactly supported and $R^{-2/p}\sigma\to\infty$ imply normality.
- C5 [to prove] Sharpness. $|x|^{-s}\psi$ with $0<s<1$ has $R^{-s}\sigma\to c>0$ and is abnormal.
- C6 [to prove] Theorem Z. For every $\alpha\in(-1,0)$ there is a real compactly supported $h\in L^2\cap B^\alpha_{\infty,\infty}$ with
  $\sigma(R,h)\ge R^{-\alpha+\epsilon}$ for all large $R$ that is not normal, so Q3 fails in reading (Z).

## 7. Ledger updates
- (constructor A, see `constructor_A.md`) — to be filled by the coordinator after audit.
