Curated by Paata Ivanisvili

# Deep check (first independent checker, A) of the claimed solutions of N199, N200, N201, N202

First version, Monday 21 December 2026, 22:30 PT. Sections 2–5 are complete for the two manuscripts without named human authors; the check of Craciun's version 3 (Section 6) is in progress. No formalization was used or looked at: every verdict rests on the arguments written out below, which were derived again line by line.

## 1. Verdicts

| Problem | Verdict | Basis |
|---|---|---|
| **N199** (persistence, weakly reversible, constant rates) | **SOLVED** (unrefereed manuscript; proof complete and correct; needs the second check) | Manuscript [M1], Theorem 1.1. Boundedness is proved too, for every weakly reversible network, not only for complex-balanced ones. The stronger twin (permanence in every class) is proved in [M2], Theorem 1.1. |
| **N200** (extended persistence, endotactic, variable rates) | **SOLVED by the method of [M1] with the short extension of Section 4** | [M1] itself states only weakly reversible networks with constant rates. The proof uses the network only through one inequality (Step 3 below), and this inequality holds for all endotactic networks, real exponents and measurable rates in [η,1/η]. The extension is written out completely below; it needs the second check. |
| **N201** (extended permanence, endotactic, variable rates, also power-law) | **SOLVED by the method of [M1]+[M2] with the same extension** | As N200, plus the chain of scales of [M2] (Step 5 below). |
| **N202** (global attractor conjecture) | **SOLVED** (consequence of [M1]) | [M1], Theorem 1.1 and Remark 3.5; deduction with all details in Section 5. |

## 2. Sources

- [M1] *Boundedness and persistence of weakly reversible mass-action systems*, manuscript without named human authors, 25 September 2026, 16 pages, DOI 10.83295/uqxj-jw3d (TeX source and PDF read; PDF md5 9f488ab66e6bca2109e6b0b8da6c4bdd). One version only (checked 21 December 2026). Unrefereed.
- [M2] *Uniform permanence in weakly reversible mass-action systems*, manuscript without named human authors, 5 October 2026, 13 pages, DOI 10.83295/22ah-eh9h (TeX source and PDF read; PDF md5 1db8f22ec815595a181389da519a0e8e). One version only. Unrefereed.
- [Cr] G. Craciun, *Toric differential inclusions and a proof of the global attractor conjecture*, arXiv:1501.02860v3 (23 September 2026). Unrefereed. See Section 6.

**Match for N199.** [M1], Theorem 1.1, verbatim: "Let d ≥ 1, let C ⊂ Z^d_{≥0} be finite, let R be weakly reversible, and let all reaction rates be positive constants. For every x⁰ ∈ R^d_{>0}, the solution of (1.1) with x(0) = x⁰ exists for every t ≥ 0. There is a number ε ∈ (0,1), depending on the network, the rates, and x⁰, such that ε ≤ x_i(t) ≤ ε^{−1} (t ≥ 0, 1 ≤ i ≤ d)." The equation (1.1) is the mass-action equation of the sheet. The sheet asks for liminf x_i(t) > 0 for every positive trajectory, every weakly reversible network (any number of linkage classes, any dimension) and every positive choice of constant rates: this is exactly covered. The theorem gives more (boundedness, global existence). ε depends on x⁰; the sheet's question does not ask for uniformity. The sheet's "natural strengthening" (permanence in each class) is [M2], Theorem 1.1: a nonempty compact convex forward-invariant set K_P ⊂ P that every solution starting in P enters in finite time.

## 3. Table of the proofs in [M1] and [M2]

