# N137 / P006-Q3 — Discrete versus continuous Dirichlet kernels for convex domains

Author: Curated by Paata Ivanisvili. Locked note (note-writer, first version 2026-12-07). Catalogue: `problems/N137-*/problem.tex`,
`catalog/papers/P006.md` (P006-Q3), `catalog/openness/E1_uncertainty.md` (block "P006-Q3 / P008", STILL OPEN as of 2026-12-06).
Related verified work of this project: `targets/polygon-lebesgue/` (N135/N136; see its `AUDIT.md`).

## 1. Source

F. L. Nazarov, A. N. Podkorytov, *On the behavior of the Lebesgue constants for two-dimensional Fourier sums over polygons*,
Algebra i Analiz 7 (1995), no. 4, 214–238 (Russian); English transl. St. Petersburg Math. J. 7 (1996), no. 4, 663–680 ([NP]).
No arXiv version. Text used: archived English draft `kkr.tex` (Plain TeX, 1573 lines, kept in /tmp only). Location: last paragraph
of §6 ("What to do with an arbitrary polygon"), right after Proposition 2, draft lines 1555–1567:

> In particular we obtain that for large $\lambda\ge\lambda_0(W)$
> $$c\iint_{[-1/2,1/2]^2}|\widetilde{\mathcal D}_\lambda|\,dt\,ds\le\iint_{[-1/2,1/2]^2}|\mathcal D_\lambda|\,dt\,ds\le C\iint_{[-1/2,1/2]}|\widetilde{\mathcal D}_\lambda|\,dt\,ds$$
> with some absolute constants $c$ and $C$.
>
> An interesting unsolved problem is whether the same is true for arbitrary not very bad (convex, say) domains $W$, not only for polygons.

(The last integral is over $[-1/2,1/2]^2$ as well; misprint in the draft.) The source asks about "not very bad" domains and names
convexity only as an example ("convex, say").

## 2. Precise statement

$e(x)=e^{2\pi ix}$, $Q=[-\frac12,\frac12]^2$. For a compact $W\subset\mathbb R^2$ with $0\in\operatorname{int}W$ and $\lambda>0$:
$\mathcal D_\lambda(\xi)=\sum_{k\in\mathbb Z^2\cap\lambda W}e(k\cdot\xi)$, $L_\lambda(W)=\iint_Q|\mathcal D_\lambda|$ (Lebesgue constant of the partial
sums over $\lambda W$), $\widetilde{\mathcal D}_\lambda(\xi)=\int_{\lambda W}e(x\cdot\xi)\,dx=\widehat{\chi_{\lambda W}}(-\xi)$, $\widetilde L_\lambda(W)=\iint_Q|\widetilde{\mathcal D}_\lambda|=\int_{\lambda Q}|\widehat{\chi_W}|$.

- **(P)** Are there absolute $0<c\le C<\infty$ such that for every convex body $W\ni0$ (interior) there is $\lambda_0(W)$ with
  $c\,\widetilde L_\lambda(W)\le L_\lambda(W)\le C\,\widetilde L_\lambda(W)$ for all real $\lambda\ge\lambda_0(W)$?
- Equivalent form: $c\le\liminf_{\lambda\to\infty}L_\lambda/\widetilde L_\lambda$ and $\limsup_{\lambda\to\infty}L_\lambda/\widetilde L_\lambda\le C$ for every convex $W$
  (up to replacing $c,C$ by $c-\varepsilon$, $C+\varepsilon$).
- **(P−)** lower half only; **(P+)** upper half only. A negative answer to (P) = a family of convex $W$ with
  $\limsup_\lambda L_\lambda/\widetilde L_\lambda$ unbounded (or $\liminf\to0$).
- Interpretation fixed: real $\lambda\to\infty$, $W$ fixed; constants independent of $W$ (number of sides, slopes, curvature, eccentricity,
  position of the origin, orientation relative to $\mathbb Z^2$).

## 3. Known results (with sources)

- [NP §0 item 1)] every polygon: $c(W)\log^2\lambda\le L_\lambda\le C(W)\log^2\lambda$. [NP §0 item 2)] all slopes rational:
  $\iint_Q|\mathcal D_\lambda-\widetilde{\mathcal D}_\lambda|\le C(W)\log\lambda$; no parallel sides: $\widetilde L_\lambda\sim\frac2{\pi^3}\#\{\text{sides}\}\log^2\lambda$.
- [NP §6, Proposition 2] (outlined proof) every polygon: I) $\widetilde L_\lambda=\frac1{2\pi^2}(\sum_j\mathcal M_{\alpha_j}+o(1))\log^2\lambda$;
  II) $L_\lambda=\widetilde L_\lambda+\sum_j\mathcal M_{\alpha_j}I'_\lambda(\alpha_j)+o(\log^2\lambda)$ with $I'_\lambda$ satisfying the analogues of their Proposition (1)–(4),
  in particular $\limsup I'_\lambda/\log^2\lambda\le C$ absolute; hence (P) for polygons. Main Proposition (2) [NP §2]: $\alpha\notin\mathbb Q\Rightarrow
  c\le\limsup_\lambda I_\lambda(\alpha)/\log^2\lambda\le C$, absolute.
