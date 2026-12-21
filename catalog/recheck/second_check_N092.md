# Second check: N092 (P067-Q19), nodal components of high-energy eigenfunctions on a perturbed sphere

Curated by Paata Ivanisvili.

**Verdict: CONFIRMED, with three precisions.** Sarnak–Wigman, arXiv:1510.08500v2 (= Comm. Pure Appl. Math. 72 (2019), no. 2, 275–342), state in (1.4), crediting Nazarov and Sodin, that on M = (Sⁿ, g) with an arbitrary smooth metric g, the Gaussian window ensemble (frequencies t_j ∈ [T − η(T), T], η → ∞, η = o(T)) has |C(f)| ~ β_{n,α} ω_n (2π)^{−n} Vol(M) Tⁿ "with probability tending to 1". For n = 2 and area 4π this is N(f)/T² → β_{2,1} in probability, with λ = T². The sheet's bullet "Reading (i), plausibly known but not written up" should therefore cite [SW]. The precisions:
1. (1.4) is not a numbered theorem of SW. It is Nazarov–Sodin's law, which follows from NS16 Theorem 3 (convergence in mean). The input for that theorem (tameness) is supplied by SW §2.1. For surfaces, SW Theorem 7.1 with H = S¹ also gives the total count, in L¹.
2. SW's verification of the kernel input assumes η(T) = T^β with 0 < β < 1/2 ("in fact"). Definition (1.3) itself only asks η → ∞, η = o(T).
3. Laplace–Beltrami only: no potential, no rate, no unit windows, no single clusters.

**Recommended literature status: UNCLEAR stays.** The weakest reading of (i), long windows on any smooth metric with convergence in probability, is in print and refereed. The cluster reading, the potential version, the concentration version and reading (ii) are not in print. The replacement LaTeX for the bullet is in §6.

Done Dec 21, 2026, 07:59–08:45 PT, read-only (no git write commands). Third-party sources were kept in `/tmp/n092` only. Statements below are quoted from the arXiv texts named; equation and section numbers are those of the arXiv versions read.

Disclosure: as instructed, from `targets/` I read only the planning note's [SW] entry under "Sources read" and item 3 of "Notes for the coordinator". The read window also showed the adjacent [BMW] entry (about 7 lines). Every BMW statement below was checked independently against arXiv:1901.09000v1.

---

## Q1. What exactly do Sarnak–Wigman prove or state in (1.4) and around it?

**Source.** P. Sarnak, I. Wigman, *Topologies of nodal sets of random band limited functions*, arXiv:1510.08500v2 (v1 28 Oct 2015, v2 17 May 2018; arXiv journal-ref "Communications on pure and applied mathematics (CPAM), 2018"). Published as Comm. Pure Appl. Math. 72 (2019), no. 2, 275–342, DOI 10.1002/cpa.21794. Announcement: same authors and title, arXiv:1312.7858v2 (v2 23 Nov 2014). It works on "a compact smooth connected n-dimensional Riemannian manifold" (M, g), and its eq. (4) is word for word the law (1.4) below. I could not confirm a publication venue for the announcement, so it is cited by arXiv number only.

**Manifold and metric.** §1.1: "Let M = (Sⁿ, g) denote the n-sphere with a smooth Riemannian metric g." The Laplacian is that of g: (1.1) Δφ_i + t_i²φ_i = 0. Remark 1.3: "Though formulated for the sphere with arbitrary smooth metric, Theorem 1.1 holds on general compact smooth Riemannian manifolds with no boundary." **No potential** appears anywhere in the paper.

**Ensembles.** (1.2): f = Σ_{αT ≤ t_j ≤ T} c_j φ_j, with c_j i.i.d. N(0,1) and α ∈ [0,1]. For α = 1, (1.3): f = Σ_{T−η(T) ≤ t_j ≤ T} c_j φ_j, "where η(T) → ∞ with T, and η(T) = o(T)". The proofs use less: §2.1, "Since we assume that η(T) → ∞ (in fact, that η(T) = T^β for some 0 < β < 1/2) and we are content with a bound of O(T^{n−1}) for the remainder, the analysis from [C-H] and [C-H2] is simpler, and we don't need to impose any conditions on M = (Sⁿ, g)."

**The statement (1.4)**, quoted in full from p. 2: "As mentioned above, Nazarov and Sodin have determined the asymptotic law for the cardinality |C(f)| of C(f) as T → ∞. There is a positive constant β_{n,α} depending on n and α (and not on M) such that, with probability tending to 1 as T → ∞, (1.4) |C(f)| ∼ β_{n,α} (ω_n/(2π)ⁿ) Vol(M) Tⁿ, here ω_n is the volume of the unit n-ball. We call these constants β_{n,α} the Nazarov-Sodin constants. Except for n = 1 when the nodal set is a finite set of points and (1.4) can be established by the Kac-Rice formula (β_{1,α} = (1/√3)·√(1+α+α²)), these numbers are not known explicitly."

**Mode of convergence.** As stated, (1.4) is convergence in probability. It also holds in mean:
- §3.1, scale-invariant model: "Nazarov and Sodin proved [So, Theorem 1] that under axioms (ρ1)−(ρ3) on F there exists a constant β = β(F) such that (3.1) E|N_C(F;R)/Vol(B(R)) − β ω_n/(2π)ⁿ| → 0".
- On M, Theorem 7.1: "For every H ∈ H(n−1), G ∈ T we have E|N_C(f,H)/Tⁿ − Vol M · c_{C;g_α}(H)| → 0 …". For n = 2, H(1) is the circle alone (§5: "for α = 1 and n = 2, H(1) consists of a single point"), so N_C(f, S¹) = |C(f)|. Theorem 7.1 therefore gives the total count on (S², g) in L¹.
- Caveat on the proof: Proposition 7.2, which carries Theorem 7.1, "will be proved in §7.4, only in the (most subtle) case [X, +] … the other 3 cases … being proved along similar (but somewhat easier) lines."
- Almost-sure convergence is not claimed on M. After Theorem 3.3: "it is possible to prove that these limits also valid a.s.; however, we were not able to infer the analogues of the latter statement for the Riemannian case (1.2)."

