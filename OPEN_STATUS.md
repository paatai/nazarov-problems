# OPEN_STATUS — openness verification of every catalogued problem

Each candidate from [CATALOG.md](CATALOG.md) was checked against the later literature (citing works via OpenAlex,
OpenAlex full-text search, arXiv search, web search, MathOverflow, surveys) up to December 2026. Verdicts:
SOLVED (with citation), PARTIALLY SOLVED (what remains), STILL OPEN (searches done + most recent confirmation), UNCLEAR.
Compiled by `scripts/build_open_status.py` from `catalog/openness/*.md`.

Counts: STILL OPEN: 29, PARTIALLY SOLVED: 11, UNCLEAR: 12, SOLVED: 9 (total 61).

## Summary

| Problem | Short title | Status |
|---|---|---|
| P030-Q2 | Mutual (non-)implications between four weak-boundedness conditions | STILL OPEN |
| P034-Q1 | Remove the $\sqrt{\log\log\lambda}$ loss in the local asymmetry bound on smooth surfaces | STILL OPEN |
| P034-Q2 | Can the quasiconformal map in $F=\varphi\,(U\circ h)$ be chosen bi-Lipschitz with controlled differential? | STILL OPEN |
| P034-Q3 | At which scale does local quasisymmetry break? Can the $1/\log\lambda$ asymmetry occur at wavelength scale? | STILL OPEN |
| P034-Q6 | / P067-Q13 / P132-Q3: Yau's conjecture, upper bound (surfaces: via mean doubling; all dimensions) | STILL OPEN |
| P038-Q2 | Real-variable proof of the Beurling–Malliavin "energy" theorem | STILL OPEN |
| P040-Q1 | / P067-Q15: Improve $c(\varepsilon)\gtrsim\varepsilon^{15}$ in the exponential concentration of $N(f_n)/n^2$ | STILL OPEN |
| P040-Q2 | / P067-Q16: Variance $\sim bn^2$ and Gaussian fluctuations of $N(f_n)$ (Bogomolny–Schmit) | STILL OPEN |
| P045-Q1 | Does the set of respectable matrix functions have nonempty interior in L^p? | STILL OPEN |
| P052-Q1 | Exact rate of decay of \(\mathrm{Fav}(\mathcal K_n)\) | STILL OPEN |
| P053-Q1 | / P083-Q1 / P097-Q1 / P104-Q2 / P108-Q1 / P110-Q2 / P111-Q1: Mateu–Prat–Verdera conjecture for non-integer \(s\) | STILL OPEN |
| P057-Q1 | Structure of the Bernstein extremal entire function (Conjecture 7.1) | STILL OPEN |
| P057-Q2 | Closed form of the Bernstein constant μ(p) | STILL OPEN |
| P065-Q2 | Range of validity of Hypothesis Sph(p, d) | STILL OPEN |
| P067-Q14 | Sharp asymptotic upper bound for the number of nodal components of spherical harmonics | STILL OPEN |
| P067-Q18 | (Question 6.2): Mean number of large nodal components (diameter $\asymp n^{-\alpha}$) | STILL OPEN |
| P075-Q1 | / P092-Q1: Unboundedness of the \(s\)-Riesz transform of \(s\)-dimensional measures for non-integer \(s\in(1,d-1)\) | STILL OPEN |
| P082-Q2 | / P083-Q3 / P118-Q1: Maximum principle for Riesz transforms below codimension 1 | STILL OPEN |
| P086-Q1 | Rectifiability from a bounded \(n\)-Riesz transform in codimension > 1, non-AD-regular version | STILL OPEN |
| P091-Q1 | Flatness of AD-regular reflectionless measures for the \(n\)-Riesz transform (higher-dimensional Jaye–Nazarov scheme) | STILL OPEN |
| P094-Q1 | An AD-regular purely unrectifiable measure with bounded \(\bar z/z^2\) singular integral? | STILL OPEN |
| P097-Q2 | Measures in \(\mathbb C\) whose principal-value Cauchy transform vanishes a.e. on the measure | STILL OPEN |
| P104-Q3 | Growth at infinity of nonzero reflectionless measures for \(R^s\), \(1<s<d-1\) | STILL OPEN |
| P108-Q2 | Does boundedness of all homogeneous odd CZOs imply the Wolff energy bound? | STILL OPEN |
| P110-Q4 | Structure of \(\varphi\)-symmetric measures | STILL OPEN |
| P111-Q2 | Full description of reflectionless measures for \(R^s\), \(s\in(d-1,d)\), without the growth condition | STILL OPEN |
| P113-Q1 | Spectrum of uniform density zero for a function supported on a set of finite measure | STILL OPEN |
| P127-Q1 | Order of growth of $\operatorname{Var}N(f_n)$ (Bogomolny–Schmit: $n^{2\pm\epsilon}$) | STILL OPEN |
| P132-Q1 | Is the boundary doubling index uniformly bounded in Lipschitz domains? | STILL OPEN |
| P049-Q1 | Multidimensional curvature-type criterion for \(L^2\)-boundedness of Riesz transforms | PARTIALLY SOLVED |
| P062-Q1 | Radial L^p multiplier characterization for all d ≥ 2, 1 < p < 2d/(d+1) | PARTIALLY SOLVED |
| P065-Q1 | Cone Bochner–Riesz conjecture (a) and its weak-type endpoint (b) | PARTIALLY SOLVED |
| P085-Q1 | Hofmann's local Tb problem without buffering, super-duality range | PARTIALLY SOLVED |
| P092-Q2 | / P104-Q1: Classification of reflectionless measures for the \(s\)-Riesz transform | PARTIALLY SOLVED |
| P100-Q1 | Is the nodal domain containing the origin a.s. of finite volume? Tails of $\operatorname{vol}(G_0)$ | PARTIALLY SOLVED |
| P100-Q2 | Variance of the total number of nodal components for tame ensembles on manifolds | PARTIALLY SOLVED |
| P100-Q3 | Exponential concentration of the number of nodal components | PARTIALLY SOLVED |
| P129-Q1 | Lebesgue constants of Leja points in the complex plane | PARTIALLY SOLVED |
| P132-Q2 | Boundary uniqueness conjecture (Lin) for harmonic functions in Lipschitz domains | PARTIALLY SOLVED |
| P138-Q1 | Schwartz-convergent interpolation formula for supercritical pairs | PARTIALLY SOLVED |
| P028-Q1 | Jacobi counterpart of Simon's higher-order Szegő conjecture via ⟨A(J₀)dj, dj⟩ | UNCLEAR |
| P034-Q4 | Optimal lower bound for $\operatorname{Vol}\{u>0\}$ in terms of doubling for harmonic functions, $n\ge3$ (and asymmetry of eigenfunctions in dimension $\ge3$) | UNCLEAR |
| P038-Q1 | Common approach to BM1 (positive majorants) and BM2 (majorants vanishing on Λ) | UNCLEAR |
| P048-Q1 | Erdős–Herzog–Piranian lemniscate conjecture | UNCLEAR |
| P052-Q3 | Beating the \(n^{-1/4}\) barrier for the upper bound | UNCLEAR |
| P062-Q2 | Sogge's local smoothing conjecture | UNCLEAR |
| P067-Q19 | Nodal components of high-energy eigenfunctions on a perturbed sphere | UNCLEAR |
| P069-Q3 | A direct proof that \(A_2\) implies Helson–Szegő | UNCLEAR |
| P082-Q1 | / P110-Q1: David–Semmes problem in codimension > 1 (AD-regular case) | UNCLEAR |
| P110-Q3 | Direct proof of the implications between square-function and SIO boundedness | UNCLEAR |
| P128-Q1 | Landis' conjecture (sharp exponential form) for real potentials in the plane | UNCLEAR |
| P128-Q2 | Landis' conjecture for real potentials in dimensions $n\ge3$ | UNCLEAR |
| P030-Q1 | Principal values for general CZOs on nonhomogeneous spaces | SOLVED |
| P034-Q5 | Sharp exponent $k$ in the local Courant (Donnelly–Fefferman) volume bound | SOLVED |
| P048-Q2 | Error term below n^{1/2} in /L/ ≤ 2n + O(n^{7/8}) | SOLVED |
| P052-Q2 | Does \(\mathrm{Fav}(\mathcal K_n)\) decay like \(n^{-1}\)? | SOLVED |
| P067-Q17 | (Question 6.1): Upper excursion sets $\{f_n>\varepsilon\}$ have no macroscopic components | SOLVED |
| P069-Q1 | Is the pivotal condition necessary for two-weight boundedness of the Hilbert transform? | SOLVED |
| P069-Q2 | Two-weight T1 theorem for the Hilbert transform with no extra assumptions | SOLVED |
| P083-Q2 | Power-type instead of logarithmic dependence on the number of large-density scales | SOLVED |
| P108-Q3 | Integer-dimensional analogue: is the Girela-Sarrión \(\beta\)-condition necessary? | SOLVED |

## Details

