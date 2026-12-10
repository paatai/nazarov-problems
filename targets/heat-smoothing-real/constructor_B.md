# Constructor B (second pass) — heat-smoothing-real (N213), Problem prob:sym / missing lemma (L2)

Curated by Paata Ivanisvili.

STATUS (2026-12-10, version 2; written incrementally, nothing here is audited):
- **[proved] (power trick, Theorem 2.3):** for $p=2m$ with $m$ odd ($p=2,6,10,14,\dots$) and *every* real $g$ on $\{-1,1\}^n$ of
  degree $\le k$ (symmetric or not): $\sum_{i=1}^n\|D_ig\|_p^p\le mk\,\|g\|_p^p$, hence $\|\Delta g\|_p\le n^{1-1/p}(mk)^{1/p}\|g\|_p$.
  So **Problem prob:L1 (hence prob:sym) holds for $p\in\{6,10,14,\dots\}$**, with every $\varepsilon<1/m=2/p$ and $1-c=(m\varepsilon)^{1/p}$.
- **[proved] (Corollary 3.1):** at these $p$, (W) and (C1) hold for all real tail functions of level $d>(1-\frac2p)n$ (at $p=6$:
  $d>\frac23n$), with rate $\lambda=n-n^{1-1/p}(m(n-d))^{1/p}$. Previously verified range at $p=6$: $n-d\le(n/20)^{1/\alpha_6}$, i.e. $n-d=o(n)$.
