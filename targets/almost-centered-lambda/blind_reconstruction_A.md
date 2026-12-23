Curated by Paata Ivanisvili

# Blind reconstruction A (level 1), target almost-centered-lambda

**Read for this task:** the common rules and `blind_statements_A.md` (md5 635b6c82e1e93f52c9d1ca60e252fab5). Nothing else of this target and none of the excluded files.
**Disclosure.** Earlier in the same night, for other tasks, I had seen three dated lines of `catalog/openness/A2_weights.md` and one paragraph of `catalog/recheck/sweep2_A.md` on the neighbouring problem $\lambda=0$ (the inequality $\|M_0f\|_p\ge(1+\varepsilon)\|f\|_p$ for $p<\frac n{n-2}$, with a sketch by random walks), including the remark that for balls and $p\ge\frac n{n-2}$ a quantitative bound as $\lambda\to0$ was missing. They contain no statement and no proof about the order in $\lambda$; nothing of them is used below.
**Times (PT):** started 22 December 2026, 01:17; first complete version with all proofs on file at 01:23. The proofs were written before any literature search.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 | **VALID**, complete proof | Sections 1–3 |
| Theorem 2 | **VALID**, complete proof | Section 4 |
| Proposition 3 | **VALID**, complete proof | Section 5 |
| Corrections | none | |

**Route.** *Lower bound.* Fix a place and a scale $s$ at which $f\approx t$ varies by a fixed proportion. Average at the smaller scale $r=\kappa\lambda s$. Moving the centre by $\lambda r$ gains, in the mean, at least $c\lambda\frac rs t$ (telescoping: a variation of order $t$ over the distance $s$ is a sum of $\frac s{\lambda r}$ small ones). Replacing $f$ by its centred average costs, in the mean, only $C(\frac rs)^2t$, because the averaging operator is self-adjoint and can be put on a smooth cut-off function. The balance $r\sim\lambda s$ gives a gain $c\lambda^2t$ in the mean. No regularity of $f$ and no potential theory is needed. Then a stopping-scale argument: apart from a small part of $\int f^p$, almost every point has a scale at which $f$ varies; Vitali's lemma on each dyadic level, and a two-sided truncation to add up the levels. *Upper bound.* For a positive superharmonic $u$ and $0<\alpha<1$ one has $M_\lambda(u^\alpha)\le(1+C\lambda^2)u^\alpha$ pointwise (Poisson kernel and Hölder's inequality).

## 1. Conventions

$K=-K$ convex body, $\|\cdot\|=\|\cdot\|_K$, $A_rf(x)=\frac1{|rK|}\int_{x+rK}f$, $|\cdot|^*$ outer measure, $g=M_\lambda f$.

**Affine invariance.** For an invertible linear map $L$ we have $\|x-a\|_K\le\lambda r\iff\|Lx-La\|_{LK}\le\lambda r$, so $M_\lambda^K(f\circ L)=(M^{LK}_\lambda f)\circ L$, and $\|M_\lambda f\|_p^p/\|f\|_p^p$ does not change. Hence we may assume $B\subset K\subset nB$. Then $c_n\le|K|\le C_n$.

Facts used all the time:
* (F1) $g(x)\ge A_rf(x+v)$ if $\|v\|\le\lambda r$ (take $a=x+v$). So $g$ is lower semicontinuous, $g\ge M_0f$, and $g\ge f$ a.e. (Lebesgue).
* (F2) $\int(A_rh)\,\eta=\int h\,A_r\eta$, because $K=-K$.
* (F3) If $\eta\in C_c^\infty$, then $|A_r\eta-\eta|\le\frac12n^2r^2\|D^2\eta\|_\infty$, because $\int_{rK}y\,dy=0$ and $|y|\le nr$ on $rK$.
* (F4) *Vitali.* If the numbers $s_x$, $x\in E$, are bounded, there are countably many disjoint $x_j+s_jK$ ($s_j=s_{x_j}$, $x_j\in E$) with $E\subset\bigcup_j(x_j+5s_jK)$.

