# packing-cantor-sums — blind reconstruction (level 1: statements only)

Role: blind reconstructor, **level 1** (only the hypotheses and claimed conclusions V1–V5 of the task message were used).
Read: `targets/ROLES.md`; `NOTE.md` sections 1–3 only; the source TeX (`data/src/P058/main.tex`, NPS arXiv:0905.3850);
Eroğlu, *On the arithmetic sums of Cantor sets*, Nonlinearity 20 (2007), arXiv:math/0610891 (TeX of arXiv v1, read in full);
Mattila, *Geometry of sets and measures in Euclidean spaces* (statements quoted from memory; every one used below is either
re-proved here or is a standard covering theorem whose hypotheses are listed).
Not read: `constructor_A.md`, `constructor_B.md`, `audit_hostile.md`, `AUDIT.md`, `code_*` (other than my own `code_blind/`),
NOTE.md §4 onwards, PROGRESS/STATE/REPORT, problem entries.

Status: FINAL (2026-12-08).

## Verdicts

| claim | verdict | change needed |
|---|---|---|
| V1 | VALID | none (in fact $P^s_0(C_a+C_b)\le 4^{1+s}\le 4\cdot 8^s$) |
| V2 | VALID | none |
| V3 | VALID for $\nu\neq0$ | $\nu\neq0$ must be added: as literally stated the zero measure is a (trivial) counterexample to both (a) and (b) |
| V4 | VALID | none (the bound holds for every $r>0$; explicit constant in V4.2) |
| V5 | INCONCLUSIVE | proved only under the stronger, doubly-exponential condition $\limsup_q \log(1/\Vert q\alpha\Vert)/(q\,2^{(1+\alpha)q})=\infty$ (V5′ below); under the stated condition the coincidence mechanism gives only a bounded excess |

Comparison with the written proofs is left to the coordinator (blindness: I did not read them). Pointer for that comparison: if the
written proof of V5 uses a gain factor per block level that does not depend on $q$ (e.g. $3/2$, which is correct only for $q=p=1$),
that is the gap; the correct factor is $1+2^{1-q-p}$ (see V5.2).

---

## 0. Conventions

* $B(x,r)=[x-r,x+r]$ (closed). $f_{a,0}(x)=ax$, $f_{a,1}(x)=ax+1-a$; for a word $u\in\{0,1\}^n$, $I^a_u:=f_{a,u}([0,1])$,
  an interval of length $a^n$. Since $a<1/2$ the $2^n$ intervals $I^a_u$, $|u|=n$, are pairwise disjoint, $C_a\subset\bigcup_{|u|=n}I^a_u$,
  and $X=(1-a)\sum_j\omega_ja^j\in I^a_u$ iff $(\omega_0,\dots,\omega_{n-1})=u$; hence $\mu_a(I^a_u)=2^{-n}$.
* $a^{d_a}=1/2$ (definition of $d_a$), so $2^{-n}=(a^n)^{d_a}$. $b\mapsto d_b$ is increasing on $(0,1/2)$.
* Packing premeasure (Mattila §5.10): $P^s_\delta(A)=\sup\{\sum_i(2r_i)^s\}$ over disjoint families of closed balls $B(x_i,r_i)$ with
  $x_i\in A$ and $r_i\le\delta$ (whether the constraint is $r_i\le\delta$ or $2r_i\le\delta$ is irrelevant after $\delta\to0$);
  $P^s_0=\lim_{\delta\to0}P^s_\delta$; $P^s(A)=\inf\{\sum_iP^s_0(A_i):A\subset\bigcup A_i\}$. Thus $P^s\le P^s_0$, both are monotone.
* $\nu=\mu_a*\mu_b=\Pi_\#(\mu_a\times\mu_b)$, $\Pi(x,y)=x+y$; $K=C_a+C_b=\operatorname{supp}\nu$ (compact).
  For a Borel set $E\subset\mathbb R$, $\nu(E)\ge(\mu_a\times\mu_b)(F\times G)$ whenever $F+G\subset E$.

---

## V1. $P^s_0(C_a+C_b)\le 4\cdot 8^s$ — **VALID** (with the better constant $4^{1+s}$)

**Proof.** Let $0<\delta\le1$ and let $\{B(x_i,r_i)\}_i$ be a disjoint family of closed balls with $x_i\in K$, $0<r_i\le\delta$
(the family is countable: disjoint nondegenerate intervals). Write $x_i=y_i+z_i$ with $y_i\in C_a$, $z_i\in C_b$.
Let $n_i=\min\{n\ge0:a^n\le r_i/2\}$. Since $r_i/2\le1/2<1=a^0$, $n_i\ge1$ and $a^{n_i-1}>r_i/2$, i.e. $a^{n_i}>ar_i/2$.
Let $I_i$ be the level-$n_i$ interval $I^a_u$ containing $y_i$. Define $m_i$ and $J_i\ni z_i$ in the same way for $b$
($b^{m_i}\le r_i/2<b^{m_i-1}$). Since $I_i\ni y_i$ has length $a^{n_i}$ and $J_i\ni z_i$ has length $b^{m_i}$,
$$I_i+J_i\subset[x_i-a^{n_i}-b^{m_i},\,x_i+a^{n_i}+b^{m_i}]\subset B(x_i,r_i).$$
Therefore
$$\nu(B(x_i,r_i))\ \ge\ \mu_a(I_i)\mu_b(J_i)=(a^{n_i})^{d_a}(b^{m_i})^{d_b}>\Big(\frac{ar_i}2\Big)^{d_a}\Big(\frac{br_i}2\Big)^{d_b}
=a^{d_a}b^{d_b}\Big(\frac{r_i}{2}\Big)^{s}=\frac14\Big(\frac{r_i}{2}\Big)^{s}.$$
Hence $(2r_i)^s=4^s(r_i/2)^s<4^{1+s}\nu(B(x_i,r_i))$ and, the balls being disjoint,
$\sum_i(2r_i)^s\le4^{1+s}\sum_i\nu(B(x_i,r_i))\le4^{1+s}\nu(\mathbb R)=4^{1+s}$.
So $P^s_\delta(K)\le4^{1+s}$ for all $\delta\le1$, whence $P^s(K)\le P^s_0(K)\le4^{1+s}\le4\cdot8^s<\infty$. $\square$

