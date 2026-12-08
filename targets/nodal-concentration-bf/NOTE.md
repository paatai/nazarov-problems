STATUS (2026-12-08 09:56 PT): VERIFIED (hostile + blind): lower tail of the nodal component count at the optimal speed R² for Bargmann–Fock and white-noise fields q∗W (β > 2); optimality; upper-tail obstruction. Upper tail open (Lemma U). N095 PARTIAL.

# Target nodal-concentration-bf — exponential concentration of the nodal component count for non-eigenfunction fields (P100-Q3 / N095)

Status: literature verdict PARTIALLY SOLVED (catalog/openness/C2_nodal.md, block "P100-Q3"). Locked note (note-writer = constructor A,
first pass, 2026-12-08). Claim tags: [proved] (pointer to a written proof; "audit pending" until AUDIT.md says otherwise),
[conditional on X], [numerical], [failed], [heuristic], [open].

## 1. Source (verbatim)
F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian
random functions*, J. Math. Phys. Anal. Geom. 12 (2016), no. 3, 205–278; arXiv:1507.02017. Verified in the arXiv v1 TeX
(`data/src/P100/main.tex`) and PDF text (`data/pdf/P100.txt`).

(Q) §1.6.3 "Pertinent works", pp. 14–15 of the arXiv v1 PDF (TeX lines 864–881):
> In [NS], we showed that for the Gaussian ensemble of spherical harmonics of large degree $L$ on the two-dimensional sphere, the total
> number $N(f_L)$ of connected components of $Z(f_L)$ satisfies $\mathcal P\{|L^{-2}N(f_L)-\upsilon|>\varepsilon\}<C(\varepsilon)e^{-c(\varepsilon)\dim\mathcal H_L}$, with some
> $\upsilon>0$. [...] The exponential concentration of $N(f_L)/L^2$ is interesting since this model has slowly decaying correlations.
>
> We were unable to prove the exponential concentration for other ensembles considered here. The difficulty is caused by the small
> components, which do not exist when $f_L$ is an eigenfunction of the Laplacian. Even in the univariate case, the question about the
> exponential concentration in Theorem 1 remains open; cf. Tsirelson's lecture notes [Tsirelson].

(T1) Theorem 1, §1.1, p. 3 (TeX lines 214–244): $F$ continuous stationary Gaussian on $\mathbb R^m$ with spectral measure $\rho$
($k(x)=\int e^{2\pi i x\cdot\lambda}d\rho(\lambda)$) satisfying $(\rho1)$ $\int|\lambda|^4d\rho<\infty$, $(\rho2)$ no atoms, $(\rho3)$ $\rho$ not supported on a linear
hyperplane. "Then there exists a constant $\nu\ge0$ such that for every bounded open convex set $S\subset\mathbb R^m$ containing the origin,
$\lim_{R\to\infty}N_S(R;F)/\operatorname{vol}S(R)=\nu$ almost surely and $\lim_{R\to\infty}\mathbb E|N_S(R;F)/\operatorname{vol}S(R)-\nu|=0$." $\nu>0$ under $(\rho4)$.
Here $N_S(R;F)$ = number of components of $Z(F)$ **contained in** $S(R)=RS$ (TeX lines 203–207).

## 2. Precise statements
Fields. (BF) the Bargmann–Fock field on $\mathbb R^2$: covariance $K(x)=e^{-|x|^2/2}$; white-noise representation $F=q*W$ with
$q(x)=\sqrt{2/\pi}\,e^{-|x|^2}$ ($q*q=K$; checked). (WN) more generally $F=q*W$, $W$ planar white noise, with
(W1) $q\in C^3(\mathbb R^2)$, $\partial^\alpha q\in L^2$ for $|\alpha|\le3$; (W2) $|q(x)|\le A(1+|x|)^{-\beta}$ for some $\beta>2$; (W3) $q\not\equiv0$.
(W1)–(W3) imply $(\rho1)$–$(\rho3)$ for $\rho=|\hat q|^2d\lambda$, so (T1) applies; ν > 0 holds e.g. if $\hat q\ne0$ on an open set (NS App. C).

Events (scaling: area $\operatorname{vol}S(R)=R^2\operatorname{vol}S$; "speed $R^2$" = optimal, since the field has $\asymp R^2$ independent degrees of freedom):
- (L) lower tail: $\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le C(\varepsilon)e^{-c(\varepsilon)R^2}$.
- (U) upper tail: $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le C(\varepsilon)e^{-c(\varepsilon)R^2}$.
- P100-Q3(a) = (L)+(U) for stationary fields; (b) = the same for tame ensembles that are not eigenfunctions (Kostlan: rate $e^{-cn^{m/2}}$).

Attacked here: (L) and (U) for (BF) and for the class (WN), $m=2$. Not attacked: $m\ge3$, Kostlan (b), long-range fields.

