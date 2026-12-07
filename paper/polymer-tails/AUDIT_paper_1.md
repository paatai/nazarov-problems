STATUS (2026-12-07 18:53 UTC): COMPLETE. Verdict: PASS WITH MINOR REVISIONS (required changes R1, R2).

# Paper audit 1 — `paper/polymer-tails/main.tex` ("The right tail of the free energy of directed polymers in weak disorder")

Auditor: paper auditor 1 of 2 (independent; `AUDIT_paper_2.md` exists in the directory and was not opened). Role and standards:
`targets/ROLES.md`.
Audited version: `main.tex` 75707 bytes (md5 76e179850c66a64cc521dd50045157db), `main.pdf` 463192 bytes (both mtime
2026-12-07 18:24 UTC), `STATUS.md` 15688 bytes (mtime 18:26 UTC; compared with an earlier read, only its last "Status" line had
changed), `code/collisions.py` (md5 4279cf6b58576a926503b70552018ac4), `code/collisions_out.txt`.
Verified sources compared: `targets/polymer-tails/{NOTE,AUDIT,constructor_A,audit_hostile,blind_reconstruction_A,blind_reconstruction_B}.md`.
Scratch: `/tmp/ptpaper_aud1/`. Third-party sources were downloaded only there and were deleted after use; what remains is the
numerics rerun, 16 KB. Nothing else was written in the repository, and no git write command was run.

## Summary
- Mathematics: every proof in the paper was checked line by line, including all explicit constants. No mathematical error was
  found in any theorem, proposition, lemma or corollary. Two remarks contain an inaccurate statement:
  - Remark 4.3 omits the hypothesis that ξ is non-degenerate, and without it the remark is false (R1).
  - The first sentence of Remark 5.7 says that w ≥ e^{−D} is used only in the spreading step. It is also used in the short-horizon
    case of the proof of Theorem 5.1, and through b − a in Lemma 2.7 (R2).
- The 15 BEYOND items: 13 VALID, 2 VALID WITH FIXES (item 7 needs R1, item 11 needs R2). None is INVALID.
- Citations: all checked against the sources, including the seven that `STATUS.md` lists as "not re-read". All are correct.
  The BA09 numbers (Cor. 1, Lemma 4) refer to the published version, which is the version in the bibliography. In arXiv v1 the
  same statements are Cor. 2 and Lemma 3.
- Novelty claims are hedged ("as far as we can tell") and match `audit_hostile.md`. Nothing is overclaimed.
- Numerics: the rerun output is byte-identical. Build, metadata, author line, acknowledgment line and names all pass.

## Duty 1. Results within the verified list
| Paper | Verified item (`AUDIT.md`) | Hypotheses as verified? | Proof check |
|---|---|---|---|
| Thm 3.1 (= Thm 1.2), finite horizon included | Theorem A (blind A1, light cone) | yes: any d, c(β) < ∞, ξ non-degenerate | correct |
| Prop. 4.2 (= Prop. 1.3), Lemma 4.1 | Proposition C (blind A2, tube) | yes: weak disorder, c(β) < ∞, non-degenerate | correct |
| Lemma 2.7 | Lemma T / F4 | yes: product measure on [a,b]^I, f convex and differentiable | correct |
| Thm 5.1 (upper half of Thm 1.1) | Theorem D, including the finite-horizon remark | yes: d ≥ 3, a ≤ ξ ≤ b, α_dλ < 1, every N | correct |
| Lemma 5.2 | constructor Steps 1–2 (with P-1) | — | correct |
| Lemma 5.3 | Lemma D2 | — | correct |
| Cor. 5.6 (via Lemmas 5.4, 5.5) | Lemma D3 (different route, blind B) | — | correct |
| Remark 5.8 | Theorem B | stated as a remark | correct |
| — | Theorem B′ | not stated (P-2) | — |

The specific points that were checked:
- Constants: each explicit constant was recomputed (details under the BEYOND items below).
- Quantifiers: in Theorem 5.1, c_D and u_D do not depend on N. The measure Π depends on u, but not on N and not on the
  environment. Lemma 5.2 holds pointwise for every N > n.
- Measurability:
  - Π is well defined (monotone class argument).
  - f_c(A, ·) is Borel for compact A, because {x : ζ ∈ U_A(x)} = π_J^{−1}(π_J A) with J = {i : ζ_i = 0}.
  - W and the limits Ŵ(y,s) and M are almost sure limits of martingales.
  - {W > 0} is a tail event of the time slices, up to a null set.