### P028-Q1: Jacobi counterpart of Simon's higher-order Szegő conjecture via ⟨A(J₀)dj, dj⟩
- Statement: For two-sided Jacobi matrices J = J₀ + dJ (J₀ = S + S*) and a nonnegative polynomial A, characterize the finiteness of the generalized (NPVY / Killip–Simon type) sum-rule functional by the quadratic condition ⟨A(J₀)dj, dj⟩ < ∞ together with suitable ℓ^p conditions on dj. This would be a Jacobi analogue of Simon's conjecture for OPUC.
- Status: UNCLEAR. The question is vague, and the OPUC conjecture it imitates is false in general. No Jacobi-matrix characterization of this quadratic-form type has been found.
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
- Most recent confirmation of openness: none beyond the source paper (NTV, IMRN 1997); no 2023–2026 paper mentions the question.
- Best known results now: none specific.
- Searches done: OpenAlex citing P030 (368, titles keyword-filtered for "weak boundedness"); OpenAlex full text "weak boundedness property" (189, first 100 titles scanned, nothing relevant); WebSearch "weak boundedness property cubes balls non-doubling measure counterexample Calderón–Zygmund" (nothing relevant); 2026-12-06.
- Attack assessment: precision=precise; tractability=medium; key difficulty=little interest, and possibly folklore; suggested angle=build non-doubling measures concentrated near cube faces versus spheres to separate the cube and ball conditions.

### P034-Q1: Remove the $\sqrt{\log\log\lambda}$ loss in the local asymmetry bound on smooth surfaces
- Statement: On a closed smooth surface $(S,g)$, is there $a=a(g)>0$ such that for all $\lambda\ge3$, every eigenfunction $f_\lambda$ and every metric disc $D$ with $\{f_\lambda>0\}\cap\frac12D\ne\varnothing$, $\operatorname{Area}(\{f_\lambda>0\}\cap D)\ge a\operatorname{Area}(D)/\log\lambda$? (Equivalently, $\operatorname{Area}\{F>0\}\ge c/\log\beta^*(F)$ for $\Delta F+qF=0$ in $\mathbb D$ with $\|q\|_\infty<\varepsilon_0$ and $F(0)=0$.)
- Status: STILL OPEN
- Evidence: NPS (Amer. J. Math. 127 (2005)), Thm 1.1, gives $a/(\log\lambda\sqrt{\log\log\lambda})$ at all scales, and the optimal $a/\log\lambda$ for radii $<(\lambda\log\log\lambda)^{-1/2}$. Their Thm 1.2 shows that $1/\log\lambda$ cannot be improved on $\mathbb S^2$. None of the 55 citing works removes the double logarithm. Logunov–Malinnikova (arXiv:1908.01639) attribute it to the method: "The extra factor of log log λ is the price payed for using quasiconformal mappings." A forthcoming Logunov–Nazarov paper, cited as "To appear" by Muirhead–Wigman, extends Donnelly–Fefferman's quasi-symmetry to smooth closed surfaces. That result is for a fixed radius, a different statement. Muirhead–Wigman (arXiv:2604.22567) treat random eigenfunctions only.
- Most recent confirmation of openness: Muirhead & Wigman, "Sign-balance of random Laplace eigenfunctions", arXiv:2604.22567 v2 (21 May 2026): "For d=2, Nazarov-Sodin-Polterovich posed the question at what scales the quasi-symmetry persists, and proved […] ≥ a/(log λ_j · √(log log λ_j)) […] The lower bound […] is sharp up to the factor √(log log λ_j)".
- Best known results now: $\ge a/(\log\lambda\sqrt{\log\log\lambda})$ at every scale; $\ge a/\log\lambda$ for $r<(\lambda\log\log\lambda)^{-1/2}$; examples on $\mathbb S^2$ with ratio $\le C/\log\lambda$, but only on very rapidly shrinking discs. At a fixed radius $r$ the ratio is $\ge\mathrm{const}(r)$: Donnelly–Fefferman with Nadirashvili for real-analytic metrics; Logunov–Nazarov (to appear) for smooth metrics.
- Searches done: P034 citing works (OpenAlex, 55, all scanned); arXiv API `all:"local asymmetry" AND all:eigenfunctions` 2, `all:quasisymmetry AND all:eigenfunctions` 0, `all:"quasi-symmetry" AND all:eigenfunctions` 0, `au:Logunov` 51, `au:Logunov AND au:Nazarov` 2; zbMATH "local asymmetry eigenfunctions" 3; OpenAlex full-text "local asymmetry" 970 (noise); WebSearch "Nazarov Polterovich Sodin local asymmetry eigenfunctions 'log log' factor removed" (5, nothing new). All on Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the loss comes from the Hölder and area distortion of the $K$-quasiconformal map ($K=1+O(\|q\|)$), accumulated over $\sim\log\log\lambda$ scales, so a proof must avoid quasiconformal maps or settle Q2;
  suggested angle=a direct argument-principle or harmonic-measure proof for Schrödinger solutions at the intermediate scales $(\lambda\log\log\lambda)^{-1/2}<r<1$. Caution: Kukavica–Xu (arXiv:2611.33801, unrefereed) claim that the analogous quasiconformal $\sqrt{\log}$ loss in the planar Landis problem is genuine.

### P034-Q2: Can the quasiconformal map in $F=\varphi\,(U\circ h)$ be chosen bi-Lipschitz with controlled differential?
- Statement: For $\Delta F+qF=0$ in $\mathbb D$ with smooth $q$, $\|q\|_\infty<\varepsilon_0$, can one always factor $F=\varphi\cdot(U\circ h)$, with $U$ harmonic, $\varphi>0$ solving the same equation, and $h$ a homeomorphism of $\mathbb D$ satisfying $\|dh\|_\infty,\|dh^{-1}\|_\infty\le C(\|q\|)$ independent of $F$?
- Status: STILL OPEN
- Evidence: No paper found that studies a $C^1$ or bi-Lipschitz version. All follow-ups still use the $K$-quasiconformal factorization with $K\le1+c\|q\|$, for example LMNN's Landis paper (Invent. Math. 241 (2025)) and the Logunov–Malinnikova review. NPS note that a positive answer "would immediately remove the double logarithm", so it would also settle Q1.
- Most recent confirmation of openness: no explicit 2023–2026 statement found. Indirect: Muirhead–Wigman 2026 (quoted in Q1) still state the $\sqrt{\log\log\lambda}$ gap, which a positive answer would close.
- Best known results now: only a $K$-quasiconformal $h$ with $K\le1+c\|q\|$; such $h$ is $1/K$-Hölder (Mori) and distorts area by at most a power $1/K$ (Astala).
- Searches done: P034 citing works (55); arXiv queries as in Q1; WebSearch "Schrödinger equation small potential factorization harmonic function quasiconformal homeomorphism bi-Lipschitz 'controlled differential' Nazarov Polterovich Sodin" (5, all irrelevant). Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium; key difficulty=the Beltrami coefficient $\mu=m\,\overline{\partial_z u}/\partial_z u$ (with $m$ small and smooth, $u=F/\varphi$) is discontinuous at every critical point, and with many clustered critical points the distortions could accumulate;
  suggested angle=(my own observation) near a critical point of order $k$, $\mu\approx m\,e^{-2ik\theta}$ has negative winding. The Beurling transform maps $e^{-2ik\theta}$ to a bounded function, so each critical point is Lipschitz-friendly at first order (unlike the radial stretch $z|z|^{\alpha}$, whose $\mu\propto z/\bar z$ has positive winding). Try a Neumann-series proof that $h_z\in L^\infty$, or a cluster of zeros of $\partial_z u$ that defeats it.

### P034-Q3: At which scale does local quasisymmetry break? Can the $1/\log\lambda$ asymmetry occur at wavelength scale?
- Statement: On the round $\mathbb S^2$, find the slowest decay of $r_i\to0$ for which there are spherical harmonics $f_i$ ($\lambda_i\to\infty$) and discs $D_i$ of radius $r_i$, centred at zeros of $f_i$, with $\operatorname{Area}(\{f_i>0\}\cap D_i)\le C\operatorname{Area}(D_i)/\log\lambda_i$. In particular, is $r_i\asymp\lambda_i^{-1/2}$ possible?
- Status: STILL OPEN
- Evidence: NPS build their examples on very rapidly shrinking $r_i$. At a fixed radius the ratio is $\ge\mathrm{const}(r)$ (real-analytic case). NPS Thm 3.1: at wavelength scale, a ratio $\le C/\log\lambda$ forces the rescaled doubling exponent to be $\ge\lambda^{c/\sqrt{\log\log\lambda}}$. That is compatible with the Donnelly–Fefferman bound $\le a\sqrt\lambda$, so no obstruction is known. Muirhead–Wigman 2026 show that random eigenfunctions are sign-balanced, which is typical rather than extremal behaviour. No construction or obstruction was found in the 55 citing works or the searches.
- Most recent confirmation of openness: Muirhead & Wigman, arXiv:2604.22567 v2 (May 2026): "Nazarov-Sodin-Polterovich posed the question at what scales the quasi-symmetry persists".
- Best known results now: ratio $\le C/\log\lambda_i$ achieved only at super-fast-decaying scales; lower bounds as in Q1.
- Searches done: as in Q1, plus zbMATH "local asymmetry eigenfunctions" 3 (Dec 6, 2026).
- Attack assessment: precision=semi (the wavelength-scale yes/no question is precise); tractability in a 2-day intense effort=medium-low; key difficulty=at $r\asymp\lambda^{-1/2}$ the Bessel modes $J_m(\sqrt\lambda r)e^{im\theta}$ differ from $r^me^{im\theta}$ by $O(1)$ for small $m$, so the NPS $\exp(\exp z)$ sign pattern must survive this distortion;
  suggested angle=the NPS harmonic examples need doubling $\beta\approx\lambda^{c}$, which is allowed since $\beta\lesssim\sqrt\lambda$. Transplant them with $\beta=\lambda^{1/4}$ by Bessel expansion at radius $K/\sqrt\lambda$ ($K$ large and fixed), then check numerically whether the ratio stays $\lesssim1/\log\lambda$.

