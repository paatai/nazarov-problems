# Blind reconstruction B — target `phi-symmetric-measures`, claims B1–B4

Curated by Paata Ivanisvili. Role: blind reconstructor B, **level 1** (statements only). 2026-12-08.

**What I read:** `targets/ROLES.md`, `NOTE.md` §§1–3 only (source, precise statements, K1–K14), and the source TeX
`data/src/P110/main.tex`, §"The structure of $\varphi$-symmetric measures" (TeX l. 826–1160).
**What I did not read:** `NOTE.md` §4 onward, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction_A.md`, `code_*`, PROGRESS / STATE /
REPORT, and the problem entries. So this file gives independent proofs only. **It does not compare them with the written proof**;
the coordinator should do that.

**Given facts allowed by the task:** (T1) and (L1). **Neither is needed in the end.** (T1) is reproved as Corollary P3 (from the
Titchmarsh-type Lemma P2), and (L1) is reproved as Corollary 3.3 (from B1, B2 and P2).

**Verdicts (details in §7):** B1 VALID. B2 VALID (in (b) the density statement even holds on $B(y,\delta/2)$). B3 VALID. B4 VALID.

---

## 0. Conventions

* A *measure* is non-negative, locally finite and Borel on $\mathbb R^d$, hence Radon. $S=\operatorname{supp}\mu$ is closed and $\mu(\mathbb R^d\setminus S)=0$
  ($\mathbb R^d$ is second countable). An open set $O$ with $\mu(O)=0$ does not meet $S$.
* For $\varphi\in\mathfrak F$, fix $b>0$ with $\varphi>0$ on $[0,b)$ and $\varphi=0$ on $(b,\infty)$. Then $H_\mu(x,t)$ involves only
  $\mu|_{\bar B(x,bt)}$, and $|H_\mu(x,t)|\le bt\,\|\varphi\|_\infty\,\mu(\bar B(x,bt))$.
* For admissible $\varphi$: $0\le\varphi\le1$, $\varphi$ is continuous, $b\in(1,2)$ (NOTE §2), and $\varphi'$ is supported in $[1,b]$.
* *Shell measure.* For $x\in\mathbb R^d$ and Borel $A\subset(0,R]$, $\rho_x(A):=\int_{\{|x-y|\in A\}}(x-y)\,d\mu(y)$. This is an
  $\mathbb R^d$-valued measure with $|\rho_x|((0,R])\le R\,\mu(\bar B(x,R))$. For bounded Borel $F$ on $(0,\infty)$ with bounded support,
  $\int(x-y)F(|x-y|)\,d\mu(y)=\int F\,d\rho_x$ (the point $y=x$ contributes $0$). In particular $H_\mu(x,t)=\int_{(0,\infty)}\varphi(r/t)\,d\rho_x(r)$.
* $x$ is a *symmetric point* iff $\rho_x((0,r))=0$ for all $r>0$, iff $\rho_x=0$. $\operatorname{Sym}(\mu)$ is the set of all symmetric points $x\in\mathbb R^d$.

## 1. Preliminary lemmas (used in B2 and B4)

**Lemma P1 ($\operatorname{Sym}(\mu)$ is closed).** If $x_n\in\operatorname{Sym}(\mu)$ and $x_n\to x$, then $x\in\operatorname{Sym}(\mu)$.

*Proof.* Fix $r>0$ with $\mu(\partial B(x,r))=0$; all but countably many $r$ qualify. For $y\notin\partial B(x,r)$ we have
$(x_n-y)\mathbf 1_{B(x_n,r)}(y)\to(x-y)\mathbf 1_{B(x,r)}(y)$. For $n$ large the integrands are bounded by $(1+r+1)\mathbf 1_{B(x,r+1)}$,
which is $\mu$-integrable. By dominated convergence, $\int_{B(x,r)}(x-y)\,d\mu=\lim_n\int_{B(x_n,r)}(x_n-y)\,d\mu=0$. For an arbitrary $r$,
choose admissible $r_k\uparrow r$. Then $B(x,r_k)\uparrow B(x,r)$, and dominated convergence again gives $\int_{B(x,r)}(x-y)\,d\mu=0$. $\square$

**Lemma P2 (vanishing of $\rho_x$ near $0$ propagates; Titchmarsh).** Let $\varphi\in\mathfrak F$, let $\mu$ be a measure, and let $x\in\mathbb R^d$
satisfy $H_\mu(x,t)=0$ for all $t>0$ and $\rho_x|_{(0,\varepsilon)}=0$ for some $\varepsilon>0$. Then $\rho_x\equiv0$, i.e. $x\in\operatorname{Sym}(\mu)$.

*Proof.* Fix a unit vector $v$ and let $\sigma:=\langle\rho_x,v\rangle$. This is a real signed Radon measure on $(0,\infty)$, finite on every
$(0,R]$, with $\sigma|_{(0,\varepsilon)}=0$, and $\int\varphi(r/t)\,d\sigma(r)=\langle H_\mu(x,t),v\rangle=0$ for every $t>0$. Suppose $\sigma\neq0$, and put
$r_0:=\inf\operatorname{supp}\sigma\ge\varepsilon$. Let $\tilde\sigma$ be the image of $\sigma$ under $r\mapsto\log r$. It is a signed Radon measure on $\mathbb R$,
and $a_0:=\log r_0=\min\operatorname{supp}\tilde\sigma$, so $\tilde\sigma\ne0$ on every $[a_0,a_0+\eta)$. Let $\psi(w):=\varphi(e^{-w})$. Then $\psi$ is bounded
and Borel, $\psi=0$ on $(-\infty,-\log b)$ and $\psi>0$ on $(-\log b,\infty)$. Since $\varphi(r/e^\tau)=\psi(\tau-\log r)$,
$$(\psi*\tilde\sigma)(\tau):=\int\psi(\tau-s)\,d\tilde\sigma(s)=0\qquad(\tau\in\mathbb R).$$
Fix $T>0$, and set $\sigma_T:=\tilde\sigma|_{[a_0,a_0+T]}$ and $\psi_T:=\psi\,\mathbf 1_{[-\log b,-\log b+T]}$. Both are non-zero with compact support,
$\inf\operatorname{supp}\sigma_T=a_0$, and $\inf\operatorname{supp}\psi_T=-\log b$ (as a distribution: $\psi>0$ on $(-\log b,-\log b+T]$).

Let $\tau\le a_0-\log b+T$. In $(\psi*\tilde\sigma)(\tau)$ the integrand is non-zero only if $s\ge a_0$ and $\tau-s\ge-\log b$. Then
$s\in[a_0,a_0+T]$ and $\tau-s\in[-\log b,-\log b+T]$, so $(\psi_T*\sigma_T)(\tau)=(\psi*\tilde\sigma)(\tau)=0$. The bounded function $\psi_T*\sigma_T$,
which is the distributional convolution, therefore vanishes on $(-\infty,a_0-\log b+T]$.

The theorem of supports (K13, Hörmander Thm 4.3.3, $n=1$; this is Titchmarsh's theorem) gives
$\operatorname{ch}\operatorname{supp}(\psi_T*\sigma_T)=\operatorname{ch}\operatorname{supp}\psi_T+\operatorname{ch}\operatorname{supp}\sigma_T$. The right side is non-empty and its
infimum is $a_0-\log b$, a contradiction since $T>0$. Hence $\sigma=0$ for every $v$, i.e. $\rho_x=0$. $\square$

**Corollary P3 (this is (T1)).** Let $\varphi\in\mathfrak F$ and let $\mu$ be $\varphi$-symmetric. Every isolated point of $S$ is a symmetric point.

*Proof.* If $S\cap B(x,\varepsilon)=\{x\}$, then $\mu(B(x,\varepsilon)\setminus\{x\})=0$, so $\rho_x|_{(0,\varepsilon)}=0$. Apply P2. $\square$

**Lemma P4 (a symmetric point on a locally linear support gives a local reflection).** Let $L=y+\mathbb Re$ ($|e|=1$) with
$\mu(B(y,\delta)\setminus L)=0$. Define $\nu(E):=\mu(\{y+se:s\in E\})$ for Borel $E\subset(-\delta,\delta)$, so that $\mu|_{B(y,\delta)}$ is the image of $\nu$
under $\iota(s)=y+se$. If $z=y+pe\in\operatorname{Sym}(\mu)$ with $|p|<\delta$, and $\varrho:=\delta-|p|$, then $\nu(2p-E)=\nu(E)$ for every Borel
$E\subset(p-\varrho,p+\varrho)$.

*Proof.* Let $A\subset(0,\varrho)$ be Borel. Then $\{w:|z-w|\in A\}\subset B(z,\varrho)\subset B(y,\delta)$, where $\mu$ is carried by $L$. For $w=y+se$
we have $z-w=(p-s)e$. With $\nu_\pm(A):=\nu(p\pm A)$,
$0=\langle\rho_z(A),e\rangle=-\int_A r\,d\nu_+(r)+\int_A r\,d\nu_-(r)$. So $r\,d\nu_+=r\,d\nu_-$ on $(0,\varrho)$. Since $r>0$, it follows that
$\nu_+=\nu_-$ on each $[1/k,\varrho)$, hence on $(0,\varrho)$. For $E=p+A$ this reads $\nu(2p-E)=\nu(p-A)=\nu(p+A)=\nu(E)$. The case
$E\subset(p-\varrho,p)$ is symmetric, $E=\{p\}$ is trivial, and a general $E$ is handled by splitting it into these pieces. $\square$

## 2. Claim B1 (open pieces) — VALID

**Statement.** Let $\varphi\in\mathfrak F$, let $\mu$ be a measure on $\mathbb R^d$, and let $B:=B(x_0,r)$ and $t_0>0$, with $H_\mu(x,t)=0$ for
$x\in B$ and $t\in(0,t_0)$. Then $\mu|_B=c\,m_d|_B$ for some $c\ge0$.

*Proof.* Let $\eta\in C_c^\infty(B(0,1))$ be radial, $\eta\ge0$, $\int\eta=1$, and $\eta_\varepsilon:=\varepsilon^{-d}\eta(\cdot/\varepsilon)$. For $0<\varepsilon<r$
put $g_\varepsilon(w):=\int\eta_\varepsilon(w-y)\,d\mu(y)$; this is $C^\infty$.

*Step 1 (mollified equation).* Let $x\in B(x_0,r-\varepsilon)$ and $t\in(0,t_0)$. The function
$(w,y)\mapsto|x-w|\varphi(|x-w|/t)\eta_\varepsilon(w-y)$ is bounded by $bt\|\varphi\|_\infty\|\eta_\varepsilon\|_\infty\mathbf 1_{\bar B(x,bt)}(w)\mathbf 1_{B(x,bt+\varepsilon)}(y)$, which is
$dw\,d\mu$-integrable. By Fubini and the substitution $w=y+u$,
$$\int(x-w)\varphi\bigl(\tfrac{|x-w|}t\bigr)g_\varepsilon(w)\,dw=\int\eta_\varepsilon(u)\,H_\mu(x-u,t)\,du=0,$$
because $x-u\in B$ for $|u|<\varepsilon$.

*Step 2 (the equation forces $\nabla g_\varepsilon=0$).* For $g\in C^\infty$ and the same $x$,
$\int(x-w)\varphi(|x-w|/t)g(w)\,dw=\int z\,\varphi(|z|/t)\,g(x-z)\,dz$. Write $g(x-z)=g(x)-\nabla g(x)\cdot z+R(z)$ with
$|R(z)|\le\frac12M|z|^2$, where $M:=\sup_{\bar B(x,bt_0)}\|D^2g\|$. Since $\int z\varphi(|z|/t)\,dz=0$ and $\int z_iz_j\varphi(|z|/t)\,dz=\delta_{ij}c_\varphi t^{d+2}$,
with $c_\varphi:=\int z_1^2\varphi(|z|)\,dz\in(0,\infty)$ (because $\varphi\ge0$ and $\varphi>0$ on $[0,b)$),
$$\int z\,\varphi(|z|/t)\,g(x-z)\,dz=-c_\varphi t^{d+2}\nabla g(x)+O\bigl(M\|\varphi\|_\infty t^{d+3}\bigr).$$
For $g=g_\varepsilon$ the left side is $0$ for all $t\in(0,t_0)$. Dividing by $t^{d+2}$ and letting $t\to0$ gives $\nabla g_\varepsilon(x)=0$.

*Step 3 (limit).* Since $B(x_0,r-\varepsilon)$ is connected, $g_\varepsilon\equiv c_\varepsilon$ there. Let $f\in C_c(B)$. For $\varepsilon$ small, $\operatorname{supp}f\subset B(x_0,r-2\varepsilon)$, and
$\int f g_\varepsilon\,dm_d=\int(f*\eta_\varepsilon)\,d\mu$ ($\eta$ even). Also $f*\eta_\varepsilon\to f$ uniformly, with supports in a fixed compact subset of $B$.
Choosing $f=f_0\ge0$ with $\int f_0=1$ gives $c_\varepsilon=\int(f_0*\eta_\varepsilon)\,d\mu\to\int f_0\,d\mu=:c\ge0$. For every $f\in C_c(B)$ we then get
$\int f\,d\mu=\lim\int(f*\eta_\varepsilon)\,d\mu=\lim c_\varepsilon\int f\,dm_d=c\int f\,dm_d$. Uniqueness in the Riesz representation theorem gives
$\mu|_B=c\,m_d|_B$. $\square$

**Consequences** (stated in B1 for $\varphi$-symmetric $\mu$; this hypothesis is tacit in the claim and needed).
(i) If $S=\mathbb R^d$, the hypothesis holds on every $B(0,R)$ with any $t_0$, so $\mu|_{B(0,R)}=c_R\,m_d$. Restriction shows $c_R=c_{R'}$, hence
$\mu=c\,m_d$ with $c>0$.
(ii) If $S=P$ is an affine $k$-plane with $k\ge1$, take an affine isometry $\iota:\mathbb R^k\to P$ with linear part $\Lambda$ (an isometric embedding),
and let $\nu:=(\iota^{-1})_\#\mu$; this is possible because $\mu$ is carried by $P$. Then $H_\mu(\iota(s),t)=\Lambda H_\nu(s,t)$, so $\nu$ is $\varphi$-symmetric
on $\mathbb R^k$ with $\operatorname{supp}\nu=\mathbb R^k$. By (i), $\nu=c\,m_k$, and $\mu=c\,\iota_\#m_k=c\,\mathcal H^k|_P$. The case $k=0$ is trivial.

*Remarks.* The proof is purely local and needs no growth, no smoothness, no monotonicity and no continuity of $\varphi$. It is a local,
growth-free replacement for the "$u\equiv0\Rightarrow\mu=c\,m_n$" half of K6.

## 3. Claim B2 (half-space; segment) — VALID

Throughout this section, $\varphi\in\mathfrak F$ and $\mu$ is $\varphi$-symmetric on $\mathbb R^d$.

### 3.1 Part (a)

Let $x\in S$, $|n|=1$, $R>0$, and $S\cap B(x,R)\subset\{\langle y-x,n\rangle\ge0\}$. For $0<t<R/b$,
$$0=\langle H_\mu(x,t),n\rangle=\int\langle x-y,n\rangle\,\varphi\bigl(\tfrac{|x-y|}t\bigr)\,d\mu(y).$$
The integrand vanishes off $\bar B(x,bt)\subset B(x,R)$, and it is $\le0$ on $S\cap B(x,R)$, which carries $\mu|_{B(x,R)}$. Hence it is $0$
$\mu$-a.e. On the open set $O_t:=\{y:|y-x|<bt,\ \langle y-x,n\rangle>0\}$ the integrand is strictly negative because $\varphi>0$ on $[0,b)$. So
$\mu(O_t)=0$, hence $O_t\cap S=\varnothing$. Taking the union over $t<R/b$ gives $S\cap\{|y-x|<R,\ \langle y-x,n\rangle>0\}=\varnothing$, and
together with the hypothesis, $S\cap B(x,R)\subset\{\langle y-x,n\rangle=0\}$. $\square$

### 3.2 Part (b)

Let $y\in S$ be an accumulation point of $S$, and let $S\cap B(y,\delta)\subset L=y+\mathbb Re$. Then $\mu(B(y,\delta)\setminus L)=0$. Let $\nu$ be as in P4
and $A:=\operatorname{supp}\nu$, a relatively closed subset of $(-\delta,\delta)$. Then $S\cap B(y,\delta)=y+Ae$, and $0\in A$ is an accumulation point of $A$.
Put $U:=(-\delta/2,\delta/2)$.

*Step 1 (one-sided gaps force isolation).* Let $p\in A\cap U$, and suppose $(p,p+\ell)\cap A=\varnothing$ (or $(p-\ell,p)\cap A=\varnothing$) for some
$\ell>0$. Then $p$ is isolated in $A$. Indeed, let $R:=\min(\ell,\delta/2)$ and $z=y+pe$. Since $|p|+R<\delta$, $B(z,R)\subset B(y,\delta)$, so
$S\cap B(z,R)=\{y+se:s\in A,\ |s-p|<R\}\subset\{y+se:s\le p\}$, i.e. $\langle w-z,-e\rangle\ge0$ on $S\cap B(z,R)$. By (a),
$S\cap B(z,R)\subset\{\langle w-z,e\rangle=0\}\cap L=\{z\}$.

*Step 2 (isolated points are centres of local reflection).* If $p\in A$ is isolated and $|p|<\delta$, then $y+pe$ is isolated in $S$, hence lies in
$\operatorname{Sym}(\mu)$ by P3. By P4, $\nu(2p-E)=\nu(E)$ for Borel $E\subset(p-\varrho_p,p+\varrho_p)$, where $\varrho_p=\delta-|p|$ ($>\delta/2$ if $p\in U$).

*Step 3 (isolated points of $A$ do not accumulate in $U$).* Suppose $p_n\in A\cap U$ are pairwise distinct isolated points with
$p_n\to s^*\in U$. Fix $\eta\in(0,\delta/8)$ and $N$ with $|p_n-s^*|<\eta$ for $n\ge N$. For $n,m\ge N$ and Borel $E\subset B(s^*,\eta)$:
$E\subset B(p_m,2\eta)\subset(p_m-\varrho_{p_m},p_m+\varrho_{p_m})$, and $E':=2p_m-E\subset B(s^*,3\eta)\subset B(p_n,4\eta)\subset(p_n-\varrho_{p_n},p_n+\varrho_{p_n})$.
By Step 2 applied twice, $\nu(E+h)=\nu(2p_n-E')=\nu(E')=\nu(E)$ with $h=h_{nm}:=2(p_n-p_m)$. Hence for $f\in C_c^\infty(B(s^*,\eta/2))$ and
$|h|<\eta/2$, $\int f(s-h)\,d\nu(s)=\int f\,d\nu$. Choose $n_k\ne m_k\to\infty$, so that $h_k:=h_{n_km_k}\ne0$ and $h_k\to0$. Dominated convergence
(bound $\|f'\|_\infty\mathbf 1_{B(s^*,\eta)}$) gives
$0=\lim\int\frac{f(s-h_k)-f(s)}{h_k}\,d\nu(s)=-\int f'\,d\nu$. So $\nu$ has zero distributional derivative on $B(s^*,\eta/2)$ and equals $c\,m_1$
there. Since $p_n\in A\cap B(s^*,\eta/2)$ for large $n$, $c>0$, so $B(s^*,\eta/2)\subset A$, which contradicts the isolation of $p_n$.

*Step 4 (no gaps in $U$).* Suppose some $s_1\in U\setminus A$; replacing $e$ by $-e$ if needed, $s_1>0$. The set $A\cap[0,s_1]$ is compact and contains
$0$; let $p_0$ be its maximum. Then $p_0<s_1$ and $(p_0,s_1)\cap A=\varnothing$, so $p_0$ is isolated (Step 1). Since $0$ is not isolated, $p_0>0$. Inductively, if
$p_j\in(0,s_1)$ is an isolated point of $A$, then $A\cap[0,p_j)$ is compact and contains $0$, so $p_{j+1}:=\max(A\cap[0,p_j))<p_j$ exists. It has
the right gap $(p_{j+1},p_j)$, so it is isolated (Step 1) and therefore $\ne0$. This gives an infinite, strictly decreasing sequence of
isolated points of $A$ in $(0,s_1)$, whose limit lies in $[0,s_1)\subset U$. That contradicts Step 3. Hence $U\subset A$, i.e.
$L\cap B(y,\delta/2)\subset S$.

*Step 5 (density).* Extend $\nu$ by $0$ to a measure $\tilde\nu$ on $\mathbb R$. For $|s_0|<\delta/2$ and $0<t<\delta/(2b)$, the point $z=y+s_0e$ lies in $S$ (Step 4) and
$\bar B(z,bt)\subset B(y,\delta)$, so $0=H_\mu(z,t)=e\,H_{\tilde\nu}(s_0,t)$. By B1 (with $d=1$, ball $U$, $t_0=\delta/(2b)$), $\tilde\nu|_U=c\,m_1|_U$, and
$c>0$ because $0\in A$. Hence $\mu|_{B(y,\delta/2)}=c\,\mathcal H^1|_{L\cap B(y,\delta/2)}$, which is stronger than the claimed statement on $B(y,\delta/4)$.

*Step 6 ($y$ is symmetric).* For Borel $A'\subset(0,\delta/2)$, $\rho_y(A')=c\int_{\{|s|\in A'\}}(-s)e\,ds=0$. So $\rho_y|_{(0,\delta/2)}=0$, and P2 gives
$\rho_y\equiv0$. $\square$

### 3.3 By-product: (L1) reproved

**Corollary 3.3.** For $\varphi\in\mathfrak F$, the non-zero $\varphi$-symmetric measures on $\mathbb R$ are exactly $c\delta_p$, $c\,m_1$, and
$\sum_nw_n\delta_{p+nh}$ with $h>0$ and $w_{n+2}=w_n>0$ (the "only" direction is proved here; the converse is the easy direct computation).

*Proof.* If $S$ has an accumulation point $y$, apply B2(b) with $L=\mathbb R$ and arbitrary $\delta$: $S=\mathbb R$, and B1(i) gives $\mu=c\,m_1$. Otherwise every
point of $S$ is isolated, hence symmetric (P3). P4, applied with $y=p$ and arbitrarily large $\delta$, shows that $\mu$ is invariant under the reflection
$s\mapsto2p-s$ for each $p\in S$. If $S=\{p\}$, then $\mu=c\delta_p$. Otherwise take consecutive points $p<q$ of $S$ (possible since $S$ is closed and has no
accumulation point, so each $S\cap[p,p+M]$ is finite), and let $h=q-p$.
Reflecting about $p+jh$ maps $p+(j-1)h\mapsto p+(j+1)h$ and the empty gap $(p+(j-1)h,p+jh)$ onto $(p+jh,p+(j+1)h)$. By induction in both
directions, $S=p+h\mathbb Z$. The same reflections give $w_{j-1}=w_{j+1}$, where $w_j=\mu(\{p+jh\})>0$. $\square$

## 4. Claim B3 (growth) — VALID

### 4.1 Check of K4 (JNT Lemma 4.4) and its inputs in the TeX

Throughout, $\mathcal I(r):=\mathcal I_\mu(B(0,r))=\int\varphi(|y|/r)\,d\mu(y)$ with admissible $\varphi$, $\tau=1000\sqrt d$ and $C_\tau>\tau^d$.

* **K1 (l. 891–901)** is the only one of K1–K4 that uses power growth. It is **not** used in the proofs of K2–K4.
* **K2 (l. 926–970).** The inputs are: Taylor's formula for $\psi(x)=\varphi(|x|)\in C_0^\infty(B(0,2))$; the remainder bound
  $|E_{x,r}(y)|\le C|x|^2r^{-2}\mathbf 1_{B(0,3r)}(y)\le C|x|^2r^{-2}\varphi(|y|/3r)$ for $r>|x|$; $\varphi$-symmetry at $0$ and at $x$; and, for
  $r\in[R,2R]$ with $R$ doubling, $\mathcal I(3r)\le\mathcal I(\tau R)\le C_\tau\mathcal I(R)\le C_\tau\mathcal I(r)$ ($\mathcal I$ is non-decreasing because $\varphi$ is
  non-increasing). I re-derived the display before (TeX "afterTaylor"). **No growth hypothesis.**
* **K3 (l. 973–1001).** The map $x\mapsto x+\mathcal I(r)^{-1}\int\frac yr\varphi'(\frac{|y|}r)\langle\frac y{|y|},x\rangle d\mu$ is linear, so K2 at
  $x_1,\dots,x_k$ transfers to the Gram–Schmidt basis $v_j$. Then $\sum_j\langle y,v_j\rangle^2=|y|^2$ on $\operatorname{supp}\mu\subset V$, and
  $r\,\mathcal I'(r)=-\int\frac{|y|}r\varphi'(\frac{|y|}r)\,d\mu$. JNT do not state the differentiability of $\mathcal I$, but it is immediate:
  $|\partial_r\varphi(|y|/r)|\le2r^{-1}\|\varphi'\|_\infty\mathbf 1_{\{|y|\le2r\}}$, so $\mathcal I\in C^1(0,\infty)$ by dominated convergence. The term $y=0$ is harmless
  since $\varphi'=0$ on $[0,1)$. **No growth hypothesis.**
* **K4 (l. 1003–1028).** By K3, choose $R_0>\max|x_j|$ such that every doubling $R\ge R_0$ satisfies $\mathcal I(2R)\ge2^{k-\varepsilon/2}\mathcal I(R)$; this
  integrates $(\log\mathcal I)'\ge(k-\varepsilon/2)/r$, and $\mathcal I>0$ because $\mathcal I(r)\ge\mu(B(0,r))>0$ as $0\in S$. Every non-doubling $R$ satisfies
  $\mathcal I(\tau R)\ge C_\tau\mathcal I(R)\ge\tau^{k-\varepsilon/2}\mathcal I(R)$ (because $C_\tau>\tau^d\ge\tau^{k}$). Iterating produces $R_j\uparrow\infty$ with ratios in $\{2,\tau\}$ and
  $\mathcal I(R_j)\ge(R_j/R_0)^{k-\varepsilon/2}\mathcal I(R_0)$. Monotonicity of $\mathcal I$ then gives
  $\mathcal I(R)\ge\tau^{-(k-\varepsilon/2)}(R/R_0)^{k-\varepsilon/2}\mathcal I(R_0)$ for all $R\ge R_0$. **No growth hypothesis is used**, which confirms NOTE K4.
  In fact $\lim_{R\to\infty}\mathcal I(R)/R^{k-\varepsilon}=+\infty$ (a limit, not only a liminf). The case $k=0$ is trivial.
* **K6 (l. 1081–1127)** assumes power growth explicitly. It is used for the convergence and analyticity of $u=v*\mu$ (the Fubini step at l. 1071–1077
  needs $g$ to decay faster than the growth of $\mu$) and for temperedness (footnote at l. 1099). **K6 is not used below.** B1 replaces its
  "$u\equiv0\Rightarrow\mu=c\,m_n$" half locally and without growth. In B4, a moment argument (§5, Step 4) replaces the Fourier argument, which would
  fail because $\mu$ need not be tempered under Gaussian growth.

### 4.2 Proof of B3

Let $\varphi$ be admissible, $\mu\ne0$ $\varphi$-symmetric, $x_0\in S$, and $k=\dim\operatorname{aff}S$. Translate so that $x_0=0$; translation preserves
$\varphi$-symmetry. Then $0\in S$ and $\operatorname{aff}S=\operatorname{span}S$. Suppose $k>s$ and put $\varepsilon:=k-s>0$. Since $0\le\varphi\le1$ and
$\operatorname{supp}\varphi\subset[0,2)$, we have $\mu(B(0,R))\ge\mathcal I(R/2)$, so
$$\frac{\mu(B(0,R))}{R^{s}}\ \ge\ 2^{-s}\,\frac{\mathcal I(R/2)}{(R/2)^{k-\varepsilon}}\ \xrightarrow[R\to\infty]{}\ \infty$$
by K4. This contradicts $\liminf_R\mu(B(x_0,R))/R^s<\infty$. Hence $k\le s$. (For $s<0$ the hypothesis can never hold, since $\mu(B(x_0,R))\ge\mu(B(x_0,1))>0$.)

*The case $s<2$.* Then $k\in\{0,1\}$.
If $k=0$, then $S=\{p\}$ and $\mu=c\delta_p$ with $c>0$; after translating $p$ to $0$, this lies in $\mathcal J_d$ with $V=\{0\}$, $E=\{0\}$, $f(0)=c$.
If $k=1$, then $S\subset L$, a line $p+\mathbb Re$. The push-forward to $\mathbb R$ under the isometry is $\varphi$-symmetric with the same support, so by (L1) or
Corollary 3.3 it is $c\,m_1$ or $\sum_nw_n\delta_{p+nh}$ ($w_{n+2}=w_n>0$); $c\delta_p$ is excluded because $k=1$. In the first case,
$\mu=c\,\mathcal H^1|_L$, and after translating a point of $L$ to $0$ this lies in $\mathcal J_d$ with $V=L$, $E=\{0\}$, $f(0)=c$. In the second case,
$\mu=\sum_nw_n\delta_{p+nhe}$; translating $p+n_0he$ to $0$ shifts the index and keeps 2-periodicity. This lies in $\mathcal J_d$ with $V=\{0\}$,
$E=h\mathbb Ze$ (uniformly discrete, $E\cap V=\{0\}$, $2(mhe)-nhe=(2m-n)he\in E$) and $f(nhe)=w_n$; symmetry of $f$ holds because
$2m-n\equiv n\pmod2$. $\square$

*Sharpness:* the honeycomb example is given in the task. It is consistent here: it has $k=2\le s=2$ and is not in $\mathcal J_2$, because its
support is not symmetric about each of its points. A numerical check of its $\varphi$-symmetry is in §6.

## 5. Claim B4 (Theorem P) — VALID

**Statement.** Let $\varphi$ be admissible and $\mu$ $\varphi$-symmetric on $\mathbb R^2$ with $\mu(B(0,R))\le Ce^{AR^2}$ for $R\ge1$. Then $S\subset\operatorname{Sym}(\mu)$.

**Plan.** Gaussian growth is used only in Steps 1–4. They produce either $\mu=c\,m_2$, or a real-analytic $f\not\equiv0$ on $\mathbb R^2$ with
$S\subset f^{-1}(0)$. The rest (Steps 6–8) is local. It uses the local structure of planar analytic curves, B2(a), B2(b), P1, P2 and P3.

Assume without loss of generality $A>0$. Let $C_1\ge C$ be such that $\mu(B(0,R))\le C_1e^{AR^2}$ for all $R>0$. Fix $\lambda$ with $\pi\lambda>8A$, and put
$\psi(u):=\varphi(u)-\varphi(2u)$. Then $\psi$ is continuous, $0\le\psi\le1$, and $\psi=0$ on $[0,\tfrac12)\cup[b,\infty)$.

*Step 1 (Gaussian integrability).* For $a>A$ and $M>0$, $\sup_{|x|\le M}\int e^{-a|x-w|^2}d\mu(w)<\infty$. Indeed, choose $\theta>0$ with
$a':=a/(1+\theta)>A$. From $|w|^2\le(1+\theta)|x-w|^2+(1+\theta^{-1})|x|^2$ we get $e^{-a|x-w|^2}\le e^{a'(1+\theta^{-1})M^2}e^{-a'|w|^2}$, and
$\int e^{-a'|w|^2}d\mu\le\sum_{k\ge0}e^{-a'k^2}\mu(B(0,k+1))\le C_1\sum_ke^{-a'k^2+A(k+1)^2}<\infty$.

*Step 2 (the functions $u_m$).* For $x\in\mathbb R^2$ and $t>0$, let
$h_x(t):=H_\mu(x,t)-H_\mu(x,t/2)=\int(x-y)\psi(|x-y|/t)\,d\mu(y)$. Then $|h_x(t)|\le2t\,\mu(B(x,2t))$. Moreover
$\mu(B(x,2t))\le C_1e^{A(|x|+2t)^2}\le C_1e^{3A|x|^2}e^{6At^2}$. For $m=0,1,2,\dots$ define
$$u_m(x):=\int_0^\infty t^{2m-1}e^{-\pi\lambda t^2}h_x(t)\,dt.$$
The double integral $\int_0^\infty\!\int t^{2m-1}e^{-\pi\lambda t^2}|x-y|\psi(|x-y|/t)\,d\mu(y)\,dt\le\int_0^\infty2t^{2m}e^{-\pi\lambda t^2}\mu(B(x,2t))\,dt$ is finite
because $\pi\lambda>6A$. Fubini and the substitution $t=r/s$ then give
$$u_m(x)=\int V_m(x-y)\,d\mu(y),\qquad V_m(z)=z\,K_m(|z|),\qquad K_m(r)=r^{2m}\!\int_{1/2}^{b}s^{-2m-1}e^{-\pi\lambda r^2/s^2}\psi(s)\,ds .$$

*Step 3 (real analyticity).* Let $\zeta\cdot\zeta:=\zeta_1^2+\zeta_2^2$. The map
$\tilde V_m(\zeta):=\zeta(\zeta\cdot\zeta)^m\int_{1/2}^bs^{-2m-1}e^{-\pi\lambda(\zeta\cdot\zeta)/s^2}\psi(s)\,ds$ is entire on $\mathbb C^2$ and equals $V_m$ on $\mathbb R^2$.
Let $\zeta=x+iy$ with $|y|\le1$ and $w\in\mathbb R^2$. Then $\operatorname{Re}((\zeta-w)\cdot(\zeta-w))=|x-w|^2-|y|^2$, and since $s\in[\tfrac12,2]$,
$|\tilde V_m(\zeta-w)|\le C_m(1+|x-w|)^{2m+1}e^{4\pi\lambda}e^{-\pi\lambda|x-w|^2/4}\le C_m'e^{-a|x-w|^2}$ for a fixed $a\in(A,\pi\lambda/4)$; this interval is
non-empty because $\pi\lambda/4>2A$. By Step 1, $\tilde u_m(\zeta):=\int\tilde V_m(\zeta-w)\,d\mu(w)$ converges uniformly on
$\{|\operatorname{Re}\zeta|\le M,\ |\operatorname{Im}\zeta|\le1\}$ for every $M$. It is continuous there, and holomorphic in each variable by Morera and Fubini. By Osgood's
lemma it is holomorphic on the tube $\{|\operatorname{Im}\zeta|<1\}$. Hence $u_m=\tilde u_m|_{\mathbb R^2}$ is real-analytic on $\mathbb R^2$.

*Step 4 (the "symmetric set" is analytic).* Let $\Sigma:=\{x\in\mathbb R^2:H_\mu(x,t)=0\ \forall t>0\}$; by $\varphi$-symmetry $S\subset\Sigma$.
**Claim:** $\Sigma=\bigcap_{m\ge0}u_m^{-1}(0)$. The inclusion "$\subset$" holds because $h_x\equiv0$ on $\Sigma$. For "$\supset$", let $u_m(x)=0$ for all $m$, and
set $F(s):=h_x(\sqrt s)e^{-\pi\lambda s}/(2s)$ on $(0,\infty)$. With $s=t^2$, $\int_0^\infty s^mF(s)\,ds=u_m(x)=0$ for all $m$. Also
$|F(s)|\le s^{-1/2}\mu(B(x,2\sqrt s))e^{-\pi\lambda s}\le C_xs^{-1/2}e^{-(\pi\lambda-6A)s}$, so $\int e^{\kappa s}|F(s)|\,ds<\infty$ with
$\kappa:=(\pi\lambda-6A)/2>0$. The function $G(\zeta):=\int_0^\infty F(s)e^{\zeta s}ds$ is holomorphic on $\{\operatorname{Re}\zeta<\kappa\}$ with
$G^{(m)}(0)=\int s^mF=0$ for all $m$, so $G\equiv0$. In particular the Fourier transform of $F\mathbf 1_{(0,\infty)}\in L^1$ vanishes, so $F=0$ a.e. and
$h_x(t)=0$ for a.e. $t$. Since $\varphi$ is continuous, $h_x$ is continuous by dominated convergence, so $h_x\equiv0$. Then
$H_\mu(x,t)=H_\mu(x,2^{-n}t)\to0$, because $|H_\mu(x,\tau)|\le2\tau\mu(B(x,2\tau))\to0$. So $x\in\Sigma$.

*Step 5 (dichotomy).* If $\Sigma=\mathbb R^2$, then B1 on every ball gives $\mu=c\,m_2$, and every point of $\mathbb R^2$ is symmetric. Otherwise some
coordinate $f$ of some $u_m$ is $\not\equiv0$. Then $f$ is real-analytic on the connected set $\mathbb R^2$, so it vanishes identically near no point, and
$S\subset\Sigma\subset Z(f):=f^{-1}(0)$.

*Step 6 (local structure of $Z(f)$; standard).* **Lemma LS.** Let $f$ be real-analytic near $p\in\mathbb R^2$, $f(p)=0$, and $f\not\equiv0$ near $p$.
Then there are $\varepsilon>0$ and finitely many (possibly no) real-analytic maps $\gamma_j:(-\eta_j,\eta_j)\to\mathbb R^2$ with $\gamma_j(0)=p$. Writing
$\Gamma_j:=\gamma_j((0,\eta_j))$, they satisfy:
(LS1) $Z(f)\cap B(p,\varepsilon)\setminus\{p\}\subset\bigcup_j\Gamma_j$, and the $\Gamma_j$ are pairwise disjoint.
(LS2) $\gamma_j'\neq0$ on $(0,\eta_j)$, and $\gamma_j$ is a homeomorphism of $(0,\eta_j)$ onto $\Gamma_j$.
(LS3) For every $y=\gamma_j(\tau_0)\in Z(f)\cap B(p,\varepsilon)\setminus\{p\}$ and every $\theta>0$ there is $\delta>0$ with
$Z(f)\cap B(y,\delta)\subset\gamma_j((\tau_0-\theta,\tau_0+\theta))$.
(LS4) For each $j$, either $\Gamma_j$ lies on a ray $p+(0,\infty)e_j$ and $\Gamma_j\cap B(p,\varepsilon)=(p,p+\varepsilon e_j)=:I_j$ (a *straight* branch), or
$\det(\gamma_j'(\tau),\gamma_j''(\tau))\ne0$ whenever $\gamma_j(\tau)\in B(p,\varepsilon)$ (a *curved* branch).
All four properties survive decreasing $\varepsilon$.

*Proof (Weierstrass preparation and Newton–Puiseux; see e.g. Krantz–Parks, *A Primer of Real Analytic Functions*, and Casas-Alvero,
*Singularities of Plane Curves*, Ch. 1).*

1. Rotate about $p$ so that $f(p+(0,x_2))\not\equiv0$; take a direction where the lowest-order Taylor form of $f$ at $p$ is non-zero.
2. By the real Weierstrass preparation theorem, on a box $Q=\{|x_1|<\varepsilon_1,|x_2|<\varepsilon_2\}$ we have $f(p+x)=U(x)W(x)$. Here $U\ne0$ on $Q$ and
   $W=x_2^k+\sum_ia_i(x_1)x_2^{k-i}$ with real-analytic $a_i(0)=0$. Replace $W$ by $W_0$, the product of its distinct monic irreducible factors in
   $\mathbb R\{x_1\}[x_2]$. In characteristic $0$ its discriminant $D\in\mathbb R\{x_1\}$ is non-zero, so after shrinking, $D(x_1)\ne0$ for $0<|x_1|<\varepsilon_1$.
3. On $(0,\varepsilon_1)$ the roots of $W_0(x_1,\cdot)$ are simple. So the real roots are real-analytic functions $g_1<\dots<g_n$ (implicit function
   theorem), and their number is constant: a real root can leave $\mathbb R$ only by colliding with its conjugate. Each $g_i(x_1)\to0$ as $x_1\downarrow0$.
4. By Newton–Puiseux, $g_i(\tau^q)=G_i(\tau)$ for some $q\ge1$ and a convergent power series $G_i$; its coefficients are real because $G_i$ is real on
   $(0,\cdot)$. Set $\gamma_i(\tau):=p+(\tau^q,G_i(\tau))$. Do the same on $(-\varepsilon_1,0)$ with $(-\tau^q,G(\tau))$.
5. On $\{x_1=0\}$, $W(0,x_2)=x_2^k$, so $p$ is the only zero there.
6. Take $\varepsilon<\min(\varepsilon_1,\varepsilon_2)$. (LS1) holds because distinct roots give disjoint graphs. (LS2) holds because the first coordinate of $\gamma_i'$ is
   $\pm q\tau^{q-1}\ne0$ and projection to $x_1$ is a homeomorphism. (LS3) holds because the other graphs stay a positive distance from $y$ near $x_1=y_1$.
7. For (LS4), $\kappa_i:=\det(\gamma_i',\gamma_i'')$ is analytic near $\tau=0$. If $\kappa_i\equiv0$, the unit tangent has zero derivative, so $\Gamma_i$ is a
   segment from $p$ whose $x_1$-projection is $(0,\varepsilon_1)$; hence its length exceeds $\varepsilon$ and $\Gamma_i\cap B(p,\varepsilon)=I_i$. Otherwise $\kappa_i\ne0$ on
   some $(0,\eta_i'')$. Since $|\gamma_i(\tau)-p|\ge\tau^q$, taking $\varepsilon\le(\eta_i'')^q$ gives (LS4). $\square$

*Step 7 (points of $S$ on curved branches are isolated).* Let $p\in S$ and $\varepsilon$, $\Gamma_j$ be as in LS for $f$ from Step 5. Let
$y=\gamma_j(\tau_0)\in S\cap B(p,\varepsilon)$ with $\Gamma_j$ curved. Let $N\perp\gamma_j'(\tau_0)$ be the unit vector with $\langle\gamma_j''(\tau_0),N\rangle>0$; it exists
because $\kappa_j(\tau_0)\ne0$. The function $F(\tau):=\langle\gamma_j(\tau)-y,N\rangle$ has $F(\tau_0)=F'(\tau_0)=0<F''(\tau_0)$, so $F>0$ on
$(\tau_0-\theta,\tau_0+\theta)\setminus\{\tau_0\}$ for some $\theta>0$. By (LS3) there is $\delta>0$ with
$S\cap B(y,\delta)\subset Z(f)\cap B(y,\delta)\subset\gamma_j((\tau_0-\theta,\tau_0+\theta))$. Hence $S\cap B(y,\delta)\subset\{\langle w-y,N\rangle\ge0\}$, with equality only
at $w=y$. B2(a) gives $S\cap B(y,\delta)\subset\{\langle w-y,N\rangle=0\}$, so $S\cap B(y,\delta)=\{y\}$.

*Step 8 (every $p\in S$ is symmetric).* There are three cases.
**(a)** If $p$ is isolated in $S$, then $p\in\operatorname{Sym}(\mu)$ by P3.
**(b)** If $p$ is a limit of isolated points of $S$, then $p\in\operatorname{Sym}(\mu)$ by P3 and P1.
**(c)** Otherwise, decrease $\varepsilon$ so that $B(p,\varepsilon)$ contains no isolated point of $S$ except $p$. Then $S\cap B(p,\varepsilon)\setminus\{p\}\ne\varnothing$, and each of
its points lies on some $\Gamma_j$ (LS1). By Step 7 that branch is not curved, so it is straight.

Fix a straight branch $j$, let $L_j:=p+\mathbb Re_j$, and let $y\in S\cap I_j$. By (LS3) pick $\delta_y<\min(|y-p|,\varepsilon-|y-p|)$ with
$S\cap B(y,\delta_y)\subset\Gamma_j\subset L_j$. Since $y$ is an accumulation point of $S$, B2(b) gives $L_j\cap B(y,\delta_y/2)\subset S$ (note
$L_j\cap B(y,\delta_y/2)\subset I_j$) and $\mu|_{B(y,\delta_y/4)}=c_y\mathcal H^1|_{L_j}$ with $c_y>0$. So $S\cap I_j$ is open in $I_j$. It is also closed in $I_j$,
and $I_j$ is connected, so $S\cap I_j\in\{\varnothing,I_j\}$. Let $J:=\{j\text{ straight}:I_j\subset S\}$; it is non-empty. On $I_j$ ($j\in J$), $y\mapsto c_y$ is locally
constant (overlapping balls), hence constant $=c_j>0$. Covering $I_j$ by countably many balls $B(y,\delta_y/4)$ gives $\mu|_{I_j}=c_j\mathcal H^1|_{I_j}$. Since
$\mu(B(p,\varepsilon)\setminus S)=0$ and $S\cap B(p,\varepsilon)=\{p\}\sqcup\bigsqcup_{j\in J}I_j$,
$$\mu|_{B(p,\varepsilon)}=\mu(\{p\})\delta_p+\sum_{j\in J}c_j\,\mathcal H^1|_{I_j}.$$
For Borel $A\subset(0,\varepsilon)$ this gives $\rho_p(A)=-\bigl(\sum_{j\in J}c_je_j\bigr)\int_Ar\,dr$. For $0<t<\varepsilon/b$, $\varphi$-symmetry at $p$ gives
$$0=H_\mu(p,t)=-\Bigl(\sum_{j\in J}c_je_j\Bigr)t^2\int_0^b\varphi(u)\,u\,du,\qquad\int_0^b\varphi(u)u\,du\ge\tfrac12 .$$
So $\sum_{j\in J}c_je_j=0$, hence $\rho_p|_{(0,\varepsilon)}=0$, and P2 gives $p\in\operatorname{Sym}(\mu)$. $\square$

*Remarks on B4.*
(1) Case (c) allows "stars" $\{p\}\cup\bigcup_{j\in J}I_j$ with $\sum c_je_j=0$, e.g. three rays at $120^\circ$. B4 only needs the centre to be a symmetric
point, and it is, whether or not such local stars can occur in a $\varphi$-symmetric measure. A whole 3-ray star is not $\varphi$-symmetric (§6, N3).
(2) The growth hypothesis enters only through Steps 1–4. The local Steps 6–8 show more: for admissible $\varphi$, any $\varphi$-symmetric planar $\mu$ whose
support lies locally in the zero set of a non-trivial real-analytic function is Mattila-symmetric.
(3) The only properties of admissible $\varphi$ used in B4 beyond $\mathfrak F$ are continuity (for $h_x$), $0\le\varphi\le1$ and $\operatorname{supp}\varphi\subset[0,2)$ (for
the bounds). B2, P2 and P3 hold for all $\varphi\in\mathfrak F$.

## 6. Numerics (evidence only; `code_blindB/sanity_checks.py`, runs in under 1 s)

These use the admissible $\varphi$ that equals $1$ on $[0,1]$, is $0$ on $[1.8,\infty)$, and has a $C^\infty$ monotone transition ($b=1.8$).

* **N1 (honeycomb, used for B3 sharpness).** Vertices within radius 60, unit weights, at 4 vertices of both sublattices and
  $t\in\{0.7,1.3,2.9,6.1,11.7\}$: $\max|H|/\sum|x-y|\varphi=8.6\cdot10^{-16}$. The vertex set is not symmetric about the vertex $0$, since
  $(0,-1)$ is not a vertex. This agrees with the given example.
* **N2 (curved support, B2(a) / B4 Step 7).** Arc length on the unit circle at $x=(1,0)$: $H_1/t^3=0.93835,0.93399,0.93292,0.93265$ for
  $t=0.2,\dots,0.025$, converging to $\int_0^bu^2\varphi=0.93256$; $H_2=0$. A curved support produces a normal force of order $\kappa t^3$.
* **N3 (3-ray star, B4 Remark 1).** At the centre $|H|\le10^{-14}$ ($t=1,4$). At $x=(0,2)$ on a ray, $H=(0,8.47)$ for $t=3$, and $H\approx0$ for $t=0.5$
  (the ball then sees only the straight ray). So the star is locally symmetric at its centre but is not $\varphi$-symmetric.
* **N4 (B1, Taylor step, $d=2$).** For a smooth $g$, $\int z\varphi(|z|/t)g(x-z)\,dz/t^4=(-1.04539,-0.49854)$, $(-1.04594,-0.49907)$,
  $(-1.04608,-0.49920)$ for $t=0.2,0.1,0.05$, against $-c_\varphi\nabla g(x)=(-1.04612,-0.49924)$.

## 7. Verdicts and what had to change

| claim | verdict | ingredients of my proof |
|---|---|---|
| B1 | **VALID** | mollification + second-order Taylor expansion; Riesz uniqueness |
| B2 | **VALID** | (a) sign argument; (b) (a) + P2/P3 + P4 + a small-translation argument + B1 |
| B3 | **VALID** | K4 (re-checked: no growth hypothesis) + (L1), which is itself reproved as Cor. 3.3 |
| B4 | **VALID** | Gaussian moments → analytic zero set; Weierstrass–Puiseux local structure; B2(a), B2(b), P1, P2, P3 |

**Changes or precisions (none affects the truth of B1–B4 as stated):**
1. B1: the two "consequences" tacitly assume $\mu$ is $\varphi$-symmetric. The main statement needs no growth, smoothness or monotonicity of $\varphi$.
2. B2(b): the conclusion "$y$ is a symmetric point" does **not** follow from the local picture alone. It needs the global propagation Lemma P2
   (Titchmarsh / theorem of supports, K13), because $\rho_y$ is a priori known to vanish only on $(0,\delta/2)$. The gap-filling step needs local reflection
   symmetry about isolated points (P3 + P4) and the fact that isolated points cannot accumulate (Step 3). The density statement holds on
   $B(y,\delta/2)$, not only on $B(y,\delta/4)$.
3. K4 (JNT Lemma 4.4): confirmed growth-free. The proof uses only K2 and K3, which are growth-free; only K1 needs power growth. Small unstated
   points are filled in §4.1: $\mathcal I\in C^1$, $\mathcal I>0$, $C_\tau\ge\tau^{k-\varepsilon/2}$, and the conclusion is in fact a limit. K6 genuinely needs power growth
   (convergence of $u$ and temperedness), and none of B1–B4 uses it.
4. B4: JNT's Fourier/temperedness step is unavailable under Gaussian growth. It is replaced by a moment-determinacy argument (Step 4) showing that
   $\{x:H_\mu(x,\cdot)\equiv0\}$ is a real-analytic set. The proof also uses the standard local structure of plane real-analytic curves (Lemma LS), quoted
   with a proof sketch. Case (c) of Step 8 does not exclude "stars" with $\sum c_je_j=0$; it is not needed, since their centres are symmetric anyway.
5. The given facts (T1) and (L1) are not needed: (T1) = Cor. P3 and (L1) = Cor. 3.3.

**Comparison with the written proof:** not done (blind role; `constructor_A.md` was not opened).

