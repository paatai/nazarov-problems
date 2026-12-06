# Constructor A — target `abn-constant`: AB1 (full proof), AB3 (notes)

The literature check (AB2) is in `literature.md`. Code and outputs are in `code/`. Tags:

- **[proved]**: complete proof written in this file. It is not yet audited in the sense of ROLES.md.
- **[conditional on X]**: proved here assuming the stated input X.
- **[numerical]**: evidence only, never proof.
- **[failed]**: attempted, no result.

Every cited theorem is stated with its hypotheses where it is used.

## 0. Results at a glance

**Main theorem (AB1)** [proved, §7]. Let $E,\Sigma\subset\mathbb R$ be bounded intervals, $L:=|E||\Sigma|$, $c:=\frac\pi2L$. Then
$$C(E,\Sigma)=\frac1{1-\sqrt{\lambda_0(c)}},\qquad C'(E,\Sigma)=\frac{\lambda_0(c)}{1-\lambda_0(c)}.$$
Here $\lambda_0(c)$ is the top eigenvalue of the sinc kernel $\frac{\sin c(s-u)}{\pi(s-u)}$ on $L^2(-1,1)$. Both best constants are attained. For $L\ge 4/\pi$,
$$\frac{e^{\pi L}}{5\pi L}\ \le\ C(E,\Sigma)\ \le\ 39\Bigl(1+\frac{\pi L}2\Bigr)e^{\pi L},\qquad
\frac{e^{\pi L}}{5\pi L}-1\ \le\ C'(E,\Sigma)\ \le\ 20\Bigl(1+\frac{\pi L}2\Bigr)e^{\pi L}.$$
So $\frac1L\log C\to\pi$ and $\frac1L\log C'\to\pi$ along intervals. Nazarov's conjectured inequality $C\le A_\delta e^{(\frac\pi2+\delta)\mu(E)\mu(\Sigma)}$ is **false for every $\delta\in(0,\frac\pi2)$**, and so is the same inequality for $C'$. For each $\eta<\pi$, $C(E,\Sigma)\ge e^{\eta L}$ as soon as $L\ge4/\pi$ and $e^{(\pi-\eta)L}\ge5\pi L$. The interval exponent $\pi$ is sharp in both directions. An explicit refuting function is given in §8.

| id | claim | tag | where |
|---|---|---|---|
| A1 | Two projections: $C=1/(1-\|PQ\|)$, $C'=\|PQ\|^2/(1-\|PQ\|^2)$; attainment of $C$ ⇔ attainment of $\|PQ\|$; attained for finite-measure $E,\Sigma$ | [proved] | §2 |
| A2 | Intervals: $\|P_EP_{\hat\Sigma}\|^2=\lambda_0(2\pi ab)$, $2\pi ab=\frac\pi2\lvert E\rvert\lvert\Sigma\rvert$ (Nazarov's normalization) | [proved] | §3 |
| A3 | Kaiser–Bessel transform: $\int_{-1}^1 I_0(c\sqrt{1-t^2})e^{-i\xi t}dt=2\sinh\sqrt{c^2-\xi^2}/\sqrt{c^2-\xi^2}$ | [proved] | §4 |
| A4 | $1-\lambda_0(c)\le B(c)$ for $c\ge1$ (explicit, $\asymp \sqrt c\log c\,e^{-2c}$); $1-\lambda_0(c)\le 10c\,e^{-2c}$ for $c\ge2$ | [proved] | §5 |
| A5 | $1-\lambda_0(c)\ge 1/(1+M(c))$ for all $c>0$; $\ge e^{-2c}/(20(c+1))$ for $c\ge1$ | [proved] | §6 |
| A6 | Main theorem above; refutation for $C$ and $C'$ | [proved] | §7 |
| A7 | Explicit refuting function | [proved] | §8 |
| A8 | Bonami–Jaming–Karoui's bound only gives exponent $\pi/2$; Nazarov's Gaussian only gives $\pi/2$ | [proved] | §9 |
| A9 | mpmath confirmation of A2–A6 | [numerical] | §10 |
| A10 | Nazarov's small-product display is misprinted; correct consequence is $C\le1/(1-\sqrt m)$ | [proved] | §11 |
| B1 | Corrected conjecture, sharp form, when one of $E,\Sigma$ is an interval | [conditional on Abreu–Speckbacher 2026, Thm 1.1] | §12.1 |
| B2 | One set an interval: $C,C'\le A_\eta e^{(2\pi+\eta)L}$ unconditionally (exponent $\pi+\eta$ conditional on Erdélyi's open problem) | [proved] using Erdélyi's published Remez inequality | §12.2 |
| B3 | Jaming's 2011 Conjecture 1 ($d=1$) ⇒ corrected conjecture for all sets | [proved] (implication) | §12.3 |
| B4 | General sets reduce to a "Turán lemma at high density" (Lemma T) | [conditional on Lemma T] | §12.4 |
| B5 | Unions of ≤3 intervals never beat intervals | [numerical] | §12.5 |
| B6 | Improvement of $w\approx10.59$ for general sets | [failed] | §12.6 |

Novelty (details in `literature.md`):

- A1 is known (Nazarov §2.2).
- A4 is known in substance with a sharper power for $c\ge10\pi$ (unrefereed 2026 preprint).
- A5 is known in substance (another unrefereed 2026 preprint).
- A6, the refutation and the sharp interval exponent $\pi$, is new as far as we can tell, but it follows immediately from A1 and Fuchs's 1964 asymptotics.

---

## 1. Notation and precise definitions

$H=L^2(\mathbb R)$. Following Nazarov, $\hat f(\lambda)=\int f(x)e^{-2\pi i\lambda x}dx$ for $f\in L^1\cap L^2$. This extends to a unitary $\mathcal F$ on $L^2(\mathbb R)$ (Plancherel), and $\mathcal F^{-1}h(x)=\int h(\lambda)e^{2\pi i\lambda x}d\lambda$ for $h\in L^1\cap L^2$.

For measurable $E,\Sigma\subset\mathbb R$:

- $P_Ef:=\mathbf 1_Ef$;
- $P_{\hat\Sigma}:=\mathcal F^{-1}M_{\mathbf 1_\Sigma}\mathcal F$, the orthogonal projection onto $L^2(\hat\Sigma)=\{f:\hat f=0\text{ a.e. off }\Sigma\}$.

Both are orthogonal projections. By Plancherel, $\int_{\mathbb R\setminus\Sigma}|\hat f|^2=\|(I-P_{\hat\Sigma})f\|^2$ and $\int_\Sigma|\hat f|^2=\|P_{\hat\Sigma}f\|^2$. Put
$$D(f):=\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R\setminus\Sigma}|\hat f|^2=\|(I-P_E)f\|^2+\|(I-P_{\hat\Sigma})f\|^2 .$$

**Best constants.** These are Nazarov's ($*$) and ($**$), §2.2 of the paper, `data/pdf/arch_paper.tex` lines 1856–1878.

- $C(E,\Sigma):=\inf\{C\in[0,\infty):\|f\|^2\le C\,D(f)\ \forall f\in H\}$, with $\inf\emptyset=+\infty$.
- $C'(E,\Sigma):=\inf\{C'\in[0,\infty):\|P_{\hat\Sigma}f\|^2\le C'\|(I-P_{\hat\Sigma})f\|^2\ \forall f\in L^2(E)\}$.

A number $C$ is admissible iff $C\ge\|f\|^2/D(f)$ for all $f\ne0$, with the convention $a/0=+\infty$ for $a>0$. Hence the admissible set is $[C(E,\Sigma),\infty)$ or empty, and $C(E,\Sigma)=\sup_{f\ne0}\|f\|^2/D(f)$. Thus "best constant" means a minimum whenever it is finite. Similarly $C'(E,\Sigma)=\sup_{0\neq f\in L^2(E)}\|P_{\hat\Sigma}f\|^2/\|(I-P_{\hat\Sigma})f\|^2$, with $0/0:=0$.

**Angle.** $\gamma(E,\Sigma):=\|P_EP_{\hat\Sigma}\|$. This is Nazarov's $\cos\alpha$.

**Sinc operator.** For $c>0$, $(Q_cg)(s):=\int_{-1}^1\frac{\sin c(s-u)}{\pi(s-u)}g(u)\,du$ on $L^2(-1,1)$, and $\lambda_0(c):=\|Q_c\|$. The kernel is continuous on $[-1,1]^2$, with value $c/\pi$ on the diagonal, so $Q_c$ is Hilbert–Schmidt, hence compact. It is self-adjoint since the kernel is real and symmetric, and positive by Lemma 3.3. Hence $\lambda_0(c)=\max\operatorname{spec}Q_c=\sup_{\|g\|=1}\langle Q_cg,g\rangle$.

---

## 2. Two projections [proved]

**Proposition 2.1.** Let $P,Q$ be orthogonal projections on a complex Hilbert space $H$, both nonzero, and $\gamma:=\|PQ\|\in[0,1]$. Define
$$C(P,Q):=\sup_{f\ne0}\frac{\|f\|^2}{\|(I-P)f\|^2+\|(I-Q)f\|^2},\qquad C'(P,Q):=\sup_{0\ne f\in\operatorname{ran}P}\frac{\|Qf\|^2}{\|(I-Q)f\|^2}$$
with the conventions of §1. Then:

