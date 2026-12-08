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

## Constructor B (bc-079d3cad…, `constructor_B.md`, finished 2026-12-08 02:10 PT) — claims under audit
Theorem B.3: C_*(β) ≤ C_*^{Re}(β) ≤ 27.09β^{−2} (24.19β^{−2} optimized) — exponent 2 (paper: β^{−4}); new weak-L² tail bound for the partial minimizers
(Lemma B.1: test the Euler–Lagrange equation against F_λ(O − 1)); new functional φ″ = (1 + r²/s²)^{−α}, ½ < α < 1 (Lemma B.4 replaces paper Lemma 4.8);
Corollary B.4 (non-uniform: ‖F‖_∞ ≤ 13.543, |Re⟨F, ψ_j⟩| ≥ a_j‖ψ_j‖_*²/2); Corollary B.5 (disc algebra); Proposition B.10 (C_*^{Re}(β) ≥ 0.675β^{−2} − 0.451:
the real-part form is exactly of order β^{−2}). Modulus form: exponent in [1, 2]. Main gap: a non-local estimate for complex-phase solutions.

## Launched (2026-12-08 02:10 PT)
- Hostile audit B (maximally skeptical; every lemma + literature): bc-6a0eb8ed… → `audit_hostile_B.md`.
- Blind reconstruction B, level 1 (`blind_statements_B.md`: E1 = Thm B.3, E2 = Cor B.4, E3 = Cor B.5, E4 = Prop B.10): bc-addc7101… → `blind_reconstruction_B.md`.

## Blind reconstruction B, level 1 (bc-addc7101…, `blind_reconstruction_B.md`), finished 2026-12-08 02:38 PT — recorded by the coordinator
Own proofs. E1 VALID with K = π√6 ≈ 7.70 (better than 27.09 / 24.19): an exact identity from the Euler–Lagrange equation bounds the partial minimizers in L²
uniformly in λ (‖g‖² ≤ 3‖f‖²), so the plain norming function gives b² instead of the paper's b⁴. E2 VALID (K′ = π√6/2 ≈ 3.85, c = ½). E3 VALID for every
C > π√6·β^{−2} (the paper's multi-scale disc-algebra proof with the improved Bregman lemma). E4 VALID (dual norm ≥ (2/n)^{1/2}·√3/2 ≥ β; n equally spaced
directions force ‖F‖_∞ ≥ 1/(√2 sin(π/2n))). Note: the reconstructor could not reproduce 27.09 / 24.19 along the constructor's route (its estimates for that route
are about 21–42) — the hostile audit should check these constants.
Status: blind B passed (exponent 2 confirmed with K = π√6); hostile audit B (bc-6a0eb8ed…) running.

## Hostile audit B (bc-6a0eb8ed…, `audit_hostile_B.md`), finished 2026-12-08 02:45 PT — recorded by the coordinator
No fatal error. VALID: Lemma B.1, Corollary B.2, Lemma B.4, Theorem B.3 (C_*(β) ≤ 27.09β^{−2}), Corollaries B.4, B.5, Proposition B.10. Constants recomputed:
27.0848 (α = ¾), 24.1813 (α ≈ 0.8407), near-rigorous upper bound 27.0850. Adversarial numerics (Szegő kernels, spikes, active cutoff) never violated Lemma B.1
or the Lemma B.4 chain. Document VALID WITH FIXES (none touching Theorem B.3): B.10 should credit Nazarov's Remark 1 and the paper's Prop. 1.7(b); the profile
(1 + x²)^{−α} is Nazarov's L^p functional (credit); §7(c) "at best C ≍ β^{−2}" is heuristic; slips (13.55 vs 13.543; κ undefined; Hessian wording).
Remark B.9: Hypothesis 4.3 is not open — testing the Euler–Lagrange identity against every z^n bounds the minimizers in L² (re-derived from blind B's Lemma L2);
the paper's Remark 9.3 then gives about 30β^{−2}, a second route to exponent 2.
Literature: exponent 2 for H^∞ new as far as we can tell (Nazarov, Bang/Ball, Kislyakov, Gluskin–Meyer–Pajor, Lust-Piquard, Verreault 2025 silent); the exact
order of the real-part form known in substance.

## Coordinator's verdict on the second pass (2026-12-08 02:45 PT)
**VERIFIED (hostile audit B + blind reconstruction B): exponent 2 — C_*(β) ≤ C_*^{Re}(β) ≤ 27.09β^{−2} (24.18β^{−2} optimized)**, Corollary B.4 (non-uniform),
Corollary B.5 (disc algebra), Proposition B.10 (the real-part form is exactly of order β^{−2}; known in substance; credit Nazarov's Remark 1 and the paper's
Prop. 1.7(b)). The blind's sharper constant K = π√6 ≈ 7.70 rests on its Lemma L2, which the hostile auditor re-derived; it may be used in the paper with the
complete proof, flagged for the paper audits. N140 stays SOLVED; the sharp exponent for the modulus form is open in [1, 2]. Next: version 2 of paper/hinf-large/.