Only $a,b\in(0,1/2)$ was used (no dimension hypothesis, no condition on $\log a/\log b$).

---

## V2. $d_a+d_b=1\Rightarrow P^1(C_a+C_b)=0$ for every pair — **VALID**

**Step 1 (Eroğlu, Thm 2.13 of arXiv v1 = the theorem in §2.3 "Sums of homogeneous sets").** Statement (verbatim content):
*Let $C_\lambda,C_\gamma$ be two homogeneous Cantor sets in $\mathbb R$ with closed convex hull $[0,1]$, the maps of the defining
IFSs orientation preserving; if $d_\lambda,d_\gamma$ are the similarity dimensions, then $\mathcal H^{d_\lambda+d_\gamma}(C_\lambda+C_\gamma)=0$.*
In the paper an "affine Cantor set" is the attractor of an IFS of linear (affine) contractions of $\mathbb R$, "homogeneous" means all
contraction ratios are equal; there is **no** separation hypothesis and **no** dimension hypothesis.

Hypotheses for $C_a$ ($0<a<1/2$): IFS $\{ax,\ ax+1-a\}$, both ratios $a$ (homogeneous), both orientation preserving,
attractor $C_a$ (the set of the source), $0=\Pi(\bar0)$ and $1=(1-a)\sum_ja^j=\Pi(\bar1)$ lie in $C_a\subset[0,1]$, so the closed
convex hull is $[0,1]$; similarity dimension: $2a^{d}=1\iff d=d_a$. Same for $C_b$. So Thm 2.13 gives
$\mathcal H^{d_a+d_b}(C_a+C_b)=0$ for **all** $a,b\in(0,1/2)$; with $d_a+d_b=1$: $\mathcal H^1(K)=0$.

What I checked in the proof of Thm 2.13 (it reduces to the "if" half of his Thm 2.1):
* Corner pair. Choose $n,m\ge1$ with $|n\log a-m\log b|<\varepsilon'$ (possible for every pair: Dirichlet/Kronecker if
  $\log a/\log b\notin\mathbb Q$, exact equality $a^n=b^m$ otherwise). The words $1^n\times0^m$ and $0^n\times1^m$ give
  $L(1^n\bar1,0^m\bar1)-L(0^n\bar1,1^m\bar1)=b^m-a^n$ (since $f_{a,1}^n(x)=a^nx+1-a^n$), and $|b^m-a^n|<\varepsilon\min(a^n,b^m)$
  for $\varepsilon'$ small; ratios are equal, orientations $+1$, so they are distinct $\varepsilon$-relatively close $\varepsilon$-squares
  (his Definition 2, with $D=1$; definitions are numbered separately). ✔
(Numbering of arXiv v1: theorem/lemma/proposition/corollary share one counter per section.)
* Lemmas 2.2–2.4 (composition on the left/right and triangle inequality for relative closeness): re-derived; constants agree up to
  harmless factors (in the proof of Lemma 2.3, $|\lambda_{u_1}-\lambda_{u_2}|$ is bounded by $\lambda_{u_2}|e^\varepsilon-1|$, not
  $\lambda_{u_1}|1-\lambda_{u_1}/\lambda_{u_2}|$; replacing $\lambda_{u_1}$ by $\max(\lambda_{u_1},\lambda_{u_2})$ costs a factor
  $e^{\varepsilon}$, absorbed by choosing $\varepsilon_2$ smaller in Lemma 2.8). ✔
* Lemma 2.8 (doubling, $N\to2N$ pairwise close squares): correct; distinctness of the $2N$ words follows from disjointness of the cylinders
  $[s_1\times t_1]$, $[s_2\times t_2]$, which holds once $\varepsilon<\log(1/\max(a,b))$ (relatively close distinct words cannot be nested). ✔
* Lemma 2.9 ($\mu$-a.e. point has infinitely many prefixes $s_j\times t_j$, $\delta$-squares, followed by $u\times v$): in the homogeneous
  case this is the second Borel–Cantelli lemma along pairs $(n_k,m_k)$ with $|n_k\log a-m_k\log b|<\delta$, spaced so that the digit
  windows are disjoint. ✔
* Prop. 2.10: at $\nu$-a.e. $x$, $\limsup_r\nu(B(x,r))/r^{s}\ge Nb$ with $b$ independent of $N$, hence $=\infty$. ✔
* Cor. 2.11: Rogers–Taylor ($\Theta^{*s}(\nu,x)=\infty$ on $A$ $\Rightarrow\mathcal H^s(A)=0$) plus $\mathcal H^s|_K\ll\nu$ (covering a
  $\nu$-null set by images of cylinders that are $R$-squares). ✔