## 2. The local lemma

**Lemma 1.** Let $B\subset K\subset nB$, $b\ge1$, $\delta>0$. There is $c_*=c_*(n,b,\delta)>0$ with the following property. Let $0<\lambda\le1$, $0\le f\in L^1_{\rm loc}$, $h=\min(f,b)$, $m=\frac1{|5K|}\int_{5K}h$, and suppose $\frac1{|5K|}\int_{5K}|h-m|\ge\delta$. Then
$$\int_{16nK}\bigl(\min(M_\lambda f,b)-\min(f,b)\bigr)\,dx\ \ge\ c_*\lambda^2 .$$

*Proof.* Let $g_b=\min(M_\lambda f,b)$, so $g_b\ge h$ a.e. Fix once and for all $\eta\in C_c^\infty(\mathbb R^n)$, $0\le\eta\le1$, $\eta=1$ on $15nB\supset15K$, $\operatorname{supp}\eta\subset16nB\subset16nK$. Put $\Gamma=\int\eta(g_b-h)$; it is enough to bound $\Gamma$ from below. Let $0<r\le1$, $\varphi=A_rh$, $V=\int_{5K}|h-m|\ge\delta|5B|$ and $D=\int_{5K}|\varphi-h|$.

*(a) The loss is of second order.* By (F2), (F3) and $0\le h\le b$
$$\Bigl|\int\eta(\varphi-h)\Bigr|=\Bigl|\int h(A_r\eta-\eta)\Bigr|\le\ell r^2,\qquad \ell=\ell(n,b).$$

*(b) If $D$ is large.* By (F1), $g_b\ge\varphi$ (averages of $h$ are at most $b$ and at most those of $f$). So $g_b-h\ge(\varphi-h)_+$ a.e., and by (a)
$$\Gamma\ge\int\eta(\varphi-h)_+=\tfrac12\int\eta|\varphi-h|+\tfrac12\int\eta(\varphi-h)\ge\tfrac12D-\tfrac12\ell r^2 .$$

*(c) If $D$ is small.* Let $\psi(x)=\sup_{\|v\|\le\lambda r}\varphi(x+v)-\varphi(x)\ge0$. By (F1) $g_b\ge\varphi+\psi$, so by (a)
$$\Gamma\ge\int\eta\psi-\ell r^2\ge\int_{15K}\psi-\ell r^2 .$$
If $\|v\|\le\lambda r$, then $\varphi(x+v)-\varphi(x)\le\psi(x)$ and $\varphi(x)-\varphi(x+v)\le\psi(x+v)$, hence $|\varphi(x+v)-\varphi(x)|\le\psi(x)+\psi(x+v)$. Let $w\in10K$ and $N=\lceil\|w\|/(\lambda r)\rceil\le11/(\lambda r)$. Going from $x$ to $x+w$ in $N$ equal steps we stay in $15K$ for $x\in5K$, so
$$\int_{5K}|\varphi(x+w)-\varphi(x)|\,dx\le2N\int_{15K}\psi\le\frac{22}{\lambda r}\int_{15K}\psi .$$
With $m_\varphi=\frac1{|5K|}\int_{5K}\varphi$ we get
$$\int_{5K}|\varphi-m_\varphi|\le\frac1{|5K|}\int_{10K}\int_{5K}|\varphi(x+w)-\varphi(x)|\,dx\,dw\le\frac{22\cdot2^n}{\lambda r}\int_{15K}\psi .$$
On the other hand $\int_{5K}|\varphi-m_\varphi|\ge V-2D$. So, with $\gamma=2^{-n}/22$,
$$\Gamma\ge\gamma\lambda r(V-2D)-\ell r^2 .$$

