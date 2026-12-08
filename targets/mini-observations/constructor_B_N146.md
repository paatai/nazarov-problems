# Constructor B (second pass) — N146: the $|E|^{c+\varepsilon}$ bound of Borichev–Nazarov–Sodin

Role: constructor B, second pass on N146 (`mini-observations`, catalogue block P026-Q1). Inputs read: `targets/ROLES.md`;
`targets/SECOND_PASS_CANDIDATES.md` §1; `paper/mini-observations/main.tex`, section "Sublevel sets of logarithmic potentials"
(Proposition prop:sym, Theorem thm:bns, Corollary cor:log, Remark rem:poly, Scope and novelty); `catalog/openness/E1_uncertainty.md`,
block P026-Q1; `targets/mini-observations/AUDIT.md`, `NOTE.md`.
Source: **[BNS]** A. Borichev, F. Nazarov, M. Sodin, *Lower bounds for quasianalytic functions, II. The Bernstein quasianalytic
functions*, Math. Scand. 95 (2004), 44–58; arXiv:math/0301217v2. Both versions were read (downloads in /tmp only); the statements used
below are identical in the two versions. Scratch code and outputs: `code_B_N146/`.

Tags (as in `ROLES.md`): **[proved]** = complete proof written in this file (pending the hostile audit and blind reconstruction
required by `ROLES.md`); **[numerical]** = evidence only, never proof; **[conditional on X]** and **[failed]** do not occur. Items that
are not claimed are labelled **[heuristic]** (an argument sketch, not a proof), **[open]** (a question), or **[checked]** (a literature
or source check).

## 0. Results at a glance

| # | Statement | Tag |
|---|---|---|
| T1 | **The BNS question in the form recorded as open is answered affirmatively.** For all $c\in(0,1)$, $\varepsilon\in(0,1-c)$, $\delta_0>0$ there is $s_0(c,\varepsilon,\delta_0)>0$ such that $\delta\ge\delta_0$ and $0<\lvert E\rvert\le s_0$ imply $\lvert\{u\le-c\delta\}\rvert\ge\lvert E\rvert^{c+\varepsilon}$ (§5). | [proved] |
| L3.3–3.5 | BNS spreading lemma and comparison lemma, re-proved self-contained; **the smallness threshold depends only on $(c,q,\delta_0)$, resp. $(t,\gamma,\delta_0)$, not on the degree** (§3). | [proved] |
| C5.2 | Same conclusion for every measurable $E\subset\{u\le-\delta\}$ with $0<\lvert E\rvert\le s_0^{1/(c+\varepsilon)}$. | [proved] |
| T2 | **The dependence of $s_0$ on $\delta_0$ is necessary**: for every $c\in(0,1)$ and $s\in(0,\frac12]$ there are admissible $(u,\delta)$ (probability Riesz measure) with $s\le\lvert E\rvert\le2s$ and $\lvert\{u\le-c\delta\}\rvert\le2\lvert E\rvert$; so no bound $\lvert E\rvert^{p}$ with $p<1$ holds uniformly in $\delta>0$ (§6). | [proved] |
| T3 | **The "sharp log-corrected form" $\kappa(c)\lvert E\rvert^c(\log(e/\lvert E\rvert))^{c-1}$ is false.** For every $c\in(0,1)$ and $\delta>0$ an explicit endpoint ("balayage") family has $\lvert E\rvert\to0$ and $\lvert\{u\le-c\delta\}\rvert\le1200\,(\delta/\log(1/\lvert E\rvert))^{2(1-c)}\lvert E\rvert^c$ (§7). | [proved] |
| N7 | For the family of T3, ratio $\times(\log(1/\lvert E\rvert))^{2(1-c)}\to(2\delta/e)^{2(1-c)}$; closed form = quadrature of $U^\mu+C$ to $10^{-60}$ (§9). | [numerical] |
| Q8 | Plausible sharp form: $\lvert\{u\le-c\delta\}\rvert\ge\kappa(c,\delta_0)\lvert E\rvert^c(\log(e/\lvert E\rvert))^{-2(1-c)}$; supported by a mean-value heuristic (§8). | [open] / [heuristic] |

So for fixed $c$ and $\delta\ge\delta_0$, the worst case of $\lvert\{u\le-c\delta\}\rvert$ is $\lvert E\rvert^{c+o(1)}$ as $\lvert E\rvert\to0$: the lower
bound is T1, and the upper bound is T3 (or Theorem thm:bns of the paper). For each fixed $\delta$, T3 shows the worst-case loss against
$\lvert E\rvert^c$ is at least $(\log(1/\lvert E\rvert))^{2(1-c)}/(1200\,\delta^{2(1-c)})$.

## 1. Step 0: openness re-check (2026-12-08)

Looked for anything newer than 2026-12-06:
- OpenAlex `filter=cites:W1784963091` (BNS): 4 citing works, the same 4 as on 2026-12-06 (2011 Remez-type inequality for discrete sets;
  2013 identity principles for Bernstein quasianalytic functions; 2018 $L^p$-Carleman classes; 2022 zero sets of multivariate
  polynomials). None concerns sublevel sets of potentials.
- arXiv API, sorted by date: `abs:"logarithmic potential" AND abs:sublevel` (0 hits); `abs:"comparison lemma" AND abs:polynomial`
  (only BNS is relevant); `abs:"spreading lemma"` (only BNS is relevant); `abs:"logarithmic potentials" AND abs:Remez` (0);
  `abs:"Bernstein quasianalytic"` (0); `abs:subharmonic AND abs:"sublevel set" AND abs:interval` (0).
- Two web searches (BNS + "sublevel sets logarithmic potential"; "spreading lemma" + logarithmic potential + Remez). They return
  only BNS and unrelated pluripotential papers on volumes of sublevel sets (Zeriahi 2001, 2004), which do not address this question.

Verdict: **still open as far as we can tell** before this file; nothing to record as solved.

## 2. The question and its normalisation

**Source** ([BNS, §6.2 "Potential theory approach"], Math. Scand. p. 57; arXiv v2 §6.2). "Let $u$ be a subharmonic function in
$\mathbb C$ with compactly supported Riesz measure $\mu$, $\mu(\mathbb C)\le1$, and let $u|_{[0,1]}\le0$. Let $E\subset[0,1]$ be a
subset of positive measure such that $u|_E\le-\delta$. *Problem.* Given $c$, $0<c<1$, estimate from below the length of the set
$\{x\in[0,1]:u(x)\le-c\delta\}$." They add that their comparison lemma combined with a suitable atomisation of $\mu$ "probably"
yields an "asymptotic" lower bound $\lvert E\rvert^{c+\epsilon}$.

