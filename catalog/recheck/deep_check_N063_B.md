Curated by Paata Ivanisvili

# N063: independent second reading of "Signed flux and invariant matchings at the scale of holes"

Source: Z. He, *Signed flux and invariant matchings at the scale of holes*, version 1.0, DOI 10.5281/zenodo.25225186, registered 15 December 2026. Text read: the copy of a web search index (md5 a7ad9444b5369a9210cd5ce89d9dd4cc; a second retrieval on 22 December gave the same file). The original file is no longer available (Section 7).

Final version, 22 December 2026. Sections 1 to 7 are those of the first version (01:56 PT, md5 eb9038b0b65fe5ac037ea4ff95d5c633; later only this paragraph and one sentence of Section 7 were reworded). They were written before I opened the part "Our progress" of the sheet N063, the sheet N073, the first report or any other file about this manuscript. Sections 8 to 10 were added afterwards.

## 1. Verdict

**VALID WITH FIXES.** The proof of Theorem 1.1 is complete and correct for both processes, the zeros of the Gaussian entire function and the infinite Ginibre process. There is one fix. A passage is missing in the copy: the end of the Ginibre section and the beginning of the section on the Gaussian zeros, with formula (18). I supply it in Section 4 with full proofs (about one page). All that is present in the copy is correct as it stands. No gap remains.

What I cannot say: whether the author's own text of the missing passage was correct. The text after the cut shows exactly which statements are needed, and the introduction names the method that I use ("separated samples of the logarithmic potential").

## 2. Does Theorem 1.1 answer the question?

*Theorem 1.1, verbatim (formulas restored).* "Let Ξ be either of the following intensity-one processes on C. 1. The infinite Ginibre determinantal process with kernel K(z,w) = exp(π z w̄ − (π/2)(|z|²+|w|²)) relative to Lebesgue measure. 2. The zero process of G(w) = F(√π w), where F(z) = Σ_{k≥0} a_k z^k/√(k!) and the a_k are independent with density π^{−1}e^{−|a|²} on C. There exists an invariant perfect matching from Z² to Ξ with e^{−Cr⁴} ≤ h(r) ≤ P{|M(0)| ≥ r} ≤ Ce^{−cr⁴} for all large r."

Here h(r) is the probability that Ξ has no point in the open disc of radius r about 0, a perfect matching uses every site and every target copy exactly once, and invariant means that the joint law of the points and the matching is invariant under integer translations; additional randomness is allowed.

| Part of the sheet N063 | Answered by Theorem 1.1? |
|---|---|
| (ii) matching of √π Z² and 𝒵, tails Ce^{−cλ⁴} | **Yes, exactly.** After dilation by √π, ξ(γ) = M(γ)−γ is a translation-invariant random function on the lattice as in Theorem 2.1 of Nazarov and Sodin |
| (iii) the same for the Ginibre process 𝒢 | **Yes, exactly** |
| (iii) the same for the Gaussian perturbations 𝒮 of the lattice | **Not treated.** Theorem 1.2 needs polynomial lower and upper bounds for the displacement tail, so it excludes Gaussian displacements. The manuscript does not say that Nazarov and Sodin ask this question too. It is answered by Theorem 1.1 of Elboim, Spinka and Yakir |
| (i) transportation of m₂/π to 𝒵 (Nazarov, Sodin, Volberg, Question 12.1) | **Not stated, but immediate.** Let T(z) = M(γ) for z in the cell γ+[−√π/2,√π/2)². Then every zero receives area π, and \|T(z)−z\| ≤ \|M(γ)−γ\|+√(π/2), so sup_z P{\|T(z)−z\|>R} ≤ Ce^{−cR⁴} |

*Invariance.* The question of Nazarov and Sodin asks for invariance under the lattice, and this is what the theorem gives. The remark after the theorem gives a joint law that is invariant under all translations if the lattice is shifted by an independent uniform vector; this is correct.

*Optimality.* Included: if the disc of radius r about 0 is empty, then |M(0)| ≥ r for every matching, and h(r) ≥ e^{−Cr⁴}. So the power r⁴ is optimal; the constants c, C are not determined.