**Step 2.** $\mathcal H^1(K)=0\Rightarrow\mathcal L(K)=0$: for every $\eta>0$, $K\subset\bigcup E_i$ with $\sum\operatorname{diam}E_i<\eta$,
and $E_i$ lies in a closed interval of length $\operatorname{diam}E_i$.

**Step 3.** For compact $K\subset\mathbb R$ and open $U\supset K$: if $\delta<\operatorname{dist}(K,\mathbb R\setminus U)$, every closed
ball $B(x,r)$ with $x\in K$, $r\le\delta$ lies in $U$, so for a disjoint family $\sum_i 2r_i=\sum_i\mathcal L(B(x_i,r_i))\le\mathcal L(U)$.
Hence $P^1(K)\le P^1_0(K)\le\mathcal L(U)$; taking $\inf_U\mathcal L(U)=\mathcal L(K)=0$ (outer regularity) gives $P^1(C_a+C_b)=0$. $\square$

---

## V3. Correlation integral and packing measure — **VALID** provided $\nu\ne0$

**Fix of hypothesis.** For $\nu=0$: $C_\nu\equiv0$, $\operatorname{supp}\nu=\emptyset$, $P^s(\emptyset)=0$; then (a) fails (the sup is $0$)
and (b) fails ($r^{-s}C_\nu(r)\equiv0$). With "$\nu\ne0$" added both hold. (Compact support is not needed.)

**Lemma D (density bound, the direction used; cf. Taylor–Tricot 1985, Mattila Thm 6.11(1)).** Let $\nu$ be a finite Borel
(hence Radon) measure on $\mathbb R$, $s>0$, $0<\lambda<\infty$, $A\subset\mathbb R$ arbitrary, and suppose
$\liminf_{r\to0}\nu(B(x,r))/(2r)^s<\lambda$ for every $x\in A$. Then $\nu^*(A)\le\lambda P^s(A)$.

*Proof.* Let $A\subset\bigcup_iA_i$ and fix $i$ and $\delta>0$. The family $\mathcal B$ of closed balls $B(x,r)$ with $x\in A\cap A_i$,
$0<r\le\delta$, $\nu(B(x,r))<\lambda(2r)^s$, contains balls centred at each point of $A\cap A_i$ with arbitrarily small radii.
By the Vitali covering theorem for Radon measures (Mattila Thm 2.8: $\mu$ Radon on $\mathbb R^n$, $A\subset\mathbb R^n$ arbitrary,
$\mathcal B$ closed balls such that every point of $A$ is the centre of balls of $\mathcal B$ of arbitrarily small radius
$\Rightarrow$ there are disjoint $B_j\in\mathcal B$ with $\mu(A\setminus\bigcup B_j)=0$), there are disjoint $B(x_j,r_j)\in\mathcal B$
with $\nu^*(A\cap A_i\setminus\bigcup_jB_j)=0$. Hence
$\nu^*(A\cap A_i)\le\sum_j\nu(B_j)\le\lambda\sum_j(2r_j)^s\le\lambda P^s_\delta(A\cap A_i)$.
Let $\delta\to0$: $\nu^*(A\cap A_i)\le\lambda P^s_0(A_i)$. Sum over $i$ and take the infimum over covers. $\square$

**(a)** Assume $\nu\ne0$, $r_i\downarrow0$, $M:=\sup_ir_i^{-s}C_\nu(r_i)<\infty$. By Tonelli ($\{|x-y|\le r\}$ is closed),
$C_\nu(r)=\int\nu(B(x,r))\,d\nu(x)$, and $x\mapsto\nu(B(x,r))$ is upper semicontinuous (closed balls), hence Borel.
Fatou: $\int\liminf_i r_i^{-s}\nu(B(x,r_i))\,d\nu(x)\le\liminf_ir_i^{-s}C_\nu(r_i)\le M$. So
$G:=\{x\in\operatorname{supp}\nu:\liminf_ir_i^{-s}\nu(B(x,r_i))<\infty\}$ has $\nu(G)=\nu(\mathbb R)>0$, and
$G=\bigcup_{k\in\mathbb N}G_k$, $G_k:=\{x\in\operatorname{supp}\nu:\liminf_ir_i^{-s}\nu(B(x,r_i))<k\}$; pick $k$ with $\nu(G_k)>0$.
For $x\in G_k$: $\liminf_{r\to0}\nu(B(x,r))/(2r)^s\le\liminf_i\nu(B(x,r_i))/(2r_i)^s<2^{-s}k$. Lemma D:
$0<\nu(G_k)\le2^{-s}k\,P^s(G_k)\le2^{-s}k\,P^s(\operatorname{supp}\nu)$. $\square$

**(b)** If $r^{-s}C_\nu(r)\not\to\infty$, there are $r_i\downarrow0$ with $\sup_ir_i^{-s}C_\nu(r_i)<\infty$, and (a) gives
$P^s(\operatorname{supp}\nu)>0$. Contrapositive is (b). $\square$

(The quantitative form of (a): $P^s(\operatorname{supp}\nu)\ge 2^s\nu(\mathbb R)^2/(4M)$ by Chebyshev, $\nu(G_k)\ge\nu(\mathbb R)/2$
for $k=2M/\nu(\mathbb R)$; not needed.)

---

## V4 (Theorem A). Transversality in the parameter $b$ — **VALID**

Hypotheses exactly as stated: $a\in(0,1/2)$, $I=[b_1,b_2]\subset(0,1/2)$, $s_2:=d_a+d_{b_2}<1$, integer $m\ge4/(1-2b_2)$,
$\nu_b=\mu_a*(\mu_b\circ S_{b^m}^{-1})$, $s(b)=d_a+d_b\le s_2$ on $I$.

