# Blind reconstruction — target `factory-moments` (level 1: statements only)

Curated by Paata Ivanisvili. Role: blind reconstructor (ROLES.md). Level 1.
Read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; HNP TeX (`data/src/P047/smooth.tex`); the project paper
`paper/bernoulli-factory/main.tex` (N185). Not read: `constructor_A.md`, any audit file, `code_*`, NOTE §§4–6, PROGRESS/STATE/REPORT,
problems entries for N186. No git write commands. Scratch code: `code_blind/`.

## Verdicts (summary; details in §§1–5)

| claim | verdict | remarks |
|---|---|---|
| I1 (B_α) ⇒ (U_α) | **VALID** | complete proof §1; key new tool: Lemma K (Bernstein coefficients of $P\in\Pi_m$ at degree $n\ge4m^2$ are $\le2\|P\|$). |
| I2 (U_α) ⇏ (B_α), with $E_k\asymp k^{-2\alpha}$ | **VALID** | complete proof §4 with an explicit $f$ (polynomial bumps $h_jB_{n_j}\psi_j$, explicit "dilated-max" upper majorants). |
| I3 cusp $f_0$ | **VALID** | complete proof §3; the obstruction is on the **upper** approximants at the cusp; the key Lemma L ($G\in\mathcal B^+_n$, $G\le\varepsilon$ ⇒ $|G''|\lesssim\varepsilon n$ on $[\frac14,\frac34]$) is proved twice: via Lorentz's inequality (HNP Result 11, $r=1,2$) applied to $G\cdot(4x(1-x))^{\lceil\alpha\rceil}$, and by a direct elementary argument. |
| I4 | **VALID** | §5, from I2 and I3 after shrinking $c$. |

Nothing in the four statements had to change (one harmless reading: in I4 the inequality $E_k(f_0)\le E_k(f_1)$ can even be
arranged for all $k\ge0$).

---

## 0. Conventions and the tools used (exact statements)

$p_{n,k}(x)=\binom nkx^k(1-x)^{n-k}$; $\Pi_n$ = polynomials of degree $\le n$; for $P\in\Pi_n$, $c^{(n)}_k(P)$ = its degree-$n$
Bernstein coefficients; $\mathcal B^+_n=\{P\in\Pi_n: c^{(n)}_k(P)\ge0\ \forall k\}$; $P\preceq_nQ$ iff $Q-P\in\mathcal B^+_n$;
$B_ng=\sum_kg(k/n)p_{n,k}$; $\|\cdot\|$ = sup norm on $[0,1]$; $E_k(f)=\inf_{P\in\Pi_k}\|f-P\|$ (attained);
$\Delta_n(x)=\max\{\sqrt{x(1-x)/n},1/n\}$. Model: HNP's (each round = one $p$-toss and one fair toss).

**T1 (fair-coin Result 3; paper Prop. 2.4, which I checked line by line).** (a) A factory for $f$ on $S=[0,1]$ yields
$g_n,h_n$ of the form $\sum_k\binom nk a(n,k)x^k(1-x)^{n-k}$, resp. with $b(n,k)$, satisfying (i) $0\le a\le b\le1$,
(ii′) $\binom nka,\binom nkb\in2^{-n}\mathbb Z$, (iii) $g_n\le f\le h_n$ on $[0,1]$, (iv) $g_m\preceq_ng_n$, $h_m\succeq_nh_n$ ($m<n$), and
$h_n(p)-g_n(p)=\mathbb P_p(N>n)$. (b) Conversely (i), (ii′), (iii), (iv) and $h_n-g_n\to0$ pointwise give a factory with
$\mathbb P_p(N>n)=h_n(p)-g_n(p)$.

**T2 (rounding; paper Lemma 7.4 = HNP p. 4).** From (i), (iii), (iv) one gets (i), (ii′), (iii), (iv) with gap increased by at most $2^{1-n}$.

**T3 (elevation; paper Lemma 2.1).** For $P\in\Pi_m$, $m\le n$: $c^{(n)}_k(P)=\sum_jH_{n,m}(k,j)c^{(m)}_j(P)$ with $H_{n,m}(k,\cdot)$
the hypergeometric law (number of marked items among $m$ drawn without replacement from $n$ items, $k$ marked); hence
$\mathcal B^+_m\subset\mathcal B^+_n$, coefficients after elevation are convex combinations, and $P\preceq_nQ\Rightarrow P\le Q$ on $[0,1]$.

**T4 (Lorentz 1963, Thm 3 = HNP Result 11; used for $r=1,2$ only).** For $r\ge1$, $H>0$ there is $K_r=K_r(H)$ such that: if
$\Omega$ is increasing and positive on $[0,\infty)$ with $\Omega(2h)\le H\Omega(h)$, then every $P\in\mathcal B^+_n$ with
$P(x)\le\Omega(\Delta_n(x))$ on $[0,1]$ satisfies $|P^{(r)}(x)|\le K_r\Delta_n(x)^{-r}\Omega(\Delta_n(x))$ on $[0,1]$. ($K_r$ does not depend
on $n$ or on $P$.)

