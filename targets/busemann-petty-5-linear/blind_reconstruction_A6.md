Curated by Paata Ivanisvili

# Blind reconstruction A6: target `busemann-petty-5-linear`, part A6 (Problem 5 of Busemann and Petty in dimension 13)

**First version. The computation for n = 13 is still running; the verdict for Theorem 1⁗ is entered only when it is complete.**

**Log (Pacific time, 22 December 2026).** 16:40 `blind_statements_A6.md` read (md5 915e97f34ba54f984a48b6c61e95ee53). 16:41 corner and strip for n = 13 verified. 16:42 first search for bands with the programs of `code_blind_A3/`: slow for c ≥ 1.08. 16:45 the inequality (2.1) below; new search. `blind_hints_A6.md`, `constructor_A6.md`, `code_A6/` and the audits were not opened. The hints `blind_hints_A3.md` had been opened at 15:39 for n = 5.

## 0. Verdicts

| Statement | Verdict | Level |
|---|---|---|
| **Lemma 2** | **VALID: proved** (Section 1) | 1 |
| **Theorem 1⁗** (n = 13) | not yet complete | – |

| Dimension | Own certificates | Own verification | Covering | Complete at (PT) |
|---|---|---|---|---|
| 13 | search running | – | – | – |

## 1. Lemma 2

*Proof.* Let S = S^{n−1} with the normalized measure σ. For a continuous function f let Tf(u) be the mean of f over the set {v ∈ S: ⟨u,v⟩ = cos θ}, a sphere of dimension n−2 ≥ 1 with its rotation invariant probability measure. T is linear, commutes with rotations, T1 = 1, and Tf ≥ 0 if f ≥ 0. So on the harmonics of degree l it is the multiplication by a number; applied to v ↦ P_l(⟨v,e⟩) and evaluated at u = e it gives this number: P_l(cos θ) (Funk–Hecke). As |P_l| ≤ 1, T extends to a contraction of L²(σ).
Put f = ρ^a−r^a and g = ρ^{n−1}−r^{n−1}. Both are continuous, and f, g ≥ 0, because a > 0 and ρ ≥ r. So
 0 ≤ E[f·Tg] = Σ_{l≥0}P_l(cos θ)E[f_lg_l];
the series converges absolutely. For l = 0: f₀ = E[ρ^a−r^a], g₀ = 1−r^{n−1}. For l = 1: f₁ = 0, because ρ is even. For l ≥ 2: f_l = (ρ^a)_l, g_l = (ρ^{n−1})_l. This is the assertion. ∎

Convexity is not used; ρ only has to be even, continuous and ≥ r. The lemma is not needed for Theorem 1⁗ below.

## 2. A sharper upper bound for w₀

To be completed.
