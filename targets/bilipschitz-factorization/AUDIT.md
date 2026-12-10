# AUDIT — bilipschitz-factorization (P034-Q2 / N082)

Question (Nazarov–Polterovich–Sodin (NPS), Amer. J. Math. 127 (2005)): for ΔF + qF = 0 in the disc with ‖q‖ small, can the factorization
F = φ·(U∘h) (U harmonic, φ > 0 a solution, h a homeomorphism) be chosen with h bi-Lipschitz (or C¹) with constants depending only on ‖q‖? NPS
obtain a K-quasiconformal h with K ≤ 1 + c‖q‖. STILL OPEN. Interpretation fixed in NOTE §2: (Q2-int) bi-Lipschitz on ½D; variants (Q2-glob),
(Q2-NPS), (Q2-C¹), (Q2-weak).

## Claims under audit (constructor A, finished 2026-12-08 11:48 PT; `constructor_A.md`, md5 8aac2c0ff06299c61d2ae9a23db10fd4, commit 0b78445)
Lemma 1.1 and Theorem 1 (structure of all admissible factorizations: μ_h = κ·conj(u_z)/u_z with κ = (1−c)/(1+c̄), |1−c| ≤ k|1+c|,
Re ∂_z(c·conj(u_z)) = 0); Corollary 1.3; Lemma 2.1, Proposition 2.2, Corollary 2.3 (differentiable admissible maps are conformal at critical points of
order ≥ 2; the NPS map is not C¹ there when φ ≠ 1); Theorem 3 (one critical point of order k: an explicit (1+|b|)/(1−|b|)-bi-Lipschitz map, uniform
in k); Proposition 3.4 (plane waves); Theorem 4, Corollary 4.2, Proposition 4.3 (residue formula for the Beurling transform of conj(G)/G; for the
ring with a gap Bν_N(1) = 1 − H_N); Theorem 5 (constant amplitude: no uniform bi-Lipschitz bound); Corollary 5.1 ((Q2-NPS) is false: the NPS map is
not uniformly bi-Lipschitz, already for q ≡ λ); numerics (§6). Open: (Q2-int) with another amplitude choice.

## Launched (2026-12-08 11:50 PT)
- Hostile audit (all claims, cited facts F1–F8, literature): bc-ff80436a… → `audit_hostile.md` (+ `code_hostile/`).
- Blind reconstruction, level 1 (H1 forced phase, H2 = Theorem 3, H3 = Proposition 3.4, H4 = Proposition 4.3(b), H5 = Corollary 5.1):
  bc-cd64635e… → `blind_reconstruction.md` (+ `code_blind/`).

## Blind reconstruction, level 1 (bc-cd64635e…, `blind_reconstruction.md`), finished 2026-12-08 12:12 PT — recorded by the coordinator
All five statements **VALID** with independent proofs. H1 as phrased in the task is nearly a tautology (define κ := μ_h·u_z/conj(u_z) where
u_z ≠ 0, a full-measure set since the critical points of u are isolated) and needs the hypothesis F ≠ cφ; with κ required to be real it is false
(the shear h = x + i(y + ε sin x) with F = x, φ = 1). The substantive content of Theorem 1 (the constraint on c) was left to the hostile audit.
H2: h^n = z^n + b z̄^n gives h_z = (z/h)^k, h_z̄ = b(z̄/h)^k, |h|^n between (1 ∓ |b|)|z|^n, angle strictly increasing. H3: the explicit solution
h = z + λ⁻¹Log(1 + b(λ/λ̄)e^{−2i Im λz}), a proper local diffeomorphism. H4: Stokes and residues; roots-of-unity sums give 1 − H_N and
1/N − 1/(N−1); quadrature on two discs agrees. H5: a soft argument independent of H4 — blow-up at a point where φ ≠ 1 with explicit Bessel-type
solutions reduces a uniform bound to maps with polynomial phases, and Runge polynomials tending to 1/(1 − w) force the radial stretch, which is not
bi-Lipschitz (non-quantitative).

