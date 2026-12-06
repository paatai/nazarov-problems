# Constructor A — lp-boundary (P142-Q2): convergence to the p-harmonic extension

Author: Paata Ivanisvili. Role: constructor A (also note-writer). Date 2026-12-06.
Tags: [proved, unaudited] = complete proof below, not yet audited; [cited: …] = taken from a source, hypotheses checked;
[numerical] = evidence only; [failed] = route checked not to work; [open] = not proved; [heuristic].
GPZ = C. Gan, Y. Peres, J. Zuo, arXiv:2512.05424v2 (3 Nov 2026, unrefereed). ANP = arXiv:2508.19411.

## 0. Results and what is new relative to GPZ

Notation (as in NOTE.md §2): $n=|I|$ **interior** vertices, $E_I$ interior edges, $D=\max\{1,2|E_I|/n\}\in[1,n]$,
$F_*(n,p,D)^{-1}=n^3D^{\theta_p}$ for $p\ge2$, $\theta_p=(3-p)_+/(p-1)$, so $F_*^{-1}\le n^{\beta_p}$. No assumption on $|B|$ or on
boundary degrees anywhere. $\epsilon\in(0,\frac12]$ unless stated.

| # | statement | tag |
|---|---|---|
| T1 | $p=2$: $\mathbb E\tau_2(\epsilon)\le 2n\,\mathrm{Tr}(\mathcal G)\lceil\log_2\frac1\epsilon\rceil\le 2n^4\lceil\log_2\frac1\epsilon\rceil$ for all $\epsilon\in(0,1)$ | [proved, unaudited] |
| C1 | any $p>1$, every interior vertex of degree $\le2$: $\mathbb E\tau_p(\epsilon)\le 2n^3\lceil\log_2\frac1\epsilon\rceil$ | [proved, unaudited] |
| L | any $p>1$, cycle with one pinned vertex: $\mathbb E\tau_p(\epsilon)\ge\frac{n^3}{13}\log\frac1{2\epsilon}-1$ for $\frac12e^{-n^2/1510}\le\epsilon\le\frac14$ | [proved, unaudited] |
| T2 | $p\ge2$: $\mathbb E\tau_p(\epsilon)\le 2nH_n+C_pF_*(n,p,D)^{-1}\log\frac{2n}\epsilon\le C_p'n^{\beta_p}\log\frac{2n}{\epsilon}$ | [proved, unaudited] |
| T3 | any $p>1$: $\mathbb E\tau_p(\epsilon)\le\sum_{k<\lceil\log_2(1/\epsilon)\rceil}(S^+(2^{-k})+S^-(2^{-k}))$ (per-scale reduction) | [proved, unaudited] |
| T4 | $p\ge2$, constant boundary data: $\mathbb E\tau_p(\epsilon)\le nH_n+C_pF_*(n,p,D)^{-1}(1+\log D+\log\frac1\epsilon)$ | [proved, unaudited] |
| ML | $S^\pm(\delta)\le C_pn^{\beta_p}$ uniformly in $G,\varphi,\delta$ (would give the conjecture via T3) | [open; numerical support] |

**New relative to GPZ (precisely).**
1. *$p=2$, log removed.* GPZ Prop. 1.6 gives $4t_B|I|\log(|V|/\epsilon)$ and, in the worst case, $Cn^{4}\log(n/\epsilon)$ (their
   Thm 1.3(b) at $p=2$); GPZ Rem. 5.6 leaves open whether the log in the worst-case bound can be removed. T1 removes it at $p=2$
   ($\beta_2=4$), with interior-only $n$; the order $n^4$ is attained (GPZ Prop. 1.6 lower bound on the lollipop; "Sharpness" in
   §2). T1 and GPZ Prop. 1.6 are not comparable graph by graph ($t_B\le\mathrm{Tr}\,\mathcal G\le n t_B$).
2. *Interior-only bound for $p\ge2$.* GPZ Thm 1.2/1.3 are in terms of $|V|$ and of the average degree over all vertices, and GPZ
   state (p. 2) "We do not claim an $|I|$-only bound when the boundary can be arbitrarily larger than the interior." T2 is such a
   bound, with the interior average degree; it is the ANP conjecture up to the additive $\log n$, in ANP's own normalization.
3. *Constant boundary data, $p\ge2$.* GPZ Cor. 1.4 (constant data) is only for $1<p<2$; for $p\ge2$ their method gives
   $F_*^{-1}\min\{\log\frac n\epsilon,\ \log n\cdot\log\frac1\epsilon\}$ (with $|V|$ and $D_G$ in place of $n$ and $D$). T4 replaces $\log n$ by $\log D$: for bounded interior average
   degree it is $C_pn^3\log\frac2\epsilon$, the conjectured form (with the smaller exponent 3).
4. *Joint sharpness for $p\ge3$.* GPZ's lower bounds (Thm 4.2, Prop. 1.6) are at fixed $\epsilon$. C1 + Prop. L give
   $\mathbb E\tau_p(\epsilon)\asymp n^3\log\frac1\epsilon$ on ANP's extremal family for $p\ge3$ (range $\epsilon\ge\frac12e^{-n^2/1510}$), so for $p\ge3$ the
   conjectured worst-case form cannot be weakened in either $n$ or $\epsilon$. (For $2<p<3$, and for $n^4$ at $p=2$, a joint lower bound
   is not proved.)
5. *Not achieved:* removal of $\log n$ for $p>2$ with non-constant data, and of $\log D$ for dense graphs. The smallest missing piece
   is the per-scale lemma ML (§4); numerics (§7) show no growth of the per-scale times on the tested families.

## 1. Setting, conventions, cited facts

$G=(V,E)$ finite, simple, connected; $V=I\sqcup B$, $I,B\neq\varnothing$; edges inside $B$ are deleted (they enter neither an update
nor $\tau$). For $v\in I$: $N(v)$ its neighbours, $\deg v=d_I(v)+k_v$ ($d_I$ interior, $k_v$ boundary neighbours); $\partial E$ = edges
between $I$ and $B$; $A:=2|E_I|=\sum_{v\in I}d_I(v)\le nD$. Data $\varphi=f_0|_B\in[0,1]^B$. Updates $(v_t)_{t\ge1}$ i.i.d. uniform on
$I$, $\mathcal F_t=\sigma(v_1,\dots,v_t)$, $f_t(v_t)=m_{v_t}(f_{t-1})$. $U(x)=\mathrm{sign}(x)|x|^{p-1}$; $m_v(f)$ = unique zero of
$y\mapsto\sum_{w\in N(v)}U(y-f(w))$ = unique minimizer of $\sum_{w\in N(v)}|y-f(w)|^p$. For an edge $e=\{x,y\}$ with a fixed
orientation, $\nabla_ef=f(x)-f(y)$; $\mathcal E_p(f)=\sum_e|\nabla_ef|^p$. Convention $0^0=1$.

