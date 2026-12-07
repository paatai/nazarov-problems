# AUDIT — target convex-body-domination (P114-Q3, problem N032)

## Claims under audit (constructor A, finished 2026-12-07 07:16 PT; `constructor_A.md`)
- R1 (Props. 1.1, 1.2): (PW_n) ⟺ one sparse family for all directions θ; (PW_n)(C,η) ⇒ (F^{1,1}_n)(√(π/2) n C, η).
- R2 (Thm 2.10): lower bounds for forms: γ^{1,1}_n(S) ≥ n/8.54, γ^{1,1}_n(H) ≥ 0.049n, γ^{r,s}_n ≳_σ n (r, s ∈ [1,2]) — sibling Haar shift S, Hilbert transform H.
- R3 (Thm 2.11): pointwise lower bounds γ^{pw}_n(S) ≥ √n/8.2, γ^{pw}_n(H) ≥ 0.051√n.
- R4 (Lemma 3.1, Thm 3.2): Dini CZOs: γ^{pw}_n ≤ C n (P114's proof: n²).
- R5 (Thm 3.3): Dini CZOs: γ^{1,1}_n ≤ C n log(n+1) (ℓ-position); with R2: n ≲ γ^{1,1}_n(H) ≲ n log n.
- R6 (Thm 4.1): conditional on (H6). Open: Q-pw for general T (missing lemma ML, §5); pointwise gap √n vs n for CZOs.

## Launched (2026-12-07 07:16 PT)
- Hostile audit (all claims + literature): bc-f837cb2e… → `audit_hostile.md`.
- Blind reconstruction A, level 1 (`blind_statements_A.md`: A1 = R2, A2 = R3): bc-dcf6a1e5… → `blind_reconstruction_A.md`.
- Blind reconstruction B, level 1 (`blind_statements_B.md`: B1 = R1, B2 = R4, B3 = R5): bc-3384d31c… → `blind_reconstruction_B.md`.

## Blind reconstruction B, level 1 (bc-3384d31c…, `blind_reconstruction_B.md`), finished 2026-12-07 07:37 PT — recorded by the coordinator
From `blind_statements_B.md` only. **All four claims VALID**, own proofs:
- B1(a) (Prop. 1.1): the Minkowski sum is compact a.e. for sparse 𝒮 and f ∈ L^∞_c; support function C Σ_{Q∋x}⟨|θ·f|⟩_Q; separation theorem; a dense set
  of directions handles the quantifier order.
- B1(b) (Prop. 1.2): ⟨h_{⟨⟨f⟩⟩_Q}(g)⟩_Q ≤ √(π/2) n ⟨⟨f⟩⟩_Q·⟨⟨g⟩⟩_Q via John position of ⟨⟨g⟩⟩_Q and a Gaussian identity.
- B2 (Thm 3.2, order n): Lerner's stopping step once, on the single ℓ²_n-valued function A_P f (A_P puts ⟨⟨f⟩⟩_{3P} in John position); constants
  independent of n since ℓ²_n ⊂ ℓ²; the only loss is ⟨|A_P f|⟩ ≤ √(π/2) n.
- B3 (Thm 3.3, order n log(n+1)): the same step with A_P putting ⟨⟨f⟩⟩_{3P} in ℓ-position and A_P^{−T} on g; the MM*-estimate bounds the product.

## Blind reconstruction A, level 1 (bc-dcf6a1e5…, `blind_reconstruction_A.md`), finished 2026-12-07 07:43 PT — recorded by the coordinator
From `blind_statements_A.md` only, own test functions. **A1 (R2, forms) VALID** — order and the stated constants, with stronger constants of its
own: γ^{1,1}_n(S) ≥ n/5, γ^{1,1}_n(H) ≥ 0.122n; for r, s ∈ [1,2], σ > 1: c_σ = (σ−1)/(5σ−3) (S), 0.61(σ−1)/(5σ−3) (H). **A2 (R3, pointwise) VALID** —
order and constants, stronger: γ^{pw}_n(S) ≥ √n/5, γ^{pw}_n(H) ≥ 0.122√n. Mechanism: coordinate j a periodic pattern at scale 2^{−Kj} (f_j, g_j
pointwise orthogonal, mean zero, vanishing at period ends; g_j = Sf_j for S, H-pairing 0.1526 per coordinate); on any interval: coarse coordinates
give at most one cross term, at most one active coordinate, the fine block almost orthonormal (≤ 1/4, independent of n); ∫sup ≤ 5/4 for forms,
fine part ≈ √n/4 pointwise. The stronger constants are the blind's own claims (not hostile-audited); a paper may state them only with a check.

## Hostile audit (all claims + literature; bc-f837cb2e…, `audit_hostile.md`), finished 2026-12-07 07:59 PT — recorded by the coordinator
**No fatal error.** VALID: Prop. 1.1; Lemmas 2.1–2.9 with Prop. 2.7; Theorems 2.10, 2.11; Lemma 3.1; Theorems 3.2, 3.3; Theorem 4.1 as a
conditional statement. VALID WITH FIXES: Prop. 1.2 (F1: delete the unproved remark that the factor n is sharp — the example shows only √n);
Prop. 5.1 (F3: its side remark omits hypothesis (iii) of P114 Lemma 3.2). **INVALID: the "Status of (H6)" paragraph** — (H6) does not follow
from pointwise sparse domination; it fails for the Hilbert transform already for n = 1 (indicators of two δ-intervals meeting at the midpoint of
a dyadic cube: left side ≍ δ, right side ≲ δ²; same for Riesz transforms); so R6 is only conditional and does not cover general T (F2); also
"Nieraeth (Math. Z. 2022)" should be Lorist–Nieraeth. Every constant re-derived; own exact numerical checks in `code_audit/` agree.
Literature (25+ papers read; works citing P114 and Hytönen screened): no lower bound on the n-dependence and no rate below n² for CZOs found.
R2–R5 new as far as we can tell (R4 possibly folklore); R1 elementary, partly known.

## Coordinator's conclusion (2026-12-07 07:59 PT)
- **N032 VERIFIED partial (hostile + blind A + blind B):** (R2) γ^{1,1}_n ≥ cn for the sibling Haar shift and the Hilbert transform (also
  γ^{r,s}_n ≳_σ n, r, s ∈ [1,2]) — the factor n in convex body domination of sparse forms is necessary, so the exponent of Laukkarinen–Lorist cannot
  go below 1; (R3) γ^{pw}_n ≥ c√n for both; (R4) Dini CZOs: γ^{pw}_n ≲ n (previously n²); (R5) Dini CZOs: γ^{1,1}_n ≲ n log(n+1); hence
  n ≲ γ^{1,1}_n(H) ≲ n log(n+1); (R1) reformulation and (PW_n) ⇒ (F^{1,1}_n) with factor √(π/2) n.
- Fixes for a paper: F1–F3 (hostile); R6 only as a conditional statement, without the (H6) status paragraph (or with the counterexample);
  the blind's stronger constants (n/5, 0.122n, √n/5, 0.122√n) only with a separate check.
- Open: Q-pw (does scalar pointwise sparse domination imply pointwise convex body domination?), the missing lemma ML; the gap √n vs n for
  CZOs pointwise; log factor for forms.

