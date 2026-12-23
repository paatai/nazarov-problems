Curated by Paata Ivanisvili

# Constructor A — packing-cantor-sums-2 (N191 / P058-Q4)

Packing measure of $C_a+C_b$: an exact density formula, reduction of the question to typical points, a scaling law for
almost every dilation, and Baire genericity of positivity (including Liouville ratios).

Started 2026-12-21 22:24 PT. Version 1: time at the end of the file.

**Status: PARTIAL.** The question itself (is $P^{d_a+d_b}(C_a+C_b)>0$ for every pair with $d_a+d_b<1$ and
$\log b/\log a\notin\mathbb Q$) is **not** settled, and no explicit pair is decided. What is proved:

- **Theorem 1 and Corollary 2** (every pair, every dilation $\lambda$, no condition on the ratio): the packing measure of
  $C_a+\lambda C_b$ is absolutely continuous with respect to the natural measure $\nu^\lambda$, with density exactly
  $1/\Theta^s_*(\nu^\lambda,\cdot)$, at most $4^{1+s}\lambda^{d_b}$. Hence $P^s(C_a+C_b)=0$ if and only if the lower $s$-density of
  $\mu_a*\mu_b$ is infinite at almost every point, i.e. the overlap multiplicity tends to infinity at almost every point: the
  question is decided by $\nu$-typical points alone. The proof is short (uniform lower density on the support plus both halves
  of the density theorem); its point for N191 is the necessity, which the sheet does not record and which an Orponen-type
  construction (controlling typical points only) needs. A sharper inequality, $P^s\llcorner K_\lambda\le\lambda^{d_b}F_\infty\nu^\lambda$ with the
  limit $F_\infty$ of normalised packing measures of deep pieces (Proposition 3.1), is what the next theorem uses.
- **Theorem 3** (every pair, every dilation): a zero–one law. The normalised lower density of the natural measure of the pieces of
  $C_a+C_b$ converges, for almost every point, to one constant $c^*\in(0,\infty]$ as the generation of the piece tends to
  infinity; $P^s(C_a+C_b)>0$ if and only if $c^*<\infty$.
- **Theorem 4** (irrational ratio, $s<1$): for Lebesgue-a.e. $\lambda>0$, $P^s(C_a+\lambda C_b)=F^*\lambda^{d_b}$ with one constant
  $F^*=F^*(a,b)>0$, and the lower density of $\nu^\lambda$ is almost everywhere **constant**, equal to $\lambda^{-d_b}/F^*$.
- **Theorem 5** (Baire category): for every $a$, the set of $b$ with $P^{d_a+d_b}(C_a+C_b)>0$ is comeager in
  $\{b:d_a+d_b<1\}$. So together with the known almost-everywhere statement, exceptional $b$ form a set that is both Lebesgue null
  and meager. **Corollary 6:** for every $a$ there are comeager many $b$ with irrational, very Liouville ratio for which the
  correlation ratio $r^{-s}C_\nu(r)$ is unbounded and nevertheless $P^s(C_a+C_b)>0$.

Not claimed: positivity for any explicitly given pair; positivity for every irrational ratio or for a Diophantine class;
a pair with $P^s(C_a+C_b)=0$ and irrational ratio.

---

## Claims (self-contained)

**Setting.** $0<a,b<\frac12$, $C_a=\{(1-a)\sum_{j\ge0}\omega_ja^j:\omega_j\in\{0,1\}\}$, $\mu_a$ = law of $(1-a)\sum_j\omega_ja^j$ with
i.i.d. fair bits, $d_a=\log2/\log(1/a)$, and the same for $b$; $s=d_a+d_b$. For $\lambda>0$ put $K_\lambda=C_a+\lambda C_b$ and
$\nu^\lambda$ = law of $x+\lambda y$ with $x\sim\mu_a$, $y\sim\mu_b$ independent; $\nu=\nu^1=\mu_a*\mu_b$. Balls are closed;
$\Theta^s_*(\nu,z)=\liminf_{r\to0}\nu(B(z,r))/(2r)^s$; $P^s$ is the packing measure with the normalisation
$P^s_\delta(F)=\sup\sum_i(2r_i)^s$ over disjoint balls $B(x_i,r_i)$, $x_i\in F$, $2r_i\le\delta$ (Mattila, *Geometry of sets and measures
in Euclidean spaces*, §5.10). $1/\infty:=0$.

**Theorem 1.** Let $0<a,b<\frac12$, $s=d_a+d_b\le1$, $\lambda>0$. Then for every Borel set $B\subset\mathbb R$
$$P^s\bigl((C_a+\lambda C_b)\cap B\bigr)=\int_B\frac{d\nu^\lambda(z)}{\Theta^s_*(\nu^\lambda,z)},\qquad\text{and}\qquad
\frac1{\Theta^s_*(\nu^\lambda,z)}\le4^{1+s}\lambda^{d_b}\ \text{ for }\nu^\lambda\text{-a.e. }z .$$
Consequently $P^s(C_a+\lambda C_b)>0$ if and only if $\Theta^s_*(\nu^\lambda,z)<\infty$ for a set of $z$ of positive $\nu^\lambda$-measure.

**Corollary 2 (typical points decide).** For $n\ge0$ let $\mathcal Q_n$ be the rectangles $f_{a,u}[0,1]\times f_{b,v}[0,1]$ with
$|u|=n$, $|v|=k(n):=\min\{k:b^k\le a^n\}$, and for $p\in C_a\times C_b$ let $M_n(p)$ be the number of $Q\in\mathcal Q_n$ with
$\operatorname{dist}(\Pi Q,\Pi p)\le a^n$, $\Pi(x,y)=x+y$. For every pair with $s\le1$:
$P^s(C_a+C_b)=0$ if and only if $M_n(p)\to\infty$ as $n\to\infty$ for $\mu_a\times\mu_b$-almost every $p$.

**Theorem 3 (zero–one law for deep pieces).** Let $0<a,b<\frac12$, $s=d_a+d_b\le1$ and $\lambda>0$. For $n,m\ge0$ put
$\lambda_{n,m}=\lambda b^m/a^n$. For $p=(x,y)\in C_a\times C_b$ with digit expansions $x=(1-a)\sum_{i\ge0}\omega_ia^i$,
$y=(1-b)\sum_{k\ge0}\omega'_kb^k$, let $x^{(n)}=(1-a)\sum_{i\ge0}\omega_{n+i}a^i$, $y^{(m)}=(1-b)\sum_{k\ge0}\omega'_{m+k}b^k$ and
$$h_{n,m}(p)=\lambda_{n,m}^{d_b}\,\Theta^s_*\bigl(\nu^{\lambda_{n,m}},\,x^{(n)}+\lambda_{n,m}y^{(m)}\bigr)$$
(the normalised lower density of the natural measure of the piece of generation $(n,m)$ containing $p$, at the position of $p$ in
it). There is a constant $c^*\in[4^{-1-s},\infty]$ such that:
(i) $h_{n,m}(p)$ is nonincreasing in $n$ and in $m$, and $h_{n,m}(p)\to c^*$ as $n,m\to\infty$ for $\mu_a\times\mu_b$-a.e. $p$;
(ii) $\lambda_{n,m}^{-d_b}P^s(K_{\lambda_{n,m}})\to1/c^*$ as $n,m\to\infty$;
(iii) $P^s(C_a+\lambda C_b)>0$ if and only if $c^*<\infty$.
The constant $c^*$ depends on $\lambda$ only through its orbit $\{\lambda a^ib^j:i,j\in\mathbb Z\}$.

