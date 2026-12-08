# Constructor A — planar Barker–Larman problem (N116 = P137-Q5)

First pass, 2026-12-08. All [proved] items are **unaudited**. Mechanism: Poncelet dynamics of the chord map, and bifurcation from
the resonant discs ($\beta/\pi=p/q$, $q$ even). Notation as in `NOTE.md` §2. Code in `code_A/`.

**Outcome.**
1. Rigorous structure theory: Prop 1 (coordinates), Thm A (first variation and its kernel), Prop 2 (BL Lemma 2 reproved, plus
   a difference cocycle), Thm C (quantitative lens count, so local uniqueness holds in finite-dimensional classes near $q$-odd discs).
2. An exact reduction of the ansatz $(K,R_{\pi/2}K)$ near $\sqrt2B$ to one functional equation, $P(v+w)=P(v-w)$ (Props 3–4). Its
   formal solution exists **to all orders** for every leading term $w_1$ (Prop 5: $Q(wg,w)$ is divisible by $w^2$ term by term; computer algebra checks this
   through $\delta^{11}$).
3. The exact linearisation (Prop 6). In $v$ it is a cohomological equation for a circle diffeomorphism with hyperbolic fixed points at the
   crossing points. So for fixed $w$ there are infinitely many solvability conditions, all invisible to every order in $\delta$.
4. Numerical counterexample candidates (§7): convex bodies with $\max_\theta|\ell_K(\theta)-\ell_K(\theta+\pi/2)|\le 2\cdot10^{-13}$
   while $\|\rho_K-\rho_{R_{\pi/2}K}\|_\infty$ is between 0.04 and 0.5. Similar candidates exist for $(K,-K)$ near $\frac{2}{\sqrt3}B$.
5. The gap is L*$_0$ (§8): the freedom in the $R$-odd part $w$ must fill the cokernel of item 3, a beyond-all-orders problem.

## 1. Notation (recalled)
$B$ is the closed unit disc. $\mathcal K$ is the set of convex bodies $K$ with $B\subset\operatorname{int}K$. Further:
- $u(\theta)=(\cos\theta,\sin\theta)$, $v(\theta)=(\sin\theta,-\cos\theta)$, $L_\theta=\{\langle x,u(\theta)\rangle=1\}$, $x(\theta,s)=u(\theta)+s\,v(\theta)$.
- $r_K$ and $\tilde r_K$ are the clockwise and counterclockwise distances from $u(\theta)$ to $\partial K$ along $L_\theta$, and $\ell_K=r_K+\tilde r_K$.
- $P_K(\theta)=x(\theta,r_K(\theta))$ and $Q_K(\theta)=x(\theta,-\tilde r_K(\theta))$ are the two endpoints of the chord.
- $\|\cdot\|_K$ is the gauge of $K$ (continuous and convex, with $\|x\|_K\le1$ iff $x\in K$), and $\rho_K$ is the radial function in the polar angle $\varphi$.
- The rotation number $\rho(\sigma)\in[0,1)$ of an orientation-preserving circle homeomorphism is normalised so that a rotation by $2\beta$ has $\rho=\beta/\pi$.

**Two-tangent fact.** Let $|x|>1$ with polar angle $\varphi$, and put $\alpha=\arccos(1/|x|)\in(0,\pi/2)$. Then $x$ lies on exactly two
tangent lines, namely $x=x(\varphi+\alpha,\tan\alpha)=x(\varphi-\alpha,-\tan\alpha)$. This follows from $|x(\theta,s)|^2=1+s^2$ and the fact that
the polar angle of $x(\theta,s)$ is $\theta-\arctan s$.

## 2. Coordinates and the chord map
**Proposition 1** [proved]. Let $K\in\mathcal K$.
(a) $r_K$ and $\tilde r_K$ are continuous and positive. $P_K$ and $Q_K$ are orientation-preserving homeomorphisms of $S^1$ onto $\partial K$.
(b) $\sigma_K:=P_K^{-1}\circ Q_K$ has the lift $\hat\sigma(\theta)=\theta+2\arctan\tilde r_K(\theta)\in(\theta,\theta+\pi)$. Moreover $r_K\circ\sigma_K=\tilde r_K$ and
$\hat\sigma^{-1}=\mathrm{id}-2\arctan r_K$. Hence $\ell_K=\tau(\hat\sigma-\mathrm{id})+\tau(\mathrm{id}-\hat\sigma^{-1})$ with $\tau(x)=\tan(x/2)$, and $\rho(\sigma_K)\in(0,\frac12)$.
(c) If $\partial K$ is a $C^k$ curve ($k\ge1$), then $r_K,\tilde r_K\in C^k$ and $\sigma_K$ is a $C^k$ diffeomorphism.
(d) For bounded measurable $\ell$, $T_\ell(\theta,r)=(\theta+2\arctan(\ell(\theta)-r),\ \ell(\theta)-r)$ is a homeomorphism of $S^1\times\mathbb R$ (if $\ell$ is
continuous) that preserves $d\theta\,dr$. Also $T_{\ell_K}(\theta,r_K(\theta))=(\sigma_K\theta,\ r_K(\sigma_K\theta))$.

*Proof.* (a) Fix $\theta$ and put $g(s)=\|x(\theta,s)\|_K$. This is convex in $s$, $g(0)<1$, and $g\to\infty$ as $|s|\to\infty$. So $\{g\le1\}=[-\tilde r(\theta),r(\theta)]$
with $r,\tilde r>0$, and $g$ is strictly increasing on $[r(\theta),\infty)$ with slope at least $(1-g(0))/r(\theta)$.
- Since $(1+\varepsilon)B\subset K$ for some $\varepsilon>0$, $r\ge\sqrt{(1+\varepsilon)^2-1}$.
- If $\theta_n\to\theta$, any limit point $s^*$ of $r(\theta_n)$ satisfies $\|x(\theta,s^*)\|_K=1$ (joint continuity) and $s^*>0$, so $s^*=r(\theta)$. Hence $r$ is continuous, and likewise $\tilde r$.
- $P_K$ is injective: by the two-tangent fact a point is the clockwise point of exactly one tangent line.
- $P_K$ is surjective: if $X\in\partial K$ and $X=x(\theta,s)$ with $s>0$, then $g(s)=1$, so $s=r(\theta)$.
- A continuous bijection of $S^1$ onto $\partial K$ is a homeomorphism. The lift of the polar angle $\theta-\arctan r(\theta)$ of $P_K$ gains $2\pi$ per
  turn, so $P_K$ has degree $+1$. The argument for $Q_K$ is the same, with polar angle $\theta+\arctan\tilde r(\theta)$.

