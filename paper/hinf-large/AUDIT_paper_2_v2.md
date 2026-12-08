# Paper audit 2, version 2 — `paper/hinf-large/main.tex` (H^∞ is large in H², exponent 2)

**Status: PASS WITH FIXES.** No mathematical, scope or citation fixes are required. There are three presentation fixes
(P1–P3), each with exact replacement text. I re-derived all the new mathematics in full from the paper alone
(§1.4, the new paragraph of §1.5, §9, and Remarks 4.10, 10.2, 10.3 and 10.6), and it is correct.

Audited files:
- `paper/hinf-large/main.tex`: md5 `de8f32928bd39f44741b6f163efc6544`, 974 lines.
- `paper/hinf-large/main.pdf`: md5 `cd0c7e0de3134eb4cd6f42dfa189a020`, 22 pp.

Version 1 (FINAL) is commit `87ee307`. I did not read `AUDIT_paper_1_v2.md`.

## Required fixes

### Mathematical
None.

### Scope
None.

### Citation
None.

### Presentation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | §9.3 (the definitions before Lemma 9.6, the numerical paragraph, Lemma 9.6 and its proof) and the proof of Lemma 9.7 in §9.4 (`main.tex` lines 726–771) | The symbol Ψ_α(x) = (1+x²)^α − 1 collides with Ψ_λ, the partial-minimum functional. Section 9 also uses Ψ_λ: it is defined for Φ_{α,s} in the paragraph before Lemma 9.2 (line 657) and used in the proof of Theorem 9.9 (line 795). It appears again in Remark 10.6 (line 910). For example, Ψ_{3/4} reads like Ψ_λ at λ = 3/4. | Replace every `\Psi_\alpha` by `\Upsilon_\alpha`, including `\Psi_\alpha'` and `\Psi_\alpha''`. There are 27 occurrences, all on lines 726, 728, 732, 737, 748, 750, 752, 756 and 771. Make no other change. `\Upsilon` is not used anywhere else in the paper. The same rename applies to the new text of P3. |
| P2 | §1.5, line 208, the two sentences beginning "With the $L^2$ bound, the norming function" | By contrast, the text suggests that the proof of Theorem 1.8 still needs a cutoff. It does not: Lemma 9.7 also uses τ = ν_ψ with no cutoff, and the weak-L² bound enters through Lemma 9.6. | Replace `With the $L^2$ bound, the norming function $\nu_\psi$ itself serves as test function for the Bregman term, and no cutoff is needed (Theorem~\ref{thm:pisix}). For Theorem~\ref{thm:exp2} we combine the weak-$L^2$ bound with the functionals` by `With these bounds the norming function $\nu_\psi$ itself serves as test function for the Bregman term, and no cutoff is needed: for Theorem~\ref{thm:pisix} we combine the $L^2$ bound with the functional $\Phi$, and for Theorem~\ref{thm:exp2} the weak-$L^2$ bound with the functionals`. The rest of the sentence, from `$\Phi_{\alpha,s}(z)=` onward, is unchanged. |
| P3 | §9.3, line 732, the sentence ending "…gives $\sigma_{3/4}<13.3377$ and $2m_{3/4}(2\sigma_{3/4})^{1/2}<27.085$" | The numerical constants of Theorem 1.8 rest on this computation, and the text says so. However, it describes only the upper bound for the integral. It does not say how the other two ingredients of σ_α are bounded: q_α(1) (inside A_α) from below, and p_α (inside b_α) from below. It also gives no form for the tail. `code/constants_v2.py` handles all three, and the paper should say how. | Replace `left Riemann sums bound the integral from above; such a computation in floating-point arithmetic with explicit margins, with an explicit bound for the tail, gives` by `left Riemann sums on a geometric grid in $[1,X]$, $X=10^{16}$, bound the integral over $[1,X]$ from above; since $\Psi_\alpha''(x)\le2\alpha x^{2\alpha-2}$ and $b_\alpha(x)\le2m_\alpha^2/(p_\alpha(X)^2x)$ for $x\ge X$, the integral over $[X,\infty)$ is at most $2\alpha m_\alpha^2X^{2\alpha-2}/((1-\alpha)p_\alpha(X)^2)$; and right Riemann sums of the decreasing function $(1-t)(1+t^2)^{-\alpha}$ bound $q_\alpha(1)=\int_0^1(1-t)(1+t^2)^{-\alpha}\,dt$ from below. Such a computation in floating-point arithmetic, with $p_\alpha$ evaluated through the regularized incomplete beta function and decreased by the relative margin $10^{-9}$, gives`. With P1 applied, write `\Upsilon_\alpha''` in place of `\Psi_\alpha''`. |