- Project, `targets/polygon-lebesgue/` (AUDIT.md): VERIFIED Theorem 2 ($I_\lambda(\alpha)=\frac2{\pi^3}[\log^2\lambda-\log^2(\lambda/q_n)]+O(\log\lambda(\log\log\lambda+\log(A_n+2)))$),
  Corollaries 3–4, formula (*), Lemma 7 ($\widetilde L_\lambda$ for no parallel sides). Hostile-VALID (blind for Cor. 5 conditional on Thm 2′):
  Theorem 2′ (inhomogeneous sums), Lemma 7′ (= NP Prop. 2 I), Lemma 10 (decomposition $\mathcal D=\widetilde{\mathcal D}-\sum_\Gamma\varepsilon e(\lambda\nu s)f_\Gamma(t+\alpha s)+R$, $\|R\|_1\le C_W\log\lambda$),
  Proposition 12 (= NP Prop. 2 II), Corollary 5, Proposition 6; fix F1 (real $\lambda$) required for Lemma 10/Prop. 12.
- Disc: $L_\lambda\asymp\lambda^{1/2}$ (classical growth of Lebesgue constants of circular partial sums; recorded in the openness check), and
  $\widetilde L_\lambda\asymp\lambda^{1/2}$ (since $|\widehat{\chi_B}(\zeta)|\asymp|\zeta|^{-3/2}$ on average). So both inequalities hold for the disc with some constants; for a
  single domain this says nothing about absolute constants.
- Convex domains (from the catalogue/openness check; not re-verified here): Podkorytov's convex domains with $L_R\sim c\log^pR$ for every $p>2$
  [Pod85] and domains bounded by broken lines with intermediate growth [Pod84]; Kolomoitsev–Lomako (TAMS 2018) treat polyhedra only;
  Liflyand–Podkorytov–Skopina (2026) use $\widetilde L$ as a model, "in many cases" equivalent; no comparison theorem for general convex $W$.
- Classical facts: for convex planar $K$, $\big(\int_{S^1}|\widehat{\chi_K}(r\omega)|^2d\omega\big)^{1/2}\le C_K r^{-3/2}$ (Podkorytov 1991; Brandolini–Hofmann–Iosevich
  2003 in all dimensions; not used so far); for $C^\infty$ boundary with positive curvature, the two-term stationary-phase asymptotics of $\widehat{\chi_K}$
  (Hlawka 1950, Herz 1962), with $|\widehat{\chi_K}(\zeta)|\le C_K|\zeta|^{-3/2}$; used in `constructor_A.md` as (F4), normalisation checked against the disc.
  For every planar convex $K$: $|\widehat{\chi_K}(r\omega)|\le\frac3r[\text{lengths of the chords at depth }\frac1r\text{ in directions }\pm\omega]$ (Podkorytov; proof written in
  `constructor_A.md` §6A, Lemma G1).

## 4. Case split

- (i) Convex polygons (any number of sides and slopes). Expected: (P) with explicit absolute constants from the project's Lemma 10 +
  triangle inequality over peaks ($\|f_\Gamma\|_1\le\frac4{\pi^3}\log^2\lambda+O_W(\log\lambda)$) + $\mathcal M_\alpha\ge\frac4\pi$. Tractable.
- (ii) $C^2$ convex domains with curvature in $[\kappa_0,\kappa_1]$: both sides $\asymp\lambda^{1/2}$; are the ratios bounded by absolute constants,
  or only by constants depending on the pinching $\kappa_1/\kappa_0$ (eccentricity)? Key test: axis-parallel ellipses $x^2/a^2+y^2/b^2\le1$, $a\gg b$:
  $\widetilde L_\lambda\asymp(\lambda b)^{1/2}$ with absolute constants (affine change of variables), while a random-phase model of the lattice
  correction predicts $L_\lambda\asymp(\lambda b)^{1/2}\log(a/b)$ — which would refute (P+).
- (iii) General convex $W$ (flat and curved parts, infinitely many sides): depends on (ii); (P−) may survive.

## 5. Forbidden / false routes

- $L^2$ Cauchy–Schwarz for $\mathcal D_\lambda-\widetilde{\mathcal D}_\lambda$ on $Q$ gives $\lesssim(\lambda\,\mathrm{perimeter})^{1/2}$: right order only for "round" $W$; useless
  for flat parts (truth $\log^2\lambda$) and for eccentric $W$ (loses $(a/b)^{1/2}$).
- Poisson summation $\mathcal D_\lambda=\sum_{n\in\mathbb Z^2}\widetilde{\mathcal D}_\lambda(\cdot+n)$ with the triangle inequality diverges ($\int_{\mathbb R^2}|\widehat{\chi_W}|=\infty$); cancellation is essential.
- Affine invariance: $\widetilde L_\lambda$ is affine-friendly but $L_\lambda$ is not ($\mathbb Z^2$ is fixed); orientation of flat/curved parts relative to $\mathbb Z^2$ matters.
- Numerics at accessible $\lambda$: evidence only.

