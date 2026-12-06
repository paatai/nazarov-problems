# Target gef-basins — neighbouring basins of the gradient flow of the GEF potential

Status: literature verdict PARTIALLY SOLVED (catalog/openness/C1_random_zeros.md, 2026-12-06): the critical-point densities are
proved by L. D. Abreu, "Local maxima of white noise spectrograms and Gaussian entire functions", J. Fourier Anal. Appl. 28 (2022),
DOI 10.1007/s00041-022-09979-7, arXiv:2210.06721, who writes "To provide an answer for the questions in [NSV] it is necessary to show
the identities (1) and (2)"; none of Abreu's 11 citers addresses $N_z$. The identities $\mathbb E N_z=8/3$, $\mathbb E M=8$ are open.
Attack launched 2026-12-05 21:40 PT.
Locked note maintained by the coordinator. Claim tags: [proved] (pointer to written proof), [conditional on X], [numerical], [failed].

## 1. Source (verbatim)
F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007) 887–935,
arXiv:math/0510654, §12.3 "Statistics of the basins" (catalog ids P037-Q3, P037-Q4, P037-Q5):

> We say that two basins are neighbours if they have a common gradient curve on the boundary. By $N_z$ we denote the number of
> basins $B$ neighbouring the basin $B_z$. Clearly, $N_z$ equals the number of saddle points of the potential $U$ connected with the
> sink $a_z$ by gradient curves. Heuristically, since almost surely each saddle point is connected with two sinks,
> $\mathbb E N_z = 2\,\frac{\text{mean number of saddle points per unit area}}{\text{mean number of zeroes per unit area}}$.
> Douglas, Shiffman and Zelditch proved in [DSZ] that the mean number of saddle points [...]
> **Question 12.3** Prove that $\mathbb E N_z = \frac83$.
> **Question 12.4** Find the order of decay of $\Pr\{N_z > N\}$ as $N\to\infty$.
> Another characteristic of the random partition is the number $M$ of basins that meet at the same local maximum. Taking into account
> the result from [DSZ], we expect that its average equals $8$. It is also interesting to look at the decay of the tails of $M$.

## 2. Setting and known facts (from the source unless stated)
- $f(z)=\sum_{k\ge0}\xi_k z^k/\sqrt{k!}$, $\xi_k$ i.i.d. standard complex Gaussian; $U(z)=\log|f(z)|-\tfrac12|z|^2$;
  the law of $U$ is invariant under isometries of $\mathbb C$ (Sodin–Tsirelson). Gradient curves: $dZ/dt=-\nabla U(Z)$ (oriented
  in the direction of decay). Basin $B(a)$ of a zero $a$: points whose gradient curve terminates at $a$.
- $\Delta U = 2\pi\sum_{a}\delta_a - 2\,m_2$ (distributionally); off the zero set $\Delta U\equiv -2$, so critical points are local
  maxima or saddles (no local minima); zeros are the sinks.
- Partition theorem (NSV Thm 1.1): a.s. each basin is bounded by finitely many smooth gradient curves, has area exactly $\pi$, and the
  basins cover $\mathbb C$ up to countably many smooth curves. A fixed point $z$ a.s. lies in some basin $B_z$.
