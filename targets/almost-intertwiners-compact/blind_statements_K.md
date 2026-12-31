Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N013, compact commutators; 31 December 2026)

Prove or refute, from these statements alone. Do not open `EX/targets/almost-intertwiners-compact/` or `EX/n013_compact_audit/constructor_K_v1.md`.

Setting. U_1, U_2 are unitary operators on separable complex Hilbert spaces H_1, H_2; X: H_1 → H_2 bounded; K = XU_1 − U_2X. X is an almost intertwiner if K is compact, an exact intertwiner if K = 0. P_E = 1_E(U_1), Q_E = 1_E(U_2) for Borel sets E ⊂ 𝕋. σ_ess(U) = set of all λ such that 1_G(U) has infinite rank for every open arc G containing λ. ‖·‖_1 is the trace norm.

**(i)** K is compact if and only if Q_F X P_E is compact for every two disjoint closed arcs E, F ⊂ 𝕋.

**(ii)** Equivalent are: (a) every almost intertwiner X: H_1 → H_2 is the sum of an exact intertwiner and a compact operator; (b) no point of σ_ess(U_1) ∩ σ_ess(U_2) is an accumulation point of σ(U_1) ∪ σ(U_2). If (b) fails, there is for every ε > 0 a partial isometry X with ‖XU_1 − U_2X‖_1 ≤ ε that is not such a sum.

**(iii)** Suppose that (b) fails. Let ε > 0 and let w_1, w_2, … be arbitrary positive numbers. There are orthonormal systems {e_{N,j}} in H_1, {f_{N,i}} in H_2 (N ≥ 1, 1 ≤ i, j ≤ N) such that for every sequence of matrices Z_N = (z^{(N)}_{ij}) ∈ M_N(ℂ) with ‖Z_N‖ ≤ w_N the following holds. Let X_N = Σ_{i,j} z^{(N)}_{ij} (·, e_{N,j}) f_{N,i}. The series K_Z = Σ_N (X_NU_1 − U_2X_N) converges in the trace norm, ‖K_Z‖_1 ≤ ε, and there is a bounded X with XU_1 − U_2X = K_Z if and only if sup_N ‖Z_N‖ < ∞; then the least norm of such an X is sup_N ‖Z_N‖.

**(iv)** In the situation of (iii) let w_N → ∞. For every N let finite sets S_N ⊂ span{e_{N,j}: j}, S'_N ⊂ span{f_{N,i}: i} of unit vectors be given (not depending on Z). Suppose that for all Z with ‖Z_N‖ ≤ w_N the condition sup_N (max_{u∈S_N} ‖X_Nu‖ + max_{v∈S'_N} ‖X_N^*v‖) < ∞ implies that K_Z = XU_1 − U_2X for a bounded X. Then there are c > 0 and N_0 with |S_N| + |S'_N| ≥ e^{c(N−1)} for all N ≥ N_0.
