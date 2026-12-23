Curated by Paata Ivanisvili

# N029, question (b), the endpoint $p=\frac n{n-2}$ for balls in every dimension $n\ge3$: the gain of $M_\lambda$ is of the exact order $\lambda$

Problem: N029 (Ivanisvili--Jaye--Nazarov 2017, §1.1). Role: constructor A, eighteenth pass, 22 December 2026. Seventh file of this target. It uses Theorem 1 of `constructor_A5.md` (cited as [A5], audited) and nothing else from the earlier files. For $n=3$ it gives a second proof of the theorem of `constructor_A6.md` (audited); the two proofs share the random walk of Lemma 3.

**Status: PROVED (constructor's claim; not yet audited).** For $n\ge3$, $p=\frac n{n-2}$ and all $0\le f\in L^p(\mathbb R^n)$: $\ \|M_\lambda f\|_p^p\ge(1+c_n\lambda)\|f\|_p^p$, $0\le\lambda\le1$. The upper bound $(1+\lambda)^n-1$ of the first file (§6) shows that the order $\lambda$ is exact.

## 1. Statement, reductions, the function $S_r$

$n\ge3$, $p=\frac n{n-2}$, $q=p-1=\frac2{n-2}$; so $(n-2)q=2$. $A_rf(x)$ is the mean of $f$ over $B(x,r)$, $F=M_\lambda f$, $g=F-f$. $C,c>0$ depend only on $n$.

> **Theorem.** $\|M_\lambda f\|_p^p\ge(1+c_n\lambda)\|f\|_p^p$ for all $0\le f\in L^p(\mathbb R^n)$, $0\le\lambda\le1$.

*Reductions.* $M_\lambda$ is bounded and sublinear on $L^p$, hence continuous; so let $0\le f\in C_c(\mathbb R^n)$, $f\not\equiv0$. Then $F$ and $g$ are continuous (a supremum of equicontinuous functions) and $0\le g\le F\le\|f\|_\infty$. As $M_\lambda f$ increases with $\lambda$, we may assume $0<\lambda\le\lambda_0$, where $\lambda_0$ and $\beta$, $c\lambda\le\beta\le C\lambda$, are from [A5], Theorem 1, and $\lambda_0$ is so small that $\beta\le1$. As $F^p-f^p-gF^q=f(F^q-f^q)\ge0$, it is enough to prove
$$\int f^pdx\le\frac C\beta\,G,\qquad G=\int gF^qdx .\tag{1.1}$$
We use that $A_rf\le f+g$ everywhere, for every $r>0$.

*Plan.* §2: two inequalities for functions with $A_rf\le f+g$. §3: to a pair $(x,R)$ we attach a height $h$ and a cost $\int gh^q$; such a *chain* satisfies $\int h^p\le\frac C\beta\varphi^p$, where $\varphi$ is its flux. §4: we select finitely many chains such that every point which is not paid directly by $G$ has $f\le C_1h_k$ for one of them. §5: $\sum\varphi_k^p\le CG$, because a chain either pays for itself, or it is one of the small lumps above an earlier chain, and all these lumps together have at most $\frac14$ of the $\varphi^p$ of that chain.

*Notation.* For $r>0$ let $S_r(x)=\sup_{r'\ge r}A_{r'}f(x)$ and $\varphi(x,r)=r^{n-2}S_r(x)$ (the "flux" at the scale $r$). $S_r(x)$ is continuous, non-increasing in $r$, $S_r(x)\le F(x)$, and $S_r(x)\le Cr^{-n}\|f\|_1$. If $|x-x'|\le Lr$ and $r'\ge r$, then $B(x,r')\subset B(x',r'+Lr)$, so
$$S_r(x)\le(1+L)^nS_{(1+L)r}(x')\le(1+L)^nS_r(x')\qquad(|x-x'|\le Lr).\tag{1.2}$$
With $x=x'$: $L^{-2}\varphi(x,r)\le\varphi(x,Lr)\le L^{n-2}\varphi(x,r)$ for $L\ge1$. Also $\varphi(x,r)\to0$ for $r\to0$ and for $r\to\infty$.

> **Lemma 1 (growth of the flux).** There is $C_G\ge1$, depending only on $n$, such that for all $y$ and $0<r<R$
> $$\varphi(y,r)\le C_G\Bigl[\Bigl(\frac rR\Bigr)^\beta\varphi(y,R)+\int_{|w-y|<R}\frac{g(w)\,dw}{\max(|w-y|,r)^2}\Bigr].$$

*Proof.* Let $S_r(y)=A_{r'}f(y)$, $r'\ge r$. If $r'\ge\frac R8$, then $S_r(y)\le S_{R/8}(y)\le8^nS_R(y)$, so $\varphi(y,r)\le8^n(\frac rR)^{n-2}\varphi(y,R)$. Let $r'<\frac R8$. [A5], Theorem 1, with the centre $v\in B(y,r')$, the inner radius $\frac{r'}2$ and the outer radius $\frac R2\ge e^2\frac{r'}2$, says $b(v,\frac{er'}2)\le C(\frac{r'}R)^\beta b(v,\frac R2)+C\int_{r'/2<|w-v|<R/2}g(w)|w-v|^{-2}dw$, where $b(v,\varrho)=|\mathbb S^{n-1}|^{-1}\int_{\varrho/e<|w-v|<\varrho}f(w)|w-v|^{-2}dw$. Take the mean over $v\in B(y,r')$. For every $w\in B(y,r')$ the set of $v\in B(y,r')$ with $\frac{r'}2<|w-v|<\frac{er'}2$ has measure $\ge cr'^n$; so the left side becomes $\ge cr'^{-2}\int_{B(y,r')}f=c\,r'^{n-2}A_{r'}f(y)$. Next, $b(v,\frac R2)\le CR^{-2}\int_{B(y,R)}f\le C\varphi(y,R)$. The mean over $v$ of $\mathbf 1\{|w-v|>\frac{r'}2\}|w-v|^{-2}$ is at most $C\max(|w-y|,r')^{-2}$. So $r'^{n-2}A_{r'}f(y)\le C(\frac{r'}R)^\beta\varphi(y,R)+C\int_{|w-y|<R}g\max(|w-y|,r')^{-2}dw$. Multiply by $(\frac r{r'})^{n-2}\le(\frac r{r'})^\beta$ and use $r'\ge r$. ∎

## 2. Two inequalities from stopped random walks

Let $\Gamma(v)=\gamma_n|v|^{2-n}$ be the fundamental solution of $-\Delta$, $u_{y,r}$ the uniform probability measure on $B(y,r)$, $\Gamma_r=\Gamma-\Gamma*u_{0,r}$. So $0\le\Gamma_r\le\Gamma$, $\Gamma_r=0$ outside $B(0,r)$, $\Gamma_r(v)\ge cr^{2-n}$ for $|v|\le\frac r2$.

**The walk.** Let $\varrho:\mathbb R^n\to(0,\infty)$ be $\frac12$-Lipschitz and $\mathcal G$ an open ball. From $x\in\mathcal G$ the walk jumps to a uniformly distributed point of $B(x,\varrho(x))$; it stops when it leaves $\mathcal G$. Let $P$ be the transition kernel. For a signed measure $m$ on $\mathcal G$ with bounded density let $W=\sum_{k\ge0}m(P\mathbf 1_{\mathcal G})^k$ be the density of the visits in $\mathcal G$ (positions before the exit) and $\pi=(WP)\mathbf 1_{\mathcal G^c}$ the exit measure. The series converges in $L^1$, because $\varrho$ is bounded below on $\mathcal G$, and $W$ is bounded. Then $W=m+(WP)\mathbf 1_{\mathcal G}$, $\pi(\mathbb R^n)=m(\mathbb R^n)$, and summation of $\Gamma*\delta_x-\Gamma*u_{x,\varrho(x)}=\Gamma_{\varrho(x)}(\cdot-x)$ gives
$$\Gamma*m-\Gamma*\pi=O_W,\qquad O_W(z)=\int_{\mathcal G}W(x)\Gamma_{\varrho(x)}(z-x)dx .\tag{2.1}$$

If $|x-z|<\varrho(x)$ ("$z$ can be reached from $x$"), then $\frac23\varrho(z)\le\varrho(x)\le2\varrho(z)$; let $\mathcal A_z=\{x\in\mathcal G:|x-z|<\varrho(x)\}$. So $(WP)(z)=\int_{\mathcal A_z}W(x)|B(0,\varrho(x))|^{-1}dx$, and only $x\in\mathcal A_z$ contribute to $O_W(z)$.

**(2.2)** *Let $W\ge0$ and $O_W\le K$ in $\mathcal G$. Then $(WP)(z)\le CK\varrho(z)^{-2}$ for all $z\in\mathbb R^n$.* Indeed, for $z'\in\mathcal G$ and $|x-z'|\le\frac14\varrho(z')$ we have $\frac78\varrho(z')\le\varrho(x)\le\frac98\varrho(z')$, so $|x-z'|\le\frac12\varrho(x)$ and $K\ge O_W(z')\ge c\varrho(z')^{2-n}\int_{\mathcal G\cap B(z',\varrho(z')/4)}W$. The set $\mathcal A_z$ is contained in $B(z,2\varrho(z))$, and $\varrho\ge\frac23\varrho(z)$ on it; so it is covered by a bounded number of balls $B(z',\frac14\varrho(z'))$ with $z'\in\mathcal A_z$. Hence $(WP)(z)\le C\varrho(z)^{-n}\int_{\mathcal A_z}W\le CK\varrho(z)^{-2}$.

**(2.3)** *Let $W\ge0$, $W\le K'\varrho^{-2}$ on $\mathcal G$, $z\in\mathcal G$ and $O_W(z)\ge k>0$. Then $(WP)(z)\ge c'k\,\varrho(z)^{-2}$, where $c'>0$ depends only on $n$ and $K'/k$.* Indeed, for $\varsigma\le\frac14$ the part of $O_W(z)$ with $|x-z|<\varsigma\varrho(z)$ is at most $CK'\varrho(z)^{-2}\int_{|v|<\varsigma\varrho(z)}\Gamma(v)dv\le CK'\varsigma^2\le\frac k2$, if $\varsigma=\varsigma(n,\frac{K'}k)$ is small. In the rest $\Gamma\le C(\varsigma\varrho(z))^{2-n}$, so $\int_{\mathcal A_z}W\ge ck\,(\varsigma\varrho(z))^{n-2}$, and $(WP)(z)\ge c\varrho(z)^{-n}\int_{\mathcal A_z}W\ge ck\,\varsigma^{n-2}\varrho(z)^{-2}$.

**(2.4)** *Let $W\ge0$. Then $\int f\,dm\ge\int f\,d\pi-\int_{\mathcal G}Wg$ and $\int_{\mathcal G}W(x)\bigl(f(x)-A_{\varrho(x)}f(x)\bigr)dx=\int f\,dm-\int f\,d\pi$.* The second formula is $\int f\,d(WP)=\int_{\mathcal G}f(W-m)+\int f\,d\pi$, and the first follows from it and $A_{\varrho}f\le f+g$.

> **Lemma 2 (peaks).** Let $\delta:\mathbb R^n\to(0,\infty)$ be 1-Lipschitz, $0<\epsilon\le\frac12$, $x\in\mathbb R^n$, $D>0$, and $\delta\le12D$ on $B(x,11D)$. Let $Tf(z)=A_{\epsilon\delta(z)}f(z)$. Then
> $$\int_{B(x,3D)}\frac{(f-Tf)_+}{\delta^2}dz\le C\epsilon^2D^{n-2}A_Df(x)+C\int_{B(x,11D)}\frac g{\delta^2}dz .$$

*Proof.* Take $\varrho=\epsilon\delta$, $\mathcal G=B(x,11D)$, $m=u_{x,D}$. Then $W\ge0$. By (2.1) $O_W\le\Gamma*m\le CD^{2-n}$. So by (2.2) and $W=m+(WP)\mathbf 1_{\mathcal G}$, $W\le CD^{2-n}(\epsilon\delta)^{-2}$ on $\mathcal G$ (note that $\epsilon\delta\le6D$). For $z\in B(x,3D)$: $\Gamma*m(z)\ge \gamma_n(4D)^{2-n}$ and $\Gamma*\pi(z)\le \gamma_n(8D)^{2-n}$, so $O_W(z)\ge\frac{\gamma_n}2(4D)^{2-n}$. By (2.3) $W(z)\ge(WP)(z)\ge cD^{2-n}(\epsilon\delta(z))^{-2}$. As $Tf-f\le g$, $(f-Tf)_+\le(f-Tf)+g$, and (2.4) gives $\int_{\mathcal G}W(f-Tf)_+\le\int f\,dm+\int_{\mathcal G}Wg=A_Df(x)+\int_{\mathcal G}Wg$. Insert the bounds for $W$. ∎

> **Lemma 3 (exchange).** Let $\Lambda\ge1$, $L=2\Lambda+1$. There are $c_*,C_*>0$, depending only on $n,\Lambda$, such that the following is true. Let $x\in\mathbb R^n$, $d>0$, $0<t\le\frac d{4L}$, and let $Y\subset\overline B(x,d)$ be finite with $|y-y'|\ge2Lt$ for $y\ne y'$. Then
> $$A_{2d}f(x)\ \ge\ c_*\Bigl(\frac td\Bigr)^{n-2}\sum_{y\in Y}\bigl(A_tf(y)-A_tA_{\Lambda t}A_{\Lambda t}f(y)\bigr)-C_*d^{2-n}\int_{B(x,20d)}\frac{g(w)\,dw}{\max(\operatorname{dist}(w,Y),t)^2} .$$

*Proof.* If $Y=\emptyset$ there is nothing to prove. Let $\varrho(z)=\frac1{10}\max(\operatorname{dist}(z,Y),t)$, $\mathcal G=B(x,20d)$, $m_0=u_{x,2d}$, $\omega_y=u_{y,t}*u_{0,\Lambda t}*u_{0,\Lambda t}$ (supported in $B(y,Lt)$), and for $0\le\sigma\le1$
$$m_\sigma=m_0+\sigma c_*\Bigl(\frac td\Bigr)^{n-2}\sum_{y\in Y}(\omega_y-u_{y,t}),$$
with visit densities $W_\sigma$, exit measures $\pi_\sigma$ and $O_\sigma=O_{W_\sigma}$. Let $c_*\le1$. The balls $B(y,Lt)$ are disjoint and contained in $B(x,\frac54d)$. The function $\phi_y=\Gamma*(u_{y,t}-\omega_y)$ satisfies $0\le\phi_y\le Ct^{2-n}\mathbf 1_{B(y,Lt)}$, because $\Gamma$ is superharmonic and $\omega_y$, $u_{y,t}$ are radial about $y$. By (2.1)
$$O_\sigma=\Gamma*m_0-\Gamma*\pi_\sigma-\sigma c_*\Bigl(\frac td\Bigr)^{n-2}\sum_y\phi_y,\qquad0\le\Bigl(\frac td\Bigr)^{n-2}\sum_y\phi_y\le Cd^{2-n}.\tag{2.5}$$
Let $\mathcal K=\bigcup_yB(y,t)$; there $\varrho=\frac t{10}$. *Suppose that $W_\sigma\ge0$.* Then $\pi_\sigma\ge0$ has mass $m_\sigma(\mathbb R^n)=1$, $O_\sigma\le\Gamma*m_0\le Cd^{2-n}$, and by (2.2) $W_\sigma P\le Cd^{2-n}\varrho^{-2}$. As $m_0\le Cd^{-n}$, $\varrho\le3d$ on $\mathcal G$ and $(\frac td)^{n-2}\omega_y\le C_\Lambda d^{2-n}\varrho^{-2}$, we get
$$W_\sigma\le C_\Lambda d^{2-n}\varrho^{-2}\quad\text{on }\mathcal G.\tag{2.6}$$
For $z\in B(x,\frac54d)$: $\Gamma*m_0(z)\ge \gamma_n(\frac{13}4d)^{2-n}$, $\Gamma*\pi_\sigma(z)\le \gamma_n(\frac{75}4d)^{2-n}$. So if $c_*$ is small, $O_\sigma(z)\ge cd^{2-n}$, and (2.3), (2.6) give $(W_\sigma P)(z)\ge c_\Lambda d^{2-n}t^{-2}$ for $z\in\mathcal K$, where $c_\Lambda>0$ does not depend on $c_*$. Fix $c_*$ so small that also $c_*(\frac td)^{n-2}|B(0,t)|^{-1}\le\frac12c_\Lambda d^{2-n}t^{-2}$.

*$W_1\ge0$.* $W_\sigma$ is affine in $\sigma$, $W_{\sigma'}=W_\sigma+(\sigma'-\sigma)E$ with a bounded $E\in L^1$. The set of $\sigma\in[0,1]$ with $W_\sigma\ge0$ is a closed interval that contains $0$. Let $\sigma$ be its right end and suppose $\sigma<1$; let $\sigma'>\sigma$ be close to $\sigma$. On $\mathcal K$: $W_{\sigma'}\ge-\frac12c_\Lambda d^{2-n}t^{-2}+W_\sigma P-(\sigma'-\sigma)\sup|EP|\ge0$. On $\mathcal G\setminus\mathcal K$ we have $m_{\sigma'}\ge0$, so $W_{\sigma'}\ge W_{\sigma'}P$, and the negative part $N$ of $W_{\sigma'}$ satisfies $N\le(NP)\mathbf 1_{\mathcal G}$. Iteration gives $N\le N(P\mathbf 1_{\mathcal G})^k\to0$ in $L^1$. So $W_{\sigma'}\ge0$, a contradiction. Hence $W_1\ge0$, and (2.4) with $m=m_1$ is the assertion, by (2.6) and $\int f\,d\pi_1\ge0$. ∎

## 3. Chains

**Constants.** They are chosen in the order $C_0,C_9,c_9,C_{13},C_6,\mathbf A$ (depending only on $n$), $\theta$, $\epsilon$, $(\Lambda,N_\theta,K_\theta,\tau_1,\tau)$ (depending on $\theta$), $\kappa$, $\kappa_2$. We take $C_0=12$, $C_9=61C_0$, $c_9=\frac1{4C_9}$, and $C_{13}=C_G\bigl((1+3C_0)^n+1\bigr)$. $C_\theta$ and $C_{\theta,\epsilon}$ denote constants that depend on $n$ and the indicated parameters. The conditions are:
$$C_6\theta^q\le\tfrac18,\qquad\epsilon\le c_9,\qquad C_1''\,\theta\ge\mathbf A,\qquad\kappa\le\kappa(\theta,\epsilon),\qquad\kappa_2\le\tfrac18\kappa\tau^2,\tag{3.1}$$
where $C_1'=2^{n-1}C_G\epsilon^{2-n}$, $C_1''=2^{n+2}C_1'$, $C_1=2C_1''$; $\mathbf A$ is a large number that depends only on $n$ (it is specified by the finitely many places where it is used), and $C_6\ge1$, which depends only on $n$, appears in (5.4). The third condition holds if $\epsilon$ is small, depending on $\theta$. We also take $\kappa_2\le c$ with a small $c$ depending only on $n$, for (4.2). $\kappa$ is so small that $9\epsilon^{-2}\kappa\theta^{-q}\le\frac\theta{2C_G}$ and $C_6\epsilon^{-2}\kappa\le\frac18$.

A pair $(x,r)$ is *quiet* if
$$\int_{B(x,C_9r)}g\ \le\ \kappa_2\,r^nS_r(x)=\kappa_2r^2\varphi(x,r).\tag{3.2}$$

**The structure.** Let $(x,R)$ be quiet, $\varphi=\varphi(x,R)>0$, $\ell=\theta\varphi$, $Z=B(x,C_9R)$. For $0<r\le R$ let
$$\widehat E_r=\{y\in\overline B(x,3C_0R):\varphi(y,r')\ge\ell\ \text{ for all }r'\in[r,R]\} .$$
$\widehat E_r$ increases with $r$, $x\in\widehat E_R$, and $\widehat E_r=\emptyset$ for small $r$. So these are the places where the flux is at least $\ell$ at all scales between $r$ and $R$.

> **Lemma 4 (number of places).** There are $N_\theta,K_\theta$, depending only on $n$ and $\theta$, such that every set $Y\subset\widehat E_r$, $r\le R$, with mutual distances $\ge K_\theta r$ and with $\int_Zg(w)\max(\operatorname{dist}(w,Y),r)^{-2}dw\le\varphi$ has at most $N_\theta$ elements.

*Proof.* Let $y\in Y$, $r_1\in[r,R]$. By Lemma 1 and (1.2) $\varphi(y,r_1)\le C_G\bigl[(1+3C_0)^n\varphi+\varphi\bigr]=C_{13}\varphi$, because $\max(|w-y|,r_1)\ge\max(\operatorname{dist}(w,Y),r)$. So $S_{r_1}(y)\le C_{13}\varphi r_1^{2-n}$, while $S_r(y)\ge\theta\varphi r^{2-n}$. Hence there is $\Lambda=\Lambda_\theta\ge1$ with $S_{\Lambda r}(y)\le\eta_0S_r(y)$, $\eta_0=2^{-n-1}3^{-n}$, if $\Lambda r\le R$. Let $L=2\Lambda+1$, $K_\theta=4L\Lambda$. If $r>\frac R{8L\Lambda}$, the points of $Y$ have mutual distances $\ge\frac R2$, and $\#Y\le C$. Let $r\le\frac R{8L\Lambda}$. For $y\in Y$ there is $r_y\in[r,\Lambda r)$ with $A_{r_y}f(y)=S_r(y)$. For at least $\#Y/(2+\log_2\Lambda)$ points $y$ (call their set $Y'$) $r_y\in[\frac t2,t)$ with the same $t=2^ar\le2\Lambda r$. For $y\in Y'$: $A_tf(y)\ge2^{-n}S_r(y)$, and $A_tA_{\Lambda t}A_{\Lambda t}f(y)\le3^nA_{Lt}f(y)\le3^nS_{\Lambda r}(y)\le\frac12A_tf(y)$. Apply Lemma 3 to $Y'$ with $d=3C_0R$: $Lt\le2L\Lambda r\le\frac d4$, the distances are $\ge K_\theta r\ge2Lt$, and $B(x,20d)\subset Z$. As $A_{2d}f(x)\le S_R(x)=\varphi R^{2-n}$ and $(\frac td)^{n-2}A_tf(y)\ge c(\frac td)^{n-2}\theta\varphi r^{2-n}\ge c\theta\varphi d^{2-n}$,
$$\varphi R^{2-n}\ge c_*c\,\theta\varphi\,d^{2-n}\,\#Y'-C_*d^{2-n}\varphi .$$
This bounds $\#Y'$ and $\#Y$. ∎

**The window.** Let $\tau_1=\frac{C_0}{3N_\theta+2}$, $\tau=\frac{\tau_1}{2K_\theta}$. By (3.2) and $\kappa_2\le\tau^2$, $\int_Zg\,(\tau R)^{-2}\le\varphi$. So a maximal subset of $\widehat E_{\tau R}\cap\overline B(x,2C_0R)$ with distances $\ge K_\theta\tau R$ has at most $N_\theta$ points, and $\widehat E_{\tau R}\cap\overline B(x,2C_0R)$ is covered by $N_\theta$ balls of radius $K_\theta\tau R=\frac12\tau_1R$. Each of them meets at most three of the $\ge3N_\theta+1$ disjoint annuli $\{(C_0+i\tau_1)R<|z-x|\le(C_0+(i+1)\tau_1)R\}$ in $\overline B(x,2C_0R)$. So there is $b\in[C_0,2C_0]$ with
$$\widehat E_{\tau R}\cap\{z:bR<|z-x|\le(b+\tau_1)R\}=\emptyset.\tag{3.3}$$
Let $E_r=\widehat E_r$ for $\tau R\le r\le R$, $E_r=\widehat E_r\cap\overline B(x,bR)$ for $r<\tau R$ (again increasing in $r$), and
$$\delta_0(z)=\inf\{\max(r,|z-y|):0<r\le R,\ y\in E_r\},\qquad\delta(z)=\max(\delta_0(z),sR),\qquad h(z)=\ell\,\delta(z)^{2-n},\qquad\mathrm{Reg}=\overline B\bigl(x,(b+\tfrac12\tau_1)R\bigr).$$
$\delta_0$ and $\delta$ are positive and 1-Lipschitz, and $\delta_0(z)\le\max(R,|z-x|)$. The *floor* $s\in[0,1]$ is the smallest number with
$$\mathrm{cost}:=\int_Zg\,h^qdz=\ell^q\int_Z\frac g{\delta^2}dz\ \le\ \kappa\varphi^p .\tag{3.4}$$
It exists, because the cost is continuous and non-increasing in $s$, and for $s=1$ it is at most $\ell^qR^{-2}\kappa_2R^2\varphi\le\kappa\varphi^p$. *If $s>0$, then $\mathrm{cost}=\kappa\varphi^p$.* We call $\mathcal C=(x,R)$ with these data a **chain**. By (3.4)
$$\int_Zg\,\delta^{-2}\le\kappa\theta^{-q}\varphi.\tag{3.5}$$

> **Lemma 5.** Let $\mathcal C$ be a chain.
> (a) $h\le CF$ on $Z$.
> (b) If $z\in\overline B(x,3C_0R)$ and $\frac\epsilon2\delta(z)\le r\le r'\le R$, then $\varphi(z,r)\le C_G[\varphi(z,r')+\frac{\theta}{2C_G}\varphi]$. In particular $\varphi(z,r)\le C_{13}\varphi$; and if $\varphi(z,r)\ge2C_G\ell$, then $z\in\widehat E_r$.
> (c) If $z\in\mathrm{Reg}$ and $\delta(z)>sR$, then $S_{\epsilon\delta(z)/2}(z)<C_1'h(z)$.
> (d) If $y\in E_r$ and $r\ge sR$, then $\delta(w)\le\max(r,|w-y|)$ for all $w$.

*Proof.* (d) is clear. (a) Let $\delta=\delta(z)$. As $\delta\ge\delta_0(z)$, there are $r\le R$ and $y\in E_r$ with $\max(r,|z-y|)\le2\delta$. If $2\delta\le R$, then $\varphi(y,2\delta)\ge\ell$, so $S_{2\delta}(y)\ge\ell(2\delta)^{2-n}$, and by (1.2) $F(z)\ge2^{-n}S_{2\delta}(y)\ge ch(z)$. If $2\delta>R$, use $S_R(y)\ge\ell R^{2-n}$, $|z-y|\le2\delta\le2C_9R$ and (1.2) in the same way. (b) By Lemma 1 we have to estimate $\int_{|w-z|<r'}g(w)\max(|w-z|,r)^{-2}dw$. Here $\delta(w)\le\delta(z)+|w-z|\le\frac3\epsilon\max(|w-z|,r)$, and $B(z,r')\subset Z$; so by (3.5) the integral is at most $9\epsilon^{-2}\kappa\theta^{-q}\varphi\le\frac\theta{2C_G}\varphi$. For $r'=R$, $\varphi(z,R)\le(1+3C_0)^n\varphi$ by (1.2). If $\varphi(z,r)\ge2C_G\ell$, then $\varphi(z,r')\ge2\ell-\frac{\theta}{2C_G}\varphi\ge\ell$ for all $r'\in[r,R]$. (c) Let $r=\frac\epsilon2\delta(z)$; $r\le R$, since $\delta(z)\le3C_0R$ and $\epsilon\le c_9$. Suppose $\varphi(z,r)\ge2C_G\ell$. By (b) $z\in\widehat E_r$. If $r\ge\tau R$, then $z\in E_r$. If $r<\tau R$, then $z\in\widehat E_{\tau R}$, so $|z-x|\le bR$ by (3.3), and again $z\in E_r$. So $\delta_0(z)\le r<\delta(z)$, and $\delta(z)=sR$, a contradiction. Hence $S_r(z)<2C_G\ell r^{2-n}=2C_G(\frac2\epsilon)^{n-2}h(z)=C_1'h(z)$. ∎

> **Lemma 6.** For a chain, $\int_{\mathrm{Reg}}h^pdz\le\frac{C_\theta}\beta\varphi^p$.

*Proof.* On $\mathrm{Reg}$ $\delta\le3C_0R$. For $a\ge0$ let $r_a=2^{-a}3C_0R$, $D_a=\{z\in\mathrm{Reg}:\frac12r_a<\delta(z)\le r_a\}$, $r=\min(2r_a,R)$. If $D_a\ne\emptyset$, then $r\ge sR$. For $z\in D_a$ there is $y\in E_r$ with $|z-y|\le2r_a$, because $\delta_0(z)\le\delta(z)$. Let $Y$ be a maximal subset of $E_r$ with distances $\ge K_\theta r$. By Lemma 5(d) and (3.5), Lemma 4 applies: $\#Y\le N_\theta$. So $|D_a|\le C_\theta r_a^n$, and $\int_{D_a}h^p\le\ell^p(\frac{r_a}2)^{-n}|D_a|\le C_\theta\varphi^p$. It remains to count the $a$ with $D_a\neq\emptyset$. If $2r_a<R$ and $y\in E_{2r_a}$, then Lemma 1 for $2r_a<R$, (1.2), Lemma 5(d) and (3.5) give $\theta\varphi\le\varphi(y,2r_a)\le C_G\bigl[(\frac{2r_a}R)^\beta(1+3C_0)^n\varphi+\kappa\theta^{-q}\varphi\bigr]$. The last term is at most $\frac\theta2\varphi$. So $(\frac{2r_a}R)^\beta\ge c\theta$ and $a\le\frac{C_\theta}\beta$. ∎

## 4. Selection of the chains

**Points that are paid at their own height.** For $f(x)>0$ let $\rho_0(x)=\sup\{r:S_r(x)\ge\frac12f(x)\}$; it is positive and finite. Let $\mathcal X$ be the set of the $x$ with $f(x)>0$ such that $(x,r)$ is not quiet for some $r\le\rho_0(x)$. *Then*
$$\int_{\mathcal X}f^pdx\le\frac C{\kappa_2}\,G.\tag{4.1}$$
*Proof.* Let $h$ be dyadic and $x\in\mathcal X$, $h\le f(x)<2h$. There is $r=r(x)$ with $S_r(x)\ge\frac h2$ and $\int_{B(x,C_9r)}g>\kappa_2r^nS_r(x)$. These $r$ are bounded. By Vitali's lemma the set of these $x$ is covered by balls $B(x_i,5C_9r_i)$ with disjoint $B_i=B(x_i,C_9r_i)$. Its measure is at most $C\sum_ir_i^n\le\frac C{\kappa_2h}\sum_i\int_{B_i}g$. By (1.2) $F\ge ch$ on $B_i$. Multiply by $(2h)^p$ and sum over $h$: $\int_{\mathcal X}f^p\le\frac C{\kappa_2}\int g\sum_hh^q\mathbf 1\{F\ge ch\}\le\frac C{\kappa_2}G$. ∎

Fix $\eta>0$ and let $\mathcal S=\{x\notin\mathcal X:f(x)\ge\eta\}$, a bounded set. For $x\in\mathcal S$ all pairs $(x,r)$, $r\le\rho_0(x)$, are quiet. With $r\to0$ this gives $g(x)\le C\kappa_2F(x)\le\frac12F(x)$, so $F(x)\le2f(x)$ and
$$\tfrac12f(x)\le S_r(x)\le2f(x)\qquad(x\in\mathcal S,\ r\le\rho_0(x)).\tag{4.2}$$
As $f$ is uniformly continuous, $\rho_0\ge r_*>0$ on $\mathcal S$ with some $r_*=r_*(f,\eta)$. Let $c_8=\frac1{8C_G}$. For $x\in\mathcal S$ we define
- $\mathbf b(x)=\sup\{r_1:(x,r)\text{ is quiet for all }r<r_1\}\in[\rho_0(x),\infty]$. If it is finite, then $(x,\mathbf b(x))$ is quiet, with equality in (3.2).
- $\mathbf d(x)$, the smallest $r$ with $\varphi(x,r)\le c_8\max_{r'\le r}\varphi(x,r')$. It exists since $\varphi(x,r)\to0$ for $r\to\infty$; there is equality for $r=\mathbf d(x)$. By (4.2) $\varphi(x,r)\ge\frac14\varphi(x,r')$ for $r'\le r\le\rho_0(x)$, so $\mathbf d(x)\ge\rho_0(x)$. As $\varphi(x,r_*)\ge\frac12r_*^{n-2}\eta$ and $\varphi(x,r)\le Cr^{-2}\|f\|_1$, $\mathbf d$ is bounded on $\mathcal S$.

**The algorithm.** Suppose that the chains $\mathcal C_1,\dots,\mathcal C_{k-1}$ are chosen, $\mathcal C_m=(x_m,R_m)$ with the data $\varphi_m,\ell_m,Z_m,b_m,s_m,\delta_m,h_m,\mathrm{Reg}_m$ of §3. Let
$$H_k(x)=\max\{h_m(x):m<k,\ x\in\mathrm{Reg}_m\}\quad(\max\emptyset=0),\qquad\mathcal U_k=\{x\in\mathcal S:\ f(x)>C_1H_k(x)\} .$$
If $\mathcal U_k=\emptyset$, stop. For $x\in\mathcal U_k$ let $\mathbf a_k(x)=\sup\{r:S_r(x)\ge C_1''H_k(x)\}$ (this is $\infty$ if $H_k(x)=0$) and
$$R_k(x)=\min(\mathbf a_k(x),\mathbf b(x),\mathbf d(x)) .$$
Since $S_{\rho_0(x)}(x)=\frac12f(x)>\frac12C_1H_k(x)=C_1''H_k(x)$, we have $\mathbf a_k(x)\ge\rho_0(x)$; so $r_*\le\rho_0(x)\le R_k(x)\le\mathbf d(x)$. Choose $x_k\in\mathcal U_k$ with $R_k(x_k)\ge\frac12\sup_{\mathcal U_k}R_k(\cdot)$ and put $R_k=R_k(x_k)$. The pair $(x_k,R_k)$ is quiet, because $R_k\le\mathbf b(x_k)$, and $\varphi_k=\varphi(x_k,R_k)>0$. So it is a chain. Let $e_k=S_{R_k}(x_k)$; so $\varphi_k=e_kR_k^{n-2}$ and $\varphi_k^p=e_k^pR_k^n$.

**Properties.** Let $k<k'$.
- **(P1)** $R_{k'}\le2R_k$. *Proof.* $H_k$ increases with $k$, so $R_k(x)$ and $\mathcal U_k$ decrease.
- **(P2)** If $x_{k'}\in\mathrm{Reg}_k$, then $S_{R_{k'}}(x_{k'})\ge C_1''h_k(x_{k'})$ and $R_{k'}<c_9\delta_k(x_{k'})$. *Proof.* The first claim holds since $R_{k'}\le\mathbf a_{k'}(x_{k'})$ and $H_{k'}(x_{k'})\ge h_k(x_{k'})$. Suppose $R_{k'}\ge r:=c_9\delta_k(x_{k'})$. Then $S_r(x_{k'})\ge C_1''h_k(x_{k'})$, i.e. $\varphi(x_{k'},r)\ge C_1''c_9^{n-2}\theta\varphi_k$. As $\frac\epsilon2\delta_k(x_{k'})\le r\le3C_0c_9R_k\le R_k$, Lemma 5(b) gives $\varphi(x_{k'},r)\le C_{13}\varphi_k$. This contradicts $C_1''\theta\ge\mathbf A$.
- **(P3)** If $x_{k'}\in\mathrm{Reg}_k$ and $|w-x_{k'}|\le C_9R_{k'}$, then $h_k(w)\le\frac14h_{k'}(w)$. *Proof.* By (P2) $|w-x_{k'}|\le C_9c_9\delta_k(x_{k'})\le\frac12\delta_k(x_{k'})$, so $h_k(w)\le2^{n-2}h_k(x_{k'})\le\frac{2^{n-2}}{C_1''}e_{k'}$. On the other hand $\delta_{k'}(w)\le C_9R_{k'}$, so $h_{k'}(w)\ge\theta\varphi_{k'}(C_9R_{k'})^{2-n}=\theta C_9^{2-n}e_{k'}$. Use $C_1''\theta\ge\mathbf A$.
- **(P4)** If $x_{k'}\in\mathrm{Reg}_k$, then $e_{k'}\ge4e_k$. *Proof.* $e_{k'}\ge C_1''h_k(x_{k'})\ge C_1''\theta\varphi_k(3C_0R_k)^{2-n}=C_1''\theta(3C_0)^{2-n}e_k$.
- **(P5)** If $x_{k'}\notin\mathrm{Reg}_k$, then $B(x_k,R_k)\cap B(x_{k'},R_{k'})=\emptyset$. *Proof.* $|x_k-x_{k'}|>C_0R_k\ge3R_k\ge R_k+R_{k'}$.

*The algorithm stops.* Otherwise the points $(x_k,R_k)$, which lie in a bounded set with $R_k\ge r_*$, have an accumulation point, and there are $k<k'$ with $|x_k-x_{k'}|\le R_k$ and $R_{k'}\ge\frac12R_k$. Then $x_{k'}\in\mathrm{Reg}_k$, and (P2) gives $R_{k'}<c_9\delta_k(x_{k'})\le c_9R_k$, a contradiction. So there are finitely many chains, and for every $x\in\mathcal S$ there is $k$ with $x\in\mathrm{Reg}_k$ and $f(x)\le C_1h_k(x)$. By Lemma 6
$$\int_{\mathcal S}f^pdx\le C_1^p\sum_k\int_{\mathrm{Reg}_k}h_k^p\ \le\ \frac{C_{\theta,\epsilon}}\beta\,\mathcal T,\qquad\mathcal T=\sum_k\varphi_k^p<\infty .\tag{4.3}$$

