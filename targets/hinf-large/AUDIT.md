# AUDIT — hinf-large (N140, P014-Q2)

## Constructor A (bc-42549e28…, `constructor_A.md`, finished 2026-12-07 16:55 PT) — claims under audit
Claims a full answer YES: H^∞ is large in H² (Theorem 3.1 / Corollary 3.8, ‖F‖_∞ ≤ (π/2)K_0β^{−4} < 143β^{−4}; under the real-coefficient Bessel
condition (B_ℝ), which is weaker than the complex one); the disc algebra is large (Theorem 4.4, any C > 142.1β^{−4}); non-uniform version (Corollary 3.10);
weak conclusions BMOA / H^p with 3πβ^{−2} (Proposition 1.3, known in substance); lower bound C ≥ 1/β; exponent 2 conditional; [failed]: hard truncation
and the catalogue's analytic-truncation angle. Method: minimize Nazarov's smooth functional (Φ_0′ = arctan) over the anti-analytic part, so its gradient is
analytic and bounded by π/2; second-order term bounded below by a bounded analytic test function (norming function × outer cutoff).

## Launched (2026-12-07 16:55 PT)
- Hostile audit (every lemma + interpretations A1–A7 + literature; maximally skeptical): bc-386102df… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: H1 = Thm 3.1/Cor 3.8, H2 = Thm 4.4, H3 = Cor 3.10, H4 = Prop 1.3, H5 = lower bound):
  bc-21a79c42… → `blind_reconstruction.md`.

## Hostile audit (bc-386102df…, `audit_hostile.md`), finished 2026-12-07 17:24 PT — recorded by the coordinator
No fatal error. Theorem 3.1 and Corollary 3.8 (H^∞ is large in H² for every real-Bessel system with ‖ψ_j‖_* ≥ β, ‖F‖_∞ < 143β^{−4}), Corollary 3.10 and
Theorem 4.4 (the disc algebra is large) VALID; every lemma and constant re-derived (K_0 ≈ 90.46), the λ → 0 weak limits, and the multi-scale argument.
Document VALID WITH FIXES (expository): (i) the header and Remark 3.9 call the gradient analytic at λ = 0, but no minimizer is proved to exist there — the
proof never uses this; remove or prove; (ii) §6.2 is wrong: "consistent with exponent 2" fails (allowed weights give Q ≈ 1.25β⁴log²(1/β); the lemma
chain cannot beat exponent 4) — withdraw/correct the conditional exponent-2 reading; (iii) the Kislyakov reference and some NOTE wording.
Independent λ > 0 implementation (18 runs, evidence only): the splitting identity to 1e−9 and every inequality with 150×–11,000× slack; the outer cutoff
never activated in those runs, so that step rests on its (elementary) proof.
Literature: no resolution of Nazarov's question found; the survey is silent on H^∞ (not listing it open); the case ψ_j = z^j is known (Kislyakov 1981);
ingredients known, combination new as far as we can tell.
Status: hostile passed; blind reconstruction (bc-21a79c42…) running.

## Blind reconstruction, level 1 (bc-21a79c42…, `blind_reconstruction.md`), finished 2026-12-07 17:29 PT — recorded by the coordinator
No forbidden file read; own proofs. **All five claims VALID**: H1 (‖F‖_∞ ≤ 121.7β^{−4}, better than claimed); H2 (dilation for finite systems; Nazarov's
averaging trick with finite-dimensional dual sets inside A for infinite ones); H3 (K = 77.47 < K_0; truncated anti-analytic minimization maximized over
sign vertices, perturbed by an outer test function); H4 VALID with π instead of 3π (BMOA norms ≤ πβ^{−2}; ‖F‖_{H^p} ≤ πβ^{−2}/sin(π/p) — NOT uniform in
p; a uniform H^p bound would give C(β) ≤ 3πβ^{−2}, which is not proved — the paper must state the p-dependence); H5 VALID (C(β) ≥ 1/β, improved to
1.144/β via Schur; (1 + iz)/√2 solves the transferred example; systems of polynomials of degree < k have solutions of norm ≤ √k/β; no lower bound of
better order than 1/β known).

## Coordinator's verdict (2026-12-07 17:29 PT)
**VERIFIED (passed hostile audit and blind reconstruction): P014-Q2 answered YES — H^∞(𝔻) is large in H²(𝔻)**, uniformly: C(β) ≤ (π/2)K_0β^{−4} < 143β^{−4}
(blind: 121.7β^{−4}) under the real-coefficient Bessel condition; the disc algebra is large (any C > 142.1β^{−4}); the non-uniform version (Corollary 3.10);
BMOA solutions (≤ πβ^{−2}) and H^p solutions with p-dependent constants; the lower bound C(β) ≥ 1.144/β. Hostile fixes to apply in the paper: no claim of
analyticity of the gradient at λ = 0 (or prove a minimizer exists); withdraw the exponent-2 reading of §6.2; the Kislyakov reference. **N140 = SOLVED in
repo.** Open: the sharp exponent of 1/β (between 1 and 4). Paper next.

