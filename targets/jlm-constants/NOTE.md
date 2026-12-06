# Target jlm-constants — exact constants in the JLM law for zeros of the GEF (P067-Q6)

Status: literature verdict PARTIALLY SOLVED (catalog/openness/C1_random_zeros.md, block P067-Q6, 2026-12-06): exact constants are
known (or nearly) only for $\alpha=2$ and $\alpha\in(\frac43,2)$ (point probabilities, Ghosh–Nishry); for $\alpha\in(\frac12,1]$ only
the Nazarov–Sodin–Volberg exponents are known. Attack launched 2026-12-06. Sub-question chosen: the moderate range $\alpha\in(\frac12,1)$.
Claim tags: [proved], [conditional on X], [numerical], [failed], [to prove].

## 1. Source (verbatim)
F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, Proc. ICM 2010 (Hyderabad), Vol. III, 1450–1484,
arXiv:1003.4237, §1.4.3 "Comments and questions", p. 8 (TeX `data/src/P067/ICM2010-final.tex`, lines 533–541):

> The bounds in Theorem 1.3 are not too tight. As we've already mentioned, in some cases, much better bounds are known. It would be
> good to improve precision of Theorem 1.3 in other cases. For instance, to show that for $\alpha\le 2$ and for $\delta>0$ there
> exists the limit $\lim_{r\to\infty} \frac{\log \mathbb P\{ | n(r)-r^2 | > \delta r^\alpha \}}{r^{\phi (\alpha)}}$ and to find its value.

Theorem 1.3 there (= NSV, CMP 284 (2008) 833–865, arXiv:0707.3863, Theorem 1; TeX `data/src/P042/JLM_15.tex`, lines 200–215):
for every $\alpha>\frac12$, $\epsilon>0$ and $R>R_0(\alpha,\epsilon)$, $e^{-R^{\phi(\alpha)+\epsilon}}<\mathbb P\{|n(R)-R^2|>R^\alpha\}
<e^{-R^{\phi(\alpha)-\epsilon}}$, with $\phi(\alpha)=2\alpha-1$ on $(\frac12,1]$, $3\alpha-2$ on $[1,2]$, $2\alpha$ on $[2,\infty)$.
Catalogue: `catalog/papers/P067.md` (Q6), `catalog/papers/P042.md` (no stated problems; soft remark p. 6: on $(\frac12,1)$ the exponent
"is universal and seems to be determined by the asymptotic normality at the endpoint $\alpha=\frac12$").

## 2. Precise statement attacked
Notation. $f(z)=\sum_{k\ge0}\zeta_k z^k/\sqrt{k!}$, $\zeta_k$ i.i.d. standard complex Gaussian (density $\pi^{-1}e^{-|w|^2}$);
$n(R)=\#\{f=0\}\cap\{|z|\le R\}$ (a.s. no zero on $|z|=R$); $\mathbb E n(R)=R^2$;
$c_1:=\dfrac{\zeta(3/2)}{4\sqrt\pi}=0.3684687400\ldots$ (so that $\operatorname{Var}n(R)=c_1R+o(R)$, §3).

**(T1) [main target].** For every $\alpha\in(\frac12,1)$ and every $x>0$,
$$\lim_{R\to\infty}R^{1-2\alpha}\log\mathbb P\{n(R)-R^2>xR^\alpha\}=\lim_{R\to\infty}R^{1-2\alpha}\log\mathbb P\{n(R)-R^2<-xR^\alpha\}
=-\frac{x^2}{2c_1},$$
hence $\lim_{R\to\infty}R^{1-2\alpha}\log\mathbb P\{|n(R)-R^2|>\delta R^\alpha\}=-\dfrac{\delta^2}{2c_1}=-\dfrac{2\sqrt\pi}{\zeta(3/2)}\,\delta^2$.

**(T1′) [strengthening].** Same with $R^\alpha$ replaced by any $t_R$ with $t_R/\sqrt R\to\infty$ and $t_R(\log R)^K/R\to0$ (some fixed
$K$), speed $t_R^2/R$; and the full LDP for $(n(R)-R^2)/t_R$ with rate $x^2/(2c_1)$.

Interpretation fixed: $r=R$; strict vs non-strict inequality is immaterial (the rate is continuous); the two-sided limit follows from
the one-sided ones. The question "for $\alpha\le 2$" is answered here only on $(\frac12,1)$; $\alpha=\frac12$ is the CLT (known).