## 5. The sum over the chains

> **Proposition 7.** $\mathcal T\le C_{\theta,\epsilon,\kappa,\kappa_2}\,G$.

Every chain is of one of the following types: **(N)** $R_k=\mathbf b(x_k)$; **(F)** the floor is positive, $s_k>0$; **(A)** $R_k=\mathbf a_k(x_k)$. *Proof.* Suppose that $R_k=\mathbf d(x_k)$ and $s_k=0$. Let $\varphi(x_k,\rho)=\max_{r\le R_k}\varphi(x_k,r)=:M$, so $\varphi_k=c_8M$ and $\rho<R_k$. For $\rho\le r<R_k$ we have $\varphi(x_k,r)>c_8M=\varphi_k\ge\ell_k$, by the definition of $\mathbf d$. So $x_k\in E_\rho$ for the chain $\mathcal C_k$, and by Lemma 1, Lemma 5(d) and (3.5) $M\le C_G[\varphi_k+\kappa\theta^{-q}\varphi_k]\le2C_G\varphi_k=2C_Gc_8M<M$, a contradiction. ∎

**Type (N).** Let $\mathcal N_j$ be the set of the $k$ of type (N) with $2^j\le e_k<2^{j+1}$. By (P4) and (P5) the balls $B(x_k,R_k)$, $k\in\mathcal N_j$, are disjoint. Choose by Vitali's lemma a subset $\mathcal N_j'$ such that the $Z_k$, $k\in\mathcal N'_j$, are disjoint and $\bigcup_{\mathcal N_j}Z_k\subset\bigcup_{\mathcal N'_j}5Z_k$. With the equality in (3.2) and $F\ge ce_k$ on $Z_k$
$$\sum_{k\in\mathcal N_j}\varphi_k^p\le C2^{jp}\Bigl|\bigcup_{k\in\mathcal N_j}B(x_k,R_k)\Bigr|\le C2^{jp}\sum_{k\in\mathcal N_j'}R_k^n\le\frac{C2^{jp}}{\kappa_2}\sum_{k\in\mathcal N_j'}\frac1{e_k}\int_{Z_k}g\le\frac{C2^{jq}}{\kappa_2}\int_{\{F\ge c2^j\}}g .$$
Sum over $j$:
$$\sum_{k\text{ of type (N)}}\varphi_k^p\le\frac C{\kappa_2}G.\tag{5.1}$$

