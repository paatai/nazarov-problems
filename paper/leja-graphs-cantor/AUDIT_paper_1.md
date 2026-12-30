Curated by Paata Ivanisvili

# N162, paper leja-graphs-cantor (version 1.0): paper audit, auditor 1

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Paper: 2 minor (one sentence in the proof of Lemma 2.5, one credit), 2 cosmetic. Sheet N162: 2 minor. All theorems, corollaries, propositions and lemmas are true as printed, and the proofs are complete. Corollary 6 (Key Lemma) and all statements for curved C^4 edges (Lemmas 5.4, 5.5(b), (f), (5.5), 5.7, Section 5.7) were derived independently: VALID.

main.tex read: commit 30a985a5f, md5 12496bf448767ff1901c1f524d093f58 (1328 lines, 30 pages). Started 04:29 AM PT, finished 05:16 AM PT, December 30, 2026. The report of auditor 2 was not opened. Of the target folder only `AUDIT.md` was read; the constructor texts, hostile audits and blind reconstructions were not opened.

## 1. Table of statements

"VALID" means: I derived the statement and every printed step of its proof again, with the printed hypotheses and constants. Numbers as in the PDF.

| Place | Statement | Verdict | What was recomputed |
|---|---|---|---|
| 2.1, (2.2) | h_m ≥ 0, h_m(x_m) ≤ ℓ | VALID | Bernstein–Walsh; g_K = 0 on K |
| Lemma 2.1 | separation of the nodes | VALID | Cauchy's estimate, both segments, k ≤ n |
| Lemma 2.2 | reduction (2.4) | VALID | summation by parts, M ≠ x_0, π_i ≤ π_{i+1} on F_{i+1}, ‖w_1‖ ≤ 1 |
| Lemma 2.3 | Σ(1+log⁺ r_i/t_i) ≤ C(1+log 1/D) | VALID | packing number (1+4C′)², telescoping of R_i, case y = M |
| Theorem 4 | product bound | VALID | rule "cost positive"; h_n(M) = 0; cases y = M, n = 1 |
| Lemma 2.5 | from products to Λ_n, w_n′(x_k), ‖w_n‖ | VALID WITH FIX | k ≥ 1; k = 0 with x_0 in Γ and not in Γ; μ_K(D(x,s)) ≤ Cs^b. Issue 1 |
| Corollary 5, remark on dilations | criterion | VALID | |
| Proposition 2.6, Remark 2.7 | (2.8) implies the hitting property | VALID | C_0 = exp((1+log 3)/ε), both uses of Jensen, σ = T |
| **Corollary 6** | Key Lemma | VALID | own derivation: Section 3 below |
| Theorem 2 from Theorem 7 | cutting of curves, thin Jordan curves about arcs | VALID | inside of a curve contained in F does not meet F |
| (3.1)–(3.3), Lemmas 3.1–3.4, Theorem 7 | smooth curves | VALID | c_β, exponents α−β, choice of ϰ and ε, p.v. in arc length, optional stopping |
| Lemma 4.1 | tree of pieces | VALID | nested or disjoint; A_P connected; porosity |
| Lemmas 4.2–4.6 | harmonic measure, ultrametric, boundary Harnack principle, kernel J_1, flux | VALID | formula for G, κ = (C−1)/(C+1), signs of the flux |
| Lemmas 4.7–4.9 | one jump; energy; L log\|·−X\| = 1−δ_X | VALID | Θ_r, s_1, flux of Hu_P |
| Lemmas 4.10–4.13 | J > 0 for small s; generator −L^{1+s}; martingale | VALID | γ_s, γ_s′; the constants that have to be independent of s are |
| Lemmas 4.14–4.16, Theorems 8, 3 | hitting probabilities and costs | VALID | (4.8), density C/r, induction on m |
| Lemma 5.1 | every point of Γ on ∂Ω | VALID | faces, removed arcs, closed edges |
| Theorem 1 from Proposition 5.2 | y′, M′, exceptional nodes | VALID | Lemma 2.2 with the exceptional indices not in S |
| Lemma 5.3 | A_0 f_X = −2πμ′; ψ; harmonic measure | VALID | signs, flux through small circles, κ ≥ ½ |
| **Lemma 5.4** (curved) | conformal map of a curved sector | VALID | own derivation: Section 4 |
| **Lemma 5.5(b), (f)** (curved) | normal derivatives; P = 2/(π\|z−w\|²)+O(d^{−2}) | VALID | own derivation: Section 4 |
| Lemma 5.5(a), (c), (d), (e), (g) | size of the kernel | VALID | half-disc kernel, G_D−G_W, exponents in (g) |
| **(5.4), (5.5), N** (curved) | q_z | VALID | own derivation: Section 4 |
| Lemma 5.6 | slack function | VALID | all four ranges in (5.7), both cases; cosmetic issue 4 |
| **Lemma 5.7** (curved) | compensating kernel | VALID | own derivation: Section 4 |
| Lemma 5.8 | generator, (5.13) | VALID | (5.14), ¼ and ⅛, order ε, then ϱ_0 |
| Lemmas 5.9–5.11 | supermartingales, re-entrances, moves | VALID | density at ≥ 3δ, one jump with re-entrances |
| Lemmas 5.12, 5.13 | first nodes | VALID | (5.16), crossings, five cases for o, telescoping of o^± |
| **Lemma 5.14**, (5.20), (5.21) (curved) | excursions in arc length | VALID | Section 4; convexity, −⅜, order c_3, C′, η_1 |
| (5.22), Lemmas 5.15, 5.16 | creeping and splitting nodes | VALID | sup a ≤ C inf a, (5.23), (5.24) |
| Lemma 5.17, claim (5.27) | attempts | VALID | (5.26), Cauchy–Schwarz step, depth, good events |
| Proposition 5.2 | summation | VALID | at most C2^n nodes for each region and n; (5.25) |
| Proposition 5.18 | (2.8) fails at a re-entrant corner | VALID | e^x ≥ 1+x+⅓min(x²,\|x\|), exponent π/α > 1, angle ¾π−¼α |

