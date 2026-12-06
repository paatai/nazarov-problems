# Open problems from Fedor Nazarov's papers

Private collection of open problems, questions and conjectures stated in Fedor Nazarov's papers
(and problems attributed to him in later papers), with a literature check of their status as of
December 2026 and the progress made in the NAZAROV72 project. Built from `problems.yaml` by
`scripts/build.sh`; each problem has a PDF with the verbatim statement, a precise restatement,
previous results and our progress.

Supporting files: [CATALOG.md](CATALOG.md) (paper-by-paper catalogue), [OPEN_STATUS.md](OPEN_STATUS.md)
(openness checks), [PROGRESS.md](PROGRESS.md) (log), [REPORT.md](REPORT.md) (final report), `targets/` (attack notes and audits).

Progress labels: **verified** (passed hostile audit and blind reconstruction), **claimed, audit pending**,
**conditional on X**, **gap found**, **No progress yet.**

## Open, partially solved and unclear problems (195)

### Weighted inequalities, Bellman functions and dyadic analysis

| ID | Problem | Source (year) | Literature status | Our progress | PDF |
|---|---|---|---|---|---|
| N002 | is the strong (A_{p,0}) condition sufficient for anything when dim E = ∞? | Nazarov–Treil' (1996) | UNCLEAR | No progress yet. | [PDF](problems/N002-is-the-strong-a-p-0-condition-sufficient-for-any/problem.pdf) |
| N004 | two-weight L^p (p ≠ 2) bounds for the Haar multiplier family: is the copied list equivalent? | Nazarov–Treil–Volberg (1997) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N004-two-weight-l-p-p-2-bounds-for-the-haar-multiplie/problem.pdf) |
| N005 | are the five conditions independent? | Nazarov–Treil–Volberg (1997) | STILL OPEN | No progress yet. | [PDF](problems/N005-are-the-five-conditions-independent/problem.pdf) |
| N006 | are the Green-potential sufficient conditions for the two-weight Hilbert transform necessary? | Nazarov–Treil–Volberg (1997) | STILL OPEN | No progress yet. | [PDF](problems/N006-are-the-green-potential-sufficient-conditions-fo/problem.pdf) |
| N010 | characterize the measures that embed analytic vector functions | Nazarov–Treil–Volberg (1997) | STILL OPEN | No progress yet. | [PDF](problems/N010-characterize-the-measures-that-embed-analytic-ve/problem.pdf) |
| N012 | is solvability of the (interpreted) Bellman equation necessary or sufficient? | Nazarov–Treil–Volberg (2001) | UNCLEAR | No progress yet. | [PDF](problems/N012-is-solvability-of-the-interpreted-bellman-equati/problem.pdf) |
| N013 | operators that almost intertwine two singular unitary operators | Nazarov–Volberg (2002) | UNCLEAR | No progress yet. | [PDF](problems/N013-operators-that-almost-intertwine-two-singular-un/problem.pdf) |
| N015 | the Iwaniec conjecture ‖B‖_{L^p→L^p} = p* − 1 for the Beurling–Ahlfors transform | Volberg–Nazarov (2004) | UNCLEAR | No progress yet. | [PDF](problems/N015-the-iwaniec-conjecture-b-l-p-l-p-p-1-for-the-beu/problem.pdf) |
| N016 | how to use Burkholder's function without subordination | Volberg–Nazarov (2004) | UNCLEAR | No progress yet. | [PDF](problems/N016-how-to-use-burkholder-s-function-without-subordi/problem.pdf) |
| N017 | real-variable two-weight characterization for Calderón–Zygmund operators (background) | Nazarov–Treil–Volberg (2007) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N017-real-variable-two-weight-characterization-for-ca/problem.pdf) |
| N018 | can one bump only one weight? | Nazarov–Reznikov–Treil–Volberg (2012) | STILL OPEN | No progress yet. | [PDF](problems/N018-can-one-bump-only-one-weight/problem.pdf) |
| N019 | how can one bump general (non-absolutely-continuous) measures? | Nazarov–Reznikov–Treil–Volberg (2012) | UNCLEAR | No progress yet. | [PDF](problems/N019-how-can-one-bump-general-non-absolutely-continuo/problem.pdf) |
| N020 | the one-sided (separated) bump conjecture | Nazarov–Reznikov–Volberg (2013) | UNCLEAR | No progress yet. | [PDF](problems/N020-the-one-sided-separated-bump-conjecture/problem.pdf) |
| N021 | can the ε-integrability restriction in Theorem 3.1 be removed? | Nazarov–Reznikov–Volberg (2013) | UNCLEAR | No progress yet. | [PDF](problems/N021-can-the-integrability-restriction-in-theorem-3-1/problem.pdf) |
| N022 | does the Bellman function B with properties (27) exist? | Nazarov–Reznikov–Volberg (2013) | STILL OPEN | No progress yet. | [PDF](problems/N022-does-the-bellman-function-b-with-properties-27-e/problem.pdf) |
| N023 | Lerner's inequality for the centered maximal function (\(n=1\), \(n=2\), and \(n\ge3\) with \(1<p<n/(n-2)\)) | Ivanisvili–Jaye–Nazarov (2013) | PARTIALLY SOLVED | No progress yet. | (pending) |
| N024 | is \((p/(p-1))^{1/p}\) sharp for the uncentered maximal function on \(\mathbb R\) and over parallelepipeds? | Ivanisvili–Jaye–Nazarov (2013) | STILL OPEN | No progress yet. | (pending) |
| N026 | does allowing multipliers \(\|\varepsilon_J\|\le1\) instead of \(\pm1\) change the weighted weak-type norm? | Nazarov–Reznikov–Vasyunin–Volberg (2015) | PARTIALLY SOLVED | No progress yet. | (pending) |
| N027 | a Bellman function for the weighted weak-type estimate (sharp supersolution; Monge–Ampère problem for \(\mathbf B_Q\)) | Nazarov–Reznikov–Vasyunin–Volberg (2015) | STILL OPEN | No progress yet. | (pending) |
| N028 | what information is lost when Calderón–Zygmund operators are replaced by sparse operators? | Lerner–Nazarov (2015) | UNCLEAR | No progress yet. | (pending) |
| N029 | the true dependence of \(A(n,p,\lambda)-1\) on the dimension \(n\) and on \(\lambda\) | Ivanisvili–Jaye–Nazarov (2016) | STILL OPEN | No progress yet. | (pending) |
| N031 | better matrix-weighted estimates for (positive) sparse operators | Nazarov–Petermichl–Treil–Volberg (2017) | STILL OPEN | No progress yet. | (pending) |
| N032 | does scalar sparse domination imply convex body domination? | Nazarov–Petermichl–Treil–Volberg (2017) | PARTIALLY SOLVED | No progress yet. | (pending) |
| N033 | the exact constant \(c\) in \(\mathbb B=c\,\Phi\) on \([\sqrt3,\infty)\) (Chang–Wilson–Wolff Bellman function) | Nazarov–Vasyunin–Volberg (2022) | STILL OPEN | No progress yet. | (pending) |
| N034 | what is \(\mathbb B\) on \((1,\sqrt3)\)? | Nazarov–Vasyunin–Volberg (2022) | STILL OPEN | No progress yet. | (pending) |

### Nonhomogeneous harmonic analysis, Riesz transforms and rectifiability

