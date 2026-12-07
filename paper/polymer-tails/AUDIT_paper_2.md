# Paper audit 2 (independent) — paper/polymer-tails

**Status: COMPLETE (started 2026-12-07 about 18:20 UTC; finished 18:54 UTC). All seven duties done; verdict PASS WITH MINOR
REVISIONS (R1, R2). Re-review round 1 (18:58 UTC): R1 and R2 applied correctly; PASS.**

Paper audited: `paper/polymer-tails/main.tex` (md5 76e179850c66a64cc521dd50045157db) / `main.pdf` (md5
bbe170b699968c7ce902aed115c58c0d, 16 pp.), "The right tail of the free energy of directed polymers in weak disorder", with
`STATUS.md` (md5 59f22e6d1a723dd79d5c49e514b6f299) and `code/`. Verified list: `targets/polymer-tails/AUDIT.md` (coordinator's
conclusion, 09:36 PT). Sources read: `NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction_A.md`,
`blind_reconstruction_B.md`. I did not read `AUDIT_paper_1.md`. Scratch: `/tmp/pa2/` only (third-party sources in
`/tmp/pa2/src/`). No git write command was run.

Equation numbers below are those of the compiled paper: (2.2) bounds e^{−D} ≤ w ≤ e^{D′}, (5.1) bound on 1 − ϱ, (5.2) conditions
defining n₂, (5.3) u_D and c_D, (5.4) bound on Σ₂, (5.5) mixture identity, (5.6) comparison Z^N ≥ e^{−D−u/2}F̄_N, (5.7) spreading,
(5.8)–(5.9) steps (a)–(b) of Lemma 5.3, (5.10) growth of R, (5.11) reduction.

## Summary

The mathematics is correct. Every theorem, proposition, lemma and corollary stays within the verified list of `AUDIT.md` (Theorems A,
B, D, Proposition C, Lemmas D2, D3, T), and everything beyond it is flagged in `STATUS.md`. I checked all proofs of §§2–5 line by
line, including every explicit constant of §5, and found no error. Two statements in remarks need a small correction: Remark 4.3
omits the hypothesis that ξ is non-degenerate (R1), and the first sentence of Remark 5.7 says that the lower bound w ≥ e^{−D} is used
"only" in Lemma 5.2, but it is also used in the short-horizon case of the proof of Theorem 5.1 (R2). All 14 references were checked:
10 against the source itself; Carmona–Hu and Sinai against independent restatements, because their texts could not be downloaded
here; Bolthausen (martingale property) and Hoeffding (Theorem 2) against their standard statements and restatements. All cited
statements, theorem numbers and bibliographic data are correct. Numerics, build and metadata pass.

## Duty 1 — statements against the verified list; proofs line by line

**Statements.** Theorem 1.1 = Theorems A + D of `AUDIT.md`, with the same hypotheses (d ≥ 3, ξ bounded and non-degenerate,
α_dλ < 1) and the same finite-horizon forms. Theorem 1.2 = Theorem 3.1 = Theorem A (any d, any β with c(β) < ∞, ξ non-degenerate).
Proposition 3.2 is the constructor's box version of A. Proposition 1.3 = Proposition 4.2 = Proposition C (Lemma 4.1 is the tube
lemma of blind A2). Lemma 2.7 = Lemma T. Theorem 5.1 = Theorem D. Lemma 5.3 = D2; Lemmas 5.4, 5.5 and Corollary 5.6 = D3. Remark 5.8
= Theorem B. No statement is stronger than its verified counterpart. The only statement with no verified counterpart is Remark 4.3
(p*(β) ≤ C_C), which STATUS.md marks BEYOND; see R1. Problems 7.1–7.4 claim nothing.

**Proofs checked line by line** (the 15 BEYOND items are treated individually under Duty 2):

- §2. Lemma 2.4 (i)–(iv) with C_d, C′_d and |Λ_n| ≥ n^d/(2·d!); Hoeffding and the Doob maximal bound in (i) (ranges of length 2,
  so exp(−2m²/(4k))). §2.2: the Markov decomposition of W at time n, the tail-event argument, the second moment
  E[(1+λ)^R] = (1−π_d)/(1−(1+λ)π_d) with P(R ≥ k) = π_d^k, and α_dλ < 1 ⇔ (1+λ)π_d < 1. Lemmas 2.2, 2.3 (replica formula, both
  identities). Theorem 2.5 against the source (Duty 3). Corollary 2.6: dist(x, A) ≤ (b−a)f_c(A, x) via the convex combination
  ȳ = Σθ_k y^k ∈ A, and the measurability of f_c(A, ·) for compact A (U_A(x) is determined by the finitely many Borel sets
  π_J^{−1}(π_J(A)), J = {i : ζ_i = 0}). Lemma 2.7: A = {f ≤ m − s} ∩ [a,b]^I is compact and convex, G is closed because a convex
  differentiable function is C¹, and the gradient inequality gives G ⊂ {dist(·, A) ≥ s/K}.
