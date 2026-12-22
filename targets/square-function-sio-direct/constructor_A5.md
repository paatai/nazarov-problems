Curated by Paata Ivanisvili

# Non-integer s, all dimensions: the square function controls the Wolff energy, by a short argument without compactness (target `square-function-sio-direct`, constructor A, part 5)

Continues parts 1–4 (`constructor_A.md` = [A], `constructor_A2.md`, `constructor_A3.md` = [A3], `constructor_A4.md` = [A4]), but uses nothing from them. [JNT] = B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112. Literature: Section 8. Times: Section 10.

**Status.** PROVED here (new proof, not yet audited): for every non-integer $s\in(0,d)$ and every $d$, (iii)⇒(iv) with the quantitative estimate (1.1), and then (iii)⇒(i) for all odd kernels in $\mathcal K(s,1)$. (iii)⇒(iv) is Theorem 1.1 of [JNT]; there it is proved by compactness.
**What this means for N058.** The source asks for proofs of (iii)⇒(ii) and (ii)⇒(i) that do not go through (iv). For non-integer $s$ the proof here *does* go through the Wolff energy (as the proof for $0<s<1$ in [A], Section 4, erratum F1), but it is elementary: no compactness, no planes, no stopping times, explicit constants. It covers the non-integer pairs that [A3], [A4] do not reach ($s>13$, $d-s>13$, $d\ge52$). Proofs that avoid the energies are known to us only for $\min(s,d-s)\le13$ or $d\le51$ ([A3], [A4]) and $s=1$ ([A]). For integers $14\le s\le d-14$, $d\ge54$, the question stays open.
**Credit.** The formula (2.4) is a version of the Mattila–Preiss formula, and it is known that a measure for which all $b_t$ vanish on the support grows at infinity like an *integer* power ([JNT], Lemmas 4.2–4.4, after Mattila and Preiss). New are the version at finitely many scales (Lemma 2 and (5.1): the number of directions is a monotone integer) and the absorption of the points of fast growth (Lemma 1, Section 6). They replace the compactness argument.

## 1. Statements

$\varphi$ is the function of [JNT]: $\varphi\in C^\infty([0,\infty))$, non-increasing, $\varphi=1$ on $[0,1)$, $\varphi=0$ on $[2,\infty)$. $R_t\nu(x)=\int\frac{x-y}{t^{s+1}}\varphi(\frac{|x-y|}t)d\nu(y)$, $S_\nu(x)^2=\int_0^\infty|R_t\nu(x)|^2\frac{dt}t$. $\nu$ has growth $\Lambda$ if $\nu(B(x,r))\le\Lambda r^s$. $\mathcal K(s,1)$: odd $K\in C^1(\mathbb R^d\setminus\{0\})$ with $|K(u)|\le|u|^{-s}$, $|\nabla K(u)|\le|u|^{-s-1}$.

> **Theorem K.** Let $d\ge1$ and let $s\in(0,d)$ be *not an integer*. There is $C=C(d,s,\varphi)$ such that for every finite measure $\nu$ with growth $\Lambda$
> $$\int\int_0^\infty\Big(\frac{\nu(B(x,t))}{t^s}\Big)^2\frac{dt}t\,d\nu(x)\le C\Big(\int S_\nu^2\,d\nu+\Lambda^2\nu(\mathbb R^d)\Big). \tag{1.1}$$

> **Corollary L.** Let $s\in(0,d)\setminus\mathbb Z$. (a) For $\nu$ as above, $K\in\mathcal K(s,1)$, $\delta>0$: $\int|T_{K,\delta}\nu|^2d\nu\le C(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d))$. (b) If $\mu$ has no atoms and $\mathcal S_\mu$ is bounded on $L^2(\mu)$ with norm $N$, then (iv) holds with the constant $CN^2$, and every $T_K$, $K\in\mathcal K(s,1)$, is bounded on $L^2(\mu)$ with norm $\le CN$.

**Idea.** Let $W_t(x)$ be a smooth version of $t^{-s}\nu(B(x,t))$. Its logarithmic derivative is $t\partial_t\log W_t=\operatorname{tr}H_t-s$ with a matrix $H_t(x)\ge0$, a normalized second moment matrix of $\nu$ around $x$ at the scale $t$. The derivative of the vector average $b_t$ of the square function is $Db_t=-\frac{W_t}t(I-H_t)$. If $b_t$ is small at $x$ and at the neighbours $x+h$ of $x$ in the support, then $(I-H_t)h\approx0$: every direction that $\nu$ has at a much smaller scale is an eigenvector of $H_t$ with eigenvalue close to $1$. So the number of large eigenvalues of $H_t$ does not decrease as $t$ grows. It is an integer $\le d$, so it is constant except for boundedly many scales, and then all eigenvalues are close to $0$ or $1$. Hence $\operatorname{tr}H_t$ is close to an integer, $|\operatorname{tr}H_t-s|\ge c>0$, and $W_t$ grows or decays geometrically: its square sum is controlled by the ends of the interval of scales, where the square function is large.
The remaining difficulty are points $x$ where $W_t(x)$ grows faster than $t^{d-s}$. They have small measure (Lemma 1), and their contribution is absorbed.