- Change of measure: on the whole path σ-field, P_{y,n} has density e^{−Σ_{s≤S}ℓ_s} with respect to P^ω_{y,n}, so the identity
  in Lemma 5.2 holds for every N > n, whether N < n+S or N ≥ n+S. The two laws agree after time n+S.
- Collision estimates: Lemma 5.3, steps (a)–(g), every inequality checked.
- Concentration: Talagrand's theorem gives Cor. 2.6 and then Lemma 2.7. Lemma 2.7 is applied to f = ln F̄_N. This f is defined
  on all of ℝ^I, is convex and smooth, and depends on finitely many coordinates. The gradient is needed only on G, and
  Q(G) ≥ ½ is shown by Chebyshev's and Markov's inequalities.

## Duty 2. The 15 BEYOND items of `STATUS.md` (blind check)
1. **Cor. 5.6 via Lemmas 5.4–5.5, η₀, ϑ, ϱ, M₁, M₂, (5.1), dv̄ ≤ η₀ — VALID.**
   - Lemma 5.4: φ_ε = (1/d)Σ(cos θ_i + iε_i sin θ_i), and |φ_ε|² = φ₀² + ((1/d)Σε_i sin θ_i)² ≤ φ₀² + η²s̄². Since (c̄, s̄) is an
     average of unit vectors and c̄ ≥ |φ₀|, we get s̄² ≤ 1 − φ₀², hence |φ_ε|² ≤ ψ². Then use Fourier inversion and ψ < 1 a.e.
   - The identity ψ²/(1−ψ²) = (φ₀²/(1−φ₀²) + η²)/(1−η²) holds, and (2π)^{−d}∫φ₀^{2t} = q⁰_{2t} gives α_d.
   - Lemma 5.5: the factorisation over disjoint blocks gives E[C(L,k)] ≤ E[L]ϑ^{k−1}, and both series sum to the stated bounds.
   - (5.1): 1 − ϱ = (1 − λα_d − (1+λ)η₀²)/(1 − η₀²) ≥ (1 − λα_d)/2.
   - dv̄ ≤ η₀ puts every drift in [−η₀, η₀]^d. The conditional application with t₀ = n is correct.
   - Minor point: Lemma 5.5 needs the initial value Δ_{t₀} to be deterministic (it is, after conditioning, in Cor. 5.6). See O3.
2. **Lemma 5.3: C₁, C₂, C₃, (5.2), (5.10), the tail bound, the post-drift sum — VALID.**
   - (a): max ν_n = 1/|Λ_n| ≤ 2·d!·n^{−d}, and (y, y′) is independent of (𝒮, 𝒮′, ω, ω′).
   - (b):
     - Hoeffding gives P(N_s < s/2) ≤ e^{−s/4}, since there are 2s Bernoulli variables with means ≥ ½.
     - Lemma 2.4(iii) with s/2 ≤ N_s ≤ 2s gives C′_d 2^{d/2} s^{−d/2} e^{−‖·‖²/(16s)}.
     - E[U | ω, ω′] = (ω′ − ω)R(s), and each coordinate satisfies the Hoeffding bound 2e^{−t²/(4s)}.
     - The split at ‖U − m‖ < ‖z − m‖/2 gives the factor (1+2d)e^{−‖z−m‖²/(64s)}, hence C₁.
   - (c): the density of ω′ − ω is at most 1/|𝔹|, and the Gaussian integral is (64πds)^{d/2}, hence C₂.
   - (d):
     - R(s) ≥ ∫₀^s v − v̄, and ∫₀^s v = ((d+2)/2)·n·[(1 + s/s_*)^{2/(d+2)} − 1].
     - (1 − e^{−κ ln 2})/κ ≥ ln 2 − κ(ln 2)²/2 ≥ 0.597 ≥ ⅓ for κ ≤ 2/5.
     - v̄ ≤ 1 ≤ n/6. The choice of S gives R(S) ≥ n^{(d−1)/(d−2)}.
   - (e):
     - Σ_{s>s_*}(s/s_*)^{−2d/(d+2)} ≤ 1 + ((d+2)/(d−2))s_* ≤ (2d/(d−2))s_*, using s_* ≥ 1.
     - Σ_{s>s_*} e^{−s/4} ≤ e^{−n/4}/(1 − e^{−1/4}) ≤ 4.53 e^{−n/4}.
     - The steps s ≤ 3, where (b) does not apply, are covered by the first bound in (5.8), because s_* ≥ n ≥ 6.
   - (f): m_S ≤ C₂ n^{−d(d−1)/(d−2)} + e^{−S/4} ≤ 2C₂ n^{−d(d−1)/(d−2)} ≤ 1, by (5.2) and S ≥ n. The min-sum bound with
     r₀ = ⌈m^{−2/d}⌉ is correct, and the bound is monotone in m.
   - (g): C₃ is correct; the "+1" absorbs 5e^{−n/4} ≤ n^{1−d}.
