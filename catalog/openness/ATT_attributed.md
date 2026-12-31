# ATT — openness verification of the problems attributed to Nazarov by other authors

Input: `catalog/ATTRIBUTED_INDEX.md` and `catalog/attributed/*.md` (26 problems). The ID is `ATT-<slug>`, where `<slug>` is the file name without `.md`. When a problem coincides with an item catalogued from Nazarov's own papers, the heading lists both IDs and the verdict agrees with the existing block in `catalog/openness/*.md`; any difference is explained in the block. Every search below was run on 2026-12-06. The arXiv export API timed out that day, so arXiv searches used the arXiv HTML search interface.

Counts in this file (2026-12-06): STILL OPEN 7, PARTIALLY SOLVED 7, UNCLEAR 2, SOLVED 10 (total 26).

- Changes since then (see the blocks): `gmn-gelfand-jet-extremal-bound` is SOLVED (preprint) since 2026-12-20, `nps-doubling-index-conjecture` and `cnp-extended-permanence-conjecture` are SOLVED (preprint) since 2026-12-21, `hns-endpoint-local-smoothing` is PARTIALLY SOLVED (preprint) since 2026-12-21, and `nps-higher-dim-positivity-volume` is PARTIALLY SOLVED (preprint) since 2026-12-22. Counts now (2026-12-22): STILL OPEN 5, PARTIALLY SOLVED 8, UNCLEAR 0, SOLVED 13.

