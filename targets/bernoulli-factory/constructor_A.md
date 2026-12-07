# Constructor A — bernoulli-factory (HNP Conjecture 34, P047-Q1 / N185)

Mechanism A: a direct (non-iterated) quasi-interpolant $f_n=\sum_k\lambda_{n,k}(f)\,p_{n,k}$ whose degree-$n$ Bernstein coefficients
are local functionals $\lambda_{n,k}$ at scale $\Delta_n(k/n)$ that reproduce the Bernstein coefficients of all polynomials of degree
$\le r+1$; consistency comes from exactness of degree elevation on $\Pi_{r+1}$ plus a log-free local polynomial approximation of
functions with Zygmund $r$-th derivative; then HNP's barrier $\varphi_n$ (their Step 5, valid for every $\alpha>0$) is added and subtracted.

Tags: [proved] = complete proof written here (NOT yet audited); [numerical] = evidence only; [cited] = external theorem, hypotheses
stated.

## 0. Main result

**Theorem A [proved here, pending hostile audit and blind reconstruction].** Let $r\ge0$ be an integer, $\alpha=r+1$,
$\delta\in(0,\frac12)$, $f\in C^r[0,1]$ with $\delta\le f\le1-\delta$ and
$$|f^{(r)}(u+t)-2f^{(r)}(u)+f^{(r)}(u-t)|\le Mt\qquad(0\le u-t<u+t\le1).$$
Then there are polynomials $g_n=\sum_{k=0}^na(n,k)p_{n,k}$, $h_n=\sum_{k=0}^nb(n,k)p_{n,k}$ ($n\ge1$) such that
(i) $0\le a(n,k)\le b(n,k)\le1$; (ii′) $\binom nka(n,k),\binom nkb(n,k)\in2^{-n}\mathbb Z$; (iii) $g_n\le f\le h_n$ on $[0,1]$;
(iv) $g_m\preceq_ng_n$ and $h_n\preceq_nh_m$ for all $m<n$; and $h_n(x)-g_n(x)\le C\,\Delta_n(x)^{\alpha}$ for all $x\in[0,1]$, $n\ge1$,
with $C$ depending on $r,\delta,M,\|f^{(r)}\|_\infty,\dots$ (see §5). Consequently (Nacu–Peres, HNP Result 3, converse part) there is a
simulation algorithm for an $f(p)$-coin with $\P_p(N>n)\le C\Delta_n(p)^{r+1}$ for all $p\in[0,1]$, $n\ge1$. **This is Conjecture 34.**

**Corollary B [proved modulo HNP Theorem 13].** For $\alpha=r+1\in\N$ and continuous $f:[0,1]\to(0,1)$: $f$ can be simulated at the
rate $\Delta_n^\alpha$ (in the precise sense (i), (ii′), (iii), (iv), (7)) iff $f\in C^r[0,1]$ and $f^{(r)}$ is Zygmund.
($\Leftarrow$: Theorem A with $\delta=\min(\min f,1-\max f)>0$. $\Rightarrow$: since $\Delta_n^{r+1}\le\Delta_n^{\alpha'}$, the converse
part of HNP Theorem 8 with any $\alpha'\in(r,r+1)$ gives $f\in C^{\alpha'}\subset C^r$, and HNP Theorem 13 gives the Zygmund bound
for $f^{(r)}$.)

**Remark (reading of "(i)–(iv)").** Conjecture 34 says "conditions (i)–(iv) of Result 3". With the literal integrality (ii) the
conjecture is false for every $f$ with $0<f(0)<1$: $\binom n0=1$ forces $g_n(0)=a(n,0)\in\{0\}$ and $h_n(0)=b(n,0)\in\{1\}$, so
$h_n(0)-g_n(0)=1$. Hence (ii′) (fair coin available), as in HNP Theorems 8 and 13, is the intended reading; Theorem A uses it.

