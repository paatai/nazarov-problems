Curated by Paata Ivanisvili

# Second literature sweep, batch F (N157, N158, N159, N160, N164, N165, N169, N183, N210, N214, N215, N218, N219, N235)

Started 19:17 PT, 21 December 2026. Final version, 21:15 PT; N165 corrected at 21:37 PT, 21 December 2026. The leads L4–L5 (N218), items (1′) and (2b) of N165 and the corollary in N215 are being written out as complete proofs in separate target folders; the versions there replace the sketches here.

| Problem | Verdict | One line |
|---|---|---|
| N157 | **CLAIMED** (new, 19 Dec 2026) | X. Lai, Hexagon 2612.04146v2: the full characterization for d = 2, every bounded radial m, 1 < p < 4/3; Hexagon 2612.04130v2: d ≥ 3, m supported in an annulus, 1 < p < 2d/(d+1). Unrefereed, AI assistance disclosed. Status should move from PARTIALLY SOLVED to UNCLEAR |
| N158 | CLAIMED (unchanged) | no refereed proof and no named independent check of the October 2026 manuscript |
| N159 | **CLAIMED** (new) | (b), d = 2, 1 < p < 4/3: follows from Lai's planar theorem by Heo–Nazarov–Seeger II, Cor. 1.3; (a), every d: claimed in Hexagon 2612.02023v1 (14 Dec 2026), a mass-deposited AI manuscript of low weight |
| N160 | **CLAIMED for d = 2** (new) | Lai's planar paper, (13.1): Sph(p,2) for all 1 ≤ p < 4/3; d ≥ 3 unchanged. Sheet correction: the ε-loss version for d = 2 is known for all p < 4/3 |
| N164 | NO CHANGE | |
| N165 | **PARTIAL – NEW RESULT (by corollary)** | (1) G(M) → ∞ on T² and on R², unconditional, from Jeong–Kim (Anal. PDE 2024), Remark 4.3, in five lines, and with the rate G(M) ≥ c(log M)^{c₂} from their proof (whose printed version needs two small repairs, given below); (2) **the single exponential G(M) ≤ C exp(CM) is already published** (missed by the sheet, by the first sweep and by Choi 2023): C. Miao, L. Xue, J. Differential Equations 252 (2012), 792–818, Theorem 1.1 with α = 1 and Remark 1.1, for the critical equation on R²; on T² it follows from Section 3 of Dabkowski–Kiselev–Silvestre–Vicol, Anal. PDE 7 (2014), 43–72, with m(r) = c/r |
| N169 | CLAIMED (unchanged) | two new dependent, AI-assisted claims for R² (Zenodo, 21 Dec 2026) |
| N183 | NO CHANGE | no existence result at large Mach number for the Boltzmann equation under any name |
| N210 | NO CHANGE | two refereed papers of A. Jacquet (2023, 2025) give the first-passage analogue with exponential probability; to be added to the sheet |
| N214 | NO CHANGE for the conjecture; credit correction and an easy extension | the semi-discrete results of 2026 are already in Navarro Lameda's thesis (Toronto, June 2020); Poissonian forcing is within reach (see N215) |
| N215 | **PARTIAL – by corollary** (Poisson environment, no rate) | V. Vargas (AIHP 2006), Thm 2.9, with shear invariance gives the factorization for |y−x| = o(t) for Brownian polymers in a Poisson environment, whole L² region; missing on the sheet. Correlated-in-time fields still open |
| N218 | NO CHANGE in the literature; **new complete argument, to be audited** | nothing beyond Gan–Peres–Zuo and Gan in the literature. But lead L4 contains a proof of the conjecture itself (every p ≥ 2, all boundary data, no log n, n = interior vertices only, uniform in B), the analogous sharp bound for 1 < p < 2, and a joint lower bound c·n^{β_p}log(1/ε) for every p ≥ 2 and every ε; L5 removes log n from the consensus theorem of the source |
| N219 | **CLAIMED for d = 2** (new) | consequence of Lai's Theorem C (frequency-localized version stated there; Sobolev version by HNS §10); d = 3 and the gap for d ≥ 4 unchanged |
| N235 | NO CHANGE | no uniform bound under any name (Burgers lattice, entropy-stable scheme, Obukhov chain, gyrostat chain) |

**Caution.** Numbers of the form "Hexagon 2612.0xxxx" are identifiers of the server hexagonmath.org, not of arXiv; the arXiv papers with the same numbers are unrelated.

Tools: arXiv (HTML month and week listings for 17 categories; API), Hexagon (search API), Zenodo (API), Crossref, web search, author homepages. OpenAlex was at its daily limit; zbMATH returned HTTP 502; Math-Net.Ru returned HTTP 403. Links: all 57 arXiv papers, 11 DOIs (at Crossref) and the Hexagon and Zenodo records cited in this file were opened by script on 21 Dec 2026, 20:26–20:50 PT; titles and authors agree with the text. Two exceptions: Zenodo record 25038539 answered in the search but not in the final check, and the handle of the Toronto thesis (N214) answers scripts with a robot check, so there I rely on the text of the thesis itself.

---

### N157 – Radial multipliers: ‖T_m‖_{L^p→L^p} ≍ sup_t t^{d/p}‖T_m[η(t·)]‖_p for all d ≥ 2, 1 < p < 2d/(d+1)

**Verdict: CLAIMED** (unrefereed manuscripts with AI assistance disclosed; the author is an established harmonic analyst). Recommended status: UNCLEAR (the refereed state is unchanged: PARTIALLY SOLVED).

**Translations used.** Sums of translates of circular/spherical measures; samples of the half-wave at separated space-time points; Hankel multipliers; circle tangencies and incidence counting; "Conjectures II–V" of Seeger's Padova notes; decoupling without ε-loss.

**New papers.**
1. X. Lai, *Radial Fourier multipliers in the plane*, Hexagon preprint 2612.04146v2, 19 December 2026 (v1 the same day; manuscript dated 17 December; 48 pp.).
   - Theorem A: K ∈ L^p(R²) radial, supp K̂ ⊂ {a ≤ |ξ| ≤ b}, 1 < p < 4/3 ⇒ ‖K∗f‖_p ≤ C_{p,a,b}‖K‖_p‖f‖_p.
   - Theorem B: for every bounded measurable radial m on R² and every fixed Schwartz g ≠ 0, 1 < p < 4/3: ‖T_m‖_{p→p} ≍ sup_{t>0} t^{2/p}‖T_m[g(t·)]‖_p.
   - Theorem 15.1: the same tests for L^p → L^{p,q}, p ≤ q ≤ ∞.
   - Theorem C: for every finite 1-separated P ⊂ R²×[1,∞) and all c_P: ‖Σ c_P F_P‖_p^p ≤ C_{p,χ} Σ r|c_P|^p, 1 < p < 4/3, F_P = χ̌∗σ_r(·−y).
   - External inputs: Guth–Wang–Zhang (Ann. of Math. 2020, Theorems 1.1, 1.2) and Bourgain–Demeter cone decoupling (Ann. of Math. 2015). It does **not** use the October 2026 local-smoothing manuscript.
2. X. Lai, *Radial Fourier multipliers on a fixed annulus*, Hexagon preprint 2612.04130v2, 19 December 2026 (37 pp.).
   - Theorem A: d ≥ 3, 1 < p < 2d/(d+1): for radial m supported in a fixed annulus, ‖T_m‖_{p→p} ≍ ‖F^{-1}m‖_p. Inequality (3.2) is for coefficients dominated by a product g(y)h(r), not for arbitrary coefficients.
   - Theorem 10.1 (all d ≥ 2): a sufficient condition in terms of the L^{p_c} norms of K on dyadic shells.
   - Inputs: the critical annular estimate of the October 2026 AI-laboratory manuscript (problem N158) and Temur's reverse square function estimate, arXiv:2611.07085 (AI-assisted, derived from that manuscript). So this part is conditional on N158-type claims.

**Match check.** The sheet asks for all d ≥ 2, 1 < p < 2d/(d+1), general bounded radial m, "in particular" m supported in {1/2 < |ξ| < 2}. Paper 1, Theorem B is exactly the question for d = 2 (full range, general m, arbitrary test function). Paper 2 covers only the "in particular" half for d ≥ 3. Not claimed by anybody: general bounded radial m for d = 3 and for d ≥ 4 with p ≥ 2(d−1)/(d+1).
The Hexagon records say: "A mix of human-written and AI-generated text", "Human understanding: some parts"; provenance statement: an AI system was used for assistance and the author takes responsibility.
What I read: paper 1, Sections 1–13 and 15, i.e. the whole proof for d = 2, once, step by step. **No error and no gap found.** The parts that carry the proof, with what I checked:
 – Section 5 (local iteration): the "heavy cube" measures, the exact identity behind (5.10), the L¹ and L² balances A = E/m, the exponents (5.2).
 – Lemma 6.1, Lemma 6.2 (restricted projections with a density constant; I recomputed (6.1), (6.2), (6.8) and the final exponent ε³/64).
 – Proposition 7.1 (matching estimate): recomputed (7.5)–(7.12) and the numerology at s = 0.55 (H^{0.0864} against H^{0.1−a}).
 – Lemma 8.1, Proposition 8.2 (here A ≤ √T is needed and assumed).
 – Section 9: the isometry V, the deletion rule, (9.17) from Proposition 7.1, (9.18), (9.19).
 – Section 10: the chain of scales with factor ∏(1+H^{−2}), the extra deletions at internal tangencies with much larger circles, (10.13)–(10.15).
 – Section 11 and the summation in Section 3 (converges exactly for p < 4/3).
(Section 14 contains only two elementary reformulations.) This is one reading, not an audit. **The paper deserves a second, independent check**; if it survives, N157, N159(b), N160, N219 are settled for d = 2.

**Older, less visible source.** A. Seeger, *Notes on radial and quasiradial Fourier multipliers* (lecture notes, Padova 2017/2018, people.math.wisc.edu/~aseeger/papers/trest-padova.pdf): Conjectures II–V are the problem and its Lorentz and L^p → L^q versions; "no such result is currently known in dimensions 2 and 3"; §7.2 summarizes Cladek.

**What a corollary of refereed work gives (missing on the sheet).** For d = 2 the characterization holds with an ε-loss in the *full* range: if m is radial, supported in {1/2 < |ξ| < 2}, 1 < p < 4/3 and ε > 0, then ‖T_m‖_{p→p} ≤ C_{ε,p}‖(1+|·|)^ε F^{-1}m‖_p. Derivation: put q = p′ > 4 and split K(x) = κ(|x|) into |x| ~ R. By duality and Hölder with weight r^{d−1}, one needs ∫_R^{2R}‖σ_r∗ψ∗g‖_q^q r^{−(d−1)(q−1)}dr ≤ C_ε R^ε‖g‖_q^q. Since σ_r∗ψ∗g is r^{(d−1)/2}Σ_±e^{±ir|D|}a_±(r,D)g plus a small error, and Guth–Wang–Zhang (rescaled) gives ∫_R^{2R}‖e^{ir|D|}P_1g‖_q^q dr ≤ C_εR^{1+(d−1)q/2−d+ε}‖g‖_q^q, the powers of R cancel up to R^ε. Sum over R. The same argument with Gan–He–Li–Wu (arXiv:2502.05973v2) gives the ε-loss version for d ≥ 3, p′ ≥ p(d).