3. **Organisation of the proof of Thm 5.1 and its constants — VALID.**
   - Short horizons: D(n+1) ≤ Du/(4H) + D ≤ u/4 + u/4 < u.
   - Reduction (5.11), with s ≥ u/4 because u ≥ 4(D + ln 4).
   - Variance: replica formula, Π(1)² = E_{Π⊗Π}[1], monotonicity in L_{(n,N]} ≤ L, and Π ⊗ Π ≤ Π̃ ⊗ Π̃.
   - Gradient: ∂f/∂ξ(x,t) = βμ_N(γ_t = x), and ⟨F̄²O_N⟩ = E_{Π⊗Π}[L_{(n,N]}(1+λ)^{L_{(n,N]}}].
   - Good set: 4M₁P̂ ≤ ¼ ⟺ n ≥ n₃, and the Markov step 16β²M₂P̂/K² = ¼ with K² = 64β²M₂P̂.
   - Lemma 2.7 with m = −ln 4. c_D: 64·64 = 4096 and n^{1−d} ≤ (8H)^{d−1}u^{1−d}.
   - Fatou: {Z < e^{−u}} ⊂ liminf_N {Z^N < e^{−u}}.
   - Each of the four terms in u_D is used (budget; D ≤ u/4 and s ≥ u/4; n ≥ u/(8H); n ≥ n_D).
4. **Lemma 5.2's budget and Π(1) ≥ ¾ — VALID.**
   - Hn ≤ u/4.
   - (2d/3)Σ₂ ≤ (2d(d+2)/(3(d−2)))v̄n ≤ Hn/2 ≤ u/8.
   - 4dΣ₂^{1/2} ≤ 4d((d+2)u/(4H(d−2)))^{1/2} ≤ u/8 ⟺ u ≥ 256d²(d+2)/(H(d−2)).
   - g″ = 2/(1−x²) ≤ 8/3 on |x| ≤ ½, so E[ℓ_s] ≤ (2d/3)v_s². Also |ln(1+x)| ≤ 2|x|.
   - The ℓ_s are independent (P-1), so Chebyshev gives ¼.
5. **Thm 3.1's constants and C = max{C_A+1, 3/δ} in Thm 1.1 — VALID.**
   - |𝒞_m| ≤ m(2m)^d. For u ≥ max{ln 2, δ}, m ≤ (u + ln 2)/δ + 1 ≤ 3u/δ. N ≥ 3u/δ implies N ≥ m.
   - ½e^{−C_A u^{1+d}} ≥ e^{−(C_A+1)u^{1+d}} needs u^{1+d} ≥ ln 2, which the paper ensures by taking u₀ ≥ 1.
   - N ≥ Cu ≥ 3u/δ. (R) holds with c/2.
6. **Prop. 3.2's constants C′_A, u′_A — VALID.**
   - Summation by parts. AM–GM gives r²/(2k) + δk/2 ≥ r√δ. Σe^{−δk/2} ≤ 2/δ. Hence 4d e^{−r√δ} ≤ e^{−3u}, and e^{−δT} ≤ e^{−3u}.
   - |∂B| ≤ T(2r+3)^d. T ≤ 4u/δ for u ≥ δ, and 2r+1 ≤ 9u/√δ ⟺ 3u ≥ 2 ln(4d) + 3√δ.
   - |B| ≤ 4·9^d u^{1+d}/δ^{1+d/2}.
   - The defining condition on u′_A forces u > ln 2, which is needed for 2e^{−2u} < e^{−u}.
7. **Prop. 4.2's r, C_C, c_C and Remark 4.3 — VALID WITH FIXES (R1).**
   - Prop. 4.2:
     - The eigenfunction identity holds, and g_n = ρ_r^n f by induction.
     - θ ≤ π/4 < 1, cos θ ≥ 1 − θ²/2 ≥ e^{−θ²}, and (2r+2)² ≥ 2π²/κ, so ρ_r ≥ e^{−κ/2}.
     - η exists by positivity of m_n and stationarity. F and m_n are independent.
     - With n = ⌈(2/κ)(u + ln(1/η))⌉ + 1 we get ηe^{κn/2} > e^u and n ≤ (2/κ)(u + ln(1/η)) + 2, which gives c_C and C_C.
     - ⟨Z^l⟩ = ∞ for l ≥ C_C.
   - Remark 4.3 is false as written. For constant ξ we have W ≡ 1, so p*(β) = ∞, although the stated hypotheses hold.
   - With the non-degeneracy hypothesis added, the argument is correct: ⟨w^l⟩ = c(lβ)/c(β)^l < ∞, then Fatou.