**Whose theorem, and where it is proved.**
- SW call it "Nazarov and Sodin's Theorem (1.4)" (end of §2, p. 13) and give no theorem number or citation at (1.4) itself.
- The proof in print is NS16 Theorem 3, the manifold version for tame parametric Gaussian ensembles. Its conclusion is convergence in mean, via upper expectation: "lim_{L→∞} E*{|L^{−m}∫φ dn_L − ∫φ dn_∞|} = 0". NS16 §1.5.2: "If the manifold X is compact, we can apply the conclusion of Theorem 3 to φ ≡ 1 and to obtain the asymptotics (n_∞(X) + o(1))L^m for the typical (and the mean) total number of nodal components of f_L on X as L → ∞."
- NS16 itself verifies tameness only for two homogeneous examples (§2). It then points to SW: "This list of examples may be continued (see [8, 20, 26, 28])", where NS16 [28] is the SW announcement arXiv:1312.7858.

**Hypothesis verification in print.** NS16 Theorem 3 needs tameness: locally uniform smoothness and non-degeneracy of the scaled kernels, and translation-invariant local limits whose spectral measure has no atoms. SW supply this in §2.1–§2.2:
- (2.1): K_T(x,y) − K_{T′}(x,y) = Tⁿ B_{n,T′/T}(T·d(x,y)) + O(T^{n−1}), uniformly in x, y. This is Hörmander's remainder, "proved without any assumptions on the geodesic flow (see Theorem 4.4 of [Horm])".
- (2.2): the window version, = nη(T)T^{n−1}B_{n,1}(T·d(x,y)) + O(T^{n−1} + η²T^{n−2}(T d(x,y))).
- (2.3): the scaled version at x₀, "and this holds uniformly together with any fixed number of derivatives w.r.t. u and v".
- §3.1: the limiting fields g_{n,α} satisfy (ρ1)–(ρ3), with spectral measure the annulus α ≤ |ξ| ≤ 1, or the sphere for α = 1.
- SW's own proof of Theorem 7.1 (§7) glues these local results directly, following NS16. It is not a black-box citation of NS16 Theorem 3.

**Two harmless slips in SW** (they do not affect (1.4)):
- The reference list gives [C-H2] the title of the APDE 2015 paper (arXiv:1411.0658) with the J. Geom. Anal. 28 (2018) venue, which belongs to arXiv:1602.00730.
- In §2.1, B_n(w) = ∫_{|ξ|≤1} e(⟨w,ξ⟩)dξ matches Hörmander's law only if e(y) = e^{iy} and a (2π)^{−n} factor is understood, whereas §5 uses e(y) = e^{2πiy}. The normalization in (1.4) is right in the e^{i⟨x,ξ⟩} convention. Check for n = 1: zeros of a stationary process with spectral measure uniform on α ≤ |ξ| ≤ 1 have density π^{−1}√((1+α+α²)/3). This equals β_{1,α}·ω_1/(2π) with β_{1,α} as quoted.

**Other restatements found.**
- Beliaev–Wigman, PTRF 172 (2018) 453–492, arXiv:1606.05766v2, (1.6): "For the total number of nodal domains of the band limited functions Nazarov and Sodin proved that for every α ∈ [0,1], n ≥ 2 there exist a constant c(n,α) > 0 … satisfying E|N_Ω(f)/Tⁿ − c(n,α)·Vol_n(M)| → 0". On S², nodal domains = components + 1.
- Gayet–Welschinger, CMP 347 (2016), arXiv:1503.01582v1, introduction: "P. Sarnak and I. Wigman announce a convergence in probability for N_Σ in the case of Laplace-Beltrami operators."

**Match with the planning note's [SW] entry.** All points check: setting (Sⁿ, g) for every smooth g; Remark 1.3; ensembles α ∈ [0,1) plus windows with η → ∞, η = o(T); η = T^β, 0 < β < 1/2 in §2; (1.4) credited to NS; (2.1)–(2.2) with O(T^{n−1}) and no geodesic-flow condition. One addition: the law also holds in mean (NS16 Theorem 3; SW Theorem 7.1 for n = 2).

## Q2. Is the α = 1 constant the constant a of NS09 Theorem 1.1 (= NS10 Theorem 5.7)?

**Yes: a = β_{2,1}.**

**Normalizations.**
- In (1.4) with n = 2: ω_2/(2π)² = π/(4π²) = 1/(4π). With area 4π, |C(f)| ~ β_{2,1}T².
- The window's eigenvalues are t_j² ∈ [(T−η)², T²]. Since η = o(T), λ_j/T² → 1 uniformly in the window, so with λ = T², N(f)/λ → β_{2,1} in probability (and in mean).
- NS09 Theorem 1.1 (arXiv:0706.2409v1; Amer. J. Math. 131 (2009)), on the unit sphere of area 4π: "There exists a constant a > 0 such that, for every ε > 0, we have P{|N(f)/n² − a| > ε} ≤ C(ε)e^{−c(ε)n}". Since λ = n(n+1) ~ n², this is N/λ → a.