## 3. Known results (exact exponents; verified in the sources where marked)
- $m=1$: Basu–Dembo–Feldheim–Zeitouni, IMRN 2020, DOI 10.1093/imrn/rny277, arXiv:1709.06760: two-sided exponential concentration
  of the number of zeros on $[0,R]$ (compactly supported spectral measure with integrable covariance, or exponential spectral moments
  plus regularity); lower tail under weaker hypotheses (per openness block). 1D trigonometric: Nguyen–Zeitouni, AIHP 2024.
- $m\ge2$, eigenfunctions only: NS 2009 (spherical harmonics, rate $e^{-c(\varepsilon)n}$); Rozenshein IMRN 2017 (arithmetic waves);
  Priya, arXiv:2012.10302 (Euclidean monochromatic waves and torus). Project: power of ε improved to $3+\gamma$ (`targets/nodal-concentration/`).
- Rivera–Vanneuville, "Quasi-independence for nodal lines", Ann. IHP Probab. Stat. 55 (2019) 1679–1711, DOI 10.1214/18-AIHP931,
  arXiv:1711.05009, **Theorem 1.4** (verified, TeX lines 335–347), planar, lower tail only: (1) if $|\kappa(x)|\le Ce^{-c|x|^2}$ (includes BF):
  $\mathbb P[N_0(s)/s^2\le c_{NS}-\varepsilon]\le C_0e^{-c_0s}$ ($s$ = side of the box); (2) if $|\kappa(x)|\le C|x|^{-\alpha}$, $\alpha>4$: $\le C_0s^{4-\alpha+\delta}$.
  They note (TeX line 349) that for BF/Kostlan "the concentration inequality (1.1) is not known (neither from below nor from above)", and
  (TeX line 1007) that upper concentration "seems to require some control of the tail of the density of nodal components" (Cramér:
  i.i.d. positive $X_i$ with $\mathbb Ee^{\theta X}=\infty\ \forall\theta>0$ have no exponential concentration of the mean).
- Beliaev–Muirhead–Rivera, "A covariance formula for topological events of smooth Gaussian fields", Ann. Probab. 48 (2020),
  arXiv:1811.08169, **Corollary 1.6** (verified, TeX lines 330–347), any $d$, lower tail of super-additive counts: $\le c_4s^{2d-\alpha+\delta}$ if
  $\kappa\le c|x|^{-\alpha}$; $\le c_4\exp(-\gamma s^{d\alpha/(d+\alpha)})$ for every $\gamma>0$ if $\kappa\le ce^{-\beta|x|^\alpha}$. For BF ($d=\alpha=2$): $e^{-\gamma s}$, i.e. **speed $R^1$, not $R^2$**
  (this is the "stretched-exponential lower tail" of the openness block: exponent $R^{d\alpha/(d+\alpha)}$ versus the volume $R^d$).
- McAuley, arXiv:2601.04002 (Jan 2026), Corollary "Superpolynomial concentration" (verified, TeX lines 343–348): two-sided
  $\mathbb P(|\overline\Phi(\Lambda_R)|>\epsilon R^d)=O(R^{-N})$ for all $N$ (moment method; covariance decay faster than every power). Intro (TeX line 139):
  "For general Gaussian fields, somewhat weaker lower concentration bounds were proven [rv19,bmr20]."
- Beliaev–McAuley–Muirhead: PMP 2022 (arXiv:1908.10708), Ann. Probab. 2024 CLT (arXiv:2205.09085), Ann. IHP 2025 (arXiv:2303.07823):
  variance $\asymp R^2$ / CLT for short-range fields; they cite only [rv19, bmr20, pri20] for concentration (verified by keyword search).
- White-noise representation and finite-range truncation $q\mapsto q\chi_r$: standard in Muirhead–Vanneuville (Ann. IHP 2020,
  arXiv:1806.11545), DRRV (Ann. Probab. 2023), Severo et al.; not used before for concentration of $N$ as far as we found.
