# Hostile audit D — N187: `constructor_D.md` (version 4) and `code_D/`

Audited: `constructor_D.md` version 4 (715 lines) and the outputs in `code_D/`, against the final paper
`paper/bounded-onb-exponentials/main.tex` (v2: definitions of $\mathcal H(\Xi)$ and of a $C$-good pair, Theorem D
(= Theorem B1), `lem:JA` (= Lemma 3.3), `prop:remainders` (= Proposition B2), `eq:CL`, `eq:BE`, `eq:kernel`,
`lem:besselratio`) and the earlier audited material (`AUDIT.md`, all rounds). Line numbers refer to
`constructor_D.md`. Every proof in §1–§6 was checked line by line by hand. Numbers tagged [arb] were recomputed
independently with python-flint ball arithmetic at 256 bits (`code_hostile_D/consts.py`, `.txt`). Stress tests used
mpmath at 40–80 digits. Scratch files are listed in §6.

## Verdicts

| Item | Verdict |
|---|---|
| 1. §1–§2: R0–R3, Lemma S (a)–(d), Bell form of $\partial_\Lambda^j\gamma_k$, $\sigma_k=k/\Lambda-J_{k+2}/J_{k+1}$ | **VALID** |
| 2. §3: spacing $\sigma_{k+1}-\sigma_k\in[1/\Lambda,1.4528/\Lambda]$, Lemma R1 (a)(b), Lemma R2 (Sonine) | **VALID** (citations to add: M3, M6) |
| 3. §4: Theorem 1 ($m=2$, $C=8.88$): Lemma H, dual vectors, $T_0,T_1$, Sonine/Gram bound, remainders, switch at $D=1.17(n+1)$ | **VALID** (every constant reproduced [arb]) |
| 4. §5: Theorem 2 (fixed $m$, $\lvert D\rvert\ge(1+\varepsilon)(n+m)/\sqrt2$, explicit $C(m,\varepsilon)$) | **VALID** |
| 5. §6.1–6.3: Lemma E, Proposition HD$_3$, Corollary (205.3), Theorem 3 ($m=3$, $C=5266$) | **VALID** |
| 6. §6.4: Lemma A (Worpitzky), Lemmas T, Z, Proposition HD$_m$, Theorem 4, Corollary 4′, swap R2 | **VALID WITH FIXES** (citations only: M2, M3) |
| 7. §7–§8: numerics N and N′ | **VALID WITH FIXES** (M1, M4): correctly tagged [numerical]; one stated range is wrong |
| 8. Novelty (§9) | New as far as we can tell (§5). Part of claim (ii)/(v) is classical (M3) |

No fatal issue and no serious issue. All six issues are minor: one misstated numerical range, missing or imprecise
citations, numerical remarks that understate how tight the proved bounds are, and a normalisation slip in the
coordinator's `blind_statements_D.md` (not in the constructor's file).

## 1. Fatal

None.

## 2. Serious

None.

## 3. Minor

### M1. N′: the $L=3$ kernel-density range is misstated (lines 596–597; ledger line 707)

The text says $\max_IK_V(t,t)/m\in[0.60,0.76]$ for $L=3$ ($n\le192$, $1.17\le D/n\le3$). Parsing every
`code_D/equal_kernel*.txt` file by its `# L = …` header gives 38 entries with $L=3$: minimum $0.606$ ($n=128$,
$D/n=3$, `equal_kernel_switch.txt`), maximum $0.785$ ($n=128$, $D/n=1.9$, `equal_kernel_cross.txt`).
**Fix:** "$\in[0.60,0.79]$". The $L=1.24$ range $[1.32,1.51]$ and the summary bound "$\le1.51$" (line 20) are
correct. "$n\le192$" is generous: $n=192$ occurs only once ($L=3$, $D/n=1.5$, value $0.699$). The other $L=3$
entries have $n\le128$. "Flat" is supported on this grid (no growth in $n$ is visible) and is correctly tagged
[numerical]. The proved part, $K_{W_3}\le9.49N$ and $K_{W_{1.24}}\le51.7N$ on $I$, is correct: [arb] gives
$9.4835$ and $51.666$, with $W_L\,dx=d\mu$ exactly and $a=0.081\le(L-1)/2$.

