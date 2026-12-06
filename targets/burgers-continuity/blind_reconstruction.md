# Blind reconstruction — burgers-continuity (P046-Q4 / N171)

**Role:** blind reconstructor, **level 2** (claimed statements + key lemma statements, no proofs). Date 2026-12-06.

**Inputs read:** `targets/ROLES.md`; `NOTE.md` §§1–2; `problems/N171-*/problem.tex`; KNS source `data/src/P046/main.tex`
(§1, statement of Thm 3.1 `critcase`, §5 in full incl. Lemma 5.1, Steps I–III, Thm 5.3, Remarks 1–2).
*Disclosure:* while reading §§1–2 of `NOTE.md` I also saw lines 37–60 (the bullet list of §3, the case split S0–S3 of §4, and
the first bullet of §5). These lines contain statements only, no proofs; they restate the lemma list given in my task.
**Not read:** `constructor_A.md`, `audit_hostile.md`, `AUDIT.md`, `code_A/`.
All proofs below are my own. Numerics are evidence only (scratch code in `/tmp/blindrec`, not in the repository).

## 0. Verdicts

| Item | Verdict |
|---|---|
| **(P)** limit independent of the approximating sequence | **VALID** (§3) |
| **(T)** $u\in C([0,\infty);H^r)$, $\|u(t)-u_0\|_{H^r}\to0$ | **VALID** (§5), independent proof |
| **(T)** $\sup_{t>0}[u(t)]_r^2\le K_r[u_0]_r^2$ with the claimed $K_r$ | **VALID**: I prove it with $K^{\rm BR}_r:=2^{1+2r}+2^{2r}+\frac{2\cdot4^{2r}}{3(1-2r)}$, which is $\le$ the claimed $K_r$ term by term (§4.5) |
| (L1) $L^1$-contraction / comparison with $c=0$ | VALID (§2.2) |
| (L1) comparison $\int(u-v-c)_+$ nonincreasing for two arbitrary solutions and constant $c\neq0$ | **INVALID as stated** (counterexample §2.3); not needed, and must be replaced by (L2) |
| (L2) Galilean comparison $\Phi_{u(t)}(h,\lambda)\le\Phi_{u_0}(h+\lambda t,\lambda)$ | VALID; the form and signs are exactly as stated, and it holds for all $h,\lambda\in\mathbb R$ (§2.4) |
| (L3) Oleinik $u_x\le1/t$ | VALID (§2.5) |
| (L4) $[f]_r^2=R(f)+C(f)$, $R(u(t))\le R(u_0)$ | VALID; the proof needs (L3) (§4.1–4.2) |
| (L5) subdivision | VALID (§4.3) |

Overall: the claimed result is true, and the lemma list is **VALID WITH FIXES**. The one fix is to restrict (L1) to $c=0$
(constants enter only through the Galilean boost of (L2)).

## 1. Setting and notation

$\mathbb T=\mathbb R/\mathbb Z$, $u_t+uu_x+\Lambda u=0$ with $\widehat{\Lambda f}(k)=2\pi|k|\hat f(k)$ (this is KNS (79) under
$u\mapsto-u$). Real data $u_0\in H^r$, $0<r<\frac12$. For $f\in L^1(\mathbb T)$, $h,\lambda\in\mathbb R$:
$$\Phi_f(h,\lambda)=\int_{\mathbb T}\big(f(x)-f(x+h)-\lambda\big)_+dx,\qquad g_k:=f-f(\cdot+k).$$
$|\Phi_f(h,\lambda)-\Phi_g(h,\lambda)|\le2\|f-g\|_1$, because $z\mapsto(z-\lambda)_+$ is 1-Lipschitz. The map $\lambda\mapsto\Phi_f(h,\lambda)$ is
nonincreasing and convex. $[f]_r^2=\int_{\mathbb R}\|f(\cdot+h)-f\|_2^2|h|^{-1-2r}dh=c_r\sum_k|k|^{2r}|\hat f(k)|^2$, with
$c_r=\int_{\mathbb R}4\sin^2(\pi s)|s|^{-1-2r}ds=\frac{2\pi(2\pi)^{2r}}{\Gamma(1+2r)\sin(\pi r)}$. The closed form was checked numerically:
the Fourier and physical-space values agree to $10^{-5}$ relative error.

