# Hostile audit A of `constructor_A.md` (Theorem B1, P134-Q3)

## Verdict: **VALID**

Theorem B1 and its proof (§§1–4 of `constructor_A.md`) are correct as written. I found no false inequality, no gap in the
regularity or limit arguments, no quantifier problem in the global Lipschitz bound, and no mismatch with the hypotheses of the
source or of the cited theorem. B1 answers P134-Q3 as posed, and the answer is affirmative: backward uniqueness of small
$L^\infty(0,+\infty)$ solutions **can fail** for $\mathcal G$ Lipschitz with arbitrarily small Lipschitz constant and $\mathcal G(0)=0$.

The secondary claims (Props N, V, H, Lemma S, and the "routine" claims of §5.1–§5.5) were also checked and are correct. Missing
Lemma C1 is correctly tagged [open]. Three cosmetic corrections are listed in §7. None of them touches the proof.

* Audited version: `constructor_A.md`, 495 lines, sha256 prefix `686636b36dc0c0bc`, last changed in commit `6a693e2`
  (2026-12-06 06:15 UTC). Source: `data/src/P134/main.tex`.
* Independent code (evidence only): `scratch_audit/audit_sym.py`, `audit_profile.py`, `audit_curve.py`, `audit_props.py`,
  with outputs `*.out` next to them. None of it reuses the constructor's scripts.

---

## 1. What the source actually requires (checked in the TeX)

* Equation (1.1) (`maineq`, l. 432–434): $(d/dt)(Ax)=-x+\mathcal G(x)$, where $\mathbb H$ is a separable Hilbert space and $A$ is a
  constant, bounded, self-adjoint operator (l. 435).
* **Weak $L^2_{loc}$ solution** (l. 442–443): $x\in L^2_{loc}(0,+\infty)$ and $Ax\in H^1_{loc}(0,+\infty)$, with (1.1) holding in
  $L^2_{loc}(0,+\infty)$. No continuity of $x$ is required and there is no condition at $t=0$.
* **The question** (l. 1790–1796). Forward uniqueness of small $L^\infty(0,+\infty)$ solutions is asserted "for $\mathcal G$ Lipschitz
  with small Lipschitz norm". Q3 asks "whether backward uniqueness of small $L^\infty(0,+\infty)$ solutions can fail for the same class
  of Lipschitz $\mathcal G$ with small Lipschitz norm". So the class is Lipschitz maps $\mathbb H\to\mathbb H$ with small constant, with
  **no smoothness**. $\mathcal G(0)=0$ is part of (1.2) (l. 438); B1 satisfies it in any case. Backward uniqueness means
  (l. 1785–1786) that $L^\infty(0,+\infty)$ solutions agreeing on $t\ge t'>0$ must agree on $t>0$. "Can fail" is existential in
  $(\mathbb H,A,\mathcal G)$.
* **Smallness.** For globally Lipschitz $\mathcal G$ with $\mathcal G(0)=0$, smallness carries no information:
  $\mathcal G_c(z):=c^{-1}\mathcal G(cz)$ has the same Lipschitz constant, and $x/c$ solves (1.1) for $\mathcal G_c$. B1 gives every
  $\varepsilon>0$ anyway.
* **Case of interest** (l. 447–448): $A$ one-to-one but not boundedly invertible.

The precise formulation in NOTE §2 matches the source. B1 meets every item.

---

## 2. Line-by-line check of the proof of B1

### 2.1 Operator (§3.1)
$A=\mathrm{diag}(q^n)$ with $q=1-\gamma_0/8\in[7/8,1)$. It is bounded and self-adjoint, $\|A\|=1$, positive, injective, and compact
(diagonal entries tend to $0$). It is not boundedly invertible, since $\|Ae_n\|=q^n\to0$. ✓