- (a) $\|QP\|=\gamma=\sup\{\|Qx\|:x\in\operatorname{ran}P,\ \|x\|=1\}$.
- (b) $C(P,Q)=\dfrac1{1-\gamma}$, which equals $+\infty$ iff $\gamma=1$.
- (c) $C'(P,Q)=\dfrac{\gamma^2}{1-\gamma^2}$, which equals $+\infty$ iff $\gamma=1$.
- (d) If $\gamma<1$: $C=C'+1+\sqrt{C'(C'+1)}\le 2C'+\frac32$. These are Nazarov's relations.
- (e) Attainment for $C$. Suppose $\gamma<1$. If $\gamma=\|Qx_0\|$ for a unit $x_0\in\operatorname{ran}P$, then $f_0:=x_0+Qx_0/\|Qx_0\|$ attains $C(P,Q)$ (take $f_0:=x_0$ if $\gamma=0$). Conversely, if $0<\gamma<1$ and $C(P,Q)$ is attained, then $\gamma$ is attained.
- (f) Attainment for $C'$. $C'(P,Q)$ is attained iff $\gamma$ is attained.

*Proof.* (a) $\|QP\|=\|(PQ)^*\|=\|PQ\|$. For a unit $x\in\operatorname{ran}P$, $\|Qx\|=\|QPx\|\le\|QP\|$. Conversely $\|QPh\|\le\sup_x\|Qx\|\cdot\|Ph\|\le\sup_x\|Qx\|\,\|h\|$.

(b), upper bound. Take $\|f\|=1$, $x:=Pf$, $y:=Qf$, $s:=\|x\|^2+\|y\|^2$. Then $D(f):=\|(I-P)f\|^2+\|(I-Q)f\|^2=2-s$. Also $s=\langle f,x\rangle+\langle f,y\rangle=\langle f,x+y\rangle\le\|x+y\|$. Since $x=Px$, $y=Qy$, we get $|\langle x,y\rangle|=|\langle x,PQy\rangle|\le\gamma\|x\|\|y\|$. Hence
$$\|x+y\|^2\le s+2\gamma\|x\|\|y\|\le(1+\gamma)s,$$
using $2\|x\|\|y\|\le s$. So $s^2\le(1+\gamma)s$, i.e. $s\le1+\gamma$, and $D(f)\ge(1-\gamma)\|f\|^2$ for every $f$. Thus $C\le1/(1-\gamma)$; this is vacuous if $\gamma=1$.

(b), lower bound. If $\gamma=0$, a unit $x\in\operatorname{ran}P$ has $D(x)=\|(I-Q)x\|^2=1$, so $C\ge1$. If $\gamma>0$, let $x\in\operatorname{ran}P$ be a unit vector with $t:=\|Qx\|>0$. Put $y:=Qx/t$ and $f:=x+y$.

- $\langle x,y\rangle=\|Qx\|^2/t=t$, so $\|f\|^2=2+2t$.
- $Qf=Qx+y=(1+t)y$, so $\|Qf\|^2=(1+t)^2$.
- $\|Pf\|\ge|\langle Pf,x\rangle|=|\langle f,x\rangle|=1+t$.

Hence $\|Pf\|^2+\|Qf\|^2\ge2(1+t)^2=(1+t)\|f\|^2$ and $D(f)=2\|f\|^2-\|Pf\|^2-\|Qf\|^2\le(1-t)\|f\|^2$. So $C\ge1/(1-t)$, with ratio $+\infty$ if $t=1$. Taking the supremum over $x$ and using (a) gives $C\ge1/(1-\gamma)$.

(c) For $f\in\operatorname{ran}P$ with $\|f\|=1$: $\|(I-Q)f\|^2=1-\|Qf\|^2$, so the ratio is $\phi(\sigma):=\sigma/(1-\sigma)$ with $\sigma:=\|Qf\|^2$ and $\phi(1):=+\infty$. Now $\phi$ is continuous and increasing on $[0,1]$, and $\sup\sigma=\gamma^2$ by (a). Hence $C'=\phi(\gamma^2)$.

(d) With $C=1/(1-\gamma)$ and $C'=\gamma^2/(1-\gamma^2)$: $C'+1=1/(1-\gamma^2)$ and $\sqrt{C'(C'+1)}=\gamma/(1-\gamma^2)$. Their sum is $(1+\gamma)/(1-\gamma^2)=C$. The inequality holds because $\sqrt{C'(C'+1)}\le C'+\frac12$.

(e) The vector $f_0$ is the $f$ of the lower bound with $t=\gamma$, so $D(f_0)\le(1-\gamma)\|f_0\|^2$; with the upper bound this is equality. Conversely, let $\|f\|=1$ with $D(f)=1-\gamma$, i.e. $s=1+\gamma$. Then $s^2\le\|x+y\|^2\le s+2\gamma\|x\|\|y\|\le(1+\gamma)s=s^2$, so every inequality is an equality. In particular $\operatorname{Re}\langle x,y\rangle=\gamma\|x\|\|y\|$, and therefore $\gamma\|x\|\|y\|\le|\langle x,PQy\rangle|\le\|x\|\|PQy\|\le\gamma\|x\|\|y\|$.

- If $x=0$ or $y=0$, then $s\le1<1+\gamma$, which is impossible. So $x,y\ne0$.
- Dividing by $\|x\|$ in the last chain gives $\|PQ(y/\|y\|)\|=\gamma$.
- Let $x':=PQy/\|PQy\|\in\operatorname{ran}P$. Then $\|Qx'\|\ge|\langle Qx',y\rangle|/\|y\|=|\langle x',PQy\rangle|/\|y\|=\gamma$.

So $\gamma$ is attained at $x'$.

(f) By (c), $\phi$ is strictly increasing, and $\sigma=\gamma^2$ is attained iff $\gamma$ is. $\square$

**Corollary 2.2.** Let $E,\Sigma\subset\mathbb R$ be measurable with $|E|,|\Sigma|>0$. Then
$$C(E,\Sigma)=\frac{1}{1-\gamma(E,\Sigma)},\qquad C'(E,\Sigma)=\frac{\gamma(E,\Sigma)^2}{1-\gamma(E,\Sigma)^2}.$$
If moreover $|E|,|\Sigma|<\infty$, then $P_{\hat\Sigma}P_E$ is Hilbert–Schmidt with $\|P_{\hat\Sigma}P_E\|_{HS}^2=|E||\Sigma|$. Hence $\gamma$ is attained, and both best constants are attained by the vectors of Proposition 2.1(e),(f) whenever $\gamma<1$.

The condition $\gamma<1$ always holds for finite measures by the Amrein–Berthier/Benedicks theorem, or by Nazarov's Theorem 2.2. For intervals, §6 gives it directly.

*Proof.* Apply Proposition 2.1 with $P=P_E$, $Q=P_{\hat\Sigma}$; these are nonzero since $|E|,|\Sigma|>0$. For the Hilbert–Schmidt claim, let $h\in L^2$. Then $\mathbf 1_Eh\in L^1$ since $|E|<\infty$, so $\widehat{\mathbf 1_Eh}(\lambda)=\int_Eh(y)e^{-2\pi i\lambda y}dy$ is bounded. Hence $\mathbf 1_\Sigma\widehat{\mathbf 1_Eh}\in L^1\cap L^2$, and by Fubini
$$P_{\hat\Sigma}P_Eh(x)=\int_E K_\Sigma(x-y)h(y)\,dy,\qquad K_\Sigma(u):=\int_\Sigma e^{2\pi i\lambda u}d\lambda=\mathcal F^{-1}\mathbf 1_\Sigma(u).$$
The kernel $K_\Sigma(x-y)\mathbf 1_E(y)$ has $L^2(\mathbb R^2)$-norm squared $|E|\,\|K_\Sigma\|_2^2=|E||\Sigma|$ by Plancherel. A Hilbert–Schmidt operator is compact, so $T:=P_{\hat\Sigma}P_E$ attains its norm: $\|T\|^2=\max\operatorname{spec}(T^*T)$ is an eigenvalue with eigenvector $h_0$, and we may take $h_0\in\operatorname{ran}P_E$. $\square$

---

## 3. Intervals: identification with the sinc operator [proved]

**Lemma 3.1 (invariances).** For $x_0,\xi_0\in\mathbb R$: $\gamma(E+x_0,\Sigma+\xi_0)=\gamma(E,\Sigma)$. Moreover $\gamma(E,\Sigma)=\gamma(\Sigma,-E)$, where on the right $\Sigma$ is the time set and $-E$ the frequency set.

*Proof.* Let $(T_{x_0}f)(x)=f(x-x_0)$ and $(M^{\xi_0}f)(x)=e^{2\pi i\xi_0x}f(x)$. These are unitaries with $\widehat{T_{x_0}f}=e^{-2\pi i\lambda x_0}\hat f$ and $\widehat{M^{\xi_0}f}(\lambda)=\hat f(\lambda-\xi_0)$. Hence:

- $T_{x_0}P_ET_{x_0}^{-1}=P_{E+x_0}$, and $T_{x_0}$ commutes with $P_{\hat\Sigma}$, since a unimodular Fourier multiplier commutes with $M_{\mathbf 1_\Sigma}$;
- $M^{\xi_0}P_{\hat\Sigma}(M^{\xi_0})^{-1}=P_{\widehat{\Sigma+\xi_0}}$, and $M^{\xi_0}$ commutes with $P_E$.

Conjugation preserves norms. For the second claim, let $(Rk)(x)=k(-x)$. Then $\mathcal F^{-1}=R\mathcal F=\mathcal FR$ and $RM_{\mathbf 1_E}=M_{\mathbf 1_{-E}}R$. Hence:

