Curated by Paata Ivanisvili

# N165 — errata and remarks to `constructor_A.md` (version of 08:00 PT, md5 a40d32b734d95e341c36ef93bef652c3)

`constructor_A.md` is frozen while the checks run. Corrections stand here. The Claims (Theorem A, Theorem B, Proposition C) do not change.

## Errata

**E1 (an intermediate statement is false as printed; the proof changes in one step). Lemma 5 (iii), Section 4.5.**
*Printed:* ∫_{N_{s/5}}|θ − b sgn(sin y)|dz ≤ Cb²ℒ² for 0 ≤ t ≤ ℒ.
*Why it is false:* the plateau of the datum is ϕ₀ = b q(y) j(ψ_s) with j = 1 only on [−s/16, s/16] and j = 0 outside [−s/8, s/8]. So θ₀ = 0 on N_{s/5} \ N_{s/8}, a set of measure ≥ c, and at t = 0 the integral is ≥ cb. In Step 4 of the proof the bound 𝓔(0) ≤ Cbh₀ + Cκbℒ fails for the cut-off j₂ chosen there.
*Correct statement:* put **N′ = N_{s/20}**. Then
 (iii′) ∫_{N′}|θ − b sgn(sin y)|dz ≤ Cb²ℒ² for 0 ≤ t ≤ ℒ, as long as ‖∇θ‖_∞ ≤ κ^{-1}.
*Proof.* Step 4 with j₂ = 1 on [−s/20, s/20] and j₂ = 0 outside [−s/16, s/16]. On supp Ξ = {0 < y < π} ∩ supp j₂(ψ_s) we have j(ψ_s) = 1, so θ₀ = b q(y) there up to Cκ⁹, and by (4.3) 𝓔(0) ≤ Cbh₀ + Cκbℒ. The rest of Step 4 does not change: supp j₂(ψ_s) ⊂ N_{s/4}, where |u−u_b| ≤ Cbℒ by (ii), so the transport term is ≤ Cb·bℒ; for the viscous term, two points at a distance < c, one of which lies in N_{s/16}, both lie in N_{s/3}, where |θ| ≤ Cb. ∎
*Consequences.* Replace N_{s/5} by N′ = N_{s/20} everywhere after Lemma 5: in 4.7 (the lines before (4.16)), in the proof of Lemma 9 (the splitting of (C)), and in the proof of Lemma 10 (where N′ = N_{s/5} was the definition). In 4.1 choose r₁ so small that {|x| ≤ r₁} ⊂ N_{s/40}. What these places use is only: (1) the L¹ bound on N′; (2) N′ is symmetric under x ↦ −x; (3) points outside N′ have a distance ≥ c_s from the strip {|x| ≤ r₁}, and there w = θ_b + w_b − B with θ_b = 0 on N_s and ‖w_b‖_2 ≤ Cbℒ. All three hold for N_{s/20}. The set N_{s/5} in Steps 1–3 of the proof of Lemma 5 (support of j₁) stays as it is; there only |θ| ≤ Cb is used.

**E2 (clarification of the logic of (H)).** It is cleaner to assume (H) on the whole interval [0, ℒ]: ‖∇θ(t)‖_∞ ≤ K = c₂b/κ for 0 ≤ t ≤ ℒ. Then Lemmas 3–5 and (4.16) hold on [0, ℒ], hence λ ≥ 0.9 there, and the time T with R_T = b/κ exists and is < ℒ. The contradiction in 4.12 gives exactly Theorem B (supremum over 0 ≤ t ≤ log(1/κ)).

**E3 (one line missing). Lemma 12 (d).** Before Lemma 7 (b) is applied to Z one needs Z ≥ 2δ_t. This holds: b⁺ − B(Z) ≤ (3/2)(b⁺ − B(y)) ≤ Cκb/y ≤ Cκ^{1+ϵ}, while b⁺ − B(2δ_t) ≥ cκb/δ_t ≥ cκ.

**E4 (wording).** In the description of the simulation: the L² distance to the background grows slowly, from 0.068 at t = 0 to 0.081 at t = 3.5.

**E5 (record of the work).** The last paragraph of `constructor_A.md` says that the report was re-read as a hostile referee from 07:48 to 08:01. That reading was too quick and missed E1. The complete line-by-line check of all steps was made after 08:01; it found E1–E4 and nothing else.

## Remarks

**R1 (natural limit).** Section 5 of `constructor_A.md` says that the scenario should reach the exponent 2/3. A proof for every exponent below 2/3, with another steady state (twice the period in y, plateau of constant sign near the incoming line), is in `targets/sqg-gradient-growth-4` (09:06 PT, not yet checked). It uses the functional of 4.11 and the recursion of Proposition 14 without change. If it passes the checks, it contains Theorems A and B.