I checked that P1–P3 apply verbatim: each "replace" string occurs exactly once in `main.tex`. I applied all three to a
copy in `/tmp/fixcheck` and compiled it. It builds cleanly: 22 pp., no warnings, no undefined references and no over- or
underfull boxes. The paper itself was not edited.

## Details

### 1. Method
I read the paper once, in full and from the paper alone. I then re-derived each new statement before opening any target file.
After that I ran independent numerics as evidence only, in `code_audit2_v2/`: single-threaded, about 36 kB. Only then did I
compare the paper with the verified scope: the coordinator's second-pass verdict in `targets/hinf-large/AUDIT.md`,
`constructor_B.md`, `audit_hostile_B.md` and `blind_reconstruction_B.md`.

### 2. Re-derivation of the new material
Notation: ⟨u,v⟩ = ∫u v̄ dm; K̄ is the anti-analytic part; g = f+k with k = k_λ(f); G = ∇Φ(g); F_λ = G+λk.

- **Lemma 9.1, the functional Φ_{α,s}** (φ″ = ω_{α,s} = (1+r²/s²)^{−α}, ½ < α ≤ 1). Correct in every part.
  - (i) Convexity: the radial Hessian eigenvalue is ω(r) > 0, and the tangential one is φ′(r)/r = r⁻¹∫₀^r ω, which lies in [ω(r), 1] because ω is decreasing and ω ≤ 1. At 0 the Hessian is I.
  - (ii) Gradient bound: |∇Φ| = φ′(|z|) < s∫₀^∞(1+t²)^{−α}dt = s·m_α with m_α = √π Γ(α−½)/(2Γ(α)). This is finite exactly when α > ½.
  - (iii) Further properties: φ(r) ≤ r²/2, and q_α(x) ≥ q_α(1)·min(x, x²).
  - For α = s = 1 this is the functional Φ of Section 3, with m₁ = π/2 and p₁ = arctan.
- **Lemma 9.2 (transfer).** I checked which properties of Φ the Section 3–4 lemmas use: convexity, Lipschitz bound M,
  Gâteaux differentiability with domination by M|h|, and orthogonality of H² and K̄. All of them hold for Φ_{α,s}.
  The weight in Lemma 4.5 becomes 1/ω(V) = (1+V²/s²)^α, and the lower bound in Lemma 3.2(iii) becomes ½∫|g′−g|²ω(V).
  The limit argument then runs with π/2 replaced by M = s·m_α.
- **Lemma 9.3 (Euler–Lagrange identity).** The first-order condition is P₋(G+λk) = 0, so F_λ ∈ H². For w ∈ H^∞ we
  have F_λw ∈ H² ⟂ k, hence ⟨g, F_λw⟩ = ⟨f, F_λw⟩. Expanding both sides, the cross terms λ∫f k̄ w̄ cancel exactly, which leaves
  ∫v w̄ + λ∫|k|² w̄ = ⟨f, Gw⟩ with v = gḠ = |g|φ′(|g|) ≥ 0. This matches (9.1).
- **Lemma 9.4(a) (weak-L² tail).** Take w = O−1, where O is outer with |O| = min(1, R/|g|); O exists because
  log⁺(|g|/R) ≤ |g|/R. The real part of (9.1) gives ∫(v+λ|k|²)(1−Re O) ≤ M‖f‖·‖1−O‖. Since 1−Re O ≥ 1−|O| and
  v(1−|O|) ≥ φ′(R)(|g|−R)₊, the left side is at least φ′(R)·X_R. Also ‖1−O‖² ≤ 2(1−O(0)) ≤ 2X_R/R. Together these give
  X_R ≤ 2M²‖f‖²/(φ′(R)²R). The paper's bound has no λ-term, and that is correct: the λ cross terms cancel in (9.1), and the
  remaining term λ∫|k|²(1−Re O) is nonnegative, so it can be dropped.
