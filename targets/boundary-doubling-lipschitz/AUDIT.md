# AUDIT — boundary-doubling-lipschitz (P132-Q1 / N099)

**Update, 22 December 2026: the question is answered. The index can be unbounded for every d ≥ 3, already in C¹ domains with arbitrarily small Lipschitz constant (sheet N099; `../lipschitz-cone-nodal-count/AUDIT.md`). For d ≥ 3 there is also no quantitative bound. The text below, with its words STILL OPEN, PARTIAL and [open], shows the state of 8 and 9 December 2026.**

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

## Second pass (constructor B, finished 2026-12-08 15:11 PT; `constructor_B.md`, md5 b036598258fc2d1542795346d85337d3)
Prompted by paper audit 1 of `paper/boundary-doubling-cones/` (fix R3: the heuristic that the proof of Prop 4.3 cannot reach Problem 2 = ML1 is false).
Claims: **Theorem F** (ML1 = Problem 2, positive answer): T = {y_d > g(y′)} with g positively homogeneous and L-Lipschitz (any orthonormal frame),
Θ(0) = 0, Lip(Θ − id) ≤ β ≤ β_0(L) = 1/(68(1+L²)), D ∩ B(0,17ρ) = Θ(T) ∩ B(0,17ρ), u harmonic in D vanishing on ∂D ∩ B(0,17ρ) ⇒ N_u(0,ρ) ≤
(1 + 34(1+L²)β)N_u(0,2ρ); constants depend only on L (not on d; no compactness of the cone family). New ingredient: the one-sided Euler defect bound
|F − y′·∇F| ≤ 2.1(1+L²)β|y′| for perturbed cones, up to the vertex. **Theorem F′** (Euler-defect form; mechanism known in substance: LMNN Lemma 4,
Zhu–Zhuge Prop 3.1, Felli–Ferrero). Pointwise **Cor. F.1** (Dini sequence of conical approximations ⇒ bounded N_h(p,·), factor exp(49(1+L²)∫β dt/t)),
**Cor. F.2** (Dini one-sided Euler defect suffices), **Example F.3** (twisting cones). **Theorem G**: S(h) < ∞ for stratified uniformly Dini-conical
domains (with a compactness Lemma K uniform over L-Lipschitz epigraphs); examples G.1 (the paper's Theorem A), G.2 (twisting cones with Dini rate),
G.3 (curved perturbations of polyhedral cones, any d, L; modulo Hoffman's classical error bound), G.4 (cones in ℝ³ over curvilinear polygons with
C^{1,Dini} sides), G.5 [sketch]. Constructor A's star-shapedness heuristic [failed]: paper audit 1 is right. Novelty claimed: F, F.2 and G (m ≥ 1) new as
far as we can tell (modest); F′ and G (m = 0) known in substance. Open: general Lipschitz/C¹ domains in d ≥ 3; ML2 (log-spirals); quantitative version.
Launched 15:13 PT: hostile audit B (bc-408dbafc…, `audit_hostile_B.md`) and blind reconstruction B, level 1 (bc-b239ae13…, `blind_reconstruction_B.md`;
blind to constructor B and to paper audit 1's fix R3).
- Blind reconstruction B, level 1 (bc-b239ae13…, `blind_reconstruction_B.md`), finished 15:42 PT: H1, H2, H3 all **VALID** with complete proofs. H1:
  β_0(L) = 1/(100√(1+L²)), C(L) = 41√(1+L²), independent of d; Θ(T) is an epigraph {x_d > F} whose Euler defect F − x′·∇F (zero for homogeneous g) is at
  most 2.051√(1+L²)β|x|, so the domain is star-shaped about the point at height a = 5c_*β and the Kukavica–Nyström argument of Prop 4.3 applies.
  H2: sup_{r ≤ 2^{−j_0}} N_h(p,r) ≤ 2e^{CΣ_{j≥j_0}β_j} N_h(p, 2^{1−j_0}). H3 (qualitative bounds): domains that near each boundary point are C^{1,Dini}
  images of polyhedral Lipschitz graph cones (including g + ψ), and exact cones with curved-polyhedral links (including ℝ³ cones over curvilinear
  polygons); uniformity from H1 at images of spine points, change of centre, compactness over the family of maps, and induction on the number of
  hyperplanes.
- Hostile audit B (bc-408dbafc…, `audit_hostile_B.md`, md5 2815dd4a…), finished 15:48 PT: overall **VALID WITH FIXES**, nothing INVALID; independent
  checks 0 failures. VALID: §1, Lemmas B.1–B.4, Theorem F′, **Theorem F** (constants 2.1(1+L²), 34, 68 confirmed; 68 is the smallest integer this proof
  allows; an adversarial perturbation reaches 98–99.96% of Lemma B.2's constant, so the (1+L²) factor is sharp for this route), Cor F.1 (49), Example F.3,
  Lemma K, **Theorem G** (strata transitions and uniformity in the point), G.1–G.3 and G0 (Hoffman's bound used correctly, constants uniform). VALID WITH
  FIXES: Cor F.2 (the fixed-frame "in particular" does not follow since 1/8 > 4/33; "F.2 implies F.1" needs β ≤ 1/(69.2(1+L²)); "strictly more general"
  rests on the sketch Remark F.4), G.4 (c₁ never specified), scope claims (need d ≥ 3 — the paper's Theorem C covers d = 2 — φ not linear, nonconvex
  profiles). G.5 and Remark F.4 remain sketches. Novelty: F′ and G with m = 0 known in substance; F new as far as we can tell (elementary); G with m ≥ 1
  (G.2–G.4) new as far as we can tell but modest (Cai–Zhuge anticipated this kind of extension); Cor F.2 KNOWN IN SUBSTANCE (the pointwise reading of
  Zhu–Zhuge Lemmas 3.3–3.4 with their Remark 3.6), against the constructor's claim.

## Coordinator's verdict, second pass (15:48 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Theorem F** — Problem 2 (conical almost monotonicity) of the paper has a positive answer:
N_u(0,ρ) ≤ (1 + 34(1+L²)β)N_u(0,2ρ) for Lip(Θ − id) ≤ β ≤ 1/(68(1+L²)), constants depending only on L (the blind reconstruction obtained
β_0 = 1/(100√(1+L²)), C = 41√(1+L²) independently); **Corollary F.1** (pointwise iteration: a Dini sequence of conical approximations gives bounded
N_h(p,·)); **Theorem G** (S(h) < ∞ for stratified uniformly Dini-conical Lipschitz domains) with examples G.2 (twisting cones with Dini rate), G.3
(C^{1,Dini} perturbations of polyhedral cones, any d, L), G.4 (cones in ℝ³ over curvilinear polygons with C^{1,Dini} sides; c₁ to be specified).
Fixes: the seven of the hostile audit. Credit: Theorem F′ (the shifted-centre monotonicity) and Cor F.2 known in substance (LMNN Lemma 4; Zhu–Zhuge);
F new (elementary); G with m ≥ 1 new but modest. Constructor A's star-shapedness heuristic was wrong. **N099 stays PARTIAL (stronger):** general
Lipschitz and C¹ domains in d ≥ 3, ML2 (log-spiral cones) and the quantitative version remain open. Paper: version 2 of `paper/boundary-doubling-cones/`.

## Third pass (constructor C, finished 2026-12-09 12:00 PT; `constructor_C.md`, 661 lines)
Target: Problem 3 (`prob:ML2`, self-similar vertices) of the final paper, log-spiral case. Mechanism: exact Mellin–Floquet analysis along the spiral group;
in spiral coordinates y = e^t R_(βt) ω a harmonic h vanishing on ∂T becomes w = e^(t/2) h, solving (∂_t − βJ)² w = Bw, B = −Δ_(S²) + 1/4, governed by the
quadratic pencil L(μ) = (μ − βJ)² − B. Claims: Thm S (spectrum in the double sector |Im μ| ≤ |β| m_X |Re μ|, |Re μ| ≥ γ₁, resolvent bounds); Thm X
(expansion at the vertex); Thm D (dichotomy: bounded doubling index, with explicit asymptotics, unless infinite-order vanishing); Thm U + Cor. U.1
(|β| m_X < 1 excludes infinite-order vanishing; S(h) < ∞ at log-spiral vertices, any ψ ∈ C², any Lipschitz constant); Thm U′ + Props. 4.6–4.7 + Cor. 4.8
(gauge form, its limit, strict improvement when (min ψ)₊ < (max ψ)₊); Cor. 4.9 (computer-assisted: ψ = 0.3 + 0.5 cos 2x, |β| ≤ 1.15); Prop. P (exact modes
with periodic, non-monotone doubling index); §8 C¹ class (non-rotating models only; spirals heuristic).
- Hostile audit C (bc-733be642…, `audit_hostile_C.md`), finished 2026-12-09 12:34 PT: **VALID WITH FIXES**, no fatal or serious finding; nine minor
  (the §0 restatements of Theorems X and D; Cor. 4.9's covering argument and rounding notes; the Lemma 5.1 regularity citation; §8(a) must cite the
  paper's Theorem E and `cor:iterE`; the Agmon–Nirenberg precedent uncited). Cor. 4.9's certificate reruns identically and was independently
  re-certified (sup τ_g ≤ 0.981 < 1). Novelty: the proofs of Theorems X and U are KNOWN IN SUBSTANCE (Agmon–Nirenberg 1963, Kondrat'ev, Keldysh); as
  statements, Theorems S, D, U, U′, Cors. U.1, 4.8, 4.9 and Props. 4.6, 4.7, P are NEW AS FAR AS WE CAN TELL.
- Blind reconstruction C, level 1 (bc-7632a64a…, `blind_reconstruction_C.md`), finished 2026-12-09 12:59 PT, from `blind_statements_C.md`: R1, R2, R3,
  R4(a)–(c), R6 **proved**; in R3 the angle condition enters only through Phragmén–Lindelöf applied to the resolvent (order ≤ 2) in a sector of half-angle
  below π/4. R5 proved by an independent computer check (one gauge, tan θ ≈ 0.968 for all β ∈ [0.99, 1.15], 1.15M boxes, no failure) in double precision
  with rounding allowances (not interval arithmetic). Minor discrepancies: the limit in R2(i) is a log-ratio of trigonometric polynomials, not a finite
  trigonometric sum; R6 at ν = 0 needs Re φ ≢ 0.

## Coordinator's verdict, third pass (2026-12-09 13:01 PT)
**VERIFIED (hostile audit + blind reconstruction, level 1):** **Theorems S, X, D** — at a log-spiral (spiral-invariant) vertex the pencil spectrum lies in a
double sector of half-angle θ_* = arctan(|β| m_X) with explicit resolvent bounds, solutions have a Mellin–Floquet expansion, and the doubling index is
bounded unless h vanishes to infinite order (so Problem 3 for log-spiral cones is equivalent to strong unique continuation at the vertex; state the
limit of N_h as a log-ratio of trigonometric polynomials); **Theorem U and Corollary U.1** — if |β| m_X < 1, i.e. |β| < (1 + ((min ψ)₊)²)^(1/2) for the cones
of `prop:D`, then S(h) < ∞ (any ψ ∈ C², any Lipschitz constant): **Problem 3 is answered positively for moderately twisted log-spiral cones**;
**Theorem U′, Props. 4.6–4.7, Cor. 4.8** — the gauge form, its limit |β| < (1 + ((max ψ)₊)²)^(1/2), and a strict improvement whenever (min ψ)₊ < (max ψ)₊;
**Corollary 4.9** — for ψ = 0.3 + 0.5 cos 2x, every |β| ≤ 1.15 (interval-arithmetic certificate, independently re-certified by the hostile; the blind's
double-precision check agrees); **Proposition P** — exact modes whose doubling index is periodic and not eventually monotone (add Re φ ≢ 0 at ν = 0).
Credit: the methods (Agmon–Nirenberg, Kondrat'ev, Keldysh, Phragmén–Lindelöf with regularized determinants) are known in substance; the statements are new
as far as we can tell. Apply the hostile's nine minor fixes. **N099 stays PARTIAL (stronger):** general Lipschitz and C¹ domains in d ≥ 3, log-spiral
vertices with large twist (missing Lemma M: no super-exponentially decaying solutions on a half-cylinder when no gauge has θ_g < π/4), log-periodic vertices
and the quantitative version remain open. Paper: version 3 of `paper/boundary-doubling-cones/`.