- $\mathcal FP_E\mathcal F^{-1}=\mathcal FM_{\mathbf 1_E}R\mathcal F=\mathcal FRM_{\mathbf 1_{-E}}\mathcal F=\mathcal F^{-1}M_{\mathbf 1_{-E}}\mathcal F=P_{\widehat{-E}}$;
- $\mathcal FP_{\hat\Sigma}\mathcal F^{-1}=M_{\mathbf 1_\Sigma}=P_\Sigma$.

Therefore $\gamma(E,\Sigma)=\|P_{\widehat{-E}}P_\Sigma\|=\|P_\Sigma P_{\widehat{-E}}\|=\gamma(\Sigma,-E)$. $\square$

**Proposition 3.2.** Let $E=[x_0-a,x_0+a]$ and $\Sigma=[\xi_0-b,\xi_0+b]$ with $a,b>0$. Then
$$\gamma(E,\Sigma)^2=\lambda_0(c),\qquad c=2\pi ab=\tfrac\pi2|E||\Sigma|.$$

*Proof.* By Lemma 3.1 we may take $x_0=\xi_0=0$.

1. By the C*-identity, $\|P_EP_{\hat\Sigma}\|^2=\|(P_EP_{\hat\Sigma})(P_EP_{\hat\Sigma})^*\|=\|P_EP_{\hat\Sigma}P_E\|$.
2. As in Corollary 2.2, for $f\in L^2(E)$: $P_{\hat\Sigma}f(x)=\int_{-a}^ak(x-y)f(y)dy$ with
$$k(u)=\int_{-b}^be^{2\pi i\lambda u}d\lambda=\frac{\sin 2\pi bu}{\pi u}\quad(k(0)=2b).$$
So $P_EP_{\hat\Sigma}P_E=K\oplus0$ on $L^2(E)\oplus L^2(\mathbb R\setminus E)$, where $K$ is the integral operator with kernel $k(x-y)$ on $L^2(-a,a)$. Hence $\|P_EP_{\hat\Sigma}P_E\|=\|K\|$.
3. $U:L^2(-a,a)\to L^2(-1,1)$, $(Uf)(s)=\sqrt a\,f(as)$, is unitary. Substituting $y=au$,
$$(UKU^{-1}g)(s)=a\int_{-1}^1k(a(s-u))g(u)\,du=\int_{-1}^1\frac{\sin(2\pi ab(s-u))}{\pi(s-u)}g(u)\,du.$$
So $UKU^{-1}=Q_c$ with $c=2\pi ab$, and $\|K\|=\lambda_0(c)$.

Finally, $|E||\Sigma|=4ab$. $\square$

*Scaling check.* In Slepian's notation, with time window $T=2a=|E|$ and bandwidth $W=b$ in hertz (spectrum $[-W,W]$), $c=\pi WT=2\pi ab$. So $2c=\pi|E||\Sigma|$. A direct Nyström computation in Nazarov's normalization agrees with $\lambda_0(2\pi ab)$ to all printed digits (§10).

**Lemma 3.3 (Rayleigh quotient).** For $g\in L^2(-1,1)$ let $G(z):=\int_{-1}^1g(t)e^{-izt}dt$ for $z\in\mathbb C$. Then:

- $G$ is entire with $|G(z)|\le\|g\|_{L^1}e^{|\operatorname{Im}z|}$;
- $\int_{\mathbb R}|G|^2=2\pi\|g\|^2$;
- $\langle Q_cg,g\rangle=\frac1{2\pi}\int_{-c}^c|G|^2$.

In particular $Q_c\ge0$, and for $g\ne0$
$$1-\frac{\langle Q_cg,g\rangle}{\|g\|^2}=\frac{\int_{|\xi|>c}|G|^2}{\int_{\mathbb R}|G|^2}.$$

*Proof.* The bound follows from $|e^{-izt}|=e^{t\operatorname{Im}z}\le e^{|\operatorname{Im}z|}$ for $|t|\le1$. Since $G(\xi)=\hat g(\xi/2\pi)$, Plancherel gives $\int|G|^2=2\pi\|g\|^2$. By Fubini on bounded domains, $(Q_cg)(s)=\frac1{2\pi}\int_{-c}^cG(\xi)e^{i\xi s}d\xi$. Then
$$\langle Q_cg,g\rangle=\frac1{2\pi}\int_{-c}^cG(\xi)\overline{\int g(s)e^{-i\xi s}ds}\,d\xi=\frac1{2\pi}\int_{-c}^c|G|^2.\qquad\square$$

---

## 4. The Kaiser–Bessel window [proved]

Let $I_0(z)=\sum_k(z/2)^{2k}/(k!)^2=\frac1{2\pi}\int_0^{2\pi}e^{z\cos\theta}d\theta$ and $S(u):=\sum_{k\ge0}u^k/(2k+1)!$, an entire function. For $c>0$ let $w_c(t):=I_0(c\sqrt{1-t^2})$ on $[-1,1]$.

**Lemma 4.1.** For all $\xi\in\mathbb R$,
$$W_c(\xi):=\int_{-1}^1w_c(t)e^{-i\xi t}dt=2S(c^2-\xi^2)=\begin{cases}2\sinh\sqrt{c^2-\xi^2}/\sqrt{c^2-\xi^2},&|\xi|<c,\\ 2,&|\xi|=c,\\ 2\sin\sqrt{\xi^2-c^2}/\sqrt{\xi^2-c^2},&|\xi|>c.\end{cases}$$

*Proof.* For $\zeta\in\mathbb C^3$ let $\Phi(\zeta):=\int_{S^2}e^{x\cdot\zeta}d\sigma(x)$. Here $x\cdot\zeta=\sum x_j\zeta_j$ is bilinear and $\sigma$ is surface measure on the unit sphere. Then $\Phi(\zeta)=\sum_k\frac1{k!}\int(x\cdot\zeta)^kd\sigma$, with $|x\cdot\zeta|\le|\zeta|$, so $\Phi$ is entire on $\mathbb C^3$.

For real $\zeta\ne0$, rotation invariance and Archimedes' theorem (the push-forward of $\sigma$ under $x\mapsto x_3$ is $2\pi\,dt$ on $[-1,1]$) give
$$\Phi(\zeta)=2\pi\int_{-1}^1e^{|\zeta|t}dt=4\pi\frac{\sinh|\zeta|}{|\zeta|}=4\pi S(\zeta\cdot\zeta).$$
This also holds at $\zeta=0$. Both $\Phi$ and $\zeta\mapsto4\pi S(\zeta\cdot\zeta)$ are entire on $\mathbb C^3$ and agree on $\mathbb R^3$. Their difference has all Taylor coefficients at $0$ equal to zero: holomorphic derivatives at $0$ equal the real partial derivatives along $\mathbb R^3$. So they agree on $\mathbb C^3$.

Take $\zeta=(c,0,-i\xi)$, so $\zeta\cdot\zeta=c^2-\xi^2$. Use the coordinates $x=(\sqrt{1-t^2}\cos\theta,\sqrt{1-t^2}\sin\theta,t)$, in which $d\sigma=dt\,d\theta$ (Archimedes). Then
$$\Phi(\zeta)=\int_{-1}^1e^{-i\xi t}\int_0^{2\pi}e^{c\sqrt{1-t^2}\cos\theta}d\theta\,dt=2\pi W_c(\xi),$$
so $W_c=2S(c^2-\xi^2)$. Finally, $S(u)=\sinh\sqrt u/\sqrt u$ for $u>0$, $S(0)=1$, and $S(u)=\sin\sqrt{-u}/\sqrt{-u}$ for $u<0$, by the power series. $\square$

**Corollary 4.2.** With $\mathrm{In}(c):=\int_{-c}^c|W_c|^2$ and $\mathrm{Out}(c):=\int_{|\xi|>c}|W_c|^2$,
$$\mathrm{In}(c)=8\int_0^c\frac{\sinh^2w}{w\sqrt{c^2-w^2}}dw,\qquad \mathrm{Out}(c)=8\int_0^\infty\frac{\sin^2v}{v\sqrt{c^2+v^2}}dv,$$
and $\mathrm{In}+\mathrm{Out}=2\pi\|w_c\|^2$.

*Proof.* Use evenness. On $0<\xi<c$ substitute $w=\sqrt{c^2-\xi^2}$, so $d\xi=-\frac{w}{\sqrt{c^2-w^2}}dw$ and $|W_c|^2=4\sinh^2w/w^2$. On $\xi>c$ substitute $v=\sqrt{\xi^2-c^2}$, so $d\xi=\frac{v}{\sqrt{c^2+v^2}}dv$ and $|W_c|^2=4\sin^2v/v^2$. The last identity is Lemma 3.3. $\square$

---

## 5. Upper bound for $1-\lambda_0(c)$ (exponent $\pi$ from below for $C$) [proved]

**Proposition 5.1.** For $c\ge1$,
$$1-\lambda_0(c)\le\frac{\mathrm{Out}(c)}{\mathrm{In}(c)+\mathrm{Out}(c)}<\frac{\mathrm{Out}(c)}{\mathrm{In}(c)}\le B(c):=\frac{8}{\sqrt\pi}\cdot\frac{(\log c+\frac32)\sqrt c\,e^{-2c}}{(1-e^{-c})^2\operatorname{erf}(\sqrt c)}.$$
For $c\ge2$, $B(c)\le10\,c\,e^{-2c}$.

*Proof.* The first inequality is $\lambda_0\ge\langle Q_cw_c,w_c\rangle/\|w_c\|^2$, combined with Lemma 3.3 and Corollary 4.2.

*Bound on Out*, for $c\ge1$. Split $\int_0^\infty$ at $1$ and $c$:

