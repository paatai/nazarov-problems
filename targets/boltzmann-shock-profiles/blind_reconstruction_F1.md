Curated by Paata Ivanisvili

# Blind reconstruction F1 (N183, statement F: every shock profile for hard spheres)

Statements file: `blind_statements_F.md`, md5 155e0d97f6aedf95437cec119e8be710. Wednesday-night run of 22 December 2026, started 16:20 PT. **Level 1 for all claims**: the hints file was not opened. FIRST VERSION; the proofs are being written out.

## 0. Verdicts

| Claim | Verdict | Level |
|---|---|---|
| F1 (moments) | **VALID**, own proof | 1 |
| F2 (Gaussian bound) | **VALID**, own proof | 1 |
| F3 (collision frequency) | **VALID**, own proof | 1 |
| F4 (density) | **VALID**, own proof | 1 |
| F5 (constants) | **VALID**, own proof, with (K) | 1 |

## Route (fixed in writing before any hint could be opened)

Units a = P = j = 1. r = |v|², ρ ≥ 1, 1 < E < 25/16, so m₃ ≥ 1.
1. T_n(x) = ∫ξ(|v|²−n)₊ f dv = E − ∫ξ min(|v|²,n) f dv. For hard spheres |v'|² is uniformly distributed on an interval, and this gives T_n' ≤ −(ρ/4)∫|v| n(1−n/r)₊ f + C∫_{r≥n/2}|v|f. No moment of order > 2 is needed for this.
2. "No flux from infinite speed": sup_x|T_n(x)| → 0 as n → ∞. Here the behaviour at x = ±∞ is used, by an argument on long intervals.
3. T_n' ≤ −(1/8)|T_n − T_{2n}| + error: exponential growth in one direction if T_n is too large. So sup|T_n| ≤ sup|T_{2n}| + error, and by iteration sup|T_n| decays faster than every power of n. This gives all moments in the mean over unit intervals.
4. From the mean to every x: Duhamel's formula; for |ξ| ≤ 1/2, |v| ≥ 1 the symmetry gives ν ≥ ρ|v_⊥|, and the marginal of Q⁺ in ξ is at most ∫∫ f f_*.
5. F2: the same scheme with partial sums of exp(λ|v|²) and a continuity argument in λ.
6. F3: if ν(x,v) is small, f is concentrated at (1,0,0), and then E = 1.
7. F4, F5: D(f) ≥ cρ log(ρ/C), so ρ is uniformly equi-integrable; Duhamel's formula with the splitting |ξ| > |v_⊥|, |ξ| ≤ |v_⊥| bounds ρ. The entropy inequality for ∫D follows with (K).

## 1. Units, elementary facts, weak form

By the substitution in the statements file we may assume $a=P=j=1$. Then $T_\pm=u_\pm-u_\pm^2$, $\rho_\pm=1/u_\pm$, $E=u_\pm^2+5T_\pm=5u_\pm-4u_\pm^2$, and $u_-^2>\frac53T_-$ means $\frac58<u_-<1$. Hence $1<E<\frac{25}{16}$.

*Notation.* $r=|v|^2$, $r_*=|v_*|^2$, $S=r+r_*$, $g=v-v_*$; $m_s(x)=\int|v|^sf(x,v)dv$, $\rho=m_0$; $a_n(x)=\int_{r\ge n}|v|f\,dv$. $C$ depends only on $C_2$ (and on $s$, $q$ if these occur). "For every $x$" refers to the representative of $f$ for which $f(\cdot,v)$ is continuous for a.e. $v$; by Fatou's lemma every bound $\int\varphi f(x,v)dv\le A$, $\varphi\ge0$ continuous, that holds for a.e. $x$ holds for every $x$.

For a.e. $x$ we have
$$\rho\ge1,\qquad 1\le m_2\le C_2,\qquad m_3\ge E\ge1,\qquad m_1\le(\rho C_2)^{1/2}\le C_2^{1/2}\rho .\tag{1.1}$$
Indeed $1=(\int\xi f)^2\le\rho\int\xi^2f=\rho$, $m_2\ge\int\xi^2f=1$, and $E=\int\xi|v|^2f\le m_3$. Moreover $a_n\le n^{-1/2}C_2$.

