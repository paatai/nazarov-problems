# Blind reconstruction — random-sparse-zygmund (level 1)

Role: blind reconstructor, **level 1** (only the hypotheses and the claimed conclusions R1–R5 were given; no lemma statements).
Sources read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; `problems/N233-*/problem.tex`; `paper/zygmund-union/main.tex`
(cited as [ZU]; its results are used only after checking hypotheses).
Not read: `constructor_A.md`, `code_A/`, `NOTE.md` §§4–6, any audit file. Hence the "compare with the written proof" step of the
protocol is **not** done here; it is left to the coordinator (my reconstruction is self-contained).

Status: FINAL. R1–R4 VALID; R5(ii) VALID; R5(i) VALID in fixed-confidence form, INCONCLUSIVE as "probability $\to1$ with a
threshold depending on $p$ only". Numerics (evidence only) in §7; verdict table in §8; notes for the coordinator in §9.

## 0. Notation and tools

- $\mathbb T=\mathbb R/\mathbb Z$, $\mu$ Lebesgue, $e_r(x)=e^{2\pi i r x}$, $\hat\chi_E(r)=\int_E e_{-r}\,d\mu$.
  $T_E=P_\Lambda\chi_E|_{L^2_\Lambda}$ has matrix $(\hat\chi_E(\lambda'-\lambda))_{\lambda,\lambda'\in\Lambda}$; $C(E,\Lambda)=1/\min\sigma(T_E)$;
  $C(E,\Lambda)\ge 1/\mu(E)\ge1$ (take $f=e_\lambda$); $C$ is nonincreasing in $E$, nondecreasing in $\Lambda$; $C(E+t,\Lambda)=C(E,\Lambda)$.
- $N=\lfloor n^p\rfloor$, $q=q_n=N/n$, so $\tfrac12 n^{p-1}\le q\le n^{p-1}$ for large $n$. For a fixed $S\subset[n]$ with $\#S=s$:
  $\mathbb P(S\subset A_n)=(N)_s/(n)_s=\prod_{i<s}\frac{N-i}{n-i}\le q^s$, and $\ge((N-s)/n)^s\ge (q/2)^s$ once $N\ge 2s$.
  For disjoint $S,S'$ of sizes $s,s'$: $\mathbb P(S\cup S'\subset A_n)\le \mathbb P(S\subset A_n)\mathbb P(S'\subset A_n)$
  (because $(N-x)/(n-x)$ is decreasing in $x$ for $N<n$).
- $\mathcal A_k$ = unions of at most $k$ closed arcs. For $F\in\mathcal A_k$ and $r\neq0$: $|\hat\chi_F(r)|\le k/(\pi|r|)$
  (each arc contributes $|e_{-r}(b)-e_{-r}(a)|/(2\pi|r|)\le 1/(\pi|r|)$; overlapping arcs can be merged).
- **Turán–Nazarov** [ZU, Lemma 2.4], from [N93, Thm 1.4]: for distinct $\nu_1,\dots,\nu_J\in\mathbb Z$, any measurable $E$ with
  $\mu(E)=m$, $\int_E|\sum_j a_je_{\nu_j}|^2\ge c_J(m)\sum_j|a_j|^2$ with $c_1=m$, $c_2=\beta(m)=m-\sin(\pi m)/\pi$,
  $c_J(m)=\frac m2(\frac m{28})^{2J-2}$ ($J\ge3$); $c_J(m)$ is nonincreasing in $J$. Note $\frac m2(\frac m{28})^{2J-2}\le c_J(m)$ for
  **all** $J\ge1$ (for $J=2$: $\beta(m)\ge\pi^2m^3/12\ge m^3/1568$). Hence for every $J\le s$:
  $$1/c_J(m)\le 1/c_s^\sharp(m),\qquad c_s^\sharp(m):=\tfrac m2(\tfrac m{28})^{2s-2},\qquad 2/c^\sharp_s(m)=4\cdot 28^{2s-2}m^{-(2s-1)}.$$
- **Schur test**: for a Hermitian matrix $Q$, $\|Q\|\le\sup_\lambda\sum_{\lambda'}|Q_{\lambda\lambda'}|$.
- **Periodization** [ZU, Step 0 of the proof of Thm 1.5 and Lemma 2.1(c)] (checked; it holds for any $\Lambda\subset\mathbb Z$):
  if $E=\{x:Dx\in F\}$, $D\in\mathbb N$, then $C(E,\Lambda)=\max_{0\le\rho<D}C(F,\Lambda'_\rho)$ with
  $\Lambda'_\rho=\{(\lambda-\rho)/D:\lambda\in\Lambda,\ \lambda\equiv\rho\ (D)\}$ (empty classes omitted), and $\mu(E)=\mu(F)$.
  (Reason: $\hat\chi_E$ is supported on $D\mathbb Z$, so the residue classes are orthogonal for $\chi_E\,d\mu$; and
  $f=e_\rho\,g(D\cdot)$ with $g\in L^2_{\Lambda'_\rho}$ has $\|f\|=\|g\|$, $\int_E|f|^2=\int_F|g|^2$.)
  A window of $W$ consecutive integers in $\Lambda'_\rho$-coordinates is an arithmetic progression (AP) of length $W$ and
  difference $D$ in the original coordinates.

## 1. Deterministic core lemma (used in R3, R4, R5)

**Lemma C (clusters + Schur).** Let $\Lambda'\subset\mathbb Z$ be finite, $G\in\mathbb N$, and call *clusters* the maximal runs of
$\Lambda'$ (in increasing order) whose consecutive gaps are $<G$. Suppose every cluster has at most $s$ elements, and that for every
$\lambda\in\Lambda'$
$$\Sigma(\lambda):=\sum_{\lambda'\in\Lambda',\ |\lambda'-\lambda|\ge G}\frac1{|\lambda'-\lambda|}\le \sigma .$$
Then for every $F\in\mathcal A_k$ with $\mu(F)=m$: $\ \min\sigma(T_F|_{L^2_{\Lambda'}})\ge c^\sharp_s(m)-k\sigma/\pi$. In particular, if
$k\sigma/\pi\le c^\sharp_s(m)/2$, then $C(F,\Lambda')\le 2/c^\sharp_s(m)=4\cdot28^{2s-2}m^{-(2s-1)}$.

*Proof.* Write $T_F=Y+Q$, $Y$ the block-diagonal part w.r.t. $L^2_{\Lambda'}=\bigoplus_\alpha L^2_{C_\alpha}$ (clusters $C_\alpha$), $Q=T_F-Y$.
For $g=\sum_\alpha g_\alpha$: $\langle Yg,g\rangle=\sum_\alpha\int_F|g_\alpha|^2\ge\sum_\alpha c_{\#C_\alpha}(m)\|g_\alpha\|^2\ge c^\sharp_s(m)\|g\|^2$
(Turán–Nazarov; $\#C_\alpha\le s$). Two elements of different clusters are at distance $\ge G$ (all gaps between them include a gap
$\ge G$). So $Q_{\lambda\lambda'}=\hat\chi_F(\lambda'-\lambda)$ if $\lambda,\lambda'$ lie in different clusters and $0$ otherwise, and by
the Schur test and $|\hat\chi_F(r)|\le k/(\pi|r|)$: $\|Q\|\le\sup_\lambda (k/\pi)\Sigma(\lambda)\le k\sigma/\pi$. Then
$\langle T_Fg,g\rangle\ge(c_s^\sharp(m)-k\sigma/\pi)\|g\|^2$. $\square$

**Lemma W (window ⇒ clusters).** If every window of $W$ consecutive integers contains at most $s$ elements of $\Lambda'$, and
$G\in\mathbb N$ satisfies $s(G-1)\le W-1$, then every cluster at scale $G$ has at most $s$ elements.
*Proof.* Consecutive gaps inside a cluster are integers $\le G-1$, so $s+1$ consecutive elements of one cluster span at most
$s(G-1)\le W-1$, i.e. lie in one window of $W$ consecutive integers; contradiction. $\square$
(In R3 we take $G=\lfloor (W-1)/s\rfloor+1$; then $s(G-1)\le W-1$ and $G>(W-1)/s\ge W/(s+1)$ once $W\ge s+1$.)

## 2. R1 — extremal sets are unions of at most $n-1$ arcs

**Claim.** Finite $\Lambda\subset[1,n]$, $m\in(0,1)$: $\sup\{C(E,\Lambda):\mu(E)\ge m\}$ is attained by some $E\in\mathcal A_{n-1}$ with
$\mu(E)=m$; hence Nazarov's question is equivalent to its restriction to $E\in\mathcal A_{n-1}$.

*Proof.* (This is the last statement of [ZU, Thm 1.7], whose proof does not use $\Lambda\in\mathcal U_R$; I re-derived it.)
Let $0\ne f\in L^2_\Lambda$, $u=|f|^2=\sum_{|r|\le n-1}b_re_r$ (differences of elements of $[1,n]$). Put
$\Psi(f)=\inf\{\int_Eu:\mu(E)\ge m\}$.
(i) If $u$ is constant, every arc of length $m$ attains $\Psi(f)$.
(ii) Otherwise, for each $c$, $z^{n-1}(u-c)$ ($z=e^{2\pi ix}$) is a nonzero polynomial of degree $\le 2n-2$, so $u-c$ has at most $2n-2$
zeros on $\mathbb T$; level sets are finite, so $c\mapsto\mu\{u\le c\}$ is continuous, and some $c\ge0$ has $\mu(U)=m$, $U=\{u\le c\}$.
Bathtub: for $\mu(E)\ge m$, $\int_Eu-\int_Uu=\int_{E\setminus U}u-\int_{U\setminus E}u\ge c(\mu(E)-\mu(U))\ge0$. $U$ is closed, $\ne\mathbb T$;
each non-degenerate component is a closed arc whose two endpoints are distinct zeros of $u-c$ (boundary points), and distinct
components have distinct endpoints; so there are at most $(2n-2)/2=n-1$ of them; the degenerate components are finitely many points.
Removing them gives $E_f\in\mathcal A_{n-1}$, $\mu(E_f)=m$, $\int_{E_f}u=\Psi(f)$.
(iii) $|\Psi(f)-\Psi(g)|\le\||f|^2-|g|^2\|_1\le\|f-g\|(\|f\|+\|g\|)$; $\Psi>0$ on the unit sphere (a nonzero trigonometric polynomial has
finitely many zeros). The unit sphere of $L^2_\Lambda$ is compact, so a minimizer $f_*$ exists and
$$\sup_{\mu(E)\ge m}C(E,\Lambda)=\sup_{\|f\|=1}\frac1{\Psi(f)}=\frac1{\Psi(f_*)}=\frac1{\int_{E_{f_*}}|f_*|^2}\le C(E_{f_*},\Lambda).$$
*Equivalence.* For any $F$ (WLOG $F\le1$, since $C\ge1$): on the event $\{\forall E\in\mathcal A_{n-1}:C(E,A_n)\le1/F(\mu(E))\}$, any
measurable $E$ with $\mu(E)=m\in(0,1)$ has $C(E,A_n)\le C(E_{f_*},A_n)\le1/F(m)$ (with $\Lambda=A_n\subset[1,n]$), and $\mu(E)=1$ gives
$C=1$. The converse inclusion of events is trivial. So the two events coincide for every $n$ and every $F$: the same $F$ works.
(Edge: the number of arcs is in fact $\le\max\Lambda-\min\Lambda$.) **R1: VALID.**

## 3. R2 — progressions in $A_n$ and the forced decay of $F$

**(a)** Fix $\ell\ge2$. Let $\mathcal P$ be the set of $\ell$-term APs $\{a+jd:0\le j<\ell\}\subset[n]$, $d\ge1$. Then
$\#\mathcal P\le n^2$ and, for $n\ge4\ell$, $\#\mathcal P\ge\frac n2\lfloor\frac{n-1}{2(\ell-1)}\rfloor\ge\frac{n^2}{8(\ell-1)}$.
Let $X=\sum_{P\in\mathcal P}1[P\subset A_n]$. Then $\mathbb EX\ge\#\mathcal P(q/2)^\ell\ge n^2q^\ell/(8(\ell-1)2^\ell)$.
Covariances: disjoint pairs $\le0$ (§0). Pairs with $|P\cap P'|=j\ge1$: covariance $\le q^{2\ell-j}$. Their number: $j=1$:
$\le n^2\cdot\ell\cdot\ell\cdot n$ (choose $P$, the common point, its position in $P'$, the difference of $P'$); $j\ge2$:
$\le n^2\ell^4$ (two common points and their positions in $P'$ determine $P'$). With $q\le1$:
$$\operatorname{Var}X\le \ell^2n^3q^{2\ell-1}+\ell^5n^2q^\ell,\qquad
\mathbb P(X=0)\le\frac{\operatorname{Var}X}{(\mathbb EX)^2}\le C_\ell\Bigl(\frac1{nq}+\frac1{n^2q^\ell}\Bigr).$$
$nq=N\to\infty$ and $n^2q^\ell\ge2^{-\ell}n^{2-\ell(1-p)}\to\infty$ iff $\ell(1-p)<2$. Consecutive integers: $Y=\sum_a1[\{a,\dots,a+\ell-1\}\subset A_n]$,
$\mathbb EY\ge(n-\ell+1)(q/2)^\ell$, overlapping pairs: each $P$ meets $\le2\ell-1$ others (including itself), so
$\operatorname{Var}Y\le(2\ell-1)nq^\ell$ and $\mathbb P(Y=0)\le C_\ell/(nq^\ell)\to0$ iff $\ell(1-p)<1$. Converse (first moment, used in R4):
$\mathbb P(\exists\ (\ell)\text{-AP})\le n^2q^\ell\to0$ if $\ell(1-p)>2$; $\mathbb P(\exists\ \ell\text{ consecutive})\le nq^\ell\to0$ if $\ell(1-p)>1$.

**(b)** Polynomial: $P_\ell=(e_1-1)^{\ell-1}=\sum_{j=0}^{\ell-1}\binom{\ell-1}j(-1)^{\ell-1-j}e_j$, $\|P_\ell\|^2=\binom{2\ell-2}{\ell-1}$,
$|P_\ell(x)|=|2\sin\pi x|^{\ell-1}\le(2\pi|x|)^{\ell-1}$ on $I_m=[-m/2,m/2]$, so $\int_{I_m}|P_\ell|^2\le\pi^{2\ell-2}m^{2\ell-1}/(2\ell-1)$ and
$$C(I_m,\{0,\dots,\ell-1\})\ge\gamma_\ell^{-1}m^{-(2\ell-1)},\qquad\gamma_\ell:=\frac{\pi^{2\ell-2}}{(2\ell-1)\binom{2\ell-2}{\ell-1}}.$$
If $A\supset a+d\{0,\dots,\ell-1\}$, then $f=e_aP_\ell(d\,\cdot)\in L^2_A$ and $E=\{x:dx\in I_m\}$ (a periodized arc, $\mu(E)=m$) give
$C(E,A)\ge\gamma_\ell^{-1}m^{-(2\ell-1)}$ (for $d=1$: an arc).
$\ell_2=\lceil2/(1-p)\rceil-1$ is the largest integer with $\ell_2(1-p)<2$; $p>\frac12\Rightarrow2/(1-p)>4\Rightarrow\ell_2\ge4$.
If $F$ is admissible ($\mathbb P(G_n)\ge0.99$ for $n\ge n_0$, $G_n$ the good event), pick $n\ge n_0$ with $\mathbb P(H_n)>0.01$,
$H_n=\{A_n\supset\ell_2\text{-AP}\}$ (possible by (a)); on $G_n\cap H_n\neq\emptyset$: $1/F(m)\ge\gamma_{\ell_2}^{-1}m^{-(2\ell_2-1)}$ for all $m$.
So $F(m)\le\gamma_{\ell_2}m^{2\ell_2-1}$ for **all** $m\in(0,1]$, $\gamma=\gamma_{\ell_2}$ depends only on $p$. **R2: VALID.**

## 4. R3 — periodized $k$-arc sets with $k$ up to $n^{1-p-\varepsilon}/\log n$

Fix $0<\varepsilon<1-p$, $W=W_n=\lfloor n^{1-p-\varepsilon}\rfloor$, $s=\lfloor(1+p)/\varepsilon\rfloor+1$ (so $s\ge4$ and $s\varepsilon>1+p$).

**Event.** $\Omega_n$: every AP $\{a+jD:0\le j<W\}$ ($a\in\mathbb Z$, $D\ge1$) contains at most $s$ elements of $A_n$.
If it fails, there are $s+1$ elements $x_0<\dots<x_s$ of $A_n$ with $x_i\in\{x_0+jD:1\le j\le W-1\}$, $1\le D\le n-1$. Union bound:
$$\mathbb P(\Omega_n^c)\le (n-1)\,n\binom{W-1}{s}q^{s+1}\le n^2W^sq^{s+1}\le n^{2+s(1-p-\varepsilon)-(s+1)(1-p)}=n^{1+p-s\varepsilon}\to0 .$$
**On $\Omega_n$ (deterministic).** Fix $D\ge1$, $\rho$, and $\Lambda'=\Lambda'_\rho\subset[0,n)$. Every window of $W$ consecutive integers
contains $\le s$ elements of $\Lambda'$ (it is an AP of difference $D$ in $[n]$-coordinates). Take $G=\lfloor(W-1)/s\rfloor+1$;
by Lemma W clusters have $\le s$ elements. For $\lambda\in\Lambda'$, the points $\lambda'>\lambda$ with $\lambda'-\lambda\ge G$ lie in
the windows $[\lambda+G+iW,\lambda+G+(i+1)W)$, $0\le i<\lceil n/W\rceil$, each with $\le s$ points at distance $\ge G+iW$; so
$$\Sigma(\lambda)\le 2s\Bigl(\frac1G+\sum_{i=1}^{\lceil n/W\rceil-1}\frac1{iW}\Bigr)\le 2s\Bigl(\frac{s+1}W+\frac{1+\log(2n)}W\Bigr)
=\frac{2s}{W}\bigl(s+2+\log(2n)\bigr)=:\sigma_n$$
(using $1/G\le(s+1)/W$ and $\sum_{i\le J}1/i\le1+\log J$, $J\le 2n$). Lemma C: if $k\le\kappa(m,n):=\dfrac{\pi\,c^\sharp_s(m)\,W}{4s(s+2+\log 2n)}$, then $k\sigma_n/\pi\le c^\sharp_s(m)/2$
and $C(F,\Lambda'_\rho)\le 2/c^\sharp_s(m)$ for every $F\in\mathcal A_k$, $\mu(F)=m$. By periodization,
$$C(\{Dx\in F\},A_n)\le 4\cdot28^{2s-2}m^{-(2s-1)}\qquad\text{for all }m\in(0,1),\ D\ge1,\ k\le\kappa(m,n),\ F\in\mathcal A_k,\ \mu(F)=m,$$
on the single event $\Omega_n$ (independent of $m,k,D,F$). And $\kappa(m,n)\ge c(m,p,\varepsilon)\,n^{1-p-\varepsilon}/\log n$ for $n\ge3$,
with $c(m,p,\varepsilon)=\pi c^\sharp_s(m)/(8s(s+4))$ say. This is exactly the claimed form, with $s=s(p,\varepsilon)$.

**Consequence (fixed $k$).** Let $n_0$ be such that $\mathbb P(\Omega_n)\ge0.99$ for $n\ge n_0$. Put
$F_k(m)=\min\bigl\{c^\sharp_s(m)/2,\ \min\{c_{N_n}(m):n\ge n_0,\ \kappa(m,n)<k\}\bigr\}$. Since $\kappa(m,n)\to\infty$ ($W/\log n\to\infty$), the
inner set of $n$ is finite, so $F_k(m)>0$. On $\Omega_n$, a periodized $k$-arc set $E$ with $\mu(E)=m$ satisfies
$C(E,A_n)\le2/c_s^\sharp(m)$ if $k\le\kappa(m,n)$, and otherwise $C(E,A_n)\le1/c_{N_n}(m)$ (Turán–Nazarov with $N_n$ frequencies, valid for
every measurable set); in both cases $\le1/F_k(m)$ ($m=1$ trivial). So Q restricted to periodized $k$-arc sets has a positive answer
(even with probability $\to1$). Small $m$ relative to $n$ is exactly where the $n$-dependent Turán bound is needed; it is harmless because
for fixed $m$ only finitely many $n$ are involved. **R3: VALID** (including the explicit constant $4\cdot28^{2s-2}m^{-(2s-1)}$).

## 5. R4 — exact exponents for arcs and periodized arcs (fixed $m$)

Let $\ell_j=\lceil j/(1-p)\rceil-1$ (largest integer with $\ell_j(1-p)<j$) and $s_j=\lfloor j/(1-p)\rfloor$ (largest with
$s_j(1-p)\le j$); $s_j=\ell_j$ iff $j/(1-p)\notin\mathbb Z$, and always $(s_j+1)(1-p)>j$. Fix $m\in(0,1)$ and $k\ge1$.

**Lower bounds** (w.h.p., for every $m$ simultaneously): by R2(a), $A_n$ contains $\ell_1$ consecutive integers and an $\ell_2$-AP;
by R2(b), $\sup_{\text{arcs}}C\ge\gamma_{\ell_1}^{-1}m^{-(2\ell_1-1)}$ and $\sup_{\text{periodized arcs}}C\ge\gamma_{\ell_2}^{-1}m^{-(2\ell_2-1)}$.

**Upper bounds.** Let $W=\lfloor n^{(1-p)/2}\rfloor$, $s_0=\lfloor2(1+p)/(1-p)\rfloor+1$, $G\in\mathbb N$ (chosen below, depending on $m,k,p$). Events:
1. (near field) every AP of length $W$ (any difference) has $\le s_0$ points of $A_n$: failure prob. $\le n^2W^{s_0}q^{s_0+1}\le n^{1+p-s_0(1-p)/2}\to0$.
2. (far field) every AP $\{a+iD\}_{i<L}$, $1\le D<n$, $1\le L\le n$, has $\le t_L:=\lceil\max(2eLq,4\log_2n)\rceil$ points: for a fixed
   one, $\mathbb P(\ge t)\le\binom Lt q^t\le(eLq/t)^t\le2^{-t}\le n^{-4}$; there are $\le n^3$ of them: failure $\le1/n$.
3. (clusters) arcs: no $s_1+1$ points of $A_n$ in $s_1G$ consecutive integers, failure $\le n(s_1G)^{s_1}q^{s_1+1}\to0$ as
   $(s_1+1)(1-p)>1$; periodized: no $s_2+1$ points in an AP of length $s_2G$, failure $\le n^2(s_2G)^{s_2}q^{s_2+1}\to0$ as $(s_2+1)(1-p)>2$.

On these events, for $\Lambda'=A_n$ (arcs, $j=1$) or $\Lambda'=\Lambda'_\rho$ for any $D,\rho$ (periodized, $j=2$): clusters at scale $G$ have
$\le s_j$ points (Lemma W with window $s_jG$), and for every $\lambda$:
$\Sigma(\lambda)\le \frac{2s_0}{G}+\sum_{i=0}^{\lceil\log_2 n\rceil}\frac{2(t_{2^iW}+1)}{2^iW}\le\frac{2s_0}{G}+\delta_n$,
$\delta_n:=4eq(\log_2n+2)+\frac{4(4\log_2n+3)}{W}\to0$ (points at distance in $[G,W)$: $\le s_0$ per side; in $[2^iW,2^{i+1}W)$: $\le t_{2^iW}$ per side).
Choose $G=\lceil 8s_0k/(\pi c^\sharp_{s_j}(m))\rceil$ and $n$ so large that $k\delta_n/\pi\le c^\sharp_{s_j}(m)/4$. Lemma C gives
$C(F,\Lambda')\le2/c^\sharp_{s_j}(m)$ for every $F\in\mathcal A_k$ with $\mu(F)=m$, hence (periodization) w.h.p.
$$\sup_{E\in\mathcal A_k,\ \mu(E)=m}C(E,A_n)\le 4\cdot28^{2s_1-2}m^{-(2s_1-1)},\qquad
\sup_{D,\ F\in\mathcal A_k,\ \mu(F)=m}C(\{Dx\in F\},A_n)\le 4\cdot28^{2s_2-2}m^{-(2s_2-1)} .$$
With $k=1$ and $j/(1-p)\notin\mathbb Z$ ($s_j=\ell_j$) this gives $\asymp_p m^{-(2\ell_j-1)}$, the implied constants
($\gamma_{\ell_j}^{-1}$ and $4\cdot28^{2\ell_j-2}$) depending only on $p$, for every fixed $m\in(0,1)$ ("small" is not needed).
If $j/(1-p)\in\mathbb Z$, then $\mathbb E\#\{(\ell_j+1)\text{-configurations}\}\asymp1$ and the w.h.p. statement with exponent $\ell_j$ is not
expected (the bad configuration appears with probability bounded away from $0$), so the restriction in R4 is appropriate.
Remark: by rotation invariance all arcs of length $m$ give the same constant, so "sup over arcs" is $C(I_m,A_n)$.
**R4: VALID.** (Bonus: the same exponents hold for unions of a fixed number $k$ of arcs, resp. their periodizations.)

## 6. R5 (optional) — sets of almost full measure; fixed sets

**Bourgain's theorem, as used** (statement taken from NOTE §3 / problem.tex: [B89, Thm 1], expectation form [Talagrand 1995, Thm 1.1]):
$(\varphi_i)_{i\le n}$ orthonormal with $\|\varphi_i\|_\infty\le1$ (here $e_1,\dots,e_n$), $q>2$, $\xi_i$ i.i.d. selectors with
$\mathbb E\xi_i=\delta=n^{2/q-1}$, $S=\{i:\xi_i=1\}$: $\ \mathbb E\,\Lambda_q(S)\le K(q)$, where
$\Lambda_q(S)=\sup\{\|f\|_q:f\in L^2_S,\|f\|_2\le1\}$ (the $L^{q,1}$ version dominates this one).

**(i) Large sets.** Fix $q\in(2,2/p)$ (e.g. $q=1+1/p$). Coupling: given $\#S=t\ge N$, let $A$ be a uniform $N$-subset of $S$; if $t<N$, an
independent uniform $N$-subset of $[n]$. Then $A\overset d=A_n$, $A\subset S$ on $\{\#S\ge N\}$, and $\mathbb P(\#S<N)\to0$ (Chernoff;
$\mathbb E\#S=n^{2/q}\gg n^p$). $\Lambda_q$ is monotone in the set, so $\mathbb P(\Lambda_q(A_n)>M)\le K(q)/M+o(1)$. On
$\{\Lambda_q(A_n)\le M\}$, Hölder gives $\int_{\mathbb T\setminus E}|f|^2\le M^2\mu(\mathbb T\setminus E)^{1-2/q}\|f\|^2\le\frac12\|f\|^2$ when
$\mu(\mathbb T\setminus E)\le c:=(2M^2)^{-q/(q-2)}$, i.e. $C(E,A_n)\le2$. With $M=K(q)/\eta$: **for every $\eta>0$, with probability
$\ge1-\eta-o(1)$, $C(E,A_n)\le2$ whenever $\mu(\mathbb T\setminus E)\le c(p,\eta)$.** This is what Q needs (confidence $0.99$).
The literal reading "probability $\to1$ with a threshold depending on $p$ only" needs a tail bound for $\Lambda_q(S)$ beyond a moment
bound. I checked the form in which Bourgain's theorem is actually proved (an expository 2025 article, arXiv:2504.18533, §3.4,
(3.16) and Theorem 3.9): the key estimate is $\mathbb E\,K(S_\omega)^q\le C(q)$ (real-valued systems; complex exponentials via real and
imaginary parts), and the probability statement is obtained by Chebyshev, $\mathbb P(K\le1/\varepsilon)\ge1-2C(q)\varepsilon^q$; "generic"
in [B89] means exactly this. So the published theorem gives fixed confidence only ($\mathbb P(\Lambda_q(A_n)>M)\le C'(q)M^{-q}+o(1)$).
An intersection trick ($A_n\subset S_1\cap\dots\cap S_J$, independent selector sets) improves the tail to $(C'M^{-q})^J$, but only
for $J\le J(q,p)$ bounded, so it does not give probability $\to1$ at a fixed threshold either.
**R5(i): VALID in the fixed-confidence form; INCONCLUSIVE in the "$\to1$, threshold $c(p)$" form.**

**(ii) Fixed sets / $L^1$-compact families.** Let $\mathcal E$ be compact in $L^1$ (via indicators) with all $\mu(E)>0$; then
$m_0=\min_{\mathcal E}\mu>0$. Put $c=c^\sharp_{s_1}(m_0/2)$. Fix $\eta>0$, $M=M(\eta)$ as in (i), $\varepsilon=\min\{m_0/2,(c/(4M^2))^{q/(q-2)}\}$.
Take a finite $\varepsilon$-net $E''_1,\dots,E''_r\in\mathcal A_k$ ($k=k(\mathcal E,\varepsilon)$) with $\min_i\mu(E\triangle E''_i)\le\varepsilon$ for all
$E\in\mathcal E$ (finite net of the compact family, then approximate each element by finite unions of arcs). Then
$\mu(E''_i)\ge m_0/2$, and by §5 (fixed $k$, measure $m_0/2$, shrink arcs) w.h.p. $\int_{E''_i}|f|^2\ge\frac c2\|f\|^2$ for all $i$ and
$f\in L^2_{A_n}$. On the intersection with $\{\Lambda_q(A_n)\le M\}$:
$\int_E|f|^2\ge\int_{E''_i}|f|^2-\int_{E''_i\setminus E}|f|^2\ge(\frac c2-M^2\varepsilon^{1-2/q})\|f\|^2\ge\frac c4\|f\|^2$. So
$\mathbb P\bigl(\sup_{E\in\mathcal E}C(E,A_n)\le 4/c^\sharp_{s_1}(m_0/2)\bigr)\ge1-\eta-o(1)$; the bound does not depend on $\eta$, hence the
probability tends to $1$. **R5(ii): VALID** (bound depends only on $p$ and $\min\mu$; $n_0$ depends on $\mathcal E$).

## 7. Numerical sanity checks (evidence only, never proof)
Code in `code_blind/` (fixed seeds; at most 2 BLAS threads); outputs `code_blind/*.txt`.

**R2(a)** (`r2_progressions.py`, $p=0.7$, so $\ell_1=3$, $\ell_2=6$; 4 samples per $n$; exact AP counts by a pair DP).

| $n$ | $N$ | $\mathbb E\#$3-runs / 4-runs | observed longest run | $\mathbb E\#$5-APs / 6-APs / 7-APs | observed #6-APs | longest AP |
|---|---|---|---|---|---|---|
| $10^4$ | 630 | 2.49 / 0.16 | 3,3,3,3 | 12.2 / 0.61 / 0.03 | 0,0,0,2 | 5,5,5,6 |
| $3\cdot10^4$ | 1361 | 2.80 / 0.13 | 3,3,3,3 | 21.5 / 0.78 / 0.03 | 2,0,2,0 | 6,5,6,5 |
| $10^5$ | 3162 | 3.16 / 0.10 | 3,3,3,3 | 39.4 / 1.00 / 0.03 | 1,0,1,2 | 6,5,6,6 |

Observed counts of 5-APs (8–45) track the first-moment predictions. The thresholds are as predicted, but convergence is slow
($\mathbb E\#\ell_2$-APs $\asymp n^{2-\ell_2(1-p)}=n^{0.2}$), so "w.h.p." in R2(a)/R4 is only visible for very large $n$.

**R4 mechanism** (`r4_arcs.py`, $p=0.7$, one sample each). $C_{\rm arc}=C(I_m,A_n)$ (all arcs of length $m$ are equivalent).
Reference values $C(I_m,\{0,1,2\})=20.06,\ 679.7,\ 2.244\cdot10^4$ for $m=\frac12,\frac14,\frac18$ (ratios $\approx2^5$: exponent $2\ell_1-1=5$).
- $n=10^5$ (this sample has a 3-run): $C_{\rm arc}=20.15$ ($m=\frac12$), $703.5$ ($m=\frac14$): within $0.5\%$ / $3.5\%$ of the
  3-run value, as R4 predicts. For $m=\frac18$: $1.8\cdot10^5$, governed by a 5-point cluster at scale $G=8$ (finite-size regime:
  the scale $G(m)$ needed in the proof grows like $m^{-(2\ell_1-1)}$).
- $n=10^4$ (no 3-run in this sample): $C_{\rm arc}=7.70,\ 298.9$; the maximum over clusters at scale $G=8$–$32$ reproduces
  $C_{\rm arc}$ to within $0.3\%$ / $4\%$.
- Schur sums $\max_\lambda\sum_{|\lambda'-\lambda|\ge G}1/(\pi|\lambda'-\lambda|)$ at $G=32$: $0.242$ ($n=10^4$), $0.204$ ($n=10^5$),
  i.e. $\approx(2q/\pi)\log(n/G)$, decreasing like $n^{p-1}\log n$; at these sizes Lemma C is not yet quantitatively applicable
  (it needs the Schur sum below the cluster constant), consistent with an asymptotic statement only.
- Periodized arcs, $n=10^4$ (all $D\le n-1$): $\sup_D C=866$ ($m=\frac12$, at $D=373$, a 7-point slice) and $6.8\cdot10^6$
  ($m=\frac14$, at $D=17$, a 40-point slice); compare $C(I_m,\{0..5\})=2195,\ 6.7\cdot10^6$. At $n=10^4$ the slices for small $D$
  are not yet sparse at the needed scale, so this is not a test of the exponent $2\ell_2-1$, only a consistency check.
**Lemma C wiring check** (`lemmaC_check.py`): 300 random configurations (clusters of size $\le4$ separated by gaps $\ge G$,
$G\in[5,200)$; random unions of $k\le5$ arcs of total measure $m\in[0.1,0.9]$): the inequality actually proved,
$\lambda_{\min}(T_F)\ge\min_\alpha\lambda_{\min}(T_F|_{C_\alpha})-\frac k\pi\max_\lambda\Sigma(\lambda)$, held in all trials (smallest margin
$3.9\cdot10^{-4}$), and $|\hat\chi_F(r)|\le k/(\pi|r|)$ held for $1\le r<2000$.
Overall: numerics are consistent with R2(a) and with the cluster mechanism; they cannot test the asymptotic constants.

## 8. Verdicts
| claim | verdict (level 1) | key idea |
|---|---|---|
| R1 | VALID | bathtub: optimal $E$ is a sublevel set of $|f|^2$, a real trig. polynomial of degree $\le n-1$ with $\le 2n-2$ level crossings; compactness of the unit sphere |
| R2 | VALID | second moment (hypergeometric negative correlation for disjoint sets); $(e_1-1)^{\ell-1}$ on a short (periodized) arc gives $C\ge\gamma_\ell^{-1}m^{-(2\ell-1)}$ |
| R3 | VALID | union bound: w.h.p. every AP of length $n^{1-p-\varepsilon}$ meets $A_n$ in $\le s$ points; periodization reduces to slices $\Lambda'_\rho$; clusters of size $\le s$ (Turán–Nazarov) + Schur test with $|\hat\chi_F(r)|\le k/\pi|r|$; Turán with $N_n$ terms for the finitely many bad $n$ |
| R4 | VALID | same scheme with cluster size $\ell_1$ (runs) / $\ell_2$ (APs) at a fixed scale $G(m)$, far field via $q\log n\to0$; lower bound from R2 |
| R5 | (i) VALID for fixed confidence / INCONCLUSIVE for prob.$\to1$ with $c(p)$; (ii) VALID | Bourgain $\Lambda(q)$, $q<2/p$, + Markov + coupling; for compact families: finite arc-net + §5 + $\Lambda(q)$ |

All verdicts are level 1 (independent reconstruction from the statements only).

## 9. Notes for the coordinator
1. The comparison with `constructor_A.md` was not done (I was not allowed to read it). Points where a written proof could
   plausibly differ from or fall short of mine, worth checking there:
   - second moment in the hypergeometric model: needs negative correlation of disjoint sets (or a binomial comparison);
   - the union bound over all differences $D$ costs a factor $n^2$, so the local-sparsity exponent must satisfy
     $s\varepsilon>1+p$ (not just $s\varepsilon>1$);
   - the $\log n$ in $\kappa(m,n)$ comes from the far field $\sum_i 1/(iW)$ when only local sparsity is used (it could be removed
     using the density bound of §5, event 2, but that is not claimed);
   - "fixed $k$ ⇒ positive answer" needs one event uniform in $m$; small $m$ (where $k>\kappa(m,n)$) must be handled by the
     $n$-dependent Turán bound $1/c_{N_n}(m)$, which is harmless because for each $m$ only finitely many $n$ are affected;
   - R4's upper bound needs $j/(1-p)\notin\mathbb Z$ (otherwise the expected number of $(\ell_j+1)$-configurations is of order
     $1$; my bound then holds with $s_j=\ell_j+1$);
   - R5(i): Bourgain's theorem is a moment bound, so only fixed confidence is available.
2. Cited results and the hypotheses I checked: [ZU, Lemma 2.4] (Turán–Nazarov: any measurable set, distinct integer
   frequencies); [ZU, Lemma 2.1(c)] and Step 0 of the proof of [ZU, Thm 1.5] (periodization; this step does not use
   $\Lambda\in\mathcal U_R$); [ZU, Thm 1.7], last statement (finite $\Lambda\subset[a,a+N]$; does not use $\mathcal U_R$); Bourgain
   (uniformly bounded orthonormal system, i.i.d. selectors of mean $n^{2/q-1}$, moment/expectation form).
3. The claimed explicit constant in R3 is reproduced exactly: $4\cdot28^{2s-2}m^{-(2s-1)}=2/c^\sharp_s(m)$, $c^\sharp_s$ the
   Turán–Nazarov constant for $s$ frequencies. It relies on the constant $14$ of [N93, Thm 1.4] as quoted in [ZU].
4. Convergence in R2(a)/R4 is polynomially slow (for $p=0.7$, $\mathbb E\#6$-APs $\approx n^{0.2}/10$); R1–R5 are asymptotic
   statements and none of them settles Q. R1 (reduction to $\le n-1$ arcs) and R3 (control up to $k\approx n^{1-p-\varepsilon}/\log n$
   arcs, periodized) leave the range $n^{1-p-\varepsilon}\lesssim k\le n-1$ open.

Last save: 2026-12-07 (blind reconstructor, level 1; final).
