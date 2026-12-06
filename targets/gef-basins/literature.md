# Literature check — target gef-basins (LITERATURE role)

Date: 2026-12-06. Scope: the novelty of the claims in the `NOTE.md` ledger (C1–C6), i.e. of Theorem A (a.s. no saddle–saddle
connections; $\mathbb E\,S(a_0)=8/3$; $\mathbb E^0_{\max}\deg=8$) and Theorem B (loop saddles / double adjacencies with positive
probability, hence $\mathbb E N_0<8/3$, $\mathbb E^0_{\max}M<8$), and of the general principle "mean number of neighbouring cells
$<2\cdot\#\text{saddles}/\#\text{sinks}$ because of loops and multi-edges in the Morse–Smale complex of a random field". Also collects
citable standard references with exact statement numbers (§3).

Conventions. KNOWN = stated or proved in a source we read; the exact statement is quoted. NEW AS FAR AS WE CAN TELL (abbreviated
NEW-AFAWCT) = not found after the searches logged in §5. Every quotation below was checked against the primary text (arXiv PDF or book
text). Summaries produced by the general web search were used only to locate primary texts, never as evidence. Items marked
"(not opened)" were taken from secondary citations; check them before use.

## 1. Verdicts

| Claim | Verdict | Closest prior work |
|---|---|---|
| C1: intensities of saddles $4/(3\pi)$, maxima $1/(3\pi)$, zeros $1/\pi$ | **KNOWN** | Abreu 2022, Theorem 1; Haimi–Koliander–Romero 2022, §6.8 |
| C2: a.s. no saddle–saddle connection | **NEW-AFAWCT** | NSV Lemma 7.3 does not exclude such connections (a curve may terminate at a critical point). Deterministic genericity (Kupka–Smale, Peixoto, Smale) and prevalence (Hunt–Sauer–Yorke; Kaloshin) |
| C3: $\mathbb E S(a_0)=8/3$, $\mathbb E^0_{\max}\deg=8$ (multiplicity counts) | **heuristic KNOWN; rigorous statement NEW-AFAWCT** | NSV §12.3; Nazarov–Sodin ICM 2010 §2.2.3; Abreu 2022 identities (1), (2) and Remark 6; Codis–Pogosyan–Pichon 2018 eq. (9) (Gaussian fields, physics). Tools are standard (Holroyd–Peres Thm 13; Last–Thorisson Thm 4.1, Ex. 4.9) |
| C4 / Theorem B: $\mathbb P(N_0<S_0)>0$, $\mathbb E N_0<8/3$, $\mathbb E^0_{\max}M<8$ | **NEW-AFAWCT** (contradicts what NSV, ICM 2010 and Abreu 2022 assert or expect) | NSV §12.4: the *skeleton* (the graph on maxima) "may have multiple edges and loops", which is a statement about a different graph. Doye–Massen 2005 (deterministic energy landscapes) |
| General principle | qualitative deterministic version **KNOWN / folklore**; strict inequality for a random field **NEW-AFAWCT** | Doye–Massen 2005 (about 30% fewer edges than transition states); De Floriani et al. 2015 ("not necessarily distinct"). Codis et al. 2018 assert *equality* for Gaussian fields |
| C6: tails of $N_z$, $M$ (NSV Question 12.4) | no prior result found (open) | NSV Thm 1.3 (basin-diameter tails), Thm 1.4 (long gradient curve) |

## 2. Evidence, claim by claim

### C1 (intensities): KNOWN
- **L. D. Abreu**, "Local maxima of white noise spectrograms and Gaussian entire functions", J. Fourier Anal. Appl. 28 (2022),
  DOI 10.1007/s00041-022-09979-7, arXiv:2210.06721. **Theorem 1** (verbatim): "All local minima of H(z) are zeros of F(z) and none
  of them is a zero of $\nabla^0_z F(z)$. The remaining critical points of H(z) are zeros of $\nabla^0_z F(z)$. Their average number
  is $N^{crit}=5/3$, which can be divided in an expected average number of $N^{max}=1/3$ local maxima of H(z) and $N^{sadd}=4/3$
  saddle points." Here $H$ is the Gaussian-weighted modulus of the GEF $F$, so its critical points are those of $U$.
  - *Normalization.* The densities are taken with respect to $d\nu=dz/\pi$ (eq. (2.11)), with $N^{zer}=1$. Per unit Lebesgue area
    they are therefore $4/(3\pi)$, $1/(3\pi)$, $1/\pi$, exactly as in `NOTE.md` §2.
  - *Erratum (does not affect ratios).* The sentence right after Theorem 1 says "$\mathbb E(X_{max}(\Omega))=\frac13|\Omega|$" for the
    Lebesgue measure $|\Omega|$; with $d\nu=dz/\pi$ this should be $|\Omega|/(3\pi)$. This confirms the remark in ledger entry
    2026-12-05 22:40. The ratios $8/3$ and $8$ are unaffected.
  - Kac–Rice is used through Adler–Taylor and Azaïs–Wschebor.
- **A. Haimi, G. Koliander, J. L. Romero**, "Zeros of Gaussian Weyl–Heisenberg functions and hyperuniformity of charge",
  J. Stat. Phys. 187 (2022), no. 3, DOI 10.1007/s10955-022-02917-3, arXiv:2012.12298, **§6.8** (for $A=e^{-|z|^2/2}|G|=e^U$):
  "the first intensity of the local maxima of A is 1/3 · 1/π whereas that of the saddle points is 4/3 · 1/π. While the calculation of
  first intensities of different kinds of critical points of G is well-known — they follow for example as the limit of more precise
  results for polynomial spaces in [12, Corollary 5] — ...".
  - [12] is Douglas–Shiffman–Zelditch, "Critical points and supersymmetric vacua I", Comm. Math. Phys. 252 (2004) 325–358.
  - HKR's own derivation is direct for the GEF (their Theorem 1.8 with $q=2$, plus the charge Theorem 1.12), so it respects the
    `NOTE.md` §5 ban on using DSZ without a limiting argument.
