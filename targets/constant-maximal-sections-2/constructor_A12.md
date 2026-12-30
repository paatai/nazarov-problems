Curated by Paata Ivanisvili

# N110: functions that are odd with respect to a hyperplane; a sharp theorem for one circle of directions

Problem id: N110. Constructor A, twelfth file (short), Wednesday 30 December 2026, 2:27 AM PT. Self-contained. It generalizes Theorem 34 of `constructor_A7.md`.

**Status: PARTIAL for N110.** A rigidity theorem for the second-order equation in an infinite-dimensional class of $C^1$ functions, in all dimensions. Only the values of $V_\varphi$ on *one circle* of directions are used, and for this the growth condition in the theorem is sharp.

## 0. Claims

$d\ge3$; for $\varphi\in C^1(S^{d-1})$, $u\in S^{d-1}$: $C_u=S^{d-1}\cap u^\perp$, $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$, $V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{|C_u|}(\int_{C_u}\partial_u\varphi)^2$. Let $P\subset\mathbb R^d$ be a plane, $v,v'$ an orthonormal basis of $P$, $S(P)$ its unit circle. We write $x=r(\cos\beta\,v'+\sin\beta\,v)+w$, $w\in P^\perp$. Let $D_+=\{(r,w):r>0,\ w\in P^\perp,\ r^2+|w|^2=1\}$, a half-sphere of dimension $d-2$.

We consider real functions $\varphi\in C^1(S^{d-1})$ with
$$\varphi(-x)=-\varphi(x),\qquad\varphi(\mathsf S_vx)=-\varphi(x),\quad\mathsf S_v\text{ the reflection in the hyperplane }v^\perp.\tag{0.1}$$
(For $d=3$ this means: $\varphi$ is odd and invariant under the rotation by $\pi$ about the axis $v$.) Then $\varphi=\sum_{k\ge1}g_k(r,w)\sin k\beta$ with real functions $g_k$ on $D_+$.

> **Theorem 49.** (a) Let $\varphi$ be as in (0.1), and suppose that
> $$\lim_{k\to\infty}k\,\big(\sup_{D_+}|g_k/r|\big)^{1/k}=0 .\tag{0.2}$$
> If $V_\varphi$ is constant on the circle $S(P)$, then $\varphi$ is linear, $\varphi(x)=c\,\langle x,v\rangle$.
> (b) (0.2) cannot be replaced by the boundedness of $k(\sup|g_k/r|)^{1/k}$: there is a function $\varphi\in C^\infty(S^{d-1})$ with (0.1) and with bounded $k(\sup|g_k/r|)^{1/k}$ for which $V_\varphi$ is a positive constant on $S(P)$.

(0.2) is satisfied if only finitely many $g_k$ are different from $0$; for $d=3$ this is Theorem 34 of `constructor_A7.md`. No regularity of the functions $g_k$ is assumed except $\varphi\in C^1$.

**Ledger.** Theorem 49 [proved]. Used: an entire function of exponential type $0$ that is bounded on the real line is constant (S. Bernstein).

## 1. $V_\varphi$ on $S(P)$

Let $u_\beta=-\sin\beta\,v'+\cos\beta\,v\in S(P)$. $C_{u_\beta}$ consists of the points $s(\cos\beta\,v'+\sin\beta\,v)+w$, $s^2+|w|^2=1$. At the points with $s=r>0$ (longitude $\beta$) $\partial_{u_\beta}\varphi=q_\beta(r,w):=\frac1r\varphi_\beta(r,\beta,w)$, a bounded function, $|q_\beta|\le\sup|\nabla\varphi|$. The function $\partial_{u_\beta}\varphi$ is even on $C_{u_\beta}$, because $\varphi$ is odd. So the points with $s<0$ give the same contribution as those with $s>0$, and
$$V_\varphi(u_\beta)=2\Big[\int_{D_+}q_\beta^2-\frac1{|D_+|}\Big(\int_{D_+}q_\beta\Big)^2\Big]=2\,\|Q(\beta)\|^2,\tag{1.1}$$
where $Q(\beta)$ is the projection of $q_\beta$ to the real Hilbert space $\mathcal H$ of the functions in $L^2(D_+)$ with mean $0$. $\mathsf S_v$ is $\beta\mapsto-\beta$; so $\varphi$ is odd in $\beta$ and has a sine series, and $Q(\beta)=\sum_{k\ge1}k\,\hat g_k\cos k\beta$ with $\hat g_k\in\mathcal H$ the projection of $g_k/r$.

## 2. Proof of (a)

