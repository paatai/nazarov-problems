Curated by Paata Ivanisvili

# INTEGRATION, N165, target sqg-gradient-growth-7 (every exponent below 1)

2026-12-30, 02:09 PT. Paths are relative to the repository and to `EX/integration/n165A7/`. Base commit ef30cee9b0d5. The label stays partial.

## (a) problems.yaml, entry N165 (`N165_fields.yaml` has the four fields with correct quoting)
**our_status:** verified (passed hostile audit and blind reconstruction) — partial: let G(M) be the largest factor by which ‖∇θ‖_∞ can grow for the critical SQG equation when ‖θ₀‖_∞ ≤ M. For every α < 1 there is c_α > 0 with G(M) ≥ c_α M^α for all large M, on the torus and on the plane (hostile audit valid; blind reconstruction with the statements of the lemmas known; new as far as we can tell). With the known upper bound (Miao–Xue 2012 on ℝ²; from Dabkowski–Kiselev–Silvestre–Vicol 2014 on 𝕋², where it is not stated) this gives c_α M^α ≤ G(M) ≤ Ce^{CM}: the double exponential of the source is not sharp (known), and G grows at least like a power of M. Mechanism: a steady flow on a long cylinder has a hyperbolic point, and its scalar vanishes near the stable and the unstable direction, so no fluid of the background returns to this point in the time C log M. A weak front is compressed there until its width is almost the viscous length. The flow is stable for this time without a spectral gap (convex duality and a nonlocal calibration, cf. Cabré, Erneta and Felipe-Navarro 2024), the front is approximated to every order, and the solution stays close to the approximation by a functional of wave activity type (Killworth and McIntyre 1985) for which the dissipation has a sign. That hyperbolic points compress fronts is classical (Constantin–Majda–Tabak 1994). The periods of the datum depend on M. Earlier results of this project: for the equation with viscosity κ and data bounded in C¹ on a fixed torus, gradients of size κ^(−2/3+ε), by a different proof; for the multiples MΘ₀ of one fixed function the factor is at least c(M/log M)^{1/2}, by the winding mechanism of Drivas, Elgindi and Jeong; an explicit datum with the exact initial rate M/8 − 4/3, so G(M) > 1 for M > 32/3; G(M) = 1 for M ≤ 0.112 (known in substance). That G is unbounded, without a rate, also follows from the estimates of Guo and Luo (2026). Open: the growth between M^(1−o(1)) and e^{CM}, in particular whether G is bounded by a power of M, whether G(M) ≥ cM, and whether an exponent above 1 is possible. Paper sqg-gradient-growth: final; paper sqg-gradient-growth-2: draft, paper audits pending

**short_title:** Critical SQG equation: for data of size M the gradient can grow by a factor M^α for every α < 1, on the torus and on the plane; upper bound e^{CM}

**papers:** add `sqg-gradient-growth-2`. **target:** `sqg-gradient-growth-7`. **keywords:** add "calibration", "steady flow". Unchanged: literature_status (PARTIALLY SOLVED), progress and result (partial), status_refs.

## (b) catalog/openness/F_operators_pde.md, block N165, one new line
- Addition of 2026-12-30, 02:09 PT (status unchanged, PARTIALLY SOLVED): lower bound of this project improved. For every $\alpha<1$, $G(M)\ge c_\alpha M^\alpha$ for large $M$, on $\mathbb T^2$ and $\mathbb R^2$ (`targets/sqg-gradient-growth-7/AUDIT.md`; before: $\alpha<\frac23$). So $c_\alpha M^\alpha\le G(M)\le Ce^{CM}$ for every $\alpha<1$. Hostile audit VALID; blind reconstruction at level 2 (statements of the lemmas known). Open: whether $G$ is bounded by a power of $M$; $G(M)\ge cM$; any exponent above 1. No lower bound with a rate by others was found (four searches of the hostile auditor, 30 December 2026).

