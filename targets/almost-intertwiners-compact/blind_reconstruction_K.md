Curated by Paata Ivanisvili

**(i) PROVED level 1. (ii) PROVED level 1. (iii) PROVED level 1 (all cases). (iv) PROVED level 1.** (5:25 AM PT, 31 December 2026; started 5:23 AM PT. Read: `blind_statements_K.md`, md5 233ca4ac986e75a34c2f6e10b2764157, only.)

# N013, operators X with XU_1 − U_2X compact: blind reconstruction

## 0. Two remarks
(0.1) If W is an exact intertwiner, WU_1 = U_2W, then also WU_1^* = U_2^*W, so Wg(U_1) = g(U_2)W for bounded Borel g; in particular Q_FWP_E = Q_FQ_EW = 0 for disjoint Borel sets E, F.
(0.2) P_E commutes with U_1 and Q_F with U_2, so Q_FKP_E = YU_1−U_2Y for Y = Q_FXP_E.

## 1. Statement (i)
*K compact ⟹ Q_FXP_E compact.* Let E, F be disjoint closed arcs, Y = Q_FXP_E, C = Q_FKP_E = YU_1−U_2Y (compact). On P_EH_1 and Q_FH_2 the spectra of U_1, U_2 are in E, F. Let Γ be a closed curve around E that does not meet F and has F outside. From C = (z−U_2)Y−Y(z−U_1) we get (z−U_2)^{−1}C(z−U_1)^{−1} = Y(z−U_1)^{−1}−(z−U_2)^{−1}Y for z ∈ Γ, and integration gives
(1.1) Y = (1/2πi)∮_Γ(z−U_2)^{−1}C(z−U_1)^{−1}dz,
a norm limit of finite sums of compact operators. So Y is compact.
*Conversely,* let all these operators be compact. Divide 𝕋 into n ≥ 4 half-open arcs A_1,…,A_n of the length 2π/n (cyclic order). K = Σ_{i,j}Q_{A_i}KP_{A_j}. If A_i, A_j are not neighbours (and i ≠ j), their closures are disjoint, Q_{A_i}XP_{A_j} is compact, and so is Q_{A_i}KP_{A_j} by (0.2). If i−j ∈ {0,1,−1} mod n, take z_j ∈ A_j: Q_{A_i}KP_{A_j} = Q_{A_i}[X(U_1−z_j)−(U_2−z_j)X]P_{A_j} has the norm ≤ ‖X‖(2π/n+4π/n). For fixed i−j these operators have orthogonal ranges and orthogonal supports, so the sum over the three diagonals has the norm ≤ 18π‖X‖/n. So K has the distance ≤ 18π‖X‖/n from the compact operators for every n. ∎

## 2. (b) ⟹ (a) in statement (ii)
Let Λ = σ_ess(U_1)∩σ_ess(U_2), a closed set. By (b) every λ ∈ Λ is isolated in σ(U_1)∪σ(U_2). So Λ is finite (an accumulation point of Λ would be in Λ and violate (b)). Let X be an almost intertwiner, P_λ = P_{{λ}}, Q_λ = Q_{{λ}}, X_0 = Σ_{λ∈Λ}Q_λXP_λ. X_0 is an exact intertwiner (both sides are ΣλQ_λXP_λ). *X−X_0 is compact:* let p = 1−ΣP_λ, q = 1−ΣQ_λ; then
X−X_0 = Σ_{λ≠μ}Q_μXP_λ+Σ_λQ_λXp+Σ_λqXP_λ+qXp.
– Q_μXP_λ (λ ≠ μ) is compact by (i). – For λ ∈ Λ there is an open arc O ∋ λ with (σ(U_1)∪σ(U_2))∩O = {λ}. So p = P_{𝕋∖O}p, q = Q_{𝕋∖O}q, and Q_λXp, qXP_λ are compact by (i) for the disjoint closed arcs {λ} (or a small closed arc around λ) and 𝕋∖O.
– qXp: every ζ ∈ 𝕋 has an open arc O_ζ such that P_{O_ζ}p or Q_{O_ζ}q has finite rank: for ζ ∉ Λ by the definition of σ_ess, for ζ ∈ Λ both are 0 for a small arc. By compactness there is an n ≥ 4 such that for the arcs A_1,…,A_n of Section 1 the union of any two neighbours (or of one arc with itself) is contained in some O_ζ. So Q_{A_i}qXpP_{A_j} has finite rank if A_i, A_j are equal or neighbours, and it is compact by (i) otherwise. The finite sum is qXp. ∎

