# C1 — Openness check: random zeros (P031, P037, P064, P067, P090)

All searches were run on 2026-12-06. Statuses refer to the literature as found; checker reasoning that is not in any paper is marked **own observation** (unrefereed, possibly wrong).

**Notation.**
- $F(z)=\sum\xi_kz^k/\sqrt{k!}$ is the GEF; $\mathcal Z$ is its zero set (intensity $1/\pi$).
- $U=\log|F|-\frac12|z|^2$, so $\Delta U=-2$ off $\mathcal Z$. A basin is the set of points whose descending gradient curve ends at a given zero.
- $S$ is the skeleton: vertices are the local maxima of $U$, edges are the saddles. $D$ is its planar dual: vertices are the zeros, and each saddle is an edge joining the two sinks of its descending separatrices.

**Twins (shared blocks).**
- P037-Q1 ↔ P067-Q9 ($\mathcal Z$-part).
- P037-Q3 ↔ first half of P067-Q11 ($\mathbb EN_z=8/3$).
- P037-Q5 ↔ second half of P067-Q11 (mean $8$).
- P037-Q6 ↔ P067-Q12.
- P064-Q1/Q2/Q3 ↔ P067-Q1/Q2/Q3 (the ICM survey restates them verbatim).

**Typo flag.** The ICM survey (P067 §1.4.3) prints Nishry's hole constant as $3e^2/4$; `catalog/papers/P067.md` keeps it in the verbatim quote of Q4 and flags it in Q4, Q5, Q6. The correct value is $e^2/4$:
- Nishry, arXiv:0903.4970, abstract: "$-\frac14 e^2 r^4+o(r^4)$".
  - Ghosh–Nishry, arXiv:1609.00084, Remark after Thm 6 (arXiv v2 numbering): "The case $Z_0=\frac{e^2}{4}$, corresponding to the hole event".

**Common citation searches.** OpenAlex `filter=cites:<id>`; all titles were screened.

| Work | OpenAlex id | citing works |
|---|---|---|
| P031 Nazarov–Sodin 2004 (arXiv:math/0410341) | W1769431056 | 0 |
| P037 Nazarov–Sodin–Volberg, GAFA 2007 | W2080797741 | 71 |
| P064 Nazarov–Sodin, IMRN 2011 | W1792499074 | 63 |
| P067 Nazarov–Sodin, ICM 2010 | W2158396684 | 38 |
| P090 Nazarov–Nishry–Sodin, St. Petersburg Math. J. 2014 | W1975783709 | 20 |
| Marshall–Smith, Rev. Mat. Iberoam. 1999 | W1989156776 | 12 |
| Ortel–Smith, Proc. AMS 1988 | W2155908001 | 9 |
| Ghosh–Nishry, CPAM 2019 | W2516520039 | 24 |
| Nishry–Wennman, CPAM | W3087519682 | 17 |
| Abreu, JFAA 2022 | W4309583150 | 11 |
| Nishry–Paquette, arXiv:2403.19380 | W4393335979 | 0 |

Also used:
- Semantic Scholar: citations of math/0410341 → 1, unrelated.
- MathOverflow (StackExchange API):
  - "gaussian entire function zeros" → 3
  - "gravitational allocation" → 0
  - "hole probability zeros" → 2
  - "random Taylor series range Kahane" → 0
  - "Rademacher Fourier series logarithm" → 0
- math.SE:
  - "gaussian entire function zeros" → 10
  - "Bergman space sector preimage" → 0
- None of the StackExchange hits is relevant. Tao's and Kalai's blogs were not searched separately; none of the web searches below returned a blog post.

---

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