*Extra randomness.* M is a weak limit, so it is a coupling and not a function of Ξ. The questions allow this. For part (i) one can avoid it: the fractional assignment in the proof of Proposition 2.1 is a function of Ξ, and dividing each selected square into pieces of the areas prescribed by the assignment gives a map T that is a measurable function of 𝒵 with the same tails (but not equivariant).

## 3. The proof, statement by statement

| Statement | Verdict | What I checked |
|---|---|---|
| Solid angle ψ_S, (6), (7) | VALID | \|ψ_S\| ≤ ½, sign, additivity, scale invariance; Σψ_S(z) = 1_D(z) for outward normals by the divergence theorem. Tested on 20000 random points |
| Prop. 2.1, partition | VALID | A square of side L fails with probability ≤ Ce^{−cΦ(L)}: (4) with a = L/2, b = 1/(2d). Tails of R_0, R_1, R by shell sums. R(v) ≥ R_1(v) ≥ R_0(v), so selected cubes are good. Selected cubes form a partition; neighbours have side ratio ≤ 2, because \|u−w\| ≤ 2^{i(v)} ≤ 2R_1(u) and R_1 is ¼-Lipschitz. Tested on random data |
| Prop. 2.1, local transport | VALID | All face patches of D together carry at most A_d·L^d/(2A_d) = N_D/2. Kept mass plus inflow is N_D−ΣJ_{DE} = P_D exactly. Weights spread over pairs give total 1 at each site and at each target |
| Prop. 2.1, injection | VALID | Hall's condition by summing weights; finite degrees; measurable choice by the greedy rule; distance ≤ 3√d R(v) |
| Prop. 2.1, invariance and use of all targets | VALID | Tightness of offsets, indices and lists; the law of the lists is kept. Valid indices and injectivity are closed conditions, {displacement > t} is open on them, so the bound passes to the limit. Mass transport: the cell of 0 receives on average 1 assignment, and has on average 1 target, so all targets are used |
| Prop. 4.1, jump at the segment | VALID | g_± = ρ_η g ± (1−ρ_η)χ/2 are smooth and enclose g, also near the end points; integrals differ by ≤ 32η; positivity of Ξ; t = bL²/4 is in the range of (11), resp. (12) |
| Prop. 4.1, limit at infinity and exact identity (3) | VALID | The increment is −(L/R_j)Z(f_j,R_j,z) with f_j in one bounded family; both norms are dilation invariant, so the L² norm is ≤ C2^{−j}. Independence of centre and radius of the cutoff. With a common cutoff the sum over the faces is (λ−Ξ)(χ_R 1_D) = N_D−P_D |
| Prop. 4.1, distant annuli | VALID | t_j = δL²2^j/(j+1)². Zeros: exponent cδL⁴2^{3j}/(j+1)². Ginibre: t_j³/R_j² = δ³L⁴2^j/(j+1)⁶ for j ≤ L^{1/4}; for larger j, t_j and t_j²/R_j are ≥ cL²2^j/(j+1)⁴ ≥ cL⁴2^{j/2}. All sums are ≤ Ce^{−cL⁴} |
| (14), (15), Σε_j ≤ CR | VALID | Rate µh(j/µ), h(x) = 1−x+x log x, compared with min((x−1)²,\|x−1\|). Recomputed for R ≤ 20: Σε_j/R ≤ 1.42, variances/R ≤ 1, constant in (15) about ½ |
| (16) | VALID | With H = A(R√t+t): log-moment ≤ t(2H+3)+CRe^{−t}, and t² ≤ Rt^{3/2} for t ≤ R². Recomputed for R ≤ 20: constant ≤ 1.81 |
| (17), discs as building blocks | VALID | A(k)(1+\|k\|)³ is bounded below (minimum about 20 on [0,30]); ĝ_s = q_s f̂/A is Schwartz with uniform seminorms. The right side of the formula for Z(f,R,z) is cut in the copy; it is ∫₁²∫g_s(y)D_{s,y}dy ds |
| (10), (11) | VALID | Jensen with B\|θ\| = δmin(t/R,1), resp. δ(t/R)²; the loss is ≤ \|θ\|t/2 and 1 ≤ B\|θ\| ≤ R² holds for MR ≤ t ≤ C_0R². No independence of different discs is used |
| L² bound and hole probability for Ginibre | **supplied** | Section 4, S1 and S2 |
| Potential U, second moment, (18) | **supplied** | Section 4, S3 |
| L² bound with ‖Δg‖₁, (12) for the zeros | VALID | Minkowski's inequality; b with ba²K_0/(2π) ≤ s; Jensen for the mesh shift; at most C_{a,A}R² mesh points; T = 2C/b |
| h(r) ≥ e^{−Cr⁴} for the zeros | VALID | Nishry, Theorem 1: −log P = (e²/4)ρ⁴+O(ρ^{18/5}), with ρ = √π r |
| Theorem 1.1 and the remark on all translations | VALID | Propositions 2.1 and 4.1 with Φ(a) = a⁴ |

