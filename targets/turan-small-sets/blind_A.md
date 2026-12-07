# Blind reconstruction A (level 1) — claims A1, A2, A3 of target turan-small-sets

Author: Curated by Paata Ivanisvili.

**Level: 1.** I was given only the setting, the hypotheses and the claimed conclusions; no lemma statements.
Sources read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; `paper/turan-constant/main.tex` (Theorem A, Theorem A′, Lemma poly, and the
preliminaries/proof of Theorem A, whose intermediate steps I re-derive below instead of citing them); Nazarov's 1994 TeX
(`data/pdf/arch_paper.tex`, Theorem 1.5 statement only); and, for the Nikolskii inequality, the published papers of Borwein–Erdélyi
(2006), Erdélyi (2017), Denisov (2016) and Kós (2008), via web search. **Not read:** `constructor_A.md`, `code_A/`, `NOTE.md` §§4–7,
any audit/blind file other than this one, `AUDIT.md`. So I could not compare with the written proof; that comparison is left to the
coordinator/auditor (see §7 for the points worth comparing).

Code (evidence and one interval-arithmetic certificate): `code_blindA/`.

**Status: COMPLETE.** All four statements (A1, A2, A3(a), A3(b)) reconstructed with complete proofs at level 1; verdicts below.

---------------------------------------------------------------------------------------------------------------------------------

## 0. Verdicts (level 1)

| claim | verdict | key idea | constant |
|---|---|---|---|
| A1 | **VALID** | factorise $P=Ce^{\beta z}QR$ around the maximum point $t_0$ with window $W=2(n-1)/\Lambda$; apply the sharp Remez inequality to $Q$ on the short interval $J=[t_0-\delta,t_0+\delta]\cap I$ with $\delta=x/(1.1u^2)$, and pay the variation of $\log\lvert Ce^{\beta z}R\rvert$ over $J$ | my proof gives $C=5.9371$ (certified), so the claimed $C=7.2$ holds a fortiori; this method gives $\approx5.35$ as $u\to0$ |
| A2 | **VALID** | lower bound: Lemma poly with $T_{n-1}(\frac{2t}{1-x}-1)$, $E=(1-x,1]$; upper bound: same factorisation centred at $\frac12$, window $W=1/(2\sqrt\kappa)$, sharp Remez on all of $I$ | exactly the claimed $(1+\frac{\sqrt\kappa}{2\pi})L(x)+6.32\sqrt\kappa+1.17\kappa$ |
| A3(a) | **VALID** (with the right citation) | whole-interval Nikolskii inequality $\sup_I\lvert P\rvert\le\frac{\pi n}{2}\lVert P\rVert_{L^2(I)}$ (Erdélyi 2017, Thm 2.3, which rests on Denisov 2016) + Cauchy–Schwarz | $\log(\pi n/2)$ as claimed; $\log(2n)$ using only Kós 2008 |
| A3(b) | **VALID** | level sets: for $\lambda<\mu:=e^{-B^*(2x)n-\epsilon_n}$, $\lvert\{\lvert P\rvert>\lambda\sup_I\lvert P\rvert\}\rvert>2x$ | as claimed |

