STATUS (2026-12-08 10:27 UTC): hostile audit B (with literature check) of `constructor_B.md` — DONE. **No fatal error found.**
VALID: Lemma 2.1, Proposition 3.1, Theorem 1, Corollary 4.3, Remark 4.4, Theorem 2, §6.4, the spectral-avoidance claim of §7.
VALID WITH FIXES (all minor, listed in §6): Corollary 5.2, Proposition 6.1. Remark 5.3 is a correctly tagged sketch with two slips;
§2.8 below completes it. Literature: Theorem 2 for q = 1 and Corollary 5.2 follow in a few lines from Paley–Wiener and Kovrijkine's
local Remez lemma (2001), with a better constant (C > 432): PARTLY KNOWN. Theorem 1, Corollary 4.3 and Theorem 2 for q ≥ 2:
NEW AS FAR AS WE CAN TELL.

# Hostile audit B — constructor B, second pass (target semi-one-sided, N134, P005-Q5)

Author: Curated by Paata Ivanisvili.

Audited version: `constructor_B.md` with status line "2026-12-08 09:55 UTC, pass 1, DONE" (364 lines), and `code_B/check_weights.py`.
References for the verified reduction: `paper/semi-one-sided/main.tex` (Lemmas `lem:period` and `lem:reduction`, Proposition
`prop:Lstar`(c)); `constructor_A.md` Lemma 1.1, Lemma 1.4, Proposition 6.3(c), Theorems A and C; `audit_hostile.md`.
My code: `code_auditB/` (single-threaded Python scripts with their outputs `out_*.txt`, 60 KB in total). Notation is that of
`constructor_B.md`: $W=\bar z^Nh$, $m_j=N-k_j$, $\lambda=\log\frac1\rho$, $\theta=z\frac d{dz}$.

## 1. Verdict table