*(d) Choice of $r$.* Let $r=\kappa\lambda$, $\kappa=\min(1,\frac{\gamma V}{4\ell})$; so $\ell r^2\le\frac14\gamma\kappa V\lambda^2$. If $D<\frac14V$, then (c) gives $\Gamma\ge\frac12\gamma\kappa V\lambda^2-\frac14\gamma\kappa V\lambda^2=\frac14\gamma\kappa V\lambda^2$. If $D\ge\frac14V$, then (b) gives $\Gamma\ge\frac18V-\frac18\gamma\kappa V\lambda^2\ge\frac1{16}V\lambda^2$. As $V\ge\delta|5B|$, both are at least $c_*(n,b,\delta)\lambda^2$. ∎

**Scaled form.** Let $x\in\mathbb R^n$, $s,t>0$, $h=\min(f,bt)$. If the mean oscillation of $h$ over $x+5sK$ is at least $\delta t$, then $\int_{x+16nsK}(\min(M_\lambda f,bt)-\min(f,bt))\ge c_*'\lambda^2t\,|sK|$, $c'_*=c_*/|nB|$. (Apply Lemma 1 to $y\mapsto f(x+sy)/t$; $M_\lambda$ commutes with this change of variables.)

## 3. Proof of Theorem 1

Let $0\le f\in L^p$, $f\ne0$. For $k\in\mathbb Z$ let $t_k=2^k$ and let $E_k$ be the set of $x$ with $t_k<f(x)\le2t_k$ and $\lim_{s\to0}A_sf(x)=f(x)$. For $x\in E_k$ the function $s\mapsto A_sf(x)$ is continuous, tends to $f(x)$ as $s\to0$, and is at most $|sK|^{-1/p}\|f\|_p\to0$ as $s\to\infty$. So we can choose $s_x>0$ with
$$A_{s_x}f(x)=\tfrac14f(x)\in(\tfrac14t_k,\tfrac12t_k],\qquad|s_xK|\le(4\|f\|_p/t_k)^p .$$
Let $C_0\ge1$ and $\delta\le5^{-n}/64$ be constants, to be chosen depending on $n,p$, and $h_k=\min(f,C_0t_k)$. We divide $E_k$ into three parts.

**Step 1: spikes.** $S_k=\{x\in E_k:\int_{x+s_xK}(f-C_0t_k)_+>\frac12\int_{x+s_xK}f\}$. By (F4) there are disjoint $B_j=x_j+s_jK$, $x_j\in S_k$, with $|S_k|^*\le5^n\sum|B_j|$, and $|B_j|\le\frac4{t_k}\int_{B_j}f\le\frac8{t_k}\int_{B_j}(f-C_0t_k)_+$. So $|S_k|^*\le\frac{8\cdot5^n}{t_k}\int_{\{f>C_0t_k\}}f$, and since $p>1$
$$\sum_k(2t_k)^p|S_k|^*\le8\cdot5^n2^p\int f\sum_{t_k<f/C_0}t_k^{p-1}\,dx\le\frac{8\cdot5^n2^p}{1-2^{1-p}}\,C_0^{1-p}\int f^p\le\tfrac14\int f^p,$$
if $C_0=C_0(n,p)$ is large.

If $x\in E_k\setminus S_k$, then $\frac18t_k<A_{s_x}h_k(x)\le\frac12t_k$.