**Theorem 4 (dilations).** Let $\log a/\log b\notin\mathbb Q$ and $s<1$. There is a constant $F^*=F^*(a,b)\in(0,4^{1+s}]$ such that for
Lebesgue-almost every $\lambda>0$: $P^s(C_a+\lambda C_b)=F^*\lambda^{d_b}$, $P^s\llcorner K_\lambda=F^*\lambda^{d_b}\nu^\lambda$, and
$\Theta^s_*(\nu^\lambda,z)=\lambda^{-d_b}/F^*$ for $\nu^\lambda$-a.e. $z$. Moreover the set
$\mathcal B=\{\lambda>0:P^s(C_a+\lambda C_b)=0\}$ is Lebesgue null, invariant under $\lambda\mapsto\lambda a^ib^j$ $(i,j\in\mathbb Z)$, and
either empty or dense in $(0,\infty)$.

**Theorem 5 (Baire category).** Let $0<a<\frac12$ and let $b^*(a)$ be defined by $d_a+d_{b^*(a)}=1$. The set
$$\mathcal G_a=\{b\in(0,b^*(a)):\ P^{d_a+d_b}(C_a+C_b)>0\}$$
is comeager in $(0,b^*(a))$ (it contains a dense $G_\delta$); it also has full Lebesgue measure (known, Theorem A of
`paper/packing-cantor-sums`).

