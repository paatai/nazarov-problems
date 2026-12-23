# Status — paper/polymer-tails

- Target: polymer-tails (P131-Q3; problem N216). The question is the conjectured tail behaviour of Φ = −ln Z, where Z is the
  limiting point-to-line partition function of the directed polymer in a bounded random environment, as stated in concluding
  remark 3 of §1 of Hurth, Khanin, Navarro Lameda and Nazarov, *On a factorization formula for the partition function of directed
  polymers* (arXiv:2107.12738; J. Stat. Phys. 190 (2023), no. 10, Paper No. 165). The remark is quoted verbatim in §1.1 from
  `data/src/P131/Factorization_discrete_v2.tex`, lines 386–391 (p. 3 of the arXiv PDF); the quotation was compared with the source
  programmatically (whitespace-normalised, identical). The paper restates the model of §2 of the source and its Theorem 2.1
  (Sinai's theorem; lines 534–539), the remarks after it (lines 552–556) and the second-moment bound from its proof (lines 559–577).
- Answer, with the scope of `targets/polymer-tails/AUDIT.md` (coordinator's conclusion, 09:36 PT). The interpretation is fixed:
  statements about tail probabilities on the logarithmic scale.
  - (R) holds for d ≥ 3, ξ bounded and non-degenerate, and α_dλ < 1:
    exp(−Cu^{1+d}) ≤ Q(Φ > u) ≤ 2 exp(−cu^{1+d}) for large u.
  - The lower bound holds for every β with c(β) < ∞, in every dimension. The upper bound also holds for Z^N, uniformly in N.
  - (L) and (M) are false: Q(Φ < −u) ≥ c e^{−Cu} and ⟨Z^l⟩ = ∞ for l ≥ C. This is known in sharper form from Junk–Lacoin,
    CMP 406 (2025), Theorem 2.1, and the paper credits them.
  - **Open:** density versions; weak disorder beyond α_dλ < 1; ξ unbounded above.
  - The abstract, §1.2–§1.3 and §7 all say this. Densities are stated to be not treated (abstract, §1.2, Problem 7.1).
- Paper: `main.tex` / `main.pdf`, **16 pp.**, titled "The right tail of the free energy of directed polymers in weak disorder".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with
    Creator and Producer empty (checked with `pdfinfo`).
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography.
- Written from `targets/polymer-tails/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction_A.md`, `blind_reconstruction_B.md`).
  - Theorem D (Theorem 5.1) follows constructor §5: spreading, the decaying outward drift, Lemma D2, the change of measure,
    Lemma T and the finite-horizon remark.
  - The five optional clarifications of `audit_hostile.md` were applied as follows.
    - P-1: the independence of ℓ_1, …, ℓ_S is stated in the proof of Lemma 5.2.
    - P-2 concerns Theorem B′, which the paper does not state; Theorem 5.1 is already uniform in N.
    - P-3: there is no max{1, ·} in the constants of Lemma 5.3.
    - P-4: Lemma 2.7 (Lemma T) is credited to [CTT17, Lemma 3.3 and Prop. 3.4].
    - P-5: §6 says that both counts are truncated at T = 20s_*, and that this removes a fixed fraction of E[L] in the drifted case.
  - D3 (Corollary 5.6) is proved by blind reconstruction B's route (its Lemmas 3–4: a Fourier bound and binomial moments), not by
    the constructor's renewal argument. Accordingly v̄ = min{3H(d−2)/(4d(d+2)), η₀/d}, and the constructor's t₀, ε₀ are not used.
  - Theorem A (Theorem 3.1) is blind reconstruction A's light-cone proof; the constructor's box proof is Proposition 3.2.
  - Proposition C (Proposition 4.2) is blind reconstruction A's tube proof; Remark 4.3 (p* < ∞) is blind A's observation.
  - Literature tags follow `audit_hostile.md` §7 (L-1 to L-6): Theorem 5.1 and the infinite-horizon Theorem 3.1 are "new as far as
    we can tell"; the finite-horizon form of Theorem 3.1 is partly known; Proposition 4.2 and Lemma 2.7 are known.
- Not claimed: densities; any upper bound for ξ unbounded above or beyond α_dλ < 1; Theorem B′ (not stated). Theorem B appears
  only as Remark 5.8.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the verdict in `AUDIT.md`. "BEYOND" means beyond the verified list:
these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1–1.2 | Verbatim quote; statements (L), (R), (M) on tail probabilities; Φ = −ln Z with Z = w(0,0)W | from the source |
| Thm 1.1 | d ≥ 3, ξ bounded non-degenerate, α_dλ < 1: exp(−Cu^{1+d}) ≤ Q(Φ > u) ≤ 2exp(−cu^{1+d}); upper bound for Z^N for every N, lower bound for N ≥ Cu; C = max{C_A+1, 3/δ}, c = c_D | verified (Thm A + Thm D) |
| Thm 1.2 = Thm 3.1 | Any d ≥ 1, any β with c(β) < ∞, ξ non-degenerate: Q(Φ > u) ≥ ½exp(−C_Au^{1+d}) for u ≥ max{ln 2, δ}, C_A = 2^d(3/δ)^{1+d}ln(1/p_δ); the same for Z^N with N ≥ 3u/δ | verified (Thm A; the light-cone proof of blind A1 is the one written). Infinite horizon NEW as far as we can tell; finite-horizon form partly known (BA09, CGM09). BEYOND: the explicit C_A, u_A and N ≥ 3u/δ |
| Prop. 3.2 | Box version: C′_A = 4·9^d ln(1/p_δ)/δ^{1+d/2} for u ≥ u′_A(d, δ) | verified in substance (constructor's proof of Thm A); explicit constants BEYOND |
| Remark 3.3 | With δ = βt₀ and p₀ = Q(ξ ≤ ⟨ξ⟩ − t₀) > 0 (Jensen: c(β) ≥ e^{β⟨ξ⟩}), C′_A ≤ 4·9^d ln(1/p₀)(t₀β)^{−1−d/2}, of order β^{−1−d/2} as β ↓ 0 | BEYOND |
| Prop. 1.3 = Prop. 4.2, Lemma 4.1 | Weak disorder, any d, any β with c(β) < ∞, ξ non-degenerate: Q(Φ < −u) ≥ c_Ce^{−C_Cu} for all u ≥ 0 and ⟨Z^l⟩ = ∞ for l ≥ C_C, with r = max{1, ⌈π/√(2κ)⌉}, C_C = (2/κ)(2r+1)^d ln(1/p₊) and c_C explicit; tube lemma P(A_n) ≥ ρ_r^n, ρ_r = cos(π/(2r+2)); hence (L), (M) false. After the proposition: ⟨Z⟩ ≤ 1 and Markov give Q(Φ < −u) ≤ e^{−u}, so the left tail is exponential | verified (Prop. C; the tube proof of blind A2 is the one written). KNOWN in sharper form ([JL25, Thm 2.1]). BEYOND: the explicit r, c_C, C_C |
| Remark 4.3 | ⟨e^{β′ξ}⟩ < ∞ for all β′ ≥ 0 and weak disorder ⟹ p*(β) ≤ C_C < ∞ | BEYOND (blind A's observation) |
| Remark 4.4 | Heuristic for the exponent 1 + d/2 | heuristic, no claim |
| Thm 2.1 and remarks after it | Sinai's theorem (L² convergence for α_dλ < 1); sup_t⟨(Z^t)²⟩ ≤ (1+λ)(1−π_d)/(1−(1+λ)π_d); ⟨Z⟩ = 1, so weak disorder; α_dλ < 1 for small β | cited ([Si95, Thm 1]; [HKLN, Thm 2.1 and its proof], checked in the TeX). BEYOND: the derivation of the bound via P(R ≥ k) = π_d^k |
| §2.2 | Kolmogorov 0–1 law for {Z > 0} (time-slice tail σ-field), so weak disorder means Q(Z > 0) = 1 | standard; the argument as written BEYOND |
| Lemmas 2.2, 2.3 | Markov decomposition; replica formula for ⟨F_N²⟩ and for the localised second moments | standard |
| Lemma 2.4 | Walk estimates: (i) 2d e^{−m²/(2k)}; (ii) sup_z q^z_t ≤ C_d t^{−d/2}, C_d = (4d/π)^{d/2} + d(d³/e)^{d/2}; (iii) C′_d = 4d·2^dC_d with Gaussian factor e^{−‖x‖²_∞/(8N)}; (iv) q^y_n ≥ (2d)^{−n} on Λ_n, \|Λ_n\| ≥ n^d/(2·d!) | standard in substance; the explicit constants BEYOND |
| Thm 2.5, Cor. 2.6 | Talagrand's convex-distance inequality [Ta95, Thm 4.1.1]; dist(x, A) ≤ (b−a)f_c(A, x) for compact convex A, and measurability of f_c | Thm 2.5 cited; Cor. 2.6 standard, the measurability argument BEYOND |
| Lemma 2.7 | Lemma T: P(f ≤ m−s)P(G) ≤ exp(−s²/(4K²(b−a)²)) for convex differentiable f | verified (Lemma T / F4); KNOWN ([CTT17, Lemma 3.3 and Prop. 3.4], also restated in [JN25]) |
| Thm 5.1 | d ≥ 3, a ≤ ξ ≤ b, α_dλ < 1: Q(Z^N < e^{−u}) ≤ 2exp(−c_Du^{1+d}) for every N ≥ 0 and u ≥ u_D, and the same for Φ; c_D, u_D explicit in (5.3) | verified (Thm D, including the finite-horizon remark); NEW as far as we can tell. BEYOND: the explicit c_D, u_D and the organisation (short horizons, Fatou) |
| §5.1 | Parameters η₀, ϑ, ϱ, M₁, M₂, v̄, C₁, C₂, C₃, n₂, n₃, u_D, c_D, n, s_*, v_s, Σ₂ ≤ ((d+2)/(d−2))v̄n, Γ, S | BEYOND (renamed and partly new constants) |
| Lemma 5.2 | Spreading to a uniform point of Λ_n, the drifted walks and the change of measure on G_ω: Π(1) ≥ ¾ and Z^N ≥ e^{−D−u/2}F̄_N for every N > n | verified (constructor Steps 1–2, with P-1) |
| Lemma 5.3 | D2: 𝐄[L] ≤ C₃n^{1−d}/v̄, steps (a)–(g) | verified (Lemma D2); the constants C₁, C₂, C₃ and the conditions (5.2) BEYOND |
| Lemmas 5.4, 5.5, Cor. 5.6 | D3: Σ_k P(Σ_{j≤k}(e_j − e′_j) = 0) ≤ (α_d+η²)/(1−η²) for steps with drifts in [−η, η]^d; binomial moments; 𝐄[(1+λ)^L − 1] ≤ M₁𝐄[L] and 𝐄[L(1+λ)^L] ≤ M₂𝐄[L] | D3 verified (constructor's renewal proof); the route written (blind B's Lemmas 3–4) and η₀, ϑ, ϱ, M₁, M₂ BEYOND |
| Remark 5.7 | Where the hypotheses are used; Gaussian ξ: Q(Φ > u) ≥ ½Q(w(0,0) < e^{−2u}) ≥ ½e^{−Cu²}, so no exponent > 2 | BEYOND |
| Remark 5.8 | No drift: 𝐄[L] ≤ (2·d! + 2^{1−d/2}C_d/(d−2))n^{2−d}, giving exponent d uniformly in N (Theorem B) | Theorem B verified (constructor; blind B1); this proof and the constant BEYOND; the sentence on the limit of this version is heuristic |
| Remark 5.9 | Speed profile v̄(1+s/s_*)^{−κ}: the analogues of (5.4) and (5.10) hold exactly when 2κ > 1 and d(1−κ) > 1; κ = d/(d+2) | BEYOND; the constant-drift comment is marked heuristic |
| Remark 5.10 | β ↓ 0 with the law of ξ fixed: u_D stays bounded and c_D is of order β^{−2} | BEYOND |
| §6 | Monte Carlo of 𝐄[L_T], d = 3, n = 8, 16, 32, 64, T = 120n; local exponents 1.45, 1.65, 1.80 for the drifted walks | evidence only (no proof uses it); BEYOND |
| §7 | Problems 7.1–7.4: densities; weak disorder beyond α_dλ < 1; ξ unbounded above; constants | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Corollary 5.6 (D3) by the route of blind reconstruction B: Lemma 5.4 (Fourier bound for the returns of the difference of two
   independently drifted walks with drifts in [−η, η]^d) and Lemma 5.5 (binomial moments for a process with independent increments).
   This includes the constants η₀, ϑ, ϱ, M₁, M₂, the bound (5.1) 1 − ϱ ≥ (1 − λα_d)/2, and the resulting condition dv̄ ≤ η₀.
2. Lemma 5.3 (D2) as written: the constants C₁ = (1+2d)2^{d/2}C′_d, C₂ = (64πd)^{d/2}C₁/|𝔹| and C₃, the conditions (5.2) defining n₂,
   the growth bound (5.10) for R(s), the tail bound Σ_{s>s_*}e^{−s/4} ≤ 5e^{−n/4}, and the post-drift sum
   Σ_r min{m, C_d r^{−d/2}} ≤ (2 + 2C_d/(d−2))m^{1−2/d}.
3. The organisation of the proof of Theorem 5.1 and its constants: Lemma 5.2 for every N > n, the short-horizon case N ≤ n, the good
   set with K² = 64β²M₂P̂, Lemma 2.7 with m = −ln 4 and s = u/2 − D − ln 4 ≥ u/4, Fatou's lemma for the infinite horizon, and the
   explicit u_D, c_D in (5.3).
4. Lemma 5.2's budget: Hn + Γ ≤ u/2 with v̄ ≤ 3H(d−2)/(4d(d+2)) and u ≥ 256d²(d+2)/(H(d−2)), and Π(1) ≥ ¾.
5. Theorem 3.1's explicit constants (C_A, u_A = max{ln 2, δ}, horizon N ≥ 3u/δ), and the constant C = max{C_A+1, 3/δ} in Theorem 1.1.
6. Proposition 3.2's constants C′_A = 4·9^d ln(1/p_δ)/δ^{1+d/2} and u′_A.
7. Proposition 4.2's explicit r, C_C, c_C, and Remark 4.3 (p*(β) ≤ C_C).
8. Lemma 2.4 with the explicit constants C_d, C′_d and the bound |Λ_n| ≥ n^d/(2·d!).
9. §2.2: the Kolmogorov 0–1 argument for weak disorder and the derivation of the second-moment bound
   (1+λ)(1−π_d)/(1−(1+λ)π_d).
10. Corollary 2.6, including the measurability of f_c(A, ·) for compact A.
11. Remark 5.7: the Gaussian obstruction ½e^{−Cu²}, and the sentence in §1.3 that Proposition 1.3 refutes the density form of the
    left-tail prediction.
12. Remark 5.8: the no-drift bound with its constant (Theorem B in this form); the sharpness sentence is flagged as heuristic.
13. Remark 5.9: the admissible range κ ∈ (½, 1 − 1/d) of the speed exponent; the constant-drift comment is flagged as heuristic.
14. Remarks 3.3 and 5.10: the orders β^{−1−d/2} and β^{−2} of the constants as β ↓ 0.
15. §6: the numerics (evidence only), including the explanation of the plain-walk decrease at n = 64 as a truncation effect.

## References
Fourteen items.
- Checked against sources kept in /tmp (arXiv TeX, not in the repository) or in `data/src/` (git-ignored):
  - [HKLN] (`data/src/P131/Factorization_discrete_v2.tex`): the quote (lines 386–391), the model, Theorem 2.1 (lines 534–539),
    the remarks after it (lines 552–556) and the second-moment computation in its proof (lines 559–577).
  - [JL25] (arXiv:2405.04335 TeX): the standing assumption λ(β) < ∞ for all β ≥ 0 (no assumption at −∞), the definition of
    p*(β) as inf{p > 0 : sup_n E[(W_n)^p] = ∞}, Theorem 2.1 (`thm:tail`: P(W_∞ > u) ≍ u^{−p*(β)} in weak disorder), and the
    abstract's p*(β) ∈ [1 + 2/d, ∞).
  - [LZ22] (arXiv:2005.12706 TeX): Proposition 4.1 and its assumption (concentration for Lipschitz functions with exponent γ > 1).
  - [CH02, Thm 1.5], [Mo10, Prop. 1], [JN25, Thm 1.2], [HKN26, Thm 2.5], [BA09, Cor. 1 and Lemma 4], [CGM09] and
    [CTT17, Lemma 3.3 and Prop. 3.4]: statements as checked and quoted in `audit_hostile.md` §7 (L-1 to L-6); not re-read.
  - [Ta95, Thm 4.1.1], [Si95, Thm 1], [Ho63]: standard statements, as cited in [HKLN] and [CTT17]; not re-read.
- Bibliographic data checked on Crossref (DOI lookups) and the arXiv API:
  - [BA09] AIHP 45 (2009), no. 3, 770–792, doi:10.1214/08-AIHP185 (arXiv:0704.3758).
  - [Bo89] CMP 123 (1989), no. 4, 529–534, doi:10.1007/BF01218584.
  - [CGM09] AAP 19 (2009), no. 2, 826–862, doi:10.1214/08-AAP535.
  - [CH02] PTRF 124 (2002), no. 3, 431–457, doi:10.1007/s004400200213.
  - [CTT17] AoP 45 (2017), no. 4, 2154–2209, doi:10.1214/16-AOP1109.
  - [HKLN] JSP 190 (2023), no. 10, Paper No. 165, doi:10.1007/s10955-023-03172-w (arXiv:2107.12738).
  - [HKN26] arXiv:2605.09377 (title and authors from the arXiv API; submitted 10 May 2026; preprint).
  - [Ho63] JASA 58 (1963), no. 301, 13–30, doi:10.1080/01621459.1963.10500830.
  - [JL25] CMP 406 (2025), no. 3, Paper No. 48, doi:10.1007/s00220-025-05246-0 (arXiv:2405.04335).
  - [JN25] Probab. Math. Phys. 6 (2025), no. 3, 819–856, doi:10.2140/pmp.2025.6.819 (arXiv:2410.06801).
  - [LZ22] AIHP 58 (2022), no. 1, 65–104, doi:10.1214/21-AIHP1173 (arXiv:2005.12706).
  - [Mo10] J. Theoret. Probab. 23 (2010), no. 2, 466–477, doi:10.1007/s10959-008-0203-5 (arXiv:0807.1685, as G. Moreno Flores).
  - [Si95] Fund. Math. 147 (1995), no. 2, 173–180, doi:10.4064/fm-147-2-173-180.
  - [Ta95] Publ. Math. IHÉS 81 (1995), 73–205, doi:10.1007/BF02699376.

## Reproducibility (`code/`)
`code/collisions.py` (d = 3, v̄ = 1/6, T = 20s_* = 120n, 20000 pairs per row, seed 20261207) runs single-threaded in about
45 s; its output is `code/collisions_out.txt`. A rerun reproduced the file exactly. It estimates the truncated collision numbers
𝐄[L_T] of §6 for simple random walks and for the drifted walks of §5, both started at independent uniform points of Λ_n. The
initial offset is integrated out exactly (its law is computed by FFT), and only the difference walk is simulated. Evidence only;
no proof depends on it.

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 b0efa6cd…, main.pdf md5 c53398fd…,
16 pp.). The required changes of both audits (R1, R2, identical in both) are applied, with five optional ones (see `REVISIONS.md`). The
seven citations marked "not re-read" above were checked by both paper audits. Marked final 2026-12-07 10:59 PT.

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 cd0a85c79a5569b8e560beefd20f79d2 (before: b0efa6cd8d493dcb0d84bb5a74190dd0), `main.pdf` 16 pages, md5 bc5e5fad29983ef2b25956dd388e7628 (before: c53398fd180bec042ff5278feba535e1); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