Order of the constants in Section 5: c_G; c_*; c_1; C_1; ε; ϱ_0; c_3; C′; η_1; η; (δ_0). No constant is used before it is chosen.

## 2. Issues

No fatal issue, no major issue. Paper: 2 minor, 2 cosmetic. Sheet: 2 minor (Section 6). Each old text below occurs exactly once; the patched copies compile (30 and 17 pages, no undefined reference).

**1. (minor) Lemma 2.5, case k = 0, line 261.** "crosses each of the annuli {2^k s < |ζ−X| < 2^{k+1}s} … without meeting Γ with a probability at most 1−c". A uniformly perfect set need not have points in every dyadic annulus: for the middle-third Cantor set and X = 0 the annulus {⅓ < |ζ| < ⅔} is free. The estimate for ω is true; one needs annuli with a larger ratio. (If Γ meets {cr ≤ |ζ−X| ≤ r} for r ≤ diam Γ, then for B ≥ 4/c it meets {2B^k s ≤ |ζ−X| ≤ ½B^{k+1}s}, and Pommerenke's estimate of the capacity gives the probability. |x_0−X| ≤ diam Γ, since x_0 lies in a bounded component.)
- old: `a Brownian motion that starts at $x_0$ crosses each of the annuli $\{2^ks<\abs{\zeta-X}<2^{k+1}s\}$ with $2^{k+1}s\le\abs{x_0-X}$ without meeting $\Gamma$ with a probability at most $1-c$.`
- new: `if $B$ is a large constant, a Brownian motion that starts at $x_0$ crosses each of the annuli $\{B^ks<\abs{\zeta-X}<B^{k+1}s\}$, $k\ge0$, with $B^{k+1}s\le\abs{x_0-X}$ without meeting $\Gamma$ with a probability at most $1-c$.`

**2. (minor, credit) Section 1.3, line 113.** "The extension of the Key Lemma was known for points of a circle [PC]". In [PC] (Definition of CKL_sep, Propositions on lines and circles) this is proved only for points whose mutual distances are at least Δ. Corollary 6 does not need this; so it is new also on circles.
- old: `The extension of the Key Lemma was known for points of a circle \cite{PC}`
- new: `The extension of the Key Lemma was known for mutually separated points of a circle \cite{PC}`

**3. (cosmetic) Section 2.6, line 310.** The hypothesis of the Key Lemma is misquoted: the lower bound Δ is not required for x_q (this is stressed in [AN] after Lemma 2). And "on all sets with the hitting property" needs "without isolated points", as in Corollary 6.
- old: `Their Key Lemma is a bound for $I_\tau$ by a power of $D/\Delta$, where $\Delta\le\abs{x_j-x_0}\le D$ for the points on the real line. It fails for points of the closed unit disc \cite{PC}. It holds, with other constants, on all sets with the hitting property.`
- new: `Their Key Lemma \cite[Lemma~2]{AN} is a bound for $I_\tau$ by a power of $D/\Delta$ for points of the real line with $\abs{x_j-x_0}\le D$ for $1\le j\le q$ and $\abs{x_j-x_0}\ge\Delta$ for $1\le j<q$. It fails for points of the closed unit disc \cite{PC}. It holds, with other constants, on all sets without isolated points that have the hitting property.`

**4. (cosmetic) Lemma 5.6, case w ∈ e(z), line 907.** The reason given for b ≍ d is not the reason.
- old: `note that $b\asymp d$ if $\chi_z$ is not constant there, because $\abs{z-w}\ge2c_*d$.`
- new: `note that $b\asymp d$ if $\chi_z$ is not constant there, because then $\abs{X-w}\le\frac b4$ and $\abs{X-z}\le c_*d$ for some $X$.`

## 3. Own derivation of Corollary 6 (Key Lemma)

Let D = 1 (I_τ and the hitting property do not change under dilations), h = |x_q−x_0|, t_i = |x_i−x_0|, F_q = {x_q}, and go down from i = q−1 to 1: c_i = E_{x_0}log|Z_{T_{F_{i+1}}}−x_i| − log t_i; F_i = F_{i+1} ∪ {x_i} if c_i > 0, F_i = F_{i+1} otherwise; S = {i: c_i > 0}.

*Step 1: every path gives an admissible chain.* All T_{F_i} are finite and decrease with the set. ρ_j := Z at the time T_{F_{j+1}}, 0 ≤ j < q; ρ_{q−1} = x_q. If ρ_{i−1} ≠ ρ_i, then T_{F_i} < T_{F_{i+1}}, so F_i ≠ F_{i+1} and ρ_{i−1} = x_i. Let n_1 < … < n_m = q be the i with ρ_{i−1} = x_i (i < q), and q. On n_l ≤ j < n_{l+1} the value ρ_j is constant: from j to j−1 it changes only if j is one of the n's; and ρ_{n_{l+1}−1} = x_{n_{l+1}}. So Π_lΠ_{n_l≤j<n_{l+1}}|x_{n_{l+1}}−x_j| = Π_{0≤j<q}|ρ_j−x_j|. No factor is 0: ρ_j ∈ F_{j+1}, which does not contain x_j, and the points are distinct. Hence, for every path, log I_τ ≤ mℓ + log(|ρ_0−x_0|/h) + Σ_{1≤j<q}log(|ρ_j−x_j|/t_j). The left side is a number, so the mean may be taken. The chain depends on the path; it is not needed that one chain serves all paths.

*Step 2: the mean.* E log(|ρ_j−x_j|/t_j) = c_j, which is ≤ 0 for j ∉ S. For j ∈ S (2.5) gives t_j < C_0r_j, r_j = dist(x_j,F_{j+1}), and (2.6) gives c_j ≤ C_0+log⁺(r_j/t_j). m−1 is at most the number of i ∈ S. So log I_τ ≤ ℓ + E log(|ρ_0−x_0|/h) + Σ_{i∈S}(C_0+ℓ+log⁺(r_i/t_i)).

*Step 3: the sum.* Lemma 2.3 with y = x_0, M = x_q, C′ = C_0: |y−M| = h ≤ 1, t_i ≤ 1, and its D is at least Δ, because only indices i < q occur. With N_0 = (1+4C_0)²: |S| ≤ N_0(1+log_2(1/Δ)), Σlog⁺ ≤ |S|log 2+log(1/Δ).

*Step 4: the first quotient.* If h ≥ Δ: |ρ_0−x_0| ≤ 1, so the mean is ≤ log(1/Δ). If h < Δ, the bound (2.6) cannot be used for X = x_0 = y. Take X ∈ Γ, 0 < |X−x_0| ≤ h/2 (no isolated points). For j < q: |x_j−X| ≥ Δ−h/2 > h/2, and |x_q−X| ≥ h/2; so X ∉ F_1, X ≠ y, and (2.6) applies: E log|ρ_0−X| ≤ log max{h/2, 3h/2}+C_0. And |ρ_0−x_0| ≤ |ρ_0−X|+h/2 ≤ 2|ρ_0−X|. So the mean is ≤ log 3+C_0. (Here x_q can be arbitrarily close to x_0; nothing depends on h.)

*Result.* log I_τ ≤ ℓ+log 3+C_0+log(1/Δ)+(C_0+ℓ+log 2)N_0(1+log_2(1/Δ))+log(1/Δ) ≤ C(C_0)(1+ℓ)log(e/Δ). For q = 1: I_τ = 1/τ. **VALID as printed**, also the statement that C depends only on C_0. Used are only Definition 2.4, T_b < ∞, and no isolated points; no Markov property beyond that.

*Application in Section 1.2:* a union Γ of curves and arcs, none inside a curve, lies in a set as in Theorem 7 (thin Jordan curves about the arcs). Two circles outside each other and analytic Jordan curves and arcs are included, with no separation of the points; so Problems 10.3 and 10.2 (outside each other) of [PC], which assume separation, are answered. Nested circles are not.

*Numerical test* (`key_lemma_chain.py`, 3000 random configurations on the circle, exact law of the Brownian motion, half of them with h ≪ Δ): log I_τ ≤ mean of the chain sum ≤ upper bound of Step 2 in all cases; in the case h < Δ the first quotient is far below log 3+C_0.

## 4. Own derivation of the statements on curved C^4 edges

γ is an edge, parametrized by arc length; d = d(z), z = γ(s_z).

**Lemma 5.4.** Let v = 0, κ = π/α_W. γ(t)/t = e^{iθ}(1+O(t)) has a bounded derivative, since (γ/t)′ = (tγ′−γ)/t² = O(1) for γ ∈ C². For small r_0 the opening of W at each radius is α_W+O(r_0); so κ·(opening) < 2π and w^κ is injective on W; for a free end κ = ½, and w^{1/2} is injective on the slit disc. With u = t^κ: d(γ^κ)/du = (γ/t)^{κ−1}γ′ = e^{iκθ}(1+O(t)), and its u-derivative is O(1)·dt/du = O(u^{1/κ−1}). So the tangent of the image is Hölder continuous with the exponent min(1,1/κ), up to 0. The two images leave 0 in opposite directions (κα_W = π); so near 0 the image of ∂W is one C^{1,β} arc. Three boundary points fix the map φ onto the half-disc, and the local theorem of Kellogg and Warschawski gives |φ′| ≍ 1 near 0 up to the boundary. (5.3) follows. VALID.

**Lemma 5.5(b).** Scale by 1/r: |γ_r^{(k)}| ≤ Cr^{k−1} for k = 2, 3, 4, so in the unit disc the arc is a graph with small C^4 norm. A positive harmonic u with u = 0 on it is ≍ u(p)·dist near the centre (Harnack, Hopf), and Schauder's estimate for C^{3,1/2} boundaries bounds its derivatives of order ≤ 3 by Cu(p). ∂_nu along the arc has two bounded derivatives. VALID; this is where three derivatives of the boundary (and a little more) are used.

**Lemma 5.5(f).** On one side take D′ ⊂ D of size d. With h = boundary map onto a half-plane, h ∈ C³ on the scale d and δ = t−s: h′(s)h′(t) = h′²(1+h″δ/h′+O(δ²)), (h(t)−h(s))² = h′²δ²(1+h″δ/h′+O(δ²)), so the quotient is δ^{−2}(1+O(δ²)) in scaled variables: no term c/δ, and the error is O(d^{−2}). (For smooth h the constant term is one sixth of the Schwarzian derivative.) D against D′: the difference of the Green functions is ∫G_D(ξ,·)dω^{D′}, positive and harmonic in both variables with boundary values 0, so its double normal derivative is O(d^{−2}). Two sides give 2/(πδ²). |γ(s)−γ(t)|² = ∬Re γ′(a)\overline{γ′(b)} da db = δ²−O(δ⁴). VALID. *Principal value:* the intervals |h(t)−h(s)| < ε and |t−s| < ε/h′(s) differ by O(ε²), the integrand there is O(1/ε); so both principal values agree, as the paper says.

**(5.4), (5.5), N.** ∂_s² Re log(γ(s)−X) = Re[γ″/(γ−X)−γ′²/(γ−X)²]. It is the real part of a rational function of X with the only pole z, and 0 at ∞. (γ(s)−γ(t))/(s−t) = ∫_0^1γ′(t+ϑ(s−t))dϑ is C³ and ≠ 0 on [0,l]², because γ is injective with |γ′| = 1; so N ∈ C³, and −∂_s²log|s−s′| = (s−s′)^{−2}. VALID.

**(5.8), (5.9), a shorter proof.** For w ∉ V ∪ {γ(s)}, Lemma 5.3(a) says A_0f_{γ(s)}(w) = −2πμ′(w) for all s near s_z. Write f = χ_zf+(1−χ_z)f with χ_z fixed and differentiate twice in s at s_z. If |w−z| ≥ 2c_*d, then (1−χ_z)(w) = 0, so the second part is ∫(1−χ_z(X))log|X−γ(s)|P(w,X)|dX| and gives 𝓛[P(w,γ(s_z+·))]; the first part gives −A_0[χ_zq_z](w). The sum is 0: (5.9). In the same way ∫f_{γ(s)}dμ = log cap Γ gives (5.8). This agrees with the printed proof. The curvature enters only through N.

**(5.10).** With θ = 1−χ_0(|t|/d): ∫log|t|θ″ = −∫θ′/t = m_0/d, m_0 = 2∫χ_0′dr/r ∈ [2/c_*,4/c_*]. For φ = φ(0)+φ′(0)t+t²e, |e| ≤ ½sup|φ″|: the linear term gives 0 (odd), the last one −∫θe, |·| ≤ c_*d sup|φ″|; the term with N is ≤ C·2c_*d sup|φ|. VALID.

**Lemma 5.7.** (a) φ = μ′∘γ, sup|φ″| ≤ Cd^{−2}μ′(z) by 5.5(b): ∫χ_zq_zdμ = d^{−1}μ′(z)(m_0+O(c_*)), ∫(1−χ_z)dμ = dμ′(z)m_0′(1+O(c_*)), m_0′ ∈ [c_*,2c_*]; so a_z = m_0/m_0′·(1+O(c_*))+O(C(c_*)c_1), and m_0/m_0′ ∈ [c_*^{−2},4c_*^{−2}]. (b) is Lemma 5.3(b); R_z is C² on each closed edge because Σ_z ~ |X−v|^{m_1}, m_1 ≥ 3. (c) On e(z): q_z ≥ −C by (5.5); on the other edges |X−z| ≥ c_Gd; both bounds do not depend on c_*. So R_z+a_zd^{−2} ≥ ½a_zd^{−2}χ_z ≥ 0, and it is 0 near z. (d) (5.9), (5.10) and 5.5(b) with r = 2c_*d; near z by 5.5(f). VALID, with the printed constants ½ and 5.

**Lemma 5.8.** f″ is the second derivative in arc length; so f_X″(z) = −q_z(X) exactly, also on curved edges, and (5.15) is an identity.

**Section 5.7.** The generator εd(w)f″(w) has no first order term in the arc length coordinate; so the exit probabilities from I are the linear ones. f_X(γ(s_X+w)) = log|w|+O(w²), and |w| ≤ 2c_3; the error goes into Cc_3 in (5.20). Chord and arc length differ by the factor 1+O(w²); so the change of ξ_i is harmless in Lemma 2.3. The orientation and the definition of g_i use arc length only. VALID. In Sections 5.5, 5.6, 5.8 only distances to V and Lemma 5.5 are used.

*Numerical test on curved edges* (`curved_cross.py`): four circular arcs with one common point (image of a cross under a Möbius map; P, A_0 and μ are explicit). For six points z on different arcs: (5.4) to 6 digits; (5.5): |q_z−t^{−2}| ≤ 0.07; a_zc_*² = 1.80; Lemma 5.7(b) with a relative error ≤ 4·10^{−3} (quadrature); (5.9) with a relative error 2·10^{−6} to 4·10^{−4}, and ten times larger at d = 0.58 if the term with N is left out; ψ_z > 0 near z; c_*|ψ_z|d/P ≤ 0.63 at all other points.

## 5. Quoted results and credits

| Quoted | Opened by me | Result |
|---|---|---|
| [AN], (3.1), Lemma 2, Section 2 | yes (arXiv) | I_τ as in (2.10); no separation for x_q (issue 3); "we do not know a good substitute" is correct |
| [BGHH, Corollary 2.13(c)] | yes (author's copy) | (V) with α = 1, (J) with any β > 0, t ∈ (0,R^β), jointly continuous kernel. Covers (4.5) with β = 1 and the use for J with β = 1+s |
| [BGPW, Theorem 3.1] | yes (arXiv numbering) | ψ(L) is again an isotropic Laplacian; Remark 4.17 is right |
| [MM, Theorem 3], Theorem 1 | yes (publisher) | quasiconformal maps of ℂ onto itself, as in the paper; "contained in a quasicircle" is Theorem 1 there |
| [Ou], [Po], [KM] | yes (arXiv) | Λ_n ≤ n; explicit exponents on the line; Doob–Naïm formula for uniform domains: described correctly |
| [PS, Theorem 1, Sections 1.5, 2.2], [PL], [PC, Problems 10.2, 10.3] | yes (repository) | hypotheses quoted correctly (convex corners only for curves contained in F); L-shaped polygon and letter T are named there as open; one credit too broad, issue 2 |

**Not opened** (books, or publisher pages that answer with a browser check): Carleson–Totik; Chen–Kumagai (Theorem 1.1); David–Semmes; Fukushima–Oshima–Takeda; Garnett–Marshall; Pommerenke (article and book); Taylor–Totik; Totik. They are used in the usual form: heat kernel bounds for J ≍ |z−w|^{−1−β}, 0 < β < 2, on a 1-set; capacity density; Kellogg–Warschawski, also local; Beurling's estimate; (1.2) for uniformly perfect sets.

**Bibliographic data** of ten references were compared with a public index: correct. All 19 entries are cited, none is missing.

**Abstract, introduction.** Every sentence follows from the theorems, apart from issue 2. The exponents are not claimed to be explicit, the open cases are named, the restriction on the points x_j and the condition (1.2) are stated. "New" is claimed only for re-entrant corners, branch points, C^{1,α} with α < 1, and Cantor sets.

## 6. Sheet N162 (`problem.tex` md5 1c8d9c47d98afe7827cef921ab504def)

The new result (its cases (1), (2), (3)), the statements (i) and (ii), the outline of the proof, the credits, the list "Still open" and the description of the checks agree with the paper and with `targets/leja-general-3/AUDIT.md`, with two exceptions.

**5. (minor) Summary on the first page, line 33.** "polynomial growth of Λ_n also for all sets whose outer boundary lies in a finite union of line segments": the hypothesis on the Green function (or uniform perfectness) and the condition on the points x_j are missing; without the first one this is not proved. (In the full statement on the sheet both are there.)
- old: `polynomial growth of $\Lambda_n$ also for all sets whose outer boundary lies in a finite union of line segments, for instance for polygons with re-entrant corners and for the letter~T, for curves and arcs of class $C^{1,\alpha}$, and for all uniformly perfect and uniformly disconnected sets, that is,`
- new: `polynomial growth of $\Lambda_n$, with the same condition on the points $x_j$, also for all sets with a H\"older continuous Green function (for instance, all uniformly perfect sets) whose outer boundary lies in a finite union of line segments, for instance for polygons with re-entrant corners and for the letter~T, or in a finite union of disjoint curves and arcs of class $C^{1,\alpha}$; and for all uniformly perfect and uniformly disconnected sets, that is,`

**6. (minor) Outline, "Finite unions of segments", line 379.** "cannot be satisfied by any process": a process that does not move satisfies it. Proposition 5.18 is about processes that hit all points.
- old: `At a re-entrant corner the condition that $|Z_t-X|^\varepsilon$ is a supermartingale for all $X$ cannot be satisfied by any process, for any $\varepsilon\in(0,1]$`
- new: `At a re-entrant corner the condition that, for all $X$, $|Z_t-X|^\varepsilon$ is a supermartingale up to the time when $Z$ hits $X$ cannot be satisfied by any process that hits all points, for any $\varepsilon\in(0,1]$`

*To be updated when both paper audits are merged* (true today, not true afterwards): "not independently checked" for the Key Lemma (three places: statement (ii), "Still open", the paragraph on Problems 10.2 and 10.3), "which has only one of the two checks" for curved edges (two places), "draft, paper audit pending". From this audit one can write: Corollary 6 and the proofs for C^4 edges were derived again line by line in the paper audit.

## 7. Formal points

- First page and pdfauthor: "Curated by Paata Ivanisvili"; first line of main.tex, STATUS.md and of the programs: yes.
- Acknowledgments: the prescribed sentence, word by word. Outside of it no name of a technology company or of an AI product, no e-mail address (main.tex and sheet searched).
- Own build (three runs of pdflatex): 30 pages, no undefined or multiply defined reference, no overfull box, text identical with the committed `main.pdf`. Sheet: 17 pages, two overfull boxes below 2.4 pt, text identical.
- STATUS.md: md5, pages, list of checks are right. `check_formulas.py` runs; its value for β = 1.8 is off by 4 % only because the integral is cut at 10^{−7} (the error is of the order 10^{−7(2−β)}).

Own programs and outputs: `EX/n162_AUDIT_paper_gc_1_code/` (evidence only; no verdict rests on them).

## 8. Optional items

1. *Lemma 5.7.* A shorter proof of (5.8), (5.9): differentiate A_0f_{γ(s)}(w) = −2πμ′(w) and ∫f_{γ(s)}dμ = log cap Γ twice in s, with χ_z fixed (Section 4 above). The function H and the limit w′ → w are then not needed.
2. *Proof of Lemma 5.12, (5.16).* Add: `(before $\tau_0$ we have $\Lambda(Z)>o$, and $\Lambda(Z_{\tau_0})$ is integrable by Lemma~\ref{l:shoot}, so the times $\min\{t,\tau_0,T\}$, $t\to\infty$, can be used)`.
3. *(5.22).* Add: `All these numbers are finite, since $\E_yT_b<\infty$ for $b\in\Gamma_\delta$ and the intensities are bounded on $\Gamma_\delta$.` The absorption of ½λ sup_I a before (5.23) needs sup_I a < ∞.
4. *Section 5.3.* Say once that only three derivatives of the edges and a Hölder condition are used: Lemma 5.5(b), (f), and N ∈ C².
5. *Corollary 6.* Add after the proof: `The chain depends on the path of $Z$; the minimum in \eqref{Itau} is at most the mean over the paths.`
