STATUS (2026-12-08, blind reconstructor, level 2): COMPLETE. Z3 VALID (own complete proof, given the level-1 arc bound Z2(a)). L-B0, L-B6,
L-B7, L-B10 and the assembly (Theorem B9) VALID; L-B8(b) VALID; L-B8(a) FALSE as stated (with $n+1$ frequencies; counterexample in §4), TRUE
with $\le n$ frequencies (N93's "order $\le n$"). The assembly does not need the false form.

# Blind reconstruction (level 2) — target zygmund-exponent, claim Z3 (periodic Swiss cheese)

Curated by Paata Ivanisvili

Level: 2 (statements of the key lemmas, no proofs). Read: `blind_statements_L2.md`, `blind_statements.md`, `blind_reconstruction.md`
(level 1) and `code_blind/`, `NOTE.md` §§1–5 only (stopped before §6), N93 (`data/pdf/arch_paper.tex`, l. 565–595: "order" of an
exponential polynomial = number of terms; l. 2905–2935: definition of $EP^n_{\rm loc}$). Not read: `constructor_A.md`, `constructor_B.md`,
`code_A/`, `code_B/`, NOTE §6, `AUDIT.md`, `audit_hostile.md`, `code_audit/`. All proofs below are my own. From level 1 I use only
Lemma 1.1 (bad subspace, re-proved in §1 in three lines) and Z2(a) (arcs), which level 1 proved in full.

## Verdict table

| Item | Verdict | Key idea / exact statement proved |
|---|---|---|
| L-B0 | VALID | The bad subspace $V_F$ of $F=E_t$ has $\dim V_F\le[4R/\mu(F)]\le n$; kill its component with a unit $a\in\mathbb C^{n+1}$. Uses $\mu(E_t)>\mu/2$ at the single $t$ only. |
| L-B6 | VALID | For $t\in d_{j+1}\mathbb Z$, $P_{>j}$ (levels $>j$) is $t$-invariant, so $E_t=V\cap P_{>j}$ with $V=\bigcap_k(W_j-kt)$, $W_j$ the level-$\le j$ white set; $\mu(W_j\setminus V)\le c_j\,nt$, $c_j$ = number of components of $W_j$. Gives $\mu(E_t)\ge0.572\,\mu$. Uses only $\rho\le\frac19$, $Q\ge16$, $d_1<\mu/2$. |
| L-B7 | VALID | $S_j+\frac Y{X-1}\le X\bigl(S_{j-1}+\frac Y{X-1}\bigr)$. |
| L-B8 | (a) INVALID as stated, VALID WITH FIX; (b) VALID | (a) With $n+1$ frequencies, $p(x)=\frac1{n+1}\sum_{i=0}^ne^{2\pi i\,i(x-N_0)/((n+1)s)}$ has $p(N_0)=1$, $p(N_0+js)=0$ for $0<\lvert j\rvert\le n$. With $\le n$ frequencies (N93's order $\le n$) both inequalities hold (largest coefficient of the annihilating recurrence). (b) Residues: $r+js\in[\rho Q,Q-1]$ (mod $Q$) for $r\in[0,\rho Q)$, $0<\lvert j\rvert\le n$, $\rho Q\le s\le(1-\rho)Q/n$. |
| L-B10 | VALID | $q(w)=\sum a_kw^k=\alpha\prod(w-w_i)$; reflect $\lvert w_i\rvert>1$ to $1/\bar w_i$ (same $\lvert q\rvert$ on $\mathbb T$ up to a constant), $\lvert\alpha'\rvert\ge2^{-d}$ from $\lVert a\rVert=1$; $P(W)=\prod(W-v_i^K)$ and $\lvert P(w^K)\rvert=\prod\lvert w-v_i\rvert\,\lvert\sum_{l<K}w^{K-1-l}v_i^l\rvert\le K^d\lvert q(w)\rvert/\lvert\alpha'\rvert$; multiplier $q(e^{2\pi imt_0})\mapsto P(e^{2\pi imKt_0})$. |
| Assembly (B9) | VALID | Coarse-to-fine filling. $t_j=\rho d_j/4\in d_{j+1}\mathbb N$, $T_j=4t_j=\rho Q\,d_{j+1}$; $J_0=I$, $J_j$ = $J_{j-1}$ minus its first and last $d_j$-cell; $H^{(j)}=(J_j\setminus P_j)\cap P_{>j}$, $A_j=A_{j-1}\cup H^{(j)}$; $H^{(j)}+mT_j\subset A_{j-1}$ for $0<\lvert m\rvert\le n$; $S_j\le(1+n(n+1))S_{j-1}+(n+1)64^n\kappa^2$. $C_L=J_L$ is ONE arc, $\lvert C_L\rvert\ge0.742\lvert I\rvert$. Exactly the stated constant. |
| Z3 | VALID | $\log C(E_{SC},\Lambda)\le\frac{30R}\mu\log\frac{5A_1R^3}{\mu^5}+\log\frac{18A_1R}{\mu^3}$ ($A_1$ = level-1 absolute constant), for $L\le n$, uniformly in $Q,M,d_1,\Lambda\in\mathcal Z_R$. Hypotheses used: integrality, $\rho\le\frac1{n+1}$, $4\mid\rho Q$, $M\ge8$, $d_1<\mu/2$, $L\le n$; $Q\ge16n^2$ is not needed beyond $Q\ge16$ (automatic). |

---

## 0. Conventions and structure of $E_{SC}$

$\mathbb T=\mathbb R/\mathbb Z\cong[0,1)$, $\mu$ = Lebesgue measure, $e_r(x)=e^{2\pi irx}$, $\hat f(m)=\int_{\mathbb T}fe_{-m}$, $(S_sf)(x)=f(x+s)$,
$E-s=\{x:x+s\in E\}$, $E_t=\bigcap_{k=0}^n(E-kt)$. A *$d$-cell* is $[md,(m+1)d)$, $m\in\mathbb Z$. $\Lambda\in\mathcal Z_R$ with $R\ge1$ an integer
($R(\Lambda)=0$ means $\#\Lambda\le1$, trivial).

Swiss cheese: $1/d_1\in\mathbb N$, $Md_1\le1$, $I=[0,Md_1)$, $|I|=Md_1$, $d_j=d_1Q^{1-j}$ ($j\ge1$; also $d_{L+1}=d_L/Q$), $\rho Q\in\mathbb N$,
$(1-\rho)Q/2\in\mathbb N$, hence $(1+\rho)Q/2=(1-\rho)Q/2+\rho Q\in\mathbb N$. Put
$$P_j=\{x\in\mathbb T:\ x\bmod d_j\notin[\tfrac{1-\rho}2d_j,\tfrac{1+\rho}2d_j)\},\qquad P_{>j}=\bigcap_{j<i\le L}P_i\ (P_{>L}=\mathbb T),\qquad W_j=I\cap P_1\cap\dots\cap P_j\ (W_0=I).$$
$P_j$ is well defined on $\mathbb T$ since $1/d_j\in\mathbb N$, $I\setminus H_j=I\cap P_j$, and $E:=E_{SC}=W_L=W_j\cap P_{>j}$ for every $0\le j\le L$.
The level-$j$ hole of a $d_j$-cell $[c,c+d_j)$ is $c+[\frac{1-\rho}2Qd_{j+1},\frac{1+\rho}2Qd_{j+1})$: a union of $\rho Q$ consecutive $d_{j+1}$-cells,
strictly inside the $d_j$-cell (as $0<\frac{1-\rho}2<\frac{1+\rho}2<1$), with endpoints in $d_{j+1}\mathbb Z$.

**(F1)** *$W_j$ is a disjoint union of $c_j$ intervals $[\alpha,\beta)\subset[0,|I|)$ with $\alpha,\beta\in d_{j+1}\mathbb Z$; $\mu(W_j)=|I|(1-\rho)^j$;
$c_0=1$ and $c_j=c_{j-1}+\mu(W_{j-1})/d_j$.* Induction on $j$: $W_0=I$ has endpoints $0,Md_1\in d_1\mathbb Z$. If (F1) holds for $j-1$, each component
of $W_{j-1}$ is a union of, say, $m$ whole $d_j$-cells (endpoints in $d_j\mathbb Z$); $P_j$ removes the central hole of each, so the component becomes
$m+1$ intervals with endpoints in $d_{j+1}\mathbb Z$ and loses the fraction $\rho$. Summing, $c_j=c_{j-1}+\#\{d_j\text{-cells in }W_{j-1}\}$.

**(F2)** *$P_{>j}+d_{j+1}=P_{>j}$, and $\mu(P_{>j}\cap Z)=(1-\rho)^{L-j}d_{j+1}$ for every $d_{j+1}$-cell $Z$.* For $i>j$, $d_{j+1}/d_i=Q^{i-j-1}\in\mathbb N$,
so each $P_i$ is $d_{j+1}$-periodic. The measure: downward induction ($j=L$: $P_{>L}=\mathbb T$); $P_{j+1}\cap Z$ is $Z$ minus its central hole, i.e.
$(1-\rho)Q$ whole $d_{j+2}$-cells, each meeting $P_{>j+1}$ in measure $(1-\rho)^{L-j-1}d_{j+2}$.

**(F3)** $\mu:=\mu(E)=|I|(1-\rho)^L$ (from (F1) with $j=L$). If $\mu>\frac{4R}{4R+1}$, Lemma 1.1 below gives $C(E,\Lambda)\le2/\mu$; so we assume
$\mu\le\frac{4R}{4R+1}<1$ when needed, and $n=[8R/\mu]\ge8$, hence $\rho\le\frac1{n+1}\le\frac19$ under the hypotheses of Z3.

---

## 1. L-B0 (shift step) — VALID

**Lemma 1.1 (level 1; proof recalled).** *If $F\subset\mathbb T$, $m=\mu(F)\in(0,1)$, $N(F)=[4R(1-m)/m]$, there is $V_F\subset L^2_\Lambda$, $\dim V_F\le N(F)$, with
$\int_F|g|^2\ge\frac m2\|g\|^2$ for $g\in L^2_\Lambda\ominus V_F$.* (Proof: $Q_F=T_F-mI$, $T_F=P_\Lambda\chi_F|_{L^2_\Lambda}$, has zero diagonal and
$\|Q_F\|_{HS}^2=\sum_{r\ne0}N_\Lambda(r)|\hat\chi_F(r)|^2\le Rm(1-m)$; its $(N+1)$-st largest eigenvalue modulus $s_{N+1}$ satisfies $(N+1)s_{N+1}^2\le Rm(1-m)$,
so $s_{N+1}<m/2$ for $N=N(F)$; take $V_F$ = span of the eigenvectors of the $N(F)$ largest moduli.)

**L-B0.** *Let $\Lambda\in\mathcal Z_R$, $0<\mu=\mu(E)<1$, $n=[8R/\mu]$, and $\mu(E_t)>\mu/2$ for one $t$. Then every $f\in L^2_\Lambda$ has a unit
$a(t)\in\mathbb C^{n+1}$ with $\|\sum_{k=0}^na_k(t)S_{kt}f\|^2\le\kappa^2:=\frac{4(n+1)}\mu\int_E|f|^2$.*

*Proof.* $F=E_t$, $m=\mu(F)\in(\mu/2,\mu]\subset(0,1)$. Then $N(F)\le[4R/m]\le[8R/\mu]=n$ (as $4R/m<8R/\mu$). The linear map
$a\mapsto\Pi_{V_F}\sum_ka_kS_{kt}f$, $\mathbb C^{n+1}\to V_F$, has a nontrivial kernel; let $a$ be a unit vector in it and $g=\sum_ka_kS_{kt}f$. Then
$g\in L^2_\Lambda$ (translation multiplies $\hat f(\lambda)$ by $e^{2\pi i\lambda kt}$) and $g\perp V_F$. For $x\in F$ all $x+kt\in E$, and by Cauchy–Schwarz
$|g(x)|^2\le\sum_k|f(x+kt)|^2$, so $\int_F|g|^2\le\sum_{k=0}^n\int_{F+kt}|f|^2\le(n+1)\int_E|f|^2$. By Lemma 1.1,
$\|g\|^2\le\frac2m\int_F|g|^2<\frac4\mu(n+1)\int_E|f|^2$. $\square$

Only the single $t$ enters, so the vector $a(t)$ and the constant $\kappa$ are available at any isolated good shift; $\kappa$ depends only on
$E$, $n$, $f$ (not on $t$).

---

## 2. L-B6 (lattice admissibility) — VALID

**L-B6.** *Assume $\rho\le\frac19$, $Q\ge16$, $d_1<\mu/2$ (all implied by (S)). For $1\le j\le L$ and $t\in d_{j+1}\mathbb Z\cap(0,\frac{d_j}{4n}]$:
$\mu(E_t)\ge0.572\,\mu>\mu/2$.* Hence (L-B0) for every such $t$ and every $f\in L^2_\Lambda$ a unit $a(t)$ exists with the **same**
$\kappa^2=\frac{4(n+1)}\mu\int_E|f|^2$, at every level $j$.

*Proof.* Fix $j$, $t$. By (F2), $P_{>j}-kt=P_{>j}$, so $E-kt=(W_j-kt)\cap P_{>j}$ and $E_t=V\cap P_{>j}$ with $V:=\bigcap_{k=0}^n(W_j-kt)\subset W_j$.
$V$ is a union of $d_{j+1}$-cells (each $W_j-kt$ is, since $W_j$ is by (F1), $kt\in d_{j+1}\mathbb Z$ and $1\in d_{j+1}\mathbb Z$). By (F2),
$\mu(E_t)=(1-\rho)^{L-j}\mu(V)$ and $\mu(E)=(1-\rho)^{L-j}\mu(W_j)$, so $\mu(E_t)/\mu=\mu(V)/\mu(W_j)$.

If $x\in[\alpha,\beta-nt)$ for a component $[\alpha,\beta)$ of $W_j$, then $x+kt\in[\alpha,\beta)$ for $0\le k\le n$ (real numbers, $\beta\le|I|\le1$, no
wrap-around), so $x\in V$. Hence $\mu(W_j\setminus V)\le c_j\,nt\le c_jd_j/4$. By (F1), with $\mu(W_{i-1})/\mu(W_j)=(1-\rho)^{i-1-j}$ and $d_j/d_i=Q^{i-j}$,
$$\frac{c_jd_j}{\mu(W_j)}=\frac{d_j}{\mu(W_j)}+\sum_{i=1}^j\frac{\mu(W_{i-1})}{\mu(W_j)}\frac{d_j}{d_i}
=\frac{d_j}{\mu(W_j)}+\frac1{1-\rho}\sum_{m=0}^{j-1}\bigl((1-\rho)Q\bigr)^{-m}<\frac{d_1}\mu+\frac1{1-\rho}\cdot\frac1{1-\frac1{(1-\rho)Q}} .$$
With $d_1/\mu<\frac12$, $\frac1{1-\rho}\le\frac98$ and $(1-\rho)Q\ge\frac{128}9$: $\frac{c_jd_j}{\mu(W_j)}<\frac12+\frac98\cdot\frac{128}{119}<1.711$. So
$\mu(W_j\setminus V)/\mu(W_j)<1.711/4<0.428$ and $\mu(E_t)\ge0.572\,\mu$. $\square$

*Remarks.* (i) The lattice condition is essential for $j<L$: level 1 (Prop. 3.2) showed $E_{t^*}=\emptyset$ for $t^*=d_L/(n+1)$ when $\rho=\frac1{n+1}$,
and $t^*<d_1/(4n)$ when $L\ge2$ (confirmed on the grid, §8). (ii) For $j=L$ the lattice condition is not needed ($P_{>L}=\mathbb T$; the same count
works for all $t\in(0,d_L/(4n)]$), which is the scale $\tau=d_L/(4n)$ at which (C$_\tau$) holds — useless for uniformity in $Q$, but the
argument below needs only ONE good shift per level. (iii) (S)'s $(1-\rho)^{-L}\le e$ and $Q\ge16n^2$ are not used.

---

## 3. L-B7 (recursion) — VALID

If $S_j\le XS_{j-1}+Y$ ($1\le j\le L$), $X>1$, $Y\ge0$, then $S_j+\frac Y{X-1}\le XS_{j-1}+\frac{XY}{X-1}=X(S_{j-1}+\frac Y{X-1})$; iterating,
$S_L\le S_L+\frac Y{X-1}\le X^L(S_0+\frac Y{X-1})$. $\square$ (Nonnegativity of the $S_j$ is not even needed.)

---

## 4. L-B8 (jump lemma) — (a) INVALID as stated / VALID WITH FIX, (b) VALID

**(a) as stated is false.** Take any $n\ge1$, $s\in\mathbb N$, $N_0\in\mathbb Z$ and the $n+1$ real frequencies $\frac{i}{(n+1)s}$, $0\le i\le n$:
$$p(x)=\frac1{n+1}\sum_{i=0}^ne^{2\pi i\,i(x-N_0)/((n+1)s)},\qquad p(N_0+js)=\frac1{n+1}\sum_{i=0}^ne^{2\pi i\,ij/(n+1)}=\begin{cases}1,&(n+1)\mid j\\0,&\text{else.}\end{cases}$$
So $p(N_0)=1$ while $p(N_0+js)=0$ for all $0<|j|\le n$; both inequalities of (a) fail. (Checked numerically for $n=2,5,8$, §8.)

**(a′) Fixed statement (proved).** *If $p(x)=\sum_{i=1}^{n}c_ie^{i\lambda_ix}$ has at most $n$ real frequencies (N93's "order $\le n$", l. 568–575 — note
N93 l. 2924: "any $n+1$ shifts of an exponential polynomial of order $n$ are linear dependent"), then for every $N_0$, $s$:
$|p(N_0)|\le d\max_{0<|j|\le d}|p(N_0+js)|$ and $|p(N_0)|^2\le d\sum_{0<|j|\le d}|p(N_0+js)|^2$, with $d\le n$ the number of distinct values $e^{i\lambda_is}$.*
*Proof.* $u_j:=p(N_0+js)=\sum_i c_ie^{i\lambda_iN_0}z_i^j$, $z_i=e^{i\lambda_is}$. Let $z_1',\dots,z_d'$ be the distinct $z_i$ and
$\chi(z)=\prod_{l\le d}(z-z_l')=\sum_{k=0}^de_kz^k$, $e_d=1$. Then $\sum_ke_ku_{m+k}=0$ for all $m$. Pick $k_1$ with $|e_{k_1}|=\max_k|e_k|\ge1$ and $m=-k_1$:
$u_0=-\sum_{k\ne k_1}(e_k/e_{k_1})u_{k-k_1}$, with $d$ distinct indices $k-k_1\in[-d,d]\setminus\{0\}$ and $|e_k/e_{k_1}|\le1$. So
$|u_0|\le\sum_{k\ne k_1}|u_{k-k_1}|$, which gives both bounds (Cauchy–Schwarz for the second). $\square$

The assembly never applies (a) to an exponential polynomial: it needs the **inhomogeneous** version for the order-$d$ recurrence
$\sum_{k=0}^dB_kS_{kT}f=G$, $d\le n$, which is the "consequently" part of L-B10, proved in §5. With $n+1$ frequencies one would need an order-$(n+1)$
recurrence and progressions $|m|\le n+1$, and then (b) fails for $\rho=\frac1{n+1}$; so the correct count matters, and it is the one delivered by
L-B0 ($n+1$ shifts, polynomial $q$ of degree $\le n$).

**(b) (proved).** *Let $\rho\le\frac1{n+1}$, $s\in\mathbb N$, $\rho Q\le s\le(1-\rho)Q/n$, $\mathcal B=\{b,\dots,b+\rho Q-1\}\bmod Q$. If $N_0\bmod Q\in\mathcal B$ and
$0<|j|\le n$, then $(N_0+js)\bmod Q\notin\mathcal B$ and $|js|<Q$.* (The interval for $s$ is nonempty iff $n\rho Q\le(1-\rho)Q$ iff $\rho\le\frac1{n+1}$.)
*Proof.* Write $N_0\equiv b+r$, $0\le r<\rho Q$; we show $r+js\bmod Q\in[\rho Q,Q-1]$. If $1\le j\le n$: $\rho Q\le s\le r+js\le\rho Q-1+(1-\rho)Q=Q-1$.
If $-n\le j\le-1$: $-(1-\rho)Q\le-ns\le r+js\le\rho Q-1-s\le-1$, so $r+js+Q\in[\rho Q,Q-1]$. Finally $|js|\le ns\le(1-\rho)Q<Q$. $\square$

---

## 5. L-B10 (root reflection) — VALID

**L-B10.** *Let $f\in L^2(\mathbb T)$, $t_0>0$, $\kappa\ge0$, $a\in\mathbb C^{n+1}$ a unit vector with $\|\sum_ka_kS_{kt_0}f\|\le\kappa$, $K\in\mathbb N$, $T=Kt_0$. There are
$d\le n$ and $B\in\mathbb C^{d+1}$, $B_d=1$, with $G:=\sum_{k=0}^dB_kS_{kT}f$, $\|G\|\le(2K)^d\kappa$. If $|B_{k_1}|=\max_k|B_k|$, then for a.e. $x$:
$|f(x)|^2\le(d+1)\bigl(|G(x-k_1T)|^2+\sum_{k\ne k_1}|f(x+(k-k_1)T)|^2\bigr)$.*

*Proof.* **Multiplier.** With $q(w)=\sum_{k=0}^na_kw^k$: $(\sum_ka_kS_{kt_0}f)^\wedge(m)=q(e^{2\pi imt_0})\hat f(m)$, so
$\sum_m|\hat f(m)|^2|q(e^{2\pi imt_0})|^2\le\kappa^2$. Likewise for $P(W)=\sum_{k\le d}B_kW^k$, $\hat G(m)=P(e^{2\pi imT})\hat f(m)=P\bigl((e^{2\pi imt_0})^K\bigr)\hat f(m)$.
So it suffices to find a monic $P$ of degree $d\le n$ with $|P(w^K)|\le(2K)^d|q(w)|$ for all $|w|=1$.

**Reflection.** Let $d=\deg q\le n$ ($a\ne0$). If $d=0$, $P=1$, $G=f$, $\|f\|=\|a_0f\|\le\kappa$. Otherwise $q(w)=\alpha\prod_{i=1}^d(w-w_i)$, $\alpha=a_d\ne0$. Put
$v_i=w_i$ if $|w_i|\le1$, $v_i=1/\bar w_i$ if $|w_i|>1$. For $|w|=1$ and $w_i\ne0$, $|w-w_i|=|1-\bar w w_i|=|w_i|\,|w-1/\bar w_i|$, hence
$|q(w)|=|\alpha'|\prod_i|w-v_i|$ on $\mathbb T$, $|\alpha'|:=|\alpha|\prod_{|w_i|>1}|w_i|$. Since $\|a\|_2=1$,
$1=\int_0^1|q(e^{2\pi i\theta})|^2d\theta\le\sup_{\mathbb T}|q|^2\le|\alpha'|^2\prod_i(1+|v_i|)^2\le|\alpha'|^24^d$, so $|\alpha'|\ge2^{-d}$.

**Lifting to step $T$.** Let $P(W)=\prod_{i=1}^d(W-v_i^K)$ (monic, degree $d$; $B_d=1$). Since $W^K-v^K=\prod_{\zeta^K=1}(W-\zeta v)$,
$w^K-v_i^K=(w-v_i)\sum_{l=0}^{K-1}w^{K-1-l}v_i^l$, and for $|w|=1$, $|v_i|\le1$ the sum has modulus $\le K$. Hence on $\mathbb T$
$$|P(w^K)|\le K^d\prod_i|w-v_i|=K^d|q(w)|/|\alpha'|\le(2K)^d|q(w)|,$$
and $\|G\|^2=\sum_m|\hat f(m)|^2|P(e^{2\pi imT})|^2\le(2K)^{2d}\kappa^2$.

**Solving for the largest coefficient.** $|B_{k_1}|\ge|B_d|=1$. As an identity in $L^2$, $S_{-k_1T}G=\sum_kB_kS_{(k-k_1)T}f$, so for a.e. $x$,
$B_{k_1}f(x)=G(x-k_1T)-\sum_{k\ne k_1}B_kf(x+(k-k_1)T)$ and $|f(x)|\le|G(x-k_1T)|+\sum_{k\ne k_1}|f(x+(k-k_1)T)|$ ($d+1$ terms); square with
Cauchy–Schwarz. $\square$

The offsets $(k-k_1)$, $k\ne k_1$, are $d\le n$ distinct nonzero integers in $[-n,n]$. With $K=4$: $\|G\|^2\le64^d\kappa^2\le64^n\kappa^2$.

---

## 6. Assembly (Theorem B9) — VALID

**Theorem B9.** *Let $\Lambda\in\mathcal Z_R$, $\mu\le\frac{4R}{4R+1}$, $n=[8R/\mu]$, the Swiss-cheese integrality conditions, $\rho\le\frac1{n+1}$, $4\mid\rho Q$,
$d_1<\mu/2$, $M\ge3$. Put $C_L=J_L$ (below), an arc. Then for every $f\in L^2_\Lambda$*
$$\int_{C_L}|f|^2\le(1+n(n+1))^L\Bigl(1+\frac{8\cdot64^n}\mu\Bigr)\int_E|f|^2,\qquad |C_L|\ge|I|-\tfrac{72}{35}d_1\ \ (\ge0.742\,|I|\text{ if }M\ge8).$$

Note $\rho\le\frac1{n+1}\le\frac19$ and $\rho Q\ge4$ give $Q\ge36$, so L-B6 applies.

**Steps.** For $1\le j\le L$: $t_j:=\rho d_j/4=\frac{\rho Q}4d_{j+1}\in d_{j+1}\mathbb N$ ($4\mid\rho Q$), $0<t_j\le\frac{d_j}{4(n+1)}<\frac{d_j}{4n}$; $T_j:=4t_j=\rho d_j=s\,d_{j+1}$ with
$s=\rho Q$, the hole length of level $j$.

**Per-level recurrence.** Fix $f\in L^2_\Lambda$, $\kappa^2=\frac{4(n+1)}\mu\int_E|f|^2$. By L-B6, $\mu(E_{t_j})>\mu/2$; by L-B0 a unit $a^{(j)}$ has
$\|\sum_ka^{(j)}_kS_{kt_j}f\|\le\kappa$; by L-B10 with $K=4$ there are $d^{(j)}\le n$, monic $B^{(j)}$, $G_j$ with $\|G_j\|^2\le64^n\kappa^2$ and an index $k_1^{(j)}$
such that a.e.
$$|f(x)|^2\le(d^{(j)}+1)\Bigl(|G_j(x-k_1^{(j)}T_j)|^2+\sum_{k\ne k_1^{(j)}}|f(x+(k-k_1^{(j)})T_j)|^2\Bigr).\tag{6.1}$$
($a^{(j)},B^{(j)},k_1^{(j)}$ depend on $f$; the sets below do not.)

**The arcs $J_j$.** $J_0=I=[0,|I|)$, $J_j=[\alpha_j,\beta_j)$ with $\alpha_j=\alpha_{j-1}+d_j$, $\beta_j=\beta_{j-1}-d_j$, i.e. $J_j$ is $J_{j-1}$ minus its first and last
$d_j$-cell. $\alpha_j,\beta_j\in d_j\mathbb Z$ (as $|I|,d_1,\dots,d_j\in d_j\mathbb Z$), so $J_j$ is a union of $d_j$-cells, and *every $d_j$-cell $[c,c+d_j)\subset J_j$
has both neighbours $[c-d_j,c)$, $[c+d_j,c+2d_j)$ in $J_{j-1}$*. $|J_L|=|I|-2\sum_{j\le L}d_j\ge|I|-2d_1\frac{Q}{Q-1}\ge|I|-\frac{72}{35}d_1>0$ ($M\ge3$, $Q\ge36$).

**The chain.** $A_0=E$, $H^{(j)}:=(J_j\setminus P_j)\cap P_{>j}$ (the level-$j$ holes of the cells of $J_j$, minus the finer holes), $A_j=A_{j-1}\cup H^{(j)}$.

*Claim 1: $A_j\supset J_j\cap P_{>j}$.* $j=0$: $E=I\cap P_{>0}$. If true for $j-1$: $A_j\supset(J_{j-1}\cap P_j\cap P_{>j})\cup((J_j\setminus P_j)\cap P_{>j})\supset J_j\cap P_{>j}$.
In particular $C_L:=J_L=J_L\cap P_{>L}\subset A_L$, and $A_L\subset I$, so $\mu(A_L)\asymp|I|$.

*Claim 2 (jump): $H^{(j)}+mT_j\subset J_{j-1}\cap P_j\cap P_{>j}\subset A_{j-1}$ for $0<|m|\le n$.* Let $x\in H^{(j)}$, $[c,c+d_j)\subset J_j$ its $d_j$-cell, $u=d_{j+1}$,
$x=c+(N_0+\theta)u$ with $N_0\in\{0,\dots,Q-1\}$, $\theta\in[0,1)$. $x\notin P_j$ means $N_0\in\mathcal B:=\{\frac{1-\rho}2Q,\dots,\frac{1+\rho}2Q-1\}$, a block of $\rho Q$
residues. $x+mT_j=c+(N_0+ms+\theta)u$. By L-B8(b) ($s=\rho Q$ is admissible since $\rho\le\frac1{n+1}$), $N_0+ms=eQ+r$ with $r\notin\mathcal B$ and, as $|ms|<Q$,
$e\in\{-1,0,1\}$. So $x+mT_j$ lies in the $d_j$-cell $c+ed_j\subset J_{j-1}$ (neighbour property) at in-cell index $r\notin\mathcal B$, i.e. $x+mT_j\in J_{j-1}\cap P_j$;
and $x+mT_j\in P_{>j}$ by (F2), as $mT_j\in d_{j+1}\mathbb Z$. By Claim 1 for $j-1$, $J_{j-1}\cap P_j\cap P_{>j}=J_{j-1}\cap P_{>j-1}\subset A_{j-1}$. (All points
are real numbers in $[0,|I|)$, so no wrap-around on $\mathbb T$.)

**Recursion.** Integrate (6.1) over $H^{(j)}$; the offsets $(k-k_1)T_j$ are $mT_j$ with $0<|m|\le n$, so by Claim 2,
$\int_{H^{(j)}}|f(x+mT_j)|^2dx=\int_{H^{(j)}+mT_j}|f|^2\le S_{j-1}:=\int_{A_{j-1}}|f|^2$, and $\int_{H^{(j)}}|G_j(x-k_1T_j)|^2dx\le\|G_j\|^2$:
$$\int_{H^{(j)}}|f|^2\le(d+1)\|G_j\|^2+(d+1)d\,S_{j-1}\le(n+1)64^n\kappa^2+n(n+1)S_{j-1},\qquad S_j\le(1+n(n+1))S_{j-1}+(n+1)64^n\kappa^2 .$$
L-B7 with $X=1+n(n+1)$, $Y=(n+1)64^n\kappa^2$: $\frac Y{X-1}=\frac{64^n\kappa^2}n=\frac{4(n+1)}n\frac{64^n}\mu\int_E|f|^2\le\frac{8\cdot64^n}\mu\int_E|f|^2$, so
$\int_{C_L}|f|^2\le S_L\le(1+n(n+1))^L(1+\frac{8\cdot64^n}\mu)\int_E|f|^2$. $\square$

*How the holes are filled.* Level $j$ is filled at step $j$, coarse to fine. The jump $T_j=\rho d_j$ equals the level-$j$ hole length, and
$n\,T_j\le(1-\rho)d_j$, so of the $2n+1$ points $x+mT_j$, $|m|\le n$, only $x$ lies in a level-$j$ hole; the finer structure $P_{>j}$ is
$T_j$-invariant; the coarser structure is already filled inside $J_{j-1}$; and the progression stays within one cell of $x$'s cell, so
trimming one $d_j$-cell at each end of $J_{j-1}$ keeps it inside $J_{j-1}$. The trimming costs only $2\sum_jd_j<2.06\,d_1$ in total, so $C_L$ is a
single arc of length $\ge(1-\frac{2.06}M)|I|$. *Why one $\kappa$:* every level uses one shift $t_j$, and L-B6 + L-B0 give each with the
original $E$, $n$, $\kappa$; L-B10's cost $64^n$ enters only through $Y$, i.e. once (additively), not as a product over levels.

---

## 7. Z3 — VALID

**Theorem.** *Assume $\Lambda\in\mathcal Z_R$, the Swiss-cheese integrality conditions, $\mu=\mu(E_{SC})$, $n=[8R/\mu]$, $\rho\le\frac1{n+1}$, $4\mid\rho Q$, $M\ge8$,
$d_1<\mu/2$, $L\le n$. Then*
$$\log C(E_{SC},\Lambda)\le\frac{30R}\mu\log\frac{5A_1R^3}{\mu^5}+\log\frac{18A_1R}{\mu^3}=O\Bigl(\frac R\mu\log\frac R\mu\Bigr),$$
*with $A_1=1024A''$ the absolute constant of level-1 Z2, uniformly in $Q$, $M$, $d_1$ and $\Lambda\in\mathcal Z_R$.*

*Proof.* If $\mu>\frac{4R}{4R+1}$, $C\le2/\mu$ (Lemma 1.1, $V_F=0$). Otherwise Theorem B9 applies. $C_L$ is an arc of length $\ell\ge0.742|I|\ge\frac8{11}\mu$
($|I|\ge\mu$). Level-1 Z2(a): if $\ell\le\frac{4R}{4R+1}$, $\log C(C_L,\Lambda)\le\frac{16R}\ell\log\frac{A_1R^3}{\ell^5}+\log\frac{A_1R}{\ell^2}\le\frac{22R}\mu\log\frac{5A_1R^3}{\mu^5}+\log\frac{2A_1R}{\mu^2}$;
if $\ell>\frac{4R}{4R+1}$, $C(C_L,\Lambda)\le2/\ell\le\frac{11}{4\mu}$, below the same bound. Since $\|f\|^2\le C(C_L,\Lambda)\int_{C_L}|f|^2$,
$$\log C(E_{SC},\Lambda)\le\log C(C_L,\Lambda)+L\log(1+n(n+1))+\log\Bigl(1+\frac{8\cdot64^n}\mu\Bigr).$$
With $L\le n\le8R/\mu$, $1+n(n+1)\le3n^2\le192R^2/\mu^2$ and $1+8\cdot64^n/\mu\le9\cdot64^n/\mu$, the last two terms are
$\le\frac{8R}\mu\log\frac{12288R^2}{\mu^2}+\log\frac9\mu$; as $12288\le5A_1$ and $R^2/\mu^2\le R^3/\mu^5$, the total is as stated. Finally
$\log\frac{5A_1R^3}{\mu^5}\le5\log\frac{5A_1R}\mu\le B\log\frac R\mu$ with $B$ absolute because $R/\mu\ge\frac54$. $\square$

*Exact hypotheses used.* Integrality ($1/d_1,\rho Q,(1-\rho)Q/2\in\mathbb N$, $Md_1\le1$); $\rho\le\frac1{n+1}$ (jump lemma with $s=\rho Q$, and
$t_j<d_j/(4n)$); $4\mid\rho Q$ ($t_j$ on the lattice $d_{j+1}\mathbb Z$); $d_1<\mu/2$ (L-B6); $M\ge8$ (only for $|C_L|\ge0.742|I|$; any $M\ge3$ works with
constant $1-\frac{2.06}M$); $L\le n$ (only in $L\log(1+n(n+1))\le n\log(3n^2)$; for general $L$ the proof gives
$\log C\le O(\frac R\mu\log\frac R\mu)+L\log(3n^2)$). Not used: $Q\ge16n^2$ (only $Q\ge16$, automatic from $4\le\rho Q$, $\rho\le\frac19$), and
$(1-\rho)^{-L}\le e$ (automatic: $(1-\frac1{n+1})^{-n}=(1+\frac1n)^n<e$; with $M\ge8$ it also implies $d_1\le e\mu/8<\mu/2$).

*Dependence.* The only outside input is the arc bound (level-1 Z2(a), via level-1 Z1 and N93's numbered [T1.4], [L2.1], [L3.3]); the
Swiss-cheese part (L-B0–L-B10, B9) is elementary. With level-1's lower bound ($\log C(E_{SC},S_p)\ge\frac2{3\pi e^3\mu}$ when $|I|\le\frac1{6\pi e^2}$), the
exponent on this family is exactly 1. This settles level 1's missing step differently from the "lattice version of Proposition 1.3" proposed
there: no Turán inequality on the lattice is needed. One good lattice shift per level gives an order-$\le n$ recurrence along progressions
with step equal to the hole length, and that recurrence fills the holes.

---

## 8. Numerics (evidence only)

`code_blindL2/check_L2.py` (single-threaded, about 2.5 s; output in `code_blindL2/output.txt`). Every set is a union of $d_{L+1}$-cells, so the
set computations are exact on the integer grid.

- **L-B6.** Parameters $(n,\rho,Q,L,M,d_1)$: $(8,\frac19,36,2,8,\frac1{16})$, $(8,\frac19,144,2,8,\frac1{16})$, $(8,\frac19,36,3,8,\frac1{16})$,
  $(8,\frac19,72,2,3,\frac14)$ (stress case, $d_1/\mu=0.42$), $(10,\frac1{11},44,2,8,\frac1{16})$, $(8,\frac1{12},48,2,8,\frac1{16})$. Over **all** lattice steps
  $t\in d_{j+1}\mathbb Z\cap(0,d_j/(4n)]$ the minimum of $\mu(E_t)/\mu$ ranges from $0.667$ to $0.814$. It equals the proved lower bound $1-c_jnt/\mu(W_j)$
  in every case, which is therefore sharp for these configurations. At the non-lattice step $t^*=d_L/(n+1)$ (when $\rho=\frac1{n+1}$),
  $\mu(E_{t^*})=0$.
- **L-B8(b) and chain.** Exhaustive check of the jump lemma (all blocks, all $N_0$, all admissible $s$) for six $(n,Q,\rho Q)$, including $\rho=\frac1{n+1}$:
  no violation; for $\rho(n+1)=1.03$ it fails, as it must. For four cheeses ($L=2,3$) all inclusions $H^{(j)}+mT_j\subset A_{j-1}$ ($0<|m|\le n$) and
  $J_j\cap P_{>j}\subset A_j$ hold; $|C_L|/|I|=0.743$–$0.745$.
- **L-B10.** Random and adversarial unit $a$ (roots near $\mathbb T$, roots of modulus $e^{\pm3g}$, clustered roots), $K=2,4,7$, $n=3,8,12$:
  $\max_{\mathbb T}|P(w^K)|/|q(w)|\le0.56\,(2K)^d$ and $|\alpha'|2^d\ge1.79$.
- **L-B8(a).** The counterexample with $n+1$ frequencies gives $|p(N_0)|=1$ and $\max_{j\ne0}|p(N_0+js)|\le10^{-15}$. With $n$ frequencies, a random
  search of $\max|u_0|^2/\sum_{0<|j|\le n}|u_j|^2$ finds $1.14,1.81,3.10,4.53$ for $n=2,3,5,8$, below the proved bound $n$.
- **Per-level inequality on functions.** Here $\Lambda=S_{11}$ (Sidon), dilated by $1$, $1/d_1$ and $Q/(9d_1)$, and $f$ is the generalized eigenvector
  maximizing $\int_{H^{(j)}}|f|^2/\int_{A_{j-1}}|f|^2$. In every case $\int_{H^{(j)}}|f|^2\le(d+1)(\|G_j\|^2+dS_{j-1})$, with ratio $\le5\cdot10^{-3}$, and
  $\|G_j\|\le8^d\kappa_j$, with ratio $\le0.12$. A first version of this test used the unconjugated eigenvector for $a$ (the minimizer of
  $\|\sum a_kS_{kt}f\|$ is the conjugate of the bottom eigenvector of $\Gamma_{kl}=\langle S_{kt}f,S_{lt}f\rangle$) and showed a spurious violation,
  which disappeared after the fix.

These numerics only confirm the combinatorics and the inequalities at small sizes. The bound in B9 is astronomically larger than the
observed ratios, so they say nothing about sharpness.

## 9. Comparison with the given statements

The reconstruction proves L-B0, L-B6, L-B7, L-B8(b), L-B10 and Theorem B9 exactly as stated. B9 has the same constant
$(1+n(n+1))^L(1+8\cdot64^n/\mu)$, obtained here from $X=1+n(n+1)$ and $Y=(n+1)64^n\kappa^2$. The differences:

1. L-B8(a) is false with "$n+1$ frequencies"; with N93's convention (order $\le n$) it is true. Only its inhomogeneous form is used, and
   that is the second part of L-B10.
2. (S) is stronger than needed (no $Q\ge16n^2$, no $(1-\rho)^{-L}\le e$).
3. The phrase "L-B10 is used once" is accurate for its cost: the factor $64^n$ appears once, in $Y$. The lemma itself is applied once per
   level, with $K=4$, $t_j=\rho d_j/4$, $T_j=\rho d_j$.