- on $[0,1]$: $\sin^2v/v\le v$ and $(c^2+v^2)^{-1/2}\le1/c$, giving at most $\frac1{2c}$;
- on $[1,c]$: $\sin^2\le1$ and $(c^2+v^2)^{-1/2}\le\frac1c$, giving at most $\frac{\log c}{c}$;
- on $[c,\infty)$: $\sin^2\le1$ and $\sqrt{c^2+v^2}\ge v$, giving at most $\int_c^\infty v^{-2}dv=\frac1c$.

So $\mathrm{Out}(c)\le8(\log c+\frac32)/c$.

*Bound on In*, for $c>0$. Restrict to $w\in[c/2,c]$. There:

- $\sinh w=\frac{e^w}{2}(1-e^{-2w})\ge\frac{e^w}{2}(1-e^{-c})$;
- $w\le c$;
- $c^2-w^2=(c-w)(c+w)\le2c(c-w)$.

Hence
$$\mathrm{In}(c)\ge\frac{8(1-e^{-c})^2}{4c\sqrt{2c}}\int_{c/2}^c\frac{e^{2w}}{\sqrt{c-w}}dw=\frac{2(1-e^{-c})^2e^{2c}}{c\sqrt{2c}}\int_0^{c/2}e^{-2s}s^{-1/2}ds .$$
With $s=u^2/2$, $\int_0^{X}e^{-2s}s^{-1/2}ds=\sqrt2\int_0^{\sqrt{2X}}e^{-u^2}du=\sqrt{\pi/2}\,\operatorname{erf}(\sqrt{2X})$. So $\mathrm{In}(c)\ge\sqrt\pi(1-e^{-c})^2\operatorname{erf}(\sqrt c)\,e^{2c}c^{-3/2}$. Dividing the two bounds gives $B(c)$.

*The case $c\ge2$.* Both $(1-e^{-c})^2$ and $\operatorname{erf}(\sqrt c)$ increase in $c$, so their product is at least $(1-e^{-2})^2\operatorname{erf}(\sqrt2)=0.74765\times0.95450=0.71363>0.71$. The function $h(c):=(\log c+\frac32)/\sqrt c$ has $h'(c)=c^{-3/2}\bigl(1-\frac{\log c+3/2}{2}\bigr)<0$ for $c>e^{1/2}$. Hence $h(c)\le h(2)=1.5508<1.56$ on $[2,\infty)$. So $B(c)\le\frac{8}{\sqrt\pi}\cdot\frac{1.56}{0.71}\,c\,e^{-2c}=9.92\,c\,e^{-2c}$. $\square$

*Remark 5.2* [numerical]. The Kaiser–Bessel defect $\mathrm{Out}/(\mathrm{In}+\mathrm{Out})$ exceeds the true $1-\lambda_0(c)$ only by a factor $\approx(\log c+\log4+\gamma_{\rm Euler})/\pi$: 1.376 at $c=10$, 1.715 at $c=30$. So $w_c$ is an almost-optimal explicit trial function. It is the window of J. F. Kaiser, a classical stand-in for the prolate $\psi_0$.

A sharper bound, $1-\lambda_0(c)\le18.34\,c^{1/2}e^{-2c}$ for $c\ge10\pi$, with constants established in ball arithmetic, is Theorem 1 of an unrefereed 2026 preprint (`literature.md`, V3). It is not used here. Proposition 5.1 is the computer-free substitute and covers $c\ge2$.

---

## 6. Lower bound for $1-\lambda_0(c)$ (exponent $\pi$ from above) [proved]

For $r>0$ let $D_r:=\mathbb C\setminus\bigl((-\infty,-r]\cup[r,\infty)\bigr)$ and, for $x\in(-r,r)$ and $|t|>r$,
$$\rho_r(x,t):=\frac{\sqrt{r^2-x^2}}{\pi|t-x|\sqrt{t^2-r^2}} .$$

**Lemma 6.1 (harmonic majorant in the two-slit plane).** Let $F$ be entire with $|F(z)|\le M_0e^{|\operatorname{Im}z|}$ on $\mathbb C$. Then for $r>0$ and $x\in(-r,r)$,
$$|F(x)|^2\le e^{2\sqrt{r^2-x^2}}\int_{|t|>r}|F(t)|^2\rho_r(x,t)\,dt,\qquad\text{and}\qquad\int_{|t|>r}\rho_r(x,t)\,dt=1 .$$

*Proof.* Assume $F\not\equiv0$.

(i) *Conformal map.* Let $S:=\{w=\sigma+i\eta:|\sigma|<\pi/2\}$ and $\varphi(w):=r\sin w$; then $\varphi$ maps $S$ conformally onto $D_r$.

- Injective: $\sin w_1=\sin w_2$ forces $w_1-w_2\in2\pi\mathbb Z$ or $w_1+w_2\in\pi+2\pi\mathbb Z$, both impossible in $S$ unless $w_1=w_2$.
- $\varphi(S)\subset D_r$: $\operatorname{Im}\sin w=\cos\sigma\sinh\eta=0$ forces $\eta=0$, and then $|\sin\sigma|<1$.
- Onto: every $z$ has a preimage under $\sin$ with $\operatorname{Re}w\in[-\pi/2,\pi/2]$. If $\operatorname{Re}w=\pm\pi/2$, then $\sin w=\pm\cosh\eta\notin D_1$.

Moreover $\varphi$ is continuous on $\bar S$, with $\varphi(\pm\frac\pi2+i\eta)=\pm r\cosh\eta$.

(ii) *Majorant.* $H(w):=r\operatorname{Re}\cos w=r\cos\sigma\cosh\eta$ is harmonic, positive on $S$, and zero on $\partial S$. It satisfies $|\operatorname{Im}\varphi(w)|=r\cos\sigma|\sinh\eta|\le H(w)$. At real $\sigma_0$ with $x=r\sin\sigma_0$, $H(\sigma_0)=\sqrt{r^2-x^2}$.

(iii) *Poisson kernel of $S$ at real points.* $\Psi(w):=ie^{iw}=e^{-\eta}e^{i(\sigma+\pi/2)}$ maps $S$ conformally onto the upper half-plane. It sends the right edge to $u=-e^{-\eta}$, the left edge to $u=e^{-\eta}$, and $\sigma_0$ to $-\sin\sigma_0+i\cos\sigma_0$.

For bounded continuous data $B$ on $\partial S$, let $h$ be the transported half-plane Poisson integral. It is harmonic, bounded by $\sup|B|$, and continuous up to $\partial S$ with boundary values $B$. This is the standard half-plane fact: the Poisson integral of bounded data tends to the data at points of continuity. Data continuity fails at most at $u=0$, which corresponds to $\eta\to\pm\infty$. Changing variables in the half-plane kernel $\frac{q}{\pi((u-p)^2+q^2)}$,
$$h(\sigma_0)=\int_{\mathbb R}\Bigl[\frac{\cos\sigma_0\,B(\frac\pi2+i\eta)}{2\pi(\cosh\eta-\sin\sigma_0)}+\frac{\cos\sigma_0\,B(-\frac\pi2+i\eta)}{2\pi(\cosh\eta+\sin\sigma_0)}\Bigr]d\eta .$$
Push this forward by $t=\pm r\cosh\eta$; each $|t|>r$ has the two preimages $\pm\eta$, and $d\eta=dt/\sqrt{t^2-r^2}$. If $B=b\circ\varphi$ for bounded continuous $b$ on $\{|t|\ge r\}$, then $h(\sigma_0)=\int_{|t|>r}b(t)\rho_r(x,t)dt$. Taking $B\equiv1$ gives total mass $1$.

(iv) *Phragmén–Lindelöf.* For $N>0$ let $b_N:=\max(\log|F|,-N)$ on $\{|t|\ge r\}$. It is continuous, and $-N\le b_N\le\max(\log M_0,-N)$ since $|F|\le M_0$ on $\mathbb R$. Let $h_N$ be the function of (iii) with $B_N=b_N\circ\varphi$, and set $u:=\log|F\circ\varphi|-H-h_N$. Then:

- $u$ is subharmonic on $S$;
- $u\le\log M_0+|\operatorname{Im}\varphi|-H+N\le\log M_0+N$;
- at every $w_0\in\partial S$, $\limsup_{w\to w_0}u\le\log|F(\varphi(w_0))|-B_N(w_0)\le0$, because $\log|F\circ\varphi|$ is upper semicontinuous on $\bar S$, $H\to0$ and $h_N\to B_N(w_0)$.

For $\epsilon>0$, $u_\epsilon:=u-\epsilon\operatorname{Re}\cos(w/2)$ is subharmonic, and $\operatorname{Re}\cos(w/2)=\cos\frac\sigma2\cosh\frac\eta2\ge\cosh(\eta/2)/\sqrt2$ on $\bar S$. So $u_\epsilon<0$ on the horizontal sides of the rectangle $\{|\sigma|<\pi/2,|\eta|<T\}$ for large $T$, and $\limsup u_\epsilon\le0$ on its vertical sides. By the maximum principle $u_\epsilon\le0$ there. Letting $T\to\infty$ and then $\epsilon\to0$ gives $u\le0$ on $S$.

(v) *Conclusion.* At $w=\sigma_0$: $\log|F(x)|\le\sqrt{r^2-x^2}+\int b_N\rho_r(x,\cdot)$. By Jensen for the probability measure $\rho_r(x,t)dt$, together with $e^{2b_N}\le|F|^2+e^{-2N}$,
$$\int b_N\,\rho_r\le\tfrac12\log\Bigl(\int|F|^2\rho_r+e^{-2N}\Bigr).$$
Let $N\to\infty$. $\square$