*Not needed for N063.* I also read the proof of Theorem 1.2 (independent displacements with polynomial tails, d ≥ 2, also with infinite mean): Lemma 3.1, the variance bound, Bennett's inequality with exponent (V/4)H(2t/V), the limit with labels and the hole probability. I found no error.

## 4. The missing passage, supplied

I did not use any proof from this repository. λ is Lebesgue measure on C.

**S1. Variance for the Ginibre process.** Here K(z,z) = 1, |K(z,w)|² = e^{−π|z−w|²}, and ∫|K(z,w)|²dw = 1. Hence for smooth g with compact support
Var Ξ[g] = ∫g² − ∬g(z)g(w)|K(z,w)|² = ½∬|g(z+u)−g(z)|²e^{−π|u|²}dz du ≤ ½‖∇g‖₂²∫|u|²e^{−π|u|²}du = ‖∇g‖₂²/(2π).
As Ξ has intensity 1, ‖(Ξ−λ)[g]‖_{L²(P)} ≤ (2π)^{−1/2}‖∇g‖₂. With (10) and (11) this is the first set of estimates in Proposition 4.1, and Propositions 4.1 and 2.1 give the matching with tail Ce^{−cr⁴}.

**S2. Hole probability for the Ginibre process.** With µ = πr², h(r) = Π_{j≥1}P{Γ(j,1) > µ}. For j ≤ 2µ each factor is at least P{Γ(1,1) > µ} = e^{−µ}. For j > 2µ Chernoff's bound gives P{Γ(j,1) ≤ µ} ≤ e^{−c_0 j}, c_0 = log 2 − ½ > 0. So h(r) ≥ c_1e^{−2µ²} = c_1e^{−2π²r⁴} with c_1 = Π_{j≥1}(1−e^{−c_0 j}) > 0.

**S3. The potential of the Gaussian zeros and (18).** Let X_w = G(w)e^{−π|w|²/2} and U(w) = log|X_w| − E log|X_w|. Each X_w is a standard complex Gaussian variable, and |E X_w X̄_{w'}| = e^{−π|w−w'|²/2}. So the law of U(w) does not depend on w, E log|X_w| = −γ/2 with Euler's constant γ, and E U(w)² = π²/24. Since Δlog|G| = 2πΞ and Δ(π|w|²/2) = 2π,
ΔU = 2π(Ξ−λ), that is, (Ξ−λ)[g] = (1/2π)∫U Δg dλ for smooth g with compact support.

