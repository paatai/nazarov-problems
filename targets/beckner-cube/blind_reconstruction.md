# Blind reconstruction — target `beckner-cube` (P117-Q1), level 1

Role: blind reconstructor, **level 1** (only the hypotheses and the claimed conclusions were given). Date: 2026-12-06.

Sources consulted before Phase 1 was saved: `targets/ROLES.md`; `data/pdf/P117.txt` (Ivanisvili–Nazarov–Volberg,
"Hamming cube and martingales", C. R. Math. 355 (2017) 1072–1076); `data/src/P120/ivanisvili2017.tex` (Ivanisvili–Nazarov–Volberg,
"Square functions and the Hamming cube: duality", arXiv:1706.01930); arXiv:1606.08500 (Ivanisvili–Volberg, "Improving Beckner's
bound via Hermite functions", Anal. PDE 10 (2017)), downloaded to /tmp; the NIST Digital Library of Mathematical Functions (DLMF),
Chapter 12, for standard facts on parabolic cylinder functions. **No file of `targets/beckner-cube/` other than this one was opened
before Phase 1 was saved.** Scratch code lives in `/tmp/bc` (not in the repository).

---

# PHASE 1 — independent reconstruction

## Summary of Phase 1

| claim | Phase-1 tag | where |
|---|---|---|
| (T1-2pt) $M_p$ satisfies the cube two-point inequality (8) for $x\pm a\ge 0$, $y,b\in\mathbb R^N$, $N\ge1$ | **[proved]** | §§2–6 |
| (T1) $\mathbb E\,M_p(f,\lvert\nabla f\rvert)\le(\mathbb E f)^p$ for all $n$ and all $f:\{-1,1\}^n\to[0,\infty)$ | **[proved]** | §§7–8 |

Mechanism (the route indicated in the task, reconstructed and checked independently; every step is proved below):

1. For $A=\begin{pmatrix}M_{xx}+M_y/y & M_{xy}\\ M_{xy}& M_{yy}\end{pmatrix}$ one has $\det A\equiv0$ and $\operatorname{tr}A<0$ on $(0,\infty)^2$ (Hermite identities), so $A\le0$.
2. $M_y<0$ on $(0,\infty)^2$.
3. $\tau\mapsto M_p(x,\sqrt\tau)$ is convex. This is equivalent to the Turán-type inequality $H_{k-1}^2-H_{k-2}H_k>0$ on $(R_k,\infty)$ together with $k>1$, i.e. $p<2$.
4. A Brownian argument turns 1–3 into (8) for every $N$: run $x+B_t$, $y+(b/a)B_t$ up to the exit time $\tau$ of $(-|a|,|a|)$. The process is a supermartingale by 1–2, and Jensen in the time variable (using 3 and $\mathbb E[\tau\mid B_\tau]=a^2$) gives (8).
5. The tensorisation lemma P117 Theorem 1.4 then gives T1.

## 1. Setting and notation

$p\in(1,2)$, $k=1/(p-1)\in(1,\infty)$; hence $p=1+\frac1k$, $kp=k+1$, $1-p=-\frac1k$.
Cube: $\{-1,1\}^n$, uniform expectation $\mathbb E$, $\partial_jf(x)=\frac{f(x)-f(S_jx)}2$, $|\nabla f|^2=\sum_j(\partial_jf)^2$.
The two-point inequality, P117 (8), in the form used here:
$$2M(x,\|y\|)\ \ge\ M\big(x+a,\sqrt{a^2+\|y+b\|^2}\big)+M\big(x-a,\sqrt{a^2+\|y-b\|^2}\big)\qquad(8)$$
for $x,a\in\mathbb R$ with $x\pm a\ge0$, $y,b\in\mathbb R^N$, $N\ge1$.
For real $\nu$ write $T_\nu:=H_\nu^2-H_{\nu-1}H_{\nu+1}$ (Turán expression).

## 2. Hermite functions: facts used

**Cited standard facts (DLMF §12).** Let $D_\nu=U(-\nu-\tfrac12,\cdot)$ be the parabolic cylinder function.

- **(C1)** $H_\nu(x):=e^{x^2/4}D_\nu(x)$ is entire and real on $\mathbb R$, and it solves $H''-xH'+\nu H=0$. Identification with the $H_\nu$ of the statement: every solution of the Hermite equation is $e^{x^2/4}(\alpha D_\nu+\beta\tilde D)$, where a second solution $\tilde D$ of Weber's equation grows like $e^{x^2/4}x^{-\nu-1}$ at $+\infty$ (DLMF 12.9). So $H\sim x^\nu$ forces $\beta=0$, $\alpha=1$.
- **(C2)** As $x\to+\infty$: $H_\nu(x)=x^\nu\big(1-\frac{\nu(\nu-1)}{2x^2}+O(x^{-4})\big)$ (DLMF 12.9.1).
- **(C3)** $H_\nu'=\nu H_{\nu-1}$ and $H_{\nu+1}=xH_\nu-\nu H_{\nu-1}$. These are DLMF 12.8.2 and 12.8.1, i.e. $D_\nu'+\frac x2D_\nu-\nu D_{\nu-1}=0$ and $D_{\nu+1}-xD_\nu+\nu D_{\nu-1}=0$, rewritten for $H_\nu$.

All three were also checked numerically to about 40 digits (§9).

**Lemma 2.1 (identities).** For all real $\nu$ and $x$:
(a) $(e^{-x^2/2}H_\nu')'=-\nu e^{-x^2/2}H_\nu$;
(b) $(e^{-x^2/2}T_\nu)'=-e^{-x^2/2}H_\nu H_{\nu-1}$;
(c) $(H_\nu')^2-H_\nu H_\nu''=\nu T_\nu$.

*Proof.* (a) is the ODE $H''-xH'=-\nu H$.

(b) By (C3), $T_\nu'=2\nu H_\nu H_{\nu-1}-(\nu-1)H_{\nu-2}H_{\nu+1}-(\nu+1)H_{\nu-1}H_\nu=(\nu-1)H_\nu H_{\nu-1}-H_{\nu+1}\cdot(\nu-1)H_{\nu-2}$. By (C3) at index $\nu-1$, $(\nu-1)H_{\nu-2}=xH_{\nu-1}-H_\nu$. Hence
$T_\nu'-xT_\nu=(\nu-1)H_\nu H_{\nu-1}+H_\nu H_{\nu+1}-xH_\nu^2=H_\nu\,[(\nu-1)H_{\nu-1}+H_{\nu+1}-xH_\nu]=-H_\nu H_{\nu-1}$.

(c) $H_\nu''=xH_\nu'-\nu H_\nu=\nu xH_{\nu-1}-\nu H_\nu$. So $(H_\nu')^2-H_\nu H_\nu''=\nu[\nu H_{\nu-1}^2-xH_\nu H_{\nu-1}+H_\nu^2]=\nu[H_\nu^2-H_{\nu-1}(xH_\nu-\nu H_{\nu-1})]=\nu T_\nu$. ∎

**Lemma 2.2 (rightmost zero; interlacing).** Let $\nu>0$.
(a) $H_\nu$ has a real zero, and its zero set has a maximum $R_\nu$. Moreover $H_\nu>0$ on $(R_\nu,\infty)$ and $H_\nu'(R_\nu)>0$.
(b) $H_{\nu-1}>0$ on $[R_\nu,\infty)$. If $\nu>1$, then $R_{\nu-1}<R_\nu$.
(c) $H_{\nu+1}(R_\nu)=-H_\nu'(R_\nu)<0$.

*Proof.* (a) Suppose $H_\nu$ has no real zero. Since $H_\nu(x)\sim x^\nu>0$ at $+\infty$, this means $H_\nu>0$ on $\mathbb R$.
- Let $\varphi(x):=e^{-x^2/2}H_\nu'(x)$. By 2.1(a), $\varphi'=-\nu e^{-x^2/2}H_\nu<0$ on $\mathbb R$.
- By (C3) and (C2), $\varphi=\nu e^{-x^2/2}H_{\nu-1}=O(x^{\nu-1}e^{-x^2/2})\to0$ at $+\infty$. A strictly decreasing function with limit 0 at $+\infty$ is positive, so $\varphi>0$, i.e. $H_\nu'>0$ on $\mathbb R$.
- For $x<0$: $H_\nu''=xH_\nu'-\nu H_\nu<0$. Hence $H_\nu'(x)\ge H_\nu'(0)>0$ for $x\le0$, and $H_\nu(x)\le H_\nu(0)+xH_\nu'(0)\to-\infty$ as $x\to-\infty$. This contradicts $H_\nu>0$.

So the zero set is nonempty. It is closed, and bounded above by (C2), so $R_\nu=\max$ exists and $H_\nu>0$ on $(R_\nu,\infty)$. Then $H_\nu'(R_\nu)\ge0$. It cannot vanish: otherwise $H_\nu(R_\nu)=H_\nu'(R_\nu)=0$ and ODE uniqueness forces $H_\nu\equiv0$, contradicting (C2).

(b) On $(R_\nu,\infty)$ we have $\varphi'=-\nu e^{-x^2/2}H_\nu<0$, so $\varphi$ is strictly decreasing on $[R_\nu,\infty)$ with limit 0 at $+\infty$. Hence $\varphi>0$ there, i.e. $H_{\nu-1}=H_\nu'/\nu>0$ on $[R_\nu,\infty)$. If $\nu>1$, then $R_{\nu-1}$ exists by (a) applied to $\nu-1>0$, and every zero of $H_{\nu-1}$ lies below $R_\nu$.

(c) $H_{\nu+1}(R_\nu)=R_\nu H_\nu(R_\nu)-H_\nu'(R_\nu)$ by (C3). ∎

**Lemma 2.3 (Turán on the right half-line).** (a) If $\nu>0$, then $T_\nu>0$ on $[R_\nu,\infty)$. (b) If $\nu>1$, then $T_{\nu-1}>0$ on $[R_\nu,\infty)$.

*Proof.* (a) Let $\psi=e^{-x^2/2}T_\nu$. By 2.1(b) and Lemma 2.2(a),(b), $\psi'=-e^{-x^2/2}H_\nu H_{\nu-1}<0$ on $(R_\nu,\infty)$. By (C2), $T_\nu=O(x^{2\nu})$, so $\psi\to0$ at $+\infty$. Hence $\psi>0$ on $[R_\nu,\infty)$.
(b) Apply (a) to $\nu-1>0$: $T_{\nu-1}>0$ on $[R_{\nu-1},\infty)$, which contains $[R_\nu,\infty)$ by 2.2(b). ∎

(Only these half-line versions are needed. The full-line Turán inequality and the monotonicity of zeros in $\nu$ (Elbert–Muldoon) are not used.)

## 3. The functions $F=F_k$ and $M=M_p$

**Lemma 3.1 (parametrisation).** On $(R_k,\infty)$ let $t(z):=H_k'(z)/H_k(z)=kH_{k-1}(z)/H_k(z)$.
- $t$ is real-analytic and $t>0$.
- $t'(z)=-kT_k(z)/H_k(z)^2<0$.
- $t(z)\to+\infty$ as $z\downarrow R_k$, and $t(z)=\frac kz(1+O(z^{-2}))\to0$ as $z\to\infty$.

Hence $t:(R_k,\infty)\to(0,\infty)$ is a decreasing analytic bijection with analytic inverse $z(t)$. Then $F(t):=H_{k+1}(z(t))/H_k(z(t))^p$ is well defined and real-analytic on $(0,\infty)$. It is exactly the $F_k$ of the statement.

*Proof.* Positivity: Lemma 2.2 gives $H_k,H_{k-1}>0$ on $(R_k,\infty)$. Derivative: $t'=(H_k''H_k-(H_k')^2)/H_k^2=-kT_k/H_k^2$ by 2.1(c), and this is $<0$ by 2.3(a). Limits: as $z\downarrow R_k$, $kH_{k-1}(z)\to H_k'(R_k)>0$ while $H_k(z)\downarrow0$; as $z\to\infty$, use (C2). Analyticity of the inverse follows from the analytic inverse function theorem. ∎