**Step 2: flat points.** Let $F_k$ be the set of $x\in E_k\setminus S_k$ for which the mean oscillation $\frac1{|5s_xK|}\int_{x+5s_xK}|h_k-m_x|$, $m_x$ the mean of $h_k$ over $x+5s_xK$, is less than $\delta t_k$. For such $x$, $|A_{s_x}h_k(x)-m_x|\le5^n\delta t_k\le\frac1{64}t_k$, hence $\frac7{64}t_k\le m_x\le\frac{33}{64}t_k$. Choose disjoint $B_j=x_j+s_jK$, $x_j\in F_k$, with $F_k\subset\bigcup5B_j$, where $5B_j=x_j+5s_jK$.
On $E_k$ we have $h_k\ge t_k$, so $|h_k-m_{x_j}|\ge\frac14t_k$ on $E_k\cap5B_j$, and Chebyshev's inequality gives $|E_k\cap5B_j|\le4\delta|5B_j|$. Where $f<\frac1{32}t_k$ we have $|h_k-m_{x_j}|\ge\frac1{16}t_k$, so $|B_j\cap\{f<\frac1{32}t_k\}|\le16\delta|5B_j|\le\frac14|B_j|$, and $|B_j|\le2|B_j\cap\{f\ge\frac1{32}t_k\}|$. Therefore
$$|F_k|^*\le\sum_j|E_k\cap5B_j|\le4\cdot5^n\delta\sum_j|B_j|\le8\cdot5^n\delta\,|\{f\ge\tfrac1{32}t_k\}|,$$
$$\sum_k(2t_k)^p|F_k|^*\le8\cdot5^n2^p\delta\int\sum_{t_k\le32f}t_k^p\,dx\le\frac{8\cdot5^n2^p32^p}{1-2^{-p}}\,\delta\int f^p\le\tfrac14\int f^p,$$
if $\delta=\delta(n,p)$ is small. (In words: where $f$ is almost constant on $x+5s_xK$, with a value about half of $t_k$ or less, the level set $E_k$ occupies only a small part, and this part is paid by the large set where $f$ is about that value.)

**Step 3: the other points.** Let $G_k=E_k\setminus(S_k\cup F_k)$. Since $\int f^p\le\sum_k(2t_k)^p|E_k|$, Steps 1 and 2 give
$$\sum_k(2t_k)^p|G_k|^*\ge\tfrac12\int f^p. \tag{1}$$
For $x\in G_k$ the scaled form of Lemma 1 ($b=C_0$, $t=t_k$, $s=s_x$) gives
$$\int_{x+16ns_xK}\bigl(\min(g,C_0t_k)-\min(f,C_0t_k)\bigr)\ge c'_*\lambda^2t_k|s_xK| . \tag{2}$$

**Step 4: the gain is on the right level.** Let $x\in G_k$ and $y\in x+16ns_xK$. Then $x+s_xK\subset y+(16n+1)s_xK$, so
$$g(y)\ge A_{(16n+1)s_x}f(y)\ge(16n+1)^{-n}A_{s_x}f(x)\ge2a_k,\qquad a_k=c_1t_k,\quad c_1=\tfrac18(16n+1)^{-n}.$$
Put $b_k=C_0t_k$, $T_k(u)=\min(\max(u,a_k),b_k)$. We claim $T_k(g)-T_k(f)\ge\frac{a_k}{b_k}\bigl(\min(g,b_k)-\min(f,b_k)\bigr)$ at $y$ (if $g(y)\ge f(y)$). If $f(y)\ge a_k$, the left side is equal to $\min(g,b_k)-\min(f,b_k)$. If $f(y)<a_k$, the left side is at least $2a_k-a_k=a_k$, and the bracket is at most $b_k$.

**Step 5: summation.** Choose by (F4) disjoint bodies $x_j+16ns_jK$, $x_j\in G_k$, with $|G_k|^*\le(80n)^n\sum_j|s_jK|$. By (2) and Step 4, since $T_k(g)\ge T_k(f)$ a.e.,
$$\int\bigl(T_k(g)-T_k(f)\bigr)\ge\frac{c_1}{C_0}\,c_*'\lambda^2t_k\sum_j|s_jK|\ge c_2\lambda^2t_k|G_k|^* .$$
Multiply by $t_k^{p-1}$ and sum. By (1) the right side is at least $2^{-p-1}c_2\lambda^2\int f^p$. For the left side write $T_k(g)-T_k(f)=\int_f^g1_{(a_k,b_k)}(u)\,du$ and use
$$\sum_kt_k^{p-1}1_{(a_k,b_k)}(u)\le\sum_{t_k<u/c_1}t_k^{p-1}\le\frac{c_1^{1-p}}{1-2^{1-p}}\,u^{p-1};$$
so the left side is at most $C_3\int\int_f^gu^{p-1}du\,dx=\frac{C_3}p\int(g^p-f^p)$. Hence $\int g^p-\int f^p\ge c\lambda^2\int f^p$ with $c=c(n,p)>0$. ∎

