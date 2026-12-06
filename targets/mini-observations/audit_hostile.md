# Hostile audit of mini-observations O1, O2, O4, O5

- Role: hostile auditor (see `targets/ROLES.md`). Date: 2026-12-06. O3 is not audited here.
- Versions audited: the items O1, O2, O4, O5 of `NOTE.md`, and the openness blocks they cite:
  - O1: `catalog/openness/A1_bellman.md`, block "P077-Q2";
  - O2: `catalog/openness/E1_uncertainty.md`, block "P026-Q1";
  - O4: `catalog/openness/A2_weights.md`, block "P089-Q1";
  - O5: `catalog/openness/W001_unsolved_page.md`, block "W001-Q3".
- Primary sources checked:
  - `data/src/P077/main.tex` (§1.1 and §5.1);
  - `data/src/P087/main.tex` (§1.2 and §3);
  - `data/src/P026/main.tex` (§6.2);
  - `data/pdf/P089.pdf` (text extracted with `pdftotext -raw`);
  - the verbatim quotation of the archived page in `catalog/papers/W001.md`;
  - the arXiv sources of 1807.04399 (Paata Ivanisvili–Zbarsky) and 1908.08487 (Zbarsky);
  - the web texts named under "novelty" for each item.
- Numerics: Python with numpy 2.5, scipy 1.18 and mpmath 1.3.
  - The scripts were run outside the repository, because this audit may write only this file.
  - Every formula used and every number obtained is reproduced below. The O2 script, which supports the one new negative result, is in Appendix A.

## Verdicts at a glance

| Item | Claim audited | Verdict |
|---|---|---|
| O1 | The literal P077-Q2 has a negative answer: no Young function works | **VALID WITH FIXES** (all minor, listed in §O1(d)). It answers only the literal question, which is folklore-level. The meaningful version is the separated bump conjecture P087-Q1, which the example does not touch. |
| O2 | The literal "ideal" bound $\lvert E\rvert^c$ fails | **VALID WITH FIXES.** The core claim and all its numbers are correct. The add-on "fails by a constant factor, so only $\kappa(c)\lvert E\rvert^c$ can hold" (the "corrected form" in the openness block) is **false**: $\kappa(c)=0$ for every $c\in(0,1)$ (Proposition 2.3). The fix is to replace the add-on by Proposition 2.3. |
| O4 | The centered Lerner inequality fails at $p=n/(n-2)$ for balls, $n\ge3$ | **VALID.** Caveat: the endpoint lies outside the range the poster asks about ($1<p<n/(n-2)$). The claim fills the gap between the poster's Remark 1 and its question; it does not answer the question. |
| O5 | The literal W001-Q3 has a negative answer | **VALID** for Bohr almost periodicity, the standard meaning. A variant that also works for mean (Besicovitch/Weyl) notions is given in §O5(b). |

---

## O1 — P077-Q2: a single one-sided bump on $v$

### (a) The question as posed

From P077 (`data/src/P077/main.tex`, §5.1 "One sided bumps", lines 1339–1343), verbatim:

> This leads to a very natural in our opinion) question "can one "bump" only one weight to get the two weight estimate?" For example, can one find a reasonable Young function $\Phi$ that the condition
> $\sup_{I} \left(|I|^{-1} \int_I w \right) \|v\|_{L^\Phi(I)} <\infty$
> implies the boundedness in $L^2$ of the operator $M_{v^{1/2}} T M_{w^{1/2}}$ for all (bounded) Calderón–Zygmund operators $T$?

