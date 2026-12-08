STATUS (2026-12-08, constructor A, final for this pass): note locked. Constructor A claims a full proof of the main statement S1 (all t>0 with t/r→0, both tails) in `constructor_A.md` [proved, audit pending]. Ledger in §6.

# N077 = P067-Q7 — Tsirelson's moderate deviations for smooth linear statistics of GEF zeros under t/r → 0 (locked note)

Claim tags: [proved] (pointer to a written proof; audit and blind reconstruction pending unless stated), [conditional on X],
[numerical] (evidence only), [failed], [to prove], [cited] (published theorem, hypotheses checked), [not verified].

## 1. Source (verbatim, exact location)

F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, Proc. ICM 2010 (Hyderabad), Vol. III, 1450–1484;
arXiv:1003.4237. §1.4.4 "Moderate deviations for smooth linear statistics", p. 9 of the arXiv v1 PDF; TeX
`data/src/P067/ICM2010-final.tex`, lines 544–567 (theorem l. 546–559, question l. 566–567):

> Here is a recent result of Tsirelson~\cite{Tsirel}:
> **Theorem 1.4** Let $h\in C^2_0$. Then
> $\log \mathbb P \bigl\{ rn(r, h) > t \sigma \|\Delta h\|_{L^2} \bigr\} =(1+o(1)) \log \Bigl( \frac1{\sqrt{2\pi}} \int_t^\infty e^{-x^2/2}\, {\rm d}x \Bigr)$
> and
> $\log \mathbb P \bigl\{ rn(r, h) <- t \sigma \|\Delta h\|_{L^2} \bigr\} =(1+o(1)) \log \Bigl( \frac1{\sqrt{2\pi}} \int_t^\infty e^{-x^2/2}\, {\rm d}x \Bigr)\,,$
> as $r\to\infty$, $t>0$, and $t \tfrac{\log^2 r}{r}\to 0$. Here, $\sigma^2 = \frac{\zeta (3)}{16\pi}$ (cf. (1.1)).
>
> [...] It is not clear whether the assumption $t \tfrac{\log^2 r}{r}\to 0$ can be replaced by a more natural one $ \tfrac{t}{r} \to 0 $.

Correction by Tsirelson, *Linear response and moderate deviations: hierarchical approach. V*, arXiv:1909.03238, §1, footnote 4
(to the sentence "The moderate deviations formula (1.6) and the asymptotic normality above are combined in [NS-ICM, Th. 1.4]"):
"There, however, $n(r,h)$ is written, mistakenly, instead of $n(r,h)-\mathbb E n(r,h)$." (Checked in the arXiv source,
`sect1.tex`, /tmp copy.) Catalogue: `catalog/papers/P067.md` (P067-Q7); openness `catalog/openness/C1_random_zeros.md`,
block P067-Q7 (STILL OPEN as of the 2026-12-06 searches).

## 2. Precise statement (notation fixed here)

- $F(z)=\sum_{n\ge0}\zeta_nz^n/\sqrt{n!}$, $\zeta_n$ i.i.d. standard complex Gaussian; $\hat F(z)=e^{-|z|^2/2}F(z)$;
  $K(z,w)=\mathbb E\hat F(z)\overline{\hat F(w)}$, $|K(z,w)|=e^{-|z-w|^2/2}$; $\bar u(z)=\log|\hat F(z)|+\gamma/2$ (mean $0$).
- $h\in C^2_0(\mathbb C)$ real, $h\not\equiv0$; $n(r,h)=\sum_{a\in\mathcal Z_F}h(a/r)$, $\bar n(r,h)=n(r,h)-\mathbb En(r,h)$,
  $\mathbb En(r,h)=\frac{r^2}{\pi}\int h\,dm$.
- Identity (Green): $X_r:=2\pi r^2\,\bar n(r,h)=\int_{\mathbb C}\Delta h(z/r)\,\bar u(z)\,dm(z)$
  (`paper/gef-deviations/main.tex`, Lemma 2.2).