Elementary facts (all $p>1$; one-line proofs from the zero characterization):
- (P1) $\min_{N(v)}f\le m_v(f)\le\max_{N(v)}f$. (P2) $f\le f'$ on $N(v)$ $\Rightarrow m_v(f)\le m_v(f')$. (P3) $m_v(af+b)=am_v(f)+b$,
  $a,b\in\mathbb R$ ($U$ odd, $(p-1)$-homogeneous). (P4) $\deg v\le2\Rightarrow m_v(f)$ is the average of the neighbour values (for
  $\deg v=2$ by symmetry of the strictly convex objective). (P5) $p=2$: $m_v(f)=\frac1{\deg v}\sum_{w\in N(v)}f(w)$.
- (H) [cited: GPZ Claims 2.1, 2.5, 2.6; ANP §6] there is a unique $h$, $p$-harmonic on $I$ ($h(v)=m_v(h)$), with $h|_B=\varphi$; it is
  the unique minimizer of $\mathcal E_p$ given $f|_B=\varphi$, and $\min\varphi\le h\le\max\varphi$.
- $f$ is *superharmonic* if $f(v)\ge m_v(f)$, equivalently $\Delta_pf(v):=\sum_{w\in N(v)}U(f(v)-f(w))\ge0$, for all $v\in I$.
- (M) monotone coupling: processes driven by the same $(v_t)$ preserve $\le$ (induction with P2); $h$ is a fixed point; the process
  from $af_0+b$ is $af_t+b$ (P3).
- (S) [cited: GPZ Claim 2.3; direct from P2] if $f_0$ is superharmonic then every $f_t$ is, and $f_t\le f_{t-1}$.
- (SM) for an a.s. finite stopping time $\sigma$, $(v_{\sigma+s})_{s\ge1}$ is i.i.d. uniform on $I$ and independent of $\mathcal F_\sigma$.
- (Env) [as in GPZ Prop. 2.7, Rem. 2.8] Let $f^+$ start from ($\varphi$ on $B$, $1$ on $I$) and $f^-$ from ($\varphi$, $0$). By (M),
  $f^-_t\le f_t\le f^+_t$ and $f^-_t\le h\le f^+_t$, so $\tau(\epsilon)\le\tau^+(\epsilon)+\tau^-(\epsilon)$ with $\tau^\pm$ the hitting times of
  $\max_I\pm(f^\pm_t-h)\le\epsilon$. $f^+_0$ is superharmonic (P1). By (P3) with $a=-1,b=1$, $1-f^-_t$ is the "+" process for the data
  $1-\varphi$ (whose extension is $1-h$), so $\tau^-(\epsilon;\varphi)=\tau^+(\epsilon;1-\varphi)$ pathwise. Hence every bound on
  $\mathbb E\tau^+$ that is uniform over $\varphi\in[0,1]^B$ doubles to a bound on $\mathbb E\tau$.
- (CC) $T_1:=\min\{t:\{v_1,\dots,v_t\}=I\}$ has $\mathbb ET_1=nH_n$ (coupon collector).

Cited inequalities [GPZ Claims 3.4, 3.5; elementary, proofs there], $p\ge2$, constants $0<c_p\le C_p$:
- (U) $c_p|y-x|(|y|^{p-2}+|y-x|^{p-2})\le|U(y)-U(x)|\le C_p|y-x|(|y|^{p-2}+|y-x|^{p-2})$;
- (Br) $c_p(y-x)^2(|y|^{p-2}+|y-x|^{p-2})\le |y|^p-|x|^p-pU(x)(y-x)\le C_p(y-x)^2(|y|^{p-2}+|y-x|^{p-2})$.
- [cited: GPZ Prop. 3.9, any finite weighted graph and any decomposition] with weights $w\ge0$, $m(i)=\sum_{j\sim i}w_{ij}$:
  $\sum_{\{i,j\}}w_{ij}(x_i-x_j)^2\ge\frac{\Phi_B}{|I|}\sum_im(i)x_i^2$ for $x|_B=0$, where
  $\Phi_B=\min_{\varnothing\ne S\subseteq I,\,m(S)>0}w(S,V\setminus S)/m(S)$.

**Energy gap (Bregman form).** For $f$ with $f|_B=\varphi$, $\Phi(f):=\mathcal E_p(f)-\mathcal E_p(h)=\sum_e\mathsf D(\nabla_ef,\nabla_eh)$,
$\mathsf D(a,b):=|a|^p-|b|^p-pU(b)(a-b)\ge0$, because $\sum_eU(\nabla_eh)\nabla_e(f-h)=\sum_{v\in I}(f-h)(v)\Delta_ph(v)=0$
(summation by parts, $f-h=0$ on $B$). For $v\in I$ put $\Psi^v(z):=\sum_{b\in N(v)\cap B}|z-\varphi(b)|^p$; the boundary edges at $v$
contribute $\mathsf B_v(f):=\Psi^v(f(v))-\Psi^v(h(v))-(\Psi^v)'(h(v))(f(v)-h(v))$.

## 2. The case p = 2 (T1) and interior degree ≤ 2 (C1)

Let $\mathcal G(x,y)=\mathbb E_x\sum_{s<\tau_B}\mathbb 1\{X_s=y\}$ ($x,y\in I$) be the Green function of simple random walk (SRW) killed on
$B$, and $t_B:=\max_{x\in I}\mathbb E_x\tau_B$.

**Theorem 1** [proved, unaudited]. Let $p=2$. For every $f_0:V\to[0,1]$ and $\epsilon\in(0,1)$,
$$\mathbb E\tau_2(\epsilon)\le 2n\,\mathrm{Tr}(\mathcal G)\,\lceil\log_2(1/\epsilon)\rceil,\qquad
\mathrm{Tr}(\mathcal G)=\sum_{v\in I}\deg(v)\,R_{\rm eff}(v\leftrightarrow B)\le n^3 .$$
Moreover $t_B\le\mathrm{Tr}(\mathcal G)\le n\,t_B$.

*Proof.* **Step 1 (one linear process dominates).** By (P5) the update is linear and $h(v)=m_v(h)$, so $e_t:=f_t-h$ follows the $p=2$
dynamics with zero boundary data. Let $G_t$ be that dynamics started from $G_0=\mathbb 1_I$ (zero on $B$), driven by the same updates.
Since $|e_0|\le1$ on $I$ ($f_0,h\in[0,1]$), (M) gives $-G_t\le e_t\le G_t$, so $\tau_2(\epsilon)\le T(\epsilon):=\min\{t:\max_IG_t\le\epsilon\}$.
$G_0$ is superharmonic, so by (S) $G_t$ is superharmonic, nonincreasing, and $G_t\ge0$.

