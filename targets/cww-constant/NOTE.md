# Target cww-constant — the constant c in B = cΦ and the shape of B on (1, √3) for the Chang–Wilson–Wolff Bellman function (P135-Q1, P135-Q2)

Status: literature verdict STILL OPEN for both questions (`catalog/openness/A2_weights.md`, blocks P135-Q1 and P135-Q2; P135 has no
citing works as of 2026-12-06). Attack launched 2026-12-06. Claim tags: [proved], [conditional on X], [numerical], [failed], [to prove].

## 1. Source (verbatim)
F. Nazarov, V. Vasyunin, A. Volberg, *On a Bellman function associated with the Chang–Wilson–Wolff theorem: a case study*,
arXiv:2204.01336 (St. Petersburg Math. J. 33 (2022), no. 4, 633–659). TeX: `data/src/P135/ChWW.tex`. Level 1 "Setup and main
results", last bullet of the summary and the paragraph after it (arXiv PDF p. 4):

> There exists a positive constant $c$ (whose exact value remains unknown to us) such that $\B(x)=c\Phi(x)$ for all $x\ge\sqrt 3$
> where $\Phi$ is the Gaussian ``error function'', i.e., $\Phi(x)=\int_x^\infty e^{-y^2/2}\,dy$.

> Shortly put, this means that we know $\B$ exactly for $x\le 1$, know it up to an absolute constant factor for $x\ge \sqrt 3$ and
> do not have any clear idea about what $\B$ may be between $1$ and $\sqrt 3$.

## 2. Precise statements
Notation (all from the paper). $I=[0,1]$, $\mu$ = Lebesgue measure, $h_J=-1$ on $J_-$, $+1$ on $J_+$ (dyadic $J\subset I$).
For $f=\sum_J a_Jh_J$ with $\int_If=0$: $Sf=(\sum_J a_J^2\chi_J)^{1/2}$.
- $\mathbb B(x)=\sup\{\mu\{f\ge x\}:\int_I f=0,\ \|Sf\|_{L^\infty}\le1\}$, $x\in\mathbb R$.
- $M[a,b]=(a+b)/\sqrt{4+(a-b)^2}$; $X(x,\tau)=(x+\tau)/\sqrt{1-\tau^2}$, $|\tau|<1$. A triple $x_-,x,x_+$ has $x_\pm=X(x,\pm\tau)$
  for some $\tau$ iff $x=M[x_-,x_+]$.
- $\Phi(x)=\int_x^\infty e^{-y^2/2}dy$ (unnormalized: $\Phi(0)=\sqrt{\pi/2}$), $\Psi=\Phi^{-1}$.
- Dyadic suspension bridge $\mathcal A:[0,\frac12]\to[0,1]$: $\mathcal A(0)=0$, $\mathcal A(\frac12)=1$,
  $\mathcal A(t)=M[\mathcal A(t-2^{-n}),\mathcal A(t+2^{-n})]$ for $t\in D_n\setminus D_{n-1}$, extended by continuity.
- Supersolution: $B:\mathbb R\to[0,1]$ non-increasing, continuous, $B=1$ on $(-\infty,0]$, and
  $B(x)\ge\frac12[B(X(x,\tau))+B(X(x,-\tau))]$ for all $x$ and $\tau\in(-1,1)$ (the Bellman inequality).

**Q1 (P135-Q1).** Determine $c:=\mathbb B(\sqrt3)/\Phi(\sqrt3)$. Interpretation fixed here: a closed form is not expected; the
attack aims at (a) rigorous two-sided bounds substantially sharper than $[1.2573,\,2.3956]$ (computer-assisted proofs with
interval arithmetic allowed if documented and reproducible), and (b) if possible an exact characterization of $c$.

**Q2 (P135-Q2).** Describe $\mathbb B$ on $(1,\sqrt3)$: structural statements (where $\mathbb B$ can or cannot be locally of the
form $\alpha\Phi+\beta$, where the ratio $\mathbb B/\Phi$ grows, which splittings $\tau$ are extremal), proved where possible and
otherwise numerical.

Ambiguities: "$\Phi$" is the unnormalized tail above (the value of $c$ depends on this normalization). "Exact value" is read as
"enclosure or characterization" as said.

