Curated by Paata Ivanisvili

# Blind reconstruction (level 1): Burkholder's functional along the heat flow

First version, 21 December 2026, 22:50 PT. Input: only `blind_statements_A.md`.

| Statement | Verdict |
|---|---|
| Claim (all $1<p<\infty$, $p\ne2$) | **VALID**, own complete proof; stronger: one explicit $f$, independent of $p$, with $I(0)=0$, $I(t)>0$ for **every** $t>0$, $I(t)\to0$. The black box is not used. |

Notation: $z=x+iy$, $v\cdot w=\operatorname{Re}(v\bar w)$, $|Df|=|\partial f|+|\bar\partial f|$ (operator norm), $D(a,\rho)$ = open disc, $D=D(0,1)$. $|B_p(A)|\le C_p|A|^p$.

## 1. The function
Let $k(s)=\min(4s,\frac1{16s})$ for $0<s\le\frac14$, so $k(\frac14)=\frac14$, and
$$f(z)=\begin{cases}1/\bar z,&|z|\ge1,\\ \pm\frac12+k(|\zeta|)\frac{\zeta}{|\zeta|},\ \ \zeta=z\mp\frac12,& z\in D_\pm:=D(\pm\frac12,\frac14),\\ z,&\text{elsewhere in }D.\end{cases}$$
The pieces agree on the circles $|z|=1$, $|\zeta|=\frac14$, so $f$ is Lipschitz and bounded. $f(-z)=-f(z)$. A.e.
$$\partial f=u:=\begin{cases}1&\text{in }D\setminus(D_+\cup D_-)\\4&|\zeta|<\frac18\\0&\frac18<|\zeta|<\frac14,\ \text{or }|z|>1\end{cases}\qquad \bar\partial f=\begin{cases}0&\text{where }u>0\\-\frac1{16}\bar\zeta^{-2}&\frac18<|\zeta|<\frac14\\-\bar z^{-2}&|z|>1.\end{cases}$$
So $|Df(z)|\le C(1+|z|)^{-2}$ and $Df\in L^q$ for all $1<q\le\infty$.

**$I(0)=0$.** Let $p>2$. On $\{u>0\}$, $B_p(Df)=-u^p$; elsewhere $B_p(Df)=(p-1)|\bar\partial f|^p$. Now $(p-1)\int_{|z|>1}|z|^{-2p}dA=\pi$. In each of $D_\pm$: $-4^p\frac{\pi}{64}+(p-1)16^{-p}\int_{1/8}^{1/4}s^{-2p}2\pi s\,ds=-\frac{4^p\pi}{64}+\pi(\frac{4^p}{64}-\frac1{16})=-\frac\pi{16}=-|D_\pm|$. So $I(0)=-|D|+\pi=0$. For $1<p<2$, $B_p(Df)=\frac{u^p}{p-1}$ on $\{u>0\}$ and $-|\bar\partial f|^p$ elsewhere, which is $-\frac1{p-1}$ times the previous integrand: again $I(0)=0$.

## 2.–5. (to be completed): gradient structure, layer-cake formula, degree formula, strict positivity for every $t>0$, decay.
