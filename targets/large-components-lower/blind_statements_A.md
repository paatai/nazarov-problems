Curated by Paata Ivanisvili

# Statements for a blind reconstruction: large nodal components of random spherical harmonics (problem N091)

Only definitions, hypotheses and conclusions. All constants called $C\ge1$ and $c>0$ are absolute unless a dependence is indicated; their values do not matter.

**Notation.** $f_n$ is the centred Gaussian function on $\mathbb S^2$ with covariance $P_n(\cos d(x,y))$, $n\ge1$, where $P_n$ is the Legendre polynomial and $d$ the geodesic distance. A *nodal component* is a connected component of $\{f_n=0\}$; diameters and lengths refer to $d$. $B(x,\rho)=\{d(x,\cdot)<\rho\}$, and $A(x;\rho,\rho')=\{\rho\le d(x,\cdot)\le\rho'\}$ for $0<\rho<\rho'<\pi$. An open set $U$ *crosses* $A=A(x;\rho,\rho')$ if a connected component of $U\cap A$ meets both boundary circles; a *circuit* of $U$ in $A$ is a simple closed curve in $U\cap A$ that separates $B(x,\rho)$ from $\mathbb S^2\setminus\bar B(x,\rho')$. Let

- $p_n(\rho,\rho')$ be the probability that $\{f_n>0\}$ has a circuit in $A(x;\rho,\rho')$;
- $a_n(\rho,\rho')$ be the probability that at least two components of $\{f_n>0\}\cap A(x;\rho,\rho')$ meet both boundary circles (for almost every such $f_n$ this means that at least four nodal arcs cross $A$);
- $N_n[\rho,\rho']$ be the number of nodal components with diameter in $[\rho,\rho']$, and $N_n[\rho,\infty)$ the number of those with diameter at least $\rho$;
- $\mathcal L_n(\rho)$ be the total length of the nodal components of diameter at least $\rho$.

By rotation invariance $p_n$ and $a_n$ do not depend on $x$. As $f_n\sim-f_n$, they do not change if $\{f_n>0\}$ is replaced by $\{f_n<0\}$. In the statements $C\ge1$ is an absolute constant, unless a dependence is indicated.

**Theorem 1 (circuits at one scale).** *Let $K\ge2$, $0<\eta\le1$, $0<r\le\frac1{CK}$ and $nr\ge C\frac K\eta\log\frac2\eta$. If $p_n(r,Kr)\ge\eta$, then*
$$\mathbb E\,N_n\Bigl[\frac{\eta r}{CK},2Kr\Bigr]\ge\frac\eta{2K^2}\,r^{-2}\qquad\text{and}\qquad\mathbb P\Bigl(N_n\Bigl[\frac{\eta r}{CK},2Kr\Bigr]\ge\frac\eta{2K^2}\,r^{-2}\Bigr)\ge1-\frac C\eta\bigl(Kr+e^{-nr/C}\bigr) .$$

**Theorem 2 (four arms at one scale).** *Let $K>3$, $m=\lceil2\pi(K+1)\rceil$ and $0<(2K+1)r<\frac\pi2$. Then for every $n\ge1$*
$$p_n\bigl(r,(2K+1)r\bigr)\ge\frac{1-m\,a_n\bigl(2r,(K-1)r\bigr)}{1+m} .$$
*Hence, if $a_n(2r,(K-1)r)\le\frac{1-\delta}m$ with $0<\delta\le1$, $r\le\frac1{CK}$ and $nr\ge C\frac{K^2}\delta\log\frac{2K}\delta$, then $\mathbb E\,N_n\bigl[\frac{\delta r}{CK^2},CKr\bigr]\ge\frac\delta{CK^3}\,r^{-2}$.*

**Theorem 3 (no hypothesis).** *Let $r\le\frac1C$ and $nr\ge C$.*

(a) *For every $y\in\mathbb S^2$ and $\lambda\ge1$ with $\lambda r\le\frac1C$: with probability at least $1-C(\frac1\lambda+e^{-nr/C})$ the disc $B(y,\lambda r)$ meets a nodal component of diameter at least $r$.*

(b) *$\mathbb P(N_n[r,\infty)=0)\le C(r+e^{-nr/C})$.*

(c) *$\mathcal L_n(r)\ge\frac1{Cr}$ with probability at least $1-C(r+e^{-nr/C})$, and $\mathbb E\mathcal L_n(r)\ge\frac1{Cr}$. In particular, for $0<\alpha<1$, the nodal components of diameter at least $n^{-\alpha}$ have total length at least $c\,n^\alpha$ with probability $1-O(n^{-\alpha})$.*

**Corollary 4.** *Let $0<\alpha<1$.*

(a) *Suppose that for every $\varepsilon>0$ and all $n\ge n_0(\varepsilon)$ we have $p_n(n^{-\alpha},n^{-\alpha+\varepsilon})\ge n^{-\varepsilon}$, or $a_n(2n^{-\alpha},(K-1)n^{-\alpha})\le(1-n^{-\varepsilon})\lceil2\pi(K+1)\rceil^{-1}$ for some $K\in(3,n^\varepsilon]$. Then for every $\delta>0$ and all large $n$*
$$\mathbb E\,N_n[n^{-\alpha-\delta},n^{-\alpha+\delta}]\ge n^{2\alpha-\delta} .$$
*If $p_n(n^{-\alpha},Kn^{-\alpha})\ge\eta$ for fixed $K$ and $\eta>0$ and all large $n$, then $\mathbb E\,N_n[c\,n^{-\alpha},2Kn^{-\alpha}]\ge c\,n^{2\alpha}$ with $c=c(K,\eta)>0$.*

(b) *Let $n\ge n_0(\alpha)$ and $B\ge1$. If $\mathbb E\,N_n[n^{-\alpha},\infty)\le B$, then for all $K\ge2$ and $0<r\le\frac1{CK}$*
$$p_n(r,Kr)\le CK\max\Bigl(BKr^2,\frac{n^{-\alpha}}r\Bigr) .$$
*So if $\mathbb E\,N_n[n^{-\alpha},\infty)$ does not tend to infinity, then along a sequence of degrees $n$ the probability of a circuit is polynomially small at all scales $r\in[n^{-\alpha+\varepsilon},n^{-\varepsilon}]$, for every fixed $K$ and $\varepsilon>0$; there both $\{f_n>0\}$ and $\{f_n<0\}$ cross $A(x;r,Kr)$ with probability $1-O(n^{-\varepsilon})$, and $a_n(2r,(K-1)r)\ge\lceil2\pi(K+1)\rceil^{-1}-O(n^{-\varepsilon})$ if $K>3$.*

**Proposition 5 (diameters up to $\log n/n$).** *There are absolute constants $C,c>0$ such that for $1\le R\le cn$*
$$\mathbb E\,N_n\Bigl[\frac Rn,\infty\Bigr)\ge c\,\Bigl(\frac nR\Bigr)^2e^{-CR} .$$
*So for every $\varepsilon>0$ there is $c_\varepsilon>0$ such that the mean number of nodal components of diameter at least $c_\varepsilon\frac{\log n}n$ is at least $n^{2-\varepsilon}$ for large $n$.*