- §3. Theorem 3.1 (light cone of at most 2^d m^{1+d} sites, independence of the rest, mean at most one) and Proposition 3.2 with
  their explicit constants; Remark 3.3 (Jensen: c(β) ≥ e^{β⟨ξ⟩}).
- §4. Lemma 4.1: the eigenfunction ∏cos(αx_i) with α = π/(2r+2) and eigenvalue ρ_r = cos α, and g_n = ρ_r^n f by induction.
  Proposition 4.2: the choice of κ and r, p₊ < 1, the existence of η with Q(min_{K_{r+1}} Z^∞_{y,0} ≥ η) ≥ ½, and the constants
  C_C, c_C; ⟨Z^l⟩ = ∞ for l ≥ C_C. Remark 4.3: correct only for non-degenerate ξ (R1).
- §5.1. The parameters: 1 − ϱ = ((1−λα_d) − (1+λ)η₀²)/(1−η₀²) ≥ (1−λα_d)/2 by the choice of η₀, which is (5.1); dv̄ ≤ η₀ ≤ ½;
  n ≥ n_D ≥ 6 and n ≥ u/(8H) for u ≥ u_D; Σ₂ ≤ ((d+2)/(d−2))v̄n by comparison with the integral, since 2d/(d+2) > 1.
- Lemma 5.2. Mixture identity (5.5); spreading Z^{y,n} ≥ e^{−D(n+1)}(2d)^{−n} = e^{−D−Hn}; ℓ_s = ln(1 ± x_i) with |x_i| ≤ ½,
  E[ℓ_s] = (1/(2d))Σg(x_i) ≤ (2d/3)v_s² from g″ ≤ 8/3, |ℓ_s| ≤ 2dv_s, Chebyshev gives P(G_ω^c) ≤ ¼; the likelihood ratio on the
  first S increments is e^{−Σℓ_s}; the budget Hn ≤ u/4, (2d/3)Σ₂ ≤ Hn/2 ≤ u/8 (from v̄ ≤ 3H(d−2)/(4d(d+2))) and 4dΣ₂^{1/2} ≤ u/8
  (from u ≥ 256d²(d+2)/(H(d−2))), so Hn + Γ ≤ u/2.
- Lemma 5.3, steps (a)–(g). (a) P(y − y′ = z) ≤ 1/|Λ_n| ≤ 2·d!·n^{−d}. (b) The Bernoulli decomposition, P(N_s < s/2) ≤ e^{−s/4}
  (2s Bernoulli variables with means ≥ 1 − dv̄ ≥ ½), N_s ∈ [s/2, 2s] gives the factor 2^{d/2} and exp(−‖·‖²/(16s)),
  E[U | ω, ω′] = (ω′ − ω)R(s), the coordinate Hoeffding bound 2e^{−t²/(4s)}, and the split giving (1+2d)exp(−‖z−m‖²/(64s)); so
  C₁ = (1+2d)2^{d/2}C′_d. (c) The density of ω′ − ω is at most 1/|𝔹|, and the Gaussian integral gives C₂ = (64πd)^{d/2}C₁/|𝔹|.
  (d) ∫₀^s v = ((d+2)/2)n[(1+s/s_*)^{2/(d+2)} − 1], the constant (1 − e^{−κ ln 2})/κ ≥ ln 2 − κ(ln 2)²/2 ≥ ⅓ for κ ≤ ⅖, and
  v̄ ≤ 1 ≤ n/6 give (5.10); (S/s_*)^{2/(d+2)} ≥ 6n^{1/(d−2)} gives R(S) ≥ n^{(d−1)/(d−2)}. (e) Σ_{s>s_*}(s/s_*)^{−2d/(d+2)} ≤
  1 + ((d+2)/(d−2))s_* ≤ (2d/(d−2))s_* since s_* ≥ 1, and Σ_{s>s_*}e^{−s/4} ≤ e^{−s_*/4}/(1 − e^{−1/4}) ≤ 5e^{−n/4} (s_* ≥ n).
  (f) m_S ≤ 2C₂n^{−d(d−1)/(d−2)} ≤ 1 by (5.2); Σ_r min{m, C_d r^{−d/2}} ≤ (2 + 2C_d/(d−2))m^{1−2/d} with r₀ = ⌈m^{−2/d}⌉.
  (g) The sum of (e) and (f), with 5e^{−n/4} ≤ n^{1−d} and v̄ ≤ 1, gives exactly the stated C₃.