- **Lemma 9.4(b) (L² identity).** Take w = zⁿ, n ≥ 0. With W = v+λ|k|², which is real and in L², we get Ŵ(n) = (fḠ)^(n)
  for n ≥ 0. Parseval then gives ‖W‖² + (∫W)² = 2‖P₊(fḠ)‖² ≤ 2M²‖f‖², and ∫v² ≤ ∫W² because 0 ≤ v ≤ W.
- **Corollary 9.5.** Take the plain Φ and ‖f‖ ≤ 1.
  - On {|g| ≥ 1}, |g| ≤ 4v/π. Lemma 9.4(b) with M = π/2 then bounds this part by (16/π²)(π²/2) = 8.
  - On {|g| < 1}, I(g) ≤ ½ and Lemma 3.2(iv) bound this part by c₂.

  This is correct. It is the F9 bound 2M²/φ′(1)² + 1/(2φ(1)) = 8 + c₂, since c₂ = 1/(2φ(1)) = 1.13941.
- **Lemma 9.6 (moment bound ∫Ψ_α(|g|/s) ≤ σ_α/s²).** I checked every step:
  - the layer-cake formula with y = |g|/s, N(x) = m{y > x} and Y_x = ∫(y−x)₊ = s⁻¹X_{sx};
  - Y_x ≤ s⁻²b_α(x), from Lemma 9.4(a) with R = sx and φ′(sx) = s·p_α(x);
  - the integration by parts on [1,∞), including the boundary terms and the a.e. derivative −N of Y;
  - (log Ψ″_α)′ < 0 and the formula for Ψ″_α;
  - the inequality 0 < 1−(1−α)2^α ≤ 1;
  - the final combination α2^α·A_α + ∫₁^∞Ψ″_α·b_α = σ_α.
  The integral is finite because 2α−3 < −1.
- **Lemma 9.7 (Bregman estimate).** Take τ = ν_ψ, so |τ| ≤ 1 and ⟨τ,ψ⟩ = b. Subadditivity of y ↦ (1+y)^α − 1 gives
  (1+V²/s²)^α ≤ 1 + Ψ_α(|g|/s) + Ψ_α(|g′|/s). With Lemma 9.6 applied to f and to f′, ∫|τ|²/ω(V) ≤ 1 + 2σ_α/s².
  Lemma 4.5 then gives Br(g′, g) ≥ t²b²/(2(1+2σ_α/s²)), which is of order β² under (N_β).
- **Theorem 9.8, Theorem 9.9 and the proof of Theorem 1.8.**
  - With t = 2a_j and the sign-maximization argument: |Re⟨F*, ψ_j⟩| ≥ a_j·b²/Δ with Δ = 1 + 2σ_α/s², and ‖F*‖ ≤ s·m_α.
  - The ratio s·m_α·Δ = m_α(s + 2σ_α/s) is minimized at s = (2σ_α)^{1/2}, where Δ = 2.
  - Hence (a) holds with ‖F‖ ≤ m(2σ)^{1/2} < 13.543 and |Re⟨F,ψ_j⟩| ≥ ½a_j‖ψ_j‖²_*.
  - For (b), 2β⁻²F gives 2m(2σ)^{1/2}β⁻² < 27.085β⁻².
  - Disc algebra (Theorem 9.9): Theorem 5.1 runs with π/2 replaced by s·m_α. Only the factor (1−2θ)^{−1/2}(1−η)^{−2} enters, so 27.09 holds after letting θ, η → 0.
