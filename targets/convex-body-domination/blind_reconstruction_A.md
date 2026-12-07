# Blind reconstruction A (level 1) — claims A1, A2 of `blind_statements_A.md`

**Status (FINAL, t ≈ 2:00):** A1 **VALID** (order and constants; my constants are
stronger than the claimed ones: $\gamma^{1,1}_n(S)\ge n/5$, $\gamma^{1,1}_n(H)\ge 0.122\,n$, and
$c_\sigma(S)=(\sigma-1)/(5\sigma-3)$, $c_\sigma(H)=0.61(\sigma-1)/(5\sigma-3)$). A2 **VALID** (order and constants:
$\gamma^{\rm pw}_n(S)\ge\sqrt n/5$, $\gamma^{\rm pw}_n(H)\ge 0.122\sqrt n$). Level 1 (statements only).

Read: `targets/ROLES.md`, `blind_statements_A.md`, `NOTE.md` §§1–5 only, P114 (`data/src/P114/main.tex`, Theorems 3.4, 3.7).
Not opened: `constructor_A.md`, `NOTE.md` §6, any `audit_*` file, `blind_statements_B.md`, `code_A/`. Consequently no
comparison with the written proof was possible (the blindness rule forbids opening it); the comparison is left to the
coordinator. My code: `code_blindA/` (three small scripts, single process).

Definitions: exactly those of `NOTE.md` §2 (they coincide with the ones restated in `blind_statements_A.md`). Intervals in
sparse families are arbitrary (not necessarily dyadic); all bounds below are for arbitrary intervals.

---

## 0. Summary

| claim | order | explicit constants | verdict |
|---|---|---|---|
| A1, $T=S$ | linear in $n$, proved | $(1,1)$: $\gamma^{1,1}_n(S)\ge n/5$ ($\ge n/8.6$ claimed); general: $c_\sigma=(\sigma-1)/(5\sigma-3)$ | VALID |
| A1, $T=H$ | linear in $n$, proved | $(1,1)$: $\gamma^{1,1}_n(H)\ge \tfrac45\lambda_H n=0.12205\,n$ ($\ge0.049n$ claimed); general: $c_\sigma=4\lambda_H(\sigma-1)/(5\sigma-3)$ | VALID |
| A2, $T=S$ | $\sqrt n$, proved | $\gamma^{\rm pw}_n(S)\ge n/(2+3\sqrt n)\ge\sqrt n/5$ ($\ge\sqrt n/8.2$ claimed) | VALID |
| A2, $T=H$ | $\sqrt n$, proved | $\gamma^{\rm pw}_n(H)\ge \lambda_H n/(\tfrac12+\tfrac34\sqrt n)\ge0.12205\sqrt n$ ($\ge0.051\sqrt n$ claimed) | VALID |

Here $\lambda_H=0.1525655379\ldots$ is an explicit constant (§3.2, exact series in trigamma values). The claimed
explicit inequalities therefore all follow from mine; I did **not** reproduce the specific derivation that gives the
numbers 8.6, 0.049, 8.2, 0.051 (I could not see it), only stronger bounds by my own test functions.

**Key idea.** Put $n$ coordinates at $n$ widely separated dyadic scales $P_j=2^{-Kj}$, each coordinate a periodic
pattern $(f_j,g_j)=(U,V)(x/P_j)\mathbf 1_{[0,1)}$ with $U V\equiv0$ (pointwise orthogonal pair, $g_j\approx Tf_j$),
mean zero, and $U=V=0$ on the last eighth of each period ("carry-free"). Then $\Lambda(f,g)=\sum_j\Lambda(f_j,g_j)\approx
n\lambda_T$, while for every interval $Q$ the coordinates split into: *coarse* ones (constant on $Q$ up to one jump
point, contributing at most one cross term $\le\kappa$, because of $UV=0$ and carry-freeness), at most one *active* one
($\le\kappa$), and *fine* ones, which on $Q$ are almost uncorrelated, so their convex bodies lie in a Euclidean ball of
radius $\approx\frac12$ (Gram matrix $\approx\frac14 I$) and contribute $\le\frac14$ — independently of $n$. For forms this
gives $\int\sup_{Q\ni x}\langle\!\langle f\rangle\!\rangle_Q\cdot\langle\!\langle g\rangle\!\rangle_Q\,dx\le\frac54$
against $\Lambda\approx n\lambda_T$; for pointwise domination the dual test pairs $|g(x)\cdot f(y)|$, whose fine part is a
sum of $|F|$ uncorrelated terms, hence of size $\sqrt n/4$ (Khintchine-type gain $\sqrt n$ instead of $n$).