**T5 (Jackson).** There are absolute constants such that for $g\in C[0,1]$, $k\ge1$: $E_k(g)\le C_J\,\omega(g,1/k)$; for $g\in C^1[0,1]$,
$k\ge1$: $E_k(g)\le (C_J/k)\,\omega(g',1/k)$; for $g\in C^r[0,1]$, $k\ge r$: $E_k(g)\le C_{J,r}k^{-r}\|g^{(r)}\|$.
(Classical; e.g. DeVore–Lorentz, *Constructive Approximation*, Ch. 7, or Timan, *Theory of approximation*, §5.1.)

**T6 (Bernstein, Markov).** Trigonometric polynomials $T$ of degree $\le m$: $\|T'\|\le m\|T\|$. Algebraic $P\in\Pi_m$ on $[0,1]$:
$\|P'\|\le2m^2\|P\|$.

**T7 (Hoeffding 1963, Thms 1 and 4).** If $X\sim\mathrm{Bin}(n,y)$ then $\mathbb P(|X/n-y|\ge t)\le2e^{-2nt^2}$. If $I$ is the number of
marked items in a sample of size $m$ drawn without replacement from a population with a proportion $\mu$ of marked items, then
$\mathbb P(|I/m-\mu|\ge t)\le2e^{-2mt^2}$ (Thm 4: convex domination by the binomial case).

**Moment identity.** For $N\in\{0,1,\dots\}$ a.s. finite, $N^\alpha=\sum_{n=0}^{N-1}((n+1)^\alpha-n^\alpha)$, so (Tonelli)
$\mathbb E_pN^\alpha=\sum_{n\ge0}((n+1)^\alpha-n^\alpha)\mathbb P_p(N>n)$, and for $n\ge1$ the mean value theorem gives
$a_\alpha n^{\alpha-1}\le(n+1)^\alpha-n^\alpha\le b_\alpha n^{\alpha-1}$ with $a_\alpha=\alpha\min(1,2^{\alpha-1})$, $b_\alpha=\alpha\max(1,2^{\alpha-1})$.
Hence, for a factory, $\sup_p\mathbb E_pN^\alpha<\infty$ iff $\sup_p\sum_{n\ge1}n^{\alpha-1}\mathbb P_p(N>n)<\infty$.

**Lemma F (filling; the argument of paper Lemma 7.3 / HNP Lemma 9, for arbitrary levels).** Let $0<f<1$ be continuous and
$\lambda_0<\lambda_1<\dots$ positive integers. Suppose for each $t$ we have $g_{\lambda_t},h_{\lambda_t}\in\Pi_{\lambda_t}$ with degree-$\lambda_t$
coefficients satisfying (i), with (iii), and with $g_{\lambda_t}\preceq_{\lambda_{t+1}}g_{\lambda_{t+1}}$, $h_{\lambda_t}\succeq_{\lambda_{t+1}}h_{\lambda_{t+1}}$.
Put $g_n=0,h_n=1$ for $n<\lambda_0$ and $g_n=g_{\lambda_t}$, $h_n=h_{\lambda_t}$ (as polynomials, expanded in degree $n$) for
$\lambda_t\le n<\lambda_{t+1}$. Then (i), (iii), (iv) hold for all $n$ and $m<n$.
*Proof.* (i): elevated coefficients are convex combinations (T3); for $n<\lambda_0$ trivial. (iii): clear ($0<f<1$). (iv): if $m,n$ lie in
the same block the polynomials coincide; if $m<\lambda_0\le n$, $g_n-0$ has coefficients $a(n,k)\ge0$ and $1-h_n=\sum_k(1-b(n,k))p_{n,k}$;
otherwise $g_n-g_m=\sum_{s=t(m)}^{t(n)-1}(g_{\lambda_{s+1}}-g_{\lambda_s})$, each term in $\mathcal B^+_{\lambda_{s+1}}\subset\mathcal B^+_n$ (T3); same for $h$. $\square$

---

## 1. I1: (B_α) ⇒ (U_α) — VALID

### Lemma K (Bernstein coefficients of a low-degree polynomial at high degree)
Let $m\ge1$, $P\in\Pi_m$ and $n\ge4m^2$. Then for $0\le k\le n$:
$$|c^{(n)}_k(P)|\le2\|P\|,\qquad |c^{(n)}_k(P)-P(k/n)|\le\frac{4m^2}{n}\|P\|.$$

*Proof.* Step 1: $x(1-x)|P''(x)|\le2m^2\|P\|$ on $[0,1]$. Put $x=(1-\cos\theta)/2$ and $T(\theta)=P(x)$, a cosine polynomial of degree
$\le m$ with $\|T\|=\|P\|$. Then $T''(\theta)=x(1-x)P''(x)+\tfrac12(1-2x)P'(x)$ (since $(dx/d\theta)^2=\sin^2\theta/4=x(1-x)$ and
$d^2x/d\theta^2=\cos\theta/2=(1-2x)/2$). By T6, $|T''|\le m^2\|P\|$ and $|P'|\le2m^2\|P\|$, so $x(1-x)|P''(x)|\le m^2\|P\|+m^2\|P\|$.

Step 2: $\|B_nP-P\|\le\frac{2m^2}n\|P\|$. Fix $x\in(0,1)$ (at $x\in\{0,1\}$, $B_nP(x)=P(x)$). Let $Y=X/n$, $X\sim\mathrm{Bin}(n,x)$. Taylor:
$P(Y)-P(x)=P'(x)(Y-x)+\int_x^Y(Y-u)P''(u)\,du$, and $\mathbb E(Y-x)=0$. For $u$ between $x$ and $y$ one has
$\frac{|y-u|}{u(1-u)}\le\frac{|y-x|}{x(1-x)}$ (for $y>x$: $\frac{y-u}{1-u}$ is nonincreasing in $u$, derivative $\frac{y-1}{(1-u)^2}\le0$, and
$1/u\le1/x$; $y<x$ by symmetry). With Step 1,
$|\int_x^Y(Y-u)P''(u)du|\le2m^2\|P\|\frac{(Y-x)^2}{x(1-x)}$, and $\mathbb E(Y-x)^2=x(1-x)/n$.

Step 3. $B_n$ maps $\Pi_m$ into itself ($B_n(x^i)\in\Pi_i$). On the normed space $(\Pi_m,\|\cdot\|)$, $A:=I-B_n$ has norm $\le2m^2/n\le1/2$,
so $B_n$ is invertible on $\Pi_m$ with $B_n^{-1}=\sum_{r\ge0}A^r$, $\|B_n^{-1}\|\le2$ and $\|B_n^{-1}-I\|\le\sum_{r\ge1}2^{-r+1}(2m^2/n)\le4m^2/n$.
Let $Q=B_n^{-1}P\in\Pi_m$. Then $P=B_nQ=\sum_kQ(k/n)p_{n,k}$, and by uniqueness of the Bernstein expansion $c^{(n)}_k(P)=Q(k/n)$. Hence
$|c_k^{(n)}(P)|\le\|Q\|\le2\|P\|$ and $|c^{(n)}_k(P)-P(k/n)|\le\|Q-P\|\le\frac{4m^2}n\|P\|$. $\square$

### Proof of I1
Let $f$ be continuous, $0<f<1$, $\delta:=\min_x\min\{f(x),1-f(x)\}>0$, and assume (B_α). Put $e_j:=E_{2^j}(f)$ ($j\ge0$), nonincreasing,
$e_j\le E_0(f)\le1/2$, and let $Q_j\in\Pi_{2^j}$ with $\|f-Q_j\|=e_j$.

*(B_α) gives $\sum_j4^{j\alpha}e_j<\infty$.* For $2^j\le k<2^{j+1}$: $k^{2\alpha-1}\ge2^{j(2\alpha-1)}\min(1,2^{2\alpha-1})$ and $E_k\ge e_{j+1}$; there
are $2^j$ such $k$, so $\infty>\sum_kk^{2\alpha-1}E_k\ge\min(1,2^{2\alpha-1})\sum_{j\ge0}2^{j(2\alpha-1)}2^je_{j+1}
=\min(1,2^{2\alpha-1})4^{-\alpha}\sum_{j\ge1}4^{j\alpha}e_j$.

Let $T_j:=\sum_{i\ge j}e_i<\infty$; then $T_j\ge e_j$, $T_j\downarrow0$ and
$\sum_j4^{j\alpha}T_j=\sum_ie_i\sum_{j\le i}4^{j\alpha}\le(1-4^{-\alpha})^{-1}\sum_i4^{i\alpha}e_i<\infty$.

*Parameters.* $K$: a power of $4$ with $K\ge\max\{4,32/\delta\}$; $j_0$: with $e_{j_0}+4T_{j_0}\le\delta/2$. Levels $n_j:=K4^j$ ($j\ge j_0$).
Define $g_{n_j}:=Q_j-4T_j$, $h_{n_j}:=Q_j+4T_j$ (expanded in degree $n_j$; $Q_j\in\Pi_{2^j}\subset\Pi_{n_j}$).