## 3. The construction, if (b) fails (all cases)
Let λ ∈ σ_ess(U_1)∩σ_ess(U_2) be an accumulation point of σ(U_1)∪σ(U_2).
**Lemma 3.1.** Let d_1, d_2, … > 0. There are Borel sets E_N, F_N ⊂ {z ∈ 𝕋: |z−λ| ≤ d_N} with rank P_{E_N} ≥ N, rank Q_{F_N} ≥ N, E_N∩F_N = ∅, of one of the following types:
(A) all sets E_1, F_1, E_2, F_2, … are pairwise disjoint; (B) the E_N are pairwise disjoint, F_N = {λ} for all N, dim Q_{{λ}}H_2 = ∞; (C) the F_N are pairwise disjoint, E_N = {λ} for all N, dim P_{{λ}}H_1 = ∞.
*Proof.* If λ is an accumulation point of σ(U_1), then P_{G∖{λ}} has infinite rank for every open arc G ∋ λ (G∖{λ} contains infinitely many points of the spectrum, and disjoint small arcs around them have non-zero projections). As P_{G∖G′} ↑ P_{G∖{λ}} for arcs G′ ↓ {λ}, for every r there is an arc G′ ∋ λ in G with rank P_{G∖G′} ≥ r ("a shell"). The same for U_2. If λ is *not* an accumulation point of σ(U_k), then, since λ ∈ σ_ess(U_k), λ is isolated in σ(U_k), P_{{λ}} (or Q_{{λ}}) = 1_G(U_k) for a small arc G has infinite rank: λ is an eigenvalue of infinite multiplicity.
*λ is an accumulation point of both spectra:* choose shells one after the other, E_1, F_1, E_2, F_2, …, each inside of the arc G′ that was left by the previous one and inside of {|z−λ| ≤ d_N}: type (A). (It does not matter whether λ is also an eigenvalue.) *Only of σ(U_1):* choose shells E_N for U_1 in the same way, F_N = {λ}: type (B). *Only of σ(U_2):* type (C). By the choice of λ one of these three cases holds. ∎
**The systems.** Given ε, (w_N), let d_N = ε2^{−N}/(2Nw_N) and take E_N, F_N of Lemma 3.1. Choose e_{N,j} ∈ P_{E_N}H_1, f_{N,i} ∈ Q_{F_N}H_2 (1 ≤ i, j ≤ N) such that {e_{N,j}} and {f_{N,i}} are orthonormal systems (for all N together; in the types (B), (C) the infinite-dimensional eigenspace has room for all N). For matrices Z_N let X_N be as in (iii). In all three types
(3.1) Q_{F_N}X_{N′}P_{E_N} = δ_{NN′}X_N,
because for N′ ≠ N P_{E_N}e_{N′,j} = 0 (types A, B) or Q_{F_N}f_{N′,i} = 0 (types A, C). And ‖X_N‖ = ‖Z_N‖.

## 4. Statement (iii)
*Trace norm.* X_NU_1−U_2X_N = X_N(U_1−λ)P_{E_N}−(U_2−λ)Q_{F_N}X_N; both terms have a rank ≤ N and a norm ≤ ‖Z_N‖d_N. So the trace norm is ≤ 2Nw_Nd_N = ε2^{−N}, the series K_Z converges in the trace norm and ‖K_Z‖_1 ≤ ε.
*If sup‖Z_N‖ < ∞:* the X_N have pairwise orthogonal supports and ranges, so X_Z = ΣX_N converges strongly, ‖X_Z‖ = sup‖Z_N‖, and X_ZU_1−U_2X_Z = K_Z.
*If X is bounded and XU_1−U_2X = K_Z:* by (0.2) and (3.1) Y = Q_{F_N}XP_{E_N} satisfies YU_1−U_2Y = Q_{F_N}K_ZP_{E_N} = X_NU_1−U_2X_N. So W = Y−X_N is an exact intertwiner with W = Q_{F_N}WP_{E_N}, and W = 0 by (0.1), as E_N∩F_N = ∅. Hence
(4.1) Q_{F_N}XP_{E_N} = X_N, so ‖X‖ ≥ ‖Z_N‖ for every N.
So a bounded solution exists iff sup‖Z_N‖ < ∞, and then the least norm is sup‖Z_N‖ (attained by X_Z). ∎

