# Target basin-tails — tails of the number of neighbouring basins (NSV Question 12.4)

Locked note. Claim tags: [proved] (pointer to written proof), [conditional on X], [numerical] (evidence only), [failed],
[to prove]. Created 2026-12-06 by note-writer/constructor A. Openness: `catalog/openness/C1_random_zeros.md`, block P037-Q4
(STILL OPEN; no paper studies it).

## 1. Source (verbatim)
F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007) 887–935,
arXiv:math/0510654 (v3), §12.3 "Statistics of the basins", Question 12.4 (PDF p. 52 = printed p. 50; TeX `data/src/P037/section12.tex`
lines 46–80):

> We say that two basins are neighbours if they have a common gradient curve on the boundary. By $N_z$ we denote the number of
> basins $B$ neighbouring the basin $B_z$. [...]
> We are also interested in the behaviour of the tails of the random variable $N_z$:
> **Question 12.4** Find the order of decay of $\Pr\{N_z > N\}$ as $N\to\infty$.

## 2. Setting and precise statement
- $f(z)=\sum_{k\ge0}\xi_kz^k/\sqrt{k!}$ (GEF, $\xi_k$ i.i.d. standard complex Gaussian), $U=\log|f|-\frac12|z|^2$, gradient curves
  of $\dot Z=-\nabla U(Z)$, basin $B(a)$ of a zero $a$; a.s. all basins have area $\pi$, are open, simply connected, disjoint, and
  cover $\mathbb C$ up to a null set (NSV Thm 1.1 "partition"). $a_z$ = sink of the basin containing $z$; $N(a)$ = number of basins
  neighbouring $B(a)$; $N_z=N(a_z)$; by translation invariance its law does not depend on $z$; work with $N_0$.
- Conventions and a.s. structure as in our paper `paper/gef-basins/main.tex` (Theorem A: a.s. no saddle–saddle connections,
  every descending separatrix ends at a zero). Key identity (paper, Lemma "NS", eq. (Nincidence)): a.s., for every zero $a$,
  $N(a)=\#\{b\ne a:\ \exists\text{ saddle } s \text{ with one descending separatrix ending at } a \text{ and one at } b\}$.
- **Precise statement to attack.** Determine $\gamma(N):=-\log\mathbb P(N_0\ge N)$ up to constant factors, i.e. find $a,b$ with
  $c\,N^a(\log N)^b\le\gamma(N)\le C\,N^a(\log N)^b$ for large $N$. Sub-goals: (L) a lower bound $\mathbb P(N_0\ge N)\ge e^{-CN^a(\log N)^b}$
  (target $a=2,b=1$); (U) an upper bound $\mathbb P(N_0\ge N)\le e^{-cN^\alpha}$, any $\alpha>0$.
- Ambiguity: "$>N$" vs "$\ge N$" is immaterial for the order of decay. "Neighbour" = shares a boundary gradient curve (as in the
  paper); by the identity above this is the same as being joined by a saddle.

## 3. Known inputs (exact forms, verified in `data/src/P037/intro_a.tex`, `section9.tex`)
- NSV Thm 1.2 (diameter of the basin): $ce^{-CR(\log R)^{3/2}}\le\mathbb P(\operatorname{diam}B_z>R)\le Ce^{-cR(\log R)^{3/2}}$, $R\ge1$.
- NSV Thm 1.3 (long gradient curve; label `th.longcurve`; cited as (N3) "Theorem 1.4" in our paper): for $R\ge1$ the probability that
  some gradient curve joins $\partial Q(0,R)$ with $\partial Q(0,2R)$ is $\le Ce^{-cR(\log R)^{3/2}}$ ($Q(w,s)$ = square of side $2s$).
- NSV Thm 1.4 (distance to the sink): $\mathbb P(|z-a_z|>R)\asymp e^{-R^{8/5}}$ (up to constants in the exponent).
- NSV §9 lower-bound mechanism: $F(z)=\frac{z^n}{\sqrt{n!}}(1+\frac z{10R})$, $n=R^2$; a ridge along $|z|=R$ with slow angular drift;
  $\mathbb P(\max_{R-2\le|z|\le R+2}|f/F-1|\le R^{-2})\ge e^{-CR(\log R)^{3/2}}$ (NSV Lemma 8.1).
- Overcrowding (Krishnapur 2006, J. Stat. Phys.): $\mathbb P(n(r)\ge m)=\exp(-\frac12m^2\log(m/r^2)(1+o(1)))$ for fixed $r$, $m\to\infty$.
  Hole probability (Sodin–Tsirelson; Nishry): $\mathbb P(n(r)=0)=e^{-\frac e4r^4(1+o(1))}$.
- Support/positivity: for every entire $g$ and $R,\varepsilon>0$, $\mathbb P(\sup_{|z|\le R}|f-g|\le\varepsilon)>0$ (paper, Lemma support).
- Numerics (paper §9, 8000 samples) [numerical]: $\mathbb P(N=n)$, $n=1..6$: $0.02536, 0.38438, 0.49134, 0.09594, 0.00296,
  1.7(4)\cdot10^{-5}$; $\log\mathbb P(N=n)$ at $n=4,5,6$: $-2.34,-5.82,-10.96$ (faster than exponential in this range).

