Curated by Paata Ivanisvili

# N233, step 5 (flat polynomials with many terms) — sketch of the attempts

Constructor, wave 4. Started 10:31 PT, Tuesday 22 December 2026; this file 11:15–11:40 PT. Main and only problem: **N233**, step 5 of the coordinator's outline (`/tmp/coord/N233_notes.md`): with high probability every flat polynomial with spectrum in A_n and n^c ≤ s ≤ n^p terms satisfies μ{|P| ≤ ε‖P‖} ≤ ω(ε). Second question of the task: is a uniform version of Miheev's theorem true?

Read: the sheet N233; `paper/random-sparse-zygmund` (version 2.1, Sections 1, 7, 10); `targets/random-sparse-zygmund-3/NOTE.md`, `SKETCH.md`; `targets/random-sparse-zygmund-4/SKETCH.md`, `constructor_A.md`; `targets/dense-random-spectra/NOTE.md`, `SKETCH.md`; the sheets N127 and N132 (sections "Our progress"); `targets/union-two-spectra-2/` (statements, SKETCH, AUDIT). Not repeated here: everything in these files.

Notation. T = R/Z with Lebesgue measure μ, e(y) = e^{2πiy}; A_n uniform N-subset of [n] = {1,…,n}, N = ⌊n^p⌋, 1/2 < p < 1. A coefficient vector c ∈ C^s is *K-flat* if ‖c‖ = 1 and ‖c‖_∞ ≤ K s^{-1/2}. For frequencies b = (b_1,…,b_s): P_{c,b}(x) = Σ_j c_j e(b_j x). (P, ε, ω) is *bad* if μ{|P| ≤ ε‖P‖} ≥ ω. λ_q(Λ) is the Λ(q) constant.

## (a) The plan as proposed: net of coefficient vectors and a union bound — the exact requirement

Coupling: take M = 2N i.i.d. uniform b_1,…,b_M ∈ [n]. W.h.p. they have at least N distinct values, and a uniform N-subset of the distinct values is distributed as A_n (the set of values is exchangeable). Every flat P with spectrum in A_n and s terms is P_{c,b_J} for an index set J ⊂ [M], |J| = s, with distinct b_j (j ∈ J). An (ε√ω/2)-net of the K-flat vectors in C^s has at most (1+4/(ε√ω))^{2s} points (maximal separated set inside the flat set). If ‖c − c'‖ ≤ ε√ω/2 and P_{c,b} is (ε,ω)-bad, then P_{c',b} is (2ε, ω/2)-bad (Parseval and Chebyshev). Hence

P(some flat P with spectrum in A_n, n^σ ≤ s ≤ N terms, is (ε,ω)-bad) ≤ o(1) + Σ_s (2eN/s)^s (1+4/(ε√ω))^{2s} · max_c P_b[b distinct, (P_{c,b}, 2ε, ω/2) bad],

with b ∈ [n]^s i.i.d. uniform, c running over K-flat vectors, and "bad" restricted to tuples with distinct b_j (the union bound only uses such J). So step 5 needs, for every flat c,

(*) P_b[b_1,…,b_s distinct and bad] ≤ [(2eN/s)(1+4/(ε√ω))^2]^{-s} n^{-2}.

The restriction to distinct frequencies cannot be dropped: for c = (1,…,1,−1,…,−1)/√s the polynomial P_{c,b} vanishes identically when the two halves of b are the same multiset, which has probability ≈ (s/(2en))^{s/2}, larger than the right side when σ < 2p − 1.

- For s = n^σ, σ < p: (*) asks for n^{-(p−σ+o(1))s}.
- For s ≍ N: (*) asks only for exp(−(2 log(1/ε) + log(1/ω) + O(1)) s).
- **Correction to the outline.** The outline says that a crude estimate of n^{s/2} bad s-tuples suffices only for p < 1/2. That count is over ordered tuples, i.e. each subset is counted s! times with the same net. Counted over sets (equivalently, with the index sets J above), a bad fraction n^{-s/2} (the cost of a perfect pairing) suffices whenever σ > p − 1/2, and a bad fraction (s/n)^{(1−1/ℓ)s} (the cost of covering the tuple by translates of ℓ-term progressions, with all assignments of indices) suffices for all σ if ℓ ≥ 3 and p < 2/3.
- Consistency check with all known structures (progressions of length ℓ with free translates, Hilbert cubes, products u·g, pairs with a common difference, sums T+T, fuzzy progressions, conditioning A on a set X of density ≥ ε²): either the structure is not bad for ε ≤ ε_0(ω,K), or its probability is at most n(s/n)^{(1−1/ℓ)s} with ℓ ≥ log(1/ε)/log(C/ω), which satisfies (*). So (*) is consistent; the problem is to prove it.