- $\sigma^2=\zeta(3)/(16\pi)$, $\sigma_X^2:=\int_{\mathbb C}\tfrac14\mathrm{Li}_2(e^{-|y|^2})\,dm(y)=\pi\zeta(3)/4=(2\pi\sigma)^2$;
  $\operatorname{Var}X_r=(\sigma_X^2+o(1))\|\Delta h\|_2^2\,r^2$, i.e. $\operatorname{Var}(r\bar n)=(\sigma^2+o(1))\|\Delta h\|_2^2$.
- Standardized statistic $Z_r:=r\,\bar n(r,h)/(\sigma\|\Delta h\|_2)=X_r/(\sigma_X\|\Delta h\|_2\,r)$; $\bar\Phi(t)=\frac1{\sqrt{2\pi}}\int_t^\infty e^{-x^2/2}dx$.

**S1 (main target).** For every function $t=t(r)>0$ with $t/r\to0$ as $r\to\infty$:
$\log\mathbb P\{Z_r>t\}=(1+o(1))\log\bar\Phi(t)$ and $\log\mathbb P\{Z_r<-t\}=(1+o(1))\log\bar\Phi(t)$.
(Interpretation fixed: centred statistic; "$t>0$" means any $t(r)>0$, bounded or not; for $t\to\infty$ this is
$\log\mathbb P\{Z_r>t\}=-(\frac12+o(1))t^2$.)

**S1' (equivalent cgf form, "linear response").** $\lim\limits_{r\to\infty,\ \lambda\to0}\dfrac{\log\mathbb E e^{\lambda X_r}}{\lambda^2r^2}=\dfrac{\sigma_X^2}2\|\Delta h\|_2^2$
with no relation between $\lambda$ and $r$ (Tsirelson V (1.5) assumes $\lambda\log^2r\to0$). S1' implies S1 (Gärtner–Ellis + CLT).

**Intermediate targets (fallbacks, in increasing strength):** S_a: S1 under $t\log^ar/r\to0$ for some $a<2$ (e.g. $a=1$);
S_ε: S1 under $t\le r^{1-\epsilon}$; S1. Natural sharpness: S1 fails at $t=Kr$ for large $K$ (gef-deviations Cor. 1.4), so
$t/r\to0$ is the natural (essentially sharp) condition.

## 3. Known results (exact statements)