**Identification.**
- SW, end of §2.1: "Our discussion above does not apply directly to the interesting special case of M being the standard round sphere Sⁿ and E_{M,1}(T) being the space of spherical harmonics of a given degree. In that case the classical Mehler-Heine asymptotics for Gegenbauer polynomials yield a version of (2.3), and all the results in this paper apply equally well to these "monochromatic waves"."
- So Theorem 7.1 (n = 2, H = S¹) applies to f_n with T = √(n(n+1)) and gives N(f_n)/n² → 4π c_{C;g_1}(S¹) in L¹. The same constant governs the windows on every (S², g) of area 4π. Hence a = 4π c_{C;g_1}(S¹) = β_{2,1}.
- Equivalently, by NS16 Theorem 3(ii)–(iii) the density depends only on the local limit, which is the random plane wave J₀(|u|) for both ensembles (at scale 1/T and 1/n).
- SW do not write "a = β_{2,1}" as a formula. Consistent usage: BW18 §1 treat random spherical harmonics as α = 1 band-limited functions ("N(f_l)/l² converges to the constant 4π·c₀ > 0 in mean"). Priya writes N(F_n)/(4πn²) → c_NS.

**Match with the sheet.** The sentence "so it would be the constant a of Theorem 5.7" is correct, and the hedge can go.

## Q3. Which part of reading (i) is settled?

| Version of (i) | Status | Where |
|---|---|---|
| Long windows, η → ∞, η = o(T); any smooth g on S² (round, Zoll, all metrics near round); V = 0 | **Settled**: N/λ → a in probability and in mean (no rate) | NS16 Thm 3 + §1.5.2 with SW §2.1 (2.1)–(2.3); SW (1.4); SW Thm 7.1 (n = 2, H = S¹); BW18 (1.6). SW check the kernel input for η = T^β, 0 < β < 1/2. For other η → ∞, η = o(T) the same O(T^{n−1}) argument applies, but SW do not write it. |
| Windows [T, T+η], lim inf η > 0, η = o(T) (unit frequency windows); generic g near round | **Ingredients in print, conclusion not stated as a theorem** | CH18 Thm 1; CH20 Remark 3; SZ02 Lemma 6.1; informal statements in CH20 §1.2, CGK25 §1, dCIE21 §1 |
| Single cluster near n(n+1) of −Δ+V on the round sphere (or a Zoll cluster) | **Not found** | – |
| Any window ensemble with exponential (or o(λ^{−1}) lower-tail) concentration | **Not found** (see Q5) | – |

**Unit windows, in detail.** CH20 uses frequencies (Δ_gφ_j = λ_j²φ_j) with windows [λ, λ+1]. A unit frequency window is an eigenvalue window of width ≈ 2√λ_eig, much wider than a cluster.
- CH20 Remark 3 (arXiv:1610.09438v3): "If the set of geodesic loop directions L_{x,x} ⊂ S*_xM through x has measure 0, then x ∈ IS(M, g) by [8, Thm. 1]. This implication also holds if the spectral interval [λ, λ + 1] in the definition of φ_λ is replaced by [λ, λ + η(λ)] with η(λ) = o(λ) and lim inf_{λ→∞} η(λ) > 0. Even for these more general spectral windows, the condition that M is a manifold of isotropic scaling is generic in the space of Riemannian metrics on any smooth compact manifold. See (21) and Section 1.5 for details. By [29, Lem 6.1], the condition that |L_{x,x}| = 0 for all x ∈ M is generic …" Here [8] = CH18, [29] = SZ02, and "manifold of isotropic scaling" includes uniformity in x (Definition 1).
- SZ02 Lemma 6.1 (arXiv:math/0103172v2; Duke 114 (2002)): "There exists a residual set R ⊂ G of metrics such that |L^g_x| = 0 for every x ∈ M when g ∈ R." Here G is the space of C^∞ metrics with the Whitney C^∞ topology. A residual set meets every C^k-neighbourhood of the round metric in a residual set. So a generic metric C^k-close to the round one qualifies.
- The round metric fails (every geodesic from x returns, so L_x is all of S*_xM). Zoll metrics fail, and so do metrics of revolution (the poles are self-focal).
- The combination with NS16 Theorem 3 appears only in words. CH20 §1.2: "In the language of Nazarov-Sodin [23] the asymptotics (11) imply that if M = IS(M, g), then the ensembles RW_λ(M, g) have translation invariant local limits. For ensembles with such translation invariant local limits, Nazarov-Sodin [23], Sarnak-Wigman [28], … prove very interesting results on non-integral statistics of the nodal sets of random waves. Such nodal set statistics include the number of connected components, Betti numbers, and topological types."
- CGK25 §1 (arXiv:2211.09644v2) repeats this with [NS16], [SW19]. de Courcy-Ireland–Eswarathasan (Nonlinearity 34 (2021), arXiv:2005.07179v1, §1): "The results we state for connectivity measures on R² also apply to similar measures on manifolds, in particular corresponding to random spherical harmonics on S² or to monochromatic random waves in geometries satisfying a non-self-focal condition."
- Wigman's survey (arXiv:2206.10020v3, footnote 1): "η(λ) does not need to grow, under some more restrictive assumptions on M of geometric nature, e.g. if the measure of geodesic loop directions through x ∈ M is 0 for a.a. x ∈ M".

**Match with the sheet.** The sheet says the genericity and window-size hypotheses "have not been checked". They are checked in print: residual set, SZ02 Lemma 6.1; windows with lim inf η > 0, η = o(T), CH20 Remark 3. What is missing is a written statement of the conclusion, together with the locally uniform bounds that NS16's tameness needs. CH20 Remark 3 asserts that these hold generically.

## Q4. Potential version (−Δ + V on the round S², clusters or windows)