### P031-Q2: Marshall–Smith angular-mass inequality without univalence
- Statement: For each $\alpha\in(0,2\pi)$, is there $\kappa(\alpha)>0$ with $\int_{f^{-1}S}|f|\,dA\ge\kappa(\alpha)\int_{\mathbb D}|f|\,dA$ for every analytic $f\in L^1_a(\mathbb D)$ with $f(0)=0$ and every sector $S$ of opening $\alpha$?
- Status: SOLVED (unrefereed public proof), since 2026-12-22; see the last two lines of this block. Earlier (2026-12-06): STILL OPEN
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
- **Update 2026-12-22 (17:03 PT): SOLVED in the literature**, by a public proof that is not refereed and is three days older than ours: A. Vázquez Velasco, *The Ortel–Smith angular mass conjecture for the Bergman space* (18 December 2026, 05:47 PT, commit 28440f42b0) and *The sharp angular threshold in every power-weighted Bergman space* (05:48 PT, commit c87e2f54e3), https://github.com/aadrianvv/kiwi-math-slopdrop. First text: the inequality for every $\alpha$ and every $f\in L^1_a$ with $f(0)=0$, and hence the conjecture of Ortel and Smith. Second text: with $|f|^p(1-|z|^2)^\beta$ in place of $|f|$ exactly if $p(2-2\varepsilon/\pi)<2+\beta$. Two readers of this project read both texts completely, independently of each other, and found no gap (`catalog/recheck/deep_check_N062_A.md`, `catalog/recheck/deep_check_N062_B.md`). The inequality was also stated as a conjecture by W. Smith, Oberwolfach Report 36/2005, p. 2084 (missing in the lines above). The line above was written before these texts were known; our proof of 21 December 2026 stays on the sheet N062 as another proof.
- 2026-12-28 (12:27 PT): the public repository named in the previous line could not be opened (error 404; repository and account). The status is unchanged: both texts were public from 18 December on, and the reports of both readings, made from copies of 22 December, go through the proofs step by step. The sheet N062 has a complete proof of its own.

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
- **Update 2026-12-30 (02:26 PT):** status unchanged, still open; the bounds $e^{-CN^{7/5}}\le\mathbb P(N_z\ge N)\le Ce^{-cN}$ do not change. Own results (`targets/neighbour-tail-order-3/AUDIT.md`; sheet N066): outside an event of probability $Ce^{-N^{7/5}}$, $N$ neighbours force at least $\frac34N$ saddles at which one of the two basins has area at most $\pi e^{-cN^{2/5}}$ in the unit disc (hostile audit and one further reader, no blind reconstruction); near-connections of such saddles that stay in a disc of fixed radius cost a factor $Ce^{-2T}$ each, jointly, in regular cells; without regularity a fixed proportion of $N$ of them has probability at most $C_Ae^{-AN}$ for every $A$. Missing for the order $e^{-cN^{7/5}}$: the joint estimate $Ce^{-cmT}$ for $m$ $T$-thin boundary saddles without a restriction on the length of the near-connections.
- **Update 2026-12-30 (03:13 PT):** status unchanged, still open. The results of the previous entry are published in the final paper `paper/near-saddle-connections` (version 1.1, two paper audits); the statement on $\frac34N$ thin saddles has now four further readers, but no blind reconstruction.
- **Update 2026-12-30 (08:53 PT):** status unchanged, still open; the bounds $e^{-CN^{7/5}}\le\mathbb P(N_z\ge N)\le Ce^{-cN}$ do not change. Own results for the model case with one saddle (`targets/neighbour-tail-order-2/AUDIT.md`; sheet N066, Theorems D, E, F): for the distance $\varrho_z$ from $a_z$ to the farthest zero with a neighbouring basin $e^{-CR^{8/5}}\le\mathbb P(\varrho_z\ge R)\le Ce^{-R^{1+c}}$, $R\ge1$ (before: $e^{-CR^{14/5}}$ and $Ce^{-cR(\log R)^{3/2}}$); the probability that a saddle in the unit disc has a descending separatrix that is after the time $T$ above the level $-T^c$ and has a rest of diameter at least $\frac12$ is at most $Ce^{-T/3}$, and without the condition on the level at most $Ce^{-T^c}$. Hostile audits of all texts; blind reconstructions of all statements; the proposition on which the upper bound for $\varrho_z$ and the bound $Ce^{-T/3}$ rest was proved by a further reader, who knew the statements of the lemmas (added at 09:45 PT). Open: the exponential bound for all separatrices (equivalent to a small-ball estimate for the beginning of the curve; it would give the order $R^{8/5}$ for $\varrho_z$); any joint estimate for $N$ saddles. Searches of 29 and 30 December 2026 found nothing on the travel time along separatrices or on the farthest neighbour.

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
- 2026-12-29 (14:54 PT): status unchanged (STILL OPEN). The bound $M\le2N-4$ is attained for $N=3$, $N=4$ and every $N\ge6$; so the question for which $N$ it is attained is open only for $N=5$. M. Aulbach, D. Markham, M. Murao, New J. Phys. 12 (2010), 073025, Section VI.D: ten global maxima of the same potential for $N=7$ (two poles and a regular pentagon on the equator; quantum information: closest product points of a symmetric state). For the poles and a regular $(N-2)$-gon with large $N$ the number follows from Table 4.1 and Lemma 20(a) of Aulbach's thesis (arXiv:1110.5200), and for every $N\ge6$ from a short computation (sheet N069), after S. H. Rhie, arXiv:astro-ph/0305166 (2003). (Added at 16:29 PT: a second reader checked this with a blind proof and by reading the proof in the paper, `paper/sphere-skeletons/SECOND_CHECK_bipyramid.md`; Theorem 1 of the 2010 paper has the bound $2N-4$ for $N\ge4$ and states with nonnegative coefficients.) Near miss: critically fixed anti-rational maps are classified by plane graphs (Lodge–Luo–Mukherjee, Forum Math. Sigma 10 (2022), Theorem 1.1; Geyer–Hlushchanka, arXiv:2006.10788v5, Theorem A); this does not give the list of the skeletons. See `catalog/recheck/sweep_2026_12_29_older/report.md`, Section 1.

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
