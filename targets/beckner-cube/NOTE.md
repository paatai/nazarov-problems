# Target beckner-cube — improved Beckner inequalities on the Hamming cube for p ∈ (1,2) ∖ {3/2} (P117-Q1)

Status (catalogue): STILL OPEN (`catalog/openness/G_prob_comb.md`, block P117-Q1). Attack launched 2026-12-06.
Claim tags: [proved] (pointer to written proof), [conditional on X], [numerical] (evidence only), [failed], [to prove].

## 1. Source (verbatim)
P. Ivanisvili, F. Nazarov, A. Volberg, *Hamming cube and martingales*, C. R. Math. Acad. Sci. Paris 355 (2017), no. 10,
1072–1076, DOI 10.1016/j.crma.2017.09.013 (text: `data/pdf/P117.txt`). Section 4 "Questions", first paragraph, p. 1075:

> In [6], we improved the Beckner inequality, not only for $p = 3/2$, but for all exponents $p \in (1, 2)$. However, we managed to
> do this not on the Hamming cube, but only in the situation when all $\mathbb{E}_n$ averages are understood as integrals with respect
> to the Gaussian measure $\gamma_n$ on $\mathbb{R}^n$. [...] We still do not know how to extend this to the discrete case of functions
> on the Hamming cube (except for the special case of $p = 3/2$, where formula (16) saves the day).

[6] = P. Ivanisvili, A. Volberg, *Improving Beckner's bound via Hermite functions*, Anal. PDE 10 (2017) 929–942, arXiv:1606.08500
(source downloaded to /tmp only). Companion paper with the same duality machine: Ivanisvili–Nazarov–Volberg, *Square functions and
the Hamming cube: duality*, Discrete Analysis 2018:1, arXiv:1706.01930 (= P120, TeX in `data/src/P120/`).

## 2. Notation and precise statement
- Cube: $\{-1,1\}^n$, $\mathbb{E}$ = uniform average, $\partial_j f(x)=\frac{f(x)-f(S_jx)}2$, $|\nabla f|^2=\sum_j(\partial_jf)^2$ (P117 normalization).
- $H_\nu$ ($\nu\in\mathbb R$): probabilists' Hermite function, $H_\nu''-xH_\nu'+\nu H_\nu=0$, $H_\nu(x)=x^\nu(1+o(1))$ as $x\to+\infty$;
  $H_\nu'=\nu H_{\nu-1}$, $H_{\nu+1}=xH_\nu-H_\nu'$. For $x>0$: $H_\nu(x)=\mathbb E\,\mathrm{Re}\,(x+iY)^\nu$, $Y\sim N(0,1)$ (principal branch).
  $R_\nu$ = rightmost real zero of $H_\nu$ ($\nu>0$).
