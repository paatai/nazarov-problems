Curated by Paata Ivanisvili

# AUDIT — target `bandlimited-variance-lebesgue` (N094; follow-up to item (9))

Origin: remark R3 of hostile audit A of `targets/bandlimited-variance-upper/` (VERIFIED 11:33 PT as N094 item (9)): the first bound
of (9), Var N(f_T) ≤ CT^m(1 + T^m∬|K̃_T|), gives T^{(3m−1)/2} on every closed manifold once the Lebesgue constants of the band
projector are ≲ T^{(m−1)/2}. Constructor A is the constructor of `bandlimited-variance-upper` (bc-e521c3b0), sent at 11:31 PT.

## Constructor A (bc-e521c3b0; delivered 11:45 PT)
`constructor_A.md` md5 1d2e9fb440c6cd7f61aa50d3ca15d4d3, 428 lines; code `code_A/tail_check_s2.py` (md5 a280010e…) with output
`code_A/tail_check_s2_output.txt` (md5 3b89ca3c…).

**STATUS: PROVED** for (L1) and (L2) on every closed manifold, every smooth V, every 0 ≤ α < 1 (both conventions at α = 0); (L3)
conditional on (V1), which is now verified (N094 item (9)).

**Theorem L.** (L1) sup_x ∫_M |K_T(x,y)| dV(y) ≤ CT^{(m−1)/2} for T ≥ 1. (L2) min_x K_T(x,x) > 0 and ∬|K̃_T| ≤ CT^{−(m+1)/2} for
T ≥ T_1. (L3) Var N(f_T), Var Ω(f_T) ≤ CT^{(3m−1)/2} for T ≥ T_0.

**Ledger:** L0 band projector = difference of two spectral projectors of Q = (P+c)^{1/2} [proved]; A sharp local Weyl law for Q
(Avakumović, Levitan, Hörmander 1968, with Seeley 1967 for Q a classical ψDO) and its unit-window bound W_k(x) ≤ C(1+k)^{m−1}
[cited; theorem numbers not checked in the sources]; L-FPS finite propagation speed for cos(tQ) [proved, energy method]; L-M
multiplier bound and L-S support of the smoothed kernel in d ≤ r/2 [proved]; L-T L² tail ∫_{d>r/2}|χ_λ(x,·)|² ≤ Cλ^{m−1}/r for
1/λ ≤ r ≤ r_0 [proved, given A]; L1 Cauchy–Schwarz on dyadic shells [proved, given A]; LW K_T(x,x) = (2π)^{−m}ω_m(1−α^m)T^m + O(T^{m−1})
[proved, given A]; L2 [proved, given A]; L3 [conditional on (V1), now verified]; numerics on S² (tail ratio 0.137;
Λ(λ)/λ^{1/2} from 1.39 to 1.57, towards Gronwall's constant 1.596) [numerical].

**Route:** the finite-propagation-speed argument of Sogge (Math. Res. Lett. 9 (2002), §3) at δ = 0, p = 1, on a closed manifold:
smoothing at every dyadic scale r ∈ [1/λ, r_0] with Fourier support in |t| < r/2, orthogonality with the unit-window Weyl bound, and
Cauchy–Schwarz on shells. The Hadamard parametrix suggested by audit R3 is not needed.

**Literature (constructor):** (L1) KNOWN (classical: Hörmander's method; Colzani–Travaglini, J. Funct. Anal. 96 (1991), per the zbMATH
review — primary source NOT read; Sogge 2002 for the method). (L3) NEW AS FAR AS WE CAN TELL (combines the verified (V1) with (L1)).

**Proposed sheet text (§8):** an upgrade of item (9) rather than a new item: the statement becomes sup_x∫|K_T| ≲ T^{(m−1)/2}, so
∬|K̃_T| ≲ T^{−(m+1)/2} and Var N, Var Ω ≲ T^{(3m−1)/2} on every closed manifold; proof in brief, credit, "What remains", header and
audit-record line adjusted; bibitem Sze deleted (no longer cited), Hor68, See67, Sog02 added.

**Launched 11:48 PT:** hostile audit A (bc-12209c6d, fresh auditor) → `audit_hostile_A.md`, `code_audit_A/`; blind reconstruction A, level 1
(bc-56786bad, fresh), brief `blind_statements_A.md` (claims P1–P5) → `blind_reconstruction_A.md`, `code_blind_A/`. Both due about 13:15 PT.

**Open:** hostile audit A (bc-12209c6d); blind A (bc-56786bad).
