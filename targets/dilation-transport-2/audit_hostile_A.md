Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md`: the Knothe map and the Brenier map in dimension at least two (N105)

Audited file: `targets/dilation-transport-2/constructor_A.md`, md5 `329c37156c1a0f1fa22194b15d56dd92` (as in `MAIN_READY.txt`), read completely, twice. Rules: second-run rules for hostile audits. No `blind_*` file of this target was opened. Started 21 December 2026, about 23:50 PT; finished 22 December 2026 (time at the end). Role: hostile auditor.

Labels such as "(3.2)" or "§5.3" refer to the audited file; "the paper" is `paper/dilation-transport/main.tex` (version 2).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| C1: Lemma A and Lemma B (§3) | **VALID** |
| C2: Theorem 1 (Knothe map, cube, all n ≥ 2, all δ) (§§4, 6) | **VALID** (one sentence of §6 to be made precise, F1) |
| C3: Theorem 2 (Brenier map, disc or disc times cube) (§§5, 6) | **VALID** (one omitted reason in §5.3 to be written, F2) |
| C4: Corollary 3 and the negative answer to two open problems of the paper | **VALID** (the range κ ≤ 1/n has to be named where the paper's problems are answered, F3) |
| C5: §7, the plan optimal for the cost \|x−y\| | **CORRECT AS RECALLED**, under the hypotheses of the paper's Remark `rem:needlesK`; it is a localization argument and must be described as such (F5) |
| C6: numerical checks | reproduced; independent checks with my own code agree (§6 below) |
| Proposed sheet text (§12) | **VALID WITH FIXES** (F5; my wording is in §8 below) |
| Novelty | Theorems 1, 2, Corollary 3: **NEW AS FAR AS WE CAN TELL**; §7: known in substance |
| Problem N105 | **stays partial**: the source's question for n ≥ 2 is not settled (see §2.4) |

No fatal and no serious error was found. The proof is complete and elementary; every constant was recomputed.

## 2. Attack point 1: exact match with the two open questions, and with the source

### 2.1 Problem `prob:highdim` ("transference plans in higher dimensions", main.tex, lines 879–881)

Its text: n ≥ 2, μ a κ-concave probability measure with supporting convex set K, C ⊂ K compact with μ(C) > 0, A ⊃ C Borel, T the Knothe map or the Brenier map from μ_C to μ. "Does (I_T) along the segments of T, for μ_C-almost every x ∈ C, imply μ(A) ≥ φ_{κ,δ}(μ(C))?" Here (I_T) is mes(A ∩ [x,y]) ≥ (1−δ)|x−y| for all y ≠ x on [x,T(x)].

This is literally condition (I) for B = K∖A, because all points of [x,T(x)] except possibly T(x) lie in K. The examples satisfy more than the problem asks: C is compact, T is continuous on C, and (I) holds for every x ∈ C and every y. The uniform measure on a convex body in R^n is κ-concave exactly for κ ≤ 1/n. So:

**The answer is NO, for the Knothe map and for the Brenier map, for every n ≥ 2, every δ ∈ (0,1) and every κ ∈ (−∞, 1/n].** No κ-concave measure with a density on R^n exists for κ > 1/n; for κ ∈ (1/n, 1] Corollary 3 is a true statement about the function φ only, not about κ-concave measures (F3).

### 2.2 Problem `prob:K2` ("Knothe plans in the plane", lines 883–885)

It asks to prove Proposition `prop:K2` without the monotonicity hypothesis (b), assuming (I_T) along all Knothe rays. I compared the example of §4 with every other hypothesis of that proposition: I = (0,1), b = 0, t = 1, p = 1, κ ≤ 1/2, h = ηg is smooth with 0 < h < 1, C = {x_2 ≥ h(x_1)} is relatively closed, and (a) holds: Φ is smooth and injective on (0,1)×(0,1), its image is U up to a null set, and on every vertical line λ is a decreasing function of x_2 (this is H′ < 0 in §4.2). So **the statement asked for in this problem is false, for every δ ∈ (0,1) and every κ ≤ 1/2**: hypothesis (b) cannot be dropped, even if the condition is imposed at all points of C.

### 2.3 Problem `prob:other-kappa` (lines 887–889): a consequence that the constructor did not note

It asks whether the conclusion of the paper's Theorem `thm:P7` (the δ-property on whole segments [x,T(x)] is not enough) holds "for every κ ∈ (−∞,1], for instance for the extremal measure ν_κ, and for the Knothe map of the uniform measure on a convex body in R^n". Condition (I) contains the condition on whole segments (take y = T(x)). So **the second half is answered positively**: for K = (0,1)^n, n ≥ 2, and every κ ≤ 1/n; and the same for the Brenier map on a disc or a disc times a cube. In particular, for every κ ≤ 1/2 there is a κ-concave measure with this property, in dimension two. The first half (measures on the line, κ ≠ 0) is not touched: in dimension one (I) is sufficient, so these examples have no one-dimensional analogue.

### 2.4 The question of the source

Bobkov–Nazarov, §1, p. 56: "It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one." This is an existence question about proofs.

*Settled now (n ≥ 2).* In the scheme of Bourgain and Bobkov one takes C ⊂ A_δ, a map T from μ_C to μ, and uses A only through its density along the segments of T. For the two maps used in the literature on this scheme (Knothe, Brenier) the strongest information of this kind, density ≥ 1−δ on all initial pieces of all segments, does not imply μ(A) ≥ φ(μ(C)). So no argument that uses A only through this information, for one such map, can give (1.5) in its sharp form, whatever estimates of the Jacobian and whatever choice of times are used. For n = 1 the second pass had shown that the same information is enough.

*Not settled, and to be listed as open.*
1. Proofs through the Knothe or the Brenier map that use the δ-property of the points of C on other segments too. In the examples C is not contained in A_δ, and by (1.5) it cannot be; so the examples say nothing about the full information C ⊂ A_δ.
2. Other plans from μ_C to μ, in particular plans adapted to C or A. The Knothe map depends on the coordinates. The theorem treats the coordinates in which K is the cube, in the given order (by symmetry any order, with another C); a choice of the basis that depends on C is not excluded.
3. Plans of another kind, for example maps between μ and a model measure, as in item (i) of the sheet.
4. For which bodies K, or measures μ, the implication fails. The examples are the cube (Knothe) and the disc, or the disc times a cube (Brenier). Nothing is claimed for other K.

*The plan for the cost |x−y|.* In a literal sense the plan of §7 is a "suitable transference plan" in every dimension. The second pass and the paper decided not to count it, because the plan is used only to produce the needle decomposition; I see no reason to change that. The audited file repeats this reservation in §7, but not in §0 and §9 ("is suitable in every dimension", "The plan for the cost |x−y| does"); see F5.

**Conclusion: the status of N105 stays "partial".** The open part for n ≥ 2 becomes narrower and is formulated in §8.

## 3. Attack points 2 to 5

**Point 2: the representative of the map, compactness, every x and every y.**
- *Compactness.* Knothe: C^{(j)} = C_j × Q_j is closed in [1/j, 1−1/j]^n. Brenier: S(closed disc) is compact and lies in |x| ≤ 1/(1+η) + 2αη < 1; for n ≥ 3 one multiplies by Q_j. Also μ(C_N) < 1 because U is open and not empty.
- *Uniqueness.* The Knothe map is unique almost everywhere (monotone maps between atomless conditional distributions), and so is the Brenier map (theorem of Brenier and McCann). Both sets C_N are the closures of their interiors: {x_2 > h(x_1)} ∩ (1/j,1−1/j)^2 times the interior of Q_j is dense in C^{(j)}, and S(open disc) times the interior of Q_j is dense in S(closed disc) × Q_j. So two continuous maps on C_N that agree almost everywhere are equal, and "the" continuous representative is unique. One sentence on this should be added (F6).
- *Every x, every y.* Lemma B is proved for each x separately, with constants that do not depend on x, and for each t′ ∈ [0,1]. No exceptional set is used. The only place where a single parameter has to be removed is t = 1, where the segment may end on ∂K; one point has length 0.
- *Continuity of T̃ is not needed* in Lemma B, only the uniform distance from T; for the compact cores T^{(j)} is given by an explicit continuous formula.

**Point 3: the bound (δ + c·min(δ,1−δ))(1−μ(C_N)).** Recomputed from the start.
- Knothe: ∫_U β ≥ (δ + 5·10^{−4}ε)η by (3.3) and §4.4; |B| ≥ (δ + 4·10^{−4}ε)η with η_1 = 10^{−4}εη; and 1−μ(C^{(j)}) → η as j → ∞ for fixed N, δ, n. So for large j the bound is (δ + 3·10^{−4}ε)(1−μ(C^{(j)})), ε = ½min(δ,1−δ), and c = 10^{−4} is allowed (even 1.5·10^{−4}).
- Brenier: (5.3) gives (δ + 5·10^{−4}ε)(1−s); the margin is small (0.019/(12π) = 5.04·10^{−4}) but correct, and the true value is three times larger (§6).
- c does not depend on n or δ, and N_0 = 1000 (Knothe) and 100 (Brenier) are absolute. Only j = j(N,δ,n) depends on n and δ. The n-dimensional set is a cylinder B × (0,1)^{n−2}, so no constant deteriorates with n.

**Point 4: degenerate segments, and points whose segment leaves the good region.**
- *Planar maps.* For the relatively closed Knothe core v_x > 0 for all x ∈ C with x_2 < 1, so there is no fixed point. For the Brenier map the only fixed point is x = 0: V = 0 means η|y|/(1+η) = 2αη|z|^{N−1} ≤ 0.05η|z|, while |z| ≤ 1.001|y|; hence y = 0.
- *Compact Knothe cores.* Fixed points are possible (they need x_2 = h/(h+1/j), which is close to 1 for large j, and T_1^{(j)}(x_1) = x_1). At a fixed point (I) is trivial.
- *Almost degenerate segments* cannot meet U: a segment that enters U has speed at least 0.46η (Knothe) or 0.9η (Brenier) in the direction in which ℓ grows. So c_1 > 0 in Lemma B is uniform.
- *No segment leaves the good region.* The function f in §4.3 and in §5.3 is strictly increasing, so after the time t_1 the segment stays in the closed layer, and before t_1 it stays in C. Points whose segment does not enter U are covered by step (i) of the proof of Lemma B: for the perturbed map such a segment does not meet B either, because B stays at a positive distance (in λ) from C.
- *Small t′.* This was my main suspicion: equality holds in (3.2) on boundary segments for β = δ, so a set with stripes could violate the condition for small t′. The factor (1−ω) and the cut-off at λ ≤ ω solve this: the set is empty for t′ < ω/2, and for larger t′ the slack ωδt′ ≥ ω²δ/2 absorbs the error Λ(ϑ+τ). The order of choices (ω, then τ and ϑ) is right.

**Point 5: Corollary 3 for all κ ≤ 1.** φ(1) = 1, φ′(1) = δ, φ″(1) = −δ(1−δ)(1−κ). So 1−φ(1−h) = δh + ½δ(1−δ)(1−κ)h² + O(h³).
- κ < 0: φ is smooth near u = 1, so nothing changes. κ = 0: φ(u) = u^δ, the same expansion. κ = 1: φ is affine and 1−φ(1−h) = δh exactly; the inequality is strict because c·min(δ,1−δ)·h > 0.
- The constant in O(h²) depends on κ and δ, and N has to be larger than about (1−κ)/c. The set is not the same for all κ, and it cannot be: as κ → −∞, φ(u) → u for u < 1, and μ(A) ≥ μ(C) is trivial. The exclusion of κ = −∞ in the statement is necessary and is made.

## 4. Line-by-line check of the proofs

Everything below was derived again by hand. The numerical inequalities of §§4, 5 were also confirmed in interval arithmetic (15 for §4, 26 for §5; one of them, p²/2 ≤ 0.016|p| for |p| ≤ 0.032, is an exact equality at the end point; no failure).

**§3, setting and Lemma A.** (3.1) is (I) divided by |V(x)|. ρ is affine in λ, since det(e′+λv′, v) is affine and has no zero. In (3.2) the integral of a(θ_1)(2u−1) over [0,u′] is a(θ_1)(u′²−u′) ≤ 0, the deviations cost ε(L+2)k t_1 ≤ 2εt_1 ≤ δt_1, and δt_1 is the slack. (3.3): ∫(2λ−1)λ = 1/6, ∫(2λ−1)(1−λ) = −1/6. Correct. The point named by the constructor as decisive is correct: the deviations in (R2) are bounded by t_1, not by a small constant.

**Lemma B.** The extension of λ and of b by 0 to C is Lipschitz (the argument with the last point y″ is complete; it uses that K is open and convex, and the assumption that the closed layer meets the closure of C only in {λ = 0}). If the perturbed segment is in B at time t < 1, then λ̂ > ω there, λ̂ ≥ ω/2 on the unperturbed segment, so that point is in U, t > t_1, and ω/2 ≤ λ(t) ≤ (t−t_1) + kt_1 ≤ t (here k ≤ 1 is used). Complete stripes contribute at most (m_j + Λτ)|P_j|, the two incomplete ones at most Λτ. The passage from b along the perturbed segment to b along γ_x costs Λϑ. |B| → ∫b as τ → 0 since ∇ℓ ≠ 0 on the closed layer; ∫b → ∫β as ω → 0. Correct.

**§4 (Knothe, plane).** h, D, D′, the formula for v_x, ρ = (1+λD′)h + (1−λ)h′D, r_0 ≥ 0.44η, r_1 ≥ 0.47η, the homeomorphism (H′ = −ρ/(1+λD′) < 0), and the estimates of §4.3 are correct; my constants in (R2) are |q| ≤ 0.0746t_1 and |p| ≤ 0.0149ηt_1 (claimed: k = 0.13 for both). §4.4: r_1−r_0 = D′h − h′D; the main term is −αη cos(2πNθ) sin(πθ)/(1−η), and against a = ½(1−cos 2πNθ) it gives αη/(2π) up to 10^{−6}αη; the remaining terms are at most 0.56η². With η ≤ 10^{−3} the gain is at least 0.0034η (claimed 0.003η). Correct.

**§5 (Brenier, plane).** The contraction, the formulas for ∂S/∂y′ and ∂S/∂ȳ′, the symmetry of DS, det DS = σ^{−2}, the injectivity, T = S^{−1} = ∇ψ*, and the uniqueness of the Brenier map are correct. ‖DT−I‖ ≤ 0.0618; ν ∈ [0.94η, 1.05η]; |(ν+iτ)′| ≤ 0.0518; ρ ≥ 0.87η; the parametrization of the layer is a homeomorphism; R_0 has Lipschitz constant ≤ 0.055. §5.3: the segment [x, e(θ_1)] lies in C, so (5.1) may be used along it; |q| ≤ 0.0773t_1, |p| ≤ 0.0763ηt_1 (claimed k = 0.08). §5.4: the formula for w is exact; the integration by parts and the lower bound 0.0194η for the gain are correct (claimed 0.019η).

**§6.** For j > 3N, 1/j < min h, so the fibres of C_j are [h(x_1), 1−1/j] and the formulas for T_1^{(j)}, T_2^{(j)}, ι_j give the Knothe map from μ_{C^{(j)}} to μ. It converges uniformly to T. The projection argument is correct for t < 1 (F1). In the Brenier case the product map is the gradient of ψ*(x′) + Σ∫ι_j, a convex function.

**§7 and §8.** §7 agrees with the paper's Remark `rem:needlesK` and with the audit of the second pass. §8, item 2 is correct but can be sharpened: for the uniform square ∫(r_1−r_0)dθ = 2∫D′h = −(2/s)·Var(h) ≤ 0, so a constant function a never gives a gain. This confirms that the correlation between a and the ripples is the whole effect.

## 5. Is the statement trivial, or in conflict with known theorems?

- *With the theorem of Bobkov and Nazarov*: no conflict. The set C of the examples is not contained in A_δ. One sees the violated segments: a segment that starts on ∂C where a = 0 and crosses the layer obliquely, by half a wave length, passes through the part 2λ−1 < 0 where a is small and through the part 2λ−1 > 0 where a is close to 1; the mean density on it is larger than δ. It is not a transport segment.
- *With Theorem R in dimension one*: no conflict. For the uniform measure the density along the only ray is constant and there is no gain. For a κ-concave measure it can grow along the gap only by a factor 1 + O(1−μ(C)), so the gain is of second order, like the difference between 1−φ(1−h) and δh.
- *With Proposition K2*: no conflict; hypothesis (b) fails where r_1 < r_0.
- *With the product cases*: no conflict; there h is constant and the gain vanishes.
- *Trivial examples* (vertical rays and variable fibre masses) do not exist: if T_1 is the identity, then all fibres of C have the same mass and Theorem R on each fibre gives the sharp bound. The effect needs the slant of the rays.

## 6. Numerical checks (own code, evidence only)

1. *Knothe, N = 1000, α = 1/40.* The formula for T_1 agrees with quadrature to 3·10^{−14}. ∫_U a(2λ−1)dy/η = 6.43·10^{−4} by direct integration in Cartesian coordinates, equal to the value of (3.3) (needed: 5.0·10^{−4}). The largest value of ∫_0^{t′}β − δt′ over random segments and all t′ is at most 1.2·10^{−15} for δ = 0.05, 0.5, 0.95.
2. *Brenier, N = 100, α = 1/40.* DS is symmetric to 1.1·10^{−10} and det DS·σ² = 1 to 2.2·10^{−10}; ‖DT−I‖ ≤ 0.0291; |U|/π = 1−s = 0.0197040; gain/(1−s) = 1.57·10^{−3} (needed: 5.0·10^{−4}); the constraint is violated by at most 1.6·10^{−15} for δ = 0.05, 0.5, 0.95; observed k: 0.029 and 0.019.
3. *The set of Lemma B itself* (stripes, Knothe example, N = 1000, δ = 0.5, ω = 0.05, τ = η/2000 and η/20000): on 400 segments for T, and for the maps of the compact cores with j = 10^5 and 10^7, |{t ≤ t′: γ(t) ∈ B}| − δt′ ≤ −0.0249 whenever the segment meets B. |B| agrees with ∫b to 1.3·10^{−5}.
4. *End to end: explicit sets that violate the sharp inequality.* For the Knothe example I built the striped set B = {y ∈ U : {−y_2/τ} < b(y)} with a small cut-off ω (10^4 to 3·10^4 stripes in the layer). On 200 to 500 random segments per case (many of them starting on ∂C or very close to it), and for all t′, I computed the maximum of |{t ≤ t′: γ(t) ∈ B}| − δt′; it must be ≤ 0. Then I compared |B|/(1−μ(C)) with (1−φ_{κ,δ}(μ(C)))/(1−μ(C)), which the sharp inequality would not allow it to exceed.

| α, N, δ, ω | maximum, map T | maximum, map of the compact core, j = 10^8 | \|B\|/(1−μ(C)) | bound for κ = 1/2, 0, −1 |
|---|---|---|---|---|
| 0.1, 1000, 0.5, 2·10^{−4} | −1.0·10^{−4} | −1.0·10^{−4} | 0.500433 | 0.500063, 0.500125, 0.500250 |
| 0.1, 1000, 0.2, 2·10^{−4} | −4.0·10^{−5} | −3.9·10^{−5} | 0.200168 | 0.200040, 0.200080, 0.200160 |
| 0.1, 1000, 0.8, 4·10^{−5} | −3.0·10^{−5} | −2.9·10^{−5} | 0.800182 | 0.800040, 0.800080, 0.800160 |
| 0.025, 4000, 0.5, 5·10^{−5} | −2.5·10^{−5} | −2.0·10^{−5} | 0.500107 | 0.500016, 0.500031, 0.500063 |

   The condition holds on every tested segment, and the measure of B exceeds the bound in every case. The measure was computed with two different quadratures (difference at most 5·10^{−7}).

## 7. Novelty

*Searched on 22 December 2026:* the works citing Bobkov–Nazarov 2007 in two citation indexes (20 and 9 entries), the works citing Bobkov 2007 (73 entries), Tsuji 2021 and 2024; six arXiv queries and two web searches on dilation inequalities, transference plans, Knothe and Brenier maps. The main citation index of the project's earlier searches refused access (rate limit), and the citation list of Fradelizi 2009 could not be retrieved; both were searched in the earlier passes. *Found:* proofs of the sharp inequality by localization or needles (Bobkov–Nazarov, Fradelizi, Klartag, Tsuji), weaker forms by triangular maps (Bobkov), and transport proofs of other inequalities. None of these works studies which plans carry enough information. The sentence of the source was compared with the original paper.

*Verdict.* Theorems 1, 2 and Corollary 3, and the device behind them (a perturbation εa(θ)(2λ−1) of the constant density, correlated with ripples of the boundary): **new as far as we can tell**. The parametrization of the planar solutions of det D²ψ = const by holomorphic functions is classical, as the file says. §7 is known in substance (Klartag, Tsuji), with the one-dimensional Theorem R of this project on each needle.

## 8. Required fixes and accepted wording

### 8.1 Fixes (all minor)

- **F1** (§6). "γ(t) ∈ B′ iff the projection γ′(t) belongs to B" holds for t < 1; at t = 1 the point γ(1) may lie on the boundary of the cube. One parameter has measure 0. Add "for t < 1".
- **F2** (§5.3). Give the reason for |e^{ip}−1| ≤ 3·1.05η: since E = V(x) − v(θ_1), the equation reads e^{iθ} − e^{iθ_1} = (1−λ)v(θ) − v(θ_1) + uV(x), and each of the three terms is at most 1.05η.
- **F3** (§0, §1, §12). Where the paper's problems are answered, write "for every κ ≤ 1/n". "For every κ ≤ 1" is correct only for the inequality between the numbers μ(A) and φ_{κ,δ}(μ(C)) in Corollary 3.
- **F4** (§9). Add the consequence for the third open problem of the paper (§2.3 above).
- **F5** (§0, §9, §12). (a) Do not call the plan for |x−y| "suitable" without the qualification: κ ≤ 1/n, smooth positive density, finite first moment, known in substance, a localization argument; and define the map needle by needle for one fixed guiding function, as the audit of the second pass required. (b) Replace "with transport segments alone it is impossible" by "the condition on the transport segments alone is not enough". (c) c_δ = c·min(δ,1−δ) with c absolute; the constant in O(·) depends on κ and δ. (d) Remove "(eighteenth pass)". (e) Say that the Knothe map is taken in the coordinates of the cube. (f) List as open also other plans, not only other segments.
- **F6** (optional, §1 or §6). Add that C_N is the closure of its interior, so the continuous representative is unique.

### 8.2 Wording that I accept for the sheet

New item in "Our progress":

```latex
\item[(v)] \emph{Dimension $n\ge2$: the transport segments of the Knothe map and of the Brenier map are not enough.} Let $\mu$ be the uniform
probability measure on a bounded open convex set $K\subset\R^n$, $n\ge2$; it is $\kappa$-concave for every $\kappa\le1/n$. Let $C\subset K$ be
compact with $\mu(C)>0$, let $T$ be the Knothe map or the Brenier map from $\mu(\cdot\cap C)/\mu(C)$ to $\mu$, and suppose that $A\supset C$ has
density at least $1-\delta$ on every initial piece $[x,y]$ of every transport segment $[x,T(x)]$, $x\in C$. In dimension one this gives
$\mu(A)\ge\varphi(\mu(C))$, by (iv). For $n\ge2$ it does not: for every $n\ge2$ and every $\delta\in(0,1)$ there are such sets $C$ and $A$, with
$\mu(C)$ arbitrarily close to $1$ and
\[
1-\mu(A)\ \ge\ \bigl(\delta+c\min(\delta,1-\delta)\bigr)\bigl(1-\mu(C)\bigr),\qquad c>0\ \text{absolute},
\]
if $K=(0,1)^n$ and $T$ is the Knothe map, and also if $K$ is a disc (for $n\ge3$: a disc times a cube) and $T$ is the Brenier map. The inequality
$\mu(A)\ge\varphi(\mu(C))$ would give $1-\mu(A)\le\delta(1-\mu(C))+O_{\kappa,\delta}\bigl((1-\mu(C))^2\bigr)$. So (iv) does not extend to these two
maps; the hypothesis in (iv) that the density increases along the boundary rays of a planar Knothe plan cannot be dropped, even if the condition is
imposed at all points of $C$; and the obstruction (ii) also holds for the Knothe map of the uniform measure on a cube. In contrast, for the map that is
built needle by needle from an optimal transport for the cost $|x-y|$ and is monotone on each needle, the condition on the initial pieces is
sufficient in every dimension (if $\mu$ has a smooth positive density and a finite first moment); this is the needle decomposition argument mentioned
in (iv), which is known in substance \cite{Kla17,Tsu21}.
\emph{Idea of the examples:} $C$ is the complement of a thin layer of thickness about $\eta$, and the boundary of $C$ has ripples of wave length
about $\eta$. The constant density $\delta$ on the layer satisfies the condition, with equality on the segments that start on $\partial C$ and with
slack on the others. One adds $\varepsilon a(\theta)(2\lambda-1)$, where $\lambda\in(0,1)$ is the time on the segment that starts at the boundary point
with parameter $\theta$, and $a\ge0$. This respects the condition, and it changes the total mass by
$\frac\varepsilon6\int a\,(r_1-r_0)\,d\theta$, where $r_0(\theta)$ and $r_1(\theta)$ are the Jacobians of $(\theta,\lambda)\mapsto$ (point of the
segment) at $\lambda=0$ and $\lambda=1$. The ripples make $r_1-r_0$ change its sign, and $a$ is placed where it is positive. Finally the density is
replaced by a set of thin stripes.
```

New text of the paragraph "Open":

```latex
\noindent\emph{Open:} for $n\ge2$, whether the sharp inequality can be proved by a transference plan. By (v), the $\delta$-property along the transport
segments of the Knothe map or of the Brenier map, from the normalized restriction of $\mu$ to $C$ onto $\mu$, is not enough. It is open whether these
maps suffice if the $\delta$-property is also used along other segments, and whether other plans work (for example plans adapted to $C$, or maps from
a model measure as in (i)).
```

In the head of the sheet, replace "$n\ge2$ by transport remains open (except a class of planar sets)" by "for $n\ge2$ the information along the transport segments of the Knothe map or the Brenier map does not suffice (counterexamples), and the question whether another transport proof exists remains open".

### 8.3 Statements of the paper that this result makes outdated (for the next version)

`paper/dilation-transport/main.tex`:
- line 93: "other values of κ are open, Problem …": for κ ≤ 1/2 the conclusion now holds for a uniform measure in the plane; on the line κ ≠ 0 is still open.
- line 128: the list of further results (the obstruction now holds for uniform measures on convex bodies and for initial pieces).
- line 156: "for n ≥ 2 the question remains open (Problem …)": the question of the source remains open, but the problem quoted there is answered.
- line 547: "We have not tried to extend Theorem … to κ ≠ 0 or to uniform measures on convex bodies."
- line 799: "the case n ≥ 2 remains open (Problem …)": as for line 156.
- lines 879–881 (`prob:highdim`): answered in the negative, for both maps, every δ and every κ ≤ 1/n.
- lines 883–885 (`prob:K2`): the statement asked for is false.
- lines 887–889 (`prob:other-kappa`): the second half is answered; the first half (measures on the line, κ ≠ 0) is open.
- The abstract (line 35) stays correct; a sentence on n ≥ 2 can be added.

## 9. Limits of this audit

I did not check again Theorem R and Proposition K2 (verified in the second pass), nor Klartag's theorem behind §7. The conclusions on Theorems 1, 2 and Corollary 3 do not depend on them. The numerical checks are evidence only; the verdicts rest on the line-by-line check of §4. My scripts are short and are not stored in the repository.

Report finished on 22 December 2026, 01:01 PT.
