STATUS (2026-12-09, constructor C, third pass): COMPLETE (v2). Proved: Theorem C (product sets, unions of few products, sections
depending on few signs: power 2, random constants allowed), the curve-Turán Lemma C1, the scale-growth Lemma C6, and the reduction
Proposition C7. Problem DL and $(\mathrm{DI}_3)$ remain OPEN; the missing lemma is isolated in §5.5. Audit pending.

# Constructor C (third pass) — rademacher-exponent (N080): Problem DL, the power below 3, product sets

Curated by Paata Ivanisvili

Tags: **[proved]**, **[sketch]**, **[conjecture]**, **[numerical]**, **[failed]**, **[heuristic]**. "The paper" =
`paper/rademacher-exponent/main.tex` (version 2, final). Numbering as in the compiled paper: Lemma 2.1 (basic facts), Theorem 2.6
($L^2$ Turán lemma, constant $A\ge2$), Lemma 3.1 (lower tail, constant $c_0$), Theorem 1.3 (dimension lemma), Corollary 3.2,
Lemma 8.1 ("gain"), Lemma 8.3 ("cheap/sparse"), Proposition 8.4/8.5 (recursion), Corollary 8.6 (DL up to $\log\log$),
Heuristic 8.8 ("cantor2"), Remark 8.9 ("atom"), Theorem 9.1 (one step at a polynomial progression scale), Problem 7.4 (DL).
(Labels: `lem:basic`, `thm:turanL2`, `lem:lowertail`, `thm:dim`, `cor:bad`, `lem:gain`, `lem:cheapsparse`, `prop:cheaprec`,
`prop:three`, `cor:weakDL`, `heur:cantor2`, `rem:atom`, `thm:onestep`, `prob:DL`.)

## 0. Summary