**No law of large numbers, and no concentration, for nodal component counts of −Δ+V ensembles was found.** Items checked:
- SW19, BW18, Eswarathasan–Wigman (TAMS 373 (2020), arXiv:1910.10784), CH18, CH20, MW26 and BMW21 treat the Laplace–Beltrami operator only.
- Gayet–Welschinger, CMP 347 (2016) 777–797, arXiv:1503.01582v1, treat a general self-adjoint elliptic pseudo-differential operator P bounded from below, so −Δ+V is included, with low-pass ensembles (eigenvalues ≤ L). Theorem 0.1 gives only lim inf_{L→∞} L^{−n/m} E(N_Σ) ≥ c_Σ(P) > 0, and they restrict the SW announcement to "the case of Laplace-Beltrami operators".
- Rivera, *Weighted local Weyl laws for elliptic operators*, arXiv:1801.07598v1: near-diagonal asymptotics, with derivatives, for low-pass kernels of general elliptic ΨDOs. No nodal statement. Publication venue not checked.
- Zelditch, Contemp. Math. 484 (2009) 321–342, arXiv:0803.4334v1, Prop. 2.3: cluster decomposition for Zoll Laplacians, unit windows in the aperiodic case. No potential, no component counts.
- Canzani–Galkowski–Keeler, J. Spectral Theory 15 (2025) 995–1044, arXiv:2211.09644v2, Cor. 1.2 and (1.17): kernel asymptotics for windows centred at Zoll clusters, at points satisfying (1.13). Laplacian only.
- Wigman survey (J. Appl. Comput. Topol. 8 (2024), arXiv:2206.10020v3): nothing on potentials.
- Eswarathasan–Greenleaf–Keeler (arXiv:2411.10401v1; Forum Math. 2026): joint eigenfunctions of quantum completely integrable systems. No component-count law.
- E. Haldane, McGill thesis (2008), DOI 10.82308/22192: perturbs single spherical harmonics into eigenfunctions of Δ + tV with diffeomorphic nodal sets. Deterministic, no counts. One web-search summary presented this as extending the Nazarov–Sodin law to Schrödinger operators. It does not.
- Citers of SW (98) and NS16 (164) in OpenAlex, screened by title: nothing on −Δ+V component counts.

**My assessment (not a literature finding).** For bands α ∈ [0,1) and long windows, V is a lower-order perturbation. Hörmander's local Weyl law (Acta Math. 121 (1968)) is formulated for general elliptic operators, so the input in SW §2.1 should hold for √(−Δ+V+c) unchanged. I found no source that writes this out. For a single cluster of −Δ+V on the round sphere, the needed input is the local limit at scale 1/n of the cluster-projector kernel. I did not find it stated anywhere, and without it neither NS16 Theorem 3 nor the NS09 method applies off the shelf.

## Q5. Exponential (or o(T^{−m})) lower-concentration bounds beyond spherical harmonics, Kostlan and the torus

**Nothing found for band-limited, window or cluster ensembles on compact manifolds.** Known cases:
- Spherical harmonics: NS09 Theorem 1.1, exponential.
- Arithmetic random waves: Rozenshein (IMRN, DOI 10.1093/imrn/rnw226; arXiv:1604.00638v2), Theorem 1.3, exponential in dim H_L ("if dim H_L is bounded, then all parts of Theorem 1.3 are completely trivial").
- Kostlan: lower concentration, BMR (Ann. Probab. 48 (2020), no. 6, 2845–2893; arXiv:1811.08169), as recorded in BMW21 after Definition 1.7.
- Priya (AIHP 62 (2026), no. 3, 1926–1968; arXiv:2012.10302v1): exponential concentration for monochromatic random waves on growing Euclidean balls (Theorem 1.6), and for random spherical harmonics (Theorem 1.9) and arithmetic random waves on geodesic balls slightly above the wavelength scale. All three are exact-eigenfunction ensembles.

**Statements that the band-limited case is open.**
- NS16 §1.6.3: "We were unable to prove the exponential concentration for other ensembles considered here. The difficulty is caused by the small components, which do not exist when f_L is an eigenfunction of the Laplacian."
- BMW21 §2.1.3 (arXiv:1901.09000v1; Adv. Math. 378, 107521): "For the limit random field F, it is not known whether the percolation probability P is positive, nor, in light of the fact that the covariance function r_F of F decays too slowly, whether the nodal lower concentration property (1.11) holds. We believe that the nodal lower concentration property should hold for both F and {Φ_T}_T for all α ∈ [0, 1], in all dimensions d ≥ 2". Definition 1.7 asks Pr(N/(L^d Vol M) < c_NS − ε) = o(L^{−d}).
- Eswarathasan–Greenleaf–Keeler §1.4.2 (arXiv:2411.10401v1, Nov 2024): "We believe that QCI systems are a setting in which the exponential concentration of nodal domain counting functions might be possible; to prove see [NS09, Roz17] for the integrable cases of S² and the torus. This an interesting question for further research."

**Near misses since 2021** (different functionals, not component counts):
- MW26 Theorem 1.6: exponential concentration of the volume-bias (sign defect) of band-limited waves on any closed manifold, η ∈ [C, T].
- Muirhead–Wigman, PTRF 194 (2025) 2099–2172, DOI 10.1007/s00440-025-01367-8: the giant component of excursion sets {f ≤ t}, t > 0, for band-limited ensembles on the round S², with volume concentration outside events of probability < exp(−c ℓ^{p−δ}).

---

## 6. Recommendation for the sheet