### V4.1 Probabilistic set-up
Let $\omega,\omega',\tau,\tau'\in\{0,1\}^{\mathbb N}$ be four independent sequences of fair bits (their law does not depend on $b$), and
$$X=(1-a)\sum_j\omega_ja^j,\quad X'=(1-a)\sum_j\omega'_ja^j,\quad Y_b=(1-b)\sum_j\tau_jb^j,\quad Y'_b=(1-b)\sum_j\tau'_jb^j .$$
Then $X+b^mY_b\sim\nu_b$, and $C_{\nu_b}(r)=\mathbb P(|g(b)|\le r)$ with $g(b):=(X-X')+b^m(Y_b-Y'_b)$.
The map (bits, $b$) $\mapsto g(b)$ is jointly continuous on $\{0,1\}^{4\mathbb N}\times I$ (uniformly convergent series), so
$\{|g(b)|\le r\}$ is closed and Tonelli gives
$$F(r):=\int_IC_{\nu_b}(r)\,r^{-s(b)}\,db=\mathbb E\int_I\mathbf 1\{|g(b)|\le r\}\,r^{-s(b)}\,db .\tag{4.1}$$
Put $\varepsilon_j=\omega_j-\omega'_j$, $\varepsilon'_j=\tau_j-\tau'_j$ (i.i.d., $\mathbb P(0)=\frac12$, $\mathbb P(\pm1)=\frac14$),
$k=\min\{j:\varepsilon_j\ne0\}$, $l=\min\{j:\varepsilon'_j\ne0\}$. Then $k,l$ are independent, $\mathbb P(k=\kappa)=2^{-\kappa-1}$,
$\mathbb P(l=\lambda)=2^{-\lambda-1}$, and $k,l<\infty$ a.s. On this event:

* **(L1)** $A:=X-X'=(1-a)\big(\varepsilon_ka^k+\sum_{j>k}\varepsilon_ja^j\big)$ satisfies $(1-2a)a^k\le|A|\le a^k$
  (since $(1-a)\sum_{j>k}a^j=a^{k+1}$).
* $Y_b-Y'_b=b^l\varphi(b)$ with $\varphi(b)=(1-b)\psi(b)$, $\psi(b)=\varepsilon'_l+\sum_{i\ge1}\varepsilon'_{l+i}b^i$; thus
  $$g(b)=A+b^{m+l}\varphi(b).$$

**Lemma T (transversality).** For every $b\in I$ (all digit sequences with the given $k,l$):
(i) $1-2b\le|\varphi(b)|\le1$ and $\operatorname{sign}\varphi(b)=\varepsilon'_l$; (ii) $|b\varphi'(b)|\le 2b/(1-b)<2$;
(iii) $g'(b)$ has the sign of $\varepsilon'_l$ and $|g'(b)|\ge\frac12(m+l)(1-2b_2)\,b^{m+l-1}\ge(m+l)(1-2b_2)\,b^{m+l}$.

*Proof.* $|\psi(b)-\varepsilon'_l|\le\sum_{i\ge1}b^i=b/(1-b)<1$, so $|\psi|\in[\frac{1-2b}{1-b},\frac1{1-b}]$ with the sign of $\varepsilon'_l$; multiply by $1-b$: (i).
$\varphi'=-\psi+(1-b)\psi'$ and $|\psi'|\le\sum_{i\ge1}ib^{i-1}=(1-b)^{-2}$, so $|\varphi'|\le 2/(1-b)$: (ii).
$g'(b)=b^{m+l-1}\big[(m+l)\varphi(b)+b\varphi'(b)\big]$ (term-by-term differentiation is legitimate on $[0,b_2]$).
Since $b\le b_2$ and $m(1-2b_2)\ge4$: $(m+l)|\varphi(b)|\ge(m+l)(1-2b)\ge4>2>|b\varphi'(b)|$, so the bracket has the sign of $\varphi$ and
modulus $\ge(m+l)(1-2b)-2\ge\frac12(m+l)(1-2b)\ge\frac12(m+l)(1-2b_2)$. Finally $b^{m+l-1}=b^{m+l}/b\ge2b^{m+l}$. $\square$