- **Tsirelson (Theorem 1.4 above).** Announced in arXiv:0801.1050 (Introduction, Theorem 2 and Corollary 6, with "rather sketchy
  proofs"); detailed proof in parts I–V (arXiv:1612.08396, 1706.00991, 1711.05247, 1810.05673, 1909.03238). V (1.5):
  $\lim_{r\to\infty,\lambda\to0,\ \lambda\log^2r\to0}\frac1{r^2\lambda^2}\log\mathbb E\exp\lambda r^2\bar n(r,h)=\frac{\sigma^2}2\|\Delta h\|^2$;
  V (1.6): $\lim_{r,c\to\infty,\ (c\log^2r)/r\to0}\frac1{c^2}\log\mathbb P\{\bar n(r,h)\ge\frac{c\sigma}r\|\Delta h\|\}=-\frac12$.
- **Where $\log^2r$ is lost.** V §1 deduces (1.5)–(1.6) from IV Theorem 1.5 / Corollary 1.6 (verified in arXiv:1810.05673
  `sect1.tex`): for *every* splittable stationary random field on $\mathbb R^d$, linear response holds when
  $\lambda\log^dr\to0$ and MDP when $(c\log^dr)^2/r^d\to0$; the GEF field $\bar u$ is splittable (V Theorem 5.25), $d=2$.
  Splittability (IV Def. 1.3) only gives a *fixed* exponential moment of the leak of a split, and the hierarchical (dyadic)
  scheme pays it on $\asymp\log r$ levels. Already in dimension one Tsirelson writes (I, after Cor. 1.3; also 0801.1050):
  "Unfortunately, the region of moderate deviations ($r\to\infty$, $c\to\infty$, $c^2/r\to0$) is not covered. The condition
  $(c\log r)^2/r\to0$ leaves a small gap". So the loss is a feature of the general method, not of the GEF.
- **Asymptotic normality.** Sodin–Tsirelson, Israel J. Math. 144 (2004) (Part I), moments/diagrams, $h\in C^2_0$ [not verified
  here; cited via NS ICM §1.3.3, l. 355–358]; Nazarov–Sodin IMRN 2011 (Theorem 1.2); also Tsirelson IV Cor. 1.7.
- **Variance.** $\operatorname{Var}n(r,h)=\frac{\zeta(3)+o(1)}{16\pi r^2}\|\Delta h\|_2^2$ (ICM (1.1), l. 216–219; Forrester–Honner);
  exact kernel $\mathrm{Cov}(\bar u(z),\bar u(w))=\frac14\mathrm{Li}_2(e^{-|z-w|^2})$ (Sodin–Tsirelson I; NS IMRN §2).
- **Cumulant bounds.** No bound of the form $|\kappa_m(X_r)|\le m!C^mr^2$ is known to us. Known: for each fixed $m\ge3$,
  normalized cumulants vanish (CLT proofs); Nazarov–Sodin clustering (CMP 310 (2012)) gives $k$-point clustering with
  unspecified $k$-dependence. [not verified beyond the catalogue]
- **Offord-type bound** (Sodin, Math. Res. Lett. 7 (2000), Thm 3): $\mathbb P\{|\bar n(r,h)|\ge\lambda\}\le3e^{-2\pi\lambda/\|\Delta h\|_1}$
  (scale-free). **Repository result** (`paper/gef-deviations/main.tex`, Remark 3.8): $\log\mathbb P\{\pm r\bar n>t\}\le-c't^2/\log(er/t)$
  for $1\le t\le r$; and Theorems 1.1–1.3 there for $t\gtrsim r$ (do not re-prove). Cor. 1.4 there: S1 fails at $t=Kr$, $K$ large.

## 4. Case split

- (A) $t$ bounded: equivalent to the CLT with uniform convergence of distribution functions (known).
- (B) $t\to\infty$, $t\log^2r/r\to0$: Tsirelson.
- (C) $t\to\infty$, $r/\log^2r\lesssim t=o(r)$: the open range. Equivalent (via Gärtner–Ellis) to S1' for $\lambda\to0$
  with $\lambda\log^2r\not\to0$.
- (D) Boundary $t=\kappa r$, $\kappa$ fixed small: rate function $c(\kappa)$ at speed $r^2$; Gaussian prediction $\kappa^2/2$
  as $\kappa\to0$ (gef-deviations gives only $\kappa^2/\log(e/\kappa)\lesssim c(\kappa)\lesssim\kappa^2$).
- Mechanisms: (i) cumulant bounds $|\kappa_m(X_r)|\le m!C^mr^2$ + Statulevičius / Rudzkis–Saulis–Statulevičius (any
  $(m!)^{1+\gamma}$, $\gamma>0$, only gives $t\ll r^{1/(1+2\gamma)}$, worse than Tsirelson); (ii) direct proof of S1' by
  Bernstein blocks of side $L(\lambda)$ with corridors $w(\lambda)$, using the Gaussian structure (constructor A's route).

## 5. Forbidden / false routes

- Cumulant bounds with $\gamma>0$ (e.g. from general mixing theory): range $r^{1/(1+2\gamma)}$ only.
- Naive diagram (Wiener-chaos) expansion of $\kappa(\bar u(z_1),\dots,\bar u(z_m))$ with absolute values: diverges for clustered
  points (each vertex carries a multinomial factor; absolute convergence needs $\sum_j|K(z_i,z_j)|<1$). Usable only for
  well-separated points.
- Bounding tilted negative moments $\mathbb E^{\Phi}[|\hat F(z)|^{-1}|\hat F(w)|^{-1}]$ by Hölder: loses $e^{O(\lambda^2r^2)}$.
- Entropy/coupling decoupling of blocks in the continuum: the restriction of $\hat F$ to one block determines it everywhere
  (analyticity), so block-independent laws are singular w.r.t. the true law.
- Pointwise comparison of $\log|F|$ with $\log|F^{\rm loc}|$ near zeros (log not Lipschitz).
- Jensen-over-a-lattice-cell bounds alone: give only $\log\mathbb Ee^{\theta X}\le C\ell^2\theta^2\int g^2$, i.e. the right order with
  the wrong constant; usable for error terms only.

## 6. Claim ledger

| id | claim | tag | pointer |
|---|---|---|---|
| C1 | A-priori lattice bounds: $\log\mathbb Ee^{\theta X_f}\le N_\ell(A)[3\varepsilon_\ell+\frac{\zeta(2)}4\theta^2\ell^4M^2+\frac{\varepsilon_\ell}2|\theta|\ell^2M]$ ($|\theta|\ell^2M\le\frac12$), and the analogue for the regularization error $R^\varepsilon_f$ | [proved] (audit pending) | constructor_A Lemma 3 |
| C2 | Decoupling lemma: for continuous $f_k$ on disjoint closed squares $Q'_k$, $|f_k|\le M$, $|\lambda|M\le\frac1{16}$, the regularized block functionals $Y_k=\int_{Q'_k}f_k(\psi_\varepsilon(\hat F)+\frac\gamma2)$ satisfy $|\log\mathbb Ee^{\lambda\sum_kY_k}-\sum_k\log\mathbb Ee^{\lambda Y_k}|\le\frac{\lambda^2M^2}{4\varepsilon^2}\sum_{k\ne k'}\iint_{Q'_k\times Q'_{k'}}e^{-|z-w|^2/2}$ | [proved] (audit pending) | constructor_A Lemma 5 (with Lemma 6 for the geometry) |
| C3 | **S1'**: linear response for all $(r,\lambda)\to(\infty,0)$, no log condition; rate $C_h(\lambda^{1/8}+r^{-1}\log^{3/2}r)$ | [proved] (audit pending) | constructor_A Theorem 1, §4 |
| C4 | **S1**: MDP under $t/r\to0$, all $t>0$, both tails, also in uniform form; answers gef-deviations Problem 7.4 (TeX l. 746–748) | [proved] (audit pending; from C3 + Gärtner–Ellis + CLT) | constructor_A Theorem 2, §5 |
| C5 | Boundary regime: $\lim_{\kappa\to0}\kappa^{-2}\liminf/\limsup_r r^{-2}(-\log\mathbb P\{\pm Z_r>\kappa r\})=\frac12$; removes the $\log(e/\kappa)$ of gef-deviations Thm 1.1(b) and answers its Problem 7.2 (TeX l. 738–740) | [proved] (audit pending) | constructor_A Corollary 3, §6 |
| C6 | Cumulant bounds $|\kappa_m(X_r)|\le m!C^mr^2$; analyticity of $\Lambda_r$ in a complex disc | not needed; open; not attempted | constructor_A §7 item 8 |
| C7 | Elementary constants ($\varepsilon_\ell\le4.05e^{-\ell^2/2}$, $\int\frac14\mathrm{Li}_2=\pi\zeta(3)/4$, one-site $\rho_\varepsilon$ bounds) | [proved] in text; [numerical] check | constructor_A §1 (F3, F5, F10), Lemma 1; `code_A/check_constants.py` |
| C8 | Novelty | literature check pending (role L) | constructor_A §7 item 9 |
