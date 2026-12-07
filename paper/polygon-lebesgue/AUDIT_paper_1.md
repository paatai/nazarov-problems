# Paper audit 1 — paper/polygon-lebesgue

Auditor: paper auditor 1 (independent; `AUDIT_paper_2.md` not read). Started 2026-12-07 06:00 UTC.
Version audited: `main.tex` md5 53a871c29da705fddd0ffb13862d63a1 (945 lines), `main.pdf` md5 5b7a63464e81863e5b5f6cfe1c710917 (20 pp.).
NP draft: `kkr.tex` fetched into `/tmp/pa1/` from the Wayback Machine (the `web/2022` link redirects to the snapshot of
2023-03-22 04:10:41 GMT; 1573 lines; md5 cb6810181e5f0008c6c37b22b01bcee4; all four CDX snapshots have the same digest).

Status: IN PROGRESS. 06:06 UTC: derivations of task 2 written, before reading the paper's proofs of §6 and Remark 5.2 (only the
statements of Definition 6.1, Lemmas 6.2, 6.3(a), Proposition 6.4, Lemmas 6.5, 6.6 and Theorem 6.7 had been read).
06:14 UTC: §§2–5, §6 and the NP checks done (see Detailed checks); §7–§9, references, build and numerics pending.

## Summary
(pending)

## FINAL VERDICT
(pending)

## Detailed checks
(pending)

## Derivations for the statements beyond the verified list (task 2)

Written before reading the paper's proofs of Proposition 6.4, Lemmas 6.2, 6.5, 6.6, Theorem 6.7 and Remark 5.2. Notation of the
paper: ψ(x) = {x} − 1/2; non-vertical side Γ = graph of y = α_Γ x + ν_Γ over [a_Γ, b_Γ]; ε_Γ = +1 (int W below Γ) or −1;
y_Γ(x) = α_Γ x + λν_Γ; B_Γ(t,s) = Σ_{m ∈ Z ∩ (λa_Γ, λb_Γ)} ψ(y_Γ(m)) e(mt + y_Γ(m)s); Q = [−1/2, 1/2]². I write N for the number
of sides (the paper's s, which clashes with the variable s).

### D1. Column formula (Lemma 6.2) — VALID (my derivation)
For f ∈ C¹[y₁, y₂], Stieltjes integration against ⌊y⌋ = y − 1/2 − ψ(y) over (y₁−, y₂] gives
Σ_{n ∈ Z ∩ [y₁,y₂]} f(n) = ∫_{y₁}^{y₂} f − ψ(y₂)f(y₂) − ψ(y₁−)f(y₁) + ∫_{y₁}^{y₂} ψ f′, and ψ(y₁−) = −ψ(−y₁) for every real y₁
(both cases y₁ ∈ Z and y₁ ∉ Z checked). With f(y) = e(ys) and ψ(y) = −Σ_{r≠0} e(ry)/(2πir) (boundedly convergent, so termwise
integration is legitimate on [y₁, y₂]) one gets ∫ψ f′ = −Σ_{r≠0} c_r(s)(e(y₂(r+s)) − e(y₁(r+s))), c_r(s) = s/(2πi r(r+s)).
Moreover Σ_{r≠0}|c_r(s)| = (|s|/π)Σ_{r≥1} 1/(r² − s²) = 1/(2π|s|) − cot(π|s|)/2, which increases on (0, 1/2] (derivative
−1/(2πx²) + π/(2 sin²πx) ≥ 0), so it is ≤ 1/π < 2 log 2/π for |s| ≤ 1/2. This is exactly the paper's statement (its constant is
slightly generous).