## 2. Averages

$m$ is a large number that depends only on $d$ and $s$; it is fixed in Section 6. $C$ depends on $d,s,\varphi$, and $C_m$ also on $m$. Let
$$w(\rho)=\rho^{-m}\int_0^\rho\varphi(\sigma)\sigma^{m-1}d\sigma=\int_1^\infty\varphi\Big(\frac\rho\lambda\Big)\lambda^{-m-1}d\lambda ,\qquad w=\tfrac1m\text{ on }[0,1].$$
Then $\rho w'=-mw+\varphi$, and $w\ge\varphi/m$ because $\varphi$ is non-increasing; so
$$0\le-\rho w'(\rho)\le m\,w(\rho),\qquad w'=0\text{ on }[0,1]. \tag{2.1}$$
Moreover $C_m^{-1}(1+\rho)^{-m}\le w(\rho)\le C_m(1+\rho)^{-m}$; $w(|u+v|)\le C_mw(|u|)$ for $|v|\le\sqrt d$; and $g(u)=u\,w(|u|)$ is smooth on $\mathbb R^d$ with $|D^2g(u)|\le C_mw(|u|)$. For $u=y-x$, $\omega=\frac u{|u|}$, $\rho=\frac{|u|}t$ put
$$W_t(x)=\int t^{-s}w(\rho)\,d\nu(y),\quad X_t(x)=\int t^{-s}(-\rho w'(\rho))\,\omega\otimes\omega\,d\nu(y),\quad b_t(x)=\int t^{-s}\frac ut\,w(\rho)\,d\nu(y),\quad H_t=\frac{X_t}{W_t}.$$
$W_t>0$ (if $\nu\ne0$), and $H_t(x)$ is a symmetric matrix $\ge0$ with $\operatorname{tr}H_t\le m$. By differentiation ($Dg=wI+\rho w'\,\omega\otimes\omega$)
$$t\,\partial_t\log W_t(x)=\operatorname{tr}H_t(x)-s\in[-s,m-s],\qquad Db_t(x)=-\frac{W_t(x)}t\big(I-H_t(x)\big). \tag{2.2}$$
Consequently, for $T\ge t$, and for $|x-x'|\le\sqrt d\,t$,
$$\Big(\frac tT\Big)^s\le\frac{W_T(x)}{W_t(x)}\le\Big(\frac Tt\Big)^{m-s},\qquad W_t(x')\le C_mW_t(x),\qquad\frac{t^{-s}\nu(B(x,t))}m\le W_t(x)\le C_m\min\big(\Lambda,t^{-s}\nu(\mathbb R^d)\big). \tag{2.3}$$
By Taylor's formula $|b_t(x+h)-b_t(x)-Db_t(x)h|\le C_m\frac{|h|^2}{t^2}W_t(x)$ for $|h|\le t$; so, with $\omega_h=\frac h{|h|}$,
$$\big|(I-H_t(x))\,\omega_h\big|\le\frac t{|h|}\,\frac{|b_t(x)|+|b_t(x+h)|}{W_t(x)}+C_m\frac{|h|}t\quad(0<|h|\le t),\qquad\big|(I-H_t(x))\,\omega_h\big|\le1+m\quad\text{always.} \tag{2.4}$$
Since $b_t(x)=-\int_1^\infty\lambda^{s-m}R_{\lambda t}\nu(x)\,d\lambda$, Minkowski's inequality gives for $m\ge s+2$
$$\int_0^\infty|b_t(x)|^2\frac{dt}t\le S_\nu(x)^2 . \tag{2.5}$$
Fix $\delta>0$ and let $\mathcal W=\int\int_\delta^\infty W_t(x)^2\frac{dt}t\,d\nu(x)$. It is finite by (2.3). We prove $\mathcal W\le C(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d))$ with $C$ independent of $\delta$; (1.1) follows with (2.3) and $\delta\to0$.

## 3. Points of fast growth are rare

Let $q=d+1-s>1$ and $D(x,t)=\sup_{T\ge t}\big(\frac tT\big)^q\frac{W_T(x)}{W_t(x)}$, a finite number $\ge1$. For $t\le t_1\le2t$: $D(x,t)\ge2^{-d-1}D(x,t_1)$ (by (2.3)).

> **Lemma 1.** There is a function $G^*\ge0$ with $\int_\delta^\infty G^*(T)\frac{dT}T\le C_m\mathcal W$ and $G^*(T)\le C_mG^*(T')$ for $T\le T'\le2T$, such that $\int_{\{D(x,t')>\Gamma\}}W_T(x)^2d\nu(x)\le C_m\Gamma^{-1/2}\,G^*(T)$ for all $0<t'\le T$ and $\Gamma\ge1$.

*Proof.* For $T>0$ let $G(T)=\sum_{\zeta\in T\mathbb Z^d}T^sW_T(\zeta)^3$, and let $Q_\zeta$ be the cube with centre $\zeta$ and side $T$.
(a) *$\int W_T^2d\nu\le C_mG(T)$*, since $W_T\le C_mW_T(\zeta)$ on $Q_\zeta$ and $\nu(Q_\zeta)\le C_mT^sW_T(\zeta)$. Clearly $G(T)\le C_mG(T')$ for $T\le T'\le2T$.
(b) *$\int_\delta^\infty G\frac{dT}T\le C_m\mathcal W$.* $T^sW_T(\zeta)\le C_m\sum_{i\ge0}2^{-im}\nu(B(\zeta,2^iT))$, and by Hölder's inequality the cube of this sum is $\le C_m\sum_i2^{-2im}\nu(B(\zeta,2^iT))^3$. Since $\sum_\zeta\nu(B(\zeta,2^iT))^3\le C2^{id}\int\nu(B(y,2^{i+1}T))^2d\nu(y)$, (2.3) gives $G(T)\le C_m\sum_i2^{-i(2m-d-2s)}\int W_{2^{i+1}T}^2d\nu$. Integrate over $T\ge\delta$ ($2m>d+2s$).
(c) *For $t''\le T$: $\sum_{z\in t''\mathbb Z^d\cap Q_\zeta}t''^sW_{t''}(z)\le C_mT^sW_T(\zeta)$*, because $\sum_{z}w(\frac{|y-z|}{t''})\le C_mw(\frac{|y-\zeta|}T)$ for every $y$ (for $|y-\zeta|\le2\sqrt d\,T$ the left side is $\le C_m$; otherwise it is $\le C_m(\frac T{t''})^d(\frac{|y-\zeta|}{t''})^{-m}$, and $m>d$).
(d) *For $t'\le t''\le T$, $\kappa>0$ and $E=\{x:W_{t''}(x)\ge\kappa(\frac{t''}{t'})^qW_{t'}(x)\}$: $\int_EW_T^2d\nu\le C_m\kappa^{-1}\frac{t'}{t''}G(T)$.* Let $z\in t''\mathbb Z^d$ and let $Q$ be the cube with centre $z$ and side $t''$. For $x\in E\cap Q$, by (2.3), $\nu(B(x,t'))\le mt'^sW_{t'}(x)\le C_m\kappa^{-1}t'^s(\frac{t'}{t''})^qW_{t''}(z)=C_m\kappa^{-1}(\frac{t'}{t''})^{d+1}t''^sW_{t''}(z)$. Cover $Q$ by $C(\frac{t''}{t'})^d$ cubes of diameter $<t'$; each of them that meets $E$ lies in such a ball $B(x,t')$. So $\nu(E\cap Q)\le C_m\kappa^{-1}\frac{t'}{t''}\,t''^sW_{t''}(z)$. Multiply by $W_T(z)^2$, which is comparable to $W_T^2$ on $Q$, and sum over $z$, using (c) and $W_T(z)\le C_mW_T(\zeta)$ for $z\in Q_\zeta$.
*Conclusion.* If $D(x,t')>\Gamma$, there is $t''=2^kt'$, $k\ge0$, with $W_{t''}(x)\ge\kappa(\frac{t''}{t'})^qW_{t'}(x)$, $\kappa=2^{-m}\Gamma$. If $t''\le T$, use (d) and sum over $k$: $\le C_m\Gamma^{-1}G(T)$. If $t''>T$, then either $W_T(x)\ge\kappa^{1/2}(\frac T{t'})^qW_{t'}(x)$, and (d) with $t''=T$ gives $\le C_m\Gamma^{-1/2}G(T)$; or $W_{t''}(x)\ge\kappa^{1/2}(\frac{t''}T)^qW_T(x)$, and on this set $\int W_T^2d\nu\le\kappa^{-1}(\frac T{t''})^{2q}\int W_{t''}^2d\nu\le C_m\Gamma^{-1}(\frac T{t''})^{2q}G(t'')$. So the lemma holds with $G^*(T)=\sum_{k\ge0}2^{-2k}G(2^kT)$. $\square$

## 4. At quiet scales the number of directions does not decrease

Let $\Gamma>1$ be large and $R=\Gamma^\eta$ with $\eta=\frac4{m-d-1}\le1$. For $0<t'\le t$ let $p_{x,t'}$ be the image of $W_{t'}(x)^{-1}t'^{-s}(-\rho w'(\rho))\big|_{\rho=|h|/t'}d\nu(x+h)$ on $\{h\ne0\}$, so that $H_{t'}(x)=\int\omega_h\otimes\omega_h\,p_{x,t'}(dh)$, with total mass $\operatorname{tr}H_{t'}\le m$ and support in $\{|h|\ge t'\}$. Put
$$A_{t',t}(x)=\int_{|h|\le t}|b_t(x+h)|^2\,p_{x,t'}(dh),\qquad\mathfrak b_t(x)=|b_t(x)|^2+\int_{R^{-4}t}^{R^{-1}t}A_{t',t}(x)\frac{dt'}{t'} .$$

**(4.1)** *$\int\int_0^\infty\mathfrak b_t\frac{dt}t\,d\nu\le C_m(1+\log R)\int S_\nu^2d\nu$.* By (2.5) it suffices that $\int A_{t',t}d\nu\le C_m\int|b_t|^2d\nu$, that is, $\int\frac{w(|x-z|/t')}{t'^sW_{t'}(x)}d\nu(x)\le C_m$ for all $z$. By (2.3) $t'^sW_{t'}(x)\ge\frac1m\nu(B(x,t'))$, and $\int_{B(z,2^it')}\frac{d\nu(x)}{\nu(B(x,t'))}\le C2^{id}$ (cover by cubes of diameter $<t'$); sum over $i$ with the weights $2^{-im}$.

We call $(x,t)$ *quiet* if $\mathfrak b_t(x)\le R^{-10}W_t(x)^2$. Let $\varrho\in(0,\frac14)$ depend on $d,s$ only, and let $N_+(x,t)$ and $N_1(x,t)$ be the numbers of eigenvalues of $H_t(x)$ in $[\varrho,\infty)$ and in $[1-\varrho,1+\varrho]$ (with multiplicity); $N_1\le N_+\le d$.

> **Lemma 2.** Let $\Gamma\ge\Gamma_0(m,\varrho)$, and let $(x,t)$ be quiet. For all $t'\in[R^{-4}t,R^{-1}t]$ with $D(x,t')\le\Gamma$, outside a set of $\frac{dt'}{t'}$-measure $\le R^{-1}$, one has $N_+(x,t')\le N_1(x,t)$.

*Proof.* The exceptional set is $\{t':A_{t',t}(x)>R^{-9}W_t(x)^2\}$; by Chebyshev's inequality its measure is $\le R^{-1}$. For the other $t'$, by (2.4),
$$\operatorname{tr}\big[(I-H_t)H_{t'}(I-H_t)\big]=\int|(I-H_t)\omega_h|^2p_{x,t'}(dh)\le4\Big(\frac t{t'}\Big)^2\frac{m|b_t(x)|^2+A_{t',t}(x)}{W_t(x)^2}+C_m\int\min\Big(1,\frac{|h|^2}{t^2}\Big)p_{x,t'}(dh).$$
The first term is $\le4R^8(mR^{-10}+R^{-9})$. For the second one, the $p_{x,t'}$-measure of $\{2^{i-1}t'<|h|\le2^it'\}$ is at most $C_m2^{-im}\frac{\nu(B(x,2^it'))}{t'^sW_{t'}(x)}\le C_m2^{-i(m-s)}\frac{W_{2^it'}(x)}{W_{t'}(x)}\le C_m\Gamma2^{-i(m-d-1)}$. The part with $2^i\le(t/t')^{1/2}$ contributes at most $C_m\frac{t'}t\le C_mR^{-1}$, and the part with $2^i>(t/t')^{1/2}\ge R^{1/2}$ at most $C_m\Gamma R^{-(m-d-1)/2}=C_m\Gamma^{-1}\le C_mR^{-1}$. So the trace is $\le C_mR^{-1}$.
Let $v$ be a unit vector in the span of the eigenvectors of $H_{t'}$ with eigenvalues $\ge\varrho$. Then $v=H_{t'}^{1/2}v'$ with $|v'|^2\le\varrho^{-1}$, so $|(I-H_t)v|^2\le C_mR^{-1}\varrho^{-1}<\varrho^2$ if $\Gamma$ is large. If $N_+(x,t')>N_1(x,t)$, some such $v$ would be orthogonal to all eigenvectors of $H_t$ with eigenvalues in $[1-\varrho,1+\varrho]$, and $|(I-H_t)v|>\varrho$, a contradiction. $\square$

## 5. One point: geometric growth and decay

Let $c=\frac12\operatorname{dist}(s,\mathbb Z)>0$, $\sigma=\frac c{8(m+d)}$, $\varrho=\frac c{8d}$, $\ell=\log R\ge1$. Fix $x$ and $r\in[1,R)$, and put $t_j=rR^j$, $J_j=[t_j,t_{j+1})$, $\omega_j=W_{t_j}(x)$ for $j\in\mathbb Z$. $|\cdot|$ is the measure $\frac{dt}t$, so $|J_j|=\ell$. We call $j$
* *β-bad* if $|\{t\in J_j:(x,t)\text{ is not quiet}\}|\ge\sigma$;
* *γ-bad* if it is not β-bad and $D(x,t)>\Gamma$ for some $t\in J_{j-3}\cup J_{j-2}\cup J_{j-1}\cup J_j$;
* *good* otherwise.

Let $U_j=\max\{k\ge0:|\{t\in J_j:N_+(x,t)\ge k\}|\ge\sigma\}$, an integer in $[0,d]$, and let $\Gamma$ be so large that $R^{-1}<\sigma$.

**(5.1)** *If $j$ is good and $i\in\{2,3\}$, then $N_1(x,t)\ge U_{j-i}$ for every quiet $t\in J_j$. In particular $U_j\ge U_{j-2}$ and $U_j\ge U_{j-3}$.* Indeed, for $t\in J_j$, $t'\in J_{j-i}$ we have $R^{-4}t\le t'\le R^{-1}t$ and $D(x,t')\le\Gamma$. The set of $t'\in J_{j-i}$ with $N_+(x,t')\ge U_{j-i}$ has measure $\ge\sigma>R^{-1}$; so Lemma 2 applies to one of them. The second statement follows since the quiet $t\in J_j$ have measure $\geq \ell-\sigma\ge\sigma$.

**(5.2)** *If $j$ is good and $U_j=U_{j-2}=k$, then $\big|\log\frac{\omega_{j+1}}{\omega_j}-(k-s)\ell\big|\le c\,\ell$; so $\omega_{j+1}\le R^{-c}\omega_j$ if $k<s$, and $\omega_{j+1}\ge R^c\omega_j$ if $k>s$.* For $t\in J_j$ outside a set of measure $2\sigma$, $(x,t)$ is quiet and $N_+(x,t)\le U_j$; then $k\le N_1\le N_+\le k$, so $k$ eigenvalues of $H_t$ are in $[1-\varrho,1+\varrho]$, the others in $[0,\varrho)$, and $|\operatorname{tr}H_t-k|\le d\varrho$. On the exceptional set $|\operatorname{tr}H_t-k|\le m+d$. By (2.2) the difference is at most $d\varrho\ell+2\sigma(m+d)\le c\ell$. Since $|k-s|\ge2c$, the rest follows.

**(5.3) Runs.** Let $[a,b]$ be a maximal interval of good integers with $t_a\ge\delta$ ($b=\infty$ is allowed). By (5.1) $U_j$ does not decrease along each of the two residue classes modulo $2$; so $U_j\ne U_{j-2}$ for at most $2d$ numbers $j\in[a,b]$ (*exceptional* ones). For every good $j$, $R^{-s}\le\frac{\omega_{j+1}}{\omega_j}\le\Gamma R^q$, because $D(x,t_j)\le\Gamma$. Let $j_0$ be the first $j\in[a,b]$ with $U_j>s$, if there is one. Every integer $\ge2$ is a sum of twos and threes, so $U_j>s$ for $j\ge j_0+2$, while $U_j<s$ for $j<j_0$. ($s$ is not an integer.) Hence
$$\omega_j\le(\Gamma R^{q+c})^{2d}\,R^{-c(j-a)}\,\omega_a\qquad(a\le j\le b,\ j\le j_0), \tag{5.4}$$
$$\omega_j\le R^{(s+c)(2d+1)}\,R^{-c(b+1-j)}\,\omega_{b+1}\qquad(j_0\le j\le b+1<\infty). \tag{5.5}$$
If $b=\infty$, then $j_0$ does not exist, since otherwise $\omega_j\to\infty$, in contradiction to (2.3). *In (5.5) the constant is a power of $R$ with an exponent that does not depend on $m$*; (5.4) contains the power $\Gamma^{2d}$.

## 6. Summation

Let $C_0=2(s+1)(2d+1)$, and let $L$ be the smallest integer with $cL\eta\ge4d+1$; $L$ depends on $d,s,m$ but not on $\Gamma$. Then $R^{cL}\ge\Gamma^{4d+1}$, and by (5.4), if $R^c\ge2$, $\sum_{j\ge a+L,\,j\le j_0}\omega_j^2\le2\Gamma^{-4d-2}R^{4d(q+c)}\omega_a^2$. Let $x$ and $r$ be fixed, and sum over all $j$ with $t_j\ge\delta$. Every such $j$ is bad or lies in a run; a run $[a,b]$ begins at the smallest $j$ with $t_j\ge\delta$, or $a-1$ is bad; and $b=\infty$ or $b+1$ is bad. So
$$\sum_j\omega_j^2\le\underbrace{C(\Gamma,m)\Lambda^2}_{\text{first run}}+C(\Gamma,m)\sum_{j\ \beta\text{-bad}}\big(\omega_j^2+\omega_{j+1}^2\big)+2R^{C_0}\!\!\sum_{j\ \gamma\text{-bad}}\omega_j^2+\sum_{a-1\ \gamma\text{-bad}}\ \sum_{i=0}^{L-1}\omega_{a+i}^2+2\Gamma^{-4d-2}R^{4d(q+c)}\sum_j\omega_j^2 . \tag{6.1}$$
(Here $1+2R^{(2s+2c)(2d+1)}\le2R^{C_0}$ was used for the bad $j$ and the ends $b+1$ of runs.) We integrate (6.1) with respect to $\frac{dr}r$ on $[1,R)$ and $d\nu(x)$. The left side becomes $\int\int_\delta^\infty W_t^2\frac{dt}td\nu=\mathcal W$.

*β-bad $j$.* By (2.3) $\omega_j^2+\omega_{j+1}^2\le2R^{4m}W_t(x)^2$ for all $t\in J_j$, and $W_t^2<R^{10}\mathfrak b_t$ on a subset of $J_j$ of measure $\ge\sigma$. So the second term of (6.1) is $\le C(\Gamma,m)\int_0^\infty\mathfrak b_t(x)\frac{dt}t$, and by (4.1) it contributes at most $C(\Gamma,m)\int S_\nu^2d\nu$.

*γ-bad $j$.* There is an integer $k$ with $2^k\in(\frac12t_{j-3},t_{j+1})$ and $D(x,2^k)>2^{-d-1}\Gamma$. If $2^k\le t_j$, Lemma 1 with $T=t_j$ gives $\int1_{\{D(x,2^k)>2^{-d-1}\Gamma\}}\omega_j^2d\nu\le C_m\Gamma^{-1/2}G^*(t_j)$; there are at most $C(1+\ell)$ such $k$. If $t_j<2^k<t_{j+1}$, then $\omega_j^2\le R^{2s}W_{2^k}(x)^2$ and Lemma 1 with $T=2^k$ gives $C_mR^{2s}\Gamma^{-1/2}G^*(2^k)$. Sum over $j$ and integrate over $r$: $\int_1^R\sum_{j:\,rR^j\ge\delta}G^*(rR^j)\frac{dr}r=\int_\delta^\infty G^*\frac{dT}T\le C_m\mathcal W$, and $\sum_{2^k\ge\delta}G^*(2^k)\le C_m\mathcal W$. So the third term of (6.1) contributes at most $C_m(1+\ell)R^{C_0+2s}\Gamma^{-1/2}\mathcal W$. For the fourth term, if $a-1$ is γ-bad, the same $2^k$ are $<t_a\le t_{a+i}$, and Lemma 1 with $T=t_{a+i}$ gives at most $C_m(1+\ell)L\,\Gamma^{-1/2}\mathcal W$.

*Choice of the constants.* Let $m\geq s+2$ be so large that $\eta(C_0+2s+1)\le\frac14$ and $4d\eta(q+c)\le1$, $\eta=\frac4{m-d-1}$. Altogether
$$\mathcal W\le C(\Gamma,m)\Big(\Lambda^2\nu(\mathbb R^d)+\int S_\nu^2d\nu\Big)+C_m\big(\Gamma^{-1/4}+L(1+\log\Gamma)\Gamma^{-1/2}+\Gamma^{-1}\big)\mathcal W .$$
For $\Gamma$ large, depending on $d,s,\varphi$ only, the last term is $\le\frac12\mathcal W$, and $\mathcal W<\infty$. This proves Theorem K. $\square$

## 7. Proof of Corollary L, and remarks

**(a)** Let $\chi\in C_c^\infty((\frac12,2))$, $\chi\geq 0$, $\int\chi(\rho)\frac{d\rho}\rho=1$, $K_t(u)=K(u)\chi(\frac{|u|}t)$; $|T_{K,\delta}\nu-\int_\delta^\infty T_{K_t}\nu\frac{dt}t|\le C\Lambda$. Let $t'\le\frac t8$. Exchanging the names of $x$ and $z$ and using that $K_{t'}$ is odd,
$$\int T_{K_t}\nu\,T_{K_{t'}}\nu\,d\nu=\frac12\iiint\big[K_t(x-y)-K_t(z-y)\big]K_{t'}(x-z)\,d\nu^3,$$
which is at most $C\frac{t'}t\int t^{-s}\nu(B(x,3t))\,t'^{-s}\nu(B(x,2t'))\,d\nu(x)\le C\frac{t'}t\int W_tW_{t'}d\nu$ in modulus. For $\frac t8\le t'\le t$ the bound $C\int W_tW_{t'}d\nu$ is trivial. By Schur's test in the scales, $\int|T_{K,\delta}\nu|^2d\nu\le C\mathcal W+C\Lambda^2\nu(\mathbb R^d)$.
**(b)** $\mu$ has growth $CN$ ([A], Section 2). Apply Theorem K and (a) to $\nu=\mathbf 1_Q\mu$: $\int S_\nu^2d\nu\le N^2\mu(Q)$. This is (iv), and the testing condition of the $T1$ theorem ([A], Section 12 with erratum F6). $\square$

**Remarks.** 1. Where non-integrality is used: only in (5.2) and (5.3), as $|k-s|\ge2c$. For integer $s$ the argument shows that $H_t(x)$ is, at quiet scales, close to a projection, and that $W_t(x)$ grows or decays geometrically unless this projection has rank $s$. The scales with rank $s$ are those where $\nu$ is close to an $s$-plane around $x$. There $W_t$ need not be summable, and one needs a different quantity (averages with cancellation, or the Jones energy); also the absorption of the points of fast growth has to be done with this quantity. We have not carried this out.
2. The quantization is visible for closed subgroups of $\mathbb R^d$, for which $b_t\equiv0$: for $\mathbb Z\times0.1\mathbb Z$ in the plane the eigenvalues of $H_t(0)$ are $(0.02,0)$, $(0.99,0.00)$, $(1.00,0.95)$ for $t=0.03,\,0.2,\,0.8$ (`code_A5/check_identities.txt`, where (2.1), (2.2) are also checked numerically).
3. Theorem K also contains the case $0<s<1$ of [A], with a longer proof.

*What to attack first:* (2.2), (2.4); the exponent in Lemma 1 (d), $q+s=d+1$; Lemma 2, in particular that far masses are harmless when $D(x,t')\le\Gamma$; (5.1), the choice of sets of positive measure instead of single scales; (5.3), that $U_j$ is monotone although neighbouring blocks are not compared; the order of the constants: $\varrho,\sigma,m$, then $\Gamma$ and $R=\Gamma^\eta$, and that $C_0$ does not depend on $m$; the use of (5.4) beyond $L$ blocks and of Lemma 1 before.

## 8. Literature

After the proof was written down (06:33–06:37 PT): one web search and a look at [JNT] (arXiv:1612.04754), Sections 4–8. Theorem 1.1 there is the qualitative form of (iii)⇒(iv) for $s\notin\mathbb Z$ (with uniform constants, obtained by contradiction). Its proof passes to weak limits, which are $\varphi$-symmetric measures, and uses their structure (Section 4), a selection of cubes that are not dominated by others (Sections 6, 7), and the rectifiability of the support of the limit (Section 8). (iv)⇒(i) for all $s$ is due to Mateu, Prat and Verdera (see Jaye–Nazarov, arXiv:1507.08329, Appendix A); Corollary L (a) uses the same symmetrization. For non-integer $s$ Chousionis, Prat and Tolsa (IMRN 2016, no. 8, 2295–2319) showed that the Wolff energy is comparable to the square function of the differences $\frac{\mu(B(x,r))}{r^s}-\frac{\mu(B(x,2r))}{(2r)^s}$. A proof of [JNT], Theorem 1.1, without compactness was not found. Verdict: statement KNOWN; proof NEW AS FAR AS WE CAN TELL.

## 9. Proposed sheet text for N058 (LaTeX; to be added at the end of the text in [A4], Section 7, before "Idea for $s>1$"; there "Open" is to be replaced)

```latex
\textbf{Non-integer $s$, all dimensions.} For every non-integer $s\in(0,d)$ there is a short proof of (iii)$\Rightarrow$(iv)$\Rightarrow$(i) without compactness,
with the estimate
\[\int\int_0^\infty\Bigl(\frac{\nu(B(x,t))}{t^s}\Bigr)^2\frac{dt}t\,d\nu(x)\le C\Bigl(\int S_\nu^2\,d\nu+\Lambda^2\nu(\R^d)\Bigr).\]
It goes through the Wolff energy, so it is not of the kind that the authors ask for. \emph{Idea.} Let $W_t(x)$ be a smooth version of $\nu(B(x,t))t^{-s}$. Then
$t\,\partial_t\log W_t=\operatorname{tr}H_t-s$ with a matrix $H_t(x)\ge0$, and where the square function is small, every direction that $\nu$ has near $x$ at a smaller scale
is an eigenvector of $H_t$ with eigenvalue close to $1$. So the number of large eigenvalues does not decrease in $t$; it is a bounded integer, hence constant up to boundedly many scales,
and then $\operatorname{tr}H_t$ is close to an integer. As $s$ is not an integer, $W_t$ grows or decays geometrically.
Open, as direct implications: integers $s$ with $14\le s\le d-14$, $d\ge54$.
```

## 10. Times (PT, 22 December 2026)

06:16–06:27 the argument (found while looking for a substitute for positivity in the remaining pairs); 06:28 check of the identities; 06:28–06:31 this text; 06:31–06:35 re-reading as a referee, literature, Sections 8, 9.

---

# Errata after the audit (22 December 2026)

From `audit_hostile_A5.md`, Section 7, and `blind_reconstruction_A5.md`. The audited text has md5 0f88cce21c0b36e630a6e317fb546969; only this section was added. No proof changes.

1. **(K1) The estimate (1.1) is known** (Status; Section 8). [JNT], Theorem 3.1, together with (2.3) and the bounded overlap in (3.1) there, contains (1.1) for every finite measure of growth $s$, even without the term $\Lambda^2\nu(\mathbb R^d)$. So Theorem 1.1 of [JNT] is not only "the qualitative form". There the estimate is proved by contradiction, with weak limits (Lemma 7.2, Alternative 8.2). New is only the proof.
2. **(K2) Credit.** The trace argument at one scale, without compactness, for measures with positive and finite upper density: A. Ruiz de Villa, X. Tolsa, Indiana Univ. Math. J. 59 (2010), 115–130, arXiv:0812.2421, Lemmas 3 and 4; for the square function S. Mayboroda, A. Volberg, arXiv:0906.2666. A selection that removes fast growth: [JNT], Lemma 8.1 ("domination from above"). New as far as we can tell: the comparison of all scales through the integer $N_+$, without a condition on the density, and the form of the absorption (Lemma 1, Section 6).
3. **(K3) What stays open** (Status; Section 9; also `MAIN_READY_A5.txt`). Theorem K goes through (iv), so it does not answer the question of the source for any pair. Direct proofs are missing for all pairs, integer or not, in the open range of `AUDIT.md`: $d\ge52$, $s>13$, $d-s>13$, except some further settled pairs. For integers the first open ones are $d=54$, $20\le s\le34$. The sentences "For integers $14\le s\le d-14$, $d\ge54$, the question stays open" and "Open, as direct implications: integers …" are withdrawn.
4. **(K4) Constants.** Instead of "explicit constants" read "computable constants". The constant must tend to infinity when $s$ approaches an integer, at least like $1/\operatorname{dist}(s,\mathbb Z)$ (audit, Section 2; one check only).
5. **(K5) Small points.** Corollary L (b): $\mu$ is locally finite. Section 8: domination from above is Section 8 of [JNT]; the rectifiability of the support of the limit is used in Sections 5–8 there. Idea: instead of "faster than $t^{d-s}$" read "by more than the factor $\Gamma(T/t)^{d+1-s}$". The formulas called (3.1), (3.3), (3.4) in `code_A5/check_identities.py` are (2.1), (2.2) here.
6. **(K6) Section 9** is replaced by the text on the sheet N058 (Theorem 4).
7. **The $T1$ theorem in Corollary L (b).** Theorem 1.3 of X. Tolsa, Adv. Math. 164 (2001), assumes weak boundedness and a $BMO$ condition, not testing on cubes. Both follow from testing on cubes, growth and oddness: `blind_reconstruction_A5.md`, Section 7, step 3.
8. **A second proof.** `blind_reconstruction_A5.md`, Sections 1–5, is a complete and different proof of Theorem K: three alternatives for each pair $(x,t)$, no runs of scales, no lemma on points of fast growth.