8. **Lemma 2.4 with C_d, C′_d, |Λ_n| ≥ n^d/(2·d!) — VALID.**
   - (i): Hoeffding with range 2 gives 2e^{−m²/(2k)}. For the maximum, Doob's inequality with ⟨e^{θΔ}⟩ ≤ cosh θ ≤ e^{θ²/2}.
   - (ii):
     - For d = 1, ∫|cos φ|^n with ln cos φ ≤ −φ²/2 gives √(2/(πn)).
     - In general, choose a coordinate at each step; Hoeffding gives e^{−t/(2d²)}.
     - max_t t^{d/2}e^{−t/(2d²)} = (d³/e)^{d/2}, attained at t = d³.
   - (iii): N₁ = ⌊N/2⌋ ≥ N/4 for N ≥ 2. Each half is ≤ 2d·C_d·4^{d/2}N^{−d/2}e^{−‖x‖²/(8N)}, so C′_d = 4d·2^d·C_d.
   - (iv): explicit path, binom(k+d−1, d−1) ≥ k^{d−1}/(d−1)!, and a Riemann-sum comparison.
9. **§2.2: the 0–1 argument and the second-moment bound — VALID** (see optional O2 and O9).
   - 0–1 law: W is a finite positive combination of the Y(y,n), each measurable with respect to the slices after time n, so
     Kolmogorov's 0–1 law applies.
   - Second moment:
     - (γ_j − γ′_j)_j has the law of (γ_{2j})_j.
     - P(R ≥ k) = π_d^k, so ⟨(Z^t)²⟩ ≤ (1+λ)(1−π_d)/(1−(1+λ)π_d).
     - α_dλ < 1 ⟺ (1+λ)π_d < 1.
     - L² convergence gives ⟨Z⟩ = 1, hence weak disorder.
10. **Cor. 2.6 and the measurability of f_c — VALID.**
    - Measurability: the projection argument above.
    - dist(x, A) ≤ (b−a)f_c(A, x): the convex combination ȳ lies in A, and |ȳ_i − x_i| ≤ (b−a)ζ_i.
    - The tail bound then follows from Markov's inequality.
11. **Remark 5.7 and the §1.3 density sentence — VALID WITH FIXES (R2).**
    - The Gaussian bound is correct:
      - w(0,0) and W are independent, and Q(W > e^u) ≤ e^{−u} ≤ ½ for u ≥ ln 2, since ⟨W⟩ ≤ 1.
      - The Gaussian lower tail of ξ gives Q(w < e^{−2u}) ≥ e^{−Cu²}.
      - Weak disorder is not needed.
    - The §1.3 sentence is correct: a density bound exp(−cv^{1+d/2}) integrates to Q(Φ < −u) ≤ exp(−c′u^{1+d/2}), which
      contradicts c_C e^{−C_C u}.
    - The other usage claims in the remark are correct:
      - ξ ≤ b is used only through Lemma 2.7.
      - α_dλ < 1 is used only through Cor. 5.6, via η₀, ϑ, ϱ, M₁, M₂ and the cap v̄ ≤ η₀/d.
      - d ≥ 3 is used for α_d < ∞ and for the series.
    - The first sentence is inaccurate:
      - The short-horizon case of the proof of Theorem 5.1 uses Z^N ≥ e^{−D(N+1)}. At N = 0, Z^0 = w(0,0), which is exactly where
        the Gaussian obstruction acts.
      - Lemma 2.7 needs ξ ≥ a, through b − a.
12. **Remark 5.8 (no drift, Theorem B form) — VALID.**
    - (5.7) with Π = y + simple random walk. 𝒮_s − 𝒮′_s has the law of γ_{2s}.
    - Splitting at s = n² gives 2·d!·n^{2−d} + C_d·2^{−d/2}·(2/(d−2))·n^{2−d}, which is the stated constant.
    - η = 0 gives ϑ = α_d. Here Π(1) = 1 and there is no entropy term, so the budget Hn ≤ u/4 suffices.
    - K² ≍ n^{2−d} gives the exponent d, uniformly in N.
    - The sharpness sentence is marked "Heuristically".
