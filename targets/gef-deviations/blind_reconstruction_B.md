# Blind reconstruction B (second pass) — target `gef-deviations` (N078)

**Level 1.** Only the original hypotheses and the claimed conclusions H1–H3 (from the task message) were used, together with the
published first pass `paper/gef-deviations/main.tex` (notation and known results) and published literature (Krishnapur,
arXiv:math/0510588, read from a copy in `/tmp`, not saved in the repository).
**Not read:** `constructor_B.md`, `audit_hostile_B.md`, `code_B/`, `NOTE.md`, `AUDIT.md` (none of their parts were opened).
Scratch code (sanity checks only, no proof depends on it): `code_blind_B/`.

## Verdicts (level 1)

| Statement | Verdict | Key idea |
|---|---|---|
| H1 (uniform huge deviations, $h$ continuous) | **VALID** | Upper bound for $\mathbb P$: $n(r,h)\le M_+n(R_0r)$ plus a uniform overcrowding bound (Lemma 2, proved here from a Hermite-interpolation inequality for Taylor coefficients, Lemma 1). Lower bound: recentre at a maximum point of $h$ and force $k\approx\lambda/M_+$ zeros into $D(rw_0,\delta r)$ and none in the annulus up to radius $2R_0r$ (Rouché on two circles, Lemma 3). Both costs are $k^2\log(\sqrt k/r)(1+o(1))$. |
| H2 (polynomial scales) | **VALID** | Immediate from H1 with $\lambda=\tau r^\beta$. |
| H3 (boundary scale $\lambda=cr^2$, $h\in C^2_0$) | **VALID** | $c_\pm(c)>0$: exponential-moment bound over a lattice cell (first pass, Theorem A, reproved with side 3 and Gershgorin; or Cor. `cor:sharp`). $C_\pm(c)<\infty$ and the asymptotics $\frac{c^2}{2M_\pm^2}\log c$: Lemmas 2 and 3 at $k\asymp cr^2$, plus monotonicity in $c$. |

No statement was found false. One literature issue was found (§2): the upper bound in Krishnapur's overcrowding theorem for
$n(r)\ge r^2+\gamma r^\alpha$ ($\alpha>2$) is stated with its proof omitted in the arXiv version, and it is not uniform anyway; it is
not used here (Lemma 2 replaces it).

---

## 0. Setting, notation, elementary facts

$F(z)=\sum_{n\ge0}\zeta_n z^n/\sqrt{n!}$ with i.i.d. standard complex Gaussians $\zeta_n$ (density $\pi^{-1}e^{-|w|^2}$);
$\mathcal Z$ is its zero set with multiplicity (a.s. $F\not\equiv0$, so $\mathcal Z$ is discrete). For $\rho>0$ let
$n(\rho)=\#(\mathcal Z\cap\bar D(0,\rho))$ (closed disc; this only makes the upper bounds below stronger).
$h$ is real, continuous, compactly supported, $h\not\equiv0$; $n(r,h)=\sum_{a\in\mathcal Z}h(a/r)$,
$\bar n(r,h)=n(r,h)-\frac{r^2}{\pi}\int h\,dm$, $M_+=\max h$, $M_-=\max(-h)$, $\|h\|_1=\int|h|\,dm$.
Fix $R_0\ge1$ with $\operatorname{supp}h\subset D(0,R_0)$ (enlarging $R_0$ is harmless; $R_0\ge1$ is used only to have
$R_0r\ge1$ for $r\ge1$).

Elementary facts used below.

* (E1) If $\zeta$ is standard complex Gaussian, $|\zeta|^2\sim\mathrm{Exp}(1)$, so $\mathbb P\{|\zeta|\le\varepsilon\}=1-e^{-\varepsilon^2}$,
  which lies in $[\varepsilon^2/2,\ \varepsilon^2]$ for $0\le\varepsilon\le1$ (and is $\le\varepsilon^2$ for all $\varepsilon\ge0$);
  $\mathbb P\{|\zeta|>t\}=e^{-t^2}$.
* (E2) (Recentring; Lemma 2.1(b) of the first pass, a covariance computation.) For $z_0\in\mathbb C$,
  $\Phi(z)=F(z+z_0)e^{-z\bar z_0-|z_0|^2/2}$ has the law of $F$; its zero set is $\mathcal Z-z_0$ with the same multiplicities
  (the exponential factor has no zeros).
* (E3) $\frac{m^2}{2}\log m-\frac{m^2}{4}\ \le\ \sum_{i=1}^m i\log i\ \le\ \frac{(m+1)^2}{2}\log(m+1)$ for $m\ge1$.
  (Lower: $g(x)=x\log x$ satisfies $g(i)\ge\int_{i-1}^ig$ for every $i\ge1$, since $g$ is increasing on $[1/e,\infty)$ and
  $g\le0=g(1)$ on $[0,1]$; and $\int_0^m g=\frac{m^2}2\log m-\frac{m^2}4$. Upper: $g(i)\le\int_i^{i+1}g$ for $i\ge1$, and
  $\int_1^{m+1}g=\frac{(m+1)^2}2\log(m+1)-\frac{(m+1)^2}4+\frac14\le\frac{(m+1)^2}{2}\log(m+1)$.)
* (E4) $y\mapsto y^2\log(\sqrt y/\rho)$ is increasing on $[\rho^2,\infty)$ (derivative $2y\log(\sqrt y/\rho)+y/2>0$).

---

## 1. Lemma 1 (deterministic: zeros in a disc force small low Taylor coefficients)

