# Blind reconstruction — reflectionless-products (level 1: statements only)

Role: blind reconstructor (see `targets/ROLES.md`). Level 1: only the hypotheses and claimed conclusions H1–H7 of the
task message were used. Read: `NOTE.md` §1–§2 (source, definitions) and the source TeX `data/src/P111/main.tex`
(§2–§3, §5 l. 514, §9). Not read: any other file of this target. Author line: Curated by Paata Ivanisvili.
Disclosure: reading NOTE lines 1–93 also showed its 6-line status header, which lists claim names but no proofs.
A heading search also showed the titles of NOTE §3–§8; their contents were not read.

Status: COMPLETE (level 1 sufficed for all seven claims).

## 0. Verdict summary

| claim | verdict | remark |
|---|---|---|
| H1 | VALID | §2; constant $c_{d,s}$ confirmed |
| H2 | VALID | §3 |
| H3 | VALID | §4 |
| H4 | VALID | §5 |
| H5 | VALID | §6; the hypothesis $\int\lvert t\rvert^{1-\beta}d\nu<\infty$ is superfluous |
| H6 | VALID | §7; $\ell_\nu(g)=\Theta g(0)$ for every admissible $g$ |
| H7 | VALID | §8; the integrability hypothesis is automatic |

No claim had to be weakened or corrected. Two can be strengthened (H5, H6), and one hypothesis is redundant (H7).
The common tools are Lemma 1 (limit formula), Lemma 3 (pointwise criterion $\ell_\nu(g)=-\int gW_\nu\,d\nu$ under finite
local $\beta$-energy), Lemma 4 (re-centred symmetric truncation) and Lemma 5 (paired lattice sums $S_N$).

## 1. Conventions and general one-dimensional lemmas

Throughout $\beta=s-d+1\in(0,1)$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k'(u)=-\beta|u|^{-1-\beta}$ for $u\ne0$.
$\nu$ is a locally finite (positive) Borel measure on $\mathbb R$, atoms allowed. Definitions of $B_\nu$, $k(g\nu)$,
$\ell_\nu$, 1D-reflectionless and $W_\nu$ are those of NOTE §2.1. Fixed cut-off:
$$\Psi(t):=\min\{1,\max\{0,2-|t|\}\},\qquad \psi_R(t):=\Psi(t/R).$$
$\Psi$ is even, $0\le\Psi\le1$, $\operatorname{Lip}\Psi=1$, $\Psi\equiv1$ on $[-1,1]$, $\operatorname{supp}\Psi=[-2,2]$.
"Admissible $g$" means $g\in\operatorname{Lip}_0(\mathbb R)$ with $\int g\,d\nu=0$; $T_0$ denotes a number with
$\operatorname{supp}g\subset[-T_0,T_0]$.

**(F1) Mean-value bound.** If $|\tau|\le T_0\le |t|/2$ then every point $u$ of the segment $[t-\tau,t]$ has
$|u|\ge|t|/2$, so $|k(t-\tau)-k(t)|\le \beta T_0 (|t|/2)^{-1-\beta}$. Hence for admissible $g$ and $|t|\ge 2T_0$,
$k(g\nu)(t)=\int[k(t-\tau)-k(t)]g(\tau)\,d\nu(\tau)$ satisfies
$$|k(g\nu)(t)|\le 2^{1+\beta}\beta T_0\|g\|_{L^1(\nu)}|t|^{-1-\beta}. \tag{1.1}$$
For $t\notin\operatorname{supp}g$ with $\operatorname{dist}(t,\operatorname{supp}g)\ge\delta$ also
$|k(g\nu)(t)|\le\delta^{-\beta}\|g\|_{L^1(\nu)}$. With 1D restricted growth this makes every integral
$\int k(g\nu)(1-\psi)\,d\nu$ in the definition of $\ell_\nu$ absolutely convergent.

**Lemma 0 (independence of the cut-off).** If $\psi_1,\psi_2\in\operatorname{Lip}_0$ are both $\equiv1$ on a
neighbourhood of $\operatorname{supp}g$, the two expressions for $\ell_\nu(g)$ agree.

*Proof.* $\theta:=\psi_1-\psi_2\in\operatorname{Lip}_0$ vanishes on an open $V\supset\operatorname{supp}g$; let
$\delta:=\operatorname{dist}(\operatorname{supp}g,\mathbb R\setminus V)>0$. $B_\nu$ is bilinear (each $B_\nu$ is absolutely
convergent because $|H_{g,h}(t,\tau)|\le C|t-\tau|$ and $H_{g,h}$ has compact support), so
$B_\nu(g,\psi_1)-B_\nu(g,\psi_2)=B_\nu(g,\theta)=\tfrac12\iint k(t-\tau)g(\tau)\theta(t)-\tfrac12\iint k(t-\tau)\theta(\tau)g(t)$;
the splitting is legitimate since on the support of each piece $|t-\tau|\ge\delta$, so the integrands are bounded by
$\delta^{-\beta}\|g\|_\infty\|\theta\|_\infty$ times the indicator of a compact set (and the restriction $t\ne\tau$ is
automatic). Renaming $t\leftrightarrow\tau$ in the second piece and using $k(\tau-t)=-k(t-\tau)$ shows that both pieces
equal $\tfrac12\int\theta\,k(g\nu)\,d\nu$. So $B_\nu(g,\theta)=\int\theta\,k(g\nu)\,d\nu$, which is exactly
$-\big[\int k(g\nu)(1-\psi_1)d\nu-\int k(g\nu)(1-\psi_2)d\nu\big]$. $\square$

**Lemma 1 (limit formula).** Let $\nu$ have 1D restricted growth and $g$ be admissible. For $R\ge2T_0+1$,
$\ell_\nu(g)=B_\nu(g,\psi_R)+\int k(g\nu)(1-\psi_R)d\nu$ and
$\big|\int k(g\nu)(1-\psi_R)d\nu\big|\le 2^{1+\beta}\beta T_0\|g\|_{L^1(\nu)}\int_{|t|\ge R}|t|^{-1-\beta}d\nu\to0$.
Hence $\ell_\nu(g)=\lim_{R\to\infty}B_\nu(g,\psi_R)$.

*Proof.* $\psi_R\equiv1$ on $[-R,R]\supset(-T_0-1,T_0+1)$; apply Lemma 0, and (1.1) on $\{|t|\ge R\}\supset\operatorname{supp}(1-\psi_R)$,
together with dominated convergence ($\int_{|t|\ge1}|t|^{-1-\beta}d\nu<\infty$). $\square$

**Lemma 2 (finite measures).** Let $0<\nu(\mathbb R)<\infty$. For every bounded Lipschitz $g$ the integral
$Q_\nu(g):=\iint_{t\ne\tau}k(t-\tau)[g(\tau)-g(t)]\,d\nu(t)d\nu(\tau)$ converges absolutely, and:
(a) $\ell_\nu(g)=\tfrac12Q_\nu(g)$ for admissible $g$;
(b) if $\nu$ is 1D-reflectionless then $Q_\nu(g)=0$ for **every** bounded Lipschitz $g$.

*Proof.* $|k(t-\tau)||g(\tau)-g(t)|\le|t-\tau|^{-\beta}\min\{\operatorname{Lip}(g)|t-\tau|,2\|g\|_\infty\}\le\max\{\operatorname{Lip}g,2\|g\|_\infty\}$,
a constant, and $\nu\times\nu$ is finite. (a) By Lemma 1, $\ell_\nu(g)=\lim_R B_\nu(g,\psi_R)$. Pointwise
$H_{g,\psi_R}(t,\tau)\to\frac12[g(\tau)-g(t)]$, and $H_{g,\psi_R}$ is bounded by $\|g\|_\infty$ and Lipschitz with
constant $\le\frac12(\|g\|_\infty+\operatorname{Lip}g)$ uniformly in $R\ge1$ (as $\operatorname{Lip}\psi_R=1/R$), and vanishes
on the diagonal; so $|k\,H_{g,\psi_R}|\le C$ uniformly and dominated convergence gives (a).
(b) Let $g$ be bounded Lipschitz, $\tilde g:=g-\nu(\mathbb R)^{-1}\int g\,d\nu$ (bounded Lipschitz, $\int\tilde g\,d\nu=0$,
$Q_\nu(\tilde g)=Q_\nu(g)$). Fix $h\in\operatorname{Lip}_0$ with $\int h\,d\nu=1$ (e.g. $\psi_A/\int\psi_Ad\nu$ for large $A$).
Put $g_M:=\tilde g\psi_M-(\int\tilde g\psi_Md\nu)h$: admissible, so $0=2\ell_\nu(g_M)=Q_\nu(\tilde g\psi_M)-(\int\tilde g\psi_Md\nu)Q_\nu(h)$.
As $M\to\infty$: $\int\tilde g\psi_Md\nu\to\int\tilde g\,d\nu=0$ (dominated convergence), and
$Q_\nu(\tilde g\psi_M)\to Q_\nu(\tilde g)$ by dominated convergence, since $\tilde g\psi_M\to\tilde g$ pointwise with
$\|\tilde g\psi_M\|_\infty\le\|\tilde g\|_\infty$ and $\operatorname{Lip}(\tilde g\psi_M)\le\operatorname{Lip}\tilde g+\|\tilde g\|_\infty$ for $M\ge1$.
Hence $Q_\nu(g)=Q_\nu(\tilde g)=0$. $\square$

