# Hostile audit (with literature duty) — target `cww-constant`, Constructor A

Audited: `constructor_A.md` and `code_A/`. Checksums match the constructor's table:

| File | md5 |
|---|---|
| `rf2f.npz` | `d6f7827b034731367122892a8431c7b4` |
| `lower_rigorous.py` | `5fd3ea0e1392cd94da8e2900f91743c4` |
| `check_lower.py` | `a6283a323bca1440812f804141a24752` |
| `upper_verify.py` | `b940ba10e83caf8888a4c4171d108ffa` |

Source: Nazarov–Vasyunin–Volberg, arXiv:2204.01336 (`data/src/P135/ChWW.tex`; section numbers below refer to that file).
The auditor's own code is in `/tmp/audit_cww/`, not in the repository (§10). It is an independent re-implementation, not a rerun.

## 0. Verdicts

| # | Claim | Verdict | Novelty |
|---|---|---|---|
| 1 | $c\ge 1.286112477243$ (computer-assisted; uses only non-computer-assisted results of the paper) | **VALID** (one citation fix, I1) | **New.** The best previous rigorous bound was the elementary $1/(2\Phi(1))=1.257261$. |
| 2 | $c\le 1.286114748407$, conditional on P5: $\mathbb B=1-\mathcal A^{-1}$ on $[0,1]$ | **VALID as a conditional theorem** | **New.** Previous bounds: $1/(4\Phi(\sqrt3))=2.395632$ (elementary) and $e^{-3/2}/\Phi(\sqrt3)=2.138151$ (via the Chang–Wilson–Wolff bound). |
| 3 | $W\le\mathbb B\le W((1-2^{-21})\,\cdot)$ on $\mathbb R$; hence $0\le\mathbb B-W\le 3.72\cdot10^{-7}$ | **VALID.** The right inequality is conditional on P5, as tagged. | **New** (first quantitative description of $\mathbb B$ on $(1,\sqrt3)$). |
| 4 | $\mathbb B$ is not $\alpha\Phi+\beta$ on any open subinterval of $(0,\sqrt3)$; so $\mathbb B/\Phi$ is strictly increasing on $(-\infty,\sqrt3]$ and $\sqrt3$ is sharp | **VALID** | **New as a stated result, but elementary**: a localization of the $\tau^3$-coefficient computation in §2.6. |
| 5 | $\mathbb B(x)\le e^{-x^2/2}$ | **VALID** | **NOT NEW.** This is Chang–Wilson–Wolff (1985), Theorem 3.1 with $d=1$: the "estimate following from the Chang–Wilson–Wolff theorem" in the paper's abstract. |

Net result:

- $1.286112477243\le c\le 1.286114748407$, the upper bound conditional on P5;
- equivalently $\mathbb B(\sqrt3)\in[0.1342143200,\ 0.1342145571]$.

I found no mathematical error. The issues are wording or cosmetic (§8).

Status of P5: the paper proves the "$\le$" half by exact computer algebra (rational-polynomial positivity tests). A 2026 note gives hand proofs of three of the four computer-assisted inequalities. **Only the §4.5 inequality (Case 3 of §2.7) remains computer-assisted.** Level 5 is a hand computation in the paper itself.

## 1. Definitions and normalisation (checked against the TeX)

- **Definition of 𝔹.** $\mathbb B(x)=\sup\{\mu\{f\ge x\}:\int_I f=0,\ \|Sf\|_\infty\le1\}$, with $I=[0,1]$, the dyadic Haar system, and $Sf=(\sum a_J^2\chi_J)^{1/2}$ (Level 1).
- **Normalisation of Φ.** $\Phi(x)=\int_x^\infty e^{-y^2/2}\,dy$ is **unnormalised**, so $\Phi(0)=\sqrt{\pi/2}$ (Level 0 list; Level 1).
  - The code uses $\sqrt{\pi/2}\,\mathrm{erfc}(x/\sqrt2)$, which is correct.
  - I cross-checked arb against mpmath (relative difference $4\cdot10^{-50}$).