---

## 1. Two reduction lemmas

Notation: $a_Q:=\langle\!\langle f\rangle\!\rangle_{L^r(Q)}\cdot\langle\!\langle g\rangle\!\rangle_{L^s(Q)}$,
$A_Q:=\frac1{|Q|^2}\int_Q\int_Q|g(x)\cdot f(y)|\,dx\,dy$, and for an interval $Q$, $\langle\cdot\rangle_Q$ is the average.

**Lemma 1.1 (forms).** For $f,g\in L^\infty_c(\mathbb R;\mathbb R^n)$ let $M(x)=\sup\{a_Q: Q\ni x \text{ an interval}\}$. If
$(\mathrm F^{r,s}_n)(C,\eta)$ holds then $|\Lambda(f,g)|\le (C/\eta)\int_{\mathbb R}M$. Hence
$\gamma^{r,s}_n(T)\ge|\Lambda(f,g)|/\int M$.

*Proof.* Take the $\eta$-sparse $\mathcal S$ given by the hypothesis, with disjoint $E_Q\subset Q$, $|E_Q|\ge\eta|Q|$. Then
$|\Lambda(f,g)|\le C\sum_{Q}|Q|a_Q\le C\eta^{-1}\sum_Q\int_{E_Q}a_Q\,dx\le C\eta^{-1}\sum_Q\int_{E_Q}M\le C\eta^{-1}\int M$.
($M$ is lower semicontinuous since $a_Q$ depends continuously on the endpoints of $Q$ for bounded $f,g$, so measurable.) $\square$

**Lemma 1.2 (pointwise).** For $f,g$ as above let $M_{\rm pw}(z)=\sup\{A_Q:Q\ni z\}$. If $(\mathrm{PW}_n)(C,\eta)$ holds then
$|\Lambda(f,g)|\le(C/\eta)\int M_{\rm pw}$. Hence $\gamma^{\rm pw}_n(T)\ge|\Lambda(f,g)|/\int M_{\rm pw}$.

*Proof.* For a symmetric compact convex $K$, $v\in K$ implies $|\theta\cdot v|\le h_K(\theta)$; support functions add under
Minkowski sums (for countable sums, of convergent series, also after closure), and $h_{\langle\!\langle f\rangle\!\rangle_Q}(\theta)=\langle|\theta\cdot f|\rangle_Q$.
With $\theta=g(x)$: $|g(x)\cdot Tf(x)|\le C\sum_{Q\in\mathcal S}\mathbf 1_Q(x)\langle|g(x)\cdot f|\rangle_Q$ a.e. Integrating,
$|\Lambda(f,g)|=|\int g\cdot Tf|\le C\sum_Q\int_Q\langle|g(x)\cdot f|\rangle_Q\,dx=C\sum_Q|Q|A_Q$, and conclude as in Lemma 1.1. $\square$

**Scaling remark.** If $f,g$ vanish off $[0,1)$ and $Q'=Q\cap[0,1)\neq\emptyset$, then $a_Q\le(|Q'|/|Q|)^{\sigma}a_{Q'}$,
$\sigma=\frac1r+\frac1s$, and $A_Q=(|Q'|/|Q|)^2A_{Q'}$. (For admissible $\varphi$ on $Q$, $\varphi'=(|Q'|/|Q|)^{1/r'}\varphi$ is
admissible on $Q'$ and $\langle\varphi f\rangle_Q=(|Q'|/|Q|)^{1/r}\langle\varphi' f\rangle_{Q'}$.)