**Smooth solutions.** For $C^\infty$ data, KNS Thm 3.1 (`critcase`, $s>\frac12$) gives a global solution in
$C([0,\infty);H^s)\cap C((0,\infty);C^\infty)$, for every $s$ by uniqueness. KNS assume mean zero WLOG. A general mean $m$ reduces to
mean zero by $u(x,t)=v(x-mt,t)+m$ (§2.4). These solutions are classical for $t>0$ and lie in $C([0,\infty);L^1)$.

## 2. Facts for smooth solutions

### 2.1 The kernel of $\Lambda$
For $f\in C^2(\mathbb T)$, regarded as 1-periodic on $\mathbb R$: $\Lambda f(x)=\frac1\pi\,\mathrm{p.v.}\!\int_{\mathbb R}\frac{f(x)-f(y)}{(x-y)^2}dy$. The symbol
is right because $\int_{\mathbb R}(1-\cos az)z^{-2}dz=\pi|a|$ with $a=2\pi k$. For Lipschitz periodic $\phi$, symmetrization (using the
periodized kernel $\sum_n(z+n)^{-2}$, which is even) gives
$$\int_{\mathbb T}\phi\,\Lambda f\,dx=\frac1{2\pi}\int_{\mathbb T}\!\int_{\mathbb R}\frac{(\phi(x)-\phi(y))(f(x)-f(y))}{(x-y)^2}\,dy\,dx .\tag{2.1}$$
The symmetrized integrand is $O(1)$ near the diagonal. Two consequences follow:
- (a) $\Lambda f(x_0)\ge0$ at a maximum point $x_0$ of $f$;
- (b) $\int\beta(f)\Lambda f\ge0$ for every nondecreasing Lipschitz $\beta$.

### 2.2 Lemma 1 ($L^1$ comparison, $c=0$)
*Let $u,U$ be solutions that are smooth on $(0,T]\times\mathbb T$ and lie in $C([0,T];L^1)$. Then $t\mapsto\int(u-U)_+$ and
$t\mapsto\|u-U\|_1$ are nonincreasing on $[0,T]$.*

Proof. Set $w=u-U$ and $a=\frac{u+U}2$, so that $w_t+(aw)_x+\Lambda w=0$. Let $\eta_\epsilon'(z)=\min(z_+/\epsilon,1)$, so that
$\eta_\epsilon\in C^{1,1}$ is convex and $\eta_\epsilon(z)\to z_+$ uniformly. On $[s,t]\subset(0,T]$:
$$\tfrac{d}{dt}\!\int\eta_\epsilon(w)=-\!\int\eta_\epsilon'(w)(aw)_x-\!\int\eta'_\epsilon(w)\Lambda w\le\int\eta_\epsilon''(w)w_x\,a\,w
=\int a\,\partial_x\psi_\epsilon(w)=-\!\int a_x\psi_\epsilon(w).$$
Here the inequality uses 2.1(b), and $\psi_\epsilon(z)=\int_0^z\zeta\eta_\epsilon''(\zeta)d\zeta\in[0,\epsilon/2]$. Hence
$\int\eta_\epsilon(w(t))\le\int\eta_\epsilon(w(s))+\frac\epsilon2\int_s^t\|a_x\|_1$. Let $\epsilon\to0$, then let $s\to0$ using
$C([0,T];L^1)$. Exchanging $u$ and $U$ gives the same for $(U-u)_+$, hence for $|u-U|$. $\square$