**Energy after a collision.** $|v'|^2=\frac S2+\frac12|g||v+v_*|\cos\vartheta$, and $\cos\vartheta$ is uniformly distributed on $[-1,1]$ for the normalized measure $d\sigma$. So $|v'|^2$ and $|v'_*|^2=S-|v'|^2$ are uniformly distributed on $[\frac S2-W,\frac S2+W]$, $W=\frac12|g||v+v_*|\le\frac S2$ (because $|g|^2+|v+v_*|^2=2S$). For a function $\psi$ of $r$ let
$$B_\psi(v,v_*)=\int\{\psi(|v'|^2)+\psi(|v'_*|^2)\}d\sigma-\psi(r)-\psi(r_*)=\frac1W\int_{S/2-W}^{S/2+W}\psi\,dy-\psi(r)-\psi(r_*).$$
The mean of a convex function over an interval with a fixed centre increases with the length. So
$$B_\psi\le\frac2S\int_0^S\psi(y)dy-\psi(r)-\psi(r_*)\qquad(\psi\text{ convex}),\qquad B_\psi=0\ \ (\psi(y)=y).\tag{1.2}$$

**Lemma 1 (weak form).** Let $\psi$ be measurable with $\psi\ge0$ and $\int\psi(|v|^2)(Q^++Q^-)(\cdot,v)dv\in L^1_{loc}(\mathbb R)$, and let $\int|\xi|\psi f(x,v)dv<\infty$ for one $x$. Then $\Phi(x)=\int\xi\psi(|v|^2)f(x,v)dv$ is finite for every $x$, locally absolutely continuous, and $\Phi'=\frac12\iint|g|ff_*B_\psi\,dvdv_*$ a.e. This applies to $\psi=\min(r,n)$ for every $n>0$.
*Proof.* For a.e. $v$ and all $x,x'$: $\xi f(x,v)-\xi f(x',v)=\int_{x'}^x(Q^+-Q^-)(y,v)dy$. Multiply by $\psi$, integrate in $v$ (Fubini) and symmetrize. For $\psi=\min(r,n)=:\chi_n$: $|v|\chi_n\le n^{1/2}r$, so $\int\chi_nQ^-\le\iint(|v|+|v_*|)\chi_n(r)ff_*\le\rho n^{1/2}C_2+m_1C_2\le C_n\rho$. As $|v'|^2\le S$ and $\chi_n(S)\le\chi_n(r)+\chi_n(r_*)$, $\int\chi_nQ^+\le2\int\chi_nQ^-$. And $\rho\in L^1_{loc}$. $\square$

**The truncated energy flux.** For $n>0$ let
$$T_n(x)=E-\int\xi\min(|v|^2,n)f(x,v)dv .$$
$T_n$ is locally absolutely continuous, $|T_n|\le E+C_2n^{1/2}$ on $\mathbb R$, and for a.e. $x$, by hypothesis 1, $T_n(x)=\int\xi(|v|^2-n)_+f\,dv$, with an absolutely convergent integral. Let
$$d_n(r)=n\Bigl(1-\frac nr\Bigr)_+ .$$

**Lemma 2.** For $n\ge8C_2$ and a.e. $x$
$$T_n'\le-\frac\rho4\int|v|\,d_n(|v|^2)f\,dv+2C_2\,a_{n/2}.\tag{1.3}$$
*Proof.* By Lemma 1 and (1.2) for $y$ and for $\psi=(r-n)_+=r-\chi_n$, $T_n'=\frac12\iint|g|ff_*B_\psi$, and
$$B_\psi\le\frac{(S-n)_+^2}S-(r-n)_+-(r_*-n)_+ .$$
Let $r_*\le r$. If $S\le n$, then $B_\psi\le0$. If $S>n\ge r$, then $r\ge\frac n2$ and $B_\psi\le S-n\le r_*$. If $r>n$, then $\frac{(S-n)^2}S=S-2n+\frac{n^2}S$ gives $B_\psi\le r_*-(r_*-n)_+-n+\frac{n^2}S\le r_*-d_n(r)$. So always
$$B_\psi\le-d_n(r)+r_*\mathbf 1_{\{r\ge n/2\}}\qquad(r_*\le r).\tag{1.4}$$
Hence $T_n'\le-\iint_{r_*\le r}|g|ff_*d_n(r)+\iint_{r_*\le r,\,r\ge n/2}|g|ff_*r_*$. In the second integral $|g|\le2|v|$, so it is at most $2m_2a_{n/2}\le2C_2a_{n/2}$. In the first one we keep only $r\ge n$, $|v_*|\le\frac12|v|$. There $|g|\ge\frac12|v|$, and the mass of $\{|v_*|\le\frac12|v|\}$ is at least $\rho-\frac{4C_2}r\ge\rho-\frac{4C_2}n\ge\frac\rho2$. $\square$

We shall use, for $r\ge0$,
$$d_n(r)\ge\tfrac n2\ (r\ge2n),\qquad(r-n)_+-(r-2n)_+\le2d_n(r).\tag{1.5}$$
(The second one: for $n<r\le2n$ the quotient of the two sides is $\frac r{2n}\le1$; for $r>2n$ the left side is $n$ and the right side at least $n$.) So for a.e. $x$
$$|T_n-T_{2n}|\le2\int|v|d_n(|v|^2)f\,dv .\tag{1.6}$$

## 2. The energy flux at high speeds

**Lemma 3 (growth argument).** Let $c>0$, let $G$ be bounded and locally absolutely continuous on $\mathbb R$, $h\le\bar h$ measurable, $\epsilon\ge0$ with $\int_x^{x+1}\epsilon\le\bar\epsilon$ for all $x$, and $G'\le-c|G-h|+\epsilon$ a.e. Then $G\le\bar h+\bar\epsilon/(1-e^{-c})$ on $\mathbb R$. If $h\ge\underline h$ instead, then $G\ge\underline h-\bar\epsilon/(1-e^{-c})$.
*Proof.* Let $y(s)=G(x_0-s)-\bar h$ and suppose $y(0)>\bar\epsilon/(1-e^{-c})$. As long as $y>0$ we have $|G-h|\ge y$ and $y'(s)\ge cy(s)-\epsilon(x_0-s)$, so $e^{-cs}y(s)\ge y(0)-\int_0^se^{-ct}\epsilon(x_0-t)dt\ge y(0)-\bar\epsilon\sum_{k\ge0}e^{-ck}=:\kappa>0$. Hence $y$ stays positive for all $s\ge0$ and $y(s)\ge\kappa e^{cs}$, a contradiction. The second claim is proved in the same way with $y(s)=\underline h-G(x_0+s)$. $\square$

**Lemma 4 (no energy flux from infinite speed).** $\sup_{x\in\mathbb R}|T_n(x)|\to0$ as $n\to\infty$.

*Proof.* Suppose that $\sup_xT_{M}(x)>3\eta>0$ for a sequence $M=M_i\to\infty$, and let $T_{M_i}(x_i)\ge3\eta$. ($C$ and the rates below may depend on $f$ only where this is said.)

(a) *$T_M$ stays large on a long interval.* By (1.5) $a_{M/2}\le\frac8M\int|v|d_{M/4}(|v|^2)f$. So with $\kappa_M=64C_2/M$, (1.3) for $M$ and for $M/4$ and $\rho\ge1$ show for $V=T_M+\kappa_MT_{M/4}$
$$V'\le\kappa_M\frac\rho4\int|v|d_{M/4}f+\kappa_MT_{M/4}'\le2C_2\kappa_M\,a_{M/8}\le CM^{-3/2}.$$
Since $|V-T_M|\le\kappa_M(E+C_2M^{1/2})\le CM^{-1/2}$, we get $T_M\ge2\eta$ on $I_i=[x_i-M_i,x_i]$ for large $i$.

(b) *$T_n$ is small at most points.* Let $\tau_n^\pm=\int\xi(|v|^2-n)_+M_\pm dv$. By hypothesis 1 for $f$ and for $M_\pm$, $T_n(x)-\tau_n^\pm=-\int\xi\min(|v|^2,n)(f-M_\pm)dv$, and for $L\ge1$ this is at most $Ln\|f(x,\cdot)-M_\pm\|_{L^1}+\frac nL(m_2(x)+\int|v|^2M_\pm)$. So by hypothesis 4, for fixed $n$ and $\epsilon>0$, the measure of $\{x\in[y,y+1]:|T_n(x)-\tau^\pm_n|>\epsilon\}$ tends to $0$ as $y\to\pm\infty$. Fix $n\ge8C_2$ so large that $|\tau_n^\pm|\le\frac\eta2$ (and see (c)). As $|I_i|\to\infty$, the set of the $x\in I_i$ with $T_n(x)\le\eta$ has a measure of at least $\frac12M_i$ for large $i$.

(c) *Contradiction.* At the points in (b) $T_M-T_n\ge\eta$. As $T_n-T_M=\int\xi\{\min(|v|^2,M)-\min(|v|^2,n)\}f$, we have
$$\int_{I_i}Y\,dx\ge\tfrac12\eta M_i,\qquad Y(x)=\int|v|\,(\min(|v|^2,M)-n)_+f\,dv .$$
Let $k_i$ be the smallest integer with $2^{k_i}n\ge M_i$ and $U=\sum_{k=0}^{k_i}T_{2^kn}$. We have $\sum_{k=0}^{k_i}d_{2^kn}(r)\ge\frac18(\min(r,M)-n)_+$: for $n<r<2n$ already $d_n(r)\ge\frac12(r-n)$; for $r\ge2n$ take the largest $k\le k_i$ with $2^{k+1}n\le r$; then $d_{2^kn}(r)\ge2^{k-1}n$, and $2^kn\ge\min(\frac r4,M)$. So (1.3), $\rho\ge1$ and $a_m\le C_2m^{-1/2}$ give
$$U'\le-\frac1{32}Y+2C_2\sum_{k\ge0}a_{2^{k-1}n}\le-\frac1{32}Y+C_3n^{-1/2}.$$
Moreover $|U|\le\sum_{k\le k_i}(E+C_2(2^kn)^{1/2})\le C(\log M_i+M_i^{1/2})$. Integration over $I_i$ yields $\frac12\eta M_i\le\int_{I_i}Y\le C(\log M_i+M_i^{1/2})+32C_3n^{-1/2}M_i$. We divide by $M_i$ and let $i\to\infty$: $\eta\le64C_3n^{-1/2}$. If $n$ was chosen larger than $(64C_3/\eta)^2$, this is a contradiction.

If $\inf_xT_{M_i}<-3\eta$, the same proof works to the right of $x_i$: $T_M\le-2\eta$ on $[x_i,x_i+M_i]$, $T_n\ge-\eta$ at most points, and again $Y\ge\eta$ there. $\square$

*Remark.* Lemma 4 is the only place where the behaviour of $f$ at $\pm\infty$ is used in F1–F3. It excludes solutions that transport energy from $x=-\infty$ with particles whose speed tends to $\infty$ as $x\to-\infty$; such particles carry a flux of energy but no energy density.

**Proposition 5.** For every $q>0$ there are $C_q$ and $n_q$, depending only on $q$ and $C_2$, with
$$\sup_x|T_n(x)|+\sup_x\int_x^{x+1}\rho\int|v|\,d_n(|v|^2)f\,dv\,dy\le C_qn^{-q}\qquad(n\ge n_q).\tag{2.1}$$
*Proof.* Let $t_n=\sup_x|T_n|$ and $e_n=\sup_x\int_x^{x+1}2C_2a_{n/2}dy$. By (1.3), (1.6) and $\rho\ge1$, $T_n'\le-\frac18|T_n-T_{2n}|+2C_2a_{n/2}$ for $n\ge8C_2$, and $T_n$ is bounded. Lemma 3 with $h=T_{2n}$ gives $t_n\le t_{2n}+Ce_n$. We iterate and use Lemma 4:
$$t_n\le C\sum_{j\ge0}e_{2^jn}.\tag{2.2}$$
Integrating (1.3) for $m\ge8C_2$ over $[x,x+1]$ we get
$$\int_x^{x+1}\frac\rho4\int|v|d_mf\,dv\,dy\le2t_m+e_m .\tag{2.3}$$
As $2C_2a_{n/2}\le\frac{64C_2}n\cdot\frac\rho4\int|v|d_{n/4}f$ (see (a) above), (2.3) for $m=\frac n4$ gives
$$e_n\le\frac{64C_2}n\bigl(2t_{n/4}+e_{n/4}\bigr)\qquad(n\ge32C_2).\tag{2.4}$$
We start with $e_n\le Cn^{-1/2}$, so $t_n\le Cn^{-1/2}$ by (2.2). If $e_n+t_n\le Cn^{-q}$ for large $n$, then $e_n\le Cn^{-q-1}$ by (2.4) and $t_n\le Cn^{-q-1}$ by (2.2). So all powers are reached, and (2.3) completes the proof. $\square$

## 3. F1: all moments

**Proposition 6 (mean over unit intervals).** For every $s\ge0$: $\sup_x\int_x^{x+1}\rho(y)\,(1+m_s(y))\,dy\le C_s$.

*Proof.* Let $n_1=n_q$ for $q=s+4$. By (1.5), $\int_{r\ge2n}|v|f\le\frac2n\int|v|d_nf$, so (2.1) gives $\sup_x\int_x^{x+1}\rho\,a_n\,dy\le C_qn^{-q-1}$ for $n\ge2n_1$, and after multiplication by $n^{s/2}$ and integration in $n$
$$\sup_x\int_x^{x+1}\rho\int_{r\ge2n_1}|v|^{s+1}f\,dv\,dy\le C_s .\tag{3.1}$$
The remaining part of $\rho m_{s+1}$ is at most $C_s\rho m_2\le C_s\rho$ for $s\ge1$. So it is enough to bound $\int_x^{x+1}\rho$. We already know that $\rho m_5\in L^1_{loc}$.

Let $F(x)=\int\xi|v|^4f\,dv$. As $r^2=2\int_0^\infty(r-n)_+dn$, $F=2\int_0^\infty T_n\,dn$ for a.e. $x$, and $|F|\le C$ by $|T_n|\le E+C_2n^{1/2}$ and (2.1). Lemma 1 applies to $\psi=r^2$, since $\int|v|^4(Q^++Q^-)dv\le C(\rho m_5+m_1m_4)\in L^1_{loc}$. By (1.2) $B_\psi\le\frac23S^2-r^2-r_*^2=-\frac13(r^2+r_*^2)+\frac43rr_*$. With $\int|v-v_*|f_*dv_*\ge\rho|v|-m_1$ we get
$$F'\le-\tfrac13(\rho m_5-m_1m_4)+\tfrac43m_2m_3 .$$
By (1.1) and Hölder's inequality $m_4\le m_2^{1/3}m_5^{2/3}$, $m_3\le m_2^{2/3}m_5^{1/3}$, so $m_1m_4\le C\rho^{1/2}m_5^{2/3}\le C(\rho m_5)^{2/3}$ and $m_2m_3\le C(\rho m_5)^{1/3}$. Hence $F'\le-\frac16\rho m_5+C$ and $\int_x^{x+1}\rho m_5\le C$. Finally $1\le m_3\le m_2^{2/3}m_5^{1/3}$ gives $m_5\ge C_2^{-2}$, so $\int_x^{x+1}\rho\le C$. $\square$

**Lemma 7 (two facts on the gain term).** Let $w:[0,\infty)\to[0,\infty)$ be increasing.
(a) For a.e. $y$ and a.e. $\eta\in\mathbb R$: $\displaystyle\int_{\mathbb R^2}w(|v|^2)Q^+(y,\eta,v_\perp)\,dv_\perp\le\iint f(y,v)f(y,v_*)\,w(|v|^2+|v_*|^2)\,dv\,dv_*$.
(b) For a.e. $y$ and all $v$: $\nu(y,v):=\int|v-v_*|f(y,v_*)dv_*\ge\rho(y)|v_\perp|$.
*Proof.* (a) The $\xi$-component of $v'$ is $\frac{\xi+\xi_*}2+\frac{|g|}2\sigma_1$, and $\sigma_1$ is uniformly distributed on $[-1,1]$. So for $h\ge0$ on $\mathbb R$, $\int h(\xi')d\sigma\le|g|^{-1}\int_{\mathbb R}h$. Hence $\int h(\eta)\{\int wQ^+dv_\perp\}d\eta=\iint|g|ff_*\int w(|v'|^2)h(\xi')d\sigma\le\int h\cdot\iint ff_*w(S)$. (b) $f$ is symmetric, so $\int(v_*)_\perp f_*dv_*=0$ and $\nu\ge|\int(v-v_*)_\perp f_*dv_*|=\rho|v_\perp|$. $\square$

