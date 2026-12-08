# AUDIT — boundary-doubling-lipschitz (P132-Q1 / N099)

Question (LMNN, GAFA 31 (2021)): for h harmonic in Ω, continuous up to the boundary, vanishing on a Lipschitz graph portion ∂Ω ∩ B, is the
doubling index N_h(x_0, r) = log(H_h(x_0, 2r)/H_h(x_0, r)) bounded uniformly for x_0 ∈ ∂Ω ∩ ¼B and 0 < r < R/16? STILL OPEN for d ≥ 3.

## Claims under audit (constructor A, finished 2026-12-08 11:19 PT; `constructor_A.md`, md5 b2ed59bd3e00b20650e399dd6b5685fc, commit a072d88)
Lemmas 1.1–1.3 (continuity, localization, change of centre); Theorem A (d = 2, any Lipschitz constant L); Theorem B and Corollary B.1 (exact cones:
log-convexity of H_h(0, e^t), vertex monotonicity); Theorem C with Lemmas C.1–C.3 and Proposition C.4 (polyhedral Lipschitz graphs, any d, any L);
Lemma D.1 (LMNN Lemma 4 at one scale, N(ρ) ≤ (1 + 84τ)N(2ρ)) and Corollaries D.2–D.4 (iteration; uniformly Dini-flat boundaries; explicit growth for
C¹ moduli); Definition (DF), Proposition E.1, Theorem E (Lipschitz graph cones with Dini-flat lateral boundary), Proposition E.2 (log-spiral cones in
d = 3 reduce to the vertex), Lemma G (flattening; sketched). Open: ML1 (conical almost-monotonicity), ML2 (self-similar vertices).

## Launched (2026-12-08 11:22 PT)
- Hostile audit (all claims, cited facts, literature): bc-1d4886b5… → `audit_hostile.md` (+ `code_hostile/`).
- Blind reconstruction, level 1 (H1 = Theorem A, H2 = Theorem B, H3 = Theorem C, H4 = Lemma D.1 + Dini consequence, H5 = Theorem E):
  bc-53753834… → `blind_reconstruction.md` (+ `code_blind/`).

## Hostile audit (bc-1d4886b5…, `audit_hostile.md`), finished 2026-12-08 12:00 PT — recorded by the coordinator
No fatal error. VALID: Lemmas 1.1–1.3, Theorem A, Theorem C, Lemma D.1 (the constant 84 holds; the method's sharp value is 73.64), Corollary D.2,
Proposition E.1. VALID WITH FIXES (all minor): Theorem B / Corollary B.1 (one wording fix); Corollaries D.3, D.4 (measurability of τ̄); Theorem E (the
last line sets δ_p = 0 at spine points; fix as specified in the audit); Proposition E.2 (at the vertex, rescale by Λ_λ and use sup_t N_h(0, t)). Lemma G
is standard but the sketch was insufficient; the auditor supplies a full proof, so the examples of (DF) and Proposition E.2 are not conditional.
Novelty: Theorem C KNOWN in substance — Y. Cai, J. Zhuge, "The sharp estimate of nodal sets for Dirichlet Laplace eigenfunctions in polytopes",
arXiv:2403.00279 (2024; to appear in Math. Res. Lett.), Lemma 4.1 (quantitative bound for polytopes, any Lipschitz constant). Theorem B classical
(separation of variables; Kriventsov–Li). Lemma D.1 is LMNN Lemma 4 with the constant tracked. "Uniformly Dini-flat" is equivalent to C^{1,Dini} for
Lipschitz graphs (proved in the audit), so Corollary D.3 recovers Adolfsson–Escauriaza 1997 / Kukavica–Nyström 1998, and D.4 adds explicit constants
only. Theorem A new as far as we can tell but folklore-level (standard conformal method; cf. the conformal method of Vita, Bull. LMS 58 (2026)).
Theorem E, Proposition E.1 and Proposition E.2 new as far as we can tell, elementary.

## Blind reconstruction, level 1 (bc-53753834…, `blind_reconstruction.md`), finished 2026-12-08 12:08 PT — recorded by the coordinator
All five statements **VALID** with complete independent proofs: H1 (reflection across the graph gives a quasiconformal, hence quasisymmetric,
extension of the Riemann map; odd reflection and interior monotonicity); H2 (Caccioppoli up to the boundary; expansion in Dirichlet eigenfunctions
of Σ; H(0, r) = Σ c_k r^{μ_k} is log-convex by Hölder); H3 (local polyhedral cones, induction on the number of hyperplanes, H2 on the spine, a soft
compactness lemma at transition scales); H4 (star-shapedness about p + a(τ)ρe_d, Kukavica–Nyström convexity, the source's smoothing argument; constant
C = 32 with this centring, 80.28 when centred at height 17τρ, so the claimed 84 holds; the Dini consequence does not need τ̄ monotone); H5 (H2 on the
spine, H4 iterated off it, the same compactness lemma in between). Proposition E.2 was not part of the blind list.

## Coordinator's verdict (2026-12-08 12:12 PT)
**VERIFIED (hostile audit + blind reconstruction):** Theorem A (d = 2, every Lipschitz constant), Theorem B, Theorem C, Lemma D.1 with the Dini
consequence (Corollaries D.2–D.4 with the measurability fix), Theorem E with Proposition E.1 (Lipschitz graph cones whose lateral boundary is
Dini-flat at scales comparable to the distance to the spine — any d, any L; e.g. circular cones of every aperture and their complements, and their
products with ℝ^m). **Hostile only:** Proposition E.2 (log-spiral cones in d = 3: S(h) < ∞ iff the doubling index is bounded at the vertex), with
the fixes above and Lemma G as proved in the audit; it needs an independent check (paper audits) before it is stated as proved.
Credit: Theorem C is known in substance (Cai–Zhuge, Lemma 4.1); Theorem B classical; Lemma D.1 = LMNN Lemma 4; D.3 = the C^{1,Dini} case
(Adolfsson–Escauriaza, Kukavica–Nyström); new as far as we can tell: Theorem E (elementary), Proposition E.2 (elementary), the explicit growth bounds
of D.4, and Theorem A as written (folklore-level).
**N099 PARTIAL (modest).** The question remains open for general Lipschitz, even C¹, boundaries in d ≥ 3; the smallest missing lemma is ML1
(conical almost-monotonicity, N(ρ) ≤ (1 + Cβ)N(2ρ) for (1+β)-bi-Lipschitz perturbations of cones); ML2 (self-similar vertices) also open.
Catalogue: the polytope result of Cai–Zhuge is added to the known results of P132-Q1 (`catalog/openness/C2_nodal.md`).