## 6. Claims ledger

Statuses after the first pass of constructor A (2026-12-07); "[proved]" means a complete proof is written in `constructor_A.md`,
not yet audited or blindly reconstructed (ROLES.md standard not yet met).

| id | claim | status |
|---|---|---|
| D1 | Convex polygons: $(1-o(1))\widetilde L_\lambda\le L_\lambda\le\widetilde L_\lambda+\frac{4s_{\rm irr}}{\pi^3}\log^2\lambda+O_W(\log\lambda)\le(5+o(1))\widetilde L_\lambda$; $3$ instead of $5$ without parallel sides; lower constant $1$ optimal | [conditional on polygon-lebesgue Lemmas 1, 2′, 7′, 10 (fix F1), Prop. 12(a)] (constructor_A §2, Theorem A) |
| D2 | Axis-parallel ellipses $E_{a,b}$, $a\ge b$: $1.80\sqrt b\le\lim_\lambda\lambda^{-1/2}\widetilde L_\lambda\le3.01\sqrt b$ (same lower bound for every orientation; upper $3.58\sqrt b$) | [proved] (constructor_A §4, §5) |
| D3 | Axis-parallel ellipses: $\max\{1,0.0864\log\frac a{2b}\}\le\lim L_\lambda/\widetilde L_\lambda\le3.12+0.434\log^+\frac a{2b}$; hence **(P+) fails, the answer to (P) is no** | [proved] (constructor_A §4, Corollary C) |
| D4 | $C^\infty$ convex $W$ with positive curvature: $\liminf L_\lambda/\widetilde L_\lambda\ge1$, $\limsup\le1+(\rho_{\max}/(\pi\rho_{\min}))^{1/2}$; with D3, constants must depend on the curvature pinching | [proved, using the classical asymptotics (F4)] (constructor_A §6, Theorem E) |
| D5 | (P−) for general convex $W$ (conjecture: $\liminf L_\lambda/\widetilde L_\lambda\ge1$) | open; holds on average over lattice translates for every $W$ ([proved], constructor_A §7, Remark F); open cases and smallest missing lemma in constructor_A §7; stadiums and circular segments $L/\widetilde L\approx1.09$–$1.10$ at $\lambda\approx160$ [numerical] |
| D6 | Centred ellipses, any orientation: $\lambda^{-1/2}L_\lambda\to\Lambda=\int_Q\mathbb E|\sum_nA(\xi+n)\cos2\pi\theta_n|$, $\lambda^{-1/2}\widetilde L_\lambda\to\frac2\pi\int_QA$, $A=\frac{|E|}{\pi^2}h_E^{-3/2}$; $\Lambda>\widetilde\Lambda$ | [proved] (constructor_A §3, Theorem B); formulas checked to $\approx0.5\%$ [numerical] |
| D7 | Centred ellipses: $\lim L/\widetilde L\le1.12+0.60\sqrt{a/b}$; $\ge c_v(a/b)^{1/4}$ if the minor axis has badly approximable slope | [proved] (constructor_A §5, Proposition D) |
| D8 | Axis-parallel slope: $\lim L/\widetilde L\approx0.169\log\frac ab$ (real-Gaussian value) | [numerical] (fit $0.511/2.95\approx0.173$) |
| D9 | Class $\mathcal K$ ($\partial W$ = finitely many segments and $C^\infty$ arcs of curvature $>0$, at least one arc, corners allowed; e.g. stadiums): $\widetilde L_\lambda\asymp_W\lambda^{1/2}$ and $\liminf L_\lambda/\widetilde L_\lambda\ge1$ | [proved, using (F4) locally] (constructor_A §6A, Theorem G) |

## 7. Outcome of the first pass (constructor A)

(P) has a negative answer: within axis-parallel centred ellipses $\lim_\lambda L_\lambda/\widetilde L_\lambda\to\infty$ as $a/b\to\infty$ (D3). The lower half (P−) survives
in all proved cases (polygons D1, conditionally; smooth positively curved domains D4; boundaries made of segments and curved arcs D9;
centred ellipses D6) with constant $1$. Open: (P−) for general convex $W$ (degenerate curvature at finitely many points, expected routine;
infinitely many sides or singular curvature measure, no mechanism). Next steps: hostile audit of Theorems B, E, G and Corollary C; blind
reconstruction of Corollary C; literature check whether the ellipse phenomenon (lattice-orientation dependence of Lebesgue constants of
elliptic partial sums) is known.

## 8. Verification outcome (2026-12-07 00:16 PT)
D3 (and D6 for axis-parallel ellipses, the disc included): **verified** (hostile VALID + blind VALID, level 1) — the answer to (P) is NO.
D2, D4, D6 (all orientations), D7, D9, Remark F: hostile VALID only. D1: conditional, VALID WITH FIXES (fix A1 applied in constructor_A.md).
Literature fix L1 (Babenko–Shapiro problem for the disc; Podkorytov 1977, Yudin–Yudin 1977, Liflyand–Podkorytov–Skopina 2026) recorded in
constructor_A.md, post-audit fixes. D5 ((P−) for general convex W) open.