### 2.2 Profile and Lemma P (§3.2)
With $L=\pi^2/(4k)$ we get $\eta=k\sin(\pi\ell/L)\in[0,k]$ and $|\eta'|=(k\pi/L)|\cos(\pi\ell/L)|\le4k^2/\pi$. Also
$\sigma=\tfrac12\sin2\phi\in[0,\tfrac12]$, $\sigma'=\eta\cos2\phi$, $a'=-2k\sigma\eta$ and $a\in[q,1]$ (all checked by sympy).
* (P1): at $\ell=0$ and $\ell=L$ we have $\sigma=\eta=0$. ✓
* (P2): the step $k\sigma+q\eta\le k\sigma+\eta$ uses $\eta\ge0$ and $q\le1$. Then $k\sigma+\eta\le3k/2$ and $a\ge7/8$. ✓
* (P3): the formulas for $F_i'$ were re-derived (and checked symbolically for a generic $\phi$). The bounds are
  $|F_i|\le3k/2$, $|F_i'|\le(\tfrac32+1+\tfrac4\pi)k^2=3.773k^2\le\tfrac{23}6k^2$, and $|a'|\le k^2$. The quotient rule with
  $1/a\le8/7$, $1/a^2\le64/49$ and $k\le1/8$ gives $\tfrac{92}{21}+\tfrac{12}{49}=\tfrac{680}{147}$. Finally
  $\tfrac{680\sqrt2}{1176}=0.81774<0.818$. ✓
