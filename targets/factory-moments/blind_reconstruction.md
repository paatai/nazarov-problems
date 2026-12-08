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
| I3 cusp $f_0$ | **VALID** | complete proof §3; uses Lorentz's inequality (HNP Result 11) for $r=1,2$, applied to $G\cdot(4x(1-x))^{\lceil\alpha\rceil}$; the obstruction is on the **upper** approximants at the cusp. |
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

*Remarks.* (1) Only $\sum_j4^{j\alpha}e_j<\infty$ was used, which is equivalent to (B_α). (2) The proof is uniform-in-$p$ by design (the
gap is a constant at each degree); this is exactly why it cannot go beyond (B_α), and I2 shows that spatially non-uniform gaps can.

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
$\Delta_N^\gamma\le(16/3)^{|\gamma|/2}N^{-\gamma/2}$ for every real $\gamma$, and $|P^{(r)}|\le K_r4^\alpha(16/3)^{|\alpha-r/2|}\varepsilon N^{r/2}$; also $0\le P\le\varepsilon$.
On $[1/4,3/4]$, $G=P\cdot w^{-1}$ with $w^{-1}$ smooth, $|w^{-1}|,|(w^{-1})'|,|(w^{-1})''|\le U_s$; so
$|G''|\le U_s(|P''|+2|P'|+|P|)\le U_s(K_2'+2K_1'+1)\varepsilon N$, and $N\le(1+2s)n$. $\square$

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