**Corollary 6 (Liouville ratios).** For every $a\in(0,\frac12)$ there is a comeager (in particular dense and nonempty) set of
$b\in(0,b^*(a))$ such that, with $\alpha=\log a/\log b$: $\alpha\notin\mathbb Q$,
$\limsup_{q\to\infty}q^{-1}\log(1/\|q\alpha\|)=\infty$, the correlation ratio is unbounded along $r=a^n$, that is,
$\sup_{n}a^{-ns}C_\nu(a^n)=\infty$ with $\nu=\mu_a*\mu_b$ and $C_\nu(r)=(\nu\times\nu)\{|z-z'|\le r\}$, and nevertheless
$P^{d_a+d_b}(C_a+C_b)>0$.

---

## Claim ledger

| claim | tag |
|---|---|
| Theorem 1: $P^s\llcorner K_\lambda=\Theta^s_*(\nu^\lambda,\cdot)^{-1}\nu^\lambda$, density $\le4^{1+s}\lambda^{d_b}$ | [proved] |
| Corollary 2: $P^s(C_a+C_b)=0\iff M_n\to\infty$ at $\eta$-a.e. point | [proved] |
| Theorem 3: zero–one law for the lower densities of deep pieces; $P^s>0\iff c^*<\infty$ | [proved] |
| Theorem 4: scaling law and constant lower density for a.e. $\lambda$; bad set null, group-invariant, empty or dense | [proved] |
| Theorem 5: positivity for comeager many $b$ | [proved] (uses the verified transversality lemmas of the paper) |
| Corollary 6: very Liouville ratios with $\sup_nE(a^n)=\infty$ and $P^s>0$ | [proved] (uses Prop. 6.4 of the first target, verified) |
| Positivity for an explicit irrational pair, or for every irrational pair | not proved (§6) |
| A pair with irrational ratio and $P^s=0$ | not found; §6 gives a heuristic reason why the known mechanisms cannot give one [heuristic] |

---

## 1. Notation, facts used

$\eta=\mu_a\times\mu_b$, $E=C_a\times C_b$, $\Pi_\lambda(x,y)=x+\lambda y$; so $K_\lambda=\Pi_\lambda(E)$, $\nu^\lambda=(\Pi_\lambda)_*\eta$.
For a word $u\in\{0,1\}^n$ put $x_u=(1-a)\sum_{i<n}u_ia^i$ (left endpoint of the level-$n$ interval of $C_a$), and
$y_v=(1-b)\sum_{k<m}v_kb^k$ for $v\in\{0,1\}^m$. Write $f_i(x)=ax+i(1-a)$, $i\in\{0,1\}$, and $\tau_t(x)=x+t$.
Since $a^{d_a}=b^{d_b}=\frac12$: $2^{-n}=(a^n)^{d_a}$ and $2^{-m}=(b^m)^{d_b}$.

(D1) *Density, upper half* (Lemma 2.3 of `paper/packing-cantor-sums/main.tex`, proved there; Mattila Thm 6.11): if $\mu$ is a finite Borel measure,
$F$ a set and $\Theta^s_*(\mu,x)<L$ for all $x\in F$, then $\mu^*(F)\le L\,P^s(F)$.

(D2) *Density, lower half* (Mattila Thm 6.11): if $\mu$ is a finite Borel measure, $F$ is Borel and $\Theta^s_*(\mu,x)>L$ for all
$x\in F$, then $\mu(F)\ge L\,P^s(F)$. *Proof.* Let $U\supset F$ be open. For $k\ge1$ let $F_k$ be the set of $x\in F$ with
$\operatorname{dist}(x,\mathbb R\setminus U)>1/k$ and $\mu(B(x,r))\ge L(2r)^s$ for all $0<2r\le1/k$. Then $F_k\uparrow F$, and the $F_k$ are Borel ($x\mapsto\mu(B(x,r))$ is upper semicontinuous for closed balls). Every
disjoint family of balls $B(x_i,r_i)$ with $x_i\in F_k$ and $2r_i\le1/k$ lies in $U$, so
$\sum_i(2r_i)^s\le L^{-1}\sum_i\mu(B(x_i,r_i))\le L^{-1}\mu(U)$; hence $P^s(F_k)\le P^s_0(F_k)\le L^{-1}\mu(U)$. Since $P^s$ is a measure on Borel
sets, $P^s(F)=\lim_kP^s(F_k)\le L^{-1}\mu(U)$; take the infimum over $U$ (outer regularity of $\mu$). ∎

(D3) *Differentiation* (Mattila Thm 2.12): if $\pi,\mu$ are finite Borel measures on $\mathbb R$ and $\pi\ll\mu$ with density $f$,
then $\pi(B(z,r))/\mu(B(z,r))\to f(z)$ as $r\to0$ for $\mu$-a.e. $z$.

(D4) $P^s$ is an outer measure for which Borel sets are measurable, and $P^s(g(F))=\rho^sP^s(F)$ for a similarity $g$ of ratio $\rho$.

(D5) For a finite Borel measure $\mu$ the function $\Theta^s_*(\mu,\cdot)$ is Borel, and the lower limit may be taken over rational
$r$, because $r\mapsto\mu(B(x,r))$ is right-continuous (closed balls); see the proof of Lemma 4.4 of the paper.

**Lemma 1.1 (uniform finiteness).** For all $\lambda>0$, $P^s(K_\lambda)\le P^s_0(K_\lambda)\le4^{1+s}\lambda^{d_b}$.

*Proof.* Let $z=x+\lambda y\in K_\lambda$, $x\in C_a$, $y\in C_b$, and $0<r\le\min(1,2\lambda)$. Let $n$ be minimal with $a^n\le r/2$
and $k\ge0$ minimal with $b^k\le r/(2\lambda)$. Then $a^n>ar/2$ (as $n\ge1$), and $b^k>br/(2\lambda)$ (if $k\ge1$ by minimality; if
$k=0$ because $1>b\ge br/(2\lambda)$). The rectangle $Q$ of generation $(n,k)$ containing $(x,y)$ has
$\Pi_\lambda(Q)$ an interval of length $a^n+\lambda b^k\le r$ containing $z$, so $\Pi_\lambda(Q)\subset B(z,r)$ and
$$\nu^\lambda(B(z,r))\ge\eta(Q)=2^{-n-k}=(a^n)^{d_a}(b^k)^{d_b}\ge\Bigl(\frac{ar}2\Bigr)^{d_a}\Bigl(\frac{br}{2\lambda}\Bigr)^{d_b}
=\frac{r^s}{4\cdot2^s\lambda^{d_b}} .$$
If $B(z_i,r_i)$ are disjoint, $z_i\in K_\lambda$, $2r_i\le\delta\le\min(1,2\lambda)$, then
$\sum_i(2r_i)^s\le2^s\cdot4\cdot2^s\lambda^{d_b}\sum_i\nu^\lambda(B(z_i,r_i))\le4^{1+s}\lambda^{d_b}$. ∎

## 2. Sub-invariance of the packing measure under the two scalings

Put $\pi_\lambda(B)=P^s(K_\lambda\cap B)$ for Borel $B$ (a finite measure by Lemma 1.1 and (D4)), and normalise
$$\rho_\lambda:=\lambda^{-d_b}\pi_\lambda,\qquad F(\lambda):=\rho_\lambda(\mathbb R)=\lambda^{-d_b}P^s(K_\lambda)\le4^{1+s}.\tag{2.1}$$

**Lemma 2.1.** For every $\lambda>0$,
$$\rho_\lambda\le\tfrac12\bigl[(f_0)_*\rho_{\lambda/a}+(f_1)_*\rho_{\lambda/a}\bigr],\qquad
\rho_\lambda\le\tfrac12\bigl[\rho_{\lambda b}+(\tau_{\lambda(1-b)})_*\rho_{\lambda b}\bigr],$$
$$\nu^\lambda=\tfrac12\bigl[(f_0)_*\nu^{\lambda/a}+(f_1)_*\nu^{\lambda/a}\bigr],\qquad
\nu^\lambda=\tfrac12\bigl[\nu^{\lambda b}+(\tau_{\lambda(1-b)})_*\nu^{\lambda b}\bigr].$$
In particular $F(\lambda)\le F(\lambda/a)$ and $F(\lambda)\le F(\lambda b)$. Moreover $F(\lambda)\ge\frac12F(\lambda/a)$ and
$F(\lambda)\ge\frac12F(\lambda b)$.

*Proof.* Since $C_a=f_0(C_a)\cup f_1(C_a)$, $K_\lambda=\bigcup_i\bigl(aC_a+i(1-a)+\lambda C_b\bigr)=\bigcup_if_i(K_{\lambda/a})$.
By countable subadditivity and (D4), for Borel $B$,
$\pi_\lambda(B)\le\sum_iP^s\bigl(f_i(K_{\lambda/a}\cap f_i^{-1}B)\bigr)=a^s\sum_i\pi_{\lambda/a}(f_i^{-1}B)$. Multiply by $\lambda^{-d_b}$ and use
$\lambda^{-d_b}a^s(\lambda/a)^{d_b}=a^{d_a}=\frac12$. Since $C_b=bC_b\cup(bC_b+1-b)$, $K_\lambda=K_{\lambda b}\cup\bigl(K_{\lambda b}+\lambda(1-b)\bigr)$,
hence $\pi_\lambda\le\pi_{\lambda b}+(\tau_{\lambda(1-b)})_*\pi_{\lambda b}$, and $\lambda^{-d_b}(\lambda b)^{d_b}=b^{d_b}=\frac12$. For $\nu^\lambda$ write
$x=ax'+i(1-a)$ with $i$ a fair bit and $x'\sim\mu_a$ independent, so $x+\lambda y=f_i(x'+(\lambda/a)y)$; and $y=by'+i(1-b)$, so
$x+\lambda y=(x+\lambda by')+i\lambda(1-b)$. Total masses give the first two inequalities for $F$. For the last two:
$K_\lambda\supset f_0(K_{\lambda/a})$ gives $P^s(K_\lambda)\ge a^sP^s(K_{\lambda/a})$, i.e. $F(\lambda)\ge\lambda^{-d_b}a^s(\lambda/a)^{d_b}F(\lambda/a)=\frac12F(\lambda/a)$;
and $K_\lambda\supset K_{\lambda b}$ gives $F(\lambda)\ge b^{d_b}F(\lambda b)=\frac12F(\lambda b)$. ∎

**Iteration.** Fix an infinite word $w$ in the letters $\mathsf A,\mathsf B$ with infinitely many of each. Reading $w$ from the left,
$\mathsf A$ replaces the current dilation $\lambda'$ by $\lambda'/a$, $\mathsf B$ replaces it by $\lambda'b$. After the first $N$ letters,
with $n$ letters $\mathsf A$ and $m$ letters $\mathsf B$, the dilation is $\lambda_N=\lambda b^m/a^n$, and $n,m\to\infty$ as $N\to\infty$. For
$u\in\{0,1\}^n$, $v\in\{0,1\}^m$ put $\phi_{u,v}(z)=a^nz+x_u+\lambda y_v$. Then $K_\lambda=\bigcup_{u,v}\phi_{u,v}(K_{\lambda_N})$, and for a family
$(\sigma_{\lambda'})_{\lambda'>0}$ of finite measures define
$$\mathcal T_N\sigma:=2^{-n-m}\sum_{|u|=n,|v|=m}(\phi_{u,v})_*\sigma_{\lambda_N}.$$

**Lemma 2.2.** $\rho_\lambda\le\mathcal T_1\rho\le\mathcal T_2\rho\le\cdots$, $\nu^\lambda=\mathcal T_N\nu$ for every $N$, and
$\mathcal T_N\rho(\mathbb R)=F(\lambda_N)$; so $F(\lambda)\le F(\lambda_1)\le F(\lambda_2)\le\cdots\le4^{1+s}$.

*Proof.* Two identities: $\phi_{u,v}\circ f_i=\phi_{ui,v}$, because $a^n(az+i(1-a))+x_u=a^{n+1}z+x_{ui}$; and
$\phi_{u,v}\circ\tau_{\lambda_N(1-b)}=\phi_{u,v1}$ (with $\phi_{u,v}=\phi_{u,v0}$ on the unshifted piece), because $a^n\lambda_N(1-b)=\lambda b^m(1-b)$ and
$y_{v1}=y_v+(1-b)b^m$, $y_{v0}=y_v$. Hence applying the corresponding inequality of Lemma 2.1 to $\rho_{\lambda_N}$ inside $\mathcal T_N\rho$ gives
$\mathcal T_N\rho\le\mathcal T_{N+1}\rho$ (push-forwards and sums preserve $\le$); the case $N=0$ ($\mathcal T_0\rho=\rho_\lambda$) is the first
inequality. The equalities for $\nu^\lambda$ are the same with equality. Masses: $2^{-n-m}\cdot2^{n+m}F(\lambda_N)$. The bound is (2.1). ∎

## 3. Proof of Theorem 1, and the sharp comparison

**Proof of Theorem 1.** *Absolute continuity.* By the proof of Lemma 1.1, $\nu^\lambda(B(z,r))\ge r^s/(4\cdot2^s\lambda^{d_b})$ for every
$z\in K_\lambda$ and $0<r\le\min(1,2\lambda)$; so $\Theta^s_*(\nu^\lambda,z)\ge L_0:=4^{-1-s}\lambda^{-d_b}$ for **every** $z\in K_\lambda$. For a Borel set
$G\subset K_\lambda$ and every $L<L_0$, (D2) gives $\nu^\lambda(G)\ge L\,P^s(G)$. Hence $\pi_\lambda:=P^s\llcorner K_\lambda$ satisfies
$\pi_\lambda\le L_0^{-1}\nu^\lambda=4^{1+s}\lambda^{d_b}\nu^\lambda$; in particular $\pi_\lambda=f\nu^\lambda$ with a Borel density $0\le f\le4^{1+s}\lambda^{d_b}$.

*Identification of the density.* Let $\pi=\pi_\lambda=f\nu^\lambda$. Note $P^s(G)=\pi(G)$ for Borel $G\subset K_\lambda$.
(a) $\Theta^s_*(\pi,z)=1$ for $\pi$-a.e. $z$: for $L<1$ the Borel set $G=\{z\in K_\lambda:\Theta^s_*(\pi,z)<L\}$ satisfies
$\pi(G)\le L\,P^s(G)=L\,\pi(G)$ by (D1), so $\pi(G)=0$; for $L>1$, $G=\{z\in K_\lambda:\Theta^s_*(\pi,z)>L\}$ satisfies
$\pi(G)\ge L\pi(G)$ by (D2), so $\pi(G)=0$. (b) By (D3), for $\nu^\lambda$-a.e. $z$ with $f(z)>0$,
$\Theta^s_*(\pi,z)=\liminf_r\frac{\pi(B(z,r))}{\nu^\lambda(B(z,r))}\cdot\frac{\nu^\lambda(B(z,r))}{(2r)^s}=f(z)\,\Theta^s_*(\nu^\lambda,z)$
(a product of a convergent factor with positive limit and a second factor; both sides may be $\infty$). By (a),
$f(z)\Theta^s_*(\nu^\lambda,z)=1$ for $\nu^\lambda$-a.e. $z\in\{f>0\}$. (c) For $L<\infty$ let $G=\{z\in K_\lambda:f(z)=0,\Theta^s_*(\nu^\lambda,z)<L\}$. By
(D1), $\nu^\lambda(G)\le L\,P^s(G)=L\int_Gf\,d\nu^\lambda=0$. So $\Theta^s_*(\nu^\lambda,\cdot)=\infty$ $\nu^\lambda$-a.e. on $\{f=0\}$. Hence
$f=1/\Theta^s_*(\nu^\lambda,\cdot)$ $\nu^\lambda$-a.e., which is Theorem 1. ∎

(When $P^s(K_\lambda)=0$, e.g. for rational ratios, the formula says $\Theta^s_*(\nu^\lambda,\cdot)=\infty$ $\nu^\lambda$-a.e.; this also
follows from (D1) alone.)

**Proposition 3.1 (sharp comparison).** Let $w$ be a word as in §2 and $F_\infty:=\lim_NF(\lambda_N)$ (a nondecreasing limit, by
Lemma 2.2). Then
$$\rho_\lambda\le\mathcal T_N\rho\le F_\infty\,\nu^\lambda\quad\text{for every }N,\qquad\text{i.e.}\qquad P^s\llcorner K_\lambda\le\lambda^{d_b}F_\infty\,\nu^\lambda .\tag{3.1}$$

*Proof.* By Lemma 2.2 the measures $\mathcal T_N\rho$ increase and have masses $\le4^{1+s}$; so $\sigma(B):=\lim_N\mathcal T_N\rho(B)$ defines a finite
Borel measure (monotone convergence for the countable additivity), and $\|\sigma-\mathcal T_N\rho\|=\sigma(\mathbb R)-\mathcal T_N\rho(\mathbb R)\to0$
in total variation. On the other hand, let $h:\mathbb R\to\mathbb R$ be bounded and $1$-Lipschitz. The signed measure
$\kappa=\rho_{\lambda_N}-F(\lambda_N)\nu^{\lambda_N}$ has total mass $0$, is supported on $K_{\lambda_N}\subset[0,1+\lambda_N]$, and $\kappa=\kappa^+-\kappa^-$ with
$\kappa^+(\mathbb R)=\kappa^-(\mathbb R)\le F(\lambda_N)$; for an $\ell$-Lipschitz $g$ on $[0,1+\lambda_N]$ therefore
$|\int g\,d\kappa|\le F(\lambda_N)\,\ell\,(1+\lambda_N)$. Applying this with $g=h\circ\phi_{u,v}$, which is $a^n$-Lipschitz, and averaging over $(u,v)$,
$$\Bigl|\int h\,d\mathcal T_N\rho-F(\lambda_N)\int h\,d\nu^\lambda\Bigr|
\le F(\lambda_N)\,a^n(1+\lambda_N)\le4^{1+s}\,(a^n+\lambda b^m)\longrightarrow0,$$
where we used $\nu^\lambda=\mathcal T_N\nu$ and $a^n\lambda_N=\lambda b^m$. So $\mathcal T_N\rho\to F_\infty\nu^\lambda$ weakly, while $\mathcal T_N\rho\to\sigma$ in
total variation. Hence $\sigma=F_\infty\nu^\lambda$, and $\rho_\lambda\le\mathcal T_N\rho\le\sigma$. ∎

The point of (3.1), compared with the bound $4^{1+s}\lambda^{d_b}$ of Theorem 1, is the sharp constant: if $F(\lambda)=F_\infty$, then both
sides of (3.1) have the same mass and (3.1) is an equality. This is used in Theorem 4. (The monotone comparison with the family of
all dilations plays the role of the uniqueness of the self-similar measure in the argument of Peres–Simon–Solomyak for
self-similar sets, where the family is a single set.)

**Corollary 2.** By Theorem 1 with $\lambda=1$, $P^s(C_a+C_b)=0$ iff $\Theta^s_*(\nu,z)=\infty$ for $\nu$-a.e. $z$, i.e. iff
$\Theta^s_*(\nu,\Pi p)=\infty$ for $\eta$-a.e. $p$. So it suffices to show that for every $p$:
$\Theta^s_*(\nu,\Pi p)<\infty\iff\liminf_nM_n(p)<\infty$. By (4.3) of the paper (first target, `constructor_A.md` (4.1)):
$\nu(B(\Pi p,a^n))\le a^{ns}M_n(p)$ and $\nu(B(\Pi p,3a^n))\ge\frac12a^{ns}M_n(p)$. If $M_{n_i}(p)\le L$ for $n_i\to\infty$, then
$\nu(B(\Pi p,a^{n_i}))/(2a^{n_i})^s\le2^{-s}L$, so $\Theta^s_*(\nu,\Pi p)\le2^{-s}L$. Conversely, if $\nu(B(\Pi p,r_i))\le Lr_i^s$ with
$r_i\to0$, choose $n_i$ with $3a^{n_i}\le r_i<3a^{n_i-1}$; then
$\frac12a^{n_is}M_{n_i}(p)\le\nu(B(\Pi p,r_i))\le L3^sa^{-s}a^{n_is}$, so $M_{n_i}(p)\le2\cdot3^sa^{-s}L$. ∎

## 3b. Proof of Theorem 3 (zero–one law)

Put $\theta_{\lambda'}(z)=\lambda'^{d_b}\Theta^s_*(\nu^{\lambda'},z)$ for $z\in K_{\lambda'}$; by the proof of Theorem 1, $\theta_{\lambda'}\ge4^{-1-s}$ on
$K_{\lambda'}$. Let $z_{n,m}(p)=x^{(n)}+\lambda_{n,m}y^{(m)}\in K_{\lambda_{n,m}}$, so $h_{n,m}(p)=\theta_{\lambda_{n,m}}(z_{n,m}(p))$, a Borel function of $p$ by
(D5). Since $x^{(n)}=ax^{(n+1)}+\omega_n(1-a)$ and $y^{(m)}=by^{(m+1)}+\omega'_m(1-b)$,
$$z_{n,m}(p)=f_{\omega_n}(z_{n+1,m}(p)),\qquad z_{n,m}(p)=z_{n,m+1}(p)+\omega'_m\lambda_{n,m}(1-b).\tag{3.2}$$

*Monotonicity.* By Lemma 2.1, $\nu^{\lambda'}\ge\frac12(f_i)_*\nu^{\lambda'/a}$ for $i=0,1$; so $\nu^{\lambda'}(B(f_i(z'),r))\ge\frac12\nu^{\lambda'/a}(B(z',r/a))$
for $z'\in K_{\lambda'/a}$, hence $\Theta^s_*(\nu^{\lambda'},f_i(z'))\ge\frac12a^{-s}\Theta^s_*(\nu^{\lambda'/a},z')$. Multiplying by
$\lambda'^{d_b}=a^{d_b}(\lambda'/a)^{d_b}$ and using $\frac12a^{-s}a^{d_b}=\frac12a^{-d_a}=1$: $\theta_{\lambda'}(f_i(z'))\ge\theta_{\lambda'/a}(z')$. In the
same way $\nu^{\lambda'}\ge\frac12(\tau_{j\lambda'(1-b)})_*\nu^{\lambda'b}$ ($j=0,1$) and $\lambda'^{d_b}=2(\lambda'b)^{d_b}$ give
$\theta_{\lambda'}(z'+j\lambda'(1-b))\ge\theta_{\lambda'b}(z')$. With $\lambda'=\lambda_{n,m}$ and (3.2): $h_{n+1,m}(p)\le h_{n,m}(p)$ and
$h_{n,m+1}(p)\le h_{n,m}(p)$ for every $p$.

*Constant limit.* So $h_\infty(p):=\lim_{n,m\to\infty}h_{n,m}(p)$ exists in $[4^{-1-s},\infty]$, and $h_\infty=\inf_{n\ge n_0,m\ge m_0}h_{n,m}$ for every
$(n_0,m_0)$. Since $h_{n,m}$ for $n\ge n_0$, $m\ge m_0$ is a function of the digits $\omega_i$ ($i\ge n_0$) and $\omega'_k$ ($k\ge m_0$)
only (the numbers $\lambda_{n,m}$ are deterministic), $h_\infty$ is measurable with respect to these digits for every $(n_0,m_0)$. Under
$\mu_a\times\mu_b$ the digits are independent, so by Kolmogorov's zero–one law $h_\infty$ is almost everywhere equal to a constant $c^*$.
This is (i). The digits beyond $(n,m)$ are again independent fair bits, so $h_{n,m}$ has under $\mu_a\times\mu_b$ the law of
$\theta_{\lambda_{n,m}}$ under $\nu^{\lambda_{n,m}}$, and Theorem 1 gives $\int h_{n,m}^{-1}\,d\eta=\lambda_{n,m}^{-d_b}P^s(K_{\lambda_{n,m}})=F(\lambda_{n,m})$. Since
$0\le h_{n,m}^{-1}\le4^{1+s}$, bounded convergence gives (ii).

*(iii).* If $c^*=\infty$, then $h_{0,0}=\infty$ a.e., i.e. $\Theta^s_*(\nu^\lambda,\cdot)=\infty$ $\nu^\lambda$-a.e., so $P^s(K_\lambda)=0$ by Theorem 1. If
$c^*<\infty$, then $F(\lambda_{n,m})>0$ for some $n,m$ by (ii), and $F(\lambda)\ge2^{-n-m}F(\lambda_{n,m})$ by Lemma 2.1; so
$P^s(K_\lambda)=\lambda^{d_b}F(\lambda)>0$. Finally, for $\lambda'=\lambda_{i,j}$ the numbers $\lambda'_{n,m}=\lambda_{n+i,m+j}$ run through a cofinal part of
the family for $\lambda$, so $c^*(\lambda')=c^*(\lambda)$; this covers $\lambda'=\lambda a^{-i}b^j$, $i,j\ge0$, and by symmetry (interchanging the roles
of $\lambda$ and $\lambda'$) all $\lambda a^ib^j$, $i,j\in\mathbb Z$. ∎

*Remarks.* (1) By Theorem 4, $c^*(\lambda)=1/F^*$ for almost every $\lambda$, and then already $h_{0,0}=c^*$ a.e. (2) For rational
$\log b/\log a$, $P^s(C_a+C_b)=0$ and so $c^*(1)=\infty$.

## 4. Proof of Theorem 4 (almost every dilation)

Let $\ell_a=\log(1/a)$, $\ell_b=\log(1/b)$, $\ell_a/\ell_b\notin\mathbb Q$, $s<1$.

**Step 1: $F$ is Borel.** By Theorem 1, $F(\lambda)=\lambda^{-d_b}\int_E\Theta^s_*(\nu^\lambda,\Pi_\lambda p)^{-1}\,d\eta(p)$. For fixed $r$ the function
$(\lambda,p)\mapsto\nu^\lambda(B(\Pi_\lambda p,r))=\eta\{p':|\Pi_\lambda p'-\Pi_\lambda p|\le r\}$ is upper semicontinuous (closed condition, continuous in
$(\lambda,p,p')$; reverse Fatou), hence Borel; by (D5), $\Theta^s_*(\nu^\lambda,\Pi_\lambda p)$ is Borel in $(\lambda,p)$; Tonelli gives the claim.

**Step 2: $F=F^*$ a.e.** Put $\tilde F(u)=F(e^u)$. By Lemma 2.1, $\tilde F(u)\le\tilde F(u+\ell_a)$ and $\tilde F(u)\le\tilde F(u-\ell_b)$, so
$\tilde F(u)\le\tilde F(u+t)$ for all $t$ in the semigroup $S=\{i\ell_a-j\ell_b:i,j\ge0\}$, which is dense in $\mathbb R$ since
$\ell_a/\ell_b\notin\mathbb Q$: the numbers $i\ell_a$ mod $\ell_b$, $i\ge1$, are dense in $[0,\ell_b)$, so for every $\epsilon>0$ the set
$S$ contains elements $t_1\in(0,\epsilon)$ and $t_2\in(-\epsilon,0)$, and their nonnegative multiples are $\epsilon$-dense in $\mathbb R$. Let $c\in\mathbb R$ and
$A=\{u:\tilde F(u)>c\}$; so $A+t\subset A$ for $t\in S$. Suppose $A$ and its complement $A'$ both have positive measure. Let
$u_1$ be a density point of $A$, $u_0$ a density point of $A'$, and let $\theta\in(0,\frac14)$. For small $\epsilon$,
$|A\cap B(u_1,\epsilon)|\ge(1-\theta)2\epsilon$ and $|A'\cap B(u_0,\epsilon)|\ge(1-\theta)2\epsilon$. Choose $t\in S$ with
$|u_1+t-u_0|\le\theta\epsilon$. Then $A\supset(A\cap B(u_1,\epsilon))+t$, a set of measure $\ge(1-\theta)2\epsilon$ contained in
$B(u_0,(1+\theta)\epsilon)$. So $|A\cap B(u_0,(1+\theta)\epsilon)|+|A'\cap B(u_0,(1+\theta)\epsilon)|\ge4(1-\theta)\epsilon>2(1+\theta)\epsilon$, a contradiction.
Hence $\{\tilde F>c\}$ is null or co-null for every $c$, so $\tilde F$ is a.e. equal to a constant $F^*\in[0,4^{1+s}]$.

**Step 3: $F^*>0$.** It suffices that $P^s(K_\lambda)>0$ for a set of $\lambda$ of positive measure. This is known (Peres–Simon–Solomyak,
Israel J. Math. 117 (2000), projection theorem applied to $C_a\times C_b$); here is the short proof. Let $0<\lambda_0<\lambda_1$. With the
difference variables $A,B$ of the first target (§1 there; $\nu^\lambda(\{|z-z'|\le r\})$ for independent $z,z'\sim\nu^\lambda$ equals $\mathbb P(|A+\lambda B|\le r)$,
$(1-2a)a^J\le|A|\le a^J$, $(1-2b)b^K\le|B|\le b^K$, $J,K$ independent with $\mathbb P(J=j)=\mathbb P(K=j)=2^{-j-1}$),
$$\int_{\lambda_0}^{\lambda_1}C_{\nu^\lambda}(r)\,d\lambda=\mathbb E\,\bigl|\{\lambda\in[\lambda_0,\lambda_1]:|A+\lambda B|\le r\}\bigr| .$$
If $|B|\ge r$, the set has length $\le2r/|B|$ and is empty unless $|A|\le(\lambda_1+1)|B|$, i.e. unless $a^J\le C_1b^K$; the
contribution is at most $\sum_{k:b^k\ge r}2^{-k}\frac{2r}{(1-2b)b^k}\mathbb P(a^J\le C_1b^k)\le C\sum_{k:b^k\ge r}2^{-k}\frac r{b^k}(b^k)^{d_a}
=Cr\sum_{b^k\ge r}(b^k)^{s-1}\le C'r^s$, because $s<1$. If $|B|<r$, then $|A|\le(\lambda_1+1)r$; since $J,K$ are independent, this has
probability $\le C r^{d_a}r^{d_b}=Cr^s$. So $\int_{\lambda_0}^{\lambda_1}r^{-s}C_{\nu^\lambda}(r)d\lambda\le C''$ for $0<r\le1$; Fatou along
$r=2^{-i}$ (the integrand is upper semicontinuous in $\lambda$, hence Borel) gives $\liminf_{r\to0}r^{-s}C_{\nu^\lambda}(r)<\infty$ for a.e.
$\lambda\in[\lambda_0,\lambda_1]$, and Lemma 4.1(i) of the paper gives $P^s(K_\lambda)>0$ for these $\lambda$. So $F^*>0$.

**Step 4: conclusion.** The set $\{\lambda:F(\lambda g)\ne F^*\text{ for some }g=e^t,\ t\in S\}$ is a countable union of null sets (dilations
preserve null sets), so for a.e. $\lambda$ we have $F(\lambda)=F(\lambda_N)=F^*$ for all $N$, for any word $w$ in §2. Then (3.1) reads
$\rho_\lambda\le F^*\nu^\lambda$, and both sides have mass $F^*$; so $\rho_\lambda=F^*\nu^\lambda$, i.e. $P^s\llcorner K_\lambda=F^*\lambda^{d_b}\nu^\lambda$, and
$P^s(K_\lambda)=F^*\lambda^{d_b}$. By Theorem 1, $\Theta^s_*(\nu^\lambda,\cdot)=\lambda^{-d_b}/F^*$ $\nu^\lambda$-a.e.

**Step 5: the bad set.** $\mathcal B=\{\lambda:F(\lambda)=0\}$ is null by Step 2–3. By the four inequalities of Lemma 2.1,
$F(\lambda)=0\iff F(\lambda/a)=0\iff F(\lambda b)=0$, so $\mathcal B$ is invariant under $\lambda\mapsto\lambda a^ib^j$, $i,j\in\mathbb Z$. This group is dense in
$(0,\infty)$; so a nonempty $\mathcal B$ is dense. ∎

*Remark.* $F$ is never constant everywhere: at $\lambda_*=\frac{1-a}{1-b}$ two of the four first-level pieces coincide,
$aC_a+(1-a)+\lambda_*bC_b=aC_a+\lambda_*(1-b)+\lambda_*bC_b$, so $K_{\lambda_*}$ is a union of three translates of $a\,K_{\lambda_*b/a}$ and
$F(\lambda_*)\le\frac34F(\lambda_*b/a)$. This does not produce a zero of $F$ (Lemma 2.1 gives $F(\lambda_*)\ge\frac14F(\lambda_*b/a)$). The
question N191 asks whether $1\in\mathcal B$ is impossible; Theorem 4 does not decide it, since $1$ lies in one countable orbit.

## 5. Proof of Theorem 5 and Corollary 6 (Baire category)

Setting of the paper's §5: fix $a$ and a compact interval $I=[b_1,b_2]\subset(0,b^*(a))$; so
$\sigma_+=d_a+d_{b_2}<1$. Put $c_1=1-2b_2$, fix an integer $m\ge4/c_1$, and for $b\in I$ let $\nu_b=\mu_a*(\mu_b\circ S_{b^m}^{-1})$, the natural
measure on $C_a+b^mC_b\subset C_a+C_b$; $s(b)=d_a+d_b$, $d_+=d_{b_2}$. With the difference variables ($A$ independent of $b$;
$B_b=b^Kh_b$, $1-2b\le|h_b|\le1$, $\mathbb P(K=k)=2^{-k-1}$): $C_{\nu_b}(r)=\mathbb P(|A+b^mB_b|\le r)$. Put
$$G_r(b)=r^{-s(b)}C_{\nu_b}(r).$$

**Lemma 5.1 (localised bound).** There is $C_7=C_7(a,I,m)$ such that for every interval $J\subset I$ there is $r_J>0$ with
$$\frac1{|J|}\int_JG_r(b)\,db\le C_7\qquad\text{for }0<r\le r_J .$$

(This is the Lebesgue case of Lemma C1-loc in `targets/packing-cantor-sums/constructor_C.md`; I give a direct proof.)

*Proof.* As in the paper, split according to $|A|<2r$ or $|A|\ge2r$.
*Part 1.* For each $b\in I$, $\mathbb P(|A|<2r,|A+b^mB_b|\le r)\le\mathbb P(|A|<2r)\mathbb P(|b^mB_b|<3r)$, and the paper's bounds
(F1)–(F2) give $r^{-s(b)}\mathbb P(\cdots)\le\frac{6}{(1-2a)c_1b_1^m}$ (paper, §5.3, part $\Phi_1$); so this part contributes at most $C|J|$ to $\int_J$.
*Part 2.* Fix $\varepsilon$ with $|A|\ge2r$ and $k\ge0$; put $\Lambda=\log(1/|A|)\ge0$. By Lemma 5.4 of the paper, for every
$\varepsilon'$ with $K=k$ the set $S=\{b\in I:|A+b^mB_b|\le r\}$ is an interval of length $\le\frac{4r}{c_1(m+k)|A|}$ contained in
$T_k(A)=\{b\in I:\frac12|A|\le b^{m+k}\le\frac{3|A|}{2c_1}\}$, and for $b\in T_k(A)$,
$2^{-k}r^{-s(b)}\le r^{-d_a}(C_2|A|/r)^{d_+}$ with $C_2=3/(2c_1b_1^m)$ (paper, §5.3). Hence the contribution of this $\varepsilon$ is at most
$$\tfrac12r^{-d_a}\Bigl(\frac{C_2|A|}r\Bigr)^{d_+}\sum_{k:\,T_k(A)\cap J\ne\emptyset}\min\Bigl(|J|,\frac{4r}{c_1(m+k)|A|}\Bigr).\tag{5.1}$$
If $b\in T_k(A)\cap J$, then $(m+k)\log\frac1b\in[\Lambda-\log C_3,\Lambda+\log2]$, $C_3=\frac3{2c_1}$. Since
$\beta\mapsto1/\log(1/\beta)$ is Lipschitz on $I$ (constant $\le1/(b_1\log^22)$), the number of admissible $k$ is at most
$C(1+\Lambda|J|)$; and $m+k\ge c(1+\Lambda)$ for these $k$ (with $C,c>0$ depending only on $a,I,m$).
(α) If $\Lambda|J|\le1$: the sum in (5.1) is at most $C\frac r{|A|}$, and $|A|\ge e^{-1/|J|}$. So (5.1) is at most
$C r^{-d_a}(r/|A|)^{1-d_+}\le C\,r^{1-\sigma_+}e^{(1-d_+)/|J|}$.
(β) If $\Lambda|J|>1$: the sum is at most $C\Lambda|J|\cdot\frac{Cr}{\Lambda|A|}=C|J|\frac r{|A|}$, and (5.1) is at most
$C|J|\,r^{-d_a}(r/|A|)^{1-d_+}$.
Average over $\varepsilon$. In (α) the bound tends to $0$ as $r\to0$ with $J$ fixed, since $\sigma_+<1$; so it is $\le|J|$ for $r\le r_J$.
In (β) use the paper's estimate $\mathbb E[(r/|A|)^{1-d_+};|A|\ge2r]\le\frac{r^{d_a}}{2(1-2a)(1-a^{1-\sigma_+})}$ (paper, §5.3, before (5.6)).
Altogether $\int_JG_r\,db\le C_7|J|$ for $r\le r_J$. ∎

*Proof of Theorem 5.* For fixed $r$, $b\mapsto C_{\nu_b}(r)=\mathbb P(|A+b^mB_b|\le r)$ is upper semicontinuous on $I$: for every pair of
digit sequences, $b\mapsto A+b^mB_b$ is continuous and the condition is closed; apply the reverse Fatou lemma. Since $r^{-s(b)}$ is
continuous and positive, $G_r$ is upper semicontinuous, so $\{b\in\operatorname{int}I:G_r(b)<C_7+1\}$ is open. For $k\ge1$ let
$$U_k=\bigcup_{0<r<1/k}\{b\in\operatorname{int}I:\ G_r(b)<C_7+1\}.$$
$U_k$ is open. It is dense in $\operatorname{int}I$: given an open interval $J\subset I$, choose $r<\min(1/k,r_J)$; by Lemma 5.1 the
average of $G_r$ over $J$ is at most $C_7$, so $G_r(b)\le C_7$ for some $b\in J$. By Baire's theorem $\bigcap_kU_k$ is a dense
$G_\delta$ in $\operatorname{int}I$. For $b\in\bigcap_kU_k$, $\liminf_{r\to0}r^{-s(b)}C_{\nu_b}(r)\le C_7+1$, so Lemma 4.1(i) of the paper
gives $P^{s(b)}(C_a+b^mC_b)>0$, hence $P^{s(b)}(C_a+C_b)>0$. Covering $(0,b^*(a))$ by countably many such $\operatorname{int}I$ (with
$m=m(I)$), the complement of $\mathcal G_a$ is meager in each of them, hence meager in $(0,b^*(a))$. ∎

*Proof of Corollary 6.* For $M,Q\in\mathbb N$ the set $\{\alpha\in\mathbb R:\|q\alpha\|<e^{-Mq}\text{ for some }q\ge Q\}$ is open and contains all
rationals with denominator $\ge Q$, so it is dense; hence $V=\{\alpha\notin\mathbb Q:\limsup_qq^{-1}\log(1/\|q\alpha\|)=\infty\}$ contains a
dense $G_\delta$ of $\mathbb R$. The map $b\mapsto\alpha=\log a/\log b$ is a homeomorphism of $(0,b^*(a))$ onto an open interval, so
$\{b:\log a/\log b\in V\}$ is comeager; so is $\mathcal G_a$ (Theorem 5), hence their intersection. For $b$ in it,
Proposition 6.4 of the paper (verified; it needs $\alpha\notin\mathbb Q$) gives $\sup_na^{-ns}C_\nu(a^n)=\infty$. ∎

## 6. How this bears on the question; what stays open

1. **Goal (2), a negative answer.** Corollary 2 is the exact analogue of the step used by Orponen for self-similar sets (his Theorem
   4.2 together with Peres–Simon–Solomyak, Cor. 2.2): to show $P^s(C_a+C_b)=0$ it is enough to make the multiplicity tend to
   infinity at $\eta$-a.e. point — at every scale. Theorem 5 and Corollary 6 show that such pairs, if they exist, are exceptional
   in both senses (null and meager), and that a very Liouville ratio does not suffice, although it makes the correlation ratio
   unbounded: for comeager many very Liouville ratios the packing measure is positive.
2. *Why the known mechanisms do not give a zero* [heuristic, not claimed]. Let $\alpha\approx p/q$ and let $q'$ be the next
   denominator, so $\|q\alpha\|\approx1/q'$. At level $n$ the approximate rational overlap $1-a^q\approx1-b^p$ multiplies the typical
   multiplicity by at most about $\exp(\gamma\min(n,\log_{1/a}\frac{qq'}n))$, $\gamma\approx2^{1-p-q}/q$, and the corner progressions of
   Proposition 6.4 give about $\frac1q\log_{1/a}\frac{qq'}n$ simultaneous near-coincidences; both are $O(1)$ once
   $n\ge qq'a^{Mq}$ for a large constant $M$. The same mechanisms for $q'$ give multiplicity $\ge M$ only for $n\ge Mq'$ (corner)
   and $n\ge q'2^{p'+q'}$ (overlap). Since $qa^{Mq}<M$, the range $[qq'a^{Mq},Mq']$ is nonempty for every $q$; so on infinitely many
   ranges of scales neither mechanism forces growth, while Corollary 2 requires growth at every scale. More generally, a
   near-coincidence with lifetime $L$ needs the phase $\{j\alpha\}$ to precision $a^L$; tuning $(a,b)$ to create one fixes the
   parameters to that precision, and the next tuned one can then occur only about $a^{-L}$ levels later. This suggests, but does not
   prove, that the answer to N191 is positive for every irrational ratio.
3. **Goal (1), a given pair.** By Corollary 2, positivity for a given irrational pair is equivalent to: with positive
   $\eta$-probability, $M_n(p)$ is bounded along a sequence of $n$ (depending on $p$). A sufficient condition (paper, Lemma 4.4) is
   $\limsup_n\eta\{M_n\le L\}>0$ for some $L$. For the sum $C_a+\lambda C_b$ the law of $M_n$ depends on $\lambda$ only through the
   phase $\log\lambda/\ell_b+n\alpha$ mod $1$ (and on $n$), so positivity for $\lambda=1$ is a statement about one orbit of the rotation by
   $\alpha$, while for almost every starting phase the sufficient condition holds (Step 3 of the proof of Theorem 4 and Markov's
   inequality). The passage from almost every phase to the phase $0$ is blocked at the same place as in constructors B and C of
   the first target: near-relations with arbitrarily long lifetimes occur at phases arbitrarily close to any given phase, so no
   semicontinuity in the phase is available, and minimality of the rotation cannot be used.
4. **Smallest open statement for a given irrational pair:** $\eta\{p:\liminf_nM_n(p)<\infty\}>0$. For the golden pair
   $a=\frac18$, $b=8^{-(1+\sqrt5)/2}$ this is open.

## 7. Literature

- Read: T. Orponen, *On the packing measure of self-similar sets*, Nonlinearity 26 (2013) 2929–2934, arXiv:1212.4813v2 (full
  text): negative answer for a self-similar set with ratio $\frac14$ and a lacunary translation; it uses Peres–Simon–Solomyak,
  Cor. 2.2 (quoted there): if $P^s(K)>0$ for a self-similar $K$ of similarity dimension $s$, then the natural measure is the
  normalised restriction of $P^s$ to $K$. Theorem 1 and Corollary 2 are the analogue for the sums $C_a+\lambda C_b$, which are
  not self-similar when $\log b/\log a\notin\mathbb Q$; the family of all dilations replaces self-similarity.
- Searched (22 Dec 2026): arXiv titles/abstracts "packing measure" (60 most recent), and the searches recorded in
  `catalog/recheck/sweep2_G.md` for N191; Falconer-type continuity results for packing measure (arXiv:1207.4843, SSC case),
  packing measure with overlaps under finite type (arXiv:1207.4844), slices (arXiv:1309.3896, 1502.05248), generic continuous
  images (arXiv:1209.3168). None treats the packing measure of sums or projections in this range.
- Verdict: Theorem 1/Corollary 2: the absolute continuity is a short consequence of the density theorem for packing measures
  (Taylor–Tricot; Mattila Thm 6.11) and the uniform lower bound on $\nu(B(z,r))$ on the support (behind the "easy" finiteness noted
  in the source); the identification of the density is standard. We found no statement of it for sums of Cantor sets, and the
  sheet records only the sufficiency of finite lower densities: KNOWN IN SPIRIT, NEW AS STATED, routine. Proposition 3.1 and
  Theorem 4: NEW AS FAR AS WE CAN TELL; the monotone comparison is a variant of the Peres–Simon–Solomyak argument for
  self-similar sets, and the almost-everywhere positivity in Theorem 4 is PSS. Theorem 5 and Corollary 6: NEW AS FAR AS WE CAN TELL;
  short consequences of the transversality method (Peres–Solomyak 1998, PSS 2000) localised as in constructor C of the first
  target, plus upper semicontinuity and Baire's theorem.

## 8. Steps an auditor should attack hardest

1. Theorem 1: the uniform lower bound $\nu^\lambda(B(z,r))\ge r^s/(4\cdot2^s\lambda^{d_b})$ at every point of $K_\lambda$ (Lemma 1.1), and (D2)
   (proved in §1 for Borel sets); the use of $P^s(G)=\pi(G)$ for Borel $G\subset K_\lambda$.
2. Proposition 3.1: the measures $\mathcal T_N\rho$ increase (Lemma 2.2: the pieces of $K_\lambda$ after a letter $\mathsf A$ or
   $\mathsf B$ are the compositions $\phi_{ui,v}$, $\phi_{u,vi}$), and their weak limit is $F_\infty\nu^\lambda$ (the test-function estimate uses
   only total masses and diameters, not closeness of $\rho_{\lambda_N}$ and $\nu^{\lambda_N}$); Lemma 1.1 for all $\lambda>0$ keeps $F(\lambda_N)$
   bounded although $\lambda_N$ may tend to $0$ or $\infty$.
3. Theorem 4, Step 4: equality in (3.1) when the forward orbit of $\lambda$ stays in the set $\{F=F^*\}$.
4. Theorem 4, Step 2: the density-point argument uses only one-sided invariance ($A+t\subset A$ for $t$ in the dense semigroup $S$).
5. Lemma 5.1: the count of admissible $k$ in $J$, and the smallness of case (α) as $r\to0$ for fixed $J$; and the upper
   semicontinuity of $G_r$ in $b$.
6. Corollary 6 uses Proposition 6.4 of the first target exactly as verified there.

## 9. Proposed sheet text (LaTeX, for "Our progress")

\begin{quote}
\begin{itemize}
\item[(8)] \emph{Typical points decide.} For every pair with $d_a+d_b\le1$ and every $\lambda>0$, the restriction of
$\mathcal P^{s}$ ($s=d_a+d_b$) to $C_a+\lambda C_b$ is $\Theta^s_*(\nu^\lambda,\cdot)^{-1}\nu^\lambda$, where $\nu^\lambda$ is the
natural measure (the law of $x+\lambda y$), $\Theta^s_*$ is the lower $s$-density, and $1/\infty=0$; the density is at most
$4^{1+s}\lambda^{d_b}$. Consequently $\mathcal P^s(C_a+C_b)=0$ if and only if the lower $s$-density of $\mu_a*\mu_b$ is infinite
at almost every point, that is, if and only if the number of construction rectangles of size $a^n$ whose projections come within
$a^n$ of the point tends to infinity at almost every point of $C_a\times C_b$. So a negative answer for an irrational ratio needs only
typical points, as in Orponen's self-similar example, but at every scale.
\item[(9)] \emph{Almost every dilation.} If $\log a/\log b\notin\mathbb Q$ and $s<1$, there is a constant $F^*>0$ with
$\mathcal P^s(C_a+\lambda C_b)=F^*\lambda^{d_b}$ for Lebesgue-almost every $\lambda>0$, and for these $\lambda$ the lower density of
$\nu^\lambda$ is almost everywhere equal to $\lambda^{-d_b}/F^*$.
\item[(10)] \emph{Generic ratios.} For every $a$, the set of $b$ with $d_a+d_b<1$ and $\mathcal P^{d_a+d_b}(C_a+C_b)>0$ is comeager
(besides having full measure). In particular, for every $a$ there are comeager many $b$ with irrational, very Liouville ratio, for
which the correlation ratio of (6) is unbounded and nevertheless $\mathcal P^{d_a+d_b}(C_a+C_b)>0$; so a pair with zero packing
measure, if one exists, is exceptional in both senses.
\end{itemize}
\emph{Proof in brief.} For (8): every ball centred in $C_a+\lambda C_b$ of radius $r\le\min(1,2\lambda)$ has $\nu^\lambda$-measure at least
$r^s/(4\cdot2^s\lambda^{d_b})$ (the argument of (3)), so the density theorem for packing measures gives
$\mathcal P^s|_{C_a+\lambda C_b}\le4^{1+s}\lambda^{d_b}\nu^\lambda$, and both halves of the density theorem identify the density. For (9):
subadditivity and scaling of packing measure give, for all levels, $\mathcal P^s|_{C_a+\lambda C_b}\le\lambda^{d_b}2^{-n-m}\sum(\text{affine copies
of }\lambda_N^{-d_b}\mathcal P^s|_{C_a+\lambda_NC_b})$ with $\lambda_N=\lambda b^m/a^n$, with nondecreasing total masses, and the right-hand
sides converge to a multiple of $\nu^\lambda$. The function $\lambda\mapsto\lambda^{-d_b}\mathcal P^s(C_a+\lambda C_b)$ is nondecreasing along the
dense semigroup generated by $1/a$ and $b$, hence almost everywhere constant, and positive by the projection theorem of Peres,
Simon and Solomyak; at almost every $\lambda$ the comparison is therefore an equality. (10) uses that the integrated
correlation bound of (1) holds on every small interval of $b$ once $r$ is small, together with upper semicontinuity in $b$ and
Baire's theorem.

\emph{Credit.} (8) is a direct consequence of the density theorem for packing measures \cite{TT}; for self-similar sets the
corresponding step, used by Orponen \cite{Orp}, is due to Peres, Simon and Solomyak \cite{PSS}. (9) and (10) are new as far as
we can tell, and short consequences of a monotone comparison in the spirit of \cite{PSS} and of the method of (1).

\noindent\emph{Still open:} positivity for any explicitly given irrational pair with $s<1$, and whether an irrational pair with
$\mathcal P^{d_a+d_b}(C_a+C_b)=0$ exists; by (8) the latter means infinite overlap multiplicity at almost every point at every scale.
\end{quote}

---
Version 1, 2026-12-22 01:00 PT.

## Errata after the audit (22 December 2026, 01:47 PT)

This file is version 2 (Theorem 3 and the short proof of Theorem 1 were added at 01:14 PT; the last line above still names version 1). The hostile
audit (`audit_hostile_A.md`) finds all statements valid and requires the following changes of wording and credit.

- **R1.** §7, first item: "Theorem 1 and Corollary 2 are the analogue for the sums $C_a+\lambda C_b$" should read "Theorem 4 is the analogue, for
  almost every dilation, for the sums $C_a+\lambda C_b$". Theorem 1 and Corollary 2 are standard consequences of the density theorem for packing measures
  (Taylor–Tricot 1985, Theorem 5.4; Saint Raymond–Tricot 1988) and Lemma 1.1; no novelty is claimed for them.
- **R2.** Theorem 4: by Peres–Simon–Solomyak, Proposition 1.3, the set $\mathcal B$ has Hausdorff dimension at most $s$. Its invariance under
  $a^{\pm1}$, $b^{\pm1}$ is Remark 5.8 of `paper/packing-cantor-sums`.
- **R3.** §9, item (10): "a pair with zero packing measure, if one exists" should read "a pair with irrational ratio and zero packing measure, if one
  exists" (rational ratios give such pairs for a dense set of $b$).
- **R4.** §9, item (9): the statement gives no information on $\lambda=1$.
- **R5.** End of the proof of Theorem 3: instead of "by symmetry": for $\lambda'=\lambda a^ib^j$, $i,j\in\mathbb Z$, one has
  $\lambda'_{n,m}=\lambda_{n-i,m+j}$ for all large $n,m$; so (ii) gives $c^*(\lambda')=c^*(\lambda)$.
- **R6.** Version line: see above.

The sheet N191 uses the wording of the audit. Theorem 3 (zero–one law) is not on the sheet: it was added after the statements for the blind
reconstruction had been written, so it has only one independent check.