## 5. (a) ⟹ (b) in statement (ii)
Let (b) fail, ε > 0. Take Section 3 with w_N = 1, Z_N = the N×N unit matrix. X = X_Z maps e_{N,j} to f_{N,j} and is 0 on the orthogonal complement: a partial isometry, ‖XU_1−U_2X‖_1 ≤ ε. Suppose X = X_0+C, X_0 an exact intertwiner, C compact. By (0.1) Q_{F_N}X_0P_{E_N} = 0, so (Ce_{N,1},f_{N,1}) = (Q_{F_N}XP_{E_N}e_{N,1},f_{N,1}) = 1 for all N. But e_{N,1} → 0 weakly, so ‖Ce_{N,1}‖ → 0, a contradiction. ∎

## 6. Statement (iv)
By (iii) the hypothesis says: for all Z with ‖Z_N‖ ≤ w_N, if sup_N(max_{S_N}‖X_Nu‖+max_{S′_N}‖X_N^*v‖) < ∞, then sup‖Z_N‖ < ∞. Suppose that the conclusion is false. Then for every c > 0 there are arbitrarily large N with |S_N|+|S′_N| < e^{c(N−1)}; so there are N_1 < N_2 < … and c_k ↓ 0, c_k < 1, with |S_{N_k}|+|S′_{N_k}| < e^{c_k(N_k−1)}. Let N = N_k, s = c_k^{1/2}. For a uniformly distributed unit vector b of ℂ^N and a fixed unit vector u P(|(u,b)| > s) = (1−s²)^{N−1} ≤ e^{−c_k(N−1)}. So there are unit vectors b with |(u,b)| ≤ s for all u ∈ S_N, and a with |(v,a)| ≤ s for all v ∈ S′_N (coordinates with respect to e_{N,j}, f_{N,i}). Let t_k = min{w_N,c_k^{−1/2}} and Z_N = t_kab^*, that is X_N = t_k(·,b)a; Z_N = 0 for all N not among the N_k. Then ‖Z_{N_k}‖ = t_k ≤ w_{N_k}, ‖X_Nu‖ = t_k|(u,b)| ≤ t_ks ≤ 1, ‖X_N^*v‖ = t_k|(v,a)| ≤ 1, so the supremum in the condition is ≤ 2; but sup‖Z_N‖ = sup t_k = ∞, because w_N → ∞ and c_k → 0. This contradicts the hypothesis. ∎

## 7. Stronger statements that come for free
1. *Distance 1.* If (b) fails, the partial isometry X of Section 5 satisfies ‖X−X_0−C‖ ≥ 1 for all exact intertwiners X_0 and compact C (limsup|((X−X_0−C)e_{N,1},f_{N,1})| = 1), so its distance from the set of these sums is exactly 1.
2. *Any ideal.* ‖·‖_1 may be replaced by any prescribed summability: d_N is free, and the N-th term has a rank ≤ 2N and a norm ≤ 2w_Nd_N. So no smallness condition on the singular values of K (or on ‖K‖ in a symmetric norm ideal) can replace (b).
3. *Decomposition in (ii).* Under (b) the exact part can be taken as X_0 = Σ_{λ∈Λ}Q_{{λ}}XP_{{λ}}, a finite sum that depends linearly on X, with ‖X_0‖ ≤ ‖X‖. In particular, if σ_ess(U_1)∩σ_ess(U_2) = ∅, every almost intertwiner is compact.
4. *Ideals in (i).* By (1.1), if K belongs to a normed ideal 𝒮 (for example a Schatten class), then Q_FXP_E ∈ 𝒮 for disjoint closed arcs, with ‖Q_FXP_E‖_𝒮 ≤ C(E,F)‖K‖_𝒮. (The converse in (i) uses that the compact operators are closed in the operator norm.)
5. *(iv) has the right order.* If S_N, S′_N are ½-nets of the unit spheres (|S_N| ≤ 5^{2N}), then ‖Z_N‖ ≤ 2max_{S_N}‖X_Nu‖, so the hypothesis of (iv) holds with e^{CN} vectors.
6. *Normal operators.* The proofs work for bounded normal operators U_1, U_2 (arcs replaced by closed discs or squares; a contour around E is replaced by a finite partition of E into small squares). In (0.1) the relation for U^* is then the theorem of Fuglede and Putnam; I have not written out this version.

End: 5:26 AM PT, 31 December 2026. Not checked by anybody else.