| ID | Problem | Source (year) | Literature status | Our progress | PDF |
|---|---|---|---|---|---|
| N036 | Mutual (non-)implications between four weak-boundedness conditions | Nazarov–Treil–Volberg (2003) | STILL OPEN | No progress yet. | [PDF](problems/N036-mutual-non-implications-between-four-weak-bounde/problem.pdf) |
| N037 | Multidimensional curvature-type criterion for \(L^2\)-boundedness of Riesz transforms | Nazarov–Volberg (2008) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N037-multidimensional-curvature-type-criterion-for-l/problem.pdf) |
| N038 | Exact rate of decay of \(\mathrm{Fav}(\mathcal K_n)\) | Nazarov–Peres–Volberg (2008) | STILL OPEN | No progress yet. | [PDF](problems/N038-exact-rate-of-decay-of-fav-k-n/problem.pdf) |
| N040 | Beating the \(n^{-1/4}\) barrier for the upper bound | Nazarov–Peres–Volberg (2008) | UNCLEAR | No progress yet. | [PDF](problems/N040-beating-the-n-1-4-barrier-for-the-upper-bound/problem.pdf) |
| N041 | Mateu–Prat–Verdera conjecture for non-integer \(s\) | Eiderman–Nazarov–Volberg (2008) | STILL OPEN | No progress yet. | [PDF](problems/N041-mateu-prat-verdera-conjecture-for-non-integer-s/problem.pdf) |
| N044 | A direct proof that \(A_2\) implies Helson–Szegő | Nazarov–Treil–Volberg (2010) | UNCLEAR | No progress yet. | [PDF](problems/N044-a-direct-proof-that-a-2-implies-helson-szeg/problem.pdf) |
| N045 | Unboundedness of the \(s\)-Riesz transform of \(s\)-dimensional measures for non-integer \(s\in(1,d-1)\) | Eiderman–Nazarov–Volberg (2011) | STILL OPEN | No progress yet. | [PDF](problems/N045-unboundedness-of-the-s-riesz-transform-of-s-dime/problem.pdf) |
| N046 | David–Semmes problem in codimension > 1 (AD-regular case) | Nazarov–Tolsa–Volberg (2012) | UNCLEAR | No progress yet. | [PDF](problems/N046-david-semmes-problem-in-codimension-1-ad-regular/problem.pdf) |
| N047 | Maximum principle for Riesz transforms below codimension 1 | Nazarov–Tolsa–Volberg (2012) | STILL OPEN | No progress yet. | [PDF](problems/N047-maximum-principle-for-riesz-transforms-below-cod/problem.pdf) |
| N049 | Hofmann's local Tb problem without buffering, super-duality range | Hytönen–Nazarov (2012) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N049-hofmann-s-local-tb-problem-without-buffering-sup/problem.pdf) |
| N050 | Rectifiability from a bounded \(n\)-Riesz transform in codimension > 1, non-AD-regular version | Nazarov–Tolsa–Volberg (2012) | STILL OPEN | No progress yet. | [PDF](problems/N050-rectifiability-from-a-bounded-n-riesz-transform/problem.pdf) |
| N051 | Flatness of AD-regular reflectionless measures for the \(n\)-Riesz transform (higher-dimensional Jaye–Nazarov scheme) | Jaye–Nazarov (2013) | STILL OPEN | No progress yet. | [PDF](problems/N051-flatness-of-ad-regular-reflectionless-measures-f/problem.pdf) |
| N052 | Classification of reflectionless measures for the \(s\)-Riesz transform | Jaye–Nazarov (2013) | PARTIALLY SOLVED | No progress yet. | (pending) |
| N053 | An AD-regular purely unrectifiable measure with bounded \(\bar z/z^2\) singular integral? | Jaye–Nazarov (2013) | STILL OPEN | No progress yet. | (pending) |
| N054 | Measures in \(\mathbb C\) whose principal-value Cauchy transform vanishes a.e. on the measure | Jaye–Nazarov (2014) | STILL OPEN | No progress yet. | (pending) |
| N055 | Growth at infinity of nonzero reflectionless measures for \(R^s\), \(1<s<d-1\) | Jaye–Nazarov (2015) | STILL OPEN | No progress yet. | (pending) |
| N056 | Does boundedness of all homogeneous odd CZOs imply the Wolff energy bound? | Jaye–Nazarov (2016) | STILL OPEN | No progress yet. | (pending) |
| N058 | Direct proof of the implications between square-function and SIO boundedness | Jaye–Nazarov–Tolsa (2016) | UNCLEAR | No progress yet. | (pending) |
| N059 | Structure of \(\varphi\)-symmetric measures | Jaye–Nazarov–Tolsa (2016) | STILL OPEN | No progress yet. | (pending) |
| N060 | Full description of reflectionless measures for \(R^s\), \(s\in(d-1,d)\), without the growth condition | Jaye–Nazarov–Reguera–Tolsa (2016) | STILL OPEN | No progress yet. | (pending) |

### Random analytic functions and random zeros

| ID | Problem | Source (year) | Literature status | Our progress | PDF |
|---|---|---|---|---|---|
| N061 | $\kappa(\rho)\to1$ as $\rho\to0$ in coarse equidistribution of the argument | Nazarov–Sodin (2004) | STILL OPEN | No progress yet. | [PDF](problems/N061-1-as-0-in-coarse-equidistribution-of-the-argumen/problem.pdf) |
| N062 | Marshall–Smith angular-mass inequality without univalence | Nazarov–Sodin (2004) | STILL OPEN | No progress yet. | [PDF](problems/N062-marshall-smith-angular-mass-inequality-without-u/problem.pdf) |
| N063 | Matching or transport to GEF zeros (and to $\mathcal S$, $\mathcal G$) with tails $e^{-cR^4}$ | Nazarov–Sodin–Volberg (2005) | STILL OPEN | No progress yet. | [PDF](problems/N063-matching-or-transport-to-gef-zeros-and-to-s-g-wi/problem.pdf) |
| N064 | Tail of the length of the gradient curve to the sink | Nazarov–Sodin–Volberg (2005) | STILL OPEN | No progress yet. | [PDF](problems/N064-tail-of-the-length-of-the-gradient-curve-to-the/problem.pdf) |
| N065 | $\mathbb EN_z=8/3$ | Nazarov–Sodin–Volberg (2005) | PARTIALLY SOLVED | claimed, audit pending | [PDF](problems/N065-en-z-8-3/problem.pdf) |
| N066 | Tails of the number $N_z$ of neighbouring basins | Nazarov–Sodin–Volberg (2005) | STILL OPEN | No progress yet. | [PDF](problems/N066-tails-of-the-number-n-z-of-neighbouring-basins/problem.pdf) |
| N067 | Number $M$ of basins meeting at a local maximum: mean $8$ and tails | Nazarov–Sodin–Volberg (2005) | PARTIALLY SOLVED | claimed, audit pending | [PDF](problems/N067-number-m-of-basins-meeting-at-a-local-maximum-me/problem.pdf) |
| N068 | Almost-sure topological restrictions on finite parts of the skeleton | Nazarov–Sodin–Volberg (2005) | STILL OPEN | No progress yet. | [PDF](problems/N068-almost-sure-topological-restrictions-on-finite-p/problem.pdf) |
| N069 | Skeletons realized for $N$ uniform points on the sphere | Nazarov–Sodin–Volberg (2005) | STILL OPEN | No progress yet. | [PDF](problems/N069-skeletons-realized-for-n-uniform-points-on-the-s/problem.pdf) |
| N070 | Asymptotic normality of $n(R,h)$ for every $h\in C^1_0$ | Nazarov–Sodin (2010) | STILL OPEN | No progress yet. | [PDF](problems/N070-asymptotic-normality-of-n-r-h-for-every-h-c-1-0/problem.pdf) |
| N071 | Is $R^\alpha\sigma(R,h)\to\infty$ sufficient for normality when $h\in C^\alpha_0$? | Nazarov–Sodin (2010) | STILL OPEN | No progress yet. | [PDF](problems/N071-is-r-r-h-sufficient-for-normality-when-h-c-0/problem.pdf) |
| N072 | Normality for $h\in C^\alpha\cap L^2_0$, $-1<\alpha<0$ | Nazarov–Sodin (2010) | STILL OPEN | No progress yet. | [PDF](problems/N072-normality-for-h-c-l-2-0-1-0/problem.pdf) |
| N073 | Zeros as weakly correlated perturbations of the lattice | Nazarov–Sodin (2010) | STILL OPEN | No progress yet. | [PDF](problems/N073-zeros-as-weakly-correlated-perturbations-of-the/problem.pdf) |
| N076 | Exact constants in the Jancovici–Lebowitz–Manificat law | Nazarov–Sodin (2010) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N076-exact-constants-in-the-jancovici-lebowitz-manifi/problem.pdf) |
| N077 | Tsirelson's moderate deviations under the natural condition $t/r\to0$ | Nazarov–Sodin (2010) | STILL OPEN | No progress yet. | (pending) |
| N078 | Large and huge deviations for smooth linear statistics ($t\gtrsim r$) | Nazarov–Sodin (2010) | STILL OPEN | No progress yet. | (pending) |
| N079 | Range of Gaussian Taylor series in the critical regime (Question 1.4) | Nazarov–Nishry–Sodin (2013) | UNCLEAR | No progress yet. | (pending) |
| N080 | Sharp exponent in the distributional inequality for Rademacher Fourier series | Nazarov–Nishry–Sodin (2013) | STILL OPEN | No progress yet. | (pending) |

### Nodal sets, eigenfunctions and unique continuation

