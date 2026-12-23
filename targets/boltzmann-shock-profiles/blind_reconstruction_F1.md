Curated by Paata Ivanisvili

# Blind reconstruction F1 (N183, statement F: every shock profile for hard spheres)

Statements file: `blind_statements_F.md`, md5 155e0d97f6aedf95437cec119e8be710. Tuesday, 22 December 2026, started 16:20 PT. **Level 1 for all claims**: the hints file was not opened. All proofs are complete and self-contained; (K) is used only in F5. No correction of the statements is necessary. Section 8 contains an addition: under (H) alone $\rho$ is bounded, so F4 and F5 hold without the hypothesis $\rho\in L^2_{loc}$.

## 0. Verdicts

| Claim | Verdict | Level |
|---|---|---|
| F1 (moments) | **VALID**, own proof | 1 |
| F2 (Gaussian bound) | **VALID**, own proof | 1 |
| F3 (collision frequency) | **VALID**, own proof | 1 |
| F4 (density) | **VALID**, own proof; the hypothesis $\rho\in L^2_{loc}$ is not necessary (Theorem 14) | 1 |
| F5 (constants) | **VALID**, own proof, with (K); also under (H) alone | 1 |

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

Hypothesis 1 is read as usual: for a.e. $x$ the three integrals converge absolutely (without a bound for $\int|\xi||v|^2f$).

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

**Proposition 6 (mean over unit intervals).** For every $s\ge2$: $\sup_x\int_x^{x+1}\rho(y)\,(1+m_s(y))\,dy\le C_s$.

*Proof.* Let $s\ge1$ and $n_1=n_q$ for $q=s+4$; we prove the claim for $m_{s+1}$. By (1.5), $\int_{r\ge2n}|v|f\le\frac2n\int|v|d_nf$, so (2.1) gives $\sup_x\int_x^{x+1}\rho\,a_n\,dy\le C_qn^{-q-1}$ for $n\ge2n_1$, and since $r^{s/2}=(2n_1)^{s/2}+\frac s2\int_{2n_1}^rn^{s/2-1}dn$ for $r\ge2n_1$, multiplication by $n^{s/2-1}$ and integration over $n\ge2n_1$ give
$$\sup_x\int_x^{x+1}\rho\int_{r\ge2n_1}|v|^{s+1}f\,dv\,dy\le C_s .\tag{3.1}$$
The remaining part of $\rho m_{s+1}$ is at most $C_s\rho m_2\le C_s\rho$. So it is enough to bound $\int_x^{x+1}\rho$. We already know that $\rho m_5\in L^1_{loc}$.

Let $F(x)=\int\xi|v|^4f\,dv$. As $r^2=2\int_0^\infty(r-n)_+dn$, $F=2\int_0^\infty T_n\,dn$ for a.e. $x$, and $|F|\le C$ by (2.1) (for $n\ge n_2$) and $|T_n|\le E+C_2n^{1/2}$ (for $n\le n_2$). Lemma 1 applies to $\psi=r^2$, since $\int|v|^4(Q^++Q^-)dv\le C(\rho m_5+m_1m_4)\in L^1_{loc}$. By (1.2) $B_\psi\le\frac23S^2-r^2-r_*^2=-\frac13(r^2+r_*^2)+\frac43rr_*$. With $\int|v-v_*|f_*dv_*\ge\rho|v|-m_1$ we get
$$F'\le-\tfrac13(\rho m_5-m_1m_4)+\tfrac43m_2m_3 .$$
By (1.1) and Hölder's inequality $m_4\le m_2^{1/3}m_5^{2/3}$, $m_3\le m_2^{2/3}m_5^{1/3}$, so $m_1m_4\le C\rho^{1/2}m_5^{2/3}\le C(\rho m_5)^{2/3}$ and $m_2m_3\le C(\rho m_5)^{1/3}$. Hence $F'\le-\frac16\rho m_5+C$ and $\int_x^{x+1}\rho m_5\le C$. Finally $1\le m_3\le m_2^{2/3}m_5^{1/3}$ gives $m_5\ge C_2^{-2}$, so $\int_x^{x+1}\rho\le C$. $\square$

**Lemma 7 (two facts on the gain term).** Let $w:[0,\infty)\to[0,\infty)$ be increasing.
(a) For a.e. $y$ and a.e. $\zeta\in\mathbb R$: $\displaystyle\int_{\mathbb R^2}w(\zeta^2+|v_\perp|^2)\,Q^+(y,\zeta,v_\perp)\,dv_\perp\le\iint f(y,v)f(y,v_*)\,w(|v|^2+|v_*|^2)\,dv\,dv_*$.
(b) For a.e. $y$ and all $v$: $\nu(y,v):=\int|v-v_*|f(y,v_*)dv_*\ge\rho(y)|v_\perp|$.
*Proof.* (a) The $\xi$-component of $v'$ is $\frac{\xi+\xi_*}2+\frac{|g|}2\sigma_1$, and $\sigma_1$ is uniformly distributed on $[-1,1]$. So for $h\ge0$ on $\mathbb R$, $\int h(\xi')d\sigma\le|g|^{-1}\int_{\mathbb R}h$. Hence $\int h(\zeta)\{\int wQ^+dv_\perp\}d\zeta=\iint|g|ff_*\int w(|v'|^2)h(\xi')d\sigma\le\int h\cdot\iint ff_*w(S)$. (b) $f$ is symmetric, so $\int(v_*)_\perp f_*dv_*=0$ and $\nu\ge|\int(v-v_*)_\perp f_*dv_*|=\rho|v_\perp|$. $\square$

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

## 4. F2: the Gaussian bound

