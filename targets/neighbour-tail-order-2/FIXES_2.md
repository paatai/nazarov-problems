Curated by Paata Ivanisvili

# N066, target neighbour-tail-order-2: further small corrections (after the audits), places and exact new wording

Written Wednesday 30 December 2026, 10:14 PT, by the constructor. This list is to be used on top of FIXES.md, that is, on the corrected texts `constructor_A_v2.md` ([A]), `constructor_A2_v2.md` ([A2]), `constructor_A3_v2.md` ([A3]). I changed none of these files. Every quotation below occurs in the v2 text exactly once.

*Origin.* One more hostile reading of [A2], Sections 3–11, and of [A3] (first versions) by a reader who did not know the earlier checks, with own numerical tests of the second variation, of the averaged form (8.2), of type B and of Lemma 35 of [A3].
Verdict: Theorem 4, Corollary 7, Theorem 6 and Corollary 9 correct; no fatal error, no gap that needs a new argument. He found eight slips; one of them (stops in slow intervals, (Z2)) is already item 3 of FIXES.md. The other seven are S1–S7. All are cosmetic; no constant that matters changes.

## S1. [A2], 3.3: "|V_g(0)| ≤ H²G^{c_*}, since |X(γ(r))| = O(e^{λr}) with λ−2 = |F(s)|−1 ≥ G^{−c_*}"
*Reason:* the constant in O(·) must not depend on λ−2. *New text:*
> |V_g(0)| ≤ H²G^{c_*}. Indeed, let η(r) = γ(r)−s, r ≤ 0. By Lemma 9(i) |η| ≤ ϱ_0e^{3r/2}, and η = η_be_b+O(K³|η|²), (log|η_b|)' = λ+O(K³|η|), where e_b is the unstable direction (these lines are written out at the beginning of the proof of Lemma 35 in [A3]). So |η| ≤ 2ϱ_0e^{λr} and |X(γ(r))| ≤ 2K²ϱ_0e^{λr}, with no constant that depends on λ−2, and |V_g(0)| ≤ ∫_{−∞}^0e^{−2r}H·2K²ϱ_0e^{λr}dr ≤ 2K²ϱ_0H/(λ−2) ≤ H²G^{c_*}.

## S2. [A], 7.5, "Good directions" (used in [A2], 3.4 and in [A3], Section 4)
*Reason:* P{‖·‖_* ≤ M/2} ≥ ½ is stated for g, but it is applied to g' = g−yg_1. *Insert before "By the Gaussian correlation inequality":*
> As g = g'+yg_1 with independent, symmetric Gaussian summands, Anderson's inequality gives P(‖g'‖_* ≤ M/2) ≥ P(‖g‖_* ≤ M/2) ≥ ½. Moreover P(g' ∈ B) = P(g ∈ B).

## S3. [A3], 3.3, after "So the class grows with u."
*Reason:* for u > 0 the condition ρ < jΔ+u before r_a does not determine r_a by itself. *Insert:*
> The times r_a, r_2 are still determined by γ and j. For ρ' ≥ ½−u on [r_a,r_2], so for given r_a the time r_2 is the first one after r_a with ρ = (j+1)Δ; and a leg with the same j and a larger r_a is impossible, because it would need ρ < jΔ+u up to its r_a, while ρ(r_2) = (j+1)Δ. In (7.5) and in Lemmas 17, 18(b) of [A] the bound ρ ≤ Y on [0,r_a] is replaced by ρ ≤ Y+u, which changes the estimates by factors ≤ e^{2u}.

## S4. [A3], Section 4, at "Claim 1 … is Claim 1 in 7.5" (Lemma 18(b) for the relaxed classes)
*Reason:* (7.2) is known for γ_ϑ only up to its own time r_2'+K. *Insert:*
> In the proof of Lemma 18(b) the curve γ_ϑ is followed from r_4 to its stop t' ≤ r_4+20 log K+1. As ρ_ϑ(r_4) ≤ Y+Δ−½log G+1 and ρ_ϑ' ≤ 2K², we have r_2' ≥ r_4+(log G)/(4K²)−1 > r_4+20 log K+1. So t' < r_2', and (7.2) is known on the whole piece that is used.

## S5. [A3], proof of Lemma 36, before the line with the three products
> We use ρ(r) = r−log x(r) ≥ r−log K, so e^{−ρ(r)−r} ≤ K for r ≥ 0.

## S6. [A2], 8.1: "As |ψ^(ξ)| ≤ C_jϖ²W^{−2}(ϖ|ξ|)^{−j} and Ω = ϖ^{−2}, we get (with j large, depending on C_5')"
> As |ψ^(ξ)| ≤ C_jϖ²W^{−2}min(1,(ϖ|ξ|)^{−j}) and Ω = ϖ^{−2}, we get (with a number j that depends only on C_5' and is fixed before M is chosen large)

## S7. [A2], Lemma 27: "Let J(r) ≥ Ψ−4d."
> Let r ∈ [0,r_2] and J(r) ≥ Ψ−4d.

*Remark to Lemma 28(i) and to 5.2:* Lemma 8(i) of [A] is used there at times that may be slightly larger than r_2. This is allowed, because (7.2) is known up to r_2+Δ ≤ T in [A2] and up to r_2+K in [A3].

## Two additions that follow at once from the proof of Corollary 7 (optional, not used anywhere)
**(i) The farthest saddle.** Let S_z be the largest distance between a_z and a saddle on the boundary of the basin B(a_z). *With the constant c_5 of Corollary 7, P{S_z ≥ R} ≤ C exp(−R^{1+c_5}) for R ≥ 1.*
Proof: let z = 0, and let s be a saddle on ∂B(a_0) with |s−a_0| ≥ R. A point near s that is not on an ascending separatrix of s is carried along one of the two descending separatrices of s to the zero at which this separatrix ends. As B(a_0) is open and s is in its closure, one of the descending separatrices of s ends at a_0; call it γ.
By (1) in Section 10 a_0 ∈ Q(0,2R²), s ∈ Q(0,4R²) and γ ⊂ Q(0,8R²) ⊂ D(0,R³). Now continue as in Section 10 with e = a_0. ∎ (By [NSV], Theorem 1.3, the basin itself has the diameter > R with a probability ≥ c exp(−CR(log R)^{3/2}). So the long tentacles of the basins almost never carry a branching point far away from the zero.)

**(ii) Consequence for N_z.** Outside an event of probability ≤ C exp(−N^{1+c_5/2}) all saddles on ∂B(a_z) lie in the disc D(a_z,N^{1−c_5/4}): take R = N^{1−c_5/4} in (i) and note (1−c_5/4)(1+c_5) ≥ 1+c_5/2 for 0 < c_5 ≤ 1. So for the order of decay of P{N_z ≥ N} above the level exp(−N^{1+c_5/2}) only basins matter that have N boundary saddles in a disc of the radius N^{1−c_5/4}. This is no bound for N_z itself.