*Remark (why $\sigma>1$; not needed for the proofs).* For $\sigma\le1$ and $f,g$ supported in $Q_0=[0,1)$, the
$\tfrac12$-sparse family $Q_k=[0,2^k)$ gives $\sum_k|Q_k|a_{Q_k}=\sum_k2^{k(1-\sigma)}a_{Q_0}=\infty$ unless $a_{Q_0}=0$, and
$a_{Q_0}=0$ forces the ranges of $f$ and $g$ to span orthogonal subspaces, hence $\Lambda(f,g)=0$. So, if infinite right-hand
sides are admitted, $(\mathrm F^{r,s}_n)$ is vacuous for $\sigma\le1$, and some degeneration $c_\sigma\to0$ as
$\sigma\downarrow1$ is to be expected; below it comes from $\int_0^\infty(1+t)^{-\sigma}dt=1/(\sigma-1)$.

---

## 2. The test functions

**Profiles.** A *profile* is a pair $(U,V)$ of 1-periodic functions with
- (P1) $U,V$ take values in $\{-1,0,1\}$ and are constant on each $[i/8,(i+1)/8)$;
- (P2) $UV\equiv0$;
- (P3) $\int_0^1U=\int_0^1V=0$ and the (periodic) primitives $W_U(t)=\int_0^tU$, $W_V$ have oscillation $\le 1/8$;
- (P4) $U=V=0$ on $[7/8,1)$;
- (P5) $\int_0^1U^2=\int_0^1V^2=\frac14$, and the primitives of $U^2-\frac14$, $V^2-\frac14$ have oscillation $\le\frac3{16}$.

Two profiles (values on the eighths $0,\dots,7$):
- *Haar profile* (used for $S$): $U_S=(1,-1,0,0,0,0,0,0)$, $V_S=(0,0,1,-1,0,0,0,0)$;
- *interleaved profile* (used for $H$): $U_H=(1,0,-1,0,0,0,0,0)$, $V_H=(0,1,0,-1,0,0,0,0)$.

Both satisfy (P1)–(P5): (P1), (P2), (P4) and the means are read off; $W_{U_S}$, $W_{V_S}$, $W_{U_H}$, $W_{V_H}$ all have range
$[0,\frac18]$; the primitives of $U^2-\frac14$ have ranges $[0,\frac3{16}]$ ($U_S$), $[-\frac1{16},\frac18]$ ($V_S$),
$[0,\frac5{32}]$ ($U_H$), $[-\frac1{32},\frac18]$ ($V_H$).

