# OPEN_STATUS — openness verification of every catalogued problem

Each candidate from [CATALOG.md](CATALOG.md) was checked against the later literature (citing works via OpenAlex,
OpenAlex full-text search, arXiv search, web search, MathOverflow, surveys) up to December 2026. Verdicts:
SOLVED (with citation), PARTIALLY SOLVED (what remains), STILL OPEN (searches done + most recent confirmation), UNCLEAR.
Compiled by `scripts/build_open_status.py` from `catalog/openness/*.md`.

Counts: STILL OPEN: 109, PARTIALLY SOLVED: 50, UNCLEAR: 13, SOLVED: 84 (total 256).

The column "Our progress" is not a literature verdict: it lists our verified attacks (hostile audit and blind reconstruction,
recorded in `targets/<slug>/AUDIT.md`), taken from `problems.yaml`; 170 catalogued problems have one. Details are in the problem sheets.

## Summary

| Problem | Short title | Status | Our progress |
|---|---|---|---|
| ATT-anp-lp-relaxation-monotonicity | / P142-Q1: Is the $\varepsilon$-consensus time of asynchronous $\ell^p$-relaxation monotone in $p$? | STILL OPEN | N217: answered (disproved) |
| ATT-eiderman-nazarov-riesz-maximum-principle | / P118-Q1 (≈ P082-Q2 / P083-Q3): Maximum principle for Riesz potentials of positive densities below codimension one | STILL OPEN | N047: partial |
| ATT-nazarov-lebesgue-constants-ball-lower-bound | Lebesgue constants $\gtrsim\ln^nN$ for dilates of any bounded set containing a ball | STILL OPEN | N223: partial |
| ATT-nazarov-shapiro-wat-conjecture | / P044-Q1: The WAT conjecture for composition operators on $H^2$ | STILL OPEN | N166: answered |
| ATT-nsv-allocation-maxima-graph | / P037-Q7: Skeletons of the gravitational allocation for $N$ uniform points on the sphere (NSV Question 12.6) | STILL OPEN | N069: partial |
| P004-Q3 | Kislyakov-type conjecture: Λ(p)-sets versus uniform log-integrability | STILL OPEN | N127: conjecture disproved as printed for p > 4 (one of its two implications); the other implication is open |
| P004-Q5 | Sharp constant in Turán's lemma | STILL OPEN | N129: partial |
| P004-Q6 | / P005-Q6: One-sided uncertainty principle for decay in distribution | STILL OPEN | N130: partial |
| P005-Q1 | Sharp exponent in the Amrein–Berthier–Nazarov inequality (π/2 conjecture) | STILL OPEN | N131: partial |
| P005-Q3 | Quantitative Zygmund theorem for a union of two Zygmund spectra | STILL OPEN | N132: partial |
| P005-Q4 | Optimal exponent β* in the quantitative Zygmund theorem | STILL OPEN | N133: partial |
| P005-Q5 | Semi-one-sided uniqueness without the logarithmic factor | STILL OPEN | N134: partial |
| P006-Q1 | / P008: Can L_λ/log²λ converge for a polygon with an irrational slope? | STILL OPEN | N135: answered |
| P006-Q2 | / P008: Do the almost-sure liminf and limsup coincide (ω = Ω)? | STILL OPEN | N136: answered |
| P006-Q3 | / P008: Discrete versus continuous Dirichlet kernels for convex domains | STILL OPEN | N137: answered |
| P007-Q1 | Littlewood-type L¹ inequality for 1-separated real frequencies on an interval of length exactly 1 | STILL OPEN | N138: partial |
| P011-Q2 | are the five conditions independent? | STILL OPEN | N005: answered (disproved) |
| P011-Q3 | are the Green-potential sufficient conditions for the two-weight Hilbert transform necessary? | STILL OPEN | N006: answered |
| P013-Q4 | characterize the measures that embed analytic vector functions | STILL OPEN | N010: partial |
| P014-Q1 | Is U(𝕋) large for Bessel systems with ∫/ψ_j/ ≥ β? | STILL OPEN | N139: answered |
| P014-Q2 | Is H^∞(𝔻) large in H²(𝔻)? | STILL OPEN | N140: answered |
| P014-Q3 | Duality characterization of large spaces (believed false by the author) | STILL OPEN | N141: partial |
| P014-Q4 | Is largeness determined by finite subsystems? | STILL OPEN | N142: partial |
| P026-Q1 | Level sets of logarithmic potentials and the "ideal" bound /E/^c | STILL OPEN | N146: answered |
| P030-Q2 | Mutual (non-)implications between four weak-boundedness conditions | STILL OPEN | N036: answered |
| P031-Q1 | $\kappa(\rho)\to1$ as $\rho\to0$ in coarse equidistribution of the argument | STILL OPEN | N061: answered |
| P031-Q2 | Marshall–Smith angular-mass inequality without univalence | STILL OPEN | N062: answered |
| P034-Q1 | Remove the $\sqrt{\log\log\lambda}$ loss in the local asymmetry bound on smooth surfaces | STILL OPEN | N081: answered |
| P034-Q2 | Can the quasiconformal map in $F=\varphi\,(U\circ h)$ be chosen bi-Lipschitz with controlled differential? | STILL OPEN | N082: partial |
| P034-Q3 | At which scale does local quasisymmetry break? Can the $1/\log\lambda$ asymmetry occur at wavelength scale? | STILL OPEN | N083: answered |
| P037-Q2 | Tail of the length of the gradient curve to the sink | STILL OPEN | N064: answered |
| P037-Q4 | Tails of the number $N_z$ of neighbouring basins | STILL OPEN | N066: partial |
| P037-Q6 | / P067-Q12: Almost-sure topological restrictions on finite parts of the skeleton | STILL OPEN | N068: answered |
| P037-Q7 | Skeletons realized for $N$ uniform points on the sphere | STILL OPEN | N069: partial |
| P038-Q2 | Real-variable proof of the Beurling–Malliavin "energy" theorem | STILL OPEN | N151: answered |
| P039-Q1 | / P046-Q1 / P059-Q1: Global regularity or blow-up for supercritical dissipative SQG ($0<\alpha<\frac12$) | STILL OPEN | N164: partial |
| P040-Q1 | / P067-Q15: Improve $c(\varepsilon)\gtrsim\varepsilon^{15}$ in the exponential concentration of $N(f_n)/n^2$ | STILL OPEN | N087: answered |
| P040-Q2 | / P067-Q16: Variance $\sim bn^2$ and Gaussian fluctuations of $N(f_n)$ (Bogomolny–Schmit) | STILL OPEN | N088: partial |
| P044-Q1 | The WAT conjecture | STILL OPEN | N166: answered |
| P044-Q2 | Characterize the strongly asymptotically Toeplitz composition operators when $\varphi(0)\neq0$ | STILL OPEN | N167: answered |
| P045-Q1 | Does the set of respectable matrix functions have nonempty interior in L^p? | STILL OPEN | N152: answered |
| P046-Q4 | Continuity at $t=0$ in $H^r$, $0<r<\frac12$, for the critical fractal Burgers equation | STILL OPEN | N171: answered |
| P051-Q2 | a transport proof of the sharp dilation inequalities | STILL OPEN | N105: partial |
| P053-Q1 | / P083-Q1 / P097-Q1 / P104-Q2 / P108-Q1 / P110-Q2 / P111-Q1: Mateu–Prat–Verdera conjecture for non-integer \(s\) | STILL OPEN | N041: partial |
| P054-Q1 | Uniformly bounded orthonormal basis of span{e^{iξ_j x}} after a bounded change of density | STILL OPEN | N187: answered |
| P057-Q1 | Structure of the Bernstein extremal entire function (Conjecture 7.1) | STILL OPEN | N155: answered |
| P057-Q2 | Closed form of the Bernstein constant μ(p) | STILL OPEN | N156: partial |
| P058-Q4 | Packing measure of C_a + C_b in the subcritical case | STILL OPEN | N191: partial |
| P064-Q1 | / P067-Q1: Asymptotic normality of $n(R,h)$ for every $h\in C^1_0$ | STILL OPEN | N070: answered |
| P064-Q2 | / P067-Q2: Is $R^\alpha\sigma(R,h)\to\infty$ sufficient for normality when $h\in C^\alpha_0$? | STILL OPEN | N071: answered |
| P064-Q3 | / P067-Q3: Normality for $h\in C^\alpha\cap L^2_0$, $-1<\alpha<0$ | STILL OPEN | N072: answered |
| P067-Q10 | Zeros as weakly correlated perturbations of the lattice | STILL OPEN | N073: answered |
| P067-Q14 | Sharp asymptotic upper bound for the number of nodal components of spherical harmonics | STILL OPEN | N089: partial |
| P067-Q18 | (Question 6.2): Mean number of large nodal components (diameter $\asymp n^{-\alpha}$) | STILL OPEN | N091: partial |
| P067-Q7 | Tsirelson's moderate deviations under the natural condition $t/r\to0$ | STILL OPEN | N077: answered |
| P067-Q8 | Large and huge deviations for smooth linear statistics ($t\gtrsim r$) | STILL OPEN | N078: answered |
| P068-Q2 | / P076-Q2: fixed points of the projection body operator | STILL OPEN | N108: partial |
| P073-Q1 | / P137-Q2 / P137-Q9: Bonnesen–Klee uniqueness from maximal sections and projections in odd dimensions | STILL OPEN | N109: answered (disproved) |
| P073-Q2 | / P137-Q1: constant maximal sections together with constant projections | STILL OPEN | N110: partial |
| P075-Q1 | / P092-Q1: Unboundedness of the \(s\)-Riesz transform of \(s\)-dimensional measures for non-integer \(s\in(1,d-1)\) | STILL OPEN | N045: partial |
| P082-Q2 | / P083-Q3 / P118-Q1: Maximum principle for Riesz transforms below codimension 1 | STILL OPEN | N047: partial |
| P086-Q1 | Rectifiability from a bounded \(n\)-Riesz transform in codimension > 1, non-AD-regular version | STILL OPEN | N050: partial |
| P087-Q3 | does the Bellman function B with properties (27) exist? | STILL OPEN | N022: answered |
| P089-Q2 | / P107-Q2: is \((p/(p-1))^{1/p}\) sharp for the uncentered maximal function on \(\mathbb R\) and over parallelepipeds? | STILL OPEN | N024: answered |
| P090-Q2 | Sharp exponent in the distributional inequality for Rademacher Fourier series | STILL OPEN | N080: answered |
| P091-Q1 | Flatness of AD-regular reflectionless measures for the \(n\)-Riesz transform (higher-dimensional Jaye–Nazarov scheme) | STILL OPEN | N051: partial |
| P094-Q1 | An AD-regular purely unrectifiable measure with bounded \(\bar z/z^2\) singular integral? | STILL OPEN | N053: partial |
| P096-Q1 | A probabilistic proof of the conditional-gauge upper bound (reverse Jensen) | STILL OPEN | N174: answered |
| P097-Q2 | Measures in \(\mathbb C\) whose principal-value Cauchy transform vanishes a.e. on the measure | STILL OPEN | N054: partial |
| P099-Q3 | / P109-Q2: a Bellman function for the weighted weak-type estimate (sharp supersolution; Monge–Ampère problem for \(\mathbf B_Q\)) | STILL OPEN | N027: partial |
| P104-Q3 | Growth at infinity of nonzero reflectionless measures for \(R^s\), \(1<s<d-1\) | STILL OPEN | N055: partial |
| P107-Q1 | the true dependence of \(A(n,p,\lambda)-1\) on the dimension \(n\) and on \(\lambda\) | STILL OPEN | N029: answered |
| P108-Q2 | Does boundedness of all homogeneous odd CZOs imply the Wolff energy bound? | STILL OPEN | N056: answered |
| P110-Q4 | Structure of \(\varphi\)-symmetric measures | STILL OPEN | N059: answered (disproved) |
| P111-Q2 | Full description of reflectionless measures for \(R^s\), \(s\in(d-1,d)\), without the growth condition | STILL OPEN | N060: partial |
| P113-Q1 | Spectrum of uniform density zero for a function supported on a set of finite measure | STILL OPEN | N161: answered |
| P114-Q2 | better matrix-weighted estimates for (positive) sparse operators | STILL OPEN | N031: answered |
| P117-Q1 | Improved Beckner inequalities on the Hamming cube for p ∈ (1,2) \ {3/2} | STILL OPEN | N204: answered |
| P117-Q2 | Sharp constant in the L^p Poincaré inequality on the cube, 1 < p < 2 | STILL OPEN | N205: answered |
| P120-Q4 | Is the two-point Bellman condition necessary for gradient inequalities on the cube? | STILL OPEN | N209: answered |
| P121-Q1 | Exponentially many maximal self-avoiding paths (non-directed case) | STILL OPEN | N210: answered |
| P121-Q2 | Countable value sets and unbounded weights | STILL OPEN | N211: answered |
| P126-Q1 | Sharpness of the chemotactic half-time bound $\tau_C\lesssim L^2/\gamma+\log\gamma$ | STILL OPEN | N178: answered |
| P126-Q2 | $\gamma$-free $L^1\to L^\infty$ bound for the Fokker–Planck flow with the flat-top logarithmic potential | STILL OPEN | N179: answered (disproved) |
| P127-Q1 | Order of growth of $\operatorname{Var}N(f_n)$ (Bogomolny–Schmit: $n^{2\pm\epsilon}$) | STILL OPEN | N096: partial |
| P130-Q1 | / P137-Q8: the fifth Busemann–Petty problem | STILL OPEN | N112: partial |
| P130-Q2 | the eighth Busemann–Petty problem | STILL OPEN | N113: partial |
| P132-Q1 | Is the boundary doubling index uniformly bounded in Lipschitz domains? | STILL OPEN | N099: answered (disproved) |
| P134-Q1 | Bounded decaying solutions of $(Ax)'=-x+\mathcal G(x)$ that are not small in $H^1$ | STILL OPEN | N180: answered |
| P134-Q2 | Backward uniqueness for $(Ax)'=-x+\mathcal G(x)$ under the smoothness condition (1.2) | STILL OPEN | N181: answered (disproved) |
| P134-Q3 | Can backward uniqueness fail for Lipschitz $\mathcal G$ with small Lipschitz constant? | STILL OPEN | N182: answered |
| P134-Q4 | Existence of large-amplitude Boltzmann shock profiles (the "structure problem") | STILL OPEN | N183: answered |
| P135-Q1 | the exact constant \(c\) in \(\mathbb B=c\,\Phi\) on \([\sqrt3,\infty)\) (Chang–Wilson–Wolff Bellman function) | STILL OPEN | N033: partial |
| P135-Q2 | what is \(\mathbb B\) on \((1,\sqrt3)\)? | STILL OPEN | N034: partial |
| P137-Q3 | Gardner's Problem 7.6 (existence): constant perimeters of central sections | STILL OPEN | N114: answered |
| P137-Q4 | Gardner's Problem 7.6 (uniqueness) | STILL OPEN | N115: answered (disproved) |
| P137-Q5 | the planar Barker–Larman problem | STILL OPEN | N116: answered (disproved) |
| P137-Q7 | the Koldobsky–Paouris–Zymonopoulou conjecture (Busemann's inequality for k-intersection bodies) | STILL OPEN | N118: answered |
| P139-Q2 | the sharp constant in NRY's auxiliary inequality (**) (suspected 1/12) | STILL OPEN | N120: answered |
| P142-Q1 | Monotonicity in p of the ε-consensus time (absolute constant) | STILL OPEN | N217: answered (disproved) |
| P144-Q1 | restricted versions of the homothety conjecture for bodies of flotation (symmetric planar global case) | STILL OPEN | — |
| P144-Q2 | a continuum of affinely inequivalent non-elliptic solutions | STILL OPEN | N124: answered |
| W001-Q10 | Joel Shapiro's question: [z^n] f(z)^n → 0 for self-maps of the disc (WAT conjecture, k = 0) | STILL OPEN | N228: answered |
| W001-Q11 | Does ∫ f ḡ = 0 hold for integrable f, g with disjoint spectra and /f//g/ integrable? | STILL OPEN | N229: answered (disproved) |
| W001-Q2 | Dividing an equilateral triangle into n congruent (possibly disconnected) polygons | STILL OPEN | N230: partial |
| W001-Q3 | Almost periodicity at the centre from almost periodicity on the circle | STILL OPEN | N231: answered |
| W001-Q5 | Uniform Zygmund-type inequality for random sparse spectra, /A/ = n^p, 1/2<p<1 | STILL OPEN | N233: partial |
| W001-Q7 | Uniform L^∞ bound for the forced constant-coefficient dyadic chain | STILL OPEN | N235: answered |
| W001-Q9 | Weak (1,1) bound for the "fancy" maximal function sup_t Σ_k A(f_k, x, λ_k t) | STILL OPEN | N237: answered (disproved) |
| ATT-fnrz-intersection-body-fixed-periodic | / P068-Q1 / P076-Q1: Fixed and periodic points of the intersection body operator | PARTIALLY SOLVED | N107: answered |
| ATT-hns-endpoint-local-smoothing | Endpoint ($\varepsilon=0$) local smoothing for the wave equation | PARTIALLY SOLVED | N219: answered |
| ATT-jaye-nazarov-reflectionless-rigidity | / P092-Q2 / P104-Q1: Rigidity of reflectionless measures for the $s$-Riesz transform | PARTIALLY SOLVED | N052: partial |
| ATT-kns-schwartz-convergent-interpolation | / P138-Q1: Schwartz-convergent interpolation formulas for supercritical uniqueness pairs | PARTIALLY SOLVED | N163: answered |
| ATT-lyons-nazarov-factor-iid-perfect-matchings | / P061-Q4: Which Cayley graphs have a factor-of-i.i.d. perfect matching? | PARTIALLY SOLVED | N196: answered |
| ATT-nazarov-sodin-nodal-component-questions | Large components and component-count variance for random nodal sets (Sodin's lecture notes) | PARTIALLY SOLVED | N225: partial |
| ATT-nps-higher-dim-positivity-volume | / P034-Q4: Optimal positivity volume of harmonic functions in terms of the doubling exponent, $n\ge3$ | PARTIALLY SOLVED | N084: partial |
| ATT-nsv-allocation-basin-neighbours | / P037-Q3 / P037-Q5: Mean number of neighbouring basins ($8/3$) and of basins at a maximum ($8$) | PARTIALLY SOLVED | N065: answered (disproved); N067: answered |
| P004-Q1 | / P005-Q2: Zeros of exponential sums with bounded complex frequencies in discs of radius δl | PARTIALLY SOLVED | N125: answered |
| P004-Q4 | Havin's question: log-integrability for Zygmund-lacunary spectra | PARTIALLY SOLVED | N128: answered (disproved) |
| P011-Q1 | two-weight L^p (p ≠ 2) bounds for the Haar multiplier family: is the copied list equivalent? | PARTIALLY SOLVED | N004: answered |
| P024-Q1 | operators that almost intertwine two singular unitary operators | PARTIALLY SOLVED | N013: partial |
| P028-Q1 | Jacobi counterpart of Simon's higher-order Szegő conjecture via ⟨A(J₀)dj, dj⟩ | PARTIALLY SOLVED | N149: partial |
| P034-Q4 | Optimal lower bound for $\operatorname{Vol}\{u>0\}$ in terms of doubling for harmonic functions, $n\ge3$ (and asymmetry of eigenfunctions in dimension $\ge3$) | PARTIALLY SOLVED | N084: partial |
| P037-Q3 | / P067-Q11 (first part): $\mathbb EN_z=8/3$ | PARTIALLY SOLVED | N065: answered (disproved); N067: answered |
| P037-Q5 | / P067-Q11 (second part): Number $M$ of basins meeting at a local maximum: mean $8$ and tails | PARTIALLY SOLVED | N067: answered; N065: answered (disproved) |
| P039-Q2 | Sharpness of the KNV double-exponential gradient bound for critical SQG | PARTIALLY SOLVED | N165: partial |
| P043-Q1, | P077-Q1: real-variable two-weight characterization for Calderón–Zygmund operators (background) | PARTIALLY SOLVED | N017: partial |
| P046-Q3 | Uniqueness of rough-data ($L^p$) solutions of the critical fractal Burgers equation | PARTIALLY SOLVED | N170: answered |
| P047-Q1 | Bernoulli-factory rate (Δ_n)^α for integer α (Zygmund case) | PARTIALLY SOLVED | N185: answered |
| P047-Q2 | Bernoulli factories with a finite α-th moment of the number of tosses | PARTIALLY SOLVED | N186: answered |
| P058-Q1 | Dimension of convolutions of arbitrary self-similar measures (correlation dimension) | PARTIALLY SOLVED | N188: answered (disproved) |
| P058-Q2 | Is μ_a ∗ μ_b absolutely continuous when d_a + d_b > 1 and log b/log a ∉ ℚ? | PARTIALLY SOLVED | N189: partial |
| P058-Q3 | Lebesgue measure of C_a + λC_b (Peres–Shmerkin question) and the Pisot case | PARTIALLY SOLVED | N190: partial |
| P061-Q4 | Is the Cayley graph of ℤ the only Cayley graph without an FIID perfect matching? | PARTIALLY SOLVED | N196: answered |
| P062-Q1 | Radial L^p multiplier characterization for all d ≥ 2, 1 < p < 2d/(d+1) | PARTIALLY SOLVED | N157: answered |
| P065-Q1 | Cone Bochner–Riesz conjecture (a) and its weak-type endpoint (b) | PARTIALLY SOLVED | N159: answered |
| P065-Q2 | Range of validity of Hypothesis Sph(p, d) | PARTIALLY SOLVED | N160: answered |
| P067-Q6 | Exact constants in the Jancovici–Lebowitz–Manificat law | PARTIALLY SOLVED | N076: answered |
| P068-Q1 | / P076-Q1: fixed and periodic points of the intersection body operator (Lutwak; FNRZ) | PARTIALLY SOLVED | N107: answered |
| P077-Q3 | how can one bump general (non-absolutely-continuous) measures? | PARTIALLY SOLVED | N019: partial |
| P085-Q1 | Hofmann's local Tb problem without buffering, super-duality range | PARTIALLY SOLVED | N049: answered |
| P089-Q1 | Lerner's inequality for the centered maximal function (\(n=1\), \(n=2\), and \(n\ge3\) with \(1<p<n/(n-2)\)) | PARTIALLY SOLVED | N023: answered |
| P092-Q2 | / P104-Q1: Classification of reflectionless measures for the \(s\)-Riesz transform | PARTIALLY SOLVED | N052: partial |
| P099-Q2 | does allowing multipliers \(/\varepsilon_J/\le1\) instead of \(\pm1\) change the weighted weak-type norm? | PARTIALLY SOLVED | N026: answered |
| P100-Q1 | Is the nodal domain containing the origin a.s. of finite volume? Tails of $\operatorname{vol}(G_0)$ | PARTIALLY SOLVED | N093: partial |
| P100-Q2 | Variance of the total number of nodal components for tame ensembles on manifolds | PARTIALLY SOLVED | N094: answered |
| P100-Q3 | Exponential concentration of the number of nodal components | PARTIALLY SOLVED | N095: answered |
| P112-Q1 | Sample complexity of worst-case trace reconstruction | PARTIALLY SOLVED | N203: partial |
| P120-Q2 | Best constants c_p, T_p in the L^p Poincaré/Sobolev inequalities on the cube, 1 ≤ p < 2 | PARTIALLY SOLVED | N207: partial |
| P125-Q2 | Heat smoothing conjecture (Mendel–Naor), real-valued case | PARTIALLY SOLVED | N213: partial |
| P129-Q1 | Lebesgue constants of Leja points in the complex plane | PARTIALLY SOLVED | N162: partial |
| P131-Q1 | Uniqueness of global solutions (one force, one solution) in weak disorder | PARTIALLY SOLVED | N214: answered |
| P131-Q2 | Factorization formula in the fully continuous setting | PARTIALLY SOLVED | N215: answered |
| P131-Q3 | Tails of Φ = −ln Z^∞ and growth of the moments of Z^∞ | PARTIALLY SOLVED | N216: answered |
| P132-Q2 | Boundary uniqueness conjecture (Lin) for harmonic functions in Lipschitz domains | PARTIALLY SOLVED | N100: partial |
| P138-Q1 | Schwartz-convergent interpolation formula for supercritical pairs | PARTIALLY SOLVED | N163: answered |
| P139-Q3 | other size functionals and other pairs of centers (A25 in general) | PARTIALLY SOLVED | N121: partial |
| P140-Q1 | the Blaschke–Lebesgue problem in dimensions n ≥ 3 | PARTIALLY SOLVED | N122: partial |
| W001-Q6 | Turán's lemma with exponent B(/E/)n, B(0+)=0, when E has small measure | PARTIALLY SOLVED | N234: partial |
| P009-Q2 | is the strong (A_{p,0}) condition sufficient for anything when dim E = ∞? | UNCLEAR | N002: answered |
| P017 | (note; no catalogued question): open remarks in the 1995 preprint of the complete Turán lemma on 𝕋 | UNCLEAR | — |
| P018-Q2 | is solvability of the (interpreted) Bellman equation necessary or sufficient? | UNCLEAR | N012: answered |
| P022-Q1 | Bounding the Bang degree by the degree or by the Bernstein degree | UNCLEAR | N143: answered |
| P022-Q2 | Calculus of the Bang degree | UNCLEAR | N144: answered |
| P022-Q3 | Invariance of the Bang degree under real-analytic diffeomorphisms | UNCLEAR | N145: answered |
| P026-Q2 | Disc version with capacity | UNCLEAR | N147: answered |
| P026-Q3 | Constructive proof and sharp quantitative form of Beurling's theorem | UNCLEAR | N148: answered |
| P038-Q1 | Common approach to BM1 (positive majorants) and BM2 (majorants vanishing on Λ) | UNCLEAR | N150: answered |
| P051-Q1 | deriving the sharp dimensional dilation inequality from the dimension-free one | UNCLEAR | N104: partial |
| P067-Q19 | Nodal components of high-energy eigenfunctions on a perturbed sphere | UNCLEAR | N092: answered (disproved) |
| P103-Q1 | what information is lost when Calderón–Zygmund operators are replaced by sparse operators? | UNCLEAR | N028: partial |
| P110-Q3 | Direct proof of the implications between square-function and SIO boundedness | UNCLEAR | N058: partial |
| ATT-cnp-extended-permanence-conjecture | / P066-Q3 (with P066-Q1, P066-Q2, P066-Q4): Extended Permanence Conjecture for endotactic mass-action systems | SOLVED | — |
| ATT-gmn-gelfand-jet-extremal-bound | / P124-Q1: Sharp $L^\infty$ bound for the extremal solution of the Gelfand turbulent-jet problem | SOLVED | — |
| ATT-lyons-nazarov-measurable-chromatic-free-group | Measurable chromatic number of the free-group shift graph | SOLVED | — |
| ATT-nazarov-bitree-partial-energy | Partial energy without total energy on the bi-tree | SOLVED | — |
| ATT-nazarov-density-square-function-wolff | Square function of density differences vs. Wolff energy for non-integer $s$ | SOLVED | — |
| ATT-nazarov-peller-weak-type-lipschitz | Weak-type Lipschitz estimate for operator functions (Nazarov–Peller conjecture) | SOLVED | — |
| ATT-nazarov-shapiro-adjoint-toeplitz | / P044-Q3: Is the adjoint of a composition operator strongly asymptotically Toeplitz? | SOLVED | — |
| ATT-nazarov-sodin-gef-hole-forbidden-region | / P067-Q4: Forbidden region for Gaussian entire function zeros on the hole event | SOLVED | — |
| ATT-nazarov-treil-matrix-factorization-extrapolation | / P009-Q3: Jones factorization and Rubio de Francia extrapolation for matrix $\mathcal A_p$ weights | SOLVED | — |
| ATT-nazarov-zvavitch-rotation-invariant-surface-area | Maximal $\gamma_p$-surface area of convex bodies | SOLVED | — |
| ATT-nps-doubling-index-conjecture | Average doubling index of Laplace eigenfunctions on surfaces (strong form ≡ P034-Q6 / P067-Q13 / P132-Q3) | SOLVED | — |
| ATT-ntv-analytic-vs-antianalytic-carleson | / P013-Q3: Analytic vs. anti-analytic operator Carleson embeddings | SOLVED | — |
| ATT-ntv-two-weight-hilbert-t1 | / P069-Q2: Two-weight T1 theorem for the Hilbert transform | SOLVED | — |
| P001-Q1 | Reinhardt's problem (the smoothed octagon is the worst packer) | SOLVED | — |
| P004-Q2 | Level sets of Cauchy integrals of measures: projections and capacity | SOLVED | — |
| P009-Q1 | the exact Bellman function of the dyadic Carleson embedding theorem | SOLVED | — |
| P009-Q3 | matrix Jones factorization and Rubio de Francia extrapolation | SOLVED | — |
| P013-Q1 | sharp dimensional growth of the vector dyadic Carleson embedding | SOLVED | — |
| P013-Q2 | the harmonic (Poisson) embedding instead of the dyadic one | SOLVED | — |
| P013-Q3 | a measure that embeds analytic but not antianalytic vector functions | SOLVED | — |
| P016-Q1 | Busemann–Petty problem in ℝ^4 | SOLVED | — |
| P018-Q1 | solve the Bellman equation for the two-weight inequality (3.1) | SOLVED | — |
| P024-Q2 | the NTV conjecture for the two-weight Hilbert transform (background) | SOLVED | — |
| P025-Q1 | Milman's question on ψ₂-directions | SOLVED | — |
| P027-Q1 | (1.3) without unconditionality | SOLVED | — |
| P030-Q1 | Principal values for general CZOs on nonhomogeneous spaces | SOLVED | — |
| P032-Q1 | the Iwaniec conjecture ‖B‖_{L^p→L^p} = p* − 1 for the Beurling–Ahlfors transform | SOLVED | — |
| P032-Q2 | how to use Burkholder's function without subordination | SOLVED | — |
| P034-Q5 | Sharp exponent $k$ in the local Courant (Donnelly–Fefferman) volume bound | SOLVED | — |
| P034-Q6 | / P067-Q13 / P132-Q3: Yau's conjecture, upper bound (surfaces: via mean doubling; all dimensions) | SOLVED | — |
| P037-Q1 | / P067-Q9: Matching or transport to GEF zeros (and to $\mathcal S$, $\mathcal G$) with tails $e^{-cR^4}$ | SOLVED | — |
| P044-Q3 | Is the adjoint $C_\varphi^*$ strongly asymptotically Toeplitz for every non-rotation $\varphi$? | SOLVED | — |
| P046-Q2 | / P071-Q1: Finite-time blow-up for inviscid SQG from smooth data | SOLVED | — |
| P048-Q1 | Erdős–Herzog–Piranian lemniscate conjecture | SOLVED | — |
| P048-Q2 | Error term below n^{1/2} in /L/ ≤ 2n + O(n^{7/8}) | SOLVED | — |
| P049-Q1 | Multidimensional curvature-type criterion for \(L^2\)-boundedness of Riesz transforms | SOLVED | — |
| P052-Q1 | Exact rate of decay of \(\mathrm{Fav}(\mathcal K_n)\) | SOLVED | — |
| P052-Q2 | Does \(\mathrm{Fav}(\mathcal K_n)\) decay like \(n^{-1}\)? | SOLVED | — |
| P052-Q3 | Beating the \(n^{-1/4}\) barrier for the upper bound | SOLVED | — |
| P055-Q1 | symmetric Mahler conjecture | SOLVED | — |
| P058-Q5 | Furstenberg's projection question for the one-dimensional Sierpiński gasket | SOLVED | — |
| P060-Q1 | / P088-Q1: Is the Lipschitz double operator integral bounded from $\mathbf S_1$ to $\mathbf S_{1,\infty}$? (the Nazarov–Peller conjecture) | SOLVED | — |
| P061-Q1 | Factor-of-IID chromatic number of regular trees | SOLVED | — |
| P061-Q2 | Invariant random χ-colourings of Cayley graphs (Lyons–Schramm) | SOLVED | — |
| P061-Q3 | Borel/measurable König theorem for 3-regular bipartite graphs | SOLVED | — |
| P061-Q5 | Limiting independence ratio of random regular graphs | SOLVED | — |
| P061-Q6 | Szegedy's conjecture: independent-set densities in G_{n,d} = FIID densities on T_d | SOLVED | — |
| P062-Q2 | Sogge's local smoothing conjecture | SOLVED | — |
| P066-Q1 | Persistence Conjecture (weakly reversible mass-action systems are persistent) | SOLVED | — |
| P066-Q2 | Extended Persistence Conjecture (endotactic κ-variable systems) | SOLVED | — |
| P066-Q3 | Extended Permanence Conjecture (endotactic κ-variable mass-action / power-law systems) | SOLVED | — |
| P066-Q4 | Global Attractor Conjecture (Horn 1974) | SOLVED | — |
| P067-Q17 | (Question 6.1): Upper excursion sets $\{f_n>\varepsilon\}$ have no macroscopic components | SOLVED | — |
| P067-Q4 | Number of zeros conditioned on the hole event | SOLVED | — |
| P067-Q5 | Hole probability for general domains and the dependence of $\kappa(G)$ on $G$ | SOLVED | — |
| P069-Q1 | Is the pivotal condition necessary for two-weight boundedness of the Hilbert transform? | SOLVED | — |
| P069-Q2 | Two-weight T1 theorem for the Hilbert transform with no extra assumptions | SOLVED | — |
| P069-Q3 | A direct proof that \(A_2\) implies Helson–Szegő | SOLVED | — |
| P071-Q2 | Unbounded growth of a high Sobolev norm for SQG | SOLVED | — |
| P077-Q2 | can one bump only one weight? | SOLVED | — |
| P082-Q1 | / P110-Q1: David–Semmes problem in codimension > 1 (AD-regular case) | SOLVED | — |
| P083-Q2 | Power-type instead of logarithmic dependence on the number of large-density scales | SOLVED | — |
| P087-Q1 | the one-sided (separated) bump conjecture | SOLVED | — |
| P087-Q2 | can the ε-integrability restriction in Theorem 3.1 be removed? | SOLVED | — |
| P090-Q1 | Range of Gaussian Taylor series in the critical regime (Question 1.4) | SOLVED | — |
| P099-Q1 | / P109-Q1: is \([w]_{A_1}\log[w]_{A_1}\) sharp for the weighted weak-type norm (Hilbert transform; dyadic martingale transforms)? | SOLVED | — |
| P102-Q1 | Haagerup-tensor triple operator integrals, $\mathbf S_p\times\mathbf S_q\to\mathbf S_r$ when $\frac1p+\frac1q>\frac12$ | SOLVED | — |
| P102-Q2 | Hilbert–Schmidt Lipschitz estimate for Lipschitz functions of noncommuting pairs | SOLVED | — |
| P108-Q3 | Integer-dimensional analogue: is the Girela-Sarrión \(\beta\)-condition necessary? | SOLVED | — |
| P114-Q1 | the matrix \(A_2\) conjecture (linear bound for CZOs on \(L^2(W)\)) | SOLVED | — |
| P114-Q3 | does scalar sparse domination imply convex body domination? | SOLVED | — |
| P116-Q1 | Grünbaum's inequality for sections (Fradelizi–Meyer–Yaskin question) | SOLVED | — |
| P120-Q1 | Sharp L¹ Poincaré constant √(2/π) on the Hamming cube | SOLVED | — |
| P120-Q3 | Discrete surface-measure constant σ(p) (is σ(1) = 1?) | SOLVED | — |
| P124-Q1 | A uniform upper bound for the extremal solution of the Gelfand problem with strong advection, for general nonlinearities | SOLVED | — |
| P125-Q1 | Weissler's conjecture on the Hamming cube (complex hypercontractivity, p < q) | SOLVED | — |
| P128-Q1 | Landis' conjecture (sharp exponential form) for real potentials in the plane | SOLVED | — |
| P128-Q2 | Landis' conjecture for real potentials in dimensions $n\ge3$ | SOLVED | — |
| P137-Q6 | Lutwak's question IK = cK | SOLVED | — |
| P139-Q1 | the sharp constant D_n for c(Ω) − c(∂Ω) in higher dimensions | SOLVED | — |
| P142-Q2 | Convergence time to the p-harmonic extension with boundary | SOLVED | — |
| W001-Q1 | The positivity set of a harmonic polynomial in R^3 is not polynomially small | SOLVED | — |
| W001-Q4 | The Salem (Ingham) inequality in L^p, 0<p<2, for spectra with huge gaps | SOLVED | — |
| W001-Q8 | Is every F_σδ subset of the circle a set of convergence of a power series? | SOLVED | — |

## Details

### ATT-anp-lp-relaxation-monotonicity / P142-Q1: Is the $\varepsilon$-consensus time of asynchronous $\ell^p$-relaxation monotone in $p$?
- Statement: (ANP Question 6.1) Is there an absolute constant $C$ such that $\mathbb E\tau_{p_2}(\varepsilon)\le C\,\mathbb E\tau_{p_1}(\varepsilon)$ for every $n>1$, every connected graph $G$ on $n$ vertices, every initial profile $f_0$, every $\varepsilon>0$ and every $1<p_1<p_2<\infty$?
- Status: STILL OPEN in the literature. An unpublished star-graph example, sketched in `G_prob_comb.md` and re-derived here, appears to answer the literal per-profile question negatively.
- Evidence:
  - Amir–Nazarov–Peres, arXiv:2508.19411 (v1 only, Aug 2025): $\mathbb E\tau_p(\varepsilon)\le C_pn^{\beta_p}\log(n/\varepsilon)$ with $\beta_p=\max\{\frac{2p}{p-1},3\}$ and a sharp exponent. This motivates the question.
  - Gan, arXiv:2609.03856 (Sep 2026), Cor. 4.6: $\mathsf T_p\le C_p\log(en/\varepsilon)\,\mathsf T_2$ for $p\ge2$, where $\mathsf T_p$ is the worst-profile time; Gan calls it "a partial answer to [ANP, Question 6.1]". It is not counted as a partial solution here, for four reasons:
    - the profiles are maximised separately;
    - only $p_1=2$ is covered;
    - $C$ depends on $p$;
    - there is a logarithmic loss.
  - Gan–Peres–Zuo, "Convergence rate of $\ell^p$-relaxation on a graph to a $p$-harmonic function with given boundary values", arXiv:2512.05424 v2 (Nov 2026), §6, restate the question in worst-profile form with $C=C_{p_1,p_2}$ (quotation recorded in G).
  - Star example, re-derived:
    - Setup: $K_{1,n}$ with $f_0=\mathbf 1_{\{\ell\}}$ for one leaf $\ell$.
    - $p_1=2$: until $\ell$ is first updated, the centre value after $k$ centre updates is $\le k/n$, and $k$ is geometric with mean about 1. Hence $\mathbb E\tau_2(\varepsilon)\le(1+o(1))(n+1)$ for $\varepsilon\ge n^{-1/2}/4$.
    - $p_2=3$: with probability $1/2$ the centre moves before $\ell$. While $\ell=1$, monotonicity of the $p$-mean then keeps the centre at $\ge v=1/(1+\sqrt{n-1})$.
    - Leaves updated in this phase hold $\ge v$ and the rest hold $0$; with probability bounded below, both groups have linear size.
    - For $\varepsilon=n^{-1/2}/4<v$, consensus requires a coupon-collector sweep of one group, so $\mathbb E\tau_3(\varepsilon)\ge cn\log n$.
    - The ratio is $\ge c\log n$, so no absolute $C$ exists. The fixed-$\varepsilon$, fixed-$(p_1,p_2)$ and worst-profile versions are untouched.
  - The boundary question in the same section (P142-Q2) is SOLVED (preprint) since 2026-12-22 (Z. He; see its block in G). Before: PARTIALLY SOLVED (Gan–Peres–Zuo, up to a $\log n$ factor).
- Most recent confirmation of openness: Gan–Peres–Zuo, arXiv:2512.05424 v2 (3 Nov 2026), Question 6.1: "Is it true that for every $1<p_1<p_2$, there exists a constant $C=C_{p_1,p_2}$ such that $T_{p_2}(G,B,\varepsilon)\le CT_{p_1}(G,B,\varepsilon)$…". Gan (Sep 2026) calls his result only a "partial answer".
- Best known results now: worst-profile comparison $\mathsf T_p\le C_p\log(en/\varepsilon)\mathsf T_2$ for $p\ge2$; worst-case exponents $\beta_p$ non-increasing in $p$. Nothing per instance.
- Searches done (2026-12-06):
  - OpenAlex DOI lookups: arXiv:2508.19411 is not indexed; arXiv:2609.03856 is W7208744723 with 0 citations.
  - arXiv:
    - `"energy minimization on graphs"` 3 (only ANP relevant);
    - `"consensus time" relaxation graph p` 2 (Gan);
    - `asynchronous relaxation consensus time p-harmonic` 0.
  - arXiv abstract pages: 2508.19411 (v1), 2609.03856 (v1), 2512.05424 (v2).
  - WebSearch "Amir Nazarov Peres energy minimization on graphs consensus time monotone in p question answered": 5 links (paper and seminar pages), no answer.
  - G's searches.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=high for writing up the star example, medium for the worst-profile version with $C_{p_1,p_2}$ at fixed $\varepsilon$; key difficulty=no monotone coupling between the dynamics for different $p$;
  suggested angle=(1) a rigorous write-up of the star example; (2) exhaustive numerics over small graphs and profiles at $\varepsilon=1/4$ for the worst-profile version; (3) a proof for trees, where the $p$-mean updates are explicit.
- Our progress (verified, from `problems.yaml`): N217 — answered (disproved); see [sheet](problems/N217-monotonicity-in-p-of-the-consensus-time-absolute/problem.pdf), `targets/lp-consensus/AUDIT.md`.

### ATT-cnp-extended-permanence-conjecture / P066-Q3 (with P066-Q1, P066-Q2, P066-Q4): Extended Permanence Conjecture for endotactic mass-action systems
- Statement: Is every endotactic $\kappa$-variable mass-action system permanent (Craciun–Nazarov–Pantea 2013)? Here rates satisfy $\kappa(t)\in[\eta,1/\eta]$, and permanent means that each positive stoichiometric class contains a compact subset of its relative interior absorbing every positive trajectory. The companion Persistence Conjecture (P066-Q1) asks whether every weakly reversible mass-action system is persistent.
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: PARTIALLY SOLVED. Refereed results cover subclasses; full claims exist only in unrefereed, machine-assisted 2026 work.
- Evidence:
  - Refereed or peer-level results:
    - Craciun–Nazarov–Pantea, SIAM J. Appl. Math. 73 (2013): two species;
    - Gopalkrishnan–Miller–Shiu, SIAM J. Appl. Dyn. Syst. 13 (2014), arXiv:1305.5303: strongly endotactic networks in all dimensions;
    - Boros–Hofbauer, SIAM J. Appl. Dyn. Syst. 19 (2020), arXiv:1903.03071: weakly reversible single-linkage-class case;
    - Xu, J. Math. Biol. 92 (2026), DOI 10.1007/s00285-026-02378-2 (arXiv:2409.01598 v2, Nov 2025): first-order endotactic networks.
  - Unrefereed claims of the full conjecture, which `G_prob_comb.md` does not mention:
    - S. Shimizu, Zenodo doi:10.5281/zenodo.23252813 (11 Oct 2026), "Permanence of finite endotactic mass-action systems with uniformly bounded measurable rates". It is AI-assisted and source-only. The claim is "conditional on the credited affine-minimum geometry and classwise absorption inputs" taken from the September/October 2026 machine-generated preprints. The record states that it does not claim "external human expert peer review, formal verification, general-problem resolution".
    - M. Mislan, Zenodo doi:10.5281/zenodo.23442568 (17 Oct 2026), "Endotactic permanence and quantitative recovery with vanishing reverse rates". It claims: "For a finite ordinary endotactic reaction network, measurable reaction rates in a fixed positive compact box admit a compact convex invariant absorbing set in every positive stoichiometric class." It combines "the finite affine construction" of the same machine-generated preprints with "an endotactic witness estimate", and reports two Lean developments supporting the permanence theorem.
    - Neither has an arXiv version or an independent check.
  - The weakly reversible Persistence Conjecture (P066-Q1) and the Global Attractor Conjecture (P066-Q4) are UNCLEAR in G. The claimed proofs there are the machine-generated preprints of 25 Sep and 5 Oct 2026, and Craciun, arXiv:1501.02860 v3 (Sep 2026).
  - Why PARTIALLY SOLVED and not UNCLEAR:
    - this matches G (P066-Q3);
    - both deposits rest on the same unvalidated machine-generated construction, and one explicitly disclaims solving the problem;
    - a stricter reading of the instructions (an unrefereed claimed solution) would give UNCLEAR;
    - validation of the deposits would make the status SOLVED.
- Most recent confirmation of openness:
  - Feliu, arXiv:2610.11679 (Oct 2026): the AI-generated proofs of the persistence and permanence conjectures "still await validation by the mathematical community. Nor would Theorem A follow from the extended permanence conjecture [CNP], which concerns endotactic networks."
  - Xu (Nov 2025): "To close the permanence conjecture, it suffices to study nonlinear endotactic but not strongly endotactic mass-action systems of more than two-species."
- Best known results now: two species; strongly endotactic networks (all $d$); weakly reversible networks with a single linkage class; first-order networks. Open in the refereed literature: nonlinear endotactic, not strongly endotactic networks with $d\ge3$.
- Searches done (2026-12-06):
  - Zenodo API records 23252813 (redirects to 23252814) and 23442568 read.
  - G's searches: OpenAlex citing works of CNP 142; arXiv `abs:endotactic` 20; conjecture names 26; zbMATH 5 + 4; WebSearch 5.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low as research, medium as verification; key difficulty=no Lyapunov-type function is known for endotactic but not strongly endotactic networks in $d\ge3$;
  suggested angle=test the deposits' affine-minimum construction on Xu's smallest three-species endotactic, not strongly endotactic examples.
- 2026-12-21: **SOLVED (preprint)**, together with P066-Q1, P066-Q2 and P066-Q4. M. Mislan, "Endotactic permanence and quantitative recovery with vanishing reverse rates" (17 Oct 2026, version 1.0, DOI 10.5281/zenodo.23442568), Theorem 2.2, and, with a second, self-contained proof, T. Correia, "Constructive quantitative permanence, …" (13 Dec 2026, version 1.0, DOI 10.5281/zenodo.25154257), Theorem 1 and Proposition 6.1; weakly reversible networks with constant rates: *Boundedness and persistence of weakly reversible mass-action systems*, manuscript without named human authors, 25 Sep 2026 (public since 6 Oct 2026, version 1, DOI 10.83295/uqxj-jw3d; unrefereed; automated assistance disclosed by the authors), Theorem 1.1. All unrefereed; automated assistance disclosed by the authors. Read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N199_N202_A.md`, `catalog/recheck/deep_check_N199_N202_B.md`); no formalization was used in the checks. No objection found (December 2026). See the last lines of the blocks P066-Q1 to P066-Q4 in `G_prob_comb.md`. Sheets N199–N202.

### ATT-eiderman-nazarov-riesz-maximum-principle / P118-Q1 (≈ P082-Q2 / P083-Q3): Maximum principle for Riesz potentials of positive densities below codimension one
- Statement: For $d\ge3$ and $1\le s<d-1$, is there $C=C(d,s)$ with $\sup_{\mathbb R^d}|K_s*f|\le C\sup_{\operatorname{supp}f}|K_s*f|$ for every non-negative continuous compactly supported $f$, where $K_s(x)=x/|x|^{s+1}$? Jaye's Oberwolfach formulation takes $1<s<d-1$ and smooth $f\ge0$.
- Status: STILL OPEN
- Evidence:
  - Eiderman–Nazarov, "On the maximum principle for the Riesz transform", arXiv:1701.04500 (Operator Theory volume, 2018, DOI 10.1007/978-3-319-59078-3_12). The inequality holds for $0<s<1$, and for radial densities for all $s$; it was already known for $d-1\le s<d$. It fails for signed measures ($d=5$, $s=2$), and componentwise for $0<s<d-1$.
  - The verdict agrees with `B_riesz.md` (P082-Q2 / P083-Q3 / P118-Q1). The heading uses ≈ because P082-Q2 and P083-Q3 ask for usable substitutes rather than this exact inequality.
  - Link: a maximum principle is the missing tool for the non-integer reflectionless problem (ATT-jaye-nazarov-reflectionless-rigidity (a)) and for the Mateu–Prat–Verdera problem (B, P053-Q1 block).
- Most recent confirmation of openness:
  - Tolsa, ICM 2026 plenary (Proc. ICM 2026 vol. 2, 313–340; arXiv:2607.16457 v2): "The main obstacle to answer this question by the same techniques as in [NToV] is the absence of a suitable maximum principle for functions of the form $\mathcal R^n\eta$ for $n<d-1$."
  - Eiderman–Nazarov: "still an open problem in the general case".
- Best known results now: $0<s<1$; $s\ge d-1$; radial densities for every $s$; counterexamples for signed and componentwise versions.
- Searches done (2026-12-06):
  - OpenAlex citing works of P118: 0.
  - arXiv `"maximum principle" "Riesz transform"`: 3, of which only arXiv:1701.04500 is relevant.
  - Tolsa ICM text: see B.
  - B's searches.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=for $s<d-1$ the potential $|x|^{1-s}$ (with $K_s=-\frac1{s-1}\nabla|x|^{1-s}$) is not harmonic off the support, so subharmonicity arguments fail and componentwise principles are false;
  suggested angle=numerical search for large ratios over positive densities on thin sets (unions of $s$-dimensional spheres or annuli in $\mathbb R^3$, $1\le s<2$); if none is found, try sets with rotational symmetry beyond the radial case.
- Our progress (verified, from `problems.yaml`): N047 — partial; see [sheet](problems/N047-maximum-principle-for-riesz-transforms-below-cod/problem.pdf), `targets/reflectionless-square-function/AUDIT.md`.

### ATT-fnrz-intersection-body-fixed-periodic / P068-Q1 / P076-Q1: Fixed and periodic points of the intersection body operator
- Statement: For $d\ge3$, are ellipsoids the only origin-symmetric star bodies $L$ with $I^mL=TL$ for some $m\ge1$ and $T\in GL(d)$, i.e. the only fixed or periodic points of $I$ modulo $GL(d)$?
- Status: PARTIALLY SOLVED
- Evidence:
  - Milman–Shabelman–Yehudayoff, Invent. Math. 241 (2025) 509–558, DOI 10.1007/s00222-025-01342-z, arXiv:2408.08171 (v4), for $n\ge3$:
    - $I^2K=cK$ iff $K$ is a centred ellipsoid;
    - $IK=cK$ iff $K$ is a centred ball (P137-Q6, SOLVED in D);
    - both hold for star-shaped Borel sets up to null sets.
  - Fish–Nazarov–Ryabogin–Zvavitch (2011): near the ball every periodic point is an ellipsoid.
  - Open: $m\ge3$ globally, and the twisted equation $IK=TK$ with $T$ neither symmetric nor skew (D's remark).
  - The index counted the item as solved; the verdict agrees with `D_convex.md`.
- Most recent confirmation of openness: Spektor, arXiv:2607.09412 (Jul 2026): "We make no claim on the global periodic problem $I^mK=cK$ for $m\ge3$, which remains open and appears to require non-perturbative, geometric methods in the spirit of [MSY2025]". Lin, arXiv:2611.23812 (Nov 2026), "Fixed and periodic points of bi-dual intersection operators", treats different operators.
- Best known results now: fixed points are balls and period-2 points are ellipsoids, for scalar $T$ (globally); every periodic point near the ball is an ellipsoid.
- Searches done (2026-12-06):
  - arXiv abstract pages of 2408.08171 (v4), 2607.09412 (v1) and 2611.23812 (v1).
  - D's searches: arXiv 21 + 1 + 6; MSY full text; Gardner's update V3.0; MathOverflow.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low for $m\ge3$, medium for the twisted case $I^2K=cRK$, $R\in SO(n)$; key difficulty=no functional is known to be monotone along $I$-iterations, and MSY's variational identity uses $I^2K=cK$;
  suggested angle=rerun MSY's continuous Steiner symmetrization argument for $I^2K=cRK$.
- 2026-12-22: **scalar case settled in a preprint; status unchanged.** Y. Lin, Z. Tang, "Fixed and periodic shapes of bi-dual intersection operators with integer indices", arXiv:2611.23812v2 (15 December 2026, unrefereed), Theorem 1.1 with m = n − 1, q = n and formula (7.31): for n ≥ 3, r ≥ 1, I^{2r}K = cK only for centred ellipsoids; so I^mK = cK is settled for every m. The part of the proof that is needed here (Section 8, together with MSY, Theorem 1.1) was read line by line, no gap. Version 1 (Y. Lin, 18 November 2026) had the monotone functional, but not this statement. The equations I^mL = TL with T not a multiple of the identity are answered on sheet N107 (7 December 2026). Ch. Zhong, Y. Mao, "Finite returns of the intersection body operator", DOI 10.13140/RG.2.2.27801.25443 (13 December 2026): text not available to us.
- Our progress (verified, from `problems.yaml`): N107 — answered; see [sheet](problems/N107-fixed-and-periodic-points-of-the-intersection-bo/problem.pdf), `targets/intersection-twisted/AUDIT.md`.

### ATT-gmn-gelfand-jet-extremal-bound / P124-Q1: Sharp $L^\infty$ bound for the extremal solution of the Gelfand turbulent-jet problem
- Statement: Consider the Gordon–Moroz–Nazarov problem on the unit disc: $-\Delta u-\alpha r\varphi(r)\partial_ru=\lambda\psi(r)f(u)$, with $f$ convex and increasing and $\int^\infty ds/f<\infty$. Does the extremal solution satisfy $u^*_\alpha(0)\le cA$, where $f'(A)=C\log\alpha$, for every admissible $f$, without GMN's extra growth hypotheses? Is there a matching lower bound?
- Status: SOLVED (preprint), since 2026-12-20; earlier UNCLEAR (claimed solved in a single unrefereed preprint). Both proofs were checked line by line, independently, on 2026-12-20 (`catalog/recheck/second_check_N177.md`) and on 2026-12-22 (`catalog/recheck/deep_check_N177_B.md`), no gap; the work was supervised by Gordon and Nazarov.
- Evidence:
  - Czemerinski–Mikheyenko–Tannas–Yao, arXiv:2607.22306 (v1, Jul 2026), an REU project that thanks Gordon and Nazarov:
    - Thm 1.1: $u^*_\alpha(0)\le cA$ with $f'(A)=C\log\alpha$, for all admissible $\varphi,\psi,f$ and $\alpha\ge\alpha_0$;
    - Thm 1.2: the matching lower bound.
  - The F checker read Lemmas 3.1–3.4 (semi-stability with a logarithmic cutoff), which give $u^*_\alpha(0)\le2A$ with $f'(A)=\frac8{IK}\log\alpha$.
  - There are no citing works and no journal version (22 December 2026).
- Most recent confirmation of openness: not applicable (solved).
- Best known results now: $u^*_\alpha(0)\le2A$ and $u^*_\alpha(0)\ge\frac12\tilde A$ with $f'(A)=C\log\alpha$, $f'(\tilde A)=\tilde C\log\alpha$; for $f=e^u$, $u^*_\alpha(0)\asymp\log\log\alpha$.
- Searches done (2026-12-06): arXiv abstract page of 2607.22306 (v1 only); F's searches.
- Attack assessment: precision=semi (borderline formulation); tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### ATT-hns-endpoint-local-smoothing: Endpoint ($\varepsilon=0$) local smoothing for the wave equation
- Statement: For $d\ge2$ and $p>\frac{2d}{d-1}$, does $\big(\int_1^2\|e^{it\sqrt{-\Delta}}f\|_{L^p(\mathbb R^d)}^p\,dt\big)^{1/p}\le C_p\|f\|_{L^p_{\sigma_p}}$ hold with $\sigma_p=\frac{d-1}2-\frac dp$, i.e. with no $\varepsilon$-loss?
- Status: PARTIALLY SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: STILL OPEN (2026-12-06).
- Evidence:
  - Heo–Nazarov–Seeger, Acta Math. 206 (2011), prove the endpoint for $d\ge4$, $p>\frac{2(d-1)}{d-3}$.
  - The $\varepsilon$-loss conjecture (P062-Q2) is SOLVED (preprint) since 2026-12-22, after two complete independent readings (see `E2_approx_fourier.md`). On 2026-12-06 it was UNCLEAR there, because of an unrefereed, machine-generated October 2026 preprint that claims it in all dimensions. That preprint's main theorem keeps the $\varepsilon$-loss, and per E2 its §8 shows that the endpoint fails for $p\le p_c=\frac{2d}{d-1}$, outside the conjectured range. This item is therefore unaffected, and there is no conflict with E2.
  - $\varepsilon$-loss results:
    - $d=2$: Guth–Wang–Zhang, Ann. of Math. 192 (2020), arXiv:1909.10693;
    - $p\ge\frac{2(d+1)}{d-1}$: Bourgain–Demeter;
    - further ranges: Gan–He–Li–Wu, arXiv:2502.05973.
- Most recent confirmation of openness: Roos–Seeger, "Problems on spherical maximal functions", arXiv:2511.11283 v2 (May 2026), section "A fractal local smoothing conjecture": "This endpoint estimate was proved in [HNS] for $p>\frac{2(d-1)}{d-3}$, and $d\ge4$ (no such endpoint bound is currently available in dimensions two and three)."
- Best known results now: endpoint only for $d\ge4$, $p>\frac{2(d-1)}{d-3}$; nothing in $d=2,3$.
- Searches done (2026-12-06):
  - TeX source of arXiv:2511.11283 v2 grepped ("endpoint", "HeoNazarovSeeger").
  - arXiv `"local smoothing" endpoint`: 18, none on the $\varepsilon=0$ wave estimate. The nearest are Lee–Roncal–Zhang–Zhao, arXiv:2506.20390 (fractal circular maximal function), and Beltran–Hickman–Sogge, arXiv:1801.06910 (manifolds).
  - E2's searches for P062: OpenAlex citing works of HNS 75; arXiv `ti:"local smoothing"` 110.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the HNS summation needs $\ell^p$-decoupling with a power gain, available only in high dimensions; in $d=2,3$ no $\varepsilon$-free estimate of this strength exists;
  suggested angle=feed current decoupling bounds (Bourgain–Demeter, Gan–He–Li–Wu) into the HNS endpoint argument to enlarge the range in $d\ge4$.
- 2026-12-21: STILL OPEN → **PARTIALLY SOLVED (preprint): d = 2 solved, all p > 4.** Lemma 13.1 of X. Lai, "Radial Fourier multipliers in the plane", Hexagon preprint 2612.04146v2 (19 Dec 2026; not refereed; automated assistance disclosed by the author; complete proof checked independently twice by this project, `catalog/recheck/second_check_N157_plane_A.md` and `second_check_N157_plane_B.md`) replaces Lemma 6.2 of Heo–Nazarov–Seeger (Acta 2011) for d = 2, and their Section 10 then gives the endpoint; written out in both check reports. Open: d = 3, p > 3; d ≥ 4, 2d/(d−1) < p ≤ 2(d−1)/(d−3).
- 2026-12-22: **Partial result of this project: for every d ≥ 4 the endpoint holds for all p > 2d/(d−1)** (sheet N219, `targets/radial-multipliers-decoupling/AUDIT.md`). For p > 2(d+1)/(d−1) with refereed inputs only (ℓ² decoupling); below, it rests on the manuscript of P062-Q2, which is now counted as a solution of the ε-loss conjecture, and on F. Temur, arXiv:2611.07085. Added to the literature: D. Beltran, G. Garrigós, A. Seeger, note of 20 December 2026 (endpoint for radial functions, all d ≥ 2, p > 2d/(d−1); for general functions they quote only the range of Heo–Nazarov–Seeger). Literature status unchanged. Open: d = 3 and p > 3.
- 2026-12-22, 04:12 PT (the line above is outdated): **ANSWERED by this project together with the literature: the endpoint holds for every d ≥ 2 and all 2d/(d−1) < p < ∞** (sheet N219, `targets/radial-multipliers-decoupling/AUDIT.md`). The last case was d = 3: for p > 4 with refereed inputs only (ℓ² decoupling), for 3 < p ≤ 4 on the manuscript of P062-Q2 and F. Temur, arXiv:2611.07085 (both preprints). Literature status unchanged (PARTIALLY SOLVED). Open: nothing.
- Our progress (verified, from `problems.yaml`): N219 — answered; see [sheet](problems/N219-endpoint-0-local-smoothing-for-the-wave-equation/problem.pdf), `targets/radial-multipliers-decoupling/AUDIT.md`.

### ATT-jaye-nazarov-reflectionless-rigidity / P092-Q2 / P104-Q1: Rigidity of reflectionless measures for the $s$-Riesz transform
- Statement: Let $\mu$ be a reflectionless measure for the $s$-Riesz transform in $\mathbb R^d$ with $s$-growth.
  - (a) If $s\notin\mathbb Z$, is $\mu=0$?
  - (b) If $s\in\mathbb Z$ and $\mu$ is $s$-AD-regular, is $\mu=c\,\mathcal H^s|_L$ for an affine $s$-plane $L$?
- Status: PARTIALLY SOLVED
- Evidence:
  - (a) is known in two ranges: $s\in(d-1,d)$ by Jaye–Nazarov, J. Eur. Math. Soc. 21 (2019), arXiv:1507.08329; and $s\in(0,1)$ by Prat–Tolsa, Ann. Acad. Sci. Fenn. Math. 40 (2015) 957–968.
  - (b) is known for $s=1$ (Jaye–Nazarov, via Menger curvature).
  - Chen–Liu–Liu, arXiv:2609.32179 (Sep 2026; abstract read), prove flatness of $n$-reflectionless measures with polynomial growth and a lower mass bound in two special classes:
    - Lipschitz-graph measures with finite $\dot H^{1/2}$ energy and density deviation in $L^2$;
    - measures that coincide with a flat measure outside a compact set.
  - Open: (a) for non-integer $s\in(1,d-1)$, and (b) for $2\le n\le d-1$, including codimension one.
  - The growth question in the same paper (§10: is $\mu(B(0,R))\ge R^{s/2+\varepsilon}$?) is P104-Q3, STILL OPEN in B.
  - The index said OPEN; the verdict agrees with `B_riesz.md`.
- Most recent confirmation of openness: Tolsa, ICM 2026, Question 4.10, as quoted by Chen–Liu–Liu: "Let $n$ be an integer such that $2\le n\le d-1$. If $\mu$ is a reflectionless measure with polynomial $n$-growth (or even $n$-Ahlfors regular) for the $n$-Riesz transform, then is $\mu$ $n$-flat?"
- Best known results now: as above. Part (a) remains open for non-integer $s\in(1,d-1)$, so $d\ge3$.
- Searches done (2026-12-06):
  - arXiv abstract pages: 2609.32179; 2512.14534 (v2); 2607.16457 (v2, Proc. ICM 2026 vol. 2, 313–340).
  - B's searches.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low for (a) and (b), medium for the growth question P104-Q3; key difficulty=below codimension one there is no maximum principle or positivity for $R^s$ (see ATT-eiderman-nazarov-riesz-maximum-principle);
  suggested angle=attack the growth bound $\mu(B(0,R))\gtrsim R^{s/2+\varepsilon}$ through the Jaye–Nazarov Wolff-potential identities.
- Our progress (verified, from `problems.yaml`): N052 — partial; see [sheet](problems/N052-classification-of-reflectionless-measures-for-th/problem.pdf), `targets/constant-potential-flat/AUDIT.md`.

### ATT-kns-schwartz-convergent-interpolation / P138-Q1: Schwartz-convergent interpolation formulas for supercritical uniqueness pairs
- Statement: Let $(\Lambda,M)$ be a supercritical pair (Kulikov–Nazarov–Sodin): $\limsup|\lambda_j|^{p-1}(\lambda_{j+1}-\lambda_j)<1/2$ and $\limsup|\mu_j|^{q-1}(\mu_{j+1}-\mu_j)<1/2$, with $1/p+1/q=1$. Is there a formula $f=\sum_\lambda f(\lambda)a_\lambda+\sum_\mu\hat f(\mu)b_\mu$, with $a_\lambda,b_\mu\in\mathcal S$, that converges in the topology of $\mathcal S$ for every $f\in\mathcal S$?
- Status: PARTIALLY SOLVED
- Evidence:
  - Cassese–Ramos, "On the regularity of Fourier interpolation formulas", arXiv:2503.15733 (v1 only, Mar 2025):
    - Theorem 1.3 answers yes for even sequences with gaps $\le c|x|^{-D}$, $D>7/2$ and $c$ small. For power sequences $\{\pm cn^\alpha\}$ the gap is $\asymp|x|^{1-1/\alpha}$, so $D>7/2$ means $\alpha<2/9$; this is the index's "$\alpha,\beta<2/9$", which I checked.
    - Corollary 4.2: for a general supercritical pair, an absolutely Schwartz-convergent formula exists iff the trace space is complemented in $\mathfrak s\oplus\mathfrak s$.
    - Theorem 1.2: perturbed Radchenko–Viazovska nodes.
  - KNS (arXiv:2306.14013) give only formulas that depend on the Sobolev index $s$.
  - The verdict agrees with `E2_approx_fourier.md`.
- Most recent confirmation of openness:
  - Cassese–Ramos call their theorem a "first partial answer"; per E2, none of their 3 citers goes further.
  - Radchenko's 9ECM survey (EMS 2026, doi:10.4171/9ecm/40) lists the neighbouring open questions for critical pairs.
- Best known results now: yes for gaps $\lesssim|x|^{-D}$ with $D>7/2$ (power pairs with $\alpha,\beta<2/9$) and for small perturbations of the Radchenko–Viazovska pair. For general supercritical pairs only $s$-dependent formulas are known.
- Searches done (2026-12-06):
  - arXiv `"Fourier interpolation" Schwartz`: 6, nothing newer on this question. arXiv:2608.12094 (Leech lattice auxiliary functions) is unrelated.
  - arXiv abstract page of 2503.15733 (v1 only).
  - E2's searches: OpenAlex citing works of KNS 30; of Cassese–Ramos 3; arXiv `abs:"Fourier interpolation"` 41; zbMATH 11.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=the construction needs decay bounds on the basis functions that are only available for dense sequences;
  suggested angle=sharpen the basis-function bounds in the Cassese–Ramos construction (the range of $D$ improves automatically), or test the complementedness criterion of Cor. 4.2 for power pairs just above $2/9$.
- Our progress (verified, from `problems.yaml`): N163 — answered; see [sheet](problems/N163-schwartz-convergent-interpolation-formula-for-su/problem.pdf), `targets/schwartz-interpolation/AUDIT.md`.

### ATT-lyons-nazarov-factor-iid-perfect-matchings / P061-Q4: Which Cayley graphs have a factor-of-i.i.d. perfect matching?
- Statement: Is the standard Cayley graph of $\mathbb Z$ the only Cayley graph of an infinite finitely generated group with no factor-of-i.i.d. perfect matching (Lyons–Nazarov, European J. Combin. 32 (2011))?
- Status: PARTIALLY SOLVED
- Evidence:
  - Lyons–Nazarov: bipartite non-amenable Cayley graphs.
  - Csóka–Lippner, Groups Geom. Dyn. 11 (2017), arXiv:1211.2374: every non-amenable Cayley graph.
  - Bowen–Kun–Sabok, arXiv:2106.01988 (v2), Thm 1.4: a bipartite Cayley graph has a factor-of-i.i.d. perfect matching iff $\Gamma$ is not of the form $\mathbb Z\ltimes\Delta$ with $\Delta$ finite normal of odd order.
    - Read literally, the Lyons–Nazarov question therefore has a negative answer.
    - Example: $\mathbb Z\times\mathbb Z/3$ with generators $(1,0)$ and $(1,1)$. The graph is bipartite (2-colour by the parity of the first coordinate) and has no factor-of-i.i.d. perfect matching.
  - Timár: standard Cayley graphs of $\mathbb Z^d$, $d\ge2$ (attribution of the source; complete proofs in Weilacher and in BKS Thm 1.4).
  - F. Weilacher, Israel J. Math. 263 (2024), arXiv:2104.14646, Thm 2 and Prop. 1: every Cayley graph of a finitely generated abelian group of free rank $\ge2$ has a Borel (hence factor-of-i.i.d.) perfect matching, for every generating set; for $\mathbb Z\times\Delta$ the answer is yes iff $|\Delta|$ is even (recheck of 2026-12-20).
  - The verdict agrees with `G_prob_comb.md`.
- Most recent confirmation of openness: BKS Question 1.5: "Does every one-ended Cayley graph admit a factor of iid perfect matching a.s.?" None of the 19 citers of BKS since 2025 answers it. The nearest are Kun–Tóth arXiv:2512.17071, Bernshteyn–Bowen–Weilacher arXiv:2606.11558, Murray arXiv:2501.07352, and Bowen–Girão–Jardón-Sánchez–Terlov arXiv:2509.15000.
- Best known results now: yes for non-amenable groups and for abelian groups (every generating set; exceptions exactly $\mathbb Z\times\Delta$ with $|\Delta|$ odd); a complete characterization in the bipartite case; open for non-bipartite Cayley graphs of amenable non-abelian groups, e.g. the kagome lattice (a Cayley graph of the wallpaper group $\langle a,b\mid a^3=b^3=(ab)^3=1\rangle$) and other one-ended examples.
- Searches done (2026-12-06):
  - OpenAlex citing works of Lyons–Nazarov: 78.
  - OpenAlex citing works of BKS since 2025: 19, rechecked in G.
  - arXiv abstract page of 2106.01988 (v2).
- Attack assessment: precision=precise (as BKS Question 1.5); tractability in a 2-day intense effort=low-medium; key difficulty=there is no measurable augmenting-path technique for non-bipartite amenable graphings;
  suggested angle=round a Borel fractional perfect matching (Murray) to an integral one using one-ended factor-of-i.i.d. spanning trees (Bowen–Girão–Jardón-Sánchez–Terlov); start with the kagome lattice.
- 2026-12-21 (23:59 PT): **solved by this project** (verified; the literature status stays PARTIALLY SOLVED). Cay(Γ,S), Γ infinite and finitely generated, has an FIID perfect matching iff Γ is not ℤ ⋉ Δ with |Δ| odd, for every S; so BKS Question 1.5 has the answer yes. New: non-bipartite Cayley graphs of amenable non-abelian groups (sheet N196, `targets/fiid-matching-exponential/AUDIT.md`). Added to the literature: the question is Problem 14.5 in the version of October 2020 of the Kechris–Marks survey; G. Kun, arXiv:2106.02013v3, Question 5.1 (every free p.m.p. ergodic action, every generating set; the amenable case is settled too); A. Kastner, C. Lyons, arXiv:2310.20047v3 (Baire measurable matchings, non-amenable vertex-transitive graphs). In the journal version of Csóka–Lippner the dichotomy for edge cuts is Lemma 2.6 with Corollary 2.7.
- Our progress (verified, from `problems.yaml`): N196 — answered; see [sheet](problems/N196-is-the-cayley-graph-of-the-only-cayley-graph-wit/problem.pdf), `targets/fiid-matching-exponential/AUDIT.md`.

### ATT-lyons-nazarov-measurable-chromatic-free-group: Measurable chromatic number of the free-group shift graph
- Statement: Let $G_n$ be the Schreier graph of the Bernoulli shift of $\mathbb F_n$ with respect to free generators; its components are $2n$-regular trees. What is the correct value, as $n\to\infty$, of its measurable chromatic number $\chi_\mu(G_n)$ (Lyons–Nazarov 2011)?
- Status: SOLVED: $\chi_\mu(G_n)=(2+o(1))\,n/\ln n$.
- Evidence:
  - Upper bound: Bernshteyn, Adv. Math. 353 (2019) 153–223, arXiv:1604.07349, via a measurable Lovász Local Lemma. The paper says it "answers a question of Lyons and Nazarov" up to a factor 2.
  - Matching lower bound: Rahman–Virág, Ann. Probab. 45 (2017), bound factor-of-i.i.d. independent sets of $T_{2n}$ by density $(1+o(1))\ln(2n)/(2n)$; their factors commute with all automorphisms of the tree. The step to the free group is inequality (3.1) of the next paper.
  - The details are in Bernshteyn, "Borel fractional colorings of Schreier graphs", Ann. Henri Lebesgue 5 (2022), DOI 10.5802/ahl.145, arXiv:2105.11557, and in Marks' ICM erratum.
  - Relation to G: `G_prob_comb.md` marks P061-Q1 PARTIALLY SOLVED. P061-Q1 also asks for exact values of $\chi_{IID}(T_d)$ for small $d$, which Lyons–Nazarov's question about $G_n$ does not ask; Bernshteyn's thesis phrases it as "the correct order of magnitude".
- Most recent confirmation of openness: not applicable. Exact small-degree values: see P061-Q1 in G.
- Best known results now: $(2+o(1))\,n/\ln n$; $\chi_\mu\le d$ for degree $d\ge3$ (Conley–Marks–Tucker-Drob).
- Searches done (2026-12-06): arXiv abstract pages of 1604.07349 (Adv. Math. reference) and 2105.11557; OpenAlex title search (Ann. Henri Lebesgue version).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### ATT-nazarov-bitree-partial-energy: Partial energy without total energy on the bi-tree
- Statement: On the dyadic bi-tree $T^2$, is there a function $F$ with $\int_{\{\mathbb V^\mu\le x\}}(\mathbb I^*\mu)^2\le F(x)$ for every probability measure $\mu$ on the boundary?
- Status: SOLVED (negative)
- Evidence: Mozolyako–Volberg, "Essential differences of potential theories on a tree and on a bi-tree", C. R. Math. Acad. Sci. Paris (2022), DOI 10.5802/crmath.362, Zbl 1503.31015 (arXiv:2109.00021). The published text contains "Here is the question asked by Fedor Nazarov", and its abstract says that the third counterexample "disproves the estimate $\int_{T^2}\mathbb V^\nu_x\,d\nu\le F(x)$ for any $F$ whatsoever". On the one-parameter tree, $F(x)=x$ works. Remark (2026-12-22): in Section 5 the bound (12) of the potential is claimed for all indices $i$, but tall and long rectangles are undercounted when $2^i\lesssim M$ or $2^i\gtrsim n/M$; for the middle half of the indices it is true, and these suffice for (13).
- Most recent confirmation of openness: not applicable.
- Best known results now: no such $F$ on $T^2$; $F(x)=x$ on $T$.
- Searches done (2026-12-06): OpenAlex DOI lookup (journal version found); zbMATH `au:Mozolyako & au:Volberg` 11; journal PDF grepped ("Nazarov", "counterexample").
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### ATT-nazarov-density-square-function-wolff: Square function of density differences vs. Wolff energy for non-integer $s$
- Statement: For non-integer $0<s<d$ and every Radon measure $\mu$ on $\mathbb R^d$, is $\iint_0^\infty\big(\frac{\mu(B(x,r))}{r^s}-\frac{\mu(B(x,2r))}{(2r)^s}\big)^2\frac{dr}r\,d\mu(x)\approx\int\dot W^\mu_{\frac23(d-s),\frac32}\,d\mu$?
- Status: SOLVED (yes)
- Evidence: Chousionis–Prat–Tolsa, "Square functions of fractional homogeneity and Wolff potentials", IMRN 2016, DOI 10.1093/imrn/rnv202, arXiv:1410.5272, Theorem 1.1. It "answers a question of F. Nazarov (private communication)". The comparability fails for integer $s$.
  - The motivating problem, Wolff energy vs. $\|R^s\mu\|^2_{L^2(\mu)}$ for non-integer $s\in(1,d-1)$, is the Mateu–Prat–Verdera block of `B_riesz.md` (P053-Q1 / …), which is STILL OPEN.
- Most recent confirmation of openness: not applicable.
- Best known results now: as above.
- Searches done (2026-12-06): arXiv abstract page; OpenAlex title search (IMRN version).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none (see B for the motivating problem).

### ATT-nazarov-lebesgue-constants-ball-lower-bound: Lebesgue constants $\gtrsim\ln^nN$ for dilates of any bounded set containing a ball
- Statement: For $n\ge2$ and every bounded $W\subset\mathbb R^n$ containing a ball, is $L_N(W)=(2\pi)^{-n}\int_{\mathbb T^n}\big|\sum_{k\in\mathbb Z^n\cap NW}e^{ik\cdot x}\big|\,dx\ge c(W)\ln^nN$ for all large $N$?
- Status: STILL OPEN
- Evidence:
  - Source: Liflyand, "Lebesgue constants of multiple Fourier series", Online J. Anal. Comb. 1 (2006) #5, doi:10.61091/ojac-105, §4.2. Nazarov's conjecture extends Yudin's bound, Mat. Zametki 25 (1979), for convex $W$ containing a ball.
  - For $n=1$ it is the Littlewood conjecture (McGehee–Pigno–Smith; Konyagin).
  - No paper proves or refutes the conjecture for $n\ge2$. The multidimensional Littlewood bounds need every fibre to be large, which fails for sets with thin protrusions: Petridis, Math. Proc. Cambridge Philos. Soc. 154 (2013); Hanson, IMRN 2021, arXiv:2003.01561.
  - The most recent works of the same school do not mention it:
    - Liflyand–Podkorytov–Skopina, "Matrix summation of Fourier series", J. Math. Sci. (Oct 2026), DOI 10.1007/s10958-026-08673-z. It extends Yudin's general upper estimate to matrix dilations and remarks that "a sharp lower estimate is open even for the case where B is the unit ball" under diagonal anisotropic dilations, a different problem.
    - Liflyand–Podkorytov, "Hyperbolic Lebesgue constants", Israel J. Math. (2026), DOI 10.1007/s11856-026-2928-1.
    - Liflyand, "A general theorem on Lebesgue constants", J. Math. Sci. (2022): an asymptotic formula and upper estimates.
  - Related catalogue item: P006-Q3 (discrete vs. continuous Dirichlet kernels for convex domains).
- Most recent confirmation of openness: Liflyand (2006), §4.2: "This problem is still open." No later mention was found. The survey chapter of Ganzburg–Liflyand (2019), DOI 10.1007/978-3-030-12277-5_10, was not accessible.
- Best known results now:
  - $L_N(W)\gtrsim_W\ln^nN$ for convex $W$ containing a ball (Yudin 1979); $\asymp\ln^nN$ for convex polyhedra (Belinsky).
  - Every $W$ with non-empty interior gives $L_N(W)\gtrsim\ln N$. My remark: by Kronecker's theorem the $L^1(\mathbb T^n)$ norm is the limit of the $L^1(\mathbb T)$ norms of the image of $\mathbb Z^n\cap NW$ under $k\mapsto\sum_jM^{j-1}k_j$ as $M\to\infty$; then apply McGehee–Pigno–Smith.
- Searches done (2026-12-06):
  - OpenAlex `cites:W2184247572` (Liflyand 2006): 46 in total, 32 since 2016. Abstracts of the seven 2018–2026 analysis citers were read (Kolomoitsev–Lomako TAMS 2018; Ganzburg–Liflyand 2019; Liflyand 2022; Liflyand–Podkorytov 2026; Liflyand–Podkorytov–Skopina 2026; Liflyand, Mathematics 2026; Nursultanov–Tikhonov–Weisz, JFAA 2026). None mentions the conjecture.
  - OpenAlex search "lower bound for Lebesgue constants Yudin": 10, nothing new.
  - zbMATH `ti:"Lebesgue constants" & py:2010-2026 & (ti:lower | ti:below | ti:"lower bound" | ti:estimate)`: 2 (Tao, arXiv:2603.21453, and Pouchol, arXiv:2607.01836; both on interpolation on an interval, unrelated).
  - arXiv: `"Lebesgue constants" multiple Fourier` 1 (Liflyand 1995); author "Liflyand" 30 listings scanned.
  - WebSearch:
    - "Lebesgue constants lower bound ln^n N set containing a ball Nazarov conjecture Littlewood multiple Fourier series": 5, irrelevant;
    - "Ganzburg Liflyand The Lebesgue Constants of Fourier Partial Sums 2019 survey open problems": 5.
  - WebFetch of the 2026 and 2022 J. Math. Sci. article pages.
- Attack assessment: precision=precise (the constant may depend on $W$); tractability in a 2-day intense effort=medium for $n=2$, low in general; key difficulty=sets with thin protrusions in every lattice direction defeat fibre-ordering arguments (the weights $1/j$ in Hanson's inequality);
  suggested angle=compute $L_N(W)$ numerically for "disc plus spikes" sets in $\mathbb Z^2$ to see whether $\ln^2N$ survives. If it does, adapt the McGehee–Pigno–Smith test-function construction to the lattice points of the ball part.
- 2026-12-21: partial result of this project (sheet N223, item (vi), `targets/quasiperiodic-halos/AUDIT.md`; hostile audit and blind reconstruction VALID): for $F:\mathbb R^2\to[0,1]$ Lipschitz with compact support, $F=1$ on a disc, and $\theta\in\mathbb R^2$ Diophantine, the sets $\{k\in\mathbb Z^2:\{k\cdot\theta\}<F(k/N)\}$ have Lebesgue constants $\ge c\ln^2N$, $c$ depending only on the Diophantine exponent. This is a case of the planar lattice form of the conjecture, not of a fixed $W$. The status stays STILL OPEN. Searches of 2026-12-21 (arXiv listings, works citing Liflyand 2006, web) found no proof, no counterexample and nothing on quasi-periodic sets in the plane.
- 2026-12-22: partial result of this project (sheet N223, item (vii), `targets/quasiperiodic-halos/AUDIT.md`; hostile audit and blind reconstruction VALID): for $F:\mathbb R^n\to[0,\infty)$ Hölder continuous with compact support and almost every $u\in(0,\max F)$ the set $W=\{F>u\}$ satisfies $L_N(W)\ge c\ln^nN$ for all large $N$, with $c$ depending only on $n$ and the exponent; the threshold for $N$ depends on $u$, so no given set is settled, and the statement for every level would be the conjecture for all bounded open sets. The status stays STILL OPEN. Searches of 2026-12-22 (arXiv, Crossref, web; works citing Hanson, Petridis and Liflyand 2006 by title) found no proof, no counterexample and nothing on level sets.
- 2026-12-22: partial result of this project (sheet N223, items (ii)–(viii), `targets/quasiperiodic-halos/AUDIT.md`; hostile audit and blind reconstruction VALID): $L_N(W)\ge c\ln^nN$ for all large $N$, in every dimension and for all translates, for bounded sets $W$ with an interior corkscrew, cone or horn condition (John, Lipschitz and Hölder domains; unions of convex sets of inradius $\ge t$), for all bounded sets with one good exposed boundary point, for all bounded polyhedra and all bounded semialgebraic or subanalytic sets with interior points; stability under $N^{n-\varepsilon}$ changed lattice points; $L_N(W)/\ln N\to\infty$ for all bounded domains. (The items (vi), (vii) of the two lines above are now items (vii), (viii) of the sheet.) The status stays STILL OPEN: general bounded $W$, also bounded open sets in the plane (domains with exponentially thin cusps at all places and scales). Searches of 2026-12-22 (arXiv listings; works citing Yudin 1979, Travaglini 1993, Ash–De Carli 2009, Lebedev 2013, Hanson 2021) found no proof, no counterexample and no earlier bound of this order for general non-convex sets.
- 2026-12-22 (08:46 PT): partial result of this project, $n=2$ (sheet N223, items (x), (xi), `targets/lattice-lebesgue-general-2/AUDIT.md`; hostile audit and blind reconstruction VALID): the bound $c\ln^2N$ holds for all bounded $W$ that agree near one point with one side of a $C^2$ arc with non-zero curvature and a rational tangent direction there, or with a corner with rational sides, up to wrong lattice points whose density in thin bands along the arc (in rectangles at the corner) tends to $0$ at small scales; elsewhere $W$ is arbitrary. For a disc with exponentially thin cusps at a dense set of points and at all scales, under two conditions on their number and length, the constants are $\ge cN^{1/2}(\ln N)^{-3/2}$. The conjecture stays open in general. Checked again: Liflyand–Podkorytov, *Growth of Lebesgue constants*, Trans. A. Razmadze Math. Inst. 180 (2026), 167–174, does not mention it.
- 2026-12-22 (11:46 PT): partial result of this project (sheet N223, items (xii), (xiii), `targets/lattice-lebesgue-general-2/AUDIT.md`; hostile audit and blind reconstruction VALID). For every bounded $W\subset\mathbb R^n$, $n\ge2$, with $\lvert W\rvert>0$ whose boundary has upper Minkowski dimension less than $n$: a bound $c\ln^nN$ for typical translates of one linear image of $W$ (all $b\in[0,1)^n$ outside of a set whose measure tends to $0$) gives it for all translates of $NW$; $L_N(W)/\ln N\to\infty$ always; for $n=2$ the bound $c\ln^2N$ holds if thin sections are rare in one direction, rational or not, or if the sections at the distance $t$ from one supporting line contain segments of length $\ge ct^A$. The bound $c\ln^nN$ also holds for quasi-periodic sets with several Diophantine frequencies and semialgebraic windows. The status stays STILL OPEN. Searches of 2026-12-22 (arXiv, web; several readers) found no proof and no counterexample.
- 2026-12-22 (12:27 PT): partial result of this project (sheet N223, items (xiv)–(xvi) and (xii)(e), `targets/lattice-lebesgue-general-2/AUDIT.md`; hostile audit and blind reconstruction VALID). For $n=2$ and every bounded measurable $W$ with $\lvert W\rvert>0$, typical translates of $NW$ have constants that grow faster than $\ln N$, and at least like $\ln^2N$ if thin sections are rare in one rational direction, or if near one point $W$ agrees with one side of a curved arc or with a corner up to a set of small density. If the boundary of $W$ has upper Minkowski dimension less than $2$, the last condition gives the bound for all translates, and the arc or the corner may have any directions. The continuous analogue of the conjecture is false: for every $\psi(N)\to\infty$ there is a bounded open $W\supset(-1,1)^n$ with $\int_{[-N,N]^n}\lvert\widehat{1_W}\rvert\le\psi(N)$ for large $N$. The status stays STILL OPEN.
- Our progress (verified, from `problems.yaml`): N223 — partial; see [sheet](problems/N223-lebesgue-constants-nn-for-dilates-of-any-bounded/problem.pdf), `targets/lattice-lebesgue/AUDIT.md`.

### ATT-nazarov-peller-weak-type-lipschitz: Weak-type Lipschitz estimate for operator functions (Nazarov–Peller conjecture)
- Statement: For Lipschitz $f$ and self-adjoint $A,B$ with $A-B\in S_1$, is $\|f(A)-f(B)\|_{S_{1,\infty}}\le C\|f'\|_\infty\|A-B\|_{S_1}$?
- Status: SOLVED (yes)
- Evidence: Caspers–Potapov–Sukochev–Zanin, "Weak type commutator and Lipschitz estimates: resolution of the Nazarov–Peller conjecture", Amer. J. Math. 141 (2019) 593–610, DOI 10.1353/ajm.2019.0019, arXiv:1506.00778. They prove $\|f(X)-f(Y)\|_{1,\infty}\le c_{abs}\|f'\|_\infty\|X-Y\|_1$ in semifinite von Neumann algebras, which contains the conjecture with matching hypotheses.
- Most recent confirmation of openness: not applicable.
- Best known results now: as above, with an absolute constant.
- Searches done (2026-12-06): arXiv abstract page; OpenAlex title search (journal version).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### ATT-nazarov-shapiro-adjoint-toeplitz / P044-Q3: Is the adjoint of a composition operator strongly asymptotically Toeplitz?
- Statement: For a holomorphic self-map $\varphi$ of the disc that is not a rotation, and in particular for a disc automorphism, does $S^{*n}C_\varphi^*S^n$ converge strongly on $H^2$?
- Status: SOLVED (negative)
- Evidence:
  - Čučković–Nikpour, "On the Toeplitzness of the adjoint of composition operators", JMAA 408 (2013) 541–546, DOI 10.1016/j.jmaa.2013.06.030, Zbl 1322.47031: for every automorphism $\varphi_\alpha$ with $\alpha\ne0$, $C^*_{\varphi_\alpha}$ is not strongly asymptotically Toeplitz.
  - zbMATH review: "answers in the negative an open question raised by F. Nazarov and J. H. Shapiro".
  - The verdict agrees with `F_operators_pde.md` (P044-Q3).
- Most recent confirmation of openness: not applicable.
- Best known results now: $C_\varphi^*$ is strongly asymptotically Toeplitz if $|\varphi|<1$ a.e., or if $\varphi(0)=0$ and $\varphi$ is not a rotation (Nazarov–Shapiro). It is not for non-rotation automorphisms.
- Searches done (2026-12-06): zbMATH `any:"asymptotically Toeplitz"` (18; the record above is included); F's searches.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### ATT-nazarov-shapiro-wat-conjecture / P044-Q1: The WAT conjecture for composition operators on $H^2$
- Statement: For every holomorphic self-map $\varphi$ of the unit disc that is not a rotation $z\mapsto\omega z$, $|\omega|=1$ (the identity counts as a rotation), does $\widehat{\varphi^n}(n-k)=\int_{\mathbb T}\varphi^n\bar\zeta^{\,n-k}\,dm\to0$ as $n\to\infty$ for each fixed $k\in\mathbb Z$? Equivalently, is $C_\varphi$ weakly asymptotically Toeplitz with asymptotic symbol $0$?
- Status: STILL OPEN
- Evidence:
  - No proof and no counterexample was found. The verdict agrees with `F_operators_pde.md` (P044-Q1).
  - Nazarov–Shapiro (Complex Var. Elliptic Equ. 52 (2007)) prove the conjecture in four cases: $\varphi(0)=0$; $C_\varphi$ compact; $|\varphi|<1$ a.e. on $\mathbb T$; $\varphi$ inner with a singular set of measure zero. Their Thm 2.2 shows that every $C_\varphi$ is mean-WAT. Shapiro, JMAA 333 (2007), DOI 10.1016/j.jmaa.2006.10.054, extends this to $(C,\alpha)$ means.
  - Reduction: with $E=\{|\varphi|=1\}$ and $b_{n,n-k}=\int_E\varphi^nz^{k-n}dm$, the conjecture says $b_{n,n-k}\to0$.
  - Shayya, PAMS 139 (2011) 3633–3643, DOI 10.1090/S0002-9939-2011-10867-0: $\sum_n|b_{n,n}|^2/n<\infty$ and $\frac1N\sum_{n=M}^{M+N}|b_{n,n}|^2\le C/\log(N/\pi)$ (also on the torus).
  - Abi-Khuzam, arXiv:1909.06634 and Anal. Math. Phys. (2018), DOI 10.1007/s13324-018-0272-2: uniformly in $k\in\mathbb Z$ and $M$, $\frac1{N+3}\sum_{n=M}^{M+N}|b_{n,n-k}|^2\le C'/\big(\log(N+3)\log[\log(N+4)/\log4]\big)$, where $C'$ depends only on $\varphi(0)$.
  - The 2023–2026 citing works concern weighted operators, other spaces or inner projections, and none claims WAT:
    - Lindström–Miihkinen–Mleczko–Norrbo, CVEE 2023;
    - Lin–Lu–Zu, arXiv:2607.04102 (Fock spaces);
    - Rada, Rend. Circ. Mat. Palermo 2026, DOI 10.1007/s12215-026-01523-6 (inner projections; full text not accessible, no claim visible in its metadata);
    - Manhas–Zhao 2026.
  - P044-Q3 has a negative answer (see ATT-nazarov-shapiro-adjoint-toeplitz), so the route through strong asymptotic Toeplitzness of $C_\varphi^*$ is closed.
- Most recent confirmation of openness: Abi-Khuzam, arXiv:1909.06634, §1: "At present, it is not known if (1.1) is true, even when $k=0$", where (1.1) is $\lim_n b_{n,n-k}=0$. No 2023–2026 statement of either openness or a solution exists among the 21 citing works.
- Best known results now: the special cases and mean versions above. The strongest quantitative bound is Abi-Khuzam's $1/(\log N\log\log N)$ decay of the Cesàro means of $|b_{n,n-k}|^2$, uniform in $k$; F records an iterated-logarithm refinement.
- Searches done (2026-12-06):
  - OpenAlex: `cites:W2134736558` (Nazarov–Shapiro) 21; `cites:W2070632935` (Shayya) 2, both Abi-Khuzam.
  - arXiv:
    - `"WAT conjecture"` 0;
    - `"weakly asymptotically Toeplitz"` 3;
    - `"asymptotically Toeplitz"` 11;
    - `Toeplitzness composition operator` 53;
    - `inner projections Toeplitzness` 5.
    The 2026 hits (2611.01717, 2608.25740, 2607.04102) concern other operators.
  - zbMATH `any:"asymptotically Toeplitz"`: 18 (latest Rada, 2027 volume).
  - WebSearch:
    - "\"WAT conjecture\" composition operator weakly asymptotically Toeplitz Nazarov Shapiro proof": 5 links, no solution;
    - Rada 2026: 5;
    - Matache's 2018 problem chapter, DOI 10.1007/978-3-319-70154-7_11: 5. The chapter lists asymptotic Toeplitz operators among its topics; its text was not accessible.
  - TeX source of arXiv:1909.06634, §1, read.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=when $\varphi(0)\ne0$, decay of $\int_E\varphi^n\bar z^{\,n-k}dm$ on $E=\{|\varphi|=1\}$ is a Rajchman-type property of a push-forward measure, with no known handle;
  suggested angle=try a counterexample in which $\varphi|_E$ imitates a non-Rajchman (Riesz-product-like) map, or prove the inner case with $\varphi(0)\ne0$ via Aleksandrov–Clark measures.
- Our progress (verified, from `problems.yaml`): N166 — answered; see [sheet](problems/N166-the-wat-conjecture/problem.pdf), `targets/wat-conjecture/AUDIT.md`.

### ATT-nazarov-sodin-gef-hole-forbidden-region / P067-Q4: Forbidden region for Gaussian entire function zeros on the hole event
- Statement: Condition the planar Gaussian entire function on having no zeros in $|z|<r$. As $r\to\infty$, is there a macroscopic zero-free region next to the hole?
- Status: SOLVED (yes)
- Evidence: Ghosh–Nishry, Comm. Pure Appl. Math. 72 (2019), DOI 10.1002/cpa.21800, arXiv:1609.00084. The limiting conditional zero measure is $e\cdot m_{\{|w|=1\}}+\mathbf 1_{\{|w|\ge\sqrt e\}}\,dm/\pi$, so the annulus $r<|z|<\sqrt e\,r$ is asymptotically zero-free; "this answers a question posed by Nazarov and Sodin". Nishry–Wennman (arXiv:2009.08774) treat general hole shapes. The verdict agrees with `C1_random_zeros.md` (P067-Q4, SOLVED).
- Most recent confirmation of openness: not applicable.
- Best known results now: as above, with error $O(r\log^2r)$ for smooth linear statistics.
- Searches done (2026-12-06): arXiv abstract page of 1609.00084; OpenAlex title search (CPAM version, vol. 72).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### ATT-nazarov-sodin-nodal-component-questions: Large components and component-count variance for random nodal sets (Sodin's lecture notes)
- Statement: The questions come from Sodin's *Lectures on random nodal portraits* (2012/16), on joint work with Nazarov. For the random plane wave $F$ on $\mathbb R^2$:
  - Question 5: a.s. $Z(F)$ has no unbounded component.
  - Question 6: for each $\varepsilon>0$, $\mathbb P\big(\{F>\varepsilon\}\cap B(R)$ has a component of diameter $>\varepsilon R\big)\to0$.
  - Question 2 (for fields satisfying Nazarov–Sodin-type hypotheses): find the asymptotics of $\operatorname{Var}N(R;F)$. Is it of order $\operatorname{vol}B(R)$?
- Status: PARTIALLY SOLVED
- Evidence:
  - Question 6 is solved. Muirhead–Rivera–Vanneuville (with Köhler-Schindler), Ann. Probab. 51 (2023), DOI 10.1214/23-aop1633, arXiv:2010.11770, Corollary `c:sodin`: for isotropic fields under their Assumption with $|\kappa(x)|\log^{(k)}|x|\to0$, for every $\ell<0$ and $\varepsilon>0$, "$\mathbb P[\{f\ge-\ell\}\cap B_0(R)$ has a component with diameter greater than $\varepsilon R]\to0$". They add: "For the RPW, this answers a question of Sodin [Question 6]".
  - Question 2 is answered for short-range fields. Beliaev–McAuley–Muirhead, Ann. Probab. 52 (2024), DOI 10.1214/23-aop1672, arXiv:2205.09085, assume correlations decay like $|x|^{-\beta}$ with $\beta>9d$:
    - $\operatorname{Var}N_\star(R,\ell)/\operatorname{Vol}(\Lambda_R)\to\sigma^2$, with a central limit theorem;
    - $\sigma>0$ when $\int q>0$, e.g. for the Bargmann–Fock field, at every level including the nodal one.
  - For the random plane wave the volume-order guess fails at non-zero levels. Results quoted in Beliaev–McAuley–Muirhead, Ann. Inst. Henri Poincaré Probab. Stat. (2025), DOI 10.1214/23-aihp1430, arXiv:2303.07823:
    - $\operatorname{Var}\ge cR^3$ under a derivative condition (Beliaev–McAuley–Muirhead 2022), the expected order;
    - $\operatorname{Var}\le cR^{7/2}$ at all levels (the 2025 paper itself);
    - for the nodal level, only a small polynomial lower bound $cR^\eta$ (Nazarov–Sodin, spherical setting).
  - Question 5 is open: Muirhead–Rivera–Vanneuville state it as a conjecture: "Let $f$ be a Gaussian field satisfying Assumption … that is $D_4$-symmetric (e.g. $f$ is the RPW). Then $\{f=0\}$ has no unbounded connected components."
  - Consistent with C2: P067-Q17 (SOLVED), P067-Q18 (STILL OPEN), P100-Q1 and P100-Q2 (PARTIALLY SOLVED), which are the spherical-ensemble analogues.
- Most recent confirmation of openness: For Question 5, Muirhead–Rivera–Vanneuville (2023), open problems section: "The most fundamental question still to be answered for planar Gaussian percolation is whether the nodal lines (i.e. the $\ell=0$ level lines) are bounded … This is known in the case that $\kappa\ge0$, but not for several important examples such as the RPW." None of the 21 citers since 2024 resolves it.
- Best known results now: Question 6 is solved for the random plane wave. For Question 2, the variance is of volume order for short-range fields; for the random plane wave, $cR^3\le\operatorname{Var}\le cR^{7/2}$ at generic non-zero levels, and $cR^\eta\le\operatorname{Var}\le cR^{7/2}$ at the nodal level. Question 5 is open.
- Searches done (2026-12-06):
  - TeX sources of arXiv:2010.11770, 2205.09085 and 2303.07823 grepped.
  - OpenAlex `cites:W3094038065` (Muirhead–Rivera–Vanneuville) since 2024: 21 (titles scanned, 5 abstracts read; none on the random plane wave nodal set).
  - arXiv: `"random plane wave" percolation` 2; `"random plane wave" unbounded nodal` 0; `monochromatic random wave percolation` 3.
  - OpenAlex title searches for the three journal versions.
- Attack assessment: precision=precise for Questions 5 and 6, semi for Question 2 ("under some assumptions"); tractability in a 2-day intense effort=low; key difficulty=the random plane wave has no positive association, and sprinkling arguments give no finite-size criterion at the critical level;
  suggested angle=none for Question 5 in a short effort; for Question 2, try to lower the $R^{7/2}$ upper bound for the random plane wave using oscillation of $J_0$ in the covariance formula of arXiv:2303.07823.
- 2026-12-22: status unchanged (PARTIALLY SOLVED). Question 2, random plane wave, nodal level: $\operatorname{Var}N(R;F)\ge cR/\log R$, and for every fixed $\rho>2j$ ($j$ the first zero of $J_0$) the number of components of diameter at most $\rho$ in the disc of radius $R$ has variance at least $c_\rho R^2$ (this project; hostile audit and blind reconstruction passed; sheet N225, items (11) and (12); `targets/nodal-variance-lower/AUDIT.md`). The order at the nodal level stays open, between $R/\log R$ and $R^{10/3+\gamma}$. Searches as under P127-Q1.
- 2026-12-22, 02:24 PT: status unchanged (PARTIALLY SOLVED). Question 2, random plane wave, every level: let $\nu(\ell)$ be the mean number of components of $\{F=\ell\}$ (or of $\{F\ge\ell\}$) per unit area. In the disc of radius $R$ the variance of their number is $\sim\frac83\ell^2\nu'(\ell)^2R^3$, with a central limit theorem, at every level $\ell\ne0$ with $\nu'(\ell)\ne0$, and it is $o(R^3)$ at the other levels (this project; hostile audit and blind reconstruction passed; sheet N225, Theorem A; `targets/level-count-clt/AUDIT.md`). This proves Conjecture 2.22 of Beliaev–McAuley–Muirhead (Probab. Math. Phys. 3 (2022)) for the plane wave, except that the set of exceptional levels is not shown to be finite. Question 2 itself concerns the nodal level; there the order stays open, between $R/\log R$ and $o(R^3)$. Searches: `targets/level-count-clt/audit_hostile_A.md`, Section 5.
- 2026-12-22, 02:42 PT: status unchanged (PARTIALLY SOLVED). Question 2, nodal level (this project; sheet N225, items (11) and (13)–(15); `targets/nodal-variance-lower/AUDIT.md`, parts E and D; hostile audits, a blind reconstruction and an independent proof, all VALID). Random plane wave: $\operatorname{Var}N(R;F)\ge cR$ (instead of $cR/\log R$), so the order lies between $R$ and $o(R^3)$. For some plane waves with a smooth positive non-constant spectral density on the circle the variance is at least $cR^3$; so the assumptions of Theorem 1 of the source do not imply the volume order. Planar fields with a sufficiently regular spectral density on $\mathbb R^2$: at least $cR^2$ at every level. Reference added: P. Kurlberg, I. Wigman, Adv. Math. 330 (2018), 516–552 (the mean density of nodal components depends continuously on the spectral measure, and it is $0$ for some measures).
- 2026-12-22, 02:59 PT: status unchanged (PARTIALLY SOLVED). Question 2, random plane wave, nodal level: $\operatorname{Var}N(R;F)\le CR^{5/2}$ (this project; sheet N225, item (16); `targets/nodal-variance-cubic/AUDIT.md`; two independent complete proofs, each audited by the author of the other one). So the order lies between $R$ and $R^{5/2}$; the prediction is $R^{2+o(1)}$. In the literature the best upper bound is $R^{7/2}$ (Beliaev–McAuley–Muirhead 2025).
- 2026-12-22, 03:06 PT: status unchanged (PARTIALLY SOLVED). Question 2 for general fields (this project; sheet N225, Theorem B; `targets/nodal-variance-lower/AUDIT.md`, part F; hostile audit and blind reconstruction, both VALID): for every stationary Gaussian field on $\mathbb R^d$, $d\ge2$, with $C^3$ paths whose spectral measure has an absolutely continuous part, the number of components of $\{F=\ell\}$, and of $\{F\ge\ell\}$, in a cube or ball of size $R$ has variance at least $cR^d$ at every level. So the limiting variance in Theorem 3 of Beliaev–McAuley–Muirhead (Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025)) is always positive, which answers their Question 1. Random plane wave, nodal level: $cR\le\operatorname{Var}N(R;F)\le CR^{5/2}$ (upper bound: `targets/nodal-variance-cubic/AUDIT.md`). Still open: the order at the nodal level for the random plane wave, the order for non-integrable covariances in general, asymptotics in balls, Question 5. Searches of 22 December 2026 (works citing the papers of Beliaev–McAuley–Muirhead, arXiv lists of seven authors, web; `audit_hostile_F.md`, Section 5): no earlier proof found.
- 2026-12-22, 05:13 PT: status unchanged (PARTIALLY SOLVED). Random plane wave, nodal level, concentration (a partial result around Question 2, not itself one of the questions; this project; sheet N225, items (17) and (18); `targets/plane-wave-concentration-exponent/AUDIT.md`; hostile audit and blind reconstruction, both VALID): with $\kappa=\lim\mathbb EN(R;F)/(\pi R^2)$, for all small $\varepsilon$ and $R\ge R_0(\varepsilon)$, $\mathbb P\{|N(R;F)/(\pi R^2)-\kappa|>\varepsilon\}\le2\exp(-c\,\varepsilon R/\log(1/\varepsilon))$ and $\mathbb P\{N(R;F)/(\pi R^2)<\kappa-\varepsilon\}\ge e^{-C\varepsilon R}$. So the best power of $\varepsilon$ is $1$, up to the logarithm; the literature has $\varepsilon^{16}$ (L. Priya, Ann. Inst. Henri Poincaré Probab. Stat. 62 (2026), Theorem 1.6), and this project had $\varepsilon^{3+\gamma}$ for all $R\ge1$. Nothing follows for the variance. Still open: Question 2 at the nodal level (order between $R$ and $R^{5/2}$) and Question 5. Searches: `targets/plane-wave-concentration-exponent/audit_hostile_A.md`, Section 7.
- 2026-12-22, 05:34 PT: status unchanged (PARTIALLY SOLVED). Question 2 for fields with a bounded spectral density (this project; sheet N225, Theorem C; `targets/nodal-variance-general/AUDIT.md`, part N225; hostile audit and blind reconstruction, both VALID; the case of balls has a complete proof that was read by one person only): let $F$ be a stationary Gaussian field on $\mathbb R^d$, $d\ge2$, with $C^3$ paths whose spectral measure has a density $\rho$ with $\sum_{z\in\mathbb Z^d}\sup_{z+[0,1]^d}\rho<\infty$. At every level the number of components of $\{F=\ell\}$, and of $\{F\ge\ell\}$, in a cube or ball of size $R$ has a variance of exact order $R^d$ and satisfies the central limit theorem; for the nodal set, and at every level if $\rho$ is continuous at $0$, the variance is $\sim\sigma^2$ times the volume with $\sigma^2>0$. So for these fields the answer to Question 2 is the expected one, and Question 1 of Beliaev–McAuley–Muirhead (2025) has the answer yes. The covariance need not be integrable (known before: Beliaev–McAuley–Muirhead 2025 and McAuley 2026 for integrable covariances). Still open: the random plane wave at the nodal level (order between $R$ and $R^{5/2}$), unbounded spectral densities in general, Question 5. Searches: `targets/nodal-variance-general/audit_hostile_A3.md`, Section 7.
- 2026-12-22, 06:03 PT: status unchanged (PARTIALLY SOLVED). Waves with a density on the sphere (this project; sheet N225, item (19); `targets/nodal-variance-general/AUDIT.md`, part N094; hostile audit and blind reconstruction, both VALID): if the spectral measure is $a(\omega)\,d\omega$ on the unit sphere of $\mathbb R^d$ with a bounded function $a$ of full support, then at every level the number of components of $\{F=\ell\}$, and of $\{F\ge\ell\}$, in a cube of side $R$ has a variance $\le CR^{d+1}$ (before: $R^{(3d+1)/2}$ for the isotropic wave, Beliaev–McAuley–Muirhead 2025, Corollary 2). So for the non-isotropic plane waves of item (13) the variance of the nodal count in squares has the exact order $R^3$. Question 2 for the random plane wave at the nodal level (between $R$ and $R^{5/2}$) stays open.
- 2026-12-22, 07:11 PT: status unchanged (PARTIALLY SOLVED). Question 2 for all spectral measures (this project; sheet N225, Theorems D and E; `targets/nodal-variance-general/AUDIT.md`, part N225 (Theorems D, E); hostile audit and blind reconstruction, both VALID). The expected volume order is true for bounded spectral densities (Theorem C, now with two independent proofs also for balls) and false under the assumptions of Theorem 1 of the lecture notes, even for isotropic fields: for the sum of two independent isotropic monochromatic waves with different wave numbers the nodal count has a variance of exact order $R^{d+1}$, for a set of positive measure of the ratio of the intensities, and for some isotropic fields with a spectral density that is smooth and positive off $0$ it has the exact order $R^{2d-2\alpha}$, $0<\alpha<1$, with a limit law that is not Gaussian. For all fields with $C^3$ paths and decaying covariance the first two Wiener chaoses give the variance up to $o(B(R)R^d)$, $B(R)R^d$ a general upper bound. Open: the asymptotics where these terms vanish, above all for the random plane wave at the nodal level; Question 5.
- Our progress (verified, from `problems.yaml`): N225 — partial; see [sheet](problems/N225-large-components-and-component-count-variance-fo/problem.pdf), `targets/nodal-variance-general/AUDIT.md`.

### ATT-nazarov-treil-matrix-factorization-extrapolation / P009-Q3: Jones factorization and Rubio de Francia extrapolation for matrix $\mathcal A_p$ weights
- Statement: Do the Jones factorization theorem and Rubio de Francia extrapolation hold for $d\times d$ matrix weights in the class $\mathcal A_p$ (Nazarov–Treil 1996, §11.5.4)?
- Status: SOLVED (yes)
- Evidence: Bownik–Cruz-Uribe, "Extrapolation and factorization of matrix weights", Math. Ann. 395 (2026), DOI 10.1007/s00208-026-03465-x, arXiv:2210.09443. They prove both, using convex-set-valued maximal operators, and say that "our work answers a longstanding open question first raised (we believe) by Nazarov and Treil". The matrix $A_2$ conjecture with exponent 1 is a different question, not Nazarov's; it was disproved by Domelevo–Petermichl–Treil–Volberg (arXiv:2402.06961, sharp exponent $3/2$).
- Most recent confirmation of openness: not applicable.
- Best known results now: as above. Cruz-Uribe (arXiv:2508.13352) notes that extrapolation does not give the sharp constants in the matrix case.
- Searches done (2026-12-06): arXiv abstract page (v4); OpenAlex title search (Math. Ann. 395 (2026)).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### ATT-nazarov-zvavitch-rotation-invariant-surface-area: Maximal $\gamma_p$-surface area of convex bodies
- Statement: For the probability measure $\gamma_p$ with density $c_{n,p}e^{-|y|^p/p}$ on $\mathbb R^n$, what is the order in $n$ of $\sup_Q\gamma_p(\partial Q)$ over convex bodies $Q$?
- Status: SOLVED
- Evidence: Livshyts, "Maximal surface area of a convex set in $\mathbb R^n$ with respect to exponential rotation invariant measures", JMAA 404 (2013) 231–238, arXiv:1606.02129: Theorem 1: the supremum lies between $e^{-9/4}n^{3/4-1/p}$ and $C(p)n^{3/4-1/p}$ (the order in $n$ for fixed $p$; no limit is proved). The problem was suggested by Nazarov and Zvavitch (acknowledgment). For $p=2$ this recovers Ball's upper and Nazarov's lower bound, $n^{1/4}$.
- Most recent confirmation of openness: not applicable.
- Best known results now: $\asymp_pn^{3/4-1/p}$.
- Searches done (2026-12-06): arXiv abstract page (journal reference JMAA 404 (2013) confirmed).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### ATT-nps-doubling-index-conjecture: Average doubling index of Laplace eigenfunctions on surfaces (strong form ≡ P034-Q6 / P067-Q13 / P132-Q3)
- Statement: On a closed smooth surface, cover $M$ by $\sim\lambda$ discs $B_i$ of radius $C\lambda^{-1/2}$, centred on the nodal set of $\varphi_\lambda$ and with bounded overlap.
  - Strong form: $\frac1{\#B_i}\sum_iN(B_i)\le C$. This is equivalent to $\mathcal H^1(Z_{\varphi_\lambda})\le C\sqrt\lambda$.
  - Weak form: at least half of the $B_i$ have $N(B_i)\le C$. This implies quasi-symmetry, $c<|\{\varphi_\lambda>0\}|/|\{\varphi_\lambda<0\}|<C$.
- Status: SOLVED (preprint), affirmatively, since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20), before that STILL OPEN
- Claimed solution (why UNCLEAR until 2026-12-21): the strong form is equivalent to $\mathcal H^1(Z)\le C\sqrt\lambda$ on surfaces, which an AI-generated unrefereed preprint of 2026-10-06 ("Sharp nodal length on smooth surfaces", DOI 10.83295/hjra-nn68, organizational author) claims to prove; the strong form implies the weak form. See the block P034-Q6 / P067-Q13 / P132-Q3 in `C2_nodal.md`. Not counted under the policy for AI-generated claims.
- Evidence:
  - Logunov–Malinnikova, Current Developments in Mathematics 2018, arXiv:1908.01639, §3.5, state both forms.
  - Neither form is stated in NPS 2005 itself: its §7.3 (arXiv v2 TeX) contains only the reformulation of Yau's conjecture as "the expectation of the doubling exponent of $f_\lambda$ on a random metric disc of radius $\sim1/\sqrt\lambda$ is bounded". The attribution to Nazarov, Polterovich and Sodin is through Logunov–Malinnikova §3.5.
  - The strong form is equivalent to the upper bound in Yau's conjecture in dimension 2, which is STILL OPEN in `C2_nodal.md` (P034-Q6 / P067-Q13 / P132-Q3).
  - The weak form is known for real-analytic metrics (Donnelly–Fefferman).
  - For smooth metrics only the consequence, quasi-symmetry, is announced. Muirhead–Wigman, arXiv:2604.22567 (2026): "Recently, Logunov-Nazarov [LoNa] extended the quasi-symmetry to smooth closed surfaces", where [LoNa] is "to appear". No Logunov–Nazarov preprint was on arXiv on 2026-12-06. Quasi-symmetry alone does not give the weak doubling-index statement.
  - Neighbouring C2 items, all STILL OPEN: P034-Q1 (remove $\sqrt{\log\log\lambda}$ from the NPS local asymmetry bound), P034-Q2, P034-Q3.
- Most recent confirmation of openness:
  - For the strong form, as recorded in C2: Kenig–Zhao, La Matematica (Apr 2026), DOI 10.1007/s44007-026-00218-9, give "Lower bound: $c_1\sqrt\lambda$, upper bound: $\lambda^c$ (Logunov)".
  - For the weak form, Logunov–Malinnikova §3.5 state it as a conjecture; only its quasi-symmetry consequence is announced (Muirhead–Wigman, Apr 2026).
- Best known results now: on surfaces $\mathcal H^1(Z)\le C\lambda^{3/4-\beta}$ (Logunov–Malinnikova); the weak form holds for real-analytic metrics; quasi-symmetry on smooth surfaces is announced but unpublished.
- Searches done (2026-12-06):
  - arXiv author listings "Logunov" (51) and "Nazarov, F" (105): no joint paper; the latest Nazarov listing is arXiv:2610.30327, Hagelstein–Nazarov–Radillo-Murguia.
  - C2's searches for P034 and P067.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=no mechanism controls the distribution of doubling indices at the wavelength scale for smooth metrics (this is Yau's problem in 2D);
  suggested angle=none for a short effort; the nearest concrete target is removing $\sqrt{\log\log\lambda}$ (P034-Q1).
- 2026-12-21: **SOLVED (preprint): both forms hold on every closed smooth surface, with a constant that depends on the metric.** "Sharp nodal length on smooth surfaces", DOI 10.83295/hjra-nn68 (manuscript without named human authors, public since 6 Oct 2026; unrefereed; automated assistance disclosed by the authors), Theorem 5.5 (bounded mean growth) and Theorem 1.1. Proof read line by line by two independent readers, no gap (`catalog/recheck/deep_check_N086_A.md`, `catalog/recheck/deep_check_N086_B2.md`; the derivation of the covering form is in Section 6 of the latter). A constant that does not depend on the metric is impossible (surfaces of revolution with long thin arms). Quasi-symmetry on closed smooth surfaces follows. See the last line of the block P034-Q6 / P067-Q13 / P132-Q3 in `C2_nodal.md`.

### ATT-nps-higher-dim-positivity-volume / P034-Q4: Optimal positivity volume of harmonic functions in terms of the doubling exponent, $n\ge3$
- Statement: For $n\ge3$ and $u$ harmonic in the unit ball $\mathbb B\subset\mathbb R^n$ with $u(0)=0$, what is the optimal lower bound for $\operatorname{Vol}(\{u>0\}\cap\mathbb B)$ in terms of the doubling exponent $\beta(\mathbb B,u)$ (NPS 2005, §7.4)? Carleman's method gives $c\beta^{-(n-1)}$.
- Status: PARTIALLY SOLVED (preprint; the question on harmonic functions is solved), since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (claimed solved in an unrefereed September 2026 preprint)
- Evidence:
  - Zhehui Wang, arXiv:2609.11444 v2 (22 Sep 2026; still the latest version on 2026-12-06), claims that $\mathcal H^n(\{u>0\}\cap\frac12B)\ge c(\log(1+\mathcal N))^{1-n}$ and that this order is sharp.
  - The paper discloses principal AI assistance (C2). It has no citations (OpenAlex W7212268871: 0), no review and no independent check.
  - Nazarov's archived web problem 1 (harmonic polynomials in $\mathbb R^3$, $\operatorname{Vol}\ge c_dN^{-d}$) would follow from the claim, at least when $P$ vanishes well inside the ball (attributed note; not checked).
  - The verdict agrees with `C2_nodal.md`.
- Most recent confirmation of openness: before the claim, NPS §7.4: "we believe that this estimate is very far from being sharp". No 2023–2026 statement of openness was found (C2).
- Best known results now: claimed $(\log\beta)^{1-n}$ (Wang 2026); refereed $\beta^{-(n-1)}$; for eigenfunctions in dimension $n\ge3$, ratio $\gtrsim\lambda^{-(n-1)/2}$ (Mangoubi 2008).
- Searches done (2026-12-06): arXiv abstract page of 2609.11444 (v1, v2); OpenAlex DOI lookup (0 citations); C2's searches.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (as verification); key difficulty=checking a long AI-assisted frequency-layer argument;
  suggested angle=verify the positivity-set theorem, then attack the eigenfunction analogue $(\log\lambda)^{1-n}$.
- 2026-12-22, 02:39 PT: **PARTIALLY SOLVED (preprint)**, as P034-Q4 in `C2_nodal.md`: the question on harmonic functions is solved by Z. Wang, arXiv:2609.11444v2 (22 September 2026, unrefereed; automated assistance disclosed by the author), Theorem 1.6 and Proposition 6.6 (proof read by two readers, `catalog/recheck/deep_check_N227_A.md`, `catalog/recheck/deep_check_N227_B.md`); the question on eigenfunctions is open for smooth metrics that are not real-analytic.
- Our progress (verified, from `problems.yaml`): N084 — partial; see [sheet](problems/N084-optimal-lower-bound-for-vol-u-0-in-terms-of-doub/problem.pdf), `targets/positivity-volume-analytic/AUDIT.md`.

### ATT-nsv-allocation-basin-neighbours / P037-Q3 / P037-Q5: Mean number of neighbouring basins ($8/3$) and of basins at a maximum ($8$)
- Statement: For gravitational allocation to the zeros of the planar Gaussian entire function $f$, with $U=\log|f|-|z|^2/2$, prove two identities:
  - $\mathbb EN_z=8/3$, where $N_z$ is the number of basins neighbouring a typical basin (NSV Question 12.3);
  - $\mathbb EM=8$, where $M$ is the number of basins meeting at a typical local maximum of $U$ (NSV §12.3; Nazarov–Sodin ICM 2010).
- Status: PARTIALLY SOLVED
- Evidence:
  - Abreu, J. Fourier Anal. Appl. 28 (2022), DOI 10.1007/s00041-022-09979-7, arXiv:2210.06721, proves the critical-point densities: saddles $\frac4{3\pi}$ and local maxima $\frac1{3\pi}$ per unit area (zeros: $\frac1\pi$). He leaves the identities open: "To provide an answer for the questions in [NSV] it is necessary to show the identities (1) and (2)".
  - The verdict agrees with `C1_random_zeros.md` (P037-Q3 and P037-Q5). C1 adds a mass-transport observation, which assumes that a.s. no saddle connects to another saddle:
    - the mean number of saddle–zero incidences per basin is exactly $8/3$, and the mean skeleton degree of a maximum is exactly $8$;
    - so $\mathbb EN_z=8/3$ iff the dual graph a.s. has no loops or multiple edges;
    - and $\mathbb EM=8$ iff no basin a.s. touches a maximum in two corners.
  - Observation in this file (unverified): C1's two remarks together give a dichotomy for $M$.
    - If $M$ counts basin corners at the maximum (the skeleton degree), $\mathbb EM=8$ already follows from Abreu's densities, provided a.s. no saddle connects to another saddle.
    - If $M$ counts distinct basins, $\mathbb EM<8$ as soon as the structurally stable skeleton loops that C1 observed numerically (a loop at $p$ around a single-saddle basin) have positive probability at maxima of degree $\ge3$. Such a loop makes the surrounding basin meet $p$ in two corners, so $M\le\deg p-1$.
    - NSV's own remark that "the graph may have multiple edges and loops" makes the second reading problematic.
  - Internal project work, in progress and unaudited on 2026-12-06 (`targets/gef-basins/`):
    - `constructor_A.md` gives a written proof, tagged [proved], that a.s. no gradient curve joins two saddles, and that $\mathbb E\,S(a_0)=8/3$ and $\mathbb E^0_{\max}\deg=8$ for the incidence counts. This is the rigorous form of the first reading above.
    - `NOTE.md` lists as its target (claim C4, not yet proved) that a loop saddle or a double adjacency occurs with positive probability. That would give $\mathbb EN_0<8/3$ and $\mathbb E^0_{\max}M<8$, making NSV Question 12.3 and $\mathbb EM=8$ false as literally stated.
    - The status here rests on the published literature and stays PARTIALLY SOLVED until that work is checked.
  - None of Abreu's 11 citers proves either identity; the latest is Abreu–Shirai, arXiv:2605.17296.
- Most recent confirmation of openness: Abreu (2022), the remark quoted above. No later paper proves (1) or (2).
- Best known results now: both densities are proved (Abreu); every basin has area $\pi$ (NSV); the mean incidence numbers are $8/3$ and $8$ (C1 by mass transport, assuming no saddle connections; internal written proof in `targets/gef-basins/constructor_A.md`). Open: whether the dual graph is a.s. simple, and whether maxima are a.s. cut-vertex-free.
- Searches done (2026-12-06):
  - OpenAlex `cites:W4309583150` (Abreu): 11, rechecked.
  - C1's searches: arXiv 6 queries on basins, saddles and spectrogram maxima (8–33 hits each); zbMATH 2; WebSearch 2×5.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium-high; key difficulty=deciding on an open set of configurations whether two zeros can be joined by two distinct saddles, and whether skeleton loops occur;
  suggested angle=find explicit entire functions $g$ whose $\log|g|-|z|^2/2$ shows either configuration in a structurally stable way, then transfer to the Gaussian entire function by local approximation with positive probability. If no such $g$ exists, prove simplicity via the flux identity (area of a mountain equals half the sum of the zero-corner angles).
- Our progress (verified, from `problems.yaml`): N065 — answered (disproved); see [sheet](problems/N065-en-z-8-3/problem.pdf), `targets/gef-basins/AUDIT.md`.
- Our progress (verified, from `problems.yaml`): N067 — answered; see [sheet](problems/N067-number-m-of-basins-meeting-at-a-local-maximum-me/problem.pdf), `targets/maxima-tail-exponential/AUDIT.md`.

### ATT-nsv-allocation-maxima-graph / P037-Q7: Skeletons of the gravitational allocation for $N$ uniform points on the sphere (NSV Question 12.6)
- Statement: Let $a_1,\dots,a_N$ be i.i.d. uniform on $\widehat{\mathbb C}$ and $V(z)=\sum_i\log|z-a_i|-\frac N2\log(1+|z|^2)$. Describe all skeletons of the gradient flow of $V$ that occur with positive probability. Vertices are the local maxima of $V$, and edges are the basin-boundary curves.
- Status: STILL OPEN
- Evidence:
  - The attributed note describes Question 12.6 as asking for density and degree statistics of the Gaussian entire function maxima graph. NSV's text (GAFA 17 (2007) §12.4; verbatim in `catalog/papers/P037.md`) differs:
    - the planar skeleton is the subject of Question 12.5, i.e. P037-Q6 ("non-trivial topological restrictions on finite parts of the skeleton");
    - Question 12.6 is the spherical finite counterpart stated above;
    - the degree statistics are P037-Q3 / P037-Q5 (ATT-nsv-allocation-basin-neighbours).
  - Holden–Peres–Zhai, Ann. Probab. 49 (2021), DOI 10.1214/20-aop1452, arXiv:1704.08238, prove $\mathbb E[\#\text{local maxima of }V]=\Theta(N/\log N)$, and say the theorem "addresses a question of Nazarov, Sodin, and Volberg [Question 12.6]". This counts vertices; it does not describe which skeletons occur.
  - The verdict agrees with `C1_random_zeros.md` (P037-Q7 and P037-Q6, both STILL OPEN). The index status PARTIAL is dropped: no characterization exists, and the counting result concerns the very model asked about, not an "analogous model".
- Most recent confirmation of openness:
  - No paper characterizes the realizable skeletons; Holden–Peres–Zhai (2021) is the latest work on the question.
  - For the planar version, Nazarov–Sodin, ICM 2010 §2.2.3: "We do not know whether there are any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely."
- Best known results now: $N/(C\log N)\le\mathbb E[\#\max]\le CN/\log N$ (Holden–Peres–Zhai). By Euler's formula on the sphere, generically $\#\text{saddles}=N+\#\max-2$ (C1).
- Searches done (2026-12-06):
  - OpenAlex citing works of NSV: 71 (C1).
  - OpenAlex `cites:W4309583150` (Abreu 2022): 11.
  - arXiv abstract page of 1704.08238 (v2).
  - NSV §12.4 wording checked in `papers/P037.md`.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium for small $N$, low for a full characterization; key difficulty=a realizability theorem needs local surgery of gradient flows of $\log|p|$ minus the spherical weight, with $p$ a polynomial;
  suggested angle=enumerate the skeletons numerically for $N\le6$, formulate the candidate characterization, and prove realizability by structurally stable perturbations of degenerate configurations.
- Our progress (verified, from `problems.yaml`): N069 — partial; see [sheet](problems/N069-skeletons-realized-for-n-uniform-points-on-the-s/problem.pdf), `targets/skeleton-sphere-general/AUDIT.md`.

### ATT-ntv-analytic-vs-antianalytic-carleson / P013-Q3: Analytic vs. anti-analytic operator Carleson embeddings
- Statement: Let $\phi:\mathbb D\to B(H)$ be analytic, with $\dim H=\infty$. Do the analytic and anti-analytic Carleson embedding conditions on $\phi$ (the two operator BMOA classes) coincide?
- Status: SOLVED (negative)
- Evidence: Rydhe, "Vectorial Hankel operators, Carleson embeddings, and notions of BMOA", GAFA 27 (2017), DOI 10.1007/s00039-017-0400-4, arXiv:1604.05505. He constructs $\phi$ that satisfies the analytic condition but not the anti-analytic one: "whether or not the two conditions define the same class of functions was posed as an open question by Nazarov, Treil, and Volberg … We answer this question in the negative". The hypotheses match (operator-valued symbols, infinite-dimensional $H$).
- Most recent confirmation of openness: not applicable.
- Best known results now: strict inclusion of the classes.
- Searches done (2026-12-06): arXiv abstract page of 1604.05505 (v4; GAFA DOI confirmed).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### ATT-ntv-two-weight-hilbert-t1 / P069-Q2: Two-weight T1 theorem for the Hilbert transform
- Statement: For locally finite positive Borel measures $\sigma,\omega$ on $\mathbb R$, is $H(\cdot\,\sigma):L^2(\sigma)\to L^2(\omega)$ bounded iff the Poisson-$A_2$ condition and the two interval testing conditions hold?
- Status: SOLVED (yes)
- Evidence:
  - Lacey–Sawyer–Shen–Uriarte-Tuero and Lacey, Duke Math. J. 163 (2014), proved it under the no-common-point-masses assumption.
  - Hytönen, "The two-weight inequality for the Hilbert transform with general measures", Proc. Lond. Math. Soc. (3) 117 (2018) 483–526, DOI 10.1112/plms.12136, arXiv:1312.0843, removed that assumption.
  - Alexis–Luna-Garcia–Sawyer–Uriarte-Tuero, arXiv:2301.10046: the $p\ne2$ analogue fails.
  - The verdict agrees with `B_riesz.md` (P069-Q2).
- Most recent confirmation of openness: not applicable.
- Best known results now: as above.
- Searches done (2026-12-06): arXiv abstract page of 1312.0843 (journal reference confirmed); B's searches.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### P001-Q1: Reinhardt's problem (the smoothed octagon is the worst packer)
- Statement: Among centrally symmetric convex bodies K ⊂ R², the lattice packing density |K|/(4Δ(K)) is minimized exactly by the affine images of the smoothed octagon, with minimum δ_oct = (8 − 4√2 − ln 2)/(2√2 − 1) ≈ 0.902414.
- Status: SOLVED (preprint), since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (claimed solved: an AI-generated machine-checked Lean proof and two unrefereed 2026 human preprints; no refereed proof yet)
- Evidence:
  - A machine-checked Lean 4 proof in a public code repository ("lean4-smoothed-octagon"). It is AI-generated and was entered in a public registry of formal proofs on 2026-11-09. It was also posted as an AI-generated preprint (id 2611.01240) on a preprint server for AI-generated papers. I checked the main formal statement. It bounds the density of every packing of the plane by congruent copies of a centrally symmetric convex body. For such bodies this is equivalent to the lattice statement, since packing density equals lattice packing density (L. Fejes Tóth 1950, Rogers 1951).
  - Independent human proofs: F. Xue, arXiv:2611.21470 (Nov 2026, v2 Nov 22, about 430 pp.), and L. Schmutz, DOI 10.5281/zenodo.24268922 (2026).
  - T. C. Hales, note "Streamlining three recent proofs …" (Nov 25, 2026), compares and streamlines the three proofs.
  - Earlier work: Nazarov 1986 (local extremality, P001); Hales arXiv:1103.4518 and arXiv:1703.01352 (optimal-control reformulation); Hales–Vajjha arXiv:2405.04331.
  - Caveat: unrefereed, but formally verified and re-proved independently.
- Most recent confirmation of openness: n/a.
- Best known results now: min δ_L(K) = δ_oct ≈ 0.902414, attained only by affine images of the smoothed octagon.
- Searches done (2026-12-06):
  - arXiv API: abs:"smoothed octagon" (3 hits: 1103.4518, 1703.01352, 2405.04331); ti:Reinhardt AND abs:packing (4).
  - WebSearch: "Reinhardt conjecture smoothed octagon proof 2026" and variants (about 5 links each; they found the four 2026 items above).
  - MathOverflow "smoothed octagon" (6), "Reinhardt packing" (0); MSE "smoothed octagon" (9, irrelevant), "Reinhardt packing" (1, irrelevant).
  - Read the formal statement in the repository.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.
- 2026-12-22: **SOLVED (preprint).** T. C. Hales, "Streamlining three recent proofs of the Reinhardt conjecture", preprint 2611.01057v1, hexagonmath.org, 25 November 2026 (unrefereed; automated assistance disclosed by the author), Theorem 1: for every centrally symmetric convex body K ⊂ R² the packing density is ≥ (8 − 4√2 − ln 2)/(2√2 − 1), with equality exactly for the invertible affine images of the smoothed octagon; the proof bounds the lattice density |K|/(4Δ(K)). It combines ideas of three independent proofs of November 2026: T.-A. Vu-Le (formal proof, registered 9 November), L. Schmutz (DOI 10.5281/zenodo.24268922, 16 November), F. Xue (arXiv:2611.21470, 16 November, v2 22 November). Complete proof of Hales' text read line by line, independently, by two readers, no gap; finite computations repeated with other programs; quoted results that are only sketched in their sources proved in full (`catalog/recheck/deep_check_N101_A.md`, `catalog/recheck/deep_check_N101_B.md`; sheet N101). The three other proofs were not checked by this project. Nothing of the question remains open.

### P004-Q1 / P005-Q2: Zeros of exponential sums with bounded complex frequencies in discs of radius δl
- Statement: Is there an absolute δ > 0 such that for all n, l ∈ ℕ, all λ_1, …, λ_n ∈ ℂ with |λ_k| ≤ 1 and every nonzero p(z) = Σ_{k=1}^n c_k e^{iλ_k z}, every disc of radius δl contains at most l + n − 2 zeros of p (equivalently, up to the constant, at most (n−1) + r/δ zeros in any disc of radius r)? P005-Q2 is the same statement after rescaling to |λ̃_k| ≤ n − 1.
- Status: PARTIALLY SOLVED.
- Evidence:
  - The case l = 1 ("As far as I understand, this is unclear even for l = 1") was already settled by W. K. Hayman, "Differential inequalities and local valency", Pacific J. Math. 44 (1973) 117–137. His Theorem 7: an exponential polynomial of order n whose frequencies satisfy max|ω| = Δ "has at most n − 1 zeros in |z − z_0| < Δ^{−1} × max{0.025, 0.15n^{−1/2}}". So δ = 0.025 works for l = 1.
  - Large l: Tijdeman, Nederl. Akad. Wetensch. Proc. Ser. A 74 = Indag. Math. 33 (1971) 1–7, DOI 10.1016/S1385-7258(71)80003-3 (as quoted by Hayman): any disc of radius R contains at most 3(n−1) + 4RΔ zeros. With R = δl and Δ ≤ 1 this is ≤ l + n − 2 as soon as l ≥ (2n−1)/(1−4δ). So the problem holds for l ≥ Cn (my remark).
  - Spectra of bounded path length: A. Khovanskii and S. Yakovenko, "Generalized Rolle theorem in ℝⁿ and ℂ", J. Dynam. Control Systems 2 (1996) 103–123, DOI 10.1007/BF02259625, Theorem 2. In a bounded convex domain U, a quasipolynomial of degree d with spectrum Λ has at most d − 1 + (1/π)ℓ(Λ)·diam U zeros, where ℓ(Λ) is the length of the shortest polyline through Λ, and this is < d − 1 + 2(√#Λ + 1)·diam Λ·diam U. My remark on the consequences:
    - The problem holds with an absolute δ whenever ℓ(Λ) = O(1), e.g. real frequencies or frequencies on a curve of bounded length.
    - In general it holds with δ ≍ n^{−1/2}.
    - The method goes back to Voorhoeve's index, M. Voorhoeve, Math. Z. 151 (1976) 277–294, DOI 10.1007/BF01214940.
  - What remains open: 2 ≤ l < Cn when the frequencies are spread over the unit disc (ℓ(Λ) ≫ 1).
  - Re-check of 2026-12-20 (`catalog/recheck/F.md`): Tijdeman's Theorem 1, (2.2) (restated by M. Waldschmidt, Sém. Théorie des Nombres de Bordeaux 1970–71, exposé 4, Numdam STNB_1971____A4_0) gives, for all real s > 1 and t > 0, at most (1/log s){(n−1)log((st+s+t)/t) + (st+s+2t)RΔ + 1/s} zeros in a disc of radius R; with s = t large this is (1+ε)(n−1) + C(ε)RΔ, so the problem has a positive answer for l ≥ εn (the project's Theorem D is therefore Tijdeman's). Van der Poorten, Enseign. Math. 23 (1977), p. 28 (DOI 10.5169/seals-48918), reports Voorhoeve's δ = 1/8 for l = 1 and n ≥ 4. The open range is 2 ≤ l < εn.
- Most recent confirmation of openness: No paper restating Problem 1 was found. The Khovanskii–Yakovenko bound (1996, with the √n loss) is the latest general zero count found. None of its 36 OpenAlex citing works addresses this question. All titles were scanned, and "Rolle models in the real and complex world" (2024) and "Sharp zero estimates for trajectories of polynomial vector fields" (2026) were checked on arXiv.
- Best known results now: any disc of radius r contains at most this many zeros:
  - min{3(n−1) + 4r (Tijdeman), (n−1) + (2r/π)ℓ(Λ) (Khovanskii–Yakovenko)}, where the Khovanskii–Yakovenko term is < (n−1) + 8(√n + 1)r for |λ_k| ≤ 1;
  - n − 1 for r ≤ 0.025 (Hayman);
  - 4(n−1) + 7r (P005, Lemma 4.2).
- Searches done (all 2026-12-06):
  - arXiv:
    - abs:"exponential polynomial" AND abs:zeros AND abs:disc (2)
    - abs:"valent" AND abs:"exponential polynomials" (0)
    - abs:quasipolynomial AND abs:zeros AND abs:complex (9)
    - abs:"exponential sums" AND abs:"zeros" AND abs:"disk" (5)
    - ti:"Value distribution of exponential polynomials" (1)
    - ti:"Rolle models" (5)
    - ti:"Sharp zero estimates for trajectories" (1)
  - OpenAlex:
    - cites:W2032587018 (Khovanskii–Yakovenko 1996; 36)
    - search "On the oscillation of exponential polynomials Voorhoeve" (33)
    - search "Generalized Rolle theorem in R^n and C" (3918, noise after the first page)
    - fulltext.search "Chebyshev excess" (0)
  - zbMATH: au:Voorhoeve (35).
  - WebSearch:
    - "Voorhoeve "On the oscillation of exponential polynomials" Math. Z. 151 1976 number of zeros disc bound" (5)
    - "Khovanskii Yakovenko complex Rolle theorem quasipolynomial number of zeros convex domain perimeter frequencies path length bound" (5)
    - three queries on "exponential polynomial with |λ| ≤ 1 has at most n−1 zeros in a disc" (paraphrased, 5 each)
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=the coefficient 1 in front of n−1 must survive when the frequencies fill the disc (Khovanskii–Yakovenko lose ℓ(Λ) ≍ √n, Tijdeman loses a factor 3 in front of n−1);
  suggested angle=first test numerically whether frequencies on a √n × √n grid can force (n−1) + K zeros in a disc of radius O(1) with K unbounded (this would disprove the conjecture); otherwise combine Hayman's local-valency method (l = 1) with a covering argument over scales.
- 2026-12-22 (06:39 PT): literature status unchanged: PARTIALLY SOLVED. **Solved by this project** (sheet N125; hostile audit and blind reconstruction VALID, `targets/exponential-sum-zeros-2/AUDIT.md`): a sum of n exponentials with frequencies in a disc of radius Δ has at most (n−1) + CΔr zeros, counted with multiplicity, in every disc of radius r, C absolute (C = 3500 is admissible). So Problem 1 holds for all n, l with one absolute δ > 0; the form P005-Q2 (|z−z_j| ≥ γ(j−(n−1))/(n−1)) too; and the Chebyshev excess of Khovanskii and Yakovenko (1996, §3.4) stays bounded for bounded sets of frequencies and points. Open, and stronger than the problem: at most n−1 zeros in discs of radius εn (hypothesis (H), stable non-vanishing of the HCIZ integral). Corrections to the block above: the constant in Khovanskii–Yakovenko, Theorem 2, (1.10c), is (2/π)(√#Λ + 1), not 2(√#Λ + 1); Voorhoeve's δ = 1/8 is on p. 28, not p. 29, of van der Poorten's survey. Added: Voorhoeve (Math. Z. 151 (1976)): at most 2(n−1) + (4/π)r zeros.
- Our progress (verified, from `problems.yaml`): N125 — answered; see [sheet](problems/N125-zeros-of-exponential-sums-with-bounded-complex-f/problem.pdf), `targets/exponential-sum-zeros-2/AUDIT.md`.

### P004-Q2: Level sets of Cauchy integrals of measures: projections and capacity
- Statement: Let Q_y = {z : |C_μ(z)| > y}. (a) Is m_1(P_ϰ(Q_y)) ≤ A‖μ‖/y for every finite complex measure μ on ℂ, every y > 0 and every line ϰ (P_ϰ = orthogonal projection onto ϰ)? (b) Can the capacity of Q_y be estimated in terms of ‖μ‖/y?
- Status: SOLVED. (a) is negative. (b) is positive for analytic capacity and negative for logarithmic capacity.
- Evidence:
  - (a), negative, already before the question was asked: J. M. Marstrand, "The distribution of the logarithmic derivative of a polynomial", J. London Math. Soc. 38 (1963) 495–500. He constructed polynomials Q_N of degree N (so C_μ = Q_N′/Q_N with N unit masses and ‖μ‖ = N) for which the projection of {|Q_N′/Q_N| > P} onto the real axis has measure > cP^{−1}N(log N)^{1/2}(log log N)^{−1/2} (as quoted in Anderson–Eiderman, eq. (1.3)).
  - Sharp order: J. M. Anderson and V. Ya. Eiderman, "Cauchy transforms of point masses: the logarithmic derivative of polynomials", Ann. of Math. 163 (2006) 1057–1076, DOI 10.4007/annals.2006.163.1057.
    - Theorem 2.1: the 1-dimensional Hausdorff content of {|Σ_{k≤N} 1/(z − z_k)| > P} is < cP^{−1}N(log N)^{1/2}.
    - Theorem 2.2: for every N and P there are points (corners of the squares of a four-corner Cantor set) where the content is > cP^{−1}N(log N)^{1/2}. Moreover "there is a straight line L such that |Π| > cNP^{−1}(log N)^{1/2}, where Π is the projection".
    - So no absolute A exists in (a). For measures with N atoms the optimal factor is ≍ (log N)^{1/2}.
    - The section estimate 2eN/P goes back to Macintyre–Fuchs, J. London Math. Soc. 15 (1940) 162–168.
  - (b), analytic capacity:
    - X. Tolsa, "On the analytic capacity γ+", Indiana Univ. Math. J. 51 (2002) 317–344, Proposition 2.1 (p. 321), proves the weak-type bound γ+({C_*ν > λ}) ≤ C‖ν‖/λ for the maximal Cauchy transform of a finite positive measure. For complex measures: M. Melnikov, X. Tolsa, "Estimate of the Cauchy integral over Ahlfors regular curves", Oper. Theory Adv. Appl. 158 (2005) 159–176, inequality (13).
    - X. Tolsa, "Painlevé's problem and the semiadditivity of analytic capacity", Acta Math. 190 (2003) 105–149, proves γ ≈ γ+.
    - Since |C_μ| ≤ C_*μ wherever C_μ is defined, γ(Q_y) ≤ C‖μ‖/y (my remark).
    - Cartan-type estimates for other kernels: V. Ya. Eiderman, Sb. Math. 198:8 (2007) 1175–1220.
  - (b), logarithmic capacity: no estimate in terms of ‖μ‖/y alone exists (my remark). Take μ = (1/N)Σ δ_{ω_k} over the N-th roots of unity. Then C_μ(z) = z^{N−1}/(z^N − 1), and for small c > 0, Q_y contains the lemniscate {|z^N − 1| < c/y}. Its logarithmic capacity is (c/y)^{1/N}, which tends to 1 as N → ∞ with ‖μ‖ = 1 and y fixed.
- Most recent confirmation of openness: not applicable (solved). OpenAlex lists 1 citing work of P004, unrelated to Problem 2.
- Best known results now:
  - For measures with N atoms, the projections and the Hausdorff content of Q_y are ≍ (‖μ‖/y)(log N)^{1/2} in the worst case (Anderson–Eiderman 2006, upper and lower bounds).
  - Analytic capacity: γ(Q_y) ≤ C‖μ‖/y.
- Searches done (all 2026-12-06):
  - OpenAlex cites:W1992191271 (P004; 1).
  - WebSearch "Cauchy transform level set projection length logarithmic derivative polynomial" (5, paraphrased).
  - WebSearch "analytic capacity of the set where the Cauchy integral is large weak type" (5, paraphrased).
  - Full text of Anderson–Eiderman 2006 read.
- Attack assessment: precision=semi ((a) precise, (b) vague); tractability in a 2-day intense effort=not applicable (solved); key difficulty=none left for the stated questions; the remaining vague issue is which capacity belongs in a complex Turán lemma;
  suggested angle=none.

### P004-Q3: Kislyakov-type conjecture: Λ(p)-sets versus uniform log-integrability
- Statement: For 2 < p < ∞ and ε > 0, the conjecture has two parts:
  - (i) every Λ(p)-set Λ ⊂ ℤ satisfies sup{∫_𝕋 log^{(p−2−ε)/2}(1 + 1/|f|) dμ : ‖f‖_2 = 1, spec f ⊂ Λ} < ∞;
  - (ii) uniform log^{(p−2)/2}-integrability implies the Λ(p−ε) property.
  The weakest open form singled out by the author is any implication at all between "Λ(p)" and "uniform log^q-integrability".
- Status: STILL OPEN.
- Evidence:
  - Only special classes are known. Nazarov's unpublished 1995 preprint, "Summability of large powers of logarithm of classic lacunary series and its simplest consequences" (on the author's preprint page), Theorem 2:
    - if R(Λ) < ∞ and the difference set DΛ is a Λ(p)-set, then C(E) ≤ exp{B/μ(E)^{4/p+ε}}, hence f has uniform log^{p/4−ε}-integrability;
    - the author adds that the power −4/p−ε "cannot be replaced by −1/(2p−1)+ε".
  - A refereed proof of that theorem is Theorem 4.3 and Appendix A (arXiv v3 numbering) of A. Sartori, "Asymptotic nodal length and log-integrability of toral eigenfunctions", Comm. Math. Phys. (2023), arXiv:2101.06985, DOI 10.1007/s00220-023-04752-3. The hypothesis is on DΛ, not on Λ, and the exponent p/4 is far from (p−2)/2.
  - Mikheev's theorem (1975) gives only finiteness of C(E, Λ) for each E when Λ is a Λ(p)-set (p > 2), with no uniformity.
- Most recent confirmation of openness: No paper restating the conjecture was found. Sartori 2023 (Theorem 4.3) still needs the difference-set hypothesis, which indicates that no implication from the Λ(p) property alone was available.
- Best known results now:
  - R(Λ) < ∞ and DΛ ∈ Λ(p) imply uniform log^{p/4−ε}-integrability.
  - Zygmund spectra, a special Λ(4) class: log^{1/2−ε} (P005).
  - General Λ(p)-sets: qualitative results only.
- Searches done (all 2026-12-06):
  - WebSearch "Kislyakov conjecture Lambda(p) sets log-integrability uniqueness sets of positive measure" (5, paraphrased).
  - WebSearch "Lambda(p) set logarithm integrable union of two lacunary sequences" (5).
  - OpenAlex fulltext.search "S_p-system" (1, irrelevant); fulltext.search "Mikheev's theorem" (1, irrelevant).
  - arXiv abs:"Lambda(p)" AND abs:"positive measure" (0); abs:"log-integrability" (21; Sartori is the relevant hit).
- Attack assessment: precision=semi (several variants); tractability in a 2-day intense effort=low; key difficulty=no known mechanism turns an L^p–L² inequality into uniform lower bounds for |f| on arbitrary sets of positive measure;
  suggested angle=look for a counterexample to (ii) among random sets where a Turán-type argument gives uniform log-integrability but the Λ(p) constant blows up.
- 2026-12-22 (07:22 PT): **this project: the conjecture is false as printed for every p > 4, while part (i) is open for every pair of exponents** (sheet N127; `targets/lambda-p-direction-two/AUDIT.md`; hostile audit and blind reconstruction VALID). Part (ii) fails: one Λ(4)-set has uniform log^s-integrability for every s > 0 and is not a Λ(q)-set for any q > 4, so uniform log^{(p−2)/2}-integrability does not imply Λ(p−ε) if ε < p − 4. Still open: part (i), that is, Λ(p) ⇒ uniform log^{(q−2)/2}-integrability for 2 < q < p; and uniform log^{(p−2)/2}-integrability ⇒ Λ(q) for 2 < q ≤ 4, q < p. The literature status is unchanged (STILL OPEN).
- Our progress (verified, from `problems.yaml`): N127 — conjecture disproved as printed for p > 4 (one of its two implications); the other implication is open; see [sheet](problems/N127-kislyakov-type-conjecture-p-sets-versus-uniform/problem.pdf), `targets/lambda-p-direction-two/AUDIT.md`.

### P004-Q4: Havin's question: log-integrability for Zygmund-lacunary spectra
- Statement: If R(Λ) = sup_{r≠0} #{(λ, λ′) ∈ Λ² : λ − λ′ = r} < ∞ and f ∈ L²(𝕋) ∖ {0} has spec f ⊂ Λ, is log|f| ∈ L¹(𝕋)?
- Status: PARTIALLY SOLVED.
- Evidence:
  - Hadamard-lacunary spectra: Nazarov's 1995 preprint (see P004-Q3) proves C(E) ≤ exp{B log^{10}(2/μ(E))} for "classic lacunary series" and deduces that every power of log(1 + 1/|f|) is integrable.
    - Verbatim: "it was conjectured that any (arbitrarily large) power of log|f| is integrable … The following modification of theorem 1 allows to prove this conjecture".
    - Also: "The power 10 isn't, of course, the best possible one, but it cannot be replaced by any number less than 2 even for arcs E".
  - Spectra with R(Λ) < ∞ and DΛ ∈ Λ(p), p > 4: uniform log^{p/4−ε}-integrability (same preprint, Theorem 2; reproved in Sartori, CMP 2023, Theorem 4.3). Since p/4 > 1, log|f| ∈ L¹, so Havin's question has a positive answer for this class.
  - General Zygmund spectra: only log^{1/2−ε} is known (P005, Corollary IV).
- Most recent confirmation of openness: Sartori, arXiv:2101.06985 (CMP 2023), proves log-integrability only under the extra hypothesis on DΛ (Theorem 4.3). No paper proving log|f| ∈ L¹ for all Zygmund spectra was found.
- Best known results now:
  - For general R(Λ) < ∞, ∫ log^{1/2−ε}(1 + 1/|f|) < ∞, via C(E) ≤ exp{B/μ(E)^{2+ε}}. Log-integrability would need C(E) ≤ exp{B/μ(E)^β} with β < 1.
  - Mandelbrojt-type examples show that C(E) cannot be better than exp{B/μ(E)^{1−ε}} on arcs, which does not rule log-integrability out.
- Searches done (all 2026-12-06):
  - arXiv abs:"log-integrability" (21); abs:lacunary AND abs:Zygmund AND abs:uniqueness (0).
  - OpenAlex fulltext.search "Zygmund lacunary" (19); fulltext.search "Havin's question" (2, unrelated); search on the title of P005 (14012, noise; first page scanned).
  - WebSearch "Havin question logarithm integrable lacunary Fourier series Zygmund condition Nazarov" (5, paraphrased).
  - The author's preprint page (web-archive snapshot) and the source of the 1995 preprint were read.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the known method gives exponent β = 2+ε in C(E) ≤ exp(B/μ(E)^β), while log-integrability needs β < 1;
  suggested angle=exploit Zygmund's condition through |f|² − ‖f‖²₂ (spectrum in DΛ with bounded multiplicity), as in the preprint, aiming first at β < 2 (P005-Q4).
- 2026-12-22: status unchanged. For Hadamard gaps the power 10 in C(E) ≤ exp{B log^{10}(2/μ(E))} can be replaced by 2, for every measurable E and with a constant that depends only on the ratio of the gaps; for the spectrum {2^k} the power 2 is optimal, even for arcs (this project: `targets/hadamard-log-power/AUDIT.md`; `paper/rademacher-fourier-exponent-two`, version 2.0, Theorem 3; sheet N080). Hence ∫|log|f||^p ≤ (Cp)^{2p} for ‖f‖_2 = 1 and p ≥ 1.
- Our progress (verified, from `problems.yaml`): N128 — answered (disproved); see [sheet](problems/N128-havin-s-question-log-integrability-for-zygmund-l/problem.pdf), `targets/havin-log-integrability/AUDIT.md`.

### P004-Q5: Sharp constant in Turán's lemma
- Statement: Determine the optimal absolute constant A (at least lim sup_{n→∞} of the optimal A_n) in sup_I|p| ≤ (A|I|/|J|)^{n−1} sup_J|p| for p(t) = Σ_{k=1}^n c_k e^{iλ_k t}, λ_k ∈ ℝ, and intervals J ⊂ I (and for measurable E ⊂ I in place of J). Is A = 4, the Remez–Chebyshev value for algebraic polynomials, enough?
- Status: STILL OPEN.
- Evidence:
  - Upper bounds:
    - Turán's interval constant is 4e.
    - The first inequality in P005, eq. (1.2), is |S_0| ≤ n{2e(m+n−1)/n}^{n−1} max_{m<k≤m+n}|S_k|. Applied with step |J|/n it gives sup_I|p| ≤ n{2e(|I|/|J| + 1)}^{n−1} sup_J|p| (my remark), i.e. A ≤ 2e(1 + o(1)) when n → ∞ and |I|/|J| → ∞.
    - Measurable sets: 316 (P005, Theorem 1.5). Integer frequencies on 𝕋: 16e/π (P005, Theorem 1.4; P017).
  - Lower bound: exponential sums with frequencies kε (ε → 0) converge to algebraic polynomials of degree n − 1, and T_{n−1}(2|I|/|J| − 1) ≈ ½(4|I|/|J|)^{n−1}, so A ≥ 4.
  - O. Friedland, "A Disk-Growth Remez Principle and a Modular Proof of the Measurable Turán–Nazarov Inequality", arXiv:2606.24823 (2026), reproves the measurable inequality with the sharp exponent m − 1. He states: "No sharpness is claimed for the absolute constant in the algebraic base."
- Most recent confirmation of openness: Friedland, arXiv:2606.24823 (2026), quoted above.
- Best known results now:
  - Intervals: 4 ≤ A_∞ ≤ 2e asymptotically, and A ≤ 4e for all n.
  - Measurable E: A ≤ 316.
  - 𝕋 with integer frequencies: 16e/π.
- Searches done (all 2026-12-06):
  - arXiv:
    - abs:"Turan" AND abs:"lemma" AND abs:"exponential" (1)
    - abs:"Turan-Nazarov" (1)
    - abs:"Turan lemma" (0)
    - abs:"Turan's lemma" (0)
    - all:"Turan" AND all:"exponential sums" AND all:"sharp" (1)
    - abs:Turan AND abs:lemma AND abs:polynomials (2)
  - OpenAlex:
    - fulltext.search "Turan's lemma" (96)
    - title_and_abstract.search "Turan lemma sharp constant" (9)
    - title.search "Turan lemma complete version" (1)
    - cites:W2115704532 (P017; 20)
  - WebSearch "sharp constant Turan lemma exponential sums 4e" (5, paraphrased); "Turan-Nazarov inequality optimal constant" (5, paraphrased).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium for the asymptotic interval constant (low for measurable sets); key difficulty=the power-sum method falls short of the Chebyshev extremal (2e against 4), and complex exponentials lack the Chebyshev-system structure behind Remez's proof;
  suggested angle=numerically maximise sup_I|p|/sup_J|p| over frequencies and coefficients for small n to see whether exponential sums can beat T_{n−1}; if they cannot, try a proof via Langer's lemma (real zero counts) and interpolation at the zeros.
- **Update 2026-12-22 (01:41 PT):** for ratios r = |I|/|J| ≤ 2 the best exponent found in print is that of L. Lorch and D. Russell (Varna 1987; Sofia 1988, 297–304), Corollary 2.1: sup_I|p| ≤ Cn·e^(3.3n√(r−1))·sup_J|p|. Halász (1983), Theorem 1, has 30n²·e^(6n√(r−1)). This says nothing about A_∞. Status unchanged: STILL OPEN.
- Our progress (verified, from `problems.yaml`): N129 — partial; see [sheet](problems/N129-sharp-constant-in-tur-n-s-lemma/problem.pdf), `targets/turan-constant/AUDIT.md`.

### P004-Q6 / P005-Q6: One-sided uncertainty principle for decay in distribution
- Statement: Suppose f and f̂ are both small only on ℝ_−, in the sense of decreasing majorants in distribution there: e.g. decay like e^{−Bx^p} and e^{−B′x^{p′}} with B^{1/p}B′^{1/p′} large, or tails Φ, Ψ with liminf_{a,b→∞} e^{Cab}(∫_a^∞Φ² + ∫_b^∞Ψ²) = 0. Must f ≡ 0?
- Status: STILL OPEN.
- Evidence:
  - Pointwise one-sided Morgan-type theorems are known: Morgan (1934); A. Bonami and B. Demange, "A survey on uncertainty principles related to quadratic forms", Collect. Math. 2006 (extra volume) 1–36; B. Demange, "Uncertainty principles associated to non-degenerate quadratic forms", Mém. Soc. Math. Fr. 119 (2009).
  - Demange still writes "we do not know examples of solutions for ab = sin(π/p)" (the critical case of the pointwise one-sided theorem).
  - In the distributional setting only the qualitative statement of P005 §2.5 is known: μ(supp f ∩ ℝ_−) < ∞ and μ(spec f ∩ ℝ_−) < ∞ imply f ≡ 0. No quantitative one-sided result for decay in distribution was found.
- Most recent confirmation of openness: No paper stating the problem was found. The recent Morgan-type papers found are pointwise, discrete or dynamical versions, not decay in distribution: arXiv:2611.17073, arXiv:2605.03679 and arXiv:2601.16279 (2026), and arXiv:2502.02255 (2025).
- Best known results now:
  - Pointwise: one-sided Morgan theorems with the constant b_2(p), away from the critical case.
  - In distribution: only the finite-measure one-sided Amrein–Berthier theorem (P005 §2.5).
- Searches done (all 2026-12-06):
  - arXiv abs:"one-sided" AND abs:"uncertainty principle" (3); abs:"decreasing rearrangement" AND abs:"Fourier" (7); abs:"Morgan" AND abs:"uncertainty principle" (8).
  - WebSearch "one-sided Morgan theorem uncertainty principle decay in distribution rearrangement" (5, paraphrased).
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=smallness in distribution on a half-line gives no analyticity in a half-plane, so Phragmén–Lindelöf arguments do not apply;
  suggested angle=first try the order-level statement (1/p + 1/q < 1) by combining the one-sided Amrein–Berthier argument (P005 §2.5) with the semi-one-sided Theorem 2.4.
- **Update 2026-12-22 (04:22 PT), progress of this project:** in the form with e^{Cab}, if one of the two conditions is replaced by a condition on the L² tail (of f over (−∞,−a), or of f̂ over (−∞,−b)), the statement holds for every C > 4π² and fails for every C < 4π²; with both conditions in distribution every admissible C is at least 4π² (verified; new as far as we can tell; `targets/distributional-uncertainty-2/AUDIT.md`, sheet N130). Literature: B. Malman, "Spectral clumping for functions and distributions decreasing rapidly on a half-line" (arXiv:2310.20188; accepted by Amer. J. Math., 2026) has one-sided decay of f only and all scales. Further searches (7 web searches, arXiv listings for the uncertainty principle with half-line, one-sided, finite measure, annihilating pairs, logarithmic integral) found nothing on L² tails over two half-lines. Status unchanged: STILL OPEN.
- Our progress (verified, from `problems.yaml`): N130 — partial; see [sheet](problems/N130-one-sided-uncertainty-principle-for-decay-in-dis/problem.pdf), `targets/distributional-uncertainty-2/AUDIT.md`.

### P005-Q1: Sharp exponent in the Amrein–Berthier–Nazarov inequality (π/2 conjecture)
- Statement: Is C(E, Σ) ≤ A_δ e^{(π/2+δ)|E||Σ|} for all E, Σ ⊂ ℝ of finite measure? Here C(E, Σ) is the best constant in ‖f‖²_2 ≤ C(∫_{ℝ∖E}|f|² + ∫_{ℝ∖Σ}|f̂|²) and f̂(λ) = ∫ f(x)e^{−2πiλx}dx.
- Status: STILL OPEN in the corrected form (is the exponent π — the value for intervals — the worst case?). The literal π/2 conjecture is refuted by combining classical prolate-spheroidal asymptotics (Fuchs 1964, Slepian 1965) with the two-projection formula; this refutation is our own observation (not found in the literature) and is project progress in targets/abn-constant (verified; paper final: paper/abn-constant).
- Evidence:
  - For two orthogonal projections P_E and P_Σ, the best constant is C = 1/(1 − ‖P_ΣP_E‖) = 1/(1 − √λ_0), where λ_0 is the top eigenvalue of the time–frequency limiting operator (standard two-projection fact).
  - For E = [−a, a] and Σ = [−b, b], λ_0 = λ_0(c) with c = 2πab = (π/2)|E||Σ|, and 1 − λ_0(c) ~ 4√π c^{1/2}e^{−2c}. Sources: W. H. J. Fuchs, J. Math. Anal. Appl. 9 (1964) 317–330, DOI 10.1016/0022-247X(64)90017-4; D. Slepian, J. Math. and Phys. 44 (1965) 99–140, DOI 10.1002/sapm196544199; non-asymptotic bounds in A. Bonami, P. Jaming and A. Karoui, J. Math. Phys. 62 (2021) 033511, DOI 10.1063/1.5140496.
  - Hence C(E, Σ) ~ e^{π|E||Σ|}/(π√(2|E||Σ|)): the exponent constant for intervals is π, not π/2. The Gaussian argument in P005 only gives the lower bound π/2.
  - My check (mpmath, Gauss–Legendre discretisation of the sinc kernel) for a = b = 1.5 (|E||Σ| = 9):
    - 1 − λ_0 = 1.356·10^{−11}, against the asymptotic value 1.401·10^{−11};
    - log C/(|E||Σ|) = 2.857, compared with π/2 = 1.571.
  - Upper bound: P005 Theorem 2.2 states the exponent 66. Its proof gives w = inf_{0<α<1}(2/α)log(16e/(π(1−α))) ≈ 10.59, attained at α ≈ 0.81 (my evaluation).
- Most recent confirmation of openness (corrected version): Recent papers still quote Nazarov's inequality only in the form Ce^{C′|S||Σ|} with unspecified constants:
  - W. Gan and Y. Yang, "Uncertainty principle on 𝕋^m × ℝ^n", arXiv:2611.11361 (2026): "how to control the size of the constant governing the inequality is more important" (§1 of v1, 8 Nov 2026; v2 of 7 Dec 2026 drops the sentence and says "Nazarov in one dimension and Jaming in higher dimensions gave quantitative estimates in terms of the size or geometry of the sets"; re-check of 2026-12-20, `catalog/recheck/F.md`);
  - P. Jaming, "Nazarov's uncertainty principles in higher dimension", J. Approx. Theory 149 (2007) 30–41, arXiv:math/0612367.
  - No sharp exponent for general sets was found anywhere.
- Best known results now:
  - Intervals: C ~ e^{π|E||Σ|}/(π√(2|E||Σ|)).
  - General sets: C ≤ Ae^{w|E||Σ|} with w ≈ 10.59 from the proof of P005 Theorem 2.2 (66 as stated).
- Searches done (all 2026-12-06):
  - arXiv:
    - abs:"annihilating pair" (22)
    - abs:"Amrein-Berthier" (10)
    - abs:Nazarov AND abs:"uncertainty principle" (12)
    - abs:"prolate" AND abs:"annihilating" (8)
    - abs:"strong annihilating" (12)
    - ti:"Nazarov" AND ti:"uncertainty principles" (1)
  - OpenAlex fulltext.search "Nazarov's inequality" (200); fulltext.search "Nazarov's theorem" (34); record lookups for Fuchs 1964, Slepian 1965 and Bonami–Jaming–Karoui 2021 (1 each).
  - WebSearch "sharp constant Nazarov uncertainty principle annihilating pair exponent optimal" (5, paraphrased).
- Attack assessment: precision=precise (after the correction π/2 → π); tractability in a 2-day intense effort=low; key difficulty=no rearrangement inequality is known showing that intervals maximise ‖P_ΣP_E‖ among sets of given measures;
  suggested angle=test numerically whether unions of intervals can beat a single pair of intervals (the corrected conjecture could fail as well), then attack the case where E is an interval and Σ is arbitrary.
- 2026-12-22, 07:03 PT (project result, `targets/distributional-uncertainty-3/AUDIT.md`): status word unchanged, STILL OPEN in the corrected form (is the exponent π right for all sets of finite measure?); the printed value π/2 is false (classical asymptotics for two intervals, see above). If one set is an interval, the exponent is π (`targets/abn-constant/AUDIT.md`; exactly, in the unrefereed preprint arXiv:2607.19192 of Abreu and Speckbacher). New, verified (hostile audit and blind reconstruction VALID; new as far as we can tell): if Σ is contained in at most q intervals of length ≤ b with mutual distances ≥ K(q,η)b, then C(E,Σ) ≤ C(q,η)e^{(π+η)b|E|} for every E of finite measure; if Σ is contained in at most q intervals of length ≤ b at arbitrary positions, E can be replaced by a union of at most Q₀(q,η,κ) intervals of total length ≤ |E|/(1−κ) at the cost of a factor Ce^{ηb|E|}. Open: two general sets (π ≤ κ* < 10.6), already Σ = two intervals at a distance comparable to their lengths. Credits added to the sheet: O. Kovrijkine, Proc. Amer. Math. Soc. 129 (2001), 3037–3047, Theorem 2; Donoho–Stark 1989, Theorem 10; M. Saucedo, S. Tikhonov, arXiv:2603.21950 (2026).
- Our progress (verified, from `problems.yaml`): N131 — partial; see [sheet](problems/N131-sharp-exponent-in-the-amrein-berthier-nazarov-in/problem.pdf), `targets/distributional-uncertainty-3/AUDIT.md`.

### P005-Q3: Quantitative Zygmund theorem for a union of two Zygmund spectra
- Statement: If Λ = Λ_1 ∪ Λ_2 with R(Λ_1), R(Λ_2) ≤ R, is there F_R : (0, 1] → (0, ∞) with ‖f‖²_{L²(𝕋)} ≤ F_R(μ(E))∫_E|f|² for all E ⊂ 𝕋 with μ(E) > 0 and all f with spec f ⊂ Λ?
- Status: STILL OPEN.
- Evidence:
  - Λ_1 ∪ Λ_2 is a Λ(4)-set, so Mikheev's theorem gives C(E, Λ) < ∞ for each E, with no uniformity in E or Λ.
  - The union need not satisfy R(Λ) < ∞ (for Λ_2 = Λ_1 + 1 the difference 1 occurs infinitely often; my remark). So P005 Theorem 3.6, the 1995 preprint and Sartori's Theorem 4.3, which all assume R(Λ) < ∞, do not apply.
  - No later work was found.
- Most recent confirmation of openness: none found. The latest related result (Sartori, CMP 2023, Theorem 4.3) again assumes R(Λ) < ∞.
- Best known results now: for a single Zygmund spectrum, C(E, Λ) ≤ exp{B(ε, R)/μ(E)^{2+ε}} (P005 Theorem 3.6). For the union, only qualitative finiteness.
- Searches done (all 2026-12-06):
  - WebSearch "Lambda(p) set logarithm integrable union of two lacunary sequences" (5).
  - OpenAlex fulltext.search "Zygmund lacunary" (19).
  - arXiv abs:lacunary AND abs:Zygmund AND abs:uniqueness (0); abs:"log-integrability" (21); abs:"Zygmund" AND abs:"lacunary" AND abs:"Fourier" (6). The only uncertainty-principle hit is Kovrijkine, arXiv:math/0212129: a Logvinenko–Sereda-type theorem on ℝ for spectra in lacunary unions of intervals and relatively dense sets, not arbitrary sets of positive measure.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (any F_R suffices); key difficulty=the cross differences Λ_1 − Λ_2 can have unbounded multiplicity, which breaks the |f|²-based argument;
  suggested angle=start with the shifted case Λ_2 = Λ_1 + r, i.e. f = u + e^{irt}v with u, v Zygmund-lacunary on the same spectrum (a ℂ²-valued Zygmund theorem), then split general cross differences by multiplicity.
- 2026-12-22, 06:20 PT (project result, `targets/zygmund-union-2/AUDIT.md`; the words "only qualitative finiteness" above are outdated): status word unchanged, STILL OPEN. For μ(E) > 1/2 the answer is yes: if Λ lies in a union of J sets Γ_j with R(Γ_j) ≤ R, then C(E, Λ) is bounded by a function of J, R and μ(E) for every E with μ(E) > 1 − 1/J (hostile audit and blind reconstruction VALID; new as far as we can tell for J ≥ 2; proof on the sheet N132). So the open part is exactly μ(E) ≤ 1/2. Earlier partial results of the project for all μ(E) > 0 (translates of one spectrum, anchored unions, unions of k arcs, equivalence of the two forms of the question): `targets/zygmund-union/AUDIT.md`. No work on unions of Zygmund spectra was found in the literature (searches of 2026-12-22).
- 2026-12-22, 09:04 PT (project result, `targets/union-two-spectra-2/AUDIT.md`): status word unchanged, STILL OPEN; the open part is still μ(E) ≤ 1/2. New for all E of positive measure (hostile audit and blind reconstruction VALID): (1) the method of bounded clusters does not reach all unions; for the pairs {r_u + r_v : uv an edge}, {r_v} from a graph without 4-cycles and fast growing r_v, both with R = 1, every partition into sets with R ≤ R′ and at most K cross representations of each difference has R′ + 2K ≥ average degree. (2) C(E, Λ) is bounded by a function of μ(E) if all elements of Λ have at most d nonzero digits, of size at most D, with respect to a sequence N_j that grows fast enough, for example log(N_{j+1}/N_j) ≥ κ_0 j^{d+κ}; no condition on R(Λ). So such pairs, with fast growth, are not counterexamples. The tool is a dimension-free small-ball estimate for trigonometric polynomials with at most d active variables in every monomial (new as far as we can tell with a power of ε; a logarithmic form follows from Carbery and Wright, 2001). Sheet N132, items (x)–(xii).
- Our progress (verified, from `problems.yaml`): N132 — partial; see [sheet](problems/N132-quantitative-zygmund-theorem-for-a-union-of-two/problem.pdf), `targets/zygmund-union-2/AUDIT.md`.

### P005-Q4: Optimal exponent β* in the quantitative Zygmund theorem
- Statement: Let β* = inf{β : C(E, Λ) ≤ exp(B(R(Λ), β)/μ(E)^β) for all Λ with R(Λ) < ∞ and all E}. It is known that 1 ≤ β* ≤ 2. Is β* = 1?
- Status: STILL OPEN.
- Evidence:
  - P005 gives β* ≤ 2 (Theorem 3.6) and β* ≥ 1 (a random Zygmund set combined with Mandelbrojt's theorem, §4.3).
  - The 1995 preprint improves the exponent only for subclasses:
    - 4/p + ε when DΛ ∈ Λ(p) (the author notes that −4/p−ε "cannot be replaced by −1/(2p−1)+ε");
    - log^{10}(2/μ(E)) instead of a power for Hadamard gaps.
  - No improvement of β* ≤ 2 for the whole Zygmund class was found.
- Most recent confirmation of openness: No paper states it. Sartori (CMP 2023, Theorem 4.3, proved in Appendix A) reproduces the bound exp(C/ρ(U)^{4/p′+ε}) under the hypothesis DΛ ∈ Λ(p′), again a result for a subclass.
- Best known results now:
  - 1 ≤ β* ≤ 2.
  - β ≤ 4/p + ε when R(Λ) < ∞ and DΛ ∈ Λ(p).
  - C(E) ≤ exp{B log^{10}(2/μ(E))} for Hadamard gaps.
- Searches done (all 2026-12-06): as for P004-Q4 (same literature): arXiv abs:"log-integrability" (21); abs:"Zygmund" AND abs:"lacunary" AND abs:"Fourier" (6, nothing on β*); OpenAlex fulltext.search "Zygmund lacunary" (19); WebSearch (5, paraphrased).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the upper bound comes from a two-step Turán-type argument whose loss seems intrinsic, while the lower bound uses only arcs;
  suggested angle=look for better lower-bound examples using non-arc sets E adapted to a random Zygmund spectrum (pushing β* above 1 may be easier than lowering 2).
- 2026-12-22: status unchanged (STILL OPEN in the literature; partial results of this project on the sheet N133). Reference added: O. Kovrizhkin, J. Math. Anal. Appl. 288 (2003), 606–633, Lemma 1, has the exponent 2 with a logarithm in place of ε. This project: log C(E,Λ) ≤ C·R(Λ)²/μ(E)² with an absolute constant, so the exponent 2 holds without loss, and 4/p in place of 4/p+ε when DΛ ∈ Λ(p) (sheet N133, "The power 2 without loss"; `targets/hadamard-log-power/second_check_proposition_B.md`). β* ∈ [1,2] is unchanged.
- 2026-12-22: status unchanged (STILL OPEN in the literature; partial results of this project on the sheet N133). Sharper for two classes, with an absolute constant C: log C(E,Λ) ≤ C·(R(Λ)/μ(E))·log(2K) for unions of at most K arcs, and log C(E,Λ) ≤ C·(R(Λ)/μ(E))·log(2N) for every measurable E if Λ lies in an interval of length N (sheet N133, "Unions of arcs and bounded spectra"; `targets/zygmund-special-classes/AUDIT.md`). If the factor log(2K) can be dropped for all K, then β* = 1.
- 2026-12-22: status unchanged. In the list of subclasses, log^{10}(2/μ(E)) for Hadamard gaps is now log^2(2/μ(E)), for every measurable E (this project: `targets/hadamard-log-power/AUDIT.md`; `paper/rademacher-fourier-exponent-two`, version 2.0, Theorem 3; sheet N080).
- 2026-12-22: status unchanged (STILL OPEN in the literature; partial results of this project on the sheet N133). A growth lemma: a finite union of arcs G in which every gap is longer than θ times the total length of the two arcs next to it (0 < θ ≤ 1/16) can be enlarged to measure (1+θ/2)·|G| at the cost of a factor exp(C·R(Λ)/|G|) in ∫|f|² (sheet N133, "Unions of arcs without thin gaps"; `targets/zygmund-exponent-3/AUDIT.md`). Also log C(E,Λ) ≤ C·(R/μ)·log(2R/μ), μ = μ(E), R = R(Λ), for arcs with small periodic holes at any number of levels (exact conditions on the sheet, "Small periodic holes at many levels, and holes in dense regions"). No bound for general E is improved; β* ∈ [1,2] is unchanged. Open: filling thin gaps at many scales with an exponent below 2.
- 2026-12-22 (12:36 PT): status unchanged (STILL OPEN in the literature; partial results of this project on the sheet N133). Multi-scale dust (an arc I from which, at L scales d_1 > … > d_L with integer ratios, at most one interval of relative size ≤ ρ_j is removed from every cell of length d_j, at arbitrary positions; μ = |E|, A = |I|/μ, R = R(Λ)): for any number of scales log C(E,Λ) ≤ C·(R/μ)·(1 + A·Σρ_j + A·Σd_{j+1}/d_j)·log(2AR/μ) for d_1 ≤ μ/4, ρ_j ≤ 1/64 and ratios ≥ 16A; and log C(E,Λ) ≤ C·(R/μ)·(1 + A·Σρ_j·log(2R/μ)) for ρ_j ≤ c₀/A (c₀ an absolute constant) and all ratios ≥ 2. Problem 8.4 of the paper `zygmund-exponent` (holes of relative size 1/(n+1) at L ≍ n scales, n ≍ R/μ, at independent random positions; is log C(E,Λ) = o(n²)?) is answered completely: yes, log C(E,Λ) ≤ C_K·n·log n for L ≤ K·n and R ≤ K·n·μ, with probability at least 1 − 2·9^K/(n+1)² (n ≥ 63), uniformly in the ratio of the scales and in Λ; this removes a possible obstacle to β* < 2, but does not prove β* < 2. (Sheet N133, "Multi-scale dust"; `targets/zygmund-exponent-4/AUDIT.md`.) No bound for general E is improved; β* ∈ [1,2] is unchanged. Open: general sets. Not covered by these bounds are, for example, dust that is sparse in I (A large) and holes of relative size larger than c₀/A together with ratios below 16A.
- Our progress (verified, from `problems.yaml`): N133 — partial; see [sheet](problems/N133-optimal-exponent-in-the-quantitative-zygmund-the/problem.pdf), `targets/zygmund-exponent/AUDIT.md`.

### P005-Q5: Semi-one-sided uniqueness without the logarithmic factor
- Statement: Is there an absolute C with the following property? If Φ majorizes |f| in distribution on ℝ, Ψ majorizes |f̂| in distribution on ℝ_−, and liminf_{a,b→∞} e^{Cab}(∫_a^∞Φ² + ∫_b^∞Ψ²) = 0, then f ≡ 0. (P005 Theorem 2.4 has e^{97ab log ab}.)
- Status: STILL OPEN.
- Evidence: No later work on uncertainty principles for decay in distribution with one-sided Fourier information was found. The pointwise one-sided theory (Bonami–Demange 2006, Demange 2009) does not cover majorants in distribution.
- Most recent confirmation of openness: No paper states it; no citing work found addresses P005 Theorem 2.4.
- Best known results now: e^{(1+ε)ab log ab} (P005 Theorem 2.4; 97 can be replaced by 1+ε). Two-sided analogue: e^{66ab} (P005 Corollary 2.3).
- Searches done (all 2026-12-06):
  - arXiv abs:"one-sided" AND abs:"uncertainty principle" (3); abs:"decreasing rearrangement" AND abs:"Fourier" (7); abs:"Morgan" AND abs:"uncertainty principle" (8, all pointwise, discrete or dynamical).
  - OpenAlex fulltext.search "Nazarov's theorem" (34).
  - WebSearch "semi one-sided uncertainty principle distribution majorant Fourier half-line" (5, paraphrased).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the log factor comes from the H²(𝔻) Turán-type Lemma 2.5 (|c_n| ≤ e^n(1 + log(1/G))^n G), which is sharp for general small sets;
  suggested angle=replace Lemma 2.5 by an estimate that uses the extra information that the small set is a half-line (harmonic measure of a slit domain) rather than an arbitrary set of measure G.
- 2026-12-21: status unchanged (STILL OPEN in the literature; partial results of this project on the sheet N134). The question had been reduced to a lemma on H²-functions with few coefficients below a position N that are small on a set F, |F| ≥ 1/2. The lemma is now proved for all such F when the distances k_1 < … < k_n of these coefficients from N satisfy gcd(k_{j+1},…,k_n) ∤ k_j for every j < n, in particular for the lacunary pattern N − 2^j (sheet N134, item (7); `targets/semi-one-sided-2/AUDIT.md`; hostile audit and blind reconstruction passed). No new case of the question follows. Related: G. Kozma, A. Olevskii, "Perturbing PLA", J. Anal. Math. 121 (2013) 279–298, arXiv:1202.5538, end of §4: Z₊ ∪ {−2^n} is a "Privalov spectrum"; how sparse must Q be for −Q ∪ Z₊ to be one? "This problem was considered by F. Nazarov in the early 90s in an unpublished work (private communication)." The remark above that Lemma 2.5 is sharp for general small sets is proved only for n = 1 (the logarithm cannot be dropped there).
- 2026-12-22: status unchanged (STILL OPEN in the literature). New partial result of this project (sheet N134, item (8); `targets/semi-one-sided-4/AUDIT.md`; hostile audit and blind reconstruction VALID): the lemma on H²-functions holds, for sets F of measure close to 1 and without dependence on n, whenever the distances k_1 < … < k_n are lacunary with a fixed ratio θ > 1 (for k_j = ⌊(3/2)^j⌋ when |F| > 4/5). Hence no logarithm is needed when the large values of f̂ on ℝ₋ lie, up to a small L² error, in a window [−Λ,0) and in any number of intervals of length ≤ c/a at lacunary distances from 0. Open: several low coefficients in each of many scales. Related literature added: Jöricke, J. Soviet Math. 27 (1984) 2481–2486 (functions with negative spectrum −Q, q_{j+1} a multiple of q_j, that vanish on a set of positive measure are 0); Douglas–Shapiro–Shields (1970); Anderson–Clunie (1984). The remark above that Lemma 2.5 is sharp for general small sets does not exclude bounds of this type.
- 2026-12-22: status unchanged (STILL OPEN in the literature; own result unchanged: partial). New verified reduction of this project (sheet N134, item (9); `targets/semi-one-sided-5/AUDIT.md`; hostile audit and blind reconstruction VALID): for a finite positive measure μ on the circle let δ_μ = exp(−2Σ_{q≥1}μ̂(q)z^q), and for a finite set K of positive integers let cost_μ(K) be the least norm of v ∈ H² with v(0) = 1 such that δ_μv has no Taylor coefficients on K. If cost_μ(K) ≤ c_0·exp(B|K| + Aμ(𝕋)) for all μ = l·χ_E dm with |E| = β and some A < (1−β)/β, the question has a positive answer. Conjecture: cost_μ(K) is at most the cost for K = {1,…,n}, n = |K|, and a point mass of the same mass; this would give every constant C > 48 log(4√2) ≈ 83.2. It is proved for K = {1,…,n} and K = {2}, and it settles no new case of the question. For one-element sets K the conjecture is a coefficient inequality for zero-free bounded functions, related to Krzyż's conjecture (for that conjecture see the recent preprint arXiv:2612.21364, not checked here).
- 2026-12-22 (11:50 PT): status unchanged (STILL OPEN in the literature; own result unchanged: partial). Two verified additions of this project (sheet N134; hostile audits and blind reconstructions VALID). (1) Item (10), `targets/semi-one-sided-6/AUDIT.md`: for sets F of measure close to 1 the lemma on H²-functions holds when the distances of the low coefficients from N lie in clusters of bounded width w at lacunary positions (ratio θ): |ĥ(N)| ≤ √2ρ^{ν−R(θ)(w+1)(1−ν)} for |F| ≥ ν, with no dependence on the number of clusters; each cluster of larger width costs a factor 2^{width}ρ^{−3(1−ν)}. (2) Item (9)(e), (f), `targets/semi-one-sided-5/AUDIT.md`, part A2: for point masses the conjecture on cost_μ(K) follows from a bound for Laguerre polynomials with gaps (proved for K = {1,…,n−1,k}, open in general); two natural inequalities that would imply the conjecture for all measures are false. No new case of the question is claimed. Open: the conjecture, already for one-element K; the inequality cost_μ(K) ≤ c_0·exp(B|K| + Aμ(𝕋)); the lemma for many low coefficients in each of many scales. Corrected on the sheet: the best constant in the near-window theorem (sheet, item (1)) is π² (`paper/distributional-uncertainty-tail`), no longer open.
- 2026-12-22 (13:03 PT): status unchanged (STILL OPEN in the literature; own result unchanged: partial). Verified addition of this project (sheet N134, item (11); `targets/semi-one-sided-maximizers/AUDIT.md`; hostile audit and blind reconstruction VALID): for every finite set K of positive integers the largest value of cost_μ(K)² among the measures of mass M equals exp(2∫_0^M(U_K(t)−1)dt), where U_K(t) is the largest value of max|v|²/‖v‖² at the measures of mass t with the largest cost; these are sums of at most max K point masses. The question has a positive answer if U_K(t) ≤ C(1+(|K|/t)^(1−ε)) for all K (open; proved with max K in place of |K| and ε = 1/2). For K = {k} the conjecture of item (9) follows from a pointwise inequality for partial sums of δ_μ, which holds for k ≤ 2 and for point masses and is open for k ≥ 3. No new case of the question.
- 2026-12-22 (14:25 PT): status unchanged (STILL OPEN in the literature; own result unchanged: partial). Verified addition of this project (sheet N134, item (12); `targets/laguerre-gaps/AUDIT.md`; hostile audit and blind reconstruction VALID): the conjecture of item (9) holds for every point mass and every finite set K, with equality exactly for K = {1,…,|K|}. It follows from an inequality for Laguerre polynomials with gaps: if r is the residual of L_k with respect to the span of any L_j, j ∈ J ⊂ {0,…,k−1}, in L²([a,∞),e^{−(s−a)}ds), then |r(a)| ≤ ‖r‖. No new case of the question. The conjecture stays open for general measures, already for sets K with one element.
- 2026-12-22 (15:50 PT): status unchanged (STILL OPEN in the literature; own result unchanged: partial). Verified additions of this project (sheet N134, item (13); `targets/laguerre-gaps/AUDIT.md`, Part A2; hostile audit and blind reconstruction VALID). (1) For every sum Q of n Laguerre polynomials, with any gaps between the indices, |Q(a)|² ≤ n∫_a^∞|Q(s)|²e^{−(s−a)}ds, and a comparison of these norms for two end points; the constants are those of the polynomials of degree less than n. An analogous inequality for exponential sums is due to R. Zhang (arXiv:2607.10501). (2) The conjecture of item (9) holds for equal masses at the N-th roots of a number and every finite set K. (3) A bound for cost_μ(K) by the largest integral of G_ii(t) = ∫|e_i|²dμ̄ along nondecreasing index paths; a uniform improvement of the trivial bound for this integral would answer the question. This is open, and no new case of the question follows.
- Our progress (verified, from `problems.yaml`): N134 — partial; see [sheet](problems/N134-semi-one-sided-uniqueness-without-the-logarithmi/problem.pdf), `targets/semi-one-sided/AUDIT.md`.

### P006-Q1 / P008: Can L_λ/log²λ converge for a polygon with an irrational slope?
- Statement: Is there a polygon W with at least one side of irrational slope for which lim_{λ→∞} L_λ(W)/log²λ exists? Equivalently: is there an irrational α for which lim I_λ(α)/log²λ exists, where I_λ(α) = ∫_0^1 |Σ_{0≤v≤λ}{αv}e^{2πivt}| dt?
- Status: STILL OPEN.
- Evidence: Yu. Kolomoitsev and T. Lomako, "On the growth of Lebesgue constants for convex polyhedra", Trans. Amer. Math. Soc. 370 (2018), arXiv:1801.00608, DOI 10.1090/tran/7225:
  - for rational slopes and no parallel sides, L(nW) = (2s/π³)log²n + O(log n) (Skopina);
  - "if W has irrational slopes of sides, then asymptotics (1.2) does not hold in general (see [13], [15])", where [13] is P006 (Nazarov–Podkorytov);
  - so only the negative direction is known.
- Most recent confirmation of openness: Yu. Kolomoitsev and E. Liflyand, "Asymptotics of the Lebesgue constants for a d-dimensional simplex", Proc. Amer. Math. Soc. 149 (2021), arXiv:2004.12236, DOI 10.1090/proc/15438:
  - "The study of exactly when this is the case, as well as of the possible upper and lower limits seriously involves number theory methods and is far from being final";
  - "even in the simpler case of Theorem C the final answer is still unknown; say, in 4) the intriguing problem is whether the numbers ω and Ω are equal or not."
- Best known results now (P006):
  - c ≤ limsup I_λ/log²λ ≤ C for every irrational α;
  - liminf > 0 if and only if α is not Liouville;
  - there is no limit when |α − p/q| ≤ q^{−M} infinitely often for some M > 2.
  - Rational slopes: (2s/π³)log²n + O(log n).
- Searches done (all 2026-12-06):
  - OpenAlex:
    - search on the P006 title (1060; first pages scanned)
    - search "Nazarov Podkorytov Lebesgue constants polygons" (11)
    - search "Lebesgue constants two-dimensional Fourier sums polygons Nazarov Podkorytov" (11)
    - title.search "Lebesgue constants polygons" (1)
    - search "Lebesgue constants rectangles double Fourier" (0)
  - arXiv ti:"Lebesgue constants" (35; all titles scanned).
  - WebSearch ×3: "Lebesgue constants polygon irrational slope asymptotics log^2", "Nazarov Podkorytov Lebesgue constants polygons liminf limsup", "Kolomoitsev Liflyand Lebesgue constants simplex omega Omega" (paraphrased, 5 each).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=I_λ(α) mixes all Ostrowski scales of α, and an asymptotic (not just two-sided bounds) is needed;
  suggested angle=take α = golden ratio (constant continued fraction, self-similar three-gap structure), compute I_λ(α) numerically along Fibonacci λ, and try to prove I_{φλ} − I_λ = A log λ + O(1) with control between scales; this gives lim I_λ/log²λ = A/(2 log φ).
- Our progress (verified, from `problems.yaml`): N135 — answered; see [sheet](problems/N135-can-l-log-converge-for-a-polygon-with-an-irratio/problem.pdf), `targets/polygon-lebesgue/AUDIT.md`.

### P006-Q2 / P008: Do the almost-sure liminf and limsup coincide (ω = Ω)?
- Statement: Let ω and Ω be the almost-everywhere constant values of liminf and limsup of I_λ(α)/log²λ. Is ω = Ω, i.e. does lim I_λ(α)/log²λ exist for almost every α?
- Status: STILL OPEN.
- Evidence: Kolomoitsev–Liflyand 2021 (quoted in P006-Q1): "the intriguing problem is whether the numbers ω and Ω are equal or not." No later work found.
- Most recent confirmation of openness: Kolomoitsev–Liflyand, arXiv:2004.12236 (PAMS 2021), quoted above.
- Best known results now: 0 < ω ≤ Ω < ∞ (P006).
- Searches done (all 2026-12-06): same as P006-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=one needs an almost additive decomposition of I_λ(α) over continued-fraction scales before an ergodic theorem can be applied;
  suggested angle=prove I_λ(α) = Σ_{k : q_k ≤ λ} F(T^kα)·log q_k + o(log²λ) for almost every α (T = Gauss map, F integrable); Birkhoff's theorem then gives ω = Ω and also a positive answer to P006-Q1.
- Our progress (verified, from `problems.yaml`): N136 — answered; see [sheet](problems/N136-do-the-almost-sure-liminf-and-limsup-coincide/problem.pdf), `targets/polygon-lebesgue/AUDIT.md`.

### P006-Q3 / P008: Discrete versus continuous Dirichlet kernels for convex domains
- Statement: Are there absolute constants 0 < c ≤ C with the following property? For every convex W ⊂ ℝ² with 0 in its interior and all λ ≥ λ_0(W), c∫∫_{[−1/2,1/2]²}|𝒟̃_λ| ≤ ∫∫_{[−1/2,1/2]²}|𝒟_λ| ≤ C∫∫_{[−1/2,1/2]²}|𝒟̃_λ|, where 𝒟_λ = Σ_{k∈ℤ²∩λW} e^{2πi⟨k,x⟩} and 𝒟̃_λ = 1̂_{λW}.
- Status: STILL OPEN.
- Evidence:
  - Known cases: polygons (P006, Proposition 2) and the disc, where both sides are ≍ λ^{1/2} (the classical growth of Lebesgue constants for circular sums, and a direct computation for the continuous side).
  - E. Liflyand, A. Podkorytov and M. Skopina, "Matrix summation of Fourier series", J. Math. Sci. (published 22 Oct 2026), DOI 10.1007/s10958-026-08673-z, write only: "In many cases, the L¹ norm of the Dirichlet kernel is equivalent to the L¹ norm of the Fourier transform of the indicator of the corresponding set B. Therefore, it is meaningful to study …". They use the continuous integral as a model, with no general theorem.
  - Kolomoitsev–Lomako (2018) treat only polyhedra. Podkorytov's convex domains with intermediate growth rates of Lebesgue constants (1980s) are the natural test cases. No comparison theorem for general convex domains was found.
- Most recent confirmation of openness: Liflyand–Podkorytov–Skopina (2026), quoted above. The equivalence is used as a heuristic that holds "in many cases".
- Best known results now: equivalence for polygons (P006) and for the disc. Nothing for general convex domains.
- Searches done (all 2026-12-06):
  - As for P006-Q1.
  - WebSearch "L1 norm Dirichlet kernel convex domain Fourier transform indicator equivalence lattice points Lebesgue constants" (5, paraphrased).
  - arXiv abs:"Dirichlet kernel" AND abs:"convex" AND abs:"Lebesgue constants" (0).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=for convex curves with infinitely many corners or flat pieces, the lattice-point discrepancy (number theory) and the continuous oscillatory integral can decouple;
  suggested angle=test Podkorytov-type convex domains with intermediate growth, where a counterexample is most likely.
- Our progress (verified, from `problems.yaml`): N137 — answered; see [sheet](problems/N137-discrete-versus-continuous-dirichlet-kernels-for/problem.pdf), `targets/dirichlet-convex/AUDIT.md`.

### P007-Q1: Littlewood-type L¹ inequality for 1-separated real frequencies on an interval of length exactly 1
- Statement: Is there an absolute c > 0 such that ∫_{−1/2}^{1/2} |Σ_{j=1}^N a_j e^{2πiλ_j t}| dt ≥ c Σ_{j=1}^N |a_j|/j for all N, all real λ_1 < … < λ_N with λ_{j+1} − λ_j ≥ 1 and all a_j ∈ ℂ?
- Status: STILL OPEN.
- Evidence:
  - P. Jaming, K. Kellay and C. Saba, "The Littlewood problem and non-harmonic Fourier series", arXiv:2303.10919 (2023): explicit constants for long intervals, and "the question of the validity of this result when T = 1 is open."
  - P. Jaming, K. Kellay, C. Saba and Y. Wang, "On L¹-norms for non-harmonic trigonometric polynomials with sparse frequencies", arXiv:2409.07093 (2024): "Also its validity for T = 1/γ is an open question."
  - P. Jaming and C. Saba, "From Ingham to Nazarov's inequality: a survey on some trigonometric inequalities", arXiv:2311.17714, §5, Question 2: "Is the condition T > 1 necessary in Nazarov's Theorem. If yes, what is the right behaviour of the constants." They add that, in view of Ingham's L² counterexample at T = 1, "it is tempting to conjecture that T > 1 is requested".
  - Integer frequencies at T = 1: McGehee–Pigno–Smith and Konyagin (1981). An unrefereed December 2026 preprint (arXiv:2612.03970) claims the strong Littlewood bound ‖1̂_A‖_1 ≥ (4/π² − o(1))log N for A ⊂ ℤ with |A| = N (previous best 0.1709… according to that preprint). It does not concern real frequencies.
- Most recent confirmation of openness: Jaming–Kellay–Saba–Wang, arXiv:2409.07093 (2024), and the Jaming–Saba survey, arXiv:2311.17714 (Question 2), quoted above.
- Best known results now (Jaming–Saba survey, theorem due to Jaming–Kellay–Saba): (1/T)∫_{−T/2}^{T/2} |Σ a_k e^{2πiλ_k t}| dt ≥ C(T) Σ |a_k|/(k+1), with:
  - C(T) = 1/122 for T ≥ 72;
  - C(T) of order (T−1)^{15/2} for 1 < T ≤ 2 (written there as O((T−1)^{15/2}); the authors say δ^{15/2} can be replaced by δ^{7+η});
  - for T = 1 and real frequencies, nothing.
- Searches done (all 2026-12-06):
  - OpenAlex search "Smith Pigno McGehee Littlewood conjecture non-integer frequencies Nazarov" (67, noise); title.search for the P007 title (0).
  - arXiv:
    - ti:Littlewood AND ti:"non-harmonic" (1)
    - abs:"McGehee" AND abs:"Pigno" (4)
    - abs:"Nazarov" AND abs:"Littlewood" (7)
    - ti:"From Ingham to Nazarov" (1)
    - ti:"Strong Littlewood" (1)
    - abs:"non-harmonic trigonometric polynomials" AND abs:L1 (0)
  - WebSearch "Littlewood inequality real frequencies interval of length 1 Nazarov McGehee Pigno Smith" (5, paraphrased).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (a counterexample search is concrete); key difficulty=the McGehee–Pigno–Smith dual test functions need room T − 1 > 0 for smooth cutoffs, and Ingham's counterexample suggests the inequality may fail at T = 1;
  suggested angle=search numerically for 1-separated real frequencies (Kadec-type perturbations such as λ_j = j ± 1/4) making ∫_{−1/2}^{1/2}|Σ a_j e^{2πiλ_j t}| ≪ Σ|a_j|/j, i.e. try to disprove it first.
- 2026-12-22 (project result, `targets/mps-critical-length/AUDIT.md`; the line "for T = 1 and real frequencies, nothing" above is outdated): status word unchanged, STILL OPEN, because the question is printed for all a_j ∈ ℂ (p. 107 of the Russian original, read on 2026-12-22; it names no special case). For coefficients in a common half-plane the answer is yes, at length 1 and at every other length, for arbitrary real frequencies: ∫_{−L/2}^{L/2} |Σ a_j e^{2πiλ_j t}| dt ≥ c₀ L Σ Re(ω̄a_j)/j if |ω| = 1 and all Re(ω̄a_j) ≥ 0; in particular ∫_{−1/2}^{1/2} |Σ_{j≤N} e^{2πiλ_j t}| dt ≥ c₀ log N. Hostile audit and blind reconstruction of level 1 passed. Open: arbitrary complex coefficients, equivalently real coefficients of both signs.
- 2026-12-22, 03:32 PT (project result, `targets/mps-critical-length/AUDIT.md`, second result): status word unchanged, STILL OPEN. At length 1 the inequality also holds for all complex coefficients if the 1-separated frequencies are locally sparser than ℤ (at most θR₀ of them in every interval of length R₀, θ < 1 and R₀ fixed), also for the union of such a set and boundedly many lattice runs. General theorem: a lower L² bound on a shorter interval implies the L¹ inequality with the weights 1/j; so every length above the upper uniform density of a separated set is allowed (with J.-P. Kahane, Ann. Inst. Fourier 7 (1957), Théorème 4). Hostile audit and blind reconstruction of level 1 passed. Open: all 1-separated sets with arbitrary complex coefficients.
- 2026-12-22, 04:08 PT (project result, `targets/mps-critical-length/AUDIT.md`, third result): status word unchanged, STILL OPEN. At length 1 the inequality also holds for all complex coefficients if the frequencies are 1-separated and among any K+1 consecutive ones at least one lies in a fixed coset θ+ℤ, with a constant c(K) that does not depend on the number or the lengths of the runs in the coset. Hostile audit and blind reconstruction of level 1 passed. Open: all 1-separated sets; the simplest case not covered is a union of dyadic blocks in alternating cosets ℤ and ½+ℤ.
- 2026-12-22, 04:55 PT (project result, `targets/mps-critical-length/AUDIT.md`, fourth result): status word unchanged, STILL OPEN. At length 1 the inequality also holds for all complex coefficients if the frequencies are 1-separated and, for some θ, any K+1 consecutive ones outside θ+ℤ span at least K+η (K ≥ 1 and 0 < η ≤ 1 fixed); at most K′ lattice runs in other cosets may be added. The constant c(K, K′, η) does not depend on the number or the lengths of the runs in θ+ℤ. This contains the second and the third result at length 1. Hostile audit and blind reconstruction of level 1 passed. Open: all 1-separated sets; the simplest case not covered is still a union of dyadic blocks in alternating cosets ℤ and ½+ℤ.
- 2026-12-22, 12:27 PT (project result, `targets/mps-alternating-cosets/AUDIT.md`): status word unchanged, STILL OPEN. At length 1 the inequality also holds for all complex coefficients if the frequencies are 1-separated, λ_j − λ_1 ≤ Qj, and they are a union of consecutive lattice runs in arbitrary cosets of ℤ whose starting ranks satisfy r_{i+1} ≥ (1+κ)r_i for i ≥ 2. The constant c(Q, κ) does not depend on the number or the lengths of the runs. In particular there is an absolute constant for all chains of dyadic blocks θ_i + {2^i, …, 2^(i+1)−2}, also for θ_i alternating between 0 and ½. Hostile audit and blind reconstruction (level 1) VALID; new as far as we can tell. Still open: all 1-separated sets; the simplest case is now a union of n runs of L consecutive elements, alternately in ℤ and ½+ℤ, n, L → ∞.
- 2026-12-22, 13:43 PT (project result, `targets/mps-alternating-cosets/AUDIT.md`, second result): status word unchanged, STILL OPEN. At length 1 the inequality also holds for all complex coefficients if the frequencies are 1-separated, λ_j − λ_1 ≤ Qj, and their residues modulo 1 lie in one arc of length η < ½. The constant c(η, Q) does not depend on the number, the lengths or the positions of the lattice runs. In particular this holds for all such subsets of ℤ ∪ (θ+ℤ), θ ≠ ½. Hostile audit and blind reconstruction (level 1) VALID; new as far as we can tell. Still open: all 1-separated sets; the simplest case is still a union of n runs of L consecutive elements, alternately in ℤ and ½+ℤ, n, L → ∞.
- Our progress (verified, from `problems.yaml`): N138 — partial; see [sheet](problems/N138-littlewood-type-l-inequality-for-1-separated-rea/problem.pdf), `targets/mps-critical-length/AUDIT.md`.

### P009-Q1: the exact Bellman function of the dyadic Carleson embedding theorem
- Statement: Find B(F,f,M) = sup |I|^{-1} Σ_{J⊂I} μ_J ⟨φ⟩_J², the supremum over φ with ⟨φ⟩_I = f, ⟨φ²⟩_I = F and over Carleson sequences with |J|^{-1} Σ_{J'⊂J} μ_{J'} ≤ 1 for all dyadic J and |I|^{-1} Σ_{J⊂I} μ_J = M.
- Status: SOLVED.
- Evidence:
  - A. Melas, "The Bellman functions of dyadic-like maximal operators and related inequalities", Adv. Math. 192 (2005) 310–340, DOI 10.1016/j.aim.2004.04.013, found the formula by combinatorial arguments.
  - V. Vasyunin and A. Volberg, "Monge–Ampère equation and Bellman optimization of Carleson embedding theorems", Amer. Math. Soc. Transl. (2) 226 (2009) 195–238, DOI 10.1090/trans2/226/16, arXiv:0803.2247, rederive it by solving the Monge–Ampère equation. With x1 = f, x2 = F, x3 = M, for x1² ≤ x2 and 0 < x3 ≤ 1:
    - B = x3 x2 / ([1 − 2a]² [1 − 4a(1 − x3)]), where a ∈ [0, 1/4] is the unique root of the cubic x1²/x2 = [(1 − 2a(1 − x3))/(1 − 2a)]² (1 − 4a)/(1 − 4a(1 − x3));
    - their text says "the formula for B(x1,x2,x3) was found in [M]" (= Melas);
    - they also give the version with m ≤ x3 ≤ M.
  - J. Lai, "The Bellman functions of the Carleson Embedding Theorem and the Doob's Martingale Inequality", arXiv:1411.5408, gives another derivation.
- Most recent confirmation of openness: not applicable.
- Best known results now: the exact formula above. Its supremum over M is 4F, so the constant 4 is sharp (consistent with P018, Theorem 3.3).
- Searches done:
  - OpenAlex search "hunt for a Bellman function Nazarov Treil" (280);
  - WebSearch on the exact Bellman function (5 results; exact string not retained, see the shared log);
  - arXiv abs pages and sources of 0803.2247 and 1411.5408 (arXiv API: 429);
  - zbMATH "Bellman function Carleson embedding exact" (2). All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P009-Q2: is the strong (A_{p,0}) condition sufficient for anything when dim E = ∞?
- Statement: For operator weights W on an infinite-dimensional Hilbert space E, does the strong (A_{p,0}) condition of P009 §11.4 (the proposed substitute for A_∞) imply any nontrivial estimate?
- Status: UNCLEAR (open-ended; no paper studies this condition in infinite dimensions).
- Evidence (related only):
  - T. Hytönen, Y. Li, D. Yang and W. Yuan, "Real-variable theory of function spaces with operator-valued A_p weights in Banach spaces", arXiv:2604.18303 (2026). They show that every infinite-dimensional Banach space carries an operator-valued A_p weight V for which the Hilbert transform is unbounded on L^p(V). They also prove a weak reverse Hölder inequality that follows from operator A_p and suffices for Besov and Triebel–Lizorkin theory (a positive "A_∞-like" substitute, but not the strong (A_{p,0}) condition).
  - S. Pott, "A sufficient condition for the boundedness of operator-weighted martingale transforms and Hilbert transform", Studia Math. 182 (2007) 99–111, DOI 10.4064/sm182-2-1.
  - A. Aleman and O. Constantin, "The Bergman projection on vector-valued L²-spaces with operator-valued weights", J. Funct. Anal. 262 (2012) 2359–2378, DOI 10.1016/j.jfa.2011.12.005 (a positive infinite-dimensional result).
  - A. Limani and S. Pott, "Sparse Lerner operators in infinite dimensions", arXiv:2103.17005.
- Most recent confirmation of openness: Hytönen–Li–Yang–Yuan (2026): "much of what is known concerns ``no go'' theorems pointing to the failure of natural extensions of familiar results from finite dimensions, even in the supposedly simplest case of p=2 and a Hilbert space".
- Best known results now: operator A_p does not give L^p(V)-boundedness of the Hilbert transform in any infinite-dimensional space. Function-space theory (Besov, Triebel–Lizorkin) works under operator A_p alone.
- Searches done:
  - OpenAlex "operator weights infinite dimensional A_infinity Hilbert transform" (1), "matrix A_infinity weights characterizations" (0), "operator-valued weights Muckenhoupt infinite-dimensional Hilbert space counterexample" (103), "inverse volume inequalities for matrix weights" (81001, noise);
  - zbMATH "operator weights infinite dimensional A_infty" (0);
  - source of arXiv:2604.18303 grepped. 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=no target estimate is specified; suggested angle=ask whether strong (A_{p,0}) implies the weak reverse Hölder property of arXiv:2604.18303, or the Pott (2007) sufficient condition.
- Our progress (verified, from `problems.yaml`): N002 — answered; see [sheet](problems/N002-is-the-strong-a-p-0-condition-sufficient-for-any/problem.pdf), `targets/strong-ap0-infinite/AUDIT.md`.

### P009-Q3: matrix Jones factorization and Rubio de Francia extrapolation
- Statement: For d×d matrix weights (d ≥ 2), find analogues of Jones' factorization of A_p weights into A_1 weights and of Rubio de Francia extrapolation.
- Status: SOLVED.
- Evidence: M. Bownik and D. Cruz-Uribe, "Extrapolation and factorization of matrix weights", arXiv:2210.09443, Math. Ann. 395 (2026), DOI 10.1007/s00208-026-03465-x. They prove a Rubio de Francia extrapolation theorem for matrix A_p weights, and a Jones-type factorization of matrix A_p weights in terms of matrix A_1 weights. D. Cruz-Uribe's survey arXiv:2508.13352 says of these problems: "These problems were finally solved in 2022".
- Most recent confirmation of openness: not applicable.
- Best known results now: matrix extrapolation and factorization as above (see also `catalog/attributed/nazarov-treil-matrix-factorization-extrapolation.md`).
- Searches done: OpenAlex "Extrapolation and factorization of matrix weights Bownik Cruz-Uribe" (42); the attributed-problem file; DOI lookup. 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P011-Q1: two-weight L^p (p ≠ 2) bounds for the Haar multiplier family: is the copied list equivalent?
- Statement: For 1 < p < ∞, p ≠ 2, is sup_σ ‖T_σ‖_{L^p(μ)→L^p(ν)} < ∞ for the Haar multipliers T_σ (σ_I = ±1) characterized by the literal L^p copies of the p = 2 conditions (Sawyer-type testing on indicators, or the list of five real-variable conditions)? The authors expect not.
- Status: PARTIALLY SOLVED (the negative answer is asserted in print and proved in an unpublished manuscript; the family version is not published).
- Evidence:
  - The published P011 (J. Amer. Math. Soc. 12 (1999), p. 911) says: "since the main result of our paper - Sawyer type theorem for Haar multipliers - fails in any L^p with p ≠ 2, we decided not to include the corresponding pieces."
  - E. Vuorinen, "L^p(μ) → L^q(ν) characterization for well localized operators", J. Fourier Anal. Appl. 22 (2016) 1059–1075, DOI 10.1007/s00041-015-9453-7, arXiv:1412.2127, §4. Nazarov's manuscript "fixes an exponent 1<p<∞, p≠2, and provides an example of a certain operator related to Haar multipliers for which the Sawyer type testing conditions with the exponent p do not imply the corresponding quantitative two weight estimate". The consequence stated there is that no constant C bounds all well-localized operators satisfying L^p testing.
  - E. Vuorinen, "Two-weight L^p-inequalities for dyadic shifts and the dyadic square function", Studia Math. 237 (2017) 25–56, DOI 10.4064/sm8288-9-2016, arXiv:1504.05759. It characterizes L^p → L^q two-weight bounds for dyadic shifts (including Haar multipliers) by quadratic (R-bounded) testing, and repeats that Nazarov's example is unpublished.
  - T. Hytönen and E. Vuorinen, "A two-weight inequality between L^p(ℓ²) and L^p", Mathematika 64 (2018) 284–302, DOI 10.1112/S0025579317000511.
  - M. Alexis, E. Sawyer and I. Uriarte-Tuero, "The T1 theorem for the Hilbert transform fails when p ≠ 2", J. Anal. Math. 156 (2025) 27–33, DOI 10.1007/s11854-025-0373-4, arXiv:2301.10046. This is a published proof of the failure for H. Their Remark 2 says that for general Haar multipliers the two-weight T1 theorem fails for all p ≠ 2, "and a Bellman proof can be found in an unpublished note of F. Nazarov".
- Most recent confirmation of openness: no paper calls it open. The published record (2025) still points to the unpublished note. For the uniform family T_σ with the copied five-condition list, no counterexample is published.
- Best known results now: for p ≠ 2, quadratic testing characterizes dyadic shifts (Vuorinen 2017); scalar testing does not suffice (unpublished, Nazarov).
- Searches done:
  - OpenAlex citing works of P011 (273, all titles scanned);
  - OpenAlex "Two weight Lp inequalities for dyadic shifts and the dyadic square function" (461), "The T1 theorem for the Hilbert transform fails when p not 2" (4406), "two weight Lp martingale transforms Haar multipliers quadratic testing counterexample" (9), "two weight L^p inequality martingale transforms testing conditions Haar shifts p>2" (260);
  - OpenAlex full text "Sawyer type testing conditions Haar multiplier p not 2" (0), "unpublished counterexample Nazarov Haar multiplier testing" (0);
  - zbMATH "two weight Haar multipliers L^p" (3);
  - WebSearch "two weight Haar multipliers L^p p≠2 Sawyer testing fails counterexample Nazarov unpublished" (5);
  - sources of 1412.2127, 1504.05759 and 2301.10046 grepped. 2026-12-06.
- Attack assessment: precision=semi (precise once the family and the list are fixed); tractability in a 2-day intense effort=medium; key difficulty=the uniform family is a randomized (square-function-type) object, so the single-multiplier example does not transfer directly; suggested angle=reconstruct Nazarov's Bellman obstruction for one multiplier, then test it against the five copied conditions with all signs.
- 2026-12-22 (16:09 PT): status unchanged. The sentence of the published version (p. 911) that the Sawyer type theorem fails for every p ≠ 2 is right for the families with arbitrary fixed coefficients a_I > 0 that are treated there (example on sheet N004, checked by two readers, no blind reconstruction). It does not contradict our theorem on sheet N004, which concerns coefficients ±1 and, more generally, 0 < inf a_I ≤ sup a_I < ∞.
- Our progress (verified, from `problems.yaml`): N004 — answered; see [sheet](problems/N004-two-weight-l-p-p-2-bounds-for-the-haar-multiplie/problem.pdf), `targets/haar-lp-two-weight/AUDIT.md`.

### P011-Q2: are the five conditions independent?
- Statement: For weights v, w on ℝ, is each of the five conditions (1.1) joint A_2, (1.2), (1.3), (T0-1), (T0-2) of P011 (which together characterize sup_σ ‖T_σ‖_{L²(w^{-1})→L²(v)} < ∞) not implied by the other four?
- Status: STILL OPEN.
- Evidence: none in the literature (273 citing works scanned). Only the 1997 non-implications quoted in P011 are known: Nazarov's counterexample to Sarason's problem shows that (1.1) alone implies neither (1.2) nor (1.3). My own rough sketch (not checked in detail) suggests that v = w = log(e + |x|) satisfy (1.2), (1.3), (T0-1) and (T0-2) with ⟨w⟩_J-growth on the right-hand side, while ⟨v⟩_J⟨w⟩_J ≈ log²|J| → ∞. That would make (1.1) independent of the other four.
- Most recent confirmation of openness: P011 itself (1999): "This is most probably so, but the proof should be quite involved." No later mention found.
- Best known results now: (1.1) does not imply (1.2) or (1.3) (Nazarov 1997). In the one-weight case v = w^{-1}, (1.1) implies (1.2) and (1.3).
- Searches done: OpenAlex citing works of P011 (273, all titles scanned); the OpenAlex and zbMATH queries listed under P011-Q1. 2026-12-06.
- Attack assessment: precision=precise (once "the five conditions" are fixed as in the catalogue); tractability in a 2-day intense effort=medium-high; key difficulty=making (T0-1)/(T0-2) fail while all Carleson-type conditions hold, which needs multiscale constructions controlling α_I; suggested angle=dyadic step weights built from Bellman extremals, with each non-implication checked numerically on finite trees first.
- 2026-12-22 (16:09 PT): status unchanged. The published version (Section 5, p. 926) repeats the question for an arbitrary fixed sequence of coefficients a_I > 0. There the answer depends on the sequence: not independent for 0 < inf a_I ≤ sup a_I < ∞ (in particular for coefficients ±1, the case of the arXiv version; our theorem on sheet N005), independent for some bounded sequences (own examples; `targets/five-conditions/AUDIT.md`, last section).
- Our progress (verified, from `problems.yaml`): N005 — answered (disproved); see [sheet](problems/N005-are-the-five-conditions-independent/problem.pdf), `targets/five-conditions/AUDIT.md`.

### P011-Q3: are the Green-potential sufficient conditions for the two-weight Hilbert transform necessary?
- Statement: Are the sufficient conditions (8.1)–(8.4) of P011 Theorem 8.2 (for example G(|v'|²w) ≤ Cv, with Poisson extensions on the disc) also necessary for H: L²(w^{-1}) → L²(v) to be bounded?
- Status: STILL OPEN (no paper addresses these conditions; the authors expect "no").
- Evidence: no later work on these conditions (273 citing works scanned). The two-weight Hilbert problem was solved by Poisson-A_2 plus testing (LSSUT 2014; Lacey 2014; Hytönen 2018), which gives a way to check a counterexample. Observation: for harmonic v, |∇v|²/v = Δ(v log v). So in the one-weight case w = 1/v, where P[1/v] ≈ 1/P[v] for A_2 weights, condition (8.2) becomes a Poisson-entropy (Fujii–Wilson-type A_∞) bound, which A_2 weights satisfy; necessity can therefore only fail for genuinely two-weight pairs.
- Most recent confirmation of openness: P011, J. Amer. Math. Soc. version (1999): "However these conditions are most probably not necessary."
- Best known results now: sufficiency only.
- Searches done: OpenAlex citing works of P011 (273); zbMATH "Green potential two weight Hilbert transform" (0). 2026-12-06.
- Attack assessment: precision=semi (precise as a yes/no question for (8.2)–(8.4)); tractability in a 2-day intense effort=medium; key difficulty=building a pair where H is bounded (verified by testing) but a mixed potential such as G(|∇v|²w) is large; suggested angle=take v oscillating on a thin set where w is concentrated, and use Green's formula to write (8.2) as a Poisson-averaged mixed entropy.
- Our progress (verified, from `problems.yaml`): N006 — answered; see [sheet](problems/N006-are-the-green-potential-sufficient-conditions-fo/problem.pdf), `targets/green-potential/AUDIT.md`.

### P013-Q1: sharp dimensional growth of the vector dyadic Carleson embedding
- Statement: For n×n matrix measures, determine the order in n of sup_μ ‖A‖_{L²(ℂ^n)→L²(μ)} / ‖μ‖_C for the dyadic Carleson embedding A.
- Status: SOLVED (the answer is ≍ log n).
- Evidence:
  - M. Goldberg, "Asymptotic properties of the vector Carleson embedding theorem", Proc. Amer. Math. Soc. 130 (2002) 529–531, DOI 10.1090/S0002-9939-01-06109-3: "The dyadic Carleson embedding operator acting on ℂ^n-valued functions has norm at least C log n."
  - F. Nazarov, G. Pisier, S. Treil and A. Volberg, "Sharp estimates in vector Carleson imbedding theorem and for vector paraproducts", J. Reine Angew. Math. 542 (2002) 147–171, DOI 10.1515/crll.2002.004: the same lower bound, with the upper bound C log n (P013; also Katz).
- Most recent confirmation of openness: not applicable.
- Best known results now: c log n ≤ sup ≤ C log n.
- Searches done: OpenAlex "Asymptotic properties of the vector Carleson embedding theorem Goldberg" (25), "Sharp estimates in vector Carleson imbedding theorem and for vector paraproducts" (73); citing works of P013 (44) and of NPTV 2002 (61); WebSearch (NPTV query, 5). 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P013-Q2: the harmonic (Poisson) embedding instead of the dyadic one
- Statement: Find the sharp growth in n = dim H of the norm of the harmonic-extension embedding L²(𝕋;H) → L²(H;μ) over operator measures μ with Carleson intensity ≤ 1.
- Status: SOLVED (≍ log n).
- Evidence: NPTV 2002 (above). The zbMATH review lists "Carleson measures in the upper half-plane" among its objects and says the paper finds "the sharp dimensional estimates for our objects"; the continuous embedding grows like log n. D. Rydhe, "Two more counterexamples to the infinite dimensional Carleson embedding theorem", Int. Math. Res. Not. IMRN 2018, 7655–7680, DOI 10.1093/imrn/rnx120, arXiv:1608.06728, gives an explicit infinite-dimensional counterexample.
- Most recent confirmation of openness: not applicable.
- Best known results now: ≍ log n in dimension n; unbounded in infinite dimensions (explicit example: Rydhe).
- Searches done: as for P013-Q1, plus the source of arXiv:1608.06728. 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P013-Q3: a measure that embeds analytic but not antianalytic vector functions
- Statement: Construct a positive operator-valued measure μ on 𝔻 (dim H = ∞) that embeds H²(H) boundedly into L²(μ) but does not embed antianalytic functions.
- Status: SOLVED.
- Evidence: D. Rydhe, "Vectorial Hankel operators, Carleson embeddings, and notions of BMOA", Geom. Funct. Anal. 27 (2017) 427–451, DOI 10.1007/s00039-017-0400-4, arXiv:1604.05505. His characterization of fractional-derivative Hankel boundedness by an antianalytic embedding condition yields that the analytic and antianalytic embeddings are not equivalent; the paper says "We answer this question in the negative" (see `catalog/attributed/ntv-analytic-vs-antianalytic-carleson.md`).
- Most recent confirmation of openness: not applicable.
- Best known results now: such measures exist (Rydhe 2017).
- Searches done: citing works of P013 (44); source of 1604.05505 grepped; the attributed-problem file. 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P013-Q4: characterize the measures that embed analytic vector functions
- Statement: Give a checkable characterization of positive operator measures μ on 𝔻 with ∫(dμ f, f) ≤ C‖f‖²_{H²(H)} for all f ∈ H²(H), dim H = ∞.
- Status: STILL OPEN (vague: "checkable" is not defined).
- Evidence: only partial characterizations for special measures. Rydhe (GAFA 2017) handles the antianalytic and fractional-derivative cases; the reproducing-kernel thesis fails (NPTV/NTV counterexamples; Rydhe IMRN 2018 for measures with tensor-square density).
- Most recent confirmation of openness: Rydhe, GAFA 27 (2017), abstract: "Obtaining concrete characterizations of BMOA_NC(L(H)) has proven to be notoriously hard". This is the space of symbols of bounded Hankel operators on H²(H), which Rydhe relates to operator Carleson embedding conditions.
- Best known results now: no real-variable characterization; Carleson intensity is necessary but not sufficient.
- Searches done: OpenAlex "operator-valued Carleson measure characterization Hardy space vector-valued embedding infinite dimensional" (230), "Carleson potentials and the reproducing kernel thesis for embedding theorems" (91); citing works of P013 (44); zbMATH "analytic operator Carleson measure characterization" (48, all scalar). 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=contains the notoriously hard BMOA_NC characterization; suggested angle=none for a short effort.
- 2026-12-22, 00:20 PT: status unchanged (STILL OPEN); **new partial result of this project** (sheet N010, `targets/operator-carleson-curvature/AUDIT.md`; hostile audit and blind reconstruction VALID): an abstract characterization with constants independent of dim H. The embedding holds iff μ(D(z)) ≤ (1−|z|²)³Ψ′(z)*Ψ′(z) for a bounded analytic operator function Ψ (D(z): pseudohyperbolic disc of radius 1/2), iff ∂∂̄φ ≥ (∂φ)*(∂φ) + c·(1−|z|²)^{−3}μ(D(z)) has a bounded self-adjoint solution φ, iff the embedding holds for all H-valued conformal martingales. This is of the type of the Nehari–Page theorem and gives no test for μ. Added to the literature: S. Treil, Algebra i Analiz 1 (1989), no. 6, 200–234 (such embeddings are vectorial Hankel operators), and L. B. Page, Trans. AMS 150 (1970), 529–539; together they give, for discrete measures, a criterion with a bounded analytic function. Rydhe (IMRN 2018, p. 2 of the arXiv version) still calls it "of interest to characterize the class of measures". (Rydhe's first name is Eskil.)
- 2026-12-22, 08:14 PT: status unchanged (STILL OPEN); **second partial result of this project** (sheet N010, `targets/operator-carleson-embedding-2/AUDIT.md`; hostile audit and blind reconstruction VALID). With d = dim H: testing all bounded analytic functions on Carleson boxes suffices in every dimension; every family of at most exp(exp(d^{1−ε})) test functions fixed in advance loses a factor log² d, as much as the reproducing kernels; so does every condition that does not distinguish μ from its transpose or mirror image; testing the adjoint operator on 1_{Q_I}x loses exactly log d; in the bidisc the adjoint test on rectangles is not sufficient. Added to the literature: Blasco–Pott, J. Operator Theory 63 (2010); Hänninen, Israel J. Math. 219 (2017). A condition on μ itself is still not known.
- Our progress (verified, from `problems.yaml`): N010 — partial; see [sheet](problems/N010-characterize-the-measures-that-embed-analytic-ve/problem.pdf), `targets/operator-carleson-embedding-2/AUDIT.md`.

### P014-Q1: Is U(𝕋) large for Bessel systems with ∫|ψ_j| ≥ β?
- Statement: Suppose real ψ_j ∈ L²(𝕋) form a Bessel system with constant 1 and ∫_𝕋 |ψ_j| dμ ≥ β > 0 for all j. Does every positive sequence (a_j) with Σ a_j² = 1 admit F ∈ U(𝕋) (uniformly convergent Fourier series) with |∫ Fψ_j dμ| ≥ a_j for all j?
- Status: STILL OPEN.
- Evidence: No later work on the coefficient problem for U(𝕋), for H^∞, or for general "large" spaces was found.
  - The only relevant recent survey is W. Verreault, "Plank theorems and their applications: a survey", arXiv:2203.05540 (v2, 2025; Bull. London Math. Soc. 2025, DOI 10.1112/blms.70230). Its §5.3 discusses Bang's lemma and Nazarov's solution of the coefficient problem but none of the four P014 questions.
  - The citing works found concern plank problems, not largeness of function spaces.
- Most recent confirmation of openness: Verreault's survey (2025), §5.3, reports no progress on these questions. No explicit statement of openness was found.
- Best known results now (P014):
  - Such an F exists when Σ a_j²|log a_j|^γ < ∞ for some γ > 2 (via Kislyakov's correction theorem).
  - The full ℓ² case is known for L^p (2 ≤ p ≤ ∞) and C(T), and for U(𝕋) when the system is orthonormal with sup_j‖ψ_j‖_∞ < ∞.
- Searches done (all 2026-12-06):
  - OpenAlex search "The Bang solution of the coefficient problem" (63425, noise; first pages scanned); title_and_abstract.search "Bang coefficient problem Nazarov" (0).
  - arXiv ti:"plank theorems" (6); abs:"coefficient problem" AND abs:plank (0); abs:"coefficient problem" AND abs:"orthonormal system" (0).
  - WebSearch "Nazarov Bang solution coefficient problem U(T) large space" (5, paraphrased); "coefficient problem uniformly convergent Fourier series Bessel system Kislyakov correction" (5, paraphrased).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=Bang's argument needs a metric projection onto the unit ball of the target space, which is not explicit for U(𝕋), and the correction theorem loses |log a_j|^{γ/2};
  suggested angle=run Bang's functional with the L^∞ truncation and correct to U(𝕋) with a loss that is summable over dyadic blocks of (a_j).
- 2026-12-22 (project result, `targets/large-spaces-2/AUDIT.md`): status word unchanged, STILL OPEN. Asked for all β > 0, the question is equivalent to its version for finite systems with a bound C(β), and it has the same answer for U(𝕋) and for the space of functions with bounded partial sums. No bound for finite systems is known. Earlier positive cases of the project: `targets/u-large-bang/AUDIT.md`.
- 2026-12-22 (project result, `targets/coefficient-problem-u/AUDIT.md`; the line above is outdated): ANSWERED by this project: yes. For every Bessel system with ∫|ψ_j| ≥ β and all a_j ≥ 0 with Σa_j² ≤ 1 there is F ∈ U(𝕋) with |(F,ψ_j)| ≥ a_j for all j and ‖F‖_U ≤ C₀β⁻³ log(2/β); hostile audit and blind reconstruction VALID. No answer in the literature was found (searches of 22 December 2026). Open: the best power of β.
- Our progress (verified, from `problems.yaml`): N139 — answered; see [sheet](problems/N139-is-u-large-for-bessel-systems-with-j/problem.pdf), `targets/coefficient-problem-u/AUDIT.md`.

### P014-Q2: Is H^∞(𝔻) large in H²(𝔻)?
- Statement: Let ψ_j ∈ H² be a Bessel system with constant 1 and ‖ψ_j‖_{(H^∞)*} ≥ β > 0, and let (a_j) satisfy Σ a_j² = 1. Is there F ∈ H^∞ with |(F, ψ_j)_{H²}| ≥ a_j for all j?
- Status: STILL OPEN.
- Evidence: as for P014-Q1. No work on the coefficient problem in H^∞ for general Bessel systems was found.
- Most recent confirmation of openness: none beyond the absence of later work (Verreault's 2025 survey, §5.3).
- Best known results now: nothing specific to H^∞ beyond what P014 states.
- Searches done (all 2026-12-06): as for P014-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=there is no explicit nonlinear projection onto the H^∞ ball (for L^∞ it is truncation);
  suggested angle=replace truncation by analytic truncation, i.e. multiplication by the outer function with modulus min(1, 1/|F|), inside Bang's functional.
- Our progress (verified, from `problems.yaml`): N140 — answered; see [sheet](problems/N140-is-h-large-in-h/problem.pdf), `targets/hinf-large/AUDIT.md`.

### P014-Q3: Duality characterization of large spaces (believed false by the author)
- Statement: Let X ⊂ L²(T) with ‖·‖_2 ≤ ‖·‖_X, and let {ψ_j} be an orthonormal (or Bessel) system. Is "X is large" equivalent to the following: there is c > 0 such that for every (b_j) ≥ 0 with Σ b_j² = 1 there is f ∈ X, ‖f‖_X = 1, with Σ_j b_j|(f, ψ_j)| ≥ c?
- Status: STILL OPEN. The author believed it false, and no counterexample was found in the literature.
- Evidence: none found.
- Re-check of 2026-12-20 (`catalog/recheck/F.md`): still open. F. Lust-Piquard, J. Funct. Anal. 149 (1997) 352–376, DOI 10.1006/jfan.1997.3111 (Nazarov's reference [4]), last section: Example (c) restates the dual condition as ℓ² ⊂ E₀(X); Proposition 15 and her question (ii) (is N(g) = inf{‖f‖_X : |g| ≤ |f|} equivalent to a norm on finitely supported g) give the per-space form of the project's finite-dimensional question. She neither states nor settles the conjecture.
- Most recent confirmation of openness: none (no later work found).
- Best known results now: the forward implication is trivial. The converse holds in every case where largeness is known (P014).
- Searches done (all 2026-12-06): as for P014-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (finite-dimensional counterexample search); key difficulty=one needs spaces where the averaged dual condition holds uniformly but no single f handles all coordinates;
  suggested angle=search families of finite-dimensional normed spaces (ℓ^∞-sums, polytopal norms) numerically, using convex optimisation for the dual constant and combinatorial search for the coefficient constant.
- 2026-12-22 (project result, second pass, `targets/large-spaces-2/AUDIT.md`): status word unchanged, STILL OPEN. For complex scalars the conjecture is true if X = Y*, ψ_j ∈ Y and Y is 2-uniformly PL-convex (L^p, 2 ≤ p ≤ ∞, von Neumann algebras); for all X the dual condition gives largeness outside a set of indices of arbitrarily small mass; for homogeneous spaces on 𝕋 only the finite-dimensional core is left. For H^∞ and the disc algebra the conjecture holds by the answer to N140 (`targets/hinf-large/AUDIT.md`). Searches of 21–22 December 2026 (arXiv, Crossref, web, the list of works citing Ball's complex plank paper, one server for unrefereed preprints): no later work on the conjecture. Related, not cited before: K. M. Ball, Bull. London Math. Soc. 33 (2001), 433–442 (complex Hilbert spaces, best constant); W. J. Davis, D. J. H. Garling, N. Tomczak-Jaegermann, J. Funct. Anal. 55 (1984), 110–150.
- 2026-12-22 (project results; Theorem A of `targets/large-spaces-2/AUDIT.md`, and `targets/coefficient-problem-u/AUDIT.md`): status word unchanged, STILL OPEN. The conjecture is true for every Bessel system whose closed span in X* is isomorphic to a 2-uniformly PL-convex space (complex scalars), or to a subspace of L¹ or a 2-uniformly convex space (real scalars); so for all Bessel systems if X is C(T) or L^p, 2 ≤ p ≤ ∞, and for complex scalars if X is any C*-algebra. By the answer to P014-Q1 (N139) it is also true for X = U(𝕋) and all Bessel systems. Searches of 22 December 2026 (web; the works that cite Lust-Piquard 1997 and Davis–Garling–Tomczak-Jaegermann 1984): nothing on the conjecture.
- 2026-12-22 (project result; `targets/large-spaces-3/AUDIT.md`): status word unchanged, STILL OPEN. For every Banach space the conjecture is true up to a power of the logarithm: the dual condition with constant c gives solutions, with a uniform bound, for all 0 < a_j ≤ 1 with Σ a_j²(ln(e/a_j))^γ ≤ 1, γ > 2 + 4 log₂(1/c), and L(K) ≤ C(ln em)^{γ/2} in dimension m. Earlier results for every Banach space or for this class, now on the sheet: K. Ball, Invent. Math. 104 (1991), 535–543 (Σ a_j < ∞); Nazarov's Part 3, Proposition (X = U(𝕋), γ > 2). Searches of 22 December 2026 (arXiv, DataCite with Zenodo, two preprint servers, the works citing Lust-Piquard 1997 and Ball 1991, web): nothing on the conjecture.
- 2026-12-22 (project result; `targets/large-spaces-4/AUDIT.md`): status word unchanged, STILL OPEN. In finite dimension: if a symmetric convex body K in the Euclidean unit ball of ℝ^m satisfies the dual condition with the constant 1 − ε, ε small, then the coefficient problem is solvable in K with a norm bounded by an absolute constant as long as ln(em) ≤ exp(c₀/√ε), and with norm at most 1 + Cε^(1/8) if ln(em) ≤ exp(c₀ε^(−1/4)). The signs in the dual condition cannot be taken from a bounded list, even if the problem is solvable with norm 1. Open even for all bodies with one fixed dual constant c₁ < 1. No contribution to P014-Q4. Searches of 22 December 2026 (web; Nazarov's paper; Verreault's survey, arXiv:2203.05540): nothing on the conjecture.
- Our progress (verified, from `problems.yaml`): N141 — partial; see [sheet](problems/N141-duality-characterization-of-large-spaces-believe/problem.pdf), `targets/large-spaces-3/AUDIT.md`.

### P014-Q4: Is largeness determined by finite subsystems?
- Statement: Let X ↪ L²(T) be a Banach space and {ψ_j} an orthonormal system. Suppose there is C such that for every finite J and every (a_j)_{j∈J} with Σ a_j² = 1, some F ∈ X with ‖F‖_X ≤ C satisfies |(F, ψ_j)| ≥ a_j for j ∈ J. Must X be large for the whole system?
- Status: STILL OPEN.
- Evidence: none found in the literature. My remark: the answer is yes whenever the unit ball of X is closed in L² (e.g. L^p with 2 ≤ p ≤ ∞, or H^∞):
  - take F_N for J = {1, …, N}; since ‖F_N‖_2 ≤ C, a subsequence converges weakly in L²;
  - the limit F lies in the C-ball of X (a convex L²-closed set is weakly closed) and satisfies |(F, ψ_j)| ≥ a_j for every j;
  - so the question only concerns spaces such as C(T), U(𝕋) or the disc algebra, whose balls are not L²-closed. For C(T), P014 does it by hand.
- Most recent confirmation of openness: none (no later work found).
- Best known results now: yes for C(T) (P014), and for spaces with L²-closed unit balls (my remark above).
- Searches done (all 2026-12-06): as for P014-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=passing from the L²-closure of the ball (e.g. L^∞ for C(T)) back to X needs an approximation principle specific to X;
  suggested angle=adapt the C(T) argument of P014 (finite convex hulls of the truncation ball plus a weighted Bang functional) to U(𝕋) and the disc algebra; or build a counterexample in a space whose ball is L²-dense in a larger L²-closed ball but lacks a uniform approximation property.
- 2026-12-22 (project result, second pass, `targets/large-spaces-2/AUDIT.md`): status word unchanged, STILL OPEN. For homogeneous Banach spaces on 𝕋 finite largeness implies largeness if it is stable under small perturbations of the system; so a uniform constant for all finite Bessel systems with ∫|ψ_j| ≥ β′ gives largeness for all infinite ones with ∫|ψ_j| ≥ β > β′. For the disc algebra the answer is yes for all Bessel systems, by the answer to N140; for the characters it is yes in every homogeneous space (known argument, on the sheet). Open for a single general system, already for U(𝕋).
- 2026-12-22 (project results; Theorem A of `targets/large-spaces-2/AUDIT.md`, and `targets/coefficient-problem-u/AUDIT.md`; the last sentence of the line above is outdated): status word unchanged, STILL OPEN. The answer is yes if the closed span of the ψ_j in X* is of the kind described in the last line of P014-Q3; so for all Bessel systems if X is C(T) or a quotient of C(T), and for complex scalars if X is any C*-algebra. For X = U(𝕋) it is yes for all Bessel systems, by the answer to P014-Q1 (N139). Open for general spaces.
- 2026-12-22 (project result; `targets/large-spaces-3/AUDIT.md`): status word unchanged, STILL OPEN. For every Banach space the answer is yes up to a power of the logarithm: if all finite subsystems are solvable with norm at most C₀, the whole system is solvable for all 0 < a_j ≤ 1 with Σ a_j²(ln(e/a_j))^γ < ∞, γ > 2 + 4 log₂ C₀. It is yes without a loss if the finite largeness comes from uniformly bounded operators from duals of 2-uniformly PL-convex spaces (complex scalars), and false without Bessel's inequality (example in ℝ ⊕ c₀). Searches as for P014-Q3.
- Our progress (verified, from `problems.yaml`): N142 — partial; see [sheet](problems/N142-is-largeness-determined-by-finite-subsystems/problem.pdf), `targets/large-spaces-3/AUDIT.md`.

### P016-Q1: Busemann–Petty problem in ℝ^4
- Statement: If K, L ⊂ ℝ^4 are origin-symmetric convex bodies with vol_3(K ∩ ξ^⊥) ≤ vol_3(L ∩ ξ^⊥) for every unit vector ξ, must vol_4(K) ≤ vol_4(L)?
- Status: SOLVED (affirmative).
- Evidence:
  - G. Zhang, "A positive solution to the Busemann–Petty problem in R^4", Ann. of Math. (2) 149 (1999), 535–543, DOI 10.2307/120974, arXiv:math/9903205 (Zbl 0937.52004). The answer in ℝ^4 is yes.
  - R. J. Gardner, A. Koldobsky, Th. Schlumprecht, "An analytic solution to the Busemann–Petty problem on sections of convex bodies", Ann. of Math. (2) 149 (1999), 691–703, DOI 10.2307/120978, arXiv:math/9903200 (Zbl 0937.52003). A unified Fourier-analytic solution: affirmative for n ≤ 4, negative for n ≥ 5.
- Most recent confirmation of openness: not applicable.
- Best known results now: the problem is settled in every dimension (yes for n ≤ 4, no for n ≥ 5).
- Searches done (2026-12-06):
  - zbMATH `ti:"Busemann-Petty problem" py:1999`: 6.
  - arXiv `ti:"Busemann-Petty" AND (au:Zhang OR au:Koldobsky)`: 9.
  - OpenAlex title search "positive solution to the Busemann-Petty problem in R4": 10 (W2172026658, 245 citations).
  - OpenAlex DOI 10.2307/120978: W2006252618 (261 citations).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=drop from the open-problem list.

### P017 (note; no catalogued question): open remarks in the 1995 preprint of the complete Turán lemma on 𝕋
- Statement: Two remarks, made only in the preprint:
  - (i) An analogue of the theorem for exponential polynomials with real frequencies on an interval I and sets E close to I: ‖p‖_{L^q(I)} ≤ e^{A(n−1)φ(ε)}‖p‖_{L^q(E)} with φ(ε) → 0, where ε = μ(I ∖ E)/μ(I).
  - (ii) The case q > 2 with μ(𝕋 ∖ E) < log n/n on 𝕋.
- Status: UNCLEAR (not counted). The zbMATH review states no open problem. The two items are closing remarks of the 1995 preprint, which may not be in the published version.
- Evidence:
  - zbMATH 0991.42001 (read through the API) summarizes the theorem (q ∈ [0, 2], factor e^{A(n−1)μ(𝕋∖E)}) and mentions no open problem.
  - The preprint (dated 1995 on the author's preprint page) ends with:
    - "I have no idea how to get the good estimate for arbitrary exponential polynomials and sets E close to the whole interval I".
    - For q > 2 and μ(E) > 1 − log n/n: "I cannot prove as sharp estimates". The author does answer the bounded-constant question: one needs μ(𝕋 ∖ E) ≤ Const/n^{q/2} for 2 < q < ∞ and μ(𝕋 ∖ E) ≤ e^{−const n} for q = ∞.
  - My remark on (i): on intervals, a bound linear in ε is impossible. Frequencies tending to 0 give algebraic polynomials, and removing an end piece of relative length ε gives the ratio T_{n−1}((1+ε)/(1−ε)) ≈ ½e^{2(n−1)√ε}. So the right target is e^{A(n−1)√ε}, a Remez-type bound for exponential sums; I found no proof of it for complex coefficients.
- Most recent confirmation of openness: none (the citing works of P017 quote only the theorem on 𝕋 for q ≤ 2).
- Best known results now: on intervals, Nazarov's (Aμ(I)/μ(E))^{n−1} (P005), which tends to A^{n−1} rather than 1 as ε → 0. For q > 2, the threshold result quoted above.
- Searches done (all 2026-12-06):
  - zbMATH API, document 0991.42001 (1).
  - OpenAlex cites:W2115704532 (20; titles scanned).
  - Web-archive snapshots of the author's preprint page; preprint source read.
  - WebSearch "Remez type inequality exponential sums real frequencies exp(c n sqrt(epsilon))" (5, nothing relevant); one further WebSearch on the P017 title (paraphrased, 3).
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium for (i) in the form e^{A(n−1)√ε}; key difficulty=complex exponentials are not a Chebyshev system;
  suggested angle=combine Nazarov's argument on 𝕋 (q = 2) with periodization of I and the algebraic Remez extremal near the endpoints.

- Correction (2026-12-06, link check): Sartori's locators are Theorem 4.3 and Appendix A in arXiv:2101.06985 (latest version, 2022); the earlier 'Theorem 2.6 / Appendix B / Theorem B.1' did not match it.

### P018-Q1: solve the Bellman equation for the two-weight inequality (3.1)
- Statement: Find the true Bellman function B(u,v) of the inequality |I|^{-1} Σ_{J⊂I} |Δ_J u||Δ_J v||J| ≤ C⟨u⟩_I^{1/2}⟨v⟩_I^{1/2} under ⟨u⟩_J⟨v⟩_J ≤ 1, where Δ_J u = ⟨u⟩_{J+} − ⟨u⟩_{J−}, and with it the sharp constant (16 in P018).
- Status: SOLVED.
- Evidence: V. Vasyunin and A. Volberg, "The Bellman functions for a certain two-weight inequality: a case study", Algebra i Analiz 18 (2006), no. 2, 24–56; St. Petersburg Math. J. 18 (2007) 201–222, DOI 10.1090/S1061-0022-07-00953-3. Vasyunin's "Cincinnati lectures on Bellman functions", arXiv:1508.07668, §2, summarizes the result.
  - Setting: B(x;m,M) = sup |J|^{-1} Σ |(u,h_I)||(v,h_I)| under m² ≤ ⟨u⟩_I⟨v⟩_I ≤ M².
  - Result: "B(x;m,M) = 4M√(x1x2) − x1x2 + m² − 4mM".
  - In P018's normalization (m = 0, M = 1, and |Δ_I u||Δ_I v||I| = 4|(u,h_I)||(v,h_I)|) this is 16√(uv) − 4uv = 4(4√(uv) − uv), exactly NTV's supersolution.
- Most recent confirmation of openness: not applicable.
- Best known results now: exact Bellman function as above; the constant 16 is sharp, attained in the limit ⟨u⟩⟨v⟩ → 0.
- Searches done: WebSearch on the exact Bellman function with constant 16 (5 results; exact string not retained, see the shared log); OpenAlex "Bellman functions for a certain two-weight inequality case study" (top hit) and "Cincinnati lectures on Bellman functions"; citing works of P018 (104, all titles scanned). 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P018-Q2: is solvability of the (interpreted) Bellman equation necessary or sufficient?
- Statement: For dyadic Bellman problems, is solvability of a suitably interpreted Bellman equation (sup over α attained at α ≠ 0) necessary, or sufficient, for the estimate?
- Status: UNCLEAR (methodological; no fixed class of problems).
- Evidence (partial, for specific classes):
  - P. Ivanisvili, N. Osipov, D. Stolyarov, V. Vasyunin and P. Zatitskiy, "Bellman function for extremal problems in BMO", Trans. Amer. Math. Soc. 368 (2016) 3415–3468, DOI 10.1090/tran/6460. Minimal locally concave functions on parabolic strips, built from Monge–Ampère foliations.
  - D. Stolyarov and P. Zatitskiy, "Theory of locally concave functions and its applications to sharp estimates of integral functionals", Adv. Math. 291 (2016) 228–273, DOI 10.1016/j.aim.2015.11.048.
  - P. Ivanisvili, D. Stolyarov, V. Vasyunin and P. Zatitskiy, "Bellman functions on simple non-convex domains in the plane", arXiv:2305.03523, Mem. Eur. Math. Soc. (2026), DOI 10.4171/mems/30.
  - For these classes the true Bellman function is the minimal locally concave solution, characterized by a homogeneous Monge–Ampère equation. This gives necessity and sufficiency within the class, not in general.
- Most recent confirmation of openness: none found; no paper poses the general question.
- Best known results now: complete theory for "locally concave on a non-convex domain" problems (the BMO-type classes above).
- Searches done: citing works of P018 (104, all titles scanned); DOI lookups of the papers above. 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=no fixed problem class; suggested angle=none.
- Our progress (verified, from `problems.yaml`): N012 — answered; see [sheet](problems/N012-is-solvability-of-the-interpreted-bellman-equati/problem.pdf), `targets/bellman-equation-solvability/AUDIT.md`.

### P022-Q1: Bounding the Bang degree by the degree or by the Bernstein degree
- Statement: Bound the Bang degree 𝔫_f of a polynomial of degree d (in a suitable Denjoy–Carleman normalization) by a function of d. Likewise, bound the Bang degree of a function analytic and bounded in a neighbourhood G of [0, 1] by a function of its Bernstein degree 𝔅_f([0,1], G) = log(‖f‖_G/‖f‖_{[0,1]}).
- Status: UNCLEAR. The question is underspecified (the answer depends on the normalization), and its crude form has an elementary answer.
- Evidence:
  - A. Rainer, "Effective quasianalytic Remez inequalities on tame sets", arXiv:2606.08183 (2026):
    - uses a variant D_μ(b) of the Bang degree (Definition 2.5; Remark 2.7 compares it with the notion of [NSV04] = P022);
    - states: "The Bang degree is however not a generalization of the polynomial degree and the analogy between the two is limited" (Example 1.4, x^k/k!);
    - Appendix A treats the analytic weight.
  - A. Rainer, "Bézout bounds and rational points on quasianalytic graphs", arXiv:2610.21725 (2026), also uses the Bang degree. Neither paper bounds the Bang degree of polynomials by the degree.
  - My remarks:
    - (i) In a fixed class, f(x) = εx has degree 1 but 𝔫_f ≈ e^{e/r}log(1/ε) → ∞ (Cauchy class M_j = j!r^{−j}). So no bound by the degree alone exists unless ‖f‖ is normalized.
    - (ii) Normalize ‖f‖_G = 1, where G is the r-neighbourhood of [0, 1], and use M_j = j!r^{−j} (Cauchy estimates). Then the definition gives 𝔫_f < (𝔅_f + 2)e^{e/r}. For polynomials, 𝔅_P ≤ C_r·deg P (Bernstein–Walsh). So the crude question has a linear answer; only sharp constants remain, and these are not formulated.
- Most recent confirmation of openness: Rainer, arXiv:2606.08183 (2026), quoted above (the analogy is "limited").
- Best known results now: 𝔫_f < (𝔅_f + 2)e^{e/r} under the normalization in (ii) (my remark). Rainer's Appendix A gives explicit Bang degrees for the analytic weight.
- Searches done (all 2026-12-06):
  - OpenAlex cites:W1902737501 (P022; 34; titles scanned, which found Rainer 2026).
  - arXiv abs:"Bang degree" (2: Rainer arXiv:2606.08183 and arXiv:2610.21725).
  - WebSearch "Bang degree quasianalytic Remez inequality polynomial degree" (5, paraphrased).
- Attack assessment: precision=vague; tractability in a 2-day intense effort=medium (once a sharp version is formulated); key difficulty=the problem must first be made precise (class, normalization);
  suggested angle=fix the Cauchy-class normalization of (ii) and ask for the optimal K(r) in 𝔫_P ≤ K(r)·deg P, testing Chebyshev polynomials as extremals.
- Our progress (verified, from `problems.yaml`): N143 — answered; see [sheet](problems/N143-bounding-the-bang-degree-by-the-degree-or-by-the/problem.pdf), `targets/bang-degree/AUDIT.md`.

### P022-Q2: Calculus of the Bang degree
- Statement: Estimate 𝔫_{f+g}, 𝔫_{fg}, 𝔫_{f/g} and 𝔫_{f′} in terms of 𝔫_f and 𝔫_g, for f and g in a fixed (or modified) Denjoy–Carleman class.
- Status: UNCLEAR (vague, and the naive forms fail).
- Evidence:
  - Rainer, arXiv:2606.08183, Lemma 2.8: for the shifted weight μ_{+i} (the class of i-th derivatives), D_{μ+i}(b) = D_μ(e^{−i}b) − i. This is a bookkeeping rule, not a bound of 𝔫_{f′} by 𝔫_f.
  - My remark: no bound of 𝔫_{f′} by 𝔫_f alone exists. For f = ½ + εx (Cauchy class), 𝔫_f is bounded independently of ε while 𝔫_{f′} ≈ e^{e/r}log(1/(εr)) → ∞.
  - Similarly, f = x and g = −x + εx² have bounded Bang degrees while 𝔫_{f+g} → ∞.
- Most recent confirmation of openness: Rainer (2026) has only the shift rule above.
- Best known results now: the shift rule of Rainer's Lemma 2.8.
- Searches done (all 2026-12-06): as for P022-Q1.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=cancellation makes sums and derivatives uncontrollable without lower bounds on norms;
  suggested angle=formulate the calculus for normalized quantities (e.g. relative to ‖f‖_{[0,1]}), where the Remez-type inequality of P022 (Theorem B) controls cancellation.
- 2026-12-22 (project; hostile audit and blind reconstruction VALID): answered in the natural reading. Rules for products (regular classes), quotients (classes closed under division, denominators bounded away from 0), derivatives (both directions) and linear combinations (through the Wronskian); sheet N144, `targets/bang-degree-2/AUDIT.md`. Literature added: Novikov–Yakovenko, J. London Math. Soc. 56 (1997), Theorems 4, 4′, Lemmas 3, 4 (the rules for the Bernstein degree); Rainer, arXiv:2606.08183, Corollary 1.15 (inequality of Markov type). Literature status unchanged (UNCLEAR).
- Our progress (verified, from `problems.yaml`): N144 — answered; see [sheet](problems/N144-calculus-of-the-bang-degree/problem.pdf), `targets/bang-degree-2/AUDIT.md`.

### P022-Q3: Invariance of the Bang degree under real-analytic diffeomorphisms
- Statement: For a real-analytic diffeomorphism φ of [0, 1], is 𝔫_{f∘φ} ≤ C(φ)𝔫_f + C′(φ), with f∘φ taken in a suitably modified Denjoy–Carleman class?
- Status: UNCLEAR (the target class for f∘φ is not specified; no work found).
- Evidence: Closure of Denjoy–Carleman classes under analytic changes of variable is classical for log-convex weights, but no estimate of the Bang degree under composition was found. Rainer (2026) does not treat it.
- Most recent confirmation of openness: none.
- Best known results now: none.
- Searches done (all 2026-12-06): as for P022-Q1.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=medium once made precise (Faà di Bruno estimates); key difficulty=choosing the modified class so that both sides are comparable;
  suggested angle=use the Cauchy-class normalization of P022-Q1 (ii), where 𝔫 is comparable to 𝔅, and the Bernstein degree is quasi-invariant under analytic changes of variable (G ↦ φ(G)).
- 2026-12-22 (project; hostile audit and blind reconstruction VALID): answered in the natural reading. The Bang degree of f∘φ is always bounded in terms of that of f (class with K·max(A(j), j)); for all weights with M_(i+j)/(i+j)! ≥ (M_i/i!)(M_j/j!), and whenever A(j)/j is bounded or tends to ∞, a linear bound holds in some admissible class iff sup A(j)/j < ∞; for the other weights both cases occur, for every φ. Open: a criterion for them. Sheet N145, `targets/bang-degree-2/AUDIT.md`. Literature status unchanged (UNCLEAR).
- Our progress (verified, from `problems.yaml`): N145 — answered; see [sheet](problems/N145-invariance-of-the-bang-degree-under-real-analyti/problem.pdf), `targets/bang-degree-2/AUDIT.md`.

### P024-Q1: operators that almost intertwine two singular unitary operators
- Statement: For unitary U1, U2 with purely singular spectra, describe the bounded Z with ZU1 − U2Z compact (or of rank one); this is a "singular" substitute for wave operators.
- Status: PARTIALLY SOLVED, since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (open-ended research direction).
- Evidence (related, rank-one/Clark-model case):
  - C. Liaw and S. Treil, "Clark model in the general situation", J. Anal. Math. 130 (2016) 287–328, DOI 10.1007/s11854-016-0038-4.
  - Liaw and Treil, "Regularizations of general singular integral operators", Rev. Mat. Iberoam. 29 (2013) 53–74, DOI 10.4171/rmi/712.
  - Liaw and Treil, "Singular integrals, rank one perturbations and Clark model in general situation", in Harmonic analysis, partial differential equations, complex analysis, Banach spaces, and operator theory, Vol. 2 (2017) 85–132, DOI 10.1007/978-3-319-51593-9_4.
  - These describe rank-one perturbations of singular unitaries through two-weight Cauchy transforms, but do not classify almost intertwiners.
- Most recent confirmation of openness: none found.
- Best known results now: the rank-one Clark-model theory above.
- Searches done: OpenAlex "almost intertwine singular unitary operators rank one" (2786), "operators intertwining unitary operators modulo compact singular spectrum scattering" (476); OpenAlex full text "almost intertwines two singular unitary operators" (0); zbMATH "intertwin* singular unitary rank one perturbation" (2). 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=no precise target; suggested angle=none.
- 2026-12-22: status now PARTIALLY SOLVED (since 2026-12-21; the source fixes no target). Literature: rank one is understood (Kapustin 2005, 2010; Poltoratski 2000; Gamal' 2020; two-weight testing theorems); for every finite rank there is the regularization criterion of V. Kapustin, Publ. Inst. Math. (Beograd) 97 (2015), Theorem 1.1. Ours (sheet N013; `targets/almost-intertwiners-rank-r/AUDIT.md`, `targets/singular-almost-intertwiners/AUDIT.md`): if ZU1 − U2Z is compact, Z is a multiple of the overlap of reducing subspaces of two unitary operators whose difference is compact and has the same rank; an exact criterion for the existence of Z with a given commutator of finite rank by means of one analytic matrix function; Kapustin's conjecture on averaged wave operators is false for every rank ≥ 3, also for Z = I. Open: testing conditions for rank ≥ 2.
- 2026-12-22 (08:31 PT): status unchanged (PARTIALLY SOLVED). Ours (sheet N013, Part C; `targets/averaged-wave-operators-2/AUDIT.md`): the two questions on averaged wave operators that Part B had left open are answered. For U = multiplication by z on L²(μ) the averages of the past and of the future are asymptotically equal for every bounded Z if and only if μ(B(x,2r))/μ(B(x,r)) → 1 in μ-measure as r → 0 (commutators of rank ≤ 5 are enough to test this; rank ≤ 3 by a proof that two further readers have checked, without a blind reconstruction); there are singular measures without atoms of both kinds. For every rank ≥ 3 both averaged wave operators can exist and be different. Literature added to the sheet: V. V. Kapustin, St. Petersburg Math. J. 24 (2013), 743–757, Theorem 4.4; J. A. Cima, W. T. Ross, W. R. Wogen, Oper. Matrices 2 (2008), 357–369, Theorem 1.18; D. Sarason, Oper. Matrices 1 (2007), 491–526, Section 12. Open: testing conditions for rank ≥ 2; for which measures the two limits can differ; the question of Bessonov and Kapustin (arXiv:1504.03820, p. 4) on kernels that are symmetric up to a multiplier.
- 2026-12-22 (12:08 PT): credit on sheet N013; status unchanged. C. Liaw, E. Saksman, S. Treil, "Analysis of the singular spectrum for general perturbations", arXiv:2608.22563v1 (23 August 2026, 57 pp., unrefereed), Theorem 8.2 and Remark 8.3: vector mutual singularity of the singular parts of the spectral measures for all trace class perturbations of a self-adjoint operator (before: finite rank). Statement read at the source, proof not checked. It concerns the case X = I and does not touch the open part (conditions that can be tested for commutators of rank ≥ 2).
- Our progress (verified, from `problems.yaml`): N013 — partial; see [sheet](problems/N013-operators-that-almost-intertwine-two-singular-un/problem.pdf), `targets/averaged-wave-operators-2/AUDIT.md`.

### P024-Q2: the NTV conjecture for the two-weight Hilbert transform (background)
- Statement: H(·σ): L²(σ) → L²(w) is bounded if and only if the Poisson-A_2 condition and the two Sawyer-type testing conditions hold.
- Status: SOLVED.
- Evidence:
  - M. Lacey, E. Sawyer, C.-Y. Shen and I. Uriarte-Tuero, "Two-weight inequality for the Hilbert transform: a real variable characterization, I", Duke Math. J. 163 (2014) 2795–2820, DOI 10.1215/00127094-2826690, arXiv:1201.4319.
  - M. Lacey, "Two-weight inequality for the Hilbert transform: a real variable characterization, II", Duke Math. J. 163 (2014) 2821–2840, DOI 10.1215/00127094-2826799, arXiv:1301.4663.
  - T. Hytönen, "The two-weight inequality for the Hilbert transform with general measures", Proc. Lond. Math. Soc. 117 (2018) 483–526, DOI 10.1112/plms.12136, arXiv:1312.0843 (common point masses allowed).
- Most recent confirmation of openness: not applicable.
- Best known results now: the full characterization for p = 2. For p ≠ 2 the T1 theorem fails (Alexis–Sawyer–Uriarte-Tuero 2025).
- Searches done: citing works of P011 (273) and DOI lookups; see also `catalog/attributed/ntv-two-weight-hilbert-t1.md`. 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=none left; suggested angle=none.

### P025-Q1: Milman's question on ψ₂-directions
- Statement: Is there a universal constant C such that every isotropic convex body K ⊂ R^n (volume 1) has a direction θ ∈ S^{n−1} with ‖⟨·,θ⟩‖_{ψ₂(K)} ≤ C?
- Status: SOLVED
- Evidence:
  - B. Letwin, D. Mikulincer, "Dimension-free Gaussian tail estimates for linear functionals on convex bodies", arXiv:2605.10939 (May 2026). Every centered convex body K ⊂ R^n of volume 1 admits an orthonormal set Θ with |Θ| ≥ 9n/10 such that c√p‖⟨·,v⟩‖₂ ≤ ‖⟨·,v⟩‖_p ≤ C√p‖⟨·,v⟩‖₂ for all v ∈ Θ and p ≥ 1, so ‖⟨·,v⟩‖_{ψ₂} ≤ C′‖⟨·,v⟩‖₂.
  - For isotropic K, ‖⟨·,v⟩‖₂ = L_K ≤ C by B. Klartag, J. Lehec, "Affirmative resolution of Bourgain's slicing problem using Guan's bound", Geom. Funct. Anal. 35 (2025) 1147–1168, DOI 10.1007/s00039-025-00718-w. Hence ‖⟨·,v⟩‖_{ψ₂} ≤ C″ for at least 9n/10 orthonormal directions.
  - Second proof, through the subgaussian body Ψ₂(K): A. Giannopoulos, M. Pafis, N. Tziotziou, arXiv:2608.10241 (Aug 2026), who write "Very recently, Letwin and Mikulincer answered Milman's question affirmatively."
  - "Most directions" in measure is false (the ℓ₁^n example in P025), so the 9n/10-orthonormal form is the right strong version.
- Most recent confirmation of openness: n/a.
- Best known results now: a ψ₂-constant ≤ C holds for at least 9n/10 orthonormal directions (LM). Earlier bounds: polylog(n) (Klartag 2007), slightly better (Giannopoulos–Pajor–Paouris 2007), O(√log n) (Giannopoulos–Paouris–Valettas 2011/12).
- Searches done (2026-12-06):
  - arXiv API: abs:"subgaussian directions" (1: 2608.10241); abs:"sub-gaussian directions" (0); abs:"psi_2" AND abs:isotropic AND abs:direction (0); abs:"psi_2" AND abs:"convex body" AND abs:"linear functionals" (0).
  - OpenAlex: title search found LM (W7160938414); cites:W7160938414 (2 hits, including 2608.10241).
  - Read the introduction of the 2608.10241 source.
  - MathOverflow/MSE "subgaussian direction convex body" (0/0).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.

### P026-Q1: Level sets of logarithmic potentials and the "ideal" bound |E|^c
- Statement: Let u = ∫ log|z − ζ| dμ(ζ) + const with μ ≥ 0 compactly supported and μ(ℂ) ≤ 1, u ≤ 0 on [0, 1], and u ≤ −δ on E ⊂ [0, 1]. Is |{x ∈ [0, 1] : u(x) ≤ −cδ}| ≥ |E|^c for 0 < c < 1? In corrected form: is it ≥ κ(c)|E|^c with κ(c) > 0?
- Status: STILL OPEN for the corrected form. The literal "ideal" bound |E|^c is false (my remark below).
- Evidence:
  - My remark, a counterexample to the literal bound: u(x) = ½log(4x(1−x)) = ½log|P| with P(x) = 4x(1 − x) (masses ½ at 0 and 1, max_{[0,1]} u = 0).
    - |{u ≤ −δ}| = (e^{−2δ}/2)(1 + o(1)) and |{u ≤ −cδ}| = (e^{−2cδ}/2)(1 + o(1)).
    - So |{u ≤ −cδ}|/|{u ≤ −δ}|^c → 2^{c−1} < 1 as δ → ∞. mpmath gives 0.7071 for c = ½ and δ = 12.
  - Unequal masses make it worse (my check). Masses m ∈ (½, 1) at 0 and 1 − m at 1 give the limit e^{−H(m)(1−c)/m}, where H(m) is the binary entropy. For c = ½, mpmath gives 0.518 (m = 0.52, δ = 60), and 0.488 when the second mass is moved to 0.83 (m = 0.52, δ = 60). So κ(½) ≤ 0.49.
  - P026 itself expects |E|^{c+ε} from its polynomial comparison lemma. No later work on this problem was found: OpenAlex lists 4 citing works of P026, none about level sets of potentials.
- Most recent confirmation of openness: none found.
- Best known results now:
  - For u = (1/n)log|P| with ‖P‖_{[−1,1]} = 1: |𝓔_P(tδ)| ≥ |𝓔_P(δ)|^{t+γ} once |𝓔_P(δ)| is small (P026 comparison lemma).
  - The literal |E|^c fails at least by the constant factors above.
- Searches done (all 2026-12-06):
  - OpenAlex cites:W1784963091 (P026; 4).
  - arXiv abs:"logarithmic potential" AND abs:"sublevel" (0); abs:Remez AND abs:subharmonic (0).
  - WebSearch "sublevel sets logarithmic potential length lower bound |E|^c Remez potential" (4, paraphrased).
- Attack assessment: precision=precise (in the corrected form ≥ κ(c)|E|^c); tractability in a 2-day intense effort=medium; key difficulty=the deepest part of the sublevel set can sit near an atom whose background potential is raised by the other masses, so the loss must be controlled over all scales;
  suggested angle=reduce to finitely many atoms and use the two-constants theorem locally: a dip of depth (1−c)δ inside {u ≤ −cδ} forces local mass m with (1−c)δ ≤ m·log(C|{u ≤ −cδ}|/|{u ≤ −δ}|). Bound the background offset by the entropy-type quantity seen in the examples, and first run a numerical search for configurations with ratio → 0.
- Our progress (verified, from `problems.yaml`): N146 — answered; see [sheet](problems/N146-level-sets-of-logarithmic-potentials-and-the-ide/problem.pdf), `targets/mini-observations/AUDIT.md`.

### P026-Q2: Disc version with capacity
- Statement: For u as in P026-Q1, with u ≤ 0 on 𝔻 and u ≤ −δ on E ⊂ 𝔻, is cap{z ∈ 𝔻 : u(z) ≤ −cδ} ≥ (cap E)^c, or a similar power bound?
- Status: UNCLEAR (vague: "or a similar power bound").
- Evidence: No literature was found. My remark: without the restriction to 𝔻 the ideal bound holds for finitely many atoms.
  - Write u = U_μ − M with m = μ(ℂ) and μ finite atomic. Then (u + t)/m is the Green function of the complement of {z ∈ ℂ : u ≤ −t}, so cap{u ≤ −t} = e^{(M−t)/m} exactly.
  - M ≥ max_𝔻 U_μ ≥ ∫ log⁺|ζ| dμ ≥ 0, by Jensen's formula on the unit circle.
  - Hence cap{u ≤ −cδ} = e^{(M−cδ)/m} ≥ e^{c(M−δ)/m} ≥ (cap E)^c.
  - The open part is therefore the truncation to 𝔻 (sublevel sets near atoms on or close to ∂𝔻) and the passage to non-atomic μ.
- Most recent confirmation of openness: none.
- Best known results now: the untruncated atomic case above (my remark).
- Searches done (all 2026-12-06): as for P026-Q1.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=medium (the capacity version is much closer to exact formulas than P026-Q1); key difficulty=truncation to 𝔻 destroys the exact lemniscate formula;
  suggested angle=prove the truncated version up to a constant factor, using half-disc comparison near boundary atoms.
- Update (2026-12-21 23:37 PT): solved by this project in the precise form (logarithmic potentials, δ ≥ δ₀, small cap E): cap{z ∈ 𝔻 : u ≤ −cδ} ≥ k (cap E)^c min{1, δ/log(1/cap E)}^{1−c} with an absolute constant k, hence ≥ (cap E)^{c+ε}; the exact order is known, and the ideal bound (cap E)^c is false even up to constants. Sheet N147, `targets/disc-capacity-2/AUDIT.md`. No answer in the literature was found; status word unchanged (UNCLEAR).
- Our progress (verified, from `problems.yaml`): N147 — answered; see [sheet](problems/N147-disc-version-with-capacity/problem.pdf), `targets/disc-capacity-2/AUDIT.md`.

### P026-Q3: Constructive proof and sharp quantitative form of Beurling's theorem
- Statement: Give a proof by constructive function theory of Beurling's theorem (the Bernstein class 𝓕_{e_n} = {f ∈ C[−1, 1] : E_n(f) ≤ e_n} ∖ {0} contains no function vanishing on a set of positive measure if and only if Σ log⁻(e_n)/n² = ∞), together with a quantitative version "in a sharp form".
- Status: UNCLEAR (programmatic; "sharp form" is unspecified).
- Evidence: Rainer's 2026 papers (arXiv:2606.08183, arXiv:2610.21725) give effective Remez inequalities for quasianalytic Denjoy–Carleman classes, not for Bernstein classes 𝓕_{e_n}. No constructive proof of Beurling's theorem was found.
- Most recent confirmation of openness: none.
- Best known results now: P026 Theorem A (very lacunary sequences); Beurling's qualitative theorem.
- Searches done (all 2026-12-06):
  - OpenAlex cites:W1784963091 (4).
  - arXiv abs:"Bernstein classes" AND abs:quasianalytic (2: P022 and P026 themselves, arXiv:math/0208233 and arXiv:math/0301217).
  - WebSearch "constructive proof Beurling quasianalyticity theorem best approximation E_n(f) Bernstein class" (5, paraphrased).
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=there is no explicit target inequality;
  suggested angle=take as sharp target a Remez inequality for 𝓕_{e_n} whose exponent is governed by Σ_{n≤N} log⁻(e_n)/n², and test it on lacunary examples.
- Our progress (verified, from `problems.yaml`): N148 — answered; see [sheet](problems/N148-constructive-proof-and-sharp-quantitative-form-o/problem.pdf), `targets/beurling-sharp/AUDIT.md`.

### P027-Q1: (1.3) without unconditionality
- Statement: Are there universal t₀, c > 0 such that every isotropic convex body K ⊂ R^n of volume 1 satisfies vol_n{x ∈ K : |x| ≥ t√n} ≤ e^{−ct√n} for all t ≥ t₀?
- Status: SOLVED
- Evidence:
  - G. Paouris, "Concentration of mass on convex bodies", Geom. Funct. Anal. 16 (2006) 1021–1049, DOI 10.1007/s00039-006-0584-5: vol{x ∈ K : |x| ≥ c₁t√n·L_K} ≤ e^{−t√n} for t ≥ 1, for every isotropic K.
  - With L_K ≤ C (Klartag–Lehec, GAFA 2025, DOI 10.1007/s00039-025-00718-w), this gives (1.3) with t₀ = c₁C and c = 1/(c₁C).
  - Conversely, (1.3) forces L_K = O(1), since |x| concentrates around √n·L_K. So (1.3) is exactly "Paouris + slicing". Unconditionality was needed in 2003 only because L_K = O(1) was then known only for unconditional bodies (Bourgain). This derivation is mine and standard.
  - Gardner's "Geometric Tomography" corrections and update, Version 3.0 (Sep 14, 2026), also refers to "the slicing problem, Problem 8.3—solved in 2024".
- Most recent confirmation of openness: n/a.
- Best known results now: (1.3) holds for all isotropic convex bodies, and more generally for isotropic log-concave measures.
- Searches done (2026-12-06):
  - arXiv API: abs:"Paouris" AND abs:"isotropic constant" AND abs:"Euclidean norm" (0).
  - OpenAlex title searches for Klartag–Lehec (GAFA 2025) and Paouris (GAFA 2006).
  - Gardner's update V3.0.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.

### P028-Q1: Jacobi counterpart of Simon's higher-order Szegő conjecture via ⟨A(J₀)dj, dj⟩
- Statement: For two-sided Jacobi matrices J = J₀ + dJ (J₀ = S + S*) and a nonnegative polynomial A, characterize the finiteness of the generalized (NPVY / Killip–Simon type) sum-rule functional by the quadratic condition ⟨A(J₀)dj, dj⟩ < ∞ together with suitable ℓ^p conditions on dj. This would be a Jacobi analogue of Simon's conjecture for OPUC.
- Status: PARTIALLY SOLVED, since 2026-12-21; see the last lines of this block. Earlier: UNCLEAR (the question is vague, and the OPUC conjecture it imitates is false in general; no Jacobi-matrix characterization of this quadratic-form type had been found).
- Evidence:
  - Simon's OPUC conjecture was disproved by M. Lukic, "On a conjecture for higher-order Szegő theorems", Constr. Approx. 38 (2013), arXiv:1210.6953. The counterexample has critical points {0, π} with multiplicities (2, 1) and α_n = (1+(−1)^n)/(3(n+1)^{1/4}). Lukic replaced it with a decomposition conjecture.
  - Lukic 2013, verbatim: "Necessary and sufficient conditions … have been proved by Denisov–Kupin, following work of Nazarov–Peherstorfer–Volberg–Yuditskii for Jacobi matrices. However, these conditions are in a more complicated form which hasn't been successfully related to conditions such as those discussed here. For Jacobi matrices, analogs of the cases Σm_k=1,2 have been proved by Laptev–Naboko–Safronov and Kupin."
  - Partial results on Lukic's conjecture, all for OPUC only:
    - Lukic, Constr. Approx. 44 (2016), arXiv:1310.6712, single critical point: if (S−1)α ∈ ℓ², then ∫(1−cos θ)^m log w > −∞ ⇔ α ∈ ℓ^{2m+2}.
    - Breuer–Simon–Zeitouni, Duke Math. J. 167 (2018) 2857–2902, arXiv:1703.00653: half of the (2,1) case under a-priori assumptions, via large-deviation sum rules. They add: "we believe our sum rules are the same as those of Denisov–Kupin obtained using the method of Nazarov et al."
    - J. Yan, Constr. Approx. (2018), arXiv:1706.07925: one direction of Lukic's conjecture for a single critical point of any order.
    - Z. Du, arXiv:2312.01323 (2023).
    - D. Piao, arXiv:2604.23032 and arXiv:2605.06722 (2026, unrefereed): the necessity direction for one critical point, all m.
  - Jacobi side:
    - Laptev–Naboko–Safronov (CMP 2003) and Kupin (C. R. Acad. Sci. Paris 2003; J. Funct. Anal. 2005) give sufficient conditions, e.g. a−1, b ∈ ℓ^{m+1} with ∂a, ∂b ∈ ℓ², for weights of the type (4−x²)^{m−1/2}.
    - Gamboa–Nagel–Rouault, J. Funct. Anal. 2021, arXiv:2004.13566, re-derive sum rules by large deviations.
    - Neither gives a ⟨A(J₀)dj, dj⟩ characterization.
- Most recent confirmation of openness: Piao, arXiv:2605.06722 (2026), works only in the OPUC setting and calls the Jacobi works (NPVY, Kupin, Laptev–Naboko–Safronov) "an important parallel perspective". No paper relates the NPVY / Denisov–Kupin conditions to a quadratic form, as the Lukic 2013 quote above says.
- Best known results now:
  - OPUC: Lukic's conjecture is known for one critical point. Sufficiency is due to Lukic 2016 and Yan 2018 (under hypotheses); necessity is claimed by Piao 2026 (preprint). The (2,1) case is half-known (Breuer–Simon–Zeitouni).
  - Jacobi: only the analogues of Σm_k = 1, 2 (Killip–Simon, Laptev–Naboko–Safronov, Kupin), plus the implicit NPVY / Denisov–Kupin criteria.
- Searches done:
  - OpenAlex citing works: W2126009529 (NPVY IMRN 2005), 21; W2063068296 (Laptev–Naboko–Safronov), 44; W2035127178 (Kupin JFA 2005), 18; W1832313199 (Kupin 2003), 23.
  - OpenAlex title searches (noise only): "On new relations between spectral properties of Jacobi matrices and their coefficients" (10692); "Spectral properties of Jacobi matrices and sum rules of special form" (8225); "Szego's theorem and its descendants…" (50).
  - arXiv: `all:"higher order Szego"` (4); `all:"higher-order Szego"` (4); `all:"sum rules" AND all:Jacobi AND all:"higher order"` (0); `abs:"sum rule" AND abs:Jacobi` (16).
  - WebSearch ×2 (paraphrased: "Simon higher order Szegő conjecture Jacobi matrices quadratic form sum rules"; "Lukic conjecture higher-order Szegő theorems resolved").
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=there is no well-defined target, because the OPUC model statement is false and a correct Jacobi version would need a Lukic-type decomposition at the band edges ±2; suggested angle=first formulate the Jacobi analogue of Lukic's decomposition conjecture for a single band edge (A = (2−x)^m-type), then test it with the Breuer–Simon–Zeitouni large-deviation sum rules.
- Update 2026-12-22 (literature status PARTIALLY SOLVED since 2026-12-21: A = U_l², Theorem 6.4 of the source; A = (4−x²)², S. Kupin, Proc. Amer. Math. Soc. 132 (2004), Theorem 0.1). Results of this project, partial (sheet N149; `targets/jacobi-simon-counterpart/AUDIT.md`, `targets/jacobi-simon-counterpart-2/AUDIT.md`): if all zeros of A in [−2,2] are double, Λ_A(J) < ∞ ⇔ (r2) and dj ∈ ℓ⁴; for an interior zero of multiplicity ≥ 4 (one exceptional configuration apart) no condition "(r2) and dj ∈ ℓ^r" is a characterization; if the first differences of p_n, q_n are in ℓ², Λ_A(J) < ∞ ⇔ 2(p_n−1)±q_n ∈ ℓ^{μ(±2)+2}, μ the multiplicity; for bounded variation modulo a period an exact condition through the gaps of the local periodic matrices. Added to the references: Kupin, J. Funct. Anal. 227 (2005), Theorem 3 and Corollary 4 (sufficiency for A = (4−x²)^{2k} and differences in ℓ²; by Section 6.2 necessary and sufficient conditions were not known); Z. Du, arXiv:2312.01323, Theorem 4.19 (circle, multiplicities (2,1), equivalence if α ∈ ℓ⁶ and (S²−1)α ∈ ℓ³). A search on 2026-12-22 (arXiv, web, works citing the source, Kupin 2005, Lukic 2016 and Breuer–Simon–Zeitouni) found nothing new on the Jacobi side. Open: general J when A has a zero of multiplicity ≥ 4 in [−2,2].
- Update 2026-12-22, 02:17 PT (literature status unchanged, PARTIALLY SOLVED). New results of this project (sheet N149, Theorems 8 and 9; `targets/jacobi-simon-counterpart-2/AUDIT.md`): if 0 is the only zero of A in [−2,2] and has multiplicity 4, then for all J in the class Λ_A(J) < ∞ ⇔ p_n−1, q_n ∈ ℓ⁶, q_{n−1}+2q_n+q_{n+1} ∈ ℓ², p_n+2p_{n+1}+p_{n+2}−4+½q_n² ∈ ℓ²; on the circle, for the critical points 0, π with multiplicities 2, 1 and complex Verblunsky coefficients, Lukic's conditions are necessary and sufficient (sufficiency for real coefficients: Breuer–Simon–Zeitouni 2018, Theorem 9.1). Not found in the literature (third search of the day). Open: general J for all other A with a zero of multiplicity ≥ 4 in [−2,2].
- Update 2026-12-22, 05:56 PT (literature status unchanged, PARTIALLY SOLVED). New results of this project (sheet N149, Theorems 10 and 11; `targets/jacobi-simon-counterpart-3/AUDIT.md`): the analogue of Lukic's modified conjecture for matrices with spectrum [−2,2] is false in both directions, for example for A = (x−√2)⁶ and for A = (2−x)²(x−1)⁴; so on the circle Lukic's condition is not necessary either, also for real coefficients (that it is not sufficient: J. Yan, arXiv:2607.26419, July 2026, unrefereed, multiplicities (3,3); Lukic himself had doubted the conjecture). If the zeros of A in (−2,2) have multiplicity ≤ 6 and those at ±2 multiplicity ≤ 2, then for Verblunsky coefficients of bounded variation modulo a period the exact condition is Lukic's decomposition with one explicit cubic term added. Not found in the literature (three searches on this day). Open: general J for all other A with a zero of multiplicity ≥ 4 in [−2,2].
- Update 2026-12-22, 09:45 PT (literature status unchanged, PARTIALLY SOLVED). New results of this project (sheet N149, Theorems 12–14; `targets/jacobi-higher-order-general/AUDIT.md`): if A(±2) ≠ 0 and all zeros of A in (−2,2) have multiplicity 2 or 4, then for ALL J in the class Λ_A(J) < ∞ ⇔ dj ∈ ℓ⁶, b_A(S)(dj−B(dj)) ∈ ℓ², b_2(S)(dj−B(dj)) ∈ ℓ⁴ with an explicit quadratic expression B of finite range (this contains Theorem 8); on the circle, Lukic's modified form of Simon's conjecture is true whenever all critical points have multiplicity ≤ 2, for complex Verblunsky coefficients (this contains Theorems 4 and 9; it is false in general if multiplicity 3 is allowed: J. Yan, arXiv:2607.26419, and Theorem 10); a two-sided estimate for block Jacobi matrices with the weight x⁴. Not found in the literature (four searches of the day; special cases: Simon–Zlatoš 2005, Golinskii–Zlatoš 2007, Breuer–Simon–Zeitouni 2018, Z. Du arXiv:2312.01323). Open: all J if A has a zero of multiplicity ≥ 6 in (−2,2), or a zero of multiplicity ≥ 4 in [−2,2] and A(2)A(−2) = 0; on the circle the right condition for multiplicities ≥ 3.
- Update 2026-12-22, 12:27 PT (literature status unchanged, PARTIALLY SOLVED). New result of this project (sheet N149, Theorem 15; `targets/jacobi-higher-order-general/AUDIT.md`): if A(±2) ≠ 0 and the zeros of A in (−2, 2) have arbitrary multiplicities, there is an exact condition for all J with dj ∈ ℓ⁶: the quadratic condition for dj − Q(dj), Q an explicit quadratic expression of finite range, and one condition in ℓ⁴ if there are double zeros. On the circle Lukic's modified conjecture is true for all multiplicities if α ∈ ℓ⁶, and ℓ⁶ cannot be replaced by ⋂_{p>6} ℓ^p. Known before under additional assumptions on differences of α (Lukic 2013, Theorem 1.3; Z. Du, arXiv:2312.01323, Theorems 4.19, 4.52, 5.9, 5.12). Open: zeros of multiplicity ≥ 6 in (−2, 2) for dj ∉ ℓ⁶, and weights with a zero at ±2 and some zero of multiplicity ≥ 4.
- Our progress (verified, from `problems.yaml`): N149 — partial; see [sheet](problems/N149-jacobi-counterpart-of-simon-s-higher-order-szeg/problem.pdf), `targets/jacobi-higher-order-general/AUDIT.md`.

### P030-Q1: Principal values for general CZOs on nonhomogeneous spaces
- Statement: if \(\mu(B(x,r))\le r^d\) on \(\mathbb R^N\) and a \(d\)-dimensional CZ kernel has uniformly \(L^2(\mu)\)-bounded truncations, must \(\lim_{\varepsilon\to0}T_\varepsilon f\) exist \(\mu\)-a.e. for every \(f\in L^2(\mu)\)? Variants ask the same for odd or convolution kernels.
- Status: SOLVED (negative, even for an odd smooth convolution kernel in \(\mathbb C\)).
- Evidence:
  - Jaye–Nazarov, "Three revolutions in the kernel are worse than one", IMRN 2018, doi 10.1093/imrn/rnx101, arXiv:1307.3678 (= P094), Thm 1.1 and §8. For \(K(z)=\bar z/z^2\) there is a purely unrectifiable probability measure with \(\mu(B(z,r))\le Cr\) and \(\mathcal H^1(\operatorname{supp}\mu)<\infty\). Its \(T_\mu\) is bounded on \(L^2(\mu)\), yet \(T_\mu(1)\) fails to exist as a principal value \(\mu\)-a.e.
  - Analogues:
    - Mateu–Prat, Ann. Fenn. Math. 46 (2021), doi 10.5186/aasfm.2021.4613: codimension 1 in \(\mathbb R^d\).
    - Jaye–Vempati, PAMS 2024, doi 10.1090/proc/16994, arXiv:2210.09522: even kernels in codimension 2, with PV failing a.e.
- Most recent confirmation of openness: not applicable as posed. The natural remnant is the \(m\)-Riesz kernel with \(1<m<d-1\) and general measures.
  - Mattila (arXiv:2112.00540, CUP 2023): "But we only know this going through rectifiability. It would be interesting to have a direct proof, or any proof when \(1<m<n-1\)."
  - The unrefereed 2026 preprint (§8; see P082-Q1) claims PV existence only for AD-regular \(\mu\).
- Best known results now:
  - Positive results: the Cauchy kernel for general measures (Tolsa, J. Reine Angew. Math. 1998), and the \(m\)-Riesz kernels with \(m=1\) or \(m=d-1\) for \(\mu=\mathcal H^m|_E\), \(\mathcal H^m(E)<\infty\) (via rectifiability).
  - Converse direction, for all \(n\): PV existence implies rectifiability (Tolsa, JFA; restated in Tolsa ICM 2026).
- Searches done: OpenAlex citing P030 (368, titles keyword-filtered); arXiv `ti:"principal value" AND abs:"non-homogeneous"` (0), `abs:"principal values" AND abs:"Calderon-Zygmund" AND abs:measure` (0), `abs:"principal value" AND abs:"singular integral" AND abs:"odd kernel"` (1), `au:Jaye AND au:Merchan` (3); zbMATH "principal values Calderon-Zygmund nonhomogeneous" (1), "purely unrectifiable singular integral bounded" (9); WebSearch (principal values / CZO / non-homogeneous / counterexample); 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (closed); key difficulty=the Riesz remnant is as hard as rectifiability in codimension > 1; suggested angle=none.

### P030-Q2: Mutual (non-)implications between four weak-boundedness conditions
- Statement: for CZ kernels and measures with \(\mu(B(x,r))\le r^d\), decide all implications and non-implications among four conditions. (W1) is \(|\langle T\chi_Q,\chi_Q\rangle|\le C\mu(AQ)\); (W2) is the dilated cross version with \(\chi_{aQ},\chi_Q\); (W3) and (W4) are the analogues with balls.
- Status: STILL OPEN (low confidence and low interest: no later paper addresses it).
- Evidence: later nonhomogeneous T1/Tb theory (NTV, Tolsa's monograph) fixes one weak-boundedness formulation; no comparison of these four variants was located. The source itself says no counterexamples were constructed.
- Most recent confirmation of openness: none beyond the source paper (NTV, "The Tb-theorem on non-homogeneous spaces", Acta Math. 190 (2003), no. 2, 151–239, DOI 10.1007/BF02392690, §0.3.3, p. 167); no 2023–2026 paper mentions the question.
- Best known results now: none specific.
- Searches done: OpenAlex citing P030 (368, titles keyword-filtered for "weak boundedness"); OpenAlex full text "weak boundedness property" (189, first 100 titles scanned, nothing relevant); WebSearch "weak boundedness property cubes balls non-doubling measure counterexample Calderón–Zygmund" (nothing relevant); 2026-12-06.
- Attack assessment: precision=precise; tractability=medium; key difficulty=little interest, and possibly folklore; suggested angle=build non-doubling measures concentrated near cube faces versus spheres to separate the cube and ball conditions.
- Our progress (verified, from `problems.yaml`): N036 — answered; see [sheet](problems/N036-mutual-non-implications-between-four-weak-bounde/problem.pdf), `targets/weak-boundedness/AUDIT.md`.

### P031-Q1: $\kappa(\rho)\to1$ as $\rho\to0$ in coarse equidistribution of the argument
- Statement: For every $\varepsilon>0$ there is $\rho_0>0$ such that every entire $f$ of order $\rho\in(0,\rho_0)$ has arbitrarily large $r$ with $\operatorname{Area}(f^{-1}S\cap r\mathbb D)/(\pi r^2)\ge(1-\varepsilon)\alpha/2\pi$ simultaneously for all sectors $S$ (vertex $0$) of opening $\alpha$. Equivalently, the optimal constant in NS Theorem 1 tends to $1$ as $\rho\to0^+$.
- Status: STILL OPEN
- Evidence:
  - No paper treats it. P031 has 0 OpenAlex citers and 1 unrelated Semantic Scholar citer.
  - The zbMATH review (Zbl 1076.30031) only restates the results.
  - Web searches return only the paper itself; the "Nazarov–Sodin constant" literature on nodal domains is a different topic.
- Most recent confirmation of openness: only the source itself, NS 2004 (Mat. Fiz. Anal. Geom. 11, 492–506): "Plausibly, the statement of Theorem 1.1 can be complemented by $\kappa(\rho)\to1$ as $\rho\to0$." No later mention exists.
- Best known results now:
  - Some $\kappa(\rho)>0$ exists for each $\rho>0$, with $\kappa(\rho)\asymp\rho^{-1}$ as $\rho\to\infty$ (NS Thm 1.1).
  - Order $0$ (NS Thm 1.2): for every $\varepsilon$ there are arbitrarily large $r$ with $(\alpha-\varepsilon)/2\pi\le A(r,S,f)\le(\alpha+\varepsilon)/2\pi$.
  - The $\liminf_r$ version is false for every $\rho>0$ (examples in NS, including Fryntov's for $\rho\le\frac12$).
- Searches done (2026-12-06):
  - OpenAlex: cites:W1769431056 → 0; fulltext "coarse equidistribution" → 4 (P031 plus 3 unrelated); fulltext "equidistribution of the argument" entire → 7, none relevant.
  - arXiv: abs:entire AND abs:argument AND abs:sector AND abs:order → 5, none relevant; abs:argument AND abs:entire AND abs:sector → API error, not counted.
  - zbMATH: "distribution of values of argument entire functions order zero" → 5; "argument entire functions small order …" → 0.
  - Semantic Scholar: citers → 1.
  - Web: "entire functions small positive order preimage of sector relative area equidistribution constant kappa(rho) tends to 1 answer Nazarov Sodin conjecture" → 5 results; a second phrasing → 5. Only P031 itself.
- Attack assessment: precision=semi (the optimal constant has to be defined, as in the catalog restatement); tractability in a 2-day intense effort=medium; key difficulty=making the "monomial on wide annuli" picture quantitative when $n(t)$ grows like $t^\rho$, uniformly over all sectors, including the effect of zeros near the circles;
  suggested angle=own observation:
  - For $\rho<1$, $f=cz^m\prod(1-z/a_k)$ has genus 0, so there is no exponential factor.
  - Choose $r$ with $n(e^{L}r)/n(e^{-L}r)\le e^{3\rho L}$ and $L=\rho^{-1/2}$.
  - Use $\partial_\theta\arg f=\operatorname{Re}(zf'/f)=n(t)+\sum_k[\operatorname{Re}\frac{z}{z-a_k}-\mathbf 1_{|a_k|<t}]$.
  - Show the bracket is $o(n(t))$ on most of each circle, for most $t\in[e^{-L}r,r]$.
- Our progress (verified, from `problems.yaml`): N061 — answered; see [sheet](problems/N061-1-as-0-in-coarse-equidistribution-of-the-argumen/problem.pdf), `targets/small-order-argument/AUDIT.md`.

### P031-Q2: Marshall–Smith angular-mass inequality without univalence
- Statement: For each $\alpha\in(0,2\pi)$, is there $\kappa(\alpha)>0$ with $\int_{f^{-1}S}|f|\,dA\ge\kappa(\alpha)\int_{\mathbb D}|f|\,dA$ for every analytic $f\in L^1_a(\mathbb D)$ with $f(0)=0$ and every sector $S$ of opening $\alpha$?
- Status: STILL OPEN
- Evidence:
  - Marshall–Smith, "The angular distribution of mass by Bergman functions", Rev. Mat. Iberoam. 15 (1999) 93–116, DOI 10.4171/rmi/251, Zbl 0936.30014. They prove the inequality for univalent $f$ (Thm 1.1) and show the general case is **equivalent** to the Ortel–Smith conjecture: the arguments of an extremal dilatation not of the form $kf/|f|$ are dense in the circle.
  - Ortel–Smith, Proc. AMS 104 (1988) 498–502, DOI 10.1090/S0002-9939-1988-0962819-2. The equivalence goes through the Hamilton–Reich–Strebel characterization.
  - All later citers treat univalent functions or weighted/Orlicz variants under univalence:
    - Pérez-González–Ramos Fernández 2004 and 2009 (J. Aust. Math. Soc., DOI 10.1017/s1446788708000517);
    - Castillo–Ramos 2007;
    - Ramos-Fernández 2024 (DOI 10.1063/5.0187734);
    - Karafyllia–Karamanlis.
  - The 9 citers of Ortel–Smith (Huang; Huang–Taniguchi; Shen Yuliang and others on extremal dilatations) do not settle the density conjecture.
- Most recent confirmation of openness:
  - MS 1999: "it is an open problem to prove (1.1) without the restriction that f be univalent. This is equivalent to a conjecture regarding quasiconformal mappings made by M. Ortel and the second author".
  - zbMATH review Zbl 0936.30014: "The open problem remains…".
  - No later paper claims progress for non-univalent $f$.
- Best known results now:
  - True for all $\alpha$ when $f$ is univalent (MS).
  - For all $f\in L^1_a$ with $f(0)=0$, true when $\alpha>\pi-2\arcsin\frac1{2C_0-1}$. Here $C_0$ is the best constant in $\|f\|_1\le C\|\operatorname{Re}f\|_1$ for $\operatorname{Im}f(0)=0$.
  - This range comes from Ortel–Smith's theorem as improved by X. Huang, "The image domain of an extremal dilatation", Adv. in Math. (China) 22 (1993), combined with the MS duality. This is my reading of the MS §1 argument; MS (1.2) itself states only the existence of some $\eta>0$.
  - **Own observation:** the half-plane case $\alpha=\pi$ is elementary. Since $\int\operatorname{Re}f\,dA=\pi\operatorname{Re}f(0)=0$, we get $\int_{f^{-1}\{\operatorname{Re}>0\}}|f|\ge\frac12\|\operatorname{Re}f\|_1\ge\|f\|_1/(2C_0)$. So the catalog's suggested target "the half-plane case" is already known.
  - The $|f|^p$ analogue fails for $p>1$ (MS Example 4.3).
- Searches done (2026-12-06):
  - OpenAlex:
    - cites:W1989156776 → 12; cites:W2155908001 → 9
    - search "argument of an extremal dilatation" → 15
    - fulltext "extremal dilatation" Ortel Bergman → 3 (OS, MS, Pérez-González–Ramos Fernández 2009)
  - arXiv:
    - abs:"extremal dilatation" → 3 (Yao 2019 on non-uniqueness, plus 2 unrelated)
    - abs:Bergman AND abs:sector AND abs:univalent → 0
    - au:Karafyllia → 14 (sector-preimage problems for univalent maps)
  - zbMATH:
    - "extremal dilatation Ortel Smith conjecture" → 0
    - "angular distribution of mass Bergman" → 4
    - "Shen Yuliang extremal problems quasiconformal mappings" → 34, screened
    - reviews an:0936.30014, an:0961.30011, an:1102.30011 read
  - Web: "Ortel Smith conjecture argument extremal dilatation dense … solved" → 5, none.
  - math.SE: "Bergman space sector preimage" → 0.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=no compactness for non-univalent $f$; the unweighted analogue (NS Thm 4) degrades with the doubling exponent, so a uniform weighted bound may well be false; the problem is equivalent to a 35-year-old quasiconformal conjecture;
  suggested angle=look for a counterexample sequence $f_n\to0$ locally uniformly with $\|f_n\|_1=1$, $f_n(0)=0$ and $\int_{f_n^{-1}\Sigma_\varepsilon}|f_n|\to0$. Candidates are high-degree lacunary polynomials whose mass concentrates near $\partial\mathbb D$ with arguments avoiding $\Sigma_\varepsilon$, as in the MS reduction.
- **Update 2026-12-22 (00:14 PT):** still open in the literature (searches repeated on 21 December 2026; the question was restated as open in Pérez-González–Ramos Fernández, J. Aust. Math. Soc. 86 (2009), p. 234, and Castillo–Ramos Fernández 2007, 2011). **Solved by this project** (sheet N062; hostile audit and blind reconstruction VALID, `targets/bergman-angular-mass-2/AUDIT.md`): yes, for every $\alpha$ and every holomorphic $f$ with $f(0)=0$. For $|f|^p(1-|z|^2)^\beta$ and sectors of half-opening $\varepsilon$ the exact condition is $p(2-2\varepsilon/\pi)<2+\beta$. So the conjecture of Ortel and Smith is true. In the lines above, the form $kf/|f|$ should read $k\bar f/|f|$, and the guess that the bound may be false is wrong.
- Our progress (verified, from `problems.yaml`): N062 — answered; see [sheet](problems/N062-marshall-smith-angular-mass-inequality-without-u/problem.pdf), `targets/bergman-angular-mass-2/AUDIT.md`.

### P032-Q1: the Iwaniec conjecture ‖B‖_{L^p→L^p} = p* − 1 for the Beurling–Ahlfors transform
- Statement: For 1 < p < ∞, the Beurling–Ahlfors transform has L^p(ℂ) norm exactly p* − 1, where p* = max(p, p').
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved by an unrefereed AI-assisted preprint by established authors, arXiv:2609.28311, also supported by a machine-checked formalization).
- Evidence:
  - The claim: A. Agazzi, K. Astala, R. Bañuelos, G. Bruno, G. Cassese, D. Faraco, A. Guerra, M. Hormozi, B. Kirchheim, A. Koski, V. Kovač, J. Kristensen, F. Pasqualotto, I. Prause, E. Saksman, V. Šverák, L. Székelyhidi, R. Tione, A. Volberg and H. Yang, "Sharp Higher Integrability Theory, Part I: The L^p-norm of the Beurling–Ahlfors transform", arXiv:2609.28311 (v2 2026-10-08, unrefereed). Abstract: "We confirm a conjecture posed by T. Iwaniec in 1982".
  - Its structure: Theorem 1 proves quasiconvexity of an explicit Burkholder–Šverák-type integrand on 2×2 matrices. Corollary 2 gives ‖B‖_p = p* − 1 through the known reduction (Baernstein–Montgomery-Smith 1999; compare A. Guerra, arXiv:2608.23388, which proves quasiconvexity on symmetric matrices only).
  - The paper states that its key ideas were machine-generated.
  - My checks: I followed the proof of Theorem 1 by hand and tested numerically its key identity (maximal error 3.3e−6) and the inequality ∫[L(A+Dφ) − L(A)] ≥ 0 on 3000 random trigonometric test fields (minimum −1.1e−16, i.e. zero up to rounding). I found no gap.
  - Formalization: a public Lean 4/Mathlib formalization (code repository last updated 2026-11-24) states Corollary 2 as `beurlingNorm p = ENNReal.ofReal (pStar p - 1)`. The only `sorry`s are in a statement-only challenge file, and it ships an axiom-audit file. I did not rebuild it.
  - Later works treat the result as known: arXiv:2611.23073 (Cantero et al.), "with norm recently found to be ‖B‖_p = p−1 for p>2"; arXiv:2610.31888, "see [AABetal26] for the sharp norm". arXiv:2610.19410 and arXiv:2610.32444 also cite it.
  - No dispute found.
- Most recent confirmation of openness: before the claim, the best bound was about 1.575(p−1) (Bañuelos–Janakiraman 2008).
- Best known results now: claimed ‖B‖_p = p* − 1 (unrefereed).
- Searches done:
  - OpenAlex "Sharp Higher Integrability Theory Beurling-Ahlfors" (239); citing works of 2609.28311 (5) and of P032 (77);
  - zbMATH "Iwaniec conjecture Beurling" (12; no refereed proof among them);
  - WebSearch on the 2026 status (5 results; exact string not retained, see the shared log);
  - sources of 2609.28311, 2608.23388, 2611.23073, 2610.31888, 2610.32444 and 2610.19410 grepped; repository cloned. 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not to be attacked (policy); key difficulty=refereeing a long proof, not solving; suggested angle=none.
- 2026-12-21: **SOLVED (preprint).** Agazzi–Astala–Bañuelos and 17 coauthors, "Sharp Higher Integrability Theory, Part I: The L^p-norm of the Beurling–Ahlfors transform", arXiv:2609.28311v2 (8 Oct 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1 (quasiconvexity of the Burkholder–Šverák integrand on 2×2 matrices) and Corollary 2: ‖B‖_p = p* − 1 for every 1 < p < ∞. Complete proof (two pages) checked line by line, independently, by two readers, no gap (`catalog/recheck/sweep2_A.md`, block N015; `catalog/recheck/second_check_N015_N016.md`); the public formalization was rebuilt in the second check, but the status does not rest on it. No objection found. Nothing of the question stays open.

### P032-Q2: how to use Burkholder's function without subordination
- Statement: Find a way to compose Burkholder's function (or an exact Bellman function) with heat extensions of second-order Riesz transforms, where only ∂_t(R_1²φ) = ∂²_{x1}φ holds rather than subordination, in order to remove the factor 2.
- Status: SOLVED (preprint) as to its aim, since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (methodological).
- Evidence: the aim (sharp norm) is claimed achieved by arXiv:2609.28311 through quasiconvexity, a route that avoids this question. Space-time Brownian motion approaches (Bañuelos–Méndez-Hernández 2003; Bañuelos–Janakiraman 2008) give 1.575(p−1). Guerra (arXiv:2608.23388) gives quasiconvexity on symmetric matrices.
- Most recent confirmation of openness: none (the question is not posed in later work).
- Best known results now: see P032-Q1.
- Searches done: citing works of P032 (77); as for P032-Q1. 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=no fixed target now that the main goal is claimed; suggested angle=none.
- 2026-12-21: **SOLVED (preprint) as to its aim.** Corollary 2 of arXiv:2609.28311v2 (see P032-Q1) composes Burkholder's function b with the pair (Bφ, φ) without subordination and without heat extensions: ∫ b(Bφ, φ) ≤ 0 for p ≥ 2 and every φ ∈ L^p(ℂ); this gives ‖B‖_p = p − 1. Proof checked independently twice (same files as for P032-Q1). Not answered: a composition with heat extensions. Remark of this project (short proof on the sheet N016; one check only): t ↦ ∫ b(Bφ_t, φ_t) is in general not monotone along the heat flow.
- 2026-12-21, 23:22 PT: status unchanged. The remark on the heat flow is now verified (two independent proofs, both audited; `targets/burkholder-heat-flow/AUDIT.md`), in a stronger form: there is one explicit Lipschitz f such that for every p ≠ 2 the integral ∫B_p(De^(tΔ)f) is 0 at t = 0, positive for every t > 0 and tends to 0. So the method of Bruno–Pasqualotto (arXiv:2608.06367, monotonicity along the heat flow) does not apply to Burkholder's function.

### P034-Q1: Remove the $\sqrt{\log\log\lambda}$ loss in the local asymmetry bound on smooth surfaces
- Statement: On a closed smooth surface $(S,g)$, is there $a=a(g)>0$ such that for all $\lambda\ge3$, every eigenfunction $f_\lambda$ and every metric disc $D$ with $\{f_\lambda>0\}\cap\frac12D\ne\varnothing$, $\operatorname{Area}(\{f_\lambda>0\}\cap D)\ge a\operatorname{Area}(D)/\log\lambda$? (Equivalently, $\operatorname{Area}\{F>0\}\ge c/\log\beta^*(F)$ for $\Delta F+qF=0$ in $\mathbb D$ with $\|q\|_\infty<\varepsilon_0$ and $F(0)=0$.)
- Status: STILL OPEN
- Evidence: NPS (Amer. J. Math. 127 (2005)), Thm 1.4 (arXiv v2 numbering), gives $a/(\log\lambda\sqrt{\log\log\lambda})$ at all scales, and the optimal $a/\log\lambda$ for radii $<(\lambda\log\log\lambda)^{-1/2}$. Their Thm 1.5 shows that $1/\log\lambda$ cannot be improved on $\mathbb S^2$. None of the 55 citing works removes the double logarithm. Logunov–Malinnikova (arXiv:1908.01639) attribute it to the method: "The extra factor of log log λ is the price payed for using quasiconformal mappings." A forthcoming Logunov–Nazarov paper, cited as "To appear" by Muirhead–Wigman, extends Donnelly–Fefferman's quasi-symmetry to smooth closed surfaces. That result is for a fixed radius, a different statement. Muirhead–Wigman (arXiv:2604.22567) treat random eigenfunctions only.
- Most recent confirmation of openness: Muirhead & Wigman, "Sign-balance of random Laplace eigenfunctions", arXiv:2604.22567 v2 (21 May 2026): "For d=2, Nazarov-Sodin-Polterovich posed the question at what scales the quasi-symmetry persists, and proved […] ≥ a/(log λ_j · √(log log λ_j)) […] The lower bound […] is sharp up to the factor √(log log λ_j)".
- Best known results now: $\ge a/(\log\lambda\sqrt{\log\log\lambda})$ at every scale; $\ge a/\log\lambda$ for $r<(\lambda\log\log\lambda)^{-1/2}$; examples on $\mathbb S^2$ with ratio $\le C/\log\lambda$, but only on very rapidly shrinking discs. At a fixed radius $r$ the ratio is $\ge\mathrm{const}(r)$: Donnelly–Fefferman with Nadirashvili for real-analytic metrics; Logunov–Nazarov (to appear) for smooth metrics.
- Searches done: P034 citing works (OpenAlex, 55, all scanned); arXiv API `all:"local asymmetry" AND all:eigenfunctions` 2, `all:quasisymmetry AND all:eigenfunctions` 0, `all:"quasi-symmetry" AND all:eigenfunctions` 0, `au:Logunov` 51, `au:Logunov AND au:Nazarov` 2; zbMATH "local asymmetry eigenfunctions" 3; OpenAlex full-text "local asymmetry" 970 (noise); WebSearch "Nazarov Polterovich Sodin local asymmetry eigenfunctions 'log log' factor removed" (5, nothing new). All on Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the loss comes from the Hölder and area distortion of the $K$-quasiconformal map ($K=1+O(\|q\|)$), accumulated over $\sim\log\log\lambda$ scales, so a proof must avoid quasiconformal maps or settle Q2;
  suggested angle=a direct argument-principle or harmonic-measure proof for Schrödinger solutions at the intermediate scales $(\lambda\log\log\lambda)^{-1/2}<r<1$. Caution: Kukavica–Xu (arXiv:2611.33801, unrefereed) claim that the analogous quasiconformal $\sqrt{\log}$ loss in the planar Landis problem is genuine.
- Our progress (verified, from `problems.yaml`): N081 — answered; see [sheet](problems/N081-remove-the-loss-in-the-local-asymmetry-bound-on/problem.pdf), `targets/local-asymmetry-sharp/AUDIT.md`.

### P034-Q2: Can the quasiconformal map in $F=\varphi\,(U\circ h)$ be chosen bi-Lipschitz with controlled differential?
- Statement: For $\Delta F+qF=0$ in $\mathbb D$ with smooth $q$, $\|q\|_\infty<\varepsilon_0$, can one always factor $F=\varphi\cdot(U\circ h)$, with $U$ harmonic, $\varphi>0$ solving the same equation, and $h$ a homeomorphism of $\mathbb D$ satisfying $\|dh\|_\infty,\|dh^{-1}\|_\infty\le C(\|q\|)$ independent of $F$?
- Status: STILL OPEN
- Evidence: No paper found that studies a $C^1$ or bi-Lipschitz version. All follow-ups still use the $K$-quasiconformal factorization with $K\le1+c\|q\|$, for example LMNN's Landis paper (Invent. Math. 241 (2025)) and the Logunov–Malinnikova review. NPS note that a positive answer "would immediately remove the double logarithm", so it would also settle Q1.
- Most recent confirmation of openness: no explicit 2023–2026 statement found. Indirect: Muirhead–Wigman 2026 (quoted in Q1) still state the $\sqrt{\log\log\lambda}$ gap, which a positive answer would close.
- Best known results now: only a $K$-quasiconformal $h$ with $K\le1+c\|q\|$; such $h$ is $1/K$-Hölder (Mori) and distorts area by at most a power $1/K$ (Astala).
- Searches done: P034 citing works (55); arXiv queries as in Q1; WebSearch "Schrödinger equation small potential factorization harmonic function quasiconformal homeomorphism bi-Lipschitz 'controlled differential' Nazarov Polterovich Sodin" (5, all irrelevant). Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=the Beltrami coefficient $\mu=m\,\overline{\partial_z u}/\partial_z u$ (with $m$ small and smooth, $u=F/\varphi$) is discontinuous at every critical point, and with many clustered critical points the distortions could accumulate;
  suggested angle=(my own observation) near a critical point of order $k$, $\mu\approx m\,e^{-2ik\theta}$ has negative winding. The Beurling transform maps $e^{-2ik\theta}$ to a bounded function, so each critical point is Lipschitz-friendly at first order (unlike the radial stretch $z|z|^{\alpha}$, whose $\mu\propto z/\bar z$ has positive winding). Try a Neumann-series proof that $h_z\in L^\infty$, or a cluster of zeros of $\partial_z u$ that defeats it.
- 2026-12-22 (12:08 PT): credit on sheet N082; status unchanged. Y. Cai, J. Zhu, J. Zhuge, arXiv:2512.07297v1 (8 December 2025, unrefereed), Section 6: for div(A∇u) = 0 with A symmetric, elliptic and Hölder continuous and det A constant, one bi-Lipschitz C^{1,α} diffeomorphism Ψ gives u = U∘Ψ with U harmonic for all solutions u (in substance the classical isothermal coordinates). For A = φ²I this applies only if φ is constant, that is, q ≡ 0.
- 2026-12-22 (13:45 PT): **own result (status of the literature unchanged; label of N082 unchanged, a panel decides).** The answer is no if the positive solution φ is given before F, in particular for the function φ of NPS Lemma 3.3 (constructed from q alone), that is, for the factorization of NPS Lemma 3.4: if q ≢ 0 in ½𝔻, then for every L there is a solution F such that no homeomorphism h with F = φ·(U∘h), U harmonic, is L-bi-Lipschitz on ½𝔻. For every L finitely many F exclude every φ. Not answered: φ chosen after F (the Statement of this block; only constants 1 + M‖q‖ are excluded), and one-sided bounds. The suggestion in "suggested angle" (a uniform solution of the linearized problem) is closed: the linearized problem has no solution with a constant independent of F. Hostile audit VALID; blind reconstruction (level 1) VALID with a different proof. `targets/bilipschitz-factorization-2/AUDIT.md`. New reference: K. Le Balc'h, D. A. Souza, Anal. PDE 19 (2026), 1061–1106, Lemma 3.3 (bi-Lipschitz with constant 32 only at distances ≥ ε).
- Our progress (verified, from `problems.yaml`): N082 — partial; see [sheet](problems/N082-can-the-quasiconformal-map-in-f-u-h-be-chosen-bi/problem.pdf), `targets/bilipschitz-factorization-2/AUDIT.md`.

### P034-Q3: At which scale does local quasisymmetry break? Can the $1/\log\lambda$ asymmetry occur at wavelength scale?
- Statement: On the round $\mathbb S^2$, find the slowest decay of $r_i\to0$ for which there are spherical harmonics $f_i$ ($\lambda_i\to\infty$) and discs $D_i$ of radius $r_i$, centred at zeros of $f_i$, with $\operatorname{Area}(\{f_i>0\}\cap D_i)\le C\operatorname{Area}(D_i)/\log\lambda_i$. In particular, is $r_i\asymp\lambda_i^{-1/2}$ possible?
- Status: STILL OPEN
- Evidence: NPS build their examples on very rapidly shrinking $r_i$. At a fixed radius the ratio is $\ge\mathrm{const}(r)$ (real-analytic case). NPS Thm 3.2: at wavelength scale, a ratio $\le C/\log\lambda$ forces the rescaled doubling exponent to be $\ge\lambda^{c/\sqrt{\log\log\lambda}}$. That is compatible with the Donnelly–Fefferman bound $\le a\sqrt\lambda$, so no obstruction is known. Muirhead–Wigman 2026 show that random eigenfunctions are sign-balanced, which is typical rather than extremal behaviour. No construction or obstruction was found in the 55 citing works or the searches.
- Most recent confirmation of openness: Muirhead & Wigman, arXiv:2604.22567 v2 (May 2026): "Nazarov-Sodin-Polterovich posed the question at what scales the quasi-symmetry persists".
- Best known results now: ratio $\le C/\log\lambda_i$ achieved only at super-fast-decaying scales; lower bounds as in Q1.
- Searches done: as in Q1, plus zbMATH "local asymmetry eigenfunctions" 3 (Dec 6, 2026).
- Attack assessment: precision=semi (the wavelength-scale yes/no question is precise); tractability in a 2-day intense effort=medium-low; key difficulty=at $r\asymp\lambda^{-1/2}$ the Bessel modes $J_m(\sqrt\lambda r)e^{im\theta}$ differ from $r^me^{im\theta}$ by $O(1)$ for small $m$, so the NPS $\exp(\exp z)$ sign pattern must survive this distortion;
  suggested angle=the NPS harmonic examples need doubling $\beta\approx\lambda^{c}$, which is allowed since $\beta\lesssim\sqrt\lambda$. Transplant them with $\beta=\lambda^{1/4}$ by Bessel expansion at radius $K/\sqrt\lambda$ ($K$ large and fixed), then check numerically whether the ratio stays $\lesssim1/\log\lambda$.
- Our progress (verified, from `problems.yaml`): N083 — answered; see [sheet](problems/N083-at-which-scale-does-local-quasisymmetry-break-ca/problem.pdf), `targets/quasisymmetry-scale/AUDIT.md`.

### P034-Q4: Optimal lower bound for $\operatorname{Vol}\{u>0\}$ in terms of doubling for harmonic functions, $n\ge3$ (and asymmetry of eigenfunctions in dimension $\ge3$)
- Statement: For $n\ge3$, find the order of $\Phi_n(\beta)=\inf\{\operatorname{Vol}(\{u>0\}\cap\mathbb B):u$ harmonic in $\mathbb B\subset\mathbb R^n$, $u(0)=0$, $\beta(\mathbb B,u)\le\beta\}$. Is it $\gtrsim1/\log\beta$, or at least $\beta^{-o(1)}$? The entry also asks for the eigenfunction counterpart in higher dimensions.
- Status: PARTIALLY SOLVED (preprint; the question on harmonic functions is solved), since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (claimed solved in an unrefereed Sep 2026 preprint)
- Evidence: Zhehui Wang, "Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions", arXiv:2609.11444 v2 (22 Sep 2026). The paper discloses AI assistance ("principally an AI tool"); the author states he verified all proofs. Claimed result (Theorem 1.6 of v2): for $n\ge3$ and $B=B(p,1)$, every nonzero harmonic $u$ on $B$ with $u(p)=0$ satisfies $\mathcal H^n(\{u>0\}\cap\frac12B)\ge c(\log(1+\mathcal N))^{1-n}$, where $\mathcal N=\log_2(\sup_B|u|/\sup_{B/2}|u|)$, and this order is attained (the abstract states both main results for $u$ harmonic on $4B$). After rescaling and using monotonicity of the doubling index, this gives $\Phi_n(\beta)\asymp_n(\log\beta)^{1-n}$. That would confirm NPS's belief that $\beta^{-(n-1)}$ is far from sharp, but the answer is not $1/\log\beta$ when $n\ge3$. The same paper claims (Theorem 1.4 of v2) $\mathcal H^{n-1}(\{u=0\}\cap2B)\ge c_n\mathcal N$ for $u$ harmonic on $4B$ with $u(p)=0$ (and $\mathcal N\le C_n(1+\mathcal H^{n-1}(\{u=0\}\cap2B))$ without the condition $u(p)=0$), which is Conjecture 1.3 of Logunov–Priya–Sartori (CPAM 2024, arXiv:2303.07165). Greilhuber, Logunov and Sodin are thanked for pointing out the positivity-set extension. No citing works, zbMATH review or independent check found. The eigenfunction counterpart in dimension $\ge3$ is not addressed (reference bound: Mangoubi, Comm. PDE 33 (2008), ratio $\gtrsim\lambda^{-(n-1)/2}$).
- Most recent confirmation of openness: before Wang, NPS §7.4 ("we believe that this estimate is very far from being sharp"); no 2023–2026 statement of openness found. The eigenfunction version is open by default (nothing found).
- Best known results now: claimed $\Phi_n(\beta)\asymp(\log\beta)^{1-n}$ (Wang 2026); refereed $\Phi_n(\beta)\gtrsim\beta^{-(n-1)}$ (Carleman-type, NPS); eigenfunctions in dimension $n\ge3$: ratio $\gtrsim\lambda^{-(n-1)/2}$ (Mangoubi 2008).
- Searches done: P034 citing works (55); arXiv `ti:"volume of a local nodal domain"` 1; zbMATH "local asymmetry eigenfunctions" 3; WebSearch "harmonic function positivity set volume doubling index higher dimensions Nazarov Polterovich Sodin question answered" (5, found Wang); arXiv listing and TeX source of 2609.11444 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (as a verification task); key difficulty=checking the frequency-layer argument of a 43-page AI-assisted preprint;
  suggested angle=verify Wang's positivity-set theorem (frequency layers plus the Donnelly–Fefferman small-cube estimate). Then pose and attack the eigenfunction analogue: is the ratio $\gtrsim(\log\lambda)^{1-n}$ on smooth $n$-manifolds?
- 2026-12-22, 02:39 PT: **PARTIALLY SOLVED (preprint)**. The question on harmonic functions is solved: Z. Wang, arXiv:2609.11444v2 (22 September 2026, unrefereed; automated assistance disclosed by the author), Theorem 1.6 and Proposition 6.6, $\Phi_n(\beta)\asymp_n(\log\beta)^{1-n}$ for every $n\ge3$. The complete proof was read line by line by two readers of this project, independently (`catalog/recheck/deep_check_N227_A.md`, `catalog/recheck/deep_check_N227_B.md`); one quoted estimate is used in a more general form than printed, and both reports repair this completely; no other gap. The eigenfunction counterpart is not treated there. For real-analytic metrics the ratio is at least $a(\log\lambda)^{1-n}$ on all balls, and this order is optimal for the class (this project; sheet N084, `targets/positivity-volume-analytic/AUDIT.md`); for other smooth metrics it is open.
- Our progress (verified, from `problems.yaml`): N084 — partial; see [sheet](problems/N084-optimal-lower-bound-for-vol-u-0-in-terms-of-doub/problem.pdf), `targets/positivity-volume-analytic/AUDIT.md`.

### P034-Q5: Sharp exponent $k$ in the local Courant (Donnelly–Fefferman) volume bound
- Statement: For closed smooth $(S^n,g)$, find the smallest $k=k(n)$ such that $\operatorname{Vol}(U)/\operatorname{Vol}(D)\ge a(g)\lambda^{-k}$ for every eigenfunction $f_\lambda$, every metric ball $D$, and every component $U$ of $\{f_\lambda>0\}\cap D$ meeting $\frac12D$.
- Status: SOLVED ($k=n/2$, sharp)
- Evidence: Chanillo, Logunov, Malinnikova, Mangoubi, "Local version of Courant's nodal domain theorem", J. Differential Geom. 126 (2024), no. 1, 49–63, arXiv:2008.00677. Main theorem, verified in the source, for a $C^1$ metric: for any ball $B_{2r}$ and any component $\Omega_i$ of $B_{2r}\setminus Z_u$ meeting $B_r$, "$|\Omega_i|\ge c\min(\lambda^{-n/2}, r^n/(\sqrt\lambda\log\lambda)^{n-1})$". Components of $\{f>0\}\cap D$ are components of $D\setminus Z$. Hence $\operatorname{Vol}(U)/\operatorname{Vol}(D)\ge c\min(\lambda^{-n/2}r^{-n},(\sqrt\lambda\log\lambda)^{-(n-1)})\ge c'\lambda^{-n/2}$ for $r<r_0$; larger balls reduce to radius $r_0$. Sharpness (CLMM §1): on the flat torus, $\prod_j\sin(2\pi mx_j)$ ($\lambda\asymp m^2$) has nodal cubes of volume $\asymp\lambda^{-n/2}$ inside a fixed ball. CLMM also prove the sharp local count ($\le C\lambda^{n/2}r^n+C\lambda^{(n-1)/2}$ components), settling Donnelly–Fefferman's local Courant conjecture. Earlier non-sharp exponents: Chanillo–Muckenhoupt 1991, Lu 1993, Han–Lu 2011; real-analytic case: Mangoubi 2010.
- Most recent confirmation of openness: not applicable (solved). Residual refinement, which I found still open: at wavelength scale $r\asymp\lambda^{-1/2}$, CLMM give ratio $\gtrsim(\sqrt\lambda\log\lambda)^{-(n-1)}$, while the examples ($\mathrm{Re}(x+iy)^m$ on $\mathbb S^2$; Mangoubi Prop. 7.1) give $\lambda^{-(n-1)/2}$, leaving a $(\log\lambda)^{n-1}$ gap.
- Best known results now: $k=n/2$ exactly (uniformly over balls); at wavelength scale, $(\sqrt\lambda\log\lambda)^{-(n-1)}$ versus $\lambda^{-(n-1)/2}$.
- Searches done: P034 citing works (55, CLMM among them); arXiv `all:"nodal domain" AND all:"local" AND all:volume AND all:eigenfunction` 2; zbMATH "nodal domain volume local Courant" 3; TeX source of arXiv:2008.00677 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); the residual question (removing $(\log\lambda)^{n-1}$ at wavelength scale) has medium-low tractability;
  suggested angle=for the residual, adapt Nazarov's log-removing argument for the count (CLMM §"Fedya") to the volume bound.

### P034-Q6 / P067-Q13 / P132-Q3: Yau's conjecture, upper bound (surfaces: via mean doubling; all dimensions)
- Statement: For closed smooth $(M^n,g)$ and $\Delta u+\lambda u=0$, is $\mathcal H^{n-1}(Z(u))\le C(M,g)\sqrt\lambda$ (P132-Q3)? On surfaces (P034-Q6, P067-Q13) this reads $\operatorname{Length}(Z)\le C\sqrt\lambda$, which is equivalent to the mean doubling exponent at wavelength scale satisfying $B_1(\lambda)=O_g(1)$ (NPS §7.3).
- Status: SOLVED (preprints), true for $n=2$, false for every $n\ge3$, since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20), before that STILL OPEN
- Claimed solution (why UNCLEAR until 2026-12-21): three AI-generated preprints released 2026-10-06 with an AI developer as the only (organizational) author: "Sharp nodal length on smooth surfaces" (DOI 10.83295/hjra-nn68, Theorem 1.1: $\mathcal H^1(Z_u)\le C(M,g)\sqrt\lambda$ on every closed smooth surface); "Smooth counterexamples to Yau's nodal upper bound in dimensions three and four" (DOI 10.83295/duty-da3s: metrics on $S^3$ near the round one and on $S^2\times T^2$ with unbounded ratio); "Power-law violations of Yau's nodal upper bound" (DOI 10.83295/pfjx-26d3: $S^4\times S^1$, $\lambda^{1/2+\varepsilon_0}$; products give all $n\ge5$). Unrefereed; formalizations reported; no specialist check reported as of 2026-12-20. A December 2026 AI-generated preprint claims the surface case with boundary. Not counted under the policy for AI-generated claims.
- Evidence: The lower bound $c\sqrt\lambda$ holds for smooth metrics (Logunov, Ann. Math. 187 (2018) 241–262). Upper bounds:
  - general $n$: $C\lambda^{\alpha(n)}$ with an unspecified $\alpha(n)>1/2$ (Logunov, Ann. Math. 187 (2018) 221–239);
  - surfaces: $C\lambda^{3/4-\beta}$ with small $\beta>0$ (Logunov–Malinnikova, arXiv:1605.02595, Oper. Theory Adv. Appl. 261 (2018)), improving the classical $C\lambda^{3/4}$ (Donnelly–Fefferman 1990, Dong 1992);
  - real-analytic metrics: sharp (Donnelly–Fefferman, Invent. Math. 93 (1988)).
  
  Sharp upper bounds are known only for Dirichlet eigenfunctions of flat domains: $C^1$ and small-constant Lipschitz domains (LMNN, GAFA 31 (2021) = P132), quasiconvex Lipschitz domains (Zhu–Zhuge, Adv. Math. 2026, DOI 10.1016/j.aim.2026.111150) and polytopes (Cai–Zhuge, arXiv:2403.00279). For metrics of Gevrey class $G^s$, $s>1$, two bounds are known: $C\lambda^{s/2}$ (Hezari, CMP 404 (2023), DOI 10.1007/s00220-023-04853-z, Theorem 1.1) and $C\lambda^{p_s/2}$, where $p_s\in(1,s)$ stays bounded as $s\to\infty$ (Linfeng Li, arXiv:2611.37097, Nov 2026, Theorem 2.1). For some quasianalytic Denjoy–Carleman classes $C\sqrt\lambda$ holds up to a power of $\log\lambda$ (Hezari, Theorem 1.2; Li, Theorem 2.2). (Corrected 2026-12-21: an earlier version gave the second bound to both papers.) Roy-Fortin (Anal. PDE 8 (2015), arXiv:1408.7101) proved the two-sided comparison between nodal length and mean growth exponent on surfaces, which justifies the P034-Q6 reformulation. The analogous bound for Steklov eigenfunctions on smooth compact surfaces with boundary is proved in a preprint of Xie and Zhang (arXiv:2610.28391v2, 1 Nov 2026, Theorem 1.1); it is a different theorem and does not imply Yau's bound. For $d\ge4$ their introduction relies on the claimed counterexamples; they do not say that they checked the proofs.
- Most recent confirmation of openness (before the claims of Oct 2026): Zhehui Wang, arXiv:2609.11444 v2 (Sep 2026): "The upper bound direction of Yau's conjecture remains open". Kenig–Zhao, La Matematica (Apr 2026), DOI 10.1007/s44007-026-00218-9: "Lower bound: c₁√λ, upper bound: λ^c (Logunov)".
- Best known results now: $C\lambda^{\alpha(n)}$ in general; $C\lambda^{3/4-\beta}$ on surfaces; sharp $C\sqrt\lambda$ for real-analytic metrics and for Dirichlet eigenfunctions in $C^1$, quasiconvex or polytope domains.
- Searches done: zbMATH "Yau conjecture nodal set" 12; arXiv `all:"Yau" AND all:"nodal" AND all:"upper bound"` 5 (newest is Xie–Zhang, Steklov); citing works of P034 (55), P067 (38), P132 (36); OpenAlex search "nodal sets Laplace eigenfunctions Gevrey class metrics upper bound" (top 4 read). Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=a famous problem that needs uniform control of the doubling index at wavelength scale for smooth metrics;
  suggested angle=none for a 2-day effort. The most concrete formulation is $B_1(\lambda)=O(1)$ on surfaces.
- 2026-12-21: **SOLVED (preprints): true on surfaces, false in every dimension $n\ge3$.** Three manuscripts without named human authors, dated 23 Sep 2026, public since 6 Oct 2026 (unrefereed; automated assistance disclosed by the authors). (1) "Sharp nodal length on smooth surfaces", DOI 10.83295/hjra-nn68, Theorem 1.1: $\mathcal H^1(Z(u))\le C(M,g)\sqrt\lambda$ on every closed connected $C^\infty$ surface; Theorem 5.5: bounded mean growth at the scale $\lambda^{-1/2}$, hence $B_1(\lambda)=O_g(1)$ (NPS §7.3) and both forms of the covering conjecture of Logunov–Malinnikova, §3.5, with constants that depend on $(M,g)$ (a constant independent of the metric is impossible: surfaces of revolution with long thin arms). (2) "Smooth counterexamples to Yau's nodal upper bound in dimensions three and four", DOI 10.83295/duty-da3s, Theorem 1.1: every $C^\infty$ neighbourhood of the round metric on $S^3$ contains a metric with $\mathcal H^2(Z(u_j))/\sqrt{\lambda_j}\to\infty$; products with closed manifolds give all $n\ge3$. (3) "Power-law violations of Yau's nodal upper bound", DOI 10.83295/pfjx-26d3, Theorem 1.1, Corollary 5.6: for $n\ge5$ even $\mathcal H^{n-1}(Z(u_j))/\lambda_j^{1/2+\varepsilon_0}\to\infty$ for one metric and some $\varepsilon_0>0$. Each proof was read line by line, independently, by two readers, no gap (`catalog/recheck/deep_check_N086_A.md`; `deep_check_N086_B2.md`, $n=2$; `deep_check_N086_B3.md`, $n\ge3$). One step of the printed proof of the refereed theorem used for $n=2$ (Roy-Fortin 2015, Theorem 2.1.1) needs a repair; the repair and an independent proof are in `deep_check_N086_B2.md`. Open for $C^\infty$ metrics, $n\ge3$: the optimal power of $\lambda$ (for $n=3,4$ also whether any power is lost), Gevrey metrics, generic metrics, and which closed manifolds carry counterexamples.

### P037-Q1 / P067-Q9: Matching or transport to GEF zeros (and to $\mathcal S$, $\mathcal G$) with tails $e^{-cR^4}$
- Statement:
  - P037-Q1: is there a transportation $T$ of $\frac1\pi m_2$ to $\mathcal Z$ with $\sup_z\mathbb P(|T(z)-z|>R)\le Ce^{-cR^4}$?
  - P067-Q9 asks the same for lattice→$\mathcal Z$ matchings, and also for $\mathcal S$ (i.i.d. Gaussian perturbations of $\sqrt\pi\mathbb Z^2$) and for the infinite Ginibre process $\mathcal G$.
- Status: SOLVED (unrefereed manuscript), since 2026-12-22; see the last line of this block. Earlier (2026-12-06): PARTIALLY SOLVED (as a combined entry: the $\mathcal S$-part is solved; the $\mathcal Z$- and $\mathcal G$-parts are open)
  - P037-Q1: earlier STILL OPEN.
  - P067-Q9: earlier PARTIALLY SOLVED. The $\mathcal S$-part is solved; the $\mathcal Z$- and $\mathcal G$-parts are open.
- Evidence:
  - Elboim–Spinka–Yakir, "Optimal matchings of randomly perturbed lattices", IMRN 2026, no. 5, DOI 10.1093/imrn/rnag034, arXiv:2506.16873, Zbl 1585.60074. §1 (arXiv v1), displayed statement: "For $\Pi$ given by (1.1) [i.i.d. Gaussian perturbations of $\mathbb Z^2$], there exists a translation invariant bijection ${\sf T}:\Pi\to\mathbb Z^2$ so that $\mathbb P(\|{\sf T}^{-1}(0)\|\ge r)\le\exp(-cr^4)$, for some constant $c>0$ and all sufficiently large $r$."
  - Their Thm 1.1 covers perturbed lattices $\{v+\xi_v\}$ under mild regularity of the perturbation tails, including Gaussian perturbations. It gives a perfect **invariant** matching with $\mathbb P(\|M(0)\|\ge r)\le h(r)^c$, where $h$ is the hole probability. For Gaussian perturbations in $d=2$ this is $e^{-cr^4}$, which answers the $\mathcal S$-question.
  - The matching is not a factor: "the proof relies at several points on compactness arguments".
- Most recent confirmation of openness: ESY 2026, §"Other hyperuniform point processes":
  - "We do not know whether the logarithmic correction can be removed for the GEF zeros, and it would be interesting to find out."
  - On Ginibre: "Can one construct a translation invariant perfect matching which achieves this hole probability as a tail upper bound? We are not aware of any results in this direction in the literature."
- Best known results now:
  - $\mathcal Z$: $e^{-cR^4/\log R}$ (Sodin–Tsirelson, Random complex zeroes II, modified; also ICM Thm 2.1). The lower limit is $e^{-CR^4}$ from the hole probability.
  - NSV gradient basins: diameter tail $e^{-R(\log R)^{3/2}}$; sink-distance tail $e^{-R^{8/5}}$; modified basins $e^{-cR^4(\log R)^{-3/2}}$.
  - $\mathcal S$: $e^{-cr^4}$ (ESY, non-factor).
  - $\mathcal G$: nothing optimal.
- Searches done (2026-12-06):
  - OpenAlex: cites:W2080797741 → 71; cites:W2158396684 → 38; fulltext "perturbed lattice" "Gaussian entire function" → 26 (finds ESY 2026; the rest are hyperuniformity papers).
  - arXiv:
    - abs:matching AND abs:zeros AND abs:gaussian → 330 (first 40 screened)
    - same with cat:math.PR → 141
    - abs:Ginibre AND abs:matching → 13
    - abs:matching AND abs:hyperuniform → 9
    - abs:transport AND abs:hyperuniform → 61
    - abs:allocation AND abs:hyperuniform → 1
    - abs:"perturbed lattice" AND abs:zeros → 16
  - zbMATH: "matching perturbed lattice optimal tail" → 2 (ESY).
  - Web: "optimal matching perturbed lattice GEF zeros e^{-cR^4} solved" → 5 (ESY, ST II, ICM).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=ESY's compactness/Hall-type scheme needs near-independence of the perturbations (supplied for free in $\mathcal S$); for $\mathcal Z$ one needs large-deviation bounds for zero counts in all domains simultaneously, sharp to constants;
  suggested angle=feed GEF zero-count deviation bounds into ESY's multiscale scheme: Ghosh–Nishry's $Z_p$ asymptotics, and Nishry–Wennman for general domains. Find where the $\log R$ is lost; Sodin–Tsirelson's loss comes from a union bound over $\sim R^2$ squares.
- **Update 2026-12-22 (02:12 PT): SOLVED (unrefereed manuscript).** Z. He, *Signed flux and invariant matchings at the scale of holes*, version 1.0 (15 December 2026), DOI 10.5281/zenodo.25225186, Theorem 1.1: translation-invariant perfect matchings of the lattice with $\mathcal Z$ and with $\mathcal G$, tails $Ce^{-cr^4}$; the transportation of $\frac1\pi m_2$ follows at once. The repository removed the record on 18 December 2026 and names no mathematical reason. Two readers of this project checked the proof independently (`catalog/recheck/sweep3_A.md`, Section 1.1; `catalog/recheck/deep_check_N063_B.md`), in a copy that lacks about one page of standard estimates, which they supplied. $\mathcal S$: Elboim–Spinka–Yakir, Theorem 1.1. Own results, found later (21 December 2026) by a different construction with integer-valued flows, stay on the sheet N063 (`targets/weakly-correlated-lattice/AUDIT.md`, `targets/ginibre-lattice-matching/AUDIT.md`). Open: a matching with these tails that is a translation-equivariant function of the point set alone.
- **Addition 2026-12-22 (06:05 PT; status unchanged):** for the gradient basins themselves the area far from the sink has the tail $-\log\mathbb P(m_2(B_z\setminus D(a_z,R))\ge e^{-T})\asymp R^4T^{-3/2}$ for $R\ge2$, $1\le T\le R^2/\log R$ (`targets/basin-far-area/AUDIT.md`; sheets N066 and N063).

### P037-Q2: Tail of the length of the gradient curve to the sink
- Statement: determine the order of decay of $\mathbb P(\ell_z>R)$, where $\ell_z$ is the arclength of the gradient curve of $U$ from $z$ to its sink $a_z$.
- Status: STILL OPEN
- Evidence: No later paper studies $\ell_z$ for the GEF. The 71 NSV citers were screened. CPPR (Poisson gravitational allocation) and HPZ (the sphere) study distances, not curve lengths.
- Most recent confirmation of openness: only the source, NSV 2007 Question 12.2. The ICM survey (2010) does not restate it, and no later mention exists.
- Best known results now:
  - Lower bound: $\mathbb P(\ell_z>R)\ge\mathbb P(|z-a_z|>R)\ge ce^{-CR^{8/5}}$ (NSV Thm 1.5, arXiv v3 numbering).
  - Exact law of the travel time: $\mathbb P(\tau_z>t)=e^{-2t}$.
  - **Own observation (sketch, unverified):** along the flow $dU/dt=-|\nabla U|^2$. By Cauchy–Schwarz, the length until the curve enters a small disc $D(a_z,\delta)$ satisfies $\ell^2\le\tau_z\,(U(z)-\min_{\partial D(a_z,\delta)}U)$.
  - The exact law of $\tau_z$, together with Palm tails of $\log(|F'(a)|e^{-|a|^2/2})$ at zeros and a union bound over zeros within distance $R$ of $z$, then suggests $\mathbb P(\ell_z>R)\le Ce^{-cR}$.
  - So the exponent would lie in $[1,8/5]$.
- Searches done (2026-12-06):
  - OpenAlex: cites:W2080797741 → 71 screened; fulltext "gradient flow" "Gaussian entire function" basins → 7 (NSV, ICM, Abreu, HPZ, CPPR ×2, Feng–Zelditch-type pairing paper).
  - arXiv:
    - abs:gradient AND abs:flow AND abs:zeros AND abs:gaussian → 46
    - abs:gradient AND abs:zeros AND abs:gaussian AND cat:math.PR → 27
    - abs:"gradient flow" AND abs:"Gaussian entire" → 1 (NSV)
  - Web: "gradient flow Gaussian entire function basins skeleton topology length of gradient curve tail number of neighbouring basins answer" → 5 (NSV, Abreu, ETH lecture notes, MaRDI).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=upper bounds must control winding and long thin tentacles, and the Cauchy–Schwarz route seems to lose the $8/5$;
  suggested angle=first make the $e^{-cR}$ upper bound rigorous via the travel-time law plus Palm small-derivative tails. Then test whether long curves need long basins: compare with the diameter tail $e^{-R(\log R)^{3/2}}$ and the NSV length–area machinery.
- **Update 2026-12-21 (23:08 PT):** still open in the literature (searches repeated; no later work on $\ell_z$). Own results: $\Lambda(R)=-\log\mathbb P(\ell_z>R)$ satisfies $cR^{3/2}/\log R\le\Lambda(R)\le26R^{3/2}(\log R)^{1/4}$ for large $R$, so $\Lambda(R)=R^{3/2+o(1)}$ (`targets/gradient-curve-tail/AUDIT.md`, `targets/gradient-curve-tail-3/AUDIT.md`; sheet N064). Open: the power of $\log R$.
- **Update 2026-12-22 (00:45 PT):** still open in the literature (searches repeated). **Solved by this project** (sheet N064; two independent proofs of the upper bound, both audited, `targets/gradient-curve-tail-3/AUDIT.md`): $ce^{-C\phi(R)}\le\mathbb P(\ell_z>R)\le Ce^{-c\phi(R)}$ for $R\ge1$, $\phi(R)=R^{3/2}(\log(R+1))^{1/4}$. Not determined: the asymptotic constant.
- Our progress (verified, from `problems.yaml`): N064 — answered; see [sheet](problems/N064-tail-of-the-length-of-the-gradient-curve-to-the/problem.pdf), `targets/gradient-curve-tail-3/AUDIT.md`.

### P037-Q3 / P067-Q11 (first part): $\mathbb EN_z=8/3$
- Statement: Prove that the expected number of basins neighbouring $B_z$ (sharing a boundary gradient curve) equals $8/3$.
- Status: PARTIALLY SOLVED
- Evidence:
  - Abreu, "Local maxima of white noise spectrograms and Gaussian entire functions", J. Fourier Anal. Appl. 28 (2022), DOI 10.1007/s00041-022-09979-7, arXiv:2210.06721.
  - He proves that the critical points of $|F(z)|e^{-|z|^2/2}$, equivalently of $U$, have densities: saddles $\frac4{3\pi}$, local maxima $\frac1{3\pi}$. This is the missing DSZ-type input of NSV's heuristic.
  - He explicitly leaves the identities open: "To provide an answer for the questions in [NSV] it is necessary to show the identities (1) and (2)".
  - None of Abreu's 11 citers addresses $N_z$: Abreu–Shirai arXiv:2605.17296, Haimi–Odelius–Romero arXiv:2510.06821, Pascal–Bardenet 2025, and others.
- Most recent confirmation of openness: Abreu 2022, the remark quoted above. No later paper proves (1).
- Best known results now:
  - Saddle density $4/(3\pi)$ and maximum density $1/(3\pi)$ are proved (Abreu). Basins are bounded with area $\pi$ (NSV).
  - **Own observation:** by mass transport (all basins have area $\pi$, so $a_z$ is a Palm-typical zero), the mean number of saddle–zero incidences at $a_z$ is exactly $2\cdot\frac{4/(3\pi)}{1/\pi}=\frac83$. This needs only that a.s. no saddle–saddle connection occurs.
  - Hence $\mathbb EN_z\le8/3$, with equality iff the dual graph $D$ a.s. has no loops (a saddle with both descending separatrices into one zero) and no multiple edges (two saddles joining the same pair of zeros).
  - Consequence: at least $1/6$ of basins have at most 2 boundary saddles.
  - So the open part is purely structural: does $D$ have loops or multi-edges with positive probability?
  - A degree-2 maximum of $S$ would give a double edge, and so $\mathbb EN_z<8/3$.
  - A numerical test (square lattice of cell area $\pi$ with two adjacent zeros pushed apart) produced no double edge. It did produce skeleton loops and single-saddle basins, which do not affect $N_z$.
- Searches done (2026-12-06):
  - OpenAlex: cites:W4309583150 (Abreu) → 11; fulltext "gradient flow" "Gaussian entire function" basins → 7.
  - arXiv:
    - abs:basins AND abs:gaussian AND abs:zeros → 11
    - abs:basin AND abs:zeros AND cat:math.PR → 12
    - abs:saddle AND abs:gaussian AND abs:entire → 8
    - abs:critical AND abs:points AND abs:gaussian AND abs:entire → 33
    - abs:saddle AND abs:points AND abs:gaussian AND cat:math.PR → 27
    - abs:spectrogram AND abs:maxima → 9
  - zbMATH: "basins gradient flow Gaussian entire function" → 1 (NSV); "transportation random zeroes gradient flow" → 1.
  - Web: two gradient-flow phrasings → 5 each.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium-high; key difficulty=deciding whether two zeros can be joined by two distinct saddles (a degree-2 maximum) on an open set of configurations;
  suggested angle=
  - Use positive-probability local approximation of any entire $g$ by the GEF, plus structural stability of saddle-to-sink connections. Then a single explicit entire $g$ whose $\log|g|-|z|^2/2$ has a lens "zero–saddle–zero–saddle" around a maximum disproves $8/3$.
  - Otherwise prove that $D$ is a.s. simple, perhaps via the flux identity $\operatorname{Area}(M(p))=\frac12\sum(\text{angles at zero corners})$.
- **Update 2026-12-22 (02:12 PT):** status unchanged. This project proved $\mathbb EN_z<8/3$ (recorded on 5 December 2026; sheet N065, `targets/gef-basins/AUDIT.md`). The same answer was given later in an unrefereed manuscript: Z. He, *Distinct neighbours of Gaussian entire function basins have mean strictly below eight thirds*, version 1.0 (9 December 2026), DOI 10.5281/zenodo.25026503. Only its abstract was seen (DOI registry, 22 December 2026); the repository removed the record on 18 December 2026. Open: the value of $\mathbb EN_z$.
- Our progress (verified, from `problems.yaml`): N065 — answered (disproved); see [sheet](problems/N065-en-z-8-3/problem.pdf), `targets/gef-basins/AUDIT.md`.
- Our progress (verified, from `problems.yaml`): N067 — answered; see [sheet](problems/N067-number-m-of-basins-meeting-at-a-local-maximum-me/problem.pdf), `targets/maxima-tail-exponential/AUDIT.md`.

### P037-Q4: Tails of the number $N_z$ of neighbouring basins
- Statement: find the order of decay of $\mathbb P(N_z>N)$ as $N\to\infty$.
- Status: STILL OPEN
- Evidence: No paper studies it (NSV citers and Abreu citers screened).
- Most recent confirmation of openness: only the source, NSV 2007 Question 12.4. No later mention found.
- Best known results now:
  - Nothing proved.
  - **Own heuristics (unverified):**
    - A zero surrounded by $N$ zeros at distance $\approx1$, a $z(z^N-1)$-type overcrowding, costs about $e^{-\frac12N^2\log N}$ (Krishnapur overcrowding), so $\mathbb P(N_z\ge N)\ge e^{-CN^2\log N}$.
    - Long basins (diameter tail $e^{-R(\log R)^{3/2}}$, NSV Thm 1.3) with $\asymp R$ neighbours along the tentacle would give the much larger lower bound $e^{-CN(\log N)^{3/2}}$.
    - No upper bound is known.
- Searches done (2026-12-06): as in P037-Q3, plus the web search "gradient flow … tail number of neighbouring basins answer" → 5, none relevant.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=upper bound: one must show that many boundary saddles force a long or large-perimeter basin;
  suggested angle=check whether NSV's long-basin construction (§9) has $\gtrsim$ diameter-many neighbours. If so, the lower bound $e^{-CN(\log N)^{3/2}}$ is rigorous, and the conjectural answer becomes "same as the diameter tail".
- **Update 2026-12-22 (00:19 PT):** still open in the literature (searches repeated on 2026-12-21; no tail bound for $N_z$). Own results: $e^{-\frac12N^2\log N-4N^2}\le\mathbb P(N_z\ge N)\le Ce^{-cN}$ for $N\ge100$ (`targets/basin-tails/AUDIT.md` for the lower bound, `targets/basin-counts-chains/AUDIT.md` for the upper bound; sheet N066). Open: the order; even the power of $N$ in the exponent.
- **Update 2026-12-22 (05:02 PT):** still open in the literature (searches repeated on 2026-12-22). Own result: $\mathbb P(N_z\ge N)\ge e^{-CN^{7/5}}$ for all $N\ge1$ (`targets/neighbour-tail-lower/AUDIT.md`; sheet N066), so with $\mathbb P(N_z\ge N)\le Ce^{-cN}$ the power of $N$ in the exponent lies between $1$ and $7/5$. The heuristic lower bound $e^{-CN(\log N)^{3/2}}$ from long basins (above) is withdrawn: along a crest without forks a tentacle has only two neighbours, and each further neighbour needs its own saddle. Open: the order.
- **Update 2026-12-22 (06:05 PT):** status unchanged. Complement (`targets/basin-far-area/AUDIT.md`; sheet N066, remark): for the number $X_z$ of independent sample points, one in each unit square, that lie in the basin of $z$, $-\log\mathbb P(X_z\ge N)$ is of order $N^{7/5}$; this proves nothing about $N_z$. It rests on $-\log\mathbb P(|B_z\setminus D(a_z,R)|\ge e^{-T})\asymp R^4T^{-3/2}$, $1\le T\le R^2/\log R$ (in substance partly in NSV, Theorem 4.3, Sections 8.2 and 9.2; analogue for Poisson points in dimension $d\ge3$: S. Chatterjee, R. Peled, Y. Peres, D. Romik, Geom. Funct. Anal. 20 (2010), Theorem 1.2).
- Our progress (verified, from `problems.yaml`): N066 — partial; see [sheet](problems/N066-tails-of-the-number-n-z-of-neighbouring-basins/problem.pdf), `targets/neighbour-tail-lower/AUDIT.md`.

### P037-Q5 / P067-Q11 (second part): Number $M$ of basins meeting at a local maximum: mean $8$ and tails
- Statement: for a Palm-typical local maximum $p$ of $U$, show $\mathbb EM=8$, where $M$ is the number of basins whose closures contain $p$, and find the decay of $\mathbb P(M>m)$.
- Status: PARTIALLY SOLVED
- Evidence:
  - Abreu 2022 (as above): maximum density $1/(3\pi)$ and saddle density $4/(3\pi)$. Identity (2), $\mathbb EM=8$, is explicitly left open there.
  - No citer treats the tails.
- Most recent confirmation of openness: Abreu 2022 (quote in P037-Q3).
- Best known results now:
  - **Own observation:** mass transport gives mean $S$-degree $2\cdot\frac{4/(3\pi)}{1/(3\pi)}=8$ exactly, assuming a.s. no saddle connections. $M\le\deg_S(p)$, with equality unless the same basin touches $p$ in two different corners. That happens only if $p$ is a cut vertex of $S$, or $S$ has a bridge (a loop of $D$) at $p$.
  - So $\mathbb EM=8$ iff these configurations a.s. do not occur.
  - Tails: nothing proved. Heuristic lower bound $e^{-Cm^2}$: a hole of radius $r$ with $\approx er^2$ zeros on its edge, as in the Ghosh–Nishry conditional picture, and one maximum inside. This matches NSV's $z^n-1$ suggestion.
- Searches done (2026-12-06): as in P037-Q3.
- Attack assessment: precision=semi (the mean is precise; "tails" is open-ended); tractability in a 2-day intense effort=medium (mean) / low (tails); key difficulty=excluding cut vertices or bridges of $S$ a.s., or exhibiting one stably;
  suggested angle=same explicit-configuration and structural-stability approach as P037-Q3 (the two are dual).
- **Update 2026-12-22 (00:19 PT):** nothing new in the literature (searches repeated on 2026-12-21). Own results: $\mathbb EM<8$, while the mean number of boundary curves at a maximum is $8$ (`targets/gef-basins/AUDIT.md`); $e^{-Cm\log m}\le\mathbb P(M\ge m)\le Ce^{-cm}$ for $m\ge2$ under the Palm law (`targets/basin-counts-chains/AUDIT.md`; sheet N067). Open: the factor $\log m$ in the exponent.
- **Update 2026-12-22 (05:34 PT):** nothing new in the literature (searches repeated on 2026-12-22). Own result: $e^{-Cm}\le\mathbb P(M\ge m)\le Ce^{-cm}$ for all $m\ge1$ under the Palm law, so $-\log\mathbb P(M\ge m)$ is of order $m$ (`targets/maxima-tail-exponential/AUDIT.md` for the lower bound, `targets/basin-counts-chains/AUDIT.md` for the upper bound; sheet N067). With $\mathbb EM<8$ both parts of the question are answered. Not asked and open: the limit of $\frac1m\log\mathbb P(M\ge m)$.
- **Update 2026-12-22 (06:16 PT):** status unchanged. Another proof of the lower bound, and a deterministic statement: a side crest of $U$ whose level is lower by $h\in[1,3]$ can be attached to a flat crest with a disturbance as small as one likes (`targets/basins-at-maximum-order/AUDIT.md`; sheet N067).
- Our progress (verified, from `problems.yaml`): N067 — answered; see [sheet](problems/N067-number-m-of-basins-meeting-at-a-local-maximum-me/problem.pdf), `targets/maxima-tail-exponential/AUDIT.md`.
- Our progress (verified, from `problems.yaml`): N065 — answered (disproved); see [sheet](problems/N065-en-z-8-3/problem.pdf), `targets/gef-basins/AUDIT.md`.

### P037-Q6 / P067-Q12: Almost-sure topological restrictions on finite parts of the skeleton
- Statement: Are there non-trivial embedded finite configurations of the skeleton $S$ (a planar multigraph with loops) that a.s. never occur? Equivalently, is every finite configuration realized with positive probability?
- Status: STILL OPEN
- Evidence: No paper addresses realizability. HPZ (2021) and Abreu (2022) give only averages.
- Most recent confirmation of openness: ICM 2010 (P067 §2.2.3): "We do not know whether there are any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely." No later statement found.
- Best known results now:
  - Only averaged constraints: mean $S$-degree 8 and mean face degree $8/3$ (from Abreu's densities and Euler's formula).
  - **Own observation (numerics):** loops of $S$ occur, as a saddle whose two ascending separatrices end at the same maximum around a single-saddle basin. Example: square lattice of cell area $\pi$ with two adjacent zeros moved to $\pm1.3$.
  - The configuration is structurally stable, so by local approximation of entire functions by the GEF it has positive probability.
  - This is consistent with NSV's remark that "the graph may have multiple edges and loops".
- Searches done (2026-12-06):
  - arXiv: abs:skeleton AND abs:gradient AND abs:flow AND abs:random → 0.
  - zbMATH: "gravitational allocation zeros" → 0.
  - Web: "gradient flow … skeleton topology … answer" → 5; "gravitational allocation … skeleton possible graphs characterization … resolved" → 5 (ICM, HPZ, PNAS, ETH notes).
- Attack assessment: precision=semi ("non-trivial restriction" needs formalising); tractability in a 2-day intense effort=medium; key difficulty=realizability for all patterns needs a constructive local "gluing" of gradient-flow pieces under the constraint $\Delta U=-2$ (flux identity: mountain area $=\frac12\sum$ zero-corner angles);
  suggested angle=reduce to deterministic realizability for $\log|p|-\frac12|z|^2$ with $p$ polynomial, via local approximation and structural stability. Then test the candidate obstructions numerically: degree-1 or degree-2 maxima, bridges, cut vertices.
- 2026-12-22: literature status unchanged (searches repeated on 2026-12-21: nothing on this question). **Solved by this project** (sheet N068; hostile audit and blind reconstruction VALID, `targets/skeleton-topology-2/AUDIT.md`): yes, when a finite part is a finite set of basins with the graph of their boundaries. Almost surely every vertex of the skeleton has degree at least two, because on a simply connected plane domain of finite area the solution of ΔV = −2 with zero normal derivative and one point sink on the boundary has no critical point. Isthmuses and vertices of degree exactly two occur with positive probability. For finite subgraphs without the information which faces are basins the theorem excludes nothing; that version of the question is not settled by it. Open: a complete description of the configurations of basins that occur.
- 2026-12-22, second entry: literature status unchanged. The version of the question for **finite subgraphs** (some local maxima and some of the edges between them, without the information which faces are basins) is now settled by this project as well (Theorem D on the sheet N068; hostile audit and blind reconstruction VALID, `targets/skeleton-configurations/AUDIT.md`): there is no restriction. Every finite plane multigraph is, up to an orientation-preserving homeomorphism, a finite subgraph of the skeleton with positive probability, and almost surely infinitely often, with at least M zeros in every bounded face for any given M. So the two readings of "finite part" have opposite answers; there is no contradiction, because a vertex of degree one of a subgraph has further edges in the skeleton. References added to the sheet: Jongen–Jonker–Twilt, J. Combin. Theory Ser. B 51 (1991), 256–270 (the graphs that occur for the flow of log|h|, h rational, without the quadratic term); Auroux–Gayet–Mohsen, Math. Ann. 321 (2001), 739–754, Prop. 2. Searches of 2026-12-22 (arXiv, Zenodo, web): nothing on this question. Open: which finite sets of basins occur; subgraphs that have to show all edges between their vertices.
- Our progress (verified, from `problems.yaml`): N068 — answered; see [sheet](problems/N068-almost-sure-topological-restrictions-on-finite-p/problem.pdf), `targets/skeleton-topology-2/AUDIT.md`.

### P037-Q7: Skeletons realized for $N$ uniform points on the sphere
- Statement: describe all skeletons of the gradient flow of $V(z)=\sum_i\log|z-a_i|-\frac N2\log(1+|z|^2)$ on $\widehat{\mathbb C}$ that occur with positive probability for i.i.d. uniform $a_1,\dots,a_N$.
- Status: STILL OPEN
- Evidence: Holden–Peres–Zhai, "Gravitational allocation for uniform points on the sphere", Ann. Probab. 49 (2021), DOI 10.1214/20-aop1452, arXiv:1704.08238. They prove $\mathbb E[\#\text{maxima}]=\Theta(N/\log N)$ and expected allocation distance $O(\sqrt{\log N})$. Quote: "The theorem addresses a question of Nazarov, Sodin, and Volberg [Question 12.6]". This is a quantitative answer only; there is no characterization.
- Most recent confirmation of openness: HPZ 2021 answer only the counting aspect; the web search finds no characterization (2026-12-06).
- Best known results now:
  - $N/(C\log N)\le\mathbb E[\#\max]\le CN/\log N$ (HPZ).
  - **Own observation:** Euler on the sphere gives $\#\text{saddles}=N+\#\max-2$, so the mean number of boundary saddles per basin is $2+\Theta(1/\log N)$.
- Searches done (2026-12-06):
  - OpenAlex: cites:W2080797741 → 71 (HPZ found).
  - arXiv: abs:allocation AND abs:zeros AND abs:gaussian → 69; abs:allocation AND abs:zeros AND cat:math.PR → 22.
  - Web: "gravitational allocation uniform points sphere skeleton possible graphs characterization Question 12.6 Nazarov Sodin Volberg resolved" → 5 (HPZ, PNAS, ICM, ETH notes).
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium (small $N$) / low (full characterization); key difficulty=finite-dimensional, but the configuration space is large and the answer may be "all connected sphere multigraphs with $N$ faces";
  suggested angle=exhaustive numerics for $N\le6$ (sample configurations, compute critical points and separatrices). Conjecture a characterization, then prove sufficiency by explicit perturbative constructions.
- 2026-12-22 (PT): status unchanged (STILL OPEN); partial result of this project: for every N ≥ 2 and every Morse–Smale configuration every vertex of the skeleton has degree at least two; for N = 3 the skeleton is almost surely the figure-eight, the theta graph or the digon with a loop (`targets/skeleton-sphere-pendant/AUDIT.md`; earlier: `paper/sphere-skeletons`). Open: whether the digon with a loop occurs for N = 3; N ≥ 4.
- 2026-12-22 (PT): status unchanged (STILL OPEN); N = 3 is answered completely by this project: exactly the figure-eight (one local maximum) and the theta graph (two local maxima) are realized with positive probability; for almost every triple the two descending separatrices of every saddle end at the two points nearest to it (`targets/skeleton-sphere-three/AUDIT.md`). Open: N ≥ 4.
- 2026-12-22 (PT): status unchanged (STILL OPEN); results of this project for every N (`targets/skeleton-sphere-general/AUDIT.md`): the skeletons with one vertex are exactly the duals of the plane trees with N vertices; for every N ≥ 4 some skeleton has a vertex of degree two; for every N ≥ 13 the skeleton has an isthmus with positive probability; for all large N every finite plane multigraph is a subgraph of some skeleton (all with positive probability). Almost surely every vertex has degree at least two (before: for Morse–Smale configurations). The known necessary conditions (N faces, at most 2N−4 vertices, degrees at least two) are not sufficient for N = 3. Open: the list of all skeletons for N ≥ 4; whether almost every configuration of N ≥ 4 points is Morse–Smale.
- Our progress (verified, from `problems.yaml`): N069 — partial; see [sheet](problems/N069-skeletons-realized-for-n-uniform-points-on-the-s/problem.pdf), `targets/skeleton-sphere-general/AUDIT.md`.

### P038-Q1: Common approach to BM1 (positive majorants) and BM2 (majorants vanishing on Λ)
- Statement: Find a single method, ideally the real-variable Hilbert-transform method of Havin–Mashreghi–Nazarov, that proves both:
  - BM1: admissibility of ω with log(1/ω) ∈ L¹(dP) and Lipschitz log(1/ω);
  - the hard half of BM2: for r > BM(Λ) there is a nonzero ψ ∈ PW_{2πr} vanishing on Λ.

  The method should not pass through the multiplier theorem.
- Status: UNCLEAR. The question is vague and programmatic, as the instructions require for this status. In substance it has not been achieved: every known proof of BM2 still goes through BM1 or the multiplier theorem.
- Evidence:
  - Makarov–Poltoratski, "Beurling–Malliavin theory for Toeplitz kernels", Invent. Math. 180 (2010), arXiv:math/0702497, reformulate BM2 through Toeplitz kernels and meromorphic inner functions. They say BM1 is "(so far) a necessary step in the proof of BM2".
  - Related work that does not address Q1:
    - Vasilyev, Anal. PDE 17 (2024) 3355–3369, arXiv:2203.16674: a real-variable BM majorant theorem for log(1/ω) ∈ L¹(dP) ∩ V_β.
    - Vasilyev, Math. Ann. 391 (2025), arXiv:2306.12397: a multidimensional (radial) BM theorem.
    - Bergman, arXiv:2512.07271 (radial BM multiplier theorem via a lifting trick) and arXiv:2509.21229 (inner approximations of doubling weights, with applications to BM theory in Toeplitz kernels).
    - L. Wei, arXiv:2611.35593: characterization of weights admitting radial BM multipliers in ℝ^d.
- Most recent confirmation of openness:
  - A. Poltoratski, arXiv:2608.28801 (2026 lecture notes): "The non-triviality half of the theory passes through a generalization of the famous Beurling-Malliavin multiplier theorem."
  - Limani, arXiv:2604.24900 (2026 lecture notes): the BM2 proof "hinges on the BM-Multiplier Theorem".
- Best known results now:
  - BM1 has many proofs: Beurling–Malliavin, Redheffer, de Branges, Kargaev, Koosis, Havin–Mashreghi–Nazarov (real-variable), Makarov–Poltoratski.
  - Every BM2 proof (Beurling–Malliavin, Redheffer, Koosis, de Branges, Makarov–Poltoratski) uses BM1 or the multiplier theorem.
- Searches done:
  - OpenAlex title search "Beurling-Malliavin multiplier theorem: the seventh proof" (46); the paper is W1608799198 (DOI 10.1090/S1061-0022-06-00926-5).
  - OpenAlex citing works of W1608799198: 43, all scanned.
  - arXiv `all:Beurling AND all:Malliavin`: 27.
  - OpenAlex full text "Beurling-Malliavin": 237.
  - WebSearch ×1 (paraphrased: "new proof second Beurling-Malliavin theorem without multiplier theorem").
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=the hard half of BM2 needs a multiplier that kills a Cartwright-class function on Λ, which is exactly what BM1 supplies; suggested angle=run the Havin–Mashreghi–Nazarov "pits and hills" construction directly on majorants of the form min(1, dist(x, Λ))·(smoothing), with the logarithmic integral controlled by the BM density.
- 2026-12-22: **SOLVED by this project (verified: hostile audit and blind reconstruction; sheet N150, `targets/beurling-malliavin-common-method/AUDIT.md`; second proof, printed on the sheet: `targets/bm-common-approach/AUDIT.md`).** One formula, u(x) = ∫ k((x−t)/L(t)) (Σ_{λ∈Λ} δ_λ + dt) with an explicit kernel k and a scale function L, and a one-sided test in the pattern of Mashreghi–Nazarov–Havin give, for Ω ≥ 0 Lipschitz with finite logarithmic integral and σ > D*(Λ) (= 2BM(Λ)), a nonzero f ∈ L² with spectrum in [0, σ], f|_Λ = 0 and |f| ≤ e^{−Ω}. Λ = ∅ is BM1, Ω = 0 the hard half of BM2; neither BM1 nor the multiplier theorem is used. Also: finite energy with prescribed zeros, and a criterion for full admissibility of smoothed majorants by heavy dyadic intervals. The question asks for a method, so "solved" is a judgement. The literature status stays UNCLEAR: in print every proof of BM2 that we found uses BM1 or the multiplier theorem. Added to the evidence: R. M. Redheffer, Adv. Math. 24 (1977), 1–62 (after Theorem 78, which follows from BM2 and implies it: "doubtful that an elementary proof of Theorem 78 will be found"); B. N. Khabibullin, monograph (Russian), Ufa, 2011, pp. 40–41 (all known proofs of BM2 use the multiplier theorem; Redheffer had posed the problem of a direct elementary proof); dual criteria for zero sets by Khabibullin and coauthors (arXiv:1104.2683; St. Petersburg Math. J. 26 (2015), 319–340; arXiv:2012.12660); P. Koosis, Ann. Sci. École Norm. Sup. 16 (1983), 375–407 (criterion for even positive majorants) and Ann. Inst. Fourier 44 (1994), 729–766 (scale of variable width for BM1).
- Our progress (verified, from `problems.yaml`): N150 — answered; see [sheet](problems/N150-common-approach-to-bm1-positive-majorants-and-bm/problem.pdf), `targets/bm-common-approach/AUDIT.md`.

### P038-Q2: Real-variable proof of the Beurling–Malliavin "energy" theorem
- Statement: Using the real-variable (Hilbert-transform) method of Havin–Mashreghi–Nazarov, prove the Beurling–Malliavin theorem in the form stated in P038 (§3.4, p. 730): if Ω = |log ω| ∈ L¹(dP) and the Dirichlet-type energy E(Ω/x) < ∞, then for every p ∈ [1, ∞) the space L^p_ω contains a nonzero function with spectrum of arbitrarily small width, and (p = ∞) for every ε > 0 the regularized majorant ω_ε(x) = |Ext ω|(x + iε) is fully admissible (ω itself if Ω ∈ Lip₁(ℝ)).
- Status: STILL OPEN.
- Evidence:
  - No elementary or real-variable proof of the energy theorem has been found in the literature (for the solution of this project see the last line of this block).
  - The real-variable method has been extended only from Lipschitz Ω to the classes V_β: I. Vasilyev, "A generalization of the Beurling–Malliavin majorant theorem", Anal. PDE 17 (2024) 3355–3369, arXiv:2203.16674. Theorem 1.1 covers Ω ∈ L¹(dP) ∩ V_β, meaning Ω is β-Hölder on each dyadic block J_j with constants κ_j satisfying Σ_j 2^{−|j|} κ_j^{1/(1−β)} < ∞. This class does not contain general finite-energy Ω.
  - The Belov–Havin survey, arXiv:1309.7130, gives no elementary proof.
- Most recent confirmation of openness: Limani, arXiv:2604.24900 (April 2026), on BM1 under the energy condition: "The proof is, again, long, and we refer the reader to [Koosis] and [Havin–…] for details."
- Best known results now:
  - The energy theorem is known only by the original energy and potential-theoretic proofs (Beurling–Malliavin; Koosis, *The Logarithmic Integral II*; Havin–Jöricke).
  - The real-variable method covers Lipschitz Ω (Havin–Mashreghi–Nazarov 2005) and V_β (Vasilyev 2024).
- Searches done:
  - OpenAlex citing works of W1608799198: 43, scanned.
  - OpenAlex full text: "energy theorem of Beurling and Malliavin" (0); "elementary proof of the Beurling-Malliavin" (0); "Beurling-Malliavin" (237).
  - arXiv `all:Beurling AND all:Malliavin`: 27.
  - WebSearch ×1 (paraphrased: "elementary proof Beurling Malliavin theorem energy condition Dirichlet integral").
- Attack assessment: precision=semi (the theorem is precise, but "elementary method" is informal); tractability in a 2-day intense effort=low–medium; key difficulty=finite energy gives only L²-type control of the oscillation of Ω, while the "pits" construction needs pointwise Hölder or Lipschitz control; suggested angle=split a finite-energy Ω into a V_β part plus a part of small energy, and handle the second part by an L² Hilbert-transform estimate (a Besov-type extension of Vasilyev's argument).
- 2026-12-22: **SOLVED by this project (verified: hostile audit and blind reconstruction; sheet N151, `targets/beurling-malliavin-real-variable/AUDIT.md`).** The energy theorem has a proof in the pattern of Mashreghi–Nazarov–Havin with real-variable means only: an explicit majorant Ω₁ with (hΩ₁)′ ≥ −η (bounded from below only), a test that needs no upper bound, and their formula for f. It gives 1 ≤ p < ∞ and full admissibility of every ω_ε. The literature status is unchanged (no such proof found elsewhere). To be added to the references: one-sided majorants in potential-theoretic form, P. Koosis, Ann. Inst. Fourier 33 (1983), 67–107, §2 (Lemma 5) and §5; N. Makarov, A. Poltoratski, Invent. Math. 180 (2010), 443–480, §5.1–5.2.
- Our progress (verified, from `problems.yaml`): N151 — answered; see [sheet](problems/N151-real-variable-proof-of-the-beurling-malliavin-en/problem.pdf), `targets/beurling-malliavin-real-variable/AUDIT.md`.

### P039-Q1 / P046-Q1 / P059-Q1: Global regularity or blow-up for supercritical dissipative SQG ($0<\alpha<\frac12$)
- Statement: Take $\theta_t+u\cdot\nabla\theta+(-\Delta)^{\alpha}\theta=0$, $u=\nabla^\perp(-\Delta)^{-1/2}\theta$, on $\mathbb T^2$ or $\mathbb R^2$ with fixed $0<\alpha<\frac12$. Is every solution with smooth data global and smooth, or does some smooth datum blow up in finite time? (P039-Q1 and P059-Q1 also include the endpoint $\alpha=0$. That case is the inviscid problem; see the P046-Q2 / P071-Q1 block.)
- Status: STILL OPEN
- Evidence: No paper proves global regularity for large data at any fixed $\alpha<\frac12$, and none constructs a singularity. Every 2024–2026 paper found treats a special regime or a special class of data; they are listed under "Best known results now".
- Most recent confirmation of openness:
  - A. Kumar, "Asymptotic study of supercritical generalized SQG equations in critical Sobolev spaces", arXiv:2605.13176 (May 2026), abstract: "global regularity remains an outstanding open problem in the supercritical regime".
  - D. Guo, X. Luo, "Norm inflation for the critical SQG equation", arXiv:2512.08816 (IMRN 2026, DOI 10.1093/imrn/rnag108), on the supercritical regime: "Global regularity remains open in general".
  - "Global large, smooth solutions of the 2D surface quasi-geostrophic equations", arXiv:1911.08210v3 (2026 revision): "whether or not classical solutions to the supercritical dissipation SQG equation can develop finite time singularities remains an outstanding open problem".
  - Bulut–Dong, IMRN 2024 (DOI 10.1093/imrn/rnae253, arXiv:2402.19439): "achieving global well-posedness for large initial data remains open".
  - Also listed as open (2026) in an online open-problem database, entry OP-00646.
- Best known results now:
  - $\alpha=\frac12$: global regularity (Kiselev–Nazarov–Volberg 2007; Caffarelli–Vasseur 2010).
  - Logarithmically supercritical dissipation: global regularity (Dabkowski–Kiselev–Vicol, Nonlinearity 2012; Dabkowski–Kiselev–Silvestre–Vicol, Anal. PDE 2014).
  - A data-dependent window (Coti Zelati–Vicol, IUMJ 65 (2016), DOI 10.1512/iumj.2016.65.5807). If $\|\theta_0\|_{L^2}^{\gamma/2}\|\theta_0\|_{\dot H^2}^{1-\gamma/2}\le R$, there is global regularity for every dissipation order $\gamma=2\alpha\in[\gamma_1(R),1)$.
  - Leray–Hopf weak solutions become smooth eventually, for every $\alpha\in(0,\frac12)$ (Silvestre, Ann. IHP AN 2010; Dabkowski, GAFA 2011).
  - The singular set has bounded dimension (Colombo–Haffter, Ann. PDE 2021).
  - Global solutions exist in special cases:
    - small data in critical spaces;
    - small perturbations of large radial data (Bulut–Dong 2024);
    - specially constructed large data (arXiv:1911.08210);
    - large dispersive forcing (Cannone–Miao–Xue, Proc. LMS 2013).
- Searches done (2026-12-06):
  - OpenAlex citing works: P039 (530, titles keyword-filtered), P046 (198), P059 (40).
  - OpenAlex fulltext "supercritical quasi-geostrophic": 171.
  - arXiv `all:"supercritical" AND all:"quasi-geostrophic" AND all:"global regularity"`: 11.
  - arXiv `all:"supercritical SQG"`: 7.
  - zbMATH "supercritical quasi-geostrophic global regularity": 33.
  - MathOverflow "supercritical quasi-geostrophic": 0.
  - WebSearch "supercritical dissipative SQG global regularity large data open problem 2026": 5 links, all saying open.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=no controlled quantity is critical or subcritical when $\alpha<\frac12$ (the $L^\infty$ maximum principle is supercritical); suggested angle=none realistic in 2 days (at most, widen the data-dependent window of Coti Zelati–Vicol).
- 2026-12-22 (06:18 PT): status unchanged, STILL OPEN. Own partial result for the equation **with a force** (`targets/sqg-dissipative-blowup/AUDIT.md`; hostile audit and blind reconstruction, two different proofs, one of them elementary): for all sufficiently small α > 0 (α < 3·10⁻⁷ in the elementary proof) there are solutions of θ_t + u·∇θ + (−Δ)^αθ = f on 𝕋² that are smooth for t < T with ∫₀^T‖∇θ‖_∞dt = ∞, where f is smooth for t < T, continuous up to the time T with values in C^{1,ε}, and arbitrarily small there. Without a force nothing is known for any α ∈ (0,½). References added on the sheet: D. Li, J. Rodrigo, Comm. Math. Phys. 286 (2009), 111–124 (generalized SQG in which radial solutions move); D. Córdoba, L. Martínez-Zoroa, arXiv:2309.08495 (3D Euler with a force in C^{1,1/2−ε}); D. Córdoba, L. Martínez-Zoroa, F. Zheng, Arch. Ration. Mech. Anal. 250 (2026), 38 (hypodissipative Navier–Stokes with a force); arXiv:2608.17192 (forced generalized SQG, SQG itself excluded); P. Constantin, A. Tarfulea, V. Vicol, Comm. Math. Phys. 335 (2015), 93–141 (forced critical SQG); L. Silvestre's manuscript (N169).
- Our progress (verified, from `problems.yaml`): N164 — partial; see [sheet](problems/N164-global-regularity-or-blow-up-for-supercritical-d/problem.pdf), `targets/sqg-dissipative-blowup/AUDIT.md`.

### P039-Q2: Sharpness of the KNV double-exponential gradient bound for critical SQG
- Statement: For critical SQG ($\alpha=\frac12$), KNV prove $\|\nabla\theta(t)\|_\infty\le C\|\nabla\theta_0\|_\infty\exp\exp(C\|\theta_0\|_\infty)$. What is the true growth of $G(M)=\sup\{\sup_t\|\nabla\theta(t)\|_\infty/\|\nabla\theta_0\|_\infty:\ \|\theta_0\|_\infty\le M\}$? In particular, is the double exponential sharp?
- Status: PARTIALLY SOLVED
- Evidence:
  - H. Choi, "Global well-posedness of slightly supercritical SQG equations and gradient estimate", Nonlinearity 36 (2023), DOI 10.1088/1361-6544/acc2a6, arXiv:2112.06416.
    - Main Theorem 2 (critical SQG on $\mathbb R^2$, Schwartz data): for every $\gamma>1$, $\|\nabla\theta\|_{L^\infty_{t,x}}\le C_\gamma\|\nabla\theta_0\|_\infty\exp(C_\gamma\|\theta_0\|_\infty^{\gamma})$. So the double exponential is not sharp, at least on $\mathbb R^2$. KNV work on $\mathbb T^2$, and the periodic case of Choi's argument is not written out.
    - Choi remarks: "we do not know how to improve it to $C\exp(C\|\theta_0\|_{L^\infty})$."
  - No lower bound on $G(M)$ beyond the trivial $G(M)\ge1$ was found. The $H^1$ norm-inflation results of Guo–Luo (arXiv:2512.08816) are not lower bounds on $G(M)$.
- Most recent confirmation of openness: Choi 2023 (quoted above). Choi's paper has only 2 citing works in OpenAlex, and neither touches the bound.
- Best known results now: $1\le G(M)\le\exp(C_\gamma M^{\gamma})$ for every $\gamma>1$ on $\mathbb R^2$ (Choi); $G(M)\le\exp\exp(CM)$ on $\mathbb T^2$ (KNV).
- Searches done (2026-12-06):
  - arXiv `all:"critical" AND all:"quasi-geostrophic" AND all:"double exponential"`: 1 (Choi).
  - OpenAlex fulltext "double exponential bound for the gradient": 0.
  - OpenAlex fulltext "critical SQG double exponential": 0.
  - zbMATH "critical quasi-geostrophic gradient exponential bound": 1.
  - OpenAlex citing works of Choi 2023: 2.
  - WebSearch "critical dissipative SQG gradient bound double exponential sharp lower bound Kiselev Nazarov Volberg improved": 5 links (KNV and Choi only).
- Attack assessment: precision=precise for "is the double exponential sharp" (already answered no), semi for "true growth"; tractability in a 2-day intense effort=medium for a lower bound, low for closing the gap; key difficulty=no quantified mechanism for large gradient growth under critical dissipation; suggested angle=heuristic: a hyperbolic saddle of strain $\sim M/\ell$ compresses level sets until dissipation wins at scale $\sim\ell/M$, which suggests $G(M)\gtrsim M$ and possibly polynomial growth; make this rigorous over the short time $O(\ell\log M/M)$, and separately try to remove the restriction $\gamma>1$ in Choi's argument.
- Addition of 2026-12-22 (status unchanged, PARTIALLY SOLVED): upper bound $G(M)\le Ce^{CM}$ known: C. Miao, L. Xue, J. Differential Equations 252 (2012), 792–818, Theorem 1.1 with $\alpha=1$ ($\mathbb R^2$); M. Dabkowski, A. Kiselev, L. Silvestre, V. Vicol, Anal. PDE 7 (2014), 43–72, Section 3 with $m(r)=c/r$ ($\mathbb T^2$, not stated there). Lower bound $G(M)\ge c(M/\log M)^{1/2}$ for large $M$ on both domains: this project, verified, `targets/sqg-gradient-growth-2/AUDIT.md`. That $G\to\infty$ without a rate also follows from the estimates of Guo–Luo (IMRN 2026). Open: the true growth of $G$.
- Addition of 2026-12-22, 13:40 PT (status unchanged, PARTIALLY SOLVED): lower bound of this project improved. For every $\alpha<\frac23$, $G(M)\ge c_\alpha M^\alpha$ for large $M$, on $\mathbb T^2$ and $\mathbb R^2$ (`targets/sqg-gradient-growth-4/AUDIT.md`; before: $c(M/\log M)^{1/2}$). So $c_\alpha M^\alpha\le G(M)\le Ce^{CM}$. Open: the true growth, in particular whether $G$ is bounded by a power of $M$.
- Our progress (verified, from `problems.yaml`): N165 — partial; see [sheet](problems/N165-sharpness-of-the-knv-double-exponential-gradient/problem.pdf), `targets/sqg-gradient-growth-4/AUDIT.md`.

### P040-Q1 / P067-Q15: Improve $c(\varepsilon)\gtrsim\varepsilon^{15}$ in the exponential concentration of $N(f_n)/n^2$
- Statement: In $\mathbb P\{|N(f_n)/n^2-a|>\varepsilon\}\le C(\varepsilon)e^{-c(\varepsilon)n}$ for Gaussian spherical harmonics of degree $n$ (Nazarov–Sodin, Amer. J. Math. 131 (2009)), prove $c(\varepsilon)\ge c_0\varepsilon^{p}$ for some $p<15$. The best $p$ is unknown.
- Status: STILL OPEN in the literature; solved by this project (the optimal exponent is $1$), see the last line of this block.
- Evidence: The exponent in the literature is still about 15–16:
  - $\varepsilon^{15}$ in Nazarov–Sodin 2009;
  - Rozenshein (IMRN 2017) carries the method to arithmetic random waves, with no better $\varepsilon$-dependence;
  - L. Priya, "Concentration for nodal component count of Gaussian Laplace eigenfunctions", Ann. IHP Probab. Stat. (2026), DOI 10.1214/25-aihp1574, arXiv:2012.10302, proves concentration on growing balls (planar monochromatic wave) and on near-wavelength balls (spherical and arithmetic harmonics) with exponent $\varepsilon^{15.625}$. She notes that a union bound "recovers Result 1 (with ε^{16} in the exponent instead of ε^{15} as in Result 1)".
  
  No improvement found in the 204 citing works of P040 or in the full-text searches. Sodin's 2020 slides restate $\varepsilon^{15}$.
- Most recent confirmation of openness: Priya 2026 (quoted above; best exponent still $\ge15$). McAuley, "Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association", arXiv:2601.04002 (Jan 2026), says the NS and Priya concentration results "rely heavily on specific properties of Laplace eigenfunctions" and gives no better $\varepsilon$-dependence.
- Best known results now: $p=15$ (NS 2009); $p=15.625$ for the local versions (Priya). Heuristic lower limit (my own, unverified): forcing $f_n$ to be dominated by the zonal harmonic on a cap of radius $\delta$ costs about $e^{-c\delta n}$ and lowers $N/n^2$ by about $\delta^2$. That suggests $c(\varepsilon)\lesssim\sqrt\varepsilon$, so the optimal $p\ge1/2$; the catalog's guess $p=2$ is consistent with this.
- Searches done: P040 citing works (204, all scanned); OpenAlex full-text "Nazarov-Sodin constant" 8; zbMATH "nodal domains random spherical harmonics" 10; arXiv `all:"Nazarov-Sodin" AND all:"variance"` 0; WebSearch "exponential concentration number of nodal components Kostlan stationary Gaussian field dimension two" (5); TeX source of arXiv:2012.10302 read. Dec 6, 2026.
- Attack assessment: precision=precise (as "any $p<15$"); tractability in a 2-day intense effort=medium; key difficulty=the power accumulates from several $\varepsilon$-dependent choices (scale parameters, exceptional sets in the stability of $N$ under perturbation, Lévy concentration on $\mathbb S^{2n}$), and each must be made polynomially cheaper;
  suggested angle=redo the NS proof while tracking every loss, and replace the "stable component" counting by Kac–Rice control of near-degenerate saddles (as in NS 2020) to make the Lipschitz control close to linear. Any $p$ also gives $\operatorname{Var}N(f_n)\lesssim n^{4-2/p}$.
- 2026-12-22 (03:07 PT): literature status unchanged (STILL OPEN; searches repeated: arXiv, Crossref, all works since 2023 that cite Nazarov–Sodin 2009, Rozenshein or Priya; no exponent below $15$). **Solved by this project: the optimal exponent is $1$** (sheet N087; hostile audit and blind reconstruction VALID, `targets/nodal-concentration-exponent/AUDIT.md`). For small $\varepsilon$ and $n\ge n_0(\varepsilon)$: $\mathbb P\{|N(f_n)/n^2-a|>\varepsilon\}\le2\exp(-c\,\varepsilon n/\log^{5/2}(1/\varepsilon))$ and $\mathbb P\{N(f_n)/n^2<a-\varepsilon\}\ge e^{-C\varepsilon n}$, with absolute constants. So the lines above on the heuristic limit $p\ge1/2$ and on the guess $p=2$ are superseded. A bound with exponent $p$ gives $\operatorname{Var}N(f_n)\lesssim n^{4-2/p}$ only if it is uniform in $n$; the new one is not. Earlier result, uniform in $n$: $p=3+\gamma$ (`targets/nodal-concentration/AUDIT.md`). Open: $p=1$ itself.
- Our progress (verified, from `problems.yaml`): N087 — answered; see [sheet](problems/N087-improve-c-15-in-the-exponential-concentration-of/problem.pdf), `targets/nodal-concentration-exponent/AUDIT.md`.

### P040-Q2 / P067-Q16: Variance $\sim bn^2$ and Gaussian fluctuations of $N(f_n)$ (Bogomolny–Schmit)
- Statement: For Gaussian spherical harmonics $f_n$, prove $\operatorname{Var}N(f_n)\sim bn^2$ for some $b>0$ (or at least $\asymp n^2$), and a CLT for $N(f_n)$.
- Status: STILL OPEN
- Evidence:
  - Spherical harmonics: only $n^\sigma\lesssim\operatorname{Var}N(f_n)\lesssim n^{4-2/15}$. The lower bound (small, unquantified $\sigma$) is NS, J. Math. Phys. 61 (2020) = P127; the upper bound comes from the $\varepsilon^{15}$ concentration.
  - Planar monochromatic analogue (random plane wave in a box of side $R$): $\operatorname{Var}\le cR^{7/2}$ at all levels (Beliaev–McAuley–Muirhead, Ann. IHP Probab. Stat. 2025, DOI 10.1214/23-aihp1430, arXiv:2303.07823). Quote: "for the nodal set of the RPW the attained bound cR^{7/2} improves the previously best-known bound cR^{4−1/8} [Priya] (and moreover is valid at all levels)". At nonzero levels $\operatorname{Var}\ge cR^3$ under a derivative condition (BMM, Probab. Math. Phys. 2022, arXiv:1908.10708). The nodal level is expected to be anomalous: Bogomolny–Schmit predict volume-order variance there.
  - Short-range fields (another universality class): $\operatorname{Var}\sim\sigma^2R^d$ with $\sigma>0$ and a CLT at all levels, nodal included (BMM, Ann. Probab. 2024, DOI 10.1214/23-aop1672, arXiv:2205.09085; McAuley 2026).
- Most recent confirmation of openness: McAuley, arXiv:2601.04002 (Jan 2026): "For fields with slower covariance decay (i.e., long-range dependence), precise asymptotics have not been established, but lower and upper bounds are known". BMM 2025: "one might expect that for the monochromatic random wave the variance has super-volume scaling ≍ R^{d+1} for most levels, with the possibility of anomalous levels with lower-order variance. Again it is unclear whether a CLT holds in this case." Sodin (2020 slides): "The Bogomolny and Schmit prediction Var[N(f_n)] ∼ n² remains widely open."
- Best known results now: on $\mathbb S^2$, $n^\sigma\lesssim\operatorname{Var}\lesssim n^{4-2/15}$; random plane wave, $\operatorname{Var}\lesssim R^{7/2}$; no CLT for the monochromatic or spherical case.
- Searches done: citing works of P040 (204), P067 (38) and P127 (14); zbMATH "number of nodal domains variance" 4; OpenAlex full-text "number of nodal domains of random spherical harmonics" 34 and "random plane wave" 97; WebSearch "variance number of nodal domains random spherical harmonics Bogomolny-Schmit n^2 proof" (5). Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (full statement); key difficulty=level 0 is critical, and there is no RSW or quasi-independence for oscillating $|x|^{-1/2}$ correlations;
  suggested angle=attack the intermediate upper bound of P127-Q1(a), i.e. $n^{7/2}$, below.
- 2026-12-21: status unchanged (STILL OPEN). The exact form (a) may be false by a power of $\log n$: Beliaev, Probab. Surv. 20 (2023), Conjecture 6.5 ("possibly up to a polylogarithmic factor"); the number of critical points of $f_n$ has variance of order $n^2\log n$ (Cammarota–Wigman 2017). Conditional remark on the sheet N088 (proof on N096, `targets/nodal-variance-lower/AUDIT.md`): if one fixed zonal harmonic added to $f_n$ changes $\mathbb EN$ by at least $c\log n$ for infinitely many $n$, then (a) fails. This condition is open.
- 2026-12-22: status unchanged (STILL OPEN). Bounds of this project (sheets N096 and N088; `targets/nodal-variance-lower/AUDIT.md`): $cn/\log n\le\operatorname{Var}N(f_n)\le C_\gamma n^{10/3+\gamma}$, and for the number of components of diameter at most $\rho/n$, $\rho>2j$ fixed, variance between $cn^2$ and $Cn^2\log n$. They do not decide (a) or (b).
- 2026-12-22 (02:40 PT): status unchanged (STILL OPEN) for all components. Partial result of this project for the components of bounded size (sheet N088; `targets/nodal-small-components-clt/AUDIT.md`): for fixed $\rho$ the number $N_\rho(f_n)$ of components of diameter at most $\rho/n$ is $\mathbb EN_\rho+b_\rho n(n+1)\int(f_n^4-6f_n^2+3)+O(n)$ in $L^2$; so $\operatorname{Var}N_\rho=576\,b_\rho^2n^2\log n+O(n^2)$, with a central limit theorem if $b_\rho\ne0$ (simulations: $b_\rho<0$). For these components the analogue of $\sim bn^2$ fails by a factor $\log n$ if $b_\rho\ne0$. Known before for the nodal length and the number of critical points (Marinucci–Rossi–Wigman 2020; Cammarota–Marinucci 2022).
- 2026-12-22 (03:02 PT): status unchanged (STILL OPEN) for all components. For the components of bounded size the condition $b_\rho\ne0$ is proved near the threshold (sheet N088, proposition; `targets/nodal-small-components-clt/AUDIT.md`): there is $\delta>0$ with $b_\rho<0$ for all $\rho\in(2j,2j+\delta)$, $j$ the first zero of $J_0$; so for these $\rho$ the variance has the exact order $n^2\log n$ and the central limit theorem holds. $\delta$ is not explicit; for other $\rho$ only simulations.
- 2026-12-22 (02:42 PT): status unchanged (STILL OPEN). The bounds of this project for all components are now $cn\le\operatorname{Var}N(f_n)\le Cn^3$ with absolute constants (sheet N096; `targets/nodal-variance-lower/AUDIT.md`, part E, and `targets/nodal-variance-cubic/`). They do not decide (a) or (b).
- 2026-12-22 (02:59 PT): status unchanged (STILL OPEN). The upper bound of this project for all components is now $Cn^{5/2}$ (sheet N096, Theorem 3; `targets/nodal-variance-cubic/AUDIT.md`). It does not decide (a) or (b).
- 2026-12-22 (04:44 PT): status unchanged (STILL OPEN) for all components. For the components selected by their length the same is proved (sheet N088, Proposition 2; `targets/nodal-short-components/AUDIT.md`): the number of components of length at most $(2\pi j+\eta)/n$, with a continuous cut-off, has the variance $576\,b_\eta^2n^2\log n+O(n^2)$ with $b_\eta<0$ for $0<\eta\le\eta_0$, and the central limit theorem holds without a condition; $b_\eta=-(\frac1{24}+o(1))(\log\frac1\eta/\log\log\frac1\eta)^2\nu_\eta(0)$. $\eta_0$ is not explicit.
- Our progress (verified, from `problems.yaml`): N088 — partial; see [sheet](problems/N088-variance-bn-2-and-gaussian-fluctuations-of-n-f-n/problem.pdf), `targets/nodal-small-components-clt/AUDIT.md`.

### P043-Q1, P077-Q1: real-variable two-weight characterization for Calderón–Zygmund operators (background)
- Statement: Characterize the weights (or measures) for which a CZO T (Riesz transforms, general CZOs, 1 < p < ∞) is bounded L^p(u) → L^p(v) by real-variable conditions; also find a Cotlar–Sadosky-type criterion beyond the Hilbert transform.
- Status: PARTIALLY SOLVED.
- Evidence:
  - Hilbert transform, p = 2: solved (LSSUT 2014; Lacey 2014; Hytönen 2018; see P024-Q2).
  - Vector Riesz transforms with doubling-type measures: M. Lacey and B. Wick, "Two weight inequalities for Riesz transforms: uniformly full dimension weights", arXiv:1312.6163.
  - General smooth CZOs with doubling weights: M. Alexis, E. Sawyer and I. Uriarte-Tuero, "A T1 theorem for general smooth Calderón–Zygmund operators with doubling weights, and optimal cancellation conditions, II", J. Funct. Anal. 285 (2023) 110139, DOI 10.1016/j.jfa.2023.110139 (partial).
  - The energy condition is not necessary for some CZOs: E. Sawyer, C.-Y. Shen and I. Uriarte-Tuero, "Energy counterexamples in two weight Calderón–Zygmund theory", Int. Math. Res. Not. IMRN 2021, 16273–, DOI 10.1093/imrn/rnz269.
  - p ≠ 2, Hilbert: the scalar T1 theorem fails (Alexis–Sawyer–Uriarte-Tuero, J. Anal. Math. 156 (2025) 27–33).
  - p ≠ 2, doubling: M. Alexis, E. Sawyer and I. Uriarte-Tuero, "The scalar T1 theorem for pairs of doubling measures fails for Riesz transforms when p not 2", J. Lond. Math. Soc. 113 (2026), DOI 10.1112/jlms.70385, arXiv:2308.15739. They also prove a quadratic T1 theorem for vector Riesz transforms and doubling measures, improving E. Sawyer and B. Wick, J. Geom. Anal. 35 (2025), 44.
  - No Cotlar–Sadosky analogue for other CZOs was found.
- Most recent confirmation of openness: Alexis–Sawyer–Uriarte-Tuero, J. Lond. Math. Soc. 113 (2026): "In the case that σ and ω are doubling measures, this result was extended to vector Riesz transforms in [LaWi], and partial progress towards a T1 theorem for Calderón-Zygmund operators was made in [SaShUr7, AlSaUr]."
- Best known results now: complete for H with p = 2. Doubling measures: vector Riesz transforms (p = 2), quadratic T1 (p ≠ 2), partial results for general CZOs. For p ≠ 2 the scalar testing characterization fails.
- Searches done: OpenAlex "two weight inequality Riesz transforms characterization general measures open problem" (2195), "Two weight inequalities for Riesz transforms: uniformly full dimension weights" (3739), "energy conditions are not necessary Riesz transform two weight" (3262), "T1 theorem for the Riesz transforms fails p not 2 Alexis Sawyer Uriarte-Tuero" (4), "Sawyer Wick quadratic T1 doubling measures two weight" (8), "Energy counterexamples in two weight Calderón-Zygmund theory" (225); citing works of P077 (36); source of 2308.15739 grepped. 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=famous problem (Riesz transforms with general measures); suggested angle=none for a short effort.
- 2026-12-22: status word unchanged (PARTIALLY SOLVED). **New: the vector of Riesz transforms, p = 2, arbitrary measures (preprint).** J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 (19 December 2026, unrefereed; automated assistance disclosed by the authors), Theorem 1.1: the two tests on indicators of cubes characterize boundedness. Complete proof read by two readers, no gap (`catalog/recheck/sweep2_A.md`, `catalog/recheck/second_check_N017.md`). *Correction to the evidence above:* the T1 theorem for smooth CZOs and doubling weights of J. Funct. Anal. 285 (2023) 110139 was weakened by a corrigendum, J. Funct. Anal. 287 (2024), 110531 (arXiv:2111.06277v5). *This project (partial, p = 2; conditional on Theorem 3.1 of the preprint):* A₂ and tests characterize boundedness for all smooth kernels with |k(x,y)| ≥ c|x−y|^(−n) (tests on polynomials; for n = 1 on intervals), and for doubling measures and Stein elliptic kernels (tests on cubes). Unconditional: A₂ is not necessary if a homogeneous kernel vanishes in some direction; tests alone do not suffice for general smooth kernels. `targets/two-weight-t1-corollaries/AUDIT.md`. Open: p ≠ 2, degenerate kernels with arbitrary measures, tests on indicators for elliptic kernels other than the Riesz vector in ℝⁿ, n ≥ 2, a Cotlar–Sadosky criterion.
- 2026-12-22 (second addition): status word unchanged (PARTIALLY SOLVED). For the Hilbert transform the two local tests alone characterize boundedness: Sawyer and Wick, reported in E. T. Sawyer, arXiv:2302.13920v14 (6 December 2026), Lemma 3 and Corollary 4 (automated assistance disclosed by the author). Own result (partial): for every non-degenerate kernel on the line the one-tailed A₂ conditions follow from the two local tests on intervals; with Theorem 3.1 of arXiv:2612.32079 the two tests alone characterize the two-weight inequality (`targets/two-weight-t1-corollaries/AUDIT.md`).
- 2026-12-22 (third addition, 11:47 PT): status word unchanged (PARTIALLY SOLVED). *Own result (partial, unconditional, all 1 < p < ∞, all n):* for every kernel with |k(x,y)| ≈ |x−y|^(−n) and a scale invariant modulus of continuity, and all measures, the one-tailed A_p conditions follow from the two local tests on indicators of cubes; for homogeneous kernels with continuous Ω this holds if and only if Ω has no zero; for doubling measures and Stein elliptic kernels each of the two local tests implies the A_p condition. *Conditional on Theorem 3.1 of the unrefereed preprint arXiv:2612.32079v1, p = 2:* for doubling measures and smooth Stein elliptic kernels, for example one Riesz transform, the two local tests alone characterize boundedness (`targets/two-weight-tests-2/AUDIT.md`). *Literature:* the Bergman projection of the unit disc (a degenerate kernel), p = 2, all pairs of finite measures: W. Cao, S. Li, M. Zhou, *The two-weight inequality for the Bergman projection*, arXiv:2612.29007v1 (17 December 2026, unrefereed; proofs not checked here), Theorem 1.1 (global tests on narrow Carleson boxes) and Theorem 1.3 (local tests and a condition on the product of the Berezin transforms). Open: a characterization for p ≠ 2; tests on indicators for non-degenerate kernels other than the Riesz vector in ℝⁿ, n ≥ 2, arbitrary measures; degenerate kernels with arbitrary measures; a Cotlar–Sadosky criterion.
- Our progress (verified, from `problems.yaml`): N017 — partial; see [sheet](problems/N017-real-variable-two-weight-characterization-for-ca/problem.pdf), `targets/two-weight-tests-2/AUDIT.md`.

### P044-Q1: The WAT conjecture
- Statement: Let $\varphi$ be a holomorphic self-map of the disc that is not a rotation $z\mapsto\omega z$, $|\omega|=1$ (the identity counts as a rotation and is excluded). Is it true that for every fixed $k\in\mathbb Z$, $\widehat{\varphi^n}(n-k)=\int_{\mathbb T}\varphi^n\bar\zeta^{\,n-k}dm\to0$ as $n\to\infty$, i.e. $C_\varphi$ is weakly asymptotically Toeplitz on $H^2$?
- Status: STILL OPEN
- Evidence: No proof and no counterexample. Since 2013, citing papers concern other spaces (Banach spaces of holomorphic functions, weighted Bergman spaces, Fock spaces, Dirichlet series), weighted operators, or inner projections. A positive answer to P044-Q3 would have implied WAT, but P044-Q3 has a negative answer, so that route is closed.
- Most recent confirmation of openness:
  - F. F. Abi-Khuzam, arXiv:1909.06634 (2019), and "Decay estimates for the arithmetic means of coefficients connected with composition operators", Anal. Math. Phys. (2018), DOI 10.1007/s13324-018-0272-2. The quote concerns the circle case, with $b_{n,n-k}=\int_{\{|\varphi|=1\}}\varphi^n z^{k-n}dm$: "At present, it is not known if (1.1) is true, even when $k=0$."
  - The same was said by B. Shayya, "The WAT conjecture on the torus", PAMS 139 (2011), DOI 10.1090/S0002-9939-2011-10867-0.
- Best known results now:
  - WAT holds in these cases (Nazarov–Shapiro 2007):
    - $\varphi(0)=0$;
    - $C_\varphi$ compact;
    - $|\varphi|<1$ a.e. on $\mathbb T$;
    - $|\varphi|=1$ exactly on an open arc set;
    - $\varphi$ inner with singular set of measure 0.
  - Mean versions:
    - every $C_\varphi$ is MWAT (Nazarov–Shapiro Thm 2.2);
    - $(C,\alpha)$ convergence holds for all $\alpha>0$ (Shapiro, JMAA 333 (2007), DOI 10.1016/j.jmaa.2006.10.054).
  - Quantitative bounds (Shayya 2011):
    - $\sum_n|b_{n,n-k}|^2/n<\infty$;
    - $\frac1N\sum_{n=M}^{M+N}|b_{n,n}|^2\le C/\log(N/\pi)$ for $M\ge1$, $N\ge2$ (as quoted in Abi-Khuzam, arXiv:1909.06634, (1.3)).
  - Quantitative bounds (Abi-Khuzam):
    - $\sum_{m\ne p}|b_{m,m-k}|^2/|m-p|\le\log(16/|\varphi(0)|^4)$ (arXiv:1909.06634, Theorem 1(i), stated on $T^d$ with $\hat f(0)$ in place of $\varphi(0)$);
    - hence, for every fixed $q\ge1$, $\frac1p\sum_{m=M}^{M+p}|b_{m,m-k}|^2\le C'/(\log p\,\log\log p\cdots\log_{q+1}p)$ uniformly in $k$ and $M$.
  - A counterexample would need $\varphi(0)\ne0$, $m(\{|\varphi|=1\})>0$, and a non-Rajchman push-forward of $\zeta^k\mathbf 1_E\,dm$ under $\bar\zeta\varphi$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P044: 21. All titles were scanned; the abstracts of the 2023–2026 ones were read.
  - OpenAlex fulltext: "WAT conjecture" 6, "weakly asymptotically Toeplitz" 19, "strongly asymptotically Toeplitz" 9.
  - arXiv `all:Toeplitzness AND all:composition`: 70.
  - arXiv `all:"asymptotically Toeplitz"`: 11.
  - zbMATH: "WAT conjecture" 2, "asymptotically Toeplitz composition" 16, citing search `ci:1122.47021` 2.
  - MathOverflow "asymptotically Toeplitz composition operator": 0.
  - WebSearch "WAT conjecture Nazarov Shapiro composition operator weakly asymptotically Toeplitz counterexample proof": 5 links; still open.
  - WebSearch "Matache "Problems on Weighted and Unweighted Composition Operators" asymptotically Toeplitz Nazarov Shapiro open": 5 links. This 2018 open-problem survey chapter, DOI 10.1007/978-3-319-70154-7_11, covers asymptotic Toeplitzness; its text was not accessible.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=a Rajchman-type property for the push-forward of boundary measure under $\bar\zeta\varphi$ on $\{|\varphi|=1\}$, with no handle when $\varphi(0)\ne0$; suggested angle=try a counterexample in which $\varphi|_E$ behaves like a lacunary/Riesz-product map (non-Rajchman), or prove the conjecture for inner $\varphi$ with $\varphi(0)\neq0$ using Aleksandrov–Clark measures.
- 2026-12-22 (03:10 PT): credit on sheet N166. H. Bahajji-El Idrissi, H. El Azhar, Y. Omari, arXiv:2612.32726 (20 December 2026, unrefereed), Theorem 2.4: for an inner Θ that is not of the form λz^m the arithmetic means of M_n² tend to 0, M_n = largest modulus of a Taylor coefficient of Θⁿ. Uniform in the coefficient, but inner functions and means only; read, correct. It neither contains nor follows from the theorem of this project.
- Our progress (verified, from `problems.yaml`): N166 — answered; see [sheet](problems/N166-the-wat-conjecture/problem.pdf), `targets/wat-conjecture/AUDIT.md`.

### P044-Q2: Characterize the strongly asymptotically Toeplitz composition operators when $\varphi(0)\neq0$
- Statement: Find a necessary and sufficient condition on a holomorphic self-map $\varphi$ of the disc with $\varphi(0)\ne0$ for $C_\varphi$ to be SAT on $H^2$, i.e. $S^{*n}C_\varphi S^n\to A$ strongly (necessarily $A=0$ when $\varphi\ne\mathrm{id}$). For $\varphi(0)=0$ the answer is: SAT iff $|\varphi|<1$ a.e. on $\mathbb T$ (Nazarov–Shapiro Props. 3.1–3.2).
- Status: STILL OPEN
- Evidence:
  - No characterization was found. Everything known goes back to Nazarov–Shapiro:
    - $|\varphi|<1$ a.e. implies SAT;
    - an inner $\varphi\ne\mathrm{id}$ is never SAT;
    - Thm 3.4: if $\varphi$ maps a closed arc continuously into $\mathbb T$, $|\varphi|<1$ a.e. elsewhere and $\|\varphi'\|_\infty<1$, then $C_\varphi$ is SAT.
  - Later work does not characterize SAT for $\varphi(0)\neq0$:
    - Čučković–Nikpour 2013 (adjoints);
    - Duna–Gagne–Gu–Shapiro, JMAA 410 (2014), DOI 10.1016/j.jmaa.2013.08.029 (products with adjoints);
    - Lindström–Miihkinen–Mleczko–Norrbo, Complex Var. Elliptic Equ. 2023, DOI 10.1080/17476933.2023.2196417. They give function-theoretic characterizations only of UAT and MWAT weighted composition operators; the abstract says only "We also investigate strong and weak asymptotic Toeplitzness";
    - Yao, CVEE 2017 (Dirichlet series);
    - Manhas–Zhao 2026 (weighted Bergman spaces);
    - Rada, Rend. Circ. Mat. Palermo 2026 (inner projections).
- Most recent confirmation of openness: there is no explicit restatement after 2013. The 2023 paper above is consistent with SAT being uncharacterized.
- Best known results now: as listed. The sufficient condition $|\varphi|<1$ a.e. is not necessary when $\varphi(0)\neq0$ (Thm 3.4). SAT reduces, given WAT, to $\lim_n\sum_{k\ge n}|\widehat{\varphi^n}(k)|^2=0$.
- Searches done (2026-12-06):
  - The P044-Q1 searches.
  - WebSearch "strongly asymptotically Toeplitz composition operator characterization phi(0) not zero Hardy space": 5 links (Nazarov–Shapiro, Shapiro's survey, Čučković–Le, Matache, lecture notes); no characterization.
  - WebSearch "Rada 2026 "inner projections" Toeplitzness composition operator strongly asymptotically Toeplitz": 5 links; not a characterization.
- Attack assessment: precision=semi (a "characterization" with no candidate criterion); tractability in a 2-day intense effort=low; key difficulty=it contains the fine oscillation behaviour of $\varphi^n$ on $\{|\varphi|=1\}$ behind WAT; suggested angle=first decide SAT for the model class where $|\varphi|=1$ exactly on one arc and $\varphi(0)\ne0$, without the condition $\|\varphi'\|_\infty<1$.
- Our progress (verified, from `problems.yaml`): N167 — answered; see [sheet](problems/N167-characterize-the-strongly-asymptotically-toeplit/problem.pdf), `targets/sat-composition/AUDIT.md`.

### P044-Q3: Is the adjoint $C_\varphi^*$ strongly asymptotically Toeplitz for every non-rotation $\varphi$?
- Statement: For every holomorphic self-map $\varphi$ of the disc that is not a rotation $z\mapsto\omega z$ with $\omega\neq1$, does $S^{*n}C_\varphi^*S^n$ converge in the strong operator topology on $H^2$?
- Status: SOLVED (negative)
- Evidence:
  - Ž. Čučković, M. Nikpour, "On the Toeplitzness of the adjoint of composition operators", JMAA 408 (2013) 541–546, DOI 10.1016/j.jmaa.2013.06.030, zbMATH 1322.47031. For every disc automorphism $\varphi_\alpha(z)=(\alpha-z)/(1-\bar\alpha z)$ with $\alpha\neq0$ (which is not a rotation), $C^*_{\varphi_\alpha}$ is not SAT.
  - zbMATH review (K. Zhu): "answers in the negative an open question raised by F. Nazarov and J. H. Shapiro".
  - Several-variable version: Čučković–Le, "Toeplitzness of composition operators in several variables", CVEE (2013), arXiv:1308.2214, Thm 1.3.
- Most recent confirmation of openness: not applicable.
- Best known results now: $C_\varphi^*$ is SAT if $|\varphi|<1$ a.e. (Nazarov–Shapiro Prop. 4.1), and if $\varphi(0)=0$ and $\varphi$ is not a rotation (Nazarov–Shapiro Thm 4.2). It is not SAT for non-rotation automorphisms. Residual (not posed in the literature found): which non-automorphic $\varphi$ with $\varphi(0)\neq0$ and $m(\{|\varphi|=1\})>0$ give SAT adjoints.
- Searches done (2026-12-06):
  - OpenAlex citing works of P044 (21), which contain the Čučković–Nikpour paper.
  - zbMATH citing search `ci:1122.47021`: 2 (Čučković–Nikpour among them).
  - WebSearch "adjoint composition operator strongly asymptotically Toeplitz Nazarov Shapiro question answered negative Cuckovic Nikpour": 5 links, confirming.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none; suggested angle=none (the residual is a vague characterization).

### P045-Q1: Does the set of respectable matrix functions have nonempty interior in L^p?
- Statement: Fix 2 < p < ∞, 1/p + 1/q = 1/2 and m, n ≥ 2. Call Φ ∈ L^p(𝕄_{m,n}) respectable if ‖H_Φ‖_{H^q→H²_−} = dist_{L^p}(Φ, H^p). Does the closed set of respectable functions have nonempty interior; in particular, is diag(z̄, 0) an interior point?
- Status: STILL OPEN.
- Evidence:
  - There is no follow-up work. Baratchart–Nazarov–Peller, J. Approx. Theory 158 (2009) 242–278 (arXiv:0805.4366), has 7 OpenAlex citing works.
  - The relevant ones, read in full: arXiv:2004.06415 (Trans. London Math. Soc. 2021) only restates the respectable/weird definitions; arXiv:1301.7209 and arXiv:0810.3425 do not touch the interior question.
- Most recent confirmation of openness: no paper after 2009 returns to the question. The latest citing work (arXiv:2004.06415, 2021) recalls the definitions without addressing it.
- Best known results now: all from Baratchart–Nazarov–Peller.
  - The respectable set is closed, and the weird set is open and nonempty. The explicit 2×2 weird example is U = z̄Q⁻¹A, built from a trace-one B for which no constant rank-one self-adjoint C has tr(BC) = 1.
  - Theorem 4.4: Φ is respectable ⇔ there is a dual extremal function of rank one.
  - diag(z̄, 0) is interior to the respectable set relative to the p-badly-approximable functions.
- Searches done:
  - OpenAlex: DOI 10.1016/j.jat.2008.08.009 gives W2082204263; citing works: 7.
  - OpenAlex title search "Analytic approximation of matrix functions in L^p" (804206, noise).
  - arXiv: `all:respectable AND all:matrix AND all:approximation` (1654, top hits irrelevant); `all:"badly approximable" AND all:matrix` (28, Diophantine or older).
  - zbMATH "respectable matrix functions": 2 (the paper and one unrelated item).
  - WebSearch ×1 (paraphrased: "respectable weird matrix functions Hankel operator L^p analytic approximation"): only the paper.
  - MathOverflow via WebSearch: nothing.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=an L^p-small perturbation can be large on a small arc, so a rank-one dual extremal function need not persist; suggested angle=either prove rank-one stability of dual extremal functions near diag(z̄, 0) by perturbing the maximizing vector of H_Φ, or glue a rescaled §5 weird block onto a small arc to produce weird functions L^p-close to diag(z̄, 0) (which would give empty interior).
- Our progress (verified, from `problems.yaml`): N152 — answered; see [sheet](problems/N152-does-the-set-of-respectable-matrix-functions-hav/problem.pdf), `targets/respectable-interior/AUDIT.md`.

### P046-Q2 / P071-Q1: Finite-time blow-up for inviscid SQG from smooth data
- Statement: Is there smooth initial data (periodic, or compactly supported with finite energy) for $\theta_t+u\cdot\nabla\theta=0$, $u=\nabla^\perp(-\Delta)^{-1/2}\theta$, whose solution develops a singularity in finite time?
- Status: SOLVED (preprint), for periodic data, since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20), before that STILL OPEN
- Claimed solution: L. Silvestre, "Formation of singularities for the surface quasi-geostrophic equation", preliminary version, December 2026, https://math.uchicago.edu/~luis/sqg.pdf (also Hexagon 2612.02082v1, 14 Dec 2026). Theorem 1.1: a C^∞ zero-average datum on 𝕋² whose smooth solution has finite maximal time of existence. Front page: "This article was produced using AI"; §1.3: "I have no intention to submit this paper for publication to a peer-reviewed journal." The Hexagon record says "Primarily AI-generated text", human understanding "some parts". Unrefereed; no independent check found as of 20 Dec 2026. Found by literature re-check batch G (`catalog/recheck/G.md`); PDF and record checked by the coordinator.
- Evidence: No proof of blow-up and no proof of global regularity exists. All 2016–2026 blow-up results concern modified models: patches, half-plane gSQG at other parameters, forced equations, or 1D reductions. They are listed below.
- Most recent confirmation of openness:
  - Chen–Miao–Xie, arXiv:2610.12011 (Oct 2026): "It remains open whether solutions of the inviscid SQG equation with smooth initial data can become singular in finite time."
  - Córdoba–Domínguez–Lucas-Manchón–Martínez-Zoroa, arXiv:2608.17192 (Aug 2026): "For the inviscid SQG equation ($\gamma=0$), and more generally for the range $\gamma\in(-1,1)$, the existence of smooth initial data leading to finite-time blow-up remains one of the central open problems."
  - Constantin–Ignatova–Nguyen, 2026 preprint on global weak solutions with $L^{4/3,2}$ data (posted on Constantin's university homepage): "The finite time blow up problem from smooth and localized initial data remains a challenging open problem."
  - Castro–Faraco–Mengual–Solera, ARMA (2026), DOI 10.1007/s00205-026-02252-x: "Whether the SQG equation develops finite-time singularities remains an outstanding open problem".
  - Also listed as open in an online open-problem database, entry IIS-O-1141.
- Best known results now:
  - Local well-posedness in $H^s$, $s>2$.
  - No blow-up by collapse of a simple hyperbolic saddle (Córdoba 1998).
  - Blow-up for related models:
    - half-plane patches of modified SQG (Kiselev–Ryzhik–Yao–Zlatoš, Ann. Math. 2016);
    - half-plane gSQG solutions, $\alpha\in(0,\frac14]$ in the normalization where SQG is $\alpha=\frac12$ (Zlatoš, arXiv:2305.02427);
    - touching gSQG patches on the plane, $\alpha\in(0,\frac16]$ (Jeon–Zlatoš, arXiv:2509.01687);
    - self-similar gSQG patches forming a corner, $\alpha\in(\frac74,2)$ in the normalization where SQG is $\alpha=1$; the proof is formally verified (Gómez-Serrano–Pasquariello, arXiv:2610.32857);
    - forced gSQG, $\gamma\in(0,1)$, with SQG ($\gamma=0$) excluded; smooth compactly supported data and force $F\in L^1_tH^\kappa$ (arXiv:2608.17192);
    - self-similar blow-up of a 1D reduction of gSQG with infinite energy (Hou–Qin–Sire–Wu, arXiv:2603.11301).
  - Nontrivial global smooth solutions exist (Castro–Córdoba–Gómez-Serrano, Mem. AMS 2020; Castro–Faraco–Mengual–Solera 2026).
- Searches done (2026-12-06):
  - OpenAlex citing works: P046 (198), P071 (44).
  - OpenAlex fulltext "inviscid SQG": 188.
  - arXiv `all:"surface quasi-geostrophic" AND all:"finite time" AND all:blow-up`: 9.
  - arXiv `ti:SQG AND ti:"blow-up"`: 4.
  - zbMATH "surface quasi-geostrophic blow-up": 41.
  - MathOverflow "SQG blow-up": 0.
  - WebSearch "inviscid surface quasi-geostrophic equation finite time blow-up smooth initial data solved 2026": 5 links, all saying open; the only blow-up is for forced gSQG.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=a famous problem (the 2D analogue of 3D Euler blow-up), with no candidate mechanism that survives the nonlocal velocity law; suggested angle=none for a 2-day effort.
- 2026-12-22: UNCLEAR → **SOLVED (preprint)**, for periodic data; the lines above are older. L. Silvestre, "Formation of singularities for the surface quasi-geostrophic equation", preliminary version of 14 Dec 2026 (https://math.uchicago.edu/~luis/sqg.pdf; also Hexagon 2612.02082v1, same text; unrefereed; automated assistance disclosed by the author), Theorem 1.1: there is a zero-average $\theta_0\in C^\infty(\mathbb T^2)$ whose smooth solution has a finite maximal time $T_*$, with $\int_0^{T_*}\|\nabla\theta\|_\infty dt=\infty$; hence $\limsup_{t\uparrow T_*}\|\theta(t)\|_{H^s}=\infty$ for every $s>2$. Complete proof read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N169_A.md`, `catalog/recheck/deep_check_N169_B.md`); the status does not rest on the public formalization. Not covered: compactly supported data on $\mathbb R^2$, claimed in two unrefereed manuscripts that were not checked here (X. Xu, DOI 10.5281/zenodo.25499189, Theorem 1; Z. Wang, DOI 10.5281/zenodo.25514305, Theorem 1.1).

### P046-Q3: Uniqueness of rough-data ($L^p$) solutions of the critical fractal Burgers equation
- Statement: Take $u_t=uu_x-(-\Delta)^{1/2}u$ on $\mathbb S^1$ with $u_0\in L^p$, $1<p<\infty$. KNS (Theorem 5.3) construct a solution that is real analytic for $t>0$ and has $u(t)\to u_0$ in $L^p$. Is it unique, and in which class?
- Status: PARTIALLY SOLVED
- Evidence:
  - In the natural class it is unique. Consider solutions that are classical on $(0,T]$ and attain $u_0$ in $L^1$; the KNS solution belongs to this class. Let $w=u-v$ for two such solutions.
    - Then $w_t=(\frac{u+v}{2}w)_x-\Lambda w$.
    - For convex $\eta$, the Kato-type inequality $\int\eta'(w)\Lambda w\ge0$ gives $\|w(t)\|_{L^1}\le\|w(s)\|_{L^1}\to0$ as $s\to0^+$.
    - This is the standard $L^1$-contraction (entropy) argument, not a Gronwall argument, so it avoids the obstruction in KNS Remark 2. I found no paper that states it explicitly for $L^p$ data at critical order.
  - The same follows from the entropy/kinetic theory, since the KNS solution is an entropy solution. The cited works are on $\mathbb R^N$; the periodic adaptation is routine.
    - Alibaud, J. Evol. Equ. 2007: entropy solutions with $L^\infty$ data.
    - Alibaud–Andreianov–Ouédraogo, "Nonlocal dissipation measure and $L^1$ kinetic theory for fractional conservation laws", CPDE 45 (2020), DOI 10.1080/03605302.2020.1768542: well-posedness of kinetic solutions with $L^1$ data, all orders in $(0,2)$.
  - Uniqueness for data in critical spaces, which are strict subspaces of $L^p$:
    - $H^{1/2}$: Dong–Du–Li, IUMJ 58 (2009), DOI 10.1512/iumj.2009.58.3505;
    - $\dot B^{1/p}_{p,1}$: Miao–Wu, J. Differential Equations 2009, arXiv:0805.3465.
  - Non-uniqueness of distributional solutions is known only for dissipation order $\lambda<1$ (Alibaud–Andreianov, Ann. IHP AN 2010, arXiv:0907.3695: "we focus on the range of exponent $\lambda\in(0,1)$").
- Most recent confirmation of openness: for the residual, only KNS 2008 itself ("The uniqueness for such solutions is not known"). No later statement was found.
- Best known results now:
  - Uniqueness holds among entropy/kinetic solutions and among solutions that are classical for $t>0$.
  - Open: unconditional uniqueness among distributional solutions in $C([0,T];L^p)$ at critical order $\lambda=1$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P046 (198), scanned for Burgers.
  - OpenAlex fulltext "critical fractal Burgers": 14.
  - arXiv `all:"fractal Burgers" AND all:uniqueness`: 8.
  - arXiv `all:"critical Burgers" AND all:"fractional"`: 1.
  - zbMATH "fractal Burgers uniqueness": 11.
  - MathOverflow "fractional Burgers equation": 1 (irrelevant).
  - WebSearch "critical fractal Burgers equation L^p initial data uniqueness Kiselev Nazarov Shterenberg resolved": 5 links, none resolving.
  - Checked and irrelevant: Jakubowski–Serafin, Nonlinear Anal. 2023, DOI 10.1016/j.na.2023.113269 ($d\ge2$, order in $(1,2)$).
- Attack assessment: precision=semi (the class is unspecified); tractability in a 2-day intense effort=medium for the residual; key difficulty=a distributional solution with only $C([0,T];L^p)$ regularity need not satisfy entropy inequalities, and at order 1 it is unclear whether the dissipation forces it to; suggested angle=either show every such solution is smooth for $t>0$ (De Giorgi-type regularization for the critical drift-diffusion), then apply the $L^1$ contraction; or adapt the stationary non-entropic shock of Alibaud–Andreianov to $\lambda=1$ to get non-uniqueness.
- Our progress (verified, from `problems.yaml`): N170 — answered; see [sheet](problems/N170-uniqueness-of-rough-data-l-p-solutions-of-the-cr/problem.pdf), `targets/rough-burgers/AUDIT.md`.

### P046-Q4: Continuity at $t=0$ in $H^r$, $0<r<\frac12$, for the critical fractal Burgers equation
- Statement: Let $u_0\in H^r(\mathbb S^1)$ be real with mean zero, $0<r<\frac12$ (so $u_0\in L^p$, $p=2/(1-2r)$). Does the KNS solution satisfy $\|u(t)-u_0\|_{H^r}\to0$ as $t\to0^+$?
- Status: STILL OPEN
- Evidence: Nothing addresses it. Continuity at $t=0$ is known in $L^p$ (KNS), in $H^{1/2}$ (Dong–Du–Li 2009) and in $\dot B^{1/p}_{p,1}$ (Miao–Wu 2009). Well-posedness and ill-posedness of fractal Burgers in homogeneous Sobolev spaces (X. Xu, Math. Methods Appl. Sci. 2008, DOI 10.1002/mma.1046) does not cover this question. $H^r$ with $r<\frac12$ is scaling-supercritical.
- Most recent confirmation of openness: only KNS 2008 (the question itself); no later statement found.
- Best known results now: as above. No $H^r$ ($r<\frac12$) continuity or norm-inflation result exists.
- Searches done (2026-12-06):
  - arXiv `all:"fractal Burgers" AND all:"supercritical"`: 2.
  - OpenAlex fulltext "fractal Burgers equation H^s": 0.
  - zbMATH "critical Burgers equation Sobolev initial data continuity": query failed (API error).
  - OpenAlex citing works of P046, shared with P046-Q3.
  - WebSearch "critical Burgers equation fractional dissipation H^s initial data s<1/2 continuity at t=0 supercritical Sobolev": 5 links, none relevant.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=$H^r$ energy estimates do not close, because $\|u(t)\|_\infty\sim t^{-1/p}$ is too large near $t=0$ relative to the dissipation gain; suggested angle=use the scalar structure:
  - translation-$L^1$-contraction, $\|u(\cdot+h,t)-u(\cdot,t)\|_1\le\|u_0(\cdot+h)-u_0\|_1$;
  - the one-sided Oleinik bound $u_x\ge-1/t$ and the maximum principle;
  - a high/low frequency split of $u_0$;
  - alternatively, look for norm inflation driven by many large-amplitude small-scale bumps.
- Our progress (verified, from `problems.yaml`): N171 — answered; see [sheet](problems/N171-continuity-at-t-0-in-h-r-0-r-12-for-the-critical/problem.pdf), `targets/burgers-continuity/AUDIT.md`.

### P047-Q1: Bernoulli-factory rate (Δ_n)^α for integer α (Zygmund case)
- Statement: For α = r + 1 ∈ ℕ and f : [0,1] → [δ, 1−δ] with f^{(r)} in the Zygmund class, are there consistent Bernstein-positive approximations g_n ≤ f ≤ h_n (the conditions of Holtz–Nazarov–Peres) with h_n − g_n ≤ C Δ_n(x)^{α}, Δ_n(x) = max{√(x(1−x)/n), 1/n}, i.e. a factory with P_p(N > n) ≤ C Δ_n(p)^α?
- Status: PARTIALLY SOLVED. The uniform-in-p version is now characterized for all exponents, including integers. The boundary-adapted envelope Δ_n^α in the integer case is still open.
- Evidence:
  - J. Taylor, "Dice enterprises and polynomial approximation: uniform query tails", arXiv:2610.38964 (28 Oct 2026, unrefereed; AI assistance disclosed, so not counted as established literature under the policy; noted in the re-check of 2026-12-20).
    - For continuous f with values in (0,1) and every q > 0: some factory has sup_p P_p(N > n) = O(n^{−q}) iff E_k(f) = O(k^{−2q}), where E_k is the error of best uniform polynomial approximation. An oblivious factory attains the bound, and the result extends to dice on simplices.
    - Since f^{(r)} Zygmund implies E_k(f) = O(k^{−(r+1)}), this gives the integer case with the uniform envelope O(n^{−α/2}). That equals Δ_n^α only away from the endpoints; HNP's envelope requires O(n^{−α}) at p ∈ {0, 1}.
    - Taylor says so himself: HNP's envelope "requires faster decay near the endpoints than a uniform power-tail bound". He also counts only input tosses, not fair-coin flips.
  - Necessity in the integer case is HNP's own Theorem 13.
- Most recent confirmation of openness: J. Koskela, T. Karvonen, K. Łatuszyński, D. Spanò, "A debiased Bernoulli factory and unbiased estimation of a probability", arXiv:2510.01941v2 (1 Sep 2026): "As discussed in [HNP11, Section 7], the natural extension of Theorem 1 to integer ρ should involve generalised Lipschitz spaces …, rather than the more familiar spaces C^ρ[0,1]."
- Best known results now:
  - Non-integer α: full characterization (HNP Theorem 8).
  - Integer α: necessity (HNP Theorem 13), plus the uniform-tail version O(n^{−α/2}) (Taylor 2026).
  - Missing: the pointwise envelope C Δ_n(p)^{r+1} under the Zygmund hypothesis.
- Searches done (2026-12-06):
  - OpenAlex `cites:W2076086394` (HNP, DOI 10.1007/s00365-010-9108-5): 12 citing works; relevant ones are Taylor 2610.38964, Koskela et al. 2510.01941, Morina et al. (Ann. Appl. Probab. 2022) and a 2026 thesis of Morina.
  - arXiv `all:"Bernoulli factory" OR all:"Bernoulli factories"`: 40; `all:"new coins from old"`: 3; `all:"dice enterprise"`: 2; `all:Bernoulli AND factory AND Zygmund`: 0.
  - OpenAlex full text `"Bernoulli factory" Zygmund`: 6 (only HNP relevant); `"Bernoulli factory" "integer" "Holtz"`: 10 (the citing list).
  - zbMATH `ti:"Bernoulli factory"|"Bernoulli factories"|"dice enterprise"`: 18 (nothing on the integer case or on moments).
  - MathOverflow search "Bernoulli factory": 5 questions, none on the integer case.
  - WebSearch "Bernoulli factory simulation rate integer smoothness Zygmund class Holtz Nazarov Peres conjecture": 5.
  - WebFetch of P. Occil's notes "Open Questions on the Bernoulli Factory Problem": no record of the integer case.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=HNP's Lorentz-operator/Taylor step fails at integer smoothness, and the replacement must keep both Bernstein positivity and the endpoint accuracy Δ_n^{r+1};
  suggested angle=combine Taylor's Bernstein-inversion/mixing construction with Ditzian–Totik φ-modulus estimates (ω_φ^{r+2}(f,t) ≲ t^{r+1}) and endpoint-weighted error control.
- 2026-12-22 (03:10 PT): credit on sheet N185 and in `paper/bernoulli-factory` (version 1.1). Z. He, "Integer-Zygmund Bernoulli factories with the full endpoint rate", version 1.0, 10 December 2026, 8 pp., DOI 10.5281/zenodo.25034628 (record removed; text WRS-P005917), unrefereed, Theorem 1: Conjecture 34 for every integer order. Later than the proof of this project (6 December 2026); not checked.
- Our progress (verified, from `problems.yaml`): N185 — answered; see [sheet](problems/N185-bernoulli-factory-rate-n-for-integer-zygmund-cas/problem.pdf), `targets/bernoulli-factory/AUDIT.md`.

### P047-Q2: Bernoulli factories with a finite α-th moment of the number of tosses
- Statement: For α > 0, characterize the f : [0,1] → (0,1) that admit a factory with E_p(N^α) < ∞, pointwise or uniformly in p ∈ [0,1]. The conjectured answer is a Besov-type smoothness condition adapted to Δ_n.
- Status: PARTIALLY SOLVED (preprint), since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20), and before that PARTIALLY SOLVED (uniform version up to an endpoint, via Taylor 2026).
- Claimed solution: C. D. Long, "Stopping-time moments of Bernoulli factories", Hexagon preprint 2612.01357v1 (12 Dec 2026), https://hexagonmath.org/abs/2612.01357v1, written in response to this project's manuscript of 8 Dec 2026. Abstract: "We characterize the stopping-time moment budgets attainable by adaptive Bernoulli factories with free auxiliary randomness through inequalities on finitely many target values." It also claims the pointwise failure for the cusp at every non-integer α (Thm 2.1), the necessity half of the project's local conjecture for α < 1 (Prop. 2.4), its failure for α ≥ 1 (Thm 2.2), and the failure of the sufficiency half for every α > 0 (Thm 2.5, Prop. 2.7). The record declares primarily AI-generated text with independent review of the proofs pending; unrefereed. Found by the hostile audit of 2026-12-20 (targets/factory-moments/audit_hostile_B.md §11). Related: the automated Lean archive trureturing (Oct 2026) states the pointwise cusp obstruction for 2α ∉ ℕ; a nonadaptive variant is settled in an AI-generated manuscript of 25 Nov 2026 (targets/factory-moments/ISSUE1_VERDICT.md).
- Evidence:
  - Taylor, arXiv:2610.38964 (Oct 2026, unrefereed), Theorem 1.1 together with Markov's inequality gives two bounds on the class with sup_p E_p N^α < ∞:
    - it contains every f with E_k(f) = O(k^{−2q}) for some q > α;
    - it is contained in {E_k(f) = O(k^{−2α})}, because sup_p E_p N^α < ∞ implies sup_p P_p(N > n) ≤ C n^{−α}.
    - Taylor's N counts input tosses only; HNP count rounds that each contain one input toss and one fair-coin toss.
  - S. Nacu, Y. Peres, "Fast simulation of new coins from old", Ann. Appl. Probab. 15 (2005), arXiv:math/0309222 (before HNP): Proposition 22 relates uniformly bounded k-th moments with uniform tails to C^k smoothness, and their Question 3 asks whether this is an equivalence.
- Most recent confirmation of openness: no paper restates the moment question after HNP. Taylor (Oct 2026) characterizes only power-law uniform tails.
- Best known results now:
  - Uniform version: the two bounds above.
  - Pointwise version: only HNP Theorem 8 (f ∈ C^β with β > 2α non-integer implies E_p N^α < ∞ for all p).
- Searches done (2026-12-06): same as P047-Q1.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium-low; key difficulty=sup_p and Σ_n do not commute, so moment bounds do not translate directly into approximation rates;
  suggested angle=conjecture that sup_p E_p N^α < ∞ is achievable iff Σ_k k^{2α−1} E_k(f) < ∞ (a Ditzian–Totik Besov B^{2α}_{∞,1} condition). Prove "if" by running Taylor's construction with summable error budgets, then attack "only if".
- 2026-12-22 (09:43 PT): status PARTIALLY SOLVED (preprint; was UNCLEAR). Two complete independent readings of C. D. Long, Hexagon 2612.01357v1, found no gap (`catalog/recheck/deep_check_N186_A.md`, `deep_check_N186_B.md`): his Theorem 1.1 is a dual characterization by inequalities between values of f, not a condition on the smoothness of f, and he says so; the local condition is necessary in the interior, not at the end points for α ≥ 1, and it is not sufficient (Theorems 2.1, 2.2, 2.5, Propositions 2.4, 2.7). **Solved by this project** (sheet N186, `targets/bernoulli-factory-moments-2/AUDIT.md`, paper `factory-moments-characterization`): for every α > 0, a necessary and sufficient condition on f for sup_p E_pN^α < ∞ and one for E_pN^α < ∞ at every p, by the errors of local polynomial approximation with the step Δ_n and the behaviour at 0 and 1, with a free ranking of the scales. The conjectured form (the Besov condition of the line "Attack assessment") is sufficient and not necessary. Open: a criterion without a free choice.
- Our progress (verified, from `problems.yaml`): N186 — answered; see [sheet](problems/N186-bernoulli-factories-with-a-finite-th-moment-of-t/problem.pdf), `targets/bernoulli-factory-moments-2/AUDIT.md`.

### P048-Q1: Erdős–Herzog–Piranian lemniscate conjecture
- Statement: For every n ≥ 1 and every monic polynomial p of degree n, is length{|p| = 1} ≤ length{|zⁿ − 1| = 1} = 2^{1/n}B(1/2, 1/(2n)) = 2n + 4 log 2 + O(1/n)?
- Status: SOLVED (preprint), positive answer in every degree, since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (a solution in every degree was claimed in unrefereed 2026 work; rigorously, the conjecture was settled for all sufficiently large n (Tao) and for n ≤ 2; n = 3 was covered by a preprint).
- Evidence:
  - T. Tao, "The maximal length of the Erdős–Herzog–Piranian lemniscate in high degree", arXiv:2512.12455 (v1 13 Dec 2025, v2 22 Dec 2025; cited as "J. Anal. Math. (to appear)" in arXiv:2611.12830, ref. [Tao25]; no journal version found on Crossref/zbMATH, 2026-12-07). Theorem 1.1(iv): for all sufficiently large n, ℓ(∂E₁(p)) ≤ ℓ(∂E₁(p₀)), with equality iff p = (z−z₀)ⁿ − e^{iθ}.
  - Tao's remark: "All implied constants in our arguments are effectively computable… reduces to checking the conjecture for an explicitly bounded number of n, although we have made no attempt to optimize this bound."
  - n = 2: C. Wang, Acta Math. Sci. Ser. A (Chin. Ed.) 18 (1998), 297–301; Eremenko–Hayman, Michigan Math. J. 46 (1999).
  - n = 3: B. E. Dahlke, "The cubic Erdős–Herzog–Piranian lemniscate inequality", Zenodo 2026, doi:10.5281/zenodo.20318611 (preprint).
  - All n: Teng Zhang, "A proof of the Erdős–Herzog–Piranian lemniscate conjecture", arXiv:2611.12830 (9 Nov 2026, 63 pp., unrefereed). Theorem 1.3: the conjecture holds in every degree, with equality iff p = (z−z₀)ⁿ − e^{iθ}.
    - Method: Möbius variations of critical values plus inverse-branch estimates.
    - Uniform estimates for n ≥ 256; rigorous rational/interval computer arithmetic for 4 ≤ n ≤ 255 (code: a public code repository zhangteng2000/ehp-lemniscate-verification-20261108); n = 3 via Dahlke.
- Most recent confirmation of openness (check of 2026-12-06, superseded by the last line of this block): the claim is not yet accepted.
  - erdosproblems.com/114 (fetched 2026-12-06) still credits only Tao's large-n theorem and lists "Proof claims (1)".
  - isitsolved.com audit iis:2612.00763 (an unreviewed audit by an AI agent with S. Keerthan) reports a Lean 4 formalization at commit f40d41fa with 0 `sorry`. The curator PR teorth/erdosproblems#562 is still open.
  - postcutoff.com (15 Nov 2026) records no expert reaction.
- Best known results now:
  - Rigorous: n ≥ n₀ (Tao; n₀ is effective but not computed), and n ≤ 2. In all degrees, ℓ ≤ 2n + 4 log 2 + o(1) (Tao).
  - Every n (Zhang + Dahlke): claimed at the check of 2026-12-06; the proof was checked twice since, see the last line of this block.
- Searches done:
  - arXiv `all:lemniscate AND all:Piranian`: 8.
  - OpenAlex title search "Erdős–Herzog–Piranian lemniscate": 34.
  - OpenAlex citing works of W4210728227 (Fryntov–Nazarov, DOI 10.1090/trans2/226/05): 13.
  - WebSearch ×1 (paraphrased: "Erdős Herzog Piranian lemniscate conjecture proof all degrees 2026").
  - WebFetch of erdosproblems.com/114, isitsolved.com and postcutoff.com.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (as a verification task); key difficulty=the middle range of degrees rests on computer-assisted verification and on an unrefereed n = 3 preprint; suggested angle=re-run Zhang's interval-arithmetic code independently and check the hand casework for n = 4–8, or make Tao's n₀ explicit.
- 2026-12-22: **SOLVED (preprint).** T. Zhang, "A proof of the Erdős–Herzog–Piranian lemniscate conjecture", arXiv:2611.12830v1 (9 November 2026, 63 pp., the only version; unrefereed; automated assistance disclosed by the author), Theorem 1.3: for every n ≥ 1 and every monic polynomial p of degree n, length{|p| = 1} ≤ length{|zⁿ − 1| = 1}, with equality iff p(z) = (z − z₀)ⁿ − e^{iθ}. Degree 3 rests on a second unrefereed preprint (B. E. Dahlke, Zenodo, 21 May 2026, doi:10.5281/zenodo.20318611, Theorem 1.1). Complete proof, including degree 3, read line by line, independently, by two readers of this project, no gap (`catalog/recheck/second_check_N153.md`, `catalog/recheck/deep_check_N153_B.md`). For 4 ≤ n ≤ 255 it is computer-assisted; both readers redid the finite computations in all these degrees with their own programs. A machine-checked formal proof exists; it was not used. No objection or erratum found (22 December 2026). Before: n = 2 (C. Wang, Acta Math. Sci. Ser. A (Chin. Ed.) 18 (1998), 297–301, credit added, abstract read; Eremenko–Hayman 1999), local maximality of zⁿ − 1 (Fryntov–Nazarov 2009), all sufficiently large n (Tao 2025). Nothing of the question stays open.
- 2026-12-22 (03:10 PT): credit on sheet N153; status unchanged. A. Ranjan, "How fast does a lemniscate shrink? …", DOI 10.5281/zenodo.24894615 (6 December 2026, unrefereed): stability for cubics near z³ − 1 and, only in outline, a second computer-assisted proof for degree 3.

### P048-Q2: Error term below n^{1/2} in |L| ≤ 2n + O(n^{7/8})
- Statement: Prove sup over monic p of degree n of length{|p| = 1} ≤ 2n + O(n^α) with α < 1/2, improving Fryntov–Nazarov's α = 7/8.
- Status: SOLVED.
- Evidence: T. Tao, arXiv:2512.12455 (2025; J. Anal. Math., to appear), Theorem 1.1:
  - (i) ℓ(∂E₁(p)) ≤ 2n + O(√n);
  - (ii) ℓ(∂E₁(p)) ≤ 2n + O(1);
  - (iii) ℓ(∂E₁(p)) ≤ 2n + 4 log 2 + o(1).

  Bound (iii) is sharp, because ℓ(∂E₁(zⁿ−1)) = 2n + 4 log 2 + O(1/n). Tao quotes the Fryntov–Nazarov sentence about 7/8 and 1/2.
- Most recent confirmation of openness: not applicable. erdosproblems.com/114 notes that the [Va99] question "≤ 2n + O(1)" is answered by Tao.
- Best known results now: 2n + 4 log 2 + o(1) (sharp constant), and exact extremality of zⁿ − 1 for n ≥ n₀ (since 2026-12-22: for every n, see P048-Q1).
- Searches done: the same as for P048-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none; suggested angle=none.

### P049-Q1: Multidimensional curvature-type criterion for \(L^2\)-boundedness of Riesz transforms
- Statement: find a geometric criterion characterizing the measures with \(\mu(B(x,r))\le Cr^{m}\) whose \(m\)-dimensional Riesz transform is \(L^2(\mu)\)-bounded, for \(m=n-1\) in \(\mathbb R^n\) and more generally \(1<m<n\). This would be the analogue of the Melnikov–Verdera/Tolsa curvature condition.
- Status: SOLVED in codimension one, the setting of the source, since 2026-12-22; see the last line of this block. Earlier: PARTIALLY SOLVED.
- Evidence:
  - Codimension 1 is solved. For \(\mu(B(x,r))\le r^{n-1}\), \(\|R_\mu\|^2+\|\mu\|\approx\int_0^\infty\!\!\int\beta^{n-1,2}_\mu(x,r)^2\frac{\mu(B(x,r))}{r^{n-1}}\,d\mu\,\frac{dr}{r}+\|\mu\|\).
    - The \(\lesssim\) direction is Girela-Sarrión (arXiv:1505.07264; J. Anal. Math. 2019), for all \(m\) and all odd kernels.
    - The \(\gtrsim\) direction is Dąbrowski–Tolsa (arXiv:2106.00303) plus Tolsa (arXiv:2106.00680); the two proofs are merged in Dąbrowski–Tolsa, arXiv:2402.08615, published as Mem. AMS 321 (2026), no. 1634, doi 10.1090/memo/1634.
  - For all \(m\), \(L^2\)-boundedness of all radial-type (Mattila–Preiss) kernels implies the right-hand side is finite: Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018), arXiv:1612.04754.
  - For AD-regular \(\mu\) with \(2\le m\le n-2\), \(\gtrsim\) would follow from the unrefereed 2026 claim (P082-Q1).
- Most recent confirmation of openness: Mattila (arXiv:2112.00540, CUP 2023): "The validity of \('\gtrsim'\) in Theorem DT21 for \(1<m<n-1\) is an open question, as it should be, since the David-Semmes conjecture is then open." The unrefereed 2026 preprint covers only AD-regular measures; I found no general-measure result through 2026-12-06.
- Best known results now: a full characterization for \(m=1\) (curvature) and \(m=n-1\) (Dąbrowski–Tolsa); only \(\lesssim\) for \(1<m<n-1\).
- Searches done: OpenAlex citing P049 (3); arXiv `abs:"Wolff energy" AND abs:Riesz` (3); zbMATH "Riesz transform Wolff energy" (2); WebSearch on Riesz transform / β-numbers / general measures characterization; Mattila survey grep; 2026-12-06.
- Attack assessment: precision=semi (the form of the criterion is not prescribed); tractability=low; key difficulty=it contains the non-AD-regular David–Semmes problem and the ENV lower-density step in codimension > 1; suggested angle=none.
- 2026-12-21: status unchanged (PARTIALLY SOLVED). For AD-regular \(\mu\) the criterion now holds for every \(m\), by the solution of P082-Q1 (preprint) and David–Semmes 1991 with Jaye–Nazarov–Tolsa 2018, Theorem 1.3. Open: necessity for \(1<m<n-1\) and measures that are not AD-regular.
- 2026-12-22, 00:09 PT: literature status unchanged. **Result of this project** (hostile audit, blind reconstruction, third reading; `targets/riesz-square-function/AUDIT.md`): the Jones energy criterion, and a criterion of Menger curvature type, hold for all \(1<m<n\) if \(n\le11\); for \(n\ge12\) if \(\min(m,n-m)\le3\), if \(\min(m,n-m)=4\) and \(n\le15\), and if \(\min(m,n-m)=5\) and \(n=12\). Open: the necessity for the other pairs (first one \(m=6\), \(n=12\)), measures that are not AD-regular.
- 2026-12-22, 04:38 PT: literature status unchanged (PARTIALLY SOLVED). **Larger range by this project** (hostile audits and blind reconstructions VALID; `targets/riesz-null-forms-integer/AUDIT.md`): both criteria hold for all \(1<m<n\) if \(n\le52\), and in every dimension for \(m\le13\) and for \(n-m\le3\) (and for some further pairs). Open: the necessity for \(n\ge53\), \(m\ge14\), \(n-m\ge4\) (some of these pairs are also settled; the first open one is \(m=20\), \(n=53\)), measures that are not AD-regular. The method (positive semi-definite three-point kernels) cannot cover all of them: for \(m\ge62\), \(n-m\ge36\) and for \(m\ge32\), \(n-m\ge60\) only the trivial decomposition exists; this is no evidence against the statement.
- 2026-12-22, 06:50 PT: literature status unchanged (PARTIALLY SOLVED). **Larger range by this project** (hostile audit and blind reconstruction VALID; `targets/square-function-sio-direct/AUDIT.md`, Part 3): a duality \(m\leftrightarrow n-m\) by the Fourier transform gives both criteria for all \(1<m<n\) if \(n\le53\), and in every dimension for \(m\le13\) and for \(n-m\le13\) (and for some further pairs). Open: the necessity for \(n\ge54\), \(m\ge14\), \(n-m\ge14\) (some of these pairs are also settled; the first open ones are \(n=54\), \(20\le m\le34\)), measures that are not AD-regular. Limits of three-point arguments (`targets/riesz-forms-higher-degree/AUDIT.md`): see the last line of P053-Q1.
- 2026-12-22, 07:30 PT: **SOLVED in codimension one, the setting of the source** (refereed): D. Dąbrowski, X. Tolsa, Mem. Amer. Math. Soc. 321 (2026), no. 1634 (arXiv:2402.08615v2; with X. Tolsa, arXiv:2106.00680), Theorem 1.2: for \(\mu\) without point masses the \((n-1)\)-dimensional Riesz transform in \(\mathbb R^n\) is bounded on \(L^2(\mu)\) if and only if \(\mu\) has growth of degree \(n-1\) and the energy of its \(\beta\)-numbers on every ball is at most a multiple of the mass; sufficiency Girela-Sarrión 2019. Label changed after a unanimous vote of three readers (`catalog/recheck/panel_1.md`, `panel_2.md`, `panel_3.md`). *Confirmation of the setting:* the only criterion in several dimensions in the source is Theorem 6.2, for the \((n-1)\)-dimensional Riesz transform (§6, item 4: "Let us be in \(\mathbb R^n\) now. Let \(E\) be a compact subset of \(\mathbb R^n\) such that \(0<\mathcal H^{n-1}(E)<\infty\)"); items 2) and 3) of §6 are about the plane; the two preprints of 1999 have no remark on several dimensions. The first lines of §6 (item 1, Theorem 6.1) were not accessible; the text applies Theorem 6.1 only in the plane. *Extension, not in the source:* \(1<m<n-1\), proved by this project for \(n\le53\) and for \(\min(m,n-m)\le13\) (see the line above), open for \(n\ge54\), \(m\ge14\), \(n-m\ge14\) (some of these pairs are also settled), and there only for measures that are not AD-regular.
- 2026-12-22, 09:29 PT: literature status unchanged (SOLVED in codimension one). **Extension, larger range by this project** (hostile audits and blind reconstructions VALID; `targets/riesz-null-forms-integer/AUDIT.md`, Part 2): for \(1<m<n-1\) both criteria hold if \(n\le59\), and in every dimension for \(m\le14\) and for \(n-m\le14\) (and for some further pairs). Open: the necessity for \(n\ge60\), \(m\ge15\), \(n-m\ge15\) (some of these pairs are also settled; the first open ones are \(n=60\), \(m=18,20,\dots,42\)), measures that are not AD-regular.

### P051-Q1: deriving the sharp dimensional dilation inequality from the dimension-free one
- Statement: Can the sharp inequality |A|^{1/n} ≥ δ|A_δ|^{1/n} + (1 − δ)|K|^{1/n} (A ⊂ K ⊂ R^n convex, A_δ the δ-dilation) be deduced from the dimension-free |A| ≥ |A_δ|^δ|K|^{1−δ}, the way additive Brunn–Minkowski follows from its multiplicative form?
- Status: UNCLEAR
- Evidence:
  - This is a methodological question with no definite yes/no content; both inequalities are theorems.
  - Bobkov–Nazarov 2007/08 (P051) prove μ(A) ≥ (δμ(A_δ)^κ + 1 − δ)^{1/κ} for κ-concave μ.
  - Independently, M. Fradelizi, Electron. J. Probab. 14 (2009), no. 71, 2068–2090, DOI 10.1214/ejp.v14-695.
  - No later paper discusses such a derivation. I scanned the titles of the 20 OpenAlex works citing BN and the 29 citing Fradelizi, and opened Tsuji 2021 and Tsuji 2024.
- Most recent confirmation of openness: none found; nobody has restated the question.
- Best known results now: both inequalities are proved (by localization and rearrangement).
- Searches done (2026-12-06):
  - arXiv API: abs:"dilation" AND abs:"concave measures" (4); abs:"dilation inequalities" (4); abs:"dilation-type" (5); abs:"Nazarov" AND abs:"Sodin" AND abs:"Volberg" AND abs:dilation (1: Fradelizi).
  - OpenAlex: cites:W2031568495 (BN, 20); cites:W2122977648 (Fradelizi, 29).
  - zbMATH "dilation-type inequalities" (5).
  - MathOverflow "dilation inequality log-concave" (1, irrelevant), "dilation Nazarov" (2, irrelevant); MSE (0/0).
- Attack assessment: precision=vague; tractability in a 2-day intense effort=medium; key difficulty=A_δ is determined by A, so there is no free scaling parameter to tensorize;
  suggested angle=apply the dimension-free inequality to the sub-bodies K′ ⊂ K and use (A ∩ K′)_δ ⊇ A_δ ∩ K′, or apply it to product/cone liftings of K in R^{n+m}, then optimize.
- Update 2026-12-22 (project result, N104): status unchanged, UNCLEAR (a question about a method); partial answer, verified by a hostile audit and a blind reconstruction. In every dimension the sharp inequality does not follow from the dimension-free one by arguments that use only the formal properties of A ↦ A_δ; an extension property on intervals is sufficient, but only through the known theorem; for n = 1 there is a derivation by a change of scale. Open for n ≥ 2. `targets/dilation-from-dimension-free-2/AUDIT.md`. Citing works of Bobkov–Nazarov and Fradelizi 2009 scanned again on 22 December 2026: no paper on such a derivation.
- Our progress (verified, from `problems.yaml`): N104 — partial; see [sheet](problems/N104-deriving-the-sharp-dimensional-dilation-inequali/problem.pdf), `targets/dilation-from-dimension-free-2/AUDIT.md`.

### P051-Q2: a transport proof of the sharp dilation inequalities
- Statement: Give a proof by transference plans (Knothe-type or other transport maps) of the sharp inequality μ(A) ≥ (δμ(A_δ)^κ + 1 − δ)^{1/κ} for κ-concave probability measures μ, already for measures on an interval.
- Status: STILL OPEN
- Evidence:
  - The known sharp proofs use Lovász–Simonovits localization plus a one-dimensional rearrangement: Nazarov–Sodin–Volberg 2002 for κ = 0, Bobkov–Nazarov 2007/08, and Fradelizi 2009.
  - Klartag's needle decomposition via L¹ optimal transport (Mem. AMS 2017, arXiv:1408.6322) replaces the localization step only.
  - S. Tsuji, Anal. Geom. Metr. Spaces 9 (2021), DOI 10.1515/agms-2020-0128, arXiv:2104.04705, extends the sharp inequalities to weighted Riemannian manifolds this way. His one-dimensional step is still the NSV/BN decreasing rearrangement.
  - Transport by triangular maps gives only weaker forms (Bobkov). Tsuji, Electron. J. Probab. (2024), DOI 10.1214/24-ejp1122, arXiv:2305.07268, gives no transport proof either.
- Most recent confirmation of openness:
  - Tsuji 2021 (arXiv:2104.04705, §1): "Bobkov [B1], [B2] showed a weak type of (a) using triangular maps in mass transport theory, and Bobkov and Nazarov [BN] and Fradelizi [F] used the localization method to prove (a)."
  - The same paper: "we can completely recover Theorem [Klartag's] by combining the subsequent arguments in this paper with … the decreasing rearrangement used in [NSV] and [BN]".
  - No 2022–2026 paper gives a transport proof.
- Best known results now: the sharp inequality for all κ ≤ 1 (localization and rearrangement); transport gives only non-sharp forms.
- Searches done (2026-12-06):
  - arXiv API: abs:transference AND abs:dilation (182, all unrelated once filtered for convex/log-concave abstracts); abs:Knothe AND abs:dilation (0); abs:dilation AND abs:"log-concave" AND abs:transport (0); abs:"convex measures" AND abs:"large deviations" (1); abs:"Lovasz-Simonovits" AND abs:dilation (0).
  - OpenAlex full-text "dilation inequality" AND transport, 2024+ (4; only Tsuji 2024 relevant); citing works of BN (20) and Fradelizi (29), titles scanned.
  - Grepped the sources of 2104.04705 and 2305.07268.
  - MathOverflow/MSE as in P051-Q1.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium; key difficulty=A_δ is defined through Lebesgue measure on segments, which transport maps distort, so the dilation structure is not preserved;
  suggested angle=in dimension one, push μ to the extremal κ-affine density by the monotone map and prove the inequality for the image set via convexity of the quantile function. That would give a 1D transport proof, which Knothe maps could then lift.
- 2026-12-22: status unchanged (STILL OPEN in the literature for n ≥ 2; no new paper found among the works citing Bobkov–Nazarov). Own results: for n = 1 the sharp inequality follows from one transference plan; for every n ≥ 2 the density of A on the transport segments of the Knothe map or of the Brenier map does not suffice (counterexamples with uniform measures, every δ, every κ ≤ 1/n). Open: a proof through these maps with more information, or through other maps. Sheet N105, `targets/dilation-transport-2/AUDIT.md`.
- 2026-12-22 (07:17 PT): literature status unchanged (STILL OPEN); own result, stays partial. In every dimension n ≥ 2 the sharp inequality follows from the density of A on the initial pieces of the segments of one transference plan, Monge's map for the cost |x−y|, for all κ-concave measures (κ ≤ 1), without smoothness or a first moment. So in the literal sense the question has a positive answer in every dimension; but for n ≥ 2 the proof decomposes the measure into the transport rays (Klartag's needles) and is a localization argument, with which the source contrasts transference plans. Credit added: Klartag himself states the sharp inequality on manifolds (Mem. AMS 249 (2017), no. 1180, Section 5.3, (2); in the published version, not in arXiv:1408.6322v1). Open: a proof for n ≥ 2 by a transference plan without needles. Sheet N105, `targets/dilation-needle-plan/AUDIT.md`.
- Our progress (verified, from `problems.yaml`): N105 — partial; see [sheet](problems/N105-a-transport-proof-of-the-sharp-dilation-inequali/problem.pdf), `targets/dilation-needle-plan/AUDIT.md`.

### P052-Q1: Exact rate of decay of \(\mathrm{Fav}(\mathcal K_n)\)
- Statement: determine \(\phi(n)\) with \(\mathrm{Fav}(\mathcal K_n)\asymp\phi(n)\) for the four-corner Cantor approximants \(\mathcal K_n=\mathcal C_n\times\mathcal C_n\).
- Status: SOLVED (preprint), since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20), before that STILL OPEN.
- Evidence:
  - Lower bound: \(\mathrm{Fav}(\mathcal K_n)\gtrsim\log n/n\), Bateman–Volberg, Math. Res. Lett. 17 (2010) 959–967, doi 10.4310/MRL.2010.v17.n5.a12.
  - Refereed upper bound: \(C_\delta n^{-1/6+\delta}\), Nazarov–Peres–Volberg, St. Petersburg Math. J. 22 (2011), arXiv:0801.2942.
  - Unrefereed upper bounds:
    - Marshall, arXiv:2509.02882 (latest version, 2026): \(N^{-1/5+u}\) for every \(u>0\). An earlier version claimed \(1/4\), now withdrawn. The author writes: "Anything beyond this \(1/5\) barrier would require either a significant reworking of the combinatorial arguments … or else another perspective".
    - Lean-verified \(Cn^{-156307/625000}=Cn^{-0.2500912}\) (see P052-Q3).
  - Claimed solution (why UNCLEAR): Y. Peng, H. Tang, Z. Zheng, "The exact asymptotic for the Favard length of the four-corner Cantor set", Hexagon preprint 2612.01998v2 (Dec 14, 2026), https://hexagonmath.org/2612.01998v2, Theorem 1.1: \(\mathrm{Fav}(\mathcal K_n)\sim\mathcal C\log n/n\) and \(c\log n/n\le\mathrm{Fav}(\mathcal K_n)\le B\log n/n\). The record declares a mix of human-written and AI-generated text (AI tools used for derivations, certificates and a Lean 4 formalization whose clean build is not yet verified); unrefereed, not independently checked. Not counted as solved under the policy for AI-assisted claims.
- Most recent confirmation of openness (before the Dec 2026 claim):
  - Dąbrowski, "Survey on Favard length and rectifiability", arXiv:2610.35502 (Oct 2026): "What is the rate of decay of \(\mathrm{Fav}(K_n)\)? … improved in a very recent preprint of Marshall to \(\mathrm{Fav}(K_n)\lesssim_\varepsilon n^{-(1/5-\varepsilon)}\)". On \(\log n/n\): "currently this is the best lower bound for \(\mathrm{Fav}(K_n)\)".
  - Łaba–McDonald–Taylor, arXiv:2607.28793 (July 2026), also treat the rate as open.
- Best known results now: \(c\log n/n\le\mathrm{Fav}(\mathcal K_n)\le Cn^{-0.2500912}\). The upper bound is Lean-verified and unrefereed; the best refereed exponent is \(1/6-\delta\).
- Searches done: OpenAlex citing P052 (42; all 2024–2026 items opened); OpenAlex full text "four-corner Cantor set" (103); zbMATH "Favard length four corner Cantor" (10) and "Improved Power Laws Favard Length" (1, preprint); WebSearch (Favard length / four-corner Cantor / exponent 2026 / Lean formalization); a public code repository (FavardLength repository); 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=Fourier small-value and large-value combinatorics stall near exponent \(1/4\), and a better lower bound needs new geometry; suggested angle=mine the Lean-verified argument past \(1/4\) for a further gain, or improve Bateman–Volberg's \(\log n\) factor.
- 2026-12-21: **exponent settled; status word stays UNCLEAR.** C. Marshall, I. Uriarte-Tuero, "The Favard length of the four-corner Cantor set", arXiv:2612.32861v1 (20 Dec 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1.1: \(\mathrm{Fav}(\mathcal K_n)\le C(\log(n+2))^A/n\). With Bateman–Volberg: \(\mathrm{Fav}(\mathcal K_n)=n^{-1+o(1)}\), so \(p=1\). Complete proof checked line by line by two readers of this project, no gap (`catalog/recheck/sweep2_A.md`, block N040; `catalog/recheck/second_check_N040.md`). Open: the exact order between \(\log n/n\) and \((\log n)^A/n\); the claim \(\log n/n\) of Peng–Tang–Zheng is unrefereed and not checked here, therefore UNCLEAR and not PARTIALLY SOLVED. The line "Best known results now" above is superseded.
- 2026-12-22, 01:28 PT: **SOLVED (preprint).** Y. Peng, H. Tang, Z. Zheng, "The exact asymptotic for the Favard length of the four-corner Cantor set", Hexagon preprint 2612.01998v2 (14 Dec 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1.1: \(\mathrm{Fav}(\mathcal K_n)\sim\mathcal C\log n/n\) with \(\mathcal C=\frac{18}{\pi}\sum_{j\ge0}8^{-j}(1+16^{-j}/4)^{-3/2}=4.9016\ldots\). So \(\phi(n)=\log n/n\) and \(p=1\); the lower bound of Bateman–Volberg is sharp, and nothing of the question stays open. The text of the proof was read line by line by two readers of this project, no gap (`catalog/recheck/deep_check_N038_A.md`, `catalog/recheck/deep_check_N038_B.md`). Proposition 4.2 of the preprint rests there on a machine-checked certificate, which is not counted; this project replaced it by a proof with a small finite computation (`deep_check_N038_B.md`, Section 4; programs in `catalog/recheck/code_N038_B/`), which the other reader has checked, with a program of his own (02:37 PT). The line "Status" and the words on the claim and on the open order above are superseded.

### P052-Q2: Does \(\mathrm{Fav}(\mathcal K_n)\) decay like \(n^{-1}\)?
- Statement: is \(\mathrm{Fav}(\mathcal K_n)\le C/n\)?
- Status: SOLVED (negative).
- Evidence: Bateman–Volberg, "An estimate from below for the Buffon needle probability of the four-corner Cantor set", Math. Res. Lett. 17 (2010), no. 5, 959–967, doi 10.4310/MRL.2010.v17.n5.a12, proves \(\mathrm{Fav}(\mathcal K_n)\ge c\log n/n\). Dąbrowski (arXiv:2610.35502) notes the \(1/n\) rate "initially … was conjectured to be sharp. Surprisingly, Bateman and Volberg … found a geometric argument giving an extra \(\log\) factor".
- Most recent confirmation of openness: n/a.
- Best known results now: as in P052-Q1.
- Searches done: as in P052-Q1; 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed).

### P052-Q3: Beating the \(n^{-1/4}\) barrier for the upper bound
- Statement: prove \(\mathrm{Fav}(\mathcal K_n)=O(n^{-p})\) for some \(p>1/4\).
- Status: SOLVED (preprint), since 2026-12-21; see the last two lines of this block. Earlier: UNCLEAR (claimed solved, machine-checked in Lean 4/Mathlib; unrefereed, with no refereed human-readable paper).
- Evidence:
  - Source: [public code repository] (Yongxi Lin; README: informal manuscripts written with an AI tool, Lean proof produced by AI agents; Sept 2026).
  - Theorem `Favard.favard_le_rpow_beyond_quarter : ∃ C > 0, ∀ n : ℕ, 1 ≤ n → favardLength n ≤ C * (n : ℝ) ^ (-(156307 / 625000 : ℝ))`. Here \(156307/625000=0.2500912\).
  - My own verification on 2026-12-06:
    - The definitions in `FavardLength/Defs.lean` are textually identical to `Challenge.lean`. `cantorApprox`, `fourCorner`, `proj θ p = p.1 cos θ + p.2 sin θ`, `projLength` and `favardLength = (∫_0^π projLength)/π` match the catalogue's \(\mathcal C_n\), \(\mathcal K_n\) and \(\mathrm{Fav}\) exactly.
    - `lake build Solution` (Lean v4.35.0-rc2, Mathlib v4.35.0-rc2) succeeded: 3254 jobs.
    - `#print axioms Favard.favard_le_rpow_beyond_quarter` lists only `[propext, Classical.choice, Quot.sound]`.
    - There is no `sorry`, `axiom` or `native_decide` outside the challenge file, and `comparator.json` permits only those three axioms.
- Caveat: the gain over \(1/4\) is \(9.1\cdot10^{-5}\). Marshall's arXiv paper withdrew its \(1/4\) claim and now claims only \(1/5\).
- Second claim (re-check of 2026-12-20): the AI-assisted unrefereed Hexagon preprint 2612.01998v2 (Peng–Tang–Zheng, Dec 2026; see P052-Q1) claims \(\mathrm{Fav}(\mathcal K_n)\le B\log n/n\), i.e. every exponent \(p<1\); not counted as solved.
- Most recent confirmation of openness: n/a.
- Best known results now: exponent \(0.2500912\) (Lean-verified).
- Searches done: WebSearch and a public code repository for Favard length Lean formalizations past 1/4; local Lean build; 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed). Useful for the project as a verified base for pushing the exponent further.
- 2026-12-21: **SOLVED (preprint).** C. Marshall, I. Uriarte-Tuero, "The Favard length of the four-corner Cantor set", arXiv:2612.32861v1 (20 Dec 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1.1: \(\mathrm{Fav}(\mathcal K_n)\le C(\log(n+2))^A/n\) for all \(n\ge1\), so every exponent \(p<1\) is admissible. Complete proof checked independently twice, line by line, no gap (`catalog/recheck/sweep2_A.md`, block N040; `catalog/recheck/second_check_N040.md`). The proof does not rest on a formalization or on a computation.
- 2026-12-22, 01:28 PT: the exact order is \(\log n/n\) (Peng–Tang–Zheng, preprint; see P052-Q1). So the bound of the previous line holds with \(A=1\), and the words "not counted as solved" on this preprint above are superseded.

### P053-Q1 / P083-Q1 / P097-Q1 / P104-Q2 / P108-Q1 / P110-Q2 / P111-Q1: Mateu–Prat–Verdera conjecture for non-integer \(s\)
- Statement: common core. For \(d\ge3\), \(s\in(1,d-1)\setminus\mathbb Z\) and non-atomic \(\mu\) with \(R^s_\mu\) bounded on \(L^2(\mu)\), show \(\int_Q\int_0^\infty(\mu(Q\cap B(x,r))/r^s)^2\frac{dr}{r}d\mu\le C\mu(Q)\) for all cubes \(Q\). Equivalently, \(\gamma_{s,+}\lesssim C_{\frac23(d-s),\frac32}\).
- How each formulation differs:
  - P053-Q1: capacity form \(\gamma_{s,+}(E)\le C\,C_{\frac23(d-s),\frac32}(E)\), for all non-integer \(s\in(0,d)\). The reverse inequality is proved in P053 for all \(s\).
  - P083-Q1: the two-sided \(\gamma_s\asymp\operatorname{cap}_{\Phi,s}\) with \(\Phi=t^2\), \(s\in(0,d)\setminus\mathbb N\). The lower bound is ENV; the upper bound is the content.
  - P097-Q1: the sharp \(p=2\) bound \(\int\mathbb W_2(\mu)\,d\mu\le C\|\mu\|\), stated for \(s\in(d-1,d)\) "and conjecturally all non-integer \(s\)".
  - P104-Q2: \(s\in(1,d)\setminus\mathbb Z\).
  - P108-Q1, P110-Q2 and P111-Q1: exactly the common core.
- Status: STILL OPEN for the common core (P108-Q1, P110-Q2, P111-Q1); PARTIALLY SOLVED for P053-Q1, P083-Q1 and P104-Q2; SOLVED as stated for P097-Q1.
  - P097-Q1 is SOLVED because it is stated for \(s\in(d-1,d)\).
  - P053-Q1, P083-Q1 and P104-Q2 are PARTIALLY SOLVED: the ranges \((0,1)\) and \((d-1,d)\) are done, and \((1,d-1)\setminus\mathbb Z\) is open.
  - P108-Q1, P110-Q2 and P111-Q1 are STILL OPEN.
- Evidence:
  - \(s\in(0,1)\): Mateu–Prat–Verdera, J. Reine Angew. Math. 578 (2005).
  - \(s\in(d-1,d)\): Jaye–Nazarov–Reguera–Tolsa (JNRT, = P111), Mem. AMS 266 (2020), no. 1293, doi 10.1090/memo/1293, arXiv:1602.02821.
    - Thm 1.1 gives \(L^2\)-boundedness \(\Leftrightarrow\) the Wolff energy condition.
    - The quantitative Thm 4.1 gives \(\sum_Q D_\mu(Q)^2\mu(Q)\le C(s,d)\mu(\mathbb R^d)\).
    - With Volberg's and Prat's \(\gamma_{s,+}\asymp\gamma_{op}\), this yields the capacity forms of P053-Q1 and P083-Q1 for \(s\in(d-1,d)\).
  - Results for all non-integer \(s\), but for larger operator classes or special supports:
    - all antisymmetric CZOs bounded \(\Leftrightarrow\) Wolff: Jaye–Nazarov, arXiv:1604.02014 (= P108);
    - Mattila–Preiss kernels or the square function \(\Leftrightarrow\) Wolff: JNT, Adv. Math. 339 (2018), doi 10.1016/j.aim.2018.09.025 (= P110);
    - uniformly disconnected supports: Reguera–Tolsa, Trans. AMS 368 (2016);
    - Cantor sets: Tolsa (JGA 2011), Eiderman–Volberg.
- Most recent confirmation of openness:
  - JNRT (Mem. AMS 2020): "Here we settle the case of \(s\in(d-1,d)\). The case of \(s\in(1,d-1)\backslash\mathbb Z\) remains open."
  - Jaye–Nazarov (arXiv:1604.02014): "It is an open problem whether the boundedness of the \(s\)-Riesz transform is equivalent to the Wolff energy condion (1.2) if \(s\in(1,d-1)\backslash\mathbb N\)."
  - No 2021–2026 paper revisits it: Tolsa ICM 2026 does not discuss non-integer \(s\); OpenAlex full text "Mateu-Prat-Verdera conjecture" returns only 2018 papers; arXiv and zbMATH show no post-2021 work on non-integer Riesz transforms.
- Best known results now: in \((1,d-1)\setminus\mathbb Z\) only Vihtilä's qualitative statement (lower density \(=0\) a.e.); even the ENV-type unboundedness is open (next block).
- Searches done: OpenAlex citing P053 (23), P083 (10), P097 (11+4), P104 (15), P108 (1), P110 (9), P111 (14).
  - OpenAlex full text "Mateu-Prat-Verdera conjecture" (2) and "Riesz transform of codimension smaller than one" (9).
  - arXiv `abs:"Riesz transform" AND abs:"non-integer"` (2), `all:` variant (5), `abs:"Wolff energy" AND abs:Riesz` (3), `abs:"s-Riesz transform"` (4), `abs:Riesz AND abs:"non-integer dimension"` (4), `abs:Riesz AND abs:"Wolff potential"` (7).
  - zbMATH "Riesz transform Wolff energy" (2), "Mateu Prat Verdera" (4), "non-integer Riesz transform" (7).
  - WebSearch (non-integer \(s\) / \(1<s<d-1\) / open problem 2024–2026); Tolsa's recent-papers page (nothing new).
  - All 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=for \(s<d-1\) there is no maximum principle and no positivity tool (MPV's curvature and JNRT's \((d-1,d)\) potential theory both fail); suggested angle=attack the easier gateways first: P118-Q1 (maximum principle), P108-Q2 (homogeneous kernels) and P104-Q1(a) (reflectionless \(\Rightarrow0\)).
- 2026-12-22, 00:09 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit, blind reconstruction, third reading; `targets/riesz-square-function/AUDIT.md`): the conjecture is true for all non-integer \(s\) if \(d\le11\), and for \(\min(s,d-s)\le s_d\) if \(d\ge12\) (\(s_d>3\), \(s_{12}=5.35\ldots\), \(s_d\to3\)), in all seven formulations. Open: \(d\ge12\), \(s_d<s<d-s_d\).
- 2026-12-22, 04:38 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (hostile audits and blind reconstructions VALID; `targets/riesz-null-forms-integer/AUDIT.md`): the conjecture is true for all non-integer \(s\) if \(d\le50\), and in every dimension for \(s\le13\) and for \(d-s\le3\) (and for some further pairs), in all seven formulations. Open: \(d\ge51\), \(s>13\), \(d-s>3\) (some of these pairs are also settled). The method (positive semi-definite three-point kernels) cannot cover all of them: for \(s\ge62\), \(d-s\ge36\) and for \(s\ge32\), \(d-s\ge60\) only the trivial decomposition exists; this is no evidence against the statement.
- 2026-12-22, 06:50 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (hostile audit and blind reconstruction VALID; `targets/square-function-sio-direct/AUDIT.md`, Part 3): if \(1<\kappa<d-1\) and \((\kappa,d)\) has a positive three-point kernel that is a finite sum of monomials in the squared distances, then its Fourier transform in \(y-x\), \(z-x\) is a positive kernel for \((d-\kappa,d)\). So the conjecture is true for all non-integer \(s\) if \(d\le51\), and in every dimension for \(s\le13\) and for \(d-s\le13\) (and for some further pairs), in all seven formulations. Open: \(d\ge52\), \(s>13\), \(d-s>13\) (some of these pairs are also settled). Limits of three-point arguments (`targets/riesz-forms-higher-degree/AUDIT.md`, two checks VALID): a non-negative remainder in the identity never helps; and for \(s\ge62\), \(d-s\ge36\) and for \(s\ge32\), \(d-s\ge60\) the symmetry, the positivity and the growth of the pair and triple correlations of a measure alone do not bound the oscillation of the density. This is no evidence against the statement. Credit added to the sheet: Chousionis–Prat–Tolsa (IMRN 2016), Theorem 1.1, density differences.
- 2026-12-22, 09:29 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (hostile audits and blind reconstructions VALID; `targets/riesz-null-forms-integer/AUDIT.md`, Part 2): the conjecture is true for all non-integer \(s\) if \(d\le57\), and in every dimension for \(s\le14\) and for \(d-s\le14\) (and for some further pairs), in all seven formulations. New: integration over one more variable turns a three-point kernel of order 15 that is not positive into one of order 14 that is positive in every dimension; seven further rational kernels in dimension 60 and one in dimension 65; positivity by exact computations. Open: \(d\ge58\), \(s>14\), \(d-s>14\) (some of these pairs are also settled). The limits of the method are unchanged.
- Our progress (verified, from `problems.yaml`): N041 — partial; see [sheet](problems/N041-mateu-prat-verdera-conjecture-for-non-integer-s/problem.pdf), `targets/riesz-null-forms-integer/AUDIT.md`.

### P054-Q1: Uniformly bounded orthonormal basis of span{e^{iξ_j x}} after a bounded change of density
- Statement: Is there an absolute C such that, for all N and real ξ_1 < … < ξ_N, the space H = span{e^{iξ_j x}} on I = [0,1] has a weight w with C^{−1}1_I ≤ w ≤ C 1_{3I} and an L²(w)-orthonormal basis u_1, …, u_N of H with ‖u_j‖_{L^∞(I)} ≤ C for all j?
- Status: STILL OPEN in the literature; solved by this project in the strongest form, see the last line of this block.
- Evidence:
  - None of the 34 OpenAlex-listed citing works constructs such a basis or mentions the question. Titles were scanned, and the arXiv texts of Bernicot 1211.5218, Guo–Zorin-Kranich 2010.00812, Zorin-Kranich 1902.10577, Di Plinio–Ou 1510.06433 and Di Plinio 2611.02768 were grepped for "orthonormal basis", "uniformly bounded" and "Borwein".
  - The October 2026 solutions of Rudin's problem are in a different setting: homogeneous polynomials on complex spheres. They are F. Gonçalves, J. P. Ferreira, M. Radziwiłł, arXiv:2610.14160, and P. Wang, F. Zhang, Z. Zhu, arXiv:2610.29946.
- Most recent confirmation of openness: no later paper restates it. The published paper (Math. Res. Lett. 17 (2010)) says the needed estimate would follow from an "(almost) orthonormal basis … or an appropriate perturbation of the Hilbert space". It then proves only the special cases listed below and uses the Borwein–Erdélyi inequality instead.
- Best known results now:
  - Special cases (proofs not included in the paper): separated frequencies ξ_j − ξ_{j−1} > |I|^{−1}, and localized frequencies ξ_N − ξ_1 ≤ C_ε N^{1−ε}|I|^{−1}.
  - In general, only the Nikolskii-type bound ‖v‖_{L^∞(I)} ≤ N^{1/2}|I|^{−1/2}‖v‖_{L²(3I)} (Borwein–Erdélyi).
- Searches done (2026-12-06):
  - OpenAlex DOI 10.4310/MRL.2010.v17.n3.a11: W2963928614 (37 citations); `cites:W2963928614`: 34 citing works.
  - arXiv `all:"uniformly bounded orthonormal"`: 13; `all:"bounded orthonormal basis" AND subspace`: 0; `all:"orthonormal basis" AND "exponential sums" AND bounded`: 2.
  - zbMATH `ti:"uniformly bounded orthonormal"`: 19; `ti:"bounded orthonormal"` with author Kashin: 1.
  - OpenAlex full text `"orthonormal basis" "exponential sums" "uniformly bounded"`: 174 (noise); `"Nazarov, Oberlin" "orthonormal basis"`: 1; OpenAlex search "uniformly bounded orthonormal basis exponential sums interval Nikolskii": 86 (none relevant).
  - WebSearch (bounded orthonormal basis, span of exponentials, change of density): 5, nothing new.
- Attack assessment: precision=semi (the class of admissible inner products is not fixed by the paper); tractability in a 2-day intense effort=low-medium; key difficulty=an absolute constant for arbitrary frequency configurations, where clusters behave like polynomials and gaps like separated exponentials;
  suggested angle=split the frequencies into separated clusters, apply the two known cases cluster by cluster and glue with a bounded change of density; or adapt the 2026 discrepancy-type constructions for Rudin's problem.
- 2026-12-22: literature status unchanged (STILL OPEN; searches repeated on 2026-12-21 and 2026-12-22: 41 citing entries, arXiv, web; nothing on this question). **Solved by this project in the strongest form** (sheet N187, with the complete proof; hostile audit and blind reconstruction VALID, `targets/flat-orthonormal-bases/AUDIT.md`): for every finite set of real frequencies the space H with the inner product of L²(3I) itself has an orthonormal basis bounded by C|I|^{−1/2} on I, with one absolute constant C. So the statement at the top of this block is true with w = 1_{3I}. More generally, for every finite multiset of complex frequencies and every interval J the bound C·dist(x, ∂J)^{−1/2} holds for an orthonormal basis in L²(J). The proof uses the Carleson–Hunt theorem.
- Our progress (verified, from `problems.yaml`): N187 — answered; see [sheet](problems/N187-uniformly-bounded-orthonormal-basis-of-span-e-i/problem.pdf), `targets/flat-orthonormal-bases/AUDIT.md`.

### P055-Q1: symmetric Mahler conjecture
- Statement: For every origin-symmetric convex body K ⊂ R^n, vol(K)·vol(K°) ≥ 4^n/n!.
- Status: SOLVED (preprint), positive answer in every dimension, since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved in an unrefereed 2026 preprint with a machine-checked formalization)
- Evidence:
  - An unrefereed 2026 preprint, "The symmetric Mahler conjecture and its equality cases", dated Sep 22, 2026 and made public Oct 6, 2026, was produced by an AI system. It proves the inequality for all n, with equality exactly for linear images of Hanner polytopes.
  - It comes with a machine-checked Lean 4 formalization. I checked that the formal main theorem states the inequality faithfully and that an automated statement-versus-proof comparator accepted it.
  - Caveat: public commentaries up to late Nov 2026 report no independent human verification yet.
  - Earlier: n = 3 by Iriyeh–Shibata, Duke Math. J. 169 (2020). Chen–Li–Xi–Xu, arXiv:2605.09334 (2026), prove the non-symmetric Mahler conjecture in R³ (abstract: "This paper solves the conjecture for general convex bodies in three dimensions") and give a new proof of the symmetric 3D case; a further new symmetric 3D proof is arXiv:2605.13795; local minimality of the cube in P055 (Duke 2010).
  - Gardner's update V3.0 (Sep 14, 2026), written before the release, still lists Mahler's problem as solved only for n = 3.
- Most recent confirmation of openness: n/a.
- Best known results now: the inequality and its equality cases for all n (unrefereed, formally verified).
- Searches done (2026-12-06):
  - arXiv API: ti:Mahler AND abs:conjecture (82, mostly about Mahler measure; relevant: 2605.09334, 2605.13795); abs:"volume product" AND abs:Mahler (23).
  - WebSearch: "symmetric Mahler conjecture proof 2026" and variants (about 5 links each).
  - MathOverflow "Mahler conjecture proof" (18) and "symmetric Mahler" (13), none newer than the release; MSE (3/5, irrelevant).
  - Read the manuscript and its formal statement.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none (at most an independent human check).
- 2026-12-21: **SOLVED (preprint).** "The symmetric Mahler conjecture and its equality cases", manuscript without named human authors, dated 22 September 2026, public since 6 October 2026, version 1, DOI 10.83295/35f2-3xu3 (unrefereed; automated assistance disclosed by the authors), Theorem 1.1: vol(K)·vol(K°) ≥ 4^n/n! for every n ≥ 1 and every origin-symmetric convex body K ⊂ R^n, with equality exactly for the invertible linear images of Hanner polytopes. Complete proof read line by line, independently, by two readers, the inequality and the equality cases, no gap (`catalog/recheck/deep_check_N106_A.md`, `catalog/recheck/deep_check_N106_B.md`; sheet N106). Nothing of the question remains open; not settled by it: bodies without symmetry for n ≥ 4 (claimed in an unrefereed manuscript, DOI 10.83295/gypt-9jav, not checked here) and stability with an explicit constant for n ≥ 3.

### P057-Q1: Structure of the Bernstein extremal entire function (Conjecture 7.1)
- Statement: Show that the entire function F of exponential type 1 that best approximates |x|^p uniformly on ℝ has the form F(z) = z^p + (−1)^{[p/2]} E cos φ(z). Here φ maps the upper half-plane conformally onto the domain above a curve u + iv = φ(x) satisfying L sin v(x) sinh u(x) = x.
- Status: STILL OPEN.
- Evidence:
  - No paper proves or refutes Conjecture 7.1.
  - D. S. Lubinsky, "Scaling limits of polynomials and entire functions of exponential type" (Approximation Theory XV, Springer Proc. Math. Stat. 201, 2017), poses "Problem 2.2. Give an explicit description of the function H*_α" and refers to the comb-function approach (Eremenko; NPVY).
  - Eremenko–Yuditskii, "Comb functions", arXiv:1109.1464: extremal functions are represented through comb (MacLane-class) conformal maps, which in general have no simple closed form.
  - Ganzburg, arXiv:2103.09376, and Gorbachev, arXiv:2607.02669 (2026, Bernstein–Ganzburg limit theorems for weighted approximation), are limit and existence theorems, not structure results.
- Most recent confirmation of openness: Lubinsky 2017, Problem 2.2. No statement from 2023–2026 was found, and no claim of a solution.
- Best known results now:
  - Existence of F and of μ(p) (Bernstein).
  - A comb/MacLane representation of extremal functions (Eremenko–Yuditskii).
  - Explicit solution of the analogous two-interval (a > 0) problem, where the equation is linear (NPVY, Theorems 3.1 and 4.1).
- Searches done:
  - OpenAlex: DOI 10.1007/s00365-008-9007-1 gives W2057446625; citing works: 6.
  - arXiv: `all:"Bernstein constant"` (7); `au:Ganzburg` (14); `all:"exponential type" AND abs:"|x|" AND abs:approximation AND abs:Bernstein` (5).
  - zbMATH `ti:"Bernstein constant"`: 4 (Gal 2015, Lubinsky 2004, Ganzburg 2002, Bojanić–Elkins 1975).
  - WebSearch ×2 (paraphrased: "Bernstein extremal entire function |x| exponential type explicit"; "Bernstein constant closed form 2026").
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=the nonlinear Hilbert-transform equation L sin ρ sinh(ρ̃ + x) = x has an unknown constant L; suggested angle=prove the structural form without an explicit solution, by combining the Eremenko–Yuditskii comb representation with the alternation structure of the error.
- Our progress (verified, from `problems.yaml`): N155 — answered; see [sheet](problems/N155-structure-of-the-bernstein-extremal-entire-funct/problem.pdf), `targets/bernstein-extremal-structure/AUDIT.md`.

### P057-Q2: Closed form of the Bernstein constant μ(p)
- Statement: Determine in closed form μ(p) = lim n^p E_n(|x|^p; [−1, 1]), in particular β = μ(1).
- Status: STILL OPEN.
- Evidence:
  - Varga–Carpenter, Constr. Approx. 1 (1985) 333–348, estimated β ≈ 0.28016 94990 23869 13303 64364 91230 67200 00424 82139 81236 (50 digits). This disproved Bernstein's guess 1/(2√π). They wrote: "It remains an open question whether the constant β … can be expressed in terms of known mathematical functions and/or constants."
  - Lubinsky 2017: "Problem 2.1. Give an explicit representation for Λ₁". See also Lubinsky, "Towards a representation for the Bernstein constant" (2004).
  - Hanyu Yang, 2026 certificate (Zenodo doi:10.5281/zenodo.22106775): 0.280169499016595460711186 ≤ β ≤ 0.28016949904799999998, i.e. ten certified digits.
  - Colbrook–Drysdale, arXiv:2610.31546 (Oct 2026), treat convex Bernstein limits, not a closed form.
- Most recent confirmation of openness: Lubinsky 2017, Problem 2.1. The 2026 certificate is purely numerical.
- Best known results now: the 50-digit numerical value (Varga–Carpenter) and a certified enclosure of β to 10 digits (Yang 2026).
- Searches done: the same as for P057-Q1.
- Attack assessment: precision=semi ("closed form" is undefined); tractability in a 2-day intense effort=low; key difficulty=there is no structural handle; suggested angle=high-precision computation followed by integer-relation (PSLQ) searches against candidate constants (unlikely to succeed).
- Our progress (verified, from `problems.yaml`): N156 — partial; see [sheet](problems/N156-closed-form-of-the-bernstein-constant-p/problem.pdf), `targets/bernstein-constant-exponent/AUDIT.md`.

### P058-Q1: Dimension of convolutions of arbitrary self-similar measures (correlation dimension)
- Statement: For self-similar measures μ, μ′ on ℝ (unequal contraction ratios and overlaps allowed, arbitrary weights) whose ratios are not commensurable (log|λ_i|/log|λ′_j| ∉ ℚ for some i, j), is D(μ ∗ (μ′∘S_λ^{−1})) = min(D(μ) + D(μ′), 1) for every λ ≠ 0, with D the correlation dimension, and likewise for Hausdorff dimension?
- Status: PARTIALLY SOLVED. The Hausdorff-dimension version is solved in full generality. The correlation (L^q) version is known only for homogeneous measures.
- Evidence:
  - Hausdorff dimension:
    - M. Hochman, P. Shmerkin, "Local entropy averages and projections of fractal measures", Ann. of Math. 175 (2012), arXiv:0910.1956, Theorem 1.4. Covers Gibbs measures on regular IFSs (C^{1+ε}, strong separation) under a minimality (irrationality) assumption, for every projection with nonzero coefficients.
    - B. Bárány, A. Käenmäki, A. Pyörälä, M. Wu, "Scaling limits of self-conformal measures", arXiv:2308.11399, Theorem 1.5. For independent conformal IFSs on ℝ (e.g. log λ(f_i)/log λ(g_j) ∉ ℚ) and quasi-Bernoulli measures, dim(μ ∗ ν) = min{1, dim μ + dim ν}, with no separation condition.
    - An unrefereed AI-generated preprint (24 Sep 2026, with a Lean formalization) claims dim_H μ = min{1, h_RW/χ} for every self-similar measure on ℝ. This concerns single measures, not convolutions, so it is only tangential here.
  - L^q dimensions:
    - P. Shmerkin, "On Furstenberg's intersection conjecture, self-similar measures, and the L^q norms of convolutions", Ann. of Math. 189 (2019), arXiv:1609.07802, Theorem 7.2. D(η_1 ∗ η_2, q) = min(D(η_1,q) + D(η_2,q), 1) for all q ∈ (1,∞), for homogeneous self-similar η_j with log λ_2/log λ_1 ∉ ℚ, under an exponential-separation hypothesis.
    - D. Galicer, S. Saglietti, P. Shmerkin, A. Yavicoli, "L^q dimensions and projections of random measures", Nonlinearity 29 (2016), arXiv:1504.04893. Extends NPS to some random/1-variable convolutions.
- Most recent confirmation of openness: Galicer–Saglietti–Shmerkin–Yavicoli (2016): "Recently many related results have been obtained for Hausdorff dimension, but much less is known for L^q dimensions." No later paper gives the non-homogeneous correlation-dimension statement. Among the 31 citing works scanned, Algom–Rodriguez Hertz–Wang (arXiv:2609.36035, Sep 2026) still quote NPS as the L² result for μ_a ∗ μ_b.
- Best known results now:
  - Hausdorff version: done for all λ ≠ 0, overlaps allowed (BKPW).
  - L^q version: homogeneous measures with exponential separation (Shmerkin 2019), and the Cantor case μ_a ∗ μ_b (NPS).
  - Open: correlation/L^q dimension for non-homogeneous measures.
- Searches done (2026-12-06):
  - OpenAlex DOI 10.1007/s11856-011-0164-8: W2140035157 (34 citations); 31 citing works scanned.
  - arXiv `(abs:"L^q dimension"|"Lq dimension"|"correlation dimension"|"L^q spectrum") AND convolution AND self-similar`: 7 (no non-homogeneous result).
  - arXiv abstract pages of 2308.11399 and 1504.04893; text of 2308.11399 grepped.
  - Keyword scan of the AI-preprint repository index (one family on the entropy-rate dimension formula).
- Attack assessment: precision=semi (the paper leaves the non-resonance hypothesis implicit); tractability in a 2-day intense effort=low; key difficulty=Shmerkin's L^q inverse theorem iterates convolutions of a single-ratio (homogeneous) structure;
  suggested angle=run Shmerkin's L^q-flattening along a common scale sequence for non-homogeneous IFSs (random-walk scenery), starting with q = 2.
- 2026-12-21: **answered by this project for the correlation dimension: NO** (sheet N188, `targets/correlation-dimension-nonhomogeneous/AUDIT.md`; hostile audit and blind reconstruction VALID). The identity can fail under the condition of the statement (log|λ_i|/log|λ′_j| ∉ ℚ for some i, j), and also if log|λ_i|/log|λ′_j| ∉ ℚ for all i, j; in both cases already for λ = 1 and normalized Hausdorff measures on strongly separated self-similar sets. For every q > 1 the L^q identity fails for suitable weights. All examples contain an exact relation ∏λ_i^{n_i} = ∏(λ′_j)^{m_j}; for systems without such a relation the question stays open. The literature status stays PARTIALLY SOLVED. Missing above: P. Shmerkin, S. Usuki, "Markov-driven self-similar measures and non-homogeneous slicing", arXiv:2611.00962v1 (31 Oct 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1.1: the L^q identity for all q > 1, all λ ≠ 0 and arbitrary weights, for non-homogeneous systems with the open set condition and a Diophantine condition that excludes all exact relations. So the lines "Status" and "Best known results now" above are superseded for the L^q version. No source states that the identity fails (full texts of 399 arXiv works that cite the source or related papers).
- 2026-12-22 (03:10 PT): credit on sheet N188; status unchanged. X. Jin, T. Sahlsten, arXiv:2611.12607 (9 November 2026, unrefereed), Corollary 1.8: μ∗μ′ is absolutely continuous if the logarithms of the ratios satisfy a joint Diophantine condition with exponent τ and D(μ)+D(μ′) > 1+2τ. The condition does not exclude exact relations and gives nothing on the correlation dimension; the sheet has an example with absolute continuity (if the corollary is correct) and upper correlation dimension < 0.99.
- Our progress (verified, from `problems.yaml`): N188 — answered (disproved); see [sheet](problems/N188-dimension-of-convolutions-of-arbitrary-self-simi/problem.pdf), `targets/correlation-dimension-nonhomogeneous/AUDIT.md`.

### P058-Q2: Is μ_a ∗ μ_b absolutely continuous when d_a + d_b > 1 and log b/log a ∉ ℚ?
- Statement: For 0 < a, b < 1/2 with log 2/log(1/a) + log 2/log(1/b) > 1 and log b/log a ∉ ℚ, is the convolution μ_a ∗ μ_b (λ = 1) of the Cantor–Lebesgue measures absolutely continuous?
- Status: PARTIALLY SOLVED (re-check of 2026-12-20; was STILL OPEN).
- Re-check of 2026-12-20: P. Shmerkin, "On the exceptional set for absolute continuity of Bernoulli convolutions", Geom. Funct. Anal. 24 (2014), 946–958, DOI 10.1007/s00039-014-0285-4, arXiv:1303.3992, Theorem 1.3: there is E ⊂ (0,1) with dim_H E = 0 such that for homogeneous self-similar systems with SSC, ratios λ1 ∉ E and λ2 with log λ2/log λ1 ∉ Q and similarity dimensions summing to more than 1, μ1 ∗ (S_r μ2) is absolutely continuous (L² fractional derivatives) for every r ≠ 0; "in particular, A(F1) + rA(F2) has positive Lebesgue measure". E is not explicit and contains all Pisot and Salem reciprocals. For C_a, C_b this answers the question whenever a ∉ E or b ∉ E; open for pairs in E × E (all Pisot pairs, e.g. a = 1/4, b = 1/3) and for every explicit pair. Missed on 2026-12-06; found by re-check batch H1 (`catalog/recheck/H1.md`); theorem checked by the coordinator in the arXiv PDF.
- Evidence:
  - NPS itself: for a = 1/4, b = 1/3 (which satisfy the hypotheses), μ_{1/4} ∗ (S_t)_#μ_{1/3} is singular for a dense G_δ set of t. So no version for all λ holds, and the question at λ = 1 remains.
  - A. Algom, F. Rodriguez Hertz, Z. Wang, "Absolutely continuous convolutions and projections of fractal measures", arXiv:2609.36035 (28 Sep 2026). Absolute continuity holds when the dimensions sum to more than 1, provided one measure is self-conformal and not C²-conjugate to linear. This excludes linear Cantor measures.
  - Shmerkin–Solomyak (Trans. Amer. Math. Soc. 2016): absolute continuity only outside an exceptional set of parameters.
- Most recent confirmation of openness: Algom–Rodriguez Hertz–Wang (Sep 2026), on the NPS example: "This shows that arithmetic non-resonance alone cannot force absolute continuity, and highlights the essential role of the nonlinearity hypothesis in Theorem 1.1." No paper proves absolute continuity for a fixed linear pair at λ = 1.
- Best known results now: correlation dimension min(1, d_a + d_b) for every λ ≠ 0 (NPS); absolute continuity outside an exceptional parameter set (Shmerkin–Solomyak), and for every λ ≠ 0 when one factor is nonlinear (Algom–Rodriguez Hertz–Wang 2026).
- Searches done (2026-12-06):
  - OpenAlex citing works of NPS: 31 scanned.
  - arXiv `"absolutely continuous" AND convolution AND Cantor AND measures`: 1; `Cantor AND sum AND "positive Lebesgue measure"`: 3.
  - WebSearch "sum of two central Cantor sets C_a + C_b positive Lebesgue measure … open question Peres Shmerkin": 5.
  - Text of 2609.36035 grepped.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=almost-every-parameter methods cannot certify λ = 1, and the 2026 method needs nonlinearity;
  suggested angle=study the explicit pair a = 1/4, b = 1/3 at λ = 1: decide whether λ = 1 lies in the NPS singular G_δ via Fourier/L² estimates along frequencies 3^k and 4^k.
- 2026-12-22 (00:10 PT): **partial result of this project** (sheet N189; hostile audit and blind reconstruction VALID, `targets/cantor-convolution-explicit-pair/AUDIT.md`): an algorithm computes a number a* ∈ (0.4608, 0.4832) outside Shmerkin's exceptional set E, so μ_{a*} ∗ (μ_b ∘ S_λ^{−1}) has an L² density for every λ ≠ 0, for example with b = 1/3 or 1/4. The source asks about all pairs, not for an explicit pair, so this is partial. Literature status unchanged: PARTIALLY SOLVED. Open: all pairs in E × E (all Pisot pairs, e.g. (1/4, 1/3)) and any pair in closed form. Added to the literature: P. Shmerkin, Ann. of Math. 189 (2019), Section 9: "we do not know how to find even one explicit parameter that is not exceptional".
- 2026-12-22 (01:11 PT): **second partial result of this project** (sheet N189, Theorem B; hostile audit and blind reconstruction VALID, `targets/cantor-convolution-integers/AUDIT.md`): for the pairs (1/3, 1/4), (1/3, 1/5), (1/3, 1/6) an algorithm computes in every rational interval a number λ* for which μ_a ∗ (μ_b ∘ S_{λ*}^{−1}) has an L² density. It was known that all λ outside a set of Hausdorff dimension 0 have this property (Shmerkin–Solomyak, Trans. AMS 368 (2016), Theorem D), and that the measure is singular for a dense set of λ (source, Theorem 4.1). λ = 1 stays open for these pairs. The sheet also states what is missing at λ = 1: Shmerkin's method would need exponential decay of the Fourier transform of μ_{1/q} along the numbers p^n/(1 − 1/p), which we do not know. Literature status unchanged: PARTIALLY SOLVED.
- 2026-12-22 (03:10 PT): credits on sheet N189; status unchanged. (1) T. A. Salem, DOI 10.5281/zenodo.24685731 (30 November 2026, unrefereed), Theorem 1: for Pisot 1/a, 1/b with irrational log b/log a and algebraic λ ≠ 0 the Fourier transform is O(exp(−c log log|ξ|/log log log|ξ|)); read once, no error; no absolute continuity. (2) Y. Yu, DOI 10.5281/zenodo.24704535 (1 December 2026, unrefereed), Theorem 1: a quantitative form of correlation dimension 1 for sums of integers with restricted digits in two independent integer bases; read once, no error.
- 2026-12-22 (05:15 PT): addition on sheet N189; status unchanged. Zero–one law (Proposition D on sheet N190; hostile audit and blind reconstruction VALID, `targets/cantor-sums-pisot-2/AUDIT.md`): if log b/log a ∉ ℚ, then μ_a ∗ (μ_b ∘ S_λ^{−1}) is absolutely continuous for every λ ≠ 0, or singular for a dense G_δ set of λ. So absolute continuity for all λ in one interval would give it for λ = 1. No pair is decided by this.
- Our progress (verified, from `problems.yaml`): N189 — partial; see [sheet](problems/N189-is-a-b-absolutely-continuous-when-d-a-d-b-1-and/problem.pdf), `targets/cantor-convolution-explicit-pair/AUDIT.md`.

### P058-Q3: Lebesgue measure of C_a + λC_b (Peres–Shmerkin question) and the Pisot case
- Statement: (a) For 0 < a, b < 1/2 with d_a + d_b > 1 and log b/log a ∉ ℚ, is Leb(C_a + C_b) > 0? (b) If moreover 1/a and 1/b are Pisot (e.g. a = 1/4, b = 1/3), is there λ ≠ 0 with Leb(C_a + λC_b) = 0?
- Status: PARTIALLY SOLVED (re-check of 2026-12-20; was STILL OPEN): part (a) holds whenever a ∉ E or b ∉ E; part (b) untouched.
- Re-check of 2026-12-20: P. Shmerkin, "On the exceptional set for absolute continuity of Bernoulli convolutions", Geom. Funct. Anal. 24 (2014), 946–958, DOI 10.1007/s00039-014-0285-4, arXiv:1303.3992, Theorem 1.3: there is E ⊂ (0,1) with dim_H E = 0 such that for homogeneous self-similar systems with SSC, ratios λ1 ∉ E and λ2 with log λ2/log λ1 ∉ Q and similarity dimensions summing to more than 1, μ1 ∗ (S_r μ2) is absolutely continuous (L² fractional derivatives) for every r ≠ 0; "in particular, A(F1) + rA(F2) has positive Lebesgue measure". E is not explicit and contains all Pisot and Salem reciprocals. Part (a) is answered outside E × E; open for pairs in E × E and every explicit pair beyond the thickness range; part (b) (Pisot pairs, which lie in E × E) unchanged. Missed on 2026-12-06; found by re-check batch H1 (`catalog/recheck/H1.md`); theorem checked by the coordinator in the arXiv PDF.
- Addition of 2026-12-21: part (b) for multiplicatively independent integers 1/a, 1/b ≥ 3 (so for a = 1/4, b = 1/3): J. Branch, "Zero-length projections of independent Cantor sets", preprint, version 1.0.1, 1 Dec 2026 (unrefereed; seen only through the next item), and Anonymous, "Zero-length projections of multiplicatively invariant sets", preprint 2612.02339 (https://aixiv.online/pdf/2612.02339), 7 Dec 2026, Theorems 1.1 and 3.2 (unrefereed; AI assistance disclosed, so not counted as established literature; the proof is short and was checked here). Measure zero holds for a dense G_δ set of λ. Pairs of Pisot numbers that are not both integers are not treated there.
- Evidence:
  - Y. Takahashi, "Sums of two homogeneous Cantor sets", Trans. Amer. Math. Soc. (2019), arXiv:1710.10066: arbitrarily small perturbations inside the class of homogeneous Cantor sets create an interval in the sum. The "mysterious region" between dimension > 1 and the thickness condition remains.
  - Newhouse thickness gives an interval when ab/((1−2a)(1−2b)) ≥ 1.
  - Peres–Shmerkin (2009): dim_H(C_a + λC_b) = min(1, d_a + d_b) for all λ ≠ 0.
  - Algom–Rodriguez Hertz–Wang (arXiv:2609.36035) get positive measure of supp μ + t supp ν for every t ≠ 0, but only when one factor comes from a C² IFS that is not C²-conjugate to linear.
- Most recent confirmation of openness: Takahashi (TAMS 2019): "The problem is still open for affine Cantor sets. Even for the case of middle-α Cantor sets this question has not yet completely settled." No later work on affine pairs was found. The 2026 results need nonlinearity.
- Best known results now: interval under the thickness condition; positive measure after perturbation or for almost every parameter; nothing on part (b).
- Searches done (2026-12-06):
  - arXiv `(Cantor set(s)) AND (arithmetic sum|sumset|sum of two) AND "Lebesgue measure"`: 3; `Cantor AND sum AND "positive Lebesgue measure"`: 3.
  - WebSearch (as in P058-Q2): 5.
  - OpenAlex citing works of NPS: 31.
  - Text of 1710.10066 grepped.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=no method handles a fixed linear pair in the region between dim > 1 and thickness ≥ 1;
  suggested angle=for (b), compute covering numbers of C_{1/4} + λC_{1/3} at scales 12^{−k} for λ near the NPS singular set, looking for digit-collision structure.
- 2026-12-22 (00:40 PT): sheet N190 revised (`targets/cantor-sums-2/AUDIT.md`). Literature status unchanged: PARTIALLY SOLVED. Own results: part (b) partial (null sums for a dense G_δ set of λ for infinitely many pairs of Pisot numbers that are not both integers, `targets/cantor-sums-pisot/AUDIT.md`); part (a) only an explicit example, known in kind from Pourbarat (Commun. Contemp. Math. 17 (2015)): a = 0.2826, b = 0.3755, all C_a + λC_b contain intervals. Added to the literature: Mendes–Oliveira, Nonlinearity 7 (1994), Theorem D; Pourbarat, Discrete Contin. Dyn. Syst. 38 (2018), Theorem 2, and Ergodic Theory Dynam. Systems 43 (2023), Example 2. Open: (a) for a, b ∈ E with (1/a − 2)(1/b − 2) > 1, for example (1/4, 1/3); (b) for the Pisot pairs covered by neither criterion on the sheet, for example (1 + √2, q), q = 5, 6, 7.
- 2026-12-22 (01:11 PT): sheet N190, two additions (`targets/cantor-convolution-integers/AUDIT.md`); literature status and own status unchanged. (1) Known identity: Leb(C_3 + (4^m/3^k)C_4) = 3^{−k}·#(A_k + B_m)·Leb(C_3 + C_4) (web article "A moving target for Erdős problem 125", 23 September 2026, unrefereed, Theorem 3.7(ii); proof checked). So C_{1/3} + λC_{1/4} has positive measure for all λ = (2/3)·4^m/3^k or for none; it is open which (a case of a question of Hochman, see Glasscock–Moreira–Richter, J. London Math. Soc. 109 (2024), Section 5.1). (2) For (1/3, 1/4), (1/3, 1/5), (1/3, 1/6) an algorithm computes in every rational interval a λ* with Leb(C_a + λ*C_b) > 0 (sheet N189, Theorem B). Part (a), that is λ = 1, stays open for these pairs.
- 2026-12-22 (03:10 PT): credit on sheet N190; status unchanged. Y. Yu, DOI 10.5281/zenodo.24704535 and 10.5281/zenodo.24701353 (1 December 2026, unrefereed): for the sets A, B of sums of distinct powers of 3 and of 4, #((A+B)∩[0,N)) ≥ N·exp(−C log N/log log N). Positive upper density, and so Leb(C_{1/3}+C_{1/4}) > 0 in this way, stays open.
- 2026-12-22 (05:15 PT): sheet N190, Proposition D (`targets/cantor-sums-pisot-2/AUDIT.md`; hostile audit and blind reconstruction VALID); literature status and own status unchanged. Zero–one law: if log b/log a ∉ ℚ, then the set of λ ≠ 0 with Leb(C_a + λC_b) = 0 is empty or a dense G_δ, and it is nonempty if and only if the infimum of the measure over 1 ≤ λ ≤ 1/b is 0; the same alternative holds for "contains no interval" and for singular natural measures. For pairs with a null λ, for example all independent integers 1/a, 1/b ≥ 3, stable intersections and recurrent compact sets are impossible. The law combines known arguments (Pourbarat, arXiv:1306.5880v12, proof of Theorem 1; Peres–Schlag–Solomyak 2000, Proposition 8.1; Simon–Vágó, Proc. Amer. Math. Soc. 147 (2019), arXiv:1702.06785, Remark 2); the statement was not found. No pair is decided by it. Open as before: (1 + √2, q), q = 5, 6, 7, and part (a).
- Our progress (verified, from `problems.yaml`): N190 — partial; see [sheet](problems/N190-lebesgue-measure-of-c-a-c-b-peres-shmerkin-quest/problem.pdf), `targets/cantor-sums-pisot/AUDIT.md`.

### P058-Q4: Packing measure of C_a + C_b in the subcritical case
- Statement: For 0 < a, b < 1/2 with s = d_a + d_b ≤ 1 and log b/log a ∉ ℚ, is the s-dimensional packing measure P^s(C_a + C_b) positive?
- Status: STILL OPEN.
- Evidence: no paper studies packing measure of such sums. Known context: H^s(C_a + C_b) = 0 (Eroğlu 2007) and dim = s (Peres–Shmerkin). Farkas (arXiv:1307.2841) treats Hausdorff measure of projections only. The 5 OpenAlex citing works of Orponen's packing-dimension-of-projections paper are irrelevant.
- Most recent confirmation of openness: none; the question has not been restated since NPS.
- Best known results now: P^s(C_a + C_b) < ∞ (easy); H^s(C_a + C_b) = 0.
- Searches done (2026-12-06):
  - arXiv `abs:"packing measure" AND (projection|projections|sum|self-similar)`: 12.
  - OpenAlex citing works of W1973133872 (Orponen 2013): 5.
  - OpenAlex full text `"packing measure" "Cantor sets" "Nazarov"`: 10 (none relevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium-low; key difficulty=P^s > 0 needs finite lower s-density of μ_a ∗ μ_b almost everywhere, i.e. bounded overlap multiplicity at a positive proportion of scales;
  suggested angle=use the irrational rotation of the scale ratio (log b/log a ∉ ℚ) to show that, at a positive density of scales, the overlap count of the two-scale construction is bounded at typical points; this gives liminf_r (μ_a ∗ μ_b)(B(x,r))/r^s < ∞.
- 2026-12-22 (01:47 PT): sheet N191 revised (`targets/packing-cantor-sums-2/AUDIT.md`); literature status unchanged: STILL OPEN. Own results (partial): P^s(C_a + C_b) > 0 for comeager many b for every a, also for very Liouville ratios; for almost every λ the packing measure of C_a + λC_b is F*λ^(d_b); by the density theorem for packing measures (Taylor–Tricot 1985, Saint Raymond–Tricot 1988) P^s(C_a + C_b) = 0 if and only if the lower s-density of μ_a ∗ μ_b is infinite almost everywhere. Added to the literature: Feng, Hua and Wen (Bull. London Math. Soc. 31 (1999)): packing measure and premeasure agree on C_a + C_b. Open: any explicit irrational pair.
- 2026-12-22 (03:10 PT): two remarks on sheet N191, both confirmed by a second reader (`catalog/recheck/second_readings_small_A.md`, Section 2); status unchanged. For an irrational ratio: the set of λ > 0 with P^s(C_a+λC_b) = 0 is meager, and H^{d_a+d_b}(C_a+λC_b) = 0 for every λ > 0 (a corollary of Eroğlu's Theorem 2.1).
- Our progress (verified, from `problems.yaml`): N191 — partial; see [sheet](problems/N191-packing-measure-of-c-a-c-b-in-the-subcritical-ca/problem.pdf), `targets/packing-cantor-sums-2/AUDIT.md`.

### P058-Q5: Furstenberg's projection question for the one-dimensional Sierpiński gasket
- Statement: For S = {Σ_i 3^{−i}ω_i : ω_i ∈ {(0,0), (1,0), (0,1)}} ⊂ ℝ², is dim_H π_θ(S) = 1 for every orthogonal projection onto a line of irrational slope?
- Status: SOLVED (affirmative).
- Evidence: M. Hochman, "On self-similar sets with overlaps and inverse theorems for entropy", Ann. of Math. 180 (2014), 773–822, arXiv:1212.1873, Theorem 1.6. The projections are F_t = {Σ_k i_k 3^{−k} : i_k ∈ {0, 1, t}}, and dim F_t = 1 for every t ∉ ℚ. Hochman credits the derivation to Shmerkin and Solomyak. I checked the theorem in the arXiv text.
- Most recent confirmation of openness: not applicable.
- Best known results now: complete answer for irrational slopes. Kenyon earlier showed that F_t has zero Lebesgue measure for irrational t.
- Searches done (2026-12-06): OpenAlex citing works of NPS (31); text of 1212.1873 grepped for Theorem 1.6.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable; key difficulty=none;
  suggested angle=none.

### P060-Q1 / P088-Q1: Is the Lipschitz double operator integral bounded from $\mathbf S_1$ to $\mathbf S_{1,\infty}$? (the Nazarov–Peller conjecture)
- Statement: For Lipschitz $f$ on $\mathbb R$ and Borel spectral measures $E_1,E_2$, is $\|\iint\frac{f(x)-f(y)}{x-y}dE_1(x)\,T\,dE_2(y)\|_{\mathbf S_{1,\infty}}\le C\|f\|_{\rm Lip}\|T\|_{\mathbf S_1}$? In particular, does $A-B\in\mathbf S_1$ imply $f(A)-f(B)\in\mathbf S_{1,\infty}$?
- Status: SOLVED (positive)
- Evidence:
  - M. Caspers, D. Potapov, F. Sukochev, D. Zanin, "Weak type commutator and Lipschitz estimates: resolution of the Nazarov–Peller conjecture", Amer. J. Math. 141 (2019) 593–610, DOI 10.1353/ajm.2019.0019, arXiv:1506.00778.
    - They prove $\|f(A)-f(B)\|_{1,\infty}\le c\|f'\|_\infty\|A-B\|_1$.
    - Thm 1.2: $\|T^{A,A}_{f^{[1]}}(V)\|_{1,\infty}\le c\|f'\|_\infty\|V\|_1$.
    - The two-measure version follows by the standard $2\times2$ block trick: take $A=\mathrm{diag}(A_1,A_2)$ and $V=\begin{pmatrix}0&T\\0&0\end{pmatrix}$.
  - Extension to commuting tuples: Caspers–Sukochev–Zanin, Ann. Inst. Fourier 68 (2018), DOI 10.5802/aif.3195.
  - Nazarov–Peller 2009 had only the rank-one case.
- Most recent confirmation of openness: not applicable.
- Best known results now: weak-type $(1,1)$ with an absolute constant, as above. The $\mathbf S_p$ consequence for $1<p<\infty$ was already known (Potapov–Sukochev, Acta Math. 2011).
- Searches done (2026-12-06):
  - OpenAlex citing works: P060 (19), P088 (20).
  - OpenAlex fulltext "Nazarov-Peller conjecture": 31.
  - arXiv `all:"Nazarov-Peller"`: 1 (CPSZ).
  - zbMATH "weak type Lipschitz estimate operator": 54 (untargeted).
  - MathOverflow "operator Lipschitz weak type": 3 (irrelevant).
  - WebSearch "Nazarov-Peller conjecture weak type S_{1,infinity} Lipschitz function f(A)-f(B) trace class resolved": 5 links (CPSZ; Caspers–Sukochev–Zanin).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none; suggested angle=none.

### P061-Q1: Factor-of-IID chromatic number of regular trees
- Statement: Determine χ_IID(T_d), the least k such that the d-regular tree (more generally a degree-d Cayley graph) has a factor-of-i.i.d. proper k-colouring, exactly or asymptotically as d → ∞.
- Status: SOLVED, asymptotically, since 2026-12-22; see the last line of this block. Exact values are open for d = 5, 8, 9 and all d ≥ 11. Earlier: PARTIALLY SOLVED (the asymptotics are known; exact values for small d are open).
- Evidence:
  - A. Bernshteyn, "Measurable versions of the Lovász Local Lemma and measurable graph colorings", Adv. Math. 353 (2019), arXiv:1604.07349. If a measure-preserving action factors onto the [0,1]-shift and its Schreier graph has degree d and girth ≥ 5, then χ_μ ≤ (1 + o(1)) d/ln d. The abstract calls the resulting bound for the free group "asymptotically tight up to a factor of at most 2 (which answers a question of Lyons and Nazarov)".
  - M. Rahman, B. Virág, "Local algorithms for independent sets are half-optimal", Ann. Probab. 45 (2017), arXiv:1402.0485: FIID independent sets in T_d have density ≤ (1 + o(1)) ln d/d. Hence χ_IID(T_d) ≥ (1 − o(1)) d/ln d.
  - Bernshteyn, "Borel fractional colorings of Schreier graphs", Ann. Henri Lebesgue (2022), DOI 10.5802/ahl.145, records that the measurable chromatic number of the free-group shift graph G_n (degree 2n) is (2 + o(1)) n/ln n. This closes the factor-2 gap of Kechris–Marks Problem 6.61.
  - C. Conley, A. Marks, R. Tucker-Drob, "Brooks's theorem for measurable colorings", Forum Math. Sigma 4 (2016): χ_μ ≤ d for d ≥ 3, so χ_IID(T_3) = 3.
  - R. Thornton, arXiv:2402.02575 (2024): FIID 4-colourings of T_4 that use the 4th colour with probability ≤ ε, and FIID 5-colourings of T_6.
- Most recent confirmation of openness: Thornton (2024), Problem 4.1: "Does F2 have a measurable 3-coloring?" The 2026 FIID-colouring papers (Hsu–Sium–Thornton arXiv:2609.33890; Weilacher arXiv:2601.19045) do not address it.
- Best known results now: χ_IID(T_d) = (1 + o(1)) d/ln d; χ_IID(T_3) = 3; χ_IID(T_4) ∈ {3, 4}; χ_IID(T_6) ≤ 5.
- Searches done (2026-12-06):
  - OpenAlex `cites:W2061102075` (Lyons–Nazarov, 84 citations): 78 listed, titles scanned.
  - arXiv `(abs:"factor of iid"|"factor of i.i.d."|"factors of iid"|"factor-of-iid"|FIID) AND (coloring|colouring|chromatic)`: 11.
  - WebSearch "factor of iid chromatic number regular tree d/log d Bernshteyn Rahman Virag asymptotically": 5.
  - Texts read: 1604.07349, 2402.02575, Pikhurko survey 2009.09113, Kechris–Marks survey (Oct 2020 version).
  - arXiv abstract pages: 2609.33890, 2601.19045.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=deciding χ_IID(T_4) needs either a new FIID 3-colouring or an obstruction beyond independence-ratio and correlation bounds;
  suggested angle=look for an entropy/correlation inequality for FIID processes on T_4 (Backhausz–Szegedy–Virág type) that rules out proper 3-colourings.
- 2026-12-21: **partial result of this project** (sheet N193; hostile audit and blind reconstruction VALID, `targets/fiid-three-colouring/AUDIT.md`): χ_IID(T_4) = 3, χ_IID(T_6) = 4, χ_IID(T_5) ∈ {3, 4}. So F₂ has a measurable 3-colouring (Thornton, arXiv:2402.02575, Problem 4.1; also AIM problem list "Descriptive graph theory", Problem 1.1). Literature status unchanged: PARTIALLY SOLVED. Added from the second literature sweep: lower bound k(1 − 1/k)^{d/2} ≥ 1 for FIID proper k-colourings (Molloy–Reed for random regular graphs, in Shi–Wormald, Combin. Probab. Comput. 16 (2007) 459–494, Theorem 1.3; for three colours and d = 6 in Aronesty, arXiv:2612.08173, 4 Dec 2026). Also for all degrees: χ_IID(T_d) ≤ k if k ≥ 3 and d ≤ 1 + k ln k; χ_IID(T_d) ∈ {4, 5} for 7 ≤ d ≤ 9 and ∈ {5, 6} for 10 ≤ d ≤ 13 (second check: `audit_extension_B.md` in the same folder). Open: the value for d = 5, which of the two values is right for 7 ≤ d ≤ 13, and the values for d ≥ 14.
- 2026-12-22: **two more exact values by this project** (sheet N193; hostile audit and blind reconstruction VALID, `targets/fiid-colouring-2/AUDIT.md`; computer-assisted): χ_IID(T_7) = 4 and χ_IID(T_10) = 5, also for every group that acts simply transitively on the vertices. So the Bernoulli shifts of F₅ have measurable chromatic number 5 (Kechris–Marks, Problem 6.61, for n = 5). Also χ_IID(T_d) ≤ 7 for d ≤ 16 and ≤ 8 for d ≤ 20 (certificates with two readers). Literature status unchanged: PARTIALLY SOLVED; no source for these values was found (22 December 2026). For random regular graphs: chromatic number 5 for d = 10 (Kemkes–Pérez-Giménez–Wormald, Adv. Math. 223 (2010), Theorem 1); for d = 7 it is 4 or 5, and 4 if 7 is below the threshold d_RSB(4) of Chen–Wang–Zhang, arXiv:2610.40510, Theorem 4.3, which is not computed there. Open: the value for d = 5 (3 or 4), d = 8, 9 (4 or 5), d = 11, 12, 13 (5 or 6), and d ≥ 14.
- 2026-12-22, 07:28 PT: PARTIALLY SOLVED → **SOLVED, asymptotically** (refereed papers). χ_IID(T_d) = (1 + o(1)) d/ln d as d → ∞. For factors that are equivariant under all automorphisms of T_d: upper bound A. Bernshteyn, "Distributed algorithms, the Lovász Local Lemma, and descriptive combinatorics", Invent. Math. 233 (2023), no. 2, 495–542, DOI 10.1007/s00222-023-01188-3, Theorem 3.9 (Borel graphs without cycles of length at most four, every Borel probability measure; apply it to the graph of the rooted copies of T_d with pairwise different labels); lower bound Rahman–Virág, Theorem 2.1. For the free groups F_n, d = 2n: upper bound Bernshteyn 2019, Theorem 1.1; lower bound Bernshteyn 2022, Section 3, deduced from Rahman–Virág. Correction to the evidence above: Theorem 1.1 of 2019 concerns factors with respect to a group that acts simply transitively on the vertices, Theorem 2.1 of Rahman–Virág concerns factors with respect to all automorphisms; the two theorems alone do not suffice for either number. Decided after the votes of three independent readers (`catalog/recheck/panel_1.md`, `panel_2.md`, `panel_3.md`): the source asks for the number and gives bounds for large d only, and the abstract of Bernshteyn 2019 says that its bound answers the question of Lyons and Nazarov. The word "asymptotically" belongs to the status. Exact values are known only for d = 3 (Conley–Marks–Tucker-Drob) and d = 4, 6, 7, 10 (this project; an extension, verified). Open: the exact value for d = 5, 8, 9 and all d ≥ 11.

### P061-Q2: Invariant random χ-colourings of Cayley graphs (Lyons–Schramm)
- Statement: If G is a Cayley graph of a finitely generated group Γ with chromatic number χ < ∞, is there a Γ-invariant probability measure on the proper χ-colourings of G?
- Status: SOLVED (preprint), since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (claimed solved, with a negative answer, by an unrefereed AI-assisted preprint of Oct 2026). I checked the whole argument, which is short and elementary, and found no gap.
- Evidence:
  - A. Ferudun, "A Cayley graph with chromatic number three and no invariant random three-coloring", preprint (12 Oct 2026), DOI 10.5281/zenodo.23309993. The example:
    - Γ = (C_5 ∗ (C_2 × C_2)) × C_2 = (⟨a⟩ ∗ ⟨b, c⟩) × ⟨t⟩ and S = {a^{±1}, a^{±1}t, bt, ct, bct}.
    - The 7-regular Cayley graph X has χ(X) = 3 but no Γ-invariant random proper 3-colouring, and the invariant chromatic number is 4.
  - The proof:
    - Cosets of ⟨a, t⟩ induce C_5 blown up by independent pairs {g, gt}. In any proper 3-colouring at least 4 of these 5 pairs are monochromatic.
    - Cosets of ⟨b, c, t⟩ induce K_{4,4} minus a perfect matching. There at most 1 of the 4 pairs is monochromatic.
    - Invariance makes q = P(f(g) = f(gt)) independent of g, which forces both 5q ≥ 4 and 4q ≤ 1.
  - A proper 3-colouring exists by greedy extension along the tree of cosets (I re-derived it), and a finite quotient gives an invariant 4-colouring.
  - An online AI-assisted verification report on this preprint also exists. There is no refereed confirmation.
- Most recent confirmation of openness (before the claim): Kechris–Marks survey (2020 version), Problem 6.66; M. Abért's problem list, Question 31.
- Best known results now: claimed answer no in general (the example above). Yes for amenable groups, by the standard invariant-mean argument.
- Searches done (2026-12-06):
  - arXiv `(abs:"invariant random" …) AND coloring AND (Cayley|"chromatic number")`: 0; `abs:"Lyons and Schramm" AND coloring`: 0; `invariant AND coloring AND Cayley AND chromatic`: 0.
  - OpenAlex full text `"invariant random" "coloring" "Lyons and Schramm"`: 10, including the preprint (W7221504456).
  - WebSearch "Cayley graph chromatic number invariant random coloring Lyons Schramm question counterexample": 5.
  - Index of AI-assisted papers: one matching verification report.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (claimed solved; not a target under the status policy); key difficulty=refereeing only;
  suggested angle=none. An independent human write-up of the one-page argument would settle the status. Natural follow-ups are torsion-free or one-ended counterexamples.
- 2026-12-22 (02:12 PT): **SOLVED (preprint).** A. Ferudun, "A Cayley graph with chromatic number three and no invariant random three-coloring", version 1.0 (12 October 2026; the only version; unrefereed; automated assistance disclosed by the author), DOI 10.5281/zenodo.23309994, Theorem 1. The answer is no. Complete proof read line by line, independently, by two readers of this project, no gap (`targets/invariant-colouring-gap/audit_hostile_A.md`, Section 5; `catalog/recheck/deep_check_N194_B.md`). The example answers the printed question completely (all Cayley graphs, torsion not excluded, chromatic number of the graph, invariance under Γ). An answer on MathOverflow (question 483588, 19 November 2026) refers to it; no objection found. The stronger result of this project (21 December 2026; `targets/invariant-colouring-gap/AUDIT.md`: on F₂ the pairs (χ, χ_inv) are exactly (2,2) and all (k,K) with 3 ≤ k ≤ K) stays on the sheet N194.

### P061-Q3: Borel/measurable König theorem for 3-regular bipartite graphs
- Statement: Must every 3-regular bipartite Borel graph (vertex classes [0,1] and [2,3]) have a Borel perfect matching, or a perfect matching that is measurable modulo null sets for an invariant measure?
- Status: SOLVED (negative in both versions; the measurable version rests on an undisputed 2021 preprint).
- Evidence:
  - A. Marks, "A determinacy approach to Borel combinatorics", J. Amer. Math. Soc. 29 (2016), 579–600, arXiv:1304.3830: regular acyclic Borel bipartite graphs with no Borel perfect matching.
  - C. Conley, S. Jackson, A. Marks, B. Seward, R. Tucker-Drob, "Hyperfiniteness and Borel combinatorics", arXiv:1611.02204: "for every d > 1 there is a d-regular acyclic hyperfinite Borel bipartite graph with no Borel perfect matching".
  - G. Kun, "The measurable Hall theorem fails for treeings", arXiv:2106.02013 (2021): "for every d ≥ 3, a d-regular acyclic measurably bipartite graphing that admits no measurable perfect matching, resolving a problem of Kechris and Marks". This is an arXiv preprint (18 citations in OpenAlex) that the literature treats as settling the measurable version. The Borel version rests on refereed work.
  - Two independent complete readings of Kun's proof (2026-12-22, `catalog/recheck/deep_check_N195_A.md`, `catalog/recheck/deep_check_N195_B.md`; version 3 of 10 October 2024): Theorem 1.2 is correct after one repair. Lemma 3.1(6) (limits of proper sequences of d-regular graphs are d-regular), Lemma 3.1(8) and the last sentence of Lemma 3.3 are false as stated; for the sequence of the paper the regularity follows from a Borel–Cantelli argument. The second report contains a shorter complete proof.
  - Positive side: M. Bowen, G. Kun, M. Sabok, "Perfect matchings in hyperfinite graphings", arXiv:2106.01988: every regular hyperfinite bipartite graphing that is one-ended, or has odd degree, admits a measurable perfect matching.
- Most recent confirmation of openness: not applicable.
- Best known results now:
  - Borel: no (Marks; hyperfinite examples by CJMST).
  - Measure-preserving graphings: no in general (Kun); yes for hyperfinite one-ended or odd-degree graphings (BKS).
- Searches done (2026-12-06):
  - arXiv `("perfect matching"|"perfect matchings") AND (measurable|Borel) AND (regular|Konig)`: 16.
  - zbMATH: Marks 2016 reviewed (Zbl 1403.03088); Kun and BKS appear only as preprints.
  - OpenAlex title search "measurable Hall's theorem fails for treeings": 4677 total (W3171729199 first, 18 citations).
  - arXiv abstract pages of 1304.3830, 1611.02204, 2106.01988.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable; key difficulty=none;
  suggested angle=none.

### P061-Q4: Is the Cayley graph of ℤ the only Cayley graph without an FIID perfect matching?
- Statement: Let G be a Cayley graph of an infinite finitely generated group Γ, other than the standard Cayley graph of ℤ. Is there always a Γ-factor of i.i.d. labels that is almost surely a perfect matching of G?
- Status: PARTIALLY SOLVED. Read literally the answer is no: there are other two-ended bipartite exceptions. The non-amenable and bipartite cases are settled; the amenable non-bipartite case is open.
- Evidence:
  - E. Csóka, G. Lippner, "Invariant random perfect matchings in Cayley graphs", Groups Geom. Dyn. 11 (2017), arXiv:1211.2374: every Cayley graph of a non-amenable group has an FIID perfect matching.
  - Bowen–Kun–Sabok, arXiv:2106.01988, Theorem 1.4: a bipartite Cayley graph has an FIID perfect matching iff Γ is not of the form ℤ ⋉ Δ with Δ finite normal of odd order. For example, bipartite Cayley graphs of ℤ × C_3 are further exceptions.
  - Timár: the standard Cayley graphs of ℤ^d, d ≥ 2, have FIID perfect matchings (attribution of the source; the arXiv preprint 0909.1090 states two-colour matching theorems, and complete proofs for the lattices are in Weilacher, BKS Thm 1.4 and Bencs–Hrušková–Tóth Cor. 5.1).
  - F. Weilacher, "Borel edge colorings for finite-dimensional groups", Israel J. Math. 263 (2024), 737–780, arXiv:2104.14646, Theorem 2 and Proposition 1: abelian groups are settled for every generating set. Free rank ≥ 2: the Borel edge-chromatic number is |S|, so every Cayley graph has a Borel (hence FIID) perfect matching (e.g. the triangular lattice as a Cayley graph of ℤ²). ℤ × Δ: Borel perfect matchings for |Δ| even; for |Δ| odd no Cayley graph has a Baire-measurable perfect matching, and the same parity argument with the mixing of the Bernoulli shift excludes FIID ones (e.g. Cay(ℤ, {±1, ±2})). (Added in the recheck of 2026-12-20; the earlier version of this entry wrongly listed the triangular lattice as open.)
- Most recent confirmation of openness:
  - BKS Question 1.5: "Does every one-ended Cayley graph admit a factor of iid perfect matching a.s.?"
  - Recheck of the 19 works citing BKS since 2025 (see `catalog/attributed/lyons-nazarov-factor-iid-perfect-matchings.md`), and of all 26 OpenAlex citers on 2026-12-20: none answers it. The nearest are Kun–Tóth arXiv:2512.17071, Bernshteyn–Bowen–Weilacher arXiv:2606.11558, Murray arXiv:2501.07352 (fractional perfect matchings) and Bowen–Girão–Jardón-Sánchez–Terlov arXiv:2509.15000 (one-ended FIID spanning trees).
- Best known results now: yes for non-amenable groups, for abelian groups (every generating set; exceptions exactly ℤ × Δ with |Δ| odd) and in the bipartite case (complete characterization); open for non-bipartite Cayley graphs of amenable non-abelian groups, in particular one-ended ones such as the kagome lattice Cay(⟨a,b | a³ = b³ = (ab)³ = 1⟩, {a^±1, b^±1}) (Bencs–Hrušková–Tóth, Discrete Math. 347 (2024), construct FIID Schreier decorations of it but no perfect matching).
- Searches done (2026-12-06):
  - OpenAlex citing works of Lyons–Nazarov: 78 listed.
  - OpenAlex citing works of BKS since 2025: 19 (from the attributed note, rechecked).
  - arXiv abstracts of 2210.14300 and 2509.15000.
- Attack assessment: precision=precise (as BKS Question 1.5); tractability in a 2-day intense effort=low-medium; key difficulty=no measurable augmenting-path technology for non-bipartite amenable graphings;
  suggested angle=round a Borel fractional perfect matching (Murray 2025) to an integral FIID one using one-ended FIID spanning trees (BGJT 2025). The kagome lattice (a Cayley graph of a virtually ℤ² wallpaper group) is a natural first case.
- 2026-12-21 (23:59 PT): **solved by this project** (verified; the literature status stays PARTIALLY SOLVED). Cay(Γ,S), Γ infinite and finitely generated, has an FIID perfect matching iff Γ is not ℤ ⋉ Δ with |Δ| odd, for every S; so BKS Question 1.5 has the answer yes. New: non-bipartite Cayley graphs of amenable non-abelian groups (sheet N196, `targets/fiid-matching-exponential/AUDIT.md`). Added to the literature: the question is Problem 14.5 in the version of October 2020 of the Kechris–Marks survey; G. Kun, arXiv:2106.02013v3, Question 5.1 (every free p.m.p. ergodic action, every generating set; the amenable case is settled too); A. Kastner, C. Lyons, arXiv:2310.20047v3 (Baire measurable matchings, non-amenable vertex-transitive graphs). In the journal version of Csóka–Lippner the dichotomy for edge cuts is Lemma 2.6 with Corollary 2.7.
- 2026-12-22 (02:41 PT): status unchanged. Added to the sheet N196: Kun's Question 5.1 (arXiv:2106.02013v3: which groups have measurable perfect matchings in the Schreier graphs of all free ergodic p.m.p. actions, for all generating sets?) has the answer no for the free groups F_d, 2 ≤ d < ∞, with the standard generators: Z. Nie, "Measurable perfect matchings in Schreier graphs of free groups", preprint, version 2.0 (13 December 2026; unrefereed; automated assistance disclosed by the author), Corollary 2.2. This also answers Question 5.1 of Kun–Tóth (arXiv:2512.17071), asked by R. Thornton. Proof (Section 2, pp. 3–7) read line by line by two readers, no gap (`catalog/recheck/sweep3_C.md`, Section 1.2; `catalog/recheck/second_reading_N196_Nie.md`). Open: the question for non-amenable groups in general. The FIID question of N196 is not touched.
- Our progress (verified, from `problems.yaml`): N196 — answered; see [sheet](problems/N196-is-the-cayley-graph-of-the-only-cayley-graph-wit/problem.pdf), `targets/fiid-matching-exponential/AUDIT.md`.

### P061-Q5: Limiting independence ratio of random regular graphs
- Statement: For fixed d ≥ 3, determine α_d* = lim α(G_{n,d})/n (in probability), where G_{n,d} is the uniform random d-regular graph on n vertices.
- Status: SOLVED (preprint), in the form of the Mézard–Parisi (full replica-symmetry-breaking) formula for every d ≥ 3, since 2026-12-22; see the last line of this block. Earlier: PARTIALLY SOLVED (2026-12-21: a refereed, less explicit variational formula for every d ≥ 3; explicit formula for d ≥ d_0); UNCLEAR (re-check of 2026-12-20, because of the claim below); before that PARTIALLY SOLVED (large d solved, small d open).
- Claimed solution: D. Goel, "Mézard–Parisi's (2001) Spin-Glass Formula Holds and Gives Exact Max-Cut on Random Regular Graphs", Hexagon preprint 2612.02323v1 (15 Dec 2026), https://hexagonmath.org/abs/2612.02323v1; Zenodo DOI 10.5281/zenodo.25230913 (v2, 17 Dec 2026). Thm 1.2(iii): for every fixed d ≥ 3, α*_d equals the variational infimum (1.16); "setting p = 2 determines the exact independence ratio α*(d) ... for every fixed d ≥ 3". Record: "A mix of human-written and AI-generated text"; provenance: "This work was done overwhelmingly by AI models, steered by the author". Unrefereed. Found by re-check batch H1; PDF and record checked by the coordinator.
- Evidence:
  - J. Ding, A. Sly, N. Sun, "Maximum independent sets on random regular graphs", Acta Math. 217 (2016), arXiv:1310.4787: for d ≥ d_0 the limit equals the explicit 1RSB formula.
  - V. Harangi, "Improved replica bounds for the independence ratio of random regular graphs", arXiv:2204.01353 (v4, Dec 2022): rigorous r-RSB upper bounds for 3 ≤ d ≤ 19.
    - For d = 3: α_3* ≤ 0.45078521 (5-RSB), against the 1RSB bound 0.45085966. He conjectures α_3* = 0.45078….
    - Lower bounds: 0.4361 rigorous (Csóka–Gerencsér–Harangi–Virág 2015) and 0.4453 non-rigorous (Csóka 2016).
- Most recent confirmation of openness: Gerencsér–Harangi, arXiv:2510.12600 (Oct 2025): "Determining the asymptotic independence ratio of random regular graphs is a key challenge".
- Best known results now: exact for d ≥ d_0 (non-explicit d_0); 0.4361 ≤ α_3* ≤ 0.45078521; full RSB is expected for d ≤ 19.
- Searches done (2026-12-06):
  - arXiv `("independence ratio"|"independence number"|"maximum independent set") AND ("random regular"|"random cubic"|"random d-regular")`, 2016–2026: 12.
  - Texts of 2204.01353 and 2510.12600 grepped.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=small d needs full replica symmetry breaking, beyond current rigorous methods;
  suggested angle=none for a short effort (at most, computer-assisted improvement of FIID lower bounds for d = 3).
- 2026-12-21: UNCLEAR → **PARTIALLY SOLVED (refereed).** A. Coja-Oghlan, W. Perkins, "Spin systems on Bethe lattices", Comm. Math. Phys. 372 (2019), no. 2, 441–523, DOI 10.1007/s00220-019-03544-y, Theorem 1.4 and Corollary 1.5: for every d ≥ 3, α_d* = lim_{λ→∞} λ(Φ_{d,λ+1} − Φ_{d,λ}), where Φ_{d,λ} (the free energy density of the hard-core model) is an exact minimum over laws of random functions on [0,1]² (cite the journal version; arXiv:1808.03440 has a wrong sign in the functional). Match and deduction checked independently twice by this project (`catalog/recheck/sweep2_G.md`, block N197; `catalog/recheck/second_check_N197.md`). No number for any d follows from the formula, and the question asks for the value. The unrefereed claim above concerns a finer statement (hierarchical form of the formula); it was not checked and does not change the status. Open: the value of α_d* for 3 ≤ d < d_0, in particular α_3* ∈ [0.4361, 0.45078521]; whether α_d* is the infimum of the r-step bounds; whether the one-step formula is exact for 20 ≤ d < d_0.
- 2026-12-22: PARTIALLY SOLVED → **SOLVED (preprint), in the form of the Mézard–Parisi (full replica-symmetry-breaking) formula, for every d ≥ 3**; the lines above are older. D. Goel, "Mézard–Parisi's (2001) spin-glass formula holds and gives exact Max-Cut on random regular graphs", preprint of 15 December 2026, version 2 of 17 December 2026, DOI 10.5281/zenodo.25361155 (unrefereed; automated assistance disclosed by the author), Theorem 1.2(iii): α_d* is the infimum over all r of the explicit r-step upper bounds of Lelarge–Oulamara (J. Stat. Phys. 173 (2018), Theorem 3). The answer is a variational formula, an infimum of explicit upper bounds: no closed form and no certified numerical value for small d. The proof consists of two unrefereed texts, the preprint and "The Mézard–Parisi formula for diluted spin glasses" (manuscript without named human authors, 23 September 2026, DOI 10.83295/2rm5-8whp; Poisson degrees). All parts of both texts on which the theorem rests were read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N197_A.md`, whose Part II is a complete proof for graphs in one piece; `catalog/recheck/deep_check_N197_B.md`). The status does not rest on a computation or on a formalization. Read strictly ("its value"), the question is open as a number for 3 ≤ d < d_0. Further questions: precise values (0.4361 ≤ α_3* ≤ 0.45078521; a lower bound 0.445464 is claimed by T. Correia, DOI 10.5281/zenodo.25269244, 16 December 2026, unrefereed, computer-assisted, not checked); whether finitely many steps suffice for 3 ≤ d ≤ 19; whether the one-step formula is exact for 20 ≤ d < d_0.
- 2026-12-22 (second entry): status unchanged. Better lower bounds for small d, now checked twice: α_3* ≥ 0.445464, α_4* ≥ 0.400880, α_5* ≥ 0.365276, α_6* ≥ 0.336039 (T. Correia, "Certified local algorithms for independent sets and Max-Cut in large-girth regular graphs", version 1.0, 16 December 2026, DOI 10.5281/zenodo.25269244, Theorem 1; unrefereed, computer-assisted, automated assistance disclosed by the author). Two readers read Section 3 of the text completely and repeated the exact computation, each with an own program; no gap, all digits of Table 2 agree (`catalog/recheck/sweep3_D.md`, Section 1.1; `catalog/recheck/second_reading_N197_Correia.md`). So 0.445464 ≤ α_3* ≤ 0.45078521. For d = 4 a numerical solution of differential equations without error bound (Csóka 2016) gives the larger value 0.404073. Correction to the lines above: the best earlier proved bound for d = 3 is 0.43757 (C. Hoppen, N. Wormald, Combinatorica 38 (2018), 619–664, arXiv:1308.0266, Theorem 9.2; an explicit integral, recomputed here), not 0.4361.

### P061-Q6: Szegedy's conjecture: independent-set densities in G_{n,d} = FIID densities on T_d
- Statement: For each d, does the set of densities of independent sets achievable a.a.s. in G_{n,d} equal the set of densities P(o ∈ I) of factor-of-i.i.d. independent sets I on T_d?
- Status: SOLVED (false for all large d).
- Evidence:
  - D. Gamarnik, M. Sudan, "Limits of local algorithms over sparse random graphs", Ann. Probab. 45 (2017), arXiv:1304.1831: for large d, FIID (local) independent sets reach at most (1/2 + 1/(2√2) + o(1)) α_d*.
  - Rahman–Virág, Ann. Probab. 45 (2017), arXiv:1402.0485: at most (1/2 + o(1)) α_d*, while G_{n,d} contains independent sets of density α_d* ≈ 2 ln d/d. So the two sets differ for all large d.
  - B. Gerencsér, V. Harangi, arXiv:2510.12600v4 (10 December 2026, preprint), Theorem 12.1: the two sets differ for every d ≥ 403. Whether they differ for every d ("most notably for d = 3") is open, as they say.
- Most recent confirmation of openness: not applicable. The residual small-d question (does FIID reach α_d* for d = 3?) is open; Harangi (2022): "For small d, however, the independence ratio produced by local algorithms may be the same as (or very close to) α_d*."
- Best known results now: refuted for large d; for d = 3, FIID ≥ 0.4361 against α_3* ≤ 0.45078521.
- Searches done (2026-12-06): as for P061-Q5.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (the small-d variant: low); key difficulty=none for the stated conjecture;
  suggested angle=none.
- 2026-12-22: status unchanged. The number 0.4361 above is outdated: for d = 3 there are FIID independent sets of density at least 0.445464 (T. Correia, preprint of 16 December 2026, DOI 10.5281/zenodo.25269244, Theorem 1, a local algorithm; checked twice, see the last line of P061-Q5), against α_3* ≤ 0.45078521. Earlier proved value: 0.43757 (Hoppen–Wormald 2018, Theorem 9.2).

### P062-Q1: Radial L^p multiplier characterization for all d ≥ 2, 1 < p < 2d/(d+1)
- Statement: For all d ≥ 2 and 1 < p < 2d/(d+1), is ‖T_m‖_{L^p(ℝ^d)→L^p} ≍ sup_{t>0} t^{d/p} ‖T_m[η(t·)]‖_{L^p} for every radial m, with η a fixed nonzero Schwartz function (the equivalence (1.1) of HNS, Theorem 1.1)? (For m supported in an annulus this says: T_m is bounded ⇔ \hat m ∈ L^p.)
- Status: PARTIALLY SOLVED.
- Evidence:
  - HNS, the paper itself: d ≥ 4 and p < (2d−2)/(d+1).
  - L. Cladek, "Radial Fourier multipliers in ℝ³ and ℝ⁴", Anal. PDE 11 (2018) 467–498, arXiv:1610.03201:
    - In ℝ⁴, for m supported in {1/2 < |ξ| < 2}: T_m is bounded on L^p ⇔ K = \hat m ∈ L^p, for 1 < p < 36/29 (HNS had 6/5).
    - In ℝ³: K ∈ L^p ⇒ T_m is of restricted strong type (p, p), i.e. ‖K∗f‖_p ≲ ‖K‖_p‖f‖_{L^{p,1}}, for 1 < p < 13/12.
    - Cladek's method uses tensor-product structure, so there is no general characterization and, as she notes, no local-smoothing corollaries.
    - She states the full question as the "Radial Fourier Multiplier Conjecture" (Conjecture 1.2) and notes that it implies Bochner–Riesz.
  - Denson, arXiv:2410.23505 (2024): the analogue for spherical-harmonic multipliers on S^d, in the HNS range 1/(d−1) < |1/p − 1/2| < 1/2.
  - J. Kim obtained versions in the same range: arXiv:1511.00019, arXiv:1501.07669, arXiv:1602.05978.
  - The unrefereed preprint of 25 Oct 2026 (unrefereed) claims the Bochner–Riesz conjecture, which is only a special case.
- Most recent confirmation of openness:
  - A. Seeger, Problem 10 in "Some problems in harmonic analysis", arXiv:1701.06637 (2017): inequality (7), which yields this characterization, "holds in dimensions d > (p+2)/(2−p). This gives a known nontrivial range of p in dimensions d > 3."
  - Gan–He–Li–Wu, arXiv:2502.05973 (2025): "It is open whether there are local smoothing estimates at the endpoint σ = 1/p for dimensions n = 2, 3."
  - The Oct 2026 preprint cites HNS as the only lossless result.
- Best known results now:
  - d ≥ 5: p < (2d−2)/(d+1) (HNS).
  - d = 4: p < 36/29 (Cladek, for compactly supported m).
  - d = 3: restricted strong type for p < 13/12 (Cladek).
  - d = 2: nothing beyond the L^p_rad characterization (Garrigós–Seeger) and the H^p results (HNS, Theorem 9.1).
- Searches done:
  - OpenAlex citing works of W1987289690 (HNS Acta): 75, all scanned. Citing works of W2530969107 (Cladek): 4.
  - arXiv: `all:"radial Fourier multipliers"` (18); `all:"radial multipliers" AND all:Lp` (0); `all:"radial multiplier" AND all:conjecture` (1).
  - OpenAlex full text "radial Fourier multiplier conjecture": 0.
  - zbMATH `ti:"radial Fourier multipliers"`: 14 (latest relevant: Cladek 2018).
  - WebSearch ×2 (see P062-Q2).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=controlling tangencies and multiple intersections of thin annuli in low dimensions, a Kakeya-type obstruction stronger than Bochner–Riesz; suggested angle=upgrade Cladek's ℝ³ restricted strong type to strong type (her remark: replace ‖K‖_{L^{p,1}} by ‖K‖_p), or feed newer circle/sphere tangency incidence bounds into her multiple-intersection lemma.
- 2026-12-21: **d = 2 SOLVED (preprint)**, status stays PARTIALLY SOLVED. X. Lai, "Radial Fourier multipliers in the plane", Hexagon preprint 2612.04146v2 (19 Dec 2026; not refereed; automated assistance disclosed by the author; complete proof checked independently twice by this project, `catalog/recheck/second_check_N157_plane_A.md` and `second_check_N157_plane_B.md`), Theorems A and B: the characterization for all bounded radial m on ℝ² and all 1 < p < 4/3. For d ≥ 3 and a fixed annulus the companion preprint 2612.04130v2 (same author and date) has the full range, conditional on two estimates from other unrefereed 2026 manuscripts (not counted). Open: d = 3 (beyond Cladek), d = 4 with 36/29 ≤ p < 8/5 (6/5 ≤ p < 8/5 for general m), d ≥ 5 with (2d−2)/(d+1) ≤ p < 2d/(d+1).
- 2026-12-22: **Solved by this project together with the literature: yes for every d ≥ 2, every 1 < p < 2d/(d+1) and every bounded radial m** (sheet N157, `targets/radial-multipliers-decoupling/AUDIT.md`). Literature status stays PARTIALLY SOLVED (preprints). It now also counts the case d ≥ 3, m supported in a fixed annulus, full range: X. Lai, Hexagon preprint 2612.04130v2, Theorem A (not refereed; proof checked independently twice, `catalog/recheck/second_check_N157_annulus_A.md` and `second_check_N157_annulus_B.md`), because its two inputs were checked twice as well: Theorem 1.2 of the manuscript of P062-Q2, and F. Temur, arXiv:2611.07085, Theorem 1, at the exponent 2d/(d−1) (`second_check_N157_annulus_B.md`, Section 6; `deep_check_N158_B.md`, Section 9). This project: the passage from an annulus to all bounded radial m, and, for d ≥ 3 and p < 2(d+1)/(d+3), a proof with refereed inputs only (ℓ² decoupling). Open: nothing of the question. Added to the literature: S. Lee, K. M. Rogers, A. Seeger, arXiv:1207.6582, Theorem 1.4 (sufficient Besov conditions for p < 2(d+1)/(d+3)).
- Our progress (verified, from `problems.yaml`): N157 — answered; see [sheet](problems/N157-radial-l-p-multiplier-characterization-for-all-d/problem.pdf), `targets/radial-multipliers-decoupling/AUDIT.md`.

### P062-Q2: Sogge's local smoothing conjecture
- Statement: For d ≥ 2, q > 2d/(d−1), α > d(1/2 − 1/q) − 1/2 and a compact interval I, is (∫_I ‖e^{it√−Δ}f‖_q^q dt)^{1/q} ≤ C_I‖f‖_{L^q_α} (inequality (1.2) of HNS; often stated with I = [1, 2])?
- Status: SOLVED (preprint), positive answer in every dimension, since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (a solution in every dimension claimed by an unrefereed, AI-generated 2026 preprint that comes with a Lean formalization; rigorously, the conjecture was known for d = 2).
- Evidence:
  - d = 2: Guth–Wang–Zhang, Ann. of Math. 192 (2020), arXiv:1909.10693. Their sharp cone square-function estimate gives the conjecture for all p ≥ 4.
  - d ≥ 3, before the 2026 claim:
    - Bourgain–Demeter decoupling: p ≥ 2(d+1)/(d−1).
    - Gan–He–Li–Wu, arXiv:2502.05973 (Feb 2025): p ≥ p(n), where p(n) = 2 + 8/(3n−3) for odd n and 2 + 8/(3n−2−ω(n)) for even n, with ω(n) = 4(7n−2)/(3n²+5n+14).
    - X. Wang, arXiv:2609.34675 (2026): improvement for Fourier integral operators in even dimensions n ≥ 4.
  - Full claim: Unrefereed preprint, "Local smoothing for the Euclidean wave equation" (59 pp., dated 25 Oct 2026, released 26 Oct 2026 in a public repository).
    - Theorem 1.1: for n ≥ 2, 2 ≤ p < ∞ and ε > 0, ‖e^{−iT|D|}f‖_{L^p(ℝⁿ×[1,2])} ≤ C‖(1−Δ)^{(s₊(p)+ε)/2}f‖_p, where s₊(p) = max{0, (n−1)/2 − n/p}. This is exactly the conjecture.
    - The proof rests on a critical annular estimate at p_c = 2n/(n−1) with a [log(2+N)]^{2/p_c} loss, obtained from a quaternionic Monge–Ampère auxiliary equation.
    - Claimed consequences: Bochner–Riesz, Stein's square function, restriction in the interior of the range, and Kakeya/Nikodym.
    - Its authors report a Lean formalization of six target statements (lean/docs/079.md). [a public tracking website] counted 2,261 files with no `sorry` but did not build them.
    - Exposition: X. Wang, arXiv:2611.30274 (23 Nov 2026).
    - Status trackers: [a public tracking website] (checked 29 Nov 2026) says "Under expert review: None named … Peer reviewed: Not yet". [a second public tracking website] says "No verifications yet".
    - An earlier preprint by the same group (24 Sep 2026, 165 pp.) claimed only d = 3.
- Most recent confirmation of openness:
  - Gan–He–Li–Wu 2025, before the claim: "Prior to this work, the decoupling range p > 2 + 4/(n−1) is the best-known result … when n ≥ 3."
  - [a public tracking website], 29 Nov 2026: the claim is unreviewed.
- Best known results now:
  - Refereed: d = 2 is complete; for d ≥ 3, p ≥ 2(d+1)/(d−1).
  - Preprints: p ≥ p(n) (Gan–He–Li–Wu); all d and all p (Oct 2026 preprint, claimed).
  - Endpoint α = α(q): known only for d ≥ 4 and q > 2 + 4/(d−3) (HNS). The Oct 2026 preprint (§8) shows the endpoint fails for p ≤ p_c.
- Searches done:
  - OpenAlex citing works of W1987289690: 75.
  - arXiv `ti:"local smoothing"`: 110 (the 2025–26 hits were opened: 2502.05973, 2609.34675, 2611.30274, 2611.30520).
  - WebSearch "[lab name] proof local smoothing conjecture wave equation 2026 Sogge all dimensions" (5).
  - WebSearch "[lab name] Kakeya conjecture local smoothing Bochner-Riesz proof October 2026 verification experts reaction Lean formalization" (5).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low for an independent proof, medium for partial verification; key difficulty=the claimed proof uses a new tool (a quaternionic Monge–Ampère PDE) that experts have not yet checked; suggested angle=check the n = 2 case of the Oct 2026 preprint's critical annular estimate against Guth–Wang–Zhang, and check that the Lean statements match the conjecture.
- 2026-12-22: **SOLVED (preprint).** "Local smoothing for the Euclidean wave equation", manuscript without named human authors, dated 25 October 2026, 59 pp., one version (unrefereed; automated generation disclosed by the authors), Theorem 1.1: for all d ≥ 2, q > 2d/(d−1), α > α(q) = d(1/2 − 1/q) − 1/2, ‖e^{it√−Δ}f‖_{L^q(ℝ^d×[1,2])} ≤ C‖f‖_{L^q_α} (and for 2 ≤ q ≤ 2d/(d−1) with every α > 0). Theorem 1.2: on one frequency annulus |ξ| ~ N, at q = 2d/(d−1), the constant is C(log N)^{2/q}. Complete proof (Sections 2–7, Appendix A) read line by line, independently, by two readers of this project, no gap (`catalog/recheck/second_check_N158.md` with a self-contained proof in `second_check_N158_proof.md`; `catalog/recheck/deep_check_N158_B.md`). The status does not rest on the formalization. Independent proof of the Dirichlet theorem that is used: Ma–Zhu, arXiv:2611.03214; d = 2 by the same method: Lai–Liu, arXiv:2611.30520; exposition: X. Wang, arXiv:2611.30274. No objection found (22 December 2026). Not covered: the endpoint α = α(q) (N219), variable coefficients, the sharp power of log N (between 1/q and 2/q).

### P064-Q1 / P067-Q1: Asymptotic normality of $n(R,h)$ for every $h\in C^1_0$
- Statement: For every real compactly supported $h\in C^1(\mathbb R^2)$, $h\not\equiv0$, is $(n(R,h)-\mathbb En(R,h))/\sigma(R,h)\to N(0,1)$?
- Status: STILL OPEN
- Evidence:
  - Krishnapur–Yogeshwaran, "Stationary random measures: covariance asymptotics, variance bounds and central limit theorems", Indian J. Pure Appl. Math. 2026, DOI 10.1007/s13226-026-01080-9, arXiv:2411.08848v2 (Aug 2026).
  - Their Hölder-class CLT for GEF zeros still requires $\operatorname{Var}\ge CL^{-2\alpha+\varepsilon}$, i.e. the NS power gain.
  - No other citer of P064 (63) or P067 (38) goes below the power-gain threshold.
  - Zhu–Guo arXiv:2610.23697 (2026) prove sum rules for truncated correlations; this is not a CLT.
- Most recent confirmation of openness: Krishnapur–Yogeshwaran 2026: "we cannot yet claim that Theorem … is a generalization of [NS11, Theorem 1.2] … The variance lower bound assumption need not hold always."
- Best known results now:
  - Normal if $h\in C^{1+\delta}_0$.
  - Normal if $h\in C^1_0$ and $\sigma>R^{-1+\varepsilon}$ (NS Thm 1.2).
  - Normal if $h\in W^2_2$ (Sodin–Tsirelson CLT plus NS footnote 1).
  - **Own observation (reduction):** by the variance formula, $R^2\sigma^2\gtrsim\int_{|\lambda|<R}|\lambda|^4|\hat h|^2\to\|\Delta h\|_2^2$. So for $h\notin W^2_2$ one has $R\sigma(R,h)\to\infty$ automatically. Q1 is therefore exactly the $\alpha=1$ case of Q2, restricted to $C^1$.
  - Test case: $h=|x|\psi$ (Lipschitz) has $\sigma^2\asymp R^{-2}\log R$; for $C^1$ examples like $|x|(\log\frac1{|x|})^{-1/2}\psi$, $\sigma^2\asymp R^{-2}\log\log R$.
- Searches done (2026-12-06):
  - OpenAlex: cites:W1792499074 → 63; cites:W2158396684 → 38; fulltext "asymptotic normality holds for all functions" → 2 (P064, P067 only).
  - arXiv:
    - abs:"linear statistics" AND abs:"Gaussian entire" → 3 (Zhu–Guo 2026, Błaszczyszyn–Yogeshwaran–Yukich, NS CMP 2012)
    - abs:"asymptotic normality" AND abs:zeros AND abs:gaussian AND cat:math.PR → 10, none relevant
  - zbMATH: "asymptotic normality linear statistics zeros Gaussian entire" → 0.
  - Web: "asymptotic normality linear statistics zeros Gaussian entire function C^1 test function threshold solved counterexample Nazarov Sodin question" → 5 (P064, P067, ST I only); a second phrasing on the C¹ CLT → 5, none.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=at $\sigma=R^{-1+o(1)}$ the Bernstein-block errors in NS are of the same order as $\sigma$; one needs cumulant bounds controlled by the variance itself;
  suggested angle=prove $|\kappa_m(n(R,h))|\le C_m R^{-(m-2)}\operatorname{Var}n(R,h)$ for Lipschitz $h$. The variance comes from $\asymp\log R$ dyadic frequency shells with weakly dependent contributions, so a martingale or shell-decomposition CLT is natural. Try $h=|x|\psi$ first.
- Our progress (verified, from `problems.yaml`): N070 — answered; see [sheet](problems/N070-asymptotic-normality-of-n-r-h-for-every-h-c-1-0/problem.pdf), `targets/gef-normality/AUDIT.md`.

### P064-Q2 / P067-Q2: Is $R^\alpha\sigma(R,h)\to\infty$ sufficient for normality when $h\in C^\alpha_0$?
- Statement: For $0<\alpha\le1$ and real $h\in C^\alpha_0(\mathbb R^2)$, does $R^{\alpha}\sigma(R,h)\to\infty$ imply asymptotic normality of $n(R,h)$?
- Status: STILL OPEN
- Evidence: As for P064-Q1. Krishnapur–Yogeshwaran 2026 keep the power-gain hypothesis. No counterexample with $R^\alpha\sigma\to\infty$ exists in the literature.
- Most recent confirmation of openness: Krishnapur–Yogeshwaran 2026 (quote in P064-Q1). ICM 2010: "or whether the condition $r^{2\alpha}\operatorname{Var}n(r,h)\to\infty$ is already sufficient".
- Best known results now:
  - Sufficient: $R^\alpha\sigma\ge R^\varepsilon$ (NS Thm 1.2).
  - Sharpness: $|x|^\alpha\psi$ ($0<\alpha<1$) has $R^\alpha\sigma\asymp1$ and is abnormal (NS §5).
  - Nothing is known between bounded and power growth of $R^\alpha\sigma$.
- Searches done (2026-12-06): as in P064-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=deciding between a proof and a counterexample built from sparse superpositions $\sum_j c_j|x-x_j|^\alpha\psi_j$ with slowly growing $R^\alpha\sigma$ (variance dominated by $O(1)$ zeros near a few points along subsequences);
  suggested angle=first try the counterexample. Choose singularities at scales $R_k\to\infty$ so that, along $R=R_k$, a single point singularity carries a fixed fraction of the variance. A non-Gaussian limit along that subsequence would answer the question negatively.
- Our progress (verified, from `problems.yaml`): N071 — answered; see [sheet](problems/N071-is-r-r-h-sufficient-for-normality-when-h-c-0/problem.pdf), `targets/gef-normality/AUDIT.md`.

### P064-Q3 / P067-Q3: Normality for $h\in C^\alpha\cap L^2_0$, $-1<\alpha<0$
- Statement: For $-1<\alpha<0$ and compactly supported $h\in L^2$ of negative Hölder–Zygmund order $\alpha$ with $\sigma(R,h)>R^{-\alpha+\varepsilon}$, is $n(R,h)$ asymptotically normal?
- Status: STILL OPEN
- Evidence:
  - Nazarov–Sodin, CMP 310 (2012), arXiv:1005.4113 (P063), prove normality for bounded $h$ with $\sigma\ge R^\delta$, but not for unbounded $h$.
  - Krishnapur–Yogeshwaran 2026 treat only $\alpha\in[0,1]$.
  - No paper treats negative smoothness for GEF zeros.
- Most recent confirmation of openness: ICM 2010: "we believe that the assertion … can be extended to functions $h\in C^\alpha\cap L^2_0$ with $-1<\alpha<0$ but our current techniques seem insufficient". No later statement found; KY 2026 implicitly confirms it by covering only $\alpha\ge0$.
- Best known results now: $\alpha=0$ (bounded $h$) is covered by NS Thm 1.2 / P063. Nothing for $\alpha<0$.
- Searches done (2026-12-06): as in P064-Q1.
- Attack assessment: precision=semi (the class $C^\alpha$, $\alpha<0$, is not defined in the source); tractability in a 2-day intense effort=medium; key difficulty=the clustering/cumulant method needs $\|h\|_\infty$;
  suggested angle=truncate $h=h\mathbf 1_{|h|\le R^\gamma}+h\mathbf 1_{|h|>R^\gamma}$. Apply the bounded-$h$ CLT with $\|h\|_\infty$-explicit constants to the first part, and kill the second with the exact variance formula (NS Thm 1.1).
- Our progress (verified, from `problems.yaml`): N072 — answered; see [sheet](problems/N072-normality-for-h-c-l-2-0-1-0/problem.pdf), `targets/gef-normality/AUDIT.md`.

### P065-Q1: Cone Bochner–Riesz conjecture (a) and its weak-type endpoint (b)
- Statement: For ρ_λ(ξ, τ) = (1 − |ξ|²/τ²)₊^λ on ℝ^{d+1}:
  - (a) ρ_λ ∈ M_p for λ > d(1/p − 1/2) − 1/2 and 1 < p < 2d/(d+1);
  - (b) at λ = d(1/p − 1/2) − 1/2, T_{ρ_λ} maps L^p to L^{p,∞} for p < 2d/(d+1).
- Status: PARTIALLY SOLVED.
- Evidence:
  - (a), d = 2: the Guth–Wang–Zhang sharp square-function estimate in ℝ³ (2020), combined with Mockenhaupt's reduction (1993), gives the cone multiplier conjecture in ℝ³. Chen–He–Li–Yan, "On pointwise convergence of cone multipliers", J. Funct. Anal. 288 (2025), 110853, DOI 10.1016/j.jfa.2025.110853, arXiv:2405.02607, §1, state: "The sharp reverse square function estimate in ℝ³ was recently obtained by Guth, Wang and Zhang, thereby resolving the cone multiplier conjecture and the local smoothing conjecture in ℝ³".
  - (a), d ≥ 3: the Wolff ℓ^{p′} plate inequality holds in the optimal range p′ > 2(d+1)/(d−1) (Bourgain–Demeter; see Seeger 2017, Problem 10). Combined with the Garrigós–Seeger plate-decomposition argument, this gives (a) for 1 < p < 2(d+1)/(d+3). This is my inference from standard reductions; I found no single paper stating it.
  - The Oct 2026 preprint claims cone restriction, not cone multipliers. No implication from local smoothing to the cone multiplier conjecture is known; both follow from the square-function conjecture.
  - (b): HNS (this paper), Corollary 1.3, proves the endpoint for d ≥ 4 and p < 2(d−1)/(d+1). Nothing is known for d = 2, 3.
- Most recent confirmation of openness:
  - Gan–He–Li–Wu, arXiv:2502.05973 (2025): "It is open whether there are local smoothing estimates at the endpoint σ=1/p for dimensions n=2,3."
  - Seeger 2017, Problem 10: endpoint cone-multiplier bounds in ℝ^{d+1} follow from (7), which is known only for d > (p+2)/(2−p).
  - The Oct 2026 preprint, §8 "Two obstructions to endpoint smoothing", does not address (b).
- Best known results now:
  - (a): complete for d = 2; for d ≥ 3, 1 < p < 2(d+1)/(d+3).
  - (b): only d ≥ 4 with p < 2(d−1)/(d+1).
- Searches done:
  - OpenAlex citing works of W2046144417 (HNS, J. Geom. Anal.): 22, scanned.
  - zbMATH: `ti:"cone multiplier" py:2019-2026` (2, both bilinear); `ti:"cone multipliers" py:2019-2026` (4, including "Maximal cone multipliers: sharp L^p estimates in ℝ³ and beyond", 2026, a maximal-function result).
  - WebSearch `"local smoothing conjecture" implies "cone multiplier" conjecture relation square function conjecture hierarchy` (5).
  - arXiv `ti:"local smoothing"`: 110.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=(b) needs lossless estimates whose only known source is the Sph inequality, which requires d ≥ 4; (a) for d ≥ 3 is of square-function strength; suggested angle=test whether the Oct 2026 preprint's critical annular estimate (with its log loss), combined with Mockenhaupt-type arguments, gives new cone-multiplier ranges for d ≥ 3.
- 2026-12-21: **(b) for d = 2 SOLVED (preprint)**, status stays PARTIALLY SOLVED. X. Lai, "Radial Fourier multipliers in the plane", Hexagon preprint 2612.04146v2 (19 Dec 2026; not refereed; automated assistance disclosed by the author; complete proof checked independently twice by this project, `catalog/recheck/second_check_N157_plane_A.md` and `second_check_N157_plane_B.md`), (13.1), gives Sph(p₁, 2) for all p₁ < 4/3, and Corollary 1.3 of the source then gives (b) for d = 2 and 1 < p < 4/3. A claim of (a) for every d (D. Goel, Hexagon preprint 2612.02023v1, 14 Dec 2026; unrefereed; automated assistance disclosed by the author; uses the unrefereed local smoothing claim of P062-Q2) was not checked and is not counted. Open: (a) for d ≥ 3, p ≥ 2(d+1)/(d+3); (b) for d = 3, and for d ≥ 4 with p ≥ 2(d−1)/(d+1).
- 2026-12-22: **Partial result of this project: (a) for all d ≥ 3 and (b) for all d ≥ 4, in the whole range 1 < p < 2d/(d+1)** (sheet N159, `targets/radial-multipliers-decoupling/AUDIT.md`). For p < 2(d+1)/(d+3) with refereed inputs only; beyond, (a) rests on the manuscript of P062-Q2 and (b) also on F. Temur, arXiv:2611.07085. Correction of the evidence above: local smoothing does imply the bounds in (a) (dual local smoothing for each fixed value of the last variable, then a sum over dyadic shells; proof on the sheet). Literature status unchanged; the claim of (a) for every d by D. Goel (same basis) was not checked. Open: (b) for d = 3 and 1 < p < 3/2.
- 2026-12-22, 04:12 PT (the line above is outdated): **ANSWERED by this project together with the literature: (a) and (b) hold for every d ≥ 2 and 1 < p < 2d/(d+1)** (sheet N159, `targets/radial-multipliers-decoupling/AUDIT.md`). The last case, (b) for d = 3, follows from Sph(p₁, 3) for all p₁ < 3/2 (see P065-Q2) and Corollary 1.3 of the source; for p < 4/3 with refereed inputs only, for 4/3 ≤ p < 3/2 on the manuscript of P062-Q2 and F. Temur, arXiv:2611.07085 (both preprints). Literature status unchanged (PARTIALLY SOLVED). Open: nothing.
- Our progress (verified, from `problems.yaml`): N159 — answered; see [sheet](problems/N159-cone-bochner-riesz-conjecture-a-and-its-weak-typ/problem.pdf), `targets/radial-multipliers-decoupling/AUDIT.md`.

### P065-Q2: Range of validity of Hypothesis Sph(p, d)
- Statement: For which (p, d) does ‖∫∫ h(y, r) σ_r ∗ ψ(· − y) dr dy‖_{L^p(ℝ^d)} ≤ C‖h‖_{L^p(dy r^{d−1}dr)} hold? The conjecture is all d ≥ 2 and 1 ≤ p < 2d/(d+1).
- Status: PARTIALLY SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: STILL OPEN (2026-12-06).
- Evidence:
  - The only known range is the one in HNS (P062): d ≥ 4 and 1 ≤ p < 2(d−1)/(d+1), equivalently d > (p+2)/(2−p).
  - A. Seeger states the conjecture explicitly as Problem 10 of "Some problems in harmonic analysis", arXiv:1701.06637 (2017), for 1 < p < 2 and d > p/(2−p).
  - The ε-weakened version, with weight r^{d−1+ε}, holds for d ≥ (3p−2)/(2−p) by Bourgain–Demeter. This gives p ∈ [1, 6/5] for d = 2 and p ∈ [1, 4/3] for d = 3.
  - Cladek 2018 treats only product-structured sets and states: "we are currently not able to deduce any local smoothing results for the wave equation as corollaries, as was able to be done in [HNS]". So she gives no new Sph range.
  - No paper from 2018–2026 extends Sph.
- Most recent confirmation of openness: Seeger 2017, Problem 10 (quoted under P062-Q1); Gan–He–Li–Wu 2025 (the endpoint remark); the Oct 2026 preprint, which cites HNS as the only lossless result.
- Best known results now: Sph(p, d) for d ≥ 4 and p < 2(d−1)/(d+1); the ε-loss version for d ≥ (3p−2)/(2−p).
- Searches done:
  - OpenAlex citing works: W2046144417 (22) and W1987289690 (75), scanned; W2530969107 (4).
  - arXiv `all:"radial multiplier" AND all:conjecture`: 1.
  - The WebSearch listed under P065-Q1 surfaced arXiv:1701.06637, §8.1.
- Attack assessment: precision=precise (Seeger's formulation); tractability in a 2-day intense effort=low; key difficulty=bounding tangencies of spheres for general, non-product families; suggested angle=try to remove the product assumption from Cladek's multiple-intersection lemma in d = 4, 5.
- 2026-12-21: STILL OPEN → **PARTIALLY SOLVED (preprint): d = 2 solved.** X. Lai, "Radial Fourier multipliers in the plane", Hexagon preprint 2612.04146v2 (19 Dec 2026; not refereed; automated assistance disclosed by the author; complete proof checked independently twice by this project, `catalog/recheck/second_check_N157_plane_A.md` and `second_check_N157_plane_B.md`), (13.1): Sph(p, 2) holds for 1 ≤ p < 4/3; it fails for p ≥ 4/3. Correction: the ε-weakened version is known for d = 2 and all 1 ≤ p ≤ 4/3, by Guth–Wang–Zhang (not only for p ≤ 6/5). Open: d = 3, 1 < p < 3/2; d ≥ 4, 2(d−1)/(d+1) ≤ p < 2d/(d+1).
- 2026-12-22: **Partial result of this project: for every d ≥ 4, Sph(p, d) holds exactly for 1 ≤ p < 2d/(d+1)** (sheet N160, `targets/radial-multipliers-decoupling/AUDIT.md`). For p < 2(d+1)/(d+3) with refereed inputs only (ℓ² decoupling); beyond, it rests on the manuscript of P062-Q2 and on F. Temur, arXiv:2611.07085. By that manuscript the ε-weakened version holds for all d ≥ 2 and 1 ≤ p ≤ 2d/(d+1). Literature status unchanged. Open: d = 3 and 1 < p < 3/2.
- 2026-12-22, 04:12 PT (the line above is outdated): **ANSWERED by this project together with the literature: for every d ≥ 2, Sph(p, d) holds if and only if 1 ≤ p < 2d/(d+1)** (sheet N160, `targets/radial-multipliers-decoupling/AUDIT.md`). The last case was d = 3: for p < 4/3 with refereed inputs only (ℓ² decoupling), for 4/3 ≤ p < 3/2 on the manuscript of P062-Q2 and F. Temur, arXiv:2611.07085 (both preprints). The plan of the proof for d = 3 is that of X. Lai, Hexagon preprint 2612.04146v2, Sections 9 to 11; new are two counting lemmas for contacts of spheres. Literature status unchanged (PARTIALLY SOLVED: d = 2, and d ≥ 4 with p < 2(d−1)/(d+1)). Open: nothing.
- Our progress (verified, from `problems.yaml`): N160 — answered; see [sheet](problems/N160-range-of-validity-of-hypothesis-sph-p-d/problem.pdf), `targets/radial-multipliers-decoupling/AUDIT.md`.

### P066-Q1: Persistence Conjecture (weakly reversible mass-action systems are persistent)
- Statement: For a weakly reversible network with constant positive rates, does every solution of the mass-action ODE with positive initial data satisfy liminf_{t→∞} c_i(t) > 0 for all i?
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved by two unrefereed AI-generated preprints of Sep/Oct 2026, with a Lean formalization). The human preprint of Craciun (v3, Sep 2026) claims persistence only for bounded trajectories, and boundedness is part of the AI claim. The community states that these claims still await validation.
- Evidence:
  - Two unrefereed AI-generated preprints, "Boundedness and persistence of weakly reversible mass-action systems" (25 Sep 2026) and "Uniform permanence in weakly reversible mass-action systems" (5 Oct 2026), come with a Lean formalization.
    - I inspected the comparator statement. For every finite weakly reversible network (complexes in ℕ^d, weak reversibility as transitive reachability) with positive constant rates and every positive initial state, a global forward solution exists, and one ε ∈ (0,1) bounds every coordinate in [ε, 1/ε] for all t ≥ 0.
    - This is boundedness plus persistence, and it matches the conjecture. The second preprint claims classwise permanence.
  - G. Craciun, "Toric differential inclusions and a proof of the global attractor conjecture", arXiv:1501.02860 v3 (23 Sep 2026, "Version 3 is a major revision"), unrefereed. Its Theorem C ("Toric dynamical systems are persistent") covers complex-balanced systems, and it claims persistence for bounded trajectories of weakly reversible κ-variable systems.
- Most recent confirmation of openness: E. Feliu, arXiv:2610.11679 (Oct 2026): "Theorem A does not follow from the recently proposed proof of the GAC by Craciun [12] or the AI-generated proofs of the persistence and permanence conjectures [32, 33], all of which still await validation by the mathematical community."
- Best known results now: claimed in full (above). Refereed results cover two-dimensional networks (Craciun–Nazarov–Pantea 2013) and special classes (e.g. strongly endotactic networks, Gopalkrishnan–Miller–Shiu 2014).
- Searches done (2026-12-06):
  - OpenAlex arxiv:1501.02860: W1688598871 (126 citations). DOI 10.1137/100812355: W1991482214 (145 citations); 142 citing works listed (74 since 2021), titles scanned.
  - zbMATH `ti:"toric differential inclusions"`: 5; `ti:"global attractor conjecture"`: 4.
  - arXiv `abs:endotactic`: 20; `("persistence conjecture"|"global attractor conjecture"|"permanence conjecture")`: 26; `id_list=1501.02860` (v3 metadata).
  - WebSearch (paraphrased: 2026 release of AI-generated preprints on persistence and permanence of weakly reversible mass-action systems): 5.
  - Lean documentation and comparator file of the AI-preprint repository inspected.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (verification task); key difficulty=checking a long AI-generated proof (the formal statement matches; the axioms used should be checked);
  suggested angle=not a research target.
- 2026-12-21: **SOLVED (preprint).** *Boundedness and persistence of weakly reversible mass-action systems*, manuscript without named human authors, 25 Sep 2026 (public since 6 Oct 2026, version 1, DOI 10.83295/uqxj-jw3d; unrefereed; automated assistance disclosed by the authors), Theorem 1.1: for every weakly reversible network (any number of species and of linkage classes) with constant positive rates, every positive solution exists for all t ≥ 0 and stays in [ε, 1/ε]^d. Permanence in every class: *Uniform permanence in weakly reversible mass-action systems* (same kind of manuscript, 5 Oct 2026, version 1, DOI 10.83295/22ah-eh9h), Theorem 1.1. Read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N199_N202_A.md`, `catalog/recheck/deep_check_N199_N202_B.md`); no formalization was used in the checks. No objection found (December 2026). Not part of the question and not settled: bounds of a realistic size. Sheet N199.

### P066-Q2: Extended Persistence Conjecture (endotactic κ-variable systems)
- Statement: For every d, is every endotactic network on d species persistent when its rates are κ-variable, κ(t) ∈ (η, 1/η)^R piecewise differentiable?
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20; was PARTIALLY SOLVED: proved for subclasses, open in general for d ≥ 3).
- Claimed solutions (AI-generated or AI-assisted, unrefereed): T. Correia, Zenodo 10.5281/zenodo.25154257 (13 Dec 2026; "AI-assisted mathematical development, verification, and exposition"), claims constructive quantitative permanence for every finite ordinary endotactic mass-action network with measurable rates in a fixed positive interval, in every dimension; M. Mislan, Zenodo 10.5281/zenodo.23442568 (17 Oct 2026; Hexagon 2610.00321v1, "Primarily AI-generated text"), now with a claimed machine-checked formalization; K. Hu, Zenodo 10.5281/zenodo.25106401 (12 Dec 2026; human–AI collaboration), bounded trajectories only. Treated as N199 (P066-Q1). Found by re-check batch H1; records checked by the coordinator.
- Evidence:
  - The paper itself (Craciun–Nazarov–Pantea, SIAM J. Appl. Math. 73 (2013)): d = 2.
  - M. Gopalkrishnan, E. Miller, A. Shiu, "A geometric approach to the global attractor conjecture", SIAM J. Appl. Dyn. Syst. 13 (2014), arXiv:1305.5303: strongly endotactic κ-variable ("tempered") networks are permanent, hence persistent, in every dimension.
  - C. Xu, "First-order endotactic reaction networks", J. Math. Biol. 92 (2026), no. 5, 74, DOI 10.1007/s00285-026-02378-2 (arXiv:2409.01598v2, 30 Nov 2025): the permanence conjecture holds for first-order systems.
  - The 2026 claims (P066-Q1) concern weakly reversible networks only. Feliu (Oct 2026): "Nor would Theorem A follow from the extended permanence conjecture [14], which concerns endotactic networks".
- Most recent confirmation of openness:
  - Xu (Nov 2025): "To close the permanence conjecture, it suffices to study nonlinear endotactic but not strongly endotactic mass-action systems of more than two-species."
  - Xu, arXiv:2601.00176 (Jan 2026), restates the CNP conjecture "that every endotactic (κ-variable) mass-action system … is permanent".
- Best known results now: d = 2; strongly endotactic networks in all d; first-order networks. Open: nonlinear endotactic, not strongly endotactic, d ≥ 3.
- Searches done (2026-12-06): as for P066-Q1, plus the texts of 2409.01598v2 and 2601.00176 grepped.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=no Lyapunov-type function for endotactic but not strongly endotactic networks in d ≥ 3;
  suggested angle=study the smallest 3-species networks in Xu's "difference set" (endotactic but not strongly endotactic) and test the toric-differential-inclusion approach on them.
- 2026-12-21: **SOLVED (preprint), with permanence.** M. Mislan, "Endotactic permanence and quantitative recovery with vanishing reverse rates" (17 Oct 2026, version 1.0, DOI 10.5281/zenodo.23442568), Theorem 2.2; second, self-contained proof with explicit constants (same strategy, independent proof of the key lemma): T. Correia, "Constructive quantitative permanence, …" (13 Dec 2026, version 1.0, DOI 10.5281/zenodo.25154257), Theorem 1. Both unrefereed; automated assistance disclosed by the authors. Every endotactic network, any number of species, measurable rates with values in [η, 1/η]. Read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N199_N202_A.md`, `catalog/recheck/deep_check_N199_N202_B.md`); no formalization was used in the checks. No objection found (December 2026). So the statements above on what is open are superseded. Not part of the question and not settled: bounds of a realistic size; networks that are not endotactic. Sheet N200.

### P066-Q3: Extended Permanence Conjecture (endotactic κ-variable mass-action / power-law systems)
- Statement: In the setting of P066-Q2, is there for every stoichiometric compatibility class Σ an ε > 0 such that every trajectory starting in Σ ∩ ℝ^d_{>0} eventually satisfies ε < c_i(t) < 1/ε for all i? The same is asked for power-law systems with real exponents.
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20; was PARTIALLY SOLVED: subclasses, as in P066-Q2).
- Re-check of 2026-12-20 (`catalog/recheck/H2.md`): the full statement (endotactic networks with arbitrary real complexes and measurable rates bounded above and away from 0, which covers the κ-variable and power-law versions) is claimed by M. Mislan (Zenodo DOI 10.5281/zenodo.23442568, Oct 2026; Hexagon 2610.00321v1, labelled primarily AI-generated; a Lean 4 formalization registered on 9 Oct 2026 in a public registry of machine-checked proofs) and, in a constructive quantitative form, by T. Correia (Zenodo DOI 10.5281/zenodo.25154258, 13 Dec 2026, AI-assisted, "Independent human specialist peer review remains pending"). Related: K. Hu (Zenodo DOI 10.5281/zenodo.25106402, 12 Dec 2026), persistence of bounded trajectories only. None is refereed; the refereed partial results below stand.
- Evidence:
  - Craciun–Nazarov–Pantea (2013): d = 2, including power-law systems.
  - Gopalkrishnan–Miller–Shiu (2014): strongly endotactic, all d.
  - Xu (J. Math. Biol. 92 (2026); arXiv:2409.01598v2): first-order endotactic systems.
  - For weakly reversible systems with constant rates, permanence is claimed in the unrefereed AI-generated preprint of 5 Oct 2026 (see P066-Q1). That class is neither contained in nor equal to the endotactic κ-variable class.
- Most recent confirmation of openness: Xu (Nov 2025 and Jan 2026), quoted under P066-Q2.
- Best known results now: as P066-Q2. Nothing beyond d = 2 for genuinely power-law (real-exponent) endotactic systems was found.
- Searches done (2026-12-06): as for P066-Q1 and P066-Q2.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=as P066-Q2;
  suggested angle=as P066-Q2.
- 2026-12-21: **SOLVED (preprint), also for power-law systems with arbitrary real exponents.** M. Mislan, "Endotactic permanence and quantitative recovery with vanishing reverse rates" (17 Oct 2026, version 1.0, DOI 10.5281/zenodo.23442568), Theorem 2.2 (complexes in ℝ^d_≥0), and, with a second, self-contained proof, T. Correia, "Constructive quantitative permanence, …" (13 Dec 2026, version 1.0, DOI 10.5281/zenodo.25154257), Theorem 1 (complexes in ℤ^d_≥0, explicit constants) and Proposition 6.1 (all real exponents). Both unrefereed; automated assistance disclosed by the authors. Every positive stoichiometric class contains one compact convex set that is invariant and absorbs all solutions, for all measurable rates with values in [η, 1/η] at the same time. Read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N199_N202_A.md`, `catalog/recheck/deep_check_N199_N202_B.md`); no formalization was used in the checks. No objection found (December 2026). The sentence above that nothing beyond d = 2 was found for real exponents was wrong: Gopalkrishnan–Miller–Shiu (2014) and Boros–Hofbauer (2020) allow real exponents. Not part of the question and not settled: bounds of a realistic size; networks that are not endotactic. Sheet N201 (condensed complete proof).

### P066-Q4: Global Attractor Conjecture (Horn 1974)
- Statement: For a mass-action system with a complex-balanced positive equilibrium, does the unique positive equilibrium of each stoichiometric compatibility class Σ attract every trajectory that starts in the relative interior of Σ?
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved by G. Craciun's unrefereed preprint, v3 of Sep 2026). This is borderline under the status policy; see the header. The AI-generated persistence claim of P066-Q1 would also imply it.
- Evidence:
  - Craciun, arXiv:1501.02860 v3 (23 Sep 2026). The comment says "Version 3 is a major revision that completes and clarifies the extension from the 3D and 4D cases to the general n-dimensional case". A first installment was published in SIAM J. Appl. Algebra Geom. (2019).
  - Persistence of complex-balanced (hence weakly reversible) systems implies the GAC (Siegel–MacLean; Sontag). So the Lean-formalized claim described in P066-Q1 would imply the GAC. Those preprints do not state the GAC explicitly.
- Most recent confirmation of openness:
  - Feliu, arXiv:2610.11679 (Oct 2026): "A proof of this conjecture was recently proposed in version 3 of Craciun's preprint [12], which completes the approach outlined in the 2015 version." Later in the same paper: "the recently proposed proof of the GAC by Craciun [12] or the AI-generated proofs of the persistence and permanence conjectures [32, 33], all of which still await validation by the mathematical community."
  - Feliu–Shiu survey, arXiv:2501.06354 (Jan 2025): Craciun "proposed an outline of a proof in 2015 … first installment … published [Cra19], and our community eagerly awaits the next one".
  - Xu, arXiv:2601.00176 (Jan 2026): "An arguably infamous open question is the so-called Global Attractor Conjecture (GAC)".
- Best known results now (refereed): single linkage class (Anderson 2011); stoichiometric subspace of dimension ≤ 3 (Pantea 2012); strongly endotactic networks (Gopalkrishnan–Miller–Shiu 2014).
- Searches done (2026-12-06): as for P066-Q1, plus the texts of 2501.06354, 2303.08781 (Kothari–Deshpande, J. Math. Chem. 2024: "The entire proof of the GAC has been proposed in 2015 by Craciun"), 2610.11679 and 2601.00176 grepped.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (verification of long claimed proofs); key difficulty=refereeing;
  suggested angle=not a research target.
- 2026-12-21: **SOLVED (preprint).** Consequence of *Boundedness and persistence of weakly reversible mass-action systems*, manuscript without named human authors, 25 Sep 2026 (public since 6 Oct 2026, version 1, DOI 10.83295/uqxj-jw3d; unrefereed; automated assistance disclosed by the authors), Theorem 1.1 (every positive solution of a weakly reversible system with constant rates stays in a compact subset of the open orthant), since complex-balanced systems are weakly reversible, with the Lyapunov function of Horn and Jackson and LaSalle's principle (Remark 3.5 there; complete deduction on the sheet N202). Read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N199_N202_A.md`, `catalog/recheck/deep_check_N199_N202_B.md`); no formalization was used in the checks. No objection found (December 2026). Craciun's v3 is not used: both readers found that for four or more species one step (Section 8, Step 2) is described but not proved there; the statement needed is true (Correia, DOI 10.5281/zenodo.25154257, Proposition 6.2). Not part of the question and not settled: the speed of convergence.

### P067-Q10: Zeros as weakly correlated perturbations of the lattice
- Statement: find a translation-invariant perturbation $\xi:\sqrt\pi\mathbb Z^2\to\mathbb C$ with $\{\gamma+\xi(\gamma)\}\overset d=\mathcal Z$, good tails of $|\xi(0)|$, and correlations of $\xi(\gamma),\xi(\gamma')$ decaying in $|\gamma-\gamma'|$.
- Status: STILL OPEN
- Evidence:
  - No construction with decorrelation is known. Sodin–Tsirelson II (and ICM Thm 2.1) give only existence via Hall–Rado, which is non-local.
  - ESY 2026 show that even factor matchings attaining the optimal tail are open for i.i.d. perturbed lattices: "We do not know whether it is possible to construct a perfect factor matching … which attains the hole probability".
- Most recent confirmation of openness:
  - Sodin–Tsirelson II: "Probably, $\xi_{k,l}$ can be chosen as to be nearly independent on large distances."
  - ICM 2010: "It would be interesting to find a version of Theorem 2.1 with weakly correlated perturbations".
  - The ESY 2026 open-problems section implicitly confirms it (no factor constructions).
- Best known results now: existence with tails $e^{-cR^4/\log R}$, without correlation control. The NSV gradient allocation is a factor (local in $F$), with tails $e^{-cR^{8/5}}$ for the sink distance; its decorrelation is not quantified.
- Searches done (2026-12-06):
  - OpenAlex: fulltext "perturbed lattice" "Gaussian entire function" → 26.
  - arXiv: abs:"perturbed lattice" AND abs:zeros → 16; abs:"perturbed lattices" AND abs:hyperuniform → 6.
  - Web: "zeros of Gaussian entire function as weakly correlated perturbations of the lattice factor matching decorrelated perturbation Sodin Tsirelson" → 5 (ST II, Sodin survey math/0410343, ICM text); an earlier phrasing → 5.
- Attack assessment: precision=semi ("weakly correlated" is unquantified); tractability in a 2-day intense effort=low; key difficulty=locality of the matching is exactly what Hall-type arguments lose;
  suggested angle=start from a factor allocation (NSV basins, or Sodin–Tsirelson's local construction) and quantify the covariance decay of the displacement field. Even polynomial decay with $e^{-cR^{8/5}}$ tails would be new.
- **Update 2026-12-22 (02:12 PT):** literature status unchanged (nothing on correlations found). **Solved by this project** on 21 December 2026, for two explicit notions of weak correlation (sheet N073, `targets/weakly-correlated-lattice/AUDIT.md`): a field with tails $Ce^{-cR^4}$ that is a quasi-local function of independent labels; covariances and, for finite sets, total variation decay exponentially. Credit for the tail alone: an invariant matching with the tail $Ce^{-cR^4}$, without a statement on correlations, was constructed before by Z. He, unrefereed manuscript of 15 December 2026, DOI 10.5281/zenodo.25225186, Theorem 1.1 (see the block P037-Q1 / P067-Q9).
- Our progress (verified, from `problems.yaml`): N073 — answered; see [sheet](problems/N073-zeros-as-weakly-correlated-perturbations-of-the/problem.pdf), `targets/weakly-correlated-lattice/AUDIT.md`.

### P067-Q14: Sharp asymptotic upper bound for the number of nodal components of spherical harmonics
- Statement: Determine $\limsup_{n\to\infty}n^{-2}\max_{g\in\mathcal H_n}N(g)$, where $N(g)$ is the number of connected components of the nodal set of a degree-$n$ spherical harmonic. The paper also quotes bounds for nodal domains.
- Status: STILL OPEN
- Evidence: Upper bounds: Courant gives $n^2$; Pleijel gives $(2/j_{0,1})^2=4/j_{0,1}^2\approx0.6917$, lowered by a tiny absolute amount by Bourgain (IMRN 2015) and Steinerberger (2014) for planar domains, and carried to closed manifolds by Donnelly, Ann. Global Anal. Geom. 46 (2014) 57–61. Lower bounds: for nodal domains, $\frac12n^2+O(n)$ from separable harmonics $P_n^m(\cos\theta)\cos m\varphi$ with $m\approx n/2$. Leydold's conjecture says the maximum is $\frac12(n+1)^2$ for odd $n$ and $\frac12n(n+2)$ for even $n$; it is verified only for $n\le6$. Nodal-set components, which are the literal $N(g)$, behave differently: separable harmonics have connected nodal sets. Eremenko–Jakobson–Nadirashvili (Ann. Inst. Fourier 57 (2007) 2345–2360, theorem on ovals, verified in the source) perturb them to get $\mathrm{ov}\sim n^2/4$ and write: "It seems difficult to determine the largest possible number of components of the nodal set of a spherical harmonic of given degree." So the paper's "$(\frac12+o(1))n^2$" lower bound is for nodal domains; for components the known constant is $\frac14$.
- Most recent confirmation of openness: Badger & Jeznach, "On the number of nodal domains of homogeneous caloric polynomials", Ann. Henri Lebesgue (2026), DOI 10.5802/ahl.266, arXiv:2401.07268: "Except for some low degrees (d≤6), the corresponding problem for spherical harmonics in R³ is also open [Leydold96]". They also cite "the (still to this day) state-of-the-art bounds on M_{2,d}".
- Best known results now: nodal domains, $\limsup\in[\frac12,\,4/j_{0,1}^2-\delta]$; nodal-set components, $\limsup\in[\frac14,\,4/j_{0,1}^2-\delta]$ ($4/j_{0,1}^2=0.6916\ldots$); here $\delta>0$ is a tiny absolute constant.
- Addendum (2026-12-08, found by the hostile audit of the N089 attack): J. Leydold, PhD thesis, Vienna 1993, "Nodal properties of spherical harmonics", Theorem 1 (p. 63) constructs nonsingular harmonics of degree $2k$ with $k^2+k+1$ nodal domains (the even case of the $\frac14$ construction), and the Remark on p. 66 conjectures that this is the maximal number of nodal domains of nonsingular harmonics of even degree, i.e. that the component limsup equals $\frac14$.
- Searches done: arXiv `all:Leydold` 13, `all:Pleijel AND all:sphere` 1, `all:"nodal domains" AND all:"spherical harmonics" AND all:maximal` 0, `all:"nodal domains" AND all:"spherical harmonics"` 6; OpenAlex relevance searches (15 / 1671 / 80, listed in the common log); OpenAlex full-text "Leydold" 186 (noise); WebSearch "maximal number of nodal domains of spherical harmonics of degree n asymptotic upper bound Pleijel Leydold conjecture" (5), "Donnelly 'Counting nodal domains in Riemannian manifolds' Bourgain" (5), "mathoverflow number of nodal domains spherical harmonics" (5, no MathOverflow thread); TeX sources of math/0611627 and 2401.07268 read. Dec 6, 2026.
- Our verified result (2026-12-08, N089 attack; hostile audit and two blind reconstructions, `targets/spherical-harmonic-components/AUDIT.md`): the component limsup is at least $\frac14+c_0=0.2510820\ldots$ (two-scale construction in degrees $n\in28\mathbb N$); for every such $n\ge2128$ there are nonsingular harmonics of degree $n=2k$ with more than $k^2+k+1$ nodal domains, so the conjecture in Leydold's thesis (Remark, p. 66) is false for these degrees. The literature status of the question (the value of the limsup) remains STILL OPEN.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium (lower-bound side); key difficulty=the upper side needs a Pleijel-type argument that exploits the sphere (the Faber–Krahn loss is intrinsic), and the lower side needs new non-separable configurations. My own count: reconnecting a separable grid yields at most about half the cells as ovals, so perturbing separable harmonics cannot beat $n^2/4$ (correction 2026-12-08: this holds only for small perturbations, in a neighbourhood that is at most exponentially small in $n$ — Theorem 3 of the N089 attack, verified, see `targets/spherical-harmonic-components/AUDIT.md`; a two-scale perturbation of size $n^{-6}$ is claimed to beat $n^2/4$, conditional on a lemma under audit);
  suggested angle=numerical optimization over $\mathcal H_n$ for moderate $n$, looking for nonsingular harmonics with more than $n^2/4$ ovals, followed by a perturbative proof.
- 2026-12-22 (06:39 PT): status unchanged (STILL OPEN: the value of the limsup is not known). Upper bound of this project (sheet N089, Theorems A and B; `targets/spherical-harmonics-count-upper/AUDIT.md`): every harmonic of degree $n$ has at most $n/\sin\theta_n$ nodal components, $\theta_n$ the first zero of $P_n(\cos\theta)$, because the nodal set has length at most $2\pi n$ (Gichev 2009) and every component has length at least $2\pi\sin\theta_n$; so the component limsup is less than $1/j_{0,1}=0.4158\ldots$ In particular it is less than $\frac12$, and the paper's lower bound $(\frac12+o(1))n^2$ is false for components. Not cited here before: Harnack's bound $n^2-3n+4$ ($n$ even), $n^2-3n+3$ ($n$ odd) for components (see Leydold 1996), and J. Jung, Israel J. Math. 238 (2020) 1–11, arXiv:1712.09457 (components for the square and some tori).
- Our progress (verified, from `problems.yaml`): N089 — partial; see [sheet](problems/N089-sharp-asymptotic-upper-bound-for-the-number-of-n/problem.pdf), `targets/spherical-harmonics-count-upper/AUDIT.md`.

### P067-Q17 (Question 6.1): Upper excursion sets $\{f_n>\varepsilon\}$ have no macroscopic components
- Statement: For Gaussian spherical harmonics $f_n$ (unit variance) and fixed $\varepsilon,\eta>0$, show $\lim_{n\to\infty}\mathbb P\{\{f_n>\varepsilon\}$ has a component of diameter $>\eta\}=0$.
- Status: SOLVED
- Evidence: Muirhead & Wigman, "The giant component of excursion sets of spherical Gaussian ensembles: existence, uniqueness, and volume concentration", Probab. Theory Related Fields (2025), DOI 10.1007/s00440-025-01367-8, arXiv:2406.09659. Proposition p:ce combined with Proposition p:lu(iii), verified in the source: for random spherical harmonics $T_\ell$, all $t\ge t'>0$ and $r\in[1/\ell,\pi]$, $\mathbb P(\mathrm{AnnCross}(-t,r))\le c_1(r\ell)^{-1/2}(\log(1+r\ell))^{2+\delta'}$. Here $\mathrm{AnnCross}(-t,r)$ is the event that $\mathcal U(-t)=\{T_\ell\le-t\}$ connects $\mathcal S_r$ to $\partial\mathcal S_{2r}$. Since $f\mapsto-f$ preserves the law, $\{f_n>\varepsilon\}$ is distributed like $\{f_n<-\varepsilon\}\subset\mathcal U(-\varepsilon)$. A component of diameter $>\eta$ must cross one of $O_\eta(1)$ rotated annuli at scale $r\asymp\eta$, so a union bound gives probability $\le C_{\varepsilon,\eta}\,n^{-1/2}(\log n)^{2+\delta}\to0$. The paper states the area version, $\mathbb P(\operatorname{Area}(\mathcal V^d(t))>\epsilon)<c(\log\ell)^{2+\delta}/\ell^{1/2}$ for $t<0$. The diameter corollary is not stated verbatim, but the union-bound step is routine. Planar analogue: Muirhead–Rivera–Vanneuville (with an appendix by L. Köhler-Schindler; "MRV" below), "The phase transition for planar Gaussian percolation models without FKG", Ann. Probab. 51 (2023) 1785–1829, DOI 10.1214/23-aop1633, arXiv:2010.11770: "For the RPW, this answers a question of Sodin [Question 6]".
- Most recent confirmation of openness: not applicable (solved).
- Best known results now: probability $\le C n^{-1/2}(\log n)^{2+\delta}$ for spherical harmonics (Muirhead–Wigman 2025); $\le c_1e^{-c_2\sqrt{\log R}}$-type crossing bounds for the random plane wave (MRV 2023).
- Searches done: P067 citing works (38); arXiv `all:"random plane wave" AND all:percolation` 2, `all:"monochromatic" AND all:percolation AND all:waves` 3, `all:"random plane wave" AND all:"excursion"` 6; zbMATH "random plane wave percolation" 10; TeX sources of arXiv:2406.09659 and 2010.11770 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved);
  suggested angle=none (writing out the diameter corollary takes a few lines).

### P067-Q18 (Question 6.2): Mean number of large nodal components (diameter $\asymp n^{-\alpha}$)
- Statement: Estimate $\mathbb E\#\{$components $\Gamma$ of $Z(f_n)$ with $\operatorname{diam}\Gamma\in[n^{-\alpha},2n^{-\alpha}]\}$ for $0<\alpha<1$.
- Status: STILL OPEN
- Evidence: At level 0 (critical) no RSW, arm-decay or non-percolation estimate is known for the random plane wave or for spherical harmonics. MRV 2023 work only off criticality; they state as a conjecture that "{f = 0} has no unbounded connected components" for $D_4$-symmetric fields such as the random plane wave, and prove only that there is no unbounded nodal line meeting the boundary of a half-plane, slab or quarter-plane. Mesoscopic counts are known only for positively correlated or Kostlan-type ensembles (Beffara–Gayet, Publ. IHÉS 2017; Vernotte, arXiv:2410.01453; Kişisel–Bayraktar, arXiv:2604.18350), which do not apply here.
- Most recent confirmation of openness: Muirhead & Wigman, PTRF (2025), arXiv:2406.09659: "for the band-limited random plane waves h_α (in particular, the notoriously difficult monochromatic case h_1), it is not known whether there is percolation at criticality", and "the naturally conjectured analogues of (e:nogiant) and (e:nogiant2) are not known to date".
- Best known results now: rigorous bound $O(n^{1+\alpha})$, from total nodal length $\asymp n$ and length $\ge n^{-\alpha}$ per component. No nontrivial lower bound found. Heuristic (critical percolation / Bogomolny–Schmit, my own computation): $\asymp n^{2\alpha+o(1)}$. Clusters of diameter about $\rho$ wavelengths number about $(L/\rho)^2$ in a box of side $L$; with $L\asymp n$ and $\rho=n^{1-\alpha}$ this gives $n^{2\alpha}$. This corrects the catalog's guess of $n^{2-2\alpha}$.
- Searches done: arXiv `all:"nodal" AND all:"large components" AND all:random` 0, `all:"one-arm" AND all:"random plane wave"` 0, `all:"Russo-Seymour-Welsh" AND all:"random plane wave"` 1, plus the three random-plane-wave queries listed in P067-Q17; zbMATH "random plane wave percolation" 10; WebSearch "random plane wave nodal lines bounded 'no percolation at criticality' proof" (5); P067 citing works (38). Dec 6, 2026.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=needs crossing estimates at the critical level for a field with oscillating, non-integrable correlations;
  suggested angle=an unconditional $o(n^{1+\alpha})$ via a Kac–Rice lower bound on the length of mesoscopic components (critical clusters should be long), or $n^{2\alpha+o(1)}$ conditional on a polynomial one-arm bound.
- 2026-12-22: partial result of this project (sheet N091, `targets/nodal-large-components/AUDIT.md`; hostile audit and blind reconstruction VALID): the number $N_R$ of components of $\{f_n=u\}$ of diameter $\ge R/n$ satisfies $(\mathbb E N_R^2)^{1/2}\le Cn^2R^{-1-c}$ for all $1\le R\le\pi n$ and all levels $u$, with absolute $C$ and $c>0$; so the mean number of nodal components of diameter $\ge n^{-\alpha}$ is $\le Cn^{1+\alpha-c(1-\alpha)}$. The status stays STILL OPEN (order and lower bounds). Corrections to the lines above: Vernotte's Theorem 1.13 needs no positive correlations; for a fixed level $u\ne0$ of the random plane wave polynomial arm decay is known (Muirhead, Electron. J. Probab. 28 (2023), Example 3.9), and see Muirhead–Wigman (2025), Theorem 1.6, for spherical harmonics. Searches of 2026-12-22 (arXiv, citing works, web, HAL, Zenodo, DataCite) found no bound better than the one from the length at $u=0$.
- 2026-12-22 (second entry): lower bounds of this project (sheet N091, items (4)–(6); `targets/large-components-lower/AUDIT.md`; hostile audit and blind reconstruction VALID). Under a hypothesis: if circuits of $\{f_n>0\}$ around a disc of radius $n^{-\alpha}$ in annuli of ratio $n^{\varepsilon}$ have probability $\ge n^{-\varepsilon}$ for every $\varepsilon>0$, then the mean number of nodal components of diameter $n^{-\alpha+o(1)}$ is $\ge n^{2\alpha-o(1)}$, the conjectured order; the hypothesis is not known for $f_n$. Without a hypothesis: with probability $1-O(n^{-\alpha})$ the nodal components of diameter $\ge n^{-\alpha}$ contain $\ge cn^{2\alpha}$ disjoint arcs of span $n^{-\alpha}$ and have total length $\ge cn^{\alpha}$; the mean number of components of diameter $\ge R/n$ is $\ge c(n/R)^2e^{-CR}$. The status stays STILL OPEN: no unconditional lower bound for the number of components of diameter $n^{-\alpha}$, $\alpha<1$, that tends to infinity. Known facts added to the sheet: Eremenko–Jakobson–Nadirashvili (2007), Section 1 (one invariant nodal component for odd $n$, antipodal pairs for even $n$); Beliaev–Wigman (2018), Theorem 1.1 (nodal domains of area $\ge T/n^2$ have positive density for fixed $T$).
- Our progress (verified, from `problems.yaml`): N091 — partial; see [sheet](problems/N091-mean-number-of-large-nodal-components-diameter-n/problem.pdf), `targets/large-components-lower/AUDIT.md`.

### P067-Q19: Nodal components of high-energy eigenfunctions on a perturbed sphere
- Statement: For a generic metric $g$ on $\mathbb S^2$ close to the round one (or $-\Delta+V$ with small generic $V$), show that "most" eigenfunctions $\varphi_j$ satisfy $N(\varphi_j)\sim a\lambda_j$ with the Nazarov–Sodin constant $a$. "Most" can mean a density-one set of indices, or random combinations within clusters of eigenvalues.
- Status: UNCLEAR (vague; the two readings have different status)
- Evidence: (i) Random-combination reading. Long windows (width $\eta\to\infty$, $\eta=o(T)$ in frequency) on every smooth metric: in refereed print. Sarnak–Wigman, "Topologies of nodal sets of random band-limited functions", Comm. Pure Appl. Math. 72 (2019), (1.1)–(1.4), arXiv:1510.08500, deduce $N(f)\sim\beta_{2,1}\lambda$ in probability (area $4\pi$) from Nazarov–Sodin 2016 (= P100), Theorem 3 (convergence in mean), using the local Weyl law, which needs no condition on the geodesic flow; $\beta_{2,1}=a$, no potential, no rate. Unit windows: Canzani–Hanin, "Local universality for zeros and critical points of monochromatic random waves", Comm. Math. Phys. 378 (2020), arXiv:1610.09438, Remark 3 (with Canzani–Hanin, J. Geom. Anal. 28 (2018), and Sogge–Zelditch, Duke Math. J. 114 (2002), Lemma 6.1) give the random-plane-wave local limit for generic metrics (not the round one); the resulting law of large numbers is said in words but not stated. Single clusters, potentials and exponential concentration: not found; Beliaev–Muirhead–Wigman, Adv. Math. 378 (2021), §2.1.3, list the lower concentration of band-limited ensembles as not known (second check, Dec 21, 2026: `catalog/recheck/second_check_N092.md`). (ii) Individual-eigenfunction reading (density-one subsequence): this is a quantitative form of Berry's random wave conjecture. Only conditional results exist: Ingremeau, Tunisian J. Math. 3 (2021) (local weak limits); Romaniega–Sartori, J. Differential Equations (2022), arXiv:2011.03467 (Nazarov–Sodin-type counts for monochromatic waves that satisfy the random wave model).
- Most recent confirmation of openness: no 2023–2026 source discusses the perturbed-sphere question specifically. Muirhead–Wigman (arXiv:2604.22567, 2026) formulate a "natural conjecture on the sign-balance of deterministic Laplace eigenfunctions", which is a related open problem.
- Best known results now: (i) long windows: known in probability and in mean (Sarnak–Wigman 2019 with NS16); unit windows for generic metrics: ingredients in print, conclusion not stated; clusters, potentials and exponential concentration: not found. (ii) Nothing unconditional.
- Searches done: arXiv `au:Canzani AND au:Hanin` 5; P067 citing works (38); OpenAlex full-text "random plane wave" 97 (titles scanned). Dec 6, 2026.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low (deterministic version), medium (writing up the random-window version); key difficulty=no tools exist for individual deterministic eigenfunctions;
  suggested angle=state and prove the random-window version for generic metrics near the round one by checking the Canzani–Hanin hypotheses and applying NS16.
- 2026-12-21: **Reading (ii) has a negative answer for an open cone of small smooth potentials (this project, verified; sheet N092, `targets/nodal-count-small-potentials/AUDIT.md`).** There is a non-empty $C^2$-open set of $V\in C^\infty(\mathbb S^2)$, invariant under multiplication by $t>0$, such that a positive proportion of the eigenfunctions of $-\Delta+V$ on the round sphere have at most $\frac{2a}3\lambda_j$ nodal components; so $N(\varphi_j)\sim a\lambda_j$ fails along every density-one subsequence. Open: perturbations of the metric; the later version "at least some portion of them" (M. Sodin, slides, Les Diablerets, February 2020, Question 4) and $\limsup N=\infty$ (M. Sodin, Lectures on random nodal portraits, Proc. Sympos. Pure Math. 91 (2016), §4.3, Question 8). Corrections to the lines above: "(ii) Nothing unconditional" is not right, since asymptotics for certain individual eigenfunctions of the flat torus are known (Bourgain, Israel J. Math. 201 (2014); Buckley–Wigman, Ann. Henri Poincaré 17 (2016)); reading (i) for single clusters of $-\Delta+V$ and with an exponential lower tail is now on the sheet N092. The status word stays UNCLEAR.
- 2026-12-22: **Reading (ii) has a negative answer for generic metrics too (this project, verified; sheet N092, `targets/nodal-count-perturbed-metrics/AUDIT.md`).** For every $\delta>0$ there is a non-empty open set $\mathcal W$ of smooth metrics on $\mathbb S^2$, with the round metric in its closure, such that for all $g$ in a dense $G_\delta$ subset of $\mathcal W$ and for arbitrarily large $X$ at least a portion $1-\delta$ of the eigenfunctions with $\lambda_j\le X$ have at most $\delta\lambda_j$ nodal domains; for almost every metric of certain one-parameter families $e^{2\varepsilon f}g_0$ this holds for all large $X$. So $N(\varphi_j)\sim a\lambda_j$ fails along every density-one subsequence for generic metrics arbitrarily close to the round one. Open: generic metrics outside $\mathcal W$ and all metrics of an open set; "at least some portion of them" (2020); $\limsup N=\infty$ (Question 8 of 2016). The status word stays UNCLEAR, since the literature has nothing on this question. Known analogue for the passage from quasimodes to single eigenfunctions: J. Asch, A. Knauf, Comm. Math. Phys. 205 (1999), 113–128 (periodic Schrödinger operators at high energies).
- Our progress (verified, from `problems.yaml`): N092 — answered (disproved); see [sheet](problems/N092-nodal-components-of-high-energy-eigenfunctions-o/problem.pdf), `targets/nodal-count-perturbed-metrics/AUDIT.md`.

### P067-Q4: Number of zeros conditioned on the hole event
- Statement: find the asymptotics of $\mathbb E[n(R)\mid n(r)=0]$ for $R\ge r$ as $r\to\infty$, e.g. $R=\lambda r$.
- Status: SOLVED (to leading order)
- Evidence:
  - Ghosh–Nishry, "Gaussian complex zeroes on the hole event: the emergence of a forbidden region", Comm. Pure Appl. Math. 72 (2019), DOI 10.1002/cpa.21800, arXiv:1609.00084, Zbl 1417.30002.
  - Thm 1: $\mathbb E[n(\varphi;r)\mid n(r)=0]=r^2\int\varphi\,d\mu_0+O(r\log^2r)$ for smooth $\varphi$, with $\mu_0=e\,m_{\{|w|=1\}}+\mathbf 1_{\{|w|\ge\sqrt e\}}\frac{dm}{\pi}$.
  - Thm 2: the annulus $r<|z|<\sqrt e\,r$ is asymptotically zero-free.
  - Hence $\mathbb E[n(\lambda r)\mid n(r)=0]=(\max(e,\lambda^2)+o(1))r^2$ for fixed $\lambda>1$.
  - The abstract says "this answers a question posed by Nazarov and Sodin".
  - Generalized to power-exponential weights by Du, Int. J. Math. 2026, DOI 10.1142/s0129167x26500588, arXiv:2602.24193 ("generalizes the remarkable discovery of Ghosh and Nishry for the Gaussian entire function").
- Most recent confirmation of openness: n/a (solved). The finer behaviour at the edge $|z|=r$ (profile and fluctuations of the singular part) is listed as remaining in Ghosh–Nishry's survey, Constr. Approx. 2018, arXiv:1810.03268.
- Best known results now: as above, with error $O(r\log^2r)$ for smooth statistics. The conditional measure given $n(r)=\lfloor pr^2\rfloor$ is $\mu_p$ (same paper and survey).
- Searches done (2026-12-06):
  - OpenAlex: cites:W2516520039 → 24; fulltext "hole probability" "quadrature domain" → 22 (includes Du 2026).
  - arXiv: abs:"hole event" AND abs:zeros → 36 (relevant: NW 2020, Nishry thesis); abs:"forbidden region" AND abs:zeros → 31 (relevant: GN 2016, NW 2020, Du 2026).
  - zbMATH: "hole probability Gaussian entire function" → 5.
  - Web: "hole probability Gaussian entire function zeros general domain … conditional expected number of zeros" → 5.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=—;
  suggested angle=not a target.

### P067-Q5: Hole probability for general domains and the dependence of $\kappa(G)$ on $G$
- Statement: For a large class of bounded domains $G$, show $\log\mathbb P\{n(rG)=0\}=-(\kappa(G)+o(1))r^4$ with $\kappa(G)>0$, and determine $\kappa(G)$.
- Status: SOLVED (for Jordan domains with piecewise $C^2$ boundary without cusps)
- Evidence:
  - Nishry–Wennman, "The forbidden region for random zeros: appearance of quadrature domains", Comm. Pure Appl. Math. (2023/24), DOI 10.1002/cpa.22142, arXiv:2009.08774.
  - Main theorem: the asymptotics hold with $\kappa(G)$ given by an explicit potential-theoretic minimization (balayage / obstacle problem). The conditional zero-free "forbidden region" is a quadrature domain.
  - For "disk-like" domains $\kappa(G)=\frac{e^2}{4}r_G^4$, with $r_G$ the conformal radius.
  - Related: Charlier–Lenells, "Balayage of measures: behavior near a corner", Rev. Mat. Iberoam. 2026, DOI 10.4171/rmi/1617, and "… near a cusp", Potential Anal. 2025, DOI 10.1007/s11118-025-10212-5. This is potential theory relevant to irregular domains, not a hole theorem.
- Most recent confirmation of openness: n/a. NW: "It is plausible that this result should hold even under less restrictive regularity conditions" (cusps or non-Jordan domains remain).
- Best known results now: as above. Note the $3e^2/4$ typo (header): $\kappa(\mathbb D)=e^2/4$.
- Searches done (2026-12-06):
  - OpenAlex: cites:W3087519682 → 17; fulltext "hole probability" "quadrature domain" → 22.
  - arXiv: abs:"hole probability" AND abs:zeros → 13 (Wu–Xie 2024 on Riemann surfaces, Buckley–Massaneda–Ortega-Cerdà, Nishry ×3, …); abs:"forbidden region" AND abs:zeros → 31.
  - zbMATH: "hole probability Gaussian entire function" → 5.
  - Web: "hole probability … general domain shape kappa(G) resolved quadrature domain" → 5 (ICM, Nishry 2010, NW, GN, GN survey).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (solved); key difficulty=—;
  suggested angle=not a target (domains with cusps would be a residual question).

### P067-Q6: Exact constants in the Jancovici–Lebowitz–Manificat law
- Statement: For $\alpha\in(\frac12,2]$ and $\delta>0$, show that $\lim_{r\to\infty}r^{-\varphi(\alpha)}\log\mathbb P\{|n(r)-r^2|>\delta r^\alpha\}$ exists and compute it, where $\varphi(\alpha)=2\alpha-1$ on $(\frac12,1]$ and $3\alpha-2$ on $[1,2]$.
- Status: PARTIALLY SOLVED in the literature; solved by this project for every $\alpha\in[\frac12,2]$, see the last line of this block.
- Evidence:
  - $\alpha=2$: Ghosh–Nishry CPAM 2019, Thm 6 (arXiv v2 numbering): $\mathbb P\{n(r)=\lfloor pr^2\rfloor\}=\exp(-Z_pr^4+O(r^2\log^2r))$ for each fixed $p\ne1$, where $Z_p=|\int_p^{q(p)}x\log x\,dx|$ and $p(\log p-1)=q(\log q-1)$.
    - The limit is then $-\min(Z_{1-\delta},Z_{1+\delta})$ (only $-Z_{1+\delta}$ if $\delta\ge1$).
    - This deduction is my own and needs the error term to be locally uniform in $p$; it is not stated in this form.
  - $\alpha\in(\frac43,2)$: Ghosh–Nishry survey (arXiv:1810.03268), Thm JLM-ext: $\mathbb P[n(R)=\lfloor R^2+bR^a\rfloor]=\exp(-\frac{2|b|^3}{3}R^{3a-2}(1+o(1)))$. This suggests the limit $-2\delta^3/3$; the tail version again needs uniformity in $b$.
  - $\alpha\in(1,\frac43]$: only the lower bound.
  - $\alpha\in(\frac12,1]$: only NSV's exponent bounds, $e^{-r^{\varphi\pm\varepsilon}}$ (NSV, CMP 2008, arXiv:0707.3863).
- Most recent confirmation of openness: GN survey (2018), on $\alpha\in(1,2)$: "The lower bound in the above asymptotics can, in fact, be shown to hold for $a\in(1,2)$, and it is plausible that the results hold in this range." On $\alpha=1$: "It seems that no such expression is known for $a=1$". Later JLM-type work is for other models: Nishry–Yakir, hierarchical Coulomb gas, PMP 2025, DOI 10.2140/pmp.2025.6.1245.
- Best known results now:
  - $\alpha=2$: constants $Z_{1\pm\delta}$.
  - $(\frac43,2)$: $2\delta^3/3$ (point probabilities).
  - $(1,\frac43]$: lower bound $-2\delta^3/3$.
  - $\alpha\le1$: exponents only.
  - Conjectural for $\alpha\in(\frac12,1)$: $-\delta^2/(2c_1)$, where $\operatorname{Var}n(r)\sim c_1r$ and $c_1=\zeta(3/2)/(4\sqrt\pi)$ (Forrester–Honner).
- Searches done (2026-12-06):
  - OpenAlex: fulltext "Jancovici-Lebowitz-Manificat" → 30 (GEF-relevant: NW, GN; others are Coulomb gas or Ginibre); cites:W2516520039 → 24.
  - arXiv:
    - abs:Jancovici AND abs:Lebowitz → 5 (NSV JLM, GN survey, Nishry–Yakir 2024, Thoma 2022, Ganguly–Sarkar 2019)
    - abs:"moderate deviations" AND abs:zeros AND abs:gaussian → 8
    - abs:"large deviations" AND abs:"entire function" → 2
  - Web: two phrasings → 5 each, none new.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium-high for $\alpha\in(\frac12,1)$, low for $\alpha\in(1,\frac43]$; key difficulty=moderate range: cumulant bounds for $n(r)$ with explicit $m$-dependence; intermediate range: an upper bound matching GN's lower bound;
  suggested angle=Statulevičius' lemma. If $|\kappa_m(n(r))|\le(m!)^{1+\gamma}C^mr$, the Gaussian MDP holds for $\alpha<\frac12+\frac1{2+4\gamma}$; $\gamma=0$ covers the whole range $(\frac12,1)$. Extract such bounds from Nazarov–Sodin strong clustering (CMP 2012), tracking the $k$-dependence of the clustering constants.
- **Update 2026-12-21 (23:56 PT):** literature status unchanged (partially solved), with corrections. (a) $\alpha=2$: the tail version is in print, no uniformity in $p$ is needed: the upper bound in Ghosh–Nishry, CPAM 72 (2019), Theorem 6, is proved for $\{n(r)\le pr^2\}$, $p<1$, and $\{n(r)\ge pr^2\}$, $p>1$ (Section 4.4). Since $Z_{1+\delta}<Z_{1-\delta}$ for $0<\delta\le1$, the limit is $-Z_{1+\delta}$ for every $\delta>0$. (b) For $1<\alpha<2$ the order $r^{3\alpha-2}$ was known (NSV 2008, Section 3; Krishnapur 2006, Theorem 4). (c) $\alpha=\frac12$: central limit theorem (source, Corollary 1.2). (d) $\alpha=1$: the quoted remark is about Coulomb systems and is not correct for the Ginibre ensemble (JLM 1993, (2.9a)–(2.9b); Fenzl–Lambert, IMRN 2022, no. 10, 7420–7494, Proposition 1.2); for the GEF no value is known. Own results: $-\delta^2/(2c_1)$ for $\frac12<\alpha<1$ (`targets/jlm-constants/AUDIT.md`); $-\frac23\delta^3$ for all $1<\alpha<2$, new for $1<\alpha\le\frac43$ (`targets/jlm-constants-2/AUDIT.md`). Searches repeated on 21 December 2026, nothing newer on the GEF. Open: $\alpha=1$.
- 2026-12-22 (PT): literature status unchanged (PARTIALLY SOLVED); solved by this project for every α ∈ [1/2, 2]. New: α = 1, a large deviation principle for (n(r) − r²)/r with speed r; the rate function J is given by a limit and by a variational formula, no closed formula is known; J(δ) ~ δ²/(2c₁) as δ → 0, J(δ) = (2/3)δ³ + O(δ log δ) as δ → ∞ (`targets/jlm-critical-scale/AUDIT.md`). Other ranges: 1/2 < α < 1 `targets/jlm-constants`, 1 < α ≤ 2 `targets/jlm-constants-2` (constant for 4/3 < α < 2 and the case α = 2: Ghosh–Nishry); α = 1/2: central limit theorem.
- Our progress (verified, from `problems.yaml`): N076 — answered; see [sheet](problems/N076-exact-constants-in-the-jancovici-lebowitz-manifi/problem.pdf), `targets/jlm-critical-scale/AUDIT.md`.

### P067-Q7: Tsirelson's moderate deviations under the natural condition $t/r\to0$
- Statement: For $h\in C^2_0$, does $\log\mathbb P\{r\,\bar n(r,h)>t\sigma\|\Delta h\|_2\}=(1+o(1))\log\bar\Phi(t)$ hold whenever $t\to\infty$ and $t/r\to0$, rather than under $t\log^2r/r\to0$?
- Status: STILL OPEN
- Evidence: Tsirelson, "Linear response and moderate deviations: hierarchical approach. V", arXiv:1909.03238 (2019). His (1.6) restates the GEF result under the same $\log^2r$ condition. No later paper removes it.
- Most recent confirmation of openness: Tsirelson V (2019), the latest in the series, still assumes $(c\log^2r)/r\to0$. OpenAlex full-text search finds no later GEF moderate-deviation result.
- Best known results now: Gaussian MDP for $t\ll r/\log^2r$ (Tsirelson). For $t/r\to0$ but $t\gtrsim r/\log^2r$, only Sodin's Offord-type exponential bound is available (see P067-Q8).
- Searches done (2026-12-06):
  - OpenAlex: fulltext "moderate deviations" Tsirelson "Gaussian entire function" → 10 (latest GEF-specific: Tsirelson V 2019; others are determinantal or hyperuniformity papers).
  - arXiv: abs:"moderate deviations" AND abs:zeros AND abs:gaussian → 8.
  - Web: "Tsirelson moderate deviations Gaussian entire function zeros t/r → 0 resolved" → 5, none.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=Tsirelson's hierarchical scheme loses $\log^2r$ in the decoupling scale; one needs cumulants $\kappa_m$ of $r\,n(r,h)$ bounded like $m!\,C^m r^{-(m-2)}$ with no logs;
  suggested angle=try direct cumulant bounds via the Wiener-chaos representation of $\log|F|$. Smooth linear statistics are $\frac1{2\pi}\int\Delta h\log|F|$, which is an explicit chaos expansion.
- Our progress (verified, from `problems.yaml`): N077 — answered; see [sheet](problems/N077-tsirelson-s-moderate-deviations-under-the-natura/problem.pdf), `targets/tsirelson-moderate/AUDIT.md`.

### P067-Q8: Large and huge deviations for smooth linear statistics ($t\gtrsim r$)
- Statement: For $h\in C^2_0$, determine the order (ideally the rate function) of $\log\mathbb P\{r|\bar n(r,h)|>t\}$ when $t\asymp r$ and when $t\gg r$.
- Status: STILL OPEN in the literature; solved by this project, see the last line of this block.
- Evidence:
  - No unconditional large-deviation result for smooth linear statistics of GEF zeros was found.
  - Ghosh–Nishry CPAM 2019 (Thms 3 and 8, arXiv v2 numbering) prove only **conditional** deviation inequalities, given the hole event $H_r$ or $\{n(r)=\lfloor pr^2\rfloor\}$ with $p\ne1$: $\mathbb P(|n(\varphi;r)-r^2\!\int\!\varphi\,d\mu_p|\ge\lambda\mid\cdot)\le\exp(-C_p\lambda^2/\|\nabla\varphi\|_2^2+C_\varphi r^2\log^2r)$ for $\lambda<C'r^2$.
  - Their truncated-polynomial / Zeitouni–Zelditch-functional technique strongly suggests rate $r^4$ for macroscopic deviations ($\lambda\asymp r^2$, i.e. $t\asymp r^3$), but this is not stated unconditionally.
  - Sodin's Offord-type estimate (Math. Res. Lett. 7 (2000)) gives $\mathbb P(|n(r,h)-\mathbb En(r,h)|>\lambda)\le C\exp(-c\lambda/\|\Delta h\|_{L^1})$ with absolute constants. It predates the ICM survey, so the survey's authors did not count it as such a result.
- Most recent confirmation of openness: ICM 2010: "until now, there have been no results about large or huge deviations for smooth linear statistics of random complex zeroes when $t$ is comparable or much larger than $r$." No later unconditional result was found (GN 2019, the GN survey 2018, OpenAlex and arXiv searches).
- Best known results now:
  - Only the Offord-type upper bound $\exp(-ct/r)$ (in the $t$-normalization, $\lambda\asymp t/r$).
  - Conditional analogues (GN 2019).
  - Heuristically $\log\mathbb P\asymp-\lambda^2$ for $r\log r\ll\lambda\lesssim r^2$; the regime $1\lesssim\lambda\lesssim r\log r$ ($r\lesssim t\lesssim r^2\log r$) is completely open.
- Searches done (2026-12-06):
  - arXiv: abs:"large deviations" AND abs:"linear statistics" AND abs:zeros → 1; abs:"large deviations" AND abs:"entire function" → 2.
  - OpenAlex: fulltext "moderate deviations" Tsirelson "Gaussian entire function" → 10; cites:W2516520039 → 24.
  - zbMATH: "hole probability Gaussian entire function" → 5.
  - Web: "large deviations smooth linear statistics zeros Gaussian entire function" → 5, none new.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium (order of the exponent for $t\asymp r$); key difficulty=at $t\asymp r$ the deviation $\lambda\asymp1$ is microscopic in total charge but must be produced coherently over the support of $h$;
  suggested angle=a lower bound via an explicit Gaussian shift of the coefficients ($\log|F|\to\log|F|+$ a harmonic correction, with cost from Cameron–Martin). For the upper bound, run GN's truncated-polynomial argument unconditionally (the case $p=1$), with the $O(r^2\log^2r)$ error made local.
- **Update 2026-12-21 (22:51 PT):** still open in the literature (searches repeated; nothing on unconditioned smooth linear statistics at $t=cr^3$ in Butez's thesis 2017, Nishry–Wennman, CPAM 77 (2024), 1766–1849, or Dinh–Ghosh–Wu, arXiv:2402.11672). Own results: first and second pass (sheet N078); third pass: for every continuous compactly supported $h\ne0$ and fixed $c>0$ (for $h\le0$: $c<\|h\|_1/\pi$) the limit of $r^{-4}\log\mathbb P\{\pm r\bar n(r,h)>cr^3\}$ exists and is given by a variational problem of obstacle type (`targets/gef-linear-statistics-2/AUDIT.md`). Open: the rate function for $t\asymp r$.
- **Update 2026-12-22 (03:51 PT):** literature status unchanged (STILL OPEN; searches repeated: arXiv, works that cite Nazarov–Sodin 2010, Tsirelson 2008/2019, Krishnapur 2006, Nishry–Wennman 2024; nothing on unconditioned smooth linear statistics for $t\gtrsim r$). **Solved by this project** (sheet N078; hostile audit and blind reconstruction VALID, `targets/gef-linear-statistics-critical/AUDIT.md`): for every real $h\in C^2_0$, $h\not\equiv0$, and every $\kappa>0$, $r^{-2}\log\mathbb P\{\pm r\,\bar n(r,h)>\kappa r\}\to-J(\pm\kappa)$, $J$ the Legendre transform of $\theta\mapsto\int p(\theta\Delta h/2\pi)\,dA$, $p$ the free energy of $\log|F|$ (finite exactly for $s\ge-2/\pi$; no closed formula). With the earlier passes one formula gives the first-order asymptotics of $\log\mathbb P$ for all $t$; excluded: $\pm h\le0$ and $t/r^3\to\frac1\pi\|h\|_{L^1}$. Open: a closed formula for $p$.
- **Update 2026-12-22 (04:40 PT):** addition to the solution (sheet N078, `targets/gef-linear-statistics-critical/AUDIT.md`; both checks VALID). $J$ has a linear part for upper deviations if and only if $\log\frac{A_+}{A_++\Delta h}$ is integrable over $\{\Delta h<-A_+/2\}$, $A_+=\max(-\Delta h)$; before that point $J$ is strictly convex if $\Delta h$ has no level set $\{\Delta h=c\}$, $c>0$, of positive area. On $(-2/\pi,0)$ the free energy $p$ is $C^{1,1}$ locally, $p'$ has the order $\log(1+\pi s/2)$ at $-2/\pi$, and $p(-2/\pi)=(\log2\pi-\gamma)/\pi$. Literature status unchanged.
- Our progress (verified, from `problems.yaml`): N078 — answered; see [sheet](problems/N078-large-and-huge-deviations-for-smooth-linear-stat/problem.pdf), `targets/gef-linear-statistics-critical/AUDIT.md`.

### P068-Q1 / P076-Q1: fixed and periodic points of the intersection body operator (Lutwak; FNRZ)
- Statement: For d ≥ 3, are there origin-symmetric star bodies L ⊂ R^d other than ellipsoids with I^m L = T L for some m ≥ 1 and T ∈ GL(d), that is, fixed or periodic points of I on star bodies modulo GL(d)?
- Status: PARTIALLY SOLVED
- Evidence:
  - E. Milman, S. Shabelman, A. Yehudayoff (MSY), "Fixed and periodic points of the intersection body operator", Invent. Math. 241 (2025) 509–558, DOI 10.1007/s00222-025-01342-z, arXiv:2408.08171. For n ≥ 3, I²K = cK iff K is a centered ellipsoid (Thm 1.1), and IK = cK iff K is a centered ball (Cor 1.2). Both also hold for star-shaped Borel sets up to null sets.
  - This settles m = 1 and m = 2 with T scalar.
  - Twisted case (my remark, unchecked): IK = TK implies I²K = |det T|·T^{−t}T·K. If T is symmetric or skew (T^{−t}T = ±Id), a linear change of variables reduces this to MSY. Otherwise, for example T = λU with U orthogonal and U² ≠ ±Id, one gets I²K = c·U²K. MSY's proof starts from I²K = cK, written as their (8.2), and does not literally cover this case. It is not clear whether the extension is routine.
  - Related operators: Lin–Xiong, arXiv:2510.26381 (I_i²K = cK ⇒ ball for the lower-order operators); Y. Lin, arXiv:2611.23812 (Nov 2026, periodic points of other operators); S. Spektor, arXiv:2607.09412 (Jul 2026, stability near the ball).
  - Gardner's update V3.0 (Sep 2026) reports Problems 8.6/8.7 as solved in the dilatate version, citing MSY.
- Most recent confirmation of openness: Spektor, arXiv:2607.09412 (Jul 2026): "We make no claim on the global periodic problem I^m K = cK for m≥3, which remains open and appears to require non-perturbative, geometric methods in the spirit of [MSY2025]".
- Best known results now:
  - Globally: fixed points are balls and period-2 points are ellipsoids, for T scalar.
  - Near the ball, every periodic point is an ellipsoid (FNRZ 2011).
  - Open: m ≥ 3 globally, and the twisted case with T not symmetric or skew.
- Searches done (2026-12-06):
  - arXiv API: ti:"intersection body" (21); abs:"periodic points" AND abs:"intersection body" (1); abs:"intersection bodies" AND abs:"Lutwak" (6).
  - Read the MSY full text (§1, §8, §9) and the abstracts of Spektor and Lin.
  - Gardner's update V3.0, Problems 8.6/8.7.
  - MathOverflow "intersection body operator fixed point" (0), "intersection body" (85, none relevant by title); MSE (1, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low for m ≥ 3, medium for the twisted case; key difficulty=no functional is known to be monotone along I-iterations; MSY's variational identity uses I²K = cK;
  suggested angle=for I²K = cRK with R ∈ SO(n), redo MSY's continuous-Steiner-symmetrization argument; the first variation of |IK| then pairs ρ_K∘R^{−1} with δ(ρ_K^{n−1}).
- 2026-12-22: **scalar case settled in a preprint; status unchanged.** Y. Lin, Z. Tang, "Fixed and periodic shapes of bi-dual intersection operators with integer indices", arXiv:2611.23812v2 (15 December 2026, unrefereed), Theorem 1.1 with m = n − 1, q = n and formula (7.31): for n ≥ 3, r ≥ 1, I^{2r}K = cK only for centred ellipsoids; so I^mK = cK is settled for every m. The part of the proof that is needed here (Section 8, together with MSY, Theorem 1.1) was read line by line, no gap. Version 1 (Y. Lin, 18 November 2026) had the monotone functional, but not this statement. The equations I^mL = TL with T not a multiple of the identity are answered on sheet N107 (7 December 2026). Ch. Zhong, Y. Mao, "Finite returns of the intersection body operator", DOI 10.13140/RG.2.2.27801.25443 (13 December 2026): text not available to us.
- Our progress (verified, from `problems.yaml`): N107 — answered; see [sheet](problems/N107-fixed-and-periodic-points-of-the-intersection-bo/problem.pdf), `targets/intersection-twisted/AUDIT.md`.

### P068-Q2 / P076-Q2: fixed points of the projection body operator
- Statement: Describe all convex bodies K ⊂ R^d, d ≥ 3, that are fixed points of the projection body operator modulo GL(d), that is ΠK = TK for some T ∈ GL(d). A closely related task is classifying all K with Π²K homothetic to K.
- Status: STILL OPEN
- Evidence:
  - Polytopes are classified (W. Weil, "Über die Projektionenkörper konvexer Polytope", Arch. Math. (Basel) 22 (1971), 664–672). As stated by Saroglou–Zvavitch, J. Funct. Anal. 272 (2017), arXiv:1511.03381, §1: "Weil proved that if K is a polytope in R^d, then Π²K is homothetic to K if and only if K is a linear image of cartesian products of planar symmetric polygons or line segments." In R³ these are the linear images of prisms over symmetric polygons (cubes included). Weil's paper itself was not accessible.
  - Local results:
    - Saroglou–Zvavitch: if some φK has curvature function close to 1, then Π^mK → B^n, and Π²K homothetic to K forces an ellipsoid.
    - Ivaki, "A local uniqueness theorem for minimizers of Petty's conjectured projection inequality", proves the same under extra smoothness. His paper "The second mixed projection problem and the projection centroid conjectures" (J. Funct. Anal.) treats Π_i, 1 < i < n − 1.
    - Ortega-Moreno–Schuster, "Fixed points of Minkowski valuations", Adv. Math. 392 (2021), extend this to regular even Minkowski valuations.
  - Related, but a different equation: Y. Zhang, arXiv:2611.17926 (Nov 2026), on Petty's polar projection problem ΠK = cK° ⇒ ellipsoid.
  - Petty's projection inequality (whose extremals would be fixed points) is proved for n = 3 in an AI-assisted 2026 paper by Chen, Feng, Li, Xi and Xu (reported in Gardner's update V3.0), and for bodies of revolution in arXiv:2609.13517. Neither classifies the fixed points; the cube is one.
- Most recent confirmation of openness:
  - MSY, Invent. Math. 2025, §9.2: "It is therefore very interesting to classify those convex bodies K in R^n (n≥3) such that Π²K = cK … even K = B_∞^n satisfies (9.6). The polytopes K satisfying (9.6) were completely classified by Weil [77]."
  - Gardner's update V3.0 (Sep 14, 2026), report on Problem 4.4, lists only the local results above.
- Best known results now: complete classification for polytopes (Weil); ellipsoids are the only solutions near the ball in the curvature-function sense (Saroglou–Zvavitch, Ivaki, Ortega-Moreno–Schuster).
- Searches done (2026-12-06):
  - arXiv API: abs:"projection body operator" (8); abs:"fixed points" AND abs:"projection body" (2); abs:"projection bodies" AND abs:Petty (12); abs:"projection body" AND abs:ellipsoid AND abs:iteration (0).
  - OpenAlex full-text "projection body operator" AND "fixed points", 2024+ (5).
  - WebSearch on classifying fixed points of Π² (5 links).
  - Gardner's update V3.0.
  - MathOverflow "projection body fixed point" (4, irrelevant), "projection body Petty" (0); MSE (8/0, irrelevant).
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=the solution set contains non-smooth bodies (Weil's products), so the task is to classify rather than to prove rigidity of ellipsoids;
  suggested angle=restrict to C²₊ bodies (the form of Gardner's Problem 4.4) and try an MSY-type symmetrization combined with Petty's class reduction.
- 2026-12-22 (PT): status unchanged (STILL OPEN); partial results of this project: in ℝ³ every solution of Π²K = cK that is not strictly convex is a prism A(C×[−1,1]), and all others are strictly convex and smooth; this covers ΠK = TK, which implies Π²K = |det T|K (`targets/projection-body-fixed-points-3d/AUDIT.md`); for every d ≥ 3 the solutions of revolution are the ellipsoids and the circular cylinders (`targets/busemann-petty-8-revolution/AUDIT.md`). Open: strictly convex solutions in ℝ³ without symmetry; d ≥ 4.
- 2026-12-22 (PT): status unchanged (STILL OPEN); two further partial results of this project: every convex body in ℝ³ whose Banach–Mazur distance to the ball is small has iterates Π^mK that converge to the ball, and is an ellipsoid if Π²K = cK, without any regularity (before: Saroglou–Zvavitch 2017 and Ivaki 2018 under stronger closeness); and a comparison inequality for two solutions (`targets/projection-body-fixed-points-3d/AUDIT.md`, ninth pass).
- 2026-12-22 (09:03 PT): status unchanged (STILL OPEN); further partial result of this project: every solution of Π²K = cK in ℝ³ that is close, in the Banach–Mazur distance, to a prism C×[−1,1] whose base C = −C is not a parallelogram is a prism, without any regularity; if there are solutions that are neither ellipsoids nor prisms, then every limit of such solutions modulo linear maps is again one of them or a parallelepiped (`targets/projection-fixed-points-petty/AUDIT.md`). The preprint of Chen, Feng, Li, Xi and Xu on Petty's inequality for n = 3 does not classify the solutions; its proof of the inequality and of the case of equality was checked by two readers of this project, no gap found. Open: strictly convex solutions in ℝ³ without symmetry (also near parallelepipeds); d ≥ 4.
- 2026-12-22 (15:07 PT): status unchanged (STILL OPEN); further partial result of this project, every d ≥ 3: every solution of Π²K = cK that is close, in the Banach–Mazur distance, to a direct sum of solutions, at most one of which is a segment or has a segment as a direct summand, is up to a linear map a direct sum of solutions of the same dimensions; no regularity is assumed (for polytopes this follows from Weil's theorem). Example: near direct sums of planar bodies (no parallelograms), three-dimensional ellipsoids and at most two segments (`targets/projection-fixed-points-petty/AUDIT.md`, additions). Open: strictly convex solutions in ℝ³ without symmetry, also near parallelepipeds; for d ≥ 4, the classification, and the solutions near cubes of dimension at least 3 and near balls of dimension at least 4, also as summands.
- Our progress (verified, from `problems.yaml`): N108 — partial; see [sheet](problems/N108-fixed-points-of-the-projection-body-operator/problem.pdf), `targets/projection-body-fixed-points-3d/AUDIT.md`.

### P069-Q1: Is the pivotal condition necessary for two-weight boundedness of the Hilbert transform?
- Statement: if \(H_\mu:L^2(\mu)\to L^2(\nu)\) is bounded, must the pivotal condition \(\sum_\alpha P_{I_\alpha}(\chi_{I\setminus I_\alpha}\mu)^2\nu(I_\alpha)\le P\mu(I)\) (and its dual) hold?
- Status: SOLVED (negative).
- Evidence: Lacey–Sawyer–Uriarte-Tuero, "A two weight inequality for the Hilbert transform assuming an energy hypothesis", J. Funct. Anal. 263 (2012), DOI 10.1016/j.jfa.2012.04.019, arXiv:1001.4043: a counterexample shows that the pivotal condition is not necessary. The final characterization (next block) uses energy conditions instead. (Correction 2026-12-06, link check: this was earlier attributed to arXiv:1108.2319, which is a different paper by Lacey–Sawyer–Shen–Uriarte-Tuero and does not contain the counterexample.)
- Most recent confirmation of openness: n/a.
- Best known results now: complete characterization (P069-Q2).
- Searches done: OpenAlex citing P069 (89); zbMATH "two weight Hilbert transform" (161, the main items checked); WebSearch; 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed).

### P069-Q2: Two-weight T1 theorem for the Hilbert transform with no extra assumptions
- Statement: for arbitrary positive \(\mu,\nu\) on \(\mathbb R\), is \(H_\mu:L^2(\mu)\to L^2(\nu)\) bounded iff the two interval testing conditions and \(\sup_{z\in\mathbb C_+}P_\mu(z)P_\nu(z)<\infty\) hold?
- Status: SOLVED.
- Evidence:
  - Lacey–Sawyer–Shen–Uriarte-Tuero, Duke Math. J. 163 (2014) 2795–2820, doi 10.1215/00127094-2826690, and Lacey, Duke Math. J. 163 (2014) 2821–2840, doi 10.1215/00127094-2826799: the characterization for measures without common point masses.
  - Hytönen, "The two-weight inequality for the Hilbert transform with general measures", Proc. LMS 117 (2018) 483–526, doi 10.1112/plms.12136: general measures.
- Most recent confirmation of openness: n/a.
- Best known results now: complete.
- Searches done: as in P069-Q1; 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed).

### P069-Q3: A direct proof that \(A_2\) implies Helson–Szegő
- Statement: give a direct, constructive proof that \(w\in A_2\) implies \(\log w=u+Hv\) with \(u,v\in L^\infty\) and \(\|v\|_\infty<\pi/2\), without passing through \(L^2(w)\)-boundedness of \(H\).
- Status: SOLVED (preprint) (re-check of 2026-12-20; was UNCLEAR: a solution was claimed but unrefereed, and the question is methodological).
- Re-check of 2026-12-20 (`catalog/recheck/B.md`, then the independent second check `catalog/recheck/second_check_N044.md`): the whole preprint was read with no gap found. The direction A₂ ⇒ HS is Proposition 3.1; its key estimate |∫ f log w| ≤ M‖f‖₁ + (π/2+η)‖Hf‖₁ (Prop. 2.8) comes from an explicit superharmonic function, and no step uses a weighted norm inequality for H. Hahn–Banach then gives u, v with ‖v‖∞ ≤ α(Q_w) < π/2, π/2 − α ≍ 1/Q_w: direct and quantitative, not constructive. The circle-to-line transfer (Cayley map) is routine. Authors: three harmonic analysts with refereed work on weighted inequalities; no disclosure of automated tools; only v1, no citing work, comment or dispute. The verbatim source asks only for a direct proof ("no direct proof that (HMW) implies (HS)"); "constructive" in the statement above is the catalogue's paraphrase.
- Evidence: Grigoriadis–Paparizos–Psaromiligkos, "A direct proof of the equivalence of the \(A_2\) and the Helson–Szegő conditions", arXiv:2610.32922 (Oct 2026; zbMATH preprint record 903225469). They work on \(\mathbb T\), which is equivalent to \(\mathbb R\) by conformal invariance of the Poisson-\(A_2\) formulation. The argument uses a Bellman-type superharmonic function plus a Hahn–Banach step, so it is direct but not constructive.
- Most recent confirmation of openness: Garnett's 2017 slides posed it (found earlier in this check); the 2026 preprint is the only claim found.
- Best known results now: the claimed direct proof above.
- Searches done: zbMATH "Helson-Szego A2" (2); OpenAlex full text "Helson-Szegő condition" (18); WebSearch (A2 / Helson–Szegő / direct proof); 2026-12-06.
- Attack assessment: precision=vague; tractability=medium (check the preprint, or extract a constructive version); key difficulty=making the Hahn–Banach step explicit; suggested angle=referee the 2026 preprint before doing anything else.

### P071-Q2: Unbounded growth of a high Sobolev norm for SQG
- Statement: Is there smooth initial data for inviscid SQG for which some Sobolev norm $\|\theta(t)\|_{H^s}$ is unbounded on the maximal interval of existence, either by finite-time blow-up or by $\limsup_{t\to\infty}\|\theta(t)\|_{H^s}=\infty$?
- Status: SOLVED in this dichotomy form. A provably global smooth solution with unbounded growth is still not known.
- Evidence:
  - S. He, A. Kiselev, "Small scale creation for solutions of the SQG equation", Duke Math. J. 170 (2021) 1027–1041, DOI 10.1215/00127094-2020-0064, arXiv:1903.07485.
    - Thm 1.1: there is smooth periodic data with $\sup_{t\le T}\|\nabla^2\theta(t)\|_\infty\ge e^{\gamma T}$ for all $T$ while the solution exists. They note that they do not prove global regularity, and that solutions which blow up also satisfy the growth bound.
    - Since $H^s\subset C^2$ for $s>3$, $\|\theta\|_{H^s}$ is unbounded.
  - Drivas–Elgindi–Jeong, "Twisting in Hamiltonian flows and perfect fluids", Invent. Math. 238 (2024) 331–370, arXiv:2305.09582.
    - Thm 3.10 as published: data on $\mathbb T^2$ that are $L^2$-close to $\sin y$ (with some further conditions) either become singular in finite time or satisfy $\|\nabla\theta(t)\|_{L^1}\ge ct$, so every $H^s$ norm with $s\ge1$ is unbounded. Correction (2026-12-22): the published argument uses a general theorem on perturbed Hamiltonians that is false; the authors say so and give a counterexample in arXiv:2305.09582v3 (2 December 2026). Their corrected statement, Theorem A.9 there (not refereed), has the same alternative for suitable smooth data arbitrarily $L^2$-close to $\sin y$, not for all of them.
    - They write: "An open problem is to establish unbounded gradient growth in the SQG equation in finite or infinite time ... infinite growth for higher norms was established recently by He and Kiselev".
- Most recent confirmation of openness: not applicable (solved). The stricter version (a global smooth solution with infinite growth) is implicitly left open by He–Kiselev's remark that they do not prove global regularity, and it is entangled with the blow-up problem.
- Best known results now:
  - Exponential-in-time growth of $\|\nabla^2\theta\|_\infty$ (He–Kiselev) and linear growth of $\|\nabla\theta\|_{L^1}$ (Drivas–Elgindi–Jeong, corrected version), each "unless blow-up". Smooth data with finite-time blow-up exist by a preprint of December 2026 (see P046-Q2).
  - Arbitrarily large but finite growth (Kiselev–Nazarov 2012, the paper P071).
- Searches done (2026-12-06):
  - OpenAlex citing works: P071 (44), He–Kiselev (46).
  - arXiv `all:SQG AND all:"small scale formation"`: 1.
  - arXiv `all:"quasi-geostrophic" AND all:"infinite growth"`: 0.
  - OpenAlex fulltext "unbounded growth of Sobolev norms SQG": 0.
  - zbMATH "SQG small scale creation": 3.
  - WebSearch "SQG infinite in time growth of Sobolev norms smooth solution He Kiselev small scale creation unbounded": 5 links.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low for the residual; key difficulty=the residual requires proving global regularity of a growing solution; suggested angle=none.

### P073-Q1 / P137-Q2 / P137-Q9: Bonnesen–Klee uniqueness from maximal sections and projections in odd dimensions
- Statement: In R³ (more generally in odd dimensions d ≥ 3), are there two convex bodies K₁, K₂ that are not congruent (by a rigid motion or reflection) but have M_{K₁} ≡ M_{K₂} and P_{K₁} ≡ P_{K₂}? P137-Q9 also asks for A_{K₁} ≡ A_{K₂}.
- Status: STILL OPEN
- Evidence:
  - Even dimensions d ≥ 4: Nazarov–Ryabogin–Zvavitch (NRZ), Mathematika 59 (2013) 213–221, DOI 10.1112/S0025579312001027, arXiv:1112.3976, construct non-congruent bodies of revolution with equal A, M and P. In d = 2 the answer is classical (bodies of constant width).
  - Gardner's update V3.0 (Sep 2026), report on Problem 8.9: NRZ give "a strong negative answer to part (i) of this problem when n ≥ 4 is even". No odd-dimensional result is reported.
  - The overview in the BIRS 26w5574 report (2026) mentions the "Klee and Bonnesen problems", but it refers to the even-dimensional NRZ results.
  - MathOverflow question 70391 (2011, on constant maximal section functions in odd dimensions) has no resolution.
- Most recent confirmation of openness: ANRY survey (P137, 2023):
  - §6: "This answers negatively an old question of Bonnesen and Klee in even dimensions. The case of odd dimensions still remains open as far as we know."
  - §7: "We do not know the answer to any of these questions even in a small neighborhood of the unit ball."
- Best known results now: a negative answer in every even d ≥ 4 and in d = 2; nothing in odd d ≥ 3, even locally.
- Searches done (2026-12-06):
  - arXiv API: abs:Bonnesen (19, none relevant); abs:"maximal sections" AND abs:projections (6, only NRZ relevant); abs:"Klee" AND abs:"maximal sections" (0); abs:"non-uniqueness" AND abs:sections AND abs:projections (3, irrelevant); abs:"maximal section" AND abs:"convex body" (3); abs:"constant projections" AND abs:sections (1); abs:"Bonnesen" AND abs:"Fenchel" (0).
  - OpenAlex: works citing NRZ since 2022 (3, irrelevant); full-text "maximal sections" AND Bonnesen, 2024+ (2, irrelevant).
  - zbMATH: "Bonnesen maximal sections" (1, from 1997); "Bonnesen projections sections ball" (0).
  - WebSearch "Bonnesen problem maximal sections projections 2025 2026" (5 links: the ANRY survey, the Ryabogin–Yaskin–Zvavitch survey, NRZ, MathOverflow 70391, the BIRS 2026 report).
  - MathOverflow "Bonnesen" (17), "constant maximal section function" (31), "Klee sections" (6); the only relevant hit is 70391. MSE (7/36/3, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=NRZ's construction needs an even number of free moment parameters for a Borsuk–Ulam argument, and this parity fails in odd d;
  suggested angle=look for an equivariant-degree substitute for Borsuk–Ulam, using bodies of revolution with an extra reflection symmetry in R³.
- 2026-12-22 (02:51 PT): **answered by this project: uniqueness fails in every odd dimension** (sheet N109; `targets/constant-sections-projections/AUDIT.md`; two hostile audits and a blind reconstruction VALID). For d ≥ 3, d ≠ 4, every C^∞ neighbourhood of the unit ball contains two non-congruent convex bodies of revolution with C^∞ boundaries of positive curvature, M_{K₁} ≡ M_{K₂} and P_{K₁} ≡ P_{K₂}. The literature status is unchanged (STILL OPEN for odd d; known are d = 2 and all even d ≥ 4). Added to the known results: D. Ryabogin, V. Yaskin, Proc. Amer. Math. Soc. 141 (2013), 2869–2874, Cor. 2.3 (non-congruent bodies with equal A and P in every dimension). Gardner's update V3.0 lists Problem 8.9(i) as solved, in the sense of even n. Still open: the stronger version (P137-Q9) with A_{K₁} ≡ A_{K₂} in addition, for odd d.
- 2026-12-22 (03:33 PT): **complements** (sheet N109; `targets/bonnesen-complements/AUDIT.md`; hostile audit and blind reconstruction VALID). (1) A body of revolution with a real-analytic boundary of positive curvature is determined by M_K and P_K, up to isometries, among all bodies with such boundaries. (2) The stronger version (P137-Q9), odd d: two bodies of revolution near the ball with equal A_K, M_K and P_K satisfy K₂ = ±K₁ if the difference and the sum of the odd parts of their support functions satisfy ‖·‖_{C^k} ≤ C_k‖·‖_{C⁰} for all k; the neighbourhood of the ball depends on the C_k. In general the stronger version stays open. (3) The negative answer holds for maximal k-dimensional sections and projections on k-dimensional subspaces, 1 ≤ k ≤ d−1, d ≥ 3 (for odd k ≥ 3 a direct consequence of NRZ). Literature status unchanged.
- Our progress (verified, from `problems.yaml`): N109 — answered (disproved); see [sheet](problems/N109-bonnesen-klee-uniqueness-from-maximal-sections-a/problem.pdf), `targets/constant-sections-projections/AUDIT.md`.

### P073-Q2 / P137-Q1: constant maximal sections together with constant projections
- Statement: Is there a convex body K ⊂ R^d (d ≥ 3, in particular d = 3) that is not a Euclidean ball but has M_K ≡ c₁ and P_K ≡ c₂ on S^{d−1}? Necessarily c₁ < c₂.
- Status: STILL OPEN
- Evidence:
  - c₁ = c₂ forces a ball. Ryabogin–Yaskin–Zvavitch's survey "Harmonic analysis and uniqueness questions in convex geometry" attributes this argument to Nazarov.
  - Each condition alone has non-ball solutions: non-ball bodies with constant M_K exist in all d ≥ 3 (NRZ; Gardner's update, Problem 8.8 report), and so do bodies of constant brightness (Blaschke).
  - Nothing new was found for 2023–2026.
- Most recent confirmation of openness:
  - ANRY 2023 survey, Problem 1: "Does there exist a convex body K ⊂ R³ for which all maximal sections and all projections have the same area … but which is not a ball?", followed by "We do not know the answer to any of these questions even in a small neighborhood of the unit ball."
  - NRZ 2013: "in any dimension d ≥ 3, it is not even known whether the conditions M_K ≡ c₁, P_K ≡ c₂ are incompatible for c₁ < c₂."
- Best known results now: c₁ = c₂ ⇒ ball; each condition separately has non-ball solutions.
- Searches done (2026-12-06): the same as in the P073-Q1 block. MathOverflow 70391 and MathOverflow 450310 (2023, about the perimeter analogue; no answer there, but see the last line of this block) are not relevant.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=at the ball, both linearizations (Radon and cosine transforms) vanish on odd perturbations, so the problem is decided at second order;
  suggested angle=a second-order (Lyapunov–Schmidt) analysis of odd perturbations of the ball in R³, starting with bodies of revolution.
- 2026-12-22 (03:10 PT): credit on sheet N110; status unchanged. MathOverflow 450310 (perimeters instead of areas) has a claimed negative answer: Z. He, "What maximal section perimeters fail to determine", version 1.0, 7 December 2026, DOI 10.5281/zenodo.24913750 (record removed; text WRS-P004127), unrefereed, not checked, Theorem 1: arbitrarily close to the ball of ℝ³ there are smooth strictly convex bodies, not balls, whose largest perimeter among parallel sections is 2π in every direction.
- 2026-12-22 (09:19 PT): status unchanged (STILL OPEN); own partial result on sheet N110, Part A (`targets/ball-chords-brightness/AUDIT.md`). With the sections through one fixed interior point (A_K) in place of the maximal sections the answer is yes: A_K and P_K constant force a ball for 3 ≤ d ≤ 6, and for d ≥ 7 under an additional condition; in ℝ³ chords of constant length through a point and P_K constant force a ball. The last statement answers Question 13 (Gardner) of the survey of Ryabogin, Yaskin and Zvavitch (2013). None of this concerns M_K: existence of a body with M_K ≡ c₁ < c₂ ≡ P_K stays open in every dimension, also near the ball. Credit added on the sheet: for c₁ = c₂ in ℝ³ already T. Bonnesen, Math. Ann. 95 (1926), p. 271.
- 2026-12-22 (10:44 PT): status unchanged (STILL OPEN); own partial result on sheet N110, Part B, item (iv) (`targets/maximal-sections-projections/AUDIT.md`). In ℝ⁴ there are smooth convex bodies of revolution, not balls, arbitrarily close to the ball, with P_K ≡ c₂ for all directions and M_K = c₁ < c₂ for all directions outside a set of arbitrarily small measure. For bodies of revolution M_K = P_K at the poles and on the equator, so they are not counterexamples. Nothing of this kind is proved for ℝ³. Method: Theorem 3 of Nazarov–Ryabogin–Zvavitch (2013) and invariant curves of a plane map; related method for sections tangent to a ball in ℝ⁴: J. Haddad, D. Ryabogin, arXiv:2605.00299 (2026).
- 2026-12-22 (13:10 PT): status unchanged (STILL OPEN); the own partial result of 10:44 is extended from ℝ⁴ to every dimension d ≥ 3, in particular to ℝ³, the main case (sheet N110, Part B, item (iv); `targets/maximal-sections-projections/AUDIT.md`, Part II; two reports, each with a hostile audit and a blind reconstruction, all VALID). For every axis e there are smooth convex bodies of revolution, not balls, arbitrarily close to the ball, with P_K ≡ c₂ for all directions and M_K = c₁ < c₂ for all directions outside a set of positive but arbitrarily small measure, for every c₁ < c₂ close enough to c₂; for 3 ≤ d ≤ 6 the good directions are {a₀ ≤ |⟨u,e⟩| ≤ a₁} with arbitrary 0 < a₀ < a₁ < 1. The same for sections and projections of every dimension k, 2 ≤ k < n, in ℝⁿ. So the sentence "Nothing of this kind is proved for ℝ³" of 10:44 is superseded. The bodies are bodies of revolution, for which M_K = P_K at the poles and on the equator, so they are not counterexamples. Open: the question itself in every dimension, also near the ball. Method: second-order equation at the ball, difference equation with a small step, Nash–Moser theorem of X. Saint Raymond (1989). Searches of 22 December 2026: no earlier statement on both conditions for a part of the directions. The report of the Banff workshop 26w5574 (2026) lists "the Klee and Bonnesen problems" among resolved problems without a reference (as far as we can tell the theorems of Nazarov, Ryabogin and Zvavitch); Gardner's update of 14 September 2026, Problem 8.9: "Parts (ii) and (iii) appear to be open", and part (ii) is this question.
- 2026-12-22 (13:14 PT): status unchanged (STILL OPEN); own partial results on sheet N110, Part B, items (v), (vi) (`targets/maximal-sections-cartan/AUDIT.md`; three reports, each with a hostile audit and a blind reconstruction, all VALID). (v): a convex body in ℝ^d, d ≥ 3, with M_K and P_K constant and with a symmetry group that has an orbit of codimension ≤ 1 in the sphere S^{d−1} is a ball, without further assumptions for d ∉ {5, 14, 26}, and for d = 5, 14, 26 if it is close to the ball in the Hausdorff metric; no smoothness is assumed. New are the groups SO(3), SU(3), Sp(3), F₄ acting on the traceless Hermitian 3×3 matrices (d = 5, 8, 14, 26; Cartan's isoparametric cubics); the other groups of this kind give centrally symmetric bodies, bodies of revolution or balls. (vi): in ℝ⁸ an SU(3)-invariant convex body with P_K − M_K constant near {det u = 0} is a ball; no closeness is assumed. Method: divergence theorem for λ_max − λ_min, which is linear on the Weyl chambers; it gives one linear relation between P_K and the central sections A_K. Nothing new for ℝ³ (there such bodies are bodies of revolution) and nothing for bodies without symmetry. Open for these classes: bodies far from the ball in dimensions 5, 14, 26. Searches of 22 December 2026: no text on sections together with projections for bodies with isoparametric symmetry.
- 2026-12-22 (14:20 PT): status unchanged (STILL OPEN); the own partial results of 13:14 are extended (sheet N110, Part B, items (v), (vi); `targets/maximal-sections-cartan/AUDIT.md`, Part II; two further reports, each with a hostile audit and a blind reconstruction, all VALID). A convex body in ℝ^d, d ≥ 3, with M_K and P_K constant and with a symmetry group that has an orbit of codimension ≤ 1 in the sphere is a ball for every d ≠ 5, without closeness to a ball and without smoothness; so the exceptional dimensions 14 and 26 of 13:14 are removed. For d = 5 this is known only near the ball. (vi): in ℝ¹⁴ an Sp(3)-invariant convex body with P_K − M_K constant near {tr u³ = 0} is a ball, and in ℝ²⁶ an F₄-invariant convex body with P_K − M_K constant near {tr u³ = 0}. The proof for ℝ²⁶ uses exact computer algebra (done three times, with different programs). Open in this class: SO(3)-invariant bodies in ℝ⁵ far from the ball. Nothing new for ℝ³ and nothing for bodies without symmetry. Credit: law of the eigenvalues of a compression for all symmetric cones, P. Sawyer, Trans. Amer. Math. Soc. 349 (1997), 3569–3584.
- Our progress (verified, from `problems.yaml`): N110 — partial; see [sheet](problems/N110-constant-maximal-sections-together-with-constant/problem.pdf), `targets/ball-chords-brightness/AUDIT.md`.

### P075-Q1 / P092-Q1: Unboundedness of the \(s\)-Riesz transform of \(s\)-dimensional measures for non-integer \(s\in(1,d-1)\)
- Statement: for \(d\ge3\), \(s\in(1,d-1)\setminus\mathbb Z\) and a finite \(\mu\ne0\) with \(\mathcal H^s(\operatorname{supp}\mu)<\infty\), is \(R^s_\mu\) necessarily unbounded on \(L^2(\mu)\), equivalently \(\|R^s\mu\|_{L^\infty(m_d)}=\infty\)?
- How each formulation differs: none in substance. P075-Q1 is phrased via \(\|R\mu\|_{L^\infty(m_d)}\); P092-Q1 via \(L^2(\mu)\)-boundedness under the growth \(\mu(B(x,r))\le\Lambda r^s\) ("property (†)").
- Status: STILL OPEN.
- Evidence:
  - \(s\in(0,1)\): Prat (IMRN 2004), also via MPV.
  - \(s\in(d-1,d)\): Eiderman–Nazarov–Volberg (P075, \(d=2\), J. Anal. Math. 2014); general \(d\) by Jaye–Nazarov (no nonzero reflectionless measures) and JNRT.
  - Positive lower density, any non-integer \(s\): Vihtilä.
- Most recent confirmation of openness:
  - Jaye–Nazarov II, JEMS 21 (2019), doi 10.4171/jems/844, arXiv:1507.08329: "For \(s\in(1,d-1)\) with \(s\notin\mathbb Z\) even showing that this qualitative property holds remains an open problem."
  - Eiderman–Nazarov (Operator Theory volume, 2018, doi 10.1007/978-3-319-59078-3_12, arXiv:1701.04500): "The obstacle for extension of this result to all noninteger \(s\) between \(1\) and \(d-1\) is the lack of the maximum principle."
  - Prat–Tolsa, Ann. Acad. Sci. Fenn. Math. 40 (2015): "(1.2) remains open for non-integer values \(s\in(1,d-1)\)."
  - No progress found 2019–2026.
- Best known results now: only the ranges \((0,1)\) and \((d-1,d)\).
- Searches done: OpenAlex citing P075 (37) and P092 (2); arXiv and zbMATH as in the MPV block; WebSearch "s-Riesz transform unbounded s-dimensional measure non-integer 1<s<d-1 open problem 2024 2025 2026 …"; 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=the reduction to totally lower-irregular measures needs a maximum principle for \(R^*\) of vector measures; suggested angle=go through the Jaye–Nazarov reduction to P104-Q1(a), i.e. no nonzero reflectionless measures.
- 2026-12-22, 00:09 PT: literature status unchanged (STILL OPEN). **Result of this project** (same records as P053-Q1): both forms are true for all non-integer \(s\) if \(d\le11\), and for \(\min(s,d-s)\le s_d\) if \(d\ge12\). Open: \(d\ge12\), \(s_d<s<d-s_d\).
- 2026-12-22, 04:38 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as P053-Q1): both forms are true in the range of the last line of P053-Q1. Open: \(d\ge51\), \(s>13\), \(d-s>3\) (some of these pairs are also settled).
- 2026-12-22, 06:50 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as the last line of P053-Q1): both forms are true for all non-integer \(s\in(1,d-1)\) if \(d\le51\), and in every dimension for \(s\le13\) and for \(d-s\le13\) (and for some further pairs). Open: \(d\ge52\), \(s>13\), \(d-s>13\) (some of these pairs are also settled).
- 2026-12-22, 09:29 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as the last line of P053-Q1): both forms are true for all non-integer \(s\in(1,d-1)\) if \(d\le57\), and in every dimension for \(s\le14\) and for \(d-s\le14\) (and for some further pairs). Open: \(d\ge58\), \(s>14\), \(d-s>14\) (some of these pairs are also settled).
- Our progress (verified, from `problems.yaml`): N045 — partial; see [sheet](problems/N045-unboundedness-of-the-s-riesz-transform-of-s-dime/problem.pdf), `targets/riesz-null-forms-integer/AUDIT.md`.

### P077-Q2: can one bump only one weight?
- Statement: Is there a Young function Φ (for example with ∫^∞ dt/Φ < ∞) such that sup_I ⟨w⟩_I ‖v‖_{L^Φ(I)} < ∞ implies that M_{v^{1/2}} T M_{w^{1/2}} is bounded on L² for every CZO T?
- Status: SOLVED (negative answer), since 2026-12-22; it was in print before the question. D. Cruz-Uribe, C. Pérez, Math. Res. Lett. 6 (1999), 417–427, Section 4, example due to Muckenhoupt: with M_* = M_{L log L} and u(x) = 1/(x log x log log x) on [e^e, ∞), the Hilbert transform is unbounded from L²(M_*u) to L²(u); by duality this is the question with w = u, v = 1/M_*u, for every Φ. Found by `catalog/recheck/forward_audit_13.md`, read and confirmed a second time. Earlier: STILL OPEN. The example below is ours (elementary, simpler; targets/mini-observations).
- Evidence (my own example; check it):
  - Take w = 1_[0,1] and v = 1 + |x| on ℝ.
    - If I meets [0,1] and |I| ≤ 1, then I ⊂ [−1,2], so ⟨w⟩_I ‖v‖_{L^∞(I)} ≤ 3.
    - If |I| > 1, then ⟨w⟩_I ≤ 1/|I| and sup_I v ≤ |I| + 2, so the product is ≤ 3.
    - Hence the condition holds with constant 3 for every Φ, since ‖v‖_{L^Φ(I)} ≤ ‖v‖_{L^∞(I)} for normalized Φ.
    - For f = 1_[0,1], H(w^{1/2} f)(x) = π^{-1} log|x/(x−1)| ~ 1/(πx) as |x| → ∞, so ∫ v |H(w^{1/2} f)|² = ∞.
  - Localized version, ruling out tails as the only cause: w = 1_[0,δ] and v = (|x| + δ)/δ on [−1,1] (0 elsewhere). The condition stays ≤ 3, while ‖M_{v^{1/2}} H M_{w^{1/2}}‖² ≳ log(1/δ). Gluing far-apart copies with δ_k → 0 (gaps growing fast enough, e.g. ≫ δ_k^{-2}) gives a single pair with locally integrable weights.
  - Weak type L² → L^{2,∞} does hold under this condition (P087, Theorem 3.2). In the first example, λ² v{|H(w^{1/2}f)| > λ} stays bounded.
- Most recent confirmation of openness: none found. No paper states the question as open after 2013; the field moved to the separated (two one-sided conditions) version (P087-Q1).
- Best known results now: a single one-sided bump gives weak type but not strong type, even for the Hilbert transform and with the L^∞ bump.
- Searches done: citing works of P077 (36) and of P087 (7), all titles scanned; OpenAlex "separated bump conjecture" (11559); zbMATH "separated bump*" (56); WebSearch "site:mathoverflow.net two weight Hilbert transform bump condition one weight" (5, none relevant). 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (answered); key difficulty=none; suggested angle=none.

### P077-Q3: how can one bump general (non-absolutely-continuous) measures?
- Statement: For arbitrary Radon measures μ, ν, find a "bump"-type strengthening of the two-weight A_2 condition that guarantees L²(μ) → L²(ν) boundedness of all CZOs T_μ.
- Status: PARTIALLY SOLVED (bumps for arbitrary measures, sparse operators), since 2026-12-21, and answered by this project in the form of the restatement on the sheet; see the last line of this block. Earlier: UNCLEAR (vague).
- Evidence: no paper proposes Orlicz- or entropy-type bumps for singular measures. Entropy bumps (Treil–Volberg, Adv. Math. 301 (2016) 499–548) still use densities. For general measures the available sufficient conditions are of other kinds:
  - pivotal conditions: F. Nazarov, S. Treil and A. Volberg, "Two weight estimate for the Hilbert transform and corona decomposition for non-doubling measures", arXiv:1003.1596;
  - energy and testing conditions (LSSUT 2014; Hytönen 2018).
- Most recent confirmation of openness: none found.
- Best known results now: pivotal/energy-type sufficient conditions for H; no bump theory for singular measures.
- Searches done: OpenAlex "bump conditions general measures two weight singular integral non absolutely continuous" (1287, top 25 scanned), "two weight inequality Riesz transforms characterization general measures open problem" (2195, top 25 scanned); citing works of P077 (36). 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=no notion of "bump" for singular measures is fixed; suggested angle=none.
- 2026-12-21: UNCLEAR → **PARTIALLY SOLVED in the literature; solved by this project in the form of the precise restatement** (sheet N019, `targets/bumps-for-measures/AUDIT.md`; hostile audit and blind reconstruction VALID). The sentence above that no paper proposes bumps for singular measures was wrong: bumps that are functions of the averages σ(Q)/|Q| are in R. Rahm, S. Spencer, Israel J. Math. 223 (2018), Theorem 1.2 (weights, sparse operators), A. K. Lerner, Proc. AMS 150 (2022), Theorem 4.1 (weights, all Calderón–Zygmund operators), and R. Rahm, Analysis Math. 49 (2023), Theorem 1.3 ("general measures", sparse operators, p < q). New statements of this project, a short combination of published results: for arbitrary measures, sup_Q⟨μ⟩_Q⟨ν⟩_Q(1+|log⟨μ⟩_Q|+|log⟨ν⟩_Q|)^{1+ε} < ∞ for one ε > 0 implies T_μ: L²(μ) → L²(ν) for all Calderón–Zygmund operators (false for ε = 0), and a second condition also contains the Orlicz bumps of the source. The source fixes no notion of bump, so "solved" refers to the restatement.
- 2026-12-22, 16:00 PT: the label of this project's result is now **partial** (status panel, 3 of 3 votes; no theorem changed). The source asks an open-ended question and fixes no notion of bump; the restatement was ours and is not demanding. Missing: a bump, computed from one measure on one cube, whose condition is sufficient and also necessary for all Calderón–Zygmund operators, or a proof that there is none. Literature status unchanged.
- Our progress (verified, from `problems.yaml`): N019 — partial; see [sheet](problems/N019-how-can-one-bump-general-non-absolutely-continuo/problem.pdf), `targets/bumps-for-measures/AUDIT.md`.

### P082-Q1 / P110-Q1: David–Semmes problem in codimension > 1 (AD-regular case)
- Statement: for integers \(2\le n\le d-2\), is every \(n\)-AD-regular \(\mu\) on \(\mathbb R^d\) with \(L^2(\mu)\)-bounded \(n\)-Riesz transform uniformly \(n\)-rectifiable?
- How each formulation differs: P082-Q1 asks for uniform rectifiability. P110-Q1 asks for the \(\beta^2\)-Carleson condition \(\int_Q\int_0^{\ell(Q)}\beta_{\mu|Q}(B(x,r))^2\frac{dr}{r}d\mu\le C\mu(Q)\). These are equivalent for AD-regular measures (David–Semmes), so it is the same problem.
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved; unrefereed; the main theorem is formally verified in Lean).
- Evidence:
  - Unrefereed preprint, "Riesz transforms and uniform rectifiability in higher codimension". Preprint dated 2026-09-24, released 2026-10-06, DOI 10.83295/x64v-efgw; [public code repository], `preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf`.
  - Theorem 1.3: "Let \(d\ge4\) and \(2\le n\le d-2\) be integers. Let \(\mu\) be an \(n\)-Ahlfors–David regular Radon measure on \(\mathbb R^d\) satisfying (1.2). Then \(\mu\) is uniformly \(n\)-rectifiable … Its constants \(\theta\) and \(M\) can be chosen in terms of \(d,n,C_{AD}\) and \(C_R\) alone."
    - (1.2) is a uniform \(L^2(\mu)\) bound for all hard truncations.
    - Uniform rectifiability is in the big-pieces-of-Lipschitz-images-of-\(n\)-balls sense.
  - Lean formalization:
    - Statement `lean/ComparatorChallenges/RieszQuantitative.lean`; proof module `OAI.RieszRectifiability.quantitative_higher_codimension_riesz_rectifiability` (about 824 files, 65.6k lines).
    - Third-party comparator run of 2026-10-26 "accepted" ([public website], family 081). That page warns: "Nobody has checked whether the Lean statements say what the paper claims."
    - I checked the Lean statement myself and it is faithful: kernel \((x-y)/|x-y|^{n+1}\); truncations over \(\{\varepsilon<|x-y|\}\); AD-regularity with constant \(C_{AD}\) on admissible radii; uniform \(L^2\) truncation bound \(C_R\); conclusion "\(\exists\theta>0,M\): every ball \(B(x,r)\), \(x\in\operatorname{supp}\mu\), contains \(\ge\theta r^n\) mass of an \(M\)-Lipschitz image of an \(n\)-ball".
    - I did not rebuild the Lean project of that preprint (about 1 GB, 15 external dependencies).
  - Reception:
    - Hoffman–Jaye, arXiv:2510.26934 (revised 2026): "a recent preprint … claims a positive resolution".
    - Hoffman–Hyde–Mourgoglou, arXiv:2610.42142 (Oct 2026): "unrefereed 2026 claims a solution to the remaining cases \(2\le n\le d-2\)".
    - vibemathed.com: "No independent mathematician has checked this yet."
  - Just before the claim, both Tolsa arXiv:2509.26547 (Sept 2025: "For other values of \(n\), this is still an open problem") and Tolsa ICM 2026 (July 2026: "The David-Semmes problem is still open when \(n\) is an integer such that \(1<n<d-1\)") listed it as open.
- Most recent confirmation of openness: n/a (claimed solved); refereed status pending.
- Best known results now: the full range is claimed. Refereed results: \(n=1\) (Mattila–Melnikov–Verdera 1996), \(n=d-1\) (Nazarov–Tolsa–Volberg, Acta Math. 2014), and for all \(n\) under variation hypotheses (Mas–Tolsa).
- Searches done: OpenAlex citing P082 (148) and P110 (9); OpenAlex full text "David-Semmes problem" (24); arXiv `all:"David-Semmes" AND abs:Riesz` (3), `abs:"Riesz transform" AND abs:codimension` (4); zbMATH "Riesz transform uniform rectifiability codimension" (5) and "BAUPP BWGL" (1); WebSearch (including MathOverflow phrasing); a public code repository; WebFetch of the mathcommunity page; 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed modulo refereeing); key difficulty=none left for the project; suggested angle=if useful, audit how the an unrefereed 2026 preprint proof bypasses the maximum principle (relevant to P082-Q2 and P086-Q1).
- 2026-12-21: **SOLVED (preprint).** "Riesz transforms and uniform rectifiability in higher codimension", dated 24 Sep 2026, released 6 Oct 2026, DOI 10.83295/x64v-efgw (56 pp.; unrefereed; no human author is named; automated assistance disclosed by the authors), Theorem 1.3: for \(d\ge4\) and \(2\le n\le d-2\), an \(n\)-AD-regular \(\mu\) with uniformly bounded hard truncations of the \(n\)-Riesz transform on \(L^2(\mu)\) is uniformly \(n\)-rectifiable, with constants depending only on \(d,n,C_{AD},C_R\). The complete proof was read line by line by two readers of this project, independently of each other; no gap (`catalog/recheck/deep_check_N046_A.md`, `catalog/recheck/deep_check_N046_B.md`). The status does not rest on the formalization. Not covered: measures without lower regularity (P086-Q1, P049-Q1). No objection known.
- 2026-12-22, 09:29 PT: status unchanged (SOLVED (preprint), all pairs). Own addition on the sheet: an independent proof by a different method (a sum of non-negative square functions) for all pairs with \(d\le59\), and in every dimension for \(n\le14\) and for \(n\ge d-14\) (hostile audits and blind reconstructions VALID; `targets/riesz-square-function/AUDIT.md`, `targets/riesz-null-forms-integer/AUDIT.md`). It does not use the preprint.

### P082-Q2 / P083-Q3 / P118-Q1: Maximum principle for Riesz transforms below codimension 1
- Statement: common core. Is there \(C=C(d,s)\) with \(\sup_{\mathbb R^d}|R^s\mu|\le C\sup_{\operatorname{supp}\mu}|R^s\mu|\) for positive \(\mu\) with continuous compactly supported density and \(1\le s<d-1\)? More broadly: is there any substitute usable in the ENV/NToV scheme?
- How each formulation differs:
  - P118-Q1: exactly the positive-density inequality for \(1\le s<d-1\), integer or not.
  - P083-Q3: an analogue for \(s<d-1\) of Prop. `maxp`, i.e. the maximum of \(V(R\omega)+R^*(g\omega)\) is attained on \(\operatorname{supp}\omega\), even in a weak form with a constant.
  - P082-Q2: an analogue, for \(n\)-Riesz transforms in \(\mathbb R^d\) with \(n\le d-2\), of the codimension-1 principle for \(R^*(\psi m)\) with a vector field \(\psi\) (a signed setting).
  - Eiderman–Nazarov show the signed version fails (\(d=5\), \(s=2\)) and the componentwise version fails for \(0<s<d-1\). So P082-Q2 and P083-Q3 must be read as asking for some usable substitute.
- Status: STILL OPEN (all three).
- Evidence: Eiderman–Nazarov, "On the maximum principle for the Riesz transform", Operator Theory volume (2018), doi 10.1007/978-3-319-59078-3_12, arXiv:1701.04500. It proves the inequality for \(0<s<1\), and for radial \(\mu\) for all \(s\), and gives the counterexamples above. OpenAlex lists 0 citing works for P118 (both versions).
- Most recent confirmation of openness:
  - Tolsa ICM 2026: "The main obstacle to answer this question by the same techniques as in [NToV] is the absence of a suitable maximum principle for functions of the form \(\mathcal R^n\eta\) for \(n<d-1\)."
  - Eiderman–Nazarov: "This relation was known for \(d-1\le s<d\), and is still an open problem in the general case."
  - For P082-Q2's motivation only (David–Semmes), the unrefereed 2026 preprint claims a bypass.
- Best known results now: \(0<s<1\), radial measures, and \(s\ge d-1\).
- Searches done: OpenAlex citing P118 (0 + 0) and P083 (10); OpenAlex full text "maximum principle for the Riesz transform" (3); arXiv `abs:"maximum principle" AND abs:"Riesz transform"` (2), `abs:"Riesz transforms" AND abs:"maximum principle"` (2); zbMATH "maximum principle Riesz transform" (13, only Eiderman–Nazarov relevant); WebSearch (maximum principle / Riesz transform / open); 2026-12-06.
- Attack assessment: precision=precise for P118-Q1, semi for P082-Q2 and P083-Q3; tractability=medium for P118-Q1 (numerical counterexample search or special classes), low for the others; key difficulty=for \(s<d-1\), \(R^s\mu\) is not the gradient of a potential with a comparison principle; suggested angle=first search numerically for counterexamples in \(d=3\), \(s\in[1,2)\) (densities on shells and annuli), then try superharmonic majorants as in the radial proof.
- 2026-12-21: status unchanged (STILL OPEN). P082-Q1 is solved (preprint) without a maximum principle, for AD-regular measures; this does not concern the maximum principle itself. A substitute is still missing for measures with vanishing lower density (P086-Q1, P075-Q1).
- 2026-12-22, 04:51 PT: status unchanged (STILL OPEN). **P118-Q1 proved for \(1<s<4/3\) in every dimension \(d\ge3\), and for \(4/3\le s<4/3+\eta_d\) with a non-explicit \(\eta_d>0\), by this project** (two hostile audits and blind reconstruction VALID; `targets/reflectionless-square-function/AUDIT.md`; sheet N047). The proof is the compactness argument of Eiderman–Nazarov (2018) together with the new theorem on P104-Q1(a). Open: \(s=1\) and \(s\in[4/3+\eta_d,d-1)\). The wider questions P082-Q2 and P083-Q3 are not touched.
- Our progress (verified, from `problems.yaml`): N047 — partial; see [sheet](problems/N047-maximum-principle-for-riesz-transforms-below-cod/problem.pdf), `targets/reflectionless-square-function/AUDIT.md`.

### P083-Q2: Power-type instead of logarithmic dependence on the number of large-density scales
- Statement: for \(s\in(d-1,d)\) and finite \(\mu\) with \(\|R^s\mu\|_{L^\infty(m_d)}\le1\), is \(\mu\{x:\mathcal L(E(x,\Delta))>T\}\le C(\Delta)T^{-\kappa}\mu(\mathbb R^d)\) for some \(\kappa>0\)? Here \(E(x,\Delta)=\{r:\mu(B(x,r))>\Delta r^s\}\) and \(\mathcal L=dr/r\).
- Status: SOLVED (yes, with \(\kappa=1\) and \(C(\Delta)\lesssim\Delta^{-2}\)). This is an immediate corollary of JNRT that no paper states explicitly.
- Evidence:
  - JNRT, Mem. AMS 266 (2020), arXiv:1602.02821, Theorem 4.1. Let \(s\in(d-1,d)\) and let \(\mu\) be finite with growth. If \(|\langle\mathcal R(f\mu),1\rangle_\mu|\le\|f\|_{L^2(\mu)}\sqrt{\mu(\mathbb R^d)}\) for all mean-zero \(f\in\operatorname{Lip}_0\), then \(\sum_{Q\in\mathcal D}D_\mu(Q)^2\mu(Q)\le C\mu(\mathbb R^d)\) "where \(C>0\) depends only on \(s\) and \(d\)".
  - From \(\|R\mu\|_{L^\infty}\le1\), standard arguments give:
    - the growth bound \(\mu(B(x,r))\le Cr^s\);
    - \(\sup_\varepsilon\|R_\varepsilon\mu\|_{L^\infty(\mu)}\le C\), by comparing \(R_\varepsilon\mu(x)\) with the average of \(R\mu\) over \(B(x,\varepsilon)\);
    - by antisymmetry, \(|\langle R(f\mu),1\rangle_\mu|\le C\|f\|_{L^1(\mu)}\le C\|f\|_{L^2(\mu)}\sqrt{\mu(\mathbb R^d)}\).
  - Hence \(\int\mathcal W^\mu\,d\mu\le C(s,d)\mu(\mathbb R^d)\), with the dyadic and continuous Wolff energies comparable. Since \(\mathcal W^\mu(x)\ge\Delta^2\mathcal L(E(x,\Delta))\), Chebyshev gives \(\mu\{\mathcal L(E(x,\Delta))>T\}\le C\Delta^{-2}T^{-1}\mu(\mathbb R^d)\). The catalogue entry already notes that the conjectured bound (1.3) would give exactly this.
  - What remains is the same bound for \(s\in(1,d-1)\setminus\mathbb Z\), which is part of the MPV block; there even the logarithmic version is unknown.
- Most recent confirmation of openness: n/a.
- Best known results now: \(\kappa=1\) for \(s\in(d-1,d)\).
- Searches done: OpenAlex citing P083 (10); P111 source grep (`/workspace/data/src/P111/main.tex`, Theorem `thm`, line about 445); 2026-12-06.
- Attack assessment: precision=semi; tractability=n/a (closed).

### P085-Q1: Hofmann's local Tb problem without buffering, super-duality range
- Statement: for a CZO on \(\mathbb R^d\) with accretive systems \(b^1_Q\in L^p\), \(b^2_Q\in L^q\), \(1/p+1/q>1\), supported in \(Q\), and unbuffered testing \((\fint_Q|Tb^1_Q|^{q'})^{1/q'}\lesssim1\), \((\fint_Q|T^*b^2_Q|^{p'})^{1/p'}\lesssim1\), is \(T\) bounded on \(L^2\)?
- Status: PARTIALLY SOLVED.
- Evidence:
  - Buffered testing (on \(2Q\)), full range: Hytönen–Nazarov (P085, Adv. Math. 2020).
  - Unbuffered, beyond duality for \(1/p+1/q<1+1/(n\max\{p,q\})\): Martikainen–Mourgoglou–Tolsa, "Improved Cotlar's inequality in the context of local Tb theorems", JFA 274 (2018), doi 10.1016/j.jfa.2017.12.013.
  - Merlo–Mourgoglou–Puliatti, arXiv:2610.40135 (Oct 2026), extend this to general kernels and metric measure spaces and prove the maximal-truncation version for all \(p,q\).
  - The fixed-truncation unbuffered theorem in the full range \(1/p+1/q>1\) remains open.
- Most recent confirmation of openness: Merlo–Mourgoglou–Puliatti (2026): "We do not know whether the unbuffered fixed-truncation theorem holds in this generality for the full range \(1<p,q\le\infty\)."
- Best known results now: the range \(1/p+1/q<1+1/(n\max\{p,q\})\) for unbuffered fixed truncations; all \(p,q\) for buffered or maximal-truncation testing.
- Searches done: OpenAlex citing P085 (22; 2023–2026 items opened); OpenAlex full text "local Tb theorem" (65); zbMATH "local Tb theorem" (56); WebSearch (unbuffered local Tb / Hofmann / full range); 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=controlling \(Tb_Q\) near \(\partial Q\) without the buffer and without maximal truncations; suggested angle=improve the Cotlar-type inequality of MMT18.
- 2026-12-21: status unchanged (PARTIALLY SOLVED), but **solved for \(d=1\) and \(d=2\) by this project (verified; sheet N049, `targets/local-tb-unbuffered/AUDIT.md`).** Unbuffered accretive systems (kernel bounded qualitatively, as in P085) suffice for all \(p,q\in(1,\infty)\) if \(d\le2\), and for \(1/p+1/q\le d/(d-1)\) if \(d\ge3\). A cut-off that is constant where \(b_Q\) is concentrated makes the test functions buffered; then Theorem 2.10 of P085 (arXiv version 2) applies. No earlier result in this range was found (searches of 21 December 2026). Open: \(d\ge3\) and \(1/p+1/q>d/(d-1)\).
- 2026-12-22: literature status unchanged; **solved by this project** (verified; sheet N049, `targets/local-tb-unbuffered/AUDIT.md`): for \(d\ge3\) and \(1/p+1/q>d/(d-1)\) the unbuffered theorem is false; there is a counterexample with uniform constants and norms that tend to infinity, and one with a single operator. So the buffer is not needed if \(d\le2\), and for \(d\ge3\) it can be dropped exactly for \(1/p+1/q\le d/(d-1)\). Not covered: the same test functions for all truncations at once (the formulation of the papers of 2018 and 2026 quoted above), antisymmetric kernels.
- Our progress (verified, from `problems.yaml`): N049 — answered; see [sheet](problems/N049-hofmann-s-local-tb-problem-without-buffering-sup/problem.pdf), `targets/local-tb-unbuffered/AUDIT.md`.

### P086-Q1: Rectifiability from a bounded \(n\)-Riesz transform in codimension > 1, non-AD-regular version
- Statement: for integers \(1<n<d-1\) and \(E\subset\mathbb R^d\) with \(0<\mathcal H^n(E)<\infty\), does \(L^2(\mathcal H^n|_E)\)-boundedness of the \(n\)-Riesz transform imply that \(E\) is \(n\)-rectifiable?
- Status: STILL OPEN. Ingredient (a), David–Semmes for AD-regular measures, is now claimed; ingredient (b), the ENV-type unboundedness when the lower density vanishes a.e. in codimension > 1, is open.
- Evidence: the codimension-1 proof (P086 = Nazarov–Tolsa–Volberg, Publ. Mat. 58 (2014)) needs both (a) and (b). The unrefereed 2026 preprint treats only AD-regular measures; grep finds no lower-density or non-AD-regular statement in it.
- Most recent confirmation of openness:
  - Tolsa ICM 2026 (arXiv:2607.16457) states the \(\mathcal H^n(E)<\infty\) theorem only for "\(n=1\) or \(n=d-1\)": "In the case \(n=1\), this result was proved … by Léger … The case \(n=d-1\), \(d>2\), is again due to Nazarov, the author, and Volberg."
  - Nothing after the unrefereed 2026 claim addresses (b).
- Best known results now: \(n=1\) and \(n=d-1\) only, plus the claimed AD-regular case.
- Searches done: OpenAlex citing P086 (61); OpenAlex full text "David-Semmes problem" (24); grep of the unrefereed 2026 preprint for lower-density and non-AD-regular statements (none); 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=(b) needs a maximum principle for \(R^*\) in codimension > 1, or a new bypass; suggested angle=check whether an unrefereed 2026 preprint's bypass adapts to the ENV/Pajot reduction.
- 2026-12-21: status unchanged (STILL OPEN). Ingredient (a) is now known (P082-Q1, SOLVED (preprint)); it covers AD-regular measures only. With the Main Lemma 2.1 of P086, which is proved in \(\mathbb R^d\) for every \(d\), it follows that \(E\) is \(n\)-rectifiable if, in addition, the lower density \(\theta^n_*(x,\mathcal H^n|_E)\) is positive for \(\mathcal H^n\)-a.e. \(x\in E\). So the question is now equivalent to ingredient (b), for sets whose lower density vanishes a.e. (remark on the sheet N050).
- 2026-12-22, 00:09 PT: literature status unchanged (STILL OPEN). **Result of this project** (same records as P053-Q1): yes for all \(1<n<d-1\) if \(d\le11\); for \(d\ge12\) if \(\min(n,d-n)\le3\), if \(\min(n,d-n)=4\) and \(d\le15\), and if \(\min(n,d-n)=5\) and \(d=12\). Open: the other pairs (first one \(n=6\), \(d=12\)), and there only sets with vanishing lower density.
- 2026-12-22, 04:38 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as P053-Q1): yes for all \(1<n<d-1\) if \(d\le52\), and in every dimension for \(n\le13\) and for \(d-n\le3\) (and for some further pairs). Open: \(d\ge53\), \(n\ge14\), \(d-n\ge4\) (some of these pairs are also settled; the first open one is \(n=20\), \(d=53\)), and there only sets with vanishing lower density. The method (positive semi-definite three-point kernels) cannot cover all of them: for \(n\ge62\), \(d-n\ge36\) and for \(n\ge32\), \(d-n\ge60\) only the trivial decomposition exists; this is no evidence against the statement.
- 2026-12-22, 06:50 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as the last line of P053-Q1): yes for all \(1<n<d-1\) if \(d\le53\), and in every dimension for \(n\le13\) and for \(d-n\le13\) (and for some further pairs). Open: \(d\ge54\), \(n\ge14\), \(d-n\ge14\) (some of these pairs are also settled; the first open ones are \(d=54\), \(20\le n\le34\)), and there only sets with vanishing lower density.
- 2026-12-22, 09:29 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as the last line of P053-Q1): yes for all \(1<n<d-1\) if \(d\le59\), and in every dimension for \(n\le14\) and for \(d-n\le14\) (and for some further pairs). Open: \(d\ge60\), \(n\ge15\), \(d-n\ge15\) (some of these pairs are also settled; the first open ones are \(d=60\), \(n=18,20,\dots,42\)), and there only sets with vanishing lower density.
- Our progress (verified, from `problems.yaml`): N050 — partial; see [sheet](problems/N050-rectifiability-from-a-bounded-n-riesz-transform/problem.pdf), `targets/riesz-null-forms-integer/AUDIT.md`.

### P087-Q1: the one-sided (separated) bump conjecture
- Statement: If Φ is a Young function with ∫^∞ dt/Φ(t) < ∞, and for all cubes ‖u‖_{L^Φ(Q)}⟨v⟩_Q ≤ C and ⟨u⟩_Q‖v‖_{L^Φ(Q)} ≤ C, is every CZO bounded in the sense ‖T(fu)‖_{L²(v)} ≤ C‖f‖_{L²(u)}?
- Status: SOLVED (preprint), since 2026-12-22 (M. Pavlov, preprint of 20 December 2026, Theorem 1.1; proof checked independently twice by this project); see the last lines of this block. Earlier: UNCLEAR (claimed solved by an unrefereed AI-assisted preprint: Y. Zhou, "The Separated Orlicz Bump Theorem in L²", arXiv:2610.35949, v1 2026-10-24, v2 2026-11-08).
- Evidence:
  - The claim:
    - Theorem 2.5: for positive operators given by Carleson sequences on a filtered probability space (including all sparse operators), with doubling Young functions Φ_1, Φ_2 satisfying ∫^∞ dt/Φ_i < ∞ and Φ_i(t)/(t log t) eventually increasing, the two separated conditions imply the L² two-weight bound.
    - Remark 7.2 transfers this to all CZOs (indeed to the maximal truncations) via Lerner's sparse domination in Banach function spaces (A. Lerner, J. Anal. Math. 121 (2013) 141–161).
    - §8 outlines removal of the doubling and monotonicity assumptions and extension to other exponents.
    - The core is a separated entropy bump theorem with the first power of the entropy penalty, removing the square in Treil–Volberg's condition.
    - The paper carries an AI-use disclosure.
  - My check: I read §§3–7 line by line (Carleson embedding, conditional testing lemma, principal sequences, weak-type lemma, good-λ estimate on blocks where the penalty doubles) and checked the key inequalities of the §8 outline; I found no gap.
  - Later citation: Cen, arXiv:2611.22097 (Nov 2026) cites it as a theorem.
  - Before the claim:
    - log bumps: D. Cruz-Uribe, A. Reznikov and A. Volberg, Adv. Math. 255 (2014) 706–729, DOI 10.1016/j.aim.2014.01.016;
    - loglog bumps under ε-conditions: P087 itself;
    - separated bumps with an extra penalty: M. Lacey, Hokkaido Math. J. 45 (2016) 223–242, DOI 10.14492/hokmj/1470139402;
    - separated entropy bumps with the square α²: S. Treil and A. Volberg, Adv. Math. 301 (2016) 499–548, DOI 10.1016/j.aim.2016.06.021;
    - M. Lacey and S. Spencer, Concr. Oper. 2 (2015), DOI 10.1515/conop-2015-0003; R. Rahm and S. Spencer, Israel J. Math. 223 (2018), no. 1, 197–204, DOI 10.1007/s11856-017-1613-9;
    - A. Lerner, "On separated bump conditions for Calderón–Zygmund operators", Proc. Amer. Math. Soc. 150 (2022) 1197–1208, DOI 10.1090/proc/15712, arXiv:2008.05866, improved bounds.
- Most recent confirmation of openness: Lerner, Proc. Amer. Math. Soc. 150 (2022): "This conjecture is still open. In the particular case when A(t) = t^p/log^{1+ε}(e+t) it was confirmed in [2, 5, 6]; in general, (5.1) and (5.2) represent the currently best known bounds towards this conjecture." No refereed paper after 2022 changes this.
- Best known results now: refereed results are log bumps and iterated log bumps under extra conditions, Lerner's 2022 bounds, and Treil–Volberg's entropy bumps with α². The full conjecture is claimed (unrefereed).
- Searches done:
  - OpenAlex "separated bump conjecture" (11559, top 25 scanned); citing works of P087 (7), of P077 (36) and of arXiv:2610.35949 (1);
  - zbMATH "separated bump*" (56), "one-sided bump Bellman" (3);
  - WebSearch "separated bump conjecture Calderón-Zygmund operators proof 2026" (5);
  - sources of 2610.35949, 2611.22097 and 1112.0676 read. 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not to be attacked (policy); key difficulty=refereeing the claim, not solving; suggested angle=none.
- 2026-12-22: UNCLEAR → **PARTIALLY SOLVED in the literature (preprint); the full conjecture is proved in a second preprint (one check so far) and, independently, by this project** (sheet N020, `targets/separated-bumps/AUDIT.md`; hostile audit and blind reconstruction VALID). Y. Zhou, arXiv:2610.35949v2 (8 Nov 2026; unrefereed; automated assistance disclosed by the author), Theorem 2.5 and Remark 7.2: p = 2, doubling Φ with ∫^∞ dt/Φ < ∞ and Φ(t)/(t log t) increasing for large t; complete proof read line by line by two readers, no gap (`catalog/recheck/sweep2_A.md`, block N020; `targets/separated-bumps/audit_hostile_A.md`, Section 5). For all Φ and all 1 < p < ∞ the preprint states and outlines the result (Section 8). **Correction (22 December, 01:00 PT): the first complete proof is not this project's.** M. Pavlov, *Entropy Packing and the Separated Orlicz Bump Conjecture*, Zenodo, version 1.0 (public since 20 December 2026, unrefereed, DOI 10.5281/zenodo.25449018), Theorem 1.1, proves the conjecture for all Young functions and all 1 < p < ∞, also in the general form of Cruz-Uribe–Reznikov–Volberg, Conjecture 1. First check: complete proof read line by line, no gap (`catalog/recheck/deep_check_N020_N021_A.md`); after a second independent check the status becomes SOLVED (preprint). This project has an independent, shorter proof (21 December) and the weak type (p,p) bound from one of the two conditions. Corrections to this block: the separated entropy theorem of Treil and Volberg is Theorem 2.6 of arXiv:1408.0385; a strengthening proposed by K. Li, Collect. Math. 68 (2017), Conjecture 5.1, is false (Y. Wu, arXiv:2612.24322, 15 Dec 2026, unrefereed).
- 2026-12-22, later: → **SOLVED (preprint).** The second independent reading of M. Pavlov's complete proof found no gap (`catalog/recheck/deep_check_N020_N021_B.md`; it also proves that ∫^∞ dt/Φ < ∞ gives his hypothesis for A(s) = B(s) = Φ(s²), without doubling). The sentences "one check so far" and "after a second independent check" in the line above are superseded.
- 2026-12-22 (03:40 PT; status unchanged, SOLVED (preprint)): the related Conjectures 1 and 2 of Cruz-Uribe–Reznikov–Volberg (Adv. Math. 255 (2014); weak type inequality from one condition) hold for all Young functions. Conjecture 1 is Pavlov's Theorem 1.1; Conjecture 2 is not stated by him, but it follows from his Theorem 1.2 and Theorem 1.8 of Lacey–Sawyer–Uriarte-Tuero (arXiv:0911.3437); own proofs, also for arbitrary nondecreasing Φ, on the sheet N020. Lerner's conjecture (6.4) of 2022 on bumps that depend only on the averages is proved there as well (hostile audit and blind reconstruction VALID); it is the case of order zero of Conjecture 2.1 of R. Rahm, Anal. Math. 49 (2023). Separated entropy bumps with a constant penalty on a bounded range, all p: X. Cen, arXiv:2611.22097v1 (unrefereed), Lemma 2.3.

### P087-Q2: can the ε-integrability restriction in Theorem 3.1 be removed?
- Statement: Does the conclusion of P087 Theorem 3.1 hold without the condition ∫^∞ ε(t)/t dt < ∞, i.e. for every Φ with ∫^∞ dt/Φ < ∞ (regular bumps), or is the condition needed?
- Status: SOLVED (preprint), since 2026-12-22 (M. Pavlov, preprint of 20 December 2026, Theorem 1.1; proof checked independently twice by this project); see the last lines of this block. Earlier: UNCLEAR (claimed resolved: the conclusion holds without the restriction, by arXiv:2610.35949 as in P087-Q1; same policy).
- Evidence: see P087-Q1. The claimed proof uses principal sequences and a good-λ argument, not P087's Bellman function. It therefore says nothing about whether P087's own construction can avoid the restriction (that is P087-Q3).
- Most recent confirmation of openness: as for P087-Q1 (Lerner 2022).
- Best known results now: as for P087-Q1.
- Searches done: as for P087-Q1. 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=not to be attacked (policy); key difficulty=as for P087-Q1; suggested angle=none.
- 2026-12-22: UNCLEAR → **PARTIALLY SOLVED in the literature (preprint, as for P087-Q1): the restriction can be removed. For the strong type bound the first complete proof is that of M. Pavlov (20 December 2026, see P087-Q1; one check done, second pending); this project has an independent proof and the weak type statement** (sheet N021, `targets/separated-bumps/AUDIT.md`). The conclusions of Theorems 3.1 and 3.2 of P087 hold for every convex increasing Φ with ∫^∞ dt/Φ < ∞; Φ_0, ε and the regularity of Φ are not needed. The condition did exclude cases: for Φ(t) = t log t (log log t)^{1+σ} the hypotheses of Theorem 3.1 can be satisfied only for σ > 1. Nothing in the question remains open.
- 2026-12-22, later: → **SOLVED (preprint)**, by M. Pavlov's Theorem 1.1 with p = 2; second independent reading without a gap (`catalog/recheck/deep_check_N020_N021_B.md`). "One check done, second pending" in the line above is superseded.

### P087-Q3: does the Bellman function B with properties (27) exist?
- Statement: Fix δ, δ1 > 0 small, P > 1 and c > 0. Is there a locally concave B(u,v,L,A) on Ω̂ = {0 ≤ A ≤ 1; u,v,L ≥ 0; uv ≤ δ; L ≤ P√(uv)} with 0 ≤ B ≤ u, B'_A ≥ 0, B'_A ≥ c·uL where uv ≤ L ≤ P√(uv), and uv·B'_L ≥ −δ1·uL?
- Status: STILL OPEN.
- Evidence: no paper addresses (27) (7 citing works of P087 scanned; none treats this Bellman function). P087's Theorem 9.1 proves non-existence under the extra assumption (31), that B_0 = sup_L B is concave; the only obstacle named is the non-convexity of Ω̂ (Remark 6). arXiv:2610.35949 does not use Bellman functions, so it does not decide the question. If its claim is right, the conjecture itself is no obstruction to existence, and the "reversibility" heuristic of P087 against the conjecture loses its force. Non-existence would then show only that this Bellman route fails.
- Most recent confirmation of openness: P087 (arXiv:1306.2653 v4), Remark 5: "However, we are inconclusive whether B as in (hypoB) exists. We ``almost" prove below that it does not exist." No later mention found.
- Best known results now: non-existence under (31) (P087, Theorem 9.1 and Lemma 9.3).
- Searches done: citing works of P087 (7, all titles scanned); zbMATH "one-sided bump Bellman" (3: P087, Lacey 2016, Treil–Volberg 2016); local TeX source of P087 read. 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=passing from local concavity on the non-convex Ω̂ to the concavity of B_0 = sup_L B, which Lemma 9.3 needs; suggested angle=run Lemma 9.3's dyadic Carleson-sequence argument directly on B along admissible splittings, choosing L as a concave function of (u,v) along the extremal process, so that (31) is never needed.
- Our progress (verified, from `problems.yaml`): N022 — answered; see [sheet](problems/N022-does-the-bellman-function-b-with-properties-27-e/problem.pdf), `targets/bellman-bump/AUDIT.md`.

### P089-Q1: Lerner's inequality for the centered maximal function (\(n=1\), \(n=2\), and \(n\ge3\) with \(1<p<n/(n-2)\))
- Statement: for which \((n,p)\) is there \(\varepsilon>0\) with \(\|M_0f\|_p\ge(1+\varepsilon)\|f\|_p\) for all \(0\le f\in L^p(\mathbb R^n)\)? Here \(M_0\) is the centered maximal operator over balls, or over dilates of a symmetric convex body \(K\).
- Status: PARTIALLY SOLVED (\(n=1,2\) fully; \(n\ge3\) only near \(p=1\); failure for balls at \(p\ge n/(n-2)\)).
- Evidence:
  - Zbarsky, "Lower bounds and fixed points for the centered Hardy–Littlewood maximal operator", J. Geom. Anal. 31 (2021) 817–824, doi 10.1007/s12220-019-00301-4, arXiv:1908.08487.
    - Proves the inequality for \(d=1,2\), all \(p\in(1,\infty)\) and every centrally symmetric convex \(K\).
    - For \(d\ge3\) it proves only that \(q_0(K)>d/(d-2)\) for generic \(K\), where \(q_0(K)\) is the infimum of the \(p\) for which fixed points exist in \(L^p\).
  - Paata Ivanisvili–Zbarsky, "Centered Hardy–Littlewood maximal operator on the real line: lower bounds", C. R. Math. 357 (2019) 339–344, doi 10.1016/j.crma.2019.03.003, arXiv:1807.04399. Theorem 1: \(\|Mf\|_p\ge(p/(2(p-1)))^{1/p}\|f\|_p\) on \(\mathbb R\), which is nontrivial for \(p<2\).
  - Pérez Lázaro, "Lower bounds for the centered Hardy–Littlewood maximal operator on the real line", J. Math. Anal. Appl. 486 (2020) 123928, doi 10.1016/j.jmaa.2020.123928, arXiv:1908.08425: \(n=1\), all \(p\), with an explicit \(\varepsilon_p\).
  - Case \(n\ge3\), \(p\) near 1: comparison \(M_0f\ge2^{-n}M_uf\) together with P107, as noted by Paata Ivanisvili–Zbarsky and by Zbarsky.
  - Case \(n\ge3\), \(p>n/(n-2)\) (balls): fixed points \(\min(|x|^{2-n},1)\) give failure (Korry, Collect. Math. 2001; P089 Remark 1).
  - Endpoint \(p=n/(n-2)\) (balls), argument found in this check:
    - Let \(u=\min(|x|^{2-n},1)\), which is superharmonic, so \(M_0u=u\). Set \(f_R=(u-R^{2-n})_+\).
    - Then \(M_0f_R\le f_R+R^{2-n}\) on \(B_R\), \(M_0f_R\le R^{2-n}\) on \(B_{2R}\setminus B_R\), and \(M_0f_R\lesssim R^2|x|^{-n}\) off \(B_{2R}\).
    - At \(p=n/(n-2)\) this gives \(\|M_0f_R-f_R\|_p=O(1)\), while \(\|f_R\|_p^p\gtrsim\log R\). Hence \(\|M_0f_R\|_p/\|f_R\|_p\to1\), and the inequality fails at the endpoint too.
    - Korry's theorem says there are no fixed points at \(p=n/(n-2)\); this shows the inequality fails there anyway.
- Most recent confirmation of openness:
  - Zbarsky (arXiv 2019 / JGA 2021): "It is natural to ask what is the maximal \(p_{0}(K)\) for which if \(1<p<p_{0}(K)\) then [Lerner's inequality] holds." His results cover only \(d\le2\) and fixed points in \(d\ge3\).
  - No paper citing Zbarsky or Paata Ivanisvili–Zbarsky treats \(d\ge3\).
- Best known results now:
  - \(n=1,2\): yes for all \(p\) and all \(K\).
  - \(n\ge3\), balls: yes for \(1<p<p_1(n)\), where \(p_1(n)\) solves \(1+\frac1{(p-1)B(n)}=2^{np}\). Here \(B(n)\) is the Besicovitch constant of P107, so \(p_1(n)-1\) is exponentially small. No for \(p\ge n/(n-2)\); unknown for \(p_1(n)\le p<n/(n-2)\).
  - \(n\ge3\), generic \(K\): unknown between \(p_1\) and \(q_0(K)\).
- Searches done:
  - OpenAlex: citing P107 (5), Zbarsky (2), Paata Ivanisvili–Zbarsky (3), Pérez Lázaro (1); full text "Lerner's inequality" (27, mostly unrelated).
  - arXiv: `centered maximal operator lower bounds` (22), `maximal operator fixed points` (295, noise).
  - zbMATH: `ti:centered & ti:maximal & py:2017-2026` (16), `ab:"Lerner" & ab:"lower bound" & ab:"maximal"` (2).
  - WebSearch (centered lower bounds, Korry fixed points).
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=near the endpoint the extremal candidates are truncated Newtonian potentials, so one needs a quantitative "almost superharmonic implies \(|x|^{2-n}\) tails" statement with a power-type (not logarithmic) gain;
  suggested angle=for balls and \(n=3\), show \(\|M_0f-f\|_p\gtrsim\|f\|_p\) by comparing \(f\) with its least superharmonic majorant (Riesz decomposition). The tail \(|x|^{2-n}\notin L^p\) gives a power gap for \(p<n/(n-2)\).
- 2026-12-21: **settled by this project** (sheet N023; hostile audit and blind reconstruction VALID, `targets/centered-lerner-inequality/AUDIT.md`). For \(n\ge3\), \(1<p<n/(n-2)\) and every centrally symmetric convex body \(K\): \(\|f\|_p\le C(n,p)\|M_0f-f\|_p\) for all \(0\le f\in L^p\), with \(C\) independent of \(K\); the same proof gives \(n=1,2\), \(1<p<\infty\). So for balls the inequality holds if and only if \(n\le2\) or \(p<n/(n-2)\). The literature status stays PARTIALLY SOLVED (\(n=1,2\): Zbarsky, Pérez Lázaro); searches of 2026-12-21 found nothing for \(n\ge3\) beyond \(p\) near 1 (one more citing work: J. Wu, arXiv:2612.32660, 19 Dec 2026, in passing). Not on the list above: J. Martín, J. Soria, Ann. Acad. Sci. Fenn. Math. 31 (2006) 39–46, arXiv:math/0409017 (fixed points in rearrangement invariant spaces). Open: \(p_0(K)\) for \(n\ge3\) and bodies other than ellipsoids.
- 2026-12-21, 23:33 PT: **other bodies, settled in part by this project** (sheet N023; hostile audit and blind reconstruction VALID). For \(n\ge3\) and every \(K\): the inequality holds iff \(p<p_0(K)\), and \(1+\frac2nq_0(K)\le p_0(K)\le q_0(K)\), so \(p_0(K)>n/(n-2)\) iff \(q_0(K)>n/(n-2)\) (true for the cube and the cross-polytope). For \(K=B^{n-1}\times[-1,1]\), \(n\ge20000\): \(p_0(K)\le\frac{n-1}{n-3}<q_0(K)\), so on an interval of exponents there are no fixed points and the inequality fails. Correction: for \(n=2\) a constant independent of \(K\) follows from Zbarsky's theorem by compactness; it is not new. Also not on the list above: A. Fiorenza 1987 (no nonconstant fixed points for \(n\le2\)). Open: \(p_0(K)\) for any \(K\) with \(q_0(K)>n/(n-2)\), e.g. the cube; whether \(p_0=q_0\) for the cube, or for all \(K\) when \(n=3\)
- Our progress (verified, from `problems.yaml`): N023 — answered; see [sheet](problems/N023-lerner-s-inequality-for-the-centered-maximal-fun/problem.pdf), `targets/centered-lerner-inequality/AUDIT.md`.

### P089-Q2 / P107-Q2: is \((p/(p-1))^{1/p}\) sharp for the uncentered maximal function on \(\mathbb R\) and over parallelepipeds?
- Statement: is \(\inf_{0\le f\ne0}\|M_{\mathcal Q}f\|_p^p/\|f\|_p^p=p/(p-1)\)? Here \(\mathcal Q\) is the family of all intervals on \(\mathbb R\), or, in \(\mathbb R^n\), of all parallelepipeds with sides parallel to \(n\) fixed independent vectors (the strong maximal function after a linear change of variables).
- How each formulation differs: P089-Q2 (2013 poster) asks it first for the real line and then "the same question in the case of parallelepipeds". P107-Q2 (IMRN 2017) asks it for parallelepipeds in \(\mathbb R^n\), with \(n=1\) as the special case. The mathematical content is identical.
- Status: STILL OPEN in the literature for all n (this project settles it for every n — verified; paper final: paper/maximal-lower-bound; the n = 1 argument is also observation O3 of paper/mini-observations).
- Evidence:
  - Lower bound \(p/(p-1)\): Lerner (J. Anal. Math. 112 (2010)) for \(n=1\); P107 Corollary 1 (Paata Ivanisvili–Jaye–Nazarov, IMRN 2017 no. 8, 2464–2479, arXiv:1602.05895, doi 10.1093/imrn/rnw106) for parallelepipeds.
  - No paper after 2016 addresses sharpness; the citing works and searches below found nothing.
  - Proof of sharpness for \(n=1\) (this check):
    - Construction:
      - Fix \(N\ge2\), \(m\ge1\), \(K\ge1\). Let \(E\) be the hierarchical set in which every level-\(k\) cluster (\(k<K\)) of length \(\ell_k\) consists of \(N\) level-\((k+1)\) clusters separated by gaps of length \(\ell_{k+1}/m\). Level-\(K\) clusters are intervals, so \(\ell_k=(N+(N-1)/m)\ell_{k+1}\).
      - Let \(D_k=|E\cap C|/|C|\) for a level-\(k\) cluster \(C\). Then \(D_K=1\), \(D_0=(1+\frac{N-1}{Nm})^{-K}\), and \(D_k\) increases in \(k\). Put \(\rho=m/(m+1)\).
    - Covering step: on \(\mathbb R\), \(M=\max(M_L,M_R)\). If \(s<\rho D_{k+1}\), every level-\(k\) cluster lies, up to a null set, in both \(\{M_R1_E>s\}\) and \(\{M_L1_E>s\}\). Indeed, a point in a level-\(j\) gap (\(j\ge k+1\)) sees an adjacent level-\(j\) cluster on each side with average at least \(\rho D_j\ge\rho D_{k+1}\).
    - Level-set bound: the rising-sun lemma gives \(|\{M_{R}1_E>s\}|\le|E|/s\), and likewise for \(M_L\). Inclusion–exclusion then gives \(|\{M1_E>s\}|\le2|E|/s-|E|/D_k\). So \(s|\{M1_E>s\}|/|E|\le2-s/D_k\le2-\rho\) for \(s\in[\rho D_k,\rho D_{k+1})\) (with \(\rho D_{K+1}:=1\)), and \(\le2\) for \(s<\rho D_0\).
    - Integration: \(\|M1_E\|_p^p/|E|\le\frac p{p-1}\big[2(\rho D_0)^{p-1}+(2-\rho)(1-(\rho D_0)^{p-1})\big]\). This tends to \(p/(p-1)\) as \(m\to\infty\) and \(K/m\to\infty\).
    - Numerical cross-check with exact level-set computations: the level-set bound had no violations (e.g. \(N=2,m=9,K=12\)). Full ratios for moderate parameters are consistent with the bound: 1.140 for \(p=10\) (target 1.111), 1.322 for \(p=5\) (1.25), 1.690 for \(p=3\) (1.5).
  - Case \(n\ge2\):
    - The fiberwise lower bound \(p/(p-1)\) holds.
    - For products, \(M_S(f_1\otimes f_2)=Mf_1\otimes Mf_2\), so products of the one-dimensional near-extremizers give \((p/(p-1))^n\).
    - For product functions the ratio is exactly the product of the one-dimensional ratios, and their level sets carry a factor \(\log(1/s)^{n-1}\). So products cannot go below \((p/(p-1))^n\), and no non-product example doing better is known.
- Most recent confirmation of openness: P107 (2017): "We wonder if the constant \(\bigl(\frac{p}{p-1}\bigl)^{1/p}\) is the best possible in Corollary 1 … We think that the argument presented in [ler] … does not extend to high dimensions \(n>1\)." No later statement was found. The 5 works citing P107 (Pérez Lázaro, Zbarsky, Paata Ivanisvili–Zbarsky, Lerner 2026, arXiv:1706.07539) do not address it.
- Best known results now:
  - \(n=1\): the infimum equals \(p/(p-1)\) (this check).
  - \(n\ge2\) (rectangles): \(p/(p-1)\le\inf\|M_Sf\|_p^p/\|f\|_p^p\le(p/(p-1))^n\), using the \(n=1\) argument; from published results and the indicator of a cube alone, the upper bound is \(((p+1)/(p-1))^n\).
- Searches done:
  - OpenAlex: citing P107 (5) and P089 (0); full text "lower bounds" + "uncentered maximal" (2017–2026, 21).
  - arXiv: `uncentered maximal function lower bounds` (3), `Lerner maximal lower bound` (2).
  - zbMATH: `ti:maximal & ti:"lower bounds" & py:2017-2026` (21).
  - WebSearch: the "(p/(p-1))" sharp-constant query (5; nothing relevant).
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=high for writing up and checking \(n=1\), medium for \(n=2\); key difficulty=for rectangles the level sets of \(M_S\) carry \(\log(1/s)\) factors for product-like sets, so one needs non-product sets whose strong maximal function behaves like a one-parameter operator, or a genuinely two-dimensional improvement of the lower bound;
  suggested angle=compute \(\|M_S1_E\|_p^p/|E|\) exactly for unions of axis-parallel rectangles arranged hierarchically in both directions ("staircase" Cantor sets). In parallel, try a two-parameter rising-sun or Bellman argument for a bound \(A^p\ge(p/(p-1))^{1+\delta}\).
- Our progress (verified, from `problems.yaml`): N024 — answered; see [sheet](problems/N024-is-p-p-1-1-p-sharp-for-the-uncentered-maximal-fu/problem.pdf), `targets/maximal-lower-bound/AUDIT.md`.

### P090-Q1: Range of Gaussian Taylor series in the critical regime (Question 1.4)
- Statement: If $a_k$ "decays regularly" with $\sum|a_k|^2<\infty$ and $\sum|a_k|/\sqrt k=\infty$, is $F(\mathbb D)=\mathbb C$ a.s. for $F=\sum\xi_ka_kz^k$ with i.i.d. standard complex Gaussian $\xi_k$?
- Status: SOLVED (preprint), reading "decaying regularly" as critical-regular (Nishry–Paquette, arXiv:2403.19380, Definition 1.3, Theorem 1.4, Remark 1.5). Re-check of 2026-12-20: two independent checks (`catalog/recheck/C.md`, `catalog/recheck/second_check_N079.md`) confirmed the match, including the endpoint β = 1/2; the preprint is by established researchers (Nishry co-authored the source), was presented in 2024 talks and is undisputed. Earlier status: UNCLEAR (unrefereed preprint; "decaying regularly" undefined). Regular-looking sequences outside the critical-regular class remain uncovered.
- Evidence:
  - Nishry–Paquette, "The image of random analytic functions: coverage of the complex plane via branching processes", arXiv:2403.19380 (v2). Still a preprint: no journal version found; OpenAlex lists it as arXiv only, with 0 citers.
  - Thm 1.4: every unbounded critical-regular GAF ($a_n=n^{-1/2}(\log(n+1))^{-\beta}\omega(\log(n+1))$, $\beta\in[\frac12,1]$, $\omega$ slowly varying) satisfies $F(\mathbb D)=\mathbb C$ a.s.
  - They also show that the image of any unbounded rotation-invariant random Taylor series is dense.
- Most recent confirmation of openness:
  - What remains open, per Nishry–Paquette 2024: the Rademacher analogue (their Question 1.9) and Kahane's general dichotomy for irregular $a_k$.
  - No other later paper addresses Question 1.4: P090 has 20 citers, and NNS 2015 (AFST) handles the angular distribution of zeros instead.
- Best known results now: the regular-variation case is answered positively (NP, unrefereed). For $\sum|a_k|^2=\infty$, every value is taken with $\sum(1-|w|)=\infty$ (P090 Thm 1.3). The Hadamard-gap case is covered via Murai.
- Searches done (2026-12-06):
  - OpenAlex: cites:W1975783709 → 20; cites:W4393335979 → 0; fulltext "random Taylor series" Kahane "onto" → 4; fulltext "Rademacher Fourier series" → 22.
  - arXiv:
    - abs:"random Taylor series" AND abs:range → 3 (NP 2024, Nguyen–Vu, Nishry thesis)
    - abs:"random analytic functions" AND abs:image AND abs:plane → 1 (NP)
    - abs:Kahane AND abs:random AND abs:Taylor → 3
  - MathOverflow: "random Taylor series range Kahane" → 0.
  - Web: Nishry–Paquette journal-status search → 5, arXiv only.
- Attack assessment: precision=semi ("decaying regularly"); tractability in a 2-day intense effort=n/a (essentially answered by NP); key difficulty=—;
  suggested angle=not a target. A refereed version of NP, or checking their branching-process argument, would settle the status.

### P090-Q2: Sharp exponent in the distributional inequality for Rademacher Fourier series
- Statement: determine the optimal $\kappa^*$ such that $\int_Q|f|^2\,d\mu\le\exp(C\log^{\kappa}\frac2{\mu(E)})\int_E|f|^2\,d\mu$ holds for all $f\in L^2_{RF}$ and $E\subset Q$ with $\mu(E)>0$, for every $\kappa>\kappa^*$. Known: $2\le\kappa^*\le6$.
- Status: STILL OPEN
- Evidence:
  - No improvement of the exponent 6 found. Later users still quote it:
    - NNS 2015, AFST 25 (2016), arXiv:1507.02340: "$(Cp)^{6p}$", "$\exp(-c\lambda^{1/6})$";
    - "Inequalities concerning maximum modulus and zeros of random entire functions", Proc. Edinb. Math. Soc. 2023, DOI 10.1017/s0013091523000639, arXiv:2012.07453 (uses $\log^6$);
    - Kawada, arXiv:2610.11324 (2026), Erdős Problem #522 (uses $(Cp)^{6p}$).
  - Klurman–Lamzouri–Munsch (arXiv:2306.07156) use the result for Fekete polynomials without improving it.
- Most recent confirmation of openness:
  - Only implicit. Kawada 2026 still uses $(Cp)^{6p}$.
  - The source states: "The power 6 on the RHS is not the best possible, but we will show that it cannot be replaced by any number less than 2."
- Best known results now: $\kappa^*\in[2,6]$, equivalently $\int|\log|f||^pd\mu\le(Cp)^{6p}$, versus the example's $(cp)^{2p}$.
- Searches done (2026-12-06):
  - OpenAlex: cites:W1975783709 → 20; fulltext "Rademacher Fourier series" → 22 (screened).
  - arXiv:
    - abs:"Rademacher Fourier" → 1 (NNS 2015)
    - abs:Rademacher AND abs:Fourier AND abs:logarithm → 1
    - abs:Rademacher AND abs:"small ball" AND abs:trigonometric → 0
    - abs:"small ball" AND abs:Rademacher → 3, irrelevant
    - abs:"log-integrability" → 21, none improving
  - zbMATH: "Rademacher Fourier series log-integrability" → 1 (P090 itself).
  - MathOverflow: "Rademacher Fourier series logarithm" → 0.
  - Web: "Rademacher Fourier series distributional inequality exp(C log^6) exponent improved sharp log-integrability Nazarov Nishry Sodin solved 2026" → 5 (P090, NNS 2015, arXiv:2012.07453; none improve).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium (some improvement of 6) / low ($\kappa^*=2$); key difficulty=the Turán-type lemma for exponential sums (Nazarov's) with its $\log^{?}$ loss, plus the small-shift step, each cost powers of the logarithm;
  suggested angle=audit the exponent budget in NNS §3–§4 (Turán lemma, small shifts, union over scales). Replacing Nazarov's Turán lemma by a sharp one for random-sign sums, i.e. a Halász/Littlewood–Offord small-ball bound conditioned on $\theta$, may cut the exponent to 4 or less.
- **Update 2026-12-21 (22:59 PT):** still open in the literature (searches repeated; 27 citing works in the index used, the texts with an arXiv version searched for the exponent; latest use of $\log^6$ and $(Cp)^{6p}$: Angst–Mansanarez–Pham–Poly, arXiv:2612.30202, 18 December 2026, Theorem A.1 and Corollary A.2). **Solved here: $\kappa^*=2$, and the infimum is attained:** $\int_Q|f|^2\,d\mu\le\exp(C\log^2\frac2{\mu(E)})\int_E|f-b|^2\,d\mu$ for random constants $\|b\|_\infty<\frac1{20}\|f\|_2$, hence $\int_Q|\log|f||^p\,d\mu\le(Cp)^{2p}$, both sharp up to $C$ (two independent proofs; `targets/rademacher-exponent-2/AUDIT.md`). This also answers the first open problem in Section 6 of A. Nishry's thesis, arXiv:1310.7542 ("Proving that the constant is strictly larger than $2$ seems to be an interesting problem (in case it is true)"): it is not true. An older form of the question, for Hadamard lacunary series without random signs, is in Nazarov's unpublished 1995 preprint (power 10, not less than 2); it is not covered. Open: the variant after discarding an event of small probability; the bilinear bound for twisted product sets.
- **Update 2026-12-22 (04:37 PT):** status unchanged (solved here; in print the exponent is still 6). The older form of the question, for series with Hadamard gaps and without random signs (Nazarov, unpublished preprint of 1995: power 10, not less than 2), is now answered here as well: $\int_{\mathbb T}|f|^2\,dm\le\exp(C(q)\log^2\frac2{m(E)})\int_E|f|^2\,dm$ for every measurable $E$, $q$ the ratio of the gaps; for the spectrum $\{2^k\}$ the power 2 is optimal, even for arcs (`targets/hadamard-log-power/AUDIT.md`; paper `rademacher-fourier-exponent-two`, version 2.0, Theorem 3).
- Our progress (verified, from `problems.yaml`): N080 — answered; see [sheet](problems/N080-sharp-exponent-in-the-distributional-inequality/problem.pdf), `targets/rademacher-exponent-2/AUDIT.md`.

### P091-Q1: Flatness of AD-regular reflectionless measures for the \(n\)-Riesz transform (higher-dimensional Jaye–Nazarov scheme)
- Statement: is every nonzero "good" \(n\)-AD-regular measure in \(\mathbb R^d\) that is reflectionless for the \(n\)-Riesz transform of the form \(c\mathcal H^n|_L\), for an \(n\)-plane \(L\)?
- Status: STILL OPEN.
- Evidence:
  - \(n=1\): Jaye–Nazarov (P091 itself).
  - Partial, for \(1\le n<d\): Chen–Liu–Liu, "Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs", arXiv:2609.32179 (2026). Under polynomial growth and a large-scale lower mass bound, they prove flatness in two cases:
    - Lipschitz-graph measures with finite \(\dot H^{1/2}\) energy and \(L^2\)-perturbed density;
    - measures that are flat outside a compact set.
  - The an unrefereed 2026 preprint David–Semmes claim does not settle this: uniform rectifiability does not force flatness of reflectionless measures.
- Most recent confirmation of openness:
  - Tolsa ICM 2026, Question 4.10: "Only in the case \(n=1\) is the answer to this question known, and it is true, as shown by Jaye and Nazarov".
  - Tolsa arXiv:2512.14534 (Dec 2025): "It is not known if they are all \(n\)-flat even in the \(n\)-Ahlfors regular case with \(n=d-1\)".
  - Chen–Liu–Liu (2026): "That survey records the classification for \(n=1\) and lists the case \(2\le n\le d-1\) as open, including the AD-regular codimension-one case."
- Best known results now: \(n=1\) in full; special classes (Chen–Liu–Liu) for all \(n\).
- Searches done: OpenAlex citing P091 (8); OpenAlex full text "reflectionless measures" (50); arXiv `abs:reflectionless AND abs:Riesz` (4); zbMATH "reflectionless Riesz" (9) and "Riesz transform reflectionless" (7); WebSearch; 2026-12-06.
- Attack assessment: precision=precise; tractability=low (medium for subclasses); key difficulty=no curvature or monotonicity identity for \(n\ge2\); suggested angle=remove the finite-\(\dot H^{1/2}\) assumption in Chen–Liu–Liu's graph rigidity.
- 2026-12-21: status unchanged (STILL OPEN). The solution of P082-Q1 (preprint) gives uniform rectifiability of good AD-regular measures, not flatness. Its Theorem 6.4 and Lemma 3.3 give, for every \(n\): an AD-regular reflectionless measure whose support is flat at infinity is flat (short derivation on the sheet N051; not stated in the preprint).
- 2026-12-22: status unchanged (STILL OPEN), but **solved for \(n=d-1\) by this project (verified; sheet N051, `targets/constant-potential-flat/AUDIT.md`).** Every \((d-1)\)-AD-regular reflectionless measure on \(\mathbb R^d\), \(d\ge2\), is \(c\mathcal H^{d-1}|_L\) with a hyperplane \(L\); no \(L^2(\mu)\) bound is needed. For every \(1\le n<d\), an \(n\)-AD-regular reflectionless measure is flat if one blow-down is close to an \(n\)-plane. No earlier result for \(n=d-1\), \(d\ge3\), was found (searches of 21 December 2026), so the quotations above are out of date for this case. Open: \(2\le n\le d-2\) for measures without such a blow-down. P082-Q1 does not settle it: flatness of all these measures implies the David–Semmes theorem (P104, Prop. 3.1); no argument in the other direction is known.
- 2026-12-22, 03:58 PT: status unchanged (STILL OPEN). **Further cases for \(2\le n\le d-2\) by this project** (hostile audit and blind reconstruction VALID; sheet N051, `targets/constant-potential-flat/AUDIT.md`, second part): an \(n\)-AD-regular reflectionless measure is flat if its support lies in an \((n+1)\)-plane or if \(\mu(B(x,r))/r^n\) is almost constant on the support; for \(d\le11\) or \(\min(n,d-n)\le3\) also if it is conical, if its potential is bounded below by an affine function, or if the singular set of the support has locally finite \(\mathcal H^{n-1}\) measure (in particular for \(C^1\) supports). Open: \(2\le n\le d-2\) in general.
- 2026-12-22, 04:24 PT: status unchanged (STILL OPEN). **Further cases for \(2\le n\le d-2\) by this project** (hostile audit and blind reconstruction VALID; sheet N051, Theorem 4, `targets/reflectionless-higher-codimension/AUDIT.md`). Let \(d\le11\) or \(\min(n,d-n)\le3\). An \(n\)-AD-regular reflectionless measure is flat if the boundary modulo 2 of its support has locally finite mass, for example if the support is a Lipschitz graph or a bi-Lipschitz image of \(\mathbb R^n\). If it is not flat, the singular set \(S\) of the support is not empty and \(\mathcal H^{n-1}(S\cap B)=\infty\) for every ball \(B\) centred on \(S\). Open: \(2\le n\le d-2\) in general.
- 2026-12-22, 04:51 PT: status unchanged (STILL OPEN). **Size of the singular set, by this project** (hostile audit and blind reconstruction VALID; sheet N051, Theorem 5, `targets/reflectionless-higher-codimension/AUDIT.md`, parts 2 and 3). Let \(d\le11\) or \(\min(n,d-n)\le3\). If an \(n\)-AD-regular reflectionless measure is not flat, then its singular set \(S\) has Hausdorff dimension at least \(n-1+\alpha\) in every ball centred on \(S\), with \(\alpha>0\) depending only on \(d,n\) and the regularity constants. Open: \(2\le n\le d-2\) in general.
- 2026-12-22, 09:11 PT: status unchanged (STILL OPEN). **First variation of the support (all pairs) and cones for more pairs, by this project** (hostile audit and blind reconstruction VALID; sheet N051, Theorems 6 and 7, `targets/reflectionless-positive-pairs/AUDIT.md`). For all \(2\le n<d\) an \(n\)-AD-regular reflectionless measure with support \(G\) is flat if \(\mathcal H^n|_G\) is a stationary varifold (it is enough that one level piece of the potential, for example one component of the regular part, is stationary), if \(G\) is a locally finite union of convex polyhedra, or if \(G\) is a closed \(C^2\) submanifold with mean curvature in \(L^n\); in general the first variation of \(G\) is at least \(c\,r^{n-1}\) in every ball \(B(x,r)\) centred at a singular point. If \(n\ge3\) and the restriction on the pair holds for \((n-1,d-1)\), for example if \(n=4\), then a conical measure that is not flat is singular exactly at its vertex. The restriction in the lines above can be weakened to: \(d\le11\), or \(\min(n,d-n)\le3\), or \(\min(n,d-n)=4\) and \(d\le15\), or \(\min(n,d-n)=5\) and \(d=12\) (`paper/reflectionless-higher-codimension`). Open: \(2\le n\le d-2\) in general; for the pairs with \(\min(n,d-n)=4\), \(d\ge16\), with \(\min(n,d-n)=5\), \(d\ge13\), and with \(\min(n,d-n)\ge6\) even for Lipschitz graphs and for conical measures.
- Our progress (verified, from `problems.yaml`): N051 — partial; see [sheet](problems/N051-flatness-of-ad-regular-reflectionless-measures-f/problem.pdf), `targets/constant-potential-flat/AUDIT.md`.

### P092-Q2 / P104-Q1: Classification of reflectionless measures for the \(s\)-Riesz transform
- Statement: (a) for \(s\notin\mathbb Z\), is every \(\Lambda\)-nice, \(\Lambda\)-good reflectionless measure for \(R^s\) zero? (b) For \(s\in\mathbb Z\), is every AD-regular reflectionless measure equal to \(c\mathcal H^s|_L\)?
- How each formulation differs: none. P092-Q2 (1)/(2) and P104-Q1 (a)/(b) are the same; P104 adds that (b) implies David–Semmes, and (a) implies a \(\mathbb W_p\) bound and ENV-type unboundedness.
- Status: PARTIALLY SOLVED (both IDs). After P092 was posed, \(s\in(0,1)\) and \(s=1\) were settled. The open core is (a) for \(s\in(1,d-1)\setminus\mathbb Z\) and (b) for \(2\le s\le d-1\), even for AD-regular measures and even in codimension 1.
- Evidence:
  - (a), \(s\in(d-1,d)\): Jaye–Nazarov (P092 Prop. 1.3; P104 Prop. 3.3).
  - (a), \(s\in(0,1)\): Prat–Tolsa, Ann. Acad. Sci. Fenn. Math. 40 (2015) 957–968.
  - (b), \(s=1\): Jaye–Nazarov (P091, 2014).
  - (b), partial for all \(n\): Chen–Liu–Liu, arXiv:2609.32179.
- Most recent confirmation of openness: Tolsa ICM 2026, Q4.10 ("Only in the case \(n=1\) is the answer … known"); Chen–Liu–Liu (2026), quoted in P091-Q1; Tolsa arXiv:2512.14534 ("not known … even in the \(n\)-Ahlfors regular case with \(n=d-1\)").
- Best known results now: as listed.
- Searches done: OpenAlex citing P092 (2) and P104 (15); OpenAlex full text "reflectionless measures" (50); arXiv `abs:reflectionless AND abs:Riesz` (4); zbMATH "reflectionless Riesz" (9); WebSearch; 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=no rigidity tool for \(1<s<d-1\), or for integer \(s\ge2\); suggested angle=(a) for restricted classes, e.g. measures invariant under a lattice or supported on product sets.
- 2026-12-21: status unchanged (PARTIALLY SOLVED). As for P091-Q1: by Theorem 6.4 and Lemma 3.3 of the preprint that solves P082-Q1, an AD-regular reflectionless measure (integer \(s\)) whose support is flat at infinity is flat. Nothing new for non-integer \(s\).
- 2026-12-22: status unchanged (PARTIALLY SOLVED), but **(b) is solved for \(s=d-1\) by this project (verified; sheet N052, `targets/constant-potential-flat/AUDIT.md`)**, and for every integer \(s\) for measures with one blow-down close to an \(s\)-plane (see the last line of P091-Q1). The open core is now (a) for \(s\in(1,d-1)\setminus\mathbb Z\), for measures without a lower mass bound, and (b) for \(2\le s\le d-2\). Tolsa's Question 4.10 for measures without a lower mass bound is also open, for every \(2\le n\le d-1\).
- 2026-12-22, 03:58 PT: status unchanged. **Part (b), further cases for \(2\le s\le d-2\) by this project** (same records as P091-Q1; sheet N052, Theorem 3). Open: (b) for \(2\le s\le d-2\) in general; (a) as before.
- 2026-12-22, 04:24 PT: status unchanged. **Part (b), further cases for \(2\le s\le d-2\) by this project** (see the last line of P091-Q1; sheet N052, Theorem 4): for \(d\le11\) or \(\min(s,d-s)\le3\) also all supports that are Lipschitz graphs or bi-Lipschitz images of \(\mathbb R^s\). Open: (b) for \(2\le s\le d-2\) in general; (a) as before.
- 2026-12-22, 04:51 PT: status unchanged (PARTIALLY SOLVED). **Part (a) for \(1<s<4/3\), every \(d\ge3\), and for \(4/3\le s<4/3+\eta_d\) with a non-explicit \(\eta_d>0\), by this project** (two hostile audits and blind reconstruction VALID; `targets/reflectionless-square-function/AUDIT.md`; sheet N052, Theorem I). For non-integer \(s\in(1,d-1)\) with \(s\le3\), or \(s\ge d-3\), or \(d\le11\): \(\mu(B(x,r))=o(r^t)\) as \(r\to0\) for \(\mu\)-a.e. \(x\) and all \(t<\lceil s\rceil\) (Theorem II). Open: (a) for non-integer \(s\in[4/3+\eta_d,d-1)\), for measures without a lower mass bound; (b) as before.
- 2026-12-22, 04:51 PT: status unchanged. **Part (b), addition by this project** (see the last line of P091-Q1; sheet N052, Theorem 4(ii)): for \(d\le11\) or \(\min(s,d-s)\le3\) the singular set of a measure that is not flat has Hausdorff dimension larger than \(s-1\) in every ball centred on it. Open: (b) for \(2\le s\le d-2\) in general.
- 2026-12-22, 05:38 PT: status unchanged. **Part (a), addition by this project** (hostile audit and blind reconstruction VALID; `targets/reflectionless-square-function/AUDIT.md`, part 2; sheet N052, Theorem III): for the non-integer \(s\) of Theorem II and \(k=\lceil s\rceil\), the measures \(r^{-k}\mu(x+r\,\cdot)\) approach the set of multiples of \(\mathcal H^k\) on \(k\)-planes as \(r\to0\), for \(\mu\)-a.e. \(x\), with a square function bound. Open: as before.
- 2026-12-22, 09:11 PT: status unchanged. **Part (b), addition by this project** (see the last line of P091-Q1; sheet N052, Theorem 5): flatness for all \(2\le s\le d-2\) if \(\mathcal H^s\) on the support is a stationary varifold, if the support is a locally finite union of convex polyhedra, or a closed \(C^2\) submanifold with mean curvature in \(L^s\); conical measures for more pairs. Open: (b) for \(2\le s\le d-2\) in general; (a) as before.
- Our progress (verified, from `problems.yaml`): N052 — partial; see [sheet](problems/N052-classification-of-reflectionless-measures-for-th/problem.pdf), `targets/constant-potential-flat/AUDIT.md`.

### P094-Q1: An AD-regular purely unrectifiable measure with bounded \(\bar z/z^2\) singular integral?
- Statement: is there a 1-dimensional AD-regular measure on \(\mathbb C\) with purely unrectifiable support for which the operator with kernel \(\bar z/z^2\) is \(L^2(\mu)\)-bounded (equivalently \(\|T_\mu1\|_{L^\infty(\mathbb C\setminus\operatorname{supp}\mu)}<\infty\))?
- Status: STILL OPEN.
- Evidence:
  - Jaye–Nazarov's example (P094) is not AD-regular.
  - Rectifiability results for \(k_t=(\Re z)^3/|z|^4+t\Re z/|z|^2\):
    - \(t\in(-\infty,-2]\cup(0,\infty)\): Chunaev, JGA 2017, doi 10.1007/s12220-017-9780-9;
    - \(t\in(-2,-\sqrt2)\): Chunaev–Mateu–Tolsa, J. Anal. Math. 2019, doi 10.1007/s11854-019-0043-5;
    - \(t\in(-t_0,0)\): Chunaev–Mateu–Tolsa, Math. Z. 294 (2020), no. 3–4, 1283–1340 (online 2019), doi 10.1007/s00209-019-02332-7, arXiv:1803.02854, including AD-regular \(\Rightarrow\) uniform rectifiability.
  - \(\Re(\bar z/z^2)=4k_{-3/4}\) lies in the unresolved window \([-\sqrt2,-t_0]\).
  - Huovinen (PAMS 2001) has an AD-regular example for \(t=-1\). Chunaev–Mateu–Tolsa (arXiv:1607.07663) describe it as follows: "there exists an AD-regular purely unrectifiable set \(E\) with \(0<\mathcal H^1(E)<\infty\) such that the operator \(T_{K_t}\) with \(t=-1\) is \(L^2(\mathcal H^1\lfloor E)\)-bounded".
  - Chunaev–Mateu–Tolsa 2018 list exactly two counterexamples: "\(t=-1\) or \(t=-\tfrac34\Rightarrow\exists\) purely unrectifiable \(E\)" (Huovinen and Jaye–Nazarov).
  - Later analogues (Mateu–Prat 2021; Jaye–Vempati 2024) are not AD-regular or concern even kernels.
- Most recent confirmation of openness: Mattila (CUP 2023) on the Jaye–Nazarov set: "This set is not AD-regular". No AD-regular example appears among the 16 citing works (through 2026).
- Best known results now: AD-regular counterexample only for \(t=-1\); non-AD-regular for \(\bar z/z^2\).
- Searches done: OpenAlex citing P094 (16); arXiv `au:Chunaev` (17), `au:Chunaev AND abs:rectifiability` (3), `au:Mateu AND au:Prat` (11), `abs:"purely unrectifiable" AND abs:"singular integral"` (3), `ti:"Even singular integral operators"` (3), `ti:"Huovinen transform"` (1); zbMATH "purely unrectifiable singular integral bounded" (9); sources of 1803.02854, 1607.07663, 2210.09522 and 2112.00540 grepped; 2026-12-06.
- Attack assessment: precision=precise; tractability=medium; key difficulty=the disc trick behind P094 gives zero lower density, so an AD-regular example needs a 1-dimensional reflectionless template; suggested angle=use the 3-fold symmetry of \(e^{-3i\theta}/r\) (Huovinen-style cancellation from lines at \(120^\circ\)) to build a 1-dimensional self-similar set, or prove AD-regular rigidity for this one kernel.
- 2026-12-22, 03:36 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit, blind reconstruction; sheet N053, `targets/ad-regular-zbar-kernel-2/AUDIT.md`; partial): if \(T_K\), \(K=\bar z/z^2\), is bounded on \(L^2(\mu)\) for an AD-regular \(\mu\) that is not uniformly rectifiable, then some blow-up limit of \(\mu\) is reflectionless with a constant density \(h\) (\(h=\theta^2e^{-4i\alpha}\) on smooth arcs) and is neither contained in a line nor piecewise \(C^1\). So Huovinen's set is no example for this kernel; no self-similar and no uniformly separated Moran set is one either (`targets/ad-regular-zbar-kernel/AUDIT.md`). The "1-dimensional reflectionless template" of the previous line exists: the circles \(|z|=((3-\sqrt5)/2)^i\), \(i\ge0\), with arc length are AD-regular and have vanishing principal value; but they are rectifiable. Open: whether a blow-up limit as above exists; if not, the answer is no. Remark on the evidence above: Huovinen proves principal values a.e. on his set and \(L^2\)-boundedness on a subset of positive length (Theorem 3.1, Corollary 3.8); later papers quote it for the whole set. Searches of 22 December 2026: nothing new on this kernel.
- 2026-12-22, 13:38 PT: literature status unchanged (STILL OPEN). **Stronger result of this project** (hostile audit, blind reconstruction; sheet N053, `targets/ad-regular-zbar-kernel-3/AUDIT.md`; partial): if \(T_K\) is bounded on \(L^2(\mu)\) for an AD-regular \(\mu\) that is not uniformly rectifiable, then some blow-up limit \(\nu\) of \(\mu\) is uniformly non-flat (for some \(c>0\), all \(x\in\operatorname{supp}\nu\), \(r>0\) and all lines \(L\), some point of \(\operatorname{supp}\nu\cap B(x,r)\) has distance \(\ge cr\) from \(L\)) and has constant densities of all orders: \(\bar\partial(tue^{tC})+\partial e^{tC}=t\gamma(t)\bar\partial e^{tC}\), \(C=\frac1z*\nu\), \(u=K*\nu-\lambda\), with an entire function \(\gamma\) of exponential type that is not constant. So no AD-regular purely unrectifiable set with a nearly flat piece in every disc, at a comparable scale, is an example. Open: whether such a \(\nu\) exists; if not, the answer is no. Searches of 22 December 2026 (arXiv, works citing the source and its follow-ups, web): nothing new on this kernel.
- Our progress (verified, from `problems.yaml`): N053 — partial; see [sheet](problems/N053-an-ad-regular-purely-unrectifiable-measure-with/problem.pdf), `targets/ad-regular-zbar-kernel-3/AUDIT.md`.

### P096-Q1: A probabilistic proof of the conditional-gauge upper bound (reverse Jensen)
- Statement: Give a probabilistic proof of the Frazier–Nazarov–Verbitsky bound $\mathbb E_{x,y}[e^{\int_0^\zeta q(X_t)dt}]\le\exp(C\,\mathbb E_{x,y}[\int_0^\zeta q(X_t)dt])$. Here $X$ is Brownian motion (or an $\alpha$-stable process) conditioned to hit $y$ before leaving $\Omega$; $\Omega$ has a quasi-metrically modifiable Green kernel; $q\ge0$; and $\|T\|_{L^2(q)\to L^2(q)}<1$.
- Status: STILL OPEN (a methodological question)
- Evidence:
  - No probabilistic proof was found in the 24 citing works, by fulltext search, or on the web.
  - The conditional-gauge literature proves finiteness/boundedness of the gauge, not this exponential-of-the-mean bound:
    - Chen, TAMS 2002, "Gaugeability and conditional gaugeability";
    - Chen–Song, "General gauge and conditional gauge theorems", Ann. Probab. 2002;
    - Chung–Zhao.
  - Later Verbitsky papers, whose sources I grepped, use only the analytic proof: Grigor'yan–Verbitsky arXiv:1511.03188; Frazier–Verbitsky arXiv:1509.09005 (Ann. Inst. Fourier 2017); Frazier–Verbitsky arXiv:2011.04083 (Schrödinger operators in uniform domains). The last says "the so-called Conditional Gauge Theorem fails in this setup".
- Most recent confirmation of openness: only Frazier–Nazarov–Verbitsky (J. London Math. Soc. 2014, DOI 10.1112/jlms/jdu057): "seems to be new. It would be interesting to see if it has a probabilistic proof." No later restatement was found.
- Best known results now: the analytic proof (FNV 2014, via Neumann-series kernel estimates and the quasi-metric property). Jensen gives the lower bound with $c=1$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P096: 24, titles scanned.
  - OpenAlex fulltext "conditional gauge": 410 (mostly gauge-theory noise).
  - arXiv `all:"conditional gauge"`: 17.
  - arXiv `all:"gauge" AND all:"reverse Jensen"`: ?.
  - zbMATH "conditional gauge Schrodinger Green function estimates": 1.
  - MathOverflow "conditional gauge": 5 (irrelevant).
  - WebSearch "probabilistic proof conditional gauge upper estimate Frazier Nazarov Verbitsky reverse Jensen conditioned Brownian motion": 5 links, none.
- Attack assessment: precision=vague ("a probabilistic proof" is not a well-defined target); tractability in a 2-day intense effort=low–medium; key difficulty=$\mathbb E_{x,y}\int q$ may be unbounded in $(x,y)$, so Khasminskii-type arguments, which need $\sup\mathbb E\int q<1$, do not apply directly; suggested angle=Khasminskii's lemma applied to $h$-transformed path segments, with a path decomposition at the last visits to dyadic Whitney regions, mirroring the quasi-metric iteration.
- Our progress (verified, from `problems.yaml`): N174 — answered; see [sheet](problems/N174-a-probabilistic-proof-of-the-conditional-gauge-u/problem.pdf), `targets/reverse-jensen/AUDIT.md`.

### P097-Q2: Measures in \(\mathbb C\) whose principal-value Cauchy transform vanishes a.e. on the measure
- Statement: describe all finite complex measures \(\nu\) on \(\mathbb C\) with \(\lim_{\varepsilon\to0}\int_{|z-\xi|>\varepsilon}\frac{d\nu(\xi)}{z-\xi}=0\) for \(|\nu|\)-a.e. \(z\). In particular, must a positive such \(\nu\) be \(0\)? (This sub-question is answered negatively, see Evidence; the characterization is open.)
- Status: STILL OPEN.
- Evidence: Tolsa–Verdera, "May the Cauchy transform of a non-trivial finite measure vanish on the support of the measure?" (Ann. Acad. Sci. Fenn. Math. 2006), pose the question and treat measures with linear growth. Melnikov–Poltoratski–Volberg (Publ. Mat. 2008) prove uniqueness theorems under extra hypotheses. Nothing later found; Tolsa ICM 2026 does not mention it. The positive-measure sub-question is answered negatively: the arcsine measure \(d\mu=\pi^{-1}(1-x^2)^{-1/2}\chi_{[-1,1]}(x)\,dx\) (harmonic measure of \([-1,1]\) with pole at infinity) is a nonzero positive measure with vanishing principal-value Cauchy transform on its support. Jaye–Nazarov II (P104, arXiv:1507.08329), Remark 10.3: "We recall from [MPV] that this measure has the property that the principal value of the one dimensional Riesz transform of \(\mu\) is equal to zero on \(\operatorname{supp}(\mu)\)." Here [MPV] is Melnikov–Poltoratski–Volberg, "Uniqueness theorems for Cauchy integrals", Publ. Mat. 52 (2008), no. 2, 289–314, arXiv:0704.0621.
- Most recent confirmation of openness: the catalogue source (JN I = P097, J. Anal. Math. 2018) is the latest statement found.
- Best known results now: partial results under linear growth (Tolsa–Verdera) and uniqueness theorems under extra hypotheses (Melnikov–Poltoratski–Volberg). Nonzero positive examples exist (the arcsine measure, MPV 2008), so what is open is the characterization.
- Searches done: OpenAlex citing P097 (11+4); WebSearch (Cauchy transform vanishing on support / principal value / finite measure); 2026-12-06.
- Attack assessment: precision=vague as a classification (the positive-measure sub-question is answered negatively by the arcsine measure); tractability=low; key difficulty=no growth control; suggested angle=positive measures without growth, via Tolsa's Cotlar-type inequality.
- 2026-12-22, 06:25 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit and blind reconstruction VALID; sheet N054, `targets/pv-cauchy-measures-2/AUDIT.md`; partial): every solution, positive or complex, is a sum of point masses and of a measure \(g\,\mathcal H^1\) on countably many rectifiable curves, and a Borel set carries a non-zero complex solution without atoms if and only if it is not purely unrectifiable. This contains the result of 21 December for positive measures (`targets/cauchy-pv-zero-density/AUDIT.md`). Open: a description of all weights \(g\) on a given rectifiable set, and of the sets that carry positive solutions.
- 2026-12-22, 09:16 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit and two blind reconstructions VALID; sheet N054, `targets/pv-cauchy-measures-3/AUDIT.md`; partial): a complex measure without atoms has this property if and only if it is a limit in total variation of explicit ones, with \(\mathcal C\nu=P\prod_i((z-a_i)(z-b_i))^{-1/2}\) on finitely many disjoint arcs; a positive measure without atoms if and only if it is such a limit of positive explicit ones after small Lipschitz motions of the plane. On a line the positive measures without atoms with this property are described completely, which answers the Question of Melnikov, Poltoratski and Volberg (2008, p. 306) on comb-like domains. Open: which rectifiable sets carry positive measures with this property; a characterization of the measures with atoms. (This replaces the list of open points in the preceding line.)
- 2026-12-22, 13:41 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit and blind reconstruction VALID; sheet N054, `targets/pv-cauchy-measures-4/AUDIT.md`; partial): there is no Borel criterion for the sets that carry non-zero positive measures without atoms with this property: the compact sets that carry one form a complete analytic family, even among the sets of finite length on countably many concentric circles. Every short circular arc, which alone carries no such measure, becomes the carrier of one after adding countably many arcs of arbitrarily small total length. Pull-backs of such measures with compact support from the line under non-constant polynomials have the property. Open: the measures with atoms; a description of the positive measures off a line beyond approximation; explicit answers for special classes of sets (smooth arcs, finite unions of arcs, subsets of real-algebraic curves). (This replaces the list of open points in the preceding line.)
- Our progress (verified, from `problems.yaml`): N054 — partial; see [sheet](problems/N054-measures-in-c-whose-principal-value-cauchy-trans/problem.pdf), `targets/pv-cauchy-measures-4/AUDIT.md`.

### P099-Q1 / P109-Q1: is \([w]_{A_1}\log[w]_{A_1}\) sharp for the weighted weak-type norm (Hilbert transform; dyadic martingale transforms)?
- Statement: with \(\varphi_T(Q)=\sup_{[w]_{A_1}\le Q}\|T\|_{L^1(w)\to L^{1,\infty}(w)}\) and the upper bound \(\varphi_T(Q)\lesssim Q\log(e+Q)\) (Lerner–Ombrosi–Pérez, Math. Res. Lett. 16 (2009)), is \(\varphi_T(Q)\gtrsim Q\log(e+Q)\)? Here \(T\) is the Hilbert transform or a dyadic martingale transform with dyadic \(A_1\). Equivalently, what is the sharp power \(\alpha\) in \(C(Q)\asymp Q\log^\alpha Q\)?
- How each formulation differs:
  - P099-Q1 (2015) asks about both the Hilbert transform and the martingale transform with \(\varepsilon_J=\pm1\).
  - P109-Q1 (2018) asks for the sharp power of \(\log Q\) for the dyadic constant \(C(Q)\), with the supremum over \(|\varepsilon_J|\le1\). That supremum contains the \(\pm1\) case, so lower bounds transfer.
  - The upper bound \(cQ\log Q\) holds in both settings (P109 Theorem 1.2).
- Status: SOLVED (\(\alpha=1\) in both settings).
- Evidence:
  - Hilbert transform: Lerner–Nazarov–Ombrosi (= P119), "On the sharp upper bound related to the weak Muckenhoupt–Wheeden conjecture", Anal. PDE 13 (2020) 1939–1954, arXiv:1710.07700, doi 10.2140/apde.2020.13.1939. Theorem: "There exists \(c'>0\) such that for all \(t\ge1\), \(\varphi_H(t)\ge c't\log(e+t)\)".
  - Martingale transforms: Osękowski, "Explicit counterexamples to the weak Muckenhoupt–Wheeden conjecture", Math. Z. 298 (2021) 1727–1734, doi 10.1007/s00209-020-02656-9.
    - Theorem 1.1 assumes that \(w\{x\in[0,1):T_\varepsilon f\ge1\}\le\varphi([w]_{A_1})\int|f|w\) holds for a nondecreasing \(\varphi\), for every sign sequence \(\varepsilon\in\{-1,1\}\), and for all \(f\) and dyadic \(A_1\) weights \(w\), with \([w]_{A_1}=\|M_dw/w\|_\infty\).
    - Under that assumption, \(\liminf_{c\to\infty}\varphi(c)/(c\log c)\ge1/432\).
    - The normalization is the same as P109's (1.1) with \(I=[0,1)\), \(\lambda=1\).
  - Also: Paata Ivanisvili–Volberg, "Martingale transform and square function: some weak and restricted weak sharp weighted estimates", arXiv:1711.10578 (2017; unrefereed, no journal reference). Theorem 3.2 gives \(c[w]_{A_1^d}\log[w]_{A_1^d}\) for martingale transforms, following P119.
- Most recent confirmation of openness: not applicable (closed). Osękowski, arXiv:2609.14430 (2026), on the Lerner–Ombrosi–Pérez bound: "Furthermore, it turns out that the \(L\log L\) dependence on the \(A_1\) characteristic in (sss) is optimal (cf. [LNO])."
- Best known results now: \(\varphi_H(Q)\asymp Q\log(e+Q)\) and \(C(Q)\asymp Q\log(e+Q)\). The best explicit constant in the dyadic lower bound is \(1/432\) (Osękowski).
- Searches done:
  - OpenAlex: citing P099 (25), P109 (19), P119 (33); full text "weak Muckenhoupt-Wheeden conjecture" (32).
  - arXiv: `weak Muckenhoupt Wheeden` (8), `"weak Muckenhoupt-Wheeden"` (1).
  - zbMATH: `ti:"Muckenhoupt-Wheeden" & py:2018-2026` (7).
  - WebSearch (Osękowski explicit counterexamples).
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (closed); key difficulty=none left; suggested angle=none (at most, optimize the constant \(1/432\)).

### P099-Q2: does allowing multipliers \(|\varepsilon_J|\le1\) instead of \(\pm1\) change the weighted weak-type norm?
- Statement: for each \(Q\), is \(\sup_{|\varepsilon_J|\le1}\) of the weighted weak-type constant over \([w]_{A_1}\le Q\) equal to the supremum over \(\varepsilon_J\in\{-1,1\}\)?
- Status: PARTIALLY SOLVED (equal up to an absolute factor, both \(\asymp Q\log Q\); exact equality known only without weights).
- Evidence:
  - P109 §2.6 (Stein–Weiss lemma, valid for any measure; E. M. Stein and N. J. Weiss, "On the convergence of Poisson integrals", Trans. Amer. Math. Soc. 140 (1969), 35–54, DOI 10.1090/S0002-9947-1969-0241685-X, which P109's bibliography prints as "J. N. Weiss", 1960, 39–54): the \([-1,1]\) supremum is at most an absolute constant, \(2(2+\log2\cdot\sum_kk2^{-k})\), times the \(\pm1\) supremum. Both are \(\asymp Q\log Q\) (previous block).
  - Exact equality in the unweighted case:
    - P109 Corollary 2.7 ("the fact of this coincidence is absolutely not evident").
    - Reznikov–Volberg, "The weak type estimates of two different martingale transforms coincide", Trends in Mathematics (2019) 259–274, doi 10.1007/978-3-030-14640-5_11.
  - The motivation in P099 (turning the \(2/7\) exponent into an unconditional \(\pm1\) statement) is moot now that \(\alpha=1\) is known for \(\pm1\).
- Most recent confirmation of openness: none. No paper after 2019 addresses exact equality with weights.
- Best known results now: comparability with an absolute constant; exact equality for Lebesgue measure.
- Searches done:
  - OpenAlex: citing P099 (25) and P109 (19).
  - WebSearch "Reznikov Volberg weak type estimates of two different martingale transforms coincide".
  - zbMATH: `ti:"weak weighted" & ti:martingale` (1).
  - All on 2026-12-06.
- Attack assessment: precision=precise (exact equality); tractability in a 2-day intense effort=low; key difficulty=the weak-type quantity is not convex in \(\varepsilon\), and the unweighted proof uses the exact Bellman function, which is unknown with weights (P109-Q2);
  suggested angle=low priority, since the growth question is settled.
- 2026-12-22: **settled by this project, for both forms of the weak-type norm** (sheet N026; hostile audit and blind reconstruction VALID, `targets/weak-type-multipliers/AUDIT.md`). For every \(Q\ge1\) the best constant over all \([w]_{A_1}\le Q\) is the same for \(\varepsilon_J=\pm1\) and for \(|\varepsilon_J|\le1\), in the estimate \(w\{T_\varepsilon\varphi>\lambda\}\le\frac C\lambda\int|\varphi|w\) of the source (one-sided level sets, P099 (3.2) and P109 (1.1)) and for the quasi-norm of \(L^{1,\infty}(w)\) (level sets \(\{|T_\varepsilon\varphi|>\lambda\}\)), on \(\mathbb R\) and on one dyadic interval; the Bellman functions of the two classes coincide. The two constants are equal even for every single weight \(w\) (found at the second paper audit, checked by one more reader). Paper: `paper/weak-type-multipliers` (final). Three web searches of 2026-12-22 for the statement on a single weight: nothing found. Literature status unchanged (PARTIALLY SOLVED).
- Our progress (verified, from `problems.yaml`): N026 — answered; see [sheet](problems/N026-does-allowing-multipliers-j-1-instead-of-1-chang/problem.pdf), `targets/weak-type-multipliers/AUDIT.md`.

### P099-Q3 / P109-Q2: a Bellman function for the weighted weak-type estimate (sharp supersolution; Monge–Ampère problem for \(\mathbf B_Q\))
- Statement:
  - P099-Q3: find a function \(B(F,f,\lambda,w,m)\) on the natural domain with the bi-concavity and obstacle properties of P099 §4, of size \(\lesssim Q\log Q\cdot F/\lambda\). This would be a Bellman-function proof of the sharp upper bound.
  - P109-Q2: determine the exact five-variable Bellman function \(\mathbf B_Q(x_1,\dots,x_5)=\sup\frac1{|I|}w\{\psi\ge0\}\) by solving the associated Monge–Ampère boundary-value problem.
- How each formulation differs: P099-Q3 asks for any supersolution of the sharp size, i.e. a Bellman proof of the Lerner–Ombrosi–Pérez bound. P109-Q2 asks for the exact function, which would also give exact constants, and hence P099-Q2 with weights.
- Status: STILL OPEN.
- Evidence:
  - No construction of either object was found. The upper bound \(Q\log Q\) is known only via Lerner–Ombrosi–Pérez-type and sparse arguments.
  - Related Bellman-function works with different targets:
    - Osękowski, "A weighted weak-type bound for Haar multipliers", Proc. Roy. Soc. Edinburgh A 148 (2018) 643–658, doi 10.1017/s0308210517000415. This treats the dual Fefferman–Stein-type problem \(w(|T_\varepsilon f|\ge\lambda)\lesssim\lambda^{-1}\int|f|M_rw\), via a Bellman function plus extrapolation.
    - Holmes Fay–Rey–Škreb, "Sharp restricted weak-type estimates for sparse operators", J. Funct. Anal. (2025), doi 10.1016/j.jfa.2025.110854, arXiv:2403.06751.
    - Holmes Fay–Pence–Small–Zhou, "The Bellman function for level sets of sparse operators", IMRN (2026), doi 10.1093/imrn/rnag044, arXiv:2506.12315. This is unweighted.
    - Vasyunin–Volberg, "The Bellman function technique in harmonic analysis" (book, 2020), doi 10.1017/9781108764469.
- Most recent confirmation of openness: no 2023–2026 statement found. The latest is the source, P109 (Anal. PDE 2018): "for now this task is too difficult for us".
- Best known results now: \(C(Q)\asymp Q\log Q\) by non-Bellman methods; the seven structural properties of \(\mathbf B_Q\) listed in P109 §3.1.
- Searches done:
  - OpenAlex: citing P099 (25), P109 (19); full text "weighted weak type" + "martingale transform" + "Bellman" (2019–2026, 8).
  - arXiv: `Bellman function weak type A_1 weight martingale` (0), `Monge-Ampere Bellman weighted martingale transform` (0), `Muckenhoupt-Wheeden Bellman` (2).
  - WebSearch "Bellman function proof weighted weak type (1,1) martingale transform A_1 …" and the Osękowski 2017/2018 queries.
  - All on 2026-12-06.
- Attack assessment: precision=semi (P109-Q2 is well defined but "solve" is open-ended); P099-Q3=vague; tractability in a 2-day intense effort=low; key difficulty=five variables, a non-standard splitting concavity and an obstacle condition, with no known exact solution even for simpler weighted weak-type problems;
  suggested angle=build an explicit supersolution of size \(Q\log Q\) by turning the sparse proof into a Bellman function. Start from the sparse level-set Bellman functions of Holmes Fay et al. and add the weight variables \((w,m)\).
- 2026-12-22: **P099-Q3 settled by this project; P109-Q2 (the exact function) stays open** (sheet N027; hostile audit and blind reconstruction VALID, `targets/weak-type-supersolution/AUDIT.md`). An explicit \(B(F,f,\lambda,w,m)\) dominates \(N_0\), satisfies the one-step inequality for all \(|\varepsilon_J|\le1\) (means in \(F,f,\lambda,w\), minimum in \(m\), \(|\lambda_+-\lambda_-|\le|f_+-f_-|\)) and \(B\le174\,Q\log(1+Q)\,F/\lambda\). Correction to the line on the best known results: a proof of the upper bound by explicit Bellman functions for the dual \(L^p\) problem and extrapolation was already in Osękowski, Mathematika 63 (2017), Theorem 5.3. Literature status unchanged.
- 2026-12-22, 03:17 PT: **leading term of \(C(Q)\) found by this project** (sheet N027; hostile audit and blind reconstruction VALID, `targets/weak-type-supersolution/AUDIT.md`, Part 2): \(C(Q)/(Q\log Q)\to4/(8-e)=0.7573\ldots\) as \(Q\to\infty\), for \(|\varepsilon_J|\le1\) and for \(\varepsilon_J=\pm1\), one- and two-sided level sets. Before: \(C(Q)\asymp Q\log Q\), \(\liminf\ge1/432\) (Osękowski 2021). P109-Q2 stays open: \(\mathbf B_Q\) and \(C(Q)\) for fixed \(Q\).
- Our progress (verified, from `problems.yaml`): N027 — partial; see [sheet](problems/N027-a-bellman-function-for-the-weighted-weak-type-es/problem.pdf), `targets/weak-type-supersolution/AUDIT.md`.

### P100-Q1: Is the nodal domain containing the origin a.s. of finite volume? Tails of $\operatorname{vol}(G_0)$
- Statement: For a stationary Gaussian $F$ on $\mathbb R^m$ satisfying $(\rho1)$–$(\rho4)$, with $G_0$ the nodal domain containing $0$: is $\mathbb P\{\operatorname{vol}(G_0)<\infty\}=1$, and what are the tails of $\mathbb P\{\operatorname{vol}(G_0)>t\}$?
- Status: PARTIALLY SOLVED
- Evidence:
  - $m\ge3$, negative in general: Duminil-Copin, Rivera, Rodriguez, Vanneuville, "Existence of an unbounded nodal hypersurface for smooth Gaussian fields in dimension d≥3", Ann. Probab. 51 (2023), DOI 10.1214/22-aop1594, arXiv:2108.08008; erratum Ann. Probab. 2024, DOI 10.1214/23-aop1661. For Bargmann–Fock and other positively correlated fields with fast decay, $\ell_c(d)>0$, so $\{F>0\}$ percolates and $\mathbb P\{\operatorname{vol}(G_0)=\infty\}>0$.
  - $m=2$ with nonnegative covariance (plus symmetry), positive: Alexander, Ann. Probab. 24 (1996) (bounded level lines); quantitatively, Beffara–Gayet, Publ. Math. IHÉS 126 (2017) (RSW), whose polynomial one-arm decay gives $\mathbb P\{\operatorname{vol}(G_0)>t\}\le t^{-c}$ (my inference from $\operatorname{vol}\le\operatorname{diam}^2$).
  - $m=2$ for oscillating fields, open: notably the random plane wave. MRV (Ann. Probab. 2023) state the absence of unbounded nodal components as a conjecture and prove only the half-plane, slab and quarter-plane versions.
- Most recent confirmation of openness: Muirhead & Wigman, PTRF (2025): "for the band-limited random plane waves h_α (in particular, the notoriously difficult monochromatic case h_1), it is not known whether there is percolation at criticality".
- Best known results now: $m\ge3$, negative for Bargmann–Fock and positively correlated fields; $m=2$ with $K\ge0$, finite a.s. with polynomial tails (exponent not quantified); random plane wave, open beyond half-plane results.
- Searches done: P100 citing works (162, scanned); arXiv `all:"random plane wave" AND all:percolation` 2, `all:"Russo-Seymour-Welsh" AND all:"random plane wave"` 1; zbMATH "random plane wave percolation" 10; WebSearch "random plane wave nodal lines bounded 'no percolation at criticality' proof" (5); Beliaev's survey (Probab. Surveys 2023). Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (random plane wave case); key difficulty=no FKG and no quasi-independence at criticality for sign-changing, slowly decaying correlations;
  suggested angle=push MRV's Harris-type half-plane argument towards full-plane non-percolation for $D_4$-symmetric fields.
- 2026-12-22: status unchanged (PARTIALLY SOLVED); partial result of this project for $m=2$, hostile audit and blind reconstruction passed (sheet N093; `targets/nodal-domain-bounded/AUDIT.md`): if $c_1\rho_0\le\rho\le c_2\rho_0$ for a measure $\rho_0$ with nonnegative Fourier transform (8 moments, no atoms, density bounded below near $0$), then a.s. all nodal domains and level lines are bounded; the covariance itself may change sign, for example $(b-|x|^2)e^{-|x|^2/2}$, $b>2$. With the symmetries of the square and $k=O(|x|^{-\beta})$, $\beta>4$: box-crossing property at level $0$ and $\mathbb P\{\operatorname{vol}(G_0)>t\}\le Ct^{-c}$. The random plane wave is not covered and stays open. Correction to the lines above: Alexander's theorem needs no symmetry; the additive planar fields of Muirhead (2022) are a further known case with a sign-changing covariance.
- 2026-12-22 (second entry): status unchanged (PARTIALLY SOLVED); partial result of this project for the plane cut along a ray, hostile audit and blind reconstruction passed (sheet N093, Theorems A and B; `targets/nodal-slit-plane/AUDIT.md`, `targets/nodal-half-plane/AUDIT.md`): if $\rho$ has no atoms and six moments and the law is invariant under one rotation by an angle that is not a multiple of $\pi$ (random plane wave included), or if a.s. at most one component of $\{F>0\}$ is unbounded, then a.s. for all rays $r$ simultaneously all components of $\{F\ne0\}\setminus r$ are bounded; with a reflection symmetry every path to infinity in a nodal domain winds infinitely often in both directions. Rates in half-planes for isotropic fields with spectrum in an annulus. The random plane wave in the whole plane stays open. Correction to the lines above: in half-planes and quarter-planes MRV treat only components that meet the boundary (Section 4.2; for slabs all nodal lines).
- 2026-12-22 (third entry): status unchanged (PARTIALLY SOLVED); partial result of this project on part (b), hostile audit and blind reconstruction passed (sheet N093, items (4) and (5); `targets/nodal-domain-tail/AUDIT.md`): for additive planar fields $g_1(x_1)+g_2(x_2)$ with equal variances, sign changes allowed, $P\{\operatorname{diam}G_0>R\}=R^{-\eta+o(1)}$ and $P\{\operatorname{vol}G_0>t\}=t^{-\eta/(2-\eta)+o(1)}$ with $\eta=(5-\sqrt{13+4\sqrt5})/2=0.1578$. These fields are degenerate (spectral measure on two lines); boundedness was known (Muirhead 2022). For the random plane wave only lower bounds: $P\{\operatorname{diam}G_0>R\}\ge c_\varepsilon R^{-1-\varepsilon}$, the unbounded case not excluded. Upper bounds for the random plane wave stay open.
- 2026-12-22 (fourth entry): status unchanged (PARTIALLY SOLVED); conditions for part (a) by this project (sheet N093, items (6)–(9); `targets/nodal-whole-plane/AUDIT.md`; hostile audit and blind reconstruction passed, item (8) for $k\ge5$ checked by the audit only): for every planar stationary Gaussian field whose spectral measure has a finite sixth moment and no atoms and is not carried by a line, (a) holds if for one $\tau>1$ and arbitrarily large $r$ four nodal arcs cross $\{r\le|x|\le\tau r\}$ with probability at most $1/(30\tau)$. The condition is not known for the random plane wave; (a) in the whole plane stays open for it.
- Our progress (verified, from `problems.yaml`): N093 — partial; see [sheet](problems/N093-is-the-nodal-domain-containing-the-origin-a-s-of/problem.pdf), `targets/nodal-slit-plane/AUDIT.md`.

### P100-Q2: Variance of the total number of nodal components for tame ensembles on manifolds
- Statement: For a tame parametric Gaussian ensemble $(f_L)$ on a compact $X^m$ with $n_\infty(X)>0$ (Kostlan with $L=\sqrt n$, random spherical harmonics, trigonometric), find the asymptotics of $\operatorname{Var}N(f_L)$, or at least nontrivial bounds; the guess is $\asymp L^m$.
- Status: PARTIALLY SOLVED
- Evidence: The Euclidean counterpart (counts in growing domains for stationary fields, NS16's own setting) is solved for short-range fields:
  - BMM, Ann. Probab. 2024 (arXiv:2205.09085): CLT with $\operatorname{Var}\asymp R^d$ and $\sigma>0$ at every level, nodal included, for $q*W$ with $\beta>9d$ and $\int q>0$;
  - BMM, Ann. IHP 2025 (arXiv:2303.07823): $\operatorname{Var}/R^d\to\sigma^2\ge0$ for integrable covariance, and an $R^{(3d+1)/2}$ bound in the monochromatic case;
  - McAuley, arXiv:2601.04002 (2026): variance asymptotics, distributional and almost-sure CLT, moment bounds.
  
  On manifolds, results are weak: $\operatorname{Var}\ge L^\sigma$ (small $\sigma$) for regular isotropic ensembles on $\mathbb S^2(L)$ and for spherical harmonics (NS 2020 = P127), and $\operatorname{Var}\lesssim n^{4-2/15}$ for spherical harmonics. Nothing was found for Kostlan on $\mathbb S^m$ or for trigonometric ensembles on $\mathbb T^m$.
- Most recent confirmation of openness: McAuley, arXiv:2601.04002 (Jan 2026): "the covariance formula in [bmr20] was actually proven on general manifolds, which may offer a route to establishing limit theorems for ensembles of Gaussian fields on manifolds with suitable stationary local limits". BMM 2025 also ask: "Is the constant σ² ≥ 0 in Theorem [Asymptotic] strictly positive in general?"
- Best known results now: as above. Proved: Euclidean short-range fields. Open: every compact-manifold ensemble listed (Kostlan, spherical harmonics, trigonometric) and all long-range Euclidean fields.
- Searches done: P100 citing works (162); zbMATH "number of nodal domains variance" 4; OpenAlex full-text "Nazarov-Sodin constant" 8; WebSearch "variance number of nodal domains random spherical harmonics Bogomolny-Schmit n^2 proof" (5); TeX sources of arXiv:2205.09085, 2303.07823 and 2601.04002 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium-low; key difficulty=transferring the martingale, pivotal-measure and quasi-association machinery to curved, non-stationary settings with $L$-dependent kernels;
  suggested angle=Kostlan on $\mathbb S^2$ (local limit Bargmann–Fock): prove $\operatorname{Var}N(f_n)\sim\sigma^2n$ with $\sigma>0$, using BMR's manifold covariance formula and BMM's Euclidean argument in charts, as McAuley suggests.
- 2026-12-22, 03:06 PT: status unchanged (PARTIALLY SOLVED). Lower bound for isotropic ensembles on $\mathbb S^2(L)$ (this project; sheet N094, item (10); `targets/nodal-variance-lower/AUDIT.md`, part G; hostile audit and blind reconstruction, both VALID): for every regular ensemble of Nazarov–Sodin (2020) with covariance $K_L$ and decay exponent $\gamma$, $\operatorname{Var}N(f_L)\ge cL^2/(1+Q_L)$, $Q_L=\int K_L(x_0,y)^2dy$; so $\ge cL^{2\gamma}$, $cL^2/\log L$, $cL^2$ for $\gamma<1$, $=1$, $>1$ (before: $L^\sigma$ with an unquantified $\sigma>0$). The question of Beliaev–McAuley–Muirhead (2025) quoted above, whether $\sigma^2>0$ always, has the answer yes (sheet N225, Theorem B).
- 2026-12-22, 06:03 PT: **SOLVED by this project in the sense of the source, which asks for "an asymptotic formula (or even a decent estimate)"** (sheet N094, Theorems 1–6; `targets/nodal-variance-general/AUDIT.md`, part N094; hostile audits and blind reconstructions, all VALID). Literature status unchanged (PARTIALLY SOLVED). Let $B_L$ be the Bessel constant of the ensemble (the best constant in $\sum_p\sup_{B(p,1/L)}|h|^2\le B_L\|h\|^2$ for $h$ in the reproducing kernel space and $1/L$-separated points $p$; bounded, roughly, if the spectral density in the scale $1/L$ is bounded). If the kernels are bounded in $C^{3,3}$ in the scale $1/L$ and uniformly non-degenerate, then $\operatorname{Var}N(f_L)\le CB_LL^m$. If they are even bounded in $C^{4,4}$, $B_L$ is bounded, the correlations are uniformly square integrable at large distances and the local limits have a spectral measure bounded below on some open set, then $\operatorname{Var}N(f_L)\sim\sigma^2L^m$ with $\sigma^2>0$, and a central limit theorem holds: Kostlan's ensemble and trigonometric polynomials (both examples of the source), random real algebraic hypersurfaces, band-limited functions on every closed manifold. For all tame ensembles $\operatorname{Var}N(f_L)=o(L^{2m})$ if the kernels are smooth enough, and nothing better is true for the whole class. Lower bound $c/\iint K_L^2$ under a non-degeneracy at pairs of points. So the lines "Best known results now" and "Open" above are outdated. Still open: the exact order for ensembles with unbounded $B_L$: random spherical harmonics ($cn^{m-1}\le\operatorname{Var}\le Cn^{m+1}$ on $\mathbb S^m$; $Cn^{5/2}$ for $m=2$, sheet N096), monochromatic windows, arithmetic random waves. Searches of 22 December 2026: `audit_hostile_A.md`, A.7; `audit_hostile_B.md`, Section 5.
- Our progress (verified, from `problems.yaml`): N094 — answered; see [sheet](problems/N094-variance-of-the-total-number-of-nodal-components/problem.pdf), `targets/nodal-variance-general/AUDIT.md`.

### P100-Q3: Exponential concentration of the number of nodal components
- Statement: (a) Show $\mathbb P\{|N_S(R;F)/\operatorname{vol}S(R)-\nu|>\varepsilon\}\le C(\varepsilon)e^{-c(\varepsilon)R^m}$ for stationary Gaussian $F$ on $\mathbb R^m$ (for $m=1$: zeros of stationary processes). (b) Show the same for tame ensembles that are not Laplace eigenfunctions, e.g. Kostlan with rate $e^{-cn^{m/2}}$, or trigonometric ensembles.
- Status: PARTIALLY SOLVED
- Evidence:
  - $m=1$, done: Basu–Dembo–Feldheim–Zeitouni, "Exponential concentration for zeroes of stationary Gaussian processes", IMRN 2020, DOI 10.1093/imrn/rny277, arXiv:1709.06760. Hypotheses: integrable covariance with compactly supported spectral measure, or exponential spectral moments plus regularity.
  - Trigonometric ensemble in 1D: Nguyen–Zeitouni, Ann. IHP Probab. Stat. 2024, DOI 10.1214/23-aihp1366, arXiv:1912.12051 (exponential concentration for real roots; i.i.d. bounded or log-Sobolev coefficients, Gaussian included). Aguirre–Nguyen–Wang, EJP 2025, DOI 10.1214/25-ejp1383, give concentration for several 1D polynomial models; I did not check whether this includes $e^{-c\sqrt n}$ for 1D Kostlan.
  - $m\ge2$: exponential concentration is known only for eigenfunction ensembles: spherical harmonics (NS 2009), arithmetic waves (Rozenshein 2017), and the planar monochromatic wave on growing balls (Priya 2026).
  - General stationary fields with $m\ge2$: only polynomial or stretched-exponential lower-tail bounds (Rivera–Vanneuville, AIHP 2019; Beliaev–Muirhead–Rivera, Ann. Probab. 2020; for Bargmann–Fock about $e^{-cR}$ rather than $e^{-cR^2}$), and super-polynomial two-sided bounds via moments (McAuley 2026).
- Most recent confirmation of openness: McAuley, arXiv:2601.04002 (Jan 2026): "This was subsequently adapted to fields on Euclidean space and the torus [pri20], although both works rely heavily on specific properties of Laplace eigenfunctions. For general Gaussian fields, somewhat weaker lower concentration bounds were proven [rv19,bmr20]."
- Best known results now: $m=1$, exponential concentration (stationary processes; trigonometric polynomials). $m\ge2$: exponential concentration for eigenfunction fields only; otherwise $O(R^{-N})$ concentration and stretched-exponential lower tails.
- Searches done: OpenAlex searches "Concentration of the number of real roots of random polynomials" (2 read) and "Exponential concentration for the number of roots of random trigonometric polynomials" (2 read); P100 citing works (162); WebSearch "exponential concentration number of nodal components Kostlan stationary Gaussian field dimension two" (5). Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=NS's argument uses the rigidity of eigenfunctions (Helmholtz equation, stability under small $L^2$ perturbations), which general fields lack;
  suggested angle=Bargmann–Fock in $m=2$: combine Gaussian concentration in the white-noise representation with a quantitative $C^2$-stability bound for $N$ off a small exceptional set. Even $e^{-cR^{1+\delta}}$ for the lower tail would be new.
- 2026-12-22: literature status unchanged (PARTIALLY SOLVED). Solved by this project for the two ensembles that the source treats as examples and for their limit fields, in every dimension $m\ge2$, in both directions and at the natural speed (hostile audit and blind reconstruction passed; sheet N095, items (29) and (30); `targets/nodal-upper-tail-high-dimension/AUDIT.md`). (b) Kostlan's ensemble on $\mathbb S^m$ with rate $e^{-cn^{m/2}}$; trigonometric ensembles on $\mathbb T^m$ and band-limited ensembles on $\mathbb T^m$ and $\mathbb S^m$ with rate $e^{-cT^m}$. (a) Rate $e^{-cR^m}$ at every level for spectral densities between two Gaussians (Bargmann–Fock), for bounded, compactly supported spectral densities that are bounded below on a ball, for kernels $q$ holomorphic in a strip with $\int e^{-b|\xi|}|\hat q(\xi)|^{-2}d\xi<\infty$, and for spectral densities comparable to $|\xi|^{-2s}$ at infinity, $s>\frac m2+2$. Under $(\rho1)$–$(\rho3)$ alone (a) is false (items (18), (23) of the sheet). Open: the upper tail at the natural speed for real sections of $L^d$ over other real projective manifolds, for band-limited ensembles on other closed manifolds and for clusters of $-\Delta+V$; a necessary and sufficient condition on $\rho$. Searches of 22 December 2026 (arXiv, about 25 queries by several readers; web): no upper tail near the mean outside eigenfunction ensembles for $m\ge2$ except McAuley's super-polynomial bounds, which need fast decay of the covariance and, for $m\ge3$, a hypothesis on arm events.
- Our progress (verified, from `problems.yaml`): N095 — answered; see [sheet](problems/N095-exponential-concentration-of-the-number-of-nodal/problem.pdf), `targets/nodal-upper-tail-high-dimension/AUDIT.md`.

### P102-Q1: Haagerup-tensor triple operator integrals, $\mathbf S_p\times\mathbf S_q\to\mathbf S_r$ when $\frac1p+\frac1q>\frac12$
- Statement: Let $\Psi\in L^\infty\otimes_{\rm h}L^\infty\otimes_{\rm h}L^\infty$, $T\in\mathbf S_p$, $R\in\mathbf S_q$, with $\frac12<\frac1p+\frac1q\le1$. Must $\iiint\Psi\,dE_1\,T\,dE_2\,R\,dE_3\in\mathbf S_r$, with $\frac1r=\frac1p+\frac1q$?
- Status: SOLVED
- Evidence: A. B. Aleksandrov, V. V. Peller, "Multiple operator integrals, Haagerup and Haagerup-like tensor products, and operator ideals", Bull. LMS 49 (2017), DOI 10.1112/blms.12034, arXiv:1603.04910, zbMATH 1441.47022.
  - Thm 3.1, with $m=3$: if $p,q\in[2,\infty]$, the integral lies in $\mathbf S_r$, $\frac1r=\frac1p+\frac1q$, with norm $\le\|\Psi\|_{\rm h}\|T\|_{\mathbf S_p}\|R\|_{\mathbf S_q}$. They credit an anonymous referee for the extension to $p,q\ge2$.
  - Thm 4.1: the optimal ideal is $\mathbf S_r$ with $\frac1r=\frac1{p^\sharp}+\frac1{q^\sharp}$, where $p^\sharp=\max\{p,2\}$. Hence the property fails whenever $\min\{p,q\}<2$.
  - So the answer is yes for $p,q\ge2$ (e.g. $p=q=3$) and no if $\min\{p,q\}<2$. The positive results in the same paper that allow $p<2$ concern Haagerup-like tensor products ($L^\infty\otimes_{\rm h}L^\infty\otimes^{\rm h}L^\infty$), a different class.
- Most recent confirmation of openness: not applicable.
- Best known results now: complete answer as above.
- Searches done (2026-12-06):
  - OpenAlex citing works of P102: 27, titles scanned.
  - arXiv `all:"Haagerup tensor product" AND all:"operator integrals"`: 2.
  - OpenAlex fulltext "triple operator integrals Haagerup tensor product": 0.
  - zbMATH "triple operator integrals Haagerup tensor product": 3.
  - WebSearch "Haagerup tensor product triple operator integrals S_p S_q into S_r 1/r=1/p+1/q Aleksandrov Peller": 5 links.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none; suggested angle=none.

### P102-Q2: Hilbert–Schmidt Lipschitz estimate for Lipschitz functions of noncommuting pairs
- Statement: For Hermitian $N\times N$ pairs, with $f(A,B)=\sum f(a_i,b_k)P_iQ_k$, is there an absolute $C$ (independent of $N$) such that $\|f(A_1,B_1)-f(A_2,B_2)\|_{\mathbf S_2}\le C\|f\|_{\rm Lip}\max\{\|A_1-A_2\|_{\mathbf S_2},\|B_1-B_2\|_{\mathbf S_2}\}$ for all Lipschitz $f$ on $\mathbb R^2$?
- Status: SOLVED (negative)
- Evidence:
  - The published version of the paper itself, Aleksandrov–Nazarov–Peller, Adv. Math. 295 (2016) 1–52, DOI 10.1016/j.aim.2016.02.030, contains a construction, due to an anonymous referee, showing that no such estimate holds. arXiv:1505.07173 has only v1, which still poses the Problem (7.5).
  - Source: Aleksandrov–Peller, "Functions of perturbed pairs of noncommuting contractions", Izv. Math. 84 (2020), no. 4, DOI 10.1070/IM8876, arXiv:1808.08566:
    - "it was observed by the anonymous referee of [ANP] that unlike in the case of commuting self-adjoint operators, there is no Lipschitz type estimates for $\|f(A_1,B_1)-f(A_2,B_2)\|_{\mathbf S_2}$ for Lipschitz functions $f$ on $\mathbb R^2$, see [ANP]";
    - "The construction is given in [ANP]. We conjecture that the same result must hold in the case of functions of noncommuting contractions."
  - I could not view the published construction itself (the publisher page timed out).
  - Peller's survey (arXiv:2402.09853) and Aleksandrov–Peller arXiv:2608.16731 (2026) discuss only $B^1_{\infty,1}$ estimates.
- Most recent confirmation of openness: not applicable. Residuals:
  - (settled 2026-12-22) the growth in $N$ of the best constant: it has the exact order $\sqrt N$, by an elementary example and a trivial upper bound (remark of this project with complete proof, `catalog/recheck/sheetcheck_f.md`, Section 4; the example is also an independent proof of the negative answer);
  - the Aleksandrov–Peller conjecture for noncommuting contractions (2019).
- Best known results now:
  - Lipschitz-type estimates hold in $\mathbf S_p$, $1\le p\le2$, for $f\in B^1_{\infty,1}(\mathbb R^2)$, and fail for $p>2$ and in operator norm (ANP).
  - For commuting pairs, (7.5) holds (Birman–Solomyak; Kissin–Potapov–Shulman–Sukochev for $1<p<\infty$).
  - For merely Lipschitz $f$ in $\mathbf S_2$, the estimate fails for noncommuting pairs (ANP published version).
- Searches done (2026-12-06):
  - OpenAlex citing works of P102: 27, titles scanned.
  - arXiv `all:"noncommuting self-adjoint operators"`: 11.
  - OpenAlex fulltext "functions of noncommuting self-adjoint operators": 24.
  - zbMATH "functions of noncommuting self-adjoint operators perturbation": 9.
  - MathOverflow "functions of noncommuting self-adjoint operators": 0.
  - WebSearch "Lipschitz functions of noncommuting self-adjoint operators Hilbert-Schmidt norm no Lipschitz type estimate Aleksandrov Nazarov Peller": 5 links. They show only the arXiv v1 problem statement, so the answer is visible only in the published version and in the 2019 paper.
  - Source greps of arXiv:1808.08566, 2402.09853, 2608.16731.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved; the $N$-dependence is settled as well, see the residuals above); key difficulty=none; suggested angle=none.

### P103-Q1: what information is lost when Calderón–Zygmund operators are replaced by sparse operators?
- Statement: methodological question from the Lerner–Nazarov lecture notes: which properties of a Calderón–Zygmund operator \(T\) (cancellation, sharp weighted constants, two-weight boundedness, endpoint behaviour) are not captured by pointwise or form domination \(|Tf|\lesssim\sum\mathcal A_{\mathcal S}|f|\)?
- Status: UNCLEAR (programmatic; there are many partial answers but no precise target).
- Evidence (partial answers):
  - Two-weight boundedness is lost:
    - Reguera–Scurry, "On joint estimates for maximal functions and singular integrals in weighted spaces", Proc. AMS 141 (2013) 1705–1717, arXiv:1109.2027. Theorem 1.9 gives measures for which \(H\) is bounded but \(M\) is not. Since sparse operators dominate \(M\), they are not uniformly bounded there either, so sparse domination cannot detect the boundedness of \(H\).
    - Hoang–Moen, "Muckenhoupt–Wheeden conjectures for sparse operators", arXiv:1609.03889. There, \(M\) is bounded in both directions but a sparse operator is unbounded, and the sparse weak endpoint fails.
  - Cancellation (Hardy spaces) is lost by positive forms. Conde-Alonso–Lorist–Rey, "Cancellative sparse domination", arXiv:2603.08446 (2026 preprint), introduce cancellative sparse forms to recover \(H^p\)/\(H^1\) information.
  - Matrix weights, where a loss is now quantified:
    - Domelevo–Petermichl, "A surprising bound for the \(2\times2\) matrix weighted martingale multiplier", arXiv:2611.29784 (2026 preprint). For \(2\times2\) weights the martingale multiplier norm is \(\le CQ\sqrt{1+\log Q}\), and this is attained.
    - The convex-body sparse bound is \(Q^{3/2}\), and sparse-type operators attain it (Treil–Volberg 2025; DPTV). So the domination loses about \(Q^{1/2}/\sqrt{\log Q}\) for \(d=2\), while for \(d\ge3\) the growth \(Q^{3/2}\) is reported as attained.
  - No loss in the one-weight scalar sharp-constant problems (the \(A_2\) theorem, and weak \(A_1\) with \(Q\log Q\) for both \(H\) and sparse operators), or for the matrix Hilbert transform (\(3/2\) for both).
  - Lerner–Lorist–Ombrosi, "Operator-free sparse domination" (Forum Math. Sigma 2022), characterize when pointwise sparse domination holds.
- Most recent confirmation of openness: not applicable (no precise statement). Duarte's survey (Expo. Math. 2024) and Conde-Alonso–Lorist–Rey (2026) treat cancellation as the main thing positive sparse domination misses.
- Best known results now: as listed.
- Searches done:
  - OpenAlex: citing P103 (288 total); keyword-filtered subsets: full text "sparse operators" + "information" (2020–2026, 26), titles sharp|sparse (2023–2026, 49).
  - WebSearch "Reguera Scurry joint estimates …".
  - arXiv abstract pages: 1609.03889, 2603.08446, 2611.29784.
  - All on 2026-12-06.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=n/a; key difficulty=no precise question; suggested angle=if a concrete sub-question is wanted: find the sharp \(L^2(W)\) growth for \(2\times2\) weights for a cancellative Haar shift of complexity 1. That is between \(Q\sqrt{\log Q}\) (Domelevo–Petermichl) and \(Q^{3/2}\) (DPTV for a sparse paraproduct).
- 2026-12-22 (02:31 PT): status unchanged (UNCLEAR, no precise statement). **Partial answer by this project** (sheet N028; hostile audit and blind reconstruction VALID, `targets/sparse-information-loss/AUDIT.md`): for monotone inequalities all normalized Calderón–Zygmund operators together are equivalent to all sparse operators (known in substance); for one pair of weights all \(T\) with \(T1\in L^\infty\) and all martingale transforms are bounded, but a sparse operator is not; in two-weight \(L^2\) inequalities the loss against the operators with \(T1=T^*1=0\) is at most of order \(r\) if consecutive cubes have ratio at most \(2^r\), and this order is attained; on one weight the loss against martingale transforms is at most \(C(1+\log[w]_{A_2})\), and the logarithm is attained. Not settled: one given operator (for instance \(H\)) on one weight. Added to the literature: Lacey–Sawyer–Uriarte-Tuero (J. Funct. Anal. 263 (2012), Section 10; the measures behind Reguera–Scurry), Lacey (Hokkaido Math. J. 45 (2016), Theorem D), Nieraeth (J. Funct. Anal. 290 (2026)), Fragkiadaki–Holmes Fay (Rev. Mat. Iberoam. 39 (2023), Section 2.3), Benea–Bernicot (Ann. Inst. Fourier 68 (2018)), Lerner (arXiv:2605.25919), Li (arXiv:2611.33783), Di Plinio (arXiv:2610.09771).
- 2026-12-22 (02:50 PT): status unchanged. The last point is settled for \(H\) by this project (sheet N028, Theorem 8; one proof and one independent line-by-line check): \(\|\mathcal A_{\mathcal S}\|_{L^2(w)}\le C\Lambda[w]_{A_2}^{1/4}\|H\|_{L^2(w)}\) and \(\le C\Lambda\|H\|_{L^2(w)}^{3/2}\), both exponents attained. For two weights and kernels with a fixed Hölder modulus \(\delta t^\delta\) the loss is exponential in \(r\), between \(c2^{\delta r}\) and \(C2^{C(\Lambda)\delta r}\) (Proposition 6). Open: other single operators, \(p\ne2\), matrix weights.
- 2026-12-22 (04:34 PT): status unchanged. Paper `paper/sparse-information-loss` final (two paper audits). The one-weight upper bound holds also against all operators with \(T1=T^*1=0\), and the one-weight results hold on \(L^p(w)\) for all \(1<p<\infty\) (paper, Theorems 4, 5, 7). Added to the literature: one-sided Calderón–Zygmund operators are bounded on \(L^2(w)\) for one-sided \(A_2\) weights, while averages over intervals are not (Aimar–Forzani–Martín-Reyes, Proc. Amer. Math. Soc. 125 (1997), Theorem 2.1; Green–Petrov–Wick, arXiv:2511.23313; Lerner, arXiv:2612.03762; Wu–Xie, arXiv:2612.10151; the last three are unrefereed preprints). Open: other single operators on one weight in \(A_2\), the Hilbert transform alone for \(p\ne2\), \(m\ge2\) in the restricted versions, matrix weights.
- 2026-12-22 (09:05 PT): status unchanged (UNCLEAR). **Two further partial answers by this project** (sheet N028, Theorems 9 and 10; hostile audits and blind reconstructions VALID, `targets/sparse-information-loss-2/AUDIT.md`, `-3`, `-4`). (1) One weight and a finite family of homogeneous singular integrals with smooth kernels \(\Omega_j(x/|x|)|x|^{-n}\), \(1<p<\infty\): the best exponent \(\gamma\) in \(\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C[w]_{A_p}^{\gamma}\max_j\|T_j\|_{L^p(w)}\) takes three values if the common zeros of the \(\Omega_j\) have measure zero, in particular for real-analytic kernels; for \(p=2\) they are \(1/4\) (the \(T_j\) characterize \(H^1\), no common zero; \(H\), all Riesz transforms together), \(1/3\) (they characterize \(H^1\), with a common zero) and \(1/2\) (they do not; one Riesz transform, \(n\ge2\)). For one Riesz transform \(\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\|R_1\|_{L^p(w)}^2\), and \([w]_{A_2}\le C\|R_1\|_{L^2(w)}^2\) is false for \(n\ge2\). (2) \(m\)-linear operators: if two functions carry no weight (\(m\ge3\), their exponents greater than 1), one operator, a difference of two components of the \(m\)-linear Riesz transforms, controls all \(\mathcal A_{\mathcal S,m}\) for all pairs of weights; for \(m=2\) and one weight at most \((\log[w])^{1/2}\) is lost, sharp for \(n\ge2\), \(p=2\); if all functions carry the same weight, a power is lost. Added to the literature: Janson (Math. Scand. 41 (1977)), Uchiyama (Acta Math. 148 (1982)), Brummelhuis (Rev. Mat. Iberoam. 5 (1989)), Lerner–Ombrosi–Pérez–Torres–Trujillo-González (Adv. Math. 220 (2009), Theorem 3.11), Li–Moen–Sun (J. Fourier Anal. Appl. 20 (2014)). Open: single operators that are not homogeneous or not smooth; the exponent if the common zeros have positive measure; the exact power for weights on all functions; two weights for the class \(T1=T^*1=0\); matrix weights.
- 2026-12-22 (12:08 PT): credit on sheet N028; status unchanged. D. Chung, "Scale profile, nesting, and the A₂ growth of dyadic paraproducts", arXiv:2611.20497v1 (16 November 2026, 27 pp., unrefereed), Theorem 1.1(ii): for each α in (1/2, 1) there is a bounded symbol b for which the supremum of the norm of the dyadic paraproduct on L²(w), over all w with dyadic A₂ constant at most Q, has the exact order Q^α (for all sparse operators together: Q). Statement read at the source, proof not checked.
- Our progress (verified, from `problems.yaml`): N028 — partial; see [sheet](problems/N028-what-information-is-lost-when-calder-n-zygmund-o/problem.pdf), `targets/sparse-information-loss-4/AUDIT.md`.

### P104-Q3: Growth at infinity of nonzero reflectionless measures for \(R^s\), \(1<s<d-1\)
- Statement: for \(d\ge3\), \(1<s<d-1\) and a nonzero \(\Lambda\)-nice reflectionless measure \(\mu\) for \(R^s\), is \(\mu(B(0,R))\ge R^{s/2+\varepsilon}\) for some \(\varepsilon>0\) and all large \(R\)? Ideally \(\mu(B(0,R))\gtrsim R^s\).
- Status: STILL OPEN.
- Evidence: Jaye–Nazarov II (JEMS 2019, arXiv:1507.08329), §10 and Question 10.4: "The growth of a reflectionless measure at infinity is something we do not yet understand particularly well". There are only "elementary remarks":
  - Lemma 10.1: under uniform diffuseness at infinity and \(\int(1+|x|)^{-s}d\mu<\infty\), the reflectionless identity extends to all test functions;
  - nonzero reflectionless measures have infinite energy \(\iint|x-y|^{1-s}d\mu\,d\mu=\infty\).
  - None of the 15 citing works of P104 addresses Question 10.4.
- Most recent confirmation of openness: JN II (2019, quoted). I found no later mention (WebSearch and OpenAlex, 2026-12-06).
- Best known results now: no power lower bound valid for all large \(R\) is known.
- Searches done: OpenAlex citing P104 (15); WebSearch "reflectionless measure s-Riesz transform growth at infinity mu(B(0,R)) R^{s/2} lower bound Jaye Nazarov" (5 results, all JN papers); 2026-12-06.
- Attack assessment: precision=precise; tractability=medium; key difficulty=large-scale cancellation for measures whose mass is sparse at large scales; suggested angle=make the Lemma 10.1 argument quantitative (test the reflectionless identity with \(\psi(\cdot/R)\) along doubling radii) and see what growth exponent it forces.
- 2026-12-22, 04:51 PT: status unchanged (STILL OPEN). **Positive answer for \(1<s<(1+\sqrt{97})/6\), for \(2<s<(1+\sqrt{17})/2\) and, if \(d\le11\), for \(3<s<(5+\sqrt{217})/6\), by this project** (two hostile audits and blind reconstruction VALID; `targets/reflectionless-square-function/AUDIT.md`; sheet N055). For non-integer \(s\), \(k=\lceil s\rceil\), with \(s\le3\), or \(s\ge d-3\), or \(d\le11\): \(R^{-g}\mu(B(0,R))\to\infty\) if \(g<2k/(3s+3-2k)\), and \(\limsup_{R\to\infty}R^{-g}\mu(B(0,R))=\infty\) if \(g<2k/3\), which exceeds \(s/2\). Open: all large \(R\) for the other \(s\); integer \(s\); the strong form.
- 2026-12-22, 05:38 PT: status unchanged. **The exponent \(2k/3\) itself, by this project** (hostile audit and blind reconstruction VALID; `targets/reflectionless-square-function/AUDIT.md`, part 2; sheet N055): \(\limsup_{R\to\infty}R^{-2k/3}\mu(B(0,R))=\infty\) for the same \(s\), \(k=\lceil s\rceil\). Question 10.4 asks for all large \(R\) and is not affected.
- Our progress (verified, from `problems.yaml`): N055 — partial; see [sheet](problems/N055-growth-at-infinity-of-nonzero-reflectionless-mea/problem.pdf), `targets/reflectionless-square-function/AUDIT.md`.

### P107-Q1: the true dependence of \(A(n,p,\lambda)-1\) on the dimension \(n\) and on \(\lambda\)
- Statement: for the almost-centered operators \(M_\lambda\) over dilates of a symmetric convex body \(K\subset\mathbb R^n\), find the order of the best \(\varepsilon(n,p,\lambda)\) in \(\|M_\lambda f\|_p\ge(1+\varepsilon)\|f\|_p\). There are two parts: (a) as \(n\to\infty\), e.g. \(\lambda=1\) with balls or cubes; (b) as \(\lambda\to0\).
- Status: STILL OPEN.
- Evidence:
  - P107: \(A(n,p,1)=(1+\frac1{(p-1)B(n)})^{1/p}\), with \(B(n)\) the Besicovitch overlap constant (exponential in \(n\)). The dependence on \(\lambda\) is only qualitative (compactness).
  - Later works only re-use Besicovitch-type constants:
    - Pan–Dong, "Lower bounds for uncentered maximal functions on metric measure space", arXiv:2210.00526. These are uniform lower bounds on spaces with the Besicovitch covering property.
    - Lerner, "On an improved restricted reverse weak-type bound for the maximal operator", Bull. LMS 58 (2026), doi 10.1112/blms.70419, arXiv:2601.19272. This bounds a related quantity, \(C_n(\lambda)\ge1+(1-\lambda)/(B_n\lambda)\), and states that its proof follows the method of P107.
  - Case \(n=1,2\): \(\varepsilon(n,p,\lambda)\) is bounded below uniformly in \(\lambda\), since \(M_\lambda\ge M_0\) and Zbarsky's centered result applies.
  - Balls, \(n\ge3\), \(p\ge n/(n-2)\) (observation of this check): \(\varepsilon(n,p,\lambda)\le(1+\lambda)^n-1\).
    - Pointwise \(M_\lambda f\le(1+\lambda)^nM_0f\), because a ball \(B(c,r)\) with \(|x-c|\le\lambda r\) lies in \(B(x,(1+\lambda)r)\).
    - In this range \(\inf\|M_0f\|_p/\|f\|_p=1\) (fixed points for \(p>n/(n-2)\); the endpoint by P089-Q1 above).
  - Case \(n\ge3\), \(p_1(n)\le p<n/(n-2)\): tied to P089-Q1.
  - Parallelepipeds have the dimension-free bound \((p/(p-1))^{1/p}\); this does not transfer to cubes or balls.
- Most recent confirmation of openness: no explicit later statement. Lerner (BLMS 2026) still obtains constants through the Besicovitch constant: "Observe that the constant \(B_n\) in Lemma … comes from the Besicovitch covering theorem." No dimension-free lower bound for the ball or cube maximal operator was found.
- Best known results now: \(\varepsilon(n,p,1)\ge(1+\frac1{(p-1)B(n)})^{1/p}-1\approx\frac1{p(p-1)B(n)}\), which is exponentially small in \(n\). No test functions are known with ratio tending to 1 as \(n\to\infty\).
  - As \(\lambda\to0\): the upper bound \(\varepsilon\le(1+\lambda)^n-1=O(n\lambda)\) holds for balls when \(n\ge3\), \(p\ge n/(n-2)\). There is no quantitative lower bound (P107's is qualitative).
- Searches done:
  - OpenAlex: citing P107 (5); full text "lower bounds" + "uncentered maximal" (21).
  - arXiv: `uncentered maximal function lower bounds` (3).
  - zbMATH: `ti:maximal & ti:"lower bounds" & py:2017-2026` (21).
  - All on 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=every known lower-bound proof goes through a covering lemma with exponential overlap, while known dimension-free maximal estimates are upper bounds;
  suggested angle=numerically evaluate \(\|M_uf\|_p/\|f\|_p\) for radial test functions (Gaussians, ball indicators, truncated powers) for the uncentered ball operator as \(n\) grows. This decides between exponential decay and a dimension-free bound before attempting a proof.
- 2026-12-21: consequence of the theorem under P089-Q1 for part (b): for \(n\ge3\), \(1<p<n/(n-2)\) and every \(K\), \(\varepsilon(n,p,\lambda)\ge\varepsilon(n,p,0)\ge c(n,p)>0\) for all \(\lambda\in[0,1]\), because \(M_\lambda\ge M_0\); so there is no decay as \(\lambda\to0\) in this range (sheet N029, item (v)). For balls and \(p\ge n/(n-2)\) a quantitative lower bound as \(\lambda\to0\) is still missing.
- 2026-12-22: part (a) for \(\lambda=1\) and Euclidean balls is settled by this project: \(\inf_{f\ge0}\|M_1f\|_p^p/\|f\|_p^p=\frac p{p-1}\) for every \(n\ge1\) and \(1<p<\infty\), so there is no dependence on \(n\) (new for \(n\ge2\) as far as we can tell; \(n=1\): Lerner, J. Anal. Math. 112 (2010)). For every symmetric convex \(K\) the gain at \(\lambda=1\) is at most \((p/(p-1))^{1/p}-1\). Still open: the sharp constant for cubes and \(n\ge2\); sharp constants for \(\lambda<1\); part (b) as above (sheet N029, item (ix)).
- 2026-12-22 (02:50 PT): addition for part (a), balls and \(0<\lambda\le1\) (sheet N029, item (x); proof checked by a second reader): \(\frac{\lambda p}{p-1}\le\inf_{f\ge0}\|M_\lambda f\|_p^p/\|f\|_p^p\le\frac p{p-1}\) for every \(n\); so the best constant tends to \((\frac p{p-1})^{1/p}\) as \(\lambda\to1\), uniformly in \(n\). The sharp constants for \(\lambda<1\) stay open.
- 2026-12-22 (03:10 PT): part (b) is settled by this project for balls and every \(p\ne\frac n{n-2}\) (sheet N029, item (xii); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`). For every \(K\), \(n\ge1\), \(p>1\) and \(0<\lambda\le1\): \(\|M_\lambda f\|_p^p\ge(1+c(n,p)\lambda^2)\|f\|_p^p\). For balls, \(n\ge3\) and \(p>\frac n{n-2}\) the order \(\lambda^2\) is exact; for \(n\le2\) or \(p<\frac n{n-2}\) there is no decay (P089-Q1). This replaces the last sentence of the line of 2026-12-21. Still open in part (b): the order for balls and \(p=\frac n{n-2}\) (between \(\lambda^2\) and \(\lambda\)), and for bodies that are not ellipsoids if \(n\ge3\) and \(p\) is large.
- 2026-12-22 (05:02 PT): part (a) is settled by this project for every body and every fixed \(\lambda\in(0,1]\) (sheet N029, item (xiv); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`): \(\|M_\lambda f\|_p^p\ge(1+c_p\lambda^{2\max(p,3)})\|f\|_p^p\) with \(c_p>0\) depending only on \(p\), for all \(n\), all symmetric convex \(K\) and all \(1<p<\infty\). With the upper bound \((\frac p{p-1})^{1/p}-1\) (item (ix)) the order of \(\varepsilon(n,p,\lambda)\) as \(n\to\infty\) is 1. N029 is recorded as solved. Refinements that stay open: sharp constants (cubes and \(n\ge2\) for \(\lambda=1\); \(\lambda<1\)); in part (b) the order for balls and \(p=\frac n{n-2}\), and for bodies that are not ellipsoids if \(n\ge3\) and \(p\) is large; the best power of \(\lambda\) in bounds that are uniform in \(n\).
- 2026-12-22 (06:36 PT): addition for part (b), balls, \(n\ge3\), the endpoint \(p_0=\frac n{n-2}\) (sheet N029, item (xv); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`, Part 5). On radial non-increasing \(f\) the order is exactly \(\lambda\): \(\|M_\lambda f\|_{p_0}^{p_0}\ge(1+c(n)\lambda)\|f\|_{p_0}^{p_0}\). For all \(0\le f\in L^{p_0}\): \(\sup_{x,r}(r^{n-2}|B(x,r)|^{-1}\int_{B(x,r)}f)^{p_0}\le C(n)(\|M_0f\|_{p_0}^{p_0}-\|f\|_{p_0}^{p_0})\), a quantitative form of Korry's theorem that \(M_0\) has no fixed point there. Status unchanged. Still open in part (b): for balls, \(n\ge3\) and \(p=p_0\), the order for general \(f\) (between \(\lambda^2\) and \(\lambda\)); for bodies that are not ellipsoids, \(n\ge3\) and \(p\) at least the critical exponent of the centered operator (P089-Q1), the exact order (between \(\lambda^2\) and \(\lambda\)); the joint dependence on \(n\) and \(\lambda\).
- 2026-12-22 (06:53 PT): addition for part (b), bodies other than balls (sheet N029, item (xvi); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`, Part 4). Let \(p_0(K)\) be the critical exponent of the centered operator (P089-Q1, sheet N023). For \(p<p_0(K)\) there is no decay as \(\lambda\to0\). For \(p>p_0(K)\): \(\varepsilon(n,p,\lambda)\asymp\lambda^2\) if \(\partial K\) is of class \(C^3\), and \(c\lambda^2\le\varepsilon(n,p,\lambda)\le C\lambda^2\log\frac2\lambda\) if \(K\) is a polytope, with \(C\) depending on \(K\) and \(p\). These statements are empty if \(p_0(K)=\infty\), which is not excluded for \(n\ge3\). Status unchanged. Still open in part (b): the order at \(p=p_0(K)\), the logarithm for polytopes, and other bodies for \(p>p_0(K)\) (between \(\lambda^2\) and \(\lambda\)).
- 2026-12-22 (09:44 PT): addition for part (b), balls in \(\mathbb R^3\), the endpoint \(p=\frac n{n-2}=3\) (sheet N029, item (xvii); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`, Part 6). The order is exactly \(\lambda\) for all functions: \(\|M_\lambda f\|_3^3\ge(1+c\lambda)\|f\|_3^3\) for all \(0\le f\in L^3(\mathbb R^3)\) and \(0\le\lambda\le1\), with an absolute \(c>0\); so \(c'\lambda\le\varepsilon(3,3,\lambda)\le(1+\lambda)^3-1\), also for ellipsoids (new as far as we can tell). So for balls the order in \(\lambda\) is known for every \(p\) if \(n\le3\). This replaces, for \(n=3\), what the lines of 03:10, 05:02 and 06:36 PT say about the endpoint. Status unchanged. Still open in part (b): for balls, \(n\ge4\) and \(p=\frac n{n-2}\), the order for general \(f\) (between \(\lambda^2\) and \(\lambda\)); for other bodies as in the line of 06:53 PT.
- 2026-12-22 (11:27 PT): addition for part (b), balls, every \(n\ge3\), the endpoint \(p=\frac n{n-2}\) (sheet N029, item (xvii); hostile audit and blind reconstruction VALID, `targets/almost-centered-lambda/AUDIT.md`, Part 7). The order is exactly \(\lambda\) for all functions: \(\|M_\lambda f\|_p^p\ge(1+c_n\lambda)\|f\|_p^p\) for all \(0\le f\in L^p(\mathbb R^n)\) and \(0\le\lambda\le1\), with \(c_n>0\) depending only on \(n\) (new as far as we can tell). So part (b) is answered for balls and ellipsoids: for fixed \(n\) and \(p\) the order of \(\varepsilon(n,p,\lambda)\) as \(\lambda\to0\) is 1 if \(n\le2\) or \(p<\frac n{n-2}\), \(\lambda\) if \(n\ge3\) and \(p=\frac n{n-2}\), and \(\lambda^2\) if \(n\ge3\) and \(p>\frac n{n-2}\). This replaces what the earlier lines say about the endpoint. Status unchanged. Still open in part (b): other bodies, as in the line of 06:53 PT, and the joint dependence on \(n\) and \(\lambda\).
- Our progress (verified, from `problems.yaml`): N029 — answered; see [sheet](problems/N029-the-true-dependence-of-a-n-p-1-on-the-dimension/problem.pdf), `targets/almost-centered-lambda/AUDIT.md`.

### P108-Q2: Does boundedness of all homogeneous odd CZOs imply the Wolff energy bound?
- Statement: for \(s\notin\mathbb Z\) and non-atomic \(\mu\), suppose every operator with kernel \(\Omega(x/|x|)|x|^{-s}\) (\(\Omega\) odd, \(\|\Omega\|_{C^1}\le1\)) is uniformly \(L^2(\mu)\)-bounded. Does \(\mathcal W_2(\mu,Q)\le C\mu(Q)\) follow? Only \(s\in(1,d-1)\), \(d\ge3\), is open.
- Status: STILL OPEN.
- Evidence:
  - Jaye–Nazarov (arXiv:1604.02014) prove the statement for all smooth odd kernels, using non-homogeneous, scale-localized kernels with random signs. They write: "An interesting intermediate problem would be to show that the \(L^2(\mu)\) boundedness of all homogeneous CZOs is enough to conclude that (1.2) holds."
  - JNT 2018 (P110) show that a different intermediate class suffices: Mattila–Preiss kernels \(x\psi(|x|)/|x|^{s+1}\). Its only overlap with the homogeneous class is the Riesz kernel.
  - For \(s\in(0,1)\cup(d-1,d)\) the Riesz kernel alone suffices (MPV, JNRT).
  - A web-search summary wrongly called this solved; the Jaye–Nazarov theorem uses non-homogeneous kernels.
- Most recent confirmation of openness: Jaye–Nazarov (arXiv:1604.02014, quoted). The only citing work in OpenAlex (Hoffman–Jaye 2025) does not address it.
- Best known results now: all odd CZOs, Mattila–Preiss kernels, or Riesz for \(s\in(0,1)\cup(d-1,d)\).
- Searches done: OpenAlex citing P108 (1); OpenAlex full text "homogeneous Calderón-Zygmund operators" (41, none relevant); WebSearch "homogeneous odd Calderon-Zygmund kernels Omega(x/|x|)/|x|^s bounded L2(mu) implies Wolff energy …"; 2026-12-06.
- Attack assessment: precision=precise; tractability=medium; key difficulty=classifying \(s\)-growth measures that are reflectionless for every odd homogeneous kernel (blow-up limits); suggested angle=such measures have, around each support point, an even \(|x-y|^{-s}\)-weighted angular distribution (all odd spherical harmonics vanish); combine this with Vihtilä-type tangent-measure arguments to force \(\mu=0\).
- 2026-12-22, 00:09 PT: literature status unchanged (STILL OPEN). **Result of this project** (same records as P053-Q1): yes in the range of P053-Q1; the Riesz kernels alone suffice. Open: \(d\ge12\), \(s_d<s<d-s_d\).
- 2026-12-22, 04:38 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as P053-Q1): yes in the range of the last line of P053-Q1; the Riesz kernels alone suffice. Open: \(d\ge51\), \(s>13\), \(d-s>3\) (some of these pairs are also settled).
- 2026-12-22, 06:50 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as the last line of P053-Q1): yes for all non-integer \(s\in(1,d-1)\) if \(d\le51\), and in every dimension for \(s\le13\) and for \(d-s\le13\) (and for some further pairs); the Riesz kernels alone suffice. Open: \(d\ge52\), \(s>13\), \(d-s>13\) (some of these pairs are also settled).
- 2026-12-22, 09:05 PT: literature status unchanged (STILL OPEN; an independent priority check of the same day, `catalog/recheck/priority_check_1222.md`, Section 2, found no earlier proof). **SOLVED by this project: yes for every \(d\) and every non-integer \(s\in(1,d)\)** (hostile audit and blind reconstruction VALID; sheet N056, `targets/homogeneous-kernels-all-pairs/AUDIT.md`): if all operators with odd homogeneous kernels of degree \(-s\) are bounded on \(L^2(\mu)\), \(\mu\) non-atomic, then \(\mathcal W_2(\mu,Q)\le C\mu(Q)\) for all cubes; finitely many kernels \(Y(x/|x|)|x|^{-s}\), \(Y\) spherical harmonics of odd degree at most \(D(d,s)\), suffice, each with its own constant; the converse is known (Mateu–Prat–Verdera 2005; Jaye–Nazarov 2016). Proof: the positive three-point form of order 3 times a power of the area of the triangle; its sum over the vertices is expanded in homogeneous kernels, and the tail is a small multiple of the Wolff energy. The Riesz transform alone is not decided by this for the pairs that are open in P053-Q1.
- Our progress (verified, from `problems.yaml`): N056 — answered; see [sheet](problems/N056-does-boundedness-of-all-homogeneous-odd-czos-imp/problem.pdf), `targets/homogeneous-kernels-all-pairs/AUDIT.md`.

### P108-Q3: Integer-dimensional analogue: is the Girela-Sarrión \(\beta\)-condition necessary?
- Statement: for integer \(1\le n<d\), characterize the non-atomic measures with polynomial growth (not necessarily AD-regular) for which all odd \(n\)-dimensional CZOs are \(L^2(\mu)\)-bounded. In particular, is Girela-Sarrión's sufficient condition necessary?
- Status: SOLVED.
- Evidence: Jaye–Nazarov–Tolsa, "The measures with an associated square function operator bounded in \(L^2\)", Adv. Math. 339 (2018) 60–112, doi 10.1016/j.aim.2018.09.025, arXiv:1612.04754 (= P110), Theorem 1.3 (`equivalences`). For non-atomic \(\mu\) the following are equivalent:
  - (i) all CZOs with smooth odd \(s\)-dimensional kernels are bounded;
  - (ii) all Mattila–Preiss CZOs are bounded;
  - (iii) the square function \(\mathcal S_\mu\) is bounded;
  - (iv) for \(s\in\mathbb Z\): growth plus the Jones energy condition \(\mathcal J(\mu,Q)\le C\mu(Q)\).
  - The P110 source (lines about 221–235) states that Girela-Sarrión "succeeded in proving the sufficiency of the Jones energy condition", so (iv) is his condition and it is also necessary. Mattila (CUP 2023) confirms this reading of JNT18.
- Most recent confirmation of openness: n/a.
- Best known results now: complete characterization.
- Searches done: P110 source grep (`/workspace/data/src/P110/main.tex`); Mattila survey grep; OpenAlex citing P108 (1) and P110 (9); 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed).

### P110-Q3: Direct proof of the implications between square-function and SIO boundedness
- Statement: give a direct, non-geometric proof of (iii)\(\Rightarrow\)(ii) or (ii)\(\Rightarrow\)(i) in JNT's Theorem 1.3 that avoids the energy characterization (iv).
- Status: UNCLEAR (methodological; no direct proof found, and no source can confirm openness).
- Evidence: none of the 9 citing works of P110 gives such a proof; Mattila (CUP 2023) presents the implications only through JNT.
- Most recent confirmation of openness: n/a (vague question).
- Best known results now: the equivalences, proved via (iv).
- Searches done: OpenAlex citing P110 (9); Mattila survey grep; 2026-12-06.
- Attack assessment: precision=vague; tractability=low; key difficulty=(ii)\(\Rightarrow\)(i) must produce arbitrary angular dependence from radial-direction kernels; suggested angle=none.
- 2026-12-22, 03:42 PT: literature status unchanged (UNCLEAR, question of method). **Answered for \(0<s\le1\) by this project** (hostile audit and blind reconstruction VALID; sheet N058, `targets/square-function-sio-direct/AUDIT.md`): direct proofs of (iii)\(\Rightarrow\)(i) and of (ii)\(\Rightarrow\)(i) in every dimension, by Plancherel's theorem in \(\log|x-y|\) and symmetrization over triples. For \(s<1\) the comparison passes through the density of the Wolff energy, so it also proves (iii)\(\Rightarrow\)(iv). Known before without the energies: (ii)\(\Rightarrow\)(i) for \(s=1\), \(d=2\) (Tolsa, Publ. Mat. 48 (2004), corona decomposition). Second search of the literature, also through the works that cite seven related papers: no direct proof. Open: \(1<s<d\).
- 2026-12-22, 06:37 PT: literature status unchanged (UNCLEAR, question of method). **Now answered by this project for every \(s\in(0,d)\) if \(d\le50\), and in every dimension for \(s\le13\) and for \(s\ge d-3\)** (two hostile audits and an independent reconstruction VALID; sheet N058, `targets/square-function-sio-direct/AUDIT.md`, Part 2): for these pairs the square function, and the \(s\)-Riesz transform alone, bound all singular integrals with smooth odd kernels, without the energies (iv), planes or compactness. Known before for the Riesz transform alone: \(s\ge d-1\) (Jaye–Nazarov–Reguera–Tolsa 2020; Dąbrowski–Tolsa, Mem. AMS 321 (2026), no. 1634, Corollary 1.4), through (iv). Third search of the literature: no direct proof. Open: \(d\ge51\), \(s>13\), \(d-s>3\), except for some settled pairs.
- 2026-12-22, 06:50 PT: literature status unchanged (UNCLEAR, question of method). **Larger range by this project** (hostile audit and blind reconstruction VALID; `targets/square-function-sio-direct/AUDIT.md`, Part 3, duality \(s\leftrightarrow d-s\)): answered for every \(s\in(0,d)\) if \(d\le51\), and in every dimension for \(s\le13\) and for \(s\ge d-13\) (and for some further pairs). Open: \(d\ge52\), \(s>13\), \(d-s>13\) (some of these pairs are also settled).
- 2026-12-22, 07:27 PT: literature status, our status (partial) and the open range unchanged. New proof of a known theorem by this project (hostile audit and blind reconstruction VALID; sheet N058, Theorem 4; `targets/square-function-sio-direct/AUDIT.md`, Part 4): for every non-integer \(s\in(0,d)\), in every dimension, (iii)\(\Rightarrow\)(iv), the bound of the Wolff energy by the square function, without compactness. The estimate is Theorem 3.1 of the source. The proof goes through (iv), so it does not answer the question.
- 2026-12-22, 09:29 PT: literature status unchanged (UNCLEAR, question of method). **Larger range by this project** (same records as the last line of P053-Q1): answered for every \(s\in(0,d)\) if \(d\le57\) (for integers \(s\) also if \(d\le59\)), and in every dimension for \(s\le14\) and for \(s\ge d-14\) (and for some further pairs). Open: \(d\ge58\), \(s>14\), \(d-s>14\) (some of these pairs are also settled).
- Our progress (verified, from `problems.yaml`): N058 — partial; see [sheet](problems/N058-direct-proof-of-the-implications-between-square/problem.pdf), `targets/square-function-sio-direct/AUDIT.md`.

### P110-Q4: Structure of \(\varphi\)-symmetric measures
- Statement: \(\mu\) is \(\varphi\)-symmetric if \(\int(x-y)\varphi(|x-y|/t)\,d\mu(y)=0\) for all \(x\in\operatorname{supp}\mu\) and \(t>0\) (smooth non-increasing \(\varphi\equiv1\) on \([0,1)\), supported in \([0,2)\)). Is every such \(\mu\) with \(0\in\operatorname{supp}\mu\) of the form \(\sum_{x\in E}f(x)\mathcal H^k|_{V+x}\)? Here \(V\) is a \(k\)-subspace and \(E\) a uniformly discrete set symmetric about each of its points.
- Status: STILL OPEN.
- Evidence:
  - For classical symmetric measures (\(\varphi=\chi_{[0,1)}\)):
    - the plane: non-discrete symmetric measures are classified (\(c\,m_2\), \(c\mathcal H^1|_L\), or countable sums over parallel lines) (Mattila; Mattila survey);
    - discrete planar measures and \(\mathbb R^n\): only the AD-regular case is known (flat).
  - Smooth "reflectionless for all odd \(\varphi\)" measures are classified in P108.
  - Villa, Rev. Mat. Iberoam. 37 (2021) 1669–1715: \(\Omega\)-symmetric measures for \(\Omega\) near the identity, planar AD-regular case.
  - No paper addresses P110's single-\(\varphi\) expectation.
- Most recent confirmation of openness: Mattila (arXiv:2112.00540; CUP 2023), on symmetric measures in \(\mathbb R^n\): "We could not say very much about them, except that the AD-\(m\)-regular symmetric measures are flat."
- Best known results now: AD-regular \(\Rightarrow\) flat; planar non-discrete classification for \(\chi_{[0,1)}\).
- Searches done: OpenAlex citing P110 (9); zbMATH "symmetric measures Mattila" (6); OpenAlex full text "symmetric measure" (9459, noise); WebSearch "phi-symmetric measures classification Mattila Preiss …"; 2026-12-06.
- Attack assessment: precision=semi ("reasonably non-degenerate \(\varphi\)" is left open, though the fixed class makes it precise); tractability=medium for \(d=1\) and low for \(d\ge2\); key difficulty=discrete configurations (unknown even for \(\chi_{[0,1)}\) in the plane); suggested angle=prove the \(d=1\) classification (Lebesgue, or a lattice with weights symmetric about every point) as a warm-up, then treat \(d=2\) under an upper-density bound.
- Our progress (verified, from `problems.yaml`): N059 — answered (disproved); see [sheet](problems/N059-structure-of-symmetric-measures/problem.pdf), `targets/phi-symmetric-measures/AUDIT.md`.

### P111-Q2: Full description of reflectionless measures for \(R^s\), \(s\in(d-1,d)\), without the growth condition
- Statement: classify all diffuse measures with restricted growth at infinity (\(\int_{|x|\ge1}|x|^{-s-1}d\mu<\infty\)) that are reflectionless for \(R^s\), \(s\in(d-1,d)\). JNRT list as examples (not as a conjectured complete list) \(m_d\), \(\mathcal H^{d-1}|_L\), and \(\sum_j\mathcal H^{d-1}|_{L+jv}\), and call a full description an open problem. (Correction of 2026-12-08: an earlier version of this block called this list "conjectural"; the project's target `targets/reflectionless-products/` shows that the reflectionless measures are much richer — two-weight lattices, non-equally-spaced periodic families, no finite list even among product measures.)
- Status: STILL OPEN.
- Evidence: only measures with \(s\)-growth are classified (they are zero, by Jaye–Nazarov). None of the 14 citing works of P111 addresses the classification.
- Most recent confirmation of openness: JNRT (Mem. AMS 2020): "If one could provide a full description of the reflectionless measures associated to the \(s\)-Riesz transform, then it is likely that a much more straightforward proof of Theorem 4.1 could be found. This, however, remains an interesting open problem."
- Best known results now: the examples above; nonexistence under \(s\)-growth.
- Searches done: OpenAlex citing P111 (14); WebSearch "classification reflectionless measures s-Riesz transform d-1<s<d periodic parallel hyperplanes …"; 2026-12-06.
- Attack assessment: precision=semi (the list is only conjectural); tractability=low in general, medium for a sub-case; key difficulty=a free-boundary problem for \(\alpha\)-harmonic potentials, \(\alpha=d-s+1\in(1,2)\), with \(\nabla u\) constant on the support; suggested angle=classify measures invariant under \(d-1\) translations, \(\mathcal H^{d-1}|_{\mathbb R^{d-1}}\times\nu\), which reduces to a 1D problem for \(\nu\).
- 2026-12-22, 12:39 PT: status unchanged. **Additions by this project** (sheet N060): measures invariant under \(d-1\) translations reduce to one dimension; atoms isolated, non-atomic part absolutely continuous, full support forces a multiple of \(m_d\) (items (1)–(29)); new: for infinite locally finite families of parallel hyperplanes in a half-space, with one constant weight on each, the weights are arbitrary with infinite sum and determine the positions up to a translation and a dilation; with equal weights there are exactly three locally finite families up to similarity (one hyperplane, equally spaced, one infinite on one side only); every mass structure occurs on a half-line (items (30)–(32)). Related, does not treat the question: Georgakopoulos–Kolountzakis, Proc. AMS 145 (2017), and two preprints of 2026 (arXiv:2610.06944; Zenodo 24794508) on equal particles with summable forces.
- Our progress (verified, from `problems.yaml`): N060 — partial; see [sheet](problems/N060-full-description-of-reflectionless-measures-for/problem.pdf), `targets/reflectionless-products/AUDIT.md`.

### P112-Q1: Sample complexity of worst-case trace reconstruction
- Statement: For fixed deletion probability q ∈ (0,1), what is the growth of T(n), the least number of i.i.d. traces from which every x ∈ {0,1}^n can be recovered with probability ≥ 1 − δ? In particular, is it polynomial?
- Status: PARTIALLY SOLVED; since 2026-12-21 the polynomial question is answered (no; preprint), see the last line of this block. Earlier (2026-12-06): a preprint of July 2026 brings the upper bound down to quasipolynomial, against a refereed lower bound Ω̃(n^{3/2}); polynomiality was undecided.
- Evidence:
  - Refereed:
    - Z. Chase, "New lower bounds for trace reconstruction", Ann. Inst. Henri Poincaré Probab. Stat. 57 (2021), arXiv:1905.03031: T(n) ≥ Ω̃(n^{3/2}).
    - Z. Chase, "Separating words and trace reconstruction", STOC 2021: T(n) ≤ exp(Õ(n^{1/5})).
  - Unrefereed:
    - A. Burudgunte, P. Valiant, H. Wang, "Quasipolynomial Trace Reconstruction", arXiv:2607.04073 (5 Jul 2026; no AI involvement stated): exp(p^{−7/3}(log₂ n)^c) traces suffice for retention probability p, with c an absolute constant. This is quasipolynomial for constant q.
    - AI-generated preprints (24 Sep and 5 Oct 2026) claim T(n) ≥ n^{Ω(log log n)} at every fixed q, with a Lean-formalized statement (sample complexity ≥ n^{c·log(q³ log n)} for every c < 1/(4 ln 2)). They also claim a uniform decoder using exp(O(log³ n (log log n)^6)) traces, not formalized.
  - Chen–De–Lee–Servedio, arXiv:2407.11177: local statistical-query lower bounds.
- Most recent confirmation of openness: Burudgunte–Valiant–Wang (Jul 2026): "For constant retention probability p, the best lower bound says that Ω̃(n^{3/2}) traces are necessary [Cha21a]; the best previously known upper bound is exponentially higher". Even with the AI-generated claims, n^{Ω(log log n)} ≤ T(n) ≤ exp((log n)^{O(1)}) leaves a gap.
- Best known results now:
  - Lower bound: Ω̃(n^{3/2}) (refereed).
  - Upper bound: exp(p^{−7/3}(log n)^c) (preprint; the refereed bound is exp(Õ(n^{1/5}))).
  - Claimed only in AI-generated preprints: n^{Ω(log log n)} ≤ T(n) ≤ exp(O(log³ n (log log n)^6)).
- Searches done (2026-12-06):
  - OpenAlex DOI 10.1145/3055399.3055494: W2564763601 (74 citations).
  - arXiv `(ti:"trace reconstruction" OR abs:"trace reconstruction")` restricted to 2021–2026: 48.
  - Keyword scan of the AI-preprint repository index (one family on trace reconstruction; its Lean statement file was inspected).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=closing the gap between polynomial lower bounds and a quasipolynomial upper bound; the superpolynomial lower bound is claimed only by AI-generated preprints (its formal statement looks faithful), so that part is excluded from attack;
  suggested angle=none for a short effort.
- 2026-12-21: status stays PARTIALLY SOLVED; **the polynomial question is answered: NO (preprint).** *Quantitative lower bounds for trace reconstruction*, manuscript without named human authors (24 Sep 2026, version 1, DOI 10.83295/x4x9-capg; not refereed; automated assistance disclosed), Theorem 1.1: for every fixed q ∈ (0,1), δ ∈ (0,1) and c < 1/(4 log 2), T(n) ≥ n^{c log log n} for all large n. Upper bound: Burudgunte–Valiant–Wang, arXiv:2607.04073v1 (preprint), Theorem 43: exp((1−q)^{−7/3}(log₂ n)^C) traces suffice for every q < 1. Both complete proofs were checked independently twice by this project (`catalog/recheck/deep_check_N203_A.md`, `catalog/recheck/deep_check_N203_B.md`); no gap in the lower bound, routine additions to the upper bound. The bound exp(O(log³ n (log log n)⁶)) of a second manuscript of the same family (5 Oct 2026, DOI 10.83295/argy-99np) has had one reading only and is not counted. Open: the order of growth of log T(n) between (log n)(log log n) and a power of log n.
- 2026-12-22: status stays PARTIALLY SOLVED; **a better upper bound now counts: log T(n) ≤ C_q (log n)³(log log n)⁶ for fixed q (manuscript).** *A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction*, manuscript without named human authors (5 Oct 2026, version 1, DOI 10.83295/argy-99np; not refereed; automated assistance disclosed), Theorem 1: exp(C(1−q)⁻¹(log n)³(1+log log(2n))⁶) traces suffice for every q < 1 (success probability 2/3). The complete proof was read independently twice by this project, no gap (`catalog/recheck/deep_check_N203_A.md`, Section 10; `catalog/recheck/deep_check_N203_B.md`, Part 2). The third manuscript of the family (decoding algorithm, DOI 10.83295/wutv-gb4e) has had one complete reading, no gap found; not counted. Open: the order of growth of log T(n) between (log n)(log log n) and (log n)³(log log n)⁶.
- 2026-12-22: status stays PARTIALLY SOLVED; remark of this project (verified; `targets/trace-reconstruction-worst-case/AUDIT.md`), nothing new for fixed q: for fixed n and retention probability p = 1 − q → 0 the number of traces is of the order p^{−κ(n)}, where κ(n) is the least k such that different words of length n have different k-decks; for p = n^{−a}, a > 0 fixed, it grows faster than every power of n.
- 2026-12-22: status stays PARTIALLY SOLVED; **the upper bound now counts without the factor (log log n)⁶: log T(n) ≤ C(1−q)⁻¹(log n)³ for fixed q and large n.** *Uniform quasipolynomial-time trace reconstruction*, manuscript without named human authors (5 Oct 2026, version 1, DOI 10.83295/wutv-gb4e; not refereed; automated assistance disclosed). Its proof was read completely by two readers of this project, independently, no gap (`catalog/recheck/deep_check_N203_B.md`, Section 18; `catalog/recheck/deep_check_N203_C.md`). The manuscript states the bound with the sixth power of 1+log log n; a short change of its last comparison removes it (`deep_check_N203_C.md`, Section 3). Open: the order of log T(n) between (log n)(log log n) and (log n)³.
- 2026-12-22: progress of this project on a restricted class (verified; `targets/trace-reconstruction-order/AUDIT.md`; N203 becomes partial), nothing new on T(n) for all estimators: for fixed q, large n and k ≤ log n/(100 log log n) there are two words of length n such that no [−1,1]-valued function of k letters of the trace, at arbitrary places, separates them by more than exp(−n^{1/(7k)}). For k = 2 this settles, in a strong form, a goal of Chen, De, Lee and Servedio (RANDOM 2024, LIPIcs 317, 52:1–52:24, Section 1.3).
- Our progress (verified, from `problems.yaml`): N203 — partial; see [sheet](problems/N203-sample-complexity-of-worst-case-trace-reconstruc/problem.pdf), `targets/trace-reconstruction-order/AUDIT.md`.

### P113-Q1: Spectrum of uniform density zero for a function supported on a set of finite measure
- Statement: Is there a nonzero F ∈ L²(ℝ), supported on a set S of finite measure, whose spectrum Q has uniform density zero: lim_{R→∞} sup_x |Q ∩ (x−R, x+R)|/(2R) = 0?
- Status: STILL OPEN.
- Evidence:
  - Nazarov–Olevskii (arXiv:1701.09114; *50 Years with Hardy Spaces*, 2018) obtain centred density zero, even with F = 1_S. Their spectrum contains intervals k_n + 2Q_{n−1} whose lengths tend to infinity, so it never has uniform density zero.
  - Amit–Olevskii, "On the annihilation of thin sets", arXiv:1711.04131 (2017): if S has finite measure and periodic gaps, and Q has centred density zero, then (S, Q) is weakly annihilating. So any example must have S without periodic gaps. They also show that strong annihilation can fail.
  - Kislyakov (J. Math. Sci. 2019) and Kislyakov–Perstneva (J. Fourier Anal. Appl. 2021, arXiv:2006.02561) perturb any finite-measure set to E with spec χ_E ⊂ K ∪ ⋃ ±I_k, where the I_k are disjoint and |I_k| → ∞. Long intervals again make uniform density zero impossible.
- Most recent confirmation of openness:
  - Only the original paper states the question: "It remains an open question, however, if $Q$ can have uniform density $0$…"
  - None of its 7 citing works (2017–2024) addresses uniform density.
- Best known results now:
  - Centred density zero is possible, with |Q ∩ (−R, R)| growing arbitrarily slowly but necessarily unbounded (Benedicks; Amrein–Berthier).
  - Weak annihilation holds when S has periodic gaps (Amit–Olevskii).
- Searches done:
  - OpenAlex: DOI 10.1007/978-3-319-59078-3_19 gives W2583218964; citing works: 7, all read.
  - OpenAlex title search "Functions with spectrum of finite measure support uniform density Nazarov Olevskii": 5 shown, irrelevant.
  - arXiv: `abs:"finite measure" AND abs:spectrum AND abs:density AND abs:support` (1, the paper); `abs:"uniform density" AND abs:spectrum AND abs:Fourier` (2, irrelevant); `abs:"density zero" AND abs:spectrum AND abs:Fourier` (0); `abs:annihilating AND abs:Fourier` (108, noise).
  - zbMATH `ti:"small spectrum"`: 5 (the paper and Nitzan–Olevskii–Ulanovskii 2013).
  - WebSearch `function supported on set of finite measure spectrum "uniform density" zero Nazarov Olevskii open question solved` (5): no resolution.
  - MathOverflow via WebSearch: nothing.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium–low; key difficulty=the Nazarov–Olevskii iteration F_n = F_{n−1} + F_{n−1}(1−F_{n−1}) cos(k_n t) doubles spectral intervals, and a negative answer would need an uncertainty principle for thick sets ℝ∖Q with S unbounded (no Logvinenko–Sereda-type inequality is available for such S); suggested angle=for a positive answer, replace cos(k_n t) by sparse multi-frequency (Riesz-product-like) modulations whose spectra are spread at all scales; for a negative answer, use uniform density to manufacture "almost periodic" gaps of S and adapt Amit–Olevskii.
- 2026-12-22 (06:10 PT): **answered by this project: yes** (`targets/density-zero-spectrum-3/AUDIT.md`; two hostile audits, two blind reconstructions). For every ω(R) → ∞ there is a real F ∈ L¹(ℝ) ∩ C₀(ℝ), F ≢ 0, that vanishes off a set of finite measure, with |spec F ∩ (x−R, x+R)| ≤ ω(R) for all x ∈ ℝ and all R ≥ R₀; ω cannot be bounded (Benedicks). F is not an indicator function; for F = 1_S uniform density zero, and even D* < 1, stays open. The lines above are older. The literature status stays STILL OPEN: the 7 citing works were checked again, and no other paper treats uniform density. Related, added on the sheet: correction theorems with sparse spectrum, where the prescribed set contains arbitrarily long intervals (Olevskii, Russian Math. Surveys 40 (1985); Arutyunyan 1984; Ivanisvili–Kislyakov 2010; Kislyakov 2019); Kozma–Olevskii, J. Anal. Math. 84 (2001); Aleksandrov, St. Petersburg Math. J. 19 (2008), Theorem 5.12 (L^p, p < 1).
- 2026-12-22 (06:35 PT): the case F = 1_S stays open. Two restrictions for it are on the sheet (`targets/density-zero-spectrum-3/AUDIT.md`, second part): no additive correction of the frequencies of finite energy; no construction with free large frequencies and square summable pieces of bounded bandwidth. Related and, as far as we know, open: is a set of finite measure on ℝ determined up to translation by its triple correlation (Ph. Jaming, M. N. Kolountzakis, New York J. Math. 9 (2003), 149–164, Problem 2(b); called open again by T. Keleti and M. N. Kolountzakis, 2006)?
- 2026-12-22 (08:59 PT): stronger forms of the positive answer are on the sheet (`targets/density-zero-spectrum-3/AUDIT.md`, third part). Every measurable function with support of finite measure can be changed on a set of arbitrarily small measure so that its spectrum has uniform density zero; for Schwartz functions with arbitrarily slow growth ω(R) → ∞; there are smooth examples with a power of log R, and in Sobolev spaces of positive order at least c·log R is necessary (Nazarov's inequality). The case F = 1_S stays open. Added credit: P. P. Kargaev, Math. USSR-Sb. 56 (1987), 131–140, Theorem 2 (correction with sparse spectrum for absolutely convergent Fourier series; the prescribed set contains arbitrarily long intervals).
- Our progress (verified, from `problems.yaml`): N161 — answered; see [sheet](problems/N161-spectrum-of-uniform-density-zero-for-a-function/problem.pdf), `targets/density-zero-spectrum-3/AUDIT.md`.

### P114-Q1: the matrix \(A_2\) conjecture (linear bound for CZOs on \(L^2(W)\))
- Statement: is \(\|T\|_{L^2(W)\to L^2(W)}\lesssim[W]_{\mathbf A_2}\) for the Hilbert transform (and other CZOs) and \(d\times d\) matrix weights \(W\), \(d\ge2\)?
- Status: SOLVED (negative; the sharp exponent is \(3/2\)).
- Evidence:
  - Domelevo–Petermichl–Treil–Volberg, "The matrix \(A_2\) conjecture fails, i.e. \(3/2>1\)", arXiv:2402.06961; Invent. Math. (online 15 Dec 2026), DOI 10.1007/s00222-026-01466-w (Feb 2024; preprint, no journal reference found).
    - Theorem 1.1: there is \(c>0\) such that for all large \(Q\) there exist a \(2\times2\) real weight \(W\) with \([W]_{\mathbf A_2}\le Q\) and \(g\ne0\) with \(\|Hg\|_{L^2(W)}\ge cQ^{3/2}\|g\|_{L^2(W)}\).
    - Lower bounds are also proved for a sparse paraproduct, the Haar shift and the dyadic Hilbert transform.
    - This matches the upper bound \(Q^{3/2}\) of P114 for all CZOs.
  - Follow-ups:
    - Petermichl, "The matrix \(\mathbf A_2\) conjecture", 9ECM (2026), doi 10.4171/9ecm/29 (survey).
    - Domelevo–Kakaroumpas–Petermichl–Treil–Volberg, arXiv:2605.19637: Poisson \(\mathbf A_2\) characteristic, where \(3/2\) persists.
    - Jiao–Quan–Wu–Xie, "On the matrix \(A_p\) conjecture", arXiv:2609.14584: Hilbert transform lower bound \(t^{1+1/(p(p-1))}\) for all \(p\), sharp with Cruz-Uribe–Isralowitz–Moen. Seen only as cited in arXiv:2609.33560.
    - Bu–Yang–Yuan, arXiv:2609.33560: all non-degenerate convolution CZOs; and arXiv:2611.22671: weak type.
    - Cen–Lu, arXiv:2611.39524: Christ–Goldberg maximal operator.
- Most recent confirmation of openness: not applicable (closed).
- Best known results now: \(\|T\|_{L^2(W)}\lesssim[W]_{\mathbf A_2}^{3/2}\) for all CZOs (P114), sharp for \(H\) and for non-degenerate convolution CZOs.
- Searches done:
  - OpenAlex: citing P114 (95; 14 filtered 2024–2026 titles read), citing DPTV (49).
  - arXiv: `matrix A_2 conjecture` (26).
  - zbMATH: `ti:"matrix" & ti:"A_2" & py:2024-2026` (2), `ti:"matrix weights" & py:2024-2026` (32).
  - WebSearch "Domelevo Petermichl Treil Volberg matrix A_2 conjecture fails published journal".
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (closed); key difficulty=none; suggested angle=none.

### P114-Q2: better matrix-weighted estimates for (positive) sparse operators
- Statement: for the Lerner sparse operator \(L_{\mathcal S}f=\sum_{Q\in\mathcal S}\langle f\rangle_Q1_Q\) acting coordinatewise on \(\mathbb C^d\)-valued functions, is \(\|L_{\mathcal S}\|_{L^2(W)}\lesssim[W]_{\mathbf A_2}^{\alpha}\) for some \(\alpha<3/2\), ideally \(\alpha=1\)? The bound must be uniform over sparse families, possibly with scalar \(A_\infty\)-type refinements as in P114.
- Status: STILL OPEN.
- Evidence:
  - Upper bound \(3/2\):
    - Bickel–Wick, "A study of the matrix Carleson embedding theorem with applications to sparse operators", arXiv:1503.06493, Theorem 1.4.
    - Isralowitz–Kwon–Pott, "Matrix weighted norm inequalities for commutators and paraproducts with matrix symbols", J. London Math. Soc. 96 (2017) 243–270, doi 10.1112/jlms.12053.
    - P114.
  - Linear bound for "simple" (chain-like) sparse families: P114 Lemma 5.7. Petermichl's 9ECM survey: "simple sparse operators … enjoy linear matrix weighted bounds", and DPTV "use a sparse collection that just fails to be simple and construct on top of it a dyadic sparse paraproduct". That paraproduct is cancellative, not positive.
  - Treil–Volberg, "Matrix weights and a maximal function with exponent 3/2", Adv. Nonlinear Stud. 25 (2025) 285–297, doi 10.1515/ans-2023-0170.
    - Theorem 2.4 is a \(cQ^{3/2}\) lower bound for the weighted sparse-type operator \(\widetilde L_{E,W}f=\sum_I\langle W^{-1}\rangle_I\langle Wf\rangle_I1_{E_I}\), not for \(L_{\mathcal S}\otimes I_d\).
    - Cruz-Uribe's survey (arXiv:2508.13352) summarizes this as "also the best possible for sparse operators: see Treil and Volberg". That refers to \(\widetilde L_{E,W}\).
- Most recent confirmation of openness: Treil–Volberg (2025). On \(\widetilde M_W\): "The upper bound is an open question, but we suspect that it is \(\lesssim[W]^{3/2}\)". Also: "To get the upper bound for \(\widetilde M_W\) it is sufficient to estimate the linear operators \(\widetilde L_{E,W}\), which, unfortunately, we are not able to do at the moment." No 2024–2026 paper gives a lower bound \(>Q\) or an upper bound \(<Q^{3/2}\) for \(L_{\mathcal S}\otimes I_d\).
- Best known results now: \(Q\lesssim\sup_{\mathcal S}\|L_{\mathcal S}\|_{L^2(W)}\lesssim Q^{3/2}\). The upper bound is linear for simple sparse families.
- Searches done:
  - OpenAlex: full text "sparse operator" + "matrix weight" + "lower bound" (2024–2026, 10); citing P114 (95, filtered).
  - arXiv: `"maximal function with exponent"` (0), `Treil Volberg matrix weights maximal function exponent 3/2` (0).
  - WebSearch on Treil–Volberg and on positive sparse operators with matrix weights.
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=positivity of \(L_{\mathcal S}\) does not reduce the matrix problem to a scalar one, and both known \(Q^{3/2}\) examples use either cancellation (DPTV) or weighted averaging (Treil–Volberg);
  suggested angle=numerically evaluate \(\|L_{\mathcal S}\otimes I_2\|_{L^2(W)}\) on the DPTV and Treil–Volberg \(2\times2\) weights, with their sparse families, as \(Q\) grows. If the growth is \(Q^{3/2}\), extract a proof; if it is about \(Q\), look for a stopping-time argument beyond simple families.
- **Update 2026-12-22 (02:12 PT):** status unchanged. Added to the upper bound \(3/2\): A. Limani, S. Pott, *Sparse Lerner operators in infinite dimensions*, arXiv:2103.17005 (version 4, 2022; preprint), Theorem 2.1: an absolute constant, independent of the matrix size, also for operator-valued weights; the same authors, *The Bergman projection via averages of dyadic sparse operators*, arXiv:2612.24981 (version 2, 21 December 2026; preprint), Theorem 1.2: \(L^p(W)\), \(1<p<\infty\), exponent \(1+\frac1{p-1}-\frac1p\), constant depending only on \(p\) and the sparseness. Statements read in the texts, proofs not checked. Own result (sheet N031, `targets/sparse-matrix-weights/AUDIT.md`): the exponent \(3/2\) is sharp for \(L_{\mathcal S}\otimes I_d\), \(d\ge3\), in the dyadic setting.
- Our progress (verified, from `problems.yaml`): N031 — answered; see [sheet](problems/N031-better-matrix-weighted-estimates-for-positive-sp/problem.pdf), `targets/sparse-matrix-weights/AUDIT.md`.

### P114-Q3: does scalar sparse domination imply convex body domination?
- Statement: if a linear operator \(T\) admits (pointwise or form) sparse domination in the scalar case, does its coordinatewise vector extension admit convex body domination \(Tf(x)\in C\sum_{Q\in\mathcal S}\langle\langle f\rangle\rangle_Q1_Q(x)\), or the corresponding convex-body sparse form?
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20), PARTIALLY SOLVED (2026-12-06).
- Claimed solution (why UNCLEAR): Laukkarinen–Lorist, arXiv:2608.24802 v2 (10 Dec 2026). Theorem A(i): form implication with constant ≲ n·η^{-1}C_Sp; Theorem A(ii) (new in v2): for s = 1 and the form ∫Tf·g, (r,1)-sparse form domination, in particular scalar pointwise sparse domination, implies pointwise convex body domination with constant ≲ n^{max(1/r,1/2)}η^{-1}C_Sp; Remark 4.6: both sharp (complexity-two cancellative shift, d = 1). AI-use disclosure (proof strategies prototyped with an AI tool; a rough version of the proof of Theorem 3.5 found with it; final proof by the authors).
- Evidence:
  - Laukkarinen–Lorist, "Sparse domination implies convex body domination", arXiv:2608.24802 (Aug 2026; an unrefereed 2026 preprint).
    - Theorem A: for \(1\le r,s<\infty\) with \(1/r+1/s>1\), an \((r,s)\)-sparse form bound for \(T\) with constant \(C_{\mathrm{Sp}}\) implies an \((r,s)\)-convex-body sparse form bound for the \(\mathbb C^n\)-valued extension, with constant \(\lesssim n^{1+1/r+1/s}\eta^{-1}C_{\mathrm{Sp}}\) and a \(1/(2\cdot3^d)\)-sparse family (\(d\) is the ambient dimension, \(\eta\) the sparseness of the scalar bound). Dyadic versions are Theorems 2.6 and 2.8.
    - Quote: "It was conjectured in [35] that sparse domination implies convex body domination. A partial result was achieved in [18, Corollary 5.4] … In this paper we provide a proof of the full general statement." Here [35] is P114.
  - Hytönen, "Some remarks on convex body domination", J. Math. Anal. Appl. 529 (2024) 127565, doi 10.1016/j.jmaa.2023.127565, arXiv:2301.00617: localized sparse estimates imply convex body domination (Corollary 5.4), with an \(n^{3/2}\)-type loss.
- Most recent confirmation of openness: superseded by the v2 claim; v1 (Aug 2026) treated the form version as the conjecture and did not claim a pointwise-to-pointwise statement.
- Best known results now:
  - Form version: constant \(n^{1+1/r+1/s}\), which is \(n^3\) for \((1,1)\) forms.
  - Pointwise version: only under Hytönen's localized hypotheses.
- Searches done:
  - arXiv: `convex body domination` (37).
  - zbMATH: `ti:"convex body" & py:2023-2026` (41), `ti:sparse & ti:"convex body"` (2).
  - OpenAlex: citing P114 (95, filtered).
  - WebSearch "Laukkarinen Lorist Sparse domination implies convex body domination".
  - All on 2026-12-06.
- Attack assessment: precision=semi (pointwise versus form, and constants); tractability in a 2-day intense effort=medium; key difficulty=pointwise convex-body domination needs one sparse family serving all directions of \(\mathbb C^n\) at once;
  suggested angle=test whether operator-free sparse domination (Lerner–Lorist–Ombrosi: pointwise sparse domination via the grand maximal truncation operator) passes to \(\mathbb C^n\)-valued functions with John-ellipsoid averaging. Also check whether the power of \(n\) in Theorem A can be lowered to \(n^{1/2}\).
- 2026-12-21: **SOLVED (preprint).** Laukkarinen–Lorist, "Sparse domination implies convex body domination", arXiv:2608.24802v2 (10 Dec 2026; unrefereed; automated assistance disclosed by the authors), Theorem A (i) (forms) and (ii) (pointwise), linear in the vector dimension for (1,1); Remark 4.6 (optimal for fixed sparseness). Proofs of Theorem A and Remark 4.6 checked line by line by two readers, no gap (`catalog/recheck/second_check_N032.md`). Not settled, but not part of the question: the order of the best C/η in the pointwise bound for the Hilbert transform (between √n and n).

### P116-Q1: Grünbaum's inequality for sections (Fradelizi–Meyer–Yaskin question)
- Statement: For a convex body K ⊂ R^n with centroid at 0, a k-dimensional subspace E, and θ ∈ E ∩ S^{n−1}, find the sharp c(n,k) with vol_k(K ∩ E ∩ {⟨x,θ⟩ ≥ 0}) ≥ c(n,k)·vol_k(K ∩ E).
- Status: SOLVED
- Evidence:
  - S. Myroshnychenko, M. Stephen, N. Zhang, "Grünbaum's inequality for sections", J. Funct. Anal. (2018), DOI 10.1016/j.jfa.2018.04.001, arXiv:1711.00998, prove c(n,k) = (k/(n+1))^k. The bound is sharp, with equality cases, and they also give a γ-concave functional version.
  - The hypotheses match FMY's question exactly: P116 uses d for the ambient dimension and dim L = k.
  - Further generalization: Letwin–Yaskin, arXiv:2410.04741.
- Most recent confirmation of openness: n/a.
- Best known results now: c(n,k) = (k/(n+1))^k. In P116's notation (ambient dimension d, k = d − n + 1) this is (1 − n/(d+1))^{d−n+1}, which tends to e^{−n} as d → ∞, matching the functional constant.
- Searches done (2026-12-06):
  - OpenAlex title search "Grunbaum's inequality for sections" (found the JFA 2018 paper, 24 citations).
  - arXiv API: abstract of 1711.00998; abs:"Grunbaum" AND abs:sections (0, diacritics issue); abs:"maximal section" AND abs:"convex body" (3, including 2410.04741).
  - MathOverflow "Grunbaum inequality sections" (0), "Grunbaum centroid" (0); MSE (0/4, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.

### P117-Q1: Improved Beckner inequalities on the Hamming cube for p ∈ (1,2) \ {3/2}
- Statement: For p ∈ (1,2) \ {3/2}, does the improved Beckner inequality E M_p(f, |∇f|) ≤ M_p(Ef, 0) hold on {−1,1}^n uniformly in n? Here M_p is the Hermite-function majorant that Paata Ivanisvili and A. Volberg used in Gauss space. Equivalently, does M_p satisfy the paper's cube two-point inequality (8)?
- Status: STILL OPEN.
- Evidence:
  - On the cube only p = 3/2 is known: the paper, and Paata Ivanisvili, A. Volberg, "Poincaré inequality 3/2 on the Hamming cube", Rev. Mat. Iberoam. (2019), DOI 10.4171/rmi/1122.
  - Gauss space:
    - Paata Ivanisvili, A. Volberg, "Improving Beckner's bound via Hermite functions", Anal. PDE 10 (2017), all p ∈ (1,2).
    - Y. Hariya, arXiv:2604.12462 (Apr 2026): a different, stochastic improvement for 4/3 ≤ p < 2, with no discrete statement.
  - None of the citing works of these papers treats another p on the cube.
- Most recent confirmation of openness: no later paper restates the cube question; Hariya (2026) works only in Gauss space.
- Best known results now: cube: p = 3/2, with M(x,y) = Re(x + iy)^{3/2}; Gauss space: all p ∈ (1,2).
- Searches done (2026-12-06):
  - OpenAlex citing works of the paper W2763135263 (11 citations, 10 listed) and of P120 W2623512859 (7).
  - OpenAlex citing works of W2467125542 (6) and W2514589972 (8).
  - OpenAlex search "Beckner inequality Hamming cube": 147 (top 28 scanned).
  - OpenAlex full text `"Beckner" "Hamming cube" "Hermite functions"`: 3; `"Improving Beckner" "Hamming cube"`: 3.
  - arXiv API queries (Beckner AND cube; Bellman AND cube) failed with HTTP 429/503.
  - WebSearch "improved Beckner inequality Hamming cube all p in (1,2) discrete Hermite functions Ivanisvili Volberg 2026": 5.
  - Keyword scan of the AI-preprint repository and the AI-assisted-paper index: nothing on Beckner or Poincaré on the cube.
- Attack assessment: precision=semi (precise once M_p is fixed); tractability in a 2-day intense effort=medium; key difficulty=a two-point inequality for a transcendental special function; at p = 3/2 the dual Bellman function is a harmonic cubic, which has no analogue here;
  suggested angle=test the two-point inequality for M_p numerically at p = 4/3 and 5/4. A violation would show this route fails; robust positivity would suggest an interval-arithmetic proof.
- Our progress (verified, from `problems.yaml`): N204 — answered; see [sheet](problems/N204-improved-beckner-inequalities-on-the-hamming-cub/problem.pdf), `targets/beckner-cube/AUDIT.md`.

### P117-Q2: Sharp constant in the L^p Poincaré inequality on the cube, 1 < p < 2
- Statement: For 1 < p < 2, what is the best constant κ_p with κ_p (E|f|^p − |Ef|^p)^{1/p} ≤ (E|∇f|^p)^{1/p} for all n and all real f on {−1,1}^n, and is κ_p = s_{p′} for p near 2?
- Status: STILL OPEN.
- Evidence: no work after 2018 gives new bounds for 1 < p < 2. The endpoint p = 1 (P120-Q1) is solved (two preprints of 2026; proof checked twice by this project, 2026-12-21). Durcik–Paata Ivanisvili–Roos–Xie (arXiv:2602.20462) prove the sharp L¹ inequality only for Boolean f.
- Most recent confirmation of openness: Durcik–Paata Ivanisvili–Roos–Xie (Feb 2026), for p = 1: "it is still open to determine the sharp constant in this inequality for real-valued f" (written before the solution of P120-Q1). Nothing newer for 1 < p < 2 was found.
- Best known results now: κ_p ≥ s_{p′} (Theorem 1.1 of the paper); κ_p^p = c_p ≥ (2/π)^p/2 (from T_p ≥ (2/π)^p and 2c_p ≥ T_p); κ_p is at most the Gaussian constant (CLT).
- Searches done (2026-12-06): as for P117-Q1, plus:
  - OpenAlex full text `"Lust-Piquard" "Poincare"` since 2025-06: 40 (nothing on 1 < p < 2).
  - T. Tao's table of optimization constants, entries 11a and 11b.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=there is no candidate extremizer for 1 < p < 2 (neither half-cubes nor Gaussian limits are known to be extremal);
  suggested angle=exact numerical optimization over small n to locate extremizers, then a Bellman two-point inequality.
- 2026-12-21: the status stays STILL OPEN for 1 < p < 2; p = 1 is settled (P120-Q1), and with it the lower bound of this project improves to κ_p^p = c_p ≥ (2/π)^{(4−3p)/2} for 1 < p ≤ 4/3, see the last line of P120-Q2.
- Our progress (verified, from `problems.yaml`): N205 — answered; see [sheet](problems/N205-sharp-constant-in-the-l-p-poincar-inequality-on/problem.pdf), `targets/cube-poincare-duality/AUDIT.md`.

### P120-Q1: Sharp L¹ Poincaré constant √(2/π) on the Hamming cube
- Statement: For every n and every f : {−1,1}^n → ℝ, is √(2/π) · E|f − Ef| ≤ E|∇f|, with |∇f| = (Σ_j ((f(x) − f(S_j x))/2)²)^{1/2}?
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved by a self-archived Oct 2026 preprint whose main theorems are machine-checked in Lean 4, and independently by an unrefereed AI-assisted Nov 2026 preprint). There is no refereed human-readable proof yet.
- Evidence:
  - Tomar, "The L1 Poincaré constant of the Hamming cube", preprint DOI 10.5281/zenodo.23524863 (21 Oct 2026). Proves that the optimal constant is √(π/2), i.e. the inequality above with sharp constant.
    - It comes with a public Lean 4 development (tag v3). Its README states that the main theorems use only the standard axioms and contain no `sorry`.
  - B.-X. Han, Y.-H. Wang, "Fourier positivity and sharp Poincaré inequalities on graphs", arXiv:2611.09620 (6 Nov 2026; AI tools acknowledged). An independent proof via a Beckmann-boundary relaxation and a Fourier positivity principle: "the optimal dimension-free constant in the classical L1-Poincaré inequality on the Hamming cube is √(π/2), answering a question of Ivanisvili et al."
  - T. Tao's table of optimization constants, entry 11a (fetched 2026-12-06): verified bounds √(π/2) ≤ C ≤ π/2 − 0.00013 (Paata Ivanisvili–Stone, arXiv:2407.04835). The value √(π/2) is listed as an unverified claim.
- Most recent confirmation of openness (before the claims): Durcik–Paata Ivanisvili–Roos–Xie, arXiv:2602.20462 (Feb 2026): "it is still open to determine the sharp constant in this inequality for real-valued f".
- Best known results now: claimed C = √(π/2). Verified: C ≤ π/2 − 0.00013. Preprint (no journal version found): C < π/2 (Paata Ivanisvili–D. Li–R. van Handel–A. Volberg, arXiv:1811.05584); Ben-Efraim–Lust-Piquard give C ≤ π/2.
- Searches done (2026-12-06):
  - OpenAlex search "sharp L1 Poincare inequality Hamming cube": 32 (found both preprints).
  - OpenAlex citing works of P120 (7) and P117 (11).
  - T. Tao's table (entries 11a, 11b).
  - Texts of 1811.05584, 2602.20462 and 2611.09620 read; README and theorem files of the Lean repository checked.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (verification); key difficulty=refereeing;
  suggested angle=not a research target.
- 2026-12-21: **SOLVED (preprint).** First public proof: T. S. Tomar (October 2026, DOI 10.5281/zenodo.23524863), Theorem 1.1; independent proof of a stronger inequality: Han–Wang, arXiv:2611.09620v1 (6 Nov 2026), Corollary 6.1 with q = 2. Both unrefereed; automated assistance disclosed by the authors. E|f − Ef| ≤ √(π/2) E|∇f| for all n and all real f, sharp. Complete proof checked line by line, independently, by two readers, no gap (`catalog/recheck/sweep2_G.md`, block N206; `catalog/recheck/second_check_N206.md`); the status does not rest on the public formalization, which was rebuilt in the second check. Condensed proof on the sheet N206. Not part of the question, and open: complex-valued f.

### P120-Q2: Best constants c_p, T_p in the L^p Poincaré/Sobolev inequalities on the cube, 1 ≤ p < 2
- Statement: For 1 ≤ p < 2, what are the optimal dimension-free constants c_p and T_p in c_p (E|f|^p − |Ef|^p) ≤ E|∇f|^p and T_p E|f − Ef|^p ≤ E|∇f|^p, over all n and all real f on {−1,1}^n?
- Status: PARTIALLY SOLVED. The endpoint p = 1 is solved (P120-Q1; two preprints of 2026, proof checked twice by this project, 2026-12-21); the earlier improvements of the classical bound at p = 1 are preprints as well (arXiv:1811.05584, arXiv:2407.04835; no journal version found on arXiv or Crossref, 2026-12-07); nothing new for 1 < p < 2.
- Evidence:
  - p = 1: T_1 = c_1 = √(2/π) (P120-Q1: Tomar, October 2026; Han–Wang, arXiv:2611.09620; preprints). Before: the L¹ constant is < π/2, i.e. T_1 > 2/π (arXiv:1811.05584; preprint, no journal version found).
  - 1 < p < 2: no new bounds were found.
- Most recent confirmation of openness: as P117-Q2.
- Best known results now: T_p ≥ c_p ≥ s_{p′}^p; T_p ≥ (2/π)^p; 2c_p ≥ T_p; for p = 1: c_1 = T_1 = √(2/π).
- Searches done (2026-12-06): as for P117-Q1, P117-Q2 and P120-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=as P117-Q2;
  suggested angle=test whether the Beckmann-boundary and Fourier-positivity method of Han–Wang (arXiv:2611.09620) extends from p = 1 to p ∈ (1,2).
- 2026-12-21: the status stays PARTIALLY SOLVED; p = 1 is settled (P120-Q1). Corollary, derived by two readers of this project (sheet N207, now item (5), with a complete proof since 2026-12-22): c_p, T_p ≥ (2/π)^{(4−3p)/2} for 1 < p ≤ 4/3, so c_p and T_p tend to √(2/π) as p → 1. It combines the bound ‖∇Δ^{−1}(g − Eg)‖_∞ ≤ √(π/2)‖g‖_∞ of Tomar and of Han–Wang with the quartic inequality of this project (N207, item (2), q = 4). Open: c_p and T_p for 1 < p < 4/3.
- 2026-12-22: the status stays PARTIALLY SOLVED. The bound (2/π)^{(4−3p)/2} ≤ c_p ≤ T_p ≤ 1 for 1 ≤ p ≤ 4/3 now has a complete proof in this project (sheet N207, item (5), `targets/poincare-cube-lp-2/AUDIT.md`; hostile audit and blind reconstruction passed); it no longer rests on the two preprints. Exact values: √(2/π) at p = 1, and 1 for 4/3 ≤ p ≤ 2. Open: c_p and T_p for every p with 1 < p < 4/3. A search on 2026-12-22 found nothing new for 1 < p < 4/3.
- Our progress (verified, from `problems.yaml`): N207 — partial; see [sheet](problems/N207-best-constants-c-p-t-p-in-the-l-p-poincar-sobole/problem.pdf), `targets/cube-poincare-duality/AUDIT.md`.

### P120-Q3: Discrete surface-measure constant σ(p) (is σ(1) = 1?)
- Statement: Let σ(p) = inf E w_A^{p/2} over n and balanced A ⊂ {−1,1}^n (|A| = 2^{n−1}), where w_A(x) is the number of boundary edges of A at x. Is σ(1) = 1, i.e. E√(w_A) ≥ 1, and what is σ(p) for 1 ≤ p < 2?
- Status: SOLVED (preprint; affirmative: σ(p) = 1 for all p ≥ 1). The proof is an unrefereed, computer-assisted Feb 2026 preprint by established researchers. It states no AI involvement and nobody disputes it. The refereed predecessor gives σ(p) = 1 for p ≥ 1.00114 and its revised version points to the full result.
- Evidence:
  - P. Durcik, Paata Ivanisvili, J. Roos, X. Xie, "Sharp isoperimetric inequalities on the Hamming cube II: The critical exponent", arXiv:2602.20462 (24 Feb 2026; computer-assisted with interval arithmetic; verification code public).
    - Theorem 1.1: E√(h_A) ≥ |A| √(log₂(1/|A|)) for |A| ≤ 1/2.
    - Consequence (1.4): E√(s_f) ≥ 1 for balanced Boolean f, which is exactly σ(1) = 1 (s_f = w_A).
    - Conflict of interest: the curator of this collection is a co-author of this preprint, of its refereed predecessor and of the source. Therefore two other readers of this project read the complete proof independently and redid all computations with their own programs (2026-12-22, `catalog/recheck/deep_check_N208_A.md`, `catalog/recheck/deep_check_N208_B.md`): the theorem is correct after additions of one line each. Two co-authors have published machine-checked formal proofs of Theorem 1.1 (November 2026); the two readings do not use them. The one of X. Xie was compiled here without error, and its statement is Theorem 1.1.
    - Independent later proofs of stronger inequalities by other authors (December 2026; unrefereed, computer-assisted, not checked by us): A. Javanmard, V. Mirrokni, D. P. Woodruff, arXiv:2612.11578v2, Theorem 1.1; J. Chen, S. Watanabe, L. Yu, arXiv:2612.13118v1, Theorem 1; Vu Khac Ky, arXiv:2612.22557v1, Theorem 1.1. The first two prove E[√(T_ρ g) + √(1 − T_ρ g)] ≥ √((1−ρ)/2) + √((1+ρ)/2) for balanced g: {−1,1}^n → {0,1}. With p = (1−ρ)/2 → 0 and n fixed, the left side is 1 + √p·E√(w_A) + O(p) for A = {g = 1}, and the right side is 1 + √p + O(p); so E√(w_A) ≥ 1.
  - Refereed: P. Durcik, Paata Ivanisvili, J. Roos, "Sharp isoperimetric inequalities on the Hamming cube near the critical exponent", Adv. Math. (2026), DOI 10.1016/j.aim.2026.111264, arXiv:2407.12674. Proves E h_A^β ≥ |A|(log₂(1/|A|))^β for β ≥ 0.50057, hence σ(p) = 1 for p ≥ 1.00114.
    - Its revised arXiv version (v2, Sep 2026, Remark 1.2) states that the full range β ≥ 0.5 is proved in the follow-up paper above.
  - Earlier: β ≥ log₂(3/2) ≈ 0.585 (Kahn–Park, Proc. Amer. Math. Soc. 148 (2020)); for half-size sets, β ≥ 0.53 (Beltran–Paata Ivanisvili–Madrid, Trans. Amer. Math. Soc. 2026, DOI 10.1090/tran/9743).
  - T. Tao's table of optimization constants, entry 11b (fetched 2026-12-06): it lists 0.50057 as the "current best published" bound and says the Feb 2026 preprint "solves the problem by establishing β=0.5". This sentence was added there by the curator of this collection himself (public commit of 25 February 2026), so it is no independent support.
- Most recent confirmation of openness: not applicable.
- Best known results now: σ(p) = 1 for all p ≥ 1 (preprint; refereed for p ≥ 1.00114); σ(p) = 0 for p < 1 (Hamming balls).
- Searches done (2026-12-06): OpenAlex citing works of P120 (7); texts of 2407.12674v2 and 2602.20462 read; T. Tao's table (entry 11b).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### P120-Q4: Is the two-point Bellman condition necessary for gradient inequalities on the cube?
- Statement: If E Õ(f, |∇f|) ≤ F(Ef) holds for all n and all real f on {−1,1}^n, must there be M ≥ Õ with M(·,0) ≤ F satisfying 2M(x,y) ≥ M(x+a, √(a²+(y+b)²)) + M(x−a, √(a²+(y−b)²)) for all x, a, b and y ≥ 0?
- Status: STILL OPEN.
- Evidence: no paper addresses necessity.
- Most recent confirmation of openness: none (the question has not been restated).
- Best known results now: sufficiency (the paper); for dyadic square functions the analogous conditions are necessary and sufficient (the paper's (24)–(25) and (27)).
- Searches done (2026-12-06):
  - OpenAlex full text `"Hamming cube" "two-point inequality" "necessary and sufficient"`: 1 (Paata Ivanisvili–Russell, Anal. PDE 2023, unrelated).
  - OpenAlex full text `"Hamming cube" "Bellman function" "necessary"` since 2018: 9 (none relevant).
  - Citing works of P117 and P120 (11 and 7).
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium-low; key difficulty=cube gradient inequalities lack the concatenation (dyadic) structure that makes Bellman functions necessary;
  suggested angle=look for a counterexample: a valid cube inequality (Õ, F) proved by other means (e.g. Talagrand-type isoperimetry) whose least two-point supersolution exceeds F.
- Our progress (verified, from `problems.yaml`): N209 — answered; see [sheet](problems/N209-is-the-two-point-bellman-condition-necessary-for/problem.pdf), `targets/two-point-bellman/AUDIT.md`.

### P121-Q1: Exponentially many maximal self-avoiding paths (non-directed case)
- Statement: For i.i.d. weights with values in a finite set Θ on ℤ^d (d ≥ 2), is there δ > 0 such that, for all large n, the number of weight-maximizing self-avoiding paths of length n from 0 is at most 2^{δn} with probability at most e^{−δn} (and similarly point to point)?
- Status: STILL OPEN.
- Evidence:
  - None of the 6 citing works of Duminil-Copin–Kesten–Nazarov–Peres–Sidoravicius (Ann. Probab. 48 (2020)) treats self-avoiding or undirected maximal paths. They include Benjamini–Tzalik arXiv:2311.10014, Fukushima–Junk (PTRF 2022), a survey and theses.
  - Closest analogue (first-passage percolation, minimization, no length constraint): S. Nakajima, "On properties of optimal paths in first-passage percolation", J. Stat. Phys. (2019), arXiv:1709.03647. "The number of optimal paths has an exponential growth if the distribution has an atom", proved by the van den Berg–Kesten resampling argument. See also Y. Zhang, arXiv:1905.12819.
- Most recent confirmation of openness: none since DKNPS (2020).
- Best known results now: directed last-passage percolation with finite Θ (DKNPS Theorems 1–2); first-passage percolation with atoms (Nakajima).
- Searches done (2026-12-06):
  - OpenAlex DOI 10.1214/19-AOP1419: W2783902639 (6 citations).
  - OpenAlex search "Properties of optimal paths in first passage percolation Nakajima": 138; citing works of Nakajima (W2755401333): 7.
  - OpenAlex search "number of maximal paths greedy lattice paths self-avoiding last passage percolation exponentially many": 50 (top 14 scanned).
  - WebSearch "number of maximal paths last-passage percolation exponentially many geodesics atomic weights unbounded OR countable OR self-avoiding … extension": 5.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=local re-routings must preserve self-avoidance and the fixed length n, and maximal self-avoiding paths have no monotone (directed) structure;
  suggested angle=Nakajima-type resampling: show that a maximal path meets linearly many "switchable" local patterns (e.g. 2×2 squares with suitable weights) where an equal-length, equal-weight detour exists.
- 2026-12-22: literature status unchanged (STILL OPEN). Partial results of this project, hostile audits and blind reconstructions passed (sheet N210, Theorems 1–3; `targets/saw-maximal-paths-2/AUDIT.md`): in the plane the statement holds, with $2^{\delta n}$ paths and probability $1-e^{-\delta n}$, for every finite law with $\mathbb P(\omega_0=\max)<p_c^{\rm site}(\mathbb Z^2)$ (for example the fair coin; every maximal path can then be changed in linearly many disjoint squares) and for every finite law with $\mathbb P(\omega_0=\max)\ge1-q_0$, $q_0>0$ absolute, very small, not computed. For $d\ge3$ and $\mathbb P(\omega_0=\max)<p_c^{\rm site}(\mathbb Z^d)$ it follows from a deterministic re-linking statement for cubes, which is proved only for $d=2$. Open: the plane with $p_c^{\rm site}(\mathbb Z^2)\le\mathbb P(\omega_0=\max)<1-q_0$; every non-constant law in $d\ge3$; the point-to-point version. Searches of 22 December 2026 (36 arXiv queries, Crossref, OpenAlex, web): no paper on the number of maximal self-avoiding paths of fixed length; the source still has 6 citing works.
- 2026-12-22 (second entry): literature status unchanged (STILL OPEN). New partial result of this project, hostile audit and blind reconstruction passed (sheet N210, Theorems 1 and 4; `targets/saw-maximal-paths-2/AUDIT.md`, part 3): in the plane the statement holds for every finite law with $\mathbb P(\omega_0=\max)\ne p_c^{\rm site}(\mathbb Z^2)$. In particular, for site percolation with $p_c^{\rm site}(\mathbb Z^2)<p<1$ the number $N_n$ of open self-avoiding paths with $n$ sites from $0$ satisfies $\mathbb P(1\le N_n\le2^{\delta n})\le e^{-\delta n}$ for large $n$. This replaces the range $\mathbb P(\omega_0=\max)\ge1-q_0$ in the entry above. Open: the plane with $\mathbb P(\omega_0=\max)=p_c^{\rm site}(\mathbb Z^2)$; every non-constant law in $d\ge3$; the point-to-point version.
- 2026-12-22 (third entry): literature status unchanged (STILL OPEN). Part 4 of `targets/saw-maximal-paths-2` (hostile audit and two blind reconstructions passed; sheet N210, Theorem 1): the remaining case $\mathbb P(\omega_0=\max)=p_c^{\rm site}(\mathbb Z^2)$ is settled, so **in the plane the statement holds for every law with finite support**. Open: $d\ge3$, and the point-to-point version.
- 2026-12-22 (fourth entry): literature status unchanged (STILL OPEN). New partial result of this project for $d\ge3$ (sheet N210, Theorem 5; `targets/saw-maximal-paths-4/AUDIT.md`; two different complete proofs, each read by the author of the other one): for every finite law with $p_c^{\rm site}(\mathbb Z^d)<\mathbb P(\omega_0=\max)<1$ there are at least $2^{\delta n}$ maximal self-avoiding paths with $n$ sites, except with probability at most $\exp(-\delta n^{(d-1)/d})$. So the number of paths is as in the statement, the bound for the probability is weaker. For these laws the statement is equivalent to: the probability that $0$ lies in a finite open cluster and that the number of open self-avoiding paths with $n$ sites from $0$ is between $1$ and $2^{\delta n}$ is at most $e^{-\delta n}$. Open: $d\ge3$ and every law that is not constant (for $\mathbb P(\omega_0=\max)<p_c^{\rm site}(\mathbb Z^d)$ the statement follows from the re-linking statement in the first entry); the point-to-point version.
- 2026-12-22 (fifth entry): literature status unchanged (STILL OPEN). New partial result of this project (sheet N210, Theorem 3; `targets/saw-maximal-paths-3/AUDIT.md`; hostile audit and blind reconstruction of level 1 passed, two different complete proofs): **for every $d\ge2$ the statement holds for every finite law with $\mathbb P(\omega_0=\max)<p_c^{\rm site}(\mathbb Z^d)$**, with $2^{\delta n}$ paths and probability $1-e^{-\delta n}$; every maximal path can then be changed in linearly many disjoint $\ell^1$ balls of a fixed radius. The condition on re-linking in cubes in the first entry is replaced by a theorem on re-linking in $\ell^1$ balls. Open: $d\ge3$ and $p_c^{\rm site}(\mathbb Z^d)\le\mathbb P(\omega_0=\max)<1$, and the point-to-point version.
- 2026-12-22 (sixth entry): literature status unchanged (STILL OPEN). New partial result of this project (sheet N210, Theorem 6; `targets/saw-maximal-paths-4/AUDIT.md`, Part A2; hostile audit and blind reconstruction of level 1 passed, two different complete proofs): **for every $d\ge2$ there is $q_0(d)>0$, not explicit, such that the statement holds, with $2^{\delta n}$ paths and probability $1-e^{-\delta n}$, for every finite law with $\mathbb P(\omega_0=\max)\ge1-q_0(d)$.** So for $d\ge3$ the statement is proved for $\mathbb P(\omega_0=\max)<p_c^{\rm site}(\mathbb Z^d)$ and for $\mathbb P(\omega_0=\max)\ge1-q_0(d)$, and open for $p_c^{\rm site}(\mathbb Z^d)\le\mathbb P(\omega_0=\max)<1-q_0(d)$ (above $p_c^{\rm site}(\mathbb Z^d)$ with the weaker probability bound of the fourth entry). The point-to-point version is open.
- 2026-12-22 (seventh entry): literature status unchanged (STILL OPEN). New partial result of this project (sheet N210, Theorem 7; `targets/saw-maximal-paths-2/AUDIT.md`, part 5; hostile audit and blind reconstruction of level 1 passed): there are absolute constants $d_0$ (not computed) and $c_1>0$ such that **for $d\ge d_0$ the statement holds, with $2^{\delta n}$ paths and probability $1-e^{-\delta n}$, for every finite law with $p_c^{\rm site}(\mathbb Z^d)\le\mathbb P(\omega_0=\max)\le c_1\log d/d$**, critical value included. With the fifth entry: for $d\ge d_0$ for every finite law with $\mathbb P(\omega_0=\max)\le c_1\log d/d$. Open: $d\ge3$ and all other laws with $p_c^{\rm site}(\mathbb Z^d)\le\mathbb P(\omega_0=\max)<1-q_0(d)$, and the point-to-point version.
- 2026-12-22 (eighth entry): literature status unchanged (STILL OPEN). **The statement is proved by this project in full: for every $d\ge2$ and every law with finite support there are $\delta>0$ and $n_0$ with $\mathbb P(|\Pi^{(n)}_{\max}|\le2^{\delta n})\le e^{-\delta n}$ for all $n\ge n_0$** (sheet N210, Theorem 1; status of the project: solved). New since the seventh entry: every finite law with $p_c^{\rm site}(\mathbb Z^d)<\mathbb P(\omega_0=\max)<1$ (`targets/saw-maximal-paths-4/AUDIT.md`, Part A3; two hostile audits, blind reconstruction of level 1 by the second of two readers) and every finite law with $p_c^{\rm site}(\mathbb Z^d)\le\mathbb P(\omega_0=\max)\le p_c^{\rm site}(\mathbb Z^d)+\kappa(d)$, critical value included (`targets/saw-maximal-paths-5/AUDIT.md`; hostile audit and blind reconstruction of level 1). Together with the fifth entry (below $p_c^{\rm site}$) this covers all finite laws. Consequence: for site percolation with any $0<p<1$ the number $N_n$ of open self-avoiding paths with $n$ sites from $0$ satisfies $\mathbb P(1\le N_n\le2^{\delta n})\le e^{-\delta n}$ for large $n$. Not claimed: the value of $\delta$, the point-to-point version, laws with infinite support.
- Our progress (verified, from `problems.yaml`): N210 — answered; see [sheet](problems/N210-exponentially-many-maximal-self-avoiding-paths-n/problem.pdf), `targets/saw-maximal-paths-4/AUDIT.md`.

### P121-Q2: Countable value sets and unbounded weights
- Statement: Do DKNPS's results (exponentially many maximal directed paths with probability ≥ 1 − e^{−δn}) extend to i.i.d. weights with countably many values, and to unbounded atomic weights under moment conditions?
- Status: STILL OPEN.
- Evidence: none (same searches as P121-Q1).
- Most recent confirmation of openness: none since DKNPS (2020).
- Best known results now: finite Θ (DKNPS); for continuous distributions the maximizer is a.s. unique, so some atomic structure is necessary.
- Searches done (2026-12-06): as for P121-Q1.
- Attack assessment: precision=semi (the moment conditions are unspecified); tractability in a 2-day intense effort=medium; key difficulty=the DKNPS argument uses finiteness of Θ (a uniform gap between attainable weight differences and bounded influence of a single site);
  suggested angle=truncation: weights lie in a finite set except at sparse large sites, whose effect on maximal paths is controlled by greedy-lattice-animal bounds (Cox–Gandolfi–Griffin–Kesten; Martin), so that DKNPS's local modifications run away from them.
- Our progress (verified, from `problems.yaml`): N211 — answered; see [sheet](problems/N211-countable-value-sets-and-unbounded-weights/problem.pdf), `targets/lpp-weights/AUDIT.md`.

### P124-Q1: A uniform upper bound for the extremal solution of the Gelfand problem with strong advection, for general nonlinearities
- Statement: In the GMN setting (unit disc, advection of strength $\alpha$, convex nondecreasing $C^1$ Osgood-type $f$, admissible $\varphi,\psi$), does $u^*_\alpha(0)\le cA$ hold with $f'(A)=C\log\alpha$, for all such $f$, without the growth-regularity hypothesis of GMN Theorem 1.3?
- Status: SOLVED (preprint), since 2026-12-20. Earlier UNCLEAR (claimed solved by an unrefereed preprint, arXiv:2607.22306, whose upper-bound proof the checker read). Re-check of 2026-12-20 (`catalog/recheck/second_check_N177.md`): both proofs (Thm 1.1 upper bound, Thm 1.2 lower bound) checked line by line, no gap; the preprint is an undergraduate research project carried out under the guidance of Gordon and Nazarov (two of the three authors of the source), human-written, undisputed, v1 only, unrefereed. Counted under the policy's first bullet (see `catalog/INSTRUCTIONS_openness.md`, clarification of 2026-12-20).
- Evidence: A. Czemerinski, A. Mikheyenko, N. Tannas, P. Yao, "Gelfand-type problem for turbulent jets: sharp $L^\infty$ bound on extremal solutions", arXiv:2607.22306 (July 2026; an REU project that thanks Gordon and Nazarov).
  - Thm 1.1: for any fixed admissible $\varphi,\psi,f$ there are $\alpha_0,c,C$ with $u^*_\alpha(0)\le cA$, $f'(A)=C\log\alpha$, for all $\alpha\ge\alpha_0$. These are exactly GMN's hypotheses, without the extra hypothesis.
  - Thm 1.2: a matching lower bound $u^*_\alpha(0)\ge\tilde c\tilde A$, $f'(\tilde A)=\tilde C\log\alpha$.
  - Second independent complete reading of both proofs (2026-12-22, `catalog/recheck/deep_check_N177_B.md`): no gap; repairs of one line each.
  - I checked the proof of Lemmas 3.1–3.4: semi-stability with a logarithmic cutoff in the inner region $r\le\alpha^{-1/2}$, plus convexity. Concretely it gives $u^*_\alpha(0)\le2A$ with $f'(A)=\frac{8}{IK}\log\alpha$.
- Most recent confirmation of openness: not applicable.
- Best known results now: $u^*_\alpha(0)\asymp$ the solution of $f'(A)\asymp\log\alpha$, i.e. $\tilde c\tilde A\le u^*_\alpha(0)\le cA$, for every admissible $f$ (arXiv:2607.22306). For $f=e^u$ this gives $u^*_\alpha(0)\asymp\log\log\alpha$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P124: 12, titles scanned (arXiv:2607.22306 among them).
  - arXiv `all:Gelfand AND all:"turbulent jets"`: 2.
  - OpenAlex fulltext "Gelfand-type problem for turbulent jets": 10.
  - zbMATH "Gelfand-type problem turbulent jets": 2.
  - WebSearch "Gelfand-type problem turbulent jets extremal solution L infinity bound general convex nonlinearity sharp": 5 links (the preprint).
- Attack assessment: precision=vague as originally posed ("reasonable bound"), precise as resolved; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none; suggested angle=none.

### P125-Q1: Weissler's conjecture on the Hamming cube (complex hypercontractivity, p < q)
- Statement: For 1 ≤ p ≤ q < ∞ and z ∈ ℂ, is T_z (multiplying the degree-k Walsh part by z^k) a contraction L^p → L^q on {−1,1}^n for all n iff |p − 2 − z²(q − 2)| ≤ p − |z|²q? The open cases were 2 < p < q < 3 and 3/2 < p < q < 2.
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved by an unrefereed AI-assisted 2026 preprint of Yi C. Huang and Paata Ivanisvili, a co-author of the paper). The authors state: "All mathematical arguments and proofs in the final manuscript were checked and written by the authors."
- Evidence: Yi C. Huang and Paata Ivanisvili, "The missing two-point inequality in Weissler's conjecture", arXiv:2607.19769 (v1 22 Jul 2026, v2 18 Sep 2026; AI tools acknowledged). From the abstract: "We prove the remaining strict off-diagonal cases through the corresponding two-point inequality. Our argument gives a self-contained proof for every 2 < p ≤ q < ∞ and, by duality, for every 1 < p ≤ q < 2". The proof is a flow argument. Related: Wu, arXiv:2611.00835 (the case p > q); Paata Ivanisvili–Kalantzopoulos (Proc. Amer. Math. Soc. 2026, Gaussian setting).
- Most recent confirmation of openness (before the claim): the paper (IMRN 2022) and the 2026 abstract: "remained open in the ranges 2 < p ≤ q < 3 and 3/2 < p ≤ q < 2".
- Best known results now: claimed complete. Refereed: everything except the two open ranges (Bonami, Beckner, Weissler 1979; the diagonal p = q in the paper).
- Searches done (2026-12-06):
  - OpenAlex citing works of W2965016153 (15).
  - OpenAlex search "heat smoothing conjecture Hamming cube": 254 (top 24 scanned).
  - arXiv abstract page of 2607.19769 (versions; no journal reference).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (checking the short flow argument would be quick); key difficulty=refereeing;
  suggested angle=not a research target.
- 2026-12-21: **SOLVED (preprint).** Huang–Ivanisvili, "The missing two-point inequality in Weissler's conjecture", arXiv:2607.19769v2 (18 Sep 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1.1 (2 < p ≤ q < ∞) and Step 5 (1 < p ≤ q < 2); with Weissler 1979, Theorem 2′ (p ≤ 2 ≤ q), and the trivial case p = 1 this is the full conjecture. Complete proof checked line by line, independently, by two readers, no gap (`catalog/recheck/sweep2_G.md`, block N212; `catalog/recheck/second_check_N212.md`). Conflict of interest recorded: the curator is a co-author of the preprint; both checks were made by other readers.

### P125-Q2: Heat smoothing conjecture (Mendel–Naor), real-valued case
- Statement: For each p ∈ (1,∞), are there c, C > 0 such that ‖e^{−tΔ}f‖_p ≤ C e^{−cdt}‖f‖_p for all t ≥ 0, all n ≥ d and all real f on {−1,1}^n with Walsh spectrum in {|S| ≥ d}?
- Status: PARTIALLY SOLVED (preprints), since 2026-12-21; see the line of 2026-12-21 at the end of this block. Earlier: UNCLEAR (re-check of 2026-12-20), STILL OPEN (2026-12-06).
- Re-check of 2026-12-20 (`catalog/recheck/H2.md`): S. Heilman, P. Ivanisvili, "Markov–Bernstein inequalities and heat smoothing below L²" (note of 18 Nov 2026; its abstract states that the proofs were produced by AI; no arXiv version or DOI) claims failure for 1 < p < 2 in Gauss space and on the cube. A Hexagon preprint, 2612.03357v2 (17 Dec 2026; primarily AI-generated, no part checked by a human; machine-checked formalization), claims ‖e^{−tΔ}f‖_p ≤ e^{−λt}‖f‖_p with λ = (p−1)d/(256p²L(d)²), L(d) = 1 + ⌊log₂ d⌋, for 2 ≤ p < ∞. Both are unrefereed, so the problem is UNCLEAR and is not attacked further.
- Evidence:
  - K. Domelevo, P. Durcik, V. Fragkiadaki, O. Klein, D. Oliveira e Silva, L. Slavíková, B. Wróbel, "Dimension-free estimates for low degree functions on the Hamming cube", Studia Math. (2025), arXiv:2401.07699v2, Proposition 1.8.
    - ‖e^{−tΔ}f‖_p ≤ exp(−c(p,ε)td)‖f‖_2^{1−θ}‖f‖_{p_ε}^θ; in particular ‖e^{−tΔ}f‖_p ≤ e^{−ctd}‖f‖_{p+ε} for p ≥ 2.
    - They write that this "establishes a weaker version of the heat smoothing conjecture".
  - A. Volberg, "Tail spaces estimates on Hamming cube and Bernstein–Markov inequality", J. Math. Anal. Appl. (2023), arXiv:2208.00472: a result that "falls a bit short of the conjecture".
  - H. Zhang, Proc. Amer. Math. Soc. 151 (2023), arXiv:2205.12833: "the scalar case still remains open".
- Most recent confirmation of openness: DDFKOSW (Studia Math. 2025), as quoted. The heat-smoothing problems of the AIM problem list (2.1, 2.2) are still marked open.
- Best known results now:
  - The paper's Corollary 1.1: exponents t^{1/(2−α_p)} and d^{2−α_p}, with α_p = 1 + (2/π) arctan(|p−2|/(2√(p−1))) ∈ [1,2).
  - Meyer: ‖Δf‖_p ≥ C_p d^{1/2}‖f‖_p for p ≥ 2.
  - Exponential decay with a loss of integrability (DDFKOSW).
- Searches done (2026-12-06):
  - OpenAlex citing works of W2965016153 (15).
  - OpenAlex search "heat smoothing conjecture Hamming cube": 254 (top 24 scanned); full text `"heat smoothing conjecture"`: 6.
  - WebSearch `"heat smoothing conjecture" Mendel Naor Hamming cube solved OR resolved OR proof 2026`: 5.
  - Texts of 2401.07699 and 2208.00472 read.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=dimension-free L^p control of the heat semigroup on tail spaces, i.e. a d-linear Bernstein–Markov inequality for scalar functions; the paper's diagonal complex-hypercontractivity route only gives exponent 2 − α_p;
  suggested angle=feed the off-diagonal Weissler region (P125-Q1, p < q; proved in a preprint of 2026, see there) into the paper's sector argument, and see how much the exponent improves.
- 2026-12-21: **PARTIALLY SOLVED (preprints).** For 1 < p < 2 the conjecture is false, also in its weak form: Heilman–Ivanisvili, "Markov–Bernstein inequalities and heat smoothing below L²" (note of 18 Nov 2026, no arXiv version; unrefereed; automated assistance disclosed by the authors), Theorems 1 and 2: the supremum of ‖e^{−(u/d)Δ}f‖_p/‖f‖_p over all n ≥ d ≥ 1 and real f in the d-tail is 1 for every u > 0, and inf ‖Δf‖_p/(d‖f‖_p) = 0. For p ≥ 2: ‖e^{−tΔ}f‖_p ≤ e^{−λt}‖f‖_p with λ = ((p−1)/(256p²))·d/(1+⌊log₂ d⌋)² (Cortooms, Hexagon preprint 2612.03357v2, Theorem 1; unrefereed; automated assistance disclosed by the author). Both proofs checked line by line, independently, by two readers, no gap (`catalog/recheck/sweep2_G.md`, block N213; `catalog/recheck/second_check_N213.md`). Conflict of interest recorded: the curator is a co-author of the note. Still open: the conjecture for every p > 2 (the factor (log d)²); for 1 < p < 2 the best power of d and the levels d ≥ θn. For each fixed p the weak form, the form with C = 1 and the conjecture are equivalent (tensor powers).
- 2026-12-22 (04:16 PT): **partial result of this project for p > 2** (sheet N213, item (vii); hostile audit and blind reconstruction VALID, `targets/heat-smoothing-p-above-2/AUDIT.md`): for every p > 2 the conjecture follows from one inequality for nonnegative functions, which is open; the weak form holds for all tail functions whose modulus is a product of functions of one variable, with arbitrary signs; an equivalent approximation property for powers of functions of low degree; the tail spaces are not K-closed in (L², L^∞) uniformly in d. Literature status unchanged: PARTIALLY SOLVED; seven arXiv listings of 2026-12-22 gave nothing new on the conjecture. Added to the sheet: for {−1,0,1}-valued functions the conjecture is known for every d (Heilman–Mossel–Oleszkiewicz, Theorem 1.3). Open: the conjecture for every p > 2; for 1 < p < 2 as above.
- 2026-12-22 (07:15 PT): **further partial results of this project for p > 2** (sheet N213, items (vii)(e) and (viii); hostile audits and blind reconstructions VALID, `targets/heat-smoothing-p4/AUDIT.md`). (1) On the cube the conjecture for p is equivalent to a norming form: sgn(g)|g|^{2/p}, deg g ≤ k, has L^p distance at least c‖g‖₂^{2/p} from the tail functions of level D ≥ max(1, Ck). (2) Gauss space, all dimensions m (open for p > 2, m ≥ 2; follows from the cube): the analogue is equivalent to a comparison with one variable at a slower time; at the same time t this comparison is false on windows [d, D] of Hermite degrees for every p > 2 (exact example for p = 4, [4,6], m = 2). (3) p = 4: a criterion that does not depend on m, and exact certificates for E f³Lf ≥ λE f⁴ in all dimensions for eight windows, with λ ≥ 0.81d. The best constants depend on the dimension. Nothing follows for tails without an upper bound for the degree, and nothing for the cube. Literature status unchanged: PARTIALLY SOLVED; sixteen arXiv listings and web searches of 2026-12-22 gave nothing new on the conjecture. Open: the conjecture for every p > 2, also in Gauss space for m ≥ 2; for 1 < p < 2 as above.
- Our progress (verified, from `problems.yaml`): N213 — partial; see [sheet](problems/N213-heat-smoothing-conjecture-mendel-naor-real-value/problem.pdf), `targets/heat-smoothing-real/AUDIT.md`.

### P126-Q1: Sharpness of the chemotactic half-time bound $\tau_C\lesssim L^2/\gamma+\log\gamma$
- Statement: In the radial setting of KNRY Theorem 1.1, with $\rho_1(\cdot,0)$ located at distance $\sim L$ and $M_0\epsilon/\gamma,\gamma,M_0/\theta\ge B$, prove the matching lower bound $\tau_C\gtrsim L^2/\gamma$, possibly up to a $\log\gamma$ factor. More generally, is $\tau_C\approx L^2/\max\{\gamma,\log(\epsilon M_0)\}$?
- Status: STILL OPEN
- Evidence:
  - No lower bound for $\tau_C$ was found.
  - Follow-ups give only upper bounds or treat other models:
    - Gong–Kiselev, "Chemotactic reaction enhancement in one dimension", Comm. Math. Sci. 22 (2024), arXiv:2103.14623 (1D);
    - De Andrade–Kiselev, "Chemotaxis and reactions in anomalous diffusion dynamics", arXiv:2412.19940 (SIAM J. Math. Anal. 2026; single density, fractional diffusion);
    - An–Kiselev–Yao, "Reaction enhancement by flux-limited chemotaxis", arXiv:2508.13704, J. Math. Biol. 92 (2026), DOI 10.1007/s00285-026-02383-5 (flux-limited model, upper bounds).
- Most recent confirmation of openness: the published version (JEMS 25 (2023) 2641–2696, DOI 10.4171/JEMS/1247) keeps "We believe that, possibly up to a logarithmic in $\gamma$ correction, the result of Theorem 1.1 is sharp". No later statement was found.
- Best known results now:
  - Upper bounds: $\tau_C\lesssim L^2/\gamma+\log\gamma$ (Thm 1.1); a quarter of the mass reacts by time $C_1L^2/\gamma$ (Thm 7.3).
  - Lower bounds exist only without chemotaxis: $\tau_D\gtrsim L^2/\log(\epsilon M_0)$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P126: 17, titles scanned.
  - OpenAlex fulltext "chemotaxis and reactions in biology": 17.
  - arXiv `all:chemotaxis AND all:reaction AND all:"half-time"`: 0.
  - arXiv `all:"Fokker-Planck" AND all:"logarithmic potential" AND all:chemotaxis`: ?.
  - zbMATH "chemotaxis reactions biology Kiselev Nazarov": 1.
  - WebSearch "chemotaxis reaction enhancement half-time lower bound sharp Kiselev Nazarov Ryzhik Yao L^2/gamma": 5 links (KNRY and a talk; no lower bound).
- Attack assessment: precision=semi (the class of data and the meaning of "sharp" are not fixed); tractability in a 2-day intense effort=medium; key difficulty=$\rho_2$ (hence the drift) evolves, so one needs comparison with the strongest admissible radial drift; suggested angle=use the paper's radial mass-comparison principle (Prop. 4.2) against the point-mass drift $-(\gamma/2)\log r$, under which $|X|^2$ is a time-changed squared Bessel process of negative dimension with explicit hitting times; a large-deviation bound should give $\tau_C\gtrsim L^2/(\gamma+\log(\epsilon M_0))$.
- Our progress (verified, from `problems.yaml`): N178 — answered; see [sheet](problems/N178-sharpness-of-the-chemotactic-half-time-bound-c-l/problem.pdf), `targets/chemotaxis-bound/AUDIT.md`.

### P126-Q2: $\gamma$-free $L^1\to L^\infty$ bound for the Fokker–Planck flow with the flat-top logarithmic potential
- Statement:
  - (a) For the flat-top potential $H$ of KNRY (4.11), $H=-(\gamma/4)\log r$ for $r\ge1$, do solutions of $\rho_t-\Delta\rho+\nabla\cdot(\rho\nabla H)=0$ satisfy $\|\rho(t)\|_\infty\le C\|\rho_0\|_1$ for $t\ge1$ with $C$ independent of $\gamma$?
  - (b) Can the $\log\gamma$ delay in KNRY Theorem 6.2, and hence in $\tau_C$, be removed?
- Status: STILL OPEN
- Evidence: Nothing found beyond the paper. KNRY Theorem 3.1 gives $\|\rho(t)\|_\infty\le C\gamma\|\rho_0\|_1$, and the published JEMS version keeps Remark 6.3 unchanged: "We can not show this and settle here for the $\log\gamma$ correction".
- Most recent confirmation of openness: KNRY, JEMS 25 (2023), Remark 6.3 (quoted above). No later work found.
- Best known results now:
  - $\beta\le1$ in $\sup_{t\ge1}\|\rho(t)\|_\infty\le C\gamma^{\beta}\|\rho_0\|_1$.
  - A $\log\gamma$-free transport estimate without equilibration information (KNRY §7).
  - The cataloguer's heuristic and numerics suggest that (a) is false, with $\beta=\frac14$ for radial data and $\beta=\frac12$ (up to logs) for general data.
- Searches done (2026-12-06):
  - OpenAlex citing works of P126: 17.
  - OpenAlex fulltext "chemotaxis and reactions in biology": 17.
  - zbMATH: 1, as above.
  - WebSearch "Fokker-Planck logarithmic potential flat top L^1 to L^infinity bound independent of gamma chemotaxis Remark 6.3": 5 links (weak-confinement papers; irrelevant).
- Attack assessment: precision=precise for (a), semi for (b); tractability in a 2-day intense effort=medium–high for disproving (a); key difficulty=making the arrival-window argument rigorous; suggested angle=follow the cataloguer's 4-step sketch:
  1. By the inverse-gamma law of the hitting time of the negative-dimension squared Bessel process, at least $\frac14$ of a ring of mass started at $L\approx\sqrt{\gamma/2}$ crosses $r=1$ within a time window of length $O(\gamma^{-1/2})$.
  2. That mass is then pushed into $|r-1/\sqrt2|\lesssim\gamma^{-1/2}\sqrt{\log\gamma}$.
  3. It diffuses only about $\gamma^{-1/4}$ into the plateau by the end of the window.
  4. Hence $\|\rho\|_\infty\gtrsim\gamma^{1/4}$ at some $t\ge1$; then find the optimal exponent $\beta$.
- Our progress (verified, from `problems.yaml`): N179 — answered (disproved); see [sheet](problems/N179-free-l-1-l-bound-for-the-fokker-planck-flow-with/problem.pdf), `targets/chemotaxis-bound/AUDIT.md`.

### P127-Q1: Order of growth of $\operatorname{Var}N(f_n)$ (Bogomolny–Schmit: $n^{2\pm\epsilon}$)
- Statement: Prove $\operatorname{Var}N(f_n)=n^{2+o(1)}$ for Gaussian spherical harmonics. Intermediate goals: (a) $\operatorname{Var}\lesssim n^{4-\sigma}$ with $\sigma>2/15$; (b) $\operatorname{Var}\gtrsim n^{\sigma}$ with an explicit, larger $\sigma$.
- Status: STILL OPEN
- Evidence: For spherical harmonics the upper bound is still $n^{4-2/15}$: no improvement in the 14 citing works of P127 or the citing works of P040, and Priya's $\varepsilon^{15.625}$ local concentration does not help. The Euclidean analogue of (a) is proven for the random plane wave: $\operatorname{Var}\le cR^{7/2}$ (BMM, Ann. IHP 2025; quoted under P040-Q2). I found no extension of it to $\mathbb S^2$; the BMM sources mention spherical harmonics only in passing. For (b), only NS 2020's unquantified $\sigma$ exists at level 0; BMM 2022's $cR^3$ holds only at nonzero levels.
- Most recent confirmation of openness: McAuley, arXiv:2601.04002 (Jan 2026), on long-range fields: "precise asymptotics have not been established, but lower and upper bounds are known". Also the BMM 2025 and Sodin 2020 quotes under P040-Q2.
- Best known results now: $n^\sigma\lesssim\operatorname{Var}N(f_n)\lesssim n^{4-2/15}$ on $\mathbb S^2$; random plane wave in a box of side $R$, $\operatorname{Var}\lesssim R^{7/2}$.
- Searches done: P127 citing works (14, all checked); arXiv `all:"Nazarov-Sodin" AND all:"variance"` 0; zbMATH "number of nodal domains variance" 4; OpenAlex full-text "number of nodal domains of random spherical harmonics" 34; TeX sources of arXiv:2303.07823 and 2205.09085 checked for spherical-harmonics statements (none). Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (goal (a)); key difficulty=BMM's bound rests on the Euclidean covariance formula and stationarity, so on $\mathbb S^2$ one needs the manifold covariance formula (BMR 2020), uniform non-degeneracy, and the antipodal symmetry (work on $\mathbb{RP}^2$, as NS 2020 do);
  suggested angle=transplant BMM's bound $\operatorname{Var}\le cR^d\int_{\Lambda_{2R}}\widetilde K$ to $\mathbb S^2(n)$. Hilb's estimate $|P_n(\cos\theta)|\lesssim(n\theta)^{-1/2}$ gives $\int\widetilde K\asymp n^{3/2}$, hence $\operatorname{Var}N(f_n)\lesssim n^{7/2}$, which beats $n^{4-2/15}$.
- 2026-12-21: status unchanged (STILL OPEN). Conditional remark of this project (sheet N096; `targets/nodal-variance-lower/AUDIT.md`; hostile audit and blind reconstruction passed): with $D_n(s)=\mathbb E N(f_n+sP_n(\langle\cdot,e\rangle))-\mathbb E N(f_n)$ one has $\operatorname{Var}N(f_n)\ge n^2D_n(s)^2/(Cs^8e^{s^2}\log n)$; so $\operatorname{Var}N(f_n)\ge n^{2-4\varepsilon}$ if some $s^2\le\varepsilon\log n$ has $|D_n(s)|\ge n^{-\varepsilon}$. This condition is open; goal (b) is not reached. Tools: Chapman–Robbins inequality for orbits (Abbe–Pereira–Singer, ISIT 2018, arXiv:1801.04366, Theorem III.2) and vanishing of the chaoses of order 1 and 2 (Gass et al., arXiv:2512.17076, Corollaries 2.18–2.20).
- 2026-12-22: status unchanged (STILL OPEN); partial results of this project, hostile audit and blind reconstruction passed (sheet N096; `targets/nodal-variance-lower/AUDIT.md`). (1) Goal (b) holds for spherical harmonics with every $\sigma<1$: $\operatorname{Var}N(f_n)\ge cn/\log n$. (2) For fixed $\rho>2j$, $j$ the first zero of $J_0$, the number $N_\rho(f_n)$ of components of diameter at most $\rho/n$ has $cn^2\le\operatorname{Var}N_\rho(f_n)\le Cn^2\log n$. Best bounds now: $cn/\log n\le\operatorname{Var}N(f_n)\le C_\gamma n^{10/3+\gamma}$ (this project). Searches of December 21–22, 2026 (arXiv listings; works citing Nazarov–Sodin 2020 (14), Beliaev–McAuley–Muirhead 2022 (17) and 2025 (3), Priya (7), Nazarov–Sodin 2009 (the 45 most recent), through Semantic Scholar, since OpenAlex did not answer; web): no explicit exponent at level 0. New papers on related local quantities, none on component counts: Grotto, arXiv:2606.06489; Beliaev–Hegde, arXiv:2606.15630; Gass–Peccati–Stecconi, arXiv:2606.07842.
- 2026-12-22 (02:42 PT): status unchanged (STILL OPEN). Bounds of this project improved (sheet N096): $cn\le\operatorname{Var}N(f_n)\le Cn^3$ with absolute constants. Lower bound: `targets/nodal-variance-lower/AUDIT.md`, part E (hostile audit and an independent proof, both VALID); goal (b) holds for spherical harmonics with $\sigma=1$. Upper bound: `targets/nodal-variance-cubic/` (hostile audit and blind reconstruction, both VALID); goal (a) holds with $\sigma=1$. Searches of 22 December 2026 (arXiv, citing works through Semantic Scholar, web; `nodal-variance-lower/audit_hostile_E.md`, Section 6, and `nodal-variance-cubic/audit_hostile_A.md`, Section 4): in the literature no explicit exponent at level $0$ from below, and from above nothing better than $n^{4-2/15}$ on the sphere and $R^{7/2}$ in the plane.
- 2026-12-22 (02:59 PT): status unchanged (STILL OPEN). Upper bound of this project improved (sheet N096, Theorem 3): $\operatorname{Var}N(f_n)\le Cn^{5/2}$, so goal (a) holds with $\sigma=\frac32$; best bounds now $cn\le\operatorname{Var}N(f_n)\le Cn^{5/2}$. Reduction: the upper half $n^{2+o(1)}$ of the conjecture follows if a disc of radius $4L/n$ contains at most $L^{1/2+o(1)}$ components of diameter about $L/n$ (in the mean square; trivial bound $CL$). Two independent complete proofs, each audited by the author of the other one (`targets/nodal-variance-cubic/AUDIT.md`). Searches of 22 December 2026: `targets/nodal-variance-cubic/audit_hostile_A.md`, Section 4; nothing better than $n^{4-2/15}$ in the literature.
- 2026-12-22, 03:06 PT: status unchanged (STILL OPEN). Goal (b) for every regular ensemble (this project; sheet N096, Theorem 4; `targets/nodal-variance-lower/AUDIT.md`, part G; hostile audit and blind reconstruction, both VALID): $\operatorname{Var}N(f_L)\ge cL^2/(1+Q_L)$ with $Q_L=\int K_L(x_0,y)^2dy$, so the exponent is $2\gamma$ for $\gamma<1$ and $2$ for $\gamma>1$ (at $\gamma=1$ up to a factor $\log L$); with antipodal symmetry the same, in particular $cn$ for spherical harmonics. The conjectured order $n^{2+o(1)}$ stays open.
- 2026-12-22, 06:03 PT: status unchanged (STILL OPEN). Other dimensions and manifolds (this project; sheet N094, Theorem 6, and sheet N096; `targets/nodal-variance-general/AUDIT.md`, part N094; hostile audit and blind reconstruction, both VALID): for random spherical harmonics of degree $n$ on $\mathbb S^m$, $m\ge2$, $cn^{m-1}\le\operatorname{Var}N(f_n)\le Cn^{m+1}$; the same for monochromatic windows on every closed connected Riemannian manifold of dimension $m$. On $\mathbb S^2$ nothing changes: $cn\le\operatorname{Var}N(f_n)\le Cn^{5/2}$. The conjectured order $n^{2+o(1)}$ stays open.
- Our progress (verified, from `problems.yaml`): N096 — partial; see [sheet](problems/N096-order-of-growth-of-var-n-f-n-bogomolny-schmit-n/problem.pdf), `targets/nodal-variance-lower/AUDIT.md`.

### P128-Q1: Landis' conjecture (sharp exponential form) for real potentials in the plane
- Statement: For real measurable $V$ on $\mathbb R^2$ with $|V|\le1$ and real $u$ solving $\Delta u+Vu=0$, does $|u(x)|\le e^{-C|x|}$ (with $C$ a large absolute constant) force $u\equiv0$? Equivalently, can the $\sqrt{\log}$ loss in LMNN be removed?
- Status: SOLVED (preprint), negative answer, since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed disproved in an unrefereed preprint of 25 Nov 2026)
- Evidence: Kukavica & Xu, "The sharp logarithmic loss in vanishing order for real planar Schrödinger equations", arXiv:2611.33801 v1 (25 Nov 2026). Their acknowledgments state: "The authors have used AI tools to assist with the proofs and writing." Theorem (Decay at infinity), verified in the source: "There exist real u,V∈C^∞(R²) satisfying Δu=Vu on R², with u(0)=‖u‖_∞=1 and ‖V‖_∞≤1, such that for some c>0 and r_0>2, sup_{|x|=r}|u(x)|≤exp(−cr√(log r)), r≥r_0"; and "Thus the exponential form of the Landis conjecture fails in the plane even for real potentials." The paper also claims that the local LMNN bound $e^{-CR\log^{3/2}R}$ is sharp, and that the vanishing order for $|V|\le M$ is $\asymp\sqrt{M\log M}$, answering Kukavica's question in 2D. If correct, LMNN's Theorem 1.1 (Invent. Math. 241 (2025) 465–508, DOI 10.1007/s00222-025-01340-1: decay $e^{-C|x|\sqrt{\log|x|}}$ implies $u\equiv0$) is sharp up to constants, and the answer to Q1 is negative. Context: Le Balc'h–Souza (Anal. PDE 19 (2026) 1061–1106) extend the LMNN-type estimates to bounded real drifts; survey by Fernández-Bertolin–Stan–Roncal (2026). The preprint is 11 days old, with no citations or independent check.
- Most recent confirmation of openness: as of 25 Nov 2026, from Kukavica–Xu themselves: "Whether the factor √(log|x|) can be removed, that is, whether the conjecture holds in its original exponential form for real planar potentials, remained open."
- Best known results now: positive, $e^{-C|x|\sqrt{\log|x|}}$ decay forces $u\equiv0$ (LMNN 2025); claimed negative, nonzero solutions decaying like $e^{-c|x|\sqrt{\log|x|}}$ (Kukavica–Xu 2026).
- Searches done: arXiv `all:"Landis conjecture"` 30 (sorted by date, newest scanned); zbMATH "Landis conjecture" 41 and "Landis conjecture counterexample" 1; OpenAlex full-text "Landis conjecture" 78; P128 citing works (61); WebSearch "Landis conjecture plane real potential counterexample sqrt log decay sharp 2026" (5), "mathoverflow Landis conjecture …" (5), "Kalai OR Tao blog 2026 Landis conjecture counterexample Frank Ivanisvili" (5); TeX source of 2611.33801 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (as verification); key difficulty=checking a long AI-assisted one-pole construction (sign pattern near the pole, potential bound $\|V_k\|\asymp k^2/\log k$);
  suggested angle=verify Kukavica–Xu's planar construction theorem and its decay-at-infinity corollary.
- 2026-12-21: **SOLVED (preprint), negative answer.** Kukavica–Xu, "The sharp logarithmic loss in vanishing order for real planar Schrödinger equations", arXiv:2611.33801v1 (25 Nov 2026; unrefereed; automated assistance disclosed by the authors), Theorem 4: real $u,V\in C^\infty(\mathbb R^2)$, $\Delta u=Vu$, $|V|\le1$, $u\not\equiv0$, $|u(x)|\le e^{-c|x|\sqrt{\log|x|}}$ for large $|x|$. So the exponential form is false for every $C$; the weak form ($e^{-|x|^{1+\varepsilon}}$) is true by LMNN, Theorem 1.1. Complete proof checked line by line, independently, by two readers, no gap (`catalog/recheck/sweep2_C2.md`, block N097; `catalog/recheck/second_check_N097.md`). An unpublished example of Logunov and Nazarov (2024) with the same rate is reported in the survey arXiv:2412.00788v2. Nothing of the question remains open.

### P128-Q2: Landis' conjecture for real potentials in dimensions $n\ge3$
- Statement: For $n\ge3$, real $V$ with $|V|\le1$ and real $u$ solving $\Delta u+Vu=0$ on $\mathbb R^n$: does $|u|\le e^{-C|x|}$ (strong form) or $|u|\le e^{-|x|^{1+\varepsilon}}$ (weak form) imply $u\equiv0$?
- Status: SOLVED (preprint), negative answer, since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed disproved in an unrefereed preprint of 1 Aug 2026; already cited as settled by others)
- Evidence: Frank & Ivanisvili, "Counterexamples to the Landis conjecture in dimensions three and higher", arXiv:2608.00802 v1 (1 Aug 2026). zbMATH (903121810) lists it as a preprint; an aggregator quotes its AI disclosure: "The authors acknowledge the use of AI tools". Theorem 1, verified in the source: for $n\ge3$ there are a nonzero real $u\in C^\infty(\mathbb R^n)$ and a real $V\in C^\infty\cap L^\infty$ with $-\Delta u+Vu=0$ and $|u(x)|\le C_n\exp(-c_n|x|^{4/3})$. This disproves the strong form, and the weak form for $\varepsilon<1/3$. Meshkov's theorem (valid even for complex $V$) shows $4/3$ is optimal, so faster decay is impossible. The authors write: "our construction does not work in dimension n=2". Others already treat it as settled: Ueberschaer, arXiv:2608.07276 ("In dimension n≥3, the conjecture was recently shown to be false by Frank and Ivanisvili"); Kukavica–Xu 2026 ("For real potentials, Frank and Ivanisvili [FI] recently obtained the same rate of decay in all dimensions n≥3"). Related: Filonov–Krymskii, arXiv:2311.14491 (cylinder $\mathbb R\times\mathbb T^d$, real: fastest decay $e^{-c|t|}$ for $d=1,2$ and $e^{-c|t|^{4/3}}$ for $d\ge3$); Feng–Gan–Jiang–Lin, arXiv:2610.01615 (3D real potentials with vanishing order $k$ and $\|V_k\|_\infty\lesssim k^{3/2}$).
- Most recent confirmation of openness: before the claim, Frank–Ivanisvili (Aug 2026): "These real-valued versions of his questions have remained open so far."
- Best known results now: claimed, decay $e^{-c|x|^{4/3}}$ is attainable for real potentials in $n\ge3$, which is optimal by Meshkov.
- Searches done: as in P128-Q1; zbMATH "Landis conjecture counterexample" 1 (= Frank–Ivanisvili); TeX source of 2608.00802 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (as verification); key difficulty=verifying a 34-page construction;
  suggested angle=verify Theorem 1, in particular the patching of tangential frequency pairs, which is where $n\ge3$ enters.
- 2026-12-21: **SOLVED (preprint), negative answer.** Frank–Ivanisvili, "Counterexamples to the Landis conjecture in dimensions three and higher", arXiv:2608.00802v1 (1 Aug 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1: for every $n\ge3$ real $u,V\in C^\infty(\mathbb R^n)$, $V$ bounded, $u\not\equiv0$, $-\Delta u+Vu=0$, $|u(x)|\le C_ne^{-c_n|x|^{4/3}}$. So the strong form is false for every $C$ and the weak form for every $\varepsilon<1/3$; for $\varepsilon>1/3$ it is true (Meshkov). Complete proof checked line by line, independently, by two readers, no gap (`catalog/recheck/sweep2_C2.md`, block N098; `catalog/recheck/second_check_N098.md`). Conflict of interest recorded: the curator is a co-author of the preprint. Nothing of the question remains open, apart from the borderline constant at $\varepsilon=1/3$.

### P129-Q1: Lebesgue constants of Leja points in the complex plane
- Statement: Extend Andrievskii–Nazarov to compact K ⊂ ℂ: for Leja (and τ-Leja) sequences, prove subexponential growth of the Lebesgue constants on regular K. For uniformly perfect K, prove polynomial growth, for example Λ_n ≤ Cn[diam K · e^{nG(δ)}/δ]^C. This could come from a complex substitute for the Key Lemma.
- Status: PARTIALLY SOLVED. The subexponential part is solved; the polynomial part is open.
- Evidence:
  - V. Totik, "The Lebesgue constants for Leja points are subexponential", J. Approx. Theory 287 (2023) 105863, doi:10.1016/j.jat.2023.105863. Abstract: "It is shown that on a set of positive logarithmic capacity the Lebesgue constants associated with Leja points are subexponential. Actually, the same result is verified for the so-called τ-Leja points introduced by Andrievskii and Nazarov." That is, Λ_n^{1/n} → 1 for every nonpolar compact K ⊂ ℂ (as summarized by Pouchol 2026).
  - Polynomial bounds in ℂ exist only for the unit disk: Calvi–Phung 2011; Chkifa, arXiv:1503.01731; Ounaïes, arXiv:1607.02006 (a sharp bound confirming the Calvi–Phung conjecture).
  - C. Pouchol, arXiv:2607.01836 (July 2026):
    - On the real line, the Key-Lemma exponent improves from 9/8 to γ* ≈ 0.6304, giving Λ_n = O(n^{1+γ*}) ≈ O(n^{1.6304}) for finite unions of intervals (previously O(n^{13/4})).
    - For every nonpolar compact K ⊂ ℂ, limsup Λ_n √(W_n(K)/n) ≥ 1/√2, where W_n is the Chebyshev–Widom factor.
- Most recent confirmation of openness: Pouchol 2026, "Limitations and perspectives": "since our approach is grounded in the estimate … of [AN] which crucially requires $K \subset \R$, an extension to more general regular compact sets $K \subset \C$ requires significantly new ideas."
- Best known results now:
  - ℂ: subexponential for every nonpolar K (Totik 2023); polynomial bounds only for the disk.
  - ℝ: polynomial for uniformly perfect K (Andrievskii–Nazarov), and O(n^{1.6304}) for finite unions of intervals (Pouchol).
  - Lower bound: Λ_n ≳ √(n/W_n(K)) infinitely often.
- Searches done:
  - OpenAlex: DOI 10.1016/j.jat.2022.105699 gives W3212549763; citing works: 10, all scanned.
  - arXiv `all:Leja AND all:Lebesgue`: 11.
  - zbMATH: `ti:Leja py:2022-2026` (12); `ti:"Lebesgue constants for Leja points"` (2; the 2023 review is unavailable for licensing reasons).
  - WebSearch `Totik "The Lebesgue constants for Leja points are subexponential" Journal of Approximation Theory 2023 abstract compact set` (5).
  - MathOverflow via WebSearch: nothing. MO 406249 is the related Sudler-product question, already solved by Hauke, arXiv:2111.12974.
- Attack assessment: precision=semi (which class of sets is left open); tractability in a 2-day intense effort=medium for a special class; key difficulty=the Andrievskii–Nazarov Key Lemma, I_τ(x₀,…,x_q) ≤ C_τ(D/Δ)^{C_τ}, fails for arbitrary complex points; suggested angle=prove the Key Lemma for points on a chord-arc or C^{1+α} Jordan arc, where the geometry is locally real, to get polynomial bounds for Leja points on smooth arcs and curves (for example a circular arc or an ellipse).
- Update 2026-12-22 (literature status unchanged; second sweep, hostile audit and blind check): added I. E. Pritsker, Ark. Mat. 49 (2011), 149–173, arXiv:1307.6076, Corollary 2.3 (for Hölder continuous Green functions the Leja polynomials satisfy ‖w_n‖_K ≤ cap(K)^n exp(C√n log n)); L. Białas-Cież, J.-P. Calvi, Ann. Mat. Pura Appl. 191 (2012), 53–75 (pseudo Leja sequences; τ-Leja sequences are those of constant growth); Ounaïes is published (J. Approx. Theory 213 (2017), 70–77). Results of this project (`targets/leja-complex-2/AUDIT.md`): Λ_n ≤ n^{C_τ} for every τ-Leja sequence, 0 < τ ≤ 1, of every compact K between a circle and its closed disc; Λ_n ≤ exp(C√n log n) and ‖w_m‖_K ≤ cap(K)^m exp(C log² m) for every uniformly perfect K ⊂ ℂ. Earlier (`targets/leja-complex/AUDIT.md`): the bound of the source, with twice the exponent, on regular compact subsets of circles, hence polynomial growth on the uniformly perfect ones; a Key Lemma for mutually separated points fails on the disc. Still open: polynomial growth for general uniformly perfect K ⊂ ℂ.
- Update 2026-12-22 (literature status unchanged; `targets/leja-complex-3/AUDIT.md`, hostile audit and blind check): for every compact K ⊂ ℂ with a Hölder continuous Green function, in particular every uniformly perfect K, and every τ-Leja sequence, all but εN² of the pairs k < n ≤ N satisfy ‖L_{k,n}‖_K ≤ N^{C/ε}, and the geometric mean of ‖L_{k,n}‖_K over k < n equals ‖w_n‖_K/cap(K)^n up to a factor n^{±C}, so it is at most exp(C log² n) for every n. This gives no new bound for Λ_n. Polynomial growth of Λ_n for these K is equivalent to |w_n'(x_k)| ≥ n^{−C}‖w_n‖_K for all k < n, and it would imply ‖w_n‖_K ≤ cap(K)^n n^C; all three stay open for general uniformly perfect K, and so does Λ_n ≤ exp(C log^C n).
- 2026-12-22 (project result, `targets/leja-smooth-curves/AUDIT.md`): status word unchanged, PARTIALLY SOLVED. Polynomial growth of Λ_n for every Leja sequence of every compact K ⊂ ℂ whose outer boundary is a finite union of disjoint C^∞ Jordan curves and arcs (τ-Leja sequences: with x_j on this boundary for j ≥ 1); hostile audit VALID, blind reconstruction VALID (level 1, and a second one of level 2). Open: general uniformly perfect K, already outer boundaries with corners or cusps.
- 2026-12-22 (project result, `targets/leja-complex-3/AUDIT.md`, Part A2): status word unchanged, PARTIALLY SOLVED. On convex arcs of turning at most π/4 (graphs of convex functions, up to a rigid motion; any number of corners) the Key Lemma of the source holds with other constants, I_τ ≤ 4τ^{−2}(D/Δ)^{8+15 log(1/τ)}, and Λ_n grows at most polynomially for every τ-Leja sequence, 0 < τ ≤ 1, of every uniformly perfect compact subset, for example of [e^{iβ},0] ∪ [0,1] with 3π/4 ≤ β ≤ π. Hostile audit VALID and blind reconstruction VALID (level 1) for turning at most arctan(1/6); the range up to π/4 is proved in the blind reconstruction and was read by the auditor. Related numerics for other nodes on an arc of two segments: C. K. Chui, L. Zhong, J. Geom. Anal. 31 (2021), 9276–9294, arXiv:2209.04550. Open: general uniformly perfect K, already the boundary of a square, bent segments with a larger angle, and cusps.
- 2026-12-22 (project result, `targets/leja-complex-5/AUDIT.md`): status word unchanged, PARTIALLY SOLVED. If the outer boundary Γ of K is uniformly perfect and the equilibrium measure is doubling on Γ, in particular if Γ is a Jordan polygon (boundary of a square, closed square), then for every τ-Leja sequence with all points on Γ: Λ_n ≤ exp(C log^C n) and |w_n'(x_k)| ≥ ‖w_n‖_K exp(−C log^C n) for n ≥ 3, and the nodes follow the equilibrium measure in all windows of indices and at all scales ≥ n^{−κ}, up to C log^C n nodes. Before: exp(C√n log n). Hostile audit and blind reconstruction (level 1) VALID for n ≥ 3. References added: V. Andrievskii, J. Approx. Theory 217 (2017), 57–63, arXiv:1612.00519, and L. Białas-Cież, M. Kosek, M. Stawiska, J. Math. Anal. Appl. 464 (2018), 507–530, arXiv:1709.06630, Theorem 3.9 (subexponential growth, outer boundary a finite union of quasiconformal arcs). Open: polynomial growth for general uniformly perfect K, already for the boundary of a square; exp(C log^C n) when the equilibrium measure is not doubling.
- Our progress (verified, from `problems.yaml`): N162 — partial; see [sheet](problems/N162-lebesgue-constants-of-leja-points-in-the-complex/problem.pdf), `targets/leja-complex-5/AUDIT.md`.

### P130-Q1 / P137-Q8: the fifth Busemann–Petty problem
- Statement: For n ≥ 3, if an origin-symmetric convex body K ⊂ R^n satisfies h_K(θ)·vol_{n−1}(K ∩ θ^⊥) = C for all θ ∈ S^{n−1}, must K be an ellipsoid?
- Status: STILL OPEN
- Evidence:
  - The answer is yes in a Banach–Mazur neighborhood of the ball: Alfonseca–Nazarov–Ryabogin–Yaskin (ANRY), Adv. Math. 390 (2021) 107920, DOI 10.1016/j.aim.2021.107920, arXiv:2101.08384 (P130).
  - For n = 2 the answer is no (Radon curves).
  - No global result was found.
- Most recent confirmation of openness: MSY, Invent. Math. 241 (2025), §9: "Problem 5 of Busemann and Petty … asks whether the only (origin-symmetric) convex bodies satisfying (IK)^* = cK for some c>0 are centered ellipsoids; this is known to be false in dimension n=2 but remains open for n≥3. We do not see how to extend our results in this direction."
- Best known results now: ellipsoids are the only solutions in a Banach–Mazur neighborhood of the ball (ANRY).
- Searches done (2026-12-06):
  - arXiv API: abs:"Busemann-Petty problems" (40); abs:"Busemann-Petty" AND abs:fifth (1: ANRY).
  - OpenAlex: cites:W3124333419 (ANRY, 9 hits, none global); full-text "fifth Busemann-Petty problem", 2024+ (0).
  - zbMATH "Busemann-Petty fifth" (1).
  - WebSearch "fifth Busemann-Petty problem solved" (5 links, nothing newer).
  - MathOverflow "Busemann-Petty fifth problem" (0), "Busemann-Petty" (10, none relevant); MSE (0/6).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=h_K and ρ_K are coupled nonlinearly, and the planar counterexamples show that any proof must use n ≥ 3;
  suggested angle=MSY-type continuous Steiner symmetrization applied to (IK)* = cK; MSY say they do not see how.
- 2026-12-22 (N112): still open. Added to the evidence: IK ⊂ ΠK for every origin-symmetric convex body, with equality only for ellipsoids if n ≥ 3 (H. Martini, Arch. Math. 52 (1989), 402–406, DOI 10.1007/BF01194418), so a solution K, with constant C, is an ellipsoid if and only if ΠK = C·K°. In ℝ³ the problem is equivalent to C ≤ ¾·vol(K) for all solutions (F. D. Fei, DOI 10.5281/zenodo.25217521, unrefereed; proof checked). The inequality min_u h_K(u)·vol_2(K ∩ u^⊥) ≤ ¾·vol(K), which would settle ℝ³, is false for general origin-symmetric convex bodies: an explicit polytope answers for d = 3 a question of Mustafaev (J. Inequal. Pure Appl. Math. 7 (2006), Art. 19, Problem 5.2 a)) and of Martini–Mustafaev (J. Inequal. Appl. 2010, 697954, Problem 5), against Theorem 4 of their paper in Colloq. Math. 123 (2011). See the sheet N112 and `targets/busemann-petty-5-reductions/AUDIT.md`.
- 2026-12-22, second entry (N112): still open. The inequality |IK||(IK)°| ≥ |K||K°|, which would settle Problems 5 and 8 if it held for all bodies, is now proved near ellipsoids (sheet N112, item (xi); `targets/volume-product-intersection-body/AUDIT.md`). Partial results of others added to the sheet: public notes of 16–18 December 2026 (repository `Destopirow/open-math-notes`; unrefereed; proofs read, `catalog/recheck/sweep3_E.md`) on the smoothness of C^{1,1} solutions, on ℓ_p-sums and on section functions that are finite sums of spherical harmonics; an L² stability estimate near the ball (F. D. S. de Melo, DOI 10.5281/zenodo.24842078, unrefereed).
- 2026-12-22, third entry (N112): the literature status is unchanged (open). Result of this project: the answer is yes in all sufficiently high dimensions. There is an absolute constant n₀ (not computed) such that for n ≥ n₀ every origin-symmetric convex body with h_K(u)·vol(K ∩ u^⊥) constant is an ellipsoid; no smoothness, no closeness to an ellipsoid. So the question is left for 3 ≤ n < n₀. For n ≥ n₀ also |IK||(IK)°| ≥ (1 − C(log n)²/n)κ_n² for every origin-symmetric convex body. Sheet N112, first subsection of "Our progress"; `targets/volume-product-global/AUDIT.md`.
- 2026-12-22, fourth entry (N112): the literature status is unchanged (open). Result of this project for n ≥ n₀ and all origin-symmetric convex bodies K ⊂ ℝⁿ: D((IK)°) ≤ (C(log n)⁵/n)·δ(K,(IK)°), D the deficit in the Blaschke–Santaló inequality, δ the deficit in Minkowski's inequality for mixed volumes; equality only for ellipsoids. It contains the positive answers to Problems 5 and 8 for n ≥ n₀ and a stability statement for Problem 5 (`targets/volume-product-global/AUDIT.md`, part A3; hostile audit and blind reconstruction VALID). Open: 3 ≤ n < n₀.
- 2026-12-22, fifth entry (N112): the literature status is unchanged (open). Results of this project for all solutions K in ℝ³, with the constant C (sheet N112, item (xii); `targets/busemann-petty-5-r3/AUDIT.md`; hostile audit and blind reconstruction VALID): K is an ellipsoid if its boundary is C² and its Gauss curvature at x is at least (2/3)(π/C)²⟨x,ν(x)⟩⁴, that is 2/3 of the value for ellipsoids; ¾·vol(K) ≤ C < ((1+√5)/4)·vol(K); if K is not an ellipsoid, its group of linear symmetries is finite, of order at most an absolute constant. The problem in ℝ³ is still open: it is equivalent to C ≤ ¾·vol(K) for all solutions.
- 2026-12-22, sixth entry (N112): the literature status is unchanged (open). Result of this project for every n ≥ 3: an explicit neighbourhood of the ellipsoids contains no other solutions. If B ⊂ TK ⊂ (1+1/(90n²))B for a solution K, a linear map T and the unit ball B, then K is an ellipsoid; for n ≥ 7 the factor 1+3/(5n²) is enough (sheet N112, item (xiii); `targets/volume-product-global/AUDIT.md`, parts A4 and A5; hostile audit and blind reconstruction VALID). The local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin gives no size.
- 2026-12-22, seventh entry (N112): the literature status is unchanged (open). Result of this project for every n ≥ 3 (sheet N112, item (xiv); `targets/busemann-petty-5-r3/AUDIT.md`, part 2; hostile audit and blind reconstruction VALID): for origin-symmetric convex bodies K close to an ellipsoid (how close is not computed) the mean of log(h_K(u)·vol(K ∩ u^⊥)) for the cone measure of K° is at least its mean for the cone measure of K, with equality only for ellipsoids. If this holds, with the same case of equality, for all origin-symmetric convex bodies in ℝⁿ, Problems 5 and 8 have a positive answer in ℝⁿ; for bodies far from ellipsoids it is open. No new case of Problem 5 is settled.
- 2026-12-22, eighth entry (N112): still open in the literature. Solved by this project for n = 6 (computer-assisted): every origin-symmetric convex body K ⊂ ℝ⁶ with h_K(u)·vol_5(K ∩ u^⊥) constant is an ellipsoid, without smoothness and without closeness to an ellipsoid (sheet N112, first subsection of "Our progress"; `targets/busemann-petty-5-linear/AUDIT.md`; hostile audit and blind reconstruction VALID). With the result for n ≥ n₀, Problem 5 is open for 3 ≤ n < n₀, n ≠ 6.
- 2026-12-22, ninth entry (N112): still open in the literature. Solved by this project also for n = 5, 7, 8, 9, 10, 11, 12 (computer-assisted; `targets/busemann-petty-5-linear/AUDIT.md`; hostile audit and blind reconstruction VALID). So Problem 5 is answered for 5 ≤ n ≤ 12 and n ≥ n₀, and it is open for n = 3, 4 and 13 ≤ n < n₀.
- Our progress (verified, from `problems.yaml`): N112 — partial; see [sheet](problems/N112-the-fifth-busemann-petty-problem/problem.pdf), `targets/volume-product-global/AUDIT.md`.

### P130-Q2: the eighth Busemann–Petty problem
- Statement: For n ≥ 3, if an origin-symmetric convex body K ⊂ R^n has curvature function f_K(θ) = C·vol_{n−1}(K ∩ θ^⊥)^{n+1} on S^{n−1}, must K be an ellipsoid?
- Status: STILL OPEN
- Evidence:
  - Yes near the ball (ANRY 2021, Banach–Mazur neighborhood). For n = 2 the answer is yes: ANRY (P130) write "the only convex bodies satisfying (as11) in dimension 2 are the ellipses [P, Theorem 5.6]", with [P] = C. M. Petty, "On the geometry of the Minkowski plane", Riv. Mat. Univ. Parma 6 (1955), 269–292. Zawalski (arXiv:2507.11850, §1) writes that the planar affirmative answer claimed by Busemann–Petty "has never been published" to his knowledge and points to Balestro–Martini–Shonoda, Expo. Math. 37 (2019), 347–381, Theorem 6.2, for an independent proof.
  - Zawalski (arXiv:2507.11850) observes that for symmetric planar K at density 1/2, the question "is K an ellipse if its body of buoyancy B_δ(K) is homothetic to K?" is equivalent to Problem 8. The buoyancy question near the disc was studied by V. Shaw (BIRS 26w5574 talk and UBC thesis, 2026). All of this is planar only.
  - Nothing global for n ≥ 3.
- Most recent confirmation of openness:
  - C. Reuter, "Local fixed point results for centroid body operators", Trans. Amer. Math. Soc. (2024), DOI 10.1090/tran/9291, arXiv:2312.10574: "In the class of convex bodies, proving properties for operators globally is challenging. The local study of such operators on convex bodies appears to be a more approachable initial step. … In [ANRY], a local affirmative answer was obtained for the Busemann-Petty problems 5 and 8".
  - None of the 6 OpenAlex full-text hits for 2023–2026 claims global progress: Yaskin (JFA 2024), Reuter (TAMS 2024), MSY (Invent. Math. 2025), arXiv:2605.25666, arXiv:2601.20117, and one paper on minimax inequalities in Aequationes Math. (2024).
- Best known results now: ellipsoids are the only solutions near the ball (ANRY); n = 2 is solved (Petty 1955, Theorem 5.6, as cited by ANRY; independent proof by Balestro–Martini–Shonoda 2019, Theorem 6.2).
- Searches done (2026-12-06):
  - arXiv API: abs:"Busemann-Petty" AND abs:eighth (1: ANRY); abs:"Busemann and Petty" AND abs:ellipsoid (0); abs:"curvature function" AND abs:ellipsoid AND abs:sections (2, irrelevant).
  - OpenAlex: full-text "eighth Busemann-Petty", 2023+ (6, listed above); cites of ANRY (9).
  - Grepped the sources of 2312.10574, 2605.25666 and 2601.20117 for "eighth".
  - MathOverflow/MSE "Busemann-Petty" (10/6, none relevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the problem is a fully nonlinear equation mixing curvature and sections, and local methods do not globalize;
  suggested angle=none beyond the local theory.
- 2026-12-22 (N113): still open in the literature. Solved by this project for n = 3: every origin-symmetric convex body in ℝ³ whose surface area measure has the density C·vol_2(K ∩ θ^⊥)^4 is an ellipsoid, without smoothness and without closeness to an ellipsoid (sheet N113; hostile audit and blind reconstruction VALID; `targets/volume-product-intersection-body/AUDIT.md`). Open: n ≥ 4, for bodies without the symmetry O(p) × O(q). A priority search of the same day (arXiv, zbMATH, Semantic Scholar, OpenCitations, DataCite, Crossref, HAL, MathOverflow, web) found no other result on Problem 8 for general bodies than the local theorem of ANRY 2021. Not accessible and to be read before a publication: Alfonseca–Ryabogin–Stancu–Yaskin, Acta Math. Sci. Ser. B 45 (2025), 280–290, DOI 10.1007/s10473-025-0122-x (conditions near the boundary, by its abstract and a later manuscript).
- 2026-12-22 (N113, second entry): still open in the literature. Solved by this project also for n = 4: every origin-symmetric convex body in ℝ⁴ whose surface area measure has the density C·vol_3(K ∩ θ^⊥)^5 is an ellipsoid (computer-assisted; `targets/busemann-petty-8-small-n/AUDIT.md`). So Problem 8 is answered in dimensions 3 and 4; open for n ≥ 5, for bodies without symmetries.
- 2026-12-22 (N113, third entry): still open in the literature. Solved by this project also in all sufficiently high dimensions: there is an absolute constant n₀ (not computed) such that for n ≥ n₀ every origin-symmetric convex body in ℝⁿ whose surface area measure has the density C·vol_{n−1}(K ∩ θ^⊥)^{n+1} is an ellipsoid, without smoothness and without closeness to an ellipsoid (hostile audit and blind reconstruction VALID; uses Klartag 2023 and Carbery–Wright 2001; `targets/volume-product-global/AUDIT.md`, Section 9). So Problem 8 is answered for n = 3, 4 and n ≥ n₀; open for 5 ≤ n < n₀, for bodies without symmetries.
- 2026-12-22 (N113, fourth entry): the literature status is unchanged (open). Second derivation of the result for n ≥ n₀, from an inequality for all origin-symmetric convex bodies: the deficit of (IK)° in the Blaschke–Santaló inequality is at most C(log n)⁵/n times the deficit of K and (IK)° in Minkowski's inequality for mixed volumes (sheet N112, second theorem; `targets/volume-product-global/AUDIT.md`, part A3). Open: 5 ≤ n < n₀.
- 2026-12-22 (N113, fifth entry): still open in the literature. Solved by this project also for n = 5: every origin-symmetric convex body in ℝ⁵ whose surface area measure has the density C·vol_4(K ∩ θ^⊥)^6 is an ellipsoid (computer-assisted; hostile audit and blind reconstruction VALID; `targets/busemann-petty-8-small-n/AUDIT.md`, Section 8). So Problem 8 is answered for n = 3, 4, 5 and n ≥ n₀; open for 6 ≤ n < n₀, for bodies without symmetries.
- 2026-12-22 (N113, sixth entry): the literature status is unchanged (open). Result of this project for every n ≥ 3: an explicit neighbourhood of the ellipsoids contains no other solutions. If B ⊂ TK ⊂ (1+ε_n)B for a solution K, a linear map T and the unit ball B, with ε_3 = 0.009 and ε_n = min{1/(4n(n+6)), 10/n³} for n ≥ 4, then K is an ellipsoid (sheet N113, item (iii); `targets/volume-product-global/AUDIT.md`, parts A4 and A5; hostile audit and blind reconstruction VALID). The local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin gives no size.
- 2026-12-22 (N113, seventh entry): still open in the literature. Solved by this project also for n = 6: every origin-symmetric convex body in ℝ⁶ whose surface area measure has the density C·vol_5(K ∩ θ^⊥)^7 is an ellipsoid (computer-assisted; hostile audit and blind reconstruction VALID, two different proofs; `targets/busemann-petty-8-small-n/AUDIT.md`, Section 9). So Problem 8 is answered for n = 3, 4, 5, 6 and n ≥ n₀; open for 7 ≤ n < n₀, for bodies without symmetries.
- Our progress (verified, from `problems.yaml`): N113 — partial; see [sheet](problems/N113-the-eighth-busemann-petty-problem/problem.pdf), `targets/busemann-petty-8-small-n/AUDIT.md`.

### P131-Q1: Uniqueness of global solutions (one force, one solution) in weak disorder
- Statement: For ∂_tΦ + ½|∇Φ|² = ½ΔΦ − ξ^ω(x,t) (Z = e^{−Φ} solving the stochastic heat equation) with stationary forcing in weak disorder: is there, for each slope b, almost surely a unique (up to constants) global solution with ⟨∇Φ⟩ = b, attracting all solutions started from b·x + Ψ(x) with Ψ of sublinear growth?
- Status: PARTIALLY SOLVED (semi-discrete model, slope b = 0, small β).
- Evidence:
  - T. Hurth, K. Khanin, B. Navarro Lameda, "On global solutions to the semidiscrete stochastic heat equation", arXiv:2605.23222 (22 May 2026, unrefereed). Setting: ∂_t u = Δu + βuẆ on ℤ^d, d ≥ 3, small β, independent Wiener processes.
    - Ratios u(y,t)/u(0,t) converge in probability for all initial data of subexponential growth.
    - Time-stationary global solutions with subexponential growth are unique up to rescaling.
  - Earlier results: Kifer (1997) extended Sinai's diffusive-scale factorization to the continuous setting; in d = 1, uniqueness is known by different methods (Bakhtin–Cator–Khanin, Bakhtin–Li).
- Most recent confirmation of openness: HKNL (May 2026): "At present there are only few mathematical results supporting this conjecture." Also: "We certainly believe that our results and methods can be extended to the continuous-space setting, and plan to address this problem in the future. … we also consider only the case b = 0. Extension to all b ∈ ℝ^d is relatively straightforward and also will be done in the future."
- Best known results now: semi-discrete, b = 0, small β, Gaussian noise white in time. Open: continuous space (random Hamilton–Jacobi), b ≠ 0, the whole weak-disorder phase, non-Gaussian forcing.
- Searches done (2026-12-06):
  - OpenAlex DOI 10.1007/s10955-023-03172-w: W3186795253 (3 citations: arXiv:2605.09377, 2605.23222, 2611.02998).
  - OpenAlex search "global solutions stochastic heat equation weak disorder uniqueness … Khanin": 17.
  - Texts of 2605.23222 and 2605.09377 read.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=continuous-space factorization (P131-Q2) is the missing ingredient;
  suggested angle=the b ≠ 0 case in the semi-discrete model via a Girsanov tilt of the walk (the authors call it relatively straightforward).
- 2026-12-21: **partial result of this project** (sheet N214; hostile audit and blind reconstruction VALID, `targets/polymer-uniqueness-weak-disorder/AUDIT.md`): the conjecture in full for small coupling when the forcing is Gaussian, white in time and mollified in space by a bounded kernel of compact support, d ≥ 3: almost surely, for all b at once and for every fixed realization, one global solution up to constants, anticipating solutions included; almost sure attraction for data given at time −T, T → ∞; as t → ∞ in probability, and almost surely for |Ψ(x)| ≤ A(1+|x|)^σ, σ < 1, β small depending on σ. Earlier result of this project (`targets/global-solutions-she/AUDIT.md`): the whole L² region, each fixed b, in probability. Literature status unchanged: PARTIALLY SOLVED. Added from the second literature sweep: B. Navarro Lameda, Ph.D. thesis, University of Toronto, June 2020, https://hdl.handle.net/1807/101338, Theorems 1.6–1.9 (the results of arXiv:2605.23222 and 2605.09377 in an earlier version). Open: forcing correlated in time or not Gaussian; larger coupling for a fixed realization; ℤ^d with b ≠ 0.
- 2026-12-22 (01:49 PT): **solved by this project for Gaussian forcing that is white in time** (sheet N214; hostile audits and two blind reconstructions VALID, `targets/polymer-uniqueness-weak-disorder/AUDIT.md`). (a) The equation on ℝ^d, d ≥ 3, forcing mollified in space by a bounded kernel φ ≥ 0 of compact support, every β below the critical value β_c of weak disorder; (b) the parabolic Anderson model on ℤ^d with independent Brownian motions in the whole L² region. Almost surely, for all b at once and for every fixed realization, there is exactly one global solution up to constants, anticipating solutions included; every positive global solution of the stochastic heat equation is a unique mixture of these; almost sure attraction for data given at time −T, T → ∞; as t → ∞ in probability, and almost surely for |Ψ(x)| ≤ A(1+|x|)^σ, σ < 1, with one β for all σ. The same for Poissonian kicks in the L² region. This supersedes the line of 2026-12-21 above. Literature status unchanged: PARTIALLY SOLVED; no further literature on global solutions was found up to 2026-12-22. Open: forcing that is correlated in time (the general form, Bakhtin–Khanin 2018, Conjecture 1), β = β_c, the parabolic Anderson model outside the L² region, other forcing that is not Gaussian.
- 2026-12-22 (03:10 PT): credits on sheet N214; status unchanged. Z. He, both unrefereed and not checked: "Critical power tails of the continuum directed polymer in weak disorder" (10 December 2026, DOI 10.5281/zenodo.25031968, record removed; text WRS-P005435): P(Z_∞ > u) of order u^{−p*} for all β < β_c in continuous space; "A common-noise Martin representation …" (20 December 2026, WRS-P011387): conditional answer to Chen's Conjecture 1.16.
- Our progress (verified, from `problems.yaml`): N214 — answered; see [sheet](problems/N214-uniqueness-of-global-solutions-one-force-one-sol/problem.pdf), `targets/polymer-uniqueness-weak-disorder/AUDIT.md`.

### P131-Q2: Factorization formula in the fully continuous setting
- Statement: For Brownian polymers in a space-time random field on ℝ^d × ℝ (d ≥ 3, weak disorder, fast-decaying correlations), is Z_{x,s}^{y,t} = p_{t−s}(y−x)(Z_{x,s}^∞ Z_{−∞}^{y,t} + δ) with δ → 0 (in L¹, at a polynomial rate) uniformly for ‖x − y‖ < (t−s)^σ, for every σ < 1?
- Status: PARTIALLY SOLVED (corrected 2026-12-08). The semi-discrete analogue is proved (HKNL 2026); for the continuous model with white-in-time mollified Gaussian noise (d ≥ 3, whole L² region), Cosco–Nakajima–Nakashima (Stochastic Process. Appl. 2022, arXiv:2005.12689, Thm B.1, Rem. B.2) give the factorization with a rate for |x−y| ≤ (t−s)^σ, σ < 3/4 (found by the project's hostile audit of `targets/continuous-factorization/`); an earlier version of this block said "continuous only at diffusive scale". A December 2026 preprint (Shmalo) treats the Poisson environment without rates.
- Evidence:
  - Hurth–Khanin–Navarro Lameda, "A factorization formula for the partition function in the semi-discrete parabolic Anderson model", arXiv:2605.09377 (10 May 2026). Continuous-time walk on ℤ^d, d ≥ 3, Wiener potentials, high temperature: the factorization is "valid up to any sub-ballistic scale".
  - Fully continuous: only the diffusive scale (Kifer 1997).
  - S. Junk, H. Lacoin, arXiv:2611.02998 (Nov 2026): a discrete local limit theorem in the full weak-disorder phase, at diffusive scale.
- Most recent confirmation of openness: HKNL, arXiv:2605.23222 (May 2026): "We certainly believe that our results and methods can be extended to the continuous-space setting, and plan to address this problem in the future."
- Best known results now: discrete space-time (the paper) and semi-discrete (HKNL 2026) up to sub-ballistic scales; continuous only at diffusive scale.
- Searches done (2026-12-06): as for P131-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=Brownian paths interact with a continuum of environment, so the discrete chaos/LLT estimates must be replaced by heat-kernel estimates for mollified noise;
  suggested angle=adapt HKNL's passage from discrete to continuous time to continuous space: discretize space at unit scale and control the error with mollifier and heat-kernel estimates.
- 2026-12-21 (23:38 PT): PARTIALLY SOLVED (the status line above is that of 2026-12-06). Added to the known results: V. Vargas, Ann. Inst. H. Poincaré Probab. Statist. 42 (2006), 521–534, Theorem 2.9 (Brownian polymers in a Poisson environment, diffusive scale, no rate, L² region), which with shear invariance gives |y−x| = o(t−s) without a rate; Cosco–Nakajima–Nakashima 2022, Theorem B.1 (Gaussian noise white in time, σ < 3/4, with a rate). This project: rates for every σ < 1 in the whole L² region for the Gaussian noise and now also for the Poisson environment (sheet N215). Open: fields correlated in time, other non-Gaussian fields, weak disorder outside the L² region.
- 2026-12-22 (01:49 PT): literature status unchanged: PARTIALLY SOLVED. New result of this project (sheet N215; `targets/polymer-uniqueness-weak-disorder/AUDIT.md`): for the Gaussian noise that is white in time and every β below the critical value β_c the factorization holds in L¹ with a polynomial rate at all endpoints, if the two infinite limits are replaced by partition functions with the velocity (y−x)/(t−s) on time windows of length √(t−s); with the two infinite limits, δ → 0 in probability for |x−y| ≤ (t−s)^σ, σ < 1. So in this form the last open item of the line above is answered for this noise, except at β = β_c. (In L¹ with the two infinite limits nothing is claimed outside the L² region.) Open: fields correlated in time, other non-Gaussian fields, β = β_c. For the Poisson environment outside the L² region an unrefereed preprint (Shmalo, December 2026) claims a version without a rate, with finite time windows, and that the L¹ form with the two infinite limits fails at some points of weak disorder.
- 2026-12-22 (03:32 PT): literature status unchanged: PARTIALLY SOLVED. New results of this project (sheet N215; `targets/factorization-coloured-noise/AUDIT.md`; both checks passed): for small β and every σ < 1 the factorization holds in L¹ with a polynomial rate for stationary fields that are correlated in time, in three classes: finite range in time (any law with an exponential moment), Gaussian with exponential decay in time, functionals of a space-time noise with exponential decay in time; the decay in space has to be faster than |x|^{−2}. The mean ⟨Z^{y,t}_{x,s}⟩ has to replace p_{t−s}(y−x), and the range is |y−x−m(t−s)| ≤ (t−s)^σ, m = 0 under x → −x or t → −t. So "Open: fields correlated in time" and "other non-Gaussian fields" in the lines above are answered for small β in these classes, and this project counts the question as printed as solved. Also new: for the Gaussian noise that is white in time and β strictly between the L² threshold and β_c the L¹ form with the two infinite limits is false (`targets/polymer-uniqueness-weak-disorder/remark_L1_failure.md`, second reading VALID); the same holds for the lattice model of the source. Related remark in the literature, without proof: Hurth–Khanin–Navarro Lameda, arXiv:2605.23222, remark 3 after Theorem 3 (whiteness in time is a technical condition). Open: for fields correlated in time all β in the L² region, abstract mixing conditions in time, decay in time like a power; β = β_{L²} and β = β_c for the Gaussian noise.
- Our progress (verified, from `problems.yaml`): N215 — answered; see [sheet](problems/N215-factorization-formula-in-the-fully-continuous-se/problem.pdf), `targets/factorization-coloured-noise/AUDIT.md`.

### P131-Q3: Tails of Φ = −ln Z^∞ and growth of the moments of Z^∞
- Statement: In weak disorder (d ≥ 3, small β, compactly supported i.i.d. ξ), with Z = Z_{0,0}^∞ and Φ = −ln Z: does the density of Φ decay like exp(−c u^{1+d/2}) at −u and like exp(−c u^{1+d}) at +u, with ln⟨Z^l⟩ ≍ l^{1+2/d} as l → ∞?
- Status: PARTIALLY SOLVED. The left-tail/moment part is false; the right tail is open.
- Evidence: S. Junk, H. Lacoin, "The tail distribution of the partition function for directed polymer in the weak disorder phase", Comm. Math. Phys. 406 (2025), Paper No. 48, DOI 10.1007/s00220-025-05246-0, arXiv:2405.04335.
  - Theorem 2.1: throughout weak disorder, for environments with exponential moments (bounded ones included), P(W_∞ > u) ≍ u^{−p*(β)}, with p*(β) ∈ [1 + 2/d, ∞) (Corollary 2.8).
  - Hence ⟨Z^l⟩ = ∞ for l > p*(β), and P(Φ < −u) ≍ e^{−p*(β)u} is exponential, not exp(−c u^{1+d/2}). The paper's guess "only finitely many moments" for Gaussian ξ in fact holds for every such environment.
- Most recent confirmation of openness (right tail): no paper addresses the exp(−c u^{1+d}) right-tail prediction. HKNL (arXiv:2605.23222, Theorem 5) use only the Gaussian bound P(Z < e^{−u}) < c e^{−u²/c}, and mention general lower-tail estimates of Junk–Lacoin.
- Best known results now:
  - Left tail: an exact power law for Z with exponent p*(β), whose value is unknown except for special β.
  - Right tail: P(Φ > u) ≤ C e^{−u²/C} (Carmona–Hu 2002 type concentration; HKNL Theorem 5 in the semi-discrete case).
  - Heuristic lower bound exp(−C u^{1+d}): set the environment to its minimum on a space-time box of side ≍ u. Escaping a distance L in time s costs ≈ e^{−L²/2s}, so the polymer loses ≍ u.
- Searches done (2026-12-06):
  - OpenAlex citing works of W3186795253 (3).
  - OpenAlex search "Junk directed polymers weak disorder partition function tail moments": 53.
  - Texts of 2405.04335 (Theorem 2.1, Corollary 2.8) and 2605.23222 (Theorem 5) read.
- Attack assessment: precision=semi (log-scale statement, constants unspecified); tractability in a 2-day intense effort=medium for the lower bound, low for the upper bound; key difficulty=an upper bound exp(−c u^{1+d}) needs a lower-tail large-deviation estimate far beyond Talagrand-type concentration;
  suggested angle=prove P(Φ > u) ≥ exp(−C u^{1+d}) rigorously. Use the box construction and control the downstream partition functions at the ≍ u^{d+1} exit points by their power-law tails. Then try a multi-scale bad-box upper bound.
- 2026-12-22 (03:10 PT): credit on sheet N216; status unchanged. Z. He, "Critical power tails of the continuum directed polymer in weak disorder" (10 December 2026, DOI 10.5281/zenodo.25031968, record removed; text WRS-P005435; unrefereed, not checked): the power law of Junk and Lacoin for P(Z_∞ > u) in the continuum model. It concerns the left tail of Φ; nothing on P(Φ > u).
- Our progress (verified, from `problems.yaml`): N216 — answered; see [sheet](problems/N216-tails-of-ln-z-and-growth-of-the-moments-of-z/problem.pdf), `targets/polymer-tails/AUDIT.md`.

### P132-Q1: Is the boundary doubling index uniformly bounded in Lipschitz domains?
- Statement: Let $B=B(x,R)$ be centred on $\partial\Omega$ with $\partial\Omega\cap B$ a Lipschitz graph, and let $h\in C(\overline\Omega)$, $h\not\equiv0$, be harmonic in $\Omega$ with $h=0$ on $\partial\Omega\cap B$. Is $\sup\{N_h(x_0,r):x_0\in\partial\Omega\cap\frac14B,\ 0<r<R/16\}<\infty$?
- Status: STILL OPEN in the literature (for $d\ge3$); answered by this project, negatively for every $d\ge3$, see the last two lines of this block.
- Evidence: The doubling index is bounded for $C^{1,\mathrm{Dini}}$ domains (Adolfsson–Escauriaza 1997; Kukavica–Nyström 1998; recalled in LMNN 2021) and for convex domains (Adolfsson–Escauriaza–Kenig 1995, monotone boundary frequency). For $C^1$ domains and Lipschitz domains with small constant, only $N_h(x_0,r)\lesssim r^{-a}$ is known, with $a\to0$ as the constant tends to 0 (LMNN, GAFA 31 (2021)). For quasiconvex Lipschitz domains only almost monotonicity is known (Zhu–Zhuge). Kenig–Zhao's non-Dini examples (arXiv:2212.01541) concern $\mathcal H^{d-2}$ of singular sets, not the doubling index. In $d=2$ the answer is yes for every Lipschitz, even chord-arc, domain: map conformally onto a half-disc, use Schwarz reflection, and use quasisymmetry of the boundary correspondence. That is my own remark; I did not find it stated, but it is the conformal method of Vita (Bull. LMS 58 (2026), arXiv:2405.04388).
- Most recent confirmation of openness: Zhu & Zhuge, "Nodal sets of Dirichlet eigenfunctions in quasiconvex Lipschitz domains", Adv. Math. (2026), DOI 10.1016/j.aim.2026.111150, arXiv:2303.02046: "we prove the almost monotonicity of doubling index in quasiconvex domains. There is no obvious evidence showing that this property can be extended to more general domains." Original question (LMNN 2021): "We do not know if this is still true for Lipschitz domains."
- Best known results now: bounded for $C^{1,\mathrm{Dini}}$ and convex domains (all $d$) and for all Lipschitz domains in $d=2$; bounded for polytopes, i.e. polyhedral Lipschitz domains of any Lipschitz constant (Y. Cai, J. Zhuge, "The sharp estimate of nodal sets for Dirichlet Laplace eigenfunctions in polytopes", arXiv:2403.00279 (2024), Lemma 4.1; found by the hostile audit of the N099 attack, 2026-12-08); at most $r^{-a}$ growth for $C^1$, small-constant Lipschitz and quasiconvex Lipschitz domains ($d\ge3$); nothing for general Lipschitz domains with large constant ($d\ge3$).
- Update (2026-12-08, this project, verified; `targets/boundary-doubling-lipschitz/AUDIT.md`): bounded also at every boundary point of a Lipschitz graph cone whose lateral boundary is Dini-flat (any $d$, any Lipschitz constant; e.g. circular cones of every aperture and their complements). General Lipschitz, even $C^1$, domains in $d\ge3$ were still open then; see the lines of 2026-12-22 below.
- Searches done: arXiv `ti:"boundary unique continuation" OR ti:"unique continuation at the boundary"` 9, `au:Zhao_Zihui` 28, `all:"boundary uniqueness" OR all:"Lin conjecture" OR all:"conjecture of Lin"` 64 (newest 15 scanned); zbMATH "doubling index boundary" 29 and "boundary unique continuation Lipschitz" 97; OpenAlex full-text "doubling index at the boundary" 1 (irrelevant) and "boundary unique continuation" 66; P132 citing works (36); WebSearch "doubling index at the boundary Lipschitz domain bounded harmonic function open problem" (5); TeX sources of 2303.02046 and 2212.01541 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium-low; key difficulty=without Dini control of the normal there is no monotonicity formula for the boundary frequency;
  suggested angle=look for a counterexample in $d=3$ in a $C^1$ non-Dini "slowly twisting cone" domain. With a non-summable twisting rate, the coupling between angular modes could pump the frequency upward; Dini summability is exactly what makes the Kukavica–Nyström argument work.
- 2026-12-22 (this project, verified by hostile audit and blind reconstruction; literature status unchanged): **negative answer for every $d\ge3$**, in both readings (arbitrary and small Lipschitz constant) and already for $C^1$ domains: there is a harmonic $h\not\equiv0$, zero on a $C^1$ graph with arbitrarily small gradient, with $N_h(0,r)\to\infty$ as $r\to0$, so $h$ vanishes to infinite order at a boundary point (`targets/lipschitz-cone-nodal-count/AUDIT.md`). For $d=2$ the answer is yes. Complement: at each point of a $C^1$ boundary the index is bounded or larger than $c/\omega(128r)-C$ at all small scales, and it is bounded for some non-Dini moduli such as $\varepsilon/\log(1/r)$ (`targets/boundary-doubling-modulus/AUDIT.md`). The sentences "still open for ... $C^1$ domains" above are superseded. No answer in the literature (searches of 21–22 December 2026); J. M. Gallegos, Calc. Var. PDE 62 (2023), 113, "Further questions", asks for points of infinite order; Cai–Zhu–Zhuge, arXiv:2512.07297 (December 2025): "still unknown".
- 2026-12-22 (this project, verified by hostile audit and blind reconstruction; literature status unchanged): second complement. In a $C^1$ domain the set of boundary points near which $h$ changes sign has upper Minkowski dimension at most $d-2$ (sharp), and at most $d-2+\varepsilon(d,\tau)$, $\varepsilon\to0$ as $\tau\to0$, for Lipschitz constant $\tau$; it contains all boundary points with unbounded index. This answers, for harmonic functions and $C^1$ domains, the question of Gallegos (Calc. Var. PDE 62 (2023), 113, "Further questions"), who had $d-1-\epsilon_1$ for small Lipschitz constant; Cai (J. Math. Phys. 66 (2025), 021502) has a bound of this form for quasiconvex Lipschitz domains. If the index is uniformly bounded, the bound $d-2$ follows in substance from Kenig–Zhao (Trans. AMS 378 (2025), §4) and Jiang–Wang (arXiv:2609.17224, Theorem 4.8). Open: $d-2$ for a fixed small Lipschitz constant; finiteness of the $(d-2)$-dimensional measure in $C^1$ domains; the largest dimension of the set of points with unbounded index (between $d-3$ and $d-2$). `targets/boundary-singular-set-dimension/AUDIT.md`.
- 2026-12-22 (this project, verified by hostile audit and blind reconstruction; literature status unchanged): third complement, $d\ge3$. For Lipschitz domains the bound $d-2$ for the set of boundary points near which $h$ changes sign is false, however small the Lipschitz constant $\tau$ is: the Hausdorff dimension can be at least $d-2+c(d)\tau^2$. In $C^1$ domains whose normal has a modulus of continuity $\omega$ with $\int_0^1\omega(r)^2\frac{dr}r=\infty$ ($\omega(r)/r$ nonincreasing) the set need not have $\sigma$-finite $(d-2)$-dimensional measure, so it need not be $(d-2)$-rectifiable. So the first two items of the "Further questions" of Gallegos (Calc. Var. PDE 62 (2023), 113) are settled for harmonic functions: dimension at most $d-2$: yes for $C^1$ domains, no for Lipschitz domains with small constant; rectifiability: no. In the line above, "$d-2$ for a fixed small Lipschitz constant" and "finiteness of the $(d-2)$-dimensional measure in $C^1$ domains" are superseded. No answer in the literature (searches of 22 December 2026; the questions are still listed as open in the thesis of Gallegos, 2025). Open: finite measure if $\int_0^1\omega\frac{dr}r=\infty$ but $\int_0^1\omega^2\frac{dr}r<\infty$. `targets/boundary-sign-change-lipschitz/AUDIT.md`.
- 2026-12-22 (this project, verified by hostile audit and blind reconstruction; literature status unchanged): fourth complement, $d\ge3$, $h$ with bounded doubling index. If the normal has a modulus of continuity $\omega$ with $\int_0^1\omega(r)^2\frac{dr}r<\infty$, the set of boundary points near which $h$ changes sign has finite $(d-2)$-dimensional measure and is $(d-2)$-rectifiable; by the third complement this condition is sharp. For small Lipschitz constant $\tau$ the dimension is at most $d-2+C\tau^2$, $C$ depending on $d$ and on a bound for the index. Known before for $C^{1,\mathrm{Dini}}$ domains (Kenig–Zhao, Arch. Ration. Mech. Anal. 245 (2022)). Open: the same for unbounded index. `targets/boundary-sign-change-square-dini/AUDIT.md`.
- Our progress (verified, from `problems.yaml`): N099 — answered (disproved); see [sheet](problems/N099-is-the-boundary-doubling-index-uniformly-bounded/problem.pdf), `targets/lipschitz-cone-nodal-count/AUDIT.md`.

### P132-Q2: Boundary uniqueness conjecture (Lin) for harmonic functions in Lipschitz domains
- Statement: If $\Omega$ is Lipschitz (any constant), $h$ is bounded and harmonic in $\Omega$, $h=0$ on a relatively open $U\subset\partial\Omega$, and $\nabla h=0$ (non-tangentially) on a subset of $U$ of positive surface measure, must $h\equiv0$?
- Status: PARTIALLY SOLVED
- Evidence: Proved for:
  - $C^{1,1}$ domains (Lin, CPAM 44 (1991));
  - convex domains (Adolfsson–Escauriaza–Kenig, Rev. Mat. Iberoam. 11 (1995));
  - $C^{1,\alpha}$ and $C^{1,\mathrm{Dini}}$ domains (Adolfsson–Escauriaza, CPAM 50 (1997); Kukavica–Nyström, Proc. AMS 126 (1998));
  - $C^1$ domains and Lipschitz domains with small constant (Tolsa, CPAM 76 (2023), arXiv:2004.10721);
  - quasiconvex Lipschitz domains, including divergence-form operators with Lipschitz coefficients (Cai, J. Math. Phys. (2025), DOI 10.1063/5.0227056, arXiv:2405.05044);
  - all planar Lipschitz domains (complex analysis), and planar chord-arc domains (Vita, Bull. LMS 58 (2026), arXiv:2405.04388).
  
  Gallegos (CVPDE 62 (2023), example attributed to Tolsa) shows that Tolsa's $\mathcal H^{n-1}$ statement cannot be improved for Lipschitz domains. Qin–Zhan (arXiv:2608.01683, Aug 2026) build a smooth Bourgain–Wolff-type example in the half-space whose boundary jet vanishes on a nowhere dense set of positive measure. It does not vanish on an open boundary set, so it does not contradict Lin's conjecture.
- Most recent confirmation of openness: Zhu–Zhuge, Adv. Math. (2026), arXiv:2303.02046: "The above full conjecture is still open for d≥3 in general Lipschitz domains." Tolsa's CV (23 Dec 2025, via WebFetch): "(the original question, still open, is for general Lipschitz domains)". Kenig–Zhao survey (Apr 2026): Lin "raised the question of extending this to Lipschitz domains", and Tolsa covers "C¹ (or Lipschitz with small constant)". Attribution: Tolsa (CPAM 2023, arXiv:2004.10721, §1): "The preceding conjecture is an open problem which is already mentioned in Fang-Hua Lin's work [Lin]. It was later stated explicitly as a conjecture in the works by Adolfsson, Escauriaza, and Kenig".
- Best known results now: as listed; open for general Lipschitz domains when $d\ge3$.
- Searches done: as in P132-Q1, plus WebSearch "Lin conjecture boundary unique continuation harmonic functions Lipschitz domains resolved" (5) and a WebFetch of Tolsa's CV. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=Tolsa's method needs flatness at all scales, while large-constant Lipschitz domains have non-flat (cone-like) blow-ups;
  suggested angle=polyhedral or piecewise-$C^1$ Lipschitz domains with large constant (Cai's quasiconvex technique at cone points combined with Tolsa's at flat points), or a negative answer via an unbounded-frequency example (P132-Q1).
- Our progress (verified, from `problems.yaml`): N100 — partial; see [sheet](problems/N100-boundary-uniqueness-conjecture-lin-for-harmonic/problem.pdf), `targets/lin-boundary-uniqueness/AUDIT.md`.

### P134-Q1: Bounded decaying solutions of $(Ax)'=-x+\mathcal G(x)$ that are not small in $H^1$
- Statement: For the degenerate equation $(d/dt)(Ax)=-x+\mathcal G(x)$, with $A$ bounded self-adjoint (possibly one-to-one but not boundedly invertible), construct weak solutions $x\in L^\infty(0,\infty)$ that decay as $t\to\infty$ but do not lie in the small-$H^1(0,\infty)$ stable manifold of Pogan–Zumbrun. The motivating case is the bilinear Boltzmann nonlinearity $\mathcal G(x)=B(x,x)$, small only locally. Equivalently, extend trajectories of that manifold backward in time while keeping them bounded.
- Status: STILL OPEN
- Evidence: There are no citing works (OpenAlex: 0) and no later paper by Zumbrun, Pogan or Nazarov on this.
- Most recent confirmation of openness: only Nazarov–Zumbrun, Kinet. Relat. Models 15 (2022), DOI 10.3934/krm.2022012, §5: "An interesting remaining open problem is to construct $L^\infty$ decaying solutions ... that are not small in $H^1$".
- Best known results now:
  - Every solution that is eventually small in $L^\infty$ is $C^\infty$, decays exponentially, and eventually lies on the $H^1$ stable manifold (NZ Thm 1.3).
  - For $\mathcal G=0$ such solutions are explicit: $e^{-tA^{-1}}h$ with $h\in\Sigma_s\setminus\mathrm{Range}|A|^{1/2}$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P134: 0.
  - arXiv `all:"degenerate evolution equation" AND all:Boltzmann`: 5.
  - arXiv `all:"kinetic shock"`: 12.
  - Further arXiv searches on Boltzmann shocks (3) and large-amplitude shocks (0).
  - OpenAlex fulltext "degenerate evolution equation with application to Boltzmann": 1.
  - zbMATH "degenerate evolution equation Boltzmann shock": 8.
  - MathOverflow "Boltzmann shock profile existence": 0.
  - WebSearch "Nazarov Zumbrun degenerate evolution equation (Ax)'=-x+G(x) backward uniqueness counterexample Boltzmann shock": 5 links, none.
- Attack assessment: precision=semi (the class of $\mathcal G$ and the meaning of "not small in $H^1$" are not fixed); tractability in a 2-day intense effort=medium for globally Lipschitz $\mathcal G$ (constant $\le\frac14$), low for the bilinear case; key difficulty=$L^\infty$ control, since the multiplier $(i\omega A+I)^{-1}$ is bounded on $L^2$ but not on $L^\infty$; suggested angle=in the Lipschitz case, perturb $e^{-tA^{-1}}h$, $h\notin\mathrm{Range}|A|^{1/2}$, by an $L^2$ contraction, then use NZ Remark 1.5 for smoothing and pointwise bounds.
- Addition of 2026-12-21: answered by this project (sheet N180, `targets/bounded-not-h1/AUDIT.md`; hostile audit and blind reconstruction passed), for the bilinear model in the range of solutions that are small in $L^\infty$: under (1.2) every bounded weak solution is in $H^1(0,\infty)$ if and only if the positive part of $A$ has closed range, and otherwise there are arbitrarily small, exponentially decaying solutions with $\int_0^1|x'|^2dt=\infty$. The status in the literature stays STILL OPEN (no citing works found on 2026-12-21; no later paper by the authors). Literature missing above: A. Pogan, K. Zumbrun, J. Math. Anal. Appl. 475 (2019), 190–202, arXiv:1701.04443, Theorem 1.5 (a full stable manifold for special bilinear maps, which yields such solutions for these maps); for $A\ge0$ the classical stability theorem for fully nonlinear parabolic equations (Da Prato–Lunardi, Arch. Rational Mech. Anal. 101 (1988), 115–141).
- Our progress (verified, from `problems.yaml`): N180 — answered; see [sheet](problems/N180-bounded-decaying-solutions-of-ax-x-g-x-that-are/problem.pdf), `targets/bounded-not-h1/AUDIT.md`.

### P134-Q2: Backward uniqueness for $(Ax)'=-x+\mathcal G(x)$ under the smoothness condition (1.2)
- Statement: Assume $\mathcal G\in C^\infty$, $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\frac14$, and all derivatives bounded. If $x_1,x_2\in L^\infty(0,\infty)$ are weak solutions with $x_1=x_2$ on $[t',\infty)$, must $x_1=x_2$ on $(0,\infty)$?
- Status: STILL OPEN
- Evidence: Nothing found (0 citing works; searches as in P134-Q1).
- Most recent confirmation of openness: only NZ 2022, §5 ("A related very interesting open problem ... is the question of backward uniqueness").
- Best known results now:
  - Forward uniqueness of small $L^\infty$ solutions (NZ).
  - Linear case: forward and backward uniqueness for Cauchy data in $\Sigma_s$ or $\Sigma_u$ (NZ Remark 3.6).
  - Both solutions are $C^\infty$ on $(0,\infty)$ with $|x^{(k)}(t)|\le Ct^{-k}$ (NZ Thm 1.3).
- Searches done (2026-12-06): as in P134-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low–medium; key difficulty=the difference solves $Ae'=-e+M(t)e$ with $\|M(t)\|\le\frac14$, a perturbation of the same order as the principal part, so Agmon–Nirenberg log-convexity does not apply directly; suggested angle=two observations:
  - For positive $A$ and constant $M$, $K=A^{-1/2}(I-M)A^{-1/2}$ has numerical range in the sector $|\arg z|\le\arctan\frac13$, so $-K$ generates an analytic, injective semigroup, which gives backward uniqueness.
  - For $C^\infty$ $\mathcal G$, the derivative $M'(t)$ is bounded on compact subsets of $(0,\infty)$, whereas the cascade mechanism of P134-Q3 needs $\|M'\|\sim L^2/\alpha_n\to\infty$. This suggests the answer is "yes".
  - So try log-convexity for sectorial forms with bounded $M'$.
- Addition of 2026-12-21: answered by this project, **in the negative** (sheet N181, `targets/smooth-backward-nonuniqueness/AUDIT.md`; hostile audit and blind reconstruction passed): for every $\gamma\in(0,\frac14]$ and every $s>1$ there are a compact, injective, positive self-adjoint $A$ and $\mathcal G$ with (1.2), $\sup\|D\mathcal G\|\le\gamma$, of Gevrey order $s$, and two bounded $C^\infty$ solutions that coincide for $t\ge t_*$ and differ at every $t<t_*$. So the expectation "yes" in the assessment above was wrong: a bounded $M'(t)$ does not help if $M(t)$ is not self-adjoint. The status in the literature stays STILL OPEN (no citing works found on 2026-12-21). Literature missing above: J.-L. Lions, B. Malgrange, Math. Scand. 8 (1960), 277–286, Problem 3.4 (the linear version, for coercive non-symmetric forms smooth in $t$; also answered in the negative by the same examples; recalled in J. Johnsen, arXiv:1912.09372, Remark 11, and close to Problem 27 of arXiv:2410.00416); A. Pliś, J. Math. Mech. 9 (1960), 557–562, and Comm. Pure Appl. Math. 14 (1961), 599–617 (the mechanism, for elliptic equations). Positive results of this project, on the same sheet: analytic and quasi-analytic $\mathcal G$. Open: the bilinear model with solutions that are not small.
- Our progress (verified, from `problems.yaml`): N181 — answered (disproved); see [sheet](problems/N181-backward-uniqueness-for-ax-x-g-x-under-the-smoot/problem.pdf), `targets/smooth-backward-nonuniqueness/AUDIT.md`.

### P134-Q3: Can backward uniqueness fail for Lipschitz $\mathcal G$ with small Lipschitz constant?
- Statement: Find, or rule out, the following: a bounded self-adjoint $A$; a Lipschitz $\mathcal G:\mathbb H\to\mathbb H$ with $\mathcal G(0)=0$ and small $\mathrm{Lip}(\mathcal G)$; and two small $L^\infty(0,\infty)$ weak solutions of $(Ax)'=-x+\mathcal G(x)$ that coincide for $t\ge t'$ but not on $(0,t')$.
- Status: STILL OPEN (in the literature)
- Evidence: Nothing found (0 citing works; searches as in P134-Q1; the WebSearch above found no counterexample).
- Most recent confirmation of openness: only NZ 2022, §5 ("an interesting preliminary question is whether backward uniqueness of small $L^\infty(0,+\infty)$ solutions can fail for the same class of Lipschitz $\mathcal G$ with small Lipschitz norm").
- Best known results now: forward uniqueness in this class (NZ). Finite-dimensional counterexamples are impossible.
- Searches done (2026-12-06): as in P134-Q1, plus the WebSearch on backward-uniqueness counterexamples for degenerate equations (only generic results).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=high; key difficulty=building one curve $x(t)\to0$ in finite time whose map $x\mapsto g:=(Ax)'+x$ is $O(L)$-Lipschitz, after which Kirszbraun extends it to $\mathcal G$; suggested angle=the explicit cascade below (my unverified sketch, which seems to close):
  - Take $A=\mathrm{diag}(\alpha_n)$ with $\alpha_{n+1}=(1-cL)\alpha_n$.
  - On window $n$, set $x=r(\cos\theta\,e_n+\sin\theta\,e_{n+1})$, ramping $\theta$ from $0$ to $\pi/2$ with $\theta'\le L/\alpha_n$, and $r'=-\lambda r$ with $\lambda$ moving smoothly from $1/\alpha_n$ to $1/\alpha_{n+1}$.
  - Then $|g|\lesssim(1+c)Lr$ and $|g'|\lesssim L|x'|$, and $|x'|=(1+O(L^2))|r'|$ with $r$ strictly decreasing. Hence $|g(t)-g(s)|\lesssim L|x(t)-x(s)|$ on the curve together with $0$.
  - The windows have length $\sim\alpha_n/L$, so $x$ reaches $0$ at $t'\approx\frac{\pi}{2L}\sum_n\alpha_n<\infty$. Kirszbraun then gives $\mathcal G$, and $x_2\equiv0$ is the second solution.
- Our progress (verified, from `problems.yaml`): N182 — answered; see [sheet](problems/N182-can-backward-uniqueness-fail-for-lipschitz-g-wit/problem.pdf), `targets/backward-uniqueness/AUDIT.md`.

### P134-Q4: Existence of large-amplitude Boltzmann shock profiles (the "structure problem")
- Statement: For the steady Boltzmann equation (hard spheres), prove that planar shock profiles connecting Maxwellian end states exist at arbitrary (large) amplitude, i.e. at every Mach number $M>1$.
- Status: STILL OPEN
- Evidence: Only small-amplitude existence is known:
  - Caflisch–Nicolaenko; Liu–Yu; Métivier–Zumbrun; Pogan–Zumbrun (center manifolds, arXiv:1612.05676);
  - Wynter, non-cutoff hard potentials, arXiv:2411.00971;
  - Duan–Li–Zhang, binary gas mixtures, arXiv:2608.23056 (Aug 2026);
  - weak Landau shocks, arXiv:2402.01581.
  - Hydrodynamic-limit results toward Riemann solutions with shocks (arXiv:2605.24392, 2026) also need small wave strength.
- Most recent confirmation of openness: an online open-problem database entry (OP-00577, "Hard-sphere Boltzmann shock profiles at arbitrary Mach number", 2026) lists it as open. NZ 2022, §5: "Existence of large Boltzmann shocks- the 'structure problem' of Ruggeri et al- is a major open problem".
- Best known results now: small-amplitude profiles for hard spheres and several extensions, as listed. The tails of profiles are smooth and lie on the $H^1$ stable manifold if they are small in $L^2(M_\pm^{-1}dv)$ (NZ §4; restriction added on 2026-12-22, see the last line of this block).
- Searches done (2026-12-06):
  - As in P134-Q1.
  - OpenAlex fulltext "large-amplitude Boltzmann shocks": 4.
  - WebSearch "existence of large-amplitude Boltzmann shock profiles structure problem open 2026": 5 links; open, with only small-amplitude results.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=global analysis far from the fluid regime (no small parameter); suggested angle=none for a 2-day effort.
- *22 December 2026.* Still open for the Boltzmann equation. For the BGK model of the Boltzmann equation shock profiles exist at every Mach number, and for finite velocity models at every amplitude under explicit conditions (verified: hostile audit and blind reconstruction, `targets/boltzmann-shock-profiles/AUDIT.md`; new as far as we can tell). Weak shocks for the BGK model of gas dynamics were known (Cuesta–Hittmeir–Schmeiser 2009, Section 4); their review says that for systems only small amplitudes are available. New searches (arXiv, zbMATH, OpenAlex, web): no existence result for the Boltzmann equation at large Mach number.
- Addition of 2026-12-22 (07:45 PT): answered by this project (sheet N183, `targets/boltzmann-shock-profiles/AUDIT.md`; hostile audit and blind reconstruction passed): shock profiles exist at every Mach number $M>1$, for hard spheres (smooth in $(x,v)$, Gaussian tails, exponential convergence with all derivatives) and for the kernels $|v-v_*|^\gamma b(\cos\theta)$, $0\le\gamma\le1$, $b\ge0$ bounded (weaker convergence). Open: uniqueness, monotonicity, stability; unbounded $b$, no cut-off, soft potentials. No published solution was found (searches of 22 December 2026). The statement on the tails (NZ §4) is for tails that are small in $L^2(M_\pm^{-1}dv)$; for hard spheres and Mach numbers above $1.939$ the upstream tail is not in this space.
- Our progress (verified, from `problems.yaml`): N183 — answered; see [sheet](problems/N183-existence-of-large-amplitude-boltzmann-shock-pro/problem.pdf), `targets/boltzmann-shock-profiles/AUDIT.md`.

### P135-Q1: the exact constant \(c\) in \(\mathbb B=c\,\Phi\) on \([\sqrt3,\infty)\) (Chang–Wilson–Wolff Bellman function)
- Statement: \(\mathbb B(x)=\sup\{\mu\{f\ge x\}:\int f=0,\ \|Sf\|_\infty\le1\}\) for dyadic Haar sums on \([0,1]\) is the least supersolution of \(B(x)\ge\frac12[B(\frac{x+\tau}{\sqrt{1-\tau^2}})+B(\frac{x-\tau}{\sqrt{1-\tau^2}})]\) with \(B=1\) on \((-\infty,0]\). Find \(c=\mathbb B(\sqrt3)/\Phi(\sqrt3)\), where \(\Phi(x)=\int_x^\infty e^{-y^2/2}dy\).
- Status: STILL OPEN.
- Evidence:
  - No work cites P135 (OpenAlex 0).
  - Nearby results solve different problems:
    - Stolyarov–Vasyunin–Zatitskiy–Zlotnikov, "Sharp moment estimates for martingales with uniformly bounded square functions", Math. Z. 302 (2022) 181–217, arXiv:2102.11568. This covers general (continuous-type) filtrations and sharp exponential and moment constants, not the dyadic tail.
    - Karagulyan, "On the best constants in Khintchine type inequalities for martingales", Proc. AMS 154 (2026) 267–281, arXiv:2401.16153: moments.
    - Wu, "From Hoeffding's inequality to Chang–Wilson–Wolff theorem—a unified approach", J. Geom. Anal. 35 (2025) 261, doi 10.1007/s12220-025-02097-y.
    - Li–Pipher–Wu, arXiv:2611.39239, and Han–Li–Wick–Wu, arXiv:2611.39778: multi-parameter and flag square functions, with non-sharp constants.
  - Numerics in this check (non-rigorous, method in the shared log):
    - \(c\approx1.286\); the values were 1.2839, then 1.2859, as the grid step went from \(\sqrt3/1200\) to \(\sqrt3/4800\).
    - The result is insensitive to the \(\tau\)-cutoff at the finer grid.
    - Also \(\mathbb B(\sqrt3)\approx0.1342\) and \(\mathbb B(1)=0.5000\). \(\mathbb B/\Phi\) rises from 1.2571 at \(x=1\) to 1.2717 at \(1.25\) and 1.2855 at \(1.5\).
- Most recent confirmation of openness: P135 (SPMJ 33 (2022), arXiv:2204.01336): "There exists a positive constant \(c\) (whose exact value remains unknown to us) such that \(\mathbb B(x)=c\Phi(x)\) for all \(x\ge\sqrt 3\)". There is no later mention, since P135 has no citing works.
- Best known results now: rigorous bounds \(1/(2\Phi(1))\approx1.2573\le c\le\frac14/\Phi(\sqrt3)\approx2.3956\). These follow from \(\mathbb B(1)=1/2\), the monotonicity of \(\mathbb B/\Phi\), and \(\mathbb B\le1/(1+x^2)\).
- Searches done:
  - OpenAlex: citing P135 (0); full text "Chang-Wilson-Wolff" + "Bellman" (2022–2026, 2), "dyadic suspension bridge" (1).
  - arXiv: `"Chang-Wilson-Wolff"` (10).
  - zbMATH: `ti:Chang-Wilson-Wolff` (4).
  - All on 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=high for rigorous digits, low for a closed form; key difficulty=a rigorous upper bound needs an explicit global supersolution verified for all \(\tau\in(-1,1)\), including the small-\(\tau\) regime near \(\sqrt3\);
  suggested angle=computer-assisted two-sided bounds.
  - Lower bound: monotone step-function iteration rounded downward, which corresponds to explicit Haar sums.
  - Upper bound: a numerical supersolution glued to \(c'\Phi\) beyond \(\sqrt3\), checked with interval arithmetic. The target is something like \(1.28\le c\le1.29\).
- Our progress (verified, from `problems.yaml`): N033 — partial; see [sheet](problems/N033-the-exact-constant-c-in-b-c-on-3-chang-wilson-wo/problem.pdf), `targets/cww-constant/AUDIT.md`.

### P135-Q2: what is \(\mathbb B\) on \((1,\sqrt3)\)?
- Statement: with \(\mathbb B\) as in P135-Q1, describe \(\mathbb B\) on \((1,\sqrt3)\): give a formula, or say which splittings \(\tau\) are extremal. It is known exactly on \((-\infty,1]\) (\(\mathbb B=1-\mathfrak A^{-1}\) on \([0,1]\)) and up to the factor \(c\) on \([\sqrt3,\infty)\).
- Status: STILL OPEN.
- Evidence:
  - No work cites P135.
  - Coarse numerics in this check (grid step \(\sqrt3/1200\), tentative):
    - At most points of \((1,\sqrt3)\) the maximum in the Bellman inequality is attained at the smallest \(\tau\) on the grid. That is the local regime, where the inequality reduces to \(B''+xB'\le0\), the equation solved by \(\Phi\).
    - At some points a long jump is also nearly active, e.g. \(x\approx1.4\) with \(\tau\approx0.60\), linking \(x\) to \(\approx1.0\) and \(\approx2.5\).
    - At \(x=1\) the extremal move is \(\tau\to1\), giving \(\mathbb B(1)=\frac12[\mathbb B(0)+\mathbb B(\infty)]\).
    - Since \(\mathbb B(1)=1/2<c\,\Phi(1)\), \(\mathbb B\) cannot equal \(c\Phi\) near 1. So the transition must mix local (\(\Phi\)-harmonic) pieces with long jumps.
- Most recent confirmation of openness: P135 (2022): "do not have any clear idea about what \(\mathbb B\) may be between \(1\) and \(\sqrt 3\)."
- Best known results now: \(\mathbb B\circ\Phi^{-1}\) is concave, \(\mathbb B/\Phi\) is nondecreasing, \(\mathbb B\le1/(1+x^2)\), and the endpoint values \(\mathbb B(1)=1/2\), \(\mathbb B(\sqrt3)=c\Phi(\sqrt3)\).
- Searches done: as for P135-Q1; 2026-12-06.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium for a numerical or conjectural description, low for a proof; key difficulty=the fractal regime on \([0,1]\) (derivative jumps on a dense set) meets the smooth Gaussian regime beyond \(\sqrt3\);
  suggested angle=solve the fixed-point problem on a fine non-uniform grid. Record the active set of \(\tau\) at each \(x\), then fit piecewise \(\alpha_i\Phi+\beta_i\) on the local-regime intervals, with matching conditions at the long-jump points.
- Our progress (verified, from `problems.yaml`): N034 — partial; see [sheet](problems/N034-what-is-b-on-1-3/problem.pdf), `targets/cww-constant/AUDIT.md`.

### P137-Q3: Gardner's Problem 7.6 (existence): constant perimeters of central sections
- Statement: Is there an origin-symmetric convex body K ⊂ R³, not a ball, all of whose central planar sections have the same perimeter?
- Status: STILL OPEN
- Evidence:
  - Howard–Nazarov–Ryabogin–Zvavitch: no for C¹ star bodies of revolution.
  - Rusu (thesis): infinitesimal rigidity of the ball.
  - V. Yaskin, J. Math. Anal. Appl. 371 (2010), DOI 10.1016/j.jmaa.2010.05.050: origin-symmetric polytopes are determined by the surface areas of their central sections.
  - Ryabogin–Yaskin: without origin symmetry there are counterexamples.
- Most recent confirmation of openness: R. J. Gardner, "Geometric Tomography, Second Edition: Corrections and Update", Version 3.0 (Sep 14, 2026), report on Problem 7.6: "The problem as stated, in all its versions, is still open."
- Best known results now: as above (bodies of revolution, polytopes, infinitesimal version).
- Searches done (2026-12-06):
  - arXiv API: abs:perimeters AND abs:"central sections" (0); abs:perimeter AND abs:"central sections" (0); abs:perimeter AND abs:sections AND abs:"origin-symmetric" (0).
  - WebSearch "Gardner Problem 7.6 perimeters of central sections" (5 links, including the update V3.0, Yaskin 2010, and the Ryabogin–Yaskin–Zvavitch survey).
  - MathOverflow/MSE "perimeter central sections ball" (0/0).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the perimeter involves derivatives of ρ_K, so the near-ball problem is not a perturbation of an injective Radon-type equation;
  suggested angle=try non-C¹ bodies of revolution, which the HNRZ theorem excludes.
- 2026-12-22 (03:10 PT): credit on sheet N114; status unchanged. Z. He, "What maximal section perimeters fail to determine" (7 December 2026, DOI 10.5281/zenodo.24913750, record removed; text WRS-P004127; unrefereed, not checked): non-balls near the ball with constant largest perimeters of parallel sections. By the local theorem of this project such bodies are not symmetric about any point, so the question on central sections is not touched.
- 2026-12-22 (07:16 PT): **local form answered by this project** (sheet N114; `targets/central-section-perimeters-3/AUDIT.md`; hostile audit and blind reconstruction VALID; new as far as we can tell). An origin-symmetric convex body in ℝ³ that is close to a ball in the Hausdorff distance and all of whose central sections have the same perimeter is a ball; no smoothness is assumed, the constant is not explicit. So for Problem 3 of the survey (P137) the sentence "We do not know the answer to any of these questions even in a small neighborhood of the unit ball" is out of date. Status of the question itself: STILL OPEN for bodies that are not close to a ball. Searches of 22 December 2026 (arXiv, works citing the survey, Ryabogin–Yaskin 2013, Yaskin 2010 and Ryabogin–Yaskin–Zvavitch 2013, web, two readers): no other result.
- 2026-12-22 (08:22 PT): **two further partial answers of this project.** (1) The local form holds in all dimensions: for n ≥ 3 an origin-symmetric convex body in ℝⁿ that is close to a ball in the Hausdorff metric and whose central hyperplane sections all have the same surface area is a ball; the same for sections of dimension i, 2 ≤ i < n. (2) Without closeness to a ball: in ℝ³ an origin-symmetric convex body whose polar body is a zonoid (for example an ellipsoid, or the polar of a zonotope) and whose central sections all have the same perimeter is a ball; the same in a Hausdorff neighbourhood of this class. Hostile audits and blind reconstructions (level 1) VALID (`targets/central-section-perimeters-3/AUDIT.md`, parts 2 and 3; sheet N114, Theorems 1 and 3). Still open: a general convex body that is not close to a ball.
- 2026-12-22 (12:08 PT): background line on the sheets N114 and N115; status unchanged. The comparison problem of König and Koldobsky (Adv. Math. 346 (2019), Introduction and Theorem 12: no for n ≥ 14), which Gardner's update reports under Problem 7.6: if every central hyperplane section of K₁ has at most the surface area (n = 3: perimeter) of that of K₂, is the surface area of K₁ at most that of K₂? Two unrefereed texts give the answer no for every n ≥ 3: L. Eriksson, repository lluiseriksson/busemann-petty-surface-area (15 December 2026), Theorems 1.1 and 1.4; J. Tao, arXiv:2612.32832v1 (20 December 2026), Theorem 1.1 and Corollary 1.2. Statements read at the source, proofs not checked; the pair for n = 3 was confirmed numerically. No consequence for Q3 and Q4.
- 2026-12-22 (13:57 PT): **answered by this project: there is no such body** (sheet N114, Main Theorem; `targets/central-section-perimeters-3/AUDIT.md`, part 4; hostile audit VALID with two added sentences; two blind reconstructions of level 2 VALID, each with an own complete computer-assisted proof; new as far as we can tell). Every origin-symmetric convex body in ℝ³ whose central sections all have the same perimeter is a ball; no smoothness and no closeness to a ball is assumed; the proof is computer-assisted (two finite computations with rigorous error bounds, confirmed by independent programs). Consequence: for n ≥ 3 an origin-symmetric convex body in ℝⁿ whose sections by two-dimensional subspaces all have the same perimeter is a ball. Literature status unchanged: STILL OPEN (Gardner's update of 14 September 2026, read again on 22 December 2026; web and arXiv searches of the same day: no other proof and no counterexample). The last sentences of the lines of 07:16 PT and 08:22 PT ("still open for bodies that are not close to a ball") are superseded. Still open: hyperplane sections in ℝⁿ, n ≥ 4, for bodies that are not close to a ball; not claimed: bodies that are not origin-symmetric, stability.
- Our progress (verified, from `problems.yaml`): N114 — answered; see [sheet](problems/N114-gardner-s-problem-7-6-existence-constant-perimet/problem.pdf), `targets/central-section-perimeters-3/AUDIT.md`.

### P137-Q4: Gardner's Problem 7.6 (uniqueness)
- Statement: If origin-symmetric convex bodies K₁, K₂ ⊂ R³ have central sections of equal perimeter for every plane through 0, must K₁ = K₂?
- Status: STILL OPEN
- Evidence: the same partial results as P137-Q3, as summarized in the Ryabogin–Yaskin–Zvavitch survey:
  - HNRZ: uniqueness within the class of C¹ star bodies of revolution.
  - Rusu: the infinitesimal version (one body is the ball, the other an analytic one-parameter deformation).
  - Yaskin 2010: origin-symmetric polytopes.
  - Ryabogin–Yaskin: false without origin symmetry.
- Most recent confirmation of openness: Gardner's update V3.0 (Sep 14, 2026), Problem 7.6: "The problem as stated, in all its versions, is still open."
- Best known results now: as for P137-Q3.
- Searches done (2026-12-06): the same as for P137-Q3.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the same as for P137-Q3;
  suggested angle=none.
- 2026-12-22 (06:34 PT): **answered by this project: NO.** Smooth origin-symmetric convex bodies K₁ ≠ K₂ of positive curvature in ℝ³ with equal perimeters of all central sections, K₁ of revolution and K₂ not; two different proofs; hostile audit and blind reconstruction (level 1) VALID (`targets/central-section-perimeters-2/AUDIT.md`). Searches of 22 December 2026 (arXiv 6 queries, OpenAlex: works citing the survey and the article of Ryabogin–Yaskin–Zvavitch, Zenodo, 8 web searches): no earlier answer in the literature. Open: constant perimeters (P137-Q3), convex bodies close to the ball only in the Hausdorff metric, ℝⁿ with n ≥ 4.
- 2026-12-22 (07:16 PT): near the ball uniqueness holds if one of the two bodies is C²-close to the ball and the other one is a convex body close to it in the Hausdorff metric, with a two-sided stability estimate (`targets/central-section-perimeters-3/AUDIT.md`, Theorem 2; sheet N114). Open near the ball: two bodies that are both close to it in the Hausdorff metric only.
- 2026-12-22 (12:08 PT): background line on the sheet N115 (comparison problem for surface areas, see the last line of P137-Q3); status unchanged.
- 2026-12-22 (13:57 PT): if one of the two bodies is a ball, the answer is yes without any closeness: an origin-symmetric convex body in ℝ³ with constant perimeters of central sections is a ball (N114, last line of P137-Q3). The answer to the question for two arbitrary bodies stays NO (line of 06:34 PT). Sheet N115: head line and open part adapted.
- Our progress (verified, from `problems.yaml`): N115 — answered (disproved); see [sheet](problems/N115-gardner-s-problem-7-6-uniqueness/problem.pdf), `targets/central-section-perimeters-2/AUDIT.md`.

### P137-Q5: the planar Barker–Larman problem
- Statement: If convex bodies K₁, K₂ ⊂ R² contain the closed unit disc in their interiors, and every line tangent to the unit circle cuts chords of equal length from K₁ and K₂, must K₁ = K₂?
- Status: STILL OPEN
- Evidence:
  - Barker–Larman, Discrete Math. 241 (2001), and Santaló 1951 prove it in these cases (the first two cases and the necessary condition below are as stated in the zbMATH review of Barker–Larman, Zbl 0999.52002; the third as in Haddad–Ryabogin, arXiv:2605.00299, §1):
    - K₂ is a disc (constant chord length forces a disc);
    - both boundaries touch the unit circle at single points;
    - equality holds for all lines at distances in [1 − ε, 1].
  - Barker–Larman also give a necessary condition for a counterexample: N(K₁) = N(K₂) must be even (Poncelet polygons).
  - Polytopes: V. Yaskin (2011).
  - Hedgehog-type sections of polygons: Canad. Math. Bull. (2026), DOI 10.4153/S0008439526102355.
  - Two admissible inner bodies: Yaskin–Zhang, "Non-central sections of convex bodies", Israel J. Math. 220 (2017) 763–790.
  - Fish–Ryabogin–Sun–Yaskin, arXiv:2610.10229 (Oct 2026): equality for infinitely many distances t with an accumulation point implies K₁ = K₂, in all n ≥ 2.
  - Higher-dimensional constant-section analogues: Haddad–Ryabogin, arXiv:2605.00299 (bodies of revolution in R⁴ under arithmetic conditions); Haddad, arXiv:2609.10257 (an approximate counterexample in R⁴).
- Most recent confirmation of openness:
  - FRSY, arXiv:2610.10229 (Oct 2026): "The following problem, posed by Barker and Larman [BL], remains open even in the plane."
  - Haddad–Ryabogin (May 2026): "Despite its simple formulation this problem remains open in general."
- Best known results now: the special cases above.
- Searches done (2026-12-06):
  - arXiv API: abs:Barker AND abs:Larman (7); abs:"chord" AND abs:"tangent" AND abs:"convex" AND abs:"disc" AND abs:"determined" (0).
  - OpenAlex: works citing Barker–Larman since 2022 (14, titles scanned); full-text "Barker and Larman", 2024+ (9).
  - zbMATH "Barker Larman sections" (6).
  - WebSearch, several phrasings (5 links each). The automatic summary wrongly claimed an affirmative planar answer; the cited sources prove only the special cases above.
  - MathOverflow/MSE "Barker Larman" (0/0), "chords tangent lines disc determine convex body" (0/0).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=the linearization at the disc of radius R is f ↦ f(θ+β) + f(θ−β) with cos β = 1/R. Its multiplier on frequency m is 2cos(mβ), so it is invertible when β/π = p/q with q odd, has an infinite kernel when q is even, and has small divisors when β/π is irrational;
  suggested angle=for q odd, try local uniqueness via the Poncelet map. For q even, look for a non-symmetric K whose tangent-chord function is even; then K and −K form a counterexample, consistent with BL's even-N condition.
- 2026-12-22: **disproved by this project; still no answer in the literature** (sheet N116; two hostile audits and a blind reconstruction VALID, for general discs two complete readings; `targets/barker-larman-planar-2/AUDIT.md`). For every even N ≥ 4 and p < N/2 coprime to N there are C^∞ convex bodies K of positive curvature, arbitrarily C^k-close to the disc of radius sec(πp/N), that differ from their rotation by 2π/N but have the same chords on all tangent lines of the unit circle; so K₁ ≠ K₂ occurs near every disc of radius r ≥ 1, also near the unit disc. The suggestion above for q even was right: near the disc of radius 2/√3 (N = 6) the pair is (K, −K). Barker–Larman (2001), Conjecture 2, is false for n = 2; the full text of that paper was read. Counterexamples in ℝ³ (S. Chen) and ℝ⁴ (Haddad, arXiv:2612.32525), both unrefereed, compare a body with a ball. Searches of 21 and 22 December 2026: nothing on the plane. Open: pairs with analytic boundaries; a description of all pairs.
- 2026-12-22 (03:01 PT): **the counterexamples can have real-analytic boundaries** (sheet N116; hostile audit and blind reconstruction VALID; `targets/barker-larman-analytic/AUDIT.md`). In the statement of the previous line C^∞ can be replaced by real-analytic, for all even N ≥ 4 and p < N/2 coprime to N and near every disc of radius r ≥ 1. Status in the literature unchanged (no answer for the plane).
- Our progress (verified, from `problems.yaml`): N116 — answered (disproved); see [sheet](problems/N116-the-planar-barker-larman-problem/problem.pdf), `targets/barker-larman-analytic/AUDIT.md`.

### P137-Q6: Lutwak's question IK = cK
- Statement: For n ≥ 3, is every star body K ⊂ R^n with IK = cK for some c > 0 a centered Euclidean ball?
- Status: SOLVED
- Evidence:
  - MSY, Invent. Math. 241 (2025) 509–558, DOI 10.1007/s00222-025-01342-z, arXiv:2408.08171, Cor. 1.2: yes, even for star-shaped bounded Borel sets up to null sets.
  - Gardner's update V3.0 (Sep 2026) reports this as a complete solution of the dilatate form of Problems 8.6/8.7.
  - See P068-Q1 / P076-Q1 for the periodic and GL-twisted versions.
- Most recent confirmation of openness: n/a.
- Best known results now: complete answer for n ≥ 3. For n = 2, IK = 2K for every K invariant under rotation by π/2 (MSY Remark 1.3).
- Searches done (2026-12-06): the same as for P068-Q1 / P076-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.

### P137-Q7: the Koldobsky–Paouris–Zymonopoulou conjecture (Busemann's inequality for k-intersection bodies)
- Statement: For 1 ≤ k < n/2 and origin-symmetric star bodies K, L ⊂ R^n with vol_k(L ∩ H) = vol_{n−k}(K ∩ H^⊥) for all H ∈ G(n,k), is vol_n(L)^k ≤ C_{n,k}·vol_n(K)^{n−k}, where C_{n,k} is the value attained when K is a ball?
- Status: STILL OPEN
- Evidence:
  - k = 1 is Busemann's intersection inequality; k = n/2 is trivial.
  - Local version (K close to the ball): V. Yaskin, "On a generalization of Busemann's intersection inequality", J. Funct. Anal. (2024) 110561, DOI 10.1016/j.jfa.2024.110561, arXiv:2208.03882. It also improves the general bound for k ≥ cn/log²n.
  - Isomorphic bound: Koldobsky–Paouris–Zymonopoulou (KPZ), "Isomorphic properties of intersection bodies", J. Funct. Anal. 261 (2011) 2697–2716, DOI 10.1016/j.jfa.2011.07.011. For vol(K) = vol(B₂ⁿ) they prove (vol(I_kK)/vol(I_kB₂ⁿ))^{1/n} ≤ c·min{log n, k log k}, assuming I_kK is convex (KPZ arXiv:1105.2629, Theorem 1.3, (1.4); quoted in the same form by Yaskin 2024). As printed, the second term vanishes at k = 1; in the proof of KPZ Theorem 1.2 (Section 4) the case k = 1 is covered by Hensley's theorem (d_BM(I_1K, B₂ⁿ) bounded by an absolute constant), and for 2 ≤ k ≤ n−1 the proof gives d_BM(I_kK, B₂ⁿ) ≤ k(ck)^k.
- Most recent confirmation of openness:
  - Yaskin 2024 (abstract): "Koldobsky, Paouris, and Zymonopoulou asked if there is a similar result for k-intersection bodies. We solve this problem for star bodies that are close to the Euclidean ball". The global case is not addressed.
  - The ANRY 2023 survey (§4) states it as a conjecture.
  - Of the works citing KPZ since 2022 (9 in OpenAlex), none treats the global case.
- Best known results now: the local version (Yaskin 2024); the isomorphic logarithmic bound (KPZ 2011) and Yaskin's improvement for large k.
- Searches done (2026-12-06):
  - arXiv API: abs:"k-intersection bodies" (9); abs:"Busemann's intersection inequality" (5); abs:"intersection inequality" AND abs:"intersection bodies" (3).
  - OpenAlex: works citing KPZ since 2022 (9).
  - WebSearch (5 links).
  - Grepped the sources of 2208.03882 and 2608.06081.
  - MathOverflow "k-intersection body" (33, none relevant by title); MSE (43, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=it is a reverse-type volume bound for an implicitly defined body L, and only k = 1 has a symmetrization proof;
  suggested angle=an absolute-constant isomorphic bound, removing the logarithm, would already be new; try MSY-type continuous Steiner symmetrization for the functional vol(I_kK)^k / vol(K)^{n−k}.
- 2026-12-22 (05:56 PT): **own partial results extended; the question stays open for k ∤ n** (sheet N118; `targets/busemann-k-intersection-2/AUDIT.md`; hostile audits and blind reconstructions VALID). For every k < n/2 the inequality holds for all star bodies K with small inf |K △ E|/|K| over centred ellipsoids E, and for all K with isotropic constant close to that of the ball; for n = 2k + 1 there is a sharp inequality between |I_kK| and the polar centroid body for all K. First open case (n, k) = (5, 2).
- 2026-12-22 (06:12 PT): **the version with a real parameter k (Yaskin, Question 1): true for all star bodies if k is close to n/m, m ≥ 4 even** (sheet N118, item (9); `targets/busemann-k-intersection-2/AUDIT.md`, part 3; hostile audit and blind reconstruction VALID). Not explicit, no new pair of integers (n, k); the first open case stays (5, 2).
- 2026-12-22 (09:02 PT): **solved by this project: the answer is yes, for all 1 ≤ k < n/2 and all origin-symmetric star bodies for which I_kK exists**, with equality only for centred ellipsoids; for n/2 < k < n the reversed inequality holds; Yaskin's Question 1 (real k) has the answer yes as well (sheet N118; `targets/busemann-k-intersection-52/AUDIT.md`; hostile audit and blind reconstruction VALID, two different proofs). It follows from a sharp Hausdorff–Young inequality for homogeneous functions. The literature status is unchanged: no proof was found in the literature (searches of 22 December 2026, `catalog/recheck/priority_check_1222.md`, Section 1).
- 2026-12-22 (09:39 PT): **further results of this project on the same question, which stays solved by it** (sheet N118, (f)–(i); `targets/busemann-k-intersection-52/AUDIT.md`, Part 2; hostile audit and blind reconstruction VALID). A remainder term for all star bodies: |I_kK| ≤ e^(−c d(K)²)|I_kB_K|, d(K) = inf |K △ E|/|K| over centred ellipsoids E, c = c(n, k) > 0, also for real k. The volume of the polar L_p centroid body of a star body of given volume is largest only for centred ellipsoids, for −1 < p < 2. Sharp inequalities for the Fourier mean bodies (0 < p ≤ n/2) and for fractional derivatives of the Radon transform. The literature status is unchanged.
- Our progress (verified, from `problems.yaml`): N118 — answered; see [sheet](problems/N118-the-koldobsky-paouris-zymonopoulou-conjecture-bu/problem.pdf), `targets/busemann-k-intersection-52/AUDIT.md`.

### P138-Q1: Schwartz-convergent interpolation formula for supercritical pairs
- Statement: Let (Λ, M) be supercritical: limsup |λ_j|^{p−1}(λ_{j+1}−λ_j) < 1/2 and limsup |μ_j|^{q−1}(μ_{j+1}−μ_j) < 1/2, with 1/p + 1/q = 1. Is there a formula f = Σ f(λ)a_λ + Σ \hat f(μ)b_μ, with a_λ, b_μ ∈ 𝒮 independent of s, that converges in the Schwartz topology for every f ∈ 𝒮?
- Status: PARTIALLY SOLVED.
- Evidence: G. Cassese and J. P. G. Ramos, "On the regularity of Fourier interpolation formulas", arXiv:2503.15733 (Mar 2025, preprint).
  - Theorem 1.3: let {x_n}, {y_n} be even sequences with max(limsup |x_{n+1}|^D|x_{n+1}−x_n|, limsup |y_{n+1}|^D|y_{n+1}−y_n|) ≤ c, where D > 7/2 and c is small enough. Then there are h_n, g_n ∈ 𝒮 such that f = Σ f(x_n)h_n + Σ \hat f(y_n)g_n converges in 𝒮 for every f ∈ 𝒮. In their words, this answers the question "in the affirmative, at least for sufficiently dense sequences".
  - Corollary 4.2: for a general supercritical pair, an absolutely Schwartz-convergent formula exists ⇔ {(f(x_n), \hat f(y_n)) : f ∈ 𝒮} is complemented in 𝔰 ⊕ 𝔰.
  - Theorem 1.2: Schwartz-convergent formulas for perturbed Radchenko–Viazovska nodes √(n+ε_n), with |ε_n| < c(1+n)^{−5/4−δ}.
  - Better bounds on the Radchenko–Viazovska basis functions would automatically enlarge the range.
  - Related:
    - Berghaus–Bondarenko–Radchenko–Seip–Sun, arXiv:2512.18677: the Radchenko–Viazovska basis is not a Riesz basis in the KNS space.
    - Lysen, arXiv:2509.17600: critical and asymmetric pairs, and frames.
    - D. Radchenko's survey "Fourier uniqueness pairs and interpolation formulas" (9ECM proceedings, EMS 2026, doi:10.4171/9ecm/40) asks, for the critical case, "is it a tight uniqueness pair, and is there a well-behaved interpolation formula?"
- Most recent confirmation of openness: Cassese–Ramos 2025 call their result a "first partial answer". None of their 3 citing works goes further.
- Best known results now:
  - Schwartz-convergent formulas exist for the Radchenko–Viazovska pair, for its small perturbations (Ramos–Sousa; Cassese–Ramos Theorem 1.2), and for even sequences with gaps ≤ c|x|^{−D}, D > 7/2 (Cassese–Ramos Theorem 1.3).
  - For general supercritical pairs, only s-dependent H_{s,p,q}-convergent formulas are known (KNS Corollary 2: ‖a_λ‖ ≤ C(1+|λ|)^{(s−1/2)p+1/2}).
- Searches done:
  - OpenAlex: DOI 10.15407/mag21.01.04 gives W4406677856; citing works: 30 (all titles scanned, 7 abstracts read). Citing works of Cassese–Ramos (W4415286868): 3.
  - arXiv `abs:"Fourier interpolation"`: 41.
  - zbMATH `ti:"uniqueness pairs" py:2024-2026`: 11.
  - WebSearch "supercritical Fourier uniqueness pair interpolation formula convergent in Schwartz space Kulikov Nazarov Sodin question answered 2026" (5).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=passing from s-dependent frames on the Sobolev scale H_{s,p,q} to one Schwartz-convergent dual system needs an s-uniform (tame) right inverse, i.e. complementedness of the sampling image in 𝔰 ⊕ 𝔰; suggested angle=verify the Cassese–Ramos complementedness criterion with Vogt's (DN)/(Ω) splitting theory and the KNS frame bounds, starting with even pairs at p = q = 2.
- Our progress (verified, from `problems.yaml`): N163 — answered; see [sheet](problems/N163-schwartz-convergent-interpolation-formula-for-su/problem.pdf), `targets/schwartz-interpolation/AUDIT.md`.

### P139-Q1: the sharp constant D_n for c(Ω) − c(∂Ω) in higher dimensions
- Statement: For n ≥ 3, is the supremum over convex bodies Ω ⊂ R^n and directions θ of |⟨c(Ω) − c(∂Ω), θ⟩| / w_Ω(θ) equal to the Myroshnychenko–Tatarko–Yaskin constant D_n?
- Status: SOLVED
- Evidence:
  - Myroshnychenko, Ryabogin, Tatarko, Yaskin (MRTY), "The sharp bound on the distance between the centers of mass of a convex body and its boundary", arXiv:2611.11635 (Nov 8, 2026), Thm 1.1: |⟨c(∂K) − c(K), u⟩| ≤ D_n·w_K(u) and |c(∂K) − c(K)| ≤ D_n·diam K for all convex K ⊂ R^n, and both bounds are sharp.
  - Here D_n = max over affine ℓ ≥ 0 on [0,1] of I₂/I₁ − I₁/I₀, with I_j = ∫₀¹ t^j ℓ(t)^{n−2} dt. This is the constant from Myroshnychenko–Tatarko–Yaskin, Math. Ann. 390 (2024) 1155–1169.
  - I read the source. The proof uses localization to needles with weights ℓ^{n−2} plus a one-dimensional comparison inequality.
  - I recomputed D₃ = 1 − √(2/3) ≈ 0.183503, D₄ ≈ 0.189346, D₁₀ ≈ 0.197426 and D₅₀ ≈ 0.200840. A random test of their key 1D inequality (Prop. 4.5) gave a maximal ratio of 0.9716 < 1.
  - Caveat: the preprint is unrefereed (version 1 of 8 November 2026 is the only version on 22 December 2026), written by the group that posed the question. Two independent complete readings (2026-12-22, `catalog/recheck/deep_check_N119_A.md`, `catalog/recheck/deep_check_N119_B.md`): no gap.
- Most recent confirmation of openness: n/a.
- Best known results now: D_n is sharp for both the width and the diameter bounds; D₂ = 1/6 (NRY 2025), and D_n increases with n (D₅₀ ≈ 0.20084).
- Searches done (2026-12-06):
  - arXiv API: abs:centroid AND abs:boundary AND abs:convex (12); abs:"center of mass" AND abs:boundary AND abs:"convex body" (2: NRY, MRTY).
  - OpenAlex: cites:W4396659401 (NRY, 4).
  - zbMATH "center of mass boundary convex body" (8; only NRY relevant).
  - MathOverflow "center of mass boundary convex body" (2, irrelevant); MSE (1, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (already solved); key difficulty=n/a;
  suggested angle=none.

### P139-Q2: the sharp constant in NRY's auxiliary inequality (**) (suspected 1/12)
- Statement: Let Q be a planar convex body in {−1 ≤ x ≤ 0} touching x = −1, whose side on x = 0 is a vertical segment E of length ℓ, with Q lying between the two parallel lines through the endpoints of E. Let c_a and c_p be the x-coordinates of the centroids of Q and of ∂Q (∂Q includes E). Find sup(c_p − c_a); NRY prove it is ≤ 1/6 and suspect 1/12.
- Status: STILL OPEN
- Evidence:
  - NRY, Discrete Comput. Geom. 73 (2025) 1016–1036, DOI 10.1007/s00454-024-00650-0, arXiv:2305.15646, prove ≤ 1/6. The guess 1/12 is false; the computations below are mine, not from the literature.
  - Trapezoid: vertical sides a (at x = −1) and b (at x = 0), with a/b = 2/√3 − 1 and b → ∞. Then c_p − c_a → (2 − √3)/3 ≈ 0.0893164.
  - Better, a pentagon: vertices (−1,0), (x₁,0), (0,−kx₁), (0,−kx₁+ℓ), (−1,aℓ), with k = s₁ℓ and a = 1 − s₁(1 + x₁). The bottom-right and top edges have slope k and pass through the endpoints of E, so the strip condition holds.
  - With x₁ = −0.2228211 and s₁ = 1.0500151, letting ℓ → ∞ gives 0.0902866 (0.09028658 at ℓ = 10⁹).
  - Explicit instance: x₁ = −2/9, s₁ = 21/20, ℓ = 1000, with vertices (−1,0), (−2/9,0), (0,700/3), (0,3700/3), (−1,550/3). It gives c_a = −0.3879592, c_p = −0.2977715 and c_p − c_a = 0.0901877 > 1/12.
  - An independent 40-digit check confirmed convexity, the strip condition, and that E is the right side.
  - Randomly seeded Nelder–Mead/Powell searches found nothing above 0.0902866. They covered polygons with up to 8 interior nodes and free shear, and a discretized wide-limit model of the width profile and shear.
  - MRTY (arXiv:2611.11635) do not revisit (**).
- Most recent confirmation of openness: the only source is NRY's own remark that they suspect the best value is 1/12. None of the 4 works citing NRY (OpenAlex) discusses it.
- Best known results now: 0.0902865 ≤ sup ≤ 1/6.
- Searches done (2026-12-06): the same as for P139-Q1, plus my own numerics (a polygon optimizer, the wide-limit model, and the high-precision check).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium-high; key difficulty=the supremum is approached only in a degenerate limit (ℓ → ∞ with a shear proportional to ℓ), so one must solve the limiting one-dimensional variational problem exactly;
  suggested angle=in the wide limit, c_p − c_a becomes an explicit functional of the width profile and the shear; show that the two-piece (pentagon) profile is optimal by a bang-bang or linear-programming argument, and get the constant in closed form. The importance is modest: it is an auxiliary constant, and NRY's main theorem is unaffected.
- Our progress (verified, from `problems.yaml`): N120 — answered; see [sheet](problems/N120-the-sharp-constant-in-nry-s-auxiliary-inequality/problem.pdf), `targets/nry-constant/AUDIT.md`.

### P139-Q3: other size functionals and other pairs of centers (A25 in general)
- Statement: Determine the sharp constants C in |c(Ω) − c(∂Ω)| ≤ C·size(Ω) for convex Ω ⊂ R^d and natural size functionals (width, diameter, mean width, circumradius, …), and analogous bounds for other pairs of centers.
- Status: PARTIALLY SOLVED
- Evidence:
  - Width and diameter, all d: the sharp constant is D_d (NRY 2025 for d = 2 with D₂ = 1/6; MRTY arXiv:2611.11635 for all d).
  - d = 2: |c(∂Ω) − c(Ω)| ≤ (1/12)·length(∂Ω) is sharp (NRY). This also covers mean width in the plane, since mean width = perimeter/π there.
  - Circumradius: diam ≤ 2R gives |c(∂Ω) − c(Ω)| ≤ 2D_d·R. The thin extremal bodies have diam ≈ 2R, so the sharp constant is 2D_d (my remark).
  - For d ≥ 3 no bound in terms of surface area or volume is possible: thin cones have distance → height/12 while the surface area → 0 (my remark).
  - Mean width in d ≥ 3 and other pairs of centers: nothing found.
- Most recent confirmation of openness: NRY (2025), concluding remarks: "as far as we know, many natural questions in this area still remain open even in dimension 2". MRTY (2026) treat only width and diameter.
- Best known results now: width, diameter and circumradius, all d: D_d and 2D_d. Perimeter (d = 2): 1/12. Mean width for d ≥ 3: unknown, but finite for fixed d.
- Searches done (2026-12-06):
  - arXiv API: abs:"Croft" AND abs:"Falconer" (7, none relevant), plus the P139-Q1 searches.
  - MathOverflow "center of mass boundary convex body" (2: 374510 and 448830, neither relevant).
- Attack assessment: precision=vague as posed, but the mean-width case for d ≥ 3 is precise; tractability in a 2-day intense effort=medium; key difficulty=mean width is not compatible with needle localization;
  suggested angle=test thin cones and double cones as extremizers for the mean-width normalization in R³.
- 2026-12-22: status unchanged (PARTIALLY SOLVED in the literature). Own results for every d ≥ 2 (sheet N121, `targets/centroid-circumcentre/AUDIT.md`): the sharp constants for the centroid g and an incentre i relative to the directional width ((d − 1)/d), the diameter, the circumradius R and the mean width; for g and the circumcentre o the sharp constant c_d in |g − o| ≤ c_d·R (c_2 = 0.4278…, c_3 = 0.5970…) for bodies with a half-turn symmetry, and |g − o| < √((d − 1)/(d + 1))·R for all bodies. Older literature found on the way: |i − o| ≤ R − r and the inequality r² ≥ R² − ((d − 1)/(2d))·diam² of Dekster (Israel J. Math. 50 (1985), Lemma 1.3, as quoted in arXiv:2606.30241) give |i − o| < √((d − 1)/(2d))·diam; this constant is sharp. Open: |g − o| ≤ c_d·R for all bodies if d ≥ 3; g and o relative to the diameter for d ≥ 3 and to the mean width; the boundary centroid with i or o; the mean width for the two centroids for d ≥ 3 without the unrefereed preprint.
- 2026-12-22 (05:32 PT): status unchanged (PARTIALLY SOLVED in the literature). Own result added on sheet N121 (Theorem D there; `targets/centroid-circumcentre/AUDIT.md`, Supplement A2): for d ≥ 3 the bound |g − o| < c_d·R, with the same sharp constant c_d, holds without any symmetry if K contains two antipodal points of its circumscribed sphere, that is, if diam K = 2R (for 3 ≤ d < 100 one step is a computation in interval arithmetic). Nothing on this class was found in the literature for d ≥ 3; for d = 2 it is contained in the theorem of Dutkevich (1976) and Scott (1989). Still open: |g − o| ≤ c_d·R for all convex bodies, d ≥ 3.
- 2026-12-22 (06:08 PT): status unchanged (PARTIALLY SOLVED in the literature). Own results added on sheet N121 (Theorems E, F there; `targets/centroid-circumcentre-2/AUDIT.md`): the sharp constant for the Steiner point and the boundary centroid relative to the directional width is (2d − 3)/(2d − 2) for every d ≥ 2 (new as far as we can tell for d ≥ 3; it answers Problem 6.4 of `paper/centers-mean-width`); the inequality |⟨c(∂K) − c(K), u⟩| ≤ D_d·w_K(u) of the preprint arXiv:2611.11635 has a second complete proof (same route), so the mean-width constant D_d/γ_d for d ≥ 3 (listed above as unknown) holds without a condition. Still open: |g − o| ≤ c_d·R for all convex bodies, d ≥ 3; the other pairs listed on the sheet.
- 2026-12-22 (11:50 PT): status unchanged (PARTIALLY SOLVED in the literature). New own results on sheet N121, which now has one table of the sharp constants for ten pairs of centres and four sizes (`targets/centroid-circumcentre/AUDIT.md`, Supplement A3; `targets/centroid-circumcentre-2/AUDIT.md`, Parts 2–5; `targets/centroid-circumcentre-3/AUDIT.md`): the directional width is settled for all ten pairs and every d ≥ 2; |g − o| < c_d·R for every convex body, d ≥ 3 (listed above as open; one step is a rigorous computation); g and o relative to the mean width for d ≥ 20; the boundary centroid and i, and i and o, for all four sizes; the Steiner point against i and o in the plane, except the mean width for o. One more result has been checked by one reader only and is marked so on the sheet: the mean width bound for g and o if 7 ≤ d ≤ 19. Older literature found on the way: Gy. v. Sz.-Nagy, Portugaliae Math. 8 (1949), 17–22 (boundary centroid between two parallel supporting planes, d = 2, 3); S. Durocher, D. Kirkpatrick, Internat. J. Comput. Geom. Appl. 16 (2006), 345–371 (Steiner point, plane); J. Linhart, Arch. Math. 29 (1977), 558–560 (mean width and circumradius). Still open: the entries marked "open" in the table of the sheet, for example g and o relative to the diameter for every fixed d ≥ 3.
- 2026-12-22 (12:32 PT): status unchanged (PARTIALLY SOLVED in the literature). Two own results added on sheet N121 (`targets/centroid-circumcentre-2/AUDIT.md`, Part 6; `targets/centroid-circumcentre-diameter-large-d/AUDIT.md`). Centroid g and circumcentre o relative to the mean width: the sharp constant is (d − 1)/(2(d + 1)γ_d) for every d ≥ 4 (so the remark on 7 ≤ d ≤ 19 in the line above is out of date; for d = 4, 5, 6 the proof contains a rigorous computation). Relative to the diameter: the best constant is (1/√2)(1 − 4/d) + O(d^(−3/2)) as d → ∞. Nothing on these was found in the literature for d ≥ 3. Still open for this pair: the mean width for d = 2 and d = 3, and the diameter for every fixed d ≥ 3.
- 2026-12-22 (14:45 PT): status unchanged (PARTIALLY SOLVED in the literature). One own result added on sheet N121 (`targets/centroid-circumcentre-diameter/AUDIT.md`): for the centroid g and the circumcentre o in dimension d = 3 the sharp constant relative to the diameter is c_3/2 = 0.2985…, that is, |g − o| < (c_3/2)·diam K for every convex body K ⊂ ℝ³. It is the analogue in space of the planar theorem of Eggleston (Compositio Math. 21 (1969), 125–136); one step of the proof is a rigorous computation. Nothing on this was found in the literature for d ≥ 3. So "the diameter for every fixed d ≥ 3" in the lines above is out of date. Still open for this pair: the diameter for every fixed d ≥ 4 (for d ≥ 5 the constant is larger than c_d/2), and the mean width for d = 2 and d = 3.
- Our progress (verified, from `problems.yaml`): N121 — partial; see [sheet](problems/N121-other-size-functionals-and-other-pairs-of-center/problem.pdf), `targets/centroid-circumcentre/AUDIT.md`.

### P140-Q1: the Blaschke–Lebesgue problem in dimensions n ≥ 3
- Statement: For n ≥ 3, determine the minimum volume of a convex body of constant width w in R^n and the minimizers. For n = 3 this is Meissner's conjecture, that the minimizers are the Meissner bodies with volume (2/3 − (√3/4)·arccos(1/3))·π·w³ ≈ 0.419860·w³.
- Status: PARTIALLY SOLVED (preprint): n = 3 solved, n ≥ 4 open, since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20: n = 3 claimed), before that STILL OPEN
- Claimed solution for n = 3 (why UNCLEAR): M. Liu, "The minimum volume of a body of constant width in three dimensions", Zenodo preprint, DOI 10.5281/zenodo.25122121 (2026-12-12; also Hexagon 2612.01390v1), Theorem 1.1: Vol(K) ≥ (π/12)(8 − 3√3·arccos(1/3))·w³, equality exactly for the Meissner bodies. The record declares mixed human-written and AI-generated text; unrefereed; not independently checked. Further AI-generated items (Nov–Dec 2026): local minimality of Meissner bodies; the minimizer among tetrahedrally symmetric bodies; non-sharp n = 4 bounds. Not counted under the policy for AI-assisted claims.
- Evidence:
  - Lower bounds in R³:
    - Nishioka, arXiv:2606.01754 (Jun 2026): 4π/33 ≈ 0.380799·w³.
    - An announced certified bound of 0.411040·w³ (Hyra), cited by Jiang.
    - Y. Jiang, arXiv:2610.13964 (Oct 2026): Vol ≥ 0.41275·w³.
  - An unverified AI-generated note, "Local volume minimality of Meissner's bodies" (Nov 2026), claims strict local minimality. It is not verified.
  - Necessary conditions for minimizers in all n: Duan–Zhang, arXiv:2610.38257.
  - High dimensions: Arman–Bondarenko–Nazarov–Prymak–Radchenko (P140, IMRN 2025) prove the effective radius r_n ≤ 0.9 for large n (≈ 0.89071…). For Schramm's lower bound r_n ≥ √(3 + 2/(n+1)) − 1, I found no improvement.
- Most recent confirmation of openness:
  - Jiang (Oct 2026): "The theorem does not identify a minimizer and does not prove the Meissner conjecture."
  - Nishioka (Jun 2026): the three-dimensional problem "remains open".
- Best known results now:
  - R³: 0.41275 ≤ min Vol/w³ ≤ 0.419860.
  - High dimensions: √3 − 1 ≤ liminf r_n ≤ limsup r_n ≤ 0.89071….
- Searches done (2026-12-06):
  - arXiv API: abs:"constant width" AND abs:volume AND abs:minimal (7); abs:Meissner AND abs:"constant width" (11); abs:"Blaschke-Lebesgue" (15); abs:"constant width" AND abs:Schramm (4); abs:"constant width" AND abs:"small volume" (1); abs:"constant width" AND abs:"effective radius" (2).
  - WebSearch "Meissner minimal volume constant width proof 2026" and variants (5 links each).
  - MathOverflow "Meissner" (12), "Blaschke-Lebesgue" (5), none newer than 2026; MSE (9/9, irrelevant).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the minimizers are non-smooth, and no symmetrization preserves constant width;
  suggested angle=none for a short effort. The gap 0.41275 to 0.41986 is being closed by certified computation.
- 2026-12-22: status now PARTIALLY SOLVED. n = 3 (Meissner's conjecture) is solved: M. Liu, preprint of 12 December 2026 (version 1, DOI 10.5281/zenodo.25122121), Theorem 1.1, minimum volume (π/12)(8 − 3√3·arccos(1/3))·w³ and equality exactly for the two Meissner tetrahedra; unrefereed; automated assistance disclosed by the author; complete proof read line by line by two readers of this project, no gap (`catalog/recheck/deep_check_N122_A.md`, `catalog/recheck/deep_check_N122_B.md`); no objection found. For every n ≥ 4 the problem is open.
- 2026-12-22 (03:10 PT): credits on sheet N122, all unrefereed and not checked; status unchanged. "Local volume minimality of Meissner's bodies", note curated by A. Prymak, Hexagon 2611.01235v1 (28 November 2026): vol(K) − vol(M) ≥ c·δ(K,M)^{3/2} near each Meissner tetrahedron, exponent sharp. H. Wang, Hexagon 2610.00561 (v2, 28 October 2026): certified order of the volumes of explicit four-dimensional bodies; Hexagon 2610.00650 (v2, 1 December 2026): the simplex-symmetric body U_4 is not a local minimizer, and by a theorem of A. Prymak in the appendix neither is U_n for n ≥ 4.
- 2026-12-22 (04:01 PT): partial result of this project for large n; status unchanged (n = 3 solved, every fixed n ≥ 4 open). Let r_n be the smallest effective radius of a body of constant width 2 in Rⁿ. The limit r_∞ = lim r_n exists, with r_{kn} ≤ (8n)^{1/n} r_n; this is the first half of Problem 2 of Schramm (Israel J. Math. 63 (1988), 178–182), still recorded as not known in August 2026 (Hall–Prymak–Sujsuntinukul, arXiv:2606.30960v2, Section 1). Moreover r_∞ ≥ 14√2/25 = 0.7919… (Schramm: √3 − 1 = 0.7320…; known upper bound 0.89071…). The limit on the sphere exists for every width; for width π/2 this is contained in D. Radchenko, Hexagon 2612.02091v1 (14 December 2026, unrefereed). Hostile audit and blind reconstruction VALID: `targets/constant-width-minimal/AUDIT.md`. Open: the value of r_∞, monotonicity of r_n, and everything for fixed n ≥ 4.
- 2026-12-22 (04:16 PT): second partial result of this project for large n; status unchanged. Among the bodies of constant width 2 in Rⁿ with the symmetries of a regular simplex, and among those that are invariant under permutations of the coordinates inside o(n/log n) blocks, the smallest effective radius tends to 0.89071…. So the bodies U_n and M_n of Arman, Bondarenko, (Nazarov,) Prymak and Radchenko (2025) are asymptotically optimal in these classes, and Question 1.3 of their paper in SIGMA 21 (2025), 109 has the answer yes on the exponential scale (by unrefereed texts of 2026: yes for n = 3, no for every fixed n ≥ 4). Hostile audit and blind reconstruction VALID: `targets/constant-width-minimal/AUDIT.md`. Nothing follows for bodies without symmetry or for a fixed n.
- Our progress (verified, from `problems.yaml`): N122 — partial; see [sheet](problems/N122-the-blaschke-lebesgue-problem-in-dimensions-n-3/problem.pdf), `targets/constant-width-minimal/AUDIT.md`.

### P142-Q1: Monotonicity in p of the ε-consensus time (absolute constant)
- Statement: Is there an absolute constant C with E[τ_{p2}(ε)] ≤ C E[τ_{p1}(ε)] for every n > 1, every connected graph G on n vertices, every initial profile f_0, every ε > 0 and every 1 < p1 < p2 < ∞? Here the dynamics is asynchronous ℓ^p-relaxation and τ_p(ε) is the first time with max f_t − min f_t ≤ ε.
- Status: STILL OPEN in the literature. An elementary example (below, my own sketch, unpublished) appears to answer the literal question negatively, even for fixed p1 = 2 < p2 = 3 if ε may depend on n.
- Evidence:
  - The question is Question 6.1 of Amir–Nazarov–Peres (arXiv:2508.19411, which is still only at v1).
  - C. Gan, "Consensus time for asynchronous ℓp relaxation: graph dependence", arXiv:2609.03856 (3 Sep 2026), Corollary 4.6.
    - For p ≥ 2 and 0 < ε ≤ 1/2: T_p(G,ε) ≤ C_p log(en/ε) T_2(G,ε), where T_p is the supremum of E τ_p(ε) over initial profiles.
    - Gan states that this compares independently maximized worst-profile times and is not the same-profile comparison that the question asks for.
  - C. Gan, Y. Peres, J. Zuo, arXiv:2512.05424v2 (3 Nov 2026), Section 6, pose the analogue for graphs with boundary: "As conjectured in [3] for the ϵ-consensus time of ℓp-energy minimizing dynamics, we also conjecture that the ϵ-approximation time should be approximately monotonically decreasing with respect to p." Their Question 6.1 is the worst-profile version T_{p2}(G,B,ε) ≤ C_{p1,p2} T_{p1}(G,B,ε).
  - No work treats the per-instance version.
  - My sketch. Take the star K_{1,n} and let f_0 = 1 at one leaf ℓ and 0 elsewhere; N = n + 1. Leaves copy the centre; the centre takes the p-mean of the leaves.
    - (a) p1 = 2. Until ℓ is first updated (mean time N), every other value is ≤ k/n after k centre updates. So E τ_2(ε) ≤ (1 + o(1))N whenever ε ≥ n^{−1/2}/4.
    - (b) p2: with probability 1/2 the centre updates before ℓ. While ℓ still holds 1, every centre value is then ≥ v_min = 1/(1 + (n−1)^{1/(p2−1)}). Leaves updated in this phase hold ≥ v_min, and the others hold 0.
    - Conditionally on (b), with probability about 0.38 (when the gap between the first centre update and the first update of ℓ lies in [N/2, 3N/2]) both groups have linear size. If ε < v_min, consensus requires every leaf of one group to be updated again: a coupon-collector time ≥ (1 − o(1)) N ln(cn). So E τ_{p2}(ε) ≥ (0.19 − o(1)) N ln n.
    - Two admissible choices: ε = 1/4 with p2 = 1 + 3 ln n (then v_min ≥ 0.41); or fixed p2 = 3 with ε = n^{−1/2}/4 (then v_min ≈ n^{−1/2}). Either way E τ_{p2}/E τ_{p1} ≥ c ln n → ∞.
  - Simulations of the star (own code, kept outside the repository), averaged over 16–400 runs:
    - p2 = 1 + 30 ln n, ε = 1/4: E τ_{p2}/N = 3.06, 3.42, 4.76, 4.81, 5.08 for n = 100, 400, 1600, 6400, 25600, while E τ_2/N ≈ 1.
    - p2 = 3, ε = n^{−1/2}/4: E τ_3/N = 3.75, 4.78, 5.60, 5.44, 5.24 (standard errors up to 1.5), against E τ_2/N = 0.73–1.10.
    - This is consistent with slow growth; the coupon-collector bound is the actual argument.
- Most recent confirmation of openness: C. Gan, arXiv:2609.03856 (3 Sep 2026), on Corollary 4.6: "This compares independently maximized worst-profile times. It is therefore a partial answer to [1, Question 6.1], which asks for a comparison for each common initial profile." Here [1] is Amir–Nazarov–Peres. Gan–Peres–Zuo (Nov 2026) state the boundary analogue as a conjecture.
- Best known results now: worst-profile comparison T_p ≤ C_p log(en/ε) T_2 for p ≥ 2 (Gan 2026); worst-case exponents β_p = max{2p/(p−1), 3}, non-increasing in p (Amir–Nazarov–Peres; Gan–Peres–Zuo). No per-instance results.
- Searches done (2026-12-06):
  - OpenAlex DOI 10.48550/arxiv.2508.19411: not indexed.
  - OpenAlex search "Amir Nazarov Peres energy minimization graphs Lipschitz learning": 2; OpenAlex full text `"Amir, Nazarov" "Peres" "energy minimization"`: 3 (Gan–Peres–Zuo 2512.05424; Gan 2609.03856; Zuo 2605.08783, unrelated).
  - arXiv abstract page of 2508.19411: only v1 (26 Aug 2025).
  - Texts of 2512.05424v2 and 2609.03856 read.
  - Own simulations as above.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=high for the literal question (write up the coupon-collector argument), low-medium for the remaining versions; key difficulty=the star example does not touch the per-instance version with fixed ε and fixed p1 < p2, nor the worst-profile versions (without boundary, and with boundary as in Gan–Peres–Zuo Question 6.1);
  suggested angle=(1) a rigorous write-up of the star counterexample; (2) a cheap computer search over small graphs and profiles for E τ_{p2}(1/4) ≫ E τ_{p1}(1/4) with fixed p1 < p2.
- 2026-12-22 (02:57 PT): two texts of Z. He (first published on 21 December 2026, unrefereed) belong here; the status word does not change. (1) The boundary analogue (Gan–Peres–Zuo, Question 6.1) has the answer no: "Pinned p-mean relaxation on finite graphs", version 1.0, WRS-P011775, Section 5: p1 = 2 and every fixed p2 > 2, trees of maximal degree 3, ε a negative power of the size, ratio of the worst-profile times ≥ c·M²/log M for 2M vertices. Checked independently twice (`catalog/recheck/deep_check_N218_A.md`, `catalog/recheck/deep_check_N218_B.md`). (2) "A star obstruction to comparing consensus times from the same initial profile", version 1.0, WRS-P011937, answers the question itself by the star example above (p1 = 2; p2 > 2 fixed and ε a negative power of n, or ε = 1/6 and p2 growing). Read, correct. It is later and weaker than the result on the sheet N217 (recorded on 5 December 2026), which also has a fixed triple (p1, p2, ε).
- Our progress (verified, from `problems.yaml`): N217 — answered (disproved); see [sheet](problems/N217-monotonicity-in-p-of-the-consensus-time-absolute/problem.pdf), `targets/lp-consensus/AUDIT.md`.

### P142-Q2: Convergence time to the p-harmonic extension with boundary
- Statement: For a connected graph with boundary B ≠ ∅ (values fixed) and n interior vertices updated uniformly at random by the ℓ^p rule, is E[τ*_p(ε)] ≤ C_p n^{β_p} log(1/ε) for p > 2, with β_p = max{2p/(p−1), 3}? More generally, what are the asymptotics for 1 < p < ∞?
- Status: SOLVED (preprint), since 2026-12-22; see the last line of this block. Earlier: PARTIALLY SOLVED. The conjecture is proved up to a log n factor, with n the total number of vertices.
- Evidence: Gan–Peres–Zuo, arXiv:2512.05424v2 (3 Nov 2026, unrefereed).
  - Theorem 1.2: with n = |V| (interior and boundary vertices) and ε ∈ (0, 1/2],
    - E τ_p(ε) ≤ C_p n^{β_p} ε^{−(2−p)/(p−1)} for 1 < p < 2;
    - E τ_p(ε) ≤ C_p n^{β_p} log(n/ε) for p ≥ 2.
  - Lower bounds: c_p N^{β_p} at fixed accuracy; jointly sharp size–degree–accuracy bounds for 1 < p < 2 (Theorem 4.8).
  - Average-degree refinements (Theorem 1.3), and log(1/ε) for 1 < p < 2 when the boundary data are constant (Corollary 1.4).
  - The authors: "in the regime |B| = O(|I|), we have n = Θ(|I|), and Theorem 1.2 verifies their conjectured polynomial exponent, with the logarithmic factor displayed above. We do not claim an |I|-only bound when the boundary can be arbitrarily larger than the interior."
  - AI use, per the v2 acknowledgement: almost all results were obtained without AI and appeared in v1 (Dec 2025). An AI tool was used only for a logarithmic improvement at p = 3 and for the ε-dependence of the lower bound for p ∈ (1, 2).
- Most recent confirmation of openness: Gan–Peres–Zuo (Nov 2026). After Theorem 1.2: "For p ≥ 2 and fixed ϵ, they match up to the logarithmic factor in the upper bound." End of Section 5: "This example does not settle whether the logarithmic factor in the coarser worst-case bound of Theorem 1.3(b) can be removed. The optimal graph-dependent approximation time on general graphs remains open."
- Best known results now: as above. Remaining for p ≥ 2: replace log(n/ε) by log(1/ε) at fixed ε, bound in terms of the interior size only, and obtain graph-dependent asymptotics.
- Searches done (2026-12-06): as for P142-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=the log n comes from sup-norm control over all vertices; removing it needs a potential/energy argument with uniform control at a fixed accuracy;
  suggested angle=prove ℓ^p-energy decay at the rate n^{−β_p} per step up to a constant accuracy, then a local smoothing step that converts the energy bound into a sup-norm bound without a union bound.
- 2026-12-22 (02:52 PT): **SOLVED (preprint).** Z. He, "Pinned p-mean relaxation on finite graphs", version 1.0 (first published on 21 December 2026; unrefereed; 9 pp.), preprint WRS-P011775, https://worldresearchstate.com/research/papers/WRS-P011775/v/1/, formula (1), proves the conjecture for p > 2, with n the number of inner vertices, and determines the worst-case order in n and ε for every 1 < p < ∞ (large n, 0 < ε ≤ 1/2; for 1 < p < 2 the lower bound is Gan–Peres–Zuo, Theorem 4.8). Proof checked independently twice (`catalog/recheck/deep_check_N218_A.md`, `catalog/recheck/deep_check_N218_B.md`): no gap. It also answers Question 6.1 and the second part of Question 6.2 of Gan–Peres–Zuo in the negative. An independent proof by a different method, one day later, with further statements: sheet N218 and `paper/p-harmonic-relaxation-times`. Still open: explicit bounds of the right order for a given graph if p ≠ 2.

### P144-Q1: restricted versions of the homothety conjecture for bodies of flotation (symmetric planar global case)
- Statement: If an origin-symmetric planar convex body K satisfies K^D = λK for some D ∈ (0, 1/2) and λ > 0, with no closeness to the disc assumed, must K be an ellipse? Other restricted versions are non-symmetric K with D bounded away from 1/2, and higher dimensions.
- Status: STILL OPEN
- Evidence:
  - Alfonseca–Nazarov–Ryabogin–Stancu–Yaskin (ANRSY, P144), Rev. Un. Mat. Argentina 69 (2026) 93–108, DOI 10.33044/revuma.5089: yes for symmetric K near the disc, with D in a compact subset of (0, 1/2). There are non-symmetric non-elliptic solutions as D → 1/2.
  - Fish–Ryabogin–Sun–Yaskin (FRSY), arXiv:2610.10229 (Oct 2026):
    - in the plane, K_δ = λ(δ)K for every δ in an interval forces an ellipse, with no symmetry assumption;
    - for n ≥ 3, origin-symmetric smooth K with K_δ homothetic to K for all δ ∈ (δ₀, vol/2) is an ellipsoid.
  - Werner–Ye, "On the homothety conjecture", Indiana Univ. Math. J. 60 (2011) 1–20, Theorem 4.1 (Theorem 2 in arXiv:0911.0642): for every convex body K, with no smoothness assumption, there is δ(K) > 0 such that K_δ homothetic to K for a single δ < δ(K) forces an ellipsoid. Earlier: Schütt–Werner and Stancu (C²₊ boundary).
  - Zawalski, arXiv:2507.11850 (2025): related characterizations of ellipses.
  - V. Shaw (BIRS 26w5574 talk, UBC thesis 2026): a buoyancy version near the disc.
- Most recent confirmation of openness:
  - FRSY (Oct 2026): "The homothety conjecture, proposed by Schütt and Werner, says that if a convex body in R^n is homothetic to one of its convex bodies of flotation, then it is an ellipsoid. For partial results, the reader is referred to …"
  - Zawalski (2025): "The following open problem concerning floating bodies has been extensively studied in the literature".
- Best known results now: as above. The global symmetric planar case for a single D is open.
- Searches done (2026-12-06):
  - arXiv API: abs:"homothety conjecture" (3); abs:"floating body" AND abs:homothetic (1); abs:"bodies of flotation" (2).
  - OpenAlex: cites:W4406357177 (ANRSY, 4); full-text "homothety conjecture", 2024+ (12).
  - zbMATH "homothety conjecture flotation" (3).
  - Grepped the BIRS 26w5574 report and the sources of FRSY and Zawalski.
  - MathOverflow "homothety conjecture floating body" (0), "floating body" (6, including 507367 on Zindler curves, which is not relevant), "bodies of flotation" (0); MSE (0/22/0, irrelevant).
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium-low; key difficulty=a global, non-perturbative statement for a single D;
  suggested angle=for symmetric K, the rescaled K^D tends, as D → 1/2, to a multiple of the polar intersection body (Zawalski's limiting case), so the limit equation is the planar fifth Busemann–Petty problem. Its non-elliptic Radon-curve solutions may continue to symmetric counterexamples for D near 1/2, which ANRSY's local theorem does not exclude.
- 2026-12-22 (03:10 PT): credit on sheet N123 (a neighbouring question). T. de Groot, L. Price, "Analytic symmetric floating bodies", Hexagon 2610.00629v1 (29 October 2026, 11 pp.; unrefereed, statement read only): in every dimension n ≥ 3 origin-symmetric strictly convex bodies of revolution with real-analytic boundary, near the ball but not balls, that float in equilibrium in every orientation (the body of buoyancy is a ball).
- 2026-12-22 (16:50 PT): **SOLVED (unrefereed public proof).** A. Vázquez Velasco, "Every centrally symmetric planar body homothetic to one of its floating bodies is an ellipse", research draft of 14 December 2026 (commit af7a17066; https://github.com/aadrianvv/kiwi-math-slopdrop/blob/af7a17066e2aec48f0e4e1a80a6aaf4683909334/research/floating-homothety-higher/PLANAR-ALL.md; automated assistance disclosed by the author): K = −K convex in the plane, K_δ homothetic to K for one δ ∈ (0, |K|/2) ⇒ K is an ellipse; no smoothness, no closeness. Complete proof read line by line, independently, by two readers; both found it complete and correct (`catalog/recheck/deep_check_N123_A.md`, `catalog/recheck/deep_check_N123_B.md`). Later independent proofs by other methods: sheet N123 (21 December 2026). Other restricted versions, by the same author, all of 14 December 2026, unrefereed and not checked by us: n ≥ 3 with invariance under a product of orthogonal groups (commit 179835ddf); a threshold a_n such that homothety for one δ ≤ a_n|K| forces an ellipsoid, for all convex bodies (commit 4fb16175f); infinitely many smooth non-symmetric examples for every n ≥ 3 (commit 9fb352de9). See `catalog/recheck/sweep5_C.md`, Section 2.

### P144-Q2: a continuum of affinely inequivalent non-elliptic solutions
- Statement: For fixed odd l = 4k+1 ≥ 5, can the bifurcating solutions K_s (ρ_s = 1 + s·cos(lθ) + φ_s, s small) of K^D = λK be chosen to depend continuously on s, giving a continuum of pairwise affinely inequivalent convex bodies?
- Status: STILL OPEN
- Evidence:
  - ANRSY (2026) prove existence for each small s, and affine inequivalence when the s-values differ by a factor of at least 10. That gives countably many affine classes.
  - The 4 OpenAlex works citing ANRSY (FRSY 2610.10229, Zawalski 2507.11850, and two 2026 papers on triangular width and on infinitesimal homothetic conditions) do not address the continuum.
- Most recent confirmation of openness: ANRSY, p. 108: "It is reasonable to expect that we have actually obtained a continuous in s, continuum-sized family of pairwise affinely non-equivalent bodies here, but showing this rigorously goes well beyond the scope of this short paper, so we leave it to the interested reader."
- Best known results now: infinitely many (countably many proved) affine classes.
- Searches done (2026-12-06): the same as for P144-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=high; key difficulty=α(s) is chosen by an intermediate-value argument, so continuity of α(s) and of φ_{s,α} is not automatic;
  suggested angle=prove that the corrector φ_{s,α} depends continuously on (s, α). Then either use the crossing lemma (the zero set of the error E(s, α) on [s₁, s₂] × [α_l − η, α_l + η] contains a connected set joining s = s₁ to s = s₂), or use the implicit function theorem if ∂_α(E/s) ≈ μ_l′(α_l) ≠ 0. The ratio of the l-th Fourier coefficient to the 0-th is then a continuous affine invariant on a connected set, taking all values in an interval.
- 2026-12-22 (03:10 PT): credit on sheet N124 (a similar bifurcation for another equation): T. de Groot, L. Price, "Analytic symmetric floating bodies", Hexagon 2610.00629v1 (29 October 2026; unrefereed, statement read only), see P144-Q1.
- Our progress (verified, from `problems.yaml`): N124 — answered; see [sheet](problems/N124-a-continuum-of-affinely-inequivalent-non-ellipti/problem.pdf), `targets/flotation-continuum/AUDIT.md`.

### W001-Q1: The positivity set of a harmonic polynomial in R^3 is not polynomially small
- Statement: For every $d>0$, is there $c_d>0$ with $|\{x\in B:P(x)>0\}|\ge c_dN^{-d}$ for every harmonic polynomial $P$ on $\mathbb R^3$ of degree $N\ge1$ with $P(0)>0$ ($B$ the unit ball)?
- Status: SOLVED (preprint), since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (claimed solved by Zhehui Wang, arXiv:2609.11444, an unrefereed 2026 preprint that discloses AI assistance; same status as P034-Q4 in `openness/C2_nodal.md`)
- Evidence:
  - Zhehui Wang, "Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions", arXiv:2609.11444 (v1 10 Sep 2026, v2 22 Sep 2026; unrefereed; AI assistance disclosed).
    - Claimed theorem (Theorem 1.6 of v2): for $n\ge3$, $B=B(p,1)$, and nonzero harmonic $u$ on $B$ with $u(p)=0$ (the abstract states the hypothesis as harmonic on $4B$), $\mathcal H^n(\{u>0\}\cap\frac12B)\ge c(\log(1+\mathcal N))^{1-n}$, where $\mathcal N=\log_2(\sup_B|u|/\sup_{\frac12B}|u|)$; the order is claimed optimal.
  - Reduction to W001-Q1 (my remark):
    - If $P>0$ on $B(0,\frac18)$ there is nothing to prove.
    - Otherwise take a zero $p$ with $|p|<\frac18$. On every line through $p$, Chebyshev's inequality bounds the growth from radius $\frac1{16}$ to radius $\frac18$ by $T_N(2)\le(2+\sqrt3)^N$, so the doubling index on $B(p,\frac18)$ is at most $N\log_2(2+\sqrt3)$.
    - The claimed theorem, rescaled, then gives $|\{P>0\}\cap B|\ge c(\log N)^{-2}$, which is far stronger than $N^{-d}$.
    - The refereed "easy" bound of Nazarov–Polterovich–Sodin, $c\beta^{-(n-1)}$ (P034 §7.4), gives only $c N^{-2}$, i.e. $d=2$.
  - No work specific to harmonic polynomials was found.
- Most recent confirmation of openness: Nazarov–Polterovich–Sodin (Amer. J. Math. 2005, §7.4): "we believe that this estimate is very far from being sharp" (general harmonic functions). Nothing later is specific to polynomials.
- Best known results now:
  - refereed: $|\{P>0\}\cap B|\ge cN^{-2}$;
  - claimed (unrefereed, AI-assisted): $c(\log N)^{-2}$.
- Searches done (2026-12-06):
  - OpenAlex full text, 2006–2026:
    - "positivity set of a harmonic" → 0;
    - "set of positive values of a harmonic polynomial" → 0;
    - "volume of the positivity set" → 5 (free-boundary papers and Mangoubi's 2011 note on nodal sets; irrelevant);
    - "local asymmetry of the sign" → 3 (irrelevant);
    - "harmonic polynomial" → 5098 (too broad; not scanned).
  - arXiv API: all:"positivity set" AND all:harmonic → 3 (2609.11444; 2607.16444, a fractional Bernoulli problem; 1411.1203, physics).
  - arXiv web:
    - "positivity set" harmonic → 3 (the same three);
    - "local asymmetry" nodal → 2 (Mangoubi math/0703663; Nazarov–Polterovich–Sodin math/0402412);
    - "harmonic polynomial" "positive set" → 0.
  - Also the P034-Q4 block of `openness/C2_nodal.md` (55 citing works of P034 scanned there).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low (not to be attacked: claimed solved, UNCLEAR by policy); key difficulty=no argument-principle tools in dimension 3;
  suggested angle=none (policy).
- 2026-12-22, 02:39 PT: **SOLVED (preprint)**. Z. Wang, arXiv:2609.11444v2 (22 September 2026, unrefereed; automated assistance disclosed by the author), Theorem 1.6 with $n=3$, and the reduction above (a zero $p$ with $|p|<\frac12$; $\mathcal N<2N$) give $|\{P>0\}\cap B|\ge c(\log(1+2N))^{-2}$, so the answer is yes for every $d>0$. The complete proof was read line by line by two readers of this project, independently (`catalog/recheck/deep_check_N227_A.md`, `catalog/recheck/deep_check_N227_B.md`); one quoted estimate is used in a more general form than printed, and both reports repair this completely; no other gap. The priority is Wang's. This project has two later proofs (21 December 2026), one by the same scheme and one by a different method, and the exact order $(\log N)^{-2}$ (sheet N227; `targets/positivity-volume-analytic/AUDIT.md`). Nothing of the question remains open.

### W001-Q10: Joel Shapiro's question: [z^n] f(z)^n → 0 for self-maps of the disc (WAT conjecture, k = 0)
- Statement: For analytic $f:\mathbb D\to\overline{\mathbb D}$ that is not a rotation, does $\int_{\mathbb T}f(\zeta)^n\zeta^{-n}\,dm(\zeta)=[z^n]f^n$ tend to $0$? The page excludes only the identity, but other rotations are counterexamples.
- Status: STILL OPEN
- Evidence:
  - This is the main diagonal of the WAT conjecture (P044-Q1; `attributed/nazarov-shapiro-wat-conjecture.md`, status OPEN after a December 2026 recheck).
  - OpenAlex: 21 works cite Nazarov–Shapiro 2007 (W2134736558); none claims the conjecture or its $k=0$ case.
  - Partial results:
    - Cesàro convergence (Nazarov–Shapiro 2007, Thm 2.2; Shapiro, J. Math. Anal. Appl. 333 (2007), $(C,\alpha)$ for every $\alpha>0$);
    - Shayya, Proc. AMS 139 (2011) (diagonal means; a torus version);
    - Abi-Khuzam, arXiv:1909.06634 (decay estimates; higher-dimensional version).
  - Reformulation (mine, Lagrange–Good): if $f(0)\ne0$ and $z(w)$ solves $z=wf(z)$ near $0$, then $\sum_{n\ge0}w^n[z^n]f^n=wz'(w)/z(w)$. So $[z^n]f^n=n\,[w^n]\log(z(w)/w)$, and the question asks whether the Taylor coefficients of $\log(z(w)/w)$ are $o(1/n)$.
- Most recent confirmation of openness: Abi-Khuzam (arXiv:1909.06634, 2019) and Shayya (2011) state it as open; the December 2026 recheck in the attributed entry found nothing newer.
- Best known results now: true when $f(0)=0$, when $|f|<1$ a.e. on $\mathbb T$, when $C_f$ is compact, and for inner $f$ whose singular set has measure zero (P044). True in Cesàro mean for all non-rotations.
- Searches done (2026-12-06):
  - arXiv web:
    - "asymptotically Toeplitz" → 11 (1909.06634 is partial; the rest are unrelated operator-theory papers);
    - "WAT conjecture" → 0.
  - OpenAlex cites:W2134736558 → 21 (all titles scanned).
  - Also the attributed entry's December 2026 recheck.
- Attack assessment: precision=precise (after excluding all rotations); tractability in a 2-day intense effort=low; key difficulty=$f(0)\ne0$ with $|f|=1$ on a set of positive measure, which requires the pushforward of $\zeta^k\mathbf 1_E\,dm$ under $\bar\zeta f$ to have Fourier coefficients tending to $0$;
  suggested angle=saddle-point asymptotics of $[z^n]f^n$ via the Lagrange–Good form, for $f$ with angular derivatives on $\{|f|=1\}$.
- Our progress (verified, from `problems.yaml`): N228 — answered; see [sheet](problems/N228-joel-shapiro-s-question-z-n-f-z-n-0-for-self-map/problem.pdf), `targets/wat-conjecture/AUDIT.md`.

### W001-Q11: Does ∫ f ḡ = 0 hold for integrable f, g with disjoint spectra and |f||g| integrable?
- Statement: If $f,g\in L^1(\mathbb T)$, $|f||g|\in L^1(\mathbb T)$ and $\hat f(n)\hat g(n)=0$ for all $n$ (disjoint spectra), must $\int_{\mathbb T}f\bar g\,dm=0$?
- Status: STILL OPEN
- Evidence:
  - No work on this question was found (searches below). The "disjoint spectra" literature concerns other things: Boolean functions; almost unimodular systems on compact groups (arXiv:math/0406153); Pai–Rocha–Yu, "Woven weighted exponentials", arXiv:2608.14393 (2026), on products $pf$, $pg$ with disjoint spectra in weighted $L^2$.
  - Known cases (mine):
    - yes for $f\in L^p$, $g\in L^{p'}$, $1\le p\le\infty$ (Fejér means);
    - yes when a cut separates the spectra ($\operatorname{spec}f\subset[a,\infty)$, $\operatorname{spec}g\subset(-\infty,a)$). Then $f\bar g$ lies in the Smirnov class $N^+$ and in $L^1$, hence in $H^1$, and $\int f\bar g$ is its value at $0$, which vanishes.
    - yes for arithmetic separations such as even/odd spectra (symmetry).
  - A natural counterexample shape: $f=1/\bar g$ with $g,1/g\in L^1$ and $\operatorname{spec}g\cap(-\operatorname{spec}(1/g))=\emptyset$, so that $f\bar g\equiv1$.
- Most recent confirmation of openness: none (the question appears only on the page).
- Best known results now: the special cases above.
- Searches done (2026-12-06):
  - arXiv web:
    - "disjoint spectra" → 8 (Boolean functions; math/0406153; none relevant);
    - "disjoint spectrum" integrable → 0;
    - "disjoint Fourier supports" integrable product → 0.
  - MathOverflow:
    - "disjoint spectra" → 17 (homotopy theory etc.; irrelevant);
    - "disjoint Fourier support product integrable" → 0;
    - "disjoint spectra integrable product" → 0 (coordinator's list).
  - Math.SE "disjoint spectra integrable" → 0.
  - OpenAlex full text:
    - "disjoint spectra" (2000–2026) → 268 (first page scanned; irrelevant);
    - "functions with disjoint spectra" → 17 (Boolean functions);
    - "disjoint spectra" AND "integrable" AND "orthogonal" AND "Nazarov" → 2 (unrelated; coordinator's log item 42).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=for general $L^1$ pairs no summation method makes Parseval's identity work, and no cut separates the spectra;
  suggested angle=look for $g$ with $g,1/g\in L^1$ whose spectrum and the reflected spectrum of $1/g$ are disjoint (e.g. $g$ built from a lacunary or "interlaced" exponent $h$, $g=e^h$ times a correcting factor); otherwise try to prove it via Smirnov-class arguments after splitting the spectra into finitely many cuts.
- Our progress (verified, from `problems.yaml`): N229 — answered (disproved); see [sheet](problems/N229-does-f-0-hold-for-integrable-f-g-with-disjoint-s/problem.pdf), `targets/nazarov-q11/AUDIT.md`.

### W001-Q2: Dividing an equilateral triangle into n congruent (possibly disconnected) polygons
- Statement: Determine the set $S$ of $n$ for which a closed equilateral triangle is the union of $n$ pairwise congruent pieces with disjoint interiors, each piece a finite union of polygons (not necessarily connected).
- Status: STILL OPEN
- Evidence:
  - Math.SE 1838617, "Dividing an equilateral triangle into N equal (possibly non-connected) parts" (asked by Grigory M, 2016; question last edited 2021; answers up to 2025). It contains:
    - M. Patrakeev's 5-piece dissection with non-connected pieces, which gives $5k^2$ and $10k^2$;
    - P. Guzenko's 15 and 30 pieces (2020 answer);
    - dissections into $5k^2$ simply connected quadrilaterals for $k\ge6$ (from MathOverflow);
    - M. Reid's claimed, unpublished, dissection into $7k^2$ trapezoids for some $k$;
    - Laczkovich's and Beeson's congruent-triangle dissections.
    - The question for 7 pieces is unanswered.
  - M. A. Patrakeev, "Dissection of an equilateral triangle into five congruent open sets", Amer. Math. Monthly 124(6) (2017), 547, DOI 10.4169/amer.math.monthly.124.6.547.
  - G. Damásdi, blog post "Unusual tilings" (15 May 2025): "The natural question is if we can cut an equilateral triangle into n equal pieces for any n. The question is already open for n=7. I tried running a SAT solver to find solutions but no luck so far."
  - Results for triangular tiles only. These do not settle the question for polygons or disconnected pieces:
    - Laczkovich, "Tilings of triangles", Discrete Math. 140 (1995), Theorem 3.3: dissections into $|xy(x+2y)(y+2x)|k^2$ congruent triangles, with squarefree parts 5, 6, 10, 13, 14, 15, 21, 30, ….
    - Feng–Liu–Pan–Tian, arXiv:2405.11132 (2024): $n>3$ is a "tiling number" (the triangle can be cut into $nk^2$ congruent triangles for some $k$) iff one of the curves $\pm ny^2=x(x-1)(x+3)$ has positive rank.
    - Beeson, arXiv:1811.09723: no triangle can be cut into 7 or 11 congruent triangles.
    - Beeson, arXiv:1812.07014 (v4, Nov 2026; theorems formalized in a proof assistant): an equilateral triangle cannot be cut into a prime number $N>3$ of congruent triangles.
    - Beeson, arXiv:2607.19572 (2026): the same for isosceles triangles.
    - Beeson–Laczkovich–Zhang, arXiv:2604.03609 (2026): Erdős Problem 633.
- Most recent confirmation of openness:
  - Damásdi, 15 May 2025 ("already open for n=7");
  - Math.SE 1838617, where the latest answer (2 Aug 2025) only gives new 6-piece dissections.
- Best known results now:
  - $S\supseteq\{k^2,2k^2,3k^2,5k^2,6k^2,10k^2,15k^2,30k^2\}$, since $n\in S$ implies $nk^2\in S$.
  - For $n\le20$ the open values are 7, 11, 13, 14, 17, 19 (my tabulation of the known constructions).
  - No impossibility result is known for polygonal or disconnected pieces (written on 6 December 2026; for 5 convex pieces see the last line of this block). For triangular tiles, primes $N>3$ are impossible.
- Searches done (2026-12-06):
  - MathOverflow:
    - "equilateral triangle congruent" → 30;
    - "triangle into congruent pieces" → 30;
    - "dissect equilateral triangle" → 4;
    - "equilateral triangle 5 congruent" → 8;
    - "equilateral triangle quadrilaterals congruent" → 7;
    - "equilateral triangle 7 congruent" → 5;
    - "Michael Reid trapezoids" → 0.
  - Math.SE:
    - "equilateral triangle congruent parts" → 3;
    - "divide equilateral triangle into 7 congruent" → 1;
    - "triangle into congruent pieces" → 14.
  - arXiv web:
    - "equilateral triangle" congruent → 19;
    - "congruent pieces" triangle → 1 (1012.3106, unrelated).
  - WebSearch "Damásdi equilateral triangle congruent pieces "open for n=7" blog 2025" → 5 (the blog post).
  - Crossref author "Patrakeev" + "equilateral triangle congruent" → 1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=no invariant is known that excludes disconnected polygonal pieces, and computer searches (Damásdi's SAT solver) have found nothing for 7;
  suggested angle=exhaustive search for 7 pieces made of cells of a fine triangular grid, imposing the symmetry types allowed by a 7-fold count of corner angles.
- 2026-12-22 (00:36 PT): the question stays STILL OPEN; partial result of this project (sheet N230, `targets/tiling-square-classes/AUDIT.md`; hostile audit and blind reconstruction VALID): for every $n$ all but finitely many $nj^2$ are in $S$, with convex pieces, because every straight polyiamond with an odd number $m$ of cells tiles all large triangles of side $N$ with $m\mid N^2$ (conjecture of M. Reid, 2007). Added to the literature: J. Heo, M. Laczkovich, "Reptile trapezoids", Beitr. Algebra Geom. 66 (2025), 871–889 ("it is not known, e.g. if there are infinitely many nonsimilar reptile trapezoids other than the parallelograms"; now answered: yes); T. Sirgedas, Math.SE 2215781 (2021), row lengths modulo 7 as states of a search. Beeson, arXiv:2607.19572, was withdrawn on 24 September 2026.
- 2026-12-22 (03:10 PT): credits on sheet N230; the question stays STILL OPEN. (1) Z. He, "No equilateral triangle splits into five congruent convex pieces", version 1.0, 10 December 2026, 7 pp., DOI 10.5281/zenodo.25035492 (record removed; text WRS-P006018 on worldresearchstate.com), unrefereed: 5 congruent convex pieces are impossible; the finite computation was repeated with an independent exact program (`catalog/recheck/code_N230_five/`). The line "No impossibility result is known for polygonal … pieces" above is out of date; still no integer is known to lie outside S, and 7 is not touched. (2) Prime numbers of congruent triangles for some triangle: 2, 3 and p ≡ 1 mod 4; first public proof D. Paliy, 29 September 2026; independent proofs V. Bonfioli (DOI 10.5281/zenodo.23400433) and M. Beeson, G. Roşu (arXiv:2607.23453v4); all unrefereed.
- 2026-12-22 (11:48 PT): the question stays STILL OPEN; second partial result of this project (sheet N230, `targets/congruent-pieces-small-n/AUDIT.md`; hostile audits and blind reconstructions VALID). For *convex* pieces: at most four sides, for every number of pieces; impossible for $n=p$ and $n=2p$, $p\ge5$ prime; so $7,11,13,14,17,19$ are impossible with convex pieces, and for $n\le20$ only $15$ and $20$ are undecided for them. This does not decide $7\in S$, because pieces may be non-convex or disconnected; still no integer is known to lie outside $S$. Added to the literature: M. Laczkovich, Discrete Comput. Geom. 48 (2012), 330–372 (Theorem 3.3: all triangles that tile an equilateral triangle; Section 4: the additive function used in the proof); B. Bernheim, Th. Motzkin, Comment. Math. Helv. 22 (1949), 93–102, and P. Mahlo, 1908 (no triangle is a union of convex $k$-gons, $k\ge6$); P. Majer, comment of 3 May 2025 at MathOverflow 491729 (congruent $m$-gons, $m>4$: open then); Math.SE 5083351 (nine convex pentagons, not fewer). By-product, not about this question (`targets/odd-congruent-rectangle/AUDIT.md`): an odd number of congruent convex pieces of a rectangle are rectangles (Conjecture 1 and Question 2 of Rao, Ren and Wang, 2020).
- Our progress (verified, from `problems.yaml`): N230 — partial; see [sheet](problems/N230-dividing-an-equilateral-triangle-into-n-congruen/problem.pdf), `targets/tiling-square-classes/AUDIT.md`.

### W001-Q3: Almost periodicity at the centre from almost periodicity on the circle
- Statement: If $f_k\in A(\mathbb D)$ ($k\in\mathbb Z$) and $(f_k(z))_k$ is Bohr almost periodic for every $z\in\mathbb T$, must $(f_k(0))_k$ be almost periodic? The natural version adds $\sup_k\|f_k\|_\infty<\infty$.
- Status: STILL OPEN in its natural (uniformly bounded) form. The literal statement is refuted by a simple construction of the openness checker (not in the literature); recorded as project observation O5 in targets/mini-observations (audit pending).
- Evidence:
  - One-sided index ($k\ge0$): $f_k(z)=z^k$. Here $(z^k)_{k\ge0}$ is almost periodic for $|z|=1$, but $f_k(0)=\delta_{k0}$ is not.
  - Two-sided index, no uniform bound (my construction):
    - Take pairwise disjoint closed arcs $J_m\subset\mathbb T$ ($m\ge1$).
    - Take outer functions $\varphi_m=\exp(h_m+i\tilde h_m)$, where $h_m\in C^\infty(\mathbb T)$, $h_m=-m$ off $J_m$, $\int_{\mathbb T}h_m\,dm=0$ and $\tilde h_m(0)=0$. Then $\varphi_m\in A(\mathbb D)$, $\varphi_m(0)=1$, and $|\varphi_m|=e^{-m}$ on $\mathbb T\setminus J_m$.
    - Put $f_0=0$ and $f_k=\varphi_{\nu_2(k)+1}$ for $k\ne0$, where $\nu_2$ is the 2-adic valuation.
    - For $z\in\mathbb T$, $f_k(z)=\sum_m\varphi_m(z)\mathbf 1[k\equiv2^{m-1}\bmod2^m]$. This is a series of $2^m$-periodic sequences with $\sum_m|\varphi_m(z)|<\infty$, because $z$ lies in at most one $J_m$. So $(f_k(z))_k$ is limit-periodic, hence almost periodic.
    - But $f_k(0)=1-\delta_{k0}$, which is not almost periodic.
  - Bounded version, partial reduction (mine). Assume $|f_k|\le C$.
    - The Bohr coefficients $a_\lambda(z)=\lim_K(2K+1)^{-1}\sum_{|k|\le K}f_k(z)e^{-ik\lambda}$ ($z\in\mathbb T$) are boundary values of bounded analytic functions: the averages are uniformly bounded functions in $A(\mathbb D)$, and their Poisson integrals converge by dominated convergence.
    - Bessel's inequality $\sum_\lambda|a_\lambda(z)|^2\le C^2$ then shows that only countably many $\lambda$ (a set $\Lambda_0$) have $a_\lambda\not\equiv0$.
    - If the Bohr spectrum of $(f_k(z))_k$ lies in $\Lambda_0$ for a.e. $z$, then $z\mapsto(f_k(z))_k$ is a bounded, strongly measurable map into the separable space $AP_{\Lambda_0}(\mathbb Z)$; measurability follows from the countable norming set of coordinate functionals. Its Bochner integral is $(f_k(0))_k$, so the answer is yes.
    - Hence a bounded counterexample needs frequencies that depend on $z$, each frequency outside $\Lambda_0$ occurring only for a null set of $z$.
  - No literature found (searches below).
- Most recent confirmation of openness: none (no literature at all).
- Best known results now:
  - literal version false (above);
  - bounded version true when the boundary Bohr spectra lie a.e. in one countable set; otherwise unknown.
- Searches done (2026-12-06):
  - MathOverflow:
    - "almost periodic sequence analytic functions" → 0;
    - "almost periodic analytic disk boundary sequence" → 0;
    - "pointwise almost periodic" → 6 (irrelevant).
  - Math.SE, same three queries → 2, 0, 13 (irrelevant).
  - OpenAlex full text:
    - "almost periodic sequence of analytic functions" → 0 (run twice);
    - "sequence f_k(z) is almost periodic" → 0;
    - "pointwise almost periodic" → 108 (topological dynamics; irrelevant).
  - arXiv web:
    - "almost periodic" "analytic in the unit disk" → 0;
    - "almost periodic sequence" analytic disk → 0;
    - "almost periodic" sequence "unit circle" "pointwise" → 0.
- Attack assessment: precision=semi (literal version refuted; the bounded two-sided version is precise); tractability in a 2-day intense effort=medium; key difficulty=the boundary Bohr spectra may vary with $z$ and fill an uncountable set, so the Bochner-integral argument breaks down;
  suggested angle=look for a bounded counterexample in which the frequencies on $\mathbb T$ are given by a continuous function $\lambda(z)$ (e.g. through the arguments of finite Blaschke products), or prove a measurable-selection version of the reduction above.
- Our progress (verified, from `problems.yaml`): N231 — answered; see [sheet](problems/N231-almost-periodicity-at-the-centre-from-almost-per/problem.pdf), `targets/mini-observations/AUDIT.md`.

### W001-Q4: The Salem (Ingham) inequality in L^p, 0<p<2, for spectra with huge gaps
- Statement: For fixed $0<p<2$ and every $\varepsilon>0$, are there $\delta>0$ and $N_0$ such that $\int_J|f|^p\le\varepsilon\int_{\mathbb T}|f|^p$ for every $N\ge N_0$, every trigonometric polynomial $f$ whose frequencies are pairwise more than $N$ apart, and every arc $J$ with $|J|\le\delta$?
- Status: SOLVED
- Solution: A. Bonami and Sz. Gy. Révész, "Integral concentration of idempotent trigonometric polynomials with gaps", Amer. J. Math. 131 (2009), no. 4, 1065–1108, DOI 10.1353/ajm.0.0065, arXiv:0707.3023: Theorem 7, Propositions 9–10 and Remark 15 (arXiv v2 numbering). For 0<p<2, Proposition 10 (via Propositions 16, 19 and Lemma 17) gives, for every arc length, every gap N and every c<1, an idempotent polynomial with gaps >N that puts at least a fraction c of ∫|f|^p on an arc centred at 1/2; so every reading of the question (including the lower-bound one) has a negative answer.
- Correction (2026-12-06 10:17 PT): the earlier verdict STILL OPEN missed this paper; found by the project target `targets/salem-lp/` (constructor A and hostile audit, `targets/salem-lp/audit_hostile.md`).
- Evidence (earlier check):
  - "Salem inequality" is the Ingham-type inequality $\sum|c_k|^2\le\frac4{|J|}\int_J|f|^2$ for $\Delta$-separated frequencies and $|J|>4\pi/\Delta$ (Zygmund, *Trigonometric Series* I, Ch. V, Thm 9.1). MathOverflow 28295, "Salem Inequality" (2010), discusses only $p=2$.
  - No work on local $L^p$ versions with $p<2$ for separated spectra was found.
  - My remarks:
    - (a) $p=2$: true (Ingham, Salem).
    - (b) $p>2$: false. Take $m$ unimodular exponentials with frequencies $2jN+\xi_j$, with $\xi_j\in\{0,\dots,N-1\}$ random.
      - The peak at $0$ and the decaying peaks at $\pi k/N$ ($k$ small) carry $\gtrsim m^{p-1}/N$ of $\int|f|^p$.
      - The rest carries $O(m^{p/2})$ in expectation.
      - So for $m^{p/2-1}\gg N$ an arc of length $O(1/N)$ carries almost all the mass.
    - (c) Hadamard-lacunary spectra: true, by the Zygmund-type equivalence of $L^p$ norms on arcs of length $\gtrsim1/N$.
    - (d) Hölder plus the $L^2$ inequality: a counterexample must satisfy $\|f\|_p\le(C|J|/\varepsilon)^{1/p}\|f\|_2$. For $p<2$ single peaks carry negligible $L^p$ mass. A counterexample must therefore be flat on $J$ and peaky (small $L^p/L^2$ ratio) off $J$, with equal $L^2$ mass density, as Ingham's inequality forces.
- Most recent confirmation of openness: none (the question appears only on the page).
- Best known results now: $p=2$ (Ingham 1936; Salem); Hadamard-lacunary spectra. Nothing for general separated spectra with $p<2$.
- Searches done (2026-12-06):
  - arXiv web:
    - Ingham inequality "L^1" → 0;
    - Ingham "L^p" gaps → 0;
    - "spectral gaps" "L^p" arcs → 0;
    - "lacunary" "L^p" "small arc" → 0.
  - MathOverflow:
    - "Ingham inequality L^p" → 0;
    - "Salem inequality" → 3 (→ MO 28295);
    - "Ingham inequality p<2" → 0;
    - "lacunary L^p small interval" → 0.
  - OpenAlex full text:
    - "Salem inequality" → 8 (Littlewood–Salem inequality, uncertainty principles, Vandermonde matrices; irrelevant);
    - "Ingham inequality in L^p" → 0;
    - "L^p version of Ingham" → 0;
    - "Ingham-type inequalities in L^p" → 0.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=for $p<2$ the $L^p$ norm is not controlled by the coefficients, and one must rule out functions that are flat on one small arc and peaky elsewhere;
  suggested angle=try to build such an $f$ (flat on $J$, a sum of narrow peaks off $J$) for $p<1$ first; for a proof, try $p=1$ by $H^1$–BMO duality with a test function adapted to $J$.

### W001-Q5: Uniform Zygmund-type inequality for random sparse spectra, |A| = n^p, 1/2<p<1
- Statement: For $\frac12<p<1$ and a uniformly random $A_n\subset\{1,\dots,n\}$ with $\lfloor n^p\rfloor$ elements, is there $F>0$ independent of $n$ with the following property? With probability at least $0.99$, $\int_E|P|^2\ge F(|E|)\int_0^{2\pi}|P|^2$ for every trigonometric polynomial $P$ with spectrum in $A_n$ and every measurable $E\subset[0,2\pi]$.
- Status: STILL OPEN
- Evidence:
  - No work on this random model was found (searches below).
  - Case $p<\frac12$ (my remark): with high probability every nonzero difference of $A_n$ has at most $R(p)$ representations. Nazarov's Theorem 3.6 (P005: $C(E,\Lambda)=\exp\{B(\varepsilon,R(\Lambda))/\mu(E)^{2+\varepsilon}\}$) then gives a positive answer. Kovrizhkin (arXiv:math/0212129): "Moreover, Nazarov showed [9] that actually C(E,Λ) can be replaced with C(|E|,R)".
  - Case $\frac12<p<1$: the difference multiplicity is unbounded (about $n^{2p-1}$ on average).
    - $A_n$ is a $\Lambda(q)$ set for $q<2/p$ with constants independent of $n$ (Bourgain, Acta Math. 162 (1989)).
    - This handles $|E|$ close to $2\pi$, by Hölder: $\int_{E^c}|P|^2\le C|E^c|^{1-2/q}\|P\|_2^2$.
    - No estimate uniform in small $|E|$ is known for $\Lambda(q)$ sets. Whether $\Lambda(p)$ implies uniform estimates is P004-Q3, still open, as is the union of two Zygmund spectra, P005-Q3 (see `openness/E1_uncertainty.md`).
- Most recent confirmation of openness: indirect. The neighbouring deterministic questions P004-Q3 and P005-Q3 are still open (checked December 2026). Nothing specific to the random model was found.
- Best known results now: $p<\frac12$, positive answer with $F(x)=\exp(-B/x^{2+\varepsilon})$. For $\frac12<p<1$, only the case $|E|$ close to $2\pi$, from the uniform $\Lambda(q)$ property.
- Searches done (2026-12-06):
  - arXiv web:
    - "random sparse" uncertainty → 4 (irrelevant);
    - "sparse spectrum" random polynomials → 0;
    - "annihilating pair" random → 0.
  - OpenAlex full text, 2000–2026:
    - "random sparse spectrum" → 3 (irrelevant);
    - "polynomials with random spectrum" → 0;
    - "random subset of characters" → 10 (irrelevant);
    - "Turan lemma for random" → 0;
    - "uncertainty principle" + "random subset" + "trigonometric polynomial" + "Turan" → 1 (irrelevant).
  - Also the P004-Q3 and P005-Q3 searches in `openness/E1_uncertainty.md`.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=a uniform bound over all measurable $E$ of small measure, at densities where differences have unbounded multiplicity;
  suggested angle=iterate a Zygmund-type $|P|^2-\|P\|_2^2$ argument, using that the additive energy of a random set is nearly minimal (the multiplicities concentrate around $n^{2p-1}$).
- **Update 2026-12-22 (13:38 PT):** status unchanged, still open for every p in (1/2, 1). For polynomials with few terms the question is equivalent, except for one value of p, to a deterministic small-ball estimate (D_β) for Laurent polynomials on tori; if (D_β) fails for some β > 1−p, the question has a negative answer for this p. Unconditionally the inequality holds for polynomials with few terms and all E with μ(E) > 1 − 1/k, k = ⌊1/(1−p)⌋ + 1 (`targets/random-spectra-small-ball/AUDIT.md`). Searches of 22 December 2026 (web, arXiv, OpenAlex): no work on this random model for p > 1/2.
- Our progress (verified, from `problems.yaml`): N233 — partial; see [sheet](problems/N233-uniform-zygmund-type-inequality-for-random-spars/problem.pdf), `targets/random-sparse-zygmund/AUDIT.md`.

### W001-Q6: Turán's lemma with exponent B(|E|)n, B(0+)=0, when E has small measure
- Statement: Is there $B(x)\to0$ ($x\to0+$) and $\epsilon_n=o(n)$ with $\sup_{[0,1]\setminus E}|P|\ge e^{-B(|E|)n-\epsilon_n}\sup_{[0,1]}|P|$ for all $P(t)=\sum_{k=1}^nc_ke^{i\rho_kt}$ ($\rho_k\in\mathbb R$) and all measurable $E\subset[0,1]$ of small measure?
- Status: PARTIALLY SOLVED (re-check of 2026-12-20; was STILL OPEN)
- Evidence:
  - It is the sup-norm form of remark (i) at the end of Nazarov's 1995 preprint of P017: "I have no idea how to get the good estimate for arbitrary exponential polynomials and sets E close to the whole interval I" (P017 note in `openness/E1_uncertainty.md`).
  - Nazarov's Turán lemma (1993) gives only $B(x)=\log A+O(x)$. The sharp $A$ is itself open (P004-Q5). Friedland, arXiv:2606.24823 (2026), gives a modular proof of the measurable Turán–Nazarov inequality, without $B(0+)=0$.
  - Lower bound (my remark): $B(x)\ge2\sqrt x\,(1+o(1))$. Limits of exponential sums include algebraic polynomials of degree $n-1$. For $T_{n-1}(2t/(1-x)-1)$ with $E=[1-x,1]$ the ratio is $T_{n-1}(\frac{1+x}{1-x})\approx\frac12e^{2(n-1)\sqrt x}$.
  - Periodic analogue (my remark): for integer frequencies on $\mathbb T$, P017 with $q=2$ and Cauchy–Schwarz give $\sup_{\mathbb T}|p|\le\sqrt n\,e^{A(n-1)|\mathbb T\setminus E|}\sup_E|p|$, i.e. $B(x)=Ax$.
  - Borwein–Erdélyi's Remez-type inequalities for exponential sums concern real exponents and do not cover purely imaginary ones.
  - Interval case (re-check of 2026-12-20): R. Zhang, "Optimal Extrapolation Bounds for Sparse Fourier Sums", arXiv:2607.10501v2 (accepted at SODA 2027; AI assistance disclosed, author-verified), Theorem 1.1: |g(1+δ)| ≲ k e^{4k√δ} ‖g‖_{L²[−1,1]} for k-term sums with real frequencies, 0 ≤ δ ≤ 1. Mapping the longer component of I∖[a,a+η] onto [−1,1] gives, for E ⊂ [a,a+η], η ≤ 1/8, sup_I|P| ≤ Cn e^{9n√η} sup_{I∖E}|P|: yes for intervals E, with B(x) = 9√x and ε_n = log(Cn). General measurable E (e.g. many short intervals spread over I) is not covered.
- Most recent confirmation of openness (general E):
  - the 1995 preprint remark;
  - the P017 note in `openness/E1_uncertainty.md` (December 2026), which found no proof of the expected $e^{A(n-1)\sqrt\varepsilon}$ bound for complex coefficients.
- Best known results now: $2\sqrt x\,(1+o(1))\le B_{\rm opt}(x)\le\log A+O(x)$ for general $E$; $B(x)=O(\sqrt x)$ for intervals $E$ (Zhang 2026); $B(x)=Ax$ in the periodic setting.
- Searches done (2026-12-06):
  - arXiv web:
    - "Turan lemma" → 0;
    - "Turan's lemma" → 0;
    - "Turán's lemma" → 2 (1601.04850, 1301.6033; neither addresses this);
    - "Nazarov-Turan" → 0;
    - "Turan-Nazarov" → 1 (1312.6050, Brudnyi–Yomdin, norming sets);
    - "exponential polynomials" Remez → 3 (2610.31876; 2606.24823; 1312.6050);
    - "exponential sums" Remez inequality → 0.
  - MathOverflow "Turan lemma exponential sums" → 0 (coordinator's list).
  - Also the P004-Q5 and P017 searches in `openness/E1_uncertainty.md`.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=Nazarov's induction on the number of frequencies loses a constant factor per frequency, whatever the size of $E$;
  suggested angle=first prove $B(x)=O(\sqrt x)$ when $E$ is an end interval, then transfer the periodic bound $B(x)=Ax$ to the interval by local approximate periodization.
- **Update 2026-12-22 (00:40 PT):** yes also for exceptional sets that are unions of at most m intervals, m fixed: sup_I|P| ≤ 30n²e^(6√η·n) sup_(I∖E)|P| with η = 3(4|E|)^(1/m) ≤ 1/4 (an elementary deduction from Theorem 1 of Halász 1983; second check in `targets/halasz-gap-inequality/audit_hostile_A.md`, Section 8). Halász's theorem, applied at every point, also covers any number of equally spaced intervals; so "many short intervals spread over I" is not an open case as such. Better exponent for one interval, in print since 1988: L. Lorch, D. Russell (Varna 1987), 3.3·n√a in place of 6·n√a. General E stays open. Status unchanged: PARTIALLY SOLVED.
- **Update 2026-12-22 (01:41 PT):** yes, with a linear rate B(x) = Cx, for all measurable E ⊂ [2/5, 3/5]; more generally sup_I|P| ≤ Cn·e^(Cn|E|/|M|)·sup_(I∖E)|P| if E lies in an interval M ⊂ I and both components of I∖M have length at least 2|M|. This comes from a Turán inequality across a gap in the middle of an interval, |f(0)| ≤ Cn·e^(Cna)·max_(a≤|x|≤1)|f(x)| for sums of n exponentials with complex exponents, which Halász expected in 1983 (p. 260 of the paper quoted above); see `targets/halasz-gap-inequality/AUDIT.md`. The remark above that the inequalities of Borwein and Erdélyi do not cover imaginary exponents stands; for real exponents they have such a bound for the value at the centre and every measurable E (Math. Ann. 316 (2000), Theorem 2.1). General E stays open. Status unchanged: PARTIALLY SOLVED.
- **Update 2026-12-22 (06:30 PT):** yes, for all real frequencies, for unions E of at most m intervals with m|E| → 0 as |E| → 0; and yes, for all measurable E, if the spread Λ of the frequencies satisfies Λ|E|² = o(n) (`targets/turan-small-sets-3/AUDIT.md`). One function B for all real frequencies and all measurable E at once is still missing. Literature checked again: J. Yu, S. Huang, arXiv:2607.17505 (SIAM J. Control Optim. 2026), a fractal version with a constant that depends on the spread, does not concern small exceptional sets. Status unchanged: PARTIALLY SOLVED.
- Our progress (verified, from `problems.yaml`): N234 — partial; see [sheet](problems/N234-tur-n-s-lemma-with-exponent-b-e-n-b-0-0-when-e-h/problem.pdf), `targets/turan-small-sets/AUDIT.md`.

### W001-Q7: Uniform L^∞ bound for the forced constant-coefficient dyadic chain
- Statement: For $0\le f(t)\le1$ and $0\le u_j(0)\le1$, do the solutions of $u_0'=f-u_0u_1$, $u_j'=u_{j-1}^2-u_ju_{j+1}$ ($j\ge1$) satisfy $\sup_{j,t}u_j(t)\le C$ for an absolute constant $C$ (e.g. 100)?
- Status: STILL OPEN
- Evidence:
  - No work on the constant-coefficient chain (ratio $\lambda=1$) with bounded, infinite-energy data was found.
    - The dyadic-model literature treats $u_j'=\lambda^ju_{j-1}^2-\lambda^{j+1}u_ju_{j+1}$ (with forcing or viscosity) for $\lambda>1$. Examples: Katz–Pavlović; Kiselev–Zlatoš (arXiv:math/0507129); Cheskidov–Friedlander–Pavlović (arXiv:math/0610814, math/0610815, forced inviscid model); Barbato–Flandoli–Morandin (arXiv:0811.1689); Cheskidov–Zaya (arXiv:1310.7612).
    - Recent blow-up results concern other shell models (Palasek, arXiv:2605.13827).
  - Nazarov's note to Katz (`nets.tex`) proves bounds for the dissipative model only for large $A$; Tao (JAMS 2016) cites it as "an unpublished argument of Nazarov". Its remark singles out $A$ close to 1: "the $L^\infty$-norm is not quite the right thing to consider with respect to time because of the 'Gibbs effect'". W001-Q7 is the case $A=1$ without dissipation.
  - Basic facts (mine):
    - positivity is preserved;
    - $\frac d{dt}\sum u_j^2=2fu_0$ formally;
    - $u\equiv\sqrt c$ is the equilibrium for $f\equiv c$.
  - Numerics (mine; RK4 on chains truncated at 360–3200 levels, last 50–100 levels excluded; outputs in `data/pdf/W001/q7_*_out.txt`):
    - $f\equiv1$, $u(0)=0$: a front moves with speed 2 (front index $\approx2t$ up to $t=1400$). The overshoot at the front settles at 1.3274, and the overall supremum is 1.4007, reached in an early transient.
    - Switching $f$ off at $t=300$ leaves a slowly decaying pulse (maximum 1.11 at $t=1400$).
    - Square-wave forcings, feedback forcing and random initial data in $[0,1]$ (`q7_probe.py`) stayed at or below 1.4007.
    - 1,024 random switching forcings combined with random initial data (`q7_search.py`) never exceeded 1.4022.
- Most recent confirmation of openness: the page itself (2006–2010); no later mention found.
- Best known results now: only positivity and the energy identity; no uniform $\ell^\infty$ bound is known.
- Searches done (2026-12-06):
  - OpenAlex full text "energy-preserving chain" → 1 (irrelevant).
  - OpenAlex search "simple energy pump surface quasi-geostrophic equation" → checked Kiselev–Nazarov 2012 (a different model).
  - arXiv web:
    - "dyadic model" forced → 6;
    - "dyadic model" inviscid → 19;
    - "Katz-Pavlovic" → 4;
    - "Obukhov" "dyadic" → 4.
    - All concern $\lambda>1$ or other models.
  - MathOverflow "infinite chain u_j dyadic model bound" → 0 (coordinator's list).
  - OpenAlex (u_{j-1}^2 OR "dyadic model" OR Obukhov) AND Nazarov → 188 (coordinator's log item 42; mostly dyadic harmonic analysis).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=bounding the overshoot of moving fronts uniformly in time, under arbitrary switching forcing and infinite-energy data;
  suggested angle=analyse the speed-2 travelling wave for $f\equiv1$, then look for an invariant region of the form $u_j\le\Phi(u_{j-1},u_{j+1})$, or a weighted local energy that moves with the front.
- **Update 2026-12-22 (05:35 PT):** answered affirmatively by this project, with an absolute constant: $\sup_{j,t}u_j(t)\le C$ for every measurable $f$ with $0\le f\le1$ and all data in $[0,1]$ (two independent proofs; `targets/energy-chain-2/AUDIT.md`). The value 100 named by Nazarov is not proved; the constants of the proofs are astronomically large. No solution in the literature was found (searches of 22 December 2026: arXiv, DataCite with Zenodo, web). The method is a quantitative form of the theorem that one convex entropy suffices for a convex scalar conservation law (E. Yu. Panov, Math. Notes 55 (1994), 517–525; C. De Lellis, F. Otto, M. Westdickenberg, Quart. Appl. Math. 62 (2004), 687–700). Literature status unchanged: STILL OPEN.
- Our progress (verified, from `problems.yaml`): N235 — answered; see [sheet](problems/N235-uniform-l-bound-for-the-forced-constant-coeffici/problem.pdf), `targets/energy-chain-2/AUDIT.md`.

### W001-Q8: Is every F_σδ subset of the circle a set of convergence of a power series?
- Statement: Is every $F_{\sigma\delta}$ set $A\subset\mathbb T$ the set of convergence of some $\sum c_kz^k$ with $c_k\to0$?
- Status: SOLVED (negative, already before the page was written)
- Evidence:
  - T. W. Körner, "The behavior of power series on their circle of convergence", in *Banach Spaces, Harmonic Analysis, and Probability Theory* (Storrs 1980–81), Lecture Notes in Math. 995, 1983, pp. 56–94, DOI 10.1007/BFb0061888, zbMATH 0518.30005, Theorem 6.2. MathOverflow 49395 quotes it: "Theorem (Körner). There is a $G_\delta$ subset of $C$ that is not a set of convergence. (This is theorem 6.2 in the paper.)" Since $G_\delta\subset F_{\sigma\delta}$, the answer to Nazarov's question is no.
  - Own check (2026-12-22; the full texts of the two papers were not accessible): every dense $G_\delta$ set $G$ of measure zero is an example. If $\sum c_kz^k$ converged exactly on $G$, Baire's theorem would give an open arc $I$ and $M$ with $|S_n|\le M$ on $G\cap I$ for all $n$, hence on $I$. So the distribution $\sum c_ke^{ikt}$ is bounded on $I$; for smooth $\lambda$ with support in $I$ and $\lambda=1$ on an arc $J$, the Fourier series of $\lambda\sum c_ke^{ikt}$ converges almost everywhere (Carleson), and by Rajchman's localization ($c_k\to0$) so does $\sum c_ke^{ikt}$ on $J$. Then $G$ would have positive measure.
  - S. Yu. Lukashenko, "On sets of divergence and non-summability for trigonometric series", Vestnik Moskov. Univ. Ser. I Mat. Mekh. 1978, no. 2, 65–70, zbMATH 0386.42002. A 2013 comment on MathOverflow 49395 credits it with the same result: "there is a $G_\delta$-set which is not a set of convergence".
  - Background: Herzog–Piranian, Duke Math. J. 16 (1949), 529–534: $F_\sigma$ sets are sets of convergence (Thm 1), and sets of convergence are $F_{\sigma\delta}$ (Thm 4). Duke Math. J. 20 (1953), 41–54: some sets of convergence are not $F_\sigma$.
- Most recent confirmation of openness (for what remains): MathOverflow 49395 (answer by A. Caicedo, updated 2012–2013). It reports that Körner "didn't know of additional results". Still open: a characterization of sets of convergence, and Körner's question "Is every $G_{\delta\sigma}$ set of Lebesgue measure zero the complement of a set of convergence?"
- Best known results now: as above.
- Searches done (2026-12-06):
  - arXiv web:
    - "sets of convergence" "power series" → 6 (2509.02729 on random power series, others irrelevant);
    - "set of convergence" "Taylor series" → 1 (irrelevant);
    - "convergence sets" "power series" → 4 (several complex variables);
    - "F_{\sigma\delta}" "power series" → 0.
  - zbMATH API:
    - au:Lukashenko ti:divergence → 12 (→ 0386.42002);
    - au:Körner ti:"power series on their circle of convergence" → 1 (→ 0518.30005);
    - ti:"sets of convergence" ti:"power series" → 1 (1968, $B_0$-algebras; irrelevant).
  - WebSearch "Körner "behaviour of power series on their circle of convergence" set of convergence G_delta Lukashenko Herzog Piranian F_sigma" → 5 (→ MathOverflow 49395; Math.SE 3011200).
  - MathOverflow "set of convergence power series boundary" → 8 and "F sigma delta set of convergence" → 15 (coordinator's list).
  - OpenAlex (coordinator's log item 42) → 0 and 2.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a for the question as posed (solved); low for the remaining characterization problem; key difficulty=the class of sets of convergence is not determined by topology alone;
  suggested angle=Körner's null-set $G_{\delta\sigma}$ question, if anything.
- 2026-12-22 (12:08 PT): status unchanged. X. Lai, S. Liu, "Exact divergence sets of Fourier series", Hexagon preprint 2612.06057v1 (22 December 2026, 95 pp., unrefereed; statements of the introduction read, proofs not checked): for the Taylor series of functions of the disc algebra the divergence sets are characterized (Theorem D: the sets of measure zero with an "arc density condition"). For series with $c_k\to0$, the class of the question, there is no characterization, but a partial answer to Körner's question (Theorem B(iii)): every $G_\delta$ set of measure zero is the complement of the set of convergence of such a series; the text reports related earlier theorems of Zeller and Taikov (Section 1.6).

### W001-Q9: Weak (1,1) bound for the "fancy" maximal function sup_t Σ_k A(f_k, x, λ_k t)
- Statement: Is $|\{\sup_{t>0}\sum_kA(f_k,x,\lambda_kt)>y\}|\le\frac Cy\sum_k\|f_k\|_1$, with $C$ absolute, for all $\lambda_k>0$ and all $0\le f_k\in L^1(\mathbb R)$? Here $A(f,x,h)$ is the average of $f$ over $(x-h,x+h)$.
- Status: STILL OPEN
- Evidence:
  - No work found (searches below).
  - Easy cases and trivial bound (mine):
    - equal $\lambda_k$: the Hardy–Littlewood maximal function of $\sum f_k$;
    - equal $f_k$: a maximal function for dilates of one even kernel that decreases on $(0,\infty)$;
    - in general $M\le\sum_kM_{HL}f_k$, which with the Stein–N. Weiss lemma gives $C(1+\log K)$ for $K$ functions of equal mass.
  - Numerics (mine, `q9_probe.py`; output in `data/pdf/W001/q9_probe_out.txt`):
    - Point masses $f_k=\delta_{x_k}$ were tested; by approximation they are the extremal case.
    - Configurations: up to 160 masses, with $\lambda$ equal, random, proportional to $|x_k|$, or clustered, plus a hill-climbing search.
    - The ratio $y|\{M>y\}|/\sum\|f_k\|_1$ never exceeded 1.52 (attained with $\lambda_k\propto|x_k|$). For comparison, the sharp constant for the centred Hardy–Littlewood operator is about 1.5675 (Melas).
- Most recent confirmation of openness: the page itself (2006–2010).
- Best known results now: $O(1+\log K)$ in general; bounded in the special cases above.
- Searches done (2026-12-06):
  - OpenAlex full text "Fancy maximal function" → 0 (run twice).
  - arXiv web "maximal function" "weak type (1,1)" "sum" dilations → 0.
  - MathOverflow:
    - "fancy maximal function" → 0;
    - "maximal function weak type sum of averages different dilations" → 0.
  - Math.SE "maximal function sum of averages weak type (1,1) dilations" → 0.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=the common parameter $t$ couples intervals at $K$ different scales, so the usual Vitali selection is not directly available;
  suggested angle=reduce to point masses and prove a covering lemma for the families $\{(x_k-\lambda_kt,x_k+\lambda_kt)\}_k$ indexed by one $t$; or look for a counterexample with geometric $\lambda_k$ whose level sets overlap.
- Our progress (verified, from `problems.yaml`): N237 — answered (disproved); see [sheet](problems/N237-weak-1-1-bound-for-the-fancy-maximal-function-su/problem.pdf), `targets/nazarov-q9/AUDIT.md`.