**Status of (a): the reduction is routine and correct; (*) is an inverse (Littlewood–Offord type) statement for one fixed coefficient vector and i.i.d. random frequencies. Not proved.**

## (b) Proving (*) by moments: the route closes exactly at p = 1/2, by a duality

Markov: P_b[(P,ε,ω) bad] ≤ E_b[μ{|P_{c,b}| ≤ ε}^k]/ω^k, and E_b[μ^k] = ∫_{T^k} P_b(|P_{c,b}(x_i)| ≤ ε for all i ≤ k) dx. (For the ±1 pattern the moment must be restricted to distinct b when σ < 2p − 1, by the remark after (*).) A Gaussian bound E_b[μ^k] ≤ (Cε²)^k gives (*) if k ≥ s(1 + (p−σ) log n /(2 log(1/ε)) + o(1)); at s ≍ N, k = (1+δ)s suffices (the margin ε^{2δs} beats the net once ε ≤ ε_0(ω,δ,N/s)). Such k exceed s: one has to gain a factor ε² for each of more than s points.

By Esseen's inequality in C^k with a product kernel, P_b(all |P(x_i)| ≤ ε) ≤ C^k ε^{2k} ∫_B Π_{j≤s} |φ(c_j,ξ)| dξ, B = {|ξ_i| ≤ 1/ε}, where

φ(c,ξ) = E_{b∈[n]} e(Re(c·T_ξ(b))),   T_ξ(b) = Σ_{i≤k} conj(ξ_i) e(b x_i).

So one needs Gaussian decay |φ(c_j,ξ)| ≲ exp(−c|c_j|²|ξ|²) for |c_j||ξ| up to K(k/s)^{1/2}/ε, for node tuples x outside a set of measure (Cε²)^k. This is a distributional statement about the *dual* polynomial T_ξ: the nodes x_i play the role of a random set of k ≈ s frequencies, b ∈ [n] the role of the variable, and ξ is an arbitrary coefficient vector in a box. Findings (sketches and heuristics, not written as proofs):

- If the nodes have no near-relations of length ≤ L at scale 1/n, with L a large multiple of (K/ε)², then moment matching against independent phases gives the needed decay (the third-order term is controlled because the individual |cξ_i| ≤ K/(ε√s) are small and the tail E|T|^L/L! is subgaussian). This covers s ≤ n^{c(ε)}, c(ε) ≈ ε²/K². But there k must be ≈ s (else |c||ξ| grows with log n and L with it), so one gets only e^{−O(s log(1/ε))}, far from the required n^{−(p−σ)s}.
- At s ≍ N (where exponential rates suffice), the node set has about k⁴/n ≫ k² near additive quadruples, i.e. many near "pairs with a common difference", exactly when k ≫ n^{1/2}, i.e. p > 1/2. For coefficient vectors ξ aligned with such a pair structure the dual polynomial has a variance profile vanishing at points, and |φ(c_j,ξ)| decays only like 1/(|c_j||ξ|). The Esseen integral is then fine only if these directions have relative volume ≤ (Cε²)^k in the box. For a single dual difference the Hanson–Wright inequality gives only e^{−ck}, too weak; full alignment needs ξ concentrated on about k²/n coordinates, which is much rarer, but partial alignment along many differences at once I could not control (chaos bounds of degree 4 give only exp(−c n^{1/4})). So the Esseen bound is not established; whether E_b[μ^k] ≤ (Cε²)^k itself fails, I do not know (I found no cheap mechanism that raises the small-ball measure).
- Conclusion: the moment route to step 5 needs a statement of the same kind as N233 for the dual configuration, with the same exponent p; for p < 1/2 the dual configuration is free of near-quadruples, which is the dual of R(A_n) < ∞.

**(b′) Halász's Hölder step: the coefficient vector drops out, and a floor at s = n^{2p−1} (proved).** Let s be even, c ∈ C^s with |c_j| ≥ (K√s)^{−1} for all j, and k ≥ 1. Then