**Type (F).** Let $\mathcal I_k=\{w\in Z_k:\delta_k(w)<\frac12\tau R_k\}$. By (3.4) $\kappa\varphi_k^p=\int_{Z_k}gh_k^q$. The part of the integral outside $\mathcal I_k$ is at most $\ell_k^q(\frac12\tau R_k)^{-2}\int_{Z_k}g\le4\tau^{-2}\kappa_2\varphi_k^p\le\frac12\kappa\varphi_k^p$, by (3.2) and (3.1). So
$$\varphi_k^p\le\frac2\kappa\int_{\mathcal I_k}g\,h_k^qdw\qquad(s_k>0).\tag{5.2}$$
*Claim:* $\sum_k\mathbf 1_{\mathcal I_k}(w)h_k(w)^q\le C_\theta F(w)^q$ for all $w$. *Proof.* If $w\in\mathcal I_k$, there are $r<\frac12\tau R_k$ and $y\in E_r$ (for $\mathcal C_k$) with $|w-y|<\frac12\tau R_k$; so $|w-x_k|\le(b_k+\frac12\tau)R_k\le3C_0R_k$. Let $k<k'$, $w\in\mathcal I_k\cap\mathcal I_{k'}$, and call the pair *nested* if $x_{k'}\in\mathrm{Reg}_k$. For nested pairs $h_k(w)\le\frac14h_{k'}(w)$ by (P3). If the pair is not nested, then $R_{k'}>c_\theta R_k$, $c_\theta=\frac{\tau_1}{16C_0}$: otherwise $|x_{k'}-x_k|\le(b_k+\frac12\tau)R_k+3C_0R_{k'}\le(b_k+\frac12\tau_1)R_k$. Fix $k$ with $w\in\mathcal I_k$ and consider the $k'>k$ with $w\in\mathcal I_{k'}$ that are not nested with $k$. Then $R_{k'}\in(c_\theta R_k,2R_k]$. If two of them have $R_{k'}$ in the same interval $[\varrho,2\varrho)$, they are not nested with each other (for a nested pair $R_{k''}<c_9\delta_{k'}(x_{k''})\le3C_0c_9R_{k'}$), so the distance of their centres is $>C_0\varrho$, and both centres have distance $\le6C_0\varrho$ from $w$. So for every $k$ there are at most $C_\theta$ such $k'$. Now let $V=\max h_k(w)$ over all $k$ with $w\in\mathcal I_k$. Among the $k$ with $h_k(w)\in(4^{-t-1}V,4^{-t}V]$ no two are nested, so their number is at most $1+C_\theta$. Hence the sum is at most $(1+C_\theta)\sum_{t\ge0}4^{-tq}V^q$, and $V\le CF(w)$ by Lemma 5(a). ∎
With (5.2)
$$\sum_{s_k>0}\varphi_k^p\le\frac{C_\theta}\kappa\,G.\tag{5.3}$$

**Type (A).** Let $R_k=\mathbf a_k(x_k)$. This is finite, so $H_k(x_k)>0$; choose $m=m(k)<k$ with $x_k\in\mathrm{Reg}_m$ and $h_m(x_k)=H_k(x_k)$ (the *parent*). As $S_r(x_k)<C_1''h_m(x_k)$ for $r>R_k$, we have $A_{R_k}f(x_k)=S_{R_k}(x_k)=C_1''h_m(x_k)$. Let $\mathcal A(m)$ be the set of the $k$ of type (A) with parent $m$.

*The balls $B(x_k,R_k)$, $k\in\mathcal A(m)$, are disjoint.* Let $k<k'$ be in $\mathcal A(m)$. By (P5) we only have to exclude $x_{k'}\in\mathrm{Reg}_k$. In that case $h_m(x_{k'})=H_{k'}(x_{k'})\ge h_k(x_{k'})\ge\theta\varphi_k(3C_0R_k)^{2-n}=\theta(3C_0)^{2-n}C_1''h_m(x_k)$. But $|x_k-x_{k'}|\le3C_0R_k\le3C_0c_9\delta_m(x_k)\le\frac12\delta_m(x_k)$ by (P2), so $h_m(x_{k'})\le2^{n-2}h_m(x_k)$. This contradicts $C_1''\theta\ge\mathbf A$.

*Comparison with the peaks inequality.* Let $k\in\mathcal A(m)$, $\delta=\delta_m(x_k)$, $B_k=B(x_k,R_k)$; $R_k<c_9\delta$. Let $T_\varepsilon f(z)=A_{\varepsilon\delta_m(z)}f(z)$. *If $R_k\le\frac\varepsilon2\delta$, $\varepsilon\le\frac12$ and $S_{\varepsilon\delta/2}(x_k)\le2^{-n-2}C_1''h_m(x_k)$, then*
$$\varphi_k^p\le CC_1''^{\,q}\int_{B_k}h_m^q\,(f-T_\varepsilon f)_+dz .$$
Indeed, for $z\in B_k$ we have $\frac34\delta\le\delta_m(z)\le\frac54\delta$ and $R_k\le\varepsilon\delta_m(z)$, so by (1.2) $T_\varepsilon f(z)\le S_{\varepsilon\delta_m(z)}(z)\le2^nS_{\varepsilon\delta/2}(x_k)\le\frac14C_1''h_m(x_k)$. As $\int_{B_k}f=C_1''h_m(x_k)|B_k|$, $\int_{B_k}(f-T_\varepsilon f)_+\ge\frac34C_1''h_m(x_k)|B_k|$. Moreover $h_m\ge ch_m(x_k)$ on $B_k$ and $\varphi_k^p=(C_1''h_m(x_k))^pR_k^n$.

*The peaks inequality.* Lemma 2 with $x=x_m$, $\delta=\delta_m$, $D=C_0R_m$, multiplied by $\ell_m^q$, and $A_{C_0R_m}f(x_m)\le S_{R_m}(x_m)=\varphi_mR_m^{2-n}$, (3.4) give
$$\int_{B(x_m,3C_0R_m)}h_m^q(f-T_\varepsilon f)_+dz\le C\bigl(\varepsilon^2\theta^q+\kappa\bigr)\varphi_m^p .$$
The balls $B_k$, $k\in\mathcal A(m)$, are disjoint and contained in $B(x_m,3C_0R_m)$.

(i) *Children away from the floor*, $\delta_m(x_k)>s_mR_m$. By Lemma 5(c) $S_{\epsilon\delta/2}(x_k)<C_1'h_m(x_k)=2^{-n-2}C_1''h_m(x_k)$. In particular $R_k<\frac\epsilon2\delta$. With $\varepsilon=\epsilon$ and $C_1''^{\,q}=(2^{2n+1}C_G)^q\epsilon^{-2}$ we get
$$\sum_{k\in\mathcal A(m),\ \delta_m(x_k)>s_mR_m}\varphi_k^p\le C_6\bigl(\theta^q+\epsilon^{-2}\kappa\bigr)\varphi_m^p\le\tfrac14\varphi_m^p .\tag{5.4}$$
$C_6$ depends only on $n$: *the powers of $\epsilon$ cancel.*

(ii) *Children at the floor*, $\delta_m(x_k)=s_mR_m$; then $s_m>0$. Take $\varepsilon=\frac12$. Here $R_k<c_9\delta\le\frac14\delta$, and by Lemma 5(b) $S_{\delta/4}(x_k)\le C_{13}\varphi_m(\frac\delta4)^{2-n}=C_{13}4^{n-2}\theta^{-1}h_m(x_k)\le2^{-n-2}C_1''h_m(x_k)$, by $C_1''\theta\ge\mathbf A$. So
$$\sum_{k\in\mathcal A(m),\ \delta_m(x_k)=s_mR_m}\varphi_k^p\le C_{\theta,\epsilon}\,\varphi_m^p\,\mathbf 1\{s_m>0\} .\tag{5.5}$$

**End of the proof of Proposition 7.** Sum (5.4) and (5.5) over $m$ and add (5.1), (5.3):
$$\mathcal T\le\frac C{\kappa_2}G+\frac{C_\theta}\kappa G+\frac14\mathcal T+C_{\theta,\epsilon}\frac{C_\theta}\kappa G .$$
$\mathcal T$ is a finite sum. ∎

## 6. End of the proof of the theorem

By (4.1), (4.3) and Proposition 7, $\int_{\{f\ge\eta\}}f^p\le\frac C{\kappa_2}G+\frac{C_{\theta,\epsilon}}\beta\mathcal T\le\frac{C}\beta G$, where now $C$ depends only on $n$, since all parameters are fixed and depend only on $n$. It does not depend on $\eta$; let $\eta\to0$. This is (1.1), and $\|M_\lambda f\|_p^p-\|f\|_p^p\ge G\ge c\beta\|f\|_p^p\ge c'\lambda\|f\|_p^p$ for $\lambda\le\lambda_0$. For $\lambda_0<\lambda\le1$ use $M_\lambda f\ge M_{\lambda_0}f$. ∎

**Corollary.** For Euclidean balls, $n\ge3$, $p=\frac n{n-2}$, the best constant in $\|M_\lambda f\|_p\ge(1+\varepsilon^*)\|f\|_p$ satisfies $c_n'\lambda\le\varepsilon^*(n,p,\lambda)\le(1+\lambda)^n-1$ for $0\le\lambda\le1$, with $c_n'>0$ depending only on $n$.

## 7. Remarks

1. *The idea.* At every place and scale the flux $\varphi(x,r)=r^{n-2}S_r(x)$ is defined. A chain consists of all places near $x$ at which the flux is at least $\theta$ times the flux $\varphi$ of the whole; it may have several branches. $h$ is the size of $f$ that such a flux explains. The points with $f>C_1h$ lie in lumps whose flux is smaller than $\theta\varphi$. If $f$ were superharmonic, the fluxes of these lumps would add up to at most $C\varphi$, and $\sum\varphi_k^p\le(\max\varphi_k)^q\sum\varphi_k\le C\theta^q\varphi^p$. The peaks inequality (Lemma 2) gives this bound for every $f$, with an error $\int gh^q$, also for lumps that lose their flux before they meet the rest. This is a contraction for every $q>0$. The number of scales of a chain is at most $\frac C\beta$, because without gain the flux grows at the rate $\beta\approx\lambda$ (Theorem 1 of [A5]); this is the only place where $\lambda$ enters.
2. *Comparison with* `constructor_A6.md`. There $q>1$ was needed, because every lump was charged separately. Here lumps are never charged; only whole chains pay, by (5.1) and (5.3).
3. *Sanity checks.* (a) $\lambda=0$: $\beta=0$, and (4.3) gives nothing, as it must be. Proposition 7 does not use $\beta$ and holds for $\lambda=0$: $\|M_0f\|_p^p-\|f\|_p^p\ge c\sum\varphi_k^p$. (b) One pole, $f=\min(1,|x|^{2-n})\mathbf 1_{|x|<R}$, $\log R\gg\frac1\lambda$. Here $g\approx\lambda f$ for $1<|x|\ll R$ and $g\approx f$ at $|x|\approx R$. The first chain ends where its quiet run ends, at $R_1\approx R/C_9$ (type (N)); $\varphi_1\approx1$. As $\delta(z)\approx\theta^{1/(n-2)}|z|$ and $h(z)\approx|z|^{2-n}$, its cost with the floor $s$ is $\approx\lambda\log\frac1s$. So the floor is $s_1\approx e^{-c\kappa/\lambda}$; the next chain starts a little below the scale $s_1R_1$ with $\varphi_2\approx1$, and so on: about $\lambda\log R$ chains, $\mathcal T\approx\lambda\log R\approx G$, and $\int f^p\approx\log R\approx\frac1\lambda\mathcal T$. All inequalities have the right order. (c) $f=\mathbf 1_{B(0,1)}$: one chain, $R_1\approx1$, $\mathcal T\approx G\approx1$. (d) $N$ equal poles with fluxes $\frac1N$ in the unit ball, $N\gg1/\theta$: the chain of the whole does not see them; they are children, and $\sum\varphi_k^p=N\cdot N^{-p}=N^{-q}\le\theta^q$, as (5.4) says.
4. *Ellipsoids.* By linear invariance the theorem holds, with the same $c_n$, if the balls are replaced by the homothetic copies of an ellipsoid.
5. *Numerical test (evidence only).* `code_A/endpoint_radial_general_n.py`, output in `code_A/endpoint_radial_general_n_output.txt`: $n=4,5,6$, $\lambda=0.2,\,0.05,\,0.0125$, 60 random radial functions that are not monotone. The ratio $(\|M_\lambda f\|_p^p-\|f\|_p^p)/(\lambda\|f\|_p^p)$ does not tend to $0$ with $\lambda$: its minimum is between $2.7$ and $8.1$. Control: for $\min(1,|x|^{2-n})$ and $\lambda=0$ the computed relative gain is at most $2\cdot10^{-6}$. Lemmas 2 and 3 were tested for superharmonic $f$ ($g=0$), $n=3,4,5$: `code_A/lemmas_2_3_check.py`, output in `code_A/lemmas_2_3_check_output.txt`; the ratios of the two sides stay bounded for $\epsilon\to0$ and for large $\Lambda$. The proof does not use this.
6. *Literature.* No result on the order of the gain at $p=\frac n{n-2}$ was found in the searches of 22 December 2026 (see the first file). Tools: stopped random walks, potentials of occupation measures, Vitali's lemma. The selection of the chains is a stopping time argument of Calderón--Zygmund type.

## 8. The steps to attack hardest

1. *Lemma 5(c)* and the definition of $E_r$ with the window (3.3): no lump with flux $\ge2C_G\ell$ at the scale $\frac\epsilon2\delta(z)$ is overlooked in $\mathrm{Reg}$.
2. *(5.4):* the cancellation of the powers of $\epsilon$, and that $C_6$ does not depend on $\theta,\epsilon$ (it contains the constants of Lemma 2, $C_G$ and $C_0$).
3. *(P2)*, for children at the floor and away from it, and the order of the constants: $\theta$, then $\epsilon$ with $C_1''\theta\ge\mathbf A$, then $\Lambda,N_\theta,K_\theta,\tau_1,\tau$ (from $\theta$ only), then $\kappa$, then $\kappa_2$.
4. *The claim after (5.2)* (nested and not nested pairs), in particular the use of the free annulus (3.3).
5. *The floor:* $\mathrm{cost}=\kappa\varphi^p$ if $s>0$, by continuity; type $\mathbf d$ implies $s>0$.
6. *Lemma 3:* the continuity argument for $W_\sigma\ge0$ (as in `constructor_A6.md`, §3).

## 9. For the sheet

Question (b) for balls is answered for all $1<p<\infty$: for $n\ge3$ the gain of $M_\lambda$, as $\lambda\to0$, is of the exact order $1$ for $p<\frac n{n-2}$, $\lambda$ for $p=\frac n{n-2}$, $\lambda^2$ for $p>\frac n{n-2}$ (and of order $1$ for all $p$ if $n\le2$).

## Errata after the audit (22 December 2026, 11:27 PT; the text above is unchanged, md5 49e4e871a1845f16c71b81de3a4d41d0)

Hostile audit (`audit_hostile_A7.md`) and blind reconstruction (`blind_reconstruction_A7.md`: Lemmas 2 and 3 at level 1, the Theorem at level 2): the Theorem, the Corollary, Lemmas 1–6 and Proposition 7 are VALID. No change in a proof is needed. Remarks, all optional:

- E1 (§3, the window). A ball of radius ½τ₁R meets at most two of the annuli, not three.
- E2 (§4). The set 𝒳 is measurable: it is the projection of the set of all (x,r) with f(x) > 0, S_r(x) ≥ ½f(x) and (x,r) not quiet, which is a countable union of compact sets.
- E3 (§1). λ₀ of [A5] is decreased, if necessary, so that β ≤ 1.
- E4 ((3.1)). κ ≤ θ^q ≤ 1, which is used for κ₂ ≤ τ² and in Lemma 6, follows from 9ε^(−2)κθ^(−q) ≤ θ/(2C_G).
- E5 (from the blind reconstruction, Section 4). A shorter version of §3: let the region of a chain be the open ball U = B(x,b) itself, with b such that no place of the chain at the scale τR has a distance from x between b−τR and b+τR. Then a point z of U with a large flux at the scale ½εδ(z) is a place of the chain by definition, and the free annulus is needed only for the bounded overlap after (5.2).
- E6. The status line "not yet audited" refers to the time of writing. The result is item (xvii) of the sheet N029.
