# Constructor A — random-sparse-zygmund (W001-Q5, N233)

Precise statement attacked: Question Q of `NOTE.md` §2 (normalized circle $\mathbb T=\mathbb R/\mathbb Z$, $\mu(\mathbb T)=1$;
$A=A_n$ uniform $N$-subset of $\{1,\dots,n\}$, $N=\lfloor n^p\rfloor$, $\frac12<p<1$; $\delta:=N/n\le n^{p-1}$).
Notation as in `NOTE.md`; in addition $\lambda(E,\Lambda):=\min\sigma(T_E^\Lambda)=1/C(E,\Lambda)$, $T^\Lambda_E$ the matrix
$(\hat\chi_E(\lambda'-\lambda))_{\lambda,\lambda'\in\Lambda}$ (acting on coefficient vectors $c$ with $\langle T c,c\rangle=\int_E|\sum c_\lambda e_\lambda|^2$),
$$c_J(m):=\tfrac m2\bigl(\tfrac m{28}\bigr)^{2J-2}\qquad(J\ge1,\ 0<m\le1),$$
which is nonincreasing in $J$ and nondecreasing in $m$. [ZU] = `paper/zygmund-union/main.tex` (FINAL, verified); [N93] = Nazarov,
Algebra i Analiz 5 (1993); [B89] = Bourgain, Acta Math. 162 (1989); [T95] = Talagrand, Acta Math. 175 (1995).

## Summary of claims

| # | Claim | Tag |
|---|---|---|
| A0.1–A0.4 | Reductions: Turán fallback for small $m$; uniformization lemma; Q ⟸ uniform bad-subspace count (BS) with prob. ≥0.991, Q ⟹ (BS) | [proved] (⟸ modulo [ZU, Prop. 3.4] = Nazarov's scheme from N93, and A1) |
| A0.5 | Bathtub: Q ⟺ Q for unions of $\le n-1$ arcs | [proved] |
| A1 | Large sets: w.p. ≥0.999, $\Lambda_q(A_n)\le C_q$ ($2<q<2/p$), hence $C(E,A_n)\le2$ if $\mu(\mathbb T\setminus E)\le(2C_q^2)^{-q/(q-2)}$ | [proved modulo B89/T95] |
| A2 | Arithmetic progressions in $A_n$; any admissible $F$ satisfies $F(m)\le\gamma_{\ell_2}^{-1}m^{2\ell_2-1}$, $\ell_2=\lceil\frac2{1-p}\rceil-1\ (\ge4)$ | [proved] |
| A3 | Local sparsity of $A_n$ in all residue classes (bounded clusters below scale $n^{1-p-\varepsilon}$; interval counts) | [proved] |
| A4.1–A4.2 | Periodized $k$-arc sets: on the A3 event, $C(E,A_n)\le2/c_s(\mu(E))$ whenever $k\le\kappa(\mu(E),n)$, $\kappa(m,n)\ge c(m)n^{1-p-\varepsilon}/\log n$; hence Q restricted to periodized $k$-arc sets holds for every $k$ (one event, prob. →1) | [proved] (uses only N93 Thm 1.4 via [ZU, Lemma 2.4]) |
| A4.3 | Sharp exponents, fixed $m$: for arcs $\asymp_p m^{-(2\ell_1-1)}$, for periodized arcs $\asymp_p m^{-(2\ell_2-1)}$ (when $j/(1-p)\notin\mathbb Z$) | [proved] |
| A4.4 | Periodized $k$-arc sets with $k\le c(m)n^{(3(1-p)-\varepsilon)/2}$ (Zygmund windows): $C\le4/c_*(m)$ | [proved modulo N93 Thm 3.6 and B89/T95] |
| A5 | Fourier-tail criterion: on A1∩A3, $C(E,A_n)\le2/c_s(\mu(E))$ if $\|\chi_E-\sigma_L\chi_E\|_2\le\theta_s(\mu(E))$ for some $L\le n^{1-p-\varepsilon}/s$; hence every fixed $E$ and every $L^1$-compact family; Fejér tail of $k$ arcs $\le3k/(\pi(L+1))$ | [proved modulo B89/T95] (tail lemma A5.3 [proved]) |
| A6 | General $E$: open. Equivalent small-ball form [proved]; obstacle analysis [heuristic]; missing lemma (ML), which is equivalent to Q; Conjecture B (bounded patterns) | [open] |
| A7 | Numerics ($n\le16000$): minima attained by periodized arcs on short progressions; small-eigenvalue counts behave like pattern counts | [numerical] |

---

## A0. Reductions

**Lemma A0.1 (elementary facts).** (a) $C(E,\Lambda)$ is nonincreasing in $E$, nondecreasing in $\Lambda$. (b) For $D\in\mathbb N$,
$F\subset\mathbb T$, $E=\{x:Dx\in F\}$, and finite $\Lambda$: with $\Lambda_\rho=\Lambda\cap(D\mathbb Z+\rho)$ and
$\Lambda'_\rho=(\Lambda_\rho-\rho)/D$, $\mu(E)=\mu(F)$ and $C(E,\Lambda)=\max_{\rho}C(F,\Lambda'_\rho)$.
(c) (Turán fallback) If $\#\Lambda\le J$ and $\mu(E)=m$, then $C(E,\Lambda)\le1/c_J(m)$.

*Proof.* (a), (b): [ZU, Lemma 2.1(a),(c)] and Step 0 of the proof of [ZU, Thm 1.5] (the Fourier coefficients of $\chi_E$ vanish off
$D\mathbb Z$, so the spaces $L^2_{\Lambda_\rho}$ are orthogonal for $\chi_E\,d\mu$, and $f=e_\rho\, g(D\cdot)$ maps $L^2_{\Lambda'_\rho}$ onto
$L^2_{\Lambda_\rho}$ isometrically with $\int_E|f|^2=\int_F|g|^2$). (c): [ZU, Lemma 2.4] (which is Nazarov's Turán lemma [N93, Thm 1.4]:
$\sum_k|c_k|\le(14/\mu(e))^{J-1}\sup_e|\sum_kc_ke_{\nu_k}|$, applied on $e=\{x\in E:|f|^2\le\frac2m\int_E|f|^2\}$) gives
$\int_E|f|^2\ge\frac m2(\frac m{28})^{2J-2}\|f\|^2$ for $J\ge3$ and larger constants for $J\le2$; since $c_J$ is nonincreasing in $J$, the bound
$c_J(m)$ holds for all $J\ge1$ and all $\Lambda$ with $\#\Lambda\le J$. ∎

**Lemma A0.2 (uniformization).** Let $\Phi:(0,1)\to[1,\infty)$, let $m_n\downarrow$ be a sequence with $m_n\to0$, and suppose that for every
$n\ge n_0$ there is an event $\Omega_n$ with $\mathbb P(\Omega_n)\ge0.99$ on which $C(E,A_n)\le\Phi(\mu(E))$ for all $E$ with
$\mu(E)\in[m_n,1)$. Put $N^\sharp(m):=\max(\{1\}\cup\{N_{n'}:n'\ge1,\ m_{n'}>m\})$ (finite, because $m_{n'}\to0$). Then Q holds with
$F(m):=\min\{1/\Phi(m),\,c_{N^\sharp(m)}(m)\}$ for $m<1$ and $F(1)=1$.

*Proof.* Let $n\ge n_0$, $\omega\in\Omega_n$, $\mu(E)=m<1$. If $m\ge m_n$, $C(E,A_n)\le\Phi(m)\le1/F(m)$. If $m<m_n$, then $n$ belongs to
$\{n':m_{n'}>m\}$, so $N_n\le N^\sharp(m)$ and by A0.1(c) $C(E,A_n)\le1/c_{N_n}(m)\le1/c_{N^\sharp(m)}(m)$. If $\mu(E)=1$, $C=1$. ∎

So small $m$ (relative to $n$) never matters; what matters is a bound uniform in $n$ for each fixed $m$ on a single event.

**Proposition A0.3 (Q and the bad-subspace count).** Consider the statement
(BS) *there are $N:(0,1)\to\mathbb Z_{\ge0}$, $K:(0,1)\to[1,\infty)$, $m_n\to0$ and $n_0$ such that for $n\ge n_0$, with probability
$\ge0.991$: for every $E$ with $\mu(E)\in[m_n,1)$, $\operatorname{rank}\mathbf 1_{[0,1/K(\mu(E)))}(T_E^{A_n})\le N(\mu(E))$.*
Then Q ⟹ (BS) (with probability 0.99 in place of 0.991, $N\equiv0$), and (BS) ⟹ Q.

*Proof.* Q ⟹ (BS): $T_E\ge F(\mu(E))$, take $N\equiv0$, $K=1/\min(F,1)$. (BS) ⟹ Q: let $\Omega'_n$ be the (BS) event and $\Omega''_n$
the event of Lemma A1 ($\mathbb P\ge0.999$ for $n\ge n_1$). On $\Omega'_n\cap\Omega''_n$ (probability $\ge0.99$), hypothesis (N1) of
[ZU, Prop. 3.4] holds with $\mu_*=1-(2C_q^2)^{-q/(q-2)}$, $K_*=2$ (Cor. A1.2), and (N2) holds for all $E'$ with $\mu(E')\in[m_n,1)$
(the two forms of (N2) are equivalent by the spectral theorem, [ZU, proof of Thm 1.7, "the two forms of (b)"]). The proof of
[ZU, Prop. 3.4] uses (N2) only for sets $E'$ with $\mu(E')=m/2$, $m=\mu(E)$ (it picks $E'\subset G_t$ with $\mu(E')=m/2$). Hence for
$2m_n\le m<\mu_*$: $C(E,A_n)\le\Phi(m):=2\mathcal W^{\lceil4\nu/m\rceil}$ with $\nu=\max\{1,N(m/2),\lceil1/(2(1-\mu_*))\rceil\}$,
$\mathcal W=(4A'''\nu^5/m^2)^{2\nu}(1+(\nu+1)K(m/2))$, which depends on $m$ only; for $m\ge\mu_*$, $C\le2$. Lemma A0.2 (with $2m_n$)
finishes. ∎

*Remark A0.4.* The probability level $0.99$ is arbitrary in all positive results below: the events used have probability $\to1$,
except the $\Lambda(q)$ event of A1, which has probability $\ge1-\eta$ with a constant $C_q(\eta)$ for any fixed $\eta>0$.

**Lemma A0.5 (bathtub: it suffices to take unions of $n-1$ arcs).** Let $\Lambda\subset[1,n]$ and $m\in(0,1)$. Then
$\sup\{C(E,\Lambda):\mu(E)=m\}=\sup\{C(E,\Lambda):E\in\mathcal A_{n-1},\ \mu(E)=m\}$. Hence Q is equivalent to Q with "every measurable $E$"
replaced by "every union $E$ of at most $n-1$ arcs".

*Proof.* "$\ge$" is trivial. Let $0\ne f\in L^2_\Lambda$ and $h=|f|^2$, a real trigonometric polynomial of degree $\le n-1$. If $h$ is
constant, $\int_E|f|^2=m\|f\|^2$ for every $E$ with $\mu(E)=m$. Otherwise every level set $\{h=t\}$ is finite (at most $2(n-1)$ points),
so $t\mapsto\mu\{h<t\}$ is continuous and there is $t_m$ with $\mu\{h<t_m\}=m$; by the bathtub principle
$\int_E h\ge\int_{\{h<t_m\}}h$ for every $E$ with $\mu(E)=m$; and $\{h<t_m\}$ is, up to finitely many points, a union of at most $n-1$ arcs
(the $\le2(n-1)$ zeros of $h-t_m$ cut $\mathbb T$ into $\le2(n-1)$ arcs on which $h-t_m$ has constant sign, and the signs alternate at
each sign change). Hence $\|f\|^2/\int_E|f|^2\le\sup_{E'\in\mathcal A_{n-1},\mu(E')=m}C(E',\Lambda)$; take the sup over $f$ and $E$. ∎
(This is the observation in [ZU, Thm 1.7] that for $\Lambda\subset[a,a+N]$ the extremal sets lie in $\mathcal A_N$.)

So the question is about unions of $k$ arcs with $k$ up to $n$; Sections A4–A5 reach $k\le n^{1-p-\varepsilon}$ unconditionally and
$k\le n^{3(1-p)/2-\varepsilon}$ conditionally, for all dilates.

## A1. Large sets (hypothesis (N1)) — via Bourgain's theorem

**Theorem (Bourgain [B89, Thm 1]; selector form [T95, Thm 1.1 and §2, (2.4)–(2.6)]).** Let $q>2$, let $\varphi_1,\dots,\varphi_n$ be
orthonormal in $L^2$ of a probability space with $\|\varphi_i\|_\infty\le1$, and let $\xi_1,\dots,\xi_n$ be i.i.d. $\{0,1\}$-valued with
$\mathbb E\xi_i=n^{2/q-1}$. Then $\mathbb E\sup\{\|\sum_i\xi_ia_i\varphi_i\|_{q}:\sum|a_i|^2\le1\}\le K(q)$, with $K(q)$ depending only on $q$.
(In [T95] the bound is stated for the Lorentz norm $\|\cdot\|_{q,1}\ge c_q\|\cdot\|_q$; real scalars suffice since complex
coefficients cost a factor $2$.) We apply it to $\varphi_i=e_i$ on $\mathbb T$.

**Lemma A1.1.** Fix $q\in(2,2/p)$. There are $C_q<\infty$ and $n_1$ such that for $n\ge n_1$, with probability $\ge0.999$,
$\Lambda_q(A_n):=\sup\{\|f\|_q/\|f\|_2:0\ne f\in L^2_{A_n}\}\le C_q$.

*Proof.* Let $S=\{i\le n:\xi_i=1\}$ with $\mathbb E\xi_i=n^{2/q-1}$. As $2/q-1>p-1$, $\mathbb E\#S=n^{2/q}\ge2N$ for $n\ge n_1$, and
$\mathbb P(\#S<N)\le\mathbb P(\#S<\frac12\mathbb E\#S)\le e^{-n^{2/q}/8}$ (Chernoff). Conditionally on $\#S=M$, $S$ is uniform among $M$-subsets;
choosing a uniform $N$-subset of $S$ when $M\ge N$ (and an independent uniform $N$-subset of $[n]$ otherwise) produces a uniform
$N$-subset $A$ of $[n]$ with $A\subset S$ on $\{\#S\ge N\}$. $\Lambda_q$ is monotone under inclusion. By Markov,
$\mathbb P(\Lambda_q(S)>2000\cdot2K(q))\le1/2000$. Hence $\mathbb P(\Lambda_q(A)>C_q)\le\frac1{2000}+e^{-n^{2/q}/8}\le0.001$ with $C_q=4000K(q)$. ∎

**Corollary A1.2.** If $\Lambda_q(\Lambda)\le C_q$ and $r:=q/(q-2)$, then for $\psi\in L^\infty$ and $f\in L^2_\Lambda$:
$|\int\psi|f|^2|\le C_q^2\|\psi\|_r\|f\|^2$. In particular $\int_{\mathbb T\setminus E}|f|^2\le C_q^2\mu(\mathbb T\setminus E)^{1-2/q}\|f\|^2$, and
$C(E,\Lambda)\le2$ whenever $\mu(\mathbb T\setminus E)\le(2C_q^2)^{-q/(q-2)}$. If moreover $|\psi|\le1$, then $\|\psi\|_r\le\|\psi\|_2^{2/r}$
(because $r\ge2$ as $q<4$). $\Lambda_q$ is inherited by subsets, and by the classes $\Lambda'_\rho$ of A0.1(b) ($\|e_\rho g(D\cdot)\|_q=\|g\|_q$).
*Proof.* Hölder with exponents $r$ and $q/2$; for $|\psi|\le1$, $\int|\psi|^r\le\int|\psi|^2$. ∎

(This is the "large sets" case recorded in the openness check; it is used only as (N1) and in A5.)

## A2. Progressions and necessary decay of $F$

Uniform-model facts: for a fixed $P\subset[n]$ with $\#P=t$, $\pi_t:=\mathbb P(P\subset A)=(N)_t/(n)_t$, and
(i) $\pi_t\le\delta^t$; (ii) $\pi_{t+u}\le\pi_t\pi_u$ (as $(N-i)/(n-i)$ decreases in $i$); (iii) $\pi_t\ge\delta^t/2$ for $N\ge2t^2$.

**Lemma A2.1.** (a) If $\ell\ge2$ and $\ell(1-p)<2$, then $\mathbb P(A_n$ contains an $\ell$-term AP$)\to1$.
(b) If $\ell\ge2$ and $\ell(1-p)<1$, then $\mathbb P(A_n\supset\{a,a+1,\dots,a+\ell-1\}$ for some $a)\to1$.

*Proof.* (a) Let $\mathcal P$ be the set of $\ell$-APs (as sets) in $[n]$ and $X=\sum_{P\in\mathcal P}\mathbf 1[P\subset A]$. Then
$\#\mathcal P\ge n^2/(8(\ell-1))$ for $n\ge4\ell$ (differences $d\le n/(2(\ell-1))$, each with $\ge n/2$ starting points), so
$\mathbb EX\ge n^2\delta^\ell/(16(\ell-1))\ge c_\ell n^{2-\ell(1-p)}\to\infty$ (as $\delta\ge n^{p-1}/2$). In $\mathbb EX^2=\sum_{P,P'}\pi_{\#(P\cup P')}$:
disjoint pairs give $\le(\mathbb EX)^2$ by (ii); $P=P'$ gives $\mathbb EX$; pairs with $2\le\#(P\cap P')\le\ell-1$: for given $P$ there are
$\le\ell^4$ such $P'$ (two common elements and their positions determine $P'$), each term $\le\delta^{\ell+1}$, total $\le\ell^4n^2\delta^{\ell+1}$;
pairs with one common element: $\le\ell\cdot\ell n$ such $P'$ per $P$, each term $\le\delta^{2\ell-1}$, total $\le\ell^2n^3\delta^{2\ell-1}$. Hence
$\operatorname{Var}X/(\mathbb EX)^2\le1/\mathbb EX+C_\ell\bigl(n^{-2}\delta^{1-\ell}+(n\delta)^{-1}\bigr)\to0$, because $n^2\delta^{\ell-1}\ge n^2\delta^\ell\to\infty$
and $n\delta=N\to\infty$; Chebyshev gives $\mathbb P(X=0)\to0$. (b) $Y=\#\{a:\{a,\dots,a+\ell-1\}\subset A\}$, $\mathbb EY\ge(n-\ell)\delta^\ell/2\ge cn^{1-\ell(1-p)}\to\infty$;
overlapping pairs: $\le2\ell$ per run, terms $\le\delta^{\ell+1}$; $\operatorname{Var}Y/(\mathbb EY)^2\le1/\mathbb EY+C\ell/(n\delta^{\ell-1})\to0$. ∎

**Lemma A2.2 (the progression polynomial).** If $\Lambda\supset\{a+jd:0\le j<\ell\}$ ($d\ge1$), $0<m<1$, $J=[-\frac m2,\frac m2]$ and
$E=\{x:dx\in J\}$, then $\mu(E)=m$ and
$$C(E,\Lambda)\ \ge\ \gamma_\ell\,m^{-(2\ell-1)},\qquad\gamma_\ell:=\frac{(2\ell-1)\binom{2\ell-2}{\ell-1}}{\pi^{2\ell-2}}.$$
*Proof.* $f=e_a(1-e_d)^{\ell-1}\in L^2_\Lambda$, $\|f\|^2=\binom{2\ell-2}{\ell-1}$, $|f(x)|=|2\sin\pi dx|^{\ell-1}$, and
$\int_E|f|^2=\int_J|2\sin\pi y|^{2\ell-2}dy\le\int_{-m/2}^{m/2}(2\pi|y|)^{2\ell-2}dy=\pi^{2\ell-2}m^{2\ell-1}/(2\ell-1)$
(the integrand $\chi_J(dx)|2\sin\pi dx|^{2\ell-2}$ is $g(dx)$ with $g$ 1-periodic, and $x\mapsto dx$ preserves $\mu$). ∎

**Corollary A2.3 (necessary decay).** Put $\ell_j:=\lceil j/(1-p)\rceil-1$ ($j=1,2$), the largest $\ell$ with $\ell(1-p)<j$. If $F$ satisfies Q
(or only its fixed-$m$ form Q$_{\rm w}$), then $F(m)\le\gamma_{\ell_2}^{-1}m^{2\ell_2-1}$ for every $m\in(0,1)$. For $\frac12<p<1$,
$\ell_2\ge4$, so $F(m)=O(m^7)$, and $2\ell_2-1\sim4/(1-p)\to\infty$ as $p\uparrow1$. For the restriction of Q to single arcs the same holds
with $\ell_1$ ($\ge2$). *Proof.* For fixed $m$ and large $n$ the events of Q and of Lemma A2.1(a) intersect; apply A2.2. ∎

## A3. Local sparsity of $A_n$

Fix $\varepsilon\in(0,\frac{1-p}2]$ and put $M:=\lfloor n^{1-p-\varepsilon}\rfloor$, $s:=\lceil4/\varepsilon\rceil$. For $D\ge1$, $y\in\mathbb Z$ and $J\ge1$ let
$P(D,y,J)=\{y+jD:0\le j<J\}$ (an AP segment of $J$ terms). Let $\Omega_n=\Omega^{(a)}_n\cap\Omega^{(b)}_n$, where
- $\Omega^{(a)}_n$: $\#(A\cap P(D,y,2M+1))\le s$ for all $D\ge1$, $y\in\mathbb Z$;
- $\Omega^{(b)}_n$: $\#(A\cap P(D,y,J))\le6\delta J+5\log_2n$ for all $D,J\ge1$, $y\in\mathbb Z$.

**Lemma A3.1.** $\mathbb P(\Omega_n^c)\le\frac{3^{s+1}}{(s+1)!}n^{-2}+n^{-2}$ for $n\ge2$. In particular $\mathbb P(\Omega_n)\to1$.

*Proof.* Both conditions concern $A\cap P$; if $A\cap P(D,y,J)\ne\emptyset$, it is contained in $P(D,y',J)$ with $y'=\min(A\cap P(D,y,J))\in[1,n]$;
and for $D\ge n$ every $A\cap P(D,y,J)$ has at most one element. So it suffices to take $D,y\in[1,n]$ (and $J\le n$, larger $J$ add nothing).
(a) $\#P(D,y,2M+1)\le2M+1\le3n^{1-p-\varepsilon}$, so $\mathbb P(\#(A\cap P)\ge s+1)\le\binom{2M+1}{s+1}\delta^{s+1}\le\frac{(3n^{-\varepsilon})^{s+1}}{(s+1)!}$;
union over $\le n^2$ pairs: $\le\frac{3^{s+1}}{(s+1)!}n^{2-\varepsilon(s+1)}\le\frac{3^{s+1}}{(s+1)!}n^{-2}$ as $\varepsilon(s+1)\ge4$.
(b) $X=\#(A\cap P)$ is hypergeometric with mean $\le\delta J$; by Hoeffding's comparison (sampling without replacement is dominated in
the convex order by sampling with replacement, Hoeffding 1963, Thm 4) $\mathbb Ee^{\lambda X}\le(1+\delta(e^\lambda-1))^{J}$, and the Chernoff
bound gives $\mathbb P(X\ge t)\le(e\delta J/t)^t\le(e/6)^t\le2^{-t}$ for $t\ge6\delta J$. With $t=6\delta J+5\log_2n$: $\le n^{-5}$; union over
$\le n^3$ triples: $\le n^{-2}$. ∎

**Consequences (rescaled classes).** On $\Omega_n$, for every $D\ge1$ and residue $\rho$, the rescaled class
$\Lambda=\Lambda'_\rho=(A\cap(D\mathbb Z+\rho)-\rho)/D$ satisfies
(a′) every $2M+1$ consecutive integers contain $\le s$ points of $\Lambda$;
(b′) every $J$ consecutive integers contain $\le6\delta J+5\log_2n$ points of $\Lambda$.
(c′) For $1\le L\le M/s$, the *clusters at scale $L$* (connected components of the graph on $\Lambda$ with edges $0<|\lambda-\lambda'|\le L$)
have at most $s$ points. Indeed a component has all consecutive gaps $\le L$ (no edge crosses a larger gap), so $s+1$ of its points
would lie in $sL+1\le M+1\le2M+1$ consecutive integers, contradicting (a′).

## A4. Periodized unions of $k$ arcs, uniformly in $n$

For $F\in\mathcal A_k$ (a union of at most $k$ arcs) and $r\ne0$, $|\hat\chi_F(r)|\le k/(\pi|r|)$ (each arc $I$ has
$|\hat\chi_I(r)|=|\sin(\pi r|I|)|/(\pi|r|)$). A *periodized $k$-arc set* is $E=\{x:Dx\in F\}$ with $D\ge1$, $F\in\mathcal A_k$.

**Lemma A4.0 (near/far splitting).** Let $\Lambda\subset\mathbb Z$ be finite, partitioned into clusters of at most $J$ points, let
$\mu(F)=m$, and let $X$ be the matrix with entries $\hat\chi_F(\lambda'-\lambda)$ for $\lambda,\lambda'$ in different clusters and $0$ otherwise.
Then $\lambda(F,\Lambda)\ge c_J(m)-\|X\|$, and $\|X\|\le\max_\lambda\sum_{\lambda'\not\sim\lambda}|\hat\chi_F(\lambda'-\lambda)|$ (Schur test).
*Proof.* $T^\Lambda_F=B+X$ with $B$ block diagonal; $\langle Bc,c\rangle=\sum_C\int_F|g_C|^2\ge\sum_Cc_{\#C}(m)\|g_C\|^2\ge c_J(m)\|c\|^2$ by A0.1(c);
the Schur test for the Hermitian matrix $X$ gives the bound on $\|X\|$. ∎

**Theorem A4.1.** Let $\varepsilon,M,s,\Omega_n$ be as in A3. For $m\in(0,1)$ and $n\ge2$ let
$$\kappa(m,n):=\max\Bigl\{k\ge1:\ s\Bigl\lceil\frac{16sk}{\pi c_s(m)}\Bigr\rceil\le M\ \text{ and }\ \frac{2k}\pi\Bigl(6\delta+\frac5M\Bigr)\log_2n\le\frac{c_s(m)}4\Bigr\}$$
($\max\emptyset:=0$). Then $\kappa(m,n)\ge\min\bigl\{\frac{\pi c_s(m)}{16s}(\frac Ms-1),\frac{\pi c_s(m)}{8(6\delta+5/M)\log_2n}\bigr\}-1$, so
$\kappa(m,n)\ge c(m,p,\varepsilon)\,n^{1-p-\varepsilon}/\log n$ for large $n$. On $\Omega_n$, for all $D\ge1$, $k\le\kappa(m,n)$ and $F\in\mathcal A_k$
with $\mu(F)=m$, the set $E=\{Dx\in F\}$ satisfies
$$C(E,A_n)\le2/c_s(m)=4\cdot28^{2s-2}m^{-(2s-1)}.$$

*Proof.* By A0.1(b) it suffices to show $\lambda(F,\Lambda)\ge c_s(m)/2$ for every rescaled class $\Lambda$ (each has properties (a′), (b′),
(c′)). Let $L=\lceil16sk/(\pi c_s(m))\rceil$, so $sL\le M$ and the clusters at scale $L$ have $\le s$ points; points of different clusters
are at distance $>L$. Fix $\lambda$ and consider $\lambda'>\lambda+L$ (the other side is symmetric). Split $(\lambda+L,\lambda+n)$ into the
shells $U_i=(\lambda+2^iL,\lambda+2^{i+1}L]$, $i\ge0$, each consisting of $2^iL$ consecutive integers; a point of $U_i$ contributes
$\le k/(\pi2^iL)$. If $2^iL\le2M+1$, $U_i$ contains $\le s$ points by (a′): total $\le\sum_is\,k/(\pi2^iL)\le2sk/(\pi L)$. If
$2M+1<2^iL<n$ (at most $\log_2n$ values of $i$; shells with $2^iL\ge n$ are empty since $\Lambda\subset[0,n)$), $U_i$ contains
$\le6\delta2^iL+5\log_2n$ points by (b′): total $\le\frac k\pi\sum_i(6\delta+\frac{5\log_2n}{2^iL})\le\frac k\pi(6\delta\log_2n+\frac{10\log_2n}{2M+1})$.
Adding both sides, $\|X\|\le\frac{4sk}{\pi L}+\frac{2k}\pi(6\delta+\frac5M)\log_2n\le\frac{c_s(m)}4+\frac{c_s(m)}4$, and Lemma A4.0 with $J=s$
gives $\lambda(F,\Lambda)\ge c_s(m)/2$. ∎

**Corollary A4.2 (Q for periodized $k$-arc sets, every $k$, one event).** Put
$N^\natural_k(m):=\max(\{1\}\cup\{N_{n'}:n'\ge2,\ \kappa(m,n')<k\})$ (finite, since $\kappa(m,n')\to\infty$) and
$F_k(m):=\min\{c_s(m)/2,\ c_{N^\natural_k(m)}(m)\}$. On $\Omega_n$, for every $k\ge1$ and every periodized $k$-arc set $E$ with
$0<\mu(E)<1$: $C(E,A_n)\le1/F_k(\mu(E))$. Since $\mathbb P(\Omega_n)\to1$, Q restricted to periodized $k$-arc sets holds for every $k$,
with $n_0$ independent of $k$. [proved] *Proof.* If $k\le\kappa(m,n)$ use A4.1; otherwise $N_n\le N^\natural_k(m)$ and A0.1(c). ∎

**Theorem A4.3 (fixed $m$: sharp exponents for arcs and periodized arcs).** For $j\in\{1,2\}$ let $\ell_j=\lceil\frac j{1-p}\rceil-1$ (largest
$\ell$ with $\ell(1-p)<j$) and $s_j=\min\{s:(s+1)(1-p)>j\}$; $s_j=\ell_j$ if $\frac j{1-p}\notin\mathbb Z$, and $s_j=\ell_j+1$ otherwise.
Fix $m\in(0,1)$. With probability $\to1$:
1. $C(E,A_n)\le2/c_{s_1}(m)$ for every arc $E$ with $\mu(E)\ge m$, and $C(E,A_n)\ge\gamma_{\ell_1}m^{-(2\ell_1-1)}$ for some arc with $\mu(E)=m$;
2. $C(E,A_n)\le2/c_{s_2}(m)$ for every $E=\{Dx\in I\}$ ($D\ge1$, $I$ an arc, $|I|\ge m$), and $C(E,A_n)\ge\gamma_{\ell_2}m^{-(2\ell_2-1)}$ for
some such $E$ with $\mu(E)=m$.

So when $j/(1-p)\notin\mathbb Z$ the worst constant over the class is, w.h.p., between $\gamma_\ell m^{-(2\ell-1)}$ and
$4\cdot28^{2\ell-2}m^{-(2\ell-1)}$, $\ell=\ell_j$: exponent $2\ell_1-1$ for arcs and $2\ell_2-1$ for periodized arcs. [proved]

*Proof.* Lower bounds: Lemma A2.1 ((b) for $j=1$, (a) for $j=2$) and Lemma A2.2. Upper bounds: by monotonicity take $|I|=m$. Let
$L_m=\lceil16s/(\pi c_{s_j}(m))\rceil$ (fixed) and let $\Omega^{(c_j)}_n$ be the event that every AP segment $P(D,y,s_jL_m+1)$ with $D=1$
(if $j=1$), resp. with any $D\ge1$ (if $j=2$), contains $\le s_j$ points of $A$. As in A3.1,
$\mathbb P((\Omega^{(c_j)}_n)^c)\le n^j\binom{s_jL_m+1}{s_j+1}\delta^{s_j+1}\le C_m n^{j-(s_j+1)(1-p)}\to0$. On $\Omega_n\cap\Omega^{(c_j)}_n$, for $n$ so
large that $L_m\le M/s$ and $\frac2\pi(6\delta+\frac5M)\log_2n\le\frac{c_{s_j}(m)}4$: the clusters at scale $L_m$ of each relevant class have
$\le s_j$ points (argument of (c′)), and the far-field bound of the proof of A4.1 with $k=1$, $L=L_m$ gives $\|X\|\le c_{s_j}(m)/2$. Lemma
A4.0 with $J=s_j$ finishes. ∎

For $\frac12<p<1$: $\ell_1\ge2$ and $\ell_2\ge4$; e.g. for $p\in(\frac12,\frac35)$ the exponents are $3$ (arcs) and $7$ (periodized arcs).
The worst periodized arcs are aligned with the longest progressions in $A_n$ (length $\ell_2$, and also $\ell_2+1$ with probability
bounded away from $0$ and $1$ when $\frac2{1-p}\in\mathbb Z$, e.g. $p=0.6$); this is what the numerics in A7 show.

**Theorem A4.4 (more arcs, via Zygmund windows).** [proved modulo N93 Thm 3.6 and B89/T95] Fix $\varepsilon\in(0,\frac{1-p}2]$ and
$q\in(2,\frac2p)$, $r=\frac q{q-2}$. Let $W=\lfloor n^{2(1-p)-\varepsilon}\rfloor$, $t=\lceil4/\varepsilon\rceil$, $R_0=2t-1$, and
$c_*(m)=\min\{m,\exp(-B_\rho/m^3):1\le\rho\le R_0\}$ with $B_\rho$ from [N93, Thm 3.6] (stated there as
$C(E,\Lambda)\le\exp\{B(\epsilon,R(\Lambda))\mu(E)^{-2-\epsilon}\}$ for every $\epsilon>0$ and every $\Lambda$ with $R(\Lambda)<\infty$; we use
$\epsilon=1$, as in [ZU, proof of Thm 1.3]). Let $\Gamma(m)=\frac3\pi\max\{4(1+R_0)/c_*(m)^2,\,(8C_q^2/c_*(m))^{r}\}$ and
$$\kappa'(m,n)=\max\Bigl\{k\ge1:\ \lceil k\Gamma(m)\rceil<W,\ \ \frac{2k}{\pi W}\bigl(6\delta\lceil k\Gamma(m)\rceil+5\log_2n\bigr)\le\frac{c_*(m)}8\Bigr\},$$
so $\kappa'(m,n)\ge c(m,p,\varepsilon,q)\,n^{(3(1-p)-\varepsilon)/2}$ for large $n$. Let $\Omega^Z_n$ be the event: for every $D\ge1$, every rescaled
class $\Lambda$ and every set $I$ of $W$ consecutive integers, $R(\Lambda\cap I)\le R_0$. Then $\mathbb P((\Omega^Z_n)^c)\le n^{-1}/t!$, and on
$\Omega^{(b)}_n\cap\Omega^Z_n\cap\{\Lambda_q(A_n)\le C_q\}$ (probability $\ge0.999-o(1)$): for all $D\ge1$, $k\le\kappa'(m,n)$, $F\in\mathcal A_k$
with $\mu(F)=m$, $C(\{Dx\in F\},A_n)\le4/c_*(m)$.

*Proof.* *Probability.* If $N_{\Lambda\cap I}(r)\ge R_0+1$ for some $r\ge1$, there are $R_0+1$ pairs $\{x,x+r\}\subset\Lambda\cap I$; they form
disjoint chains (paths), and a path with $e$ edges has a matching of size $\lceil e/2\rceil$, so there are $t$ pairwise disjoint such pairs,
i.e. $2t$ distinct points of $A$ in an AP segment $P(D,y,W)$ forming $t$ pairs with common difference $rD$. For fixed $(D,y,r)$,
$D,y\in[1,n]$, $1\le r<W$, there are $\le W^t/t!$ choices of the pairs, each present with probability $\le\delta^{2t}$. Since
$W\delta^2\le n^{-\varepsilon}$, the union bound gives $\le n^2W(W\delta^2)^t/t!\le n^{3-\varepsilon t}/t!\le n^{-1}/t!$.
*Bound.* Fix a class $\Lambda$, $F$ as stated, $L'=\lceil k\Gamma(m)\rceil$, $\varphi=\sigma_{L'}\chi_F$ ($0\le\varphi\le1$, $\hat\varphi(\nu)=(1-\frac{|\nu|}{L'+1})_+\hat\chi_F(\nu)$),
$\psi=\chi_F-\varphi$, so $\|\psi\|^2\le3k/(\pi L')$ by Lemma A5.3. Let $g=\sum_\lambda c_\lambda e_\lambda\in L^2_\Lambda$.
(1) By Cor. A1.2, $\int_F|g|^2\ge\int\varphi|g|^2-C_q^2(3k/(\pi L'))^{1/r}\|g\|^2\ge\int\varphi|g|^2-\frac{c_*(m)}8\|g\|^2$.
(2) For $\theta\in\{0,\dots,W-1\}$ let $I^\theta_j=[\theta+jW,\theta+(j+1)W)\cap\mathbb Z$ and $g^\theta_j$ the part of $g$ with spectrum in $I^\theta_j$.
Two integers at distance $\nu<W$ lie in a common window $I^\theta_j$ for exactly $W-\nu$ values of $\theta$. Since $\hat\varphi$ vanishes
beyond $L'<W$,
$$\int\varphi|g|^2=\frac1W\sum_\theta\sum_j\int\varphi|g^\theta_j|^2+\langle Yc,c\rangle,\qquad Y_{\lambda\lambda'}=\hat\varphi(\lambda'-\lambda)\frac{|\lambda'-\lambda|}W .$$
(3) On $\Omega^Z_n$, $R(\Lambda\cap I^\theta_j)\le R_0$, so by [N93, Thm 3.6] $\int_F|h|^2\ge c_*(m)\|h\|^2$ for $h\in L^2_{\Lambda\cap I^\theta_j}$, and by
[ZU, Lemma 2.2(a)] $\|h\|_4^2\le(1+R_0)^{1/2}\|h\|^2$; hence $\int\varphi|h|^2\ge(c_*(m)-(1+R_0)^{1/2}\|\psi\|)\|h\|^2\ge\frac{c_*(m)}2\|h\|^2$ by the
choice of $L'$. As $\frac1W\sum_\theta\sum_j\|g^\theta_j\|^2=\|g\|^2$, the window term is $\ge\frac{c_*(m)}2\|g\|^2$.
(4) $|Y_{\lambda\lambda'}|\le\frac k{\pi|\nu|}\cdot\frac{|\nu|}W=\frac k{\pi W}$ for $0<|\nu|=|\lambda'-\lambda|\le L'$, and by (b′) each row has
$\le2(6\delta L'+5\log_2n)$ nonzero entries; Schur gives $\|Y\|\le\frac{2k}{\pi W}(6\delta L'+5\log_2n)\le\frac{c_*(m)}8$.
Altogether $\int_F|g|^2\ge(\frac12-\frac18-\frac18)c_*(m)\|g\|^2=\frac{c_*(m)}4\|g\|^2$; conclude with A0.1(b). ∎

*Remarks.* (i) The exponent $\frac{3(1-p)}2$ comes from the sharp windows (boundary error of first order in $\nu/W$). With a smooth
partition $\sum_j\omega(\cdot/W-j)^2=1$ the boundary error is of second order, $O(\nu^2/W^2)$, which should give
$k\le n^{5(1-p)/3-\varepsilon}$ [not written out]. (ii) Any window argument stops at $k\approx W\le n^{2(1-p)}<n$: windows longer than
$n^{2(1-p)}$ are no longer Zygmund (a window of length $n^\beta$ is a random set with exponent $1-(1-p)/\beta$, which exceeds $\frac12$ exactly
when $\beta>2(1-p)$), and the smoothing scale must exceed the number of arcs.

## A5. A Fourier-tail criterion; fixed sets and compact families

$\sigma_L$ is the Fejér mean, $\widehat{\sigma_Lg}(\nu)=(1-\frac{|\nu|}{L+1})_+\hat g(\nu)$; for $0\le g\le1$, $0\le\sigma_Lg\le1$, and
$\|g-\sigma_Lg\|^2=\sum_\nu w_L(\nu)^2|\hat g(\nu)|^2$ with $w_L(\nu)=\min\{1,\frac{|\nu|}{L+1}\}$.

**Lemma A5.3 (Fejér tail of $k$ arcs).** If $F\in\mathcal A_k$ and $L\ge0$, then $\|\chi_F-\sigma_L\chi_F\|_2^2\le\frac{3k}{\pi(L+1)}$. [proved]
(This improves the bound $4k^2/(\pi^2L)$ of [ZU, Lemma 6.1(c)] when $k$ is large; A4.4 needs the linear dependence on $k$.)

*Proof.* Let $g=\chi_F$. For $h\in\mathbb R$, $\|g(\cdot+h)-g\|^2=\mu(F\,\triangle\,(F-h))\le2k|h|$, since $F\triangle(F-h)$ is covered by the sets
$I\triangle(I-h)$ over the $\le k$ arcs $I$ of $F$, each of measure $\le2|h|$. Also $\|g(\cdot+h)-g\|^2=\sum_\nu4\sin^2(\pi\nu h)|\hat g(\nu)|^2$ and
$\frac1H\int_0^H4\sin^2(\pi\nu h)\,dh=2(1-\operatorname{sinc}(2\pi\nu H))\ge\frac16\min\{1,4\pi^2\nu^2H^2\}$, using
$1-\operatorname{sinc}x\ge\frac1{12}\min\{x^2,1\}$ (for $|x|\le1$ by the alternating Taylor series, $1-\operatorname{sinc}x\ge\frac{x^2}6-\frac{x^4}{120}$; for
$1\le|x|\le\pi$ since sinc decreases on $[0,\pi]$ and $1-\sin1>\frac1{12}$; for $|x|\ge\pi$ since $\operatorname{sinc}x\le\frac1\pi$). Averaging over
$h\in[0,H]$: $\frac16\sum_\nu\min\{1,4\pi^2\nu^2H^2\}|\hat g(\nu)|^2\le\frac1H\int_0^H2kh\,dh=kH$. With $H=\frac1{2\pi(L+1)}$ the minimum equals
$w_L(\nu)^2$, so $\|g-\sigma_Lg\|^2\le6kH=\frac{3k}{\pi(L+1)}$. ∎

**Theorem A5.1 (Fourier-tail criterion).** [proved modulo B89/T95] Let $\varepsilon,M,s,\Omega_n$ be as in A3, $q\in(2,2/p)$, $r=q/(q-2)$,
$C_q$ as in A1, and for $m\in(0,1)$ let $\theta_s(m)\in(0,1]$ be the largest $\theta$ with $\sqrt s\,\theta+C_q^2\theta^{2/r}\le c_s(m)/2$. On
$\Omega_n\cap\{\Lambda_q(A_n)\le C_q\}$: if $\mu(E)=m\in(0,1)$ and some integer $L$ with $1\le L\le M/s$ satisfies
$\|\chi_E-\sigma_L\chi_E\|_2\le\theta_s(m)$, then $C(\{Dx\in E\},A_n)\le2/c_s(m)$ for every $D\ge1$ (in particular for $D=1$).

*Proof.* Let $\Lambda$ be a rescaled class (for $D=1$, $\Lambda=A_n$), $\varphi=\sigma_L\chi_E$, $\psi=\chi_E-\varphi$, $g=\sum c_\lambda e_\lambda\in L^2_\Lambda$.
Since $\hat\varphi$ vanishes beyond $L$, $\int\varphi|g|^2=\sum_{\lambda,\lambda'}c_\lambda\bar c_{\lambda'}\hat\varphi(\lambda'-\lambda)$ only involves pairs at distance
$\le L$, which lie in a common cluster at scale $L$; so $\int\varphi|g|^2=\sum_C\int\varphi|g_C|^2$ over the clusters $C$ ($\#C\le s$ by (c′)). For each
cluster, $\int\varphi|g_C|^2\ge\int_E|g_C|^2-\|\psi\|_2\|g_C\|_4^2\ge(c_s(m)-\sqrt s\,\theta_s(m))\|g_C\|^2$, using A0.1(c) and
$\|g_C\|_4^2\le\|g_C\|_\infty\|g_C\|_2\le\sqrt{\#C}\,\|g_C\|^2$. Finally $\int_E|g|^2\ge\int\varphi|g|^2-C_q^2\|\psi\|_2^{2/r}\|g\|^2$ by Cor. A1.2
($|\psi|\le1$; $\Lambda_q(\Lambda)\le C_q$). Hence $\int_E|g|^2\ge(c_s(m)-\sqrt s\,\theta_s(m)-C_q^2\theta_s(m)^{2/r})\|g\|^2\ge\frac{c_s(m)}2\|g\|^2$. ∎

**Corollary A5.2.** [proved modulo B89/T95]
1. (Unions of arcs, again.) If $E\in\mathcal A_k$ and $k\le\frac\pi3\theta_s(m)^2(\lfloor M/s\rfloor+1)$, the hypothesis holds with
   $L=\lfloor M/s\rfloor$ (Lemma A5.3). This recovers A4.1 up to the logarithm, but only on the $\Lambda(q)$ event; A4.1 is unconditional.
2. (Fixed sets.) For every fixed $E$ with $0<\mu(E)<1$: $\mathbb P\bigl(C(\{Dx\in E\},A_n)\le2/c_s(\mu(E))\ \forall D\ge1\bigr)\ge0.999-o(1)$.
3. (Compact families.) Let $\mathcal E$ be a family of sets with $\inf_{\mathcal E}\mu>0$ such that $\{\chi_E:E\in\mathcal E\}$ is totally bounded in
   $L^2$ (equivalently, $\mathcal E$ is totally bounded for $\mu(E\triangle E')$). Then there is $n_0(\mathcal E)$ such that for $n\ge n_0$, on
   $\Omega_n\cap\{\Lambda_q(A_n)\le C_q\}$, $C(\{Dx\in E\},A_n)\le2/c_s(\mu(E))$ for all $E\in\mathcal E$ with $\mu(E)<1$ and all $D\ge1$.

*Proof.* 1 is immediate. 3 (which contains 2): the operators $I-\sigma_L$ are contractions converging strongly to $0$, so they converge
uniformly on totally bounded sets; pick $L_0$ with $\sup_{\mathcal E}\|\chi_E-\sigma_{L_0}\chi_E\|\le\theta_s(m_0)$, $m_0=\inf_{\mathcal E}\mu$, and
$n_0$ with $M/s\ge L_0$ for $n\ge n_0$. Since $c_s$ is nondecreasing, $\theta_s(m_0)\le\theta_s(\mu(E))$; apply A5.1. ∎

So a counterexample to Q, if any, must use sets $E=E_n$ (depending on $A_n$) that leave every fixed $L^1$-compact family, and whose
Fourier mass at frequencies $\gtrsim n^{1-p-\varepsilon}$ stays $>\theta_s(m)$ for every dilate root; by A4.1/A4.4 they cannot be periodizations of $\le n^{1-p-\varepsilon}$ (or, on the $\Lambda(q)$
event, $\le n^{3(1-p)/2-\varepsilon}$) arcs.

## A6. The general case: status, obstacle, missing lemma

**Status.** Q is **open** here: neither proved nor refuted. Equivalent forms [proved]:
1. Q;
2. (BS) of Prop. A0.3 (with the $0.001$ slack in probability);
3. Q for $E\in\mathcal A_{n-1}$ only (Lemma A0.5);
4. a *uniform small-ball bound*: there is $\eta:(0,1)\to(0,\infty)$ such that with probability $\ge0.99$, for $n\ge n_0$,
   $$\mu\{x:|f(x)|^2<\eta(m)\|f\|^2\}<m\qquad\text{for all }m\in(0,1)\text{ and }0\ne f\in L^2_{A_n}.$$
   Q with $F$ gives this with $\eta(m)=F(m)/m$: if the set had measure $\ge m$, a subset $E$ of measure $m$ would have $\int_E|f|^2<F(m)\|f\|^2$.
   Conversely, the bound gives Q with $F(m)=\frac m2\eta(\frac m2)$, since then $\mu(E\cap\{|f|^2\ge\eta(m/2)\|f\|^2\})\ge m/2$.

**Proved so far** (A4–A5): the bound holds, uniformly in $n$ on events of probability $\to1$ (or $\ge0.999-o(1)$), for all dilates
$\{Dx\in F\}$ of sets $F$ that are
- unions of $\le c(m)n^{1-p-\varepsilon}/\log n$ arcs (unconditional, $F=\frac12c_s(m)$, polynomial in $m$);
- unions of $\le c(m)n^{(3(1-p)-\varepsilon)/2}$ arcs (modulo N93 Thm 3.6 and B89/T95);
- members of a fixed $L^1$-compact family (modulo B89/T95).

By 3, the question is about unions of up to $n-1$ arcs. The remaining range is therefore unions of between $n^{3(1-p)/2}$ and $n$ arcs,
which are not dilates of sets with fewer arcs.

**Where each method stops.**
1. *Hilbert–Schmidt count* (Nazarov's route to (N2)): $\|Q_E\|_{HS}^2=\sum_{\nu\ne0}N_A(\nu)|\hat\chi_E(\nu)|^2$, and
   $R(A_n)\ge N(N-1)/(2n-2)\asymp n^{2p-1}$ deterministically (pigeonhole on the $N(N-1)$ ordered differences) [proved]. A generic $E$ has
   $\|Q_E\|^2_{HS}\asymp n^{2p-1}m(1-m)$, so the HS count of bad directions is $\asymp n^{2p-1}/m$, not bounded [heuristic for "generic"].
2. *Bounded clusters* (A4.1, A5.1): clusters stay bounded only at scales $L\le n^{1-p-\varepsilon}$. At $L\ge n^{1-p+\varepsilon}$, every interval of
   length $L$ contains $\asymp L\delta\to\infty$ points w.h.p. [proved by A3 and the Chernoff lower tail].
3. *$\Lambda(q)$ for $q<2/p$* controls $\int\psi|f|^2$ only by $\|\psi\|_{q/(q-2)}$, with $q/(q-2)>1/(1-p)$. For a set with $\gtrsim L$ arcs at random
   positions, the part of $\chi_E$ above frequency $L$ has $L^2$-norm $\asymp\sqrt{m(1-m)}$, not small. Since $\Lambda(q)$ fails for $q>2/p$
   (an interval of length $1/n$ gives $\|D_A\|_q\gtrsim N n^{-1/q}$), no better $L^r$ control is available. [heuristic; the failure for
   $q>2/p$ is the standard Dirichlet-kernel test]
4. *Zygmund windows* (A4.4): a window of length $n^\beta$ is a random set with exponent $p_\beta=1-(1-p)/\beta$, which is Zygmund only
   for $\beta<2(1-p)<1$. The smoothing scale must exceed the number of arcs. So every window argument stops at $k\approx n^{2(1-p)}$.
   [heuristic]
5. *Union bounds over $E$*: for a single structured $E$ (e.g. $\{dx\in J\}$), the probability that $A_n$ contains an aligned pattern of
   bounded size is only polynomially small ($\gtrsim n\delta^\ell$). There are $e^{cn\log n}$ essentially different $E\in\mathcal A_{n-1}$. So no
   "fixed $E$, then union bound" argument can work; the bound must come from a structure theorem for the extremal pairs $(E,f)$.
   [heuristic]
6. *Relation to the union problem of [ZU]*: a random colouring of $A_n$ into $n^{p-1/2+\varepsilon}$ classes gives classes of density
   $\le n^{-1/2-\varepsilon/2}$, which have bounded $R$ w.h.p. So $A_n$ is a union of about $n^{p-1/2+\varepsilon}$ Zygmund spectra. Even two Zygmund spectra
   are not known to admit a uniform constant [ZU]. A proof of Q would therefore have to use the randomness across scales, not only the
   Zygmund property of the pieces. [heuristic; the colouring claim is a routine union bound, not written out]

**Smallest missing lemma.** By A5.1, (N2) already holds, with $N=0$ and $K=2/c_s$, for every set whose "root" $F$ ($E=\{Dx\in F\}$)
has small Fourier tail beyond $n^{1-p-\varepsilon}/s$. So, by Prop. A0.3, Q follows from:

> **(ML)** There are $K,N:(0,1)\to[1,\infty)$ and $m_n\to0$ such that, with probability $\ge0.995$ for large $n$: for every
> $m\in[m_n,1)$ and every measurable $E$ with $\mu(E)=m$ which is *fine* ($\|\chi_F-\sigma_L\chi_F\|_2>\theta_s(m)$, $L=\lfloor M/s\rfloor$, for
> every $D\ge1$ and $F$ with $E=\{Dx\in F\}$), $T^{A_n}_E$ has at most $N(m)$ eigenvalues below $1/K(m)$.

(ML) ⟹ Q: on the A5.1 event, non-fine sets have no eigenvalue below $c_s(m)/2$. So (BS) holds with $K'=\max\{K,2/c_s\}$, with
probability $\ge0.994-o(1)$; apply Prop. A0.3. Q ⟹ (ML) with $N\equiv0$. So (ML) is equivalent to Q (modulo B89/T95). It is the crux,
not a side lemma: it must hold for arbitrary measurable fine sets, because Nazarov's scheme applies (N2) to arbitrary subsets of measure
$m/2$ of intersections of translates of $E$. For these sets the bathtub reduction A0.5 is not available.

The first family for which the bound itself is open is narrower: unions of $k$ arcs with $n^{3(1-p)/2}\ll k\le n-1$ that are not
dilates of unions of fewer arcs. A concrete test family, which I expect to
be within reach of the near/far method of A4.0 with two-dimensional clusters, is the rank-2 Bohr sets
$E=\{x:(D_1x,D_2x)\in F\}$ with $F$ a box in $\mathbb T^2$ and $D_1,D_2\le n$. For these, $\hat\chi_E(\nu)=\sum_{iD_1+jD_2=\nu}\hat\chi_F(i,j)$ is
concentrated near the lattice points with small $(i,j)$; clusters in the graph "$\lambda'-\lambda=iD_1+jD_2$, $|i|,|j|\le L$" are bounded once
$(s+1)(1-p)>3$ by the tree-counting union bound, over $n^3$ choices of $(\lambda,D_1,D_2)$. [conditional: proof not written; the far-field
Schur bound with dyadic boxes has to be checked]

**Conjecture B (bounded patterns).** [conjecture] For $\frac12<p<1$ and $m\in(0,1)$ there is $\kappa_p(m)>0$, polynomial in $m$, such that
$\mathbb P(\inf_{\mu(E)=m}\lambda(E,A_n)\ge\kappa_p(m))\to1$. Hence (A0.2) Q holds with a polynomial $F$; by A2.3, necessarily
$\kappa_p(m)\le\gamma_{\ell_2}^{-1}m^{2\ell_2-1}$. The natural guess is that $\kappa_p(m)$ is comparable to the smallest value
$\min_{S}\inf_{\mu(F)=m}\lambda(F,S)$ over the patterns $S$ that occur in $A_n$ w.h.p. aligned with one $E$. Such patterns have bounded size:
$\le s_2$ in one residue class, and $\le s_{d+1}$ for rank-$d$ structures, where $s_j\approx j/(1-p)$. Patterns without additive
structure (dissociated sets) occur, but should be harmless. For $f=\sum_{i\le s}c_ie_{a_i}$ with $(a_i)$ dissociated, $|f|$ is distributed
approximately like $|\sum c_ie(y_i)|$ with independent uniform $y_i$. Conditioning on all $y_i$ except the one with the largest $|c_i|$
gives $\mu\{|f|<\eta\|f\|\}\lesssim\sqrt s\,\eta$, hence $\inf_E\int_E|f|^2\gtrsim m^3\|f\|^2/s$: pair-type behaviour, not $m^{2s-1}$.
[heuristic]

*Evidence for (ML)/Conjecture B* [numerical, A7]: for $p\in\{0.55,0.6\}$, in 67 of 72 runs the smallest value comes from a periodized
arc, or from alternation started at one, aligned with a short progression or near-progression; and the minima show no trend in $n$. The
searches started from an arc, a random set and sublevel sets of random polynomials ($d=1$) end $1.6$ to $1.4\cdot10^3$ times higher
(runs with $n\ge8192$). Their bottom eigenvectors mostly have participation numbers $2$–$8$. Counts of small eigenvalues follow pattern
counts: for $p=0.75$, $m=\frac14$, the number of eigenvalues below $m/10$ is close to the expected number $N^2/n$ of adjacent pairs
($16,22,32,45,64,90$ for $n=256,\dots,8192$; observed $15$–$16$, $22$–$24$, $23$–$32$, $43$–$45$, $53$–$62$, $79$–$91$). Each such pair gives
$\lambda\approx\beta(\frac14)=0.0249$. Below $m/1000$ the counts stay bounded ($1$–$10$).
*Evidence against / caution*: for $p=0.75$ the attainable $n\le8192$ have $\delta=n^{-1/4}\ge0.1$, comparable to $m$. The values there are
extremely small ($10^{-12}$–$10^{-9}$ at $m=\frac14$) and are not yet in the asymptotic regime. The numerics search only a few structured
families plus local alternation from a few starts, so they cannot exclude rare global structures.

## A7. Numerics

Code: `code_A/random_min.py` (numpy, 2 threads, fixed seeds; ~10 min total). Raw output: `code_A/random_min.txt`. Summary table:
`code_A/summary.txt` (from `code_A/summarize.py`).

*Method.* $\mathbb T$ is split into $G=2^{15}$ cells; $E$ is a union of cells, or $\{dx\in F\}$ with $F$ a union of cells. The matrix
$T^{A}_E$ is computed **exactly** from the Fourier coefficients of the cells, so every reported number is the exact value of
$\lambda(E,A_n)$ for an explicit set $E$ (up to floating point $\sim10^{-14}$), hence an **upper bound** for $\inf_{\mu(E)=m}\lambda(E,A_n)$.
Searches:
- alternating minimization (bottom eigenvector $\to$ sublevel set of measure $m$ $\to\dots$, 30 steps) started from an arc, a random cell
  set and 4 sublevel sets of random polynomials with spectrum in $A_n$ ($d=1$);
- the exact value of the periodized arc $\{dx\in[0,m)\}$ for **every** $d<n$, via residue classes;
- alternation inside the residue-class structure for the 6 best $d$.

$v_\ell$ is the value found for the progression $\{0,\dots,\ell-1\}$ by the same search (an upper bound for
$\inf_F\lambda(F,\{0..\ell-1\})$): at $m=\frac14$, $v_2..v_9=2.49\mathrm e{-2},1.47\mathrm e{-3},7.26\mathrm e{-5},3.35\mathrm e{-6},1.49\mathrm e{-7},6.48\mathrm e{-9},2.78\mathrm e{-10},1.18\mathrm e{-11}$;
at $m=\frac12$, $1.82\mathrm e{-1},4.98\mathrm e{-2},1.13\mathrm e{-2},2.33\mathrm e{-3},4.56\mathrm e{-4},8.65\mathrm e{-5},1.62\mathrm e{-5},2.98\mathrm e{-6}$.

*Results* (min over 3 seeds of the best value; "d=1" = best value of the $d=1$ searches, min over seeds):

| $p$ | $m$ | $n=512$ | $1024$ | $2048$ | $4096$ | $8192$ | $16000$ | d=1 at largest $n$ |
|---|---|---|---|---|---|---|---|---|
| 0.55 | 1/4 | 2.6e-5 | 7.3e-5 | 3.3e-6 | 2.5e-5 | 7.1e-5 | 7.3e-5 | 5.7e-3 |
| 0.55 | 1/2 | 3.8e-2 | 1.1e-2 | 2.3e-3 | 1.1e-2 | 1.1e-2 | 1.1e-2 | 6.1e-2 |
| 0.60 | 1/4 | 8.5e-6 | 7.3e-5 | 1.0e-6 | 1.0e-5 | 3.3e-6 | 8.5e-6 | 4.5e-3 |
| 0.60 | 1/2 | 6.9e-3 | 1.1e-2 | 2.3e-3 | 1.0e-2 | 2.3e-3 | 6.9e-3 | 6.8e-2 |
| 0.75 | 1/4 | ($\approx0$ at $n=256$) 5.3e-13 | $\approx0$ | 1.3e-12 | 1.0e-11 | 1.1e-12 | — | 5.4e-7 ($n=8192$) |
| 0.75 | 1/2 | (5.8e-6 at $n=256$) 9.7e-5 | 5.4e-7 | 4.0e-5 | 1.8e-5 | 5.1e-5 | — | 1.3e-2 ($n=8192$) |

What the numerics show [numerical]:
1. For $p=0.55,0.6$ the minima show no trend in $n$ ($512\le n\le16000$). In 67 of 72 runs they are attained by periodized arcs (or
   alternation started from them). The ratio best$/v_{\ell_{\max}}$, with $\ell_{\max}$ the longest progression in $A_n$, lies between $0.014$ and $1$,
   and is $\ge0.99$ in 30 of the 72 runs; the smaller ratios come from non-progression patterns of 4–5 points in one residue class. The
   progression lengths are $\ell=4$ typically and $\ell=5$ sometimes, as predicted by A2.1/A4.3 ($\ell_2=4$; at $p=0.6$, $\frac2{1-p}=5$ is
   an integer and 5-APs occur with probability bounded away from $0$ and $1$).
2. The $d=1$ searches give much larger values; at the largest $n$ they lie between $v_3$ and $v_2$, i.e. at the level of pairs and
   triples, as predicted by A4.3 ($\ell_1=2$). Their bottom eigenvectors mostly have participation numbers $2$–$8$. One exception, at
   $p=0.6$, $n=16000$, $m=\frac12$, is spread over about $125$ frequencies, with the larger value $0.12$.
3. The counts of small eigenvalues behave like pattern counts (A6, evidence). At threshold $m/10$ the count grows like the number
   $N^2/n\asymp n^{2p-1}$ of adjacent pairs, each giving one eigenvalue $\approx\beta(m)$. At threshold $m/1000$, below the values of the
   patterns that occur unboundedly often aligned with one arc, it stays bounded.
4. For $p=0.75$ the accessible $n$ are pre-asymptotic: the longest APs have $6$–$8$ terms, residue classes mod small $d$ have density
   $\approx\delta=n^{-1/4}\in[0.1,0.25]$, comparable to $m$, and values far below $v_{\ell_2}$ ($\ell_2=7$) occur. No clear trend in $n$ is visible.

What they do not show: anything asymptotic, any lower bound (all numbers are upper bounds for the infimum), or that the search found the
true minimizer. The structured families searched (arcs, periodized arcs, and local alternation from them) are exactly those covered by
A4; fine sets are only sampled through alternation from random starts.