| Claim in `constructor_B.md` | Verdict | Fixes (§6) |
|---|---|---|
| Lemma 2.1 (stage operator with a weight holomorphic across $\mathbb T$) | VALID | — |
| Proposition 3.1 (smooth-weight criterion, every head) | VALID | — |
| Theorem 1 ((L\*) for every head when $F\supset A_{M,\alpha}$; $\lvert B(0)\rvert\le\sqrt2\,51200^n\rho^{1/32}$, uniform in $M$) | VALID | — |
| Corollary 4.3 (arcs of length $\ell$, $m=\lceil6/\ell^2\rceil$) | VALID | — |
| Remark 4.4 (constant or polynomial tail: (L\*) for every $F$, via Nazarov's Turán lemma) | VALID | — |
| Theorem 2 (Q5 log-free for concentration sets made of $\le q$ intervals) | VALID | optional fix 8 (credit and better constant for $q=1$) |
| Corollary 5.2 (radially decreasing majorant of $\lvert f\rvert$) | VALID WITH FIXES | fixes 1, 2 |
| Remark 5.3 [open] (sketch of a classical route for $q=1$) | tag correct; two slips; completed in §2.8 | fix 3 |
| Proposition 6.1 (continuous weights give nothing when $\operatorname{int}(\mathbb T\setminus F)$ is dense) | VALID WITH FIXES | fixes 4, 5; optional fix 9 |
| §6.2, §6.3 (tagged [open], heuristic or sketch) | not audited as proofs; tags appropriate | — |
| §6.4 (dual sufficient condition) | VALID | — |
| §7, spectral avoidance ($\lvert B(0)\rvert\le2\rho^{\lvert G\rvert}$ when $F\supset T_q^{-1}(G)$, $q\nmid m_j$) | VALID | fix 7 (wording) |
| Summary table and §8 ledger text | consistent with the theorems, up to fix 6 | fix 6 |
| `code_B/check_weights.py` | evidence only; every inequality it checks was re-checked independently (§3) | — |

## 2. Detailed checks

### 2.1 Lemma 2.1
- $[P(\theta)(e^\Phi v)](w)$ is holomorphic in $|w|<1$, so $Tv$ is holomorphic in $|z|<1/r$. Correct.
- $\operatorname{Re}t_0=\log(1-s)\le-s$, so the closed disc $|t-t_0|\le\delta=\kappa s$ lies in $\operatorname{Re}t\le-\frac34s<0$. Correct.
- Cauchy: $|W^{(i)}(t_0)|\le i!\,\delta^{-i}\max_{|t-t_0|=\delta}|W|$. With $P(x)=\sum p_ix^i$, $|p_i|=e_{d-i}(k_1,\dots,k_d)\le\binom diK^{d-i}$
  (all $k_j\in[0,K]$) and $i!\le d^i$ for $i\le d$: $\sum_i\binom diK^{d-i}(d/\delta)^i=(K+d/\delta)^d$. Correct.
- $|\xi-z_0|=|z_0||e^{t-t_0}-1|\le e^\delta-1\le1.0652\,\delta$ for $\delta\le\frac18$ ($(e^\delta-1)/\delta$ is increasing). Both points lie in
  the convex disc $|w|\le re^\delta\subset\mathbb D$, so $|\Phi(\xi)-\Phi(z_0)|\le\Lambda_1|\xi-z_0|$. Correct.
- $|v|^2\le P[|v|^2]$ for $v\in H^2$ (Cauchy–Schwarz in the Poisson integral). Correct.
- $|1-\bar z_0\xi|=|(1-|z_0|^2)-\bar z_0(\xi-z_0)|\ge s(2-s)-1.07\kappa s\ge s(1-1.07\kappa)$, so the pseudo-hyperbolic distance is
  $\tau\le\frac{0.2675}{0.7325}=0.36519\le0.366$. Invariant Harnack: $U(\xi)\le\frac{1+\tau}{1-\tau}U(z_0)\le2.1546\le2.16$. Correct.
- $\int_{\mathbb T}U(r\zeta)\,dm=U(0)=\|v\|_2^2$; $\sqrt{2.16}=1.4697<1.47$; $2\cdot1.07=2.14$. Correct.
- Degenerate case $d=0$ ($P\equiv1$): $Tv=v(r\cdot)$ has norm $\le\|v\|$, and the bound is $1.47e^{1.07\kappa s\Lambda_1}\|v\|$. Consistent.

### 2.2 Proposition 3.1
- *Grouping.* Group $i$ consists of the far $j\in J_i$ with $m_j\in(D_i/2,D_i]$, so (3.1) $d_i/D_i\le\sum_{g_i}1/m_j$ holds. Far
  distances exceed near ones ($m_j>T_0\ge m_{j'}$), so the farthest remaining term is far as long as far terms remain. Correct.
- *Start.* $e^\Phi$ has no zeros, so $u=e^{-\Phi}h$ vanishes at $0$ to order $\ge k_1$ and $v_1=z^{-k_1}u\in H^2$. Correct.
- *Killing.* Positions of $J_{i+1}$ are $D_i-m_j\ge D_i-D_{i+1}=M_i$. So below $M_i$ the only possible non-zero coefficients of
  $w_i$ sit at positions of $g_i$, and $P_i(\theta)$ kills them. Hence $w_{i+1}$, $v_{i+1}$ are well defined, $T_iv_i$ vanishes to
  order $M_i$ (as $e^{\Phi_{i+1}}$ has no zeros), and $\|v_{i+1}\|_2=\|T_iv_i\|_2$. Correct. The invariant (I$_{i+1}$) holds, with
  $\sup|\Phi_{i+1}'|\le R_{i+1}\Lambda_1\le\Lambda_1$.
- *Target factor.* $\mathfrak m_i=\prod_{g_i}m_j\,r_i^{D_i}\ge(D_i/2)^{d_i}4^{-s_iD_i}\ge(D_i/8)^{d_i}$. This uses $m_j>D_i/2$; $1-s\ge4^{-s}$
  on $[0,\frac12]$ (equality at both ends, and $4^{-s}$ is convex); and $s_iD_i\le d_i$. Correct.
- *Lemma 2.1 parameters.* The roots are distinct integers in $[0,D_i/2)$, so $d_i\le\lceil D_i/2\rceil\le D_i$. Then
  $d_i/s_i=\max(2d_i,D_i)\le2D_i$ and $K_i+4d_i/s_i\le8.5D_i$, which gives the factor $68^{d_i}$, and $1.47\cdot68=99.96<100$.
  For the exponent, $0.2675\,s_i\Lambda_1\le0.27\Lambda_1\sum_{g_i}1/m_j$ by $s_i\le d_i/D_i$ and (3.1). Correct.
  Edge case $D_i=1$: $s_i=\frac12$, factor $\le8\le68$, $\mathfrak m_i=\frac12\ge\frac18$. Fine.
- *Cauchy step.* $r_0^t|\hat w(t)|\le\int|w(r_0\zeta)|\,dm\le e^{\sup_{|z|\le r_0}\operatorname{Re}\Phi}\,\|v_{S+1}\|_2$, using $|Rz|\le r_0$ and
  $\int|v(r_0\zeta)|\,dm\le\|v\|_2$. If there are no far terms then $S=0$ and the argument still applies. The parenthetical case $n=0$ is
  also correct.

### 2.3 Theorem 1
- $\operatorname{Re}(1+e^{i\phi})^2=1+2\cos\phi+\cos2\phi=2\cos\phi(1+\cos\phi)$, so $\operatorname{Re}\Phi=-\frac\mu4\cos\phi(1+\cos\phi)$. On $A_{M,\alpha}$
  this is $\ge-\frac\mu2=-\lambda$; off it, $\cos\phi\le0\le1+\cos\phi$ gives $\ge0$. Correct (sympy check, plus grids for $M\in\{1,2,3,5,8\}$).
- $\|u\|_2^2\le e^{2\lambda}\int_{A}|h|^2+\int_{\mathbb T\setminus A}|h|^2\le\rho^{-2}\rho^2+1=2$. This uses only $|A\setminus F|=0$; the hypothesis
  $|F|\ge\frac12$ is not needed. Correct.
- $|\Phi'|\le\frac\mu4\cdot2\cdot M=\lambda M$ on $\overline{\mathbb D}$, attained on $\mathbb T$. Correct.
- For $|w|\le\frac12$: $\operatorname{Re}(1+w)^2\ge\min_{c\in[-1,1]}(\frac34+c+\frac{c^2}2)=\frac14$ (the minimum principle, then $c=-1$). Hence
  $\sup_{|z|\le2^{-1/M}}\operatorname{Re}\Phi=-\mu/32=-\lambda/16$ exactly. Correct.
- With $T_0=9Mn$: $r_0^{-T_0}=2^{9n}$, $\sum_{m_j>T_0}1/m_j<1/(9M)$, $0.27\lambda M/(9M)=0.03\lambda$, $n_{\rm far}\le n$, $2^9\cdot100=51200$,
  $\frac1{16}-0.03=0.0325\ge\frac1{32}$. Every factor is free of $M$ and $N$. Correct.
- The cases $\rho=1$ and $\rho=0$ are handled correctly, and $\sqrt2\cdot51200=72407.7<7.25\cdot10^4$.
- Hostile probes, all without effect: (i) $T_0\ge\max m_j$, so there are no stages. (ii) Heads at any positions, including $k_1=0$
  and $N$ huge. (iii) $\alpha$ arbitrary (the rotation enters only through $e^{-2\pi i\alpha}$). (iv) Is there a hidden dependence on
  $M$ through the Cauchy radius $2^{-1/M}\to1$? No: $T_0$ scales like $M$ and $r_0^{-T_0}=2^{9n}$.

### 2.4 Corollary 4.3
- $F_m\ge0$, $F_m(0)=m$, $\int F_m=1$; $\gamma=\sin^2(\pi\ell/2)\ge\ell^2$ (concavity of $\sin\frac{\pi x}2$). For $\frac\ell2\le|s|\le\frac12$,
  $F_m(s)\le1/(m\sin^2\pi s)\le1/(m\gamma)$, so $\psi\le0$ off $I$ and $\psi\le\frac12$. Correct.
- $\Psi=\mathcal H[\psi]$ has constant term $\frac1{2m}(1-\frac1{m\gamma})$ and $z^k$-coefficient $\frac1m(1-\frac km)$. Also
  $\sum_{k<m}k(1-\frac km)=\frac{m^2-1}6$, so $|\Psi'|\le\frac{m^2-1}{6m}\le\frac m6$. Correct (sympy).
- For $|z|\le\frac12$, the Poisson kernel is $\ge\frac{3/4}{9/4}=\frac13$, so $P[F_m]\ge\frac13$ and $\operatorname{Re}\Psi\ge\frac1{2m}(\frac13-\frac16)=\frac1{12m}$,
  using $m\gamma\ge\lceil6/\ell^2\rceil\ell^2\ge6$. Correct.
- $\Phi=-2\lambda\Psi$: $\operatorname{Re}\Phi\ge-\lambda$ on $I$, $\ge0$ off $I$, hence $\|e^{-\Phi}h\|^2\le2$; $\Lambda_1=\lambda m/3$; $\sup_{|z|\le1/2}\operatorname{Re}\Phi\le-\lambda/(6m)$.
  With $T_0=3m^2n$: $2^{3m^2n}=8^{m^2n}$, $0.27\cdot\frac{\lambda m}3\cdot\frac1{3m^2}=\frac{0.03\lambda}m$, and $\frac16-0.03=0.1367\ge\frac18$. Correct.
- Checked numerically for 11 values of $\ell$ from $1$ to $0.1$ ($m$ from 6 to 600). Edge case $\ell=1$: $m=6$, $\gamma=1$, $m\gamma=6$. Fine.

### 2.5 Remark 4.4
Chebyshev gives $|F'|\ge|F|/2\ge\frac14$. Nazarov's Turán lemma (1993, Theorem 1.5; for $n+1$ exponentials the factor is
$(A|I|/|E|)^n$) is applied to $h(e^{2\pi it})$, a sum of $n+1$ exponentials (or $n+d+1$), on $I=[0,1)$. Then
$|B(0)|\le\sup|h|\le(4A)^n\sup_{F'}|h|\le(4A)^n\sqrt{2\rho^2/|F|}\le2(4A)^n\rho$. Correct. The pointer to constructor A's Proposition 2.3
($\vartheta=\frac12$ fails for $n=1$) is accurate.

### 2.6 Theorem 2, including the use of the verified reduction
- *Sequences.* $\delta_{E_k}\le\alpha^{(q)}_f(a_k)+e^{-2Ca_kb_k}$ gives $e^{Ca_kb_k}\delta_k\to0$. The infimum defining $\beta_f(b)$ is attained
  (bathtub principle); a near-minimiser would also do.
- *Modulation.* $|f^{(\lambda)}|=|f|$, so $E_k$, $\delta_{E_k}$ and the class "at most $q$ intervals" are unchanged. The new $\Sigma$ is
  $(\Sigma_k+|\lambda|)\cap\mathbb R_-$ or $(\Sigma_k-\lambda)\cup[-\lambda,0)$, of measure $\le b_k+|\lambda|$, with the same smallness
  integral. This is constructor A's §1 bookkeeping. Correct.
- *Periodization* (constructor A, Lemma 1.1, audited). Each of the three events fails with probability $\le\frac14$:
  $\|g\|^2>9.6$ ($\mathbb E\|g\|^2<2.4$); the non-far negative mass exceeds $16\delta$; $s>16ab$ ($\mathbb E\,s\le4ab$). So a good $v\in[1,2]$
  exists. Correct.
- *The function $h$.* $h=z^Dp/\sqrt{9.6}\in H^2$ with $\|h\|\le1$, at most $s$ non-zero coefficients below $D$, and target
  $\hat h(D)=\hat g(0)/\sqrt{9.6}$. On $F=\{g=0\}$, $p=-\sum_{m\le-1,\,m\notin M_{\rm far}}\hat g(m)z^m$, so
  $\int_F|h|^2\le16\delta/9.6=\frac53\delta=\rho^2\le1$. Correct.
- *Is $F$ of the required kind?* $\{g\ne0\}\subset\pi(\omega E)$, the image of at most $q$ intervals of total length $\omega|E|\le\frac12$.
  Its complement in $\mathbb T$ consists of at most $q$ arcs of total length $\ge\frac12$, so one of them has length $\ge\frac1{2q}$. For
  $q=1$ it is a single arc of length $\ge\frac12$, which contains an open arc $A_{1,\alpha}$. Theorem 1 needs only $|A_{1,\alpha}\setminus F|=0$,
  and Corollary 4.3 needs only an arc inside $F$. So $F$ is of the required kind. Correct.
- *The case $s=0$.* Proposition 3.1 with $n=0$ (no stages) gives $|\hat h(0)|\le\sqrt2\rho^{1/16}$, resp. $\sqrt2\rho^{1/(6m)}$. Correct.
- *Constants.* $\ell=\frac1{2q}$ gives $m=\lceil24q^2\rceil=24q^2$ (exact arithmetic), $C_0=100\cdot8^{576q^4}$ and $\vartheta=\frac1{192q^2}$.
  Then $|\hat f_E(0)|=\omega^{-1/2}|\hat g(0)|\le2\sqrt{19.2a}\,C_0^{s}(\frac53\delta)^{\vartheta/2}$ ($\sqrt{9.6}\sqrt2=\sqrt{19.2}$, $\omega\ge\frac1{4a}$).
  Lemma 1.4 (constructor A: bound $A\sqrt{a_k}e^{(c+o(1))a_kb_k+c'a_k|\lambda|}\delta_k^{\vartheta'}$ with $C\vartheta'>c$) applies with
  $c=c'=16\log C_0$ and $\vartheta'=\vartheta/2$. This gives $C>32\log C_0/\vartheta$: $1024\log51200=11103.7$ for $q=1$, and
  $6144q^2\log(100\cdot8^{576q^4})\le7.3874\cdot10^6q^6<7.4\cdot10^6q^6$ for $q\ge1$ (maximum ratio at $q=1$; limit $7.359\cdot10^6$). Correct.

### 2.7 Corollary 5.2
With $E=[x_0-\frac a2,x_0+\frac a2]$, $\int_{\mathbb R\setminus E}|f|^2\le2\int_{a/2}^\infty\Phi^2$, so $\alpha^{(1)}_f(a)$ is controlled. The liminf
hypothesis gives sequences $a_k,b_k\to\infty$, and $C>1.12\cdot10^4>1024\log51200$. Theorem 2 with $q=1$ applies. VALID, with two
wording fixes:
- the statement should say $f\in L^2(\mathbb R)$ (fix 1). This is implied if $\Phi$ is finite-valued, but $\beta_f$ needs $\hat f$;
- the last sentence: "Q5 is log-free when either $E$ or $\Sigma$ can be taken to be an interval" (fix 2). On the $\Sigma$ side the
  justification is constructor A's Theorem A ($\Sigma=[-b,0)$) and Theorem C with $\kappa=2$, $\eta=\frac12$ (any interval
  $\Sigma\subset\mathbb R_-$ of length $b$: if $\Sigma=[-T,-T+b]$ with $T\ge2b$ then $\Sigma\subset[-T,-\frac T2]$, otherwise $\Sigma\subset[-2b,0]$),
  not Corollary A.1, which is the pointwise-majorant version. Add that pointer.

### 2.8 Remark 5.3 and a complete classical proof of Theorem 2 for q = 1
The sketch has two slips (fix 3):
- $S=J\setminus\Sigma$ with $J=[-Kb,|\lambda|]$ is wrong as written, because nothing is known about $\hat f_E$ on $[0,|\lambda|]$. The
  smallness set must be $(J\cap\mathbb R_-)\setminus\Sigma$.
- "Exponential type $\pi a$" needs $E$ centred at $0$ (translate $f$; $|\hat f|$, $\delta$ and $|\hat f_E(\lambda)|$ do not change).

The route works, and no dichotomy is needed. Here is a complete argument (mine, self-checked once, not independently audited).

**Claim.** Let $\|f\|_2=1$, $E$ an interval with $|E|\le a$ ($a\ge1$), $\Sigma\subset\mathbb R_-$ with $|\Sigma|\le b$,
$\delta_E=\int_{\mathbb R\setminus E}|f|^2$, $\beta=\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2$ and $\delta=\delta_E+\beta$. Let $L>1$, $0<\varepsilon\le1$,
$|\lambda|\le\varepsilon b$, $(L-1)b\ge1$, and
$\kappa=\log_2\frac{192(L+\varepsilon)}{L-1}$. Then
$$|\hat f_E(\lambda)|\le2\sqrt a\,\exp\Big(\frac{4\pi\kappa}{1+\kappa}\big(Lab+a|\lambda|\big)\Big)\,\delta^{\frac1{2(1+\kappa)}} .$$
Hence (constructor A's Lemma 1.4 with $c=\frac{4\pi L\kappa}{1+\kappa}$, $c'=\frac{4\pi\kappa}{1+\kappa}$, $\vartheta=\frac1{2(1+\kappa)}$) Theorem 2 for $q=1$, and
Corollary 5.2, hold for every $C>8\pi L\kappa$. With $L=2$ this is every $C>16\pi\log_2384\approx431.5$; optimising $L$ ($L\approx1.135$)
gives $\approx304$. Constructor B's constant is $1.11\cdot10^4$.

*Proof.*
1. Translate $f$ so that $E\subset[-\frac a2,\frac a2]$; this changes neither $|\hat f|$ nor $\delta$ nor $|\hat f_E(\lambda)|$. Put $G=\hat f_E$.
   Then $G$ is entire with $|G(\xi+i\eta)|\le\|f_E\|_1e^{\pi a|\eta|}\le\sqrt a\,e^{\pi a|\eta|}$.
2. Let $I=[-Lb,|\lambda|]\ni\lambda$ and $\ell=|I|\le(L+\varepsilon)b$. Put $E'=[-Lb,0)\setminus\Sigma$, so $|E'|\ge(L-1)b\ge1$, and
   $\int_{E'}|G|^2\le(\sqrt{\beta}+\sqrt{\delta_E})^2\le2\delta$.
3. By Chebyshev, $E''=\{\xi\in E':|G|^2\le4\delta/|E'|\}$ has $|E''|\ge|E'|/2$.
4. Let $x_0\in\bar I$ maximise $|G|$ on $\bar I$, so $|G(x_0)|\ge X:=|G(\lambda)|$, and assume $X>0$.
5. Kovrijkine's Lemma 1 (Proc. AMS 129 (2001), 3037–3047), rescaled to $I$, reads
   $\sup_I|G|\le(C_K\ell/|E''|)^{\log_2\mathcal M}\sup_{E''}|G|$ with $\mathcal M=\max_{|z-x_0|\le4\ell}|G|/|G(x_0)|$. His proof gives $C_K=96$:
   Harnack gives $\mathcal M^3=8^{\log_2\mathcal M}$; the Blaschke ratio gives $3^n$; Remez gives $(4/|E|)^n$, valid for complex polynomials
   via $|P|^2$; Jensen gives $n\le\log_2\mathcal M$.
6. Since $96\ell/|E''|\le2^\kappa$ and $\mathcal M\le\sqrt a\,e^{4\pi a\ell}/X$, we get $X\le\mathcal M^\kappa(4\delta)^{1/2}$, i.e.
   $X^{1+\kappa}\le a^{\kappa/2}e^{4\pi a\ell\kappa}(4\delta)^{1/2}$. This is the claim, with $\ell\le Lb+|\lambda|$.
7. In Lemma 1.4 $\lambda$ is fixed and $b_k\to\infty$, so $|\lambda|\le\varepsilon b_k$ holds for large $k$. $\square$

For $q\ge2$ this route breaks down, as constructor B says: the type of $\hat f_E$ is $\pi\operatorname{diam}E$, which is unbounded in terms of $a$.

### 2.9 Proposition 6.1
- The proof needs $\rho>0$ (fix 4). For $\rho=0$, every admissible $h$ vanishes on $F$, $|F|\ge\frac12$, so $h\equiv0$, the supremum is
  $0<1$, and the statement is false. The proof's outer $B$ needs $0<\eta'\le\rho$.
- With $\rho>0$: $\|B\|^2=(1-\eta)^2+\eta'^2(1-|J|)\le1$ for small $\eta'$. $h=z^NB$ is admissible (all $a_j=0$) with $\int_F|h|^2\le\eta'^2$.
  Then $K^2\ge(1-\eta)^2|J|^{-1}\int_Je^{-2\operatorname{Re}\Phi}$. Shrinking $J$ and using continuity of $\Phi$ gives $\operatorname{Re}\Phi\ge-\log K$ on
  $\operatorname{int}E$, hence on $\mathbb T$ by density, hence on $\overline{\mathbb D}$ by the minimum principle. Correct.
- Conclusion. The Proposition 3.1 bound is $\ge e^{\sup_{|z|\le r_0}\operatorname{Re}\Phi}\|e^{-\Phi}h\|_2$ (the other factors are $\ge1$), and the
  supremum of this over $h$ is $\ge1$. Correct for weights independent of $h$, which the statement assumes; the summary table
  omits this (fix 5).
- Optional strengthening (fix 9). The same proof works when $F$ merely contains no arc up to a null set ($|J\setminus F|>0$ for every
  arc $J$): take $|B|=(1-\eta)|J\setminus F|^{-1/2}$ on $J\setminus F$. This hypothesis is strictly weaker than "$\operatorname{int}(\mathbb T\setminus F)$
  dense". Combined with Corollary 4.3 it gives a clean dichotomy. A weight continuous up to $\mathbb T$ and independent of $h$ yields a
  non-trivial bound in Proposition 3.1 if and only if $F$ contains an arc up to a null set.

### 2.10 §6.4 and §7
- *§6.4.* $\int_{\mathbb T}W\psi\,dm=\sum_ja_j\hat\psi(m_j)+B(0)\psi(0)=B(0)$ ($B\psi\in H^1$), and
  $|B(0)|\le\rho\|\psi\|_{L^2(F)}+\|\psi\|_{L^2(\mathbb T\setminus F)}$. VALID. On the converse, left [open] by B, a remark about the truncated
  problem used in §3(c). If $\min_te_N^*Q_t^{-1}e_N$, with $Q_t=(1-t)I+\frac t{\rho^2}G_F$, is attained at an interior point $t^*$, then
  stationarity makes $x\propto Q_{t^*}^{-1}e_N$ meet both constraints with equality. So the dual value equals the truncated extremal value.
- *§7, spectral avoidance.* $\psi=g(z^3)$ has $\hat\psi(m)=0$ for $3\nmid m$. $\|\psi\|_{L^2(\mathbb T\setminus F)}^2\le\int_{\mathbb T\setminus G}|g|^2$, since
  $z\mapsto z^3$ preserves $m$. The outer $g$ with $|g|=\rho^{-(1-|G|)}$ on $G$ and $\rho^{|G|}$ off $G$ has $g(0)=1$ and gives
  $|B(0)|\le\rho\cdot\rho^{|G|-1}+\rho^{|G|}=2\rho^{|G|}$. VALID. Wording (fix 7): $T_3^{-1}(G)\subset F$ means $G\cap T_3(\mathbb T\setminus F)=\emptyset$.
  So the reason no such $G$ exists for an arc $F$ of length $\le\frac23$ is that $\mathbb T\setminus F$ contains an arc of length $\ge\frac13$,
  which $T_3$ maps onto $\mathbb T$. For an arc of length $>\frac23$ such $G$ do exist. The sentence should say that the arc in question
  lies in $\mathbb T\setminus F$.
- *§6.2, §6.3.* Tagged [open] (heuristic or sketch) and not claimed. The description of the remaining gap is accurate: heads over
  unboundedly many scales and $F$ not thick by arcs at any scale. It is consistent with Proposition 6.1 and with the strengthening above.

## 3. Independent numerics (evidence only; `code_auditB/`)

Theorem 1's bound is $\ge1$ unless $\log\frac1\rho>32n\log51200\approx347n$, so the theorem itself cannot be tested numerically. The
scripts therefore test every inequality and constant it uses, and the two lemmas it rests on, against exact quantities.

(a) `weights_constants.py`: 109 checks, ALL PASS. Symbolic identities: the boundary identity, the minimum $\frac14$ on $|w|=\frac12$,
and $\sum_{k<m}k(1-\frac km)=\frac{m^2-1}6$. For the Theorem 1 weight, with $M\in\{1,2,3,5,8\}$ and three values of $\alpha$ each:
- $\min_A\operatorname{Re}\Phi=-\mu/2$, and $\operatorname{Re}\Phi\ge0$ off $A$ up to rounding;
- $\sup|\Phi'|=\mu M/2$;
- $\sup_{|z|\le2^{-1/M}}\operatorname{Re}\Phi=-\mu/32$.

The Fejér weights of Corollary 4.3 pass all four claimed inequalities for 11 values of $\ell$ ($m=6,\dots,600$). Every numerical
constant of Lemma 2.1, Proposition 3.1, Theorem 1, Corollary 4.3 and Theorem 2 was checked in exact rational arithmetic where
rounding mattered. The values are $1.0652$, $0.36519$, $2.1546$, $1.4697$, $99.96$, $0.0325$, $0.13667$, $72407.7$ and $11103.7$, and the
ratio $6144q^2\log(100\cdot8^{576q^4})/q^6\le7.3874\cdot10^6$ for $q\le200$.

(b) `stage_and_criterion.py`.
- (A) Lemma 2.1: the norm of $T$ on polynomials of degree $<L$ ($L=60,120,240$, stable in $L$), in 8 configurations with
  $\mu$ up to 80 and $M$ up to 4. The maximal ratio $\|T\|/\text{bound}$ is $0.141$.
- (B) Proposition 3.1: the exact best constant $X=\sup\{|B(0)|:h=e^\Phi u$ with the head structure, $\|u\|_2\le1\}$. It equals
  $|e^{\Phi(0)}|/\operatorname{dist}(e_N,\operatorname{span}\{(z^{k_j}e^{-\Phi})_{\le N}\})$ and is computed by QR. It was compared with the minimum over
  $(T_0,r_0)$ of the bound, for the Theorem 1 weight ($M\le5$) and lacunary, dense, one-scale, random and mixed heads ($n\le6$,
  $N\le400$). Over 444 (weight, head) pairs, $\max\log(X/\text{bound})=-0.513$.
- (B′) 120 random polynomial weights: $\max\log(X/\text{bound})=-0.663$.
- Cross-check: double precision against 60-digit Gram–Schmidt agree to $10^{-14}$. An initial disagreement was a bug in my own
  multiprecision code, since fixed.

(c) `lstar_extremal.py`: the truncated extremal value $V$ of the (L\*) problem ($\sup|B(0)|$ over admissible $h$ supported on the head
plus $\{N,\dots,N+T-1\}$). It is computed by the Lagrange dual $V^2=\min_t e_N^*((1-t)I+\frac t{\rho^2}G_F)^{-1}e_N$ via an eigendecomposition
(exact at an interior minimiser, §2.10), for $\lambda\le12$ only (double precision).
- Truncation: $V=0.0564,0.0601,0.0621,0.0631$ for $T=100,200,400,800$. This is not converged, and truncation only lowers $V$.
- Strong arithmetic dependence on the comb frequency. For example, lacunary $n=5$, $N=64$, $\rho=e^{-12}$ gives
  $V=0.034,0.240,0.0031,0.222$ for $M=1,2,3,4$: combs whose period divides the head distances are harder. Theorem 1 is uniform in
  $M$, but its bound is trivial in this range, so this neither confirms nor contradicts it.
- In the window $\rho=e^{-An}$ ($A=1,2$, $n\le6$), $-\log V/n$ stays positive and roughly flat: 0.26–0.27 for the half circle with
  $A=1$, 0.54–0.56 with $A=2$. For the comb $M=2$ with $A=1$ it decreases slowly, 0.13 to 0.08. (L\*) allows this, since its bound
  exceeds 1 here.

No violation and no anomaly were found. The numerics are evidence only.

## 4. Literature

Searches done:
- web searches for Remez or Turán lemmas for $H^2$ or $H^p$ functions with finitely many negative frequencies, or sparse
  spectrum plus an analytic part;
- one-sided uncertainty principles with distribution majorants, and improvements of Nazarov's Theorem 2.4;
- Kovrijkine's local Remez lemma, Logvinenko–Sereda;
- OpenAlex citing works of Kovrijkine 2001 (W1672092479), filtered by "half-line", "one-sided", "Hardy", "semi-axis", "Remez" and
  "spectral gap" (between 7 and 107 hits per keyword; the top 25 per keyword screened by title, abstracts read where relevant);
- the Havin survey of the uncertainty principle (the §2.5 "semibounded spectrum" statements are qualitative);
- Kulikov–Nazarov–Sodin, *Fourier uniqueness and non-uniqueness pairs* (arXiv:2306.14013), which quotes Nazarov's one-sided result
  only qualitatively;
- Jaming 2007 and its references;
- Jaye–Mitkovski 2021 (sparse or fast-decaying spectra, global conditions);
- Hartmann–Jaming–Kellay 2020 (sampling constants in model spaces);
- the NOTE's openness check for Q5 (2026-12-06, rechecked 2026-12-08).

Nazarov's 1993 paper is poorly indexed in OpenAlex, so its citing works could not be listed directly. Third-party sources were
read in `/tmp` only.

| Claim | Literature verdict |
|---|---|
| Lemma 2.1 | Technique (Euler operator, Cauchy, Harnack) is standard; a variant of the blind reconstruction's Lemma E. No novelty claimed. |
| Proposition 3.1 | NEW AS FAR AS WE CAN TELL as a statement. The point is that an entire weight with bounded derivative makes the stage cost $e^{O(\Lambda_1\sum1/m_j)}$; the ingredients are classical. |
| Theorem 1, Corollary 4.3 | NEW AS FAR AS WE CAN TELL (details below). |
| Remark 4.4 | Immediate from Nazarov's Turán lemma (1993); folklore level. |
| Theorem 2, $q=1$, and Corollary 5.2 | PARTLY KNOWN. Not found stated, but they follow in a few lines from Paley–Wiener and Kovrijkine's Lemma 1 (2001) with a better constant (§2.8). The pointwise analogue (pointwise decay of $f$ on both sides and of $\hat f$ on one side) is classical (Morgan's one-sided remark; Demange). Low novelty. |
| Theorem 2, $q\ge2$ | NEW AS FAR AS WE CAN TELL (details below). |
| Proposition 6.1 (and its strengthening) | Elementary; not found stated. |
| §6.4, §7 spectral avoidance | Standard duality and elementary constructions; folklore level. |

Theorem 1 and Corollary 4.3 are, in effect, a Turán lemma with an arbitrary $H^2$ tail on an arc or comb, with $C^n$ and no
dependence on head positions or $M$. The closest known results each miss a key feature:
- Nazarov's Turán lemma handles finite exponential sums only (Remark 4.4).
- Kovrijkine's Lemma 1 has no head.
- The two-constants theorem corresponds to $n=0$.
- Borwein–Erdélyi-type subarc estimates require bounded coefficients.
- Bonami–Demange–Jaming (Beurling–Hörmander-type integral conditions), Hardy–Morgan-type theorems (pointwise conditions) and
  Hedenmalm's uniqueness results (Heisenberg uniqueness pairs, with Montes-Rodríguez) are of a different type. None of them
  concerns smallness of $\hat f$ in distribution on a half-line.
- Nazarov's one-sided results carry the logarithm.

The statement is natural, and an expert may know the arc case; we found no statement of it.

For Theorem 2 with $q\ge2$, the classical multi-interval tool (Kovrijkine's Theorem 2) has two obstacles. It needs a set that is
thick on all of $\mathbb R$, while here smallness holds only on a half-line. And its exponent $ab(C/\gamma)^q$ is exponential in $q$.
The constant $7.4\cdot10^6q^6$, polynomial in $q$, is new as far as we can tell.

## 5. Assessment

- The main line, Lemma 2.1 to Proposition 3.1 to Theorem 1 and Corollary 4.3 to Theorem 2, is correct. Every constant and inequality
  was checked by hand and numerically. Theorem 1's claim of independence from $M$ and from the head is genuine.
- Theorem 2 correctly uses the verified reduction, constructor A's Proposition 6.3(c) with Lemmas 1.1 and 1.4. The set $F$ it
  produces always contains an arc of length $\ge\frac1{2q}$, as required.
- The project gains log-free Q5 for concentration sets made of $\le q$ intervals. The new content is the case $q\ge2$ and the
  (L\*)-type Theorem 1. For $q=1$ the result should be presented as a consequence of known tools.
- None of this touches the open case of Q5. That case needs heads over many scales with $F$ not containing arcs, and B states it
  correctly.

## 6. Required fixes (all minor and fully specified)

1. Corollary 5.2: add "$f\in L^2(\mathbb R)$" to the statement.
2. Corollary 5.2, last sentence: justify "or $\Sigma$ can be taken to be an interval" by constructor A's Theorem A ($\Sigma=[-b,0)$) and
   Theorem C with $\kappa=2$, $\eta=\frac12$ (any interval $\Sigma\subset\mathbb R_-$), not by Corollary A.1.
3. Remark 5.3: replace $S=J\setminus\Sigma$ by $S=(J\cap\mathbb R_-)\setminus\Sigma$, and say that $E$ is first translated to be centred at $0$.
   Better, replace the sketch by the argument of §2.8 (then the remark can be tagged [proved], pending audit).
4. Proposition 6.1: add the hypothesis $\rho>0$ (the statement is false for $\rho=0$).
5. Summary table row 6.1 and ledger item 7: say "any weight continuous up to $\mathbb T$ **and independent of $h$**".
6. Use one constant for $q=1$ throughout. The summary table, Corollary 5.2 and ledger item 6 say $C>1.12\cdot10^4$; Theorem 2 says
   $C>1024\log51200\approx1.11\cdot10^4$. They are consistent, but state the threshold once.
7. §7, spectral avoidance: say that "$T_3$ maps every arc of length $\ge\frac13$ onto $\mathbb T$" is applied to an arc in $\mathbb T\setminus F$.
   Also say "an arc of length $\le\frac23$": for longer arcs $F$, suitable $G$ exist.
8. (Optional; affects novelty only.) In Theorem 2 and Corollary 5.2, credit the classical route for $q=1$ (Paley–Wiener and
   Kovrijkine's Lemma 1) and record its better constant, $C>16\pi\log_2384\approx432$ (§2.8).
9. (Optional.) Proposition 6.1 holds when $F$ contains no arc up to a null set. With Corollary 4.3 this characterises the sets $F$
   for which continuous, $h$-independent weights work.