**Lemma 3 (pointwise criterion).** Let $\nu$ have 1D restricted growth and finite local $\beta$-energy:
$\mathcal E_A:=\iint_{[-A,A]^2,\ t\ne\tau}|t-\tau|^{-\beta}d\nu\,d\nu<\infty$ for all $A$. Then
(a) $W_\nu(\tau)$ is an absolutely convergent integral for $\nu$-a.e. $\tau$ and $W_\nu\in L^1_{\rm loc}(\nu)$;
(b) $\ell_\nu(g)=-\int gW_\nu\,d\nu$ for admissible $g$;
(c) $\nu$ is 1D-reflectionless iff $W_\nu$ is $\nu$-a.e. equal to a constant.

*Proof.* (a) Split the integral defining $W_\nu(\tau)$, $|\tau|\le A$, into $\{|t-\tau|<1\}$, $\{|t-\tau|\ge1,|t|\le2A+2\}$ and
$\{|t|>2A+2\}$. On the middle set the integrand is bounded by $2$ and the mass is finite. On the last set
$\chi_{|t|>1}=1$ and $|k(\tau-t)-k(-t)|\le2^{1+\beta}\beta A|t|^{-1-\beta}$ by (F1), integrable by restricted growth. The
first set gives $\int_{|t-\tau|<1,t\ne\tau}|\tau-t|^{-\beta}d\nu(t)$ (plus a bounded term), and
$\int_{[-A,A]}\big(\int_{|t-\tau|<1,t\ne\tau}|\tau-t|^{-\beta}d\nu(t)\big)d\nu(\tau)\le\mathcal E_{A+1}<\infty$ (Tonelli).
The atom correction $\nu(\{\tau\})k(-\tau)\chi_{|\tau|>1}$ is bounded on $[-A,A]$. This gives (a).

(b) Take $R\ge 2T_0+2$. Each half of $B_\nu(g,\psi_R)$ is absolutely convergent, because
$\iint_{t\ne\tau}|t-\tau|^{-\beta}|g(\tau)|\psi_R(t)\,d\nu\,d\nu\le\|g\|_\infty\mathcal E_{2R}$. Renaming variables in the
second half, $B_\nu(g,\psi_R)=\iint_{t\ne\tau}k(t-\tau)g(\tau)\psi_R(t)\,d\nu(t)d\nu(\tau)=-\int g(\tau)\Phi_R(\tau)\,d\nu(\tau)$
with $\Phi_R(\tau):=\int_{t\ne\tau}k(\tau-t)\psi_R(t)\,d\nu(t)$. For $|\tau|\le T_0$ with $W_\nu(\tau)$ defined,
since $\psi_R(\tau)=1$,
$$\Phi_R(\tau)-W_\nu(\tau)=\underbrace{\int_{t\ne\tau}[k(\tau-t)-k(-t)\chi_{|t|>1}](\psi_R(t)-1)\,d\nu(t)}_{=:\varepsilon_R(\tau)}
+\underbrace{\int k(-t)\chi_{|t|>1}\psi_R(t)\,d\nu(t)}_{=:C_R}, \tag{1.2}$$
where the atom term $\nu(\{\tau\})k(-\tau)\chi_{|\tau|>1}$ of $W_\nu$ has been absorbed into $C_R$ (the point $t=\tau$
is included in $C_R$). All three integrals converge absolutely ($C_R$: compact support, $|k(-t)|\le1$ for $|t|>1$).
On $\operatorname{supp}(\psi_R-1)\subset\{|t|\ge R\}$ we have $|t|\ge2|\tau|$, so (F1) gives
$|\varepsilon_R(\tau)|\le\eta_R:=2^{1+\beta}\beta T_0\int_{|t|\ge R}|t|^{-1-\beta}d\nu\to0$. $C_R$ does not depend on $\tau$
and $\int g\,d\nu=0$, so $B_\nu(g,\psi_R)=-\int gW_\nu\,d\nu-\int g\varepsilon_R\,d\nu$, $|\int g\varepsilon_R\,d\nu|\le\|g\|_{L^1(\nu)}\eta_R$.
Lemma 1 gives (b).

(c) "If" is immediate from (b). "Only if": assume $\nu\ne0$, take $g_0\in\operatorname{Lip}_0$ with $\int g_0d\nu=1$ and
$c:=\int g_0W_\nu d\nu$. For every $g\in\operatorname{Lip}_0$, $g-(\int g\,d\nu)g_0$ is admissible, so
$\int g(W_\nu-c)\,d\nu=0$. The locally finite signed measure $(W_\nu-c)\nu$ annihilates $\operatorname{Lip}_0$, hence
$C_c(\mathbb R)$ (uniform approximation with supports in a fixed compact set), hence vanishes: $W_\nu=c$ $\nu$-a.e. $\square$

**Lemma 4 (re-centred symmetric truncation).** Assume $\Lambda:=\sup_x\nu([x,x+1])<\infty$ (this implies 1D restricted
growth). Let $\tau$ satisfy $\int_{|t-\tau|<1,t\ne\tau}|\tau-t|^{-\beta}d\nu(t)<\infty$ and put
$E_R(\tau):=\int_{t\ne\tau}k(\tau-t)\Psi\big(\tfrac{t-\tau}{R}\big)d\nu(t)$. Then $W_\nu(\tau)=\lim_{R\to\infty}[E_R(\tau)-C_R]$
with $C_R$ as in (1.2). In particular $W_\nu(p)-W_\nu(q)=\lim_{R\to\infty}[E_R(p)-E_R(q)]$.

*Proof.* Identity (1.2) with its bound used only $\psi_R(\tau)=1$ and $|t|\ge 2|\tau|$ on $\{|t|\ge R\}$ (take
$T_0:=|\tau|$, $R\ge2|\tau|+2$), so $\Phi_R(\tau)-C_R\to W_\nu(\tau)$. Next,
$|\Psi(t/R)-\Psi((t-\tau)/R)|\le|\tau|/R$, and the difference vanishes unless one of $|t|/R,|t-\tau|/R$ exceeds $1$ and the
other is below $2$, which forces $R-|\tau|<|t|<2R+|\tau|$. For $R\ge4|\tau|$ this gives $|t-\tau|\ge R/2$ there, and the
$\nu$-mass of $\{|t|<2R+|\tau|\}$ is $\le\Lambda(4R+2|\tau|+2)$. Hence
$|\Phi_R(\tau)-E_R(\tau)|\le (R/2)^{-\beta}(|\tau|/R)\Lambda(4R+2|\tau|+2)=O(R^{-\beta})\to0$. $\square$

**Lemma 5 (paired lattice sums).** For $N>0$ define $S_N(y):=0$ for $y\in N\mathbb Z$, and otherwise
$S_N(y):=\sum_{n\ge0}\big[(y_0+Nn)^{-\beta}-(N-y_0+Nn)^{-\beta}\big]$, where $y_0\in(0,N)$, $y_0\equiv y\pmod N$. Then:
(i) the series converges absolutely;
(ii) for every $y\in\mathbb R$: $\lim_{R\to\infty}\sum_{m\in\mathbb Z,\ y\ne Nm}k(y-Nm)\Psi\big(\tfrac{y-Nm}{R}\big)=S_N(y)$;
(iii) $S_N$ is $N$-periodic and odd; it is real-analytic on $\mathbb R\setminus N\mathbb Z$ with
$S_N'(y)=-\beta\sum_{n\ge0}[(y_0+Nn)^{-1-\beta}+(N-y_0+Nn)^{-1-\beta}]<0$; $S_N>0$ on $(0,N/2)$ and $S_N<0$ on $(N/2,N)$.