E_b[μ{|P_{c,b}| ≤ ε/2}^k] ≤ 2^k E[(∫_T min{1, C(Kε√s/|D(x)|)³} dx)^k],   D(x) = Σ_{l≤s/2} (e(b_l x) − e(b'_l x)),

with b, b' ∈ [n]^{s/2} i.i.d. uniform and C absolute. *Proof.* Fix nodes x ∈ T^k, let V(b) = (e(b x_i))_{i≤k} and ν̂(ζ) = E_b e(Re⟨ζ,V(b)⟩), ⟨ζ,v⟩ = Σ conj(ζ_i) v_i; the law of c·V(b) has characteristic function ν̂(conj(c)ζ). Let Q = {ζ ∈ C^k : |ζ_i| ≤ 1/(4ε)} and ψ = 1_Q∗1_Q/vol(Q); then 0 ≤ ψ ≤ 1, ψ̂(w) = |1̂_Q(w)|²/vol(Q) ≥ 0, ψ̂ ≥ 2^{−k}vol(Q) on {|w_i| ≤ ε/2} (there |Re(conj(ζ_i)w_i)| ≤ 1/8), and ψ̂(w) ≤ vol(Q) Π_i min{1, C(ε/|w_i|)³} (Fourier transform of a disc, |2J_1(u)/u| ≤ min(1, Cu^{−3/2})). For Y = Σ_j c_j V(b_j): P(Y ∈ {|w_i| ≤ ε/2}) ≤ (2^k/vol Q) ∫|φ_Y|ψ, φ_Y(ζ) = Π_j ν̂(conj(c_j)ζ). Hölder with s factors: ∫Π_j|ν̂(conj(c_j)ζ)|ψ ≤ Π_j (∫|ν̂(conj(c_j)ζ)|^sψ)^{1/s}, and |ν̂(ζ')|^s = E e(Re⟨ζ',W⟩) with W = Σ_{l≤s/2}(V(b_l) − V(b'_l)), so ∫|ν̂(conj(c)ζ)|^sψ = E ψ̂(cW) ≤ vol(Q) E Π_i min{1, C(Kε√s/|W_i|)³}. Integrate over the nodes and use Fubini (W_i = D(x_i)). ∎

So, for two-sided flat vectors, the moment route needs one statement about the single random polynomial D/√s (coefficients ±1/√s). **But D ≡ 0 when the multisets {b_l} and {b'_l} coincide, which has probability ≈ (s/2)!/n^{s/2} ≈ (s/(2en))^{s/2}.** The right side above is therefore at least 2^k(s/(2en))^{s/2}, and this exceeds the needed (Cε²)^k, with k as above, exactly when σ < 2p − 1. Pairings that cancel all but O(ε√s) terms, or a fraction 1 − θ of the terms, give the same threshold (the function (1−θ)/log(1/θ) is increasing). So Halász's step cannot reach s below n^{2p−1} (for p = 1/2 + κ: below n^{2κ}), and above this threshold near-cancelling pairings are the only obstruction I found. For D itself, Esseen's inequality leads back to the dual statement above, now with the exact-return atom of the symmetrized walk as an explicit term.

**Status of (b): STOPS at p > 1/2 at an identified point (dual pairs with a common difference); (b′) is a rigorous reduction with a hard floor at s = n^{2p−1}.**

## (c) Conditional Gaussianity directly in x (outline, step 3)

- *Proved (elementary):* every f ∈ L²_{A_n} has boundedly many popular differences. If λ_q(Λ) ≤ C, 2 < q ≤ 4, f ∈ L²_Λ, ‖f‖ = 1, and ρ(r) = Σ_{λ−λ'=r} c_λ conj(c_{λ'}) are the Fourier coefficients of |f|², then Σ_r |ρ(r)|^{q/(q−2)} ≤ C^{2q/(q−2)} (Hausdorff–Young with exponent q/2), so #{r : |ρ(r)| ≥ η} ≤ C^{2q/(q−2)} η^{−q/(q−2)}. With Bourgain's theorem (q < 2/p) this holds for A_n at every confidence level; q/(q−2) can be taken close to 1/(1−p). So the variance profile V = Σ_{popular r} ρ(r) e_r of step 3 has a bounded number of frequencies, and Turán's lemma controls the measure where V is small.
- *Fails:* the remaining part W = |f|² − V has small Fourier coefficients but is not small in L² (‖f‖_4 → ∞ is possible, e.g. Dirichlet peaks), so the relation expansion of the characteristic function of f(x) diverges already at order 4 when s ≫ n^{1/2}. A truncation of the peaks is not compatible with the expansion.
- *Remark:* unions of two Zygmund sets (N132) also have bounded popular differences (Λ(4) with λ_4 ≤ √2(1+R)^{1/4}) and boundedly many 3-point configurations of each shape. So a proof of conditional Gaussianity from these deterministic properties would solve N132; the randomness has to enter in another way (the third pass made the same remark for triples).

## (d) Concentration for one coefficient vector