*Duhamel's formula.* For a.e. $v$ with $\xi>0$ and all $x$, $\delta>0$
$$f(x,v)=f(x-\delta,v)\,e^{-\frac1\xi\int_{x-\delta}^x\nu(z,v)dz}+\int_{x-\delta}^x\frac{Q^+(y,v)}\xi\,e^{-\frac1\xi\int_y^x\nu(z,v)dz}\,dy ,\tag{3.2}$$
because $\nu(\cdot,v)\le\rho|v|+m_1\in L^1_{loc}$; for $\xi<0$ the same holds with $x+\delta$ and $|\xi|$.

**Proof of F1.** For $s=2$ the claim is hypothesis 2. Let $s>2$.

*Step 1: $G_s(x):=\int|\xi||v|^sf(x,v)dv\le C_s$ for every $x$.* For a.e. $v$ and $x'\in[x-1,x]$: $|\xi|f(x,v)\le|\xi|f(x',v)+\int_{x-1}^x(Q^++Q^-)(y,v)dy$. As $|v'|^2\le S$, $\int|v|^s(Q^++Q^-)dv\le C_s\iint|g|ff_*(|v|^s+|v_*|^s)\le C_s\rho(m_{s+1}+m_s)$, by $m_1\le C\rho$. So Proposition 6 gives $G_s(x)\le G_s(x')+C_s$; we take the mean over $x'$ and use $\int_{x-1}^xm_{s+1}\le C_s$.