### D2. Proposition 6.4 for every polygon and every real λ ≥ 3 — VALID (my derivation; different route for the x-direction)
*Regular columns.* Let m ∈ Z \ λX_W. The line x = m avoids the vertices, hence meets ∂(λW) only at relative-interior points of
non-vertical sides, each in exactly one side (relative interiors are disjoint and the point is not a vertex). By the half-disc
argument after Definition 6.1, int(λW) lies on exactly one side of λΓ near the crossing, so λW ∩ {x = m} is a finite disjoint union of
nondegenerate closed intervals [y_{Γ⁻}(m), y_{Γ⁺}(m)] with Γ⁺ upper and Γ⁻ lower; the sides crossed are exactly those with
λa_Γ < m < λb_Γ. Applying D1 to each interval and using −ψ(−y) = ψ(y) + 1_Z(y):
Σ_{n:(m,n)∈λW} e(ns) = C_m(s) − Σ_{Γ crossed} ε_Γ ψ(y_Γ(m)) e(y_Γ(m)s) + Σ_{Γ lower crossed} 1_Z(y_Γ(m)) e(y_Γ(m)s)
− Σ_{Γ crossed} ε_Γ Σ_{r≠0} c_r(s) e(y_Γ(m)(r+s)),  where C_m(s) = ∫_{λW ∩ {x=m}} e(ys) dy.
Summing e(mt)·(…) over regular m:
- the ψ-terms give −Σ_Γ ε_Γ B_Γ up to at most v_W missing terms per side, each of modulus ≤ 1/2;
- for each side and r the c_r-terms give e(λν_Γ(r+s)) Σ_m e(m(t + α_Γ(r+s))) over Z ∩ (λa_Γ, λb_Γ) minus ≤ v_W terms; the
  L¹(dt) norm of this Dirichlet kernel is ≤ C log(λ(b_Γ − a_Γ) + 2), and Σ_r |c_r(s)| ≤ 1/π, so these contribute ≤ C_W log λ;
- the lattice points on lower sides (term Z): for irrational α_Γ at most one m; for α_Γ = p/q they form an arithmetic progression
  m₀ + qj, the sum is e(m₀t + y_Γ(m₀)s) D_J(q(t + α_Γ s)) with J ≤ λ(b_Γ − a_Γ)/q, whose L¹(dt) norm over a unit interval is
  ‖D_J‖₁ ≤ C log(J + 2), uniformly in q.
*Irregular columns* (m ∈ Z ∩ λX_W, at most v_W): the actual column sum is a sum over at most C_W integer intervals of length ≤ Cλ plus
isolated points, so its L¹(ds) norm is ≤ C_W log λ; C_m(s) has L¹(ds) norm ≤ C_W(1 + log(1 + λ diam W)) (Lemma 6.3(a)-type bound).
Hence D_λ = Σ_{m∈Z} e(mt) C_m(s) − Σ_Γ ε_Γ B_Γ + R′ with ∬_Q |R′| ≤ C_W log λ.
*The x-discretization* H(t,s) = Σ_m e(mt)C_m(s) − D̃_λ(t,s) = ∫ e(ys)[Σ_{m} e(mt) 1_{λW}(m,y) − ∫ e(xt)1_{λW}(x,y) dx] dy.
For a.e. y (all y except vertex ordinates) the row λW ∩ {y = const} is a finite disjoint union of closed intervals whose endpoints
are x_Γ(y) on non-horizontal sides; apply the row version of D1 with frequency t (|t| ≤ 1/2 on Q). Each non-horizontal side Γ
contributes, over its y-range, ±∫ e(ys) ψ(±x_Γ(y)) e(x_Γ(y)t) dy and ±Σ_r c_r(t) ∫ e(ys) e(x_Γ(y)(r+t)) dy.
- Vertical side x = λx₀: the terms are ψ(±λx₀)e(λx₀t)K(s) and Σ_r c_r(t)e(λx₀(r+t))K(s) with K(s) = ∫ e(ys) dy over an interval
  of length ≤ Cλ, so ∫|K| ≤ 1 + log(1 + Cλ): contribution ≤ C_W log λ.