| ID | Problem | Source (year) | Literature status | Our progress | PDF |
|---|---|---|---|---|---|
| N081 | Remove the $\sqrt{\log\log\lambda}$ loss in the local asymmetry bound on smooth surfaces | Nazarov–Polterovich–Sodin (2004) | STILL OPEN | No progress yet. | [PDF](problems/N081-remove-the-loss-in-the-local-asymmetry-bound-on/problem.pdf) |
| N082 | Can the quasiconformal map in $F=\varphi\,(U\circ h)$ be chosen bi-Lipschitz with controlled differential? | Nazarov–Polterovich–Sodin (2004) | STILL OPEN | No progress yet. | [PDF](problems/N082-can-the-quasiconformal-map-in-f-u-h-be-chosen-bi/problem.pdf) |
| N083 | At which scale does local quasisymmetry break? Can the $1/\log\lambda$ asymmetry occur at wavelength scale? | Nazarov–Polterovich–Sodin (2004) | STILL OPEN | No progress yet. | [PDF](problems/N083-at-which-scale-does-local-quasisymmetry-break-ca/problem.pdf) |
| N084 | Optimal lower bound for $\operatorname{Vol}\{u>0\}$ in terms of doubling for harmonic functions, $n\ge3$ (and asymmetry of eigenfunctions in dimension $\ge3$) | Nazarov–Polterovich–Sodin (2004) | UNCLEAR | No progress yet. | [PDF](problems/N084-optimal-lower-bound-for-vol-u-0-in-terms-of-doub/problem.pdf) |
| N086 | Yau's conjecture, upper bound (surfaces: via mean doubling; all dimensions) | Nazarov–Polterovich–Sodin (2004) | STILL OPEN | No progress yet. | [PDF](problems/N086-yau-s-conjecture-upper-bound-surfaces-via-mean-d/problem.pdf) |
| N087 | Improve $c(\varepsilon)\gtrsim\varepsilon^{15}$ in the exponential concentration of $N(f_n)/n^2$ | Nazarov–Sodin (2007) | STILL OPEN | No progress yet. | [PDF](problems/N087-improve-c-15-in-the-exponential-concentration-of/problem.pdf) |
| N088 | Variance $\sim bn^2$ and Gaussian fluctuations of $N(f_n)$ (Bogomolny–Schmit) | Nazarov–Sodin (2007) | STILL OPEN | No progress yet. | [PDF](problems/N088-variance-bn-2-and-gaussian-fluctuations-of-n-f-n/problem.pdf) |
| N089 | Sharp asymptotic upper bound for the number of nodal components of spherical harmonics | Nazarov–Sodin (2010) | STILL OPEN | No progress yet. | [PDF](problems/N089-sharp-asymptotic-upper-bound-for-the-number-of-n/problem.pdf) |
| N091 | Mean number of large nodal components (diameter $\asymp n^{-\alpha}$) | Nazarov–Sodin (2010) | STILL OPEN | No progress yet. | [PDF](problems/N091-mean-number-of-large-nodal-components-diameter-n/problem.pdf) |
| N092 | Nodal components of high-energy eigenfunctions on a perturbed sphere | Nazarov–Sodin (2010) | UNCLEAR | No progress yet. | [PDF](problems/N092-nodal-components-of-high-energy-eigenfunctions-o/problem.pdf) |
| N093 | Is the nodal domain containing the origin a.s. of finite volume? Tails of $\operatorname{vol}(G_0)$ | Nazarov–Sodin (2015) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N093-is-the-nodal-domain-containing-the-origin-a-s-of/problem.pdf) |
| N094 | Variance of the total number of nodal components for tame ensembles on manifolds | Nazarov–Sodin (2015) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N094-variance-of-the-total-number-of-nodal-components/problem.pdf) |
| N095 | Exponential concentration of the number of nodal components | Nazarov–Sodin (2015) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N095-exponential-concentration-of-the-number-of-nodal/problem.pdf) |
| N096 | Order of growth of $\operatorname{Var}N(f_n)$ (Bogomolny–Schmit: $n^{2\pm\epsilon}$) | Nazarov–Sodin (2020) | STILL OPEN | No progress yet. | [PDF](problems/N096-order-of-growth-of-var-n-f-n-bogomolny-schmit-n/problem.pdf) |
| N097 | Landis' conjecture (sharp exponential form) for real potentials in the plane | Logunov–Malinnikova–Nadirashvili–Nazarov (2020) | UNCLEAR | No progress yet. | [PDF](problems/N097-landis-conjecture-sharp-exponential-form-for-rea/problem.pdf) |
| N098 | Landis' conjecture for real potentials in dimensions $n\ge3$ | Logunov–Malinnikova–Nadirashvili–Nazarov (2020) | UNCLEAR | No progress yet. | [PDF](problems/N098-landis-conjecture-for-real-potentials-in-dimensi/problem.pdf) |
| N099 | Is the boundary doubling index uniformly bounded in Lipschitz domains? | Logunov–Malinnikova–Nadirashvili–Nazarov (2021) | STILL OPEN | No progress yet. | [PDF](problems/N099-is-the-boundary-doubling-index-uniformly-bounded/problem.pdf) |
| N100 | Boundary uniqueness conjecture (Lin) for harmonic functions in Lipschitz domains | Logunov–Malinnikova–Nadirashvili–Nazarov (2021) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N100-boundary-uniqueness-conjecture-lin-for-harmonic/problem.pdf) |

### Convex and geometric analysis

| ID | Problem | Source (year) | Literature status | Our progress | PDF |
|---|---|---|---|---|---|
| N101 | Reinhardt's problem (the smoothed octagon is the worst packer) | Nazarov (1986) | UNCLEAR | No progress yet. | [PDF](problems/N101-reinhardt-s-problem-the-smoothed-octagon-is-the/problem.pdf) |
| N104 | deriving the sharp dimensional dilation inequality from the dimension-free one | Bobkov–Nazarov (2008) | UNCLEAR | No progress yet. | [PDF](problems/N104-deriving-the-sharp-dimensional-dilation-inequali/problem.pdf) |
| N105 | a transport proof of the sharp dilation inequalities | Bobkov–Nazarov (2008) | STILL OPEN | No progress yet. | [PDF](problems/N105-a-transport-proof-of-the-sharp-dilation-inequali/problem.pdf) |
| N106 | symmetric Mahler conjecture | Nazarov–Petrov–Ryabogin–Zvavitch (2009) | UNCLEAR | No progress yet. | [PDF](problems/N106-symmetric-mahler-conjecture/problem.pdf) |
| N107 | fixed and periodic points of the intersection body operator (Lutwak; FNRZ) | Fish–Nazarov–Ryabogin–Zvavitch (2010) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N107-fixed-and-periodic-points-of-the-intersection-bo/problem.pdf) |
| N108 | fixed points of the projection body operator | Fish–Nazarov–Ryabogin–Zvavitch (2010) | STILL OPEN | No progress yet. | [PDF](problems/N108-fixed-points-of-the-projection-body-operator/problem.pdf) |
| N109 | Bonnesen–Klee uniqueness from maximal sections and projections in odd dimensions | Nazarov–Ryabogin–Zvavitch (2011) | STILL OPEN | No progress yet. | (pending) |
| N110 | constant maximal sections together with constant projections | Nazarov–Ryabogin–Zvavitch (2011) | STILL OPEN | No progress yet. | (pending) |
| N112 | the fifth Busemann–Petty problem | Alfonseca–Nazarov–Ryabogin–Yaskin (2021) | STILL OPEN | No progress yet. | (pending) |
| N113 | the eighth Busemann–Petty problem | Alfonseca–Nazarov–Ryabogin–Yaskin (2021) | STILL OPEN | No progress yet. | (pending) |
| N114 | Gardner's Problem 7.6 (existence): constant perimeters of central sections | Alfonseca–Nazarov–Ryabogin–Yaskin (2023) | STILL OPEN | No progress yet. | (pending) |
| N115 | Gardner's Problem 7.6 (uniqueness) | Alfonseca–Nazarov–Ryabogin–Yaskin (2023) | STILL OPEN | No progress yet. | (pending) |
| N116 | the planar Barker–Larman problem | Alfonseca–Nazarov–Ryabogin–Yaskin (2023) | STILL OPEN | No progress yet. | (pending) |
| N118 | the Koldobsky–Paouris–Zymonopoulou conjecture (Busemann's inequality for k-intersection bodies) | Alfonseca–Nazarov–Ryabogin–Yaskin (2023) | STILL OPEN | No progress yet. | (pending) |
| N120 | the sharp constant in NRY's auxiliary inequality (**) (suspected 1/12) | Nazarov–Ryabogin–Yaskin (2023) | STILL OPEN | No progress yet. | (pending) |
| N121 | other size functionals and other pairs of centers (A25 in general) | Nazarov–Ryabogin–Yaskin (2023) | PARTIALLY SOLVED | No progress yet. | (pending) |
| N122 | the Blaschke–Lebesgue problem in dimensions n ≥ 3 | Arman et al. (2024) | STILL OPEN | No progress yet. | (pending) |
| N123 | restricted versions of the homothety conjecture for bodies of flotation (symmetric planar global case) | Alfonseca et al. (2026) | STILL OPEN | No progress yet. | (pending) |
| N124 | a continuum of affinely inequivalent non-elliptic solutions | Alfonseca et al. (2026) | STILL OPEN | verified (passed hostile audit and blind reconstruction) | (pending) |

### Uncertainty principles, exponential sums and quasianalyticity

| ID | Problem | Source (year) | Literature status | Our progress | PDF |
|---|---|---|---|---|---|
| N125 | Zeros of exponential sums with bounded complex frequencies in discs of radius δl | Nazarov (1992) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N125-zeros-of-exponential-sums-with-bounded-complex-f/problem.pdf) |
| N127 | Kislyakov-type conjecture: Λ(p)-sets versus uniform log-integrability | Nazarov (1992) | STILL OPEN | No progress yet. | [PDF](problems/N127-kislyakov-type-conjecture-p-sets-versus-uniform/problem.pdf) |
| N128 | Havin's question: log-integrability for Zygmund-lacunary spectra | Nazarov (1992) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N128-havin-s-question-log-integrability-for-zygmund-l/problem.pdf) |
| N129 | Sharp constant in Turán's lemma | Nazarov (1992) | STILL OPEN | No progress yet. | [PDF](problems/N129-sharp-constant-in-tur-n-s-lemma/problem.pdf) |
| N130 | One-sided uncertainty principle for decay in distribution | Nazarov (1992) | STILL OPEN | No progress yet. | [PDF](problems/N130-one-sided-uncertainty-principle-for-decay-in-dis/problem.pdf) |
| N131 | Sharp exponent in the Amrein–Berthier–Nazarov inequality (π/2 conjecture) | Nazarov (1993) | STILL OPEN | No progress yet. | [PDF](problems/N131-sharp-exponent-in-the-amrein-berthier-nazarov-in/problem.pdf) |
| N132 | Quantitative Zygmund theorem for a union of two Zygmund spectra | Nazarov (1993) | STILL OPEN | No progress yet. | (pending) |
| N133 | Optimal exponent β* in the quantitative Zygmund theorem | Nazarov (1993) | STILL OPEN | No progress yet. | (pending) |
| N134 | Semi-one-sided uniqueness without the logarithmic factor | Nazarov (1993) | STILL OPEN | No progress yet. | (pending) |
| N135 | Can L_λ/log²λ converge for a polygon with an irrational slope? | Nazarov–Podkorytov (1995) | STILL OPEN | No progress yet. | (pending) |
| N136 | Do the almost-sure liminf and limsup coincide (ω = Ω)? | Nazarov–Podkorytov (1995) | STILL OPEN | No progress yet. | (pending) |
| N137 | Discrete versus continuous Dirichlet kernels for convex domains | Nazarov–Podkorytov (1995) | STILL OPEN | No progress yet. | (pending) |
| N138 | Littlewood-type L¹ inequality for 1-separated real frequencies on an interval of length exactly 1 | Nazarov (1995) | STILL OPEN | No progress yet. | (pending) |
| N139 | Is U(𝕋) large for Bessel systems with ∫\|ψ_j\| ≥ β? | Nazarov (1997) | STILL OPEN | No progress yet. | (pending) |
| N140 | Is H^∞(𝔻) large in H²(𝔻)? | Nazarov (1997) | STILL OPEN | No progress yet. | (pending) |
| N141 | Duality characterization of large spaces (believed false by the author) | Nazarov (1997) | STILL OPEN | No progress yet. | (pending) |
| N142 | Is largeness determined by finite subsystems? | Nazarov (1997) | STILL OPEN | No progress yet. | (pending) |
| N143 | Bounding the Bang degree by the degree or by the Bernstein degree | Nazarov–Sodin–Volberg (2002) | UNCLEAR | No progress yet. | (pending) |
| N144 | Calculus of the Bang degree | Nazarov–Sodin–Volberg (2002) | UNCLEAR | No progress yet. | (pending) |
| N145 | Invariance of the Bang degree under real-analytic diffeomorphisms | Nazarov–Sodin–Volberg (2002) | UNCLEAR | No progress yet. | (pending) |
| N146 | Level sets of logarithmic potentials and the "ideal" bound \|E\|^c | Borichev–Nazarov–Sodin (2003) | STILL OPEN | No progress yet. | (pending) |
| N147 | Disc version with capacity | Borichev–Nazarov–Sodin (2003) | UNCLEAR | No progress yet. | (pending) |
| N148 | Constructive proof and sharp quantitative form of Beurling's theorem | Borichev–Nazarov–Sodin (2003) | UNCLEAR | No progress yet. | (pending) |