### M2. Lemma A: citations for the S-fraction and for Worpitzky's theorem (lines 376–386)

- The continued fraction of Lemma A(b) is **exactly DLMF 10.10.2** with $\nu=\mu+1$:
  $J_\nu/J_{\nu-1}=\frac{z/(2\nu)}{1-\frac{z^2/(4\nu(\nu+1))}{1-\cdots}}$, valid under DLMF's standing assumption
  $J_{\nu-1}(z)\ne0$. No "equivalence transformation of 10.10.1" is needed. Cite 10.10.2. The hypothesis
  $J_\mu(\Lambda')>0$ is verified in the text.
- Worpitzky's theorem is used without a reference. Standard form (Lorentzen–Waadeland, *Continued Fractions with
  Applications*, 1992, pp. 35–36): if $|a_n|\le1/4$ for all $n\ge1$, then $\mathrm K(a_n/1)$ converges, all
  approximants lie in $|w|<1/2$, and the value lies in $|w|\le1/2$. The sign convention $a_1/(1-a_2/(1-\cdots))$
  is covered by $a_n\mapsto-a_n$, and the tails are again Worpitzky fractions. The text also asserts uniform
  convergence. The cleanest justification is Vitali's theorem: the approximants are analytic on the polydisc and
  bounded by $1/2$, and they converge pointwise, so the limit is analytic on the open polydisc. The Cauchy estimates
  of Lemmas T and Z use $|Q|\le1$ on the closed polydisc, which holds pointwise. Taking radii $r'<\rho\mu_0$ and
  letting $r'\to\rho\mu_0$ gives the same constants. Alternatively, $\theta+2\rho<1$ is strict, so a slightly larger
  polydisc also has $|a_j|\le1/4$. Nothing in the proofs changes.

### M3. Classical monotonicity in the order should be cited (lines 134–137, 390, 645–652)

The lower bounds $\Delta_k\ge1/\Lambda$ (R1(a)) and $\tau'\ge1$ (Lemma T(a)) say that $J_{\nu+1}(x)/J_\nu(x)$
decreases in $\nu$ at fixed $x$. That is Muldoon's theorem (M. E. Muldoon, *A monotonicity property of Bessel
functions*, Ann. Numer. Math. 2 (1995) 345–351, as stated and extended in L. J. Landau, *Ratios of Bessel functions
and roots of $\alpha J_\nu(x)+xJ'_\nu(x)=0$*, J. Math. Anal. Appl. (1999), doi:10.1006/jmaa.1999.6608, which also
bounds the order derivative). Classical upper bounds for $J_{\nu+1}/J_\nu$ below the turning point also exist
(Ifantis–Siafarikas and later Riccati-type work). The new parts are the upper constants $c'$, $c''$ and
$c_\Delta=2r^2/(1-r^2)$, and the polydisc bound uniform up to $\Lambda\le\theta\nu$. Novelty claims (ii) and (v)
should say so.

### M4. Numerical remarks understate the tightness of the proved Bessel bounds (lines 156–158, 302, 494–495)

The constructor reports grid ratios to the bounds of R1(a)/(b) of at most $0.981/0.949$, Lemma E's lower end as
$-0.085$, and $\tau'\in[1.00002,1.431]$. Over $n\in\{2,\dots,4096\}$ and $\Lambda/(\theta(n+1))\in[10^{-6},1]$
(`bessel_checks.txt`), the bounds hold everywhere but are nearly attained at large $n$ and
$\Lambda=\theta(n+1)$:

| quantity | constructor's grid | this audit (to $n=4096$) | proved bound |
|---|---|---|---|
| R1(a) ratio $d_j/(c'\Lambda/((j+1)(j+2)))$ | $\le0.981$ | $0.999036$ | $1$ |
| R1(b) ratio | $\le0.949$ | $0.997291$ | $1$ |
| $\Lambda\Delta_k$ | – | $[1,\,1.4520292]$ | $[1,\,1.4528]$ |
| $\Lambda^2(\varepsilon_{k+1}-\varepsilon_k)$ | $[-0.085,\,1]$ | $[-0.156753,\,1]$ | $[-0.160706,\,1]$ |
| $\tau'$ on the real axis | $[1.00002,\,1.431]$ | $[1,\,1.44705]$ | $[1,\,1.4528]$ |

These are not errors, because the remarks are labelled as grid checks. They should say that the constants are
asymptotically sharp, so there is no room to improve $c'$, $c''$ or $a_-$. The data suggest Lemma E's lower bound
tends to $-0.1607$.

### M5. Coordinator file `blind_statements_D.md`, line 9: wrong normalisation of $e_D$

That file says $e_D$ is "$e^{2\pi iDx}$ times polynomials". The paper and the constructor use $e_D=e^{iDx}$ (R0,
line 58: $e_D(x)=e^{iD/2}E(t)$ with $\Lambda=LD/2$). The three "all $D$" statements in that file are unaffected.
The separated-clusters threshold $\lvert D\rvert\ge(1+\varepsilon)(n+m)/\sqrt2$ (R4 there) would become
$2\pi\lvert D\rvert\ge\dots$ under the stated normalisation. **Fix:** replace $e^{2\pi iDx}$ by $e^{iDx}$.

### M6. Lemma R2 has no reference (line 160)

The argument is the Sonine (Sonine–Pólya) energy argument (e.g. Szegő, *Orthogonal Polynomials*, §7.31; Watson,
*Treatise*, Ch. XV). Its hypotheses hold where it is used: $\nu=k+1\ge1\ge1/2$, so $Q_\nu$ is increasing, and
$Q_\nu(\Lambda)\ge1-v^2>0$ in §4.3. The limit $E_\nu\to2/\pi$ follows from DLMF 10.17.3 and its derivative, as the
text says. Add the citation.

## 4. Checks that passed (detail)

### 4.1 Item 1: §1–§2

- R0: $W_L\,dx=d\mu$. $\dim V=m$ because $Ep$ is not a polynomial for $\Lambda\ne0$. Formula (1.1) is `eq:CL`
  applied to $(U_k)_{k<n}$ followed by a basis of $V$.
- R1 (conjugation): valid.
- R2 (swap): $e_D(\mathcal P_{m-1}\oplus e_{-D}\mathcal P_{n-1})=\mathcal P_{n-1}\oplus e_D\mathcal P_{m-1}$.
  Multiplication by the unimodular $e_D$ preserves $L^2(w)$-orthonormality, sup norms and the admissible weight, so
  it transfers good pairs.
- R3: the divided-difference limit preserves `eq:BE`, since every $v$ is a uniform limit on $3I$ of elements of
  $\mathcal H(\Xi_h)$.
- Lemma S(a): differentiation under the integral sign on a compact support.
- Lemma S(b): $U_l(-i\partial)=(-2i)^l\partial^l+\dots$.
- Lemma S(c): DLMF 10.6.2 gives $\partial\log(J_{k+1}/\Lambda)=k/\Lambda-q_{k+1}$. Faà di Bruno gives $Y_j$.
  $X_{k1}=-2i\sigma_k\gamma_k$ and $X_{k2}=-4\partial^2\gamma_k-\gamma_k$.
- Lemma S(d): I re-derived the Riccati equation $\partial q_\nu=1-\frac{2\nu+1}\Lambda q_\nu+q_\nu^2$ and the
  identity $1-\frac{2k+3}\Lambda q_{k+1}+q_{k+1}^2=q_{k+1}/\Lambda+q_{k+1}d_{k+1}$. Numerical check:
  $|\varepsilon_k+\partial_\Lambda\sigma_k|/|\varepsilon_k|\le2\cdot10^{-51}$.

### 4.2 Item 2: §3

- $d_j=A_j+\kappa'_jd_{j+1}$ and $e_j=P_j+\kappa_je_{j+1}$ were re-derived exactly, including
  $D_{j+2}-D_j=4+\Lambda(d_{j+1}+d_{j+2})$.
- $\kappa'_j,\kappa_j\le\kappa=r^2$, and the identities $\beta=\theta/r$ and $c'\theta^2=2r^2/(1-r^2)$ hold [arb].
- The iteration remainders vanish since $|d|\le r$ and $|e|\le2r$.
- [arb]: $r=0.42965596$, $\beta=1.68832757$, $c'=0.86049455$, $c_\Delta=0.45279667$, $\kappa=0.18460424$,
  $c''=3.06629906$, matching the text.
- Spacing: $\Delta_k=1/\Lambda+d_{k+1}$ and $d_{k+1}\le c'\Lambda/(n+1)^2\le c'\theta^2/\Lambda$.
- Every hypothesis of `lem:besselratio`(b) is met ($\Lambda\le\theta(n+1)$, $\nu\ge n+1$).

### 4.3 Item 3: Theorem 1

- **Lemma H.** Surjectivity of the head map plus $\dim V=m$ gives bijectivity. Absolute summability gives uniform
  convergence on $|t|\le1/L$ to the continuous $v$. Cauchy–Schwarz then gives $B_V$.
- **Dual vectors ($m=2$).**
  - Head values check: $v^{(0)}_n=1$, $v^{(0)}_{n+1}=0$, $v^{(1)}_n=0$, $v^{(1)}_{n+1}=1$.
  - Weight bounds: $(n+2+s)/(n+1)\le1+(s+1)/3$ and $(n+2+s)/(n+2)\le1+s/4$ for $n\ge2$.
  - Closed forms reproduced [arb]: $S_1=1.32083030$, $S_2=3.31086637$, $T_0=1.78817183$, $T_1=4.20493704$.
  - $B_V=9.98593150$ and $C_{\rm below}=8.87329225<8.8733$.
- **Above regime.**
  - $(Xa)_k$ formula re-derived from $\gamma_k=2\nu i^k\Lambda^{-3/2}\sqrt\Lambda J_\nu$. Cauchy–Schwarz with
    weights $Q_\nu\ge Q$; Perron–Frobenius monotonicity; $\sum_{\nu\le n}\nu^2\le(n+1)^3/3$.
  - [arb]: $\lambda_{\max}(M)=4.70177971$ and $\|X\|^2\le0.73832874$.
  - Remainders: $\sin(\phi_0-0.36)=0.76494724>4/(3\cdot1.755)=0.75973409$. Here $l\le1<n$, so the paper's
    `prop:remainders` applies as stated. $a(0.36)=3.03709244$ and $\sup|r_l|\le4.28198316$.
  - `eq:kernel` gives $B_V\le11.83809827$, so $C_{\rm above}=7.59945255<7.5995$.
- **Switch.** $0.62\cdot1.17=0.7254$ and $1.5\cdot1.17=1.755$. $n=1$ is handled by R2 and Theorem D (3.31).
  $D\le0$ is handled by R1.
- **Independent evidence.** The proof's bounds are far from sharp, as stated (`dual_gram.txt`):

  | quantity | actual maximum | proved bound |
  |---|---|---|
  | dual tails $T_0,T_1$ ($L=1.24$, $n\le1024$, $\Lambda\le\theta(n+1)$) | $0.560$, $2.054$ | $1.788$, $4.205$ |
  | $\|X\|^2$ ($L=3$, $n\le256$, $\Lambda/(1.755(n+1))\in[1.0001,20]$) | $0.289$ | $0.738$ |
  | ratio of $\|X\|^2$ to the Sonine bound at the actual $(v,\epsilon)$ | $\le0.499$ | $1$ |
  | $\sup_{\lvert t\rvert\le1/3}\lvert r_l\rvert$ | $1.168$ | $4.282$ |

### 4.4 Item 4: Theorem 2

- Inner-product identity and the inequality $\|(I-\Pi)Ep\|\ge\alpha-\|\Pi(Eh)\|$ (using
  $\|\Pi Ep\|\le1$ and $\|h\|\le1$): checked.
- $\langle Eh,U_k\rangle=-i(\hat F(-k-1)-\hat F(k+1))$, using that $F$ is odd. Hence
  $\|\Pi Eh\|^2\le2\sum_{1\le|j|\le n}|\hat F(j)|^2$.
- $\|g\|_2=\sqrt\pi$, and $\|g'\|_2\le m\sqrt\pi$ by Bernstein's inequality.
- Integration by parts on each arc: the phase derivative has constant sign, $|\Phi_j'|\ge\Lambda(s_1-s_*)$ (using
  $n\le\Lambda s_*$), $|\Phi''|\le\Lambda c_1$, and the boundary terms vanish since $\chi=0$ at the arc ends.
  This gives $K_m$ and the formula for $n_0$ exactly.