| Statement | Verdict | What was checked |
|---|---|---|
| [M1] Lemma 2.1 (affine approximation with arbitrary tolerance) = [M2] Lemma 2.1 | VALID | The heart of the proof. All five steps were derived again (Section 4, Lemma A). Points attacked: (i) order of choices β₁ > β₂ > …: β_{k+1} is chosen after the finitely many slopes of type k are known, no circularity; (ii) limits p with coordinates exactly equal to β_k or to a cut q_j: only non-strict bounds are claimed there, and they suffice; (iii) approximating vectors outside the cube are allowed, which the induction needs; (iv) the compactness argument for ρ_t is correct, and it can be replaced by the explicit choice ρ_t < min(β_{m−1}−t, min_{Λ_t}E), so the lemma is effective; (v) E may be discontinuous: only its values at finitely many slopes are used, and strict inequality survives the limit because E(r_λ) is a fixed number. Independent implementation for d = 2 (Section 7): no violation at h = 10^{−1000}. |
| [M1] Corollary 2.2 = [M2] Corollary 2.2 (uniform in p for h < h₀) | VALID | Contradiction and compactness of [a,b]^m; the family is fixed before h₀. |
| [M1] (3.2)–(3.6), choice of E, H, h | VALID | E > 0 everywhere since vanishing products are left out; H > 0 since there are finitely many slopes; H does not depend on h. From \|(p−r)·v\| ≤ \|p−r\|_∞\|v\|₁ < ½\|r·v\| follow sgn(p·v) = sgn(r·v) and \|p·v\| ≥ H, hence x^z ≤ h^H x^y whenever r·y < r·z. |
| [M1] (3.9), (3.10) (all labels active at x⁰ have slope 0; no plateau point on the boundary of the box) | VALID | If r_i ≠ 0 then \|p⁰_i\| ≥ H, a contradiction; F(x) = M makes the zero label active, so \|p\|_∞ < E(0) = ½. |
| [M1] Lemma 3.1 (flux across level cuts) = [M2], proof of Proposition 3.2 | VALID | If a downward edge crosses a cut, its return path contains an upward edge e₀ across the same cut; every downward source lies strictly higher than s(e₀), so its weight is ≤ δw_{s(e₀)}; δΣκ < min κ gives Q_j > 0. Abel summation over the levels gives the identity. Several linkage classes are allowed because **all** differences of complexes are in D; e₀ and the downward edges may lie in different classes. |
| [M1] Lemma 3.2 (right derivative of a finite minimum, monotonicity) | VALID | Expansion of the active branches; maximum of Φ(γ(τ))+ετ is at the right end. |
| [M1] Proposition 3.3 (compact convex forward-invariant polytope K ∋ x⁰) | VALID | K = {F = M} is an intersection of half-spaces, contains x⁰, does not meet ∂B_h, hence lies in int B_h by convexity; F is nondecreasing along the solution inside the box and F ≤ M, so F stays equal to M; first-exit argument; global existence by continuation. Also valid if K has empty interior (in fact K contains the box {\|log x\|_∞ < H\|log h\|}). |
| [M1] Theorem 1.1 | VALID | ε = h. |
| [M1] Corollary 3.4 (positive equilibrium in every class) | VALID | Brouwer for the maps φ_{1/n} on K ∩ (x⁰+S); not needed for N199–N202. |
| [M1] Remark 3.5 (complex-balanced convergence) | VALID (sketch in the manuscript) | Written out in Section 5. |
| [M2] Proposition 3.1 (plateau, K_h ⊂ int B_{√h}) | VALID | As above; E(0) = ½ gives the factor ½ in the exponent. |
| [M2] Proposition 3.2 (strict increase outside K_h; slopes in S^⊥) | VALID | If r ∈ S^⊥, the affine function is constant on the class P ∋ c, so its value is ≥ F_h(c) = M_h and it cannot be active at x ∈ P∖K_h. For r ∉ S^⊥ some reaction crosses a cut and that Q_j > 0. The uniform δ_h > 0 comes from compactness of the active sets (constant rates); an explicit δ_h is given in Step 3 below. |
| [M2] Lemma 3.3 (trapping, finite entry) | VALID | F_h grows at rate ≥ δ_h outside K_h and F_h ≤ M_h. |
| [M2] Theorem 1.1 (absorbing compact convex set in each class) | VALID | Scales h_{j+1} = min(√h_j, h_P); K_{h_j} ⊂ B_{√h_j} ⊂ B_{h_{j+1}}; finitely many steps; h_P depends only on the class. |

No gap was found. Both manuscripts contain a complete human-readable proof; no step refers to a computation or to a formalization.

## 4. The proof in our own words, in the general form that also gives N200 and N201