### P034-Q4: Optimal lower bound for $\operatorname{Vol}\{u>0\}$ in terms of doubling for harmonic functions, $n\ge3$ (and asymmetry of eigenfunctions in dimension $\ge3$)
- Statement: For $n\ge3$, find the order of $\Phi_n(\beta)=\inf\{\operatorname{Vol}(\{u>0\}\cap\mathbb B):u$ harmonic in $\mathbb B\subset\mathbb R^n$, $u(0)=0$, $\beta(\mathbb B,u)\le\beta\}$. Is it $\gtrsim1/\log\beta$, or at least $\beta^{-o(1)}$? The entry also asks for the eigenfunction counterpart in higher dimensions.
- Status: UNCLEAR (claimed solved in an unrefereed Sep 2026 preprint)
- Evidence: Zhehui Wang, "Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions", arXiv:2609.11444 v2 (22 Sep 2026). The paper discloses AI assistance ("principally an AI tool"); the author states he verified all proofs. Claimed result: for $n\ge3$, every nonzero harmonic $u$ on $4B$ with $u(p)=0$ satisfies $\mathcal H^n(\{u>0\}\cap\frac12B)\ge c(\log(1+\mathcal N))^{1-n}$, where $\mathcal N=\log_2(\sup_B|u|/\sup_{B/2}|u|)$, and this order is attained. After rescaling and using monotonicity of the doubling index, this gives $\Phi_n(\beta)\asymp_n(\log\beta)^{1-n}$. That would confirm NPS's belief that $\beta^{-(n-1)}$ is far from sharp, but the answer is not $1/\log\beta$ when $n\ge3$. The same paper proves nodal volume $\ge c\mathcal N-C$, which is Conjecture 1.3 of Logunov–Priya–Sartori (CPAM 2024, arXiv:2303.07165). Greilhuber, Logunov and Sodin are thanked for pointing out the positivity-set extension. No citing works, zbMATH review or independent check found. The eigenfunction counterpart in dimension $\ge3$ is not addressed (reference bound: Mangoubi, Comm. PDE 33 (2008), ratio $\gtrsim\lambda^{-(n-1)/2}$).
- Most recent confirmation of openness: before Wang, NPS §7.4 ("we believe that this estimate is very far from being sharp"); no 2023–2026 statement of openness found. The eigenfunction version is open by default (nothing found).
- Best known results now: claimed $\Phi_n(\beta)\asymp(\log\beta)^{1-n}$ (Wang 2026); refereed $\Phi_n(\beta)\gtrsim\beta^{-(n-1)}$ (Carleman-type, NPS); eigenfunctions in dimension $n\ge3$: ratio $\gtrsim\lambda^{-(n-1)/2}$ (Mangoubi 2008).
- Searches done: P034 citing works (55); arXiv `ti:"volume of a local nodal domain"` 1; zbMATH "local asymmetry eigenfunctions" 3; WebSearch "harmonic function positivity set volume doubling index higher dimensions Nazarov Polterovich Sodin question answered" (5, found Wang); arXiv listing and TeX source of 2609.11444 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (as a verification task); key difficulty=checking the frequency-layer argument of a 43-page AI-assisted preprint;
  suggested angle=verify Wang's positivity-set theorem (frequency layers plus the Donnelly–Fefferman small-cube estimate). Then pose and attack the eigenfunction analogue: is the ratio $\gtrsim(\log\lambda)^{1-n}$ on smooth $n$-manifolds?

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
- Status: STILL OPEN
- Evidence: The lower bound $c\sqrt\lambda$ holds for smooth metrics (Logunov, Ann. Math. 187 (2018) 241–262). Upper bounds:
  - general $n$: $C\lambda^{\alpha(n)}$ with an unspecified $\alpha(n)>1/2$ (Logunov, Ann. Math. 187 (2018) 221–239);
  - surfaces: $C\lambda^{3/4-\beta}$ with small $\beta>0$ (Logunov–Malinnikova, arXiv:1605.02595, Oper. Theory Adv. Appl. 261 (2018)), improving the classical $C\lambda^{3/4}$ (Donnelly–Fefferman 1990, Dong 1992);
  - real-analytic metrics: sharp (Donnelly–Fefferman, Invent. Math. 93 (1988)).
  
  Sharp upper bounds are known only for Dirichlet eigenfunctions of flat domains: $C^1$ and small-constant Lipschitz domains (LMNN, GAFA 31 (2021) = P132), quasiconvex Lipschitz domains (Zhu–Zhuge, Adv. Math. 2026, DOI 10.1016/j.aim.2026.111150) and polytopes (Cai–Zhuge, arXiv:2403.00279). For Gevrey and Denjoy–Carleman metrics only $C\lambda^{p_s/2}$ with $p_s\in(1,s)$ is known (Hezari, CMP 2023, DOI 10.1007/s00220-023-04853-z; Linfeng Li, arXiv:2611.37097, Nov 2026). Roy-Fortin (Anal. PDE 8 (2015), arXiv:1408.7101) proved the two-sided comparison between nodal length and mean growth exponent on surfaces, which justifies the P034-Q6 reformulation. The Steklov analogue on surfaces was recently claimed (Xie–Zhang, arXiv:2610.28391, Oct 2026), but it is a different problem.
- Most recent confirmation of openness: Zhehui Wang, arXiv:2609.11444 v2 (Sep 2026): "The upper bound direction of Yau's conjecture remains open". Kenig–Zhao, La Matematica (Apr 2026), DOI 10.1007/s44007-026-00218-9: "Lower bound: c₁√λ, upper bound: λ^c (Logunov)".
- Best known results now: $C\lambda^{\alpha(n)}$ in general; $C\lambda^{3/4-\beta}$ on surfaces; sharp $C\sqrt\lambda$ for real-analytic metrics and for Dirichlet eigenfunctions in $C^1$, quasiconvex or polytope domains.
- Searches done: zbMATH "Yau conjecture nodal set" 12; arXiv `all:"Yau" AND all:"nodal" AND all:"upper bound"` 5 (newest is Xie–Zhang, Steklov); citing works of P034 (55), P067 (38), P132 (36); OpenAlex search "nodal sets Laplace eigenfunctions Gevrey class metrics upper bound" (top 4 read). Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=a famous problem that needs uniform control of the doubling index at wavelength scale for smooth metrics;
  suggested angle=none for a 2-day effort. The most concrete formulation is $B_1(\lambda)=O(1)$ on surfaces.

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

### P038-Q2: Real-variable proof of the Beurling–Malliavin "energy" theorem
- Statement: Using the real-variable (Hilbert-transform) method of Havin–Mashreghi–Nazarov, prove that if Ω ∈ L¹(dP) and the Dirichlet-type energy E(Ω/x) < ∞, then for every σ > 0 there is a nonzero f ∈ L² with |f| ≤ e^{−Ω} and spec f ⊂ [0, σ].
- Status: STILL OPEN.
- Evidence:
  - No elementary or real-variable proof of the energy theorem has been found.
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

### P040-Q1 / P067-Q15: Improve $c(\varepsilon)\gtrsim\varepsilon^{15}$ in the exponential concentration of $N(f_n)/n^2$
- Statement: In $\mathbb P\{|N(f_n)/n^2-a|>\varepsilon\}\le C(\varepsilon)e^{-c(\varepsilon)n}$ for Gaussian spherical harmonics of degree $n$ (Nazarov–Sodin, Amer. J. Math. 131 (2009)), prove $c(\varepsilon)\ge c_0\varepsilon^{p}$ for some $p<15$. The best $p$ is unknown.
- Status: STILL OPEN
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