(This is the only place where $m\ge4/(1-2b_2)$ is used: the factor $b^m$ makes $\frac{d}{db}\log(b^{m+l}|\varphi|)\ge\frac{m+l}{b}-\frac{2}{(1-b)(1-2b)}$
positive, i.e. it turns $b\mapsto b^m(Y_b-Y_b')$ into a strictly monotone function for every pair of digit sequences.)

### V4.2 The uniform bound
Constants: $c_1=\frac{1-2a}2$, $c_2=\frac{3-2a}{2(1-2b_2)}\,(>1)$, $c_4=\frac{3-2a}{(1-2a)(1-2b_2)}$, $L_i=\log(1/b_i)$ ($L_1>L_2>\log2$),
$\gamma=\log c_2+\log(1/c_1)>0$, $C_3=\frac1m+\log\max\{1,\frac{3\gamma}{mL_2},\frac{3L_1}{L_2}\}$.
Split (4.1) according to the values of $(k,l)$: $F(r)=\sum_{\kappa,\lambda}\mathbb E\big[\mathbf 1\{k=\kappa,l=\lambda\}\int_I\mathbf 1\{|g|\le r\}r^{-s(b)}db\big]$.

**Far part: $a^k\ge 2r/(1-2a)$, i.e. $r\le c_1a^k$.** Fix digits with given $k,l$ and let $J=\{b\in I:|g(b)|\le r\}$.
For $b\in J$, $b^{m+l}|\varphi(b)|=|g(b)-A|\in[|A|-r,|A|+r]\subset[c_1a^k,\ (1-2b_2)c_2a^k]$, hence by (i)
$$c_1a^k\le b^{m+l}\le c_2a^k\qquad(b\in J).\tag{4.2}$$
By Lemma T(iii), $g$ is continuous and strictly monotone on $I$, so $J$ is an interval, and on $J$, $|g'|\ge(m+l)(1-2b_2)c_1a^k$.
Mean value theorem: $\mathcal L(J)\,(m+l)(1-2b_2)c_1a^k\le|g(\sup J)-g(\inf J)|\le2r$, i.e.
$$\mathcal L(J)\le\frac{4r}{(1-2a)(1-2b_2)(m+l)a^k}.\tag{4.3}$$
For $b\in J$: $2^{-l}=2^m\,(b^{m+l})^{d_b}\le2^m(c_2a^k)^{d_b}\le2^mc_2\,a^{kd_b}$ (by $b^{d_b}=\frac12$, (4.2), $c_2>1$, $d_b<1$) and
$2^{-k}=a^{kd_a}$; since $a^k/r\ge 2/(1-2a)>1$ and $s(b)\le s_2$,
$$2^{-k-l}\,r^{-s(b)}\le2^mc_2\,(a^k/r)^{s(b)}\le2^mc_2\,(a^k/r)^{s_2}\qquad(b\in J).\tag{4.4}$$
With $\mathbb P(k,l)=2^{-k-l-2}$, (4.3)–(4.4) give, for each far $(k,l)$,
$$\mathbb E\Big[\mathbf 1\{k,l\}\int_I\mathbf 1\{|g|\le r\}r^{-s(b)}db\Big]\le\frac14\,\mathcal L(J)\sup_{b\in J}2^{-k-l}r^{-s(b)}
\le\frac{2^mc_2}{(1-2a)(1-2b_2)}\cdot\frac{(r/a^k)^{1-s_2}}{m+l}.$$
By (4.2), $J\neq\emptyset$ only if $l\in\Lambda_k:=\{l\ge0:\ b_1^{m+l}\le c_2a^k,\ b_2^{m+l}\ge c_1a^k\}$.

*Claim:* $\sum_{l\in\Lambda_k}\frac1{m+l}\le C_3$ for every $k$. With $n=m+l$ and $T=k\log(1/a)$, $l\in\Lambda_k$ forces
$n\in[\mathrm{lo},\mathrm{hi}]$, $\mathrm{lo}=\max(m,(T-\log c_2)/L_1)$, $\mathrm{hi}=(T+\log(1/c_1))/L_2$; so the sum is
$\le\frac1{\mathrm{lo}}+\log\frac{\mathrm{hi}}{\mathrm{lo}}\le\frac1m+\log^+\frac{\mathrm{hi}}{\mathrm{lo}}$.
If $T\le2\gamma$: $\mathrm{hi}/\mathrm{lo}\le3\gamma/(mL_2)$. If $T>2\gamma$: $T-\log c_2>T/2$ and $T+\log(1/c_1)<3T/2$, so
$\mathrm{hi}/\mathrm{lo}<3L_1/L_2$. ✔

Finally, if $k_0$ is the largest far $k$, then $r/a^{k}\le c_1a^{k_0-k}$, so $\sum_{k\ \mathrm{far}}(r/a^k)^{1-s_2}\le(1-a^{1-s_2})^{-1}$. Hence
$$\mathrm{Far}(r)\le\frac{2^m\,c_2\,C_3}{(1-2a)(1-2b_2)(1-a^{1-s_2})}.$$

**Near part: $a^k<2r/(1-2a)$.** If $|g(b)|\le r$ then $(1-2b_2)b^{m+l}\le b^{m+l}|\varphi(b)|\le|A|+r\le a^k+r<\frac{3-2a}{1-2a}r$, i.e.
$b^{m+l}\le c_4r$. With $K=\min\{k\ge0:a^k<2r/(1-2a)\}$ and $L_b=\min\{l\ge0:b^{m+l}\le c_4r\}$, Tonelli and independence of $k,l$ give
$$\mathrm{Near}(r)\le\int_Ir^{-s(b)}\,\mathbb P(k\ge K)\,\mathbb P(l\ge L_b)\,db,$$
$\mathbb P(k\ge K)=2^{-K}=(a^K)^{d_a}\le(\frac{2r}{1-2a})^{d_a}$ and $\mathbb P(l\ge L_b)=2^{-L_b}=2^m(b^{m+L_b})^{d_b}\le2^m(c_4r)^{d_b}$
(also when $L_b=0$). So the integrand is $\le2^m(\frac2{1-2a})^{d_a}c_4^{d_b}\le\frac{2^{m+1}c_4}{1-2a}$ and
$\mathrm{Near}(r)\le(b_2-b_1)\,2^{m+1}c_4/(1-2a)$.

**Conclusion.** For **every** $r>0$ (not only $r\le1/2$),
$$\int_IC_{\nu_b}(r)\,r^{-s(b)}\,db\ \le\ \frac{2^m\,c_2\,C_3}{(1-2a)(1-2b_2)(1-a^{1-s_2})}+\frac{(b_2-b_1)\,2^{m+1}\,c_4}{1-2a}<\infty. \qquad\square$$

### V4.3 Consequences
(1) *Measurability.* For fixed $r$, $b\mapsto C_{\nu_b}(r)$ is upper semicontinuous on $I$: if $b_n\to b$ then
$\limsup_n\mathbf 1\{|g(b_n)|\le r\}\le\mathbf 1\{|g(b)|\le r\}$ pointwise (continuity of $g$, closedness), and reverse Fatou applies.

(2) *A.e. positivity.* Fatou along $r_n=2^{-n}$:
$\int_I\liminf_nr_n^{-s(b)}C_{\nu_b}(r_n)\,db\le\liminf_nF(r_n)<\infty$, so for a.e. $b\in I$ there is a subsequence $r_{n_i}\downarrow0$ with
$\sup_ir_{n_i}^{-s(b)}C_{\nu_b}(r_{n_i})<\infty$. V3(a) (applied to the probability measure $\nu_b\neq0$) gives
$P^{s(b)}(\operatorname{supp}\nu_b)>0$, and $\operatorname{supp}\nu_b=C_a+b^mC_b$ (support of the law of a sum of independent
compactly supported variables $=$ sum of the supports; $\operatorname{supp}\mu_a=C_a$ since every point of $C_a$ lies in level-$n$
intervals of mass $2^{-n}>0$).

(3) $b^mC_b=f_{b,0}^m(C_b)\subset C_b$ (self-similarity), so $C_a+b^mC_b\subset C_a+C_b$ and
$P^{s(b)}(C_a+C_b)\ge P^{s(b)}(C_a+b^mC_b)>0$ for a.e. $b\in I$. ✔

(4) *Fixed $a$.* $\{b\in(0,\frac12):d_a+d_b<1\}=(0,\beta_a)$ with $\beta_a=2^{-1/(1-d_a)}<\frac12$. Cover it by
$I_j=[\beta_a/j,\ \beta_a(1-1/j)]$, $j\ge3$, with $m_j=\lceil4/(1-2\beta_a(1-1/j))\rceil$; each $I_j$ satisfies the hypotheses, so the
exceptional set is a countable union of null sets. ✔

(5) *Pairs $(a,b)$.* Let $D=\{(a,b)\in(0,\frac12)^2:d_a+d_b<1\}$ and, for $m\in\mathbb N$,
$\Phi_m(a,b)=\liminf_n2^{ns(a,b)}C_{\nu^{(m)}_{a,b}}(2^{-n})$ with $\nu^{(m)}_{a,b}=\mu_a*(\mu_b\circ S_{b^m}^{-1})$.
As in (1) (the sums are jointly continuous in $(a,b)$ and the bits), $(a,b)\mapsto C_{\nu^{(m)}_{a,b}}(r)$ is u.s.c., so $\Phi_m$ is Borel and
$B:=\{(a,b)\in D:\Phi_m(a,b)=\infty\ \forall m\}$ is Borel. By V3(a) and (3), $\{(a,b)\in D:P^{d_a+d_b}(C_a+C_b)=0\}\subset B$.
For each $a$ the section $B_a\subset\bigcup_j\{b\in I_j:\Phi_{m_j}(a,b)=\infty\}$ is null by (2). Tonelli: $\mathcal L^2(B)=0$.
So the exceptional set of pairs is contained in a Borel null set (this disposes of the measurability question for
$(a,b)\mapsto P^{s}(C_a+C_b)$, which is not needed). ✔

**Verdict V4: VALID** as stated (hypotheses used exactly: $b_2<1/2$, $d_a+d_{b_2}<1$, $m(1-2b_2)\ge4$; the bound holds for all $r>0$).
Note the constant grows like $2^m$, which is harmless here; it reflects that at scales $r\approx b^m$ the measure $\nu_b$ looks like $\mu_a$.

*Numerics (evidence only; `code_blind/v4_check.py`).* $a=0.2$, $I=[0.15,0.2]$, $m=7$ ($s_2=0.861$). Lemma T on 2000 random digit strings,
$l\le29$, 400 values of $b$: $\min\ \operatorname{sign}(\varepsilon'_l)\,[(m+l)\varphi+b\varphi']\big/\big(\tfrac12(m+l)(1-2b_2)\big)=1.82\ (\ge1)$.
$F(r)$ (16-point midpoint rule in $b$, bracketed discretisation): $0.084,\ 0.285,\ 0.512,\ 1.63,\ 3.94,\ 5.16,\ 6.7\text{–}6.8,\ 6.2\text{–}7.0$
for $r=10^{-1},\dots,10^{-8}$; explicit constant of V4.2: $5.6\cdot10^3$. (The rise up to $r\approx b^m\approx10^{-5}$ is the $\mu_a$-like regime;
smaller $r$ was not reachable at this resolution.)

---

## V5 (Liouville obstruction) — **INCONCLUSIVE as stated**; proved under a doubly-exponential Liouville condition

Notation: $\nu=\mu_a*\mu_b$, $s=d_a+d_b$, $E(r)=r^{-s}C_\nu(r)$, $\alpha=\log a/\log b=\log(1/a)/\log(1/b)$.
For $q\ge1$ let $p=p(q)$ be the integer nearest to $q\alpha$, $N(q)=2^{q+p(q)}$, and
$$\eta_q:=q\log\tfrac1a-p\log\tfrac1b,\qquad\text{so}\qquad a^q=b^pe^{-\eta_q},\quad|\eta_q|=\log\tfrac1b\,\|q\alpha\|,$$
$$J(q):=\max\{J\in\mathbb N:\ a^{qJ}\ge|\eta_q|\}=\Big\lfloor\frac{\log(1/|\eta_q|)}{q\log(1/a)}\Big\rfloor\quad(=\infty\text{ if }\eta_q=0).$$

### V5.1 What is proved (corrected statement V5′)

**Proposition V5′.** For every $q$ and every integer $1\le J\le J(q)$ with $a^{qJ}<1/10$,
$$\sup_nE(a^n)\ \ge\ (a/10)^s\,e^{-1/2}\,\big(1+2/N(q)\big)^{J}\ \ge\ (a/10)^s\,e^{-1/2}\,e^{J/N(q)} .$$
Consequently $\sup_nE(a^n)=\infty$ if $\sup_qJ(q)/N(q)=\infty$, i.e. (as $2^{q+p(q)}\asymp2^{(1+\alpha)q}$) if
$$\limsup_{q\to\infty}\frac{\log(1/\|q\alpha\|)}{q\,2^{(1+\alpha)q}}=\infty\qquad\text{(doubly-exponential Liouville condition),}$$
and also if $\alpha\in\mathbb Q$ (then $J(q)=\infty$ for some $q$). No hypothesis on $s$ is needed.

*Proof.* Fix $q$, $p=p(q)$, $\eta=\eta_q$, $N=N(q)$, and $J$ as above; then $J|\eta|\le Ja^{qJ}\le J2^{-J}\le\frac12$.
Also $p\ge1$ (if $p=0$ then $|\eta|=q\log(1/a)>\log2>a^q$, so $J(q)=0$); hence $b^{pj}\le b^j$ and $N\ge4$.
Let $W=\{0,1\}^{qJ}\times\{0,1\}^{pJ}$ and, for $w=(\omega,\tau)\in W$,
$T(w)=(1-a)\sum_{i<qJ}\omega_ia^i+(1-b)\sum_{i<pJ}\tau_ib^i$. If $Z\sim\nu$ is built from bits as in V4.1 and $w$ is its vector of first
$qJ$ resp. $pJ$ bits, then $Z=T(w)+a^{qJ}\tilde X+b^{pJ}\tilde Y$ with $\tilde X,\tilde Y\in[0,1]$, and $w$ is uniform on $W$.
For an independent copy $Z'$ (first bits $w'$): $|Z-Z'|\le|T(w)-T(w')|+a^{qJ}+b^{pJ}$.