*Remarks.* (i) $p>1$ is used only in Step 1 (and for the geometric sums). (ii) For $p=1$ and $p=\infty$ there is nothing to prove or the statement is false ($\|M_\lambda f\|_\infty=\|f\|_\infty$), so $c(n,p)\to0$ as $p\to\infty$. (iii) The proof gives a local statement: near almost every place where $f$ is neither spiky nor flat the gain is at least $c\lambda^2$ in proportion.

## 4. Proof of Theorem 2

*Lower bound.* By Theorem 1, $\|M_\lambda f\|_p\ge(1+c\lambda^2)^{1/p}\|f\|_p$, and $(1+cy)^{1/p}\ge1+((1+c)^{1/p}-1)y$ for $0\le y\le1$ by concavity.

*Upper bound.* $M_\lambda$ is now the operator for Euclidean balls.

**Lemma 2.** Let $n\ge3$, let $u>0$ be continuous and superharmonic on $\mathbb R^n$, $0<\alpha<1$. Then $M_\lambda(u^\alpha)\le(1+C\lambda^2)u^\alpha$ on $\mathbb R^n$ for $0<\lambda\le1$, $C=C(n,\alpha)$.

*Proof.* Let $B(a,R)$ be a ball and $|x-a|=\rho\le\lambda R$. If $\lambda>\frac14$, then $B(a,R)\subset B(x,2R)$, and by Jensen's inequality and superharmonicity the mean of $u^\alpha$ over $B(a,R)$ is at most $2^n\frac1{|B(x,2R)|}\int_{B(x,2R)}u^\alpha\le2^nu(x)^\alpha\le(1+16\cdot2^n\lambda^2)u(x)^\alpha$. Let $\lambda\le\frac14$; by translation and scaling $a=0$, $R=1$, so $|x|=\rho\le\frac14$; we may assume $\rho>0$, since for $\rho=0$ the mean is at most $u(x)^\alpha$.