- Lemma 5.4, Lemma 5.5 and Corollary 5.6 (the D3 route of blind reconstruction B): checked completely; see item 1 under Duty 2.
- Proof of Theorem 5.1. Short horizons: Z^N ≥ e^{−D(N+1)} and D(n+1) ≤ u/4 + u/4. Long horizons: the reduction (5.11) with
  s = u/2 − D − ln 4 ≥ u/4; Var(F̄_N) = E_{Π⊗Π}[(1+λ)^{L_{(n,N]}} − 1] ≤ M₁P̂ (monotone integrand, Π ≤ Π̃, Corollary 5.6);
  f = ln F̄_N is a convex smooth function on all of ℝ^I with ∂f/∂ξ(x,t) = βμ_N(γ_t = x), so |∇f|² = β²O_N, and
  ⟨F̄_N²O_N⟩ ≤ M₂P̂ by the second replica identity; Q(F̄_N < ¼) ≤ 4M₁P̂ ≤ ¼ by n ≥ n₃, and Markov with K² = 64β²M₂P̂ gives the
  second ¼, so Q(G) ≥ ½; Lemma 2.7 with m = −ln 4; and u²/(64K²(b−a)²) ≥ c_Du^{1+d} with exactly the c_D of (5.3). Infinite
  horizon: {Z < e^{−u}} ⊂ liminf_N{Z^N < e^{−u}} up to a null set, and Fatou.
- Theorem 1.1 from Theorems 3.1 and 5.1: C = max{C_A + 1, 3/δ} works because u₀ ≥ 1 gives ½e^{−C_Au^{1+d}} ≥ e^{−(C_A+1)u^{1+d}},
  and N ≥ Cu implies N ≥ 3u/δ; c ≤ C holds automatically.

**Issues found:** R1 (Remark 4.3) and R2 (Remark 5.7), see below; optional clarifications O1–O7.

**Verdict: PASS after R1 and R2.**

## Duty 2 — the 15 statements beyond the verified list (blind check)

| # | Statement | Verdict |
|---|---|---|
| 1 | Corollary 5.6 via Lemmas 5.4, 5.5; η₀, ϑ, ϱ, M₁, M₂, (5.1), dv̄ ≤ η₀ | VALID |
| 2 | Lemma 5.3: C₁, C₂, C₃, (5.2), (5.10), 5e^{−n/4}, post-drift sum | VALID |
| 3 | Organisation of the proof of Theorem 5.1; u_D, c_D | VALID |
| 4 | Lemma 5.2: budget Hn + Γ ≤ u/2, Π(1) ≥ ¾ | VALID |
| 5 | Theorem 3.1 constants; C = max{C_A+1, 3/δ} in Theorem 1.1 | VALID |
| 6 | Proposition 3.2 constants C′_A, u′_A | VALID |
| 7 | Proposition 4.2 constants; Remark 4.3 | VALID WITH FIXES (R1) |
| 8 | Lemma 2.4 constants C_d, C′_d, \|Λ_n\| ≥ n^d/(2·d!) | VALID |
| 9 | §2.2: 0–1 argument; second-moment bound | VALID (optional O1, O5) |
| 10 | Corollary 2.6 with measurability of f_c(A, ·) | VALID (optional O6) |
| 11 | Remark 5.7 Gaussian obstruction; §1.3 density-refutation sentence | VALID WITH FIXES (R2) |
| 12 | Remark 5.8: no-drift bound and constant | VALID |
| 13 | Remark 5.9: κ ∈ (½, 1 − 1/d) | VALID |
| 14 | Remarks 3.3, 5.10: orders β^{−1−d/2}, β^{−2} | VALID |
| 15 | §6 numerics and the truncation explanation | VALID (Duty 5) |

Notes on the items.

1. **D3, checked completely.** Lemma 5.4: φ_ε(θ) = (1/d)Σ(cos θ_i + iε_i sin θ_i); |φ_ε|² = φ₀² + ((1/d)Σε_i sin θ_i)² ≤
   φ₀² + η²s̄²; (c̄, s̄) is an average of unit vectors, so c̄² + s̄² ≤ 1, and c̄ ≥ |φ₀| gives s̄² ≤ 1 − φ₀², hence |φ_ε|² ≤ ψ² =
   1 − (1−η²)(1−φ₀²). Fourier inversion for the independent differences (the characteristic function of −e′_j is the conjugate)
   bounds the k-th probability by (2π)^{−d}∫ψ^{2k}; ψ < 1 almost everywhere because η < 1; summing,
   ψ²/(1−ψ²) = (φ₀²/(1−φ₀²) + η²)/(1−η²), and (2π)^{−d}∫φ₀²/(1−φ₀²) = Σ_{t≥1}q⁰_{2t} = α_d by monotone convergence. Lemma 5.5: the
   factorisation P(Δ_{s₁} = … = Δ_{s_k} = 0) = P(Δ_{s₁} = 0)∏P(Δ_{s_{l+1}} = Δ_{s_l}) over disjoint blocks of increments (this uses
   that Δ_{t₀} is independent of the increments; it is deterministic in the application, see O4), E[binom(L, k)] ≤ E[L]ϑ^{k−1},
   and the two series λE[L]/(1−λϑ) and (1+λ)E[L]/(1−λϑ)². Corollary 5.6: conditionally on (y, ω, y′, ω′) the walks are independent
   with independent increments, Δ_n = y − y′ is deterministic, every drift dv_{j−n}ω lies in [−η₀, η₀]^d because |ω_i| ≤ 1 and
   dv̄ ≤ η₀, Lemma 5.4 gives ϑ = (α_d+η₀²)/(1−η₀²), and ϱ = λϑ < 1 by (5.1); 𝐄[L | ·] < ∞ almost surely since 𝐄[L] < ∞. The
   constants M₁ = λ/(1−ϱ), M₂ = (1+λ)/(1−ϱ)² are those of Lemma 5.5.
