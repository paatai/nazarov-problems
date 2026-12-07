# Blind reconstruction B — level 1

Role: independent referee, BLIND RECONSTRUCTOR, **level 1** (only hypotheses + claimed conclusion given).
Blindness: no other file of `targets/sparse-matrix-weights/` was opened, read, grepped or listed; no `STATE.md`, `PROGRESS.md`
or git history about this target was read. Sources allowed: `problems/N031-*/problem.tex`, `data/src/P114/main.tex`,
literature (Domelevo–Petermichl, arXiv:2611.29784; Domelevo–Petermichl–Treil–Volberg, arXiv:2402.06961).

## Setting
Dyadic intervals 𝒟 of [0,1); S ⊂ 𝒟 is ½-sparse if each I ∈ S contains E_I with |E_I| ≥ ½|I|, the E_I pairwise disjoint.
L_S f = Σ_{I∈S} ⟨f⟩_I 1_I acts coordinatewise on ℂ^d-valued f. W a d×d matrix weight, V = W^{-1},
[W]^{dy}_{A₂} = sup_{I∈𝒟} ‖⟨W⟩_I^{1/2}⟨V⟩_I^{1/2}‖², ‖f‖²_{L²(W)} = ∫⟨Wf,f⟩.
Known: sup_S ‖L_S ⊗ I_d‖_{L²(W)} ≲ [W]^{3/2} and ≳ [W].

## Claim to reconstruct (level 1)
For d = 3 (hence for every d ≥ 3), there are an absolute c > 0 and, for every large Q, a 3×3 matrix weight W on [0,1) with
[W]^{dy}_{A₂} ≤ Q and a ½-sparse family S such that ‖L_S ⊗ I₃‖_{L²(W)→L²(W)} ≥ c·Q^{3/2}.

## Log of completed steps
(started 2026-12-07 11:50 UTC)

- Step 0: file created; reading sources.