- Restated (no basin content) in:
  - Haimi–Odelius–Romero, arXiv:2510.06821 (2025), which also says "(Critical points of index zero almost surely do not occur.)";
  - Feldheim–Haimi–Koliander–Romero, Probab. Theory Related Fields (2026), DOI 10.1007/s00440-026-01512-x, arXiv:2406.20003;
  - Abreu–Shirai, arXiv:2605.17296 (2026), Remark 5.3.
- A self-contained derivation as in `NOTE.md` §2 (critical points are the zeros of the Gaussian field $f'-\bar z f$) is a direct
  application of Azaïs–Wschebor Theorems 6.2 and 6.4 (§3.1).

### C2 (a.s. no saddle–saddle connection): NEW-AFAWCT
- **NSV does not exclude it.** F. Nazarov, M. Sodin, A. Volberg, "Transportation to random zeroes by the gradient flow", GAFA 17 (2007)
  887–935, DOI 10.1007/s00039-007-0613-z, arXiv:math/0510654.
  - Lemma 7.3(i): "each oriented curve Γ has a starting point s(Γ) ∈ Crit(U) and a terminating point t(Γ) ∈ U^{-1}{−∞} ∪ Crit(U)".
  - Proof of the partition theorem: "We call a gradient curve Γ singular if t(Γ) ∈ Crit U. ... each saddle point of U serves as a
    terminating point for 2 singular curves."
  - Nothing prevents a curve leaving a saddle from terminating at another saddle. (§8.1 indexes "the angular coordinates
    α_1<…<α_s of the gradient curves that connect the saddle points on ∂B(a) with the sink a", i.e. it counts with multiplicity,
    like $S(a)$.)
- **No almost-sure statement for random potentials was found.**
  - Searches combining "saddle connection(s)" with Gaussian or random field: 0 relevant hits (§5). The 42 OpenAlex full-text hits for
    "no saddle connections" + "almost surely" all concern translation surfaces, where "saddle connection" means a straight segment
    between cone points.
  - "Kupka–Smale" + random: 0 hits (OpenAlex); the 22 arXiv abstracts mentioning Kupka–Smale do not concern random fields.
  - "Morse–Smale" + "almost surely": 2 OpenAlex hits (urn processes; a discretization algorithm) and 1 arXiv hit (algorithm
    convergence), none relevant.
- **Closest prior work.**
  1. *Deterministic genericity.* Smale 1961 (gradient Morse–Smale systems), the Kupka–Smale theorem (Palis–de Melo Ch. 3), Peixoto
     1962 (surfaces). These are Baire-category statements on compact manifolds. A Gaussian law can charge meagre sets, so they say
     nothing about probability.
  2. *Prevalence.* Hunt–Sauer–Yorke, Bull. Amer. Math. Soc. 27 (1992) 217–238; Kaloshin, "Prevalence in the space of finitely smooth
     maps", Funct. Anal. Appl. 31 (1997) 95–99; Kaloshin's prevalent Kupka–Smale theorem (Doklady; not opened); the survey by
     Hunt–Kaloshin, Handbook of Dynamical Systems vol. 3 (2010), DOI 10.1016/S1874-575X(10)00310-3. "Almost every member of
     finite-parameter probe families" is the closest measure-theoretic analogue. The route in ledger entry 2026-12-05 22:40 (lines
    $f+th$, Fubini, Cameron–Martin quasi-invariance) is a Gaussian version of this idea, applied to a non-compact, singular planar
    flow.
  3. *Generic transversality for PDE.* Brunovský–Joly–Raugel, arXiv:1906.07667 (scalar parabolic equations).
  4. *Bulinskaya-type lemmas for Gaussian fields.* Azaïs–Wschebor Prop. 1.20 and Prop. 6.11; Adler–Taylor Lemmas 11.2.10–11.2.11
     and Cor. 11.3.2 (a.s. Morse). These exclude *pointwise* degenerate events (for example degenerate critical points). A saddle
     connection is a *non-local* codimension-one event (an unstable separatrix landing on a stable separatrix), so these lemmas do not
     give C2. This is why C2 needs a new argument.
  5. *Codimension-one gradient bifurcations.* Palis–Takens (1983): saddle-node and saddle-connection types. Deterministic.
- Tool for the splitting derivative (Melnikov): Perko §4.10 Lemma 2 and Lichardová 2000 (§3.5). For $-\nabla U$ one has
  $\operatorname{div}(-\nabla U)=2$ off the zeros, which gives the weight $e^{-2\tau}$ in the ledger's formula.

### C3 (mass transport, $8/3$ and $8$): heuristic KNOWN, rigorous version NEW-AFAWCT
- **Heuristic statements.**
  - NSV §12.3 (quoted in `NOTE.md` §1): "Heuristically, since almost surely each saddle point is connected with two sinks, EN_z = 2 ·
    ...", and for $M$, "we expect that its average equals 8".
  - Nazarov–Sodin, "Random complex zeroes and random nodal lines", Proc. ICM 2010, Vol. III, 1450–1484,
    DOI 10.1142/9789814324359_0106, arXiv:1003.4237, §2.2.3: repeats the "Clearly" sentence, then "This suggests that EN_z = 8/3" and
    "we expect that its average equals 8".
  - Abreu 2022, §3: "Since almost surely each saddle is connected with two zeros, at least heuristically, we have:
    $\mathbb EN_z \overset{(1)}{=} 2\,\frac{\text{expected average number of saddle points}}{\text{expected number of zeros}}$" $=8/3$,
    and (2) $\mathbb EN_z^{max}=8$. **Remark 6**: "To provide an answer for the questions in [53] it is necessary to show the
    identities (1) and (2)."
  - **Codis, Pogosyan, Pichon**, "On the connectivity of the cosmic web: theory and implications for cosmology and galaxy formation",
    MNRAS 479 (2018), DOI 10.1093/mnras/sty1643, arXiv:1803.11477, §3.3.1, eq. (9): "Since every saddle point is connected to two and
    only two peaks and each peak to κ saddles, the mean connectivity of a peak simply reads ⟨κ⟩ = 2n̄_sad/n̄_max, which for GRF ... is
    exactly 4 in 2D and ≈6.11 in 3D." Their "connectivity" counts saddles on the boundary of a peak patch (an incidence count, like
    $\deg$). The abstract reads it as a neighbour count: "on average the nodes are connected to exactly κ=4 neighbours in two
    dimensions". Heuristic: there is no mass-transport argument and no treatment of saddle connections.
