# Hostile audit of constructor C — packing-cantor-sums (N191)

Date: 2026-12-20 (Pacific). Role: hostile auditor.

Target: `targets/packing-cantor-sums/constructor_C.md`, commit 5aa1e80d, 563 lines,
md5 `f778a567b7db3dd274ef08a9258a7f1d`. I checked that the working-tree file has this md5 and that
`git show 5aa1e80d:targets/packing-cantor-sums/constructor_C.md` has the same md5. Code: `code_C/`.

As allowed, I relied on the verified paper `paper/packing-cantor-sums/main.tex`. I used:
- Lemma 4.1 (`lem:criterion`, lines 271–286) and eq. (transfer) (lines 288–291);
- Theorem 5.1 (lines 311–321) and Lemmas 5.1–5.3 (lines 331–372);
- the proof in §5.3–5.4 (lines 374–413);
- Lemma 6.1 (`lem:exact`), for its support statement.

Line numbers refer to `constructor_C.md` unless stated otherwise. Notation is the constructor's: $A$, $B_b$, $J$, $K$,
$T_k(A)$, $\tilde T_k(A)$, $\ell_k=b_1/(2(m+k))$, $N_*$, $F_r(b)=r^{-s(b)}\mathcal C_{\nu_b}(r)$.

## 0. Verdict table

| # | claim | location | verdict |
|---|---|---|---|
| 1 | Theorem C1 (Ahlfors-regular parameter measures). Covers Claims 1–3, the $\varepsilon$-average with exponent $\beta-d_+$, and the passage to $P^{s(b)}>0$ | §2.1, l. 173–225 | **VALID** |
| 2 | Fact (F): Ahlfors regularity of $\mathcal H^{\delta_K}$ on $E_K$ and on $F_K=\mathbb Z+E_K$ | §2.2, l. 232–237 | **VALID** (standard; references should be made precise, see fix N3) |
| 3 | Corollary C1': transfer by $\Psi(\alpha)=a^{1/\alpha}$, range $\alpha<\delta_K/d_a-1$ | §2.2, l. 239–252 | **VALID** |
| 4 | Instances $a=\frac18$: $\delta_3\approx0.7057$ (all of $E_3$), $\delta_2\approx0.5313$ (range $<0.594$) | §2.2, l. 260–263 | **VALID** (both dimensions recomputed) |
| 5 | Corollary C1'': the set of good $b$ with badly approximable ratio has Hausdorff dimension 1 | §2.2, l. 254–258 | **VALID** |
| 6 | Lemma C1-loc (localised bound), including the case $\ell_k>\rho$ | §2.3, l. 280–298 | **VALID** |
| 7 | Corollary C1‴: a computable badly approximable $\alpha$ with $P^s>0$ | §2.3, l. 300–330 | **VALID WITH FIXES** (R1–R4: the algorithm as written can hang; the mathematics is sound) |
| 8 | Theorem C1-box (Frostman bound plus box count at one scale) | §2.4, l. 336–360 | **VALID** (cosmetic rounding, N2) |
| 9 | Corollary C1-exc: only the conditional logic, (Reg$_\beta$) ⟹ exceptional set has dimension $\le d_a+d_{b_2}$ | §2.4, l. 369–378 | **VALID** as a conditional statement |
| 10 | (Reg$_\beta$) for uniform (spherically symmetric) Cantor sets | §2.4, l. 380–388 | **VALID** |
| 11 | Proposition C1.2: SNR sum $\le C\int E\,dt/t$ for all pairs | §1.2, l. 72–98 | **VALID** |
| 12 | Corollary C1.2': SNR ⟺ ML-E$_{\liminf}$ for badly approximable $\alpha$ | §1.2, l. 100–103 | **VALID** |
| 13 | Proposition C1.3, with the one-heavy-point remark | §1.3, l. 112–130 | **VALID** (the remark needs one sentence, N5) |
| 14 | Proposition C1.4 (corner count has bounded Cesàro means) | §1.4, l. 132–145 | **VALID** |
| 15 | Lemma C4.1 (Fourier form of $E$) | §4.1, l. 457–472 | **VALID** (standard) |
| 16 | Polynomial claim: coincidence weight $\le2^{-(p+q)}$ when $a^{1/p}$ is transcendental | §3 item 3, l. 443–448 | **VALID** (uses $\gcd(p,q)=1$, which holds for $p/q$ in lowest terms) |
| — | Not tagged [proved], checked anyway: §5 item 5 ("sets of dimension $>t$ need not contain Ahlfors $t$-regular subsets") | l. 529–533 | correct |
| — | §3 numerics [numerical] | l. 398–451 | reproduced (spot checks in §6 below) |
| — | §1.1: recheck of B's whole chain SNR ⟹ LL ⟹ ML ⟹ $P^s>0$ | l. 50–69 | outside the requested scope. The two B ingredients that C1.2' uses (Lemma 5.5 and the upper bound of Prop. B4) were rechecked and are VALID |

Novelty, in one line: no pair with badly approximable $\log a/\log b$ was previously known to have
$P^s(C_a+C_b)>0$, and no printed result gives Theorem C1 (details in §7). C1, C1', C1'' and C1‴ are therefore
NEW AS FAR AS WE CAN TELL, but the method is routine. The closest printed result is Peres–Simon–Solomyak 2000,
Proposition 1.3: directions, fixed exponent, Frostman measures, for orthogonal projections.

## 1. Theorem C1 (§2.1)

**1.1 The use of the paper's Lemma 5.2.** In `main.tex`, Lemma 5.2 (l. 341–356) assumes $r>0$ and $|A|\ge2r$.
For $K=k$ fixed, it concludes three things: $S=\{b\in I:|A+b^mB_b|\le r\}$ is a closed interval, its length is at most
$4r/(c_1(m+k)|A|)$, and $S\subset T_k(A)$. Theorem C1 uses Lemma 5.2 only inside $\Phi_2$, where $|A|\ge2r$, and for
each $\varepsilon'$ with $K=k$. This matches the hypotheses. The lemma holds for every pair of digit sequences, so a
sup over $\varepsilon'$ is legitimate.

**1.2 Claim 1.** Let $x\in T_k(A)\subset I$ and $|y-x|\le\ell_k$. Since $\ell_k\le b_1/(2m)<b_1/2$, we get
$y\in[b_1/2,b_2+b_1/2]$ and $\min(x,y)\ge b_1/2$. Then $|\log y-\log x|\le\ell_k/(b_1/2)=1/(m+k)$, so
$y^{m+k}\in[e^{-1}x^{m+k},e\,x^{m+k}]\subset[|A|/(2e),3e|A|/(2c_1)]$. Correct.