2. All constants agree with the computation recorded under Duty 1 (steps (a)–(g)).
3. Short horizon, reduction, variance, gradient, good set, concentration and Fatou are correct as organised; u_D covers every
   condition used (n ≥ n_D, n ≥ u/(8H), s ≥ u/4, the budget of Lemma 5.2).
4. Correct as written (Duty 1).
5. Correct; the constant C needs u₀ ≥ 1, which the paper states.
6. Correct as written.
7. The constants r = max{1, ⌈π/√(2κ)⌉}, C_C and c_C are correct. Remark 4.3 is false as stated for degenerate ξ: if ξ is a.s.
   constant, then w ≡ 1, W = 1, every moment is finite and p*(β) = ∞. The proof uses Proposition 4.2, which assumes non-degenerate ξ.
   Fix: R1.
8. Correct as written.
9. Correct. The bracket ⟨·⟩ in "⟨(1+λ)^R⟩" denotes the expectation over the environment elsewhere in the paper, but here it is an
   expectation over the two walks (O1). The limits Y(y, n) exist only almost surely, so {W > 0} is a tail event up to a null set
   (O5); the 0–1 conclusion is unaffected.
10. Correct; see O6 for the wording of Theorem 2.5.
11. The Gaussian obstruction is correct: Z = w(0,0)W with W independent of w(0,0), Q(W > e^u) ≤ e^{−u} ≤ ½ for u ≥ ln 2, and
    Q(w(0,0) < e^{−2u}) ≥ e^{−Cu²}; it holds for every β > 0. The §1.3 sentence is correct: a density bound exp(−cv^{1+d/2}) at −v
    integrates to Q(Φ < −u) ≤ C′exp(−c′u^{1+d/2}), which contradicts Q(Φ < −u) ≥ c_Ce^{−C_Cu}. But the first sentence of the same
    remark is inaccurate: the short-horizon case of the proof of Theorem 5.1 uses Z^N ≥ e^{−D(N+1)}, which is the bound w ≥ e^{−D}.
    Fix: R2.
12. With no drift, P(γ_t = γ′_t) ≤ min{2·d!·n^{−d}, C_d(2r)^{−d/2}} at t = n + r, and splitting at r = n² gives
    𝐄[L] ≤ (2·d! + 2^{1−d/2}C_d/(d−2))n^{2−d}; with ϑ = α_d (Lemma 5.4 at η = 0) the proof of Theorem 5.1 gives exponent d. The
    sharpness sentence is correctly flagged as heuristic.
13. Σv_s² < ∞ needs 2κ > 1, and the drift-stage sum Σ_{s>s_*}(s/s_*)^{−d(1−κ)} ≍ s_* needs d(1−κ) > 1; the interval is non-empty for
    d ≥ 3 and contains d/(d+2). The constant-drift comment is flagged as heuristic.
14. Remark 3.3: p_δ ≥ p₀ gives the stated bound. Remark 5.10: with the law of ξ fixed, D → 0, λ → 0, η₀ → ½, ϱ → 0, M₁ → 0,
    M₂ → 1, and v̄, H, C₃, n_D stay bounded, so u_D stays bounded and c_D is of order β^{−2}.
15. See Duty 5.

**Verdict: all 15 items VALID; items 7 and 11 need the fixes R1 and R2.**

## Duty 3 — citations

Sources were downloaded to `/tmp/pa2/src/` (arXiv TeX or PDF, and journal PDFs where freely available); the HKLN TeX is the
git-ignored copy in `data/src/P131/`. All 13 DOIs were resolved through the public DOI metadata service: authors, titles,
journals, volumes, issues, pages or article numbers, and years all agree with the bibliography. HKN26 (arXiv:2605.09377) has
the title and authors given.