- **Weak limits as λ → 0.** By Lemma 4.2, ‖k_λ‖ ≤ ‖f‖ and P₋G = −λk, so ‖P₋G‖ ≤ λ^{1/2}‖f‖ → 0, while |G| ≤ s·m_α.
  Weak-* limit points therefore lie in H^∞ with the same sup bound. The bounds |Re⟨G_i, ψ_j⟩| ≥ c_j pass to the limit even though the maximizing signs may depend on i.
  In Theorems 9.8, 9.9 and 1.9 the limit is taken in the same way. In Remark 4.10, Corollary 9.5 bounds k_λ in L², and weak lower semicontinuity of I applies.
- **Lemma 9.10** (r² ≤ 2φ(r) + (4/π²)(r·arctan r)²). Both cases check out, including the two numerical facts
  √(1+1.43²) = 1.74496… < 1/(π/2−1) = 1.75194… and the value 0.025798… at δ = 1/1.43.
- **Corollary 9.11** (‖g‖² ≤ 3‖f‖² for all f ∈ L²). This follows from Lemma 9.10, I(g) ≤ ½‖f‖² and Lemma 9.4(b) with M = π/2:
  ‖g‖² ≤ ‖f‖² + (4/π²)·2(π/2)²‖f‖² = 3‖f‖². Correct.
- **Lemma 9.12 and Theorem 1.9.**
  - Lemma 9.12: with τ = ν_ψ, ∫|τ|²(1+V²) ≤ 1 + ‖g‖² + ‖g′‖² ≤ 1 + 6ρ², so Br ≥ t²b²/(2(1+6ρ²)).
  - Theorem 1.9 uses amplitudes a_j/√6. Then ρ² = 1/6, t² = 2a_j²/3 and Br ≥ a_j²b²/6, so ε_j·Re⟨F_λ,ψ_j⟩ ≥ a_j·b²/(2√6) with ‖F*‖ ≤ π/2.
  - The function F = √6F* gives the bounds π√6/2 < 3.848 (non-uniform form) and π√6β⁻² < 7.70β⁻². The scaling ρ = 6^{−1/2} is optimal for this argument.
  - Disc algebra: the factor (1−η)² appears, giving 7.70.
- **Proposition 1.10.** The system ψ_j = (2/n)^{1/2}(cos α_j + z·sin α_j), α_j = πj/n, satisfies (B_ℝ). The bound ‖ψ_j‖_* ≥ (3/(2n))^{1/2}
  follows from the Möbius map and AM–GM, and the choice n = ⌊3/(2β²)⌋ ≥ 2 holds for β ≤ √3/2. Nazarov's sign-change argument
  on Re F̂(0), Re F̂(1) gives ‖F‖_∞ ≥ ‖F‖₂ ≥ √2·n/π. Hence C_*^Re(β) ≥ (3/(√2π))β⁻² − √2/π, where
  3/(√2π) = 0.67524 and √2/π = 0.45016. Correct. The paper states the weaker bound √2·n/π rather than 1/(√2 sin(π/(2n))); see
  optional suggestion O1.
- **Remarks.**
  - Remark 4.10: the new statement is proved in place.
  - Remark 10.2, new part: ℓ(H·arctan H)² ≥ arctan²(1/(πℓ))/(π²ℓ) = 5.2948 at ℓ = 1/25, which exceeds π²/2. Also ℓ(0.008) = 0.03863 < 1/25.
  - Remark 10.3: S = 16+2c₂ gives (π/2)(17+2c₂) = 30.283; S = 6 gives 7π/2 = 10.996; rescaling gives π√6.
  - Remark 10.5: correct.
  - Remark 10.6: the proved parts are correct, and the conclusion is labelled "suggests, but does not prove".