13. **Remark 5.9, κ ∈ (½, 1 − 1/d) — VALID.**
    - Σ_s v_s² ≤ Cv̄²s_* ⟺ 2κ > 1.
    - For κ < 1, R(s) ≍ n(s/s_*)^{1−κ}, and Σ_{s>s_*}R(s)^{−d} ≤ Cn^{−d}s_* ⟺ d(1−κ) > 1.
    - d/(d+2) lies in this interval ⟺ d > 2.
    - The constant-drift heuristic is arithmetically consistent: S ≍ n^{(d−1)/(d−2)}/v̄ and the cost v̄n^{(d−1)/(d−2)} ≫ n.
      It is marked heuristic.
14. **Remarks 3.3 and 5.10 (orders β^{−1−d/2}, β^{−2}) — VALID.**
    - Remark 3.3: Jensen gives c(β) ≥ e^{β⟨ξ⟩}; δ = βt₀ and p_δ ≥ p₀. The order β^{−1−d/2} is an upper bound for C′_A
      (optional O10).
    - Remark 5.10, as β ↓ 0:
      - D → 0, H → ln(2d), λ → 0, η₀ → ½, M₁ → 0, M₂ → 1, and v̄ → min{3 ln(2d)(d−2)/(4d(d+2)), 1/(2d)} > 0.
      - n₂ depends only on d, and n₃ → 1.
      - Hence u_D stays bounded and β²c_D has a positive limit.
15. **§6 numerics and the truncation explanation — VALID.**
    - Table: every entry, the products n·E and n²v̄·E, and the local exponents (1.452, 1.655, 1.798) were recomputed from
      `collisions_out.txt`.
    - Plain walks: the omitted tail is Σ_{s>T} q⁰_{2s} ≈ 4(3/(4π))^{3/2}T^{−1/2} ≈ 0.466 T^{−1/2}. This adds 0.12, 0.17, 0.24
      and 0.34 to n·E[L_T]. The corrected values ≈ 0.72, 0.77, 0.81, 0.83 do not decrease, which confirms that the drop at
      n = 64 is a truncation effect, of order T^{−1/2} as stated.
    - Drifted walks: T/s_* = 20 is fixed, so the omitted tail is a fixed fraction of the main term, as stated.
    - v̄ = 1/6 = 1/(2d) is admissible in the proof of Lemma 5.3, which only uses dv̄ ≤ ½ and v̄ ≤ 1 (optional O7).