*Proof.* (i) For $0<a\le b$, $0\le a^{-\beta}-b^{-\beta}\le\beta(b-a)a^{-1-\beta}$; here $|b-a|=|N-2y_0|<N$ and
$\min\ge Nn$, so the $n$-th term is $O(n^{-1-\beta})$. (ii) If $y=Nm_0$, the sum is
$\sum_{m\ne m_0}k(N(m_0-m))\Psi(N(m_0-m)/R)=0$ by oddness of $k$ and evenness of $\Psi$. Otherwise the points $y-Nm$ are
$y_0+Nn$ ($n\ge0$) and $-(N-y_0+Nn)$ ($n\ge0$), so with $f_R(u):=u^{-\beta}\Psi(u/R)$ the (finite) sum equals
$\sum_{n\ge0}[f_R(a_n)-f_R(b_n)]$, $a_n=y_0+Nn$, $b_n=N-y_0+Nn$. Write
$f_R(a_n)-f_R(b_n)=(a_n^{-\beta}-b_n^{-\beta})\Psi(a_n/R)+b_n^{-\beta}[\Psi(a_n/R)-\Psi(b_n/R)]$. The first part tends to the
series by dominated convergence (by (i)); the second is $\le b_n^{-\beta}N/R$ and is nonzero only for
$R-N\le Nn\le 2R$, at most $R/N+2$ values of $n$, each with $b_n^{-\beta}\le (R-N)^{-\beta}$; total $O(R^{-\beta})$.
(iii) Periodicity is built in; $y_0\mapsto N-y_0$ swaps the two terms, so $S_N(-y)=-S_N(y)$. On
$\{z\in\mathbb C:|z-y|<\alpha/2\}$ with $y\in[\alpha,N-\alpha]$ the terms $(z+Nn)^{-\beta}-(N-z+Nn)^{-\beta}$ (principal branch)
are holomorphic and $O(n^{-1-\beta})$ uniformly, so the series is holomorphic there (Weierstrass), and may be
differentiated termwise; this gives the formula for $S_N'$. For $y\in(0,N/2)$ every term is $>0$ since $y<N-y$;
oddness and periodicity give the sign on $(N/2,N)$. $\square$

(Remark: $S_N(y)=N^{-\beta}[\zeta(\beta,y_0/N)-\zeta(\beta,1-y_0/N)]$ with the Hurwitz zeta function; used only in the
numerics.)

**Lemma 6 (discrete criterion).** Let $\nu=\sum_{q\in P}w_q\delta_q$ with $P$ locally finite, $w_q>0$ and
$\Lambda<\infty$. Then $\nu$ satisfies the hypotheses of Lemmas 3 and 4 at every atom, and $\nu$ is 1D-reflectionless
iff $\lim_{R\to\infty}[E_R(p)-E_R(q)]=0$ for all $p,q\in P$.

*Proof.* $\mathcal E_A$ is a finite sum over pairs of distinct atoms in $[-A,A]$; the local integral in Lemma 4 is a
finite sum. Each atom has positive mass, so "$W_\nu$ constant $\nu$-a.e." means "$W_\nu$ constant on $P$"; combine
Lemma 3(c) with Lemma 4. $\square$

## 2. H1 (reduction) — reconstruction

Write $x=(x',t)$, $y=(y',\tau)\in\mathbb R^{d-1}\times\mathbb R$, $\mu=m_{d-1}\otimes\nu$, $\sigma_{d-2}:=\mathcal H^{d-2}(S^{d-2})$
($\sigma_0=2$), and
$$c_{d,s}:=\int_{\mathbb R^{d-1}}(1+|u|^2)^{-\frac{s+1}2}du=\pi^{\frac{d-1}2}\frac{\Gamma(\frac{s+1}2-\frac{d-1}2)}{\Gamma(\frac{s+1}2)}
=\pi^{\frac{d-1}2}\frac{\Gamma(\frac{\beta+1}2)}{\Gamma(\frac{s+1}2)}$$
(the standard formula $\int_{\mathbb R^n}(1+|u|^2)^{-a}du=\pi^{n/2}\Gamma(a-\frac n2)/\Gamma(a)$, $a>\frac n2$; here
$a-\frac n2=\frac{s-d+2}2=\frac{\beta+1}2>0$). Exponents used repeatedly: $d-1-s=-\beta<0$, $d-s>0$, $s>1$.