- Oblique side (slope α ≠ 0, ∞): substituting y = αx + λν, the first term is |α| e(λνs)∫_{λa}^{λb} ψ(x) e(x(t + αs)) dx
  = −|α| e(λνs) Σ_{r≠0} (2πir)^{−1} K(t + αs + r), |K(u)| ≤ min(λ(b − a), 1/(π|u|)). For fixed s, ∫_{−1/2}^{1/2} min(L, 1/(π|t + c|)) dt
  is ≤ C(1 + log L) and ≤ C/|c| for |c| ≥ 1; so ∬_Q ≤ C|α|(log(2 + |α|) log λ + 1). The c_r(t)-terms are bounded the same way
  with weights |c_r(t)| ≤ C/r². Horizontal sides meet only one row (measure zero) and contribute nothing.
So ∬_Q |H| ≤ C_W log λ, and R_λ = H + R′ satisfies ∬_Q |R_λ| ≤ C_W log λ. Nothing used integrality of λ; C_W depends on N_W, v_W,
A_W, the side lengths and diam W only (not on the denominators of rational slopes).
*Second claim.* For x ∉ λX_W, ∫_{λW∩{x}} e(ys)dy = (2πis)^{−1} Σ_{Γ crossed} ε_Γ e(y_Γ(x)s), so
D̃_λ(t,s) = (2πis)^{−1} Σ_{Γ non-vertical} ε_Γ e(λν_Γ s) K_Γ(t + α_Γ s), K_Γ(τ) = ∫_{λa_Γ}^{λb_Γ} e(xτ) dx, and
∫_{−1/2}^{1/2}|D̃_λ(t,s)| dt ≤ (2π|s|)^{−1} Σ_Γ (1 + log(1 + λ(b_Γ − a_Γ))) ≤ C_W log λ/|s|.
**Verdict D2: VALID.** (Numerical cross-check below, item N1.)

### D3. Lemma 6.5 for general N (no two sides parallel) — VALID (my derivation)
Divergence theorem: F_W(ξ) = Σ_Γ φ_Γ(ξ), φ_Γ(ξ) = (ξ·n_Γ)/(2πi|ξ|²) · ℓ_Γ e(m_Γ·ξ) sinc(πℓ_Γ u_Γ·ξ) (n_Γ outward normal, u_Γ unit
tangent, ℓ_Γ length, m_Γ midpoint), so |φ_Γ(ξ)| ≤ |ξ·n_Γ|/(2π|ξ|²) · min(ℓ_Γ, 1/(π|u_Γ·ξ|)). No two sides parallel ⟹ the N lines Rn_Γ
are distinct; choose δ = δ_W so that the double sectors S_Γ = {|u_Γ·ξ| ≤ δ|ξ|} are disjoint off 0 and |u_Γ′·ξ| ≥ c_W|ξ| on S_Γ for
Γ′ ≠ Γ. Off ∪S_Γ and for Γ′ ≠ Γ on S_Γ: |φ| ≤ C_W|ξ|^{−2}, contributing O(log R) on [−R,R]² ∩ {|ξ| ≥ 1}; |ξ| ≤ 1 contributes O(1).
On S_Γ, with ξ = a n_Γ + b u_Γ, |b| ≤ δ′|a|: replacing |a|/(a² + b²) by 1/|a| costs ≤ ∫∫ |b|/(2π²|a|³) = O(log R); then
∫_{|b|≤δ′|a|} |sin πℓb|/(π|b|) db = (2/π)∫_0^{πℓδ′|a|}|sin z|/z dz = (4/π²) log|a| + O_W(1), and
∫_{1≤|a|≤R′} (2π|a|)^{−1}((4/π²)log|a| + O(1)) da = (2/π³)log²R′ + O(log R′), where the a-range inside the square has
R ≤ R′ ≤ √2R up to a boundary layer [cR, CR] contributing O(log R). Summing over the N sides:
∬_{[−R,R]²}|F_W| = (2N/π³)log²R + O_W(log R), and ∬_Q|D̃_λ| = ∬_{[−λ/2,λ/2]²}|F_W| = (2N/π³)log²λ + O_W(log λ) (λ ≥ 4).
**Verdict D3: VALID.** (Parallel sides would put two φ's in the same sector; this is where NP's constants 𝓜_α enter.)