**Searches.** Web: "radial Fourier multiplier conjecture Heo–Nazarov–Seeger Cladek improvement … 2024 2025 2026" (5 hits, found paper 2); Hexagon API: all:"radial" AND all:"multiplier" (6, found both), au:Lai (20), all:"local smoothing" (2); arXiv API: abs:"radial Fourier multipliers" OR abs:"radial multipliers" (31, nothing else after 2024 on the question); Crossref "radial Fourier multipliers characterization" from 2023 (10, nothing); Zenodo title "Fourier multipliers" (4, nothing).

**Links.** https://hexagonmath.org/2612.04146v2 — 200, Xudong Lai. https://hexagonmath.org/2612.04130v2 — 200, Xudong Lai. https://arxiv.org/abs/2611.07085 — 200, Faruk Temur. Seeger's notes — 200. DOI 10.1007/s11511-011-0059-x, 10.1007/s12220-010-9171-y — Crossref 200.

---

### N160 – Range of Hypothesis Sph(p,d)

**Verdict: CLAIMED for d = 2** (full conjectured range 1 ≤ p < 4/3); NO CHANGE for d ≥ 3. Recommended status: UNCLEAR for d = 2.

**Citation.** Lai, Hexagon 2612.04146v2, inequality (13.1) in Section 13.1: ‖∫_0^∞ψ∗σ_r∗h(·,r)dr‖_p ≤ C_p‖h‖_{L^p(dy r dr)}, 1 < p < 4/3, for every Schwartz ψ on R² with ∂^αψ̂(0) = 0, |α| < 4; "The vanishing condition just used also covers the cutoffs in Hypothesis Sph(p,2) of [8]", where [8] is Heo–Nazarov–Seeger II. Also Corollary 12.1 (compactly supported frequency cutoff). p = 1 is trivial.

**Match check.** (0.3) of Heo–Nazarov–Seeger II integrates over r ≥ 1 with a fixed ψ = ψ₀∗ψ₀ whose Fourier transform vanishes to order 100d at 0; take h supported in r ≥ 1. Exact match for d = 2. The d ≥ 3 paper (2612.04130) treats only coefficients dominated by products g(y)h(r), so it says nothing about Sph(p,d) for d ≥ 3.

**Sheet correction (refereed literature).** The bullet "Weakened version" says that with the weight r^{d−1+ε} the inequality is known for p ∈ [1,6/5] if d = 2 and p ∈ [1,4/3] if d = 3, by decoupling. For d = 2 the ε-loss version is known in the full range 1 ≤ p < 4/3, by Guth–Wang–Zhang (derivation in the N157 block; it does not use the product structure). For d ≥ 3 it holds for p′ ≥ p(d) by Gan–He–Li–Wu (for d = 3: p ≤ 10/7).

**Consequences if (13.1) is correct** (Heo–Nazarov–Seeger II, Theorem 1.1 and Corollaries 1.3, 1.4, all stated for d ≥ 2 under Sph(p₁,d)): N157 for d = 2, N159(b) for d = 2, and N219 for d = 2 (next blocks).

**Searches.** As N157; arXiv listings of math.CA for December 2026 (242 entries, all titles scanned); Hexagon all:"spherical means" (0), all:"decoupling" (17, nothing on cones), all:"Kakeya" (6).
Related new item, not enough by itself: J. Du, *Parabola decoupling inequalities with constant loss*, arXiv:2612.14426 (9 Dec 2026; the acknowledgment says the proof was obtained with an AI system): for the parabola, α⁶|{|F| > α}| ≤ C(Σ‖f_θ‖_∞²)²Σ‖f_θ‖₂² with C independent of δ. By integrating in α this gives ℓ^p decoupling without ε-loss for p > 6 for the parabola. A cone version would give N219 and N160 for d = 2 in the smaller range q > 6, p < 6/5.

---

### N159 – Cone multipliers (a) and the weak-type endpoint (b)

**Verdict: CLAIMED** (new claims for both parts); recommended status UNCLEAR.

**(b), d = 2.** Heo–Nazarov–Seeger II (J. Geom. Anal. 21 (2011), 96–117), Corollary 1.3: "Let d ≥ 2 and p₁ > 1, and suppose that Hypothesis Sph(p₁,d) holds … If λ = d(1/p−1/2)−1/2 and 1 < p < p₁ then ‖F^{-1}[ρ_λ f̂]‖_{L^{p,∞}(R^{d+1})} ≤ C_p‖f‖_{L^p}". With Lai's (13.1), Sph(p₁,2) for every p₁ < 4/3, this gives (b) for d = 2 and all 1 < p < 4/3. The paper does not mention this consequence for cones; it is immediate. Status of the input: CLAIMED (see N157). Nothing new for (b) with d = 3 or with d ≥ 4, p ≥ 2(d−1)/(d+1).

**(a), all d.** D. Goel, *Stein's (1979) cone multiplier conjecture is true in every dimension*, Hexagon 2612.02023v1 (14 Dec 2026) and Zenodo 10.5281/zenodo.25344862 (v2, 17 Dec 2026), Theorem 1.1: T_a^λ is bounded on L^p(R^{n+1}) for all n ≥ 2, 1 < p < ∞, λ > max{0, n|1/p−1/2|−1/2}. The statement is exactly (a). It is deduced from the October 2026 AI-laboratory manuscript (N158) through a planar AA* maximal lemma, a square-function lemma and Chang–Wilson–Wolff. Provenance statement: "This work was done overwhelmingly by AI models". The same contributor has 353 items on the same server, many of which claim famous conjectures, so I give this claim very low weight; it was not checked. By policy: CLAIMED.

**Refereed/preprint state unchanged.** (a) for d = 2 (Guth–Wang–Zhang with Mockenhaupt); the survey He–Li (Sci. Sin. Math. 2026) was already recorded. S. Fang, D. He, X. Li, *Maximal cone multipliers: sharp L^p estimates in R³ and beyond*, Math. Ann. 395 (2026), no. 3, Article 64, DOI 10.1007/s00208-026-03495-5, concerns maximal truncated operators.