*Claim (18).* There is a ≥ 1 such that for every s ∈ (0,2) there is C_s with
E exp(sΣ_{w∈W}|U(w)|) ≤ C_s^{#W} for every finite subset W of a translate of aZ².

*Proof.* Choose a = 2. For w ∈ W the sum of e^{−π|w−w'|²/2} over w' ∈ W, w' ≠ w, is at most (Σ_{n∈Z}e^{−2πn²})²−1 < 0.01. By Gershgorin's theorem the eigenvalues of the covariance matrix Γ of (X_w)_{w∈W} lie in [½, 3/2]. With n = #W, the density of this vector is
π^{−n}(det Γ)^{−1}exp(−x*Γ^{−1}x) ≤ π^{−n}2^n exp(−(2/3)|x|²),
and this is 3^n times the density of n independent complex Gaussian variables of variance 3/2. Let X' be one of them. As e^{s|U|} ≤ e^{sγ/2}(|X|^s+|X|^{−s}) for U = log|X|+γ/2, the expectation is at most C_s^n with C_s = 3e^{sγ/2}(E|X'|^s+E|X'|^{−s}), which is finite for s < 2 (C_1 < 10.2). ∎

*How it is used.* Let the tests f of a bounded family have support in B_A and |Δf| ≤ K_0. Then
|Z(f,R,z)| = (1/(2πR²))|∫U(w)(Δf)((w−z)/R)dw| ≤ (K_0/(2πR²))∫_{B_{AR}(z)}|U| .
If ba²K_0/(2π) ≤ s, then bR²|Z| is at most s times the average over y ∈ [0,a)² of Σ|U(w)|, w ∈ (aZ²+y)∩B_{AR}(z). Here the text of the copy continues.

## 5. The weakest points, and why they hold

1. *Long range of the angle.* ψ_S decays only like L/distance, so the flux through one side depends on the whole plane. The increments are L/R_j times smooth statistics at scale R_j. The L² bounds with ‖∇g‖₂ or ‖Δg‖₁ give convergence, and the allowances δL²/(j+1)² leave an exponent of order L⁴ in every annulus.
2. *Ginibre at large scales.* The cubic exponent (11) is available only for t ≥ MR, that is, for (j+1)² ≤ δL/M. For j > L^{1/4} the weaker (10) suffices because of the factor 2^j. The two ranges overlap for large L.
3. *Discontinuity of ψ_S.* It is enclosed between smooth tests with an error of the mean ≤ bL²/4. This changes only the tail bound; the identity (3) stays exact, and the exact matching rests on it.
4. *No logarithm is lost.* A selected cube of side L costs e^{−cL⁴} at its own scale. The union bounds over positions and scales give only powers of L.
5. *Weak limit.* Mass could be lost at infinity or targets left over. The uniform tail excludes the first, equal mean counts exclude the second.

## 6. Attempts to refute the theorem

* A bound better than e^{−Cr⁴} is impossible, and the theorem does not claim one. The bound (4) is consistent with holes: a hole of size a next to S has probability e^{−Ca⁴}.
* For a Poisson process no such matching exists in the plane. The proof fails there, as it should: the variance of Ξ[g] is ‖g‖₂², which is not controlled by ‖∇g‖₂, and the fluxes do not converge.
* The variance of the number of Ginibre points in a disc is of order R, in agreement with (15); the recomputed hole constant tends to π²/4 = 2.467 (2.60 at r = 8).
* The constants of the supplied claim (18) were compared with a simulation on a 6×6 mesh (a = 1.5, s = 1): 1.84 per point, below C_1.

Citations opened: Nazarov and Sodin 2010 (p. 10), Elboim, Spinka and Yakir (Sections 2.2, 2.4, 4.1–4.3; the partition of Proposition 2.1 follows their (2.3)–(2.5) and is credited), Butez, Dallaporta and García-Zelada (Proposition 8), Hough, Krishnapur, Peres and Virág (Theorem 4.7.3 is stated for n points, with the remark that it holds for n = ∞), Nishry (Theorem 1). All are used correctly.

## 7. Provenance and reception

One named author with an affiliation. The copy contains no statement about automated assistance. Not refereed. The registry of DOIs lists one version (1.0, 15 December 2026). The repository removed the record on 18 December 2026; its page gives the reason "spam" and the note "User was blocked". The page names no mathematical objection. I found no archived copy of the file, no later version, no erratum and no published comment.

## 8. Comparison with our sheets

**In the manuscript (15 December 2026; our results were recorded on 21 December).**
* N063: the existence of the matching for 𝒵 and of the matching for 𝒢, with the tail Ce^{−cR⁴} and invariance under the lattice.
* N073: Theorem 1(a), (b), read as an existence statement for an invariant field with this tail.

**Not in the manuscript.**

| Sheet | Statement | Remark |
|---|---|---|
| N063 | (i), transportation of m₂/π to 𝒵; the same for 𝒢 | not stated, follows in two lines |
| N063 | (iii) for 𝒮 | not treated; known from Elboim, Spinka and Yakir |
| N063 | the field for 𝒵 is a function of independent labels; the integer flow from arg(F/σ) | different construction |
| N063 | for 𝒢: log E e^{t(X_ψ−E X_ψ)} ≤ Ct² for smooth tests of every scale and all t; the stationary electric field; the rounding to an invariant integer flow | (10) and (11) of the manuscript are weaker than the first bound |
| N063 | theorem on other processes with sub-Gaussian smooth statistics | not stated, but **the method of the manuscript gives it**, see below |
| N073 | Theorem 1(c), quasi-local dependence on the labels | nothing comparable |
| N073 | Theorem 2, exponential decay of covariances and of total variation | nothing comparable; the matching of the manuscript is a weak limit |
| N073 | Theorem 3, upper bounds of the Jancovici–Lebowitz–Manificat law read off from the field | nothing comparable |

*Other processes.* Propositions 2.1 and 4.1 are themselves a criterion for stationary processes of intensity one. The hypothesis of our theorem gives, for tests f of a bounded family, Var Z(f,R,z) ≤ C and P{|Z(f,R,z)| > t} ≤ 2e^{−ct²} for all t > 0. This implies (10), because t² ≥ min(t²/R,t) for R ≥ 1, and (11), because t² ≥ t³/(C_0R²) for t ≤ C_0R². The bound ‖(Ξ−λ)[g]‖ ≤ C‖∇g‖₂ is not implied in general, but the proof of Proposition 4.1 uses it only for g_± and for L/R times tests of a bounded family at scale R, and there the variance bound suffices. So the matching of our theorem follows from the manuscript with this small change. The sheet should not call the criterion new without saying this.

*In the manuscript and not on our sheets:* Theorem 1.2 for i.i.d. perturbations with polynomial tails in dimension d ≥ 2, also with infinite mean. This is what Elboim, Spinka and Yakir conjecture in Section 4.3. I read its proof and found no error; the first reader reports the same for Lemma 3.1 and Section 3.

## 9. Comparison with the first report

The first report is Section 1.1 of `catalog/recheck/sweep3_A.md` (version of 01:55 PT). Same result: no error, the same missing passage, and the same facts supplied, by the same standard argument (it uses the mesh a = 3/2, I use a = 2; both are correct). Differences:
1. It lists the criterion for general processes among the things that stay new. I agree only with the restriction in Section 8.
2. It proposes "found later, by a different construction" instead of "independent". I agree. The files of the two targets record that the author of the proof for 𝒵 read the text only after writing the proofs, and that the author of the proof for 𝒢 knew short descriptions of it.

## 10. Proposed text

*Recommendation.* The words "claimed" and "It is not counted" on N063, and "was also claimed" on N073, should go: the proof has been checked twice. For the coordinator to decide: whether the literature status of N063 becomes "solved in an unrefereed manuscript", although the record is no longer available and the copy lacks about one page.

*N063, in place of the item "A removed claim":*

    \item \emph{The tail $e^{-cR^4}$.} Z.~He \cite[Theorem~1.1]{He26} constructed translation-invariant matchings of the lattice with $\mathcal Z$ and with
      $\mathcal G$ with this tail, in an unrefereed manuscript of 15~December 2026. This answers (ii), and (iii) for $\mathcal G$; (i) follows at once. Fluxes of a signed
      solid angle through the sides of adaptive dyadic squares (after \cite{ESY26}) balance lattice points and points of the process; Hall's theorem and an average over translations give
      the matching. The repository removed the record on 18~December 2026; its page names no mathematical reason. Two readers of this project checked the proof
      independently, in a copy that lacks about one page of standard estimates, which they supplied.

*N063, credit:* "The matchings for $\mathcal Z$ and $\mathcal G$ were first constructed in \cite{He26}. Our proofs were found later and are different: the flows are integer-valued, and Hall's theorem is not used. The method of \cite{He26} also gives the matching in the theorem on other processes."

*N073, credit:* "A translation-invariant matching with the tail $e^{-cR^4}$, without a statement on correlations, was constructed before in \cite{He26}; our construction was found later and is different."

    \bibitem{He26} Z.~He, \emph{Signed flux and invariant matchings at the scale of holes}, unrefereed manuscript, version~1.0, 15~December 2026;
    DOI 10.5281/zenodo.25225186 (record removed by the repository on 18~December 2026).

The same sentences occur in `paper/gef-zeros-weakly-correlated-lattice/main.tex` ("were also claimed", "as claimed in", "independent of it").
