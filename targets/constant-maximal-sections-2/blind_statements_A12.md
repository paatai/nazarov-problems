Curated by Paata Ivanisvili

# Statements (setting and claims only)

**Setting.** $d\ge3$; for $\varphi\in C^1(S^{d-1})$, $u\in S^{d-1}$: $C_u=S^{d-1}\cap u^\perp$, $|C_u|$ its $(d-2)$-dimensional measure, $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for $\theta\in C_u$,
$$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{|C_u|}\Big(\int_{C_u}\partial_u\varphi\Big)^2 .$$
Let $P\subset\mathbb R^d$ be a plane, $v,v'$ an orthonormal basis of $P$, $S(P)$ the unit circle of $P$. Write $x=r(\cos\beta\,v'+\sin\beta\,v)+w$, $w\in P^\perp$, and let $D_+=\{(r,w):r>0,\ w\in P^\perp,\ r^2+|w|^2=1\}$. Consider real functions $\varphi\in C^1(S^{d-1})$ with
$$\varphi(-x)=-\varphi(x),\qquad\varphi(\mathsf S_vx)=-\varphi(x),\quad\mathsf S_v\text{ the reflection in the hyperplane }v^\perp.\tag{0.1}$$
Then $\varphi=\sum_{k\ge1}g_k(r,w)\sin k\beta$ with real functions $g_k$ on $D_+$.

**Theorem 49.** (a) Let $\varphi$ be as in (0.1), and suppose that $\lim_{k\to\infty}k\,(\sup_{D_+}|g_k/r|)^{1/k}=0$. If $V_\varphi$ is constant on the circle $S(P)$, then $\varphi$ is linear, $\varphi(x)=c\,\langle x,v\rangle$.
(b) The hypothesis on $g_k$ cannot be replaced by the boundedness of $k(\sup_{D_+}|g_k/r|)^{1/k}$: there is a function $\varphi\in C^\infty(S^{d-1})$ with (0.1) and with bounded $k(\sup_{D_+}|g_k/r|)^{1/k}$ for which $V_\varphi$ is a positive constant on $S(P)$.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
