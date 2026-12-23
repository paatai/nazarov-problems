Curated by Paata Ivanisvili

# AUDIT — target `bilipschitz-factorization-2` (N082 / P034-Q2; 22 December 2026, PT)

**Status: VERIFIED (hostile audit and blind reconstruction of level 1). Label of N082 on the sheet and in the index: unchanged (partial). A panel of three readers was asked whether the label is "partial" or "disproved"; Section 3 was written for it.**

*Decision of the panel (22 December 2026, 14:26 PT):* **partial**, by three votes of three (`catalog/recheck/panel_4.md`, `panel_5.md`, `panel_6.md`). Reason: the case in which φ may be chosen after F is open; two of the readers find that the source means this case, the third finds the order of the choices ambiguous. (Added to this record at 21:43 PT.)

The earlier results on N082 (the map of the source is not uniformly Lipschitz, structure of all admissible maps) are in `../bilipschitz-factorization/AUDIT.md` and stay as they are.

## 1. Object

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | cd8b4744883e2f3075f88d6b8fe317ee as audited (frozen 11:41); d11cb8ab495216f50d19f46e11f98de4 with the appended errata E1–E6 (13:37) | Theorems 1–4, Corollary 2 |
| `audit_hostile_A.md` | 62d2790167019edb2bbba6f7dc6804e6 (final 12:14) | hostile audit; code in `code_audit_A/` |
| `blind_statements_A.md` | 1df14bd3e0d90b3129d7b36cda7e047f | Statements A, B, B', C, D |
| `blind_reconstruction_A.md` | 4535619e196115e8f0914d3aeb6c2fda (final 13:12) | own complete proofs of all statements; code in `code_blind_A/` |

Notation: 𝔻 unit disc, ½𝔻 the disc of radius ½. A map h is L-bi-Lipschitz on E if L⁻¹|z₁−z₂| ≤ |h(z₁)−h(z₂)| ≤ L|z₁−z₂| on E. NPS = F. Nazarov, L. Polterovich, M. Sodin, Amer. J. Math. 127 (2005), arXiv:math/0402412.

## 2. Recorded statements