- **Rigorous version: not found.** None of the 159 works citing NSV, ICM 2010, Abreu 2022, Holden–Peres–Zhai,
  Chatterjee–Peled–Peres–Romik (Annals) or Haimi–Koliander–Romero addresses $N_z$, $S$, $M$ or $\deg$ (§5.1). Abreu's own
  acknowledgment thanks M. Sodin "for clarifying the current (open) status of the questions in [53, 12.3]".
- **Tools are standard.** Holroyd–Peres 2005, Theorem 13; Last–Thorisson 2009, Theorem 4.1 and Example 4.9, eq. (4.12); Neveu's
  exchange formula (Last–Thorisson Remark 3.7, eq. (3.9)). The new input is C2, plus using the correct incidence count $S$ instead
  of $N$.
  - Holroyd–Peres Theorem 13 assumes the allocation is a function of the point process alone. NSV's allocation depends on the whole
    function $f$, so cite Last–Thorisson Example 4.9 (general stationary system $(\Omega,\theta)$).
  - The flow is $\theta_w f(z)=f(z+w)e^{-z\bar w-|w|^2/2}$, which preserves the law of $f$ and satisfies $U_{\theta_w f}=U_f(\cdot+w)$.
    For the invariance of the law, `NOTE.md` §2 cites Sodin–Tsirelson ("Random complex zeroes, I. Asymptotic normality", Israel J.
    Math. 144 (2004) 125–149; not opened).
  - We did not find in print the explicit consequence "the configuration seen from the sink of $B_0$ is Palm-distributed" for the NSV
    allocation. HKPV Ch. 8 avoids Palm measures, and Last–Thorisson cite only Chatterjee–Peled–Peres–Romik. It is a direct corollary
    of the two theorems above and should be presented as such, not claimed as new.

### C4 / Theorem B (loop saddles, double adjacency, strict inequalities): NEW-AFAWCT
- **Every source that discusses $N_z$ asserts or assumes equality with the saddle count.**
  - NSV §12.3: "Clearly, N_z equals the number of saddle points of the potential U connected with the sink a_z by gradient curves."
  - ICM 2010 §2.2.3: the same sentence.
  - Abreu 2022, §3: "$N_z$ is the number of basins neighbors of $B(a_z)$, which equals the number of saddle points of $U(z)$ connected
    by gradient curves to $a_z$".
  - Codis et al. 2018 (Gaussian fields, peaks): see C3.
  - No source mentions a saddle whose two descending separatrices end at the same sink, or two saddles joining the same pair of
    sinks, for the GEF or for any random field.
- **NSV's remark is about a different graph.** NSV §12.4 (verbatim): "By the skeleton of the gradient flow we mean the connected
  planar graph with vertices at local maxima of U and edges corresponding to the boundary curves of the basins. The graph may have
  multiple edges and loops." Then Question 12.5 ("Are there any non-trivial topological restrictions on finite parts of the skeleton
  that hold almost surely?") and Question 12.6. ICM 2010 repeats this and adds "We do not know whether there are any non-trivial
  topological restrictions on finite parts of the skeleton that hold almost surely."
  - This concerns the skeleton $S$ (maxima), not the zero-adjacency graph $D$, and nothing is proved about positive probability.
  - Under planar duality, a loop of $D$ is a *bridge* of $S$, and a pair of parallel edges of $D$ is a *2-edge cut* of $S$ (for
    example the two edges at a degree-2 maximum). Neither phenomenon is discussed anywhere.
  - Answering Question 12.5 negatively for these patterns (bridges and 2-edge cuts in $S$ occur with positive probability) is a
    by-product of Theorem B that could be stated.
- **Holden–Peres–Zhai** (Ann. Probab. 49 (2021), DOI 10.1214/20-aop1452, arXiv:1704.08238), Theorem 4: "If N ∈ ℕ ∪ {∞} denotes the
  number of local maxima of U, then for some universal constant C > 0 we have n/(C log n) ≤ E[N] ≤ Cn/log n". This "addresses a
  question of Nazarov, Sodin, and Volberg [NSV07, Question 12.6]" (sphere, $n$ uniform points). Nothing on loops, multi-edges or
  neighbour counts.
- **Methodological precedents** for "explicit function + robustness under small analytic perturbations + positive Gaussian
  probability":
  - NSV §9.1 (lower bound in Theorem 1.3) uses $F(z)=\frac{z^n}{\sqrt{n!}}(1+\frac{z}{10R})$ and the persistence of a long gradient
    curve under perturbations $H$ with $|H/F|\le R^{-2}$ on an annulus. NSV §12.3 even suggests "the analysis of perturbations of the
    polynomial $z^n-1$" for tails of $M$.
  - For nodal sets: Nazarov–Sodin 2009, Sarnak–Wigman 2019, Canzani–Sarnak 2019 (§3.7).
- Verdict: the statement that $N_0<S_0$ with positive probability, and hence that $\mathbb EN_z=8/3$ (Question 12.3 as literally
  posed) and $\mathbb EM=8$ fail, is NEW-AFAWCT.

