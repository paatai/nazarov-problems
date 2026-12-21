# Constructor A — target `bang-degree` (N145 main; N143, N144 secondary)

Curated by Paata Ivanisvili

Status log (2026-12-21, UTC):
- v0 (07:15): readings and plan.
- v1 (07:22): §4, N145 results.
- v2 (07:40): §4bis (Remark 4.10, numerics) and §5 (N143, N144).
- v3 (07:42): §6 (literature) and §7 (sheet changes).
- v4 (07:50): Lemma 4.12 and Theorem 4.13. The lower bound now holds with no regularity beyond $A(j)/j\to\infty$; §6 and §7
  are updated.

Later additions carry their own time stamps.

## 0. Source definitions (quoted from [NSV], arXiv:math/0208233v2, file `version7.tex`, §1)

- Class (1.2): "Given closed interval $J\subset\mathbb R$ and given a sequence of positive numbers $\{M_j\}$, introduce the class
  $\mathcal C_{\{M_j\}}(J)$ of $C^\infty(J)$-functions such that $\|f^{(j)}\|_J\le M_j$, $j\in\mathbb Z_+$."
- (1.3): "We assume that the sequence $\{M_j\}$ is logarithmically convex, that is $M_j^2\le M_{j-1}M_{j+1}$, $j\in\mathbb N$."
- (1.4): "A convenient way to generate logarithmically convex sequences is to fix a non-decreasing function
  $A:[1,\infty)\to(0,\infty)$ and set $M_j=M_{j-1}A(j)$, $j\ge1$. Rescaling the argument of $f$ and multiplying $f$ by a constant,
  we can always assume that $f$ is defined on the interval $J=[0,1]$ and that $M_0=1$. Usually, we shall keep this normalization
  and denote the normalized Denjoy-Carleman classes by $\mathcal C_A([0,1])$."
- Definition: "The Bang degree $\mathfrak n_f$ of the function $f\in\mathcal C_A([0,1])$ is the largest integer $N$ such that
  $\sum_{\log\|f\|^{-1}_{[0,1]}<j\le N} \frac{M_{j-1}}{M_j} < e$ (1.6). If the set of positive integers $N$ satisfying (1.6) is
  unbounded, then we set formally $\mathfrak n_f=+\infty$."
- Finite smoothness: "if $f\in C^m([0,1])$, then we simply put $A(j)=+\infty$ starting with $j=m+1$."
- Regularity (only place a regularity condition appears): "We say that the class $\mathcal C_A([0,1])$ is regular if the supremum
  $\gamma:=\sup_{s\ge1} sA'(s)/A(s)$ is finite. For example, the real analytic class ($A(s)=s$) and the logarithmic classes
  ($A(s)=s\log^\alpha(s+e)$) are regular." (Used for Theorem B with $\Gamma=4e^{4+\gamma}$ and in §5.5.)
- The N145 sentence: "At last, it looks probable, that Bang's degree has a certain invariance under real analytic
  diffeomorphisms of the interval $[0,1]$." No precise form is given anywhere in the paper (searched for "diffeomorph",
  "invarian", "composition", "change of variable": only this sentence).

Note: log-convexity with $M_0=1$ is exactly "$A(j)=M_j/M_{j-1}$ is non-decreasing on $\{1,2,\dots\}$". The real-valuedness of
the class is implicit (zeros are counted); everything below works for real-valued functions.

## 1. Notation

For a non-decreasing $A:\{1,2,\dots\}\to(0,\infty)$, $M_j=\prod_{i\le j}A(i)$, and real $L\ge0$, put
$S_A(L,N)=\sum_{L<j\le N}1/A(j)$ and, for a threshold $\theta>0$,
$$N^{(\theta)}_A(e^{-L})=\max\{N\in\mathbb Z_{\ge0}: S_A(L,N)<\theta\}\in\mathbb Z_{\ge0}\cup\{+\infty\}.$$
Then $\mathfrak n_f=N^{(e)}_A(\|f\|)=:N_A(\|f\|)$. Always $N^{(\theta)}_A(e^{-L})\ge\lfloor L\rfloor$ (empty sum).

## 2. Readings of N145