**Proposition 6.2.** For every $c>0$ and $g\in L^2(-1,1)$, with $G$ as in Lemma 3.3,
$$\int_{-c}^c|G|^2\le M(c)\int_{|\xi|>c}|G|^2,\qquad M(c):=\frac4{\sqrt\pi}\,\frac{(c+1)^{3/2}}{(c+\frac12)^{1/2}}\,e^{2c+2}.$$
Hence $\lambda_0(c)\le\frac{M(c)}{1+M(c)}<1$ and $1-\lambda_0(c)\ge\frac1{1+M(c)}$. For $c\ge1$, $1-\lambda_0(c)\ge e^{-2c}/(20(c+1))$.

*Proof.* Apply Lemma 6.1 to $F=G$, which is allowed with $M_0=\|g\|_1$ by Lemma 3.3. Fix $|x|\le c$ and $r\in[c+\frac12,c+1]$. Then
$$|G(x)|^2\le e^{2\sqrt{(c+1)^2-x^2}}\int_{|t|>r}|G(t)|^2\rho_r(x,t)\,dt .$$
Average over $r$ with weight $2\,dr$ on $[c+\frac12,c+1]$ (Tonelli):
$$|G(x)|^2\le e^{2\sqrt{(c+1)^2-x^2}}\int_{|t|>c+\frac12}|G(t)|^2\bar\rho(x,t)\,dt,\qquad\bar\rho:=2\int_{c+1/2}^{\min(c+1,|t|)}\rho_r(x,t)\,dr .$$

*Bound on $\bar\rho$.* Write $T:=|t|-c>\frac12$. Then:

- $\sqrt{r^2-x^2}\le c+1$;
- $|t-x|\ge T$;
- $t^2-r^2\ge(|t|-r)(2c+1)$.

So $\rho_r\le\frac{c+1}{\pi T\sqrt{2c+1}}(|t|-r)^{-1/2}$. Moreover
$$\int_{c+1/2}^{\min(c+1,|t|)}(|t|-r)^{-1/2}dr=2\bigl[\sqrt{T-\tfrac12}-\sqrt{\max(T-1,0)}\bigr]\le2\sqrt{\tfrac12},$$
using $\sqrt a-\sqrt b\le\sqrt{a-b}$. Hence $\bar\rho\le\frac{2\sqrt2(c+1)}{\pi T\sqrt{2c+1}}\le\frac{4(c+1)}{\pi\sqrt{c+1/2}}$.

*Integration.* With $R=c+1$, use $\sqrt{R^2-x^2}\le R-\frac{x^2}{2R}$ for $|x|\le R$, so $\int_{-c}^ce^{2\sqrt{R^2-x^2}}dx\le e^{2R}\sqrt{\pi R}$. Integrating the pointwise bound over $|x|\le c$ and using $\int_{|t|>c+1/2}\le\int_{|t|>c}$ gives the inequality with $M(c)$.

*Eigenvalue bound.* If $g\ne0$ then $\int_{|\xi|>c}|G|^2>0$; otherwise the first inequality forces $G\equiv0$. So by Lemma 3.3, $\langle Q_cg,g\rangle/\|g\|^2=\frac{\mathrm{In}_g}{\mathrm{In}_g+\mathrm{Out}_g}\le\frac{M}{1+M}$.

*The case $c\ge1$.* $M(c)/((c+1)e^{2c})=\frac{4e^2}{\sqrt\pi}\sqrt{\frac{c+1}{c+1/2}}\le16.675\cdot1.1547=19.26$. Hence $1+M(c)\le(19.26+\frac{e^{-2}}2)(c+1)e^{2c}\le20(c+1)e^{2c}$. $\square$

---

## 7. Main theorem and refutation [proved]

**Theorem 7.1.** Let $E,\Sigma$ be bounded intervals of positive length, $L=|E||\Sigma|$, $c=\frac\pi2L$. Then:

- (a) $C(E,\Sigma)=\dfrac1{1-\sqrt{\lambda_0(c)}}$ and $C'(E,\Sigma)=\dfrac{\lambda_0(c)}{1-\lambda_0(c)}$, both finite and attained.
- (b) $\dfrac1{1-\lambda_0(c)}\le C(E,\Sigma)\le\dfrac2{1-\lambda_0(c)}$, and $C'(E,\Sigma)=\dfrac1{1-\lambda_0(c)}-1$.
- (c) For all $L>0$: $C(E,\Sigma)\le2+2M(c)$ and $C'(E,\Sigma)\le M(c)$. For $L\ge2/\pi$: $C\le39(1+\frac{\pi L}2)e^{\pi L}$ and $C'\le20(1+\frac{\pi L}2)e^{\pi L}$.
- (d) For $L\ge2/\pi$: $C\ge1/B(c)$ and $C'\ge1/B(c)-1$. For $L\ge4/\pi$: $C(E,\Sigma)\ge\dfrac{e^{\pi L}}{5\pi L}$ and $C'\ge\dfrac{e^{\pi L}}{5\pi L}-1$.
- (e) For $L\ge4/\pi$: $-\log(5\pi L)\le\log C(E,\Sigma)-\pi L\le\log\bigl(39(1+\tfrac{\pi L}2)\bigr)$. Hence $\lim_{L\to\infty}\frac1L\log C=\lim\frac1L\log C'=\pi$.

*Proof.*

(a) Combine Corollary 2.2 and Proposition 3.2. Here $\lambda_0(c)<1$ by Proposition 6.2, and $\gamma$ is attained by Corollary 2.2.

(b) Since $\gamma=\sqrt{\lambda_0}\in[0,1)$, $1-\gamma=\frac{1-\lambda_0}{1+\gamma}\in[\frac{1-\lambda_0}2,1-\lambda_0]$.

(c) By (b) and Proposition 6.2, $1/(1-\lambda_0)\le1+M(c)$. For $c\ge1$, $M\le19.26(c+1)e^{2c}$, and $2\le0.48(c+1)e^{2c}$.

(d) By (b) and Proposition 5.1, since $2c=\pi L$ and $10c=5\pi L$.

(e) Combine (c) and (d). $\square$