### 2.3 (L1) with a constant $c\neq0$ is false
The same computation for $(w-c)_+$ leaves a boundary term. On each component $(\alpha,\beta)$ of $\{w>c\}$ we have $w=c$ at the ends,
so $a=U+c/2$ there, and
$$\tfrac{d}{dt}\!\int(u-U-c)_+=-c\sum_{(\alpha,\beta)}\big(U(\beta)-U(\alpha)\big)-\int_{\{w>c\}}\Lambda w .$$
**Counterexample:** $U_0=\cos2\pi x$, $u_0=\cos2\pi x+1+0.1\sin2\pi x$, $c=1$. Then $\{w>1\}=(0,\frac12)$, and the derivative at $t=0$ equals
$2c-2(0.1)=1.8>0$. Numerically (ETDRK4, $M=256$), $\int(u-U-1)_+$ goes $0.031831\to0.035383$ at $t=0.002$ (rate $1.78$) and
$\to0.063286$ at $t=0.02$. By contrast, the Galilean quantity $\int(u(x,t)-U(x-ct,t)-c)_+dx$ decreases, $0.031831\to0.028068$.
The space-translate version is also not monotone. For $u_0=-4\sin2\pi x$, $h=0.01$, $\lambda=0.1$, the quantity $\Phi_{u(t)}(h,\lambda)$ at
**fixed** $h$ rises $0.036408\to0.040506$ by $t=0.02$. It stays below the Galilean bound $\Phi_{u_0}(h+\lambda t,\lambda)=0.051306$.
So constants may enter only together with the boost $x\mapsto x-ct$, which shrinks the step; see (L2).

### 2.4 Lemma 2 (Galilean invariance and (L2))
*If $u$ is a smooth solution and $\lambda,b\in\mathbb R$, then $U(x,t)=u(x-\lambda t+b,t)+\lambda$ is a smooth solution.
Consequently $\Phi_{u(t)}(h,\lambda)\le\Phi_{u(s)}(h+\lambda(t-s),\lambda)$ for $0\le s\le t$ and all $h,\lambda\in\mathbb R$; in particular
$\Phi_{u(t)}(h,\lambda)\le\Phi_{u_0}(h+\lambda t,\lambda)$.*

Proof. $U_t+UU_x+\Lambda U=(u_t-\lambda u_x)+(u+\lambda)u_x+\Lambda u=0$, evaluated at $(x-\lambda t+b,t)$. By Lemma 1,
$\int(u-U)_+(t)=\Phi_{u(t)}(b-\lambda t,\lambda)$ is nonincreasing. Put $b=h+\lambda t$. $\square$

The stated form and sign conventions are correct for $u_t+uu_x+\Lambda u=0$, and $\lambda\ge0$ is not needed.

### 2.5 Lemma 3 (Oleinik, (L3))
*For a smooth solution, $\max_xu_x(x,t)\le1/t$ for all $t>0$.*

Proof. Let $q=u_x$; then $q_t+uq_x+q^2+\Lambda q=0$. The function $Q(t)=\max_xq(\cdot,t)$ is locally Lipschitz on $(0,\infty)$. At a
point of differentiability, $Q'(t)=q_t(x^*,t)$ for any maximizer $x^*$ (compare one-sided difference quotients). Since $q_x(x^*)=0$ and
$\Lambda q(x^*)\ge0$ by 2.1(a), we get $Q'\le-Q^2$ a.e. Also $Q\ge0$, because $\int q=0$. Where $Q>0$, $(1/Q)'\ge1$. If $Q(t)>0$, then $Q>0$
on $(0,t]$. Otherwise, at the last zero $t_1$ before $t$, the function $1/Q$ is locally absolutely continuous on $(t_1,t]$ and
$1/Q(t)\ge1/Q(\tau)+t-\tau$ for $\tau\downarrow t_1$, where $1/Q(\tau)\to\infty$; this is a contradiction. Hence
$1/Q(t)\ge1/Q(\tau)+t-\tau\ge t-\tau$ for every $\tau\in(0,t)$, and letting $\tau\to0$ gives $Q(t)\le1/t$. $\square$

## 3. The solution; (P); transfer to the limit

**(P).** Let $u_0^N,v_0^N\in C^\infty$ with $u_0^N,v_0^N\to u_0$ in $L^1$ (KNS use $L^p$ convergence, which is stronger). By Lemma 1,
$\sup_{t\ge0}\|u^N(t)-u^M(t)\|_1\le\|u_0^N-u_0^M\|_1$ and $\sup_t\|u^N(t)-v^N(t)\|_1\le\|u^N_0-v^N_0\|_1\to0$. So $u^N\to u$ in
$C([0,\infty);L^1)$, and $u$ does not depend on the sequence. Moreover $u(0)=u_0$ and $u\in C([0,\infty);L^1)$.