**Literature status: keep UNCLEAR.**
- The source question is vague ("randomly chosen"), and its readings have different status.
- The weakest reading of (i) is in refereed print: long windows on any smooth metric, convergence in probability and in mean, constant a. So the status cannot be OPEN.
- The cluster reading (the sheet's own example), the potential version, exponential concentration and reading (ii) are not in print. The source itself says of the potential version "The question remains just as hard." So the status cannot be SOLVED.

Optional companion edit to the "Why UNCLEAR" bullet. After "the two readings have different status", insert: "reading (i) is known for long spectral windows on every smooth metric (see below), but not for single clusters, potentials or with exponential concentration".

**Exact replacement for the bullet "Reading (i), plausibly known but not written up"** (two items replace the one):

```latex
\item \emph{Reading (i) for long windows: known (metric perturbations, convergence in probability)}: for every smooth
metric $g$ on $\mathbb S^2$, let $f$ be the Gaussian combination of the eigenfunctions with
$\lambda_j\in[(T-\eta)^2,T^2]$, where $\eta=\eta(T)\to\infty$ and $\eta=o(T)$. Sarnak--Wigman \cite[(1.1)--(1.4)]{SW19},
crediting Nazarov and Sodin, state that with probability tending to $1$ the number of nodal components is
$N(f)\sim\beta_{2,1}\frac{\omega_2}{(2\pi)^2}\,\mathrm{Area}_g(\mathbb S^2)\,T^2$, i.e.\ $N(f)/\lambda\to\beta_{2,1}$ in
probability when the area is $4\pi$ and $\lambda=T^2$. This follows from Nazarov--Sodin's theorem for tame ensembles
on manifolds \cite[Theorem~3 and \S1.5.2]{NS16} (convergence in mean), whose hypotheses are supplied by the local Weyl
law with remainder $O(T)$, uniform with derivatives at scale $1/T$, which needs no condition on the geodesic flow
\cite[\S2.1, (2.1)--(2.3)]{SW19}; Sarnak--Wigman carry this out for $\eta=T^\beta$, $0<\beta<1/2$. For surfaces the
total count is also the case $H=S^1$ of \cite[Theorem~7.1]{SW19} (convergence in $L^1$), and the law in mean is
restated in \cite[(1.6)]{BW18}. The constant is the constant $a$ of Theorem~5.7: both ensembles have the random plane
wave as local limit, and \cite[end of \S2.1]{SW19} note that their results apply equally well to spherical harmonics
of a fixed degree, so $a=\beta_{2,1}$. No potential is allowed, and no rate is given.
\item \emph{Reading (i) for short windows, clusters, potentials or with concentration: not found written up}:
Canzani--Hanin \cite[Remark~3]{CH20} (with \cite[Theorem~1]{CH18}) show that random waves with frequency windows
$[T,T+\eta(T)]$, $\liminf\eta>0$, $\eta=o(T)$ (for instance $\eta=1$), have the random plane wave as local limit at
every point whose geodesic loop directions have measure zero. For a residual set of metrics this holds at every point
\cite[Lemma~6.1]{SZ02}, so it holds for generic metrics $C^k$-close to the round one, though not for the round metric,
Zoll metrics or metrics of revolution; uniformity in the point, needed for tameness, is asserted to be generic in
\cite[Remark~3]{CH20}. Feeding this into \cite[Theorem~3]{NS16} would give $N(f)/\lambda\to a$ in mean for such
windows; \cite[\S1.2]{CH20} say so in words but state no theorem. No law of large numbers was found for a single
eigenvalue cluster of $-\Delta+V$ on the round sphere, or for any window ensemble of $-\Delta+V$; for low-pass
ensembles of general elliptic operators, including $-\Delta+V$, \cite{GW16} give only lower bounds of the right order
for the expected number of components. No exponential, or even $o(\lambda^{-1})$, lower-tail bound is known for any
window ensemble on a surface: Nazarov--Sodin \cite[\S1.6.3]{NS16} could not prove exponential concentration beyond
eigenfunction ensembles, Beliaev--Muirhead--Wigman \cite[\S2.1.3]{BMW21} record the nodal lower concentration
property of band-limited ensembles as not known, and Eswarathasan--Greenleaf--Keeler \cite[\S1.4.2]{EGK26} suggest
exponential concentration for ensembles of joint eigenfunctions of quantum completely integrable systems, beyond the
known cases of $\mathbb S^2$ and the torus, as a question for further research. Exponential concentration is known for
spherical harmonics \cite{NS09}, also on geodesic balls slightly above the wavelength scale \cite{Pri26}.
```

**Bibitems to add** (format as in the sheet):

```latex
\bibitem{SW19} P.~Sarnak, I.~Wigman, \emph{Topologies of nodal sets of random band-limited functions}, Comm.\ Pure
Appl.\ Math.\ \textbf{72} (2019), no.~2, 275--342; arXiv:1510.08500.
\bibitem{BW18} D.~Beliaev, I.~Wigman, \emph{Volume distribution of nodal domains of random band-limited functions},
Probab.\ Theory Related Fields \textbf{172} (2018), 453--492; arXiv:1606.05766.
\bibitem{CH18} Y.~Canzani, B.~Hanin, \emph{$C^\infty$ scaling asymptotics for the spectral projector of the
Laplacian}, J.\ Geom.\ Anal.\ \textbf{28} (2018), no.~1, 111--122; arXiv:1602.00730.
\bibitem{SZ02} C.~D.~Sogge, S.~Zelditch, \emph{Riemannian manifolds with maximal eigenfunction growth}, Duke Math.\
J.\ \textbf{114} (2002), no.~3, 387--437; arXiv:math/0103172.
\bibitem{GW16} D.~Gayet, J.-Y.~Welschinger, \emph{Universal components of random nodal sets}, Comm.\ Math.\ Phys.\
\textbf{347} (2016), no.~3, 777--797; arXiv:1503.01582.
\bibitem{BMW21} D.~Beliaev, S.~Muirhead, I.~Wigman, \emph{Mean conservation of nodal volume and connectivity
measures for Gaussian ensembles}, Adv.\ Math.\ \textbf{378} (2021), 107521; arXiv:1901.09000.
\bibitem{EGK26} S.~Eswarathasan, A.~Greenleaf, B.~Keeler, \emph{Pointwise Weyl laws for quantum completely
integrable systems}, Forum Math.\ (2026), doi:10.1515/forum-2025-0485; arXiv:2411.10401.
\bibitem{Pri26} L.~Priya, \emph{Concentration for the nodal component count of Gaussian Laplace eigenfunctions},
Ann.\ Inst.\ Henri Poincar\'e Probab.\ Stat.\ \textbf{62} (2026), no.~3, 1926--1968; arXiv:2012.10302.
```

Minor, optional: the existing CH20 bibitem can get pages "no.~3, 1677--1712" (from the OpenAlex record of DOI 10.1007/s00220-020-03826-w). For BMW21, OpenAlex lists publication year 2020 for volume 378. That is presumably the online date, but I did not confirm the volume's year, so check it before compiling. The catalog line for P067-Q19 in `catalog/openness/C2_nodal.md` ("Combining the two plausibly gives (i) …") should be updated the same way. I did not edit it.

---

## 7. Link checks

The arXiv abs pages were fetched on Dec 21, 2026. Title and authors are copied from the page's citation metadata. For DOIs, "302 → 200" means doi.org redirected and the landing page answered 200. Where the landing page refused automated requests (403), the title and authors come from the OpenAlex record of that DOI.

| Citation | Link | HTTP | Title and authors as shown |
|---|---|---|---|
| SW19 | arxiv.org/abs/1510.08500 | 200 | Topologies of nodal sets of random band limited functions; Sarnak, Peter; Wigman, Igor |
| SW19 | doi.org/10.1002/cpa.21794 | 302 → 403 | (OpenAlex) Topologies of Nodal Sets of Random Band‐Limited Functions; Peter Sarnak, Igor Wigman; CPAM vol 72 iss 2 pp 275–342 (OpenAlex year field says 2016; arXiv journal-ref says 2018; vol. 72 is the 2019 volume) |
| SW announcement | arxiv.org/abs/1312.7858 | 200 | Topologies of nodal sets of random band limited functions; Sarnak, Peter; Wigman, Igor (venue not confirmed) |
| NS16 | arxiv.org/abs/1507.02017 | 200 | Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions; Nazarov, Fedor; Sodin, Mikhail |
| NS16 | doi.org/10.15407/mag12.03.205 | 302 → 200 | (OpenAlex) same title; Fëdor Nazarov, Mikhail Sodin; vol 12 iss 3 pp 205–278 |
| NS09 | arxiv.org/abs/0706.2409 | 200 | On the Number of Nodal Domains of Random Spherical Harmonics; Nazarov, Fedor; Sodin, Mikhail |
| NS09 | doi.org/10.1353/ajm.0.0070 | 302 → 200 | (landing page is an access-verification page; OpenAlex) On the number of nodal domains of random spherical harmonics; Fëdor Nazarov, Mikhail Sodin; Amer. J. Math. 131(5) 1337–1357 |
| CH20 | arxiv.org/abs/1610.09438 | 200 | Local Universality for Zeros and Critical Points of Monochromatic Random Waves; Canzani, Yaiza; Hanin, Boris |
| CH20 | doi.org/10.1007/s00220-020-03826-w | 302 → 200 | (OpenAlex) same title; Yaiza Canzani, Boris Hanin; CMP 378(3) 1677–1712 |
| CH18 | arxiv.org/abs/1602.00730 | 200 | C-infinity Scaling Asymptotics for the Spectral Function of the Laplacian; Canzani, Yaiza; Hanin, Boris (the arXiv title says "Spectral Function", the journal title "Spectral Projector") |
| CH18 | doi.org/10.1007/s12220-017-9812-5 | 302 → 200 | (OpenAlex) C^∞ Scaling Asymptotics for the Spectral Projector of the Laplacian; Yaiza Canzani, Boris Hanin; J. Geom. Anal. 28(1) 111–122 |
| CH15 (mentioned in Q1) | arxiv.org/abs/1411.0658 | 200 | Scaling Limit for the Kernel of the Spectral Projector and Remainder Estimates in the Pointwise Weyl Law; Canzani, Yaiza; Hanin, Boris |
| CH15 | doi.org/10.2140/apde.2015.8.1707 | 302 → 200 | (OpenAlex) same title; Canzani, Hanin; Anal. PDE 8(7) 1707–1731 |
| SZ02 | arxiv.org/abs/math/0103172 | 200 | Riemannian manifolds with maximal eigenfunction growth; Sogge, Christopher D.; Zelditch, Steve |
| SZ02 | doi.org/10.1215/s0012-7094-02-11431-8 | 302 → 200 | (OpenAlex) same title; Christopher D. Sogge, Steve Zelditch; Duke Math. J. 114(3) 387–437 |
| BMW21 | arxiv.org/abs/1901.09000 | 200 | Mean conservation of nodal volume and connectivity measures for Gaussian ensembles; Beliaev, Dmitry; Muirhead, Stephen; Wigman, Igor |
| BMW21 | doi.org/10.1016/j.aim.2020.107521 | 302 → 200 | (OpenAlex) same title; same authors; Adv. Math. vol 378, 107521 (year field 2020) |
| Pri26 | arxiv.org/abs/2012.10302 | 200 | Concentration for nodal component count of Gaussian Laplace eigenfunctions; Priya, Lakshmi |
| Pri26 | doi.org/10.1214/25-aihp1574 | 302 → 200 | (OpenAlex) Concentration for the nodal component count of Gaussian Laplace eigenfunctions; Lakshmi Priya M. E.; AIHP Probab. Stat. 62(3) 1926–1968 |
| Rozenshein | arxiv.org/abs/1604.00638 | 200 | The Number of Nodal Components of Arithmetic Random Waves; Rozenshein, Yoni |
| Rozenshein | doi.org/10.1093/imrn/rnw226 | 302 → 403 | (OpenAlex) same title; Yoni Rozenshein; IMRN (issue and pages not given by OpenAlex) |
| BMR | arxiv.org/abs/1811.08169 | 200 | A covariance formula for topological events of smooth Gaussian fields; Beliaev, Dmitry; Muirhead, Stephen; Rivera, Alejandro |
| BMR | doi.org/10.1214/20-aop1438 | 302 → 200 | (OpenAlex) same title; same authors; Ann. Probab. 48(6) 2845–2893 |
| BW18 | arxiv.org/abs/1606.05766 | 200 | Volume distribution of nodal domains of random band-limited functions; Beliaev, Dmitry; Wigman, Igor |
| BW18 | doi.org/10.1007/s00440-017-0813-x | 302 → 200 | (OpenAlex) same title; Dmitry Beliaev, Igor Wigman; PTRF vol 172 pp 453–492 |
| GW16 | arxiv.org/abs/1503.01582 | 200 | Universal components of random nodal sets; Gayet, Damien; Welschinger, Jean-Yves |
| GW16 | doi.org/10.1007/s00220-016-2595-x | 302 → 200 | (OpenAlex) Universal Components of Random Nodal Sets; Damien Gayet, Jean-Yves Welschinger; CMP 347(3) 777–797 |
| Zelditch 2009 | arxiv.org/abs/0803.4334 | 200 | Real and complex zeros of Riemannian random waves; Zelditch, Steve |
| Zelditch 2009 | doi.org/10.1090/conm/484/09482 | 302 → 403 | (OpenAlex) same title; Steve Zelditch; Contemp. Math. pp 321–342 |
| CGK25 | arxiv.org/abs/2211.09644 | 200 | Asymptotics for the spectral function on Zoll manifolds; Canzani, Yaiza; Galkowski, Jeffrey; Keeler, Blake |
| CGK25 | doi.org/10.4171/jst/552 | 302 → 200 | (OpenAlex) same title; same authors; J. Spectr. Theory 15(3) 995–1044 |
| Wigman survey | arxiv.org/abs/2206.10020 | 200 | On the nodal structures of random fields -- a decade of results; Wigman, Igor |
| Wigman survey | doi.org/10.1007/s41468-023-00140-x | 302 → 200 | (OpenAlex) On the nodal structures of random fields: a decade of results; Igor Wigman; J. Appl. Comput. Topol. 8(6) 1917–1959 |
| EGK26 | arxiv.org/abs/2411.10401 | 200 | Pointwise Weyl Laws for Quantum Completely Integrable Systems; Eswarathasan, Suresh; Greenleaf, Allan; Keeler, Blake |
| EGK26 | doi.org/10.1515/forum-2025-0485 | 302 → 202 | (OpenAlex) Pointwise Weyl laws for quantum completely integrable systems; same authors; Forum Math. 2026 (no volume yet) |
| dCIE21 | arxiv.org/abs/2005.07179 | 200 | Effective bounds for monochromatic connectivity measures in two dimensions; de Courcy-Ireland, Matthew; Eswarathasan, Suresh |
| dCIE21 | doi.org/10.1088/1361-6544/ac20a4 | 302 → 200 | (OpenAlex) same title; same authors; Nonlinearity 34(10) 7144–7173 |
| MW26 | arxiv.org/abs/2604.22567 | 200 | Sign-balance of random Laplace eigenfunctions; Muirhead, Stephen; Wigman, Igor (v2, 21 May 2026) |
| Muirhead–Wigman 2025 | doi.org/10.1007/s00440-025-01367-8 | 302 → 200 | (OpenAlex) The giant component of excursion sets of spherical Gaussian ensembles: existence, uniqueness, and volume concentration; Stephen Muirhead, Igor Wigman; PTRF 194(3-4) 2099–2172 (arXiv number not checked) |
| Rivera 2018 | arxiv.org/abs/1801.07598 | 200 | Weighted local Weyl laws for elliptic operators; Rivera, Alejandro (venue not checked) |
| Eswarathasan–Wigman 2020 | doi.org/10.1090/tran/8153 | 302 → 403 | DOI as given on arxiv.org/abs/1910.10784: Direction distribution for nodal components of random band-limited functions on surfaces; Eswarathasan, Suresh; Wigman, Igor |
| Haldane thesis | doi.org/10.82308/22192 | 302 → 200 | (repository landing page; OpenAlex) Geometry of nodal sets and domains for eigenfunctions of SchrÜdinger operators; Evan Haldane; 2008 |

All PDFs read (in `/tmp/n092`) were downloaded from arxiv.org with HTTP 200. Hörmander, Acta Math. 121 (1968) is mentioned in Q4 but not cited for any statement checked here, so its link was not checked.

## 8. Searches done

| # | Query | Tool | Hits |
|---|---|---|---|
| 1 | citing works of SW19 (CPAM record) | OpenAlex `cites:` | 98 (titles screened) |
| 2 | citing works of NS16 | OpenAlex `cites:` | 164 |
| 3 | citing works of CH20 | OpenAlex `cites:` | 42 |
| 4 | citing works of NS10 | OpenAlex `cites:` | 39 |
| 5 | citing works of NS09 | OpenAlex `cites:` | 200 of 201 retrieved (second page returned HTTP 401); 64 passed a title keyword screen |
| 6 | citing works of CH18 / CH15 | OpenAlex `cites:` | 31 / 44 (10 / 13 passed the keyword screen) |
| 7 | citing works of BMW21 (journal record) | OpenAlex `cites:` | 2 (OpenAlex appears to split the record; BMW checked directly instead) |
| 8 | `all:nodal AND all:"Schrodinger operator" AND all:random AND all:components` | arXiv API | 0 |
| 9 | `all:"nodal domains" AND all:potential AND all:random AND all:sphere` | arXiv API | 0 |
| 10 | `all:Zoll AND all:"random waves"`; `all:Zoll AND all:nodal AND all:random`; `all:"random waves" AND all:Zoll` | arXiv API | 0; 0; 0 |
| 11 | `all:"eigenvalue clusters" AND all:random AND all:nodal` | arXiv API | 0 |
| 12 | `all:"perturbed sphere" AND all:nodal` | arXiv API | 0 |
| 13 | `all:"lower concentration" AND all:nodal` | arXiv API | 1 (1711.05009, Rivera–Vanneuville, planar stationary fields; not relevant) |
| 14 | `all:"exponential concentration" AND all:nodal` | arXiv API | 4 (2012.10302, 1712.09084, 1604.00638, 0706.2409) |
| 15 | `all:"band-limited" AND all:concentration AND all:nodal` | arXiv API | 1 (2102.11689; not relevant) |
| 16 | `all:"monochromatic random waves" AND all:"self-focal"` | arXiv API | 0 |
| 17 | `all:"Nazarov-Sodin" AND all:Schrodinger` | arXiv API | 0 |
| 18 | `all:"number of nodal domains" AND all:"generic metric"` | arXiv API | 1 (quantum graphs; not relevant) |
| 19 | `all:"random band-limited" AND all:"nodal domains"` | arXiv API | 1 (1606.05766) |
| 20 | `all:"nodal components" AND all:"random waves" AND all:manifold`; `all:"Nazarov-Sodin constant" AND all:manifold`; `all:"random spherical harmonics" AND all:perturbation AND all:nodal` | arXiv API | 0; 0; 0 |
| 21 | `au:Priya AND all:nodal` | arXiv API | 8 (only 2012.10302 and 2012.10857 relevant to the topic; neither treats window ensembles) |
| 22 | `au:Canzani AND au:Hanin` | arXiv API | 5 (1406.2309, 1610.09438, 1411.0658, 1602.00730, 1310.1361) |
| 23 | `all:"band-limited" AND all:nodal` | arXiv API | 10 (new relevant item: none; 2302.01156 concerns nodal length) |
| 24 | `au:Sarnak AND au:Wigman` | arXiv API | 2 (1510.08500, 1312.7858) |
| 25 | title searches for CH18, CH15, BMR, CGK | arXiv API | 1 each (identifiers above) |
| 26 | Priya's journal title | arXiv API title search | 0 (the arXiv title differs; found via #21) |
| 27 | "perturbed sphere" + "nodal domains" | OpenAlex full text | 0 |
| 28 | "Zoll" + "nodal components" | OpenAlex full text | 5 (nothing new) |
| 29 | "Zoll" + "number of nodal domains" + "random" | OpenAlex full text | 15 (nothing new) |
| 30 | "Schrödinger operator" + "Nazarov-Sodin" | OpenAlex full text | 9 (nothing on component counts for −Δ+V) |
| 31 | "Schrodinger operator" + "nodal components" + "random" | OpenAlex full text | 8 (harmonic-oscillator and Euclidean items only) |
| 32 | "eigenvalue clusters" + "nodal domains" + "random" | OpenAlex full text | 8 (nothing new) |
| 33 | "self-focal" + "Nazarov" | OpenAlex full text | 7 (CH18, CH20, dCIE21, CGK25, a 2026 nodal-volume preprint; nothing on counts) |
| 34 | "self-focal" + "nodal domains" | OpenAlex full text | HTTP 429, not retried |
| 35 | "band-limited" + "exponential concentration" | OpenAlex full text | 19 (Priya, MW26, NS16, BMW, BMR relevant; nothing new) |
| 36 | "nodal lower concentration" | OpenAlex full text | 1 (BMW) |
| 37 | "lower concentration" + "nodal" | OpenAlex full text | 7615 (dominated by biology; not screened) |
| 38 | "random waves" + "potential" + "number of nodal domains" + "Weyl law" | OpenAlex full text | 13 (nothing new) |
| 39 | random combinations eigenfunctions Schrödinger operator sphere potential number of nodal domains Nazarov-Sodin law | web search | 5 (NS09, a 2011 survey, Sartori 2022, Haldane thesis, a JMP fluctuations paper; nothing on −Δ+V counts) |
| 40 | "nodal" "exponential concentration" band-limited random waves compact manifold 2025 OR 2026 | web search | 5 (Priya, MW26 ×2, Muirhead–Wigman 2025 giant component) |
| 41 | DOI metadata | Crossref API | all requests HTTP 429; replaced by OpenAlex records and doi.org resolution |
| 42 | `nodal band-limited` | zbMATH web search (the zbMATH API host timed out) | 11 (Wigman survey, nodal-volume and nodal-length papers, Eswarathasan–Wigman, Canzani–Sarnak, SW19; nothing new) |
| 43 | `random waves Zoll` | zbMATH web search | 1 (CGK25, Zbl 1573.35399) |
| 44 | `nodal domains random Schrödinger` | zbMATH web search | 9 (none relevant: vortex tangles, quantum graphs, proceedings volumes, SW) |
| 45 | `nodal Nazarov-Sodin manifold` | zbMATH web search | 1 (Gayet, Asymptotic topology of excursion and nodal sets of Gaussian random fields, Zbl 1514.60047; not about window ensembles) |
| 46 | `nodal concentration random waves` | zbMATH web search | 5 (Priya; Rozenshein; nodal intersections on flat tori; 3d monochromatic cancellation; Zelditch survey; nothing new) |
| 47 | `nodal domains random` | MathOverflow full-text search (API) | 3 (none relevant) |
| 48 | `nodal components random waves` | MathOverflow full-text search (API) | 1 (none relevant) |
| 49 | `Nazarov Sodin` | MathOverflow full-text search (API) | 1 (a 2016 reference request on random sums of eigenfunctions; no new result) |
| 50 | `band-limited nodal` | MathOverflow full-text search (API) | 0 |
