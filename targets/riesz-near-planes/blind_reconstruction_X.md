Curated by Paata Ivanisvili

# Blind reconstruction: a maximum of the Gaussian density and the sign of the Riesz field

Input: only n045_X_blind_statements.md (md5 bccb1d8d6440b917701fcf506dc47985). Level 1: no key lemma was asked for; no other file on this problem was opened. Started 30 December 2026, 12:55 PT; last change 13:07 PT.

| Claim | Verdict | Level | Where |
|---|---|---|---|
| Theorem X (a): $s=p$ integer, $2\le p\le n-1$: Conjecture M is false | **PROVED** (own construction, explicit measure) | 1 | sections 1–3 |
| Theorem X (b): the same for $p-\tau_p<s<p$ | **PROVED**, one measure for all these $s$ and for $s=p$ | 1 | section 4 |
| Remark: the measure is close to Lebesgue measure of a $p$-plane | **PROVED** (weak convergence as $\delta\to0$) | 1 | section 0 |
| Addition, not asked: $\lvert s-p\rvert<\tau$ on *both* sides, measure with $C_c^\infty(\mathbb R^n)$ density | **PROVED** | 1 | section 5 |

**The counterexample.** Take a large flat $p$-disc $|x|<R=\delta^{-2}$ with Lebesgue measure. Split its central part $|x|<1$ into two parallel sheets at the heights $\pm\delta$, and multiply the mass of the central part by $1+\frac{p-1}2\delta^2$. For small $\delta$ the density $\Theta$ has its maximum ($>1$) only at points $(0,t)$, $\frac1{p-1}<t\le T_0(p)$, and there $I=-\kappa(t)\delta+O(\delta^2\log\frac1\delta)$ with an explicit $\kappa(t)\ge\kappa_0(p)>0$.

Order of the constants: $p$; $\beta=\frac{p-1}2$; $T_0,\kappa_0,C$; $\delta$ (and $R=\delta^{-2}$); $\tau_p$. In section 5: $\eta$ after $\delta$, then $\tau$.

## 0. The measure and the idea