KNS's subsequential limit (Thm 5.3) converges at least a.e. or in distributions, so it equals $u$. Hence $u$ also has all the
properties (95)–(97) of KNS Thm 5.3, used with $p=\frac2{1-2r}$ (Sobolev embedding). The independence from $p$ is the same argument.
**VALID.**

**Transfer.** For every $t>0$, $h>0$, and all $h',\lambda\in\mathbb R$:
- (A) $\Phi_{u(t)}(h',\lambda)\le\Phi_{u_0}(h'+\lambda t,\lambda)$, by Lemma 2 and the $2\|\cdot\|_1$-continuity of $\Phi$;
- (O) $u(x+h,t)-u(x,t)\le h/t$ for a.e. $x$, by Lemma 3 and passage to an a.e. limit.

Everything below uses only (A), (O), and $u\in C([0,\infty);L^1)$.

## 4. Real-variable part

### 4.1 Layer cake and the $R/C$ split ((L4), identity)
For any real $z$, $z_+^2=2\int_0^\infty(z-\mu)_+d\mu$. Hence $\|g_+\|_2^2=2\int_0^\infty\!\int(g-\mu)_+\,dx\,d\mu$ (Tonelli).
Translation invariance gives $\|f(\cdot+h)-f\|_2=\|f(\cdot+|h|)-f\|_2$, so
$$[f]_r^2=R(f)+C(f),\quad R(f)=2\!\int_0^\infty\!\!\|(f(\cdot+h)-f)_+\|_2^2\frac{dh}{h^{1+2r}}=4\!\int_0^\infty\!\!\int_0^\infty\!\Phi_f(-h,\mu)\frac{d\mu\,dh}{h^{1+2r}},$$
$$C(f)=2\!\int_0^\infty\!\!\|(f-f(\cdot+h))_+\|_2^2\frac{dh}{h^{1+2r}}=4\!\int_0^\infty\!\!\int_0^\infty\!\Phi_f(h,\lambda)\frac{d\lambda\,dh}{h^{1+2r}}
=4\!\int_0^\infty\!\frac{dk}{k^{1+2r}}\!\int_{\mathbb T}\frac{(g_k)_+^2}{2}dx .$$
For the $R$ formula, substitute $x\mapsto x-h$: $\int(f(x+h)-f(x)-\mu)_+dx=\Phi_f(-h,\mu)$. Note that $R\ne C$ in general; they are not
literally "halves".

### 4.2 Rarefaction: $R(u(t))\le R(u_0)$
By (O), $u(x,t)-u(x-h,t)\le h/t$, so $\Phi_{u(t)}(-h,\mu)=0$ for $\mu\ge h/t$. For $\mu<h/t$, (A) gives
$\Phi_{u(t)}(-h,\mu)\le\Phi_{u_0}(-(h-\mu t),\mu)$. Substituting $k=h-\mu t>0$:
$$R(u(t))\le4\!\int_0^\infty\!\!d\mu\!\int_0^\infty\!\Phi_{u_0}(-k,\mu)(k+\mu t)^{-1-2r}dk\le R(u_0).$$
(L3) is genuinely needed here. Without it, the levels $\mu>h/t$ would be mapped by (A) onto *compression* of $u_0$ at step $\mu t-h>0$.

### 4.3 Lemma 5 (subdivision, (L5))
*If $f(x+h)-f(x)\le\sigma$ a.e., then $N\Phi_f(h,\lambda)\le\Phi_f(Nh,\lambda-(N-1)\sigma)$ for all integers $N\ge1$ and all $\lambda\ge-\sigma$.*