**Construction.** Fix $n\ge1$, an integer $K\ge8$, $P_j=2^{-Kj}$ ($1\le j\le n$), and
$$f_j(x)=U(x/P_j)\mathbf 1_{[0,1)}(x),\quad g_j(x)=V(x/P_j)\mathbf 1_{[0,1)}(x),\quad f=\sum_j f_je_j,\ g=\sum_j g_je_j .$$
Let $\Gamma_j=(P_j/8)\mathbb Z$. Then $f_j,g_j$ are constant on each component of $\mathbb R\setminus\Gamma_j$ (note
$0,1\in\Gamma_j$), and for $j<j'$: $P_j/8=2^{K(j'-j)-3}P_{j'}$, so $\Gamma_j\subset P_{j'}\mathbb Z\subset\Gamma_{j'}$.

---

## 3. Operator side

### 3.1 Sibling shift $S$ (Haar profile): $\Lambda_S(f,g)=n/4$ exactly
With $H_J=|J|^{1/2}h_J=\mathbf 1_{J_-}-\mathbf 1_{J_+}$ we have $SH_J=H_{J^s}$. For each cell $[c,c+P_j)$, $c\in P_j\mathbb Z\cap[0,1)$,
the interval $J=[c,c+P_j/4)$ is dyadic with sibling $J^s=[c+P_j/4,c+P_j/2)$, and $f_j=\sum_cH_{[c,c+P_j/4)}$ (finite sum),
$Sf_j=\sum_cH_{[c+P_j/4,c+P_j/2)}=g_j$. Hence $\langle Sf_j,g_j\rangle=\|g_j\|_2^2=\frac14$ and $\Lambda_S(f,g)=\frac n4$. $\lambda_S:=\frac14$.

### 3.2 Hilbert transform $H$ (interleaved profile): $\Lambda_H(f,g)\ge n(\lambda_H-0.12\cdot2^{-K})$
Let $\lambda_H:=\langle H_{\rm per}U_H,V_H\rangle_{L^2(0,1)}=\int_0^1\!\!\int_0^1U_H(y)V_H(x)\cot(\pi(x-y))\,dy\,dx$ (absolutely
convergent: $\mathrm{supp}\,U_H$ and $\mathrm{supp}\,V_H$ are unions of intervals meeting only at endpoints, so
$|U_H(y)V_H(x)|/|x-y|$ has only $\log$-integrable singularities; on the support $|x-y|\le\frac12$).
With $\omega=e^{-2\pi i/8}$, $A_k=\sum_iu_i\omega^{ki}$, $B_k=\sum_iv_i\omega^{ki}$, $\hat U(k)=(1-\omega^k)A_k/(2\pi ik)$ and the
multiplier $-i\,\mathrm{sgn}\,k$ of $H_{\rm per}$,
$$\lambda_H=\sum_{k\ge1}\frac{|1-\omega^k|^2\,\mathrm{Im}(A_k\overline{B_k})}{2\pi^2k^2}=\sum_{r=1}^8\frac{|1-\omega^r|^2\,\mathrm{Im}(A_r\overline{B_r})}{2\pi^2}\cdot\frac{\psi_1(r/8)}{64}=0.1525655379\ldots$$
($\psi_1$ = trigamma; `code_blindA/lambda_H.py`, 30 digits). (For the Haar profile the same formula gives $-0.0267$, which is
why a different profile is used for $H$; the sparse side below works for any profile with (P1)–(P5).)

*Finite-volume error.* With $N=1/P_j$ and $c_m=\int_0^1\!\int_0^1U(Y)V(X)\frac{dX\,dY}{X-Y+m}$, substitution gives
$\langle Hf_j,g_j\rangle=\frac1\pi\int\!\!\int\frac{f_j(y)g_j(x)}{x-y}=\frac{P_j}{\pi}\sum_{|m|<N}(N-|m|)c_m$, while
$\sum_{m\in\mathbb Z}c_m=\pi\lambda_H$ (symmetric summation: $\sum_{1\le|m|\le M}(t+m)^{-1}\to\pi\cot\pi t-\frac1t$ uniformly
on $|t|\le\frac12$, which contains $x-y$ on the support, and $c_0$ converges absolutely). For $|m|\ge2$, expanding $\frac1{m+t}=\frac1m-\frac t{m^2}+\frac{t^2}{m^2(m+t)}$ and using
$\int U=\int V=0$ (which kills the first two terms) gives $|c_m|\le\frac{(1/16)(1/4)}{m^2(|m|-1/2)}\le\frac1{48|m|^3}$; also
$|c_{\pm1}|\le\frac18$. Hence
$$|\langle Hf_j,g_j\rangle-\lambda_H|\le\tfrac1\pi\textstyle\sum_{|m|\ge N}|c_m|+\tfrac{P_j}{\pi}\sum_{0<|m|<N}|m||c_m|\le0.12\,P_j .$$
(Direct numerical evaluation: $\langle Hf_j,g_j\rangle-\lambda_H\approx-6.7\cdot10^{-4}P_j$.) Summing, $\Lambda_H(f,g)\ge n\lambda_H-0.12\sum_jP_j\ge n(\lambda_H-0.12\cdot2^{-K})$.

---

## 4. Sparse side (operator independent; any profile with (P1)–(P5))

**Lemma 4.1 (one cross term per point).** For $p\in\mathbb R$ put $\chi_j(p)=(f_j(p^-)g_j(p^+),\,f_j(p^+)g_j(p^-))$. Then
(i) at most one entry of $\chi_j(p)$ is nonzero, and it has modulus $1$; (ii) at most one $j\in\{1,\dots,n\}$ has $\chi_j(p)\ne0$.

*Proof.* (i) If $f_j(p^-)g_j(p^+)\ne0$ then $f_j(p^-)\ne0$, so $g_j(p^-)=0$ by (P2). (ii) If $f_j,g_j$ are both continuous at
$p$, $\chi_j(p)=0$ by (P2); so $\chi_j(p)\ne0$ forces $p\in\Gamma_j$. If $p\in P_j\mathbb Z$, then $f_j(p^-)=g_j(p^-)=0$:
for $p\in(0,1]$ by (P4) (the left neighbourhood lies in the last eighth of a period), and for $p\le0$ or $p>1$ because
$f_j=g_j=0$ off $[0,1)$; so $\chi_j(p)=0$. Thus $\chi_j(p)\ne0\Rightarrow p\in\Gamma_j\setminus P_j\mathbb Z$. If also $j<j'$,
then $p\in\Gamma_j\subset P_{j'}\mathbb Z$, so $\chi_{j'}(p)=0$. $\square$

**Lemma 4.2 (fine coordinates are almost orthonormal).** Let $Q$ be an interval and $F=\{j:P_j\le2^{-K/2}|Q|\}$ (a final
segment $\{j_F,\dots,n\}$). Let $G^f=(\langle f_jf_k\rangle_Q)_{j,k\in F}$, $G^g$ likewise. Then
$G^f_{jj}\le\frac14+\frac3{16}\frac{P_j}{|Q|}$, $|G^f_{jk}|\le\frac{P_{\max(j,k)}}{4|Q|}$ ($j\ne k$), the same for $G^g$, and
$$\|G^f\|,\ \|G^g\|\le\tfrac14(1+2^{-K/2}),\qquad \mathrm{tr}(G^gG^f)\le\tfrac{|F|}{16}(1+2^{-K/2})^3 .$$

*Proof.* Diagonal: with $Q\cap[0,1)=(a,b)$, $\int_Qf_j^2=P_j\int_{a/P_j}^{b/P_j}U^2=\frac{b-a}4+P_j[W(b/P_j)-W(a/P_j)]$, $W$ the
primitive of $U^2-\frac14$; by (P5) this is $\le\frac{|Q|}4+\frac3{16}P_j$. Off-diagonal, $j<k$: $f_j$ is constant ($=c_I$,
$|c_I|\le1$) on each component $I$ of $\mathbb R\setminus\Gamma_j$, and $\Gamma_j\subset P_k\mathbb Z$, so each $I$ is either a
union of whole periods of $f_k$ inside $[0,1)$ or disjoint from $[0,1)$; in both cases $\int_If_k=0$. Hence
$\int_Qf_jf_k=\sum_Ic_I\int_{I\cap Q}f_k$ only receives contributions from the at most two $I$ containing an endpoint of $Q$,
each bounded by $P_k\,\mathrm{osc}\,W_U\le P_k/8$ by (P3). So $|G^f_{jk}|\le P_k/(4|Q|)$. Norm (Schur test): for $j\in F$ write
$m=j-j_F$, so $P_j\le2^{-Km}2^{-K/2}|Q|$; then
$\sum_k|G_{jk}|\le\frac14+2^{-K/2}\big[\frac3{16}2^{-Km}+\frac m42^{-Km}+\frac{2^{-K(m+1)}}{4(1-2^{-K})}\big]\le\frac14+\frac142^{-K/2}$
for $K\ge8$ (the bracket is $\le\frac3{16}+10^{-3}$ for $m=0$ and $\le2^{-8}$ for $m\ge1$). Trace:
$\mathrm{tr}(G^gG^f)\le\sum_jG^g_{jj}G^f_{jj}+\sum_{j\ne k}|G^g_{jk}||G^f_{jk}|\le\frac{|F|}{16}(1+2^{-K/2})^2+2\sum_{m\ge1}m\big(\tfrac{2^{-Km-K/2}}4\big)^2$,
and the last sum is $\le2^{-3K}/4\le\frac{|F|}{16}2^{-K/2}$. $\square$

**Proposition 4.3 (uniform bounds).** Let $r,s\in[1,2]$, $\kappa=\kappa_{r,s}=\max_{\mu\in[0,1]}\mu^{1/r}(1-\mu)^{1/s}$
($\kappa_{1,1}=\frac14$; always $\kappa\le\frac12$ since $1/r,1/s\ge\frac12$), $\varepsilon=2^{-K/2}$. For every interval $Q$:
$$\text{(a)}\ a_Q\le2\kappa+\tfrac14(1+\varepsilon);\qquad \text{(b)}\ A_Q\le\tfrac12+\tfrac{\sqrt n}4(1+\varepsilon)^{3/2}.$$
If moreover $|Q\cap[0,1)|\ge2^{K/2}P_1=\varepsilon$, then with $Q'=Q\cap[0,1)$:
$$\text{(c)}\ a_Q\le(|Q'|/|Q|)^\sigma\tfrac14(1+\varepsilon);\qquad\text{(d)}\ A_Q\le(|Q'|/|Q|)^2\tfrac{\sqrt n}4(1+\varepsilon)^{3/2}.$$

*Proof.* Split the indices: $C=\{j:P_j\ge8|Q|\}$, $F$ as in Lemma 4.2, $A$ the rest. $A$ has at most one element: its
$P_j$ lie in $(2^{-K/2}|Q|,8|Q|)$, an interval of ratio $2^{K/2+3}\le2^K$, while consecutive $P_j$ differ by the factor $2^K$.

*Coarse block.* If $C\neq\emptyset$ let $j^*=\max C$. As $|Q|\le P_{j^*}/8$, the interior of $Q$ contains at most one point of
$\Gamma_{j^*}\supset\Gamma_j$ ($j\in C$). If none, all $f_j,g_j$ ($j\in C$) are constant on $Q$ and their products vanish by
(P2). If one, $p$, split $Q=Q_L\cup Q_R$ at $p$, $\lambda=|Q_L|/|Q|$; $f_j=f_j(p^-)$ on $Q_L$, $=f_j(p^+)$ on $Q_R$, same for $g_j$.

(a): for admissible $\varphi,\psi$ (i.e. $\langle|\varphi|^{r'}\rangle_Q\le1$, $\langle|\psi|^{s'}\rangle_Q\le1$), $a=\langle\varphi f\rangle_Q$,
$b=\langle\psi g\rangle_Q$, put $\alpha_{L}=\langle\varphi\mathbf 1_{Q_L}\rangle_Q$ etc. Using (P2),
$\sum_{j\in C}a_jb_j=\alpha_L\beta_R\sum_{C}f_j(p^-)g_j(p^+)+\alpha_R\beta_L\sum_Cf_j(p^+)g_j(p^-)$; by Lemma 4.1 at most one of
these products is nonzero, and it has modulus $1$; by Hölder $|\alpha_L|\le\lambda^{1/r}$, $|\beta_R|\le(1-\lambda)^{1/s}$, $|\alpha_R|\le(1-\lambda)^{1/r}$,
$|\beta_L|\le\lambda^{1/s}$. So $|\sum_Ca_jb_j|\le\kappa$.
(b): $\sum_{j\in C}g_j(x)f_j(y)=0$ if $x,y$ lie on the same side of $p$ (by (P2)); by Lemma 4.1 it has modulus $\le1$ on one of
the rectangles $Q_R\times Q_L$, $Q_L\times Q_R$ and vanishes on the other. Its average over $Q\times Q$ is $\le\lambda(1-\lambda)\le\frac14$.

*Active block* ($j\in A$). With $\mu=|Q\cap\{f_j\ne0\}|/|Q|$, $\nu=|Q\cap\{g_j\ne0\}|/|Q|$, $\mu+\nu\le1$ by (P2):
$|a_jb_j|\le\langle|f_j|^r\rangle_Q^{1/r}\langle|g_j|^s\rangle_Q^{1/s}=\mu^{1/r}\nu^{1/s}\le\kappa$, and the average of $|g_j(x)f_j(y)|$ is $\nu\mu\le\frac14$.

*Fine block.* (a): $|a_F|=\sup_{|\theta|=1}\langle\varphi\,\theta\cdot f_F\rangle_Q\le\sup_\theta\langle|\theta\cdot f_F|^r\rangle_Q^{1/r}\le\sup_\theta\langle|\theta\cdot f_F|^2\rangle_Q^{1/2}=\|G^f\|^{1/2}$
(here $r\le2$ is used), likewise $|b_F|\le\|G^g\|^{1/2}$; so $|a_F\cdot b_F|\le\frac14(1+\varepsilon)$ by Lemma 4.2.
(b): by Cauchy–Schwarz the average of $|\sum_Fg_j(x)f_j(y)|$ is $\le(\mathrm{tr}\,G^gG^f)^{1/2}\le\frac{\sqrt{|F|}}4(1+\varepsilon)^{3/2}$.

Adding the three blocks gives (a), (b). For (c), (d): by the scaling remark it suffices to bound $a_{Q'}$, $A_{Q'}$; since
$P_j\le P_1\le2^{-K/2}|Q'|$ for all $j$, the blocks $C$, $A$ are empty for $Q'$ and only the fine bound remains. $\square$

**Corollary 4.4 (integrals).** With $\delta=\varepsilon=2^{-K/2}$:
$$\int_{\mathbb R}M\le\Big(2\kappa+\tfrac{1+\varepsilon}4\Big)+\frac{2}{\sigma-1}\Big(\tfrac{1+\varepsilon}4+\delta\big(2\kappa+\tfrac12\big)\Big)\xrightarrow[K\to\infty]{}2\kappa+\tfrac14+\frac1{2(\sigma-1)}=:B_{r,s},$$
$$\int_{\mathbb R}M_{\rm pw}\le\Big(\tfrac12+\tfrac{\sqrt n}4(1+\varepsilon)^{\frac32}\Big)+2\Big(\tfrac{\sqrt n}4(1+\varepsilon)^{\frac32}+\delta\big(\tfrac12+\tfrac{\sqrt n}2\big)\Big)\xrightarrow[K\to\infty]{}\tfrac12+\tfrac34\sqrt n .$$

*Proof.* On $[0,1)$ use 4.3(a),(b). For $x=-t<0$, any $Q\ni x$ with $Q'=Q\cap[0,1)\ne\emptyset$ satisfies $|Q|\ge t+|Q'|$,
$|Q'|\le1$. If $|Q'|\ge\delta$, 4.3(c) gives $a_Q\le(\frac{|Q'|}{|Q'|+t})^\sigma\frac{1+\varepsilon}4\le(1+t)^{-\sigma}\frac{1+\varepsilon}4$; if
$|Q'|<\delta$, the scaling remark and 4.3(a) give $a_Q\le(\frac\delta{\delta+t})^\sigma(2\kappa+\frac12)$. Integrate in $t$
($\int_0^\infty(1+t)^{-\sigma}=\int_0^\infty(\frac\delta{\delta+t})^\sigma/\delta=\frac1{\sigma-1}$); the same for $x=1+t$. Identically for
$M_{\rm pw}$ with exponent $2$. $\square$

---

## 5. Conclusions

Since $\gamma$ does not depend on $K$, Lemmas 1.1/1.2, §3 and Corollary 4.4 give, letting $K\to\infty$ ($n$ fixed):

**A1.** For $T\in\{S,H\}$, $r,s\in[1,2]$, $\sigma>1$:
$\gamma^{r,s}_n(T)\ge\dfrac{n\,\lambda_T}{2\kappa_{r,s}+\frac14+\frac1{2(\sigma-1)}}\ge\dfrac{4\lambda_T(\sigma-1)}{5\sigma-3}\,n$
(using $\kappa\le\frac12$), with $\lambda_S=\frac14$, $\lambda_H=0.152565\ldots$. So $c_\sigma(S)=\frac{\sigma-1}{5\sigma-3}$,
$c_\sigma(H)=\frac{0.6102(\sigma-1)}{5\sigma-3}$, depending only on $\sigma$. For $r=s=1$ ($\kappa=\frac14$, $B=\frac54$):
$$\gamma^{1,1}_n(S)\ge\tfrac n5\ \ (\ge n/8.6),\qquad\gamma^{1,1}_n(H)\ge\tfrac45\lambda_Hn=0.12205\,n\ \ (\ge0.049\,n).$$
Both $S$ and $H$ have scalar pointwise sparse bounds with absolute constants (P114 Theorem 3.4 with $N=d=1$ for $H$, a
smooth Calderón–Zygmund operator; P114 Theorem 3.7 for $S$: $S/2=\sum_PT_P$, $T_Pf=\frac12\sum_{J\in\mathrm{ch}P}\langle f,h_J\rangle h_{J^s}$,
is a big Haar shift of complexity 1 — kernel supported on $P\times P$, constant on products of grandchildren, bounded by
$|P|^{-1}$, $T_P\mathbf 1_P=T_P^*\mathbf 1_P=0$ — and splits into two 1-separated shifts; pointwise bounds imply $(1,1)$ form
bounds for $n=1$). Hence the parenthetical statement of A1 holds.

**A2.** $\gamma^{\rm pw}_n(T)\ge\dfrac{n\lambda_T}{\frac12+\frac34\sqrt n}=\dfrac{\lambda_T\sqrt n}{\frac34+\frac1{2\sqrt n}}\ge\tfrac45\lambda_T\sqrt n$, i.e.
$$\gamma^{\rm pw}_n(S)\ge\tfrac{n}{2+3\sqrt n}\ge\tfrac{\sqrt n}5\ \ (\ge\sqrt n/8.2),\qquad\gamma^{\rm pw}_n(H)\ge0.12205\sqrt n\ \ (\ge0.051\sqrt n),$$
for every $n\ge1$ (asymptotically $\sqrt n/3$ and $0.2034\sqrt n$).

---

## 6. Numerical evidence (not proof)

- `code_blindA/lambda_H.py`: exact $\lambda_H$ and direct real-space $\langle Hf_j,g_j\rangle$ for periods $1/8,1/32,1/128$
  (error $\approx-6.7\cdot10^{-4}P$, consistent with §3.2).
- `code_blindA/sparse_side_n2.py` ($n=2$, all $\approx8.4\cdot10^6$ grid intervals, $K=6$, $P_1=1/8$): $\max_Qa_Q=0.320$ (Haar) /
  $0.333$ (interleaved), versus the proven $0.766$; $\int M\approx0.445$ (vs. $\frac54$); $\int M_{\rm pw}\approx0.515$
  (vs. $\frac12+\frac34\sqrt2\approx1.56$). The outside part is estimated from below (grid intervals only).
- `code_blindA/falsify_n34.py` ($n=3$, $K=6$; $n=4$, $K=4$; $\approx8000$ random and grid-centred intervals; zonotope
  vertices by dense direction sampling): $\max a_Q\le0.344$, $\max A_Q\le0.417$, below the proven bounds ($0.78$, $1.02$/$1.20$).
  ($K=4$ is outside the proof's range $K\ge8$; it is included only as a stress test.) All scripts run single-threaded
  (thread variables pinned to 1), each in under 25 s.

The numerics suggest the true values of $\int M$ are much smaller than my bounds (so the real constants are better);
nothing in the proof depends on them.

---

## 7. Points a reviewer should check (self-audit)

1. Lemma 4.1 needs (P4) (carry-freeness). Without it (e.g. the profile $U=\mathbf 1_{[0,1/4)}-\mathbf 1_{[1/2,3/4)}$ and its
   quarter shift) all finer coarse coordinates jump coherently at dyadic points ("carries") and a coarse interval can see
   up to $|C|$ cross terms; the proof would then need $K\gtrsim\log n$ and more work. With (P4) the bound is $n$-free.
2. The "active" block uses $K\ge6$; I take $K\ge8$ for the numerical slack in Lemma 4.2.
3. Mean zero (P3) is used twice: for the off-diagonal Gram entries (Lemma 4.2) and for the decay $c_m=O(|m|^{-3})$ (§3.2).
4. Only $r,s\le2$ is used, in the fine block ($L^r$ bodies inside the $L^2$ ellipsoid); $\sigma>1$ only in the integral
   outside $[0,1)$.
5. The test function $g$ in Lemma 1.2 is arbitrary; I use the same $g$ as for forms. $\eta$ may depend on $n$; it only
   enters through $C/\eta$.