| Cited statement (paper) | Source checked | Verdict |
|---|---|---|
| Quotation of HKLN, "Section 1, remark 3, p. 3 of the arXiv version" (§1.1) | HKLN TeX lines 386–391; arXiv PDF p. 3 | verbatim (identical after whitespace normalisation, 831 characters); location correct |
| HKLN work for d ≥ 3, α_dλ < 1; starting site included | HKLN §2 and expansion of Z^t_{x,s} over s ≤ i₁ < … ≤ t | correct |
| L² convergence for α_dλ < 1: [Si95, Thm 1], restated as [HKLN, Thm 2.1]; sup_t⟨(Z^t)²⟩ < ∞ from "Thm 2.1 and its proof" | HKLN Theorem 2.1 and its proof ("corresponds to Theorem 1 in [Sinai_95]") | correct. Sinai's paper itself could not be downloaded (publisher site behind a bot check); the attribution rests on HKLN's own statement |
| Martingale property [Bo89], [HKLN, remarks after Thm 2.1] | HKLN remark after Theorem 2.1 (Bolthausen; filtration σ(ξ(y,u): s ≤ u ≤ t)); JL25 also attributes it to Bolthausen 1989. Bo89 itself not downloaded (standard result) | correct |
| [JL25, Thm 2.1]: if ⟨e^{β′ξ}⟩ < ∞ for all β′ ≥ 0 and weak disorder, then Q(W > u) ≍ u^{−p*(β)}; definition of p*; "they state that p*(β) ∈ [1+2/d, ∞)"; W^β_n, W^β_∞ without the starting site | JL25 final TeX: assumption (expomoment), Theorem 2.1 (thm:tail), definition of ≍, abstract and introduction, H_n = Σ_{i=1}^n | correct |
| [CH02, Thm 1.5]: Gaussian, L² region, Q(W_N ≤ e^{−u}) ≤ Cexp(−u²/C) uniformly in N; Remark 5.7 "compare" | not downloadable here (publisher page behind a bot check, no preprint found). Corroborated independently by Mo10 ("Carmona and Hu [CH], Theorem 1.5, … gaussian environments"), HKN26 ("[CarmonaHu, Theorem 1.5]", with the condition e^{β²}q < 1, i.e. the L² region), and BA09 (journal version, d ≥ 3, small variance, Gaussian lower tail) | consistent; theorem number confirmed by two sources |
| [Mo10, Prop. 1]: bounded environments, L² region | Mo10 arXiv TeX: Proposition 1, Q(log Z_N ≤ Nλ − u) ≤ Cexp(−u²/(16Cβ²)) for all N ≥ 1, u > 0, environments in [−1, 1] | correct |
| [LZ22, Prop. 4.1]: concentration exponent γ > 1, L² region, cexp(−u^γ/c) uniformly in N | LZ22 arXiv TeX: Proposition 4.1 (left-tail estimate), uniform in N and Λ, for β < β_{L²}; β_{L²} is the L² region | correct |
| [JN25, Thm 1.2]: beyond L², p*(β) > 1+2/d, bounded environments, Cexp(−u²/C) | JN25 TeX (revision 2): Theorem 1.2 (after Remark 1.1) under (CONC), which holds for bounded environments with γ = 2 | correct |
| Lemma 2.7 "also restated in [JN25]" | JN25 Theorem E, "taken directly from [CTT17, Lemma 3.3 and Proposition 3.4]" | correct |
| [HKN26, Thm 2.5]: semi-discrete model, Gaussian noise, small β, Q(Z_0^{y,t} < e^{−u}) < ce^{−u²/c} for all t, u > 0 | HKN26 arXiv TeX: Theorem 2.5 (fifth theorem of §2), verbatim | correct |
| [BA09]: lower-tail LD of ln Z_T at scale T, rate sharp up to multiplicative constants; [BA09, Cor. 1]: rate T^{1+d} for a light negative tail; [BA09, Lemma 4]: ballistically spreading paths | journal version (AIHP 45 (2009) 770–792, free PDF): Corollary 1(ii) (R_ε(T) ≍ T^{1+d} iff ∫^∞G^{−1/d} < ∞); Lemma 4 (paths Λ with \|S_Λ(t)\| ≥ K₁(1+t)^d and multiplicities n_Λ(t′, t, x) ≤ K₂(1+t′)^d/(1+t)^d) | correct for the journal version. The arXiv v1 numbers these Corollary 2 and Lemma 3; the paper cites the journal, so no change is needed (O7 suggests "Corollary 1(ii)") |
| [CGM09]: directed last-passage percolation, lower-tail LD at speed T^{1+d} | CGM09 arXiv reprint of the journal version: Theorem 1.1 (Model 1, speed n^{d+1}, iff condition (16)) | correct |
| "the easy half of the finite-horizon estimates of [BA09, CGM09]" | BA09 p. 772: for weights bounded below "it is not hard to show" the order T^{1+d}; CGM09 §1, the analogous easy direction for first-passage percolation | fair description |
| [Ta95, Thm 4.1.1] (Theorem 2.5) and the definition of U_A(x), f_c | Ta95 (free PDF): §4.1, U_A(x) = {s ∈ {0,1}^N : ∃y ∈ A, s_i = 0 ⇒ x_i = y_i}, (4.1.2) ∫exp(¼f_c²(A, x))dP ≤ 1/P(A) | correct |
| [CTT17, Lemma 3.3 and Prop. 3.4] (Lemma 2.7, §1.5) | CTT17 arXiv TeX, §3 (shared counter): Lemma 3.3 = convex-set concentration ⇔ (D2); Proposition 3.4 = P(f ≤ a − t)P(f ≥ a, \|∇f\| ≤ c) ≤ C′₁exp(−(t/c)^γ/C′₂) for convex differentiable f | correct; Lemma 2.7 is the case γ = 2 with Talagrand's constants |
| [Ho63, Thm 2] (Lemma 2.4(i)) | standard statement of Hoeffding's Theorem 2: P(S − ES ≥ t) ≤ exp(−2t²/Σ(b_i − a_i)²) for independent a_i ≤ X_i ≤ b_i (source not downloaded) | correct |