- Fix $p\in(1,2)$, $k:=1/(p-1)\in(1,\infty)$. $F_k:[0,\infty)\to\mathbb R$ is defined by
  $F_k\big(H_k'(z)/H_k(z)\big)=H_{k+1}(z)/H_k(z)^{1+1/k}$, $z\in(R_k,\infty)$, $F_k(0)=1$ ([6], Sect. 1.2, def. of $F_k$).
  $M_p(x,y):=x^pF_k(y/x)$ for $x>0,y\ge0$, extended continuously by $M_p(0,y)=-H_k'(R_k)^{1-p}y^p$.
  Examples: $F_1(t)=1-t^2$ ($p=2$), $F_2(t)=\mathrm{Re}(1+it)^{3/2}$ ($p=3/2$, so $M_{3/2}=\mathrm{Re}(x+iy)^{3/2}$).
- Gaussian theorem ([6], Theorem 1): for $p\in(1,2)$, smooth bounded $f\ge0$: $\int M_p(f,|\nabla f|)\,d\gamma_n\le(\int f\,d\gamma_n)^p$;
  and ([6], Prop. 1) $F_k(t)\ge1-\frac{p(p-1)}2t^2$, so this improves Beckner's $\int f^p-(\int f)^p\le\frac{p(p-1)}2\int f^{p-2}|\nabla f|^2$.
- **Q1 (chosen interpretation).** For $p\in(1,2)\setminus\{3/2\}$: is it true that for all $n\ge1$ and all $f:\{-1,1\}^n\to[0,\infty)$,
  $$\mathbb E\,M_p(f,|\nabla f|)\le(\mathbb E f)^p\ ?\qquad(\text{Q1-cube})$$
- **Q1-2pt (sufficient, P117 Thm 1.4).** $M_p$ satisfies the cube two-point inequality (P117 (8)) for $x\pm a\ge0$, $y,b\in\mathbb R^N$:
  $2M(x,\|y\|)\ge M(x+a,\sqrt{a^2+\|y+b\|^2})+M(x-a,\sqrt{a^2+\|y-b\|^2})$. (Not known to be necessary; P120-Q4.)
- Ambiguity: the source may also be read weakly ("some improvement of Beckner's bound on the cube for these p"). We fix the strong
  reading above (same function $M_p$ as in Gauss space); any $\tilde M\ge M_p$ with $\tilde M(x,0)=x^p$ satisfying (8) also proves Q1-cube.

## 3. Known results
- Cube, $p=3/2$: P117 Thm 1.2, $M_{3/2}=\mathrm{Re}(x+iy)^{3/2}$, via the dual cubic $U=-\frac4{27}(P^3-3Pq^2)$ (P117 (16)), for which the
  martingale main inequality (P117 (11)) $2U(P,|q|)\ge U(P+a,\sqrt{q^2+a^2})+U(P-a,\sqrt{q^2+a^2})$ is an identity. Earlier
  computer-assisted proof: Ivanisvili–Volberg, Rev. Mat. Iberoam. 2019 (arXiv:1608.04021). Cube, $p=2$: Poincaré.
- Gauss, all $p\in(1,2)$: [6]. Gauss, stochastic improvement for $4/3\le p<2$: Y. Hariya, arXiv:2604.12462 (no discrete statement).
- Duality machine: P117 Thm 2.3 / P120 Lemma 2.3 and Sect. 3.1: $U$ continuous on $I\times\mathbb R_+$ ($I$ convex), concave in $P$,
  $q\mapsto U(P,|q|)$ convex, coercive (P117 (10)), satisfying (11) $\Rightarrow$ $M(x,y)=\min_{q\le0}\sup_{P\in I}(Px+qy+U(P,|q|))$
  satisfies (8). Barthe–Maurey criterion (P120 Lemma A.4, from Barthe–Maurey, Ann. IHP 36 (2000)): $U_{PP}+U_q/q\le0$ and
  $t\mapsto U(P,\sqrt t)$ convex $\Rightarrow$ (11).
- The Bryant–Griffiths dual of $M_p$ (P120 Sect. 3.2: $x=-U_P$, $y=U_s$, $M=Px-sy+U$) is the Hermite Bellman function
  $U_k(P,s)=-c_k\,s^{k+1}H_{k+1}(P/s)=-c_k\,\mathbb E\,\mathrm{Re}(P+isY)^{k+1}$, $c_k=k^k/(k+1)^{k+1}$, on the cone $P/s>R_k$
  (for $k=2$ this is P117 (16)). It solves $U_{PP}+U_s/s=0$.

## 4. Case split
- (A) $p\in(3/2,2)$ ($k\in(1,2)$): $U_k$ is concave in $P$ and convex in $s$ on all of $[0,\infty)^2$ and $\partial_t^2U_k(P,\sqrt t)>0$
  (sign of $-(k-1)(k-2)H_{k-3}$), so Barthe–Maurey + duality should give Q1-2pt and Q1-cube. Expected tractable.
- (B) $p\in(1,3/2)$ ($k>2$): $\partial_t^2U_k(P,\sqrt t)<0$ on the relevant cone, so $U_k$ satisfies (11) in the reverse direction to
  4th order; Q1-2pt for $M_p$ is expected to fail; Q1-cube itself undecided (needs a different majorant or a cube counterexample).
- (C) Weak reading / plain Beckner on the cube with this gradient: likely classical via $\Phi$-entropy tensorization (not a target).

## 5. Forbidden / false routes
- For $p<3/2$: Barthe–Maurey with $U_k$ (convexity in $t$ fails); concavity of $U_k$ in $P$ on $[0,\infty)$ fails ($H_{k-1}<0$ on
  $[0,R_{k-1})$). Pointwise majorization by $\mathrm{Re}(x+iy)^p$ is not the Gaussian function (no reason to expect it to work).
- (8) is only sufficient for Q1-cube; a violation of (8) for $M_p$ is not a counterexample to Q1-cube.
- Numerics are evidence only.

## 6. Claims ledger
- BC1 [to prove] Case (A): for $p\in[3/2,2]$, $M_p$ satisfies (8) (all $N$, $x\pm a\ge0$) and Q1-cube holds for all $f\ge0$.
- BC2 [to prove] For $p\in(1,3/2)$: $M_p$ violates (8) (local 4th-order computation along the null direction), i.e. the P117 route
  with the Gaussian function itself cannot work.
- BC3 [to test] Q1-cube for $p\in(1,3/2)$: numerical search for counterexamples in small dimension; if none, isolate the missing lemma
  (a majorant $\tilde M\ge M_p$, $\tilde M(x,0)=x^p$, satisfying (8), or a dual $U$ satisfying (11)).

## 7. Ledger updates
(constructor A writes its claims in `constructor_A.md`; the coordinator copies verified status here.)