*Step 2.* We have $m_s(x)\le\int_{|v|\le1}|v|^2f+2G_s(x)+\int_{|v|>1,|\xi|\le1/2}|v|^sf(x,v)dv$. We bound the last integral, over $\xi>0$ (for $\xi<0$ in the same way). Here $|v_\perp|^2\ge|v|^2-\frac14\ge\frac34$, so $\nu(y,v)\ge\theta\rho(y)$ with $\theta=\frac{\sqrt3}2$. In (3.2) with $\delta=1$ the first exponential is at most $e^{-\theta/\xi}\le\xi/\theta$, since $\int_{x-1}^x\rho\ge1$; so the first term contributes at most $\theta^{-1}G_s(x-1)\le C_s$. For the second term let $\tau(y)=\int_y^x\rho$. By Lemma 7(a) with $w(r)=r^{s/2}$ it contributes at most
$$\int_{x-1}^xC_s\,\rho(y)m_s(y)\,\ell(\tau(y))\,dy,\qquad\ell(\tau)=\int_0^{1/2}e^{-\theta\tau/\xi}\frac{d\xi}\xi=\int_{2\theta\tau}^\infty e^{-z}\frac{dz}z .$$
$\ell\in L^2(0,\infty)$, $m_s^2\le m_2m_{2s-2}$, and $\rho\,dy=-d\tau$. By the Cauchy–Schwarz inequality the integral is at most
$$C_s\Bigl(\int_{x-1}^x\rho\,m_{2s-2}\,dy\Bigr)^{1/2}\Bigl(\int_0^\infty\ell^2d\tau\Bigr)^{1/2}\le C_s .\qquad\square$$

So F1 is proved, with $C_s$ depending only on $s$ and $C_2$. Hypothesis 3 on $\int D$ was not used.
