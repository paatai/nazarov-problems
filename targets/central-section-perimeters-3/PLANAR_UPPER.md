Curated by Paata Ivanisvili

# N114, planar upper bound: a closed form and a certified table (for (P) in NOTE_A4.md, Section 6.2)

22 December 2026. First version 10:39 PT (Sections 1, 2), with Sections 3–5: 10:41 PT; Section 3b: 11:37 PT. Notation as in `NOTE_A4.md`. This file concerns only the inequality $a(S)<U(\rho_0,x)$ in (P). It says nothing about the lower bound $L$ or about (Q), and it does not prove N114.

## 1. Result

For $\lambda>0$ and $x\in\mathbb R$ let $\hat x=|x|/\sqrt{1+x^2}$ and
$$\Sigma(\lambda,x)=\lambda\int_0^\pi e^{\lambda\sin m}\sin m\,dm+2\int_0^{|x|}\sinh\Bigl(\frac{\lambda\tau}{\sqrt{1+\tau^2}}\Bigr)d\tau,\qquad A(\lambda,x)=|x|\,e^{\lambda\hat x}.\tag{1.1}$$

    10|> **Theorem U.** Let $S$ be the boundary of a planar origin-symmetric convex body with perimeter $2\pi$, let $\rho_0=\rho_S(0)$, and let $x$ be a support slope of $S$ at $A_0$. For every $\lambda>0$:
> (a) if $\Sigma(\lambda,x)>2A(\lambda,x)$, then $a(S)\le\lambda\pi-2\rho_0\ln\Sigma(\lambda,x)$;
> (b) if $A(\lambda,x)<\Sigma(\lambda,x)\le2A(\lambda,x)$, then $a(S)\le\lambda\pi-\rho_0\ln\bigl(4A(\Sigma-A)\bigr)$.

No other property of $S$ is used (neither $\mu_*\le\rho_S\le M_*$ nor (6.1)). In (a) the free angle $m_+$ of Section 6.2 is eliminated: (a) is the minimum of the bound of Section 6.2 over $m_+$. In (b) $4A(\Sigma-A)=\Sigma^2-(\Sigma-2A)^2$, so (b) is almost the same number as (a) if $\Sigma-2A$ is small.

## 2. Proof

By reflection let $x\ge0$; put $\alpha=\arctan x\in[0,\frac\pi2)$, $E(m)=e^{\lambda\sin m}$. So $\hat x=\sin\alpha$ and $A=xE(\alpha)$. Coordinates: $(z,s)=(\rho\sin r,\rho\cos r)$ for the right half $0<r\le\frac\pi2$; for the left half we write $r$ for $-r$ and use the same coordinates after reflection. The support line is $s=\rho_0+xz$ on the right and $s=\rho_0-xz$ on the left.

**2.1 The two arcs.** For $m\in\mathbb R$ let
    20|$$G_+(m)=\lambda\int_{-\alpha}^mE\sin m'\,dm'-xE(-\alpha),\qquad G_-(m)=\lambda\int_\alpha^mE\sin m'\,dm'+xE(\alpha).$$
*For every $m$: $G_+(m)+G_-(\pi-m)=\Sigma(\lambda,x)$.* Indeed $\int_\alpha^{\pi-m}E\sin=\int_m^{\pi-\alpha}E\sin$, so the sum is
$\lambda\int_{-\alpha}^{\pi-\alpha}E\sin m\,dm+2x\sinh(\lambda\sin\alpha)=\lambda\int_0^\pi E\sin m\,dm-2\lambda\int_0^\alpha\cosh(\lambda\sin m)\sin m\,dm+2\tan\alpha\sinh(\lambda\sin\alpha)$.
The derivative of the last two terms with respect to $\alpha$ is $2\sec^2\alpha\,\sinh(\lambda\sin\alpha)$, and they vanish for $\alpha=0$. Substitute $\tau=\tan m$.

*Case (a).* $G_+$ is increasing on $[0,\pi-\alpha]$, $G_+(0)\le0$, and $G_+(\pi-\alpha)=\Sigma-G_-(\alpha)=\Sigma-A>\frac12\Sigma$. So there is $m_+\in(0,\pi-\alpha)$ with $G_+(m_+)=\frac12\Sigma$; let $m_-=\pi-m_+\in(\alpha,\pi)$. Then $G_-(m_-)=\frac12\Sigma$.
*Case (b).* Let $m_+=\pi-\alpha$ and $m_-=\alpha$. Then $G_+(m_+)=\Sigma-A>0$ and $G_-(m_-)=A>0$.