- $\Lambda s_*\ge n+m$ follows from the hypothesis on $D$, so `prop:remainders` applies for every $l<m$. When
  $n<m$ (possible only for very large $\varepsilon$, where $n_0$ is small), this uses the extension to $l\ge n$
  stated in §4.3. I checked it: for $l\ge n$ both partial sums have one-signed index ranges, each with hypothesis
  $\Lambda\sin\psi\ge n+l+1$.
- $\alpha$ recomputed by bisection with certified leading-minor positivity [arb]:

  | $m$ | $\alpha$ | $n_0$ | $C$ for $n\ge n_0$ | $\sqrt{n_0+m}$ |
  |---|---|---|---|---|
  | 2 | $0.11958031$ | $326941.9$ | $62.647$ | $571.79$ |
  | 3 | $0.01412645$ | $27727046.9$ | $649.49$ | $5265.648$ |
  | 4 | $0.00117807$ | $4.657\cdot10^9$ | $8993.0$ | $68243$ |

  All match the text.
- Constants depend only on $(m,\varepsilon)$, so the bound is uniform in $n$ and $D$.

### 4.5 Item 5: Lemma E, HD$_3$, Theorem 3

- **Lemma E.** The identity $q_{k+2}d_{k+2}-q_{k+1}d_{k+1}=-q_{k+2}e_{k+1}-d_{k+1}^2$ was re-derived.
  $a_-=0.16070572$ and $\bar\eta=0.58035286$ [arb].