**Verdict: PASS.** No cited statement is misquoted, mis-numbered or attributed to the wrong source.

## Duty 4 — novelty and scope

- The only novelty claim is in §1.5: "As far as we can tell, the upper bound of Theorem 1.1 (Theorem 5.1) and the lower bound of
  Theorem 1.2 for the infinite-horizon quantity Φ are new". This matches the hostile audit's literature verdict ("New as far as we
  can tell: Theorem D, Theorem B, Theorem A (infinite horizon)"); the paper does not even claim Theorem B (Remark 5.8).
- The partly known and known parts are credited exactly as the hostile audit requires: the finite-horizon lower bound and the
  ballistic spreading (BA09, CGM09), Proposition 1.3 (JL25, sharper), Lemma 2.7 (CTT17, restated in JN25). The claim that the
  lower-tail bounds found for W or uniformly for W_N have exponent at most 2 is supported by the five sources in §1.4, all checked.
- Scope is stated wherever results are stated: the abstract and Theorem 1.1 give bounded non-degenerate ξ and α_dλ < 1; "We do not
  treat densities" appears in the abstract and in §1.2(ii), and densities are Problem 7.1; the extension beyond α_dλ < 1 and to ξ
  unbounded above are Problems 7.2 and 7.3. The abstract's "we prove the right-tail prediction" is qualified by "Reading these
  predictions for tail probabilities on the logarithmic scale" and by the hypotheses.
- No overclaiming found. **Verdict: PASS.**

## Duty 5 — numerics

- `code/collisions.py` was copied to `/tmp/pa2/code/` and rerun single-threaded (numpy 2.5.5, `OMP_NUM_THREADS=1`): 46 s; the
  output is **byte-identical** to the committed `code/collisions_out.txt`.
- Code review: the offset law μ(w) = P(y − y′ = w) is a zero-padded FFT autocorrelation of 1_{Λ_n} (padding 4n+1 per axis, so no
  wrap-around; Λ_n is symmetric, so the reversed array is the same set); the step law is P(±e_i) = (1 ± d v ω_i)/(2d) with ω uniform
  in the ball, i.e. μ_{dv_sω} of §5.2; collisions at time n+s are γ_{n+s} = γ′_{n+s} ⇔ y − y′ = −X_s, so E[L_T] = Σ_s E μ(−X_s) is
  correct; T = int(20·s_*) = 120n; the drift is never switched off (S ≫ T), as the paper says.
- Every entry of the table in §6 agrees with the output after rounding (e.g. n = 32: 0.9345 → 0.935, since the unrounded value is
  5.4758·10⁻³·1024/6 = 0.93454). Local exponents recomputed: log₂ ratios 1.4527, 1.6547, 1.7978 → 1.45, 1.65, 1.80. The increments
  of n²v̄E[L_T] are 0.233, 0.199, 0.140 (decreasing), as stated.
- The truncation explanation for the plain walks is sound: the omitted collisions after T are ≍ T^{−1/2} = (120n)^{−1/2}, whose
  ratio to n^{−1} is (n/120)^{1/2} (0.26 at n = 8, 0.73 at n = 64). The drifted-case remark (a fixed fraction of E[L] is removed
  when T/s_* is fixed) is consistent with the decay (s/s_*)^{−6/5} of the collision probability for d = 3. The paper correctly
  says the range of n is too small to confirm the exponent d − 1. "About one minute" is accurate.
- **Verdict: PASS.**

## Duty 6 — build, PDF, metadata, names