(b) By the two-tangent fact, $Q_K(\theta)=x(\theta+2\arctan\tilde r(\theta),\tilde r(\theta))$. Since this point lies on $\partial K$, it is $P_K(\theta+2\arctan\tilde r(\theta))$.
This gives the formula for $\hat\sigma$ and $r\circ\sigma=\tilde r$. Symmetrically $P_K(\theta)=Q_K(\theta-2\arctan r(\theta))$. Then $\tilde r=\tau(\hat\sigma-\mathrm{id})$ and
$r=\tilde r\circ\sigma^{-1}=\tau(\mathrm{id}-\hat\sigma^{-1})$. Since $0<\hat\sigma-\mathrm{id}<\pi$, we get $\rho\le\frac12$. If $\rho=\frac12$, then $\sigma$ would have a 2-periodic
orbit, so $\hat\sigma^2(\theta)=\theta+2\pi$, which is impossible.

(c) The gauge is $C^k$ off $0$ and $\partial_sg>0$ at $s=r(\theta)$, so the implicit function theorem gives $r\in C^k$. Next, $P_K'=-v+r'v+ru$, hence
$\langle P_K',u(\theta)\rangle=r>0$. Put $\psi=\hat\sigma^{-1}$ and differentiate $\langle P_K(\theta),u(\psi(\theta))\rangle\equiv1$:
$\psi'\langle P_K,u'(\psi)\rangle=-\langle P_K',u(\psi)\rangle$. The right side is nonzero, because $P_K'$ spans the supporting line of $K$ at $P_K(\theta)$, whereas
$L_\psi$ meets $\operatorname{int}K$ at $u(\psi)$. Hence $\psi'\neq0$, and since $\psi$ is increasing, $\psi'>0$.