## (c) Texts for the logs
**catalog/recheck/LOG.md:**
- 2026-12-30, 02:10 PT: **N165 (stays partial): every exponent below 1.** Target `sqg-gradient-growth-7`: hostile audit VALID, blind reconstruction PROVED at level 2. Sheet: new Theorem A; the former Theorem A (exponent below 2/3) is now Theorem A′, because its data are bounded in C¹ on a fixed torus, which the new theorem does not give. New paper `sqg-gradient-growth-2` (13 pages), draft. *Correction:* the comparison of torus and plane is Theorem 3 of `paper/sqg-gradient-growth`, not Theorem 1.3.

**PROGRESS.md:**
- 2026-12-30 02:10 PT — **N165 (stays partial): gradient growth in the critical SQG equation, every power below 1.** For data with |θ₀| ≤ M the gradient can grow by a factor c_α·M^α for every α < 1, on the torus and on the plane (before: α < 2/3). The known upper bound is C·e^(CM). A weak front is compressed at the hyperbolic point of a steady flow; the flow is stable for the time that is needed, without a spectral gap. Open: whether the growth is bounded by a power of M. Hostile audit valid; the blind reader knew the statements of the lemmas. Paper `sqg-gradient-growth-2`: draft.

**STATE.md:** N165 stays in the list of partial problems. In the list of papers add `sqg-gradient-growth-2 (13, draft, paper audits pending)`.

## (d) Which single estimate would be needed
1. *Upper bound by a power of M.* Let x be a point where |∇θ(t)| is maximal and e = ∇θ/|∇θ| there. It would be enough to prove |e·∇u(x,t)e| ≤ (c₀/2M)|∇θ(x,t)| + P(M)‖∇θ₀‖_∞ with a polynomial P, where c₀ is the constant of the nonlinear maximum principle (Constantin–Vicol).
2. Proof of the implication: ∂_t|∇θ|² ≤ 2|e·∇u e||∇θ|² − 2c₀|∇θ|³/M at this point, so |∇θ| cannot pass 2M·P(M)‖∇θ₀‖_∞/c₀, and G(M) ≤ C·M·P(M). For an exact front e·∇u e = 0; so this asks for a quantitative depletion of the stretching near maximal points. It is not known.
3. *Exponent 1 + δ from below.* By the same inequality G(M) ≥ cM^(1+δ) forces ‖∇u‖_∞ ≥ c′M^δ‖∇θ₀‖_∞ at some time. *(Added on 30 December 2026: more exactly, it forces −e·∂_eu ≥ c′M^δ‖∇θ₀‖_∞ at a point of largest gradient, e = ∇θ/|∇θ|; ‖∇u‖_∞ itself is large in every thin front. A precise version of the rest of this item is Theorem D of `targets/sqg-gradient-growth-8`.)* In the variables with viscosity κ one needs a hyperbolic point, possibly moving, with a strain ≥ κ^(−δ) that lasts for the time C·κ^δ·log(1/κ) and has a front of height κ^(o(1)) on it. Then the scheme of the paper would suggest gradients κ^(−1−δ+o(1)); this is a heuristic.
4. Candidate for 3 (`IDEAS_above_1.md`, heuristic): steepening of width waves on a thin front. The first question is whether large travelling width waves of a monotone front have stagnation points that are stable among functions odd in x₁.
5. *G(M) ≥ cM.* One needs the comparison ∫ω w v₁[w] ≤ C∫ω p for a front of height of order 1 (now there is the factor a = κ^ε), and an approximate front down to the width κ, where the dissipation is no longer a perturbation.

## (e) What could not be done, and what to know
- The blind reconstruction is at level 2 only. Its author is the integrator.
- Two proofs in the paper differ from the audited text (Lemma 7.1; the constant in Lemma 7.2). Nobody else has read these two changes. The paper audits should begin there.
- The own programs of the checkers and of the constructor are copied; they were not run by the integrator.
- The md5 sums of all files are in `DONE.txt`.
