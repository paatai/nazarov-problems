Curated by Paata Ivanisvili

# Paper audit 2: `paper/leja-doubling`

*Lebesgue constants of Leja points on polygons and on sets with doubling equilibrium measure.* Problem N162. Tuesday 22 December 2026, 13:37 to 13:55 PT.

Audited: `main.tex`, md5 71ffccf8c36d7555330ab99835e408f7 at the start and at the end. Every line was read. The files of the other paper audit were not opened. The proofs were read and re-derived before the target folder was opened (`AUDIT.md`, `constructor_A2.md` and Sections 1 to 3 of `audit_hostile_A.md`).

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 8. All fixes are in `code_audit2/fixes.diff`. No theorem changes.

## 1. The four statements without an earlier check

| Statement | Proof complete and correct? |
|---|---|
| Proposition 6.2 (any starting point) | **yes** |
| Remark 7.1 (polygonal arcs) | **yes**; one clarification (F2) |
| Remark 7.2 (quasicircles) | **statement correct; one step of the proof does not follow as printed**; repaired by one sentence (F1) |
| Proposition 8.1 (Key Lemma at a vertex) | **yes** |

**Proposition 6.2.** Nothing before the bound for H uses that the nodes lie on Γ: the separation (2.6) and Lemmas 2.4, 3.1, 4.1 need nodes in K only, and Proposition 6.1 needs only |z_0 − a_0| ≤ 5δ with a_0 ∈ Γ. So H ≤ H_Γ + C log n is enough. I checked all positions of z.
- z within 2δ of a close node x_l (distance from Γ at most 3δ): the function log|w_m/(· − x_l)| is harmonic in D(x_l, 8δ). Comparison with the circle of radius 2δ costs log 2, and m·g(z) ≤ 1. The points of that circle have distance at most 5δ from Γ and more than 6δ from the other nodes.
- z in Γ, or on such a circle: covered by the definition of H_Γ. If x_0 is not close, it has distance more than 3δ from Γ and more than 6δ from the circles.
- Otherwise z ∈ O′. Every point of ∂O′ is on one of the circles or on Γ at distance at least 2δ from the close nodes; so h_m ≤ H_Γ there. If O contains ∞, it contains no node, and h_m is harmonic also at ∞. If x_0 ∈ O is not close, then O is a bounded component of ℂ∖Γ outside Ω, so g = 0 in O, and x_0 is the only node in O′. The function h_m + log|· − x_0| is harmonic in O′ and at most H_Γ + log(d+1) on ∂O′, because |y − x_0| ≤ d there. With |z − x_0| ≥ δ the claim follows, also if z is close to x_0.
- H_Γ is a supremum over a nonempty set for n ≥ n_0, since n discs of radius 2δ do not cover Γ (Lemma 2.1). So H_Γ ≥ 0, and m = 0 is harmless.

**Remark 7.1.** At a vertex the density on one side of the arc is |Φ′(ξ)||dξ/dz| ≍ |z − v|^{1/θ−1}. The derivative Φ′(0) is not 0, because log|Φ| > 0 in the half-disc. The sum over the two sides has the exponent 1/max(θ⁺, θ⁻) − 1, since max(θ⁺, θ⁻) ≥ 1; at an end point θ = 2. All exponents are larger than −1, and both cases of the doubling argument go through (near an end point there is one segment instead of two). The chord directions of the bent segment fill an angle π − φ; so [PL, Theorem 2] covers exactly 3π/4 ≤ φ ≤ π.

**Remark 7.2.** The cited theorem is correct as quoted: μ(I) ≤ Cμ(J) for adjacent arcs with diam I ≤ diam J, for the harmonic measures at arbitrary points of the two components of the complement in the sphere; so the point ∞ is allowed (text of Theorem VII.3.5 on the web page of the authors of [GM]; [JK, Theorem 2.7] as quoted by Aikawa and Hirata, Ann. Inst. Fourier 58 (2008), pp. 430–431, there with discs in place of arcs). Only the implication from "quasicircle" to "doubling" is used; the published correction to [GM] concerns the other one.
The passage from arcs to discs: the arcs after J have diameters between r/4 and r/2 (the last one may be smaller). So the diameter of an arc may be larger than that of the arc before it, and "applying the doubling property to these arcs one after the other" is not allowed by the property as stated. It works with the union of J and all arcs before the given one: this union is an arc adjacent to it with diameter at least diam J ≥ r/2. By induction the measure of the union grows at most by a factor 1 + C in each step, and the number of steps is bounded. The bound for this number is right: for small r both arcs between two division points have diameter at least r/4, so the points have mutual distances at least r/(4A_0) and lie in a disc of radius 2A_0r.

**Proposition 8.1.** The map x_j ↦ t_j is injective and does not decrease distances, and it keeps the distances from x_0. For each choice of n_1, …, n_{m−1} the quotient in I_τ therefore does not decrease, and the minimum is over the same set of choices. The hypotheses of the Key Lemma are those of [AN, Lemma 2] (arXiv version, p. 8: |x_0 − x_j| ≤ D for j ≤ q, |x_0 − x_j| ≥ Δ for j ≤ q − 1; constant 2/τ²).