Citation warning for A3(a): the Borwein–Erdélyi 2006 inequality "for shift-invariant spaces" bounds the sup only on an **interior**
subinterval $[a+\delta,b-\delta]$ and cannot give $\sup_I$. The whole-interval bound with constant $\pi n/2$ is Erdélyi's 2017
Theorem 2.3 (real frequencies; it uses Denisov's endpoint estimate). Details in §1, T5.

---------------------------------------------------------------------------------------------------------------------------------

## 1. Tools, with exact hypotheses

Throughout, $m:=n-1\ge1$, $I=[0,1]$, $L(y)=\log\frac{1+\sqrt y}{1-\sqrt y}=2\,\mathrm{artanh}\sqrt y$ for $0\le y<1$.

**T1 (sharp Remez inequality; Remez 1936; stated in this form in Erdélyi's survey *George Lorentz and inequalities in approximation*, §2,
and in Borwein–Erdélyi, *Polynomials and Polynomial Inequalities*, Ch. 5).** If $q$ is a real algebraic polynomial of degree $\le N$ and $\lvert\{t\in[-1,1]:\lvert q(t)\rvert\le1\}\rvert\ge2-s$ with $0<s<2$, then
$\sup_{[-1,1]}\lvert q\rvert\le T_N(\frac{2+s}{2-s})$.
*Form used.* Let $K$ be a compact interval, $F\subset K$ measurable with $\lvert F\rvert\ge(1-\varepsilon)\lvert K\rvert$, $0\le\varepsilon<1$, and $Q$ a
polynomial of degree $\le N$ with **complex** coefficients. Then
$$\sup_K\lvert Q\rvert\le T_N\Bigl(\frac{1+\varepsilon}{1-\varepsilon}\Bigr)\sup_F\lvert Q\rvert\le e^{N L(\varepsilon)}\sup_F\lvert Q\rvert .\tag{1.1}$$
Proof of the form used: if $Q\equiv$ const it is trivial. Pick $t_*\in K$ with $\lvert Q(t_*)\rvert=\sup_K\lvert Q\rvert>0$ and $\lvert\xi\rvert=1$ with
$\xi Q(t_*)=\lvert Q(t_*)\rvert$; $q:=\mathrm{Re}(\xi Q)$ is a real polynomial of degree $\le N$ on $\mathbb R$ with $\lvert q\rvert\le\lvert Q\rvert$ and
$q(t_*)=\sup_K\lvert Q\rvert$. Put $M'=\sup_F\lvert Q\rvert$ (pointwise sup). $M'>0$, since otherwise $q=0$ on a set of positive measure, so $q\equiv0$,
contradicting $q(t_*)>0$. The set $\{t\in K:\lvert q(t)\rvert\le M'\}\supset F$ has measure $\ge(1-\varepsilon)\lvert K\rvert$; after the affine map
$K\to[-1,1]$ (so $s=2\varepsilon$) T1 applied to $q/M'$ gives $\sup_K\lvert Q\rvert=q(t_*)\le T_N(\frac{1+\varepsilon}{1-\varepsilon})M'$. Finally, for
$y=\frac{1+\varepsilon}{1-\varepsilon}\ge1$, $y+\sqrt{y^2-1}=\frac{1+\sqrt\varepsilon}{1-\sqrt\varepsilon}$ (since $y^2-1=\frac{4\varepsilon}{(1-\varepsilon)^2}$), and
$T_N(y)=\frac12[(y+\sqrt{y^2-1})^N+(y+\sqrt{y^2-1})^{-N}]\le(y+\sqrt{y^2-1})^N=e^{NL(\varepsilon)}$. Also $T_N$ is increasing on $[1,\infty)$, so
$\varepsilon$ may be replaced by any upper bound $<1$. $\square$

**T2 (Langer's lemma; Langer 1931; Nazarov 1994, Lemma 1.3; turan-constant paper, Lemma 2.3).** Let $p(z)=\sum_{k=1}^{n'}c_ke^{i\lambda_kz}$,
$n'\ge2$, all $c_k\ne0$, $\lambda_1<\dots<\lambda_{n'}$, $\Lambda=\lambda_{n'}-\lambda_1$.
(a) Every closed strip $\{\lvert\mathrm{Re}\,z-a\rvert\le X\}$ ($a\in\mathbb R$, $X>0$) contains at most $n'-1+\Lambda X/\pi$ zeros of $p$ with
multiplicity.
(b) If the vertical segment $\{x_*+is:s_1\le s\le s_2\}$ contains no zero of $p$, a continuous branch of $\arg p(x_*+is)$ changes by at
most $\pi(n'-1)$ in absolute value.
(The paper proves (b) completely — real exponential sums $s\mapsto\mathrm{Im}(\bar\xi p(x_*+is))$ have at most $n'-1$ real zeros — and
cites (a).) For $P\in\mathcal E_n$ with $n'\le n$ active frequencies both bounds hold with $n'-1$ replaced by $n-1$; I always use them
in that weaker form, so no reduction of $n$ is needed (this matters because $u$ depends on $n$).

**T3 (Hadamard).** An entire $f\not\equiv0$ of order $\le1$ with $f(0)\ne0$ is $f(z)=e^{\alpha+\beta_0z}\prod_jE_1(z/z_j)$, $E_1(w)=(1-w)e^w$,
$\sum_j\lvert z_j\rvert^{-2}<\infty$, product absolutely and locally uniformly convergent (genus-0 products are rewritten in this form). Every
$P\in\mathcal E_n$ extends to an entire function of exponential type, hence of order $\le1$.

**T4 (Lemma poly of the paper).** For $\varepsilon>0$, $u_\varepsilon(t)=(e^{i\varepsilon t}-1)/(i\varepsilon)$; for every algebraic polynomial $P_0$
of degree $\le n-1$, $P_0(u_\varepsilon)\in\mathcal E_n$, $\Lambda(P_0(u_\varepsilon))\le(n-1)\varepsilon$, and $P_0(u_\varepsilon)\to P_0$ uniformly on compact
subsets of $\mathbb R$ as $\varepsilon\to0$.

**T5 (Nikolskii-type inequalities) — exact statements.**
* Borwein–Erdélyi, *Nikolskii-type inequalities for shift invariant function spaces*, Proc. AMS 134 (2006) 3243–3246: *Let
  $V_n\subset C[a,b]$ be a shift invariant vector space of complex-valued functions on $\mathbb R$ of dimension $n+1$ over $\mathbb C$, and
  $p\in(0,2]$. Then $\lVert f\rVert_{L^\infty[a+\delta,b-\delta]}\le2^{2/p^2}\bigl(\frac{n+1}{\delta}\bigr)^{1/p}\lVert f\rVert_{L^p[a,b]}$ for every
  $f\in V_n$ and $\delta\in(0,\frac12(b-a))$.* This is an **interior** estimate ($\sqrt{2(n+1)/\delta}$ for $p=2$); it says nothing
  at the endpoints and cannot by itself bound $\sup_I\lvert P\rvert$ by $\lVert P\rVert_{L^2(I)}$.
* Erdélyi, *Inequalities for exponential sums*, Sb. Math. 208 (2017) (arXiv:1602.02315), Theorem 2.3: *for
  $\mathcal T_n=\{f(t)=\sum_{j=1}^na_je^{i\lambda_jt}:\ a_j\in\mathbb C,\ \lambda_1<\dots<\lambda_n\ \text{real}\}$,
  $\lVert f\rVert_{[0,1]}\le\frac{\pi n}{2}\lVert f\rVert_{L_2[0,1]}$.* Its proof applies the endpoint inequality
  $\lvert f(0)\rvert\le\frac{\pi n}{2}\lVert f\rVert_{L_2[0,1]}$ ($f\in\mathcal T_n$; Denisov, Proc. AMS 144 (2016) 1029–1039, §3, which states it as
  $\lvert T(0)\rvert\le\frac{\pi p}{2}\lVert T\rVert_{L^2[0,1]}$ for $p$-term sums with real $\lambda_1<\dots<\lambda_p$) to $s\mapsto f(y-sy)$ and
  $s\mapsto f(y+s(1-y))$, both in $\mathcal T_n$, getting $y\lvert f(y)\rvert^2\le(\frac{\pi n}2)^2\int_0^y\lvert f\rvert^2$ and
  $(1-y)\lvert f(y)\rvert^2\le(\frac{\pi n}2)^2\int_y^1\lvert f\rvert^2$; adding gives the claim. (I checked this splitting step; it is correct.)
  Every $P\in\mathcal E_n$ lies in $\mathcal T_n$ (merge equal frequencies, pad with zero coefficients).
* Weaker but older: Kós, Acta Math. Hungar. 119 (2008) 219–226: $\lvert f(0)\rvert\le2n\lVert f\rVert_{L_2[0,1]}$ for
  $f=\sum_{j\le n}a_je^{\lambda_jt}$ with $\mathrm{Re}\,\lambda_j\ge0$ (contains $\mathcal T_n$ and is closed under the two maps above when the
  $\lambda_j$ are purely imaginary); the same splitting gives $\sup_{[0,1]}\lvert f\rvert\le2n\lVert f\rVert_{L_2[0,1]}$ on $\mathcal T_n$.

**Nazarov's Turán lemma** (St. Petersburg Math. J. 5 (1994), Thm 1.5: real distinct frequencies, $E\subset I$ measurable,
$\sup_I\lvert p\rvert\le(316\lvert I\rvert/\lvert E\rvert)^{n-1}\sup_E\lvert p\rvert$) is **not needed** anywhere below.

---------------------------------------------------------------------------------------------------------------------------------

## 2. The factorisation lemma (re-derived; it is the engine of A1 and A2)

**Lemma F.** Let $P\in\mathcal E_n\setminus\{0\}$, $n\ge2$, with at least two active frequencies and spread $\Lambda>0$; let $c\in\mathbb R$ with
$P(c)\ne0$, and $W>0$. Put $p(z)=P(z+c)$ (an exponential sum with the same frequencies), let $(z_j)$ be its zeros with multiplicity,
$\mathcal N=\{j:\lvert\mathrm{Re}\,z_j\rvert\le W\}$, $\mathcal F=\{j:\lvert\mathrm{Re}\,z_j\rvert>W\}$, $N=\#\mathcal N$. Then
$$p(z)=Ce^{\beta z}Q(z)R(z),\qquad Q(z)=\prod_{j\in\mathcal N}(z-z_j),\qquad R(z)=\prod_{j\in\mathcal F}E_1(z/z_j),$$
with $C\ne0$, $\beta\in\mathbb C$, and, writing $\Sigma_W:=\sum_{j\in\mathcal F}\lvert\mathrm{Re}\,z_j\rvert^{-2}$:
1. $N\le m+\Lambda W/\pi$;
2. $\Sigma_W\le m/W^2+2\Lambda/(\pi W)$;
3. for $\lvert\mathrm{Re}\,z\rvert\le W'<W$: $\lvert R'(z)/R(z)\rvert\le\lvert z\rvert\,\Sigma_W/(1-W'/W)$; hence for real $\tau$ with $\lvert\tau\rvert\le W'<W$,
   $\bigl\lvert\log\lvert R(\tau)\rvert-\log\lvert R(0)\rvert\bigr\rvert\le\tau^2\Sigma_W/(2(1-W'/W))$;
4. $\lvert\mathrm{Re}\,\beta\rvert\le\sqrt{\pi(m+N)\Sigma_W}\le\sqrt{(2\pi m+\Lambda W)\,(m/W^2+2\Lambda/(\pi W))}$.

*Proof.* $p(0)=P(c)\ne0$. By T3, $p=e^{\alpha+\beta_0z}\prod_jE_1(z/z_j)$. $\mathcal N$ is finite by item 1. For $j\in\mathcal N$,
$E_1(z/z_j)=-z_j^{-1}(z-z_j)e^{z/z_j}$, so the factorisation holds with $C=e^\alpha\prod_{\mathcal N}(-z_j^{-1})$,
$\beta=\beta_0+\sum_{\mathcal N}z_j^{-1}$.
1. T2(a) with $a=0$, $X=W$ (and $n'-1\le m$).
2. Let $\mathcal N(X)=\#\{j:\lvert\mathrm{Re}\,z_j\rvert\le X\}$ (right-continuous, $\le m+\Lambda X/\pi$ by T2(a)). For $X>W$, Stieltjes integration by
   parts gives $\int_{(W,X]}t^{-2}d\mathcal N(t)=\frac{\mathcal N(X)}{X^2}-\frac{\mathcal N(W)}{W^2}+\int_W^X\frac{2\mathcal N(t)}{t^3}dt\le\frac{m+\Lambda X/\pi}{X^2}+
   \int_W^\infty\bigl(\frac{2m}{t^3}+\frac{2\Lambda}{\pi t^2}\bigr)dt$. Let $X\to\infty$: $\Sigma_W\le\frac m{W^2}+\frac{2\Lambda}{\pi W}$.
3. $\frac{d}{dz}\log E_1(z/z_j)=\frac1{z-z_j}+\frac1{z_j}=\frac{z}{z_j(z-z_j)}$; termwise differentiation is legitimate (locally uniform convergence).
   For $j\in\mathcal F$ and $\lvert\mathrm{Re}\,z\rvert\le W'$: $\lvert z_j\rvert\ge\lvert\mathrm{Re}\,z_j\rvert$ and
   $\lvert z-z_j\rvert\ge\lvert\mathrm{Re}\,z_j\rvert-W'\ge(1-W'/W)\lvert\mathrm{Re}\,z_j\rvert$ (as $\lvert\mathrm{Re}\,z_j\rvert>W$). Summing gives the first
   bound. $R$ has no zeros in $\lvert\mathrm{Re}\,z\rvert\le W$, and $\frac{d}{d\tau}\log\lvert R(\tau)\rvert=\mathrm{Re}\frac{R'}{R}(\tau)$, so integrating
   $\lvert R'/R(\sigma)\rvert\le\lvert\sigma\rvert\Sigma_W/(1-W'/W)$ from $0$ to $\tau$ gives the second.
4. Fix $0<\eta<W$ and $x_*\in(-\eta,\eta)$ such that the line $\mathrm{Re}\,z=x_*$ contains no zero of $p$ (zeros are countable). For $y>0$
   follow continuous branches of the arguments along $S=\{x_*+is:\lvert s\rvert\le y\}$ (no factor vanishes on $S$):
   $\Delta_S\arg p=\Delta_S\arg e^{\beta z}+\sum_{\mathcal N}\Delta_S\arg(z-z_j)+\Delta_S\arg R$. Here $\Delta_S\arg e^{\beta z}=\mathrm{Im}(\beta\cdot2iy)=2y\,
   \mathrm{Re}\,\beta$; each $\lvert\Delta_S\arg(z-z_j)\rvert<\pi$ (angle subtended by $S$ at a point off $S$); $\lvert\Delta_S\arg R\rvert\le
   \int_{-y}^y\lvert\frac{R'}{R}(x_*+is)\rvert ds\le\frac{\Sigma_W}{1-\eta/W}\int_{-y}^y(\eta+\lvert s\rvert)ds=\frac{\Sigma_W(2\eta y+y^2)}{1-\eta/W}$ (item 3
   with $W'=\eta$); and $\lvert\Delta_S\arg p\rvert\le\pi m$ (T2(b)). So $2y\lvert\mathrm{Re}\,\beta\rvert\le\pi(m+N)+\Sigma_W(2\eta y+y^2)/(1-\eta/W)$. As
   $\beta,N,\Sigma_W$ do not depend on $\eta$, let $\eta\to0$: $2y\lvert\mathrm{Re}\,\beta\rvert\le\pi(m+N)+\Sigma_Wy^2$ for all $y>0$. If $\Sigma_W=0$ let
   $y\to\infty$ ($\mathrm{Re}\,\beta=0$); otherwise take $y=\sqrt{\pi(m+N)/\Sigma_W}$. The last inequality uses items 1–2. $\square$

(Items 1–4 are the paper's (3.1), Lemma 3.1, (3.4) and the first display of §3.4, re-derived with the centre at an arbitrary real
point $c$; the paper centres at the middle of $I$.)

---------------------------------------------------------------------------------------------------------------------------------

## 3. Claim A1 — complete proof, constant $C=5.9371$

**Theorem A1.** Let $n\ge2$, $P\in\mathcal E_n\setminus\{0\}$ with spread $\Lambda$, $E\subset I$ measurable, $\lvert E\rvert=x$,
$u=\max\{\sqrt x,(\Lambda x/m)^{1/3}\}\le\frac12$. Then $\sup_I\lvert P\rvert\le e^{5.9371\,u\,m}\sup_{I\setminus E}\lvert P\rvert$. In particular the claim
holds with $C=7.2$.

*Step 0 (trivial cases).* If $P$ has one active frequency, $\lvert P\rvert$ is constant and $I\setminus E\ne\emptyset$ ($x\le\frac14$); ratio $1$. If
$x=0$, $I\setminus E$ is dense in $I$ and $P$ is continuous; ratio $1$. So assume $x>0$ and $\ge2$ active frequencies, so $\Lambda>0$ and
$k:=\Lambda/m>0$; note $kx\le u^3$ and $x\le u^2$.

*Step 1 (local window).* Let $t_0\in I$ with $\lvert P(t_0)\rvert=\sup_I\lvert P\rvert=:M>0$. Fix $\delta\in(x,1]$ and $W>\delta$ (chosen in Step 5). Let
$J=[t_0-\delta,t_0+\delta]\cap I$. Checking the four cases ($t_0\pm\delta$ inside/outside $I$) gives $\lvert J\rvert\ge\delta$ (because $\delta\le1$), and
$\lvert t-t_0\rvert\le\delta$ on $J$. Since $\lvert J\cap E\rvert\le x$, the set $J\setminus E$ has measure $\ge(1-x/\delta)\lvert J\rvert$.

*Step 2 (factorise around $t_0$).* Apply Lemma F with $c=t_0$: $P(t_0+\tau)=Ce^{\beta\tau}Q(\tau)R(\tau)$. Put $G=Ce^{\beta z}R$, so
$\lvert P(t_0+\tau)\rvert=\lvert Q(\tau)\rvert\lvert G(\tau)\rvert$ and $M=\lvert Q(0)\rvert\lvert G(0)\rvert$.

*Step 3 (Remez on $J$).* $\tau\mapsto Q(\tau)$ is a complex polynomial of degree $N$. By (1.1) on $K=J-t_0$, $F=(J\setminus E)-t_0$,
$\varepsilon\le x/\delta$: $\lvert Q(0)\rvert\le\sup_{J-t_0}\lvert Q\rvert\le e^{NL(x/\delta)}\sup_{(J\setminus E)-t_0}\lvert Q\rvert$.

*Step 4 (the smooth factor).* For $\lvert\tau\rvert\le\delta$ (Lemma F, item 3 with $W'=\delta$):
$\log\lvert G(0)\rvert-\log\lvert G(\tau)\rvert=-\tau\,\mathrm{Re}\,\beta-(\log\lvert R(\tau)\rvert-\log\lvert R(0)\rvert)\le V:=\delta\lvert\mathrm{Re}\,\beta\rvert+
\frac{\delta^2\Sigma_W}{2(1-\delta/W)}$.
Hence for $t\in J\setminus E$: $\lvert P(t)\rvert\ge\lvert Q(t-t_0)\rvert\,\lvert G(0)\rvert e^{-V}$, and with Step 3
$$\sup_{I\setminus E}\lvert P\rvert\ge\sup_{J\setminus E}\lvert P\rvert\ge\lvert G(0)\rvert e^{-V}e^{-NL(x/\delta)}\lvert Q(0)\rvert=e^{-V-NL(x/\delta)}M .$$
With Lemma F items 1, 2, 4 this is the **master inequality**: for all $\delta\in(x,1]$ and $W>\delta$,
$$\log\frac{\sup_I\lvert P\rvert}{\sup_{I\setminus E}\lvert P\rvert}\le\Bigl(m+\frac{\Lambda W}\pi\Bigr)L\Bigl(\frac x\delta\Bigr)
+\delta\sqrt{(2\pi m+\Lambda W)\Bigl(\frac m{W^2}+\frac{2\Lambda}{\pi W}\Bigr)}+\frac{\delta^2}{2(1-\delta/W)}\Bigl(\frac m{W^2}+\frac{2\Lambda}{\pi W}\Bigr).\tag{3.1}$$

*Step 5 (choice of parameters).* Write $W=\omega/k$, $\delta=x/(\sigma u^2)$ with $\omega>0$, $\sigma\ge1$. Then $\Lambda W=m\omega$,
$\frac m{W^2}+\frac{2\Lambda}{\pi W}=mk^2h(\omega)$ with $h(\omega)=\frac1{\omega^2}+\frac2{\pi\omega}$, and
$(2\pi m+\Lambda W)(\frac m{W^2}+\frac{2\Lambda}{\pi W})=m^2k^2g(\omega)^2$ with $g(\omega)^2=(2\pi+\omega)h(\omega)=\frac{2\pi}{\omega^2}+\frac5\omega+\frac2\pi$.
Also $x/\delta=\sigma u^2$, $\delta k=kx/(\sigma u^2)\le u/\sigma$, $\delta/W=\delta k/\omega\le u/(\sigma\omega)$. Constraints: $\delta\le1$ holds as
$x\le u^2$; $\delta>x$ iff $\sigma u^2<1$; $\delta<W$ holds if $u<\sigma\omega$. Dividing (3.1) by $m$, its right side becomes
$(1+\frac\omega\pi)L(\sigma u^2)+(\delta k)\,g(\omega)+\frac{(\delta k)^2h(\omega)}{2(1-\delta k/\omega)}$, which is increasing in $\delta k\in[0,\omega)$; with
$\delta k\le u/\sigma$:
$$\frac1m\log\frac{\sup_I\lvert P\rvert}{\sup_{I\setminus E}\lvert P\rvert}\le\Psi_{\sigma,\omega}(u):=\Bigl(1+\frac\omega\pi\Bigr)L(\sigma u^2)+\frac{g(\omega)}{\sigma}u
+\frac{h(\omega)}{2\sigma^2}\cdot\frac{u^2}{1-u/(\sigma\omega)} .\tag{3.2}$$
Take $\sigma=1.1$, $\omega=2$ (constraints at $u\le\frac12$: $\sigma u^2\le0.275<1$, $u/(\sigma\omega)\le0.228<1$). Explicitly
$\Psi(u)=(1+\frac2\pi)L(1.1u^2)+1.97242\,u+0.23484\,\frac{u^2}{1-u/2.2}$.

*Step 6 (monotonicity).* $\Psi(u)/u$ is nondecreasing on $(0,\frac12]$: $L(\sigma u^2)/u=\sqrt\sigma\cdot L(y)/\sqrt y$ with $y=\sigma u^2$ and
$L(y)/\sqrt y=2\sum_{j\ge0}y^j/(2j+1)$ increasing; the second term over $u$ is constant; the third over $u$ is $u/(1-u/2.2)$ times a constant.
So $\Psi(u)\le u\cdot\Psi(\frac12)/\frac12$.

*Step 7 (the number).* Interval arithmetic (`code_blindA/a1_certify.py`, 120-bit mpmath `iv`):
$\Psi(\frac12)/\frac12\in[5.937011578666,5.937011578667]$ (Remez term 3.81264, exponential term 1.97242, far-zero term 0.15195). Hence
$\log(\sup_I\lvert P\rvert/\sup_{I\setminus E}\lvert P\rvert)\le5.9371\,u\,m$. $\blacksquare$

*Remarks.* (i) Optimising $(\sigma,\omega)$ for each $u$ (`code_blindA/a1_constant.py`, numerics only) gives
$C(u)=5.3514$ as $u\to0$ ($\sigma\approx1.44$, $\omega\approx1.53$) rising to $5.9368$ at $u=\frac12$; the fixed choice above loses nothing
visible at $u=\frac12$. As $u\to0$ the limit is $\min_{\sigma\ge1,\omega>0}[2(1+\omega/\pi)\sqrt\sigma+g(\omega)/\sigma]=3\cdot2^{-2/3}
\min_\omega(4(1+\omega/\pi)^2g(\omega))^{1/3}\approx5.351$. So my route gives any $C\ge5.9371$; the claimed $7.2$ is weaker and therefore
also proved. (ii) The $x^{1/3}$ comes from balancing the Remez loss $\approx2m\sqrt{x/\delta}$ against the variation
$\delta\lvert\mathrm{Re}\,\beta\rvert\approx\delta\cdot\sqrt{2/\pi}\,\Lambda$ of the exponential factor; when $\Lambda\to0$ the same inequality (3.1) with
$\delta=1$, $W\to\infty$ gives $L(x)m$, the polynomial rate. (iii) Nothing requires $\Lambda\le K m$; the hypothesis is only $u\le\frac12$.

**Consequence (claimed).** Fix $K>0$, put $x_0=\min\{\frac14,\frac1{8K}\}$, $B_K(x)=C\max\{\sqrt x,(Kx)^{1/3}\}$, $\epsilon_n=0$. If
$\Lambda(P)\le K(n-1)$ and $0<\lvert E\rvert=x<x_0$ then $u\le\max\{\sqrt x,(Kx)^{1/3}\}\le\frac12$, so
$\sup_{I\setminus E}\lvert P\rvert\ge e^{-Cum}\sup_I\lvert P\rvert\ge e^{-B_K(x)n}\sup_I\lvert P\rvert$; for $n=1$ $\lvert P\rvert$ is constant. $B_K>0$ and
$B_K(0+)=0$. So Q6 holds on this class with $\epsilon_n=0$, with $C=5.9371$ (or $7.2$). **VALID.**

---------------------------------------------------------------------------------------------------------------------------------

## 4. Claim A2 — complete proof

Let $0<x<1$, $\rho_x=\frac{1+\sqrt x}{1-\sqrt x}$, $\log\rho_x=L(x)$.

**Lower bound $T_{n-1}(\frac{1+x}{1-x})\le M_n(x;\kappa)$ (every $\kappa>0$, $n\ge2$).** $P_0(t)=T_{m}(\frac{2t}{1-x}-1)$ has degree $m$;
$E=(1-x,1]$, $\lvert E\rvert=x$, $I\setminus E=[0,1-x]$, where $\frac{2t}{1-x}-1\in[-1,1]$, so $\sup_{I\setminus E}\lvert P_0\rvert=1$ (attained at $t=0$), and
$P_0(1)=T_m(\frac{1+x}{1-x})$. By T4, $P_\varepsilon=P_0(u_\varepsilon)\in\mathcal E_n$, $\Lambda(P_\varepsilon)\le m\varepsilon\le\kappa m$ for $\varepsilon\le\kappa$,
$P_\varepsilon\to P_0$ uniformly on $I$; so $P_\varepsilon\ne0$ for small $\varepsilon$, $\sup_I\lvert P_\varepsilon\rvert\ge\lvert P_\varepsilon(1)\rvert\to T_m(\frac{1+x}{1-x})$
and $\sup_{I\setminus E}\lvert P_\varepsilon\rvert\to1$. Hence $M_n(x;\kappa)\ge\limsup_{\varepsilon\to0}\sup_I\lvert P_\varepsilon\rvert/\sup_{I\setminus E}\lvert P_\varepsilon\rvert\ge
T_m(\frac{1+x}{1-x})$. Since $\frac{1+x}{1-x}+\sqrt{(\frac{1+x}{1-x})^2-1}=\rho_x$, $T_m(\frac{1+x}{1-x})\ge\frac12\rho_x^m$.

**Upper bound (for $0<\kappa\le\frac14$, every $n\ge2$).** Let $\Lambda(P)\le\kappa m$, $\lvert E\rvert\le x$; assume $\ge2$ active frequencies
(else ratio $1$). Put $\theta=\sqrt\kappa\le\frac12$, $W=1/(2\theta)\ge1$, and apply Lemma F with $c=\frac12$, $G=Ce^{\beta z}R$:
$\sup_I\lvert P\rvert\le\sup_I\lvert Q(\cdot-\frac12)\rvert\sup_I\lvert G(\cdot-\frac12)\rvert$ and $\sup_{I\setminus E}\lvert P\rvert\ge\sup_{I\setminus E}\lvert Q(\cdot-\frac12)\rvert
\inf_I\lvert G(\cdot-\frac12)\rvert$. So
$\log\frac{\sup_I\lvert P\rvert}{\sup_{I\setminus E}\lvert P\rvert}\le NL(x)+\lvert\mathrm{Re}\,\beta\rvert+\mathrm{osc}_{[-1/2,1/2]}\log\lvert R\rvert$, using (1.1) on
$K=I$ with $\varepsilon\le x$, and $\mathrm{osc}\,\mathrm{Re}(\beta\tau)\le\lvert\mathrm{Re}\,\beta\rvert\cdot1$. With $W'=\frac12$, $W'/W=\theta$, item 3 gives
$\mathrm{osc}\log\lvert R\rvert\le2\cdot\frac{(1/2)^2\Sigma_W}{2(1-\theta)}=\frac{\Sigma_W}{4(1-\theta)}$, and item 2 with $1/W=2\theta$:
$\Sigma_W\le4\theta^2m+4\theta\Lambda/\pi$, so $\mathrm{osc}\log\lvert R\rvert\le\frac{\theta^2}{1-\theta}m+\frac{\theta}{1-\theta}\frac\Lambda\pi\le\theta m+\frac\Lambda\pi$
(as $\theta\le\frac12$). Item 1: $N\le m+\Lambda/(2\pi\theta)$. Item 4 with $a:=m$, $b:=\Lambda W/\pi$: $\pi(m+N)\Sigma_W\le\pi(2a+b)(a+2b)/W^2$, so
$\lvert\mathrm{Re}\,\beta\rvert\le2\theta\sqrt\pi\sqrt{(2a+b)(a+2b)}\le3\sqrt\pi\,\theta(a+b)=3\sqrt\pi\,\theta m+\frac{3}{2\sqrt\pi}\Lambda$ (AM–GM).
Using $\Lambda\le\kappa m$, $\theta=\sqrt\kappa$, $\Lambda/(2\pi\theta)\le\frac{\sqrt\kappa}{2\pi}m$:
$$\log\frac{\sup_I\lvert P\rvert}{\sup_{I\setminus E}\lvert P\rvert}\le m\Bigl[\Bigl(1+\frac{\sqrt\kappa}{2\pi}\Bigr)L(x)+(3\sqrt\pi+1)\sqrt\kappa+\Bigl(\frac3{2\sqrt\pi}+\frac1\pi\Bigr)\kappa\Bigr],$$
and $3\sqrt\pi+1=6.31736\ldots<6.32$, $\frac3{2\sqrt\pi}+\frac1\pi=1.16459\ldots<1.17$ (interval-certified in `a1_certify.py`). This is exactly the
claimed explicit bound.

**Limit.** $\kappa\mapsto M_n(x;\kappa)$ is nondecreasing, hence so is $\ell(\kappa):=\limsup_n\frac1m\log M_n(x;\kappa)$, and
$L(x)\le\ell(\kappa)\le(1+\frac{\sqrt\kappa}{2\pi})L(x)+6.32\sqrt\kappa+1.17\kappa$ for $\kappa\le\frac14$ (lower bound from
$\frac1m\log(\frac12\rho_x^m)\to L(x)$). So $\lim_{\kappa\to0}\ell(\kappa)=L(x)$. **VALID.**

(Remark: this is Theorem A′ of the paper with Chebyshev's inequality on an interval replaced by the measurable-set Remez inequality;
because the Remez step is applied to $Q$ on all of $I$, no splitting of the window zeros is needed here, unlike the interval proof.)

---------------------------------------------------------------------------------------------------------------------------------

## 5. Claim A3 — complete proofs

**(a)** Let $P\in\mathcal E_n\setminus\{0\}$, $0<\lvert E\rvert<x_1$. By T5 (Erdélyi 2017, Thm 2.3), $\sup_I\lvert P\rvert\le\frac{\pi n}2\lVert P\rVert_{L^2(I)}$.
By the hypothesis with $F=E$, $\lVert P\rVert_{L^2(I)}\le e^{\varphi(\lvert E\rvert)n+\eta_n}\lVert P\rVert_{L^2(I\setminus E)}$, and
$\lVert P\rVert_{L^2(I\setminus E)}\le(1-\lvert E\rvert)^{1/2}\sup_{I\setminus E}\lvert P\rvert\le\sup_{I\setminus E}\lvert P\rvert$. Multiplying:
$\sup_{I\setminus E}\lvert P\rvert\ge e^{-\varphi(\lvert E\rvert)n-\eta_n-\log(\pi n/2)}\sup_I\lvert P\rvert$. ($P=0$ is trivial.) **VALID**, provided the
whole-interval inequality of Erdélyi 2017/Denisov 2016 is cited, not the interior Borwein–Erdélyi 2006 one. With Kós (2008) alone the
same proof gives $\log(2n)$ instead of $\log(\pi n/2)$; either is $o(n)$.

**(b)** First, $x_0\le1$ may be assumed: if $x_0>1$ the hypothesis fails (take $P(t)=1-e^{2\pi it}$, $n=2$, $E=(0,1]$, $\lvert E\rvert=1$: then
$\sup_{I\setminus E}\lvert P\rvert=\lvert P(0)\rvert=0$). Also the hypothesis forces $B(y)n+\epsilon_n\ge0$ for every $y\in(0,x_0)$ (take $P\equiv1$, any
$E$ with $\lvert E\rvert=y$), so $\mu:=e^{-B^*(2x)n-\epsilon_n}\le1$; if $B^*(2x)=\infty$, $\mu=0$ and there is nothing to prove.
Let $P\ne0$, $M=\sup_I\lvert P\rvert$, $\lvert F\rvert=x$, $0<2x<x_0$, and $0<\lambda<\mu$. The set $U_\lambda=\{t\in I:\lvert P(t)\rvert>\lambda M\}$ is relatively
open in $I$ and contains a maximum point (as $\lambda<1$), so $\lvert U_\lambda\rvert>0$. Suppose $\lvert U_\lambda\rvert\le2x$. Then $0<\lvert U_\lambda\rvert<x_0$
and the hypothesis with $E=U_\lambda$ gives $\sup_{I\setminus U_\lambda}\lvert P\rvert\ge e^{-B(\lvert U_\lambda\rvert)n-\epsilon_n}M\ge\mu M$ (since
$B(\lvert U_\lambda\rvert)\le B^*(2x)$), while $\lvert P\rvert\le\lambda M<\mu M$ on $I\setminus U_\lambda$ (nonempty, as $\lvert U_\lambda\rvert\le2x<1$): contradiction.
So $\lvert U_\lambda\rvert>2x$, $\lvert U_\lambda\setminus F\rvert>x$, and $\int_{I\setminus F}\lvert P\rvert^2\ge\lambda^2M^2x\ge\lambda^2x\int_I\lvert P\rvert^2$. Letting
$\lambda\uparrow\mu$ gives $\int_{I\setminus F}\lvert P\rvert^2\ge x\,e^{-2B^*(2x)n-2\epsilon_n}\int_I\lvert P\rvert^2$. **VALID.**

---------------------------------------------------------------------------------------------------------------------------------

## 6. Numerical sanity checks (evidence only; none of this is used in the proofs)

All scripts are in `code_blindA/` (each < 10 kB).

* `a1_certify.py` — the only computation the proofs rely on: 120-bit interval enclosure of $\Psi(\frac12)/\frac12\in[5.9370115786,
  5.9370115787]$ (A1, Step 7) and of $3\sqrt\pi+1\in[6.31736,6.31737]$, $\frac3{2\sqrt\pi}+\frac1\pi\in[1.16459,1.16460]$ (A2).
* `a1_constant.py` — per-$u$ optimisation of $(\sigma,\omega)$ in (3.2): $C(u)=5.3514$ ($u=10^{-6}$), $5.3898$ ($0.1$), $5.5807$ ($0.3$),
  $5.9368$ ($0.5$). So the method's best constant is $\approx5.94$; the claimed $7.2$ is not sharp for this route.
* `a12_numeric.py` — for fixed frequency sets (equally spaced with $n=6$; random, cluster+far, two clusters with $n=8,12$; spreads
  $\Lambda/m\in\{0.05,0.25,1,3,10\}$) and $E$ an end interval $(1-x,1]$ or a central interval, a convex program (CLARABEL) maximises
  $\mathrm{Re}\,P(t_1)$ subject to $\lvert P\rvert\le1$ on a grid of $I\setminus E$; the optimiser is re-evaluated on a $40\times$ finer grid, so each ratio
  is a genuine lower bound for $M_n(x;\Lambda/m)$. In all 56 cases $\frac1m\log(\text{ratio})$ is below both the A1 bound $5.9371u$ and
  (when $\Lambda\le m/4$) the A2 bound; for end intervals it lies between about $0.2\,L(x)$ and $0.95\,L(x)$, and for central holes
  it is $<0.05$. The polynomial-like
  case reproduces the A2 lower bound: $n=6$, $x=0.1$, $\Lambda/m=0.05$ gives rate $0.5163$ vs $\frac15\log T_5(\frac{11}9)=0.5165$
  (slightly below, consistent with Theorem B of the paper). Caveats: equally spaced frequencies with step $h>2\pi/(1-x)$ are periodic
  with period $<1-x$, so their ratio is exactly $1$ (seen for $\Lambda/m=10$); very tight clusters with $n\ge10$ are ill-conditioned in
  double precision and only give weak lower bounds. The check is weak because the bound is far from tight; it detects no violation.
* `a3_nikolskii.py` — 60-digit computation of the Christoffel function $K(t,t)$ of $\mathrm{span}\{e^{i\lambda_jt}\}$ in $L^2[0,1]$:
  over 75 random frequency sets ($n\le8$, spreads $0.01$–$100$) $\max_tK(t,t)/n^2\le1.0000$, and Nelder–Mead maximisation of
  $K(0,0)/n^2$ over the gaps ($n=2,\dots,5$) converges to $1$ (the polynomial limit). So the constant $\pi n/2$ of T5 has ample room
  (the data are consistent with Erdélyi's conjecture that $n$ suffices).

## 7. Comparison with the written proof

Not possible under my instructions (I did not read `constructor_A.md`). Points worth comparing: (1) whether A1's proof centres the
factorisation at the maximum point and applies Remez on a short window (my route), and where it loses the difference between
$5.94$ and $7.2$; (2) whether A3(a) cites the whole-interval Erdélyi/Denisov inequality or the interior Borwein–Erdélyi one; (3) the
use of T2 with $n-1$ (not the number of active frequencies minus one) so that $u$ is not changed by a reduction.