## 3. Known results (paper sections are Levels/subsections of `ChWW.tex`; checked against the TeX)
- §2.2: $\mathbb B$ is continuous and non-increasing; the sup may be taken over finite Haar sums with $\|Sf\|_\infty<1$.
- §2.3: $\mathbb B$ is the **least supersolution**. The proof (induction on the Haar level) uses only $B\ge0$, $B\ge1$ on
  $(-\infty,0]$ and the Bellman inequality. It suffices to check triples with $x_-,x,x_+\ge0$.
- §2.4: if $B$ is a supersolution then so is $B(\cdot-y)$ for $y\ge0$, and convex combinations of supersolutions are
  supersolutions. Smooth supersolutions satisfy $B''+xB'\le0$, equivalently $B\circ\Psi$ is concave. By mollification this holds for every
  supersolution, so $\mathbb B\circ\Psi$ is concave and $\mathbb B/\Phi$ is non-decreasing on $\mathbb R$.
- §2.5: $\mathbb B\le\widetilde{\mathbb B}:=1/(1+x^2)$ ($x\ge0$), $\widetilde{\mathbb B}$ is a supersolution; $\mathbb B$ is strictly
  decreasing on $[0,\infty)$.
- §2.6: $\Phi$ satisfies the Bellman inequality at $x$ for all $\tau$ iff $x\ge\sqrt3$; for $0\le x<\sqrt3$ it fails for all small
  $\tau\ne0$ (the $\tau^3$ coefficient of $\partial_\tau$ is negative). Hence $\mathbb B=c\Phi$ on $[\sqrt3,\infty)$ (using
  $\min(\mathbb B,c\Phi)$ as a supersolution).
- §2.7: $\mathbb B(1)=\frac12$ and $\mathbb B=1-\mathcal A^{-1}$ on $[0,1]$. The function equal to $1-\mathcal A^{-1}$ on $[0,1]$ and
  to $1/(1+x^2)$ on $[1,\infty)$ is a supersolution. The proof is computer-assisted (Levels 3–5, exact polynomial positivity tests).
- §2.8: explicit extremal Haar sums when $\mathbb B(x)$ is binary rational, $x\in[0,1]$.
- Elementary consequences (catalogue): $c\ge\mathbb B(1)/\Phi(1)=1/(2\Phi(1))=1.257261\ldots$ and $c\le1/(4\Phi(\sqrt3))=2.395632\ldots$.
- Numerics (openness block, non-rigorous value iteration): $c\approx1.286$. The block's coarse numerics also suggest "local regime at
  most points of $(1,\sqrt3)$" with occasional long jumps.

## 4. Case split
- (L) Lower bounds on $c$: explicit Haar sums, equivalently finitely many Bellman steps from known values, combined with concavity of
  $\mathbb B\circ\Psi$ (which encodes arbitrarily fine local moves at no discretization cost). This looks tractable with interval arithmetic.
- (U) Upper bounds on $c$: an explicit supersolution $U$ with $U=1-\mathcal A^{-1}$ on $[0,1]$, $U\le1/(1+x^2)$ on $[1,\infty)$,
  and $U=c'\Phi$ beyond some $x^*\ge\sqrt3$ with $U\le c'\Phi$ globally. Then the Bellman inequality holds automatically at $x\in[0,1]$
  and at $x\ge x^*$, and only $x\in(1,x^*)$, $\tau\in(0,1)$ needs checking. The hard part is small $\tau$, where a
  second-order margin is needed.
- (S) Structure on $(1,\sqrt3)$: local-versus-jump analysis; the expected behaviour is a dense set of finite jumps, as on $[0,1]$.
- (E) Exact value: requires (S) in closed form; low tractability.

