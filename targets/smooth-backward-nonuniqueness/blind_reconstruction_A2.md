Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): sharp classes, linear version, and the role of the operator A

EARLY DRAFT, December 21, 2026, 23:25 PT. Read: `blind_statements_A2.md`, `blind_statements_A.md`, `blind_reconstruction_A.md`, `targets/ROLES.md`, the common rules. Nothing else of the repository.

| Claim | Verdict (preliminary) | State |
|---|---|---|
| Theorem 5 (all classes that are not quasi-analytic) | VALID | route complete, to be written |
| Theorem 6(a) (few eigenvalues per scale: BU holds) | VALID | route complete, to be written |
| Theorem 7 (many eigenvalues per scale: BU fails) | VALID | route complete, to be written |
| Theorem 9 (linear version, non-symmetric forms) | VALID | route complete, to be written |
| Theorem 6(b) (gaps) | VALID | route complete, to be written |
| Remark 8 | VALID | route complete, to be written |

## Routes

**Theorem 5.** Cut-offs of class M that are supported in one window are too expensive near the quasi-analytic boundary. So all cut-offs are chosen *holomorphic*: with a time change `t = t(w) = ∫_0^w T`, `T` holomorphic and slowly varying in a strip `|Im w| < c`,
the cut-offs are error functions of `Λ^{1/2} sinh(w−p)`, `Λ ≈ K N T`. All blocks are then alive for all times before `t_*`. `Q(t) = f(t) ⊗ ℓ(t)` with one functional `ℓ` glued from *adjoint* solutions of the blocks (these are entire, so there are no poles). `Q` is holomorphic in the disc of radius
`≈ T(w)` about `t(w)` and is bounded there by `exp(−c N_w T(w))`. Cauchy's estimate gives `‖Q^{(l)}‖ ≤ l! (C/T)^l exp(−cNT)`, and the choice `T(k) = max(1/λ_{[q^{k/2}]}, q^{−k/4})`, `λ_l = M_l/(lM_{l−1})`, is summable exactly because `ΣM_{l−1}/M_l < ∞`, and gives `‖Q^{(l)}‖ ≤ C^{l+1}M_l`.

**Theorem 6(a).** Weighted probability measures `μ_r = e^{2rt}‖e‖²dt/Z(r)`, barycentre `s(r)`, `s' = 2Var(μ_r) ≥ 0`. If `s(1.5·2^k) − s(2^k) < τ`, then for many `r` in `[2^k, 1.5·2^k]` the measure `μ_r` is concentrated in an interval of length `τ`, where `P(t)` is almost constant.
This contradicts the bound `‖(I − P_0 − (r+iσ)A)^{-1}‖ ≤ e^{C(N_k+1)}` (Schur complement, determinant, a lemma of Cartan type; true for most `r`) if `τ = c e^{−C'N_k}` and `N_k ≤ ck`. So `Σe^{−C'N_k} ≤ C + t_* < ∞`.

**Theorem 7.** Blocks: `P_k(t) = ε(S + ρ_k(t)^{n_k}E_{n_k,1}) + N_k^{-1}(ρ_k'/ρ_k) diag(0,…,n_k−1)`, `S` the nilpotent shift; exact solution `exp(−N_k∫(1−ερ_k))(1,ρ_k,…,ρ_k^{n_k−1})` with decay rate increasing from `N_k(1−ε/2)` to `N_k(1−ε/4)`. A is handled by `I − N_kA_k(I−P_k)`; a clock is made inside H from one more spectral subspace.

**Theorem 9.** (i)⇒(ii): one-sided difference quotients and energy estimates up to `t = T`, `e` is of class `C{M}` and flat at `T`. (ii)⇒(iii): `A := j*j` on `V`. (iii)⇒(i): Theorem 5.

**Theorem 6(b).** Multiply by `e^{ρt}`, `ρ = 2/(α_n+β_n)`; the quadratic form `⟨|A|·sgn…⟩` is monotone.

**Remark 8.** Log-convexity (frequency function).