## Duty 3. Citations (each cited statement compared with the source)
| Citation in the paper | Source read | Result |
|---|---|---|
| [HKLN], §1.1 quote (remark 3 of §1, "p. 3 of the arXiv version") | `data/src/P131/Factorization_discrete_v2.tex`, lines 386–391; `data/pdf/P131.pdf` | Verbatim: a whitespace-normalised string comparison is identical. The remark is on p. 3 of the PDF. |
| [HKLN, Thm 2.1], [Si95, Thm 1] | same TeX, lines 534–539 | HKLN Thm 2.1 is L² convergence of Z^t_{x,s} for α_dλ < 1, and the TeX says it "corresponds to Theorem 1 in [Sinai_95]". Correct. |
| [HKLN, remarks after Thm 2.1], [Bo89] | same TeX, lines 541–556 | The martingale property is credited to Bolthausen there. Correct. |
| [JL25, Thm 2.1] (§1.3, Remark 4.3, §7) | arXiv:2405.04335 TeX | Standing assumption: λ(β) = log E[e^{βω}] < ∞ for all β ≥ 0 (nothing at negative β). p*(β) is defined from sup_n E[W_n^p]. `thm:tail` (Thm 2.1): P(W_∞ > u) ≍ u^{−p*(β)} in weak disorder, with ≍ as described in the paper. W_n excludes the starting site. The abstract states p*(β) ∈ [1+2/d, ∞). Correct. |
| [CH02, Thm 1.5] | authors' revised text (Hu's web page) | d ≥ 3, Gaussian, 0 < β < √(log(1/q_d)), which is the Gaussian L² region: P(log Z_n ≤ β²n/2 − u) ≤ C₁ exp(−u²/C₁) for all u > 0, with C₁ independent of n. Correct. [Mo10], [HKN26] and [BA09] also cite this as Thm 1.5. |
| [Mo10, Prop. 1] | arXiv:0807.1685 TeX | Bounded ξ (in [−1,1]), L² region: Q(log Z_N ≤ Nλ − u) ≤ C exp(−u²/(16Cβ²)) for all N ≥ 1 and u > 0. It is the paper's first proposition. Correct. |
| [LZ22, Prop. 4.1] | arXiv:2005.12706 TeX | First numbered result of §4: for β ∈ (0, β_{L²}), under a concentration inequality for 1-Lipschitz functions with exponent γ > 1, P(log Z^Λ_{N,β}(x) ≤ −t) ≤ c_β exp(−t^γ/c_β), uniformly in N and Λ. Correct. |
| [JN25, Thm 1.2] | arXiv:2410.06801 TeX (`revision2.tex`) | Remark 1.1 is followed by Theorem 1.2 (`thm: lower tail concentration`): under (CONC), which bounded ω satisfy with γ = 2, and p*(β) > 1 + 2/d, P(Z_n ≤ 1/u) ≤ C exp(−(log u)^γ/C) for all u ≥ 1 and n. This is C exp(−v²/C) at u = e^v for bounded ω. Correct. |
| [CTT17, Lemma 3.3 and Prop. 3.4]; "restated in [JN25]" | arXiv:1505.04927 TeX; JN25 TeX | §3 of CTT contains Thm 3.1, Lemma 3.2, Lemma 3.3 (`th:improve`, distance to convex sets) and Prop. 3.4 (`th:conve`: P(f ≤ a−t)P(f ≥ a, \|∇f\| ≤ c) ≤ C₁′exp(−(t/c)^γ/C₂′) for differentiable convex f). JN25 introduces its Theorem E as "taken directly from [CTT17, Lemma 3.3 and Proposition 3.4]". "Essentially contained" is accurate: CTT's constants are unspecified, while Lemma 2.7 has explicit ones. |
| [HKN26, Thm 2.5] | arXiv:2605.09377 TeX | Fifth theorem of §2 (`thm:continuous_Talagrand`): semi-discrete model, Wiener-process noise, β small: Q(Z_0^{y,t} < e^{−u}) < c e^{−u²/c} for all t, u > 0. Correct. |
| [BA09]: "sharp up to multiplicative constants", [Cor. 1], [Lemma 4] | published AIHP version (numdam PDF); arXiv:0704.3758 v1 TeX | Published version: R_ε(T) = −ln Q(Z(T) ≤ e^{(λ−ε)T}). The estimates are stated with ≍ (comparable up to constants). Cor. 1(ii): R_ε(T) ≍ T^{1+d} iff ∫₁^∞ G^{−1/d} < ∞, i.e. a light negative tail. Lemma 4: a path family Λ with range ≥ K₁(1+t)^d and multiplicities ≤ K₂((1+t′)/(1+t))^d. Correct as cited. In arXiv v1 the same statements are Cor. 2 and Lemma 3, but the bibliography cites only the published version. |
| [CGM09] | arXiv:0906.4254 (reprint of the AAP article) | Thm 1.1 concerns directed last-passage percolation (Model 1): (1/n^{d+1}) log P(Z_n ≤ (µ−ε)n) < 0 iff Σ f(2ⁿ)^{−1/d} < ∞. This matches "lower-tail large deviations at speed T^{1+d}". Correct. |
| [Ta95, Thm 4.1.1] | numdam PDF of the IHÉS article | U_A(x) and f_c(A,x) are defined as in the paper. Theorem 4.1.1: ∫exp(f_c²(A,x)/4)dP(x) ≤ 1/P(A). Correct. |
| [Ho63, Thm 2] | not downloaded | Standard: Hoeffding's inequality for bounded summands, exp(−2t²/Σ(b_i−a_i)²). The paper's use (range 2, hence exp(−2m²/(4k))) is correct. |

Bibliographic data: all 13 DOIs resolve to the stated journal, volume, issue, pages and year, and HKN26 matches the arXiv API.
There are two cosmetic differences: the published JL25 title capitalises "Directed Polymers", and Mo10 is published under the name
"Gregorio Moreno", which the entry says.

## Duty 4. Novelty claims
- §1.5 says the following, and it matches `audit_hostile.md` §7 and the coordinator's tags:
  - Theorem 5.1 and the infinite-horizon lower bound (Theorem 1.2) are new "as far as we can tell".
  - The finite-horizon Theorem 3.1 is "the easy half" of BA09/CGM09, and the ballistic-spreading idea has precedents in CGM09 and
    BA09 Lemma 4.
  - Proposition 1.3 is known in sharper form (JL25, Thm 2.1).
  - Lemma 2.7 is essentially in CTT17.