### General principle (neighbours < 2·saddles/sinks because of loops and multi-edges)
- **Deterministic, qualitative: known or folklore.**
  - Computational topology: De Floriani, Fugacci, Iuricich, Magillo, "Morse complexes for shape segmentation and homological analysis:
    discrete models and algorithms", Computer Graphics Forum (2015) (bibliographic details not re-checked): "each 1-saddle is
    connected to exactly two minima ... not necessarily distinct".
  - Morse–Smale graphs of convex bodies (Domokos–Lángi–Szabó, arXiv:1204.5494; Ludmány–Domokos, arXiv:2303.05285): configurations
    where "both stable–saddle isolated integral curves" of a saddle end at the same stable point, giving parallel edges in their
    graph.
  - Energy landscapes: **J. P. K. Doye, C. P. Massen**, "Characterizing the network topology of the energy landscapes of atomic
    clusters", J. Chem. Phys. 122 (2005) 084105, DOI 10.1063/1.1850468, arXiv:cond-mat/0411144 (verbatim): "self-connections and
    multiple edges are also excluded, even though there are transition states that mediate degenerate rearrangements between
    permutational isomers of the same minimum, and there can be more than one geometrically distinct transition state connecting two
    particular minima. As a consequence of these exclusions the number of edges in our networks, so defined, is roughly 30% less than
    the total number of transition states for the larger clusters." (See also Doye, Phys. Rev. Lett. 88 (2002) 238701,
    arXiv:cond-mat/0201430.) This is the same phenomenon (loops and multi-edges in the minima–transition-state graph), documented
    empirically for deterministic potential energy surfaces.
- **Random fields: the literature asserts equality.** Codis et al. 2018 (above) and NSV, ICM 2010, Abreu 2022.
- **Stochastic geometry cannot see it.** The classical planar mean-value relations (Schneider–Weil Theorem 10.1.6) are for convex,
  face-to-face cells, and two convex cells share at most one edge. Weiss–Cowan 2011 also treat convex cells. Schneider–Weil's notes to
  §10.1 point to Weiss–Zähle, Zähle and Leistritz–Zähle for non-convex cells (not opened).
- Verdict: a rigorous strict inequality for a random field is NEW-AFAWCT. The deterministic possibility, and its empirical size in
  energy landscapes, should be acknowledged (Doye–Massen 2005).

### C6 (tails, Question 12.4): no prior result found
- NSV Theorem 1.3: $ce^{-CR(\log R)^{3/2}}\le\mathbb P\{\operatorname{diam}(B_z)>R\}\le Ce^{-cR(\log R)^{3/2}}$. Theorem 1.4 (long
  gradient curve): $\mathbb P\{\exists$ gradient curve joining $\partial Q(0,R)$ and $\partial Q(0,2R)\}\le Ce^{-cR(\log R)^{3/2}}$.
  These are the natural inputs for upper tails of $S$ and $N$.
- The open problems of Holden–Peres–Zhai (§9) concern basin diameters and matchings, not neighbour counts.

## 3. Standard references with exact statement numbers