## Hostile audit (bc-ff80436a…, `audit_hostile.md`, md5 974f7deb…), finished 2026-12-08 12:33 PT — recorded by the coordinator
No fatal error. VALID: Lemma 1.1, Theorem 1, Lemma 2.1, Proposition 2.2, Theorem 3, Proposition 3.4, Theorem 4, Corollary 4.2, Proposition 4.3
(Bν_N(1) = 1 − H_N recomputed to 60 digits for N ≤ 64), F1–F6, F8, Theorem 5. VALID WITH FIXES: Corollary 2.3 (state that a suitable F exists);
F7 (the holomorphy holds into L², not into a fixed L^p; the "short sketch" needs a localization argument, written out and checked numerically in the
audit); Corollary 5.1 (φ must be bounded above and below, not "any positive solution"). Remark 4.4's distortion exponent N^{2β/(1−β)} is wrong
(numerics give about N^β); no result depends on it. NOTE's claim that (Q2-int) removes the √(log log λ) loss is correct, and only a one-sided bound
J_h ≤ C on ½D is used, i.e. (Q2-Lip) suffices. Corollary 5.1 does not rule out (Q2-Lip) for the NPS map; the smallest missing lemma is a lower bound
on the local scale factor λ_δ of the blow-ups (audit, lines 263–280). Novelty (54 citing works, about 30 arXiv queries, 7 web searches): Lemma 1.1,
Theorem 3 (local Teichmüller map) and Proposition 3.4 known in substance; Theorem 1's parametrization, Theorem 4, Proposition 4.3, Theorem 5 and
Corollary 5.1 NEW AS FAR AS WE CAN TELL; Corollary 2.3 new but elementary (its Teichmüller analogue is known).

## Coordinator's verdict (2026-12-08 12:38 PT)
**VERIFIED (hostile audit + blind reconstruction):** Theorem 1 (structure of all admissible factorizations; forced phase, free amplitude) with
Lemma 1.1; Theorem 3 and Proposition 3.4 (exact uniformly bi-Lipschitz models; known in substance); Proposition 4.3 (ring with a gap; with
Theorem 4, the residue formula); **Corollary 5.1** (with φ bounded above and below): the factorization map constructed by NPS is not uniformly
bi-Lipschitz on ½D, already for constant q ≡ λ ≠ 0 small — so no bound C(‖q‖) holds for that map. **Hostile only:** Corollary 2.3 (the NPS map is
not C¹ at critical points where φ ≠ 1; with the fix), Theorem 5 (constant amplitude: no uniform bi-Lipschitz bound; the blind proved Corollary 5.1
by a different, soft route), Corollary 4.2.
**N082 PARTIAL (modest).** The question (Q2-int) — whether some admissible h is uniformly bi-Lipschitz — remains open; so does the one-sided
version (Q2-Lip) for the NPS map, which would already remove the √(log log λ) loss (smallest missing lemma: a lower bound on the local scale factor
of the blow-ups, `audit_hostile.md` lines 263–280).

## Second pass (constructor B, finished 2026-12-10 04:42 PT; `constructor_B.md`, 436 lines, md5 0fbb4f2b8d979fe3ad4f333bf07a62b2) — UNAUDITED
Claims: **Theorem 1** (the local scale factor λ_δ ≥ c₀ > 0 for every N ≥ 1, every α and δ < δ₀, with no bound on |Dh_δ|; c₀, δ₀ explicit in λ, k_φ, s and
max|∇φ|/φ near z*; any φ bounded above and below); Lemma M (radial modulus estimate), **Lemma C** (Beltrami coefficient near z* = model + O(δ/r + r), constant
independent of N), Proposition P (Dini comparison with the model map of Prop. E(a)); **Theorem 2 / Corollary 3** (Remark rem:missing written out with Hurwitz's
theorem: for every L there are N, α, δ_i → 0 with |Dh_{δ_i}| ≤ L failing; **Problem prob:lip answered negatively for the NPS map**). Numerics: Lemma C ratio ≤ 0.7
for N ≤ 1000; FFT analogue of λ_δ flat in scale and in N ≤ 128. Open: (Lip), (BL), (C¹) themselves (other φ, amplitudes).

## Launched (2026-12-10 04:50 PT)
- Hostile audit B (bc-1bc155b6…) → `audit_hostile_B.md` (code in `code_hostile_B/`).
- Blind reconstruction B, level 1 (`blind_statements_B.md`: R1 lower bound for λ_δ, R2 Beltrami coefficient uniformly in N, R3 prob:lip negative for the NPS
  map; bc-549785ab…) → `blind_reconstruction_B.md` (code in `code_blind_B/`).