**Remark (why HNP's obstruction disappears).** HNP build $f_n=f_{n/b}+Q_{n,r}(f-f_{n/b})$ with Lorentz operators $Q_{n,r}$ that use
derivatives up to order $r=\lceil\alpha\rceil-1$ and reproduce $\Pi_r$. At $\alpha=r+1$ two things fail: the degree-$r$ Taylor remainder
of $f$ loses $\log(1/|y-x|)$, and the contraction $b^{(\alpha-r-1)/2}$ in their Steps 1–2 becomes 1. Here: (1) the functionals use
only values of $f$, reproduce $\Pi_{r+1}$, and the top Taylor coefficient is replaced by a chord slope of $f^{(r)}$ *at the local scale*
$\Delta$, which makes the remainder log-free (Lemma 6); (2) there is no iteration: the coefficient increments between levels are
controlled directly, because both levels reproduce the Bernstein coefficients of the same local polynomial (Proposition 7(B)).

## 1. Notation and elementary facts

- $p_{n,k}(x)=\binom nkx^k(1-x)^{n-k}$. For $P\in\Pi_n$ write $c^{(n)}(P)=(c^{(n)}_k(P))_{k=0}^n$ for its degree-$n$ Bernstein
  coefficients: $P=\sum_kc^{(n)}_k(P)p_{n,k}$. $\mathcal B_n^+$, $\preceq_n$, $\Delta_n$ as in NOTE.md.
- Degree elevation. For $m\le n$ and $a\in\mathbb R^{m+1}$: $\sum_ja_jp_{m,j}=\sum_k(E_{m\to n}a)_kp_{n,k}$ with
  $(E_{m\to n}a)_k=\sum_jH_{n,m}(k,j)a_j$, $H_{n,m}(k,j)=\binom mj\binom{n-m}{k-j}/\binom nk\ge0$, $\sum_jH_{n,m}(k,j)=1$
  (multiply by $(x+1-x)^{n-m}$ and expand). Hence $E_{m\to n}$ preserves $\ge0$ coordinatewise, maps the constant vector $\mathbf 1$ to
  $\mathbf 1$, so $\mathcal B_m^+\subset\mathcal B_n^+$; and, by uniqueness of the Bernstein representation,
  $$E_{m\to n}c^{(m)}(P)=c^{(n)}(P)\qquad(P\in\Pi_m).\tag{1.1}$$
- Hypergeometric identity: $H_{n,m}(k,j)=\binom kj\binom{n-k}{m-j}/\binom nm$, i.e. $H_{n,m}(k,\cdot)$ is the law of the number of
  ones in a sample of size $m$ drawn without replacement from an urn with $k$ ones and $n-k$ zeros (check by expanding factorials).

**Lemma 1 (comparison of $\Delta_n$) [proved].** For $x,\xi\in[0,1]$: $\Delta_n(\xi)\le\frac32\Delta_n(x)+\frac12|x-\xi|$. For
$m\le n\le2m$: $\Delta_n\le\Delta_m\le2\Delta_n$.

*Proof.* $\phi(x)=\sqrt{x(1-x)}$ satisfies $|\phi(x)-\phi(\xi)|\le\sqrt{|\phi(x)^2-\phi(\xi)^2|}=\sqrt{|x-\xi||1-x-\xi|}\le\sqrt{|x-\xi|}$
(using $|a-b|^2\le|a^2-b^2|$ for $a,b\ge0$). Hence $\phi(\xi)/\sqrt n\le\phi(x)/\sqrt n+\sqrt{|x-\xi|\cdot\frac1n}
\le\Delta_n(x)+\frac12(|x-\xi|+\frac1n)\le\frac32\Delta_n(x)+\frac12|x-\xi|$, and $\frac1n\le\Delta_n(x)$. The second claim:
$\sqrt{x(1-x)/m}\le\sqrt2\sqrt{x(1-x)/n}$ and $1/m\le2/n$. $\square$

(This is a sharpened form of HNP Lemma 12.)

**Lemma 2 (moments) [proved; (a) is Lorentz 1963, Lemma 1 = HNP Lemma 17 with $\ell=0$].** For every real $p\ge0$ there is $C_p$
such that
(a) $\sum_{k=0}^n|\frac kn-x|^pp_{n,k}(x)\le C_p\Delta_n(x)^p$ for $x\in[0,1]$, $n\ge1$;
(b) for $1\le m\le n$, $0\le k\le n$, $x=k/n$: $\sum_jH_{n,m}(k,j)|\frac jm-x|^p\le C_p\Delta_m(x)^p$.

*Proof.* (a) Let $X\sim\mathrm{Bin}(n,x)$, $Z=X-nx$. Its cumulants are $\kappa_1(Z)=0$ and $\kappa_j(Z)=n\kappa_j(x)$ ($j\ge2$), where
$\kappa_j(x)$ is the $j$-th cumulant of Bernoulli$(x)$, i.e. $j!$ times the $t^j$-coefficient of $\log(1+x(e^t-1))$. This is a
polynomial in $x$ (only the terms $x^i(e^t-1)^i/i$, $i\le j$, contribute), and for $j\ge2$ it vanishes at $x=0,1$ (degenerate laws).
So $|\kappa_j(x)|\le c_jx(1-x)$ on $[0,1]$. The moment–cumulant formula $EZ^j=\sum_\pi\prod_{B\in\pi}\kappa_{|B|}(Z)$ (sum over set
partitions of $\{1,\dots,j\}$; blocks of size 1 contribute 0) gives $|EZ^{2s}|\le C\sum_{1\le b\le s}(nx(1-x))^b\le
C'_s\max(1,nx(1-x))^s=C'_s(n\Delta_n(x))^{2s}$, because $n\Delta_n(x)=\max(1,\sqrt{nx(1-x)})$. For real $p$ take $2s\ge p$ and Lyapunov:
$E|Z|^p\le(EZ^{2s})^{p/2s}$. Divide by $n^p$.
(b) $H_{n,m}(k,\cdot)$ is the law of $S$ = number of ones in $m$ draws without replacement from $k$ ones and $n-k$ zeros. Hoeffding's
theorem [cited: W. Hoeffding, JASA 58 (1963), Theorem 4: for a sample without replacement from a finite population of reals, $Ef(S)\le
Ef(S')$ for every continuous convex $f$, where $S'$ is the sum for the sample with replacement] applied to the convex function
$s\mapsto|s/m-x|^p$ ($p\ge1$; for $p<1$ use Lyapunov from $p=1$) gives $E|S/m-x|^p\le E|S'/m-x|^p$ with $S'\sim\mathrm{Bin}(m,k/n)$,
and (a) at level $m$ finishes. $\square$

**Lemma 3 (blossom moments) [proved].** For $0\le k\le n$, $x=k/n$, $j\ge0$, let $\mu_{n,j}(x):=c^{(n)}_k\big((y-x)^j\big)$ (the $k$-th
degree-$n$ Bernstein coefficient of $y\mapsto(y-x)^j$; requires $j\le n$). Then $\mu_{n,0}=1$, $\mu_{n,1}(k/n)=0$,
$$\mu_{n,j}(k/n)=\binom nj^{-1}[t^j]\,(1+t(1-x))^k(1-tx)^{n-k},\qquad|\mu_{n,j}(k/n)|\le A_j\Delta_n(k/n)^j\quad(n\ge2j),$$
with $A_j=e\,j!\,4^j$. Consequently, for $P\in\Pi_q$, $q\le n$:
$$c^{(n)}_k(P)=\sum_{j=0}^qP^{(j)}(k/n)\,\mu_{n,j}(k/n)/j!.\tag{1.2}$$

*Proof.* Write $y-\xi=(1-\xi)y-\xi(1-y)$ and $1=y+(1-y)$. Then
$(y-\xi)^j(y+1-y)^{n-j}=\sum_{i,l}\binom ji\binom{n-j}l(1-\xi)^i(-\xi)^{j-i}y^{i+l}(1-y)^{n-i-l}$, so
$c^{(n)}_k((y-\xi)^j)=\sum_i\binom ji\binom{n-j}{k-i}(1-\xi)^i(-\xi)^{j-i}/\binom nk=\sum_i\binom ki\binom{n-k}{j-i}(1-\xi)^i(-\xi)^{j-i}/\binom nj$
(hypergeometric identity), which is the stated coefficient. With $\xi=x=k/n$:
$\log[(1+t(1-x))^k(1-tx)^{n-k}]=n\psi(t)$, $\psi(t)=x\log(1+t(1-x))+(1-x)\log(1-tx)=\sum_{m\ge2}a_mt^m$ (formal series), where
$a_m=\frac{(-1)^{m-1}}m[x(1-x)^m+(1-x)(-x)^m]$; the $m=1$ term is $x(1-x)-(1-x)x=0$, and
$|a_m|\le\frac{x(1-x)}m[(1-x)^{m-1}+x^{m-1}]\le x(1-x)$. Expanding $\exp(n\psi)=\sum_b(n\psi)^b/b!$, the $t^j$-coefficient is a sum over
$b\le j/2$ and compositions $j=m_1+\dots+m_b$, $m_i\ge2$ (at most $2^j$ of them), of $\frac{n^b}{b!}\prod a_{m_i}$; with
$y:=nx(1-x)$ its modulus is $\le2^j\sum_{1\le b\le j/2}y^b/b!\le e\,2^j\max(1,y)^{j/2}$ for $j\ge2$. For $n\ge2j$,
$\binom nj\ge(n/2)^j/j!$. Hence $|\mu_{n,j}|\le e\,j!\,4^j(\max(1,\sqrt y)/n)^j=A_j\Delta_n(x)^j$. (1.2) is Taylor's formula at $k/n$
combined with linearity of $c^{(n)}_k$. $\square$

[numerical] `code_A/quasi.py mu`: $\max_k|\mu_{n,j}(k/n)|/\Delta_n(k/n)^j\to1,2,3,7,20,51$ for $j=2,\dots,7$ ($n\le4096$); the constant
$A_j$ above is crude but sufficient.

**Lemma 4 (norm of a Bernstein coefficient on $\Pi_q$ at scale $\Delta$) [proved].** Let $q\ge1$, $n\ge2q$, $0\le k\le n$, $x=k/n$,
and $I\subset[0,1]$ an interval with $x\in I$ and $|I|\ge\Delta_n(x)/2$. Then for all $P\in\Pi_q$:
$|c^{(n)}_k(P)|\le K_q\|P\|_{L^\infty(I)}$, $K_q:=\sum_{j=0}^qA_j(4q^2)^j/j!$ (with $A_0=1$, $A_1:=0$).

*Proof.* Markov's inequality on an interval of length $L$ [cited: $\|P'\|_{[-1,1]}\le q^2\|P\|_{[-1,1]}$ for $P\in\Pi_q$; rescale and
iterate] gives $\|P^{(j)}\|_{L^\infty(I)}\le(2q^2/|I|)^j\|P\|_{L^\infty(I)}\le(4q^2/\Delta_n(x))^j\|P\|_{L^\infty(I)}$. Insert into (1.2)
with $|\mu_{n,j}(x)|\le A_j\Delta_n(x)^j$ and $x\in I$. $\square$

## 2. Functions with a Zygmund derivative

**Lemma 5 (chord slopes) [proved].** Let $g\in C[0,1]$ with $|g(u+t)-2g(u)+g(u-t)|\le Mt$ for $0\le u-t<u+t\le1$. For a nondegenerate
interval $I=[c,d]\subset[0,1]$ put $\sigma(I)=(g(d)-g(c))/(d-c)$.
(a) If $\ell$ is the chord of $g$ over $[u,v]\subset[0,1]$, then $|g-\ell|\le M(v-u)/2$ on $[u,v]$.
(b) If $I\subset J$, then $|\sigma(I)-\sigma(J)|\le M|J|/|I|$.
(c) If $I\subset J$, then $|\sigma(I)-\sigma(J)|\le2M(1+\log_2(|J|/|I|))$.
(d) If $J_1,J_2\subset K$ (intervals in $[0,1]$), then $|\sigma(J_1)-\sigma(J_2)|\le2M(2+\log_2\frac{|K|}{|J_1|}+\log_2\frac{|K|}{|J_2|})$.

*Proof.* (a) $L=v-u$, $e=g-\ell$, $e(u)=e(v)=0$; $\ell$ has zero second differences. Let $D_i$ be the max of $|e|$ over the dyadic points
of level $i$ of $[u,v]$. A level-$(i+1)$ point $y$ is the midpoint of level-$\le i$ points $y\pm t$, $t=L2^{-i-1}$, so
$|e(y)|\le\frac12(|e(y-t)|+|e(y+t)|)+\frac12|g(y+t)-2g(y)+g(y-t)|\le D_i+ML2^{-i-2}$. Hence $D_i\le ML/2$ for all $i$, and by
continuity $|e|\le ML/2$ on $[u,v]$.
(b) With $\ell_J$ the chord over $J$: $\sigma(I)-\sigma(J)=[e(d)-e(c)]/|I|$ where $e=g-\ell_J$; use (a) on $J$.
(c) If $\rho=|J|/|I|\le2$ use (b). Otherwise choose $I=I_0\subset I_1\subset\dots\subset I_p=J$ with $|I_{i+1}|=\min(2|I_i|,|J|)$
(possible: any length in $[|I_i|,|J|]$ is attained by an interval containing $I_i$ inside $J$), $p=\lceil\log_2\rho\rceil$; each step costs
$\le2M$ by (b).
(d) Triangle inequality through $\sigma(K)$ and (c). $\square$

**Lemma 6 (log-free local polynomial approximation) [proved].** Let $r\ge0$, $f\in C^r[0,1]$, and let $g=f^{(r)}$ satisfy the hypothesis
of Lemma 5. Let $x\in[0,1]$, $0<\Delta\le1$, $J\subset[0,1]$ an interval with $x\in J$, $|J|=\Delta$, $s:=\sigma(J)$, and
$$P_x(y):=\sum_{i=0}^rf^{(i)}(x)\frac{(y-x)^i}{i!}+s\frac{(y-x)^{r+1}}{(r+1)!}\in\Pi_{r+1},\qquad R_x:=f-P_x.$$
Then $R_x(x)=0$ and for all $y\in[0,1]$:
$$|R_x(y)|\le\frac{8M}{r!}\,\Delta^{r+1}\Big(1+\frac{|y-x|}\Delta\Big)^{r+2}.\tag{2.1}$$

*Proof.* $R_x^{(r)}(t)=g(t)-g(x)-s(t-x)$. For $u=|t-x|>0$, $g(t)-g(x)=(t-x)\sigma([x,t])$ (interval between $x$ and $t$); with
$K=\mathrm{conv}(J\cup\{t\})\subset[0,1]$, $|K|\le\Delta+u$, Lemma 5(d) gives
$|R_x^{(r)}(t)|\le2Mu\,(2+\log_2(1+\Delta/u)+\log_2(1+u/\Delta))$. Since $u\log_2(1+\Delta/u)\le\Delta/\ln2<\frac32\Delta$, this is
$\le4M(u+\Delta)(1+\log_2(1+u/\Delta))\le8M\Delta(1+u/\Delta)^2$ (using $1+\log_2(1+z)\le2(1+z)$). The bound is nondecreasing in $u$.
For $r=0$ this is (2.1). For $r\ge1$, $R_x^{(i)}(x)=0$ for $i\le r$ and Taylor's formula with integral remainder
$R_x(y)=\int_x^y\frac{(y-t)^{r-1}}{(r-1)!}R_x^{(r)}(t)\,dt$ give $|R_x(y)|\le\frac{u^r}{r!}8M\Delta(1+u/\Delta)^2$ with $u=|y-x|$, and
$u^r\le\Delta^r(1+u/\Delta)^r$. $\square$

Note: the top coefficient $s$ may be as large as $\asymp M\log(1/\Delta)$; this is harmless because it multiplies a polynomial that is
reproduced exactly (Proposition 7). Using the degree-$r$ Taylor polynomial instead (HNP) leaves a remainder
$\asymp M|y-x|^{r+1}\log(1/|y-x|)$, which is the source of their log loss.

## 3. The quasi-interpolant and its three estimates

Fix $r\ge0$, $q=r+1$. For $n\ge2q$ and $0\le k\le n$ let $h_{n,k}=\Delta_n(k/n)/2\ (\le\frac14)$,
$a_{n,k}=\min(\max(k/n-h_{n,k}/2,0),1-h_{n,k})$, $I_{n,k}=[a_{n,k},a_{n,k}+h_{n,k}]\subset[0,1]$ (so $k/n\in I_{n,k}$), nodes
$y_{n,k,i}=a_{n,k}+ih_{n,k}/q$ ($i=0,\dots,q$), $L_{n,k}g\in\Pi_q$ the Lagrange interpolant of $g$ at these nodes, and
$$\lambda_{n,k}(g):=c^{(n)}_k(L_{n,k}g)=\sum_{j=0}^q(L_{n,k}g)^{(j)}(k/n)\,\mu_{n,j}(k/n)/j!,\qquad f_n:=\sum_{k=0}^n\lambda_{n,k}(f)\,p_{n,k}.$$
Properties: (L1) $\lambda_{n,k}(P)=c_k^{(n)}(P)$ for $P\in\Pi_q$ (since $L_{n,k}P=P$); (L2) $\lambda_{n,k}(g)$ depends only on
$g|_{I_{n,k}}$; (L3) $|\lambda_{n,k}(g)|\le K'_q\sup_{I_{n,k}}|g|$, $K'_q:=K_q\Lambda_q$, where $\Lambda_q$ is the Lebesgue constant of
$q+1$ equispaced nodes on an interval (Lemma 4 applies since $|I_{n,k}|=\Delta_n(k/n)/2$).

For $r=0$: $c^{(n)}_k(P)=P(k/n)$ on $\Pi_1$, so $\lambda_{n,k}(g)$ is the linear interpolant of $g$ between the ends of $I_{n,k}$,
evaluated at $k/n$; one may equally take $\lambda_{n,k}(g)=g(k/n)$, i.e. $f_n=B_nf$ (all proofs below go through verbatim with
$I_{n,k}=\{k/n\}$, $K'_1=1$).

**Proposition 7 [proved].** Let $r$, $q$, $f$, $M$ be as in Lemma 6. Then, with constants depending only on $r$:
(A) $|f(x)-f_n(x)|\le C_AM\Delta_n(x)^q$ for all $x\in[0,1]$, $n\ge2q$;
(B) for $m\ge2q$, $n=2m$, $0\le k\le n$: $|\lambda_{n,k}(f)-(E_{m\to n}\lambda_{m,\cdot}(f))_k|\le C_BM\Delta_n(k/n)^q$;
(C) $|\lambda_{n,k}(f)-f(k/n)|\le C_C(f)\,n^{-1/2}$ for all $k$, $n\ge2q$, where
$C_C(f)=K'_q\frac{8M}{r!}(\frac32)^{q+1}+\sum_{j=2}^r\frac{A_j}{j!}\|f^{(j)}\|_\infty+\frac{2A_q}{q!}\|f^{(r)}\|_\infty\mathbf 1_{r\ge1}$.
Explicitly $C_A=K'_q\frac8{r!}2^{2q+1}(1+C_{q+1})$ and $C_B=K'_q\frac8{r!}2^q[(\frac32)^{q+1}+2^{2q+1}(1+C_{q+1})]$, with $C_{q+1}$
from Lemma 2.

*Proof.* (A) Fix $x$, $\Delta=\Delta_n(x)$ ($\le\frac12$), $J=[x,x+\Delta]$ or $[x-\Delta,x]$ inside $[0,1]$, and $P=P_x$, $R=R_x$ from
Lemma 6. By (L1) and $P\in\Pi_q\subset\Pi_n$, $\sum_k\lambda_{n,k}(P)p_{n,k}=\sum_kc_k^{(n)}(P)p_{n,k}=P$. Since $R(x)=0$,
$$f_n(x)-f(x)=\sum_k\lambda_{n,k}(R)p_{n,k}(x),\qquad|f_n(x)-f(x)|\le K'_q\sum_k\sup_{I_{n,k}}|R|\,p_{n,k}(x).$$
For $y\in I_{n,k}$: $|y-k/n|\le h_{n,k}\le\frac34\Delta+\frac14|k/n-x|$ (Lemma 1), so $1+|y-x|/\Delta\le2(1+|k/n-x|/\Delta)$, and by
(2.1) $\sup_{I_{n,k}}|R|\le\frac{8M}{r!}\Delta^q2^{q+1}(1+|k/n-x|/\Delta)^{q+1}\le\frac{8M}{r!}\Delta^q2^{2q+1}(1+|k/n-x|^{q+1}/\Delta^{q+1})$.
Sum against $p_{n,k}(x)$ and use Lemma 2(a).
(B) Fix $k$, $x=k/n$, $\Delta'=\Delta_m(x)\in[\Delta_n(x),2\Delta_n(x)]$ (Lemma 1), $P=P_x$, $R=R_x$ from Lemma 6 at scale $\Delta'$.
By (L1) and (1.1), $(E_{m\to n}\lambda_{m,\cdot}(P))_k=(E_{m\to n}c^{(m)}(P))_k=c^{(n)}_k(P)=\lambda_{n,k}(P)$. Hence the difference
in (B) equals $\lambda_{n,k}(R)-\sum_jH_{n,m}(k,j)\lambda_{m,j}(R)$. First term: $y\in I_{n,k}\Rightarrow|y-x|\le\Delta_n(x)/2\le\Delta'/2$,
so $|\lambda_{n,k}(R)|\le K'_q\frac{8M}{r!}\Delta'^q(\frac32)^{q+1}$. Second: $y\in I_{m,j}\Rightarrow|y-j/m|\le\frac12\Delta_m(j/m)
\le\frac34\Delta'+\frac14|j/m-x|$, so $1+|y-x|/\Delta'\le2(1+|j/m-x|/\Delta')$, $\sup_{I_{m,j}}|R|\le\frac{8M}{r!}\Delta'^q2^{2q+1}
(1+|j/m-x|^{q+1}/\Delta'^{q+1})$; sum against $H_{n,m}(k,j)$ with Lemma 2(b). Finally $\Delta'^q\le2^q\Delta_n(x)^q$.
(C) $x=k/n$, $\Delta=\Delta_n(x)\le n^{-1/2}$, $P=P_x$ at scale $\Delta$. $\lambda_{n,k}(f)-f(x)=\lambda_{n,k}(R)+(c_k^{(n)}(P)-P(x))$.
$|\lambda_{n,k}(R)|\le K'_q\frac{8M}{r!}(\frac32)^{q+1}\Delta^q$. By (1.2), $c_k^{(n)}(P)-P(x)=\sum_{j=2}^qP^{(j)}(x)\mu_{n,j}(x)/j!$; for
$j\le r$, $P^{(j)}(x)=f^{(j)}(x)$; for $j=q\ge2$, $|P^{(q)}|=|s|\le2\|f^{(r)}\|_\infty/\Delta$; with $|\mu_{n,j}|\le A_j\Delta^j$ every term
is $\le(\cdot)\Delta$. $\square$

## 4. The barrier (HNP Step 5, re-proved for every $\alpha>0$)

Let $\alpha>0$, $\theta\ge1$, $\varphi_n(x)=\theta n^{-\alpha}+(x(1-x)/n)^{\alpha/2}$, $B_n\varphi_n=\sum_k\varphi_n(k/n)p_{n,k}$. Note
$\varphi_n\ge\Delta_n^\alpha$ and $\varphi_n\le(\theta+1)\Delta_n^\alpha$.

**Lemma 8 [proved; HNP (want), whose proof does not use $\alpha\notin\N$].** Let $\gamma=(2^{\alpha/2}-1)/2$. There is
$\theta_0=\theta_0(\alpha)\ge1$ such that for $\theta\ge\theta_0$, $m\ge1$, $0\le k\le2m$:
$(E_{m\to2m}(\varphi_m(\cdot/m)))_k=\sum_jH_{2m,m}(k,j)\varphi_m(j/m)\ge(1+\gamma)\varphi_{2m}(k/2m)$.

*Proof.* $x=k/2m$, $\mu=\min(x,1-x)$, $\Upsilon(y)=(y(1-y))^{\alpha/2}$. If $k\in\{0,2m\}$ the law of $j$ is a point mass ($j=0$, resp.
$j=m$) and the claim reads $\theta m^{-\alpha}\ge(1+\gamma)\theta(2m)^{-\alpha}$, true as $1+\gamma\le2^{\alpha/2}\le2^\alpha$. Let
$1\le k\le2m-1$. The law of $j$ ($H_{2m,m}(k,j)=\binom mj\binom m{k-j}/\binom{2m}k$) is symmetric under $j\mapsto k-j$, so $T:=j/m-x$ is
symmetric about 0; $|T|\le\mu$ (from $0\le j\le k$ and $k-m\le j\le m$); $ET^2=x(1-x)/(2m-1)$ (hypergeometric variance
$k\frac12\frac12\frac{2m-k}{2m-1}$, divided by $m^2$).
Claim U: $\frac12(\Upsilon(x+t)+\Upsilon(x-t))\ge\Upsilon(x)(1-c_\alpha t^2/\mu^2)$ for $0\le t\le\mu$, with
$c_\alpha=\max(4,2C'_\alpha c''_\alpha)$, $C'_\alpha=\frac\alpha2|\frac\alpha2-1|+\alpha$, $c''_\alpha=\max(8^{2-\alpha/2},3^{\alpha/2-2})$.
Proof: by symmetry $x\le\frac12$, $\mu=x$. For $t\le\mu/2$, Taylor gives $\frac12(\Upsilon(x+t)+\Upsilon(x-t))-\Upsilon(x)\ge
-\frac{t^2}2\max_{[x-t,x+t]}|\Upsilon''|$. On $[x/2,3x/2]\subset[x/2,\frac34]$: $|\Upsilon''(\xi)|\le C'_\alpha(\xi(1-\xi))^{\alpha/2-2}$
(from $\Upsilon''=\frac\alpha2(\frac\alpha2-1)(\xi(1-\xi))^{\alpha/2-2}(1-2\xi)^2-\alpha(\xi(1-\xi))^{\alpha/2-1}$ and $\xi(1-\xi)\le1$),
and $\xi(1-\xi)\in[x(1-x)/8,3x(1-x)]$, so $|\Upsilon''(\xi)|\le C'_\alpha c''_\alpha\Upsilon(x)(x(1-x))^{-2}\le4C'_\alpha c''_\alpha
\Upsilon(x)/\mu^2$ ($x(1-x)\ge\mu/2$). For $\mu/2<t\le\mu$ the left side is $\ge0\ge$ the right side since $c_\alpha\ge4$.
By symmetry of $T$ and Claim U: $E\Upsilon(j/m)=E\frac12(\Upsilon(x+|T|)+\Upsilon(x-|T|))\ge\Upsilon(x)(1-c_\alpha ET^2/\mu^2)\ge
\Upsilon(x)(1-2c_\alpha/\kappa)$, $\kappa:=\min(k,2m-k)=2m\mu$ (using $x(1-x)\le\mu$, $2m/(2m-1)\le2$). Hence, with
$\eta=1-(1+\gamma)2^{-\alpha/2}=\frac12(1-2^{-\alpha/2})>0$ (also $1-(1+\gamma)2^{-\alpha}\ge\eta$),
$$E\varphi_m(j/m)-(1+\gamma)\varphi_{2m}(x)\ge\eta\theta m^{-\alpha}+m^{-\alpha/2}\Upsilon(x)(\eta-2c_\alpha/\kappa).$$
If $\kappa\ge K_*:=2c_\alpha/\eta$ this is $\ge0$. If $\kappa<K_*$: $\Upsilon(x)\le\mu^{\alpha/2}\le(K_*/2m)^{\alpha/2}$ and the right side
is $\ge m^{-\alpha}(\eta\theta-2c_\alpha(K_*/2)^{\alpha/2})\ge0$ for $\theta\ge\theta_0:=\max(1,2c_\alpha(K_*/2)^{\alpha/2}/\eta)$. $\square$

**Lemma 9 [proved].** For $\theta\ge1$, $n\ge16$, $x\in[0,1]$: $c_\varphi\Delta_n(x)^\alpha\le B_n\varphi_n(x)\le C_\varphi\Delta_n(x)^\alpha$,
$c_\varphi=\frac14 8^{-\alpha/2}$, $C_\varphi=(\theta+1)2^\alpha((\frac32)^\alpha+C_\alpha)$ ($C_\alpha$ from Lemma 2).

*Proof.* Upper: $\varphi_n(k/n)\le(\theta+1)\Delta_n(k/n)^\alpha\le(\theta+1)2^\alpha((\frac32)^\alpha\Delta_n(x)^\alpha+2^{-\alpha}|k/n-x|^\alpha)$
by Lemma 1; sum with Lemma 2(a). Lower: if $nx(1-x)<8$ then $\Delta_n^\alpha<8^{\alpha/2}n^{-\alpha}\le8^{\alpha/2}B_n\varphi_n$. If
$nx(1-x)\ge8$, say $x\le\frac12$, $X\sim\mathrm{Bin}(n,x)$: Chebyshev gives $P(X<nx/2)\le4/(nx)\le\frac12$ and
$P(X>3n/4)\le16x(1-x)/n\le\frac14$, so with probability $\ge\frac14$, $\frac Xn(1-\frac Xn)\ge\frac x2\cdot\frac14\ge\frac{x(1-x)}8$, and
$B_n\varphi_n(x)\ge\frac14n^{-\alpha/2}(x(1-x)/8)^{\alpha/2}=c_\varphi\Delta_n(x)^\alpha$. $\square$

## 5. Assembly

**Proposition 10 (dyadic family) [proved].** Let $r,\alpha=q,\delta,f,M$ be as in Theorem A. Fix $\theta=\theta_0(\alpha)$, $\gamma$ as in
Lemma 8, $D:=M\max(C_B/\gamma,C_A/c_\varphi)$, and $n_0=2^{\ell_0}\ge\max(16,4q)$ with $C_C(f)n_0^{-1/2}\le\delta/4$ and
$D(\theta+1)n_0^{-\alpha/2}\le\delta/4$. For $n\in\Lambda:=\{2^\ell:\ell\ge\ell_0\}$ let
$a(n,k)=\lambda_{n,k}(f)-D\varphi_n(k/n)$, $b(n,k)=\lambda_{n,k}(f)+D\varphi_n(k/n)$, i.e. $g_n=f_n-DB_n\varphi_n$, $h_n=f_n+DB_n\varphi_n$.
Then for $n\in\Lambda$: (i) $\delta/2\le a(n,k)\le b(n,k)\le1-\delta/2$; (iii) $g_n\le f\le h_n$; (iv) if $n>n_0$:
$g_{n/2}\preceq_ng_n$, $h_n\preceq_nh_{n/2}$; (7) $h_n-g_n\le2DC_\varphi\Delta_n^\alpha$.
(If $M=0$ then $D=0$, $f\in\Pi_{r+1}$ is reproduced, $g_n=h_n=f_n=f$: all claims hold trivially.)

*Proof.* (i) By Prop. 7(C), $|\lambda_{n,k}(f)-f(k/n)|\le\delta/4$; and $0\le D\varphi_n\le D(\theta+1)\Delta_n^\alpha\le D(\theta+1)n^{-\alpha/2}
\le\delta/4$ ($\Delta_n\le n^{-1/2}$). (iii) $f-g_n=(f-f_n)+DB_n\varphi_n\ge(Dc_\varphi-C_AM)\Delta_n^\alpha\ge0$ by Prop. 7(A) and Lemma 9;
same for $h_n-f$. (iv) $n=2m$, $m\in\Lambda$, $m\ge4q$. The degree-$n$ coefficients of $g_n-g_m$ are
$[\lambda_{n,k}(f)-(E_{m\to n}\lambda_{m,\cdot}(f))_k]+D[(E_{m\to n}\varphi_m(\cdot/m))_k-\varphi_n(k/n)]
\ge-C_BM\Delta_n(k/n)^\alpha+D\gamma\varphi_n(k/n)\ge(D\gamma-C_BM)\Delta_n(k/n)^\alpha\ge0$ by Prop. 7(B), Lemma 8 and
$\varphi_n\ge\Delta_n^\alpha$. For $h_m-h_n$ the first bracket enters with the opposite sign; same bound. (7) Lemma 9. $\square$

**Lemma 11 (filling all degrees; HNP Lemma 9 adapted) [proved].** Define, for $n<n_0$: $g_n=0$, $h_n=1$ ($a(n,k)=0$, $b(n,k)=1$); for
$n\ge n_0$: $n'=2^{\lfloor\log_2n\rfloor}\in\Lambda$, $g_n:=g_{n'}$, $h_n:=h_{n'}$ written in degree $n$ (coefficients
$E_{n'\to n}a(n',\cdot)$, $E_{n'\to n}b(n',\cdot)$). Then (i), (iii), (iv) hold for all $n$ and all $m<n$, and
$h_n-g_n\le C'\Delta_n^\alpha$ for all $n\ge1$, $C'=\max(n_0^\alpha,2^{\alpha+1}DC_\varphi)$.

*Proof.* (i), (iii): elevation maps coefficient vectors to convex combinations; same polynomials. (iv), $m<n$: if $n<n_0$ trivial; if
$m<n_0\le n$, $g_n-0$ has coefficients $a(n,k)\ge0$ and $1-h_n$ has coefficients $1-b(n,k)\ge0$ ($1=\sum_kp_{n,k}$); if $n_0\le m<n$
then $m'\le n'$, and either $m'=n'$ (equal polynomials) or $n'=2^im'$ and $g_{n'}-g_{m'}=\sum_{t=1}^i(g_{2^tm'}-g_{2^{t-1}m'})\in
\mathcal B^+_{n'}\subset\mathcal B^+_n$ by Prop. 10(iv) and elevation; same for $h$. Rate: for $n\ge n_0$, $n'\le n<2n'$ gives
$\Delta_{n'}\le2\Delta_n$ (Lemma 1); for $n<n_0$, $1=n^\alpha n^{-\alpha}\le n_0^\alpha\Delta_n^\alpha$. $\square$

**Lemma 12 (rounding to (ii′) preserves consistency) [proved].** Given $a,b$ with (i), (iii), (iv) for all $n$, put
$A(n,k)=\binom nka(n,k)$, $\tilde A(n,k)=2^{-n}\lfloor2^nA(n,k)\rfloor$, $\tilde B(n,k)=2^{-n}\lceil2^n\binom nkb(n,k)\rceil$,
$\tilde a=\tilde A/\binom nk$, $\tilde b=\tilde B/\binom nk$. Then (i), (ii′), (iii), (iv) hold for $\tilde a,\tilde b$, and
$\tilde h_n-\tilde g_n\le h_n-g_n+2^{1-n}$.

*Proof.* In the basis $x^k(1-x)^{n-k}$, $g_n=\sum_kA(n,k)x^k(1-x)^{n-k}$, and $g_n$ in degree $n+1$ has coefficients
$A(n,k)+A(n,k-1)$; so $g_n\preceq_{n+1}g_{n+1}$ iff $A(n+1,k)\ge A(n,k)+A(n,k-1)$ for all $k$. Then
$\tilde A(n+1,k)\ge2^{-n-1}\lfloor2^{n+1}(\tilde A(n,k)+\tilde A(n,k-1))\rfloor=\tilde A(n,k)+\tilde A(n,k-1)$, because
$\tilde A(n,\cdot)\in2^{-n}\mathbb Z\subset2^{-n-1}\mathbb Z$ and $\tilde A\le A$. General $m<n$: chain consecutive steps (elevation
preserves $\preceq$). Same for $\tilde B$ with ceilings. (i): $0\le\tilde A\le A\le B\le\tilde B\le\binom nk$ (as $\binom nk\in\mathbb Z$).
(iii): $\tilde g_n\le g_n\le f\le h_n\le\tilde h_n$. Gap: $g_n-\tilde g_n\le2^{-n}\sum_kx^k(1-x)^{n-k}\le2^{-n}$; same for $h$. $\square$

**Proof of Theorem A.** Proposition 10, Lemma 11 and Lemma 12 give (i), (ii′), (iii), (iv) and
$h_n-g_n\le C'\Delta_n^\alpha+2^{1-n}\le(C'+2\sup_{n\ge1}n^\alpha2^{-n})\Delta_n^\alpha$ (as $\Delta_n\ge1/n$). The algorithm exists by
the converse part of Result 3 (Nacu–Peres; HNP's fair-coin version with (ii′)), whose only extra hypothesis $h_n-g_n\to0$ holds. $\square$

**The case $r=0$ in one paragraph (same proof, specialized).** $f_n=B_nf$, $g_n=B_n(f-D\varphi_n)$, $h_n=B_n(f+D\varphi_n)$, $\alpha=1$.
With $s$ the chord slope of $f$ over an interval $J\ni x$ of length $\Delta$, Lemma 6 gives $|f(y)-f(x)-s(y-x)|\le8M\Delta(1+|y-x|/\Delta)^2$.
(A) $B_nf(x)-f(x)=E[f(X/n)-f(x)-s(X/n-x)]$ (as $E X/n=x$), so $|B_nf-f|(x)\le8M\Delta E(1+|X/n-x|/\Delta)^2\le C M\Delta_n(x)$ with
$\Delta=\Delta_n(x)$ (Lemma 2(a)). (B) The $k$-th degree-$n$ coefficient of $B_nf-B_{n/2}f$ is $f(x)-Ef(S/m)$, $x=k/n$, $S\sim H_{n,m}(k,\cdot)$,
$ES/m=x$; the same expansion at scale $\Delta_m(x)$ and Lemma 2(b) bound it by $CM\Delta_m(x)\le2CM\Delta_n(x)$. (C) is trivial
($\lambda_{n,k}(f)=f(k/n)$). Lemmas 8–12 then finish exactly as above.

## 6. Remarks

1. *Non-integer $\alpha$.* With $q=\lfloor\alpha\rfloor$ (reproduce $\Pi_{\lfloor\alpha\rfloor}$) and $P_x$ the Taylor polynomial of degree
   $\lfloor\alpha\rfloor$, (2.1) becomes $|R_x(y)|\le\|f\|_{C^\alpha}|y-x|^\alpha/\lfloor\alpha\rfloor!$ and the same proof gives HNP Theorem 8
   (sufficiency) without Lorentz operators, simultaneous approximation, or the contraction in $b$. [proved, same proof; not the target]
2. *$r=0$.* The construction is $f_n=B_nf$ itself; the only Zygmund input is Lemma 6 with $r=0$ (a log-free first-order expansion at
   scale $\Delta$), used against binomial and hypergeometric laws.
3. *Positivity is impossible for $r\ge1$.* For $f=\frac12+c(y-\frac12)^2\log|y-\frac12|$ (so $f'$ is Zygmund),
   $|B_nf-f|(\frac12)\asymp(\log n)/n\gg\Delta_n(\frac12)^2$; numerically the plain-Bernstein ratio grows like $\log n$ (§7), while the
   quasi-interpolant's stays bounded. So some coefficients functionals must be signed; ours have norms $K'_q$ (numerically $\approx33$ for
   $q=2$, $576$ for $q=3$, $8.4\cdot10^3$ for $q=4$).
4. *External facts used:* Hoeffding's convex-order theorem (Lemma 2(b)); Markov's inequality and finiteness of Lebesgue constants
   (Lemma 4, (L3)); the moment–cumulant formula (Lemma 2(a)); Nacu–Peres' Result 3 (only for the final translation into an algorithm).

## 7. Numerical evidence [numerical] (`code_A/quasi.py`, outputs `code_A/out_r{0,1,2,3}.txt`)

$n=2^\ell$, $\ell\le12$ ($r\le1$) or $\le11$ ($r\ge2$); test points include $0,1,j/n,1-j/n$ ($j<40$), a uniform grid and geometric grids
near $0,\frac12,1$. Tests: Weierstrass-type $W(y)=\sum_j2^{-j}\cos(2^j\pi y)$ and its $r$-fold antiderivatives (Zygmund, not
Lipschitz, at every scale), $(y-\frac12)^{r}\cdot(y-\frac12)\log|y-\frac12|$ and $y^r\cdot y\log y$, shifted into $(0,1)$.

| $\alpha$ | test | $\max|f-f_n|/\Delta_n^\alpha$, $n=16\to n_{\max}$ | $\max_k|\text{incr}_k|/\Delta_n(k/n)^\alpha$ | plain $B_nf$ ratio |
|---|---|---|---|---|
| 1 | Weierstrass | 0.60 → 1.39 (increments shrinking) | 0.46 → 1.10 | (same: $f_n=B_nf$) |
| 2 | Weierstrass | 1.03 → 1.53 | 6.6 → 7.2 | 5.5 → 11.0 (growing) |
| 2 | $(y-\frac12)^2\log$ | 0.18 → 0.25 | 1.28 → 1.39 | 0.86 → 2.24 (+0.17 per doubling: $\log n$) |
| 3 | Weierstrass | 4.0 → 8.8 (increments ×0.75 per doubling) | 18 → 33 (same) | 39 → $10^4$ |
| 3 | $(y-\frac12)^3\log$ | 0.78 → 0.72 | 2.7 → 2.4 | 3.6 → 426 |
| 4 | $(y-\frac12)^4\log$ | 2.1 → 1.51 | 17 → 23 | 149 → $1.4\cdot10^6$ |

(At $\alpha=4$, $n=2048$ near $x=1$ the computed ratio rises slightly, consistent with float64 cancellation: $\Delta_n^4\approx6\cdot10^{-14}$
against coefficient norms $\sim10^4$.) The numerics are consistent with (A) and (B); they prove nothing.

End-to-end (`code_A/endtoend.py`, outputs `code_A/out_e2e_r{1,2}.txt`, $\theta=20$): Lemma 8's ratio
$\min_k(E_{m\to2m}\varphi_m)_k/\varphi_{2m}(k/2m)$ over $m\le2048$ is $2.00$–$2.04$ for $\alpha=2$ and $2.82$–$2.83$ for $\alpha=3$
($\approx2^{\alpha/2}$; required $1+\gamma=1.5$, resp. $1.91$), for $\theta\in\{1,2,5,20\}$. The smallest $D$ for (iii)
($\max_x|f-f_n|/B_n\varphi_n$) and for (iv) ($\max_k|\text{incr}_k|/((E\varphi_{n/2})_k-\varphi_n(k/n))$) rise while the $\theta n^{-\alpha}$ part
of $\varphi_n$ dominates and then saturate: at $n=256,\dots,2048$, Weierstrass $\alpha=2$: $D_{iv}=3.5,4.6,5.5,6.1$; $\alpha=3$:
$13.8,16.0,17.1,17.9$; the log-type tests saturate below $1.3$. (For $\alpha=1$, $\theta=20$ is still pre-asymptotic at $n=2048$,
since $20/n>\sqrt{x(1-x)/n}$ at $x=\frac12$ for $n<1600$; `out_e2e_r0.txt` shows $D$ growing like $\sqrt n$ there.) With $\theta=1$ (admissible numerically: Lemma 8 ratio $1.43>1.21$ for
$\alpha=1$, $2.00>1.5$ for $\alpha=2$; outputs `out_e2e_r{0,1}_theta1.txt`) the asymptotic regime is reached earlier:
$\alpha=2$, $n=256\to4096$: Weierstrass $D_{iv}=6.67,6.76,6.97,7.02,7.06$, $D_{iii}\approx1.52$; $(y-\frac12)^2\log$: $D_{iv}\to1.38$;
$\alpha=1$, $n=256\to8192$: Weierstrass $D_{iv}=1.74,1.75,2.16,2.15,2.46,2.38$ (two-step increments $0.63,0.42,0.30$, shrinking),
$D_{iii}=1.06\to1.39$ (increments $0.13,0.06,0.08,0.03,0.04$); $(y-\frac12)\log$: $D_{iv}=0.52\to0.63$ (increments shrinking from
$0.035$ to $0.013$); $y\log y$ at the boundary: constant $0.35$.
Lemma 6 (`code_A/lemma6_check.py`, `out_lemma6.txt`): for $g=W$ (sampled Zygmund constant $14.6$) and $r=0,1,2$, with
$\Delta\ge10^{-7},10^{-5},10^{-3}$ respectively (float64 cancellation below), $|R_x(y)|$ divided by the right side of (2.1) is at most
$0.032$, $0.009$, $0.004$.

## 6′. Audit checklist (where an error would most likely hide)

1. Lemma 3: the identity for $c^{(n)}_k((y-\xi)^j)$, the vanishing of the $t^1$-term of $\psi$ at $\xi=k/n$, and $n\ge2j$.
2. Lemma 4 + (L3): the norm of $\lambda_{n,k}$ is uniform in $n,k$ only because the interpolation nodes are spread over a length
   $\asymp\Delta_n(k/n)$ (nodes at spacing $1/n$ would give norms $\asymp(n\Delta_n)^{q}$).
3. Lemma 6: the remainder must be log-free for $y$ both close to $x$ ($|y-x|\ll\Delta$) and far ($|y-x|\gg\Delta$); the chord-slope chain
   (Lemma 5(c),(d)) is what makes the top coefficient $s$ a valid choice at scale $\Delta$.
4. Prop. 7(B): the cancellation $(E_{m\to n}\lambda_{m,\cdot}(P))_k=\lambda_{n,k}(P)$ uses (L1) at both levels and (1.1); the remainder
   is then controlled by hypergeometric moments at the *coarser* scale $\Delta_m(k/n)\le2\Delta_n(k/n)$.
5. Lemma 8 at integer $\alpha$ (HNP's proof never used $\alpha\notin\N$; re-proved here with explicit constants).
6. Lemma 12: rounding is done level by level; consistency survives because $\tilde A(n,\cdot)\in2^{-n}\mathbb Z\subset2^{-n-1}\mathbb Z$.

## 8. Claims ledger (constructor A)

- BF1 (C34 for r = 0) — [proved] (Theorem A with $r=0$; there $f_n=B_nf$). Pending audit.
- BF2 (full Conjecture 34, all r ≥ 0) — [proved] Theorem A (§§1–5). Pending hostile audit + blind reconstruction.
- BF2′ Characterization for integer α (Corollary B) — [proved] given HNP Theorem 13.
- BF3 $|\mu_{n,j}(k/n)|\le e\,j!\,4^j\Delta_n(k/n)^j$ ($n\ge2j$) — [proved] Lemma 3; [numerical] sharp constants 1, 2, 3, 7, 20, 51.
- BF4 Log-free local approximation (2.1) — [proved] Lemma 6.
- BF5 Rounding to (ii′) preserves (iv) — [proved] Lemma 12.
- BF6 — [numerical] §7.
- BF7 (side) New short proof of HNP Theorem 8 sufficiency for α ∉ ℕ — [proved, same argument] Remark 1.