### 3. Numerical spot checks (evidence only)
- **Constants** (`code_audit2_v2/constants_audit.py`, mpmath at 30 digits, independent of the paper's script):

  | Quantity | Value |
  |---|---|
  | m_{3/4} | 2.62205755429 |
  | q_{3/4}(1) | 0.452481986175 |
  | σ_{3/4} | 13.3375433167 |
  | 2m(2σ)^{1/2} | 27.0847689536 |
  | m(2σ)^{1/2} | 13.5423844768 |
  | 2m(2σ)^{1/2} at α = 0.8407 | 24.1813257547 (half: 12.0906628773) |
  | minimum over α | ≈ 24.1813254, at α ≈ 0.84067 |
  | π√6 | 7.69530 |
  | π√6/2 | 3.84765 |
  | c₂ | 1.13941 |
  | 2e²π² | 145.854 |

  Every digit printed in the paper is confirmed. The paper's `code/constants_v2.py` gives σ ≤ 13.337686 and C ≤ 27.084914; at
  α = 0.8407 it gives C ≤ 24.181449 and C/2 ≤ 12.090725. These bounds are rigorous up to floating-point rounding: the
  integrands are monotone (asserted in the script), p_α carries a margin and the tail is explicit. The gaps to the
  stated constants are larger than 10⁻⁴ relative, far above float64 error. This is floating point, not interval
  arithmetic, and the paper says so.
- **Discrete pipeline for Theorem 1.9** (`pipeline_audit.py`): N = 256, L-BFGS partial minimization, amplitudes a_j/√6.
  The minimum ratio of |Re⟨F,ψ_j⟩| to the predicted bound was:

  | System | Minimum ratio |
  |---|---|
  | Proposition 1.10 system, n = 4 | 1.844 |
  | Proposition 1.10 system, n = 6 | 1.842 |
  | random systems | 5.15 and 8.33 |
  | Szegő kernels, r = 0.95 | 19.4 |

  The identity of Lemma 9.4(b) holds with lhs/rhs = 1.0000.
- **Stress test of the L² bounds** (`stress_L2_audit.py`): N = 1024, spikes and Poisson kernels, ‖f‖ up to 30,
  λ = 10⁻² and 10⁻⁴, first-order residuals ≤ 7·10⁻⁸. Worst ratios:
  - ‖g‖²/(3‖f‖²) = 0.601 (Corollary 9.11);
  - 0.202 for Lemma 9.4(a);
  - 0.928 for Lemma 9.4(b).

  Lemma 9.10 holds on a grid r ∈ [0, 10⁸].

### 4. Comparison with the verified scope (done after §§2–3)
- **Coordinator's second-pass verdict.** It marks as VERIFIED:
  - C_*(β) ≤ C_*^Re(β) ≤ 27.09β⁻², and 24.18 at the optimized α;
  - the corollaries;
  - the real-part lower bound, as known in substance.

  The π√6 route may be used only with its complete proof and is flagged for the paper audits. The paper gives that
  complete proof (Lemma 9.10, Corollary 9.11, Lemma 9.12, §9.5), and I verified it (§2). Every statement in the paper is
  within the verified scope plus Theorem 1.9, which this audit now checks.
- **Constructor.** Statements and constants are identical, and the paper's proofs are streamlined versions:
  - Lemma 9.4(a) has no 8√λ‖f‖²/φ′(R) term; it is correct because the λ cross terms in (9.1) cancel.
  - Lemma 9.6 needs no truncation.
  - Lemma 9.7 uses ν_ψ and subadditivity instead of the outer cutoff with θ, Y and λ₀.

  Each streamlined proof is correct and shorter.
- **Hostile audit B.** F1–F7 and F9 are applied, and F8 does not apply. The F9 bound 2M²/φ′(1)² + 1/(2φ(1)) = 8+c₂ matches Corollary 9.5.
- **Blind reconstruction B.** Its Lemma L2, Remark 2.1, Lemma P, Corollary J′ and Lemma K2 coincide with paper Lemma 9.4(b),
  Lemma 9.3, Lemma 9.10, Corollary 9.11 and Lemma 9.12. Its E4 has the sharper Proposition 1.10 bound (optional suggestion O1).
- **Appendix A.** The "Section 9" paragraph matches `code/check_v2_output.txt` and the constructor's §8.2. The constructor's
  figures are 512 grid points, a final ratio of at least 1.97, and a splitting-identity error of at most 1.1·10⁻¹⁰.

### 5. `STATUS.md` items beyond the double-verified list
Each item is fully proved in the paper or explicitly labelled.

| Item | Content | Result |
|---|---|---|
| 1 | Theorem 1.9 and §9.5 | Fully proved. All the places that quote it are consistent. |
| 2 | Streamlined proofs for Theorem 1.8 | Fully proved (§2 above). |
| 3 | Lemma 9.4(b), Corollary 9.5, Remark 10.3 | Fully proved, and the constants are confirmed. |
| 4 | Remark 4.10 | Proved in place and not used elsewhere. |
| 5 | Remark 10.2, new part | Proved in place, and the numbers are confirmed. |
| 6 | Remark 10.6 | The proved parts are correct, and the conclusion is labelled as not proved. |
| 7 | Immediate consequences: Remark 6.1(a), Remark 6.2, Remark 7.2, the paragraph after Proposition 1.6, Remark 10.5, Appendix A "Minimizers" | Each follows directly from Theorem 1.8 or 1.9 or from Corollary 9.11. |
| 8 | Constants at α = 0.8407 | Confirmed: 24.1813…; Riemann bound 24.181449 < 24.19; half 12.090725 < 12.091. |
| 9 | Appendix A "Section 9" | Matches the script output. |

### 6. Diff from version 1 outside the new material
I ran `git diff 87ee307 -- paper/hinf-large/main.tex`. No version-1 mathematics changed: Theorems 1.2–1.4 and 5.1,
Propositions 1.6 and 1.7, and their proofs are unchanged. Outside §1.4, the new paragraph of §1.5 and §9, the
changes are:
- the abstract;
- the paragraph after Proposition 1.6 and the sentence after Proposition 1.7;
- two credit sentences and the theorem list in §1.7;
- Remarks 4.10, 4.11, 6.1(a), 6.2 and 7.2;
- the introduction to §10 and Problem 10.1, which now asks whether β²C_*(β) → 0 and whether βC_*(β) is bounded;
- Remarks 10.2, 10.3 and 10.5, and the new Remark 10.6;
- the Appendix A paragraphs.

All of these are consistency updates, or new statements in remarks that are proved in place (4.10, 10.2, 10.3) or
labelled (10.6). The paper now has no statement that the β⁻² order is open or that attainment of the minimum is unknown.
Remark 6.2 states the v1 bound Cβ⁻⁴log⁴ first and then the improvement Cβ⁻²log², which is consistent (see O6).

### 7. Credits and scope
- **Novelty.** §1.7 says that Theorems 1.2–1.4, 1.8 and 1.9 are new "as far as we can tell". Two web searches found no
  earlier bound of order β⁻² for H^∞ in this problem.
- **Proposition 1.10.** It is called "known in substance" and credited to Nazarov's lower bound for real L^∞ [Na, Part 2,
  Remark 1, lines 335–370], transferred as in Proposition 1.7(b). The paper names the new point: the dual-norm bound
  (3/(2n))^{1/2}.
