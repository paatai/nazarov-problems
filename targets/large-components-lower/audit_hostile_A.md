Curated by Paata Ivanisvili

# Hostile audit A: lower bounds for the number of large nodal components (N091)

Audited: `constructor_A.md`, md5 8a9228dd7fd2fdcf9482d2437a94de1d (07:56 PT, 22 December 2026), read completely. The version of 07:36 PT (md5 76758946e9a80b1babc001cdb2aa8118) was audited first; the statements and proofs of Sections 3, 4, 6, 7, 8 are the same in both (compared by reading). The file was changed once more at 08:05 PT (md5 ab18c7b91e54271f0566b2934352c804); I compared the two versions line by line: only two sentences differ (a more precise reference in the proof of Proposition 5, and the word "Heuristically" in Section 10, item 5). So all verdicts hold for this version too. Also read: `SKETCH.md`, `MAIN_READY.txt`, the sheets N091 and N093, `targets/nodal-large-components/AUDIT.md`, Theorem B and Corollary 7.4 of `targets/nodal-whole-plane/constructor_A.md`. No `blind_*` file was opened. Started 07:40 PT, **final version 08:11 PT**. Own programs: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict | Novelty (as far as I can tell) |
|---|---|---|
| Theorem 1 (a circuit of probability η, any η > 0, at one scale) | **VALID** | new |
| Theorem 2 (four arcs at one scale) | **VALID** | first part known here (Theorem B of `nodal-whole-plane`); second part new |
| Theorem 3 (a) (long components near almost every point), (c) (length) | **VALID** | new |
| Theorem 3 (b) with the remark on even n, (d) (arcs) | **VALID** | new; the antipodal pairs are elementary |
| Corollary 4 (a), (b) | **VALID** | new |
| Proposition 5 (diameters up to c log n/n) | **VALID** | for fixed R known in substance (F5); routine |
| Proposition 6 (a), (b) (tools) | **VALID** | not found in the literature; elementary |
| Proposed text for the sheet | **VALID WITH FIXES** F1, F8 (one wrong reference, one sentence to update) | |

No gap was found, and no proof needs a change of substance. The result is a partial answer: every unconditional statement is about existence, arcs, length, or diameters up to c log n/n; the number of components of diameter n^(−α) is bounded from below only under a hypothesis that is not known. N091 stays **partial**.

## 2. The points of attack