### P048-Q1: Erdős–Herzog–Piranian lemniscate conjecture
- Statement: For every n ≥ 1 and every monic polynomial p of degree n, is length{|p| = 1} ≤ length{|zⁿ − 1| = 1} = 2^{1/n}B(1/2, 1/(2n)) = 2n + 4 log 2 + O(1/n)?
- Status: UNCLEAR. A solution in every degree is claimed in unrefereed 2026 work. Rigorously, the conjecture is settled for all sufficiently large n (Tao) and for n ≤ 2; n = 3 is covered by a preprint.
- Evidence:
  - T. Tao, "The maximal length of the Erdős–Herzog–Piranian lemniscate in high degree", arXiv:2512.12455 (v1 13 Dec 2025, v2 22 Dec 2025; cited as J. Anal. Math., to appear). Theorem 1.1(iv): for all sufficiently large n, ℓ(∂E₁(p)) ≤ ℓ(∂E₁(p₀)), with equality iff p = (z−z₀)ⁿ − e^{iθ}.
  - Tao's remark: "All implied constants in our arguments are effectively computable… reduces to checking the conjecture for an explicitly bounded number of n, although we have made no attempt to optimize this bound."
  - n = 2: Eremenko–Hayman, Michigan Math. J. 46 (1999).
  - n = 3: B. E. Dahlke, "The cubic Erdős–Herzog–Piranian lemniscate inequality", Zenodo 2026, doi:10.5281/zenodo.20318611 (preprint).
  - All n: Teng Zhang, "A proof of the Erdős–Herzog–Piranian lemniscate conjecture", arXiv:2611.12830 (9 Nov 2026, 63 pp., unrefereed). Theorem 1.3: the conjecture holds in every degree, with equality iff p = (z−z₀)ⁿ − e^{iθ}.
    - Method: Möbius variations of critical values plus inverse-branch estimates.
    - Uniform estimates for n ≥ 256; rigorous rational/interval computer arithmetic for 4 ≤ n ≤ 255 (code: a public code repository zhangteng2000/ehp-lemniscate-verification-20261108); n = 3 via Dahlke.
- Most recent confirmation of openness: the claim is not yet accepted.
  - erdosproblems.com/114 (fetched 2026-12-06) still credits only Tao's large-n theorem and lists "Proof claims (1)".
  - isitsolved.com audit iis:2612.00763 (an unreviewed audit by an AI agent with S. Keerthan) reports a Lean 4 formalization at commit f40d41fa with 0 `sorry`. The curator PR teorth/erdosproblems#562 is still open.
  - postcutoff.com (15 Nov 2026) records no expert reaction.
- Best known results now:
  - Rigorous: n ≥ n₀ (Tao; n₀ is effective but not computed), and n ≤ 2. In all degrees, ℓ ≤ 2n + 4 log 2 + o(1) (Tao).
  - Claimed: every n (Zhang + Dahlke).
- Searches done:
  - arXiv `all:lemniscate AND all:Piranian`: 8.
  - OpenAlex title search "Erdős–Herzog–Piranian lemniscate": 34.
  - OpenAlex citing works of W4210728227 (Fryntov–Nazarov, DOI 10.1090/trans2/226/05): 13.
  - WebSearch ×1 (paraphrased: "Erdős Herzog Piranian lemniscate conjecture proof all degrees 2026").
  - WebFetch of erdosproblems.com/114, isitsolved.com and postcutoff.com.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (as a verification task); key difficulty=the middle range of degrees rests on computer-assisted verification and on an unrefereed n = 3 preprint; suggested angle=re-run Zhang's interval-arithmetic code independently and check the hand casework for n = 4–8, or make Tao's n₀ explicit.

### P048-Q2: Error term below n^{1/2} in |L| ≤ 2n + O(n^{7/8})
- Statement: Prove sup over monic p of degree n of length{|p| = 1} ≤ 2n + O(n^α) with α < 1/2, improving Fryntov–Nazarov's α = 7/8.
- Status: SOLVED.
- Evidence: T. Tao, arXiv:2512.12455 (2025; J. Anal. Math., to appear), Theorem 1.1:
  - (i) ℓ(∂E₁(p)) ≤ 2n + O(√n);
  - (ii) ℓ(∂E₁(p)) ≤ 2n + O(1);
  - (iii) ℓ(∂E₁(p)) ≤ 2n + 4 log 2 + o(1).

  Bound (iii) is sharp, because ℓ(∂E₁(zⁿ−1)) = 2n + 4 log 2 + O(1/n). Tao quotes the Fryntov–Nazarov sentence about 7/8 and 1/2.
- Most recent confirmation of openness: not applicable. erdosproblems.com/114 notes that the [Va99] question "≤ 2n + O(1)" is answered by Tao.
- Best known results now: 2n + 4 log 2 + o(1) (sharp constant), and exact extremality of zⁿ − 1 for n ≥ n₀.
- Searches done: the same as for P048-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none; suggested angle=none.

### P049-Q1: Multidimensional curvature-type criterion for \(L^2\)-boundedness of Riesz transforms
- Statement: find a geometric criterion characterizing the measures with \(\mu(B(x,r))\le Cr^{m}\) whose \(m\)-dimensional Riesz transform is \(L^2(\mu)\)-bounded, for \(m=n-1\) in \(\mathbb R^n\) and more generally \(1<m<n\). This would be the analogue of the Melnikov–Verdera/Tolsa curvature condition.
- Status: PARTIALLY SOLVED.
- Evidence:
  - Codimension 1 is solved. For \(\mu(B(x,r))\le r^{n-1}\), \(\|R_\mu\|^2+\|\mu\|\approx\int_0^\infty\!\!\int\beta^{n-1,2}_\mu(x,r)^2\frac{\mu(B(x,r))}{r^{n-1}}\,d\mu\,\frac{dr}{r}+\|\mu\|\).
    - The \(\lesssim\) direction is Girela-Sarrión (arXiv:1505.07264; J. Anal. Math. 2019), for all \(m\) and all odd kernels.
    - The \(\gtrsim\) direction is Dąbrowski–Tolsa (arXiv:2106.00303) plus Tolsa (arXiv:2106.00680), published as Mem. AMS 321 (2026), no. 1634, doi 10.1090/memo/1634.
  - For all \(m\), \(L^2\)-boundedness of all radial-type (Mattila–Preiss) kernels implies the right-hand side is finite: Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018), arXiv:1612.04754.
  - For AD-regular \(\mu\) with \(2\le m\le n-2\), \(\gtrsim\) would follow from the unrefereed 2026 claim (P082-Q1).
- Most recent confirmation of openness: Mattila (arXiv:2112.00540, CUP 2023): "The validity of \('\gtrsim'\) in Theorem DT21 for \(1<m<n-1\) is an open question, as it should be, since the David-Semmes conjecture is then open." The unrefereed 2026 preprint covers only AD-regular measures; I found no general-measure result through 2026-12-06.
- Best known results now: a full characterization for \(m=1\) (curvature) and \(m=n-1\) (Dąbrowski–Tolsa); only \(\lesssim\) for \(1<m<n-1\).
- Searches done: OpenAlex citing P049 (3); arXiv `abs:"Wolff energy" AND abs:Riesz` (3); zbMATH "Riesz transform Wolff energy" (2); WebSearch on Riesz transform / β-numbers / general measures characterization; Mattila survey grep; 2026-12-06.
- Attack assessment: precision=semi (the form of the criterion is not prescribed); tractability=low; key difficulty=it contains the non-AD-regular David–Semmes problem and the ENV lower-density step in codimension > 1; suggested angle=none.

### P052-Q1: Exact rate of decay of \(\mathrm{Fav}(\mathcal K_n)\)
- Statement: determine \(\phi(n)\) with \(\mathrm{Fav}(\mathcal K_n)\asymp\phi(n)\) for the four-corner Cantor approximants \(\mathcal K_n=\mathcal C_n\times\mathcal C_n\).
- Status: STILL OPEN.
- Evidence:
  - Lower bound: \(\mathrm{Fav}(\mathcal K_n)\gtrsim\log n/n\), Bateman–Volberg, Math. Res. Lett. 17 (2010) 959–967, doi 10.4310/MRL.2010.v17.n5.a12.
  - Refereed upper bound: \(C_\delta n^{-1/6+\delta}\), Nazarov–Peres–Volberg, St. Petersburg Math. J. 22 (2011), arXiv:0801.2942.
  - Unrefereed upper bounds:
    - Marshall, arXiv:2509.02882 (latest version, 2026): \(N^{-1/5+u}\) for every \(u>0\). An earlier version claimed \(1/4\), now withdrawn. The author writes: "Anything beyond this \(1/5\) barrier would require either a significant reworking of the combinatorial arguments … or else another perspective".
    - Lean-verified \(Cn^{-156307/625000}=Cn^{-0.2500912}\) (see P052-Q3).
- Most recent confirmation of openness:
  - Dąbrowski, "Survey on Favard length and rectifiability", arXiv:2610.35502 (Oct 2026): "What is the rate of decay of \(\mathrm{Fav}(K_n)\)? … improved in a very recent preprint of Marshall to \(\mathrm{Fav}(K_n)\lesssim_\varepsilon n^{-(1/5-\varepsilon)}\)". On \(\log n/n\): "currently this is the best lower bound for \(\mathrm{Fav}(K_n)\)".
  - Łaba–McDonald–Taylor, arXiv:2607.28793 (July 2026), also treat the rate as open.