- **The φ″ profile.** It is credited to Nazarov's L^p functional [Na, Part 2, lines 410–442] in §1.5, §1.7 and §9.1, with
  the difference in use stated: Hölder's inequality there; a bounded gradient and integrability against weak-L² tails here.
- **The modulus form.** It is stated as open between β⁻¹ and β⁻²: §1.4, §1.7, Problem 10.1 and the abstract.
- **Real-part form.** The paper says the order β⁻² is optimal for it, because all its proofs give the real-part form.

This is exactly the required scope.

### 8. References
- The bibliography has 12 items and is unchanged since version 1.
- All 8 DOIs resolve on Crossref with matching data, and the 4 Zbl numbers match zbMATH.
- Nazarov's source (`coe.tex`) was downloaded to `/tmp` only. Its md5 is `c3402904982be7cf9e50b36405998875`, the same as the local data copy, and it has 989 lines.
- Both new locators say what the paper attributes to them:
  - lines 410–442: Φ″ = (1+x²)^{2/p−1}, the bound |Φ′| ≤ (π/2)^{1−2/p}|x|^{2/p}, and Hölder's inequality against ‖ψ_j‖_q;
  - Part 2, Remark 1, lines 335–370: the two-point example and the sign-change argument at lines 353–370.

### 9. Hygiene
- **Build.** A clean build in a `/tmp` copy (4 pdflatex passes) gives 22 pages, with no warnings, no undefined
  references and no over- or underfull boxes. Its `pdftotext` output is identical to that of the committed PDF.