## 5. Forbidden / false routes
- Fitting $\mathbb B$ by pieces $\alpha_i\Phi+\beta_i$ on subintervals of $(0,\sqrt3)$ (the openness block's suggested angle) is
  false. Such a piece violates the Bellman inequality at order $\tau^4$ by §2.6 (claim C1 below).
- Step-function (discontinuous) upper approximations are never supersolutions, since a jump violates the inequality at small $\tau$.
  Rigorous upper bounds need continuous $U$ with a strictly concave (in $\Phi$-scale) margin wherever local moves are tight.
- Plain grid value iteration with linear interpolation in $x$ and a $\tau$-cutoff is biased (catalogue remark). The lower iteration
  must use concavity in $t=\Phi(x)$.
- $c'\Phi$ is not a global supersolution for any $c'$, because it fails on $(0,\sqrt3)$.

## 6. Claims ledger
- C1 [to prove] $\mathbb B$ is not of the form $\alpha\Phi+\beta$ on any open subinterval of $(0,\sqrt3)$.
- C2 [to prove] Rigorous lower bound $c\ge c_-$ with $c_-$ well above $1.2573$ (target: within $10^{-4}$ of the numerical value),
  computer-assisted, with interval arithmetic and an explicit reproducible certificate.
- C3 [to prove] Rigorous upper bound $c\le c_+$ with $c_+$ well below $2.3956$ (target: within $10^{-3}$ of the numerical value), via
  an explicit supersolution verified with interval arithmetic.
- C4 [to prove / numerical] Structural description of $\mathbb B$ on $(1,\sqrt3)$ (active splittings; where $\mathbb B/\Phi$ grows).
- C5 [to prove] elementary: $\mathbb B(x)\le e^{-x^2/2}$ (exponential supermartingale), hence $c\le e^{-3/2}/\Phi(\sqrt3)=2.13815\ldots$.

## 7. Ledger updates
2026-12-06, constructor A (`constructor_A.md`; code and certificates in `code_A/`). Nothing is audited yet.
- C1 → [proved] (Prop. 2.2): localized §2.6 computation via an explicit formula for $\partial_\tau$. Corollaries [proved]:
  - $\mathbb B/\Phi$ is strictly increasing on $(-\infty,\sqrt3]$;
  - $\mathbb B<c\Phi$ on $(-\infty,\sqrt3)$;
  - $\sqrt3$ is the least threshold for $\mathbb B=c\Phi$.
- C2 → [proved, computer-assisted] $c\ge1.286112477243$. Interval-arithmetic certificate `rf2f.npz`, replayed by `check_lower.py`. Uses only §2.3–§2.6 (no computer-assisted paper input).
- C3 → [proved, computer-assisted; conditional on the paper's computer-assisted §2.7 identity $\mathbb B=1-\mathcal A^{-1}$ on $[0,1]$] $c\le1.286114748407$.
  The explicit supersolution is $U(x)=W((1-2^{-21})x)$, where $W$ is the certified lower solution; verified by `upper_verify.py rf2f.npz 21 14 192`.
- Enclosure: $1.286112477243\le c\le1.286114748407$ (width $2.3\cdot10^{-6}$).
- C4 → [proved, computer-assisted; same condition as C3] $W\le\mathbb B\le W((1-2^{-21})\,\cdot)$, so $\mathbb B$ is known to within $3.72\cdot10^{-7}$ on $\mathbb R$. The structure on $(1,\sqrt3)$ is [numerical]:
  - long-jump intervals, e.g. $[1.4053,1.4076]$ with splitting $(1,\,Y\in[2.595,2.647])$, $[1.6194,1.6336]$, $[1.7006,1.7095]$;
  - between them, suspension-bridge cascades of M-means;
  - no local regime (consistent with C1).
- C5 → [proved] $\mathbb B(x)\le e^{-x^2/2}$, $c\le2.13815$.
- Exact value of $c$ (closed form): open. The smallest missing lemmas are listed in `constructor_A.md` §8.
- 2026-12-06 04:13 PT — audits: hostile (`audit_hostile.md`) (1) VALID/NEW, (2) VALID (conditional)/NEW, (3) VALID, (4) VALID, (5) VALID/NOT NEW
  (CWW 1985 Thm 3.1, credit). Blind level 1 (`blind_reconstruction.md`): (1) VALID (independent c ≥ 1.286112477438929), (4) VALID,
  (2) INCONCLUSIVE (no error; not independently reproduced). ⇒ (1), (4) and the lower half of (3) **verified (passed hostile audit and
  blind reconstruction)**; (2) awaits a level-2 blind reconstruction.
