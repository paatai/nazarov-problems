# Blind reconstruction — statements only (target tsirelson-moderate, problem N077)

Allowed reading: `NOTE.md` §§1–5 (source, precise statement, known results, case split, false routes — NOT §6, the claim ledger), the final paper
`paper/gef-deviations/main.tex` (verified results on large and huge deviations of the same statistics; its lemmas may be cited), the published literature
(download to /tmp only). Forbidden: `constructor_A.md`, `code_A/`, NOTE §6, every audit file, `AUDIT.md`.

Notation (NOTE §2). F(z) = Σ ζ_n z^n/√(n!), ζ_n i.i.d. standard complex Gaussian; F̂(z) = e^{−|z|²/2} F(z); |E F̂(z) conj F̂(w)| = e^{−|z−w|²/2};
ū(z) = log|F̂(z)| + γ/2 (mean 0). For real h ∈ C²_0(ℂ), h ≢ 0: n(r,h) = Σ_{a ∈ zeros of F} h(a/r), n̄ = n − E n, and X_r := 2π r² n̄(r,h) = ∫ Δh(z/r) ū(z) dm(z);
V_r := Var X_r = (σ_X² + o(1)) ‖Δh‖_2² r², σ_X² = πζ(3)/4; σ² = ζ(3)/(16π); Z_r := r n̄(r,h)/(σ‖Δh‖_2); Φ̄(t) = (2π)^{−1/2}∫_t^∞ e^{−x²/2}dx.

## Claims to reconstruct (prove or refute each, with your own proof)

**T1 (linear response without logarithms).** For every η > 0 there are λ_1 > 0 and r_1 < ∞ (depending on h, η) such that for all r ≥ r_1 and all real λ with
0 < |λ| ≤ λ_1: |log E e^{λX_r} / (λ² V_r / 2) − 1| ≤ η. (Equivalently lim_{r→∞, λ→0} (λ² r²)^{−1} log E e^{λX_r} = (σ_X²/2)‖Δh‖_2², with NO relation between λ
and r; Tsirelson's result assumes λ log² r → 0.)

**T2 (Tsirelson's question, ICM 2010 survey of Nazarov–Sodin, Theorem 1.4).** For every function t = t(r) > 0 with t(r)/r → 0:
log P{Z_r > t} = (1 + o(1)) log Φ̄(t) and log P{Z_r < −t} = (1 + o(1)) log Φ̄(t).

**T3 (boundary regime t = κr).** With c_±(κ) = liminf_r r^{−2}(−log P{±Z_r > κr}) and C_±(κ) = limsup_r r^{−2}(−log P{±Z_r > κr}):
lim_{κ↓0} c_±(κ)/κ² = lim_{κ↓0} C_±(κ)/κ² = 1/2.

**T4 (decoupling inequality).** Let ψ_ε(v) = ½ log(|v|² + ε²). Let Q′_1, …, Q′_n be pairwise disjoint closed squares, f_k : Q′_k → ℝ continuous with |f_k| ≤ M,
0 < ε ≤ ½, |λ| M ≤ 1/16, and Y_k := ∫_{Q′_k} f_k (ψ_ε(F̂) + γ/2) dm. Then
|log E e^{λ Σ_k Y_k} − Σ_k log E e^{λ Y_k}| ≤ (λ² M² / (4ε²)) · Σ_{k≠k′} ∫_{Q′_k}∫_{Q′_{k′}} e^{−|z−w|²/2} dm(w) dm(z).

Decide each claim. For T1, the critical points are (i) uniformity in r (all errors must be λ² r² · o_{λ→0}(1) with o(1) depending on λ only), (ii) the
control of the parts of X_r not covered by well-separated blocks and of the regularization log|F̂| → ψ_ε(F̂) (a-priori exponential-moment bounds that are
QUADRATIC in λ, not merely linear), (iii) the per-block expansion of the cumulant generating function. For T2–T3, check the passage from T1 (Gärtner–Ellis
type arguments with r-dependent scaling, the CLT for bounded t, both tails).

## Output
Write `targets/tsirelson-moderate/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim, with
the key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