Right arc: let $z_+=\rho_0E(-\alpha)/G_+(m_+)>0$ and, for $-\alpha\le m\le m_+$,
$$z(m)=z_+E(m)/E(-\alpha),\qquad s(m)=\lambda\int_m^{m_+}z(m')\sin m'\,dm'.$$
    30|Then $s(-\alpha)=\frac{z_+}{E(-\alpha)}\bigl(G_+(m_+)+xE(-\alpha)\bigr)=\rho_0+xz_+$, so the arc starts on the support line; $s(m_+)=0$; and $z'=\lambda z\cos m$, $s'=-\lambda z\sin m$, so $m$ is the angle of the outer normal $(\sin m,\cos m)$. Left arc: the same with $z_-=\rho_0E(\alpha)/G_-(m_-)$, $\alpha\le m\le m_-$, $z(m)=z_-E(m)/E(\alpha)$; it starts at $s(\alpha)=\rho_0-xz_-$. In case (b) the left arc is one point: $z_-=\rho_0/x$, $s=0$.

**2.2 The arcs are graphs in the polar angle.** Write $(z,s)=\rho(\sin r,\cos r)$ and $H(m)=s\cos m+z\sin m=\rho\cos(r-m)$. *On both arcs $r\in(0,\frac\pi2]$, $r=\frac\pi2$ only at the end, and $H>0$.*
$s$ increases for $m<0$ and decreases for $0<m<\pi$ to the value $0$ at the end; on the right arc $s(-\alpha)=\rho_0+xz_+>0$. So $s>0$ before the end, and $z>0$. From $z'=\lambda z\cos m$, $s'=-\lambda z\sin m$ we get, with the end value $m_\pm$ and with the initial value on the right arc,
$$H(m)=z(m_\pm)\sin m+\int_m^{m_\pm}\lambda z(m')\sin(m'-m)\,dm',\qquad H(m)=z_+\sin m+(\rho_0+xz_+)\cos m+\int_{-\alpha}^m\lambda z(m')\sin(m-m')\,dm'.$$
The first formula gives $H>0$ for $0\le m\le m_\pm$ (as $0<m_\pm<\pi$; for $m=0$ the integral is positive). In the second one the first two terms are $\rho_0\cos m+z_+\sin(m+\alpha)/\cos\alpha$; so $H>0$ for $-\alpha\le m\le0$.
Hence $\frac{dr}{dm}=\frac{sz'-zs'}{\rho^2}=\frac{\lambda z}{\rho^2}H>0$, and $r$ increases from a value $r_\pm\in(0,\frac\pi2]$ to $\frac\pi2$.

**2.3 The slope functions.** On the right let $\zeta(r)=r+\alpha$ for $0<r\le r_+$ and $\zeta(r)=r-m(r)$ for $r_+\le r\le\frac\pi2$; on the left $\zeta(r)=r-\alpha$ for $0<r\le r_-$ and $\zeta(r)=r-m(r)$ for $r\ge r_-$. These functions are continuous and piecewise smooth, with values in $(-\frac\pi2,\frac\pi2)$ (by 2.2; on the first part $\zeta$ increases to its value at $r_\pm$). On the first part $(\sin\zeta)'=\cos\zeta$. On the arcs $m'(r)=\frac{\rho^2}{\lambda zH}=\frac1{\lambda\sin r\cos\zeta}$, so $(\sin\zeta)'=\cos\zeta-\frac1{\lambda\sin r}$. At the end $\zeta(\frac\pi2)=\frac\pi2-m_\pm$, and $m_++m_-=\pi$, so the two values of $\sin\zeta(\frac\pi2)$ have the sum $0$. (In case (b) $r_-=\frac\pi2$ and $\zeta(\frac\pi2)=\frac\pi2-\alpha=\frac\pi2-m_-$.)
    40|
**2.4 The estimate.** Let $\rho(r)$ be the radial function of $S$ on the right half; it is Lipschitz. For every number $\zeta$ we have $\sqrt{\rho^2+\rho'^2}\ge\rho\cos\zeta+\rho'\sin\zeta$. We integrate from $\varepsilon$ to $\frac\pi2$, integrate by parts and let $\varepsilon\to0$. With the length $\ell_+$ of the right half of $S$ this gives
$$\lambda\ell_+\ge\lambda\rho(\tfrac\pi2)\sin\zeta(\tfrac\pi2)-\lambda\rho_0\sin\alpha+\int_{r_+}^{\pi/2}\frac{\rho\,dr}{\sin r}.$$
For $0<r\le r_+$ we have $\rho\le\rho_\ell:=\rho_0/(\cos r-x\sin r)$, where the denominator is positive because $r_++\alpha<\frac\pi2$. Since $\frac d{dr}\ln\frac{\sin r}{\cos(r+\alpha)}=\frac{\cos\alpha}{\sin r\cos(r+\alpha)}$ and $\rho_\ell=\rho_0\frac{\cos\alpha}{\cos(r+\alpha)}$,
$$\int_0^{r_+}\frac{\rho_\ell-\rho_0}{\sin r}dr-\rho_0\int_{r_+}^{\pi/2}\frac{dr}{\sin r}=\rho_0\ln\frac{\sin r_+\cos\alpha}{2\cos(r_++\alpha)}=\rho_0\ln\frac{z_+}{2\rho_0}.$$
So the right half of $a(S)$ is at most $\lambda\ell_++\lambda\rho_0\sin\alpha-\lambda\rho(\frac\pi2)\sin\zeta(\frac\pi2)+\rho_0\ln\frac{z_+}{2\rho_0}$. In the same way the left half is at most $\lambda\ell_--\lambda\rho_0\sin\alpha-\lambda\rho(-\frac\pi2)\sin\zeta_-(\frac\pi2)+\rho_0\ln\frac{z_-}{2\rho_0}$ (in case (b) $r_-=\frac\pi2$, the denominator $\cos r+x\sin r$ is positive, and the integral over the arc is absent). We add the two inequalities. $\ell_++\ell_-=\pi$, $\rho(\frac\pi2)=\rho(-\frac\pi2)$, and the boundary terms cancel:
$$a(S)\le\lambda\pi+\rho_0\ln\frac{z_+z_-}{4\rho_0^2}=\lambda\pi-\rho_0\ln\bigl(4\,G_+(m_+)\,G_-(m_-)\bigr),$$
because $E(\alpha)E(-\alpha)=1$. In case (a) $4G_+G_-=\Sigma^2$, in case (b) $4G_+G_-=4A(\Sigma-A)$. ∎

    50|*Remark (not needed).* In case (a) the two arcs, the segment of the support line between them and the reflected curve form a closed convex curve with equality in 2.4. So $\min_\lambda$ of the bound is the exact maximum of $a(S)$ if the perimeter of this curve is $2\pi$, which is the condition that $\lambda$ is a critical point.

**2.5 Properties used below.** For fixed $\lambda$: $\Sigma$ is even in $x$ and increases with $|x|$, $\partial_x\Sigma=2\sinh(\lambda\hat x)$, $0<\partial_x^2\Sigma=2\lambda\cosh(\lambda\hat x)(1+x^2)^{-3/2}$; $\Sigma-2A$ decreases in $x\ge0$, because its derivative is $-2\cosh(\lambda\hat x)-2\lambda x(1+x^2)^{-3/2}e^{\lambda\hat x}<0$. So if (a) can be applied for one $x>0$, then also for all smaller ones. The bounds are affine in $\rho_0$.

## 3. The explicit function $U$ (table and rule)

Let $M_*=\sqrt{\pi^2/4-1}$, $x_{\max}(\rho_0)=\sqrt{\rho_0^2/0.56^2-1}$ and $\mathcal A=\{(\rho_0,x):0.56\le\rho_0\le M_*,\ |x|\le x_{\max}(\rho_0)\}$. For the sections of a body with $\mathrm{per}_K\equiv2\pi$ all pairs $(\rho_0,x)$ lie in $\mathcal A$ (NOTE_A4, Section 1: $1+X\le\rho^2/\mu_*^2$).

*Table.* `code_PU/upper_table.txt`: numbers $T_{ik}$ with five decimals at the nodes $\rho_i=0.56+\frac i{100}$ ($0\le i\le66$), $x_k=\frac k{40}$ ($0\le k\le80$).
*Rule.* $T(\rho_0,x)$ is the bilinear interpolation of the $T_{ik}$ in the variables $\rho_0$ (not $\log\rho_0$) and $|x|$.

> **Proposition T (computer-assisted, ball arithmetic).** For every $S$ as in Theorem U with $(\rho_0,x)\in\mathcal A$:
> $$a(S)\le T(\rho_0,|x|)+0.00115 .\tag{3.1}$$
> So (P), upper half, holds with $U=T+0.0012$, and also with $U=T+0.02$.

*Proof.* The cells of the grid that meet $\mathcal A$ are $3207$ in number. For each of them the program `planar_upper.py` chooses one rational number $\lambda$ (stored in `upper_lambda.txt`) and proves in ball arithmetic: (1) $\Sigma-2A>0$ at the right end of the admissible part of the cell, hence for all smaller $x$ (2.5), so Theorem U(a) applies to all admissible points of the cell; (2) $\lambda\pi-2\rho_0\ln\Sigma(\lambda,x)-T(\rho_0,x)\le0.00115$ on the cell. For (2): the left side is affine in $\rho_0$, so only $\rho_i$ and $\rho_{i+1}$ matter; for fixed $\rho_0$ the function $T$ is affine in $x$ and
$$-\partial_x^2\bigl(-2\rho_0\ln\Sigma\bigr)\le2\rho_0\frac{\partial_x^2\Sigma}\Sigma\le\frac{4\rho_0\lambda\cosh(\lambda\hat x_{k+1})}{(1+x_k^2)^{3/2}\,\Sigma(\lambda,x_k)}=:B,$$
so the maximum over $[x_k,x_{k+1}]$ is at most the maximum of the two end values plus $\frac B8(x_{k+1}-x_k)^2$.
$\Sigma$ is evaluated by $\lambda\int_0^\pi e^{\lambda\sin m}\sin m\,dm=\sum_{k\ge0}\frac{\lambda^{k+1}}{k!}B_k$, $B_k=\int_0^\pi\sin^{k+1}$, $B_0=2$, $B_1=\frac\pi2$, $B_k=\frac k{k+1}B_{k-2}$, and
$\int_0^x\sinh\bigl(\frac{\lambda\tau}{\sqrt{1+\tau^2}}\bigr)d\tau=\sum_{j\ge0}\frac{\lambda^{2j+1}}{(2j+1)!}A_j$, $A_j=\int_1^P(1-p^{-2})^jdp$, $P=\sqrt{1+x^2}$, $A_0=P-1$, $A_j=\frac{2jA_{j-1}-P(1-P^{-2})^j}{2j-1}$; the remainders are bounded with $B_k\le2$ and $A_j\le P-1$. Output: `planar_upper.out`. ∎

*Without a table.* For every finite list of numbers $\lambda$ the minimum of the bounds of Theorem U over this list is an upper bound for $a(S)$. This needs no interpolation, and it is what I use in `code_Q2/`.

*Comparison with the floating point function `up` in `code_A4/a4_lib.py`* (its $\lambda$ start at $0.8$): `up` is larger than the exact value, by $0.12$ at $\rho_0=0.58$, $0.01$–$0.03$ at $\rho_0=0.7$, and at most $0.005$ for $\rho_0\ge0.9$ (admissible slopes, floating point).

## 3b. The function $U$ of PLANAR_INTERFACE.md (version 2)

There $U(\rho_0,x)=U_{\rm bil}(\rho_0,x^2)+0.01$, where $U_{\rm bil}$ is the bilinear interpolation of `code_A4/planar_tables.txt` in $(\rho_0,t)$, $t=x^2$.

> **Proposition I (computer-assisted, ball arithmetic).** For all $\rho_0\in[0.62,M_*]$ and $x^2\le\rho_0^2/0.62^2-1$: $a(S)\le U_{\rm bil}(\rho_0,x^2)+0.00108$. So the upper half of (P) in PLANAR_INTERFACE.md, version 2, is proved, with $0.0011$ in place of $0.01$.
> The same holds for all $x^2\le\rho_0^2/0.56^2-1$, $\rho_0\in[0.62,M_*]$, with $0.003$.

*Proof.* `code_PU/interface_upper.py` (outputs `interface_upper_0.62.out`, `interface_upper_0.56.out`). As in Proposition T, but on subcells in $(\rho_0,t)$, with $-\partial_t^2(-2\rho_0\ln\Sigma)\le2\rho_0(\partial_t^2\Sigma)^+/\Sigma$, $\partial_t\Sigma=\lambda(1+t)^{-1/2}S(\theta)$, $\theta=\frac{\lambda^2t}{1+t}$, $S(\theta)=\sum_n\frac{\theta^n}{(2n+1)!}$, $\partial_t^2\Sigma\le\lambda^3(1+t)^{-5/2}S'(\theta)$. The last node $1.2113637$ of the table is larger than $M_*$. ∎

*Continuity.* Let $\tilde u(\lambda;\rho_0,x)$ be the bound (a) or (b) of Theorem U, and $+\infty$ if $\Sigma\le A$. The two formulas agree for $\Sigma=2A$, so $\tilde u$ is continuous with values in $(-\infty,\infty]$, and $U_{\rm ex}(\rho_0,x)=\min_{0.3\le\lambda\le4}\tilde u(\lambda;\rho_0,x)$ is a continuous function with $a(S)\le U_{\rm ex}$. This is the function $U$ in `Q_CHECK.md`.

## 4. Tests (floating point, no part of the proof), `test_upper.py`

(1) The series for $\Sigma$ against numerical integration of (1.1): relative difference $3\cdot10^{-16}$. (2) The extremal curves (eight pairs $(\rho_0,x)$, $\lambda$ optimal), built from the arcs: half perimeter $\pi$ up to $2\cdot10^{-7}$, and $a(S)$ equals the bound up to $4\cdot10^{-7}$. So the bound cannot be improved without further information on $S$. (3) $30992$ pairs (point, support slope) of random symmetric polygons: (3.1) holds, with a reserve of at least $0.04$.

## 5. What is proved and what is not

Proved: Theorem U (Section 2), and Proposition T with interval arithmetic. Not treated here: the lower bound $L$, the inequalities (Q). A second reader should check Section 2 and the program.