**Setting.** Finitely many reactions r with source P_r ∈ R^d (real exponents) and vector v_r ∈ R^d∖{0}; x′ = f(t,x) = Σ_r κ_r(t)x^{P_r}v_r with measurable κ_r: [0,∞) → [η,1/η], 0 < η < 1; S = span{v_r}. *Endotactic:* for every w ∈ R^d such that R_w = {r: w·v_r ≠ 0} is not empty, every r ∈ R_w whose level w·P_r is minimal in R_w has w·v_r > 0. Weakly reversible networks are endotactic: if r: P → P′ has minimal level in R_w and w·(P′−P) < 0, the return path from P′ to P must rise, and its first reaction in R_w starts at the level of P′, below the minimum, a contradiction. Notation: X_h(p) = (h^{p_1},…,h^{p_d}), B_h = [h,1/h]^d = X_h([−1,1]^d).

**Lemma A.** *Let m ≥ 1, a < b and let E: [a,b]^m → (0,∞) be any function. There is a finite set Λ of pairs λ = (r_λ,c_λ), r_λ ∈ [a,b]^m, c_λ(h) = −(finite sum of powers h^q with q > a), with the following property: if h_ν → 0+, p^ν → p ∈ [a,b]^m and λ minimizes r_λ·x+c_λ(h) over Λ at x = X_{h_ν}(p^ν), h = h_ν, for every ν, then |p−r_λ|_∞ < E(r_λ).*

*Proof.* Induction on m. Write μ(p) = min_i p_i, **1** = (1,…,1). Along the sequence, h^{p_i^ν} = o(h^q) if p_i > q, and h^{p_i^ν}/h^q → ∞ if p_i < q.

(a) *Local families.* For t ∈ [a,b] we construct a finite Λ_t ∋ (t**1**,0), all slopes with μ(r) = t, and ρ_t > 0, such that the claim holds within Λ_t whenever |μ(p)−t| < ρ_t, and all offsets are o(h^q) for q < t+ρ_t. If m = 1 or t = b take Λ_t = {(t**1**,0)} and ρ_t = E(t**1**). (If t = b, all p_i lie in (b−ρ_t,b].) Let m > 1, t < b. Type 0 is (t**1**,0). For k = 1,…,m−1 choose β_k ∈ (t,b), β_k < β_{k−1}, with β_k−t < E(r) for the finitely many slopes r of type k−1; for each set U of k coordinates apply the induction hypothesis in dimension k to [β_k,b]^U and to the tolerance s ↦ E(s on U, t off U), and for each resulting (s,d) put (r,c) = ((s on U, t off U), −h^{β_k}+d(h)) into type k. Let ρ_t be smaller than β_{m−1}−t and than all E(r), r a slope of Λ_t. Now let λ of type k with raised set U be a minimizer within Λ_t along the sequence.
 1. Comparison with (t**1**,0): Σ_{i∈U}(r_i−t)h^{p_i^ν} ≤ (1+o(1))h^{β_k} with coefficients ≥ β_k−t > 0. So p_i ≥ β_k for i ∈ U.
 2. The labels with the same U differ only through (s,d), so (s,d) is a minimizer of the family from the induction hypothesis, and |p_i−r_i| < E(r) for i ∈ U.
 3. If k < m−1 then p_j ≤ β_{k+1} for j ∉ U: otherwise a label of type k+1 with raised set U∪{j} has value (t**1**)·x−(1+o(1))h^{β_{k+1}}, while λ has value ≥ (t**1**)·x−(1+o(1))h^{β_k} and h^{β_k} = o(h^{β_{k+1}}), a contradiction. So −ρ_t < p_j−t ≤ β_{k+1}−t, and |p_j−r_j| < E(r).
 4. If k = m−1, the exponents on U are ≥ β_{m−1} > μ(p), so the last coordinate has p_j = μ(p) and |p_j−t| < ρ_t < E(r).

(b) *Gluing.* Choose finitely many t_1 < … < t_N such that the intervals I_j = (t_j−ρ_{t_j}, t_j+ρ_{t_j}) cover [a,b] and none is contained in another. Then consecutive ones overlap, and there are cuts q_j ∈ I_j ∩ I_{j+1}, t_j < q_j < t_{j+1}. With q_0 = a, q_N = b one has [q_{j−1},q_j] ⊂ I_j. Let Λ be the union of the Λ_{t_j} with offsets c(h)−Σ_{ℓ<j}h^{q_ℓ}. Let λ = (r,c) from Λ_{t_j} be a minimizer along the sequence. If j < N and μ(p) > q_j, then λ minus the label (t_{j+1}**1**,0) of the next level is h^{q_j}(1+o(1)) > 0, a contradiction. If j > 1 and μ(p) < q_{j−1}, then λ minus the label (t_{j−1}**1**,0) of the previous level is ≥ (t_j−t_{j−1})Σ_ih^{p_i^ν}−(1+o(1))h^{q_{j−1}} > 0, a contradiction. So μ(p) ∈ [q_{j−1},q_j] ⊂ I_j, λ is also a minimizer within Λ_{t_j}, and (a) applies. ∎