**Step 2 (scales).** Claim: $\mathbb ET(2^{-k})\le\mathbb ET(2^{-k+1})+\mathbb ET(\frac12)$ for $k\ge1$ ($T(1)=0$). Let
$\sigma=T(2^{-k+1})$, assume $\mathbb E\sigma<\infty$. On $I$, $G_\sigma\le2^{-k+1}\mathbb 1_I$. Let $G'$ be the process from $\mathbb 1_I$
driven by $(v_{\sigma+s})_{s\ge1}$; by (M) and homogeneity $G_{\sigma+s}\le2^{-k+1}G'_s$, so $T(2^{-k})-\sigma\le T':=\min\{s:\max G'_s\le\frac12\}$,
and by (SM) $T'$ has the law of $T(\frac12)$. With $K=\lceil\log_2(1/\epsilon)\rceil$, $2^{-K}\le\epsilon$ and $\mathbb ET(\epsilon)\le K\,\mathbb ET(\frac12)$.

**Step 3 (a drift for the Green-weighted mass).** Let $P$ be the SRW kernel restricted to $I\times I$; since $G$ is connected and
$B\neq\varnothing$, $\sum_sP^s=\mathcal G=(\mathrm{Id}-P)^{-1}$. For $g$ with $g|_B=0$ put $Lg(v)=g(v)-m_v(g)=((\mathrm{Id}-P)g)(v)$;
then $g=\mathcal G\,Lg$ on $I$. By the strong Markov property of SRW at the hitting time of $v$,
$\mathcal G(x,v)=\mathbb P_x(\tau_v<\tau_B)\mathcal G(v,v)\le\mathcal G(v,v)$. Hence for superharmonic $g\ge0$ ($Lg\ge0$):
$$\max_Ig\le\sum_{v\in I}\mathcal G(v,v)\,Lg(v).\tag{2.1}$$
Let $M_t:=\sum_{v\in I}\mathcal G(v,v)G_t(v)\ge0$. Updating $v$ lowers $G(v)$ by $LG(v)$, so by (2.1)
$\mathbb E[M_t-M_{t+1}\mid\mathcal F_t]=\frac1n\sum_v\mathcal G(v,v)LG_t(v)\ge\frac1n\max_IG_t>\frac1{2n}$ on $\{t<T(\frac12)\}$. Thus
$N_t:=M_{t\wedge T(1/2)}+(t\wedge T(\frac12))/(2n)$ is a supermartingale, $\mathbb E[t\wedge T(\frac12)]\le2n\,\mathbb EN_t\le2nM_0=2n\,\mathrm{Tr}\,\mathcal G$,
and by monotone convergence $\mathbb ET(\frac12)\le2n\,\mathrm{Tr}\,\mathcal G$. With Step 2 this proves the bound.

**Step 4 (trace).** $\mathcal G(v,v)=1/\mathbb P_v(\tau_B<\tau_v^+)=\deg(v)R_{\rm eff}(v\leftrightarrow B)$ (escape-probability formula for
unit conductances; Lyons–Peres, *Probability on Trees and Networks*, Ch. 2). If $k_v\ge1$, Rayleigh monotonicity (keep only the $k_v$
parallel boundary edges) gives $R\le1/k_v$, so $\mathcal G(v,v)\le1+d_I(v)\le n$. If $k_v=0$, keeping a shortest path to $B$ (its
vertices before $B$ are distinct interior vertices) gives $R\le n$ and $\deg v=d_I(v)\le n-1$. So $\mathrm{Tr}\,\mathcal G\le n^3$ (for
$n=1$, $\mathrm{Tr}\,\mathcal G=1$). Finally $\mathbb E_x\tau_B=\sum_y\mathcal G(x,y)\le\mathrm{Tr}\,\mathcal G$ and
$\mathcal G(y,y)\le\mathbb E_y\tau_B\le t_B$. $\square$

**Sharpness of $n^4$** [cited + elementary]. GPZ Prop. 1.6: for $f_0=\mathbb 1_I$, zero data, $\mathbb E\tau_2(\epsilon)\ge(1-\epsilon)t_B|I|/2$.
On the lollipop (clique $K_m$, a path of $L$ interior vertices, the far end joined to one boundary vertex), $m=L=n/2$, the commute-time
identity gives $t_B\ge c\,m^2L\ge c'n^3$; so $\sup_{|I|=n}\mathbb E\tau_2(\frac12)\ge cn^4$, matching T1. Numerically
$\mathbb ET(\frac12)/(2n\,\mathrm{Tr}\,\mathcal G)\in[0.23,0.34]$ on lollipops, brooms and $K_m$+one boundary edge, $n\le64$ (§7).

**Corollary 1** [proved, unaudited]. If $\deg v\le2$ for all $v\in I$, then for every $p\in(1,\infty)$, $f_0\in[0,1]^V$, $\epsilon\in(0,1)$:
$\mathbb E\tau_p(\epsilon)\le2n\,\mathrm{Tr}(\mathcal G)\lceil\log_2\frac1\epsilon\rceil\le2n^3\lceil\log_2\frac1\epsilon\rceil$.

*Proof.* By (P4) the dynamics and $h$ are those of $p=2$; apply T1. Components of $G[I]$ are paths (a cycle component would be a
component of $G$ missing $B$). For a path component $u_1,\dots,u_m$: if only $u_1$ has a boundary neighbour,
$\mathcal G(u_i,u_i)=\deg(u_i)\,i$, summing to $\sum_{i<m}2i+m=m^2$; if both ends do, $R(u_i)=i(m+1-i)/(m+1)$ and the sum is
$m(m+2)/3\le m^2$; $m=1$ gives $1$. So $\mathrm{Tr}\,\mathcal G\le\sum m_P^2\le n^2$. $\square$

(This covers segments with arbitrary boundary data, and the cycle with one pinned vertex — ANP's extremal family for $p\ge3$, which
GPZ Thm 4.2 transfers to the boundary setting; there C1 matches the lower bound $cn^3$ at $\epsilon=\frac12$, with the conjectured
$\log\frac1\epsilon$. Proposition L below shows that the $\log\frac1\epsilon$ is also necessary there.)

**Proposition L (joint lower bound on the pinned cycle)** [proved, unaudited]. Let $n\ge2$, the graph be the cycle $C_{n+1}$ with one
boundary vertex $b$, $\varphi(b)=0$, $f_0=\mathbb 1_I$. For every $p\in(1,\infty)$ and every $\epsilon\in(0,\frac14]$ with $\log\frac1{2\epsilon}\le n^2/1510$:
$$\mathbb E\tau_p(\epsilon)\ \ge\ \tfrac{n^3}{13}\log\tfrac1{2\epsilon}-1 .$$
With C1 ($\mathrm{Tr}\,\mathcal G=n(n+2)/3$ here): $\frac{n^3}{13}\log\frac1{2\epsilon}-1\le\mathbb E\tau_p(\epsilon)\le\frac23n^2(n+2)\lceil\log_2\frac1\epsilon\rceil$. So for $p\ge3$
($\beta_p=3$) the conjectured form $n^{\beta_p}\log\frac1\epsilon$ is attained, and neither factor can be weakened, for $\epsilon\ge\frac12e^{-n^2/1510}$.

*Proof.* Label $I=\{1,\dots,n\}$ along the cycle, $b\equiv0\equiv n+1$. Every interior vertex has degree 2, so by (P4) the dynamics
is $G_t(v_t)=\frac12(G_{t-1}(v_t-1)+G_{t-1}(v_t+1))$ for every $p$, $h\equiv0$, $f_t=G_t$, and $\tau_p(\epsilon)=\min\{t:M_t\le\epsilon\}$ with
$M_t:=\max_IG_t$. $G_t$ is superharmonic (S), i.e. concave on $\{0,\dots,n+1\}$, $\ge0$, zero at $0,n+1$.
Let $\psi(x)=\sin\frac{\pi x}{n+1}$, $\mu=1-\cos\frac\pi{n+1}\in(0,\frac{\pi^2}{2(n+1)^2}]$, so $L\psi=\mu\psi$ on $I$ ($L=\mathrm{Id}-P$, $P$ symmetric),
$S:=\sum_I\psi$, $Y_t:=\sum_I\psi G_t$, $Y_0=S$. Updating $v$ lowers $Y$ by $\psi(v)LG_t(v)\ge0$, and $\sum_v\psi\,LG_t=\sum_vG_t\,L\psi=\mu Y_t$, so
$Z_t:=Y_t(1-\frac\mu n)^{-t}$ is a martingale with $Z_0=S$ ($\mu/n\le\frac14$ as $n\ge2$).
(a) *Profile bounds.* With $m_x=\min(x,n+1-x)$, concavity gives $G_t(x)\ge M_tm_x/(n+1)$ and, since slopes are nonincreasing,
$G(v)-G(v-1)\le G(v)/v$ and $G(v)-G(v+1)\le G(v)/(n+1-v)$, so $LG_t(v)\le M_t/m_v$. With $\frac{2m_x}{n+1}\le\psi(x)\le\frac{\pi m_x}{n+1}$:
$\psi(v)LG_t(v)\le\frac{\pi M_t}{n+1}$ and $Y_t\ge\frac{2M_t}{(n+1)^2}\sum_xm_x^2\ge\frac{2M_t}{(n+1)^2}\frac{n^3}{12}\ge\frac{nM_t}{24}$. Also $Y_t\le SM_t$.
(b) *Second moment.* $\mathbb E[(Y_{t+1}-Y_t)^2\mid\mathcal F_t]=\frac1n\sum_v\psi(v)^2LG_t(v)^2\le\frac1n\cdot\frac{\pi M_t}{n+1}\cdot\mu Y_t\le\frac{24\pi\mu}{n^2(n+1)}Y_t^2$.
Since $\mathbb E[Y_{t+1}\mid\mathcal F_t]=(1-\frac\mu n)Y_t$, $\mathbb E[(Z_{t+1}-Z_t)^2\mid\mathcal F_t]\le(1-\frac\mu n)^{-2}\frac{24\pi\mu}{n^2(n+1)}Z_t^2\le\eta Z_t^2$ with
$\eta:=\frac{48\pi\mu}{n^2(n+1)}$, hence $\mathbb EZ_t^2\le S^2(1+\eta)^t$ and $\mathrm{Var}Z_t\le S^2(e^{\eta t}-1)$.
(c) Let $t_\epsilon=\lfloor\log\frac1{2\epsilon}/(-\log(1-\frac\mu n))\rfloor$, so $\frac12(1-\frac\mu n)^{t_\epsilon}\ge\epsilon$ and $\eta t_\epsilon\le\frac{48\pi}{n(n+1)}\log\frac1{2\epsilon}\le\frac1{10}$.
Chebyshev: $\mathbb P(Z_{t_\epsilon}\le\frac S2)\le4(e^{1/10}-1)<0.43$. On $\{Z_{t_\epsilon}>\frac S2\}$: $M_{t_\epsilon}\ge Y_{t_\epsilon}/S>\frac12(1-\frac\mu n)^{t_\epsilon}\ge\epsilon$, so
$\tau>t_\epsilon$. Hence $\mathbb E\tau\ge0.57\,t_\epsilon$, and $-\log(1-x)\le\frac43x$ ($x\le\frac14$) gives
$t_\epsilon\ge\frac{3n}{4\mu}\log\frac1{2\epsilon}-1\ge\frac{3n(n+1)^2}{2\pi^2}\log\frac1{2\epsilon}-1\ge\frac{n^3}7\log\frac1{2\epsilon}-1$. $\square$

## 3. Interior-only bound for p ≥ 2 (T2)

**Lemma 3.1 (warm-up energy)** [proved, unaudited]. $p>1$, $f_0\in[0,1]^V$. For every $t\ge T_1$: $\Phi(f_t)\le6p\,|E_I|=3pA$.

*Proof.* Values stay in $[0,1]$ (P1). Interior edges: for $a,b\in[-1,1]$,
$\mathsf D(a,b)=|a|^p+(p-1)|b|^p-pU(b)a\le2p$. Boundary edges at $v\in I$: let $s\le t$ be the last update time of $v$, $x=f_t(v)=f_s(v)$,
$y=h(v)$. First-order conditions: $(\Psi^v)'(x)=-p\sum_{w\in N(v)\cap I}U(x-f_{s-1}(w))$, $(\Psi^v)'(y)=-p\sum_{w\in N(v)\cap I}U(y-h(w))$.
By convexity, $\mathsf B_v\le\mathsf B_v+[\Psi^v(y)-\Psi^v(x)-(\Psi^v)'(x)(y-x)]=((\Psi^v)'(x)-(\Psi^v)'(y))(x-y)\le 2p\,d_I(v)$, using
$|x-y|\le1$, $|U|\le1$ on $[-1,1]$. Summing: $\Phi(f_t)\le2p|E_I|+2pA=6p|E_I|$. $\square$

(Without the warm-up, $\Phi(f_0)$ can be of order $|\partial E|$, unbounded in $n$; this is where $|B|$ enters GPZ's $\log(|V|/\epsilon)$.)

**Lemma 3.2 (interior Poincaré)** [proved, unaudited]. $p\ge1$, $g|_B=0$. For $v\in I$, $|g(v)|^p\le n^{p-1}\mathcal E_p(g)$, and
$\|g\|_p^p:=\sum_{v\in I}\deg(v)|g(v)|^p\le(1+An^{p-1})\mathcal E_p(g)\le2n^pD\,\mathcal E_p(g)$.

*Proof.* A shortest path from $v$ to $B$ has $\ell\le n$ edges; Hölder gives $|g(v)|^p\le\ell^{p-1}\sum_{\rm path}|\nabla g|^p$. Split
$\deg=k_v+d_I$: $\sum_vk_v|g(v)|^p$ is exactly the boundary-edge part of $\mathcal E_p(g)$; $\sum_vd_I(v)|g(v)|^p\le An^{p-1}\mathcal E_p(g)$;
and $1+An^{p-1}\le2n^pD$. $\square$ (GPZ Lemma 3.6 has $|V|^p D_G$ instead.)

**Lemma 3.3 (interior spectral gap; GPZ Lemma 3.8 with interior ranks)** [proved, unaudited]. Let $\alpha\in[0,1)$, $V$ totally ordered,
$a_{ij}\ge0$ for $i<j$, $a_{ij}=0$ unless $i\sim j$, with (c) $\sum_{j<i}a_{ji}\ge\sum_{j>i}a_{ij}$ for $i\in I$, and, if $\alpha\ge\frac12$,
(d) $a_{ij}\le a_{ik}$ for $i<j<k$, $i\sim j$, $i\sim k$. Then for $x|_B=0$:
$$\sum_{i<j,\,i\sim j}a_{ij}^\alpha(x_j-x_i)^2\ge\lambda_I\sum_{i<j,\,i\sim j}a_{ij}^\alpha(x_i^2+x_j^2),\qquad
\lambda_I=\begin{cases}c_\alpha n^{-2}D^{2\alpha-1},&\alpha<\frac12,\\ \frac1{5n^2},&\alpha\ge\frac12.\end{cases}$$

*Proof.* $\alpha=0$: all weights are $1$ and the claim is Lemma 3.2 with $p=2$ ($\lambda=1/(2n^2D)$). Let $\alpha\in(0,1)$,
$w_{ij}=a_{ij}^\alpha$, $m(i)=\sum_jw_{ij}$; by GPZ Prop. 3.9 it suffices to show $\Phi_B\ge n\lambda_I$. Fix $\varnothing\ne S\subseteq I$; let
$E_S$ (edges inside $S$), $\partial_S$ (edges with one end in $S$). Let $\rho:I\to\{1,\dots,n\}$ be the rank within $I$ and
$\phi(i)=(n+1-\rho(i))/n\in(0,1]$. By (c), $\sum_{i\in S}\phi(i)(R^+_i-R^-_i)\ge0$ ($R^+_i=\sum_{j<i}a_{ji}$, $R^-_i=\sum_{j>i}a_{ij}$), and
expanding, $\sum_{\partial_S}a\ge\sum_{i<j}a_{ij}\,\gamma_{ij}$ with $\gamma_{ij}=\mathbb 1_{\partial_S}+\phi(i)\mathbb 1_S(i)-\phi(j)\mathbb 1_S(j)$:
$\gamma=(\rho(j)-\rho(i))/n$ on $E_S$, $\gamma\in\{1+\phi(i),1-\phi(j)\}\subset[0,2]$ on $\partial_S$, $0$ elsewhere. So
$$\textstyle\sum_{\partial_S}a_{ij}\ge\frac1n\sum_{E_S}(\rho(j)-\rho(i))a_{ij},\qquad w(S,V\setminus S)=\sum_{\partial_S}a^\alpha\ge(\sum_{\partial_S}a)^\alpha.\tag{R}$$
*$\alpha<\frac12$:* with $s=\frac\alpha{1-\alpha}\in(0,1)$ and $F=\sum_{E_S}(\rho(j)-\rho(i))^{-s}$, Hölder gives
$\sum_{E_S}w\le F^{1-\alpha}(\sum_{E_S}(\rho(j)-\rho(i))a)^\alpha\le F^{1-\alpha}n^\alpha w(S,V\setminus S)$. At most $n$ edges of $E_S$ have rank
gap $k$, so $F\le n\sum_{k\le D}k^{-s}+|E_I|D^{-s}\le(\frac1{1-s}+\frac12)nD^{1-s}$, whence $\sum_{E_S}w\le C_\alpha nD^{1-2\alpha}w(S,V\setminus S)$
and $m(S)=w(S,V\setminus S)+2\sum_{E_S}w\le(1+2C_\alpha nD^{1-2\alpha})w(S,V\setminus S)$.
*$\alpha\ge\frac12$:* for $i\in S$ with $d^+_i:=\#\{j>i:\{i,j\}\in E_S\}\ge1$, the rank gaps of its out-neighbours are distinct positive
integers and, by (d), $a_{ij}$ is nondecreasing along them; Chebyshev's sum inequality gives
$\sum_{j}(\rho(j)-\rho(i))a_{ij}\ge\frac{d_i^++1}2\sum_ja_{ij}$. Hölder with $\sum_{E_S}(d^+_i)^{-\alpha/(1-\alpha)}\le\sum_{E_S}(d_i^+)^{-1}\le n$:
$\sum_{E_S}w\le n^{1-\alpha}(\sum_{E_S}d_i^+a_{ij})^\alpha\le n^{1-\alpha}(2n\sum_{\partial_S}a)^\alpha\le2n\,w(S,V\setminus S)$, so
$m(S)\le5n\,w(S,V\setminus S)$. $\square$

**Proposition 3.4 (interior energy decay)** [proved, unaudited]. $p\ge2$. There is $c_p>0$ such that for all $(G,I,B)$, every
superharmonic $f$ with $f\ge h$, and $f^\sharp$ = $f$ after one update at a uniform $v\in I$:
$\mathbb E[\Phi(f)-\Phi(f^\sharp)]\ge c_pF_*(n,p,D)\,\Phi(f)$, with $n=|I|$, $D=\max(1,2|E_I|/n)$.

*Proof.* This is GPZ's proof of their Prop. 3.2 (§3.4, pp. 23–27 of our compilation of the v2 source) with three replacements; we
list the chain.
$g=f-h\ge0$, $R(v)=f(v)-m_v(f)\ge0$ ($R|_B=0$), $X_1=\sum_vg(v)R(v)\sum_{w\sim v}|\nabla_{vw}f|^{p-2}$, $X_2=\sum_v\deg(v)g(v)R(v)^{p-1}$,
$Y_1=\sum_e(\nabla_eg)^2|\nabla_ef|^{p-2}$, $Y_2=\mathcal E_p(g)$, $Z_1=\sum_vR(v)^2\sum_{w\sim v}|\nabla_{vw}f|^{p-2}$, $Z_2=\sum_v\deg(v)R(v)^p$.
(i) $\Delta_pf(v)=\sum_w[U(f(v)-f(w))-U(m_v(f)-f(w))]\le C(R(v)\sum_w|\nabla f|^{p-2}+\deg(v)R(v)^{p-1})$ by (U); multiplying by
$g(v)\ge0$, summing over $v\in I$, subtracting $\sum_vg(v)\Delta_ph(v)=0$ and summing by parts ($g|_B=0$),
$\sum_e\nabla_eg\,(U(\nabla_ef)-U(\nabla_eh))\le C(X_1+X_2)$, while the left side is $\ge c(Y_1+Y_2)$ by (U) ($U$ increasing). (ii) Using $\sum_wU(m_v(f)-f(w))=0$ and (Br), the decrease at $v$ is
$\ge c(R(v)^2\sum_w|\nabla f|^{p-2}+\deg(v)R(v)^p)$; averaging over $v\in I$: $\mathbb E[\Phi(f)-\Phi(f^\sharp)]\ge\frac cn(Z_1+Z_2)$
**(replacement 1: the factor is exactly $1/|I|=1/n$)**. (iii) By (Br) and the Bregman form, $c(Y_1+Y_2)\le\Phi(f)\le C(Y_1+Y_2)$.
Hence $X_1\ge c'\Phi$ or $X_2\ge c'\Phi$.
*Case $X_1\ge c'\Phi$:* order $V$ by $f$, $a_{ij}=(f(j)-f(i))^{p-1}$, $\alpha=\frac{p-2}{p-1}$; (c) is superharmonicity, (d) holds by the
ordering; Lemma 3.3 **(replacement 2)** gives $Y_1\ge\lambda_IQ$, $Q:=\sum_vg(v)^2\sum_w|\nabla f|^{p-2}$, and Cauchy–Schwarz
$X_1\le(Z_1Q)^{1/2}$ yields $Z_1\ge c\lambda_I\Phi$; rate $\frac cn\lambda_I=c\,n^{-3}D^{-\theta_p}=cF_*$ (note $1-2\alpha=\theta_p$).
*Case $X_2\ge c'\Phi$:* Hölder and Lemma 3.2 **(replacement 3)**: $X_2\le\|g\|_p\|R\|_p^{p-1}\le(2n^pD)^{1/p}Y_2^{1/p}Z_2^{1-1/p}$, so
$Z_2\ge c(n^pD)^{-1/(p-1)}\Phi$ and the rate is $c\,n^{-\frac{2p-1}{p-1}}D^{-\frac1{p-1}}\ge cF_*$ for $1\le D\le n$ (ratio
$(n/D)^{(p-2)/(p-1)}\ge1$ if $p<3$; $n^{-2p/(p-1)}\ge n^{-3}$ if $p\ge3$). $n=1$: one update gives $f=h$. $\square$

**Theorem 2** [proved, unaudited]. For $p\ge2$ there is $C_p$ such that for all $(G,I,B)$, $f_0\in[0,1]^V$, $\epsilon\in(0,\frac12]$:
$$\mathbb E\tau_p(\epsilon)\le2nH_n+C_pF_*(n,p,D)^{-1}\log(2n/\epsilon)\le C_p'\,n^{\beta_p}\log(2n/\epsilon).$$

*Proof.* By (Env) it suffices to bound $\mathbb E\tau^+$ for the superharmonic, nonincreasing process $f_t\ge h$ from ($\psi$, $\mathbb 1_I$),
uniformly in $\psi\in[0,1]^B$. By Lemma 3.1, $\Phi(f_{T_1})\le3pnD$. By Prop. 3.4, (S), (SM) (the update after any stopping time is
uniform and independent of the past), $\mathbb E\Phi(f_{T_1+t})\le(1-c_pF_*)^t\,3pnD$. On $\{\tau^+>T_1+t\}$, $\max g>\epsilon$, so by (iii)
and Lemma 3.2 $\Phi\ge c\,\mathcal E_p(g)\ge c\epsilon^pn^{1-p}$. Markov: $\mathbb P(\tau^+>T_1+t)\le A_0e^{-c_pF_*t}$ with
$A_0=3pn^{p+1}/(c\epsilon^p)$, so $\mathbb E(\tau^+-T_1)_+\le(c_pF_*)^{-1}(\log A_0+3)\le C_pF_*^{-1}\log(2n/\epsilon)$ (as
$\log(2n/\epsilon)\ge\log4$). Add $\mathbb ET_1=nH_n$; double for $\tau^-$; $F_*^{-1}=n^3D^{\theta_p}\le n^{\beta_p}$. $\square$

## 4. Per-scale reduction (T3) and the missing lemma

For $\delta\in(0,1]$ let $S^+(\delta)=S^+(\delta;G,\varphi)$ be the mean time for the process from $h+\delta\mathbb 1_I$ (data $\varphi$) to reach
$\max_I(f_t-h)\le\delta/2$, and $S^-(\delta;\varphi):=S^+(\delta;1-\varphi)$ (equivalently, from $h-\delta\mathbb 1_I$).

**Theorem 3** [proved, unaudited]. For every $p>1$, $f_0\in[0,1]^V$, $\epsilon\in(0,1)$, with $K=\lceil\log_2(1/\epsilon)\rceil$:
$\mathbb E\tau_p(\epsilon)\le\sum_{k=0}^{K-1}\big(S^+(2^{-k})+S^-(2^{-k})\big)$.

*Proof.* $h+\delta\mathbb 1_I$ is superharmonic: $m_v(h+\delta\mathbb 1_I)\le m_v(h+\delta)=h(v)+\delta$ (P2, P3). For the "+" process of (Env),
$f_0^+\le h+\mathbb 1_I$. Let $\sigma_k=\min\{t:\max_I(f^+_t-h)\le2^{-k}\}$ ($\sigma_0=0$). At $\sigma_k$, $f^+_{\sigma_k}\le h+2^{-k}\mathbb 1_I$; by
(M) and (SM), $\sigma_{k+1}-\sigma_k$ is dominated by the time for a fresh process from $h+2^{-k}\mathbb 1_I$ to reach $2^{-k-1}$, of mean
$S^+(2^{-k})$ (finite, e.g. by T2 after an affine change of variables). $\tau^+(\epsilon)\le\sigma_K$; same for $\tau^-$. $\square$

**Missing lemma ML** [open]. For $p>2$ there is $C_p$ with $S^\pm(\delta;G,\varphi)\le C_pn^{\beta_p}$ for all $G$, $|I|=n$,
$\varphi\in[0,1]^B$, $\delta\in(0,1]$. By T3, ML implies (S1): $\mathbb E\tau_p(\epsilon)\le2C_pn^{\beta_p}\lceil\log_2(1/\epsilon)\rceil$, $n=|I|$.

What is known about ML:
- $p=2$: holds with $C=2$ (T1, Step 3: $S\le2n\,\mathrm{Tr}\,\mathcal G\le2n^4$) [proved, unaudited].
- Constant data: $S^\pm(\delta)=S^\pm(1)$ exactly (scale invariance, P3), so ML $\iff\mathbb ET_G(\frac12)\le C_pn^{\beta_p}$; T4 gives
  $\mathbb ET_G(\frac12)\le nH_n+C_pF_*^{-1}(1+\log D)$ — ML holds up to $\log D$ [proved, unaudited].
- General data: the energy method gives $S^\pm(\delta)\le nH_n+C_pF_*^{-1}\log(2n/\delta)$ [proved, unaudited: after the warm-up,
  (U),(Br) and the argument of Lemma 3.1 give $\Phi\le C_p\delta^2|E_I|$, while $\Phi\ge c(\delta/2)^pn^{1-p}$ before the target], i.e. ML up
  to $\log(n/\delta)$; summing over scales this is worse than T2.
- Numerics (§7): $\max_kS^+(2^{-k})/S^+(1)\le1.11$, not growing with $n$, on all tested families, $p\in\{2.5,3,4\}$ [numerical].

## 5. Constant boundary data (T4)

**Theorem 4** [proved, unaudited]. Let $p\ge2$ and $\varphi\equiv c$ on $B$. For $f_0\in[0,1]^V$, $\epsilon\in(0,\frac12]$:
$$\mathbb E\tau_p(\epsilon)\le nH_n+C_pF_*(n,p,D)^{-1}\big(1+\log D+\log(1/\epsilon)\big).$$
In particular $\le C_pn^3\log(2/\epsilon)$ when $D=O(1)$, and $\le C_pn^3(1+\log D+\log\frac1\epsilon)$ for $p\ge3$.

*Reduction.* $h\equiv c$. $u_t=f_t-c$ is the process with zero data from $u_0\in[-1,1]^I$; with $G_t$ the process from $\mathbb 1_I$ (zero data),
(M) and oddness give $-G_t\le u_t\le G_t$, so $\tau(\epsilon)\le T:=\min\{t:\max G_t\le\epsilon\}$. $G$ is superharmonic, nonincreasing,
$[0,1]$-valued, and $\Phi(G)=\mathcal E(G):=\mathcal E_p(G)$. If $E_I=\varnothing$, $G_{T_1}=0$ and $\mathbb E\tau\le nH_n$; assume $A\ge2$.

**Lemma 5.1 (Nash-type drift)** [proved, unaudited]. For superharmonic $G:V\to[0,1]$, $G|_B=0$, $\mathcal E:=\mathcal E_p(G)\le3pA$:
$$\mathbb E[\mathcal E(G)-\mathcal E(G^\sharp)]\ge r(\mathcal E):=\frac{c_p}n\min\Big\{\max\big(\lambda_I\mathcal E,\ \mathcal E^{1+\frac2p}A_1^{-\frac2p}\big),\
\max\big(\kappa\mathcal E,\ \mathcal E^{\frac p{p-1}}A_2^{-\frac1{p-1}}\big)\Big\},$$
$\kappa=(2n^pD)^{-1/(p-1)}$, $A_1=(3p+2)^{p/2}A$, $A_2=(1+3p)A$, $\lambda_I$ from Lemma 3.3 with $\alpha=\frac{p-2}{p-1}$.

*Proof.* With $h=0$, summation by parts gives $\mathcal E=\sum_vG(v)\Delta_pG(v)\le C(X_1+X_2)$ (step (i) of Prop. 3.4 with $g=G$), and
$\mathbb E[\text{decrease}]\ge\frac cn(Z_1+Z_2)$ (step (ii)). If $X_1\ge\mathcal E/(2C)$: $Z_1\ge X_1^2/Q\ge c\,\mathcal E^2/Q$ with
$Q=\sum_e|\nabla_eG|^{p-2}(G(x)^2+G(y)^2)$, and both $Q\le\mathcal E/\lambda_I$ (Lemma 3.3, $Y_1=\mathcal E$) and
$Q\le\mathcal E+2\sum_{E_I}|\nabla G|^{p-2}\le\mathcal E+2|E_I|^{2/p}\mathcal E^{1-2/p}\le(3p+2)A^{2/p}\mathcal E^{1-2/p}$ (boundary edges contribute
$G(v)^p$; Hölder on $E_I$; $G\le1$; $\mathcal E\le3pA$). If $X_2\ge\mathcal E/(2C)$: $X_2\le P^{1/p}Z_2^{1-1/p}$ with
$P=\sum_v\deg(v)G(v)^p\le\min\{2n^pD\,\mathcal E,\ A+\mathcal E\}$ (Lemma 3.2; $G\le1$) and $A+\mathcal E\le(1+3p)A$. Take the minimum over the two
cases. $\square$

**Lemma 5.2 (hitting time under a monotone drift)** [proved, unaudited]. Let $X_t\ge0$ be adapted and nonincreasing, $\sigma$ a stopping
time, $X_\sigma\le x_0$, $0<a\le x_0$, $r:[a,x_0]\to(0,\infty)$ nondecreasing, and $\mathbb E[X_t-X_{t+1}\mid\mathcal F_t]\ge r(X_t)$ on
$\{t\ge\sigma,X_t\ge a\}$. Then $T_a:=\min\{t\ge\sigma:X_t<a\}$ satisfies $\mathbb E[T_a-\sigma]\le\int_a^{x_0}\frac{dx}{r(x)}+\frac a{r(a)}$.

*Proof.* $\Psi(x)=\int_a^x\frac{dy}{r(y)}$ ($x\ge a$), $\Psi(x)=\frac{x-a}{r(a)}$ ($x<a$) is concave and $\ge-a/r(a)$ on $[0,\infty)$. For
$y\le x$, $x\ge a$: $\Psi(x)-\Psi(y)\ge(x-y)/r(x)$ (a supergradient at $x$ is $\ge1/r(x)$). Hence $\Psi(X_{t})+t$ is a supermartingale on
$[\sigma,T_a]$; optional stopping at $(\sigma+s)\wedge T_a$ and monotone convergence give the claim. $\square$

*Proof of Theorem 4.* Apply Lemma 5.2 to $X_t=\mathcal E(G_t)$, $\sigma=T_1$, $x_0=3pA$ (Lemma 3.1), $a=\epsilon^pn^{1-p}$ (if $X_t<a$ then
$\max G_t<\epsilon$ by Lemma 3.2, so $T\le T_a$), and $r$ from Lemma 5.1 (nondecreasing). Using $1/\min(u,v)\le1/u+1/v$ and, for
$\lambda,\gamma>0$, $\int_a^\infty\frac{dx}{\max(\lambda x,\,x^{1+\gamma}A'^{-\gamma})}\le\frac1\lambda\big(\frac1\gamma+\log_+\frac{\lambda^{1/\gamma}A'}a\big)$
(crossover at $x_c=\lambda^{1/\gamma}A'$):
- Case-1 term ($\lambda=\lambda_I\le n^{-2}D^{-\theta_p}$, $\gamma=\frac2p$): $\lambda_I^{p/2}A_1/a\le C_pn^{-p}D^{-p\theta_p/2}\,nD\,n^{p-1}\epsilon^{-p}\le C_pD\epsilon^{-p}$
  — **$n$ cancels**; contribution $\frac n{c_p}\lambda_I^{-1}(\frac p2+\log(C_pD)+p\log\frac1\epsilon)\le C_pF_*^{-1}(1+\log D+\log\frac1\epsilon)$.
- Case-2 term ($\lambda=\kappa$, $\gamma=\frac1{p-1}$): $\kappa^{p-1}A_2/a=\frac{(1+3p)A}{2n^pD}\cdot\frac{n^{p-1}}{\epsilon^p}\le\frac{1+3p}2\epsilon^{-p}$;
  contribution $\le C_p\,n\kappa^{-1}(1+\log\frac1\epsilon)=C_pn^{\frac{2p-1}{p-1}}D^{\frac1{p-1}}(1+\log\frac1\epsilon)\le C_pF_*^{-1}(1+\log\frac1\epsilon)$.
- $a/r(a)\le\frac n{c_p}(\lambda_I^{-1}+\kappa^{-1})\le C_pF_*^{-1}$. Add $\mathbb ET_1=nH_n$. $\square$

*Why this removes $\log n$ and where $\log D$ comes from.* A pure exponential (spectral-gap) decay must cross the energy ratio
$\mathcal E(G_{T_1})/a\asymp n^{p+1}D\epsilon^{-p}$, costing $F_*^{-1}\log(n/\epsilon)$ (GPZ). The Nash-type branch (polynomial decay, cost
$\asymp$ its value at the crossover, independent of the starting energy) is better above $x_c$, and the linear branch only has to
cross $x_c/a\le C_pD\epsilon^{-p}$. The $\log D$ is the loss of the Hölder step on $E_I$ in Lemma 5.1.

## 6. Routes that do not work (for the record)
- [failed] Energy decay + Markov (GPZ) for removing $\log n$: the ratio between the post-warm-up energy ($\asymp|E_I|$) and the smallest
  energy compatible with $\|f-h\|_\infty>\epsilon$ ($\asymp\epsilon^pn^{1-p}$, attained on paths) is polynomial in $n$.
- [failed] T4's Nash argument for non-constant data: $|\nabla f|\to|\nabla h|\ne0$, so $Q\le C(\Phi+\delta^2A)$ only gives the exponent
  $\gamma=1$ with constant $\propto\delta^{-2}A^{-1}$, and the linear branch must cross a ratio $\asymp D^{1-\theta_p}n^{p-2}\delta^{2-p}$; the
  $\log n$ (and a $\log\frac1\delta$ per scale) reappears.
- [failed] Fixed linear potentials $\sum_vw(v)(f-h)(v)$ for $p>2$: the drift is $\frac1n\sum_vw(v)R(v)$, and the comparison
  $\max g\le\sum_v\mathcal G_\kappa(v,v)\mu(v)$ (with $\mu=\Delta_pf$) involves the *state-dependent* secant conductances
  $\kappa_e\asymp(|\nabla_eh|+|\nabla_eg|)^{p-2}$, which vanish on flat regions; no state-independent $w$ satisfies
  $w(v)\ge c\,\kappa(v)R_\kappa(v\leftrightarrow B)$ in general [heuristic: on $K_m$ with one boundary edge, the charge of a near-flat
  profile concentrates on the boundary-adjacent vertex].
- [failed] Rescaling $f-h$ between scales (GPZ Cor. 1.4) — valid only for constant $h$ when $p\ne2$.
- [failed] Graph-dependent bounds $C|I|t_B\log\frac1\epsilon$ (star, GPZ Rem. 5.6); T1's prefactor $n\,\mathrm{Tr}\,\mathcal G$ avoids this.

## 7. Numerical evidence [numerical] (code: `code_A/bdyn.py`, `code_A/experiments.py`; results `code_A/results_*.json`)
p-mean solver copied from the validated `targets/lp-consensus/code_comp/lpdyn.py`; $h$ by Gauss–Seidel to residual $<10^{-13}$;
200–400 runs per entry, relative standard errors $\le1.5\%$.
- **T1 check ($p=2$).** $\mathbb ET(\frac12)/(2n\,\mathrm{Tr}\,\mathcal G)$: lollipop $(m,L)=(8,8),(16,16),(32,32)$: $0.254,0.253,0.255$; broom:
  $0.229,0.246,0.261$; $K_m$+one boundary edge, $m=16,32,64$: $0.334,0.339,0.342$. The bound holds with a stable constant.
- **ML ($p=2.5,3,4$; $\delta=2^{-k}$, $k=0..10$; data $(0,1)$ or random leaf data).** $\max_kS^+(2^{-k})/S^+(1)$: lollipop $\le1.108$
  (at $p=3$: $1.094,1.096,1.060$ for $n=16,32,64$), broom $\le1.040$, dumbbell $\le1.091$, binary trees $1.000$; the maximum sits at
  $k\in\{1,\dots,4\}$ and does not grow with $n$. Constant data (exact scale invariance) gives ratios $\le1.02$ (pure noise; a code check).
  $S^+(1)/n^3$ at $p=3$ decreases with $n$ on every family (lollipop $0.111,0.077,0.062$) — no sign of an extra $\log n$.
- **Constant data, dense graph ($p=3$).** $K_m$+one boundary edge: $\mathbb ET(\frac12)/m^2=1.90,1.70,1.49,1.33$ for $m=8,16,32,64$.
- **Prop. L check (pinned cycle, $\epsilon=2^{-2},\dots,2^{-12}$, 300 runs; `results_pinned_cycle.json`).** The fitted slope of
  $\mathbb E\tau(\epsilon)$ in $\log\frac1\epsilon$ is $938.0,\ 7066,\ 54813$ for $n=16,32,64$, against $n/\mu=939.7,\ 7067,\ 54805$; both bounds of
  Prop. L/C1 hold at every point (the lower bound was also evaluated outside its proven range).
These families do not include the extremal graphs for $2<p<3$; the evidence is weak and only supports plausibility of ML.

## 8. Remaining gaps (smallest missing statements)
1. **ML** (§4) for $p>2$ and non-constant data. A sufficient form (the one used for T1, where $\Pi=\sum_v\mathcal G(v,v)(f-h)(v)$): a
   potential $\Pi\ge0$ on the superharmonic profiles $h\le f\le h+\delta\mathbb 1_I$ with $\Pi(h+\delta\mathbb 1_I)\le C\delta$ and expected
   decrease $\ge c\,n^{-\beta_p}\delta$ per step while $\max_I(f-h)>\delta/2$; optional stopping then gives $S^+(\delta)\le(C/c)n^{\beta_p}$.
2. **Dense constant-data case:** remove $\log D$ in T4 (improve the Hölder step $\sum_{E_I}|\nabla G|^{p-2}\le|E_I|^{2/p}\mathcal E^{1-2/p}$, or a
   $D$-improved spectral gap for $p\ge3$).
3. $1<p<2$ interior-only analogue of GPZ Thm 1.2(a) (outside the conjecture; not attempted).
4. Joint lower bound $\mathbb E\tau\ge c\,n^{\beta_p}\log(1/\epsilon)$: done for $p\ge3$ (Prop. L, $\epsilon\ge\frac12e^{-n^2/1510}$); open for
   $2<p<3$ (extremal graphs are not of degree $\le2$, so the dynamics is nonlinear) and for $n^4\log\frac1\epsilon$ at $p=2$ (lollipop).