**Corollary 7.2 (Nazarov's $\pi/2$ conjecture is false).** For every $\delta\in(0,\pi/2)$ and every $A<\infty$ there are intervals with $C(E,\Sigma)>Ae^{(\frac\pi2+\delta)|E||\Sigma|}$ and $C'(E,\Sigma)>Ae^{(\frac\pi2+\delta)|E||\Sigma|}$. For instance, take $E=\Sigma=[-a,a]$ with $a$ large. Consequently no $A_\delta$ satisfies the conjectured inequality, whether it is posed for all sets of finite measure or only for intervals. For every $\eta<\pi$, $C(E,\Sigma)\ge e^{\eta L}$ whenever $L\ge4/\pi$ and $e^{(\pi-\eta)L}\ge5\pi L$.

*Proof.* By Theorem 7.1(d), $C\ge e^{\pi L}/(5\pi L)>Ae^{(\pi/2+\delta)L}$ as soon as $e^{(\pi/2-\delta)L}>5\pi AL$, which holds for all large $L$. The same holds for $C'\ge e^{\pi L}/(5\pi L)-1$. $\square$

*Concrete instance* [numerical, §10]. Take $E=\Sigma=[-1.5,1.5]$, so $L=9$ and $c=14.137$. Then $C=1.4747\times10^{11}$, whereas $e^{(\pi/2+0.1)\cdot9}=3.4\times10^6$. The conjecture with $\delta=0.1$ would need $A_{0.1}\ge4.3\times10^4$ here, and the required $A_{0.1}$ grows like $e^{(\pi/2-0.1)L}/L$.

*Remark 7.3 (asymptotics; not used)* [conditional on Fuchs 1964 as quoted below]. Fuchs, J. Math. Anal. Appl. 9 (1964) 317–330, as quoted in Bonami–Jaming–Karoui (2021), eq. (2.9), states $1-\lambda_n(c)\sim4\sqrt\pi\,8^nc^{n+1/2}e^{-2c}/n!$ as $c\to\infty$ for fixed $n$, in the normalization of §1. With $n=0$ and Theorem 7.1(b), since $1+\gamma\to2$, this gives $C(E,\Sigma)\sim\frac{e^{\pi L}}{\pi\sqrt{2L}}$ and $C'\sim\frac{e^{\pi L}}{2\pi\sqrt{2L}}$. This matches NOTE.md §2 and the numerics: at $c=30$ the ratio of the true defect to the asymptotic is $0.985$.

---

## 8. Explicit refuting function [proved]

Let $E=\Sigma=[-a,a]$, $c=2\pi a^2$, $L=4a^2$. Define
$$x(s):=\frac{\mathbf 1_{[-a,a]}(s)\,I_0\bigl(c\sqrt{1-s^2/a^2}\bigr)}{N_a},\qquad N_a:=\sqrt a\,\|w_c\|_{L^2(-1,1)},$$
$$y:=\frac{P_{\hat\Sigma}x}{t},\qquad t:=\|P_{\hat\Sigma}x\|=\sqrt{\frac{\mathrm{In}(c)}{\mathrm{In}(c)+\mathrm{Out}(c)}},\qquad f:=x+y .$$
Explicitly, $\hat x(\lambda)=\frac{a}{N_a}W_c(2\pi a\lambda)$, and $2\pi a\lambda\in[-c,c]$ on $\Sigma$. So
$$y(s)=\frac{2a}{tN_a}\int_{-a}^{a}\frac{\sinh\sqrt{c^2-4\pi^2a^2\lambda^2}}{\sqrt{c^2-4\pi^2a^2\lambda^2}}\,e^{2\pi i\lambda s}\,d\lambda .$$
Then
$$\frac{\|f\|^2}{D(f)}\ \ge\ \frac1{1-t}\ \ge\ \frac1{1-t^2}=\frac{\mathrm{In}+\mathrm{Out}}{\mathrm{Out}}\ \ge\ \frac1{B(c)}\ \ge\ \frac{e^{\pi L}}{5\pi L}\qquad(L\ge4/\pi),$$
whereas the conjecture would require $\|f\|^2/D(f)\le A_\delta e^{(\pi/2+\delta)L}$.

*Proof.* $\|x\|=1$, $x\in L^2(E)$, and $t>0$. The first inequality is the lower-bound computation in Proposition 2.1(b) with $P=P_E$, $Q=P_{\hat\Sigma}$. The identity for $t$ follows from $\|P_{\hat\Sigma}x\|^2=\int_{-a}^a|\hat x|^2=\frac{a^2}{N_a^2}\cdot\frac1{2\pi a}\mathrm{In}(c)$, together with $N_a^2=a(\mathrm{In}+\mathrm{Out})/(2\pi)$ (Lemma 3.3). The remaining inequalities are Proposition 5.1. $\square$

---

## 9. Why the obvious routes give only $\pi/2$ [proved]

- **Nazarov's Gaussian.** $f=e^{-\pi x^2}=\hat f$ with $E=\Sigma=[-a,a]$ gives $\|f\|^2/D(f)=1/(2\operatorname{erfc}(\sqrt{2\pi}a))$, because $\|f\|^2=2^{-1/2}$ and $D(f)=\sqrt2\operatorname{erfc}(\sqrt{2\pi}a)$. This lies between $\frac{z\sqrt\pi}{2}e^{z^2}$ and $\frac{z\sqrt\pi}{2(1-1/(2z^2))}e^{z^2}$, where $z^2=2\pi a^2=\frac\pi2L$, by the standard bounds on erfc. So it yields only the exponent $\pi/2$; the last column of §10 shows $\log C_G/L\downarrow\pi/2$. Nazarov's parenthetical "(the latter cannot be essentially improved …)" is correct as a lower bound, but his conjectured upper exponent $\pi/2$ is not.
- **Bonami–Jaming–Karoui**, J. Math. Phys. 62 (2021) 033511, eq. (1.2) / Theorem 3.2, in the normalization of §1: for all $c>0$ and $0\le n\le c/2.7$, $\lambda_n(c)\ge1-\frac{7}{\sqrt c}\frac{(2c)^n}{n!}e^{-c}$. With $n=0$ this gives $1-\lambda_0\le7c^{-1/2}e^{-c}$, hence only $C\ge\frac{\sqrt c}{7}e^{\frac\pi2L}$. That is exponent $\pi/2$, consistent with the false conjecture. So the reference suggested in NOTE.md cannot refute it, which is why the Kaiser–Bessel trial function of §5 is needed.

---

## 10. Numerical confirmation [numerical]

Script `code/ab1_numerics.py`, output `code/ab1_numerics_output.txt` (run time 36 s), mpmath at 80 digits.

**Method.** $\lambda_0(c)$ is computed by Gauss–Legendre Nyström on the even subspace with $N=50$. For convergence, $N=30,40,50$ agree to 20 digits at $c=10$; at $c=30$, $N=40$ and $50$ agree to 18 significant digits.

**Checks** (all passed):

- harmonic-measure density: total mass $1$, and the Poisson integral of $\operatorname{Re}\frac1{w-2}$ reproduces the exact harmonic function, at 4 points;
- Lemma 4.1: 25 digits at 6 points;
- Plancherel $\mathrm{In}+\mathrm{Out}=2\pi\|w_c\|^2$: 25 digits;
- scaling: direct Nyström on $[-a,a]$ with kernel $\sin2\pi b(x-y)/(\pi(x-y))$ equals $1-\lambda_0(2\pi ab)$ for $(a,b)=(0.5,0.5),(1,0.7),(1.5,1.5)$;
- asserted chain: $\frac1{1+M}\le1-\lambda_0\le\frac{\rm Out}{\rm In+Out}\le B(c)$ for $c\ge1$, and $\le10ce^{-2c}$ for $c\ge2$, all of which hold.

In the table, "KB" is the Kaiser–Bessel defect $\mathrm{Out}/(\mathrm{In}+\mathrm{Out})$ and "Fuchs" is $4\sqrt\pi c^{1/2}e^{-2c}$.

| $c$ | $L$ | $1-\lambda_0$ | Fuchs | KB | $B(c)$ | $10ce^{-2c}$ | $\frac1{1+M}$ | $C$ | $C'$ | $\frac{\log C}{L}$ | Gauss $\frac{\log C_G}{L}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.637 | 0.42742 | 0.9595 | 0.42765 | 2.72 | 1.35 | 3.5e-3 | 4.110 | 1.340 | 2.220 | 1.817 |
| 2 | 1.273 | 0.11944 | 0.1836 | 0.12101 | 0.359 | 0.366 | 3.3e-4 | 16.23 | 7.372 | 2.189 | 1.883 |
| 5 | 3.183 | 6.4759e-4 | 7.197e-4 | 7.588e-4 | 1.45e-3 | 2.27e-3 | 4.3e-7 | 3087.9 | 1543.2 | 2.524 | 1.812 |
| 10 | 6.366 | 4.4088e-8 | 4.621e-8 | 6.066e-8 | 1.12e-7 | 2.06e-7 | 1.1e-11 | 4.536e7 | 2.268e7 | 2.769 | 1.740 |
| 14.137 | 9 | 1.3562e-11 | 1.401e-11 | 2.009e-11 | 3.70e-11 | 7.43e-11 | 2.0e-15 | 1.475e11 | 7.374e10 | 2.857 | 1.708 |
| 20 | 12.73 | 1.3169e-16 | 1.347e-16 | 2.092e-16 | 3.86e-16 | 8.50e-16 | 1.2e-20 | 1.519e16 | 7.594e15 | 2.926 | 1.681 |
| 30 | 19.10 | 3.3501e-25 | 3.400e-25 | 5.745e-25 | 1.06e-24 | 2.63e-24 | 1.7e-29 | 5.970e24 | 2.985e24 | 2.987 | 1.654 |

$\log C/L$ increases towards $\pi=3.1416$; the convergence is slow, with correction $\approx-\frac{\log(\pi\sqrt{2L})}{L}$. $\log C_G/L$ decreases towards $\pi/2=1.5708$. $C/C'\to2$, as predicted by Remark 7.3.

`code/two_projection_check.py` checks Proposition 2.1 on 200 random pairs of finite-dimensional projections. The maximum discrepancy in $C=1/(1-\|PQ\|)$, $C'=\gamma^2/(1-\gamma^2)$, and the extremal vector $x+Qx/\|Qx\|$ is $4.8\times10^{-14}$.

---

## 11. Side remark: Nazarov's small-product display [proved]

In `arch_paper.tex` lines 2080–2094, from $\int_\Sigma|\hat f|^2\le m\|f\|^2$ for $f\in L^2(E)$, with $m:=\mu(E)\mu(\Sigma)<1$, Nazarov correctly gets $C'\le m/(1-m)$. He then displays "$\|f\|_{L^2}\le\frac1{\sqrt{1-m}}\bigl(\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R\setminus\Sigma}|\hat f|^2\bigr)$".

**Claim.**

- (i) Read literally, the display is false for every pair $E,\Sigma$ with $D\not\equiv0$, because it is not homogeneous: replace $f$ by $\tau f$ and let $\tau\to0$.
- (ii) The squared reading $\|f\|^2\le(1-m)^{-1/2}D(f)$ is also false. For intervals with $c=\frac\pi2m=0.1$, the lower bound in (iii) gives $C=1/(1-\sqrt{\lambda_0})\ge1/(1-\sqrt{0.063237})=1.336>1.0334=(1-m)^{-1/2}$ [proved]. More generally, as $m\to0$ the lower bound in (iii) gives $C\ge1+\sqrt m\,(1+o(1))$, while $(1-m)^{-1/2}=1+\frac m2+O(m^2)$, so the display fails for all short intervals [proved]. Numerically, the strict inequality also holds at the six tested values $c\in\{0.05,0.1,0.3,0.5,1,1.5\}$ [numerical].
- (iii) What his argument does give, via Proposition 2.1(d), is $C\le\frac{m}{1-m}+1+\frac{\sqrt m}{1-m}=\frac1{1-\sqrt m}$. This is sharp as $m\to0$ for intervals: $m(1-\frac23c^2)\le\lambda_0(c)\le m$.

*Proof of (iii) and (ii).* By Nazarov's argument $\gamma^2\le m$, so (iii) follows from Corollary 2.2. For the eigenvalue bounds:

- Lower: test $g\equiv1$ in $Q_c$, using $\frac{\sin cv}{\pi v}\ge\frac c\pi(1-\frac{c^2v^2}6)$ and $|v|\le2$.
- Upper: $\lambda_0\le\operatorname{tr}Q_c=2c/\pi=m$, since $Q_c\ge0$ and Mercer's theorem gives $\operatorname{tr}Q_c=\int_{-1}^1 k(s,s)\,ds$.

For (ii), $C=1/(1-\sqrt{\lambda_0})$ and the values are computed in `code/side_remark_small_m.py`. Its output is $C=1.2171,1.3372,1.7694,2.2548,4.1100,7.8904$ for $c=0.05,0.1,0.3,0.5,1,1.5$, against $(1-m)^{-1/2}=1.0163,1.0334,1.1118,1.2112,1.6589,4.7104$; these values are numerical [numerical]. The same misprinted display is repeated in an online Q&A thread (see `literature.md`).

---

## 12. AB3 notes (corrected conjecture $C\le A_\delta e^{(\pi+\delta)\mu(E)\mu(\Sigma)}$; improving $w$)

By §7, the exponent $\pi$ cannot be lowered, since intervals attain it [proved]. The corrected conjecture is open in general. Here is what we can say.

### 12.1 One set is an interval: sharp result [conditional on Abreu–Speckbacher 2026, Theorem 1.1]

*Cited theorem.* L. D. Abreu, M. Speckbacher, *Optimal concentration in the Paley–Wiener space*, arXiv:2607.19192v1 (21 Jul 2026), an unrefereed preprint, Theorem 1.1. It uses the normalization $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$, the same as Nazarov's, and $P_\Omega$ = the orthogonal projection onto $PW(\Omega)=\{f\in L^2:\operatorname{supp}\hat f\subset\Omega\}$, i.e. our $P_{\hat\Omega}$. Statement: *Let $\Omega\subset\mathbb R$ be a bounded interval of positive length. Let $E\subset\mathbb R$ be measurable with $0<|E|<\infty$, and let $I$ be any interval with $|I|=|E|$. Then $\|P_\Omega M_E\|\le\|P_\Omega M_I\|$.*

**Proposition 12.1.** Assume that theorem. Let $E,\Sigma$ be measurable with $0<|E|,|\Sigma|<\infty$, and suppose one of them is a bounded interval. Then $\gamma(E,\Sigma)\le\gamma(I,J)$ for intervals with $|I|=|E|$ and $|J|=|\Sigma|$. Hence
$$C(E,\Sigma)\le\frac1{1-\sqrt{\lambda_0(\frac\pi2|E||\Sigma|)}}\le2+2M\bigl(\tfrac\pi2|E||\Sigma|\bigr),$$
which is at most $39(1+\frac\pi2L)e^{\pi L}$ for $L\ge2/\pi$. The same holds for $C'$ with the bound $M(\frac\pi2L)$. So the corrected conjecture holds in this case, with $A_\delta$ replaced by $O(1+L)$.

*Proof.* If $\Sigma$ is an interval: $\gamma(E,\Sigma)=\|P_{\hat\Sigma}P_E\|\le\|P_{\hat\Sigma}P_I\|=\gamma(I,\Sigma)$, which equals $\gamma(I,J)$ by Proposition 3.2, since for intervals $\gamma$ depends only on $|I||\Sigma|$. If $E$ is an interval, use $\gamma(E,\Sigma)=\gamma(\Sigma,-E)$ (Lemma 3.1) and apply the first case with time set $\Sigma$ and frequency interval $-E$. Since $C$ and $C'$ are increasing functions of $\gamma$ (Corollary 2.2), Theorem 7.1(c) finishes the proof. $\square$

This settles, modulo the preprint, the "E an interval, Σ arbitrary" angle suggested in `catalog/openness/E1_uncertainty.md`. Abreu–Speckbacher do not mention Nazarov, Amrein–Berthier or annihilating pairs (full-text check).

### 12.2 One set is an interval: unconditional exponent $2\pi$ via a Remez inequality [proved, using Erdélyi's published theorem]

*Cited theorem.* T. Erdélyi, *The sharp Remez-type inequality for even trigonometric polynomials on the period*, arXiv:1809.07466; published in the series Applied and Numerical Harmonic Analysis (2019), DOI 10.1007/978-3-030-12277-5_9. Its Theorem 2.3: *Let $K=\mathbb R \bmod 2\pi$, $s\in(0,\pi)$, and let $R$ be a trigonometric polynomial of degree $\le N$ with complex coefficients such that $m(\{\theta\in K:|R(\theta)|\le1\})\ge2\pi-s$. Then $\max_K|R|\le T_{2N}(\sec(s/2))$*, where $T_{2N}$ is the Chebyshev polynomial. The sharper bound $T_{2N}(\sec(s/4))$ is proved there only for even $R$ (Theorem 2.1). For general complex $R$ it is stated as open, its (1.2).

**Proposition 12.2.** Let $E$ be measurable with $0<|E|<\infty$ and $\Sigma$ a bounded interval, $L=|E||\Sigma|$. For all $\delta\in(0,1]$ and $a>0$ with $\beta:=(1+2\delta)a<\frac12$,
$$C'(E,\Sigma)\le\frac{2(1+\delta)(1+2\delta)}{\delta^2}\cdot\frac{L}{a^2}\cdot\exp\bigl(2\pi(1+2\delta)(L+a)\sec(\pi(1+2\delta)a)\bigr).$$
The same bound holds if $E$ is a bounded interval and $\Sigma$ is arbitrary with $0<|\Sigma|<\infty$. Hence for every $\eta>0$, $C,C'\le A_\eta e^{(2\pi+\eta)L}$ whenever one set is an interval.

Moreover, if Erdélyi's open inequality (1.2) holds for all complex trigonometric polynomials, the same proof gives the factor $\exp\bigl(\pi(1+2\delta)(L+a)\sec(\frac\pi2(1+2\delta)a)\bigr)$, hence exponent $\pi+\eta$. That last statement is [conditional on Erdélyi's (1.2)].