- No novelty is claimed for Remark 5.8 (Theorem B); it is described as the CTT17/JN25 argument with a spread-out start. That is
  more modest than the hostile audit's tag, not less.
- Theorem B′ is not stated.
- Scope is stated wherever results are claimed (abstract, Theorem 1.1, §1.2(ii), Problems 7.1–7.3):
  - densities are not treated;
  - the regime is α_dλ < 1 with bounded ξ;
  - environments unbounded above and weak disorder beyond the L² region are open.
- The abstract's "we prove the right-tail prediction" is qualified in the same sentence ("Reading these predictions for tail
  probabilities on the logarithmic scale").

## Duty 5. Reproducibility of `code/`
- `code/collisions.py` was copied to `/tmp/ptpaper_aud1/` and rerun single-threaded. It took 45 s; the paper says "about one
  minute".
- Its output is byte-identical to `code/collisions_out.txt`.
- The table in §6 matches the output after rounding (see item 15).

## Duty 6. Build, metadata, names
- Build: three pdflatex passes (pdfTeX 1.40.25, TeX Live 2023) on a scratch copy.
  - Pass 1 has only the usual first-pass undefined references, and pass 2 only "Label(s) may have changed".
  - Pass 3 has no warnings, no undefined references and no over- or underfull boxes. The PDF has 16 pages.
- The committed `main.pdf` matches the source:
  - it is byte-identical to the rebuilt PDF except for /CreationDate, /ModDate and /ID (62 differing bytes);
  - the `pdftotext` outputs are identical.
- Metadata (`pdfinfo`): Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is on line 42.
- Acknowledgment: line 660 is exactly the required acknowledgment sentence from the task instructions (not repeated here,
  because of the writing rule). It sits under `\subsection*{Acknowledgments}` and is the last text line before
  `\begin{thebibliography}` (line 662).
- Names: no other company, laboratory, product or agent name occurs in `main.tex`, in the text of `main.pdf`, in `STATUS.md` or
  in `code/`. The only tool string in the PDF is the standard `/PTEX.Fullbanner` (TeX engine and distribution); see optional O8.

## Duty 7. Writing quality
The paper is clear and well organised:
- hypotheses are stated in full at every result, and constants are explicit;
- the interpretation of the conjecture is fixed once (§1.2);
- heuristic statements are labelled as such;
- the logical dependencies are spelled out (§1.6, Remark 5.7).

Notation is consistent apart from the letter κ (optional O1). The remaining remarks are minor wording points (O2–O11).

## Required changes
- **R1 (Remark 4.3, line 355).**
  - Reason: Proposition 4.2 assumes that ξ is non-degenerate. For constant ξ the remark's conclusion p*(β) < ∞ is false.
  - Replace:
    `Suppose that $\la e^{\beta'\xi}\ra<\infty$ for all $\beta'\ge0$, as in \cite{JL25}, and that weak disorder holds.`
  - by:
    `Suppose that $\xi$ is non-degenerate, that $\la e^{\beta'\xi}\ra<\infty$ for all $\beta'\ge0$, as in \cite{JL25}, and that weak disorder holds.`
- **R2 (Remark 5.7, first sentence, line 601).**
  - Reason: the bound w ≥ e^{−D} is also used in the short-horizon case of the proof of Theorem 5.1, and Lemma 2.7 needs
    ξ ≥ a through b − a.
  - Replace:
    `The lower bound $w\ge e^{-D}$ is used only in the spreading step of Lemma~\ref{lem:spread}, and it cannot be dropped.`
  - by:
    `Apart from the boundedness of the coordinates required by Lemma~\ref{lem:T}, the lower bound $w\ge e^{-D}$ is used only in the spreading step of Lemma~\ref{lem:spread} and in the short-horizon case of the proof of Theorem~\ref{thm:upper}, and it cannot be dropped.`

## Optional changes
- **O1.** The letter κ has three meanings: the weight threshold in Prop. 4.2, the local exponent 2/(d+2) in the proof of
  Lemma 5.3(d), and the speed exponent d/(d+2) in Remark 5.9. In §5 the last two are different numbers. Consider renaming the
  local exponent in Lemma 5.3(d), for example to `$\sigma=2/(d+2)$`. There are eight occurrences in step (d), and σ is not used
  elsewhere in §5.
- **O2.** In §2.2, ⟨·⟩ denotes the environment expectation, but R is a random-walk quantity. Replace
  `$\la(Z^t)^2\ra\le(1+\lambda)\la(1+\lambda)^R\ra=$` by `$\la(Z^t)^2\ra\le(1+\lambda)E^{\otimes2}_{0,0}[(1+\lambda)^R]=$`.