**Why the ε-loss result (a) does not give (b) by the known ε-removal.** Tao (*The weak-type endpoint Bochner–Riesz conjecture and related topics*, Indiana 1998) passes from the strong-type conjecture to the weak-type endpoint for balls. The method (Christ's) uses an L² restriction bound and Hölder on balls of radius 2^k. For the cone the dyadic kernel pieces live near the light cone, of measure 2^{kd} in a ball of measure 2^{k(d+1)}, and Hölder loses 2^{k(1/p−1/2)}. So this shortcut fails; Lai's method (density decomposition at scales depending on the level) replaces it.

**Searches.** Hexagon all:"cone multiplier" (1), arXiv API abs:"cone multiplier(s)" (17: 2611.30520 noncommutative planar local smoothing; 2605.19500, 2505.13108 bilinear cone multipliers; 2511.05243 FIO-cone multipliers in R³; none on (a) for d ≥ 3 or (b)); Zenodo title "cone multiplier" (1); Crossref endpoint/cone (8, nothing).

---

### N219 – Endpoint (ε = 0) local smoothing

**Verdict: CLAIMED for d = 2** (all q > 4), as a consequence of Lai's planar Theorem C; NO CHANGE for d = 3 and for d ≥ 4, 2d/(d−1) < q ≤ 2(d−1)/(d−3).

**Citation and derivation.** Lai, Hexagon 2612.04146v2, after Theorem C: by duality, for q > 4, ∫_1^∞∫_{R²}|e^{2πir|D|}P_χf(y)|^q dy r^{1−q/2}dr ≤ C_{q,χ}‖f‖_q^q. Restrict to 2^k ≤ r ≤ 2^{k+1} and rescale: ∫_1^2‖e^{it|D|}P_kf‖_q^q dt ≤ C2^{kq(1/2−2/q)}‖f‖_q^q, uniformly in k, which is the endpoint estimate with σ_q = 1/2−2/q for one frequency annulus.
For the Sobolev (indeed F^{q}_{σ_q,q} → F^q_{0,1}) form: the proof of Theorem 1.2 in Heo–Nazarov–Seeger (Acta Math. 2011, §10) uses only Proposition 10.3, i.e. Lemma 6.2, a version of the sphere inequality for radii ≥ 2^ℓ and data constant at scale 2^ℓ with a gain 2^{−ℓε}. That gain follows from Sph(p₁,d), p < p₁, by interpolation with the trivial p = 1 bound, exactly as in Heo–Nazarov–Seeger II, Proposition 3.1. So Sph(p₁,2) for all p₁ < 4/3 gives the conjecture of the sheet for d = 2, q > 4. (I checked the list of inputs of §10, not every line.)

**Openness statement now outdated for d = 2:** Roos–Seeger, arXiv:2511.11283v2 (May 2026), "no such endpoint bound is currently available in dimensions two and three"; Gan–He–Li–Wu v2 (Jan 2026), Remark 1.4.

**New postings checked, not relevant to σ = 1/q:** S. Lee, S. Lee, F. Zhang, S. Zhao, *Endpoint estimates for spherical variation operators*, arXiv:2612.23751 (15 Dec 2026) (endpoint in the L^p → L^q variation problem); Lai–Liu, arXiv:2612.26394, 2612.26937 (16 Dec 2026); He–Sikora, arXiv:2612.14230 (critical exponent, logarithmic); Wang–Yan, arXiv:2612.07316, and Wang, arXiv:2612.20726 (hyperbolic spaces, conditional on the Euclidean estimate); J. Chen, Zenodo 25443653 (20 Dec 2026, fractal time sets; loss at the endpoint).

**Searches.** arXiv API abs:"local smoothing" AND (endpoint OR "without loss" OR "epsilon removal") (20), all:"local smoothing" since 1 Dec 2026 (13), abs:"spherical maximal" since 15 Nov 2026 (7); web search ×2; Hexagon and Zenodo as above.

---

### N158 – Sogge's local smoothing conjecture

**Verdict: CLAIMED (unchanged; stays UNCLEAR).** No refereed version and no named independent verification of the 25 October 2026 AI-laboratory manuscript. Public trackers (read 21 Dec 2026; last checked 15 and 17 Dec 2026): "The preprint is not peer reviewed, and no expert review is named".
New since the first sweep: more papers *use* the claim (Lai 2612.04130; Goel 2612.02023; J. Chen, Zenodo 25443653 and 25443721; D. Bhattacharjee, Zenodo 23709183, weak-type endpoint Bochner–Riesz in every dimension via Tao 1998 and Beltran–Roos–Seeger; Wang–Yan 2612.07316 states its result conditionally). None checks it. d = 2 remains the refereed case. Translation used: critical annular estimate; quaternionic Monge–Ampère; conserved current of the wave.
Remark: 2611.30520 (Lai–Liu, 23 Nov 2026) states the planar critical estimate with constant [log(2+N)]^{1/2} for operator-valued data, with a proof written out in full (112 pp.); it covers only d = 2.

---

### N165 – Growth of G(M) for critical SQG

**Verdict: PARTIAL – NEW RESULT, by corollary from published theorems.** Two of the items under "What remains" can be settled: any nontrivial (unbounded) lower bound, on T² *and* on R², without the 2026 correction of Drivas–Elgindi–Jeong; and the question whether the double exponential is sharp: it is not, and this has been in the literature since 2012 (item (2)). The true growth remains open.

Notation: G(M) = sup{sup_t‖∇θ(t)‖_∞/‖∇θ₀‖_∞ : ‖θ₀‖_∞ ≤ M}, θ_t + u·∇θ + Λθ = 0, u = R^⊥θ.

**(1) G(M) → ∞ as M → ∞, on T² and on R².**
*Published input.* I.-J. Jeong, J. Kim, *Strong ill-posedness for SQG in critical Sobolev spaces*, Anal. PDE 17 (2024), no. 1, 133–170, DOI 10.2140/apde.2024.17.133, Theorem B with **Remark 4.3**: there is Θ₀ ∈ W^{1,∞}(T²) such that inviscid SQG has no solution in L^∞([0,δ];W^{1,∞}) with data Θ₀, for any δ > 0. Remark 1.1: T² can be replaced by R².
*Important:* the journal version of Remark 4.3 differs from arXiv v1 (2107.07739v1, the version in the project's note). In v1 the remark sums disjointly supported pieces in L^∞, which is wrong; the journal version chooses 0 < α < 1/4, α = c₀′/2, and uses one bubble: ‖θ(T_ℓ)‖_{W^{1,∞}} ≥ n^{−α}‖θ^{(n)}(T_ℓ)‖_{Ẇ^{1,∞}} ≳ ℓ^{−c₀′}n^{c₀′−α} → ∞. I checked that the lemmas it uses (Lemma 3.4; Claims I–III) need only the W^{1,∞} bound and that α > 1/2 enters the paper only through Θ₀ ∈ H².
*Two small repairs are needed in the printed proof (both versions; found in a second check of this block).* (a) The bump: with supp φ ⊂ B(0,1/8) and centres 4^{−n}(1/4,1/16) (journal) the n-th bubble crosses the axis x₂ = 0, since 1/16 < 1/8, and the facts used in Lemma 4.2 and Claim I (2x₂ ≤ x₁; sup x₁/inf x₁ < 3/2 on a bubble; ratio > 2 between neighbouring bubbles) fail: max(2x₂−x₁) = +0.155·4^{−n}, and the ratios are 3 and 4/3. With supp φ ⊂ B(0,1/32), φ(0) = 1, they hold: −0.055·4^{−n}, 1.29, 3.11. (b) The relation "Φ(t,Ω_n) ∼ Ω_n" should be defined by Φ_j(t,x)/x_j ∈ [1/2,2], j = 1, 2; this is what the Gronwall argument of Claim III proves, and it is what I_n(t) ≥ a₀I_n(0) needs (containment in the ball of radius 4^{−n−1} gives no lower bound for Φ₂). Everything below uses the data with this φ.
*Derivation.* G is non-decreasing. Suppose G ≤ K for all M. Mollify: Θ₀^ε smooth, ‖Θ₀^ε‖_∞ ≤ m := ‖Θ₀‖_∞, ‖∇Θ₀^ε‖_∞ ≤ ‖∇Θ₀‖_∞. Let Θ^ε solve Θ_s + U·∇Θ + εΛΘ = 0 with data Θ₀^ε. Then ε^{−1}Θ^ε(x,t/ε) solves critical SQG with sup norm ≤ m/ε, so ‖∇Θ^ε(s)‖_∞ ≤ K‖∇Θ₀‖_∞ for all s ≥ 0 and ε > 0. Also ‖Θ^ε‖_∞ ≤ m, and ∂_sΘ^ε = −U^ε·∇Θ^ε − εΛΘ^ε is bounded in L^∞_sL²(T²). By Arzelà–Ascoli (spatial Lipschitz bound, Lipschitz in time in L²) a subsequence converges uniformly on T²×[0,1] to some Θ ∈ L^∞([0,1];W^{1,∞}), U^ε → R^⊥Θ in L², and Θ solves inviscid SQG with data Θ₀. This contradicts Remark 4.3. On R² the same argument works with locally uniform convergence of Θ^ε and weak L² convergence of U^ε; there ΛΘ^ε is bounded in L² by the H¹ estimate ‖∇Θ^ε(s)‖₂ ≤ exp(s·sup‖∇Θ^ε‖_∞)‖∇Θ₀‖₂. ∎
*Match check.* The sheet lists as open "unbounded growth on R²" and labels the torus statement "conditional on a corrected 2026 theorem". Both can be replaced by this corollary (refereed input; no rate).
**(1′) With a rate: G(M) ≥ c(log M)^{c₂} for M ≥ M₀, with absolute constants c, c₂ > 0** (T², and R² by their Remark 1.1). This needs the *proof* of Jeong–Kim, not only the statement, and half a page:
 (i) Take the truncated datum Θ₀ = Σ_{n=n₀}^N n^{−α}θ^{(n)}_{0,loc}, α = c₀′/2 (their (5-1) with the α of Remark 4.3); ‖Θ₀‖_∞ = m and ‖∇Θ₀‖_∞ ≤ C are independent of N, ‖Θ₀‖_{H³} ≤ e^{CN}. Suppose ‖∇Θ‖_∞ ≤ K, K ≥ 1, on [0,c/K]. In Lemma 4.2 and Claims I–III (with Lemma 3.4 in place of Lemma 3.2) the solution enters only through ‖∇Θ‖_∞+‖Θ‖_∞ ≤ CK and T ≤ c/K, so (with the repairs (a), (b) above) they hold with absolute constants, uniformly in α ∈ (0,1/4), and T_k = min{c/K, c/(K+Σ_{j<k}j^{−α})}. For k ≥ ℓ = (CK)^{1/(1−α)} one has T_k ≥ ck^{α−1}, so (4-8), (4-9) give height(n-th bubble at time T_ℓ) ≤ C4^{−n}(n/ℓ)^{−c₀′}. As Θ is odd in x₂ and equals n^{−α}4^{−n} somewhere on that bubble, ‖∇Θ(T_ℓ)‖_∞ ≥ cn^{−α}(n/ℓ)^{c₀′}. With n = N: K ≥ cN^{c₀′/2}K^{−c₀′/(1−α)}, i.e. K ≥ c₁N^{c₂}, c₂ = (c₀′/2)/(1+c₀′/(1−α)).
 (ii) Hence, with K = c₁N^{c₂}/2, there is a first time T₁ ≤ c/K with ‖∇Θ(T₁)‖_∞ = K. On [0,T₁] the logarithmic Sobolev inequality gives (log‖Θ‖_{H³})′ ≤ CK(1+log‖Θ‖_{H³}), and KT₁ ≤ c, so ‖Θ‖_{H³} ≤ e^{C₃N}.
 (iii) Let Θ^ε solve the equation with the extra term εΛΘ^ε and the same datum, w = Θ^ε−Θ. Then ‖w(T₁)‖₂ ≤ CεT₁e^{KT₁}sup‖ΛΘ‖₂ ≤ εe^{CN}, and ‖w‖_∞ ≤ C‖w‖₂^{1/2}‖∇w‖_∞^{1/2}+C‖w‖₂. By scaling ‖∇Θ^ε‖_∞ ≤ G(m/ε)‖∇Θ₀‖_∞. If this were ≤ K/4, then comparing the difference quotients of Θ and Θ^ε at the maximum point of |∇Θ(T₁)| with step e^{−C₄N} (allowed because Θ(T₁) is bounded in C^{1,1/2} by e^{CN}) would give K/4 ≤ e^{C₅N}ε^{1/2}, which is false for ε = e^{−C₆N}. So G(me^{C₆N}) ≥ c₃N^{c₂} for all large N, and G is non-decreasing. ∎
*Match check.* The sheet says that no explicit rate is known. This rate and the bound (2b) below give c(log M)^{c₂} ≤ G(M) ≤ Ce^{CM}. (A second, independent check of (1), (1′), (2a), (2b) found no gap apart from the repairs recorded here; it is not a formal audit.)

**(2) Upper bound on T² (and R²).**
**Correction (21:37 PT, 21 December): the single exponential is published; an earlier version of this block called it new, which was wrong.**
 – *R²:* C. Miao, L. Xue, *Global well-posedness for a modified critical dissipative quasi-geostrophic equation*, J. Differential Equations 252 (2012), no. 1, 792–818, DOI 10.1016/j.jde.2011.08.018, arXiv:0901.1368v6. The equation is θ_t + u·∇θ + ν|D|^αθ = 0, u = |D|^{α−1}R^⊥θ; for α = 1 it is the critical SQG equation. Theorem 1.1 (all α ∈ ]0,2[, θ₀ ∈ H^m(R²), m > 2): sup_t‖∇θ(t)‖_∞ ≤ C‖∇θ₀‖_∞exp{C‖θ₀‖_∞}. Remark 1.1: "In particular, when α = 1, (1.2) is a slight improvement of the corresponding bound in [20], where it is a double exponential type." I read Section 5: the case α = 1 is contained in Case II (α ∈ [1,2[), with the modulus ω′(ξ) = γ/(4ξ) for ξ > δ; the improved estimate of the drift (Lemma 5.2) is quoted from two other papers "simply extended" to α = 1.
 – *T²:* M. Dabkowski, A. Kiselev, L. Silvestre, V. Vicol, *Global well-posedness of slightly supercritical active scalar equations*, Anal. PDE 7 (2014), no. 1, 43–72, DOI 10.2140/apde.2014.7.43, arXiv:1203.6302, Section 3. Their assumptions (1.2), (1.3), (1.10) allow m(r) = c/r, i.e. L = Λ, and then the preserved moduli (3.3)–(3.4) satisfy ω_B′(ξ) = γc/(2ξ) for ξ > δ(B) = κc/B and ω_B′(0) = B. Choosing B with ω_B(2‖θ₀‖_∞/‖∇θ₀‖_∞) = 2‖θ₀‖_∞ gives ‖∇θ(t)‖_∞ ≤ B ≤ C‖∇θ₀‖_∞exp(C‖θ₀‖_∞) for ‖θ₀‖_∞ ≥ 1. The paper does not state this bound.
 – So the items "single-exponential bound" and "periodic version" under "What remains" on the sheet are settled by refereed papers; Choi (2023) quotes Miao–Xue only for the case of a smoother velocity. Items (2a), (2b) below are kept as alternative proofs only.
*(2a) From published theorems only: G(M) ≤ exp(CM log(2+M)).* P. Constantin, A. Tarfulea, V. Vicol, *Long time dynamics of forced critical SQG*, Comm. Math. Phys. 335 (2015), 93–141, Theorem 4.3 (f = 0, κ = 1): for 0 < α ≤ min{ε₀/M, 1/4}, [θ(t)]_{C^α} ≤ max{[θ₀]_{C^α}, M/ε₀}; for f = 0 the proof gives [θ(t)]_{C^α} ≤ [θ₀]_{C^α} =: A, since the right side of (4.29) vanishes, and this version is needed here. At a maximum point of |∇θ| their (5.15), (5.18) and the C^α lower bound of Constantin–Vicol (GAFA 22 (2012), Theorem 2.2; the exponent printed in (5.16) of CTV should read (3−2α)/(1−α)) give, for g = ‖∇θ‖_∞,
(g²)′ ≤ C M^{1/2} g³ − c g^{2+1/(1−α)} A^{−1/(1−α)}, hence sup_t g ≤ max{g(0), (C M^{1/2})^{(1−α)/α}A^{1/α}}.
With α = min{ε₀/M, 1/4} and [θ₀]_{C^α} ≤ (2M)^{1−α}g(0)^α this is ≤ max{1, (CM^{3/2})^{(1−α)/α}} g(0) ≤ exp(CM log(2+M)) g(0). So the bound (1.2) of KNV is not sharp on T², and Choi's exp(C_γM^γ), γ > 1 (R² only), is improved.
*(2b) Single exponential: G(M) ≤ C exp(CM) on T² and R².* Known, see the correction above; this is a variant of the published proofs, which combines the KNV modulus-of-continuity scheme with the CTV/CV pointwise dissipation bound. Proof:
 Let ω(ξ) = ξ − ξ^{3/2} for 0 ≤ ξ ≤ δ and ω(ξ) = ω(δ) + γ log(ξ/δ) for ξ > δ, with small universal constants 0 < γ < δ/2; ω is concave, unbounded, ω′(0) = 1, ω″(0+) = −∞. *Claim:* a smooth solution whose data have strict modulus ω keeps it for all time. As in KNV it is enough to exclude a first time t₁ with θ(x,t₁) − θ(y,t₁) = ω(ξ), ξ = |x−y| > 0, while ω is a modulus for θ(·,t), t ≤ t₁.
 – *ξ ≤ δ.* The KNV computation applies word for word. It uses only ∫_δ^∞ω(η)η^{−2}dη = (ω(δ)+γ)/δ ≤ 2 and ω″(ξ) = −(3/4)ξ^{−1/2}: the time derivative of θ(x)−θ(y) is ≤ ξ[A(3+log(δ/ξ)) − (3/(4π))ξ^{−1/2}] < 0 for δ small.
 – *ξ > δ.* Put h = y−x, f(z) = θ(z+h)−θ(z), D = (1/2π)∫|f(x)−f(x+z)|²|z|^{−3}dz. The function |δ_hθ(z)|²/ω(|h|)² has its maximum, 1, at (x,h). Since (∂_t + u·∇_x + δ_hu·∇_h + Λ)δ_hθ = 0 and 2fΛf = Λ(f²) + D, at this point ∂_t|δ_hθ|² ≤ 2ω(ξ)ω′(ξ)|δ_hu(x)| − D.
   (i) Cut off at radius r = Kξ, move the difference δ_{−h} to the kernel and subtract θ(x): D ≥ ω(ξ)²/(2r) − Cω(ξ)ξ∫_{r/2}^∞ω(s)s^{−3}ds ≥ (ω(ξ)²/(Kξ))[1/2 − (C/K)(1 + 2γ(1+log K)/δ)] ≥ c₁ω(ξ)²/ξ for K large (ω(ξ) ≥ ω(δ) ≥ δ/2).
   (ii) Split R^⊥ at radius ρ = 4ξ: the inner part is ≤ C(ρD)^{1/2} by Cauchy–Schwarz, the outer part is ≤ Cξ∫_{ρ/2}^∞ω(s)s^{−2}ds = Cξ(ω(2ξ)+γ)/(2ξ) ≤ C′ω(ξ). So |δ_hu(x)| ≤ C(ξD)^{1/2} + C′ω(ξ).
   (iii) With ω′ = γ/ξ: 2ωω′|δ_hu| ≤ D/2 + C″γ(1+γ)ω²/ξ, so ∂_t|δ_hθ|² ≤ −(c₁/2 − C″γ(1+γ))ω²/ξ < 0 for γ small. Contradiction.
 *Conclusion.* ω_B(ξ) = ω(Bξ) is preserved by scaling. With L = ‖∇θ₀‖_∞ choose B = (δL/(2M))e^{2M/γ}; then ω_B(2M/L) > 2M, and by concavity ω_B(ξ) > min(Lξ,2M) ≥ |θ₀(x)−θ₀(y)|. Hence ‖∇θ(t)‖_∞ ≤ B, i.e. **sup_t‖∇θ(t)‖_∞ ≤ (δ/(2M)) e^{2M/γ}‖∇θ₀‖_∞ for M ≥ 1.** (On R² the first-touching argument for decaying data is as in Dong–Du 2008 and Choi 2023.) ∎
 The gain over KNV: for ξ > δ they pay a factor 2 + log(ξ/δ) in the modulus of u, hence log log growth of ω; the bound (ii) has no logarithm. The gain over CTV and Choi: they use D ≥ c|δ_hθ|³/(M|h|) with the global size M; (i) uses the local size ω(ξ).
*Why e^{CM} is the natural limit of the method.* The proof uses about u only |δ_hu| ≤ C(|h|D)^{1/2} + Cω(|h|), which also holds for the critical Burgers equation u_t + uu_x + Λu = 0 (Kiselev–Nazarov–Shterenberg 2008). For the datum −M sin x my numerics give growth ratios 1.43 (M = 2), 10.8 (M = 4), ≥ 1.2·10² (M = 6, slightly under-resolved), consistent with e^{cM}. (Evidence only.)

**Searches.** Web: "critical dissipative SQG gradient bound single exponential logarithmic modulus of continuity …" (5 hits: Choi in two versions, KNV, Kiselev's lecture, Miao–Xue arXiv:0901.1368, which I first dismissed by mistake as a result for smoother velocities only; its case α = 1 is the critical equation, see the correction above); "strong ill-posedness W^{1,∞} OR C¹ SQG norm inflation" (5: Elgindi–Masmoudi, Córdoba–Martínez-Zoroa, Jeong–Kim, 2409.18900, 2610.12011); "critical Burgers … gradient growth exponential" (5, nothing). arXiv: abs:SQG and abs:"quasi-geostrophic" since 1 Nov 2026 (6 and 10). Opened: arXiv 1308.0640, 1110.0179, 1506.06375, 2112.06416, 2608.24375 (Caselli, Aug 2026: the CTV argument; Theorem 1.1 states only C(‖θ₀‖_∞,‖∇θ₀‖_∞)), 2107.07739 and the journal version.

---

### N169 – Finite-time blow-up for inviscid SQG

**Verdict: CLAIMED (unchanged; UNCLEAR).** Silvestre's manuscript is still v1 (Hexagon 2612.02082v1; homepage PDF last modified 14 Dec 2026); no independent verification and no error report found (web search, trackers dated 15 Dec 2026).
**New dependent claims for the other alternative of the question (R², compactly supported data):**
- X. Xu, *Finite-time loss of regularity for the inviscid surface quasi-geostrophic equation on the plane*, Zenodo v1.1, 21 Dec 2026, DOI 10.5281/zenodo.25499189, Theorem 1: a nonnegative centrally even θ₀ ∈ C_c^∞(R²) whose classical solution loses regularity in finite time. AI-assisted (declared), unrefereed; uses "two strip constructions of Silvestre".
- Z. Wang, *Local insertion of finite-time singularities for inviscid surface quasi-geostrophic flow*, Zenodo, 21 Dec 2026, DOI 10.5281/zenodo.25473357, Theorem 1.1: an even nonnegative f ∈ C_c^∞(R²) with finite lifespan and ∫‖∇θ‖_∞dt = ∞; Theorem 1.2: insertion near any even Schwartz function. Uses estimates and a formalized revision of Silvestre's construction; unrefereed.
Both stand or fall with Silvestre's strip theorems. So both alternatives of the sheet's question (T² or R²) now have a claimed positive answer; none is refereed.
**Searches.** Hexagon all:SQG, all:"quasi-geostrophic" (1 each); Zenodo title "quasi-geostrophic" (33, sorted by date), title SQG (36); arXiv as in N165; web ×1.

---

### N164 – Supercritical dissipative SQG, 0 < α < 1/2

**Verdict: NO CHANGE (STILL OPEN).**
**Translations.** Drift–diffusion with supercritical drift; stability of an inviscid singularity under fractional viscosity; vanishing viscosity at large amplitude (θ = MΘ turns the equation into inviscid SQG with viscosity 1/M).
None of the three inviscid manuscripts of N169 mentions dissipation, and their constructions give no blow-up rate and no stability, so nothing passes to α > 0. A soft consequence (as in N165(1), from Jeong–Kim): for every α ∈ (0,1/2) there is no bound sup_t‖∇θ(t)‖_∞ ≤ K‖∇θ₀‖_∞ with K independent of the size of the data. This is far from blow-up.
**Searches.** arXiv month listing December 2026 (math.AP, 1042 titles) and API as above; Hexagon all:"fractional dissipation" (0), all:"supercritical" (15, none on SQG), all:"active scalar" (0); Zenodo description "supercritical" AND "quasi-geostrophic" (0), title "fractional dissipation" (0); web ×1 (Zhang–Li v3, Coti Zelati–Vicol, Liu–Pan–Wu: all known). Most recent confirmation of openness: Kumar, arXiv:2608.23059 (24 Aug 2026), already in the first sweep.

---

### N215 – Factorization formula in the fully continuous setting

**Verdict: PARTIAL – by corollary from a refereed theorem that is missing on the sheet** (Poisson environment, no rate). Fields correlated in time: NO CHANGE (open).

**Translations used.** Local limit theorem for directed polymers; Brownian directed polymers in a Poissonian environment; quenched local limit theorem / passive scalar (stochastic flows); homogenization of the random heat equation; stretched polymers and crossing Brownian motion (Ornstein–Zernike).

**The missing paper.** V. Vargas, *A local limit theorem for directed polymers in random media: the continuous and the discrete case*, Ann. Inst. H. Poincaré Probab. Statist. 42 (2006), 521–534, DOI 10.1016/j.anihpb.2005.08.002, arXiv:math/0503596, **Theorem 2.9** (Brownian motion in R^d, d ≥ 3; environment = Poisson point process η on R₊×R^d; unit-volume tube V_t; L² region λ²(β) < λ(d)): if l_t → ∞, l_t = o(t^a), a < 1/2, then for every A > 0
P^x(e_{0,t} | ω_t = y) = P^x(e_{0,l_t}) P^y(ē_{0,l_t}) + δ_t^{x,y}, sup_{|y−x| ≤ A√t} Q|δ_t^{x,y}|² → 0, and = Z^x_∞ P^y(ē_{0,t}) + δ̄_t^{x,y} with sup_{|y−x| ≤ A√t} Q|δ̄_t^{x,y}| → 0
(e_{0,t} = exp(βη(V_t) − λ(β)t), ē its time reversal). This is the factorization formula in a fully continuous, non-Gaussian setting at the diffusive scale. It is quoted as Theorem 4.3.1 in the survey F. Comets, C. Cosco, *Brownian polymers in Poissonian environment: a survey*, arXiv:1805.10899 (v2, 2023), which also has the shear invariance (4.1.3)–(4.1.5).

**Corollary: the whole sub-ballistic range for the Poisson environment.** For every ε(t) → 0: sup_{|y−x| ≤ ε(t)t} Q|P^x(e_{0,t} | ω_t = y) − Z^x_∞ Z^{y,←}_∞| → 0, in the whole L² region.
*Derivation.* The shear (s,z) ↦ (s, z+sv) preserves the law of η and carries unit balls in each time slice to unit balls. With v = (y−x)/t it maps the bridge x → x to the bridge x → y, so P^x(e_{0,t}|ω_t = y) in η equals P^x(e_{0,t}|ω_t = x) in the sheared environment. Apply Theorem 2.9 with y = x to the sheared environment: P^x(e_{0,t}|ω_t = y) = Z^{x,(v)}_{l_t} Z^{y,←,(v)}_{l_t} + δ, with Q|δ|² → 0 uniformly in x, y, where Z^{(v)}_l is the partition function of Brownian motion with drift v. To remove the tilt choose l_t → ∞ so slowly that also ε(t)²l_t → 0. By Girsanov and Hölder,
Q(Z^{x,(v)}_l − Z^x_l)² = P⊗P[e^{λ²N_{0,l}}(D_l−1)(D̃_l−1)] ≤ (P⊗P e^{(1+κ)λ²N_{0,∞}})^{1/(1+κ)} (E|D_l−1|^{q})^{2/q} → 0, D_l = exp(v·(ω_l−x) − |v|²l/2), because |v|²l_t → 0 and the L² region is open. Finally Z^x_{l_t} → Z^x_∞ in L². ∎
*Match check.* The question asks for |x−y| < (t−s)^σ, all σ < 1, for a stationary field with fast decaying correlations, with a rate. The corollary gives every σ < 1 for the Poisson field (independent in time), without a rate. It replaces the only source on the sheet for this case, an AI-generated deposit (Shmalo, Zenodo 2026), by a derivation from a refereed theorem.

**Other papers opened.** A. Dunlap, Y. Gu, *A quenched local limit theorem for stochastic flows*, J. Funct. Anal. 282 (2022), 109372, arXiv:2105.07907, Theorem 1.1: the analogue for a passive particle in a white-in-time velocity field (density = Gaussian × stationary field, with a rate, also for |x|² ≤ ct log t). Dunlap–Gu–Ryzhik–Zeitouni (ARMA 2021, on the sheet of N214): Gaussian potentials *correlated in time*, small β, macroscopic smooth data only. Ioffe–Velenik, *Crossing random walks and stretched polymers at weak disorder* (Ann. Probab. 2012), Ioffe (arXiv:1412.0229): time-independent potentials, ballistic regime. Junk–Lacoin, arXiv:2611.02998 (known). Cao–Rang–Wu, arXiv:2608.29501 (Brownian polymers with long-range spatial covariance) and Hong–Xiong–Xu, arXiv:2611.36845 (27 Nov 2026; superprocesses in such an environment): white in time; thresholds, no factorization.

**What remains open.** Fields correlated in time (even at the diffusive scale I found no point-to-point statement); rates for the Poisson field; weak disorder outside the L² region.

**Searches.** arXiv API abs:"local limit theorem" AND abs:polymer (11, found Vargas), abs:"directed polymer(s)" since 1 Sep 2026 (13 each), authors Lacoin (77), Khanin (60), Navarro Lameda/Hurth, Cosco; web ×3 (time-correlated noise; stretched polymers; Poissonian environment), 5 hits each; Hexagon all:"directed polymer" (0), all:"weak disorder" (2, not relevant); Zenodo title "directed polymer(s)" (1 + 4, not relevant).
**Links.** arXiv math/0503596, 2105.07907, 1805.10899 — 200; Crossref 10.1016/j.anihpb.2005.08.002 and 10.1016/j.jfa.2021.109372 — 200.

---

### N214 – Uniqueness of global solutions in weak disorder

**Verdict: NO CHANGE for the conjecture** (almost sure uniqueness, all b, general forcing). One credit correction and one easy extension.

**Translations used.** One force–one solution; Martin boundary of the random heat equation; infinite-volume polymer measures; physical invariant measures of a skew product; ancient/eternal positive solutions; pullback attractors.

**Credit correction (older, less visible work).** B. Navarro Lameda, *On global solutions of the parabolic Anderson model and directed polymers in random environment*, Ph.D. thesis, University of Toronto, June 2020, https://hdl.handle.net/1807/101338. It already contains the semi-discrete results that the sheet dates to May 2026 (arXiv:2605.23222, 2605.09377): Theorem 1.6 (= 6.3: positive global stationary solutions of the equation on Z^d×R with ln Z(x,t) = o(|x|^{1−ε}) are unique up to rescaling, small β), Theorem 1.7 (attraction of all data with |ln f| ≤ c|x|^{1−ε}, in probability), Theorem 1.8 (= 4.1: factorization for |x−y| < (t−s)^σ, σ < 1), Theorem 1.9 (Gaussian lower tail of the partition function). It says that b ≠ 0 in continuous space "would be a simple consequence of shear-invariance". It is the "will be published elsewhere" of the source.

**Extension available from refereed input.** Reduction (C) of our sheet needs only (i) shear invariance, (ii) independence of disjoint time windows, (iii) uniform integrability, (iv) the local limit theorem at zero displacement. For the Poisson environment all four hold in the L² region ((iv) is Vargas 2006, Theorem 2.9). So (A), without the rate, and (B) of the sheet should hold for Brownian polymers in a Poisson environment, i.e. for a non-Gaussian forcing. (To be checked by the constructors: see lead L3.)

**Also seen.** H. Chen, arXiv:2602.16126v5 (Martin boundary; bounded second moments, bounded harmonic functions), L. Li, arXiv:2611.08355, Joseph–Khoshnevisan–Kim–Mueller, arXiv:2603.18384 (all on the sheet). Khanin–Li, Phil. Trans. R. Soc. A 380 (2022), 20210081: states the conjecture with *almost sure* pullback convergence. Y. Bakhtin, arXiv:2612.31322 (18 Dec 2026): inviscid kicked Burgers, exponential convergence of one-sided minimizers; not d ≥ 3 weak disorder.

**Searches.** arXiv API abs:"one force" AND abs:"one solution" (14), abs:"stochastic heat equation" AND abs:"global solutions" (3), abs:"Martin boundary" AND abs:"stochastic heat" (1), polymer AND "weak disorder" since April 2026 (4); web ×3, 5 hits each (the second found the thesis); Hexagon all:"stochastic heat" (2), all:"Hamilton-Jacobi" AND all:random (0).

---

### N210 – Exponentially many maximal self-avoiding paths

**Verdict: NO CHANGE (STILL OPEN).**

**Translations used.** Ground-state degeneracy / residual entropy of an undirected polymer; number of geodesics and "pattern theorems"; longest open path in a percolation cluster; greedy lattice paths and animals.

**Refereed papers to add to the sheet (closest method).** A. Jacquet, *Geodesics in first-passage percolation cross any pattern*, Electron. J. Probab. 28 (2023), DOI 10.1214/23-EJP1058, arXiv:2204.02021, Theorem 1.4: for every valid pattern there are α, β₁, β₂ > 0 with P(∃ geodesic 0 → x crossing the pattern fewer than α‖x‖₁ times) ≤ β₁e^{−β₂‖x‖₁}; with the 2×2 square pattern at an atom κ this gives 2^{α‖x‖} geodesics except with exponentially small probability, i.e. the exact analogue of the conjecture (including the probability bound) for passage-time minimizers. *Geodesics cross any pattern … with possibly infinite passage times*, Stochastic Process. Appl. 179 (2025), 104496, DOI 10.1016/j.spa.2024.104496, arXiv:2310.04091: the same on supercritical percolation clusters, by "penalized geodesics". The sheet cites only Nakajima 2019 (almost sure version).
**Why this does not settle N210.** A geodesic has no length constraint and every sub-path of a geodesic is a geodesic; a maximal self-avoiding path of fixed length n has neither property, and after a local change of the environment a new maximizer need not visit the changed box. No paper treats the fixed-length maximization.
**Also opened/seen, no counting of maximizers:** Lacoin (PTRF 2014 and arXiv:1212.4641), Fukushima–Junk (PTRF 2022), Kistler–Schertzer, arXiv:2012.04076 (undirected polymers, mean field), J. Verges, arXiv:2410.15771 (greedy paths), Baslingker–Spivak–Virág, arXiv:2611.24341; J. Zhang, arXiv:2612.20385 (13 Dec 2026, oriented flows); Z. Lu, arXiv:2612.12470v2 (14 Dec 2026, claims log(c_n/μ^n) ≤ exp(C√log n) for Z²; not relevant here); two Hexagon deposits with lower bounds for the number of self-avoiding walks.
**Searches.** arXiv API abs:"optimal paths" AND percolation AND number (12, found Jacquet), abs:"greedy lattice animals" (5), abs:"longest path" AND percolation (2), abs:"self-avoiding walk" AND "percolation cluster" (21), "ground states" AND "last passage" (5); web ×3, 5 hits each; Hexagon all:"self-avoiding" (7), all:"last-passage" (0); Zenodo "maximal paths" AND percolation (0), "optimal paths" AND percolation (0). arXiv math.PR and math.CO listings for December 2026 (681 and 1326 titles) scanned.

---

### N218 – Convergence time to the p-harmonic extension

**Verdict: NO CHANGE in the literature** (PARTIALLY SOLVED). But see lead L4: a complete argument for the conjecture (every p ≥ 2, all boundary data, no log n, uniform in |B|), for the sharp bound with n = |I| when 1 < p < 2, and for a joint lower bound, found during this sweep and not yet audited; if it survives, the status becomes SOLVED (own work). Lead L5: consensus without boundary.

**Translations used.** Randomized coordinate descent / nonlinear Gauss–Seidel in random order; ℓ^p-regression; graph p-Laplacian and semi-supervised learning; DeGroot/Friedkin–Johnsen dynamics with stubborn agents; Nash inequalities.

**Papers opened.** Gan–Peres–Zuo, arXiv:2512.05424v2, and Amir–Nazarov–Peres, arXiv:2508.19411 (known). C. Gan, *Consensus time for asynchronous ℓ^p relaxation: graph dependence*, arXiv:2609.03856 (Sept 2026): boxes, trees, expanders; every upper bound for p ≠ 2 carries a factor log(en), and the introduction says that the ANP exponent is sharp "up to logarithmic factors". So the log n is open even without boundary. Li–Sun, *Tight complexity of randomly permuted coordinate descent*, arXiv:2612.09654 (6 Dec 2026): smooth strongly convex only. Zenodo 10.5281/zenodo.25038539 (10 Dec 2026): random initial opinions, p = 2, Nash inequalities. Coordinate-descent theory gives rates in terms of a condition number for strongly convex functions; for p > 2 the p-energy is not strongly convex, and nothing gives a uniform bound in the sup norm.
**Searches.** Web ×3 (coordinate descent/p-Laplacian; stubborn agents; "without logarithmic factor … Nash inequality"), 5 hits each; arXiv listings of math.PR, math.OC, cs.DS, cs.MA, cs.SI (titles scanned); Hexagon all:"p-Laplacian" (1), all:"Gauss-Seidel" (0), all:"consensus" (6), all:"harmonic extension" (2): nothing; Zenodo description "p-harmonic" AND "relaxation" (6, irrelevant).

---

### N235 – Uniform L^∞ bound for the forced constant-coefficient chain

**Verdict: NO CHANGE (STILL OPEN).**

**Translations used.** (i) With e_j = u_j² the chain is the semi-discrete conservation law e_j′ = F_{j−1} − F_j, F_j = 2e_j√e_{j+1}, consistent with e_t + (2e^{3/2})_x = 0, with −Σ√e_j as a decreasing entropy (Σu_j′ = ½Σ(u_j−u_{j+1})²): "entropy-stable, non-monotone 3-point scheme". F is increasing in both arguments, so it is neither a monotone flux nor an E-flux, and the classical L^∞/TVD theory does not apply. (ii) Lattice Burgers equations and dispersive shocks (Goodman–Lax, Turner–Rosales, Levermore–Liu). (iii) Cascade chains of hydrodynamic type (Obukhov; Dolzhansky–Klyatskin–Obukhov–Chusov 1974; Gledzer–Dolzhansky–Obukhov 1981), gyrostat chains. (iv) Dyadic/shell models at ratio λ = 1.
**Papers opened.** P. Sprenger et al., *Hydrodynamics of a discrete conservation law*, Stud. Appl. Math. 153 (2024), DOI 10.1111/sapm.12767, arXiv:2404.16750, and Kouskiya–Pego–Acharya, *Traveling wave profiles for a semi-discrete Burgers equation*, arXiv:2504.12171: the central scheme u_n′ + (u_{n+1}² − u_{n−1}²)/4 = 0, a different, purely dispersive lattice (blow-up for some Riemann data). Kiselev–Zlatoš (IMRN 2005), Prop. 2.4: the nearest-neighbour quadratic energy-preserving chains are the combinations of the KP and Obukhov models; λ > 1 throughout. Dai–Yang, arXiv:2612.22930 (14 Dec 2026): Obukhov model, λ > 1. The survey arXiv:2209.10203: λ > 1. Bhattacharjee, Zenodo 23248357 (Oct 2026): viscous KP model with ratios down to 6/5. The 1974 monograph (Russian) treats finite chains and stationary spectra, no uniform bounds.
**Searches.** Web ×4 (one in Russian), 5 hits each; Hexagon all:"dyadic model" (0), all:"shell model" (0), all:"Burgers" (1, Onsager), all:"energy cascade" (1), all:"infinite system" (0); Zenodo title "dyadic model" (2), "Katz-Pavlović/Obukhov" (9); arXiv listings nlin.CD, math.DS, math.AP for December 2026.
**Remark (negative control for constructors).** The linearization at u ≡ 1 has symbol (cos k − 1) − 3i sin k, so constants are linearly attracting at high frequency; the danger is only at fronts. This fits the numerics on the sheet (overshoot 1.33).

---

### N183 – Large-amplitude Boltzmann shock profiles

**Verdict: NO CHANGE (STILL OPEN).**

**Translations used.** Strong shock structure at Mach M; heteroclinic orbit between Maxwellians; infinitely strong shock (Grad's δ + remainder ansatz); discrete-velocity and BGK models; relaxation profiles; two-boundary-point/half-space problems.
**Found, not answering.** Rigorous existence at arbitrary strength is known only for model equations: Broadwell-type models (Caflisch, CPAM 32 (1979), 521–554, DOI 10.1002/cpa.3160320404) and kinetic models of *scalar* conservation laws (Golse, Comm. PDE 23 (1998), 1857–1874, DOI 10.1080/03605309808821405, for the Perthame–Tadmor model; Cuesta–Schmeiser, Bull. Inst. Math. Acad. Sin. 2 (2007), 391–408, for BGK). Both use monotonicity in the scalar unknown, which the Boltzmann equation does not have. For the Boltzmann equation: Caflisch–Nicolaenko, Liu–Yu, Métivier–Zumbrun, Pogan–Zumbrun, Wynter, Albritton–Bedrossian–Novack, Duan–Li–Zhang, Choe–Kang–Kim: small amplitude. General discrete-velocity models: Bose–Illner–Ukai 1998, Bernhoff–Bobylev 2007: weak shocks. Pomeau–Tran, *On shock waves from the inhomogeneous Boltzmann equation*, Phys. Rev. E 100 (2019), 062120, arXiv:1910.01604: formal analysis, no existence proof. New since 15 Dec 2026: Alexopoulos–Bärlin–Yang–Zumbrun, *Stability of discontinuous shock profiles of general relaxation systems*, arXiv:2612.24679 (15 Dec 2026; stability of given profiles, finite systems); E. Roohi, arXiv:2612.19447 (v2, 20 Dec 2026; numerics for strong shocks, hard spheres); Chen–Gualdani–Ji–Sun–Yang, arXiv:2612.22151 (14 Dec 2026; finite-time singularities for very hard potentials, inhomogeneous equation; no shocks).
**Searches.** arXiv API: abs:"shock profile" AND Boltzmann (14), "shock profiles" AND kinetic since 2024 (6), "shock wave" AND "Boltzmann equation" AND existence (3), BGK AND shock AND existence (2), "structure problem" AND shock (13), "kinetic shock" (11), "strong shock" AND kinetic (85, astrophysics); web ×2, 5 hits each; Hexagon all:Boltzmann AND all:shock (0); Zenodo title/description (0).
**Most recent confirmation of openness.** The open-problem database entry OP-00577 (read 21 Dec 2026; imported from a list of open applied problems, 15 Oct 2026) still poses the problem for every M > 1, with no solution attached.

---

## Promising leads (for the constructors)

**L1 (N165, explicit rate).** Now written out as item (1′) of the N165 block: G(M) ≥ c(log M)^{c₂}. For the constructors: write it with the corrected bump and the multiplicative form of Claim III (repairs (a), (b) there), and add the sentence for R² (the image terms disappear, the supports stay in |x| < 1/4).

**L2 (N214, almost sure versions for data of power growth; open item (1) of the sheet, for small β).** *Claim:* for every σ < 1 there is β₀(σ,d) > 0 such that for β < β₀ and |Ψ(x)| ≤ c(1+|x|)^σ the convergence in part (A) of the sheet is almost sure, both as t → ∞ and for data given at time −T, T → ∞. *Route:* the errors in the "main estimate" of the sheet, X_β = u(z,t)/M^z − A^zZ^{z,t,(b)}_s etc., are polynomials of degree ≤ 2 in partition functions at coupling β with deterministic weights. (1) ‖X_β‖₁ ≤ Ct^{−γ} (sheet) and ‖X_β‖₄ ≤ C for β ≤ β₁, so ‖X_β‖₂ ≤ Ct^{−γ/3} for β ≤ β₁. (2) The k-th chaos of X_β is β^k times a fixed one, so X_β is an Ornstein–Uhlenbeck image of X_{β√(p−1)} and Nelson's hypercontractivity gives ‖X_β‖_p ≤ ‖X_{β√(p−1)}‖₂ ≤ Ct^{−γ/3} if β√(p−1) ≤ β₁. (3) Take p > 3/γ; Kolmogorov's criterion on unit time intervals and Borel–Cantelli. (4) Denominators: negative moments of the partition function (Gaussian lower tail), and Jensen for the average A^0. The counterexample (D) of the sheet uses data that are only o(|x|), so there is no contradiction.

**L3 (N214, other forcings).** (i) *Poisson.* (A) (without rate) and (B) of the sheet hold for Brownian polymers in a Poisson environment in the whole L² region. Input: reduction (C) of the sheet; Vargas 2006, Theorem 2.9 (local limit theorem at zero displacement); shear invariance; independence of disjoint time windows; uniform integrability. (ii) *Lattice, b ≠ 0 (open item (5)).* On Z^d shear invariance fails, but bridges are invariant under exponential tilting: the normalized point-to-point partition function with displacement ≈ vt is that of the tilted walk with drift v. So one needs the factorization theorem of Hurth–Khanin–Navarro Lameda–Nazarov for the centered tilted walk, with constants uniform for v near b; its proof uses only a local limit theorem and the finiteness of the Green function of the difference walk, so it should hold for β < β(b). Then (A) and (B) follow as on the sheet.

**L4 (N218). A complete argument for the conjecture, and for the worst case of Question 6.2 for every 1 < p < ∞: all boundary data, no log n, n = number of interior vertices, uniform in |B|.** I did not find it in the literature; it came up while translating the problem (nonlinear exit-time function + barrier + L^r norm with a large r). It proves the uniform single-scale bound asked for in item (5) of "Our progress" on the sheet. **No change of status before the project's hostile audit and blind reconstruction.** (State at 21:15 PT: a second reader re-derived Steps 3–6, the conclusion, the by-product, the p = 2 form and L5 and found no gap, only two wording repairs, which are made below; the second reading of Steps 1, 2, 2′ and of the joint lower bound is not finished.)

*Theorem (to be audited).* Let β_p = max{3, 2p/(p−1)}. For every 1 < p < ∞ there is C_p such that for every finite connected simple graph with interior I, |I| = n, and boundary B ≠ ∅, every f₀: I∪B → [0,1] and every ε ∈ (0,1/2]:
 **E τ*_p(ε) ≤ C_p n^{β_p} log(1/ε) if p ≥ 2,  E τ*_p(ε) ≤ C_p n^{β_p} ε^{−(2−p)/(p−1)} if 1 < p < 2.**
More precisely, for p ≥ 2: E τ*_p(ε) ≤ C_p n³D^{θ_p} log(1/ε), D = max{1, 2|E_I|/n}, θ_p = max{0, (3−p)/(p−1)} (E_I = edges inside I). This is sharp jointly in n and ε: for p < 2 by the lower bound of Gan–Peres–Zuo, for p ≥ 2 by the joint lower bound below.

*Notation.* φ(x) = |x|^{p−2}x; ϑ = (p−2)/(p−1), so 1−ϑ = 1/(p−1). 𝓜f(u) is the ℓ^p-mean of f over the neighbours of u: Σ_{v~u}φ(𝓜f(u)−f(v)) = 0. 𝓜 is monotone and 𝓜(f+c) = 𝓜f+c. h = p-harmonic extension. ∇F_e = difference of F along e; "e crosses s" means that s lies strictly between the two values. C, c > 0 depend only on p. Standard: [φ(b+z)−φ(b)]/z lies between c(|b|+|z|)^{p−2} and C(|b|+|z|)^{p−2}, for all p > 1.

*Step 1 (counting; p > 2).* Let F: I → R and let 𝓔 ⊂ E_I satisfy Σ_{e∈𝓔, e crosses s}|∇F_e|^{p−1} ≤ Q for every s. Then Σ_{e∈𝓔}|∇F_e|^{p−2} ≤ C nD^{θ_p}Q^ϑ.
Proof. For dyadic γ let N_γ(s) be the number of e ∈ 𝓔 crossing s with γ ≤ |∇F_e| < 2γ; N_γ(s) ≤ Qγ^{−(p−1)}. The endpoints of these edges lie in {u: |F(u)−s| ≤ 2γ}; if V_γ(s) is the size of this set, then N_γ(s)^{1/2} ≤ V_γ(s) because the graph is simple, and ∫V_γ(s)ds = 4γn. Hence #{e ∈ 𝓔: γ ≤ |∇F_e| < 2γ} ≤ γ^{−1}∫N_γ ≤ γ^{−1}∫N_γ^{1/2}V_γ ≤ 4n(Qγ^{−(p−1)})^{1/2}; it is also ≤ |E_I| ≤ nD, and it is 0 if γ^{p−1} > Q. Multiply by (2γ)^{p−2} and sum over γ. For 2 < p < 3 the sum is dominated by γ^{p−1} ≈ Q/D², which gives CnD^{1−2ϑ}Q^ϑ and 1−2ϑ = θ_p. For p > 3 it is dominated by γ^{p−1} ≈ Q, which gives CnQ^ϑ.
p = 3: put q = Q^{1/2}, μ = Σ_{u∈I}δ_{F(u)}, and let a(s) be the least dyadic a with a·μ[s−2a, s+2a] ≥ q. The edges of 𝓔 crossing s with |∇F_e| ≥ a(s)/2 number ≤ 4Q/a(s)²; those with |∇F_e| < a(s)/2 have both ends in [s−a/2, s+a/2], so they number ≤ μ[s−a, s+a]² ≤ (2q/a)² by minimality. So Σ_𝓔|∇F_e| = ∫#{e crosses s}ds ≤ 8Q∫a(s)^{−2}ds. Let g_u = a(F(u)), J_u = [F(u)−2g_u, F(u)+2g_u], and choose disjoint J_{u_i} greedily, smallest g first; then Σ_iq/g_{u_i} ≤ Σ_iμ(J_{u_i}) ≤ n, and every J_u meets some J_{u_i} with g_{u_i} ≤ g_u. For any s there is u with |F(u)−s| ≤ 2a(s), and then g_u ≤ 2a(s); so |s−F(u_i)| ≤ 10a(s) and g_{u_i} ≤ 2a(s) for some i. Hence ∫a^{−2} ≤ Σ_i∫min{4/g_{u_i}², 100/|s−F(u_i)|²}ds ≤ CΣ_i1/g_{u_i} ≤ Cn/q. ∎

*Step 2 (sup-norm stability, p ≥ 2; the main point).* If F = h on B and 0 ≤ s_u := F(u)−𝓜F(u) ≤ λ for all u ∈ I, then **0 ≤ F−h ≤ C₁n²D^{θ_p}λ**, C₁ ≥ 1. (Note n²D^{θ_p} ≤ n^{β_p−1}.)
Proof. F ≥ h by comparison. Put g = F−h, q_u = Σ_{v~u}φ(F(u)−F(v)) ≥ 0.
 (i) Since 0 = Σ_vφ(F(u)−s_u−F(v)): 2^{2−p}d_us_u^{p−1} ≤ q_u ≤ C(s_uw_u+d_us_u^{p−1}), where d_u is the degree and w_u = Σ_{v~u}|∇F_{uv}|^{p−2}. Write w_u = w_u^I+w_u^B, d_u = d_u^I+d_u^B for the parts from neighbours in I and in B.
 (ii) Let a_e = [φ(∇F_e)−φ(∇h_e)]/∇g_e (any large number if ∇g_e = 0). Then Σ_va_{uv}(g(u)−g(v)) = q_u on I and g = 0 on B, so g(x) = Σ_uG(x,u)q_u ≤ Σ_uR_uq_u, where R_u = G(u,u) is the effective resistance between u and B for the conductances a_e. Moreover a_e ≥ ½|∇F_e|^{p−2} and a_e ≥ 2^{2−p}|∇g_e|^{p−2}.
 (iii) *Boundary edges.* R_u ≤ (Σ_{v∈B}a_{uv})^{−1}. So R_uw_u^B ≤ 2; and, as g = 0 on B and s_u ≤ F(u)−𝓜h(u) = g(u), also R_ud_u^Bs_u^{p−2} ≤ 2^{p−2}. Their contribution to Σ_uR_uq_u is ≤ Cnλ, whatever |B| is.
 (iv) *Flow.* Orient edges downhill for F, J_e = |∇F_e|^{p−1}; the outflow of u ∈ I is ι_u = inflow + q_u. Let X be the Markov chain that goes from u to a lower neighbour v with probability J_{uv}/ι_u, stopped on B; ρ_y(u) = probability that it visits y when started at u. Take as sources q_u (u ∈ I) and the edges from B; this gives a finite measure 𝐏 on downhill paths for which the mass crossing e is J_e and the mass visiting y ∈ I is ι_y. In particular Σ_uq_uρ_y(u) ≤ ι_y. The chain gives a unit flow from u to B, so by Thomson's principle
  R_u ≤ 2Σ_{y∈I}ρ_y(u)²Σ_z(J_{yz}/ι_y)²J_{yz}^{−ϑ} ≤ 2Σ_{y∈I}ρ_y(u)²ι_y^{−ϑ}.
 (v) By (i), d_u^Is_u^{p−1} ≤ Cq_u^ϑ(d_u^I)^{1/(p−1)}s_u. With (iii), (iv): max g ≤ Cnλ + CλΣ_yι_y^{−ϑ}(A_y+D_y), A_y = Σ_uρ_y(u)²w_u^I, D_y = Σ_uρ_y(u)²q_u^ϑ(d_u^I)^{1/(p−1)}.
 D_y: by Hölder D_y ≤ (Σ_uρ_y(u)q_u)^ϑ(Σ_ud_u^I)^{1/(p−1)} ≤ ι_y^ϑ(nD)^{1/(p−1)} ≤ ι_y^ϑnD^{θ_p}.
 A_y: for p = 2, A_y ≤ nD. Let p > 2. For e = (x→z) in E_I let ρ_e = max{ρ_y(x), ρ_y(z)}; then A_y ≤ 2Σ_eρ_e²|∇F_e|^{p−2}. *Claim:* Σ_{e crosses s}J_eρ_e² ≤ 5ι_y for every s. A path crosses s at most once. The part with ρ_y(z) is at most the mass of the paths that cross s and visit y later, ≤ ι_y. For the part with ρ_y(x): M_k = 𝐏(X visits y | X₀,…,X_k) is a martingale and M_k ≥ ρ_y(X_k), so the sum is ≤ 𝐄 sup_kM_k² ≤ 4𝐄1{X visits y} = 4ι_y by Doob's inequality. Now apply Step 1 to 𝓔_j = {e: 2^{−j−1} < ρ_e ≤ 2^{−j}} with Q = 5·4^{j+1}ι_y: A_y ≤ CΣ_j4^{−j}nD^{θ_p}(4^jι_y)^ϑ ≤ CnD^{θ_p}ι_y^ϑ, since ϑ < 1.
 So every y ∈ I contributes at most CnD^{θ_p}λ, and max g ≤ C(n+n·nD^{θ_p})λ. ∎
(On a path with constant data F−h ≈ n²λ, and for p < 3 a clique with a pendant path gives n^{1+2/(p−1)}λ; so the exponent is sharp.)

*Step 2′ (the same for 1 < p < 2).* Let 0 ≤ h ≤ 1, F = h on B, 0 ≤ s_u ≤ λ on I and F ≤ h+1. Then **0 ≤ F−h ≤ C₁n^{p+1}λ^{p−1}**, C₁ ≥ 1.
Proof. Let δ = max g > 0, g̃ = (g−δ/2)₊. Now q_u ≤ Cd_uλ^{p−1} and a_e ≥ c(|∇h_e|+|∇g_e|)^{p−2} ≥ c₀ > 0, because all differences are ≤ 2. Summation by parts: Σ_ea_e∇g_e∇g̃_e = Σ_uq_ug̃(u), all terms on the left being ≥ 0. A boundary edge at u contributes ≥ c₀(δ/2)g̃(u) to the left side. So if Cλ^{p−1} ≤ c₀δ/4 (otherwise there is nothing to prove), half of the left side absorbs the part of q_u that comes from neighbours in B, and Σ_ea_e∇g_e∇g̃_e ≤ CδΣ_ud_u^Iλ^{p−1} ≤ Cδn²λ^{p−1}. On the other hand, take v₀ with g(v₀) = δ and a simple path from v₀ to B along which h does not increase (it exists because h is p-harmonic and the graph is connected; it has ≤ n edges). There Σ|∇g̃_e| ≥ δ/2 and Σ|∇h_e| ≤ 1. Since t(A+t)^{p−2} is increasing in t, a_e∇g_e∇g̃_e ≥ c(|∇h_e|+|∇g̃_e|)^{p−2}|∇g̃_e|². If the edges with |∇h_e| ≥ |∇g̃_e| carry at least half of Σ|∇g̃_e|, Cauchy–Schwarz gives ≥ cδ²/Σ|∇h_e|^{2−p} ≥ cδ²n^{−(p−1)}; otherwise Σ|∇g̃_e|^p ≥ cδ^pn^{−(p−1)} ≥ cδ²n^{−(p−1)}. So δ ≤ Cn^{p+1}λ^{p−1}. ∎

*Step 3 (barrier).* Let 0 < δ ≤ 1 and let λ be defined by C₁n²D^{θ_p}λ = δ/4 if p ≥ 2, and by C₁n^{p+1}λ^{p−1} = δ/4 if p < 2. There is F with F = h on B, F = 𝓜F+λ on I and h ≤ F ≤ h+δ/4.
Proof. F₀ = h+δ1_I, F_{k+1} = min{𝓜F_k+λ, h+δ} on I. This sequence decreases and stays ≥ h; the limit satisfies F = min{𝓜F+λ, h+δ}, so 0 ≤ F−𝓜F ≤ λ. By Step 2 or 2′, F ≤ h+δ/4 < h+δ, hence F = 𝓜F+λ. ∎

*Step 4 (one update above the barrier; all p > 1).* Let c: I∪B → [0,δ], c = 0 on B, and y_u = 𝓜(F+c)(u)−𝓜F(u) ∈ [0,δ]. Let r ≥ 16, λ̂ = δ/r, b_v = 𝓜F(u)−F(v), k_v = (|b_v|+λ̂)^{p−2}. If y_u ≥ δ/8 then y_u^r ≤ C₂(Σ_{v~u}k_v)^{−1}Σ_{v~u}k_vc(v)^r.
Proof. Let y = y_u, k = Σk_v, S = {v: c(v) < y−λ̂}. If Σ_Sk_v ≤ k/2, then Σk_vc(v)^r ≥ (k/2)(y−λ̂)^r ≥ (k/2)(1−8/r)^ry^r ≥ (k/2)e^{−16}y^r. Otherwise write Σ_vφ(b_v+y−c(v)) = 0 = Σ_vφ(b_v) as Σ_vâ_v(y−c(v)) = 0, where â_v is comparable to (|b_v|+|y−c(v)|)^{p−2}. As t(|b|+t)^{p−2} increases in t, Σ_{c(v)>y}â_v(c(v)−y) ≥ Σ_Sâ_v(y−c(v)) ≥ cλ̂Σ_Sk_v ≥ cλ̂k/2. For c(v) > y put ζ_v = (c(v)−y)/λ̂; then â_v(c(v)−y) ≤ Ck_vλ̂(1+ζ_v)^p ≤ Cλ̂k_ve^{ζ_v/2}, and c(v)^r ≥ y^r(1+(c(v)−y)/δ)^r ≥ y^re^{ζ_v/2}. So Σk_vc(v)^r ≥ cky^r. ∎

*Step 5 (a measure with small range).* Let K(u,v) = (|F(u)−F(v)|+λ)^{p−2} (symmetric), M_u = Σ_{v~u}K(u,v) (all neighbours, also in B). There is ν: I → (0,∞) with Σ_{u∈I,u~v}ν_uK(u,v)/M_u ≤ 2ν_v for v ∈ I, and Σν_u ≤ n^n min ν.
Proof. Order I so that M₁ ≤ … ≤ M_n; ν₁ = 1, ν_{i+1} = ν_i·min{M_{i+1}/M_i, n}. Then ν/M is non-increasing in i. The u with ν_u/M_u ≤ ν_v/M_v contribute at most (ν_v/M_v)Σ_uK(u,v) ≤ ν_v. For the other u there is a truncated factor between u and v, so ν_v ≥ nν_u; each of them contributes ≤ ν_u ≤ ν_v/n. ∎

*Step 6 (random order).* Let f_t be the dynamics started from h+δ1_I (with the data of h on B). There is κ = κ(p) such that P(max_I(f_t−h) > δ/2) ≤ 1/4 for t ≥ 3nr, r := κδ/λ.
Proof. Let κ ≥ 4; then λ̂ = δ/r = λ/κ and r ≥ 16n². Let c_t = (f_t−F)₊ ∈ [0,δ]; it vanishes on B. Updating u gives f(u) ≤ 𝓜(F+c_t)(u) = F(u)−λ+y_u, so c_{t+1}(u) ≤ (y_u−λ)₊ and c_{t+1}(u)^r ≤ e^{−rλ/δ}y_u^r = e^{−κ}y_u^r. As b_v = F(u)−λ−F(v), the numbers |b_v|+λ̂ and |F(u)−F(v)|+λ differ by factors in [1/(3κ), 2], so in Step 4 one may replace k_v by K(u,v) at the cost of a factor (6κ)^{|p−2|}. For S_t = Σ_uν_uc_t(u)^r, Steps 4 and 5 give
 E[S_{t+1} | f_t] ≤ (1−1/n)S_t + n^{−1}e^{−κ}·2C₂(6κ)^{|p−2|}S_t + n^{−1}(δ/8)^rΣν_u ≤ (1−3/(4n))S_t + n^{−1}(δ/8)^rΣν_u,
 if κ is large. S₀ ≤ δ^rΣν_u, so for t ≥ 3nr: ES_t ≤ 3(δ/8)^rΣν_u, and P(max c_t > δ/4) ≤ 3·2^{−r}n^n ≤ 1/4. If max c_t ≤ δ/4 then f_t ≤ F+δ/4 ≤ h+δ/2. ∎

*Conclusion.* By symmetry the same holds from below. By monotonicity, whenever ‖f−h‖_∞ ≤ δ, after T(δ) = ⌈3nr⌉ further steps ‖f−h‖_∞ ≤ δ/2 with probability ≥ 1/2. Here T(δ) = C_pn³D^{θ_p} for p ≥ 2 and T(δ) = C_pn^{1+(p+1)/(p−1)}δ^{1−1/(p−1)} = C_pn^{2p/(p−1)}δ^{−(2−p)/(p−1)} for p < 2. Start with δ = 1 and restart at δ = 2^{−j}, j < ⌈log₂(1/ε)⌉: E τ*_p(ε) ≤ 2Σ_jT(2^{−j}). ∎
*By-product (any order of updates).* If every interior vertex is updated at least once in each of ⌈δ/λ⌉ consecutive blocks (λ as in Step 3), then ‖f−h‖_∞ ≤ δ becomes ≤ δ/4: with F = min{𝓜F+λ, h+δ} and k = ⌈δ/λ⌉ one gets by induction f ≤ min{h+δ, F+δ−jλ} on I after j blocks. So cyclic relaxation obeys the same bounds, deterministically.
*Graph-dependent form for p = 2 (exact order for every graph).* Let t_B = max_{u∈I}E_u[hitting time of B] for simple random walk. Then **E τ*_2(ε) ≤ C n(t_B+log n) log(1/ε)** with an absolute constant; with the lower bound max{(1−ε)t_Bn/2, nH_n} of Gan–Peres–Zuo (Proposition 5.1, f₀ = 1_I) the worst case over f₀ is of order n(t_B+log n) for every graph and fixed ε. (They have t_Bn·log(N/ε), and note that on a star a logarithm is needed; it is only additive.) Proof: let F = h+λE_·[τ_B], λ = δ/(4t_B), r = δ/λ = 4t_B, c_t = (f_t−F)₊, ν_u = min{d_u, n}, S_t = Σν_uc_t(u)^r. An update gives c(u) ≤ (Pc(u)−λ)₊, so c(u)^r ≤ e^{−1}P(c^r)(u) by Jensen, and Σ_{u∈I,u~v}ν_u/d_u ≤ d_v^I ≤ ν_v. Hence E S_{t+1} ≤ (1−(1−e^{−1})/n)E S_t, S₀ ≤ n²δ^r, and P(max c_t > δ/4) ≤ n²4^re^{−0.63t/n} ≤ 1/4 for t = Cn(t_B+log n). ∎
*Points for the auditor:* Doob's inequality in Step 2(v); boundary edges in Steps 2(iii) and 2′; in Step 6 κ is chosen after C₂, which does not depend on κ. *Numerics (evidence only):* (1) every inequality of Step 2 (Green function, Thomson bound, level claim ≤ 5ι_y, A_y, D_y, boundary edges) was tested on 2,117 random instances with multi-scale data (p = 2.3, 2.7, 3, 3.5, 5; n ≤ 25): no violation, and F−h ≤ n²D^{θ_p}λ with constant 1. (2) A hill-climb over graphs, data and λ gave nothing larger; for p ≥ 3 the path is extremal. The same for Step 2′ (p = 1.3, 1.5, 1.8; ratio ≤ 0.25). (3) The constant C₂ of Step 4 is bounded in r but not small: the second reader found ratios 10.9 (p = 1.1), 2.2 (p = 1.4), 4.5 (p = 4) and 24 (p = 6). (An earlier version of this line gave much smaller values; my search had missed these cases. Example, checked by hand: p = 6, r = 1000, b/λ̂ = (−2, 0, 1000) with multiplicities (1, 0.01, 3.2·10^{−14}) and c/δ = 1−(9, 0, 7)/1000 gives y = 0.9946δ and ratio 19. The proof does not use the size of C₂.) (4) Direct simulation of the single-scale time on a clique with a pendant path and multi-scale boundary data, δ = 1, …, 10^{−6}, n = 12, 24, 48, p = 2.5, 3, 4: always ≤ 0.7n^{β_p}, not growing with n or 1/δ.

*Joint lower bound (the other open item on the sheet).* For every p ≥ 2 and n ≥ n_p there are a graph with n interior vertices and |B| = 1, boundary value 0 and f₀ = 1 on I, with **E τ*_p(ε) ≥ c_p n^{β_p} log(1/ε) for every ε ∈ (0,1)**. So for p ≥ 2 the theorem is sharp jointly in n and ε.
Proof. All states are p-superharmonic (q_u ≥ 0) and decrease in t.
 (a) 2 ≤ p ≤ 3: a clique K with m = ⌊n/2⌋ vertices, v₀ ∈ K, and a path v₀, v₁, …, v_L = b, L = n−m+1. The flux out of K∪{v₁,…,v_j} is φ(f(v_j)−f(v_{j+1})) and is non-decreasing in j, so f(v₀)−f(v₁) ≤ f(v₀)/L and Σ_{u∈K}q_u ≤ (f(v₀)/L)^{p−1}. As q_u ≥ cms_u^{p−1} and 1/(p−1) ≤ 1, each s_u ≤ Cm^{−1/(p−1)}f(v₀)/L and Σ_Ks_u ≤ Cm^{1−2/(p−1)}f(v₀)/L. Let M = max_Kf = f(u*). Its neighbours have values ≤ M and their ℓ^p-mean is M−s_{u*} ≥ (1−η)M with η small, so at least half of them have f ≥ M/2; hence X := Σ_Kf ≥ mM/8. Therefore E[log X_t−log X_{t+1} | f_t] ≤ (2/n)Σ_Ks_u/X_t ≤ Cn^{−2−2/(p−1)} = Cn^{−2p/(p−1)} at every time. At time τ = τ*_p(ε) one has X_τ ≤ mε, and X₀ = m; optional stopping gives log(1/ε) ≤ Cn^{−2p/(p−1)}E τ.
 (b) p ≥ 3: the path b = v₀, v₁, …, v_n. Every ℓ^p-mean is an average, f(v_j) is concave and non-decreasing in j. Let X = Σ_jw_j sin(jθ)f(v_j), θ = π/(2n), w_j = 2 (j < n), w_n = 1. Then E[X_{t+1} | f_t] = (1−(1−cos θ)/n)X_t, one update changes X by a fraction ≤ C/n, so E[log X_t−log X_{t+1} | f_t] ≤ 2θ²/(2n) = π²/(4n³) for n ≥ n₀, and as before E τ*_p(ε) ≥ (4/π²)n³log(1/ε). ∎ (This removes the restriction log(1/2ε) ≤ n²/1510 in item (3) of "Our progress".)

**L5 (N218, companion: consensus without boundary, Theorem 1.2 of the source).** *Claim:* for every 1 < p < ∞ and every connected simple graph on n vertices, E τ_p(ε) ≤ C_pn^{β_p}⌈log₂(1/ε)⌉ for the time to reach oscillation ε from f₀ ∈ [0,1]^V. The source has log(n/ε); Gan (arXiv:2609.03856) also has log(en). (For p = 2 the version without log n is known, Elboim–Peres–Peretz.)
Proof. Let osc f ≤ 1, E(f) = Σ_e|∇f_e|^p, q_u = Σ_{v~u}φ(f(u)−f(v)), Q = Σ(q_u)₊, m = max{1, 2/(p−1)}. The flux Σ_{e crosses s}|∇f_e|^{p−1} = Σ_{f(u)>s}q_u is ≤ Q for every s, so E(f) = ∫(flux)ds ≤ Q. Updating u lowers E by at least c|q_u|(|q_u|/d_u)^{1/(p−1)} if p ≤ 2, and by at least c|q_u|min{|q_u|/w_u, (|q_u|/d_u)^{1/(p−1)}} if p > 2, where Σ_uw_u = 2Σ_e|∇f_e|^{p−2} ≤ Cn^mQ^ϑ by Step 1. The sum of these drops over u is ≥ cn^{−m}Q^{p/(p−1)} ≥ cn^{−m}E(f)^{p/(p−1)}: Σ|q_u| = 2Q, so the vertices at which one of the two terms attains the minimum carry Σ|q_u| ≥ Q; if it is the first term, Cauchy–Schwarz gives Q²/Σw_u ≥ cn^{−m}Q^{2−ϑ} and 2−ϑ = p/(p−1); if it is the second (always for p ≤ 2), Hölder with Σd_u ≤ n² gives n^{−2/(p−1)}Q^{p/(p−1)} ≥ n^{−m}Q^{p/(p−1)}. So y_t = E[E(f_t)] satisfies y_{t+1} ≤ y_t−cn^{−1−m}y_t^{p/(p−1)}, i.e. y_t ≤ (Cn^{1+m}/t)^{p−1}, whatever y₀ is. Since osc(f)^p ≤ n^{p−1}E(f), P(osc f_t > 1/2) ≤ 1/2 for t = C′n^{2+m} = C′n^{β_p}. Rescale and restart. ∎ *Numerics (evidence only):* min over f of n^mΣ_u(drop)/Q^{p/(p−1)} on six families of graphs, n ≤ 64, p = 2.2, 2.5, 3, 4, stays ≥ 2.9 and does not decrease with n.

**L6 (N157, d ≥ 3, general bounded radial m; conditional).** *Claim:* if Theorem 3.1 of Lai's annulus paper (Hexagon 2612.04130) is correct, the full characterization holds for all bounded radial m, d ≥ 3, 1 < p < 2d/(d+1). *Route:* his inequality for product coefficients and the support bound at p = 1 give, by bilinear interpolation, Heo–Nazarov–Seeger's Proposition 6.1 (gain 2^{−ℓε}) for all p < 2d/(d+1); then HNS §7 applies.

**L7 (N219/N160, d = 2).** (i) Write out the Sobolev endpoint for d = 2, q > 4 from Sph(p₁,2) (HNS §10 with HNS II, Proposition 3.1). (ii) *Cone version of constant-loss decoupling:* prove for the cone in R³ the analogue of Du's theorem (arXiv:2612.14426). It would give an independent proof of N160 and N219 for d = 2 in the range p < 6/5, q > 6.

**L8 (N215).** (i) Rates for the Poisson field by Poisson chaos (expected exponent (d−2)/(d+2) as in the Gaussian case). (ii) Factorization at the diffusive scale for Gaussian fields with a finite range of correlation in time and small β, with the Markov chain of Dunlap–Gu–Ryzhik–Zeitouni (ARMA 2021) as input.

**L9 (N210).** A fixed-length version of Jacquet's "penalized geodesics" (SPA 2025): show that a maximal self-avoiding path of length n crosses a linear number of boxes with a prescribed pattern when the top value percolates (the only case not covered by a local modification argument for the max).