*Proof.* This is Nazarov's random periodization (arch_paper.tex lines 1760–1850) with three changes: $v$ is uniform on $(1,1+\delta)$ instead of $(1,2)$; the lattice count is deterministic because $\Sigma$ is an interval; and the Turán lemma is replaced by Remez.

*Reduction.* By Lemma 3.1 and the fact that $C'$ depends only on $\gamma$, the case "$E$ an interval" reduces to this one. Let $\ell=|\Sigma|$ and $f\in L^2(E)$; then $\hat f$ is continuous since $f\in L^1$. It suffices to prove, for each $y\in\Sigma$,
$$|\hat f(y)|^2\le\frac{\Theta}{\ell}\int_{\mathbb R\setminus\Sigma}|\hat f|^2,$$
with $\Theta$ the right-hand side of the claim; then integrate over $y\in\Sigma$. Replacing $f$ by $f e^{-2\pi i xy}$ and $\Sigma$ by $\Sigma-y$ changes neither $L^2(E)$ nor $\int_{\mathbb R\setminus\Sigma}|\hat f|^2$. So assume $0\in\Sigma$ and $y=0$.

*Setup.* Let $\varepsilon:=a/\mu(E)$, $\tau:=\int_{\mathbb R\setminus\Sigma}|\hat f|^2$, $v$ uniform on $(1,1+\delta)$, and
$$g(t)=(\varepsilon v)^{-1/2}\sum_kf((k+t)/(\varepsilon v)),$$
which is 1-periodic and in $L^1(0,1)$, with $\hat g_m=\sqrt{\varepsilon v}\,\hat f(m\varepsilon v)$.

1. (Nazarov's (A).) $\mu\{t\in(0,1):g(t)\ne0\}\le\mu(\varepsilon vE)\le(1+\delta)a$. So $F:=\{g=0\}$ has $\mu(F)\ge1-(1+\delta)a$.
2. $\mathcal M:=\{m:m\varepsilon v\in\Sigma\}=\mathbb Z\cap\Sigma/(\varepsilon v)$ is a set of consecutive integers containing $0$, with $n:=\#\mathcal M\le\ell/\varepsilon+1=L/a+1$.
3. Let $h\ge0$, $h\in L^1$. For $m\ge1$, substituting $u=m\varepsilon v$ gives $\int_1^{1+\delta}\varepsilon v\,h(m\varepsilon v)dv=\frac1{m^2\varepsilon}\int_{m\varepsilon}^{(1+\delta)m\varepsilon}u\,h(u)du$. For fixed $u\ge\varepsilon$ the admissible $m$ lie in $[\frac{u}{(1+\delta)\varepsilon},\frac u\varepsilon]$, and
$$\frac u\varepsilon\sum m^{-2}\le\frac u\varepsilon\Bigl(\frac{u\delta}{(1+\delta)\varepsilon}+1\Bigr)\frac{(1+\delta)^2\varepsilon^2}{u^2}\le\delta(1+\delta)+(1+\delta)^2 .$$
For $u<\varepsilon$ there is no admissible $m$, and $m\le-1$ is symmetric. Hence $\mathbb E\sum_{m\ne0}\varepsilon v\,h(m\varepsilon v)\le D_\delta\int h$ with $D_\delta:=\frac{(1+\delta)(1+2\delta)}\delta$.
   - With $h=|\hat f|^2\mathbf 1_{\mathbb R\setminus\Sigma}$: $\mathbb E X\le D_\delta\tau$, where $X:=\sum_{m\notin\mathcal M}|\hat g_m|^2$.
   - With $h=|\hat f|^2$: $\mathbb E\sum_m|\hat g_m|^2<\infty$.
4. Choose $v$ with $\sum_m|\hat g_m|^2<\infty$ and $X\le2D_\delta\tau$; this event has probability $\ge\frac12$ by Markov. Then $g\in L^2(0,1)$: an $L^1$ function with square-summable coefficients is in $L^2$. Also $g=p+q$ with $p:=\sum_{m\in\mathcal M}\hat g_me^{2\pi imt}$ and $\|q\|^2=X$.
5. On $F$, $p=-q$, so $\int_F|p|^2\le X$. With $K:=1/(\delta a)$, the set $F':=\{t\in F:|p(t)|^2\le KX\}$ has $\mu(F')\ge1-(1+\delta)a-\frac1K=1-\beta$.
   - If $X=0$, then $p$ vanishes on $F$, which has positive measure, so $p\equiv0$ and $\hat f(0)=0$.