- **Metadata.** The PDF Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- **Required lines.** The author line in the tex is exact, and the acknowledgment line is exactly the required string
  (both checked by string comparison).
- **Names.** No other company or lab names appear in `main.tex`, the PDF text or `code/`.
- **STATUS.md.** Its version-2 md5 values for `main.tex` and `main.pdf` match the files. Its numbering (Theorems 1.8 and
  1.9, Proposition 1.10, Lemmas 9.1–9.12, Remarks 10.2–10.6) matches the compiled PDF.
- **Rendering.** I checked page 4 visually: Theorems 1.8 and 1.9 and Proposition 1.10 render correctly.

### 10. Optional suggestions (not required for the verdict)
- **O1 (Proposition 1.10).** The exact chord lengths are |u_j−u_{j+1}| = |u₁+u_n| = 2 sin(π/(2n)), so the same argument gives
  ‖F‖_∞ ≥ 1/(√2 sin(π/(2n))) ≥ √2·n/π. One could state this in line 186 and in the proof of Proposition 1.7(b), using
  "at most |x| sin(π/(2n))" in place of "at most |x|π/(2n)".
- **O2 (Remark 4.10).** Corollary 9.11 holds for every f ∈ L², with ‖k‖ ≤ (1+√3)‖f‖, so the restriction ‖f‖₂ ≤ 1 and the
  reference to Corollary 9.5 could be replaced by Corollary 9.11.
- **O3 (Lemma 9.4(a)).** To justify the name "weak-L²", one could add "in particular, m{|g| > 2R} ≤ X_R/R ≤ 2M²‖f‖²/(φ′(R)²R²)".
- **O4 (§1.4).** Add one sentence on why Theorem 1.8 is kept although Theorem 1.9 improves all its constants. For example:
  its proof uses only the weak-L² bound, and it shows that the order β⁻² does not need the L² bound.
- **O5 (§9.3 and Appendix A).** Say how readers can obtain `code/constants_v2.py`, for example as an ancillary file.
- **O6 (Remark 6.2).** Lead with the improved bound Cβ⁻²log²(e/β).
- **O7 (minor overlaps).** These are harmless in context:
  - A_α against the disc algebra A;
  - σ_α against the weights σ_k of Theorem 5.1, which appear in the proof of Theorem 9.9;
  - b_α against b = ‖ψ‖_*;
  - ω_{α,s} against the exponent ω of Remark 10.2.

### 11. Files written by this audit
- `paper/hinf-large/AUDIT_paper_2_v2.md`: this report.
- `paper/hinf-large/code_audit2_v2/`: `constants_audit.py`, `pipeline_audit.py` and `stress_L2_audit.py`, with their
  `*_output.txt` files. They are single-threaded and total about 36 kB.
- Nothing else was edited, and no git write command was run.

## Re-review of version 2, revision 1

**Status: PASS.** Revision 1 applies P1–P3 of this audit exactly. The other auditor's fixes introduce no error, no
statement or constant changed, the PDF builds cleanly from `main.tex`, and the md5 values in `STATUS.md` match.

Re-reviewed files:
- `main.tex`: md5 `e86566b1d24d79d03f6ebcb61f5829cc`, 974 lines.
- `main.pdf`: md5 `0f1474f1a8e23fddfb81a784bb72ea80`, 22 pp.

I compared them with the audited draft in commit `41b2fce` (`main.tex` md5 `de8f3292…`). I read `REVISIONS.md`
("Version 2, revision 1") and the revised paper. I did not read `AUDIT_paper_1_v2.md`.

1. **Only the listed passages changed.** `git diff 41b2fce -- paper/hinf-large/main.tex` changes lines 208, 726, 728, 730,
   732, 737, 748, 750, 752, 756, 771 and 894. That is exactly the list in `REVISIONS.md`, and the line count is unchanged.