Let $2\rho\le s\le1$, $\sigma_s$ the normalized surface measure on $\{|y|=s\}$, and
$$P(y)=\frac{s^{n-2}(s^2-\rho^2)}{|x-y|^n}\qquad(|y|=s)$$
the Poisson kernel for the point $x$. Then $\int P\,d\sigma_s=1$ and $\int uP\,d\sigma_s\le u(x)$, because $u$ is superharmonic. Since $s-\rho\le|x-y|\le s+\rho$ and $\rho/s\le\frac12$, we have $P=1+e$ with $|e|\le C_n\rho/s$, $1+e\ge c_n>0$ and $\int e\,d\sigma_s=0$. By Hölder's inequality with the exponents $\frac1\alpha$, $\frac1{1-\alpha}$, and with $\beta=\frac\alpha{1-\alpha}$,
$$\int u^\alpha d\sigma_s=\int(uP)^\alpha P^{-\alpha}d\sigma_s\le\Bigl(\int uP\,d\sigma_s\Bigr)^\alpha\Bigl(\int P^{-\beta}d\sigma_s\Bigr)^{1-\alpha}\le u(x)^\alpha\Bigl(1+C\frac{\rho^2}{s^2}\Bigr),$$
because $(1+e)^{-\beta}\le1-\beta e+C_{n,\beta}e^2$. For the small ball, $B(0,2\rho)\subset B(x,3\rho)$ and Jensen's inequality give
$$\frac1{|B(0,2\rho)|}\int_{B(0,2\rho)}u^\alpha\le\Bigl(\bigl(\tfrac32\bigr)^n\frac1{|B(x,3\rho)|}\int_{B(x,3\rho)}u\Bigr)^\alpha\le\bigl(\tfrac32\bigr)^nu(x)^\alpha .$$
Together
$$\frac1{|B(0,1)|}\int_{B(0,1)}u^\alpha\le u(x)^\alpha\Bigl[(2\rho)^n\bigl(\tfrac32\bigr)^n+\int_{2\rho}^1ns^{n-1}\Bigl(1+C\frac{\rho^2}{s^2}\Bigr)ds\Bigr]\le u(x)^\alpha\bigl[1+(3\rho)^n+\tfrac{Cn}{n-2}\rho^2\bigr]\le(1+C'\rho^2)u(x)^\alpha ,$$
where $n\ge3$ was used twice. As $\rho\le\lambda$, this proves the lemma. ∎

Let $p>\frac n{n-2}$. Choose $\alpha\in(0,1)$ with $\alpha(n-2)p>n$, and $u(x)=(1+|x|^2)^{-(n-2)/2}$; $\Delta u=-n(n-2)(1+|x|^2)^{-(n+2)/2}<0$. Then $f=u^\alpha\in L^p$ and $\|M_\lambda f\|_p\le(1+C\lambda^2)\|f\|_p$. So $\varepsilon^*_{\rm ball}(n,p,\lambda)\le C\lambda^2$ with $C=C(n,p)$. ∎

## 5. Proof of Proposition 3

*Lower bound:* Theorem 1, as in Section 4. *Upper bound.* Let $p=\frac n{n-2}$, $u=\min(1,|x|^{2-n})$, which is superharmonic, and $u_R=u1_{\{|x|<R\}}$, $R\ge2$. With $\omega=|S^{n-1}|$, $\int u_R^p=|B|+\omega\log R$, because $(n-2)p=n$.

If $|x-a|\le\lambda r$, then $B(a,r)\subset B(x,(1+\lambda)r)$, so the mean of $u$ over $B(a,r)$ is at most $(1+\lambda)^n$ times the mean over $B(x,(1+\lambda)r)$. Hence $M_\lambda u_R\le M_\lambda u\le(1+\lambda)^nu$ everywhere.

If $|x|\ge2R$ and $B(a,r)$, $|x-a|\le\lambda r$, meets $B(0,R)$, then $|x|<R+(1+\lambda)r\le\frac12|x|+2r$, so $r>\frac14|x|$ and the mean of $u_R$ over $B(a,r)$ is at most $C_n|x|^{-n}\int u_R\le C_nR^2|x|^{-n}$. So $\int_{|x|\ge2R}(M_\lambda u_R)^p\le C_nR^{2p}R^{n-np}=C_n$.

Together $\int(M_\lambda u_R)^p\le(1+\lambda)^{np}(|B|+\omega\log2R)+C_n$. Divide by $\int u_R^p$ and let $R\to\infty$: $(1+\varepsilon^*_{\rm ball})^p\le(1+\lambda)^{np}$. ∎

## 6. Tests

Code and logs in `code_blind_A/`. Sanity checks only, not part of the proofs. Counterexamples were looked for first: thin bodies (excluded by affine invariance), spikes, fast oscillation, functions that vary slowly over many scales, indicators of balls, powers $|x|^{-\beta}$ near the critical exponents.

* `local_lemma.py` ($n=1$, $K=[-1,1]$): the quantity $\Gamma b/(\lambda^2V^2)$ of Lemma 1 stays bounded below for $\lambda=0.4,\dots,0.05$ for smooth, discontinuous, oscillating and random functions. For $1-((x-c)/a)^2$ it converges to the value given by the second order expansion (computed 312 281 and 21 431 at $\lambda=0.05$; limits 318 505 and 21 938), so the order $\lambda^2$ of the local gain is right.
* `radial_tests.py` ($n=3$, balls, radial non-increasing $f$, exact formula for the means).
  *Upper bound:* for $f=(1+|x|^2)^{-\beta/2}$, $p=4$, $\max(M_\lambda f/f-1)/\lambda^2$ tends to $\frac{\beta(n+2)}{2(n-2-\beta)}$ (computed at $\lambda=0.01$: 9.87, 16.9, 40.3 for $\beta=0.8,0.875,0.95$; limits 10, 17.5, 47.5).
  *Lower bound:* minimizing $\|M_\lambda f\|_p^p/\|f\|_p^p-1$ over radial profiles for $p=4$ gives $29.65\lambda^2$ and $29.92\lambda^2$ at $\lambda=0.0125$ and $0.00625$; the minimizers approach the power $|x|^{-n/p}$, for which the limit is $30\lambda^2$. For $\lambda\ge0.05$ indicator-like functions are better, and the ratio is at least $1.3\lambda^2$.
  *$p=2<3$:* the smallest ratio found is much larger than $\lambda^2$ (0.42, 0.20, 0.13 at $\lambda=0.2,0.05,0.0125$).

**Remark on the endpoint (not claimed in the statements, not proved here).** For $p=\frac n{n-2}$ the same minimization gives $1.22\lambda$ and $1.37\lambda$ at $\lambda=0.025$ and $0.0125$, while the ratio divided by $\lambda^2$ doubles. This suggests that the order at the endpoint is $\lambda$, that is, that the upper bound of Proposition 3 is sharp. A heuristic reason: with the radius $r(x)=(\mu/f(x))^{1/(n-2)}$ the weight $f^{p-1}r^2$ is constant exactly for $p=\frac n{n-2}$, so the second order loss $\int f^{p-1}r^2\Delta f$ vanishes, and only the gain of order $\lambda$ remains.

## 7. Literature

Searched on 22 December 2026 from 01:34 PT, after the proofs were on file (01:23 PT). No result from a web copy of this repository was opened or seen.

* **Known (qualitative form of Theorem 1).** P. Ivanisvili, B. Jaye, F. Nazarov, *Lower bounds for uncentered maximal functions in any dimension*, Int. Math. Res. Not. IMRN 2017, no. 8, pp. 2464 ff., DOI 10.1093/imrn/rnw106, arXiv:1602.05895, Theorem 1: for every $p\in(1,\infty)$, $\lambda\in(0,1]$ and every $K$ there is $A(n,p,\lambda)>1$ with $\|M_\lambda f\|_p\ge A(n,p,\lambda)\|f\|_p$. The authors write that the dependence on $\lambda$ in their argument "is essentially qualitative, as we rely on a compactness argument", and they give the function $\min(|x|^{2-n},1)$ for $\lambda=0$, $p>\frac n{n-2}$.
* S. Zbarsky, arXiv:1908.08487 (centred operator, fixed points, all bodies); P. Ivanisvili, S. Zbarsky, arXiv:1807.04399, and F. J. Pérez Lázaro, arXiv:1908.08425 (centred operator on the line); W.-Y. Pan, X.-H. Dong, arXiv:2210.00526, and W.-Y. Pan, arXiv:2211.15147 (uncentred operator on metric measure spaces, fixed points); A. K. Lerner, arXiv:2601.19272 (restricted reverse weak type; there $\lambda$ is another parameter). None treats the dependence on $\lambda$.
* Searches: arXiv (11 queries: almost centred, uncentred lower bounds, fixed points, bounded below, authors), works citing the first paper (8), Zbarsky (2 and 4), Martín–Soria 2004 (6); web (2 queries).

**Verdict.** The existence of a positive constant for each $\lambda$ is known. The quantitative bound $1+c\lambda^2$ (Theorem 1), its sharpness for balls (Theorem 2) and the endpoint bounds (Proposition 3) were not found: new as far as I can tell.