*Blocks.* Write $w=(\beta_1,\dots,\beta_J)$ with $\beta_i\in\{0,1\}^q\times\{0,1\}^p$ the bits in positions $[q(i-1),qi)$ of $\omega$ and
$[p(i-1),pi)$ of $\tau$. Let $Q=\{(1^q,0^p),(0^q,1^p)\}$ (the two corner blocks) and say $w\sim w'$ if for every $i$ either
$\beta'_i=\beta_i$ or $\{\beta_i,\beta'_i\}\subset Q$. Counting block by block ($N-2$ blocks outside $Q$ with one partner, $2$ blocks
in $Q$ with two partners): $\#\{(w,w'):w\sim w'\}=(N+2)^J$.

*Displacements.* Block $i$ contributes $a^{q(i-1)}x_{\omega^{(i)}}+b^{p(i-1)}y_{\tau^{(i)}}$ to $T$, and
$x_{1^q}-x_{0^q}=1-a^q$, $y_{1^p}-y_{0^p}=1-b^p$. Hence for $w\sim w'$, $T(w)-T(w')=\sum_{i\in S}\pm\Delta_i$ with
$\Delta_i=a^{q(i-1)}(1-a^q)-b^{p(i-1)}(1-b^p)$. With $D_j:=|a^{qj}-b^{pj}|=b^{pj}|e^{-j\eta}-1|\le j|\eta|e^{j|\eta|}b^{pj}$,
$$\sum_{i=1}^J|\Delta_i|\le2\sum_{j=0}^JD_j\le2|\eta|e^{1/2}\sum_{j\ge1}jb^{j}=2|\eta|e^{1/2}\frac{b}{(1-b)^2}<4e^{1/2}|\eta|\le4e^{1/2}a^{qJ}.$$
Also $b^{pJ}=a^{qJ}e^{J\eta}\le e^{1/2}a^{qJ}$. So $w\sim w'$ implies $|Z-Z'|\le(1+5e^{1/2})a^{qJ}<10a^{qJ}=:r_*$, and
$$C_\nu(r_*)\ge\mathbb P(w\sim w')=(N+2)^J/N^{2J}.$$
*Normalisation.* $a^{-qJs}=a^{-qJd_a}a^{-qJd_b}=2^{qJ}(b^{pJ}e^{-J\eta})^{-d_b}=2^{qJ}2^{pJ}e^{J\eta d_b}\ge N^Je^{-1/2}$. Hence
$E(r_*)\ge10^{-s}e^{-1/2}(1+2/N)^J$. Since $r_*<1$, pick $n\ge0$ with $a^{n+1}<r_*\le a^n$; monotonicity of $C_\nu$ gives
$E(a^n)\ge a^{-ns}C_\nu(r_*)\ge a^sr_*^{-s}C_\nu(r_*)=a^sE(r_*)$. Finally $\log(1+2/N)\ge1/N$ as $2/N\le\frac12$. $\square$

### V5.2 Where the stated version fails to follow
The hypothesis of V5 is $M_q:=q^{-1}\log(1/\|q\alpha\|)$ unbounded. Then $J(q)\approx M_q/\log(1/a)$ and the lower bound of V5′ is
$\approx\exp\big(M_q/(\log(1/a)\,2^{(1+\alpha)q})\big)$, which stays **bounded** unless $M_q$ is at least of order $2^{(1+\alpha)q}$ along a
subsequence. Concretely: take $\alpha$ with continued fraction partial quotients $a_{k+1}=\lceil e^{kq_k}\rceil$ for $k\ge k_0$ (initial quotients chosen so
that $\alpha$ lies in any prescribed subinterval of $(0,1/d_a-1)$, i.e. $b=a^{1/\alpha}<1/2$ and $s<1$). Then $\|q_k\alpha\|\le1/q_{k+1}\le e^{-kq_k}$,
so $M_{q_k}\ge k\to\infty$ (V5's hypothesis holds), while for $q_k\le q<q_{k+1}$ the best-approximation property gives
$\|q\alpha\|\ge\|q_k\alpha\|\ge1/(2q_{k+1})$, hence $M_q\le\log q+2$ for large $q$, and $J(q)/N(q)\to0$: V5′ gives nothing.

The step that cannot be supplied is the **persistence step**: from "$a^q$ and $b^p$ agree to relative precision $|\eta_q|$" one gets the
exact-overlap (rational) picture only on the $J(q)\approx\log(1/|\eta_q|)/(q\log(1/a))$ block levels below the coincidence, and in that picture each
block level multiplies $E$ by only $1+2/N(q)$ (the corner pair is the only coincidence among the $N(q)$ blocks: if $\gcd(p,q)=1$,
$b=a^{q/p}$ and $t=a^{1/p}$ is transcendental, then $T(w)=T(w')$ forces $w\sim w'$. Indeed $x_\omega=\sum_i(\omega_i-\omega_{i-1})t^{pi}$,
$y_\tau=\sum_{i'}(\tau_{i'}-\tau_{i'-1})t^{qi'}$, the only common monomials are the $t^{pqk}$, so equality of coefficients makes $\omega'-\omega$
constant ($=c_k$) on each $\omega$-block and $\tau'-\tau$ constant ($=d_k$) on each $\tau$-block, with $c_k+d_k=0$ for all $k$; $c_k=\pm1$ is only
possible for a corner swap). A swap at block $i$ moves points by $|\Delta_i|\approx a^{q(i-1)}\,i\,|\eta_q|$ (block-$i$ scale times $i|\eta_q|$), so at
scale $a^{n}$ only the $\approx J(q)$ blocks immediately above level $n$ can contribute; the excess does not accumulate over scales. Unboundedness via this mechanism therefore needs $J(q)\gg N(q)$, i.e. the doubly-exponential condition of V5′. I found no other
mechanism; I also could not prove that $\sup_nE(a^n)<\infty$ for some $\alpha$ satisfying V5's hypothesis (that would be an upper bound
of the hard type). Hence: **INCONCLUSIVE** — reconstruction succeeds only for V5′.

Heuristic (not proof): the expected number of corner partners of a typical point at scale $a^n$, summed over all good approximations $q_k$,
is $\approx\sum_k 2J(q_k)/N(q_k)$; for the $\alpha$ above this series converges, which suggests $\sup_nE(a^n)<\infty$ may even hold there,
i.e. V5 as stated may be false.

### V5.3 Numerics (evidence only; `code_blind/v5_corner_gain.py`)
Level-11 discretisation with rigorous bracketing $C_{\rm disc}(r-\epsilon)\le C_\nu(r)\le C_{\rm disc}(r+\epsilon)$, $\epsilon=a^L+b^{L'}$.

$q=p=1$, $a=0.15$, $b=ae^{\eta}$ (exact coincidence when $\eta=0$; predicted window $J\approx\log(1/\eta)/\log(1/a)$):

| $n$ | $\eta=0$ | $\eta=10^{-2}$ ($J\approx2.4$) | $\eta=10^{-4}$ ($J\approx4.9$) | $\eta=10^{-6}$ ($J\approx7.3$) |
|---|---|---|---|---|
| 1 | 1.25 | 1.23 | 1.25 | 1.25 |
| 2 | 1.88 | 1.81 | 1.87 | 1.88 |
| 3 | 2.81 | **2.43** | 2.80 | 2.81 |
| 4 | 4.22 | 2.09 | 4.14 | 4.22 |
| 5 | 6.33 | 2.05 | 5.84 | 6.31 |
| 6 | 9.48 | 2.00 | **6.55** | 9.40 |
| 7 | 14.1–14.2 | 1.69 | 5.82 | 13.7 |
| 8 | 20.6–21.4 | 1.47–1.49 | 4.89–4.99 | 18.0–18.3 |

Exact coincidence: $E(a^n)\approx0.83\cdot1.5^n$ ($1+2/N=1.5$). Near coincidence: growth by $\approx1.5$ per level for about $J$ levels, then
$E$ falls back. Same pattern for $q=2,p=1$, $a=0.3$, $b=a^2e^\eta$: ratio $E(a^{n+2})/E(a^n)\approx1.25=1+2/8$ for $\eta=0$
(1.09, 1.36, 1.70, 2.12, 2.59 at $n=2,4,\dots,10$), and for $\eta=10^{-3}$ the growth stops near $n\approx8$ (1.90 at $n=8$, 1.85 at $n=10$).
This matches the bound of V5′ and the persistence picture of V5.2: one approximation $p/q$ produces a bump of height $\approx(1+2/N(q))^{J(q)}$.