1. **Counting in Theorem 1 with small η.** The inner scale is s = ηr/(64C₃K). The mean of Q⁺ over B(y, r/4) has variance at most CK·s/r, uniformly in the scale, so it exceeds 5/8 with probability at most η/16. This is the only place where η enters, and it is used correctly: P(circuit, and no negative set of diameter ≥ s in B(y, r/2)) ≤ η/16. The points y_i are deterministic in Step 2, and the discs B(y_i, Kr) are disjoint, so the components are different. In Step 3 the set 𝒢 is random, but its area is bounded below on one event, and a maximal separated subset is chosen for each realization. Both constants (15/16 and 5/8 against 1/2) are right. Lemma 3.4 is applied to annuli A(x; s, Ks) with ns ≥ 1, as required.
2. **Topology on the sphere.** Lemma 3.1: right, also if the circuit touches a boundary circle. Lemma 3.3 (i) needs s ≤ π/2 (used: 2τ < π) and has it; (ii) needs ρ = Kr < π/2 and has it. *Antipodal symmetry:* Lemma 3.5 is exact representation theory, so the dependence between f_n near y and near −y is included; antipodal discs are disjoint and carry different components. For even n the pairs Γ ≠ −Γ are proved correctly (Brouwer; the sign near Γ).
3. **Four arcs.** b_i and a_(i+1) lie in A_i′; every piece Γ_i lies in D_i = B̄(z_i, Kr), which is geodesically convex and does not contain x; in the homotopy a_i moves inside D_(i−1) ∩ D_i. So the winding number is 1. The union bound uses m events of each kind and p_n(r, Kr) ≤ p. "At least two components of {f_n > 0} ∩ A cross" and "at least four nodal arcs cross" are the same event up to null sets.
4. **Exponent in Theorem 3.** The discs of radius Cr about points of long components have area at least 4π − 1. So there are cr^(−2) disjoint discs with an arc of span r, and the length is at least cr^(−1). The components used have diameter at least 2r, which is needed for the arc from x_i to the first point at distance r, and which is stated. The probability 1 − C(r + e^(−nr/C)) is that of Lemma 4.2 (ii) with fixed ε. Different discs may give the same component; the text says so.
5. **Proposition 5.** Uniform in n: at the zeros of J₁ in [R, R+8] the function P_n has alternating signs and size at least c·t^(−1/2) for all R ≤ cn (Hilb's formula; checked numerically for n = 50, …, 3000). The shift h costs λ²/2 ≤ CR, the small-ball factor is 2^(−k), k ≤ CR, by the Gaussian correlation inequality, and cosh ≥ 1. Hence e^(−CR) with an absolute C.
6. **Lemma 3.5** (all of Section 3.4 checked by hand: the reduction to one variable of each kernel, (3.1), (3.2), the constants in (a), (b), the case m = 0, n = 1). Independent numerical check of the operator norm in (ii): ‖T_μ‖·nℓ/M ≤ 1.98 for n = 60, 150, 300, ℓ = 1/20, 1/40, 1/80, M = 1, …, 16.
7. **Lemma 3.4.** The three exceptional events and the isotopy are right (F2: one hypothesis is missing in the statement, it holds in all applications).
8. **Proposition 6.** (a): second quantization of a projection, P^(⊗k) ≤ P ⊗ I. (b): the invariance of 𝒢 gives the same invariance of its kernels, so P^z_(M′) can be replaced by its mean T over the rotations about o; t_m is estimated with fact (a) about κz and with y² ≤ CE_*/ν² on [d−ς, d+ς]. Right. Numerically max t_m·nd/M′ ≤ 1.51. Without the average the norm of P^z_(M′)P^o_M is 0.97 for n = 300, d = 0.4, M = M′ = 16, so the invariance cannot be dropped, as Remark 1 says. The bound is sharp for every M′: take 𝒢 = f_n(o), ℋ = 𝔼[𝒢 | P^z_(M′)f_n].
9. **Hypotheses.** The text does not claim anything about f_n that depends on an unproved hypothesis: Theorems 1, 2, Corollary 4 are stated as implications, and the ledger, the abstract and the sheet text say that the hypotheses are not known. One summary sentence is loose (F3), one heuristic sentence was stated as a consequence (F7, corrected in the meantime).

## 3. Numerical evidence (no part of a proof)

- `averaged_projection_norm.py`: the norm in Lemma 3.5 (ii), exact up to rounding (Wigner matrices). `two_discs.py`: the numbers t_m of Proposition 6 (b). `barrier_facts.py`: the facts on J₁, J₀, P_n in Proposition 5.
- `circuits_sphere.py`: random spherical harmonics (n = 300, 600) and the plane wave, 500 to 3000 samples for each entry, in the annulus R ≤ |x| ≤ KR (R in units 1/n). Probability of a circuit of {f > 0}:

| K | R = 5 | R = 10 | R = 20 |
|---|---|---|---|
| 2 | 0.0043(8) | 0.0007(3) | |
| 4 | 0.018(2) | 0.012(2) | 0.008(2) |
| 8 | 0.057(4) (n = 600: 0.063(6)) | 0.047(6) | |
| 16 | 0.111(10) | | |

So circuits of ratio 8 have probability about 0.05 at both scales that were tested; for K = 4 the probability still decreases slowly with R. If it stays bounded below at large scales, Theorem 1 gives the order r^(−2) already for K = 8, while item (3) of the sheet gives nothing (it needs a probability above 1/2). At least four arcs cross with probability 0.60–0.72 (K = 4), 0.28–0.37 (K = 8), 0.17 (K = 16). So the hypothesis of Theorem 2 can hold only for very large K.

## 4. Fixes

- **F1 (sheet text, proof of (4)).** "item (4) of the sheet N093" is wrong: item (4) there is the result on additive fields. The four-arc criterion is not on that sheet (checked at 08:06 PT); it is Theorem B of `targets/nodal-whole-plane/constructor_A.md`, which plans it as item (9). The short proof in Section 7 below should be used instead of the reference.
- **F2 (Lemma 3.4).** Add the hypothesis ρ₂ ≤ π/2. As it stands, A may be an annulus about −x whose outer circle is very small (ρ₁ > π/2, ρ₂ close to π); then the geodesic curvature of that circle is not bounded and Step 2 fails for it. In all applications ρ₂ ≤ 1/2.
- **F3 (summary, first sentence).** "of diameter about r" holds only if η is bounded below. Write "of diameter between ηr/(CK) and 2Kr".
- **F4 (Corollary 4 (a), last statement).** Say K ≥ 2 (for 1 < K < 2 replace K by 2 in the conclusion).
- **F5 (credit, Proposition 5).** For fixed R the statement is contained in substance in D. Beliaev, I. Wigman, *Volume distribution of nodal domains of random band-limited functions*, Probab. Theory Related Fields 172 (2018), 453–492, Theorem 1.1: the limit law of the areas of the nodal domains of f_n, in units n^(−2), has a strictly increasing distribution function beyond its smallest value; so nodal domains with area ≥ T/n² have positive density for every T. New is only the explicit dependence on R, up to R ≍ log n. The method is that of Nazarov and Sodin (Amer. J. Math. 131 (2009), 1337–1357, Claim 3.2). "We know no reference" should be replaced by this.
- **F6 (Section 10, item 1).** "far below 1/m" is true only for very large ratios: with the constant found in the simulations of `nodal-whole-plane` (four arcs with probability about 4.7 λ^(−5/4)) the bound 1/m is reached for λ of the order 10⁷. Write "below 1/m for large λ".
- **F7 (Section 10, items 4 and 5).** Item 4: for even n the field has at least two long components (Theorem 3 (b)), so for even n the model must be taken on the projective plane (a spanning tree and its complement); then there are two interface components, not one. Item 5: "the level at which circuits appear is shifted … by much more than its typical fluctuation" does not follow from p_n being small. (Done at 08:05 PT: it is marked as heuristic now.)
- **F8 (sheet, "What remains open").** The last sentence there ("By (3) the lower bound … would follow if π₊ ≤ 1/4 …") has to be replaced, since (4) needs much less. Text in Section 7.

*Optional.* In the proof of Theorem 1 the inner annuli A(x; s, Ks) can be replaced by A(x; s, 2s). Then L = 32C₃/η is enough, and the factor K disappears from the condition on nr and from the lower end of the diameters: if nr ≥ (C/η) log(2/η), then 𝔼 N_n[ηr/C, 2Kr] ≥ (η/2K²) r^(−2). In Corollary 4 (b) this gives p_n(r, Kr) ≤ C max(BK²r², n^(−α)/r).

## 5. Novelty

Searched on 22 December 2026, 07:49–08:06 PT: arXiv (nodal components with spherical harmonics; plane wave with percolation; nodal lines with percolation; Russo–Seymour–Welsh with Gaussian fields; percolation without positive association; random waves and random spherical harmonics, newest first), and the papers that cite Muirhead–Rivera–Vanneuville. In the papers named below I searched for statements on large components and on crossings at level 0 (key words in the full texts, introductions read; of Köhler-Schindler–Tassion only the abstract). I did not read them completely.
- *Nazarov–Sodin* (2009; 2010, Section 6.5; 2020, arXiv:2006.07730): the question; the bound for the number of large components from the length; the barrier. Nothing on lower bounds for large components. *Beliaev–Muirhead–Rivera* (arXiv:1811.08169): covariance formula and mixing for topological events; for f_n and the plane wave it gives no decorrelation at large scales. *Köhler-Schindler–Tassion* (arXiv:2011.04618): crossing estimates for every invariant planar model with positive association; f_n does not have it. *Muirhead–Rivera–Vanneuville* (2023), *Muirhead–Wigman* (2025; arXiv:2604.22567): levels ≠ 0, or areas.
- For models with positive association and crossing estimates the order r^(−2) is standard. The point of Theorem 1 is that a small probability of circuits is enough and that no correlation inequality is used. I found nothing of this kind: **new as far as I can tell**, also Theorem 3 (a), (c), (d) and Corollary 4.
- Theorem 3 (b) for odd n is trivial: one nodal component is invariant under x ↦ −x (Eremenko–Jakobson–Nadirashvili 2007), so its diameter is π. For even n it is new.

## 6. Additions by the auditor (with proofs; read by nobody else so far)

### 6.1 Circuits of polynomially small probability, with any exponent, give growth for α close to 1

In Theorem 1 the smallest diameter that is counted is ηr/(CK). This is why Corollary 4 (b) contains the term n^(−α)/r, and why Section 10, item 5 of the target needs p_n(r, Kr) ≥ (nr)^(−x) with x < 1. Gaussian isoperimetry, used as in the concentration theorem of Nazarov and Sodin, removes this restriction. Let Q_x^±, Y_y^± be defined with annuli A(x; s, 2s).

**Lemma A.** *There is an absolute constant C₄ ≥ 1 such that for s ≥ C₄/n and C₄s ≤ ℓ ≤ 1/20*

  ℙ(Y_y^± ≥ 5/8) ≤ exp(−nℓ / (C₄(ns)⁶)).

*Proof.* Let S = ns, R = nℓ. For δ ≥ 0 let Q_x^δ be the indicator of the event that {f_n < −δ} neither crosses A(x; s, 2s) nor has a circuit in it; so Q_x^0 = Q_x^+.
(1) *The mean.* If neither f_n on A(x; s, 2s) nor its restrictions to the two boundary circles have a critical value in [−δ, 0], then {f_n < 0} ∩ A and {f_n < −δ} ∩ A are homeomorphic in A (flow of a field tangent to ∂A), so Q_x^δ = Q_x^0. By the Kac–Rice formula the exceptional event has probability at most CS²δ. So 𝔼Q_x^δ ≤ 1/2 + CS²δ ≤ 1/2 + 1/64 for δ = c₅S^(−2).
(2) *The average.* Lemma 3.4 holds for the level −δ in place of 0, with the same proof. So by Lemma 3.5 (ii), as in Lemma 4.2 (i), the mean Ȳ^δ of Q_x^δ over x ∈ B(y, ℓ) satisfies ℙ(Ȳ^δ ≥ 9/16) ≤ 1/4 if C₄ is large.
(3) *Stability.* Let v, h ∈ ℋ_n. If |h| ≤ δ on A(x; s, 2s), then {v + h < −δ} ⊂ {v < 0} there. So Q_x^0(v) = 1 implies Q_x^δ(v + h) = 1.
(4) *Few bad positions.* Let ‖h‖ ≤ ρ. Cover B(y, ℓ + 2s) by discs D_j of radius 1/n such that the discs 2D_j have bounded overlap. If sup_(D_j)|h| > δ, then δ² ≤ Cn² ∫_(2D_j) h². By fact (b) in Section 3.4, ∫_(B(y, 2ℓ)) h² ≤ Cℓ ∫_(𝕊²) h² ≤ C(ℓ/n)ρ². So there are at most CRρ²/δ² such j. Each of them meets A(x; s, 2s) only for x in a set of area at most Cs². So the positions x ∈ B(y, ℓ) with sup_(A(x; s, 2s))|h| > δ fill at most the fraction C(S²/R²)·Rρ²/δ² = C′S⁶ρ²/R of the disc. This is at most 1/16 if ρ² = c₆R/S⁶.
(5) *Isoperimetry.* Let 𝒜 = {v : Y_y^+(v) ≥ 5/8}. By (3) and (4) the ρ-neighbourhood of 𝒜 in ℋ_n lies in {Ȳ^δ ≥ 9/16}, which has probability at most 1/4. By the Gaussian isoperimetric inequality Φ(Φ^(−1)(ℙ(𝒜)) + ρ) ≤ 1/4. So ℙ(𝒜) ≤ Φ(−ρ) ≤ e^(−ρ²/2). □

**Theorem A.** *There is an absolute constant C such that for K ≥ 2, r ≤ 1/(CK), 0 < η ≤ p_n(r, Kr) and nr ≥ C log(2/η)*

  𝔼 N_n[s, 2Kr] ≥ (η/2K²) r^(−2), with s = (1/n)·(nr / (C log(2/η)))^(1/6).

*Proof.* As for Theorem 1, Steps 1 and 2, with ℓ = r/4 and the inner annuli A(x; s′, 2s′), ns′ = C₄(nr/(C log(2/η)))^(1/6) ≥ C₄. By Lemma A ℙ(Y_y^+ ≥ 5/8) ≤ (η/2)⁵ ≤ η/16 if C is large. □

**Corollary A.** (i) *Let 5/6 < α < 1, B ≥ 1, n ≥ 2. If 𝔼 N_n[n^(−α), ∞) ≤ B, then p_n(r, Kr) ≤ 2BK²r² for all K ≥ 2 and r ≤ 1/(CK) with nr ≥ C n^(6(1−α)) log n.*
(ii) *Let K ≥ 2, c > 0, x > 0 and x/(2+x) < β < 1, and suppose that p_n(n^(−β), Kn^(−β)) ≥ c n^(−x(1−β)) for all large n. Then for 1 − α < (1−β)/6 and large n*

  𝔼 N_n[n^(−α), ∞) ≥ (c/2K²) n^(2β − x(1−β)) → ∞.

*Proof.* (i) Let η = p_n(r, Kr) and suppose η > 2BK²r². Then η ≥ 2n^(−2), log(2/η) ≤ 2 log n, and s ≥ n^(−α) in Theorem A (with a larger C in the condition on nr). So B ≥ η/(2K²r²) > B. (ii) Here log(2/η) = O(log n) and ns ≥ c(n^(1−β)/log n)^(1/6) ≥ n^(1−α) for large n. The exponent is positive because β > x/(2+x). □

So **an unconditional lower bound that tends to infinity, for α close to 1, would follow from a lower bound R^(−x) for the probability of a circuit at the distance of R wavelengths, with one fixed exponent x, however large.** Known without a hypothesis is only e^(−CR) (barrier). In the target this was stated for x < 1. Up to logarithms the range of diameters in Theorem A is better than that in Theorem 1 as soon as η ≤ (nr)^(−5/6); for larger η Theorem 1 is better.

### 6.2 At levels that tend to zero the conjectured order is attained

**Proposition B.** *Let F be the random plane wave. There are c > 0, C < ∞, radii R_j → ∞ and levels ℓ_j → 0 such that the components of {F = ℓ_j} with diameter in [cR_j, CR_j] have density at least cR_j^(−2). So for every j the mean number of components of {f_n = ℓ_j} with diameter in [cR_j/n, CR_j/n] is at least c′(n/R_j)² for large n.*

*Proof.* Let p_R(u) be the probability that {F > −u} has a circuit in A(0; R, 2R). It is continuous (|p_R(u) − p_R(u′)| ≤ CR²|u − u′|) and nondecreasing, with limits 0 and 1. Let u_R be the smallest u with p_R(u) = 1/2. For every u > 0, p_R(u) → 1 as R → ∞, because {F < −u} does not cross A(0; R, 2R) with probability tending to 1 (Muirhead–Rivera–Vanneuville 2023, Corollary 1.10). So limsup u_R ≤ 0. If u_R ≤ 0 for arbitrarily large R, then p_R(0) ≥ 1/2, and the plane version of Theorem 1 gives the claim with ℓ_j = 0. Otherwise u_R > 0 for R ≥ R₀ and u_R → 0. Let L be a large absolute constant. For infinitely many i the radii s = (4L)^i R₀ and R = 4Ls satisfy u_R ≤ u_s. Let u = u_R. If {F < −u} neither crosses A(x; s, 2s) nor has a circuit in it, then {F > −u} has a circuit in it; this has probability p_s(u) ≤ p_s(u_s) = 1/2. Now the proof of Theorem 1 (Steps 1 and 2) works at the level −u, with η = 1/2, ratio 2 and inner scale s. □

This is not a statement on the nodal set. It shows that what is missing is not the mechanism but the position of the critical level at finite scales: the level −u_R at which circuits have probability 1/2 tends to 0, and one would need p_R(0) not to be too small.

## 7. What deserves a place on the sheet N091, and the wording that I accept

| Statement | On the sheet? |
|---|---|
| Theorem 1 with Corollary 4 (a), and the four-arc criterion (Theorem 2) | **yes**, as (4): the main point |
| Corollary 4 (b) | **yes**, as (5), one sentence |
| Theorem 3 (a), (c), (d), the remark on even n; Proposition 5 | **yes**, as (6): the only statements without a hypothesis. Proposition 5 in one sentence with the credit of F5 |
| Proposition 6 | no; a tool that is not used. Keep it in the target |
| Section 10 (test model, saddle points) | no; heuristic |
| Corollary A (ii) (Section 6.1) | one sentence at the end of (5), but only after a second reading by somebody else |
| Proposition B (Section 6.2) | not needed |

*Status line and "What remains open".* Replace "every nontrivial lower bound" by "an unconditional lower bound for the number of nodal components of diameter about n^(−α), α < 1, that tends to infinity". Replace the last sentence of "What remains open" (F8). The status stays **partial**.

```latex
\item[(4)] \emph{Closed curves with a small probability are enough.} Let $p_n(r,Kr)$ be the probability that $\{f_n>0\}$ contains a closed curve in the annulus $\{y:r\le d(x,y)\le Kr\}$ that surrounds $x$. There is an absolute constant $C$ such that for $K\ge2$, $r\le\frac1{CK}$, $0<\eta\le p_n(r,Kr)$ and $nr\ge C\frac K\eta\log\frac2\eta$ the mean number of nodal components with diameter in $[\frac{\eta r}{CK},2Kr]$ is at least $\frac\eta{2K^2}r^{-2}$; (3) gives something only if $p_n(r,Kr)>\frac12$. So if for every $\varepsilon>0$ and all large $n$ we have $p_n(n^{-\alpha},n^{-\alpha+\varepsilon})\ge n^{-\varepsilon}$, then the mean number of nodal components of diameter $n^{-\alpha+o(1)}$ is at least $n^{2\alpha-o(1)}$, the conjectured order. For this it is enough that for some $K\in(3,n^\varepsilon]$ at least four nodal arcs cross the annulus $\{2n^{-\alpha}\le d(x,y)\le(K-1)n^{-\alpha}\}$ with probability at most $(1-n^{-\varepsilon})/\lceil2\pi(K+1)\rceil$. None of these conditions is known.
\item[(5)] \emph{If the mean number of nodal components of diameter at least $n^{-\alpha}$ does not tend to infinity,} then along a sequence of degrees such closed curves have polynomially small probability at all scales between $n^{-\alpha}$ and $1$: $p_n(r,Kr)=O(n^{-\varepsilon})$ for $n^{-\alpha+\varepsilon}\le r\le n^{-\varepsilon}$ and fixed $K$. So there both $\{f_n>0\}$ and $\{f_n<0\}$ cross almost all annuli.
\item[(6)] \emph{Without any hypothesis.} For $r\le\frac1C$, $nr\ge C$ and $1\le\lambda\le\frac1{Cr}$ a disc of radius $\lambda r$ meets a nodal component of diameter at least $r$ with probability at least $1-C(\frac1\lambda+e^{-nr/C})$. (For even $n$ the components come in antipodal pairs, so with probability at least $1-C(r+e^{-nr/C})$ there are at least two of them.) With probability $1-O(n^{-\alpha})$ the nodal components of diameter at least $n^{-\alpha}$, $0<\alpha<1$, contain at least $c\,n^{2\alpha}$ disjoint arcs of span $n^{-\alpha}$; so their total length is at least $c\,n^\alpha$. We do not know to how many components these arcs belong. The mean number of nodal components of diameter at least $\frac Rn$ is at least $c(\frac nR)^2e^{-CR}$ for $1\le R\le cn$; so for diameters at least $c_\varepsilon\frac{\log n}n$ it is at least $n^{2-\varepsilon}$.
```

*Proofs for the sheet.* The text of the target for (4), (5), (6) is right, with one change: replace the sentence "The statement on four arms follows from it and from item (4) of the sheet N093, whose proof works on the sphere" by

```latex
\emph{Four arcs.} Let $m=\lceil2\pi(K+1)\rceil$, let $a$ be the probability that at least four nodal arcs cross $\{2r\le d(x,\cdot)\le(K-1)r\}$, and let $p=p_n(r,(2K+1)r)$. Take $m$ equidistant points $z_i$ on the circle $d(x,\cdot)=(K+1)r$; neighbours have distance at most $r$. Suppose that $\{f_n>0\}$ crosses $\{r\le d(z_i,\cdot)\le Kr\}$ for every $i$, and that no annulus $\{2r\le d(z_i,\cdot)\le(K-1)r\}$ is crossed by four nodal arcs. Then the crossings for $z_i$ and $z_{i+1}$ are connected within $\{f_n>0\}$ in the disc of radius $Kr$ about $z_i$, and together they contain a closed curve that surrounds $x$ in $\{r\le d(x,\cdot)\le(2K+1)r\}$. By duality each crossing fails with probability $p_n(r,Kr)\le p$. So $1-p\le m(p+a)$, that is, $p\ge\frac{1-ma}{1+m}$, and the first statement of (4) can be applied.
```

```latex
\smallskip\noindent\emph{Credit for (4)--(6).} New as far as we can tell, with these exceptions. Joining crossings by the uniqueness of the crossing component is standard in static renormalization. The last statement of (6) is proved with the barrier method of Nazarov and Sodin \cite{NS09}; for fixed $R$ it is contained in substance in a theorem of Beliaev and Wigman \cite[Theorem~1.1]{BW18} on the areas of nodal domains. For odd $n$ one nodal component is invariant under $x\mapsto-x$ and has diameter $\pi$ (Eremenko, Jakobson and Nadirashvili \cite{EJN07}).
```

```latex
By (4) the lower bound $n^{2\alpha-o(1)}$ for the number of components of diameter $n^{-\alpha+o(1)}$ would follow if closed curves of $\{f_n>0\}$ around a disc of radius $n^{-\alpha}$, in annuli of ratio $n^\varepsilon$, had probability at least $n^{-\varepsilon}$ for every $\varepsilon>0$ and all large $n$; this is not known.
```

*Bibliography:* NS09: F. Nazarov, M. Sodin, Amer. J. Math. 131 (2009), no. 5, 1337–1357, DOI 10.1353/ajm.0.0070. BW18: D. Beliaev, I. Wigman, Probab. Theory Related Fields 172 (2018), no. 1–2, 453–492, DOI 10.1007/s00440-017-0813-x, arXiv:1606.05766. EJN07: A. Eremenko, D. Jakobson, N. Nadirashvili, Ann. Inst. Fourier 57 (2007), no. 7, 2345–2360, DOI 10.5802/aif.2335.

## 8. Limits of this audit

The cited theorems of Szegő (Hilb's formula), Royen (Gaussian correlation inequality) and Borell, Sudakov–Tsirelson (isoperimetry) were used from general knowledge and from quotations in other papers; the books and articles themselves were not opened. The remark on the random plane wave at the end of Section 8 of the target was checked for the reduction (Theorem 1 ⇒ bound for circuits), not for every constant. Section 6 above is my own work and needs a second reader before any of it is recorded.
