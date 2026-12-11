# Constructor O (fifteenth pass) — reflectionless-products (N060): (H1-loc) for non-periodic measures

Curated by Paata Ivanisvili

Fifteenth pass, 2026-12-11. Version 3 (final of this pass). Everything here is UNAUDITED (single pass).
Tags: **[proved]**, **[conditional on X]**, **[numerical]**, **[failed]**. Constants are not chased.
Citations: `paper/reflectionless-products/main.tex` (version 11) by label; "N.x" = `constructor_N.md` (fourteenth pass; verified
by two passes unless said otherwise, see the coordinator's fourteenth-pass verdict in `AUDIT.md`).

## 0. Summary

**Main result (Theorem O.7) [proved; single pass, unaudited; uses N.11a/N.11b, which are single-pass].** Let $\nu$ be $k$-reflectionless (not a single atom), $S=\operatorname{supp}\nu$. Then
(H1-loc) holds at every $x\in A'$ with $\inf S<x<\sup S$. With Proposition FE, $\iint_{K\times K}|t-\tau|^{-\beta}d\nu\,d\nu<\infty$ for every
compact $K$ avoiding $E_\nu=A'\cap\{\inf S,\sup S\}$ (Corollary O.8). So (H1) holds for every $k$-reflectionless $\nu$ whose support is
unbounded above and below (or whose extreme points are not in $A'$), and the only points where (H1-loc) remains open are
$x=\inf S$ and $x=\sup S$, when these are finite and lie in $A'$.
This covers the points of $A'$ charged on one side only that are endpoints of gaps of $S$, which the paper's reduction
(Corollary H1atoms) does not cover. No periodicity is used.

The proof has three steps, each new here:
* **O.2 [proved] (one side suffices).** Near $x\in A'\cap(\inf S,\sup S)$ the energy is finite iff $\sum_pw_p\min\{L(p),R(p)\}<\infty$,
  where $L(p),R(p)$ are the local pushes on the atom $p$ from the left and from the right. Reason: the force balance at atoms
  (Lemma O.1: $L(p)-R(p)=c-W^\Omega(p)$, bounded), and the bounded density of $\nu_{\rm na}$ (N.12).
* **O.4 [proved] (one-sided gaps suffice).** If every atom $p$ near $x$ has a $\nu$-null interval of length $\kappa w_p$ next to it on
  **one** side (the side may depend on $p$), then $\sum_pw_p\min\{L,R\}<\infty$: the atoms that face a given atom $q$ have pairwise
  disjoint empty intervals between themselves and $q$ (a packing argument).
* **O.6 [proved] (one-sided gap law for every $k$-reflectionless $\nu$).** In a good window, every atom $p$ of weight $w$ in
  $(a',b')$ has $\nu((p,p+\kappa_\beta w/C_*))=0$ or $\nu((p-\kappa_\beta w/C_*,p))=0$, where $\kappa_\beta=(1-\beta)^{1/\beta}$ and $C_*$ is the density
  bound of N.12. This is N.11 without (Base$_{\rm win}$): the merged block is kept as a **continuum** piece (a semi-discrete problem,
  Lemma O.5), whose density is $\le C_*$ by the run-stretching argument of N.12; the comparison of N.11 then needs no microscopic
  gap $\ell$.

So the localisation half of (Atom$_{\rm win}$) (N.11, Remark (3)) and (Base$_{\rm win}$) are **not needed** for (H1-loc); they remain
relevant for the two-sided gap law / PLG, which is not proved here.

Also: **O.1 [proved]** (atom identities in a window), **O.3 [proved]** (two-atom gap identity, the continuum discrete-Harnack
inequality). **Edge case:** at $x=\inf S\in A'$ (or $\sup S$), **O.9 [proved]**: the window equilibrium of a window reaching far
enough to the left does not touch the wall (linear confinement from $W_\nu(x)\ge c$, Theorem T$^*$); **O.10 [conditional on (E1′), (E2)]**:
(H1-loc) at $x$, if that equilibrium has a bounded density at its soft edge (E1′) and fine ground states have no stragglers (E2).
**Open:** (E1′), (E2); a two-sided gap law. **[failed]** routes are in §10.

---

## 1. Setting and cited results

$\nu$ is $k$-reflectionless, not a single atom, $S=\operatorname{supp}\nu$, $A$ the atoms, $A'=\bar A\setminus A$; $c$ is the constant of
Proposition WI. A good window is $\Omega=(a,b]$ with both endpoints of finite upper density (N.0). For $p\in(a,b)$:
$X_\Omega(p)=\iint_{y<p<x}(x-y)^{-\beta}d\nu(x)d\nu(y)$, $X^-_\Omega(p)=\iint_{y<p\le x}$, $X^+_\Omega(p)=\iint_{y\le p<x}$ (all over
$x,y\in\Omega$), $Z(p)=\int_{(a,p)}(W^\Omega-c)\,d\nu$, $Z(p+)=\int_{(a,p]}(W^\Omega-c)\,d\nu$.

Cited, with status:
* N.0 (good windows exist near any two points; $W^\Omega$ continuous and strictly decreasing on $[a,b]$) — verified (two passes).
* N.1′ (window straddle identity: $X_\Omega=Z$ a.e. on $(a,b)$; $X^-_\Omega\le Z$, $X^+_\Omega\le Z(\cdot+)$ everywhere) — verified.
* N.12 (if $\nu$ charges $(a,a'-\delta)$ and $(b'+\delta,b]$, then $\nu_{\rm na}\le C_*m_1$ on $(a',b')$) — verified.
* Theorem IP$^*$ (every atom is an isolated point of $S$) — verified (seventh pass).
* Field-difference formula (NOTE §2.1; paper §2): at admissible $p,q$,
  $W_\nu(p)-W_\nu(q)=\int_{\tau\notin\{p,q\}}[k(p-\tau)-k(q-\tau)]\,d\nu(\tau)+\nu(\{q\})k(p-q)-\nu(\{p\})k(q-p)$ — verified.
* Further citations (N.3, N.6′, N.11a, N.11b, N.12 Step 1, N.12a, Prop FE, Theorem T$^*$) with status: see the table in §11.

## 2. O.1: atom identities

**Lemma O.1 [proved].** Let $\Omega=(a,b]$ be a good window and $p\in(a,b)$ an atom of weight $w$. Put
$L(p)=\int_{(a,p)}(p-y)^{-\beta}d\nu(y)$ and $R(p)=\int_{(p,b]}(x-p)^{-\beta}d\nu(x)$. Then
(i) $X^-_\Omega(p)=Z(p)$ and $X^+_\Omega(p)=Z(p+)$;
(ii) $wL(p)=Z(p)-X_\Omega(p)$, $wR(p)=Z(p+)-X_\Omega(p)$; in particular $L(p),R(p)<\infty$ and $p$ is admissible;
(iii) $L(p)-R(p)=c-W^\Omega(p)$, equivalently $W_\nu(p)=c$.

*Proof.* By Theorem IP$^*$ there is $\varepsilon>0$ with $(p-\varepsilon,p+\varepsilon)\subset(a,b)$ and $\nu((p-\varepsilon,p))=\nu((p,p+\varepsilon))=0$.
Let $p'\in(p-\varepsilon,p)$. The sets $\{(x,y):y<p'<x\}$ and $\{(x,y):y<p\le x\}$ differ only by pairs with $y\in[p',p)$ or $x\in(p',p)$,
which are $\nu\otimes\nu$-null; so $X_\Omega(p')=X^-_\Omega(p)$. Likewise $Z(p')=Z(p)$. By N.1′, $X_\Omega(p')=Z(p')$ for a.e.
$p'\in(p-\varepsilon,p)$; choosing one such $p'$ gives $X^-_\Omega(p)=Z(p)$. For $p'\in(p,p+\varepsilon)$ the same argument gives
$X_\Omega(p')=X^+_\Omega(p)$ and $Z(p')=Z(p+)$, hence (i).
(ii) Splitting off $x=p$, $X^-_\Omega(p)=X_\Omega(p)+w\int_{(a,p)}(p-y)^{-\beta}d\nu(y)=X_\Omega(p)+wL(p)$; similarly
$X^+_\Omega(p)=X_\Omega(p)+wR(p)$. As $Z$ is bounded ($W^\Omega$ is bounded on $[a,b]$ and $\nu(\Omega)<\infty$), $L(p),R(p)<\infty$.
The $\nu$-mass outside $\Omega$ within distance $1$ of $p$ lies at distance $\ge\min(p-a,b-p)>0$, so $p$ is admissible.
(iii) By (i), (ii): $w(L(p)-R(p))=Z(p)-Z(p+)=-w(W^\Omega(p)-c)$. Finally, from the definitions of $W_\nu$ and $W^\Omega$
(eq:field, eq:WOmega; $k(0)=0$), $W_\nu(p)=W^\Omega(p)+\int_\Omega k(p-\tau)\,d\nu(\tau)=W^\Omega(p)+L(p)-R(p)$, absolutely convergent. $\square$

*Remarks.* (1) This re-proves Corollary atomsH1free(a) († in the paper) from verified results. (2) (ii) says: the strict straddle
function has a downward spike at every atom, of depth $wL(p)$ from the left and $wR(p)$ from the right, while $X_\Omega=Z$ a.e.
and $Z$ has jumps only at atoms, of size $w|W^\Omega(p)-c|$. The atom energy $\sum_pw_p(L(p)+R(p))$ is the sum of the spike depths;
linear identities of the type (2.1) of N.1′ do not see these spikes (they live on a Lebesgue-null set), which is why every
argument for (H1-loc) must use the non-linear (variational / order) structure.

## 3. O.2: (H1) near $x$ needs only one side of each atom

**Proposition O.2 [proved].** Let $x\in A'$ with $\inf S<x<\sup S$. There is $r_0>0$ such that for $0<r\le r_0$, with
$I=(x-r,x+r)$, $L_I(p)=\int_{(x-r,p)}(p-y)^{-\beta}d\nu(y)$, $R_I(p)=\int_{(p,x+r)}(y-p)^{-\beta}d\nu(y)$ and $I'=(x-r/2,x+r/2)$:
(a) $|L_I(p)-R_I(p)|\le C_I<\infty$ for every atom $p\in I'$;
(b) $E(I'):=\iint_{I'\times I',\,t\ne\tau}|t-\tau|^{-\beta}d\nu\,d\nu<\infty$ if $\sum_{p\in A\cap I'}w_p\min\{L_I(p),R_I(p)\}<\infty$; conversely,
$E(I)<\infty$ implies $\sum_{p\in A\cap I}w_p(L_I(p)+R_I(p))<\infty$.
Consequently, (H1-loc) holds at $x$ if and only if, for some $r>0$, $\sum_{p\in A\cap I'}w_p\min\{L_I(p),R_I(p)\}<\infty$; and it holds
if there are $r,K$ such that every atom $p\in I'$ has a side on which the push is at most $K$ (either $L_I(p)\le K$ or $R_I(p)\le K$).
The latter holds, e.g., if every atom $p\in I'$ satisfies $\nu((p,p+s))\le Ks$ for all $s\le r$, or $\nu((p-s,p))\le Ks$ for all $s\le r$
(one-sided linear growth, on a side that may depend on $p$).

*Proof.* Choose $\delta>0$ and $r_0>0$ with $\inf S<x-r_0-2\delta$ and $x+r_0+2\delta<\sup S$; there are support points $y_-<x-r_0-2\delta$ and
$y_+>x+r_0+2\delta$, so $\nu((y_--\eta,y_-+\eta))>0$ and $\nu((y_+-\eta,y_++\eta))>0$ for small $\eta$. By N.0(a) choose a good window
$\Omega=(a,b]$ with $a<y_--\eta$, $b>y_++\eta$. For $r\le r_0$ put $a'=x-r$, $b'=x+r$; then $\nu$ charges $(a,a'-\delta)$ and $(b'+\delta,b]$,
and N.12 gives $\nu_{\rm na}\le C_*m_1$ on $I$.
(a) For an atom $p\in I'$, Lemma O.1(iii) gives $|L(p)-R(p)|\le\sup_{[a,b]}|c-W^\Omega|=:C_\Omega<\infty$ (N.0(b)). Moreover
$0\le L(p)-L_I(p)=\int_{(a,x-r]}(p-y)^{-\beta}d\nu\le(r/2)^{-\beta}\nu(\Omega)$, and the same for $R$. So $C_I=C_\Omega+2(r/2)^{-\beta}\nu(\Omega)$ works.
(b) Write $\nu|_{I'}=\sum_{p\in A\cap I'}w_p\delta_p+\nu_{\rm na}|_{I'}$. The pairs with $t$ an atom contribute
$\sum_pw_p\int_{I'\setminus\{p\}}|p-\tau|^{-\beta}d\nu(\tau)\le\sum_pw_p(L_I(p)+R_I(p))$; the pairs with $t$ non-atomic and $\tau$ an atom
contribute the same amount by symmetry; the pairs with both non-atomic contribute at most $C_*^2\iint_{I'^2}|t-\tau|^{-\beta}dt\,d\tau<\infty$.
By (a), $L_I(p)+R_I(p)\le2\min\{L_I(p),R_I(p)\}+C_I$, and $\sum_pw_p\le\nu(I)<\infty$. This gives the first statement. Conversely, the
pairs with $t$ an atom of $I$ and $\tau\in I$ already give $\sum_{p\in A\cap I}w_p(L_I(p)+R_I(p))\le E(I)$.
For the "consequently": (H1-loc) at $x$ means $E((x-\rho,x+\rho))<\infty$ for some $\rho>0$; apply (b) with $r=2\rho\le r_0$ in one
direction, and with $I$ replaced by $(x-\rho,x+\rho)$ and $L_I\ge L_{I''}$ for the smaller interval in the other. Under one-sided linear
growth on the right, $R_I(p)\le\int_{(p,p+r)}(y-p)^{-\beta}d\nu\le\sum_{j\ge0}(2^{-j-1}r)^{-\beta}K2^{-j}r\le C_\beta Kr^{1-\beta}$. $\square$

*Remarks.* (1) The point of O.2 is the minimum: the energy is controlled by **one** side of each atom. Tight pairs of atoms are
allowed as long as each member has a free outer side: for consecutive atoms $p<p'$ at distance $g$, $w'g^{-\beta}\le R_I(p)\le L_I(p)+C_I$,
so the mutual push of a pair is bounded by the outer push of either member. (2) What O.2 does not give: atoms that are crowded on
**both** sides (both pushes large and nearly equal, by (a)). (H1-loc) fails at $x$ exactly when the crowded atoms near $x$ carry
$\sum w_p\min\{L_I,R_I\}=\infty$. (3) For $x=\inf S$ or $x=\sup S$ the atom part of the argument is unchanged, but N.12 does not give a
density bound for $\nu_{\rm na}$ near $x$; see §6.

## 4. O.3: the two-atom gap identity

**Lemma O.3 [proved].** Let $p<p'$ be atoms (weights $w,w'$) with $\nu((p,p'))=0$, $g=p'-p$. Then
$$(w+w')g^{-\beta}=\int_{(-\infty,p)}\bigl[(p-\tau)^{-\beta}-(p'-\tau)^{-\beta}\bigr]d\nu(\tau)+\int_{(p',\infty)}\bigl[(\tau-p')^{-\beta}-(\tau-p)^{-\beta}\bigr]d\nu(\tau),$$
both integrals converging absolutely with nonnegative integrands. Hence $g^{1+\beta}\ge(w+w')/\Sigma(p,p')$ with
$\Sigma(p,p')=\beta\int_{\mathbb R\setminus[p,p']}\operatorname{dist}(\tau,[p,p'])^{-1-\beta}d\nu(\tau)$ (if finite).

*Proof.* Choose a good window containing $[p,p']$ in its interior; by Lemma O.1, $p,p'$ are admissible and $W_\nu(p)=W_\nu(p')=c$. The
field-difference formula gives $0=\int_{\tau\notin\{p,p'\}}[k(p-\tau)-k(p'-\tau)]d\nu(\tau)+w'k(p-p')-wk(p'-p)$, and $w'k(p-p')-wk(p'-p)=-(w+w')g^{-\beta}$.
For $\tau<p$, $k(p-\tau)-k(p'-\tau)=(p-\tau)^{-\beta}-(p'-\tau)^{-\beta}\in(0,\beta g(p-\tau)^{-1-\beta}]$; for $\tau>p'$,
$k(p-\tau)-k(p'-\tau)=(\tau-p')^{-\beta}-(\tau-p)^{-\beta}\in(0,\beta g(\tau-p')^{-1-\beta}]$; there is no mass in $(p,p')$. Absolute convergence: near
$p$ and $p'$ by admissibility, at infinity the integrand is $O(g|\tau|^{-1-\beta})$, integrable by restricted growth. $\square$

(This is the continuum form of the discrete Harnack inequality of N §8(i). It is a *lower* bound for gaps in terms of the
surrounding mass at the scale of the gap; it is sharp for isolated pairs, and it shows that a pair can be tight only when strong
mass sits next to it, i.e. it localizes the problem but does not close it.)

## 5. O.4: one-sided empty intervals imply (H1-loc)

**Theorem O.4 [proved].** Let $x\in A'$ with $\inf S<x<\sup S$, and let $r_0$, $C_*$ be as in Proposition O.2 and its proof (so
$\nu_{\rm na}\le C_*m_1$ on $(x-r_0,x+r_0)$). Let $0<r\le r_0$, $I=(x-r,x+r)$, and suppose that for some $\kappa>0$ every atom $p\in I$ (weight
$w_p$) satisfies

$$\textbf{(OSG}_\kappa\textbf{)}\qquad \nu\bigl((p,p+\kappa w_p)\bigr)=0\quad\text{or}\quad\nu\bigl((p-\kappa w_p,p)\bigr)=0 .$$

Then $\sum_{p\in A\cap I}w_p\min\{L_I(p),R_I(p)\}\le\bigl(C_*\tfrac{(2r)^{1-\beta}}{1-\beta}+\tfrac{2(2r)^{1-\beta}}{\kappa(1-\beta)}\bigr)\nu(I)<\infty$, and hence
$E((x-r/2,x+r/2))<\infty$ (Proposition O.2(b)).

*Proof.* For each atom $p\in I$ fix a side $\sigma_p\in\{+,-\}$ for which (OSG$_\kappa$) holds, and let $E_p=(p,p+\kappa w_p)$ if $\sigma_p=+$,
$E_p=(p-\kappa w_p,p)$ if $\sigma_p=-$; so $\nu(E_p)=0$. As $E_p$ is open, $E_p\cap S=\emptyset$ (a point of $S$ in $E_p$ would have a
neighbourhood inside $E_p$ of positive measure). Say that $p$ *faces* an atom $q\ne p$ if $q>p$ and $\sigma_p=+$, or $q<p$ and $\sigma_p=-$.

*Step 1 (packing).* For every atom $q\in I$: $\sum_{p\in A\cap I,\ p\text{ faces }q}w_p|p-q|^{-\beta}\le\frac{2(2r)^{1-\beta}}{\kappa(1-\beta)}$.
Consider the atoms $p<q$ in $I$ with $\sigma_p=+$. Since $q\in S$ and $E_p\cap S=\emptyset$, $q\ge p+\kappa w_p$, so $E_p\subset(p,q)$. If $p<p'$ are two
such atoms, then $p'\in S$ gives $p'\ge p+\kappa w_p$, so $E_p\subset(p,p')$ and $E_{p'}\subset(p',q)$ are disjoint. For $u\in E_p$ we have
$0<q-u<q-p$, hence $\kappa w_p(q-p)^{-\beta}\le\int_{E_p}(q-u)^{-\beta}du$. All these $E_p$ lie in $(x-r,q)\subset(q-2r,q)$, so
$$\kappa\sum_{p<q,\ \sigma_p=+}w_p(q-p)^{-\beta}\le\int_{q-2r}^q(q-u)^{-\beta}du=\frac{(2r)^{1-\beta}}{1-\beta}.$$
The atoms $p>q$ with $\sigma_p=-$ are treated by reflection. Adding gives Step 1.

*Step 2.* For an atom $p\in I$ let $P(p)=R_I(p)$ if $\sigma_p=+$ and $P(p)=L_I(p)$ if $\sigma_p=-$; so $\min\{L_I(p),R_I(p)\}\le P(p)$. Say $\sigma_p=+$.
Then $P(p)=\int_{(p,x+r)}(y-p)^{-\beta}d\nu_{\rm na}(y)+\sum_{q\in A\cap(p,x+r)}w_q(q-p)^{-\beta}$. The first term is $\le C_*\int_0^{2r}u^{-\beta}du=C_*(2r)^{1-\beta}/(1-\beta)$
(N.12); in the second, $q$ ranges over atoms of $I$ that $p$ faces. The case $\sigma_p=-$ is symmetric. Hence, by Tonelli for the
nonnegative double series and Step 1,
$$\sum_{p\in A\cap I}w_pP(p)\le C_*\tfrac{(2r)^{1-\beta}}{1-\beta}\sum_pw_p+\sum_{q\in A\cap I}w_q\sum_{p\text{ faces }q}w_p|p-q|^{-\beta}
\le\Bigl(C_*\tfrac{(2r)^{1-\beta}}{1-\beta}+\tfrac{2(2r)^{1-\beta}}{\kappa(1-\beta)}\Bigr)\nu(I).$$
Proposition O.2(b) (with $I'=(x-r/2,x+r/2)$ and the sum over $A\cap I'\subset A\cap I$) gives $E(I')<\infty$. $\square$

*Remarks.* (1) The pairs of atoms are counted from the side of the atom that **is faced**: an atom crowded on both sides costs
nothing by itself; it is paid for by its neighbours' empty intervals. (2) Only the existence of **one** empty interval per atom
is used, of length proportional to the weight; no localisation of the atom within its block is needed, unlike PLG (cf. N.11,
Remark (3)), where one-sided gaps do not suffice.

## 6. O.5: the semi-discrete window problem (one cell left free)

Notation of N §3 and §6: $\Omega=(a,b]$ a good window, $m=m_\Omega=\nu(\Omega)$, $Q$ the quantile function of $\nu|_\Omega$, $V(z)=-|z|^{1-\beta}/(1-\beta)$
(so $V'=-k$), $U$ with $U'=c-W^\Omega$ on $[a,b]$ (strictly convex, continuous on $[a,b]$; N.0(b), N §3), and
$\mathcal E(R)=\frac12\iint V(R(u)-R(v))\,du\,dv+\int U(R(u))\,du$ for Borel $R:(0,m)\to[a,b]$. Fix $a'<b'$ and $\delta>0$ with $u_1=F(a'-\delta)>0$ and
$u_2=F(b'+\delta)<m$; let $\mathcal U$, $K_{\rm eq}$, $C_*=\max_{K_{\rm eq}}f_{\rm eq}$, $\varepsilon(h)$ and the standard partitions $\mathcal P_n$ (with $\varepsilon(2m_n)\le n^{-2}$) be as in
N.12 and N §6. Fix an atom $p_j\in(a',b')$ and $n\ge j$; let $J=J^{(n)}_j$ (the atom cell of $p_j$ in $\mathcal P_n$) and $W=|J|$.

Since $F(p_j-)=\nu((a,p_j))\ge\nu((a,a'-\delta])\ge u_1$, $F(p_j)\le F(b'+\delta)=u_2$, and $|J\setminus J_j|<2m_n$, we have
$J\subset(u_1-2m_n,u_2+2m_n)$. Hence there is $n_0(j)$ such that for $n\ge n_0(j)$: $J\subset\mathcal U$, and $\mathcal P_n$ has cells on both sides of $J$.
Assume $n\ge n_0(j)$ from now on.

Let $\mathcal K=\{R:(0,m)\to[a,b]\text{ nondecreasing, constant on every cell of }\mathcal P_n\text{ other than }J\}$.

**Lemma O.5 [proved].** (a) $\mathcal E$ has a minimizer $\hat R$ on $\mathcal K$, unique up to a.e. equality. Write $x_\sigma$ for its value on a cell
$\sigma\ne J$, $c_\sigma=|\sigma|$, and $\mu_J=(\hat R|_J)_\#\mathrm{Leb}$ (a measure of mass $W$; independent of the representative), with
$y_1=\min\operatorname{supp}\mu_J$, $y_2=\max\operatorname{supp}\mu_J$.
(b) (Density.) $\mu_J\le C_*m_1$. In particular $y_2-y_1\ge W/C_*$.
(c) (Order and separation.) $x_\sigma<x_{\sigma'}$ for cells $\sigma<\sigma'$ other than $J$; $x_\sigma<y_1$ for $\sigma<J$ and $x_\sigma>y_2$ for $\sigma>J$.
(d) (KKT.) Put $\hat F_\sigma=\sum_{l\ne\sigma,J}c_lk(x_\sigma-x_l)+\int k(x_\sigma-y)\,d\mu_J(y)+W^\Omega(x_\sigma)$ for $\sigma\ne J$. Then $\hat F_\sigma=c$ if $a<x_\sigma<b$,
$\hat F_\sigma\le c$ if $x_\sigma=a$, and $\hat F_\sigma\ge c$ if $x_\sigma=b$.

*Proof.* (a) As in N.3(a). Existence: by Helly's selection theorem a minimizing sequence has a subsequence converging at every
point to a nondecreasing $R$; $R$ is constant on every cell $\sigma\ne J$ (pointwise limits of constants), so $R\in\mathcal K$; and $\mathcal E$ is
continuous under bounded pointwise convergence ($V$ is continuous and bounded on $[-(b-a),b-a]$, $U$ on $[a,b]$; dominated
convergence). Uniqueness: for $R_0,R_1\in\mathcal K$ and $R_s=(1-s)R_0+sR_1$, $R_s(u)-R_s(v)$ is a convex combination of two numbers of the same
sign for $u>v$, and $V$ is convex on $[0,\infty)$, so the pair term is convex in $s$; $U$ is strictly convex, so $\mathcal E(R_s)$ is strictly
convex in $s$ unless $R_0=R_1$ a.e.

(b) *Two-scale approximation.* Let $h_k\downarrow0$ with $h_k\le m_n/2$, and let $\mathcal P_{n,k}$ be $\mathcal P_n$ with $J$ split into cells of lengths in
$[h_k,2h_k]$ (possible: $W\ge w_j\ge2m_n\ge4h_k$). Let $R_k=R_{q^{\mathcal P_{n,k}}}$; then $R_k\in\mathcal K$. Let $\tilde R_k$ equal $\hat R$ off $J$ and, on each cell $I$ of
$\mathcal P_{n,k}$ inside $J$, the value of $\hat R$ at the midpoint of $I$. Then $\tilde R_k$ is nondecreasing and constant on the cells of $\mathcal P_{n,k}$, so
$\mathcal E(R_k)\le\mathcal E(\tilde R_k)$; and $\tilde R_k\to\hat R$ at every continuity point of $\hat R$, hence a.e., so $\mathcal E(\tilde R_k)\to\mathcal E(\hat R)$. By Helly a subsequence
(not relabelled) converges everywhere to some $R\in\mathcal K$ with $\mathcal E(R)=\lim\mathcal E(R_k)\le\mathcal E(\hat R)$, so $R=\hat R$ a.e. by (a). Thus $R_k\to\hat R$ a.e.
along this subsequence.
*Runs stretch.* Let $\mathcal P^0_k$ be $\mathcal P_{n,k}$ with every cell not contained in $J$ split into cells of lengths in $[h_k,2h_k]$ (possible: such
cells have length $\ge m_n\ge2h_k$). All cells of $\mathcal P^0_k$ have length $\le2h_k$, so by N.12, Step 1,
$\sup_{u\in\mathcal U}|R_{q^{\mathcal P^0_k}}(u)-Q_{\rm eq}(u)|\le\varepsilon(2h_k)$. Pass from $\mathcal P^0_k$ to $\mathcal P_{n,k}$ by merging, one neighbour at a time, the pieces of each
cell of $\mathcal P_{n,k}$ not contained in $J$. The cells inside $J$ stay consecutive and are never in a merged pair, so by Theorem N.6′ the
distance between any two consecutive cells inside $J$ never decreases. Summing consecutive distances: for cells $I<I'$ inside $J$,
with positions $q_I,q_{I'}$ in $q^{\mathcal P_{n,k}}$ and $q^0_I,q^0_{I'}$ in $q^{\mathcal P^0_k}$, and any $s\in I$, $s'\in I'$ (so $s,s'\in\mathcal U$):
$$q_{I'}-q_I\ge q^0_{I'}-q^0_I\ge Q_{\rm eq}(s')-Q_{\rm eq}(s)-2\varepsilon(2h_k).$$
*Limit.* Let $G\subset J$ be the full-measure set where $R_k\to\hat R$. For $s<s'$ in $G$ and $k$ so large that $2h_k<s'-s$, the points $s,s'$ lie
in different cells of $\mathcal P_{n,k}$, so $R_k(s')-R_k(s)\ge Q_{\rm eq}(s')-Q_{\rm eq}(s)-2\varepsilon(2h_k)$; letting $k\to\infty$,
$$\hat R(s')-\hat R(s)\ge Q_{\rm eq}(s')-Q_{\rm eq}(s)\ge (s'-s)/C_*\qquad(s<s'\text{ in }G),$$
the last step because $s'-s=\mu_{\rm eq}([Q_{\rm eq}(s),Q_{\rm eq}(s')])$ (N.12a(ii)) and $[Q_{\rm eq}(s),Q_{\rm eq}(s')]\subset K_{\rm eq}$, where $f_{\rm eq}\le C_*$.
*Density.* Let $T$ be a bounded interval and $\Lambda=\{s\in G:\hat R(s)\in T\}$. For $s<s'$ in $\Lambda$, $s'-s\le C_*(\hat R(s')-\hat R(s))\le C_*|T|$, so
$|\Lambda|\le\sup\Lambda-\inf\Lambda\le C_*|T|$, and $\mu_J(T)=|\Lambda|$ ($G$ has full measure in $J$). So $\mu_J(O)\le C_*|O|$ for open $O$ (countable
disjoint unions of intervals), and $\mu_J\le C_*m_1$ by outer regularity of $m_1$. Then $W=\mu_J([y_1,y_2])\le C_*(y_2-y_1)$.

(c) Let $x_L,x_R$ be the values on the cells immediately before and after $J$. Monotonicity of $\hat R$ gives $x_L\le y_1$ and $y_2\le x_R$
(e.g. $y_1$ is the essential infimum of $\hat R|_J$). *Separation.* Fix $\hat R$ off $J$. Every positive measure $\mu$ of mass $W$ on
$[x_L,x_R]$ is $(R|_J)_\#\mathrm{Leb}$ for exactly one nondecreasing $R|_J$ (a shifted quantile function), and the resulting $R$ lies in $\mathcal K$;
and $\mathcal E(R)=\mathfrak E(\mu)+{\rm const}$ with $\mathfrak E(\mu)=\frac12\iint V(y-z)\,d\mu\,d\mu+\int\Phi\,d\mu$, $\Phi(y)=\sum_{\sigma\ne J}c_\sigma V(y-x_\sigma)+U(y)$. So $\mu_J$
minimizes $\mathfrak E$ among such $\mu$, and, exactly as in N.12a(i), $P:=V*\mu_J+\Phi$ (continuous on $[x_L,x_R]$) satisfies $P\ge\lambda$ on
$[x_L,x_R]$ and $P=\lambda$ on $\operatorname{supp}\mu_J$, for a constant $\lambda$. Suppose $y_2=x_R$. Let $c'>0$ be the total weight of the cells $\sigma\ne J$
with $x_\sigma=x_R$. For $y\in(y_1,x_R)$:
$P(y)-P(x_R)=-\tfrac{c'}{1-\beta}(x_R-y)^{1-\beta}+[\Psi(y)-\Psi(x_R)]$, where $\Psi=V*\mu_J+\sum_{\sigma: x_\sigma\ne x_R}c_\sigma V(\cdot-x_\sigma)+U$. Here $V*\mu_J$ is
Lipschitz ($|k*\mu_J|\le2C_*(b-a)^{1-\beta}/(1-\beta)$ by (b)), $U$ is Lipschitz on $[a,b]$ ($U'=c-W^\Omega$ is bounded), and the remaining terms are smooth
near $x_R$ (the other $x_\sigma$ are at positive distance from $x_R$: those with $\sigma<J$ satisfy $x_\sigma\le x_L\le y_1<y_2=x_R$, by (b)). So
$P(y)-P(x_R)\le-\tfrac{c'}{1-\beta}(x_R-y)^{1-\beta}+C(x_R-y)<0$ for $y$ close to $x_R$, while $P(x_R)=\lambda\le P(y)$ (as $x_R=y_2\in\operatorname{supp}\mu_J$): a
contradiction. Hence $y_2<x_R$; symmetrically $x_L<y_1$. *Strict order of the other cells:* the cusp argument of N.3(a): if a
maximal group of $\ge2$ consecutive cells $\sigma\ne J$ has a common value $x$, then it lies at positive distance from
$\operatorname{supp}\mu_J$ (just shown, applied to $x_L$ or $x_R$, or trivially) and from the other cells; moving its last member to $x+t$
(or, if $x=b$, its first member to $x-t$) keeps $R$ in $\mathcal K$ and changes $\mathcal E$ by $-c_\sigma c_{\sigma'}t^{1-\beta}/(1-\beta)+O(t)<0$ for small $t>0$.

(d) For $\sigma\ne J$ with $a<x_\sigma<b$, by (c) $x_\sigma$ is at positive distance from the other values and from $\operatorname{supp}\mu_J$, so
$\hat R+t\mathbf 1_\sigma\in\mathcal K$ for $|t|$ small, and
$\mathcal E(\hat R+t\mathbf 1_\sigma)={\rm const}+c_\sigma\bigl[\sum_{l\ne\sigma,J}c_lV(x_\sigma+t-x_l)+\int V(x_\sigma+t-y)\,d\mu_J(y)+U(x_\sigma+t)\bigr]$ is differentiable at $t=0$
(differentiation under the integral is legitimate since $\operatorname{dist}(x_\sigma,\operatorname{supp}\mu_J)>0$), with derivative
$c_\sigma[-\sum c_lk(x_\sigma-x_l)-\int k(x_\sigma-y)\,d\mu_J+c-W^\Omega(x_\sigma)]=c_\sigma(c-\hat F_\sigma)$. Minimality gives $\hat F_\sigma=c$. At $x_\sigma=a$ (resp. $b$) only
$t>0$ (resp. $t<0$) is admissible, which gives $\hat F_\sigma\le c$ (resp. $\ge c$). $\square$

## 7. O.6: the one-sided gap law for every $k$-reflectionless measure

**Theorem O.6 [proved].** Let $\Omega$, $a'<b'$, $\delta$ and $C_*$ be as in N.12. Every atom $p\in(a',b')$, of weight $w$, satisfies
$$\nu\bigl((p,p+\kappa_\beta w/C_*)\bigr)=0\quad\text{or}\quad\nu\bigl((p-\kappa_\beta w/C_*,p)\bigr)=0,\qquad\kappa_\beta=(1-\beta)^{1/\beta}.$$

*Proof.* Let $p=p_j$ and $n\ge n_0(j)$; use Lemma O.5 and its notation, with $x_L,x_R$ the values on the cells next to $J$. Let
$q^*=q^{\mathcal P_n}$ (the discrete minimizer, N.3(a)), $A$ the index of $J$ in $\mathcal P_n$, $\zeta^*=q^*_A$; the cells of $\mathcal P_n$ are the cells $\sigma\ne J$
and $J$, and $F_\sigma$ denotes the force of N.3 for $\mathcal P_n$. Put $\bar y=W^{-1}\int y\,d\mu_J$, $\zeta_R=y_2-\kappa_\beta W/C_*$, $\zeta_L=y_1+\kappa_\beta W/C_*$.

*Step 1 (bathtub).* If $\varphi$ is nondecreasing on $[y_1,y_2]$, then $\int\varphi\,d\mu_J\le C_*\int_{t_0}^{y_2}\varphi(y)\,dy$, $t_0=y_2-W/C_*$ ($\ge y_1$ by O.5(b)).
Indeed $\mu^*=C_*\mathbf 1_{[t_0,y_2]}m_1$ has mass $W$, and $\mu_J-\mu^*$ is $\ge0$ on $[y_1,t_0)$ and $\le0$ on $[t_0,y_2]$ (O.5(b)), with total mass $0$; so
$\int\varphi\,d(\mu_J-\mu^*)\le\varphi(t_0)\,(\mu_J-\mu^*)([y_1,t_0))+\varphi(t_0)\,(\mu_J-\mu^*)([t_0,y_2])=0$. Mirror: for $\varphi$ nonincreasing,
$\int\varphi\,d\mu_J\le C_*\int_{y_1}^{y_1+W/C_*}\varphi$. With $\varphi(y)=\pm y$: $y_1+W/(2C_*)\le\bar y\le y_2-W/(2C_*)$. As $\kappa_\beta<\frac12$,
$$x_L<y_1<\zeta_L<\bar y<\zeta_R<y_2<x_R .$$

*Step 2 (a super-solution).* Let $\rho_\sigma=x_\sigma$ ($\sigma\ne J$) and $\rho_A=\zeta_R$. By O.5(c) and Step 1, $\rho$ is strictly increasing, and $\rho\le b$.
For $\sigma\ne A$,
$$F_\sigma(\rho)=\hat F_\sigma+\Bigl[W\,k(x_\sigma-\zeta_R)-\int k(x_\sigma-y)\,d\mu_J(y)\Bigr].$$
If $x_\sigma\in(a,b]$, then $\hat F_\sigma\ge c$ (O.5(d)). The bracket is $\ge0$: for $\sigma>J$, $x_\sigma>y_2$; put $u=x_\sigma-y_2>0$; $y\mapsto(x_\sigma-y)^{-\beta}$ is
increasing on $[y_1,y_2]$, so by Step 1 and N.11a (with $t=u$, $L=W/C_*$),
$\int(x_\sigma-y)^{-\beta}d\mu_J\le C_*\int_u^{u+W/C_*}z^{-\beta}dz\le W(u+\kappa_\beta W/C_*)^{-\beta}=W(x_\sigma-\zeta_R)^{-\beta}$, i.e. $\int k(x_\sigma-y)d\mu_J\le Wk(x_\sigma-\zeta_R)$.
For $\sigma<J$, $x_\sigma<y_1$; $y\mapsto(y-x_\sigma)^{-\beta}$ is convex on $(x_\sigma,\infty)$, so by Jensen and $\bar y<\zeta_R$,
$\int(y-x_\sigma)^{-\beta}d\mu_J\ge W(\bar y-x_\sigma)^{-\beta}\ge W(\zeta_R-x_\sigma)^{-\beta}$, i.e. again $\int k(x_\sigma-y)d\mu_J\le Wk(x_\sigma-\zeta_R)$. So $F_\sigma(\rho)\ge c$
for every $\sigma\ne A$ with $\rho_\sigma\in(a,b]$.

*Step 3 (shift and compare).* *Case $\zeta^*\le\zeta_R$.* Let $s=\zeta^*-\zeta_R\le0$ and $\rho^s=\rho+s$. Pair terms are translation invariant; if
$\rho^s_\sigma\in(a,b]$ then $x_\sigma=\rho^s_\sigma-s\in(a,b]$ and $W^\Omega(x_\sigma+s)\ge W^\Omega(x_\sigma)$ ($W^\Omega$ decreases on $[a,b]$, N.0(b)), so
$F_\sigma(\rho^s)\ge F_\sigma(\rho)\ge c$. Also $\rho^s$ is strictly increasing, $\rho^s\le b$, $\rho^s_A=q^*_A$. By N.11b, $\rho^s\le q^*$; so
$q^*_{A+1}-\zeta^*\ge(x_R+s)-(\zeta_R+s)=x_R-\zeta_R>y_2-\zeta_R=\kappa_\beta W/C_*$.
*Case $\zeta^*>\zeta_R$.* Then $\zeta^*>\zeta_L$. Let $\rho'_\sigma=x_\sigma$, $\rho'_A=\zeta_L$; strictly increasing, $\ge a$. For $\sigma\ne A$ with $x_\sigma\in[a,b)$,
$\hat F_\sigma\le c$ (O.5(d)), and the bracket (with $\zeta_L$) is $\le0$: for $\sigma<J$ by the mirror of Step 1 and N.11a,
$\int(y-x_\sigma)^{-\beta}d\mu_J\le W(y_1-x_\sigma+\kappa_\beta W/C_*)^{-\beta}=W(\zeta_L-x_\sigma)^{-\beta}$; for $\sigma>J$ by Jensen and $\zeta_L<\bar y$,
$\int(x_\sigma-y)^{-\beta}d\mu_J\ge W(x_\sigma-\zeta_L)^{-\beta}$. So $F_\sigma(\rho')\le c$ for $\rho'_\sigma\in[a,b)$; shifting by $\zeta^*-\zeta_L>0$ (which decreases $W^\Omega$, so
preserves $F\le c$ at entries in $[a,b)$) and the mirror of N.11b give $\zeta^*-q^*_{A-1}\ge\zeta_L-x_L>\kappa_\beta W/C_*$.

*Step 4 (limit).* So for every $n\ge n_0(j)$, $q^{\mathcal P_n}$ has no particle in $(\zeta^*_n,\zeta^*_n+e)$ or none in $(\zeta^*_n-e,\zeta^*_n)$, where
$e=\kappa_\beta w/C_*\le\kappa_\beta W_n/C_*$. One alternative, say the first, occurs for infinitely many $n$. By N.3(c) (standard partitions satisfy its
hypotheses, N §6), $\zeta^*_n\to p$ and $\mu_n\to\nu|_\Omega$ weakly on $[a,b]$. For $0<\eta<e/2$ and those $n$ with $|\zeta^*_n-p|<\eta$, the set
$O_\eta=(p+\eta,p+e-\eta)\cap[a,b]$ (relatively open in $[a,b]$) has $\mu_n(O_\eta)=0$, so $\nu(O_\eta)=0$ by the portmanteau theorem; letting $\eta\downarrow0$,
$\nu((p,p+e)\cap(a,b])=0$. If $p+e>b$, this would give $\nu((p,b])=0$, contradicting $\nu((b'+\delta,b])>0$ and $p<b'$; so $\nu((p,p+e))=0$. $\square$

*Remarks.* (1) Compared with N.11 / Remark (2) there: N.11 needs a lower bound $\ell$ on the **microscopic** gaps of the block
before merging, hence (Base$_{\rm win}$). Here the block is never discretized in the pre-merge configuration; its spreading is the
macroscopic statement O.5(b), which follows from N.6′ and the regularity of $\mu_{\rm eq}$ exactly as N.12 does. The comparison
(Steps 2–3) is N.11's with Riemann sums replaced by the continuum bathtub bound; the post-merge problem is the discrete $\mathcal P_n$, so
N.11b applies verbatim. (2) No localisation of $\zeta^*$ is proved; O.6 is the one-sided law only.
(3) [numerical] `code_O/exp_semidisc.py` → `exp_semidisc.txt` (uses the solver `code_N/window_eq.py`): random exteriors as in
`exp_atom.py`, $20\le N_r<80$ rest cells with weights in $[m,2m]$, a block of weight $W\in[2m,20m]$ split into $K=120$ equal pieces (proxy for
the continuum block), then merged; $\beta\in\{0.2,0.5,0.8\}$, 92 accepted solves (residuals $<10^{-10}$). With $f$ the largest
microscopic density of the fine block, $\max(\text{gaps})/(\kappa_\beta W/f)\ge1.57,\ 1.95,\ 3.46$, and in **every** case both gaps exceed
$\kappa_\beta W/f$ (the two-sided law is again supported numerically, cf. N.11, Remark (4)).

## 8. The main theorem

**Theorem O.7 ((H1-loc) away from the ends of the support) [proved].** Let $\nu$ be $k$-reflectionless, not a single atom, and
$x\in A'$ with $\inf S<x<\sup S$. Then $\iint_{(x-r,x+r)^2}|k(t-\tau)|\,d\nu\,d\nu<\infty$ for some $r>0$.

*Proof.* Take $\delta$, $r_0$ and the good window $\Omega$ from the proof of Proposition O.2, with $a'=x-r_0$, $b'=x+r_0$; then $\nu$ charges
$(a,a'-\delta)$ and $(b'+\delta,b]$, so N.12 gives $\nu_{\rm na}\le C_*m_1$ on $I_0=(a',b')$, and Theorem O.6 gives (OSG$_\kappa$) for every atom in $I_0$, with
$\kappa=\kappa_\beta/C_*$ and the same $C_*$. Theorem O.4 with $r=r_0$ gives $E((x-r_0/2,x+r_0/2))<\infty$. $\square$

**Corollary O.8 [proved].** Let $E_\nu=A'\cap\{\inf S,\sup S\}$ (at most two points). For every compact $K\subset\mathbb R\setminus E_\nu$,
$\iint_{K\times K}|t-\tau|^{-\beta}d\nu\,d\nu<\infty$. Hence (H1) for $\nu$ is equivalent to (H1-loc) at the points of $E_\nu$; in particular $\nu$ satisfies (H1)
whenever $E_\nu=\emptyset$, e.g. when $S$ is unbounded above and below, or when $\inf S,\sup S\notin A'$.

*Proof.* $A'$ is closed: by Theorem IP$^*$ no atom is a limit of other atoms, so $A'=\bar A\setminus A$ is the derived set of $A$. For
$x\in K\cap A'$ we have $\inf S<x<\sup S$ (as $x\notin E_\nu$ and $A'\subset S$), and Theorem O.7 gives $r_x>0$ with $E((x-r_x,x+r_x))<\infty$. For
$x\in K\setminus A'$ choose $r_x>0$ with $[x-r_x,x+r_x]\cap A'=\emptyset$; Proposition FE (paper, verified) gives $E((x-r_x,x+r_x))<\infty$. Let $\lambda>0$ be a
Lebesgue number of the cover of $K$ by finitely many of these intervals. Pairs $(t,\tau)\in K^2$ with $|t-\tau|<\lambda$ lie in a common interval of
the cover, and the pairs with $|t-\tau|\ge\lambda$ contribute at most $\lambda^{-\beta}\nu(K)^2$. For the equivalence: (H1) requires finite energy on
every bounded interval, which (H1-loc) at the points of $E_\nu$ plus the first statement give; conversely (H1) implies (H1-loc). $\square$

## 9. What remains

* **(H1-loc) at $x=\inf S$ or $x=\sup S$, $x\in A'$ [open].** Say $x=\inf S>-\infty$, atoms accumulating at $x$ from the right. Known: $x$ is
  admissible and $W_\nu(x)\ge c$ (Theorem T$^*$(i), as $x\notin A$), so $W_\nu>c$ on $(-\infty,x)$ ($W_\nu$ is strictly decreasing there). Theorem O.4
  applies verbatim on $I=[x,x+r)$ (with $L_I$ only involving mass in $[x,p)$) once one has, uniformly for atoms near $x$: (i) $\nu_{\rm na}\le C$
  near $x$, (ii) (OSG$_\kappa$), (iii) $|L-R|\le C$. (iii) is true: Lemma O.1(iii) needs only a good window around $x$, e.g. $(a,b]$ with any
  $a<x$, since $\nu$ vanishes on $(-\infty,x)$. (i) and (ii) would follow from the proofs of N.12 and O.6 with $\mathcal U=(0,(u_2+3m_\Omega)/4]$,
  given (E1) $f_{\rm eq}$ is bounded on $Q_{\rm eq}((0,u])$ for some $u>0$ (a **soft** left edge $\alpha>a$ of the window equilibrium, density
  $\sim(t-\alpha)^{\beta/2}$ heuristically), and (E2) the uniform base approximation of N.12, Step 1, on $(0,u]$ (it needs the first particles of fine
  ground states to approach $\alpha$). Proposition O.9 below proves the first half of (E1): for windows reaching far enough to the
  left, $\mu_{\rm eq}$ does not touch the wall. What is missing is the boundedness of $f_{\rm eq}$ at this free (soft) edge, and (E2);
  see Corollary O.10. (If $\mu_{\rm eq}$ had a hard edge at $a$, $f_{\rm eq}\sim(t-a)^{\beta/2-1}$, the run-stretching comparison would be with a
  configuration that crowds at $a$ and would give nothing near $x$; O.9 excludes this.)

**Proposition O.9 (the window equilibrium does not reach a far left wall) [proved].** Let $x=\inf S>-\infty$ with $x\in A'$. Then
$W_\nu$ is strictly decreasing on $(-\infty,x)$ and $c_0:=W_\nu(x-1)-c>0$. Let $b>x$ be a good endpoint, $\Omega=(a,b]$ with $a<x-1$ (every such $a$
is a good endpoint, as $\nu$ vanishes near $a$), $m_\Omega=\nu(\Omega)$ (independent of $a$) and $M_0=\bigl(m_\Omega/(c_0(1-\beta))\bigr)^{1/\beta}$. Then
$\operatorname{supp}\mu_{\rm eq}\subset[x-1-M_0,b]$. In particular, for $a<x-1-M_0$ the left end $\alpha$ of $\operatorname{supp}\mu_{\rm eq}$ satisfies $\alpha>a$, and
$P=V*\mu_{\rm eq}+U$ is strictly decreasing on $[a,\alpha]$.

*Proof.* Since $x\notin A$, Theorem T$^*$(i) (applied to the component $(-\infty,x)$ of $\mathbb R\setminus S$) gives $W_\nu(x-)=W_\nu(x)\ge c$. For $t<x$ every
$\tau\in S$ has $\tau\ge x>t$, and $t\mapsto k(t-\tau)=-(\tau-t)^{-\beta}$ is strictly decreasing, so $W_\nu$ is strictly decreasing on $(-\infty,x)$ (eq:field;
monotone convergence), and $W_\nu(t)\ge W_\nu(x-1)>W_\nu(x-)\ge c$ for $t\le x-1$. For $t\in[a,x)$, by the definitions (as in the proof of Lemma
O.1(iii)), $W^\Omega(t)=W_\nu(t)-\int_\Omega k(t-\tau)\,d\nu(\tau)=W_\nu(t)+\int_\Omega(\tau-t)^{-\beta}d\nu(\tau)\ge W_\nu(t)$; so $U'=c-W^\Omega\le-c_0$ on $[a,x-1]$. Let
$t\in[a,x-1)$ and $d=x-1-t$. As $s\mapsto s^{1-\beta}$ is subadditive, $|V(z)-V(z')|\le|z-z'|^{1-\beta}/(1-\beta)$, so
$$P(t)-P(x-1)\ge-\frac{m_\Omega d^{1-\beta}}{1-\beta}+\int_t^{x-1}(W^\Omega-c)\,dy\ge c_0d-\frac{m_\Omega d^{1-\beta}}{1-\beta},$$
which is $>0$ if $d>M_0$. Then $P(t)>P(x-1)\ge\lambda$ (N.12a(i)), so $t\notin\operatorname{supp}\mu_{\rm eq}$. For the last claim: on $[a,\alpha]$ each
$V(\cdot-\tau)$, $\tau\ge\alpha$, is convex, and $U$ is strictly convex, so $P$ is strictly convex there; with $P\ge\lambda=P(\alpha)$ this forces $P$ to be
strictly decreasing on $[a,\alpha]$. $\square$

**Corollary O.10 [conditional on (E1′), (E2)].** In the setting of O.9 with $a<x-1-M_0$, assume
(E1′) $f_{\rm eq}$ is bounded on $(\alpha,Q_{\rm eq}(u)]$ for some $u>0$ (bounded density at the soft edge), and
(E2) $\sup_{0<v\le u}|R_{q^{\mathcal P}}(v)-Q_{\rm eq}(v)|\to0$ as the mesh of $\mathcal P$ tends to $0$ (no stragglers: the first particles of fine ground
states approach $\alpha$).
Then (H1-loc) holds at $x$. The same holds at $x=\sup S$ with the mirrored hypotheses.

*Proof.* Take $b'>x$ with $u_2=F(b'+\delta)<m_\Omega$ and replace $\mathcal U$ by $\mathcal U_0=(0,(u_2+3m_\Omega)/4]$ and $K_{\rm eq}$ by $Q_{\rm eq}(\mathcal U_0)$; by (E1′) and
N.12a(iii), $C_*=\sup_{Q_{\rm eq}(\mathcal U_0)}f_{\rm eq}<\infty$, and by (E2) together with N.12, Step 1 (on $[u,(u_2+3m_\Omega)/4]$), $\sup_{\mathcal U_0}|R_{q^{\mathcal P}}-Q_{\rm eq}|\to0$ as
the mesh tends to $0$. The hypothesis "$\nu$ charges $(a,a'-\delta)$" was used in N.12, O.5 and O.6 only to make $\mathcal U$ a compact
subinterval of $(0,m_\Omega)$ (for these two facts), to place the quantile range of the particles in $(a',b')$ inside $\mathcal U$ (automatic
on the left for $\mathcal U_0$), and to have cells of $\mathcal P_n$ on the left of $J$ and exclude $p-e<a$ in O.6, Step 4 (both hold because
$\nu((x,p))>0$ for every $p>x$, atoms accumulating at $x$). So, with $a'=a$, N.12 gives $\nu_{\rm na}\le C_*m_1$ on $(a,b')\supset[x,x+r_0)$ and O.6 gives
(OSG$_{\kappa_\beta/C_*}$) for the atoms in $(x,b')$. Lemma O.1(iii) gives $|L-R|\le C_\Omega$ at these atoms; the proofs of O.2 and O.4 then apply
verbatim on $I=(x-r_0,x+r_0)$, whose $\nu$-mass lies in $[x,x+r_0)$. $\square$

*Remark.* (E1′) and (E2) concern only the window equilibrium problem: a one-dimensional gas with pair potential $-|z|^{1-\beta}$ in the
smooth potential $U$, strictly convex and linearly confining on the left (O.9). Heuristically the density vanishes like $(t-\alpha)^{\beta/2}$
at a soft edge (free-boundary regularity for the obstacle problem of $(-\Delta)^{1-\beta/2}$), and (E2) should follow from the strict
decrease of $P$ on $[a,\alpha)$ by a cluster-force argument (the net force on a straggling cluster is the external one, by
antisymmetry of the pair forces, and points right). Neither is proved here.
* **Two-sided gap law / PLG for non-periodic $\nu$ [open].** O.6 gives one side only; N.11, Remark (3) (localisation) is still the
  missing half, now in the semi-discrete setting where (Base$_{\rm win}$) is no longer needed for the block itself, but the
  localisation argument needs the microscopic structure of the **neighbours** of the block.
* (H1-loc) is used in the paper (end of the (H1-loc) paragraph): "If (H1-loc) holds, all statements of this paper that assume
  (H1) hold for every $k$-reflectionless measure." By Corollary O.8 this now holds for every $k$-reflectionless $\nu$ whose support
  is unbounded in both directions, and, in general, on every compact subset of $(\inf S,\sup S)$.

## 10. Routes tried and abandoned [failed]

* *Linear identities.* Straddle/window identities (N.1′, Prop straddle) and their integrated forms give force balances only; by
  Lemma O.1, Remark (2), the atom energy is the sum of downward spikes of the strict straddle function on a Lebesgue-null set,
  invisible to them.
* *Weak gap laws from O.3.* The two-atom identity gives $g\ge c(w+w')^{1/(1+\beta)}$-type lower bounds only relative to the surrounding
  mass; $g\ge(w/K)^{1/\beta}$-type bounds do not give $\sum w_jw_lg^{-\beta}<\infty$.
* *Hierarchical merging / two-step induction.* Applying N.11 level by level loses a factor $\kappa_\beta$ per level (unbounded number of
  levels near an accumulation point).
* *A continuum N.11 with a discretized block.* The microscopic near-field push of the block's last particles on the first
  particles of the neighbouring run cannot be controlled without (Base$_{\rm win}$); a discrete Frostman bound gives only
  (nearest distance)$^{-\beta/2}$. Superseded by the semi-discrete Lemma O.5, where the block is never discretized.
* *Self-similar two-sided counterexamples.* Atoms of weights $\sim s^k$ at distances $\sim\theta^k$ on both sides of $x$: the straddle bound
  (Prop straddle) requires $X(x)<\infty$, which forces the exponents into the range where (H1) holds; no counterexample of this
  type, consistent with Theorem O.7.

## 11. Citations and status

| Result | Where | Used in | Status |
|---|---|---|---|
| N.0 (good windows; $W^\Omega$ continuous, strictly decreasing on $[a,b]$) | constructor_N | O.1–O.7 | VALID (hostile audit N); load-bearing in the verified N.1′, N.12 |
| N.1′ (window straddle identity) | constructor_N | O.1 | verified (two passes, R1) |
| N.3(a),(c) (discrete problem: existence, KKT, cusp; convergence with atoms kept) | constructor_N | O.5, O.6 | verified (two passes; R2(c) as corrected, satisfied by standard partitions) |
| N.6′ (merging never shrinks other gaps, walls allowed) | constructor_N | O.5(b) | verified (two passes, R4) |
| N.11a (line Riemann inequality), N.11b (pinned comparison) | constructor_N | O.6 | single pass (hostile audit N: VALID, §2.13) |
| N.12 incl. Step 1 ($\varepsilon(h)\to0$); N.12a (equilibrium: EL, support, smooth density) | constructor_N | O.2, O.4–O.8 | verified (two passes, R5, R6) |
| Theorem IP$^*$ (atoms are isolated points of $S$) | main.tex, thm:IPs | O.1, O.8 | verified (seventh pass) |
| Theorem T$^*$(i) (gap endpoints that are not atoms: admissible, $W_\nu\ge c$) | main.tex, thm:Ts | §9 only | verified (unmarked in v11) |
| Field-difference formula, Prop WI, eq:field, eq:WOmega | main.tex §2 | O.1, O.3 | verified |
| Prop FE (finite energy on compacts avoiding $A'$) | main.tex, prop:FE | O.8 | verified (unmarked in v11) |
| Helly selection, portmanteau, Jensen, Tonelli, outer regularity of $m_1$ | standard | O.4–O.6 | standard |

Status of this file's results: all [proved] items are single-pass and unaudited. The newest steps, where an auditor should
start, are Lemma O.5(b),(c) (density and separation of the free block in the semi-discrete problem) and Steps 2–3 of Theorem O.6.