- NSV Lemma 7.2: a.s. all critical points are non-degenerate and isolated; $\det \mathrm{Hess}\,U = 1-|(f'/f)'|^2$.
- NSV Lemma 7.3: a.s. each gradient curve starts at a critical point and terminates at a zero or at a critical point
  (**saddle–saddle connections are NOT excluded in NSV**); curves do not escape to infinity (long gradient curve theorem).
- Critical-point intensities [to be proved by Kac–Rice; literature: DSZ 2004 for SU(2) polynomials; Haimi–Koliander–Romero 2022 for
  local maxima of white-noise spectrograms = |GEF|^2 e^{-|z|^2}]: saddles $4/(3\pi)$, maxima $1/(3\pi)$, zeros $1/\pi$.
  Quick derivation at $z=0$: critical points solve $F(z):=f'(z)-\bar z f(z)=0$; $F(0)=\xi_1$, $\partial F(0)=\sqrt2\,\xi_2$,
  $\bar\partial F(0)=-\xi_0$, independent; $\det\mathrm{Hess}\,U(0)=1-2|\xi_2|^2/|\xi_0|^2$; density
  $=\pi^{-1}\mathbb E\,|\,2|\xi_2|^2-|\xi_0|^2|$, saddles $\leftrightarrow$ $X=2E_2-E_0>0$ ($E_i\sim$Exp(1)): $\pi^{-1}\mathbb E X_+=4/(3\pi)$,
  maxima $\pi^{-1}\mathbb E X_-=1/(3\pi)$. Euler check: $1/3-4/3+1=0$.

## 3. Morse–Smale picture and the gap in "Clearly"
Each saddle $s$ has two descending separatrices (ending at sinks, if no saddle connection) and two ascending separatrices (ending at
maxima). Basin boundaries are unions of ascending separatrices. Two sides of an ascending separatrix of $s$ belong to the basins of the
two sinks reached by the descending separatrices of $s$. Define
- $S(a)$ = number of descending separatrices (over all saddles) that terminate at $a$ (a saddle with both separatrices at $a$ counts 2);
- $N(a)$ = number of distinct basins neighbouring $B(a)$; $\deg(m)$ = number of ascending separatrices terminating at a maximum $m$;
  $M(m)$ = number of distinct basins meeting at $m$.
Always $N(a)\le S(a)$ and $M(m)\le\deg(m)$. Equality can fail: (i) **loop saddle**: both descending separatrices of $s$ end at the same
sink $a$ (then $s$ contributes 2 to $S(a)$, nothing to $N(a)$; around the outer maximum the same basin occupies two sectors);
(ii) **double adjacency**: two saddles connect the same pair of sinks (e.g. a maximum of degree 2). NSV's "Clearly" assumes neither
happens; nothing in NSV excludes them.

## 4. Claims to establish (ledger)
- C1 [known: Abreu 2022 — check exact statement/hypotheses; a self-contained Kac–Rice proof is also fine] Intensities above.
- C2 [to prove — key missing lemma] Almost surely $U$ has no saddle–saddle connection.
- C3 [to prove] Mass transport: $\mathbb E\,S(a_0)=2\cdot\frac{4/(3\pi)}{1/\pi}=\frac83$ where $a_0$ is the sink of $B_0$
  (Palm of zeros = law seen from the sink of the basin of the origin, because all basins have area $\pi$). Similarly
  $\mathbb E^0_{\max}\deg = 8$.
- C4 [to prove] With positive probability a loop saddle (or a double adjacency) occurs near the origin; hence $\mathbb P(N_0<S_0)>0$ and
  $\mathbb E N_0 < 8/3$; similarly $\mathbb E^0_{\max} M < 8$. Route: an explicit entire (e.g. $g(z)=z\,e^{P(z)}$ with real $P$, or a
  symmetric polynomial) whose potential has a robust (hyperbolic, transversal) local configuration; GEF support theorem
  ($\mathbb P(\|f-g\|_{C^2(D_R)}<\varepsilon)>0$ for every entire $g$); structural stability of the configuration under $C^2$-small
  perturbations (zeros move by Hurwitz/Rouché; hyperbolic critical points persist; separatrices entering a sink's attraction region
  persist).
- C5 [numerical, optional] Monte Carlo estimate of $\mathbb E N_0$, $\mathbb E^0 M$, and tails $\mathbb P(N_0>N)$.
- C6 [optional] Tail bounds for $N_z$ (Question 12.4).

## 5. Forbidden / false routes
- Do not assume "each saddle is connected with two distinct sinks" — that is exactly the gap.
- Kac–Rice needs the conditional density of $F(0)$ and non-degeneracy; do not use the polynomial (DSZ) result for the GEF without a
  limiting argument — compute directly at $z=0$ by stationarity.
- Numerics never count as proof (C5 is evidence only).

## 6. Expected outcome
Theorem A: $\mathbb E S_0 = 8/3$ and $\mathbb E^0_{\max}\deg = 8$ (rigorous form of the heuristics). Theorem B: $\mathbb E N_0<8/3$ and
$\mathbb E^0_{\max}M<8$ (so Question 12.3 and the expectation $\mathbb E M=8$ are false as literally stated).

## 7. Ledger updates
- 2026-12-05 22:40 PT — Theorem A [claimed, audit pending] (`constructor_A.md`): A1 by a Melnikov formula
  $X(p)\wedge\partial_t\Delta=\int e^{-2\tau}\,\mathrm{Im}\,(G\,\overline{(h/f)'})\,d\tau$ ($G=f'/f-\bar z$), Mergelyan polynomials with Gaussian-rational
  coefficients, isolated bad parameters on lines $f+th$, Fubini + Cameron–Martin; A2 by boundedness of ascending separatrices (NSV long
  gradient curve theorem, orientation-free) + mass transport; A3 by Rice's formula (agrees with Abreu 2022 Thm 1; Abreu's subsequent
  remark is off by a factor $\pi$). Cited, not proved: joint $C^1$ dependence of local unstable manifolds on parameters.
  Hostile audit + blind reconstruction (level 1) launched.
- 2026-12-05 23:12 PT — Literature (`literature.md`, 159 citing works screened): C1 densities KNOWN (Abreu 2022 Thm 1;
  Haimi–Koliander–Romero 2022 §6.8). C2 (no saddle connections a.s.) NEW as far as we can tell (closest: deterministic Kupka–Smale /
  Peixoto genericity, prevalence results). C3 heuristic KNOWN (NSV §12.3, Nazarov–Sodin ICM 2010, Abreu's identities, Codis–Pogosyan–Pichon
  2018), rigorous multiplicity version NEW (mass transport routine: Last–Thorisson Ex. 4.9). Theorem B NEW (all prior works assume
  equality). Context: Doye–Massen 2005 observe ~30% fewer edges than transition states in deterministic energy landscapes.
- 2026-12-05 23:32 PT — constructor A2 [claimed]: second, largely independent proof of Theorem A (`constructor_A2.md`): A1′ via Fubini
  over (ξ_0,…,ξ_N) (bad coefficient vectors lie on countably many C¹ hypersurfaces; the splitting-function derivative
  Im∫e^{−2t}(P/f)′(γ)γ̇ dt/|F| cannot vanish for all polynomials P by Mergelyan on the arc); A2′ via spatial ergodic averages (a.s.
  empirical limits). Gaps: stable-manifold theorem with parameters (cited), measurability Lemma 3.9 only sketched. Both constructors
  independently found the same Melnikov/Mergelyan non-degeneracy mechanism (convergent evidence).
- 2026-12-06 00:45 PT — Theorem A **[proved — verified]** (hostile VALID WITH FIXES applied + blind VALID). Theorem B pending (constructor B,
  computation, killer still running).
- 2026-12-06 00:55 PT — Killer (`killer.md`): K1 double adjacency REALIZED: g_δ = (z²+1)e^{−(1/2+δ)z²+z⁴} has a degree-2 maximum at 0 with
  saddles ±√δ each joined to both zeros ±i; robust under small perturbations ⇒ positive probability for the GEF ⇒ E N_0 < 8/3 (one step,
  continuity of strong unstable manifolds, cited). Loop saddles: OPEN (none in 13,108 GEF saddles; consistent local model exists).
  K2: densities, no saddle connections (proof must use COMPLEX perturbation coefficients — with real coefficients connections occur:
  76 in 150 real-coefficient samples), ascending separatrices end at maxima, mass transport, N ≤ S, M ≤ deg: all SURVIVE.
  KILLED inference: "similarly E^0 M < 8" does NOT follow from double adjacency (it never gives M < deg). REPAIR: skeleton loops (a saddle
  whose two ascending separatrices reach the same maximum; e.g. g = z e^{cz}) force M ≤ deg − 1 at the outer maximum; observed at ~8% of
  maxima. So Theorem B should be stated as: E N_0 < 8/3 (via double adjacency) and Palm E M < 8 (via skeleton loops).
- 2026-12-06 01:20 PT — Computation (`computation.md`, 8,000 GEF samples) [numerical]: intensities 0.31832±0.00005, 0.42438±0.00011,
  0.10608±0.00010 (= 1/π, 4/(3π), 1/(3π)); E S = 2.6668±0.0006; E N = 2.6668±0.0006 (S ≠ N at 1 of 1.15M zeros); double edges: 2 in 2.5M
  traced saddles (8e-7 per saddle; 95% CI 1e-7–3e-6) ⇒ 8/3 − E N ≈ 2e-6 (< 1.1e-5 at 95%); loop saddles / degree-1 maxima: none (95%
  bound 1.2e-6 per saddle). Explicit lens: g(z) = (z²−1)exp(0.51z² + 0.58z⁴ + 0.23z⁶) (open condition, survives ~1e-4 perturbations).
  E deg = 8.0003±0.0054; E M = 7.9223±0.0005 — the shortfall comes from "bridges" (= skeleton loops: a saddle whose two ascending
  separatrices end at the same maximum, usually enclosing a zero with a single saddle). Tails: P(N>5) = 1.7e-5, P(M>20) = 7.1e-4.
  So Theorem B: E N_0 < 8/3 (tiny deficit ~2e-6, via robust double adjacency) and Palm E M < 8 (deficit ≈ 0.078, via skeleton loops).
- 2026-12-06 01:42 PT — constructor B (`constructor_B.md`) [claimed, audit pending]: Theorem B via computer-assisted (python-flint
  ball arithmetic) robust configurations: double edge g_D(z) = (z² − 41/20)e^{z⁴/5} (every f with sup_{|z|≤3}|f−g_D| ≤ 1e-7 has saddles
  near ±0.268i each joined to the zeros near ±1.432); bridge g_B(z) = z e^z (every f within 1e-7 on |z| ≤ 3.5 has a saddle near −0.618
  whose two ascending separatrices end at the maximum near 1.618; deg ≥ 3, M ≤ deg − 1). Support lemma; N ≤ S (strict at a double edge),
  M ≤ deg ⇒ E N_0 < 8/3 and Palm E M < 8 (given Theorem A). Loop saddles (L) open. Hostile audit (with independent re-implementation of
  the ball-arithmetic checks) + blind reconstruction launched.
- 2026-12-06 03:35 PT — Theorem B **[proved — verified]** (AUDIT.md). Target complete (Theorems A and B). Next: paper. Open: loop saddles;
  tails (Question 12.4); quantitative size of 8/3 − E N_0 (numerically ≈ 2e-6) and 8 − E M (≈ 0.078).