Let $\varphi$ be a real-analytic diffeomorphism of $[0,1]$ onto itself (real-analytic on a neighbourhood of $[0,1]$, $\varphi'\ne0$).
Since $x\mapsto 1-x$ preserves every class $\mathcal C_A$ and every norm, WLOG $\varphi$ is increasing. Put $\kappa=\max_{[0,1]}\varphi'$;
$\kappa\ge1$ with equality iff $\varphi=\mathrm{id}$ (because $\int_0^1\varphi'=1$).

*Admissible class for $\varphi$:* a log-convex $M'$ with $M'_0=1$ (equivalently non-decreasing $A'$) such that
$f\circ\varphi\in\mathcal C_{A'}$ for every $f\in\mathcal C_A$.

- **(R1) Existential linear reading (the sheet's).** Is there an admissible $A'$ and constants with
  $\mathfrak n_{f\circ\varphi}\le C\mathfrak n_f+C'$ for all $f\in\mathcal C_A$, $f\not\equiv0$ (left side in $\mathcal C_{A'}$)?
  Since the constants $f\equiv\varepsilon$, $0<\varepsilon\le1$, lie in $\mathcal C_A$ and $\|f\circ\varphi\|=\|f\|$, this is
  equivalent to $N_{A'}(\varepsilon)\le CN_A(\varepsilon)+C'$ for all $\varepsilon\in(0,1]$.
- **(R1-neg) Universal negation.** For EVERY admissible $A'$: $N_{A'}(\varepsilon)/N_A(\varepsilon)\to\infty$ as $\varepsilon\to0$.
- **(R2) Threshold reading (proposed here; the form in which an "invariance" is actually true).** The Bang degree is invariant
  under $\varphi$ up to replacing the threshold $e$ in (1.6) by $\kappa e$: there is an admissible class with
  $N_{A'}(\varepsilon)\le N_A^{((\kappa+\delta)e)}(\varepsilon)$, and every admissible class has
  $N_{A'}(\varepsilon)\ge N_A^{((\kappa-\delta)e)}(\varepsilon)$, for small $\varepsilon$.

## 3. Plan (mechanism of constructor A)

1. Positive part via Faà di Bruno with the majorant series of $\varphi$ (Cauchy estimates for $\varphi$ only):
   if $\sup_j A(j)/j<\infty$ then $\mathcal C_A\circ\varphi\subset\mathcal C_{j/r}$ (analytic type) and
   $N_{j/r}(\varepsilon)\le e^{e/r}(N_A(\varepsilon)+2)$; if $A(j)/j\to\infty$ then $W_j:=\sup_{f\in\mathcal C_A}\|(f\circ\varphi)^{(j)}\|
   \le C_\delta(\kappa+\delta)^jM_j$.
2. Lower bound $W_j\ge(\kappa-\delta)^jM_j$ for large $j$ WITHOUT cancellation: test functions
   $f=a\,\mathrm{Re}(i^{-j}e^{i\lambda\theta})$ with $\theta=\Psi\circ\varphi^{-1}$, $\Psi(x)=\kappa'\int_{x_0}^x e^{-\nu(t-x_0)^2}dt$, so that
   $f\circ\varphi=a\,\mathrm{Re}(i^{-j}e^{i\lambda\Psi})$ has, in the rotated variable $h=-is$, a Taylor series at $x_0$ with
   non-negative coefficients (positivity kills the lower-order Faà di Bruno terms); upper bounds for $f$ by majorants.
3. "Window lemma": Bang sums are NOT pointwise monotone in $M$, but via the associated function
   $\omega(t)=\sup_j\log(t^j/M_j)=\int_0^t\nu(u)\,du/u$ one gets, for every log-convex $M'\ge c\,q^jM_j$:
   $S_{A'}(L,N)\le q^{-1}S_A(L,N)+R_L$ with $R_L\to0$ uniformly in $N$, provided $A(j)/j\to\infty$.
4. Combine: dichotomy (under $A(j)/j$ eventually non-decreasing; in v4, under "$A(j)/j$ bounded or $\to\infty$"): linear bound
   iff $\sup A(j)/j<\infty$.
5. Secondary: N143 exact asymptotics in the Cauchy class; N144 product rule via Theorem B (Remez).
6. Literature check.

---

## 4. Results for N145 (v1, 07:22 UTC)

Standing conventions. $A$ is non-decreasing, positive, $M_j=\prod_{i\le j}A(i)$, $M_0=1$. $\varphi$ is a real-analytic
diffeomorphism of $[0,1]$ onto itself; by the reflection remark of §2 we assume $\varphi$ increasing, $\kappa=\max\varphi'$.
$W_j:=\sup_{f\in\mathcal C_A}\|(f\circ\varphi)^{(j)}\|_{[0,1]}$ (so $W_0=1$), and $M'$ is admissible iff $M'$ is log-convex,
$M'_0=1$ and $M'_j\ge W_j$ for all $j$ (this is exactly $\mathcal C_A\circ\varphi\subset\mathcal C_{M'}$). Values $A'(j)=+\infty$
(finite smoothness, allowed in [NSV]) are allowed for admissible classes; they only make Bang sums smaller.

There are $\rho\in(0,1]$ and $K_\varphi$ with $\varphi$ holomorphic and $|\varphi|\le K_\varphi$ on the closed $\rho$-neighbourhood of
$[0,1]$ in $\mathbb C$. By Cauchy, $|\varphi^{(m)}(x)|/m!\le K_\varphi\rho^{-m}$ ($x\in[0,1]$), hence for $0<r\le\rho/2$
$$\widehat\Phi_x(r):=\sum_{m\ge1}\frac{|\varphi^{(m)}(x)|}{m!}r^m\le\kappa r+C_\varphi r^2,\qquad C_\varphi:=2K_\varphi/\rho^2. \tag{4.0}$$

### Lemma 4.1 (elementary facts) [proved]
(a) $N^{(\theta)}_A(e^{-L})\ge\lfloor L\rfloor$; it is non-decreasing in $\theta$ and in $L$.
(b) $N^{(\theta)}_{\lambda A}=N^{(\lambda\theta)}_A$ ($\lambda>0$); if $A\le A''$ pointwise then $N^{(\theta)}_A\le N^{(\theta)}_{A''}$; if $A(j)=A''(j)$
for $j>J$ then $N^{(\theta)}_A(e^{-L})=N^{(\theta)}_{A''}(e^{-L})$ for $L\ge J$.
(c) If $A(j)\le\alpha j$ for all $j$ then $N^{(\theta)}_A(e^{-L})<(L+1)e^{\alpha\theta}$. For $A(j)=j/r$:
$e^{e/r}\lfloor L\rfloor-1\le N_A(e^{-L})<e^{e/r}(\lfloor L\rfloor+1)$.
(d) If $\sum1/A(j)=\infty$ then $N^{(\theta)}_A<\infty$. If moreover $A(j)/j\to\infty$, then for $\theta'>\theta>0$,
$N^{(\theta')}_A(\varepsilon)/N^{(\theta)}_A(\varepsilon)\to\infty$ as $\varepsilon\to0$.
(e) (R1) for a given admissible $A'$ $\iff$ $N_{A'}(\varepsilon)\le CN_A(\varepsilon)+C'$ for all $\varepsilon\in(0,1]$.

*Proof.* (a) $N=\lfloor L\rfloor$ gives an empty sum. $S_A(L,N)$ is non-increasing in $L$, so the admissible set of $N$ grows with
$L$ and with $\theta$. (b) $S_{\lambda A}=S_A/\lambda$; $A\le A''$ gives $S_{A''}\le S_A$; for $L\ge J$ the sums involve only $j>J$.
(c) $S_A(L,N)\ge\alpha^{-1}\sum_{m<j\le N}j^{-1}\ge\alpha^{-1}\log\frac{N+1}{m+1}$, $m=\lfloor L\rfloor$; so $S_A<\theta$ forces
$N+1<(m+1)e^{\alpha\theta}$. For $A(j)=j/r$ also $S_A(L,N)\le r\log(N/m)$ ($m\ge1$), so every $N<me^{e/r}$ satisfies (1.6), whence
$N_A\ge me^{e/r}-1$ (trivial if $m=0$). (d) $S_A(L,N)\to\infty$ as $N\to\infty$. Let $n=N^{(\theta)}_A(e^{-L})$, $K\ge2$. Since $A$ is
non-decreasing, $S_A(L,K(n+1))=S_A(L,n)+S_A(n,K(n+1))<\theta+K(n+1)/A(n+1)$. As $n\ge\lfloor L\rfloor\to\infty$ and
$A(m)/m\to\infty$, the right side is $<\theta'$ for $L\ge L_K$, so $N^{(\theta')}_A\ge K(n+1)>Kn$. (e) The constants
$f\equiv\varepsilon$ lie in $\mathcal C_A$, $\mathfrak n_f=N_A(\varepsilon)$, $\mathfrak n_{f\circ\varphi}=N_{A'}(\varepsilon)$, and both
Bang degrees depend only on $\|f\|=\|f\circ\varphi\|$. $\square$

### Lemma 4.2 (Faà di Bruno majorant) [proved]
For $f\in\mathcal C_A$, $x\in[0,1]$, $j\ge1$, $0<r\le\rho/2$:
$\ |(f\circ\varphi)^{(j)}(x)|\le j!\,r^{-j}\sum_{k=1}^{j}\frac{M_k}{k!}\,(\kappa r+C_\varphi r^2)^k.$

*Proof.* Faà di Bruno: $(f\circ\varphi)^{(j)}(x)=\sum_{k=1}^jf^{(k)}(\varphi(x))B_{j,k}(\varphi'(x),\dots)$ with
$B_{j,k}(x_1,x_2,\dots)=\frac{j!}{k!}[h^j]\big(\sum_{m\ge1}x_mh^m/m!\big)^k$, a polynomial with non-negative coefficients. Hence
$|B_{j,k}(\varphi',\dots)|\le\frac{j!}{k!}[h^j]\widehat\Phi_x(h)^k\le\frac{j!}{k!}r^{-j}\widehat\Phi_x(r)^k$ (a series with
non-negative coefficients is bounded coefficientwise by its value at $r$ over $r^j$). Use $|f^{(k)}|\le M_k$ and (4.0). $\square$

### Theorem 4.3 (positive part: analytic-type classes) [proved]
Assume only $M_k\le\alpha^kk!$ for all $k$ (e.g. $\sup_jA(j)/j\le\alpha$). Let $r\in(0,\rho/2]$ with
$\alpha(\kappa r+C_\varphi r^2)\le1/2$. Then $\mathcal C_A\circ\varphi\subset\mathcal C_{A_\varphi}$ with $A_\varphi(j)=j/r$
($M^\varphi_j=j!\,r^{-j}$: log-convex, $M^\varphi_0=1$), and for all $\varepsilon\in(0,1]$
$$\lfloor\log\tfrac1\varepsilon\rfloor\le N_A(\varepsilon),\qquad N_{A_\varphi}(\varepsilon)<e^{e/r}\big(\log\tfrac1\varepsilon+1\big)\le e^{e/r}\big(N_A(\varepsilon)+2\big).$$
So (R1) holds with $C=e^{e/r}$, $C'=2e^{e/r}$.

*Proof.* By Lemma 4.2, $|(f\circ\varphi)^{(j)}|\le j!r^{-j}\sum_{k\ge1}2^{-k}<j!r^{-j}$ for $j\ge1$, and $|f\circ\varphi|\le1$. The Bang
bounds are Lemma 4.1(a),(c) and $L\le\lfloor L\rfloor+1\le N_A+1$. $\square$

*Remark.* By Lemma 4.1(c), in every class with $A=O(j)$ one has $\lfloor L\rfloor\le N_A(e^{-L})<(L+1)e^{e\alpha}$: the Bang degree is
comparable to $\log(e/\|f\|)$, so in this regime a linear "invariance" is automatic once some analytic-type admissible class exists.

### Proposition 4.4 (upper threshold for slow classes) [proved]
Assume $A(j)/j\to\infty$ (no other regularity). For every $\delta>0$ there is $D_\delta$ with $W_j\le D_\delta(\kappa+\delta)^jM_j$
for all $j\ge1$. Consequently there are an admissible class $A^\varphi_\delta$ and $J'$ with $A^\varphi_\delta(j)=(\kappa+\delta)A(j)$
for $j\ge J'$, hence
$$N_{A^\varphi_\delta}(\varepsilon)=N_A^{((\kappa+\delta)e)}(\varepsilon)\qquad(0<\varepsilon\le e^{-J'}).$$

*Proof.* Take $r\le\rho/2$ with $2C_\varphi r\le\delta$, $b:=\kappa+C_\varphi r$. Write $m_k=M_k/k!$, so $m_k/m_j=\prod_{i=k+1}^j(i/A(i))$.
Lemma 4.2 gives $|(f\circ\varphi)^{(j)}|\le M_jb^j\sum_{k=1}^j\prod_{i=k+1}^jp_i$, $p_i:=i/(A(i)br)\to0$. Fix $K$ with $p_i\le1/2$
for $i>K$ and $P:=\max(1,\max_{1\le k\le l\le K}\prod_{i=k+1}^lp_i)$. Each product is $\le2^{-(j-k)}$ if $k\ge K$, $\le P2^{-(j-K)}$ if
$k<K\le j$, $\le P$ if $j<K$; so the sum is $\le D_\delta:=2+KP2^K$, and $b\le\kappa+\delta/2$. For the class: pick $J$ with
$D_\delta((\kappa+\delta/2)/(\kappa+\delta))^j\le1$ for $j\ge J$, $H:=\max\{(\kappa+\delta)A(J),\max_{j\le J}(D_\delta(\kappa+\delta/2)^jM_j)^{1/j}\}$,
and $A^\varphi_\delta(j)=H$ ($j\le J$), $A^\varphi_\delta(j)=\max(H,(\kappa+\delta)A(j))$ ($j>J$). It is non-decreasing; for $j\le J$,
$M^\varphi_j=H^j\ge D_\delta(\kappa+\delta/2)^jM_j\ge W_j$; for $j>J$, using $H\ge(\kappa+\delta)A(J)$ and $A(J)^J\ge M_J$,
$M^\varphi_j\ge(\kappa+\delta)^jM_j\ge W_j$. Since $A\to\infty$, $A^\varphi_\delta=(\kappa+\delta)A$ from some $J'$ on; apply Lemma 4.1(b). $\square$

### Lemma 4.5 (extremal functions without cancellation) [proved]
Assume $A(j)/j\to\infty$ and $A(i)/i\ge A(j)/j$ for $i\ge j\ge j_1$ ($M_j/j!$ eventually log-convex). Let $x_0\in[0,1]$ and
$0<\kappa'<\varphi'(x_0)$. Then there are $j_0$ and $E_j=O(\log j+j^2/A(j))=o(j)$ such that for every $j\ge j_0$ some real
$f_j\in\mathcal C_A$ satisfies
$$(f_j\circ\varphi)^{(j)}(x_0)\ \ge\ \kappa'^{\,j}M_je^{-E_j}.$$

*Construction.* Let $m=\min\varphi'>0$, $\delta_0>0$ with $\varphi'\ge\kappa'$ on $[x_0-\delta_0,x_0+\delta_0]\cap[0,1]$, and $\nu>0$
with $\kappa'e^{-\nu\delta_0^2}\le m$. Let $\Psi(z)=\kappa'\int_0^{z-x_0}e^{-\nu u^2}du$ (entire). Then
$0<\Psi'(x)=\kappa'e^{-\nu(x-x_0)^2}\le\varphi'(x)$ on $[0,1]$. Let $\psi=\varphi^{-1}$ (holomorphic near $[0,1]$: $\varphi$ is
injective with $\varphi'\neq0$ on $[0,1]$, hence injective on a complex neighbourhood) and $\theta=\Psi\circ\psi$: holomorphic near
$[0,1]$, real on $[0,1]$, with $\theta'(y)=\Psi'(x)/\varphi'(x)\in(0,1]$, $x=\psi(y)$. Fix $\rho_1\in(0,1]$, $K_\theta$ with
$|\theta|\le K_\theta$ on the closed $\rho_1$-neighbourhood; as in (4.0), for $0<r\le r_0:=\rho_1/2$, $y\in[0,1]$:
$\widehat\theta_y(r):=\sum_{m\ge1}|\theta^{(m)}(y)|r^m/m!\le r+C_\theta r^2$, $C_\theta=2K_\theta/\rho_1^2$.
For $j\ge1$ put $\lambda=A(j)$, $\varepsilon_j=j/A(j)$, $a=M_j\lambda^{-j}e^{-E_j}$ and
$$f_j(y)=a\,\mathrm{Re}\big(i^{-j}e^{i\lambda\theta(y)}\big),\qquad f_j\circ\varphi(x)=a\,\mathrm{Re}\big(i^{-j}e^{i\lambda\Psi(x)}\big).$$

*Claim 1 (no cancellation).* Substituting $u=-iv$, for complex $h$ and $s=ih$:
$i\lambda\Psi(x_0+h)=i\lambda\kappa'\int_0^he^{-\nu u^2}du=\lambda\kappa'\int_0^se^{\nu v^2}dv$. The entire function
$E(s)=\exp(\lambda\kappa'\int_0^se^{\nu v^2}dv)=\sum b_ns^n$ has $b_n\ge0$, and since
$E(s)=e^{\lambda\kappa's}\exp(\lambda\kappa'(\int_0^se^{\nu v^2}dv-s))$ with the second factor having non-negative coefficients and
constant term $1$, $b_n\ge(\lambda\kappa')^n/n!$. Thus $\frac{d^n}{dx^n}e^{i\lambda\Psi}(x_0)=n!\,b_ni^n$ and
$(f_j\circ\varphi)^{(j)}(x_0)=a\,j!\,b_j\ge a(\lambda\kappa')^j=\kappa'^{\,j}M_je^{-E_j}$.

*Claim 2 ($f_j\in\mathcal C_A$ for $j\ge j_0$).* For $y\in[0,1]$, $k\ge0$, $0<r\le r_0$, by the majorant principle (coefficients of
$e^{i\lambda F}$ are bounded by those of $e^{\lambda\widehat F}$ when $F$ is coefficientwise dominated by $\widehat F$):
$$|f_j^{(k)}(y)|\le a\,k!\,\big|[h^k]e^{i\lambda(\theta(y+h)-\theta(y))}\big|\le a\,k!\,r^{-k}e^{\lambda(r+C_\theta r^2)}.$$
Put $G(k)=\frac{M_k\lambda^{-k}}{M_j\lambda^{-j}}$. Log-convexity gives $G(k)\ge1$ for all $k$ (for $k<j$:
$\prod_{i=k+1}^jA(j)/A(i)$; for $k>j$: $\prod_{i=j+1}^kA(i)/A(j)$). For $k>j\ge j_1$, $A(i)/A(j)\ge i/j$, so with $\tau=k/j$,
$g(\tau)=\tau\log\tau-\tau+1\ge0$, $(k/e)^k\le k!$ and $j!\le e\sqrt j(j/e)^j$:
$\log G(k)\ge\log\frac{k!}{j!\,j^{k-j}}\ge jg(\tau)-1-\frac12\log j$.
The requirement $|f^{(k)}_j|\le M_k$ is implied by $e^{-E_j}k!(\lambda r)^{-k}e^{\lambda(r+C_\theta r^2)}\le G(k)$. Let
$T_0=e^{4+C_\theta r_0}$ and
$$E_j:=2+\log j+\tfrac12\log T_0+C_\theta T_0^2\,j\varepsilon_j ,$$
and let $j_0\ge j_1$ be such that $\varepsilon_i\le r_0e^{-2-C_\theta r_0}$ for $i\ge j_0$ (then $\lambda r_0>j$).
- $k=0$: $|f_j|\le a\le M_jA(j)^{-j}\le1$.
- $1\le k\le\lambda r_0$, $r=k/\lambda$: left side $\le e^{-E_j}e\sqrt k\,e^{C_\theta k^2/\lambda}$ (Stirling).
  If $k\le j$: $C_\theta k^2/\lambda\le C_\theta j\varepsilon_j$ and $G\ge1$: fine. If $k>j$, note
  $C_\theta k^2/\lambda=C_\theta j\tau^2\varepsilon_j\le C_\theta r_0j\tau$. For $\tau\ge T_0$: $jg(\tau)-C_\theta k^2/\lambda\ge
  j\tau(\log\tau-1-C_\theta r_0)\ge3k$, and $2+\frac12\log(kj)\le2+k$: fine since $E_j\ge2$. For $1<\tau\le T_0$:
  $C_\theta k^2/\lambda\le C_\theta T_0^2j\varepsilon_j$, $\frac12\log(kj)\le\log j+\frac12\log T_0$: fine.
- $k>\lambda r_0$ (so $k>j$), $r=r_0$: left side $\le e^{-E_j}(k/(\lambda r_0))^ke^{k(1+C_\theta r_0)}$ (as $k!\le k^k$, $\lambda<k/r_0$),
  and $k/(\lambda r_0)=\tau\varepsilon_j/r_0$. It suffices that $k[\log(\varepsilon_j/r_0)+2+C_\theta r_0]-j+1+\frac12\log j\le E_j$,
  true since the bracket is $\le0$.

$f_j$ is real-valued and $|\mathrm{Re}\,z|\le|z|$, so $f_j\in\mathcal C_A$. $\square$

### Corollary 4.6 [proved]
Under the hypotheses of Lemma 4.5, for every $1<q<\kappa$ there is $c=c(A,\varphi,q)\in(0,1]$ with $W_j\ge c\,q^jM_j$ for all
$j\ge0$; hence every admissible $M'$ satisfies $M'_j\ge cq^jM_j$.

*Proof.* Take $x_0$ with $\varphi'(x_0)=\kappa$ and $\kappa'\in(q,\kappa)$; Lemma 4.5 gives $W_j\ge q^jM_j$ for $j\ge j_2$ since $E_j=o(j)$.
For $1\le j<j_2$, $W_j>0$: $f=\eta y^n\in\mathcal C_A$ for small $\eta>0$, and $(\varphi^n)^{(j)}\not\equiv0$ for $n=1$ if $\varphi$ is not a
polynomial, for $n=j$ if it is. $W_0=1$. $\square$

### Lemma 4.7 (window lemma: Bang sums are monotone in $M$ up to $o(1)$) [proved]
Let $A(j)/j\to\infty$, $q>0$, $c\in(0,1]$. There is $R_L=R_L(A,q,c)\to0$ ($L\to\infty$) such that for every non-decreasing
$A':\{1,2,\dots\}\to(0,\infty]$ with $M'_j=\prod_{i\le j}A'(i)\ge c\,q^jM_j$ ($j\ge1$) and all integers $N>L\ge0$:
$$S_{A'}(L,N)\le q^{-1}S_A(L,N)+R_L .$$

*Proof.* Associated functions: $\nu(t)=\#\{j:A(j)\le t\}$, $\omega(t)=\sup_{j\ge0}\log(t^j/M_j)$. Since the increments
$\log(t/A(i))$ are non-increasing in $i$ and $\ge0$ iff $i\le\nu(t)$, $\omega(t)=\sum_{i\le\nu(t)}\log(t/A(i))=\int_0^t\nu(u)\,du/u$
(absolutely continuous, $\omega'=\nu/t$ a.e.); same for $\nu',\omega'$ built from $A'$. From $A(j)\ge Kj$ ($j\ge j_K$):
$\nu(t)\le j_K+t/K$, so $\nu(t)/t\to0$ and $\omega(t)/t\to0$. Also $g_n:=M_n^{1/n}$ satisfies
$\log(g_n/n)\ge\frac1n\sum_{i\le n}\log(A(i)/i)-1\to\infty$. And $M'\ge cq^jM$ gives $\omega'(u)\le\omega(u/q)+\ell$, $\ell=\log(1/c)$.

Let $a'=A'(L+1)$, $T=qA(N)$, $\alpha=a'/q$. Since $A'$ is non-decreasing, $a'^{L+1}\ge M'_{L+1}\ge cq^{L+1}M_{L+1}$, so $\alpha\ge cg_{L+1}$.
1. $S_{A'}(L,N)=\int_0^\infty(\min(\nu'(u),N)-L)_+u^{-2}du\le\int_{a'}^T\nu'(u)u^{-2}du+N/T$ (write $1/A'(j)=\int_{A'(j)}^\infty u^{-2}du$;
   the integrand vanishes for $u<a'$, is $\le\nu'$, and $\le N-L$). If $T\le a'$ this already gives $S_{A'}\le N/T\le R(L,N)$ below,
   so assume $T>a'$.
2. $\int_{a'}^T\nu'u^{-2}du=\big[\omega'(u)/u\big]_{a'}^T+\int_{a'}^T\omega'u^{-2}du\le\frac{\omega(A(N))+\ell}{qA(N)}+\frac{\ell}{a'}+\frac1q\int_\alpha^{A(N)}\omega(v)v^{-2}dv$.
3. $\int_\alpha^\beta\omega v^{-2}dv=\frac{\omega(\alpha)}\alpha-\frac{\omega(\beta)}\beta+\int_\alpha^\beta\nu v^{-2}dv$ and
   $\int_\alpha^\beta\nu v^{-2}dv=\sum_{A(j)\le\beta}\big(\frac1{\max(\alpha,A(j))}-\frac1\beta\big)\le\frac{\nu(\alpha)}\alpha+\sum_{\alpha<A(j)\le\beta}\frac1{A(j)}$.
4. With $\beta=A(N)$: $\sum_{\alpha<A(j)\le A(N)}\frac1{A(j)}\le S_A(L,N)+\frac L\alpha+\frac{\nu(A(N))}{A(N)}$ (split $j\le L$, $L<j\le N$,
   $j>N$; in the last range $A(j)=A(N)$).

Altogether $S_{A'}(L,N)\le q^{-1}S_A(L,N)+R(L,N)$ with
$R(L,N)=q^{-1}\big[\frac{N+\omega(A(N))+\ell+\nu(A(N))}{A(N)}+\frac{\ell+\omega(\alpha)+\nu(\alpha)}{\alpha}+\frac L\alpha\big]$, and
$R(L,N)\le R_L:=q^{-1}\big[\sup_{n>L}\frac{n+\omega(A(n))+\ell+\nu(A(n))}{A(n)}+\sup_{t\ge cg_{L+1}}\frac{\ell+\omega(t)+\nu(t)}t+\frac{L}{cg_{L+1}}\big]\to0$. $\square$

*Remark.* For analytic-type $A$ the same computation gives only $R_L=O(1)$: this is the precise form of the note's warning that
$M'\ge M$ does not dominate Bang sums; the defect is $o(1)$ exactly when $A(j)/j\to\infty$.

### Theorem 4.8 (negative part: every admissible class) [proved]
Assume $\sum1/A(j)=\infty$, $A(j)/j\to\infty$, $A(j)/j$ eventually non-decreasing, and $\varphi\notin\{x,1-x\}$ (i.e. $\kappa>1$).
(Theorem 4.13 removes the hypothesis "eventually non-decreasing".) For every $\theta<\kappa e$ there is $\varepsilon_\theta>0$ depending only on $(A,\varphi,\theta)$ such that for EVERY admissible
class $A'$:
$$N_{A'}(\varepsilon)\ge N_A^{(\theta)}(\varepsilon)\qquad(0<\varepsilon\le\varepsilon_\theta).$$
In particular $\inf_{A'\ \mathrm{admissible}}N_{A'}(\varepsilon)/N_A(\varepsilon)\to\infty$ as $\varepsilon\to0$, and (R1) fails for every admissible class.

*Proof.* Pick $q\in(\max(1,\theta/e),\kappa)$, $c$ from Cor. 4.6, $R_L$ from Lemma 4.7, and $L_\theta$ with $R_{L'}\le e-\theta/q$ for
$L'\ge L_\theta$. For $\varepsilon=e^{-L}$, $\lfloor L\rfloor\ge L_\theta$, $N:=N^{(\theta)}_A(\varepsilon)$: if $N=\lfloor L\rfloor$ use
Lemma 4.1(a); otherwise $S_{A'}(\lfloor L\rfloor,N)\le S_A(\lfloor L\rfloor,N)/q+R_{\lfloor L\rfloor}<\theta/q+e-\theta/q=e$, so
$N_{A'}(\varepsilon)\ge N$. Take $\theta\in(e,\kappa e)$ and use Lemma 4.1(d). $\square$

### Corollary 4.9 (answer to N145: invariance up to the threshold change $e\mapsto\kappa e$) [proved]
(i) If $M_k\le\alpha^kk!$ (analytic type): (R1) holds (Thm 4.3).
(ii) If $A(j)/j\to\infty$, $A(j)/j$ eventually non-decreasing, $\sum1/A=\infty$, $\kappa=\max|\varphi'|>1$: for every $\delta>0$ there
is an admissible class with $N_{A'}=N_A^{((\kappa+\delta)e)}$ for small $\varepsilon$ (Prop. 4.4), and every admissible class has
$N_{A'}\ge N_A^{((\kappa-\delta)e)}$ for small $\varepsilon$ (Thm 4.8). So the optimal threshold is exactly $\kappa e$, and (R1) fails.
(iii) Dichotomy: if $\sum1/A=\infty$, $A(j)/j$ is eventually non-decreasing (so it has a limit in $(0,\infty]$) and
$\varphi\notin\{x,1-x\}$, then (R1) holds iff $\sup_jA(j)/j<\infty$. For $\varphi\in\{x,1-x\}$, $A'=A$ works. (Without
quasianalyticity, $N_A(\varepsilon)=+\infty$ for small $\varepsilon$ and the question degenerates.) Theorem 4.13 removes
"eventually non-decreasing" from (ii) and replaces it in (iii) by "$A(j)/j$ bounded or tending to $\infty$".
(iv) Examples. For $A(j)=j\log(j+e)$: $N^{(\theta)}_A(e^{-L})\sim L^{e^\theta}$, hence for every admissible class
$\liminf_{\varepsilon\to0}\log N_{A'}(\varepsilon)/\log N_A(\varepsilon)\ge\gamma(\varphi)$, and for every $\delta>0$ some admissible class has
$\lim\log N_{A'}/\log N_A=\gamma_\delta(\varphi)$, where $\gamma(\varphi)=\exp(e(\max|\varphi'|-1))$ and
$\gamma_\delta=\exp(e(\max|\varphi'|+\delta-1))\downarrow\gamma(\varphi)$. So $\gamma(\varphi)$ is the sharp exponent:
$N_{A'}=N_A^{\gamma(\varphi)+o(1)}$ is the best possible distortion, and it is a power $>1$ unless $\varphi\in\{x,1-x\}$.
For $A(j)=j\log(j+e)\log\log(j+e^e)$: $\log\log N^{(\theta)}_A(e^{-L})=e^\theta\log\log L+o(1)$, so the distortion is
$\log N_{A'}=(\log N_A)^{\gamma(\varphi)\pm o(1)}$ (quasi-polynomial), same $\gamma(\varphi)$.

*Proof of (iv).* $t\mapsto1/(t\log(t+e))$ is decreasing and $1/(t\log t)-e/(t^2\log^2t)\le1/(t\log(t+e))\le1/(t\log t)$, so for
$m=\lfloor L\rfloor\ge3$: $\log\frac{\log(N+1)}{\log(m+1)}-\eta_m\le S_A(L,N)\le\log\frac{\log N}{\log m}$ with
$\eta_m=e/((m+1)\log^2(m+1))$. Hence $m^{e^\theta}-1\le N^{(\theta)}_A(e^{-L})<(m+1)^{e^{\theta+\eta_m}}$, and both bounds are
$\sim L^{e^\theta}$. Then $\log N_A^{((\kappa\pm\delta)e)}/\log N_A\to e^{(\kappa\pm\delta-1)e}$; let $\delta\to0$. The second class is the
same computation with $\int dt/(t\log t\log\log t)=\log\log\log t$. $\square$

*What is used where (regularity ledger).* Thm 4.3: only $M_k\le\alpha^kk!$. Prop. 4.4: only $A(j)/j\to\infty$. Lemma 4.7: only
$A(j)/j\to\infty$. Lemma 4.5 / Cor. 4.6 / Thm 4.8: $A(j)/j\to\infty$ and $A(j)/j$ eventually non-decreasing ($M_j/j!$ eventually
log-convex; true for $j\log^\alpha(j+e)$ and $j\log(j+e)\log\log(j+e^e)$). Quasianalyticity only to make $N_A$ finite. The NSV
regularity $\gamma<\infty$ is NOT needed for N145. Remark 4.10 weakens "eventually non-decreasing" to "almost increasing".
**v4:** Lemma 4.12 and Theorem 4.13 remove this hypothesis altogether. The negative part then needs only $A(j)/j\to\infty$ and
$\sum1/A=\infty$.

---

## 4bis. Additions to §4 (v2, 07:40 UTC)

### Remark 4.10 (weaker regularity for the lower bound) [proved]
Lemma 4.5, Corollary 4.6, Theorem 4.8 and Corollary 4.9(ii),(iii) remain true when "$A(j)/j$ eventually non-decreasing" is
replaced by "$A(j)/j$ almost increasing": there are $c_0\in(0,1]$ and $j_1$ with $A(i)/i\ge c_0A(j)/j$ for all $i\ge j\ge j_1$.

*Proof.* In Lemma 4.5 the hypothesis is used only through $G(k)\ge k!/(j!\,j^{k-j})$ for $k>j$. Now
$G(k)=\prod_{i=j+1}^kA(i)/A(j)\ge c_0^{\,k-j}k!/(j!\,j^{k-j})$, so $\log G(k)\ge jg(\tau)-(k-j)\log\frac1{c_0}-1-\frac12\log j$. Replace
$T_0$ by $T_0=e^{4+C_\theta r_0}/c_0$ (the formula for $E_j$ is unchanged, still $o(j)$) and require $\varepsilon_i\le c_0r_0e^{-2-C_\theta r_0}$
for $i\ge j_0$. Case $\tau\ge T_0$: $jg(\tau)-(k-j)\log\frac1{c_0}-C_\theta k^2/\lambda\ge j\tau(\log\tau-1-\log\frac1{c_0}-C_\theta r_0)\ge3k$,
and the argument concludes as before. Case $1<\tau\le T_0$: only $G\ge1$ was used. Case $k>\lambda r_0$: the requirement becomes
$k[\log(\varepsilon_j/r_0)+2+C_\theta r_0+\log\frac1{c_0}]-j(1+\log\frac1{c_0})+1+\frac12\log j\le E_j$, true because the bracket is
$\le0$. Corollary 4.6 and Theorem 4.8 use Lemma 4.5 only through its conclusion. For (iii): if $A(j)/j$ is almost increasing and
$A(j)/j\ge K/c_0$ for one $j\ge j_1$, then $A(i)/i\ge K$ for all $i\ge j$; so either $\sup_jA(j)/j<\infty$ or $A(j)/j\to\infty$, and
the dichotomy holds verbatim. $\square$

(In the normalization $m_k=M_k/k!$ used by Rainer–Schindl [RS], the hypothesis says that $m_k/m_{k-1}$ is almost increasing.)

### 4.11 Numerical check of Lemma 4.5 [numerical]
Code `code_A/check_lemma45.py`, output `code_A/results_lemma45.txt` (double precision, one core). Setting:
$\varphi(x)=x/(x+s(1-x))$, $s=2/3$ (so $\kappa=\varphi'(0)=3/2$, $x_0=0$), $A(j)=j\log(j+e)$, $\kappa'=1.4$, $\nu=4$ (then
$\max\theta'=0.990\le1$ on a grid). The derivatives of $e^{i\lambda\theta}$ are computed exactly from Taylor coefficients in the
$x$-variable, using $d/dy=(1/\varphi')\,d/dx$ with $1/\varphi'$ a quadratic polynomial. For $j=10,20,40,80,120,160$ the loss
actually needed, $E_{\rm eff}(j)=\max_{k\le4j}\big[\log\sup_y|(e^{i\lambda\theta})^{(k)}(y)|\lambda^{-k}-\log G(k)\big]$ (sup over 401
grid points), is $0.75,1.15,1.64,2.29,2.77,3.16$. It is always attained at $k\approx1.06j$, and $E_{\rm eff}/j$ falls from $0.075$ to $0.020$.
The resulting lower bound $(W_j/M_j)^{1/j}\ge R_j$ gives $R_j=1.384,1.391,1.397,1.402,1.404,1.406$ (here $\kappa'=1.4$, $\kappa=1.5$). Refining
the grid to 1601 points or raising the order cutoff to $7j$ changes nothing in the fourth digit. This is consistent with $E_j=o(j)$. The
true loss is far below the proof's $E_j$ (which is of order $j/\log j$).

With order cutoff $3j$ (v4), $j=200,240,280$ give $E_{\rm eff}=3.50,3.79,4.05$ and $R_j=1.4063,1.4069,1.4074$; the value at $j=160$
is unchanged. So $E_{\rm eff}$ still grows slowly, roughly like $\log j$, in the tested range. This does not contradict Lemma 4.12 below,
which applies only for $j\ge j_0$. Here $\theta'\le0.99$, i.e. $\eta=0.01$, and the proof's $j_0$ needs $\log i=A(i)/i\ge K'$
with $K'\ge e^2/r_0$ (times $2C_\theta r_0/\eta\ge1$), which is astronomically large. The tested range is pre-asymptotic. (For
large $j$ the factor $(1-\eta)^k$ must eventually dominate the slowly growing correction; this is not tested.)

### Lemma 4.12 (extremal functions with bounded loss, no regularity) [proved] (v4, 07:50 UTC)
Assume only that $A$ is non-decreasing and $A(j)/j\to\infty$. Let $x_0\in[0,1]$, $\eta\in(0,\frac12)$ and
$0<\kappa'<(1-\eta)\varphi'(x_0)$. Then there is $j_0$ such that for every $j\ge j_0$ some real $f_j\in\mathcal C_A$ satisfies
$$(f_j\circ\varphi)^{(j)}(x_0)\ \ge\ \kappa'^{\,j}M_je^{-E},\qquad E:=1+\tfrac12\log\tfrac1\eta .$$
This supersedes Lemma 4.5 and Remark 4.10: the loss is a constant and no regularity of $A(j)/j$ is used.

*Construction.* As in Lemma 4.5, but with slack $\eta$. Let $m_\varphi=\min\varphi'$. Take $\delta_0>0$ with $(1-\eta)\varphi'\ge\kappa'$ on
$[x_0-\delta_0,x_0+\delta_0]\cap[0,1]$, and $\nu$ with $\kappa'e^{-\nu\delta_0^2}\le(1-\eta)m_\varphi$. Let
$\Psi(z)=\kappa'\int_0^{z-x_0}e^{-\nu u^2}du$ and $\theta=\Psi\circ\varphi^{-1}$. Then $\Psi'\le(1-\eta)\varphi'$ on $[0,1]$, so
$\theta'\in(0,1-\eta]$ on $[0,1]$. As in Lemma 4.5, for $0<r\le r_0$ and $y\in[0,1]$,
$\widehat\theta_y(r)\le(1-\eta)r+C_\theta r^2$. Enlarging $C_\theta$ if necessary, we may assume $C_\theta\ge\eta/(2r_0)$. Put
$$K':=\frac{2C_\theta}{\eta}\,e^{2+C_\theta r_0}\ \Big(\ge\frac{e^{2+C_\theta r_0}}{r_0}\Big),$$
take $i_*$ with $A(i)\ge K'i$ for $i\ge i_*$, and take $j_0\ge i_*$ such that for $j\ge j_0$:
$A(j)>K'j/e$, $(1-e^{-1})\,\eta A(j)/(2C_\theta)\ge1$, and $A(j)\ge K'/(e-1)$. For $j\ge j_0$ put $\lambda=A(j)$,
$a=M_j\lambda^{-j}e^{-E}$ and $f_j=a\,\mathrm{Re}(i^{-j}e^{i\lambda\theta})$.

*Claim 1.* Exactly as in Lemma 4.5 (positivity in $s=ih$): $(f_j\circ\varphi)^{(j)}(x_0)=a\,j!\,b_j\ge a(\lambda\kappa')^j=\kappa'^{\,j}M_je^{-E}$.

*Claim 2 ($f_j\in\mathcal C_A$).* As in Lemma 4.5, $|f_j^{(k)}|\le M_k$ follows from
$e^{-E}k!(\lambda r)^{-k}e^{\lambda((1-\eta)r+C_\theta r^2)}\le G(k)$ for some $r\in(0,r_0]$, where
$G(k)=M_k\lambda^{-k}/(M_j\lambda^{-j})\ge1$ for all $k$ (log-convexity).

*Gain.* Let $m:=\lceil e\lambda/K'\rceil$. Then $j<m$ (as $A(j)>K'j/e$), and $m\le e\lambda/K'+1\le\eta\lambda/(2C_\theta)$: indeed
$K'\ge2e^2C_\theta/\eta$ gives $e\lambda/K'\le\eta\lambda/(2eC_\theta)$, and $(1-e^{-1})\eta\lambda/(2C_\theta)\ge1$. For $k\ge m$:
$$\log G(k)=\sum_{i=j+1}^k\log\frac{A(i)}\lambda\ \ge\ \sum_{i=m}^k\log\frac{K'i}\lambda\ \ge\int_{m-1}^k\log\frac{K't}\lambda\,dt\ \ge\ k\Big(\log\frac{K'k}\lambda-1\Big).$$
The first inequality holds because each term is $\ge0$ and $A(i)\ge K'i$ for $i\ge m>j\ge i_*$. The second holds because the
integrand is increasing and non-negative on $[m-1,k]$ ($K'(m-1)/\lambda\ge e-K'/\lambda\ge1$). The third holds because
$[t\log\frac{K't}\lambda-t]$ at $t=m-1$ equals $(m-1)(\log\frac{K'(m-1)}\lambda-1)\le0$, since $m-1\le e\lambda/K'$.

Three ranges of $k$ (the case $k=0$ is $|f_j|\le a\le e^{-E}\le1$):
- $1\le k\le\eta\lambda/(2C_\theta)$ ($\le\lambda r_0$). Take $r=k/\lambda$. By $k!\le e\sqrt k(k/e)^k$ the left side is
  $\le\exp(-E+1+\frac12\log k-\eta k+C_\theta k^2/\lambda)\le\exp(-E+1+\frac12\log k-\frac12\eta k)\le1\le G(k)$. The last step uses
  $\max_{k>0}(\frac12\log k-\frac12\eta k)\le\frac12\log\frac1\eta$.
- $\eta\lambda/(2C_\theta)<k\le\lambda r_0$. Take $r=k/\lambda$. The left side is $\le\exp(1+\frac12\log k+C_\theta r_0k)$. Since $k\ge m$
  and $k/\lambda>\eta/(2C_\theta)$, $\log G(k)\ge k(\log\frac{K'\eta}{2C_\theta}-1)=k(1+C_\theta r_0)\ge1+\frac12\log k+C_\theta r_0k$.
- $k>\lambda r_0$. Take $r=r_0$. Since $k!\le k^k$ and $\lambda r_0<k$, the left side is
  $\le\exp(-E+k\log\frac k{\lambda r_0}+k(1+C_\theta r_0))$. Here $k\ge m$, and the requirement
  $k(\log\frac1{r_0}+2+C_\theta r_0-\log K')\le E$ holds because the bracket is $\le0$.

$f_j$ is real-valued and $|\mathrm{Re}\,z|\le|z|$, so $f_j\in\mathcal C_A$. $\square$

### Theorem 4.13 (the negative part without regularity) [proved] (v4)
Corollary 4.6, Theorem 4.8 and Corollary 4.9(ii) hold for every non-decreasing $A$ with $\sum1/A=\infty$ and $A(j)/j\to\infty$,
with no further hypothesis. Corollary 4.9(iii) holds for every quasianalytic $A$ for which $A(j)/j$ is either bounded or tends to
$\infty$:
- (R1) holds if $\sup_jA(j)/j<\infty$, and more generally whenever $M_k\le\alpha^kk!$ (Thm 4.3);
- (R1) fails for every admissible class if $A(j)/j\to\infty$ and $\varphi\notin\{x,1-x\}$.

*Proof.* In Corollary 4.6, given $1<q<\kappa$, pick $x_0$ with $\varphi'(x_0)=\kappa$, then $\eta\in(0,\frac12)$ and $\kappa'$ with
$q<\kappa'<(1-\eta)\kappa$. Lemma 4.12 gives $W_j\ge\kappa'^{\,j}M_je^{-E}\ge q^jM_j$ for large $j$. Small $j$ are handled as before.
Theorem 4.8 uses Lemma 4.5 only through Corollary 4.6. It also uses Lemma 4.7 and Lemma 4.1(d), which need only $A(j)/j\to\infty$.
Prop. 4.4 needs only $A(j)/j\to\infty$. $\square$

*Remaining gap for N145.* Only quasianalytic $A$ with $\sup_k(M_k/k!)^{1/k}=\infty$ but $\liminf_jA(j)/j<\infty$ (growth spurts of
$A$ separated by returns to analytic size) are not decided.

---

## 5. Secondary results: N143 and N144 (v2, 07:40 UTC)

*Normalization.* $\mathfrak n_f$ depends only on $\|f\|$ and the class (sheet remarks), so N143/N144 need a normalization. For
$f\in\mathcal C_A$ put $\|f\|_{\mathcal C_A}:=\sup_j\|f^{(j)}\|/M_j\le1$. Call $f$ *normalized in $\mathcal C_A$* if $\|f\|_{\mathcal C_A}=1$.
Every nonzero $f$ with $\|f\|_{\mathcal C_A}<\infty$ becomes normalized after multiplication by a constant. For N143(b) we keep
the sheet's normalization $\|f\|_{G_r}=1$, with $G_r$ the closed $r$-neighbourhood of $[0,1]$ in $\mathbb C$.

### 5.1 N143

**Proposition 5.1 (extremal Bang degree of polynomials in a fixed class) [proved].** Let $A$ be non-decreasing and $d\ge1$, and put
$$\Lambda_A(d):=\max_{0\le j\le d}\log\frac{2^jT_d^{(j)}(1)}{M_j}=\max_{0\le j\le d}\sum_{i=0}^{j-1}\log\frac{2(d^2-i^2)}{(2i+1)A(i+1)},\qquad
T_d^{(j)}(1)=\prod_{i=0}^{j-1}\frac{d^2-i^2}{2i+1},$$
with $T_d$ the Chebyshev polynomial. Then
$$\max\{\mathfrak n_P:\ P\ \text{real polynomial},\ \deg P\le d,\ \|P\|_{\mathcal C_A}=1\}=N_A\big(e^{-\Lambda_A(d)}\big),$$
attained by $P_*(x)=e^{-\Lambda_A(d)}\,T_d(2x-1)$.

*Proof.* V. A. Markov's inequality: $\|Q^{(j)}\|_{[-1,1]}\le T_d^{(j)}(1)\|Q\|_{[-1,1]}$ for $\deg Q\le d$, with equality for $Q=T_d$ for
every $j$ at once. Transported to $[0,1]$ by $x=(t+1)/2$, it gives $\|P^{(j)}\|\le2^jT_d^{(j)}(1)\|P\|$, with equality for all $j$ when
$P=T_d(2x-1)$. Also $P^{(j)}=0$ for $j>d$. Hence $\|P\|_{\mathcal C_A}\le e^{\Lambda_A(d)}\|P\|$, with equality for $T_d(2x-1)$. If
$\|P\|_{\mathcal C_A}=1$ then $\|P\|\ge e^{-\Lambda_A(d)}$, so $\mathfrak n_P=N_A(\|P\|)\le N_A(e^{-\Lambda_A(d)})$ by Lemma 4.1(a). $P_*$ has
$\|P_*\|_{\mathcal C_A}=1$ and $\|P_*\|=e^{-\Lambda_A(d)}$. The second formula for $\Lambda_A$ uses $M_j=\prod_{i<j}A(i+1)$. $\square$

**Corollary 5.2 [proved].**
(a) *Cauchy class* $A(j)=j/r$ ($r>0$ fixed). As $d\to\infty$, $\Lambda(d)=2\,\mathrm{arcsinh}(\sqrt r)\,d+O(\log d)$. Hence the largest
Bang degree of a normalized polynomial of degree $\le d$ is $e^{e/r}\big(2\,\mathrm{arcsinh}(\sqrt r)\,d+O(\log d)\big)$: linear, with
sharp constant $e^{e/r}\,2\,\mathrm{arcsinh}\sqrt r$. Here $2\,\mathrm{arcsinh}\sqrt r=\log(1+2r+2\sqrt{r(1+r)})=\max_{G_r}g$, where $g$ is
the Green function of $\mathbb C\setminus[0,1]$ with pole at $\infty$. With the sheet's normalization $\|P\|_{G_r}=1$ the leading
constant is the same. The maximum is $N_{j/r}(e^{-\beta_d})$, where $\beta_d:=\max\{\mathfrak B_P([0,1],G_r):\deg P\le d\}$ satisfies
$2d\,\mathrm{arcsinh}\sqrt r-\log2\le\beta_d\le2d\,\mathrm{arcsinh}\sqrt r$.
(b) $A(j)=j\log(j+e)$: $\Lambda(d)=d^{1+o(1)}$, and the largest Bang degree of a normalized polynomial of degree $\le d$ is
$d^{\,e^e+o(1)}$ ($e^e\approx15.15$).
(c) $A(j)=j\log(j+e)\log\log(j+e^e)$: the maximum is $\exp\big((1+o(1))(\log d)^{e^e}\big)$.

So in every class the Bang degree of a normalized polynomial is bounded by a function of its degree. That function is linear in
the analytic class, a power $d^{e^e}$ in the class $j\log j$, and quasi-polynomial in the class $j\log j\log\log j$.

*Proof.* (a) The terms $\ell_i:=\log\frac{2r(d^2-i^2)}{(2i+1)(i+1)}$ decrease in $i$, so $\Lambda(d)=\sum_{0\le i<d}(\ell_i)_+$. For $1\le i<d$,
$\ell_i=F(i/d)+c_i$ with $F(s)=\log\frac{r(1-s^2)}{s^2}$ and $c_i=-\log\big((1+\frac1{2i})(1+\frac1i)\big)\in[-\frac3{2i},0]$. Since
$|(a+b)_+-a_+|\le|b|$ and $\ell_0=\log(2rd^2)$, we get $\Lambda(d)=\sum_{1\le i<d}F_+(i/d)+O(\log d)$. $F_+$ is non-increasing and integrable
on $(0,1)$, so $d\int_{1/d}^1F_+\le\sum_{1\le i<d}F_+(i/d)\le d\int_0^1F_+$, and $d\int_0^{1/d}F_+\le d\int_0^{1/d}(\log(r/s^2))_+ds=O(\log d)$.
With $s_*=\sqrt{r/(1+r)}$ (where $F(s_*)=0$) and $\int\log(1-s^2)ds=s\log(1-s^2)-2s+2\,\mathrm{artanh}\,s$:
$\int_0^1F_+=\int_0^{s_*}F=s_*F(s_*)+2\,\mathrm{artanh}\,s_*=2\,\mathrm{artanh}\sqrt{r/(1+r)}=2\,\mathrm{arcsinh}\sqrt r$. The Bang-degree statement
then follows from Lemma 4.1(c).
For the $G_r$ normalization: $P\in\mathcal C_{j/r}$ by Cauchy's estimates and $\mathfrak n_P=N_{j/r}(e^{-\mathfrak B_P})$ with
$\mathfrak B_P=\log(\|P\|_{G_r}/\|P\|_{[0,1]})$. Level sets of $g$ are the ellipses $|z|+|z-1|=\cosh g$. The convex function $|z|+|z-1|$
is maximal on $G_r$ at $z=-r$ and $z=1+r$, with value $1+2r$: on the caps $z=re^{i\alpha}$ it is $r+|re^{i\alpha}-1|\le1+2r$, and on
the sides it is $\le r+\sqrt{1+r^2}$. So $\max_{G_r}g=\mathrm{arccosh}(1+2r)=2\,\mathrm{arcsinh}\sqrt r$. The upper bound is
Bernstein–Walsh, $|P(z)|\le\|P\|_{[0,1]}e^{dg(z)}$. For the lower bound, $|T_d(2(-r)-1)|=\cosh(d\,g(-r))\ge\frac12e^{d\,g(-r)}$ with
$\|T_d(2x-1)\|_{[0,1]}=1$.
(b) Upper bound: there are at most $d$ positive terms, each $\le\log(2d^2/A(1))$, so $\Lambda\le d\log(2d^2/A(1))$. Lower bound: take
$j=\lfloor d/\log d\rfloor$. For $i<j$ and large $d$: $2(d^2-i^2)\ge d^2$ and $(2i+1)A(i+1)\le2j^2\log(j+e)\le2d^2/\log d$, so every
term is $\ge\log(\frac12\log d)$ and $\Lambda\ge\lfloor d/\log d\rfloor\log(\frac12\log d)=d^{1-o(1)}$. By the proof of Cor. 4.9(iv),
$\log N_A(e^{-\Lambda})/\log\Lambda\to e^e$.
(c) Same bounds, with $j=\lfloor d/\log^2d\rfloor$ in the lower bound. By Cor. 4.9(iv), $\log\log N_A(e^{-\Lambda})=e^e\log\log\Lambda+o(1)$,
and $\log\Lambda=(1+o(1))\log d$. $\square$

**Remark 5.3 (N143(b), two-sided; the adapted-weight reading) [proved].** With $\|f\|_{G_r}=1$, Cauchy's estimates give
$f\in\mathcal C_{j/r}$ and $\mathfrak n_f=N_{j/r}(e^{-\mathfrak B_f})$, $\mathfrak B_f=\mathfrak B_f([0,1],G_r)$. By Lemma 4.1(c),
$$e^{e/r}\lfloor\mathfrak B_f\rfloor-1\le\mathfrak n_f<e^{e/r}(\lfloor\mathfrak B_f\rfloor+1),$$
so $\mathfrak n_f/\mathfrak B_f\to e^{e/r}$ as $\mathfrak B_f\to\infty$, and the factor $e^{e/r}$ in the recorded bound $(\mathfrak B_f+2)e^{e/r}$
is sharp. This is a one-line consequence of the definitions. A different reading is in [Rai23, §6.1]. There the weight is
*adapted to the polynomial*: $\mu_j=n^2$ (from Markov's inequality) and $M_0=\|p\|$, which gives the degree $\lfloor en^2\rfloor$. For
complex polynomials Bernstein's inequality on the disc gives $\lfloor en\rfloor$. [Rai23, §6.2] bounds an analytic (Remez-type)
degree by 10 times the $\mu$-degree. Proposition 5.1 is the fixed-class version (the NSV setting, where $f\in\mathcal C_A$ with $A$ fixed).

### 5.2 N144

**Proposition 5.4 (product rule) [proved].** Let $f,g\in\mathcal C_A$ be nonzero, with $A$ extended to a $C^1$ (or piecewise linear)
non-decreasing function on $[1,\infty)$ as in [NSV, (1.7)]. Let $\Gamma(m)=4e^{4+\gamma(m)}$ be the factor of Theorem B,
$n:=\max(\mathfrak n_f,\mathfrak n_g,1)$, and
$$\Lambda:=\mathfrak n_f+\mathfrak n_g+2+4n\log(3\Gamma(2n)).$$
(a) $fg\in\mathcal C_{2A}$, and its Bang degree in that class satisfies $\mathfrak n^{(2A)}_{fg}\le N_A^{(2e)}(e^{-\Lambda})$.
(b) If $A(j)/j$ is non-decreasing, then $fg\in\mathcal C_{A^\times}$ with $A^\times(j)=(1+\frac1j)A(j)$, which is non-decreasing, and
$M^\times_j=(j+1)M_j$. Moreover $\mathfrak n^{(A^\times)}_{fg}\le N_A^{(e(1+1/(\lfloor\Lambda\rfloor+1)))}(e^{-\Lambda})$.
(c) In a regular class ($\gamma<\infty$), $\Lambda\le C_\gamma(\mathfrak n_f+\mathfrak n_g+1)$ with $C_\gamma=2+4\log(12e^{4+\gamma})$.
- In the Cauchy class $A=j/r$ ($\gamma=1$), (b) gives the linear rule
  $\mathfrak n^{(A^\times)}_{fg}<e^{2e/r}\big(C_1(\mathfrak n_f+\mathfrak n_g+1)+1\big)$.
- For $A=j\log(j+e)$, (b) gives $\mathfrak n^{(A^\times)}_{fg}\le(\mathfrak n_f+\mathfrak n_g)^{e^e+o(1)}$ as $\mathfrak n_f+\mathfrak n_g\to\infty$.

*Proof.* *Class.* By Leibniz, $|(fg)^{(j)}|\le\sum_k\binom jkM_kM_{j-k}\le2^jM_j$, since $M_kM_{j-k}\le M_0M_j=M_j$ by log-convexity.
Under (b), $m_k=M_k/k!$ is log-convex with $m_0=1$, so $\sum_k\binom jkM_kM_{j-k}=j!\sum_km_km_{j-k}\le(j+1)M_j$. Also
$(j+2)A(j+1)/(j+1)\ge(j+2)A(j)/j\ge(j+1)A(j)/j$.
*Lower bound for $\|fg\|$.* Let $\eta:=(3\Gamma(2n))^{-2n}$ and $E_f:=\{x\in[0,1]:|f(x)|\le\eta\|f\|\}$. If $|E_f|>1/3$, Theorem B with
$I=[0,1]$ gives $\|f\|\le(\Gamma(2\mathfrak n_f)/|E_f|)^{2\mathfrak n_f}\|f\|_{E_f}\le(\Gamma(2n)/|E_f|)^{2n}\eta\|f\|<(3\Gamma(2n))^{2n}\eta\|f\|=\|f\|$.
This uses that $\Gamma(\cdot)$ is non-decreasing and $\Gamma(2n)/|E_f|\ge1$. That is a contradiction, so $|E_f|\le1/3$; likewise
$|E_g|\le1/3$. At any $x\notin E_f\cup E_g$, $|fg(x)|>\eta^2\|f\|\|g\|$. With $\log(1/\|f\|)<\mathfrak n_f+1$ (Lemma 4.1(a)) this gives
$\log(1/\|fg\|)<\Lambda$.
*Bang degrees.* $\mathfrak n^{(2A)}_{fg}=N_{2A}(\|fg\|)=N^{(2e)}_A(\|fg\|)\le N^{(2e)}_A(e^{-\Lambda})$ by Lemma 4.1(a),(b). For (b), with
$m=\lfloor L\rfloor$: $S_{A^\times}(L,N)\ge\frac{m+1}{m+2}S_A(L,N)$, so $N_{A^\times}(e^{-L})\le N_A^{(e(m+2)/(m+1))}(e^{-L})$. Apply this with
$L=\Lambda$ after $N_{A^\times}(\|fg\|)\le N_{A^\times}(e^{-\Lambda})$.
*(c).* Use $n\le\mathfrak n_f+\mathfrak n_g+1$ and $\Gamma(2n)\le4e^{4+\gamma}$. For the Cauchy class, Lemma 4.1(c) with $\theta\le2e$. For
$j\log(j+e)$, the proof of Cor. 4.9(iv). $\square$

The polynomial loss in the class $j\log j$ comes from the Remez factor $e^{O(n)}$ in the lower bound for $\|fg\|$. Whether it can be
removed is not settled here.

**Proposition 5.5 (derivative rule) [proved].** Let $f\in\mathcal C_A$, $f\not\equiv0$, vanish somewhere on $[0,1]$ (so
$f'\not\equiv0$). Then
$f'/A(1)\in\mathcal C_{A_{+1}}$, $A_{+1}(j):=A(j+1)$, and, with $L':=\log(A(1)/\|f'\|)\ge0$,
$$\mathfrak n^{(A_{+1})}_{f'/A(1)}=N_A\big(e^{-(L'+1)}\big)-1\le N_A\big(e^{-(\mathfrak n_f+2+\log^+A(1))}\big)-1 .$$
In the Cauchy class this is $<e^{e/r}(\mathfrak n_f+3+\log^+(1/r))$. The vanishing hypothesis cannot be dropped: see the sheet's
example $f=\frac12+\varepsilon x$.

*Proof.* $\|(f'/A(1))^{(j)}\|\le M_{j+1}/M_1=\prod_{i\le j}A(i+1)$. Shift identity: $S_{A_{+1}}(L',N)=S_A(L'+1,N+1)$, hence
$N_{A_{+1}}(e^{-L'})=N_A(e^{-(L'+1)})-1$; this is Rainer's Lemma 2.8 [Rai1] in our notation. If $f(x_1)=0$ then $\|f\|\le\|f'\|$, so
$L'\le\log A(1)+\log(1/\|f\|)<\log A(1)+\mathfrak n_f+1$; conclude by monotonicity. $\square$

**Remark 5.6.**
- *Sums.* No rule is possible without a lower bound for $\|f+g\|$ (sheet example).
- *Change of variables.* This is §4. $f\mapsto f\circ\varphi$ maps $\mathcal C_A$ into $\mathcal C_{A^\varphi_\delta}$ with
  $\mathfrak n_{f\circ\varphi}=N_A^{((\kappa+\delta)e)}(\|f\|)$ for small $\|f\|$ (Prop. 4.4). No admissible class does better than
  threshold $\kappa e$ (Thm. 4.8).

---

## 6. Literature check (v3, 07:42 UTC)

*Searches done.* Web searches, with the full texts then read, for:
- "Bang degree" together with composition, diffeomorphism, change of variables, invariance, product, derivative, polynomial
  degree, Markov;
- sharp or optimal constants for composition and analytic change of variables in Denjoy–Carleman classes;
- Rainer–Schindl on composition, and Roumieu/Beurling stability.

*Texts read.*
- [NSV]: §1 in full, Theorem B with (1.7), §5.5.
- [Rai1]: Def. 2.5, Lemma 2.6, Lemma 2.8, Prop. 5.2, Appendix A.
- [Rai2]: Def. 2.4, Rem. 2.5, Prop. 3.3.
- [Rai23]: §6.1–6.2.
- [RS]: §2–3. [RS2]: Thm. 1. [RaiS]: §2.5.
- [BBK]: main theorems.

*What is known.*
- **Source.** [NSV] gives the definitions, Theorems A and B, and the N145 sentence, with no precise form; no other passage
  mentions diffeomorphisms.
- **Qualitative composition stability.**
  - Classical: log-convex weights give stability [Rou], [Kom].
  - Characterizations, assuming derivation closedness [RS], [RS2]: stability $\iff$ (FdB) $\iff$ $m_k^{1/k}$ almost increasing.
  - Pull-back by real-analytic maps is well defined as soon as $C^\omega\subseteq\mathcal E^{[M]}$ [RaiS, §2.5].
  - All these concern classes defined up to factors $C\rho^k$, so they are invariant under $M_k\mapsto q^kM_k$. That geometric
    factor is exactly what changes the Bang degree of slow classes (Lemma 4.1(b),(d)). They cannot decide N145.
- **Quantitative upper bounds with dilated weights.**
  - [Rai1, Prop. 5.2]: composition with polynomial curves gives the weight $a\mu$, with $a$ of order $e^2(d+1)^2$; not sharp.
  - [Rai2, Prop. 3.3]: $p\circ(x,f(x))$ is $(2\mu,\dots)$-smooth.
  - [RS, Prop. 3.1]: $f\circ g\in\mathcal E^{[M^\circ]}$ with factor $\rho_g(1+\rho_fC_g)$.
  - Bang degrees of dilated weights are computed in [Rai1, App. A]. Prop. A.1: the analytic weight gives a linear degree.
    Prop. A.3: $\mu_j=j\log(ej)$ gives $\mathbf D_{a\mu}\approx(j_0+1)^{e^{ae\pm1}}$.
  - Nowhere is there a lower bound for compositions, or a change-of-variables statement for the Bang degree.
- **Sharp loss under composition, different setting.** [BBK]: for blowing-down maps $\sigma$, $F\circ\sigma\in C_M$ implies
  $F\in C_{M^{(2)}}$, sharply. This concerns qualitative classes and a non-invertible map.
- **Polynomials.**
  - [Rai23, §6.1], with a weight adapted to $p$: $\lfloor en^2\rfloor$ (Markov), and $\lfloor en\rfloor$ for complex polynomials.
  - [Rai23, §6.2]: the analytic degree is at most 10 times the degree.
  - [Rai1, Ex. 1.4]: "the analogy … is limited".
  - V. A. Markov's inequality: [Mar], [BE, §5.1].
- **Calculus of the Bang degree.** Only the shift rule [Rai1, Lemma 2.8]. Bernstein-degree calculus is in [Roy], [NYa].

*Verdicts.*

| result | verdict |
|---|---|
| Lemma 4.1 | elementary; (b) is [Rai1, Lemma 2.6(3)] / [Rai2, Rem. 2.5] in other notation — known |
| Lemma 4.2, Thm 4.3 | classical technique (Faà di Bruno with majorants); content implicit in [Rai1, Prop. A.1] plus standard composition — not new |
| Prop. 4.4 | technique classical ([RS, Prop. 3.1], [Rai1, Prop. 5.2]); the sharp factor $(\kappa+\delta)^j$ for a diffeomorphism under $A(j)/j\to\infty$ alone was not found — new as far as I can tell, folklore type |
| Lemma 4.5, Cor. 4.6, Rem. 4.10, Lemma 4.12 | new as far as I can tell: lower bound $W_j\ge q^jM_j$ for every $q<\kappa$, via positivity in the rotated variable; Lemma 4.12 with bounded loss under $A(j)/j\to\infty$ only |
| Lemma 4.7 | ingredients classical ($\omega=\int\nu\,du/u$: [Man], [Kom]); the windowed comparison of Bang sums, uniform over all $M'\ge cq^jM$ with $o(1)$ defect — new as far as I can tell |
| Thm 4.8, Cor. 4.9, Thm 4.13 | new as far as I can tell: first lower bound for the Bang degree under a change of variables; sharp threshold $\kappa e$; dichotomy; sharp exponent $e^{e(\kappa-1)}$ for $j\log j$ |
| Prop. 5.1, Cor. 5.2 | V. A. Markov is classical; the exact fixed-class formula and the asymptotics (constant $2\,\mathrm{arcsinh}\sqrt r$; $d^{e^e}$ for $j\log j$) not found — new as far as I can tell, elementary. [Rai23, §6.1] treats the adapted-weight reading |
| Rem. 5.3 | elementary two-sided form of the sheet's remark |
| Prop. 5.4 | small-value-set argument from a Remez inequality is standard (Bernstein-degree theory); for the Bang degree new as far as I can tell |
| Prop. 5.5 | [Rai1, Lemma 2.8] plus the mean value theorem — elementary |

*References.*
- [Bang] Th. Bang, The theory of metric spaces applied to infinitely differentiable functions, Math. Scand. 1 (1953), 137–152.
- [NSV] F. Nazarov, M. Sodin, A. Volberg, Lower bounds for quasianalytic functions, I. How to control smooth functions?,
  Math. Scand. 95 (2004), 59–79, arXiv:math/0208233.
- [Rai1] A. Rainer, Effective quasianalytic Remez inequalities on tame sets, arXiv:2606.08183 (2026).
- [Rai2] A. Rainer, Bézout bounds and rational points on quasianalytic graphs, arXiv:2610.21725 (2026).
- [Rai23] A. Rainer, Quantitative tame properties of differentiable functions with controlled derivatives, Nonlinear Anal. 237
  (2023), 113372, arXiv:2208.04006.
- [RaiS] A. Rainer, Ultradifferentiable extension theorems: a survey, Expo. Math. 40 (2022), 679–757, arXiv:2107.01061.
- [RS] A. Rainer, G. Schindl, Composition in ultradifferentiable classes, Studia Math. 224 (2014), 97–131, arXiv:1210.5102.
- [RS2] A. Rainer, G. Schindl, Equivalence of stability properties for ultradifferentiable function classes, arXiv:1407.6673.
- [BBK] A. Belotto da Silva, E. Bierstone, A. Kiro, Sharp estimates for blowing down functions in a Denjoy–Carleman class,
  arXiv:2006.10580.
- [Rou] C. Roumieu, Ultra-distributions définies sur $\mathbb R^n$ et sur certaines classes de variétés différentiables,
  J. Analyse Math. 10 (1962/63), 153–192.
- [Kom] H. Komatsu, Ultradistributions I, J. Fac. Sci. Univ. Tokyo Sect. IA Math. 20 (1973), 25–105.
- [Man] S. Mandelbrojt, Séries adhérentes, régularisation des suites, applications, Gauthier-Villars, Paris, 1952.
- [Dyn] E. M. Dyn'kin, Pseudoanalytic extension of smooth functions. The uniform scale, Amer. Math. Soc. Transl. (2) 115 (1980),
  33–58. It is qualitative in the scale and contains nothing on the Bang degree.
- [Mar] V. A. Markov, Über Polynome, die in einem gegebenen Intervalle möglichst wenig von Null abweichen, Math. Ann. 77 (1916),
  213–258.
- [BE] P. Borwein, T. Erdélyi, Polynomials and Polynomial Inequalities, Springer, 1995.
- [Roy] N. Roytvarf, Ph.D. thesis, Weizmann Institute, 1996.
- [NYa] D. Novikov, S. Yakovenko, J. London Math. Soc. (2) 56 (1997), 305–319.

---

## 7. Final summary: what would change on the sheets (v4, 07:52 UTC)

*Reading note.* If $\mathfrak n_f$ and $\mathfrak n_{f\circ\varphi}$ are computed in the same class, they are equal, because both
depend only on $\|f\|=\|f\circ\varphi\|$. So N145 is meaningful only as a comparison of classes, as in readings (R1), (R1-neg), (R2).

**N145.**
- *Status.* "Settled under precise readings" for every quasianalytic class with $A(j)/j$ bounded or tending to $\infty$.
  Undecided only for weights with growth spurts: $\sup_k(M_k/k!)^{1/k}=\infty$ but $\liminf A(j)/j<\infty$.
- *Our progress.*
  1. Analytic-type classes ($M_k\le\alpha^kk!$): the linear bound (R1) holds (Thm 4.3).
  2. Every quasianalytic class with $A(j)/j\to\infty$ (e.g. $j\log j$, $j\log j\log\log j$), with no further regularity: (R1)
     fails for EVERY admissible class, and in fact $\inf_{A'}N_{A'}/N_A\to\infty$ (Thms 4.8, 4.13).
  3. The true invariance is threshold $e\mapsto\kappa e$, $\kappa=\max|\varphi'|$, sharp in both directions (Cor. 4.9(ii), Thm 4.13).
  4. Dichotomy: (R1) holds iff $\sup A(j)/j<\infty$, whenever $A(j)/j$ is bounded or tends to $\infty$ (Thm 4.13).
  5. For $j\log j$, the best distortion is $N_{A'}=N_A^{\gamma+o(1)}$ with $\gamma=e^{e(\kappa-1)}$ (Cor. 4.9(iv)).
  6. Proof devices:
     - extremal functions $a\,\mathrm{Re}(i^{-j}e^{i\lambda\Psi\circ\varphi^{-1}})$ with positivity in the rotated variable and
       slack $\theta'\le1-\eta$ (Lemma 4.12);
     - the window lemma (Lemma 4.7): Bang sums are monotone in $M$ up to $o(1)$ when $A(j)/j\to\infty$.
- *Previous results.* Add the dilated-weight upper bounds [Rai1, Prop. 5.2] and [Rai2, Prop. 3.3] (polynomial maps, no lower
  bounds), and the qualitative composition theory [RS], [RS2], [RaiS, §2.5]. Note that the latter is blind to geometric factors.
- *Still open.*
  - The growth-spurt weights above.
  - Optimal constants in the analytic case.
  - Multivariate versions.

**N143.**
- *Previous results.* Add [Rai23, §6.1–6.2]. The sheet says no paper bounds the Bang degree of a polynomial by its degree; [Rai23,
  §6.1] does so in the adapted-weight reading.
- *Our progress.*
  - Prop. 5.1: exact formula $N_A(e^{-\Lambda_A(d)})$ in a fixed class, normalization $\|P\|_{\mathcal C_A}=1$.
  - Cor. 5.2: linear with sharp constant $e^{e/r}\,2\,\mathrm{arcsinh}\sqrt r$ in the Cauchy class, the same constant as under the
    Bernstein–Walsh normalization; $d^{e^e+o(1)}$ for $j\log j$; quasi-polynomial for $j\log j\log\log j$.
  - Rem. 5.3: the recorded bound made two-sided, $\mathfrak n_f/\mathfrak B_f\to e^{e/r}$.

**N144.** *Our progress.*
- Product rule via Theorem B (Prop. 5.4): linear in the Cauchy class, polynomial in $j\log j$, with product class $2A$, or
  $(1+1/j)A$ when $A(j)/j$ is non-decreasing.
- Derivative rule for functions with a zero (Prop. 5.5).
- Change-of-variables rule (§4).
- The sum rule needs a lower bound for $\|f+g\|$.