For $n\ge2$ let $p_n(z)=\sum_{k=1}^n\frac{z^k}{k!}$ and $q_n(z)=p_n(z)-z=\sum_{k=2}^n\frac{z^k}{k!}$, $z\ge0$. Fix $n$; all constants below are independent of $n$. For $0<\lambda\le1$ let
$$I(x)=\int p_n(\lambda|v|^2)f\,dv,\quad J(x)=\int q_n(\lambda|v|^2)f\,dv,\quad X(x)=\int|v|\,q_n(\lambda|v|^2)f\,dv .$$
By F1 these are bounded functions of $x$ (with bounds that depend on $n$), and $\sup_xI$ is a continuous function of $\lambda$ that tends to $0$ as $\lambda\to0$, because $I=\sum_{k\le n}\lambda^km_{2k}(x)/k!$ and $m_{2k}(x)\le C_{2k}$.

**Lemma 8.** Let $z_1=\lambda r$, $z_2=\lambda r_*$. Then
$$\int p_n(\lambda|v'|^2)d\sigma\le\sum_{k=1}^n\frac{z_1^k+z_2^k}{(k+1)!}+\frac{p_n(z_1)p_n(z_2)}{z_1+z_2},\tag{4.1}$$
$$B_\psi\le-\tfrac13\bigl(q_n(z_1)+q_n(z_2)\bigr)+\frac{2\,p_n(z_1)p_n(z_2)}{z_1+z_2}\qquad\text{for }\psi(r)=p_n(\lambda r).\tag{4.2}$$
*Proof.* $p_n$ is convex, so by (1.2) the left side of (4.1) is at most $\frac1S\int_0^Sp_n(\lambda y)dy=\frac1z\sum_{l=2}^{n+1}\frac{z^l}{l!}$, $z=z_1+z_2$. We insert $\frac{z^l}{l!}=\sum_{i+j=l}\frac{z_1^iz_2^j}{i!j!}$. The terms with $j=0$ give at most $\frac1{z_1}\sum_{l=2}^{n+1}\frac{z_1^l}{l!}=\sum_{k=1}^n\frac{z_1^k}{(k+1)!}$, those with $i=0$ are similar, and in the terms with $i,j\ge1$ we have $i,j\le n$. This is (4.1). As $\frac2{(k+1)!}-\frac1{k!}=-\frac{k-1}{k+1}\frac1{k!}$ is $0$ for $k=1$ and at most $-\frac1{3\,k!}$ for $k\ge2$, (4.2) follows. $\square$

**Lemma 9.** Let $0<\lambda\le1$ and $\sup_xI\le1$. Then, with $C$ depending only on $C_2$, for a.e. $x$
$$\mathcal G:=\iint|g|ff_*\frac{p_n(z_1)p_n(z_2)}{z_1+z_2}dv\,dv_*\le\tfrac1{20}X+C\lambda\rho,\tag{4.3}$$
and for every $x$: $\int_x^{x+1}\rho X\,dy\le C\lambda$.
*Proof.* As $|g|\le(2S)^{1/2}$, $\frac{|g|}{z_1+z_2}\le\frac{\sqrt2}{\lambda S^{1/2}}\le\frac{\sqrt2}{\lambda|v|}$ on $\{r_*\le r\}$, so $\mathcal G\le\frac{2\sqrt2}\lambda\iint_{r_*\le r}ff_*\frac{p_n(\lambda r)p_n(\lambda r_*)}{|v|}$. Let $K=100$.
On $\{r\ge K/\lambda\}$ we have $\frac1{|v|}\le\frac{\lambda|v|}K$ and $p_n(\lambda r)\le\frac32q_n(\lambda r)$, since $q_n(z)\ge\frac{z^2}2\ge2z$ for $z\ge4$. As $\int p_n(\lambda r_*)f_*\le I\le1$, this part is at most $\frac{3\sqrt2}KX\le\frac1{20}X$.
On $\{r_*\le r<K/\lambda\}$ we use $p_n(z)\le e^Kz$ for $z\le K$. This part is at most $2\sqrt2e^{2K}\lambda\iint_{r_*\le r}|v|\,r_*ff_*\le C\lambda m_1m_2\le C\lambda\rho$. This proves (4.3).

Let $F=\int\xi p_n(\lambda|v|^2)f\,dv$, a bounded function by F1. Lemma 1 applies by F1 and $\rho\in L^1_{loc}$, and (4.2) gives
$$F'\le-\tfrac13\int\nu\,q_n(\lambda|v|^2)f\,dv+\mathcal G .$$
For $r\ge4C_2$ we have $\nu\ge\rho|v|-m_1\ge\rho|v|-(\rho C_2)^{1/2}\ge\frac12\rho|v|$. For $r\le4C_2$ and $\lambda\le1$, $q_n(\lambda r)\le C\lambda^2r$, so $\int_{r\le4C_2}|v|q_nf\le C\lambda^2$. Hence $\int\nu q_nf\ge\frac12\rho X-C\lambda^2\rho$ and, by (4.3) and $\rho\ge1$,
$$F'\le-\tfrac1{10}\rho X+C\lambda\rho .\tag{4.4}$$
Moreover $|F|\le\lambda E+X$. So, by $\rho\ge1$, $F'\le-\frac1{10}|F|+C\lambda\rho$, and $\int_x^{x+1}\rho\le C$ by Proposition 6. Lemma 3 with $h=0$ gives $|F|\le C\lambda$ on $\mathbb R$. Now integrate (4.4). $\square$

**Lemma 10.** Let $0<\lambda\le1$ and $\sup_xI\le1$. Then $J(x)\le C_*\lambda^{1/2}$ for **every** $x$, with $C_*$ depending only on $C_2$.
*Proof.* Note $q_n(\lambda r)\le C\lambda^2r$ for $r\le1$; so $J\le X+C\lambda^2$, and also $J\le I\le1$.

*Step 1: $G(x):=\int|\xi|q_n(\lambda|v|^2)f(x,v)dv\le C\lambda$ for every $x$.* As in Step 1 of the proof of F1, $G(x)\le G(x')+\int_{x-1}^x\int q_n(\lambda|v|^2)(Q^++Q^-)dvdy$ for $x'\in[x-1,x]$. First $\int q_nQ^-\le\rho X+m_1J\le C\rho(X+\lambda^2)$. In (4.1) the terms with $k=1$ give $\frac{z_1+z_2}2=\int\lambda|v'|^2d\sigma$. So $\int q_n(\lambda|v'|^2)d\sigma\le\frac13(q_n(z_1)+q_n(z_2))+\frac{p_n(z_1)p_n(z_2)}{z_1+z_2}$, and $\int q_nQ^+\le\frac23\int q_nQ^-+\mathcal G\le C\rho(X+\lambda)$. By Lemma 9 the double integral is at most $C\lambda$. The mean of $G(x')$ over $[x-1,x]$ is at most $\int_{x-1}^xX\le C\lambda$.

*Step 2.* $J(x)\le\int_{|v|\le1}q_nf+2G(x)+\int_{|v|>1,|\xi|\le1/2}q_nf\le C\lambda+\int_{|v|>1,|\xi|\le1/2}q_n(\lambda|v|^2)f(x,v)dv$. For the last integral we use (3.2) with $\delta=1$ as in the proof of F1. The first term contributes at most $CG(x\mp1)\le C\lambda$. For the second one we need Lemma 7(a) with $w(r)=q_n(\lambda r)$. As in the proof of Lemma 8, $q_n(z_1+z_2)\le q_n(z_1)+q_n(z_2)+p_n(z_1)p_n(z_2)$, hence
$$\iint ff_*q_n(\lambda S)\le2\rho J+I^2\le2\rho J+I\le3\rho J+C_2\lambda\le3\rho(J+C_2\lambda),$$
because $I=\lambda m_2+J\le1$. So the second term contributes at most
$$C\int_{x-1}^x\rho\,(J+C_2\lambda)\,\ell(\tau(y))dy\le C\Bigl(\int_{x-1}^x\rho\,(J+C_2\lambda)^2dy\Bigr)^{1/2}\Bigl(\int_0^\infty\ell^2\Bigr)^{1/2}.$$
Finally $J^2\le J\le X+C\lambda^2$, so $\int\rho(J+C_2\lambda)^2\le C\lambda$ by Lemma 9 and Proposition 6. $\square$

**Proof of F2.** By Lemma 10, $\sup_xI\le1$ and $\lambda\le1$ imply $\sup_xI\le C_2\lambda+C_*\lambda^{1/2}$. Choose $c_0\in(0,1]$, depending only on $C_2$, with $C_2c_0+C_*c_0^{1/2}\le\frac12$. The set of the $\lambda\in(0,c_0]$ with $\sup_xI\le1$ contains small $\lambda$, it is closed in $(0,c_0]$ by continuity, and it is open in $(0,c_0]$, because on it even $\sup_xI\le\frac12$. So it is all of $(0,c_0]$. Hence $\int p_n(c_0|v|^2)f(x,v)dv\le\frac12$ for every $x$ and every $n$, and $n\to\infty$ gives $\int(e^{c_0|v|^2}-1)f(x,v)dv\le\frac12$. In the original variables the right side is $\frac12\frac P{a^2}=\frac{j^2}{2P}$. $\square$

## 5. F3: the collision frequency

Let $x$ be such that (1.1), hypothesis 1 and F1 for $s\le5$ hold, let $v\in\mathbb R^3$ and $\delta=\nu(x,v)$. Let $R=2C_2^{1/2}$.

If $|v|\ge R$, then $\nu\ge\rho|v|-m_1\ge\rho|v|-\rho C_2^{1/2}\ge\frac12|v|\ge c(1+|v|)$. Let $|v|\le R$. By Lemma 7(b) $\rho|v_\perp|\le\delta$. From $\int\xi_*f_*=\int\xi_*^2f_*=1$ and the Cauchy–Schwarz inequality
$$|1-\xi|=\Bigl|\int\xi_*(\xi_*-\xi)f_*\Bigr|\le\Bigl(\int|v_*-v|f_*\Bigr)^{1/2}\Bigl(\int|v_*|^2|v_*-v|f_*\Bigr)^{1/2}\le C\delta^{1/2}.$$
Similarly $E-\xi^2=\int\xi_*(|v_*|^2-\xi^2)f_*$, and $||v_*|^2-\xi^2|\le|v_*-v|(|v_*|+R)+|v_\perp|^2$, so
$$|E-\xi^2|\le\delta^{1/2}\Bigl(\int|v_*|^2(|v_*|+R)^2|v_*-v|f_*\Bigr)^{1/2}+|v_\perp|^2m_1\le C\delta^{1/2}+C\delta^2 ,$$
because only moments of the orders $2,\dots,5$ occur, and $|v_\perp|^2m_1\le(\delta/\rho)^2C_2^{1/2}\rho$. Together $0<E-1\le C(\delta^{1/2}+\delta^2)$. So $\delta\ge c>0$, where $c$ depends only on $E$ and $C_2$. This proves
$$\nu(x,v)\ge c_\nu(1+|v|)\qquad\text{for a.e. }x\text{ and all }v,\tag{5.1}$$
with $c_\nu$ depending only on $E$ and $C_2$; in the original variables on $(j,P,E)$ and $C_2$. $\square$

*Remark.* The constant must depend on $E$: for $E\to1$ (infinite Mach number) $M_-$ tends to a point mass, and $\nu(-\infty,v)\to0$ at its position.

## 6. F4: the density

In this section $C$ depends on $C_2$, $E$ and on $\mathcal D:=\int_{\mathbb R}D(f(x,\cdot))dx<\infty$.

**Lemma 11.** There are $c_1,\Lambda_0>0$, depending only on $C_2$, with $D(f(x,\cdot))\ge c_1\,\rho(x)\log\rho(x)$ for a.e. $x$ with $\rho(x)\ge\Lambda_0$.
*Proof.* Let $\eta=\frac1{4C_2}$ and let $R_1$ be such that $R_1^{-2}m_5\le\frac14$; $R_1$ depends only on $C_2$. The parts $\{|v|\le\eta\}$ and $\{|v|\ge R_1\}$ contribute at most $\eta m_2\le\frac14$ and $\frac14$ to $\int|\xi||v|^2f\ge E\ge1$. So $B=\{\eta<|v|<R_1\}$ has the mass $\int_Bf\ge b:=\frac1{2R_1^3}$. Let $s=(2C_2/\rho)^{1/2}$, $A=\{|v|\le s\}$; then $\int_Af\ge\rho-C_2s^{-2}=\frac\rho2$, and $s\le\frac\eta4$ if $\rho\ge\Lambda_0$. Let $\mathcal C=A\times B\times S^2$ (in $v,v_*,\sigma$). There $|g|\ge\frac\eta2$, hence
$$Q_1:=\int_{\mathcal C}|g|ff_*\ge c_2\rho,\qquad c_2=\tfrac14\eta b .$$
On the other hand, by the change of variables between $(v,v_*,\sigma)$ and $(v',v'_*,g/|g|)$,
$$Q_2:=\int_{\mathcal C}|g|f'f'_*=\iint|g|ff_*\,\sigma\text{-measure}\{v'\in A,\ v'_*\in B\}\,dv\,dv_* .$$
$v'$ is uniformly distributed on a sphere of radius $\frac{|g|}2$. Its part in $A$ is a cap in which all distances are at most $2s$, so it has the relative measure $\le\min(1,4s^2/|g|^2)$. Moreover $|v'_*|>\eta$ implies $S>\eta^2$, and then $|v|>\frac\eta{\sqrt2}$ or $|v_*|>\frac\eta{\sqrt2}$; by symmetry we consider the first case, twice. If $|g|\ge\frac\eta4$, then $|g|\cdot\frac{4s^2}{|g|^2}\le\frac{16s^2}\eta$, and these pairs contribute at most $\frac{16s^2}\eta\cdot\frac{2C_2}{\eta^2}\cdot\rho\le C$, since $s^2\rho=2C_2$. If $|g|<\frac\eta4$, then also $|v_*|>\frac\eta4$, and these pairs contribute at most $\frac\eta4(16C_2/\eta^2)^2$. So $Q_2\le C_3$ with $C_3$ depending only on $C_2$.
Let $k=\frac{c_2\rho}{2C_3}\ge2$ (for $\rho\ge\Lambda_0$). On $\mathcal C'=\mathcal C\cap\{f'f'_*\ge\frac1kff_*\}$ we have $\int_{\mathcal C'}|g|ff_*\le kQ_2\le\frac12c_2\rho$. On $\mathcal C\setminus\mathcal C'$: $(ff_*-f'f'_*)\log\frac{ff_*}{f'f'_*}\ge(1-\frac1k)\log k\;ff_*$. Therefore $D(f)\ge\frac14\cdot\frac12\log k\cdot\frac12c_2\rho$, and $\log k\ge\frac12\log\rho$ if $\Lambda_0$ is large. $\square$

**Corollary 12.** $\omega(w):=\sup_x\int_{|y-x|\le w}\rho\,dy\le2w\Lambda+\frac{\mathcal D}{c_1\log\Lambda}$ for every $\Lambda\ge\Lambda_0$. So $\omega(w)\to0$ as $w\to0$, at a rate that depends only on $C_2$ and $\mathcal D$. $\square$

**Lemma 13 (gain at small $|\xi|$).** For a.e. $y$ let $N(y,\zeta)=\int_{\mathbb R^2}Q^+(y,\zeta,v_\perp)dv_\perp$. Then for a.e. $\zeta$, and for $\tau>0$,
$$N(y,\zeta)\le\min\Bigl(\rho^2,\frac{4C_2\rho}{\zeta^2}\Bigr),\tag{6.1}$$
$$\int_{|\xi|>|v_\perp|}\frac{Q^+(y,v)}{|\xi|}dv\le C\rho^2,\qquad\int_{|\xi|\le|v_\perp|}\frac{Q^+(y,v)}{|\xi|}e^{-\tau|v|/|\xi|}dv\le C\tau^{-1/2}\rho^2 ,\tag{6.2}$$
with absolute constants $C$ in (6.2).
*Proof.* As in Lemma 7(a), $N(y,\zeta)=\iint ff_*\mathbf 1\{|\zeta-\frac{\xi+\xi_*}2|\le\frac{|g|}2\}$. The condition implies $|\zeta|\le\frac{|v+v_*|}2+\frac{|g|}2\le S^{1/2}$, so $r\ge\frac{\zeta^2}2$ or $r_*\ge\frac{\zeta^2}2$. This gives (6.1). The left sides of (6.2) are $\iint|g|ff_*\int h(v')d\sigma$ with $h(v)=|\xi|^{-1}\mathbf 1_{\{|\xi|>|v_\perp|\}}\le\sqrt2|v|^{-1}$, respectively $h(v)\le|\xi|^{-1}e^{-\tau|v|/|\xi|}\le\tau^{-1/2}|\xi|^{-1/2}|v|^{-1/2}$ (because $e^{-t}\le t^{-1/2}$). $v'$ is uniformly distributed on a sphere of radius $\frac{|g|}2$. So $\int|v'|^{-1}d\sigma\le\frac2{|g|}$ (potential of a homogeneous sphere). And by Hölder's inequality with the exponents $\frac32$, $3$
$$\int|\xi'|^{-\frac12}|v'|^{-\frac12}d\sigma\le\Bigl(\int|\xi'|^{-\frac34}d\sigma\Bigr)^{\frac23}\Bigl(\int|v'|^{-\frac32}d\sigma\Bigr)^{\frac13}\le C|g|^{-\frac12}|g|^{-\frac12},$$
since $\xi'$ is uniformly distributed on an interval of length $|g|$, and $\int|v'|^{-3/2}d\sigma\le C|g|^{-3/2}$ for every position of the sphere. $\square$

**The basic inequality.** By Fatou's lemma $\int\xi^2f(x,v)dv\le1$ for every $x$, so $\int_{|\xi|>1/2}f\le4$. In (3.2) (and its analogue for $\xi<0$) we use (5.1) in the first term, $e^{-c_\nu\delta/|\xi|}\le2\xi^2/(c_\nu\delta)^2$. This gives for every $x$ and $\delta\in(0,1]$
$$\rho(x)\le C\delta^{-2}+\int_{|x-y|\le\delta}\mathcal K(x,y)dy,\qquad\mathcal K(x,y)=\int_{|\xi|\le1/2}\frac{Q^+(y,v)}{|\xi|}\exp\Bigl(-\frac1{|\xi|}\Bigl|\int_y^x\nu(z,v)dz\Bigr|\Bigr)dv.\tag{6.3}$$
Let $t=|x-y|\le1$ and $\tau=|\int_y^x\rho|$. We have three bounds:
$$\mathcal K\le C\rho(y)^2\bigl(1+\log\tfrac1t\bigr),\qquad\mathcal K\le C\rho(y)\,t^{-2},\qquad\mathcal K\le C\rho(y)^2(1+\tau^{-1/2}).\tag{6.4}$$
The first two follow from (5.1), (6.1), $\int_0^{1/2}e^{-c_\nu t/\xi}\frac{d\xi}\xi\le C(1+\log\frac1t)$ and $\int_0^\infty\xi^{-3}e^{-c_\nu t/\xi}d\xi=(c_\nu t)^{-2}$; the third one from (6.2), because $\nu(z,v)\ge\rho(z)|v_\perp|\ge\rho(z)|v|/\sqrt2$ if $|\xi|\le|v_\perp|$.

**Step A: $\rho$ is locally bounded.** By (6.3) with $\delta=1$ and the first bound in (6.4), $\rho\le C+C\kappa*\rho^2$ with $\kappa(t)=(1+\log\frac1{|t|})\mathbf 1_{\{|t|\le1\}}\in\bigcap_{p<\infty}L^p$. As $\rho^2\in L^1_{loc}$, Young's inequality gives $\rho\in L^4_{loc}$, so $\rho^2\in L^2_{loc}$ and then $\rho\in L^\infty_{loc}$; more precisely, $\rho(x)$ is bounded for all $x$ in a compact interval. This is the only place where the hypothesis $\rho\in L^2_{loc}$ is used, and only qualitatively.

**Step B: a uniform bound.** Let $X>1$, $\delta(x)=\min(1,X-|x|)$ and $A=\sup_{|x|<X}\rho(x)\delta(x)^2$; $A<\infty$ by Step A. Choose $x_0$ with $\rho(x_0)\delta(x_0)^2\ge\frac A2$, and let $H=\rho(x_0)$, $\delta=\delta(x_0)$. If $|y-x_0|\le\frac\delta2$, then $\delta(y)\ge\frac\delta2$ and $\rho(y)\le4A\delta^{-2}\le8H$. We use (6.3) at $x_0$ with $\frac\delta2$ in place of $\delta$. Let $w\in(0,\frac12]$. For $|y-x_0|\le\min(w,\frac\delta2)$ we use the third bound in (6.4) and $\rho(y)^2\le8H\rho(y)$; as $\rho\,dy=\pm d\tau$, this part of the integral is at most
$$CH\int_{|y-x_0|\le w}\rho\,(1+\tau^{-1/2})dy\le CH\bigl(\omega(w)+4\omega(w)^{1/2}\bigr).$$
For $w<|y-x_0|\le\frac\delta2$ we use the second bound; this part is at most $Cw^{-2}\int_{|y-x_0|\le1}\rho\le Cw^{-2}$, by Proposition 6. By Corollary 12 we can fix $w=w_0$, depending only on $C_2,E,\mathcal D$, such that the first part is at most $\frac12H$. Then $H\le C\delta^{-2}+Cw_0^{-2}$, so $A\le2H\delta^2\le C$. Since $\delta(x)=1$ for $|x|\le X-1$ and $X$ is arbitrary,
$$\rho(x)\le\rho_{\max}\quad\text{for every }x\in\mathbb R,\ \text{with }\rho_{\max}\text{ depending only on }C_2,E,\mathcal D.\tag{6.5}$$

**Step C: the second sentence of F4.**

*Marginal in $\xi$.* Let $\Phi(x,\xi)=\int f(x,\xi,v_\perp)dv_\perp$, let $x$ be fixed and $\xi>0$. By (3.2), (5.1) and $N\le\rho_{\max}^2$, for a.e. $\xi$ and all $L\in\mathbb N$
$$\Phi(x,\xi)\le e^{-c_\nu L/\xi}\Phi(x-L,\xi)+\rho_{\max}^2\int_0^\infty e^{-c_\nu t/\xi}\frac{dt}\xi=e^{-c_\nu L/\xi}\Phi(x-L,\xi)+\frac{\rho_{\max}^2}{c_\nu}.$$
The first term tends to $0$ in $L^1(d\xi)$ as $L\to\infty$: for $\xi\le L^{1/2}$ the exponential is small and $\int\Phi d\xi\le\rho_{\max}$; the part $\xi>L^{1/2}$ is at most $C_2/L$. So it tends to $0$ for a.e. $\xi$ along a subsequence, and $\Phi(x,\xi)\le R:=\rho_{\max}^2/c_\nu$ for a.e. $\xi$. This holds simultaneously for all rational $x$, and by Fatou's lemma for all $x$, with one null set of $\xi$.

*Hölder continuity in $x$.* Let $|x-x'|\le1$, $\kappa=|x-x'|^{1/2}$. For $|\xi|\ge\kappa$, $|f(x,v)-f(x',v)|\le\kappa^{-1}|\int_{x'}^x(Q^++Q^-)(y,v)dy|$, and $\int Q^\pm dv=\iint|g|ff_*\le2\rho m_1\le C$. The part $|\xi|<\kappa$ of $\|f(x,\cdot)-f(x',\cdot)\|_{L^1}$ is at most $4\kappa R$. So the norm is at most $C\kappa^{-1}|x-x'|+4\kappa R\le C'|x-x'|^{1/2}$.

*Convergence.* Let $\epsilon>0$. By hypothesis 4, for large $|x|$ there is $x'$ with $|x-x'|\le\epsilon$ and $\|f(x',\cdot)-M_\pm\|_{L^1}\le\epsilon$. So $\|f(x,\cdot)-M_\pm\|_{L^1}\le\epsilon+C'\epsilon^{1/2}$, that is, $f(x,\cdot)\to M_\pm$ in $L^1$ as $x\to\pm\infty$. Then F2 and Fatou's lemma give $\int(e^{c_0|v|^2}-1)M_\pm dv\le C$. For $b<c_0$ and $L>0$
$$\int e^{b|v|^2}|f(x,\cdot)-M_\pm|dv\le e^{bL^2}\|f(x,\cdot)-M_\pm\|_{L^1}+e^{-(c_0-b)L^2}\int e^{c_0|v|^2}(f+M_\pm)dv .$$
The last integral is bounded. Let first $x\to\pm\infty$ and then $L\to\infty$. $\square$

So F4 is proved, with constants that depend only on $(j,P,E)$, $C_2$ and $\mathcal D=\int_{\mathbb R}D\,dx$.

## 7. F5: the constants

It remains to bound $\mathcal D$ by a number that depends only on $(j,P,E)$. By F1–F4 the hypotheses of (K) are satisfied. So we may assume that $f\in C^\infty$, $f>0$, and that all derivatives of $f-M_\pm$ are $O(e^{-\delta|x|-b|v|^2})$ for $\pm x\ge0$; fix $b\in(0,c_0)$. We have $M_\pm\le Ce^{-c_0|v|^2}$, since $\int e^{c_0|v|^2}M_\pm<\infty$. Hence $f+|\partial_xf|\le Ce^{-b|v|^2}$.

Let $m(v)=e^{-b|v|^2}$, so $mm_*=m'm'_*$, and for $\varepsilon\in(0,1)$ let $f_\varepsilon=f+\varepsilon m$. As $|\log f_\varepsilon|\le C_\varepsilon(1+|v|^2)$, we may differentiate under the integral and symmetrize:
$$-\frac d{dx}\int\xi f_\varepsilon\log f_\varepsilon\,dv=-\int Q(f,f)\log f_\varepsilon\,dv=\frac14\iiint|g|\,(\alpha-\beta)\log\frac{\alpha_\varepsilon}{\beta_\varepsilon}\,d\sigma dvdv_*,$$
where $\alpha=f'f'_*$, $\beta=ff_*$, $\alpha_\varepsilon=f'_\varepsilon f'_{*\varepsilon}=\alpha+\varepsilon p+\varepsilon^2mm_*$, $\beta_\varepsilon=\beta+\varepsilon q+\varepsilon^2mm_*$, $p=f'm'_*+m'f'_*$, $q=fm_*+mf_*$. The integrand is at least $-\varepsilon|g|(p+q)$. Indeed, if $\alpha>\beta$ and $\alpha_\varepsilon<\beta_\varepsilon$, then $\beta_\varepsilon-\alpha_\varepsilon\le\varepsilon q$ and
$$(\alpha-\beta)\log\frac{\beta_\varepsilon}{\alpha_\varepsilon}\le(\alpha-\beta)\frac{\beta_\varepsilon-\alpha_\varepsilon}{\alpha_\varepsilon}\le\varepsilon q\,\frac{\alpha-\beta}\alpha\le\varepsilon q ;$$
the case $\alpha<\beta$, $\alpha_\varepsilon>\beta_\varepsilon$ is symmetric. As $\iiint|g|(p+q)\le C$ uniformly in $x$, we can apply Fatou's lemma on $[-L,L]$ as $\varepsilon\to0$; the integrand tends to $|g|(\alpha-\beta)\log\frac\alpha\beta$. In the boundary terms $|f_\varepsilon\log f_\varepsilon|\le Ce^{-b|v|^2/2}$, so they converge. Hence
$$\int_{-L}^LD(f(x,\cdot))dx\le\int\xi f\log f\,dv\Big|_{x=-L}-\int\xi f\log f\,dv\Big|_{x=L},$$
and for $L\to\infty$
$$\mathcal D\le\int\xi M_-\log M_-dv-\int\xi M_+\log M_+dv=:\Delta .\tag{7.1}$$
$\Delta$ depends only on $(j,P,E)$, because $u_\pm$, $T_\pm$, $\rho_\pm$ are determined by $(j,P,E)$ (in our units $u_\pm$ are the two solutions of $5u-4u^2=E$). Now all constants in Section 6 (in Corollary 12, $w_0$, $\rho_{\max}$, $R$, $C'$) depend only on $C_2$, $E$ and $\mathcal D\le\Delta$. $\square$

## 8. Addition: the hypothesis $\rho\in L^2_{loc}$ in F4 is not necessary

The statements file does not claim that $\rho\in L^2_{loc}$ follows from (H). It does follow:

**Theorem 14.** Assume only (H), in the units $a=P=j=1$. Then $\rho(x)\le\rho_{\max}$ for every $x$, where $\rho_{\max}$ depends only on $C_2$, $E$ and $\mathcal D=\int_{\mathbb R}D\,dx$. So F4 and F5 hold without the hypothesis $\rho\in L^2_{loc}$.

Idea: Step A in Section 6 was necessary only because the supremum in Step B has to be finite. If we split the density according to the speed, hypothesis 2 makes every piece bounded, and the gain term moves mass to small speeds only with a small factor.

*Proof.* Let $s_k=2^{-k/2}$, $V_k=\{s_{k+1}\le|v|<s_k\}$ for $k\ge0$, $V_{-1}=\{|v|\ge1\}$, $\rho_k(x)=\int_{V_k}f(x,v)dv$ and $a_k=\sup_x\rho_k(x)$. By hypothesis 2 (for every $x$)
$$a_{-1}\le C_2,\qquad a_k\le2^{k+1}C_2<\infty .\tag{8.1}$$

*(a) Pairs.* For $\tau>0$ let $h_\tau(v)=|v|^{-1}+\tau^{-1/2}|\xi|^{-1/2}|v|^{-1/2}$. Let $R=\max(|v|,|v_*|)$ and $k\ge0$. Then
$$|g|\int\mathbf 1\{v'\in V_k\}\,h_\tau(v')\,d\sigma\le C(1+\tau^{-1/2})\Bigl(\frac{s_k}R\Bigr)^{1/3},\qquad\text{and the left side is }0\text{ if }R<s_{k+2}.\tag{8.2}$$
The second statement holds because $|v'|^2\le S\le2R^2$. If $R\le4s_k$, (8.2) follows from the proof of Lemma 13. Let $R>4s$, $s=s_k$, and suppose that $|v'|\le s$ is possible. Let $c=\frac{|v+v_*|}2$, $\varrho=\frac{|g|}2$. Then $c^2+\varrho^2=\frac S2\ge\frac{R^2}2$ and $|c-\varrho|\le s$, so $\max(c,\varrho)\ge\frac R2$ and $\min(c,\varrho)\ge\frac R2-s\ge\frac R4$. As $|v'|^2$ is uniformly distributed on an interval of length $4c\varrho=2c|g|$, and $\xi'$ on an interval of length $|g|$,
$$\int_{|v'|\le s}\frac{d\sigma}{|v'|}\le\frac s{c|g|},\qquad\int_{|v'|\le s}\frac{d\sigma}{|v'|^{3/2}}\le\frac{2s^{1/2}}{c|g|},\qquad\int_{|\xi'|\le s}\frac{d\sigma}{|\xi'|^{3/4}}\le\frac{8s^{1/4}}{|g|}.$$
By Hölder's inequality with the exponents $\frac32,3$, $\int_{|v'|\le s}|\xi'|^{-\frac12}|v'|^{-\frac12}d\sigma\le C\bigl(\frac{s^{1/4}}{|g|}\bigr)^{\frac23}\bigl(\frac{s^{1/2}}{c|g|}\bigr)^{\frac13}=\frac C{|g|}\bigl(\frac sc\bigr)^{\frac13}$. With $c\ge\frac R4$ this proves (8.2).

*(b) Recursion.* Let $0<t\le\frac12$, $k\ge0$ and $v\in V_k$, $\xi>0$. We use (3.2) with the starting point $x'\in[x-2t,x-t]$ and take the mean over $x'$. In the first term $\nu\ge c_\nu$ and $\xi<s_k$. In the second one $\nu(z,v)\ge\rho(z)|v_\perp|$; as in Lemma 13, $\frac1\xi e^{-\frac1\xi\int_y^x\nu dz}\le C\,h_\tau(v)$ with $\tau=\int_y^x\rho$. So for every $x$
$$f(x,v)\le e^{-c_\nu t/s_k}\,\frac1t\int_{x-2t}^{x-t}f(x',v)dx'+C\int_{x-2t}^xQ^+(y,v)\,h_\tau(v)\,dy .$$
We integrate over $V_k$. By (8.2), and by symmetry with $|v_*|\le|v|=R$, $v\in V_i$, $s_k/R\le s_k/s_{i+1}$,
$$\int_{V_k}Q^+(y,v)h_\tau(v)dv\le C(1+\tau^{-1/2})\,\rho(y)\sum_{i=-1}^{k+1}2^{-(k-i)/6}\rho_i(y).$$
Here $\rho_i(y)\le a_i$, and $\int\rho(y)(1+\tau^{-1/2})dy=\int(1+\tau^{-1/2})d\tau\le\omega(2t)+2\omega(2t)^{1/2}$. With the same estimate for $\xi<0$ we get
$$a_k\le r_k+\epsilon_t\sum_{i=-1}^{k+1}2^{-(k-i)/6}a_i\quad(k\ge0),\qquad r_k=\tfrac2t\,\omega(2t)\,e^{-c_\nu t2^{k/2}},\quad\epsilon_t=C\bigl(\omega(2t)+\omega(2t)^{1/2}\bigr).\tag{8.3}$$

*(c) Conclusion.* Let $r_{-1}=C_2$, $(Ta)_{-1}=0$, and let $(Ta)_k$ be the second term in (8.3). So $a\le r+Ta$. On the space of sequences with the norm $\|a\|_\theta=\sup_{k\ge-1}2^{\theta k}|a_k|$, $T$ has a norm of at most $\epsilon_t\sum_{m\ge-1}2^{-m(1/6-\theta)}$. By Corollary 12 we can fix $t$, depending only on $C_2,E,\mathcal D$, such that this is at most $\frac12$ for $\theta=-1$ and for $\theta=\frac1{12}$. The coefficients of $T$ are non-negative, so $a\le\sum_{m<M}T^mr+T^Ma$ for every $M$. By (8.1) $\|a\|_{-1}<\infty$, so $T^Ma\to0$ in every component. Hence $a\le\sum_{m\ge0}T^mr$ and
$$a_k\le2\,\|r\|_{1/12}\,2^{-k/12}\le C\,2^{-k/12},\qquad\rho(x)\le\sum_{k\ge-1}a_k\le C .\qquad\square$$

In Step C of Section 6 and in Section 7 only the bound (6.5) was used. So they apply under (H) alone. In particular Theorem 14 can replace Steps A and B.

## 9. Where the hypotheses are used

- *F1, F2* use: the fluxes, the bound $m_2\le C_2$, $\rho\in L^1_{loc}$, hypothesis 4, and the symmetry (only for $\nu\ge\rho|v_\perp|$ in Lemma 7(b), for the step from the mean to every $x$). The bound of $\int D$ is **not** used.
- Hypothesis 4 is used only in Lemma 4 (F1–F3) and at the end of Step C (F4), and only its second part (convergence in measure of $\|f-M_\pm\|_{L^1}$); the weak convergence is not used.
- *F3* uses F1, Lemma 7(b) (symmetry) and $E>1$ (in our units), that is, $M_-\ne M_+$ in quantitative form.
- *F4, F5* use $\int D<\infty$ in Lemma 11 / Corollary 12, and $\rho\in L^2_{loc}$ only in Step A (qualitatively); by Theorem 14 this hypothesis is not necessary. (K) is used only in F5, and only for the entropy inequality (7.1).
- No theorem from the literature is used. (K) is used as stated in the statements file.

## 10. Tests

`code_blind_F1/tests.py`, output `tests.txt` (random tests, evidence only; one process): the uniform laws of $|v'|^2$ and $\xi'$; (1.4) for $2\cdot10^6$ pairs; (1.3) as an inequality for 20000 random discrete measures; (4.1) and (4.2) for $n=2,3,5,10,25$; $\int|v'|^{-1}d\sigma=1/\max(\frac{|v+v_*|}2,\frac{|g|}2)$; the two bounds with $|v'|^{-3/2}$ and $|\xi'|^{-1/2}|v'|^{-1/2}$; the measure of the cap in Lemma 11; $D(f)/(\rho\log\rho)$ for concentrated examples up to $\rho=10^8$ (it tends to a positive constant, so the rate in Lemma 11 is right); the pair estimate (8.2) for small caps (the true rate is about $s^{1/2}$, the claimed one is $s^{1/3}$). No violation.

## 11. Literature (searched after the proofs were on file, from 17:04 PT)

- *Existence.* Caflisch and Nicolaenko, Commun. Math. Phys. 86 (1982), and Métivier and Zumbrun, Kinet. Relat. Models 2 (2009): weak shocks only; there the Gaussian localization in $v$ is part of the construction. Albritton, Bedrossian and Novack, "Kinetic shock profiles for the Landau equation" (arXiv 2402.01581), say that existence of large kinetic shock profiles is a long-term goal and that all constructions for the Boltzmann and Landau equations concern small shocks.
- *Closest result for arbitrary amplitude.* Pogan and Zumbrun, Kinet. Relat. Models 12 (2019), arXiv 1607.03028, Corollary 1.4: a profile of arbitrary amplitude with $u^*-u_\pm\in H^1(\mathbb R_\pm,\mathbb H)$ converges exponentially. Here $\mathbb H$ is a weighted $L^2$ space in $v$ in which the rescaled collision operator is a bounded bilinear map and the linearized operator has a spectral gap; so boundedness of the profile and its decay in $v$ are **assumed**. F1, F2 and F4 supply information of this type from the weak hypotheses (H). There is no overlap with the claims F1–F5.
- *Stationary problems with large data.* Arkeryd and Nouri, Ann. Sc. Norm. Super. Pisa 27 (1998) and Ann. Fac. Sci. Toulouse 9 (2000), and the survey of Arkeryd, Banach Center Publ. 66 (2004): existence in a slab. The survey states the principle behind Lemma 11 (if $f_*$ is bounded from below and $f'f'_*$ from above on large sets, the entropy dissipation prevents concentrations of mass). I did not find the inequality $D\ge c\,\rho\log\rho$ or a uniform bound of the density on the whole line there. The two papers prescribe a weighted mass of the solution; Theorem 14 is an a priori bound for given solutions.
- *Moments.* The law of $|v'|^2$ and the constant $\frac2{k+1}$ in Lemma 8 are the well-known sharp Povzner inequality for hard spheres (Bobylev, J. Stat. Phys. 88 (1997); Bobylev, Gamba and Panferov, J. Stat. Phys. 116 (2004), Corollary 3 with $\gamma_p=\frac2{p+1}$). Partial sums of the exponential, with a continuity argument in time, appear for the homogeneous equation in Alonso, Cañizo, Gamba and Mouhot (arXiv 1203.2364). All these results are for the time-dependent homogeneous equation, where the weighted integral $\int|v|^sf$ itself is differentiated. Here only the flux $\int\xi|v|^sf$ has an equation; Lemma 3, Lemma 4 and Duhamel's formula replace this.

**Verdict: F1–F5 not found in the literature** (tools partly known, as listed). No search result came from the old public copy of this repository.

## 12. Rules, times, disclosure

- 16:20 PT start; route fixed in writing and first version with the verdict table on file 16:54 PT; complete proofs on file 17:02 PT; tests 17:03–17:06 PT; literature after that. Section 8 was written at 17:13 PT, after the literature search; it uses only Sections 1–6 and nothing from the papers found.
- The hints file was **not** opened (level 1 for all five claims). No other file of the target folders was opened, no contact with the second reader, no git command.
- *Disclosure.* In the morning of the same day (about 10:51 PT), for another task, I had printed the first 14 lines of `paper/boltzmann-shock-profiles/STATUS.md` (title, status, list of targets, one line on who checked which theorem; no formulas and no proofs). I had not read the sheet N183 or the paper. I reported this at 16:23 PT, before the work on the proofs.
