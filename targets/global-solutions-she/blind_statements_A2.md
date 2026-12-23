Curated by Paata Ivanisvili

# Blind reconstruction A, addition (target `global-solutions-she`, problem N214)

Same reconstructor and same rules as for `blind_statements_A.md` (level 1: statements only; do not open `audit_hostile_A.md` or `code_audit_A/` before your own verdicts are written). Setting and notation of `blind_statements_A.md`; 0 < β² < β²_{L²}, d ≥ 3. 𝒢_b is the global solution with average velocity b.

**S1 (uniqueness modulo constants).** The uniqueness statement P3 stays true if the condition that the solution does not anticipate the noise is required only for the profile u(·,s)/u(0,s) at every time s (solutions modulo multiplicative constants).

**S2 (one-sided conditions on the data).** The attraction statement P2 (P1 for b = 0) holds for data f = e^{−W}, W measurable and locally bounded, under weaker conditions: for b = 0 it suffices that liminf_{|x|→∞} W(x)/|x| ≥ 0; for b ≠ 0 it suffices that W(x) = b·x + o(|x|) in the cone {|x/|x| + b/|b|| ≤ r_0} for some r_0 > 0 and that
liminf_{R→∞} inf_{|θ|=1, |θ+b/|b||>r} W(Rθ)/R > −|b| for every r > 0. (Signs: f = e^{−W}; in this convention data with W(x) = b·x have average velocity b. Adapt the signs to your report if they differ.)

**S3 (almost sure attraction as t → ∞ fails for some sublinear data).** Let y ≠ 0. There is Ψ ∈ C^∞(ℝ^d) with ∇Ψ(x) → 0 as |x| → ∞ (so Ψ(x) = o(|x|)) such that the solutions Φ_Ψ and Φ_0 of the Hamilton–Jacobi equation with initial data Ψ and 0 satisfy
limsup_{n→∞, n∈ℕ} |[Φ_Ψ(y,n) − Φ_Ψ(0,n)] − [Φ_0(y,n) − Φ_0(0,n)]| = ∞ almost surely, although the same expression tends to 0 in probability.

**S4 (locally uniform convergence).** Under the hypotheses of P1/P2, for every r and for continuous versions, sup_{|y|≤r} |u(y,t)/u(0,t) − 𝒢_b(y,t)/𝒢_b(0,t)| → 0 in probability, and the same for the logarithms.

**Priority:** S3 first, then S4, S1, S2. Try seriously to refute S3.
**Deliver** in a new section "Addition S1–S4" of `blind_reconstruction_A.md`: your own verdict for each (VALID with a complete proof / INVALID / NOT RECONSTRUCTED). After these verdicts are written and saved, open Section 5 of `audit_hostile_A.md`, which contains the auditor's proofs, and audit them line by line as a hostile referee; give a separate verdict
(VALID / VALID WITH FIXES / INVALID) for each. Due 16:55 PT.