- **HD$_3$.**
  - The Lagrange/leading-coefficient system $b_2(1-\eta[x_0,x_1,x_2])=h[x_0,x_1,x_2]$ was re-derived, with
    $|\eta[x_0,x_1,x_2]|\le(1+a_-)/2$.
  - Bounds used: $|\ell_j(x_s)|\le\bar\ell_j(s)$, $|\eta_j|\le j/\Lambda^2$,
    $|\gamma_{n+s}/\gamma_{n+i}|\le(1+(s-i)/3)r^{s-i}$.
  - Tails [arb]: $T_i=21.97510079$, $91.91229014$, $96.47167608$. Then $B_V=231.02700$ and $C=205.28581$.
  - Actual tails for $m=3$ are $0.416$, $2.496$ and $4.309$ (`dual_gram.txt`).
- **Theorem 3.** The case split covers every $(n,D)$. The threshold $1.17(n+1)\ge1.5(n+3)/\sqrt2$ holds iff
  $n\ge18.40$. The final constant is $\sqrt{n_0+3}=5265.648<5266$.

### 4.6 Item 6: §6.4, Theorem 4, Corollary 4′

**Lemma A.** (a) holds because $\theta+2\rho=(1+2\theta)/3<1$. (b) $|Q|\le|\Lambda'|/|\mu+1|<(\theta+\rho)/(1-\rho)$,
with $(\theta+\rho)/(1-\rho)=0.899244$. (c) The real tails lie in $[0,w_*]$, giving $Q\le r$, and the recursion
follows from $a_j(\mu+1)=a_{j+1}(\mu)$. Sampled on polydisc boundaries and interiors (`bessel_checks.txt`):
$|a_1|\le0.197$, $|w|\le0.266$ and $|Q|/(|\Lambda'|/|\mu+1|)\le0.679$.

**Lemma T.** Cauchy on discs of radius $\rho(\nu+1)$ gives (b). Differentiating the recursion gives
$u(\mu)=Q(\mu)^2(2+u(\mu+1))$, which iterates to $u\in(0,2r^2/(1-r^2)]$ because $|u|\le\theta/\rho$ is bounded.
Numerically $|\tau''|$ is at most $0.009$ of its bound.

**Lemma Z.** The identification $\tau_i=T_i(k)$ uses analytic continuation in $\Lambda'$. $T_i=O(\nu_0+1)$ on
discs of radius $\rho(\nu_0+1)/2$. $Y_j-x_1^j$ has monomials of degree $\le j-1$ only, so Cauchy and Faà di Bruno
give (6.4).

**Proposition HD$_m$.**
- Step 1: the induction uses spacing $\ge1$.
- Step 2: $A_0$ is unitriangular with entries $\le\binom jl3^{j-l}$ for $n\ge m$, and $|(A_1)_{lj}|\le K'/n$ in
  both cases $j-1-l\gtrless0$. The Neumann series needs $n\ge2mKK'$.
- Step 3: Newton's formula is exact. The $m$-th divided difference of $p$ vanishes. The remainder coefficient is
  $O(n^{-2})M$.
- Step 4: $|\gamma_{k+1}/\gamma_k|\le\frac43r<1$, so $M\le\max|w|/|\gamma_{n+m-1}|$.
- Every constant depends only on $(m,j,l,\theta)$, so the bounds are uniform in $n$ and $\Lambda\in(0,\theta(n+1)]$.

**Theorem 4.**
- $1.17(n+1)\ge1.5(n+m)/\sqrt2$ holds iff $n\ge9.70058m-10.70058$ [arb], so $n\ge10m$ suffices.
- The below, above and finite-$n$ cases cover all $(n,D)$, and R3 handles the finitely many remaining $n$.
- **Non-stationary-phase $\lambda_{\min}$ bound:** valid, with constants depending on $(m,\varepsilon)$ only.

**Corollary 4′.** Valid by R2, which is legitimate for good pairs (§4.1). No reflection $x\mapsto1-x$ is needed.

Actual dual tails for $m=4$ ($n\le1024$) are at most $8.2$, bounded in $n$ as HD$_m$ predicts.

### 4.7 Item 7: numerics

- Every numerical statement in §0, §7 and §8 is tagged [numerical] or [heuristic], and none is used in a proof.
- "Best tested basis $1.69/1.89/2.19$ for $n=m=32/64/128$" (grid step $0.05$) matches `equal_kernel_cross.txt`.
- The §8 statement that $D/n=1.5$, $m=n$ satisfies `prop:remainders` with $\delta\approx0.14$ is correct:
  $\sin(\phi_0-\delta)\ge2/2.25$, which gives $\delta\le0.136$, $a\approx3.51$ and a bound of about $4.79$.

## 5. Novelty

- **Citing works.** OpenAlex lists 34 citing works of the source paper (Nazarov–Oberlin–Thiele, W2963928614),
  including three from 2026: arXiv 2611.02768 (modulation-invariant bilinear multipliers), J. Fourier Anal. Appl.
  2026 (multi-frequency oscillation estimates), Math. Z. 2026 (Stein–Wainger variational estimates). All use the
  multi-frequency Calderón–Zygmund decomposition or `eq:BE` as a tool. None constructs bounded orthonormal bases.
  The source paper itself constructs such bases only in the well-separated case and the well-localized case
  ($\xi_N-\xi_1\le C_\epsilon N^{1-\epsilon}|I|^{-1}$) and says it knows no general construction. Two clusters at
  distance $\asymp n$ fall in neither case.
- **Riesz-basis and Lyubarskii–Seip type results.** These concern infinite spectra and Riesz bases of exponentials:
  Kadets 1/4, Avdonin, Pavlov / Hruščev–Nikolskii–Pavlov, Lyubarskii–Seip (Rev. Mat. Iberoam. 13 (1997), $(A_p)$
  characterization of complete interpolating sequences; J. Amer. Math. Soc. 15 (2002), weighted Paley–Wiener
  spaces), Kozma–Nitzan (finite unions of intervals). All require separated, or at least uniformly discrete,
  spectra. A spectrum with multiplicities $n$ and $m$ is maximally non-separated. None of these results bounds the
  sup norms of an orthonormal basis of a finite span after a change of density. No overlap.
- **General finite-dimensional theory.**
  - Lewis's change of density (1978) gives, for any $N$-dimensional subspace, a density with
    $\sum|f_j|^2\equiv N$ (flat kernel), but not uniformly bounded $f_j$. Random rotation gives
    $O(\sqrt{\log N})$, the route already excluded in `NOTE.md`.
  - Uniformly bounded orthonormal bases are known for special spaces, e.g. Bourgain's bases of homogeneous
    holomorphic polynomials on the sphere in $\mathbb C^2$ (1985), with extensions discussed in arXiv 1506.05694.
    They do not cover the present spaces.
  - This supports the constructor's remark (lines 600–601) that a "flat basis from bounded kernel density" lemma
    for $V$ must use the structure of $V$.
- **Bessel tools.**
  - DLMF 10.10.2 (the S-fraction).
  - Muldoon 1995 and Landau 1999 (monotonicity in the order and order derivatives of $J_{\nu+1}/J_\nu$).
  - Ifantis–Siafarikas and later Riccati-type work (ratio bounds; the modified-Bessel analogues are due to
    Segura).
  - Lorentzen–Waadeland (Worpitzky).
  - We found no explicit contraction bounds for the first and second differences in the order (R1) and no
    polydisc bound uniform up to $\Lambda\le\theta\nu$ (Lemma A). Both are routine consequences of classical tools;
    their use here is new.
- **Verdict.** Theorems 1–4 and Corollary 4′ are new as far as we can tell. The configuration appears only in the
  source paper's open question and in this project's paper. Lemma S, Lemma H/HD$_3$/HD$_m$ (Newton extrapolation in
  the node variable $\tau$) and the use of order-analytic continuation are new in this context. Claims (ii) and (v)
  should cite M3.
- **Searches** (web, 2026-12-09):
  - "uniformly bounded orthonormal basis span of exponentials";
  - "exponential polynomials … orthonormal basis uniformly bounded … two clusters";
  - "Nazarov Oberlin Thiele orthonormal basis universally bounded";
  - "Lyubarskii Seip weighted Paley–Wiener … change of density orthonormal basis bounded";
  - "Lewis change of density … uniformly bounded orthonormal basis";
  - "ratio of Bessel functions analytic in the order continued fraction Worpitzky";
  - "Worpitzky theorem statement".

## 6. Files in `code_hostile_D/`

Evidence only. Single-threaded, run with `nice -n 10` and a `timeout`.

- `consts.py` / `consts.txt`: [arb] recomputation of every constant in §3, §4.2, §4.3, §5, §6.2, the switching
  inequalities of Theorems 3 and 4, and the kernel constants of §8.
- `bessel_checks.py` / `bessel_checks.txt` (`.log` is a copy of the output):
  - R1(a)(b), the spacing and Lemma E stress test ($n\le4096$);
  - a Lemma S(d) check;
  - Lemma A polydisc sampling;
  - Lemma T ($\tau'$ range and $\tau''$ bound).
- `dual_gram.py` / `dual_gram.txt` (`.log` is a copy):
  - (1) actual dual-vector tails for $m=2,3,4$ in the below regime;
  - (2) $\|X\|^2$, its ratio to the Sonine bound, and $\sup|r_l|$ in the above regime, $m=2$.
