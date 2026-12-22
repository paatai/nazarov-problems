Curated by Paata Ivanisvili

# Constructor A2 (supplement to `constructor_A.md`): N089, an explicit constant for flat harmonics

Target `spherical-harmonics-count-upper`, supplement, 22 December 2026. `constructor_A.md` (md5 3d27bee5db7983b3058d04d1ff126034) is not changed. Notation, (0.1) and Theorem 1 are taken from there: $\mathcal H_n$, $Z(f)$, $N(f)$, $\theta_n$, $j_1=j_{0,1}$; $\mathbb E_C\#(C\cap\Gamma)=\frac1\pi\mathcal H^1(\Gamma)$ for random great circles $C$; $N(f)\le\frac{\mathcal H^1(Z(f))}{2\pi\sin\theta_n}$, $n\sin\theta_n\to j_1$. $P_n$ is the Legendre polynomial, $I_0$ the modified Bessel function.

## Status

| | statement | status |
|---|---|---|
| Theorem 5 | $\mathcal H^1(Z(f))\le\frac{2\pi}t\big(\frac12\log P_n(\cosh2t)+\kappa(f)\big)$ for all $t>0$, where $\kappa(f)$ is the logarithm of the quotient of the quadratic and the geometric mean of $\lvert f\rvert$. So harmonics with bounded $\kappa(f)$ have at most $(\Theta(\kappa)/j_1+o(1))n^2$ nodal components with an explicit $\Theta(\kappa)<1$; e.g. $0.357n^2$ for $\kappa(f)\le\frac12$. | [proved] |

**Why it is here.** Theorem 3 of `constructor_A.md` gives $\kappa_N<1/j_1$ without an explicit gain. Theorem 5 gives an explicit gain for every single $f$ in terms of one number, and it says what sequences close to the bound $1/j_1$ must look like: their amplitudes vary strongly. **Not claimed:** an explicit bound below $1/j_1$ for all $f$.

---

## 1. Statement and proof