**Corollary.** *There is h₀ > 0 such that |p−r_λ|_∞ < E(r_λ) for all h < h₀, all p ∈ [a,b]^m and all λ minimizing at X_h(p)* ("active at x = X_h(p)"). (Otherwise take a sequence with fixed λ and p^ν → p.)

**Step 1 (constants).** D = {e_1,…,e_d} ∪ {P_r−P_s: P_r ≠ P_s}. E(r) = min(½, |r·v|/(2|v|₁) for v ∈ D with r·v ≠ 0) > 0. Λ from Lemma A with m = d, [a,b] = [−1,1]. H = min(1, ½|r_λ·v| over λ ∈ Λ, v ∈ D with r_λ·v ≠ 0) > 0; g = min|r_λ·v_r| over the nonzero products, G = max_λΣ_r|r_λ·v_r|. Let h₀ be so small that the Corollary holds and h₀^H ≤ η²g/(2G). For h < h₀, x = X_h(p) ∈ B_h, λ active at x, and v ∈ D with r_λ·v ≠ 0: |(p−r_λ)·v| < ½|r_λ·v|, so p·v has the sign of r_λ·v and |p·v| ≥ H. Hence (i) r_{λ,i} ≠ 0 implies |p_i| ≥ H; (ii) r_λ·P_r < r_λ·P_s implies x^{P_s} ≤ h^H x^{P_r}.

**Step 2 (plateau).** F_h(x) = min_λ(r_λ·x+c_λ(h)) is concave. By (i), at points with |p|_∞ < H only labels with slope 0 are active. So Λ contains such labels; let M_h be their smallest offset. Then F_h ≤ M_h on R^d. K_h = {F_h = M_h} is closed and convex and contains {X_h(p): |p|_∞ < H}. If x = X_h(p) ∈ K_h ∩ B_h, the zero label with offset M_h is active, so |p|_∞ < E(0) = ½. So K_h does not meet ∂B_h; being convex and containing (1,…,1) it lies in B_h, and therefore K_h ⊂ int B_{√h}. In particular K_h is a compact convex polytope in R^d_{>0}.

**Step 3 (inward inequality).** Let x ∈ B_h, λ active at x, w = r_λ. If R_w = ∅ (that is, w ⊥ S), then w·f(t,x) = 0. Otherwise let r₀ ∈ R_w have the lowest level. It goes up: w·v_{r₀} ≥ g. All r with w·v_r < 0 have a higher level, so x^{P_r} ≤ h^Hx^{P_{r₀}} by (ii). Hence for every t
w·f(t,x) ≥ ηg x^{P_{r₀}} − η^{−1}h^HG x^{P_{r₀}} ≥ ½ηg x^{P_{r₀}} ≥ δ_h := ½ηg h^{max_r|P_r|₁} > 0.

**Step 4 (invariance; N199, N200).** Along a solution that stays in B_h, φ(t) = F_h(x(t)) is locally absolutely continuous, and φ′ = r_λ·f(t,x) for every active λ at almost every t; so φ is nondecreasing. If x(s) ∈ K_h, then φ(t) = M_h for t ≥ s as long as x stays in B_h, that is, x(t) ∈ K_h ⊂ int B_h; so x never leaves B_h, and it exists for all times. Given x⁰ > 0 choose h < h₀ with |log x⁰|_∞ < H|log h|; then x⁰ ∈ K_h and √h < x_i(t) < 1/√h for all i and all t ≥ 0. This is boundedness and persistence for every endotactic network and all rates κ(t) ∈ [η,1/η].