### Approximation theory and Fourier analysis

| ID | Problem | Source (year) | Literature status | Our progress | PDF |
|---|---|---|---|---|---|
| N149 | Jacobi counterpart of Simon's higher-order Szegő conjecture via ⟨A(J₀)dj, dj⟩ | Nazarov–Peherstorfer–Volberg–Yuditskii (2003) | UNCLEAR | No progress yet. | [PDF](problems/N149-jacobi-counterpart-of-simon-s-higher-order-szeg/problem.pdf) |
| N150 | Common approach to BM1 (positive majorants) and BM2 (majorants vanishing on Λ) | Mashreghi–Nazarov–Havin (2006) | UNCLEAR | No progress yet. | [PDF](problems/N150-common-approach-to-bm1-positive-majorants-and-bm/problem.pdf) |
| N151 | Real-variable proof of the Beurling–Malliavin "energy" theorem | Mashreghi–Nazarov–Havin (2006) | STILL OPEN | No progress yet. | [PDF](problems/N151-real-variable-proof-of-the-beurling-malliavin-en/problem.pdf) |
| N152 | Does the set of respectable matrix functions have nonempty interior in L^p? | Baratchart–Nazarov–Peller (2008) | STILL OPEN | No progress yet. | [PDF](problems/N152-does-the-set-of-respectable-matrix-functions-hav/problem.pdf) |
| N153 | Erdős–Herzog–Piranian lemniscate conjecture | Fryntov–Nazarov (2008) | UNCLEAR | No progress yet. | [PDF](problems/N153-erd-s-herzog-piranian-lemniscate-conjecture/problem.pdf) |
| N155 | Structure of the Bernstein extremal entire function (Conjecture 7.1) | Nazarov–Peherstorfer–Volberg–Yuditskii (2009) | STILL OPEN | No progress yet. | [PDF](problems/N155-structure-of-the-bernstein-extremal-entire-funct/problem.pdf) |
| N156 | Closed form of the Bernstein constant μ(p) | Nazarov–Peherstorfer–Volberg–Yuditskii (2009) | STILL OPEN | No progress yet. | [PDF](problems/N156-closed-form-of-the-bernstein-constant-p/problem.pdf) |
| N157 | Radial L^p multiplier characterization for all d ≥ 2, 1 < p < 2d/(d+1) | Heo–Nazarov–Seeger (2009) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N157-radial-l-p-multiplier-characterization-for-all-d/problem.pdf) |
| N158 | Sogge's local smoothing conjecture | Heo–Nazarov–Seeger (2009) | UNCLEAR | No progress yet. | [PDF](problems/N158-sogge-s-local-smoothing-conjecture/problem.pdf) |
| N159 | Cone Bochner–Riesz conjecture (a) and its weak-type endpoint (b) | Heo–Nazarov–Seeger (2010) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N159-cone-bochner-riesz-conjecture-a-and-its-weak-typ/problem.pdf) |
| N160 | Range of validity of Hypothesis Sph(p, d) | Heo–Nazarov–Seeger (2010) | STILL OPEN | No progress yet. | [PDF](problems/N160-range-of-validity-of-hypothesis-sph-p-d/problem.pdf) |
| N161 | Spectrum of uniform density zero for a function supported on a set of finite measure | Nazarov–Olevskii (2017) | STILL OPEN | No progress yet. | [PDF](problems/N161-spectrum-of-uniform-density-zero-for-a-function/problem.pdf) |
| N162 | Lebesgue constants of Leja points in the complex plane | Andrievskii–Nazarov (2021) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N162-lebesgue-constants-of-leja-points-in-the-complex/problem.pdf) |
| N163 | Schwartz-convergent interpolation formula for supercritical pairs | Kulikov–Nazarov–Sodin (2023) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N163-schwartz-convergent-interpolation-formula-for-su/problem.pdf) |

### Operator theory and partial differential equations

| ID | Problem | Source (year) | Literature status | Our progress | PDF |
|---|---|---|---|---|---|
| N164 | Global regularity or blow-up for supercritical dissipative SQG ($0<\alpha<\frac12$) | Kiselev–Nazarov–Volberg (2006) | STILL OPEN | No progress yet. | (pending) |
| N165 | Sharpness of the KNV double-exponential gradient bound for critical SQG | Kiselev–Nazarov–Volberg (2006) | PARTIALLY SOLVED | No progress yet. | (pending) |
| N166 | The WAT conjecture | Nazarov–Shapiro (2007) | STILL OPEN | No progress yet. | (pending) |
| N167 | Characterize the strongly asymptotically Toeplitz composition operators when $\varphi(0)\neq0$ | Nazarov–Shapiro (2007) | STILL OPEN | No progress yet. | (pending) |
| N169 | Finite-time blow-up for inviscid SQG from smooth data | Kiselev–Nazarov–Shterenberg (2008) | STILL OPEN | No progress yet. | (pending) |
| N170 | Uniqueness of rough-data ($L^p$) solutions of the critical fractal Burgers equation | Kiselev–Nazarov–Shterenberg (2008) | PARTIALLY SOLVED | No progress yet. | (pending) |
| N171 | Continuity at $t=0$ in $H^r$, $0<r<\frac12$, for the critical fractal Burgers equation | Kiselev–Nazarov–Shterenberg (2008) | STILL OPEN | No progress yet. | (pending) |
| N174 | A probabilistic proof of the conditional-gauge upper bound (reverse Jensen) | Frazier–Nazarov–Verbitsky (2014) | STILL OPEN | No progress yet. | (pending) |
| N177 | A uniform upper bound for the extremal solution of the Gelfand problem with strong advection, for general nonlinearities | Gordon–Moroz–Nazarov (2019) | UNCLEAR | No progress yet. | (pending) |
| N178 | Sharpness of the chemotactic half-time bound $\tau_C\lesssim L^2/\gamma+\log\gamma$ | Kiselev–Nazarov–Ryzhik–Yao (2020) | STILL OPEN | No progress yet. | (pending) |
| N179 | $\gamma$-free $L^1\to L^\infty$ bound for the Fokker–Planck flow with the flat-top logarithmic potential | Kiselev–Nazarov–Ryzhik–Yao (2020) | STILL OPEN | No progress yet. | (pending) |
| N180 | Bounded decaying solutions of $(Ax)'=-x+\mathcal G(x)$ that are not small in $H^1$ | Nazarov–Zumbrun (2022) | STILL OPEN | No progress yet. | (pending) |
| N181 | Backward uniqueness for $(Ax)'=-x+\mathcal G(x)$ under the smoothness condition (1.2) | Nazarov–Zumbrun (2022) | STILL OPEN | No progress yet. | (pending) |
| N182 | Can backward uniqueness fail for Lipschitz $\mathcal G$ with small Lipschitz constant? | Nazarov–Zumbrun (2022) | STILL OPEN | verified (passed hostile audit and blind reconstruction) | (pending) |
| N183 | Existence of large-amplitude Boltzmann shock profiles (the "structure problem") | Nazarov–Zumbrun (2022) | STILL OPEN | No progress yet. | (pending) |