For $0\ne f\in\mathcal H_n$ let
$$\kappa(f)=\frac12\log\Big(\frac1{4\pi}\int_{S^2}f^2\Big)-\frac1{4\pi}\int_{S^2}\log|f|\ \in[0,\infty)$$
($\ge0$ by Jensen's inequality). $\kappa(f)$ is small if $|f|$ has the same size almost everywhere.

> **Theorem 5.** For all $0\ne f\in\mathcal H_n$ and $t>0$
> $$\mathcal H^1(Z(f))\le\frac{2\pi}t\Big(\frac12\log P_n(\cosh2t)+\kappa(f)\Big).\tag{5.1}$$
> Consequently, for every $K\ge0$,
> $$\limsup_{n\to\infty}\frac1{n^2}\max\{N(f):0\ne f\in\mathcal H_n,\ \kappa(f)\le K\}\le\frac{\Theta(K)}{j_1},\qquad\Theta(K)=\inf_{\tau>0}\frac{\log I_0(2\tau)+2K}{2\tau}<1 .$$

For instance $\Theta(\frac12)/j_1=0.3559\ldots$ and $\Theta(\log2)/j_1=0.3868\ldots$ [numerical values of an explicit function]. In particular, if $N(f_k)/n_k^2$ tends to a limit larger than $\Theta(K)/j_1$, then $\kappa(f_k)>K$ for large $k$: sequences with many components have amplitudes that vary strongly. (The examples with about $n^2/4$ components are exponentially small in the polar caps, so $\kappa(f)\ge cn$ for them.)

*Proof.* Let $(q,e)$ be a uniformly distributed orthonormal pair in $\mathbb R^3$. $f$ is a polynomial on $\mathbb R^3$, hence defined on $\mathbb C^3$. Put $T(\zeta)=f(\cos\zeta\,q+\sin\zeta\,e)$, $\zeta\in\mathbb C$; this is a trigonometric polynomial, $\not\equiv0$ almost surely.

*Zeros.* $T(\zeta)=A\prod_l\sin\frac{\zeta-z_l}2$ and $\frac1{2\pi}\int_0^{2\pi}\log|\sin\frac{s+iy}2|\,ds=\frac{|y|}2-\log2$. So $m(t)=\frac1{2\pi}\int_0^{2\pi}\log|T(s+it)|\,ds$ satisfies
$$m(t)-m(0)=\frac12\sum_l\big(|t-\operatorname{Im}z_l|-|\operatorname{Im}z_l|\big).$$
A real zero contributes $\frac t2$, a pair $z_l,\bar z_l$ of non-real zeros contributes $\max(t-|\operatorname{Im}z_l|,0)\ge0$. Hence $m(t)-m(0)\ge\frac t2\,\#(C\cap Z(f))$, where $C$ is the great circle through $q,e$. Take expectations. The distribution of the function $T(s+\cdot)$ does not depend on $s\in\mathbb R$; so $\mathbb E\,m(t)=\mathbb E\log|T(it)|$ and $\mathbb E\,m(0)=\frac1{4\pi}\int\log|f|$. With (0.1)
$$\frac t{2\pi}\,\mathcal H^1(Z(f))\le\mathbb E\log|T(it)|-\frac1{4\pi}\int_{S^2}\log|f| .\tag{5.2}$$

*Growth.* $\mathbb E\log|T(it)|\le\frac12\log\mathbb E|T(it)|^2$, and $T(it)=f(w)$ with $w=\cosh t\,q+i\sinh t\,e$. Let $Y_1,\dots,Y_{2n+1}$ be a real orthonormal basis of $\mathcal H_n$ for the normalized measure $\frac{dx}{4\pi}$, $f=\sum c_kY_k$. The matrix $\mathbb E\,Y_k(w)\overline{Y_l(w)}$ commutes with the irreducible representation of $SO(3)$ on $\mathcal H_n\otimes\mathbb C$; so it is $\gamma\delta_{kl}$. The addition theorem $\sum_kY_k(x)Y_k(y)=(2n+1)P_n(x\cdot y)$, $x,y\in S^2$, is an identity between polynomials in $x,y$ (after multiplication of the terms of $P_n$ by powers of $x\cdot x$ and $y\cdot y$); so it holds for $x,y\in\mathbb C^3$ with $x\cdot x=y\cdot y=1$ (bilinear product). $w\cdot w=\cosh^2t-\sinh^2t=1$ and $w\cdot\bar w=\cosh2t$. Hence
$$(2n+1)\gamma=\mathbb E\sum_k|Y_k(w)|^2=\mathbb E\sum_kY_k(w)Y_k(\bar w)=(2n+1)P_n(\cosh2t),$$
and $\mathbb E|T(it)|^2=\gamma\sum c_k^2=P_n(\cosh2t)\,\frac1{4\pi}\int f^2$. Insert this into (5.2): (5.1) follows.

*Consequence.* Let $t=\tau/n$, $\tau>0$ fixed. By the Mehler–Heine formula $P_n(\cos\frac zn)\to J_0(z)$, locally uniformly in $z\in\mathbb C$, $P_n(\cosh\frac{2\tau}n)\to J_0(2i\tau)=I_0(2\tau)$. By Theorem 1, $N(f)\le\frac{\mathcal H^1(Z(f))}{2\pi\sin\theta_n}\le\frac1{\sin\theta_n}\cdot\frac n\tau\big(\frac12\log P_n(\cosh\frac{2\tau}n)+K\big)$ if $\kappa(f)\le K$; divide by $n^2$, let $n\to\infty$ and take the infimum over $\tau$. $\Theta(K)<1$, because $\log I_0(2\tau)=2\tau-\frac12\log(4\pi\tau)+o(1)$ as $\tau\to\infty$. $\square$

*Remarks.* 1. For $t\to\infty$, (5.1) gives back $\mathcal H^1(Z(f))\le2\pi n$. The gain for finite $t$ comes from averaging over directions: a plane wave grows like $e^{|k\cdot e|\tau}$, and $\int\cosh(2k\cdot e\,\tau)\,de$ is smaller than $e^{2\tau}$ by the factor $\sqrt{4\pi\tau}$.
2. (5.1) was tested numerically for random, zonal and separable harmonics of degree 24 (`code_A/flatness_output.txt`).

## 2. Credit

Jensen's formula on complexified geodesics and the growth of eigenfunctions in the complex domain are standard tools for nodal sets (H. Donnelly, C. Fefferman 1988; S. Zelditch, *Complex zeros of real ergodic eigenfunctions*, 2007). The mean square of $\mathcal H_n$ on complex points is the usual reproducing kernel $P_n(w\cdot\bar w)$. I have not found inequality (5.1) or its use for counting components. No claim of novelty for the tools.

## 3. Steps to attack hardest

1. $\mathbb E\,m(t)=\mathbb E\log|T(it)|$: invariance of the law of $T$ under real translations, integrability of $\log|T(s+it)|$.
2. The matrix $\mathbb E\,Y(w)Y(w)^*$ is a multiple of the identity: $w=w(q,e)$ is transported by the rotation which moves $(q,e)$.
3. The addition theorem at the complex pair $(w,\bar w)$; $w\cdot w=1$, $w\cdot\bar w=\cosh2t$.
4. $\Theta(K)<1$ and the two numerical values.

## 4. Proposed line for the sheet (LaTeX)

```latex
\emph{Flat harmonics.} Let $\kappa(f)$ be the logarithm of the quotient of the quadratic mean and the geometric mean of $|f|$ on
the sphere. Then $\mathcal H^1(Z(f))\le\frac{2\pi}{t}\bigl(\frac12\log P_n(\cosh 2t)+\kappa(f)\bigr)$ for every $t>0$. Hence
harmonics with $\kappa(f)\le K$ have at most $(\Theta(K)/j_{0,1}+o(1))\,n^2$ nodal components, with an explicit $\Theta(K)<1$
(for example $0.357\,n^2$ for $K=\frac12$); sequences with more components must have strongly varying amplitudes.
```