### D4. Lemma 6.6 for every polygon — VALID (my derivation)
With δ = 1/log λ: on |s| ≤ δ, ||D̃ − Φ| − |D̃| − |Φ|| ≤ 2|Φ| and ∬_{|s|≤δ}|Φ| ≤ 2δM; on |s| > δ, ||D̃ − Φ| − |D̃| − |Φ|| ≤ 2|D̃| and,
by D2, ∬_{|s|>δ}|D̃| ≤ 2C_W log λ · log(1/(2δ)) = 2C_W log λ log(log λ/2). Total ≤ 4C_W log λ log log λ + 4M/log λ for λ ≥ e²
(log(log λ/2) ≥ 0 there). Only the second claim of D2 is used, which holds for every polygon.
**Verdict D4: VALID.**

### D5. Theorem 6.7 for every polygon, every real λ ≥ 3 — VALID (my derivation)
Φ = Σ_Γ ε_Γ B_Γ satisfies ∫_{−1/2}^{1/2}|Φ(t,s)| dt ≤ Σ_Γ ‖β_Γ‖₁ = M_λ for every s (β_Γ has integer frequencies, so a shift by α_Γ s
does not change its L¹ norm over a period). L_λ = ∬|D̃_λ − Φ + R_λ| differs from ∬|D̃_λ − Φ| by ≤ C_W log λ (D2); apply D4. For
3 ≤ λ < e² every quantity is O_W(1) (L_λ ≤ #(λW ∩ Z²), ∬|D̃_λ| ≤ λ² area W, ‖β_Γ‖₁ ≤ (λ(b_Γ − a_Γ) + 1)/2), while
log λ log log λ ≥ log 3 · log log 3 > 0.1, so the inequality holds after enlarging C_W.
**Verdict D5: VALID.**

### D6. Remark 5.2 — VALID (my derivation from Theorem 1.3)
Hypothesis: ε > 0 and an infinite set 𝒩 of n with log a_{n+1} ≥ ε log q_n and log A_n/log q_n → 0 along 𝒩.
(i) λ = q_n (n ∈ 𝒩, large): Theorem 1.3 with the same n gives I_{q_n} = (2/π³)log²q_n + O(log q_n(log log q_n + log(A_n + 2)))
= (2/π³)log²q_n + o(log²q_n).
(ii) λ_n = q_n^{1+ε}: q_{n+1} = a_{n+1}q_n + q_{n−1} > a_{n+1}q_n ≥ q_n^{1+ε} = λ_n, so q_n ≤ λ_n < q_{n+1} and Theorem 1.3 applies
with the same n (only A_n enters). Main term (2/π³)log q_n(2 log λ_n − log q_n) = (2/π³)(1 + 2ε)log²q_n, error
O(log λ_n(log log λ_n + log(A_n + 2))) = o(log²λ_n) since log λ_n = (1 + ε)log q_n. Hence
I_{λ_n}/log²λ_n → (2/π³)(1 + 2ε)/(1 + ε)² < 2/π³ (as (1 + ε)² > 1 + 2ε).
Two sequences tending to ∞ with different limits: no limit. (The hypothesis forces μ(α) ≥ 2 + ε, since |α − p_n/q_n| < 1/(a_{n+1}q_n²)
≤ q_n^{−2−ε}; so this is a direct proof of item 4) of [NP] for this subclass only. The condition on A_n is genuinely restrictive,
e.g. a_{n+1} = q_n^n gives log A_n/log q_n → 1.) (1 + 2x)/(1 + x)² is decreasing on x > 0, so ε is the best exponent available.
**Verdict D6: VALID.**

## Required changes
(pending)

## Optional suggestions
(pending)