**Notation.** $2\le p\le n-1$ integer. Points of $\mathbb R^n$: $Z=(z,\zeta,\zeta')$ with $z\in\mathbb R^p$, $\zeta\in\mathbb R$, $\zeta'\in\mathbb R^{n-p-1}$. $B_\rho=\{x\in\mathbb R^p:|x|<\rho\}$, $\omega_p=|B_1|$, $S=|S^{p-1}|$, $P_tf(z)=(2\pi t)^{-p/2}\int_{\mathbb R^p}f(x)e^{-|x-z|^2/2t}dx$. $\mathrm D_h$ is the unit mass at the height $\zeta=h$ (and $\zeta'=0$). $\Theta_s$, $I_s$: the quantities of the statement for the exponent $s$. Constants: $\beta=\frac{p-1}2$; $0<\delta<\frac14$ small; $R=\delta^{-2}$.
$$\nu=\nu_\delta=1_{B_R\setminus B_1}(x)\,dx\otimes\mathrm D_0+\frac{1+\beta\delta^2}2\,1_{B_1}(x)\,dx\otimes(\mathrm D_{\delta}+\mathrm D_{-\delta}).\tag{0.1}$$
So $\nu$ is a large flat $p$-disc whose central part $|x|<1$ is split into two parallel sheets at the heights $\pm\delta$ and is made heavier by the factor $1+\beta\delta^2$. As $\delta\to0$, $\nu_\delta\to$ Lebesgue measure of the $p$-plane, weakly against $C_c(\mathbb R^n)$ (this is the Remark in the statement).

*Growth.* The projection of $\nu$ to $\mathbb R^p$ has density $\le1+\beta\delta^2$, so $\nu(B(X,r))\le(1+\beta\delta^2)\omega_pr^p$ for all $X,r$. $\nu$ is finite with compact support.

**Idea.** At times $t\gg\delta^2$ the splitting changes $\Theta$ only by $O(\delta^2)$; the factor $1+\beta\delta^2$ compensates this and creates a maximum $>1$ at $z=0$, $t\sim1$. But the splitting weakens the repulsion between points of the centre at distances $\lesssim\delta$, and this changes $I$ by a quantity of the *first* order in $\delta$. The sign of this first-order term is negative for $p\ge2$. For the flat plane $I=0$.

## 1. The integral $I$

**Lemma 1.** Let $s>1$ and let $\nu$ be a finite measure on $\mathbb R^n$ with compact support and $\sup_X\int|X-Y|^{1-s}d\nu(Y)<\infty$. Then the principal value $I_s(\nu;Z_0,t)$ exists for all $Z_0$, $t$, and
$$I_s(\nu;Z_0,t)=\iint\mathcal K_s\,d\nu\,d\nu,\quad\mathcal K_s(X,Y)=\frac{(X-Y)\cdot(V(X)-V(Y))}{2|X-Y|^{s+1}},\quad V(X)=(X-Z_0)e^{-|X-Z_0|^2/2t},\tag{1.1}$$
an absolutely convergent integral, with $|\mathcal K_s(X,Y)|\le\frac12|X-Y|^{1-s}$.

*Proof.* For $\epsilon>0$ the integral over $|X-Y|>\epsilon$ converges absolutely ($|K|\le\epsilon^{-s}$, $V$ bounded, $\nu$ finite). Exchange the names of $X$ and $Y$ and take the mean: $\iint_{|X-Y|>\epsilon}\mathcal K_s\,d\nu\,d\nu$. With $a=|X-Z_0|^2/t$ the matrix $DV(X)=e^{-a/2}\big(\mathrm{Id}-\frac1t(X-Z_0)\otimes(X-Z_0)\big)$ has the norm $e^{-a/2}\max(1,|1-a|)\le1$, so $|V(X)-V(Y)|\le|X-Y|$ and $|\mathcal K_s|\le\frac12|X-Y|^{1-s}$, which is $\nu\otimes\nu$-integrable; $\nu$ has no atoms, so the diagonal is a null set. Let $\epsilon\to0$ (dominated convergence). ∎

If $\nu$ has growth $q>s-1$ near the diagonal ($\nu(B(X,r))\le Cr^q$ for $r\le1$), the hypothesis holds: $\int_{|X-Y|<1}|X-Y|^{1-s}d\nu(Y)\le C\sum_{k\ge0}2^{(k+1)(s-1)-kq}<\infty$. This applies to (0.1) with $q=p$ and every $1<s<p+1$.

## 2. The Gaussian density of $\nu_\delta$, $s=p$

Put $\psi(t)=(1+\beta\delta^2)e^{-\delta^2/2t}-1$.

**Lemma 2.** Let $\beta\delta^2\le\frac12$. (i) $\Theta_p(Z,t)\le1$ for all $Z\in\mathbb R^n$ and $0<t\le\frac1{2\beta}$. (ii) If $\Theta_p(Z,t)>1$, then $\psi(t)>0$, $t>\frac1{2\beta}$ and $\Theta_p(Z,t)\le\Theta_p(0,t)$, with equality only for $Z=0$. (iii) There are $T_0,\delta_0>0$ depending only on $p$ such that for $\delta\le\delta_0$: $\Theta_p$ attains its maximum over $\mathbb R^n\times(0,\infty)$, the maximum is $>1$, and every maximum point is of the form $(0,t)$ with $\frac1{p-1}=\frac1{2\beta}<t\le T_0$.

*Proof.* $\Theta_p((z,\zeta,\zeta'),t)=e^{-|\zeta'|^2/2t}\Theta_p((z,\zeta,0),t)$, so let $\zeta'=0$. Then
$$\Theta_p=e^{-\zeta^2/2t}P_t1_{B_R\setminus B_1}(z)+(1+\beta\delta^2)\,q(\zeta,t)\,P_t1_{B_1}(z),\qquad q=\tfrac12\big(e^{-(\zeta-\delta)^2/2t}+e^{-(\zeta+\delta)^2/2t}\big)=e^{-(\zeta^2+\delta^2)/2t}\cosh\tfrac{\zeta\delta}t.\tag{2.1}$$
We use $\cosh a\le e^{a^2/2}$.
*Case $t\le\delta^2$.* $q(\zeta,\cdot)$ is non-decreasing in $t$, so $q(\zeta,t)\le q(\zeta,\delta^2)\le e^{-1/2}$, and $(1+\beta\delta^2)e^{-1/2}\le\frac32e^{-1/2}<1$. Hence $\Theta_p\le P_t1_{B_R}(z)\le1$.
*Case $t>\delta^2$.* $q\le e^{-\delta^2/2t}\exp\big(-\frac{\zeta^2}{2t}(1-\frac{\delta^2}t)\big)\le e^{-\delta^2/2t}$, with equality only for $\zeta=0$. Hence
$$\Theta_p(Z,t)\le P_t1_{B_R}(z)+\psi(t)\,P_t1_{B_1}(z),\quad\text{with equality if and only if }\zeta=0.\tag{2.2}$$
If $\psi(t)\le0$, then $\Theta_p\le1$. If $\psi(t)>0$, then $\frac{\delta^2}{2t}<\log(1+\beta\delta^2)<\beta\delta^2$, so $t>\frac1{2\beta}$ ($\ge\delta^2$, as $\beta\delta^2\le\frac12$). This proves (i) and the first part of (ii). Moreover $P_t1_{B_\rho}(z)<P_t1_{B_\rho}(0)$ for $z\ne0$: with $z=(a,0)$, $a>0$, every section of $B_\rho$ parallel to $z$ is an interval $(-l,l)$, and $\frac{d}{da}\int_{-l}^le^{-(x_1-a)^2/2t}dx_1=e^{-(l+a)^2/2t}-e^{-(l-a)^2/2t}<0$. With (2.2) this proves (ii).
(iii) Let $\pi_0=P_{1/\beta}1_{B_1}(0)>0$, a constant depending only on $p$. For $x=\beta\delta^2\le\frac12$: $\psi(\frac1\beta)=(1+x)e^{-x/2}-1\ge(1+x)(1-\frac x2)-1=\frac x2(1-x)\ge\frac x4$. By Markov's inequality $1-P_{1/\beta}1_{B_R}(0)\le\frac p{\beta R^2}=\frac p\beta\delta^4$. So
$$\Theta_p(0,\tfrac1\beta)\ge1+\tfrac{\beta\pi_0}4\delta^2-\tfrac p\beta\delta^4\ge1+\tfrac{\beta\pi_0}8\delta^2\qquad\text{if }\delta^2\le\tfrac{\beta^2\pi_0}{8p}.\tag{2.3}$$
Define $T_0$ by $\omega_p(2\pi T_0)^{-p/2}=\frac{\pi_0}8$. For $t>T_0$ and $\psi(t)>0$, (ii) and $\psi\le\beta\delta^2$ give $\Theta_p(Z,t)\le1+\beta\delta^2\,\omega_p(2\pi t)^{-p/2}<1+\frac{\beta\pi_0}8\delta^2$. So by (i), (ii) the supremum of $\Theta_p$ is the supremum of the continuous function $t\mapsto\Theta_p(0,t)$ over $[\frac1{2\beta},T_0]$; it is attained, $>1$, and only at points $(0,t)$ with $\frac1{2\beta}<t\le T_0$. ∎

## 3. The field: $I$ is negative of first order in $\delta$

**Proposition 3.** There are $C,\delta_1>0$ depending only on $p$ such that for $0<\delta\le\delta_1$ and all $t\in[\frac1{p-1},T_0]$
$$\big|I_p(\nu_\delta;0,t)+\kappa(t)\,\delta\big|\le C\delta^2\log\tfrac1\delta,\qquad\kappa(t)=\frac{\sqrt\pi\,\Gamma(\frac p2)}{2\,\Gamma(\frac{p-1}2)}\,S\int_{B_1}\Big(1-\frac{|x|^2}{(p-1)t}\Big)e^{-|x|^2/2t}dx,$$
$$\kappa(t)\ge\kappa_0:=\frac{\sqrt\pi\,\Gamma(\frac p2)}{2\,\Gamma(\frac{p-1}2)}\,S\,e^{-(p-1)/2}\int_{B_1}(1-|x|^2)\,dx>0.$$

The bound $\kappa\ge\kappa_0$ is clear, since $(p-1)t\ge1$ and $e^{-|x|^2/2t}\ge e^{-(p-1)/2}$ on $B_1$. In the proof $C$ denotes constants depending only on $p$ (uniform for $t\in[\frac1{p-1},T_0]$), $G(x)=e^{-|x|^2/2t}$, $V(X)=Xe^{-|X|^2/2t}$, $\mathcal K=\mathcal K_p$ with $Z_0=0$, $\langle\mu,\mu'\rangle=\iint\mathcal K\,d\mu\,d\mu'$. $V$, $DV$, $D^2V$ are bounded by $C$, and $G(x)(1+|x|^2)\le C$.

**3.1 Reduction.** Let $\nu_{in}=\frac12\,1_{B_1}dx\otimes(\mathrm D_\delta+\mathrm D_{-\delta})$, $\nu'=1_{B_R\setminus B_1}dx\otimes\mathrm D_0+\nu_{in}$, so $\nu=\nu'+\beta\delta^2\nu_{in}$, and let $\lambda=1_{B_R}dx\otimes\mathrm D_0$ be the flat disc. By (1.1)
$$I_p(\nu;0,t)=\langle\lambda,\lambda\rangle+\big(\langle\nu',\nu'\rangle-\langle\lambda,\lambda\rangle\big)+2\beta\delta^2\langle\nu_{in},\nu'\rangle+\beta^2\delta^4\langle\nu_{in},\nu_{in}\rangle.\tag{3.1}$$

*(A) The terms with $\beta$ are $O(\delta^2\log\frac1\delta)$.* $|\mathcal K|\le\frac12|X-Y|^{1-p}$ and $|\mathcal K|\le C|X-Y|^{-p}$. For $X\in\operatorname{supp}\nu_{in}$ use the first bound if $|x-y|\le1$, the second if $|x-y|>1$, and $|X-Y|\ge|x-y|$: $\int|\mathcal K(X,Y)|d\nu'(Y)\le C\int_{|v|\le1}|v|^{1-p}dv+C\int_{1<|v|<2R}|v|^{-p}dv\le C\log R=2C\log\frac1\delta$. The same for $\nu_{in}$ instead of $\nu'$.

*(B) The flat disc: $|\langle\lambda,\lambda\rangle|\le C/R=C\delta^2$.* By Lemma 1, $\langle\lambda,\lambda\rangle=\lim_{\epsilon\to0}\int_{B_R}G(x)\,x\cdot F_\epsilon(x)dx$ with $F_\epsilon(x)=\int_{y\in B_R,|x-y|>\epsilon}\frac{x-y}{|x-y|^{p+1}}dy$. The points $y$ with $|x-y|<R-|x|$ contribute $0$ to $F_\epsilon(x)$ by symmetry, the others satisfy $R-|x|\le|x-y|\le R+|x|$; so $|F_\epsilon(x)|\le S\int_{R-|x|}^{R+|x|}\frac{dr}r=S\log\frac{R+|x|}{R-|x|}$ for every $\epsilon$. If $|x|\le\frac R2$, this is $\le S\frac{2|x|}{R-|x|}\le\frac{4S|x|}R$, with a contribution $\le\frac CR\int|x|^2G\,dx\le\frac CR$. The part $|x|>\frac R2$ contributes at most $SRe^{-R^2/8t}\int_{B_R}\log\frac{2R}{R-|x|}dx=C\,R^{p+1}e^{-R^2/8t}\le\frac CR$.

It remains to compute $\langle\nu',\nu'\rangle-\langle\lambda,\lambda\rangle$.

**3.2 The difference kernel.** $\lambda$ is the image of $\nu'$ under the projection $X=(x,h)\mapsto\bar X=(x,0)$. Hence
$$\langle\nu',\nu'\rangle-\langle\lambda,\lambda\rangle=\iint\Delta\,d\nu'd\nu',\qquad\Delta(X,Y)=\mathcal K(X,Y)-\mathcal K(\bar X,\bar Y).$$
Write $X=(x,h)$, $Y=(y,h')$, $v=x-y$, $u=h-h'$, $|w|^2=|v|^2+u^2=|X-Y|^2$, $g_h=e^{-h^2/2t}$; $0\le1-g_h\le C\delta^2$. Let $N=(X-Y)\cdot(V(X)-V(Y))$ and $N_0=v\cdot(xG(x)-yG(y))$, so $\Delta=\frac N{2|w|^{p+1}}-\frac{N_0}{2|v|^{p+1}}$ and $|N_0|\le|v|^2$.

*Pairs with $u=0$.* Either $h=h'=0$ and $\Delta=0$, or $x,y\in B_1$ are on the same sheet and $N=g_\delta N_0$, $|\Delta|\le C\delta^2|v|^{1-p}$. Total contribution $\le C\delta^2$.

*Pairs with $u\ne0$.* Then $|u|\in\{\delta,2\delta\}$, at least one of $x,y$ lies in $B_1$, and $|w|\ge\max(|v|,\delta)$. We have $N=N_0+u^2G(x)+E_1$ with
$$E_1=-v\cdot\big(xG(x)(1-g_h)-yG(y)(1-g_{h'})\big)+u\big(-hG(x)(1-g_h)+h'G(y)(1-g_{h'})-h'(G(y)-G(x))\big),$$
so $|E_1|\le C\delta^2(|v|+\delta)\le C\delta^2|w|$. By Taylor's formula for $V$ at $\bar X$,
$$N_0=G(x)\big(|v|^2-\tfrac1t(x\cdot v)^2\big)+E_2,\qquad|E_2|\le C|v|^3 .$$
Hence
$$\Delta=\tfrac12G(x)\,D(x,v,u)+\frac{E_2}2\Big(\frac1{|w|^{p+1}}-\frac1{|v|^{p+1}}\Big)+\frac{E_1}{2|w|^{p+1}},\tag{3.2}$$
$$D(x,v,u)=\big(|w|^{1-p}-|v|^{1-p}\big)-\tfrac1t(x\cdot v)^2\big(|w|^{-p-1}-|v|^{-p-1}\big).$$
For $a\ge0$, $0\le|v|^{-a}-|w|^{-a}\le|v|^{-a}\min\big(1,\frac{au^2}{2|v|^2}\big)$, because $(1+b)^{-a/2}\ge1-\frac a2b$. With $m(r)=\min(1,\delta^2/r^2)$ this gives
$$\big|\tfrac{E_2}2(|w|^{-p-1}-|v|^{-p-1})\big|\le C|v|^{2-p}m(|v|),\qquad G(x)|D(x,v,u)|\le C|v|^{1-p}m(|v|).\tag{3.3}$$

**3.3 The error terms are $O(\delta^2\log\frac1\delta)$.** At least one of $x,y$ is in $B_1$ and $|v|<2R$, so the integrals over all pairs with $u\ne0$ are bounded by $2|B_1|$ times integrals in $v$:
$E_1$-term: $C\delta^2\int_{|v|<2R}\max(|v|,\delta)^{-p}dv\le C\delta^2(1+\log\frac{2R}\delta)$; $\ E_2$-term: $C\int_0^{2R}r\,m(r)\,dr\le C\delta^2(1+\log\frac{2R}\delta)$. As $R=\delta^{-2}$, both are $\le C\delta^2\log\frac1\delta$.

*Pairs with exactly one of $x,y$ in $B_1$, main term $\frac12GD$.* For fixed $v$ the set of $x$ with exactly one of $x,x-v$ in $B_1$ has measure $\le C\min(1,|v|)$, because $B_1\setminus(B_1+v)\subset\{1-|v|\le|x|<1\}$. By (3.3) the contribution is at most
$$C\int_{\mathbb R^p}|v|^{1-p}m(|v|)\min(1,|v|)\,dv=CS\int_0^\infty m(r)\min(1,r)\,dr=CS\big(\tfrac{\delta^2}2+\delta^2\log\tfrac1\delta+\delta^2\big).\tag{3.4}$$

**3.4 The main term.** There remain the pairs $x,y\in B_1$ on opposite sheets. They carry the measure $\frac12dx\,dy$, and $|u|=2\delta$. By (3.3) and the estimate (3.4) we may replace $\int_{y\in B_1}$ by the integral over all $v\in\mathbb R^p$:
$$\langle\nu',\nu'\rangle-\langle\lambda,\lambda\rangle=\frac14\int_{B_1}G(x)\int_{\mathbb R^p}D(x,v,2\delta)\,dv\,dx+O(\delta^2\log\tfrac1\delta).\tag{3.5}$$
The mean of $(x\cdot v)^2$ over the sphere $|v|=r$ is $\frac{|x|^2r^2}p$. With $r=|u|\varrho$,
$$\int_{\mathbb R^p}D(x,v,u)\,dv=-S|u|\Big(A_p-\frac{|x|^2}{pt}A_{p+2}\Big),\qquad A_q=\int_0^\infty\Big(1-\frac{\varrho^{q-1}}{(1+\varrho^2)^{(q-1)/2}}\Big)d\varrho .$$
*Value of $A_q$, $q>1$.* Let $c=q-1$, $f(\varrho)=\big(\frac{\varrho^2}{1+\varrho^2}\big)^{c/2}$. Then $1-f=O(\varrho^{-2})$ at infinity and $f'=c\,\varrho^{c-1}(1+\varrho^2)^{-c/2-1}$, so
$$A_q=\int_0^\infty\varrho f'(\varrho)\,d\varrho=c\int_0^\infty\frac{\varrho^c\,d\varrho}{(1+\varrho^2)^{c/2+1}}=\frac c2\,\frac{\Gamma(\frac{c+1}2)\Gamma(\frac12)}{\Gamma(\frac c2+1)}=\sqrt\pi\,\frac{\Gamma(\frac q2)}{\Gamma(\frac{q-1}2)},\qquad A_{p+2}=\frac p{p-1}A_p .$$
Hence $\int D(x,v,2\delta)dv=-2\delta S\,A_p\big(1-\frac{|x|^2}{(p-1)t}\big)$, and (3.5) becomes
$$\langle\nu',\nu'\rangle-\langle\lambda,\lambda\rangle=-\frac\delta2\,S\,A_p\int_{B_1}\Big(1-\frac{|x|^2}{(p-1)t}\Big)G(x)\,dx+O(\delta^2\log\tfrac1\delta)=-\kappa(t)\,\delta+O(\delta^2\log\tfrac1\delta).$$
Together with (3.1), (A), (B) this proves Proposition 3. ∎

**3.5 Proof of Theorem X (a).** Choose $\delta=\delta(p)$ so small that Lemma 2 and Proposition 3 apply and $C\delta\log\frac1\delta<\kappa_0$. By Lemma 2, $\Theta_p$ attains its maximum over $\mathbb R^n\times(0,\infty)$, and every maximum point is $(0,t)$ with $\frac1{p-1}<t\le T_0$. By Proposition 3, $I_p(\nu;0,t)\le-\kappa_0\delta+C\delta^2\log\frac1\delta<0$ there. $\nu$ has growth $p$. **(a) is proved.** ∎

## 4. Theorem X (b): $p-\tau_p<s<p$, with the same measure

Fix $\delta$ and $\nu=\nu_\delta$ from 3.5, let $|\nu|$ be its total mass, $M_0=\max\Theta_p>1$, and let $s\in(p-\frac12,p)$; so $s>1$. $\nu(B(X,r))\le C\min(r^p,1)\le Cr^s$, so $\nu$ has growth $s$. We have
$$\Theta_s(Z,t)=(2\pi t)^{(p-s)/2}\,\Theta_p(Z,t),\qquad\Theta_s(Z,t)\le(2\pi t)^{-s/2}|\nu|.\tag{4.1}$$
**4.1 The maximum is attained.** $\Theta_s>0$ is continuous on $\mathbb R^n\times(0,\infty)$. By (4.1) $\Theta_s\le(2\pi t)^{(p-s)/2}M_0\to0$ as $t\to0$ and $\Theta_s\to0$ as $t\to\infty$, uniformly in $Z$; and for $t$ in a compact subset of $(0,\infty)$, $\Theta_s(Z,t)\to0$ as $|Z|\to\infty$, uniformly in $t$ and in $s\in(p-\frac12,p)$, because $\nu$ has compact support.

**4.2 Maximum points converge.** Let $s_j\uparrow p$ and let $(Z_j,t_j)$ be maximum points of $\Theta_{s_j}$. *Claim:* a subsequence converges to a maximum point of $\Theta_p$. If $(0,t_0)$ is a maximum point of $\Theta_p$, then $\Theta_{s_j}(Z_j,t_j)\ge\Theta_{s_j}(0,t_0)\to M_0>1$. By (4.1) $(2\pi t_j)^{s_j/2}\le|\nu|/\Theta_{s_j}(Z_j,t_j)$, so $t_j$ is bounded. If $t_j\to0$ along a subsequence, then for $2\pi t_j\le1$, $t_j\le\frac1{2\beta}$ we have $\Theta_{s_j}(Z_j,t_j)\le\Theta_p(Z_j,t_j)\le1$ by Lemma 2 (i), a contradiction. So $t_j$ stays in a compact subset of $(0,\infty)$, and by 4.1 $Z_j$ is bounded. For a convergent subsequence $(Z_j,t_j)\to(Z_*,t_*)$, locally uniform convergence $\Theta_s\to\Theta_p$ gives $\Theta_p(Z_*,t_*)\ge M_0$.

**4.3 Continuity of $I$.** $(s,Z_0,t)\mapsto I_s(\nu;Z_0,t)$ is continuous on $(p-\frac12,p]\times\mathbb R^n\times(0,\infty)$: in (1.1) $\mathcal K_s(X,Y)$ is continuous in $(s,Z_0,t)$ for $X\ne Y$, and $|\mathcal K_s|\le\frac12|X-Y|^{1-s}\le\frac12(1+|X-Y|^{1-p})$, which is $\nu\otimes\nu$-integrable; dominated convergence.

**4.4 End of the proof.** If no $\tau_p>0$ as in (b) existed, there would be $s_j\uparrow p$ and maximum points $(Z_j,t_j)$ of $\Theta_{s_j}$ with $I_{s_j}(\nu;Z_j,t_j)\ge0$. By 4.2 and 4.3 $I_p(\nu;Z_*,t_*)\ge0$ at a maximum point $(Z_*,t_*)$ of $\Theta_p$, in contradiction to 3.5. **(b) is proved**; one measure $\nu$ serves for all $s\in(p-\tau_p,p]$. ∎

## 5. Addition (not asked): both sides of $p$, and smooth densities

**Proposition 5.** For every integer $2\le p\le n-1$ there are $\tau>0$ and a function $0\le f\in C_c^\infty(\mathbb R^n)$ such that for every $s$ with $|s-p|<\tau$ the measure $f\,dx$ has growth $s$, its density $\Theta_s$ attains its maximum over $\mathbb R^n\times(0,\infty)$, and $I_s<0$ at every maximum point.

*Proof.* Let $\nu,M_0$ be as in section 4, $\rho_\eta$ a smooth probability density on $\mathbb R^n$ supported in $B(0,\eta)$, $\nu^\eta=\nu*\rho_\eta=f_\eta\,dx$, $0<\eta\le1$.
*Step 1: $s=p$, $\eta\to0$.* $\Theta_p(\nu^\eta;\cdot,t)=\Theta_p(\nu;\cdot,t)*\rho_\eta$. So $\Theta_p(\nu^\eta)\le1$ for $t\le\frac1{2\beta}$, $\Theta_p(\nu^\eta)\to\Theta_p(\nu)$ locally uniformly, $\Theta_p(\nu^\eta;Z,t)\le(2\pi t)^{-p/2}|\nu|$, and $\Theta_p(\nu^\eta;Z,t)\to0$ for $|Z|\to\infty$ uniformly in $\eta$ and in $t$ from compact sets. As in 4.1 and 4.2 the maximum of $\Theta_p(\nu^\eta)$ is attained and $>1$ for small $\eta$, and maximum points $(Z_\eta,t_\eta)$ accumulate for $\eta\to0$ only at maximum points of $\Theta_p(\nu)$. The measures $\nu^\eta$, being averages of translates of $\nu$, satisfy $\nu^\eta(B(X,r))\le C_1r^p$ with the constant $C_1$ of $\nu$, so $\iint_{|X-Y|<\rho}|X-Y|^{1-p}d\nu^\eta d\nu^\eta\le C\rho|\nu|$ uniformly in $\eta$; multiplied by a continuous cut-off function of $|X-Y|/\rho$ that vanishes near $0$ and is $1$ on $[1,\infty)$ the kernel is continuous and bounded, locally uniformly in $(Z_0,t)$, and $\nu^\eta\otimes\nu^\eta\to\nu\otimes\nu$ weakly with supports in a fixed compact set. Hence $I_p(\nu^\eta;Z_\eta,t_\eta)\to I_p(\nu;Z_*,t_*)<0$ along subsequences. So we can fix $\eta$ such that $M_1:=\max\Theta_p(\nu^\eta)>1$ and $I_p(\nu^\eta)<0$ at every maximum point.
*Step 2: $s\to p$, $\eta$ fixed.* Let $f=f_\eta$, $F=\max(1,\|f\|_\infty)$, $|s-p|<\frac12$ (so $1<s<n$). $f\,dx$ is finite with bounded density, so it has growth $s$ for every $0<s\le n$. Put $T=(2\pi t)^{1/2}$. $\Theta_n\le\|f\|_\infty$ gives $\Theta_p\le FT^{n-p}$. For $s>p$ and $t\le\frac1{2\beta}$ therefore $\Theta_s=T^{-(s-p)}\Theta_p\le T^{-(s-p)}\min(1,FT^{n-p})$, which tends to $0$ as $t\to0$ and is $\le F^{(s-p)/(n-p)}$ (consider $FT^{n-p}\le1$ and $\ge1$ separately; $0<s-p<n-p$). As $s\downarrow p$ this bound tends to $1<M_1$. For $s<p$ and $t\le\frac1{2\beta}$, $\Theta_s\le T^{p-s}\le\max(1,(\pi/\beta)^{(p-s)/2})\to1$, and $\Theta_s\to0$ for $t\to0$. So the maximum of $\Theta_s$ is attained for $s$ near $p$, and the argument of 4.2 applies for $s_j\to p$ from both sides ($\Theta_{s_j}(Z_j,t_j)\ge\Theta_{s_j}(Z_1',t_1')\to M_1$ for a maximum point $(Z_1',t_1')$ of $\Theta_p(\nu^\eta)$ excludes $t_j\le\frac1{2\beta}$ for large $j$). Continuity of $I_s$ as in 4.3, with the majorant $\frac12(1+|X-Y|^{\frac12-p})$, integrable because $f$ is bounded with compact support and $p-\frac12<n$. Conclude as in 4.4. ∎

## 6. Remarks (not part of the proofs)

**6.1 Where $p\ge2$ is used.** Only in $A_p=\sqrt\pi\,\Gamma(\frac p2)/\Gamma(\frac{p-1}2)>0$. For $p=1$ one has $A_1=0$, $A_3=\frac\pi2$, and the first-order term is $+\frac\delta2S\frac{A_3}t\int_{B_1}|x|^2G\,dx>0$: the construction gives no counterexample for $s=1$.

**6.2 Mechanism (heuristic).** Let $E=\frac12\iint|X-Y|^{1-p}d\nu d\nu$. Along the flow of $V(X)=Xe^{-|X|^2/2t}$ one has $\frac{dE}{d\varepsilon}=-(p-1)I$. Splitting a piece of a $p$-plane into two sheets at distance $2\delta$ lowers $E$ by (const)·(area density)·$\delta$ per unit mass. Near the centre the flow is a dilation; a dilation by the factor $\ell$ changes this gain by $\ell^{-p}\cdot\ell$, so for $p\ge2$ the gain gets smaller, $E$ increases along the flow, and $I<0$. In $\Theta$ the splitting costs only the second-order factor $e^{-\delta^2/2t}$, which the additional mass $\beta\delta^2$ compensates.

**6.3 Numerical checks** (one core; they decided nothing in the proof). Quadrature of (1.1) with the full kernel (angular integrals exact: elliptic integrals for $p=2$, elementary for $p=3$), without any expansion.
(a) $(I-I_{\text{flat disc}})/\delta$ for $p=2$, $t=2.127$: $-5.1836$, $-6.1460$, $-6.4752$ for $\delta=0.05,0.02,0.01$; limit $-\kappa=-6.8087$. For $p=3$, $t=1.2$: $-18.9495$, $-22.3183$, $-23.4891$; $-\kappa=-24.6855$. The difference to $-\kappa$ is about $33.4\,\delta$ and $120\,\delta$ down to $\delta=0.0025$ (so the logarithm in Proposition 3 is probably not needed).
(b) Flat disc, $R=40$: $4.4741$ ($p=2$) and $7.8167$ ($p=3$); first-order value $S\,t(2\pi t)^{p/2}/R$: $4.4651$, $7.8050$.
(c) The measure (0.1) itself, $p=2$, at the maximum point $t=2.1277$: $I=-0.0514$ for $\delta=0.02$, $R=2500$, and $I=-0.0469$ for $\delta=0.01$, $R=10^4$; $\max\Theta-1=2.2\cdot10^{-5}$ and $5.5\cdot10^{-6}$.
(d) $\Theta$ on a grid in $(z,\zeta,t)$, $p=2$, $\delta=0.3,0.1,0.03$: the maximum is at $z=0$, $\zeta=0$, $t\approx2.13$–$2.23$; for $t\le\frac1{2\beta}$ no value above $1$ (up to $10^{-10}$).

**6.4 Points for an auditor.** (1) The symmetrisation in Lemma 1 and the compact support: no principal value at infinity is needed. (2) Lemma 2, case $t\le\delta^2$. (3) The sign and the value of $\int D\,dv$ in 3.4, in particular the factor $1-\frac{|x|^2}{(p-1)t}$ and its relation to $t>\frac1{p-1}$ from Lemma 2.

**6.5 Not treated.** Explicit $\tau_p$ (heuristically, for the measure (0.1) it is at most of order $\delta^2/\log\frac1\delta$: for larger $p-s$ the factor $(2\pi t)^{(p-s)/2}$ in (4.1) moves the maximum to large $t$, where the flat disc dominates); exponents $s$ away from the integers $2,\dots,n-1$; $s$ near $n$; uniqueness of the maximum point.