- **Definition of c.** "Now let $c=\mathbb B(\sqrt3)/\Phi(\sqrt3)$" (§2.6). So $c=\mathbb B(\sqrt3)/\Phi(\sqrt3)$ exactly, with $\Phi(\sqrt3)=0.10435659587\ldots$. The constructor uses the same definition.
- **Elementary range.**
  - Lower: $c\ge\mathbb B(1)/\Phi(1)=1/(2\Phi(1))=1.2572615$, from §2.4 monotonicity of $\mathbb B/\Phi$ and $\mathbb B(1)=\frac12$.
  - Upper: $c\le 1/(4\Phi(\sqrt3))=2.3956320$, from $\mathbb B\le 1/(1+x^2)$.
- **Final numbers, recomputed independently** with mpmath at 50 digits from the stored node value (`final_numbers.py`):
  - $c_W=w(x_v)/\Phi(x_v)=1.2861124772433293568$ at $x_v=1.7310625$;
  - $c_W\,\Phi((1-2^{-21})\sqrt3)/\Phi(\sqrt3)=1.2861147484065880$;
  - both stated 12-digit numbers are correctly rounded outward. The enclosure width is $2.27\cdot10^{-6}$.

## 2. The characterisation of 𝔹 actually used

**Bellman inequality (§2.3).** For every $x$ and $|\tau|<1$:
$$\mathbb B(x)\ge\tfrac12[\mathbb B(X(x,\tau))+\mathbb B(X(x,-\tau))],\qquad X(x,\tau)=\frac{x+\tau}{\sqrt{1-\tau^2}}.$$
Equivalently, $B(x)\ge\frac12[B(x_-)+B(x_+)]$ whenever $x=M[x_-,x_+]=\frac{x_-+x_+}{\sqrt{4+(x_+-x_-)^2}}$. I checked the triple identity symbolically.

**Supersolutions (§2.3, verbatim).** "We shall call every non-increasing non-negative continuous function $B$ satisfying the Bellman inequality and the condition $B(x)=1$ for $x\le0$ a supersolution. Our next claim is that $\mathbb B$ is just the least supersolution."

**Why a supersolution bounds 𝔹 from above.** Use induction on the top Haar level of a finite sum $f$ with $\|Sf\|_\infty<1$. Write $f=\tau h_I+\sqrt{1-\tau^2}\,(f_\pm\text{ on }I_\pm)$. Then
$$\mu\{f\ge x\}=\tfrac12[\mu\{f_-\ge X(x,\tau)\}+\mu\{f_+\ge X(x,-\tau)\}]\le\tfrac12[U(X(x,\tau))+U(X(x,-\tau))]\le U(x).$$
§2.2 then shows that such $f$ suffice in the supremum: continuity of $\mathbb B$, partial sums, and the factor $1-\frac1n$.

Remarks:
- The induction uses only $U\ge0$, $U\ge1$ on $(-\infty,0]$ and the Bellman inequality. Continuity of $U$ is not used.
- The paper's line has $\pm$ swapped in $X(x,\mp\tau)$; this is harmless by symmetry.
- **Dilation trick.** The constructor applies the induction to $U=W(\lambda\,\cdot)$, which is continuous anyway.

**Why a "lower solution" bounds 𝔹 from below.** No comparison principle is needed. Every certificate step is a valid deduction from properties that the true $\mathbb B$ has:
- the Bellman inequality itself;
- monotonicity;
- concavity of $V_{\mathbb B}=\mathbb B\circ\Psi$ (§2.4);
- $V_{\mathbb B}(0+)=0$;
- the seeds $\mathbb B(\mathcal A(k/2^n))\ge1-k/2^n$.

These steps map certified lower bounds $w_k\le\mathbb B(\xi_k)$ to certified lower bounds. So the invariant (I) of `constructor_A.md` §3.1 holds by induction over sweeps.

**Concavity of 𝔹∘Ψ (§2.4).** For $C^2$ supersolutions it follows from $xB'+B''\le0$. For $\mathbb B$ the paper mollifies with $\eta_\delta$ supported in $[0,\delta]$. Right shifts $B(\cdot-y)$, $y\ge0$, are supersolutions because $M[x_--y,x_+-y]\ge M[x_-,x_+]-y$, and convex combinations of supersolutions are supersolutions. The paper writes "$B_\delta\to B$ as $\delta\to\infty$", which is a typo for $\delta\to0$. The argument is otherwise complete, given the continuity from §2.2.

## 3. Hypotheses taken from the paper: quotes and computer-assisted status