- Speed: for BF, $\mathbb P\{N_S(R;F)=0\}\ge e^{-CR^2}$ (Pitt's association, see constructor A, Prop. 5), so speed $R^2$ is optimal for (L).

Search record (2026-12-08): TeX sources of 1711.05009, 1811.08169, 2601.04002, 1806.11545, 1908.10708, 2205.09085, 2303.07823 searched for
"concentration"; web search "lower concentration number of nodal components Bargmann-Fock exp(-cR^2) white noise finite range" (5 hits:
RV19, Rivera's thesis = same $e^{-c_0R}$, DRRV, a reading-group survey), "large deviations number of connected components excursion sets
Gaussian field speed volume" (5), "sprinkled decoupling inequality ... concentration" (Muirhead EJP 2023: percolation only). No speed-$R^2$
result found for any $m\ge2$ non-eigenfunction field. Literature agent should re-check citing works of RV19 and BMR20.

## 4. Case split
- (L) lower tail, (WN) incl. BF. Key facts: $N$ is super-additive over disjoint boxes; truncation of $q$ gives a finite-range field $F_r$;
  the remainder $G_r=F-F_r$ is uniformly tiny and enters only through a sup-norm, which Borell–TIS controls at speed $R^2$.
  → constructor A, Theorem 1 [proved, audit pending].
- (U) upper tail. Needs (i) control of components created near near-critical points (two-sided stability) and (ii) exponential
  moments of local counts (necessary, Cramér obstruction). (i) is done by the same truncation; (ii) is the gap.
  → constructor A, Theorem 2 [conditional on Lemma U]; for non-analytic fields (U) at speed $R^2$ may be false [heuristic].
- Kostlan (b) and $m\ge3$: the (L) argument is dimension-free for stationary (WN) fields on $\mathbb R^m$ (speed $R^m$) [claimed in A, Remark];
  Kostlan has no white-noise finite-range structure on the sphere — not attacked.

## 5. Forbidden / false routes
- Quasi-independence/mixing with additive errors (RV19, BMR20): the error $\sim(\text{#boxes})^2\sup_{|x|\ge r}|\kappa|$ forces $r^2\gtrsim R$ for BF and
  caps the rate at $e^{-cR}$. Any route via additive decoupling errors cannot reach speed $R^2$.
- Lévy/Gaussian concentration for $N$ itself as a function of the white noise: $N$ is not Lipschitz (near-degenerate saddles); an
  $L^2$-small perturbation concentrated near the $\asymp vR^2$ saddles with $|$value$|\le v$ changes $N$ by $\asymp vR^2$ (cf. nodal-concentration NOTE §5).
- Union bounds over configurations of near-critical points: $e^{cR^2}$ configurations; must be handled by independence or concentration.
- Upper tail via any argument that only uses second moments of local counts: Cramér obstruction (RV19 TeX line 1007) — exponential
  moments of the count in a unit box are necessary.
- Do not assume $\nu(F_r)\to\nu(F)$ (continuity of the NS constant under truncation is not available off the shelf); compare
  $F_r$ with $F$ box by box instead (stability lemma).

## 6. Claims ledger (details and proofs in `constructor_A.md`)
- A1 [proved, audit pending — A §2, Lemma 2] planar local stability lemma (tube argument), $u\in C^2$.
- A2 [proved, audit pending — A §3, Lemmas 3–4] Borell–TIS bound for the number of boxes where $|G_r|\ge\mu$; Hölder–Hoeffding bound for
  finite-range bounded box variables.
- A3 [proved, audit pending — A §4, Prop. 1] mean of the truncated good count $\ge(\nu-3\eta)s^2$.
- A4 **[proved, audit pending — A §5, Theorem 1]** (L) at speed $R^2$ for all (WN) fields, in particular BF:
  $\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le2e^{-c(\varepsilon)R^2}$, $R\ge R_0(\varepsilon)$. Improves RV19/BMR20 ($e^{-\gamma R}$ for BF; polynomial for
  $|x|^{-\beta}$ decay) to the optimal speed. c(ε) is not explicit (it depends on the unquantified NS convergence).
- A5 [proved, audit pending — A §6, Prop. 5] speed optimality for BF: $\mathbb P\{N_S(R;F)=0\}\ge e^{-C R^2}$.
- A6 [conditional on Lemma U — A §7, Theorem 2] (U) at speed $R^2$ for BF. Lemma U (missing): $\exists\theta_0>0,C_U$: for all finite
  $I\subset\mathbb Z^2$, $\mathbb E\exp(\theta_0\sum_{i\in I}T_i)\le C_U^{|I|}$, $T_i:=N(F;U_i)+\#(Z(F)\cap\partial U_i)$ ($U_i=i+[0,1]^2$; $N(F;U_i)$ = number of
  components of $Z(F)$ contained in $U_i$).
- A7 [sketch / open — A §8] Edge-zero half of Lemma U: Jensen on edges + Borell–TIS for the complexified field + bounded joint densities
  (sketched, not audited). Components-inside-unit-boxes half: open; smallest missing lemma = two-variable "local Bezout" bound (LB2)
  $N(u;U)\le C(1+\log(\sup_{U^{\mathbb C}_2}|u|/\sup_U|u|))^\kappa$ for analytic $u$, plus a joint small-ball bound for $\sup_{U_i}|F|$ over separated boxes.
- A8 [proved, audit pending — A §8, Prop. 6] for finite-range (WN) fields, (U) at speed $R^2$ implies $\mathbb P\{N(F;\Lambda(0,1))\ge k\}\le C'e^{-c'k}$:
  exponential single-box tails (the content of Lemma U) are necessary.