**Lemma 1.** Let $f(z)=\sum_{j\ge0}c_jz^j$ be entire, $m\ge1$ an integer, $0<r<R$, and suppose $f$ has at least $m$ zeros in
$\bar D(0,r)$, counted with multiplicity. Put $f_{\ge m}(z)=\sum_{j\ge m}c_jz^j$ and $T=\max_{|w|=R}|f_{\ge m}(w)|$. Then
$$|c_j|\ \le\ T\,R^{-j}\Bigl(\frac{R+r}{R-r}\Bigr)^m\qquad(0\le j<m).$$

*Proof.* Choose $m$ of the zeros, $a_1,\dots,a_m\in\bar D(0,r)$ (a sub-multiset of the zero multiset), and let
$p(z)=\prod_{l=1}^m(z-a_l)=\sum_{i=0}^m e_iz^i$, $e_m=1$, $e_i=(-1)^{m-i}\sigma_{m-i}(a_1,\dots,a_m)$. Then
$|e_i|\le\binom{m}{i}r^{m-i}$, $f/p$ is entire, and $|p(w)|\ge(R-r)^m$ on $|w|=R$.

For $\varphi$ holomorphic on a neighbourhood of $\bar D(0,R)$ define (Hermite's interpolation formula)
$$L[\varphi](z)=\frac1{2\pi i}\oint_{|w|=R}\frac{\varphi(w)}{p(w)}\cdot\frac{p(w)-p(z)}{w-z}\,dw .$$
Since $\frac{p(w)-p(z)}{w-z}=\sum_{i=1}^m e_i\sum_{j=0}^{i-1}w^{i-1-j}z^j=\sum_{j=0}^{m-1}z^j\sum_{i=j+1}^{m}e_iw^{i-1-j}$,
$L[\varphi]$ is a polynomial of degree $\le m-1$. For $|z|<R$, Cauchy's formula $\varphi(z)=\frac1{2\pi i}\oint\frac{\varphi(w)}{w-z}dw$ gives
$\varphi(z)-L[\varphi](z)=p(z)\psi_\varphi(z)$ with $\psi_\varphi(z)=\frac1{2\pi i}\oint\frac{\varphi(w)}{p(w)(w-z)}dw$ holomorphic in $D(0,R)$.

Write $f=f_{<m}+f_{\ge m}$, $f_{<m}=\sum_{j<m}c_jz^j$. On $D(0,R)$,
$$q:=f_{<m}+L[f_{\ge m}]=f-\bigl(f_{\ge m}-L[f_{\ge m}]\bigr)=p\cdot\bigl(f/p-\psi_{f_{\ge m}}\bigr).$$
So the polynomial $q$, of degree $\le m-1$, vanishes at each $a_l$ to at least the multiplicity with which $a_l$ occurs among
$a_1,\dots,a_m$: it has at least $m$ zeros counted with multiplicity, hence $q\equiv0$. Therefore, for $j<m$,
$$c_j=-[z^j]\,L[f_{\ge m}]=-\frac1{2\pi i}\oint_{|w|=R}\frac{f_{\ge m}(w)}{p(w)}\sum_{i=j+1}^m e_iw^{i-1-j}\,dw ,$$
and, bounding the contour integral by $R\cdot\max$,
$$|c_j|\le R\cdot\frac{T}{(R-r)^m}\sum_{i=j+1}^m\binom mi r^{m-i}R^{i-1-j}\le \frac{T}{(R-r)^m}R^{-j}\sum_{i=0}^m\binom mi r^{m-i}R^{i}
=T\,R^{-j}\Bigl(\frac{R+r}{R-r}\Bigr)^m.\qquad\square$$

(Check $m=1$, $f=z-a$: $L[z]=a$, so $c_0=-a$, and the bound reads $|a|\le R(R+r)/(R-r)$. A random numerical check is in
`code_blind_B/check_lemmas.py`: over 3000 random $f=pg$ the worst ratio $|c_j|/\text{bound}$ was $0.18$.)

---

## 2. Lemma 2 (uniform overcrowding upper bound) — proved here, no external overcrowding theorem used

**What the literature gives (checked in the source).** Krishnapur (arXiv:math/0510588, the only arXiv version, v1) proves:
Theorem 1 (planar overcrowding) for a **fixed** radius $r$: $e^{-\frac12m^2\log m+O(m^2)}\le\mathbb P[n(r)\ge m]\le C_2e^{-(\frac12-\varepsilon)m^2\log m}$
with $C_2$ depending on $\varepsilon,r$; and Theorem 3 (`thm:verylarge`) for **fixed** $\alpha>2$, $\gamma>0$:
$\mathbb P[n(r)\ge r^2+\gamma r^\alpha]=e^{-(\alpha/2-1)\gamma^2r^{2\alpha}\log r(1+o(1))}$. For Theorem 3 only the lower bound is
proved; the text says "We omit the proof of the upper bound, as it follows the same lines as that of Theorem 1". Neither statement
is uniform in the way H1 needs (H1 contains e.g. $r=1$, $\lambda\to\infty$, and $\lambda=r^2\log r$), so I prove the needed bound.
(Consequence for the first pass: Remark `rem:krishnapur` of `main.tex` rests on an upper bound whose proof is omitted in print;
Lemma 2 below supplies one, uniformly.)

**Lemma 2.** For $r\ge1$ and every integer $m\ge36r^2$,
$$-\log\mathbb P\{n(r)\ge m\}\ \ge\ m^2\log\frac{\sqrt m}{r}-m^2\Bigl(\log12+\frac14\Bigr)-m\log(3r)-m\log(16m^2\log m)-\log3 .$$
Consequently, for every $\eta>0$ there is $K(\eta)\ge36$ such that $-\log\mathbb P\{n(r)\ge m\}\ge(1-\eta)\,m^2\log(\sqrt m/r)$ for all
$r\ge1$ and all integers $m\ge K(\eta)r^2$.

*Proof.* Put $R=3r$, so $\frac{R+r}{R-r}=2$, and $R^2=9r^2\le m/4$. Let $T=\max_{|w|=R}\bigl|\sum_{j\ge m}\zeta_jw^j/\sqrt{j!}\bigr|$; it is a
function of $(\zeta_j)_{j\ge m}$, hence independent of $(\zeta_j)_{j<m}$. Lemma 1 applied to $f=F$ ($c_j=\zeta_j/\sqrt{j!}$) shows that on
$\{n(r)\ge m\}$ we have $|\zeta_j|\le\sqrt{j!}\,R^{-j}2^mT$ for all $j<m$. Let $\tau=m\sqrt{\log m}\ (\ge1)$ and $t=4\tau R^m/\sqrt{m!}$. Then
$$\{n(r)\ge m\}\subset\{T>t\}\cup\{|\zeta_j|\le\varepsilon_j\ \forall j<m\},\qquad \varepsilon_j:=\sqrt{j!}\,R^{-j}2^m t .$$

*Tail.* For $j\ge m$, $R^j/\sqrt{j!}\le(R^m/\sqrt{m!})\,(R/\sqrt{m+1})^{j-m}\le(R^m/\sqrt{m!})\,2^{-(j-m)}$. If $|\zeta_{m+i}|\le\tau(3/2)^i$ for all
$i\ge0$, then $T\le\frac{R^m}{\sqrt{m!}}\sum_i2^{-i}\tau(3/2)^i=t$. Hence, by (E1) and $\tau\ge1$,
$\mathbb P\{T>t\}\le\sum_{i\ge0}e^{-\tau^2(9/4)^i}\le e^{-\tau^2}\sum_{i\ge0}e^{-((9/4)^i-1)}\le2e^{-\tau^2}$ (the last sum is $1.3037\ldots$).

*Head.* By independence and (E1), $\mathbb P\{|\zeta_j|\le\varepsilon_j\ \forall j<m\}\le\prod_{j<m}\varepsilon_j^2=e^{\Lambda}$, where
$\log\varepsilon_j^2=\log\frac{j!}{m!}+2(m-j)\log R+2m\log2+\log(16\tau^2)$. Since $\sum_{j=0}^{m-1}\log\frac{m!}{j!}=\sum_{i=1}^m i\log i$ and
$\sum_{j<m}2(m-j)=m(m+1)$, (E3) gives
$$\Lambda=-\sum_{i=1}^m i\log i+m(m+1)\log(3r)+m^2\log4+m\log(16\tau^2)\le-m^2\log\frac{\sqrt m}{r}+D,$$
$$D:=m^2\Bigl(\log12+\frac14\Bigr)+m\log(3r)+m\log(16m^2\log m)\ \ (\ge0).$$
*Combination.* As $r\ge1$, $\tau^2=m^2\log m=2m^2\log\sqrt m\ge m^2\log(\sqrt m/r)$, so
$\mathbb P\{n(r)\ge m\}\le2e^{-\tau^2}+e^{\Lambda}\le3\exp(-m^2\log(\sqrt m/r)+D)$, which is the first claim.

For the consequence put $u=\log(\sqrt m/r)\ge\log6$. Since $3r\le\sqrt m/2$ and $\log(16m^2\log m)\le\log16+3\log m$,
$$\frac{D+\log3}{m^2u}\le\frac{\log12+\frac14}{u}+\frac{4+3.5\log m}{m\log6}.$$
If $m\ge Kr^2$ with $r\ge1$, then $u\ge\frac12\log K$ and $m\ge K$, so the right side is $\le\eta$ for $K\ge K(\eta)$. $\square$

(The exact $\Lambda$ was compared with the closed-form bound for several $(r,m)$ in `code_blind_B/check_lemmas.py`; the bound held in
all cases. The explicit form of Lemma 2 is non-trivial only once $m/r^2$ is large, e.g. $\gtrsim10^3$; only the asymptotic form is
used below.)

*Consistency.* With $m=\lceil r^2+\gamma r^\alpha\rceil$, $\alpha>2$, Lemma 2 gives $-\log\mathbb P\ge(\alpha/2-1)\gamma^2r^{2\alpha}\log r(1+o(1))$,
i.e. the omitted upper bound of Krishnapur's Theorem 3; for fixed $r$ it gives $\frac12m^2\log m(1+o(1))$ (his Theorem 1). For
$m=p\rho^2$ with large fixed $p$ it gives $-\log\mathbb P\{n(\rho)\ge p\rho^2\}\ge p^2\rho^4(\frac12\log p-2.74)-o(\rho^4)$, compatible
with Ghosh–Nishry (arXiv:1609.00084, Theorem `thm:very_large_fluct` and the remark after it):
$\mathbb P\{n(r)=\lfloor pr^2\rfloor\}=\exp(-Z_pr^4+O(r^2\log^2r))$ with $Z_p=\frac14p^2(2\log p-1)$ for $p\ge e$ (checked in the source).

---

## 3. Lemma 3 (pile-up event: $k$ zeros in a small disc, none in a surrounding annulus)

**Lemma 3.** Let $\Phi=\sum_{j\ge0}\xi_jz^j/\sqrt{j!}$ with i.i.d. standard complex Gaussian $\xi_j$. Let $k\ge1$ be an integer and
$0<R_1<R_2$ with $R_1^2\le k/e$ and $R_2^2\le(k+1)/16$. Put $\varepsilon_j=R_1^{k-j}\sqrt{j!/k!}\,/(3k)$ for $j<k$ and
$$E=\{|\xi_j|\le\varepsilon_j\ (j<k)\}\cap\{|\xi_k|\ge1\}\cap\{|\xi_j|\le2^{j-k}/3\ (j>k)\}.$$
(i) On $E$, for $R\in\{R_1,R_2\}$, $\Phi$ has no zero on $\{|z|=R\}$ and exactly $k$ zeros (with multiplicity) in $D(0,R)$. Hence on $E$
every zero $b$ of $\Phi$ satisfies $|b|<R_1$ or $|b|\ge R_2$, and exactly $k$ of them satisfy $|b|<R_1$.

(ii) $\log\mathbb P(E)\ge-k^2\log(\sqrt k/R_1)-E_3(k,R_1)$, with
$E_3(k,R_1)=k\log^+(1/R_1)+k(\frac12+\log18)+(3k+\frac12)\log(k+1)+2.24$.

*Proof.* (i) Let $R\in\{R_1,R_2\}$. Head: $\sum_{j<k}\varepsilon_jR^j/\sqrt{j!}=\sum_{j<k}\frac{R_1^{k-j}R^j}{3k\sqrt{k!}}\le\frac13\frac{R^k}{\sqrt{k!}}$,
since $R_1^{k-j}R^j\le R^k$. Tail: for $j>k$, $\frac{R_2^j}{\sqrt{j!}}\le\frac{R_2^k}{\sqrt{k!}}\bigl(\frac{R_2}{\sqrt{k+1}}\bigr)^{j-k}\le\frac{R_2^k}{\sqrt{k!}}4^{-(j-k)}$,
so $\sum_{j>k}\frac{2^{j-k}}3\frac{R_2^j}{\sqrt{j!}}\le\frac{R_2^k}{3\sqrt{k!}}\sum_{i\ge1}2^{-i}=\frac13\frac{R_2^k}{\sqrt{k!}}$; and for $R_1$, using
$(R_1/R_2)^j\le(R_1/R_2)^k$ for $j>k$, $\sum_{j>k}\frac{2^{j-k}}3\frac{R_1^j}{\sqrt{j!}}\le\bigl(\frac{R_1}{R_2}\bigr)^k\frac13\frac{R_2^k}{\sqrt{k!}}=\frac13\frac{R_1^k}{\sqrt{k!}}$.
So on $E$, for $|z|=R$: $\bigl|\Phi(z)-\xi_kz^k/\sqrt{k!}\bigr|\le\frac23\frac{R^k}{\sqrt{k!}}<|\xi_k|\frac{R^k}{\sqrt{k!}}=|\xi_kz^k/\sqrt{k!}|$.
By Rouché's theorem $\Phi$ has no zero on $|z|=R$ and exactly $k$ zeros in $D(0,R)$. Applying this to $R_1$ and $R_2$ gives the rest.

(ii) First, $\varepsilon_j\le1/(3k)$: $9k^2\varepsilon_j^2=e^{S(j)}$ with $S(j)=\sum_{i=j+1}^k\log(R_1^2/i)$; the increments
$S(j+1)-S(j)=\log((j+1)/R_1^2)$ increase with $j$, so $S$ is convex on $\{0,\dots,k\}$ and $\max S=\max(S(0),S(k))$; $S(k)=0$ and
$S(0)=\log(R_1^{2k}/k!)\le k\log(eR_1^2/k)\le0$ (by $k!\ge(k/e)^k$). Hence by (E1) and independence,
$$\log\mathbb P(E)\ge\sum_{j<k}\log\frac{\varepsilon_j^2}2-1+\log c_1,\qquad c_1=\prod_{i\ge1}\bigl(1-e^{-4^i/9}\bigr)=0.2979\ldots\ (\log c_1\ge-1.24),$$
using $\mathbb P\{|\xi_k|\ge1\}=e^{-1}$. Next $\sum_{j<k}\log\varepsilon_j^2=\sum_{j<k}S(j)-k\log(9k^2)=-\sum_{i=1}^ki\log i+k(k+1)\log R_1-k\log(9k^2)$,
and by (E3) $\sum_{i\le k}i\log i\le\frac{(k+1)^2}2\log(k+1)\le\frac{k^2}2\log k+\frac k2+(k+\frac12)\log(k+1)$ (using
$\frac{k^2}{2}\log(1+\frac1k)\le\frac k2$). With $k\log R_1\ge-k\log^+(1/R_1)$ and $k\log(9k^2)+k\log2\le k\log18+2k\log(k+1)$ this gives (ii). $\square$

(Lemma 3's domination inequalities and $S\le0$ were also checked numerically at the extreme admissible values of $R_1,R_2$ for
$k\in\{20,64,200,1000\}$ in `code_blind_B/check_lemmas.py`.)

*Consistency.* For $R_1=\rho$, $k=\lfloor p\rho^2\rfloor$ with $p>16$ (so that some $R_2>R_1$ is admissible): on $E$ there is no zero on
$|z|=\rho$, so $n(\rho)=k$, and the proof of Lemma 3, keeping the term $-\frac{(k+1)^2}4+\frac14$ of (E3) that was dropped in (ii), gives
$-\log\mathbb P\{n(\rho)=k\}\le p^2\rho^4(\frac12\log p-\frac14)+O(\rho^2\log\rho)$. This is
exactly $Z_p\rho^4$ with the Ghosh–Nishry constant $Z_p=\frac14p^2(2\log p-1)$ ($p\ge e$): consistent, and the pile-up event is even
sharp at order $\rho^4$ there.

---

## 4. Proof of H1 (uniform huge deviations; $h$ only continuous)

Precise form proved: if $M_+>0$, then for every $\varepsilon\in(0,\frac12)$ there is $K=K(h,\varepsilon)$ such that for **all** $r\ge1$ and all
$\lambda\ge Kr^2$,
$$(1-\varepsilon)^4\Bigl(\frac{\lambda}{M_+}\Bigr)^2\log\frac{\sqrt\lambda}{r}\ \le\ -\log\mathbb P\{\bar n(r,h)>\lambda\}\ \le\ \frac{(1+\varepsilon)^4}{(1-\varepsilon)^2}\Bigl(\frac{\lambda}{M_+}\Bigr)^2\log\frac{\sqrt\lambda}{r}.$$
Since $\log(\sqrt\lambda/r)=\frac12\log(\lambda/r^2)\to\infty$, this is exactly
$\log\mathbb P\{\bar n(r,h)>\lambda\}=-(1+o(1))(\lambda/M_+)^2\log(\sqrt\lambda/r)$ as $\lambda/r^2\to\infty$, uniformly in $r\ge1$.

### 4.1 Lower bound for $-\log\mathbb P$ (upper bound for the probability)

Every zero $a$ contributes $h(a/r)\le M_+\mathbf 1\{h(a/r)>0\}\le M_+\mathbf 1\{|a|<R_0r\}$, so $n(r,h)\le M_+\,n(R_0r)$. On
$\{\bar n(r,h)>\lambda\}$ we have $n(r,h)>\lambda+\frac{r^2}\pi\int h\ge\lambda-\frac{r^2}\pi\|h\|_1$, hence
$$n(R_0r)>x:=\frac{\lambda-r^2\|h\|_1/\pi}{M_+},\qquad\text{so } n(R_0r)\ge m:=\lceil x\rceil\ \ (\text{if }x>0).$$
Let $\rho=R_0r\ge1$ and let $K(\varepsilon)$ be the constant of Lemma 2 (with $\eta=\varepsilon$). Take $\lambda\ge K_1r^2$ with
$K_1=\max\{\frac{\|h\|_1}{\pi\varepsilon},\ \frac{K(\varepsilon)R_0^2M_+}{1-\varepsilon}\}$. Then $x\ge(1-\varepsilon)\lambda/M_+$ and
$m\ge x\ge K(\varepsilon)\rho^2$, so by Lemma 2 and (E4) ($x\ge\rho^2$),
$$-\log\mathbb P\{\bar n(r,h)>\lambda\}\ge-\log\mathbb P\{n(\rho)\ge m\}\ge(1-\varepsilon)m^2\log\frac{\sqrt m}\rho\ge(1-\varepsilon)x^2\log\frac{\sqrt x}\rho .$$
Here $x^2\ge(1-\varepsilon)^2(\lambda/M_+)^2$ and $\log\frac{\sqrt x}{\rho}\ge\log\frac{\sqrt\lambda}r-a_1$ with
$a_1=\bigl|\frac12\log\frac{1-\varepsilon}{M_+}-\log R_0\bigr|$, which is $\ge(1-\varepsilon)\log\frac{\sqrt\lambda}r$ once
$\frac{\varepsilon}{2}\log\frac{\lambda}{r^2}\ge a_1$. So for $\lambda\ge Kr^2$ with $K\ge\max(K_1,e^{2a_1/\varepsilon})$ we get the left inequality
$-\log\mathbb P\ge(1-\varepsilon)^4(\lambda/M_+)^2\log(\sqrt\lambda/r)$.

### 4.2 Upper bound for $-\log\mathbb P$ (lower bound for the probability)

Fix $w_0$ with $h(w_0)=M_+$ (a maximum exists: $h$ is continuous with compact support and $M_+>0$); then $|w_0|<R_0$. By continuity
pick $\delta\in(0,1]$ with $h\ge(1-\varepsilon)M_+$ on $D(w_0,\delta)$. Let $r\ge1$ and put (E2)
$\Phi(z)=F(z+rw_0)e^{-z\,\overline{rw_0}-r^2|w_0|^2/2}$, a Gaussian entire function whose zeros are $b=a-rw_0$, $a\in\mathcal Z$. Let
$$k=\Bigl\lfloor\frac{\lambda+r^2\|h\|_1/\pi}{(1-\varepsilon)M_+}\Bigr\rfloor+1,\qquad R_1=\delta r,\qquad R_2=2R_0r .$$
If $\lambda\ge64R_0^2M_+r^2$ then $k\ge\lambda/M_+\ge64R_0^2r^2$, so $R_2^2=4R_0^2r^2\le k/16$ and $R_1^2\le r^2\le k/e$; also $R_1<R_2$.
Lemma 3 applies to $\Phi$. On its event $E$: each zero $b$ of $\Phi$ has $|b|<R_1$ (exactly $k$ of them) or $|b|\ge R_2$. If $|b|\ge R_2$
then $|w_0+b/r|\ge2R_0-|w_0|>R_0$ and $h(a/r)=h(w_0+b/r)=0$; if $|b|<R_1$ then $w_0+b/r\in D(w_0,\delta)$ and $h(a/r)\ge(1-\varepsilon)M_+$.
Hence on $E$,
$$n(r,h)\ge k(1-\varepsilon)M_+>\lambda+\frac{r^2}\pi\|h\|_1,\qquad\bar n(r,h)\ge n(r,h)-\frac{r^2}{\pi}\|h\|_1>\lambda ,$$
and by Lemma 3(ii) (note $\log^+(1/R_1)\le\log(1/\delta)$ as $r\ge1$)
$$-\log\mathbb P\{\bar n(r,h)>\lambda\}\le-\log\mathbb P(E)\le k^2\log\frac{\sqrt k}{\delta r}+E_3(k,\delta r).$$
Now, for $\lambda/r^2$ large (depending only on $h,\varepsilon,\delta$), uniformly in $r\ge1$:
(a) $k\le\frac{(1+\varepsilon)\lambda}{(1-\varepsilon)M_+}$, because $\frac{r^2\|h\|_1}\pi+(1-\varepsilon)M_+\le r^2(\frac{\|h\|_1}\pi+M_+)\le\varepsilon\lambda$ once
$\lambda/r^2\ge(\|h\|_1/\pi+M_+)/\varepsilon$;
(b) $\log\frac{\sqrt k}{\delta r}\le\log\frac{\sqrt\lambda}r+a_2\le(1+\varepsilon)\log\frac{\sqrt\lambda}r$, with
$a_2=\bigl|\frac12\log\frac{1+\varepsilon}{(1-\varepsilon)M_+}\bigr|+\log\frac1\delta$, once $\frac\varepsilon2\log\frac\lambda{r^2}\ge a_2$;
(c) $E_3(k,\delta r)\le\varepsilon k^2\log\frac{\sqrt k}{\delta r}$: indeed $k\ge\lambda/M_+\ge(\lambda/r^2)/M_+\to\infty$,
$\log\frac{\sqrt k}{\delta r}\ge\frac12\log\frac{\lambda}{M_+r^2}\to\infty$, and
$E_3(k,\delta r)/(k^2\log\frac{\sqrt k}{\delta r})\le\bigl(\log\frac1\delta+\frac12+\log18+4\log(k+1)+2.24\bigr)/\bigl(k\log\frac{\sqrt k}{\delta r}\bigr)\to0$.
Combining, $-\log\mathbb P\{\bar n(r,h)>\lambda\}\le(1+\varepsilon)\cdot\frac{(1+\varepsilon)^2}{(1-\varepsilon)^2}\cdot(1+\varepsilon)\,(\lambda/M_+)^2\log(\sqrt\lambda/r)$,
which is the right inequality. All thresholds depend only on $h$ and $\varepsilon$ (through $R_0,\|h\|_1,M_+,\delta$), not on $r\ge1$. $\square$

### 4.3 The case $M_+=0$, and the lower tail

If $M_+=0$ then $h\le0$, $h\not\equiv0$, so $\int h=-\|h\|_1$ and $n(r,h)\le0$; thus $\bar n(r,h)\le\frac{r^2}\pi\|h\|_1$ surely (a.s. the
sum is finite), and $\mathbb P\{\bar n(r,h)>\lambda\}=0$ for $\lambda\ge\frac{r^2}\pi\|h\|_1$. For the lower tail note
$-\bar n(r,h)=\bar n(r,-h)$ and $\max(-h)=M_-$; apply everything to $-h$ (same $R_0$, same $\|\cdot\|_1$).

**Verdict H1: VALID** (complete proof above; it uses only continuity and compact support of $h$; the overcrowding upper bound is
Lemma 2, proved here, not taken from the literature).

---

## 5. Proof of H2 (polynomial scales)

Let $\beta>2$, $\tau>0$, $M_+>0$, $\lambda=\tau r^\beta$. For $r\ge1$, $\lambda/r^2=\tau r^{\beta-2}\to\infty$ as $r\to\infty$, so by H1
$$\log\mathbb P\{\bar n(r,h)>\tau r^\beta\}=-(1+o(1))\frac{\tau^2r^{2\beta}}{M_+^2}\Bigl[\bigl(\tfrac\beta2-1\bigr)\log r+\tfrac12\log\tau\Bigr]
=-(1+o(1))\bigl(\tfrac\beta2-1\bigr)\Bigl(\frac\tau{M_+}\Bigr)^2r^{2\beta}\log r,$$
because $\frac12\log\tau=o(\log r)$ and $\beta/2-1>0$. The lower tail follows from H1 for $-h$.

**Verdict H2: VALID** (direct consequence of H1). Remark: for H2 alone the uniformity of H1 is not needed, but the upper bound for the
probability still needs an overcrowding bound at $\rho=R_0r$, $m\approx\tau r^\beta/M_+$ (a fixed power of $\rho$), i.e. exactly the part of
Krishnapur's Theorem 3 whose proof is omitted in print; Lemma 2 covers it.

---

## 6. Proof of H3 (the boundary scale $\lambda=cr^2$)

Assume $h\in C^2_0$, $M_+>0$; write $P_c(r)=\mathbb P\{\bar n(r,h)>cr^2\}$, $c_+(c)=\liminf_r r^{-4}(-\log P_c(r))$, $C_+(c)=\limsup_r(\cdots)$.
$P_c(r)$ is non-increasing in $c$, so $c_+$ and $C_+$ are non-decreasing. The lower tail follows by applying everything to $-h$
($M_+(-h)=M_-$, same $R_0$, $\|h\|_1$, $\|\Delta h\|_\infty$). Precise form proved:

* (a) $c_+(c)\ge\frac{2\pi c}{9G}>0$ for every $c>0$, where $G=\|\Delta h\|_\infty>0$ (the first pass, Corollary `cor:sharp`, even gives
  $c_+(c)\ge4c/A_+$);
* (b) for every $\varepsilon\in(0,\frac12)$, with $\delta=\delta(\varepsilon)$ as in §4.2 and $\kappa_\varepsilon(c)=\frac{c+\|h\|_1/\pi}{(1-\varepsilon)M_+}$:
  $C_+(c)\le\kappa_\varepsilon^2\bigl(\frac12\log\kappa_\varepsilon+\log\frac1\delta\bigr)<\infty$ whenever $c\ge64R_0^2M_+$, hence $C_+(c)<\infty$ for every $c>0$;
* (c) with $\kappa_-(c)=\frac{c-\|h\|_1/\pi}{M_+}$: $c_+(c)\ge\kappa_-^2\bigl(\frac12\log\frac{\kappa_-}{R_0^2}-\log12-\frac14\bigr)$ whenever $\kappa_-\ge36R_0^2$;
* hence $c_+(c)\sim C_+(c)\sim\frac{c^2}{2M_+^2}\log c$ as $c\to\infty$.

### 6.1 Part (a): an exponential-moment bound (reproof of the first pass's Theorem A with lattice side $L=3$)

Notation: $\hat F(z)=F(z)e^{-|z|^2/2}$, $u=\log|\hat F|$, $g_r(z)=(\Delta h)(z/r)$, $\gamma$ Euler's constant, $X_r=2\pi r^2\bar n(r,h)$.

1. *Identity* (first pass, Lemma `lem:identity`; checked): a.s. $X_r=\int g_r(u+\frac\gamma2)\,dm$. Reason: $\frac1{2\pi}\Delta\log|F|=\sum_{a}\delta_a$
   in $\mathcal D'$, extended to $C^2_0$ test functions by mollification; with $\varphi=h(\cdot/r)$, $\Delta\varphi=r^{-2}g_r$,
   $\int g_r\frac{|z|^2}2dm=r^2\int h(z/r)\,\Delta\frac{|z|^2}{2}dm=2r^4\int h$, and $\int g_r=0$. Here $C^2$ is essential.
2. *Jensen over a cell* (first pass, Lemma `lem:jensen`; checked): with $Q=[0,3)^2$ and $S(y)=\sum_{k\in\mathbb Z^2}g_r(y+3k)\,(u(y+3k)+\frac\gamma2)$,
   a.s. $X_r=\int_QS\,dm$ (Fubini; $g_r(u+\gamma/2)\in L^1$ a.s.), so Jensen for $m|_Q/9$ and Tonelli give $\mathbb Ee^{\theta X_r}\le\sup_{y\in Q}\mathbb Ee^{9\theta S(y)}$.
3. *One cell.* Fix $y$, let $z_k=y+3k$, $K_y=\{k:g_r(z_k)\ne0\}$, $N=|K_y|\le\pi(R_0r+3\sqrt2)^2/9$ (the squares $z_k+Q$, $k\in K_y$, are disjoint,
   have area 9 and lie in $D(0,R_0r+3\sqrt2)$). $V=(\hat F(z_k))_{k\in K_y}$ is centred circular Gaussian with covariance
   $\Sigma_{kl}=e^{z_k\bar z_l-(|z_k|^2+|z_l|^2)/2}$, $\Sigma_{kk}=1$, $|\Sigma_{kl}|=e^{-|z_k-z_l|^2/2}$. Gershgorin: all eigenvalues lie in
   $[1-\epsilon_3,1+\epsilon_3]$, $\epsilon_3=\sum_{0\ne v\in\mathbb Z^2}e^{-9|v|^2/2}=0.04493\ldots\le0.045$. Since the density of $V$ is at most
   $\pi^{-N}(1-\epsilon_3)^{-N}e^{-|v|^2/(1+\epsilon_3)}$ and $\frac1\pi\int_{\mathbb C}|v|^\beta e^{-|v|^2/s}dm=s^{1+\beta/2}\Gamma(1+\frac\beta2)$ ($\beta>-2$),
   $$\mathbb E\prod_k|V_k|^{\beta_k}\le\Bigl(\frac{1+\epsilon_3}{1-\epsilon_3}\Bigr)^N\prod_k(1+\epsilon_3)^{\beta_k/2}\Gamma\bigl(1+\tfrac{\beta_k}2\bigr).$$
   Take $\theta=\frac1{9G}$ and $\beta_k=9\theta g_r(z_k)\in[-1,1]$, so $e^{9\theta S(y)}=\prod_k|V_k|^{\beta_k}e^{\gamma\beta_k/2}$ and
   $\log\mathbb Ee^{9\theta S(y)}\le N\bigl[\log\frac{1+\epsilon_3}{1-\epsilon_3}+\frac12\log(1+\epsilon_3)+\max_{|x|\le1/2}(\log\Gamma(1+x)+\gamma x)\bigr]\le0.53\,N$,
   using $\log\Gamma(1+x)+\gamma x=\sum_{j\ge2}\frac{(-1)^j\zeta(j)}jx^j\le\zeta(2)x^2\le0.412$ for $|x|\le\frac12$ (numerically the bracket is $0.3957$).
4. *Chernoff.* $P_c(r)=\mathbb P\{X_r>2\pi cr^4\}\le\exp\bigl(-2\pi\theta cr^4+0.53\pi(R_0r+3\sqrt2)^2/9\bigr)$, so $c_+(c)\ge2\pi\theta c=\frac{2\pi c}{9G}$.

($G>0$ because $\Delta h\equiv0$ would make $h$ harmonic with compact support, hence $0$.) For merely continuous $h$, part (c) below still
gives $c_+(c)>0$ for $c$ so large that $\kappa_->144e^{1/2}R_0^2$; the $C^2$ hypothesis is used only for small $c$.

### 6.2 Part (b): $C_+(c)<\infty$

Let $c\ge64R_0^2M_+$ and $\lambda=cr^2$, $r\ge1$. Then $\lambda\ge64R_0^2M_+r^2$, so the construction of §4.2 applies verbatim (it needed
only that inequality and $r\ge1$) and gives, with $k=\lfloor\kappa_\varepsilon r^2\rfloor+1$,
$$-\log P_c(r)\le k^2\log\frac{\sqrt k}{\delta r}+E_3(k,\delta r),\qquad E_3(k,\delta r)=O(r^2\log r).$$
As $r\to\infty$, $k/r^2\to\kappa_\varepsilon$, so $r^{-4}k^2\log\frac{\sqrt k}{\delta r}\to\kappa_\varepsilon^2(\frac12\log\kappa_\varepsilon+\log\frac1\delta)$; this is (b) for
large $c$, and monotonicity of $C_+$ gives $C_+(c)<\infty$ for all $c>0$.

### 6.3 Part (c) and the asymptotics

Let $\kappa_-=\kappa_-(c)\ge36R_0^2$ and $r\ge1$. As in §4.1 (with $\lambda=cr^2$), $\{\bar n(r,h)>cr^2\}\subset\{n(\rho)\ge m\}$ with $\rho=R_0r\ge1$ and
$m=\lceil\kappa_-r^2\rceil\ge36\rho^2$. The explicit form of Lemma 2 gives
$$-\log P_c(r)\ge m^2\log\frac{\sqrt m}\rho-m^2\Bigl(\log12+\frac14\Bigr)-m\log(3\rho)-m\log(16m^2\log m)-\log3 .$$
Divide by $r^4$ and let $r\to\infty$ ($m/r^2\to\kappa_-$; the last three terms are $O(r^2\log r)$): $c_+(c)\ge\kappa_-^2(\frac12\log\frac{\kappa_-}{R_0^2}-\log12-\frac14)$.

*Asymptotics.* As $c\to\infty$, $\kappa_-\sim c/M_+$ and $\kappa_\varepsilon\sim c/((1-\varepsilon)M_+)$, while $\log R_0$, $\log12+\frac14$, $\log\frac1\delta$ are constants. Hence
$$\liminf_{c\to\infty}\frac{c_+(c)}{\frac{c^2}{2M_+^2}\log c}\ge1,\qquad\limsup_{c\to\infty}\frac{C_+(c)}{\frac{c^2}{2M_+^2}\log c}\le\frac1{(1-\varepsilon)^2}\ \ \text{for every }\varepsilon\in(0,\tfrac12),$$
and with $c_+\le C_+$ this gives $c_+(c)\sim C_+(c)\sim\frac{c^2}{2M_+^2}\log c$. $\square$

**Verdict H3: VALID.** (The first two claims use $h\in C^2_0$ only for $c_\pm(c)>0$ at small $c$; the asymptotics need only continuity.)

*Consistency with the first pass.* For small $c$ the first pass gives $(\frac4{A_+}-\delta)c\le c_+(c)\le C_+(c)\le(\frac4{A_+}+\delta)c$
(Theorem `thm:huge`(b)); for large $c$ the rate is $\frac{c^2}{2M_+^2}\log c\gg\frac{4c}{A_+}$, in agreement with $c_+(c)\ge4c/A_+$ (Corollary
`cor:sharp`). So the linear regime of the first pass and the quadratic-logarithmic regime of H1 meet at the scale $\lambda\asymp r^2$, with
the crossover at $c\log c\asymp M_+^2/A_+$. The unproved remark of Ghosh–Nishry (§8.5), $-\log\mathbb P\ge C\lambda^2/\|\nabla h\|_2^2-O(r^2\log^2r)$, is
compatible with H1/H3 (it is weaker by the factor $\log(\sqrt\lambda/r)$ when $\lambda\gg r^2$).

---

## 7. Notes for the comparison with the written proof (not read, by the blindness rules)

Points where a written proof of H1–H3 could go wrong, and how they are handled here; the coordinator can check the written proof
against them.

1. **Source of the overcrowding upper bound.** Krishnapur's planar Theorem 1 is for a fixed radius (constants depend on $r$), and the
   upper half of his Theorem 3 is not proved in print. A proof of H1 (uniform in $r\ge1$, including $r=1$, $\lambda\to\infty$ and
   $\lambda/r^2\to\infty$ slower than any power) must prove its own overcrowding bound, uniform in the radius $\rho\ge1$ and in
   $m/\rho^2\to\infty$. Here: Lemma 2 (radius $R=3r$ in Lemma 1, tail truncation at $\tau=m\sqrt{\log m}$).
2. **Zeros where $h<0$.** In the lower bound for the probability, piling up $k$ zeros near $rw_0$ is not enough: the other zeros in
   $\operatorname{supp}h(\cdot/r)$ could contribute negatively. Here they are excluded by the second Rouché circle $R_2=2R_0r$, which needs
   $R_2^2\le(k+1)/16$, i.e. $\lambda\ge64R_0^2M_+r^2$; alternatively one may allow $O(r^2)$ extra zeros, which cost nothing at the
   order $\lambda^2$. At $\lambda=cr^2$ this restricts the construction to large $c$; small $c$ follows by monotonicity in $c$.
3. **Positivity of $c_\pm(c)$ for small $c$.** The overcrowding bound alone gives $c_\pm(c)>0$ only for $c\gtrsim\|h\|_1/\pi+240R_0^2M_\pm$; small $c$
   needs the $C^2$ hypothesis (Theorem A of the first pass, or Cor. `cor:sharp`).
4. **Logarithmic factor.** All constants that are lost ($\log12+\frac14$ in Lemma 2, $\log\frac1\delta$ and $\frac{(k+1)^2}{4}$ in Lemma 3,
   $\log R_0$, $\log M_+$) enter as additive constants next to $\log(\sqrt\lambda/r)$ or $\frac12\log c$, so they are negligible exactly
   because $\lambda/r^2\to\infty$ in H1 and $c\to\infty$ in H3. For fixed $c$ the second-order term of $c_\pm(c)$ is not determined (the
   bounds differ by $O(c^2)$ against the main term $\frac{c^2}{2M_\pm^2}\log c$); H3 does not claim it.

Scratch code: `code_blind_B/check_lemmas.py` and its output `code_blind_B/check_lemmas_output.txt` (numerical sanity checks of Lemma 1,
of the constants $c_1$, $\epsilon_3$, of (E3), of the exponent $\Lambda$ in Lemma 2, and of the Rouché inequalities in Lemma 3; evidence
only).

**Final record: blind reconstruction B, level 1 — H1 VALID, H2 VALID, H3 VALID.**