For c fixed and i.i.d. frequencies, a smoothed version of μ{|P| ≤ ε} changes by O(ε s^{-1/2}) when one frequency is changed, so McDiarmid gives only exp(−cω²/ε²), with no dependence on s. Useless against the net of size ε^{−2s}. **Fails.**

## (e) Opposite direction: cheap bad events or a counterexample

Events of cost e^{−O(s)} (residue conditions, A ⊂ X of positive density, A in an interval) do not create badness; every bad mechanism found needs exact additive structure of total cost n^{−Θ(s)}: progressions with free translates (cost n^{−(1−1/ℓ)s}, bad only for ℓ ≳ log(1/ε)/log(1/ω)); pairs with a common difference (cost n^{−s/2}, small-ball measure only of order ε); planted cubes of bounded dimension. Approximate structures (fuzzy progressions) give smallness only on sets of measure → 0; sums T+T with |T|²δ ≥ s are not a restriction at all. **No counterexample.**

## (f) The uniform version of Miheev's theorem

UM(q): there is Φ_q(m, C) < ∞ such that C(E,Λ) ≤ Φ_q(μ(E), λ_q(Λ)) for all finite Λ ⊂ Z and all E.

- UM(q) for one q ∈ (2,4] implies the strong form of N132 (open, already for two Sidon sets): if R(Λ_1), R(Λ_2) ≤ R then ‖f_i‖_4^4 ≤ (1+R)‖f_i‖^4 ([ZU, Lemma 2.2(a)]), so λ_4(Λ_1 ∪ Λ_2) ≤ √2(1+R)^{1/4}, and λ_q ≤ λ_4 for q ≤ 4. So UM is at least as hard as an open problem of Nazarov and is not a shortcut.
- UM(q) with q < 2/p gives a positive answer to N233 at every confidence level (Bourgain–Talagrand, [P, Theorem 1.9(a)]); UM(q) with q < 2/(1−ε) gives the cube analogue (Q_ε) of `dense-random-spectra/NOTE.md` (Bourgain for the cube and the transfer of N127, item (5)).
- For uniformly bounded orthonormal systems the analogue is false, even qualitatively: ψ_{2k}(x) = r_k(2x mod 1), ψ_{2k+1}(x) = r_k(2x mod 1)·sgn(1/2 − x) (r_k Rademacher functions) are orthonormal, bounded by 1, Λ(q) for every q < ∞ (Khintchine on each half), and (ψ_{2k}+ψ_{2k+1})/2 vanishes on [1/2,1). So a proof of UM must use the characters (translation invariance). Elementary; systems of this kind are standard (compare N127, item (4)).
- A counterexample to UM(q) must have R(Λ) = ∞ (Nazarov), contain no long progressions (Rudin) and no large cubes (Miheev, Hare). Products are excluded: λ_q(F_1 × F_2) = λ_q(F_1)λ_q(F_2) (Minkowski's integral inequality, q ≥ 2), and λ_q(F) ≥ ‖1+z‖_q/√2 > 1 for |F| ≥ 2. Heuristically also: sets Γ + R with super-lacunary Γ reduce to UM for R (Khintchine and Gaussian randomization); Lagrange interpolation along a periodized arc of order Q gives smallness only on measure ≈ 1/Q (the codimensions of the Q constraints add up).
- Literature: Miheev 1975 (qualitative), Fournier 1987 (uniformizable Λ(2) sets), Hare 1988 (extension), all with constants depending on E; Nazarov (Zap. POMI 201, p. 121) notes that his approach does not extend to arbitrary S_p-systems. UM is the qualitative core of direction (i) of the Kislyakov conjecture (N127).

**Status of (f): open; it contains N132 for q ≤ 4.**

## (g) Windows for p close to 1/2

For p = 1/2 + κ the paper covers unions of up to n^{2(1−p)−ε} = n^{1−2κ−ε} arcs at fixed confidence, and the worst sets are unions of at most n arcs. The gap is n^{2κ} in the number of arcs, but closing it needs control of χ_E at all frequencies up to n, while the window identity needs smoothing below the window length n^{1−2κ}; for sublevel sets the high-frequency part of χ_E carries the main term (the paper's Remark on pseudorandom sublevel sets). **Fails** in the same way as in the paper.

## Decision

No theorem for step 5 and no counterexample. Obstruction report `NOTE.md` (one page). The useful outputs: the exact requirement (*) with the correction about sets versus tuples (σ > p − 1/2 suffices with the pairing cost), Halász's step with its floor at s = n^{2p−1}, the duality explaining why the moment route stops exactly at p = 1/2, the bounded number of popular differences, and the answer on UM (it contains N132).