## 3. Known results (verified in the sources unless marked)
- JLM exponents: NSV Theorem 1 (above). Their proof of the upper bound on $(\frac12,1)$ (NSV §4) uses unit arcs separated by $R^\epsilon$
  and Bernstein's inequality, losing $R^{\epsilon}$; the lower bound (NSV §5) is a Gaussian change of measure, constant $3$ in
  $e^{-3R^{2\alpha-1}}$, not sharp.
- Variance: ICM Theorem 1.1 (Nazarov–Sodin, IMRN 2011): for $h\in L^1\cap L^2$, $\operatorname{Var}n(r,h)=r^2\int|\hat h(\lambda)|^2
  M(\lambda/r)\,dm(\lambda)$, $M(\lambda)=\pi^3|\lambda|^4\sum_{a\ge1}a^{-3}e^{-\pi^2|\lambda|^2/a}$ (TeX lines 198–212); ICM (1.2)
  (Forrester–Honner 1999): $\operatorname{Var}n(rG)=\frac{\zeta(3/2)+o(1)}{8\pi^{3/2}}\,r\,L(\partial G)$, so $\operatorname{Var}n(R)\sim c_1R$.
  [numerical, code_A/variance_formula.py] $\operatorname{Var}n(R)-c_1R=+0.0199,+0.0045,+0.0012,+0.0007$ at $R=2,8,32,64$.
- Asymptotic normality of $n(R)$ (NSV intro; ICM Cor. 1.2).
- NSV toolbox used below (arXiv v2 numbering; lemmas are numbered consecutively): Lemma 5 (almost independence), Lemma 8 (small values
  on a curve), Lemma 10 (tails of $\delta(f,\gamma)$: $\mathbb P\{|\delta|\ge mr^2\}\le2\exp(-\frac{m^2r^4}{16B^2\log m})$, $m\ge25B$),
  Lemma 11 (few arcs with large increments), Lemma 12 (approximation by independent GEFs for unit arcs, gaps $\ge\log R$).
- $\alpha=2$: Sodin–Tsirelson III ($e^{-CR^4}\le\mathbb P\le e^{-cR^4}$); hole probability $\log\mathbb P\{n(r)=0\}=-\frac{e^2}{4}r^4+o(r^4)$
  (Nishry 2010). **Typo:** the ICM survey (TeX line 507) prints $\frac{3e^2}{4}$; the openness check quotes Nishry's abstract and
  Ghosh–Nishry ("$Z_0=e^2/4$, corresponding to the hole event") for $e^2/4$ [not re-verified in a source here; the heuristic
  $\sum_{k\le er^2}\log(k!/r^{2k})\approx-\frac{e^2}{4}r^4$ agrees].
- [per openness check, not verified here] Ghosh–Nishry CPAM 2019: $\mathbb P\{n(r)=\lfloor pr^2\rfloor\}=\exp(-Z_pr^4+O(r^2\log^2r))$,
  $p\ne1$; GN survey (arXiv:1810.03268): $\mathbb P\{n(R)=\lfloor R^2+bR^a\rfloor\}=\exp(-\frac{2|b|^3}{3}R^{3a-2}(1+o(1)))$ for
  $a\in(\frac43,2)$, lower bound for $a\in(1,2)$; "no such expression is known for $a=1$". Krishnapur 2006: $\alpha>2$,
  $\log\mathbb P\{n(r)>r^\alpha\}=-(\frac\alpha2-1+o(1))r^{2\alpha}\log r$.
- Tsirelson (ICM Thm 1.4): Gaussian MDP for smooth linear statistics under $t\log^2r/r\to0$ (different statistic; P067-Q7).

## 4. Case split / sub-questions
- (a) $\alpha\in(\frac12,1)$ — chosen. Expected answer $-\delta^2/(2c_1)$, independent of $\alpha$. Mechanism: boundary-layer
  fluctuations are a sum along $R\mathbb T$ of weakly dependent increments of $\arg f$; NSV's decoupling errors are
  $e^{-cR^\alpha/\mathrm{polylog}}\ll e^{-MR^{2\alpha-1}}$, so a block argument with **long arcs and short gaps** should give the exact
  Gaussian constant. Tractable.
- (b) $\alpha=1$: rate function presumably non-quadratic (Legendre transform of a free energy per unit boundary length); needs
  decoupling at the exponential scale $e^{-MR}$ with $O(1)$ blocks. Hard; open.
- (c) $\alpha\in(1,\frac43]$: needs an upper bound matching GN's lower bound $-\frac23\delta^3$. Hard.
- (d) $\alpha\in(\frac43,2)$, $\alpha=2$: tail versions of GN's point-probability results (uniformity in $b$ / $p$). Possibly
  routine but outside the chosen scope.