## Hostile audit B (bc-1bc155b6…, `audit_hostile_B.md`), finished 2026-12-10 05:12 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal, serious or moderate finding; one minor fix.** Lemma C VALID (uniformity in N genuine: j|p_j| = 1 makes the lower-order terms a
geometric series in δ/r, bounded for every N; independent 80-digit test, N ≤ 2000, no growth). Lemma M VALID (KNOWN: Belinskiĭ's modulus inequality). Proposition P
VALID (Dini sum over dyadic scales bounded independently of δ; Mori's theorem within its hypotheses; method known). **Theorem 1 VALID** (no derivative bound used).
**Theorem 2 VALID** (lemmas of [P] within their hypotheses; the Hurwitz step works). **Corollary 3 VALID WITH FIXES** ('(S) holds' needs inf φ > 0: impose c₁|λ| < 1).
Scope correct (only the NPS map is ruled out; (Lip), (BL), (C¹) stay open). Numerics: §6 reruns reproduce; a true-coefficient check agrees; wording: the N^{±cβ}
factor is numerical, not from Theorem C. Novelty: Lemma C, Theorem 1, Theorem 2, Corollary 3 NEW AS FAR AS WE CAN TELL (none of the 54 works citing NPS 2005
addresses the question). Awaiting blind B before the verdict.

## Blind reconstruction B (bc-549785ab…, `blind_reconstruction_B.md`), finished 2026-12-10 05:27 PT — recorded by the coordinator
**R1, R2, R3 all PROVED at level 1; no discrepancy; no error in the lemmas of [P] used.** R1 (λ_δ ≥ c₀): composition of h_δ with the inverse of the Proposition
E(a) model map (n = N, b = m(z*)e^{−2iα}); the composite's dilatation is O(δ/|ζ| + |ζ|), summable over scales; a length–area bound and Mori's theorem; neither
φ(z*) ≠ 1 nor a derivative bound needed. R3 (given R1), slightly stronger: for N ≥ N₀(L) some α breaks |Dh_δ| ≤ L for all small δ; Remark rem:missing made rigorous,
with two steps it asserts without proof supplied via Teichmüller's ring theorem (injectivity of the blow-up limit; dist(0, ∂H̃(D(0,4))) ≥ c); uses Lemmas blowup(a),
limits, holo(b,c), distortion, Theorem C. R2 (Beltrami coefficient near z*, uniform in N) via Lemma helmholtz, C₁ = 2, r₁ = min(s/2, 2/√|λ|), constant
max(8, 36√|λ| + 33Λ_φ). Numerics: R2 error ratio < 0.98 for N ≤ 128; scale factor in [1.03, 2.23] for N ≤ 64.

## Coordinator's verdict, second pass (2026-12-10 05:30 PT)
**VERIFIED (hostile audit B: VALID WITH FIXES; blind reconstruction B, level 1: R1–R3 proved).** Verified: **Theorem 1 (the local scale factor of the NPS map is
bounded below, λ_δ ≥ c₀ > 0, uniformly in N, α and small δ, with no derivative bound)**; Lemma C (Beltrami coefficient near z* uniform in N); **Theorem 2 /
Corollary 3: for every L there are N, α (for all small δ, by the blind's stronger form) with |Dh_δ| ≤ L failing — Problem prob:lip has a negative answer for the
NPS map; the one-sided Lipschitz bound (Q2-Lip) fails for the NPS construction**. Fixes: Corollary 3 needs c₁|λ| < 1 (inf φ > 0); the N^{±cβ} factor is numerical.
Novelty: Lemma C, Theorems 1–2, Corollary 3 NEW AS FAR AS WE CAN TELL; Lemma M KNOWN (Belinskiĭ); Proposition P's method known. **N082 stays PARTIAL (stronger).**
Open: (Q2-int) — whether some other admissible map (another amplitude) is uniformly bi-Lipschitz — and (Lip), (BL), (C¹) in general. Paper version 2 writer launched.

## Third pass (constructor C, finished 2026-12-10 06:42 PT; `constructor_C.md`, md5 bedf669a098cf85037f13ea10e7b2bb3) — UNAUDITED; no audit commissioned
Target: (Q2-int), starting from the test case S8 (q = λ, rescaled rings with a gap at many points and scales). **Not settled**: no obstruction found for S8, no
uniform bound proved. Claimed [proved]: Props 1–2 (every admissible amplitude is c = φ² − i∇ρ/∇u for one real ρ = ṽ − v; Re c − φ² = ∂_⊥ρ/|∇u|, Im c = −∂_∥ρ/|∇u|;
K ≤ 1 + C‖q‖ iff ρ is O(‖q‖)-Lipschitz for the flat metric |∇u||dz|); Prop 3 (real amplitudes ⟺ ρ = G(v); contains the NPS map and the single-point fix); Prop 4
(exact pole model μ = κ(|z|)z/z̄, h = z e^{τ(log|z|)}: bi-Lipschitz iff the log-scale integral of (1 − Re c)/Re c stays bounded; for imaginary κ the first-order
Beurling sums vanish but h is not bi-Lipschitz, so a first-order criterion is false); Prop 5 (flux identity and jump budget); Prop 6 (lower bound on image moduli via
the tangential dilatation; the one-sided target |Dh| ≤ L ⟺ uniform lower bounds on these moduli; criteria testing only round circles hold only for conformal maps).
[heuristic] first-order cancellation in every S8 configuration built; the negative direction failed (required jumps proportional to jumps of v). Missing lemma (ML):
a multiscale choice of ρ with |∇ρ| ≤ C‖q‖|∇u| giving mod h(A(z₀; r, ¼)) ≥ log(1/(4r)) − M.
Coordinator's decision (2026-12-10 06:43 PT, owner directive): structural results that do not change the status of N082 (PARTIAL (stronger)); recorded unaudited,
no audit commissioned now.