- Scratch copy `/tmp/pa2/build/`, three `pdflatex -interaction=nonstopmode` passes, all exit 0. The final log contains no
  `LaTeX Warning`, no `Package … Warning`, no undefined reference or citation, no `Rerun` request, and no over- or underfull box
  (the only grep hits for "warning"/"rerun" are the package banners of `infwarerr` and `rerunfilecheck`).
- 16 pages. `pdftotext` of the rebuild and of the committed `main.pdf` are identical (layout and raw modes); file sizes are
  identical (463192 bytes). So the committed PDF matches the source.
- `pdfinfo`: Title = paper title; **Author "Curated by Paata Ivanisvili"; Creator and Producer empty** (raw `/Producer()`,
  `/Creator()`); no XMP metadata stream. (The `PTEX.Fullbanner` key naming the TeX engine is standard and not a company name.)
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; the running head on even pages is the same string. No affiliation, address
  or e-mail.
- The acknowledgment sentence prescribed in the audit instructions appears verbatim (checked character by character, not
  reproduced here because of the writing rule) as the only text of the unnumbered *Acknowledgments* subsection, and it is
  immediately followed by `\begin{thebibliography}`. A case-insensitive search of `main.tex`, the PDF text, `STATUS.md` and
  `code/` for company, lab, product and agent names finds nothing else. (`STATUS.md` mentions the bibliographic registry used for
  DOI lookups; that is a non-profit registry, not a technology company or AI lab.)
- **Verdict: PASS.**

## Duty 7 — writing quality

The paper is written in precise, plain mathematical English. Hypotheses are stated in full in every theorem; quantifiers and the
dependence of constants are explicit ("depending only on d, β and the law of ξ"); heuristic statements are labelled as such
(Remarks 4.4, 5.8, 5.9). §1.2 states the interpretation of the quotation before any result, and §1.6 gives an accurate outline of
the upper-bound proof (it matches §5, including Γ ≤ u/4). I found no grammatical errors. Notation points, all optional: the symbol
κ has three meanings (Proposition 4.2, Lemma 5.3(d), Remark 5.9; O3), and the bracket ⟨·⟩, reserved for the expectation over the
environment, is used once for an expectation over walks and once for an inner product (O1, O2). **Verdict: PASS.**

## Required changes

**R1 (Remark 4.3, first sentence).** Replace