* (P4): $12/7+0.818=2.532\le3$. ✓  (P5): $\|P(L/2)\|^2\ge\frac12(\frac{3k}2)^2\ge(\frac k2)^2$. ✓
* Numerically, at $k=1/8$: $\sup\|P\|=1.550k$, $\sup\|P'\|=0.229k$, $\sup\|P-P'\|=1.591k$ and $\|P(L/2)\|=1.535k$. All of these
  tend to $1.5k$ (and $\|P'\|\to0$) as $k\to0$, and the maximum over $k\in[0.005,0.125]$ of $\sup\|P-P'\|/k$ is $1.591$. The margin
  against the bound $3k$ is about a factor of 2.

### 2.3 Lemmas E and I (§3.3)
* At each node, both one-sided formulas give $E=e_{n+1}$ and $\dot E=\eta E^\perp=0$, since $\eta(0)=\eta(L)=0$. So
  $E\in C^1([0,\infty);H)$ by (F3), with $\|\dot E\|=\eta\le k$. $\Gamma$ is continuous because $P(0)=P(L)=0$. ✓
* Identity (3.2), $\Gamma=E-A(E-\dot E)/\langle AE,E\rangle$, and $\langle AE,E\rangle=q^na$ were verified by hand and by sympy for a
  **generic** profile $\phi$, so they do not depend on the cosine choice. ✓

### 2.4 Lemma T: the time change $dt=\langle A\hat x,\hat x\rangle\,d\Theta$ (§3.4). Is $t'$ finite?
* $\dot\tau=\langle AE,E\rangle$ is continuous and lies in $[q^{n+1},q^n]$ on $J_n$, so $\dot\tau>0$ everywhere.
* $\int_0^L\sin^2\phi=L/2$ follows from $\phi(L-\ell)=\frac\pi2-\phi(\ell)$, which was checked. Hence epoch $n$ lasts $q^nT$ and
  $t'=T/k=\frac{16\pi^2}{\gamma_0^2}(1-\frac{\gamma_0}{16})<\infty$, which is $15\pi^2\approx148.04$ for $\gamma_0=1$.
* $\Theta(\cdot):[0,t')\to[0,\infty)$ is a $C^1$ bijection with $\Theta(t)\to\infty$ as $t\uparrow t'$. ✓
* Independent check: I computed the epoch durations by quadrature of $\langle AE,E\rangle$ formed from the vectors. They match $q^nT$
  to relative error $10^{-40}$, and $t'$ is reproduced to $10^{-36}$ (`audit_curve.py`, part A).

### 2.5 Lemma 4.1: definition of $x$, continuity at $t'$, injectivity, regularity, the equation (§4.1)
* (a), (b): By the chain rule, $g=A\dot x+x=\varepsilon e^{-\Theta}\Gamma$. Independent check: $g:=\frac{d}{dt}(Ax)+x$ was computed by
  40-digit central differences **in real time $t$**, with $\Theta(t)$ obtained by inverting $\tau$. It agrees with
  $\varepsilon e^{-\Theta}\Gamma$ to relative error $\le1.1\times10^{-21}$ over epochs $0$–$60$ (part B).
* (c): $\|x(t)\|=\varepsilon e^{-\Theta(t)}$ is strictly decreasing and tends to $0$ as $t\uparrow t'$. So **$x$ is continuous at $t'$**
  (yes), and **$x|_{[0,t']}$ is injective** (yes). Injectivity is not even needed: Lemma R derives well-definedness from (R).
* (e): **$Ax\in C^1([0,\infty))$.** The left derivative at $t'$ is $0$. The key step is
  $\sup_{[t,t')}\|(Ax)'\|\le(1+\frac{12}7k)\|x(t)\|$, which correctly uses the monotonicity of $\|x\|$. The right derivative is $0$,
  and $(Ax)'=g-x\to0$. ✓
* (f): **$x\in C^1([0,\infty))$** as well. On epoch $n$, $\|\dot x\|\le\varepsilon\sqrt{1+k^2}\,q^{-1}(e^{-L}/q)^n$, and
  $e^{-L}\le e^{-2\pi^2}=2.7\times10^{-9}<7/8$. ✓ This is more than the source requires.
* So $\frac{d}{dt}(Ax)=-x+\mathcal G(x)$ holds classically at every $t\ge0$ once $\mathcal G(x(t)):=g(t)$, and hence in $L^2_{loc}$.

### 2.6 Proposition L: the GLOBAL Lipschitz bound (§4.2)
* **Step 1.** $G$ is continuous on $[0,\infty)$ and $C^1$ on each closed $J_n$ (one-sided at the ends), with
  $\dot G=\varepsilon e^{-\Theta}(\dot\Gamma-\Gamma)$. By (P4), $\|\dot G\|\le3k\varepsilon e^{-\Theta}=3k\,|\frac{d}{d\Theta}\|y\||$.
  (F1) applies on $[\Theta_1,\Theta_2]$, which contains finitely many nodes. The right-hand side of (4.1) is
  $3k(\|y(\Theta_1)\|-\|y(\Theta_2)\|)$, a difference of **norms**. ✓
* **Step 2** is the triangle inequality $\|y(\Theta_1)-y(\Theta_2)\|\ge\|y(\Theta_1)\|-\|y(\Theta_2)\|$. **This is exactly what is used,
  and it suffices.** Step 1 integrates $\|\dot G\|$ against the radial speed, and $\|y\|$ is strictly monotone in $\Theta$. So no
  chord–arc constant is needed, two distinct points of the curve always have distinct norms (so the curve never "comes back"), and
  the bound does not degrade with the number of epochs between $s$ and $t$. Both sides scale like $\varepsilon e^{-\Theta}$, and the
  time change cancels from the ratio.
* **Step 3.** The cases cover everything:
  - A1/A2: any $s<t<t'$, the same epoch or arbitrarily many epochs apart.
  - B: $s<t'\le t$. Here $\|g(s)\|\le\frac{12}7k\|x(s)\|\le3k\|x(s)-0\|$.
  - C: $t'\le s<t$, trivial.
  The pair with $t=t'$ falls under B. ✓
* **Real-time form.** $\|\frac{dg}{dt}\|=\|\dot G\|\frac{d\Theta}{dt}\le3k\varepsilon e^{-\Theta}\frac{d\Theta}{dt}=3k(-\frac{d}{dt}\|x\|)$
  away from node times, and one-sided at them. Checked by real-time finite differences: the maximum ratio is $1.588k$ (part D). ✓
* **Numerics** (parts C and E). The ratio $\|g(s)-g(t)\|/\|x(s)-x(t)\|$ was evaluated over about $2.4\times10^6$ random pairs for each
  of $\gamma_0=1,\,0.5,\,0.1,\,0.01$:
  - pair types: same epoch with tiny gaps, gaps up to $60$ epochs, pairs straddling a node, and pairs with $x(t)=0$;
  - maximum ratio: $1.5794k$, $1.5272k$, $1.5036k$ and $1.5003k$ respectively;
  - 300 adversarial Nelder–Mead runs found at most $1.5797k$;
  - 220 pairs computed purely from real-time finite differences, with no closed forms at all, gave at most $1.579k$.
  The proof's own method gives the sharp bound $\sup\|P-P'\|=1.591k$, which is consistent with all of these. The bound used is $3k$.

### 2.7 Lemma R and the Kirszbraun–Valentine theorem (§2.1–2.2, §4.3)
* **Theorem KV, as quoted, is correct.** Let $H_1,H_2$ be Hilbert spaces of any dimension, $S\subseteq H_1$ an arbitrary subset, and
  $f:S\to H_2$ $\Lambda$-Lipschitz. Then $f$ has an extension to all of $H_1$ with the **same** constant. This is Kirszbraun (1934)
  for $\mathbb R^n$ and Valentine, Amer. J. Math. 67 (1945) 83–93, for Hilbert spaces; I confirmed the statement in the standard
  references. No closedness, convexity or measurability of $S$ is needed, and for separable $H_1$ no form of choice is needed.
  For complex $\mathbb H$, Remark (b) (realification, same norm) is correct.
* **Application.** $S=x([0,\infty))=\{y(\Theta)\}\cup\{0\}$. By (R), $\mathcal G_0(x(t)):=g(t)$ is well defined and $3k$-Lipschitz.
  $\mathcal G_0(0)=g(t')=(Ax)'(t')+x(t')=0$, so $\mathcal G:H\to H$ has $\mathrm{Lip}\le3k$ and **$\mathcal G(0)=0$**. ✓
* **Weak solution.** $x$ is continuous, hence strongly measurable and bounded, so $x\in L^2_{loc}$. $Ax\in C^1$, so
  $Ax\in H^1_{loc}$ with weak derivative equal to the classical one. $t\mapsto\mathcal G(x(t))$ is continuous. And $x_2\equiv0$ is a
  solution because $\mathcal G(0)=0$. ✓

### 2.8 Constants and smallness
* $\mathrm{Lip}(\mathcal G)\le3k=\frac38\gamma_0\le\frac38\gamma<\gamma$. ✓ For $\gamma\le\frac23$ this is $\le\frac14$, the constant
  of (1.2). For $\gamma>1$ the argument uses $\gamma_0=1$.
* $\sup_t\|x(t)\|=\|x(0)\|=\varepsilon$, for arbitrary $\varepsilon>0$. ✓
* $x_1=x$ and $x_2=0$ coincide on $[t',\infty)$ and differ at **every** $t\in[0,t')$. ✓

---

## 3. Does B1 answer P134-Q3 as posed?

**Yes.** The class (Lipschitz with small constant, $\mathcal G(0)=0$), the solution notion (weak $L^2_{loc}$, in fact classical
$C^1$), smallness in $L^\infty(0,+\infty)$, the operator class (injective, not boundedly invertible) and the notion of backward
uniqueness all match §1.

**Consistency with the paper's forward-uniqueness claim** (this $\mathcal G$ is in the class where forward uniqueness holds). Since
$\mathrm{Lip}(\mathcal G)<1$, the step-1 energy argument applies to $e=x_1-x_2$. It gives that $\langle Ae,e\rangle$ is $\ge0$ and
nonincreasing. In the example, $\langle Ax,x\rangle=\varepsilon^2e^{-2\Theta}q^na$ decreases and reaches $0$ exactly at $t'$, and
after that the two solutions agree. So there is no contradiction. The example shows that the energy $\langle Ae,e\rangle$ can hit
$0$ in finite time, which is precisely what backward uniqueness would have to rule out. The energy identity
$\frac{d}{dt}\langle Ax,x\rangle=-2\|x\|^2+2\langle g,x\rangle$ was verified symbolically.

**Sanity check against known backward-uniqueness theory** [heuristic, not used in the proof]. Written as
$\dot x=-A^{-1}x+A^{-1}\mathcal G(x)$, the perturbation is not controlled by the generator. In the example,
$\|A^{-1/2}g\|/\|A^{1/2}x\|\sim kq^{-n}\to\infty$, and the frequency $\|x\|^2/\langle Ax,x\rangle=1/(q^na)$ blows up as $t\uparrow t'$.
So log-convexity arguments of Agmon–Nirenberg type do not apply, as they must not.

**Scope remarks.** These are not defects; they mark where B1 stops.
1. Q3 is existential in $(\mathbb H,A,\mathcal G)$, and B1 answers it at that level. B1 does **not** show failure for a *prescribed*
   $A$. The mechanism needs eigenvalue ratios $1-k$ with $k=\gamma_0/8$, so it does not apply with small $\gamma$ to, for example,
   $A=\mathrm{diag}(2^{-n})$ (lacunary spectrum), and it is not written for the Boltzmann-type $A$, which has continuous spectrum and
   is indefinite.
2. $A$ depends on $\gamma$. One $A$ serving every $\gamma$ is obtained by a direct sum $\bigoplus_j\mathrm{diag}((1-2^{-j}/8)^n)$,
   placing the curve in a block with $2^{-j}\le\gamma_0$ and extending by KV on the whole space. This is a remark, not needed.
3. Q2 (smooth $\mathcal G$, the hypotheses of Theorem `mainthm`) is untouched, as the constructor states. Prop H shows that this
   family of spirals cannot reach it.

---

## 4. Secondary claims (§5)

* **Prop N** (no extension is differentiable at $0$) is correct. The nodes force $\|Me_n\|\to0$, while at the midpoints
  $\|\mathcal F(w_n)\|/\|w_n\|=\|P(L/2)\|\approx1.535k\ge k/2$.
* **Non-$C^1$ at the nodes** is correct. The one-sided derivatives of $G$ are $\frac{\pi^3}{4qL^2}\varepsilon e^{-\Theta}e_n$ and
  $\frac{q\pi^3}{4L^2}\varepsilon e^{-\Theta}e_{n+2}$, confirmed symbolically and numerically.
* **$x\in C^1\setminus C^2$** is correct: the jump of $\ddot x$ is $\propto(e_{n+2}-e_n)$.
* **Prop V** is correct.
  - (i) $\alpha_n\le(N_0/(n+N_0))^3$ holds (checked for $n<2\cdot10^6$). $t'\approx4073$ for $\gamma=1$, against the stated bound
    $4293$.
  - (ii) The tail constants are $3k_N$ (numerically $1.51k_N$). The gluing constant $3+6+12=21$ is right, and
    $r_{N+1}/r_N\le2\times10^{-26}\le\frac12$.
  - (6) The modulus constant is $18\pi/\sqrt{12}=16.32\le17$, which uses $\sum_{j\le N}(j+N_0)\le(N+N_0)^2$ (true).
* **Lemma S** is correct. $\theta\mapsto\|(1-\theta)z+\theta w\|$ is convex, so it has two monotone pieces that meet finitely many
  annuli. Segments through $0$ are handled by continuity at $0$, using $\|z\|+\|w\|=\|z-w\|$.
* **Prop H** is correct. Steps 0–5 were checked. Step 1 needs $\eta\ge0$, which holds because $\phi_n$ is nondecreasing. The dyadic
  splitting in Step 5 is right. Consequences (a)–(c) follow. The claimed sharpness of the exponent $\tfrac12$ via Prop V is
  consistent: the cosine profile is of type $\mathcal C$.
* **§5.5.** The flat profile does make $G$ $C^\infty$ in $\Theta$: $k\sigma+\eta$ is flat at the ends. The "no 1-homogeneous
  extension" bound $q\eta/\phi\ge q/\ell$ is correct. **C1** is correctly tagged [open].

---

## 5. Independent computations (`scratch_audit/`, evidence only)

| Script | What it checks | Result |
|---|---|---|
| `audit_sym.py` | (3.2) and $g=\varepsilon e^{-\Theta}\Gamma$ from the definitions, for a generic $\phi$; $F_i'$, $a'$, $\sigma'$; polar form; energy identity; node derivatives; $t'$; all arithmetic constants | all residuals $0$; constants as claimed |
| `audit_profile.py` | (P1)–(P5) from the definition of $\Gamma$ with numerical derivatives (30 digits), for $k\in[10^{-5},1/8]$; $\int\sin^2\phi=L/2$ | $\sup\|P-P'\|\le1.591k$; (P2) $1.550k$; (P3) $0.229k$; (P5) $1.535k$ |
| `audit_curve.py` | real-time $x(t)$; epoch lengths by quadrature; $g$ by real-time finite differences (epochs $0$–$60$); Lipschitz ratio over $\sim10^7$ pairs plus adversarial search; $\|g'\|\le3k(-\|x\|')$; pure finite-difference ratios | $t'$ to $10^{-36}$; $g$ to $10^{-21}$; max ratio $1.5797k$; derivative ratio $1.588k$ |
| `audit_props.py` | Prop N midpoints; Prop V $t'$, $\alpha_n$, tail constants, modulus | as in §4 |

---

## 6. Attacks attempted (all failed)

1. Breaking finiteness or continuity at $t'$: the epoch sum is geometric and $\|x\|=\varepsilon e^{-\Theta}\to0$.
2. Making $Ax$ fail to be $C^1$ at $t'$, or at the nodes where $E$ switches planes: $\dot E$ vanishes on both sides of each node.
3. Separating the formula $g=\varepsilon e^{-\Theta}\Gamma$ from the true $(Ax)'+x$: no discrepancy beyond $10^{-21}$, even 60 epochs
   in, where $\|x\|\sim e^{-1180}$.
4. Pairs that are close in $H$ but far apart in time. These would be the danger for a chord–arc argument, but they are impossible
   here, since the norm is strictly monotone. Far-apart epochs, node-straddling pairs, and pairs with $0$ were tested anyway.
5. The worst $k$ in $(0,1/8]$, where the margin is smallest: $k=1/8$ gives $1.591k$ against $3k$.
6. Hypothesis mismatches: KV in Hilbert-to-Hilbert form with the same constant; $\mathcal G(0)=0$; $A$ injective but not boundedly
   invertible; the exact weak-solution definition; the paper's class for Q3; real versus complex scalars; $\gamma>1$.
7. Hidden conflict with the paper's forward-uniqueness argument or Theorem `mainthm`: none. $\mathcal G$ is not smooth, which Prop N
   makes explicit.

---

## 7. Issues found (none affects validity)

* **(I1) Numbering, cosmetic.** In the source, remarks share the theorem counter: `\br` is `\begin{remark}` (l. 80), and
  `\newtheorem{remark}[theorem]{Remark}` is at l. 187. So `Brmk` is Remark 1.1, `gammarmk` is Remark 1.2, and **`mainthm` is
  Theorem 1.3**. `constructor_A.md` calls `mainthm` "Theorem 1.1" throughout, and calls `gammarmk` "Remark 1.3" (in the §5.1 table).
  *Fix:* replace "Theorem 1.1" by "Theorem 1.3 (`mainthm`)" and "Remark 1.3" by "Remark 1.2 (`gammarmk`)". The labels and line
  numbers already given make every reference unambiguous.
* **(I2) The finite-dimensional side remark in §5.1 is under-justified.** "Finite dimensions are impossible (an injective $A$ is
  invertible, so (1.1) is a Lipschitz ODE)" covers only injective $A$. *Fix:* add one sentence for non-injective $A$. With
  $K=\ker A$ and $R=K^\perp$, the $K$-component of (1.1) reads $v=P_K\mathcal G(u+v)$. For $\mathrm{Lip}(\mathcal G)<1$ this has a
  unique solution $v=h(u)$ with $h$ Lipschitz, and the $R$-component is then a Lipschitz ODE in $u$. Alternatively, restrict the
  sentence to injective $A$. B1 does not use this remark.
* **(I3) For the coordinator, not the constructor.** NOTE §6 says "Finite-dimensional examples are impossible (paper's remark)". A
  search of the TeX finds no such remark; the only finite-dimensional mention is expository (l. 528). The statement is true by (I2),
  but the attribution should be dropped.
* **Optional sharpening.** The proof's own method gives $\mathrm{Lip}(\mathcal G)\le\sup_\ell\|P-P'\|\approx1.591k\approx0.199\gamma_0$
  [numerical]. The written bound $3k$ is rigorous and sufficient.
