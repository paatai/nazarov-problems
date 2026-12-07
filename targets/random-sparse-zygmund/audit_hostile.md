# Hostile audit (with literature duty) — random-sparse-zygmund (W001-Q5, N233)

Auditor: hostile auditor (first audit). Audited versions: `constructor_A.md` and `NOTE.md` as of 2026-12-07 (first versions), `code_A/`.
Established inputs used after checking their hypotheses: `paper/zygmund-union/main.tex` ([ZU]) Lemma 2.1, 2.2, 2.4, Prop. 3.4, proof of
Thm 1.5 (Step 0) and Thm 1.7. Audit code: `code_audit/` (numpy/mpmath, 2 threads, outputs `*.txt`).
Status: **FINAL** (first audit).

## 1. Summary

**No fatal error found.** Every claim tagged [proved] in `constructor_A.md` is correct as stated, or correct after a local fix that is
fully specified in §6. Specifically:

- A0.1–A0.5, A2, A3, A4.0–A4.3, A5.3 are **VALID** (A4.1–A4.3 are unconditional; only Nazarov's Turán lemma via [ZU, Lemma 2.4] is used).
- A1 is **VALID WITH FIXES**. The cited selector theorem is stated in [T95] for functions on $[0,1]$ with the bound in the Lorentz
  norm (the combined estimate is [T95, (2.7)], not (2.4)–(2.6)), and the application to the complex system $(e_j)$ needs a two-line
  real/complex reduction (Fix F1). Only constants change. A4.4, A5.1, A5.2 inherit this fix and are otherwise VALID (A4.4 also uses
  [N93, Thm 3.6], whose statement is quoted correctly).
- A6: the small-ball equivalence, the bound $R(A_n)\ge N(N-1)/(2n-2)$ and the implication (ML) ⟹ Q are VALID. The claim
  "(ML) is equivalent to Q" is **VALID WITH FIXES**: it holds only up to the probability level (0.995 versus 0.99) (Fix F2; the
  same wording is in NOTE R8).
- One **INVALID** statement, not used anywhere: the consequence drawn from Conjecture B in A6, "Hence (A0.2) Q holds with a
  polynomial $F$", is false. No function $F$ satisfying Q can be polynomial. For an arc of length $m\approx1/n$ there is a
  deterministic bound $\lambda_{\min}\le m\,((2\pi nm)^{N-1}/(N-1)!)^2$, which forces $\log(1/F(m))\ge(2p-o(1))\,m^{-p}\log(1/m)$
  as $m\to0$ (audit Lemma S, §3.8; numerics in §4). Conjecture B itself (fixed $m$, $n\to\infty$) is unaffected (Fix F3).
- NOTE §2 asserts "Q ⟺ (for every $m$) a bounded 0.99-quantile". Only ⟹ holds; the converse is unproved and is not used (Fix F4).
- There are cosmetic issues in A0.1(b), A0.5 and NOTE §5 (Fix F5).

**Literature.** Q (W001-Q5) is **still open as far as we can tell**. Searches on 2026-12-07 extend the openness check of 2026-12-06.
The large-set consequence of A1 (Bourgain's random $\Lambda(q)$ theorem plus Hölder) is **KNOWN in substance**: Iosevich–Mayeli
(ACHA 2025) and Iosevich–Jaming–Mayeli (arXiv:2502.13786, Thm 3.7) prove it for finite groups, and the circle case is the same
argument. A2's progression counts are standard second-moment facts. All results on the random spectrum $A_n$ (A4.1–A4.4, A5.1–A5.2,
A2.3/A4.3 as statements about $F$) are **NEW AS FAR AS WE CAN TELL**. The A0 reductions adapt [ZU]/[N93] routinely.

**Audit numerics** (§4) all agree with the claims. Seven exact checks pass: the sinc inequality, the Fejér-tail lemma (worst ratio
0.24 of the bound), A2.2, the residue-class identity, the window identity, the near/far chain, and local sparsity. The constructor's
numerical claims (67 of 72 runs; ratio range 0.014–1; 30 runs at least 0.99) reproduce exactly from `code_A/random_min.txt`. The
small-$m$ obstruction is confirmed: at $m=1/n$ the exact $\lambda_{\min}$ has $\log\lambda_{\min}/\log m=7.4,\dots,53.8$ for
$n=16,\dots,512$.

## 2. FINAL VERDICT per claim

| Claim | Verdict | Novelty |
|---|---|---|
| A0.1 (a) monotonicity, (b) residue classes, (c) Turán fallback $c_J(m)$ | VALID (cosmetic F5a: max over nonempty classes) | KNOWN ([ZU, Lemma 2.1, Thm 1.5 Step 0]; [N93, Thm 1.4]) |
| A0.2 uniformization | VALID | routine, new as stated |
| A0.3 Q ⟸ (BS) (prob. 0.991), Q ⟹ (BS) | VALID (needs A1 with F1) | routine adaptation of [ZU, Prop. 3.4] |
| A0.4 remark on levels | VALID | — |
| A0.5 bathtub, unions of $\le n-1$ arcs | VALID (cosmetic F5b in the arc count) | KNOWN in substance ([ZU, Thm 1.7] observation; bathtub principle) |
| A1 Bourgain/Talagrand citation, Lemma A1.1, Cor. A1.2 | VALID WITH FIXES (F1: citation of [T95, (2.7)], real/complex reduction, constant) | KNOWN in substance (B89, T95; finite-group version: Iosevich–Mayeli 2025, Iosevich–Jaming–Mayeli 2025) |
| A2.1 APs and runs in $A_n$ (second moment) | VALID | KNOWN (standard) |
| A2.2 progression polynomial, $\gamma_\ell$ | VALID | elementary; new as stated |
| A2.3 $F(m)\le\gamma_{\ell_2}^{-1}m^{2\ell_2-1}$ | VALID (far from sharp as $m\to0$, see Lemma S) | NEW AS FAR AS WE CAN TELL |
| A3.1 and (a′)(b′)(c′) | VALID | standard union bounds; new as stated |
| A4.0 near/far splitting | VALID | method of [ZU]/[N93]; new as stated |
| A4.1 $k\le c(m)n^{1-p-\varepsilon}/\log n$, $C\le2/c_s(m)$ | VALID | NEW AS FAR AS WE CAN TELL |
| A4.2 Q for periodized $k$-arc sets, one event | VALID | NEW AS FAR AS WE CAN TELL |
| A4.3 sharp exponents $2\ell_1-1$, $2\ell_2-1$ (fixed $m$) | VALID | NEW AS FAR AS WE CAN TELL |
| A4.4 Zygmund windows, $k\le c(m)n^{(3(1-p)-\varepsilon)/2}$ | VALID modulo [N93, Thm 3.6] and B89/T95 (with F1) | NEW AS FAR AS WE CAN TELL |
| A5.3 Fejér tail $\le3k/(\pi(L+1))$ | VALID | elementary; likely folklore |
| A5.1 Fourier-tail criterion | VALID modulo B89/T95 (with F1) | NEW AS FAR AS WE CAN TELL |
| A5.2 (1)–(3) arcs, fixed sets, compact families | VALID modulo B89/T95 (with F1) | NEW AS FAR AS WE CAN TELL |
| A6 equivalent forms 1–4 | VALID (form 2 with the stated 0.001 slack) | routine |
| A6 $R(A_n)\ge N(N-1)/(2n-2)$ | VALID | elementary |
| A6 (ML) ⟹ Q | VALID modulo B89/T95 | — |
| A6 "(ML) is equivalent to Q" | VALID WITH FIXES (F2: probability levels) | — |
| A6 obstacle analysis items 1–6 | labeled [heuristic]; no false mathematical claim found (item 3's $\Lambda(q)$-failure test is correct) | — |
| A6 Conjecture B | conjecture (not audited as a claim) | — |
| A6 "Hence (A0.2) Q holds with a polynomial $F$" | **INVALID** (Lemma S); fix F3 | — |
| A7 numerics | evidence only; exactness of the Gram computation verified; summary statistics reproduced | — |
| NOTE §2 "Q ⟺ quantile condition" | VALID WITH FIXES (F4: only ⟹) | — |
| NOTE R1–R9 tags | consistent with constructor except R8 "equivalent" (F2) | — |

## 3. Detailed checks

### 3.1 Setting and quantifiers
NOTE §2 states Q with $F$ chosen first, then $n\ge n_0$, then one event for all $E$ (and all $P$). The constructor uses this reading
throughout. Two reading conventions are harmless: "$n^p$ elements" read as $\lfloor n^p\rfloor$, and spec $P\subset A$. Every positive
result was checked for the quantifier order "one event, all $E$ (all $D$, $k$, $m$ in the stated range)". A3.1, A4.1–A4.3,
$\Omega^Z_n$ and the A1 event do not depend on $E$, $D$, $k$ or $m$ (for A4.3: on fixed $m$ only, as stated).

### 3.2 A0
- **A0.1(a)** Rayleigh quotient monotone in $E$; for $\Lambda\subset\Lambda'$, $L^2_\Lambda\subset L^2_{\Lambda'}$. ✓
- **A0.1(b)** $\hat\chi_E(r)=\hat\chi_F(r/D)$ if $D\mid r$, else $0$. So the subspaces $L^2_{\Lambda_\rho}$ are orthogonal in $L^2(E)$
  and in $L^2(\mathbb T)$, and $T_E$ is block diagonal over residue classes. The map $g\mapsto e_\rho\,g(D\cdot)$ is an isometry
  $L^2_{\Lambda'_\rho}\to L^2_{\Lambda_\rho}$ with $\int_E|e_\rho g(Dx)|^2=\int_F|g|^2$ ($x\mapsto Dx$ preserves $\mu$). Hence
  $\lambda(E,\Lambda)=\min_\rho\lambda(F,\Lambda'_\rho)$ over **nonempty** classes. Checked numerically in §4 (check 4: 0 mismatches
  in 30 random cases).
- **A0.1(c)** [ZU, Lemma 2.4]: $c_1=m$, $c_2=\beta(m)=m-\sin(\pi m)/\pi\ge\pi^2m^3/12$, $c_J=\frac m2(\frac m{28})^{2J-2}$ for $J\ge3$.
  The constructor's uniform formula is smaller for $J\le2$ ($m/2\le m$; $m^3/1568\le\pi^2m^3/12$) and nonincreasing in $J$, so it holds
  for $\#\Lambda\le J$. ✓
- **A0.2** For $m<m_n$, $n\in\{n':m_{n'}>m\}$, so $N_n\le N^\sharp(m)$, which is finite since $m_{n'}\to0$. The two cases cover all $E$
  on $\Omega_n$. ✓ (Note: this $F$ is in general far from polynomial near 0; see 3.8.)
- **A0.3** The (BS) ⟹ Q chain is checked against [ZU, Prop. 3.4]. (N1) comes from Cor. A1.2 with $\mu_*=1-(2C_q^2)^{-q/(q-2)}$ and
  $K_*=2$. (N2) is used only at measure $m/2$ (the proof picks $E'\subset G_t$ with $\mu(E')=m/2$), so (BS) on $[m_n,1)$ gives
  (N2) for $m\ge2m_n$. The two forms of (N2) are equivalent by the spectral theorem ([ZU, proof of Thm 1.7]). The constants $\nu$,
  $\mathcal W$ and $\Phi(m)=2\mathcal W^{\lceil4\nu/m\rceil}$ depend on $m$ only. Probability: $0.991+0.999-1=0.99$. ✓
  Q ⟹ (BS) with $N\equiv0$, $K=1/\min(F,1)$ at level 0.99, as the constructor says. ✓
- **A0.5** $h=|f|^2$ is a real trigonometric polynomial of degree $\le n-1$. If $h$ is nonconstant, its level sets are finite, so
  $t\mapsto\mu\{h<t\}$ is continuous and the bathtub principle applies. The count "$\{h<t_m\}$ has $\le n-1$ components" is correct,
  but the sentence "the signs alternate at each sign change" does not prove it: tangential zeros, where $h-t_m$ does not change sign,
  must be counted with multiplicity. A correct three-line count is given in F5b. ✓ after cosmetic fix.

### 3.3 A1 (large sets)
- **Statement of the cited theorem.** [B89, Thm 1] gives the existence of a random $\Lambda(q)$ subset of size $n^{2/q}$ for uniformly
  bounded orthonormal systems. [T95, Thm 1.1] is stated for functions on $[0,1]$, orthogonal in $L^2$ (not necessarily orthonormal),
  with $\|\varphi_i\|_\infty\le1$, selectors of mean $n^{2/q-1}$. The improved form with the Lorentz norm $\|\cdot\|_{q,1}$ and the
  expectation of the supremum is [T95, (2.7)] (proved in §2 from (2.4)–(2.6)). The constructor cites "§2, (2.4)–(2.6)". The intended
  statement is (2.7), and $\|\cdot\|_q\le c_q^{-1}\|\cdot\|_{q,1}$ converts it.
- **Real versus complex.** The constructor addresses complex *coefficients* ("cost a factor 2"), not complex-valued *functions*
  $e_j$. Bourgain's theorem is stated and proved for real-valued orthogonal systems. The expository article on [B89]
  (Jung–Langowski–Ortiz–Vu, Expo. Math. 43(5) (2025), arXiv:2504.18533) notes this and applies it to $(e^{2\pi ik\theta})$ by
  taking real and imaginary parts. [T95] is written in the same real setting. A rigorous application to $(e_j)$ needs the
  reduction in F1. With it, $C_q$ changes by an absolute factor. No other effect.
- **Model coupling.** $S$ (selectors) conditioned on $\#S=M$ is uniform. Taking a uniform $N$-subset of $S$ when $M\ge N$ gives a
  uniform $N$-subset of $[n]$ contained in $S$. ✓ Chernoff: $\mathbb P(\#S<\frac12\mathbb E\#S)\le e^{-\mathbb E\#S/8}$ with
  $\mathbb E\#S=n^{2/q}\ge2N$ for large $n$ since $2/q>p$. ✓ Markov at level $4000K(q)$ against $\mathbb E\Lambda_q(S)\le2K(q)$ gives
  $1/2000$. ✓ Total failure probability $\le0.001$. ✓
- **Cor. A1.2.** Hölder with $r$ and $q/2$. For $|\psi|\le1$ and $r\ge2$ (true since $q<2/p<4$),
  $\|\psi\|_r\le\|\psi\|_2^{2/r}$. Large-set bound: $\int_{\mathbb T\setminus E}|f|^2\le C_q^2\mu(\mathbb T\setminus E)^{1/r}\|f\|^2\le\frac12\|f\|^2$. ✓
  $\Lambda_q$ passes to subsets and to rescaled classes since $\|e_\rho g(D\cdot)\|_q=\|g\|_q$. ✓

### 3.4 A2
- Uniform-model facts (i)–(iii): $\pi_t=(N)_t/(n)_t$. (ii) holds since $(N-i)/(n-i)$ decreases in $i$. (iii) holds since
  $\prod(1-i/N)\ge1-t^2/(2N)\ge\frac34$. ✓
- **A2.1(a)** $\#\mathcal P\ge n^2/(8(\ell-1))$. ✓ Overlap classes:
  - Disjoint pairs give $\le(\mathbb EX)^2$ by (ii).
  - Pairs sharing $2\le j\le\ell-1$ elements: at most $\binom\ell2^2\le\ell^4$ choices of $P'$ per $P$, each term
    $\le\delta^{\ell+1}$.
  - Pairs sharing one element: $\le\ell^2n$ choices of $P'$ per $P$, each term $\le\delta^{2\ell-1}$.

  The ratios $n^{-2}\delta^{1-\ell}\to0$ and $(n\delta)^{-1}\to0$ hold as claimed. ✓
- **A2.1(b)** Runs: $\le2(\ell-1)$ overlapping runs per run, each term $\le\delta^{\ell+1}$; ratio $C\ell/(n\delta^{\ell-1})\to0$. ✓
- **A2.2** $f=e_a(1-e_d)^{\ell-1}$, $\|f\|^2=\binom{2\ell-2}{\ell-1}$, $|2\sin\pi y|\le2\pi|y|$. ✓ Numerically: exact $\lambda_{\min}$ below
  the bound for $\ell=2..7$, $m\in\{0.1,0.25,0.5\}$; at $\ell=2$ it equals $\beta(m)$ (check 3).
- **A2.3** For fixed $m$ the Q event (prob. $\ge0.99$) and the A2.1(a) event (prob. $\to1$) intersect for large $n$. ✓ Also valid for
  the fixed-$m$ form Q$_{\rm w}$. Exponent bookkeeping: for $p\in(\frac12,\frac35)$, $\ell_1=2$, $\ell_2=4$ (exponents 3 and 7). ✓

### 3.5 A3 (local sparsity)
- **Reduction to $D,y\in[1,n]$.** If $A\cap P(D,y,J)\neq\emptyset$ it lies in $P(D,y',J)$ with $y'=\min(A\cap P)$. For $D\ge n$ at
  most one point. ✓
- **(a)** $\binom{2M+1}{s+1}\delta^{s+1}\le(3n^{-\varepsilon})^{s+1}/(s+1)!$, union over $n^2$, and $\varepsilon(s+1)\ge4$. ✓
- **(b)** Hypergeometric count; Hoeffding (1963, Thm 4) convex-order comparison with $\mathrm{Bin}(J',\delta)$, $J'\le J$; Chernoff
  $(e\delta J/t)^t\le(e/6)^t\le2^{-t}$ for $t\ge6\delta J$; $t\ge5\log_2n$ gives $n^{-5}$; union over $n^3$. ✓
- **(c′)** Consecutive elements of a component are at distance $\le L$ (otherwise no edge crosses the gap, contradicting
  connectedness). So $s+1$ points of one component lie in $sL+1\le M+1$ consecutive integers. ✓ Numerically (check 7, $n=8192$,
  $p=0.6$): the maximum number of points of $A_n$ in an AP segment of $2M+1=13$ terms over all $D$ and residues is 5, below $s=20$.

### 3.6 A4
- **A4.0** $T=B+X$; $\langle Bc,c\rangle\ge c_J(m)\|c\|^2$ by A0.1(c) per cluster; Weyl; Schur for Hermitian $X$. ✓ (check 6: chain
  verified in 60 random instances).
- **A4.1**
  - $|\hat\chi_F(r)|\le k/(\pi|r|)$ for $F\in\mathcal A_k$. ✓
  - The shells $U_i$ contain exactly $2^iL$ integers. Near shells ($2^iL\le2M+1$) hold $\le s$ points each, total
    $\le2sk/(\pi L)$. Far shells ($2M+1<2^iL<n$, at most $\log_2n$ of them) hold $\le6\delta2^iL+5\log_2n$ points each, total
    $\le\frac k\pi(6\delta\log_2n+\frac{10\log_2n}{2M+1})$. ✓
  - Two sides: $\|X\|\le\frac{4sk}{\pi L}+\frac{2k}\pi(6\delta+\frac5M)\log_2n$ (using $\frac{10}{2M+1}\le\frac5M$). ✓
  - $L=\lceil16sk/(\pi c_s)\rceil$ gives the first term $\le c_s/4$, and $sL\le M$ is part of the definition of $\kappa$. ✓
  - Lower bound for $\kappa$: both constraints are linear in $k$, and the second is dominated by $5/M\gg\delta$, giving
    $\kappa\ge c(m)n^{1-p-\varepsilon}/\log n$. ✓
- **A4.2** If $k>\kappa(m,n)$ then $n\in\{n':\kappa(m,n')<k\}$, so $N_n\le N^\natural_k(m)$, which is finite since
  $\kappa(m,n')\to\infty$. One event $\Omega_n$ for all $k$. ✓
- **A4.3**
  - $s_j$ bookkeeping is correct ($s_j=\ell_j$ unless $j/(1-p)\in\mathbb Z$).
  - $\mathbb P((\Omega^{(c_j)}_n)^c)\le C_mn^{j-(s_j+1)(1-p)}\to0$. ✓
  - Clusters at scale $L_m$ have $\le s_j$ points. The near/far bound uses (a′) with $s$, which is why $L_m$ contains $16s$. ✓
  - The lower bounds come from A2.1(b) with $d=1$ (an arc) and A2.1(a) (a periodized arc). ✓
  - The upper and lower exponents agree when $j/(1-p)\notin\mathbb Z$. ✓
- **A4.4**
  - **Probability of $\Omega^Z_n$.** The pairs with common difference form disjoint paths, and a path with $e$ edges has a matching
    of size $\lceil e/2\rceil$, so $2t$ pairs contain $t$ disjoint pairs. Count: $n^2W\cdot W^t/t!\cdot\delta^{2t}$ with
    $W\delta^2\le n^{-\varepsilon}$ and $\varepsilon t\ge4$. ✓
  - **Step (1).** $C_q^2(3k/(\pi L'))^{1/r}\le C_q^2(3/(\pi\Gamma))^{1/r}\le c_*/8$. ✓
  - **Step (2).** Window identity: pairs at distance $\nu<W$ share a window for $W-\nu$ offsets $\theta$, and $\hat\varphi=0$ beyond
    $L'<W$. Verified exactly in check 5 (relative error $2\cdot10^{-15}$).
  - **Step (3).** [N93, Thm 3.6] with $\epsilon=1$ gives $\exp(-B_\rho/m^3)$. $R=0$ (one point) gives $m$; taking the min over
    $\rho\le R_0$ handles non-monotone $B$. $\|h\|_4^2\le(1+R_0)^{1/2}\|h\|^2$ by [ZU, Lemma 2.2]. $\|\psi\|^2\le3/(\pi\Gamma)\le c_*^2/(4(1+R_0))$. ✓
  - **Step (4).** $|Y|\le k/(\pi W)$; row support from (b′) on the rescaled class; Schur. ✓
  - $\kappa'\gtrsim n^{(3(1-p)-\varepsilon)/2}$, since $(3(1-p)-\varepsilon)/2<2(1-p)-\varepsilon$ for $\varepsilon<1-p$. ✓
  - The event $\Omega^{(b)}_n\cap\Omega^Z_n\cap\{\Lambda_q\le C_q\}$ is independent of $D,k,F$. ✓

### 3.7 A5
- **A5.3**
  - $\mu(F\triangle(F-h))\le2k|h|$. ✓
  - Average of $4\sin^2(\pi\nu h)$ over $[0,H]$ is $2(1-\mathrm{sinc}(2\pi\nu H))$. ✓
  - $1-\mathrm{sinc}\,x\ge\frac1{12}\min(x^2,1)$. ✓ All three cases are correct; numerically the minimum ratio is 1.90 (check 1).
  - With $H=1/(2\pi(L+1))$, $\min\{1,4\pi^2\nu^2H^2\}=w_L(\nu)^2$, giving $\le6kH=3k/(\pi(L+1))$. ✓
  - Numerically the worst ratio to the bound over random and adversarial unions of up to 200 arcs is 0.24 (check 2).
- **A5.1**
  - $\int\varphi|g|^2$ involves only pairs at distance $\le L$, which lie in a common cluster at scale $L$, so it splits exactly
    over clusters. ✓
  - Per cluster: A0.1(c) and $\|g_C\|_4^2\le\sqrt{\#C}\|g_C\|^2$. ✓
  - Global: Cor. A1.2 on the rescaled class. ✓
  - $\theta_s(m)$ is well defined and increasing in $m$. ✓
- **A5.2**
  - (1) Lemma A5.3 with $L=\lfloor M/s\rfloor$. ✓
  - (3) $I-\sigma_L$ are contractions converging strongly to 0, hence uniformly on totally bounded sets. The event does not depend on
    $E$; $n_0$ depends on the family; monotonicity of $\theta_s$ handles $\mu(E)\ge m_0$. ✓
  - (2) is the special case of a one-set family. ✓

### 3.8 A6, and the small-m obstruction (new, audit Lemma S)
- **Equivalent forms.**
  - Form 2 (BS) with 0.001 slack: as in A0.3. ✓
  - Form 3: A0.5 is deterministic. ✓
  - Form 4 (small ball): both directions are deterministic. ✓
- **$R(A_n)\ge N(N-1)/(2n-2)$**: pigeonhole over $2(n-1)$ nonzero differences. ✓
- **(ML) ⟹ Q.** On the A5.1 event non-fine sets have $\lambda\ge c_s/2$. Take $K'=\max\{K,2/c_s\}$. Probability
  $0.995+0.999-1-o(1)\ge0.991$, then A0.3. ✓
- **Q ⟹ (ML)** holds with $N\equiv0$ *at level 0.99*, not 0.995. So "equivalent" is false as written (F2). There is no general
  amplification from level 0.99 to level 0.995: the random variables $\sup_{\mu(E)=m}C(E,A_n)$ could be tight only at level
  $0.99+\eta$, $\eta<0.005$.
- **Obstacle items 1–6** are labeled heuristic. The rigorous fragments in them are correct:
  - HS formula and pigeonhole;
  - interval counts at scale $n^{1-p+\varepsilon}$ (A3 plus a Chernoff lower tail with a union over $n$ intervals);
  - failure of $\Lambda(q)$ for $q>2/p$: $|D_A|\ge N/2$ on $|x|\le1/(10n)$, so $\|D_A\|_q/\|D_A\|_2\gtrsim n^{p/2-1/q}$;
  - window exponent $1-(1-p)/\beta$.
- **Conjecture B, consequence "Q holds with a polynomial $F$": INVALID.**

  **Lemma S (audit).** Let $\Lambda\subset\{a+1,\dots,a+n\}$, $\#\Lambda=N\ge1$, and let $E$ be an arc with $\mu(E)=m$. Then
  $$\lambda(E,\Lambda)\le m\Bigl(\frac{(2\pi nm)^{N-1}}{(N-1)!}\Bigr)^2.$$
  *Proof.* Write $\Lambda=\{\lambda_1<\dots<\lambda_N\}$, $E=[x_0,x_0+m]$, $t_j=m\lambda_j$. For $c_j=e^{-2\pi i\lambda_jx_0}w_j$ with
  $w_j=\prod_{k\ne j}(t_j-t_k)^{-1}$:
  $$\int_E\Bigl|\sum c_je_{\lambda_j}\Bigr|^2=m\int_0^1\Bigl|\sum_jw_je^{2\pi it_ju}\Bigr|^2du .$$
  The inner sum is the divided difference of $t\mapsto e^{2\pi itu}$ at $t_1,\dots,t_N$. By Hermite–Genocchi its modulus is
  $\le(2\pi u)^{N-1}/(N-1)!$. Moreover $\|c\|\ge|w_1|\ge(t_N-t_1)^{-(N-1)}\ge(nm)^{-(N-1)}$. ∎

  *Consequence.* If $(F,n_0)$ satisfy Q, then the Q event is nonempty for every $n\ge n_0$. So for every $m$:
  $F(m)\le\lambda(\text{arc of length }m,A_n)\le m((2\pi nm)^{N_n-1}/(N_n-1)!)^2$. Take $n=\lceil1/m\rceil$ for $m\le1/n_0$ (so
  $nm<2$ and $N=\lfloor\lceil1/m\rceil^p\rfloor\ge m^{-p}-1$). Then
  $$F(m)\le m\Bigl(\frac{4\pi e}{N-1}\Bigr)^{2(N-1)},\qquad \log\frac1{F(m)}\ge(2p-o(1))\,m^{-p}\log\frac1m\quad(m\to0).$$
  So no admissible $F$ is polynomial; indeed $F(m)=o(\exp(-m^{-p'}))$ for every $p'<p$. For $n\le K/m$ the Turán fallback gives
  $\log C(E,A_n)\le2(K/m)^p\log(28/m)$, so $m^{-p}\log(1/m)$ is the true order of this deterministic small-$m$ regime. Whether $F$
  can be of this order overall depends on the intermediate range of $n$, which is part of Q. Lemma S is deterministic and does not
  contradict any fixed-$m$ statement (A2.3, A4.3, Conjecture B). It refutes only the polynomial-$F$ consequence.
- **A7.** `code_A/random_min.py` computes $T_E$ from the exact cell Fourier coefficients $(1-e^{-2\pi ir/G})/(2\pi ir)$ with $r$
  reduced to $[-G/2,G/2)$; all differences are $<G/2$, so the reported values are exact upper bounds for $\inf\lambda$ (up to
  floating point). Reproduced from `random_min.txt`:
  - 108 runs;
  - for $p\in\{0.55,0.6\}$, 67 of 72 minima come from periodized starts;
  - best$/v_{\ell_{\max}}\in[0.014,1.000]$, $\ge0.99$ in 30 runs.

### 3.9 NOTE.md
- §2: "Q ⟺ for every $m$: $\sup_{n\ge n_0}q_{0.99}(\sup_{\mu(E)=m}C)<\infty$". Q ⟹ this holds (quantile $\le1/F(m)$). The converse
  would need one event for all $m$; per-$m$ events of probability 0.99 do not intersect to probability 0.99. The same paragraph then
  says that one needs a single event, which is Q itself. Not used anywhere (F4).
- §5: "$\|Q_E\|\ge s(E)$ from two-point sets" holds with $\max_{r\in(A-A)\setminus\{0\}}|\hat\chi_E(r)|$ in place of $s(E)$. Equality
  with $s(E)$ needs a suitable $E$ (e.g. $E=\{dx\in J\}$, $d\in A-A$). This is a heuristic remark (F5c).
- Claims ledger R1–R9: tags match the constructor. R8 repeats "(ML) … equivalent to Q" (F2).

## 4. Audit numerics (`code_audit/`, outputs in `audit_checks.txt`, `small_m_obstruction.txt`)
| # | Check | Result |
|---|---|---|
| 1 | $(1-\mathrm{sinc}\,x)/(\min(x^2,1)/12)$ on $x\in(0,10^4]$ | min 1.90 (at $x\approx1$) ✓ |
| 2 | Fejér tail $/\,(3k/(\pi(L+1)))$, 400 random unions ($k<200$) + adversarial equal arcs | max 0.214 (random), 0.236 (adversarial) ✓ |
| 3 | A2.2: exact $\lambda_{\min}$ vs bound, $\ell=2..7$ | all below; $\ell=2$ equals $\beta(m)$ ✓ |
| 4 | A0.1(b) residue-class identity, 30 random cases | 0 mismatches ✓ |
| 5 | A4.4 window identity, 10 random cases | rel. error $2.3\cdot10^{-15}$ ✓ |
| 6 | A4.0 chain $\lambda\ge B_{\min}-\|X\|$, $\|X\|\le$ Schur, $B_{\min}\ge c_J$ | all 60 cases ✓ |
| 7 | A3 sanity, $n=8192$, $p=0.6$: max $\#A$ in AP segments of $2M+1=13$ terms (all $D$) | 5 ($\le s=20$) ✓; segments of $J=2,3,5,9$ terms: $\le2,3,4,5$ |
| S | Lemma S, exact $\lambda_{\min}$ (160 digits) for arcs of length $1/n$, $p=0.6$ | $\log\lambda/\log m$ = 7.39, 8.55, 18.24, 25.62, 36.31, 53.76 for $n$ = 16 … 512 (unbounded) ✓ |

## 5. Literature (duty)
**Searches (2026-12-06/07)**, extending `catalog/openness/W001_unsolved_page.md` (which lists the problem as STILL OPEN):
- web searches for the problem text (random subset, $n^p$ elements, Turán/Nazarov constant independent of $n$, uncertainty
  principle for random spectra, Remez/Turán inequality for random sparse frequencies, annihilating pairs with random spectra);
- Bourgain and Talagrand $\Lambda(q)$ papers and their expositions (Jung–Langowski–Ortiz–Vu, arXiv:2504.18533);
- citations of Nazarov's unsolved-problems page (archived Wisconsin page, last updated 2006);
- an open bibliographic index: [N93] not indexed there. The arXiv API was rate-limited, so targeted web queries were used instead.

**Closest works found:**
1. J. Bourgain, *Bounded orthogonal systems and the $\Lambda(p)$-set problem*, Acta Math. 162 (1989), Thm 1. M. Talagrand,
   *Sections of smooth convex bodies via majorizing measures*, Acta Math. 175 (1995), Thm 1.1 and (2.7). These are A1's source;
   A1 is their direct application.
2. A. Iosevich, A. Mayeli, *Uncertainty principles, restriction, Bourgain's $\Lambda_q$ theorem, and signal recovery*, Appl.
   Comput. Harmon. Anal. 76 (2025) 101734; and A. Iosevich, P. Jaming, A. Mayeli, *Uncertainty principle, annihilating pairs and
   Fourier restriction*, arXiv:2502.13786 (2025), Thm 3.7 ("uncertainty principle in the presence of randomness"). For a random
   $\Sigma$ of size $\approx|G|^{2/q}$ in a finite abelian group, $(S,\Sigma)$ is a strong annihilating pair for all small $S$, via
   Bourgain's $\Lambda_q$ constant. This is A1/Cor. A1.2 (large $E$, small complement) in the finite-group setting. **A1 is known in
   substance.** These works do not treat small $E$ (fixed $m$, constant independent of $n$), which is the content of Q.
3. F. Nazarov, A. Nishry, M. Sodin, *Log-integrability of Rademacher Fourier series…*, Algebra i Analiz 25 (2013). This is a Turán-type
   distributional inequality for random **signs**, with the event of small probability discarded. It is a different random model,
   not the random spectrum of Q.
4. Deterministic relatives that do not imply Q:
   - Kovrijkine (Logvinenko–Sereda type);
   - the Turán–Nazarov inequality and its refinements (e.g. Friedland–Yomdin, Studia Math. 218 (2013));
   - Remez-type inequalities for $\mathcal T(Q)$ with exceptional sets of measure $\lesssim1/|Q|$ (Kosov–Temlyakov,
     arXiv:2306.14207, Thm 5.2), which is a different regime;
   - Mockenhaupt–Schlag (majorant problem for random sets).

**Per-claim novelty:** see the table in §2. In short:
- A1: known in substance.
- A0: routine adaptations of [ZU]/[N93]. A0.5 is the [ZU, Thm 1.7] observation.
- A2.1: standard. A3: standard techniques.
- A2.3, A4.1–A4.4, A5.1–A5.2: new as far as we can tell. No paper found studies $C(E,A_n)$ for random $A_n\subset[n]$ of size
  $n^p$ with $E$ of fixed measure.
- Lemma S (audit): an elementary divided-difference bound, presumably folklore in Turán-lemma sharpness discussions; its use to
  rule out polynomial $F$ is new here.

**Is Q still open?** Yes, as far as we can tell. Nothing found settles W001-Q5 or the special cases A4–A5.

## 6. Required fixes (fully specified)

**F1 (A1; affects constants only).** Replace the theorem paragraph and the parenthetical after it by:
> **Theorem (Bourgain [B89, Thm 1]; Talagrand [T95, Thm 1.1 and (2.7)]).** Let $q>2$, let $\varphi_1,\dots,\varphi_n$ be real-valued,
> orthogonal in $L^2$ of a probability space, with $\|\varphi_i\|_\infty\le1$, and let $\xi_i$ be i.i.d. selectors with
> $\mathbb E\xi_i=n^{2/q-1}$. Then $\mathbb E\sup\{\|\sum_i\xi_ia_i\varphi_i\|_{q,1}:a\in\mathbb R^n,\ \sum a_i^2\le1\}\le K_0(q)$.
>
> *Application to $(e_j)$.* On $\Omega=\mathbb T\times\{0,1\}$ with $\mu\otimes(\frac12\delta_0+\frac12\delta_1)$, put
> $\tilde\varphi_j(x,0)=\cos2\pi jx$ and $\tilde\varphi_j(x,1)=\sin2\pi jx$ ($j\ge1$). These are real, orthogonal,
> $\|\tilde\varphi_j\|_2^2=\frac12$ and $|\tilde\varphi_j|\le1$. For real $a$:
> $\|\sum a_je_j\|_q\le\|\sum a_j\cos\|_q+\|\sum a_j\sin\|_q\le2\cdot2^{1/q}\|\sum a_j\tilde\varphi_j\|_{L^q(\Omega)}$.
> Splitting complex $a$ into real and imaginary parts costs a further factor $\sqrt2\le2$. With $\|\cdot\|_q\le c_q^{-1}\|\cdot\|_{q,1}$
> and $\|\sum a_je_j\|_2=\|a\|$, this gives $\mathbb E\Lambda_q(S)\le K(q):=4\cdot2^{1/q}c_q^{-1}K_0(q)$, where $S=\{i:\xi_i=1\}$.

In Lemma A1.1 use this $K(q)$: Markov at level $2000K(q)$ gives $1/2000$, so $C_q=2000K(q)$ suffices.
Everything downstream (A0.3, A4.4, A5) uses only "$\Lambda_q(A_n)\le C_q$ with probability $\ge0.999$" and is unchanged.

**F2 (A6 and NOTE R8; wording).** Replace "Q ⟹ (ML) with $N\equiv0$. So (ML) is equivalent to Q (modulo B89/T95)" by:
> Write Q$(\alpha)$, (ML)$(\alpha)$ for the statements at probability level $\alpha$. Then (ML)$(0.995)$ ⟹ Q$(0.99)$ (modulo B89/T95),
> and Q$(\alpha)$ ⟹ (ML)$(\alpha)$ with $N\equiv0$. More generally (ML)$(\beta)$ ⟹ Q$(\alpha)$ for every $\alpha<\beta-0.002$, with
> $C_q,\theta_s$ fixed as in A1/A5.1. So (ML) is equivalent to Q up to the probability level. Higher levels can be reached by
> taking $C_q=C_q(\eta)$ (Remark A0.4), but this changes $\theta_s$ and hence the class of fine sets.

In the summary table (row A6) and in NOTE R8, replace "equivalent to Q" by "equivalent to Q up to the probability level
(sufficient for Q)".

**F3 (A6, Conjecture B).** Replace "Hence (A0.2) Q holds with a polynomial $F$;" by:
> Hence Q holds by A0.2, using a dyadic grid in $m$, monotonicity in $E$ and a diagonal choice of $m_n\to0$. One may take
> $F(m)=\min\{\kappa_p(m/2),c_{N^\sharp(m)}(m)\}$, with $\kappa_p$ taken nondecreasing. This $F$ is polynomial on each $[m_0,1)$,
> but no admissible $F$ can be polynomial near $0$: for every $F$ satisfying Q, $\log(1/F(m))\ge(2p-o(1))m^{-p}\log(1/m)$ as
> $m\to0$ (Lemma S below, deterministic).

Then insert Lemma S and its proof (§3.8 above) after Corollary A2.3, as "Remark A2.4 (small $m$)". Optionally amend the A2 row of
the summary table: "… and, deterministically, $\log(1/F(m))\ge(2p-o(1))m^{-p}\log(1/m)$ as $m\to0$".

**F4 (NOTE §2).** Replace "and Q ⟺ for every $m\in(0,1)$: … ; equivalently (the event is monotone in $m$) one needs, for each
$n\ge n_0$, a single event of probability $\ge0.99$ on which all $m$ are controlled." by:
> and Q ⟹ for every $m\in(0,1)$: $\sup_{n\ge n_0}q_{0.99}(\sup_{\mu(E)=m}C(E,A_n))\le1/F(m)<\infty$. The converse is not automatic:
> Q needs, for each $n\ge n_0$, a single event of probability $\ge0.99$ on which all $m$ are controlled. By Lemma A0.2 it suffices to
> control all $m\in[m_n,1)$ on one event, for some $m_n\to0$.

**F5 (cosmetic).**
- (a) A0.1(b): write "$C(E,\Lambda)=\max\{C(F,\Lambda'_\rho):\Lambda_\rho\ne\emptyset\}$".
- (b) A0.5: replace the parenthesis "(the $\le2(n-1)$ zeros … at each sign change)" by:
  > ($U=\{h<t_m\}$ is open with $0<\mu(U)<1$, so its $k$ components alternate around $\mathbb T$ with $k$ closed gaps of
  > $\{h\ge t_m\}$. Each gap carries zeros of $h-t_m$ of total multiplicity $\ge2$: two distinct endpoints, or a single point that
  > is a local maximum of $h-t_m$, hence a zero of even order. $h-t_m$ is a nonzero real trigonometric polynomial of degree
  > $\le n-1$, so it has $\le2(n-1)$ zeros with multiplicity, and $k\le n-1$.)
- (c) NOTE §5: replace "$\|Q_E\|\ge s(E)$ from two-point sets" by "$\|Q_E\|\ge\max_{r\in(A-A)\setminus\{0\}}|\hat\chi_E(r)|$ from
  two-point sets, which equals $s(E)$ for suitable $E$ (e.g. $E=\{dx\in J\}$, $d\in A-A$)".
- (d) A1 citation: "(2.4)–(2.6)" → "(2.7)" (included in F1).

None of F1–F5 changes any proved conclusion. The only false statement (F3) is a consequence drawn from a conjecture and is not
used elsewhere.