Proof. Let $D_i(x)=f(x+ih)-f(x+(i+1)h)\ge-\sigma$, so $\sum_{i<N}D_i=f(x)-f(x+Nh)$. Put $a_i=D_i+\sigma\ge0$ and $b=\lambda+\sigma\ge0$.
Then $(\sum a_i-b)_+\ge\sum_i(a_i-b)_+$: if $S=\{i:a_i>b\}\ne\emptyset$, then $\sum a_i-b\ge\sum_S a_i-|S|b$. This is pointwise
$(f(x)-f(x+Nh)-\lambda+(N-1)\sigma)_+\ge\sum_i(D_i(x)-\lambda)_+$. Integrate, using $\int(D_i-\lambda)_+=\Phi_f(h,\lambda)$. $\square$

### 4.4 Proposition 4 (key compression estimate)
Let $N:(0,1)\to\mathbb N$ be measurable with $1\le N(s)\le1/s$, and define
$$G_N(m):=\frac2{m^2}\int_0^1\frac{(m-1+N(s)s)_+}{N(s)}\,s^{-1-2r}ds\qquad(m>0).$$
*If $f=u(t)$ and $f_0=u_0$ satisfy (A) and (O), and $g_k=u_0-u_0(\cdot+k)$, then*
$$C(u(t))\le4\int_0^\infty\!\frac{dk}{k^{1+2r}}\int_{\mathbb T}\frac{(g_k)_+^2}{2}\;G_N\!\Big(\frac{(g_k)_+\,t}{k}\Big)dx .\tag{4.1}$$