> Suppose that $\la e^{\beta'\xi}\ra<\infty$ for all $\beta'\ge0$, as in \cite{JL25}, and that weak disorder holds.

by

> Suppose that $\xi$ is non-degenerate, that $\la e^{\beta'\xi}\ra<\infty$ for all $\beta'\ge0$, as in \cite{JL25}, and that weak
> disorder holds.

Reason: the remark applies Proposition 4.2, which assumes non-degenerate ξ; for a.s. constant ξ, W = 1 and p*(β) = ∞.

**R2 (Remark 5.7, first sentence).** Replace

> The lower bound $w\ge e^{-D}$ is used only in the spreading step of Lemma~\ref{lem:spread}, and it cannot be dropped.

by

> The lower bound $w\ge e^{-D}$ is used only in the spreading step of Lemma~\ref{lem:spread} and in the short-horizon case of the
> proof of Theorem~\ref{thm:upper}, and it cannot be dropped.

Reason: the short-horizon case uses Z^N ≥ e^{−D(N+1)} from (2.2).

After R1 and R2, update `STATUS.md` (rows "Remark 4.3" and "Remark 5.7") and rebuild the PDF.

## Optional changes

- **O1 (§2.2, after Theorem 2.1).** Replace "$\la(Z^t)^2\ra\le(1+\lambda)\la(1+\lambda)^R\ra$" by
  "$\la(Z^t)^2\ra\le(1+\lambda)E^{\otimes2}_{0,0}[(1+\lambda)^R]$".
- **O2 (proof of Lemma 2.7).** Replace "$f(\xi)+\la\nabla f(\xi),\xi'-\xi\ra$" by "$f(\xi)+\nabla f(\xi)\cdot(\xi'-\xi)$".
- **O3 (Lemma 5.3(d)).** Rename the exponent there, which clashes with κ in Proposition 4.2 and Remark 5.9: replace
  "$y^\kappa-1\ge(1-2^{-\kappa})y^\kappa$ for $y\ge2$, $\kappa=2/(d+2)$; moreover
  $\frac{d+2}2(1-2^{-2/(d+2)})=(1-e^{-\kappa\ln2})/\kappa\ge\ln2-\frac{\kappa(\ln2)^2}2\ge\frac13$, since $\kappa\le\frac25$" by the
  same text with $\kappa$ replaced by $\tau$ throughout.
- **O4 (Lemma 5.5, first sentence).** Replace "be a $\Z^d$-valued process with independent increments" by "be a $\Z^d$-valued
  process with deterministic initial value $\Delta_{t_0}$ and independent increments". (Corollary 5.6 already conditions on
  (y, ω, y′, ω′), which makes Δ_n = y − y′ deterministic.)
- **O5 (§2.2, 0–1 law).** Replace "is measurable with respect to $\sigma(\xi(\cdot,j):j>n)$ for every $n$" by "coincides, up to a
  null set, with an event that is measurable with respect to $\sigma(\xi(\cdot,j):j>n)$, for every $n$ (take limits superior in
  the definition of $Y(y,n)$)".
- **O6 (Theorem 2.5).** Add "(as an upper integral if $f_c(A,\cdot)$ is not measurable)" after "$\int\exp(\frac14f_c(A,x)^2)\,dP(x)$";
  the paper only applies the theorem to compact A, for which measurability is shown.
- **O7 (§1.4).** Replace "\cite[Corollary~1]{BA09}" by "\cite[Corollary~1(ii)]{BA09}".

## Verdict

**PASS WITH MINOR REVISIONS** — required changes R1 (Remark 4.3: add "ξ non-degenerate") and R2 (Remark 5.7: the bound w ≥ e^{−D}
is also used in the short-horizon case of the proof of Theorem 5.1); optional O1–O7.

## Re-review (round 1)

Checked 2026-12-07 18:58 UTC against `REVISIONS.md`, Round 1. Pre-round source `/tmp/pt_before_rev.tex` (md5
76e179850c66a64cc521dd50045157db, identical to the source audited above); new `main.tex` md5 b0efa6cd8d493dcb0d84bb5a74190dd0,
`main.pdf` md5 c53398fd180bec042ff5278feba535e1. I did not read `AUDIT_paper_1.md`.

**Inserted text.** Both files have 709 lines; exactly six lines differ, and a token-level diff shows only the changes listed in
`REVISIONS.md`:

- Line 355, Remark 4.3 (R1): inserted "that $\xi$ is non-degenerate,", giving exactly the R1 text. Correct.
- Line 601, Remark 5.7 (R2): contains the R2 insertion "and in the short-horizon case of the proof of Theorem~\ref{thm:upper}"
  verbatim, preceded by "Apart from the boundedness of the coordinates required by Lemma~\ref{lem:T},". The added clause is
  correct and makes the sentence more precise: since D = ln c(β) − βa, the bound w ≥ e^{−D} is the same as ξ ≥ a, which is also part
  of the hypothesis ξ_I ∈ [a,b]^I of Lemma 2.7 (it enters c_D through b − a). No other use of the bound occurs in §5; D enters u_D
  and (5.11) only through Lemma 5.2 and the short-horizon case.
- Line 532, Lemma 5.5 (O4): inserted "deterministic initial value $\Delta_{t_0}$ and". Correct, and consistent with Corollary 5.6
  and Remark 5.8, where Δ_n = y − y′ is fixed by the conditioning.
- Line 116, §1.4: "For a fixed finite horizon $T$," became "For finite horizons $T\to\infty$,", which correctly describes BA09
  (asymptotics of R_ε(T) as T → ∞); "\cite[Corollary~1]{BA09}" became "\cite[Corollary~1(ii)]{BA09}" (O7). Correct.
- Line 124, §1.6: "after time $m$" became "from time $m$ on". Correct: M^t = E_{0,0}[∏_{j=m}^t w(γ_j, j)] includes time m, and the
  light cone is 0 ≤ j < m.
- Line 311, Remark 3.3: "of order $\beta^{-1-d/2}$" became "$O(\beta^{-1-d/2})$". Correct.

O2 was not applied because the quoted string in O2 included math delimiters that are not adjacent in the source. The exact source
substring is `f(\xi)+\la\nabla f(\xi),\xi'-\xi\ra` (proof of Lemma 2.7). O2 stays optional.

**Build.** Fresh scratch copy `/tmp/pa2/build_r1/`, three `pdflatex -interaction=nonstopmode` passes, all exit 0. The final log has
no warning, no undefined reference or citation, no rerun request, and no over- or underfull box. Output: 16 pages, 463738 bytes.

**Committed PDF.** The rebuild has the same size as the committed `main.pdf`, and `pdftotext` output (layout and raw) is identical.
The 66 differing bytes are only `/CreationDate`, `/ModDate` and the trailer `/ID`. So the committed PDF matches the source.

**Metadata, author line, acknowledgment.** Lines 1–50 of the source (preamble, `hypersetup`, title and author block) are unchanged.
`pdfinfo`: Author "Curated by Paata Ivanisvili", Creator and Producer empty (raw `/Creator()`, `/Producer()`), no XMP stream.
`\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is unchanged, and the running heads in the PDF carry the same string. The
prescribed acknowledgment sentence is unchanged, verbatim, the only text of the Acknowledgments subsection, and directly followed by
`\begin{thebibliography}` (in the PDF, directly followed by "References"). The inserted text contains no names.

**Verdict (round 1): PASS.**