**Step 5 (permanence; N201).** Let 𝒫 = (c+S) ∩ R^d_{>0} and choose h_𝒫 < h₀ with |log c|_∞ < H|log h_𝒫|; then c ∈ K_h for all h ≤ h_𝒫. Let h ≤ h_𝒫 and x ∈ (𝒫 ∩ B_h)∖K_h. A label with r_λ ⊥ S has at x the same value as at c, which is ≥ F_h(c) = M_h > F_h(x), so it is not active. So φ′ ≥ δ_h as long as the solution is in B_h∖K_h, and a solution in 𝒫 that stays in B_h enters K_h within time T_h = (M_h−min_{B_h}F_h)/δ_h and stays there. Given x⁰ ∈ 𝒫 choose h^{(0)} ≤ h_𝒫 with x⁰ ∈ K_{h^{(0)}} and put h^{(j+1)} = min(√h^{(j)}, h_𝒫). As K_{h^{(j)}} ⊂ B_{√h^{(j)}} ⊂ B_{h^{(j+1)}}, the solution enters K_{h^{(1)}}, K_{h^{(2)}},… one after the other in finite time, and h^{(j)} = h_𝒫 after finitely many steps. So K_𝒫 = K_{h_𝒫} ∩ (c+S) is a compact convex subset of 𝒫, forward invariant for all rate functions, and every solution in 𝒫 enters it, with an entry time that is uniform for x⁰ in compact subsets of 𝒫 and for all κ. ∎

**What was added to the manuscripts here:** the explicit ρ_t in Lemma A(a); Step 3 for endotactic networks (the manuscripts use weak reversibility and the cut lemma); measurable rates and real exponents; the explicit δ_h, which replaces the compactness argument of [M2] and makes the entry time uniform over all rate functions. Nothing else changes.

## 5. Deduction of N202 from N199

Let the system be complex balanced at c_* > 0. It is weakly reversible. (If a set of complexes A had a reaction leaving it and none entering it, the sum of the balance equations over A would give Σ_{leaving}κc_*^P = 0; apply this to the set A of all complexes from which P can be reached, for a reaction P → P′ without return path: P′ ∉ A, and no reaction enters A from outside, because its source would belong to A.) Let x(t) be a positive solution in the class Σ. By [M1] it stays in a compact subset of R^d_{>0}, so its ω-limit set Ω is nonempty, compact and invariant, and Ω ⊂ Σ ∩ R^d_{>0}. Put V(x) = Σ_i(x_i log(x_i/c_{*,i})−x_i+c_{*,i}), μ(x) = log(x/c_*) (coordinatewise). Then
V̇ = Σ κ_{P→P′}c_*^P e^{μ·P}μ·(P′−P) ≤ Σ κ_{P→P′}c_*^P(e^{μ·P′}−e^{μ·P}) = Σ_Q e^{μ·Q}[Σ_{P→Q}κc_*^P−Σ_{Q→P′}κc_*^Q] = 0,
because e^a(b−a) ≤ e^b−e^a with equality only for a = b. So V is nonincreasing, V is constant on Ω, and by invariance V̇ = 0 on Ω, so μ(x)·(P′−P) = 0 for all reactions and all x ∈ Ω, that is, μ(x) ∈ S^⊥. If x, y ∈ Ω, then x−y ∈ S and log x−log y ∈ S^⊥, so Σ_i(x_i−y_i)(log x_i−log y_i) = 0, and x = y since log is strictly increasing. So Ω = {c_Σ}, and c_Σ is an equilibrium because Ω is invariant; it does not depend on the trajectory, by the same computation applied to two trajectories. Hence x(t) → c_Σ for every trajectory starting in the relative interior of Σ. ∎ (Checked: no result from the literature is needed except the invariance of ω-limit sets of bounded solutions.)

## 6. Craciun's version 3

In progress.

## 7. Tests

- Trap of August and Barahona (2X ⇌ 2X+Y, X+2Y ⇌ 0): [M1] itself points out the error of the 2010 paper, with the example 2A ⇌ B. The proof above does not use the wrong implication: it never compares monomials by the size of a product of concentrations, only by the sign of r·(z−y) for the active slope.
- Independent program for Lemma A with exact rational slopes and exponents (own choice of all constants, d = 2, trap network): 5682 labels; at h = 10^{−1000} 300 test points, also near ties, no violation of |p−r| < E(r) and no negative flux for rates in [1/3,3] chosen by an adversary; at h = 10^{−100} violations occur, as they may (h₀ is smaller).

## 8. Provenance and reception

To be completed.

## 9. Proposed text for the sheets

To be completed.