**Section 8.1, second paragraph** (heuristic, marked as such). The scale s log(s/δ) is right: for a periodic row of discs the function log|2 sin(πz/s)| − log(2πδ/s) vanishes on the discs and grows like π|Im z|/s, so the row stops the path only at distances of the order s log(s/δ).

## 2. Theorem 1 and Corollary 2

Every step was re-derived; no error. Points that a referee will look at:
- *Lemma 2.1.* η^{−α} = 1/(1−ε) ≤ 2 and α ≤ log 2/log 4 = 1/2.
- *Lemma 2.4.* In a disc D(x_l, δ) the integral of h_m is at most πδ²(H + 3/2); nδ² ≤ r² since κ_1 > κ′ + 1/2.
- *Lemma 3.1.* The singularities at x_j and at ∞ cancel in (3.3). The change at j costs at most ℓ + 1 + log 2 ≤ ℓ + 2 on an event of probability at most G_j(x_j). For the squares: γ_j − γ_{j−1} is the integral of G_j over the new circle, at least G_j(x_j)/3 times its harmonic measure, and this is at least G_j(x_j)/M_j. No use of (1.4).
- *Lemma 4.1.* The coefficients of g and of G(y, ∞) cancel because t − s = λ(u − t). All values of the deficit are taken at distance at least δ from the nodes.
- *Lemma 5.1.* (1/4 + 1/8)/(1 + 1/32) = 0.3636 < e^{−1} = 0.3679. The nearest y_i is treated separately, its share is O((log n)^{−2}), and C′ = 1 + 2B²/α + log 192 depends only on c_0 and B.
- *Proposition 6.1.* Left continuity gives (6.2). Lemma 5.1 is applied only for ρ in (r_k, R/8], where the local law (2.8) gives at least one node of J_{k−1} in every disc D(a, 3η). (1−p_0)^{i_1+1} ≤ (16r_k/R_k)^{3/ν} = 16^{3/ν}(log n)^{−3}. The exponent: (q′+1)/2 + 1 = q/2.
- *Constants.* p_0, α, β, ν, q′, q depend only on c_0 and B; n_0 and C on K, τ, κ. Small n: fine, with two constants in E_n.
- *Corollary 2.* Reflection principle, density (7.1), both cases of (1.4): correct. r_1 is so small that Γ ∩ D(v, 6r) lies on the two sides at v.

*Numerical test* (`code_audit2/check_square.py`, `check_square.txt`; evidence only): Leja points on the boundary of a square, n = 96, 192, 320, δ = 10^{−7}. The quotient of the two sides of (3.1) is at most 0.13, ΣG_j(x_j)² is at most 4.1 log²(1/δ), and S_k(y) is at most 0.48·6H (Lemma 4.1).

## 3. Issues (all MINOR)

| | Place | Issue and fix |
|---|---|---|
| F1 | Remark 7.2 | doubling is applied to consecutive arcs, but their diameters need not decrease; use the union of J and the arcs before (Section 1 above) |
| F2 | Remark 7.1 | say that the end points of the arc count as vertices |
| F3 | Section 1.3, [Pr] | Corollary 2.5 has the hypothesis (2.4) of that paper; that Leja points satisfy it is Corollary 2.3: cite both |
| F4 | Section 1.3, [PL, Theorem 4] | "for most pairs k < n … a power of n": the theorem is on pairs k < n ≤ N and powers of N |
| F5 | Section 1.4 | the reference set also contains a disc about a point where \|w_m\| is maximal; for j = m−1 it is the only one |
| F6 | Section 8.1 | "can give more than": "can give a better bound than" |
| F7 | Section 8.2 | not each of the two reference points has a positive cost, but the choice with equal weights between them |
| F8 | Section 8.2 | κ(τ) for the exponent of the Key Lemma, while κ is a parameter of Theorem 1: write θ(τ) |

## 4. Statements about the literature

- Opened: [AN] (quotation in Section 2, (3.1), Lemma 2), [Pr] (Theorem 2.2, Corollaries 2.3 and 2.5), [BKS, Theorem 3.9], [Po, Section 3.1], [PL] (Theorems 1 to 4, Lemma 4.1, remark at the end of Section 4): the quotations agree, apart from F3 and F4. Not opened: [TT], [To], [Goe], [An], [PC].
- Crossref: the data of all ten published references are right. The titles of [PC] and [PL] are those of the two papers.
- A new search (arXiv, DataCite; postings since August 2026) found no competing result.
- The abstract and the introduction claim nothing beyond Theorem 1, Corollary 2 and the remarks. The credit to [AN] and [Po] is fair.

## 5. Form

Three runs of the compiler: 11 pages, no warnings, no overfull or underfull boxes, before and after the fixes. Author line, pdfauthor and the acknowledgment are as required. No forbidden names, no internal jargon.

*Remark, not a fix.* If the authors want it, Proposition 6.2 allows to drop "that starts at a point of Γ" in the abstract and in Corollary 2.
