# Constructor B (second pass) — random-sparse-zygmund (W001-Q5, N233)

Status line: **version 2 (final for this pass): full proofs of B1–B5 in §§2–6, numerics in §7, open problems in §8, claims ledger at the end.
Question q:main itself remains open; new positive classes: every fixed set (B1), polynomial families (B2), bounded-rank Bohr-type sets incl. the
paper's open rank-2 test family (B4).**

Notation as in the FINAL paper `paper/random-sparse-zygmund/main.tex` (cited [P]): $\mathbb T=\mathbb R/\mathbb Z$, $\mu$, $e_r$,
$A=A_n$ uniform $N$-subset of $[n]$, $N=\lfloor n^p\rfloor$, $\frac12<p<1$, $\delta=N/n\le n^{p-1}$; $T^\Lambda_E=(\hat\chi_E(\lambda'-\lambda))$,
$\lambda(E,\Lambda)=\lambda_{\min}(T^\Lambda_E)=1/C(E,\Lambda)$; $c_J(m)=\frac m2(\frac m{28})^{2J-2}$ ([P, Lemma 2.3], Turán–Nazarov);
$\ell_1=\lceil\frac1{1-p}\rceil-1$, $s_1=\lfloor\frac1{1-p}\rfloor$. For $S\subset\mathbb Z\setminus\{0\}$ symmetric, $\Gamma_S(A)$ is the graph on $A$
with edges $\{a,a'\}$, $a'-a\in S$; its connected components are the *$S$-clusters* of $A$.

## 0. Summary of claims (ledger at the end)

| # | Claim | Tag |
|---|---|---|
| B1 | **Non-adaptive theorem, all sets.** For every $s$ with $s(1-p)>p$ (e.g. $s=s_1$), every $m$ and every $B>0$: for $n\ge n_1(m,s,B)$ and **every** measurable $E$ with $\mu(E)\ge m$ (chosen independently of $A_n$), $\mathbb P[C(E,A_n)\ge 2/c_s(m)]\le s!\,(256L_n^3/c_s(m)^2)^s\,n^{p-s(1-p)}+n^{-B}+e^{-N/4}$, $L_n=\log(12n^{2+2B})$. Uniform in $E$. With $s=s_1$ the exponent $2s_1-1$ is sharp (arcs) when $\frac1{1-p}\notin\mathbb Z$. | [proved] (uses matrix Bernstein, Tropp 2012) |
| B2 | **Adaptive, polynomial families.** For every deterministic family $\mathcal E_n$ with $\#\mathcal E_n\le n^{A}$: w.h.p. $C(E,A_n)\le 2/c_s(m)$ for all $E\in\mathcal E_n$ with $\mu(E)\ge m$, if $s(1-p)-p>A$. Consequence: Boolean combinations of $\le k_0$ periodized arcs with moduli $\le n^{C}$ (adaptive). | [proved] (from B1) |
| B3 | **GAP-cluster lemma.** For $K\in\mathbb N$: w.h.p., simultaneously for **all** $D\in\mathbb Z^K$, the clusters of $A_n$ for the generalized progression $P(D;L)=\{i\cdot D:\|i\|_\infty\le L\}$ have $\le s$ points, if $(2L+1)^K\le n^{1-p-\varepsilon}$, $s\varepsilon>K+p$ (or $L$ fixed and $(s+1)(1-p)>K+1$). | [proved] |
| B4 | **Adaptive, rank-$K$ Bohr-type sets.** At confidence $1-\eta$: $C(B^{(D)},A_n)\le 2/c_s(m)$ for all $D\in(\mathbb Z\setminus0)^K$ and all $k$-grid sets $B\subset\mathbb T^K$ with $\mu(B^{(D)})\ge m$, $k\le\kappa_{K,\eta}(m,n)\asymp n^{(1-p-\varepsilon)/K}/\log n$; for fixed $k$ w.h.p. with $s=\lfloor\frac{K+1}{1-p}\rfloor$. Includes the paper's open test family (rank-2 Bohr sets / boxes). | [proved modulo Bourgain/Talagrand as in [P, Thm 1.9(a)]] |
| B5 | Structure of a counterexample: on the B4 event, a set with $C(E,A_n)>2/c_s(m)$ must be $\theta(m)$-far in $L^2$ from every $[0,1]$-valued function with spectrum in a rank-$K$ GAP of size $\le n^{1-p-\varepsilon}$, and must depend on $A_n$. Adaptive pseudorandom sublevel sets defeat every near/far splitting (§6). | [proved modulo Bourgain/Talagrand]; §6: [proved] (a,b) / [numerical] / [heuristic] |
| B6 | Numerics: non-adaptive many-arc sets; rank-2 boxes adapted to $A_n$; sublevel sets of random polynomials. All consistent with B1/B4 and a positive answer. | [numerical] (§7) |

## 1. Plan / mechanisms (first version)

**Mechanism 1 (B1).** Fix $E$, $\mu(E)\ge m$. Split the frequencies by size of $\hat\chi_E$: $S=\{0<|r|<n:\ |\hat\chi_E(r)|\ge\tau\}$, $\#S\le1/(4\tau^2)$
(Parseval). Then $T^A_E=B+X$, $B$ = block-diagonal part over the $S$-clusters of $A$ (Turán: $B\ge c_s(m)$ if clusters have $\le s$ points),
$X=H_A-W$, where $H$ is the fixed $n\times n$ Toeplitz matrix with entries $\hat\chi_E(r)\mathbf 1[r\notin S\cup\{0\}]$ (zero diagonal, entries
$<\tau$, columns of norm $\le\frac12$, operator norm $\le1+1/(4\tau)$), $H_A$ its random principal submatrix, and $W$ the within-cluster part of $H_A$
($\|W\|\le(s-1)\tau$). Random principal submatrix bound (decoupling + matrix Bernstein): $\|H_A\|\lesssim\delta\log n/\tau+\sqrt{\delta}\log^{3/2}n+\tau\log^{3/2}n$.
Choose $\tau\asymp c_s(m)/\log^{3/2}n$. Clusters: expected number of connected $(s+1)$-sets in $\Gamma_S(A)$ is $\le N s!(\#S\,\delta)^s$,
$\#S=O(\log^3 n)$, so $\to0$ iff $s(1-p)>p$.

**Mechanism 2 (B3/B4).** For $E=B^{(D)}$, replace each coordinate partition by Fejér means; the resulting $\Psi\in[0,1]$ has spectrum in the GAP
$P(D;L)$, so $\int\Psi|f|^2$ splits exactly over GAP-clusters (Turán on each), the error $e=\chi_E-\Psi$ has $\|e\|_2^2\lesssim Kk\log L/L$ and is
absorbed by $\Lambda(q)$ [P, Thm 1.9(a)] globally and by $\|f_C\|_4^2\le\sqrt{s}\|f_C\|^2$ on clusters. GAP clusters are bounded uniformly in
$D\in\mathbb Z^K$ by a lattice-point count (no union over $D$ needed).

**Why not more (B5).** Adaptive sets with small Fourier coefficients (e.g. sublevel sets of random-coefficient $f\in L^2_A$) have no large
spectrum, yet $\langle H_Ac,c\rangle\approx-m+m^2/2$ for the coefficient vector of $f$: any decomposition "Turán on clusters + small remainder in
operator norm" fails for them, although $C(E,A)\approx2/m^2$ there.

(Proofs follow in §§2–6; this file is updated incrementally.)

**Openness re-check (2026-12-09).** Web searches (Nazarov's problem "random sparse/sparce spectrum"; random subsets of density
$n^{p-1}$ and uncertainty principles for all measurable sets; Bohr sets) found nothing after 2026-12-06 bearing on Question q:main; the closest hits
(Fourier coefficients of continuous functions with sparse spectrum, arXiv 2605.06025; $L^1$-norms of sparse non-harmonic sums, arXiv 2409.07093;
Mockenhaupt–Schlag on random majorants, arXiv math/0207226) concern different questions. **Q remains open as far as we can tell.**

---

## 2. Tools

**Matrix Bernstein, rectangular case** [Tropp, *User-friendly tail bounds for sums of random matrices*, Found. Comput. Math. 12 (2012) 389–434,
Theorem 1.6; matrices have complex entries, §2.1 there]. Let $Z_1,\dots,Z_K$ be independent random $d_1\times d_2$ matrices with $\mathbb EZ_k=0$ and
$\|Z_k\|\le R$ a.s.; let $v=\max\{\|\sum_k\mathbb E Z_kZ_k^*\|,\|\sum_k\mathbb EZ_k^*Z_k\|\}$. Then $\mathbb P\{\|\sum_kZ_k\|\ge t\}\le(d_1+d_2)\exp\bigl(\frac{-t^2/2}{v+Rt/3}\bigr)$.
*Consequence used below:* for $\ell>0$ with $(d_1+d_2)e^{-\ell}\le\varepsilon$, with probability $\ge1-\varepsilon$:
$\|\sum_kZ_k\|\le\sqrt{2v\ell}+\frac23R\ell$. (With $a=\sqrt{2v\ell}$, $b=\frac23R\ell$, $t=a+b$: $\frac{a^2}2=v\ell$, $\frac{b^2}2=\frac{R\ell}3b$, $ab=\frac{2R\ell}3a\ge\frac{R\ell}3a$,
so $\frac{t^2}2\ge(v+\frac{Rt}3)\ell$.) The scalar case $d_1=d_2=1$ (one-sided, factor $1$ instead of $2$) is Bernstein's inequality.

**Lemma 2.1 (random principal submatrices).** [proved] Let $H$ be a Hermitian $n\times n$ matrix with zero diagonal, $|H_{ij}|\le\tau$,
$\|He_j\|\le\sigma$ for all $j$, and $\|H\|\le M$. Let $\xi_1,\dots,\xi_n$ be independent with $\mathbb P(\xi_j=1)=\delta'=1-\mathbb P(\xi_j=0)$,
$0<\delta'\le1$, let $\Sigma=\{j:\xi_j=1\}$ and $H_\Sigma$ the principal submatrix on $\Sigma$. For $0<\varepsilon<1$ put
$L=\log(4n^2/\varepsilon)$ and $u=\delta'+\sqrt{2\delta'L}$. Then
$$\mathbb P\bigl[\|H_\Sigma\|>4(u^2M+2u\sigma L+\tau L^{3/2})+4\sqrt{3\varepsilon}\,M\bigr]\le\sqrt{3\varepsilon}.$$

*Proof.* $R=\mathrm{diag}(\xi)$; $\|H_\Sigma\|=\|RHR\|$.
*Decoupling.* Let $\eta\in\{0,1\}^n$ have i.i.d. fair coordinates, independent of $\xi$, and $P_\eta=\mathrm{diag}(\eta)$. For $i\ne j$,
$\mathbb E\,\eta_i(1-\eta_j)=\frac14$, and $\eta_i(1-\eta_i)=0$; since $H_{ii}=0$, $\mathbb E_\eta[P_\eta HP_{1-\eta}]=\frac14H$. Hence
$RHR=4\mathbb E_\eta[Z_\eta]$ with $Z_\eta=RP_\eta HP_{1-\eta}R$, and by convexity of the norm $\|RHR\|\le4\mathbb E_\eta\|Z_\eta\|$ for every $\xi$.
For fixed $\eta$ let $I=\{\eta=1\}$, $J=\{\eta=0\}$ (if one is empty, $Z_\eta=0$); then $Z_\eta=R_IH_{IJ}R_J$ with $R_I=\mathrm{diag}(\xi_i)_{i\in I}$,
$R_J=\mathrm{diag}(\xi_j)_{j\in J}$ independent, and $H_{IJ}$ the $I\times J$ block, $\|H_{IJ}\|\le M$.
*Step 1.* $Y:=H_{IJ}R_J=\sum_{j\in J}\xi_jh_je_j^*$, $h_j=H_{IJ}e_j$, $\|h_j\|\le\sigma\le M$. $Y-\delta'H_{IJ}=\sum_j(\xi_j-\delta')h_je_j^*$: summands
have mean $0$, norm $\le\sigma$; $\sum_j\mathbb E[\cdot][\cdot]^*=\delta'(1-\delta')H_{IJ}H_{IJ}^*\preceq\delta'M^2$,
$\sum_j\mathbb E[\cdot]^*[\cdot]=\delta'(1-\delta')\mathrm{diag}(\|h_j\|^2)\preceq\delta'\sigma^2$. With $\ell=\log(n/\varepsilon)\le L$ ($d_1+d_2\le n$): with probability
$\ge1-\varepsilon$, $\|Y\|\le\delta'M+M\sqrt{2\delta'L}+\frac23\sigma L\le uM+\sigma L$.
*Step 2.* For $i\in I$, $\rho_i^2:=\sum_{j\in J}\xi_j|H_{ij}|^2$ is the squared norm of row $i$ of $Y$; $\mathbb E\rho_i^2\le\delta'\sigma^2$, and
$\rho_i^2-\mathbb E\rho_i^2=\sum_j(\xi_j-\delta')|H_{ij}|^2$ has summands bounded by $\tau^2$ and variance $\le\delta'\tau^2\sigma^2$. Bernstein with failure
$\varepsilon/n$ per row ($\log(n^2/\varepsilon)\le L$) and a union bound: with probability $\ge1-\varepsilon$,
$\rho^2:=\max_i\rho_i^2\le\delta'\sigma^2+\sqrt{2\delta'\tau^2\sigma^2L}+\frac23\tau^2L\le2\delta'\sigma^2+2\tau^2L$ (AM–GM).
*Step 3.* Conditionally on $R_J$: $Z_\eta=R_IY=\sum_{i\in I}\xi_ie_iy_i^*$ ($y_i^*$ = row $i$ of $Y$), $\mathbb E[Z_\eta|R_J]=\delta'Y$,
$Z_\eta-\delta'Y=\sum_i(\xi_i-\delta')e_iy_i^*$: norms $\le\rho$, $\sum\mathbb E[\cdot][\cdot]^*\preceq\delta'\rho^2$, $\sum\mathbb E[\cdot]^*[\cdot]=\delta'(1-\delta')Y^*Y\preceq\delta'\|Y\|^2$,
and $\rho\le\|Y\|$. With probability $\ge1-\varepsilon$: $\|Z_\eta\|\le\delta'\|Y\|+\|Y\|\sqrt{2\delta'L}+\frac23\rho L=u\|Y\|+\frac23\rho L$.
*Combination.* With probability $\ge1-3\varepsilon$ (for this $\eta$), using $\sqrt{2\delta'}\le u$:
$\|Z_\eta\|\le u^2M+u\sigma L+\frac23L(\sqrt{2\delta'}\sigma+\sqrt2\tau\sqrt L)\le u^2M+2u\sigma L+\tau L^{3/2}=:t_0$.
*Step 4 (undoing the decoupling).* $\|Z_\eta\|\le\|H_{IJ}\|\le M$ always. By Fubini, $\mathbb E_\xi\mathbb P_\eta(\|Z_\eta\|>t_0)=\mathbb E_\eta\mathbb P_\xi(\|Z_\eta\|>t_0)\le3\varepsilon$, so
by Markov $\mathbb P_\xi[\mathbb P_\eta(\|Z_\eta\|>t_0)>\sqrt{3\varepsilon}]\le\sqrt{3\varepsilon}$; off this event
$\|RHR\|\le4\mathbb E_\eta\|Z_\eta\|\le4(t_0+\sqrt{3\varepsilon}M)$. ∎

(This is the standard Bourgain–Tzafriri/Tropp route to $\|RHR\|\lesssim\delta\|H\|+\sqrt{\delta\log n}\,\|H\|_{1\to2}+\log n\,\|H\|_{\max}$; we only need the
crude form above, with extra logarithms, which we prove from Tropp's Theorem 1.6 to keep constants explicit.)

**Lemma 2.2 (clusters for a fixed set of differences).** [proved] Let $S\subset\mathbb Z\setminus\{0\}$ be finite and symmetric and $s\in\mathbb N$. The
probability that some $S$-cluster of $A_n$ has more than $s$ points is at most $N\,s!\,(\#S\,\delta)^s$.

*Proof.* A cluster with $\ge s+1$ points contains a connected $(s+1)$-set $T$ (run a breadth-first search inside it and stop after $s+1$ vertices).
Order $T$ as $v_0,\dots,v_s$ so that each $v_i$ ($i\ge1$) is adjacent to some $v_{j(i)}$, $j(i)<i$: $v_i=v_{j(i)}+r_i$, $r_i\in S$. The data
$(v_0,j(\cdot),(r_i))$ determine $T$; there are $\le n\cdot s!\cdot(\#S)^s$ of them, and $\mathbb P(T\subset A_n)=\pi_{s+1}\le\delta^{s+1}$ ([P, Lemma 2.5(i)]).
The expected number of such $T$ is $\le n\,s!\,(\#S)^s\delta^{s+1}=N\,s!\,(\#S\,\delta)^s$ ($n\delta=N$); Markov. ∎

## 3. B1: the non-adaptive theorem (every set, uniformly)

**Theorem B1.** [proved] Let $s\in\mathbb N$ with $s(1-p)>p$, $m\in(0,1]$, $B>0$, and $L_n=\log(12n^{2+2B})$. There is $n_1=n_1(p,m,s,B)$ such that for all
$n\ge n_1$ and every measurable $E\subset\mathbb T$ with $\mu(E)\ge m$ (a fixed set, not depending on $A_n$):
$$\mathbb P\Bigl[C(E,A_n)\ge\frac2{c_s(m)}\Bigr]\le s!\Bigl(\frac{256\,L_n^3}{c_s(m)^2}\Bigr)^s n^{p-s(1-p)}+n^{-B}+e^{-N/4}.$$
In particular ($s=s_1=\lfloor\frac1{1-p}\rfloor$, which satisfies $s_1(1-p)>p$): $\sup\{\mathbb P[C(E,A_n)\ge 2/c_{s_1}(\mu(E))]:\mu(E)\ge m\}\to0$, and for every
$A>0$ the choice $s(1-p)-p>A$, $B>A$ makes the failure probability $O(n^{-A}\log^{3s}n)$ uniformly in $E$.

*Sharpness.* For the arc $E=[-\frac m2,\frac m2]$, w.h.p. $A_n$ contains $\ell_1$ consecutive integers and $C(E,A_n)\ge\gamma_{\ell_1}^{-1}m^{-(2\ell_1-1)}$
([P, Thm 1.4(a),(c)]). If $\frac1{1-p}\notin\mathbb Z$ then $s_1=\ell_1$ and $2/c_{s_1}(m)=4\cdot28^{2\ell_1-2}m^{-(2\ell_1-1)}$: **for sets chosen independently of
$A_n$ the arc is the worst set, up to factors depending only on $p$.** (Adaptively, periodized arcs on $\ell_2$-term progressions force the larger
exponent $2\ell_2-1$, [P, Thm 1.4(d)]; so the gap between Q and its non-adaptive version is exactly the adaptivity.)

*Proof.* Fix $E$, $\mu(E)=m'\ge m$; write $c=c_s(m)\le c_s(m')$ and $L=L_n$.
(a) *Splitting of frequencies.* Put $\tau=c/(32L^{3/2})$ ($\le1/64$) and $S=\{r:0<|r|<n,\ |\hat\chi_E(r)|\ge\tau\}$. By Parseval
$\sum_{r\ne0}|\hat\chi_E(r)|^2=m'-m'^2\le\frac14$, so $\#S\le1/(4\tau^2)=256L^3/c^2$. Let $h=\sum_{r\notin S\cup\{0\}}\hat\chi_E(r)e_r=\chi_E-m'-\sum_{r\in S}\hat\chi_E(r)e_r$
and $H=(\hat h(a'-a))_{a,a'\in[n]}$, the Toeplitz compression of multiplication by $h$. Then $H$ is Hermitian with zero diagonal, $|H_{aa'}|<\tau$,
$\|He_a\|^2\le\sum_{r\ne0}|\hat\chi_E(r)|^2\le\frac14$, and $\|H\|\le\|h\|_\infty\le1+\sum_{r\in S}|\hat\chi_E(r)|\le1+\sqrt{\#S}\cdot\frac12\le1+\frac1{4\tau}\le\frac1{2\tau}$.
(b) *Deterministic decomposition.* Let $A\subset[n]$ be any set whose $S$-clusters have $\le s$ points. Let $\mathcal B$ be the block-diagonal part of
$T^A_E$ over the $S$-clusters, i.e. $\mathcal B=\bigoplus_CT^C_E$. By [P, Lemma 2.3], $T^C_E\ge c_{\#C}(m')\ge c$, so $\mathcal B\ge c$. If $a,a'$ lie in different
clusters then $a'-a\notin S\cup\{0\}$ and $|a'-a|<n$, so $(T^A_E)_{aa'}=\hat\chi_E(a'-a)=H_{aa'}$. Hence $T^A_E=\mathcal B+H_A-W$, where $H_A$ is the principal
submatrix of $H$ on $A$ and $W$ is its within-cluster part: blocks of size $\le s$, zero diagonal, entries $<\tau$, so $\|W\|\le(s-1)\tau$ (Schur). Thus
$$\lambda(E,A)\ge c-\|H_A\|-(s-1)\tau.\tag{3.1}$$
(c) *Clusters.* By Lemma 2.2, the $S$-clusters of $A_n$ have $\le s$ points except with probability
$\le N s!(\#S\delta)^s\le s!(256L^3/c^2)^sn^{p-s(1-p)}$ ($N\le n^p$, $\delta\le n^{p-1}$).
(d) *Random submatrix.* Let $\delta'=2\delta$ ($\le1$ for large $n$) and $\Sigma$ as in Lemma 2.1. Conditionally on $\#\Sigma=k$, $\Sigma$ is uniform among
$k$-subsets; a uniform $N$-subset of $\Sigma$ (when $k\ge N$; an independent uniform $N$-subset of $[n]$ otherwise) has the law of $A_n$ and lies in $\Sigma$
on $\{\#\Sigma\ge N\}$ (as in [P, Lemma 7.3]). Compression gives $\|H_A\|\le\|H_\Sigma\|$ for $A\subset\Sigma$, and $\mathbb P(\#\Sigma<N)\le e^{-N/4}$ (Chernoff,
$\mathbb E\#\Sigma=2N$). Lemma 2.1 with $\varepsilon=n^{-2B}/3$ (so $\sqrt{3\varepsilon}=n^{-B}$, $\log(4n^2/\varepsilon)=L$), $M=1/(2\tau)$, $\sigma=\frac12$: since
$u\le2\sqrt{2\delta'L}$ (as $\delta'\le2L$), with probability $\ge1-n^{-B}-e^{-N/4}$,
$$\|H_{A_n}\|\le\frac{16\delta'L}{\tau}+8\sqrt{2\delta'}L^{3/2}+4\tau L^{3/2}+\frac{2n^{-B}}{\tau}=\frac c8+\frac{512\,\delta'L^{5/2}+64\,n^{-B}L^{3/2}}{c}+8\sqrt{2\delta'}L^{3/2}.$$
(e) Let $n_1$ be such that for $n\ge n_1$: $2\delta\le1$, $(s-1)\le4L^{3/2}$ (so $(s-1)\tau\le c/8$), and the last two terms in (d) are $\le c/8$ (possible:
$\delta'\le2n^{p-1}$, $L=O_B(\log n)$, $c$ fixed). On the intersection of the events of (c) and (d), (3.1) gives $\lambda(E,A_n)\ge c-\frac c4-\frac c8>\frac c2$. ∎

*Remarks.* (i) Nothing about $E$ is used except $\mu(E)\ge m$: the bound is uniform over all measurable sets, including sets with $\asymp n$ arcs and
sets depending on $n$ arbitrarily (but not on $A_n$). (ii) By Fubini the same holds for random $E$ independent of $A_n$. (iii) The proof is the
"structured part + pseudorandom part" split: the large spectrum $S$ of $E$ has $O(\log^3 n)$ elements, and a random set sees each element of $S$ only
through bounded clusters; the small spectrum is invisible to a *random* principal submatrix. Adaptivity breaks step (c) (then $S$ depends on $A_n$;
Lemma B3 repairs this when $S$ lies in a bounded-rank GAP) and step (d) (see §6).

## 4. B2: adaptive sets from polynomial-size families

**Corollary B2.** [proved] Let $A_0\ge0$, $m\in(0,1]$, $s\in\mathbb N$ with $s(1-p)-p>A_0$. If $\mathcal E_n$ are deterministic families of measurable sets
with $\#\mathcal E_n\le n^{A_0}$ and $\mu(E)\ge m$ on $\mathcal E_n$, then $\mathbb P[\exists E\in\mathcal E_n:\ C(E,A_n)\ge2/c_s(m)]\to0$.

*Proof.* Union bound over $\mathcal E_n$ in Theorem B1 with $B=A_0+1$: $n^{A_0}\bigl(s!(256L_n^3/c_s(m)^2)^sn^{p-s(1-p)}+n^{-A_0-1}+e^{-N/4}\bigr)\to0$. ∎

**Corollary B2′ (Boolean combinations of boundedly many periodized arcs, all $m$ at once).** [proved] Fix $k_0,C_0\in\mathbb N$ and let
$\mathcal B_n$ be the family of sets $\Phi(P_1,\dots,P_{k_0})$, $\Phi$ a Boolean function, $P_j=\{x:D_jx\in I_j\}$ with $D_j\in\mathbb Z\cap[1,n^{C_0}]$ and $I_j$ arcs.
Let $s$ satisfy $s(1-p)-p-\frac12>(C_0+4)k_0+1$. There are $m'_n\to0$ and events of probability $\to1$ on which $C(E,A_n)\le4/c_s(\mu(E)/4)$ for all
$E\in\mathcal B_n$ with $\mu(E)\ge m'_n$. With [P, Lemma 2.6] (whose proof applies to any class of sets), Question q:main restricted to
$\bigcup_n\mathcal B_n$ has a positive answer at every confidence level.

*Proof.* Grid family $\mathcal G_n$: the same sets with endpoints of the $I_j$ in $n^{-2}\mathbb Z$; $\#\mathcal G_n\le2^{2^{k_0}}n^{(C_0+4)k_0}$. Rounding the endpoints of
$E\in\mathcal B_n$ down to $n^{-2}\mathbb Z$ gives $E'\in\mathcal G_n$ with $\mu(E\triangle E')\le\sum_j\mu(I_j\triangle I_j')\le2k_0n^{-2}$ ($x\mapsto D_jx$ preserves $\mu$). For
$f\in L^2_{A_n}$, $\|f\|_\infty\le\sqrt N\|f\|$, so $\int_E|f|^2\ge\int_{E'}|f|^2-2k_0Nn^{-2}\|f\|^2$. Let $m_i=2^{-i}$ and $i_n=\max\{i\le\log_2n:\ n\ge n_1(p,m_i,s,B),\
c_s(m_i)^{-2s}\le n^{1/2}\}$, $B=(C_0+4)k_0+2$; $i_n\to\infty$. Union bound over $i\le i_n$ and $E'\in\mathcal G_n$ with $\mu(E')\ge m_i$: failure
$\le\log_2n\cdot\#\mathcal G_n\,(s!(256L_n^3)^sn^{1/2+p-s(1-p)}+n^{-B}+e^{-N/4})\to0$. On the good event, for $E\in\mathcal B_n$ with $\mu(E)\ge m_n':=4m_{i_n}$ pick
$i\le i_n$ with $\mu(E)/4<m_i\le\mu(E)/2$; then $\mu(E')\ge\mu(E)-2k_0n^{-2}\ge m_i$ and $\lambda(E,A_n)\ge\frac12c_s(m_i)-2k_0n^{p-2}\ge\frac14c_s(\mu(E)/4)$ for
large $n$ (as $c_s(m_i)\ge n^{-1/(4s)}$). ∎

B4 below covers these sets for **all** moduli $D_j\in\mathbb Z$ and with $s$ independent of the number of arcs, but only at a fixed confidence level.
Conversely B2/B2′ allow ingredients that B4 cannot handle: the proof of B2′ works verbatim for Boolean combinations
$\Phi(E_0,P_1,\dots,P_{k_0})$ with one **arbitrary fixed** measurable set $E_0$ (or boundedly many), e.g. $\{x\in E_0:\|Dx\|\le\rho\}$, $D\le n^{C_0}$
(rounding only moves the arcs of the $P_j$; the family stays of polynomial size). [proved]

## 5. B3–B4: generalized-progression clusters and rank-$K$ Bohr-type sets

For $D\in\mathbb Z^K$ and $L\in\mathbb N$ let $P(D;L)=\{i\cdot D:\ i\in\mathbb Z^K,\ \|i\|_\infty\le L\}$ (a GAP of rank $\le K$, $\#P(D;L)\le(2L+1)^K$), and
call the components of $\Gamma_{P(D;L)\setminus\{0\}}(A)$ the *$(D,L)$-clusters* of $A$.

**Lemma B3 (GAP clusters, uniformly in $D$).** [proved] Let $K,L,s\in\mathbb N$ and let $\mathcal G=\mathcal G_n(K,L,s)$ be the event that for **every**
$D\in\mathbb Z^K$ all $(D,L)$-clusters of $A_n$ have $\le s$ points. Then
$$\mathbb P(\mathcal G^c)\le2^Ks!\,(2L+1)^{Ks}\,n^{1+K}\delta^{s+1}.$$
Hence (i) if $(2L+1)^K\le n^{1-p-\varepsilon}$: $\mathbb P(\mathcal G^c)\le2^Ks!\,n^{K+p-s\varepsilon}$; (ii) for fixed $L$: $\mathbb P(\mathcal G^c)\le C_{K,L,s}\,n^{K+1-(s+1)(1-p)}$.

*Proof.* As in Lemma 2.2, a bad event produces a connected $(s+1)$-set $T=\{v_0,\dots,v_s\}\subset A_n$ with $v_i=v_{j(i)}+w_i$, $j(i)<i$, $w_i=\iota_i\cdot D$,
labels $\iota_i\in\{-L,\dots,L\}^K$, for some $D\in\mathbb Z^K$. Given the labels, the vector $w=(w_1,\dots,w_s)=MD$ lies in the image of $\mathbb Z^K$ under the
integer $s\times K$ matrix $M$ with rows $\iota_i$, and in $[-(n-1),n-1]^s$. If $\rho=\operatorname{rank}M\le K$ and rows $t_1,\dots,t_\rho$ are linearly independent,
every row is a rational combination of them, so $w$ is determined by $(w_{t_1},\dots,w_{t_\rho})\in[-(n-1),n-1]^\rho$: at most $(2n)^K$ values of $w$.
So $T$ is determined by $(v_0,j(\cdot),(\iota_i),w)$, which takes at most $n\cdot s!\cdot(2L+1)^{Ks}(2n)^K$ values, **uniformly over all $D\in\mathbb Z^K$**;
each $T$ lies in $A_n$ with probability $\le\delta^{s+1}$. (i): exponent $1+K+(1-p-\varepsilon)s-(1-p)(s+1)=K+p-s\varepsilon$. ∎

For $K=1$ this is a cluster version of [P, Lemmas 5.1 and 6.1] (stated there for segments $P(D,y,J)$, all $D\in\mathbb N$).

**Grid sets.** A *$k$-grid set* is a set $B\subset\mathbb T^K$ that is a union of cells $c_1\times\dots\times c_K$, $c_j\in\mathcal P_j$, where each $\mathcal P_j$
is a partition of $\mathbb T$ into at most $k$ half-open arcs. For $D\in(\mathbb Z\setminus\{0\})^K$ put $B^{(D)}=\{x\in\mathbb T:(D_1x,\dots,D_Kx)\in B\}$.
Examples: periodized $k$-arc sets ($K=1$); rank-$K$ Bohr sets $\{x:\|D_jx-\vartheta_j\|\le\rho_j\ \forall j\}$ ($k=2$); Boolean combinations of $K$ periodized
$k$-arc sets with moduli $D_1,\dots,D_K$ ($2k$-grid); unions of $k$ boxes in $\mathbb T^K$ ($2k$-grid); e.g. $\{x\in I:\ Dx\in J\}$ ($K=2$, $D=(1,D)$). Note
$\mu(B^{(D)})\ne\mu(B)$ in general; all hypotheses below are on $\mu(B^{(D)})$. The number of arcs of $B^{(D)}$ is unbounded ($\asymp k\sum_j|D_j|$).

**Lemma B4.0 (Fejér approximation of grid sets).** [proved] Let $B$ be a $k$-grid set, $D\in(\mathbb Z\setminus0)^K$, $L\in\mathbb N$,
$\Psi(x)=\sum_{c_1\times\dots\times c_K\subset B}\prod_j\sigma_L\chi_{c_j}(D_jx)$ ($\sigma_L$ = Fejér mean). Then $0\le\Psi\le1$, $\operatorname{spec}\Psi\subset P(D;L)$, and
$e=\chi_{B^{(D)}}-\Psi$ satisfies $|e|\le1$ and $\|e\|_2^2\le\|e\|_1\le\frac{Kk(2+\log L)}{4L}$.

*Proof.* For $y\in\mathbb T$, $(\sigma_L\chi_c(y))_{c\in\mathcal P_j}$ is a probability vector (Fejér kernel $\ge0$, $\sum_c\chi_c=1$ a.e., $\sigma_L1=1$). For
$y\in\mathbb T^K$, $\Psi$ at $x$ with $y=Dx$ equals $\mathbb P(Z\in B)$ for independent random cells $Z_j\sim(\sigma_L\chi_c(y_j))_c$, while
$\chi_{B^{(D)}}(x)=\mathbf 1[Z^0\in B]$ with $Z^0_j=c_j(y_j)$ the cell containing $y_j$. Hence $0\le\Psi\le1$ and
$|e(x)|\le\mathbb P(Z\ne Z^0)\le\sum_jg_j(D_jx)$, $g_j(y)=1-\sigma_L\chi_{c_j(y)}(y)\in[0,1]$. The spectrum of $\prod_j\sigma_L\chi_{c_j}(D_j\cdot)$ lies in
$\sum_jD_j[-L,L]=P(D;L)$. By Parseval, $\int g_j=\sum_{c\in\mathcal P_j}(|c|-\langle\chi_c,\sigma_L\chi_c\rangle)=\sum_c\sum_\nu\min\{1,\frac{|\nu|}{L+1}\}|\hat\chi_c(\nu)|^2$, and for one arc
($|\hat\chi_c(\nu)|\le\frac1{\pi|\nu|}$) the inner sum is $\le\frac2{\pi^2}\bigl(\frac{1+\log L}{L+1}+\frac1L\bigr)\le\frac{2+\log L}{4L}$. Since $x\mapsto D_jx$ preserves $\mu$,
$\|e\|_1\le\sum_j\|g_j\|_1\le\frac{Kk(2+\log L)}{4L}$; $\|e\|_2^2\le\|e\|_1$ as $|e|\le1$. ∎

**Theorem B4 (rank-$K$ Bohr-type sets).** [proved modulo Bourgain/Talagrand, exactly as [P, Thm 1.9(a)]] Fix $K\in\mathbb N$, $0<\varepsilon<1-p$,
$s=\lfloor(K+p)/\varepsilon\rfloor+1$, $q\in(2,\frac2p)$, $r=\frac q{q-2}$, $\eta\in(0,1)$, $C=C_q(\eta)$ ([P, Thm 1.9(a)]). Let
$L=L_K(n)=\max\{L:(2L+1)^K\le n^{1-p-\varepsilon}\}$,
$$\theta(m)=\min\Bigl\{\frac{c_s(m)}{4\sqrt s},\Bigl(\frac{c_s(m)}{4C^2}\Bigr)^{r/2}\Bigr\},\qquad\kappa_{K,\eta}(m,n)=\frac{4\theta(m)^2L_K(n)}{K(2+\log L_K(n))}\ \asymp_{m,K,\eta}\ \frac{n^{(1-p-\varepsilon)/K}}{\log n}.$$
For $n\ge n_0(\eta)$, on $\mathcal G_n(K,L_K(n),s)\cap\{\Lambda_q(A_n)\le C\}$ — probability $\ge1-\eta-2^Ks!\,n^{K+p-s\varepsilon}$ — the following holds: for every
$m\in(0,1]$, $D\in(\mathbb Z\setminus0)^K$, $k\le\kappa_{K,\eta}(m,n)$ and $k$-grid set $B\subset\mathbb T^K$ with $\mu(B^{(D)})\ge m$,
$$C(B^{(D)},A_n)\le\frac2{c_s(m)}=4\cdot28^{2s-2}m^{-(2s-1)}.$$
*Fixed complexity.* For fixed $K,k,m$ and $s_K=\min\{s:(s+1)(1-p)>K+1\}=\lfloor\frac{K+1}{1-p}\rfloor$: w.h.p.
$C(B^{(D)},A_n)\le2/c_{s_K}(m)$ for all $D$ and all $k$-grid $B$ with $\mu(B^{(D)})\ge m$. ($K=1$ recovers [P, Thm 1.8(b)], $j=2$.)

*Proof.* Fix a realization in the event, $m,D,k,B$ as stated, $E=B^{(D)}$, $f=\sum_{a\in A_n}c_ae_a$. Let $\Psi,e$ be as in Lemma B4.0 with $L=L_K(n)$;
then $\|e\|_2^2\le Kk(2+\log L)/(4L)\le\theta(m)^2$. Since $\operatorname{spec}\Psi\subset P(D;L)$, $\int\Psi|f|^2=\sum_{a,a'}c_a\bar c_{a'}\hat\Psi(a'-a)$ only involves pairs in a
common $(D,L)$-cluster, so $\int\Psi|f|^2=\sum_C\int\Psi|f_C|^2$ over the clusters ($f_C$ = part of $f$ with spectrum in $C$, $\#C\le s$). For each $C$,
by [P, Lemma 2.3] and Cauchy–Schwarz with $\|f_C\|_4^2\le\|f_C\|_\infty\|f_C\|\le\sqrt s\|f_C\|^2$:
$\int\Psi|f_C|^2\ge\int_E|f_C|^2-\|e\|_2\|f_C\|_4^2\ge(c_s(m)-\sqrt s\,\theta(m))\|f_C\|^2\ge\frac34c_s(m)\|f_C\|^2$. Globally, by Hölder and $\Lambda_q(A_n)\le C$,
$|\int e|f|^2|\le C^2\|e\|_r\|f\|^2\le C^2\|e\|_2^{2/r}\|f\|^2\le\frac14c_s(m)\|f\|^2$ ($|e|\le1$, $r>2$). Hence $\int_E|f|^2\ge\frac12c_s(m)\|f\|^2$.
*Fixed complexity:* take $L$ fixed with $Kk(2+\log L)/(4L)\le\theta_{s_K}(m)^2$; $\mathcal G_n(K,L,s_K)$ holds w.h.p. by Lemma B3(ii); the bound
$2/c_{s_K}(m)$ does not depend on $\eta$, so the probability of the (η-independent) conclusion is $\ge1-\eta-o(1)$ for every $\eta$, i.e. $\to1$. ∎

**Corollary B4′ (Question q:main for Bohr-type sets of bounded rank).** [proved modulo Bourgain/Talagrand] For fixed $K,k\in\mathbb N$ let
$\mathcal S_K(k)=\{B^{(D)}:D\in\mathbb Z^K,\ B\ k\text{-grid}\}$ (coordinates with $D_j=0$ reduce $K$: a slice of a $k$-grid set is a $k$-grid set). For every
$\alpha\in(0,1)$ there is $F_{K,k,\alpha}$ such that $Q(\alpha)$ restricted to $\mathcal S_K(k)$ holds; for $\mu(E)$ not too small relative to $n$ the bound is
$2/c_s(\mu(E))$ with $s=s(K,\varepsilon)$ independent of $k$. *Proof.* As [P, Cor. 1.7]: on the event of Theorem B4 (with $\eta<1-\alpha$), if $k\le\kappa_{K,\eta}(m,n)$
use B4; otherwise $N_n\le N^\natural(m):=\max(\{1\}\cup\{N_{n'}:\kappa_{K,\eta}(m,n')<k\})<\infty$ and [P, Lemma 2.3] gives $C\le1/c_{N^\natural(m)}(m)$; take
$F=\min\{c_s/2,c_{N^\natural}\}$ (and the minimum over $K'\le K$). ∎

This answers positively the "concrete test family" left open in [P, §11] (sets $\{x:(D_1x,D_2x)\in B\}$, $B$ a box, $D_1,D_2\le n$), for all
$D\in\mathbb Z^2$ and all unions of up to $\asymp n^{(1-p-\varepsilon)/2}/\log n$ boxes.

**Corollary B5 (what a counterexample must look like).** [proved modulo Bourgain/Talagrand] The proof of Theorem B4 uses only that $\Psi$ takes values in
$[0,1]$ and has spectrum in some $P(D;L_K(n))$. Hence, on the event of Theorem B4, every $E$ with $\mu(E)\ge m$ and $C(E,A_n)>2/c_s(m)$ satisfies
$\|\chi_E-\Psi\|_2>\theta(m)$ for **every** $D\in\mathbb Z^K$ and every measurable $\Psi:\mathbb T\to[0,1]$ with $\operatorname{spec}\Psi\subset P(D;L_K(n))$. Together with
[P, Thm 1.3], a counterexample to Q must consist of sublevel sets of $|f|^2$, $f\in L^2_{A_n}$, that are (for each fixed $K$) $L^2$-far from all
$[0,1]$-valued functions with spectrum in a rank-$K$ GAP of size $\le n^{1-p-\varepsilon}$, and (by B1) they must depend on $A_n$.

## 6. Why splitting methods stop: adaptive pseudorandom sets (B5, second half)

All positive results here and in [P] write $T^A_E$ as a block part over clusters of a set of "large" frequencies (Turán on each block) plus
a remainder bounded in operator norm (Schur test in [P]; Lemma 2.1 in B1; Fejér + $\Lambda(q)$ in B4). If $E$ has no large Fourier coefficients
below $n$, the block part is $\mu(E)I$ and the remainder is $H_A=T^A_E-\mu(E)I$, so **any such proof needs $\|H_A\|<\mu(E)$, while
$\|H_A\|\ge\mu(E)-\lambda(E,A)$** (for $f=\sum c_ae_a$: $\int_E|f|^2=\langle T^A_E\bar c,\bar c\rangle$). The following sets show that this is a real barrier.

**Proposition 6.1 (pseudorandom sublevel sets).** Let $A\subset[n]$, $\#A=N$, let $g_a$ ($a\in A$) be i.i.d. standard complex Gaussians,
$f=\sum_ag_ae_a$, $\lambda_m=\log\frac1{1-m}$ and $E=\{x:|f(x)|^2\le N\lambda_m\}$ (so $\mathbb E\mu(E)=m$, as $|f(x)|^2/N\sim\mathrm{Exp}(1)$ for every $x$).
(a) [proved] $\mathbb E|\hat\chi_E(r)|^2\le m(1-m)/N$ for every $r\ne0$.
(b) [proved] $\mathbb E\int_E|f|^2=N\varphi(m)$, $\varphi(m)=1-(1-m)(1+\lambda_m)=\frac{m^2}2+\frac{m^3}6+O(m^4)$, while $\mathbb E\|f\|^2=N$.
(c) [numerical, `code_B/pseudorandom_sublevel.py`] For $A=A_n$, $p=0.6$, $n\in\{1000,\dots,8000\}$, 3 seeds, $m\in\{\frac14,\frac12\}$ (cell version of $E$ with
$\mu(E)=m$ exactly): $\max_{0<|r|<n}|\hat\chi_E(r)|\in[0.76,1.86]\cdot n^{-1/2}$; $\int_E|f|^2/\|f\|^2=\varphi(m)\pm0.007$; and
$\lambda(E,A_n)\in[0.029,0.035]$ ($m=\frac14$, $\varphi=0.034$), $[0.144,0.153]$ ($m=\frac12$, $\varphi=0.153$): $f$ is essentially the bottom eigenvector.

*Proof.* (a) The law of $(f(x),f(y))$ is circular Gaussian with $\mathbb E f(x)\overline{f(y)}=D_A(x-y)$, $D_A=\sum_{a\in A}e_a$, so
$\kappa(z)=\mathrm{Cov}(\mathbf 1_E(0),\mathbf 1_E(z))$ is well defined and $\mathbb E|\hat\chi_E(r)|^2=\int\kappa(z)e_{-r}(z)\,dz$ for $r\ne0$. By the Hille–Hardy (Kibble)
expansion of the joint density of $(|f(0)|^2,|f(z)|^2)/N$ in Laguerre polynomials, $\kappa(z)=\sum_{k\ge1}|\rho(z)|^{2k}b_k^2$ with $\rho=D_A/N$,
$b_k=\int_0^{\lambda_m}L_k(u)e^{-u}du$, and $\sum_{k\ge1}b_k^2=m(1-m)$. Hence $0\le\kappa\le m(1-m)|\rho|^2$ and
$\mathbb E|\hat\chi_E(r)|^2\le\int\kappa\le m(1-m)\int|D_A|^2/N^2=m(1-m)/N$. (b) $\mathbb E\int_E|f|^2=N\int_0^{\lambda_m}ue^{-u}du$. ∎

*Consequence* [heuristic, supported by (a)–(c)]. For these sets every fixed threshold $\tau$ (numerically every $\tau\ge2n^{-1/2}$) gives
$S_\tau(E)=\emptyset$, and $\langle H_{A}\bar g,\bar g\rangle/\|g\|^2\approx\varphi(m)-m\approx-(m-\frac{m^2}2)$: the "pseudorandom remainder" is as large as the
main term. These $E$ are sublevel sets of $|f|^2$ with $f\in L^2_{A_n}$ (the class to which [P, Thm 1.3] reduces Q), have $\asymp n$ arcs (beyond every
arc-count range), depend on $A_n$ (so B1 does not apply), and are far from GAP-spectrum functions (so B4 does not apply). Their constants are harmless,
$C(E,A_n)\approx1/\varphi(m)\approx2/m^2$, but certifying even this requires a *one-sided* lower bound $H_A\ge-(\mu(E)-F)$ for adaptive $H_A$,
which no operator-norm estimate provides. This is, in my view, the core of what remains open (see §8).

## 7. B6: numerics (all exact for the explicit sets used; `code_B/`, ≤ 2 threads, `nice -n 10`, `timeout 600`)

(a) `b1_nonadaptive.py` → `b1_nonadaptive.txt` [numerical]. Sets independent of $A_n$, $p\in\{0.6,0.75\}$, $n\le8000$ (resp. $4000$), 4 seeds,
$m\in\{\frac14,\frac12\}$. Random cell sets at scale $1/(4n)$ ($\asymp n$ arcs): $\lambda$ increases with $n$ (e.g. $p=0.6$, $m=\frac14$: $0.15\to0.18$; $p=0.75$:
$0.09\to0.12$), i.e. $C(E,A_n)\approx1/(c\,m)$ with $c\approx0.7$ ($p=0.6$), $0.5$ ($p=0.75$). Unions of $n/8$ random arcs: $\lambda$ increasing
($p=0.6$, $m=\frac14$: $0.05\to0.11$). Random rank-2 Bohr sets ($p=0.6$, $m=\frac14$): $0.05$–$0.15$. In most rows the arc $[0,m)$ is the smallest;
a periodized arc with a random small modulus is sometimes smaller, by a factor up to $9$ (its residue classes contain short progressions). Consistent
with B1 and its sharpness remark (for non-adaptive sets the arc is extremal up to factors depending only on $p$).

(b) `bohr2_adaptive.py` → `bohr2_adaptive.txt` [numerical]. The paper's open test family, adapted to $A_n$ ($p=0.6$): boxes
$\{\|D_1x\|\le h_1,\|D_2x\|\le h_2\}$ with $\mu=m$ exactly, $(D_1,D_2)$ among the progression-rich moduli and the parallelogram-rich pairs of $A_n$.
11 runs ($n\in\{1000,2000,4000,8000\}$, $m\in\{\frac14,\frac12\}$, 90 boxes each): the smallest box value is $1.8$–$2.6$ times the smallest
periodized-arc value $\min_D\lambda([-\frac m2,\frac m2]^{(D)},A_n)$ (e.g. $m=\frac12$: boxes $1.7$–$2.3\cdot10^{-2}$ vs. arcs $0.7$–$1.1\cdot10^{-2}$; one run
$6.0\cdot10^{-3}$ vs. $2.3\cdot10^{-3}$), with no downward trend in $n$; the ratio is $1$ only when the box degenerates into a periodized arc
($D_2=2D_1$, $h_1=h_2=\frac14$). The minimizing pairs always contain the progression-rich modulus; the largest $(D,L)$-clusters have $4$–$9$ points
($L=1,2$), as Lemma B3 predicts. Consistent with B4: rank-2 structure adapted to $A_n$ creates no new obstruction beyond progressions.

(c) `pseudorandom_sublevel.py` → `pseudorandom_sublevel.txt`: see Proposition 6.1(c).

(A first run of (c) used $g$ instead of $\bar g$ in the quadratic form, i.e. evaluated $\int_E|\tilde f|^2$ for the wrong polynomial; corrected. A first run
of (b) allowed aspect ratios for which $\mu=m$ is unreachable; such boxes are now skipped. Only the corrected outputs are kept.)

## 8. What remains open; suggestions

1. **General adaptive sets with $\gg n^{2(1-p)}$ arcs.** Nothing here handles them. B1 shows that the difficulty is entirely adaptivity; B4/B5 show
   that a counterexample must avoid all bounded-rank GAP structure; §6 shows that pseudorandom adaptive sets defeat every near/far splitting.
2. **Possible routes, and why the obvious one fails.** The sets that matter are sublevel sets of $|f|^2$ with $f$ having $N$ frequencies in $[n]$
   ([P, Thm 1.3]): a family with about $2N$ real parameters, metric entropy $\exp(O(N\log n))$ at polynomial scales. A union bound over it would need
   failure probabilities $\exp(-CN\log n)$ for each fixed set, but for every $F$ independent of $n$ a fixed set fails with only polynomially small
   probability (an arc of length $m$ fails as soon as $A_n$ has $s(F,m)$ points in a window of length $O(1/m)$, probability $\asymp n^{1-s(1-p)}$). So any
   argument must exploit that the failures of different sets are caused by the same few local configurations of $A_n$ (as B3/B4 do for GAP structure),
   not treat them as separate events. Concretely: (i) a one-sided (positivity-preserving) estimate for $\lambda_{\min}(\mu(E)I+H_A)$ for sublevel sets,
   e.g. via $T^A_E+T^A_{E^c}=I$ and an upper bound for $\lambda_{\max}(T^A_{E^c})$; (ii) extend B4 from rank-$K$ GAPs to Bohr sets of rank $K\to\infty$ slowly
   (needs $F$ independent of $K$, which the Turán constant $c_s$, $s\sim K/\varepsilon$, forbids); (iii) a stability version of Lemma 2.1 for sets $E$ that
   depend on $A_n$ only through a bounded number of "queries".
3. **Negative direction.** No candidate found; all numerics (here and in `code_A/`) are consistent with a positive answer with $F(m)$ of the order of the
   periodized-arc values.

---

## Claims ledger

| ID | Statement (short) | Status | Where |
|---|---|---|---|
| L2.1 | Random principal submatrix bound (decoupling + rectangular matrix Bernstein) | [proved] | §2 |
| L2.2 | $S$-clusters of $A_n$ have $\le s$ points except with prob. $\le Ns!(\#S\delta)^s$ | [proved] | §2 |
| B1 | Fixed $E$ (any measurable set, $\mu(E)\ge m$, independent of $A_n$): $\mathbb P[C(E,A_n)\ge2/c_s(m)]\le s!(256L_n^3/c_s^2)^sn^{p-s(1-p)}+n^{-B}+e^{-N/4}$, $s(1-p)>p$ | [proved] | §3 |
| B1-sharp | With $s=s_1$, exponent $2s_1-1$ optimal (arc) when $1/(1-p)\notin\mathbb Z$ | [proved] (with [P, Thm 1.4]) | §3 |
| B2 | Uniform over any deterministic family of $\le n^{A_0}$ sets, if $s(1-p)-p>A_0$ | [proved] | §4 |
| B2′ | Q (every confidence level) for Boolean combinations of $\le k_0$ periodized arcs with moduli $\le n^{C_0}$ and boundedly many fixed sets | [proved] | §4 |
| B3 | GAP clusters bounded uniformly over all $D\in\mathbb Z^K$ (lattice-point count) | [proved] | §5 |
| B4.0 | Fejér approximation of pulled-back grid sets, $\|e\|_1\le Kk(2+\log L)/(4L)$, spectrum in $P(D;L)$ | [proved] | §5 |
| B4 | $C(B^{(D)},A_n)\le2/c_s(m)$ for all $D\in(\mathbb Z\setminus0)^K$, $k$-grid $B$, $k\lesssim n^{(1-p-\varepsilon)/K}/\log n$, at confidence $1-\eta$; fixed $k$: w.h.p. with $s=\lfloor\frac{K+1}{1-p}\rfloor$ | [proved modulo Bourgain/Talagrand, as in [P]] | §5 |
| B4′ | Q (every confidence level $<1$) restricted to $\mathcal S_K(k)$; includes the paper's open test family (rank-2 boxes) | [proved modulo Bourgain/Talagrand] | §5 |
| B5 | Counterexamples must be $\theta(m)$-far in $L^2$ from $[0,1]$-valued functions with rank-$K$ GAP spectrum, and must depend on $A_n$ | [proved modulo Bourgain/Talagrand] | §5 |
| P6.1(a,b) | Pseudorandom sublevel sets: $\mathbb E|\hat\chi_E(r)|^2\le m(1-m)/N$; $\mathbb E\int_E|f|^2=N\varphi(m)$ | [proved] | §6 |
| P6.1(c) / §6 consequence | No large spectrum, remainder $\approx-(m-m^2/2)$, $\lambda\approx\varphi(m)$: splitting methods cannot reach them | [numerical] / [heuristic] | §6 |
| B6 | Numerics (a)–(c) | [numerical] | §7 |
| — | General $E$ (Q itself), polylog-in-$n$ uniform bound, negative answer | [failed] / open | §8 |

**Openness:** re-checked 2026-12-09, nothing new after 2026-12-06; Question q:main remains open. The new positive classes (B1: every fixed set, uniformly;
B2/B2′; B4/B4′: bounded-rank Bohr-type sets incl. the paper's open test family) are, as far as we can tell, not in the literature.
