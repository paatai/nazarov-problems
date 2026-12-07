# Blind reconstruction — statements only (target disc-capacity, problem N147)

Allowed reading: `NOTE.md` §§1–3 only (source, precise formulations, known results), the source `data/src/P026/` (Borichev–Nazarov–Sodin),
and published literature with precise references (download to /tmp only). Forbidden: `NOTE.md` §4 and later, `constructor_A.md`, `code_A/`,
every audit file, and `AUDIT.md`.

Notation. 𝔻 is the open unit disc, 𝕋 its boundary, σ = dθ/2π. U_μ(z) = ∫ log|z − ζ| dμ(ζ). cap = logarithmic capacity (inner capacity for Borel
sets; closed disc of radius R has capacity R). G(z, w) = log|(1 − w̄z)/(z − w)| is the Green function of 𝔻; for compact K ⊂ 𝔻,
V_𝔻(K) = inf over probability measures λ on K of ∬ G dλ dλ, and the Green capacity is cap_𝔻(K) = e^{−V_𝔻(K)} (inner for Borel sets).
φ_a(z) = (z − a)/(1 − āz). For a function u and t > 0, A_t = {z ∈ 𝔻 : u(z) ≤ −t}. Fix c ∈ (0, 1).
Admissible class 𝒜 (logarithmic capacity statements): u = U_μ − M with μ ≥ 0 compactly supported, μ(ℂ) ≤ 1, M ∈ ℝ, u ≤ 0 on 𝔻; δ > 0;
E ⊂ 𝔻 Borel with cap E > 0 and u ≤ −δ on E.

## Claims to reconstruct (prove or refute each, with your own proof)

**P1 (Green capacity: the ideal bound).** Let u be subharmonic on 𝔻 with u ≤ 0 on 𝔻 (no mass bound), δ > 0, and E ⊂ 𝔻 Borel with u ≤ −δ on E.
Then cap_𝔻(A_{cδ}) ≥ (cap_𝔻 E)^c for every c ∈ (0, 1), and equality holds for u = m log|φ_a| (m > 0, a ∈ 𝔻).

**P2 (logarithmic capacity away from the circle).** For (u, E, δ) ∈ 𝒜 (or, more generally, u subharmonic and ≤ 0 on 𝔻):
(a) if E ⊂ closed disc D̄(0, r), r < 1, and σ_E = sup_{z,w∈E} |1 − w̄z|, then cap A_{cδ} ≥ (1 − r^{2c}) σ_E^{−c} (cap E)^c ≥ 2^{−c}(1 − r^{2c})(cap E)^c;
(b) if E ⊂ D̄(a, s) with η = 1 − |a| and s ≤ η/2, then cap A_{cδ} ≥ (c/2)·3^{−c}·η^{1−c}(cap E)^c, and the factor η^{1−c} cannot be improved
(even within 𝒜).

**P3 (the Möbius family; what fails).** (a) For a ∈ 𝔻, m > 0, q = (1 + |a|)/(1 − |a|) and ν = m(q − P(a, ·))σ on 𝕋 (P the Poisson kernel),
μ = mδ_a + ν has mass mq and U_μ = m log|φ_a| on the closed disc. (b) With mq = 1 (i.e. |a| = (1 − m)/(1 + m)), δ > 0, L = δ/m, E = A_δ:
for every γ ∈ [c, 1], cap A_{cδ}/(cap E)^γ ≤ e^{(γ−c)L}(4m)^{1−γ}/(1 − e^{−2cL}), and cap A_{cδ}/(cap E)^c ≥ (4m/(1 + m)²)^{1−c}(1 − e^{−2L})^c.
Consequently: no bound cap A_{cδ} ≥ κ(cap E)^γ with γ < 1 holds uniformly over 𝒜; for every fixed δ > 0 no bound cap A_{cδ} ≥ κ(c)(cap E)^c holds
over 𝒜; and in this family the loss is of order (δ/log(1/cap E))^{1−c}.

**P4 (one atom).** Let 0 < m ≤ 1, a ∈ 𝔻, μ′ ≥ 0 compactly supported with μ′(ℂ) ≤ 1, M ∈ ℝ, and u = m log|z − a| + U_{μ′} − M ≤ 0 on 𝕋. Then
U_{μ′}(a) − M ≤ min{m log(1/(1 − |a|²)), m log(e/m)}.

Also: comment on whether the open formulation (Q-δ₀ of `NOTE.md` §2) is a faithful reading of the source question, and whether P1–P4 settle it.

## Output
Write `targets/disc-capacity/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim,
with the key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