**Normalisation fixed here** (the same as in the paper, §"Conventions"):
- Riesz measure $\mu=(2\pi)^{-1}\Delta u$, so $\log\lvert z-a\rvert$ has Riesz measure $\delta_a$.
- $U^\mu(z):=\int\log\lvert z-\zeta\rvert\,d\mu(\zeta)\in[-\infty,\infty)$ (subharmonic sign convention; no factor $2\pi$).
- $u=U^\mu+C$ with $\mu\ge0$ a compactly supported Borel measure, $\mu(\mathbb C)\le1$, $C\in\mathbb R$. (If an arbitrary
  harmonic summand were allowed, only $\lvert\{u\le-c\delta\}\rvert\gtrsim\lvert E\rvert$ survives; see the paper's Conventions and T2 below.)
- $u\le0$ on $[0,1]$, $\delta>0$, and $E=\{x\in[0,1]:u(x)\le-\delta\}$ (the largest admissible $E$). $\lvert A\rvert$ is Lebesgue
  measure on $\mathbb R$, and $\lvert\{u\le-t\}\rvert$ means the length of $\{x\in[0,1]:u(x)\le-t\}$.
- BNS work on $[-1,1]$: for $P\in\mathcal P_n$ (polynomials of degree $\le n$) they set
  $\mathcal E_P(\delta)=\{x\in[-1,1]:\lvert P(x)\rvert\le e^{-\delta n}\lVert P\rVert_{[-1,1]}\}$ (§3, p. 50). With
  $Q(y)=P(\frac{1+y}2)$, $\mathcal E_Q(\delta)$ is the affine image of $\{x\in[0,1]:\frac1n\log(\lvert P(x)\rvert/\lVert P\rVert_{[0,1]})\le-\delta\}$,
  so its length is twice the length of that set. Here $\frac1n\log\lvert P\rvert=U^{\mu_P}$ with $\mu_P=\frac1n\sum_{P(\zeta)=0}\delta_\zeta$
  (with multiplicity), of mass $\deg P/n\le1$.

**Theorem 1 (T1).** Let $c\in(0,1)$, $\varepsilon\in(0,1-c)$ and $\delta_0>0$. There is $s_0=s_0(c,\varepsilon,\delta_0)\in(0,1)$ such
that for every $u=U^\mu+C$ as above with $u\le0$ on $[0,1]$, and every $\delta\ge\delta_0$ for which $E=\{x\in[0,1]:u(x)\le-\delta\}$
satisfies $0<\lvert E\rvert\le s_0$,
$$\lvert\{x\in[0,1]:u(x)\le-c\delta\}\rvert\ \ge\ \lvert E\rvert^{c+\varepsilon}.$$
One may take $s_0=\min\{\kappa_1/6,\,2^{-3/\varepsilon}\}$ with $\kappa_1=\kappa_1(c+\frac\varepsilon3,\frac\varepsilon3,\frac{(1-c)\delta_0}2)$
from Lemma 3.5.

The proof follows the route suggested in BNS and in `SECOND_PASS_CANDIDATES.md`: reduction to $\max_{[0,1]}u=0$ (§5, step 1);
atomisation of $\mu$ into equal masses $1/n$ (Lemma 4.3); the comparison lemma for polynomials with a degree-free threshold
(Lemma 3.5); passage to the limit by $L^1([0,1])$ convergence of the potentials and the principle of descent (Lemmas 4.4, 4.5).

## 3. Polynomial input: the BNS spreading and comparison lemmas, with degree-free constants

Notation: $\mathcal P_n$ = polynomials of degree $\le n$ with **complex** coefficients; $\lVert f\rVert_F=\sup_F\lvert f\rvert$.
For $n\ge1$, $P\in\mathcal P_n\setminus\{0\}$ and $\sigma>0$:
$$\mathcal E_{P,n}(\sigma):=\{y\in[-1,1]:\ \lvert P(y)\rvert\le e^{-\sigma n}\lVert P\rVert_{[-1,1]}\},$$
a closed set. (BNS write $\mathcal E_P(\sigma)$, with $n$ implicit.)

**Check-first item (degree independence) — confirmed in the source.** In [BNS, §2] the threshold $\kappa(\delta_0,\varepsilon,c_0)$
of the spreading lemma enters only through the conditions (2.7)–(2.9) on an auxiliary $\lambda$, which involve $\delta,c,\lvert I\rvert,\lvert E\rvert$
but not $n$; the factor $2$ in (2.6) is removed by applying (2.6) to $P^M\in\mathcal P_{nM}$, which is legitimate exactly because
the conditions do not involve the degree. In §3 the integer $N\ge\kappa^{-1}$ and the iteration count $M$ depend only on
$(\delta_0,\gamma,t_0)$. So the threshold of the comparison lemma is independent of $n$ and of $P$. The proofs below re-derive this
with explicit dependence and fix some harmless slips of the source: the Taylor remainder is bounded on $I$ (not on $[-1,1]$), the
$N$-adic children of $[-1,1]$ have length $2/N$ (not $1/N$), and a factor $2$ is missing in "$\lvert F\rvert\le\xi^{\dots}$". None of these affects the
statements. The proofs below are self-contained except for elementary facts.

**Lemma 3.1 (Remez-type inequality).** [proved] Let $k\ge0$, let $p$ be a polynomial of degree $\le k$ with complex coefficients,
let $I=[a,b]$ be a compact interval, and let $E\subset I$ be closed with $\lvert E\rvert>0$. Then
$\lVert p\rVert_I\le(A\lvert I\rvert/\lvert E\rvert)^k\lVert p\rVert_E$ with $A:=2e$.

*Proof.* For $k=0$ there is nothing to prove. Let $k\ge1$ and $F(x):=\lvert E\cap[a,x]\rvert$, which is continuous and
nondecreasing with $F(a)=0$, $F(b)=\lvert E\rvert$. Put $x_0:=\min E$ and, for $1\le i\le k$, $x_i:=\min\{x\in[a,b]:F(x)\ge i\lvert E\rvert/k\}$.
- $F(x_i)=i\lvert E\rvert/k$ for $i\ge1$: if $F(x_i)>i\lvert E\rvert/k$, the intermediate value theorem gives $x\in(a,x_i)$ with
  $F(x)=i\lvert E\rvert/k$, contradicting minimality. Also $F(x_0)=0$, because $E\cap[a,x_0]=\{x_0\}$.
- $x_i\in E$: for $i\ge1$ and $0<h\le x_i-a$ we have $F(x_i-h)<F(x_i)$, so $E\cap(x_i-h,x_i]$ has positive measure and is nonempty;
  $E$ is closed. And $x_0\in E$.
- Spacing: for $0\le j<i\le k$, $x_i-x_j\ge\lvert E\cap(x_j,x_i]\rvert=F(x_i)-F(x_j)=(i-j)\lvert E\rvert/k>0$.

Lagrange interpolation at the $k+1$ distinct nodes is exact for $p$: $p=\sum_ip(x_i)\ell_i$ with
$\ell_i(x)=\prod_{j\ne i}(x-x_j)/(x_i-x_j)$. For $x\in I$, $\lvert x-x_j\rvert\le\lvert I\rvert$ and
$\prod_{j\ne i}\lvert x_i-x_j\rvert\ge i!\,(k-i)!\,(\lvert E\rvert/k)^k$. Hence
$\lvert p(x)\rvert\le\lVert p\rVert_E\,(k\lvert I\rvert/\lvert E\rvert)^k\sum_i\frac1{i!(k-i)!}=\lVert p\rVert_E\,(k\lvert I\rvert/\lvert E\rvert)^k\,2^k/k!\le\lVert p\rVert_E\,(2e\lvert I\rvert/\lvert E\rvert)^k$,
using $k^k/k!\le e^k$ (a term of the series of $e^k$). $\square$

*Remark.* Remez's inequality [E. J. Remez, Commun. Inst. Sci. Kharkov 13 (1936), 93–95], used by BNS, gives the sharp factor
$T_k(2\lvert I\rvert/\lvert E\rvert-1)\le(4\lvert I\rvert/\lvert E\rvert)^k$ for real $p$; complex $p$ follows by applying it to
$\operatorname{Re}(e^{i\theta}p)$ and taking the supremum over $\theta$. Any absolute $A$ works below.

**Lemma 3.2 (Markov-type bound for higher derivatives).** [proved] For $n\ge1$, $p\in\mathcal P_n$ and $j\ge1$:
$\lVert p^{(j)}\rVert_{[-1,1]}\le(Bn^2/j)^j\lVert p\rVert_{[-1,1]}$ with $B:=2e^2$.

*Proof.* If $j>n$ then $p^{(j)}\equiv0$. Let $1\le j\le n$; we may assume $\lVert p\rVert_{[-1,1]}=1$.
(i) *Joukowski geometry.* For $\lvert w\rvert=\rho\ge1$ and $z=\frac12(w+w^{-1})$ we have $z\mp1=(w\mp1)^2/(2w)$, so
$\lvert z-1\rvert+\lvert z+1\rvert=(\lvert w-1\rvert^2+\lvert w+1\rvert^2)/(2\rho)=\rho+\rho^{-1}$. The Joukowski map is a conformal bijection of
$\{\lvert w\rvert>1\}\cup\{\infty\}$ onto $\Omega:=\widehat{\mathbb C}\setminus[-1,1]$; let $\Phi:\Omega\to\{\lvert w\rvert>1\}\cup\{\infty\}$ be its
inverse. Then $\lvert\Phi(z)\rvert+\lvert\Phi(z)\rvert^{-1}=\lvert z-1\rvert+\lvert z+1\rvert$ on $\Omega\setminus\{\infty\}$.
(ii) *Bernstein–Walsh.* $h:=p/\Phi^n$ is holomorphic on $\Omega\setminus\{\infty\}$ and bounded near $\infty$ (since $\Phi(z)=2z+O(1/z)$ and
$p(z)=O(z^n)$), so it extends holomorphically to $\infty$. If $z\to\xi\in[-1,1]$ inside $\Omega$, then $\lvert z-1\rvert+\lvert z+1\rvert\to2$, so
$\lvert\Phi(z)\rvert\to1$ and $\limsup\lvert h(z)\rvert\le\lvert p(\xi)\rvert\le1$. The maximum modulus principle on the domain $\Omega$ gives
$\lvert p\rvert\le\lvert\Phi\rvert^n$ on $\Omega$.
(iii) Fix $x\in[-1,1]$ and $r\in(0,\frac12]$. If $\lvert z-x\rvert=r$ and $z\notin[-1,1]$, then $\rho:=\lvert\Phi(z)\rvert$ satisfies
$\rho+\rho^{-1}\le\lvert x-1\rvert+\lvert x+1\rvert+2r=2+2r$. Since $\rho\mapsto\rho+\rho^{-1}$ increases on $[1,\infty)$,
$\rho\le1+r+\sqrt{2r+r^2}\le1+2r+\sqrt{2r}\le e^{2r+\sqrt{2r}}$. So $\lvert p\rvert\le e^{n(2r+\sqrt{2r})}$ on $\lvert z-x\rvert=r$ (trivially
also at points of $[-1,1]$).
(iv) Cauchy's estimate with $r=j^2/(2n^2)\le\frac12$, so that $n\sqrt{2r}=j$ and $2nr=j^2/n\le j$:
$\lvert p^{(j)}(x)\rvert\le j!\,r^{-j}e^{2j}\le j^j(2n^2/j^2)^je^{2j}=(2e^2n^2/j)^j$. $\square$

*Remark.* V. Markov's inequality $\lVert p^{(j)}\rVert\le T_n^{(j)}(1)\lVert p\rVert=\prod_{i<j}\frac{n^2-i^2}{2i+1}\lVert p\rVert\le(2n^2/j)^j\lVert p\rVert$
[V. Markov 1892, German transl. Math. Ann. 77 (1916) 213–258; R. J. Duffin, A. C. Schaeffer, Trans. AMS 50 (1941) 517–528], used by BNS,
gives $B=2$. (We used $(2j-1)!!\ge(j+1)\cdots(2j)/2^j\ge(j/2)^j$.)

Below, $A=2e$, $B=2e^2$ and $D:=eB/2=e^3$.

**Lemma 3.3 (spreading lemma, [BNS, §2, p. 46]).** [proved] Let $c\in(0,1)$, $q\in(\frac1{2-c},1)$ and $\delta_0>0$, and put
$\beta:=\frac1q-1$, so that $0<\beta<1-c$. There is $\kappa=\kappa(c,q,\delta_0)\in(0,1)$ with the following property. Let $n\ge1$,
$P\in\mathcal P_n$ with $\lVert P\rVert_{[-1,1]}\le1$, $\delta\ge\delta_0$, $I\subset[-1,1]$ a compact interval with $\lvert I\rvert\le\kappa$, and
$E\subset I$ closed with $\lvert E\rvert>0$, $\lvert I\rvert\le\lvert E\rvert^q$ and $\lvert P\rvert\le e^{-\delta n}$ on $E$. Then $\lvert P\rvert\le e^{-c\delta n}$ on $I$.

*Choice of $\kappa$.* For $\ell>0$ let $\lambda_*(\ell):=(1-c)\delta_0/(\log A+\ell)$. Consider
- (K1) $\lambda_*(\ell)^2\ge De^{-2-\ell}$;
- (K2) $(1-c-\beta)\,\ell\ \ge\ \log A+(1-c)\log D+2(1-c)\log^+(1/\lambda_*(\ell))$.

As $\ell\to\infty$, $\lambda_*(\ell)^2e^{2+\ell}/D=(1-c)^2\delta_0^2e^{2+\ell}/(D(\log A+\ell)^2)\to\infty$. The left side of (K2) grows
linearly with slope $1-c-\beta>0$, while the right side is $O(\log\ell)$. Hence there is $\ell_0\ge1$ such that (K1) and (K2) hold
for every $\ell\ge\ell_0$. Put $\kappa:=e^{-\ell_0}$. It depends only on $(c,q,\delta_0)$.

*Proof.* Let $\ell:=\log(1/\lvert I\rvert)\ge\ell_0$ and $\eta:=\lvert I\rvert/\lvert E\rvert\ge1$. From $\lvert E\rvert\ge\lvert I\rvert^{1/q}$ we get
$\eta\le\lvert I\rvert^{1-1/q}=e^{\beta\ell}$. Put $\lambda:=(1-c)\delta/\log(A\eta)$; here $\log(A\eta)\ge\log A>0$. Since $\beta<1$ and
$\delta\ge\delta_0$, we have $\lambda\ge(1-c)\delta_0/(\log A+\beta\ell)\ge\lambda_*(\ell)$.

Let $k:=\lfloor\lambda n\rfloor\ge0$ and let $x_c$ be the midpoint of $I$. Write $P=P_k+R_k$, where $P_k$ is the Taylor polynomial of
degree $k$ at $x_c$ and $R_k(x)=\int_{x_c}^xP^{(k+1)}(\tau)(x-\tau)^k/k!\,d\tau$. For $x\in I$ we have $\lvert x-x_c\rvert\le\lvert I\rvert/2$, and
Lemma 3.2 together with $(k+1)!\ge((k+1)/e)^{k+1}$ gives
$$\lvert R_k(x)\rvert\le\lVert P^{(k+1)}\rVert_{[-1,1]}\frac{(\lvert I\rvert/2)^{k+1}}{(k+1)!}\le\Big(\frac{Bn^2}{k+1}\Big)^{k+1}\Big(\frac{\lvert I\rvert}2\Big)^{k+1}\Big(\frac e{k+1}\Big)^{k+1}
=\Big(\frac{D\lvert I\rvert n^2}{(k+1)^2}\Big)^{k+1}=:\rho_k .$$
Lemma 3.1 applied to $P_k$ (degree $\le k$) and $E\subset I$ gives $\lVert P_k\rVert_I\le(A\eta)^k\lVert P_k\rVert_E\le(A\eta)^k(e^{-\delta n}+\rho_k)$,
hence
$$\lVert P\rVert_I\le\lVert P_k\rVert_I+\rho_k\le(A\eta)^k\,(e^{-\delta n}+2\rho_k).\tag{3.1}$$
*First factor.* $(A\eta)^k\le(A\eta)^{\lambda n}=e^{(1-c)\delta n}$.
*Second factor.* Let $s:=(k+1)/n>\lambda$ and $\psi(\sigma):=\sigma\log(\sigma^2/(D\lvert I\rvert))$, so that $\rho_k=e^{-n\psi(s)}$.
Since $\psi'(\sigma)=\log(\sigma^2/(D\lvert I\rvert))+2$, $\psi$ is nondecreasing on $\{\sigma^2\ge D\lvert I\rvert e^{-2}\}$. By (K1),
$\lambda^2\ge\lambda_*^2\ge De^{-2-\ell}=D\lvert I\rvert e^{-2}$, so $\psi(s)\ge\psi(\lambda)$. Next,
$\psi(\lambda)=(1-c)\delta\,(\ell+2\log\lambda-\log D)/\log(A\eta)$, so $\psi(\lambda)\ge\delta$ iff
$(1-c)(\ell+2\log\lambda-\log D)\ge\log(A\eta)$. Since $\log(A\eta)\le\log A+\beta\ell$ and $\log\lambda\ge\log\lambda_*\ge-\log^+(1/\lambda_*)$,
this follows from (K2). Hence $\rho_k\le e^{-\delta n}$.

Therefore $\lVert P\rVert_I\le3(A\eta)^ke^{-\delta n}\le3e^{-c\delta n}$. *Power trick:* for $M\ge1$, $P^M\in\mathcal P_{nM}$,
$\lVert P^M\rVert_{[-1,1]}\le1$ and $\lvert P^M\rvert\le e^{-\delta(nM)}$ on $E$. The other hypotheses ($c,q,\delta,I,E$) do not involve the
degree, so the bound just proved applies to $P^M$ with $nM$ in place of $n$: $\lVert P\rVert_I^M\le3e^{-c\delta nM}$. Letting $M\to\infty$
in $\lVert P\rVert_I\le3^{1/M}e^{-c\delta n}$ gives the claim. $\square$

**Lemma 3.4 (one-step comparison, the "Claim" in [BNS, §3, p. 50]).** [proved] Let $c,q,\delta_0$ and $\kappa=\kappa(c,q,\delta_0)$ be as in
Lemma 3.3, and let $N\ge2$ be an integer with $2/N\le\kappa$. Then for every $n\ge1$, $P\in\mathcal P_n\setminus\{0\}$ and $\delta\ge\delta_0$,
$$\lvert\mathcal E_{P,n}(c\delta)\rvert\ \ge\ N^{-1}\lvert\mathcal E_{P,n}(\delta)\rvert^{q}.$$
(No smallness of $\lvert\mathcal E_{P,n}(\delta)\rvert$ is needed.)

*Proof.* Replacing $P$ by $P/\lVert P\rVert_{[-1,1]}$ we may assume $\lVert P\rVert_{[-1,1]}=1$. Let $E:=\mathcal E_{P,n}(\delta)$ (closed);
if $\lvert E\rvert=0$ there is nothing to prove. The $N$-adic intervals of generation $j\ge0$ are
$[-1+2iN^{-j},-1+2(i+1)N^{-j}]$, $0\le i<N^j$, of length $2N^{-j}$. Each interval of generation $j\ge1$ lies in exactly one interval of
generation $j-1$ (its parent; ancestors are iterated parents), and two $N$-adic intervals are either nested or have disjoint
interiors. Call $I$ *heavy* if $\lvert E\cap I\rvert^q\ge\lvert I\rvert$. The interval $[-1,1]$ is not heavy, since $\lvert E\rvert^q\le2^q<2$. Let $\mathcal J$
be the set of heavy intervals none of whose ancestors is heavy.
1. Distinct members of $\mathcal J$ have disjoint interiors: if they were nested, the smaller one would have a heavy ancestor. Every
   $I\in\mathcal J$ has generation $\ge1$, so $\lvert I\rvert\le2/N\le\kappa$, and its parent $I^*$ is not heavy.
2. For $I\in\mathcal J$, the set $E\cap I$ is closed with $\lvert E\cap I\rvert\ge\lvert I\rvert^{1/q}>0$ and $\lvert I\rvert\le\lvert E\cap I\rvert^q$, and
   $\lvert P\rvert\le e^{-\delta n}$ on it. Lemma 3.3 gives $\lvert P\rvert\le e^{-c\delta n}$ on $I$, i.e. $I\subset\mathcal E_{P,n}(c\delta)$.
3. For $I\in\mathcal J$: $\lvert E\cap I\rvert^q\le\lvert E\cap I^*\rvert^q<\lvert I^*\rvert=N\lvert I\rvert$, so $\lvert I\rvert>N^{-1}\lvert E\cap I\rvert^q$.
4. $\lvert E\setminus\bigcup\mathcal J\rvert=0$. Let $x\in E$ be a Lebesgue density point of $E$ that is not an endpoint of any $N$-adic
   interval; almost every $x\in E$ is such, since the endpoints form a countable set. For $j\ge1$ let $I_j(x)$ be the
   generation-$j$ interval containing $x$. As $I_j(x)\subset[x-2N^{-j},x+2N^{-j}]$, density gives $\lvert I_j(x)\setminus E\rvert=o(\lvert I_j(x)\rvert)$.
   So for large $j$, $\lvert E\cap I_j(x)\rvert\ge\frac12\lvert I_j(x)\rvert$, and then
   $\lvert E\cap I_j(x)\rvert^q\ge2^{-q}\lvert I_j(x)\rvert^q\ge\lvert I_j(x)\rvert$ once $\lvert I_j(x)\rvert^{1-q}\le2^{-q}$. Thus $I_j(x)$ is heavy. Among
   $I_j(x)$ and its finitely many ancestors, the heavy one of smallest generation belongs to $\mathcal J$, and it contains $x$.
5. Since $\mathcal J$ is countable with disjoint interiors, items 2, 3 and 4 and the inequality $(\sum a_i)^q\le\sum a_i^q$ (valid for
   $a_i\ge0$, $0<q\le1$) give
   $\lvert\mathcal E_{P,n}(c\delta)\rvert\ge\sum_{I\in\mathcal J}\lvert I\rvert\ge N^{-1}\sum_{I\in\mathcal J}\lvert E\cap I\rvert^q\ge N^{-1}\big(\sum_{I\in\mathcal J}\lvert E\cap I\rvert\big)^q=N^{-1}\lvert E\rvert^q$. $\square$

**Lemma 3.5 (comparison lemma, [BNS, §3, p. 50]).** [proved] Let $t\in(0,1)$, $\gamma>0$, $\delta_0>0$. There is
$\kappa_1=\kappa_1(t,\gamma,\delta_0)\in(0,1]$ such that for every $n\ge1$, $P\in\mathcal P_n\setminus\{0\}$ and $\delta\ge\delta_0$ with
$\lvert\mathcal E_{P,n}(\delta)\rvert\le\kappa_1$,
$$\lvert\mathcal E_{P,n}(t\delta)\rvert\ \ge\ \lvert\mathcal E_{P,n}(\delta)\rvert^{t+\gamma}.$$
($\kappa_1$ does not depend on $n$ or $P$.)

*Proof.* *Choice of parameters.* For $M\ge1$ let $c_M:=t^{1/M}$ and $a_M:=1-c_M\in(0,1)$. By $1-e^{-y}\le y$, $a_M\le\log(1/t)/M$.
Since $2-c_M=1+a_M$ and $t=(1-a_M)^M$,
$$(2-c_M)^{-M}=t\,(1-a_M^2)^{-M}\le t\exp\Big(\frac{Ma_M^2}{1-a_M^2}\Big)\le t\exp\Big(\frac{\log^2(1/t)}{M(1-a_M^2)}\Big)\xrightarrow[M\to\infty]{}t,$$
using $-\log(1-y)\le y/(1-y)$. Fix $M$ with $(2-c_M)^{-M}<t+\gamma/2$ and put $c:=c_M$. By continuity of $q\mapsto q^M$ choose
$q\in(\frac1{2-c},1)$ with $q^M\le t+\gamma/2$. Let $N$ be an integer as in Lemma 3.4 for the parameters $(c,q,t\delta_0)$, and set
$\kappa_1:=N^{-2M/\gamma}$.

*Iteration.* We may assume $\lvert\mathcal E_{P,n}(\delta)\rvert>0$. For $0\le i\le M-1$ we have $c^i\delta\ge c^M\delta=t\delta\ge t\delta_0$, so
Lemma 3.4 (with $t\delta_0$ in place of $\delta_0$ and $c^i\delta$ in place of $\delta$) gives
$\lvert\mathcal E_{P,n}(c^{i+1}\delta)\rvert\ge N^{-1}\lvert\mathcal E_{P,n}(c^i\delta)\rvert^q$. By induction,
$\lvert\mathcal E_{P,n}(c^i\delta)\rvert\ge N^{-i}\lvert\mathcal E_{P,n}(\delta)\rvert^{q^i}$; the induction step uses
$N^{-1}(N^{-i}X^{q^i})^q=N^{-1-iq}X^{q^{i+1}}\ge N^{-(i+1)}X^{q^{i+1}}$. For $i=M$, since $\lvert\mathcal E_{P,n}(\delta)\rvert\le\kappa_1\le1$ and
$q^M\le t+\gamma/2$:
$$\lvert\mathcal E_{P,n}(t\delta)\rvert\ge N^{-M}\lvert\mathcal E_{P,n}(\delta)\rvert^{t+\gamma/2}\ge\lvert\mathcal E_{P,n}(\delta)\rvert^{t+\gamma},$$
where the last step is $N^{-M}\ge\lvert\mathcal E_{P,n}(\delta)\rvert^{\gamma/2}$, i.e. $\lvert\mathcal E_{P,n}(\delta)\rvert\le N^{-2M/\gamma}=\kappa_1$. $\square$

(This is BNS's comparison lemma for fixed $t$; their version is uniform in $t\in[t_0,1)$, which we do not need.)

## 4. Potential-theoretic lemmas

Throughout, $\mu\ge0$ is a finite Borel measure on $\mathbb C$ with $\operatorname{supp}\mu\subset S_0:=[-R,R]^2$ for some $R\ge1$, and
$u=U^\mu+C$. All facts are elementary; complete proofs are given.

**Lemma 4.1 (basic properties).** [proved]
(a) $u$ is upper semicontinuous on $\mathbb C$, and $u(x)\le\mu(\mathbb C)\log(1+2R)+C$ for $x\in[0,1]$.
(b) $\Phi(\zeta):=\int_0^1\log\lvert x-\zeta\rvert\,dx$ is continuous on $\mathbb C$, and $\int_0^1U^\mu(x)\,dx=\int\Phi\,d\mu\in\mathbb R$. In particular
$u\in L^1([0,1])$ and $u>-\infty$ a.e. on $[0,1]$.
(c) $u|_{[0,1]}$ attains its maximum, which is finite.

*Proof.* (a) On $\{\lvert z\rvert\le r\}\times S_0$ we have $\log\lvert z-\zeta\rvert\le\log(r+2R)$. Since $z\mapsto\log\lvert z-\zeta\rvert$ is upper
semicontinuous, the reverse Fatou lemma gives $\limsup_{z\to z_0}U^\mu(z)\le U^\mu(z_0)$. For $x\in[0,1]$ and $\zeta\in S_0$,
$\lvert x-\zeta\rvert\le1+2R$.
(b) For $\rho\in(0,1)$ let $\Phi_\rho(\zeta):=\int_0^1\max(\log\lvert x-\zeta\rvert,\log\rho)\,dx$, which is continuous (the integrand is jointly
continuous). Since $\lvert x-\zeta\rvert\ge\lvert x-\operatorname{Re}\zeta\rvert$,
$0\le\Phi_\rho(\zeta)-\Phi(\zeta)=\int_0^1(\log\rho-\log\lvert x-\zeta\rvert)^+dx\le\int_{-\rho}^{\rho}\log(\rho/\lvert y\rvert)\,dy=2\rho$. So $\Phi_\rho\to\Phi$
uniformly, and $\Phi$ is continuous and finite. The positive part of $\log\lvert x-\zeta\rvert$ is bounded on $[0,1]\times S_0$, and
$\int_0^1\log^-\lvert x-\zeta\rvert\,dx\le\int_{-1}^1\log^-\lvert y\rvert\,dy=2$; so Tonelli applies to both parts and Fubini gives the identity.
(c) An upper semicontinuous function on a compact set attains its supremum, which is $<\infty$ by (a) and $>-\infty$ by (b). $\square$

**Lemma 4.2 (the maximum is an essential supremum).** [proved] If $\max_{[0,1]}u=0$, then $\lvert\{x\in[0,1]:u(x)>-\eta\}\rvert>0$ for
every $\eta>0$.

*Proof.* *Averaging inequality.* Let $J\subset\mathbb R$ be an interval of length $h>0$ with an endpoint $x_0$, and $\zeta\in\mathbb C$. Then
$$\frac1h\int_J\log\lvert x-\zeta\rvert\,dx\ \ge\ \log\lvert x_0-\zeta\rvert-C_0,\qquad C_0:=1+\log4.\tag{4.1}$$
If $\lvert x_0-\zeta\rvert\ge2h$, then $\lvert x-\zeta\rvert\ge\lvert x_0-\zeta\rvert-h\ge\frac12\lvert x_0-\zeta\rvert$ on $J$. If $\lvert x_0-\zeta\rvert<2h$, let
$b=\operatorname{Re}\zeta$ and use $\lvert x-\zeta\rvert\ge\lvert x-b\rvert$. For every $\tau>0$, $\lvert\{x\in J:\lvert x-b\rvert<\tau\}\rvert\le\min(2\tau,h)$, which
is the corresponding measure for $J$ centred at $b$. By the layer-cake formula,
$\int_J\log^+(h/\lvert x-b\rvert)dx\le\int_{-h/2}^{h/2}\log(h/\lvert y\rvert)dy$. Hence
$\int_J\log\lvert x-b\rvert\,dx\ge h\log h-\int_J\log^+(h/\lvert x-b\rvert)dx\ge\int_{-h/2}^{h/2}\log\lvert y\rvert\,dy=h(\log\frac h2-1)$, and
$\log\frac h2-1>\log\frac{\lvert x_0-\zeta\rvert}4-1$.

*Main argument.* Take $x_0\in[0,1]$ with $u(x_0)=0$ (Lemma 4.1(c)). Then $U^\mu(x_0)=-C$ is finite, so $\mu(\{x_0\})=0$. Fix $\eta>0$.
Choose $r\in(0,1)$ with $C_0\,\mu(D(x_0,r))<\eta/2$, which is possible because $\mu(D(x_0,r))\downarrow\mu(\{x_0\})=0$. Split
$\mu=\mu_1+\mu_2$ with $\mu_1=\mu|_{D(x_0,r)}$; both $U^{\mu_i}(x_0)$ are finite. Choose $h\in(0,\frac r2]$, $h\le\frac12$, with
$2h\mu(\mathbb C)/r<\eta/2$, and let $J=[x_0,x_0+h]$ if $x_0\le\frac12$ and $J=[x_0-h,x_0]$ otherwise, so $J\subset[0,1]$.
- For $\lvert\zeta-x_0\rvert\ge r$ and $x\in J$: $\lvert x-\zeta\rvert\ge\lvert x_0-\zeta\rvert(1-h/r)$, so
  $\log\lvert x-\zeta\rvert\ge\log\lvert x_0-\zeta\rvert-2h/r$ (using $\log(1-y)\ge-2y$ on $[0,\frac12]$). Hence
  $U^{\mu_2}\ge U^{\mu_2}(x_0)-2h\mu(\mathbb C)/r$ on $J$.
- By (4.1) and Fubini, $\frac1h\int_JU^{\mu_1}dx\ge U^{\mu_1}(x_0)-C_0\mu_1(\mathbb C)$.

So $\frac1h\int_Ju\,dx\ge u(x_0)-C_0\mu(D(x_0,r))-2h\mu(\mathbb C)/r>-\eta$, and $u>-\eta$ on a subset of $J$ of positive measure. $\square$

**Lemma 4.3 (atomisation).** [proved] Let $m:=\mu(\mathbb C)\le1$. For each $n\ge1$ there are an integer $0\le k_n\le n$ and points
$\zeta_{n,1},\dots,\zeta_{n,k_n}\in S_0$ such that $\mu_n:=\frac1n\sum_{j=1}^{k_n}\delta_{\zeta_{n,j}}\to\mu$ weakly, i.e.
$\int f\,d\mu_n\to\int f\,d\mu$ for every continuous $f:S_0\to\mathbb R$.

*Proof.* Let $p_n:=\lceil n^{1/4}\rceil$ and partition $S_0$ into $p_n^2$ disjoint Borel squares $S_{n,i}$ of side $2R/p_n$ (products of
half-open intervals, closed at the right end of $[-R,R]$), with centres $w_{n,i}\in S_0$. Put $a_{n,i}:=\lfloor n\mu(S_{n,i})\rfloor$ atoms
at $w_{n,i}$, so $k_n=\sum_ia_{n,i}\le nm\le n$. For continuous $f$ with modulus of continuity $\omega_f$,
$\lvert\int f\,d\mu_n-\int f\,d\mu\rvert\le\sum_i\big[\lvert f(w_{n,i})\rvert(\mu(S_{n,i})-a_{n,i}/n)+\int_{S_{n,i}}\lvert f(w_{n,i})-f\rvert\,d\mu\big]
\le\lVert f\rVert_\infty p_n^2/n+m\,\omega_f(2\sqrt2R/p_n)\to0$, since $p_n^2\le4n^{1/2}$. $\square$

**Lemma 4.4 (principle of descent).** [proved] Let $\mu_n,\mu\ge0$ be supported in $S_0$ with $\mu_n\to\mu$ weakly. If $z_n\to z$ in
$\mathbb C$, then $\limsup_nU^{\mu_n}(z_n)\le U^\mu(z)$.

*Proof.* For $L\ge1$ let $k_L(w,\zeta):=\max(\log\lvert w-\zeta\rvert,-L)$, continuous on $\mathbb C^2$. Then
$U^{\mu_n}(z_n)\le\int k_L(z_n,\cdot)\,d\mu_n$. By uniform continuity of $k_L$ on $\{\lvert w\rvert\le\lvert z\rvert+1\}\times S_0$ and boundedness of
$\mu_n(\mathbb C)$ (since $\mu_n(\mathbb C)\to\mu(\mathbb C)$), $\int k_L(z_n,\cdot)d\mu_n-\int k_L(z,\cdot)d\mu_n\to0$. Weak convergence gives
$\int k_L(z,\cdot)d\mu_n\to\int k_L(z,\cdot)d\mu$. Hence $\limsup_nU^{\mu_n}(z_n)\le\int k_L(z,\cdot)d\mu$ for every $L$. As $L\to\infty$,
$k_L(z,\zeta)\downarrow\log\lvert z-\zeta\rvert$, bounded above on $S_0$, so by monotone convergence the right side decreases to $U^\mu(z)$. $\square$

**Lemma 4.5 ($L^1$ convergence on the segment).** [proved] Under the hypotheses of Lemma 4.4,
$\int_0^1\lvert U^{\mu_n}-U^\mu\rvert\,dx\to0$; in particular $U^{\mu_n}\to U^\mu$ in Lebesgue measure on $[0,1]$.

*Proof.* Let $g_n:=U^{\mu_n}-U^\mu$, defined a.e. on $[0,1]$ (Lemma 4.1(b)). (i) $\int_0^1g_n=\int\Phi\,d\mu_n-\int\Phi\,d\mu\to0$ by Lemma
4.1(b) and weak convergence ($\Phi$ is continuous). (ii) Lemma 4.4 with $z_n=z=x$ gives $\limsup_ng_n(x)\le0$ wherever $U^\mu(x)>-\infty$,
hence $g_n^+\to0$ a.e. (iii) $g_n^+\le(U^{\mu_n})^++(U^\mu)^-\le\sup_k\mu_k(\mathbb C)\log(1+2R)+\lvert U^\mu\rvert\in L^1([0,1])$. By dominated
convergence $\int g_n^+\to0$, and $\int\lvert g_n\rvert=2\int g_n^+-\int g_n\to0$. $\square$

## 5. Proof of Theorem 1

Fix $c\in(0,1)$, $\varepsilon\in(0,1-c)$ and $\delta_0>0$. Put
$$t:=c+\tfrac\varepsilon3,\qquad\gamma:=\tfrac\varepsilon3,\qquad\delta_1:=\tfrac{(1-c)\delta_0}2,\qquad\kappa_1:=\kappa_1(t,\gamma,\delta_1)\ \text{(Lemma 3.5)},\qquad
s_0:=\min\{\kappa_1/6,\ 2^{-3/\varepsilon}\}.$$
Then $t\in(0,1)$ and $t+\gamma=c+\frac23\varepsilon<c+\varepsilon<1$. Let $u=U^\mu+C$, $\delta\ge\delta_0$ and $E$ be as in Theorem 1,
with $s:=\lvert E\rvert\in(0,s_0]$.

**Step 1 (reduction to $\max_{[0,1]}u=0$).** Let $M:=-\max_{[0,1]}u$, which is finite and $\ge0$ (Lemma 4.1(c) and $u\le0$). If
$M\ge c\delta$, then $u\le-c\delta$ on $[0,1]$ and $\lvert\{u\le-c\delta\}\rvert=1\ge s^{c+\varepsilon}$. Otherwise $0\le M<c\delta$. Then
$v:=u+M=U^\mu+(C+M)$ satisfies $v\le0$ on $[0,1]$ and $\max_{[0,1]}v=0$. With $\delta^\star:=\delta-M>(1-c)\delta\ge2\delta_1$ we have
$\{v\le-\delta^\star\}=\{u\le-\delta\}=E$ and $\{v\le-c\delta^\star\}=\{u\le-c\delta-(1-c)M\}\subset\{u\le-c\delta\}$. It therefore suffices to
prove $\lvert\{v\le-c\delta^\star\}\rvert\ge s^{c+\varepsilon}$. **Renaming $v,\delta^\star$ as $u,\delta$, we assume from now on that $\max_{[0,1]}u=0$ and
$\delta\ge2\delta_1$.**

**Step 2 (approximation).** Take $\mu_n$ from Lemma 4.3 (with $S_0\supset\operatorname{supp}\mu$), $u_n:=U^{\mu_n}+C$ and
$M_n:=\max_{[0,1]}u_n$ (attained by Lemma 4.1(c)). Then:
- $u_n\to u$ in measure on $[0,1]$ (Lemma 4.5);
- $M_n\to0$. *Upper bound:* if $\limsup M_n>0$, pick $n_i$ with $M_{n_i}\to\Lambda\in(0,\infty]$ and maximisers $x_{n_i}\to x\in[0,1]$
  (along a further subsequence); Lemma 4.4 applied to $(\mu_{n_i})$ gives $\Lambda\le u(x)\le0$, a contradiction. *Lower bound:* for
  $\eta>0$, Lemma 4.2 gives $\lvert\{u>-\eta\}\rvert>0$, and $\lvert\{u_n>-2\eta\}\rvert\ge\lvert\{u>-\eta\}\rvert-\lvert\{\lvert u_n-u\rvert\ge\eta\}\rvert>0$ for large $n$, so
  $M_n>-2\eta$.

**Step 3 (parameters).** Since $\bigcap_{\tau>0}\{u\le-\delta+\tau\}=E$ and the sets decrease as $\tau\downarrow0$, there is $\tau\in(0,\delta_1]$
with $\lvert\{u\le-\delta+\tau\}\rvert\le2s$. Put
$$\theta:=\min\{\tau/2,\ (t-c)\delta/2\},\qquad\eta:=\theta/2,\qquad\delta':=\delta-\theta\ \ (\ge\delta_1).$$
Let $B_n:=\{x\in[0,1]:\lvert u_n(x)-u(x)\rvert>\eta\}$ and $\beta_n:=\lvert B_n\rvert$, so $\beta_n\to0$. Fix $n$ so large that $\lvert M_n\rvert\le\eta$ and
$\beta_n\le s$. Let $w_n:=u_n-M_n$. Off $B_n$, $\lvert w_n-u\rvert\le2\eta=\theta$. Hence:
- (i) $\{w_n\le-\delta'\}\subset\{u\le-\delta+2\theta\}\cup B_n\subset\{u\le-\delta+\tau\}\cup B_n$, so $\lvert\{w_n\le-\delta'\}\rvert\le2s+\beta_n\le3s$;
- (ii) $E\setminus B_n\subset\{w_n\le-\delta+\theta\}=\{w_n\le-\delta'\}$, so $\lvert\{w_n\le-\delta'\}\rvert\ge s-\beta_n$;
- (iii) $\{w_n\le-t\delta'\}\subset\{u\le-t\delta'+\theta\}\cup B_n\subset\{u\le-c\delta\}\cup B_n$, because
  $t\delta'-\theta=t\delta-(1+t)\theta\ge t\delta-2\theta\ge c\delta$. So $\lvert\{w_n\le-t\delta'\}\rvert\le\lvert\{u\le-c\delta\}\rvert+\beta_n$.

**Step 4 (the comparison lemma).** Let $P_n(z):=\prod_{j=1}^{k_n}(z-\zeta_{n,j})$ (degree $k_n\le n$), so $U^{\mu_n}=\frac1n\log\lvert P_n\rvert$
and $w_n=\frac1n\log(\lvert P_n\rvert/\lVert P_n\rVert_{[0,1]})$ on $[0,1]$. Let $Q_n(y):=P_n(\frac{1+y}2)\in\mathcal P_n$, so
$\lVert Q_n\rVert_{[-1,1]}=\lVert P_n\rVert_{[0,1]}$. For $\sigma>0$, $\mathcal E_{Q_n,n}(\sigma)$ is the image of $\{x\in[0,1]:w_n(x)\le-\sigma\}$ under
$x\mapsto2x-1$, so $\lvert\mathcal E_{Q_n,n}(\sigma)\rvert=2\lvert\{w_n\le-\sigma\}\rvert$. By (i), $\lvert\mathcal E_{Q_n,n}(\delta')\rvert\le6s\le\kappa_1$, and
$\delta'\ge\delta_1$. Lemma 3.5 (parameters $t,\gamma,\delta_1$) together with (ii) and (iii) gives
$$2\big(\lvert\{u\le-c\delta\}\rvert+\beta_n\big)\ \ge\ \lvert\mathcal E_{Q_n,n}(t\delta')\rvert\ \ge\ \lvert\mathcal E_{Q_n,n}(\delta')\rvert^{t+\gamma}\ \ge\ \big(2(s-\beta_n)\big)^{t+\gamma}.$$
This holds for all large $n$, and $\theta,\eta,\delta'$ do not depend on $n$. Letting $n\to\infty$ ($\beta_n\to0$):
$2\lvert\{u\le-c\delta\}\rvert\ge(2s)^{t+\gamma}$.

**Step 5 (conclusion).** $\lvert\{u\le-c\delta\}\rvert\ge2^{t+\gamma-1}s^{t+\gamma}=\big(2^{t+\gamma-1}s^{-\varepsilon/3}\big)s^{c+\varepsilon}\ge s^{c+\varepsilon}$,
because $s\le2^{-3/\varepsilon}$ gives $s^{-\varepsilon/3}\ge2\ge2^{1-t-\gamma}$. $\blacksquare$

**Remarks 5.1.** (a) *Masses $\mu(\mathbb C)<1$* need no extra atom far away: $k_n\le n$, and $\mathcal P_n$ contains the polynomials of lower degree.
(b) *Only $\delta\ge\delta_0$ and $\lvert E\rvert\le s_0$ are used quantitatively*; the auxiliary $\tau,\theta,\eta,n$ depend on $u$, but they
disappear in the limit. (c) *Constants.* Every constant in §3 is explicit, so $s_0$ is computable. A rough count (Lemma 3.5 needs
$M\asymp\log^2(1/t)/\gamma$, Lemma 3.3 then has slack $1-c-\beta\asymp\gamma/M$, and $\kappa_1=N^{-2M/\gamma}$) suggests
$\log(1/s_0)\le C(c)\,\varepsilon^{-4}\log(e/(\varepsilon\delta_0))$. That would mean
$\lvert\{u\le-c\delta\}\rvert\ge\lvert E\rvert^{c}\exp\!\big(-C(c,\delta_0)(\log(1/\lvert E\rvert))^{3/4+o(1)}\big)$. This is **[heuristic]**: the bookkeeping
has not been written out.

**Corollary 5.2 (arbitrary $E$).** [proved] Under the hypotheses of Theorem 1, let $E'\subset\{u\le-\delta\}$ be measurable with
$0<\lvert E'\rvert\le s_1:=s_0^{1/(c+\varepsilon)}$ (this is the reading of the BNS problem with $E$ any set on which $u\le-\delta$). Then
$\lvert\{u\le-c\delta\}\rvert\ge\lvert E'\rvert^{c+\varepsilon}$.

*Proof.* Let $S:=\lvert\{u\le-\delta\}\rvert\ge\lvert E'\rvert$. If $S\le s_0$, Theorem 1 and monotonicity of $x\mapsto x^{c+\varepsilon}$ give the claim.
If $S>s_0$, then $\lvert\{u\le-c\delta\}\rvert\ge S>s_0=s_1^{c+\varepsilon}\ge\lvert E'\rvert^{c+\varepsilon}$. $\square$

## 6. Theorem 2: the dependence of $s_0$ on $\delta_0$ is necessary

**Theorem 2.** [proved] Let $c\in(0,1)$ and $a\in(0,\frac12]$. There are a compactly supported probability measure $\mu$, $C\in\mathbb R$
and $\delta>0$ such that $u=U^\mu+C<0$ on $[0,1]$ and $E=\{u\le-\delta\}$ satisfies
$$a\le\lvert E\rvert\le\lvert\{u\le-c\delta\}\rvert\le2a .$$
Consequently, for every $c\in(0,1)$, $\varepsilon\in(0,1-c)$ and $s_0>0$ there are admissible $(u,\delta)$ with $0<\lvert E\rvert\le s_0$ and
$\lvert\{u\le-c\delta\}\rvert<\lvert E\rvert^{c+\varepsilon}$ (take $2a<\min\{s_0,2^{-1/(1-c-\varepsilon)}\}$; then $\lvert\{u\le-c\delta\}\rvert\le2\lvert E\rvert<\lvert E\rvert^{c+\varepsilon}$).
So no $s_0(c,\varepsilon)$ works for all $\delta>0$, and more generally no bound $\lvert E\rvert^p$ with $p<1$ holds uniformly in $\delta$.

*Proof.* Let $g$ be the continuous function on $[0,1]$ equal to $-\frac32$ on $[0,a]$, to $-\frac c2$ on $[2a,1]$, and linear on
$[a,2a]$; so $-\frac32\le g\le-\frac c2$. By Weierstrass there is a real polynomial $p$ with $\lvert p-g\rvert<\frac c8$ on $[0,1]$. It is
nonconstant, because $g$ takes the values $-\frac32$ and $-\frac c2$, which differ by more than $\frac c4$. Let $d=\deg p\ge1$, let $a_d$
be its leading coefficient, $H:=\max_{[0,1]}\lvert p\rvert$, and $L:=\max\{2H,8H^2/c\}$. The polynomial $F:=L+p$ has degree $d$ and
leading coefficient $a_d$; let $z_1,\dots,z_d$ be its zeros, with multiplicity. For $x\in[0,1]$, $w:=p(x)/L\in[-\frac12,\frac12]$, and
$\lvert\log(1+w)-w\rvert\le\sum_{k\ge2}\lvert w\rvert^k/k\le\lvert w\rvert^2$. Hence $\lvert L\log(1+p(x)/L)-p(x)\rvert\le H^2/L\le c/8$.

Put $\mu:=\frac1d\sum_j\delta_{z_j}$, $\delta:=1/(Ld)$ and $C:=(\log\lvert a_d\rvert-\log L)/d$. Then on $[0,1]$,
$u(x)=\frac1d\log\lvert F(x)/L\rvert=\delta\cdot v(x)$ with $v(x):=L\log(1+p(x)/L)$, and $\lvert v-g\rvert<\frac c4$. Therefore:
$v<-\frac c4<0$ on $[0,1]$; $v<-\frac32+\frac c4<-1$ on $[0,a]$, so $[0,a]\subset E$; and $v>-\frac{3c}4>-c$ on $[2a,1]$, so
$\{u\le-c\delta\}\subset[0,2a)$. Finally $E\subset\{u\le-c\delta\}$. $\square$

*Remark.* This is the paper's harmonic-summand example (Conventions paragraph) transported by scaling. $u/\delta$ is a potential of
mass $1/\delta$, and a harmonic polynomial is a uniform limit on $[0,1]$ of such potentials as the mass tends to infinity. By
Theorem 1, $\delta\to0$ is forced as $a\to0$; in the construction $\delta=1/(Ld)$ with $d\to\infty$.

## 7. Theorem 3: the logarithmically corrected form $\kappa(c)\lvert E\rvert^c(\log(e/\lvert E\rvert))^{c-1}$ is false

The paper (Scope and novelty) and `SECOND_PASS_CANDIDATES.md` leave open whether
$\lvert\{u\le-c\delta\}\rvert\ge\kappa(c)\lvert E\rvert^c(\log(e/\lvert E\rvert))^{c-1}$, which would match Corollary cor:log. It does not hold. An atom at
the **endpoint** $0$, with the background mass placed by balayage on $[m^2,1]$, doubles the loss exponent.

**Fact E (equilibrium potential of a segment, real points).** [proved] For $\alpha_1<\alpha_2$ let $\lambda_{[\alpha_1,\alpha_2]}$ be the
arcsine law $\frac{dx}{\pi\sqrt{(x-\alpha_1)(\alpha_2-x)}}$ on $(\alpha_1,\alpha_2)$, a probability measure. For real $y$,
$$U^{\lambda_{[\alpha_1,\alpha_2]}}(y)=\log\frac{\alpha_2-\alpha_1}4+\operatorname{arccosh}\big(\max\{1,\lvert\tau(y)\rvert\}\big),\qquad\tau(y)=\frac{2y-\alpha_1-\alpha_2}{\alpha_2-\alpha_1}.$$
*Proof.* The affine substitution $x=\frac{\alpha_1+\alpha_2}2+\frac{\alpha_2-\alpha_1}2s$ reduces the claim to $[-1,1]$, where it reads
$U^\lambda(y)=-\log2+\operatorname{arccosh}(\max\{1,\lvert y\rvert\})$. With $s=\cos\theta$, $\lambda$ becomes $d\theta/\pi$ on $[0,\pi]$. We use
$I(r):=\frac1{2\pi}\int_0^{2\pi}\log\lvert1-re^{i\theta}\rvert\,d\theta=0$ for $0\le r\le1$. For $r<1$ this is the mean value property of
$\operatorname{Re}\log(1-w)$, holomorphic on $\lvert w\rvert<1$. For $r=1$ it follows from Euler's $\int_0^\pi\log\sin\varphi\,d\varphi=-\pi\log2$, since
$\lvert1-e^{i\theta}\rvert=2\lvert\sin(\theta/2)\rvert$.
- If $\lvert y\rvert\ge1$, by symmetry $y=\cosh a$ with $a\ge0$. From $\lvert e^a-e^{i\theta}\rvert^2=2e^a(\cosh a-\cos\theta)$ we get
  $\log\lvert y-\cos\theta\rvert=a-\log2+2\log\lvert1-e^{-a}e^{i\theta}\rvert$. The integrand is even in $\theta$, so its mean over $[0,\pi]$ is its
  mean over $[0,2\pi]$, which gives $U^\lambda(y)=a-\log2+2I(e^{-a})=a-\log2$.
- If $\lvert y\rvert<1$, write $y=\cos a$ with $a\in(0,\pi)$. Then
  $\log\lvert\cos a-\cos\theta\rvert=\log\lvert2\sin\frac{\theta+a}2\rvert+\log\lvert2\sin\frac{\theta-a}2\rvert-\log2$. Substituting $\theta\mapsto-\theta$ in
  the second term, the mean over $[0,\pi]$ becomes $-\log2+\frac1\pi\int_{a-\pi}^{a+\pi}\log\lvert2\sin\frac\varphi2\rvert\,d\varphi=-\log2+2I(1)=-\log2$
  by $2\pi$-periodicity. $\square$

**Theorem 3.** [proved] Let $m\in(0,\frac12]$, $K:=[m^2,1]$, $K':=[1,m^{-2}]$. Let $\tilde\nu$ be the image of $\lambda_{K'}$ under
$w\mapsto1/w$, and put
$$\mu_m:=m\,\delta_0+\lambda_K-m\,\tilde\nu .$$
Then $\mu_m$ is a probability measure supported in $[0,1]$. For a suitable constant $C_m$, the function $u_m:=U^{\mu_m}+C_m$ satisfies
$u_m=0$ on $[m^2,1]$ and $u_m<0$ on $[0,m^2)$, and for every $t>0$
$$[0,\,m^2e^{-4-t/m}]\ \subset\ \{x\in[0,1]:u_m(x)\le-t\}\ \subset\ [0,\,\tfrac{16}3m^2e^{-t/m}].\tag{7.1}$$
Consequently, for every $c\in(0,1)$ and $\delta>0$, with $E_m:=\{u_m\le-\delta\}$:
- (a) $m^2e^{-4-\delta/m}\le\lvert E_m\rvert\le\frac{16}3m^2e^{-\delta/m}$ and $\lvert\{u_m\le-c\delta\}\rvert\le\frac{16}3e^{4c}\,m^{2(1-c)}\,\lvert E_m\rvert^c$;
- (b) if moreover $m(4+2\log\frac1m)\le\delta$, then
  $\lvert\{u_m\le-c\delta\}\rvert\le1200\,\big(\delta/\log(1/\lvert E_m\rvert)\big)^{2(1-c)}\lvert E_m\rvert^c$.

In particular, for all $c\in(0,1)$, $\delta>0$, $p<2(1-c)$ and $\kappa>0$, the bound
$\lvert\{u\le-c\delta\}\rvert\ge\kappa\lvert E\rvert^c(\log(e/\lvert E\rvert))^{-p}$ fails for $u=u_m$ with $m$ small. Indeed, the quotient of the two
sides is at most $1200\,\kappa^{-1}\delta^{2(1-c)}(\log(e/\lvert E_m\rvert))^p(\log(1/\lvert E_m\rvert))^{-2(1-c)}\to0$ as $m\to0$. The case
$p=1-c$ is the log-corrected form.

*Proof.* (1) *Positivity and mass.* For a Borel set $S\subset K$, substituting $w=1/x$,
$\tilde\nu(S)=\int_S\frac{dx}{x^2\,\pi\sqrt{(1/x-1)(m^{-2}-1/x)}}=\int_S\frac{m\,dx}{\pi x\sqrt{(x-m^2)(1-x)}}$, so
$d\tilde\nu/d\lambda_K=m/x$ on $K$. Thus $m\,d\tilde\nu/d\lambda_K=m^2/x\le1$ on $K$. So $\lambda_K-m\tilde\nu\ge0$, it has mass $1-m$, and
$\mu_m\ge0$ has mass $1$, supported in $\{0\}\cup K$.

(2) *The potential on $(0,1]$.* For $x\in(0,1]$ and $w\ge1$, $\log\lvert x-1/w\rvert=\log x+\log\lvert w-1/x\rvert-\log w$. Hence
$U^{\tilde\nu}(x)=\log x+U^{\lambda_{K'}}(1/x)-U^{\lambda_{K'}}(0)$, where all terms are finite by Fact E, and
$U^{\mu_m}(x)=U^{\lambda_K}(x)-m\,U^{\lambda_{K'}}(1/x)+m\,U^{\lambda_{K'}}(0)$. By Fact E,
$U^{\lambda_K}(x)=\log\frac{1-m^2}4+a(x)$ and $U^{\lambda_{K'}}(1/x)=\log\frac{m^{-2}-1}4+b(x)$, where
$$a(x)=\operatorname{arccosh}\max\Big\{1,\frac{1+m^2-2x}{1-m^2}\Big\},\qquad b(x)=\operatorname{arccosh}\max\{1,\lvert\tau'(x)\rvert\},\quad\tau'(x)=\frac{2m^2-x(1+m^2)}{x(1-m^2)} .$$
Here $\tau'(x)=\tau_{K'}(1/x)$, and for $x\in(0,1]$ the expression in $a$ is $\lvert\tau_K(x)\rvert$ whenever it exceeds $1$. With
$C_m:=-\log\frac{1-m^2}4+m\log\frac{m^{-2}-1}4-mU^{\lambda_{K'}}(0)$ we get $u_m(x)=a(x)-m\,b(x)$ for $x\in(0,1]$, and
$u_m(0)=-\infty$ because $\mu_m(\{0\})=m>0$. For $x\in K$ we have $\lvert\tau_K(x)\rvert\le1$ and $1/x\in K'$, so $a(x)=b(x)=0$ and $u_m=0$ on $K$.

(3) *$u_m<0$ on $(0,m^2)$.* Let $A:=\operatorname{arccosh}\frac{1+m^2}{1-m^2}$. The map $x\mapsto\alpha:=a(x)$ is a decreasing bijection of
$(0,m^2)$ onto $(0,A)$. From $\cosh\alpha=\frac{1+m^2-2x}{1-m^2}$, $\cosh A-1=\frac{2m^2}{1-m^2}$ and $1+\cosh A=\frac2{1-m^2}$:
$$\tau'(x)=\frac{\cosh A-1}{x}-\cosh A=\frac{(\cosh A-1)(1+\cosh A)}{\cosh A-\cosh\alpha}-\cosh A=\frac{\cosh A\cosh\alpha-1}{\cosh A-\cosh\alpha}.$$
With $S:=\sinh\frac{A+\alpha}2>\Delta:=\sinh\frac{A-\alpha}2>0$ we have $2S\Delta=\cosh A-\cosh\alpha$ and $S^2+\Delta^2=\cosh A\cosh\alpha-1$, so
$\tau'(x)=\frac12(S/\Delta+\Delta/S)=\cosh\log(S/\Delta)$ and $b(x)=\log(S/\Delta)$. Hence $u_m(x)=-f(\alpha)$ with
$f(\alpha):=m\log\frac{\sinh((A+\alpha)/2)}{\sinh((A-\alpha)/2)}-\alpha$. We have $f(0)=0$ and
$f'(\alpha)=\frac m2\big[\coth\frac{A+\alpha}2+\coth\frac{A-\alpha}2\big]-1$, so $f'(0)=m\coth\frac A2-1=0$, since
$\tanh^2\frac A2=\frac{\cosh A-1}{\cosh A+1}=m^2$. Moreover $f''(\alpha)=\frac m4\big[\operatorname{csch}^2\frac{A-\alpha}2-\operatorname{csch}^2\frac{A+\alpha}2\big]>0$
on $(0,A)$, because $\operatorname{csch}^2$ decreases on $(0,\infty)$. So $f'>0$ and $f>0$ on $(0,A)$, i.e. $u_m<0$ on $(0,m^2)$.
(The choice $x_0=m^2$ is forced in this family. Positivity of $\lambda_{[x_0,1]}-m\tilde\nu$ needs $m\le\sqrt{x_0}$, and $f'(0)=m/\sqrt{x_0}-1\ge0$
needs $m\ge\sqrt{x_0}$.)

(4) *Two-sided bounds.* For $x\in(0,m^2)$: $0<a(x)\le A$. Also $m^2/x<\tau'(x)<2m^2/(x(1-m^2))$; the lower bound holds because
$2m^2-x(1+m^2)>m^2(1-m^2)$. Since $\log Y\le\operatorname{arccosh}Y\le\log(2Y)$ for $Y\ge1$, we get
$\log(m^2/x)<b(x)<\log(4m^2/(x(1-m^2)))$. Moreover $e^A=\cosh A+\sinh A=\frac{1+m^2+2m}{1-m^2}=\frac{1+m}{1-m}$, so
$A=\log(1+\frac{2m}{1-m})\le\frac{2m}{1-m}\le4m$, and $\frac4{1-m^2}\le\frac{16}3$. Hence
$$m\log\frac x{m^2}-m\log\frac{16}3\ <\ u_m(x)\ <\ 4m+m\log\frac x{m^2}\qquad(0<x<m^2).$$
(5) *Sublevel sets.* If $0<x\le m^2e^{-4-t/m}$, then $x<m^2$ and $u_m(x)<4m-4m-t=-t$; also $u_m(0)=-\infty$. Conversely, if
$u_m(x)\le-t$, then $x<m^2$ (since $u_m=0$ on $K$), and for $x>0$ the lower bound gives $x<\frac{16}3m^2e^{-t/m}$. This is (7.1).

(6) *Consequences.* (a) follows from (7.1) with $t=\delta$ and $t=c\delta$:
$\lvert\{u_m\le-c\delta\}\rvert/\lvert E_m\rvert^c\le\frac{16}3m^2e^{-c\delta/m}\big/\big(m^{2c}e^{-4c-c\delta/m}\big)$. For (b): $\lvert E_m\rvert\ge m^2e^{-4-\delta/m}$ gives
$\log(1/\lvert E_m\rvert)\le\delta/m+4+2\log\frac1m\le2\delta/m$. Also $\lvert E_m\rvert<1$, since $\frac{16}3m^2\le\frac43$ and $\delta/m\ge4$. So
$m\le2\delta/\log(1/\lvert E_m\rvert)$, and $\frac{16}3e^{4c}m^{2(1-c)}\le\frac{16}3e^4\cdot4\,(\delta/\log(1/\lvert E_m\rvert))^{2(1-c)}$, with
$\frac{64}3e^4<1165$. The last assertion follows because $\lvert E_m\rvert\le\frac{16}3m^2e^{-\delta/m}\to0$ and (b) applies for small $m$. $\square$

*Remarks.* (i) The Riesz measure of $u_m$ lives on $[0,1]$ itself. Near $0$, $u_m(x)=m\log x+b_0+O(m)$ with background
$b_0=2m\log\frac1m+O(m)$, twice the background $A\approx m\log\frac1m$ in Theorem thm:bns. The endpoint allows this; see §8.
(ii) Numerically (§9) the ratio $\lvert\{u_m\le-c\delta\}\rvert/\lvert E_m\rvert^c$ equals $(4e^{-2}m^2)^{1-c}(1+o(1))$, and
ratio $\times(\log(1/\lvert E_m\rvert))^{2(1-c)}\to(2\delta/e)^{2(1-c)}$ **[numerical]**. In terms of $u_m=g_K-m\,G_K(\cdot,0)$, with $g_K$, $G_K$
the Green functions of $\widehat{\mathbb C}\setminus K$ with poles at $\infty$ and $0$, the formula $b(x)=\log(S/\Delta)$ is $G_K(x,0)$ and
$\tilde\nu$ is the harmonic measure of $\widehat{\mathbb C}\setminus K$ at $0$. The proof above does not use these identifications.

## 8. What remains open, and a plausible sharp form

**Combined picture.** Fix $c\in(0,1)$ and $\delta_0>0$, and let $\lvert E\rvert\to0$ with $\delta\ge\delta_0$. Theorem 1 gives
$\lvert\{u\le-c\delta\}\rvert\ge\lvert E\rvert^{c+o(1)}$ uniformly. Theorem 3 shows that the infimum of $\lvert\{u\le-c\delta\}\rvert$ over admissible $u$ is at
most $1200\,(\delta/\log(1/\lvert E\rvert))^{2(1-c)}\lvert E\rvert^c$ (for each fixed $\delta$, along a sequence $\lvert E\rvert\to0$).

**Question Q8 (sharp form).** [open] Is $\lvert\{u\le-c\delta\}\rvert\ge\kappa(c,\delta_0)\,\lvert E\rvert^c(\log(e/\lvert E\rvert))^{-2(1-c)}$ for $\delta\ge\delta_0$?

*Heuristic in favour.* [heuristic] (i) *Bernstein–Walsh for potentials.* If $u=U^\mu+C\le0$ on $[0,1]$ and $\mu(\mathbb C)\le1$, then
$u\le\mu(\mathbb C)\,g_{[0,1]}\le g_{[0,1]}$ on $\mathbb C$, where $g_{[0,1]}$ is the Green function of $\widehat{\mathbb C}\setminus[0,1]$ with pole at
$\infty$. The difference is subharmonic off $[0,1]$, bounded at $\infty$, with boundary $\limsup\le0$; apply the extended maximum
principle. This step is standard. (ii) If $\mu$ has an atom of mass $m$ at $x_1\in[0,1]$, write $u=m\log\lvert z-x_1\rvert+b$ with
$b$ subharmonic. For every $\rho$, $b(x_1)\le\frac1{2\pi}\int b(x_1+\rho e^{i\theta})d\theta\le\frac1{2\pi}\int g_{[0,1]}(x_1+\rho e^{i\theta})d\theta+m\log\frac1\rho$.
- At the endpoint $x_1=0$ the circle mean of $g_{[0,1]}$ is $\int_0^\rho\log\frac\rho x\,d\omega_{[0,1]}(x)\approx\frac4\pi\sqrt\rho$, and
  optimising ($\rho\asymp m^2$) gives $b(0)\le2m\log\frac1m+O(m)$, which Theorem 3 attains up to $O(m)$.
- At an interior point the circle mean is $O(\rho)$ and $b(x_1)\le m\log\frac1m+O(m)$, the order of Theorem thm:bns.

Near a single atom the ratio is about $e^{-(1-c)b(x_1)/m}$ with $m\asymp\delta/\log(1/\lvert E\rvert)$, which suggests exactly the exponent
$2(1-c)$. (iii) When $E$ contains an
interval $J$, a two-constants argument in $D(x_1,\rho)\setminus J$ with the majorant from (i) appears to give
$\lvert\{u\le-c\delta\}\rvert\gtrsim\lvert J\rvert^c\min\{1,\delta/\log(e/\lvert J\rvert)\}^{2(1-c)}$. This is not written out here.

**Smallest missing lemma for Q8 (general $E$).** A potential-theoretic replacement for the spreading lemma with the correct exponent:
for $E\subset I$ with $u\le-\delta$ on $E$, $u\le0$ on $[0,1]$, and $\lvert I\rvert\le\kappa\lvert E\rvert^c\min\{1,\delta/\log(e/\lvert E\rvert)\}^{2(1-c)}$,
conclude that $\{u\le-c\delta\}$ meets $I$ in a set of measure $\gtrsim\lvert I\rvert$. The BNS polynomial route loses the exponent
($\frac1{2-c}$ instead of $c$, then iteration and an $N^{-M}$ loss), so as it stands it does not reach Q8.

## 9. Numerics

All runs used `nice -n 10` on one core; code and outputs are in `code_B_N146/`.

- `endpoint_example.py` → `endpoint_example_out.txt` (mpmath, 60 digits). **[numerical]**
  - (1) The closed form $u_m=a-mb$ (stable form) agrees with a direct quadrature of $U^{\mu_m}$, normalised at an interior point of $K$,
    to $\le5\cdot10^{-61}$ at 12 points ($m=0.1,0.3$).
  - (2) $\max u_m<0$ on the grid $\{km^2/4000:1\le k\le3999\}$ for $m=0.2,0.05,0.01$; the maxima are
    $-5.4\cdot10^{-7}$, $-1.3\cdot10^{-7}$ and $-2.6\cdot10^{-8}$, attained next to $m^2$.
  - (3) For $c=\frac12,\frac14$ and $\delta=1,4$, and $m$ from $0.1$ down to $3\cdot10^{-4}$ (so $\log(1/\lvert E\rvert)$ up to $1.3\cdot10^4$):
    $R/(4e^{-2}m^2)^{1-c}\to1$; $R\cdot L^{1-c}\to0$ (e.g. $0.288\to0.0128$ for $c=\frac12,\delta=1$); and $R\cdot L^{2(1-c)}$ stabilises
    ($0.7395$ for $c=\frac12,\delta=1$, against the predicted limit $2/e=0.7358$; $2.947$ for $\delta=4$, against $8/e=2.943$).
- `theorem2_check.py` → `theorem2_check_out.txt` (numpy, Chebyshev basis). **[numerical]** This is the instance $c=\frac12$, $a=0.05$ of
  Theorem 2. A degree-$50$ interpolant has $\max\lvert p-g\rvert=0.043<c/8$; then $L=37.5$ and $\delta=1/(Ld)=5.3\cdot10^{-4}$. On a
  $4\cdot10^5$-point grid, $\max v=-0.21<0$, $\max_{[0,a]}v=-1.51<-1$ and $\min_{[2a,1]}v=-0.27>-c$. The measured values are
  $\lvert E\rvert\approx0.0707$ and $\lvert\{u\le-c\delta\}\rvert\approx0.0893$, both in $[a,2a]$. The zero-sum representation of $u$ agrees with
  $\frac1d\log\lvert F/L\rvert$ to $3\cdot10^{-15}$.

## 10. Claims ledger

| # | Claim | Tag | Where |
|---|---|---|---|
| 1 | Normalisation: $U^\mu=\int\log\lvert z-\zeta\rvert\,d\mu$, Riesz measure $(2\pi)^{-1}\Delta u$; $E=\{u\le-\delta\}$; BNS's $\mathcal E_P(\delta)$ transfers via $Q(y)=P(\frac{1+y}2)$, $\lvert\mathcal E_Q\rvert=2\lvert\{w\le-\delta\}\rvert$ | [proved] | §2, §5 Step 4 |
| 2 | Openness re-check: no newer resolution found | [checked] | §1 |
| 3 | Remez-type bound with $A=2e$; Markov-type bound with $B=2e^2$ | [proved] | Lemmas 3.1, 3.2 |
| 4 | Spreading lemma with degree-free $\kappa$ | [proved] | Lemma 3.3 |
| 5 | One-step comparison $\lvert\mathcal E(c\delta)\rvert\ge N^{-1}\lvert\mathcal E(\delta)\rvert^q$, $q>\frac1{2-c}$, degree-free $N$ | [proved] | Lemma 3.4 |
| 6 | Comparison lemma $\lvert\mathcal E(t\delta)\rvert\ge\lvert\mathcal E(\delta)\rvert^{t+\gamma}$ for $\lvert\mathcal E(\delta)\rvert\le\kappa_1(t,\gamma,\delta_0)$, degree-free | [proved] | Lemma 3.5 |
| 7 | BNS's threshold in their comparison lemma does not depend on the degree (checked against their source) | [checked] | §3 |
| 8 | usc, $L^1$, attained maximum; max is ess sup; atomisation; descent; $L^1$ convergence | [proved] | Lemmas 4.1–4.5 |
| 9 | **Theorem 1**: $\lvert\{u\le-c\delta\}\rvert\ge\lvert E\rvert^{c+\varepsilon}$ for $\delta\ge\delta_0$, $0<\lvert E\rvert\le s_0=\min\{\kappa_1/6,2^{-3/\varepsilon}\}$ | [proved] | §5 |
| 10 | Corollary 5.2: same for any measurable $E'\subset\{u\le-\delta\}$ with $0<\lvert E'\rvert\le s_0^{1/(c+\varepsilon)}$ | [proved] | §5 |
| 11 | Explicit $s_0$ of order $\exp(-C(c)\varepsilon^{-4}\log(e/(\varepsilon\delta_0)))$ | [heuristic] | Remark 5.1(c) |
| 12 | **Theorem 2**: the dependence of $s_0$ on $\delta_0$ is necessary; examples with $a\le\lvert E\rvert\le\lvert\{u\le-c\delta\}\rvert\le2a$ | [proved] | §6 |
| 13 | Fact E (equilibrium potential of a segment at real points) | [proved] | §7 |
| 14 | **Theorem 3**: endpoint example with $\lvert\{u\le-c\delta\}\rvert\le1200(\delta/\log(1/\lvert E\rvert))^{2(1-c)}\lvert E\rvert^c$; the log-corrected form $\kappa\lvert E\rvert^c(\log(e/\lvert E\rvert))^{c-1}$, and every exponent $p<2(1-c)$, is false | [proved] | §7 |
| 15 | Asymptotics of the ratio in Theorem 3: $(4e^{-2}m^2)^{1-c}(1+o(1))$ | [numerical] | §9 |
| 16 | Bernstein–Walsh majorant $u\le g_{[0,1]}$ | standard; not used in any proof | §8 |
| 17 | Endpoint and interior circle-mean bounds on the background; interval two-constants bound | [heuristic] | §8 |
| 18 | Sharp form Q8 with exponent $2(1-c)$ | [open] | §8 |
| 19 | Theorem 2 instance $c=\frac12$, $a=0.05$ | [numerical] | §9 |

No claim is tagged [failed]. Theorem 1 answers the question as posed; Theorems 2 and 3 settle the two side questions (the
$\delta_0$ dependence and the log-corrected form). The remaining gap is Q8: closing the window between Theorem 1's
$\lvert E\rvert^{c+o(1)}$ and the upper bound $(\delta/\log(1/\lvert E\rvert))^{2(1-c)}\lvert E\rvert^c$ from Theorem 3.