**Lemma 3.2 (boundary behaviour, regularity, growth).**
(a) $F(t)\to1$ as $t\downarrow0$; set $F(0)=1$.
(b) $F(t)/t^p\to-c_p$ as $t\to\infty$, where $c_p:=H_k'(R_k)^{1-p}>0$.
(c) $|F(t)|\le C_p(1+t^p)$ for $t\ge0$.
(d) Define $M(x,y)=x^pF(y/x)$ for $x>0$, $y\ge0$, and $M(0,y):=-c_py^p$. Then:
   - $M$ is continuous on $[0,\infty)^2$ and real-analytic on $(0,\infty)^2$;
   - $M(x,0)=x^p$;
   - $|M(x,y)|\le C_p(x^p+y^p)\le 2C_p(1+x^2+y^2)$.

*Proof.* (a) By (C2) and $kp=k+1$: $H_{k+1}/H_k^p=z^{k+1}(1+O(z^{-2}))/(z^{k+1}(1+O(z^{-2})))\to1$ as $z\to\infty$.

(b) $F(t)/t^p=\dfrac{H_{k+1}}{H_k^p}\cdot\dfrac{H_k^p}{(H_k')^p}=\dfrac{H_{k+1}(z)}{H_k'(z)^p}\to\dfrac{H_{k+1}(R_k)}{H_k'(R_k)^p}=-H_k'(R_k)^{1-p}$, using 2.2(c).

(c) $F$ is continuous on $[0,\infty)$, and $F(t)/t^p$ is bounded on $[1,\infty)$ by (b).

(d) Continuity:
- On $(0,\infty)\times[0,\infty)$ it is clear from (a).
- At $(0,y_0)$ with $y_0>0$: for $x>0$, $M(x,y)=y^p\cdot F(t)/t^p$ with $t=y/x\to\infty$, so the limit is $-c_py_0^p$ by (b). On the segment $x=0$, $M(0,y)=-c_py^p$ is continuous in $y$.
- At $(0,0)$: $|M(x,y)|\le C_p(x^p+y^p)\to0$.

Growth: for $x>0$, $|M|\le x^pC_p(1+(y/x)^p)$; at $x=0$ use $c_p\le C_p$. Finally $s^p\le1+s^2$ for $s\ge0$ and $p\in(1,2)$. ∎

**Lemma 3.3 (derivatives of $F$).** With all Hermite functions evaluated at $z=z(t)$:
$$F'(t)=-p\,H_k^{-1/k},\qquad F''(t)=\frac{F'}{k}\cdot\frac{H_kH_{k-1}}{T_k}=-\frac pk\,\frac{H_k^{1-1/k}H_{k-1}}{T_k},\qquad F(t)=-\frac{F'(t)}{p}\cdot\frac{H_{k+1}}{H_k}.$$
In particular $F'<0$ and $F''<0$ on $(0,\infty)$, and $F'(t)\to0$ as $t\downarrow0$.

*Proof.* By (C3) and $kp=k+1$:
$\frac{d}{dz}\big[H_{k+1}H_k^{-p}\big]=(k+1)H_k^{1-p}-pkH_{k+1}H_{k-1}H_k^{-p-1}=(k+1)T_kH_k^{-p-1}$.
Dividing by $t'(z)=-kT_k/H_k^2$ gives $F'=-\frac{k+1}{k}H_k^{1-p}=-pH_k^{-1/k}$.
Next, $\frac d{dz}F'(t(z))=\frac pk H_k^{-1/k-1}\cdot kH_{k-1}$; dividing by $t'$ gives $F''$.
The third identity is $H_{k+1}H_k^{-p}=(H_{k+1}/H_k)\,H_k^{-1/k}$.
Signs come from Lemmas 2.2 and 2.3(a), and $F'\to0$ because $H_k(z)\to\infty$ as $z\to\infty$. ∎

## 4. Three local properties of $M=M_p$

For $x,y>0$ put $t=y/x$. A direct computation gives:
- $M_y=x^{p-1}F'$ and $M_{yy}=x^{p-2}F''$;
- $M_{xy}=x^{p-2}[(p-1)F'-tF'']$;
- $M_{xx}=x^{p-2}[p(p-1)F-2(p-1)tF'+t^2F'']$;
- $M_y/y=x^{p-2}F'/t$.

Hence $A(x,y)=x^{p-2}\hat A(t)$ with
$$\hat A=\begin{pmatrix}p(p-1)F-2(p-1)tF'+t^2F''+F'/t & (p-1)F'-tF''\\ (p-1)F'-tF'' & F''\end{pmatrix},$$
$$t\det\hat A=p(p-1)tFF''+F'F''-(p-1)^2tF'^2,\qquad t\operatorname{tr}\hat A=F''(t+t^3)+F'(1-2(p-1)t^2)+p(p-1)tF.$$

**Proposition 4.1 (Hessian condition).** On $(0,\infty)^2$, $\det A\equiv0$ and $\operatorname{tr}A<0$. Hence $A\le0$: its eigenvalues are $0$ and $\operatorname{tr}A$.

*Proof.* Write $h=H_k$, $g=H_{k-1}$, $u=H_{k+1}$, $T=T_k=h^2-gu>0$, all at $z(t)$. Then $t=kg/h$, $(p-1)=1/k$, and Lemma 3.3 gives $F''=\frac{F'}k\frac{hg}T$, $F=-\frac{F'u}{ph}$.

Determinant:
- $p(p-1)tFF''=\frac{pg}{h}\cdot\big(-\frac{F'u}{ph}\big)\cdot\frac{F'hg}{kT}=-\frac{F'^2g^2u}{khT}$;
- $F'F''=\frac{F'^2hg}{kT}$;
- $(p-1)^2tF'^2=\frac{F'^2g}{kh}$.

So $t\det\hat A=\frac{F'^2g}{kh}\Big[\frac{h^2-gu}{T}-1\Big]=0$.

Trace:
- $F''t(1+t^2)=\frac{F'}{k}\frac{hg}{T}\frac{kg}{h}\big(1+\frac{k^2g^2}{h^2}\big)=\frac{F'g^2(h^2+k^2g^2)}{h^2T}$;
- $F'(1-2(p-1)t^2)=F'\frac{h^2-2kg^2}{h^2}$;
- $p(p-1)tF=-\frac{F'gu}{h^2}$.

Adding, and using $h^2-gu=T$:
$$t\operatorname{tr}\hat A=\frac{F'}{h^2T}\big[g^2h^2+k^2g^4+(h^2-2kg^2-gu)T\big]=\frac{F'}{h^2T}\big[g^2h^2+(kg^2-T)^2\big]<0,$$
since $F'<0$, $T>0$ and $g,h>0$. ∎

**Proposition 4.2.** $M_y(x,y)=x^{p-1}F'(y/x)<0$ for $x,y>0$. Also $M_y(x,0^+)=0$.

**Proposition 4.3 (convexity in $y^2$; uses $p<2$).** For every $x\ge0$, $\tau\mapsto M(x,\sqrt\tau)$ is convex on $[0,\infty)$.

*Proof.* For $x>0$, $M(x,\sqrt\tau)=x^pG(\tau/x^2)$ with $G(\tau):=F(\sqrt\tau)$. $G$ is continuous on $[0,\infty)$ and $C^1$ on $(0,\infty)$ with $G'(\tau)=F'(\sqrt\tau)/(2\sqrt\tau)$, so it suffices to show that $s\mapsto F'(s)/s$ is strictly increasing on $(0,\infty)$.

By Lemmas 3.1 and 3.3, $-F'(t)/t=\frac pk\,\rho(z)$ with $\rho:=H_k^{1-1/k}/H_{k-1}$, and by (C3)
$$(\log\rho)'=\Big(1-\tfrac1k\Big)\frac{kH_{k-1}}{H_k}-\frac{(k-1)H_{k-2}}{H_{k-1}}=(k-1)\frac{T_{k-1}}{H_kH_{k-1}}>0\quad\text{on }(R_k,\infty),$$
by Lemma 2.2, Lemma 2.3(b) and **$k>1$**. So $-F'(t)/t$ is strictly increasing in $z$, i.e. strictly decreasing in $t$ (since $t$ is decreasing in $z$). Hence $G'$ is increasing, and $G$ is convex on $(0,\infty)$ and, by continuity, on $[0,\infty)$.

For $x=0$: $M(0,\sqrt\tau)=-c_p\tau^{p/2}$, which is convex because $p/2<1$. ∎

*Remark.* The same computation shows $G$ is linear for $p=2$ and strictly concave for $p>2$ (where $k<1$). This is the only place where $p<2$ is essential.

## 5. From local properties to the two-point inequality

**Lemma 5.1.** Let $M:[0,\infty)^2\to\mathbb R$ be continuous and satisfy:
- (a) $M\in C^2((0,\infty)^2)$;
- (b) $|M(x,y)|\le C(1+x^2+y^2)$;
- (c) $A=\begin{pmatrix}M_{xx}+M_y/y&M_{xy}\\M_{xy}&M_{yy}\end{pmatrix}\le0$ on $(0,\infty)^2$;
- (d) $M_y\le0$ on $(0,\infty)^2$;
- (e) for every $x>0$, $\tau\mapsto M(x,\sqrt\tau)$ is convex on $[0,\infty)$.

Then (8) holds for all $x,a\in\mathbb R$ with $x\pm a\ge0$, all $N\ge1$ and all $y,b\in\mathbb R^N$.

*Proof.*

**Step 0 (reductions).** Both sides of (8) are continuous in $(x,a,y,b)$ on the closed set $\{x\pm a\ge0\}$, because $M$ is continuous on $[0,\infty)^2$. Every point of that set is a limit of points with $x>|a|>0$: take $(x+2\varepsilon,\ a\pm\varepsilon)$ with the sign of $a$, or $+$ if $a=0$. So we may assume $x>|a|>0$. The map $(a,b)\mapsto(-a,-b)$ swaps the two terms on the right of (8), so we may assume $a>0$. Fix $s_0>0$; we prove the shifted inequality
$$M\big(x,\sqrt{s_0+\|y\|^2}\big)\ge\tfrac12\Big[M\big(x+a,\sqrt{s_0+a^2+\|y+b\|^2}\big)+M\big(x-a,\sqrt{s_0+a^2+\|y-b\|^2}\big)\Big]\qquad(8_{s_0})$$
and recover (8) by letting $s_0\downarrow0$, using continuity of $M$.

**Step 1 (drift).** Let $O=\{(\xi,v,s)\in\mathbb R\times\mathbb R^N\times\mathbb R:\ \xi>0,\ s>0\}$ and $\Phi(\xi,v,s)=M(\xi,r)$ with $r=\sqrt{s+\|v\|^2}>0$. Then $\Phi\in C^2(O)$. Put $c=b/a$ and $\mathcal L\Phi=\Phi_s+\frac12(\Phi_{\xi\xi}+2c\cdot\nabla_v\Phi_\xi+c^{\mathsf T}\nabla_v^2\Phi\,c)$. The derivatives are:
- $\Phi_s=M_y/(2r)$, $\Phi_{\xi\xi}=M_{xx}$, $\nabla_v\Phi_\xi=M_{xy}v/r$;
- $\nabla^2_v\Phi=M_{yy}vv^{\mathsf T}/r^2+M_y(I/r-vv^{\mathsf T}/r^3)$.

So with $w:=c\cdot v/r$,
$$2\mathcal L\Phi=(1,w)\,A(\xi,r)\,(1,w)^{\mathsf T}+\frac{M_y(\xi,r)}{r}\big(\|c\|^2-w^2\big).$$
By Cauchy–Schwarz and $r\ge\|v\|$, $w^2\le\|c\|^2$. With (c) and (d) this gives $\mathcal L\Phi\le0$ on $O$. (This identity was also checked symbolically.)

**Step 2 (Itô with localisation).** Let $B$ be a standard Brownian motion, $\tau=\inf\{t:|B_t|=a\}$, and for $1/m<a$ let $\tau_m=\inf\{t:|B_t|\ge a-\frac1m\}\wedge m$. Let $\zeta_t=(x+B_t,\ y+cB_t,\ s_0+t)$. For $t\le\tau_m$, $\zeta_t$ lies in the compact set
$$K_m=[x-a+\tfrac1m,\ x+a-\tfrac1m]\times\{\|v-y\|\le\|b\|\}\times[s_0,s_0+m]\subset O.$$
Apply Itô's formula to a $C^2$ function on $\mathbb R^{N+2}$ that equals $\Phi$ near $K_m$:
$$\Phi(\zeta_{\tau_m})=\Phi(\zeta_0)+\int_0^{\tau_m}(\Phi_\xi+c\cdot\nabla_v\Phi)(\zeta_t)\,dB_t+\int_0^{\tau_m}\mathcal L\Phi(\zeta_t)\,dt.$$
The stochastic integrand is bounded and $\tau_m\le m$, so the stochastic integral has mean 0. Since $\mathcal L\Phi\le0$, we get $\mathbb E\,\Phi(\zeta_{\tau_m})\le\Phi(\zeta_0)=M(x,\sqrt{s_0+\|y\|^2})$.

**Step 3 ($m\to\infty$).** $\tau<\infty$ a.s., $\mathbb E\tau=a^2$ (optional stopping for $B_t^2-t$), and $\tau_m\uparrow\tau$. The endpoint $\zeta_\tau=(x\pm a,\ y\pm b,\ s_0+\tau)$ lies in $O$ because $x-a>0$, so $\Phi(\zeta_{\tau_m})\to\Phi(\zeta_\tau)$ a.s. For domination: for $t\le\tau$, (b) gives $|\Phi(\zeta_t)|\le C(1+(x+a)^2+s_0+\tau+(\|y\|+\|b\|)^2)$, which is integrable. Dominated convergence yields $\mathbb E\,\Phi(\zeta_\tau)\le M(x,\sqrt{s_0+\|y\|^2})$.

**Step 4 (Jensen in time).** Since $\tau$ is invariant under $B\mapsto-B$ while $B_\tau$ changes sign, $(\tau,B_\tau)\overset d=(\tau,-B_\tau)$. Hence $\mathbb E[g(\tau);B_\tau=\pm a]=\frac12\mathbb E\,g(\tau)$ for every $g$ with $g(\tau)\in L^1$ (truncate, then use monotone convergence). Therefore
$$\mathbb E\,\Phi(\zeta_\tau)=\tfrac12\mathbb E\,\phi_+(\tau)+\tfrac12\mathbb E\,\phi_-(\tau),\qquad \phi_\pm(\sigma):=M\big(x\pm a,\sqrt{s_0+\sigma+\|y\pm b\|^2}\big).$$
Each $\phi_\pm$ is a translate of $\tau\mapsto M(x\pm a,\sqrt\tau)$, hence convex on $[0,\infty)$ by (e). Jensen's inequality and $\mathbb E\tau=a^2$ give $\mathbb E\,\phi_\pm(\tau)\ge\phi_\pm(a^2)$. This is $(8_{s_0})$. ∎

*Note on the boundaries.* Derivatives of $M$ are only needed on $(0,\infty)^2$. The line $y=0$ is never visited for $t>0$ because of the shift $s_0>0$. The line $x=0$ is reached only through the density argument of Step 0, which uses nothing beyond continuity of $M$ on $[0,\infty)^2$.

## 6. Proof of (T1-2pt) — [proved]

By Lemma 3.2(d) and Propositions 4.1–4.3, $M_p$ is continuous on $[0,\infty)^2$, real-analytic on $(0,\infty)^2$, has quadratic growth, satisfies $A\le0$ and $M_y<0$ on $(0,\infty)^2$, and $\tau\mapsto M_p(x,\sqrt\tau)$ is convex for every $x\ge0$. Lemma 5.1 therefore gives (8) for $M_p$ for all $x\pm a\ge0$, all $N\ge1$ and all $y,b\in\mathbb R^N$.

In particular, (8) holds at $x-a=0$ with $M_p(0,y)=-c_py^p$, and at $y=0$ with $M_p(x,0)=x^p$. ∎

## 7. The induction lemma (P117, Theorem 1.4), exact hypotheses

**Theorem 1.4 (P117).** Let $J\subseteq\mathbb R$ be convex, and let $M:J\times[0,\infty)\to\mathbb R$ satisfy (8) for all $x,a$ with $x\pm a\in J$, all $y,b\in\mathbb R^N$ and all $N\ge1$. Then for every $n\ge1$ and every $f:\{-1,1\}^n\to J$,
$$\mathbb E\,M(f,|\nabla f|)\le M(\mathbb Ef,0).$$

*Proof (induction on $n$).*

**Case $n=1$.** Put $x=\frac{f(1)+f(-1)}2\in J$ and $a=\frac{f(1)-f(-1)}2$. Then $|\nabla f|(\pm1)=|a|$, and (8) with $N=1$, $y=b=0$ reads $\frac12[M(x+a,|a|)+M(x-a,|a|)]\le M(x,0)$.

**Case $n\ge2$.** Write points as $(x',\varepsilon)$ with $x'\in\{-1,1\}^{n-1}$, and set $f_\varepsilon(x')=f(x',\varepsilon)$, $g=\frac{f_1+f_{-1}}2$ (which maps into $J$ by convexity), $h=\frac{f_1-f_{-1}}2$. Then:
- $\partial_jf(x',\varepsilon)=\partial_jg(x')+\varepsilon\,\partial_jh(x')$ for $j<n$;
- $\partial_nf(x',\varepsilon)=\varepsilon h(x')$;
- hence $|\nabla f|(x',\varepsilon)^2=h(x')^2+\|\nabla g(x')+\varepsilon\nabla h(x')\|^2$.

Apply (8) with $N=n-1$, $x=g(x')$, $a=h(x')$, $y=\nabla g(x')$, $b=\nabla h(x')$; this is allowed because $x\pm a=f_{\pm1}(x')\in J$. It gives $\frac12\sum_{\varepsilon}M(f(x',\varepsilon),|\nabla f|(x',\varepsilon))\le M(g(x'),|\nabla g|(x'))$. Averaging over $x'$ and using the induction hypothesis for $g$:
$$\mathbb E\,M(f,|\nabla f|)\le\mathbb E\,M(g,|\nabla g|)\le M(\mathbb Eg,0)=M(\mathbb Ef,0).$$
∎

(Everything here is finite, so no integrability issues arise. If $M$ is nonincreasing in $y$, the scalar case $N=1$ of (8) already implies all $N$ — cf. P120, Corollary 2.5 — but Lemma 5.1 gives all $N$ directly.)

## 8. Proof of (T1) — [proved]

Take $J=[0,\infty)$ and $M=M_p$. By §6, $M_p$ satisfies (8) whenever $x\pm a\ge0$, so by §7 every $f:\{-1,1\}^n\to[0,\infty)$ satisfies $\mathbb E\,M_p(f,|\nabla f|)\le M_p(\mathbb Ef,0)=(\mathbb Ef)^p$. This uses $F(0)=1$, and $M_p(0,0)=0$ when $f\equiv0$. Vertices where $f=0$ use the continuous extension $M_p(0,y)=-c_py^p$. ∎

## 9. Numerical evidence (not part of the proofs)

Code is in `/tmp/bc`, using mpmath with 25–70 significant digits.

**Implementation.** $H_\nu(z)=2^{\nu/2}U(-\nu/2,\tfrac12,z^2/2)$ for $z>0$ (Tricomi $U$, DLMF 12.7.14), cross-checked against $e^{z^2/4}D_\nu(z)$ and $2^{-\nu/2}H^{\rm phys}_\nu(z/\sqrt2)$: agreement within $10^{-40}$ relative. Residuals of (C3) and of the ODE are about $10^{-40}$. For $p=3/2$, $F$ matches the closed form $F_2(t)=\frac1{\sqrt2}(2-\sqrt{1+t^2})\sqrt{1+\sqrt{1+t^2}}$ to $10^{-36}$.

**Constants.**

| $p$ | $k$ | $R_k$ | $c_p=H_k'(R_k)^{1-p}$ |
|---|---|---|---|
| 1.02 | 50 | 12.98588446 | 0.09667562924 |
| 1.05 | 20 | 7.619048542 | 0.1651342583 |
| 1.1 | 10 | 4.859462828 | 0.2533605538 |
| 1.25 | 4 | 2.334414218 | 0.4572688484 |
| 1.5 | 2 | 1 | 0.7071067812 $=2^{-1/2}$ |
| 1.75 | 4/3 | 0.3816040085 | 0.8829608742 |
| 1.9 | 10/9 | 0.1347856799 | 0.9595424139 |
| 1.98 | 50/49 | 0.02541948019 | 0.9925478623 |

Further checks of the constructions in §§2–4:
- $F(t)/t^p\to-c_p$ at $z=R_k+10^{-12}$, to 10 digits.
- $(1-F)/t^2\to p(p-1)/2$ as $t\to0$.
- $t(z)$ is decreasing, and $H_{k-1}$, $H_{k-2}$, $T_k$, $T_{k-1}$ are positive on a 400-point grid of $(R_k,R_k+400]$ for all listed $p$.

**Lemma 3.3 and Proposition 4.1.**
- The closed forms for $F'$ and $F''$ agree with numerical differentiation of $F$ to relative $\le10^{-36}$ (3 values of $p$ × 4 values of $t$).
- Direct numerical differentiation of $M$ at 40 digits, for 7 values of $p$ in $[1.02,1.98]$ × 6 points: $|\det A|/(|A_{11}A_{22}|+A_{12}^2)\le7\cdot10^{-33}$, $\operatorname{tr}A<0$ and $M_y<0$ everywhere.

**Proposition 4.3.** $G''(\tau)>0$ at $\tau\in\{10^{-3},0.1,1,10,10^3\}$ for all 7 values of $p$. For $p=2.5$ and $3$, $G''<0$, as predicted.

**Two-point inequality (8), direct test** (normalised $x=1$ by homogeneity; parameters $a\in[0,1]$, $\|y\|$, $\|b\|$ and the angle between $y$ and $b$):
- 2,500 random samples per $p$ for 7 values of $p$ (17,500 total, 25 digits; heavy sampling of $a\to0$, $a\to1$, $a=1$ exactly, and $\|y\|,\|b\|\in[10^{-4},10^3]\cup\{0\}$): **no violation**. The smallest normalised slacks ($\sim10^{-17}$) occur at $a,b\to0$, where the slack is fourth order.
- Adversarial Nelder–Mead at 40 digits (6 starts × 7 values of $p$ × 2 normalisations, box $e^{\pm12}$): all minima are $\ge0$ ($\ge5\cdot10^{-29}$ in the $(1+a^2+\|y\|^2+\|b\|^2)^{p/2}$ normalisation).
- An earlier run at 22 digits produced apparent negatives, at $y/x\sim10^{10}$–$10^{13}$ and in the $(a^2+\|b\|^2)^2$ normalisation at $a\sim10^{-6}$. All of them became nonnegative when re-evaluated at 40 and at 70 digits; they were cancellation artifacts.
- Along $y=b=0$ the slack $S(a)=2-M(1+a,a)-M(1-a,a)$ satisfies $S(a)/a^4\to C_p>0$. Examples: $C_{1.02}=0.016394$, $C_{1.1}=0.075901$, $C_{1.9}=0.039900$, $C_{1.98}=0.006985$. The value $C_{3/2}=3/16$ is exact: expand $\operatorname{Re}(1\pm a+ia)^{3/2}$.

**(T1) brute force.** For $n=1,2,3$ and $p\in\{1.1,1.5,1.9\}$, $\sup_f[\mathbb E M_p(f,|\nabla f|)-(\mathbb Ef)^p]$ was searched over $f\ge0$ with $\mathbb Ef=1$ (20 structured functions with zeros, plus 3 Nelder–Mead runs each, 30 digits). The maximum found is $0$, attained at constants; the values seen are $\le3.6\cdot10^{-30}$, which is roundoff.

**Side check ($p>2$).** No violation of (8) was found in 1,500 random samples each for $p=2.5$ and $3$, although condition (e) fails there. So (e) is sufficient for this mechanism but maybe not necessary. This is not relevant to the claims, which concern $p\in(1,2)$.

## 10. Remarks

- **Hypotheses actually used.** $k>0$ for the existence of $R_k$, and $k>1$ ($p<2$) in Proposition 4.3. $p<2$ also gives quadratic growth in Lemma 3.2(d), but any polynomial growth would do, since $\tau$ has all moments.
- **Sharpness of the local conditions.** Since $\det A\equiv0$, the second-order Taylor term of the slack in (8) is a degenerate nonpositive quadratic form in $(a,b)$. So (8) is tight to second order along the null direction of $A$, and convexity (e) is what controls the remaining terms.
- **Cited results.** Only standard facts about parabolic cylinder functions (DLMF 12.8.1, 12.8.2, 12.9.1, 12.7.14), Itô's formula, optional stopping and Jensen's inequality are used. The P117 tensorisation lemma is re-proved in §7. No result of P117, P120 or 1606.08500 is used as a black box.

*(End of Phase 1. Phase 2 follows below.)*

---

# PHASE 2 — comparison with `constructor_A.md` (read only after Phase 1 was saved)

File compared: `targets/beckner-cube/constructor_A.md` (314 lines). No other file in the target folder was read. The constructor
attacks the same two statements: its Theorem 1(a) is T1-2pt and its Theorem 1(b) is T1. Its chain is Lemma 3 (Hermite facts) → §4 (hypotheses for $M_p$) → Lemma 2 (stochastic lemma) → tensorisation, which is the same chain as my §§2–8.

## Line-by-line comparison

| Constructor | My Phase 1 | Agreement / discrepancy |
|---|---|---|
| §1: statement of (8), domain $J=[0,\infty)$, P117 Thm 1.4 | §1, §7 | Same statement and hypotheses. |
| Lemma 2, hypotheses: continuity, $C^2$, polynomial growth, (i) $A\le0$, (ii) $M_y\le0$, (iii) convexity for every $x\ge0$ | Lemma 5.1: same, but (b) quadratic growth and (e) convexity only for $x>0$ | Immaterial difference. My density reduction to $x>\lvert a\rvert$ avoids needing (iii) at $x=0$, and $M_p$ satisfies it there anyway (both files check $-c_p\tau^{p/2}$). |
| Lemma 2 proof, reductions: $a\ne0$, $y>0$ by continuity; $a>0$ by symmetry | Step 0: $x>\lvert a\rvert>0$ by density, $a>0$ by symmetry, shift $s_0>0$ | Different but equivalent ways of keeping the process away from $y=0$. Constructor: start at $Y_0=y>0$ and use $Y_t\ge\sqrt t$. Mine: shift time by $s_0$. Both correct. |
| Process $X_t=x+B_t$, $Y_t=\sqrt{(y+\beta B_t)^2+t}$ (scalar) | $\zeta_t=(x+B_t,\ y+cB_t,\ s_0+t)$ (vector) and $\Phi=M(\xi,\sqrt{s+\|v\|^2})$ | Same idea. Constructor's drift is $D=\frac12\langle A\xi,\xi\rangle+\frac{\beta^2t}{2Y^3}M_y$. Mine with $N=1$ is $\frac12(1,w)A(1,w)^{\mathsf T}+\frac{M_y}{2r}(\|c\|^2-w^2)$, and $\|c\|^2-w^2=\beta^2t/Y^2$, so the two coincide. Both files also checked the identity symbolically. |
| Localisation $\sigma_n$, $\tau_\varepsilon$; domination by exponential moments of $\tau$ | Localisation $\tau_m$ on a compact set; domination via $\mathbb E\tau=a^2$ and quadratic growth | Both correct. |
| Exit law: $\tau$ independent of $\operatorname{sign}B_\tau$; $\mathbb E\tau=a^2$; Jensen | Step 4: same | Identical. |
| General $N$: scalar case plus monotonicity in $y$ (P120 Cor. `selfimpr` trick with $y'=\frac{\|y+b\|+\|y-b\|}2$) | Direct vector Itô; the extra term $(M_y/r)(\|c\|^2-w^2)\le0$ | **Different method, same conclusion.** I checked the constructor's lift: $y'\ge\|y\|$ by the triangle inequality, $y'\pm b'=\|y\pm b\|$, and $M$ is nonincreasing in $y$. Correct. |
| §3: $H_\nu(x):=\mathbb E\,\mathrm{Re}(x+iY)^\nu$ on $(0,\infty)$; (H1) recurrences via Gaussian integration by parts; (H2) asymptotics | §2 (C1)–(C3) cited from DLMF (parabolic cylinder functions) | **Different foundation.** The constructor's is self-contained. I re-derived its integration-by-parts step and checked the representation numerically at 4 points (including $\nu<0$): agreement to $10^{-29}$. |
| (H4): $H_k$ has a zero in $(0,\infty)$ for $k>1$, via $w=e^{-x^2/2}(xH_k'-H_k)$ with $w'=-(k-1)xe^{-x^2/2}H_k$ | Lemma 2.2(a): a zero in $\mathbb R$ for $\nu>0$, via $e^{-x^2/2}H_\nu'$ | Different arguments, both correct (I re-derived $w'$). The constructor needs $R_k>0$ because its $H_\nu$ lives on $(0,\infty)$; mine does not. |
| (H5): zero ordering, by a local argument at the largest zero of $H_{\nu-1}$ | Lemma 2.2(b): monotonicity of $e^{-x^2/2}H_\nu'$ | Different arguments, same conclusions ($H_{k-1}>0$ on $[R_k,\infty)$, $H_{k-2}>0$ on $(R_k,\infty)$). Both correct. |
| (H6): Turán identity $(e^{-x^2/2}T_\nu)'=-e^{-x^2/2}H_\nu H_{\nu-1}$; $T_k,T_{k-1}>0$ on $(R_k,\infty)$ | Lemma 2.1(b), 2.3 | Identical. |
| (H7): $t'=-kT_k/H_k^2$, bijection | Lemma 3.1 | Identical. |
| (H8): $\psi=H_k^{1-1/k}/H_{k-1}$ increasing, $(\log\psi)'=(k-1)T_{k-1}/(H_kH_{k-1})$ | Prop. 4.3 ($\rho=\psi$) | Identical, including the key use of $k>1$. |
| §4.1–4.2: parametrisation $\Phi(z,s)=(Cs^kH_k,\ Cks^kH_{k-1})$; dual $U=-cs^{k+1}H_{k+1}(P/s)$ with $U_{PP}+U_s/s=0$; $\partial_xM=P$, $\partial_yM=-s$ | §4 direct calculus in $F$ (Lemma 3.3: $F'=-pH_k^{-1/k}$) | **Different route.** Cross-check: with $x=Cs^kH_k$, my $M_y=-p\,x^{1/k}H_k^{-1/k}=-pC^{1/k}s=-s$, because $pC^{1/k}=\frac{k+1}{k}\cdot\frac{k}{k+1}=1$. I re-derived $U_P$, $U_s$, $U_{PP}$, the heat equation, the identity $M_p=Px-sy+U$, and the Jacobian of $\Phi$: all correct. |
| §4.3: $A=\frac{1}{U_{PP}\det J}vv^{\mathsf T}$, $v=(U_{Ps},U_{PP})$, so $A\le0$ of rank one | Prop. 4.1: $\det A\equiv0$ and $t\operatorname{tr}\hat A=\frac{F'}{h^2T}[g^2h^2+(kg^2-T)^2]<0$ | Same conclusion by independent computations. I re-derived $\nabla^2M=\mathrm{diag}(1,-1)J^{-1}$ and $M_y/y=1/U_{PP}$. Correct. |
| §4.4: (iii) via $s/y\propto\psi(z)$ | Prop. 4.3 via $-F'(t)/t=\frac pk\rho(z)$ | Same criterion; directions checked (convex, not concave). |
| §4.5: boundary behaviour, $\kappa=H_k'(R_k)^{1-p}$, continuity at $x=0$, growth | Lemma 3.2 ($c_p=\kappa$) | Identical, including $H_{k+1}(R_k)=-H_k'(R_k)$. |
| §5: Theorem 1 and the induction | §§6–8 | Identical (the constructor starts the induction at $n=0$ and pads with zero vectors; I start at $n=1$). |
| §9 numerics: $R_{1.25}=2.3344142183$, $\kappa(1.25)=0.4572688484$; $R_{1.6}=0.7092374168$, $\kappa(1.6)=0.7852687929$; $F_2(1)=0.6435942529$ | §9 table; re-computed $p=1.6$: $R=0.70923741676$, $\kappa=0.78526879295$ | Agree to all printed digits. |

## Discrepancies and issues recorded

1. **No mathematical discrepancy on T1-2pt or T1.** Every step of the constructor's chain was matched, or replaced by an independent argument reaching the same intermediate statement. The differences are of method: the $N\ge2$ step (D1), the foundation of Hermite functions (D2), the existence of $R_k$ and zero ordering (D3/D4), and the Hessian via dual variables rather than via $F$ (D5). In each case both versions were checked.
2. **Minor, harmless.** Constructor's Lemma 2 assumes (iii) also at $x=0$; this is not needed (see my Lemma 5.1), and holds anyway.
3. **Outside the claims; flagged by the constructor itself.**
   - Remark 6 uses the $t^4$ Taylor coefficient of $F_k$ without derivation. Independent check: my code reproduces its predicted $n=1$ fourth-order coefficient $\frac12[M_p(1+a,a)+M_p(1-a,a)]-1=\frac{p(p-1)(2-p)(8p-18)}{24}a^4+O(a^6)$ to 3–6 digits for 12 values of $p$: 1.02, 1.1, 1.5, 1.9, 1.98, 2.1, 2.2, 2.24, 2.26, 2.4, 2.5, 3.
   - Hence T1 fails at $n=1$ for $p\in(2,9/4)$ (signs confirmed at $p=2.1,2.2,2.24$) and passes at fourth order for $p>9/4$.
   - **This refines my Phase-1 side remark** (§9, "$p>2$"). My samples at $p=2.5$ and $3$ lie beyond $9/4$; in the window $(2,9/4)$ the failure of convexity (e) does coincide with a genuine failure of (8) and T1.
4. **Not re-checked in full (outside the claims).** Constructor's Proposition 7.3 (a sketch, labelled as such). I did check Corollary 4 / (6.1) (correct: $F'+p(p-1)t=\frac{k+1}{k}\frac{H_{k-1}}{H_k}(1-\psi)>0$), the 7.1 Taylor algebra (coefficient $-W_{PPPP}/6$, correct), and the 7.2 sign ($\partial_P^4U_k=-c(k+1)k(k-1)(k-2)s^{k-3}H_{k-3}<0$ for $k>2$, correct).
5. **Numerical coverage.** The constructor scanned (8) only for $N=1$ in double precision for $p\le1.75$. Its $N\ge2$ case rests on the proved monotonicity lift. My scans (25–40 digits) include genuinely 2-dimensional $y,b$ configurations and $p\in[1.02,1.98]$. Each side met and resolved one numerical pitfall: near-integer orders in a double-precision parabolic-cylinder routine (constructor), and catastrophic cancellation at $y/x\gtrsim10^{10}$ at 22 digits (mine). Neither file has an unexplained negative value.

## Verdicts (level 1)

| claim | verdict | basis |
|---|---|---|
| **(T1-2pt)** $M_p$ satisfies P117 (8) for all $x\pm a\ge0$, $y,b\in\mathbb R^N$, $N\ge1$, $p\in(1,2)$ | **VALID** | Independent complete reconstruction (§§2–6). It agrees with the constructor's Lemma 2 + §4 in every intermediate statement; the method differs in the $N\ge2$ step, the Hessian computation and the Hermite foundation. No error found in the constructor's version. 40-digit numerics: no violation. |
| **(T1)** $\mathbb E\,M_p(f,\lvert\nabla f\rvert)\le(\mathbb Ef)^p$ for all $n$, all $f\ge0$, $p\in(1,2)$ | **VALID** | Follows from T1-2pt by P117 Theorem 1.4 (exact hypotheses: $J=[0,\infty)$ convex, (8) for all $N$ on $x\pm a\in J$), re-proved in §7. The constructor's §5 is the same argument. Brute force on $n\le3$ finds no counterexample. |

This is a blind-reconstruction verdict only. Per `ROLES.md`, "proved" status also requires the hostile audit; I did not read `audit_hostile.md` or `AUDIT.md`. Novelty was not checked (that is the literature role).