- **[proved] (Proposition 3.2, transfer):** if prob:L1 (resp. prob:sym) holds at an exponent $q\in(1,\infty)$, it holds at $mq$ for every
  odd $m$ (Clarkson's inequality plus the power trick). So the exponents where prob:L1 (resp. prob:sym) holds form a set closed under
  odd multiples, and **prob:L1 (resp. prob:sym) on $(1,3]$ would give it on all of $(1,\infty)$**.
- **[numerical] Conjecture 4.1:** $\sum_i\|D_ig\|_p^p\le k\|g\|_p^p$ for all real $g\in\mathcal P^n_k$ and all $p\ge2$ (no counterexample on
  small cubes or among symmetric $g$ at $n=200$, $k\le n-1$). It **implies (W) and (C1) with constant $1/p$ at every level, for every
  $p\ge2$** (Proposition 4.2), so it is at least as hard as the conjecture for $p\ge2$.
- **[proved] (Lemma 7.1):** the localization step of the suggested route is free: for $1<p<\infty$ the $L^p$ mass of any degree-$k$
  polynomial outside $|\sum_ix_i|\le C_p\sqrt{(k+\lambda)n}$ is at most $2e^{-\lambda}$ of the total (hypercontractivity plus Hoeffding).
- **[open]** prob:sym for $p\notin4\mathbb N+2$, in particular all $1<p<2$ and $p=4$. Smallest missing lemma (§7): a local discrete
  Bernstein (Freud-type) inequality on the window of Lemma 7.1, needed only for $p\in(1,3]$ by Proposition 3.2.

## 1. Notation (as in `NOTE.md` and the paper)
$\Omega_n=\{-1,1\}^n$, uniform measure, $\|f\|_p=(\mathbb E|f|^p)^{1/p}$, $w_S=\prod_{i\in S}x_i$, $\hat f(S)$ the Walsh coefficients.
$\sigma_i$ flips coordinate $i$, $(\sigma_if)(x)=f(\sigma_ix)$, $D_if=\frac12(f-\sigma_if)$, $E_if=\frac12(f+\sigma_if)$, $\Delta=\sum_iD_i$,
$\Delta w_S=|S|w_S$. $\mathcal P^n_k$: real functions of degree $\le k$; $\mathcal T^n_d$: tail space of level $d$. Dirichlet form
$\mathcal E(h)=\langle h,\Delta h\rangle=\sum_i\|D_ih\|_2^2=\sum_S|S|\hat h(S)^2$. $\phi_q(x)=|x|^{q-1}x$. For symmetric $g$, $g(x)=G(j)$,
$j=\#\{i:x_i=-1\}$, $G$ a polynomial of degree $\le k$; $\|D_1g\|_p=\frac12\|G(\cdot+1)-G\|_{L^p(\mathrm{Bin}(n-1,\frac12))}$.

## 2. The power trick [proved]

**Lemma 2.1 (elementary) [proved].** Let $q\ge1$. For all real $a,b$: $\ |\phi_q(a)-\phi_q(b)|\ge2^{1-q}|a-b|^q$.
For an odd integer $m$, $\phi_m(x)=x^m$, so $|a^m-b^m|\ge2^{1-m}|a-b|^m$. For $m=3$:
$a^3-b^3=(a-b)\big(\frac14(a-b)^2+\frac34(a+b)^2\big)$, so $|a^3-b^3|\ge\frac14|a-b|^3$, with equality iff $b=-a$.

*Proof.* Both sides are invariant under $(a,b)\mapsto(b,a)$ and $(a,b)\mapsto(-a,-b)$ ($\phi_q$ is odd). If $a=b$ there is nothing to
prove; otherwise we may assume $a>b$ and $a\ge|b|$ (if $|b|>a$ then $b<0$ and $-b>|a|$; replace $(a,b)$ by $(-b,-a)$).
Case $b\ge0$: $a^q=((a-b)+b)^q\ge(a-b)^q+b^q$ (superadditivity of $t\mapsto t^q$ on $[0,\infty)$ for $q\ge1$), so
$\phi_q(a)-\phi_q(b)\ge(a-b)^q\ge2^{1-q}(a-b)^q$. Case $b<0$: $\phi_q(a)-\phi_q(b)=a^q+|b|^q\ge2\big(\frac{a+|b|}2\big)^q=2^{1-q}(a-b)^q$
(convexity of $t\mapsto t^q$ on $[0,\infty)$). The identity for $m=3$ is direct expansion. $\square$

**Lemma 2.2 (pointwise domination) [proved].** For $q\ge1$, every real $g$ on $\Omega_n$, every $i$ and every $x$:
$\ |D_ig(x)|^{2q}\le\big(D_i[\phi_q(g)](x)\big)^2 .$

*Proof.* With $a=g(x)$, $b=g(\sigma_ix)$: $D_ig(x)=\frac{a-b}2$ and $D_i[\phi_q(g)](x)=\frac{\phi_q(a)-\phi_q(b)}2$, since
$\phi_q(g)\circ\sigma_i=\phi_q(g\circ\sigma_i)$. By Lemma 2.1, $\big(\frac{\phi_q(a)-\phi_q(b)}2\big)^2\ge\frac{4^{1-q}|a-b|^{2q}}4=\big|\frac{a-b}2\big|^{2q}$. $\square$

Summing over $i$ and taking expectations: for every real $g$ and every $p=2q\ge2$,
$$\sum_{i=1}^n\|D_ig\|_p^p\ \le\ \mathcal E\big(\phi_{p/2}(g)\big). \tag{2.1}$$

**Theorem 2.3 (power trick) [proved].** Let $m\ge1$ be an odd integer, $p=2m$, $n\ge1$, $0\le k\le n$, and $g\in\mathcal P^n_k$ real. Then
$$\sum_{i=1}^n\|D_ig\|_p^p\le\min\{mk,n\}\,\|g\|_p^p,\qquad \|\Delta g\|_p\le n^{1-\frac1p}\big(\min\{mk,n\}\big)^{\frac1p}\|g\|_p .$$
The same two bounds hold for complex-valued $g$ of degree $\le k$.

*Proof.* Let $h=\phi_m(g)=g^m$. Since $w_{S_1}\cdots w_{S_m}=w_{S_1\triangle\cdots\triangle S_m}$ and $|S_1\triangle\cdots\triangle S_m|\le\sum_l|S_l|$, $h$ has
degree $\le\min\{mk,n\}$, so $\mathcal E(h)=\sum_S|S|\hat h(S)^2\le\min\{mk,n\}\|h\|_2^2=\min\{mk,n\}\,\mathbb E g^{2m}$. By (2.1),
$\sum_i\|D_ig\|_p^p\le\mathcal E(h)$, which is the first bound. Next, $\|\Delta g\|_p=\|\sum_iD_ig\|_p\le\sum_i\|D_ig\|_p\le n^{1-1/p}(\sum_i\|D_ig\|_p^p)^{1/p}$
(triangle inequality, then Hölder for $n$ numbers). Complex $g$: for $w\in\mathbb C$, $\int_0^{2\pi}|\mathrm{Re}(e^{-i\xi}w)|^p\frac{d\xi}{2\pi}=\gamma_p|w|^p$ with
$\gamma_p>0$ independent of $w$. The operators $D_i,\Delta$ are real and $\mathrm{Re}(e^{-i\xi}g)$ is a real element of $\mathcal P^n_k$, so for
$T\in\{D_i,\Delta\}$, $\|Tg\|_p^p=\gamma_p^{-1}\int_0^{2\pi}\|T\,\mathrm{Re}(e^{-i\xi}g)\|_p^p\frac{d\xi}{2\pi}$; apply the real bounds inside the integral
(for the first bound, sum over $i$ first). $\square$

*Remarks.* (i) $m=1$ is the spectral bound $\sum_i\|D_ig\|_2^2\le k\|g\|_2^2$. (ii) $\sum_i\|D_ig\|_p^p=k\|g\|_p^p$ for $g=w_S$, $|S|=k$, and every
$p$ ($D_iw_S=w_S$ for $i\in S$, $0$ otherwise); the factor $m$ is lost in Lemma 2.1 (tight only where $\sigma_ig=-g$) and in the degree
count $\deg g^m\le mk$ (tight only if $g^m$ is concentrated on level $mk$). (iii) No symmetry is used. (iv) Tail form, via
$f=w_{[n]}g$: for $m$ odd, $f^m=w_{[n]}g^m$, so high tails are closed under odd powers in the sense
$f\in\mathcal T^n_{n-k}\Rightarrow f^m\in\mathcal T^n_{n-mk}$; and $D_i(w_{[n]}g)=w_{[n]}E_ig$, so Theorem 2.3 reads
$\sum_i\|E_if\|_p^p\le m(n-d)\|f\|_p^p$ for $f\in\mathcal T^n_d$, $p=2m$, $m$ odd.

**Corollary 2.4 (Problem prob:L1 at $p\in4\mathbb N+2$) [proved].** Let $p=2m$, $m$ odd, $0<\varepsilon<\frac1m$. For all $n$ and all
real or complex $g\in\mathcal P^n_k$ with $k\le\varepsilon n$: $\ \|\Delta g\|_p\le(m\varepsilon)^{1/p}\,n\,\|g\|_p$, i.e. Problem prob:L1 with
$c=1-(m\varepsilon)^{1/p}$. For $p=6$ ($m=3$): $\varepsilon<\frac13$; e.g. $\varepsilon=0.1$, $c=1-0.3^{1/6}=0.1818$; $\varepsilon=0.01$, $c=1-0.03^{1/6}=0.4426$.
For $p=10$: $\varepsilon<\frac15$.

## 3. Consequences for the conjecture at $p\in4\mathbb N+2$ [proved]

**Corollary 3.1 (top tails) [proved, via Lemma refl and (F5) of the paper].** Let $p=2m$, $m$ odd, $1\le d\le n$, $k=n-d$, and
$\lambda=n-n^{1-1/p}(\min\{mk,n\})^{1/p}$. For every real $f\in\mathcal T^n_d$ and $t\ge0$:
$$\|\Delta f\|_p\ge\lambda\|f\|_p,\qquad\|e^{-t\Delta}f\|_p\le e^{-\lambda t}\|f\|_p,\qquad \mathbb E[(\Delta f)\phi_{p-1}(f)]\ge\lambda\|f\|_p^p$$
(here $\phi_{p-1}(f)=|f|^{p-2}f$). If $d\ge(1-\varepsilon)n$ with $\varepsilon<\frac1m$, then $\lambda\ge(1-(m\varepsilon)^{1/p})n\ge(1-(m\varepsilon)^{1/p})d$: (W) and (C1)
hold on this class with constant $1-(m\varepsilon)^{1/p}$, and (C2) with $C=1$. At $p=6$ this covers every level $d>\frac23n$.

*Proof.* $g=w_{[n]}f$ is real, lies in $\mathcal P^n_k$, and $\|g\|_p=\|f\|_p$. By Lemma refl, $\|\Delta f\|_p=\|(n-\Delta)g\|_p\ge n\|g\|_p-\|\Delta g\|_p$ and
$\|e^{-t\Delta}f\|_p=e^{-nt}\|e^{t\Delta}g\|_p$. On the finite-dimensional real space $\mathcal P^n_k$ (invariant under $\Delta$), Theorem 2.3 gives
$\|\Delta\|\le B:=n^{1-1/p}(\min\{mk,n\})^{1/p}$, so (F5) gives $\|e^{t\Delta}g\|_p\le e^{Bt}\|g\|_p$. The third inequality is the derivative at
$t=0$ of the second (Lemma deriv of the paper). $\square$

So at $p=6$ the class $\{d\ge\theta n\}$ of Corollary D is settled for $\theta>\frac23$, and Problem prob:L1 (the paper's "smallest
form" of the problem on $d\ge(1-\varepsilon)n$, line 170) is closed at $p\in\{6,10,14,\dots\}$. The conjecture at these $p$ remains open for
$d\le\frac23n$ (resp. $(1-\frac2p)n$). Consistency checks: the certified $p=6$ upper bounds of Proposition G are at $d/n=0.32$ and
$0.16$, outside the range covered; at $(n,d)=(100,75)$ and $(200,150)$ the computed symmetric upper bounds $W_6/d=0.6682$ and $0.5707$
(constructor A, §5.3) exceed our lower bound $\frac nd(1-0.75^{1/6})=0.0624$.

**Proposition 3.2 (transfer to odd multiples) [proved].** Let $1<q<\infty$, $r=\max\{q,q'\}$, $m\ge1$ odd, $n\ge1$, $0<c<1$, $K_0\ge0$.
Suppose $\|\Delta h\|_q\le(1-c)n\|h\|_q$ for every real $h\in\mathcal P^n_{K_0}$ [resp. every symmetric real $h\in\mathcal P^n_{K_0}$]. Then
for every real [resp. symmetric real] $g\in\mathcal P^n_k$ with $mk\le K_0$:
$$\frac1n\sum_{i=1}^n\|D_ig\|_{mq}^{mq}\le(1-c^r)^{q/r}\,\|g\|_{mq}^{mq},\qquad\|\Delta g\|_{mq}\le(1-c^r)^{\frac1{mr}}\,n\,\|g\|_{mq}.$$
Consequently the set of exponents $p\in(1,\infty)$ at which Problem prob:L1 holds is closed under multiplication by odd integers
(with $\varepsilon\mapsto\varepsilon/m$, $1-c\mapsto(1-c^r)^{1/(mr)}$), and the same holds for Problem prob:sym.

*Proof.* (a) *Clarkson, one coordinate.* For real $h$ and each $i$, put $u=h$, $v=\sigma_ih$, so $\|u\|_q=\|v\|_q=\|h\|_q$, $\frac{u+v}2=E_ih$,
$\frac{u-v}2=D_ih$. Clarkson's inequalities ($\|\frac{u+v}2\|_q^q+\|\frac{u-v}2\|_q^q\le\frac12\|u\|_q^q+\frac12\|v\|_q^q$ for $q\ge2$;
$\|\frac{u+v}2\|_q^{q'}+\|\frac{u-v}2\|_q^{q'}\le(\frac12\|u\|_q^q+\frac12\|v\|_q^q)^{q'/q}$ for $1<q\le2$) give $\|E_ih\|_q^r+\|D_ih\|_q^r\le\|h\|_q^r$.
(b) *From $\Delta$ to the averaged influences.* Let $h$ be as in the hypothesis, $h\ne0$, $t_i=\|D_ih\|_q/\|h\|_q\in[0,1]$, $\bar\eta=\frac1n\sum_it_i^q$.
Since $\Delta h=nh-\sum_iE_ih$, by (a), Jensen for the concave $x\mapsto x^{1/r}$, and the power-mean inequality ($r\ge q$):
$\|\Delta h\|_q\ge n\|h\|_q-\sum_i(1-t_i^r)^{1/r}\|h\|_q\ge n\big(1-(1-\tfrac1n\textstyle\sum_it_i^r)^{1/r}\big)\|h\|_q\ge n\big(1-(1-\bar\eta^{r/q})^{1/r}\big)\|h\|_q$.
With the hypothesis, $(1-\bar\eta^{r/q})^{1/r}\ge c$, i.e. $\frac1n\sum_i\|D_ih\|_q^q\le(1-c^r)^{q/r}\|h\|_q^q$.
(c) *Transfer.* Let $h=g^m$: real, of degree $\le mk\le K_0$, symmetric if $g$ is. By Lemma 2.1, $|D_ig|^m\le|D_i(g^m)|$ pointwise, so
$\|D_ig\|_{mq}^{mq}\le\|D_ih\|_q^q$, while $\|h\|_q^q=\|g\|_{mq}^{mq}$. Sum and apply (b). The bound on $\Delta g$ follows as in Theorem 2.3. $\square$

*Remarks.* (i) Theorem 2.3 is the case $q=2$, where (b) is replaced by the exact spectral bound $\frac1n\sum_i\|D_ih\|_2^2\le\frac Kn\|h\|_2^2$.
(ii) Every $p>3$ is $mq$ with $m$ odd and $q\in(1,3)$ (the interval $(p/3,p)$ has length $>2$, so it contains an odd $m$). Hence
**Problem prob:L1 (resp. prob:sym) for all $p\in(1,3]$ would give it for all $p\in(1,\infty)$**; prob:sym on $(1,2)$ alone would give it
on $(1,2]\cup(3,\infty)$; and prob:sym on any open interval $(a,b)$ gives it on $(m_0a,\infty)$ for the first odd $m_0>2a/(b-a)$.
(iii) Through Corollary D of the paper, the same transfer holds for (W) and (C1) on the classes $d\ge(1-\varepsilon)n$ (with $\varepsilon\mapsto\varepsilon/m$).
(iv) The step (b) also transfers $\ell^q$-influence bounds directly: if $\sum_i\|D_ih\|_q^q\le\Psi(K)\|h\|_q^q$ on $\mathcal P^n_K$, then
$\sum_i\|D_ig\|_{mq}^{mq}\le\Psi(mk)\|g\|_{mq}^{mq}$ on $\mathcal P^n_k$ (step (c) alone).

**Novelty [not checked by a full literature pass; to be done by the literature role].** The ingredients (Lemma 2.1, and
$\|f\|_{2m}^{2m}=\|f^m\|_2^2$ as in proofs of Bonami's lemma) are classical. The closest known statement found (two quick web searches,
2026-12-10): for $p\ge2$ and $f$ of degree $\le d$, $\sum_i\|D_if\|_p^p\le d\,\|f\|_\infty^p$, sharp (Filmus–Hatami–Keller–Lifshitz, Israel J.
Math. 2016; restated as (32) in Eskenazis–Ivanisvili, "Polynomial inequalities on the Hamming cube", with $\partial_i=D_i$). Theorem 2.3
replaces $\|f\|_\infty$ by $\|f\|_p$ (at the cost of the factor $p/2$, and only for $p\in4\mathbb N+2$); this is what Problem prob:L1 needs. We
found no $L^p$-norm version, nor Proposition 3.2, in that search or in the sources read for this target (`constructor_A.md` §1 and §7,
the paper's §1.2).

## 4. Conjecture 4.1 (the $\ell^p$-influence inequality) [numerical]

**Conjecture 4.1.** For $p\ge2$, all $n$, $k$ and all real $g\in\mathcal P^n_k$: $\ \sum_{i=1}^n\|D_ig\|_p^p\le k\,\|g\|_p^p$.
Equivalently (Remark (iv) above): $\sum_i\|E_if\|_p^p\le(n-d)\|f\|_p^p$ for all real $f\in\mathcal T^n_d$. This is the $L^p$-norm version of the
sharp bound $\sum_i\|D_ig\|_p^p\le k\|g\|_\infty^p$ ($p\ge2$) of Filmus–Hatami–Keller–Lifshitz (see the novelty note in §3).
A weaker form with a constant, $\sum_i\|D_ig\|_p^p\le C_pk\|g\|_p^p$, is proved for $p\in4\mathbb N+2$ with $C_p=p/2$ (Theorem 2.3).

**Proposition 4.2 (Conjecture 4.1 implies the conjecture for $p\ge2$) [proved].** If $\sum_i\|D_ig\|_p^p\le C_pk\|g\|_p^p$ on every $\mathcal P^n_k$ for a
given $p\ge2$, then for every $1\le d\le n$ and every real $f\in\mathcal T^n_d$:
$\|\Delta f\|_p\ge n\big(1-(C_p(1-\frac dn))^{1/p}\big)\|f\|_p$ and $\|e^{-t\Delta}f\|_p\le e^{-n(1-(C_p(1-d/n))^{1/p})t}\|f\|_p$. With $C_p=1$
(Conjecture 4.1) this is $\ge\frac dp$, since $1-(1-x)^{1/p}\ge\frac xp$: **(W) and (C1) with constant $\frac1p$ at all levels**.

*Proof.* As in Theorem 2.3, $\|\Delta g\|_p\le n^{1-1/p}(C_pk)^{1/p}\|g\|_p$ on $\mathcal P^n_k$; then as in Corollary 3.1 with $k=n-d$. $\square$

So Conjecture 4.1 is at least as strong as the heat smoothing conjecture (in its strongest form (C1)) for $p\ge2$; we record it as a
target, not as a lemma we expect to prove quickly. It is consistent with the certified $p=6$ bounds of Proposition G: at
$(n,d)=(1600,512)$ it would give $W_6/d\ge\frac nd(1-0.68^{1/6})=0.195$ (certified upper bound $0.36722$), and at $(800,128)$ a (C1) rate
$\ge\frac nd(1-0.84^{1/6})d=0.179d$ (certified upper bound $0.361404d$).

*Interpretation.* Let $\mathcal D g=(D_1g,\dots,D_ng)\in L^p(\Omega_n;\ell^p_n)$. Then $\|\mathcal D g\|_{L^\infty(\ell^\infty)}\le\|g\|_\infty$ and, on $\mathcal P^n_k$,
$\|\mathcal Dg\|_{L^2(\ell^2)}\le\sqrt k\|g\|_2$. Conjecture 4.1 is exactly what the Riesz–Thorin theorem would give between these two bounds if it
applied to the subspace $\mathcal P^n_k$ (weight $2/p$ on the $L^2$ end: $(\sqrt k)^{2/p}=k^{1/p}$). Riesz–Thorin does not apply (no
uniformly bounded projection onto $\mathcal P^n_k$; `NOTE.md` §5, item 2); Theorem 2.3 obtains the interpolated bound, with constant $m^{1/p}$, at $p=2m$, $m$ odd, by a nonlinear substitute
for interpolation ($g\mapsto g^m$ preserves low degree).

**Evidence [numerical].**
1. *General $g$, small cubes* (`code_B/conj21_cube.py`, outputs `conj21_cube_n6.txt`, `conj21_cube_n8.txt`; full Walsh basis, analytic
   gradient, L-BFGS-B, random Gaussian starts plus 2 structured ones). $n=6$: $p\in\{2.5,4,6\}$; $n=8$: $p\in\{2.5,3,4,6,8\}$; all
   $1\le k\le n-1$: the largest value
   of $\sum_i\|D_ig\|_p^p/(k\|g\|_p^p)$ found is $1.00000$ (attained by characters); no value above $1$. Also $n=10$, $p=4$, all
   $1\le k\le9$ (`conj21_cube_n10_p4.txt`): maxima $1.00000$ for $k\le3$, between $0.876$ and $0.950$ for $4\le k\le9$, no value above $1$.
   The search is weak: for larger $k$ it does not even reach the characters (value exactly $1$). Earlier run (`check_power_trick.py`,
   $n\le10$, $k\le n/2$, $p\in\{3,4,6,10\}$, rerun after a label fix): maximum $1.0000$; and in all 24 rows with $p\in\{6,10\}$ the
   largest $\|\Delta g\|_p/(n\|g\|_p)$ found is below the bound $\min\{1,(\frac p2\cdot\frac kn)^{1/p}\}$ of Theorem 2.3 (output `check_power_trick.txt`, which
   also checks Lemma 2.1 on $10^6$ random pairs for $m=1,3,5,7$: maximal ratio $1.000000$).
2. *Second variation at characters* [proved, elementary]: for $g=w_S(1+tu)$, $|S|=k$, $\deg g\le k$, $p>2$, $t\to0$: for $i\in S$,
   $D_ig=w_S(1+tE_iu)$, and for $i\notin S$, $D_ig=tw_SD_iu$ (contributing $O(t^p)=o(t^2)$); expanding $\mathbb E|1+tv|^p$ to second order,
   $\frac{\sum_i\|D_ig\|_p^p}{k\|g\|_p^p}=1-t^2\frac{p(p-1)}{2k}\sum_{i\in S}\|D_iu\|_2^2+o(t^2)$. The bracket vanishes only if $u$ does not depend on
   the coordinates in $S$, which together with $\deg(w_Su)\le k$ forces $u$ to be constant. So characters are strict local maxima
   (modulo scaling).
3. *Symmetric $g$, $n=200$* (`code_B/sym_bern.py`, outputs `sym_bern_n200_p6.jsonl`, `sym_bern_n200_otherp.jsonl`,
   `sym_bern_n200_largek.jsonl`): maximum of $n\|D_1g\|_p^p/(k\|g\|_p^p)$ over symmetric $g\in\mathcal P^{200}_k$:
   $p=6$: $5\cdot10^{-6}$ ($k=2$), $8.4\cdot10^{-3}$ ($32$), $0.44$ ($48$), $0.69$ ($64$), $0.89$ ($100$), $0.93$ ($120$), $0.97$ ($170$), $0.9917$ ($199$);
   $p=4$: $0.011$ ($8$), $0.067$ ($32$), $0.61$ ($64$), $0.88$ ($100$), $0.96$ ($150$), $0.9969$ ($199$);
   $p=3$: $0.11$ ($8$), $0.26$ ($32$), $0.50$ ($64$), $0.88$ ($100$), $0.96$ ($150$), $0.9980$ ($199$).
   All $<1$, increasing to $1$ as $k\to n$ (at $k=n$, $g=w_{[n]}$ gives $1$).
4. *Fails for $p<2$*, as it must (for $p<2$ and $k\ll n$ the CLT scaling $\|D_1g\|_p\asymp\sqrt{k/n}\|g\|_p$ gives
   $n\|D_1g\|_p^p\asymp k(n/k)^{1-p/2}\|g\|_p^p\gg k\|g\|_p^p$): at $n=200$ the maxima are $2.73,1.90,1.44$ ($p=1.5$; $k=8,32,100$) and
   $4.39,2.59,1.72$ ($p=1.25$).

## 5. The symmetric problem: numerics at $n=200$ [numerical]

Method (`code_B/sym_bern.py`). In the coordinates $v_j=w_j^{1/p}G(j)$, $w_j=\binom nj2^{-n}$, $\|g\|_p=\|v\|_{\ell^p}$, and degree $\le k$ means
$v\in V_k=\mathrm{span}\{w_j^{1/p}j^l\}_{l\le k}$; an orthonormal basis of $V_k$ (Stieltjes procedure for the weight $w^{2/p}$ in
multiprecision, then rounded; orthogonality error $<10^{-15}$) avoids the conditioning of the monomial and Krawtchouk bases. The matrices
of $D_1$ (into $\ell^p$ of $w^{(n-1)}_j=\binom{n-1}j2^{1-n}$) and of $\Delta$ are explicit in these coordinates. We maximise
$\|D_1g\|_p/\|g\|_p$ and $\|\Delta g\|_p/\|g\|_p$ over $V_k$ with L-BFGS-B (analytic gradient) from random starts and from reproducing-kernel
starts at six points $j_0\in[0,n/2]$. Values are lower bounds for the maxima (local search).

*$n=200$, $p=6$* (`sym_bern_n200_p6.jsonl`). $r_1=\max\|D_1g\|_6/\|g\|_6$, $r_\Delta=\max\|\Delta g\|_6/\|g\|_6$; "mass" = the 5%, 50%, 95% quantiles in $j$
of $w_j|G(j)|^6$ for the maximiser of $r_1$.

| $k$ | 2 | 4 | 8 | 12 | 16 | 24 | 32 | 48 | 64 | 80 | 100 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $r_1$ | .0614 | .0857 | .1226 | .1542 | .1844 | .2485 | .3319 | .6873 | .7776 | .8295 | .8738 |
| $r_1/\sqrt{k/n}$ | .614 | .606 | .613 | .630 | .652 | .717 | .830 | 1.403 | 1.375 | 1.312 | 1.236 |
| mass | 67,100,133 | 54,100,146 | 37,100,163 | 25,100,175 | 16,100,184 | 5,100,195 | 0,100,200 | 0,100,200 | 0,108,200 | 2,10,198 | 5,8,9 |
| $r_\Delta/n$ | .0117 | .0262 | .0572 | .0897 | .1236 | .1973 | .2866 | .6117 | .6964 | .7501 | .8020 |
| $r_\Delta/k$ | 1.17 | 1.31 | 1.43 | 1.49 | 1.55 | 1.64 | 1.79 | 2.55 | 2.18 | 1.88 | 1.60 |

Reading. (a) For $k\le16$ ($k/n\le0.08$) the difference ratio scales like $0.61\sqrt{k/n}$ to $0.65\sqrt{k/n}$, and the maximiser lives in the
bulk, with mass in a window that widens with $k$ (as predicted by the localization heuristic). (b) From $k\approx32$ the mass reaches
the edges $j\approx0$, $j\approx n$, and between $k=32$ and $k=48$ ($k/n$ from $0.16$ to $0.24$) $r_1/\sqrt{k/n}$ jumps from $0.83$ to $1.40$;
this is the regime where the localization window reaches the edges. (c) $r_\Delta/n\le0.80$ for all computed $k\le n/2$, so prob:sym
holds at $n=200$ with room; $r_\Delta/k$ at $k=64$ matches constructor A ($2.18$). (d) Theorem 2.3 gives $r_\Delta/n\le(3k/n)^{1/6}$: $0.70$ at $k=8$, $0.95$ at $k=48$;
consistent, and not tight.

*Other $p$, $n=200$* (`sym_bern_n200_otherp.jsonl`), $r_1/\sqrt{k/n}$ at $k=8,16,32,64,100$:
$p=4$: $.730,.746,.804,1.173,1.151$; $p=3$: $.831,.838,.861,.958,1.075$; $p=1.5$: $1.142,1.142,1.132,1.115,1.134$;
$p=1.25$: $1.243,1.243,1.237,1.230,1.251$. For $p<2$ the maximisers stay in the bulk for all $k\le n/2$ and the ratio $r_1/\sqrt{k/n}$ is
flat in $k$; for $p>2$ the ratio grows with $k$, faster for larger $p$ (at $p=4$ it jumps between $k=32$ and $64$; at $p=3$ it grows
gradually to $1.075$ at $k=100$).

*Stability in $n$* (`sym_bern_n400_p1.5_p3.jsonl`, `sym_bern_n400_p6.jsonl`; same method, 6 random and 6 kernel starts). $r_1/\sqrt{k/n}$ at
$n=400$, $k=16,32,64$ ($k/n=0.04,0.08,0.16$), with the $n=200$ value at the same $k/n$ in brackets: $p=6$: $0.612\,(0.613)$, $0.658\,(0.652)$,
$0.869\,(0.830)$; $p=3$: $0.828\,(0.831)$, $0.837\,(0.838)$, $0.864\,(0.861)$; $p=1.5$: $1.145\,(1.142)$, $1.142\,(1.142)$, $1.132\,(1.132)$.
At fixed $k/n\le0.08$ the ratio is, to the accuracy of a local search, a function of $k/n$ alone, as (L2)$_p$ predicts; at $k/n=0.16$,
$p=6$ (mass at the edges) it moves by 5%.

*Localization window.* In all 26 runs where $\frac12\sqrt{2pkn}<\frac n2$ ($n=200,400$; $p\in\{1.25,1.5,3,4,6\}$), the half-distance between the
5% and 95% mass quantiles of the maximiser is at most $\frac12\sqrt{2pkn}+0.5$. That is the Gaussian Mhaskar–Rakhmanov–Saff half-width
$\sqrt{2pk}$ in the variable $x=(2j-n)/\sqrt n$. For example, at $p=6$, $n=200$ the half-distances are $33,46,63,75,84$ against $34.6,49.0,69.3,84.9,98.0$
for $k=2,4,8,12,16$; at $p=1.5$, $n=400$, $k=16$ it is $68$ against $69.3$. The window of Lemma 7.1 (with $\lambda=0$) is $\sqrt{a_p/(pb_p)}$ times
wider: $1.55$ at $p=6$, $1.21$ at $p=1.5$. So Lemma 7.1 has the right order and a constant within a factor $1.6$ of the observed one.

*Gaussian limit [heuristic for the limit; numerical for the values].* For fixed $k$ and $n\to\infty$, with $x=(2j-n)/\sqrt n$ the
central limit theorem suggests $\sqrt n\,r_1\to F_p(k):=\sup_{\deg H\le k}\|H'\|_{L^p(\gamma)}/\|H\|_{L^p(\gamma)}$ ($\gamma$ the standard Gaussian),
and Freud's inequality for the weight $e^{-x^2/(2p)}$ (classical, all $1\le p\le\infty$; exact form and constant not re-checked) gives
$F_p(k)\le C_p\sqrt k$. `code_B/gauss_limit.py` (Gauss–Hermite quadrature, exact for $p=6$; outputs `gauss_limit_p6.jsonl`,
`gauss_limit_p1.5.jsonl`) gives $F_6(k)/\sqrt k=0.610,0.595,0.587,0.575,0.564$ for $k=2,4,8,12,16$ (discrete $n=200$: $0.614,0.606,0.613,0.630,0.652$)
and $F_{1.5}(k)/\sqrt k=1.126,1.139,1.147,1.155$ for $k=2,4,8,16$ (discrete: $1.142$ at $k=8,16$). Both are close to $\sqrt{2/p}$
($0.577$, $1.155$), the local zero frequency at the centre of the Gaussian Mhaskar–Rakhmanov–Saff interval $[-\sqrt{2pk},\sqrt{2pk}]$
for the weight $e^{-x^2/(2p)}$. So for $k\ll n$ the discrete ratio is the continuous Freud ratio, with a correction growing in $k/n$
(at $p=6$ the ratio discrete/continuous is $1.006,1.018,1.044,1.096,1.155$); the difficulty is uniformity in $n$ at $k=\varepsilon n$.

## 6. Why the power trick stops at $p\in4\mathbb N+2$ [proved, unless tagged otherwise]

**6.1 No other polynomial substitute.** The proof of Theorem 2.3 uses a function $\Phi$ with (a) $|a-b|^p\le C|\Phi(a)-\Phi(b)|^2$ for
all real $a,b$ (to dominate $|D_ig|^p$ pointwise), (b) $\Phi^2\le C|x|^p$ (so that $\|\Phi(g)\|_2^2\le C\|g\|_p^p$; testing on constant
$g$ shows (b) is necessary), and (c) $\Phi$ a polynomial (so that $\deg\Phi(g)\le(\deg\Phi)k$).
*Claim [proved]:* (a)–(c) force $p/2$ to be an odd integer and $\Phi=cx^{p/2}$. Indeed (b) gives $|\Phi(x)|\le C|x|^{p/2}$, so
$\deg\Phi\le p/2$ (as $x\to\infty$) and $\Phi$ vanishes to order $\ge p/2$ at $0$; hence $\Phi=cx^{r}$ with $r=p/2\in\mathbb N$, or $\Phi=0$.
If $r$ is even, $\Phi(a)=\Phi(-a)$ and (a) fails at $b=-a\ne0$. The same holds with several functions,
$|a-b|^p\le C\sum_l|\Phi_l(a)-\Phi_l(b)|^2$, since each $\Phi_l$ satisfies (b).
Without (c), $\deg\Phi(g)$ is uncontrolled. For even $r$ the failure is structural: $g^r=(w_{[n]}g)^r$, while $D_i(w_{[n]}g)=w_{[n]}E_ig$, so
any argument that sees $g$ only through even powers cannot distinguish the low-degree $g$ from the top-tail $w_{[n]}g$.

**6.2 Bilinear variants lose.** Using $|a-b|^p\le C(\Phi(a)-\Phi(b))(\Psi(a)-\Psi(b))$ with $\Phi=x^r$, $\Psi=x^s$, $r+s=p$, gives
$\sum_i\|D_ig\|_p^p\le C\,\mathcal E(g^r,g^s)\le C\sqrt{rs}\,k\,\|g\|_{2r}^r\|g\|_{2s}^s$, and $\|g\|_{2r}^r\|g\|_{2s}^s\ge\|g\|_p^p$ (Cauchy–Schwarz):
the wrong direction unless $r=s$. Likewise, Hölder interpolation between the proved exponents $2$ and $6$ bounds $\|D_ig\|_p^p$ by
products $(\mathbb E\ldots^2)^{1-\theta}(\mathbb E\ldots^6)^\theta$, and $(\mathbb E g^2)^{1-\theta}(\mathbb E g^6)^\theta\ge\mathbb E|g|^p$ (log-convexity): wrong direction.

**6.3 Stroock–Varopoulos is circular.** For every $p\ge2$, (2.1) and the Stroock–Varopoulos inequality
$(\phi_{p/2}(a)-\phi_{p/2}(b))^2\le\frac{p^2}{4(p-1)}(a-b)(\phi_{p-1}(a)-\phi_{p-1}(b))$ give
$\sum_i\|D_ig\|_p^p\le\frac{p^2}{4(p-1)}\mathbb E[(\Delta g)\phi_{p-1}(g)]\le\frac{p^2}{4(p-1)}\|\Delta g\|_p\|g\|_p^{p-1}$. So Conjecture 4.1 with a constant
would follow from the linear Bernstein–Markov inequality $\|\Delta g\|_p\le C_pk\|g\|_p$ (open for general real $g$: `NOTE.md` line 62,
and the paper's remark after Problem prob:L1), which already implies prob:L1 directly. At $p=4$: $(D_ig)(D_i g^3)=(D_ig)^2(3(E_ig)^2+(D_ig)^2)\ge(D_ig)^4$, so $\sum_i\|D_ig\|_4^4\le\langle\Delta g,g^3\rangle$; same circle.
*Constant 1, and an equivalence [proved].* For $p\ge2$, Lemma 2.1 with $q=p-1$ gives $|D_i\phi_{p-1}(g)|\ge|D_ig|^{p-1}$, and
$D_ig\cdot D_i\phi_{p-1}(g)\ge0$ pointwise ($\phi_{p-1}$ is increasing), so $|D_ig|^p\le D_ig\cdot D_i\phi_{p-1}(g)$ and, summing,
$\sum_i\|D_ig\|_p^p\le\mathcal E_p(g):=\mathbb E[(\Delta g)\phi_{p-1}(g)]$ for every real $g$. Hence, for $p\ge2$ and $\eta<1$: if
$\mathcal E_p(g)\le\eta n\|g\|_p^p$ on $\mathcal P^n_k$ then $\|\Delta g\|_p\le n^{1-1/p}\mathcal E_p(g)^{1/p}\le\eta^{1/p}n\|g\|_p$ there; conversely
$\mathcal E_p(g)\le\|\Delta g\|_p\|g\|_p^{p-1}$. So prob:L1 at $p\ge2$ is equivalent to this numerical-range bound. By Lemma refl,
$n\|g\|_p^p-\mathcal E_p(g)=\mathcal E_p(w_{[n]}g)$, so the bound says $\mathcal E_p(f)\ge(1-\eta)n\|f\|_p^p$ on $\mathcal T^n_{n-k}$. That is the derivative
form of (C1), which makes the implication (C1) $\Rightarrow$ (B) of Corollary D quantitative at $p\ge2$, with $1-c=\eta^{1/p}$. It still does
not prove anything new.

**6.4 What $g^2$ gives at $p=4$.** $D_i(g^2)=2(E_ig)(D_ig)$ and $\deg g^2\le2k$ give $\sum_i\mathbb E[(E_ig)^2(D_ig)^2]\le\frac k2\mathbb Eg^4$, and
$\mathbb Eg^4=\mathbb E[(E_ig)^4+6(E_ig)^2(D_ig)^2+(D_ig)^4]$ for each $i$. So Conjecture 4.1 at $p=4$ is equivalent to
$\sum_i\mathbb E(E_ig)^4+6\sum_i\mathbb E(E_ig)^2(D_ig)^2\ge(n-k)\mathbb Eg^4$, a lower bound on the averaged parts. The control of the mixed term
does not control $\sum_i\mathbb E(D_ig)^4$ where $E_ig$ is small (where $\sigma_ig\approx-g$), which is exactly the top-tail behaviour of 6.1.

**6.5 Tilted product measures [heuristic, failed].** Applying the $p=6$ (or $p=2$) bound in the $q$-biased measures $\mu_q$ (for
symmetric $g$ this is the binomial law $\mathrm{Bin}(n,q)$, for which the same degree count holds) and mixing over $q$ yields weighted
inequalities with weights $\beta_\pi(j)=\int\binom nj q^j(1-q)^{n-j}\pi(dq)$. Using Hölder with the weight $\beta_\pi\approx w|G|^{p-6}$ (which
needs $\log|G|$ concave-like, true for the envelope of a real-rooted polynomial in its oscillation region) would give prob:sym for all
$p<6$ if $\beta_\pi$ could follow $|G|$. It cannot: binomial mixtures vary on the scale $\sqrt n$ in $j$, while a polynomial of degree $\varepsilon n$
can concentrate its mass on a window of length $\asymp\varepsilon^{-1/2}$ (reproducing kernel), and for such $G$ the Hölder step loses a factor
$\asymp(\sqrt n\cdot\varepsilon^{1/2})^{1-p/6}=k^{(1-p/6)/2}$.

## 7. The remaining gap: the smallest missing lemmas

**Lemma 7.1 (localization is free) [proved].** Let $1<p<\infty$ and set $a_p=\frac p2\log(2p-1)$, $b_p=\frac12$ if $p\ge2$, and
$a_p=\frac{4-p}2\log3$, $b_p=1-\frac p4$ if $1<p<2$. For every real $f$ on $\Omega_n$ of degree $\le k$ (symmetric or not) and every $\lambda\ge0$,
$$\mathbb E\Big[|f|^p\,\mathbf 1\Big\{\big|\textstyle\sum_ix_i\big|\ge s\Big\}\Big]\le2e^{-\lambda}\|f\|_p^p,\qquad s=\sqrt{2n(a_pk+\lambda)/b_p}.$$
For symmetric $f=G(j)$ the event is $|j-\frac n2|\ge\frac s2$; with $k=\varepsilon n$ the window $|j-\frac n2|<\frac s2$ has half-width
$\sqrt{(a_p\varepsilon+\lambda/n)/(2b_p)}\;n$, i.e. of order $\sqrt\varepsilon\,n$, as the Mhaskar–Rakhmanov–Saff heuristic predicts.

*Proof.* Let $A$ be the event and $q=2p$ if $p\ge2$, $q=4$ if $p<2$. Hölder: $\mathbb E[|f|^p\mathbf 1_A]\le\|f\|_q^p\,\mu(A)^{1-p/q}$, and $1-p/q=b_p$.
Hypercontractivity for degree $\le k$ (Bonami): $\|f\|_q\le(q-1)^{k/2}\|f\|_2$ for $q\ge2$. If $p\ge2$, $\|f\|_2\le\|f\|_p$, so $\|f\|_q^p\le(2p-1)^{pk/2}\|f\|_p^p=e^{a_pk}\|f\|_p^p$.
If $1<p<2$, log-convexity gives $\|f\|_2\le\|f\|_p^\theta\|f\|_4^{1-\theta}$ with $\theta=\frac p{4-p}$, so $\|f\|_4\le3^{k/2}\|f\|_p^\theta\|f\|_4^{1-\theta}$, i.e.
$\|f\|_4\le3^{k/(2\theta)}\|f\|_p$ and $\|f\|_4^p\le3^{k(4-p)/2}\|f\|_p^p=e^{a_pk}\|f\|_p^p$. Hoeffding: $\mu(A)\le2e^{-s^2/(2n)}$, so
$\mu(A)^{b_p}\le2e^{-b_ps^2/(2n)}=2e^{-a_pk-\lambda}$. $\square$

So the localization half of the suggested route costs nothing (hypercontractivity is harmless here because it is paid against the
exponentially small measure of the outer region, not against $\|f\|_p$). What remains is purely local: on the window, where
$w_{j+1}/w_j=\frac{n-j}{j+1}=e^{O(\sqrt\varepsilon)}$, a Bernstein inequality for $\nabla G$. Precisely: Lemma 7.1 applied to $f=D_1g$ (also of
degree $\le k$) gives $\|D_1g\|_p^p\le(1-2e^{-\lambda})^{-1}\,\mathbb E[|D_1g|^p\mathbf 1_{A^c}]$, so prob:sym follows once
$\mathbb E[|D_1g|^p\mathbf 1_{A^c}]\le(1-c)^p(1-2e^{-\lambda})\|g\|_p^p$ for one fixed $\lambda>\log2$ (then $\|\Delta g\|_p\le n\|D_1g\|_p\le(1-c)n\|g\|_p$).

For the symmetric problem and $1<p<\infty$, $p\notin4\mathbb N+2$, prob:sym follows from either of the following one-dimensional statements.

**Lemma (L2)$_p$ (discrete Freud inequality for the binomial weight) [open].** There are $A_p<\infty$ and $\varepsilon_p>0$ such that for all $n$, all
$k\le\varepsilon_pn$ and all polynomials $G$ of degree $\le k$:
$$\tfrac12\|G(\cdot+1)-G\|_{L^p(\mathrm{Bin}(n-1,\frac12))}\le A_p\sqrt{k/n}\;\|G\|_{L^p(\mathrm{Bin}(n,\frac12))}.$$
*(L2)$_p$ implies prob:sym [proved]:* for symmetric $g$, $\|D_ig\|_p=\|D_1g\|_p$ is the left side, so $\|\Delta g\|_p\le\sum_i\|D_ig\|_p\le A_p\sqrt\varepsilon\,n\|g\|_p$
for $k\le\varepsilon n$; take $\varepsilon<\min\{\varepsilon_p,A_p^{-2}\}$, $c=1-A_p\sqrt\varepsilon$.
*Evidence [numerical]:* at $n=200$, the largest ratio (left side)/($\sqrt{k/n}\,\|G\|$) found is $\le0.83$ ($p=6$, $k\le32$), $\le0.81$ ($p=4$, $k\le32$),
$\le0.96$ ($p=3$, $k\le64$), $\le1.15$ ($p=1.5$, all $k\le100$), $\le1.26$ ($p=1.25$, all $k\le100$); at fixed $k/n\le0.08$ the ratio is
unchanged (to $1\%$) from $n=200$ to $n=400$; for fixed $k$ the Gaussian limit is Freud's inequality (§5). *Route:* the localization step is Lemma 7.1 (the $L^p$ mass of $w|G|^p$ sits in $|j-\frac n2|\le C_p\sqrt{\varepsilon}n$,
where $w_{j+1}/w_j\in[e^{-C'\sqrt\varepsilon},e^{C'\sqrt\varepsilon}]$); what is missing is a local Bernstein inequality on that window. For
continuous Freud weights this step is classical (polynomial approximation of the weight on the window plus Bernstein's inequality on
an interval); the discrete version must cope with polynomials of degree $\asymp k$ sampled on a window of $\asymp\sqrt{kn}$ lattice points,
where sampled and continuous norms are comparable only away from the window's ends. Lemma 7.1 uses $p<\infty$, as it must
(prop:linf: the $L^\infty$ version fails for $k\gtrsim\sqrt n$).

**Lemma (L2$'$)$_p$, $p\ge2$ (weaker, sufficient) [open].** For symmetric $g$ of degree $\le k\le\varepsilon_pn$: $n\|D_1g\|_p^p\le C_pk\|g\|_p^p$.
It follows from (L2)$_p$ with $C_p=A_p^p$ (since $(k/n)^{p/2-1}\le1$), and it gives prob:sym for $\varepsilon<\min\{\varepsilon_p,1/C_p\}$, $c=1-(C_p\varepsilon)^{1/p}$.
It is the symmetric case of Conjecture 4.1 with a constant; Theorem 2.3 proves it (for all $g$, all $k$) at $p\in4\mathbb N+2$ with $C_p=p/2$.
Numerically $C_p=1$ suffices at $n=200$ for $p=3,4,6$ and all computed $k\le199$ (§4, item 3). For $1<p<2$ this form is false
(§4, item 4) and (L2)$_p$ is the right statement.

## 8. Bottom line

*Proved.* Problem prob:L1, hence prob:sym, at $p\in\{6,10,14,\dots\}$ for all real or complex $g$ (Corollary 2.4: any $\varepsilon<2/p$,
$c=1-(p\varepsilon/2)^{1/p}$); the conjecture in the forms (W), (C1), (C2) at these $p$ for tails of level $d>(1-2/p)n$ (Corollary 3.1);
the transfer $q\to mq$, $m$ odd, for prob:L1 and prob:sym (Proposition 3.2), so that $p\in(1,3]$ is the whole problem; and the
localization half of the suggested route (Lemma 7.1).

*Smallest missing lemma.* (L2)$_p$ for $p\in(1,3]$, $p\ne2$, or just its local form: there are $\varepsilon>0$, $\theta<1$ and $\lambda$ with
$2e^{-\lambda}<1-\theta$ such that $\mathbb E[|D_1g|^p\mathbf 1\{|\sum_ix_i|<s\}]\le\theta\|g\|_p^p$ for all $n$ and all symmetric $g$ of degree
$k\le\varepsilon n$, with $s=s(k,\lambda)$ as in Lemma 7.1 (then prob:sym holds with $(1-c)^p=\theta/(1-2e^{-\lambda})$, by the reduction after
Lemma 7.1). For example $p=4=3\cdot\frac43$ would follow from the case $p=\frac43$ via Proposition 3.2. Evidence: at $n=200$ the ratio
$\|D_1g\|_p/(\sqrt{k/n}\|g\|_p)$ is at most $0.96$ ($p=3$, $k\le64$), $1.15$ ($p=1.5$) and $1.26$ ($p=1.25$, both for all $k\le100$); it is
unchanged from $n=200$ to $n=400$ at fixed $k/n\le0.08$; and for fixed $k$ it matches the Gaussian (Freud) constant, which is close to
$\sqrt{2/p}$ (§5).

*Strongest numerical conjecture.* Conjecture 4.1, which would give (W) and (C1) with constant $1/p$ at all levels for every $p\ge2$.

## 9. Claims ledger

| # | Claim | Tag |
|---|---|---|
| 1 | Lemma 2.1: $\lvert\phi_q(a)-\phi_q(b)\rvert\ge2^{1-q}\lvert a-b\rvert^q$, $q\ge1$ | [proved] |
| 2 | Lemma 2.2 and (2.1): $\sum_i\lVert D_ig\rVert_p^p\le\mathcal E(\phi_{p/2}(g))$, all real $g$, $p\ge2$ | [proved] |
| 3 | Theorem 2.3: $\sum_i\lVert D_ig\rVert_p^p\le\min\{mk,n\}\lVert g\rVert_p^p$ and $\lVert\Delta g\rVert_p\le n^{1-1/p}(mk)^{1/p}\lVert g\rVert_p$, $p=2m$, $m$ odd, real or complex $g\in\mathcal P^n_k$ | [proved] |
| 4 | Corollary 2.4: prob:L1 (so prob:sym) at $p\in\{6,10,14,\dots\}$, $\varepsilon<2/p$, $c=1-(p\varepsilon/2)^{1/p}$ | [proved] |
| 5 | Corollary 3.1: (W), (C1), (C2) at $p\in4\mathbb N+2$ for real tails of level $d>(1-2/p)n$ | [proved] |
| 5a | Proposition 3.2: prob:L1 / prob:sym at $q$ implies the same at $mq$, $m$ odd; so $(1,3]$ suffices | [proved] |
| 6 | Conjecture 4.1, $\sum_i\lVert D_ig\rVert_p^p\le k\lVert g\rVert_p^p$, $p\ge2$ | [numerical] |
| 7 | Proposition 4.2: Conjecture 4.1 (with constant $C_p$) implies (W), (C1) with rate $n(1-(C_p(1-d/n))^{1/p})$; with $C_p=1$, constant $1/p$ at all levels | [proved] |
| 8 | Characters are strict local maxima of the ratio in Conjecture 4.1 | [proved] |
| 9 | Symmetric scaling $r_1\approx0.61\sqrt{k/n}$ at $n=200$, $p=6$, $k\le16$; edge transition near $k/n\approx0.2$; $r_1/\sqrt{k/n}$ unchanged from $n=200$ to $n=400$ at fixed $k/n\le0.08$ ($p=1.5,3,6$) | [numerical] |
| 10 | $r_\Delta/n\le0.80$ at $n=200$, $p=6$, all $k\le100$ | [numerical] |
| 11 | 6.1: (a)–(c) force $p\in\{2\}\cup(4\mathbb N+2)$ | [proved] |
| 12 | 6.2–6.4: bilinear, Hölder, Stroock–Varopoulos and $g^2$ variants do not close | [proved] (each a short computation) / route [failed] |
| 12a | 6.3: $\sum_i\lVert D_ig\rVert_p^p\le\mathbb E[(\Delta g)\phi_{p-1}(g)]$ for all real $g$, $p\ge2$; prob:L1 at $p\ge2$ $\Leftrightarrow$ numerical-range bound $\Leftrightarrow$ derivative form of (C1) on top tails | [proved] (no new case) |
| 13 | 6.5: tilted-measure mixtures | [heuristic], route [failed] |
| 13a | Lemma 7.1: localization of the $L^p$ mass of degree-$k$ polynomials to $\lvert\sum_ix_i\rvert\lesssim\sqrt{kn}$ | [proved] |
| 14 | (L2)$_p$ implies prob:sym; (L2$'$)$_p$ implies prob:sym ($p\ge2$) | [proved] |
| 15 | (L2)$_p$ and (L2$'$)$_p$ themselves, for $p\notin4\mathbb N+2$ | open; evidence [numerical] |
| 16 | Novelty of Theorem 2.3 and Proposition 3.2 (closest known: the $\lVert f\rVert_\infty$ version of Filmus–Hatami–Keller–Lifshitz) | two quick searches only; full pass not done |