### 3.1 Kac–Rice
- **J.-M. Azaïs, M. Wschebor**, *Level Sets and Extrema of Random Processes and Fields* (2009).
  - **Theorem 6.2** (Rice formula for the expectation): $Z:U\to\mathbb R^d$ ($U\subset\mathbb R^d$ open), assuming (i) $Z$ is Gaussian,
    (ii) a.s. $C^1$ paths, (iii) $\mathrm{Var}\,Z(t)\succ0$, and (iv) $\mathbb P\{\exists t\in U: Z(t)=u,\ \det Z'(t)=0\}=0$. Then
    $\mathbb E N_u(Z,B)=\int_B\mathbb E(|\det Z'(t)|\mid Z(t)=u)\,p_{Z(t)}(u)\,dt$.
  - **Theorem 6.3**: $k$-th moments.
  - **Theorem 6.4**: expected number of weighted roots. Use it to separate saddles from maxima through the sign of the Hessian.
  - **Proposition 6.5**: sufficient conditions for (iv), namely bounded density of $Z(t)$ near $u$ and $C^2$ paths.
  - **Proposition 1.20**: Bulinskaya's lemma. **Proposition 6.11**: its generalization.
  - §1.4 and Theorem 6.7: non-Gaussian $Z=H(Y)$.
  - Apply to the Gaussian field $F=f'-\bar z f$ viewed as a map $\mathbb R^2\to\mathbb R^2$.
- **R. J. Adler, J. E. Taylor**, *Random Fields and Geometry* (2007), DOI 10.1007/978-0-387-48116-6.
  - **Theorem 11.2.1**: expectation metatheorem.
  - **Corollary 11.2.2**: Gaussian case, assuming non-degenerate $(f(t),\nabla f(t),g(t))$ and the modulus condition (11.2.5).
  - **Lemma 11.2.11**: a.s. no $t$ with $f(t)-u=\det\nabla f(t)=0$.
  - **Corollary 11.3.2**: a centered Gaussian field with non-degenerate $(f_i,f_{ij})$ is a.s. Morse.
  - **Theorem 11.5.1**: higher moments.

### 3.2 Mass transport and Palm theory in $\mathbb R^d$
- **A. E. Holroyd, Y. Peres**, "Extra heads and invariant allocations", Ann. Probab. 33 (2005) 31–52, DOI 10.1214/009117904000000603,
  arXiv:math/0306402.
  - Lemma 11: mass transport.
  - Eq. (8): Palm version $\mathbb E\int_B f(T^{-s}\Pi)\,\Pi(ds)=L(B)\,\mathbb E f(\Pi^*)$.
  - **Theorem 13**: "Let Ψ be an allocation rule for Π. The random variable Y = Ψ_Π(0) is a nonrandomized extra head scheme for Π if
    and only if Ψ is balanced."
  - Lemma 14.
  - Hypotheses: an ergodic simple point process, and an allocation that is a function of the point configuration.
- **G. Last, H. Thorisson**, "Invariant transports of stationary random measures and mass-stationarity", Ann. Probab. 37 (2009)
  790–813, DOI 10.1214/08-AOP420, arXiv:0906.2062.
  - Theorem 3.6: transport property of Palm measures.
  - **Remark 3.7**: Neveu's exchange formula (3.9).
  - Remark 3.8, eq. (3.11): mass-transport principle for random measures on Abelian groups.
  - **Theorem 4.1**: $T$ is $(\xi,\eta)$-balancing iff $\mathbb E_{P_\xi}\int f(\theta_t)\,T(0,dt)=\mathbb E_{P_\eta}f$.
  - Corollary 4.7.
  - **Example 4.9, eq. (4.12)**: a balancing allocation rule $\tau$ gives $\mathbb P(\theta_\tau\in\cdot)=P^*_\eta$. They note that
    "the special case $G=\mathbb R^d$ is Theorem 9.1 in [Last 2010] ... a slight generalization of Theorem 13 in [Holroyd–Peres]".
  - Setting: a general stationary system $(\Omega,\theta)$, so the allocation may depend on all of $f$.
- **D. Gentner, G. Last**, "Palm pairs and the general mass-transport principle", Math. Z. 267 (2011) 695–716,
  DOI 10.1007/s00209-009-0642-4.
- G. Last, "Modern random measures: Palm theory and related models", in *New Perspectives in Stochastic Geometry* (2010), Theorem 9.1
  (not opened).
- **I. Benjamini, R. Lyons, Y. Peres, O. Schramm**, "Group-invariant percolation on graphs", GAFA 9 (1999) 29–66,
  DOI 10.1007/s000390050080. §3 states the "Mass-Transport Principle" for graphs; **Corollary 3.5** covers unimodular graphs. This is
  the discrete prototype; for $\mathbb R^d$ cite Holroyd–Peres and Last–Thorisson.
- **R. Schneider, W. Weil**, *Stochastic and Integral Geometry* (2008): Theorem 3.3.2 (explicit Palm distribution), Theorem 3.3.3
  (refined Campbell theorem).

### 3.3 Palm theory for stationary tessellations
- **Schneider–Weil** (2008), §10.1.
  - **Definition 10.1.1**: a mosaic is a countable system of convex polytopes. Face-to-face condition (10.2).
  - **Theorem 10.1.6** (planar stationary mosaic): (a) $\gamma^{(1)}=\gamma^{(0)}+\gamma^{(2)}$; (b) $n_{02}=2+2\gamma^{(2)}/\gamma^{(0)}$,
    $n_{20}=2+2\gamma^{(0)}/\gamma^{(2)}$; (e) $3\le n_{02},n_{20}\le6$, with $n_{02}=3$, $n_{20}=6$ for normal mosaics.
  - Notes to §10.1: the relations are due to Matschinski, Ambartzumian, Cowan, Mecke, Radecke and Møller; the book follows
    Møller (1989). "Extensions to mosaics with not necessarily convex cells are found in Weiss and Zähle, Zähle, Leistritz and Zähle."
  - *Caveat*: NSV basins are curved and non-convex, skeleton vertices can have degree 1 or 2, and cells can share several edges, so
    Theorem 10.1.6 does not apply as stated. Use the mass transport of §3.2 directly.
- **J. Møller**, *Lectures on Random Voronoi Tessellations*, Lecture Notes in Statistics 87 (1994), DOI 10.1007/978-1-4612-2652-9,
  Ch. 3 "Stationary Voronoi tessellations" (pp. 43–82): §3.2 "Palm measures and intensities of cells and facets", §3.3 "Mean value
  relations". Also J. Møller, "Random tessellations in $\mathbb R^d$", Adv. Appl. Probab. 21 (1989) 37–73 (exchange-formula approach;
  not opened).
- **V. Weiss, R. Cowan**, "Topological relationships in spatial tessellations", Adv. Appl. Probab. 43 (2011) 963–984: adjacency
  defined through Palm distributions; convex cells.

### 3.4 Gaussian measures: Cameron–Martin and support
- **V. I. Bogachev**, *Gaussian Measures*, Math. Surveys Monogr. 62 (1998), DOI 10.1090/surv/062.
  - **Corollary 2.4.3** (Cameron–Martin formula): for $h=R_\gamma(g)$, $\gamma_h\sim\gamma$ with density
    $\exp(\hat h(x)-\frac12|h|^2_{H(\gamma)})$.
  - **Theorem 2.4.5**: $\gamma_h\perp\gamma$ if $|h|_{H(\gamma)}=\infty$ and $\gamma_h\sim\gamma$ if $|h|_{H(\gamma)}<\infty$; hence
    $H(\gamma)=\{h:\gamma_h\sim\gamma\}$.
  - **Theorem 3.6.1**: "Let γ be a Radon Gaussian measure on a locally convex space X. Then the topological support of γ coincides
    with the affine subspace $a_\gamma+\overline{H(\gamma)}$" (closure in $X$).
  - Definition 3.6.2: non-degenerate means the support is all of $X$.
- Application to the GEF (standard, derivation ours). The law of $f$ on the Fréchet space of entire functions (compact-open topology)
  is a centered Radon Gaussian measure whose Cameron–Martin space is the Fock space (reproducing kernel $e^{z\bar w}$). Polynomials lie
  in it and are dense, so the support is everything: $\mathbb P(\sup_{D_{R+1}}|f-g|<\varepsilon)>0$ for every entire $g$, and Cauchy
  estimates upgrade this to $C^2(D_R)$-closeness. An elementary proof (independent coefficients plus Taylor truncation) avoids the
  general theory. Theorem 2.4.5 gives the quasi-invariance under $f\mapsto f+th$ ($h$ a polynomial) used in C2.

### 3.5 Structural stability, Kupka–Smale, Melnikov
- **J. Palis, W. de Melo**, *Geometric Theory of Dynamical Systems: An Introduction* (1982), DOI 10.1007/978-1-4612-5703-5.
  - Ch. 2: §6 invariant manifolds (stable manifold theorem); §7 the λ-lemma (inclination lemma).
  - **Ch. 3** "The Kupka–Smale theorem" (pp. 91–114), §3 transversality of the invariant manifolds.
  - **Ch. 4** "Genericity and stability of Morse–Smale vector fields" (pp. 115–188): §1 Morse–Smale vector fields and structural
    stability; §2 density of Morse–Smale fields on orientable surfaces (Peixoto).
  - Theorem numbers inside the chapters were not checked.
  - *Caveat*: these are compact-manifold statements. For the local persistence used in C4 (hyperbolic saddles persist; local
    separatrices depend continuously on the field; a separatrix entering an open attracting region of a sink persists; sinks move by
    Hurwitz), argue directly on a compact piece of the plane.
- M. M. Peixoto, "Structural stability on two-dimensional manifolds", Topology 1 (1962) 101–120. S. Smale, "On gradient dynamical
  systems", Ann. Math. 74 (1961) 199–206. J. Palis, S. Smale, "Structural stability theorems", Proc. Sympos. Pure Math. 14 (1970)
  (not opened).
- **L. Perko**, *Differential Equations and Dynamical Systems*, 3rd ed. (2001), §4.10 "Global bifurcations of systems in
  $\mathbb R^2$".
  - **Lemma 2**: for an analytic family $\dot x=f(x)+\varepsilon g(x,\varepsilon,\mu)$ with a saddle separatrix loop $\gamma_0$, the
    distance between the separatrices along the normal at $\gamma_0(0)$ is analytic near $\{0\}\times\mathbb R^m$ and equals
    $\varepsilon M(\mu)/|f(\gamma_0(0))|+O(\varepsilon^2)$, with
    $M(\mu)=\int_{-\infty}^{\infty}e^{-\int_0^t\nabla\cdot f(\gamma_0(s))ds}\,f(\gamma_0(t))\wedge g(\gamma_0(t),0,\mu)\,dt$.
  - Theorem 3 (persistence at simple zeros of $M$). §4.9 covers Melnikov's method in general.
  - This also gives the analytic dependence of separatrix positions on parameters, which is the "joint dependence of local unstable
    manifolds on parameters" flagged as cited-not-proved in the ledger.
- **H. Lichardová**, "Saddle connections in planar systems", Arch. Math. (Brno) 36 (2000), no. 5, 507–512: the same first-order
  formula $d(\varepsilon,\alpha)=\varepsilon M(\alpha)/|f(p)|+O(\varepsilon^2)$ for connections between two saddles, plus existence
  at simple zeros (Theorem 1).

### 3.6 Prevalence (closest probabilistic genericity)
Hunt–Sauer–Yorke (1992); Kaloshin (1997); Hunt–Kaloshin (2010). See C2 for details.

### 3.7 Positive probability of a stable local configuration (precedents)
- F. Nazarov, M. Sodin, "On the number of nodal domains of random spherical harmonics", Amer. J. Math. 131 (2009), no. 5, 1337–1357,
  arXiv:0706.2409 (barrier method).
- P. Sarnak, I. Wigman, "Topologies of nodal sets of random band-limited functions", Comm. Pure Appl. Math. 72 (2019), no. 2,
  275–342, DOI 10.1002/cpa.21794, arXiv:1312.7858.
- Y. Canzani, P. Sarnak, "Topology and nesting of the zero set components of monochromatic random waves", Comm. Pure Appl. Math. 72
  (2019), no. 2, 343–374, DOI 10.1002/cpa.21795, arXiv:1701.00034.
- NSV §9.1 (see C4).

## 4. Remarks for the write-up
1. Attribute the densities to Abreu 2022, Theorem 1 and HKR 2022, §6.8. Mention Abreu's factor-$\pi$ slip only if the normalization
   is discussed.
2. Credit the heuristic $8/3$ and $8$ to NSV §12.3, ICM 2010 §2.2.3 and Abreu 2022 (1), (2). Present Theorem A as making the
   heuristic rigorous *for the incidence counts* $S$ and $\deg$, with C2 as the genuinely new ingredient. Present the mass transport
   as a routine application of Last–Thorisson Example 4.9.
3. For Theorem B, quote NSV's "Clearly" sentence and Abreu's "which equals the number of saddle points" sentence. Point out that
   NSV §12.4 already allows loops and multi-edges in the skeleton, and that Theorem B shows bridges and 2-edge cuts in the skeleton
   occur with positive probability (relevant to Question 12.5).
4. Cite Codis–Pogosyan–Pichon 2018 eq. (9) as a physics instance of the same identification for Gaussian random fields, and
   Doye–Massen 2005 as an empirical deterministic instance of the gap.
5. Do not cite Schneider–Weil Theorem 10.1.6 as applicable: its convexity and face-to-face hypotheses fail for basins.

## 5. Search log (queries and hit counts)

### 5.1 OpenAlex citing works (`filter=cites:<Wid>`), with titles and abstracts
| Anchor | OpenAlex id | Citers returned |
|---|---|---|
| NSV 2007 | W2080797741 | 71 (record lists 74) |
| Nazarov–Sodin ICM 2010 | W2158396684 | 38 |
| Abreu 2022 | W4309583150 | 11 |
| Holden–Peres–Zhai 2021 | W2609565119 | 8 |
| Chatterjee–Peled–Peres–Romik, Annals 2010 | W2163363405 | 44 |
| Haimi–Koliander–Romero 2022 | W3115928068 | 17 |
| **Total unique** | | **159** |

Screening: titles and abstracts were matched against
`saddle|basin|neighbo|skeleton|Morse|gradient|separatri|critical point|maxim|allocation`, then every title was reviewed by hand.
None of the 159 works addresses $N_z$, $M$, $S$, $\deg$, saddle connections, or loops and multi-edges of either graph. The keyword hits
were full-text checked:
- Abreu 2022.
- Haimi–Odelius–Romero 2025, Feldheim–Haimi–Koliander–Romero 2026, Abreu–Shirai 2026: densities only.
- Pascal–Bardenet survey (arXiv:2402.19172): only "minimal grid neighbours" for locating zeros.
- Holden–Peres–Zhai 2021: Theorem 4, maxima count.
- Chatterjee–Peled–Peres–Romik, GAFA 2010 (arXiv:0903.4647): no saddle or neighbour content.
- Sodin–Wennman–Yakir I and II (arXiv:2210.09882, 2211.01312): no basin content.
- Grid-based zero-detection papers ("neighbo" = grid neighbours).
The other citers of Abreu 2022 (Pascal–Bardenet 2022; Halvdansson ×2; Moukadem–Pascal–Courbot–Juillet 2025; Wahlberg 2025;
Poinas–Bardenet 2026; Colominas–Meignen–Miramont–Nahon 2026; two engineering papers) contain no basin content.

### 5.2 OpenAlex searches
| Query (full text unless noted) | Hits |
|---|---|
| "saddle connections" "Gaussian random field" | 0 |
| "saddle connection" "random field" | 5 (irrelevant) |
| "no saddle connections" "almost surely" | 42 (all translation surfaces) |
| "saddle connections" "almost surely" gradient | 5 (incl. Brunovský–Joly–Raugel) |
| "Gaussian entire function" "saddle points" basins | 4 (Abreu, NSV, ICM, an unrelated paper) |
| "Gaussian entire function" "number of neighbours" | 0 |
| "gradient flow" "Gaussian entire function" neighbours basins saddle | 2 (NSV, ICM) |
| "Morse-Smale" "Gaussian random field" | 25 (cosmology / topological data analysis; none on loops or neighbours) |
| "Morse-Smale complex" "random field" saddle minima neighbors | 9 |
| "basins" "neighbours" "saddle" "Gaussian entire" | 2 |
| title/abstract: Morse-Smale random field | 6 |
| title/abstract: Morse-Smale Gaussian | 8 |
| title/abstract: "saddle connections" random | 11 |
| title/abstract: "Kupka-Smale" prevalent | 2 |
| title/abstract: "Kupka-Smale" random | 0 |
| title/abstract: catchment basins random surface neighbours | 2 (irrelevant) |
| title/abstract: basins of attraction random potential number of neighbors | 0 |
| title/abstract: "gravitational allocation" | 8 |
| title/abstract: spectrogram "local maxima" white noise | 2 |
| title/abstract: spectrogram zeros Gaussian analytic functions | 14 |
| title/abstract: "critical points" "Gaussian entire function" | 4 |
| title/abstract: connectivity cosmic web peaks saddle points | 1 |
| title/abstract: skeleton random field saddle maxima separatrices | 0 |
| title/abstract: "Morse-Smale" "almost surely" | 2 (urn processes; discretization) |
| title/abstract: "heteroclinic" "Gaussian" random field gradient | 0 |

### 5.3 arXiv
Export API (abstract field), stopped early by rate limiting:

| Query | Hits |
|---|---|
| "saddle connections" AND random | 8 |
| "saddle connections" AND Gaussian | 0 |
| "saddle-saddle" AND random | 1 |
| "Morse-Smale" AND random | 5 |
| "saddle connection" AND random | failed |

arXiv search (abstract field unless marked):

| Query | Hits |
|---|---|
| "saddle connection" random | 8 |
| "saddle connections" random | 8 (6 translation surfaces, 2 landscape papers) |
| "saddle connections" Gaussian | 0 |
| "saddle-saddle" random | 1 |
| "saddle connections" gradient generic | 0 |
| "saddle connections" "probability zero" | 0 |
| saddle connection random (unquoted) | 60 (translation surfaces, physics, Abreu 2022, two cosmology papers checked: arXiv:2405.20475, 2309.11558; irrelevant) |
| "Morse-Smale" random | 5 |
| "Morse-Smale" Gaussian | 2 |
| "Morse-Smale complex" random | 1 |
| "Morse-Smale complex" "Gaussian" | 1 (arXiv:1908.01619, Betti numbers) |
| "Morse-Smale" "almost surely" | 1 (algorithm convergence) |
| "Morse-Smale" "random function" | 0 |
| "Morse-Smale" "Kac-Rice" | 0 |
| "Morse-Smale" quadrangulation | 1 |
| "Morse-Smale graph" | 2 (Ludmány–Domokos; an unrelated topology paper) |
| "self-loops" "Morse-Smale" | 0 |
| "Morse complex" saddle loop minimum | 0 |
| "random Morse functions" | 2 |
| "random Morse function" saddle connections | 0 |
| "Morse functions" statistics sphere saddles maxima graph random | 0 |
| "separatrix graph" random | 0 |
| separatrices random field | 0 |
| separatrix "Kac-Rice" | 0 |
| "gradient graph" Gaussian random | 0 |
| "Kupka-Smale" | 22 (none on random fields) |
| prevalent "Kupka-Smale" | 1 |
| "structurally stable" "random" gradient | 1 (irrelevant) |
| heteroclinic "random field" | 0 |
| "heteroclinic" random gradient Gaussian | 0 |
| "gradient flow" "Gaussian entire" | 1 (NSV) |
| basins zeros "entire function" gradient | 1 (NSV) |
| "basins of attraction" "Gaussian entire" | 0 |
| basins "Gaussian analytic" | 0 |
| basins zeros gradient random | 3 |
| allocation zeros "Gaussian entire" | 0 |
| gradient allocation zeros Gaussian | 5 (irrelevant) |
| Nazarov Sodin Volberg question | 0 |
| "Nazarov, Sodin" gradient | 0 |
| Nazarov Sodin gradient flow | 0 |
| "gravitational allocation" | 1 (the abstracts of the three gravitational-allocation papers do not contain the phrase; title search finds all 3) |
| Palm "gravitational allocation" | 0 |
| "critical points" "Gaussian entire" | 3 |
| "saddle points" "Gaussian analytic" | 0 |
| spectrogram "local maxima" | 3 |
| spectrogram maxima noise | 5 |
| "saddle points" spectrogram | 1 |
| spectrogram basins attraction | 0 |
| reassignment basins | 1 (irrelevant) |
| reassignment attractors repellers zeros | 0 |
| "catchment basins" random | 1 |
| watershed "Gaussian random field" | 0 |
| watershed adjacency random field | 0 |
| connectivity "cosmic web" saddle | 3 |
| "skeleton" "random field" saddle | 1 (Novikov–Colombi–Doré) |
| "lemniscate tree" | 1 (Epstein–Hanin–Lundberg) |
| basin neighbours saddle | 2 (irrelevant) |
| basins neighbors saddle points random | 0 |
| "number of neighbours" basins | 0 |
| "number of neighbors" basins | 0 |
| "number of neighboring" basins | 0 |
| "gradient lines" random field | 0 |
| "gradient flow" "random field" saddle | 1 (irrelevant) |
| "random potential" "gradient flow" basins saddle | 0 |
| "topological defects" basins zeros saddle Gaussian | 0 |
| "phase singularities" saddles extrema "random wave" connections | 0 |
| "transition state" network "self-loops" minima | 0 |
| "inherent structure" network minima "transition states" degree | 1 |
| "mass transport principle" allocation Palm | 0 |
| "Palm" "mass transport" "point process" balanced allocation | 0 |
| "random tessellation" neighbours edges "typical cell" adjacency | 0 |
| title: "random Weierstrass zeta" | 2 |
| title: "Gravitational allocation" | 3 |

### 5.4 General web search; full-text snippet service
- About 20 general web searches, used only to locate primary texts:
  - the NSV $8/3$ question (found only NSV, ICM 2010, Abreu 2022);
  - saddle connections for Gaussian fields (found only deterministic codimension-one gradient-flow papers);
  - "Gaussian gradient flows are a.s. Morse–Smale": the returned summary cited no source and was discarded;
  - Codis et al. connectivity; Doye networks; watershed void finders; Flandrin's book (×2); Morse–Smale multi-edges; Kaloshin
    prevalence; Weiss–Cowan; Schneider–Weil; HKPV;
  - the reference checks of §3: Azaïs–Wschebor, Adler–Taylor, Bogachev (×2), Palis–de Melo, BLPS, Møller, Perko/Melnikov.
- A full-text snippet-search service was tried with 7 queries (basin neighbours; both descending separatrices to the same minimum;
  saddle connections with probability zero; Morse–Smale multi-edges; watershed neighbours). Every request was rate-limited and
  returned no results.

### 5.5 Documents read (full text or the relevant chapters)
NSV 2007 (§§1, 7–9, 12); Nazarov–Sodin ICM 2010 (§2.2); Abreu 2022; Haimi–Koliander–Romero 2022 (§6.8); Haimi–Odelius–Romero 2025;
Feldheim–Haimi–Koliander–Romero (arXiv:2406.20003); Abreu–Shirai 2026; Pascal–Bardenet survey (arXiv:2402.19172); Holden–Peres–Zhai
2021; Chatterjee–Peled–Peres–Romik, Annals 2010 and GAFA 2010; HKPV, *Zeros of Gaussian Analytic Functions and Determinantal Point
Processes*, Univ. Lecture Ser. 51 (2009), Ch. 8 (nothing on neighbours; avoids Palm measures); P. Flandrin, *Explorations in
Time-Frequency Analysis* (2018), DOI 10.1017/9781108363181, §12.3 (reassignment field $\nabla\log|F|$: maxima attract, zeros repel)
and §15.4 ("All basins of attraction of zeros are of equal area ... Voronoi cells give a fairly good approximation of them"; no
neighbour counts); Flandrin, "On spectrogram local maxima", Proc. ICASSP 2017, DOI 10.1109/icassp.2017.7952903 (randomized
hexagonal model only); Codis–Pogosyan–Pichon 2018; Feldbrugge–van de Weygaert (arXiv:2405.20475); Cadiou et al. (arXiv:2309.11558);
Feldbrugge et al. (arXiv:1908.01619); Doye 2002; Doye–Massen 2005; Ludmány–Domokos 2023; Sodin–Wennman–Yakir I and II;
Holroyd–Peres 2005; Last–Thorisson 2009; BLPS 1999 §3; Schneider–Weil Ch. 3 and §10.1; Weiss–Cowan 2011; Bogachev §§2.4, 3.6;
Azaïs–Wschebor Ch. 6; Adler–Taylor Ch. 11; Perko §§4.9–4.10; Lichardová 2000.

### 5.6 Earlier searches
`catalog/openness/C1_random_zeros.md` (2026-12-06) records:
- OpenAlex cites:W2080797741 → 71; cites:W4309583150 → 11;
- arXiv: basins/gaussian/zeros → 11; basin/zeros/math.PR → 12; saddle/gaussian/entire → 8; critical points/gaussian/entire → 33;
  saddle points/gaussian/math.PR → 27; spectrogram/maxima → 9;
- zbMATH: 1 and 1.
None of these found a treatment of $N_z$ or $M$.