6. Write $\mathcal M=\{m_0,\dots,m_0+n-1\}$ and $R(\theta):=e^{-ik\theta}\sum_{j<n}\hat g_{m_0+j}e^{ij\theta}$ with $k=\lfloor\frac{n-1}2\rfloor$. This is a complex trigonometric polynomial of degree $N:=\lceil\frac{n-1}2\rceil$ with $|R(2\pi t)|=|p(t)|$. By Erdélyi's Theorem 2.3 applied to $R/\sqrt{KX}$ with $s=2\pi\beta\in(0,\pi)$: $\sup|p|^2\le T_{2N}(\sec\pi\beta)^2KX$.
7. $T_{2N}(x)\le(x+\sqrt{x^2-1})^{2N}$ for $x\ge1$, and $\sec\theta+\tan\theta=\tan(\frac\pi4+\frac\theta2)$. Together with $2N\le n$ and $\log\tan(\frac\pi4+u)=\int_0^u2\sec(2w)dw\le2u\sec2u$, this gives
$$T_{2N}(\sec\pi\beta)^2\le\exp\bigl(2n\pi\beta\sec\pi\beta\bigr)\le\exp\bigl(2\pi(1+2\delta)(L+a)\sec(\pi(1+2\delta)a)\bigr).$$
8. Finally, with $T:=T_{2N}(\sec\pi\beta)$, using $0\in\mathcal M$, $v\ge1$ and steps 4–6,
$$\varepsilon|\hat f(0)|^2\le\varepsilon v|\hat f(0)|^2=|\hat g_0|^2=|\hat p_0|^2\le\sup|p|^2\le T^2\cdot K\cdot2D_\delta\tau .$$
Since $K/\varepsilon=\frac1{\delta a}\cdot\frac{\mu(E)}a=\frac{\mu(E)}{\delta a^2}$, this gives $|\hat f(0)|^2\le\frac{2D_\delta\,\mu(E)}{\delta a^2}T^2\tau\le\frac{\Theta}{\ell}\tau$, by step 7 and because $\ell\mu(E)=L$ and $\frac{2D_\delta}{\delta}=\frac{2(1+\delta)(1+2\delta)}{\delta^2}$.

Then $C\le2C'+\frac32$, and choosing $\delta,a$ small gives the corollary. Under (1.2), step 6 has $\sec(\pi\beta/2)$ in place of $\sec\pi\beta$, and step 7 then gives exponent $n\pi\beta\sec(\pi\beta/2)$. $\square$

### 12.3 Jaming's rearrangement conjecture implies the corrected conjecture [proved implication]

Ph. Jaming, *On the Fourier transform of the symmetric decreasing rearrangements*, Ann. Inst. Fourier 61 (2011); arXiv:0809.0604, Conjecture 1. *There is $\kappa_d$ such that for every $\Sigma\subset\mathbb R^d$ of finite positive measure and every $\varphi\in L^2(\mathbb R^d)$: $\int_{\mathbb R^d\setminus\Sigma^*}|\widehat{|\varphi|^*}|^2\le\kappa_d\int_{\mathbb R^d\setminus\Sigma}|\hat\varphi|^2$.* Here $^*$ is the symmetric decreasing rearrangement, and Jaming uses the same Fourier normalization.

**Claim.** If Conjecture 1 holds for $d=1$ with $\kappa_1$, then for all $E,\Sigma$ of finite positive measure, $C'(E,\Sigma)\le\kappa_1(1+M(\frac\pi2L))$ and $C\le2C'+\frac32$. So the corrected conjecture holds in the sharp form $O((1+L)e^{\pi L})$.

*Proof.* Let $\varphi\in L^2(E)$. Then $|\varphi|^*\in L^2(E^*)$ with the same norm, where $E^*=(-\frac{|E|}2,\frac{|E|}2)$. By Propositions 2.1(a) and 3.2 applied to the intervals $E^*,\Sigma^*$, $\int_{\mathbb R\setminus\Sigma^*}|\widehat{|\varphi|^*}|^2=\||\varphi|^*\|^2-\|P_{\widehat{\Sigma^*}}|\varphi|^*\|^2\ge(1-\lambda_0(c))\|\varphi\|^2$ with $c=\frac\pi2L$. So $\int_{\mathbb R\setminus\Sigma}|\hat\varphi|^2\ge\kappa_1^{-1}(1-\lambda_0(c))\|\varphi\|^2$, i.e. $1-\gamma^2\ge\kappa_1^{-1}(1-\lambda_0)$. Then $C'\le1/(1-\gamma^2)\le\kappa_1/(1-\lambda_0)\le\kappa_1(1+M)$. $\square$

Jaming states that Conjecture 1 would imply his Conjecture 2, $C\le C_de^{C_d(|S||\Sigma|)^{1/d}}$, with unspecified constants. The point here is that, combined with the interval computation, it would give the sharp exponent $\pi$.

### 12.4 General sets: reduction to a "Turán lemma at high density" [conditional on Lemma T]

For non-interval $\Sigma$ the frequency set $\mathcal M$ of step 2 is not consecutive, so Remez must be replaced by a Turán-type inequality in the number $n$ of terms. The proof of §12.2 then goes through with two changes:

- $n-1$ is random. With $v$ uniform on $(1,1+\delta)$, the computation of step 3 applied to $h=\mathbf 1_\Sigma$ gives
$$\mathbb E(n-1)\le\frac{\mu(\Sigma)}\varepsilon+\frac{2(1+\delta)}{\delta}\log\Bigl(1+\frac{\mu(\Sigma)}{2\varepsilon}\Bigr).$$
- Markov is applied to $n-1$ with factor $1+\delta$ and to $X$ with a large factor; both events then hold with positive probability.

This needs the following lemma.

> **Lemma T (missing).** There are $\kappa<\infty$ and functions $\beta_0(\eta)>0$, $K(\eta)<\infty$ such that for every $\eta>0$, every $p(t)=\sum_{k=1}^nc_ke^{2\pi im_kt}$ with distinct $m_k\in\mathbb Z$, and every measurable $F\subset[0,1)$ with $\beta:=1-\mu(F)\le\beta_0$: $\sup_{[0,1)}|p|\le K(\eta)\,e^{(\kappa+\eta)\beta n}\sup_F|p|$.

Given Lemma T, the argument yields $C'(E,\Sigma)\le A_\eta e^{(2\kappa+\eta)\mu(E)\mu(\Sigma)}$ for all sets. With $\kappa=\pi/2$ this is the corrected conjecture; with $\kappa=\pi$ it is $w=2\pi$.

What is known about Lemma T:

- Consecutive frequencies: true with $\kappa=\pi$ by Erdélyi's Theorem 2.3, and with $\kappa=\pi/2$ for even polynomials by his Theorem 2.1.
- $\kappa=\pi/2$ cannot be improved: arcs with Chebyshev polynomials show this.
- Nazarov's Turán lemma, Theorem 1.4 with $(16e/(\pi\mu(F)))^{n-1}$, does not give $e^{O(\beta n)}$ as $\beta\to0$. This is exactly why his $w$ is attained at a large $\alpha^*=0.81$.

The proof of this implication is the §12.2 proof with these two modifications. It is written only at this level of detail, so treat it as a sketch until audited.

### 12.5 Unions of intervals [numerical]

`code/ab3_unions.py` (output `code/ab3_unions_output.txt`) computes $1-\gamma(E,\Sigma)^2$ by Gauss–Legendre Nyström on each piece, in double precision, for $L\le4$. It compares this with $1-\lambda_0(\frac\pi2L)$ for intervals of the same lengths.

- Structured families: two equal pieces with gaps $0.05$–$3$, with $\Sigma$ an interval or a union of two unequal pieces. Every case gives a ratio $(1-\gamma^2)/(1-\lambda_0)\ge1$; the ratios range from $1.13$ to $299$.
- Random unions of ≤3 intervals: minimum ratio $1.0018$ over 122 samples with exactly one set a non-interval, and $1.0181$ over 150 samples with both sets non-intervals.

This supports the conjecture that intervals are extremal for both sets, $\gamma(E,\Sigma)\le\gamma(I,J)$, which would give the corrected conjecture in the sharp form of 12.1. It is evidence only: small $L$, few pieces.

### 12.6 Improving $w\approx10.59$ for general sets [failed]

No improvement for general sets was obtained. Facts [numerical]:

- $w=\inf_\alpha\frac2\alpha\log\frac{16e}{\pi(1-\alpha)}=10.589068$, attained at $\alpha^*=0.811126$, so $w/\pi=3.37$.
- In Nazarov's parametrization, a Turán constant $A$ in place of $16e/\pi$ gives $w(A)=\inf_\alpha\frac2\alpha\log\frac A{1-\alpha}$. Reaching $w=\pi$ requires $A\le1.1266$; $A=2e$ gives $8.21$ and $A=4$ gives $7.39$.

The structural obstruction is that $(A/\mu)^{n-1}$ does not tend to $1$ as $\mu(F)\to1$; Lemma T is the right replacement. The only unconditional improvements here are in the one-interval case (12.2: exponent $2\pi$, and 12.1 conditionally: $\pi$).

---

## 13. Files

- `code/ab1_numerics.py` with `code/ab1_numerics_output.txt`: §10.
- `code/two_projection_check.py` with `_output.txt`: Proposition 2.1.
- `code/side_remark_small_m.py` with `_output.txt`: §11.
- `code/ab3_unions.py` with `_output.txt`: §12.5–12.6.