## 5. Forbidden / false routes
- Cumulant (Statulevičius) route: needs $|\kappa_m(n(R))|\le(m!)^{1+\gamma}C^mR$; Nazarov–Sodin clustering (CMP 2012) gives constants
  $C_k,\Delta_k$ with unspecified $k$-dependence, and Nazarov–Sodin's cumulant bounds for bounded $h$ are $O_k(r^2)$ (area, not
  perimeter). Not available off the shelf; avoided.
- Smoothing the indicator at a scale $\gg1$ (to use Tsirelson's smooth-statistic MDP) is useless: smooth statistics have variance
  $O(r^{-2})$; all of $\operatorname{Var}n(R)$ sits in an $O(1)$ boundary layer.
- Any block scheme that discards a positive fraction of the boundary (e.g. NSV's unit arcs separated by long gaps) loses the constant.
- A Gaussian rate with variance $c_1R$ is false for $\alpha>1$ (JLM exponent $3\alpha-2>2\alpha-1$).
- For $\delta>1$ (with $\alpha=2$) the lower tail is empty ($n\ge0$).

## 6. Claims ledger (planned at launch)
- J0 [to prove] $\operatorname{Var}n(R)=c_1R+O(1)$ from the NS variance theorem.
- J1 [to prove] Decoupling lemma. For disjoint arcs of length $r\le(\log R)^{4}$ on $R\mathbb T$ with gaps $\ge C\sqrt{\log R}$, the sum of the
  $\delta(f,I_j)$ equals a sum of i.i.d. copies up to an error $\Lambda$, outside an event of probability $e^{-c\Lambda\log R/(r^2+\log R)}$.
  This generalises NSV Lemma 12.
- J2 [to prove] Variance per unit length of long arcs: $N\operatorname{Var}\delta(f,I_L)=4\pi^2c_1R(1+o(1))$ for the long-arc family.
- J3 [to prove] (T1) and (T1′).

## 7. Ledger updates
- 2026-12-06, constructor A. All entries below are [proved] in `constructor_A.md`: claimed, audit pending.
  - J0 is Prop. 3.
  - J1 is Lemma 6, with $\mathbb P\{|\sum E_j|\ge\Lambda\}\le4\pi Re^{-R^{40}/2}+2e^{-b_1r^2\Lambda/3}+R^{-3b\Lambda/(r^2+\log R)}$ and
    $\mathbb EE_j^2\le R^{-9}$.
  - J2 is Prop. 7.
  - J3 is Theorem 1 = (T1′) with $K=15$: any $t_R$ with $t_R/\sqrt R\to\infty$ and $t_R(\log R)^{15}/R\to0$, plus the full LDP with
    rate $z^2/(2c_1)$.
  - J3′: $K=10+5\eta$ for any $\eta\in(0,2]$, by the same proof (§8.2).
  - J4 is Corollary 2 = (T1): $\lim R^{1-2\alpha}\log\mathbb P\{|n(R)-R^2|>\delta R^\alpha\}=-2\sqrt\pi\,\delta^2/\zeta(3/2)$ for $\alpha\in(\frac12,1)$.
  - Auxiliary: Lemma 4 (circular arcs are good curves); Lemma 5 (moment and mgf bounds for arc increments, from NSV Lemma 10).
- Inputs:
  - NSV Lemmas 5, 8, 10, 11. Hypotheses re-checked. NSV Lemma 11 holds for any cyclically listed collection of disjoint arcs, and its
    "$R$ large" threshold is numerical.
  - NS variance theorem (IMRN 2011, arXiv:1003.4251, Thm 1.1, TeX `data/src/P064/main.tex` lines 290–302), extended to $\mathbf 1_{\mathbb D}$
    by mollification.
  - Gärtner–Ellis and exponential equivalence (Dembo–Zeitouni Thms 2.3.6, 4.2.13).
- Not used: cumulant bounds, i.e. the Statulevičius route suggested by the openness check. The suggested value $-\delta^2/(2c_1)$ is
  confirmed by a different route.
- Open:
  - $\alpha=1$: needs an exponential-scale decoupling lemma (M) (constructor_A §8.3), and the rate is presumably non-quadratic.
  - $\alpha\in(1,\frac43]$: untouched.
  - The full range $t_R=o(R)$: untouched.
- Numerical evidence in `code_A/`: the variance formula, and Monte Carlo of the arc increments.

- 2026-12-06 02:15 PT — Theorem 1 + Corollary **[proved — verified]** (AUDIT.md). Next: paper. Open: α = 1 (exponential scale) and α ∈ (1, 4/3].
