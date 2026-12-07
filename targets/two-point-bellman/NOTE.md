# Target two-point-bellman — is the two-point Bellman condition necessary on the Hamming cube? (N209 = P120-Q4)

Status (catalogue): STILL OPEN (`catalog/openness/G_prob_comb.md`, block P120-Q4). Attack launched 2026-12-07.
Constructor A (unaudited): Q answered NEGATIVELY (TP1, TP2, and TP8, the last tight at constants, for the source's $L^1$ example);
Q-right answered (TP3). Hostile audit and blind reconstruction pending.
Claim tags: [proved] (pointer to written proof), [conditional on X], [numerical] (evidence only), [failed], [to prove].

## 1. Source (verbatim)
P. Ivanisvili, F. Nazarov, A. Volberg, *Square functions and the Hamming cube: duality*, Discrete Analysis 2018, Paper No. 1;
arXiv:1706.01930 (TeX: `data/src/P120/ivanisvili2017.tex`, lines 505–516). Section 3.1 "Going from U to M: from Square function
to the Hamming cube", p. 8, after the dyadic discussion (24)–(27):

> The gradient estimates on the Hamming cube are more subtle. Take any real valued $\widetilde{O}(x,y)$ and suppose that we want to
> estimate $\mathbb{E} \widetilde{O}(f, |\nabla f|)$ from above in terms of $\mathbb{E} f$ for any $f : \{-1,1\}^{n} \to \mathbb{R}$
> and for all $n \geq 1$. If one finds $M(x,y)$ such that
> (28) $M(x,y)\geq \widetilde{O}(x,y)$,
> (29) $2 M(x,y) \geq M(x+a, \sqrt{a^{2}+(y+b)^{2}})+M(x-a, \sqrt{a^{2}+(y-b)^{2}})$,
> then [footnote 1] one can obtain the estimate (see [IV])
> (30) $\mathbb{E} \widetilde{O}(f, |\nabla f|)\leq \mathbb{E} M(f, |\nabla f|) \leq M(\mathbb{E} f, 0)$.
> Thus finding such $M$ is sufficient to obtain the estimate but it is unclear whether conditions (28) and (29) are
> **necessary** to obtain the bound $\mathbb{E} \widetilde{O}(f, |\nabla f|)\leq M(\mathbb{E} f, 0)$. In other words we do not know
> what is the corresponding extremal problem for $M$, i.e., what is the right Bellman function $M$. The reason lies in the fact
> that there is an essential difference between the Hamming cube and the dyadic intervals, i.e., test functions do not
> concatenate in a good way on $\{-1,1\}^{n}$ as it happens for dyadic martingales.

Footnote 1: "We do also need to assume that $y\mapsto M(x,y)$ is decreasing in $y$ for each fixed $x$ to ensure Corollary 2.3. But if
$M$ is $C^1$ smooth then $M_y\le0$ is guaranteed by (29). [...]"
Same section, a few lines later (TeX line 565): "one may try to use $U(p,q):=M(p,q)$ with $O(p,q):=\widetilde O(p,q)$ because (29)
clearly implies (25). It will definitely give some estimate for the square function but not the sharp one."

## 2. Notation and precise statement
- Cube: $\{-1,1\}^n$, $\mathbb E$ uniform, $\partial_jf(x)=\frac12(f(x)-f(S_jx))$, $|\nabla f|^2=\sum_j(\partial_jf)^2$; Fourier:
  $\mathbb E|\nabla f|^2=\sum_S|S|\hat f(S)^2$.
- Dyadic: $g$ a finite dyadic martingale on $[0,1]$ (step function on dyadic intervals of some fixed rank), $g_k$ its
  conditional expectations, $S(g)^2=\sum_{k\ge0}(g_{k+1}-g_k)^2$, $\int S(g)^2=\int g^2-(\int g)^2$.
  Dyadic main inequality (25): $2U(p,q)\ge U(p+a,\sqrt{a^2+q^2})+U(p-a,\sqrt{a^2+q^2})$. Note: (29) with $b=0$ is exactly (25).
- Two-point supersolution: $M:\mathbb R\times[0,\infty)\to\mathbb R$ satisfying (29) for all $x,a,b\in\mathbb R$, $y\ge0$.
- **Q (chosen interpretation, = N209 restatement).** Let $\widetilde O:\mathbb R\times[0,\infty)\to\mathbb R$ be continuous and
  $F:\mathbb R\to\mathbb R$, and suppose $\mathbb E\,\widetilde O(f,|\nabla f|)\le F(\mathbb Ef)$ for all $n\ge1$ and all
  $f:\{-1,1\}^n\to\mathbb R$. Must there exist a two-point supersolution $M\ge\widetilde O$ with $M(\cdot,0)\le F$?
  Remarks fixing the reading: (i) $M$ real-valued; under $M(\cdot,0)\le F<\infty$ this is automatic, since (29) with $a=0,y=0$ gives
  $M(x,|b|)\le M(x,0)$. (ii) The footnote's monotonicity in $y$ is automatic for real-valued $M\ge\widetilde O$ (see TP0), so it
  is not an extra requirement. (iii) No regularity (continuity, $C^1$) of $M$ is required; a negative answer is strongest
  when it excludes all real-valued $M$.
- **Q-right ("the right Bellman function").** Identify the extremal problem whose value function is the least $M\ge\widetilde O$
  satisfying (29).
- Variant Q-J (range restriction, as in the source's Theorem 3.1): $f:\{-1,1\}^n\to J$, $J$ an interval.

## 3. Known results (verified in the source)
- Sufficiency: (28)+(29)+[$M$ non-increasing in $y$] $\Rightarrow$ (30) (source Corollary 2.3 = vector form of (29), then
  induction $\mathbb E_{x_j}M(f,|\nabla f|)\le M(\mathbb E_{x_j}f,|\nabla\mathbb E_{x_j}f|)$; [IV] = Ivanisvili–Volberg,
  Rev. Mat. Iberoam. 36 (2020), arXiv:1608.04021).
- Dyadic necessity: $\int_0^1O(g,S(g))\le F(\int g)$ for all $g$ iff there is $U\ge O$ with (25) and $U(\cdot,0)\le F$; the
  least such $U$ is (27) $U(p,q)=\sup\{\int O(g,\sqrt{S(g)^2+q^2}):\int g=p\}$ (Bellman principle via concatenation).
- (29) implies (25) (source, TeX line 565). Duality Theorem 3.1: $M=\min_{q\le0}\sup_p(px+qy+U(p,|q|))$ turns (25) into (29).
- Applications of sufficiency: source Theorem 1.1 ($s_{p'}$), the 3/2-Poincaré inequality; Bobkov's inequality is also of this type.
- No later paper addresses necessity (openness block P120-Q4).

## 4. Case split
- (A) Negative answer via the dyadic obstruction: any $M$ as in Q satisfies (25), hence certifies the dyadic inequality
  $\int\widetilde O(g,S(g))\le F(\int g)$. So Q fails as soon as a valid cube inequality has a false dyadic analogue. Mechanism
  for the cube side: $\mathbb E|\nabla f|^2-\mathrm{Var}f=\sum_S(|S|-1)_+\hat f(S)^2$ and the degree-$\le1$ part has a symmetric law.
- (A') Negative answer via the relaxed (non-dyadic) obstruction: the least supersolution is a sup over relaxed pairs (TP3). These
  include "split" moves ($a=0$, $b=y$), which cost nothing for obstacles linear in $y$. So Q can fail even when the dyadic inequality
  holds (TP8, the $L^1$-Poincaré obstacle).
- (B) Q-right: characterize the least two-point supersolution as the value of a relaxed cube problem.
- (C) Consequences for natural inequalities (e.g. $L^1$-Poincaré, P120-Q1): limits of what the two-point method can prove.
- (D) Positive results for restricted classes of $\widetilde O$ (e.g. when the dyadic and cube values coincide) — open.

## 5. Forbidden / false routes
- The natural candidate $V(x,y)=\sup\{\mathbb E\widetilde O(f,\sqrt{|\nabla f|^2+y^2}):\mathbb Ef=x\}$ does not satisfy (29) in general
  (it would contradict TP1/TP2); concatenation $f(x',x_{n+1})=f_{x_{n+1}}(x')$ produces the non-constant cross term
  $\frac14(f_+-f_-)^2$ in $|\nabla f|^2$.
- Any proof of necessity must fail for $\widetilde O=\frac54x_+^2-y^2$ (TP1), and for $|x|-\frac\pi2y$ with $F=|x|$ (TP8), where the
  bound is tight at constants and the dyadic analogue holds.
- Proving the $L^1$-Poincaré inequality (P120-Q1, any constant) through (28)–(29) with obstacle $|x|-y/c$ is impossible (TP8).
- Numerics are evidence only.

## 6. Claims ledger (constructor A; proofs in `constructor_A.md`; audit pending for all)
- TP0 [proved, ca §2 Lemma 1] Any $M\ge\widetilde O$ ($\widetilde O$ continuous) with (29), values in $(-\infty,\infty]$: on each
  vertical line $M$ is $\equiv+\infty$ or real, concave and non-increasing in $y$ (Bernstein–Doetsch); vector form of (29);
  (25) holds, hence $\int\widetilde O(g,S(g))\le M(\int g,0)$ for finite dyadic $g$.
- TP1 [proved, ca §5 Thm A] **Q has a negative answer, with no finite supersolution at all:** for $\widetilde O(x,y)=\frac54x_+^2-y^2$,
  $\mathbb E[\frac54f_+^2-|\nabla f|^2]\le3(\mathbb Ef)_+^2+\frac12(\mathbb Ef)_-^2$ for all $n,f$ (Fourier + symmetry, Lemma 3),
  but no real-valued $M\ge\widetilde O$ satisfies (29) (not even (25)); the dyadic supremum is $+\infty$.
- TP2 [proved, ca §6 Thm B] Sharp-value version: $\widetilde O_K(x,y)=x^2-y^2-K\,\mathrm{dist}(x,\{0,1\})$, $K\ge1$: the sharp cube
  bound at $\mathbb Ef=\frac14$ is $0$ (attained by a codimension-2 subcube indicator), while every two-point supersolution has
  $M(\frac14,0)\ge\frac1{16}$.
- TP3 [proved, ca §7 Thm C] Q-right: the least two-point supersolution is $\mathbf M(x,y)=\sup\mathbb E\widetilde O(f,|G|)$ over
  relaxed pairs ($\mathbb Ef=x$, $G=(G_0,\dots,G_n)$, $\mathbb EG_0=y$, $\mathbb E[G_j|\mathcal F_j]=\mathbb E[\partial_jf|\mathcal F_j]$,
  $\mathcal F_j=\sigma(x_1..x_j)$). (28)–(29) with $M(\cdot,0)\le F$ $\iff$ the relaxed inequality; cube ($G=\nabla f$) and dyadic
  ($G_j=d_jf$) are the two extreme members.
- TP4 [proved, computer-assisted (50-digit interval arithmetic, `code_A/l1_certificate.py`), ca §8(3a)] Two-point (even dyadic)
  certificates of $c\,(\mathbb E|f|-|\mathbb Ef|)\le\mathbb E|\nabla f|$ need $c<0.78393<\sqrt{2/\pi}\approx0.79788$. The witness is an explicit
  finite dyadic martingale with $\int|g|/\int S(g)=1.27563\ldots$, using steps proportional to the current square function.
  So the two-point method cannot reach the conjectured sharp constant of P120-Q1.
  [conditional on Davis' constant being approached by dyadic martingales, ca §8(3b)] the barrier is $c\le1/s_1\approx0.7652$.
- TP5 [numerical, `code_A/cube_checks.out`] $n\le6$: one-sided Poincaré ratio $\min\mathbb E|\nabla f|^2/\mathbb Ef_+^2$ (mean 0)
  $=1.6$ ($\ge4/3$ as proved); TP1 bound never violated ($n=3$, 150 optimised trials); TP2 sup at mean $\frac14$ is $0$ for $n=2,3,4$.
- TP6 [proved, ca §8(2)] (P120-Q3) a rank-3 balanced $\pm1$ dyadic $g_\star$ has $\int S(g_\star)=\cos15^\circ\approx0.9659$, so no
  two-point supersolution with obstacle $M(\pm1,y)\ge-y$ can prove $\sigma(1)>\cos15^\circ$ (in particular not $\sigma(1)=1$).
- TP7 [proved, ca §6 Rem. 2] two-point supersolutions cannot certify Harper's edge-isoperimetric bound at $\mu=\frac14$.
- TP8 [proved, ca §9 Thm D; the cube half is cited (Ben-Efraim–Lust-Piquard)] **Q-tight also has a negative answer, for the source's own
  $L^1$ example.** For every $\Lambda>0$ there is no real-valued $M\ge|x|-\Lambda y$ satisfying (29). The proof is an explicit finite tree
  made of dyadic moves ($b=0$) and splits ($a=0$, $b=y$), worth $\frac{3m+1}4-\Lambda\sqrt m>0$, followed by scaling.
  For $\Lambda=\frac\pi2$ the cube bound $\mathbb E[|f|-\frac\pi2|\nabla f|]\le|\mathbb Ef|$ holds and is attained by constants.
  Corollary: no obstacle $\ge\kappa|x|-\Lambda y-C$ ($\kappa>0$) admits a two-point supersolution. The dyadic condition (25) alone
  does have solutions for this obstacle once $\Lambda\ge C_D$ (Davis), numerically $C_D\approx1.303$. So it is the extra freedom $b\ne0$
  that is fatal.
- Q-tight background: for $\widetilde O=\phi(x)-y^2$ with $F=\widetilde O(\cdot,0)$ the answer is positive, since $n=1$ forces
  $\phi-t^2$ to be concave and then (29) holds for $\phi(x)-y^2$. TP4 is now only a statement about (25).