* (iii): $g_{n_j}\le f+e_j-4T_j\le f$ and $h_{n_j}\ge f-e_j+4T_j\ge f$.
* (i): $n_j=K(2^j)^2\ge4(2^j)^2$ and $\|Q_j\|\le1+e_j\le2$, so by Lemma K, $|c_k^{(n_j)}(Q_j)-Q_j(k/n_j)|\le\frac{4}{K}\cdot2\le\delta/4$; and
  $Q_j(k/n_j)\in[\delta-e_j,1-\delta+e_j]$. Hence $a(n_j,k)=c_k^{(n_j)}(Q_j)-4T_j\ge\delta-e_j-\delta/4-4T_j\ge\delta/4>0$ and likewise
  $b(n_j,k)\le1-\delta/4$; $a\le b$ is clear.
* consistency: $g_{n_{j+1}}-g_{n_j}=(Q_{j+1}-Q_j)+4(T_j-T_{j+1})=(Q_{j+1}-Q_j)+4e_j$. Since $Q_{j+1}-Q_j\in\Pi_{2^{j+1}}$ and
  $n_{j+1}=K(2^{j+1})^2\ge4(2^{j+1})^2$, Lemma K gives $c^{(n_{j+1})}_k(Q_{j+1}-Q_j)\ge-2\|Q_{j+1}-Q_j\|\ge-2(e_j+e_{j+1})$, so every
  coefficient of $g_{n_{j+1}}-g_{n_j}$ is $\ge4e_j-2e_j-2e_{j+1}\ge0$. Symmetrically $h_{n_j}-h_{n_{j+1}}=(Q_j-Q_{j+1})+4e_j\in\mathcal B^+_{n_{j+1}}$.

Lemma F (levels $\lambda_t=n_{j_0+t}$) gives (i), (iii), (iv) for all $n$, with $h_n-g_n=1$ for $n<n_{j_0}$ and $h_n-g_n=8T_j$ for
$n_j\le n<n_{j+1}$; $\to0$ uniformly. T2 then gives (ii′) at the cost $2^{1-n}$, and T1(b) a factory with
$\mathbb P_p(N>n)\le\psi_n:=(h_n-g_n)+2^{1-n}$ for every $p$. Finally
$$\sum_{n\ge1}n^{\alpha-1}\psi_n\le\sum_{n<n_{j_0}}n^{\alpha-1}+\sum_{n\ge1}n^{\alpha-1}2^{1-n}+8\sum_{j\ge j_0}T_j\sum_{n=n_j}^{n_{j+1}-1}n^{\alpha-1},$$
and $\sum_{n=n_j}^{n_{j+1}-1}n^{\alpha-1}\le3n_j\cdot4^{|\alpha-1|}n_j^{\alpha-1}=3\cdot4^{|\alpha-1|}K^\alpha4^{j\alpha}$. So the sum is finite and independent
of $p$, and by the moment identity $\sup_p\mathbb E_pN^\alpha<\infty$. $\square$

*Remarks.* (1) Only $\sum_j4^{j\alpha}e_j<\infty$ was used, which is equivalent to (B_α). (2) Here the gap does not depend on $p$
(it is a constant at each degree); in I2 the gap is spatially non-uniform, which is how (U_α) can hold without (B_α).

---

## 2. Two approximation lemmas used in I2 and I3