- **O3.** Lemma 5.5: replace `be a $\Z^d$-valued process with independent increments` by
  `be a $\Z^d$-valued process with deterministic initial value $\Delta_{t_0}$ and independent increments`. The factorisation
  uses that {Δ_{s₁} = 0} is independent of the later increments; in Cor. 5.6, Δ_n = y − y′ is fixed by the conditioning.
- **O4.** Abstract: "only finitely many moments of $Z$ are finite" could read "$\la Z^l\ra=\infty$ for all large $l$". Moments
  of real order l < C_C may be finite for a continuum of l. The same phrase in §1.3 paraphrases [HKLN] and can stay.
- **O5.** §1.6: "depends only on the environment after time $m$" should read "from time $m$ on", since M^t uses the weights at
  times j ≥ m.
- **O6.** §1.4: "For a fixed finite horizon $T$," could read "For finite horizons $T\to\infty$," because the cited results are
  asymptotic in T.
- **O7.** §6: after "with $\vb=\frac16$", consider adding "(the proof of Lemma~\ref{lem:D2} uses only $d\vb\le\frac12$ and
  $\vb\le1$; the value of $\vb$ in Section~\ref{sec:params} is smaller)".
- **O8.** If no tool banner at all is wanted in the PDF, add `\pdfsuppressptexinfo=-1` to the preamble. This removes
  `/PTEX.Fullbanner`; it is not a company name, so the change is optional.
- **O9.** §2.2: the displayed decomposition of W holds almost surely; consider saying so.
- **O10.** Remark 3.3: "which is of order $\beta^{-1-d/2}$" could read "which is $O(\beta^{-1-d/2})$", since it is an upper bound
  for C′_A.
- **O11.** For `STATUS.md` only: the "not re-read" citations are now checked (this audit). The BA09 numbers refer to the
  published version.

VERDICT: PASS WITH MINOR REVISIONS — required changes R1 (Remark 4.3: add "ξ non-degenerate") and R2 (Remark 5.7: correct the
statement of where w ≥ e^{−D} is used); optional O1–O11.

## Re-review (round 1)
Checked on 2026-12-07 at 18:57 UTC against `REVISIONS.md`, Round 1.

Versions:
- Pre-round source: `/tmp/pt_before_rev.tex`, md5 76e179850c66a64cc521dd50045157db. This is the version audited above.
- New source: `main.tex`, md5 b0efa6cd8d493dcb0d84bb5a74190dd0.
- New PDF: `main.pdf`, md5 c53398fd180bec042ff5278feba535e1.

Diff against the pre-round source:
- There are six hunks, on lines 116, 124, 311, 355, 532 and 601. No lines were added or removed.
- Applying exactly seven string replacements to the pre-round source reproduces the new `main.tex` byte for byte. Nothing else
  changed.
- The seven replacements:
  - R1 (Remark 4.3), my text verbatim.
  - R2 (Remark 5.7), my text verbatim.
  - O3 (Lemma 5.5). Lemma 5.5 is used only conditionally on (y, ω, y′, ω′), where Δ_n = y − y′ is deterministic, so the
    added hypothesis holds where the lemma is applied.
  - O5 (§1.6).
  - O6 (§1.4).
  - O10 (Remark 3.3).
  - "\cite[Corollary~1(ii)]{BA09}" in §1.4. This is correct: in the published BA09, Cor. 1(ii) is the statement
    R_ε(T) ≍ T^{1+d} iff ∫₁^∞ G^{−1/d} < ∞.
- Each inserted sentence is grammatical and mathematically correct.

Build:
- Three pdflatex passes on a scratch copy, all exiting with status 0.
- Pass 1 has only the usual first-pass undefined references, and pass 2 only "Label(s) may have changed" and the rerun note
  for `main.out`.
- Pass 3 has no warnings, no undefined references and no over- or underfull boxes. The PDF has 16 pages.

Committed PDF:
- It matches the new source: it is byte-identical to my rebuild except for /CreationDate, /ModDate and /ID (66 bytes).
- The `pdftotext` outputs are identical.

Unchanged items:
- `pdfinfo` still shows Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- Line 42 (`\author{\NoCaseChange{Curated by Paata Ivanisvili}}`) is unchanged.
- The acknowledgment sentence on line 660 is byte-identical to the pre-round version and is still the last text line before
  `\begin{thebibliography}` (line 662).
- No new names occur.

VERDICT (round 1): PASS.