Let $T_k$ be the Chebyshev polynomials, $T_k(\cos\beta)=\cos k\beta$; $|T_k(x)|\le(2|x|+1)^k$ for $x\in\mathbb C$. By (0.2), for every $\epsilon>0$ $\|\hat g_k\|\le C_\epsilon(\epsilon/k)^k$. So
$$E(x)=\sum_{k\ge1}k\,\hat g_k\,T_k(x),\qquad\|E(x)\|\le C'_\epsilon\sum_k\Big(\frac{2\epsilon(2|x|+1)}k\Big)^k\le C''_\epsilon e^{2\epsilon(2|x|+1)}$$
is an entire function with values in the complexification of $\mathcal H$, of exponential type $0$ (we used $k\le2^k$ and $(y/k)^k\le e^{y/e}$). For real $\beta$ $E(\cos\beta)=Q(\beta)$. Let $\langle\cdot,\cdot\rangle$ be the bilinear extension of the scalar product. $\langle E(x),E(x)\rangle$ is an entire function that is equal to a constant $c'$ on $[-1,1]$, so everywhere.
*For real $x$ the vector $E(x)$ is real*, because $T_k(x)$ and $\hat g_k$ are real. So $\|E(x)\|^2=c'$ for **all** $x\in\mathbb R$, not only for $|x|\le1$. For $h\in\mathcal H$ the scalar entire function $\langle E(x),h\rangle$ has exponential type $0$ and is bounded on $\mathbb R$, hence constant. So $E$ is constant. As $E$ contains only $T_k$ with $k\ge1$, all $\hat g_k$ are $0$ (and $c'=0$).

Therefore $g_k/r=C_k$ is constant on $D_+$, and $\varphi=r\,G(\beta)$, $G=\sum C_k\sin k\beta$. The set $\{r=0\}=S^{d-1}\cap P^\perp$ is not empty. Near a point of it $\varphi$ is $C^1$, and it is the function $x_P\mapsto|x_P|\,G(\beta)$ of the component $x_P\in P$ of $x$, which is homogeneous of degree $1$. Such a function is differentiable at $x_P=0$ only if it is linear. So $\varphi=C_1r\sin\beta=C_1\langle x,v\rangle$. $\square$

*Remark.* The substitution $x=\cos\beta$, $x>1$, means $\beta\in i\mathbb R$, that is, complex directions $u$. For functions that are odd in $\langle x,v\rangle$ the variance in (1.1) is a variance of *real* functions also for these complex directions; this is the reason for the strong conclusion. (For $d=3$: the surface $\{\langle x,v\rangle\in i\mathbb R\}$ in the complex sphere is the de Sitter surface, and the directions $u$ form a hyperbolic plane.)

## 3. Proof of (b)

Let $\tau>0$ be a zero of the Bessel function $J_0$. Choose $h_1,h_2\in C_c^\infty(D_+)$, not $0$, with mean $0$, $\|h_1\|=\|h_2\|$, $h_1$ odd and $h_2$ even with respect to $w\mapsto-w$; so $h_1\perp h_2$. Let
$$\varphi(r,\beta,w)=r\int_0^\beta\big[\cos(\tau\cos b)\,h_1(r,w)+\sin(\tau\cos b)\,h_2(r,w)\big]db .$$
As $\int_0^{2\pi}\cos(\tau\cos b)db=2\pi J_0(\tau)=0$ and $\int_0^{2\pi}\sin(\tau\cos b)db=0$, $\varphi$ is $2\pi$-periodic in $\beta$; it is smooth on $S^{d-1}$, because $h_1,h_2$ vanish near $r=0$. The integrand is even in $b$, so $\varphi$ is odd in $\beta$. The integrand at $(b+\pi,-w)$ is minus the integrand at $(b,w)$; so $\varphi(r,\beta+\pi,-w)+\varphi(r,\beta,w)$ does not depend on $\beta$, and at $\beta=0$ it is $\varphi(r,\pi,-w)=0$, because $\int_0^\pi\cos(\tau\cos b)db=\pi J_0(\tau)=0$ and $\int_0^\pi\sin(\tau\cos b)db=0$.
So (0.1) holds. By (1.1) $V_\varphi(u_\beta)=2\,[\cos^2(\tau\cos\beta)+\sin^2(\tau\cos\beta)]\,\|h_1\|^2=2\|h_1\|^2$.
Finally $\cos(\tau\cos\beta)=J_0(\tau)+2\sum_{j\ge1}(-1)^jJ_{2j}(\tau)\cos2j\beta$ and $\sin(\tau\cos\beta)=2\sum_{j\ge0}(-1)^jJ_{2j+1}(\tau)\cos(2j+1)\beta$, so $k|g_k/r|\le2|J_k(\tau)|\max(|h_1|,|h_2|)\le C\frac{(\tau/2)^k}{k!}$, and $k(\sup|g_k/r|)^{1/k}$ is bounded. $\square$

## 4. Steps that an auditor should attack

(1) (1.1), in particular the half with $s<0$. (2) That $E$ is real on the whole real line and of exponential type $0$. (3) The last step in (a): differentiability at $r=0$. (4) The symmetries in (b).

## 5. Proposed sentence for the sheet (in place of the second sentence proposed in `constructor_A7.md`)

> Let $\varphi\in C^1(S^{d-1})$ be odd, and odd with respect to a hyperplane $v^\perp$ (for $d=3$: odd with a twofold axis $v$), and let the Fourier coefficients of $\varphi$ with respect to the rotations of a plane $P\ni v$ decay so fast that $k\|g_k/r\|^{1/k}\to0$, for example, let only finitely many of them be different from $0$. If $V_\varphi$ is constant on the unit circle of $P$, then $\varphi$ is linear. The growth condition is sharp. (For such functions $V_\varphi$ is a variance of real functions also for certain complex directions.)
