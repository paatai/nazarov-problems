Curated by Paata Ivanisvili

**(v) PROVED level 1, as stated, all cases.** (5:37 AM PT, 31 December 2026; started 5:36 AM PT. Read: `blind_statements_K5.md`, md5 af4d50a72790d779de2bd68115998a30, and my own `blind_reconstruction_K.md`.)

# N013, part (v): the range of X ↦ XU_1 − U_2X, if no common point of the essential spectra is an accumulation point of the spectra

Notation. P_E = 1_E(U_1), Q_E = 1_E(U_2), P_λ = P_{{λ}}, Q_λ = Q_{{λ}}, Λ_0 = σ(U_1)∩σ(U_2). Hypothesis (b): no point of σ_ess(U_1)∩σ_ess(U_2) is an accumulation point of σ(U_1)∪σ(U_2). An accumulation point of σ(U_k) belongs to σ_ess(U_k).

## 1. Λ_0 is finite; every λ ∈ Λ_0 is isolated in at least one of the two spectra
If λ were an accumulation point of both σ(U_1) and σ(U_2), it would be in σ_ess(U_1)∩σ_ess(U_2) and violate (b). An infinite Λ_0 would have an accumulation point, which is an accumulation point of both spectra. ∎
*The cases.* (I) λ is isolated in σ(U_1); (II) λ is isolated in σ(U_2); both may hold. An isolated point of the spectrum is an eigenvalue. If λ is isolated in σ(U_1) and an accumulation point of σ(U_2), then λ ∈ σ_ess(U_2), so λ ∉ σ_ess(U_1) by (b), and dim ker(U_1−λ) < ∞; the same with 1 and 2 exchanged. So infinite multiplicity of the isolated eigenvalue occurs only if λ is isolated in both spectra. (The proof below does not need this.)

## 2. Necessity
Let X be bounded, XU_1−U_2X = K, λ ∈ Λ_0 (any λ ∈ 𝕋). Q_λKP_λ = λQ_λXP_λ−λQ_λXP_λ = 0: (v.1). For e ∈ ker(U_1−λ): Ke = (λ−U_2)Xe, so dν_{Ke} = |ζ−λ|²dν_{Xe} and the integral in (v.3) is ν_{Xe}(𝕋∖{λ}) ≤ ‖Xe‖² < ∞. For f ∈ ker(U_2−λ), U_2^*f = λ̄f: K^*f = U_1^*X^*f−X^*U_2^*f = (U_1−λ)^*X^*f, so the integral in (v.2) is ≤ ‖X^*f‖² < ∞. ∎

