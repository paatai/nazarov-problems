# Blind reconstruction F — reflectionless-products (N060), sixth pass, **level 1**

Role: blind reconstructor (sixth pass). Input: `blind_statements_F.md` (R1–R3, level 1). Not read: `constructor_F.md`, `code_F/`,
`audit_hostile_F.md`, any sixth-pass audit. Read: `ROLES.md`, `NOTE.md`, `AUDIT.md` up to and including "Coordinator's verdict, fifth pass"
and its correction (one accidental exposure of eight later lines is disclosed in §8), `paper/reflectionless-products/main.tex` (version 5;
only results listed as usable in the statements file are used as black boxes, each within its exact hypotheses), and the header of
`blind_reconstruction_E.md` (for the format only). Code: `code_blind_F/` (evidence only; no proof step uses it).

## Summary

| item | verdict | remark |
|---|---|---|
| R1 every atom is an isolated point of $\operatorname{supp}\nu$ | **proved** | no lower mass bound, no condition on $\bar A$, no absolute continuity; quantitative form (3.1) |
| R2(a) no interior atom; Lemma AC on every open $J\subset\operatorname{supp}\nu$ | **proved** | R1 + Theorem AC |
| R2(b) $\operatorname{supp}\nu=\mathbb R\Rightarrow\nu=b\,m_1$ | **proved** | R2(a) + Proposition M (or R2(a) + Corollary M$'$) |
| R2(c) $\operatorname{supp}\nu=[0,\infty)\Rightarrow\nu=b\,t_+^{\beta/2}dt$ | **proved** | R1 + Theorem V$'$ |
| R2(d) every bounded gap has an isolated endpoint (an atom) | **proved** | R1 + Theorem T(iii) |
| R3 gap bound next to an atom | **proved** | $g_0=\frac18$, $K=8^\beta3^{1-\beta}/(1-\beta)$, $C_1=\lvert c\rvert+C_F$ with $C_F$ from (1.1) |

No extra hypothesis is needed. No statement was found false, and there is no discrepancy with the statements (minor remarks in §6.3).

**Mechanism.** Let $0$ be an atom of weight $w$ and cut the line at a point $r>0$, with "window" $\Omega=(0,r]$. Integrate the identity
$W_\nu=c$ over $\Omega$ against $\nu$. The interaction of $\Omega$ with itself integrates to zero, because $k$ is odd and (H1) lets us use
Fubini. The atom pushes every point of $\Omega$ to the right with force at least $wr^{-\beta}$, and the mass on $[-\frac12,0)$ also pushes
to the right. The far field is bounded. So the mass on $(r,\frac12]$ must pull $\Omega$ back to the left with average force at least
$wr^{-\beta}-C_1$ per unit mass of $\Omega$ (this is the paper's inequality (THone)). The new step is that every point of $\Omega$ lies to
the left of the cut point. The pull at $q\in\Omega$ is therefore at most the one-sided potential at the cut point,
$\Psi(r)=\int_{(r,1/2]}(\tau-r)^{-\beta}d\nu$. The window mass then cancels: $\Psi(r)\ge wr^{-\beta}-C_1$ at **every** cut point $r$
with $\nu((0,r])>0$. Since $\beta<1$, the function $(\tau-r)^{-\beta}$ is integrable in $r$, so the average of $\Psi$ over $r\in(a,2a)$ is
$O(a^{-\beta}\nu((a,4a]))+o(a^{-\beta})$. This cannot stay above $wa^{-\beta}2^{-\beta}$ as $a\to0$ when mass accumulates at $0$.

---------------------------------------------------------------------------------------------------------------

## 0. Conventions and the results of the paper that are used

Throughout, $\beta\in(0,1)$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$, and $\nu$ is a positive Radon measure on $\mathbb R$ with
restricted growth (RG) $\int(1+|t|)^{-1-\beta}d\nu<\infty$ and (H1). $A$ is the set of atoms. A point $t$ is *admissible* if
$\int_{|\tau-t|<1}|k(t-\tau)|\,d\nu(\tau)<\infty$.

* **(F)** (paper §`subsec:field`, first paragraph). At every admissible $t$ the integral
  $W_\nu(t)=\int[k(t-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}]\,d\nu(\tau)$ converges absolutely. Consequently it may be split into integrals
  over any Borel partition of $\mathbb R$, each converging absolutely.
* **(PC)** (Lemma `lem:pointwise`). Assume (H1). Then $\nu$-a.e. point is admissible, $W_\nu\in L^1_{\rm loc}(\nu)$, and $\nu$ is
  $k$-reflectionless iff $W_\nu$ is $\nu$-a.e. constant. For $\nu\ne0$ reflectionless the constant $c$ is unique (the value of the field on
  the support).
* **(INV)** (Remark `rem:dilation`, Remark `rem:K`(a)). For $p\in\mathbb R$ the translate $\nu_p(E)=\nu(E+p)$ and the reflection
  $\check\nu(E)=\nu(-E)$ are $k$-reflectionless if $\nu$ is. Both satisfy (RG) and (H1), by elementary arguments:
  $1+|t+p|\le(1+|p|)(1+|t|)$; the maps $t\mapsto t-p$ and $t\mapsto-t$ send bounded intervals onto bounded intervals and preserve
  $|k(t-\tau)|$. Atoms, weights and supports are transported: $\nu_p(\{x-p\})=\nu(\{x\})$ and $\operatorname{supp}\nu_p=\operatorname{supp}\nu-p$;
  $\check\nu(\{-x\})=\nu(\{x\})$ and $\operatorname{supp}\check\nu=-\operatorname{supp}\nu$.
* **(T)** (Theorem `thm:T`(iii)). Let $\nu\ne0$ be $k$-reflectionless with (H1). If $(a,b)$ is a bounded component of
  $\mathbb R\setminus\operatorname{supp}\nu$, then $\nu(\{a\})>0$ or $\nu(\{b\})>0$.
* **(AC)** (Theorem `thm:AC`; standing assumptions of §`subsec:fifthresults`: $\nu$ is $k$-reflectionless with (H1), and $c$ is the value of
  the field on the support). If $J\subset\operatorname{supp}\nu$ is an open interval that contains no atom, then $W_\nu=c$ Lebesgue-a.e. on
  $J$, $\nu$ is $\sigma$-harmonic on $J$, and $\nu|_J=\rho\,dt$ with $\rho$ continuous and positive on $J$.
* **(M)** (Proposition `prop:M`). Assume (RG). Then $W_\nu$ is Lebesgue-a.e. constant on $\mathbb R$ iff $\nu=b\,m_1$ for some $b\ge0$.
* **(M$'$)** (Corollary `cor:Mp`; same standing assumptions). If $\operatorname{supp}\nu=\mathbb R$ and $\bar A$ is Lebesgue-null, then
  $\nu=b\,m_1$ with $b>0$.
* **(V$'$)** (Theorem `thm:Vp`; same standing assumptions). If $\operatorname{supp}\nu=[0,\infty)$ and no atom lies in $(0,\infty)$, then
  $\nu=b\,t_+^{\beta/2}dt$ with $b>0$.

**Notation at an atom.** Let $0$ be an atom, $w=\nu(\{0\})>0$. For $0<r\le\frac14$ and $q\in(0,r]$ put
$$
m(r)=\nu((0,r]),\qquad R_r(q)=\int_{(r,1/2]}(\tau-q)^{-\beta}\,d\nu(\tau),\qquad \Psi(r)=R_r(r)=\int_{(r,1/2]}(\tau-r)^{-\beta}\,d\nu(\tau),
$$
with values in $[0,\infty]$, and
$$
C_F=(4^\beta+1)\,\nu(\{\tfrac12<|\tau|\le2\})+\beta\,2^{\beta-1}\int_{\{|\tau|>2\}}|\tau|^{-1-\beta}\,d\nu(\tau).\tag{1.1}
$$
$C_F<\infty$ by local finiteness and (RG): for $|\tau|>2$, $|\tau|^{-1-\beta}\le(3/2)^{1+\beta}(1+|\tau|)^{-1-\beta}$. $C_F$ depends only on
$\beta$ and on $\nu$ outside $[-\frac12,\frac12]$. $R_r$ and $\Psi$ are Borel functions, by Tonelli's theorem applied to nonnegative Borel
integrands on $\{\tau>r\ge q\}$.

## 1. The window inequality

**Lemma 1.** Let $\nu\ne0$ be $k$-reflectionless with (H1), let $c$ be the value of its field on the support, let $0$ be an atom of weight
$w$, and put $C_1^\circ=c+C_F$. Let $0<r\le\frac14$ and $\Omega=(0,r]$.

(a) $\displaystyle\int_\Omega R_r\,d\nu\ \ge\ \bigl(w\,r^{-\beta}-C_1^\circ\bigr)\,m(r)$ (the left side may be $+\infty$).

(b) If $m(r)>0$, then $\Psi(r)\ge w\,r^{-\beta}-C_1^\circ$.

*Proof.* **Step 1: the far field.** For $q\in[0,\frac14]$ let
$F(q)=\int_{\{|\tau|>1/2\}}[k(q-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}]\,d\nu(\tau)$.

* If $\frac12<|\tau|\le2$, then $|q-\tau|\ge|\tau|-q\ge\frac14$, so $|k(q-\tau)|\le4^\beta$; also $|k(-\tau)\mathbf 1_{\{|\tau|>1\}}|\le1$.
* If $|\tau|>2$, then $q-\tau$ and $-\tau$ have the same sign. Every $\xi$ between them satisfies $|\xi|\ge|\tau|-q\ge|\tau|/2$, and
  $|k'(\xi)|=\beta|\xi|^{-1-\beta}$. By the mean value theorem,
  $|k(q-\tau)-k(-\tau)|\le q\beta(|\tau|/2)^{-1-\beta}\le\beta2^{\beta-1}|\tau|^{-1-\beta}$, using $q\le\frac14$.

Hence the integral converges absolutely and $|F(q)|\le C_F$ on $[0,\frac14]$.

**Step 2: the decomposition.** By (PC) there is a $\nu$-null set $N$ such that every $q\in\Omega\setminus N$ is admissible and
$W_\nu(q)=c$. Fix such a $q$. By (F), split $W_\nu(q)$ over the partition
$\{0\},\ [-\frac12,0),\ \Omega,\ (r,\frac12],\ \{|\tau|>\frac12\}$ of $\mathbb R$; every piece converges absolutely. On the first four
pieces $\mathbf 1_{\{|\tau|>1\}}=0$. Since $q>0$ we have $k(q-0)=q^{-\beta}$, $k(q-\tau)=(q-\tau)^{-\beta}$ for $\tau<0$, and
$k(q-\tau)=-(\tau-q)^{-\beta}$ for $\tau>r\ge q$. Thus
$$
c=W_\nu(q)=w\,q^{-\beta}+L(q)+S(q)-R_r(q)+F(q),\tag{1.2}
$$
where $L(q)=\int_{[-1/2,0)}(q-\tau)^{-\beta}d\nu(\tau)\in[0,\infty)$ and $S(q)=\int_\Omega k(q-\tau)\,d\nu(\tau)$. In $S(q)$, the point
$\tau=q$, if it is an atom, contributes $k(0)\nu(\{q\})=0$. All terms in (1.2) are finite at this $q$.

**Step 3: integration over the window; antisymmetry and the diagonal.** By (H1) with $I=[-1,1]\supset\Omega$,
$\iint_{\Omega\times\Omega}|k(q-\tau)|\,d\nu(q)\,d\nu(\tau)<\infty$. By Fubini's theorem $S\in L^1(\Omega,\nu)$ and
$\int_\Omega S\,d\nu=\iint_{\Omega\times\Omega}k(q-\tau)\,d\nu(\tau)\,d\nu(q)$. The swap $(q,\tau)\mapsto(\tau,q)$ preserves
$\nu\otimes\nu|_{\Omega\times\Omega}$, and $k(\tau-q)=-k(q-\tau)$ everywhere, including on the diagonal where both vanish because $k(0)=0$.
The diagonal may carry positive $\nu\otimes\nu$-mass if $\Omega$ contains atoms; it contributes $0$ either way. So the absolutely convergent
double integral equals its own negative, and
$$
\int_\Omega S\,d\nu=0.
$$
On $\Omega\setminus N$, (1.2) gives $R_r=w\,q^{-\beta}+L+(S+F-c)$ with $w\,q^{-\beta}+L\ge w\,r^{-\beta}$, because $q\le r$ and $L\ge0$. The
function $S+F-c$ is $\nu$-integrable on $\Omega$, since $|F|\le C_F$ and $\nu(\Omega)<\infty$. If $\int_\Omega R_r\,d\nu=\infty$, (a) holds.
Otherwise $R_r-(S+F-c)\ge w\,r^{-\beta}$ $\nu$-a.e. on $\Omega$ with both terms integrable, and integration gives
$$
\int_\Omega R_r\,d\nu\ \ge\ w\,r^{-\beta}m(r)+0+\int_\Omega F\,d\nu-c\,m(r)\ \ge\ \bigl(w\,r^{-\beta}-C_F-c\bigr)m(r).
$$
This is (a).

**Step 4: the cut point.** For $q\in\Omega$ and $\tau\in(r,\frac12]$ we have $\tau-q\ge\tau-r>0$, hence $(\tau-q)^{-\beta}\le(\tau-r)^{-\beta}$
and $R_r(q)\le\Psi(r)$. So $\int_\Omega R_r\,d\nu\le m(r)\Psi(r)$, and with (a), $m(r)\Psi(r)\ge(w\,r^{-\beta}-C_1^\circ)m(r)$. If
$\Psi(r)=\infty$ there is nothing to prove; otherwise divide by $m(r)\in(0,\infty)$. $\square$

Part (a) is the inequality (THone) of the paper's Proposition `prop:TH` (with $c+C_F\le|c|+C_F$). Part (b) is the step that the proof of
Proposition `prop:TH` does not take; see §6.2.

## 2. Averaging the one-sided potential over the cut point

**Lemma 2.** For $0<a\le\frac18$,
$$
\int_a^{2a}\Psi(r)\,dr\ \le\ \frac{(3a)^{1-\beta}}{1-\beta}\,\nu((a,4a])+2^\beta a\int_{(4a,1/2]}\tau^{-\beta}\,d\nu(\tau).
$$

*Proof.* The integrand $(r,\tau)\mapsto\mathbf 1_{\{a<r<2a,\ r<\tau\le1/2\}}(\tau-r)^{-\beta}$ is nonnegative and Borel. By Tonelli,
$\int_a^{2a}\Psi\,dr=\int_{(a,1/2]}J(\tau)\,d\nu(\tau)$ with $J(\tau)=\int_a^{\min(\tau,2a)}(\tau-r)^{-\beta}dr$.

* If $a<\tau\le4a$: $J(\tau)\le\int_a^\tau(\tau-r)^{-\beta}dr=(\tau-a)^{1-\beta}/(1-\beta)\le(3a)^{1-\beta}/(1-\beta)$. Here $\beta<1$ is
  used.
* If $4a<\tau\le\frac12$: for $r<2a$ we have $\tau-r>\tau-2a>\tau/2$, so $J(\tau)\le a(\tau/2)^{-\beta}$.

Points $\tau\le a$, including a possible atom at $a$, do not contribute. $\square$

## 3. The isolation inequality and the proof of R1

**Proposition 3.** Let $\nu$ be $k$-reflectionless with (H1), let $0$ be an atom of weight $w$, and let $C_1^\circ=c+C_F$. Let
$a\in(0,\frac18]$ be such that $\nu((0,r])>0$ for every $r\in(a,2a)$. Then
$$
w\ \le\ \frac{2^\beta3^{1-\beta}}{1-\beta}\,\nu((a,4a])+4^\beta\int_{(4a,1/2]}\Bigl(\frac a\tau\Bigr)^\beta d\nu(\tau)+2^\beta C_1^\circ\,a^\beta.\tag{3.1}
$$

*Proof.* Since $2a\le\frac14$, Lemma 1(b) gives $\Psi(r)\ge w\,r^{-\beta}-C_1^\circ$ for every $r\in(a,2a)$. Both sides are Borel in $r$.
Integrating, and using $r^{-\beta}\ge(2a)^{-\beta}$,
$$
w\,a(2a)^{-\beta}-C_1^\circ a\le\int_a^{2a}\Psi(r)\,dr.
$$
Bound the right side by Lemma 2 and multiply by $2^\beta a^{\beta-1}>0$. $\square$

**Proof of R1.** Let $p$ be an atom. By (INV) we may translate and assume $p=0$, with $w=\nu(\{0\})>0$; in particular $\nu\ne0$ and $c$ is
defined. Suppose that $\nu((-\varepsilon,\varepsilon)\setminus\{0\})>0$ for every $\varepsilon>0$. Then $\nu((0,\varepsilon))>0$ for every
$\varepsilon>0$, or $\nu((-\varepsilon,0))>0$ for every $\varepsilon>0$; otherwise the smaller of two failing radii would contradict the
assumption. In the second case replace $\nu$ by $\check\nu$: by (INV) it is $k$-reflectionless with (H1), $0$ is an atom of the same weight,
and $\check\nu((0,\varepsilon))=\nu((-\varepsilon,0))$. So we may assume $\nu((0,r])>0$ for all $r>0$. Proposition 3 then applies to every
$a\in(0,\frac18]$. Let $a\downarrow0$ in (3.1):

* $\nu((a,4a])\le\nu((0,4a])\to0$, because the sets $(0,4a]$ decrease to $\emptyset$ and $\nu((0,\frac12])<\infty$.
* Let $f_a(\tau)=(a/\tau)^\beta\mathbf 1_{(4a,1/2]}(\tau)$. Then $0\le f_a\le4^{-\beta}$, and $f_a(\tau)\to0$ for every $\tau$ (it is $0$ for
  $\tau\notin(0,\frac12]$). Dominated convergence for the finite measure $\nu|_{(0,1/2]}$ gives $\int f_a\,d\nu\to0$.
* $2^\beta C_1^\circ a^\beta\to0$, whatever the sign of $C_1^\circ$.

So the right side of (3.1) tends to $0$, contradicting $w>0$. Hence there is $\varepsilon>0$ with
$\nu((p-\varepsilon,p+\varepsilon)\setminus\{p\})=0$. Then $(p-\varepsilon,p)$ and $(p,p+\varepsilon)$ are open $\nu$-null sets and do not
meet $\operatorname{supp}\nu$, while $p\in\operatorname{supp}\nu$; that is, $p$ is an isolated point of $\operatorname{supp}\nu$. $\square$

*Quantitative form.* The same argument gives an explicit isolation radius. Let $\varepsilon(a)$ be the right side of (3.1) with
$\nu((a,4a])$ replaced by $\nu((0,4a])$, and suppose $\varepsilon(a')<w$ for all $a'\in(0,a_0]$, where $a_0\le\frac18$. Then
$\nu((0,a_0))=0$. Indeed, otherwise pick $a<a_0$ with $\nu((0,a])>0$; then $\nu((0,r])>0$ for $r\in(a,2a)$, and (3.1) gives
$w\le\varepsilon(a)<w$.

## 4. Proof of R2

Let $\nu\ne0$ be $k$-reflectionless with (H1).

**(a)** Let $p\in A$. By R1 some punctured neighbourhood of $p$ is disjoint from $\operatorname{supp}\nu$, so no neighbourhood of $p$ is
contained in $\operatorname{supp}\nu$, and $p\notin\operatorname{int}\operatorname{supp}\nu$. If $J\subset\operatorname{supp}\nu$ is an open
interval, then $J\subset\operatorname{int}\operatorname{supp}\nu$, so $J$ contains no atom. Theorem AC applies exactly as stated: $W_\nu=c$
Lebesgue-a.e. on $J$, $\nu$ is $\sigma$-harmonic on $J$, and $\nu|_J=\rho\,dt$ with $\rho$ continuous and positive on $J$. $\square$

**(b)** Let $\operatorname{supp}\nu=\mathbb R$. By (a), applied to $J_n=(-n,n)$, $W_\nu=c$ Lebesgue-a.e. on each $J_n$, hence on
$\mathbb R$. By (RG) and Proposition M, $\nu=b\,m_1$ with $b\ge0$, and $b>0$ since $\nu\ne0$. Alternatively, by (a) $A=\emptyset$, so
$\bar A=\emptyset$ is Lebesgue-null and Corollary M$'$ applies. $\square$

**(c)** Let $\operatorname{supp}\nu=[0,\infty)$. An atom $p$ would lie in $[0,\infty)$ and, by R1, be an isolated point of $[0,\infty)$,
which has no isolated points. So $A=\emptyset$; in particular no atom lies in $(0,\infty)$, and Theorem V$'$ gives $\nu=b\,t_+^{\beta/2}dt$
with $b>0$. $\square$

**(d)** Let $(a,b)$ be a bounded component of $\mathbb R\setminus\operatorname{supp}\nu$. By Theorem T(iii), $\nu(\{a\})>0$ or
$\nu(\{b\})>0$, and by R1 that endpoint is an isolated point of $\operatorname{supp}\nu$. $\square$

The other endpoint need not be an atom: in the measure of Theorem `thm:J`, translated and dilated, there is an atom at $0$, a gap $(0,g)$,
and $g$ is not an atom (see §7).

## 5. Proof of R3

**Theorem (R3).** Let $\nu$ be $k$-reflectionless with (H1), let $0$ be an atom of weight $w$, and let $(0,g)$ be a component of
$\mathbb R\setminus\operatorname{supp}\nu$ with $0<g\le g_0:=\frac18$. Then
$$
w\le\frac{2^\beta3^{1-\beta}}{1-\beta}\,\nu((g,4g])+4^\beta\int_{(4g,1/2]}\Bigl(\frac g\tau\Bigr)^\beta d\nu(\tau)+2^\beta(c+C_F)\,g^\beta\tag{5.1}
$$
$$
\le K\Bigl(\int_{(g,1/2]}\min\{1,(g/\tau)^\beta\}\,d\nu(\tau)+C_1\,g^\beta\Bigr),\qquad K=\frac{8^\beta3^{1-\beta}}{1-\beta},\quad C_1=|c|+C_F.\tag{5.2}
$$
$K$ depends only on $\beta$; $C_1$ depends only on $c$ and on $\nu$ outside $[-\frac12,\frac12]$ (and on $\beta$).

*Proof.* Let $r\in(g,2g)$ and $\delta=\min(r-g,g)>0$. Since $g\in\operatorname{supp}\nu$ (it is a boundary point of a component of the
complement of the closed set $\operatorname{supp}\nu$), $\nu((g-\delta,g+\delta))>0$. Since $(g-\delta,g)\subset(0,g)$ is $\nu$-null,
$\nu([g,g+\delta))>0$, and $[g,g+\delta)\subset(0,r]$. So $\nu((0,r])>0$ for every $r\in(g,2g)$, and Proposition 3 with $a=g\le\frac18$
gives (5.1).

For (5.2):

* On $(g,4g]$ we have $(g/\tau)^\beta\ge4^{-\beta}$, so $\nu((g,4g])\le4^\beta\int_{(g,4g]}(g/\tau)^\beta d\nu$.
* $2^\beta3^{1-\beta}/(1-\beta)\cdot4^\beta=K$.
* $4^\beta\le K$ and $2^\beta\le K$, because $3^{1-\beta}/(1-\beta)>1$.
* $c+C_F\le|c|+C_F$.
* $\min\{1,(g/\tau)^\beta\}=(g/\tau)^\beta$ for $\tau>g$. $\square$

**Corollary 5.1 (explicit lower bound for the gap).** In the situation of R3, the atom $0$ is admissible. This is the admissibility of atoms
listed as usable; directly, with $I=(-1,1)$, $\nu(\{0\})\int_I|k(-\tau)|\,d\nu(\tau)\le\iint_{I\times I}|k(t-\tau)|\,d\nu(t)\,d\nu(\tau)<\infty$
by (H1). Hence $N_+:=\int_{(0,1/2]}\tau^{-\beta}d\nu<\infty$,
and $\int_{(g,1/2]}(g/\tau)^\beta d\nu\le g^\beta N_+$. So (5.2) gives $w\le K(N_++C_1)g^\beta$, that is,
$g\ge\bigl(w/(K(N_++C_1))\bigr)^{1/\beta}$ whenever $g\le\frac18$. The exponent $1/\beta>1$ agrees with the heuristic for chains of atoms:
relative gaps of order $(w_j/w)^{1/\beta}$.

## 6. Remarks

**6.1 Where the hypotheses enter.**

* (RG) is used for the definition of $W_\nu$ (F) and for $|F|\le C_F$ (Step 1).
* (H1) is used twice:
  * through (PC), so that $\nu$-a.e. $q\in\Omega$ is admissible with $W_\nu(q)=c$. Atoms of $\Omega$ are included automatically, since a
    $\nu$-null exceptional set contains no atom.
  * for the absolute integrability of $k(q-\tau)$ on $\Omega\times\Omega$, which is what makes Fubini and the antisymmetry
    $\int_\Omega S\,d\nu=0$ legitimate, the diagonal included.
* Lemma 1 does not use the admissibility of the atom $0$, or the value $W_\nu(0)$. The atom enters only through the term $w\,q^{-\beta}$ at
  points $q\neq0$. Admissibility of the atom is used only in Corollary 5.1.
* Not used anywhere: a lower mass bound, any condition on $\bar A$, absolute continuity, finiteness or local finiteness of $A$, Theorem R,
  Theorem X$'$.

**6.2 Comparison with Proposition `prop:TH` (one-pass) of the paper.** Its inequality (THone) is Lemma 1(a). It then averages (THone) over
$r\in[s,2s]$ while keeping the pair structure, so the window mass appears on both sides and the result is $m(s)\le\varepsilon(s)m(2s)$. That
inequality is compatible with super-thin mass next to the atom, so it does not exclude accumulation. The missing step is Lemma 1(b): every
point of the window lies to the left of the cut point, so $R_r(q)\le R_r(r)=\Psi(r)$, and the window mass cancels. Combined with Lemma 2
(local Lebesgue integrability of $(\tau-r)^{-\beta}$ in $r$, i.e. $\beta<1$), this gives a contradiction independent of the mass.

By R1, the hypothesis of Proposition `prop:TH` (and of Corollary `cor:AC1`) is never satisfied. Theorem R(c) and the second sentence of
Corollary M$'$ concern a situation that does not occur. The hypothesis "no atom of $\nu$ lies in the interior of $\operatorname{supp}\nu$",
under which the fifth version states Theorem V$'$ and Theorem X$'$, always holds under (H1), by R2(a). Theorem X$'$ itself remains one-pass;
it is not part of this reconstruction.

**6.3 On the statements.**

* In R3, $\min\{1,(g/\tau)^\beta\}$ equals $(g/\tau)^\beta$ on the range of integration $(g,\frac12]$; harmless.
* R3 holds with $g_0=\frac18$, and in the sharper form (5.1). Only $\nu$ on $(g,\frac12]$ and outside $[-\frac12,\frac12]$ enters; a
  possible atom at $g$ and the mass on $[-\frac12,0)$ do not.
* In R2(a) the Lebesgue-a.e. constant value of $W_\nu$ on $J$ is $c$.
* In R2(c), $b>0$.
* R3, like R2, tacitly assumes that $\nu$ is $k$-reflectionless with (H1); this is how I read it.

**6.4 Not addressed (not asked).**

* Whether the singular continuous part of $\nu$ vanishes in general. By Theorem R(b) it is carried by $\bar A$; being non-atomic, it is
  carried by $\bar A\setminus A$.
* Any growth statement.

## 7. Numerical evidence (`code_blind_F/`, evidence only)

Both scripts use `mpmath`, run single-threaded, and finish in under 90 s and under 1 s respectively.

1. **`check_window_thmJ.py`** (output: `check_window_thmJ_output.txt`). Measure: Theorem J, translated and dilated:
   $\nu=\delta_0+\rho\,dt$, $\rho(t)=(c_b/g)(t/g-1)_+^{\beta/2}(g/t+C)$, $C=(2-\beta)/(2\beta)$. The atom $0$ has weight $1$ and a gap
   $(0,g)$. Parameters: $\beta\in\{0.3,0.5,0.8\}$, $g\in\{\frac18,\frac1{16}\}$. Results:
   * $|W_\nu(q)-c|$ at four support points is at most $8\cdot10^{-3}$ for $\beta=0.3$, $2\cdot10^{-3}$ for $\beta=0.8$ and $1.1\cdot10^{-4}$ for
     $\beta=0.5$, limited by tail quadrature.
   * The window identity of Steps 2–3 ($L=0$ here) holds with relative error at most $1.6\cdot10^{-4}$ ($\beta=0.3$), $3.3\cdot10^{-7}$
     ($\beta=0.5$) and $3.1\cdot10^{-11}$ ($\beta=0.8$).
   * The bound $\Psi(r)\ge r^{-\beta}-(c+C_F)$ of Lemma 1(b), with $C_F=\sup_{[0,1/4]}|F|$, holds on a 20-point grid of $(g,\frac14]$ with
     minimal slack $1.20$, $3.49$, $1.82$, $6.16$, $3.88$, $13.3$.
   * The right side of (5.2) equals $36.0$, $68.9$, $46.0$, $82.6$, $93.6$, $151.9$, all $\ge w=1$.
2. **`check_window_lattice.py`** (output: `check_window_lattice_output.txt`). Measure: the reflectionless two-weight lattice
   $\nu=\sum_jw_j\delta_{jh}$, $h=0.03$, $w_j=a$ ($j$ even), $b$ ($j$ odd), with $(a,b)\in\{(1,0.3),(0.3,1)\}$, $c=0$. The far field is
   summed exactly with Hurwitz zeta differences; the default series accelerator was inaccurate for these $j^{-1-\beta}$ tails. Results:
   * The decomposition (1.2) vanishes at every atom of $(0,\frac14]$ to $10^{-19}$, i.e. rounding at 20 digits.
   * The window identity holds to 12 digits for $r=2.5h,\,3.5h,\,\frac14$. The windows $r=2.5h$ and $\frac14$ are symmetric under
     $a\leftrightarrow b$ and give equal sums; $r=3.5h$ is not, e.g. $23.162$ vs $30.342$ at $\beta=0.3$.
   * Lemma 1(b) holds on a 199-point grid of $(h,\frac14]$ with minimal slack $\ge21.9$.
   * (5.2) holds, with right side $57$–$115$ against $w\le1$.

## 8. Access disclosure

While searching `AUDIT.md` for the end of the permitted part, the search output displayed eight lines (196–203) of the sixth-pass section,
the coordinator's summary of constructor F. This happened after Lemma 1, Lemma 2 and the arguments of §3 and §5 had been derived. Afterwards
I read `AUDIT.md` only up to line 195. Those lines indicate that the constructor's proof of the isolation theorem also integrates
$W_\nu=c$ over a window next to the atom, that there is a quantitative gap remark and a numerical check (on the configuration of a
"Theorem C"), and that a "missing lemma"
asserting $\nu(A')=0$ (proved there for countable $A'$) is open. No proof step of this report was taken from them, and none of my proofs
needs such a lemma. No other restricted file was opened. No git write command was run.

## 9. Verdict (level 1)

* **R1: proved** (Lemma 1, Lemma 2, Proposition 3), under exactly the stated hypotheses.
* **R2 (a)–(d): proved**, from R1 and the verified Theorems AC, T(iii), V$'$ and Proposition M (or Corollary M$'$).
* **R3: proved**, with $g_0=\frac18$, $K=8^\beta3^{1-\beta}/(1-\beta)$, $C_1=|c|+C_F$, and in the sharper form (5.1).
* No extra hypothesis, no counterexample, nothing left unreconstructed.