- Best known results now: \(c\log n/n\le\mathrm{Fav}(\mathcal K_n)\le Cn^{-0.2500912}\). The upper bound is Lean-verified and unrefereed; the best refereed exponent is \(1/6-\delta\).
- Searches done: OpenAlex citing P052 (42; all 2024–2026 items opened); OpenAlex full text "four-corner Cantor set" (103); zbMATH "Favard length four corner Cantor" (10) and "Improved Power Laws Favard Length" (1, preprint); WebSearch (Favard length / four-corner Cantor / exponent 2026 / Lean formalization); a public code repository (FavardLength repository); 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=Fourier small-value and large-value combinatorics stall near exponent \(1/4\), and a better lower bound needs new geometry; suggested angle=mine the Lean-verified argument past \(1/4\) for a further gain, or improve Bateman–Volberg's \(\log n\) factor.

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
- Status: UNCLEAR (claimed solved, machine-checked in Lean 4/Mathlib; unrefereed, with no refereed human-readable paper).
- Evidence:
  - Source: [public code repository] (Yongxi Lin; README: informal manuscripts written with an AI tool, Lean proof produced by AI agents; Sept 2026).
  - Theorem `Favard.favard_le_rpow_beyond_quarter : ∃ C > 0, ∀ n : ℕ, 1 ≤ n → favardLength n ≤ C * (n : ℝ) ^ (-(156307 / 625000 : ℝ))`. Here \(156307/625000=0.2500912\).
  - My own verification on 2026-12-06:
    - The definitions in `FavardLength/Defs.lean` are textually identical to `Challenge.lean`. `cantorApprox`, `fourCorner`, `proj θ p = p.1 cos θ + p.2 sin θ`, `projLength` and `favardLength = (∫_0^π projLength)/π` match the catalogue's \(\mathcal C_n\), \(\mathcal K_n\) and \(\mathrm{Fav}\) exactly.
    - `lake build Solution` (Lean v4.35.0-rc2, Mathlib v4.35.0-rc2) succeeded: 3254 jobs.
    - `#print axioms Favard.favard_le_rpow_beyond_quarter` lists only `[propext, Classical.choice, Quot.sound]`.
    - There is no `sorry`, `axiom` or `native_decide` outside the challenge file, and `comparator.json` permits only those three axioms.
- Caveat: the gain over \(1/4\) is \(9.1\cdot10^{-5}\). Marshall's arXiv paper withdrew its \(1/4\) claim and now claims only \(1/5\).
- Most recent confirmation of openness: n/a.
- Best known results now: exponent \(0.2500912\) (Lean-verified).
- Searches done: WebSearch and a public code repository for Favard length Lean formalizations past 1/4; local Lean build; 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed). Useful for the project as a verified base for pushing the exponent further.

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

### P062-Q1: Radial L^p multiplier characterization for all d ≥ 2, 1 < p < 2d/(d+1)
- Statement: For all d ≥ 2 and 1 < p < 2d/(d+1), is ‖T_m‖_{L^p(ℝ^d)→L^p} ≍ sup_{t>0} t^{d/p} ‖F⁻¹[m η(t·)]‖_p for every radial m? (For m supported in an annulus this says: T_m is bounded ⇔ \hat m ∈ L^p.)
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

### P062-Q2: Sogge's local smoothing conjecture
- Statement: For d ≥ 2, q > 2d/(d−1) and α > d(1/2 − 1/q) − 1/2, is (∫₁² ‖e^{it√−Δ}f‖_q^q dt)^{1/q} ≤ C‖f‖_{L^q_α}?
- Status: UNCLEAR. A solution in every dimension is claimed by an unrefereed, AI-generated 2026 preprint that comes with a Lean formalization. Rigorously, the conjecture is known for d = 2.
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
    - Status trackers: [a public tracking website] (checked 29 Nov 2026) says "Under expert review: None named … Peer reviewed: Not yet". DARC (distributedagenthub.xyz) says "No verifications yet".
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

### P065-Q1: Cone Bochner–Riesz conjecture (a) and its weak-type endpoint (b)
- Statement: For ρ_λ(ξ, τ) = (1 − |ξ|²/τ²)₊^λ on ℝ^{d+1}:
  - (a) ρ_λ ∈ M_p for λ > d(1/p − 1/2) − 1/2 and 1 < p < 2d/(d+1);
  - (b) at λ = d(1/p − 1/2) − 1/2, T_{ρ_λ} maps L^p to L^{p,∞} for p < 2d/(d+1).
- Status: PARTIALLY SOLVED.
- Evidence:
  - (a), d = 2: the Guth–Wang–Zhang sharp square-function estimate in ℝ³ (2020), combined with Mockenhaupt's reduction (1993), gives the cone multiplier conjecture in ℝ³. Gao et al., J. Funct. Anal. 2025, arXiv:2405.02607, state: "The sharp reverse square function estimate in ℝ³ was recently obtained by Guth, Wang and Zhang, thereby resolving the cone multiplier conjecture and the local smoothing conjecture in ℝ³".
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

### P065-Q2: Range of validity of Hypothesis Sph(p, d)
- Statement: For which (p, d) does ‖∫∫ h(y, r) σ_r ∗ ψ(· − y) dr dy‖_{L^p(ℝ^d)} ≤ C‖h‖_{L^p(dy r^{d−1}dr)} hold? The conjecture is all d ≥ 2 and 1 ≤ p < 2d/(d+1).
- Status: STILL OPEN.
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

### P067-Q14: Sharp asymptotic upper bound for the number of nodal components of spherical harmonics
- Statement: Determine $\limsup_{n\to\infty}n^{-2}\max_{g\in\mathcal H_n}N(g)$, where $N(g)$ is the number of connected components of the nodal set of a degree-$n$ spherical harmonic. The paper also quotes bounds for nodal domains.
- Status: STILL OPEN
- Evidence: Upper bounds: Courant gives $n^2$; Pleijel gives $(2/j_{0,1})^2\approx0.691$, lowered by a tiny absolute amount by Bourgain (IMRN 2015) and Steinerberger (2014) for planar domains, and carried to closed manifolds by Donnelly, Ann. Global Anal. Geom. 46 (2014) 57–61. Lower bounds: for nodal domains, $\frac12n^2+O(n)$ from separable harmonics $P_n^m(\cos\theta)\cos m\varphi$ with $m\approx n/2$. Leydold's conjecture says the maximum is $\frac12(n+1)^2$ for odd $n$ and $\frac12n(n+2)$ for even $n$; it is verified only for $n\le6$. Nodal-set components, which are the literal $N(g)$, behave differently: separable harmonics have connected nodal sets. Eremenko–Jakobson–Nadirashvili (Ann. Inst. Fourier 57 (2007) 2345–2360, theorem on ovals, verified in the source) perturb them to get $\mathrm{ov}\sim n^2/4$ and write: "It seems difficult to determine the largest possible number of components of the nodal set of a spherical harmonic of given degree." So the paper's "$(\frac12+o(1))n^2$" lower bound is for nodal domains; for components the known constant is $\frac14$.
- Most recent confirmation of openness: Badger & Jeznach, "On the number of nodal domains of homogeneous caloric polynomials", Ann. Henri Lebesgue (2026), DOI 10.5802/ahl.266, arXiv:2401.07268: "Except for some low degrees (d≤6), the corresponding problem for spherical harmonics in R³ is also open [Leydold96]". They also cite "the (still to this day) state-of-the-art bounds on M_{2,d}".
- Best known results now: nodal domains, $\limsup\in[\frac12,\,0.691-\delta]$; nodal-set components, $\limsup\in[\frac14,\,0.691-\delta]$; here $\delta>0$ is a tiny absolute constant.
- Searches done: arXiv `all:Leydold` 13, `all:Pleijel AND all:sphere` 1, `all:"nodal domains" AND all:"spherical harmonics" AND all:maximal` 0, `all:"nodal domains" AND all:"spherical harmonics"` 6; OpenAlex relevance searches (15 / 1671 / 80, listed in the common log); OpenAlex full-text "Leydold" 186 (noise); WebSearch "maximal number of nodal domains of spherical harmonics of degree n asymptotic upper bound Pleijel Leydold conjecture" (5), "Donnelly 'Counting nodal domains in Riemannian manifolds' Bourgain" (5), "mathoverflow number of nodal domains spherical harmonics" (5, no MathOverflow thread); TeX sources of math/0611627 and 2401.07268 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low-medium (lower-bound side); key difficulty=the upper side needs a Pleijel-type argument that exploits the sphere (the Faber–Krahn loss is intrinsic), and the lower side needs new non-separable configurations. My own count: reconnecting a separable grid yields at most about half the cells as ovals, so perturbing separable harmonics cannot beat $n^2/4$;
  suggested angle=numerical optimization over $\mathcal H_n$ for moderate $n$, looking for nonsingular harmonics with more than $n^2/4$ ovals, followed by a perturbative proof.