## 3. Sufficiency
**3.1. Blocks.** For λ ∈ Λ_0 choose open arcs O_λ ∋ λ with pairwise disjoint closures, so small that the end points of O_λ are not in Λ_0, O_λ∩Λ_0 = {λ}, and σ(U_1)∩O_λ = {λ} in the case (I), σ(U_2)∩O_λ = {λ} in the case (II) (if both hold, both). Let R = 𝕋∖∪O_λ. The sets R and O_λ (λ ∈ Λ_0) form a finite partition of 𝕋. For two members A, B of it put K_{BA} = Q_BKP_A. If Y_{BA}: P_AH_1 → Q_BH_2 are bounded with Y_{BA}U_1−U_2Y_{BA} = K_{BA}, then X = Σ_{A,B}Q_BY_{BA}P_A is bounded and XU_1−U_2X = K. So it is enough to solve each of the finitely many block equations.
**3.2. All blocks except A = B = O_λ.** The spectrum of U_1 on P_AH_1 is in σ(U_1)∩Ā, the one of U_2 on Q_BH_2 in σ(U_2)∩B̄. *These two compact sets are disjoint:* a common point is in Λ_0∩Ā∩B̄. For A ≠ B Ā∩B̄ is empty or consists of end points of the arcs, which are not in Λ_0; for A = B = R it is R, and R∩Λ_0 = ∅. So there is a cycle Γ around the first set that leaves the second one outside, and
Y_{BA} = (1/2πi)∮_Γ(z−U_2)^{−1}K_{BA}(z−U_1)^{−1}dz
is a bounded solution (Rosenblum). Check: Y U_1−U_2Y = (1/2πi)∮[(z−U_2)Y_z−Y_z(z−U_1)]dz with Y_z = (z−U_2)^{−1}K_{BA}(z−U_1)^{−1}, that is (1/2πi)∮[K_{BA}(z−U_1)^{−1}−(z−U_2)^{−1}K_{BA}]dz = K_{BA}−0.
**3.3. The block A = B = O_λ, case (I).** P_{O_λ}H_1 = ker(U_1−λ) =: M, and U_1 = λ on M. The equation is (λ−U_2)Y = Q_{O_λ}K|_M. Let T be the operator h ↦ ∫_{ζ≠λ}(λ−ζ)^{−1}dQ_ζh with its natural domain {h: ∫_{ζ≠λ}|ζ−λ|^{−2}dν_h < ∞}; T is closed (a normal operator, function of U_2). By (v.3) Ke, hence also Q_{O_λ}Ke, is in the domain of T for every e ∈ M. So Y := TQ_{O_λ}K|_M is defined on all of M, and it is closed as the product of a closed and a bounded operator; by the closed graph theorem Y is bounded (also if dim M = ∞). Its range is in Q_{O_λ}H_2, and (λ−U_2)Ye = Q_{O_λ∖{λ}}Ke = Q_{O_λ}Ke, because Q_λKe = Q_λKP_λe = 0 by (v.1).
**3.4. The block A = B = O_λ, case (II).** Q_{O_λ}H_2 = ker(U_2−λ) =: M′, U_2 = λ on M′. The equation Y(U_1−λ) = Q_λKP_{O_λ} is equivalent to (U_1−λ)^*Y^*f = P_{O_λ}K^*f for f ∈ M′. By (v.2) P_{O_λ}K^*f is in the domain of the closed operator T′ = ∫_{ζ≠λ}(ζ̄−λ̄)^{−1}dP_ζ, so Y^* := T′P_{O_λ}K^*|_{M′} is defined on M′ and bounded (closed graph theorem), and (U_1−λ)^*Y^*f = P_{O_λ∖{λ}}K^*f = P_{O_λ}K^*f, because P_λK^*Q_λ = (Q_λKP_λ)^* = 0 by (v.1). ∎
**(v) is proved.** If both (I) and (II) hold, the block is Q_λKP_λ = 0 and Y = 0 is a solution.

## 4. Stronger statements that come for free
1. *Which conditions are really needed.* If λ is isolated in σ(U_1), (v.2) holds automatically (|ζ−λ| is bounded below on σ(U_1)∖{λ}); if λ is isolated in σ(U_2), (v.3) holds automatically. So at a point isolated in both spectra only (v.1) is a condition, and at the other points of Λ_0 (v.1) and one of (v.2), (v.3), on a finite-dimensional eigenspace (Section 1).
2. *Uniqueness.* The exact intertwiners are exactly the operators W = Σ_{λ∈Λ_0}Q_λWP_λ with arbitrary bounded blocks ker(U_1−λ) → ker(U_2−λ) (the block equations with K = 0: in 3.2 only 0, in 3.3 (λ−U_2)Y = 0). So X is unique up to this finite sum.
3. *Closed range.* Under (b) the range of X ↦ XU_1−U_2X is closed in the operator norm if and only if every λ ∈ Λ_0 is isolated in both spectra. "If": the range is given by the conditions (v.1) alone. "Only if": let λ be isolated in σ(U_1) and an accumulation point of σ(U_2) (the other case by adjoints), e ∈ ker(U_1−λ) a unit vector, h ∈ H_2 with Q_λh = 0 and ∫|ζ−λ|^{−2}dν_h = ∞. K = (·,e)h violates (v.3), but K_n = (·,e)Q_{{|ζ−λ|>1/n}}h satisfies all conditions, and K_n → K.

Not checked by anybody else.