## 4. Case split / sub-questions
- (U1) Elementary upper bound from area $\pi$ + NSV long gradient curve theorem (no saddle counting): expected
  $\mathbb P(N_0\ge N)\le Ce^{-c\sqrt N(\log N)^{3/2}}$. Tractable.
- (U2) Improving $\alpha=1/2$: needs a new large-deviation estimate (a basin whose 1-neighbourhood has area $A$ costs $e^{-cA^\beta}$, $\beta>1/2$),
  or saddle-overcrowding bounds. Hard.
- (L1) Overcrowded flower $g(z)=z(z^N-r^N)$, $r$ small: one zero joined by $N$ saddles to $N$ ring zeros, certified uniformly for
  $\sup_{|z|\le R_0}|f-g|\le\varepsilon_N$; expected cost $e^{-(\frac12+o(1))N^2\log N}$. Tractable (analytic, uniform in $N$, via the
  conformal coordinate $v=N\log(z/r)$ in which the configuration has $O(1)$ geometry).
- (L2) Cheaper mechanisms (tentacles / branched basins at typical density): open; see §5.

## 5. Forbidden / false routes
- Do not identify $N_0$ with the number of saddles in $\overline{B(a_0)}$ (double edges, loop saddles; paper Lemma NS gives only $N\le S$).
- The heuristic "a long basin of diameter $R$ has $\asymp R$ neighbours along its tentacle" (openness file) is unsupported: in the NSV
  ridge mechanism the sector contains no critical points, and the long thin pieces of basins come in stacked bundles separated by
  ascending separatrices, each piece adjacent to two others (see constructor A §6) [heuristic, not a theorem]. Using it would give
  $e^{-CN(\log N)^{3/2}}$ but it is NOT proved.
- A basin of bounded diameter with $N$ neighbours needs $N$ saddles in a bounded region (critical-point overcrowding), so any such
  configuration is expected to cost $e^{-cN^2\log N}$; beating $N^2\log N$ requires basins of large diameter.
- Numerics never count as proof.

## 6. Claims ledger
- U1 [to prove → see ledger update] $\mathbb P(N_0\ge N)\le C\exp(-c\sqrt N(\log N)^{3/2})$, $N\ge2$.
- L1 [to prove → see ledger update] $\mathbb P(N_0\ge N)\ge\exp(-(\frac12+o(1))N^2\log N)$; in particular $\ge e^{-CN^2\log N}$.
- Q (open) Order of $\gamma(N)$: between $\sqrt N(\log N)^{3/2}$ and $N^2\log N$ after U1+L1.

## 7. Ledger updates
- 2026-12-06 (constructor A, in progress): see `constructor_A.md`.
- 2026-12-06 (constructor A, write-up complete; audit pending):
  - U1 → **[proved, conditional on NSV Thm 1.3 (long gradient curve)]** `constructor_A.md` §2 (Theorem U):
    $\mathbb P(N_0\ge N)\le C\exp(-c\sqrt N(\log N)^{3/2})$. Area $\pi$ plus NSV-LC (Lemma U1 deterministic, Lemma U2 union bound over a grid);
    no saddle counting.
  - L1 → **[proved]** `constructor_A.md` §3–5 (Proposition 3.7, Lemma 4.1, Theorem L): $\mathbb P(N_0\ge N)\ge\exp(-\frac12N^2\log N-CN^2)$
    for all $N\ge2$, with $C=4$ for $N\ge100$. Robust flower $g=z(z^N-2^{-N})$, perturbation radius $\varepsilon_N=2^{-N-1}/(100N)$ in
    $\sup_{|z|\le1}$. The proof uses only [P]'s deterministic lemmas (flow, sink, saddle box, trap, zero disk) and (F1).
  - Q (open): $c\sqrt N(\log N)^{3/2}\le\gamma(N)\le\frac12N^2\log N+4N^2$. Missing lemmas: (M1) saddle overcrowding; (M2) length version
    of NSV-LC (constructor A §6). [numerical, weak] Monte Carlo: $\log\mathbb P(N=n)\approx-0.9n^2$ for $3\le n\le6$.
  - Correction to §5, third bullet: on $\{N_0\ge N\}$ some basin near $0$ *always* has diameter $\ge\frac12\sqrt N$, even for the flower,
    whose petals are thin wedges (constructor A §6 (S1)). The correct statement: if $a_0$ and the $N$ neighbour sinks lie in a disc of
    fixed radius, the cost is $e^{-\frac12N^2\log N(1+o(1))}$ [conditional on Krishnapur]. Beating $N^2\log N$ requires the sinks (or the
    saddles of (F1)) to spread over a region whose radius grows with $N$.

## Ledger update (coordinator, 2026-12-06 08:02 PT)
- Hostile audit + blind reconstruction: lower bound exp(−½N² log N − 4N²) and upper bound C exp(−c√N (log N)^{3/2}) **verified (passed hostile
  audit and blind reconstruction)**. Correction: NSV numbering in this note is off by one (long gradient curves = NSV Theorem 1.4; basin area =
  Theorem 1.2). Krishnapur optimality remark: hostile only (with caveats). Paper launched (paper/basin-tails/). N066 updated.