### P067-Q17 (Question 6.1): Upper excursion sets $\{f_n>\varepsilon\}$ have no macroscopic components
- Statement: For Gaussian spherical harmonics $f_n$ (unit variance) and fixed $\varepsilon,\eta>0$, show $\lim_{n\to\infty}\mathbb P\{\{f_n>\varepsilon\}$ has a component of diameter $>\eta\}=0$.
- Status: SOLVED
- Evidence: Muirhead & Wigman, "The giant component of excursion sets of spherical Gaussian ensembles: existence, uniqueness, and volume concentration", Probab. Theory Related Fields (2025), DOI 10.1007/s00440-025-01367-8, arXiv:2406.09659. Proposition p:ce combined with Proposition p:lu(iii), verified in the source: for random spherical harmonics $T_\ell$, all $t\ge t'>0$ and $r\in[1/\ell,\pi]$, $\mathbb P(\mathrm{AnnCross}(-t,r))\le c_1(r\ell)^{-1/2}(\log(1+r\ell))^{2+\delta'}$. Here $\mathrm{AnnCross}(-t,r)$ is the event that $\mathcal U(-t)=\{T_\ell\le-t\}$ connects $\mathcal S_r$ to $\partial\mathcal S_{2r}$. Since $f\mapsto-f$ preserves the law, $\{f_n>\varepsilon\}$ is distributed like $\{f_n<-\varepsilon\}\subset\mathcal U(-\varepsilon)$. A component of diameter $>\eta$ must cross one of $O_\eta(1)$ rotated annuli at scale $r\asymp\eta$, so a union bound gives probability $\le C_{\varepsilon,\eta}\,n^{-1/2}(\log n)^{2+\delta}\to0$. The paper states the area version, $\mathbb P(\operatorname{Area}(\mathcal V^d(t))>\epsilon)<c(\log\ell)^{2+\delta}/\ell^{1/2}$ for $t<0$. The diameter corollary is not stated verbatim, but the union-bound step is routine. Planar analogue: Muirhead–Rivera–Vanneuville, "The phase transition for planar Gaussian percolation models without FKG", Ann. Probab. 51 (2023), DOI 10.1214/23-aop1633, arXiv:2010.11770: "For the RPW, this answers a question of Sodin [Question 6]".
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

### P067-Q19: Nodal components of high-energy eigenfunctions on a perturbed sphere
- Statement: For a generic metric $g$ on $\mathbb S^2$ close to the round one (or $-\Delta+V$ with small generic $V$), show that "most" eigenfunctions $\varphi_j$ satisfy $N(\varphi_j)\sim a\lambda_j$ with the Nazarov–Sodin constant $a$. "Most" can mean a density-one set of indices, or random combinations within clusters of eigenvalues.
- Status: UNCLEAR (vague; the two readings have different status)
- Evidence: (i) Random-combination reading: probably follows from known results, though I found it stated nowhere. Nazarov–Sodin 2016 (= P100) give $N\sim\nu\cdot$(scaled area) for ensembles with translation-invariant local limits. Canzani–Hanin, "Local universality for zeros and critical points of monochromatic random waves", Comm. Math. Phys. 378 (2020), arXiv:1610.09438, show that random waves with spectral windows $[\lambda,\lambda+1]$ have the random-plane-wave local limit on manifolds without self-focal points (a generic condition that fails for the round metric). (ii) Individual-eigenfunction reading (density-one subsequence): this is a quantitative form of Berry's random wave conjecture. Only conditional results exist: Ingremeau, Tunisian J. Math. 3 (2021) (local weak limits); Romaniega–Sartori, J. Differential Equations (2022), arXiv:2011.03467 (Nazarov–Sodin-type counts for monochromatic waves that satisfy the random wave model).
- Most recent confirmation of openness: no 2023–2026 source discusses the perturbed-sphere question specifically. Muirhead–Wigman (arXiv:2604.22567, 2026) formulate a "natural conjecture on the sign-balance of deterministic Laplace eigenfunctions", which is a related open problem.
- Best known results now: (i) plausibly known via NS16 with Canzani–Hanin (not written up as such); (ii) nothing unconditional.
- Searches done: arXiv `au:Canzani AND au:Hanin` 5; P067 citing works (38); OpenAlex full-text "random plane wave" 97 (titles scanned). Dec 6, 2026.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low (deterministic version), medium (writing up the random-window version); key difficulty=no tools exist for individual deterministic eigenfunctions;
  suggested angle=state and prove the random-window version for generic metrics near the round one by checking the Canzani–Hanin hypotheses and applying NS16.

### P069-Q1: Is the pivotal condition necessary for two-weight boundedness of the Hilbert transform?
- Statement: if \(H_\mu:L^2(\mu)\to L^2(\nu)\) is bounded, must the pivotal condition \(\sum_\alpha P_{I_\alpha}(\chi_{I\setminus I_\alpha}\mu)^2\nu(I_\alpha)\le P\mu(I)\) (and its dual) hold?
- Status: SOLVED (negative).
- Evidence: Lacey–Sawyer–Uriarte-Tuero, "The two weight inequality for Hilbert transform, coronas, and energy conditions", arXiv:1108.2319, show the pivotal condition is not necessary. The final characterization (next block) uses energy conditions instead.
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
- Status: UNCLEAR. A solution is claimed but unrefereed, and the question is methodological ("direct, constructive").
- Evidence: Grigoriadis–Paparizos–Psaromiligkos, "A direct proof of the equivalence of the \(A_2\) and the Helson–Szegő conditions", arXiv:2610.32922 (Oct 2026; zbMATH preprint record 903225469). They work on \(\mathbb T\), which is equivalent to \(\mathbb R\) by conformal invariance of the Poisson-\(A_2\) formulation. The argument uses a Bellman-type superharmonic function plus a Hahn–Banach step, so it is direct but not constructive.
- Most recent confirmation of openness: Garnett's 2017 slides posed it (found earlier in this check); the 2026 preprint is the only claim found.
- Best known results now: the claimed direct proof above.
- Searches done: zbMATH "Helson-Szego A2" (2); OpenAlex full text "Helson-Szegő condition" (18); WebSearch (A2 / Helson–Szegő / direct proof); 2026-12-06.
- Attack assessment: precision=vague; tractability=medium (check the preprint, or extract a constructive version); key difficulty=making the Hahn–Banach step explicit; suggested angle=referee the 2026 preprint before doing anything else.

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

### P082-Q1 / P110-Q1: David–Semmes problem in codimension > 1 (AD-regular case)
- Statement: for integers \(2\le n\le d-2\), is every \(n\)-AD-regular \(\mu\) on \(\mathbb R^d\) with \(L^2(\mu)\)-bounded \(n\)-Riesz transform uniformly \(n\)-rectifiable?
- How each formulation differs: P082-Q1 asks for uniform rectifiability. P110-Q1 asks for the \(\beta^2\)-Carleson condition \(\int_Q\int_0^{\ell(Q)}\beta_{\mu|Q}(B(x,r))^2\frac{dr}{r}d\mu\le C\mu(Q)\). These are equivalent for AD-regular measures (David–Semmes), so it is the same problem.
- Status: UNCLEAR (claimed solved; unrefereed; the main theorem is formally verified in Lean).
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

### P094-Q1: An AD-regular purely unrectifiable measure with bounded \(\bar z/z^2\) singular integral?
- Statement: is there a 1-dimensional AD-regular measure on \(\mathbb C\) with purely unrectifiable support for which the operator with kernel \(\bar z/z^2\) is \(L^2(\mu)\)-bounded (equivalently \(\|T_\mu1\|_{L^\infty(\mathbb C\setminus\operatorname{supp}\mu)}<\infty\))?
- Status: STILL OPEN.
- Evidence:
  - Jaye–Nazarov's example (P094) is not AD-regular.
  - Rectifiability results for \(k_t=(\Re z)^3/|z|^4+t\Re z/|z|^2\):
    - \(t\in(-\infty,-2]\cup(0,\infty)\): Chunaev, JGA 2017, doi 10.1007/s12220-017-9780-9;
    - \(t\in(-2,-\sqrt2)\): Chunaev–Mateu–Tolsa, J. Anal. Math. 2019, doi 10.1007/s11854-019-0043-5;
    - \(t\in(-t_0,0)\): Chunaev–Mateu–Tolsa, Math. Z. 2019, doi 10.1007/s00209-019-02332-7, arXiv:1803.02854, including AD-regular \(\Rightarrow\) uniform rectifiability.
  - \(\Re(\bar z/z^2)=4k_{-3/4}\) lies in the unresolved window \([-\sqrt2,-t_0]\).
  - Huovinen (PAMS 2001) has an AD-regular example for \(t=-1\). Chunaev–Mateu–Tolsa (arXiv:1607.07663) describe it as follows: "there exists an AD-regular purely unrectifiable set \(E\) with \(0<\mathcal H^1(E)<\infty\) such that the operator \(T_{K_t}\) with \(t=-1\) is \(L^2(\mathcal H^1\lfloor E)\)-bounded".
  - Chunaev–Mateu–Tolsa 2018 list exactly two counterexamples: "\(t=-1\) or \(t=-\tfrac34\Rightarrow\exists\) purely unrectifiable \(E\)" (Huovinen and Jaye–Nazarov).
  - Later analogues (Mateu–Prat 2021; Jaye–Vempati 2024) are not AD-regular or concern even kernels.