2. **P1–P3 are applied exactly.** I applied my replacement texts to the audited draft and compared the result with
   revision 1. The only remaining differences are the other auditor's three fixes, covered in item 3.
   - **P1.** No `\Psi_\alpha` remains. `\Upsilon` occurs 28 times: the 27 renamed occurrences plus one in the text of P3.
     All of them are in §9.3 and in the proof of Lemma 9.7 in §9.4. All 20 occurrences of `\Psi_\lambda` are unchanged.
     The PDF text has 28 Υ glyphs.
   - **P2.** Line 208 contains my replacement text verbatim.
   - **P3.** Line 732 contains my replacement text verbatim, with `\Upsilon_\alpha''`.
3. **The other auditor's fixes introduce no error.**
   - **Truncated constants (line 730).** To high precision, m_{3/4} = 2.6220575543…, q_{3/4}(1) = 0.4524819862…,
     σ_{3/4} = 13.3375433167… and 2m_{3/4}(2σ_{3/4})^{1/2} = 27.0847689536…. So 2.622057…, 0.452481…, 13.33754… and 27.08476…
     are correct truncations. Every other `\ldots` constant in the paper is also a correct truncation: 13.54238…, 24.1813…,
     142.08…, 9.244…, 1.7519… and 0.0257…. The display now follows the paper's convention. The audited draft had rounded
     the three values in line 730, and my version-2 audit did not flag it.
   - **φ_{α,s} (line 208).** The new text reads "Φ_{α,s}(z) = φ_{α,s}(|z|), where φ_{α,s}(0) = φ′_{α,s}(0) = 0 and
     φ″_{α,s}(r) = (1+r²/s²)^{−α}". This agrees with the definition in §9.1, φ_{α,s}(r) = ∫₀^r (r−t)ω_{α,s}(t) dt. It also
     removes a bare φ: in §1.5 that symbol denotes the plain functional, with φ′ = arctan.
   - **Remark 10.2 (line 894).** The new text says that no minimizer g = f + k_λ(f) with ‖f‖₂ ≤ 1 has |g| = u. That is
     exactly what the argument proves. Here u = H·1_E ≥ 0. If |g| = u, then ∫(|g| arctan|g|)² = ℓ(H arctan H)² > 5.29 > π²/2,
     which contradicts Lemma 9.4(b) with M = π/2. The old wording, "u is not a minimizer", said the same thing less precisely.
4. **No statement or constant changed.**
   - All 37 theorem, lemma, proposition, corollary and problem environments are identical, except Lemma 9.6. That one
     differs only by the rename.
   - I compared every number in the two files. The only numbers removed are the three rounded values. The only numbers
     added are their truncations and small integers in the new texts of P2 and P3, such as 10¹⁶, 10⁻⁹ and exponents.
   - All the bounds are unchanged: 13.3377, 27.085, 24.1815, 27.09, 13.543, 24.19, 12.091, π√6 and 7.70.
5. **Build and hygiene.**
   - A `/tmp` copy of `main.tex` compiles in four pdflatex passes to 22 pp., with no warnings, no undefined references and
     no over- or underfull boxes.
   - Its `pdftotext` output is identical to that of the committed PDF.
   - The PDF Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
   - The author line and the acknowledgment line are unchanged; I checked them by string comparison with the audited
     draft. The changed lines contain no names.
6. **STATUS.md and code.**
   - The revision-1 md5 values in `STATUS.md` match the files: `main.tex` e86566b1… and `main.pdf` 0f1474f1…, 22 pp.
   - The code md5 values also match: `constants_v2.py` 0d38ea22… and `check_v2.py` 2f84f5f9…. The output files 31e2e6c0…
     and b2cd7ac1… are unchanged since `41b2fce`.
   - The code changes are limited to comments and one renamed local variable, `Psi2` → `Ups2`.
   - I reran `constants_v2.py` in `/tmp`. It reproduces `constants_v2_output.txt` byte for byte and reports "all checks
     passed".
   - `STATUS.md` records this audit's version-2 verdict correctly.
7. **Optional suggestions.** O1–O7 are not applied; `REVISIONS.md` gives the reasons. None of them was required, so this
   does not affect the verdict.

This re-review wrote only this section. Scratch copies are in `/tmp` only, and no git write command was run.