### Probability, combinatorics and the Hamming cube

| ID | Problem | Source (year) | Literature status | Our progress | PDF |
|---|---|---|---|---|---|
| N185 | Bernoulli-factory rate (Δ_n)^α for integer α (Zygmund case) | Holtz–Nazarov–Peres (2008) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N185-bernoulli-factory-rate-n-for-integer-zygmund-cas/problem.pdf) |
| N186 | Bernoulli factories with a finite α-th moment of the number of tosses | Holtz–Nazarov–Peres (2008) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N186-bernoulli-factories-with-a-finite-th-moment-of-t/problem.pdf) |
| N187 | Uniformly bounded orthonormal basis of span{e^{iξ_j x}} after a bounded change of density | Nazarov–Oberlin–Thiele (2009) | STILL OPEN | No progress yet. | [PDF](problems/N187-uniformly-bounded-orthonormal-basis-of-span-e-i/problem.pdf) |
| N188 | Dimension of convolutions of arbitrary self-similar measures (correlation dimension) | Nazarov–Peres–Shmerkin (2009) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N188-dimension-of-convolutions-of-arbitrary-self-simi/problem.pdf) |
| N189 | Is μ_a ∗ μ_b absolutely continuous when d_a + d_b > 1 and log b/log a ∉ ℚ? | Nazarov–Peres–Shmerkin (2009) | STILL OPEN | No progress yet. | [PDF](problems/N189-is-a-b-absolutely-continuous-when-d-a-d-b-1-and/problem.pdf) |
| N190 | Lebesgue measure of C_a + λC_b (Peres–Shmerkin question) and the Pisot case | Nazarov–Peres–Shmerkin (2009) | STILL OPEN | No progress yet. | [PDF](problems/N190-lebesgue-measure-of-c-a-c-b-peres-shmerkin-quest/problem.pdf) |
| N191 | Packing measure of C_a + C_b in the subcritical case | Nazarov–Peres–Shmerkin (2009) | STILL OPEN | No progress yet. | [PDF](problems/N191-packing-measure-of-c-a-c-b-in-the-subcritical-ca/problem.pdf) |
| N193 | Factor-of-IID chromatic number of regular trees | Lyons–Nazarov (2009) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N193-factor-of-iid-chromatic-number-of-regular-trees/problem.pdf) |
| N194 | Invariant random χ-colourings of Cayley graphs (Lyons–Schramm) | Lyons–Nazarov (2009) | UNCLEAR | No progress yet. | [PDF](problems/N194-invariant-random-colourings-of-cayley-graphs-lyo/problem.pdf) |
| N196 | Is the Cayley graph of ℤ the only Cayley graph without an FIID perfect matching? | Lyons–Nazarov (2009) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N196-is-the-cayley-graph-of-the-only-cayley-graph-wit/problem.pdf) |
| N197 | Limiting independence ratio of random regular graphs | Lyons–Nazarov (2009) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N197-limiting-independence-ratio-of-random-regular-gr/problem.pdf) |
| N199 | Persistence Conjecture (weakly reversible mass-action systems are persistent) | Craciun–Nazarov–Pantea (2010) | UNCLEAR | No progress yet. | [PDF](problems/N199-persistence-conjecture-weakly-reversible-mass-ac/problem.pdf) |
| N200 | Extended Persistence Conjecture (endotactic κ-variable systems) | Craciun–Nazarov–Pantea (2010) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N200-extended-persistence-conjecture-endotactic-varia/problem.pdf) |
| N201 | Extended Permanence Conjecture (endotactic κ-variable mass-action / power-law systems) | Craciun–Nazarov–Pantea (2010) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N201-extended-permanence-conjecture-endotactic-variab/problem.pdf) |
| N202 | Global Attractor Conjecture (Horn 1974) | Craciun–Nazarov–Pantea (2010) | UNCLEAR | No progress yet. | [PDF](problems/N202-global-attractor-conjecture-horn-1974/problem.pdf) |
| N203 | Sample complexity of worst-case trace reconstruction | Nazarov–Peres (2016) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N203-sample-complexity-of-worst-case-trace-reconstruc/problem.pdf) |
| N204 | Improved Beckner inequalities on the Hamming cube for p ∈ (1,2) \ {3/2} | Ivanisvili–Nazarov–Volberg (2017) | STILL OPEN | No progress yet. | [PDF](problems/N204-improved-beckner-inequalities-on-the-hamming-cub/problem.pdf) |
| N205 | Sharp constant in the L^p Poincaré inequality on the cube, 1 < p < 2 | Ivanisvili–Nazarov–Volberg (2017) | STILL OPEN | No progress yet. | [PDF](problems/N205-sharp-constant-in-the-l-p-poincar-inequality-on/problem.pdf) |
| N206 | Sharp L¹ Poincaré constant √(2/π) on the Hamming cube | Ivanisvili–Nazarov–Volberg (2017) | UNCLEAR | No progress yet. | [PDF](problems/N206-sharp-l-poincar-constant-2-on-the-hamming-cube/problem.pdf) |
| N207 | Best constants c_p, T_p in the L^p Poincaré/Sobolev inequalities on the cube, 1 ≤ p < 2 | Ivanisvili–Nazarov–Volberg (2017) | PARTIALLY SOLVED | No progress yet. | [PDF](problems/N207-best-constants-c-p-t-p-in-the-l-p-poincar-sobole/problem.pdf) |
| N209 | Is the two-point Bellman condition necessary for gradient inequalities on the cube? | Ivanisvili–Nazarov–Volberg (2017) | STILL OPEN | No progress yet. | [PDF](problems/N209-is-the-two-point-bellman-condition-necessary-for/problem.pdf) |
| N210 | Exponentially many maximal self-avoiding paths (non-directed case) | Duminil-Copin et al. (2018) | STILL OPEN | No progress yet. | [PDF](problems/N210-exponentially-many-maximal-self-avoiding-paths-n/problem.pdf) |
| N211 | Countable value sets and unbounded weights | Duminil-Copin et al. (2018) | STILL OPEN | No progress yet. | (pending) |
| N212 | Weissler's conjecture on the Hamming cube (complex hypercontractivity, p < q) | Ivanisvili–Nazarov (2019) | UNCLEAR | No progress yet. | (pending) |
| N213 | Heat smoothing conjecture (Mendel–Naor), real-valued case | Ivanisvili–Nazarov (2019) | STILL OPEN | No progress yet. | (pending) |
| N214 | Uniqueness of global solutions (one force, one solution) in weak disorder | Hurth–Khanin–Lameda–Nazarov (2021) | PARTIALLY SOLVED | No progress yet. | (pending) |
| N215 | Factorization formula in the fully continuous setting | Hurth–Khanin–Lameda–Nazarov (2021) | STILL OPEN | No progress yet. | (pending) |
| N216 | Tails of Φ = −ln Z^∞ and growth of the moments of Z^∞ | Hurth–Khanin–Lameda–Nazarov (2021) | PARTIALLY SOLVED | No progress yet. | (pending) |
| N217 | Monotonicity in p of the ε-consensus time (absolute constant) | Amir–Nazarov–Peres (2025) | STILL OPEN | No progress yet. | (pending) |
| N218 | Convergence time to the p-harmonic extension with boundary | Amir–Nazarov–Peres (2025) | PARTIALLY SOLVED | No progress yet. | (pending) |

### Problems from Nazarov's own problem page

| ID | Problem | Source (year) | Literature status | Our progress | PDF |
|---|---|---|---|---|---|
| N227 | The positivity set of a harmonic polynomial in R^3 is not polynomially small | Nazarov (web page) (2008) | UNCLEAR | No progress yet. | (pending) |
| N228 | Joel Shapiro's question: [z^n] f(z)^n → 0 for self-maps of the disc (WAT conjecture, k = 0) | Nazarov (web page) (2008) | STILL OPEN | No progress yet. | (pending) |
| N229 | Does ∫ f ḡ = 0 hold for integrable f, g with disjoint spectra and \|f\|\|g\| integrable? | Nazarov (web page) (2008) | STILL OPEN | No progress yet. | (pending) |
| N230 | Dividing an equilateral triangle into n congruent (possibly disconnected) polygons | Nazarov (web page) (2008) | STILL OPEN | No progress yet. | (pending) |
| N231 | Almost periodicity at the centre from almost periodicity on the circle | Nazarov (web page) (2008) | STILL OPEN | No progress yet. | (pending) |
| N232 | The Salem (Ingham) inequality in L^p, 0<p<2, for spectra with huge gaps | Nazarov (web page) (2008) | STILL OPEN | No progress yet. | (pending) |
| N233 | Uniform Zygmund-type inequality for random sparse spectra, \|A\| = n^p, 1/2<p<1 | Nazarov (web page) (2008) | STILL OPEN | No progress yet. | (pending) |
| N234 | Turán's lemma with exponent B(\|E\|)n, B(0+)=0, when E has small measure | Nazarov (web page) (2008) | STILL OPEN | No progress yet. | (pending) |
| N235 | Uniform L^∞ bound for the forced constant-coefficient dyadic chain | Nazarov (web page) (2008) | STILL OPEN | No progress yet. | (pending) |
| N237 | Weak (1,1) bound for the "fancy" maximal function sup_t Σ_k A(f_k, x, λ_k t) | Nazarov (web page) (2008) | STILL OPEN | No progress yet. | (pending) |