- Most recent confirmation of openness: Mattila (CUP 2023) on the Jaye–Nazarov set: "This set is not AD-regular". No AD-regular example appears among the 16 citing works (through 2026).
- Best known results now: AD-regular counterexample only for \(t=-1\); non-AD-regular for \(\bar z/z^2\).
- Searches done: OpenAlex citing P094 (16); arXiv `au:Chunaev` (17), `au:Chunaev AND abs:rectifiability` (3), `au:Mateu AND au:Prat` (11), `abs:"purely unrectifiable" AND abs:"singular integral"` (3), `ti:"Even singular integral operators"` (3), `ti:"Huovinen transform"` (1); zbMATH "purely unrectifiable singular integral bounded" (9); sources of 1803.02854, 1607.07663, 2210.09522 and 2112.00540 grepped; 2026-12-06.
- Attack assessment: precision=precise; tractability=medium; key difficulty=the disc trick behind P094 gives zero lower density, so an AD-regular example needs a 1-dimensional reflectionless template; suggested angle=use the 3-fold symmetry of \(e^{-3i\theta}/r\) (Huovinen-style cancellation from lines at \(120^\circ\)) to build a 1-dimensional self-similar set, or prove AD-regular rigidity for this one kernel.

### P097-Q2: Measures in \(\mathbb C\) whose principal-value Cauchy transform vanishes a.e. on the measure
- Statement: describe all finite complex measures \(\nu\) on \(\mathbb C\) with \(\lim_{\varepsilon\to0}\int_{|z-\xi|>\varepsilon}\frac{d\nu(\xi)}{z-\xi}=0\) for \(|\nu|\)-a.e. \(z\). In particular, must a positive such \(\nu\) be \(0\)?
- Status: STILL OPEN.
- Evidence: Tolsa–Verdera, "May the Cauchy transform of a non-trivial finite measure vanish on the support of the measure?" (Ann. Acad. Sci. Fenn. Math. 2006), pose the question and treat measures with linear growth. Melnikov–Poltoratski–Volberg (Publ. Mat. 2008) prove uniqueness theorems under extra hypotheses. Nothing later found; Tolsa ICM 2026 does not mention it.
- Most recent confirmation of openness: the catalogue source (JN I = P097, J. Anal. Math. 2018) is the latest statement found.
- Best known results now: partial results under linear growth (Tolsa–Verdera) and uniqueness theorems under extra hypotheses (Melnikov–Poltoratski–Volberg). The positive case without growth assumptions is unresolved as far as found.
- Searches done: OpenAlex citing P097 (11+4); WebSearch (Cauchy transform vanishing on support / principal value / finite measure); 2026-12-06.
- Attack assessment: precision=vague as a classification, precise for the positive-measure sub-question; tractability=low; key difficulty=no growth control; suggested angle=positive measures without growth, via Tolsa's Cotlar-type inequality.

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

### P111-Q2: Full description of reflectionless measures for \(R^s\), \(s\in(d-1,d)\), without the growth condition
- Statement: classify all diffuse measures with restricted growth at infinity (\(\int_{|x|\ge1}|x|^{-s-1}d\mu<\infty\)) that are reflectionless for \(R^s\), \(s\in(d-1,d)\). The conjectural list is \(c\,m_d\), \(c\mathcal H^{d-1}|_L\), and periodic families \(\sum_j\mathcal H^{d-1}|_{L+jv}\).
- Status: STILL OPEN.
- Evidence: only measures with \(s\)-growth are classified (they are zero, by Jaye–Nazarov). None of the 14 citing works of P111 addresses the classification.
- Most recent confirmation of openness: JNRT (Mem. AMS 2020): "If one could provide a full description of the reflectionless measures associated to the \(s\)-Riesz transform, then it is likely that a much more straightforward proof of Theorem 4.1 could be found. This, however, remains an interesting open problem."
- Best known results now: the examples above; nonexistence under \(s\)-growth.
- Searches done: OpenAlex citing P111 (14); WebSearch "classification reflectionless measures s-Riesz transform d-1<s<d periodic parallel hyperplanes …"; 2026-12-06.
- Attack assessment: precision=semi (the list is only conjectural); tractability=low in general, medium for a sub-case; key difficulty=a free-boundary problem for \(\alpha\)-harmonic potentials, \(\alpha=d-s+1\in(1,2)\), with \(\nabla u\) constant on the support; suggested angle=classify measures invariant under \(d-1\) translations, \(\mathcal H^{d-1}|_{\mathbb R^{d-1}}\times\nu\), which reduces to a 1D problem for \(\nu\).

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

### P127-Q1: Order of growth of $\operatorname{Var}N(f_n)$ (Bogomolny–Schmit: $n^{2\pm\epsilon}$)
- Statement: Prove $\operatorname{Var}N(f_n)=n^{2+o(1)}$ for Gaussian spherical harmonics. Intermediate goals: (a) $\operatorname{Var}\lesssim n^{4-\sigma}$ with $\sigma>2/15$; (b) $\operatorname{Var}\gtrsim n^{\sigma}$ with an explicit, larger $\sigma$.
- Status: STILL OPEN
- Evidence: For spherical harmonics the upper bound is still $n^{4-2/15}$: no improvement in the 14 citing works of P127 or the citing works of P040, and Priya's $\varepsilon^{15.625}$ local concentration does not help. The Euclidean analogue of (a) is proven for the random plane wave: $\operatorname{Var}\le cR^{7/2}$ (BMM, Ann. IHP 2025; quoted under P040-Q2). I found no extension of it to $\mathbb S^2$; the BMM sources mention spherical harmonics only in passing. For (b), only NS 2020's unquantified $\sigma$ exists at level 0; BMM 2022's $cR^3$ holds only at nonzero levels.
- Most recent confirmation of openness: McAuley, arXiv:2601.04002 (Jan 2026), on long-range fields: "precise asymptotics have not been established, but lower and upper bounds are known". Also the BMM 2025 and Sodin 2020 quotes under P040-Q2.
- Best known results now: $n^\sigma\lesssim\operatorname{Var}N(f_n)\lesssim n^{4-2/15}$ on $\mathbb S^2$; random plane wave in a box of side $R$, $\operatorname{Var}\lesssim R^{7/2}$.
- Searches done: P127 citing works (14, all checked); arXiv `all:"Nazarov-Sodin" AND all:"variance"` 0; zbMATH "number of nodal domains variance" 4; OpenAlex full-text "number of nodal domains of random spherical harmonics" 34; TeX sources of arXiv:2303.07823 and 2205.09085 checked for spherical-harmonics statements (none). Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (goal (a)); key difficulty=BMM's bound rests on the Euclidean covariance formula and stationarity, so on $\mathbb S^2$ one needs the manifold covariance formula (BMR 2020), uniform non-degeneracy, and the antipodal symmetry (work on $\mathbb{RP}^2$, as NS 2020 do);
  suggested angle=transplant BMM's bound $\operatorname{Var}\le cR^d\int_{\Lambda_{2R}}\widetilde K$ to $\mathbb S^2(n)$. Hilb's estimate $|P_n(\cos\theta)|\lesssim(n\theta)^{-1/2}$ gives $\int\widetilde K\asymp n^{3/2}$, hence $\operatorname{Var}N(f_n)\lesssim n^{7/2}$, which beats $n^{4-2/15}$.