- **Theorem C [proved].** Let $E=\Omega_1\times G$ with an *arbitrary* event $\Omega_1\subset\Omega$, $p=\mathcal P(\Omega_1)>0$, and an
  arbitrary measurable $G\subset\mathbb T$, $g=m(G)>0$. For every $f\in L^2_{\tt RF}$ and every random constant $b$ with
  $\|b\|_\infty\le\frac1{20}\|f\|$,
  $$\int_E|f-b|^2\,d\mu\ \ge\ \frac{p^2}{10}\Bigl(\frac gA\Bigr)^{2c_0^{-1}\log\frac6p+3}\|f\|^2 ,$$
  so $\|f\|^2\le\exp\bigl(C\log\frac6p\cdot\log\frac{2A}g\bigr)\int_E|f-b|^2\le\exp(C'\log^2\frac2{\mu(E)})\int_E|f-b|^2$. **Product sets
  satisfy the inequality with the power 2**, which is optimal because the extremal example of NNS is a product set. A union of $K$
  product sets gives $\exp(C\log^2\frac{2K}{\mu(E)})$ (Corollary C'). Sets whose sections depend on $s$ signs give
  $\exp(C(s+1)\log\frac2\mu)$ (Corollary C3). The bound is stable under removing a set of measure $e^{-C\log^2(2/\mu)}$ (Corollary C4).
- **Consequences for task (2).** The Cantor-type sets of Heuristics 7.7 and 8.8 satisfy the inequality with the power 2 for *every*
  event $\Omega_1$ and with random constants. So they are hard for the spreading method but are not an obstruction for the
  inequality itself. This extends Remark 8.9 (atoms, $b=0$) and rules out the candidates of Problem 10.2 ("Cantor type ... with
  $\Omega_1$ not of the form in Remark 8.9"). A counterexample to $(\mathrm{DI}_\kappa)$, $\kappa>2$, must satisfy all of the following
  (Corollary C5). It contains no product set of measure $\ge\exp(-\log^{\kappa/2}\frac2\mu)$. Its sections depend on $\gtrsim\log^{\kappa-1}\frac2\mu$
  signs. It is fine-scaled ($s_0<\mu^A$ for every $A$). Its functions have $\gtrsim\log^{\kappa-1}\frac2\mu$ coefficients.
- **New tool (Lemma C1, curve-Turán) [proved].** For $x(\theta)=(\alpha_ie(\lambda_i\theta))_{i}\in\ell^2$ and a subspace $V$ of
  dimension $d$, Cauchy–Binet writes $\theta\mapsto\mathrm{dist}(x(\theta),V)^2$ as a sum of squared moduli of exponential polynomials
  with at most $d+1$ terms. Hence it obeys Turán's lemma with exponent $2d+1$; the exponent is attained numerically.
- **Problem DL (task 1): not solved.** Proved: scale growth (Lemma C6: each step multiplies the scale $\tau$ by $\ge2n^3$), and a
  reduction (Proposition C7). DL and $(\mathrm{DI}_3)$ follow from a better cheap step, which is needed only on sets containing no
  product set of polynomial measure. Failed, for structural reasons: amortizing cheap steps against Theorem 9.1 (a cheap step costs
  $\approx20n\log n$ and saves $\le6n\log n$, whatever the thresholds), adaptive $n$, a sharper count in Lemma 8.1, other potentials.
- **Below 3 / lower bounds: not solved.** In the present framework multi-level steps still cost $\ge e^{8n\log n}$ per filled level
  [heuristic]. Every explicit family we tested satisfies the power 2.
- **Missing lemma (task 3), §5.5.** For case-(C) sets *without product subsets of polynomial measure* (in effect twisted Cantor
  sets), a spreading step with either cost $e^{O(n)}$ and gain $\frac cn\mu$, or cost $e^{O(n\log n)}$ and gain $\frac{c\log n}n\mu$. Since
  the local-approximation loss $M^n$ seems unavoidable for general $\mathrm{Exp}_{\tt loc}$, it must use the Rademacher structure, as
  Theorem C does.

## 1. Setup

$\varphi_k=\xi_ke(k\theta)$; $f=\sum_ka_k\varphi_k\in L^2_{\tt RF}$, $\|f\|^2=\sum|a_k|^2$. For a.e. $\theta$, $f(\cdot,\theta)=\sum_ka_ke(k\theta)\xi_k$
in $L^2(\Omega)$ (Lemma 2.1(c)), and for a.e. $\omega$, $\int_{\mathbb T}|f(\omega,\theta)|^2dm=\|f\|^2$ (Lemma 2.1(a)). Random constant:
$b\in L^\infty(\Omega)$. $A\ge2$ is the constant of Theorem 2.6:
$\int_I|p|^2\le(\frac{A\,m(I)}{m(e)})^{2n-1}\int_e|p|^2$ for an exponential polynomial $p$ of order $n$ (real frequencies), an interval
$I$ and measurable $e\subset I$; the exponent may be increased.

## 2. Lemma C1: Turán's lemma for the distance from an exponential curve to a subspace

**Lemma C1 [proved].** Let $\mathcal I$ be a countable index set, $\alpha\in\ell^2(\mathcal I)$, $\lambda:\mathcal I\to\mathbb R$, and
$x(\theta)=(\alpha_ie(\lambda_i\theta))_{i\in\mathcal I}\in\ell^2(\mathcal I)$. Let $V\subset\ell^2(\mathcal I)$ be a subspace of dimension
$d\ge0$ and $F(\theta)=\mathrm{dist}(x(\theta),V)^2$. Then for every measurable $G\subset[0,1)$ with $m(G)>0$,
$$\int_GF\,dm\ \ge\ \Bigl(\frac{m(G)}A\Bigr)^{2d+1}\int_0^1F\,dm .$$

*Proof.* If $d=0$, $F=\|\alpha\|^2$ is constant. Let $d\ge1$ and let $v_1,\dots,v_d$ be a basis of $V$. For vectors $y_0,\dots,y_d\in\ell^2(\mathcal I)$
the Gram determinant satisfies the Cauchy–Binet identity
$$\det[\langle y_r,y_s\rangle]_{r,s=0}^d=\sum_{\{i_0,\dots,i_d\}\subset\mathcal I}\bigl|\det[y_r(i_m)]_{r,m=0}^d\bigr|^2,$$
the sum over $(d+1)$-element subsets (each listed once, in a fixed order). For finitely supported vectors this is the classical
Cauchy–Binet formula for $\det(YY^*)$, where $Y$ has rows $y_r$. In general, apply it to the truncations $y_r\mathbf 1_{\mathcal I_N}$ with
finite $\mathcal I_N\uparrow\mathcal I$: the left side converges (the inner products converge), and the right side increases to the full sum,
because each minor involves only the coordinates in its subset. Moreover
$\mathrm{dist}(y_0,\mathrm{span}(y_1,\dots,y_d))^2=\det[\langle y_r,y_s\rangle]_{0}^{d}/\det[\langle y_r,y_s\rangle]_{1}^{d}$ when $y_1,\dots,y_d$ are
independent. Apply this with $y_0=x(\theta)$, $y_r=v_r$, and let $\Gamma=\det[\langle v_r,v_s\rangle]_1^d>0$. Expanding each minor along the row
of $y_0$,
$$\det[y_r(i_m)]_{r,m}=\sum_{m=0}^d(-1)^m\alpha_{i_m}e(\lambda_{i_m}\theta)\,\Delta_m(i_0,\dots,i_d)=:P_{\mathbf i}(\theta),$$
where $\Delta_m$ is the $d\times d$ minor of $[v_r(i_{m'})]$ with the column $i_m$ removed (a constant). Thus $P_{\mathbf i}$ is an exponential
polynomial with at most $d+1$ distinct frequencies (equal frequencies are merged), and
$$F(\theta)=\frac1\Gamma\sum_{\mathbf i}|P_{\mathbf i}(\theta)|^2 .$$
By Theorem 2.6 on $I=[0,1)$ with $e=G$ and order $\le d+1$, $\int_0^1|P_{\mathbf i}|^2\le(\frac A{m(G)})^{2d+1}\int_G|P_{\mathbf i}|^2$ for each
$\mathbf i$. Summing (monotone convergence) gives the claim. $\square$

*Remark.* The exponent depends only on $d$, not on the number of frequencies of $x$. For $d+1$ frequencies the lemma is Theorem 2.6
itself; the content is that a curve with infinitely many frequencies stays, on average over $G$, as far from a $d$-dimensional subspace
as on average over $\mathbb T$, up to $(m(G)/A)^{2d+1}$.

## 3. Product sets

**Lemma C2 (dimension lemma for events) [proved].** Let $\Omega_1\subset\Omega$ be an event with $p=\mathcal P(\Omega_1)>0$, and let $S$ be
the bounded operator on $\ell^2(\mathbb Z)$ (complex) with $\langle Sc,c\rangle=\int_{\Omega_1}|\sum_kc_k\xi_k|^2d\mathcal P$. Then $0\le S\le I$,
$\langle Se_k,e_k\rangle=p$, and the spectral subspace $V=\mathbf 1_{[0,p/2)}(S)\ell^2$ has $\dim V<c_0^{-1}\log\frac6p$.

*Proof.* The proof of Theorem 1.3 applies verbatim with $\theta$ suppressed: for orthonormal $u_1,\dots,u_d\in V$ put
$K(\omega)=\sum_j|\sum_ku_{j,k}\xi_k|^2$; the proof of Lemma 3.1 (Hanson–Wright for $\xi^{\mathsf T}(\mathrm{Re}\,UU^*)\xi$ with
$U_{kj}=u_{j,k}$, truncation in $k$) gives $\mathcal P\{K<\frac34d\}\le2e^{-c_0d}$, while $\int_{\Omega_1}K=\sum_j\langle Su_j,u_j\rangle<\frac{dp}2$.
Hence $\frac34d(p-2e^{-c_0d})<\frac{dp}2$, i.e. $d<c_0^{-1}\log\frac6p$. $\square$

**Theorem C [proved].** Let $E=\Omega_1\times G$ with $p=\mathcal P(\Omega_1)>0$ and $g=m(G)>0$, let $f\in L^2_{\tt RF}$, $f\ne0$, and let $b$ be a
random constant with $\|b\|_\infty\le\frac1{20}\|f\|$. Let $d=\dim\mathbf 1_{[0,p/2)}(S)$ ($S$ as in Lemma C2), so $d<c_0^{-1}\log\frac6p$. Then
$$\int_E|f-b|^2\,d\mu\ \ge\ \frac{p^2}{10}\Bigl(\frac gA\Bigr)^{2d+3}\|f\|^2 .$$
Consequently $\|f\|^2\le\exp\bigl(C_{11}\log\frac6p\,\log\frac{2A}g\bigr)\int_E|f-b|^2d\mu$ with an absolute $C_{11}$, and since
$p,g\ge\mu=\mu(E)=pg$, $\|f\|^2\le\exp(C_{12}\log^2\frac2\mu)\int_E|f-b|^2\,d\mu$.

*Proof.* Normalize $\|f\|=1$ and put $\kappa=\frac1{20}$, $b'=b/\kappa$ (so $|b'|\le1$). On $H=\ell^2(\mathbb Z)\oplus\mathbb C$ let $\widetilde S$ be the
bounded operator with
$$\langle\widetilde S(c,\beta),(c,\beta)\rangle=\int_{\Omega_1}\Bigl|\sum_kc_k\xi_k-\beta b'\Bigr|^2d\mathcal P ;$$
then $0\le\widetilde S\le2I$ (since $|X-\beta b'|^2\le2|X|^2+2|\beta|^2$ and $\mathbb E|\sum c_k\xi_k|^2=\|c\|^2$), and $S$ is the compression of
$\widetilde S$ to $\ell^2\oplus0$. Let $\widetilde V=\mathbf 1_{[0,p/2)}(\widetilde S)H$. By the min-max principle $\dim\widetilde V\le d+1$: if
$\dim\widetilde V\ge d+2$, then $\widetilde V\cap(\ell^2\oplus0)$ would be a subspace of dimension $\ge d+1$ on which $\langle Sc,c\rangle<\frac p2\|c\|^2$,
whereas every such subspace meets $V^\perp$ (as $\dim V=d$), where $S\ge\frac p2$.

For $\theta\in\mathbb T$ let $x(\theta)=((a_ke(k\theta))_{k\in\mathbb Z},\kappa)\in H$; $\|x(\theta)\|^2=1+\kappa^2$. By Lemma 2.1(c), for a.e. $\theta$,
$f(\cdot,\theta)-b=\sum_ka_ke(k\theta)\xi_k-\kappa b'$ in $L^2(\Omega)$, hence
$$\int_{\Omega_1}|f(\cdot,\theta)-b|^2d\mathcal P=\langle\widetilde Sx(\theta),x(\theta)\rangle .$$
Let $F(\theta)=\mathrm{dist}(x(\theta),\widetilde V)^2=\|P_{\widetilde V^\perp}x(\theta)\|^2$. Since $\widetilde V$ is a spectral subspace,
$$\frac p2F(\theta)\ \le\ \langle\widetilde Sx(\theta),x(\theta)\rangle\ \le\ \frac p2\|P_{\widetilde V}x(\theta)\|^2+2F(\theta)\ \le\ \frac p2(1+\kappa^2)+2F(\theta). \tag{3.1}$$
*Average over $\mathbb T$.* By Fubini and Lemma 2.1(a), $\int_{\mathbb T}\langle\widetilde Sx,x\rangle dm=\int_{\Omega_1}\int_{\mathbb T}|f(\omega,\theta)-b(\omega)|^2dm\,d\mathcal P
\ge p(1-\kappa)^2$, by the triangle inequality in $L^2(\mathbb T)$. With the right half of (3.1),
$\int_{\mathbb T}F\,dm\ge\frac p2\bigl[(1-\kappa)^2-\frac{1+\kappa^2}2\bigr]\ge0.2\,p$ (as $(0.95)^2-\frac{1.0025}2=0.40125$).
*Restrict to $G$.* $x(\theta)$ is an exponential curve in $\ell^2(\mathbb Z\sqcup\{*\})$: coordinates $a_ke(k\theta)$ and $\kappa e(0\cdot\theta)$. By
Lemma C1 with $\dim\widetilde V\le d+1$, $\int_GF\ge(\frac gA)^{2d+3}\int_{\mathbb T}F\ge0.2p(\frac gA)^{2d+3}$. With the left half of (3.1) and Fubini,
$$\int_E|f-b|^2d\mu=\int_G\langle\widetilde Sx(\theta),x(\theta)\rangle\,dm(\theta)\ge\frac p2\int_GF\,dm\ge\frac{p^2}{10}\Bigl(\frac gA\Bigr)^{2d+3}.$$
For the consequences: $\log\frac{10}{p^2}+(2c_0^{-1}\log\frac6p+3)\log\frac Ag\le C_{11}\log\frac6p\log\frac{2A}g$ (all factors are $\ge\log2$), and
$\log\frac6p,\log\frac{2A}g\le\log\frac{2A\cdot6}{\mu}\le C\log\frac2\mu$. $\square$

**Corollary C' [proved] (unions of product sets).** If $E=\bigcup_{i=1}^K\Omega_i\times G_i$ with events $\Omega_i$ and measurable
$G_i\subset\mathbb T$, then for admissible $(E,f,b)$,
$\|f\|^2\le\exp(C_{12}\log^2\frac{2K}{\mu(E)})\int_E|f-b|^2d\mu$.
*Proof.* $\mu(E)\le\sum_i\mathcal P(\Omega_i)m(G_i)$, so some $i$ has $\mu_i:=\mathcal P(\Omega_i)m(G_i)\ge\mu(E)/K$; apply Theorem C to
$\Omega_i\times G_i\subset E$ and use $\int_E\ge\int_{\Omega_i\times G_i}$. $\square$

*Remarks on Theorem C.* (a) The bound is *bilinear*: $\exp(C\log\frac6p\log\frac{2A}g)$. It is polynomial in $1/g$ when $p$ is bounded
below, and polynomial in $1/p$ when $g$ is bounded below. For $p=1$ ($E=\Omega\times G$) it is $10(A/g)^3$, whereas the true value is
of order $1/g$ when $b=0$. (b) Up to the constant, the power 2 cannot be improved within product sets: the extremal family of NNS §4
(paper §1.5, Remark 9.3(b)) consists of product sets $X_N\times[-e^{-CN},e^{-CN}]$. (c) Remark 8.9 is the special case where $\Omega_1$ is
an atom of finitely many signs and $b=0$. Its proof splits $f$ into an exponential polynomial and an independent remainder. Here
the spectral subspace of $S$ (dimension $O(\log\frac1p)$ by Lemma C2) plays the role of the fixed signs, and Lemma C1 replaces
Turán's lemma for the polynomial part. (d) The proof does not use the spreading machinery of §§4–8 at all: only Lemma 2.1,
Theorem 2.6 and the proof of Lemma 3.1.

## 4. Consequences of Theorem C

**Corollary C3 (sections depending on few signs) [proved].** Let $J\subset\mathbb Z$ be finite, $|J|=s$, and let $E\subset Q$ be measurable
with $\mu=\mu(E)>0$ such that $E_\omega$ depends only on $(\xi_j(\omega))_{j\in J}$. Then for every admissible $(E,f,b)$,
$$\|f\|^2\le\exp\Bigl(C_{11}\log(6\cdot2^s)\log\frac{2A}\mu\Bigr)\int_E|f-b|^2\,d\mu\le\exp\Bigl(C_{13}(s+1)\log\frac2\mu\Bigr)\int_E|f-b|^2\,d\mu .$$
*Proof.* $E=\bigcup_{\epsilon\in\{\pm1\}^J}X_\epsilon\times G_\epsilon$ (the $X_\epsilon$ are atoms, $\mathcal P(X_\epsilon)=2^{-s}$), and
$\mu=2^{-s}\sum_\epsilon m(G_\epsilon)$, so $m(G_\epsilon)\ge\mu$ for some $\epsilon$. Apply Theorem C to $X_\epsilon\times G_\epsilon\subset E$ with
$p=2^{-s}$, $g\ge\mu$. $\square$

So the power is 2 when $s=O(\log\frac2\mu)$, and the power is $\kappa$ when $s=O(\log^{\kappa-1}\frac2\mu)$. In a family violating
$(\mathrm{DI}_\kappa)$ the sections must therefore depend on at least $c\log^{\kappa-1}\frac2\mu$ signs. This is the analogue for sets of
Proposition 6.1 and Remark 6.2 (the functions need at least of order $\log^{\kappa-1}\frac2\mu$ coefficients). The same argument applies
to *twisted* product sets $E=\{(\omega,\theta):\omega\in\Omega_1,\ \theta-\phi(\omega)\in G\}$ with $\phi$ depending on $s$ signs: some value
$\alpha$ of $\phi$ has $\mathcal P(\Omega_1\cap\{\phi=\alpha\})\ge2^{-s}p$, and Theorem C on $(\Omega_1\cap\{\phi=\alpha\})\times(G+\alpha)$ gives
$\exp(C(s+\log\frac6p)\log\frac{2A}g)$.

**Corollary C4 (stability under small perturbations) [proved].** Let $R=\Omega_1\times G$, $p,g,d$ as in Theorem C, and let $E$ be
measurable with $\delta=\mu(R\setminus E)$ satisfying $8\delta(1+\log\frac4\delta)+\frac\delta{200}\le\frac{p^2}{20}(\frac gA)^{2d+3}$. Then
$\int_E|f-b|^2\ge\frac{p^2}{20}(\frac gA)^{2d+3}\|f\|^2$ for all admissible $(E,f,b)$. In particular, if $\mu(R)\ge\mu(E)^{A'}$ and
$\delta\le\exp(-C_{A'}\log^2\frac2{\mu(E)})$, then $E$ satisfies the inequality with the power 2.
*Proof.* With $\|f\|=1$: $\int_E|f-b|^2\ge\int_R|f-b|^2-\int_{R\setminus E}|f-b|^2$, and by Lemma 2.8(b),
$\int_{R\setminus E}|f-b|^2\le2\int_{R\setminus E}|f|^2+2\delta\|b\|_\infty^2\le8\delta(1+\log\frac4\delta)+\frac{2\delta}{400}$. Combine with Theorem C. $\square$

**Corollary C5 (shape of a counterexample) [proved; collects known facts].** Let $\kappa>2$ and let $(E_j,f_j,b_j)$ be admissible with
$\mu_j=\mu(E_j)\to0$ and $\|f_j\|^2\ge\exp(C_j\log^\kappa\frac2{\mu_j})\int_{E_j}|f_j-b_j|^2$, where $C_j\to\infty$. Write
$L_j=\log\frac2{\mu_j}$. Then, for all large $j$:
(a) $E_j$ contains no product set $\Omega_1\times G$ with $\mathcal P(\Omega_1)m(G)\ge\exp(-L_j^{\kappa/2})$, and $E_j$ is not a union of fewer
than $\exp(L_j^{\kappa/2})$ product sets (Theorem C, Corollary C'; in both cases the ratio would be at most $\exp(4C_{12}L_j^\kappa)$ for
large $j$, so $C_j>4C_{12}$ suffices).
(b) The sections $(E_j)_\omega$ do not depend on only $L_j^{\kappa-1}$ signs (Corollary C3).
(c) $s_0(E_j)<\mu_j^{A}$ for every fixed $A$ (Remark 9.4), and the sections $(E_j)_\omega$ are not unions of arcs of length at least
$\mu_j^{A}$ (Corollary 9.2).
(d) $f_j$ has at least of order $L_j^{\kappa-1}$ nonzero coefficients and lies close to $W_{E_j}$ (Proposition 6.1, Remark 6.2).
In particular, the Cantor-type sets of Heuristics 7.7 and 8.8 (with any $\Omega_1$, any $b$) and the candidates of Problem 10.2 are
excluded by (a). A counterexample has to be "twisted" (its sections must depend on many signs) and fine-scaled at the same time.

## 5. Problem DL (removing $\log\log$): what was tried

Notation as in Lemma 8.3: $x=\mu(E)\le x_*$, $n=n(x)$, $\tau=s_0/n$, $\ell(E):=\log\frac1\tau$, grid $\mathcal J_N$ of intervals of length
$M\tau$, $\beta_E=\mu(E\cap B_{\gamma_n})$, $\widetilde E=E\cup W_\gamma$.

### 5.1 Scale growth

**Lemma C6 (scale growth) [proved].** Let $(E,f,b)$ be as in Lemma 8.3 with $N\ge2$ (i.e. $M\ge M_n=8n^5$), let $\gamma\in(0,1)$ and
$\widetilde E=E\cup W_\gamma$. Then for $0\le s\le M\tau$,
$$\Delta_s(\widetilde E)\le\frac{s}{M\tau}\,\mu(W_\gamma)+2\mu(E\cap B_\gamma).$$
Consequently, let $x'=\mu(\widetilde E)\le x_*$ and $n'=n(x')$, and suppose $\widetilde E$ satisfies $(\mathrm C_{\widetilde E})$. In case (C) of Lemma 8.3
($\gamma=n^{-3}$), the scale of $\widetilde E$ is $\tau'=s_0(\widetilde E)/n'\ge3n^3\tau$. In case (S) ($\gamma=x^2$) it is $\tau'\ge2n^3\tau$.

*Proof.* Fix $\omega$ and write $G=E_\omega$, $W=(W_\gamma)_\omega$, $B=\mathbb T\setminus W$, $\widetilde G=G\cup W$. Then
$(\widetilde G+s)\setminus\widetilde G\subset((W+s)\setminus W)\cup(((G+s)\setminus\widetilde G)\cap B)$. If $W$ is the union of the maximal runs
$[u_r,v_r)$ of white intervals, then $(W+s)\setminus W\subset\bigcup_r[v_r,v_r+s)$, so $m((W+s)\setminus W)\le s\cdot\#\{\text{white intervals}\}=\frac{s\,m(W)}{M\tau}$.
For a black $J_i=[a,a+M\tau)$, $(G+s)\cap J_i\subset((G\cap J_i)+s)\cup((G\cap[a-s,a))+s)$ with $[a-s,a)\subset J_{i-1}$. If $J_{i-1}$ is white,
the second set lies in $[a,a+s)\subset(W+s)\setminus W$, which is already counted. If $J_{i-1}$ is black, it has measure at most
$m(G\cap J_{i-1})$. Hence $m((\widetilde G+s)\setminus\widetilde G)\le\frac{s\,m(W)}{M\tau}+2m(G\cap B)$; integrate over $\omega$.
Case (C): $2\beta_E\le\frac x{8n}$. Since $x'\ge x$ and $n'\le n$, we have $\frac{x'}{2n'}\ge\frac{x'}{2n}$. For $s<3n^4\tau\ (\le M\tau)$ we get
$\Delta_s(\widetilde E)<\frac{3n^4}{M}x'+\frac x{8n}\le\frac{3x'}{8n}+\frac{x'}{8n}=\frac{x'}{2n}\le\frac{x'}{2n'}$, using $\mu(W)\le x'$. So $s_0(\widetilde E)\ge3n^4\tau$ and
$\tau'\ge3n^4\tau/n'\ge3n^3\tau$. Case (S): $2\mu(E\cap B_{x^2})<2x^2\le\frac x{16n}$ by (8.1), and the same computation with $s<2n^4\tau$ gives
$\Delta_s(\widetilde E)<\frac{x'}{4n}+\frac{x'}{16n}<\frac{x'}{2n'}$. $\square$

When $N=1$ we have $\tau>\frac1{8n^5}$, and Remark 9.4 ends the recursion at cost $C_7L(L+\log(8n^5))=O(L^2)$. Every step of the recursion
of §8 therefore multiplies the scale by at least $2n^3$, until $\tau>\frac1{8n^5}$ and one step of Theorem 9.1 finishes. A chain of $k$
steps starting from $E$ needs $\ell(E)\ge3k\log n$ roughly.

### 5.2 Amortizing cheap steps against Theorem 9.1 [failed — structural]

By Remark 9.4, $\log(\|f\|^2/\int_E|f-b|^2)\le C_7L(L+\ell(E))$. The $\ell$-dependence comes from the factor $\tau^{-(2n+1)}$ in the proof of
Theorem 9.1, which is the local-approximation loss over the whole circle ($M=\frac1\tau$). The idea was to use the potential
$\Phi(E)=\min\{F(x),\ c\,n\,\ell(E)+O(L^2)\}$: by Lemma C6, a cheap step lowers $\ell$ by at least $\log(3n^3)$, and one would like this to
pay for the step. The numbers:

| | leading term |
|---|---|
| cost of a cheap step, $\log K_C$: $(2n+1)\log(C_Wn^3)+(2n+1)\log(16n^5)+4n\log(C_2n)$ | $\approx(6+10+4)\,n\log n=20\,n\log n$ |
| saving in the terminal bound: $(2n+1)\log(3n^3)$ | $\approx6\,n\log n$ |

The deficit does not depend on the choice of parameters. With $\gamma=n^{-b}$, the last term of Lemma 8.1 forces $M\gtrsim n^{b+2}$, so
write $M=n^a$ with $a\ge b+2$. The scale grows by about $M/n^2=n^{a-2}$, which saves about $2(a-2)\,n\log n$. The step costs at least
$2(a+b)\,n\log n+4n\log n$. The deficit is at least $2(b+4)\,n\log n$. The reason: the terminal step pays the local-approximation
factor once, at the final scale, while each cheap step pays the same kind of factor ($M^{2n+1}$), plus a Turán factor and the
$(C_2n)^{4n}$ of Lemma 4.3. So no potential of the form $F(\mu)+c\,n\log\frac1\tau$ absorbs the cheap steps. Combining Lemma C6 with
the step count gives only $\log D_E\le C\bigl(L^3+\min\{L^3\log L,\ L\,\ell(E)\}\bigr)$, which is already the minimum of Theorem 1.4 and
Remark 9.4.

### 5.3 The other suggested routes [failed]

* *Adaptive $n(\nu)$.* $n$ must be at least $d(x/2)+1$, which is $\ge c\log\frac2x$ by Proposition 3.3 (sharp). A larger $n$ lowers the
  gain $\frac x{4n}$ and raises every factor. Choosing $n$ along the chain changes only constants.
* *Sharper count in Lemma 8.1.* Lemma 8.1 is sharp (Remark 8.2(a)), and so is its last term. When that term is large, $E_\omega$ consists
  of dense runs of grid intervals of length $M\tau$ next to black intervals; then $\Delta_s$ is mostly boundary displacement and there is
  nothing to fill. The only way out is a step at the coarser scale $M\tau$, i.e. Theorem 9.1 or Corollary 9.2, whose cost depends on
  $\log\frac1{M\tau}$ (back to §5.2).
* *Other potentials.* Both $F(\mu)$ (the paper) and $F(\mu)+c\,n\,\ell$ (§5.2) leave the per-doubling count unchanged:
  $\approx4n$ cheap steps of cost $\approx20n\log n$. We expect every potential that depends only on $\mu$ and the scale to meet the
  same deficit [heuristic].

### 5.4 The obstruction family is not an obstruction for DL; a reduction

[heuristic] Take the Cantor-type product sets of Heuristics 7.7 and 8.8 with hole density $\eta=\frac Cn$, $C>4$. This is the range of
Example 7.2, where the progression condition already fails at one level. The paper takes $\eta\asymp\frac{\log n}n$, which gives
$L^3$; the smaller $\eta$ is worse for the method. On these sets the recursion of §8 pays $L^3\log L$: about $4nL$ cheap steps, each
filling one level, with scale ratios $\ge3n^3$ (Lemma C6). So $\ell(E)\approx12BL^2\log L$, and Remark 9.4 gives the same order.
Theorem C gives these sets the power 2 directly, with no doubling chain. More generally:

**Proposition C7 (reduction of DL) [proved; routine modification of Proposition 8.5].** Fix $A'\ge1$. Suppose there are absolute
$c,C>0$ such that every admissible $(E,f,b)$ with $x=\mu(E)\le x_*$ in case (C) of Lemma 8.3, such that $E$ contains no product set
$\Omega_1\times G$ with $\mathcal P(\Omega_1)m(G)\ge x^{A'}$, admits a measurable $\widetilde E\supset E$ satisfying either
(i) $\mu(\widetilde E)\ge(1+\frac{c\log n}n)x$ and $\int_{\widetilde E}|f-b|^2\le e^{Cn\log n}\int_E|f-b|^2$, or
(ii) $\mu(\widetilde E)\ge(1+\frac cn)x$ and $\int_{\widetilde E}|f-b|^2\le e^{Cn}\int_E|f-b|^2$.
Then $\log D(\nu)\le C'\log^3\frac2\nu$, i.e. $(\mathrm{DI}_3)$ holds, and the doubling inequality of Problem 7.4 holds.
*Proof.* Proposition 8.4 holds with the extra terms $\exp(C_{A'}L^2)$ (Theorem C, for sets containing a large product set) and
$K'(x)D(\psi'(x))$, where $\psi'(x)=x(1+\frac{c\log n}n)$ and $\log K'\le C''L\log L$ (or $\psi'(x)=x(1+\frac cn)$ and $\log K'\le C''L$).
Run the proof of Proposition 8.5 with $F=\Lambda_*+C_6'L^3$. Step (iii) becomes
$F(x)-F(\psi'(x))\ge C_6'\cdot2.9L^2\cdot\frac{c\log n}{2n}\ge\frac{1.4\,c\,C_6'}{2B}L\log L$ (as $BL\le n\le2BL$ and $\log n\ge\log L$),
which is $\ge C''L\log L$ for $C_6'$ large; the variant (ii) is the same without $\log$. Step (iv) is $F(x)-F(2x)\ge1.3C_6'L^2\ge C_5L^2$.
Finally $C_{A'}L^2\le F(x)$. The doubling inequality follows as in Corollary 8.6. $\square$

So DL (and $(\mathrm{DI}_3)$) is reduced to a better cheap step on sets that contain no product set of polynomial measure. Since every
known hard example for the method is a product set, the remaining obstruction family consists of the *twisted* Cantor sets
$E=\{(\omega,\theta):\omega\in\Omega_1,\ \theta-\phi(\omega)\in G\}$ whose twist $\phi$ depends on many signs (by Corollary C3 it must depend on
$\gtrsim\log^{2}\frac1\mu$ signs to escape the power 3). [heuristic] All quantities used by the spreading method — $\mu$,
$\Delta_s$, the progression measures of Lemma 5.2, and the densities on grid intervals (with the grid rotated by $\phi(\omega)$) — are
the same for $E$ and its twists. So the method cannot tell twisted Cantor sets from product ones, while Theorem C uses exactly the
product structure.

### 5.5 The missing lemma (precise)

**Missing Lemma DL′.** The hypothesis of Proposition C7: a cheap step of cost $e^{O(n)}$ with gain $\frac cn\mu(E)$, or of cost
$e^{O(n\log n)}$ with gain $\frac{c\log n}n\mu(E)$. It is needed only in case (C), and only for sets without product subsets of
polynomial measure. Evidence and constraints:
(1) In the present framework the cost of a step is at least $M^{2n+1}$ with $M\gtrsim n^2/\beta$ (last term of Lemma 8.1, which is
sharp), so $e^{O(n)}$ requires replacing Lemma 4.3 (local approximation with loss $M^{n}$) on the long intervals. For the general
class $\mathrm{Exp}_{\tt loc}$ the loss $M^{n}$ appears to be necessary [heuristic], so the improvement would have to use the
special structure of $f$ (Rademacher series), as Theorem C does.
(2) A gain of $\frac{\log n}n\mu$ on the twisted Cantor sets with $\eta=\frac Cn$ ($C>4$) means filling holes at about $\log n$ levels at
once.
In Heuristic 8.8 a single-scale step fills only one level when the level ratio is $R=q_J/q_{J-1}\gg16n^4$ (from $n\tau\lesssim q_J^{-1}$ and
$16n^5\tau\ll q_{J-1}^{-1}$). To fill $j$ levels, the grid intervals must be as long as the holes of level $J-j+1$, about
$\eta q_{J-j+1}^{-1}\approx\eta nR^{j-1}\tau$. So $M\gtrsim R^{j-1}$, and the factor $M^{2n+1}$ alone is $\ge(16n^4)^{2n(j-1)}$. Each filled
level still costs at least $e^{8n\log n}$, a doubling still needs about $n$ levels, and so a doubling costs $e^{\Theta(n^2\log n)}$
however the levels are grouped. Multi-level steps change only the constant, not the $\log L$ [heuristic computation].
(3) Corollary C5: a set on which DL′ fails must be product-poor and fine-scaled.

## 6. Below 3, and lower bounds

**6.1 Below 3.** By §5.5(2), multi-scale steps do not beat single-scale steps while the local approximation costs $M^{2n}$. As
in the discussion after Problem 10.1: if every step of cost $\exp(C\log\frac2\mu\log\log\frac e\mu)$ multiplied the measure by
$1+\log^{-1+\delta}\frac2\mu$, then $\kappa^*\le3-\delta$. By the argument of Proposition C7, such steps are needed only on sets
containing no product set of polynomial measure; the others are finished by Theorem C at cost $O(\log^2\frac2\mu)$. No proof of
such steps is known [open].

**6.2 Lower bounds $\kappa^*>2$ [failed].** Every explicit family we could analyse satisfies the power 2:
(a) product sets with any $\Omega_1$, any $G$, any random constant (Theorem C);
(b) unions of $K\le\exp(O(\log\frac1\mu))$ products (Corollary C'), sets whose sections depend on $O(\log\frac1\mu)$ signs, and twisted
products with twists depending on $O(\log\frac1\mu)$ signs (Corollary C3);
(c) sets whose sections are unions of arcs of length $\ge\mu^{A}$ (Corollary 9.2), including twisted arcs;
(d) atoms with Thue–Morse (Prouhet–Tarry–Escott) sign patterns $t_k=(-1)^{(\text{binary digit sum of }k)}$. On
$X=\{\xi_k=t_k,\ k<2^m\}$, $f=\sum_{k<2^m}\xi_ke(k\theta)$ equals $p(\theta)=\prod_{i<m}(1-e(2^i\theta))$, which vanishes to order $m$ at $0$. For
$g\le2^{-m}$,
$\int_{-g}^g|p|^2\approx(2\pi)^{2m}2^{m(m-1)}\frac{2g^{2m+1}}{2m+1}$ and $\|f\|^2=2^m$. With $E=X\times[-g,g]$ and $\mu=2^{1-2^m}g$, the ratio is
$\|f\|^2/\int_E|f|^2\approx2^{2^m}g^{-2m-1}C^{-m}2^{-m^2}$. Since $m\le\log_2\log_2\frac1\mu$, its logarithm is
$O(\log\frac1\mu\log\log\frac1\mu)$: a power close to 1, worse than the NNS example. Such atoms are in any case covered by
Remark 8.9.
By Corollary C5, a family showing $\kappa^*>2$ would have to be twisted, with sections depending on $\gg\log\frac1\mu$ signs, and
fine-scaled, with $s_0<\mu^A$ for all $A$. Its functions need $\gg\log\frac1\mu$ coefficients. We know no such explicit candidate.

**6.3 A question suggested by Theorem C.** Does Theorem C extend to twisted product sets
$E=\{\theta-\phi(\omega)\in G,\ \omega\in\Omega_1\}$ with arbitrary measurable $\phi$? The proof goes through formally with $\widetilde S$
replaced by $\langle\widehat S(c,\beta),(c,\beta)\rangle=\int_{\Omega_1}|\sum_kc_ke(k\phi(\omega))\xi_k-\beta b'|^2d\mathcal P$, since
$\int_E|f-b|^2=\int_G\langle\widehat Sx(\theta),x(\theta)\rangle\,dm$ and the average over $\theta\in\mathbb T$ is unchanged. Two ingredients fail.
The twisted system $e(k\phi)\xi_k$ is not orthonormal, so $\widehat S$ need not be bounded (the bound $2F$ in (3.1) is lost). And the
lower tail of Lemma 3.1 would be needed uniformly in $\theta=\phi(\omega)$, i.e. for $\inf_\theta K_W(\omega,\theta)$. A positive answer would
remove the obstruction family of §5.4 altogether.

## 7. Numerics [numerical]

`code_C/check_curve_turan.py` (items 1–3), output in `code_C/check_curve_turan_out.txt`, and `code_C/check_scale_growth.py` (item 4).
Both were run at `nice -n 10` with 2 threads, in about 6 s and 2 s.
1. Cauchy–Binet and the Gram distance formula: 200 random complex instances ($N\le8$, $d\le4$), maximal relative error
   $2.2\cdot10^{-14}$.
2. Lemma C1: random curves with 12 integer frequencies in $[-40,40]$, random subspaces with $d\in\{1,2,3,4,6\}$, and $G$ a union of 1
   or 5 random arcs with $m(G)\in\{0.3,0.1,0.03\}$, 20 trials per cell. The effective constant
   $A_{\rm eff}=m(G)/(\int_GF/\int F)^{1/(2d+1)}$ is at most $0.46$ in all 600 trials, so any $A\ge2$ is consistent. Extremal
   configuration: $V=\mathrm{span}\{x(t_0),x'(t_0),\dots,x^{(d-1)}(t_0)\}$, $G$ an arc centred at $t_0$. Then $\int_GF/\int F\asymp m(G)^{2d+1}$
   (the ratio divided by $m(G)^{2d+1}$ stabilises as $m(G)\to0$, for $d=1,\dots,4$), so **the exponent $2d+1$ in Lemma C1 is attained**.
3. Product sets, $b=0$: $T_E=S\circ T_G$ (Schur product of $S_{kl}=\mathbb E[\mathbf 1_{\Omega_1}\xi_k\xi_l]$ and $(T_G)_{kl}=\widehat{\mathbf 1_G}(k-l)$)
   on the frequencies $0,\dots,15$, with $\Omega_1$ determined by 10 signs. Events: the NNS event, an atom, random events with
   $p=\frac18,\frac1{32}$, a majority event. Sets: arcs, two Cantor-type sets, a random union of arcs. In all 25 cases
   $A_{\rm eff}=g/(4\lambda_{\min}/p^2)^{1/(2d+1)}\le0.47$, consistent with Theorem C ($\lambda_{\min}\ge\frac{p^2}4(\frac gA)^{2d+1}$ for $b=0$).
   The smallest $\lambda_{\min}$ relative to $\mu$ occurs for an atom times an arc ($\log\frac1{\lambda_{\min}}/\log^2\frac1\mu\le0.69$).
   These are illustrations on a finite window (an upper bound for the true infimum), not evidence about large $L$.
4. Lemma C6, the inequality $\Delta_s(\widetilde E)\le\frac s{|J|}\mu(W_\gamma)+2\mu(E\cap B_\gamma)$ (`code_C/check_scale_growth.py`, output
   `check_scale_growth_out.txt`): discretized circle ($2^{12}$ points), 1–5 equally likely sections (random intervals, sparse sets,
   periodic blocks, 4-level Cantor sets), random partitions ($N=2^1,\dots,2^9$), $\gamma\in[10^{-3},1]$, several $s\in[0,|J|]$. No violation
   in 17605 instances; 14 cases are within 10% of equality.

## 8. Openness re-check (2026-12-09)

Web searches (NNS distributional inequality / exponent; log-integrability of Rademacher Fourier series 2026; Turán lemma for the
distance from an exponential curve to a subspace) found nothing newer than the final paper on the exponent: NNS (power 6) remains
the published state. We did not find Lemma C1 or Theorem C in the literature. Lemma C1 is elementary (Cauchy–Binet plus
Theorem 2.6), so it may be folklore. Theorem C extends Remark 8.9 of the paper.

## 9. Claims ledger

| # | Claim | Status |
|---|---|---|
| C1 | Lemma C1 (curve-Turán): $\int_G\mathrm{dist}(x,V)^2\ge(m(G)/A)^{2d+1}\int_{\mathbb T}\mathrm{dist}(x,V)^2$ for exponential curves in $\ell^2$, $\dim V=d$; exponent sharp | [proved] (§2); sharpness [numerical] (§7) |
| C2 | Lemma C2: dimension lemma for events, $\dim\mathbf 1_{[0,p/2)}(S)<c_0^{-1}\log\frac6p$ | [proved] (proof of Lemma 3.1 / Theorem 1.3 with $\theta$ suppressed) |
| C | **Theorem C**: product sets $\Omega_1\times G$, any event, any measurable $G$, random constants: $\int_E|f-b|^2\ge\frac{p^2}{10}(g/A)^{2d+3}\|f\|^2$; hence $\exp(C\log\frac6p\log\frac{2A}g)\le\exp(C\log^2\frac2\mu)$ — **power 2** | [proved] (§3) |
| C′ | Unions of $K$ product sets: $\exp(C\log^2\frac{2K}\mu)$ | [proved] |
| C3 | Sections depending on $s$ signs: $\exp(C(s+1)\log\frac2\mu)$; twisted products with $s$-sign twists | [proved] |
| C4 | Stability: product set minus an exceptional set of measure $\le\exp(-C\log^2\frac2\mu)$ | [proved] |
| C5 | Shape of a counterexample to $(\mathrm{DI}_\kappa)$, $\kappa>2$: no product subsets of measure $\ge e^{-L^{\kappa/2}}$, sections depend on $\gtrsim L^{\kappa-1}$ signs, plus the known (c), (d) | [proved] (collects C, C′, C3 with paper results) |
| — | The Cantor-type sets of Heuristics 7.7, 8.8 and the candidates of Problem 10.2 satisfy the power 2 (any $\Omega_1$, any $b$) | [proved] (Theorem C) |
| C6 | Scale growth: each step of the §8 recursion (with $N\ge2$) multiplies $\tau$ by $\ge3n^3$ (case C) or $\ge2n^3$ (case S) | [proved] (§5.1); key inequality [numerical] check (§7.4) |
| — | Amortizing cheap steps against Theorem 9.1 (cost $\approx20n\log n$ vs saving $\approx6n\log n$; deficit $\ge2(b+4)n\log n$ for all thresholds) | [failed] — structural (§5.2) |
| — | Adaptive $n$; sharper count in Lemma 8.1; other potentials | [failed] (§5.3) |
| C7 | Reduction: DL and $(\mathrm{DI}_3)$ follow from a better cheap step (cost $e^{O(n)}$ & gain $\frac cn$, or cost $e^{O(n\log n)}$ & gain $\frac{c\log n}n$) on case-(C) sets **without product subsets of polynomial measure** | [proved] (routine modification of Proposition 8.5) |
| — | The remaining obstruction family for DL consists of twisted Cantor sets (twist depending on many signs); the method cannot distinguish twists | [heuristic] (§5.4) |
| — | Multi-level steps in the present framework cost $\ge e^{8n\log n}$ per filled level, so they do not remove $\log L$ | [heuristic computation] (§5.5) |
| DL | Problem 7.4 exactly, $(\mathrm{DI}_3)$ | **open** (missing lemma DL′, §5.5) |
| κ | $\kappa^*<3$; $\kappa^*>2$ | **open**; lower-bound attempts (products, unions, few-sign sections, arcs, Thue–Morse atoms) [failed] — all satisfy the power 2 or less (§6.2) |
| Q | Theorem C for twisted product sets with arbitrary twist | open question (§6.3) |