Proof. Fix $(h,\lambda)\in(0,\infty)^2$ and put $k=h+\lambda t$, $s=h/k$, $N=N(s)$, $\lambda'=\lambda-(N-1)h/t=k(1-Ns)/t\ge0$.
By (O), Lemma 5 applies to $f$ with $\sigma=h/t$, and then (A) applies at step $Nh$. Since $Nh+\lambda't=h+\lambda t$:
$$\Phi_{u(t)}(h,\lambda)\le\tfrac1N\Phi_{u(t)}(Nh,\lambda')\le\tfrac1N\Phi_{u_0}(k,\lambda')=\tfrac1N\int_{\mathbb T}(g_k-\lambda')_+dx.$$
Change variables $(h,\lambda)\mapsto(k,s)$: this is a bijection $(0,\infty)^2\to(0,\infty)\times(0,1)$ with $dh\,d\lambda=\frac kt\,dk\,ds$.
Points with $g_k(x)\le0$ contribute nothing, since $\lambda'\ge0$. For $M=g_k(x)>0$, set $m=Mt/k$; then
$(M-\lambda')_+=\frac kt(m-1+Ns)_+$, so the $s$-integral equals $\frac{k^{1-2r}}{t^2}\cdot\frac{m^2}{2}G_N(m)=\frac{M^2}{2}k^{-1-2r}G_N(m)$.
Tonelli justifies every interchange. $\square$

Remark (the method's floor). At $m=1$, $\frac{(Ns)_+}{N}=s$ for every $N$, so $G_N(1)=\frac2{1-2r}$ for **every** rule, including
randomized ones. Any proof that bounds $\Phi_{u(t)}(h,\lambda)$ pointwise by right-hand sides of (A)/(B) therefore yields at best
$C(u(t))\le\frac2{1-2r}C(u_0)$, as far as this route goes.

### 4.5 Lemma 6 (an explicit rule)
Take $N_*(s)=1$ on $(\frac14,1)$ and $N_*(s)=\lfloor\frac1{2s}\rfloor\ge2$ on $(0,\frac14]$. In the original variables, $N=1$ when
$h>\lambda t/3$, and then $Ns\le\frac12$ for $s\le\frac14$. Then:
$$\sup_{m>0}G_{N_*}(m)\le K_r^{\rm BR}:=2^{1+2r}+2^{2r}+\frac{2\cdot4^{2r}}{3(1-2r)},\qquad 1\le G_{N_*}(m)\le(1-m)^{-1-2r}\ \ (0<m\le\tfrac12).$$

Proof. Split $G=G_a+G_b+G_c$ over $s\in[\frac12,1)$, $[\frac14,\frac12)$, $(0,\frac14)$.
- $G_a\le2^{1+2r}$, since $s^{-1-2r}\le2^{1+2r}$ and $\int_{\max(1/2,1-m)}^1(m-1+s)_+ds\le m^2/2$.
- $G_b$: it vanishes for $m\le\frac12$. Otherwise $(m-1+s)_+\le m-\frac12$, and $\frac{2(m-1/2)}{m^2}\le1$, so
  $G_b\le\int_{1/4}^{1/2}s^{-1-2r}ds=2^{2r}\frac{2^{2r}-1}{2r}\le2^{2r}$.
- $G_c$: with $N=\lfloor\frac1{2s}\rfloor$ we have $\frac1N\ge2s$ and $\frac1N<\frac{2s}{1-2s}\le4s$. Hence
  $\frac{(m-1+Ns)_+}{N}\le s(2m-1)_+$ for $m\le1$ and $\le s(4m-3)$ for $m\ge1$. Since $\sup_m\frac{2c(m)}{m^2}=\max(2,\frac83)=\frac83$
  (attained at $m=\frac32$), $G_c\le\frac83\int_0^{1/4}s^{-2r}ds=\frac{2\cdot4^{2r}}{3(1-2r)}$.
- For $m\le\frac12$: $G_b=G_c=0$ (because $Ns\le\frac12$ there), and $G_a=\frac2{m^2}\int_{1-m}^1(s-1+m)s^{-1-2r}ds\in[1,(1-m)^{-1-2r}]$. $\square$

**Comparison with the claimed constant.** $K^{\rm BR}_r\le K_r=2^{1+2r}+\frac{3^{1+2r}}{2(1-2r)}+\frac{2^{3+4r}}3$ term by term:
- $2^{2r}\le\frac83 4^{2r}$;
- $\frac{2\cdot16^r}{3}\le\frac{3\cdot9^r}{2}$, because $\frac49(\frac{16}9)^r\le\frac{16}{27}<1$.

| $r$ | 0.05 | 0.1 | 0.2 | 0.3 | 0.4 | 0.45 | 0.49 |
|---|---|---|---|---|---|---|---|
| $K^{\rm BR}_r$ (mine, proved) | 4.07 | 4.55 | 5.89 | 8.38 | 15.33 | 28.81 | 135.6 |
| claimed $K_r$ | 7.07 | 8.15 | 11.16 | 16.41 | 29.63 | 53.34 | 234.4 |
| $\sup_mG_{N_*}$ (numerical, bracketed) | 2.222 | 2.500 | 3.337 | 5.006 | 10.00 | 20.00 | 100.0 |
| floor of the method $2/(1-2r)$ | 2.222 | 2.5 | 3.333 | 5 | 10 | 20 | 100 |

The numerical row uses the same rule, written as $N_*(s)=\max(1,\lfloor\frac1{2s}\rfloor)$. It uses exact piecewise
antiderivatives and rigorously bracketed tails; for example, the bracket is $[3.3366,3.3370]$ at $r=0.2$ and $[5.0061,5.0116]$ at $r=0.3$. The three piece bounds were checked
separately: at $r=0.25$ the piece sups are $(1.414,0.906,2.014)$ against the bounds $(2.83,1.41,2.67)$, and at $r=0.49$ they are
$(1.62,1.50,\le121.2)$ against $(3.94,1.97,129.7)$.

## 5. Proof of (T)

1. **Uniform bound.** By §4.2, (4.1) and Lemma 6, for every $t>0$:
   $[u(t)]_r^2=R(u(t))+C(u(t))\le R(u_0)+K^{\rm BR}_rC(u_0)\le K^{\rm BR}_r[u_0]_r^2\le K_r[u_0]_r^2$.
2. **$\limsup$ at $t=0$.** In (4.1) with $N_*$, the integrand is dominated by $K^{\rm BR}_r\,k^{-1-2r}(g_k)_+^2/2\in L^1$, because
   $C(u_0)\le[u_0]_r^2<\infty$. The integrand vanishes where $(g_k)_+=0$. Elsewhere, as $t\to0$, $m=(g_k)_+t/k\to0$, so
   $G_{N_*}(m)\to1$ by Lemma 6. Dominated convergence gives
   $\limsup_{t\to0}C(u(t))\le C(u_0)$. With §4.2, $\limsup_{t\to0}[u(t)]_r^2\le[u_0]_r^2$.
3. **$L^2$ convergence.** Put $g=u(t)-u_0$. We have $|\hat g(k)|\le\|g\|_1$ and $[g]_r\le(1+\sqrt{K^{\rm BR}_r})[u_0]_r$, so
   $\|g\|_2^2\le(2K+1)\|g\|_1^2+K^{-2r}c_r^{-1}[g]_r^2$ for every integer $K\ge1$. Since $u\in C([0,\infty);L^1)$ (§3),
   $\limsup_{t\to0}\|g\|_2^2\le K^{-2r}c_r^{-1}(1+\sqrt{K^{\rm BR}_r})^2[u_0]_r^2$ for every $K$, so $\|g\|_2\to0$.
   KNS (95) with $p=\frac2{1-2r}>2$ gives the same.
4. **Hilbert-space step.** Use $\|f\|_*^2=\|f\|_2^2+[f]_r^2$, an equivalent Hilbert norm on $H^r$. The family $u(t)$ is bounded in $H^r$
   and converges in $L^2$, hence weakly in $H^r$, to $u_0$, and $\limsup\|u(t)\|_*\le\|u_0\|_*$. Therefore
   $\|u(t)-u_0\|_*^2=\|u(t)\|_*^2-2\Re\langle u(t),u_0\rangle_*+\|u_0\|_*^2\to0$.
5. **$t_0>0$.** By KNS (97), $u(t_0)\in W^{1,\infty}\subset H^1$ for $t_0\in(0,1]$; this needs only finiteness. Let $\tilde u$ be the KNS
   Thm 3.1 solution with data $u(t_0)$. Lemma 1 gives $\|u^N(t)-\tilde u(t)\|_1\le\|u^N(t_0)-u(t_0)\|_1\to0$, so $u=\tilde u$ on
   $[t_0,\infty)$, which lies in $C([t_0,\infty);H^1)$.

Hence $u\in C([0,\infty);H^r)$, which answers KNS Remark 1 positively. **(T) VALID.** $\square$

## 6. How sharp the constant can be (numerical/heuristic; not part of the proof)

Data $Au_0$ for the critical equation rescale to $v_\tau+vv_x+A^{-1}\Lambda v=0$, and $[\cdot]_r$ is 2-homogeneous, so the ratio is
scale-free. As $A\to\infty$, the standard vanishing nonlocal-viscosity limit is the inviscid entropy solution, and $[\cdot]_r$ is lower
semicontinuous under $L^1$ convergence. So the optimal $K_r$ should be at least the inviscid ratio $\sup_t[u(t)]_r^2/[u_0]_r^2$.

I computed that ratio for $u_0=-\sin2\pi x$, using exact characteristics with the shock at $x=0$, and $[\cdot]_r^2$ from an FFT with
$2^{20}$ points plus an analytic jump tail. The values are stable to 4 digits under refinement:

| $r$ | 0.05 | 0.1 | 0.2 | 0.3 | 0.4 | 0.45 | 0.49 |
|---|---|---|---|---|---|---|---|
| inviscid ratio | 1.029 | 1.070 | 1.210 | 1.518 | 2.500 | 4.511 | 20.71 |

Asymptotically the ratio is $\approx\frac{4}{\pi^2(1-2r)}$, because the jump reaches 2 at $t=\frac14$. So, heuristically (modulo the
vanishing-viscosity step, which I did not check in detail), a constant $K_r>1$ and a blow-up as $r\to\frac12$ are necessary; the $H^r$
seminorm is not monotone along the flow. All of these values lie below $K^{\rm BR}_r$ and below the claimed
$K_r$, so there is no refutation of the constant.

## 7. PDE sanity checks (pseudo-spectral ETDRK4, 2/3 dealiasing; evidence only)

- **Smoothed step** $A(\mathbf 1_{[0,1/2)}-\frac12)$ with the filter $e^{-(k/K_f)^2}$:
  - $A=1$, $M=2048$, $r=0.3$: $t\max u_x\le0.257$, and (A) holds on an $8\times4$ grid of $(h,\lambda)$ at 7 times. $R(t)/R_0$ and
    $C(t)/C_0$ decrease, and the Fourier and physical-space seminorms agree to $10^{-5}$.
  - $A=3$ with $M=1024,4096,16384$ (converged): $t\max u_x\le0.5424$, and (A) holds.
- **$u_0=-4\sin2\pi x$**, $M=4096$, $r=0.4$: the combined bound (B), $\Phi_{u(t)}(h,\lambda)\le\frac1N\Phi_{u_0}(h+\lambda t,\lambda-(N-1)h/t)$,
  holds for $h\le0.03$, $\lambda\le1.5A$, $N\le30$. $R/R_0$ is nonincreasing and $t\max u_x\le0.551$.
- **Large amplitude** (step with $A=20$ at $M=2048$; $-10\sin2\pi x$ at $M=16384$): these runs are under-resolved while the shock forms,
  with spectral tail about $10^{-3}$. They show spurious Oleinik "violations" (up to 585) and $C/C_0\approx2.1$. The violations disappear
  when the solution is resolved (refinement study at $A=3$; later times at $A=10$). No conclusion is drawn from these runs.
- **What the numerics cannot do:** all data are numerically smooth, so they cannot test $t\to0$ continuity for genuinely rough data.
  They only test the inequalities the proof uses.

## 8. Discrepancies and points for the coordinator to check in the written proof

1. **(L1) with $c\neq0$ is false** for a general pair of solutions (§2.3). This includes the case where $v$ is a plain translate
   $u(\cdot+h)$ at fixed step. If the written proof derives (L2) by applying "(L1) with $c=\lambda$" to $u$ and a non-boosted translate,
   that step is wrong, although the conclusion (L2) is true via Lemma 2. The fix is to state (L1) for $c=0$ only and get the level from the
   Galilean boost, which simultaneously shrinks the step $h+\lambda t\to h$.
2. (L2) is stated correctly: the sign of the step shift is $+\lambda t$ at time 0, and it holds for all real $\lambda$ and $h$ and between
   any two times.
3. $R(u(t))\le R(u_0)$ needs (L3) to discard the levels $\mu\ge h/t$ (§4.2). Check that it is used there.
4. The $\limsup$ for the compression part needs a dominating function whose factor tends to 1 as $t\to0$: (4.1) together with
   $G(0^+)=1$, or the region $h\ge\lambda t$ handled by dominated convergence. A fixed region factor such as $2^{1+2r}$ alone gives only the
   uniform bound, not continuity. Check that the written proof does not stop at the uniform bound.
5. **Constant.** The claimed $K_r$ is valid but not sharp, even within this method. My $K^{\rm BR}_r$ is smaller, and the method's floor
   is $\frac2{1-2r}$, which the rule $N_*$ attains numerically. As $r\to\frac12$: the claimed constant behaves like $\frac{4.5}{1-2r}$,
   mine like $\frac{2.67}{1-2r}$, the method's floor is $\frac{2}{1-2r}$, and the heuristic inviscid lower bound is
   $\approx\frac{0.405}{1-2r}$. I could not see how the three claimed terms arise, but this is immaterial because $K^{\rm BR}_r\le K_r$.
6. Minor points:
   - continuity on $t>0$ needs the one-line restart/uniqueness argument (§5.5), since "smooth for $t>0$" is not literally
     $C((0,\infty);H^r)$;
   - $L^2$ or weak-$H^r$ convergence at $t=0$ must be quoted (KNS (95)) or proved (§5.3);
   - KNS's Thm 5.3 (97), "$F^{-1}\|u\|_{W^1_\infty}\le C$", and its eq. (last), "$F\|u^N\|_{W^1_\infty}\le C$", differ by a typo in
     the source; only finiteness for $t>0$ is used;
   - $R$ and $C$ are not "halves" in general.
