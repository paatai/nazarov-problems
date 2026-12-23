Curated by Paata Ivanisvili

# N181, additions to `constructor_A.md` (constructor A): sharp classes, which operators $A$, symmetric $DG$, literature, an explicit parabolic system

This file does not change the audited text. "Main text" means `constructor_A.md`; its lemmas are quoted as Lemma A, …, Lemma H and its sections as §3.x. BU = backward uniqueness for (1.1): two solutions in
$L^\infty((0,\infty);H)$ that agree on $[t',\infty)$ for some $t'>0$ agree on $(0,\infty)$.

## 0. Claims of this file

**Weight sequences.** $M=(M_l)_{l\ge0}$ is a sequence of positive numbers with $M_0=1$ such that $m_l:=M_l/l!$ is log-convex. $C\{M\}$ is quasi-analytic if and only if $\sum_{l\ge1}M_{l-1}/M_l=\infty$ (Denjoy–Carleman).

> **Theorem 5 (sharp classes).** (a) Let $\sum_lM_{l-1}/M_l<\infty$. Then for every $\gamma\in(0,\frac14]$ the maps $P$ and $G$ of Theorems 1 and 2 can be chosen with
> $\|P^{(l)}(t)\|\le C^{l+1}M_l$ $(t\in\mathbb R,\ l\ge0)$ and $\|D^lG(x)\|\le C^{l+1}M_l$ $(x\in\ell^2,\ l\ge1)$.
> (b) Consequently, for a sequence $M$ as above the following are equivalent:
> (i) $\sum_lM_{l-1}/M_l=\infty$, i.e. $C\{M\}$ is quasi-analytic;
> (ii) BU holds for every separable real Hilbert space $H$, every bounded self-adjoint $A$ and every $G$ with (1.2) and $\sup_x\|D^lG(x)\|\le C^{l+1}M_l$ $(l\ge2)$ for some $C$.

(i)$\Rightarrow$(ii) is the verified positive theorem of the sheet (item (E) of N181). New here is (a), hence (ii)$\Rightarrow$(i).

> **Theorem 9 (linear version; how regular must a non-symmetric form be?).** For a sequence $M$ as above the following are equivalent:
> (i) $C\{M\}$ is quasi-analytic;
> (ii) for every Hilbert space $H$, every bounded self-adjoint $A$ on $H$, every $T>0$ and every $\mathcal B\in C^\infty([0,T];\mathcal L(H))$ with $\operatorname{Re}\langle\mathcal B(t)v,v\rangle\ge\alpha|v|^2$ for some $\alpha>0$ and $\|\mathcal B^{(l)}(t)\|\le C^{l+1}M_l$ for some $C$ $(l\ge0)$:
> if $e\in L^2(0,T;H)$, $Ae\in H^1(0,T;H)$, $(Ae)'=-\mathcal B(t)e$ and $(Ae)(T)=0$, then $e=0$;
> (iii) for all Hilbert spaces $V\subset H$ (dense, continuous) and all sesquilinear forms $a(t;\cdot,\cdot)$ on $V$, of class $C\{M\}$ in $t\in[0,T]$, with $\operatorname{Re}a(t;v,v)+\lambda|v|^2\ge\alpha\|v\|_V^2$ $(\alpha>0)$, backward uniqueness holds in the sense of Lions–Malgrange, i.e. (1.1)–(1.4) of their paper imply $u=0$.

So in Problem 3.4 of Lions and Malgrange "suffisamment régulière en $t$" is enough exactly for quasi-analytic classes. The proof of Theorem 9 does not use the sheet.

> **Theorem 6 (operators for which BU holds).** Let $A$ be a bounded self-adjoint operator on a separable real Hilbert space, $\gamma\in[0,1)$, $L=\frac8{1-\gamma}$. For Borel sets $B$ let $\mathbb 1_B(A)$ be the spectral projection, and let
> $$N_k=\dim\operatorname{Ran}\mathbb 1_{[2^{-k}/L,\ 2^{-k}L]}(A)\in\{0,1,\dots,\infty\}\qquad(k\ge1).$$
> (a) There is $C_\gamma$, depending only on $\gamma$, such that BU holds for every $G\in C^\infty$ satisfying (1.2) with $\sup\|DG\|\le\gamma$, provided that
> $$\sum_{k\ge1}e^{-C_\gamma N_k}=\infty;$$
> in particular if $\liminf_kN_k<\infty$, or if $N_k\le\frac1{C_\gamma}\log k$ for all large $k$. (Of the smoothness of $G$ only $G\in C^{1,1}$ and the $C^1$ regularity of the two solutions are used. If $\liminf_kN_k<\infty$, the linear equation $(Ae)'=-(I-P(t))e$ has backward uniqueness for every norm-continuous $P$ with $\sup\|P\|\le\gamma$.)
> (b) Suppose that there are gaps $(\alpha_n,\beta_n)\subset(0,\infty)\setminus\sigma(A)$ with $\alpha_n\to0$ and $\inf_n\frac{\beta_n-\alpha_n}{\beta_n+\alpha_n}>\gamma$. Then BU holds for every $G$ with $\operatorname{Lip}(G)\le\gamma$; no smoothness is needed.
>
> **Theorem 7 (operators for which BU fails).** Let $A$ be a bounded self-adjoint operator on a separable real Hilbert space $H$, $\gamma\in(0,\frac14]$. There is $q_\gamma>1$ such that the following holds. Suppose that
> $\frac1{\log k}\dim\operatorname{Ran}\mathbb 1_{(q_\gamma^{-k-1},\,q_\gamma^{-k}]}(A)\to\infty$ as $k\to\infty$. Then there are $G$ with (1.2) and $\sup\|DG\|\le\gamma$, and two bounded $C^\infty$ solutions of (1.1) on $[0,\infty)$, for this $A$ on this $H$, that agree for $t\ge t_*$ and differ at every $t\in[0,t_*)$.

**The threshold.** So the deciding quantity is the number of eigenvalues (with multiplicity) of $A$ in the octave $[2^{-k-1},2^{-k}]$, and the borderline is of order $\log k$: a small constant multiple of $\log k$ is still too few, $\gg\log k$ is enough. The constant is not determined, and irregular distributions are covered only as far as the two theorems say.

Examples. BU **holds** for all $G$ with (1.2) if $A=\operatorname{diag}(2^{-n})$, $A=\operatorname{diag}(q^{-n})$ ($q>1$ arbitrary), $A=\operatorname{diag}(e^{-n^b})$ with $b\ge1$, $A=\operatorname{diag}(e^{-n/\log\log(n+16)})$. BU **fails** for some $G$ with (1.2), with $\sup\|DG\|$ as small as we like, if
$A=\operatorname{diag}(n^{-a})$ ($a>0$ arbitrary), $A=\operatorname{diag}(e^{-n^b})$ with $0<b<1$, $A=\operatorname{diag}(e^{-n/(\log(n+2))^2})$, or if $\sigma(A)\supset(0,\varepsilon)$ for some $\varepsilon>0$; the last case contains the kinetic operator $A=$ multiplication by $\xi_1/\langle\xi\rangle$ of Nazarov–Zumbrun §4.

So the answer to the coordinator's question 2 is: *not* every $A$ whose positive spectrum accumulates at $0$, in particular not $\operatorname{diag}(2^{-n})$.

> **Theorem 10 (explicit parabolic system; second proof of Theorems 1–3).** For every $\kappa\in(0,1)$ there is a strongly parabolic $2\times2$ system on the circle,
> $u_t=(b\partial_x)^2u+q(t,x)v$, $\ v_t=(\check b\partial_x)^2v+q(t,x-\pi)u$, $\ b=(1+\mathrm i\kappa\sin x)^{-1}$, $\ \check b=(1-\mathrm i\kappa\sin x)^{-1}$, with a coupling $q\in C^\infty$ (Gevrey of any prescribed order $s>1$ in $t$, as small as one likes), and a $C^\infty$ solution that is $\not\equiv0$ for
> $0\le t<t_*$ and vanishes for $t\ge t_*$. From this example Theorems 1, 2, 3 and the negative answer to Problem 3.4 of Lions–Malgrange follow again, independently of the main text. Precise statement and proof: Part VI (self-contained, about one page and a half).
>
> **Remark 8 (symmetric $DG$).** If $A\ge0$ and $DG(x)$ is self-adjoint for all $x$, BU holds under (1.2). Short proof in Part III.

| Claim | Tag | Where |
|---|---|---|
| Theorem 5(a) | [proved] | Part I |
| Theorem 5(b) | [proved], uses item (E) of the sheet (verified there) for (i)$\Rightarrow$(ii) | I.6 |
| Theorem 9 | [proved] | I.7 |
| Theorem 6 | [proved] | (a) Part II.1, (b) Part II.2 |
| Theorem 7 and the examples | [proved] | Part II.3, II.4 |
| Theorem 10, Corollary 11 | [proved] | Part VI |
| Remark 8 | [proved] (known earlier in the project) | Part III |
| $\|R(z)\|$ small on the complex neighbourhood, for truncated examples | [numerical], a check only | I.8 |
| Pliś 1960 $\Rightarrow$ $C^m$ version of Theorem 1 (Proposition P) | [proved], short | Part IV.2 |
| Truncated and explicit examples checked numerically | [numerical], checks only | I.8, VI.4 |

---

# Part I. All non-quasi-analytic classes

The cut-offs of the main text live on intervals of length $\approx d_k/\mu_k$, and each of them must lie in $C\{M\}$. This costs $\sum a_l\log(1/a_l)<\infty$, $a_l=M_{l-1}/M_l$. We avoid all cut-offs near $t_*$: the solution and the coupling are now **real-analytic on $[0,t_*)$**, with
a quantitative complex neighbourhood; only the behaviour at $t_*$ is not analytic. Smoothness in $C\{M\}$ up to $t_*$ then follows from the log-convexity of $M_l/l!$ alone.

## I.1 Weight sequences

Let $M$ be as in Section 0. Put $\lambda_l=M_l/M_{l-1}=l\,m_l/m_{l-1}$ $(l\ge1)$. Then $\lambda_l/l$ is nondecreasing, so $\lambda_l$ is increasing and $\lambda_l\ge l\lambda_1$, $M_l\ge l!\,\lambda_1^l$. Let
$$\omega(\mu)=\sup_{l\ge0}\log\frac{\mu^l}{M_l}\qquad(\mu>0).$$
$\omega$ is nonnegative, nondecreasing, and $\omega(\mu)\le\mu/\lambda_1$.

**Lemma I1.** (a) $\omega(\Theta\mu)\le\Theta(1+2\omega(\mu))$ for $\Theta\ge1$, $\mu\ge\lambda_1$. (b) $\int_0^\infty\omega(\mu)\mu^{-2}d\mu=\sum_{l\ge1}\frac1{\lambda_l}$.
(c) Let $\delta>0$, $\Gamma\ge1$, $\mu>0$ and $\delta\Gamma\ge\omega(\mu)$. Then $l!\,(\mu/\Gamma)^l\,e^{-\delta\Gamma}\le(2e^\delta)^lM_l$ for all $l\ge0$.

*Proof.* Let $n(\sigma)=\#\{l\ge1:\lambda_l\le\sigma\}$. As $M_l=\lambda_1\cdots\lambda_l$ with increasing $\lambda_l$, $\omega(\mu)=\sum_{l\le n(\mu)}\log\frac\mu{\lambda_l}=\int_0^\mu\frac{n(\sigma)}\sigma d\sigma$. This gives (b):
$\int_0^\infty\omega\mu^{-2}d\mu=\int_0^\infty\frac{n(\sigma)}{\sigma}\int_\sigma^\infty\frac{d\mu}{\mu^2}d\sigma=\int_0^\infty\frac{n(\sigma)}{\sigma^2}d\sigma=\sum_l\frac1{\lambda_l}$.
(a) We claim $n(\Theta\sigma)\le\Theta(n(\sigma)+1)$. Let $l=n(\Theta\sigma)$, $l'=\lfloor l/\Theta\rfloor$. If $l'=0$, then $l<\Theta$. If $l'\ge1$, then $\lambda_{l'}\le\frac{l'}l\lambda_l\le\frac1\Theta\Theta\sigma=\sigma$, so $n(\sigma)\ge l'>\frac l\Theta-1$. Hence $n(\Theta\sigma)\le2\Theta n(\sigma)$ for
$\sigma\ge\lambda_1$, and $\omega(\Theta\mu)=\int_0^{\Theta\lambda_1}\frac{n(\sigma)}\sigma d\sigma+\int_{\lambda_1}^\mu\frac{n(\Theta\sigma)}\sigma d\sigma\le\omega(\Theta\lambda_1)+2\Theta\omega(\mu)\le\Theta+2\Theta\omega(\mu)$.
(c) If $l\le\Gamma$, then $l!\le\Gamma^l$ and the left side is at most $\mu^le^{-\omega(\mu)}\le M_l$. Let $l>\Gamma$ and $i=\lceil\Gamma\rceil\le\min(l,2\Gamma)$. Then $M_i\ge\mu^ie^{-\omega(\mu)}\ge\mu^ie^{-\delta\Gamma}\ge(\mu e^{-\delta})^i$ and $i!\le i^i$, so
$m_i^{1/i}\ge\frac{\mu e^{-\delta}}i\ge\frac{\mu e^{-\delta}}{2\Gamma}$. Since $\log m_l$ is convex and $m_0=1$, $m_l^{1/l}$ is nondecreasing. So $m_l\ge(\frac{\mu e^{-\delta}}{2\Gamma})^l$, that is $l!(\mu/\Gamma)^l\le(2e^\delta)^lM_l$. $\square$

**Lemma I2 (lengths).** Let $\sum_l1/\lambda_l<\infty$, $\delta>0$, $q>1$, $\mu_k=q^k$. There are $T_k>0$ $(k\ge0)$ such that, with $\Gamma_k:=\mu_kT_k$:
(T1) $q^{-1}T_k\le T_{k+1}\le T_k$, hence $\Gamma_k\le\Gamma_{k+1}\le q\Gamma_k$; (T2) $\sum_kT_k<\infty$; (T3) $\Gamma_k\ge k+1$; (T4) $\delta\Gamma_k\ge\omega(\mu_k)$.

*Proof.* Put $\hat\Gamma_i=\frac1\delta\omega(\mu_i)+i+1$, a nondecreasing sequence, and $T_k=\sup_{i\ge k}\hat\Gamma_i/\mu_i$. For $\mu_k\ge\lambda_1$ Lemma I1(a) with $\Theta=q^{i-k}$ gives $\frac{\omega(\mu_i)}{\mu_i}\le\frac{1+2\omega(\mu_k)}{\mu_k}$ for all $i\ge k$; and
$\sup_{i\ge k}(i+1)q^{-i}\le C_qq^{-k/2}$. So $T_k$ is finite and $T_k\le\frac{1+2\omega(\mu_k)}{\delta\mu_k}+C_qq^{-k/2}$. As $\omega$ is nondecreasing, $(1-\frac1q)\frac{\omega(\mu_k)}{\mu_k}\le\int_{\mu_k}^{\mu_{k+1}}\frac{\omega(\mu)}{\mu^2}d\mu$, so (T2) follows from Lemma I1(b). $T_k$ is nonincreasing, and
$T_k=\max(\hat\Gamma_k/\mu_k,T_{k+1})$ with $\hat\Gamma_k/\mu_k\le q\hat\Gamma_{k+1}/\mu_{k+1}\le qT_{k+1}$; this is (T1). (T3), (T4) hold because $\Gamma_k\ge\hat\Gamma_k$. $\square$

**Lemma I3 (calculus in $C\{M\}$).** (a) $\binom ljM_jM_{l-j}\le M_l$. (b) Let $f\in C^\infty(I;X)$, $\|f^{(k)}\|_\infty\le KB^kM_k$, and let $g$ be as in Lemma B at the point $y$. Then $\|(f\circ g)^{(l)}(y)\|\le K(b_MB_1(1+A_1B))^lM_l$ with $b_M=\max(1,1/m_1)$.
(c) If $\sum_l1/\lambda_l<\infty$ and $\kappa>0$, there is a nondecreasing $h\in C^\infty(\mathbb R)$, $h=0$ on $(-\infty,0]$, $h=1$ on $[\kappa,\infty)$, $|h^{(l)}|\le C^{l+1}M_l$ for all $l\ge0$.

*Proof.* (a) $m_jm_{l-j}\le m_0m_l=m_l$ by log-convexity. (b) As in the proof of Lemma B the norm is at most $K\,l!\,B_1^l\sum_{k=1}^lm_k\binom{l-1}{k-1}(A_1B)^k$, and $m_l/m_k=\prod_{i=k+1}^l\frac{m_i}{m_{i-1}}\ge m_1^{l-k}$, so $m_k\le b_M^lm_l$.
(c) This is classical (e.g. W. Rudin, *Real and Complex Analysis*, proof of Theorem 19.10; L. Hörmander, *The Analysis of Linear Partial Differential Operators I*, Theorem 1.3.5). Proof: let $\Sigma=\sum1/\lambda_l$, $\kappa_0=\frac\kappa2$, $\kappa_l=\frac\kappa{2\Sigma\lambda_l}$, $u_l=\kappa_l^{-1}\mathbb 1_{[0,\kappa_l]}$, $g_n=u_0*\dots*u_n$. The $g_n$ $(n\ge1)$ are probability densities
supported in $[0,\kappa]$, with a common Lipschitz constant, and $\|g_{n+1}-g_n\|_\infty\le\kappa_{n+1}\operatorname{Lip}(g_1)$; so $g_n\to g$ uniformly. For $n>l$, $g_n^{(l)}=\prod_{i=1}^l\frac{1-\text{(translation by }\kappa_i)}{\kappa_i}\,[u_0*u_{l+1}*\dots*u_n]$, so
$|g_n^{(l)}|\le\frac1{\kappa_0}\prod_{i=1}^l\frac2{\kappa_i}=\frac1{\kappa_0}(\frac{4\Sigma}\kappa)^lM_l$. The same holds for $g$. Put $h(x)=\int_{-\infty}^xg$ and use $M_{l-1}\le M_l/\lambda_1$. $\square$

## I.2 The analytic construction: statement

Fix $c\in(0,\frac18]$, $q=1+\frac c8$, $\mu_k=q^k$.

**Proposition N.** There are $\delta,\epsilon\in(0,1)$, depending only on $c$, with the following property. Let $(T_k)_{k\ge0}$ satisfy (T1), (T2), (T3). Then for every sufficiently large $k_0$ there are $t_*,t_0>0$ and, with $d_k=\lceil\frac c{64}\Gamma_k\rceil$ and the space $H_0$ and the operators $A,S$ of §3.3 built from these $d_k$ $(k\ge k_0)$,
real-analytic functions $e:(-t_0,t_*)\to H_0$ and $R:(-t_0,t_*)\to\mathcal L(H_0)$ such that

* (N1) $(Ae)'=-(I-cS-R(t))e$ and $e(t)\neq0$ on $(-t_0,t_*)$; $R(t)$ has rank one;
* (N2) there are $\sigma_{k_0-1}<-t_0<0<\sigma_{k_0}<\sigma_{k_0+1}<\dots\to t_*$ such that $\|R^{(m)}(t)\|\le m!\,(\epsilon T_j)^{-m}e^{-\delta\Gamma_j}$ for all $m\ge0$, $j\ge k_0$, $t\in[\sigma_{j-1},\sigma_j]\cap(-t_0,t_*)$;
* (N3) $e^{(m)}(t)\to0$ as $t\uparrow t_*$ for every $m\ge0$.

**Conventions for the proof.** $C,C_1,\dots\ge1$ and $c_1,c_2,\dots\in(0,1)$ are constants that depend only on $c$. There are two further constants $K\ge1$ and $\epsilon\in(0,1)$; $K$ will be chosen large depending only on $c$, and then $\epsilon$ small depending only on $c$ and $K$. $k_0$ is chosen last. In particular $k_0$ is so large that $\frac c{64}\Gamma_{k_0}\ge1$, so
$$\frac c{64}\Gamma_k\le d_k\le\frac c{32}\Gamma_k\qquad(k\ge k_0). \tag{I.1}$$
We use (T1) in the form $T_{k+1}\le T_k\le qT_{k+1}$, $\Gamma_k\le\Gamma_{k+1}\le q\Gamma_k$, and $q\le\frac{65}{64}$.

**Timeline.** As in §3.3: $\tau_{k_0}=0$, $\sigma_k=\tau_k+\frac38T_k=\tau_{k+1}-\frac38T_{k+1}$ $(k\ge k_0)$, $\sigma_{k_0-1}=-\frac38T_{k_0}$, $\theta_k=\frac18T_{k+1}$ $(\le\frac18T_k)$, $t_*=\lim\sigma_k<\infty$, $I_j=[\sigma_{j-1},\sigma_j]$ $(j\ge k_0)$, $|I_j|=\frac34T_j$. Let $\mu_*(t)=\mu_j$ for $t\in I_j$ (a nondecreasing step function).
**Complex neighbourhood.** $\Omega_j=\{t+\mathrm is:t\in I_j,|s|\le\epsilon T_j\}$, $\Omega=\bigcup_{j\ge k_0}\Omega_j$. Always $z=t+\mathrm is$. All functions below are holomorphic in a neighbourhood of $\Omega$; this will be clear from their definition and (I.4).

*Geometry.* For $z\in\Omega_j$:
$$|s|\le\epsilon T_k\ \ (k\le j);\qquad \tau_k-t\ge\tfrac38(k-j)T_k,\quad |s|\le3\epsilon(\tau_k-t)\ \ (k>j). \tag{I.2}$$
Indeed for $k>j$, $\tau_k-t\ge\tau_k-\sigma_j=\frac38T_k+\frac34\sum_{i=j+1}^{k-1}T_i$, which is $\ge\frac38(k-j)T_k$ and $\ge\frac38T_{j+1}\ge\frac3{8q}T_j$.

## I.3 The building blocks

**Step 1 (the clock $\Lambda$).** Let $\Lambda'(z)=\sum_{k\ge k_0}\mu_k\exp\bigl(-(\frac{z-\tau_k}{T_k})^2\bigr)$, $\Lambda(0)=0$. Then
$$|\Lambda'(z)|\le C_\Lambda\mu_j\ \ (z\in\Omega_j),\qquad \Lambda'(t)\ge\tfrac12\mu_*(t)\ \ (t\text{ real}). \tag{I.3}$$
*Proof.* By (I.2), for $\epsilon\le\frac15$, $\operatorname{Re}(\frac{z-\tau_k}{T_k})^2\ge-\epsilon^2$ for $k\le j$ and $\ge(1-9\epsilon^2)(\frac{\tau_k-t}{T_k})^2\ge\frac12\cdot\frac9{64}(k-j)^2$ for $k>j$. So the series converges uniformly on $\Omega_j$ and $|\Lambda'|\le\sum_{k\le j}e\mu_k+\mu_j\sum_{n\ge1}q^ne^{-9n^2/128}\le C_\Lambda\mu_j$.
For real $t\in I_j$ the term $k=j$ is $\ge\mu_je^{-9/64}\ge\frac12\mu_j$ and all terms are positive. $\square$

**Step 2 (states that are good at all times).** For $k\ge k_0$ let
$$\rho_k(z)=\mu_k\Bigl(1+\frac c2\tanh\frac{3(z-\tau_k)}{T_k}\Bigr),\quad \ell_k(z)=\exp\Bigl(-\int_{\tau_k}^z\rho_k\Bigr)=e^{-\mu_k(z-\tau_k)}g_k(z),\quad g_k(z)=\exp\Bigl(-\frac{c\mu_k}2\int_{\tau_k}^z\tanh\frac{3(\zeta-\tau_k)}{T_k}d\zeta\Bigr),$$
$$\hat g_{k,i}=(c\mu_k)^{-i}\,g_k^{(i)}/g_k,\qquad \hat v_k=\sum_{j=1}^{d_k}\hat g_{k,d_k-j}\,\phi_{k,j},\qquad v_k=\ell_k\hat v_k .$$
Exactly as in Lemma D(a) (there $g_k(t)=F(c\mu_k(t-\tau_k))$, here a different function; only $\hat g_{k,0}=1$ and $\frac{d}{dz}g_k^{(i)}=g_k^{(i+1)}$ are used),
$$\mu_k^{-1}v_k'=-(I-cS)v_k+c\,\hat g_{k,d_k}\ell_k\,\phi_{k,1},\qquad\langle v_k,\phi_{k,d_k}\rangle=\ell_k .$$
We claim that for $\epsilon\le\frac1{20}$, all $k\ge k_0$ and all $z\in\Omega$,
$$\|\hat v_k(z)\|\le3,\qquad|\hat g_{k,d_k}(z)|\le3e^{-d_k/4},\qquad\Bigl|\log\frac{|\ell_k(z)|}{\ell_k(t)}\Bigr|\le\epsilon\Gamma_k . \tag{I.4}$$
*Proof.* Let $U_k=\{\zeta:|\operatorname{Im}\zeta|\le\frac14\max(T_k,|\operatorname{Re}\zeta-\tau_k|)\}$. For $\zeta\in U_k$ write $\frac{3(\zeta-\tau_k)}{T_k}=a+\mathrm ib$; so $|b|\le\frac14\max(3,|a|)$. We have $|\tanh(a+\mathrm ib)|^2=\frac{\sinh^2a+\sin^2b}{\sinh^2a+\cos^2b}$. If $|b|\le\frac\pi4$ this is $\le1$. If $|b|>\frac\pi4>\frac34$, then
$|a|\ge4|b|>\pi$ and it is $\le1+\frac1{\sinh^2a}\le1.01$. So $\tanh\frac{3(\zeta-\tau_k)}{T_k}$ is holomorphic near $U_k$ and bounded there by $\frac54$; hence $|g_k'/g_k|\le\frac58c\mu_k$ on $U_k$.
If $z\in\Omega$, the disc $|\zeta-z|\le\frac{T_k}{20}$ lies in $U_k$: by (I.2) $|s|\le3\epsilon\,h\,T_k$ with $h=\max(1,\frac{|t-\tau_k|}{T_k})$, so $|\operatorname{Im}\zeta|\le(\frac3{20}h+\frac1{20})T_k\le\frac15hT_k$, while $\max(T_k,|\operatorname{Re}\zeta-\tau_k|)\ge(h-\frac1{20})T_k\ge\frac{19}{20}hT_k$ and $\frac15\le\frac14\cdot\frac{19}{20}$.
For $1\le i\le d_k$ put $r_i=\frac{8i}{5c\mu_k}$. By (I.1) $r_i\le\frac{8d_k}{5c\mu_k}\le\frac{T_k}{20}$. Since $|g_k(\zeta)|\le|g_k(z)|e^{\frac58c\mu_kr_i}=|g_k(z)|e^i$ on $|\zeta-z|\le r_i$, Cauchy's estimate and $i!\le e\sqrt i(i/e)^i$ give
$|\hat g_{k,i}(z)|\le i!\,\bigl(\frac5{8i}\bigr)^ie^i\le e\sqrt i\,(\tfrac58)^i$. So $\|\hat v_k\|^2\le1+e^2\sum_{i\ge1}i(\frac{25}{64})^i=1+e^2\frac{25\cdot64}{39^2}<9$, and $e\sqrt d(\frac58)^d\le3e^{-d/4}$ because $\log\frac85>0.469$ and $e\sqrt d\,e^{-0.219d}\le e\,(2e\cdot0.219)^{-1/2}<3$.
*Third claim.* $\log|\ell_k(t+\mathrm is)|-\log\ell_k(t)=\int_0^s\operatorname{Im}\rho_k(t+\mathrm iu)\,du$. If $|s|\le\epsilon T_k$, this is at most $\epsilon T_k\mu_k\frac c2\frac54\le\epsilon\Gamma_k$ in absolute value. If $|s|>\epsilon T_k$, then by (I.2) $\tau_k-t\ge\frac38T_k$ and $|s|\le3\epsilon(\tau_k-t)$; with $a=\frac{3(t-\tau_k)}{T_k}$, $|a|\ge\frac98$,
$|\operatorname{Im}\tanh(a+\mathrm ib)|=\frac{|\sin2b|}{\cosh2a+\cos2b}\le\frac1{2\sinh^2a}$, so the integral is at most $3\epsilon\frac{|a|T_k}3\cdot\mu_k\frac c2\cdot\frac1{2\sinh^2a}\le\epsilon\Gamma_k$. $\square$

**Step 3 (amplitudes on the real axis).** For real $t$: $\mu_k(1-\frac c2)\le\rho_k\le\mu_k(1+\frac c2)$, and since $\tanh\frac34>\frac12$: $\rho_k\ge\mu_k(1+\frac c4)$ if $t-\tau_k\ge\frac14T_k$, $\rho_k\le\mu_k(1-\frac c4)$ if $t-\tau_k\le-\frac14T_k$. Let $a_{k_0}=1$, $\beta_k=a_k\ell_k$, with $a_{k+1}$ chosen so that $\beta_{k+1}(\sigma_k)=\beta_k(\sigma_k)$. Put
$\rho_*=\rho_j$ on $I_j$. For $t\in I_j$
$$\frac{\beta_k(t)}{\beta_j(t)}=\exp\int_t^{\sigma_{k-1}}(\rho_k-\rho_*)\ \ (k>j),\qquad\frac{\beta_k(t)}{\beta_j(t)}=\exp\int_{\sigma_k}^t(\rho_*-\rho_k)\ \ (k<j). \tag{I.5}$$
If $|t-\sigma_k|\le\theta_k$, then $t-\tau_k\ge\frac38T_k-\theta_k\ge\frac14T_k$ and $t-\tau_{k+1}\le-\frac14T_{k+1}$, so as in Lemma E(a) $\rho_k(t)-\rho_{k+1}(t)\ge\frac{3c}8\mu_k$. Hence
$$\frac{\beta_{j+1}(t)}{\beta_j(t)}\le e^{-\frac{3c}8\mu_j(\sigma_j-t)}\ \ (0\le\sigma_j-t\le\theta_j),\qquad\frac{\beta_{j-1}(t)}{\beta_j(t)}\le e^{-\frac{3c}8\mu_{j-1}(t-\sigma_{j-1})}\ \ (0\le t-\sigma_{j-1}\le\theta_{j-1},\ j>k_0). \tag{I.6}$$

**Step 4 (distances).** Let $\Lambda_k(z)=\mu_kz+\Lambda(z)$, increasing on the real axis. For real $t$ and $\bullet\in\{-,0,+\}$ put
$$\sigma_k^\pm=\sigma_k\pm\tfrac12\theta_k,\quad\sigma_k^0=\sigma_k,\qquad\Delta_k^\bullet(t)=|\Lambda_k(t)-\Lambda_k(\sigma_k^\bullet)|,\qquad\Delta_k=\Delta_k^0 .$$
By (I.3), for every $\bullet$,
$$\Delta_k^\bullet(t)\ge\mu_k|t-\sigma_k^\bullet|,\qquad\Delta_k^\bullet(t)\ge\tfrac12\Bigl|\int_{\sigma_k^\bullet}^t\mu_*\Bigr| . \tag{I.7}$$
For $t\in I_j$, $k\ne j$ let $\nu=\nu(k,j)$ be $k-1$ if $k>j$ and $k$ if $k<j$ ($\sigma_\nu$ separates $t$ from block $k$). Then
$$\Bigl|\log\frac{\beta_k(t)}{\beta_j(t)}\Bigr|\le4\Delta_\nu(t). \tag{I.8}$$
Indeed, for $k>j$ both $\rho_k$ and $\rho_*$ are in $(0,2\mu_k)$ on $[t,\sigma_{k-1}]$, so (I.5) gives the bound $2\mu_k(\sigma_{k-1}-t)\le2q\Delta_{k-1}(t)$. For $k<j$ both are in $(0,2\mu_*)$ on $[\sigma_k,t]$ and the bound is $2\int_{\sigma_k}^t\mu_*\le4\Delta_k(t)$.

**Step 5 (analytic steps).** Let $\mathcal E(w)=\pi^{-1/2}\int_{-\infty}^we^{-u^2}du$, an entire function with $1-\mathcal E(w)=\mathcal E(-w)$. For $w=a+\mathrm ib$, integrating along the horizontal line, $|\mathcal E(w)|\le e^{b^2}\mathcal E(a)$; and $\mathcal E(a)\le\frac12e^{-a^2}$ for $a\le0$. So
$$|\mathcal E(w)|\le e^{-\operatorname{Re}w^2}\ \text{ if }\operatorname{Re}w\le0,\qquad|\mathcal E(w)|\le e^{(\operatorname{Im}w)^2}\ \text{ always.} \tag{I.9}$$
Put $\mathcal E_k^\bullet(z)=\mathcal E\bigl(w_k^\bullet(z)\bigr)$, $w_k^\bullet(z)=(K/\Gamma_k)^{1/2}\bigl(\Lambda_k(z)-\Lambda_k(\sigma_k^\bullet)\bigr)$: a step from $0$ to $1$ at $\sigma_k^\bullet$.

**Lemma N1.** There is $C_1$ such that for $\epsilon\le\frac1{10C_1}$, all $z=t+\mathrm is\in\Omega$, $k\ge k_0$ and $\bullet$, with
$B_k^\bullet(t):=\exp\bigl(-\frac K{2\Gamma_k}\Delta_k^\bullet(t)^2+2C_1K\epsilon\Gamma_k\bigr)$:
(a) $|\mathcal E_k^\bullet(z)|\le B_k^\bullet(t)$ if $t\le\sigma_k^\bullet$, and $|1-\mathcal E_k^\bullet(z)|\le B_k^\bullet(t)$ if $t\ge\sigma_k^\bullet$;
(b) $|\mathcal E_k^\bullet(z)|,|1-\mathcal E_k^\bullet(z)|\le2e^{2C_1K\epsilon\Gamma_k}$;
(c) $|\frac{d}{dz}\mathcal E_k^\bullet(z)|\le K^{1/2}(\mu_k+C_\Lambda\mu_*(t))B_k^\bullet(t)$.

*Proof.* Let $t\in I_j$ and $\xi=\Lambda_k(z)-\Lambda_k(t)$. We show $|\xi|\le C\epsilon(\Delta_k(t)+\Gamma_k)$. By (I.3) $|\xi|\le\epsilon T_j(\mu_k+C_\Lambda\mu_j)$. If $j\in\{k,k+1\}$, this is $\le C\epsilon T_k\mu_k$. If $j<k$, it is $\le C\epsilon T_j\mu_k$, and $\sigma_k-t\ge|I_{j+1}|=\frac34T_{j+1}\ge\frac3{4q}T_j$, so it is
$\le C\epsilon\mu_k(\sigma_k-t)\le C\epsilon\Delta_k(t)$. If $j\ge k+2$, it is $\le C\epsilon\mu_jT_j\le C\epsilon q\Gamma_{j-1}$, and $\Delta_k(t)\ge\frac12\mu_{j-1}|I_{j-1}|=\frac38\Gamma_{j-1}$. Next, $\Delta_k(t)\le\Delta_k^\bullet(t)+|\Lambda_k(\sigma_k^\bullet)-\Lambda_k(\sigma_k)|\le\Delta_k^\bullet(t)+C\Gamma_k$. Altogether
$|\xi|\le C_1\epsilon(\Delta_k^\bullet(t)+\Gamma_k)$.
Write $\Delta=\Delta_k^\bullet(t)$, $\Gamma=\Gamma_k$, $w=w_k^\bullet(z)=(K/\Gamma)^{1/2}(\pm\Delta+\xi)$, with $+$ if $t\ge\sigma_k^\bullet$. Then $\operatorname{Re}w^2\ge\frac K\Gamma(\Delta^2-2\Delta|\xi|-|\xi|^2)$. As $C_1\epsilon\le\frac1{10}$,
$2\Delta|\xi|+|\xi|^2\le2C_1\epsilon(\Delta^2+\Delta\Gamma)+2C_1^2\epsilon^2(\Delta^2+\Gamma^2)\le(3C_1\epsilon+2C_1^2\epsilon^2)\Delta^2+(C_1\epsilon+2C_1^2\epsilon^2)\Gamma^2\le\frac12\Delta^2+2C_1\epsilon\Gamma^2$. So
$$|e^{-w^2}|=e^{-\operatorname{Re}w^2}\le B_k^\bullet(t). \tag{I.10}$$
This gives (c), since $\frac{d}{dz}\mathcal E_k^\bullet=\pi^{-1/2}(K/\Gamma)^{1/2}\Lambda_k'(z)e^{-w^2}$ and $\Gamma\ge1$. (a): let $t\le\sigma_k^\bullet$. If $\operatorname{Re}w\le0$, use (I.9) and (I.10). If $\operatorname{Re}w>0$, then $\Delta<|\xi|$, so $\Delta\le2C_1\epsilon\Gamma$ and $|\xi|\le2C_1\epsilon\Gamma$, and (I.9) gives
$|\mathcal E(w)|\le\exp(\frac K\Gamma|\xi|^2)\le\exp(4C_1^2\epsilon^2K\Gamma)$, while $B_k^\bullet(t)\ge\exp(-2C_1^2\epsilon^2K\Gamma+2C_1K\epsilon\Gamma)$, which is larger because $6C_1^2\epsilon^2\le2C_1\epsilon$. The case $t\ge\sigma_k^\bullet$ is the same for $\mathcal E(-w)$. (b) follows from (a). $\square$

From now on $\epsilon_1:=2C_1K\epsilon+\epsilon$. So all "losses" in (I.4) and Lemma N1 are at most $e^{\epsilon_1\Gamma_k}$, and $\epsilon_1$ is as small as we like once $K$ is fixed.

## I.4 Solution and coupling

Put $\chi_{k_0}=1-\mathcal E_{k_0}^+$, $\chi_k=\mathcal E_{k-1}^-(1-\mathcal E_k^+)$ $(k>k_0)$; $p_{k_0}=1-\mathcal E_{k_0}^0$, $p_k=\mathcal E_{k-1}^0-\mathcal E_k^0$ $(k>k_0)$, and
$$e=\sum_k\chi_k\beta_k\hat v_k,\qquad f=\sum_k\mu_k^{-1}\chi_k'\beta_k\hat v_k+c\sum_k\chi_k\beta_k\hat g_{k,d_k}\phi_{k,1},\qquad\mathcal M=\sum_kp_k\chi_k,\qquad\psi=\mathcal M^{-1}\sum_k\frac{p_k}{\beta_k}\phi_{k,d_k},$$
$$R(z)x=\langle x,\psi(z)\rangle f(z)$$
(sums over $k\ge k_0$; for complex $z$ in the complexified space, $\langle\cdot,\cdot\rangle$ extended bilinearly). By Step 2, $(Ae)'+(I-cS)e=f$. Since $\langle e,\phi_{k,d_k}\rangle=\chi_k\beta_k$, we have $\langle e,\psi\rangle=\mathcal M^{-1}\sum_kp_k\chi_k=1$. Therefore $Re=f$ and
$$(Ae)'=-(I-cS-R)e,\qquad e\ne0 .$$
It remains to show that all series converge locally uniformly on $\Omega$, that $|\mathcal M|\ge\frac12$, and the bounds (N2), (N3).

## I.5 Estimates

Fix $j\ge k_0$, $z=t+\mathrm is\in\Omega_j$ and write $\beta=\beta_j(t)$, $\Gamma=\Gamma_j$. An index $k\ne j$ is called *near* if $k=j+1$ and $\sigma_j-t<\theta_j$, or if $k=j-1\ge k_0$ and $t-\sigma_{j-1}<\theta_{j-1}$; all other $k\ne j$ are *far*. For far $k$ let $\nu=\nu(k,j)$, $\Delta=\Delta_\nu(t)$.

**Lemma N2 (far blocks).** There are $c_1,c_2,c_3$ such that for far $k$:
(a) $\Delta\ge c_1\Gamma_\nu$ and $\Delta\ge c_3(\Gamma+|k-j|)$;
(b) for $i\in\{k-1,k\}$, $i\ge k_0$, and all $\bullet$: $\Delta_i^\bullet(t)\ge c_2\Delta$, and $t<\sigma_i^\bullet$ if $k>j$, $t>\sigma_i^\bullet$ if $k<j$.

*Proof.* *Case $k>j$*, $\nu=k-1$. Then $\sigma_\nu-t\ge\theta_\nu$ (for $\nu=j$ because $k$ is far, for $\nu>j$ because $\sigma_\nu-t\ge|I_\nu|$). By (I.7) $\Delta\ge\mu_\nu\theta_\nu=\frac18\mu_\nu T_{\nu+1}\ge\frac1{8q}\Gamma_\nu$ and $\Delta\ge\mu_\nu(\sigma_\nu-\sigma_j)\ge\frac34(\nu-j)\Gamma_\nu$; with $\Gamma_\nu\ge\Gamma\ge1$
this gives (a). By (I.3) $\Delta\le(1+C_\Lambda)\mu_\nu(\sigma_\nu-t)$. Since $\sigma_\nu^\bullet-t\ge\sigma_\nu-t-\frac12\theta_\nu\ge\frac12(\sigma_\nu-t)$, $\Delta_\nu^\bullet\ge\frac12\mu_\nu(\sigma_\nu-t)\ge\frac\Delta{2(1+C_\Lambda)}$. And $\sigma_k^\bullet-t\ge\sigma_\nu-t$, so $\Delta_k^\bullet\ge\mu_k(\sigma_\nu-t)\ge\frac{\Delta}{1+C_\Lambda}$.
*Case $k<j$*, $\nu=k$. Then $t-\sigma_k\ge\theta_k$, so $\Delta\ge\mu_k\theta_k\ge\frac1{8q}\Gamma_k$, and by (I.7) $\Delta\ge\frac12\sum_{i=k+1}^{j-1}\mu_i|I_i|=\frac38\sum_{i=k+1}^{j-1}\Gamma_i$. If $k=j-1$, $\Gamma_k\ge\Gamma/q$; if $k\le j-2$, the sum is $\ge\Gamma_{j-1}+(j-2-k)$. This gives (a). By (I.3)
$\Delta\le(1+C_\Lambda)\int_{\sigma_k}^t\mu_*$. As $\mu_*$ is nondecreasing and $\sigma_k^\bullet-\sigma_k\le\frac12(t-\sigma_k)$, $\Delta_k^\bullet\ge\frac12\int_{\sigma_k^+}^t\mu_*\ge\frac14\int_{\sigma_k}^t\mu_*\ge\frac\Delta{4(1+C_\Lambda)}$. If $k-1\ge k_0$, then $\sigma_{k-1}^\bullet<\sigma_k$ and $\Delta_{k-1}^\bullet\ge\frac12\int_{\sigma_k}^t\mu_*\ge\frac\Delta{2(1+C_\Lambda)}$. $\square$

**Far blocks, continued.** Let $k$ be far, $i\in\{k-1,k\}$, $i\ge k_0$. We have $\Gamma_i\le q\Gamma_\nu\le\frac q{c_1}\Delta$. By Lemma N1 and N2(b), $B_i^\bullet(t)\le\exp(-\frac{Kc_2^2}{2\Gamma_i}\Delta^2+\epsilon_1\Gamma_i)\le\exp(-4c_4K\Delta+\frac{q\epsilon_1}{c_1}\Delta)$ with $c_4=\frac{c_1c_2^2}{8q}$. By (I.8), (I.4)
$|\beta_k(z)/\beta|^{\pm1}\le\exp(4\Delta+\frac{q\epsilon_1}{c_1}\Delta)$. We require
$$K\ge\frac8{c_4},\qquad\frac{4q\epsilon_1}{c_1}\le c_4K. \tag{I.11}$$
Then $B_i^\bullet(t)\,|\beta_k(z)/\beta|^{\pm1}\le e^{-3c_4K\Delta}$, and any factor $2e^{\epsilon_1\Gamma_i}$ is at most $2e^{c_4K\Delta}$. In $\chi_k$, in each of the two terms of $\chi_k'=(\mathcal E_{k-1}^-)'(1-\mathcal E_k^+)-\mathcal E_{k-1}^-(\mathcal E_k^+)'$, and in each of the two terms of
$p_k=\mathcal E^0_{k-1}-\mathcal E^0_k=(1-\mathcal E_k^0)-(1-\mathcal E_{k-1}^0)$ there is at least one factor bounded by some $B_i^\bullet(t)$ (up to the factor in Lemma N1(c)): for $k>j$ it is $\mathcal E_{k-1}^\bullet$, $\mathcal E_k^\bullet$ or a derivative, for $k<j$ it is $1-\mathcal E_k^\bullet$, $1-\mathcal E_{k-1}^\bullet$ or a derivative. The other factor is at most $2e^{\epsilon_1\Gamma_i}$. (For
$k=k_0$ drop $\mathcal E_{k_0-1}$.) Moreover $\mu_k^{-1}(\mu_i+C_\Lambda\mu_j)\le(1+C_\Lambda)q^{|k-j|}$. Hence for far $k$
$$\frac{|\chi_k\beta_k(z)|}\beta+\frac{|\chi_k'\beta_k(z)|}{\mu_k\beta}+\frac{|p_k|\beta}{|\beta_k(z)|}\le CK^{1/2}q^{|k-j|}e^{-2c_4K\Delta},\qquad
\sum_{k\ \rm far}(\dots)\le CK^{1/2}e^{-c_5K\Gamma}, \tag{I.12}$$
with $c_5=c_3c_4$, using $\Delta\ge c_3(\Gamma+|k-j|)$ and $K\ge C$. In particular all series converge uniformly on each $\Omega_j$.

**Near blocks and $k=j$: size and chain error.** For these $k$, $\beta_k(t)\le\beta$ by (I.6), and $\Gamma_{k-1},\Gamma_k\le q\Gamma$. By (I.4) and Lemma N1(b)
$$|\chi_k\beta_k(z)|\le4e^{4\epsilon_1\Gamma}\beta,\qquad c\,|\chi_k\beta_k\hat g_{k,d_k}|\le12c\,e^{4\epsilon_1\Gamma-d_k/4}\beta\le2e^{(4\epsilon_1-\delta_2)\Gamma}\beta,\qquad\delta_2:=\frac c{256q}, \tag{I.13}$$
because $d_k\ge\frac c{64}\Gamma_k\ge\frac c{64q}\Gamma$.

**Near blocks and $k=j$: derivatives of the steps.** We claim that for $k=j$ and for near $k$
$$\frac{|\chi_k'\beta_k(z)|}{\mu_k\beta}\le CK^{1/2}e^{4\epsilon_1\Gamma}\bigl(e^{-c_6K\Gamma}+e^{-\delta_2\Gamma}\bigr). \tag{I.14}$$
By Lemma N1(c) and (b) it is enough to look at the factors $B$. Note $\mu_i\theta_i=\frac18\mu_iT_{i+1}=\frac1{8q}\Gamma_{i+1}$.
* $k=j$. $(\mathcal E_{j-1}^-)'$: $t\ge\sigma_{j-1}$, so $\Delta_{j-1}^-(t)\ge\frac12\mu_{j-1}\theta_{j-1}=\frac\Gamma{16q}$. $(\mathcal E_j^+)'$: $t\le\sigma_j$, so $\Delta_j^+(t)\ge\frac12\mu_j\theta_j\ge\frac\Gamma{16q}$. So $B\le e^{-c_6K\Gamma+2\epsilon_1\Gamma}$.
* $k=j+1$ near. $(\mathcal E_{j+1}^+)'$: $\Delta_{j+1}^+(t)\ge\mu_{j+1}|I_{j+1}|\ge\frac34\Gamma$. $(\mathcal E_j^-)'$: if $\sigma_j-t\le\frac14\theta_j$, then $t-\sigma_j^-\ge\frac14\theta_j$ and $\Delta_j^-(t)\ge\frac14\mu_j\theta_j\ge\frac\Gamma{32q}$. If $\sigma_j-t>\frac14\theta_j$, then by (I.6)
$\beta_{j+1}(t)/\beta\le\exp(-\frac{3c}{32}\mu_j\theta_j)=\exp(-\frac{3c}{256q}\Gamma_{j+1})\le e^{-\delta_2\Gamma}$.
* $k=j-1$ near. $(\mathcal E_{j-2}^-)'$ (if $j-2\ge k_0$): $\Delta_{j-2}^-(t)\ge\frac12\mu_{j-1}|I_{j-1}|=\frac38\Gamma_{j-1}$. $(\mathcal E_{j-1}^+)'$: if $t-\sigma_{j-1}\le\frac14\theta_{j-1}$, then $\Delta_{j-1}^+(t)\ge\frac14\mu_{j-1}\theta_{j-1}=\frac\Gamma{32q}$; otherwise $\beta_{j-1}(t)/\beta\le\exp(-\frac{3c}{32}\mu_{j-1}\theta_{j-1})=\exp(-\frac{3c}{256q}\Gamma)\le e^{-\delta_2\Gamma}$ by (I.6).

This proves (I.14) with, e.g., $c_6=2^{-12}q^{-4}$. If $K$ is so large that $c_5K\ge\delta_2$ and $c_6K\ge\delta_2$, then (I.12)–(I.14) and $\|\hat v_k\|\le3$ give
$$\|f(z)\|\le CK^{1/2}e^{(4\epsilon_1-\delta_2)\Gamma}\beta,\qquad\|e(z)\|\le CK^{1/2}e^{4\epsilon_1\Gamma}\beta . \tag{I.15}$$

**The functional.** We claim $\beta\sum_k\frac{|p_k(z)|}{|\beta_k(z)|}\le CK^{1/2}\exp\bigl((\frac{C_2}K+4\epsilon_1)\Gamma\bigr)$. Far $k$: (I.12). $k=j$: $|p_j|\le4e^{2\epsilon_1\Gamma}$ and $\beta/|\beta_j(z)|\le e^{\epsilon_1\Gamma}$. Near $k=j+1$: by (I.8) $\beta/|\beta_{j+1}(z)|\le e^{4\Delta_j(t)+2\epsilon_1\Gamma}$, and $|p_{j+1}|\le|\mathcal E_j^0|+|\mathcal E_{j+1}^0|\le B_j^0(t)+B_{j+1}^0(t)$,
where $\Delta_{j+1}(t)\ge\mu_{j+1}(\sigma_j-t)\ge\frac{\Delta_j(t)}{1+C_\Lambda}$; so $4\Delta_j-\frac K{2\Gamma_i}\Delta_i^2\le4\Delta_j-\frac{K\Delta_j^2}{4\Gamma(1+C_\Lambda)^2}\le\frac{16(1+C_\Lambda)^2}K\Gamma$ for $i=j,j+1$. Near $k=j-1$: $\beta/|\beta_{j-1}(z)|\le e^{4\Delta_{j-1}(t)+2\epsilon_1\Gamma}$ and
$|p_{j-1}|\le B_{j-1}^0(t)+B_{j-2}^0(t)$ (the second only if $j-2\ge k_0$), where $\Delta_{j-2}(t)\ge\frac12\int_{\sigma_{j-1}}^t\mu_*\ge\frac{\Delta_{j-1}(t)}{2(1+C_\Lambda)}$; so the same computation works. This proves the claim with $C_2=64(1+C_\Lambda)^2$.

**The normalizing factor.** $\sum_{k=k_0}^np_k=1-\mathcal E_n^0\to1$ uniformly on $\Omega_j$ by Lemma N1(a), since for $n>j$ $\Delta_n(t)\ge\frac34(n-j)\Gamma_n$. So $1-\mathcal M=\sum_kp_k(1-\chi_k)$ and, for $k>k_0$, $1-\chi_k=(1-\mathcal E_{k-1}^-)+\mathcal E_{k-1}^-\mathcal E_k^+$; $1-\chi_{k_0}=\mathcal E_{k_0}^+$. We claim
$$|p_k(1-\chi_k)|\le C\exp\bigl(-(c_7K-8\epsilon_1)\Gamma_{k-1}\bigr)\qquad(k\ge k_0,\ z\in\Omega). \tag{I.16}$$
*First part*, $p_k(1-\mathcal E_{k-1}^-)$, $k>k_0$. If $t\ge\sigma_{k-1}-\frac14\theta_{k-1}$, then $t\ge\sigma_{k-1}^-+\frac14\theta_{k-1}$, so $\Delta_{k-1}^-(t)\ge\frac14\mu_{k-1}\theta_{k-1}$ and $|1-\mathcal E_{k-1}^-|\le B_{k-1}^-(t)$ is small. If $t<\sigma_{k-1}-\frac14\theta_{k-1}$, then $\Delta_{k-1}(t)\ge\frac14\mu_{k-1}\theta_{k-1}$ and
$\Delta_k(t)\ge\mu_k|I_k|$, so $|p_k|\le B_{k-1}^0(t)+B_k^0(t)$ is small. *Second part*, $p_k\mathcal E_{k-1}^-\mathcal E_k^+$ (without $\mathcal E_{k-1}^-$ for $k=k_0$). If $t\le\sigma_k+\frac14\theta_k$, then $\Delta_k^+(t)\ge\frac14\mu_k\theta_k$ and $|\mathcal E_k^+|\le B_k^+(t)$ is small. If $t>\sigma_k+\frac14\theta_k$, then $\Delta_k(t)\ge\frac14\mu_k\theta_k$,
$\Delta_{k-1}(t)\ge\frac12\mu_k|I_k|$ and $|p_k|=|(1-\mathcal E_k^0)-(1-\mathcal E_{k-1}^0)|\le B_k^0(t)+B_{k-1}^0(t)$ is small. The remaining factors are bounded by Lemma N1(b). This is (I.16), e.g. with $c_7=2^{-12}q^{-4}$. If $8\epsilon_1\le\frac12c_7K$, then by (T3) $|1-\mathcal M|\le C\sum_{k\ge k_0}e^{-\frac12c_7Kk}\le\frac12$ on $\Omega$ for $k_0$ large.

**Conclusion.** On $\Omega_j$, $\|R(z)\|\le\|f(z)\|\,\|\psi(z)\|\le CK\exp\bigl(-(\delta_2-\frac{C_2}K-8\epsilon_1)\Gamma_j\bigr)$. *Choice of the constants:* first $K$, depending only on $c$, so large that all lower bounds on $K$ above hold and $\frac{C_2}K\le\frac{\delta_2}4$; then $\epsilon$, depending only on $c$ and $K$, so small that $\epsilon\le\min(\frac1{20},\frac1{10C_1})$, (I.11), $8\epsilon_1\le\frac12c_7K$ and
$8\epsilon_1\le\frac{\delta_2}4$. Put $\delta=\frac{\delta_2}8$. Then for $k_0$ large $\|R(z)\|\le CKe^{-\frac{\delta_2}2\Gamma_j}\le e^{-2\delta\Gamma_j}$ on $\Omega_j$, for all $j\ge k_0$.
Let $t_0=\frac14T_{k_0}$, $t\in I_j$, $t>-t_0$. The disc $|z-t|\le\frac\epsilon qT_j$ is contained in $\Omega_{j-1}\cup\Omega_j\cup\Omega_{j+1}$ (for $j=k_0$ in $\Omega_{k_0}\cup\Omega_{k_0+1}$, as $-t_0-\epsilon T_{k_0}>\sigma_{k_0-1}$), because its height is at most $\epsilon T_{j+1}$ and its radius is less than $|I_{j\pm1}|$. There $\|R\|\le e^{-2\delta\Gamma_{j-1}}\le e^{-\delta\Gamma_j}$ (resp. with
$\Gamma_{k_0}$), since $\Gamma_{j-1}\ge\Gamma_j/q\ge\frac12\Gamma_j$. Cauchy's estimate gives (N2) with $\epsilon/q$ in place of $\epsilon$.
(N3): for $j\ge k_0+2$, $t\in I_j$, $\beta_j(t)\le\beta_j(\sigma_{j-1})=\exp(-\int_0^{\sigma_{j-1}}\rho_*)\le\exp(-\frac12\int_{\sigma_{k_0}}^{\sigma_{j-1}}\mu_*)=\exp(-\frac38\sum_{i=k_0+1}^{j-1}\Gamma_i)$. With (I.15) and $4\epsilon_1\Gamma_j\le\frac18\Gamma_{j-1}$, $\|e(z)\|\le CK^{1/2}\exp(-\frac14\sum_{i=k_0+1}^{j-1}\Gamma_i)$ on $\Omega_j$. By (T3) the sum is $\ge j^2/4$ for large $j$. Cauchy's
estimate with radius $\frac\epsilon qT_j$, $T_j^{-1}\le\mu_j=q^j$, shows $e^{(m)}(t)\to0$ for every $m$. This proves Proposition N. $\square$

## I.6 Proof of Theorem 5

**(a), linear part.** Let $\sum_l1/\lambda_l<\infty$ and $\gamma\in(0,\frac14]$. Put $c=\frac\gamma2$, take $\delta,\epsilon$ from Proposition N, then $(T_k)$ from Lemma I2 with $\frac\delta2$ in place of $\delta$, then $k_0$ large and $e,R$ from Proposition N. For $t\in[\sigma_{j-1},\sigma_j]\cap(-t_0,t_*)$, by (N2), $T_j^{-1}=\mu_j/\Gamma_j$ and Lemma I1(c),
$$\|R^{(m)}(t)\|\le e^{-\frac\delta2\Gamma_j}\,\epsilon^{-m}\,m!\Bigl(\frac{\mu_j}{\Gamma_j}\Bigr)^me^{-\frac\delta2\Gamma_j}\le e^{-\frac\delta2\Gamma_j}\Bigl(\frac{2e}\epsilon\Bigr)^mM_m .$$
So all derivatives of $R$ tend to $0$ as $t\uparrow t_*$; put $R=0$ on $[t_*,\infty)$. Then $R\in C^\infty((-t_0,\infty);\mathcal L(H_0))$ (a function that is $C^\infty$ on both sides of $t_*$ and all of whose one-sided derivatives at $t_*$ vanish), $\|R^{(m)}\|\le e^{-\frac\delta2\Gamma_{k_0}}C^mM_m$. Let $\zeta\in C\{M\}$ be scalar, $0\le\zeta\le1$, $\zeta=0$ for
$t\le-\frac23t_0$, $\zeta=1$ for $t\ge-\frac13t_0$ (Lemma I3(c)) and $P=cS+\zeta R$ on $\mathbb R$. By Lemma I3(a) $P\in C\{M\}$; $P$ is constant outside $[-t_0,t_*]$, and $\sup\|P\|\le c+e^{-\frac\delta2\Gamma_{k_0}}\le\gamma$ for $k_0$ large. Extend $e$ by $0$ to $[t_*,\infty)$. By (N1), (N3) $e\in C^\infty([0,\infty);H_0)$, bounded with all derivatives, $e\ne0$ exactly on $[0,t_*)$, and
$(Ae)'=-(I-P)e$ on $[0,\infty)$.

**(a), nonlinear part.** Repeat §3.9 with $C\{M\}$ in place of the Gevrey class: $\beta(x)=h(4-x)$ with $h$ from Lemma I3(c), $\kappa=3$; (3.6), the bound for $\Psi$ and the bound for $D^lG$ hold with $M_l$ in place of $(l!)^s$, by Lemma I3(b) in place of Lemma B and Lemma I3(a) in place of $\binom lj(j!(l-j)!)^s\le(l!)^s$. (In the proof of (3.6) the term
$lK^lM_{l-1}$ is at most $K^lM_l\,l/\lambda_l\le K^lM_l/\lambda_1$.) Everything else is unchanged.

**(b).** (i)$\Rightarrow$(ii): item (E) of the sheet N181, "Our progress" (Corollary B$_M$ of the paper; verified by a hostile audit and a blind reconstruction): for $M_0=1$, $(M_l/l!)$ log-convex, $\sum M_{l-1}/M_l=\infty$, BU holds for bounded weak solutions if $G$ satisfies (1.2) and $\|D^lG(z)\|\le C_GM_l\rho^{-l}$ $(l\ge2)$ on closed balls containing the values of
each solution. With $\rho=1/C$, $C_G=C$ this is implied by the bounds in (ii). (ii)$\Rightarrow$(i): if (i) fails, (a) with $\gamma=\frac14$ gives $A$ and $G$ for which (ii) fails. $\square$

*Remarks.* 1. The condition on $M$ is the one under which $C\{M\}$ is known to be stable under composition; the equivalence concerns this natural class of sequences only. For general log-convex $M$ both directions are open (for the positive one see the sequence $M^\sharp$ of the sheet).
2. The example of Theorem 5(a) is real-analytic in $t$ except at the single time $t_*$ (and in the harmless cut-off $\zeta$ at negative times), and $P(t)-cS$ has rank one.
3. The same proof gives the sharp class for Corollary 4 (Lions–Malgrange forms): forms in every non-quasi-analytic class $C\{M\}$ as above.

## I.7 Proof of Theorem 9

We may work in complex spaces (complexify if necessary).

**(ii)$\Rightarrow$(iii).** Let $V\subset H$, $a(t;\cdot,\cdot)$ as in (iii); replacing $u$ by $e^{-\lambda t}u$ we may take $\lambda=0$. Let $\mathcal A$ be the bounded, self-adjoint, positive, injective operator on $V$ with $\langle\mathcal Av,\psi\rangle_V=\langle v,\psi\rangle_H$, and $\mathcal B(t)\in\mathcal L(V)$ with $\langle\mathcal B(t)v,\psi\rangle_V=a(t;v,\psi)$. For $u$ with (1.1)–(1.4) of
Lions–Malgrange, $\frac{d}{dt}\langle\mathcal Au,\psi\rangle_V=\langle u',\psi\rangle_H=-a(t;u,\psi)$ for $\psi\in V$; so $\mathcal Au\in H^1(0,T;V)$, $(\mathcal Au)'=-\mathcal B(t)u$, $(\mathcal Au)(T)=0$, and (ii) in the space $V$ gives $u=0$.
**(iii)$\Rightarrow$(i)** and **(ii)$\Rightarrow$(i).** If $C\{M\}$ is not quasi-analytic, take $A,P,e$ from Theorem 5(a); $\mathcal B=I-P$ on $[0,t_*]$ violates (ii), and the forms of Corollary 4, built from this $P$, violate (iii) (see Part IV.1 for the check of (1.1)–(1.4)).

**(i)$\Rightarrow$(ii).** Let $e$ be as in (ii). Extend $e$ by $0$ to $(T,\infty)$; then $Ae\in H^1(0,\infty)$ and $(Ae)'=-\mathcal B(t)e$ on $(0,\infty)$, where $\mathcal Be:=0$ for $t>T$. Let $C\ge1$ be the constant in (ii).

*Step 1 (energy estimate; compare Nazarov–Zumbrun, Corollary 2.2).* Let $v,f\in L^2(\tau,\infty)$ vanish for $t>T$, $Av\in H^1$, $(Av)'=-\mathcal B(t)v+f$ on $(\tau,\infty)$. Then for $\tau\le t'<t$
$$\|v\|_{L^2(t,\infty)}\le\frac1\alpha\Bigl(\frac{\|Av\|_{L^2(t',t)}}{t-t'}+\|f\|_{L^2(t',\infty)}\Bigr). \tag{I.17}$$
Indeed $\frac{d}{dt}\langle Av,v\rangle=2\operatorname{Re}\langle(Av)',v\rangle\le-\alpha|v|^2+\frac1\alpha|f|^2$. Put $X(s)=\int_s^\infty|v|^2$, $Y=X-\alpha^{-2}\|f\|^2_{L^2(t',\infty)}$. Integrating over $(s,\infty)$, $\alpha Y(s)\le\langle Av,v\rangle(s)\le|Av(s)||v(s)|$ for a.e. $s\ge t'$. If $Y(t)\le0$ we are done. Otherwise $Y\ge Y(t)>0$ on $[t',t]$ and
$\alpha^2Y^2\le|Av|^2(-Y')$, i.e. $(1/Y)'\ge\alpha^2|Av|^{-2}$; so $\frac1{Y(t)}\ge\alpha^2\int_{t'}^t|Av|^{-2}\ge\alpha^2(t-t')^2/\int_{t'}^t|Av|^2$, which is (I.17).

*Step 2 (smoothness).* For $0<h<1$ let $v=\Delta_he=\frac{e(\cdot+h)-e}h$. Then $(Av)'=-\mathcal B(t)v-(\Delta_h\mathcal B)(t)\,e(t+h)$ (the last product is $0$ if $t+h>T$), and $\|Av\|_{L^2(t',\infty)}=\|\Delta_h(Ae)\|\le\|(Ae)'\|_{L^2(t',\infty)}$. By (I.17) $\Delta_he$ is bounded in $L^2(t,\infty)$, uniformly in $h$, for every $t>0$; so $e\in H^1_{loc}((0,\infty))$. Put $e_l=e^{(l)}$. By
induction all $e_l$ are in $L^2_{loc}((0,\infty);H)$, vanish for $t>T$, and
$$(Ae_l)'=-\mathcal B(t)e_l+f_l,\qquad f_l=-\sum_{j=1}^l\binom lj\mathcal B^{(j)}e_{l-j},\qquad Ae_l=(Ae_{l-1})'=-\mathcal B(t)e_{l-1}+f_{l-1}\ \ (l\ge1,\ f_0=0):$$
if this holds up to $l$ and $e_0,\dots,e_{l-1}\in H^1_{loc}$, the argument with $\Delta_he_l$ and the right side $-(\Delta_h\mathcal B)e_l(\cdot+h)+\Delta_hf_l$, bounded in $L^2_{loc}$, gives $e_l\in H^1_{loc}$. So $e\in C^\infty((0,\infty);H)$.

*Step 3 (bounds).* For $0<\delta\le1$ let $\|\cdot\|_\delta$ be the norm of $L^2((\delta,\infty);H)$ and $\|e\|_0$ that of $L^2(0,\infty)$. We claim that with some $B\ge1$ (depending on $C,\alpha,\lambda_1$)
$$\|e_l\|_\delta\le(B/\delta)^lM_l\,\|e\|_0\qquad(l\ge0,\ 0<\delta\le1). \tag{I.18}$$
$l=0$ is trivial. Suppose (I.18) holds for all indices $<l$. By Lemma I3(a), for $B\ge2C$, $\|f_l\|_\delta\le\sum_{j=1}^l\binom ljC^{j+1}M_j(B/\delta)^{l-j}M_{l-j}\|e\|_0\le\frac{2C^2}B(B/\delta)^lM_l\|e\|_0$, and likewise $\|f_{l-1}\|_\delta\le\frac{2C^2}B(B/\delta)^{l-1}M_{l-1}\|e\|_0$ (only $e_0,\dots,e_{l-1}$ occur). Apply (I.17) to $v=e_l$,
$t=\delta$, $t'=\delta':=\frac l{l+1}\delta$, so that $t-t'=\frac\delta{l+1}$ and $(\delta/\delta')^l\le3$. As $\|Ae_l\|_{\delta'}\le C\|e_{l-1}\|_{\delta'}+\|f_{l-1}\|_{\delta'}\le2C^2(B/\delta')^{l-1}M_{l-1}\|e\|_0$ for $B\ge2$,
$$\|e_l\|_\delta\le\frac1\alpha\Bigl(\frac{l+1}\delta\,2C^2(B/\delta')^{l-1}M_{l-1}+\frac{2C^2}B(B/\delta')^lM_l\Bigr)\|e\|_0\le\frac{6C^2}{\alpha B}\Bigl(\frac{l+1}{\lambda_l}+1\Bigr)(B/\delta)^lM_l\|e\|_0 ,$$
and $\frac{l+1}{\lambda_l}\le\frac{2l}{l\lambda_1}=\frac2{\lambda_1}$. So (I.18) holds for $l$ if $B\ge\frac{6C^2}\alpha(\frac2{\lambda_1}+1)$.

*Step 4 (quasi-analyticity).* Let $\delta\in(0,1]$, $\phi\in H$ and $\rho\in L^2(\mathbb R)$ with support in $[0,1]$, and let $F(t)=\int_0^1\rho(\vartheta)\langle e(t+\vartheta),\phi\rangle d\vartheta$ for $t\ge\delta$. By (I.18) $|F^{(l)}(t)|\le\|\rho\|_{L^2}|\phi|\,\|e_l\|_\delta\le C_\delta^{l+1}M_l$, and $F(t)=0$ for $t>T$. The function
$\tilde F(x)=F(\delta+e^x)$, $x\in\mathbb R$, vanishes for $e^x>T$; where $e^x\le T$ all derivatives of the inner function are at most $T$. So by Lemma I3(b) $|\tilde F^{(l)}|\le\tilde C^{l+1}M_l$ on $\mathbb R$. $\tilde F$ vanishes on a half-line, and $C\{M\}$ is quasi-analytic; so $\tilde F\equiv0$ (Denjoy–Carleman theorem on $\mathbb R$, e.g. Rudin, *Real and Complex Analysis*,
Theorem 19.11). Hence $F=0$ on $(\delta,\infty)$ for all $\rho,\phi$, and $e=0$ on $(\delta,\infty)$. $\delta\in(0,1]$ is arbitrary. $\square$

*Remarks.* 1. For analytic $\mathcal B$ ($M_l=l!$) this is classical (analyticity in time of solutions of parabolic equations with analytic coefficients). For quasi-analytic classes compare Y. Kannai, R. C. Raimondo, J. Anal. Math. 119 (2013), 115–145 (parabolic differential equations; only the abstract was seen). 2. In Step 3 log-convexity of $(M_l/l!)$ is used twice: $\binom ljM_jM_{l-j}\le M_l$ and $\lambda_l\ge l\lambda_1$.

## I.8 Numerical check of Proposition N

`code_A/check_analytic.py` evaluates $e,f,\psi,\mathcal M,R$ from their definitions in 60-digit arithmetic. Run with $c=\frac18$, $d_k=25,26$, $\Gamma_k\approx12800(1+\frac k{200})$, $K=3000$, $\epsilon=\frac1{8000}$, nine blocks, evaluated on five of them; 8 real parts per block (both ends, all critical points of the windows, the centre) and $|s|\in\{0,\frac12\epsilon T_j,\epsilon T_j\}$. Result:
$\log\|R(z)\|\le-0.00157\,\Gamma_j$ at all points (about $e^{-20}$); the finite-difference residual of $(Ae)'+(I-cS)e=f$ is $10^{-38}$; $\langle e,\psi\rangle=1$. With $\epsilon=\frac3{10000}$ the bound fails at the end points $\sigma_j$, as it must if $K\epsilon$ is not small. This tests the design (three families of steps with centres $\sigma_k^-,\sigma_k,\sigma_k^+$), not the constants of the proof.

---

# Part II. Which operators $A$?

## II.1 Proof of Theorem 6(a): few eigenvalues per octave

Let $\gamma\in[0,1)$, $L=\frac8{1-\gamma}$ $(\ge8)$. We work in the complexification of $H$; $P_*$ denotes any bounded operator with $\|P_*\|\le\gamma$. $C_\gamma$ denotes constants that depend only on $\gamma$.

**Lemma 6.1 (a good vertical line).** Let $\Lambda>0$, $\Pi_0=\mathbb 1_{[1/(L\Lambda),L/\Lambda]}(A)$, $N=\dim\operatorname{Ran}\Pi_0<\infty$ and $\|P_*\|\le\gamma$. Then there is $x\in[1,2]$ such that for all real $y$ the operator
$I-\Lambda(x+\mathrm iy)A-P_*$ is invertible and its inverse has norm at most $C_0(N):=e^{C_\gamma(N+1)}$.

*Proof.* Let $\xi=x+\mathrm iy$, $\frac12<x<\frac52$, $M(\xi)=I-\Lambda\xi A-P_*$, $\Pi_1=I-\Pi_0$, and let $M_{ab}=\Pi_aM\Pi_b$. $A$ commutes with $\Pi_0,\Pi_1$, so $M_{01}=-\Pi_0P_*\Pi_1$, $M_{10}=-\Pi_1P_*\Pi_0$.
*The block $M_{11}$.* On $\operatorname{Ran}\Pi_1$ let $J=1$ on $\{a<\frac1{L\Lambda}\}$ and $J=-1$ on $\{a>\frac L\Lambda\}$ (spectral calculus of $A$). For $a<\frac1{L\Lambda}$, $\operatorname{Re}(1-\Lambda\xi a)\ge1-\frac5{2L}$; for $a>\frac L\Lambda$, $\operatorname{Re}(\Lambda\xi a-1)\ge\frac L2-1\ge1$. As $\frac5{2L}=\frac5{16}(1-\gamma)$,
$\operatorname{Re}\langle JM_{11}w,w\rangle\ge(1-\frac5{16}(1-\gamma)-\gamma)|w|^2\ge\frac{1-\gamma}2|w|^2$. So $M_{11}$ is invertible on $\operatorname{Ran}\Pi_1$, $\|M_{11}^{-1}\|\le\kappa_1:=\frac2{1-\gamma}$. If $N=0$ we are done.
*Schur complement.* On $\operatorname{Ran}\Pi_0$ let $\mathcal S(\xi)=M_{00}-M_{01}M_{11}^{-1}M_{10}=-\xi B+E(\xi)$, where $B=\Lambda A|_{\operatorname{Ran}\Pi_0}$, $\frac1L\le B\le L$, and $E(\xi)=\Pi_0-\Pi_0P_*\Pi_0-M_{01}M_{11}(\xi)^{-1}M_{10}$ is holomorphic in the strip, $\|E\|\le2+\kappa_1$. $M(\xi)$ is invertible if and only if $\mathcal S(\xi)$ is, and
$\|M^{-1}\|\le\kappa_1+(1+\kappa_1\gamma)^2\|\mathcal S^{-1}\|$ (block inversion). Put $X=B^{-1}E$, $\|X\|\le\kappa_3:=L(2+\kappa_1)$ $(\ge32)$; then $\|\mathcal S^{-1}\|\le L\|(\xi-X(\xi))^{-1}\|$. If $|\xi|\ge2\kappa_3$, then $\|(\xi-X)^{-1}\|\le\frac1{\kappa_3}$. If $|\xi|\le2\kappa_3$, then
$\|(\xi-X)^{-1}\|\le\frac{\|\xi-X\|^{N-1}}{|\det(\xi-X)|}\le\frac{(3\kappa_3)^N}{|h(\xi)|}$ with $h(\xi)=\det(\xi-X(\xi))$. So it is enough to find $x\in[1,2]$ with
$$|h(x+\mathrm iy)|\ge e^{-C_\gamma N}\qquad(|y|\le2\kappa_3). \tag{II.3}$$
*Minimum modulus.* Let $\mathcal Q=(\frac12,\frac52)\times(-4\kappa_3,4\kappa_3)$, $\xi_0=\frac32+2\kappa_3\mathrm i$. $h$ is holomorphic in $\mathcal Q$, $|h|\le\|\xi-X\|^N\le K_1:=(6\kappa_3)^N$, and $|h(\xi_0)|\ge1$ because all singular values of $\xi_0-X(\xi_0)$ are at least $\kappa_3\ge1$. Let $\varphi$ be a conformal map of the unit disc onto $\mathcal Q$ with $\varphi(0)=\xi_0$; it depends only on
$\gamma$. Let $\mathcal K=[1,2]\times[-2\kappa_3,2\kappa_3]$ and $\varrho=\max\{|w|:\varphi(w)\in\mathcal K\}<1$, $\varrho'=\frac{1+\varrho}2$. Let $w_1,\dots,w_n$ be the zeros of $\tilde h=h\circ\varphi$ in $|w|\le\varrho'$, with multiplicities. Jensen's formula and $|\tilde h(0)|\ge1$ give $n\log\frac1{\varrho'}\le\log K_1$, so $n\le C_\gamma N$. Let
$\mathcal B(w)=\prod_i\frac{w-w_i}{1-\bar w_iw}$ and $g=\tilde h/\mathcal B$. By the maximum principle $|g|\le K_1$ in the unit disc; $g$ has no zeros in $|w|\le\varrho'$, and $|g(0)|\ge|\tilde h(0)|\ge1$. Harnack's inequality for the nonnegative harmonic function $\log K_1-\log|g|$ in $|w|<\varrho'$ gives $\log|g|\ge-C_\gamma\log K_1\ge-C_\gamma N$ on $|w|\le\varrho$. Let
$\xi=x+\mathrm iy=\varphi(w)\in\mathcal K$ and $\xi_i=\varphi(w_i)$. As $\varphi$ is Lipschitz on $|w|\le\varrho'$ with a constant depending on $\gamma$, $|\mathcal B(w)|\ge\prod_i\frac{|w-w_i|}2\ge\prod_ic_\gamma|\xi-\xi_i|\ge c_\gamma^n\prod_i|x-\operatorname{Re}\xi_i|$. Since $\int_1^2\log\frac1{|x-b|}dx\le\int_{-1/2}^{1/2}\log\frac1{|v|}dv<2$ for every real $b$,
there is $x\in[1,2]$ with $\sum_i\log\frac1{|x-\operatorname{Re}\xi_i|}\le2n$. For this $x$ (II.3) holds. $\square$

**Proposition 6.2 (continuous couplings).** Let $\liminf_kN_k<\infty$. Let $P:(t_0,t_*]\to\mathcal L(H)$ be norm-continuous, $\sup\|P\|\le\gamma$, $e\in L^2_{loc}((t_0,t_*];H)$, $Ae\in H^1_{loc}((t_0,t_*];H)$, $(Ae)'=-(I-P(t))e$ a.e., $(Ae)(t_*)=0$. Then $e=0$ a.e. on $(t_0,t_*)$.

*Proof.* Let $t_1$ be the infimum of all $\tau\in(t_0,t_*]$ with $e=0$ a.e. on $(\tau,t_*)$. Suppose $t_1>t_0$. $Ae$ is continuous, so $(Ae)(t_1)=0$. By assumption and Lemma 6.1, applied with $P_*=P(t_1)$ and $\Lambda=2^k$, there are $C_0<\infty$ and $\lambda_n\to\infty$ with
$\|(I-(\lambda_n+\mathrm i\eta)A-P_*)^{-1}\|\le C_0$ for all $\eta\in\mathbb R$. Choose $\tau\in(t_0,t_1)$ such that $\|P(t)-P_*\|\le\frac1{2C_0}$ on $[\tau,t_1]$, then $\tau<\tau_1<\tau_2<t_1$, and $\zeta\in C^\infty(\mathbb R)$ with $\zeta=0$ on $(-\infty,\tau]$, $\zeta=1$ on $[\tau_1,\infty)$.
Let $\lambda=\lambda_n$, $u=\zeta e^{\lambda t}e$ on $(\tau,t_1)$ and $u=0$ elsewhere. Then $u\in L^2(\mathbb R)$ and $Au\in H^1(\mathbb R)$, since $Ae\in H^1(\tau,t_1)$, $\zeta(\tau)=0$, $(Ae)(t_1)=0$; and
$$(Au)'=\lambda Au-(I-P_*)u+g,\qquad g=(P(t)-P_*)u+\zeta'e^{\lambda t}Ae .$$
Taking Fourier transforms, $[I-(\lambda-\mathrm i\eta)A-P_*]\hat u(\eta)=\hat g(\eta)$. Hence $\|u\|_{L^2}\le C_0\|g\|_{L^2}\le\frac12\|u\|_{L^2}+C_0\|\zeta'e^{\lambda t}Ae\|_{L^2}$, that is
$$\|u\|_{L^2}\le2C_0\|\zeta'e^{\lambda t}Ae\|_{L^2}. \tag{II.4}$$
So $e^{\lambda\tau_2}\|e\|_{L^2(\tau_2,t_1)}\le2C_0\|\zeta'\|_\infty\|A\|\,e^{\lambda\tau_1}\|e\|_{L^2(\tau,\tau_1)}$. Let $\lambda=\lambda_n\to\infty$: $e=0$ a.e. on $(\tau_2,t_1)$. This contradicts the definition of $t_1$. $\square$

**Proposition 6.3 (Lipschitz couplings).** Let $0<t_0<\infty$, let $P:[t_0,\infty)\to\mathcal L(H)$ be Lipschitz with constant $\mathcal L\ge1$, $\sup\|P\|\le\gamma$, and let $e\in L^2((t_0,\infty);H)$, $Ae\in H^1$, $(Ae)'=-(I-P(t))e$ a.e. on $(t_0,\infty)$, $e=0$ a.e. on $(t_*,\infty)$ but on no interval $(\tau,\infty)$ with $\tau<t_*$, where $t_*>t_0$. Then $\sum_{k\ge1}\frac1{C_0(N_k)}<\infty$ (with $\frac1{C_0(\infty)}:=0$).

*Proof.* *Idea: near $t_*$ the decay rate of $e$ must pass through every octave $[2^k,2^{k+1}]$, and by Lemma 6.1 the passage through the $k$-th octave takes at least the time $\approx1/C_0(N_k)$ that $P$ needs to change by $1/C_0(N_k)$.*
Let $E(t)=\bigl(\int_t^\infty|e|^2\bigr)^{1/2}$, $t\ge t_0$: continuous, nonincreasing, positive for $t<t_*$, zero for $t\ge t_*$. For $\mu>0$ choose a point $\hat t(\mu)\in[t_0,t_*)$ at which $e^{\mu t}E(t)$ attains its maximum over $[t_0,\infty)$. Then
$$E(t)\le e^{\mu(\hat t(\mu)-t)}E(\hat t(\mu))\qquad(t\ge t_0). \tag{II.5}$$
$\hat t(\mu)\le\hat t(\mu')$ for $\mu<\mu'$ (multiply the two inequalities (II.5) for $\mu$ at $t=\hat t(\mu')$ and for $\mu'$ at $t=\hat t(\mu)$), and $\hat t(\mu)\to t_*$ as $\mu\to\infty$, because $e^{\mu(t''-t)}E(t'')>E(t_0)$ for fixed $t<t''<t_*$ and large $\mu$. Put
$$\tau_k=\min\Bigl(\frac1{2\mathcal LC_0(N_k)},\ t_*-t_0\Bigr),\qquad\hat t_-=\hat t(2^{k-1}),\quad\hat t_+=\hat t(2^{k+2}).$$
*Claim: for all sufficiently large $k$ with $C_0(N_k)\le2^{k/2}$ we have $\hat t_+-\hat t_-\ge\frac14\tau_k$.*
Suppose not. Let $w_-=\hat t_--\frac14\tau_k$, $w_+=\hat t_++\frac14\tau_k$. For large $k$, $w_-\ge t_0$ (as $\hat t_-\to t_*$ and $\frac14\tau_k\le\frac14(t_*-t_0)$), and $w_+-w_-<\tau_k$. Put $P_*=P(\hat t_-)$; then $\|P(t)-P_*\|\le\mathcal L\tau_k\le\frac1{2C_0(N_k)}$ on $[w_-,w_+]$. Take $x$ from Lemma 6.1 for $\Lambda=2^k$, $P_*$, and
$\lambda=2^kx\in[2^k,2^{k+1}]$. Let $\eta=2^{-7}\tau_k$ and let $\zeta\in C^\infty(\mathbb R)$, $0\le\zeta\le1$, $\zeta=0$ outside $(w_-,w_+)$, $\zeta=1$ on $[w_-+\eta,w_+-\eta]$, $|\zeta'|\le\frac2\eta$. With $u=\zeta e^{\lambda t}e$ we get (II.4) with $C_0=C_0(N_k)$, as before.
Let $\hat t=\hat t(\lambda)\in[\hat t_-,\hat t_+]$ and $\mathfrak M=e^{\lambda\hat t}E(\hat t)>0$. *Left side of (II.4):* $\zeta=1$ on $[\hat t,\hat t+\eta]$, and by (II.5) $E(\hat t+\eta)\le e^{-\lambda\eta}E(\hat t)$; for large $k$, $\lambda\eta\ge2^{k-7}\tau_k\ge1$, so $\|u\|^2\ge e^{2\lambda\hat t}(E(\hat t)^2-E(\hat t+\eta)^2)\ge\frac12\mathfrak M^2$.
*Right side:* $\|\zeta'e^{\lambda t}Ae\|_{L^2}\le\frac{2\|A\|}\eta\bigl(e^{\lambda(w_-+\eta)}E(w_-)+e^{\lambda w_+}E(w_+-\eta)\bigr)$. By (II.5) for $\mu=2^{k-1}$ and for $\mu=\lambda$,
$$e^{\lambda w_-}E(w_-)\le e^{\lambda w_-+2^{k-1}(\hat t_--w_-)}E(\hat t_-)\le e^{\lambda w_-+2^{k-1}(\hat t_--w_-)+\lambda(\hat t-\hat t_-)}E(\hat t)=\mathfrak M\,e^{-(\lambda-2^{k-1})(\hat t_--w_-)}\le\mathfrak M\,e^{-2^{k-3}\tau_k},$$
and in the same way, with $\mu=2^{k+2}$, $e^{\lambda(w_+-\eta)}E(w_+-\eta)\le\mathfrak M\,e^{-(2^{k+2}-\lambda)(w_+-\eta-\hat t_+)}\le\mathfrak M\,e^{-2^{k+1}\tau_k/8}\le\mathfrak M\,e^{-2^{k-3}\tau_k}$. Since $\lambda\eta\le2^{k-6}\tau_k$, the right side is at most $\frac{4\|A\|}\eta\mathfrak M\,e^{-2^{k-4}\tau_k}$. So (II.4) gives
$$e^{2^{k-4}\tau_k}\le2^{12}\|A\|\,C_0(N_k)\,\tau_k^{-1} .$$
But $C_0(N_k)\le2^{k/2}$ and $\tau_k\ge\min(\frac{2^{-k/2}}{2\mathcal L},t_*-t_0)$, so for large $k$ the left side is at least $e^{c2^{k/2}}$ with $c>0$ and the right side at most $C2^k$: a contradiction. This proves the claim.
Summing the claim over the $k$ concerned, $\sum\frac{\tau_k}4\le\sum_{k}\bigl(\hat t(2^{k+2})-\hat t(2^{k-1})\bigr)\le3(t_*-t_0)$. For the other $k$, $\frac1{C_0(N_k)}<2^{-k/2}$. Hence $\sum_k\tau_k<\infty$, and therefore $\sum_k\frac1{C_0(N_k)}<\infty$. $\square$

**Proof of Theorem 6(a).** Let $x_1,x_2\in L^\infty$ be solutions that agree on $[t',\infty)$ and suppose $x_1\ne x_2$. By Theorem 1.3 of Nazarov–Zumbrun (for $\gamma\le\frac14$; for $\gamma<1$ by their Remark 1.2) both are $C^\infty$ on $(0,\infty)$, with derivatives bounded on $[t_0,\infty)$ for every $t_0>0$. $e=x_1-x_2$ solves $(Ae)'=-(I-P(t))e$ with
$P(t)=\int_0^1DG(x_2(t)+\vartheta e(t))d\vartheta$, $\|P\|\le\gamma$, and $P$ is Lipschitz on $[t_0,\infty)$ because $D^2G$ is bounded. Let $t_*>0$ be the infimum of all $\tau>0$ with $e=0$ on $(\tau,\infty)$ and $t_0\in(0,t_*)$. Proposition 6.3 gives $\sum_ke^{-C_\gamma(N_k+1)}<\infty$. So BU holds if this series diverges, i.e. if $\sum_ke^{-C_\gamma N_k}=\infty$. $\square$

*Remarks.* 1. If $\liminf N_k<\infty$, only continuity of $P$ is used (Proposition 6.2), so BU holds for $G\in C^1$, $\sup\|DG\|\le\gamma<1$, and continuous solutions. This is in contrast to Lipschitz $G$: by the first counterexample of this project (`targets/backward-uniqueness`), for $A=\operatorname{diag}(q^{-n})$ with $q>1$ close to $1$ BU fails for some $G$ with small Lipschitz constant.
2. The scheme of Proposition 6.2 (resolvent bounds on a sequence of vertical lines, Fourier or Laplace transform, freezing of a continuous coefficient) is classical: Yu. I. Lyubič 1960, S. Agmon–L. Nirenberg 1963, A. Friedman, Arch. Rational Mech. Anal. 17 (1964), 353–357, for $u'=\mathcal A(t)u$ with non-self-adjoint $\mathcal A(t)$ continuous in $t$. What is added here is
the uniform bound of Lemma 6.1 in terms of the local multiplicity only, and Proposition 6.3.

## II.2 Proof of Theorem 6(b): gaps larger than the coupling

Let $g_*=\inf_n\frac{\beta_n-\alpha_n}{\beta_n+\alpha_n}-\gamma>0$, $\lambda_n=\frac2{\alpha_n+\beta_n}$, $J=J_n=\mathbb 1_{(-\infty,\alpha_n]}(A)-\mathbb 1_{[\beta_n,\infty)}(A)$. As $\sigma(A)\cap(\alpha_n,\beta_n)=\emptyset$, $J^2=I$, and by the spectral theorem $J(I-\lambda_nA)\ge\frac{\beta_n-\alpha_n}{\beta_n+\alpha_n}I\ge(g_*+\gamma)I$; also $AJ\le\alpha_nI$.
Let $x_1,x_2$ be bounded weak solutions that agree for large $t$, $e=x_1-x_2$, $F=G(x_1)-G(x_2)$, $|F|\le\gamma|e|$, $(Ae)'=-e+F$. Suppose $e\ne0$ on a set of positive measure and let $t_*\in(0,\infty)$ be the infimum of all $\tau$ with $e=0$ a.e. on $(\tau,\infty)$.
Put $\lambda=\lambda_n$, $w=e^{\lambda t}e$. Then $(Aw)'=-(I-\lambda A)w+e^{\lambda t}F$. $AJ$ is bounded and self-adjoint and $AJw=J(Aw)\in H^1_{loc}$, so $\langle AJw,w\rangle$ is locally absolutely continuous with derivative $2\langle(AJw)',w\rangle$ (Nazarov–Zumbrun, Lemma 2.3), and
$$\tfrac{d}{dt}\langle AJw,w\rangle=2\langle J(Aw)',w\rangle=-2\langle J(I-\lambda A)w,w\rangle+2\langle e^{\lambda t}F,Jw\rangle\le-2g_*|w|^2 .$$
Integrating from $t$ to $t_*$, $\alpha_n|w(t)|^2\ge\langle AJw,w\rangle(t)\ge2g_*\phi(t)$, $\phi(t):=\int_t^{t_*}|w|^2$, for a.e. $t<t_*$. As $-\phi'=|w|^2\ge\frac{2g_*}{\alpha_n}\phi$ a.e., $\phi(t_1)\ge e^{\frac{2g_*}{\alpha_n}(t_2-t_1)}\phi(t_2)$ for $0<t_1<t_2<t_*$. Hence, with $\lambda_n\le\frac1{\alpha_n}$,
$$\int_{t_1}^{t_*}|e|^2\ \ge\ e^{-2\lambda_n(t_*-t_2)+\frac{2g_*}{\alpha_n}(t_2-t_1)}\int_{t_2}^{t_*}|e|^2\ \ge\ e^{\frac2{\alpha_n}[g_*(t_2-t_1)-(t_*-t_2)]}\int_{t_2}^{t_*}|e|^2 .$$
Fix $t_1$ and take $t_2<t_*$ so close to $t_*$ that $[\dots]>0$. The last integral is positive, and $\alpha_n\to0$ gives a contradiction. $\square$

*Remark.* If $\sigma(A)\cap(0,\eta)=\emptyset$ for some $\eta>0$ (for instance $A\le0$, or $A$ with closed range), then (b) applies with $\beta_n=\eta$, $\alpha_n\to0$, for every $\gamma<1$. This contains the cases known before. For $A=\operatorname{diag}(q^{-n})$ (b) gives BU for all $G$ with $\operatorname{Lip}(G)<\frac{q-1}{q+1}$.

## II.3 Proof of Theorem 7

We use the construction of the main text with three changes: the duration $T_k$ of a step is much longer than necessary, which makes the time derivatives cheap; the eigenvalues in a block are only approximately equal, which is corrected by a constant part of $P$; and $A$ need not have eigenvectors, which is corrected by a very small additional term.

**Parameters.** Let $h$ be as in Lemma A for $s'=2$ (fixed once and for all), $\Theta$, $\Lambda=\sup\|D\Theta\|\ge1$ as in §3.9. For $\gamma\in(0,\frac14]$ put $\gamma_1=\frac\gamma{4\Lambda}$, $c=\frac{\gamma_1}2$, $q=q_\gamma=1+\frac c8$, $\mu_k=q^k$, $W_k=(q^{-k-1},q^{-k}]$, $n_k=\dim\operatorname{Ran}\mathbb 1_{W_k}(A)\in\{0,1,\dots,\infty\}$. By assumption $n_k/\log k\to\infty$. Put
$$d_k=\min\bigl(k,\inf_{i\ge k}n_i\bigr),\qquad T_k=k^{-2},\qquad L_k=c\mu_kT_k .$$
$d_k$ is nondecreasing, $1\le d_k<\infty$ for large $k$, and $\frac{d_k}{\log k}\ge\min\bigl(\frac k{\log k},\inf_{i\ge k}\frac{n_i}{\log i}\bigr)\to\infty$. We always take $k_0$ so large that for $k\ge k_0-1$: $d_k\ge1$, $L_k\ge64k\ge64d_k$, $L_k\le L_{k+1}$, $q^{-1}T_k\le T_{k+1}\le T_k$, $8(k+1)^2\le\mu_k$.

**Step 1 (vectors).** Fix $k_{00}$ with $n_{k_{00}}\ge1$ and a unit vector $\phi_0\in\operatorname{Ran}\mathbb 1_{W_{k_{00}}}(A)$. Put $a_0=\langle A\phi_0,\phi_0\rangle$, $r_0=A\phi_0-a_0\phi_0\perp\phi_0$. As $W_{k_{00}}$ has length $q^{-k_{00}-1}(q-1)$ and $a_0\ge q^{-k_{00}-1}$, $|r_0|\le\frac c8a_0$.
Let $k_0>k_{00}$ and let $\varepsilon_k>0$ be given. For $k\ge k_0$ there are orthonormal $\phi_{k,1},\dots,\phi_{k,d_k}\in\operatorname{Ran}\mathbb 1_{W_k}(A)$ and $\alpha_{k,j}\in W_k$ with
$$A\phi_{k,j}=\alpha_{k,j}\phi_{k,j}+r_{k,j},\qquad|r_{k,j}|\le\varepsilon_k .$$
(Divide $W_k$ into finitely many intervals of length $\le\varepsilon_k$; the ranges of their spectral projections are orthogonal and their dimensions add up to $n_k\ge d_k$; choose $d_k$ orthonormal vectors, each in one of these ranges.) All vectors $\phi_0,\phi_{k,j}$ are orthonormal; $r_{k,j}\in\operatorname{Ran}\mathbb 1_{W_k}(A)$ is orthogonal to $\phi_0$, and $r_0$ is orthogonal to
$\operatorname{Ran}\mathbb 1_{W_k}(A)$ for $k\ge k_0$. Let $H_1$ be the closed span of the $\phi_{k,j}$, $k\ge k_0$, $\Pi_1$ the orthogonal projection onto $H_1$, $S\phi_{k,j}=\phi_{k,j+1}$ $(j<d_k)$, $S\phi_{k,d_k}=0$, $A_0\phi_{k,j}=\mu_k^{-1}\phi_{k,j}$.

**Step 2 (model equation).** *There are $R\in C^\infty(\mathbb R;\mathcal L(H_1))$ and $e\in C^\infty([-\frac14T_{k_0},\infty);H_1)$, with all derivatives bounded, and $t_*>0$ such that $(A_0e)'=-(I-cS-R(t))e$ on $[-\frac14T_{k_0},\infty)$, $e(t)\ne0$ if and only if $t<t_*$, $R=0$ outside $[-\frac12T_{k_0},t_*]$, and $\sup\|R\|\to0$ as $k_0\to\infty$.*
Define everything by the formulas of §3.2–§3.5 with the present $d_k$, $L_k$, $T_k=\frac{L_k}{c\mu_k}$, $\theta_k=\frac18T_{k+1}$. We check that the proofs go through.
* Lemma C and Lemma D hold for every real $L\ge64d$; only $\sqrt{d/L}\le\frac18$ was used.
* Lemma E(a) uses only $\theta_k\le\frac18\min(T_k,T_{k+1})$, $\mu_{k+1}=q\mu_k$ and $T_{k+1}\ge T_k/q$. In the proof of (b), $\theta_k\ge\frac{T_k}{8q}$ and $c\mu_k\theta_k\ge\frac{L_k}{8q}\ge\frac{8d_k}q$. So on $W_k^\pm$: $|\partial_t^me^{\pm D_k}|\le m!(64/\theta_k)^me^{-d_k/3}$.
* Lemma F: $\frac8{T_k},\frac8{T_{k+1}},\frac1{\theta_{k-1}},\frac1{\theta_k}\le8(k+1)^2$ and $\mu_k\theta_k\ge\frac{8d_k}{cq}\ge4$, so the proof of (3.3) gives
$$\|\partial^mR_k^\bullet\|_\infty\le C(m)\,k^{2m}e^{-d_k/4}\qquad(k\ge k_0,\ m\ge0) \tag{II.1}$$
with $C(m)$ independent of $k$ and $k_0$. Since $d_k/\log k\to\infty$, $\sum_kk^{2m}e^{-d_k/4}<\infty$ for every $m$. So $R\in C^\infty$, and $\sup\|R\|\le3C(0)\sum_{k\ge k_0}e^{-d_k/4}\to0$.
* Lemma G: now $\lambda_k\le\lambda_{k-1}\exp(-\frac34(1-\frac c2)\mu_kT_k)\le\lambda_{k-1}e^{-L_k}$ (as $\mu_kT_k=L_k/c\ge8L_k$), so (3.4) holds with $B_k=e^{-L_{k-2}}$ for $k\ge k_0+3$. The bounds of derivatives only use $\mu_kT_k>2$ and $\frac8{T_k},\frac1{\theta_k},\frac1{\theta_{k-1}}\le\mu_k$. As $L_k=cq^kk^{-2}$, $\sum_k\mu_k^mB_k<\infty$.
* Lemma H: no change. All formulas hold on $[-\frac14T_{k_0},0]$ too, where only block $k_0$ is present and $\chi_{k_0}=\eta_{k_0}=1$.

We also record, for $t\in\operatorname{supp}\chi_k$ (from the proof of Lemma G; the same argument applies to $1/\ell_k$):
$$|\partial^m\langle a_k\chi_kv_k,\phi_{k,j}\rangle(t)|\le C(m)\mu_k^m\,a_k\ell_k(t),\qquad\Bigl|\partial^m\frac1{a_k\ell_k}(t)\Bigr|\le C(m)\mu_k^m\frac1{a_k\ell_k(t)} . \tag{II.2}$$

**Step 3 (the operator $A$ itself).** Let $b_{k,j}=\langle e,\phi_{k,j}\rangle$ and $\mathbf D\phi_{k,j}=\alpha_{k,j}\mu_k\phi_{k,j}$ on $H_1$. As $\alpha_{k,j}\mu_k\in(\frac1q,1]$, $\|\mathbf D\|\le1$, $\|I-\mathbf D\|\le\frac c8$. Since $A$ is bounded,
$$(Ae)'=\sum_{k,j}b_{k,j}'A\phi_{k,j}=\mathbf D(A_0e)'+\varrho(t)=-\mathbf D(I-cS-R(t))e+\varrho(t),\qquad\varrho(t)=\sum_{k,j}b_{k,j}'(t)\,r_{k,j}.$$
Let $\pi_{k_0}=1$, $\pi_k(t)=h\bigl(\frac{t-\sigma_{k-1}+\frac18\theta_{k-1}}{\frac14\theta_{k-1}}\bigr)$ $(k>k_0)$, $p_k=\pi_k-\pi_{k+1}$. On $[-\frac14T_{k_0},t_*)$ the sum $\sum_{k\ge k_0}p_k=1$ is locally finite and $\operatorname{supp}p_k\subset[\sigma_{k-1}-\frac18\theta_{k-1},\sigma_k+\frac18\theta_k]$, where $\chi_k=1$. So $\psi:=\sum_kp_k\frac{\phi_{k,d_k}}{a_k\ell_k}$ satisfies
$\langle e(t),\psi(t)\rangle=\sum_kp_k\chi_k=1$. Let $\zeta\in C^\infty(\mathbb R)$, $0\le\zeta\le1$, $\zeta=0$ for $t\le-\frac16T_{k_0}$, $\zeta=1$ for $t\ge0$, and
$$P(t)=[I-\mathbf D(I-cS-R(t))]\Pi_1+P_2(t),\qquad P_2=\zeta\,\varrho\otimes\psi\ \text{ for }-\tfrac14T_{k_0}<t<t_*,\quad P_2=0\ \text{ otherwise.}$$
For $0\le t<t_*$: $Pe=e-\mathbf D(I-cS-R)e+\varrho$, that is $(Ae)'=-(I-P(t))e$; for $t\ge t_*$ both sides vanish.
*$P_2$ is smooth and small.* Let $t\in\operatorname{supp}p_k$. Only the blocks $i\in\{k-1,k,k+1\}$ contribute to $\varrho(t)$. If $\chi_{k+1}(t)\ne0$, then $\frac{a_{k+1}\ell_{k+1}}{a_k\ell_k}=e^{D_k(t)}\le e^{c\mu_k\theta_k/8}\le e^{\mu_k}$, because $D_k\le0$ to the left of $\sigma_k$, $0\le D_k'\le c\mu_k$ on $[\sigma_k,\sigma_k+\frac18\theta_k]$ and $\theta_k\le1$; in the same way
$\frac{a_{k-1}\ell_{k-1}}{a_k\ell_k}=e^{-D_{k-1}(t)}\le e^{\mu_k}$ if $\chi_{k-1}(t)\ne0$. With (II.2), $|\partial^mp_k|\le C(m)\mu_k^m$ and $d_i\le k+1$ we get, for $t\ge0$,
$$\|\partial^mP_2(t)\|\le C(m)\,(k+1)\,\mu_{k+1}^{m+1}\,e^{\mu_k}\max_{|i-k|\le1}\varepsilon_i\le C(m)\,\varepsilon_0(k+1)\mu_{k+1}^{m+1}e^{-\mu_k}\quad\text{if }\varepsilon_i=\varepsilon_0e^{-3\mu_i},$$
since $3\mu_{k-1}\ge2\mu_k$. The constants do not depend on $\varepsilon_0$, on $k_0$ or on the choice of the vectors in Step 1 (so $\varepsilon_0$, and with it the $\varepsilon_k$, may be fixed before the vectors are chosen). So all derivatives of $P_2$ tend to $0$ as $t\uparrow t_*$, $P_2\in C^\infty(\mathbb R)$, and $\sup\|P_2\|\le C\varepsilon_0$ (for $t<0$ the same bound holds since $|\zeta|\le1$). Choose $k_0$ and then $\varepsilon_0$ such that $\sup\|R\|+\sup\|P_2\|\le\frac c2$. Then
$$\sup\|P\|\le\tfrac c8+c+\tfrac c2\le2c=\gamma_1 .$$
$P\in C^\infty(\mathbb R;\mathcal L(H))$ is constant, equal to $P_\infty=[I-\mathbf D(I-cS)]\Pi_1$, outside $[-\frac12T_{k_0},t_*]$. Moreover $P(t)\phi_0=0$ and $\operatorname{Ran}P(t)\perp\phi_0$.

**Step 4 (the nonlinear equation).** Let $\Pi$ be the orthogonal projection onto $\phi_0^\perp$, $\Psi(y)=P(-a_0\log y)$ for $y>0$, $\Psi(y)=P_\infty$ for $y\le0$; as in §3.9 $\Psi\in C^\infty(\mathbb R;\mathcal L(H))$ with bounded derivatives. For $r\in(0,1]$ with $2r\sup\|\Psi'\|\le\frac\gamma4$ put
$$G(x)=-\frac{\langle x,\phi_0\rangle}{a_0}\,r_0+\Psi(\langle x,\phi_0\rangle)\bigl[r\Theta(\Pi x/r)\bigr].$$
$G\in C^\infty(H;H)$, $G(0)=0$, all derivatives of order $\ge1$ are bounded, and $\|DG\|\le\frac{|r_0|}{a_0}+2r\sup\|\Psi'\|+\Lambda\sup\|\Psi\|\le\frac c8+\frac\gamma4+\Lambda\gamma_1\le\gamma$. Let $y(t)=e^{-t/a_0}$, $x_2=y\phi_0$, $x_1=y\phi_0+\delta e$ with $\delta\sup_{t\ge0}|e|\le r$. Then
$$(Ax_2)'=y'(a_0\phi_0+r_0)=-y\phi_0-\frac y{a_0}r_0=-x_2+G(x_2),$$
$$(Ax_1)'=-y\phi_0-\frac y{a_0}r_0-\delta(I-P(t))e=-x_1+G(x_1)\qquad(t\ge0),$$
because $\langle x_1,\phi_0\rangle=y$, $\Pi x_1=\delta e$, $\Psi(y(t))=P(t)$ for $t\geq 0$. Both solutions are $C^\infty$, bounded and exponentially decaying with all derivatives; $x_1-x_2=\delta e$ vanishes exactly for $t\ge t_*$. $\square$

*Remarks.* 1. (*Multiplicity and Gevrey order.*) With $T_k=k^{-2}$ replaced by any summable sequence, (II.1) reads $\|\partial^mR_k^\bullet\|\le C^{m+1}(m!)^{s'}T_k^{-m}e^{-d_k/4}$. So if the windows contain $d_k\ge k^\varkappa$ dimensions, one gets couplings of every Gevrey order $s>1+\frac1\varkappa$ (take $T_k=k^{-1-\varepsilon}$). In particular the power-like
multiplicities of the main text are not needed for Theorem 3: $d_k\approx e^{\sqrt k}$, $k\approx\log\mu_k$, suffices for all orders $s>1$ at the same time.
2. (*Sharpness.*) Theorem 7 needs $\gg\log k$ dimensions in the $k$-th window, and by Theorem 6(a) a small multiple of $\log k$ is not enough. The mechanism in both directions is the same: to change the decay rate by a factor in a space of dimension $N$ one needs a perturbation of size $e^{-cN}$, and $\sum_k(\text{time in octave }k)<\infty$.
3. The windows $W_k$ must have small relative length: by Theorem 6(b), gaps of relative size $>\gamma$ accumulating at $0$ give BU, whatever the multiplicities are. (Example: $\bigoplus_n2^{-n}I_{\mathbb R^n}$ and $\gamma\le\frac14<\frac13$.)

## II.4 The examples

Let $\ell$ be the number of eigenvalues in the $k$-th window ($[2^{-k}/L,2^{-k}L]$ for Theorem 6, $W_k$ for Theorem 7).
* $A=\operatorname{diag}(e^{-n^b})_{n\ge1}$, $b\ge1$: the numbers $n^b$ have gaps $\ge1$, so $\ell\le2\log L+1$ and Theorem 6(a) applies. The same for $\operatorname{diag}(q^{-n})$, $q>1$ ($\ell\le\frac{2\log L}{\log q}+1$).
* $A=\operatorname{diag}(e^{-n/\log\log(n+16)})$: $f(n)=\frac n{\log\log(n+16)}$ has $f'(n)\ge\frac{c}{\log\log(n+16)}$, and $f(n)\approx k$ forces $n\le k^2$ for large $k$; so $\ell\le C\log\log k=o(\log k)$ and Theorem 6(a) applies.
* $A=\operatorname{diag}(e^{-n^b})$, $0<b<1$: $W_k$ contains the $n$ with $k\log q\le n^b<(k+1)\log q$; $\ell\ge c_bk^{\frac1b-1}-1$ with $c_b>0$ depending on $b,q$, and $k^{\frac1b-1}/\log k\to\infty$. Theorem 7 applies for every $\gamma$.
* $A=\operatorname{diag}(e^{-n/(\log(n+2))^2})$: $f(n)=\frac n{(\log(n+2))^2}$ is increasing for large $n$ with $f'(n)\le\frac1{(\log(n+2))^2}$, and $f(n)\ge k\log q$ forces $n\ge k\log q$; so $\ell\ge c_q(\log k)^2-1$. Theorem 7 applies for every $\gamma$.
* $A=\operatorname{diag}(n^{-a})$, $a>0$: $W_k$ contains the $n$ with $q^{k/a}\le n<q^{(k+1)/a}$, exponentially many. Theorem 7 applies for every $\gamma$.
* If $(0,\varepsilon)\subset\sigma(A)$, then for large $k$ $\operatorname{Ran}\mathbb 1_{W_k}(A)$ is infinite dimensional. Theorem 7 applies for every $\gamma$. For $A=$ multiplication by $\xi_1/\langle\xi\rangle$ on $L^2(\mathbb R^3)$ the spectrum is $[-1,1]$.

---

# Part III. Symmetric $DG$ (Remark 8)

Let $A\ge0$ be bounded self-adjoint, let $G$ satisfy (1.2) with $\sup\|DG\|\le\gamma<1$ and let $DG(x)$ be self-adjoint for every $x$ (for instance $G=\nabla\Phi$). Then BU holds. *Proof.* Let $x_1,x_2$ be bounded solutions with $x_1=x_2$ on $[t',\infty)$, $e=x_1-x_2$, $P(t)=\int_0^1DG(x_2+\vartheta e)d\vartheta$. By Nazarov–Zumbrun, Theorem 1.3, $x_1,x_2\in C^\infty((0,\infty);H)$. So $P$ is $C^1$ on $(0,\infty)$, self-adjoint, $\|P\|\le\gamma$, and
$Ae'=-(I-P)e$. Put $N=\langle(I-P)e,e\rangle\ge(1-\gamma)|e|^2$, $Q=\langle Ae,e\rangle$. Then $Q'=2\langle Ae',e\rangle=-2N$ and
$$N'=2\langle(I-P)e,e'\rangle-\langle P'e,e\rangle=-2\langle Ae',e'\rangle-\langle P'e,e\rangle,\qquad N^2=\langle Ae',e\rangle^2\le\langle Ae',e'\rangle\,Q .$$
On an interval where $Q>0$ this gives $\bigl(\frac NQ\bigr)'=\frac{N'}Q+\frac{2N^2}{Q^2}\le\frac{\|P'\||e|^2}Q\le\frac{\|P'\|}{1-\gamma}\,\frac NQ$. So $\frac NQ=-\frac12(\log Q)'$ stays bounded on bounded intervals $[t_1,t_2)\subset(0,t')$ and $Q$ cannot reach $0$ in finite time from a positive value. As $Q(t')=0$, $Q\equiv0$ on $(0,t')$. Hence $A^{1/2}e=0$, $Ae=0$, $(I-P)e=0$ and $e=0$. $\square$
This is the log-convexity argument of Lions–Malgrange and Agmon–Nirenberg. It needs only $\int\|P'\|dt<\infty$ near the extinction time. Theorem 2 shows that the symmetry of $DG$ cannot be dropped: in the example $P(t)$ is close to $cS$, whose skew part has norm at most $c\le\gamma/2$.

---
# Part IV. Literature

What was read by whom: items marked [R] were read (the pages named) for this report; items marked [L] were read in a separate literature run made in parallel, whose notes were used after spot checks; [2nd] means known only through later papers.

## IV.1 The linear problem was posed in 1960

**J.-L. Lions, B. Malgrange**, *Sur l'unicité rétrograde dans les problèmes mixtes paraboliques*, Math. Scand. 8 (1960), 277–286 [R: pp. 277–278, 285]. Setting (p. 278): $V\subset H$ dense, continuous sesquilinear forms $a(t;u,v)$ on $V$, and $u\in L^2(0,T;V)$, $u'\in L^2(0,T;H)$, $u(t)\in D[A(t)]$ a.e., $A(t)u+u'=0$, $u(T)=0$; when does $u=0$ follow?
Their Theorem 1.1 assumes that the principal part of $a$ is Hermitian and $C^1$ in $t$. Page 285: "Signalons maintenant quelques problèmes du type « unicité rétrograde » qui ne sont pas résolus, à notre connaissance." and

> **3.4.** "Les hypothèses (ii) et (iii) de (I) signifient que, en un sens très fort, la partie principale de $A(t)$ est auto-adjointe. […] Peut on affaiblir cette condition? En particulier le théorème 1.1 est il encore vrai si l'on suppose que $a(t;u,v)$ est suffisamment régulière en $t$, mais vérifie seulement la condition suivante: il existe $\lambda$ tel que
> $\operatorname{Re}a(t;v,v)+\lambda|v|^2\ge\alpha\|v\|^2$, $\alpha>0$, pour tout $v\in V$?"

Corollary 4 of the main text gives a function $w\in C^\infty([0,\infty);V)$, so $w'\in L^2(0,T;V)\subset L^2(0,T;H)$, and $a(t;w(t),\psi)=-\langle w'(t),\psi\rangle$ is continuous in $\psi$ for the norm of $H$, so $w(t)\in D[A(t)]$ for all $t$. Hence with $T=t_*$ all conditions (1.1)–(1.4) of Lions–Malgrange hold and $w\ne0$: **the answer to 3.4 is no**, for forms that are $C^\infty$ and Gevrey of any order $s>1$ in $t$
(by Theorem 5: of any non-quasi-analytic class $C\{M\}$ with $(M_l/l!)$ log-convex), with $\lambda=0$ and a non-symmetric part as small as one likes. By Corollary 11(b) this happens already for second order differential operators on the circle.
Problem 3.3 of the same list (symmetric forms, only continuous in $t$) is the one answered by Miller's examples.
Later status: J. Johnsen, Integral Equations Operator Theory 92 (2020), art. 43, arXiv:1912.09372, Remark 11 [R]: "In Problem 3.4 of [LM60], the authors asked if backward uniqueness can be shown under the general non-symmetric hypothesis of strong $V$-coercivity […]. The above Proposition 2 gives an affirmative answer for the $t$-independent case of their problem." So the $t$-dependent case was regarded as open in 2020.
*Open problems in one-parameter operator semigroups theory*, arXiv:2410.00416 (2024), Problem 27 (posed by A. Lunardi, Bari 2003) [R]: study "the backward uniqueness property for non-autonomous Cauchy problems $u'(t)=A(t)u(t)$, where $A(t)$ is sectorial".

## IV.2 The mechanism is that of Pliś (1960)

**A. Pliś**, *Non-uniqueness in Cauchy's problem for differential equations of elliptic type*, J. Math. Mech. 9 (1960), 557–562 [R, all six pages]. For every finite $m\ge0$ he constructs, with $p=m+3$, the elliptic system
$$u_t+iLu_x=h\lambda(t)u^1+f(t,x)v^1,\qquad v_t+2iLv_x=h\mu(t)v^1+g(t,x)u^1 ,$$
$L=-I+N$, $N$ the nilpotent $p\times p$ Jordan block, $h=(0,\dots,0,1)$, $f,g\in C^\infty$, $\lambda,\mu\in C^m$, with a $C^\infty$ solution $\ne0$ for $t<0$ that vanishes for $t\ge0$.
The solution lives successively on frequencies $\zeta_n=n^{2+2\alpha}\to\infty$. In each step the vector $w_n$ solves $w'=\zeta_nLw+hA_n(t)\zeta_n(1-\sigma_n)^pw^1$: while $A_n=1$ it decays with the slow rate $\sigma_n\zeta_n$, after $A_n$ is switched off with the fast rate $\approx\zeta_n$; it is then passed to frequency $\zeta_{n+1}$ (slow rate $\sigma_{n+1}\zeta_{n+1}<\zeta_n$) by
couplings $-B_n'w_{n+1}/w_n^1$, $E_n'w_n/w_{n+1}^1$, which are exponentially small.

**Proposition P (consequence of Pliś's paper).** *For every $m<\infty$ and $\gamma>0$, Theorem 1 of the main text with $P\in C^m$ in place of $P\in C^\infty$ (and $P$ defined for $t\ge0$) follows from the construction of Pliś. The operator is $A=\bigoplus_n\zeta_n^{-1}I_{\mathbb R^{m+3}}$, with bounded multiplicities.*

*Proof.* We use his notation (15)–(27). Let $\mathcal H=\bigoplus_{n\ge n_0}\mathbb R^p$, $A=\bigoplus\zeta_n^{-1}I$, $\mathcal N=\bigoplus N$. Let $U_n(t)$ be the coefficient of the $n$-th frequency: $U_n=[1-B_{n-1}]w_n$ on $[a_{n-1},a_n]$ (absent for $n=n_0$), $U_n=E_nw_n$ on $[a_n,a_{n+1}]$, and $U_n=0$ otherwise. For $\zeta=\zeta_n$, $n$ odd, $iLu_x=-\zeta_nLu$, and for $n$ even $2iLv_x=-\zeta_nLv$; so (1) becomes, for
$U=(U_n)$ on $[a_{n_0},0)$, $U_n'=-\zeta_n(I-N)U_n+(\mathcal B(t)U)_n$, where $\mathcal B(t)$ consists of the operators $h\otimes e^1$ with the factor $\lambda(t)$ on odd and $\mu(t)$ on even components, and, on $[a_n,a_{n+1}]$, of the two rank-one couplings between the components $n$ and $n+1$ that are given by $f$ and $g$ without their exponential factors. By his estimates (34), (35) and condition (29), $\mathcal B$ is of class
$C^m$ with values in $\mathcal L(\mathcal H)$ and all its derivatives of order $\le m$ tend to $0$ as $t\uparrow0$; and $D^qU\to0$ for all $q$ by (33). So $(AU)'=-(I-\mathcal N-A\mathcal B(t))U$. Let $\kappa=\frac{\min(\gamma,1)}2$ and $\mathbf K=\operatorname{diag}(1,\kappa,\dots,\kappa^{p-1})$ on each $\mathbb R^p$. Then $\mathbf K^{-1}N\mathbf K=\kappa N$, and $\tilde U=\mathbf K^{-1}U$ satisfies
$$(A\tilde U)'=-(I-P)\tilde U,\qquad P=\kappa\mathcal N+A\mathbf K^{-1}\mathcal B(t)\mathbf K,\qquad\|P\|\le\kappa+\kappa^{1-p}\zeta_{n_0}^{-1}\sup_t\|\mathcal B(t)\|\le\gamma$$
for $n_0$ large. $\tilde U(t)\ne0$ for $a_{n_0}\le t<0$. Put $P=\kappa\mathcal N$, $\tilde U=0$ for $t\ge0$ and shift the time. $\square$

We have not found this observation in the literature. The passage to $C^\infty$ needs a new choice (growing Jordan blocks, or chains through different eigenvalues as in Theorem 7), but no new mechanism.

**P. J. Cohen** [2nd: note added in proof in Pliś 1960, p. 558] independently constructed an equation of the form $\Delta^3u=Lu$, $L$ of fifth order with continuous complex coefficients, without uniqueness.
**A. Pliś**, *A smooth linear elliptic differential equation without any solution in a sphere*, Comm. Pure Appl. Math. 14 (1961), 599–617 [2nd; not accessible]. W. Matsumoto, Proc. Japan Acad. 50 (1974), 100–103, p. 101 [R], Example 1, attributes to it: for $m\ge6$ there are elliptic operators with principal part $\Delta^m$ and $C^\infty$ coefficients, and a $C^\infty$ solution that vanishes for $t\le0$ but in no neighbourhood of the origin. S. Nakane, Publ. RIMS 21 (1985), 699–717, p. 699 [R]
describes it as the elliptic case of operators with $C^\infty$ coefficients and characteristics of constant multiplicity. It is plausible that this example too has a reformulation as in Proposition P and gives a $C^\infty$ version of Theorem 1 with bounded multiplicities and polynomially growing frequencies; this was not checked, because the paper was not available. *For the paper version somebody should look at it.* It concerns the novelty of Theorem 1 and of
Corollary 4 in the $C^\infty$ (not Gevrey) case, not that of Theorems 2, 3, 5–7.

## IV.3 Other related work

| Work | Relation |
|---|---|
| K. Miller, LNM 316 (1973), 85–101; Bull. AMS 79 (1973), 350–354; Arch. Rational Mech. Anal. 54 (1974), 105–117; D. Del Santo, M. Prizzi, J. Math. Pures Appl. 84 (2005), 471–491, and Ann. Mat. Pura Appl. 201 (2022), arXiv:2009.05659 | symmetric coefficients that are not Lipschitz in $t$; not smooth. See `targets/backward-uniqueness/literature.md` |
| S. Agmon, L. Nirenberg, Comm. Pure Appl. Math. 16 (1963), 121–239, and 20 (1967), 207–229; C. Bardos, L. Tartar, Arch. Rational Mech. Anal. 50 (1973), 10–25; J.-M. Ghidaglia, Nonlinear Anal. 10 (1986), 777–790; I. Kukavica, Proc. AMS 132 (2004), 135 (2007) [L, partly 2nd] | uniqueness when the skew part is of lower order, or its commutator with the symmetric part is controlled; our skew part has the same order |
| A. Friedman, Arch. Rational Mech. Anal. 17 (1964), 353–357, Theorem 1 [R: pp. 353–354] | uniqueness for non-self-adjoint $\mathcal A(t)$, continuous in $t$, if the resolvent is bounded by $C/(1+\lvert\lambda\rvert)$ on a sequence of lines tending to infinity. Our examples violate the resolvent condition; Theorem 6(a) verifies it from the local multiplicity |
| Yu. I. Lyubič, Dokl. Akad. Nauk SSSR 130 (1960), 969–972 | the $t$-independent case (see the sheet) |
| G. Métivier, Invent. Math. 112 (1993), 217–222; exposé X, Sém. EDP École Polytechnique 1992–93 [R: p. X-1/2] | "une astuce permet de tran[s]former les exemples de non unicité pour les problèmes linéaires à coefficients $C^\infty$, en exemples non linéaires": precedent for the step from $P(t)$ to an autonomous $G$ |
| L. Hörmander, Math. Res. Lett. 7 (2000), 615–624 [L] | non-uniqueness for a wave type operator with coefficients in classes contained in every Gevrey class $s>1$, under a condition slightly stronger than non-quasi-analyticity; whether the stronger condition is needed is left open there. For our equation Theorem 5 gives the full range |
| A. Eden, V. Kalantarov, S. Zelik, Russian Math. Surveys 68 (2013), 199–226, arXiv:1108.0217; S. Zelik, Proc. Roy. Soc. Edinburgh A 144 (2014), arXiv:1303.4457; A. Kostianko, S. Zelik, Commun. Pure Appl. Anal. 17 (2018), 285–317 [L] | smooth, time periodic, lower order perturbations with super-exponentially decaying solutions ($e^{-\beta t^2}$, $e^{-\gamma t^3}$) by shifting from mode to mode; no extinction in finite time (and none is possible there) |
| V. Schuchman, J. Math. Anal. Appl. 221 (1998), 59–72 [L: abstract] | extinction for autonomous linear equations only if the spectrum is empty or the whole plane |

## IV.4 Searches

* Works citing Nazarov–Zumbrun (checked 21 December 2026, PT): OpenAlex record W4293193617: 0; Crossref: 0; OpenCitations: 0; arXiv, both author names: 1 hit (the paper itself). zbMATH did not answer (502); it gave 0 on 6 December 2026.
* Citing lists read by title: Lions–Malgrange 1960 (78 works), Agmon–Nirenberg 1963 (256) and 1967 (95), Bardos–Tartar 1973 (102), Ghidaglia 1986 (56), Miller 1974 (75), Pliś 1960 (10) and 1961 (72), Mandache 1998 (21), Del Santo–Prizzi 2005 (15), Kukavica 2007 (15). No title points to a counterexample with smooth non-symmetric forms or to the link between Pliś 1960 and Problem 3.4.
* arXiv: "backward uniqueness" 65 hits, all titles read; with nonsymmetric / non-self-adjoint / sectorial / skew: 1 (irrelevant). OpenAlex, title and abstract, "backward uniqueness" with: (nonsymmetric or non-self-adjoint or sectorial) 1 (irrelevant); (counterexample or non-uniqueness or fails) 5 (Miller, Del Santo–Prizzi, three on cones and numerics); (Gevrey or quasi-analytic or Denjoy–Carleman) 0; pseudospectrum 0; "parabolic systems" 2 (irrelevant).
* Not accessible: Pliś 1961, Cohen's report (1960), Lions' book (1961), Agmon's Montréal lectures (1966), Agmon–Nirenberg 1967 (full text), Bardos–Tartar pp. 12–25, Tanabe's and Friedman's books. MathSciNet was not used. Any of these could contain a remark that links Pliś's examples to parabolic equations.

## IV.5 Verdicts

| Claim | Verdict |
|---|---|
| Theorems 2, 3 (negative answer to the question of Nazarov and Zumbrun, $C^\infty$ and Gevrey) | NEW AS FAR AS WE CAN TELL |
| Theorem 1, Corollary 4 | mechanism KNOWN (Pliś 1960); $C^m$ version, $m<\infty$: consequence of Pliś 1960 (Proposition P), apparently not noted before; $C^\infty$ version possibly implicit in Pliś 1961 (not checked); Gevrey version, small non-symmetric part and the answer to Problem 3.4 of Lions–Malgrange: NEW AS FAR AS WE CAN TELL |
| Theorem 5 (characterization by quasi-analyticity) | NEW AS FAR AS WE CAN TELL |
| Theorem 9 | (i)$\Rightarrow$(ii): energy method of Nazarov–Zumbrun plus Denjoy–Carleman, elementary; a related PDE result exists (Kannai–Raimondo 2013). (ii)$\Rightarrow$(i) and the equivalence: NEW AS FAR AS WE CAN TELL |
| Theorem 6(a) | method classical (Lyubič, Agmon–Nirenberg, Friedman); statement in terms of multiplicities per octave and the threshold $\log k$: NEW AS FAR AS WE CAN TELL. Theorem 6(b): elementary dichotomy argument, probably folklore for linear equations |
| Theorem 7 | NEW AS FAR AS WE CAN TELL |
| Theorem 10, Corollary 11 | ingredients classical (Tychonoff's function; exponentially accurate quasimodes of non-normal operators, E. B. Davies 1999, N. Dencker–J. Sjöstrand–M. Zworski, Comm. Pure Appl. Math. 57 (2004), 384–415 [not read for this report]); as a counterexample to backward uniqueness for a parabolic system with smooth coefficients NEW AS FAR AS WE CAN TELL. Three web searches on 21 December (parabolic systems, complex coefficients, pseudospectrum, Tychonoff) found nothing of this kind; Kukavica 2007, §3, proves uniqueness for systems with *symmetric* $C^1$ coefficient tensor |
| Remark 8 | KNOWN (log-convexity) |

---

# Part V. For the sheet, and what remains

## V.1 Proposed sheet text (replaces §8 of the main text if Parts I and II survive an audit)

```latex
\begin{quote}
\textbf{Answer: no} (proved in this project). Let $M=(M_l)$ be positive with $M_0=1$ and $(M_l/l!)$ log-convex.
\begin{itemize}
\item[(1)] If $\sum_lM_{l-1}/M_l<\infty$, then for every $\gamma\in(0,\frac14]$ there are a compact, injective, positive self-adjoint $A$ on $\ell^2$ and $\mathcal G\in C^\infty(\ell^2;\ell^2)$ with
$\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\gamma$ and $\|D^l\mathcal G(x)\|\le C^{l+1}M_l$ for all $x$ and $l\ge1$, for which (1.1) has two $C^\infty$, exponentially decaying solutions on $[0,\infty)$ that
coincide for $t\ge t_*$ and differ at every $t<t_*$. In particular $\mathcal G$ can be Gevrey of any order $s>1$. Together with (E) below: \emph{backward uniqueness holds for all bounded self-adjoint $A$
and all $\mathcal G$ in the class $C\{M\}$ satisfying (1.2) if and only if $C\{M\}$ is quasi-analytic.}
\item[(2)] For a given $A$ the answer depends on the number of eigenvalues near $0$. Let $N_k$ be the dimension of the spectral subspace of $A$ for $[2^{-k}/11,\,11\cdot2^{-k}]$. There is an absolute
constant $C$ such that backward uniqueness holds for all $\mathcal G$ as in (1.2) if $\sum_ke^{-CN_k}=\infty$, for example for $A=\operatorname{diag}(2^{-n})$. It fails for some $\mathcal G$ as in (1.2),
with $\sup\|D\mathcal G\|$ arbitrarily small, if for every $q>1$ the dimension of the spectral subspace for $(q^{-k-1},q^{-k}]$ is $\gg\log k$, for example for $A=\operatorname{diag}(n^{-a})$, $a>0$, and for
multiplication by $\xi_1/\langle\xi\rangle$.
\item[(3)] For parabolic equations $\frac{d}{dt}(u,v)+a(t;u,v)=0$ with coercive, not necessarily symmetric forms of class $C\{M\}$ in $t$, backward uniqueness holds in general if and only if $C\{M\}$ is
quasi-analytic. In particular the answer to Problem~3.4 of Lions and Malgrange \cite{LM} is negative for $C^\infty$ and Gevrey forms, even if the non-symmetric part is arbitrarily small. An explicit
example is the system $u_t=(b\partial_x)^2u+q(t,x)v$, $v_t=(\check b\partial_x)^2v+q(t,x-\pi)u$ on the circle, $b=(1+i\kappa\sin x)^{-1}$, $\check b=(1-i\kappa\sin x)^{-1}$, with a suitable small $q\in C^\infty$.
\end{itemize}
\end{quote}
\noindent\emph{Credit.} The mechanism is that of Pli\'s \cite{P60}, who constructed elliptic systems with $C^m$ coefficients, $m<\infty$, without uniqueness.
```

## V.2 What remains open

1. Sequences $M$ that are log-convex but not strongly log-convex ($M^\sharp$ of the sheet).
2. The constant in the $\log k$ threshold, irregular spectra, and the exact dependence on $\gamma$ for a given $A$ (for instance, for $A=\operatorname{diag}(q^{-n})$ and Lipschitz $G$: BU for $\operatorname{Lip}(G)<\frac{q-1}{q+1}$, failure for $\operatorname{Lip}(G)$ above a constant multiple of $q-1$).
3. The best Gevrey order for a given growth of the multiplicities.
4. For parabolic *differential* systems see Part VI. Open: a single scalar equation $u_t=\partial_x(a(x)\partial_xu)+c(t,x)u$ with complex-valued smooth $a$, $\operatorname{Re}a>0$, and smooth bounded $c$.
5. The question for the Boltzmann equation itself is not affected: there $G$ is quadratic, and small solutions have backward uniqueness.

## V.3 What an auditor should attack hardest in this file

1. Lemma N1 (complexification of the steps) and the choice of constants $c\to K\to\epsilon\to k_0$ in I.5; that $K$ and $\epsilon$ do not depend on the sequence $(T_k)$, only $k_0$ does. This is what allows Lemma I2 to be applied with the $\delta$ of Proposition N.
2. Lemma I1(c): the only place where log-convexity of $M_l/l!$ (and not only of $M_l$) is needed for derivatives of order $>\Gamma$.
3. The near-block estimate (I.14), in particular that at every time at least one of "step derivative small" and "ratio $\beta_{j\pm1}/\beta_j$ small" holds.
4. Lemma 6.1: uniformity in $P_*$ and $\Lambda$, exponential dependence on $N$; Proposition 6.3: the comparison of maxima.
5. Theorem 7, Step 3: that the correction $P_2$ is $C^\infty$ up to $t_*$ and that $\varepsilon_k$ is chosen before the vectors.
6. Part VI: Lemma 10.1(b), in particular the lower bound for $|W|$ at complex $y$ (needed because one divides by $W$), and the claim (VI.4). Part VI is the shortest complete proof of a negative answer; if it survives, it confirms Theorems 1–3 independently.

---

# Part VI. An explicit parabolic system with smooth coefficients, and a second proof of Theorems 1–3

This part is independent of §§3.2–3.8 of the main text and of Parts I–III. It uses one explicit function, Tychonoff's solution of the heat equation evaluated at complex points.

> **Theorem 10.** Let $\kappa\in(0,1)$, $\mathbb T=\mathbb R/2\pi\mathbb Z$, $b(x)=\dfrac1{1+\mathrm i\kappa\sin x}$, $\check b(x)=b(x-\pi)=\dfrac1{1-\mathrm i\kappa\sin x}$. For all $s\in(1,2)$, $m_0\in\mathbb N$, $\varepsilon>0$ there are $t_*>0$, a function
> $q\in C^\infty(\mathbb R\times\mathbb T;\mathbb C)$ with $q=0$ for $|t|\ge t_*$ and $\|q\|_{C^{m_0}}\le\varepsilon$, and $u,v\in C^\infty([0,\infty)\times\mathbb T;\mathbb C)$ with
> $$u_t=(b\,\partial_x)^2u+q(t,x)\,v,\qquad v_t=(\check b\,\partial_x)^2v+q(t,x-\pi)\,u\qquad\text{on }[0,\infty)\times\mathbb T, \tag{VI.1}$$
> $(u,v)(t,\cdot)\not\equiv0$ for $0\le t<t_*$, $\ u=v=0$ for $t\ge t_*$. Moreover $|\partial_t^m\partial_x^nq|\le C_n^{m+1}(m!)^s$ for all $m,n$.

The system is strongly parabolic, $\operatorname{Re}b^2=\frac{1-\kappa^2\sin^2x}{(1+\kappa^2\sin^2x)^2}>0$ (as a real system it has four components). Its terms of order two and one do not depend on $t$ and are real-analytic in $x$, and $|b^2-1|\le2\kappa$. Only the bounded coupling $q$ depends on $t$; it is $C^\infty$, flat at $t_*$ and as small as one likes.
For comparison: if the principal part is symmetric, *every* bounded measurable coupling is allowed (Lions–Malgrange).

> **Corollary 11.** (a) Theorems 1, 2 and 3 follow from Theorem 10, with $A=(1-\partial_x^2)^{-1}$ on $H^1(\mathbb T;\mathbb C^2)$. (b) The answer to Problem 3.4 of Lions–Malgrange is negative already for $V=H^1(\mathbb T;\mathbb C^2)$, $H=L^2(\mathbb T;\mathbb C^2)$ and second order differential operators whose principal part does not depend on $t$.

## VI.1 Tychonoff's function

Let $\frac12<\theta<1$ and, for $\tau\in\mathbb R$, $y\in\mathbb C$, $\sigma>0$ (principal branches in $\operatorname{Re}\lambda>0$),
$$W(\tau,y)=\frac1{2\pi\mathrm i}\int_{\sigma-\mathrm i\infty}^{\sigma+\mathrm i\infty}\exp\bigl(\lambda\tau+\mathrm i\sqrt\lambda\,y-\lambda^\theta\bigr)\,d\lambda .$$

**Lemma 10.1.** (a) The integral converges absolutely with all its derivatives in $\tau,y$ and does not depend on $\sigma$. $W\in C^\infty(\mathbb R\times\mathbb C)$ is entire in $y$, $\partial_\tau W=-\partial_y^2W$, and $W(\tau,\cdot)=0$ for $\tau\le0$.
(b) There is $\varepsilon_1\in(0,1)$, depending on $\theta$, such that $W$ extends from $\tau>0$ to a function holomorphic in $(\tau,y)$ for $\tau\neq0$, $|\arg\tau|<\varepsilon_1$, $y\in\mathbb C$. With $r=(\theta/\tau)^{1/(1-\theta)}$ (positive for $\tau>0$) the following holds: for every $\mathcal R$ there are $C,r_0$ such that
$$\Bigl|\log|W(\tau,y)|-\operatorname{Re}\bigl[-(1-\theta)r^\theta+\mathrm i\sqrt r\,y\bigr]\Bigr|\le C|r|^{1-\theta}\qquad(|\arg\tau|<\varepsilon_1,\ |r|\ge r_0,\ |y|\le\mathcal R). \tag{VI.2}$$
In particular $W(\tau,y)\ne0$ there.

*Proof.* (a) On $\operatorname{Re}\lambda=\sigma$, $\operatorname{Re}\lambda^\theta=|\lambda|^\theta\cos(\theta\arg\lambda)\ge c_\theta|\lambda|^\theta$, $c_\theta=\cos\frac{\theta\pi}2>0$, so the integrand is at most $\exp(\sigma|\tau|+|\lambda|^{1/2}|y|-c_\theta|\lambda|^\theta)$, and $\theta>\frac12$. Cauchy's theorem gives the independence of $\sigma$; differentiation under the integral gives the equation, as
$(\mathrm i\sqrt\lambda)^2=-\lambda$. If $\tau\le0$, the integrand is at most $\exp(-\frac12c_\theta|\lambda|^\theta)$ for $|\lambda|\ge\sigma\ge\sigma_0(y)$, and $\sigma\to\infty$ gives $W=0$.
(b) *Contour and scaling.* Let $\delta\in(0,\frac\pi8]$ with $\theta(\frac\pi2+\delta)<\frac\pi2$. For $\tau>0$ the line may be replaced by two rays with directions $e^{\pm\mathrm i(\pi/2+\delta)}$ starting at a point with positive real part, because between the line and the rays $|e^{\lambda\tau}|$ is bounded and $\operatorname{Re}\lambda^\theta\ge c|\lambda|^\theta$ for large $|\lambda|$. On the rays
$\operatorname{Re}(\lambda\tau)\to-\infty$ linearly also for complex $\tau$ with $|\arg\tau|\le\frac\delta2$, and this term dominates $|\lambda|^\theta$ and $|\lambda|^{1/2}$; so the integral over the rays is the holomorphic extension, and the rays may be turned by small angles. Put $\lambda=r\mu$. Since $\tau=\theta r^{\theta-1}$,
$$W(\tau,y)=\frac r{2\pi\mathrm i}\int_\Gamma e^{r^\theta\psi_z(\mu)}d\mu,\qquad\psi_z(\mu)=\theta\mu-\mu^\theta+\mathrm iz\sqrt\mu,\qquad z=r^{\frac12-\theta}y,$$
where $\Gamma$ is the contour $\mu(s)=\mu_*+\mathrm ise^{\mathrm i\delta\operatorname{sgn}s}$, $s\in\mathbb R$, with a point $\mu_*$ near $1$, and $|\arg\tau|$, hence $\arg r=-\frac{\arg\tau}{1-\theta}$, is small. For $|y|\le\mathcal R$, $z\to0$ as $|r|\to\infty$.
*Critical point.* $\psi_0(1)=\theta-1$, $\psi_0'(1)=0$, $\psi_0''(1)=\theta(1-\theta)>0$. By the implicit function theorem $\psi_z$ has for small $|z|$ a unique critical point $\mu_*=\mu_*(z)$ near $1$; $\mu_*$ and $\mathsf V(z)=\psi_z(\mu_*(z))$ are holomorphic, $\mathsf V(0)=\theta-1$, $\mathsf V'(0)=\mathrm i$. So
$$r^\theta\,\mathsf V(z)=-(1-\theta)r^\theta+\mathrm i\sqrt r\,y+O(|r|^\theta|z|^2)=-(1-\theta)r^\theta+\mathrm i\sqrt r\,y+O(|r|^{1-\theta}). \tag{VI.3}$$
*Descent.* Let $D_z(s)=\psi_z(\mu(s))-\psi_z(\mu_*)$. We claim: if $\delta$ is small, there are $c>0$ and $\epsilon_0>0$ such that for $|z|\le\epsilon_0$, $|\alpha|\le\epsilon_0$ and all $s$
$$\operatorname{Re}\bigl[e^{\mathrm i\alpha}D_z(s)\bigr]\le-c\min(s^2,|s|). \tag{VI.4}$$
Let first $z=0$, $\alpha=0$, so $\mu_*=1$. By Taylor's formula there is $s_1\in(0,1)$, the same for all $\delta\le\frac\pi8$, with $|D_0(s)+\frac12\theta(1-\theta)e^{2\mathrm i\delta\operatorname{sgn}s}s^2|\le\frac18\theta(1-\theta)s^2$ for $|s|\le s_1$; since $\cos2\delta\ge\cos\frac\pi4$, $\operatorname{Re}D_0(s)\le-\frac15\theta(1-\theta)s^2$. For $|s|\ge s_1$,
$\operatorname{Re}D_0(s)=-\theta|s|\sin\delta+1-\operatorname{Re}(1+\mathrm ise^{\mathrm i\delta\operatorname{sgn}s})^\theta$. With $\varphi=\arctan|s|$, $\operatorname{Re}(1+\mathrm is)^\theta=\frac{\cos\theta\varphi}{(\cos\varphi)^\theta}$, whose logarithm has the derivative $\theta(\tan\varphi-\tan\theta\varphi)>0$ in $\varphi$; so $\operatorname{Re}(1+\mathrm is)^\theta\ge k_1>1$ for $|s|\ge s_1$. By uniform convergence on
compact sets as $\delta\to0$, and because $\operatorname{Re}(1+\mathrm ise^{\pm\mathrm i\delta})^\theta\ge\frac12\cos(\theta(\frac\pi2+\delta))|s|^\theta$ for large $|s|$, we can fix $\delta>0$ with $\operatorname{Re}(1+\mathrm ise^{\mathrm i\delta\operatorname{sgn}s})^\theta\ge1$ for all $|s|\ge s_1$. Then $\operatorname{Re}D_0(s)\le-\theta\sin\delta\,|s|$ there, and (VI.4) holds for $z=\alpha=0$. In general
$|D_z(s)|\le C\min(s^2,|s|)$ and $|D_z(s)-D_0(s)|\le C|z|\min(s^2,|s|)$: for $|s|\le s_1$ both functions vanish to second order at $s=0$ and their second derivatives differ by $O(|z|)$; for $|s|\ge s_1$, with $w=\mathrm ise^{\mathrm i\delta\operatorname{sgn}s}$, $D_z-D_0=-[(\mu_*+w)^\theta-(1+w)^\theta]+[\mu_*^\theta-1]+\mathrm iz[(\mu_*+w)^{1/2}-\mu_*^{1/2}]=O(|z||s|)$. So (VI.4) follows for small
$|z|,|\alpha|$ with a smaller $c$.
*Laplace's method.* Let $r^\theta=N e^{\mathrm i\alpha}$, $N=|r|^\theta$. Substituting $s=N^{-1/2}x$,
$$N^{1/2}\int_\Gamma e^{r^\theta(\psi_z(\mu)-\mathsf V(z))}d\mu=\int_{\mathbb R}\exp\bigl(Ne^{\mathrm i\alpha}D_z(N^{-1/2}x)\bigr)\,\mathrm ie^{\mathrm i\delta\operatorname{sgn}x}dx .$$
By (VI.4) the integrand is dominated by $\exp(-c\min(x^2,|x|))$ for $N\ge1$, and as $N\to\infty$ it converges, uniformly for bounded $x$, $|\alpha|\le\epsilon_0$ and $|y|\le\mathcal R$, to $\exp(-\frac12\theta(1-\theta)e^{\mathrm i\alpha}e^{2\mathrm i\delta\operatorname{sgn}x}x^2)\,\mathrm ie^{\mathrm i\delta\operatorname{sgn}x}$. So the integral converges uniformly to
$\mathrm i\int_{\mathbb R}\exp(-\frac12\theta(1-\theta)e^{\mathrm i\alpha}x^2)dx=\mathrm i\bigl(\frac{2\pi}{\theta(1-\theta)}\bigr)^{1/2}e^{-\mathrm i\alpha/2}$ (turn the half-lines back; $2\delta+\epsilon_0<\frac\pi2$). Hence $|W(\tau,y)|=\frac{|r|}{2\pi}N^{-1/2}e^{\operatorname{Re}r^\theta\mathsf V(z)}(c'+o(1))$ with a constant $c'>0$, and (VI.3) gives (VI.2), since
$\log|r|=O(|r|^{1-\theta})$. $\square$

## VI.2 Proof of Theorem 10

Let $\theta=\frac{3-s}2\in(\frac12,1)$ and
$$\mathsf y(x)=x+\mathrm i\kappa(1-\cos x),\qquad\mathsf y'(x)=1+\mathrm i\kappa\sin x=\frac1{b(x)} .$$
So $b\,\partial_x[\,h(\mathsf y(x))]=h'(\mathsf y(x))$ for every entire $h$, and $(b\partial_x)^2[W(\tau,\mathsf y(x))]=W_{yy}(\tau,\mathsf y(x))$. Let $\zeta\in C^\infty(\mathbb R)$ be even, $0\le\zeta\le1$, $\zeta=1$ for $|x|\le\frac{2\pi}3$, $\zeta=0$ for $|x|\ge\frac{5\pi}6$. With $\tau=t_*-t$ put
$$u(t,x)=\zeta(x)\,W(\tau,\mathsf y(x))\quad(|x|\le\pi),\ 2\pi\text{-periodic in }x,\qquad v(t,x)=u(t,x-\pi).$$
For $t<t_*$, since $\partial_tW(t_*-t,y)=-W_\tau=W_{yy}$,
$$u_t-(b\partial_x)^2u=F:=-2b\,\zeta'\,W_y(\tau,\mathsf y(x))-\bigl((b\partial_x)^2\zeta\bigr)W(\tau,\mathsf y(x)),$$
which is supported in $\mathsf S=\{\frac{2\pi}3\le|x|\le\frac{5\pi}6\}$. For $x\in\mathsf S$ let $x^\flat=x-\pi\operatorname{sgn}x$, so $\frac\pi6\le|x^\flat|\le\frac\pi3$, $\zeta(x^\flat)=1$ and $v(t,x)=W(\tau,\mathsf y(x^\flat))$. Put
$$q(t,x)=\frac{F(t,x)}{W(\tau,\mathsf y(x^\flat))}\quad(x\in\mathsf S),\qquad q(t,x)=0\ \text{ for the other }x\in[-\pi,\pi],\quad2\pi\text{-periodic.}$$
Then $u_t=(b\partial_x)^2u+qv$ for $0<\tau\le\tau_0$, if $\tau_0$ is so small that the denominators do not vanish (Lemma 10.1(b)). Replacing $x$ by $x-\pi$ and using $v(t,x-\pi)=u(t,x-2\pi)=u(t,x)$ we get the second equation of (VI.1).

*Size of $q$.* The point is that $|e^{\mathrm i\sqrt r\,\mathsf y(x)}|=e^{-\sqrt r\,\kappa(1-\cos x)}$ is much smaller on $\mathsf S$ than $|e^{\mathrm i\sqrt r\,\mathsf y(x^\flat)}|=e^{-\sqrt r\,\kappa(1+\cos x)}$: on $\mathsf S$
$$\operatorname{Im}\bigl(\mathsf y(x)-\mathsf y(x^\flat)\bigr)=-2\kappa\cos x\ge\kappa,\qquad\bigl|\operatorname{Re}\bigl(\mathsf y(x)-\mathsf y(x^\flat)\bigr)\bigr|=\pi .$$
We use (VI.2) with $\mathcal R=2\pi$; note $|\mathsf y(x)|+1\le\pi+2\kappa+1<2\pi$. Let $\varepsilon_3\le\varepsilon_1$ be such that $\kappa\cos(\frac12\arg r)-\pi|\sin(\frac12\arg r)|\ge\frac\kappa2$ for $|\arg\tau|\le\varepsilon_3$. For these $\tau$ and large $|r|$, Cauchy's estimate in $y$ on discs of radius $|r|^{-1/2}$ and (VI.2) give
$$|\partial_y^lW(\tau,y)|\le C_l|r|^{l/2}\exp\bigl(\operatorname{Re}[-(1-\theta)r^\theta+\mathrm i\sqrt r\,y]+C|r|^{1-\theta}\bigr)\qquad(|y|\le\pi+2\kappa), \tag{VI.5}$$
and $|W(\tau,\mathsf y(x^\flat))|\ge\exp(\operatorname{Re}[-(1-\theta)r^\theta+\mathrm i\sqrt r\,\mathsf y(x^\flat)]-C|r|^{1-\theta})$. By the quotient and chain rules, for every $n\ge0$ and $x\in\mathsf S$
$$|\partial_x^nq|\le C_n|r|^{C_n}\exp\bigl(\operatorname{Re}[\mathrm i\sqrt r(\mathsf y(x)-\mathsf y(x^\flat))]+C_n|r|^{1-\theta}\bigr)\le C_n|r|^{C_n}\exp\bigl(-\tfrac\kappa2|r|^{1/2}+C_n|r|^{1-\theta}\bigr)\le C_n'\exp\bigl(-\tfrac\kappa4|r|^{1/2}\bigr),$$
because $1-\theta<\frac12$. As a function of $\tau$, $q$ is holomorphic in the sector. Let $p=\frac1{2(1-\theta)}>1$, so $|r|^{1/2}=(\theta/|\tau|)^p$. Cauchy's estimate on the disc of radius $c_3\tau$ around a small $\tau>0$ ($c_3=\frac12\sin\varepsilon_3$) gives
$$|\partial_\tau^m\partial_x^nq|\le m!\,(c_3\tau)^{-m}C_n'e^{-2c_4\tau^{-p}}\le C_n'C^m(m!)^{1+\frac1p}e^{-c_4\tau^{-p}},\qquad1+\tfrac1p=3-2\theta=s, \tag{VI.6}$$
as $\sup_{\tau>0}\tau^{-m}e^{-c_4\tau^{-p}}=(\frac m{c_4p\,\mathrm e})^{m/p}\le C^m(m!)^{1/p}$. So all derivatives of $q$ tend to $0$, uniformly in $x$, as $t\uparrow t_*$, and $q$, extended by $0$ to $t\ge t_*$, is $C^\infty$ and satisfies the asserted bounds. All this holds for $0<\tau\le2\tau_1$ with some $\tau_1>0$. Take $t_*\le\tau_1$, and for $t<0$ multiply $q$ by $h(\frac{2t+2t_*}{t_*})$, $h$ from
Lemma A of order $s$ (this is $1$ for $t\ge-\frac{t_*}2$ and $0$ for $t\le-t_*$). By the factor $e^{-c_4\tau^{-p}}$ in (VI.6), $\|q\|_{C^{m_0}}\le\varepsilon$ if $t_*$ is small.

*The solution.* For real $\tau\to0+$ (VI.5) and $\operatorname{Im}\mathsf y(x)\ge0$ give $|\partial_y^lW(\tau,\mathsf y(x))|\le C_lr^{l/2}\exp(-(1-\theta)r^\theta+Cr^{1-\theta})\to0$ uniformly in $|x|\le\pi$ (note $\theta>1-\theta$); since $\partial_\tau=-\partial_y^2$ on $W$, all derivatives of $u,v$ in $t,x$ tend to $0$ as $t\uparrow t_*$. So $u,v$, extended by $0$, are $C^\infty$ on $[0,\infty)\times\mathbb T$ and solve
(VI.1). Finally $u(t,0)=W(t_*-t,0)\ne0$ for $0\le t<t_*$. $\square$

## VI.3 Proof of Corollary 11

(a) Let $\gamma\in(0,\frac14]$, $\kappa=\frac\gamma6$ and take $q,u,v$ from Theorem 10 with $\sup|q|\le\frac\gamma2$. Let $\mathcal V=H^1(\mathbb T;\mathbb C^2)$ with $\langle w,\varphi\rangle_{\mathcal V}=\int(w_x\cdot\bar\varphi_x+w\cdot\bar\varphi)\,dx$, and let $A$ be the operator on $\mathcal V$ with $\langle Aw,\varphi\rangle_{\mathcal V}=\int w\cdot\bar\varphi\,dx$, i.e. $A=(1-\partial_x^2)^{-1}$: self-adjoint, positive, injective, compact,
$\|A\|=1$. Put $\mathbf b=\operatorname{diag}(b,\check b)$, $\mathbf Q(t,x)=\begin{pmatrix}0&q(t,x)\\q(t,x-\pi)&0\end{pmatrix}$ and $e(t)=e^{-t}(u,v)(t,\cdot)$. For $\varphi\in\mathcal V$, integrating by parts,
$$\langle(Ae)',\varphi\rangle_{\mathcal V}=\int e_t\cdot\bar\varphi=-\int\bigl(e\cdot\bar\varphi+\mathbf b^2e_x\cdot\bar\varphi_x+\mathbf b\mathbf b'e_x\cdot\bar\varphi-\mathbf Qe\cdot\bar\varphi\bigr)dx=-\langle(I-P(t))e,\varphi\rangle_{\mathcal V},$$
$$\langle P(t)w,\varphi\rangle_{\mathcal V}:=\int\bigl((1-\mathbf b^2)w_x\cdot\bar\varphi_x-\mathbf b\mathbf b'w_x\cdot\bar\varphi+\mathbf Q(t,\cdot)w\cdot\bar\varphi\bigr)dx .$$
As $|b^2-1|=\kappa|\sin x|\frac{|2\mathrm i-\kappa\sin x|}{1+\kappa^2\sin^2x}\le2\kappa$ and $|bb'|=\kappa|\cos x||b|^3\le\kappa$, $\|P(t)\|\le3\kappa+\sup|q|\le\gamma$. $P$ is constant for $|t|\ge t_*$ and $\|P^{(m)}(t)\|\le\sup_x|\partial_t^mq(t,x)|\le C^{m+1}(m!)^s$ for $m\ge1$. $e\in C^\infty([0,\infty);\mathcal V)$ is bounded with all derivatives, $e(t)\neq0$ exactly for $t<t_*$, and $(Ae)'=-(I-P(t))e$.
Regard $\mathcal V$ as a real Hilbert space with the inner product $\operatorname{Re}\langle\cdot,\cdot\rangle_{\mathcal V}$; it is separable and infinite dimensional. This proves Theorem 1 and Theorem 3 for $P$ (for $s\in(1,2)$, hence for all $s>1$). §3.9 of the main text, which uses only these facts, gives Theorem 2 and Theorem 3 for $G$.
(b) $a(t;w,\varphi)=\int(\mathbf b^2w_x\cdot\bar\varphi_x+\mathbf b\mathbf b'w_x\cdot\bar\varphi-\mathbf Q w\cdot\bar\varphi)dx$ satisfies $\operatorname{Re}a(t;w,w)+\lambda|w|^2\ge\alpha\|w\|_{\mathcal V}^2$ for suitable $\lambda,\alpha>0$, and is $C^\infty$ in $t$; $(u,v)$ satisfies (1.1)–(1.4) of Lions–Malgrange with $T=t_*$. $\square$

*Remarks.* 1. *Why it works.* $e^{\mathrm i\sqrt r\,\mathsf y(x)}$ is an exact solution of $(b\partial_x)^2f=-rf$ for every $r>0$; it is not periodic in $x$ in general, but it is of size $e^{-2\kappa\sqrt r}$ at $x=\pm\pi$ compared with $x=0$. So every $r>0$ is, up to an exponentially small error, an eigenvalue of $-(b\partial_x)^2$ on the circle (large pseudospectrum of a non-normal operator), and the decay rate $r$ can be increased to infinity continuously in time; the second
component, whose mode is concentrated at $x=\pi$, is there only to write the small error as (smooth coefficient)$\times$(solution). In the main text the shift $S$ plays the role of the multiplication by $e^{\mathrm ix}$.
2. $A=(1-\partial_x^2)^{-1}$ has the eigenvalues $(1+n^2)^{-1}$; this is the situation of Theorem 7. 3. In (VI.1) one cannot take $q$ analytic in $t$ (Theorem 9), nor $b$ constant (then the principal part is normal and log-convexity applies).

## VI.4 Numerical check

`code_A/check_pde_example.py` ($\theta=\frac34$, $\kappa=0.3$, 40 digits, $W$ by quadrature through the saddle point): $W=0$ for $\tau\le0$ up to $10^{-42}$; the difference in (VI.2) divided by $r^{1-\theta}$ stays between $0.4$ and $6.2$ for $r=200,\dots,5\cdot10^4$ and four values of $y$; the residual of the first equation of (VI.1) at four points, two of them in $\mathsf S$ with $|qv|$ comparable to $|(b\partial_x)^2u|$, is below $10^{-19}$ (relative, finite
differences); $\max_x|q|=1.3\cdot10^{-4},\ 1.3\cdot10^{-16},\ 4.7\cdot10^{-31}$ at $\tau=0.07,\,0.05,\,0.04$ $(\sqrt r=115,\,225,\,352)$.
