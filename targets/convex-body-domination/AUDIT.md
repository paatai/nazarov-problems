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