**Lemma B (interior Bernstein inequality).** For $r\ge1$ there is $B_r$ such that for $m\ge1$, $P\in\Pi_m$, $x\in[1/8,7/8]$:
$|P^{(r)}(x)|\le B_rm^r\|P\|$.
*Proof.* $\vartheta(x)=\arccos(1-2x)$ is $C^\infty$ on $(0,1)$ ($\vartheta'(x)=1/\sqrt{x(1-x)}$), and $T(\theta):=P((1-\cos\theta)/2)$ is a
trigonometric polynomial of degree $\le m$ with $\|T\|=\|P\|$ and $P=T\circ\vartheta$. By Faà di Bruno,
$P^{(r)}(x)=\sum_{i=1}^rT^{(i)}(\vartheta(x))\,Y_{r,i}(\vartheta'(x),\dots,\vartheta^{(r-i+1)}(x))$ (partial Bell polynomials). By T6 iterated,
$\|T^{(i)}\|\le m^i\|P\|\le m^r\|P\|$; take $B_r=\sum_i\sup_{[1/8,7/8]}|Y_{r,i}(\vartheta',\dots)|$. $\square$

Centered differences: $\bar\Delta^r_sF(x):=\sum_{l=0}^r(-1)^{r-l}\binom rlF(x+(l-\tfrac r2)s)$. For $F\in C^r$ on the hull of the stencil,
$\bar\Delta^r_sF(x)=s^rF^{(r)}(\xi)$ for some $\xi$ in the hull (mean value theorem for divided differences), and always
$|\bar\Delta^r_sF(x)|\le2^r\|F\|$.

**Lemma I (inverse estimate).** Let $F\in C[0,1]$, $r\ge2$ an integer, $0<\beta<r$, $A>0$, and $E_m(F)\le Am^{-\beta}$ for all $m\ge1$.
Then for all $k\ge1$, $x\in[1/4,3/4]$ and $0<s\le1/(4r)$:
$$|\bar\Delta^r_sF(x)|\le2^rE_k(F)+C_IA\,s^rk^{r-\beta},\qquad C_I=C_I(r,\beta):=2^{1+\beta}B_r\Bigl(1+\frac1{1-2^{\beta-r}}\Bigr).$$
*Proof.* The stencil lies in $[x-rs/2,x+rs/2]\subset[1/8,7/8]$. Let $P\in\Pi_k$ be a best approximation, $P_i\in\Pi_{2^i}$ best approximations,
$L=\lfloor\log_2k\rfloor$. Then $|\bar\Delta^r_s(F-P)(x)|\le2^rE_k(F)$ and $\bar\Delta^r_sP(x)=s^rP^{(r)}(\xi)$. Write
$P=P_0+\sum_{i=1}^L(P_i-P_{i-1})+(P-P_L)$. $P_0\in\Pi_1$ has $P_0^{(r)}=0$ ($r\ge2$). $\|P_i-P_{i-1}\|\le2A2^{-(i-1)\beta}$ and
$\deg\le2^i$, so by Lemma B $|(P_i-P_{i-1})^{(r)}(\xi)|\le2^{1+\beta}B_rA\,2^{i(r-\beta)}$, and $\sum_{i\le L}2^{i(r-\beta)}\le k^{r-\beta}/(1-2^{\beta-r})$.
$\|P-P_L\|\le E_k+E_{2^L}\le2A2^{-L\beta}\le2^{1+\beta}Ak^{-\beta}$ and $\deg\le k$, so $|(P-P_L)^{(r)}(\xi)|\le2^{1+\beta}B_rAk^{r-\beta}$. $\square$

---

## 3. I3 — VALID

Let $0<\alpha<1$, $0<c<2^{2\alpha-1}$, $u(x)=|x-\tfrac12|^{2\alpha}$, $f_0=\tfrac12+cu$. Then $\tfrac12\le f_0\le\tfrac12+c2^{-2\alpha}<1$, so $f_0$ is
an admissible continuous $(0,1)$-valued function (this is the role of $c<2^{2\alpha-1}$).

### 3.1 $E_k(f_0)\asymp k^{-2\alpha}$
$E_k(f_0)=cE_k(u)$ for $k\ge0$ (constants lie in $\Pi_k$).
*Upper bound.* If $2\alpha\le1$: $||a|^\gamma-|b|^\gamma|\le|a-b|^\gamma$ ($0<\gamma\le1$) gives $\omega(u,t)\le t^{2\alpha}$, so $E_k(u)\le C_Jk^{-2\alpha}$ by T5.
If $1<2\alpha<2$: $u\in C^1$, $u'(x)=2\alpha\,\mathrm{sgn}(v)|v|^\gamma$ with $v=x-\frac12$, $\gamma=2\alpha-1\in(0,1)$, and
$|\mathrm{sgn}(a)|a|^\gamma-\mathrm{sgn}(b)|b|^\gamma|\le2^{1-\gamma}|a-b|^\gamma$ (same signs: as before; opposite signs: concavity), so
$\omega(u',t)\le2\alpha2^{1-\gamma}t^\gamma$ and T5 gives $E_k(u)\le C_J2\alpha2^{2-2\alpha}k^{-2\alpha}$. So $E_k(u)\le A_0k^{-2\alpha}$ for all $k\ge1$.
*Lower bound.* Lemma I with $F=u$, $r=2$, $\beta=2\alpha<2$, $x=\frac12$, $s=\theta/k$ ($0<\theta\le1/8$): $\bar\Delta^2_su(\tfrac12)=2s^{2\alpha}$, so
$2\theta^{2\alpha}k^{-2\alpha}\le4E_k(u)+C_IA_0\theta^2k^{-2\alpha}$. With $\theta=\min\{1/8,(C_IA_0)^{-1/(2-2\alpha)}\}$:
$E_k(u)\ge\frac{\theta^{2\alpha}}4k^{-2\alpha}$ for all $k\ge1$. Hence $c\,\frac{\theta^{2\alpha}}4k^{-2\alpha}\le E_k(f_0)\le cA_0k^{-2\alpha}$.

### 3.2 Lemma L (interior second-derivative bound for small Bernstein-positive polynomials; via Lorentz)
Let $\alpha>0$ and $s:=\lceil\alpha\rceil$. There is $C_L=C_L(\alpha)$ such that for every $n\ge1$, every $G\in\mathcal B^+_n$ with $G\le\varepsilon$ on
$[0,1]$ satisfies $|G''(x)|\le C_L\,\varepsilon\,n$ for $x\in[1/4,3/4]$.

*Proof.* $w(x):=(4x(1-x))^s=4^s\binom{2s}s^{-1}p_{2s,s}(x)$, and $p_{n,k}p_{2s,s}=\frac{\binom nk\binom{2s}s}{\binom N{k+s}}p_{N,k+s}$ with $N=n+2s$, so
$P:=Gw\in\mathcal B^+_N$. Since $0\le4x(1-x)\le1$ and $s\ge\alpha$, and $\Delta_N(x)^2\ge x(1-x)/N$,
$$P(x)\le\varepsilon(4x(1-x))^\alpha\le\varepsilon(4N)^\alpha\Delta_N(x)^{2\alpha}\qquad(x\in[0,1]).$$
For $\eta>0$, $\Omega_\eta(h):=\varepsilon(4N)^\alpha(h^{2\alpha}+\eta)$ is positive, increasing, and $\Omega_\eta(2h)\le4^\alpha\Omega_\eta(h)$. T4 with
$H=4^\alpha$ gives $|P^{(r)}(x)|\le K_r\Delta_N(x)^{-r}\Omega_\eta(\Delta_N(x))$; letting $\eta\to0$ ($K_r$ does not depend on $\eta$),
$|P^{(r)}|\le K_r\varepsilon(4N)^\alpha\Delta_N^{2\alpha-r}$ ($r=1,2$). On $[1/4,3/4]$, $\sqrt{3/(16N)}\le\Delta_N\le N^{-1/2}$, hence
$\Delta_N^\gamma\le(16/3)^{|\gamma|/2}N^{-\gamma/2}$ for every real $\gamma$, and $|P^{(r)}|\le K_r'\varepsilon N^{r/2}$ with $K_r':=K_r4^\alpha(16/3)^{|\alpha-r/2|}$;
also $0\le P\le\varepsilon$.
On $[1/4,3/4]$, $G=P\cdot w^{-1}$ with $w^{-1}$ smooth, $|w^{-1}|,|(w^{-1})'|,|(w^{-1})''|\le U_s$; so
$|G''|\le U_s(|P''|+2|P'|+|P|)\le U_s(K_2'+2K_1'+1)\varepsilon N$, and $N\le(1+2s)n$. $\square$

*Alternative proof of Lemma L without T4 (self-contained; gives $C_L$ absolute).* If $n<64$, Markov twice gives $|G''|\le4n^4\varepsilon\le4\cdot64^3n\varepsilon$.
Let $n\ge64$, $x\in[1/4,3/4]$, $G=\sum_kc_kp_{n,k}$, $c_k\ge0$, and $\ell_k=\log p_{n,k}$, so $\ell_k'(y)=\frac{k-ny}{y(1-y)}$,
$\ell_k''(y)=-\frac k{y^2}-\frac{n-k}{(1-y)^2}\in[-64n,0]$ on $[1/8,7/8]$. (1) $|p_{n,k}''(x)|=p_{n,k}(x)|\ell_k'(x)^2+\ell_k''(x)|\le
p_{n,k}(x)[(16/3)^2(k-nx)^2+16n]\le29n\,p_{n,k}(x)(t_k^2+1)$, $t_k:=|k-nx|/\sqrt n$. (2) Let $J=[x-n^{-1/2},x+n^{-1/2}]\subset[1/8,7/8]$. For
$y=x+\sigma s$, $\sigma=\mathrm{sgn}(k-nx)$, $s\in[\frac1{2\sqrt n},\frac1{\sqrt n}]$: $\ell_k(y)-\ell_k(x)\ge s|\ell_k'(x)|-32ns^2\ge4st_k\sqrt n-32ns^2\ge2t_k-32$,
so $\frac1{|J|}\int_Jp_{n,k}\ge\frac14e^{2t_k-32}p_{n,k}(x)\ge\frac{e^{-32}}4(1+t_k^2)p_{n,k}(x)$. (3) Hence
$|G''(x)|\le29n\sum_kc_kp_{n,k}(x)(1+t_k^2)\le29\cdot4e^{32}\,n\,\frac1{|J|}\int_JG\le116e^{32}\,n\varepsilon$. $\square$
So I3 does not depend on Lorentz's theorem at all; the T4 route is kept because the task suggested it.

(This is the only place Lorentz's inequality is used. The weight $w$ is what makes a *uniform* bound $\varepsilon$ fit the
$\Delta_N$-adapted hypothesis of T4: applied to $G$ itself, the admissible $\Omega$ must satisfy $\Omega(1/n)\ge\varepsilon$ because
$\Delta_n=1/n$ at the endpoints, e.g. $\Omega(h)=\varepsilon(nh)^\alpha$, and T4 then only gives $|G''|\lesssim\varepsilon n^{1+\alpha/2}$ in the interior.)

### 3.3 The factory lower bound
Let a factory for $f_0$ satisfy $\sup_p\mathbb P_p(N>n)\le Mn^{-\alpha}$ for all $n\ge1$. By T1(a) we get $g_n,h_n$ with (i)–(iv), (iii) on
$[0,1]$, and $h_n-g_n=\mathbb P_p(N>n)\le Mn^{-\alpha}$.

*Step 1 (upper approximants are not too convex).* For $\ell\ge0$ let $G_\ell:=h_{2^\ell}-h_{2^{\ell+1}}$. By (iv), $G_\ell\in\mathcal B^+_{2^{\ell+1}}$; by
(iii), $0\le G_\ell\le h_{2^\ell}-f_0\le h_{2^\ell}-g_{2^\ell}\le M2^{-\ell\alpha}$ on $[0,1]$. Lemma L: $|G_\ell''|\le C_LM2^{-\ell\alpha}2^{\ell+1}$ on
$[1/4,3/4]$. Since $h_1\in\Pi_1$, for $n=2^L$ ($L\ge1$)
$$|h_n''|=\Bigl|\sum_{\ell<L}G_\ell''\Bigr|\le2C_LM\sum_{\ell<L}2^{\ell(1-\alpha)}\le C_1Mn^{1-\alpha}\ \text{ on }[1/4,3/4],\qquad C_1:=\frac{2C_L}{2^{1-\alpha}-1}$$
(here $\alpha<1$ is used: the sum is geometric and increasing).

*Step 2 (the cusp forces the upper gap at $\tfrac12$).* Let $n=2^L$, $0<t\le1/4$, $\tau:=h_n-f_0\ge0$. Since $\bar\Delta^2_tf_0(\tfrac12)=2ct^{2\alpha}$ and
$\bar\Delta^2_th_n(\tfrac12)=t^2h_n''(\xi)\le C_1Mn^{1-\alpha}t^2$,
$$-2\tau(\tfrac12)\le\tau(\tfrac12-t)+\tau(\tfrac12+t)-2\tau(\tfrac12)=\bar\Delta^2_th_n(\tfrac12)-2ct^{2\alpha}\le C_1Mn^{1-\alpha}t^2-2ct^{2\alpha}.$$
Take $t=\theta n^{-1/2}$, $\theta:=\min\{1,(c/(C_1M))^{1/(2-2\alpha)}\}$ ($t\le1/4$ once $n\ge16$). Then $(C_1M/2)\theta^2\le(c/2)\theta^{2\alpha}$ and
$$\mathbb P_{1/2}(N>n)=(h_n-g_n)(\tfrac12)\ge\tau(\tfrac12)\ge\tfrac c2\theta^{2\alpha}n^{-\alpha}=:c_2n^{-\alpha}\qquad(n=2^L\ge16).$$
For $2^L\le n<2^{L+1}$, $L\ge4$: $\mathbb P_{1/2}(N>n)\ge\mathbb P_{1/2}(N>2^{L+1})\ge c_2(2n)^{-\alpha}$. By the moment identity
$\mathbb E_{1/2}N^\alpha\ge\sum_{n\ge16}a_\alpha n^{\alpha-1}c_22^{-\alpha}n^{-\alpha}=\infty$. $\square$

*In particular* (U_α) fails: if $\sup_p\mathbb E_pN^\alpha=S<\infty$, Markov gives $\mathbb P_p(N>n)\le Sn^{-\alpha}$, and then
$\mathbb E_{1/2}N^\alpha=\infty$, a contradiction.

*Remarks.* (1) Only the upper approximants and only the point $p=\frac12$ enter; the lower approximants can be good at $\frac12$.
(2) The hypothesis is satisfiable: $f_0\in C^{2\alpha}$ (Hölder/Lipschitz of order $2\alpha$, resp. $f_0'$ Hölder of order
$2\alpha-1$), so HNP Thm 8 (for $2\alpha\notin\mathbb N$) or paper Thm 1.1 (for $2\alpha=1$) gives a factory with
$\mathbb P_p(N>n)\le C\Delta_n^{2\alpha}\le Cn^{-\alpha}$; for every such factory $\mathbb E_{1/2}N^\alpha=\infty$. (3) $c<2^{2\alpha-1}$ is only
used for $f_0<1$; $\alpha<1$ is used in Step 1 (increasing geometric sum) and in Step 2 (cusp exponent $2\alpha<2$, so $\theta^{2-2\alpha}$
can be made small).

---

## 4. I2 — VALID (explicit construction)

Fix $\alpha>0$. Let $r:=2\lfloor\alpha\rfloor+2$ (even, $r\ge2$, $r>2\alpha$) and $\psi(z):=(1-z^2)^{r+1}$ for $|z|<1$, $\psi(z)=0$ otherwise; so
$\psi\in C^r(\mathbb R)$, $0\le\psi\le1$, $\psi(0)=1$, $\psi>0$ exactly on $(-1,1)$.

**Parameters.** $w_0\in(0,1/800]$ and $n_0$ a power of $4$ with
(P1) $n_0w_0^2\ge2^{r-2}\|\psi''\|$; (P2) $(r/2+1)w_0+4r/n_0\le1/200$ (so $n_0\ge800r$ and $w_0\le1/(4r)$);
$\kappa>0$ with (P3) $\sum_jh_j=\kappa w_0^{2\alpha}/(4^\alpha-1)\le1/3$. (Compatible: take $w_0=\min\{1/800,1/(400(r/2+1))\}$, then $n_0$ a
power of $4$ with $n_0\ge\max\{1600r,\,2^{r-2}\|\psi''\|/w_0^2\}$, then $\kappa$.) For $j\ge1$:
$$w_j=w_02^{-j},\quad n_j=n_04^j,\quad h_j=\kappa w_j^{2\alpha},\quad x_j=\tfrac12-\tfrac182^{-j/8},\quad\psi_j(y)=\psi\Bigl(\frac{y-x_j}{w_j}\Bigr),\quad F_j:=h_jB_{n_j}\psi_j,$$
$$f:=\tfrac12+\sum_{j\ge1}F_j .$$
So $F_j\in\mathcal B^+_{n_j}$ with coefficients $h_j\psi_j(k/n_j)\in[0,h_j]$, nonzero only for $|k/n_j-x_j|<w_j$; $n_j$ is a power of $2$, $\ge16$;
$\kappa':=h_jn_j^\alpha=\kappa(n_0w_0^2)^\alpha$ does not depend on $j$; $x_j\in[0.38,0.5)$; and for $i<j$,
$x_j-x_i\ge2^{-i/8}(1-2^{-1/8})/8\ge2^{-i/8}/100$. $f$ is continuous (uniform convergence) with $\frac12\le f\le\frac56$.

Two classical facts about $B_n$: (B1) $(B_ng)^{(r)}(y)=(n)_r\sum_{k=0}^{n-r}\Delta^r_{1/n}g(k/n)\,p_{n-r,k}(y)$ (forward differences;
$(n)_r=n(n-1)\cdots(n-r+1)$), and $|\Delta^r_{1/n}g|\le n^{-r}\|g^{(r)}\|$, hence $\|(B_ng)^{(r)}\|\le\|g^{(r)}\|$; (B2) $|B_ng-g|\le\|g''\|/(8n)$
(Taylor, $\mathbb E(X/n-x)^2=x(1-x)/n$).

### 4.1 Upper bound $E_k(f)\le\kappa A'k^{-2\alpha}$ ($k\ge1$; $A'$ depends only on $\alpha,\psi,w_0$)
$E_k(f)\le\sum_jE_k(F_j)$ (near-best approximants $P_j$ have $\|P_j\|\le2h_j$, so $\sum_jP_j$ converges in $\Pi_k$). By (B1),
$\|F_j^{(r)}\|\le h_jw_j^{-r}\|\psi^{(r)}\|$, so by T5, for $k\ge r$: $E_k(F_j)\le\min\{h_j,C_{J,r}\|\psi^{(r)}\|\kappa w_j^{2\alpha-r}k^{-r}\}$. Summing the second
bound over $\{j:w_j\ge1/k\}$ (geometric, increasing in $j$, last term $\le k^{r-2\alpha}$) and the first over $\{j:w_j<1/k\}$:
$E_k(f)\le\kappa k^{-2\alpha}\bigl[C_{J,r}\|\psi^{(r)}\|/(1-2^{2\alpha-r})+1/(1-4^{-\alpha})\bigr]$. For $1\le k<r$: $E_k(f)\le\sum_jh_j\le
\kappa\frac{w_0^{2\alpha}}{4^\alpha-1}r^{2\alpha}k^{-2\alpha}$.

### 4.2 Lower bound $E_k(f)\ge ck^{-2\alpha}$ ($k\ge1$)
*Interference.* Let $H_j=[x_j-\frac r2w_j,x_j+\frac r2w_j]$ and $i\ne j$, $y\in H_j$. In (B1) for $g=\psi_i$, $n=n_i$, the term $k$ vanishes unless
$k/n_i\in(x_i-w_i-r/n_i,\,x_i+w_i)$; with $m=n_i-r\ge n_i/2$, such $k$ satisfy $|k/m-x_i|<w_i+2r/n_i$. Hence, by T7,
$|F_i^{(r)}(y)|\le h_iw_i^{-r}\|\psi^{(r)}\|\cdot2e^{-2mD^2}$ with $D=|y-x_i|-w_i-2r/n_i$. Since $|y-x_i|\ge2^{-\min(i,j)/8}/100-\frac r2w_j$ and
$w_j,w_i\le w_02^{-\min(i,j)/8}$, $2r/n_i\le(2r/n_0)2^{-\min(i,j)/8}$, (P2) gives $D\ge2^{-\min(i,j)/8}/200$, so
$2mD^2\ge n_iD^2\ge n_02^{7i/4}/40000$. Therefore
$$\sum_{i\ne j}|\bar\Delta^r_{w_j}F_i(x_j)|\le w_j^r\sum_{i}2h_iw_i^{-r}\|\psi^{(r)}\|e^{-n_02^{7i/4}/40000}=\kappa Sw_j^r,\quad
S:=2\|\psi^{(r)}\|w_0^{2\alpha-r}\sum_{i\ge1}2^{i(r-2\alpha)}e^{-n_02^{7i/4}/40000}<\infty .$$
*Main term.* The stencil of $\bar\Delta^r_{w_j}$ at $x_j$ has only its middle point in $\{\psi_j>0\}$, so
$\bar\Delta^r_{w_j}\psi_j(x_j)=(-1)^{r/2}\binom r{r/2}$; by (B2) and (P1), $|\bar\Delta^r_{w_j}(B_{n_j}\psi_j-\psi_j)(x_j)|\le2^r\|\psi''\|/(8n_0w_0^2)\le\frac12$.
Hence $|\bar\Delta^r_{w_j}f(x_j)|\ge h_j(\binom r{r/2}-\frac12)-\kappa Sw_j^r\ge h_j$ for $j\ge j_1$, where $Sw_{j_1}^{r-2\alpha}\le\frac12$.
*Conclusion.* By 4.1, Lemma I applies with $F=f$, $\beta=2\alpha$, $A=\kappa A'$ ($x_j\in[1/4,3/4]$, $w_j\le1/(4r)$). Choose $\lambda\in(0,1]$ with
$C_IA'\lambda^{r-2\alpha}\le2^{-2\alpha-1}$ and let $k\ge k_1:=\lceil\lambda/w_{j_1}\rceil+1$. Let $j=\min\{i:w_i\le\lambda/k\}$; then $j>j_1$ and
$\lambda/(2k)<w_j\le\lambda/k$. So
$\kappa(\lambda/2k)^{2\alpha}\le h_j\le|\bar\Delta^r_{w_j}f(x_j)|\le2^rE_k(f)+C_I\kappa A'w_j^rk^{r-2\alpha}\le2^rE_k(f)+C_I\kappa A'\lambda^rk^{-2\alpha}$, whence
$E_k(f)\ge\kappa\lambda^{2\alpha}2^{-2\alpha-1-r}k^{-2\alpha}=:c'k^{-2\alpha}$ for $k\ge k_1$; for $1\le k<k_1$, $E_k(f)\ge E_{k_1}(f)\ge c'k_1^{-2\alpha}k^{-2\alpha}$.
So $ck^{-2\alpha}\le E_k(f)\le Ck^{-2\alpha}$ for all $k\ge1$, and (B_α) fails ($\sum_kk^{2\alpha-1}E_k\ge c\sum1/k$).

### 4.3 The factory: (U_α) holds
*Upper majorants of one bump ("dilated max").* For $n=2^\ell$, $\ell\ge2$: $A_n:=(1-2n^{-2})^{-1}$, $R_n:=\lceil2\sqrt{n\ln n}\rceil$;
$\prod_{\ell\ge2}A_{2^\ell}\le\exp(\sum_{\ell\ge2}\frac{2\cdot4^{-\ell}}{1-1/8})\le e^{0.2}<\frac32$. For each $j$, with $\nu_j=\log_2n_j$, define vectors
$d^{(j,\ell)}\in[0,\infty)^{2^\ell+1}$, $2\le\ell\le\nu_j$:
$$d^{(j,\nu_j)}_k=h_j\psi_j(k/n_j),\qquad d^{(j,\ell)}_i=A_{2^\ell}\max\{d^{(j,\ell+1)}_k:0\le k\le2^{\ell+1},\ |k-2i|\le R_{2^\ell}\}\quad(\ell<\nu_j),$$
$\Phi_j^{(2^\ell)}:=\sum_id^{(j,\ell)}_ip_{2^\ell,i}$ (so $\Phi_j^{(n_j)}=F_j$), and $\Phi_j^{(1)}=\Phi_j^{(2)}:\equiv c_j:=\max_id^{(j,2)}_i$.

**Lemma M.** (a) $\Phi_j^{(n)}\succeq_{2n}\Phi_j^{(2n)}$ for $n=2^\ell<n_j$. (b) all coefficients are in $[0,c_j]$ and $c_j\le\frac32h_j$.
(c) $d^{(j,\ell)}_i=0$ unless $|i/2^\ell-x_j|<\rho_{j,\ell}\le w_j+C_\rho\sqrt{\ell2^{-\ell}}$ ($C_\rho$ absolute). (d) For $\ell\ge2$ and
$|p-x_j|>\rho_{j,\ell}$: $\Phi_j^{(2^\ell)}(p)\le2c_je^{-2^{\ell+1}(|p-x_j|-\rho_{j,\ell})^2}$.
*Proof.* (a) $\ell\ge2$: by T3 the $k$-th degree-$2n$ coefficient of $\Phi^{(n)}_j$ is $\sum_iH_{2n,n}(k,i)d^{(j,\ell)}_i\ge A_nd^{(j,\ell+1)}_k\,\mathbb P(|2I-k|\le R_n)$,
$I\sim H_{2n,n}(k,\cdot)$ (a sample of size $n$ from $2n$ items, $k$ marked). T7: $\mathbb P(|2I-k|>R_n)\le2e^{-R_n^2/(2n)}\le2n^{-2}$, so the
coefficient is $\ge d^{(j,\ell+1)}_k$. $\ell=1$: $c_j\ge d^{(j,2)}_i$ for all $i$; $\ell=0$: equal constants. (b) $\max d^{(j,\ell)}\le A_{2^\ell}\max d^{(j,\ell+1)}$
and $\max d^{(j,\nu_j)}\le h_j$. (c) By downward induction, $\rho_{j,\ell}=w_j+\sum_{m=\ell}^{\nu_j-1}R_{2^m}/2^{m+1}$, and
$R_n/(2n)\le\sqrt{\ln n/n}+1/(2n)$; $\sum_{m\ge\ell}\sqrt{m2^{-m}}\le\sqrt{\ell2^{-\ell}}\sum_{i\ge0}\sqrt{1+i}\,2^{-i/2}$ and $\sum_{m\ge\ell}2^{-m-1}\le\sqrt{\ell2^{-\ell}}$.
(d) $\Phi^{(n)}_j(p)\le c_j\mathbb P(|X/n-x_j|<\rho)\le c_j\mathbb P(|X/n-p|>|p-x_j|-\rho)$, $X\sim\mathrm{Bin}(n,p)$, and T7. $\square$

*Global approximants* (dyadic $n=2^\ell$, $\ell\ge0$):
$$g_n:=\tfrac12+\sum_{j:\,n_j\le n}F_j,\qquad h_n:=g_n+\sum_{j:\,n_j>n}\Phi^{(n)}_j\qquad(\text{coefficientwise convergent by M(b)}).$$
* (i): each $j$ contributes to $a(n,k)$ at most $h_j$ (if $n_j\le n$) or to $b-a$ at most $\frac32h_j$ (if $n_j>n$), never both; so
  $\frac12\le a\le b\le\frac12+\frac32\sum_jh_j\le1$ by (P3).
* (iii): $f-g_n=\sum_{n_j>n}F_j\ge0$; $h_n-f=\sum_{n_j>n}(\Phi_j^{(n)}-F_j)\ge0$ since by M(a) $\Phi^{(n)}_j-F_j$ is a telescoping sum of
  elements of $\mathcal B^+_{2m}\subset\mathcal B^+_{n_j}$ (T3).
* dyadic consistency: $g_{2n}-g_n=\sum_{n<n_j\le2n}F_j\in\mathcal B^+_{2n}$ and
  $h_n-h_{2n}=\sum_{n_j>2n}(\Phi_j^{(n)}-\Phi_j^{(2n)})+\sum_{n_j=2n}(\Phi_j^{(n)}-F_j)\in\mathcal B^+_{2n}$ by M(a).

Lemma F (levels $2^\ell$, $\ell\ge0$) gives (i), (iii), (iv) for all $n$, with $h_n-g_n=h_{2^\ell}-g_{2^\ell}$ for $2^\ell\le n<2^{\ell+1}$, and
$h_n-g_n\le\frac32\sum_{n_j>n}h_j\to0$ uniformly. T2 and T1(b) give a factory with $\mathbb P_p(N>n)\le(h_n-g_n)(p)+2^{1-n}$. With
$C_\alpha=2^{|\alpha-1|}$,
$$\sum_{n\ge1}n^{\alpha-1}(h_n-g_n)(p)\le C_\alpha\sum_{\ell\ge0}2^{\ell\alpha}(h_{2^\ell}-g_{2^\ell})(p)=C_\alpha\sum_jS_j(p),\qquad S_j(p):=\sum_{\ell<\nu_j}2^{\ell\alpha}\Phi^{(2^\ell)}_j(p).$$

**Lemma N (one bump).** There is $C_N=C_N(\alpha)$ with $S_j(p)\le C_N\kappa'$ for all $p$, and $S_j(p)\le C_N\kappa'(n_jd^2)^{-\alpha}\ln^\alpha(e/d)$ if
$d:=|p-x_j|\ge4w_j$.
*Proof.* Always $S_j\le\frac32h_j\sum_{\ell<\nu_j}2^{\ell\alpha}\le\frac32h_jn_j^\alpha/(2^\alpha-1)$. Let $d\ge4w_j$. For $\ell\ge2$ with $\rho_{j,\ell}<d/2$, M(d) gives
$\Phi^{(2^\ell)}_j(p)\le2c_je^{-2^\ell d^2/2}$, and $\sum_{\ell\in\mathbb Z}2^{\ell\alpha}e^{-2^\ell d^2/2}\le\Gamma_\alpha d^{-2\alpha}$ with
$\Gamma_\alpha:=\sup_{t>0}\sum_{\ell\in\mathbb Z}(2^\ell t)^\alpha e^{-2^\ell t/2}<\infty$. The remaining $\ell$ are $\ell\le1$, or $\ell\ge2$ with
$C_\rho\sqrt{\ell2^{-\ell}}\ge d/2-w_j\ge d/4$, i.e. $2^\ell/\ell\le X:=16C_\rho^2d^{-2}$; since $2^\ell/\ell\ge2^{\ell/2}$ for $\ell\ge4$, these satisfy
$2^\ell\le\max\{16,2X\log_2X\}\le C d^{-2}\ln(e/d)$, so their contribution is $\le c_j(1-2^{-\alpha})^{-1}(Cd^{-2}\ln(e/d))^\alpha$. With
$c_j\le\frac32\kappa'n_j^{-\alpha}$ both parts are $\le C_N\kappa'(n_jd^2)^{-\alpha}\ln^\alpha(e/d)$. $\square$

*Summing over bumps.* For any $p$, at most one $j$ has $d_j:=|p-x_j|<2^{-j/8}/200$ (two such $i<j$ would give
$|x_i-x_j|<2^{-i/8}/100$). For every other $j$: $d_j\ge2^{-j/8}/200\ge4w_j$ (as $w_0\le1/800$), $n_jd_j^2\ge n_02^{7j/4}/40000$ and
$\ln(e/d_j)\le7+j$. Hence
$$\sum_jS_j(p)\le C_N\kappa'\Bigl(1+\sum_{j\ge1}(n_02^{7j/4}/40000)^{-\alpha}(7+j)^\alpha\Bigr)<\infty\quad\text{uniformly in }p,$$
so $\sup_p\sum_nn^{\alpha-1}\mathbb P_p(N>n)<\infty$, i.e. (U_α) (moment identity). Together with 4.2: (U_α) holds, $E_k(f)\asymp k^{-2\alpha}$,
(B_α) fails. $\square$

*Remark (why this works and I1's method cannot).* At each degree $n$ the gap is $\asymp h_j$ only within $\approx\sqrt{\ln n/n}$ of the
not-yet-resolved bumps; a given $p$ sees $\asymp n_j^\alpha h_j=\kappa'$ from at most one bump and a summable amount from the
others. The uniform tail is not small: in this construction $\sup_p(h_n-g_n)(p)\ge\Phi^{(n)}_j(x_j)\gtrsim h_j\asymp n^{-\alpha}$ for the bump
with $n_j\in(n,4n]$ whenever such a $j$ exists (by M(a) and (iii), $\Phi^{(n)}_j\ge F_j$, and $F_j(x_j)\ge h_j/2$ by (B2), (P1)), so
$\sum_nn^{\alpha-1}\sup_p(h_n-g_n)(p)=\infty$ here: the supremum and the sum cannot be interchanged.

---

## 5. I4 — VALID

Let $0<\alpha<1$. Let $f_1$ be the function of §4 for this $\alpha$; by §4, $f_1$ has (U_α) and $c_1k^{-2\alpha}\le E_k(f_1)\le C_1'k^{-2\alpha}$ for
$k\ge1$, and $E_0(f_1)\ge E_1(f_1)\ge c_1$. With $u=|x-\frac12|^{2\alpha}$, $E_k(u)\le A_0k^{-2\alpha}$ ($k\ge1$, §3.1) and $E_0(u)=2^{-2\alpha-1}$. Take
$$c:=\min\{c_1/A_0,\ c_12^{2\alpha+1},\ 2^{2\alpha-2}\}\in(0,2^{2\alpha-1}),\qquad f_0=\tfrac12+cu .$$
Then $E_k(f_0)=cE_k(u)\le c_1k^{-2\alpha}\le E_k(f_1)$ for $k\ge1$, and $E_0(f_0)=c2^{-2\alpha-1}\le c_1\le E_0(f_1)$; $E_k(f_0)\asymp k^{-2\alpha}$ (§3.1),
and $f_0$ fails (U_α) (§3.3). If a property $\mathcal C$ of sequences characterised (U_α) (i.e. $f$ has (U_α) iff $(E_k(f))_k\in\mathcal C$, for
all continuous $f:[0,1]\to(0,1)$), then: if $\mathcal C$ is closed under termwise decrease, $(E_k(f_1))\in\mathcal C$ forces
$(E_k(f_0))\in\mathcal C$; if $\mathcal C$ is invariant under $\asymp$, the same follows from $E_k(f_0)\asymp E_k(f_1)$. Either way $f_0$ would have
(U_α) — contradiction. (Examples of such $\mathcal C$: (B_α); $E_k=O(\varepsilon_k)$; $\sum_k\phi(k)E_k<\infty$ with $\phi\ge0$.) $\square$

Remark: I4 is restricted to $\alpha<1$ only through I3. (For $\alpha\ge1$ the analogue would need a cusp of order $2\alpha\ge2$ that is
not a polynomial, e.g. $|x-\frac12|^{2\alpha}$ with $2\alpha\notin2\mathbb N$, and Step 1 of §3.3 with derivatives of order $r>2\alpha$; not
attempted here.)

---

## 6. Numerics (evidence only; `code_blind/`)

* `check_lemmaK_hyp.py`: Lemma K for $P=T_m(2x-1)$, $m\le12$, $n=4m^2$, exact rational coefficients: $\max_k|c^{(n)}_k(P)|$ rises to
  $1.133\approx e^{1/8}$ (bound $2$), $\max_k|c_k-P(k/n)|\approx0.14$ (bound $1$); 40 random integer polynomials ($m\le9$): worst ratio
  $1.018$. Exact hypergeometric tails $\max_k\mathbb P(|2I-k|>R_n)$ for $n=4,\dots,1024$: $\le5.7\cdot10^{-8}$, far below $2n^{-2}$.
  (The value $e^{1/8}=e^{m^2/(2n)}$ matches the heuristic that $B_n^{-1}$ acts on degree-$m$ polynomials like the multiplier $e^{m^2/(2n)}$.)
* `check_dilated_max.py`: one bump ($\alpha=0.6$, $n_*=4096$, $w=2/\sqrt{n_*}$, $x_0=0.43$): the dilated-max chain satisfies the
  consistency of Lemma M(a) at every level and coefficient (minimum ratio $1.0$, floating point); maximal coefficient $\le1.19h$
  (Lemma M(b): $\le1.5h$); the per-bump moment sum $S(p)$ is $4.44$ at the bump ($h n_*^\alpha=2.30$) and decreases to $0.83$ at
  distance $0.47$ — bounded as Lemma N asserts, with slow decay at this moderate degree because of the $\sqrt{\ln n/n}$ spreading.

---

## 7. Notes for the coordinator

* Blindness respected; I could not compare with `constructor_A.md` (forbidden). My routes, for comparison by whoever may read both:
  I1 — Lemma K via $B_n^{-1}$ on $\Pi_m$ (Neumann series from $\|B_nP-P\|\le2m^2\|P\|/n$), dyadic levels $K4^j$, constant gaps $8T_j$.
  I2 — $f=\frac12+\sum_jh_jB_{n_j}\psi_j$ with $h_j=\kappa w_j^{2\alpha}$, $n_j\asymp w_j^{-2}$, centres $x_j=\frac12-2^{-j/8}/8$; lower approximants
  are partial sums; upper approximants use "dilated-max" majorants (Lemma M) spreading by $\sqrt{\ln n/n}$ per dyadic step;
  $E_k$ lower bound via an inverse (Bernstein-type) estimate (Lemma I) at the centre of the bump of width $\asymp1/k$.
  I3 — obstruction on the **upper** approximants at the minimum of the cusp: $h_n''\lesssim n^{1-\alpha}$ on $[\frac14,\frac34]$
  (Lemma L, by Lorentz or by the direct argument), then a second difference at scale $n^{-1/2}$.
* External results used, with the form used: T1/T2 (project paper Prop. 2.4, Lemma 7.4; I re-read their proofs), T3, T4 (only
  as an optional route), T5 Jackson, T6 Bernstein/Markov, T7 Hoeffding (binomial; hypergeometric via his Thm 4). Nothing from
  the unrefereed 2026 preprint is used in any proof (only in a remark).
* Points a hostile auditor should look at: the uniformity in $p$ in Lemma N and the "at most one exceptional bump" count (§4.3);
  the interference estimate in §4.2 (support bookkeeping for $(B_n\psi_i)^{(r)}$); the claim $c^{(n)}_k(P)=(B_n^{-1}P)(k/n)$ in Lemma K.
