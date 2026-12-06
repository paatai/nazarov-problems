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
  satisfies (8). Barthe–Maurey criterion (P120 appendix "Heat inequality", TeX label `barko`, from Barthe–Maurey, Ann. IHP
  36 (2000)): $U_{PP}+U_q/q\le0$ and $t\mapsto U(P,\sqrt t)$ convex $\Rightarrow$ (11).
- The Bryant–Griffiths dual of $M_p$ (P120 Sect. 3.2: $x=-U_P$, $y=U_s$, $M=Px-sy+U$) is the Hermite Bellman function
  $U_k(P,s)=-c_k\,s^{k+1}H_{k+1}(P/s)=-c_k\,\mathbb E\,\mathrm{Re}(P+isY)^{k+1}$, $c_k=k^k/(k+1)^{k+1}$, on the cone $P/s>R_k$
  (for $k=2$ this is P117 (16)). It solves $U_{PP}+U_s/s=0$.

## 4. Case split
(Revised 2026-12-06 after constructor A; the original split predicted that (8) fails for $p<3/2$, which turned out false.)
- (A) $p\in[3/2,2)$ ($k\in(1,2]$): the P117 route works with $U_k$ (concave in $P$, Barthe–Maurey applies since
  $\partial_t^2U_k(P,\sqrt t)$ has the sign of $-(k-1)(k-2)H_{k-3}\ge0$). Superseded by the uniform argument below; sketch only.
- (B) $p\in(1,3/2)$ ($k>2$): $U_k$ violates (11) to fourth order at every point of its cone, so the P117 route with the exact dual
  fails; nevertheless (8) holds for $M_p$ itself.
- Uniform route for all $p\in(1,2)$: a Barthe–Maurey-type stopping argument applied directly to $M_p$ with the process
  $(x+B_t,\sqrt{(y+\beta B_t)^2+t})$; it needs (i) the Gaussian matrix condition, (ii) $M_y\le0$, (iii) convexity of
  $\tau\mapsto M_p(x,\sqrt\tau)$, which for $M_p$ is monotonicity of $H_k^{1-1/k}/H_{k-1}$, i.e. a Turán inequality.
- (C) Weak reading / plain Beckner on the cube with this gradient: follows as a corollary (not claimed new).
- $p>2$ (outside the target): (iii) fails, and the cube analogue of [6] Thm 1 is false for $p\in(2,9/4)$ already for $n=1$.

## 5. Forbidden / false routes
- For $p<3/2$: P117 Thm 2.3 with the exact dual $U_k$ ($U_k$ violates (11): $2U_k-\sum_\pm U_k=\frac{a^4}6\partial_P^4U_k+O(a^6)<0$);
  Barthe–Maurey with $U_k$ (convexity in $t$ fails); concavity of $U_k$ in $P$ on $[0,\infty)$ fails ($H_{k-1}<0$ on $[0,R_{k-1})$).
- $\mathrm{Re}(x+iy)^p$ satisfies the matrix condition only for $p\in[3/2,2]$; it is not the Gaussian function for $p\ne3/2$.
- Claiming that (8) fails for $M_p$ when $p<3/2$ (planned claim BC2): false, see the ledger.
- Extending to $p>2$ by the same lemma: hypothesis (iii) fails there, and the cube inequality itself fails for $p\in(2,9/4)$.
- (8) is only sufficient for Q1-cube in general. scipy `pbdv` is unreliable for orders within ~$10^{-6}$ of an integer.
- Numerics are evidence only.

## 6. Claims ledger
- BC1 [proved, audit pending] For **every** $p\in(1,2)$, $M_p$ satisfies (8) (all $N$, $x\pm a\ge0$), hence Q1-cube holds for all
  $n$ and all $f\ge0$: $\mathbb E\,M_p(f,|\nabla f|)\le(\mathbb Ef)^p$. Proof: `constructor_A.md` Theorem 1 (§5), via Lemma 2 (§2),
  Lemma 3 (§3), §4.
- BC2 [failed] "For $p\in(1,3/2)$, $M_p$ violates (8)": refuted, since BC1 covers $p<3/2$ (also numerically: `code_A/scan_2pt.py`,
  minimum of the deficit $\ge0$, positive fourth-order term along the null direction).
- BC3 [resolved by BC1] no cube counterexample exists for $p\in(1,2)$ (random search $n\le4$ found none, as BC1 predicts).
- BC4 [proved, audit pending] Lemma 2 (stochastic two-point lemma): (i) Gaussian matrix condition, (ii) $M_y\le0$, (iii) convexity
  of $\tau\mapsto M(x,\sqrt\tau)$ $\Rightarrow$ (8). `constructor_A.md` §2. Novelty to be checked by the literature role.
- BC5 [proved] For $p\in(1,3/2)$ the exact dual $U_k$ violates (11) near every point of its cone (`constructor_A.md` §7.1–7.2); so
  the P117 duality route with $U_k$ cannot give BC1 there. That no other admissible $U$ works is heuristic only.
- BC6 [proved] Pointwise improvement $F_k(t)\ge1-\frac{p(p-1)}2t^2$ for all $k>1$ ([6] Prop. 1, reproved via (H8)), hence a cube
  Beckner inequality as a corollary of BC1 (`constructor_A.md` §6; weakest form not claimed new).
- BC7 [numerical + Taylor sketch] For $p\in(2,9/4)$ the cube analogue fails for $n=1$, $f=(1+a,1-a)$, small $a$
  (`constructor_A.md` §8, `code_A/check_p_gt_2.py`). Outside the target range.

## 7. Ledger updates
(constructor A writes its claims in `constructor_A.md`; the coordinator copies verified status here.)
- 2026-12-06 (constructor A, self-reported, not yet audited): BC1, BC4 proved for all $p\in(1,2)$; BC2 failed; BC5, BC6 proved;
  BC7 numerical. Remaining: hostile audit of Lemma 2 and §4, blind reconstruction, and the novelty check of Lemma 2/Theorem 1.
