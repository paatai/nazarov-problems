# Blind reconstruction 2 — beckner-cube corollaries (Q1)–(Q3)

**Role:** blind reconstructor, **level 1** (statements and definitions only). Date: 2026-12-06.

**Read:** `targets/ROLES.md`; `targets/beckner-cube/NOTE.md` §§1–3 only; `data/pdf/P117.txt`; TeX of arXiv:1606.08500 and of
arXiv:1706.01930 (both fetched to /tmp; the latter is byte-identical to `data/src/P120/ivanisvili2017.tex`, which was also read).
**Not opened:** `paper/beckner-cube/`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`, any code in the
target folder. **Taken as known (per task), not re-proved:** (T1), (T2), P117 Theorem 1.4 (numerical spot checks of (T1) and of the
two-point inequality for $M_p$ are in §4.5; they found nothing). **Comparison with the written proofs:** not possible under the access
restrictions; the verdicts below are on the claims exactly as stated in the task. (Coordinator: transcribe into `AUDIT.md`.)

## Verdicts

| Claim | Verdict | Uses |
|---|---|---|
| (Q1), with the set corollary and the $p=3/2$, $\mu=1/2$ arithmetic | **VALID** | (T1) + Lemma 1.2 below (pointwise bound, proved here) |
| (Q2) | **VALID** | (T2) with $J=\mathbb R$ + P117 Thm 1.4 |
| (Q3) | **VALID**; $a^4$-coefficient $=\frac c6(k+1)k(k-1)(k-2)\,s^{k-3}H_{k-3}(P/s)$, sign $=\operatorname{sign}(k-2)$ | nothing |

No discrepancy that affects validity. Remarks that matter for how the results may be presented are in §5.

---

## 0. Hermite facts used (self-contained)

**(H0)** For $\nu\in\mathbb R$: $H_\nu''-xH_\nu'+\nu H_\nu=0$, $H_\nu'=\nu H_{\nu-1}$, $H_{\nu+1}=xH_\nu-H_\nu'$, $H_\nu(x)=x^\nu(1+o(1))$ as
$x\to+\infty$; $H_\nu$ is entire. Consequences: $H_\nu'(x)=\nu x^{\nu-1}(1+o(1))$, and $H_\nu-xH_{\nu-1}=-(\nu-1)H_{\nu-2}$.

**Lemma H.** Let $\nu\ne0$, $a\in\mathbb R$, and $H_\nu\ge0$ on $[a,\infty)$. Then $H_{\nu-1}>0$ on $[a,\infty)$.

*Proof.* $g:=H_{\nu-1}=H_\nu'/\nu$ satisfies $g(x)=x^{\nu-1}(1+o(1))$, so $g>0$ on some $[X,\infty)$; $g$ is real-analytic and $\not\equiv0$,
so it has finitely many zeros in $[a,X]$. Suppose there is one and let $z_1$ be the largest. Then $H_\nu'(z_1)=0$ and the ODE gives
$H_\nu''(z_1)=-\nu H_\nu(z_1)$. If $H_\nu(z_1)=0$, then $H_\nu(z_1)=H_\nu'(z_1)=0$ and $H_\nu\equiv0$ by ODE uniqueness, which is impossible; so
$H_\nu(z_1)>0$. Hence $g'(z_1)=H_\nu''(z_1)/\nu=-H_\nu(z_1)<0$ (whatever the sign of $\nu$), so $g<0$ just to the right of $z_1$. Since $g(X)>0$,
$g$ has another zero in $(z_1,\infty)$, which contradicts maximality. So $g$ has no zero on $[a,\infty)$, and $g>0$ there. $\square$

**Corollary H1.** Let $k>1$. Since $R_k$ is the largest zero and $H_k\sim x^k$, $H_k\ge0$ on $[R_k,\infty)$ and $H_k>0$ on $(R_k,\infty)$.
Applying Lemma H with $\nu=k$ and then $\nu=k-1$ (both $\ne0$) gives $H_{k-1}>0$ and $H_{k-2}>0$ on $[R_k,\infty)$. Hence
$H_k'=kH_{k-1}>0$ and $H_k''=k(k-1)H_{k-2}>0$ on $[R_k,\infty)$, so in particular **$H_k'(R_k)>0$ and $H_k'$ is strictly increasing on $[R_k,\infty)$**.
If also $k\ne2$, Lemma H with $\nu=k-2\ne0$ gives **$H_{k-3}>0$ on $[R_k,\infty)$**. This covers $k-3\le0$ too, with no separate argument.

**Lemma W (Riccati).** Let $k>1$ and $w:=H_k'/H_k=kH_{k-1}/H_k$ on $(R_k,\infty)$. Then $w'<0$, $w(R_k+)=+\infty$, $w(+\infty)=0$; so
$w:(R_k,\infty)\to(0,\infty)$ is a decreasing bijection. Moreover $w'=-kT/H_k^2$, where $T:=H_k^2-H_{k+1}H_{k-1}$, so $T>0$ on $(R_k,\infty)$.

*Proof.* $w>0$ by H1, $w\to+\infty$ at $R_k+$ (simple zero, $H_k'(R_k)>0$), and $w\sim k/z\to0$ by (H0). The ODE gives
$w'=zw-k-w^2$ and hence $w''=w+zw'-2ww'$. If $w'(z_0)=0$, then $w''(z_0)=w(z_0)>0$, so $w'>0$ on $(z_0,z_0+\varepsilon]$. If $w'$ vanished
later, then at its first later zero $z_1$ we would have $w''(z_1)\le0$, but $w''(z_1)=w(z_1)>0$. So $w'>0$ on $(z_0,\infty)$, which contradicts
$w\downarrow0$. Hence $w'\ne0$ everywhere, and $w'<0$ because $w(R_k+)=+\infty$. Finally,
$kT=(H_k')^2-H_kH_k''$: expand with $H_k''=xH_k'-kH_k$ and $H_{k+1}=xH_k-kH_{k-1}$. This gives $w'=(H_k''H_k-H_k'^2)/H_k^2=-kT/H_k^2$. $\square$

---

## 1. (Q1)

Fix $p\in(1,2)$, $k=1/(p-1)>1$, $\mathbf{c:=H_k'(R_k)^{-1/k}=H_k'(R_k)^{1-p}}$, so the constant in (Q1) is $c^{-1}=H_k'(R_k)^{p-1}$.

**Lemma 1.1 ($F_k$ well defined).** By Lemma W, $F_k(t):=\Phi(z)$ with $t=w(z)$ and $\Phi(z):=H_{k+1}(z)H_k(z)^{-1-1/k}$ is a well-defined
$C^1$ function on $(0,\infty)$. Also $F_k(0+)=\lim_{z\to\infty}\Phi(z)=1$ by (H0), and
$$F_k'(t)=\frac{\Phi'(z)}{w'(z)}=\frac{(k+1)T\,H_k^{-2-1/k}}{-kT\,H_k^{-2}}=-p\,H_k(z)^{-1/k}.$$
Here $\Phi'=(k+1)H_k^{-2-1/k}\big(H_k^2-H_{k+1}H_{k-1}\big)$ follows from $H_{k+1}'=(k+1)H_k$ and $H_k'=kH_{k-1}$.

**Lemma 1.2 (pointwise bound; this is the "natural route" lemma, and it is TRUE).** For all $t\ge0$, $F_k(t)\ge1-c\,t^p$, with equality
only at $t=0$. Equivalently, $M_p(x,y)\ge x^p-c\,y^p$ on $[0,\infty)^2$, with equality iff $xy=0$. The constant $c$ cannot be lowered.

*Proof.* Put $G(t):=F_k(t)-1+ct^p$. It is continuous on $[0,\infty)$ with $G(0)=0$, and for $t=w(z)$, using
$t^{p-1}=t^{1/k}=(H_k'(z)/H_k(z))^{1/k}$,
$$G'(t)=-pH_k(z)^{-1/k}+cp\,t^{1/k}=p\,H_k(z)^{-1/k}\Big[\big(H_k'(z)/H_k'(R_k)\big)^{1/k}-1\Big]>0\qquad(z>R_k),$$
because $H_k'$ is positive and strictly increasing on $[R_k,\infty)$ (Cor. H1). The mean value theorem then gives $G(t)=tG'(\xi)>0$ for $t>0$.
For $x>0$: $M_p(x,y)-x^p+cy^p=x^pG(y/x)$. For $x=0$, $M_p(0,y)=-cy^p$ by definition. For sharpness: $F_k(t)/t^p=H_{k+1}(z)/H_k'(z)^p\to
H_{k+1}(R_k)/H_k'(R_k)^p=-H_k'(R_k)^{1-p}=-c$ as $t\to\infty$, using $H_{k+1}(R_k)=-H_k'(R_k)$. This also confirms that the stated extension
$M_p(0,y)=-cy^p$ is the continuous one. $\square$

(For $k=1$, i.e. $p=2$, $H_1'\equiv1$ gives $G\equiv0$: $F_1=1-t^2$, which is Poincaré.)

**Theorem (Q1).** For $p\in(1,2)$, all $n$ and all $f:\{-1,1\}^n\to[0,\infty)$: $H_k'(R_k)^{p-1}\big(\mathbb Ef^p-(\mathbb Ef)^p\big)\le\mathbb E|\nabla f|^p$.

*Proof.* Lemma 1.2 at $(x,y)=(f(\xi),|\nabla f|(\xi))$, averaged, followed by (T1):
$\mathbb Ef^p-c\,\mathbb E|\nabla f|^p\le\mathbb EM_p(f,|\nabla f|)\le(\mathbb Ef)^p$. Multiply by $c^{-1}$. $\square$

**Corollary (sets) — VALID.** For $f=1_A$ we have $\mathbb Ef=\mathbb Ef^p=\mu$. Each neighbour $x'$ with $1_A(x')\ne1_A(x)$ contributes
$(1/2)^2$, so $|\nabla1_A|^2=w_A/4$ and $\mathbb E|\nabla 1_A|^p=2^{-p}2^{-n}\sum_xw_A(x)^{p/2}$. Hence
$\sum_xw_A(x)^{p/2}\ge2^pH_k'(R_k)^{p-1}(\mu-\mu^p)2^n$. For $p=3/2$: $k=2$, $H_2=x^2-1$, $R_2=1$, $H_2'(1)=2$, so the constant is
$2^{3/2}\cdot2^{1/2}=4$, and $4\,(1/2-2^{-3/2})=2-\sqrt2$. So the claim $\sum_xw_A^{3/4}\ge(2-\sqrt2)2^n$ is correct.

---

## 2. (Q2) — via (T2) with $J=\mathbb R$, $M(x,y)=\mathrm{Re}(x+iy)^{3/2}$ (arg $\in[0,\pi]$)

Write $x+iy=re^{i\theta}$ with $r>0$ and $\theta\in[0,\pi]$; let $\sigma=\sin\frac\theta2$ and $\kappa=\cos\frac\theta2$. Then $M=r^{3/2}\cos\frac{3\theta}2=\frac1{\sqrt2}(2x-r)\sqrt{r+x}$ (= P117 (6)).

* **Continuity on $\mathbb R\times[0,\infty)$.** $z^{3/2}=\exp(\frac32\mathrm{Log}\,z)$ with arg $\in[0,\pi]$ is continuous on the closed upper half-plane
  minus $0$, and $|z^{3/2}|=|z|^{3/2}\to0$ at $0$. In particular $M(x,0)=x_+^{3/2}$.
* **$C^2$ on $\mathbb R\times(0,\infty)$:** $z^{3/2}$ is holomorphic for $y>0$, so $M$ is real-analytic and harmonic there.
* **Growth:** $|M|\le|z|^{3/2}\le(|x|+y)^{3/2}\le\sqrt2(|x|^{3/2}+y^{3/2})$, i.e. $\gamma=3/2$ and $C_0=\sqrt2$.
* **Derivatives** (from $g=z^{3/2}$: $M_x=\mathrm{Re}\,g'$, $M_y=-\mathrm{Im}\,g'$, $M_{xx}=-M_{yy}=\mathrm{Re}\,g''$, $M_{xy}=-\mathrm{Im}\,g''$, and $y=2r\sigma\kappa$):
  $M_y=-\frac32r^{1/2}\sigma$, $\ M_y/y=-\frac34r^{-1/2}/\kappa$, $\ M_{xx}=\frac34r^{-1/2}\kappa=-M_{yy}$, $\ M_{xy}=\frac34r^{-1/2}\sigma$.
* **(i)** $A_M=\frac34r^{-1/2}\begin{pmatrix}\kappa-1/\kappa&\sigma\\ \sigma&-\kappa\end{pmatrix}=-\frac{3}{4\kappa\sqrt r}\,vv^{\mathsf T}$ with $v=(\sigma,-\kappa)^{\mathsf T}$,
  since $\kappa-1/\kappa=-\sigma^2/\kappa$. So $A_M\preceq0$: rank one, $\det A_M=0$, trace $=-\frac34r^{-1/2}/\kappa<0$. This holds for every
  $\theta\in(0,\pi)$, i.e. for every $x\in\mathbb R$ and $y>0$, including $x\le0$ ($\kappa\in(0,1/\sqrt2]$ there).
* **(ii)** $M_y=-\frac32r^{1/2}\sigma<0$ for $\theta\in(0,\pi)$.
* **(iii)** For $\varphi(\tau)=M(x,\sqrt\tau)$ and $\tau=y^2>0$:
  $\varphi''(\tau)=\frac{M_{yy}-M_y/y}{4y^2}=\frac{3}{16y^2\sqrt r}\Big(\frac1\kappa-\kappa\Big)=\frac{3\sigma^2}{16y^2\kappa\sqrt r}>0$.
  So $\varphi$ is convex on $(0,\infty)$ and continuous on $[0,\infty)$, hence convex on $[0,\infty)$, for every $x\in\mathbb R$. (Since $M$ is harmonic, (iii) is the
  same as $M_{xx}+M_y/y\le0$, which is the (1,1) entry in (i).)

So (T2) gives the two-point inequality (P117 (8)) for all $x\pm a\in\mathbb R$, $y,b\in\mathbb R^N$, and P117 Thm 1.4 (with $J=\mathbb R$) gives
$\mathbb E\,\mathrm{Re}(f+i|\nabla f|)^{3/2}\le M(\mathbb Ef,0)=\mathrm{Re}(\mathbb Ef)^{3/2}=(\mathbb Ef)_+^{3/2}$ for every real $f$. $\square$
If (T2) is only available for bounded $J$, use $J=[-L,L]\supseteq f(\{-1,1\}^n)$. Hypotheses (i)–(iii) were verified on all of
$\mathbb R\times(0,\infty)$, so the conclusion is unchanged.

---

## 3. (Q3)

Here $k>2$, $c=k^k/(k+1)^{k+1}$ (=$C/(k+1)$ with $C=(k/(k+1))^k$), and $U(P,s)=-c\,s^{k+1}H_{k+1}(P/s)$, real-analytic on $\{s>0\}$; $z:=P/s$.

**Ω-invariance.** For $(P,s)\in\Omega$, $a\mapsto(P\pm a)-R_k\sqrt{s^2+a^2}$ is continuous and $>0$ at $a=0$, so both points
$(P\pm a,\sqrt{s^2+a^2})$ lie in $\Omega$ for $|a|<a_1$. Numerically the exit radius is $a_1\approx(z-R_k)s$ when $z-R_k$ is small (§4.4).

**PDE.** $U_P=-c(k+1)s^kH_k(z)$, $U_{PP}=-c(k+1)k\,s^{k-1}H_{k-1}(z)$, and
$U_s=-c(k+1)s^k\big(H_{k+1}-zH_k\big)=c(k+1)k\,s^kH_{k-1}(z)$, so $U_{PP}+U_s/s=0$.

**Expansion.** Let $u(P,\tau):=U(P,\sqrt\tau)$. The PDE becomes $u_{PP}+2u_\tau=0$. Set
$D(a):=u(P+a,\tau+a^2)+u(P-a,\tau+a^2)-2u(P,\tau)$, which is even and real-analytic near $a=0$. Expanding
$u(P\pm a,\tau+a^2)=\sum_{i,j}\partial_P^i\partial_\tau^ju\,(\pm a)^ia^{2j}/(i!\,j!)$, the odd-$i$ terms cancel, and
$$D(a)=(u_{PP}+2u_\tau)a^2+2\Big(\tfrac1{24}u_{PPPP}+\tfrac12u_{PP\tau}+\tfrac12u_{\tau\tau}\Big)a^4+O(a^6).$$
The $a^2$ term is $0$ by the PDE. The PDE also gives $u_{PP\tau}=-2u_{\tau\tau}$ and $u_{PPPP}=4u_{\tau\tau}$, so
$$\boxed{D(a)=-\tfrac23\,u_{\tau\tau}\,a^4+O(a^6),\qquad u_{\tau\tau}=\frac{U_{ss}-U_s/s}{4s^2}.}$$
**Computing $u_{\tau\tau}$.** For $V_\nu:=\tau^{\nu/2}H_\nu(P/\sqrt\tau)$, (H0) gives $\partial_\tau V_\nu=-\frac{\nu(\nu-1)}2V_{\nu-2}$. With $u=-cV_{k+1}$,
$u_\tau=\frac c2(k+1)k\,V_{k-1}$ and $u_{\tau\tau}=-\frac c4(k+1)k(k-1)(k-2)\,s^{k-3}H_{k-3}(z)$. Equivalently, directly,
$U_{ss}-U_s/s=-c(k+1)k(k-1)(k-2)s^{k-1}H_{k-3}(z)$. Hence the $a^4$ coefficient is
$$A(P,s)=\frac c6(k+1)k(k-1)(k-2)\,s^{k-3}H_{k-3}(z)=\frac c6(k+1)k(k-1)\,s^{k-3}\big(zH_{k-2}(z)-H_{k-1}(z)\big).$$
**Sign.** For $z>R_k$ we have $H_{k-3}(z)>0$ (Cor. H1, valid for every $k>1$ with $k\ne2$), so $\operatorname{sign}A=\operatorname{sign}(k-2)$.

For $k>2$, $A>0$. Write $D(a)=Aa^4+\rho(a)$. Since $u$ is $C^\infty$ on $\mathbb R\times(0,\infty)$, $|\rho(a)|\le Ka^6$ for $|a|\le a_1$
(shrinking $a_1$ if needed). Then $D(a)>0$ for $0<|a|<a_0:=\min(a_1,\sqrt{A/K})$, and both perturbed points lie in $\Omega$. That is exactly the
claimed strict reversal $2U(P,s)<U(P+a,\sqrt{s^2+a^2})+U(P-a,\sqrt{s^2+a^2})$. $\square$ (The radius $a_0$ depends on $(P,s)$, and $a_0\le a_1\to0$
as $(P,s)$ approaches $\partial\Omega$.)

**Is $k>2$ exactly what is needed? Yes.**
* $k=2$: $U=-\frac4{27}(P^3-3Ps^2)$ and $D\equiv0$ (the identity of P117 (16)).
* $1<k<2$: $A<0$, so the main inequality holds strictly for small $a\ne0$.
* $k>2$: $\tau\mapsto U(P,\sqrt\tau)$ is strictly concave at every point of $\Omega$. So the Barthe–Maurey convexity hypothesis fails everywhere, and
  for solutions of $U_{PP}+U_s/s=0$ its strict failure forces local failure of the main inequality.
* Exact example $k=3$ ($p=4/3$): $U=-\frac{27}{256}(P^4-6P^2s^2+3s^4)$ and $D(a)=\frac{27}{64}a^4$ for all $P,s,a$ (checked by hand and numerically).

**Duality sanity check.** $U_k$ really is the dual of $M_p$: with $x=-U_P=c(k+1)s^kH_k$ and $y=U_s$, one has $y/x=w(z)=t$ and
$Px-sy+U=ck\,s^{k+1}H_{k+1}=x^pF_k(t)$ exactly when $ck=(c(k+1))^p$, i.e. $c=k^k/(k+1)^{k+1}$ (numerically, at 30 digits for
$k\in\{2.5,7\}$, absolute differences $\le3\cdot10^{-23}$).

---

## 4. Numerical checks (Python/mpmath; scripts in /tmp/br2, not saved in the repo)

**4.1 Hermite implementation.** $H_\nu(x)=2^{-\nu/2}\,\mathrm{hermite}_\nu(x/\sqrt2)$ (mpmath, 40–80 digits). Checked against $e^{x^2/4}D_\nu(x)$, the ODE,
both recurrences, and $\mathbb E\,\mathrm{Re}(x+iY)^\nu$ ($x>0$) for $\nu\in\{-0.7,0.4,1.3,2.5,3.7,6.2\}$ at several $x$ (including negative $x$): agreement
$\le10^{-37}$; $H_2,H_3$ exact.

**4.2 (Q1).** Constants (50 digits):

| $p$ | $k$ | $R_k$ | $H_k'(R_k)$ | $c^{-1}=H_k'(R_k)^{p-1}$ | P120's $s_{p'}^p$ |
|---|---|---|---|---|---|
| 1.05 | 20 | 7.6190485417 | 4.398012e15 | 6.0556786 | 0.3209486 |
| 1.1 | 10 | 4.8594628283 | 917508.30 | 3.9469443 | 0.4290360 |
| 1.25 | 4 | 2.3344142183 | 22.872495 | 2.1868973 | 0.6069447 |
| 1.5 | 2 | 1 | 2 | 1.4142136 ($=\sqrt2$) | 0.7731991 |
| 1.75 | 4/3 | 0.3816040085 | 1.1805328 | 1.1325530 | 0.8939585 |
| 1.9 | 10/9 | 0.1347856799 | 1.0469566 | 1.0421634 | 0.9585186 |

* **Lemma 1.2.** On a $z$-grid over $(R_k,10^8]$ (from $R_k+10^{-30}$ upward; 237 points per $p$; $p\in\{1.05,\dots,1.95\}$, ten values), $\min G/(ct^p)>0$
  everywhere. The minimum is $\approx10^{-30}$ at $t\approx10^{30}$, as predicted by $G\sim{\rm const}\cdot t^{p-1}$. The grid also gave
  $H_k,H_{k-1},H_{k-2},T>0$, and $F_k'=-pH_k^{-1/k}$ to relative error $\le1.1\cdot10^{-21}$. The $G'$ formula agrees with finite differences to $10^{-7}$, the expected
  finite-difference error. (A first run showed large mismatches; they came from finite-difference steps crossing $R_k$ and disappear with steps
  $h=(z-R_k)/1000$.)
* **Cube, $n=1$, exact:** $\min_{f=(1,s)}\mathbb E|\nabla f|^p/(\mathbb Ef^p-(\mathbb Ef)^p)=1/(2^{p-1}-1)$, attained at $s=0$. The ratio to $c^{-1}$ is
  4.68, 3.53, 2.42, 1.71, 1.30, 1.11 for $p=1.05,1.1,1.25,1.5,1.75,1.9$.
* **Cube, $n=2,3,4$:** Nelder–Mead over $f\ge0$, 24 starts each. Smallest ratio/$c^{-1}$: 2.999 ($p=1.1$), 1.7071 ($p=1.5$), 1.1079 ($p=1.9$). No violation.
* **All subsets, $n\le4$** (65534 sets for $n=4$): $\min_A\sum w_A^{p/2}/(2^pc^{-1}(\mu-\mu^p)2^n)$ = 2.999 / 1.7071 / 1.1079 for $p=1.1/1.5/1.9$.
  For $p=3/2$, $\mu=1/2$: $\min_A2^{-n}\sum w_A^{3/4}=1$ (half-cube), against the bound $2-\sqrt2=0.5858$.

**4.3 (Q2).**
* At 300+ random points of $\mathbb R\times(10^{-6},10]$, plus points approaching $\theta=0$ and $\theta=\pi$, at 50 digits: (6) agrees with
  $\mathrm{Re}\,z^{3/2}$ to $10^{-40}$; $\lambda_{\max}(A_M)/\text{scale}\le9\cdot10^{-52}$; $|\det A_M|/\text{scale}^2\le2\cdot10^{-51}$; trace and
  $\varphi''$ match the closed forms; $M_y<0$. Growth: $\max|M|/(|x|^{3/2}+y^{3/2})=1.0000$ on $10^5$ random points.
* Two-point inequality, $N\in\{1,2,3,5\}$, $1.6\times10^6$ random cases (including $x<0$, large $a$, $y=b=0$) plus Nelder–Mead adversarial
  search: worst normalised slack $-2\times10^{-15}$ in double precision. Re-evaluated at 50 digits, the adversarial minimisers have slack $\ge+5.7\times10^{-22}$.
* Cube, $n\le5$, real $f$ (including $\mathbb Ef<0$), random plus adversarial: worst normalised gap $+1.8\times10^{-15}$ in double precision and
  $-1.4\times10^{-20}$ at 50 digits. No violation.

**4.4 (Q3)** (80 digits). $(D(a)/a^4)/A\to1$ with error $O(a^2)$ (typically $10^{-5},10^{-7},10^{-9}$ at $a=10^{-2},10^{-3},10^{-4}$). Tested at
$k\in\{2.05,2.2,2.5,3,3.5,4.7,7,10,20\}$, $z-R_k\in\{10^{-3},0.1,1,5\}$, $s\in\{0.5,3\}$, with $D>0$ in all 72 cases. $k=3$: ratio exactly 1.
$k=2$: $|D|\le10^{-79}$ for $a$ up to 2. $k\in\{1.1,1.5,1.9\}$: $A<0$ and the ratio $\to1$. The PDE holds to working precision. The zeros are ordered
$R_{k-3}<R_{k-2}<R_{k-1}<R_k$ where they exist (e.g. $k=10$: 3.750, 4.145, 4.513, 4.859). The minima of $H_{k-1},H_{k-2},H_{k-3}$ on
$[R_k,R_k+50]$ are positive.
*[numerical, beyond the claim]* For $k\in\{2.05,2.5,4,10\}$ and $z-R_k\in\{0.01,1,10\}$, $D(a)>0$ for every sampled $a$ up to the exit from $\Omega$,
not just for small $a$.

**4.5 Spot checks of the inputs** (spline evaluation of $M_p$, relative accuracy $\sim10^{-11}$, $p\in\{1.1,1.3,1.5,1.75,1.9\}$).
* (T1): $\max[\mathbb EM_p(f,|\nabla f|)-(\mathbb Ef)^p]/(\mathbb Ef)^p\le4.4\times10^{-16}$ for $n\le3$ (random plus adversarial) and $<0$ for $n=4$.
* Two-point inequality (8) for $M_p$ with $x\pm a\ge0$, $N\le3$: worst slack $-6\times10^{-12}$, which is at the interpolation-error level.
* Nothing contradicts (T1) or (T2).

---

## 5. Discrepancies and remarks

1. **No discrepancy affecting validity.** All three claims, the set corollary, and the $p=3/2$ arithmetic are correct as stated.
2. **(Q1) corollary at $\mu=1/2$ is weaker than a published bound — important for presentation.** P120 Thm 1.1 applied to the $\pm1$-valued
   $f=2\cdot1_A-1$ (that is, P120 (surface)) gives $\mathbb Ew_A^{p/2}\ge s_{p'}^p$ when $\mu=1/2$, and $\ge s_{p'}^p(1-|1-2\mu|^p)$ in general. At $\mu=1/2$
   the (Q1) corollary gives $c^{-1}(2^{p-1}-1)$, which is smaller at every tested $p$; e.g. $p=3/2$: $2-\sqrt2=0.5858<s_3^{3/2}=0.7732$ ($s_3=0.8424178$).
   The (Q1) corollary wins only for small $\mu$ (crossover $\mu\approx0.2503$ at $p=3/2$). Presenting the "$\sum w_A^{3/4}\ge(2-\sqrt2)2^n$" statement as
   an improvement would therefore overclaim. By contrast, for $f\ge0$ the constant $c^{-1}=H_k'(R_k)^{p-1}$ exceeds $s_{p'}^p$ at all tested $p$ (table
   in §4.2), so (Q1) does improve P120 Thm 1.1 on nonnegative functions.
3. **Novelty pointer (for the literature role, not a validity issue).** The Gaussian analogue of (Q1), with the same constant
   $(H'_{1/(p-1)}(R_{1/(p-1)}))^{p-1}$, appears in a commented-out remark of the P120 TeX source (lines 712–716), attributed to the Hermite-function paper.
4. **(Q3) scope.** The local failure concerns this $U_k$ on $\Omega$ only. It blocks feeding $U_k$ into the P117/P120 duality machine
   (P117 (11) is needed) for $p\in(1,3/2)$, but by itself it says nothing against (T1) or Q1-cube. It also shows that, for heat-type
   solutions, the Barthe–Maurey convexity condition is sharp in the strict-sign sense. The positivity of $D$ on the whole admissible range is
   **[numerical]** only.
5. **(Q2) conventions.** $\mathrm{Re}(\mathbb Ef)^{3/2}=(\mathbb Ef)_+^{3/2}$ with the closed-upper-half-plane branch; P117 Thm 1.2 writes
   $(\mathbb E_nf)^{3/2}$ without "Re", which is harmless. If (T2) is stated only for compact $J$, see the last line of §2.
6. **Methodological note.** The $F_k'$ formula and Lemma W reproduce Ivanisvili–Volberg (arXiv:1606.08500), TeX labels `odin` and `cor`,
   but the proofs here are self-contained (Lemma H replaces the appeal to Elbert–Muldoon and Turán's inequality).
