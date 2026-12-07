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