Definitions in P077 (§1.1):
- $M_\varphi$ is multiplication by $\varphi$.
- $w=u^{-p'/p}$, which is $u^{-1}$ for $p=2$, where $u$ is the domain weight of $T:L^2(u)\to L^2(v)$. So $v$ is the target weight, and $w$ is the dual of the domain weight.
- "weights (i.e. non-negative functions) $v,w$". P077 stresses that the symmetric formulation is *more general* than the $L^p(u)\to L^p(v)$ one, so weights vanishing on sets are allowed.
- The normalized Orlicz norm is $\|f\|_{L^\Phi(I)}=\inf\{\lambda>0:\ \int_I\Phi(f/\lambda)\,dx/|I|\le1\}$.
- $T$ ranges over $L^2$-bounded CZOs, and the setting is $\mathbb R^d$ with cubes $I$.

A negative answer therefore needs, for every Young function $\Phi$, one pair $(v,w)$ and one bounded CZO $T$ such that the condition holds and $M_{v^{1/2}}TM_{w^{1/2}}$ is unbounded on $L^2$. The claim supplies a single pair that works for all $\Phi$ simultaneously, with $T=H$. This matches the logical form of the question. The bump on $v$ and the plain average on $w$ are on the correct sides, as in the quote. The operator is the one in the quote.

### (b) Full proof

**Lemma 1.1.** Let $\Phi:[0,\infty)\to[0,\infty)$ be a Young function (convex, increasing, $\Phi(0)=0$, finite-valued, not identically zero). Put $t_\Phi:=\sup\{t:\Phi(t)\le1\}$. Then $t_\Phi\in(0,\infty)$, and $\|v\|_{L^\Phi(I)}\le\|v\|_{L^\infty(I)}/t_\Phi$.

*Proof.*
- $\Phi$ is continuous with $\Phi(0)=0$, so $t_\Phi>0$. A convex, non-zero, increasing function tends to $\infty$, so $t_\Phi<\infty$, and $\Phi(t_\Phi)=1$ by continuity.
- With $\lambda=\|v\|_\infty/t_\Phi$ we have $v/\lambda\le t_\Phi$ a.e. on $I$, so $\Phi(v/\lambda)\le1$ and the normalized average is $\le1$. $\square$

So a bound for $\sup_I\langle w\rangle_I\|v\|_{L^\infty(I)}$ gives the one-sided condition for every $\Phi$, with constant multiplied by $1/t_\Phi$. The checker's "$\le3$ for every $\Phi$" is exact only when $\Phi(1)\le1$. Otherwise the constant is $3/t_\Phi$. This is harmless (fix F1.1).

**Proposition 1.2 (tail example).** Let $w=\mathbf 1_{[0,1]}$ and $v=1+|x|$ on $\mathbb R$.

(i) For every interval $I$: $\langle w\rangle_I\|v\|_{L^\infty(I)}\le3$.

*Proof of (i).*
- If $|I\cap[0,1]|=0$, the product is $0$.
- If $I$ meets $[0,1]$ and $|I|\le1$, then $I\subset[-1,2]$. So $\sup_Iv\le3$ and $\langle w\rangle_I\le1$.
- If $I$ meets $[0,1]$ and $|I|>1$, then every $x\in I$ has $|x|\le|I|+1$. So $\sup_Iv\le|I|+2$, while $\langle w\rangle_I\le1/|I|$. The product is $\le1+2/|I|<3$. $\square$

Sampling $2\cdot10^5$ random intervals at all scales gives a supremum of $2.0000$, approached by tiny intervals at $x=1$. So the true constant is $2$.

(ii) $M_{v^{1/2}}HM_{w^{1/2}}$ is unbounded on $L^2(\mathbb R)$, where $Hf(x)=\pi^{-1}\,\mathrm{p.v.}\!\int f(y)(x-y)^{-1}dy$.

*Proof of (ii).*
- For $f=\mathbf 1_{[0,1]}\in L^2$ we have $w^{1/2}f=\mathbf 1_{[0,1]}$ and $H\mathbf 1_{[0,1]}(x)=\pi^{-1}\log|x/(x-1)|$.
- For $x\ge2$: $\log\frac{x}{x-1}=-\log(1-1/x)\ge1/x$.
- Hence $\int v|H(w^{1/2}f)|^2\ge\pi^{-2}\int_2^\infty(1+x)x^{-2}dx=\infty$, while $\|f\|_2=1$. $\square$

The operator is defined on all of $L^2$, because $w$ is bounded with compact support. Unboundedness also holds under the weakest notion of boundedness, the bilinear form on functions with separated compact supports, which P077 §5.2 mentions. Take $g=v^{1/2}H(w^{1/2}f)\mathbf 1_{[2,R]}$ normalized; the form then grows like $(\log R)^{1/2}$.

**Proposition 1.3 (localized family).** Let $0<\delta\le1/4$, $w_\delta=\mathbf 1_{[0,\delta]}$ and $v_\delta=\frac{|x|+\delta}{\delta}\mathbf 1_{[-1,1]}$.

Statements:
- (i) $\langle w_\delta\rangle_I\|v_\delta\|_{L^\infty(I)}\le3$ for all intervals $I\subset\mathbb R$.
- (ii) $\pi^{-2}\log\frac1{2\delta}\le\|M_{v_\delta^{1/2}}HM_{w_\delta^{1/2}}\|^2\le\frac2{\pi^2}\big(\log\frac1\delta+1\big)+4$.

*Proof.*
- (i) Assume $I$ meets $[0,\delta]$; otherwise the product is $0$.
  - If $|I|\le\delta$, then $I\subset[-\delta,2\delta]$, so $\sup_Iv_\delta\le3$ and $\langle w_\delta\rangle_I\le1$.
  - If $|I|>\delta$, every $x\in I$ has $|x|\le|I|+\delta$. So $\sup_Iv_\delta\le(|I|+2\delta)/\delta$, while $\langle w_\delta\rangle_I\le\delta/|I|$. The product is $\le3$.
- (ii), lower bound.
  - Take $f=\mathbf 1_{[0,\delta]}$, so $\|f\|^2=\delta$, and use $H f(x)=\pi^{-1}\log|x/(x-\delta)|$.
  - For $x\in[2\delta,1]$ we have $\log\frac{x}{x-\delta}\ge\delta/x$ and $v_\delta\ge x/\delta$.
  - So $\int v_\delta|Hf|^2\ge\pi^{-2}\int_{2\delta}^1\frac x\delta\frac{\delta^2}{x^2}dx=\frac{\delta}{\pi^2}\log\frac1{2\delta}$.
- (ii), upper bound. Rescale $x=\delta s$; the operator norm is invariant under dilations. Then $w=\mathbf 1_{[0,1]}$ and $v=(|s|+1)\mathbf 1_{|s|\le1/\delta}$. For $f\in L^2[0,1]$:
  - $\int_{|s|\le3}v|Hf|^2\le4\|f\|^2$.
  - For $|s|>3$: $|Hf(s)|\le\pi^{-1}\|f\|_1/(|s|-1)\le\pi^{-1}\|f\|_2/(|s|-1)$.
  - Hence $\int_{3<|s|<1/\delta}\le\frac{2\|f\|^2}{\pi^2}\int_3^{1/\delta}\frac{s+1}{(s-1)^2}ds\le\frac{2\|f\|^2}{\pi^2}(\log\frac1\delta+1)$. $\square$

Numerics. The test-function ratio $\pi^{-2}\int_{|s|\le1/\delta}(|s|+1)\log^2|s/(s-1)|\,ds$, computed by adaptive quadrature with log substitution on the far pieces:

| $\delta$ | $10^{-2}$ | $10^{-4}$ | $10^{-6}$ | $10^{-8}$ | $10^{-12}$ |
|---|---|---|---|---|---|
| ratio | 2.4018 | 3.3370 | 4.2702 | 5.2034 | 7.0698 |
| $\frac2{\pi^2}\log\frac1\delta$ | 0.9332 | 1.8664 | 2.7996 | 3.7328 | 5.5992 |

The difference converges to $1.4706$. So $\|\cdot\|^2=\frac2{\pi^2}\log\frac1\delta+O(1)$, the logarithm is sharp, and the checker's "$\gtrsim\log(1/\delta)$" is confirmed. The tail example truncated to $[-X,X]$ is the same computation with $\delta=1/X$.

**Proposition 1.4 (auditor's strengthening: one pair supported in $[0,1]$, $v\le1$, $w\in L^1$).**

Construction. For $k\ge1$ put
- $r_k=2^{-k-2}$, $a_k=2^{-k}$, $\eta_k=e^{-k}$;
- $J_k=[a_k-r_k,a_k+r_k]=[\tfrac34 2^{-k},\tfrac54 2^{-k}]$ (pairwise disjoint, separated by gaps, contained in $(0,1)$);
- $W_k=[a_k,a_k+\eta_kr_k]\subset J_k$;
- $w=\sum_k\frac2{\eta_k}\mathbf 1_{W_k}$ and $v=\sum_k\frac{|x-a_k|+\eta_kr_k}{2r_k}\mathbf 1_{J_k}$.

Then $0\le v\le1$, $\|w\|_1=\sum_k2r_k<\infty$, and the following hold:
- (i) $\sup_I\langle w\rangle_I\|v\|_{L^\infty(I)}\le9$.
- (ii) $M_{v^{1/2}}HM_{w^{1/2}}$ is unbounded.

*Proof.*
- Copy $k$ is the image of the pair of Proposition 1.3 (with $\delta=\eta_k$) under $x\mapsto a_k+r_kx$, with $w$ multiplied by $\alpha_k=2/\eta_k$ and $v$ by $1/\alpha_k$.
  - Averages and suprema are invariant under affine maps, so the condition is preserved; the factors $\alpha_k$ and $1/\alpha_k$ cancel in the product.
  - The operator norm is also invariant. Dilations commute with $H$, and both sides of the $L^2$ inequality scale alike. Multiplying $w$ by $\alpha$ and $v$ by $\alpha^{-1}$ multiplies the operator by $\alpha^{1/2}\alpha^{-1/2}=1$.
- (i), interval $I$ meeting exactly one $J_k$: the product equals the copy-$k$ product, which is $\le3$ by Proposition 1.3(i).
- (i), interval $I$ meeting at least two $J$'s.
  - Then $\sup_Iv\le1$.
  - If $I$ meets $W_j$, it also leaves $J_j$. So $|I|\ge\operatorname{dist}(W_j,\partial J_j)\ge r_j(1-\eta_j)\ge r_j/2$, and $J_j$ (length $2r_j\le4|I|$) lies in the interval of length $9|I|$ concentric with $I$.
  - The $J_j$ are disjoint, so $\langle w\rangle_I\le|I|^{-1}\sum_{j:W_j\cap I\ne\emptyset}2r_j\le9$.
- (ii) For $f$ supported in $W_k$ we have $w^{1/2}f=w_k^{1/2}f$ and $v\ge v_k$. So the norm is at least the copy-$k$ norm, which is $\ge\pi^{-2}\log\frac1{2\eta_k}=\pi^{-2}(k-\log2)\to\infty$. $\square$

Numerics: sampling $\approx 6.5\cdot10^4$ intervals at all scales ($25$ copies) gives a supremum of $1.998$, below the proven bound $9$.

Consequences:
- The answer is negative even with $v\in L^\infty$ and the $L^\infty$ "bump", with $w\in L^1$, and with compact supports. No bump on $v$ of any strength helps.
- On the circle (the setting of the Koosis motivation in §5.1), put all copies in $[0,0.4]$.
  - $\cot(\pi t)-(\pi t)^{-1}$ is bounded for $|t|\le0.4$.
  - The difference between the conjugate-function operator and $M_{v^{1/2}}HM_{w^{1/2}}$ is then Hilbert–Schmidt, with $\|\cdot\|_{HS}^2\le C\|v\|_1\|w\|_1$.
  - Arcs longer than $1/2$ give a product $\le2\|w\|_1$. So the circle version fails too.
- Strictly positive weights: replace $v$ by $v+\varepsilon\mathbf 1_{\mathbb R\setminus\cup J_k}$ and $w$ by $w+\varepsilon'$.
  - The condition stays bounded. An interval meeting both $W_k$ and the complement of $\cup J_j$ leaves $J_k$, so the "$\le9$" bound for $\langle w\rangle_I$ applies.
  - The lower bound survives. Use test functions $f=(w/(w+\varepsilon'))^{1/2}f_0$, which satisfy $\|f\|\le\|f_0\|$.
- Every dimension $d$: take $w=\mathbf 1_{[0,1]^d}$, $v=(1+|x|)^d$ and $T=R_1$, the first Riesz transform.
  - Cubes meeting $[0,1]^d$ with $\ell(I)\le1$ give a product $\le(1+2\sqrt d)^d$. Cubes with $\ell(I)>1$ give $\le(3\sqrt d)^d$.
  - In the cone $\{x_1>|x|/2\}$ one has $R_1\mathbf 1_{[0,1]^d}(x)\ge c_d|x|^{-d}$ for large $|x|$, so $\int v|R_1\mathbf 1_{[0,1]^d}|^2\gtrsim\int^\infty|x|^{-d}dx=\infty$.

**Check of the checker's gluing sentence.**
- The sentence: "gluing far-apart copies with $\delta_k\to0$ (gaps growing fast enough, e.g. $\gg\delta_k^{-2}$) gives a single pair".
- It is correct for, e.g., $\delta_k=e^{-k}$ with $a_{k+1}-a_k\ge2+2/\delta_{k+1}$.
  - Suppose $I$ meets the $v$-supports of copies $l<\dots<L$.
  - Then $|I|\ge a_L-a_{L-1}-2\ge2/\delta_L$, $\sup_Iv\le2/\delta_L$, and $\langle w\rangle_I\le\sum_k\delta_k/|I|\le1/|I|$, so the product is $\le1$.
- The phrase "$\gg\delta_k^{-2}$" alone is not sufficient for arbitrary $\delta_k\downarrow0$. Take plateaus: $\delta_k=\varepsilon_j$ on blocks of $N_j=\varepsilon_j^{-6}$ consecutive copies, with $\varepsilon_{j+1}=\varepsilon_j^4$ and the gap before copy $k$ equal to $C\delta_k^{-2}$. Let $I$ run from the start of block $j$ to the near edge of the $v$-support of the first copy of block $j+1$.
  - Then $|I|\approx N_jC\varepsilon_j^{-2}+C\varepsilon_{j+1}^{-2}=2C\varepsilon_j^{-8}$.
  - The $w$-mass in $I$ is $N_j\varepsilon_j=\varepsilon_j^{-5}$, and $\sup_Iv\approx1/\varepsilon_{j+1}=\varepsilon_j^{-4}$, because $v$ is largest at the edges of each copy.
  - So the product is $\approx1/(2C\varepsilon_j)\to\infty$.
- This is fix F1.2. Proposition 1.4 makes the gluing unnecessary.

**Why the literal question is easy: the mechanism.**
- For $T=H$ and any interval $I$, the function $H(w\mathbf 1_I)$ has constant sign off $I$, and $|H(w\mathbf 1_I)(x)|\ge w(I)/(\pi(|I|+\operatorname{dist}(x,I)))$ there.
- Testing on $f=w^{1/2}\mathbf 1_I$ therefore gives the necessary "one-tailed $A_2$" condition
  $$\sup_I\ \langle w\rangle_I\int_{\mathbb R\setminus I}\frac{v(x)\,|I|}{(|I|+\operatorname{dist}(x,I))^2}dx\ \le\ \pi^2\|M_{v^{1/2}}HM_{w^{1/2}}\|^2 .$$
- A condition local to $I$ in $v$, such as $\|v\|_{L^\Phi(I)}$, can never control the Poisson tail of $v$.
- The tail is controlled precisely by a bump on $w$.
  - The tail integral is $\lesssim\sum_{k\ge1}2^{-k}\langle v\rangle_{2^kI}$.
  - Generalized Hölder on $2^kI$ with $\|\mathbf 1_I\|_{L^{\bar\Phi}(2^kI)}=1/\bar\Phi^{-1}(2^k)$, where $\bar\Phi$ is the complementary function, gives $\langle w\rangle_I\le2^{k+1}\|w\|_{L^\Phi(2^kI)}/\bar\Phi^{-1}(2^k)$.
  - Hence $\langle w\rangle_I\cdot\text{tail}\lesssim K\sum_k1/\bar\Phi^{-1}(2^k)$, with $K=\sup_J\langle v\rangle_J\|w\|_{L^\Phi(J)}$. The sum is finite for the usual bumps, e.g. $L^2$ and log bumps.
- So the bump on $w$, not the bump on $v$, kills the tail, and a single bump on $v$ must fail.
- Both of the checker's examples are instances: the tail integral diverges for $I=[0,1]$, resp. equals $\asymp\log(1/\delta)$ for $I=[0,\delta]$.
- The same authors' later paper P087 (§1.2 "History of the question", display `1sba2`, `data/src/P087/main.tex` lines 337–351) formulates "bump only one weight at a time" as the pair of separated conditions. That is the meaningful question (P087-Q1), and it is not touched.
  - The examples violate the second separated condition $\sup_I\langle v\rangle_I\|w\|_{L^\Phi(I)}<\infty$ for every $\Phi$ with $\Phi(t)/t\to\infty$, as they must by the previous bullet.
  - For $I=[-R,R]$ in the tail example it equals $\frac{R+2}{2}\cdot\frac1{\Phi^{-1}(2R)}\to\infty$.

**Side remark in the openness block: "weak type does hold under this condition (P087, Theorem 3.2)".**
- This is overstated. P087 Theorem 3.2 assumes "$\Phi$ satisfies all conditions from the theorem above", that is, the restrictive $\varepsilon$-hypotheses of P087 Theorem 3.1.
- Cruz-Uribe–Reznikov–Volberg (Adv. Math. 255 (2014), arXiv:1112.0676, Introduction) state that the weak-type one-sided conjecture "is only known for log bumps". We did not check later progress.
- For the specific $f=\mathbf 1_{[0,1]}$ of the tail example, $\lambda^2v\{|Hf|>\lambda\}$ is indeed bounded.
  - It equals $2\lambda/\pi+\pi^{-2}+\lambda^2/4+o(\lambda^2)$ as $\lambda\to0$, from $|Hf(x)|=\pi^{-1}(|x|^{-1}\pm\tfrac12x^{-2}+\dots)$.
  - It tends to $0$ as $\lambda\to\infty$.
  - Its maximum is about $0.29$, attained near $\lambda\approx0.3$ (computed by root finding).
- This is fix F1.3.

### (c) Novelty

- The heuristic that strong type needs bumps on both weights is printed in Cruz-Uribe–Pérez, Ann. Sc. Norm. Super. Pisa (5) 1 (2002) 821–849, §1.2: "Unlike the condition for the maximal operator, (1.7), we need 'bumps' on both weights. This is natural since the operators we consider are essentially self adjoint, so any condition must also be sufficient for the dual inequality." The same paper cites Muckenhoupt–Wheeden (Studia Math. 55 (1976)) for the failure of the two-weight $A_p$ condition for $H$.
- The example $w=\mathbf 1_{[0,1]}$, $v=1+|x|$ is the standard "tails" obstruction. It satisfies the one-sided condition even with the $L^\infty$ norm, because $v$ is essentially constant at each scale.
- We did not find the explicit example stated in connection with P077-Q2. Searched: the web texts above and the checker's searches. Assessment: correct but folklore-level. It should not be presented as a research result.

### (d) Verdict on O1: VALID WITH FIXES

- F1.1. State the condition constant as $3/t_\Phi$ with $t_\Phi=\sup\{\Phi\le1\}$, or assume $\Phi(1)\le1$. The sharp $L^\infty$ constant is $2$.
- F1.2. Replace "gaps $\gg\delta_k^{-2}$" by an explicit sufficient condition: $\delta_k=e^{-k}$ and $a_{k+1}-a_k\ge2+2/\delta_{k+1}$. Better, use Proposition 1.4, a single pair in $[0,1]$ with $v\le1$ and $w\in L^1$, which also covers the circle.
- F1.3. Qualify the weak-type remark. It holds for the $\Phi$ covered by P087 Thm 3.2 or by Cruz-Uribe–Pérez 1999 (log bumps), not "under this condition" for every $\Phi$.
- F1.4 (catalogue). Make the labels consistent. The A1 summary table says SOLVED; the block says "STILL OPEN in the literature". Recommended wording: "literal question: negative, by an elementary folklore-level example (tails/Poisson-$A_2$); the intended question is the separated bump conjecture P087-Q1, unaffected". This is not progress on any open problem.

---

## O2 — P026-Q1: the "ideal" bound $|E|^c$ for level sets of logarithmic potentials

### (a) The question as posed

From P026 (`data/src/P026/main.tex`, §6.2, lines 737–753), verbatim:

> Let $u$ be a subharmonic function in the complex plane $\mathbb C$ with compactly supported Riesz measure $\mu$, $\mu(\mathbb C)\le1$, and let $u|_{[0,1]}\le0$. Let $E\subset[0,1]$ be a subset of positive measure such that $u|_E\le-\delta$. **Problem.** Given $c$, $0<c<1$, estimate from below the length of the set $\{x\in[0,1]:u(x)\le-c\delta\}$. An "ideal" lower bound would be $|E|^c$, which is true in the trivial limiting cases $c=0$ and $c=1$. Probably, our polynomial comparison lemma (combined with a suitable atomization of the Riesz measure $\mu$) yields an "asymptotic" lower bound $|E|^{c+\epsilon}$.

Points of interpretation:

(I1) **Harmonic part.**
- Literally, "subharmonic in $\mathbb C$ with compactly supported Riesz measure" means $u=U^\mu+h$, with $U^\mu=\int\log|z-\zeta|\,d\mu(\zeta)$ and $h$ an arbitrary entire harmonic function.
- Under that reading the problem is trivial and the answer is only $|E|$; see Proposition 2.0.
- The intended class is clearly $u=U^\mu+\mathrm{const}$, which is the class $\frac1n\log|P|$ of the paper. The checker's openness block states this reading explicitly, and we audit under it.

(I2) **Choice of $E$.** The bound must hold for every admissible $E$. Taking $E=\{u\le-\delta\}\cap[0,1]$, the largest choice, is legitimate for counterexamples.

(I3) **Mass normalization.**
- The question is invariant under $u\mapsto\lambda u$, $\delta\mapsto\lambda\delta$: the sets $E$ and $\{u\le-c\delta\}$ are unchanged.
- So $\mu(\mathbb C)\le1$ plays no role in bounds depending only on $|E|$ and $c$. It would matter only for $\delta$-dependent bounds.

**Proposition 2.0 (literal reading).** If $h$ is allowed, then for every $c\in(0,1)$, $\inf|\{u\le-c\delta\}|/|E|^c=0$.

*Proof.*
- Fix $\varepsilon\in(0,1/4)$. Let $g$ be continuous with $g=-3/2$ on $[0,\varepsilon]$, $g=-c/2$ on $[2\varepsilon,1]$, and linear in between.
- By Weierstrass, pick a real polynomial $P$ with $\|P-g\|_{\infty,[0,1]}<\min(c/4,1/4)$. Then $u=\operatorname{Re}P(z)$ is harmonic, with Riesz measure $0$.
- We have $u\le-c/4<0$ on $[0,1]$, $u\le-1$ on $[0,\varepsilon]$ (take $\delta=1$, so $|E|\ge\varepsilon$), and $\{u\le-c\}\subset\{g\le-3c/4\}\subset[0,2\varepsilon]$.
- So the ratio is $\le2\varepsilon^{1-c}\to0$. $\square$

### (b) Re-derivation of the checker's claims and a stronger negative result

**Proposition 2.1 (symmetric example; checker's main claim).**
- Let $u(z)=\tfrac12\log|z|+\tfrac12\log|z-1|+\log2$, so $\mu=\frac12\delta_0+\frac12\delta_1$ and $u(x)=\frac12\log(4x(1-x))$ on $[0,1]$.
- Then $\max_{[0,1]}u=u(\frac12)=0$.
- For $t>0$: $\{u\le-t\}\cap[0,1]=[0,x_t]\cup[1-x_t,1]$ with $x_t=\frac12(1-\sqrt{1-e^{-2t}})$. Hence $|\{u\le-t\}|=1-\sqrt{1-e^{-2t}}=\frac{e^{-2t}}2(1+O(e^{-2t}))$.
- So $\frac{|\{u\le-c\delta\}|}{|\{u\le-\delta\}|^c}\to\frac{e^{-2c\delta}/2}{(e^{-2\delta}/2)^c}=2^{c-1}<1$ as $\delta\to\infty$. $\square$

Numerics with 60–80 digits and bisection in $\log$ distance:

| $c$ | ratio at $\delta=2$ | $\delta=6$ | $\delta=12$ | $\delta=25$ | $2^{c-1}$ |
|---|---|---|---|---|---|
| 1/4 | 0.661726 | 0.602194 | 0.594972 | 0.594604 | 0.594604 |
| 1/2 | 0.731114 | 0.707545 | 0.707108 | 0.707107 | 0.707107 |
| 3/4 | 0.848692 | 0.840921 | 0.840896 | 0.840896 | 0.840896 |

This confirms the checker's "0.7071 for $c=\frac12$, $\delta=12$".

**Proposition 2.2 (unequal masses; checker's constants).**
- Masses $m\in(\frac12,1)$ at $0$ and $1-m$ at $1$: $u=m\log x+(1-m)\log(1-x)+H(m)$, where $H(m)=-m\log m-(1-m)\log(1-m)$, so that $\max_{[0,1]}u=u(m)=0$.
- Near $0$, $|\{u\le-t\}|\sim e^{-(t+H(m))/m}$. Near $1$ the set is $O(e^{-t/(1-m)})=o(e^{-t/m})$.
- So the ratio tends to $e^{-(1-c)H(m)/m}$.
- Checked values:
  - $m=0.52$, $c=\frac12$: $0.648622$ at $\delta=12$; $0.517645$ at $\delta=60$; limit $0.513904$.
  - $m=0.6$: $0.570728$.
  - $m=0.75$: $0.687365$.
- The checker's second configuration: $m=0.52$ at $0$, $0.48$ at $b=0.83$.
  - The maximum of $g=m\log|x|+(1-m)\log|x-b|$ on $[0,1]$ is at $x=1$: $g(1)=-0.850539>g(mb)=-0.878677$.
  - Ratios ($c=\frac12$): $0.632549$ ($\delta=20$), $0.488063$ ($\delta=60$), $0.481087$ ($\delta=120$), $0.481029$ ($\delta=400$).
  - Limit: $e^{-(1-c)C'/m}=0.481029$ with $C'=-\max g+(1-m)\log b$.
- So "$0.518$" and "$0.488$" are confirmed. The claim "$\kappa(\frac12)\le0.49$" is true but very far from sharp; see below.

**Proposition 2.3 (auditor: no bound $\kappa(c)|E|^c$ with $\kappa(c)>0$).**

Statement. For $m\in(0,\frac14]$ let $\mu=m\delta_0+(1-m)\delta_2$ and
$$u(z)=m\log|z|+(1-m)\log|z-2|+H(m)-\log2 .$$
Then for every $c\in(0,1)$ and every $\delta>(\log2)/c$, with $E=\{x\in[0,1]:u(x)\le-\delta\}$:
$$|E|>0,\qquad \frac{|\{x\in[0,1]:u(x)\le-c\delta\}|}{|E|^c}\ \le\ e\,(2m)^{1-c}\ \xrightarrow[m\to0]{}\ 0 .$$
Hence for every $c\in(0,1)$ there is no $\kappa(c)>0$ with $|\{u\le-c\delta\}|\ge\kappa(c)|E|^c$.

*Proof.*

1. Normalization and shape.
   - On $(0,1]$, $u(x)=m\log x+(1-m)\log(2-x)+H(m)-\log2$ and $u'(x)=\frac{2m-x}{x(2-x)}$.
   - So $u$ increases on $(0,2m]$ and decreases on $[2m,1]$; note $2m\le\frac12$.
   - $u(2m)=m\log(2m)+(1-m)\log(2-2m)+H(m)-\log2=0$. So $u\le0$ on $[0,1]$, with $u(0)=-\infty$.
   - $u(1)=H(m)-\log2\ge-\log2$.
   - The measure $\mu$ is compactly supported with $\mu(\mathbb C)=1$.

2. Sublevel sets. For $t>\log2$, $\{u\le-t\}\cap[0,1]=[0,x_t]$, where $x_t\in(0,2m)$ is the unique solution of $u(x_t)=-t$. Indeed $u\ge u(1)\ge-\log2>-t$ on $[2m,1]$.

3. Two-sided bound for $x_t$.
   - Put $A:=H(m)-m\log2$.
   - For $x\in(0,2m]$, $\log(2-x)\in[\log(2-2m),\log2]$. Therefore
     $$m\log x+A+(1-m)\log(1-m)\ \le\ u(x)\ \le\ m\log x+A .$$
   - Since $(1-m)\log\frac1{1-m}\le m$, the left side is $\ge m\log x+A-m$.
   - Evaluating at $x=x_t$ gives $e^{-(t+A)/m}\le x_t\le e^{-(t+A-m)/m}$.

4. The ratio. For $\delta>(\log2)/c$ both levels exceed $\log2$. So
   $$\frac{x_{c\delta}}{x_\delta^{\,c}}\le\frac{e^{-(c\delta+A-m)/m}}{e^{-c(\delta+A)/m}}=e\cdot e^{-(1-c)A/m}.$$

5. Lower bound for $A/m$.
   - $\frac{H(m)}m=\log\frac1m+\frac{1-m}m\log\frac1{1-m}\ge\log\frac1m+1-m$, using $\log\frac1{1-m}\ge m$.
   - So $\frac Am\ge\log\frac1m-\log2$, and the ratio is $\le e(2m)^{1-c}$.

6. $|E|=x_\delta\ge e^{-(\delta+A)/m}>0$. $\square$

**Corollary 2.4 (size of the loss).**
- Fix $\delta=\delta_c:=2(\log2)/c$. Then $\log\frac1{|E|}\le(\delta_c+A)/m\le(\delta_c+1)/m$, since $A\le H(m)\le\log2$.
- Hence $m\le(\delta_c+1)/\log\frac1{|E|}$. As $m$ decreases to $0$, $|E|$ takes all small values continuously.
- So the infimum $F_c(s)$ of $|\{u\le-c\delta\}|$ over admissible data with $|E|=s$ satisfies
  $$F_c(s)\le e\Big(\frac{2(\delta_c+1)}{\log(1/s)}\Big)^{1-c}s^c\qquad(s\text{ small}).$$
- So the ideal bound fails by a factor that grows at least like a power of $\log(1/|E|)$. This is consistent with the authors' expected $|E|^{c+\epsilon}$, because $|E|^{\epsilon}\ll(\log\frac1{|E|})^{-(1-c)}$.
- A natural corrected question is whether $|\{u\le-c\delta\}|\ge\kappa(c)\,|E|^c(\log\frac e{|E|})^{-(1-c)}$. We have not tested it.

Mechanism. The maximum of $u$ on $[0,1]$ sits at $x^*=2m$, very close to the dominant atom, and $u\ge-\log2$ away from it. So the whole problem lives on the tiny interval $[0,x^*]$. The ideal bound in the rescaled problem gives only $|\{u\le-c\delta\}|\ge(x^*)^{1-c}|E|^c$.

The checker's two-atom examples could not see this, because there a second atom on $[0,1]$ of comparable mass competes. Placing the second mass off $[0,1]$ removes the competition. Placing it on $[\frac12,1]$ but *spread out* also works; see the robustness check below.

Numerics for Proposition 2.3. The levels are computed by bisection in $y=-\log x$ (Appendix A). The "asymptotic" column is $e^{-(1-c)(H(m)/m-\log2)}$.

| $c$, $\delta$ | $m$ | $\log_{10}\lvert E\rvert$ | ratio | proven bound $e(2m)^{1-c}$ | asymptotic |
|---|---|---|---|---|---|
| 1/2, 3.773 | 0.25 | −7.23 | 0.459356 | 1.922 | 0.459279 |
| 1/2, 3.773 | 0.1 | −17.49 | 0.278360 | 1.216 | 0.278360 |
| 1/2, 3.773 | 0.01 | −165.97 | 0.0859918 | 0.384 | 0.0859918 |
| 1/2, 3.773 | 0.001 | −1641.6 | 0.0271317 | 0.122 | 0.0271317 |
| 1/2, 3.773 | 0.0001 | −16388 | 0.00857785 | 0.0384 | 0.00857785 |
| 1/4, 6.545 | 0.0001 | −28429 | 0.000794452 | 0.00457 | 0.000794452 |
| 3/4, 2.848 | 0.0001 | −12375 | 0.0926167 | 0.323 | 0.0926167 |

Further checks:
- For $c=\frac12$ and $m=0.01$ the ratio is $0.085991818$ for every $\delta\in\{1.5,2,4,10,40\}$, identical to 8 digits.
  - The exact ratio is $e^{-(1-c)(H(m)/m-\log2)}\cdot\frac{(1-x_{c\delta}/2)^{-(1-m)/m}}{(1-x_\delta/2)^{-c(1-m)/m}}$, because $x_t=e^{-(t+H(m)-\log2)/m}(2-x_t)^{-(1-m)/m}$.
  - So $\delta$ enters only through factors that are $1-O(x_t/m)$, which are astronomically close to $1$ for small $m$.
  - This also explains the small gap between the "ratio" and "asymptotic" columns at $m=\frac14$.
- Along the family, ratio $\times(\log\frac1{|E|})^{1/2}\approx1.68,\,1.67,\,1.67$ for $m=10^{-2},10^{-3},10^{-4}$, in line with Corollary 2.4.
- Already $m=\frac14$ gives $0.459<0.488$.

Robustness: real-rooted polynomials with all zeros in $[0,1]$.
- Let $P(x)=x^2\prod_{j=1}^{n-2}(x-z_j)$, with $z_j$ the Chebyshev nodes of $[\frac12,1]$, and $u=\frac1n\log|P|-\frac1n\log\|P\|_{[0,1]}$. Here the mass at $0$ is $2/n$, and every other atom has mass $1/n$.
- All monotone branches were computed by bisection. For $c=\frac12$ and $\delta\in[15,30]$, the ratios are stable in $\delta$:
  - $n=10$: $0.2398$;
  - $n=20$: $0.1652$;
  - $n=40$: $0.1154$;
  - $n=80$: $0.0811$ (at $\delta=15$).
- Larger $\delta$ for $n\ge40$ underflows double precision and was discarded.
- For small $\delta$ ($c\delta\le3$) the many simple zeros dominate the numerator and the ratio is large. That regime is irrelevant to the infimum.
- So $\kappa(c)=0$ even if $\mu$ is required to be supported in $[0,1]$. This is numerical evidence for that restricted class; Proposition 2.3 itself is proved.

### (c) Novelty

- The checker found no later work on the problem (4 citing works of P026). We found none either.
- The checker's examples are elementary, and so is Proposition 2.3. Proposition 2.3 is new as far as we can tell, but it is a remark, not a theorem of research level.
- Its value is to correct the catalogue: the "corrected form" $\kappa(c)|E|^c$ recorded as STILL OPEN is false.

### (d) Verdict on O2: VALID WITH FIXES

The claims split as follows:
- **(i) VALID:** the literal ideal bound $|E|^c$ fails. Proposition 2.1 is correct, and so are the numbers $2^{c-1}$, $0.7071$, $0.518$ and $0.488$.
- **(ii) FALSE:** "fails by a constant factor … so only a bound $\kappa(c)|E|^c$ can hold". In the openness block this becomes "STILL OPEN for the corrected form $\ge\kappa(c)|E|^c$ with $\kappa(c)>0$". Proposition 2.3 refutes it.

Fixes:
- F2.1. In NOTE.md and in the openness block, replace "fails by a constant factor; only $\kappa(c)|E|^c$ can hold" by: "fails by an unbounded factor: for every $c\in(0,1)$, $\inf|\{u\le-c\delta\}|/|E|^c=0$ (Proposition 2.3 of `audit_hostile.md`); the loss is at least $\gtrsim(\log\frac1{|E|})^{1-c}$ along explicit two-atom families".
- F2.2. Change the status of P026-Q1's "corrected form" from STILL OPEN to *refuted*. The open questions are now the authors' $|E|^{c+\epsilon}$ form, or a logarithmic correction as in Corollary 2.4.
- F2.3. State explicitly that the problem is read with $u=U^\mu+\mathrm{const}$. With an arbitrary harmonic part, Proposition 2.0 makes it trivial.

---

## O4 — P089-Q1: the centered Lerner inequality at $p=n/(n-2)$

### (a) The question as posed

From the P089 poster (`data/pdf/P089.pdf`; the text below is from `pdftotext -raw`, fractions re-joined):
- Abstract: "Lerner's inequality in high dimensions can be formulated as follows: for every $p\in(1,\infty)$ and every $n\ge1$ there exists a constant $A(p,n)>1$ such that $\|Mf\|_{L^p(\mathbb R^n)}\ge A(n,p)\|f\|_{L^p(\mathbb R^n)}$ for any nonnegative $f\in L^p(\mathbb R^n)$".
- Remark 1: "Theorem 1 does not hold in general for the centered maximal function operator $M_0f$. Indeed, let $K$ be the unit ball. Take $f(x)=\min\{|x|^{2-n},1\}$ where $p>\frac n{n-2}$. Then $f\in L^p(\mathbb R^n)$ and, since $f$ is superharmonic, we have $M_0f=f$."
- Question: "Does Lerner's inequality hold for the centered maximal function operator when $n=1$? $n=2$? What about $1<p<\frac n{n-2}$ and $n\ge3$?"

Remarks on scope and definitions:
- $M_0$ is the supremum of averages over balls *centered* at $x$: in the poster's notation $kS=\{x\}$ for $k=0$.
- "Lerner's inequality fails" means $\inf\{\|M_0f\|_p/\|f\|_p:0\le f\in L^p,\ f\ne0\}=1$. The ratio is always $\ge1$, since $M_0f\ge f$ a.e. by Lebesgue differentiation.
- The endpoint $p=n/(n-2)$ is in neither Remark 1 (strict $p>$) nor the question (strict $p<$). O4 settles that gap; it does not answer the question as posed, whose middle range stays open. The catalogue entry already treats the endpoint as open ("no fixed points by Korry"). The claim concerns balls only, as stated in NOTE.md.

### (b) Full proof

**Proposition 4.1.** Let $n\ge3$, $p=\frac n{n-2}$, $\omega_n=|B_1|$, $u(x)=\min(|x|^{2-n},1)$ and $f_R=(u-R^{2-n})_+$ for $R>2$. Then
$$1\le\frac{\|M_0f_R\|_p}{\|f_R\|_p}\le1+\frac{K_n}{(\log(R/2))^{1/p}},$$
with $K_n$ depending only on $n$. In particular the centered Lerner inequality fails at $p=n/(n-2)$.

*Proof.*

1. $u$ is a fixed point.
   - $|x|^{2-n}$ is superharmonic on $\mathbb R^n$: it is harmonic off $0$, lower semicontinuous, and equal to $+\infty$ at $0$. The constant $1$ is harmonic.
   - A minimum of superharmonic functions is superharmonic. So $u$ has the solid super-mean-value property $\frac1{|B(x,r)|}\int_{B(x,r)}u\le u(x)$ for all $x$ and $r$.
   - Hence $M_0u\le u$. Since $u$ is continuous, $M_0u=u$.

2. $0\le f_R\le u$, and $f_R$ is bounded with support in $\overline{B_R}$, so $f_R\in L^p$. Moreover $M_0f_R\le M_0u=u$.

3. On $|x|<R$: $f_R(x)=u(x)-R^{2-n}$, so $M_0f_R\le f_R+R^{2-n}$.

4. On $|x|\ge R$: $f_R(x)=0$ and $M_0f_R(x)\le u(x)=|x|^{2-n}\le R^{2-n}$.

5. On $|x|\ge2R$:
   - A ball $B(x,r)$ meeting $\operatorname{supp}f_R$ has $r\ge|x|-R\ge|x|/2$.
   - $\|f_R\|_1\le\int_{B_R}|y|^{2-n}dy=\frac n2\omega_nR^2$.
   - Hence $M_0f_R(x)\le\frac{n\omega_nR^2/2}{\omega_n(|x|/2)^n}=n2^{n-1}R^2|x|^{-n}$.

6. Estimate of $D:=M_0f_R-f_R\ge0$. Recall $(n-2)p=n$ and $np-n=2p$.
   - $\int_{B_R}D^p\le R^{-n}\omega_nR^n=\omega_n$.
   - $\int_{B_{2R}\setminus B_R}D^p\le R^{-n}\omega_n(2R)^n=2^n\omega_n$.
   - $\int_{|x|\ge2R}D^p\le(n2^{n-1})^pR^{2p}\cdot n\omega_n\frac{(2R)^{n-np}}{np-n}=(n2^{n-1})^p\,n\omega_n\frac{2^{-2p}}{2p}$, which is independent of $R$.
   - So $\|D\|_p\le K_n'$.

7. Lower bound for $\|f_R\|_p$.
   - For $1\le|x|\le R/2$: $R^{2-n}\le2^{2-n}|x|^{2-n}$, so $f_R(x)\ge(1-2^{2-n})|x|^{2-n}$.
   - Hence $\|f_R\|_p^p\ge(1-2^{2-n})^pn\omega_n\int_1^{R/2}r^{-n}r^{n-1}dr=(1-2^{2-n})^pn\omega_n\log(R/2)$.

8. Conclusion: by Minkowski, $\|M_0f_R\|_p\le\|f_R\|_p+\|D\|_p$, which gives the stated bound. $\square$

The argument is exactly endpoint-sharp. For $p<n/(n-2)$, steps 6 and 7 are both of order $R^{n-(n-2)p}$, so this argument gives no information there. We did not investigate whether the ratio for this family still tends to $1$; the middle range stays open.

Numerics ($n=3$, $p=3$).
- $M_0f_R$ was computed exactly for the radial $f_R$, using sphere-cap areas: $|S_t\cap B(x,\rho)|=\pi t(\rho^2-(s-t)^2)/s$ for $|s-\rho|\le t\le s+\rho$, where $s=|x|$.
- The resulting polynomial integrals were written in the centred variable $\tau=t-s$.
- The supremum over $\rho$ was taken on a 400-point log grid, refined by bounded scalar minimization.
- The cap formula was validated against mpmath quadrature at 300 random $(s,\rho,R)$, with maximal relative error $4.6\cdot10^{-14}$.
- A first, uncentred floating-point version showed a spurious violation of step 3 ($+1.0\cdot10^{-4}$ at $s\approx1.02$, $\rho\approx10^{-4}$), caused by cancellation. mpmath showed it was spurious, and that version was discarded.

| $R$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^6$ | $10^8$ |
|---|---|---|---|---|---|---|
| $\max_{B_R}(M_0f_R-f_R-R^{-1})$ | $-8.1\cdot10^{-2}$ | $-8.1\cdot10^{-3}$ | $-8.1\cdot10^{-4}$ | $-8.1\cdot10^{-5}$ | $-8.1\cdot10^{-7}$ | $-8.1\cdot10^{-9}$ |
| $\max_{\lvert x\rvert>2R}M_0f_R/(12R^2\lvert x\rvert^{-3})$ | 0.041 | 0.042 | 0.042 | 0.042 | 0.042 | 0.042 |
| $\|f_R\|_3^3$ | 12.54 | 39.27 | 67.98 | 96.90 | 154.78 | 212.66 |
| $\|M_0f_R\|_3/\|f_R\|_3$ | 1.00182 | 1.00068 | 1.00039 | 1.00028 | 1.00017 | 1.00013 |

Reading the table:
- All three pointwise bounds of the proof hold with margin. On $R\le|x|\le2R$, $\max(M_0f_R-R^{-1})$ takes the same values as the first row.
- $\|f_R\|_3^3$ grows like $4\pi\log R$ (increments $\approx28.9=4\pi\ln10$ per decade).
- The ratio tends to $1$, roughly as $0.027/\|f_R\|_3^3\asymp1/\log R$. This is faster than the proven $(\log R)^{-1/3}$.

### (c) Novelty

- Korry (Collect. Math. 52 (2001) 289–294) shows that non-constant fixed points in $L^p$ exist iff $n\ge3$ and $p>n/(n-2)$.
- Paata Ivanisvili–Zbarsky (C. R. Math. 357 (2019), §1, read in the arXiv source of 1807.04399) and Zbarsky (J. Geom. Anal. 31 (2021), §1, read in the arXiv source of 1908.08487) both state "a lack of fixed points does not imply that [Lerner's inequality] holds". They leave the endpoint undecided.
- Martín–Soria (arXiv:math/0409017; journal version not checked) characterize rearrangement-invariant spaces with fixed points: $L^{\frac n{n-2},\infty}\cap L^\infty$ is minimal. This yields fixed points in weak-$L^{n/(n-2)}$ but says nothing about lower bounds in $L^{n/(n-2)}$.
- A web search on endpoint lower bounds found nothing more.
- Verdict on novelty: new as far as we can tell, and elementary (a truncation of Korry's fixed point).

### (d) Verdict on O4: VALID

Recommended, non-mathematical edits:
- F4.1. State that the endpoint lies outside the poster's question, which is the strict range $1<p<n/(n-2)$. The claim complements Remark 1 and the question; the question stays open in the middle range $p_1(n)\le p<n/(n-2)$, as the A2 file already says.
- F4.2. Optionally record the explicit constants of steps 5–7 and the rate $1+O((\log R)^{-1/p})$; numerically the rate is $1+O(1/\log R)$.

---

## O5 — W001-Q3: almost periodicity at the centre

### (a) The question as posed

From `catalog/papers/W001.md` (verbatim from the archived page):

> Suppose that the functions $f_k$ are analytic in the unit disk and continuous up to the boundary. Suppose also that, for each $z$ on the unit circumference, the sequence $f_k(z)$ is almost periodic. Does it follow that the sequence $f_k(0)$ is almost periodic?

Three things are unspecified: (i) the index set, $\mathbb N$ or $\mathbb Z$; (ii) uniform boundedness of the $f_k$; (iii) the notion of almost periodicity. The standard meaning of (iii) is Bohr's: uniform limits of trigonometric polynomials, or equivalently relatively compact translates in $\ell^\infty$. The claim is that the answer is negative for both index sets when no uniform bound is assumed.

### (b) Full proof

**5.1. One-sided index.**
- Take $f_k(z)=z^k$, $k\ge0$. For $|z|=1$, $(z^k)_{k\ge0}$ is the restriction of the trigonometric polynomial $k\mapsto e^{ik\theta}$, hence almost periodic.
- But $f_k(0)=\delta_{k0}$ is not almost periodic on $\mathbb N$. For $\varepsilon<1$, an $\varepsilon$-almost period $\tau\ge1$ would give $|a_\tau-a_0|=1<\varepsilon$, a contradiction. The $\varepsilon$-almost periods are relatively dense, so such $\tau$ exist. $\square$

**5.2. Two-sided index, no uniform bound.**

Construction.
- Fix pairwise disjoint closed arcs $J_m\subset\mathbb T$, $m\ge1$, of positive length.
- Choose $h_m\in C^\infty(\mathbb T)$ real with $h_m=-m$ off $J_m$ and $\int_{\mathbb T}h_m\,dm=0$, e.g. $h_m=-m+m\psi_m/\!\int\psi_m$ with $0\le\psi_m\in C_c^\infty(\operatorname{int}J_m)$, $\psi_m\not\equiv0$.
- Let $\tilde h_m$ be the conjugate function normalized by $\tilde h_m(0)=0$. Since $h_m\in C^\infty$, so is $\tilde h_m$, and the Herglotz integral $F_m$ of $h_m$ is analytic in $\mathbb D$ and $C^\infty$ on $\overline{\mathbb D}$.
- Put $\varphi_m=e^{F_m}\in A(\mathbb D)$. Then:
  - $|\varphi_m|=e^{h_m}=e^{-m}$ on $\mathbb T\setminus J_m$;
  - $\varphi_m(0)=e^{F_m(0)}=e^{\int h_m}=1$;
  - $\sup_m\|\varphi_m\|_\infty=\infty$, because $h_m$ must be large on the short arc $J_m$.
- Let $f_0=0$ and $f_k=\varphi_{\nu_2(k)+1}$ for $k\ne0$, where $\nu_2$ is the 2-adic valuation. Every $f_k$ is in $A(\mathbb D)$.

Proof of the two properties.
- For every $k\in\mathbb Z$, including $k=0$ (where every indicator vanishes because $2^{m-1}\not\equiv0\bmod 2^m$):
  $$f_k(z)=\sum_{m\ge1}\varphi_m(z)\,\mathbf 1[k\equiv2^{m-1}\ (\mathrm{mod}\ 2^m)] .$$
- Fix $z\in\mathbb T$. It lies in at most one arc $J_{m_0}$, so $\sum_m|\varphi_m(z)|\le|\varphi_{m_0}(z)|+\sum_m e^{-m}<\infty$.
- Thus $(f_k(z))_k$ is the uniform-in-$k$ limit of the $2^M$-periodic partial sums. It is limit-periodic, hence Bohr almost periodic.
- On the other hand $f_k(0)=1-\delta_{k0}$. If it were almost periodic, so would be $\delta_{k0}=1-f_k(0)$. But an $\varepsilon$-almost period $\tau\ne0$ with $\varepsilon<1$ gives $|\delta_{\tau0}-\delta_{00}|=1$. $\square$

Numerical sanity check (FFT with $2^{18}$ points). The setup uses four disjoint arcs of length $\approx1.47$ and smooth flat-top bumps, which keeps $\max|\varphi_m|$ moderate.
- The FFT mean, which equals $\varphi_m(0)$, is $1.0000000000$ for $m=1,2,3$ and $1.0000000002$ for $m=4$, where $\max|\varphi_4|=3.9\cdot10^7$.
- Off $J_m$, $\big||\varphi_m|-e^{-m}\big|\le1.1\cdot10^{-16}$.
- For the variant 5.3 the means are $2.0000000000$, $4.0000000000$ and $8.0000001$ for $m=1,2,3$.
- For short arcs, as in a first attempt with arcs $\subset[2\pi2^{-m},3\pi2^{-m}]$ and peaked bumps, $|\varphi_m|$ reaches $10^{17}$ or more on $J_m$ and the discrete mean is pure rounding noise. The analytic statement is unaffected.

**5.3. Variant robust under mean notions (recommended addition).**
- Under Besicovitch or Weyl almost periodicity, which are mean notions, $1-\delta_{k0}$ and $\delta_{k0}$ *are* almost periodic: they differ from constants on a set of density $0$. So 5.1 and 5.2 use Bohr's definition in an essential way.
- A variant kills all standard notions. Take $\int h_m=m\log2$ instead of $0$, so that $\varphi_m(0)=2^m$, still with $|\varphi_m|=e^{-m}$ off $J_m$.
- The boundary sequences are unchanged in nature: limit-periodic, hence almost periodic in every sense.
- But $f_k(0)=2^{\nu_2(k)+1}$ for $k\ne0$ is unbounded, so not Bohr almost periodic. Its upper mean $\limsup_K(2K+1)^{-1}\sum_{|k|\le K}|f_k(0)|\asymp\log_2K\to\infty$ is infinite, so it is not in $B^1$ and not Besicovitch or Weyl almost periodic.

**5.4. Check of the checker's partial reduction for the bounded version** (assume $|f_k|\le C$ on $\overline{\mathbb D}$, $k\in\mathbb Z$).
- The averages $A^\lambda_K=(2K+1)^{-1}\sum_{|k|\le K}e^{-ik\lambda}f_k\in A(\mathbb D)$ are bounded by $C$ and converge on $\mathbb T$ to the Bohr coefficients $a_\lambda(z)$.
  - By dominated convergence in the Poisson integral, they converge on $\mathbb D$ to $F_\lambda=P[a_\lambda]$.
  - By Vitali, $F_\lambda\in H^\infty$; by Fatou, its boundary values are $a_\lambda$ a.e.
  - In particular the Bohr means of $(f_k(0))_k$ exist for every $\lambda$.
- Parseval gives $\sum_\lambda|a_\lambda(z)|^2\le C^2$ pointwise, and a nonzero $H^\infty$ function is nonzero a.e. Integrating over finite subfamilies shows that $\Lambda_0=\{\lambda:a_\lambda\not\equiv0\}$ is countable.
- If the boundary spectra lie in $\Lambda_0$ for a.e. $z$, then $z\mapsto(f_k(z))_k$ takes values in the separable space $AP_{\Lambda_0}(\mathbb Z)$.
  - It is Borel measurable there: the coordinates are continuous in $z$ and form a countable norming family, so $z\mapsto\|F(z)-x\|_\infty$ is measurable for every $x$. In a separable space this gives strong measurability (Pettis).
  - Its Bochner integral over $\mathbb T$ has coordinates $\int_{\mathbb T}f_k\,dm=f_k(0)$ and lies in the closed subspace $AP_{\Lambda_0}$.
- The reduction is correct. As the checker says, a bounded counterexample needs $z$-dependent frequencies, each frequency outside $\Lambda_0$ occurring only on a null set.

### (c) Novelty

The problem appears only on Nazarov's web page; the checker's searches and ours found no literature. Both constructions are elementary observations about an underspecified statement. They do not touch the natural bounded two-sided version, which remains open.

### (d) Verdict on O5: VALID

Recommended edits:
- F5.1. Say "Bohr almost periodic" explicitly, and add the variant 5.3 so that the negative answer holds for every standard notion.
- F5.2. Keep the catalogue status as is: "literal version false; bounded two-sided version open".

---

## Summary of required changes (for the coordinator)

1. **O2 (substantive).** The "corrected form" $|\{u\le-c\delta\}|\ge\kappa(c)|E|^c$, recorded as STILL OPEN in `E1_uncertainty.md` and implied in NOTE.md, is **false** for every $c\in(0,1)$.
   - Proof: Proposition 2.3, the family $m\delta_0+(1-m)\delta_2$, giving ratio $\le e(2m)^{1-c}$.
   - Numerically the conclusion persists for real-rooted polynomials with all zeros in $[0,1]$.
   - The remaining open forms are $|E|^{c+\epsilon}$-type bounds, or $|E|^c$ with a logarithmic correction (Corollary 2.4).
2. **O1.** Valid. Minor fixes F1.1–F1.3. Relabel per F1.4: literal question negative (folklore-level); the meaningful version is P087-Q1, unaffected.
3. **O4.** Valid. It complements the poster's question rather than answering it (F4.1).
4. **O5.** Valid for Bohr almost periodicity. Add the robust variant (F5.1).

Per `ROLES.md`, none of these counts as proved until a blind reconstruction also rates it VALID. Proposition 2.3 in particular needs a blind reconstruction before the catalogue status of P026-Q1 is changed.

---

## Appendix A — O2 script (mpmath; reproduces the table for Proposition 2.3)

```python
import mpmath as mp
mp.mp.dps = 60
YMAX = mp.mpf(10)**7
def H(m): return -m*mp.log(m)-(1-m)*mp.log(1-m)
def solve_branch(F, t, smax):
    # |{u <= -t}| on a monotone branch; F(s) = u at distance s from the singular point, increasing in s
    if F(smax) <= -t: return smax
    lo, hi = -mp.log(smax), YMAX               # bisection in y = -log s
    for _ in range(600):
        mid = (lo+hi)/2
        if F(mp.e**(-mid)) > -t: lo = mid
        else: hi = mid
    return mp.e**(-(lo+hi)/2)
def ratio(m, c, d):
    F = lambda s: m*mp.log(s)+(1-m)*mp.log(2-s)+H(m)-mp.log(2)   # mass m at 0, 1-m at 2
    assert abs(F(2*m)) < mp.mpf(10)**(-40)                       # max_[0,1] u = 0 at x* = 2m
    assert c*d > mp.log(2)                                       # then {u<=-t} = [0, x_t]
    A, E = solve_branch(F, c*d, 2*m), solve_branch(F, d, 2*m)
    return A/E**c, E
for m in ['0.25', '0.1', '0.01', '0.001', '0.0001']:
    m = mp.mpf(m); c = mp.mpf(1)/2; d = 2*mp.log(2)/c + 1
    r, E = ratio(m, c, d)
    print(m, mp.nstr(mp.log10(E), 8), mp.nstr(r, 8), mp.nstr(mp.e*(2*m)**(1-c), 6))
```

## Appendix B — formulas used for the O4 numerics ($n=3$)

For $|x|=s$ and $f(t)=1-R^{-1}$ ($t\le1$), $f(t)=t^{-1}-R^{-1}$ ($1\le t\le R$), $f(t)=0$ ($t\ge R$):
$$\int_{B(x,\rho)}f=\int_0^{(\rho-s)_+}4\pi t^2f(t)\,dt+\frac\pi s\int_{|s-\rho|}^{s+\rho}t\,(\rho^2-(s-t)^2)f(t)\,dt .$$
In the second integral we substitute $t=s+\tau$, with $\tau\in[|s-\rho|-s,\rho]$, and integrate the polynomials $(s+\tau)(\rho^2-\tau^2)$ and $\rho^2-\tau^2$ exactly on each piece of $f$. Then $M_0f_R(s)=\sup_\rho\frac{3}{4\pi\rho^3}\int_{B(x,\rho)}f$ and $\|g\|_3^3=4\pi\int g(s)^3s^2\,ds$, computed by the trapezoid rule on a log grid, with the tail bounded by step 5.