**1.3 Claim 2.** Suppose $y\in\tilde T_k\cap\tilde T_{k'}$ with $k<k'$. Then
$y^{k'-k}=y^{m+k'}/y^{m+k}\ge(|A|/2e)/(3e|A|/2c_1)=c_1/(3e^2)$. Also $y\le b_2+b_1/2<\frac12+\frac14$. Hence
$k'-k\le\log(3e^2/c_1)/\log(4/3)=N_*-1$. The indices $k$ with $y\in\tilde T_k(A)$ therefore lie in a window of length
$N_*-1$, so there are at most $\lfloor N_*\rfloor\le N_*$ of them. Consequently
$\sum_k\bar\pi(\tilde T_k(A))\le N_*\bar\pi(\mathbb R)$. Correct.

**1.4 Claim 3.**
- If $\pi(S)>0$, then $S\cap\operatorname{supp}\pi\neq\emptyset$. This holds for any Borel $S$ (the complement of the
  support is $\pi$-null), so "$S$ is closed" is not needed.
- (U) gives $\pi(S)\le C_\pi(|S|/2)^\beta\le C_\pi|S|^\beta$.
- Take $x\in S\cap\operatorname{supp}\pi$. Then $x\in T_k(A)$ by Lemma 5.2, and $\ell_k\le b_1/2$. So (L) and Claim 1 give
  $\bar\pi(\tilde T_k(A))\ge\bar\pi(B(x,\ell_k))\ge c_\pi\ell_k^\beta$.
- Finally $|S|/\ell_k\le\frac{4r}{c_1(m+k)|A|}\cdot\frac{2(m+k)}{b_1}=\frac{8r}{c_1b_1|A|}$.

The bound depends on $\varepsilon'$ only through $k$, because $\tilde T_k(A)$ does not depend on $\varepsilon'$.
Correct.

**1.5 The sum over $k$.**
- $\mathbb P(K=k)=2^{-k-1}$.
- On $S\subset T_k(A)$ the paper's inequality $2^{-k}r^{-s(b)}\le r^{-d_a}(C_2|A|/r)^{d_+}$ (l. 390–392) applies. It needs
  $b\in T_k(A)$, $C_2\ge1$ and $|A|\ge2r$, all of which hold.
- Multiplying the three factors gives exactly the displayed bound
  $\frac{C_\pi N_*\bar\pi(\mathbb R)C_2^{d_+}}{2c_\pi}(\frac8{c_1b_1})^\beta(\frac r{|A|})^{\beta-d_+}r^{-d_a}$.
- Indices $k$ with $T_k(A)=\emptyset$ give $S=\emptyset$ and contribute nothing.

**1.6 The $\varepsilon$-average with exponent $\beta-d_+$.**
- On $\{J=j\}$, which has probability $2^{-j-1}$, we have $(1-2a)a^j\le|A|\le a^j$, and $j\le j_r$ because $|A|\ge2r$.
- Since $0<\beta-d_+\le1$, $(1-2a)^{-(\beta-d_+)}\le(1-2a)^{-1}$.
- The sum $\sum_{j\le j_r}a^{-j(\beta-\sigma_+)}$ is geometric with ratio $a^{-(\beta-\sigma_+)}>1$, because $\beta>\sigma_+$.
  So it is at most $a^{-j_r(\beta-\sigma_+)}/(1-a^{\beta-\sigma_+})$.
- With $a^{-j_r}\le1/(2r)$ this gives $\le r^{d_a}/(2(1-2a)(1-a^{\beta-\sigma_+}))$.

I re-derived the displayed constant for $\Phi_2$ exactly. The point of the localisation is that $\beta>\sigma_+$ makes
this sum converge, in place of the paper's $1>\sigma_+$. Correct.

**1.7 $\Phi_1$.** The bound $(\frac2{1-2a})^{d_a}(\frac3{c_1b^m})^{d_b}r^{s(b)}\le\frac6{(1-2a)c_1b_1^m}r^{s(b)}$
is pointwise in $b$. Integrating it against $\pi$ gives the first term. Correct.

**1.8 Passage to $P^{s(b)}>0$.**
- Tonelli applies to $\pi\otimes\mathbb P$: the integrand is Borel in $(b,\varepsilon,\varepsilon')$ by `main.tex` l. 377.
- $b\mapsto\mathcal C_{\nu_b}(r)$ is upper semicontinuous: the condition is closed, and reverse Fatou applies. So
  $F_{2^{-i}}$ is Borel.
- Fatou gives $\int\liminf_iF_{2^{-i}}\,d\pi\le\sup_r\Phi_\pi(r)<\infty$. The bound in C1 is uniform in $r\in(0,\frac12]$.
- So $\liminf_iF_{2^{-i}}(b)<\infty$ for $\pi$-a.e. $b$. Lemma 4.1(i), applied to the probability measure $\nu_b$, gives
  $P^{s(b)}(C_a+b^mC_b)>0$, and $C_a+b^mC_b\subset C_a+C_b$.

Nothing in the paper's §5.4 uses Lebesgue measure except through (5.1). Correct.

**1.9 Attacks that failed.**
- *Balls leaving $I$.* (L) is required only for $\bar\pi$, which lives on $[b_1/2,b_2+b_1/2]$, and only at radii
  $\le b_1/2$. Claim 1 keeps all relevant points in that interval.
- *Large $k$ with tiny $\ell_k$.* (L) is used at every radius $\ell_k\to0$. This is exactly why Ahlfors regularity,
  rather than a Frostman bound, is assumed. The constructor states this loss honestly (l. 219–225).
- *Dependence of the bound on $\varepsilon'$.* None, see 1.4.
- *Sanity check.* With $\pi$ and $\bar\pi$ Lebesgue and $\beta=1$, the bound has the form of the paper's (5.1).
- *Exponent bookkeeping.* $s(b)\le\sigma_+<\beta$ on $I$, and $d_b\le d_+$ is used only where the base is $\ge1$.

**Result: VALID.** Cosmetic (N1): the hypothesis $\pi\le\bar\pi$ is never used.

## 2. Fact (F), Corollaries C1' and C1'' (§2.2)

**2.1 (F).**
- $E_K$ is the limit set of $\varphi_c(x)=1/(c+x)$, $1\le c\le K$, on $X=[\frac1{K+1},1]$. Indeed
  $\varphi_c(X)=[\frac1{c+1},\frac1{c+1/(K+1)}]\subset X$.
- The maps are uniformly contracting: $|\varphi_c'|\le(1+\frac1{K+1})^{-2}<1$.
- The images are pairwise disjoint: $\frac1{c+1+1/(K+1)}<\frac1{c+1}$. So the strong separation condition holds.
- The maps are real-analytic, which gives bounded distortion.
- Standard consequences: the $\delta_K$-conformal measure is comparable to $\mathcal H^{\delta_K}|_{E_K}$, and cylinders
  satisfy $\mathcal H^{\delta_K}(\varphi_w(E_K))\asymp\operatorname{diam}(\varphi_w(E_K))^{\delta_K}$.
- Together with the separation of same-level cylinders (gap $\gtrsim$ diameter) and the bounded ratio of parent to child
  diameters, this gives Ahlfors $\delta_K$-regularity on $E_K$.
- The translates $n+E_K$ are separated by gaps $\ge\frac1{K+1}$, because $E_K\subset[\frac1{K+1},1)$. So regularity
  passes to $F_K$.

This is textbook material. The sources named on l. 235–236 (Mauldin–Urbański, Proc. LMS (3) 73 (1996) 105–154;
Falconer, *Techniques in Fractal Geometry* (1997), chapter on cookie-cutters and bounded distortion) are appropriate.
The constructor should add section or theorem numbers (N3). For the same reason (F) holds for every finite digit set $D$
with $\#D\ge2$, as l. 265–266 says. **VALID.**

**2.2 Transfer by $\Psi$.**
- $\Psi(\alpha)=a^{1/\alpha}$ gives $\log a/\log b=\alpha$, $d_b=\alpha d_a$ and $s=d_a(1+\alpha)$.
- $\Psi'(\alpha)=\ell_a\alpha^{-2}e^{-\ell_a/\alpha}>0$, so $\Psi$ is bi-Lipschitz on compact subsets of $(0,\infty)$.
- $b_2<\frac12$ is equivalent to $\alpha_2<1/d_a$, which follows from $\alpha_2<\delta_K/d_a-1$.
- (U) for $\pi$: $\Psi^{-1}(B(x,\rho))\cap[\alpha_1,\alpha_2]$ is an interval of length $\le2\rho/\min_{[\alpha_1,\alpha_2]}\Psi'$.
  Upper regularity of $\mathcal H^{\delta_K}|_{F_K}$, used with a ball centred at a point of $F_K$, bounds it. Large
  $\rho$ are trivial.
- (L) for $\bar\pi$: for $x=\Psi(\alpha)\in\Psi(F_K\cap[\alpha_1,\alpha_2])$ and $\rho\le b_1/2$,
  $B(x,\rho)\subset[b_1/2,b_2+b_1/2]$. If $|\alpha'-\alpha|\le\rho/\max_{J'}\Psi'$, then $\alpha'\in J'$: otherwise the
  segment would cross $\partial J'$ at a point whose image is at distance $\ge b_1/2\ge\rho$ from $x$, contradicting
  the mean value theorem.

So the claimed inclusion holds. Note that $J'$ can extend beyond 1. That is why $F_K$, and not $E_K$, is used for
$\bar\pi$, and it is handled correctly. **VALID.**

**2.3 The range.** The condition $\alpha<\delta_K/d_a-1$ is equivalent to $s(b)=d_a(1+\alpha)<\delta_K=\beta$. Taking
$\alpha_2$ inside the range gives $\sigma_+<\beta\le1$, which is exactly the hypothesis of C1. Exhausting by countably
many $[\alpha_1,\alpha_2]$ is fine. The ratio is badly approximable with $q\|q\alpha\|\ge1/(K+2)$, and it is irrational.
**VALID.**

**2.4 Instances.** `code_hostile_C/dim_EK.py` (Chebyshev collocation of the transfer operator, then bisection) gives:
- $\delta_2=0.5312805063$, so $3\delta_2-1=0.593842$;
- $\delta_3=0.7056609080$, so $3\delta_3-1=1.116983$;
- $\delta_4=0.7889455575$.

These agree with the literature: Hensley, J. Number Theory 40 (1992) 336–358; Jenkinson–Pollicott, Ergodic Theory
Dynam. Systems 21 (2001) 1429–1445; Jenkinson, Stoch. Dyn. 4 (2004) 63–76.

For $a=\frac18$ ($d_a=\frac13$):
- $E_3\subset(0,1)\subset(0,1.117)$, so "a.e. $\alpha\in E_3$" is right.
- $[0;2,\ast]\cap E_2=\{1/(2+t):t\in E_2\}\subset[0.366,0.423]\subset(0,0.594)$, so the $K=2$ example is right.

**VALID.**

**2.5 C1''.**
- For large $K$: $\delta_K>d_a$ (Jarník; Hensley 1992 gives $\delta_K=1-\frac6{\pi^2K}+O(\frac{\log K}{K^2})$), and
  $[0;\overline K]\approx1/K<\delta_K/d_a-1\to1/d_a-1>0$.
- The good set contains a Borel set of full $\mathcal H^{\delta_K}$-measure in the relatively open set
  $F_K\cap(0,\delta_K/d_a-1)$. That set has positive measure by lower regularity. So $\dim_H\ge\delta_K$.
- $\Psi$ is locally bi-Lipschitz, $b<b^*(a)$ holds automatically, and $\delta_K\to1$.
- The upper bound 1 is trivial.

**VALID.**

**2.6 "What this does not give" (l. 268–272).** This is correct. A single point, or a countable set (for example the
quadratic irrationals), is null for every non-atomic measure, so Theorem C1 says nothing about the golden pair.

## 3. Lemma C1-loc and Corollary C1‴ (§2.3)

**3.1 C1-loc, case (a), $\ell_k\le\rho$.**
- With $x\in S\cap J\cap\operatorname{supp}\pi$, we have $B(x,\ell_k)\subset\tilde T_k(A)\cap B(x_0,2\rho)$.
- Claim 3 then holds with $\bar\pi$ restricted to $B(x_0,2\rho)$.
- Claim 2 bounds the sum over $k$ by $N_*\bar\pi(B(x_0,2\rho))\le N_*C_\pi(2\rho)^\beta$, using the added upper bound
  for $\bar\pi$.
- Lower regularity of $\pi$ at $x_0$ (radius $\rho\le\rho_0$) gives $\pi(J)\ge c_\pi\rho^\beta$.
- The $\varepsilon$-average is that of C1. Correct.

**3.2 C1-loc, case (b), $\ell_k>\rho$, i.e. $m+k<X=b_1/(2\rho)$.**
- If $T_k(A)\ne\emptyset$, then $b_1^{m+k}\le\frac{3|A|}{2c_1}$, so $|A|>\frac{2c_1}3b_1^X=A_\rho$, because $m+k<X$ and
  $b_1<1$.
- (U) alone gives $\pi(S)\le C_\pi(4r/(c_1|A|))^\beta$, and there are fewer than $X$ such $k$.
- In the $\varepsilon$-average, the geometric sum over the $j$ with $a^j>A_\rho$ is at most a constant times its last
  term, which is $\le A_\rho^{-(\beta-\sigma_+)}$.
- Total: $C\rho^{-1}(r/A_\rho)^{\beta-\sigma_+}$. With $p=(1+\beta)/(\beta-\sigma_+)$ and $r\le A_\rho\rho^p$, this is
  $C\rho^\beta\le\frac C{c_\pi}\pi(J)$.
- Last, $A_\rho\rho^p\ge e^{-C_8/\rho}$: use $\rho^p\ge e^{-p/\rho}$ (from $\log(1/\rho)\le1/\rho$),
  $b_1^X=e^{-b_1\ell_1/(2\rho)}$, and $\frac{2c_1}3\ge e^{-\log(3/(2c_1))/\rho}$ (true since $3/(2c_1)>1$ and $\rho\le1$).

All correct. **Lemma C1-loc: VALID.**

**3.3 C1‴ set-up.** The phrase "small enough that $\rho_{Z_0}\le\rho_0/2$" is not circular. Take $\rho_0=b_1/2$: for
$\rho\in[\rho_{Z_0},b_1/2]$, lower regularity of $\pi$ holds trivially with constant $\pi(\mathbb R)/(b_1/2)^\beta$.
Bounded distortion gives $\pi(\Psi(Z))\ge c\rho_Z^\beta$ for every subcylinder $Z\subset Z_0$. Then
$\int_{\Psi(Z)}F_r\,d\pi\le C_7\pi(B(x,\rho_Z))\le C_{10}\pi(\Psi(Z))$ for $r\le r_{\rho_Z}$. Correct.

**3.4 Lipschitz comparisons.**
- Coupling the same digits gives
  $\mathcal C_{\nu_{b'}}(t)=\mathbb P(|A+b'^mB_{b'}|\le t)\le\mathbb P(|A+b^mB_b|\le t+\Lambda|b-b'|)$.
  $\Lambda$ is finite uniformly in the digits, since $b\le\frac34$ on the enlarged interval.
- "Accepted ⟹ good": $\mathcal C_{\nu_b}(r_i/2)\le\mathcal C_{\nu_{b_Z}}(r_i/2+\Lambda\delta_i)\le\mathcal C_{\nu_{b_Z}}(r_i)$.
  Also $r_i^{s(b_Z)-s(b)}\le r_i^{-1/\log(1/r_i)}=e$ and $2^{s(b)+1}\le4$, so $F_{r_i/2}(b)\le4eL$.
- For $b^\star$: $U_Z\le\mathcal C_{\nu_{b_Z}}(2r_i)\le\mathcal C_{\nu_{b^\star}}(2r_i+r_i/4)\le\mathcal C_{\nu_{b^\star}}(4r_i)$.
  Then $\le2C_{10}4^{s}r_i^{s(b^\star)}\le8eC_{10}r_i^{s(b_Z)}$.

All inequalities point the right way.

**3.5 Termination (the Markov step).**
- $4r_i\le r_{\rho_{Z_{i-1}}}$, so Lemma C1-loc applies.
- $\pi\{F_{4r_i}>2C_{10}\}\cap\Psi(Z_{i-1})$ has measure $\le\frac12\pi(\Psi(Z_{i-1}))<\pi(\Psi(Z_{i-1}))$. So the set where
  $F_{4r_i}\le2C_{10}$ has positive measure and meets $\operatorname{supp}\pi$.
- The listed subcylinders partition $Z_{i-1}\cap E_K$, so $\Psi^{-1}(b^\star)$ lies in one of them.

Correct, given a test that always halts (see 3.7).

**3.6 The limit point.**
- Even if a step does not refine the cylinder (when $\delta_i\ge\rho_{Z_{i-1}}$), we still have
  $\rho_{Z_i}\le\delta_i\to0$, since $r_i\le r_{i-1}/2$. So the levels tend to infinity, the cylinders shrink to one point
  $\alpha\in E_K$, which is irrational and has partial quotients $\le K$, and every partial quotient is eventually printed.
- $F_{r_i/2}(\Psi(\alpha))\le4eL$ for all $i$, so $\liminf_{r\to0}F_r(\Psi(\alpha))<\infty$.
- Lemma 4.1(i) and $C_a+b^mC_b\subset C_a+C_b$ then give $P^s>0$.

Correct.

**3.7 Defects found (none fatal).**
1. *The algorithm can hang.* The acceptance rule (l. 319–321) scans the listed $Z$ in order and accepts "the first $Z$
   for which interval arithmetic certifies $U_Z\le2Lr_i^{s(b_Z)}$". The test is only said to terminate when
   $U_Z\le Lr_i^{s(b_Z)}$. For an earlier $Z$ with $U_Z>Lr_i^{s(b_Z)}$, a certification attempt need not halt, for
   example when $U_Z=2Lr_i^{s(b_Z)}$ exactly. The scan then never reaches the good $Z$.
   - Fix: use a two-sided soft test. Compute $\hat y$ with $y\le\hat y\le\frac43y$, where $y=Lr_i^{s(b_Z)}>0$; this
     halts. Accept iff $U_Z\le\frac32\hat y$. Acceptance then implies $U_Z\le2y$, and $U_Z\le y$ implies acceptance.
   - Alternatively, dovetail the certifications over all listed $Z$.
2. *Exact comparisons of reals.* Four steps compare reals exactly: the choice of $r_i$ (it involves
   $e^{-C_8/\rho_{Z_{i-1}}}$), the choice of the level with "all $\rho_Z\le\delta_i$", the bracket $U_Z$ at radius
   $r_i$, and the comparisons in the enumeration. All can be made rational:
   - take $r_i$ rational with $r_i\le\min(r_{\check\rho}/4,r_{i-1}/2)$, where $\check\rho\le\rho_{Z_{i-1}}$ is a rational
     lower bound (note the direction: $r_\rho$ increases with $\rho$) and $C_8$ is replaced by a rational upper bound;
   - choose the level using rational upper bounds $\hat\rho_Z\ge\rho_Z$ that tend to 0 with the level, and a rational
     lower bound for $\delta_i$;
   - compute $U_Z$ exactly as a dyadic rational from rational approximations of $b_Z$, with total tail and rounding error
     $\le r_i/4$.
3. $r_0$ is not defined. Set $r_0=\frac12$.
4. *Constants are hard-wired, not computed.* $L\ge8eC_{10}$, rational bounds for $\Lambda$, $\Lambda'$ and $C_8$, and the
   cylinder $Z_0$ are fixed constants built into the algorithm. Computability of $\alpha$ needs only their existence. The
   text should say so: the algorithm exists, but it is not exhibited, because $C_{10}$ was never computed.

**Result: Lemma C1-loc VALID. Corollary C1‴ VALID WITH FIXES (R1–R4).**

## 4. §2.4: Theorem C1-box, Corollary C1-exc, (Reg$_\beta$)

**4.1 C1-box.**
- (i) If $T_k(A)\ne\emptyset$, then $b_1^{m+k}\le\frac{3a^j}{2c_1}$ and $b_2^{m+k}\ge\frac{(1-2a)a^j}2$. This gives
  $h_j\le m+k\le H_j$ with $h_j,H_j\asymp j+1$; take $h_j\ge m$.
- (ii) Use $\rho=b_1/(2H_j)\le\ell_k$. If $T_k$ and $T_{k'}$ meet $Q\cap\operatorname{supp}\pi$ at $x$ and $x'$, then
  Claim 1 puts $x'$ in $\tilde T_k\cap\tilde T_{k'}$, so $|k-k'|\le N_*-1$ by 1.3. The count per $Q$ is therefore
  $\le\lfloor N_*\rfloor$.
  - The text writes "$|k-k'|<N_*$", which by itself only gives $\lceil N_*\rceil$. This is harmless (N2).
- (iii) $\pi(S)\le C_\pi(4r/(c_1h_j|A|))^\beta$, since $m+k\ge h_j$.
- (iv) The average over $\varepsilon$ gives $(r/a^j)^{\beta-\sigma_+}\le Ca^{(j_r-j)(\beta-\sigma_+)}$.
- (v) In general $L_j\le C(j+1)^{1-\beta}$. For $j\in[j_r/2,j_r]$ and $r_i=e^{-1/\rho_i}$:
  - $b_1/(2H_j)\ge c_*\rho_i$;
  - $N(E,c_*\rho)\le\lceil1/c_*\rceil N(E,\rho)$;
  - hence $L_j\le C$.
  The tail $j<j_r/2$ is $\le Cj_r^{2-\beta}a^{j_r(\beta-\sigma_+)/2}$, which is bounded.
- (vi) Fatou along $(r_i)$, as in 1.8.

**VALID.**

**4.2 C1-exc (conditional logic only).**
- If $P^{s(b)}(C_a+C_b)=0$, then $P^{s(b)}(\operatorname{supp}\nu_b)=0$ by monotonicity. Lemma 4.1(ii) then gives
  $F_r(b)\to\infty$, so the exceptional set lies in $X'$.
- $X'$ is Borel: $X'=\bigcap_M\bigcup_N\bigcap_{n\ge N}\{F_{c^n}>M\}$, with $F_{c^n}$ upper semicontinuous, and eq.
  (transfer) reduces $r\to0$ to $r=c^n$ for each fixed $b$.
- If $\dim_HX'>t>\beta$, then $\mathcal H^t(X')=\infty$, so $X'$ contains a compact $K$ with $0<\mathcal H^t(K)<\infty$.
  References: Davies 1952; Mattila, *Geometry of Sets and Measures*, Thm 8.13 (Borel case).
- (Reg$_\beta$) gives $G\subset K$ and $\pi$. Theorem C1-box gives $\liminf F_r<\infty$ $\pi$-a.e. on $G\subset X'$, a
  contradiction.
- Since $\beta>\sigma_+$ was arbitrary, $\dim_HX'\le\sigma_+$. "Near $b$" follows by letting $b_2\downarrow b_1$.

The logic is complete. **VALID as a conditional statement.** (Reg$_\beta$) itself is open, and correctly tagged.

**4.3 (Reg$_\beta$) for uniform Cantor sets.**
- $F(n)-\beta n\to\infty$ because $\liminf F(n)/n>\beta$.
- $M_n$ is finite and nonincreasing, and $M_0\ge0$.
- The increments of $F+M$ lie in $[0,F(n)-F(n-1)]$:
  - if $M_{n-1}=M_n$, the increment is $F(n)-F(n-1)$;
  - otherwise $M_{n-1}=\beta(n-1)-F(n-1)$, and the increment is $F(n)+M_n-\beta(n-1)\ge\beta>0$;
  - in both cases it is $\le F(n)-F(n-1)$.
- So $F'=\lceil F+M-M_0\rceil$ has increments in $\{0,\dots,F(n)-F(n-1)\}$ and is the profile of a spherically symmetric
  subtree $G$.
- $F'(n)\ge\beta n-M_0$ (take $m=n$). This gives $\pi(B(x,\rho))\le3\cdot2^{M_0+\beta}\rho^\beta$: a ball of radius
  $\rho\in(2^{-n-1},2^{-n}]$ meets at most 3 dyadic intervals of level $n$.
- There are infinitely many future-minimum times, namely maximisers of $\beta m-F(m)$ over $m\ge n_0$. At those times
  $F'(n)=\lceil\beta n-M_0\rceil\le\lceil\beta n\rceil$, so $N(G,2^{-n})\le2\cdot2^{\beta n}$.

**VALID.**

**4.4 §5 item 5 (not tagged [proved]) is correct.** Let $G$ be an Ahlfors $t$-regular subset of a dyadic spherically
symmetric $K$ with profile $F$. Mass counting in a level-$n$ interval $Q$ meeting $G$ gives
$2^{-tn}\lesssim\mathcal H^t(G\cap Q)\le2^{F(m)-F(n)}2^{-tm}$, that is, $F(m)-F(n)\ge t(m-n)-C$ for all $n<m$. So a $K$
whose non-branching stretches have unbounded length has no Ahlfors-regular subset of any positive dimension. If the
stretches are rare enough, $\dim_HK=1$.

## 5. §1 propositions and Lemma C4.1

**5.1 Proposition C1.2.** The definitions are taken from B: (5.1) and Lemma 5.5 (`constructor_B.md` l. 366–380, with
$n_N=\lceil\log_{1/a}N\rceil-1$, so $a^{n_N}\ge1/N>a^{n_N+1}$).
- (i) Prefix to $\Gamma$: the tails give $|\tilde X-\lambda\tilde Y|\le(2+\lambda)a^n+a^{n+1}+\lambda b^{n'+1}\le(3+2\lambda)a^n$.
  Also $2^{n+n'}\le2a^{-ns}$, using $d_b=\alpha d_a$.
- Support statement: $\tilde X,\tilde Y\in[1-2a,1]$ and $[1-2b,1]$, so $\Gamma(\lambda,\rho)>0$ forces
  $(1-2b)\lambda\le1+\rho$. With $a^n\le(1-2b)/4$ this gives $\lambda\le\frac2{1-2b}+\frac32\le\Lambda_0$, hence
  $3+2\lambda\le C_w$.
- (ii) One scale to an integral: $g(\lambda,\rho)\ge a^sg(\lambda,C_wa^n)$ on $[C_wa^n,C_wa^{n-1}]$, an interval of
  $d\rho/\rho$-length $\ell_a$. These intervals are disjoint in $n$.
- (iii) $[C_wa^{N-j},C_wa^{n_N-1}]\subset[a^{N-j}/2,\frac12]$ for $N\ge2C_wa^{-2}$. Then B's Remark 2.2, with all terms of
  A's Lemma 6.1 nonnegative, applies.
- The constant $16C_w^sa^{-s}/\ell_a$ is reproduced.

**VALID.**

**5.2 Corollary C1.2'.**
- "⇐" is C1.2.
- "⇒": SNR ⟹ $\liminf\mathcal L(N)/N<\infty$ by Lemma 5.5. The upper bound of Prop. B4 (`constructor_B.md` l. 239–249;
  it needs $c_\alpha>0$, through Theorem B3) then gives
  $\frac1N\int E\,dt/t\le\frac{C_R\log(2/a^N)}N+\frac{C_3(N+1)}{8sN}+\frac{\mathcal L(N)}{8N}$.

The integral form and the sum form $\frac1N\sum_{n\le N}E(a^n)$ in §0 are equivalent up to constants, by monotonicity of
$\mathcal C$ and doubling. **VALID.**

**5.3 Proposition C1.3.**
- $a^n\le a^{n_N}<1/(aN)$.
- $|\log x-\log y|\le4|x-y|$ for $x,y\ge\frac14$.
- Separation: $\|(j'-j)\alpha\|\ge c_\alpha/N$.
- $O(1)$ values of $k$ per $j$.
- Each $(j,k)$ is counted for at most $N+1$ values of $n$.

**VALID.** For the one-heavy-point remark (l. 127–129), the constants are uniform in $(u,v)$ because every relevant
$\lambda$ lies in $[1-2a-\rho,\Lambda_0]$, by the support statement. This should be said (N5).

**5.4 Proposition C1.4.**
- The window condition $n\le j+\ell_j$.
- One $k$ per $j$.
- Dyadic grouping of $\|j\alpha-x_*\|$: at most $1+2C_5a^iM/c_\alpha$ indices per group, and at most one index with
  $\|j\alpha-x_*\|<c_\alpha/(2M)$.
- Total $M+O((\log M)^2)+O(M)$.
- Markov's inequality for the "half of the $n$" statement.

**VALID.**

**5.5 Lemma C4.1.**
- Doubling: the Fejér kernel $\Delta$ with $\hat\Delta\ge0$ and $\mathbf 1_{[t-r/2,t+r/2]}\le2\Delta(\cdot-t)$, plus
  positive definiteness, give $\rho([t-r/2,t+r/2])\le2\rho([-r,r])$; four translates then give the factor 8.
- Lower bound: $\phi=\mathrm{sinc}^2\ge4/\pi^2$ on $[-\frac12,\frac12]$, and $\hat\phi=(1-|\xi|)_+$.
- Upper bound: $\psi=\phi(2\cdot)^2$ has $\hat\psi\ge0$, $\hat\psi>0$ on $[-1,1]$, and $\psi(x)\le(2\pi x)^{-4}$. Summing
  over dyadic shells with $\mathcal C(2^lr)\le8^l\mathcal C(r)$ converges, because $8/16<1$.
- $|\hat\mu_a|=\prod_j|\cos(\pi(1-a)a^j\xi)|$.

**VALID** (standard).

**5.6 §3 item 3, the polynomial claim.**
- $c=a^{1/p}$ is transcendental, so the numerical coincidence is the identity $(1-x^p)P(x^p)=(1-x^q)Q(x^q)$ in
  $\mathbb Z[x]$.
- Both sides lie in $\mathbb Z[x^p]\cap\mathbb Z[x^q]=\mathbb Z[x^{pq}]$, because $\gcd(p,q)=1$.
- So $(1-y)P(y)=R(y^q)$ with $R(1)=0$, which gives $P(y)=(1+\dots+y^{q-1})R_1(y^q)$. The coefficients of $P$ are those of
  $R_1$ repeated $q$ times, so $P$ has $\ge q$ nonzero coefficients. Similarly $Q$ has $\ge p$.

**VALID.**

**5.7 Not re-audited here.** B's whole chain in §1.1 (Theorems B1 and B3, B's Lemma 4.1), the [failed] and
[heuristic] items, and §4.3, which is an assessment.

## 6. Numerics spot check (§3)

The independent check is `code_hostile_C/check_E_small.py`. It enumerates all atoms of $A_J$ and $B_K$, sorts $B_K$
with cumulative weights, and brackets $P(|A_J+B_K|\le r\mp T)$ with $T=a^J+b^K$. This method differs from the
constructor's pruned fixed-point search.

| pair | depths checked | result |
|---|---|---|
| golden8 | $n\le11$ | my bracket contains theirs at every $n$ |
| silver8 | $n\le10$ | my bracket contains theirs at every $n$ |
| golden20 | $n\le8$ | the brackets overlap at every $n$; theirs is sometimes the wider one |

Examples for golden8:

| $n$ | mine | theirs |
|---|---|---|
| 1 | $[0.9308,0.9398]$ | $[0.9360,0.9390]$ |
| 11 | $[0.7439,0.7575]$ | $[0.7490,0.7524]$ |

The constructor's `golden_fixed.py golden8 148 150` reproduces the stored lines of `out_fixed_golden8.txt` exactly. I
also recomputed the rational-control growth rates $\frac1q\log(1+2^{1-p-q})$: $0.11157$, $0.02021$, $0.00156$ and
$0.00003$, matching l. 426.

The constructor's reading (bounded and indistinguishable from $\alpha=5/8$ at these depths, so evidence only against
fast growth) is correct and appropriately modest.

## 7. Novelty

**7.1 Source.** Nazarov–Peres–Shmerkin, Israel J. Math. 187 (2012) 93–116 (arXiv:0905.3850), closing section
("Natural measures on $C_a+C_b$"): "We do not know whether $C_a+C_b$ has positive $d_a+d_b$-dimensional packing
measure when $\log b/\log a$ is irrational (it is easy to see that it is finite)." I read this first-hand.

**7.2 Pairs with badly approximable ratio.** No pair with badly approximable $\log a/\log b$, and in fact no specific
irrational pair, was found with a proof that $P^s(C_a+C_b)>0$.
- Everything known for every irrational pair is at the level of dimension:
  - Peres–Shmerkin, Ergodic Theory Dynam. Systems 29 (2009): $\dim_H$ of the set;
  - NPS 2012, Theorem 1.1, and Hochman–Shmerkin, Ann. of Math. 175 (2012): dimensions of $\mu_a*\mu_b$.
- At the level of measure, for all $s\le1$: Eroğlu, Nonlinearity 20 (2007): $\mathcal H^s=0$.
- Our Theorem A is for Lebesgue-a.e. $b$. The badly approximable $b$ form a null set, so Theorem A covers none of them,
  as the constructor says on l. 24–25.
- Hence C1'/C1''/C1‴ give the first such pairs, as far as we can tell. They remain non-explicit: the golden pair is still
  open.

**7.3 Fractal (Frostman or Ahlfors-regular) parameter measures in print.** None gives Theorem C1. Closest first:
1. **Peres–Simon–Solomyak, Israel J. Math. 117 (2000) 353–379, Proposition 1.3.**
   - Statement: if $K\subset\mathbb R^2$ is analytic with $\mathcal H^\gamma(K)>0$, $\gamma\in(0,1]$, then
     $\dim_H\{e\in S^1:\mathcal P^\gamma(K_e)=0\}\le\gamma$.
   - Read via Orponen, Ann. Mat. Pura Appl. (2015), arXiv:1204.2121, eq. (1.11). The PSS text is closed access and I did
     not read it first-hand.
   - This is the Frostman-parameter version of the packing-measure projection theorem. With $K=C_a\times C_b$ it gives,
     for fixed $(a,b)$, $\dim_H\{\lambda:P^s(C_a+\lambda C_b)=0\}\le s$. It says nothing about $\lambda=1$.
   - It does not apply to the family $b\mapsto C_a+b^mC_b$, because there the set and the exponent $s(b)$ change with the
     parameter.
   - For linear projections a merely Frostman measure on directions suffices. This is the standard argument: each pair
     of points excludes one arc of directions, of length $\asymp r/|x-y|$; integrating against a $\gamma$-Frostman
     measure on $K$ bounds the integral uniformly in $r$.
   - In the $b$-family, by contrast, the admissible parameters for a given $A$ are split over the sets $T_k(A)$, of length
     $\asymp1/k$. That localisation is the reason for Ahlfors regularity in C1 and for the logarithmic loss with Frostman
     $\pi$.
2. **Kaufman**, Mathematika 15 (1968) 153–155, and **Falconer**, Mathematika 29 (1982) 109–115: exceptional directions
   for dimension and for positive length, via Frostman measures on directions (stated in Mattila, Publ. Mat. 48 (2004)
   3–48, Theorem 1.2). **Pollicott–Simon**, Trans. AMS 347 (1995) 967–983: exceptional parameters for the dimension of
   deleted-digit expansions. The 2023 survey below describes the general recipe ("replacing the integration ... over the
   Lebesgue measure ... by integration over the appropriate Frostman measure"), for Hausdorff dimension only.
3. **Peres–Schlag**, Duke Math. J. 102 (2000) 193–251, Theorem 5.12:
   $\dim_H\{\lambda\in J:\mathcal L^1(K+\Lambda^\lambda)=0\}\le2-(\dim_HK+\dim_H\Lambda^\lambda)$, as quoted in the survey
   below. This is an exceptional-set bound for sums with a Cantor family, but for Lebesgue measure in the supercritical
   regime, not for packing measure.
4. **Solomyak**, survey, Math. Comput. Appl. 28 (2023) 65, Theorems 8–11. The convolution scheme (Theorem 11) allows a
   general parameter measure $\vartheta$, but its transversality hypothesis (22) has the form
   $\vartheta\{\lambda:|v+\phi(\lambda)|\le r\}\le C\rho^{-\beta}r^d$, and the conclusion is an absolutely continuous
   convolution. Nothing on packing measure.
5. **Rams**, Israel J. Math. 130 (2002) 125–144: packing-dimension estimates of the parameters where the dimension drops.
   **Rams**, Pacific J. Math. 218 (2005) 173–186, Theorem 5.6: positive packing measure for Lebesgue-a.e. parameter in
   transversal self-similar families. Neither has fractal parameter measures for packing measure.
6. **Hochman**, Ann. of Math. 180 (2014) 773–822, Theorem 1.8: exceptions of Hausdorff and packing dimension 0 for
   dimension drop. **Shmerkin**, GAFA 24 (2014) 946–958, and **Shmerkin–Solomyak**, Trans. AMS 368 (2016): absolute
   continuity outside parameter sets of Hausdorff dimension 0, including convolutions. None concerns packing measure in
   the subcritical regime.
7. **Peres–Solomyak**, Trans. AMS 350 (1998), Theorem 1.1 and Theorem 2.1 with Lemmas 2.2–2.3: the deep-cylinder
   transversality the paper uses, for Lebesgue-a.e. parameter only.
8. **Taylor–Tricot**, Trans. AMS 288 (1985) 679–699: the packing density theorem (the criterion of Lemma 4.1 type), with
   no positivity for specific sets. **Orponen**, Nonlinearity 26 (2013) 2929–2934: the opposite direction, a self-similar
   set with $P^s=0$.

Two items remain second-hand:
- NOTE.md §3.4 claims a transversal one-parameter exceptional-set version in PSS with a varying exponent $\sigma(\lambda)$.
  The 2013 Oulu thesis that expounds PSS is still behind a bot challenge, so I could not check this.
- Even if that version exists, it is stated for homogeneous self-similar families with a single contraction. It would not
  give C1 verbatim, for the localisation reason in item 1.

**7.4 Searches done on 2026-12-20.**
- A citation index for the works citing NPS 2012 (35 works) and citing PSS 2000 (39 works). I read all titles. For the 8
  items from 2026 that are not in the earlier audit's lists (arXiv:2607.15635, 2602.08568, 2609.36035, 2608.29569,
  2610.29793, 2612.26904, 2610.28960, 2610.18392), I also read the abstracts. One further 2026 work citing NPS ("An
  effective rate in Salem's third problem") has no arXiv record and was judged by its title, which concerns Fourier
  decay. None concerns packing measure of $C_a+C_b$, of $\mu_a*\mu_b$, or of projections at dimension $<1$.
- arXiv abstract searches for "packing measure" combined with one more term:

  | term | hits |
  |---|---|
  | exceptional | 1: slices of thin solenoids, arXiv:2003.08926 |
  | badly approximable | 0 |
  | convolution | 0 |
  | sums | 1: Morán-type sum sets, measures of single sets |
  | transversality | 1: the same solenoid paper |
  | projections | 0 |

  None of the hits concerns sums of two Cantor sets or parameter families of them.
- Web searches for PSS and its exceptional-set statement, which found Mattila 2004 and Orponen 2015, both read.

These add to the searches recorded in `audit_hostile.md` (2026-12-08).

**7.5 Novelty verdicts.**
- **Theorem C1, C1-box:** NEW AS FAR AS WE CAN TELL, routine. The method is the paper's Theorem 5.1 combined with the
  classical device of integrating against a fractal parameter measure (Kaufman, Falconer, PSS Prop. 1.3). The new point
  is the localisation of Claim 3. It is needed because the parameter changes both the set and the exponent, and the
  admissible $b$ are localised to $T_k(A)$. The §2.1 Credit line should cite PSS Prop. 1.3 explicitly (N4).
- **C1', C1'', C1‴:** NEW AS FAR AS WE CAN TELL. These are the first pairs with badly approximable ratio known to have
  $P^s>0$. They are not explicit. C1‴ gives a computable ratio, which is the weakest sense of "explicit".
- **C1-exc:** the conditional analogue of PSS Prop. 1.3 for this family. The statement is new, its hypothesis is open,
  and it should be recorded only as conditional.
- **§1 results:** internal to the project (they analyse B's route), elementary. They are not literature claims.
  Lemma C4.1 is standard.

**7.6 How the N191 sheet should describe it.** The disk stays **half**: the status remains "partial result". Suggested
edits to `problems/N191-…/problem.tex`, to be made after R1–R4 are fixed in the constructor file or the paper:

- In the "Answer (partial)" line (l. 69) and the header (l. 28–33), replace "open for every given pair with
  $d_a+d_b<1$" by: "open for every explicitly given pair with $d_a+d_b<1$ (for instance $a=\frac18$, $b=8^{-\phi}$);
  positive for a computable badly approximable ratio and for a set of $b$ of Hausdorff dimension 1 with badly
  approximable ratio".
- Add, after item (6):
  > (7) *Badly approximable ratios (not explicit).* The bound in (1) stays true when Lebesgue measure in $b$ is replaced
  > by an Ahlfors-regular measure of dimension $\beta>d_a+d_{b_2}$. Hence, if $E_K$ denotes the numbers in $(0,1)$ with
  > all partial quotients at most $K$ and $\delta_K=\dim_HE_K>d_a$, then $\mathcal P^{d_a+d_b}(C_a+C_b)>0$ for
  > $b=a^{1/\alpha}$ and $\mathcal H^{\delta_K}$-almost every $\alpha\in(\mathbb Z+E_K)\cap(0,\delta_K/d_a-1)$. For
  > $a=\frac18$ this covers almost every $\alpha\in E_3$ ($\delta_3\approx0.7057$). Consequently, for every $a$, the
  > $b$ for which $\log a/\log b$ is badly approximable and $\mathcal P^{d_a+d_b}(C_a+C_b)>0$ form a set of Hausdorff
  > dimension 1. Moreover, there is a computable badly approximable $\alpha$ (partial quotients $\le3$ when $a=\frac18$)
  > with $\mathcal P^{d_a+d_b}(C_a+C_{a^{1/\alpha}})>0$. No closed-form pair is covered.
- Add to *Credit*: "(7) is new as far as we can tell, but routine: it is the proof of (1) with a fractal parameter
  measure, in the spirit of the exceptional-direction bound of Peres–Simon–Solomyak [PSS, Prop. 1.3]. Ahlfors regularity
  is needed because the admissible $b$ for a given $A$ are localised to sets of length $\asymp1/k$."
- In *Still open*, say "for any explicitly given pair", and add: "also open is the exceptional-set bound
  $\dim_H\{b:\mathcal P^{s(b)}(C_a+C_b)=0\}\le s(b)$ (the analogue of [PSS, Prop. 1.3]); it would follow from a
  regularisation statement for compact sets, proved only for uniform Cantor sets."
- Add `audit_hostile_C.md` to the audit record line.

## 8. Required fixes

Required (C1‴; all presentational, none changes the mathematics):
- **R1.** Make the acceptance test always halt: use the soft two-sided test of §3.7(1), or dovetail over the listed $Z$.
  As written, the scan can hang at an earlier $Z$ in the gray zone.
- **R2.** Replace the exact real comparisons by rational safe bounds, as in §3.7(2):
  - $r_i$ from a rational lower bound of $\rho_{Z_{i-1}}$ and a rational upper bound of $C_8$;
  - the subdivision level from rational upper bounds $\hat\rho_Z$ and a rational lower bound of $\delta_i$;
  - $U_Z$ as an exact dyadic rational.
- **R3.** Define $r_0$, for example $r_0=\frac12$.
- **R4.** State that $L$, the cylinder $Z_0$ and rational bounds for $\Lambda$, $\Lambda'$ and $C_8$ are fixed constants
  hard-wired into the algorithm. Only their existence is used, so the algorithm exists but is not exhibited. Also state
  that $\rho_0=b_1/2$ with "$\rho_{Z_0}\le\rho_0/2$" is non-circular (§3.3).

Recommended (non-blocking):
- **N1.** Theorem C1: drop the unused hypothesis $\pi\le\bar\pi$. In Claim 3, "$S$ is closed" is not needed.
- **N2.** C1-box (ii): write "$|k-k'|\le N_*-1$, so at most $\lfloor N_*\rfloor$ indices per interval", and "meet
  $Q\cap\operatorname{supp}\pi$".
- **N3.** (F) and the instances: add theorem or section numbers for Mauldin–Urbański 1996 and Falconer's *Techniques*
  (cookie-cutters and bounded distortion). Cite Hensley, J. Number Theory 40 (1992) 336–358, Jenkinson–Pollicott,
  ETDS 21 (2001) 1429–1445, Jenkinson, Stoch. Dyn. 4 (2004) 63–76, and Jarník, Prace Mat.-Fiz. 36 (1928/29) 91–106. Note
  the strong separation on $[\frac1{K+1},1]$ and the gap $\ge\frac1{K+1}$ between the translates $n+E_K$.
- **N4.** §2.1 Credit and §0: cite PSS 2000 Prop. 1.3 (and Kaufman 1968, Falconer 1982, Peres–Schlag 2000 Thm 5.12) as
  the classical fractal-parameter results. Say that C1 is their Ahlfors-regular analogue for the $b$-family.
- **N5.** §1.3: state that the one-heavy-point constant is uniform in $(u,v)$, since $\lambda\in[1-2a-\rho,\Lambda_0]$.

## 9. Files used

- Target: `targets/packing-cantor-sums/constructor_C.md` (md5 `f778a567b7db3dd274ef08a9258a7f1d`).
- Target code: `code_C/golden_fixed.py` and `code_C/out_fixed_*.txt`. I did not run `golden_E.py`.
- Paper: `paper/packing-cantor-sums/main.tex`, §4–§6.
- Sheet: `problems/N191-packing-measure-of-c-a-c-b-in-the-subcritical-ca/problem.tex`.
- Earlier records: `targets/packing-cantor-sums/AUDIT.md`, `audit_hostile.md` and `NOTE.md` (§3.4).
- Other constructors: `constructor_A.md` §6 (Lemma 6.1, Props 6.3–6.4); `constructor_B.md` (Remark 2.2, Theorem B3,
  Prop. B4, Lemma 5.5, the SNR definition, Example 5.4).
- New, by this audit: `code_hostile_C/check_E_small.py` with outputs `out_check_golden8.txt`, `out_check_silver8.txt`
  and `out_check_golden20.txt`; `code_hostile_C/dim_EK.py` with output `out_dim_EK.txt`.
- External reading:
  - NPS, arXiv:0905.3850;
  - Mattila, Publ. Mat. 48 (2004);
  - Orponen, arXiv:1204.2121;
  - Solomyak, Math. Comput. Appl. 28 (2023) 65;
  - Rams 2002 and 2005;
  - Hochman 2014;
  - abstracts of the 2026 citing works.
  Downloads went to `/tmp` only.

## 10. Confirmation of version 2

Date: 2026-12-20, 10:18 PM PST.

Target: `constructor_C.md` version 2, commit 8fa609b0, md5 `4d82e166dc3e9c59a3940ea5210b010c`, 612 lines. The
working tree equals the commit. I compared it with the audited version using
`git diff 5aa1e80d -- targets/packing-cantor-sums/constructor_C.md` (84 insertions, 35 deletions).

**Verdict: CONFIRMED.** R1–R4 and N1–N5 are applied correctly, Corollary C1‴ is now **VALID**, and no other mathematics
changed. Two optional cosmetic remarks follow at the end.

**R1–R4 (new §2.3, l. 332–378).**

| requested check | result |
|---|---|
| every test halts | yes |
| only rationals are compared | yes |
| $r_0$ is defined | yes, $r_0=\frac12$ |
| hard-wired constants are stated | yes: $Z_0$, $m$, rational $L\ge8eC_{10}$, $\hat\Lambda\ge\Lambda$, $\hat\Lambda'\ge\Lambda'$, $\hat C_8\ge C_8$; only their existence is used; $\rho_0=b_1/2$ is shown non-circular |
| acceptance implies $F_{r_i/2}\le4eL$ on $\Psi(Z_i)$ | yes |
| some cylinder is always accepted (for $L\ge8eC_{10}$) | yes |

What I checked:
- *Step 1.* $2^{-\lceil2x\rceil}\le4^{-x}\le e^{-x}$. With $x=\hat C_8/\check\rho_{i-1}\ge C_8/\rho_{Z_{i-1}}$ (note $C_8>0$) and
  $q_i\le\frac12$, this gives $q_i\le r_{\rho_{Z_{i-1}}}$. Then $r_i=2^{-n_i}\le\min(r_{\rho_{Z_{i-1}}}/4,r_{i-1}/2)$. That $r_i$
  may now be smaller than in version 1 is harmless, since no step uses a lower bound on $r_i$.
- *Step 2.* $\check\delta_i\le\delta_i$, because $\hat\Lambda\ge\Lambda$, $\hat\Lambda'\ge\Lambda'$ and $n_i\ge n_i\log2=\log(1/r_i)$.
  The level exists because the largest $\rho_Z$ and $2^{-\ell}$ both tend to 0. The listed $Z$ partition $Z_{i-1}$ and
  satisfy $\rho_Z\le\hat\rho_Z\le\check\delta_i\le\delta_i$.
- *Step 3.* $\alpha_Z\in Z$, and $\tilde b,b_Z\in[b_1/2,b_2]$, where $\Lambda$ applies. Each of the three error terms is
  $\le r_i/12$ (the middle one because $\Lambda\le\hat\Lambda$). So
  $\{|A+b_Z^mB_{b_Z}|\le r_i\}\subset\{|\hat S|\le\frac54r_i\}\subset\{|A+b_Z^mB_{b_Z}|\le\frac32r_i\}$, which gives the two-sided
  bound on $U_Z$. $U_Z$ is a finite sum of dyadic rationals, with exact rational comparisons.
- *Step 4.* Acceptance gives $U_Z\le\frac32\cdot\frac43y_Z=2y_Z$. Conversely $U_Z\le y_Z\le\hat y_Z$ forces acceptance. The
  searches for $\check\rho_{i-1}$, the level, $\tilde b$ and $\hat y_Z$ each halt, because the target is positive or exists.
  So the scan over the finite list cannot hang.
- *Accepted cylinders are good.* For $b\in\Psi(Z_i)$:
  $\mathcal C_{\nu_b}(r_i/2)\le\mathcal C_{\nu_{b_Z}}(\frac34r_i)\le U_Z\le2y_Z$. Also $r_i^{s(b_Z)}\le e\,r_i^{s(b)}$ and
  $2^{s(b)}\le2$, so $F_{r_i/2}(b)\le4eL$.
- *Some cylinder is accepted.*
  - Lemma C1-loc applies at radius $4r_i\le r_{\rho_{Z_{i-1}}}$, since $\rho_{Z_{i-1}}\le\rho_{Z_0}\le\rho_0/2$.
  - Markov's inequality gives $b^\star$ with $F_{4r_i}(b^\star)\le2C_{10}$.
  - For the listed $Z$ containing $\Psi^{-1}(b^\star)$:
    $U_Z\le\mathcal C_{\nu_{b^\star}}(\frac94r_i)\le2C_{10}4^{s}r_i^{s(b^\star)}\le8eC_{10}r_i^{s(b_Z)}\le y_Z$.
  - So that $Z$ passes, unless an earlier one was accepted.
- *Limit.* $\rho_{Z_i}\le\delta_i\le r_i/(4\Lambda)\to0$. So the levels tend to infinity and every partial quotient of $\alpha$
  is printed. $F_{r_i/2}(\Psi(\alpha))\le4eL$ for all $i$, and Lemma 4.1(i) applies.

**N1–N5, by the diff.** The diff has nine hunks: the version line, §0 (N4), §1.3 (N5), the statement of Theorem C1 (N1),
Claim 3 (N1), the §2.1 Credit (N4), (F) (N3), the proof of C1‴ (R1–R4), and C1-box (ii) (N2). No other line changed.
- N1: no other passage uses $\pi\le\bar\pi$. C1-loc assumes its own upper bound for $\bar\pi$.
- N2: $|k-k'|\le N_*-1$ gives at most $\lfloor N_*\rfloor\le N_*$ indices per interval. Steps (iii)–(v) are unchanged and still
  valid.
- N3: I checked the new theorem numbers.
  - Mauldin–Urbański 1996, Lemma 3.14: Das–Fishman–Simmons–Urbański (arXiv:1603.01467, Thm 1.3, ref. [31]) cite the same
    number for the same fact.
  - Corollary 4.18: its content matches the authors' preprint. Counting the preprint's numbered statements gives 4.18, by
    the same convention that reproduces Lemma 3.14.
  - Falconer, *Techniques*: Ch. 4 is "Cookie-cutters and bounded distortion", and Corollaries 4.3, 4.4 and 4.6 say what
    is claimed, for two branches.
  - I could not open the 1999 Trans. AMS paper; the agreement with it is the constructor's claim.
- N4: the references are those recommended in §8.
- N5: the uniformity sentence is correct; it follows from the support statement.

**Cosmetic remarks (optional, not blocking).**
1. The letter $\ell$ now has three meanings in §2: $\ell_k=b_1/(2(m+k))$, $\ell_1=\log(1/b_1)$ in $C_8$, and the cylinder
   levels $\ell_0,\ell_{i-1},\ell$ of C1‴. A different letter for the levels would avoid this clash.
2. Step 3, "the least integers $n,n'$": write $n,n'\ge0$. If $\tilde b^m\le r_i/12$ the least integer $n'$ would be negative;
   with $n'=0$ the error bound still holds.

Additional files used: `constructor_C.md` version 2 and the diff above; the Mauldin–Urbański preprint (authors' web
page); arXiv:1603.01467; the table of contents and text of Falconer's *Techniques*.