Changes relative to `ATTRIBUTED_INDEX.md` (12 solved, 4 partial, 9 open, 1 claimed):
- `fnrz-intersection-body-fixed-periodic`: counted solved, now PARTIALLY SOLVED. Period $m\ge3$ and the twisted case are open (as in `D_convex.md`).
- `gmn-gelfand-jet-extremal-bound`: solved; SOLVED (preprint) again since 2026-12-20, after a complete independent proof check (as in `F_operators_pde.md`, P124-Q1).
- `jaye-nazarov-reflectionless-rigidity`: open, now PARTIALLY SOLVED (as in `B_riesz.md`, P092-Q2 / P104-Q1).
- `nazarov-sodin-nodal-component-questions`: open, now PARTIALLY SOLVED. Question 6 is solved for the random plane wave, and Question 2 for short-range fields.
- `nsv-allocation-maxima-graph`: partial, now STILL OPEN. The attributed note misreads NSV Question 12.6 (as in `C1_random_zeros.md`, P037-Q7).
- `cnp-extended-permanence-conjecture`: open, now PARTIALLY SOLVED. Subclasses are proved (as in `G_prob_comb.md`, P066-Q3); full claims exist only in unrefereed deposits.
- `nps-higher-dim-positivity-volume`: claimed solved, now UNCLEAR (as in `C2_nodal.md`, P034-Q4).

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
- 2026-12-28 (13:18 PT): $L_N(W)/\ln N\to\infty$ for every bounded $W\subset\mathbb R^n$, $n\ge2$, that contains a ball. This was conditional on the inverse theorem of A. E. Alsalem (arXiv:2612.03970, Theorem 3.15, unrefereed). There is a formal proof of that theorem in Lean (S. Eberhard, version 1.0, 9 December 2026, DOI 10.5281/zenodo.25019977). It was compiled on 28 December 2026: accepted, only the axioms `propext`, `Classical.choice`, `Quot.sound`; the formal statement `Littlewood.inverse_power_bound` is the one quoted on the sheet N223. The derivation on the sheet was checked in one audit (`targets/quasiperiodic-halos/audit_hostile_A.md`, Section 10). The conjecture itself, with $\ln^nN$, stays STILL OPEN.
- 2026-12-30 (00:11 PT): partial result of this project (sheet N223, items (xvii)–(xix), `targets/lebesgue-constants-nonconvex-3/AUDIT.md`; hostile audit and blind reconstruction VALID). (1) Every bounded $W\subset\mathbb R^n$, $n\ge2$, with interior points that is definable in some o-minimal expansion of the real field satisfies $L_N(W)\ge c(n)\ln^nN$ for large $N$, also for all translates of $NW$; more precisely, its constants are $\ge cN^{1/2}$, or $W$ is a polyhedron up to a set of dimension $\le n-1$. The bound $cN^{1/2}$ holds for every bounded $W$ that agrees near one boundary point with one side of a $C^2$ surface with one nonzero principal curvature. (2) For the equivalent lattice statement in the plane the bound $c\ln^2N$ holds if, in one lattice direction $e$ with $|e|\le N^{1-c_0}$ (condition added on 30 December 2026, 01:03 PT; without it the statement would be the open conjecture), at most $N^2(N/|e|)^{-\varepsilon}$ points of $R$ lie on lines with fewer than $\delta N/|e|$ points; so in a counterexample many points lie on lines of intermediate size in every lattice direction. The status stays STILL OPEN: general bounded $W$, also bounded open sets in the plane. Searches of 2026-12-30 (web; Burgin–Mao, arXiv:2609.26619v2; Petridis; Hanson; Liflyand's survey) found no proof, no counterexample, and no bound for sets with arbitrary additional small rows.

### ATT-hns-endpoint-local-smoothing: Endpoint ($\varepsilon=0$) local smoothing for the wave equation
- Statement: For $d\ge2$ and $p>\frac{2d}{d-1}$, does $\big(\int_1^2\|e^{it\sqrt{-\Delta}}f\|_{L^p(\mathbb R^d)}^p\,dt\big)^{1/p}\le C_p\|f\|_{L^p_{\sigma_p}}$ hold with $\sigma_p=\frac{d-1}2-\frac dp$, i.e. with no $\varepsilon$-loss?
- Status: PARTIALLY SOLVED (preprint), since 2026-12-21; see the lines of 2026-12-21 and 2026-12-22 in this block. Earlier: STILL OPEN (2026-12-06).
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
- 2026-12-28 (13:07 PT): status unchanged. *Second source for one input (preprint, statement read, proof not checked):* D. Goel, *Stein's (1979) restriction conjecture proven in its last open case for positively curved hypersurfaces*, version 4 of 24 December 2026 (version 1: 20 December), DOI 10.5281/zenodo.25586143, not refereed, automated assistance disclosed by the author. Theorem 1.2: the critical reverse square function estimate, with an arbitrarily small power loss, for all smooth cones with positive curvature transverse to the rays, in every dimension. It uses the manuscript behind N158, so for d ≥ 3 it can replace only the paper of Temur (arXiv:2611.07085) in the results on N157, N159, N160 and N219.
- 2026-12-29 (14:54 PT): status unchanged (literature: PARTIALLY SOLVED; answered by this project together with the literature on 2026-12-22, 04:12 PT). *Later independent proof (preprint, statement read, not checked):* D. Goel, *Sogge's Local Smoothing Conjecture for Waves Proven with Zero Loss Above the Critical Exponent in 3D and Higher*, version 1 of 26 December 2026, 01:15 UTC, DOI 10.5281/zenodo.25643897; version 3: *The Endpoint Local Smoothing Conjecture Holds in Three and Higher Dimensions*, Hexagon 2612.09746v1 (28 December 2026); unrefereed, automated assistance disclosed. Theorem 1.2: the endpoint for every d ≥ 3 and 2d/(d−1) < p < ∞; Theorem 1.1: the inequality for spherical measures with arbitrary coefficients (N160); Theorem 1.3: radial multipliers (N157). It rests on the manuscript of P062-Q2 and on F. Temur, arXiv:2611.07085, in the whole range.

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
- 2026-12-30, 07:01 PT: status word unchanged (PARTIALLY SOLVED). The list of open cases above is that of 6 December. Since then, by this project (`B_riesz.md`, P092-Q2 and P091-Q1; sheet N052): (b) is yes for $s=d-1$, also without a lower mass bound (complete proof: paper `reflectionless-codimension-one-growth`, version 1.1, final). (a) is yes for $1<s<\frac43+\eta_d$, for $s$ slightly larger than an integer $n$, $2\le n\le d-2$, for many pairs $(n,d)$ (for all of them if $d\le11$), and for $s$ slightly smaller than $d-1$. Open: (a) for the other non-integer $s\in(1,d-1)$, and (b) for $2\le s\le d-2$ in general.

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
- 2026-12-29 (14:54 PT): status unchanged (PARTIALLY SOLVED). Texts of others on the random plane wave. (1) B. Chen, *Zero saddles and differentiability of component densities for the random plane wave*, https://github.com/bochencs/pc1534-random-plane-wave-component-density-differentiability (commit 0f580b33, 26 December 2026, 05:40 UTC; unrefereed; automated assistance disclosed; proof read once by a reader of this project, no gap seen): almost surely no infinite four-arm saddle at the level $0$; so the mean component densities are $C^1$ on the whole line. (2) Zh. Wang, DOI 10.5281/zenodo.25744948 (29 December 2026; unrefereed; statements read): $\nu'(\ell)\ge k\ell$ for small $\ell>0$ for the components of $\{F=\ell\}$; the plane wave does not maximize the Nazarov–Sodin constant. (3) D. Marinucci, M. Stecconi, arXiv:2612.36792 (22 December 2026), Corollary 3.10: lower bound for the variance on spheres at levels $u\ne0$ by the second chaos. Open as before: the variance at the nodal level (Question 2) and Question 5.
- 2026-12-30, 00:38 PT: status unchanged (PARTIALLY SOLVED). Question 2, random plane wave, nodal level: $\operatorname{Var}N(R;F)\ge cR^{1+\kappa}$ with some $\kappa>0$ (before: $cR$; sheet N225, item (11); hostile audit and blind reconstruction passed).
- 2026-12-30, 11:31 PT: status unchanged (PARTIALLY SOLVED). Random plane wave (this project; sheet N225, addition after item (12), and sheet N091, items (11), (12), (16); `targets/nodal-large-components-2/AUDIT.md`). Question 2, nodal level: $\operatorname{Var}N(R;F)\ge R^{2-o(1)}$ would follow from a bound $r^{-1/2+o(1)}$ for the probability that a saddle with the value $0$ has four arms to the distance $r$ (not known; proof for the plane in a draft paper, not checked separately; the version for spherical harmonics is verified). Large components: at least $c_\delta R^2r^{-7-\delta}$ components of diameter at least $r$ in the mean, $R\ge R_0(r)$ (verified). Question 5 (no unbounded nodal line) stays open; if it has the expected answer, the mean number $\nu(r)$ of nodal lines of diameter at least $r$ per unit area satisfies $\int_1^\infty r\nu(r)\,dr=\infty$; otherwise there are many saddles with small positive values and four long arms (verified).
- 2026-12-30, 13:19 PT: status unchanged (PARTIALLY SOLVED). The statement for the random plane wave in the line of 11:31 PT that was "not checked separately" ($\operatorname{Var}N(R;F)\ge R^{2-o(1)}$ would follow from a bound $r^{-1/2+o(1)}$ for four arms from a saddle with the value $0$) was derived again by both paper auditors of `paper/nodal-four-arms-projective-2` (final, version 1.1, Theorem 1.5(b)). It has no blind reconstruction. The hypothesis on the four arms is not known.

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
- 2026-12-29 (20:50 PT): literature status unchanged. For eigenfunctions this project has decided the question for smooth metrics: no logarithmic bound holds for any n ≥ 3. Its label for both parts is solved (status panel, 3 of 3); the best exponent for smooth metrics is open. See the last line of P034-Q4 in `C2_nodal.md`.
- 2026-12-31 (05:50 PT): literature status unchanged. The label of this project (sheet N084) is partial again, because the best exponent for smooth metrics is open; see the last line of P034-Q4 in `C2_nodal.md`.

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

### ATT-ntv-analytic-vs-antianalytic-carleson / P013-Q3: Analytic vs. anti-analytic operator Carleson embeddings
- Statement: Let $\phi:\mathbb D\to B(H)$ be analytic, with $\dim H=\infty$. Do the analytic and anti-analytic Carleson embedding conditions on $\phi$ (the two operator BMOA classes) coincide?
- Status: SOLVED (negative)
- Evidence: Rydhe, "Vectorial Hankel operators, Carleson embeddings, and notions of BMOA", GAFA 27 (2017), DOI 10.1007/s00039-017-0400-4, arXiv:1604.05505. He constructs $\phi$ that satisfies the analytic condition but not the anti-analytic one: "whether or not the two conditions define the same class of functions was posed as an open question by Nazarov, Treil, and Volberg … We answer this question in the negative". The hypotheses match (operator-valued symbols, infinite-dimensional $H$).
- Most recent confirmation of openness: not applicable.
- Best known results now: strict inclusion of the classes.
- Searches done (2026-12-06): arXiv abstract page of 1604.05505 (v4; GAFA DOI confirmed).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

### ATT-nazarov-sodin-gef-hole-forbidden-region / P067-Q4: Forbidden region for Gaussian entire function zeros on the hole event
- Statement: Condition the planar Gaussian entire function on having no zeros in $|z|<r$. As $r\to\infty$, is there a macroscopic zero-free region next to the hole?
- Status: SOLVED (yes)
- Evidence: Ghosh–Nishry, Comm. Pure Appl. Math. 72 (2019), DOI 10.1002/cpa.21800, arXiv:1609.00084. The limiting conditional zero measure is $e\cdot m_{\{|w|=1\}}+\mathbf 1_{\{|w|\ge\sqrt e\}}\,dm/\pi$, so the annulus $r<|z|<\sqrt e\,r$ is asymptotically zero-free; "this answers a question posed by Nazarov and Sodin". Nishry–Wennman (arXiv:2009.08774) treat general hole shapes. The verdict agrees with `C1_random_zeros.md` (P067-Q4, SOLVED).
- Most recent confirmation of openness: not applicable.
- Best known results now: as above, with error $O(r\log^2r)$ for smooth linear statistics.
- Searches done (2026-12-06): arXiv abstract page of 1609.00084; OpenAlex title search (CPAM version, vol. 72).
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

### ATT-nazarov-peller-weak-type-lipschitz: Weak-type Lipschitz estimate for operator functions (Nazarov–Peller conjecture)
- Statement: For Lipschitz $f$ and self-adjoint $A,B$ with $A-B\in S_1$, is $\|f(A)-f(B)\|_{S_{1,\infty}}\le C\|f'\|_\infty\|A-B\|_{S_1}$?
- Status: SOLVED (yes)
- Evidence: Caspers–Potapov–Sukochev–Zanin, "Weak type commutator and Lipschitz estimates: resolution of the Nazarov–Peller conjecture", Amer. J. Math. 141 (2019) 593–610, DOI 10.1353/ajm.2019.0019, arXiv:1506.00778. They prove $\|f(X)-f(Y)\|_{1,\infty}\le c_{abs}\|f'\|_\infty\|X-Y\|_1$ in semifinite von Neumann algebras, which contains the conjecture with matching hypotheses.
- Most recent confirmation of openness: not applicable.
- Best known results now: as above, with an absolute constant.
- Searches done (2026-12-06): arXiv abstract page; OpenAlex title search (journal version).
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

### ATT-nazarov-zvavitch-rotation-invariant-surface-area: Maximal $\gamma_p$-surface area of convex bodies
- Statement: For the probability measure $\gamma_p$ with density $c_{n,p}e^{-|y|^p/p}$ on $\mathbb R^n$, what is the order in $n$ of $\sup_Q\gamma_p(\partial Q)$ over convex bodies $Q$?
- Status: SOLVED
- Evidence: Livshyts, "Maximal surface area of a convex set in $\mathbb R^n$ with respect to exponential rotation invariant measures", JMAA 404 (2013) 231–238, arXiv:1606.02129: Theorem 1: the supremum lies between $e^{-9/4}n^{3/4-1/p}$ and $C(p)n^{3/4-1/p}$ (the order in $n$ for fixed $p$; no limit is proved). The problem was suggested by Nazarov and Zvavitch (acknowledgment). For $p=2$ this recovers Ball's upper and Nazarov's lower bound, $n^{1/4}$.
- Most recent confirmation of openness: not applicable.
- Best known results now: $\asymp_pn^{3/4-1/p}$.
- Searches done (2026-12-06): arXiv abstract page (journal reference JMAA 404 (2013) confirmed).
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

### ATT-nazarov-treil-matrix-factorization-extrapolation / P009-Q3: Jones factorization and Rubio de Francia extrapolation for matrix $\mathcal A_p$ weights
- Statement: Do the Jones factorization theorem and Rubio de Francia extrapolation hold for $d\times d$ matrix weights in the class $\mathcal A_p$ (Nazarov–Treil 1996, §11.5.4)?
- Status: SOLVED (yes)
- Evidence: Bownik–Cruz-Uribe, "Extrapolation and factorization of matrix weights", Math. Ann. 395 (2026), DOI 10.1007/s00208-026-03465-x, arXiv:2210.09443. They prove both, using convex-set-valued maximal operators, and say that "our work answers a longstanding open question first raised (we believe) by Nazarov and Treil". The matrix $A_2$ conjecture with exponent 1 is a different question, not Nazarov's; it was disproved by Domelevo–Petermichl–Treil–Volberg (arXiv:2402.06961, sharp exponent $3/2$).
- Most recent confirmation of openness: not applicable.
- Best known results now: as above. Cruz-Uribe (arXiv:2508.13352) notes that extrapolation does not give the sharp constants in the matrix case.
- Searches done (2026-12-06): arXiv abstract page (v4); OpenAlex title search (Math. Ann. 395 (2026)).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none;
  suggested angle=none.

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