1. **φ fixed before F: no.** [Theorem 2; Statement B] Let q ∈ C^∞(𝔻̄) be real and let φ > 0 be a solution of Δφ + qφ = 0 in 𝔻 that is not constant in ½𝔻. (If q ≢ 0 in ½𝔻, no solution φ > 0 is constant there.) For every L < ∞ there is a real solution F of ΔF + qF = 0 in 𝔻 such that (F/φ)∘h⁻¹ is not harmonic for any L-bi-Lipschitz homeomorphism h of ½𝔻 onto a plane domain. In particular no homeomorphism h of 𝔻 onto a plane domain with F = φ·(U∘h), U harmonic, is L-bi-Lipschitz on ½𝔻. Order: q, φ, L; then F; then h and U are arbitrary.
2. **Finitely many F exclude every φ.** [Corollary 2; Statement B'] Let q ≢ 0 in ½𝔻 and L < ∞. There are finitely many real solutions F₁, …, F_m such that for every positive solution φ in 𝔻 there is an index j for which (F_j/φ)∘h⁻¹ is not harmonic for any L-bi-Lipschitz homeomorphism h of ½𝔻 onto a plane domain.
3. **φ chosen after F: no constant 1 + M‖q‖.** [Theorem 4; Statement C] Let C₀, M < ∞. For every constant q = λ ≠ 0 with |λ| small enough there is a solution F of ΔF + λF = 0 in ℝ² such that for all positive solutions φ with |φ−1| ≤ C₀|λ| in 𝔻 and all factorizations F = φ·(U∘h) in 𝔻 the map h is not (1+M|λ|)-bi-Lipschitz on ½𝔻.
4. **The linear problem.** [Theorem 1; Statement A] There is no constant C such that for every polynomial f and every measurable real ρ with |ρ| ≤ |f| in 𝔻 there is a complex V ∈ W^{1,1}_loc(𝔻) with 4 Re ∂_z(V_z̄ f) = ρ and ‖V_z̄‖_∞ + ‖Re V_z‖_∞ ≤ C. (This was the route to a positive answer in `../nodal-bilipschitz/NOTE.md`, called (LIN) there; it is closed.)
5. **Tool.** [Theorem 3; Statement D] Rough boundaries that force the flux of ∇U through the boundary to be at most the flux of ∇u, up to ε in the mean, for all L-bi-Lipschitz h with u = U∘h.

## 3. What is answered and what is not answered

**The source, NPS Section 7.1, verbatim:** "Recall that the lemma [Lemma 3.4] states that, for any solution F to the Schrödinger equation ΔF + qF = 0 in the disc 𝔻 with small smooth potential q, there exist a harmonic function U: 𝔻 → ℝ, a positive function φ, and a quasi-conformal homeomorphism h of 𝔻 such that F = φ·(U∘h). **It remains unclear to us whether h can be chosen to be C¹-smooth (or Lipschitz) with controlled differential: ‖dh‖, ‖dh⁻¹‖ ≤ C(‖q‖).**"

*Update (22 December 2026, 23:48 PT):* this is version 2 (arXiv:math/0402412v2, p. 30). Version 1 (25 February 2004, p. 31) is more explicit; compared with the PDF at arXiv: "for any solution F to the Schrödinger equation ΔF + qF = 0 in the disc D with smooth small potential q, ‖q‖ ≤ ε, there exist a harmonic function U: D → R, a positive function φ, 0 < C⁻¹(ε) ≤ φ ≤ C(ε), and a quasi-conformal homeomorphism h of D such that F = φ·(U∘h). It remains unclear to us whether h can be chosen to be C¹-smooth with controlled differential: ‖dh‖, ‖dh⁻¹‖ ≤ C(ε)." So the question is (d) below, with two-sided bounds for φ. This was found by two readers of the status panel (`catalog/recheck/panel_5.md`, `panel_6.md`), who asked for it to be added here and on the sheet. It agrees with the decision of the panel (partial). The published version was not available.

**The lemmas of the source.** Lemma 3.3: the equation "admits a positive solution φ with 1 − c₁‖q‖ ≤ φ ≤ 1"; the proof constructs φ from q alone. Lemma 3.4: "Let F be any non-zero solution [...]. Then there exist a K-quasiconformal homeomorphism h: 𝔻 → 𝔻 with h(0) = 0 and a harmonic function U: 𝔻 → ℝ such that F = φ·(U∘h)." Here φ is not chosen again; it is the function of Lemma 3.3.

| Version of the question | Answer |
|---|---|
| (a) φ is given before F, in particular the φ of Lemma 3.3; may h (and U) be chosen with ‖dh‖, ‖dh⁻¹‖ ≤ C(‖q‖)? | **No** (statement 1), for every q ≢ 0 in ½𝔻, however small. Neither for C¹ maps nor for Lipschitz maps, and not even with a constant that depends on q and φ. |
| (b) Is there one φ that works for all F? | **No** (statement 2); for every L finitely many F exclude every φ. |
| (c) φ is a positive solution that may be chosen after F (the restatement on our sheet): is there for every F a pair (φ,h) with a constant C(‖q‖)? | **Not answered.** Missing: for every L one F that excludes all pairs (φ,h), or a construction of good pairs. Only constants 1 + M‖q‖ are excluded (statement 3). |
| (d) φ is any positive function that may be chosen after F (the literal words of the recollection in Section 7.1) | **Not answered.** |
| (e) One-sided bounds: only ‖dh‖ ≤ C or only ‖dh⁻¹‖ ≤ C | **Not answered**, also for φ fixed before F. (For the map constructed in the source the bound for ‖dh‖ fails: earlier result.) |

*Remarks for the decision on the label.*
* For (a): the lemma that the question refers to has φ fixed by q, and the question is whether *h* can be chosen. Then the printed question has the answer no.
* Against: the sentence before the question puts φ after F. Our catalogue (6 December), our sheet and our earlier paper (version (BL) in `paper/bilipschitz-factorization/main.tex`: "The question allows φ and h to depend on F") have read the question in the form (c). In this form it is open.
* (b) does not settle (c): "for every φ there is a bad F in a finite list" is weaker than "one F is bad for every φ". The proof does not extend; the reason is described in Section 10 of `constructor_A.md` (an explanation, not a theorem).
* From ‖dh‖, ‖dh⁻¹‖ ≤ C on 𝔻 it follows that h is 2C-bi-Lipschitz on ½𝔻 (checked by the auditor); so statement 1 applies to the bounds of the source.

## 4. Checks

| Check | Time (PT) | Result |
|---|---|---|
| Hostile audit A | 11:43–12:14 | Theorems 1–4 and Corollary 2 VALID, no gap; one required fix (F1: "φ fixed before F"), five clarifications |
| Blind reconstruction A, level 1 | 11:44–13:12 | A, "Consequently" in A, B, B', C, D all VALID, own complete proofs, no correction of the statements; the hints were not opened |
| Third reading, when recording | 13:34–13:45 | blind report read completely; its Lemmas 1–4, Proposition 2, (6.1), (6.2) and the fixed point equation recomputed; no gap |

The auditor and the recorder are the same reader; the blind reader worked independently of the constructor and of the auditor. Disclosed by the blind reader: the target folder was listed once (names and sizes only); no forbidden file was opened; the time limit of level 1 was noticed late.

**The two proofs are different.**
* *Common:* if u = F/φ = U∘h, then the flux of ∇U through a closed curve is 0, and that of ∇u through ∂G is −2∫_G ∇log φ·∇u ≠ 0. So it is enough to construct a domain G and u such that no L-bi-Lipschitz h can change the flux by a fixed proportion. In a half plane model ∂G is given by a conformal map with φ' = e^b, b of small Bloch norm but large, and ∇u by F₀e^g. Solutions in G are approximated by solutions in 𝔻 (Lax–Malgrange).
* *Constructor:* the least change of flux that can be forced is a subharmonic, homogeneous function 𝒩(F₀); where it is positive and twice differentiable, a structure built from a Riesz product makes it smaller; so 𝒩 ≡ 0. Tools: relative entropy, the Hilbert transform after a change of variable with n ≈ 40a⁻² scales.
* *Blind reader:* one explicit structure. A lacunary walk is stopped where u is almost constant along the boundary (arg F close to ±π/2), and b = −iMg with a large M (with a correction term). The angle of ∇U is a harmonic function that agrees there with the angle of ∇u, and Re b is bounded by −log|∇U| + C. The maximum principle gives the bound C/M + small for the change of the mean angle. This proof is shorter; I recommend it as the basis of a paper.
* *Linear problem:* constructor: Green's function of a domain whose conformal map is built from a Riesz product, gain c/a; blind reader: ψ = Re(1/F), Θ = −Im φ⁻¹/(2M), an exact identity for b = −iMg, on four rough sides of a square; arbitrary gain.

**Numerical evidence** (no proof uses it): the identity of Theorem 1 in the image domain (error 5·10⁻⁵, terms up to 18); the first-order formula for the density p in Section 8.6 (nonlinear boundary problem, three cases); Lemma 5 for three layers; the bound 2y|b'| < ½ for composed structures; the identity of the blind reader (relative error 3·10⁻⁵).

## 5. Fixes

| Fix | Content | State |
|---|---|---|
| F1 (required) | "φ fixed before F" in the first sentence; name the versions that stay open | errata E1; sheet; index text |
| F2 | 8.5: the constant in (10) is uniform in α, β | errata E2 |
| F3 | Section 9: order of the choices | errata E3 |
| F4 | 8.2: absolute continuity on the boundary | errata E4 |
| F5 | class of V in (LIN) | errata E5; sheet |
| F6 | references, sentence on novelty | errata E6; sheet |

## 6. Known and new

* **Known:** the factorization (Alessandrini–Magnanini 1994; NPS); Riesz products, conformal maps with log φ' of small Bloch norm, Becker's criterion, the theorem of Lax and Malgrange, the rigidity theorem of Friesecke, James and Müller. K. Le Balc'h and D. A. Souza, Anal. PDE 19 (2026), 1061–1106, Lemma 3.3: a map of this type is bi-Lipschitz with constant 32 at distances ≥ ε, if (K−1)log(2/ε) is small (Mori's theorem). This does not contradict statement 1, which concerns small distances.
* **New as far as we can tell:** statements 1–5. Searches of 22 December 2026 (auditor: 52 works citing NPS in OpenAlex, mostly by title, and five web searches; blind reader: two web searches). They are not exhaustive.

## 7. What remains open

1. Version (c): for every L one solution F such that no pair (φ,h), φ > 0 a solution, h L-bi-Lipschitz on ½𝔻, satisfies F = φ·(U∘h); or a proof that good pairs exist. No expectation is recorded.
2. Version (e), also with φ fixed; version (d).
3. A quantitative form of statement 1 (how large F must be for a given L). Both proofs use compactness.

No consequence for N081 (settled in another way).

## 8. Not recorded

* The heuristic statement with 1/log(1/τ₀) in Sections 10 and 14 of `constructor_A.md`, and the explanation at the end of its Section 10 (read, not a theorem).
* The remarks of the auditor in Section 6 of his report (explicit responses; a heuristic with Brownian motion).

Recorded 22 December 2026, 13:45 PT, by the auditor: errata in `constructor_A.md`, sheet N082, `catalog/openness/C2_nodal.md`, entries for `catalog/recheck/LOG.md` and `PROGRESS.md`, index entry (text only, label unchanged).