### P128-Q1: Landis' conjecture (sharp exponential form) for real potentials in the plane
- Statement: For real measurable $V$ on $\mathbb R^2$ with $|V|\le1$ and real $u$ solving $\Delta u+Vu=0$, does $|u(x)|\le e^{-C|x|}$ (with $C$ a large absolute constant) force $u\equiv0$? Equivalently, can the $\sqrt{\log}$ loss in LMNN be removed?
- Status: UNCLEAR (claimed disproved in an unrefereed preprint of 25 Nov 2026)
- Evidence: Kukavica & Xu, "The sharp logarithmic loss in vanishing order for real planar Schrödinger equations", arXiv:2611.33801 v1 (25 Nov 2026). Their acknowledgments state: "The authors have used AI tools to assist with the proofs and writing." Theorem (Decay at infinity), verified in the source: "There exist real u,V∈C^∞(R²) satisfying Δu=Vu on R², with u(0)=‖u‖_∞=1 and ‖V‖_∞≤1, such that for some c>0 and r_0>2, sup_{|x|=r}|u(x)|≤exp(−cr√(log r)), r≥r_0"; and "Thus the exponential form of the Landis conjecture fails in the plane even for real potentials." The paper also claims that the local LMNN bound $e^{-CR\log^{3/2}R}$ is sharp, and that the vanishing order for $|V|\le M$ is $\asymp\sqrt{M\log M}$, answering Kukavica's question in 2D. If correct, LMNN's Theorem 1.1 (Invent. Math. 241 (2025) 465–508, DOI 10.1007/s00222-025-01340-1: decay $e^{-C|x|\sqrt{\log|x|}}$ implies $u\equiv0$) is sharp up to constants, and the answer to Q1 is negative. Context: Le Balc'h–Souza (Anal. PDE 19 (2026) 1061–1106) extend the LMNN-type estimates to bounded real drifts; survey by Fernández-Bertolin–Roncal–Stan (2026). The preprint is 11 days old, with no citations or independent check.
- Most recent confirmation of openness: as of 25 Nov 2026, from Kukavica–Xu themselves: "Whether the factor √(log|x|) can be removed, that is, whether the conjecture holds in its original exponential form for real planar potentials, remained open."
- Best known results now: positive, $e^{-C|x|\sqrt{\log|x|}}$ decay forces $u\equiv0$ (LMNN 2025); claimed negative, nonzero solutions decaying like $e^{-c|x|\sqrt{\log|x|}}$ (Kukavica–Xu 2026).
- Searches done: arXiv `all:"Landis conjecture"` 30 (sorted by date, newest scanned); zbMATH "Landis conjecture" 41 and "Landis conjecture counterexample" 1; OpenAlex full-text "Landis conjecture" 78; P128 citing works (61); WebSearch "Landis conjecture plane real potential counterexample sqrt log decay sharp 2026" (5), "mathoverflow Landis conjecture …" (5), "Kalai OR Tao blog 2026 Landis conjecture counterexample Frank Ivanisvili" (5); TeX source of 2611.33801 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (as verification); key difficulty=checking a long AI-assisted one-pole construction (sign pattern near the pole, potential bound $\|V_k\|\asymp k^2/\log k$);
  suggested angle=verify Kukavica–Xu's planar construction theorem and its decay-at-infinity corollary.

### P128-Q2: Landis' conjecture for real potentials in dimensions $n\ge3$
- Statement: For $n\ge3$, real $V$ with $|V|\le1$ and real $u$ solving $\Delta u+Vu=0$ on $\mathbb R^n$: does $|u|\le e^{-C|x|}$ (strong form) or $|u|\le e^{-|x|^{1+\varepsilon}}$ (weak form) imply $u\equiv0$?
- Status: UNCLEAR (claimed disproved in an unrefereed preprint of 1 Aug 2026; already cited as settled by others)
- Evidence: Frank & Ivanisvili, "Counterexamples to the Landis conjecture in dimensions three and higher", arXiv:2608.00802 v1 (1 Aug 2026). zbMATH (903121810) lists it as a preprint; an aggregator quotes its AI disclosure: "The authors acknowledge the use of AI tools". Theorem 1, verified in the source: for $n\ge3$ there are a nonzero real $u\in C^\infty(\mathbb R^n)$ and a real $V\in C^\infty\cap L^\infty$ with $-\Delta u+Vu=0$ and $|u(x)|\le C_n\exp(-c_n|x|^{4/3})$. This disproves the strong form, and the weak form for $\varepsilon<1/3$. Meshkov's theorem (valid even for complex $V$) shows $4/3$ is optimal, so faster decay is impossible. The authors write: "our construction does not work in dimension n=2". Others already treat it as settled: Ueberschaer, arXiv:2608.07276 ("In dimension n≥3, the conjecture was recently shown to be false by Frank and Ivanisvili"); Kukavica–Xu 2026 ("For real potentials, Frank and Ivanisvili [FI] recently obtained the same rate of decay in all dimensions n≥3"). Related: Filonov–Krymskii, arXiv:2311.14491 (cylinder $\mathbb R\times\mathbb T^d$, real: fastest decay $e^{-c|t|}$ for $d=1,2$ and $e^{-c|t|^{4/3}}$ for $d\ge3$); Feng–Gan–Jiang–Lin, arXiv:2610.01615 (3D real potentials with vanishing order $k$ and $\|V_k\|_\infty\lesssim k^{3/2}$).
- Most recent confirmation of openness: before the claim, Frank–Ivanisvili (Aug 2026): "These real-valued versions of his questions have remained open so far."
- Best known results now: claimed, decay $e^{-c|x|^{4/3}}$ is attainable for real potentials in $n\ge3$, which is optimal by Meshkov.
- Searches done: as in P128-Q1; zbMATH "Landis conjecture counterexample" 1 (= Frank–Ivanisvili); TeX source of 2608.00802 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (as verification); key difficulty=verifying a 34-page construction;
  suggested angle=verify Theorem 1, in particular the patching of tangential frequency pairs, which is where $n\ge3$ enters.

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

### P132-Q1: Is the boundary doubling index uniformly bounded in Lipschitz domains?
- Statement: Let $B=B(x,R)$ be centred on $\partial\Omega$ with $\partial\Omega\cap B$ a Lipschitz graph, and let $h\in C(\overline\Omega)$, $h\not\equiv0$, be harmonic in $\Omega$ with $h=0$ on $\partial\Omega\cap B$. Is $\sup\{N_h(x_0,r):x_0\in\partial\Omega\cap\frac14B,\ 0<r<R/16\}<\infty$?
- Status: STILL OPEN (for $d\ge3$)
- Evidence: The doubling index is bounded for $C^{1,\mathrm{Dini}}$ domains (Adolfsson–Escauriaza 1997; Kukavica–Nyström 1998; recalled in LMNN 2021) and for convex domains (Adolfsson–Escauriaza–Kenig 1995, monotone boundary frequency). For $C^1$ domains and Lipschitz domains with small constant, only $N_h(x_0,r)\lesssim r^{-a}$ is known, with $a\to0$ as the constant tends to 0 (LMNN, GAFA 31 (2021)). For quasiconvex Lipschitz domains only almost monotonicity is known (Zhu–Zhuge). Kenig–Zhao's non-Dini examples (arXiv:2212.01541) concern $\mathcal H^{d-2}$ of singular sets, not the doubling index. In $d=2$ the answer is yes for every Lipschitz, even chord-arc, domain: map conformally onto a half-disc, use Schwarz reflection, and use quasisymmetry of the boundary correspondence. That is my own remark; I did not find it stated, but it is the conformal method of Vita (Bull. LMS 58 (2026), arXiv:2405.04388).
- Most recent confirmation of openness: Zhu & Zhuge, "Nodal sets of Dirichlet eigenfunctions in quasiconvex Lipschitz domains", Adv. Math. (2026), DOI 10.1016/j.aim.2026.111150, arXiv:2303.02046: "we prove the almost monotonicity of doubling index in quasiconvex domains. There is no obvious evidence showing that this property can be extended to more general domains." Original question (LMNN 2021): "We do not know if this is still true for Lipschitz domains."
- Best known results now: bounded for $C^{1,\mathrm{Dini}}$ and convex domains (all $d$) and for all Lipschitz domains in $d=2$; at most $r^{-a}$ growth for $C^1$, small-constant Lipschitz and quasiconvex Lipschitz domains ($d\ge3$); nothing for general Lipschitz domains with large constant ($d\ge3$).
- Searches done: arXiv `ti:"boundary unique continuation" OR ti:"unique continuation at the boundary"` 9, `au:Zhao_Zihui` 28, `all:"boundary uniqueness" OR all:"Lin conjecture" OR all:"conjecture of Lin"` 64 (newest 15 scanned); zbMATH "doubling index boundary" 29 and "boundary unique continuation Lipschitz" 97; OpenAlex full-text "doubling index at the boundary" 1 (irrelevant) and "boundary unique continuation" 66; P132 citing works (36); WebSearch "doubling index at the boundary Lipschitz domain bounded harmonic function open problem" (5); TeX sources of 2303.02046 and 2212.01541 read. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium-low; key difficulty=without Dini control of the normal there is no monotonicity formula for the boundary frequency;
  suggested angle=look for a counterexample in $d=3$ in a $C^1$ non-Dini "slowly twisting cone" domain. With a non-summable twisting rate, the coupling between angular modes could pump the frequency upward; Dini summability is exactly what makes the Kukavica–Nyström argument work.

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
- Most recent confirmation of openness: Zhu–Zhuge, Adv. Math. (2026), arXiv:2303.02046: "The above full conjecture is still open for d≥3 in general Lipschitz domains." Tolsa's CV (23 Dec 2025, via WebFetch): "(the original question, still open, is for general Lipschitz domains)". Kenig–Zhao survey (Apr 2026): Lin "raised the question of extending this to Lipschitz domains", and Tolsa covers "C¹ (or Lipschitz with small constant)".
- Best known results now: as listed; open for general Lipschitz domains when $d\ge3$.
- Searches done: as in P132-Q1, plus WebSearch "Lin conjecture boundary unique continuation harmonic functions Lipschitz domains resolved" (5) and a WebFetch of Tolsa's CV. Dec 6, 2026.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=Tolsa's method needs flatness at all scales, while large-constant Lipschitz domains have non-flat (cone-like) blow-ups;
  suggested angle=polyhedral or piecewise-$C^1$ Lipschitz domains with large constant (Cai's quasiconvex technique at cone points combined with Tolsa's at flat points), or a negative answer via an unbounded-frequency example (P132-Q1).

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

