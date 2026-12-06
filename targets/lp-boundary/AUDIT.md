# AUDIT — target lp-boundary (P142-Q2) — partial results

Claims (constructor_A.md):
- T1: p = 2, E τ_2(ε) ≤ 2n Tr(𝒢)⌈log₂(1/ε)⌉ ≤ 2n⁴⌈log₂(1/ε)⌉ (𝒢 = Green function of the walk killed on B, n = |I|), with no
  dependence on |B|.
- C1: any p > 1, every interior vertex of degree ≤ 2 in G, E τ_p(ε) ≤ 2n³⌈log₂(1/ε)⌉.
- T2: p ≥ 2, interior-only bound E τ_p(ε) ≤ 2nH_n + C_p F_*(n,p,D)^{-1} log(2n/ε), uniform in B.
- T3: per-scale reduction of ANP's conjecture to the missing lemma ML.
- T4: p ≥ 2, constant boundary data, no log n when D = O(1).
- Prop. L: cycle with one pinned vertex, E τ_p(ε) ≥ (n³/13) log(1/(2ε)) − 1, so for p ≥ 3 the conjectured form is sharp in n and ε on
  ANP's extremal family.

## Blind reconstruction (level 1)
- Agent: fresh subagent, launched 2026-12-06 ~03:55 PT. File: `blind_reconstruction.md` (Phase 1 written before any target file was
  opened).
- T1 **VALID** (independent proof: potential Σ_v 𝒢(v,v)u(v), preserved superharmonicity, halving).
- C1 **VALID** with the hypothesis as the constructor states it (total degree ≤ 2). Wording fix, applied in NOTE.md: the paraphrase
  "≤ 2 interior neighbours" makes the claim false for p ∈ (1,2) (K_4 with two boundary vertices, p = 1.5, ε = 10⁻³: the fastest update
  order needs 506 steps against the claimed bound 160).
- Prop. L **VALID** (independent proof with constant ≈ 0.147 instead of 1/13; the constructor's different proof also checks; ε ≤ 1/2
  suffices).
- T3 **VALID**.
- T2, T4 **INCONCLUSIVE** — no error found in the written proofs, but both rest on GPZ Prop. 3.9 (λ ≥ Φ_B/|I|) and the inequalities (U),
  (Br) of the unrefereed preprint arXiv:2512.05424v2 (Gan–Peres–Zuo), which were not re-derived.

## Hostile audit (+ literature vs Gan–Peres–Zuo)
- Pending.