(d) $T_\ell=S\circ F$ with $F(\theta,r)=(\theta,\ell(\theta)-r)$ and $S(\theta,s)=(\theta+2\arctan s,s)$. Both preserve $d\theta\,dr$ by Fubini. The inverse is
$(\theta',s')\mapsto(\theta'-2\arctan s',\ \ell(\theta'-2\arctan s')-s')$. The last identity is (b). ∎

In plane terms, $T$ sends the point at clockwise distance $s$ on $L_\theta$ to the point at counterclockwise distance $\ell(\theta)-s$ on the same line, as
in BL's definition.

## 3. First variation (Theorem A)
**Theorem A** [proved].
(i) Let $K_t\in\mathcal K$ with $(t,\theta)\mapsto r_t:=r_{K_t}(\theta)$ of class $C^1$. Put $h=\partial_tr_t|_0$ and $\sigma=\sigma_{K_0}$. Then
$\partial_t\ell_{K_t}|_0=h+(h\circ\sigma)\sigma'=:L_\sigma h$.
(ii) Let $\sigma$ be an orientation-preserving $C^1$ circle diffeomorphism and $h\in C(S^1)$ with $L_\sigma h=0$.
- If $\rho(\sigma)\notin\mathbb Q$, or $\rho=p/N$ in lowest terms with $N$ odd, then $h\equiv0$.
- If $\rho=p/N$ with $N$ even, then $\ker L_\sigma\neq0$ iff $\sigma^N=\mathrm{id}$ on a nonempty open arc.

(iii) For the disc $\sec\beta\,B$, $\ker L_\sigma=\{h:h(\theta+2\beta)=-h(\theta)\}$. The Fourier multiplier is $1+e^{2im\beta}$. For $\beta=\pi p/q$ in lowest terms it
vanishes iff $q$ is even and $m\equiv q/2\pmod q$.

*Proof.* (i) By Prop 1, $\sigma_t^{-1}=\mathrm{id}-2\arctan r_t$ is $C^1$ in $(t,\theta)$, and so is $\sigma_t$.
- Differentiate $\tilde r_t=r_t\circ\sigma_t$ and $\sigma_t=\mathrm{id}+2\arctan\tilde r_t$ in $t$: $\dot{\tilde r}=h\circ\sigma+(r'\circ\sigma)\dot\sigma$ and $\dot\sigma=2\dot{\tilde r}/(1+\tilde r^2)$.
  So $\dot{\tilde r}\,(1-2(r'\circ\sigma)/(1+\tilde r^2))=h\circ\sigma$.
- Differentiate $r\circ\sigma=\tilde r$ in $\theta$ and use $\sigma'=1+2\tilde r'/(1+\tilde r^2)$: $\sigma'(1-2(r'\circ\sigma)/(1+\tilde r^2))=1$.
- Hence $\dot{\tilde r}=(h\circ\sigma)\sigma'$, and $\dot\ell=h+\dot{\tilde r}$.

(ii) $(h\circ\sigma)\sigma'\,d\theta$ is the measure $A\mapsto\mu(\sigma A)$, where $\mu=h\,d\theta$. So $L_\sigma h=0$ iff $\sigma_*\mu=-\mu$. Then $\sigma^2_*\mu=\mu$, and by uniqueness
of the Jordan decomposition $\sigma^2_*\mu^\pm=\mu^\pm$.
- *$\rho\notin\mathbb Q$.* $\sigma^2$ has irrational rotation number, so it is uniquely ergodic (Katok–Hasselblatt, *Introduction to the modern theory of dynamical
  systems*, Thm 11.2.9). Hence $\mu^\pm=c_\pm\nu$, and $\nu$ is also $\sigma$-invariant, being the unique $\sigma^2$-invariant probability. Then $\sigma_*\mu=\mu=-\mu$, so $\mu=0$.
- *$\rho=p/N$.* Every invariant probability of a circle homeomorphism with rational rotation number is supported on its periodic points (all
  non-periodic orbits are asymptotic to periodic ones; same reference, §11.2). The periodic points of $\sigma^2$ are periodic points of $\sigma$, and all have
  period exactly $N$. So $|\mu|$ is carried by $F=\mathrm{Fix}(\sigma^N)$, and $\sigma^N_*\mu=\mu$.
  - $N$ odd: $\sigma^N_*\mu=(-1)^N\mu=-\mu$, so $\mu=0$.
  - $N$ even, $h\ne0$: then $h\neq0$ on an open arc $J\subset\operatorname{supp}|\mu|\subset F$, so $\sigma^N=\mathrm{id}$ on $J$.
  - $N$ even, conversely: if $\sigma^N=\mathrm{id}$ on an open arc, choose a subarc $J$ with $J,\sigma J,\dots,\sigma^{N-1}J$ disjoint (points of $F$ have exact period $N$).
    Take $0\le h_0\in C_c(J)$, $h_0\not\equiv0$, and put $\mu=\sum_{j=0}^{N-1}(-1)^j\sigma^j_*(h_0d\theta)$. Then $\sigma_*\mu=-\mu+h_0d\theta-\sigma^N_*(h_0d\theta)=-\mu$, and $\mu$ has a
    continuous density because $\sigma\in C^1$.

(iii) Here $\sigma$ is the rotation by $2\beta$ and $\sigma'=1$. ∎

*Remark.* Theorem A is an infinitesimal statement only. $L_\sigma$ has no bounded inverse in general, and the rotation number of $\sigma_K$ is not
stable under perturbation.

## 4. Two bodies with the same tangent chords
**Proposition 2** [proved]. Let $K_1\neq K_2$ in $\mathcal K$ with $\ell_{K_1}=\ell_{K_2}=\ell$. Write $r_i,\sigma_i$ for their data, $Z=\{r_1=r_2\}$ and $U=S^1\setminus Z$.
1. $Z\neq\emptyset$, $\sigma_i^{\pm1}(Z)=Z$, $\sigma_1=\sigma_2$ on $Z$ (as lifts), and $P_{K_1}$ maps $Z$ homeomorphically onto $\partial K_1\cap\partial K_2$.
2. For $\theta\in U$: $\operatorname{sgn}(r_1-r_2)(\sigma_1\theta)=-\operatorname{sgn}(r_1-r_2)(\theta)$.
3. $\rho(\sigma_1)=\rho(\sigma_2)$.
4. $\rho=p/N$ with $N$ even and $N\ge4$. Every component $I$ of $U$ satisfies $\sigma_1^NI=I$, and $I,\dots,\sigma_1^{N-1}I$ are distinct components. In particular $U$,
   and hence $\partial K_1\cap\partial K_2$, has at least $N$ components (this is BL Lemma 2).
5. If $r_2\in C^1$, then $w=r_1-r_2$ satisfies $w(\sigma_1\theta)=-(1-c(\theta)\,r_2'(\eta))\,w(\theta)$ with $c=2/(1+\xi^2)\in(0,2]$. Here $\xi$ lies between $\tilde r_1(\theta)$ and
   $\tilde r_2(\theta)$, and $\eta$ between $\sigma_1\theta$ and $\sigma_2\theta$.

*Proof.*
1. Both bodies are star-shaped about $0$ with continuous radial functions. If their boundaries were disjoint, one would lie in the interior of
   the other, and its chords would be strictly shorter. If $X\in\partial K_1\cap\partial K_2$ and $X=x(\theta,s)$ with $s>0$, then $r_1(\theta)=s=r_2(\theta)$; the
   converse is clear. If $\theta\in Z$, then $\tilde r_1=\ell-r_1=\tilde r_2$ at $\theta$, so $\hat\sigma_1\theta=\hat\sigma_2\theta$ and $r_1(\sigma_1\theta)=\tilde r_1(\theta)=\tilde r_2(\theta)=r_2(\sigma_1\theta)$. The
   case of $\sigma_i^{-1}$ uses $\hat\sigma_i^{-1}=\mathrm{id}-2\arctan r_i$.
2. Suppose $r_1>r_2$ at $\theta$. Then $\tilde r_1<\tilde r_2$, so $Q_{K_1}(\theta)$ lies in the relative interior of $K_2\cap L_\theta$, which is contained in $\operatorname{int}K_2$.
   Since $Q_{K_1}(\theta)=x(\sigma_1\theta,r_1(\sigma_1\theta))$, we get $r_1(\sigma_1\theta)<r_2(\sigma_1\theta)$.
3. Along an orbit in $Z$ the lifts agree.
4. $U\neq\emptyset$ because the $P_{K_i}$ parametrise the boundaries. $U$ is open, $\sigma_1$-invariant and $\neq S^1$, so $\sigma_1$ permutes its components (open arcs).
   - Set $D=\{(\theta,s):s \text{ strictly between } r_1(\theta),r_2(\theta)\}$. In clockwise coordinates (a global chart of $\mathbb R^2\setminus B$),
     $D=(\operatorname{int}K_1\setminus K_2)\cup(\operatorname{int}K_2\setminus K_1)$.
   - By the plane description of $T$, a point of $\operatorname{int}K_1\setminus K_2$ at clockwise distance $s\in(r_2,r_1)$ on $L_\theta$ goes to the point at counterclockwise
     distance $\ell-s\in(\tilde r_1,\tilde r_2)$, which lies in $\operatorname{int}K_2\setminus K_1$, and symmetrically. With the same for $T^{-1}$, $T(D)=D$.
   - The components of $D$ are $D_I=\{\theta\in I,\ s \text{ between}\}$, one for each component $I$ of $U$, and $T$ permutes them. Since $T$ maps $\Gamma_1|_I$ onto
     $\Gamma_1|_{\sigma_1I}\subset\overline{D_{I'}}$ when $T(D_I)=D_{I'}$, we get $I'=\sigma_1I$.
   - $T$ preserves measure, so $|D_{\sigma_1^jI}|=|D_I|=\int_I|r_1-r_2|>0$ for all $j$, and these sets lie in $D$, which has finite measure. Hence
     $\sigma_1^kI=I$ for a minimal $k\ge1$.
   - $\sigma_1^k$ fixes the endpoints of $I$, so $\rho=p/N$ and $N\mid k$. Conversely $\sigma_1^N$ fixes both endpoints, so $\sigma_1^NI=I$, and therefore $k=N$.
   - By item 2, $N$ is even. Since $\rho<\frac12$ (Prop 1(b)), $N\ge4$.
5. From $r_i\circ\sigma_i=\ell-r_i$ we get $r_1\circ\sigma_1-r_2\circ\sigma_2=-w$. Write $r_1\circ\sigma_1-r_2\circ\sigma_2=w\circ\sigma_1+r_2'(\eta)(\sigma_1-\sigma_2)$, and
   $\sigma_1-\sigma_2=2(\arctan\tilde r_1-\arctan\tilde r_2)=-2w/(1+\xi^2)$. ∎

**Theorem C** [proved].
(a) If $\|r_K-\tan\beta\|_\infty\le\eta$, then $|\rho(\sigma_K)-\beta/\pi|\le\eta/\pi$.
(b) Let $\beta/\pi=p/q$ in lowest terms with $q$ odd, and let $K_1\ne K_2$ with $\ell_{K_1}=\ell_{K_2}$ and $\|r_{K_1}-\tan\beta\|_\infty\le\eta$. Then $\partial K_1\cap\partial K_2$ has at
least $\pi/(q\eta)$ components.
(c) If $\rho_{K_1}-\rho_{K_2}$ is a trigonometric polynomial of degree $\le d$ and $\|r_{K_1}-\tan\beta\|_\infty<\pi/(2dq)$ (with $q$ odd), then $\ell_{K_1}=\ell_{K_2}$ implies $K_1=K_2$.
(d) If $\ell_{K_1}=\ell_{K_2}$ and $\partial K_1\cap\partial K_2$ has at most 3 components, then $K_1=K_2$. Two distinct ellipses in $\mathcal K$ with equal $\ell$ would meet
in exactly 4 points, and both would satisfy $\sigma^4=\mathrm{id}$.

*Proof.*
(a) $\tilde r=r\circ\sigma$ is also within $\eta$ of $\tan\beta$, and $\arctan$ is 1-Lipschitz, so $|\hat\sigma(\theta)-\theta-2\beta|\le2\eta$. Iterate.
(b) By Prop 2, $\rho=p'/N$ with $N$ even. Since $q$ is odd, $p'/N\ne p/q$, so $1/(qN)\le|p'/N-p/q|\le\eta/\pi$.
(c) There are at most $2d$ common boundary points, so (b) applies.
(d) Prop 2(4) gives $N\ge4$, and two conics meet in at most 4 points. Poncelet's porism then gives $\sigma^4=\mathrm{id}$. ∎

So (LU) holds near $q$-odd discs in every class with a bounded number of boundary intersections. In a full $C^k$ ball it would contradict §7
if L* holds for even $q$ (NOTE §5).

## 5. Near a disc: exact identities
Fix $\beta$ and put $\rho_0=\tan\beta$. Let $R$ act on functions by $(f\circ R)(\theta)=f(\theta+2\beta)$. Set $A(s)=2\arctan(\rho_0+s)-2\beta=\kappa s+a_2s^2+O(s^3)$
with $\kappa=2\cos^2\beta$ and $a_2=-2\sin\beta\cos^3\beta$. Further $B_n(x)=\int_0^xA^n$ and $C(x)=xA(x)-B_1(x)$. For $K\in\mathcal K$ write $u=r_K-\rho_0$,
$\tilde u=\tilde r_K-\rho_0$ and $U=u\circ R$.

**Proposition 3** [proved].
(a) (Exact flux identity.) If $\partial K\in C^1$, then $\ell_K=2\rho_0+u+u\circ R+\Phi_K'$, where $\Phi_K(\theta)=\int_{\theta+2\beta}^{\hat\sigma_K(\theta)}u\,ds-C(\tilde u(\theta))$.
(b) (Lagrange series.) Let $u$ be holomorphic on $|\operatorname{Im}\theta|<\tau$ with $\sup|u|<\varepsilon_0(\beta,\tau)$. Then
$\tilde u=U+\sum_{n\ge1}\frac1{n!}\partial^{n-1}[A(U)^nU']$, with uniform convergence on $|\operatorname{Im}\theta|\le\tau/2$. Equivalently
$\Phi_K=P(u)\circ R+\mathrm{const}$ with $P(u):=\sum_{n\ge1}\frac1{n!}\partial^{n-1}[B_n(u)]$. In particular
$$\ell-2\rho_0=u+u\circ R+\big[\tfrac\kappa2(u^2)'+\tfrac{\kappa^2}6(u^3)''+\tfrac{a_2}3(u^3)'\big]\circ R+O(u^4).$$

(c) (Exact derivative.) Under the hypothesis of (b), let $\zeta_u(\theta)$ be the root near $\theta$ of $\zeta=\theta+A(u(\zeta))$. Then for every $h$ holomorphic on the same strip,
$$P'(u)h:=\tfrac{d}{d\varepsilon}P(u+\varepsilon h)\big|_0=\sum_{n\ge1}\tfrac1{n!}\partial^{n-1}[A(u)^nh]=\int_\theta^{\zeta_u(\theta)}h(s)\,ds .$$

*Proof.* (a) We have $\hat\sigma=\mathrm{id}+2\beta+A(\tilde u)$ and $\tilde u=u\circ\sigma$. Then
$\frac{d}{d\theta}\int_{\theta+2\beta}^{\hat\sigma}u=\tilde u(1+A'(\tilde u)\tilde u')-U$ and $\frac{d}{d\theta}C(\tilde u)=\tilde uA'(\tilde u)\tilde u'$. So $\Phi'=\tilde u-U$.

(b) $\zeta:=\hat\sigma-2\beta$ solves $\zeta=\theta+A(U(\zeta))$, and $\tilde u(\theta)=U(\zeta)$. Lagrange's theorem (Whittaker–Watson, *A Course of Modern Analysis*, §7.32)
applies with the hypothesis $|A(U(z))|<|z-\theta|=\tau/4$ on the circle. It holds once $\sup|A\circ U|<\tau/4$, and it gives the series and the uniqueness of the
root in the disc (the real root lies in it). Finally $\partial^{n-1}[A(U)^nU']=\partial^n[B_n(U)]$, so $\frac{d}{d\theta}P(U)=\tilde u-U=\Phi_K'$. The constant is fixed by comparing means.

(c) Since $B_n'=A^n$, differentiating the series term by term gives the middle expression. The Lagrange–Bürmann form of the same theorem gives
$F(\zeta_u(\theta))=F(\theta)+\sum_{n\ge1}\frac1{n!}\partial^{n-1}[A(u)^nF']$; apply it to a primitive $F$ of $h$. ∎

[numerical check of the third-order expansion, `code_A/check_expansion.py`: the remainders after orders 2 and 3 scale as $\varepsilon^3$ and $\varepsilon^4$.
For $\varepsilon=0.02,0.01,0.005$ they are $8.25\cdot10^{-6},1.03\cdot10^{-6},1.28\cdot10^{-7}$ and $2.92\cdot10^{-7},1.81\cdot10^{-8},1.13\cdot10^{-9}$.]

**Proposition 4** (reduction for $q=4$) [proved]. Let $\beta=\pi/4$, so $\rho_0=1$, $\kappa=1$, $a_2=-\frac12$, and $R$ is the shift by $\pi/2$. Let $K\in\mathcal K$ be centrally
symmetric with $C^1$ boundary, and put $K'=R_{\pi/2}K$. Then $\ell_K=\ell_{K'}$ iff $\Phi_K-\Phi_{K'}$ is constant. If $u$ is as in Prop 3(b), write $u=v+w$ with
$v=v\circ R$ (frequencies $\equiv0\bmod4$) and $w=-w\circ R$ (frequencies $\equiv2\bmod4$). Then
$$\ell_K=\ell_{K'}\iff Q(v,w):=P(v+w)-P(v-w)\equiv0,\qquad\text{and}\qquad K\neq K'\iff w\not\equiv0.$$
*Proof.* $u$ is $\pi$-periodic and $u_{K'}=u\circ R$. By Prop 3(a), $\ell_K-\ell_{K'}=\Phi_K'-\Phi_{K'}'$, because $u\circ R^2=u$. By (b),
$\Phi_K-\Phi_{K'}=P(u)\circ R-P(u\circ R)\circ R+c=P(v-w)-P(v+w)+c$, since $P$ commutes with $R$ and $R^2=\mathrm{id}$ on $\pi$-periodic functions. This difference is
$R$-odd, so the constant is $0$. ∎

The same computation with $g=-\mathrm{id}$ and $\beta=\pi/6$ gives the $(K,-K)$ ansatz. There the linear part does not vanish identically: it is invertible
on the odd frequencies $m\not\equiv3\pmod6$, where $|1+e^{im\pi/3}|=\sqrt3$.

## 6. Formal solutions of $Q(v,w)=0$ ($\beta=\pi/4$)
**Proposition 5.** Let $w_1$ be a smooth $R$-odd $\pi$-periodic function and $w=\delta w_1$.
(a) [proved] $v_2:=-\frac{a_2}{3\kappa}w_1^2-\frac\kappa4(w_1^2)'=\frac16w_1^2-\frac12w_1w_1'$ is $R$-even, and $Q(\delta^2v_2+O(\delta^4),\delta w_1)=O(\delta^5)$.
(b) [proved] $Q(v,-w)=-Q(v,w)$. So one may take $v$ even and $w$ odd in $\delta$, and then all even orders of $Q$ vanish identically.
(c) [proved] (Divisibility; formal solution to all orders.) Write $v=wg$. Then $Q(wg,w)=w^2\,G(g,w)$, where
$$G(g,w)=2\kappa g+N(g,w),\qquad N(g,w)=\sum_{n\ge1}\frac1{n!}\sum_{j\ge n+1,\ (n,j)\ne(1,2)}b_{n,j}\,\frac{\partial^{n-1}\!\big(w^j\,[(g+1)^j-(g-1)^j]\big)}{w^2},$$
with $B_n(x)=\sum_{j\ge n+1}b_{n,j}x^j$. Each summand of $N$ is a differential polynomial in $(g,w)$ containing at least one undifferentiated or differentiated factor of $w$,
and $G(-g,-w)=-G(g,w)$. Hence for every $w_1$ there is a unique formal series $g=\sum_{k\ge0}\delta^{2k+1}g_{2k+1}$, with each $g_{2k+1}$ a differential polynomial in $w_1$, such that
$G(g,\delta w_1)=0$ to all orders. So $v=\delta w_1g$ solves $Q(v,\delta w_1)=0$ to all orders. The first coefficient is $g_1=-\frac{2a_2w_1+3\kappa^2w_1'}{6\kappa}$,
which equals $(w_1-3w_1')/6$ at $\beta=\pi/4$, giving $v_2$ of (a).

(c$'$) [exact computer algebra, independent check of (c); `code_A/formal_jets.py`, `code_A/order5_symbolic.py`] Through $\delta^{11}$ the remainder after division by $w_1$ is
identically $0$. One coefficient is $v_4=-\frac{1}{72}w_1(w_1^3-4w_1^2w_1'+4w_1^2w_1''-3w_1^2w_1'''+7w_1w_1'^2-18w_1w_1'w_1''-9w_1'^3)$.

(d) [proved] (Crossing points.) If $(v,w)$ is a small analytic solution of $Q=0$ and $x_0$ is a simple zero of $w$ (with $|w''|\le C|w'(x_0)|$ near $x_0$), then $v(x_0)=0$. In the ansatz with exactly four crossing points,
$\sigma_K$ acts on $Z$ as the rotation by $\pi/2$, so $r_K=1$ on $Z$: the four common boundary points of $K$ and $R_{\pi/2}K$ lie on the circle $|x|=\sqrt2$.

*Proof of (a).*
- The order-$\delta^3$ part of $B_1(v+w)-B_1(v-w)$ is $2\kappa v_2w_1+\frac{2a_2}3w_1^3$.
- That of $\frac12\partial[B_2(v+w)-B_2(v-w)]$, where $B_2=\frac{\kappa^2}3x^3+O(x^4)$, is $\frac{\kappa^2}3(w_1^3)'$.
- For $n\ge3$, $B_n=O(x^{n+1})$ and the odd part in $w$ is $O(\delta^5)$.
- So $Q_3=2\kappa w_1\big[v_2+\frac{a_2}{3\kappa}w_1^2+\frac\kappa2w_1w_1'\big]=0$.

(b) is immediate.

(c) We have $(v+w)^j-(v-w)^j=2\sum_{i\text{ odd}}\binom ji v^{j-i}w^i=w^j[(g+1)^j-(g-1)^j]$ for $v=wg$. In $\partial^{n-1}(w^jH)$ with $j\ge n+1$, each Leibniz–Faà di Bruno term
distributes at most $n-1$ derivatives over the $j$ factors $w$, so at least $j-(n-1)\ge2$ factors stay undifferentiated. Hence each term is divisible by $w^2$.
The term $(n,j)=(1,2)$ equals $\frac\kappa2\cdot4g\,w^2$; every other term keeps at least one factor $w$ or a derivative of it after division.
Oddness follows from $Q(v,-w)=-Q(v,w)$. Order by order, $2\kappa g_m=-[N]_m$, where $[N]_m$ involves only $g_{m'}$ with $m'<m$. Finally,
$(n,j)=(1,3)$ contributes $\frac{2a_2}3w$ and $(n,j)=(2,3)$ contributes $\kappa^2w'$ to $N$ at order $\delta$.

(d) By (c) of Prop 3, $P(U)(\theta)=\int_\theta^{\zeta_U(\theta)}U-C(U(\zeta_U(\theta)))+c(U)$. Let $\theta_0=x_0-A(v(x_0))$, so that $\zeta_{v\pm w}(\theta_0)=x_0$. Then
$Q(\theta_0)=2\int_{\theta_0}^{x_0}w+c(v+w)-c(v-w)$. The $\theta$-dependent part of $Q$ is $R$-odd, so the constant is $R$-odd and hence $0$. Therefore $\int_{\theta_0}^{x_0}w=0$.
Since $w(x_0)=0\ne w'(x_0)$ and $|x_0-\theta_0|$ is small, this forces $x_0=\theta_0$, i.e. $A(v(x_0))=0$. For the second statement: $Z$ is a single $\sigma_K$-orbit, it is
$R$-invariant with 4 points, and $\hat\sigma_K(\theta_0)\in(\theta_0,\theta_0+\pi)$, so $\hat\sigma_K(\theta_0)=\theta_0+\pi/2$, $\tilde r_K(\theta_0)=1$ and $r_K=\tilde r_K\circ\sigma_K^{-1}=1$ on $Z$. ∎

So the solvability conditions at the zeros of $w$ (the crossing points) hold to all orders, and nothing has to be tuned. The $R$-even part vanishes at
the crossings, as the normal-form picture predicts: three $T$-invariant graphs $K$, $K'$ and a $D_4$-symmetric third body meet at a monkey saddle.

**Proposition 6** (the linearisation in $v$; obstruction for fixed $w$) [proved]. Let $(v,w)$ be small and analytic, with $w$ having only simple zeros.
Write $\zeta_\pm=\zeta_{v\pm w}$ and $\psi=\zeta_+\circ\zeta_-^{-1}$.
(a) $\partial_vQ(v,w)h=\int_{\zeta_-(\theta)}^{\zeta_+(\theta)}h$ and $\partial_wQ(v,w)k=\int_\theta^{\zeta_+(\theta)}k+\int_\theta^{\zeta_-(\theta)}k$.
(b) $\psi$ is a circle diffeomorphism with $\mathrm{Fix}(\psi)=\{w=0\}$. At $x_0\in\mathrm{Fix}(\psi)$, $\psi'(x_0)=\frac{1-a(v'-w')(x_0)}{1-a(v'+w')(x_0)}$ with $a=A'(v(x_0))>0$, so the fixed points are
hyperbolic, attracting and repelling alternately. Also $R\psi R^{-1}=\psi^{-1}$.
(c) If $\partial_vQ\,h=f$ with $h\in C^\infty$, then $H=\int h$ solves $H\circ\psi-H=\tilde f:=f\circ\zeta_-^{-1}$. Hence on every arc $J$ between consecutive fixed points the
$\psi$-invariant function $S_f(x)=\sum_{n\in\mathbb Z}\tilde f(\psi^nx)$ is constant. The range of $\partial_vQ$ in $C^\infty$ therefore has infinite codimension: every
$\psi$-invariant smooth function on $J$ equals $S_f$ for some $f$ supported in $J$.

*Proof.* (a) is Prop 3(c). (b) $\psi(x)=x$ iff $x-A((v+w)(x))=x-A((v-w)(x))$, iff $w(x)=0$, because $A$ is strictly increasing. The derivative follows from
$\zeta_\pm^{-1}=\mathrm{id}-A(v\pm w)$. The symmetry follows from $(v\pm w)\circ R=v\mp w$ and $\zeta_{u\circ R}=R^{-1}\zeta_uR$.
(c) For $x\in J$, $\psi^nx$ tends to the attracting endpoint $p_+$ as $n\to+\infty$ and to the repelling endpoint $p_-$ as $n\to-\infty$, geometrically fast. The
sum telescopes to $H(p_+)-H(p_-)$. Given an invariant $\phi$, take a smooth $\chi\ge0$ supported in a fundamental domain neighbourhood with $\sum_n\chi\circ\psi^n\equiv1$ on $J$, and
put $\tilde f=\phi\chi$. ∎

*Reading.* For fixed $w$ the $v$-equation has infinitely many solvability conditions, one function on the orbit circle $J/\psi$ per arc. Prop 5(c) says
they are invisible to every order in $\delta$. Since $\psi$ is $O(\delta)$-close to the identity, for analytic data the oscillatory part of $S_f$ is of size
$e^{-c/\delta}$ [heuristic]. This is the same structure as separatrix splitting, and it matches the Gevrey-type growth below. So an exact solution is expected
to need the freedom in the $R$-odd part $w$ [heuristic; Prop 6 is a statement about the linearisation only]. The numerical solutions of §7 do use this
freedom: their modes $m\equiv2\pmod4$ beyond $m=2$ are free.

**Growth** [numerical]. For $w_1=\sin2\theta$, $\sup|v_{2k}|=0.590,\ 0.722,\ 3.71,\ 37.5,\ 602$ for $k=1,\dots,5$ (ratios $1.2,5.1,10.1,16.1$). These ratios grow roughly like $k^2$,
and $v_{2k}$ has derivative order $2k-1$, so this looks like Gevrey-1 divergence in $\delta$ of the simplest family $w=\delta\sin2\theta$. If so, an exact
solution cannot be analytic in $\delta$ along that family. This is consistent with Prop 6, and one must use the free $R$-odd corrections $w_3,w_5,\dots$.

## 7. Numerics [numerical — evidence only]
**Method** (`code_A/sym_newton.py`). The body is $\rho(\varphi)=\sum_{m\le M}c_m\cos m\varphi$, which is symmetric in the $x$-axis. For the $q=4$ runs only even $m$ survive
(up to $10^{-16}$), so the body is symmetric in both axes. Then:
- $\ell$ is computed by solving $\varphi+\arccos(1/\rho(\varphi))=\theta$ by Newton, and $\ell(\theta)=r(\theta)+r(-\theta)$ with $r=\sqrt{\rho^2-1}$ at that $\varphi$.
- The unknowns are $c_m$ for $m\ne q/2$, with $c_{q/2}=\delta$ fixed. The equations are the cosine coefficients of $\ell$ at $m\not\equiv0\pmod s$, imposed up to $3M$.
- Solver: Gauss–Newton with a central-difference Jacobian and smoothness-weighted minimum-norm steps, with continuation in $\delta$.

Lessons from the solver:
- A complex-step Jacobian fails, because complex $\arccos$ is not step-safe.
- Imposing only $M$ rows gives rough spurious solutions.

**Independent check** (`code_A/verify_direct.py`). For 720–1440 values of $\theta$, the two roots of $\rho(\varphi)\cos(\varphi-\theta)=1$ are found by bracketing
plus Brent, and the chord length is the distance between the two boundary points. This uses no Poncelet parametrisation and no symmetry. The table lists
$\max_\theta|\ell(\theta)-\ell(\theta+2\pi/s)|$ from this check.

| ansatz | disc | $\delta=c_{q/2}$ | $M$ | $\max|\ell(\theta)-\ell(\theta+\frac{2\pi}s)|$ | $\max|\rho_K-\rho_{gK}|$ | $\min\rho$ | $\min(\rho^2+2\rho'^2-\rho\rho'')$ |
|---|---|---|---|---|---|---|---|
| $g=R_{\pi/2}$, $s=4$ | $\sqrt2B$ | 0.02 | 24 | $1.6\cdot10^{-14}$ | 0.040 | 1.394 | 1.84 |
| | | 0.04 | 24 | $9.3\cdot10^{-15}$ | 0.080 | 1.375 | 1.69 |
| | | 0.08 | 24 | $3.1\cdot10^{-15}$ | 0.159 | 1.338 | 1.42 |
| | | 0.20 | 32 | $6.7\cdot10^{-15}$ | 0.400 | 1.237 | 0.74 |
| | | 0.25 | 32 | $2.2\cdot10^{-13}$ | 0.499 | 1.200 | 0.52 |
| $g=-\mathrm{id}$, $s=2$ | $\frac2{\sqrt3}B$ | 0.02 | 30 | $4.2\cdot10^{-14}$ | 0.040 | 1.135 | 1.10 |
| | | 0.04 | 30 | $3.0\cdot10^{-12}$ | 0.080 | 1.117 | 0.89 |

The last column positive means $K$ is convex. $\min\rho>1$ means $B\subset\operatorname{int}K$. The range of $\ell$ is $[2,2.0275]$ for $\delta=0.2$. Coefficients are in
`code_A/coeffs_*.npy`, each under 400 bytes.

- **Truncation** ($q=4$). Degree $M=4,6,8,12$ leaves residual $\approx C\delta^{M+1}$. For $M=4$ it is $6.1\cdot10^{-9}$ and $6.2\cdot10^{-6}$ at $\delta=0.02,0.08$; for $M=6$,
  $1.0\cdot10^{-11}$ and $1.8\cdot10^{-7}$; for $M=8$, $4\cdot10^{-15}$ and $1.1\cdot10^{-9}$; for $M=12$, $6\cdot10^{-14}$ at $\delta=0.08$. This is consistent with Prop 5.
  The solution set is a manifold: the Jacobian has singular values near $10^{-10}$, and the free modes $m\equiv2\pmod4$ drift with the starting point.
- **Poncelet structure** (`code_A/poncelet_check.py`). $\sigma_K^4\ne\mathrm{id}$: $\max|\sigma^4-\mathrm{id}|$ is $4.2\cdot10^{-3}$ at $\delta=0.04$ and $0.11$ at $\delta=0.2$. $\sigma^{-4}+2\pi-\mathrm{id}$ has one sign,
  with double zeros at the four lines $0,\frac\pi2,\pi,\frac{3\pi}2$ through $\partial K\cap\partial(R_{\pi/2}K)$. So $\rho(\sigma_K)=\frac14$ and there is a single parabolic
  4-periodic orbit, which is the case $N=4$ of Prop 2.
- **Fixed $w$ versus free $w$** (`code_A/fixed_w_test.py`, logs `code_A/fixedw_free{0,1}.log`). This test uses the cw-distance parametrisation $r_K=1+v+w$, which is the
  setting of Props 4–6. $v$ has modes $0,4,\dots,4K$ (cos and sin). Either $w=\delta\sin2\theta$ exactly ("fixed"), or $w$ additionally has free modes $6,10,\dots,4K+2$ ("free").
  The equations are all modes $\equiv2\pmod4$ of $\ell$ below $12K+8$, solved by least squares, so the system is overdetermined in both cases. Results, as $\max|\hat\ell_m|$:

  | $\delta$ | fixed, $K=12$ | fixed, $K=16$ | $e^{-\pi^2/(4\delta)}$ | free, $K=12$ |
  |---|---|---|---|---|
  | 0.05 | $1.2\cdot10^{-17}$ | $1.3\cdot10^{-17}$ | $3\cdot10^{-22}$ | $1.9\cdot10^{-15}$ (not converged) |
  | 0.10 | $6.5\cdot10^{-11}$ | $5.8\cdot10^{-11}$ | $1.9\cdot10^{-11}$ | $1.8\cdot10^{-13}$ |
  | 0.15 | $1.9\cdot10^{-7}$ | $1.8\cdot10^{-7}$ | $7.2\cdot10^{-8}$ | $1.3\cdot10^{-12}$ |
  | 0.20 | $1.2\cdot10^{-5}$ | $1.2\cdot10^{-5}$ | $4.4\cdot10^{-6}$ | $7.4\cdot10^{-11}$ |
  | 0.25 | $1.3\cdot10^{-4}$ | | $5.2\cdot10^{-5}$ | $3.0\cdot10^{-11}$ |
  | 0.30 | $5.8\cdot10^{-4}$ | | $2.7\cdot10^{-4}$ | |

  - For fixed $w$ the residual does not decrease with $K$: it is a plateau, not truncation. Its level is $(2\text{–}3.4)\,e^{-\pi^2/(4\delta)}$ over $\delta\in[0.1,0.3]$.
  - This is the size predicted by Prop 6. Here $\psi\approx\mathrm{id}+2\kappa w$, which is close to the time-one map of $2\delta\sin2\theta\,\partial_\theta$, with orbit time
    $t=\frac1{4\delta}\ln\tan\theta$ on the arc $(0,\frac\pi2)$. Shifting the contour to $\arg\tan\theta=\pm\frac\pi2$ bounds the first Fourier mode in $t$ of the orbit sum
    $S_f$ by $e^{-2\pi\cdot\pi/(8\delta)}=e^{-\pi^2/(4\delta)}$ [heuristic].
  - With $w$ free, the residual is smaller by factors of 360 at $\delta=0.1$, about $10^5$ at $\delta=0.15$–$0.2$ and $4\cdot10^6$ at $\delta=0.25$. It is truncation-limited (top modes $\sim10^{-9}$–$10^{-7}$). In the $\rho$-parametrisation
    with degree 32 it reaches $6.7\cdot10^{-15}$ at $\delta=0.2$ (table above), about $10^{9}$ times below the fixed-$w$ obstruction.
  - So, numerically, the obstruction of Prop 6 is real, and the freedom in $w$ removes at least its first two orbit-Fourier modes at $\delta=0.2$; the second is about
    $e^{-\pi^2/(2\delta)}\approx2\cdot10^{-11}$ there. This is evidence for L*$_0$, not a proof.
- **High precision** (`code_A/hp_newton.py`, 40–50 digits, rows up to $m<128$). This run is meant to tell an exact solution, whose residual would keep
  decreasing with $M$, from an obstruction, which would make it stall. The first run at $\delta=0.08$ stalled at $9\cdot10^{-16}$ ($M=16$), $6\cdot10^{-17}$ ($M=24$) and $10^{-16}$ ($M=32$, not
  converged), with only linear convergence caused by the regularisation (`code_A/hp_sweep_run1.log`). A rerun with weaker regularisation was
  unstable: the residual oscillated between $10^{-11}$ and $10^{-5}$ (`code_A/hp_sweep.log`). Both runs are **inconclusive**. The system solved there is underdetermined,
  with free modes $m\equiv2\pmod4$. By Prop 6, a decisive test needs a formulation that resolves the cokernel; a plain residual-versus-$M$ plot cannot do it.

**What the numerics show and do not show.** Approximate counterexample pairs exist with defect at or below $10^{-13}$ (double precision), on convex
bodies far from the disc ($|\rho_K-\rho_{R_{\pi/2}K}|$ up to 0.5). The fixed-$w$ test shows that the leading exponentially small obstructions are visible at moderate $\delta$
and are cancelled by the free modes. Obstruction modes below about $10^{-15}$, for example orbit-Fourier modes $j\ge3$ at $\delta=0.2$, of size $\approx e^{-3\pi^2/(4\delta)}$, would still be invisible.
The numerics prove nothing.

## 8. The missing lemma and evidence
**Lemma L*** [to prove]. There are $\delta_0>0$ and, for $0<\delta<\delta_0$, real-analytic $\pi$-periodic functions $w_\delta$ ($R$-odd, $w_\delta=\delta\sin2\theta+o(\delta)$) and
$v_\delta$ ($R$-even, $O(\delta^2)$) such that $P(v_\delta+w_\delta)=P(v_\delta-w_\delta)$. In the exact form of Prop 4: there is a centrally symmetric analytic $K\in\mathcal K$ near $\sqrt2B$
with $\Phi_K-\Phi_{R_{\pi/2}K}$ constant and $K\ne R_{\pi/2}K$.

L* ⟹ (CE$_{1/4}$): $(K,R_{\pi/2}K)$ is a counterexample, and the answer to Problem 5 is **yes**. Convexity and $B\subset\operatorname{int}K$ are automatic for small $\delta$.

**Smallest missing lemma L*$_0$** [to prove]. Take a solution $(v,w)$ of $Q=0$ up to an error $E$, and the cokernel of $\partial_vQ(v,w)$ from Prop 6(c), namely the non-constant
$\psi$-invariant functions on one arc $J$, modulo symmetry. The induced map
$$k\ \longmapsto\ \big[S_{\partial_wQ(v,w)k}\big]\in C^\infty(J/\psi)/\mathbb R,\qquad k\ R\text{-odd},$$
should be onto, with a right inverse whose loss of derivatives and analyticity width is bounded uniformly along a Newton scheme. Prop 5(c) handles
the part of $E$ seen to all orders in $\delta$. L*$_0$ for analytic data, together with a convergent Newton scheme of Nash–Moser or Ovsyannikov type,
gives L*.

- *For L*.*
  - Formal solvability holds to all orders and for every $w_1$ (Prop 5c), so there is no obstruction visible to any order in $\delta$.
  - Parameter count: the cokernel is one function on the orbit circle $J/\psi$, and the freedom is one function, namely the $R$-odd $w$ on an arc of length $\pi/2$.
  - [proved, formal expansion] By Taylor expansion of Prop 6(a), $\partial_wQ\,k=\kappa^2w^2k'+\big[\tfrac{4a_2}3w^2+\tfrac{\kappa^2}2(w^2)'\big]k+O(\delta^4)$ on the formal solution. This is a first-order operator in $k$ whose
    coefficient vanishes to second order at the crossing points. It reaches oscillations of $S$ at orbit frequency $j$ through modes of $k$ near spatial
    frequency $\asymp j/\delta$. Those modes carry an exponentially small weight, matching the exponentially small obstruction [heuristic].
  - The numerics give machine-precision solutions for $\delta$ up to 0.2–0.25, and for a second resonance ($q=6$, $(K,-K)$).
  - [numerical] The obstruction for fixed $w$ is visible, at $\approx3e^{-\pi^2/(4\delta)}$, as predicted by Prop 6. Freeing $w$ lowers the defect by 2.5 to 9 orders of magnitude below it;
    the smaller gains come from truncation-limited runs (§7). So the free modes really do cancel a nonzero obstruction; the near-zero residuals are not
    an artefact of an obstruction too small to see.
- *Against L*.*
  - For fixed $w$ the problem is obstructed (Prop 6), and the simplest formal family appears to diverge (§6).
  - In dynamical terms, $T_\ell^4$ is near the identity, with a monkey-saddle web through the parabolic 4-periodic orbit. An exact solution means that one
    heteroclinic connection does not split. For analytic maps this generically fails by an exponentially small amount, and the functional parameter
    $\ell$ must cancel a whole splitting function.
  - No result is known that guarantees this surjectivity.
- *Routes.*
  1. Prove L*$_0$ by a Melnikov-type computation of $S_{\partial_wQ\,k}$ for $k$ of frequency $\asymp1/\delta$ in the near-identity normal form. Then run a Newton scheme
     on a scale of analytic strips in the spirit of the three-dimensional preprint cited in NOTE §3.
  2. Reversibility: with symmetry in both axes, $T_\ell$ is reversible, and one could look for the connection among symmetric orbits. This reduces the
     splitting function by a symmetry, but does not remove it.
  3. A computer-assisted proof via interval Newton–Kantorovich at moderate $\delta$, where the obstruction is not tiny. This needs a square formulation in
     which the cokernel of Prop 6 is explicitly parametrised.

## 9. Ledger (constructor A)
- [proved, unaudited] Prop 1, Thm A, Prop 2, Thm C, Prop 3(a)–(c), Prop 4, Prop 5(a)–(d) (formal solution to all orders), Prop 6 (fixed-$w$ obstruction).
- [exact computer algebra, unaudited] Prop 5(c$'$), an independent check of 5(c) through order $\delta^{11}$.
- [numerical] Third-order expansion check; numerical counterexample candidates (§7 table, direct verification); truncation law $\delta^{M+1}$; Poncelet
  structure; growth of the simplest formal series; fixed-$w$ plateau $\approx3e^{-\pi^2/(4\delta)}$ versus free-$w$ defects $10^{2.5}$–$10^{9}$ times smaller.
- [heuristic] Exponentially small size of the Prop 6 obstruction, and the parameter count in §8.
- [failed] Complex-step Jacobian; imposing only $M$ rows (rough spurious solutions); both high-precision sweeps (inconclusive).
- [to prove] L*$_0$, and hence L* (§8).