| Label | Paper | Statement used | Computer-assisted in the paper? |
|---|---|---|---|
| P1 | §2.2–2.3 | $\mathbb B$ satisfies the Bellman inequality and is the least supersolution (quoted above); finite Haar sums suffice | No |
| P2 | §2.4 | "the concavity of $B\circ\Psi$ and the non-decreasing property of the ratio $B(x)/\Phi(x)$" | No (typo $\delta\to\infty$) |
| P3 | §2.5 and first paragraph of §2.7 | $\mathbb B\le\widetilde{\mathbb B}=1/(1+x^2)$; strictly decreasing on $[0,\infty)$; $\mathbb B(1)=\frac12$, where "$\ge$ follows from the consideration of the test-function $f=h_I$" | No. §3.1's proof of $\widetilde{\mathbb B}$ is elementary. |
| P4 | §2.6 | "$\Phi$ satisfies the Bellman inequality if $x\ge\sqrt3$"; then $\mathbb B=\min(\mathbb B,c\Phi)=c\Phi$ on $[\sqrt3,\infty)$ | No (Taylor coefficients $x(x^{2k}/(2k+1)-1)$) |
| P5 | §2.7 | $\mathbb B=1-\mathcal A^{-1}$ on $[0,1]$ | **"$\ge$": no** (induction $G\ge\mathcal A$; the constructor's Lemma 1.2 re-proves it). **"$\le$": yes** (see the chain below) |

The computer-assisted chain behind P5 "$\le$" is as follows.
- Case 1 needs $\mathcal A(\frac{s+t}2)\ge M[\mathcal A(s),\mathcal A(t)]$ (§3.2). This reduces to §4.3 and §4.4.
- Case 3 needs:
  - $\mathcal A(t)/t$ non-decreasing (§3.3), which reduces to §4.6 and Level 5;
  - the §4.5 inequality $\frac{x_-}{\tilde x_-}\ge\frac{\widetilde{\mathbb B}(x_+)-\widetilde{\mathbb B}(\tilde x_+)}{\widetilde{\mathbb B}(1)-\widetilde{\mathbb B}(\tilde x_+)}$.
- §§4.3–4.6 are done by factorisation in a computer-algebra system plus the integer "linear test" of §4.2.
- Level 5 is a hand computation. The paper explicitly rejects a numerical check there.
- The 2026 note (§9) proves the §4.3, §4.4 and §4.6 inequalities by hand. **§4.5 is not covered, so P5 still rests on one exact computer-algebra positivity test.**

Where the constructor uses what:
- **Claim 1** uses P1–P4: §2.2–§2.6 plus the first paragraph of §2.7, all non-computer-assisted.
- **Claims 2–3** use, in addition, P5 at the dyadic bridge points. It enters only to make the bridge-chord **extensions** valid **upper** bounds of $W=\mathbb B$ on $[0,1)$, for points $a<1$. Without P5 the bridge points are only known to lie *below* the graph of $V_{\mathbb B}$.
  - The lower bounds on $[0,1)$ (chords) and the region $y\le1$ need no P5, because $W:=\mathbb B$ there by definition.
  - Concavity of $V_W$ on $t\ge\Phi(1)$ (P2) and at the junction $x=1$ also needs no P5. The junction argument uses only $\omega_1\le\mathbb B(\xi_1)$ and $\mathbb B(1)=\frac12$, which I checked.

## 4. Claim 1 (lower bound) — VALID

**Logic checked line by line** (`constructor_A.md` §3, `lower_rigorous.py`).

- **Landing bound (Lemma 3.1).** It requires $\lambda_\ell\le\lambda$, $\mu_\ell\le1-\lambda_\ell$ and $w_k\ge w_{k+1}\ge0$. These are enforced:
  - λ is rounded down;
  - μ is rounded down from $1-\lambda_\ell$;
  - the monotone step is re-applied after each hull step.
- **Beyond the last node** ($2.4$), it uses $V_{\mathbb B}(t)\ge(t/T_K)V_{\mathbb B}(T_K)$. This is valid by concavity and $V_{\mathbb B}(0+)=0$ (P3).
- **Bellman step.** It uses $\bar X_\pm=\mathrm{hi}(X(\xi,\pm\tau))$, which is valid since $\mathbb B$ is non-increasing.
- **Hull step.** Points $j<k<l$ satisfy $\lambda\le(T_k-T_l)/(T_j-T_l)$, using $T^{lo}$ and $T^{hi}$ outward.
- **Conclusion.** $c\ge w_k/T_k^{hi}$ follows from P2 for $\xi_k\le\sqrt3$ and from P4 for $\xi_k\ge\sqrt3$.
- **Seeds.** $\xi_k=\mathrm{lo}(\mathcal A(k/2^{12}))$ with values $1-k/2^{12}$. This is valid by Lemma 1.2 and monotonicity. I verified Lemma 1.2's induction.
- **Virtual node** $(t=0,w=0)$: valid by $V_{\mathbb B}(0+)=0$.
- **Floating-point rounding.** $\mathrm{dn}(y)=\mathrm{nextafter}(\mathrm{fl}(y),-\infty)\le y$ holds under round-to-nearest, including at binade boundaries.
  - All operands are $\ge0$, so rounding every operation down gives a lower bound.
  - Grid nodes and moves are arbitrary floats (exact rationals); any choice gives a valid bound.

**Independent re-implementation.** My code shares nothing with `code_A` except reading the arrays `grid`, `move_x`, `move_tau` and `xi`.

- `lower_replay.py`:
  - computes its own bridge recursion in arb at 200 bits, asserting $\xi_k\le\mathcal A(k/2^{12})$ for all 2049 bridge nodes;
  - computes its own landings (bisection; exact `Fraction` weights rounded down) and its own hull;
  - runs float sweeps with a uniform safety factor $1-2^{-48}$.
  - Result: **$c\ge1.286112477243240$** at $x=1.7310625$ (187 sweeps).
  - This coarse replay does not dominate the stored $w$ (it is lower by up to $1.3\cdot10^{-14}$), so I wrote the tight replay below.
- `lower_replay_tight.py`:
  - runs the same mathematics with every sweep operation in 100-bit MPFR with directed rounding toward $-\infty$;
  - takes weights from exact arb endpoints, rounded down.
  - Result: "stored w <= tight replay at all nodes: **True**", so **the constructor's stored values satisfy $w_k\le\mathbb B(\xi_k)$, independently certified**.
  - Its own bound is $c\ge1.2861124772433592$. The maximum sits at a node $2.243375>\sqrt3$, using P4. This is a difference in the 14th digit and is irrelevant.
- I also reran the constructor's `check_lower.py rf2f.npz` (output to `/tmp`). It reproduces the log: "replayed 191 sweeps; stored w dominated by replay: True; certified: c >= 1.286112477243329".

The stated $c\ge1.286112477243$ is below every certified value: **certified**.

## 5. Claims 2 and 3 (upper bound, sandwich) — VALID, conditional on P5

### 5.1 Logic (re-derived)

- **Comparison function W.** W is:
  - $=1$ on $x\le0$;
  - $=\mathbb B$ on $[0,1]$;
  - piecewise linear in $t=\Phi(x)$ through $(\Phi(\xi_k),\omega_k)$ on $[1,x_v]$;
  - $=c_W\Phi$ beyond $x_v$.
- **Lemma 4.1.**
  - (a) $W\le\mathbb B$: chords of points below the concave $V_{\mathbb B}$, plus P2 beyond $x_v$.
  - (b) $V_W$ is concave. My verifier re-certifies this in arb at 120 bits: 3035 nodes, all slopes strictly increasing, and $c_W>$ the last slope.
  - (c) $W\le c_W\Phi$.
  - (d) is clear.
- **Node removal.** `prepare_W` removes about 1,037 grid nodes in $(1,x_v]$ whose concavity cannot be certified. This is legitimate; see I2 for a wording error in the justification.
- **Dilation and reduction (Lemma 4.2).** $U=W(\lambda\cdot)$, $\lambda=1-2^{-p}$, $\varepsilon=\lambda^{-2}-1$. The Bellman inequality for $U$ is equivalent to
  $$D(y,\tau)=W\Big(\frac{y}{\sqrt{1+\varepsilon\tau^2}}\Big)-\tfrac12[W(X(y,-\tau))+W(X(y,\tau))]\ge0\quad\text{for }y>0,\ 0\le\tau<\min(1,y).$$
  - The identity $M_\lambda[a,b]=y/\sqrt{1+\varepsilon\tau^2}$ checks symbolically.
  - Reduction to nonnegative triples (Lemma 1.1) is correct; it is also §2.3's last paragraph.
  - The case $\tau=y$ ($a=0$) follows by continuity and is irrelevant for $y\ge1$.
- **Automatic regions (Lemma 4.3).**
  - $y\le1$: uses $W=\mathbb B$ on $[0,1]$, the Bellman inequality for $\mathbb B$, and $W\le\mathbb B$.
  - $y\ge\mathrm{up}(\sqrt3)$: uses P4, $W\le c_W\Phi$, and $W(m)\ge W(y)$.
- **Small τ (Lemmas 2.1, 4.4, 4.5).**
  - Supporting line: $D\ge s\,h$ with $s\ge0$ and $h=\Phi(m)-\frac12[\Phi(a)+\Phi(b)]$.
  - The identity $h'=y\tau e^{-y^2/2}P$ checks to relative error $10^{-47}$ at 200 random points.
  - The lower bound for $P$ is monotone in τ (decreasing) and in $y$ (worst case at the strip ends). So positivity at $\tau_h$ gives $P>0$ on $(0,\tau_h]$, and $h(0)=0$ gives $h>0$.
  - 2000 random tests show no violation.
- **Boxes (§4.3).**
  - Ranges: $m$ is increasing in $y$ and decreasing in $\tau$; $b$ is increasing in both; $a$ is increasing in $y$ and quasi-convex in τ with minimum $\sqrt{y^2-1}$ at $\tau=1/y$. All checked.
  - Monotone test: valid since W is non-increasing.
  - Smooth test: $\ell_A,\ell_B$ are any extended piece lines, which lie above $V_W$ globally by concavity. On $[0,1)$ these are the bridge-chord extensions, which need P5. Also valid are the constant 1 and the line $c_Wt$.
  - The lower line for $W(m)$ is either the chord over the $m$-range or the minimum over the lines of all cells meeting the $m$-range. The latter is exact on the piecewise-linear part.
  - Uncertain bridge-node balls fall back to monotone values.
- **Error bound (Theorem 5).** Slopes of $V_W$ are at most $c_W$, so
  $$W(\lambda x)-W(x)\le c_W\int_{\lambda x}^xe^{-s^2/2}ds\le c_W(1-\lambda)e^{-1/2}/\lambda=3.7196\cdot10^{-7}.$$

### 5.2 Domain coverage (checked)

- $y\in(0,1]$ and $y\ge\mathrm{up}(\sqrt3)$: automatic.
- $y\in[1,\mathrm{up}(\sqrt3)]$: contiguous strips, asserted in code.
- $\tau\in(0,\tau_0]$: analytic; $\tau_0\approx0.0012$ near $y=1$, rising to $0.016$ near $\sqrt3$.
- $\tau\in[\tau_0,1)$: boxes. Boxes reaching $\tau=1$ use the monotone test with $a_{hi}=b_{hi}=\infty$. The tail $b\to\infty$ uses $W(b)\le c_W\Phi(b_{lo})$; $a\to0$ at $y=1$ uses $W_{up}(0)=1$.
- Special points:
  - the junction $a=1$ (bridge / piecewise-linear);
  - the junction $x_v$;
  - $\tau=1/y$;
  - the corner $(y,\tau)=(1,1)$, where $D\to W(\lambda)-\frac12\le1.72\cdot10^{-7}$.

  All are inside the certified boxes. The strip containing $y=1$ is the most refined (depth 59).
- $\tau<0$: by symmetry. $x\le0$, or $x_-<0$: by Lemma 1.1.

### 5.3 Independent verifier (`/tmp/audit_cww/upper_audit.py`)

Imported from `code_A`: only the *list of nodes kept* by `prepare_W`, used as an oracle. Every property used is re-certified.

Implemented separately:
- the bridge at level 16 (arb, 120 bits);
- all lines, ranges and the τ₀ lemma;
- the minorant $g$;
- a different lower bound for $g$: a second-order Taylor form with the gradient at the box centre and the Hessian enclosed over the box. I derived the Hessian myself and checked every $m,a,b$ second derivative symbolically in `check_hess.py`;
- a fallback mean-value/corner form;
- a different strip partition (240 strips, not 192), different τ-edges, and different line-selection details;
- strict acceptance (`> 0`).

| Run | Result |
|---|---|
| $p=21$, 240 strips | **0 failures**, 318,817 boxes, maximum depth 59, smallest accepted bound $9.3\cdot10^{-17}$, 13 s. **"AUDIT VERIFIED (p=21, bridge level 16, 240 strips): c <= 1.286114748406589"** |
| $p=34$ control | **All 240 strips fail.** This is expected: the constructor's `negclaim` shows rigorously that $U$ is not a supersolution at $p=34$. So the verifier is not vacuous. |
| $p=22$ | Fails in 4 strips, at $(y,\tau)\approx(1.0415921,0.0424953)$, $(1.1076034,0.0228075)$, $(1.1306900,0.0468099)$ and $(1.1544170,0.0240299)$. The first point coincides, to $10^{-7}$, with a failure point of `upper_verify` at $p=22$. My verifier passes near $(1.00106,0.00106)$, where `upper_verify` hit its depth cap of 60. So $p=21$ is the right claim for this W; no improvement is claimed. |
| Constructor's `upper_verify.py rf2f.npz 21 14 192`, rerun | Reproduces "TOTAL {'nbox': 329369, 'nmono': 1090, 'ntay': 164900, 'fails': 0} … VERIFIED … c <= 1.286114748407" |

Sandwich table: I recomputed 13 entries of `sandwich_rf2f_p21.log` for $x\in[1,3]$ with my own W (`sandwich_check.py`), and all agree to the printed 10 digits. For example, $x=1.73$: $0.1348038873\le\mathbb B\le0.1348041249$. The largest gap observed was $3.54\cdot10^{-7}$, at $x=1.05$, below the proved $3.72\cdot10^{-7}$.

## 6. Claim 4 (structure, sharpness of √3) — VALID

- **Proposition 2.2.** Suppose $\mathbb B=\alpha\Phi+\beta$ on an open $I\subset(0,\sqrt3)$.
  - Then $\alpha>0$, by strict decrease (P3).
  - For small τ the triple stays in $I$. The Bellman inequality then gives $h_0(\tau)=\Phi(x_0)-\frac12[\Phi(a)+\Phi(b)]\ge0$, because β cancels.
  - With $\varepsilon=0$: $P(\tau)/\tau^2\to-(1-x_0^2/3)<0$. Numerically: $-0.99667$ at $y=0.1$, $-0.66667$ at $y=1$, $-0.0023667$ at $y=1.73$, matching $-(1-y^2/3)$.
  - So $h_0<0$ for small $\tau>0$, a contradiction.
- **Corollary 2.3.** Non-decreasing (P2) plus nowhere locally constant gives strictly increasing. Then $\mathbb B<c\Phi$ on $(-\infty,\sqrt3)$, and $\sqrt3$ is the least $x_0$ with $\mathbb B=c\Phi$ on $[x_0,\infty)$. Correct.
- **Novelty.** §2.6 only says that "the Bellman inequality fails for such $x$ and $\tau$" for Φ itself. It does not state the corollaries, and Level 1 says the authors "do not have any clear idea about what $\mathbb B$ may be between 1 and $\sqrt3$". The result is new but is a one-paragraph consequence.

## 7. Claim 5 — VALID, NOT NEW

- **Proof.** The proof (the exponential supermartingale $\exp(\lambda f_n-\frac{\lambda^2}2S_n^2)$, with $\cosh s\le e^{s^2/2}$) is correct. The reduction to finite sums uses §2.2, or Fatou applied to $\{f_n>x-\delta\}$.
- **Prior statement.** It is exactly Chang–Wilson–Wolff, *Comment. Math. Helv.* 60 (1985) 217–246, Theorem 3.1: $|\{f-\langle f\rangle\ge\lambda\}|\le e^{-\lambda^2/(2\|S_\infty f\|_\infty^2)}$. In dimension 1, $S_\infty f=Sf$.
- **Restated later.** P. Ivanisvili and S. Treil, *Trans. Amer. Math. Soc.* 372 (2019), arXiv:1711.07084, §1.3, eq. (1.3), calls it "a classical result of Chang–Wilson–Wolff".
- **Correction for the ledger.** It must be marked as known (C5 in `NOTE.md`), not as a contribution.

## 8. Issues and required fixes (none affects validity)

- **I1 (claim 1, citation).**
  - Claim 1 says it uses "§2.3–2.6". It also uses §2.2: finite Haar sums inside P1, and continuity of $\mathbb B$ for the mollification limit in P2.
  - It also uses the first paragraph of §2.7: $\mathbb B(1)\ge\frac12$ via $f=h_I$, and, through Lemma 1.2, the elementary "$\ge$" half of P5.
  - All of these are non-computer-assisted, so the substance of the claim stands. `constructor_A.md` §1 (P1, P3) already lists them correctly; only the one-line summary should be fixed.
- **I2 (`constructor_A.md` §4.1, wording).** "Deleting a node replaces two chords by one lower chord, so $W\le\mathbb B$ is preserved." This is backwards.
  - A deleted node lies on or below the chord of its neighbours, so deletion raises W.
  - $W\le\mathbb B$ survives because the new chord joins two points that lie below the concave $V_{\mathbb B}$.
  - Replace the sentence accordingly.
- **I3 (paper typo inherited through P2).** §2.4's "$\delta\to\infty$" should be $\delta\to0$. Mention this when citing P2.
- **I4 (status of P5).** State in T2/T5 that:
  - the paper's computer assistance is exact (rational polynomials and integer arithmetic);
  - after the 2026 note only the §4.5 positivity test remains computer-assisted.
- **I5 (cosmetic code, `upper_verify.py` lines 359, 372, 377).** Acceptance uses `>= 0` on `float(x.lower())`. This is harmless:
  - an exact-zero lower bound still proves $D\ge0$;
  - a negative endpoint becomes $-0.0$ only if its magnitude is below $2^{-1074}$, which is impossible at 106-bit radii.

  Still, prefer comparing the arb ball directly.
- **I6 (Lemma 4.2).** The range "$0\le\tau<\min(1,y)$" omits $\tau=y$ for $y<1$. It is covered by the automatic region or by continuity.

## 9. Literature (duty)

Searches made:
- citation indexes for the published version (St. Petersburg Math. J., DOI 10.1090/spmj/1719) and the arXiv record. OpenAlex reports 0 citing works, and the `cites:` filter returns 0. A second academic citation index returns none.
- the zbMATH entry (Zbl 1495.42007);
- web searches.

**The only later work citing arXiv:2204.01336** that I found is a 2026 note by Paata Ivanisvili: "Short, computer-free proofs of three nonlinear-mean inequalities of Nazarov, Vasyunin and Volberg" (15 Oct 2026). It is posted on the author's web page and labelled "refereed" there; it is not in citation indexes, so `NOTE.md`'s "no citing works" needs this qualification. It proves the I3, I4 and I6 inequalities (§§4.3, 4.4, 4.6) by hand. It does **not** treat §4.5, $c$, or $\mathbb B$ on $(1,\sqrt3)$.

Related work that does not compute $c$:
- D. Stolyarov, V. Vasyunin, P. Zatitskiy, I. Zlotnikov, *Math. Z.* 302 (2022) 181–217 (arXiv:2102.11568): sharp exponential and $p$-moment bounds, and tail estimates via a supersolution, for martingales with square function bounded by 1.
- Ivanisvili–Treil (2019): superexponential bounds for the classical dyadic square function in $[0,1)^d$.
- Holmes and Volberg (2021 preprint) on obstacle problems arising from square-function estimates.

**Conclusion.** No published or posted work computes $c$ or gives quantitative information on $\mathbb B$ on $(1,\sqrt3)$. Claims 1–4 are new (claim 4 being elementary); claim 5 is classical.

## 10. Reproduction (auditor scripts in `/tmp/audit_cww/`, not committed)

| Script | Purpose / key output |
|---|---|
| `check_lemmas.py` | Lemma 2.1 identity (relative error $10^{-47}$); Lemma 4.2 and triple identities (symbolic 0); $P/\tau^2\to-(1-y^2/3)$; Lemma 4.5 bound (0/2000 violations) |
| `check_hess.py` | sympy check of all first and second derivatives of $m,a,b$ and of $(\alpha\Phi(z))_{ij}=\alpha G(z)(zz_iz_j-z_{ij})$ |
| `lower_replay.py` | independent replay: $c\ge1.286112477243240$ |
| `lower_replay_tight.py` | directed-rounding replay: stored $w$ dominated at all nodes |
| `upper_audit.py cert 21 16 240 8` | independent supersolution verifier: 0 failures, $c\le1.286114748406589$; at $p=34$ all strips fail (control) |
| `final_numbers.py`, `sandwich_check.py` | mpmath recomputation of both bounds; sandwich table |
| `rerun_*.log` | constructor's `check_lower.py` and `upper_verify.py` rerun; logs reproduced |

Environment: python-flint 0.9.0 (arb), gmpy2 2.3.2 (MPFR), mpmath 1.3.0, sympy 1.14.0, numpy, Python 3.12.