### Problems attributed to Nazarov in later papers

| ID | Problem | Source (year) | Literature status | Our progress | PDF |
|---|---|---|---|---|---|
| N219 | Endpoint ($\varepsilon=0$) local smoothing for the wave equation | attributed () | STILL OPEN | No progress yet. | (pending) |
| N223 | Lebesgue constants $\gtrsim\ln^nN$ for dilates of any bounded set containing a ball | attributed () | STILL OPEN | No progress yet. | (pending) |
| N225 | Large components and component-count variance for random nodal sets (Sodin's lecture notes) | attributed () | PARTIALLY SOLVED | No progress yet. | (pending) |

## Solved problems (42)

Problems stated in Nazarov's papers that have since been solved (no PDF; see OPEN_STATUS.md).

| ID | Problem | Source (year) | Solution |
|---|---|---|---|
| N001 | the exact Bellman function of the dyadic Carleson embedding theorem | Nazarov–Treil' (1996) | - A. Melas, "The Bellman functions of dyadic-like maximal operators and related inequalities", Adv. Math. 192 (2005) 310–340, DOI 10.1016/j.aim.2004.04.013, found the formula by combinatorial arguments. - V. Vasyunin and A. Volberg, "Monge–Ampère equation and Bellman optimization of Carleson embedding theorems", Amer. Math. Soc. Transl. (2) 226 (2009) 195–238, DOI 10.1090/trans2/226/16, arXiv:0803 |
| N003 | matrix Jones factorization and Rubio de Francia extrapolation | Nazarov–Treil' (1996) | M. Bownik and D. Cruz-Uribe, "Extrapolation and factorization of matrix weights", arXiv:2210.09443, Math. Ann. 395 (2026), DOI 10.1007/s00208-026-03465-x. They prove a Rubio de Francia extrapolation theorem for matrix A_p weights, and a Jones-type factorization of matrix A_p weights in terms of matrix A_1 weights. D. Cruz-Uribe's survey arXiv:2508.13352 says of these problems: "These problems were |
| N007 | sharp dimensional growth of the vector dyadic Carleson embedding | Nazarov–Treil–Volberg (1997) | - M. Goldberg, "Asymptotic properties of the vector Carleson embedding theorem", Proc. Amer. Math. Soc. 130 (2002) 529–531, DOI 10.1090/S0002-9939-01-06109-3: "The dyadic Carleson embedding operator acting on ℂ^n-valued functions has norm at least C log n." - F. Nazarov, G. Pisier, S. Treil and A. Volberg, "Sharp estimates in vector Carleson imbedding theorem and for vector paraproducts", J. Reine |
| N008 | the harmonic (Poisson) embedding instead of the dyadic one | Nazarov–Treil–Volberg (1997) | NPTV 2002 (above). The zbMATH review lists "Carleson measures in the upper half-plane" among its objects and says the paper finds "the sharp dimensional estimates for our objects"; the continuous embedding grows like log n. D. Rydhe, "Two more counterexamples to the infinite dimensional Carleson embedding theorem", Int. Math. Res. Not. IMRN 2018, 7655–7680, DOI 10.1093/imrn/rnx120, arXiv:1608.0672 |
| N009 | a measure that embeds analytic but not antianalytic vector functions | Nazarov–Treil–Volberg (1997) | D. Rydhe, "Vectorial Hankel operators, Carleson embeddings, and notions of BMOA", Geom. Funct. Anal. 27 (2017) 427–451, DOI 10.1007/s00039-017-0400-4, arXiv:1604.05505. His characterization of fractional-derivative Hankel boundedness by an antianalytic embedding condition yields that the analytic and antianalytic embeddings are not equivalent; the paper says "We answer this question in the negativ |
| N011 | solve the Bellman equation for the two-weight inequality (3.1) | Nazarov–Treil–Volberg (2001) | V. Vasyunin and A. Volberg, "The Bellman functions for a certain two-weight inequality: a case study", Algebra i Analiz 18 (2006), no. 2, 24–56; St. Petersburg Math. J. 18 (2007) 201–222, DOI 10.1090/S1061-0022-07-00953-3. Vasyunin's "Cincinnati lectures on Bellman functions", arXiv:1508.07668, §2, summarizes the result. - Setting: B(x;m,M) = sup \|J\|^{-1} Σ \|(u,h_I)\|\|(v,h_I)\| under m² ≤ ⟨u⟩_I⟨v⟩_I |
| N014 | the NTV conjecture for the two-weight Hilbert transform (background) | Nazarov–Volberg (2002) | - M. Lacey, E. Sawyer, C.-Y. Shen and I. Uriarte-Tuero, "Two-weight inequality for the Hilbert transform: a real variable characterization, I", Duke Math. J. 163 (2014) 2795–2820, DOI 10.1215/00127094-2826690, arXiv:1201.4319. - M. Lacey, "Two-weight inequality for the Hilbert transform: a real variable characterization, II", Duke Math. J. 163 (2014) 2821–2840, DOI 10.1215/00127094-2826799, arXiv: |
| N025 | is \([w]_{A_1}\log[w]_{A_1}\) sharp for the weighted weak-type norm (Hilbert transform; dyadic martingale transforms)? | Nazarov–Reznikov–Vasyunin–Volberg (2015) | - Hilbert transform: Lerner–Nazarov–Ombrosi (= P119), "On the sharp upper bound related to the weak Muckenhoupt–Wheeden conjecture", Anal. PDE 13 (2020) 1939–1954, arXiv:1710.07700, doi 10.2140/apde.2020.13.1939. Theorem: "There exists \(c'>0\) such that for all \(t\ge1\), \(\varphi_H(t)\ge c't\log(e+t)\)". - Martingale transforms: Osękowski, "Explicit counterexamples to the weak Muckenhoupt–Wheed |
| N030 | the matrix \(A_2\) conjecture (linear bound for CZOs on \(L^2(W)\)) | Nazarov–Petermichl–Treil–Volberg (2017) | - Domelevo–Petermichl–Treil–Volberg, "The matrix \(A_2\) conjecture fails, i.e. \(3/2>1\)", arXiv:2402.06961 (Feb 2024; preprint, no journal reference found). - Theorem 1.1: there is \(c>0\) such that for all large \(Q\) there exist a \(2\times2\) real weight \(W\) with \([W]_{\mathbf A_2}\le Q\) and \(g\ne0\) with \(\\|Hg\\|_{L^2(W)}\ge cQ^{3/2}\\|g\\|_{L^2(W)}\). - Lower bounds are also proved for a |
| N035 | Principal values for general CZOs on nonhomogeneous spaces | Nazarov–Treil–Volberg (2003) | - Jaye–Nazarov, "Three revolutions in the kernel are worse than one", IMRN 2018, doi 10.1093/imrn/rnx101, arXiv:1307.3678 (= P094), Thm 1.1 and §8. For \(K(z)=\bar z/z^2\) there is a purely unrectifiable probability measure with \(\mu(B(z,r))\le Cr\) and \(\mathcal H^1(\operatorname{supp}\mu)<\infty\). Its \(T_\mu\) is bounded on \(L^2(\mu)\), yet \(T_\mu(1)\) fails to exist as a principal value \ |
| N039 | Does \(\mathrm{Fav}(\mathcal K_n)\) decay like \(n^{-1}\)? | Nazarov–Peres–Volberg (2008) | Bateman–Volberg, "An estimate from below for the Buffon needle probability of the four-corner Cantor set", Math. Res. Lett. 17 (2010), no. 5, 959–967, doi 10.4310/MRL.2010.v17.n5.a12, proves \(\mathrm{Fav}(\mathcal K_n)\ge c\log n/n\). Dąbrowski (arXiv:2610.35502) notes the \(1/n\) rate "initially … was conjectured to be sharp. Surprisingly, Bateman and Volberg … found a geometric argument giving |
| N042 | Is the pivotal condition necessary for two-weight boundedness of the Hilbert transform? | Nazarov–Treil–Volberg (2010) | Lacey–Sawyer–Uriarte-Tuero, "The two weight inequality for Hilbert transform, coronas, and energy conditions", arXiv:1108.2319, show the pivotal condition is not necessary. The final characterization (next block) uses energy conditions instead. |
| N043 | Two-weight T1 theorem for the Hilbert transform with no extra assumptions | Nazarov–Treil–Volberg (2010) | - Lacey–Sawyer–Shen–Uriarte-Tuero, Duke Math. J. 163 (2014) 2795–2820, doi 10.1215/00127094-2826690, and Lacey, Duke Math. J. 163 (2014) 2821–2840, doi 10.1215/00127094-2826799: the characterization for measures without common point masses. - Hytönen, "The two-weight inequality for the Hilbert transform with general measures", Proc. LMS 117 (2018) 483–526, doi 10.1112/plms.12136: general measures. |
| N048 | Power-type instead of logarithmic dependence on the number of large-density scales | Jaye–Nazarov–Volberg (2012) | - JNRT, Mem. AMS 266 (2020), arXiv:1602.02821, Theorem 4.1. Let \(s\in(d-1,d)\) and let \(\mu\) be finite with growth. If \(\|\langle\mathcal R(f\mu),1\rangle_\mu\|\le\\|f\\|_{L^2(\mu)}\sqrt{\mu(\mathbb R^d)}\) for all mean-zero \(f\in\operatorname{Lip}_0\), then \(\sum_{Q\in\mathcal D}D_\mu(Q)^2\mu(Q)\le C\mu(\mathbb R^d)\) "where \(C>0\) depends only on \(s\) and \(d\)". - From \(\\|R\mu\\|_{L^\infty} |
| N057 | Integer-dimensional analogue: is the Girela-Sarrión \(\beta\)-condition necessary? | Jaye–Nazarov (2016) | Jaye–Nazarov–Tolsa, "The measures with an associated square function operator bounded in \(L^2\)", Adv. Math. 339 (2018) 60–112, doi 10.1016/j.aim.2018.09.025, arXiv:1612.04754 (= P110), Theorem 1.3 (`equivalences`). For non-atomic \(\mu\) the following are equivalent: - (i) all CZOs with smooth odd \(s\)-dimensional kernels are bounded; - (ii) all Mattila–Preiss CZOs are bounded; - (iii) the squa |
| N074 | Number of zeros conditioned on the hole event | Nazarov–Sodin (2010) | - Ghosh–Nishry, "Gaussian complex zeroes on the hole event: the emergence of a forbidden region", Comm. Pure Appl. Math. 72 (2019), DOI 10.1002/cpa.21800, arXiv:1609.00084, Zbl 1417.30002. - Thm 1: $\mathbb E[n(\varphi;r)\mid n(r)=0]=r^2\int\varphi\,d\mu_0+O(r\log^2r)$ for smooth $\varphi$, with $\mu_0=e\,m_{\{\|w\|=1\}}+\mathbf 1_{\{\|w\|\ge\sqrt e\}}\frac{dm}{\pi}$. - Thm 2: the annulus $r<\|z\|<\sqrt |
| N075 | Hole probability for general domains and the dependence of $\kappa(G)$ on $G$ | Nazarov–Sodin (2010) | - Nishry–Wennman, "The forbidden region for random zeros: appearance of quadrature domains", Comm. Pure Appl. Math. (2023/24), DOI 10.1002/cpa.22142, arXiv:2009.08774. - Main theorem: the asymptotics hold with $\kappa(G)$ given by an explicit potential-theoretic minimization (balayage / obstacle problem). The conditional zero-free "forbidden region" is a quadrature domain. - For "disk-like" domain |
| N085 | Sharp exponent $k$ in the local Courant (Donnelly–Fefferman) volume bound | Nazarov–Polterovich–Sodin (2004) | Chanillo, Logunov, Malinnikova, Mangoubi, "Local version of Courant's nodal domain theorem", J. Differential Geom. 126 (2024), no. 1, 49–63, arXiv:2008.00677. Main theorem, verified in the source, for a $C^1$ metric: for any ball $B_{2r}$ and any component $\Omega_i$ of $B_{2r}\setminus Z_u$ meeting $B_r$, "$\|\Omega_i\|\ge c\min(\lambda^{-n/2}, r^n/(\sqrt\lambda\log\lambda)^{n-1})$". Components of |
| N090 | Upper excursion sets $\{f_n>\varepsilon\}$ have no macroscopic components | Nazarov–Sodin (2010) | Muirhead & Wigman, "The giant component of excursion sets of spherical Gaussian ensembles: existence, uniqueness, and volume concentration", Probab. Theory Related Fields (2025), DOI 10.1007/s00440-025-01367-8, arXiv:2406.09659. Proposition p:ce combined with Proposition p:lu(iii), verified in the source: for random spherical harmonics $T_\ell$, all $t\ge t'>0$ and $r\in[1/\ell,\pi]$, $\mathbb P(\ |
| N102 | Milman's question on ψ₂-directions | Bobkov–Nazarov (2003) | - B. Letwin, D. Mikulincer, "Dimension-free Gaussian tail estimates for linear functionals on convex bodies", arXiv:2605.10939 (May 2026). Every centered convex body K ⊂ R^n of volume 1 admits an orthonormal set Θ with \|Θ\| ≥ 9n/10 such that c√p‖⟨·,v⟩‖₂ ≤ ‖⟨·,v⟩‖_p ≤ C√p‖⟨·,v⟩‖₂ for all v ∈ Θ and p ≥ 1, so ‖⟨·,v⟩‖_{ψ₂} ≤ C′‖⟨·,v⟩‖₂. - For isotropic K, ‖⟨·,v⟩‖₂ = L_K ≤ C by B. Klartag, J. Lehec, "Af |
| N103 | (1.3) without unconditionality | Bobkov–Nazarov (2003) | - G. Paouris, "Concentration of mass on convex bodies", Geom. Funct. Anal. 16 (2006) 1021–1049, DOI 10.1007/s00039-006-0584-5: vol{x ∈ K : \|x\| ≥ c₁t√n·L_K} ≤ e^{−t√n} for t ≥ 1, for every isotropic K. - With L_K ≤ C (Klartag–Lehec, GAFA 2025, DOI 10.1007/s00039-025-00718-w), this gives (1.3) with t₀ = c₁C and c = 1/(c₁C). - Conversely, (1.3) forces L_K = O(1), since \|x\| concentrates around √n·L_K. |
| N111 | Grünbaum's inequality for sections (Fradelizi–Meyer–Yaskin question) | Meyer–Nazarov–Ryabogin–Yaskin (2017) | - S. Myroshnychenko, M. Stephen, N. Zhang, "Grünbaum's inequality for sections", J. Funct. Anal. (2018), DOI 10.1016/j.jfa.2018.04.001, arXiv:1711.00998, prove c(n,k) = (k/(n+1))^k. The bound is sharp, with equality cases, and they also give a γ-concave functional version. - The hypotheses match FMY's question exactly: P116 uses d for the ambient dimension and dim L = k. - Further generalization: |
| N117 | Lutwak's question IK = cK | Alfonseca–Nazarov–Ryabogin–Yaskin (2023) | - MSY, Invent. Math. 241 (2025) 509–558, DOI 10.1007/s00222-025-01342-z, arXiv:2408.08171, Cor. 1.2: yes, even for star-shaped bounded Borel sets up to null sets. - Gardner's update V3.0 (Sep 2026) reports this as a complete solution of the dilatate form of Problems 8.6/8.7. - See P068-Q1 / P076-Q1 for the periodic and GL-twisted versions. |
| N119 | the sharp constant D_n for c(Ω) − c(∂Ω) in higher dimensions | Nazarov–Ryabogin–Yaskin (2023) | - Myroshnychenko, Ryabogin, Tatarko, Yaskin (MRTY), "The sharp bound on the distance between the centers of mass of a convex body and its boundary", arXiv:2611.11635 (Nov 8, 2026), Thm 1.1: \|⟨c(∂K) − c(K), u⟩\| ≤ D_n·w_K(u) and \|c(∂K) − c(K)\| ≤ D_n·diam K for all convex K ⊂ R^n, and both bounds are sharp. - Here D_n = max over affine ℓ ≥ 0 on [0,1] of I₂/I₁ − I₁/I₀, with I_j = ∫₀¹ t^j ℓ(t)^{n−2} dt |
| N126 | Level sets of Cauchy integrals of measures: projections and capacity | Nazarov (1992) | - (a), negative, already before the question was asked: J. M. Marstrand, "The distribution of the logarithmic derivative of a polynomial", J. London Math. Soc. 38 (1963) 495–500. He constructed polynomials Q_N of degree N (so C_μ = Q_N′/Q_N with N unit masses and ‖μ‖ = N) for which the projection of {\|Q_N′/Q_N\| > P} onto the real axis has measure > cP^{−1}N(log N)^{1/2}(log log N)^{−1/2} (as quote |
| N154 | Error term below n^{1/2} in \|L\| ≤ 2n + O(n^{7/8}) | Fryntov–Nazarov (2008) | T. Tao, arXiv:2512.12455 (2025; J. Anal. Math., to appear), Theorem 1.1: - (i) ℓ(∂E₁(p)) ≤ 2n + O(√n); - (ii) ℓ(∂E₁(p)) ≤ 2n + O(1); - (iii) ℓ(∂E₁(p)) ≤ 2n + 4 log 2 + o(1). Bound (iii) is sharp, because ℓ(∂E₁(zⁿ−1)) = 2n + 4 log 2 + O(1/n). Tao quotes the Fryntov–Nazarov sentence about 7/8 and 1/2. |
| N168 | Is the adjoint $C_\varphi^*$ strongly asymptotically Toeplitz for every non-rotation $\varphi$? | Nazarov–Shapiro (2007) | - Ž. Čučković, M. Nikpour, "On the Toeplitzness of the adjoint of composition operators", JMAA 408 (2013) 541–546, DOI 10.1016/j.jmaa.2013.06.030, zbMATH 1322.47031. For every disc automorphism $\varphi_\alpha(z)=(\alpha-z)/(1-\bar\alpha z)$ with $\alpha\neq0$ (which is not a rotation), $C^*_{\varphi_\alpha}$ is not SAT. - zbMATH review (K. Zhu): "answers in the negative an open question raised by |
| N172 | Is the Lipschitz double operator integral bounded from $\mathbf S_1$ to $\mathbf S_{1,\infty}$? (the Nazarov–Peller conjecture) | Nazarov–Peller (2009) | - M. Caspers, D. Potapov, F. Sukochev, D. Zanin, "Weak type commutator and Lipschitz estimates: resolution of the Nazarov–Peller conjecture", Amer. J. Math. 141 (2019) 593–610, DOI 10.1353/ajm.2019.0019, arXiv:1506.00778. - They prove $\\|f(A)-f(B)\\|_{1,\infty}\le c\\|f'\\|_\infty\\|A-B\\|_1$. - Thm 1.2: $\\|T^{A,A}_{f^{[1]}}(V)\\|_{1,\infty}\le c\\|f'\\|_\infty\\|V\\|_1$. - The two-measure version follows b |
| N173 | Unbounded growth of a high Sobolev norm for SQG | Kiselev–Nazarov (2011) | - S. He, A. Kiselev, "Small scale creation for solutions of the SQG equation", Duke Math. J. 170 (2021) 1027–1041, DOI 10.1215/00127094-2020-0064, arXiv:1903.07485. - Thm 1.1: there is smooth periodic data with $\sup_{t\le T}\\|\nabla^2\theta(t)\\|_\infty\ge e^{\gamma T}$ for all $T$ while the solution exists. They note that they do not prove global regularity, and that solutions which blow up also |
| N175 | Haagerup-tensor triple operator integrals, $\mathbf S_p\times\mathbf S_q\to\mathbf S_r$ when $\frac1p+\frac1q>\frac12$ | Aleksandrov–Nazarov–Peller (2015) | A. B. Aleksandrov, V. V. Peller, "Multiple operator integrals, Haagerup and Haagerup-like tensor products, and operator ideals", Bull. LMS 49 (2017), DOI 10.1112/blms.12034, arXiv:1603.04910, zbMATH 1441.47022. - Thm 3.1, with $m=3$: if $p,q\in[2,\infty]$, the integral lies in $\mathbf S_r$, $\frac1r=\frac1p+\frac1q$, with norm $\le\\|\Psi\\|_{\rm h}\\|T\\|_{\mathbf S_p}\\|R\\|_{\mathbf S_q}$. They cred |
| N176 | Hilbert–Schmidt Lipschitz estimate for Lipschitz functions of noncommuting pairs | Aleksandrov–Nazarov–Peller (2015) | - The published version of the paper itself, Aleksandrov–Nazarov–Peller, Adv. Math. 295 (2016) 1–52, DOI 10.1016/j.aim.2016.02.030, contains a construction, due to an anonymous referee, showing that no such estimate holds. arXiv:1505.07173 has only v1, which still poses the Problem (7.5). - Source: Aleksandrov–Peller, "Functions of perturbed pairs of noncommuting contractions", Izv. Math. 83 (2019 |
| N184 | Busemann–Petty problem in ℝ^4 | Nazarov–Podkorytov (2000) | - G. Zhang, "A positive solution to the Busemann–Petty problem in R^4", Ann. of Math. (2) 149 (1999), 535–543, DOI 10.2307/120974, arXiv:math/9903205 (Zbl 0937.52004). The answer in ℝ^4 is yes. - R. J. Gardner, A. Koldobsky, Th. Schlumprecht, "An analytic solution to the Busemann–Petty problem on sections of convex bodies", Ann. of Math. (2) 149 (1999), 691–703, DOI 10.2307/120978, arXiv:math/9903 |
| N192 | Furstenberg's projection question for the one-dimensional Sierpiński gasket | Nazarov–Peres–Shmerkin (2009) | M. Hochman, "On self-similar sets with overlaps and inverse theorems for entropy", Ann. of Math. 180 (2014), 773–822, arXiv:1212.1873, Theorem 1.6. The projections are F_t = {Σ_k i_k 3^{−k} : i_k ∈ {0, 1, t}}, and dim F_t = 1 for every t ∉ ℚ. Hochman credits the derivation to Shmerkin and Solomyak. I checked the theorem in the arXiv text. |
| N195 | Borel/measurable König theorem for 3-regular bipartite graphs | Lyons–Nazarov (2009) | - A. Marks, "A determinacy approach to Borel combinatorics", J. Amer. Math. Soc. 29 (2016), 579–600, arXiv:1304.3830: regular acyclic Borel bipartite graphs with no Borel perfect matching. - C. Conley, S. Jackson, A. Marks, B. Seward, R. Tucker-Drob, "Hyperfiniteness and Borel combinatorics", arXiv:1611.02204: "for every d > 1 there is a d-regular acyclic hyperfinite Borel bipartite graph with no |
| N198 | Szegedy's conjecture: independent-set densities in G_{n,d} = FIID densities on T_d | Lyons–Nazarov (2009) | - D. Gamarnik, M. Sudan, "Limits of local algorithms over sparse random graphs", Ann. Probab. 45 (2017), arXiv:1304.1831: for large d, FIID (local) independent sets reach at most (1/2 + 1/(2√2) + o(1)) α_d*. - Rahman–Virág, Ann. Probab. 45 (2017), arXiv:1402.0258: at most (1/2 + o(1)) α_d*, while G_{n,d} contains independent sets of density α_d* ≈ 2 ln d/d. So the two sets differ for all large d. |
| N208 | Discrete surface-measure constant σ(p) (is σ(1) = 1?) | Ivanisvili–Nazarov–Volberg (2017) | - P. Durcik, Paata Ivanisvili, J. Roos, X. Xie, "Sharp isoperimetric inequalities on the Hamming cube II: The critical exponent", arXiv:2602.20462 (24 Feb 2026; computer-assisted with interval arithmetic; verification code public). - Theorem 1.1: E√(h_A) ≥ \|A\| √(log₂(1/\|A\|)) for \|A\| ≤ 1/2. - Consequence (1.4): E√(s_f) ≥ 1 for balanced Boolean f, which is exactly σ(1) = 1 (s_f = w_A). - Refereed: P |
| N220 | Measurable chromatic number of the free-group shift graph | attributed () | - Upper bound: Bernshteyn, Adv. Math. 353 (2019) 153–223, arXiv:1604.07349, via a measurable Lovász Local Lemma. The paper says it "answers a question of Lyons and Nazarov" up to a factor 2. - Matching lower bound: Rahman–Virág, Ann. Probab. 45 (2017), bound factor-of-i.i.d. independent sets of $T_{2n}$ by density $(1+o(1))\ln(2n)/(2n)$. - The details are in Bernshteyn, "Borel fractional colorings |
| N221 | Partial energy without total energy on the bi-tree | attributed () | Mozolyako–Volberg, "Essential differences of potential theories on a tree and on a bi-tree", C. R. Math. Acad. Sci. Paris (2022), DOI 10.5802/crmath.362, Zbl 1503.31015 (arXiv:2109.00021). The published text contains "Here is the question asked by Fedor Nazarov", and its abstract says that the third counterexample "disproves the estimate $\int_{T^2}\mathbb V^\nu_x\,d\nu\le F(x)$ for any $F$ whatso |
| N222 | Square function of density differences vs. Wolff energy for non-integer $s$ | attributed () | Chousionis–Prat–Tolsa, "Square functions of fractional homogeneity and Wolff potentials", IMRN 2016, DOI 10.1093/imrn/rnv202, arXiv:1410.5272, Theorem 1.1. It "answers a question of F. Nazarov (private communication)". The comparability fails for integer $s$. - The motivating problem, Wolff energy vs. $\\|R^s\mu\\|^2_{L^2(\mu)}$ for non-integer $s\in(1,d-1)$, is the Mateu–Prat–Verdera block of `B_ri |
| N224 | Weak-type Lipschitz estimate for operator functions (Nazarov–Peller conjecture) | attributed () | Caspers–Potapov–Sukochev–Zanin, "Weak type commutator and Lipschitz estimates: resolution of the Nazarov–Peller conjecture", Amer. J. Math. 141 (2019) 593–610, DOI 10.1353/ajm.2019.0019, arXiv:1506.00778. They prove $\\|f(X)-f(Y)\\|_{1,\infty}\le c_{abs}\\|f'\\|_\infty\\|X-Y\\|_1$ in semifinite von Neumann algebras, which contains the conjecture with matching hypotheses. |
| N226 | Maximal $\gamma_p$-surface area of convex bodies | attributed () | Livshyts, "Maximal surface area of a convex set in $\mathbb R^n$ with respect to exponential rotation invariant measures", JMAA 404 (2013) 231–238, arXiv:1606.02129: the supremum is asymptotically $C_pn^{3/4-1/p}$. The problem was suggested by Nazarov and Zvavitch (acknowledgment). For $p=2$ this recovers Ball's upper and Nazarov's lower bound, $n^{1/4}$. |
| N236 | Is every F_σδ subset of the circle a set of convergence of a power series? | Nazarov (web page) (2008) | - T. W. Körner, "The behavior of power series on their circle of convergence", in *Banach Spaces, Harmonic Analysis, and Probability Theory* (Storrs 1980–81), Lecture Notes in Math. 995, 1983, pp. 54–94, DOI 10.1007/BFb0061888, zbMATH 0518.30005, Theorem 6.2. MathOverflow 49395 quotes it: "Theorem (Körner). There is a $G_\delta$ subset of $C$ that is not a set of convergence. (This is theorem 6.2 |