**(a) $\mu$ is a measure in the sense of [JNRT].** It is a locally finite Borel measure on $\mathbb R^d$ and
$\mu(\{x\})=m_{d-1}(\{x'\})\nu(\{t\})=0$.

**(b) Diffuse.** Let $Q=[-A,A]^d$. Since $1-s<0$, $(|z|^2+h^2)^{\frac{1-s}2}\le|z|^{1-s}$, so by Tonelli
$$\iint_{Q\times Q}\frac{d\mu\,d\mu}{|x-y|^{s-1}}\le\nu([-A,A])^2(2A)^{d-1}\int_{|z|\le2A\sqrt{d-1}}|z|^{1-s}dz
=\nu([-A,A])^2(2A)^{d-1}\sigma_{d-2}\frac{(2A\sqrt{d-1})^{d-s}}{d-s}<\infty .$$
Every compact set lies in some such $Q$.

**(c) Restricted growth.** By Tonelli $\int_{|x|\ge1}|x|^{-s-1}d\mu=\int\rho(t)\,d\nu(t)$ with
$\rho(t):=\int_{\mathbb R^{d-1}}\chi_{\{|x'|^2+t^2\ge1\}}(|x'|^2+t^2)^{-\frac{s+1}2}dx'$. For $|t|\ge1$ the substitution
$x'=|t|u$ gives $\rho(t)=c_{d,s}|t|^{d-1-(s+1)}=c_{d,s}|t|^{-1-\beta}$, and
$(1+|t|)^{-1-\beta}\le|t|^{-1-\beta}\le2^{1+\beta}(1+|t|)^{-1-\beta}$. For $|t|<1$:
$\rho(t)\ge\int_{|x'|\ge1}(|x'|^2+1)^{-\frac{s+1}2}dx'=:c_2>0$, and (integrand $\le1$ on the domain, $\le|x'|^{-s-1}$ for
$|x'|\ge1$) $\rho(t)\le m_{d-1}(B'(0,1))+\sigma_{d-2}/(s+2-d)<\infty$, while $(1+|t|)^{-1-\beta}\in[2^{-1-\beta},1]$. Thus
$\rho(t)\asymp(1+|t|)^{-1-\beta}$ uniformly, and restricted growth of $\mu$ $\iff\int(1+|t|)^{-1-\beta}d\nu<\infty$.

**(d) Three kernel identities** ($h\ne0$, $j\le d-1$, $z\in\mathbb R^{d-1}$):

* (I1) $\int h(|z|^2+h^2)^{-\frac{s+1}2}dz=c_{d,s}k(h)$, and $\int|h|(|z|^2+h^2)^{-\frac{s+1}2}dz=c_{d,s}|h|^{-\beta}$ (substitute $z=|h|u$).
* (I2) $\int|z|(|z|^2+h^2)^{-\frac{s+1}2}dz=|h|^{-\beta}\int|u|(1+|u|^2)^{-\frac{s+1}2}du<\infty$ (at infinity the radial
  integrand is $\asymp r^{d-2-s}$, $d-2-s<-1$), hence $\int z_j(|z|^2+h^2)^{-\frac{s+1}2}dz=0$ by $z\mapsto-z$. Also
  $\int(|z|^2+h^2)^{-s/2}dz=|h|^{-\beta}\int(1+|u|^2)^{-s/2}du<\infty$ (as $s>d-1$).
* (I3) For $\phi_0\in\operatorname{Lip}_0(\mathbb R^{d-1})$:
  $\iint(x'_j-y'_j)|x'-y'|^{-s-1}[\phi_0(y')-\phi_0(x')]\,dx'dy'=0$, absolutely convergent. Indeed the integrand is
  bounded by $|x'-y'|^{-s}\min\{\operatorname{Lip}\phi_0|x'-y'|,2\|\phi_0\|_\infty\}[\chi_{P'}(x')+\chi_{P'}(y')]$,
  $P'=\operatorname{supp}\phi_0$, and $\int|z|^{-s}\min\{|z|,1\}dz<\infty$ ($d-s>0$ at $0$, $d-1-s<0$ at $\infty$);
  substituting $x'=y'+z$ and integrating first in $y'$ gives $\int z_j|z|^{-s-1}\big[\int(\phi_0(y')-\phi_0(y'+z))dy'\big]dz=0$.

**(e) The pairing.** Assume 1D restricted growth. Let $f\in\operatorname{Lip}_0(\mathbb R^d)$, $\int f\,d\mu=0$,
$\operatorname{supp}f\subset B'(0,r_0)\times[-T_0,T_0]$, $\rho_0:=\max_{\operatorname{supp}f}|y|$. Put
$F(t):=\int f(x',t)dx'$. Then $F\in\operatorname{Lip}_0(\mathbb R)$ ($\operatorname{Lip}F\le\operatorname{Lip}f\cdot m_{d-1}(B'(0,r_0))$,
$\operatorname{supp}F\subset[-T_0,T_0]$), and $\int F\,d\nu=\int f\,d\mu=0$.
Fix $\varphi\in\operatorname{Lip}_0(\mathbb R)$, $0\le\varphi\le1$, $\varphi\equiv1$ on $[-T_0-1,T_0+1]$,
$\operatorname{supp}\varphi\subset[-T,T]$; fix $\chi\in\operatorname{Lip}_0(\mathbb R^{d-1})$, $0\le\chi\le1$, $\chi\equiv1$ on
$B'(0,1)$, and $\chi_R:=\chi(\cdot/R)$. For $R\ge r_0+1$, $\psi_R(x):=\chi_R(x')\varphi(t)$ is in $\operatorname{Lip}_0(\mathbb R^d)$
and $\equiv1$ on $B'(0,R)\times[-T_0-1,T_0+1]$, a neighbourhood of $\operatorname{supp}f$. By the definition
(independence of the cut-off is part of [JNRT]'s definition; the proof is the $d$-dimensional copy of Lemma 0)
$$\langle\mathcal R(f\mu),1\rangle_\mu=A_R+B_R,\quad A_R:=\iint K(x-y)H_{f,\psi_R}(x,y)\,d\mu\,d\mu,\quad
B_R:=\int\mathcal R(f\mu)(1-\psi_R)\,d\mu .$$

*Decay.* If $\psi_R(x)\ne1$ then $\operatorname{dist}(x,\operatorname{supp}f)\ge1$, so
$|\mathcal R(f\mu)(x)|\le\|f\|_{L^1(\mu)}$; if moreover $|x|\ge2\rho_0$ then, by $\mathcal R(f\mu)(x)=\int[K(x-y)-K(x)]f(y)d\mu(y)$
and $\|DK(u)\|\le s|u|^{-s-1}$, $|\mathcal R(f\mu)(x)|\le s2^{s+1}\rho_0\|f\|_{L^1(\mu)}|x|^{-s-1}$. So
$|\mathcal R(f\mu)(x)|\le C_f(1+|x|)^{-s-1}$ on $\{\psi_R\ne1\}$, uniformly in $R$, and $\int(1+|x|)^{-s-1}d\mu<\infty$ by (c).

*The term $B_R$.* $1-\psi_R=(1-\varphi(t))+\varphi(t)(1-\chi_R(x'))$, and both summands are supported in $\{\psi_R\ne1\}$.
So $B_R=B^{(1)}+B^{(2)}_R$ with absolutely convergent integrals, and
$|B^{(2)}_R|\le C_f\,\nu([-T,T])\int_{|x'|\ge R}|x'|^{-s-1}dx'=C_f\,\nu([-T,T])\,\sigma_{d-2}R^{d-2-s}/(s+2-d)\to0$.
In $B^{(1)}=\int(1-\varphi(t))\mathcal R(f\mu)(x)\,d\mu(x)$ we have $|t-\tau|\ge1$ for all $\tau\in[-T_0,T_0]$ whenever
$\varphi(t)<1$; by (I2), $\iint|K(x-y)||f(y)|dx'd\mu(y)\le\|f\|_{L^1(\mu)}\int(|z|^2+1)^{-s/2}dz<\infty$ for such $t$, so Fubini
and (I1), (I2) give $\int\mathcal R(f\mu)_d(x',t)dx'=c_{d,s}\int k(t-\tau)f(y)d\mu(y)=c_{d,s}\,k(F\nu)(t)$ and
$\int\mathcal R(f\mu)_j(x',t)dx'=0$ for $j<d$. Hence $B^{(1)}=c_{d,s}\big(\int k(F\nu)(1-\varphi)\,d\nu\big)e_d$.

*The term $A_R$.* Let $H_\infty(x,y):=\tfrac12[f(y)\varphi(t)-\varphi(\tau)f(x)]$. It vanishes on the diagonal, is bounded by
$M_f:=\|f\|_\infty$, is Lipschitz in $x$ with constant $L:=\frac12(\|f\|_\infty\operatorname{Lip}\varphi+\operatorname{Lip}f)$, and is
supported in $\{y\in\operatorname{supp}f,|t|\le T\}\cup\{x\in\operatorname{supp}f,|\tau|\le T\}$. With the nonincreasing
function $g_0(r):=r^{-s}\min\{Lr,M_f\}$,
$\int_{|t|\le T}g_0(|x-y|)d\mu(x)\le\nu([-T,T])\int_{\mathbb R^{d-1}}g_0(|z|)dz=:\nu([-T,T])M_0$, with
$M_0\le\sigma_{d-2}[L/(d-s)+M_f/(s+1-d)]<\infty$. Hence
$\iint|K(x-y)H_\infty|\,d\mu\,d\mu\le2\mu(\operatorname{supp}f)\nu([-T,T])M_0<\infty$, and $A_\infty:=\iint KH_\infty\,d\mu\,d\mu$
is well defined. Moreover
$H_{f,\psi_R}-H_\infty=-\tfrac12[f(y)\varphi(t)(1-\chi_R(x'))-f(x)\varphi(\tau)(1-\chi_R(y'))]$, and for $R\ge2r_0$,
$y\in\operatorname{supp}f$, $|x'|\ge R$ we have $|x-y|\ge|x'|/2$; so
$|A_R-A_\infty|\le\|f\|_{L^1(\mu)}2^s\nu([-T,T])\int_{|x'|\ge R}|x'|^{-s}dx'=O(R^{d-1-s})\to0$.
Therefore $\langle\mathcal R(f\mu),1\rangle_\mu=\lim_R(A_R+B^{(1)}+B_R^{(2)})=A_\infty+B^{(1)}$.

*Computing $A_\infty$.* By Fubini, $A_\infty=\iint I(t,\tau)\,d\nu(t)d\nu(\tau)$ with
$I(t,\tau):=\iint K(x-y)H_\infty(x,y)\,dx'dy'$, absolutely convergent for $\nu\times\nu$-a.e. $(t,\tau)$.
- $t\ne\tau$: the two halves of $H_\infty$ give separately absolutely convergent integrals (by (I1), (I2):
  $\iint|K(x-y)||f(y',\tau)|dx'dy'\le C|t-\tau|^{-\beta}\int|f(y',\tau)|dy'$). Integrating first in $x'$ (resp. $y'$),
  (I1) gives $I_d(t,\tau)=c_{d,s}k(t-\tau)\frac12[F(\tau)\varphi(t)-\varphi(\tau)F(t)]=c_{d,s}k(t-\tau)H_{F,\varphi}(t,\tau)$, and (I2)
  gives $I_j(t,\tau)=0$ for $j<d$.
- $t=\tau$ (relevant only at atoms of $\nu$): $K_d(x-y)=(t-\tau)|x-y|^{-s-1}=0$, so $I_d(t,t)=0$; and
  $I_j(t,t)=\frac12\varphi(t)\iint(x'_j-y'_j)|x'-y'|^{-s-1}[f(y',t)-f(x',t)]dx'dy'=0$ by (I3) with $\phi_0=f(\cdot,t)$.

So $A_\infty=c_{d,s}\big(\iint_{t\ne\tau}k(t-\tau)H_{F,\varphi}\,d\nu\,d\nu\big)e_d=c_{d,s}B_\nu(F,\varphi)e_d$ — the diagonal
is excluded automatically, matching the 1D convention. Since $\varphi\equiv1$ near $\operatorname{supp}F$,
$$\boxed{\ \langle\mathcal R(f\mu),1\rangle_\mu=c_{d,s}\Big[B_\nu(F,\varphi)+\int k(F\nu)(1-\varphi)d\nu\Big]e_d=c_{d,s}\,\ell_\nu(F)\,e_d\ }.$$

**(f) Equivalence.** Under 1D restricted growth, $\mu$ is diffuse with restricted growth by (b), (c). If $\nu$ is
1D-reflectionless, every pairing vanishes by (e). Conversely, given admissible $g$, let $f(x',t):=\chi_1(x')g(t)$ with
$\chi_1\in\operatorname{Lip}_0(\mathbb R^{d-1})$, $\int\chi_1=1$; then $f\in\operatorname{Lip}_0(\mathbb R^d)$, $\int f\,d\mu=0$, $F=g$,
so $0=c_{d,s}\ell_\nu(g)$, and $c_{d,s}>0$. Without 1D restricted growth $\mu$ is not reflectionless (no restricted
growth), and $\ell_\nu$ is undefined.

**Verdict H1: VALID.** All parts were reconstructed, including the constant $c_{d,s}$ (numerically confirmed for
$d=2,3$, `code_blind/checks.py`). Nothing needed to change.

## 3. H2 (examples) — reconstruction

Scaling: for $c>0$ the admissible $g$ for $c\nu$ and $\nu$ coincide and $\ell_{c\nu}(g)=c^2\ell_\nu(g)$ (each of $B_\nu$
and $\int k(g\nu)(1-\psi)d\nu$ is quadratic in $\nu$); $c=0$ is trivial. So take $c=1$.

**$m_1$.** $m_1$ has restricted growth, finite local $\beta$-energy ($\iint_{[-A,A]^2}|t-\tau|^{-\beta}dt\,d\tau<\infty$ as
$\beta<1$) and $\Lambda=1$. At every $\tau$, $E_R(\tau)=\int k(\tau-t)\Psi((t-\tau)/R)dt=\int k(-u)\Psi(u/R)du=0$ (odd,
integrable). By Lemma 4, $W_{m_1}(p)-W_{m_1}(q)=0$ for all $p,q$; by Lemma 3(c), $m_1$ is 1D-reflectionless.

**$\delta_p$.** $\nu\times\nu$ is carried by the diagonal, so $B_\nu\equiv0$. If $g$ is admissible then $g(p)=0$, so
$g=0$ $\nu$-a.e. and $k(g\nu)\equiv0$. Hence $\ell_\nu(g)=0$.

**Two-weight lattices.** $\nu=\sum_jw_j\delta_{p+jh}$, $h>0$, $w_j\ge0$, $w_{j+2}=w_j$. If all $w_j=0$ there is
nothing to prove; otherwise Lemma 6 applies to the atoms (those $j$ with $w_j>0$). For an atom $q=p+j_0h$,
$$E_R(q)=\sum_{m\ne0}w_{j_0+m}k(-mh)\Psi(mh/R)=\sum_{m\ge1}k(mh)\Psi(mh/R)\,[w_{j_0-m}-w_{j_0+m}]=0,$$
because $(j_0+m)-(j_0-m)=2m$ is even. So $E_R\equiv0$ on the atoms for every $R$, and $\nu$ is 1D-reflectionless.

**Hyperplane families.** *Rigid motions preserve reflectionlessness:* for $Tx=Ox+b$ ($O$ orthogonal) and
$\mu'=T_\#\mu$: diffuseness is preserved ($|Tx-Ty|=|x-y|$); restricted growth is equivalent (for locally finite
measures) to $\int(1+|x|)^{-s-1}d\mu<\infty$, which is preserved since $1+|Tx|\asymp1+|x|$. For $f'$ admissible for
$\mu'$, $f:=f'\circ T$ is admissible for $\mu$; with $\psi:=\psi'\circ T$ and $K(Oz)=OK(z)$ one gets
$\langle\mathcal R(f'\mu'),\psi'\rangle_{\mu'}=O\langle\mathcal R(f\mu),\psi\rangle_\mu$ and
$\mathcal R(f'\mu')(Tx)=O\,\mathcal R(f\mu)(x)$, hence $\langle\mathcal R(f'\mu'),1\rangle_{\mu'}=O\langle\mathcal R(f\mu),1\rangle_\mu$.
*Application:* $L=q_0+v^\perp$ with $v\ne0$, $q_0\in L\cap\mathbb Rv$. Choose $O$ with $Oe_d=v/|v|$ (so
$O(\mathbb R^{d-1}\times\{0\})=v^\perp$) and $T(x',t):=O(x',t)+q_0$. Then $T$ maps $\mathbb R^{d-1}\times\{t\}$ isometrically
onto $L+tv/|v|$, so $T_\#(m_{d-1}\otimes\delta_t)=\mathcal H^{d-1}|_{L+tv/|v|}$ and
$$\sum_j\big(a\mathcal H^{d-1}|_{L+2jhv}+b\mathcal H^{d-1}|_{L+(2j+1)hv}\big)=T_\#\big(m_{d-1}\otimes\nu\big),\qquad
\nu=\sum_iw_i\delta_{ih|v|},\ w_{2j}=a,\ w_{2j+1}=b .$$
$\nu$ is 1D-reflectionless (spacing $h|v|$) with 1D restricted growth, so by H1 $m_{d-1}\otimes\nu$ is reflectionless,
and so is its image under $T$.

**Verdict H2: VALID.** Nothing needed to change. (If $v$ is not a unit vector the spacing is $h|v|$; the
statement is unaffected.)

## 4. H3 (non-equally-spaced 3-periodic family) — reconstruction

**Signs.** For $\delta<\frac12$: $3n+1+\delta<3n+2-\delta$, so every term of $A_1$ is $>0$. For $\delta>-\frac14$:
$3n+2+2\delta>3n+1-2\delta$, so every term of $A_2$ is $<0$. All bases are positive for $\delta\in(-1,\frac12)$. The
series converge absolutely (Lemma 5(i)). Hence $A_1(\delta)>0>A_2(\delta)$ on $(-\frac14,\frac12)$, and
$a=-A_2>0$, $b=A_1>0$. In the notation of Lemma 5: $A_1(\delta)=S_3(1+\delta)$ (here $y_0=1+\delta\in(\frac34,\frac32)$) and
$A_2(\delta)=S_3(2+2\delta)$ (here $y_0=2+2\delta\in(\frac32,3)$).

**Structure.** Since $3m-1-\delta=3(m-1)+2-\delta$,
$\nu_\delta=\sum_{\sigma=0}^2c_\sigma\sum_{m\in\mathbb Z}\delta_{q_\sigma+3m}$ with $q_0=0$, $q_1=1+\delta$, $q_2=2-\delta$,
$c_0=a$, $c_1=c_2=b$, and $0<q_1<q_2<3$, so the atoms are distinct and $\Lambda<\infty$. For an atom $p$, $E_R(p)$ is a
finite sum over the three sublattices, and Lemma 5(ii) applied to each gives
$$E(p):=\lim_{R\to\infty}E_R(p)=\sum_{\sigma=0}^2c_\sigma S_3(p-q_\sigma),$$
which is 3-periodic in $p$. Using oddness and 3-periodicity of $S_3$:
* $E(q_0)=aS_3(0)+bS_3(-1-\delta)+bS_3(-2+\delta)=b[-S_3(1+\delta)+S_3(1+\delta)]=0$, since $S_3(-2+\delta)=S_3(1+\delta)$.
* $E(q_1)=aS_3(1+\delta)+bS_3(0)+bS_3(2\delta-1)=aA_1+bS_3(2+2\delta)=aA_1+bA_2=-A_2A_1+A_1A_2=0$.
* $E(q_2)=aS_3(2-\delta)+bS_3(1-2\delta)+bS_3(0)=-aS_3(1+\delta)-bS_3(2+2\delta)=-(aA_1+bA_2)=0$, using
  $S_3(2-\delta)=S_3(-1-\delta)=-S_3(1+\delta)$ and $S_3(1-2\delta)=-S_3(2\delta-1)=-S_3(2+2\delta)$.

So $\lim_R[E_R(p)-E_R(p')]=0$ for all atoms, and by Lemma 6 $\nu_\delta$ is 1D-reflectionless. Its support
$3\mathbb Z\cup(3\mathbb Z+1+\delta)\cup(3\mathbb Z+2-\delta)$ has consecutive gaps $1+\delta,\,1-2\delta,\,1+\delta$, so it is
not an arithmetic progression for $\delta\ne0$. At $\delta=0$, $a=b$ and $\nu_0=a\sum_{j\in\mathbb Z}\delta_j$; as
$\delta\downarrow-\frac14$, $a\to0$ and the limit is an equally spaced lattice of spacing $\frac32$, as expected.

Numerics (`code_blind/checks.py`, `checks2.py`): for $\beta\in\{0.15,0.5,0.85\}$ and
$\delta\in\{-0.24,-0.1,0,0.2,0.45\}$ the three values $E(q_\sigma)$ are $O(10^{-16})$, and the Hurwitz-zeta values of
$A_1,A_2$ agree with directly summed series (12 digits at $\beta=0.5$).

**Verdict H3: VALID.** Nothing needed to change.

## 5. H4 (families of N-periodic configurations) — reconstruction

**Set-up.** Let $U:=\{(x,y)\in\mathbb R^{2N}:|x_r|<\frac14,\ |y_r|<\frac12\}$. For $(x,y)\in U$ put
$q_r:=r+x_r$, $w_r:=1+y_r>0$ ($r=0,\dots,N-1$) and $\nu_{x,y}:=\sum_{r}w_r\sum_{m\in\mathbb Z}\delta_{q_r+Nm}$; this is the
configuration $p_i=i+x_{i\bmod N}$, $w_i=1+y_{i\bmod N}$. The points $q_r+Nm$ are distinct and in increasing order,
$\Lambda<\infty$, and Lemma 6 applies. As in §4 (Lemma 5(ii) on each sublattice),
$$E_r(x,y):=\lim_{R\to\infty}E_R(q_r)=\sum_{\sigma=0}^{N-1}(1+y_\sigma)\,S_N(r-\sigma+x_r-x_\sigma),$$
and $E$ is $N$-periodic along the configuration. By Lemma 6, $\nu_{x,y}$ is 1D-reflectionless iff
$$F(x,y):=\big(E_r(x,y)-E_0(x,y)\big)_{r=1}^{N-1}=0 .$$
For $\sigma\ne r$ the argument $r-\sigma+x_r-x_\sigma$ stays in a compact subset of $\mathbb R\setminus N\mathbb Z$ (it lies
within $\frac12$ of $r-\sigma\in\{\pm1,\dots,\pm(N-1)\}$), and the $\sigma=r$ term is $(1+y_r)S_N(0)=0$. By Lemma 5(iii),
$F$ is real-analytic on $U$ (polynomial in $y$, analytic in $x$).

**Jacobian at $0$.** Since $S_N$ is odd and $N$-periodic, $S_N'$ is even and $N$-periodic. With
$\omega_j:=e^{2\pi ij/N}$ and $v_j:=(\omega_j^r)_{r}$:
* $J_y:=\big(\partial_{y_\sigma}E_r(0)\big)=\big(S_N(r-\sigma)\big)_{r,\sigma}$ is a real antisymmetric circulant with
  $J_yv_j=\lambda^y_jv_j$, $\lambda^y_j=\sum_{u=0}^{N-1}S_N(u)\omega_j^{-u}=-i\sum_{u=1}^{N-1}S_N(u)\sin(2\pi ju/N)$.
* $J_x:=\big(\partial_{x_\rho}E_r(0)\big)$, with $\partial_{x_\rho}E_r(0)=\delta_{r\rho}\sum_{\sigma\ne r}S_N'(r-\sigma)-(1-\delta_{r\rho})S_N'(r-\rho)$,
  is a real symmetric circulant with $J_xv_j=\lambda^x_jv_j$,
  $\lambda^x_j=\sum_{u=1}^{N-1}S_N'(u)\big(1-\omega_j^{-u}\big)=\sum_{u=1}^{N-1}S_N'(u)\big(1-\cos\tfrac{2\pi ju}N\big)$
  (the sine part cancels because $S_N'(N-u)=S_N'(u)$).

By Lemma 5(iii), $S_N'(u)<0$ for $u=1,\dots,N-1$, and $1-\cos(2\pi j/N)>0$ for $j\not\equiv0$. So $\lambda^x_0=0$
and $\lambda^x_j<0$ for $j=1,\dots,N-1$: $\ker J_x=\mathbb R\mathbf 1$ (translations) and
$\operatorname{Im}J_x=\mathbf 1^\perp$. Let $P(v):=(v_r-v_0)_{r\ge1}$, so $DF(0)=P\circ[J_x\,|\,J_y]$. Restricted to
$\{v:v_0=0\}$, $P\circ J_x$ is injective: $PJ_xv=0$ forces $J_xv\in\mathbb R\mathbf 1\cap\mathbf 1^\perp=\{0\}$, so
$v\in\mathbb R\mathbf 1$, and $v_0=0$ gives $v=0$. Hence $\partial F/\partial(x_1,\dots,x_{N-1})(0)$ is an invertible
$(N-1)\times(N-1)$ matrix.

**Manifold.** By the real-analytic implicit function theorem (e.g. Krantz–Parks, *The Implicit Function Theorem*,
Thm. 2.3.5; or the holomorphic implicit function theorem applied to the complexification of $F$) there are a
neighbourhood $U_0\subset U$ of $0$ and a real-analytic map $X$ defined near $0\in\mathbb R^{N+1}$ such that
$$F^{-1}(0)\cap U_0=\{(x_0,X(x_0,y),y)\}\cap U_0,$$
a real-analytic embedded submanifold of dimension $2N-(N-1)=N+1$. (For $N=1$ there are no equations and the set is all
of $U$.)

**Non-AP members for $N\ge3$.** *(i) Which members have AP support.* Near $0$ the support
$\{i+x_{i\bmod N}:i\in\mathbb Z\}$ has $L+O(1)$ points in $[0,L)$, so an AP $a+h\mathbb Z$ equal to it must have $h=1$; then all
consecutive gaps $1+x_{r+1}-x_r$ and $1+x_0-x_{N-1}$ equal $1$, i.e. $x=x_0\mathbf 1$. Conversely $x=x_0\mathbf 1$ gives AP
support. *(ii) The AP members.* For $x=x_0\mathbf 1$, $E_r=\sum_\sigma(1+y_\sigma)S_N(r-\sigma)=(J_y(\mathbf 1+y))_r$ exactly.
Since $J_y$ is antisymmetric with $J_y\mathbf 1=(\sum_uS_N(u))\mathbf 1=0$, we have $\operatorname{Im}J_y\subset\mathbf 1^\perp$, so
"$J_y(\mathbf 1+y)\in\mathbb R\mathbf 1$" iff $\mathbf 1+y\in\ker J_y$. *(iii) $\operatorname{rank}J_y\ge2$ for $N\ge3$.* In
$\sum_{u=1}^{N-1}S_N(u)\sin(2\pi u/N)$ every term is $\ge0$, since $S_N$ and $\sin(2\pi\cdot/N)$ are both $>0$ on $(0,N/2)$
and both $<0$ on $(N/2,N)$. The term $u=1$ is $>0$ because $1<N/2$. So $\lambda^y_1\ne0$, and
$\lambda^y_{N-1}=\overline{\lambda^y_1}\ne0$ with $N-1\ne1$. *(iv) Conclusion.* If every point of the manifold near $0$ had
AP support, then $\mathbf 1+y\in\ker J_y$ for all $y$ in a neighbourhood of $0$ (the $y$-coordinates of the graph are
free), forcing $\ker J_y=\mathbb R^N$, which contradicts (iii). So arbitrarily close to $0$ the manifold contains
reflectionless configurations with non-AP support. (Equivalently, the AP members form a linear piece of dimension
$1+\dim\ker J_y\le N-1<N+1$.) For $N=2$, $S_2(1)=0$, so $J_y=0$ and the manifold is exactly $\{x_0=x_1\}$: the two-weight
lattices of H2. This is consistent with H2 and shows that "$N\ge3$" is needed.

Numerics: finite-difference Jacobians at $0$ have rank $N-1$ for $N=1,\dots,6$ and $\beta\in\{0.3,0.7\}$; the
eigenvalues $\lambda^x_j<0$ and $\lambda^y_1\ne0$ ($N\ge3$) are as predicted. A Newton solve with $y=(0,0.01,0)$, $N=3$,
$\beta=0.5$ gives the reflectionless configuration with gaps $(1.0015139,1.0015139,0.9969723)$ (residual $10^{-31}$), and
similarly for $N=4$.

**Verdict H4: VALID.** Nothing needed to change. (Of the $N+1$ dimensions, two are the trivial ones: translation
$x\mapsto x+c\mathbf 1$ and weight scaling.)

## 6. H5 (rigidity for finite measures) — reconstruction

Let $\nu\ne0$ be finite and 1D-reflectionless. (Finite measures automatically have 1D restricted growth.) By
Lemma 2(b), $Q_\nu(g)=0$ for every bounded Lipschitz $g$. Take the clamp $\phi_R(t):=\max\{-R,\min\{R,t\}\}$, which is
bounded, 1-Lipschitz and nondecreasing. For $t\ne\tau$, $k(t-\tau)[\phi_R(\tau)-\phi_R(t)]\le0$: $k(t-\tau)$ has the
sign of $t-\tau$ and $\phi_R(\tau)-\phi_R(t)$ has the opposite sign or vanishes. Hence
$$0=Q_\nu(\phi_R)=-\iint_{t\ne\tau}|k(t-\tau)|\,|\phi_R(\tau)-\phi_R(t)|\,d\nu(t)d\nu(\tau),$$
so the nonnegative integrand vanishes $\nu\times\nu$-a.e. on $\{t\ne\tau\}$. On $\{(t,\tau)\in(-R,R)^2:t\ne\tau\}$ it equals
$|t-\tau|^{1-\beta}>0$, so $(\nu\times\nu)(\{(t,\tau)\in(-R,R)^2:t\ne\tau\})=0$ for every $R$, i.e.
$(\nu\times\nu)(\{t\ne\tau\})=0$. If $\operatorname{supp}\nu$ contained two points $p\ne q$, disjoint open neighbourhoods
$U\ni p$, $V\ni q$ would give $(\nu\times\nu)(U\times V)=\nu(U)\nu(V)>0$, a contradiction. So
$\operatorname{supp}\nu=\{p\}$ and $\nu=c\delta_p$ with $c=\nu(\mathbb R)>0$.

Conversely $c\delta_p$ is finite, 1D-reflectionless (H2) and has every moment.

**Verdict H5: VALID — and the hypothesis $\int|t|^{1-\beta}d\nu<\infty$ is superfluous.** The reconstruction proves:
*every finite nonzero 1D-reflectionless $\nu$ is $c\delta_p$.* The moment condition would be needed for the naive test
function $g(t)=t$, where $Q_\nu(t)=-\iint|t-\tau|^{1-\beta}d\nu\,d\nu$. The bounded clamps $\phi_R$ together with the sign
of the integrand avoid it. Nothing in the stated claim is wrong; it can be strengthened.

## 7. H6 (half-line warning example) — reconstruction

Let $\alpha:=\beta/2\in(0,\frac12)$ and $d\nu=t_+^{\alpha-1}dt$.

**Restricted growth** holds: near $0$, $t^{\alpha-1}$ is integrable, and at $\infty$,
$(1+t)^{-1-\beta}t^{\alpha-1}\asymp t^{-2-\alpha}$.

**The field vanishes on $(0,\infty)$.** For $t>0$ the integral $\int_0^\infty k(t-\tau)\tau^{\alpha-1}d\tau$ converges
absolutely: near $\tau=t$ by $\beta<1$, near $0$ by $\alpha>0$, and at $\infty$ the integrand is $O(\tau^{-1-\alpha})$.
Substituting $\tau=tu$ it equals $t^{-\alpha}I$ with
$I=\int_0^1(1-u)^{-\beta}u^{\alpha-1}du-\int_1^\infty(u-1)^{-\beta}u^{\alpha-1}du$. Substituting $u=1/v$ in the second
integral turns it into $\int_0^1(1-v)^{-\beta}v^{\beta}v^{1-\alpha}v^{-2}dv=\int_0^1(1-v)^{-\beta}v^{\alpha-1}dv$, using
$\beta+1-\alpha-2=\alpha-1$. So $I=B(\alpha,1-\beta)-B(\alpha,1-\beta)=0$.

**Why Lemma 3 does not apply.** The local $\beta$-energy is infinite at $0$: with $\tau=tu$,
$\iint_{[0,1]^2}|t-\tau|^{-\beta}d\nu\,d\nu=\int_0^1t^{-1}J(1/t)\,dt$, where
$J(X)=\int_0^X|1-u|^{-\beta}u^{\alpha-1}du\uparrow2B(\alpha,1-\beta)>0$. This integral diverges logarithmically.
The pairing is still defined, because $B_\nu$ only needs $|H|\le C|t-\tau|$.

**Computation of $\ell_\nu$.** Let $g$ be admissible, $\operatorname{supp}g\subset[-T_0,T_0]$, $R\ge2T_0+2$,
$\psi:=\psi_R$. Since the integrand of $B_\nu(g,\psi)$ is absolutely integrable, dominated convergence gives
$B_\nu(g,\psi)=\lim_{\varepsilon\downarrow0}\iint_{t,\tau>\varepsilon}k(t-\tau)H_{g,\psi}\,d\nu\,d\nu$. For fixed
$\varepsilon>0$ the density of $\nu$ on $(\varepsilon,\infty)$ is bounded by $\varepsilon^{\alpha-1}$, so each half of
$H_{g,\psi}$ is absolutely integrable over $(\varepsilon,2R]^2$. As in Lemma 3(b) this gives
$$\iint_{t,\tau>\varepsilon}kH_{g,\psi}=-\int_{\tau>\varepsilon}g(\tau)\Phi^\varepsilon(\tau)d\nu(\tau),\qquad
\Phi^\varepsilon(\tau):=\int_{t>\varepsilon}k(\tau-t)\psi(t)d\nu(t).$$
For $\varepsilon<\tau\le T_0$, the vanishing of the full field at $\tau$ and $\psi=1$ on $(0,\varepsilon]$ give
$\Phi^\varepsilon(\tau)=-\int_{(0,\varepsilon]}k(\tau-t)d\nu(t)-G_R(\tau)$ with
$G_R(\tau):=\int k(\tau-t)(1-\psi_R(t))d\nu(t)$. All pieces converge absolutely; $G_R$ is bounded on $[0,T_0]$ since
$\int_R^\infty(t/2)^{-\beta}t^{\alpha-1}dt<\infty$. Hence
$$B_\nu(g,\psi_R)=\lim_{\varepsilon\downarrow0}\big[P_\varepsilon+\textstyle\int_{\tau>\varepsilon}gG_R\,d\nu\big],\qquad
P_\varepsilon:=\int_{\tau>\varepsilon}g(\tau)\Big[\int_0^\varepsilon(\tau-t)^{-\beta}t^{\alpha-1}dt\Big]\tau^{\alpha-1}d\tau .$$
*The boundary term.* Substituting $t=\varepsilon a$, $\tau=\varepsilon b$, the total power of $\varepsilon$ is
$2-\beta+2(\alpha-1)=0$, so
$P_\varepsilon=\int_1^\infty g(\varepsilon b)h(b)\,db$ with $h(b):=b^{\alpha-1}\int_0^1(b-a)^{-\beta}a^{\alpha-1}da$.
$h$ is bounded near $b=1$ (it tends to $B(\alpha,1-\beta)$) and $h(b)\sim\alpha^{-1}b^{-1-\alpha}$ at $\infty$, so
$h\in L^1(1,\infty)$. Dominated convergence gives $P_\varepsilon\to g(0)\Theta$ with $\Theta:=\int_1^\infty h$.
*The far term.* $\int_{\tau>\varepsilon}gG_Rd\nu\to\int gG_Rd\nu=\int g\,(G_R-G_R(0))\,d\nu$ (since $\int g\,d\nu=0$), and by (F1)
$|G_R(\tau)-G_R(0)|\le2^{1+\beta}\beta T_0\int_{t\ge R}t^{-1-\beta}d\nu\to0$.
With Lemma 1: $\ell_\nu(g)=\Theta g(0)+\lim_R\big[\int gG_Rd\nu+\int k(g\nu)(1-\psi_R)d\nu\big]=\Theta g(0)$.

**The constant.** With $a=bc$ and then $b=1/x$:
$\Theta=\int_1^\infty b^{-1}\int_0^{1/b}(1-c)^{-\beta}c^{\alpha-1}dc\,db=\int_0^1x^{-1}\int_0^x(\cdots)dc\,dx
=\int_0^1(1-c)^{-\beta}c^{\alpha-1}\log(1/c)\,dc$.
Differentiating $B(a,b)$ under the integral, this equals
$-\partial_aB(a,1-\beta)|_{a=\alpha}=B(\alpha,1-\beta)[\psi_\Gamma(1-\alpha)-\psi_\Gamma(\alpha)]$ ($\psi_\Gamma$ = digamma). The
reflection formula $\psi_\Gamma(1-z)-\psi_\Gamma(z)=\pi\cot\pi z$ then gives
$\Theta=\pi\cot(\pi\beta/2)\,B(\beta/2,1-\beta)>0$, since $\beta/2\in(0,\frac12)$; positivity is also clear from the
integral. Numerically the closed form, the log-integral and the double integral agree, e.g. $16.47487350$ at
$\beta=0.5$ and $100.2135282434$ at $\beta=0.2$.

**Not reflectionless.** $g:=\Psi-\kappa\Psi(\cdot-10)$ with $\kappa:=\int\Psi d\nu/\int\Psi(\cdot-10)d\nu>0$ is
admissible, $g(0)=1$, and $\ell_\nu(g)=\Theta\ne0$.

**Verdict H6: VALID.** Stronger than stated: $\ell_\nu(g)=\Theta g(0)$ holds for every admissible $g$, not just for
suitable ones; "suitable" is needed only for $g(0)\ne0$. Nothing needed to change.

## 8. H7 (periodic measures with a.e. constant field) — reconstruction

**Reading of the statement.** $\nu$ is locally finite with $\nu(\cdot+1)=\nu$. "Field" means $W_\nu(t)$ (NOTE §2.1),
evaluated at Lebesgue-a.e. $t$. Such $t$ are not atoms, so the atom correction is absent. Any other regularisation
differs from $W_\nu$ by a $t$-independent constant, so "constant a.e." does not depend on the choice. The parenthetical
integrability hypothesis is automatic: $\int_{-A}^A\int_{|\tau|\le B}|t-\tau|^{-\beta}d\nu(\tau)\,dt\le\nu([-B,B])\cdot2(2A)^{1-\beta}/(1-\beta)$.
In particular $\int_{|\tau-t|<1}|t-\tau|^{-\beta}d\nu(\tau)<\infty$ for a.e. $t$. Hypothesis: $W_\nu=c_0$ a.e.

**Step 1: $W_\nu\in L^1_{\rm loc}(dt)$, with a truncation formula.** $\Lambda=\sup_x\nu([x,x+1])\le2\nu([0,1))<\infty$, so 1D
restricted growth holds. For $R>2$ put $W_R(t):=\int_{|\tau|\le R}k(t-\tau)d\nu(\tau)-\int_{1<|\tau|\le R}k(-\tau)d\nu(\tau)$.
For a.e. $t\in[0,1]$, (F1) gives
$|W_\nu(t)-W_R(t)|=\big|\int_{|\tau|>R}[k(t-\tau)-k(-\tau)]d\nu\big|\le2^{1+\beta}\beta\int_{|\tau|>R}|\tau|^{-1-\beta}d\nu=:\eta_R\to0$.
Also $\int_0^1|W_R|\,dt<\infty$ by Tonelli ($\sup_\tau\int_0^1|t-\tau|^{-\beta}dt\le2/(1-\beta)$). Hence
$W_\nu\in L^1(0,1)$, and the same argument works on any bounded interval.

**Step 2: Fourier coefficients.** Fix $n\ne0$. The constant part of $W_R$ has zero $n$-th coefficient, so
$\widehat{W_\nu}(n):=\int_0^1W_\nu e^{-2\pi int}dt=\lim_R\int_0^1\int_{|\tau|\le R}k(t-\tau)d\nu(\tau)e^{-2\pi int}dt$.
By Fubini and periodicity ($\tau=\sigma+j$, $\sigma\in[0,1)$, $j\in\mathbb Z$, $u=t-j$):
$$\int_{|\tau|\le R}\!\int_0^1k(t-\tau)e^{-2\pi int}dt\,d\nu(\tau)=\int_{[0,1)}e^{-2\pi in\sigma}\Big[\int_{I_R(\sigma)}k(v)e^{-2\pi inv}dv\Big]d\nu(\sigma),$$
where $I_R(\sigma)=[-j_+-\sigma,\,1-j_--\sigma]$ and $j_\pm$ are the largest and smallest integers in
$[-R-\sigma,R-\sigma]$, so both endpoints of $I_R(\sigma)$ tend to $\mp\infty$. For $n\ne0$ the improper integral
$\hat k(n):=\lim_{A,B\to\infty}\int_{-A}^Bk(v)e^{-2\pi inv}dv$ exists, and the partial integrals are bounded uniformly in
$A,B\ge1$: $\int_{-1}^1|k|<\infty$, and $\int_1^Bv^{-\beta}e^{\mp2\pi inv}dv$ is bounded by $2/(\pi|n|)$ after integrating
by parts against the monotone $v^{-\beta}$. Dominated convergence in $\sigma$ gives
$$\widehat{W_\nu}(n)=\hat k(n)\,\hat\nu(n),\qquad\hat\nu(n):=\int_{[0,1)}e^{-2\pi in\sigma}d\nu(\sigma),$$
$$\hat k(n)=-2i\int_0^\infty v^{-\beta}\sin(2\pi nv)dv=-2i\,\operatorname{sign}(n)\,\Gamma(1-\beta)\cos(\pi\beta/2)\,(2\pi|n|)^{\beta-1}\ne0 .$$
This uses $\int_0^\infty x^{\mu-1}\sin x\,dx=\Gamma(\mu)\sin(\pi\mu/2)$ for $0<\mu<1$, with $\mu=1-\beta$; the value was
checked numerically.

**Step 3: conclusion.** $W_\nu=c_0$ a.e. gives $\widehat{W_\nu}(n)=0$, hence $\hat\nu(n)=0$, for all $n\ne0$. The
projection of $\nu|_{[0,1)}$ to the circle $\mathbb R/\mathbb Z$ is a finite measure whose nonzero Fourier–Stieltjes
coefficients vanish, so it is $\hat\nu(0)$ times Lebesgue measure (uniqueness theorem). By periodicity
$\nu(A)=\sum_j\nu((A-j)\cap[0,1))$, so $\nu=c\,m_1$ with $c=\nu([0,1))$. Conversely, by Lemma 4,
$W_{c\,m_1}(\tau)=\lim_R[E_R(\tau)-C_R]=0$ for every $\tau$, since both $E_R$ and $C_R$ are integrals of odd integrable
functions.

**Verdict H7: VALID.** The parenthetical local-integrability hypothesis is automatic under the stated reading.
Nothing needed to change.

## 9. Numerics (evidence only)

Scripts: `code_blind/checks.py` and `code_blind/checks2.py` (mpmath, 30 digits); outputs are in
`code_blind/checks_output.txt` and `checks2_output.txt`.
* H1: $\int_{\mathbb R^{d-1}}h(|z|^2+h^2)^{-(s+1)/2}dz=c_{d,s}h^{-\beta}$ to 15 digits for $(d,s)\in\{(2,1.3),(2,1.8),(3,2.5),(3,2.1)\}$,
  $h\in\{0.3,1,2.7\}$.
* H3: the fields at $q_0,q_1,q_2$ are below $10^{-15}$ for all 15 tested $(\beta,\delta)$. Lemma 5's Hurwitz form agrees
  with a brute-force re-centred smooth truncation ($R=4000$, error $\approx10^{-6}$) and with direct partial sums plus an
  Euler–Maclaurin tail (12 digits at $\beta=0.5$; at $\beta=0.15$ the remaining $\approx3\cdot10^{-6}$ is the slowly converging
  tail of the direct sum). mpmath's `nsum` is unreliable for these slowly convergent paired series.
* H4: Jacobian rank $N-1$ for $N\le6$; signs of $\lambda^x_j,\lambda^y_1$ as proved; Newton solutions with non-AP support for
  $N=3,4$.
* H6: field at $t=1$ is $\approx10^{-28}$ after careful quadrature; $\Theta$ closed form equals the log-integral to 15
  digits ($\beta=0.05,0.2,0.5,0.9$).
* H7: $\hat k(n)$ closed form matches oscillatory quadrature to $\approx10^{-8}$ relative.

## 10. Comparison with the written proofs

Under the blindness rule this reconstruction did not read the constructor's file, so the line-by-line comparison is
left to the coordinator. Points worth checking there:
(1) H1 with atomic $\nu$: the in-hyperplane interactions ($t=\tau$, $x'\ne y'$) must be shown to vanish. Here this is done
by $K_d=0$ for the $d$-th component and by translation invariance in $x'$, (I3), for the others. This is what justifies
excluding the diagonal in the 1D form.
(2) H1: the passage from the $d$-dimensional cut-off to a 1D cut-off. Here this is done with product cut-offs
$\chi(x'/R)\varphi(t)$ and the limit $R\to\infty$.
(3) H5: if the written proof uses $g(t)=t$, it needs the $(1-\beta)$-moment. The clamp argument of §6 removes that
hypothesis.
(4) H6: the boundary term is $\Theta g(0)$ for every admissible $g$.
(5) Criterion: the atom correction in $W_\nu$, i.e. including $t=\tau$ in $C_R$ in (1.2), is consistent with NOTE §2.1.

