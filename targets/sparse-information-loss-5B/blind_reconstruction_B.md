Curated by Paata Ivanisvili

# N028, different weights: blind reconstruction (level 1)

Started 29 December 2026, 7:47 PM PST. Input read: only `blind_inputs/n028_B_blind_statements.md`, the two briefs, and the papers of the project in `paper/sparse-information-loss*` (cited as [EW] = `paper/sparse-information-loss-multilinear/main.tex`, equal weights). [LN] = Lerner–Nazarov, Intuitive dyadic calculus (arXiv:1508.05639), [GT] = Grafakos–Torres, Multilinear Calderón–Zygmund theory (Adv. Math. 165, 2002).

## Status table

| Claim | Status | Where |
|---|---|---|
| 1 | PROVED (level 1) | Sections 0–9 |
| 2 | PROVED (level 1) | Section 10 |
| 3 | PROVED (level 1), even with log instead of log² | Sections 2–9 |
| 4 | PROVED (level 1), even with log instead of (log)^m | Section 11 |
| 5 | PROVED (level 1) | Sections 12, 13 |
| 6 | PROVED (level 1) | Sections 12, 13 |
| 7 | PROVED (level 1, computer-assisted for one auxiliary function), with log instead of log², log³ | Sections 14–18, code in `n028_B_blind_code/` |
| 8 | PROVED (level 1), even with ∫_Q instead of ∫_ℝ on the right side | Sections 14, 15 |
| (a), (b), (c) | CONFIRMED for Λ > 1 (for Λ = 1 the infima are smaller, see the remark in Section 11) | Sections 10, 13, 18 |

Only Claim 7 uses a computation: two properties of one explicit auxiliary function (Proposition 17, b = 1, 2) are proved with ball arithmetic. Everything else is proved by hand. Section 19 lists the differences from the statements and what was not checked independently.

## 0. Symmetric formulation

Put p_0 = p′ and σ_0 = v. Then 1/p_0+…+1/p_m = 1. Let s_i = 1/p_i′ = 1−1/p_i (0 ≤ i ≤ m); so Σ_i s_i = m. Since σ_i^{s_i} = w_i^{−1/p_i} for i ≥ 1 and σ_0^{s_0} = v^{1/p} = Πw_i^{1/p_i},

 (0.1) Π_{i=0}^m σ_i^{s_i} = 1 a.e.

For a cube R put A_R = Π_{i=0}^m⟨σ_i⟩_R^{s_i}, and A = sup_R A_R. As s_i = 1/p_i′ and s_0 = 1/p, **A = [w⃗]^{1/p}**. For i ≥ 1 the map φ → φσ_i is an isometry of L^{p_i}(σ_i) onto L^{p_i}(w_i), because σ_i^{p_i}w_i = σ_i. By duality ‖𝒜_{𝒮,m}‖ is the supremum of

 (0.2) Λ_𝒮(φ_0,…,φ_m) = Σ_{R∈𝒮}|R|^{−m}Π_{i=0}^m∫_Rφ_i dσ_i over φ_i ≥ 0, ‖φ_i‖_{L^{p_i}(σ_i)} ≤ 1.

The m+1 indices play the same role here. In these terms μ = min_i 1/p_i, p_min = min_i p_i, p_max = max_i p_i, β_min = min_i s_i (minimum over 0 ≤ i ≤ m), and
 Claim 1 reads ‖𝒜‖ ≤ C A^{1/(m+μ)}N_1, Claim 3 reads ‖𝒜‖ ≤ CN_1^{1+1/m}(log)², A ≤ CN_1^{(m+1)/m}, Claim 4 reads ‖𝒜‖ ≤ C(log)^mA^{1/ψ}N_2.

*Kernels.* Let D(x_0,…,x_m) = |(x_0−x_1,…,x_0−x_m)|. For a ≠ b in {0,…,m} and 1 ≤ j ≤ n let K_{ab}^j = (x_a−x_b)_jD^{−mn−1}. The form of R_j^{(i)} has the kernel K_{0i}^j, and K_{ab}^j = K_{0b}^j−K_{0a}^j for a,b ≥ 1. So all forms with kernels K_{ab}^1 have norm ≤ 2N_1 on ΠL^{p_i}(σ_i), and those with K_{ab}^j have norm ≤ 2N_2. If x_i ∈ C_*R for all i, then D ≤ C C_*ℓ(R); and D ≥ ½|x_a−x_b| for all a, b.

*Hölder.* By (0.1) and Σs_i = m, for every measurable E

 (0.3) |E|^m ≤ Π_{i=0}^mσ_i(E)^{s_i}; in particular A_R ≥ 1.

Moreover |R|^{−m}Πσ_i(R) = A_RΠσ_i(R)^{1/p_i}. (0.4)

## 1. Tests with random signs

**Lemma 1 (two signs).** Let ℛ be a finite set of cubes, a ≠ b, C_* ≥ 1; for R ∈ ℛ let u_R, v_R ≥ 0 vanish outside C_*R and let τ_R = ±1 be such that τ_R(x−y)_1 ≥ C_*^{−1}ℓ(R) whenever u_R(x) > 0, v_R(y) > 0. Then for all ψ_i ≥ 0 (i ≠ a,b)
 Σ_R|R|^{−m}∫u_Rdσ_a∫v_Rdσ_bΠ_{i≠a,b}∫_{C_*R}ψ_idσ_i ≤ C C_*^CN_1‖(Σu_R²)^{1/2}‖_{L^{p_a}(σ_a)}‖(Σv_R²)^{1/2}‖_{L^{p_b}(σ_b)}Π_{i≠a,b}‖ψ_i‖_{L^{p_i}(σ_i)}.
The same holds with a direction j and N_2.

*Proof.* As [EW, Lemma 2.1]. By monotone convergence all functions times densities are bounded with bounded support. Put the functions Στ_Rε_Ru_R, Σε_Rv_R, ψ_i into the form with kernel K_{ab}^1. The mean value over the independent signs ε_R is Σ_Rτ_R∫K_{ab}^1u_R(x_a)v_R(x_b)Πψ_i; the integrals converge absolutely since D ≥ ½|x_a−x_b| ≥ cC_*^{−1}ℓ(R), the integrand is ≥ 0 everywhere, and ≥ cC_*^{−C}ℓ(R)^{−mn}u_Rv_RΠψ_i if all points lie in C_*R. On the other side use the norm of the form, Hölder's inequality for the mean value with exponents p_a, p_b (1/p_a+1/p_b ≤ 1) and Khintchine's inequality. (The bilinear form is defined by the principal value; it agrees with the absolutely convergent integral for each R after taking the mean value, because the off-diagonal terms have mean value 0.) ∎

## 2. Pieces, thin families, single cubes. Proof of the second part of Claim 3

Fix an integer κ = κ(m) with 2^κ ≥ 8(m+2). The *pieces* of a cube P are the 2^{κn} equal subcubes of side w_P = 2^{−κ}ℓ(P); they form 2^κ columns orthogonal to the first axis. For 0 ≤ b ≤ m let P_b be a piece with the largest σ_b-measure, so σ_b(P_b) ≥ 2^{−κn}σ_b(P). Let P_* be a piece whose column is neither equal nor adjacent to the columns of P_0,…,P_m (at most 3(m+1) < 2^κ columns are excluded). For x ∈ P_*, y ∈ P_b the number (x−y)_1 has a constant sign and |(x−y)_1| ≥ w_P.

A finite set 𝒮 ⊂ 𝒟 is *thin* if Σ_{R′∈𝒮,R′⊊R}|R′| ≤ 2^{−κn−2}|R| for R ∈ 𝒮. Then E_R = R∖∪{R′ ∈ 𝒮: R′ ⊊ R}, R ∈ 𝒮, are disjoint and |P_*∩E_P| ≥ ½2^{−κn}|P|. A finite Λ-Carleson set is a union of ≤ C(n,m,Λ) thin sets ([LN, Lemma 6.6], as in [EW, 2.1]). So by monotone convergence all upper bounds need only be proved for thin finite 𝒮.

**Lemma 2.** Let P be a cube, F ⊂ ℝⁿ, |F| ≥ c_0|P|, ζ_i = σ_i(F)/σ_i(P).
(a) Π_iζ_i^{s_i} ≥ c_0^m/A_P. (b) If F = P_* or F = P_*∩E_P, then ζ_i^{s_i} ≤ CN_1/A_P for i = 0,…,m.
(c) A ≤ CN_1^{(m+1)/m}, that is, [w⃗] ≤ CN_1^{p(m+1)/m}; and N_1 ≥ c.

*Proof.* (a) is (0.3) for E = F: |F|^m ≤ Πσ_i(F)^{s_i} = Πζ_i^{s_i}·A_P|P|^m.
(b) Lemma 1 for the single cube P, the indices i and b (any b ≠ i), u = 1_F, v = 1_{P_b}, ψ_j = 1_P gives
 c|P|^{−m}σ_i(F)Π_{j≠i}σ_j(P) ≤ CN_1σ_i(F)^{1/p_i}Π_{j≠i}σ_j(P)^{1/p_j}.
By (0.4) the left side is cζ_iA_PΠ_jσ_j(P)^{1/p_j}, the right side CN_1ζ_i^{1/p_i}Π_jσ_j(P)^{1/p_j}.
(c) Let F = P_*. By (a), (b): c/A_P ≤ Πζ_i^{s_i} ≤ (CN_1/A_P)^{m+1}, so A_P^m ≤ CN_1^{m+1} for every cube P. And A_P ≥ 1. ∎

This proves the second statement of **Claim 3**.

## 3. Reduction to families that are Carleson for one index

Let 𝒮 ⊂ 𝒟 be thin and, for an integer a ≥ 0, 𝒮_a = {R ∈ 𝒮: 2^a ≤ A_R < 2^{a+1}} (empty if 2^a > A). A finite set 𝒫 ⊂ 𝒟 is σ_i-Carleson with constant B if Σ_{P∈𝒫,P⊂Q}σ_i(P) ≤ Bσ_i(Q) for all Q ∈ 𝒟.

**Lemma 3 (geometric decay on one level).** For every a and every Q ∈ 𝒟: Σ_{R∈𝒮_a,R⊂Q}Π_iσ_i(R)^{1/p_i} ≤ CΠ_iσ_i(Q)^{1/p_i}.

*Proof.* Let H ≥ 1 be a constant with (m+1)H^{−1/p_max} ≤ ½. For T ∈ 𝒮_a let ch(T) be the set of the maximal R ∈ 𝒮_a, R ⊊ T, with ⟨σ_i⟩_R < H^{−1}⟨σ_i⟩_T for at least one i.
(1) Let R ∈ 𝒮_a, R ⊂ T, lie in no cube of ch(T). Then ⟨σ_i⟩_R ≥ H^{−1}⟨σ_i⟩_T for all i, and Π⟨σ_i⟩_R^{s_i} ≤ 2Π⟨σ_i⟩_T^{s_i}; hence ⟨σ_i⟩_R ≤ C⟨σ_i⟩_T for all i. So Πσ_i(R)^{1/p_i} = |R|Π⟨σ_i⟩_R^{1/p_i} ≤ C|R|Π⟨σ_i⟩_T^{1/p_i}, and since Σ_{R⊂T}|R| ≤ 2|T|, these R contribute at most CΠσ_i(T)^{1/p_i}.
(2) The R ∈ ch(T) with ⟨σ_i⟩_R < H^{−1}⟨σ_i⟩_T satisfy Σσ_i(R) ≤ H^{−1}⟨σ_i⟩_TΣ|R| ≤ H^{−1}σ_i(T), so by Hölder's inequality ΣΠ_jσ_j(R)^{1/p_j} ≤ Π_j(Σσ_j(R))^{1/p_j} ≤ H^{−1/p_i}Π_jσ_j(T)^{1/p_j}. Summation over i: Σ_{R∈ch(T)}Πσ_j(R)^{1/p_j} ≤ ½Πσ_j(T)^{1/p_j}.
Start with the maximal cubes of 𝒮_a in Q (their sum is ≤ Πσ_j(Q)^{1/p_j} by Hölder), iterate (2), and use (1) for every T obtained. ∎

*Stopping cubes.* Let φ_i ≥ 0, ‖φ_i‖_{L^{p_i}(σ_i)} ≤ 1, and let ⟨φ⟩_R^{σ_i} be the mean with respect to σ_i. Let 𝒫_i ⊂ 𝒮_a contain the maximal cubes of 𝒮_a and, with P, the maximal R ∈ 𝒮_a, R ⊊ P, with ⟨φ_i⟩_R^{σ_i} > 2⟨φ_i⟩_P^{σ_i}. These R have total σ_i-measure ≤ ½σ_i(P); so 𝒫_i is σ_i-Carleson with constant 2. For P ∈ 𝒮_a let π_i(P) be the smallest cube of 𝒫_i containing P, and

 h_i(P) = ⟨φ_i⟩^{σ_i}_{π_i(P)}, η_i(P) = h_i(P)σ_i(P)^{1/p_i}, λ_P = A_PΠ_iη_i(P) = |P|^{−m}Π_ih_i(P)σ_i(P).

Then ⟨φ_i⟩_P^{σ_i} ≤ 2h_i(P). Let G_i = M_𝒟^{σ_i}φ_i (dyadic maximal function for σ_i); so ‖G_i‖_{L^{p_i}(σ_i)} ≤ C and **h_i(P) ≤ G_i on π_i(P)**. If P_1 ⊋ P_2 ⊋ … are in 𝒫_i, then h_i(P_{k+1}) > 2h_i(P_k); hence

 (3.1) Σ_{P∈𝒫_i}h_i(P)1_P ≤ 2G_i, Σ_{P∈𝒫_i}h_i(P)^{p_i}σ_i(P) ≤ C.

(The second one follows from the first one and Σa_k^{p_i} ≤ (Σa_k)^{p_i}.)

**Lemma 4.** Λ_{𝒮_a}(φ_0,…,φ_m) ≤ CΣ_{b=0}^mΣ_{P∈𝒫_b}λ_P.

*Proof.* Let R ∈ 𝒮_a. The cubes π_i(R) contain R, so they are nested. Let π_b(R) = P be the smallest one. For every i we have π_i(R) ⊃ P ⊃ R, hence π_i(P) = π_i(R). So the term of R in (0.2) is, by (0.4), A_RΠ⟨φ_i⟩_R^{σ_i}σ_i(R)^{1/p_i} ≤ C2^aΠh_i(P)Πσ_i(R)^{1/p_i}. By Lemma 3 the sum over all R ∈ 𝒮_a with R ⊂ P is ≤ C2^aΠh_i(P)σ_i(P)^{1/p_i} ≤ Cλ_P. ∎

So we have to estimate, for a fixed b and a fixed level a, the sums Σ_{P∈𝒫}λ_P over sets 𝒫 ⊂ 𝒫_b.

## 4. The m+1 tests and Hölder's inequality

Fix a, b and 𝒫 ⊂ 𝒫_b (level a). For P ∈ 𝒫 let F_P ⊂ 3P be measurable with |F_P| ≥ c_0|P| (c_0 depends only on n, m) and such that every point lies in at most C of the sets F_P. Put ζ_i(P) = σ_i(F_P)/σ_i(P) and

 X_i(P) = ζ_i(P)^{s_i}λ_P/η_i(P) (0 ≤ i ≤ m; cubes with λ_P = 0 are omitted).

For B ≥ 1 and N > 0 we say that **(T_i) holds with BN** if (Σ_{P∈𝒫}X_i(P)^{p_i′})^{1/p_i′} ≤ BN. By duality this means

 (4.1) Σ_{P∈𝒫}(b_P/h_i(P))ζ_i(P)λ_P ≤ BN(Σ_Pb_P^{p_i}σ_i(F_P))^{1/p_i} for all numbers b_P ≥ 0

(put b_P = β_Pσ_i(F_P)^{−1/p_i}; then (b_P/h_i)ζ_iλ_P = β_PX_i(P)).

**Lemma 5.** Let κ_b = m+1/p_b.
(a) If (T_i) holds with BN for all i = 0,…,m, then Σ_{P∈𝒫}λ_P ≤ C(BN)^{1+1/m}.
(b) If (T_i) holds with BN for all i, then Σ_{P∈𝒫}λ_P ≤ C BN A^{1/κ_b}(2^a/A)^{1/(p_bκ_b)}; if in addition F_P ⊂ P for all P, then Σλ_P ≤ C BN 2^{a/κ_b}.
(c) Let F_P ⊂ P for all P, and suppose that there is a set 𝒞 ∋ b of indices such that 𝒫 is σ_i-Carleson with constant B′ ≥ 1 for i ∈ 𝒞. If (T_i) holds with BN, then Σ_Pζ_iλ_P ≤ CBN, and Σ_Pζ_i^{s_i}λ_P ≤ CBB′N if i ∈ 𝒞. If (T_i) holds with BN for all i, then Σλ_P ≤ CBB′N2^{a/κ_𝒞} with κ_𝒞 = m+Σ_{i∈𝒞}1/p_i.

*Proof.* By Lemma 2(a) Π_iζ_i^{s_i} ≥ c/A_P. (4.2)
(a) As λ_P = A_PΠη_i, we get Π_{i=0}^mX_i(P) = Πζ_i^{s_i}·λ_P^{m+1}A_P/λ_P ≥ cλ_P^m. So λ_P ≤ CΠ_iX_i(P)^{1/m}, and since Σ_i1/(mp_i′) = 1, Hölder's inequality gives Σλ_P ≤ CΠ_i(ΣX_i^{p_i′})^{1/(mp_i′)} ≤ C(BN)^{(m+1)/m}.
(c) We have ζ_iλ_P = X_i(P)·h_i(P)σ_i(F_P)^{1/p_i} and ζ_i^{s_i}λ_P = X_i(P)·h_i(P)σ_i(P)^{1/p_i}. By Hölder's inequality we need
 Σ_Ph_i(P)^{p_i}σ_i(F_P) ≤ CΣ_P∫_{F_P}G_i^{p_i}dσ_i ≤ C and Σ_Ph_i(P)^{p_i}σ_i(P) ≤ CB′ (i ∈ 𝒞).
The first one holds because h_i(P) ≤ G_i on P ⊃ F_P. For the second one: for t > 0 the cubes P ∈ 𝒫 with h_i(P)^{p_i} > t lie in {G_i^{p_i} > t}, and by the Carleson property for the maximal ones their σ_i-measures add up to at most B′σ_i({G_i^{p_i} > t}); integrate in t. For the last statement of (c): by (4.2) and by 1/κ_𝒞(Σ_{i∈𝒞}1+Σ_{i∉𝒞}s_i) = 1 [indeed |𝒞|+Σ_{i∉𝒞}s_i = m+Σ_{i∈𝒞}(1−s_i)],
 1 ≤ C2^{a/κ_𝒞}Π_{i∈𝒞}(ζ_i^{s_i})^{1/κ_𝒞}Π_{i∉𝒞}ζ_i^{s_i/κ_𝒞}.
Multiply by λ_P, add over P, and use Hölder's inequality and the two bounds.
(b) The second statement is (c) for 𝒞 = {b}, B′ = 2. For the first one, only the bound for Σ_Ph_i^{p_i}σ_i(F_P), i ≠ b, changes. For fixed Q ∈ 𝒫_i the sets F_P with π_i(P) = Q lie in 3Q, so by (3.1)
 Σ_Ph_i(P)^{p_i}σ_i(F_P) ≤ CΣ_{Q∈𝒫_i}h_i(Q)^{p_i}σ_i(3Q) ≤ C(A2^{−a})^{1/s_i},
because A ≥ A_{3Q} ≥ 3^{−nm}A_Q(σ_i(3Q)/σ_i(Q))^{s_i} and A_Q ≥ 2^a. So Σζ_iλ_P ≤ CBN(A2^{−a})^{1/(s_ip_i)} for i ≠ b, while Σζ_b^{s_b}λ_P ≤ CBN. As before
 Σλ_P ≤ C2^{a/κ_b}(Σζ_b^{s_b}λ_P)^{1/κ_b}Π_{i≠b}(Σζ_iλ_P)^{s_i/κ_b} ≤ CBN2^{a/κ_b}(A2^{−a})^{Σ_{i≠b}1/(p_iκ_b)},
and Σ_{i≠b}1/p_i = 1−1/p_b. ∎

**Lemma 6 (tests that need no cancellation).** Let 𝒫 ⊂ 𝒫_b.
(a) Let i ≠ b, and let F_P be as above such that (x−y)_1 has a constant sign and |(x−y)_1| ≥ w_P for x ∈ F_P, y ∈ P_b. Then (T_i) holds with CN_1.
(b) Let d ≠ b, let 𝒫 be σ_d-Carleson with constant B′ ≥ 1, and let (x−y)_1 have a constant sign and |(x−y)_1| ≥ w_P for x ∈ F_P, y ∈ P_d. Then (T_b) holds with CB′N_1.

*Proof.* (a) Lemma 1 for the indices i, b with u_P = b_P1_{F_P}, v_P = h_b(P)1_{P_b}, ψ_j = G_j (j ≠ i,b). As G_j ≥ h_j(P) on P, the left side is at least c times the left side of (4.1). On the right side (Σu_P²)^{1/2} ≤ Σu_P has the norm ≤ C(Σb_P^{p_i}σ_i(F_P))^{1/p_i} by the bounded overlap, and (Σv_P²)^{1/2} ≤ Σ_{P∈𝒫_b}h_b(P)1_P ≤ 2G_b by (3.1).
(b) Lemma 1 for the indices b, d with u_P = b_P1_{F_P} (index b), v_P = h_d(P)1_{P_d}, ψ_j = G_j. Now we need ‖Σ_{P∈𝒫}h_d(P)1_P‖_{L^{p_d}(σ_d)} ≤ CB′. For g ≥ 0 with norm 1 in L^{p_d′}(σ_d), ∫Σh_d(P)1_Pg dσ_d ≤ Σ_Pσ_d(P)inf_P(G_dM_𝒟^{σ_d}g) ≤ B′∫G_dM_𝒟^{σ_d}g dσ_d ≤ CB′, by the layer-cake argument in the proof of Lemma 5(c). ∎

## 5. Bad cubes

Let X = sup Λ_{𝒮′}(φ_0,…,φ_m), taken over all dyadic lattices, all finite 2-Carleson sets 𝒮′ and all φ_i ≥ 0 with ‖φ_i‖_{L^{p_i}(σ_i)} ≤ 1.

**X < ∞.** For a thin 𝒮′ Lemma 2(a) with F = E_R gives (σ_i(E_R)/σ_i(R))^{s_i} ≥ c/A_R for every i, so σ_i(R) ≤ CA^{1/s_i}σ_i(E_R), (5.1) and by (0.4) the term of R in (0.2) is ≤ CA^CΠ_i(∫_{E_R}(M_{𝒟}^{σ_i}φ_i)^{p_i}dσ_i)^{1/p_i}. Add over R by Hölder's inequality.

Fix b, the level a and 𝒫_b as in Section 3. For P ∈ 𝒫_b and i ≠ b let **g_i^P = σ_i1_{π_i(P)}** (a function; also the measure g_i^Pdx). Let λ ≥ 1. We call P ∈ 𝒫_b *bad* if there is a cube T ⊃ P of ℝⁿ with Π_{i≠b}⟨g_i^P⟩_T > λΠ_{i≠b}⟨σ_i⟩_P, and *good* otherwise.

**Lemma 7.** Σ_{P∈𝒫_b bad}λ_P ≤ C_7λ^{−1}X with C_7 = C_7(n,m,p_0,…,p_m).

*Proof.* There are 3ⁿ dyadic lattices 𝒟^ι such that every cube T is contained in a cube T′ of one of them with ℓ(T′) ≤ 3ℓ(T) [LN, Theorem 3.1, Remark 3.2]. For every bad P choose T as above and T(P) := T′; then Π_{i≠b}⟨g_i^P⟩_{T(P)} ≥ 3^{−nm}λΠ_{i≠b}⟨σ_i⟩_P. Since h_i(P) ≤ G_i on π_i(P), we have h_i(P)g_i^P ≤ G_iσ_i. With F(T) = Π_{i≠b}|T|^{−1}∫_TG_idσ_i we get
 λ_P = h_b(P)σ_b(P)Π_{i≠b}h_i(P)⟨σ_i⟩_P ≤ 3^{nm}λ^{−1}h_b(P)σ_b(P)F(T(P)).
Let 𝒯_ι be the finite set of the cubes T(P) ∈ 𝒟^ι (for λ_P > 0; then F(T(P)) > 0). Let 𝒯_ι^* contain the maximal cubes of 𝒯_ι and, with T, the maximal T″ ∈ 𝒯_ι, T″ ⊊ T, with F(T″) > 2^mF(T). For these T″
 Σ|T″| ≤ ½F(T)^{−1/m}Σ|T″|F(T″)^{1/m} = ½F(T)^{−1/m}Σ_{T″}Π_{i≠b}(∫_{T″}G_idσ_i)^{1/m} ≤ ½|T|
by Hölder's inequality (there are m indices i ≠ b). So 𝒯_ι^* is 2-Carleson. Every T(P) ∈ 𝒯_ι lies in a cube T ∈ 𝒯_ι^* with F(T(P)) ≤ 2^mF(T). Finally, as 𝒫_b is σ_b-Carleson with constant 2 and h_b(P) ≤ inf_PG_b, for every cube T
 Σ_{P∈𝒫_b,P⊂T}h_b(P)σ_b(P) ≤ ∫_0^∞Σ_{P⊂T,inf_PG_b>t}σ_b(P)dt ≤ 2∫_TG_bdσ_b.
Hence the sum in question is ≤ Cλ^{−1}Σ_ιΣ_{T∈𝒯_ι^*}F(T)∫_TG_bdσ_b = Cλ^{−1}Σ_ιΛ_{𝒯_ι^*}(G_0,…,G_m) ≤ C_7λ^{−1}X. ∎

*The cube P^♯ and the slabs.* Let C_2 = 2^{s_2} ≥ 8 be a power of 2, to be chosen depending on λ, C_2 ≤ Cλ. For P ∈ 𝒟 let P̂ ∈ 𝒟 be the cube with P ⊂ P̂, ℓ(P̂) = C_2ℓ(P), and P^♯ = 3P̂. Then C_2P ⊂ P^♯ (concentric dilates), because the centre of P lies in P̂. The cubes 3Q, Q ∈ 𝒟, form 3ⁿ dyadic lattices [LN, Theorem 3.1]; we call them 𝒟^ι again. If P is good, then for i ≠ b

 (5.2) σ_i(P) ≤ g_i^P(P^♯) ≤ Cλ^Cσ_i(P),

since Π_{i≠b}g_i^P(P^♯) ≤ λ|P^♯|^mΠ_{i≠b}⟨σ_i⟩_P = λ(3C_2)^{nm}Π_{i≠b}σ_i(P) and every factor on the left is ≥ σ_i(P).
Let [t_P,t_P+w_P) be the column of P_b (first coordinates). Put H_P^0 = {x: t_P−w_P ≤ x_1 < t_P+2w_P} and H_P = {x: t_P−2w_P ≤ x_1 < t_P+3w_P} (three and five columns, continued to infinity). Let ε = ε(λ) ∈ (0,¼], ε ≥ cλ^{−C}, to be chosen. We divide the good cubes of 𝒫_b into
 𝒫^I = {P good: g_i^P(P^♯∖H_P) ≤ εσ_i(P) for all i ≠ b}, 𝒫^S = {P good: g_i^P(P^♯∖H_P) > εσ_i(P) for some i ≠ b}.

## 6. The cubes of 𝒫^I: all masses except that of σ_b in one slab

**Lemma 8.** One can choose C_2 ≤ Cλ and ε ≥ cλ^{−C} such that, after a division of 𝒫^I into at most C parts, there are sets F_P ⊂ 3P as in Section 4 for which (T_i) holds with CN_1 for **all** i = 0,…,m. Here C does not depend on λ. Hence by Lemma 5(a),(b)
 Σ_{P∈𝒫^I}λ_P ≤ C min(N_1^{1+1/m}, N_1A^{1/κ_b}(2^a/A)^{1/(p_bκ_b)}), κ_b = m+1/p_b.

*Proof.* *The sets.* Let J_P^± = P_b±4w_Pe_1. These cubes of 𝒟 lie in 3P, on different sides of H_P, at the distance w_P from it. For a fixed sign J_P^± determines P_b and P. If J_{P′}^± ⊂ Q′ ∈ 𝒟, then ℓ(P′) ≤ 2^κℓ(Q′) and P′ lies in CQ′; so Σ|J_{P′}^±| ≤ C|Q′|. By [LN, Lemma 6.6] we can divide 𝒫^I into ≤ C parts such that in each part, for both signs, E_P^± := J_P^±∖∪{J_{P′}^±: J_{P′}^± ⊊ J_P^±} satisfies |E_P^±| ≥ ¾|J_P^±|. For each sign the sets E_P^± are disjoint. We consider one part. We shall find Y_P with |Y_P| ≤ ⅛|J_P^±| and take F_P = E_P^+∖Y_P or F_P = E_P^−∖Y_P. Then |F_P| ≥ c|P|, every point lies in at most two of the F_P, and (T_i), i ≠ b, holds with CN_1 by Lemma 6(a), because J_P^± and P_b are separated.

*The test for (T_b).* Fix d ≠ b. Let T be the m-linear operator with the kernel K_{bd}^1, which maps functions of the variables x_i, i ≠ b, to functions of x_b. It is a transpose of R_1^{(d)} or a difference of two such operators, up to signs; so it is an m-linear Calderón–Zygmund operator [GT], and by duality ‖T((ψ_iσ_i)_{i≠b})‖_{L^{p_b′}(σ_b)} ≤ 2N_1Π_{i≠b}‖ψ_i‖_{L^{p_i}(σ_i)} if the ψ_iσ_i are bounded with bounded support. Let M be large, U_M = {x: |x| ≤ M, σ_i(x) ≤ M for all i}. Let ε^i_Q (i ≠ b, Q ∈ 𝒫_i) be independent random signs and
 ψ_i = Σ_{Q∈𝒫_i}ε^i_Qh_i(Q)1_{Q∩U_M}, u = T((ψ_iσ_i)_{i≠b}).
By (3.1) |ψ_i| ≤ 2G_i, so E‖u‖^{p_b′}_{L^{p_b′}(σ_b)} ≤ CN_1^{p_b′}. For P ∈ 𝒫^I multiply u(x) by Π_{i≠b}ε^i_{π_i(P)} and take the mean value. By multilinearity and independence only one term remains, and it is Π_{i≠b}h_i(P)·u_P(x) with **u_P = T((g_i^P1_{U_M})_{i≠b})**. Hence

 (6.1) E|u(x)|^{p_b′} ≥ (Π_{i≠b}h_i(P)|u_P(x)|)^{p_b′} for almost all x.

*Claim.* If M is large, then |u_P| ≥ c_3Π_{i≠b}⟨σ_i⟩_P on J_P^+∖Y_P or on J_P^−∖Y_P, with c_3 = c_3(n,m) > 0.
Given the claim, we define F_P by the sign for which it holds. As X_b(P) = σ_b(F_P)^{1/p_b′}Π_{i≠b}h_i(P)⟨σ_i⟩_P,
 Σ_PX_b(P)^{p_b′} ≤ CΣ_P∫_{F_P}E|u|^{p_b′}dσ_b ≤ 2C E‖u‖^{p_b′}_{L^{p_b′}(σ_b)} ≤ CN_1^{p_b′}, which is (T_b).

*Proof of the claim.* Put Π_P = Π_{i≠b}⟨σ_i⟩_P. Since P ⊂ π_i(P)∩P^♯, σ_i(P∩H_P) ≥ (1−ε)σ_i(P) ≥ ¾σ_i(P); so for large M ∫_{P∩H_P∩U_M}σ_i ≥ ½σ_i(P) for the finitely many P. Split g_i^P1_{U_M} = μ_{i0}+μ_{i1}+μ_{i2}, the restrictions to P^♯∩H_P, P^♯∖H_P, ℝⁿ∖P^♯, and expand u_P(x), x = x_b ∈ J_P^+∪J_P^−. Recall |K_{bd}^1| ≤ 2D^{−mn} and D ≥ ½|x−x_i|.
(i) *All μ_{i0}.* On J_P^+ the kernel is positive, and for x_i ∈ P∩H_P it is ≥ cℓ(P)^{−mn}, since (x−x_d)_1 ≥ w_P and D ≤ Cℓ(P). So this term is ≥ c_2Π_P on J_P^+, and similarly ≤ −c_2Π_P on J_P^−, with c_2 = c_2(n,m).
(ii) *Only μ_{i0}, μ_{i1}, both occurring.* Some x_i ∈ H_P, so D ≥ ½w_P, and by (5.2) and the definition of 𝒫^I these terms are at most C ελ^CΠ_P in absolute value.
(iii) *All μ_{i1}.* By the weak type inequality L¹×…×L¹ → L^{1/m,∞} [GT] this term is ≤ (c_2/16)Π_P outside a set Y_P with |Y_P| ≤ C(Π_{i≠b}εσ_i(P)/Π_P)^{1/m} = Cε|P|.
(iv) *Some μ_{i2}.* Let x,x′ ∈ 3P. If x_i ∉ P^♯, then |x−x_i| ≥ ¼C_2ℓ(P). The gradient of K_{bd}^1 in x_b is ≤ CD^{−mn−1}. Divide according to 2^lℓ(P) ≤ max_i|x−x_i| < 2^{l+1}ℓ(P); then all x_i ∈ 2^{l+3}P, and as P is good, these terms at x and at x′ differ by at most
 CΣ_{2^l≥C_2/4}ℓ(P)(2^lℓ(P))^{−mn−1}Π_{i≠b}∫_{2^{l+3}P}g_i^P ≤ CΣ_{2^l≥C_2/4}2^{−l}λΠ_P ≤ CλC_2^{−1}Π_P.
Choose C_2 ≤ Cλ so large that (iv) is ≤ ¼c_2Π_P, then ε ≥ cλ^{−C} so small that (ii) is ≤ (c_2/16)Π_P and |Y_P| ≤ ⅛|J_P^±|. For x ∈ J_P^+∖Y_P and x′ ∈ J_P^−∖Y_P we get u_P(x)−u_P(x′) ≥ (2−¼−¼)c_2Π_P ≥ c_2Π_P. So |u_P| ≥ ½c_2Π_P on one of the two sets. ∎

## 7. The cubes of 𝒫^S. First part: tight cubes

Now C_2 and ε are fixed as in Lemma 8. From here to the end of Section 8 let F_P = P_*∩E_P ⊂ P (Section 2); these sets are disjoint, |F_P| ≥ c|P|, and by Lemma 6(a) (T_i) holds with CN_1 for i ≠ b on every subset of 𝒫_b.

(7.1) **If 𝒫^S ≠ ∅, then 2^a ≤ Cλ^CN_1.** Let P ∈ 𝒫^S, e ≠ b, g_e^P(P^♯∖H_P) > εσ_e(P), and let Z be the left or the right part of P^♯∖H_P, whichever has the larger g_e^P-mass. Lemma 1 for the single cube P, the indices e, b, C_* = Cλ, u = 1_{Z∩π_e(P)}, v = 1_{P_b}, ψ_j = 1_P gives with z = g_e^P(Z)/σ_e(P) ≥ ε/2: zA_P ≤ Cλ^CN_1z^{1/p_e}. So A_P ≤ Cλ^CN_1.

By (5.2) there is ε″ ≥ cλ^{−C}, ε″ ≤ ε, such that g_e^P(P^♯∖H_P) > εσ_e(P) implies g_e^P(P^♯∖H_P) ≥ ε″g_e^P(P^♯). Put ε′ = ε″/16. We call P ∈ 𝒫^S *tight* if g_i^P(P^♯∖H_P^0) ≥ ε′σ_i(P) for **all** i ≠ b.

**Lemma 9.** Σ_{P∈𝒫^S tight}λ_P ≤ Cλ^CN_1 2^{a/(2(m−1+1/p_b))}.

*Proof.* Let κ′ = Σ_{i≠b}s_i = m−1+1/p_b. By Lemma 2(a) and ζ_b ≤ 1 we have Π_{i≠b}ζ_i(P)^{s_i} ≥ c2^{−a}; so there is i = i(P) ≠ b with ζ_i(P) ≥ τ := c2^{−a/κ′}. Fix i and let 𝒬 be the set of the tight P with i(P) = i. As the F_P are disjoint, Σ_{P∈𝒬,P⊂T}σ_i(P) ≤ τ^{−1}Σσ_i(F_P) ≤ τ^{−1}σ_i(T) for T ∈ 𝒟. (7.2)
Let Z_P be the left or right part of P^♯∖H_P^0 with g_i^P(Z_P) ≥ ½ε′σ_i(P). The points of Z_P and P_b are separated. Lemma 1 for the indices i, b with C_* = Cλ, u_P = h_i(P)1_{Z_P∩π_i(P)}, v_P = h_b(P)1_{P_b}, ψ_j = G_j (j ≠ i,b) gives
 cε′Σ_{P∈𝒬}λ_P ≤ Cλ^CN_1‖V‖_{L^{p_i}(σ_i)}, V = (Σ_{P∈𝒬}h_i(P)²1_{P^♯∩π_i(P)})^{1/2}.
It remains to show **‖V‖_{L^{p_i}(σ_i)} ≤ Cλ^Cτ^{−1/2}** (7.3).
For Q ∈ 𝒫_i let Y_Q = Σ_{P∈𝒬,π_i(P)=Q}1_{P^♯∩Q}; so V² = Σ_{Q∈𝒫_i}h_i(Q)²Y_Q. For ψ ≥ 0 let M_Qψ(x) be the supremum of σ_i(T∩Q)^{−1}∫_{T∩Q}ψdσ_i over all T ∈ ∪_ι𝒟^ι with x ∈ T. It is bounded on L^s(Q,σ_i), 1 < s ≤ ∞, with a constant C(n,s). By (5.2) ∫_{P^♯∩Q}ψdσ_i ≤ g_i^P(P^♯)inf_PM_Qψ ≤ Cλ^Cσ_i(P)inf_PM_Qψ. By (7.2) and the layer-cake argument
 (7.4) ∫Y_Qψdσ_i ≤ Cλ^Cτ^{−1}∫_QM_Qψdσ_i.
*Case p_i ≤ 2.* Since p_i/2 ≤ 1, ∫V^{p_i}dσ_i ≤ Σ_Qh_i(Q)^{p_i}∫_QY_Q^{p_i/2}dσ_i ≤ Σ_Qh_i(Q)^{p_i}σ_i(Q)^{1−p_i/2}(∫Y_Qdσ_i)^{p_i/2} ≤ Cλ^Cτ^{−p_i/2}Σ_Qh_i(Q)^{p_i}σ_i(Q), by (7.4) with ψ = 1. Use (3.1).
*Case p_i > 2.* Let q = (p_i/2)′, ‖ψ‖_{L^q(σ_i)} ≤ 1, ψ ≥ 0, and s = (1+q)/2 ∈ (1,q). By (7.4) and Hölder's inequality in Q
 ∫V²ψdσ_i ≤ Cλ^Cτ^{−1}Σ_Qh_i(Q)²∫_QM_Qψdσ_i ≤ Cλ^Cτ^{−1}Σ_Qh_i(Q)²σ_i(Q)(⟨ψ^s⟩_Q^{σ_i})^{1/s}
 ≤ Cλ^Cτ^{−1}(Σ_Qh_i(Q)^{p_i}σ_i(Q))^{2/p_i}(Σ_{Q∈𝒫_i}σ_i(Q)(⟨ψ^s⟩_Q^{σ_i})^{q/s})^{1/q} ≤ Cλ^Cτ^{−1},
by (3.1), the σ_i-Carleson property of 𝒫_i and the boundedness of M_𝒟^{σ_i} on L^{q/s}(σ_i). Take the supremum over ψ. ∎

## 8. The cubes of 𝒫^S. Second part: the other cubes

**Lemma 10.** Σ_{P∈𝒫^S not tight}λ_P ≤ C(λ(1+log A))^CN_1 2^{a/(m+2μ)}.

*Proof.* For each such P there are e ≠ b with g_e^P(P^♯∖H_P) ≥ ε″g_e^P(P^♯) and d ≠ b with g_d^P(P^♯∖H_P^0) < ε′σ_d(P). Then d ≠ e, because H_P^0 ⊂ H_P and ε′ < ε″. We divide the set of these P into at most Cλ^C subsets 𝒬 such that on each of them: e, d and the lattice 𝒟^ι ∋ P^♯ are fixed; log_2ℓ(P) lies in a fixed residue class modulo s_3, where 2^{s_3} ≥ 3C_22^κ; and P ↦ P^♯ is injective (a cube P^♯ comes from at most C_2^n cubes P). Fix 𝒬. If P,P′ ∈ 𝒬 and P′^♯ ⊊ P^♯, then ℓ(P′) < ℓ(P), so ℓ(P′) ≤ 2^{−s_3}ℓ(P) and ℓ(P′^♯) = 3C_2ℓ(P′) ≤ w_P. (8.1)

*A forest.* For Q⃗ = (Q_i)_{i≠b}, Q_i ∈ 𝒫_i, let 𝒬(Q⃗) = {P ∈ 𝒬: π_i(P) = Q_i for all i ≠ b}. On 𝒬(Q⃗) the measures g_i^P = σ_i1_{Q_i} =: ν_i do not depend on P. The set 𝒬(Q⃗) is a forest with respect to the inclusion of the cubes P^♯ ∈ 𝒟^ι; the cubes P′^♯ of the children P′ of P are disjoint. A child P′ of P has type 1 if P′^♯∩H_P^0 = ∅, and type 2 otherwise; in the second case P′^♯ ⊂ H_P by (8.1). So
 Σ_{type 1}ν_d(P′^♯) ≤ ν_d(P^♯∖H_P^0) < ε′ν_d(P^♯), Σ_{type 2}ν_e(P′^♯) ≤ ν_e(P^♯∩H_P) ≤ (1−ε″)ν_e(P^♯). (8.2)
Let K be a positive integer. If P ∈ 𝒬(Q⃗) has at least K strict ancestors, let P^{[K]} be the K-th ancestor and k_1(P) the number of steps of type 1 on the way from P^{[K]} to P. Put
 𝒬^{top}: at most K−1 strict ancestors; 𝒬^e: at least K ancestors, k_1(P) < ε″K/4; 𝒬^d: at least K ancestors, k_1(P) ≥ ε″K/4.
By (8.2) and induction on the number of steps, for R ∈ 𝒬(Q⃗)
 Σ_{P^{[K]}=R}2^{−k_1(P)}ν_e(P^♯) ≤ (1−ε″/2)^Kν_e(R^♯), Σ_{P^{[K]}=R}e^{k_1(P)}ν_d(P^♯) ≤ (1+(e−1)ε′)^Kν_d(R^♯)
(in one step: x_2+x_1/2 ≤ 1−ε″/2 if x_1+x_2 ≤ 1, x_2 ≤ 1−ε″; and x_2+ex_1 ≤ 1+(e−1)ε′ if x_1+x_2 ≤ 1, x_1 ≤ ε′; here e = 2.718… is Euler's number, elsewhere an index). As ε′ = ε″/16, it follows that
 (8.3) Σ_{P∈𝒬^e,P^{[K]}=R}ν_e(P^♯) ≤ δν_e(R^♯), Σ_{P∈𝒬^d,P^{[K]}=R}ν_d(P^♯) ≤ δν_d(R^♯), δ = exp(−ε″K/8).
(First: 2^{ε″K/4}exp(−ε″K/2) ≤ exp(−ε″K/4). Second: exp(−ε″K/4+2ε′K) = exp(−ε″K/8).)

*Carleson properties.* Let C_{12} be large and K the smallest integer with exp(−ε″K/8) ≤ (C_{12}λ^{C_{12}}A^{C_{12}})^{−1}; so K ≤ Cλ^C(1+log A). We claim: **𝒬^e is σ_e-Carleson, 𝒬^d is σ_d-Carleson with constant K+1, and 𝒬^{top} is the union of m sets, each of which is σ_{d′}-Carleson with constant 3K for some d′ ≠ b.**
Let T ∈ 𝒟 and P ∈ 𝒬^e, P ⊂ T, R = P^{[K]}.
(α) *ℓ(R) ≤ ℓ(T).* As P ⊂ R^♯∩T, R lies in T_+ := the union of the cubes T′ ∈ 𝒟 with ℓ(T′) = ℓ(T), T′ ⊂ 20C_2T. By (8.3), (5.2) and (5.1) (which gives Σ_{R∈𝒫_b,R⊂T′}σ_e(R) ≤ CA^{1/s_e}σ_e(T′)) these P satisfy Σσ_e(P) ≤ δΣ_Rν_e(R^♯) ≤ Cλ^CδA^{1/s_e}σ_e(T_+). And A ≥ A_{20C_2T} ≥ (20C_2)^{−nm}(σ_e(20C_2T)/σ_e(T))^{s_e}, since A_T ≥ 1. So Σσ_e(P) ≤ Cλ^CδA^Cσ_e(T) ≤ σ_e(T) if C_{12} is large.
(β) *ℓ(R) > ℓ(T).* Let Q⃗ be the vector of P and R. For i ≠ b the cube Q_i = π_i(P) contains R and P, so ℓ(Q_i) > ℓ(T) and Q_i ⊋ T; hence Q_i is the smallest cube of 𝒫_i containing T. So Q⃗ is the same for all these P. Let x ∈ T and let P_1 ⊋ P_2 ⊋ … ⊋ P_r be cubes of this kind containing x. The cubes P_k^♯ ∈ 𝒟^ι contain x and have decreasing sizes, so P_1,…,P_{r−1} are strict ancestors of P_r in 𝒬(Q⃗). If r > K, then ℓ(P_r^{[K]}) ≤ ℓ(P_1) ≤ ℓ(T), a contradiction. So r ≤ K, and Σσ_e(P) ≤ Kσ_e(T).
The proof for 𝒬^d is the same. For P ∈ 𝒬^{top} let d′ ≠ b be an index for which π_{d′}(P) is the smallest of the cubes π_i(P), i ≠ b; this gives the m sets. Fix d′. The cube Q = π_{d′}(P) determines Q⃗, because π_i(P) = π_i(Q). For given Q and x at most K cubes P ∈ 𝒬^{top} with π_{d′}(P) = Q contain x (they form a chain as in (β)). So Σ_{P⊂T}1_P ≤ KΣ_{Q∈𝒫_{d′},Q⊂T}1_Q+K1_T, and integration gives Σ_{P⊂T}σ_{d′}(P) ≤ 3Kσ_{d′}(T).

*End of the proof.* Each of these families is σ_{d″}-Carleson with constant 3K for some d″ ≠ b, and also for b (constant 2). By Lemma 6 (T_i) holds with CKN_1 for all i; here F_P = P_*∩E_P is separated from P_{d″}, too. Lemma 5(c) with 𝒞 = {b,d″}, B = CK, B′ = 3K gives the bound CK²N_12^{a/(m+1/p_b+1/p_{d″})}. The number of families is ≤ Cλ^C. ∎

## 9. End of the proofs of Claim 1 and Claim 3

Write N = N_1(w⃗), Lo = 1+log_2A. Let 𝒮 be thin, φ_i ≥ 0, ‖φ_i‖ ≤ 1. For 0 ≤ a ≤ log_2A, 0 ≤ b ≤ m and every λ ≥ 1, Lemmas 7–10 give, since 2(m−1+1/p_b) ≥ 2(m−1+μ) ≥ m+2μ,

 (9.1) Σ_{P∈𝒫_b}λ_P ≤ C min(N^{1+1/m}, NA^{1/κ_b}(2^a/A)^{1/(p_bκ_b)}) + C(λLo)^CN·min(2^a, Cλ^CN)^{1/(m+2μ)} + C_7λ^{−1}X,

where the constants do not depend on a, λ, 𝒮; in the second term we used (7.1): it is present only if 2^a ≤ Cλ^CN. The number λ may be chosen depending on a. A finite 2-Carleson set is a union of at most C thin sets; so by Lemma 4

 (9.2) X ≤ C_{14}sup_𝒮,φ Σ_{0≤a≤log_2A}Σ_bΣ_{P∈𝒫_b}λ_P.

**Proof of Claim 1.** Let λ_a = C_{13}(1+log_2A−a)², with C_{13} so large that C_{14}(m+1)C_7Σ_aλ_a^{−1} ≤ ½. Since κ_b = m+1/p_b ≥ m+μ,
 Σ_aA^{1/κ_b}(2^a/A)^{1/(p_bκ_b)} ≤ CA^{1/κ_b} ≤ CA^{1/(m+μ)},
 Σ_a(λ_aLo)^C2^{a/(m+2μ)} ≤ CLo^CA^{1/(m+2μ)} ≤ CA^{1/(m+μ)}.
So X ≤ CNA^{1/(m+μ)}+½X, and X < ∞ (Section 5). Hence X ≤ CNA^{1/(m+μ)} = CN_1[w⃗]^{1/(p(m+μ))} = CN_1[w⃗]^{γ_1}. A finite Λ-Carleson set is a union of at most C(n,m,Λ) thin sets, and thin sets are 2-Carleson; monotone convergence gives the general case. ∎

**Proof of the first part of Claim 3 (with one logarithm).** Let λ = C_{13}Lo for all a, with C_{14}(m+1)C_7Lo·λ^{−1} ≤ ½. By (9.1), (9.2)
 X ≤ C Lo N^{1+1/m}+C Lo^{C}N^{1+1/(m+2μ)}+½X.
By Lemma 2(c) Lo ≤ C log(e+N) and N ≥ c; as 1/(m+2μ) < 1/m, the second term is ≤ CN^{1+1/m}. So

 **‖𝒜_{𝒮,m}‖ ≤ CN_1(w⃗)^{1+1/m}log(e+N_1(w⃗))**,

which is stronger than Claim 3 (there the logarithm is squared). ∎

*Remark (order of the constants).* n, m, p_i, κ; H (Lemma 3); c_2, c_3, C_7, C_{14}; C_{13}, so λ_a; C_2(λ), then ε(λ), ε″, ε′; C_{12}, K. No constant in Lemma 8 depends on λ.

## 10. Claim 2: the example for n ≥ 2

Let b ∈ {0,…,m} be an index with p_b = p_max, so 1/p_b = μ; let q = p_b′, t = s_b/(m−s_b), and let k ≥ 2 be an integer. All constants are independent of k. Let v = e_2 (second unit vector), θ(x) = ½|x/|x|−v| ∈ [0,1], τ = max(θ,1/k),
 Θ = τ^{−(n−1)−q}((kτ)^{−1/2}+τ^{1/2}), ω = |x|^{−n+1/k}Θ^{−t}.
As a function of τ ∈ [1/k,1], Θ is decreasing and ≥ 1, and its values at comparable τ are comparable. Put **σ_i = ω for i ≠ b, σ_b = ω^{−1/t} = |x|^{(n−1/k)/t}Θ**. Then Πσ_i^{s_i} = ω^{(m−s_b)−s_b/t} = 1. Define w_i = σ_i^{−(p_i−1)} for i = 1,…,m; then σ_i = w_i^{1−p_i′} and v(x) := σ_0 = Πw_i^{p/p_i}. So this is a vector w⃗, and [w⃗]^{1/p} = A.

*Rings.* A_i = {2^{−i} ≤ |x| < 2^{−i+1}}, B_i = {|x| < 2^{−i+1}}, i ∈ ℤ. The part of the unit sphere where τ ≤ s has measure ≈ s^{n−1} for 1/k ≤ s ≤ 1. Dividing the sphere into the sets {2^{−l−1} < τ ≤ 2^{−l}}, 1 ≤ 2^l ≤ k, we get
 ∫_{A_i}Θ ≈ 2^{−in}k^q, ∫_{A_i}θ^qΘ ≤ C2^{−in}Σ_l((2^l/k)^{1/2}+2^{−l/2}) ≤ C2^{−in}, ∫_{A_i}Θ^{−t} ≈ 2^{−in}
(the first one: Σ_l2^{lq}((2^l/k)^{1/2}+2^{−l/2}) ≤ Ck^q, and the part with τ = 1/k gives the lower bound). With γ = n+(n−1/k)/t, so that **γs_b = nm−(m−s_b)/k**,
 (10.1) ω(A_i) ≈ 2^{−i/k}, ω(B_i) ≈ k2^{−i/k}, σ_b(A_i) ≈ σ_b(B_i) ≈ k^q2^{−iγ}, ∫_{A_i}θ^qσ_b ≤ C2^{−iγ}.

**Step 1: ck^{m+μ} ≤ A ≤ Ck^{m+μ}.** Let Q be a cube, ℓ = ℓ(Q), d = dist(Q,0).
*d ≤ 10nℓ.* Choose i with Q ⊂ B_i, 2^{−i} ≤ Cℓ. As qs_b = 1, A_Q ≤ C2^{inm}ω(B_i)^{m−s_b}σ_b(B_i)^{s_b} ≤ C2^{inm}(k2^{−i/k})^{m−s_b}k2^{−inm+i(m−s_b)/k} = Ck^{m+1−s_b} = Ck^{m+μ}. If Q is centred at 0, the same product is a lower bound.
*d > 10nℓ.* Let ρ = ℓ/d. On Q |x| ≈ d, so A_Q ≈ ⟨Θ^{−t}⟩_Q^{m−s_b}⟨Θ⟩_Q^{s_b}, and θ varies by ≤ Cρ on Q. If τ is comparable to a constant on Q, then A_Q ≤ C. Otherwise ρ ≥ c/k and τ ≤ Cρ on Q. Then ⟨Θ⟩_Q ≤ C(dρ)^{−n}·dρ·d^{n−1}k^q = Cρ^{1−n}k^q and Θ ≥ cρ^{−(n−1)−q+1/2} on Q; since t(m−s_b) = s_b,
 (10.2) A_Q ≤ C(ρ^{1−n}k^q)^{s_b}ρ^{(n−1+q−1/2)s_b} = Ckρ^{1−s_b/2}.
So always A_Q ≤ Ck^{m+μ}.

**Step 2: N_1(w⃗) ≤ Ck^m.** Let K = K_{0i}^1, 1 ≤ i ≤ m. As v ⊥ e_1, |(x_b)_1| ≤ 2|x_b|θ(x_b), hence
 (10.3) |K| ≤ CD^{−mn}min(1, g/D), g = Σ_{l≠b}|x_l|+|x_b|θ(x_b).
Let f_l = φ_lσ_l ≥ 0 (0 ≤ l ≤ m) be bounded with bounded support, ‖φ_l‖_{L^{p_l}(σ_l)} = 1, F_{l,i} = ‖φ_l1_{A_i}‖_{L^{p_l}(σ_l)}; so Σ_iF_{l,i}^{p_l} = 1. We show that the form with the kernel K is ≤ Ck^m; for f_l of arbitrary signs split into positive and negative parts.

*Local part.* δ(x) = c_0|x|τ(x) = c_0max(½|x−|x|v|, |x|/k) is Lipschitz with constant c_0. For small c_0 there are disjoint dyadic cubes W with union ℝⁿ∖{0} with 10√n ℓ(W) ≤ δ ≤ Cℓ(W) on 5W and with bounded overlap of the 5W. On 5W all σ_l are comparable to constants σ_{l,W} with Πσ_{l,W}^{s_l} ≈ 1. For x_0 ∈ W replace f_l by f_l1_{3W} (l ≥ 1): by the boundedness of R_1^{(i)} from L^{p_1}×…×L^{p_m} to L^p without weights [GT] these terms are ≤ CΣ_WΠ_{l=0}^m‖f_l1_{3W}‖_{L^{p_l}(dx)} ≤ CΣ_WΠ_lσ_{l,W}^{s_l}‖φ_l1_{3W}‖_{L^{p_l}(σ_l)} ≤ C by Hölder's inequality. In the remaining terms D ≥ ℓ(W) ≥ c|x_0|τ(x_0) ≥ c|x_0|/k, the integrals converge absolutely, and we use (10.3). Divide according to max_l|x_0−x_l| ≈ ρ, ρ = 2^{−j}.

*Scales ρ ≤ c_3|x_0|*, c_3 = c_3(n) small. For x_0 ∈ A_i let ρ = 2^{−ν−i}; 2^{−ν} ≥ c/k. Divide A_i into parts of cubes J of side ρ, J′ = 5√nJ. For fixed ν the terms are at most
 CΣ_J|J|^{−m}Π_l∫_{J′}f_l ≤ CΣ_JA_{J′}Π_l(∫_{J′}φ_l^{p_l}dσ_l)^{1/p_l} ≤ Csup_JA_{J′} ≤ C+Ck2^{−cν} by (0.4), (10.2).
There are ≤ C log k values of ν; so together ≤ C log k+Ck ≤ Ck^m.

*Scales ρ = 2^{−j} > c_3|x_0|.* Then all x_l ∈ B_{j−j_1}, j_1 = j_1(n), and by (10.3) these terms are at most CΣ_jΣ_{l=0}^mM′_{l,j}Π_{l′≠l}M_{l′,j}, where M_{l,j} = 2^{jns_l}∫_{B_{j−j_1}}f_l, M′_{l,j} = 2^{jns_l}∫_{B_{j−j_1}}π_{l,j}f_l, π_{l,j} = 2^j|x| for l ≠ b, π_{b,j} = 2^j|x|θ. By Hölder's inequality and (10.1)
 ∫_{A_i}f_l ≤ CF_{l,i}2^{−is_l/k} (l ≠ b), ∫_{A_i}f_b ≤ CF_{b,i}k2^{−iγs_b}, ∫_{A_i}θf_b ≤ CF_{b,i}2^{−iγs_b}.
Put M̃_{l,j} = 2^{−jns_l+js_l/k}M_{l,j} (l ≠ b), M̃_{b,j} = 2^{−jns_b+jγs_b}M_{b,j}, and similarly M̃′. The product of these m+1 powers of 2 is 1, since Σ_{l≠b}s_l/k+γs_b = nm. We have
 M̃_{l,j} ≤ CΣ_{i≥j−j_1}2^{−(i−j)s_l/k}F_{l,i}, M̃_{b,j} ≤ CkΣ_{i≥j−j_1}2^{−(i−j)γs_b}F_{b,i}: norms ≤ Ck in ℓ^{p_l}(ℤ) and ℓ^{p_b}(ℤ),
 M̃′_{l,j} ≤ CΣ_{i≥j−j_1}2^{−(i−j)}F_{l,i}, M̃′_{b,j} ≤ CΣ_{i≥j−j_1}2^{−(i−j)}F_{b,i}: norms ≤ C.
By Hölder's inequality (Σ1/p_l = 1) the sum over j is ≤ C·1·k^m. So N_1 ≤ Ck^m.

**Step 3: a 2-Carleson family with ‖𝒜_{𝒮,m}‖ ≥ ck^{m+1}.** Translate the weights so that 0 becomes z_0 = (⅓,…,⅓). Let Q_j, 0 ≤ j ≤ k, be the dyadic subcube of [0,1)ⁿ of side 2^{−j} containing z_0; it contains the ball of radius ⅓2^{−j} about z_0. So ω(Q_j) ≈ k, σ_b(Q_j) ≈ k^q2^{−jγ} and A_{Q_j} ≥ ck^{m+μ} for 0 ≤ j ≤ k. 𝒮 = {Q_0,…,Q_k} is 2-Carleson. Let q_0 = q_0(n,m,p_i) be such that σ_b(Q_{j+q_0}) ≤ ½σ_b(Q_j), and with a small c
 φ_i = ck^{−1/p_i}1_{Q_0} (i ≠ b), φ_b = cΣ_{j=0}^k(kσ_b(Q_j))^{−1/p_b}1_{Q_j∖Q_{j+q_0}}.
Then ‖φ_i‖_{L^{p_i}(σ_i)} ≤ 1 for all i (each point lies in ≤ q_0 of the sets Q_j∖Q_{j+q_0}). In the form (0.4) the term of Q_j in Λ_𝒮 is A_{Q_j}Π_i⟨φ_i⟩_{Q_j}^{σ_i}σ_i(Q_j)^{1/p_i} ≥ ck^{m+μ}·1·k^{−1/p_b} = ck^m. So ‖𝒜_{𝒮,m}‖ ≥ Λ_𝒮 ≥ ck^{m+1}.

**Conclusion.** ‖𝒜_{𝒮,m}‖ ≥ ck N_1 and k ≥ cA^{1/(m+μ)} = c[w⃗]^{γ_1}; ‖𝒜_{𝒮,m}‖ ≥ ck^{m+1} ≥ cN_1^{1+1/m}; and [w⃗] = A^p → ∞ as k → ∞. This is **Claim 2**. ∎

**Consequence (a)** follows from Claims 1 and 2 (for Λ-Carleson families with 1 < Λ < 2 split a 2-Carleson family into finitely many Λ-Carleson ones, [LN, Lemma 6.6]; for Λ = 1 see the remark in Section 11). For m = 2, p_1 = p_2 = 4, p = 2: μ = ¼, γ_1 = 1/(2(2+¼)) = 2/9. ✓.

## 11. Claim 4 (all components), with one logarithm

Remark on Λ = 1 (Consequence (a)): then the cubes of 𝒮 are disjoint, ‖𝒜_{𝒮,m}‖ = sup_{R∈𝒮}A_R ≤ A, and A ≤ CN_1A^{1/(m+1)} by Lemma 2(c); so for Λ = 1 the infimum in (a) is ≤ 1/(p(m+1)) < γ_1. For N_2 Lemma 11 below gives even ‖𝒜_{𝒮,m}‖ ≤ A ≤ CN_2 if Λ = 1. So the consequences (a), (b), (c) need Λ > 1.

In this section N = N_2, Lo = 1+log_2A. In every cube there is a smaller one in which two of the masses are separated.

**Lemma 11.** Let P be a cube. There are k = k(P) ≥ 0 and a cube P^♮ ⊂ P, ℓ(P^♮) = 4^{−k}ℓ(P), with
(a) σ_i(P^♮) ≥ (3/4)^kσ_i(P) for all i, and 3^{km}A_P ≤ A_{P^♮} ≤ A;
(b) for every b there are e = e(P,b) ≠ b, a direction j = j(P,b) and cubes q_b, q_e ⊂ P^♮ from the division of P^♮ into 128ⁿ equal cubes with σ_b(q_b) ≥ θσ_b(P^♮), σ_e(q_e) ≥ θσ_e(P^♮), θ = 128^{−n}/4, whose j-th column numbers differ by at least 3.
Moreover A ≤ CN_2.

*Proof.* Divide P into 128ⁿ equal cubes ("small cubes"). Two of them are far if their column numbers differ by ≥ 6 in some direction. P splits if there are i ≠ i′ and far q, q′ with σ_i(q) ≥ θσ_i(P), σ_{i′}(q′) ≥ θσ_{i′}(P). Suppose that P does not split; let q_i have the largest σ_i-measure (≥ θσ_i(P)). For i ≥ 1 the small cubes far from q_0 have σ_i-measure < θσ_i(P), so σ_i(P∖11q_0) ≤ ¼σ_i(P). Similarly σ_0(P∖11q_1) ≤ ¼σ_0(P), and 11q_1 ⊂ 21q_0, since q_1 is not far from q_0. So σ_i(P∩21q_0) ≥ ¾σ_i(P) for all i, and P∩21q_0 lies in a cube P_1 ⊂ P of side ¼ℓ(P) (21/128 < ¼). Then A_{P_1} ≥ 4^{nm}(3/4)^mA_P ≥ 3^mA_P. Iterate as long as the cube does not split; since A < ∞ this ends with a cube P^♮ that splits. This gives (a). Let i, i′, q, q′, j be as in the definition of splitting for P^♮. If b = i, take e = i′, q_b = q, q_e = q′; similarly if b = i′. Otherwise let q_b be the small cube with the largest σ_b-measure; its j-th column number differs by ≥ 3 from that of q or of q′.
Lemma 1 (direction j) for the single cube P^♮ with 1_{q_b}, 1_{q_e} and 1_{P^♮} gives cA_{P^♮} ≤ CN_2; and A_P ≤ A_{P^♮}. ∎

Fix b, the level a, and k ≥ 0; let 𝒫^k = {P ∈ 𝒫_b: k(P) = k}. By Lemma 11(a) it is empty unless 3^{km}2^a ≤ A. For P ∈ 𝒫^k let e, j, q_b, q_e be as in the lemma for this b, let [t,t+w), w = ℓ(P^♮)/128, be the j-th column of q_b, and

 Z_P = {x ∈ P∩3P^♮: x_j ∉ [t−w,t+2w)}. Put **ε = θ(3/4)^k, ε′ = ε/16**. So σ_e(q_e) ≥ εσ_e(P).

We say that an index i ≠ b is *spread in P* if σ_i(Z_P) ≥ ε′σ_i(P).

**Lemma 12.** Let 𝒬 ⊂ 𝒫^k be σ_i-Carleson with constant B, i ≠ b.
(a) If i is spread in every P ∈ 𝒬, then Σ_{P∈𝒬}λ_P ≤ CN_2B^{1/2}. (b) If e(P,b) = i for every P ∈ 𝒬, then also Σ_{P∈𝒬}λ_P ≤ CN_2B^{1/2}.

*Proof.* Let u_P = h_i(P)1_{Z}, where Z is the left or right part of Z_P with σ_i(Z) ≥ ½ε′σ_i(P) ≥ ½ε′σ_i(P^♮) in (a), and Z = q_e in (b); v_P = h_b(P)1_{q_b}, ψ_l = G_l. Lemma 1 for the cubes P^♮ (for each direction j separately), with C_* = C, gives
 cΣ_Pz|P^♮|^{−m}Π_{l=0}^mh_l(P)σ_l(P^♮) ≤ CN_2‖(Σ_{P∈𝒬}h_i(P)²1_P)^{1/2}‖_{L^{p_i}(σ_i)}, z = ½ε′ or z = θ.
The left side is ≥ cΣz4^{nmk}(3/4)^{(m+1)k}λ_P, and z·4^{mk}(3/4)^{(m+1)k} ≥ c(3^m(3/4)²)^k ≥ c. The norm on the right side is ≤ CB^{1/2}: if p_i ≤ 2, its p_i-th power is ≤ Σ_{Q∈𝒫_i}h_i(Q)^{p_i}σ_i(Q)^{1−p_i/2}(Σ_{P:π_i(P)=Q}σ_i(P))^{p_i/2} ≤ CB^{p_i/2} as in Section 7. If p_i > 2 and ‖ψ‖_{L^{(p_i/2)′}(σ_i)} ≤ 1, ψ ≥ 0, then ∫Σh_i(P)²1_Pψdσ_i ≤ Σσ_i(P)inf_P(G_i²M_𝒟^{σ_i}ψ) ≤ B∫G_i²M_𝒟^{σ_i}ψdσ_i ≤ CB. ∎

**Lemma 13 (enlarging the set of Carleson indices).** Let 𝒞 ∋ b be a set of indices, |𝒞| ≤ m, and let 𝒬 ⊂ 𝒫^k be σ_i-Carleson with constant B for all i ∈ 𝒞. Then 𝒬 is the union of the sets
 𝒬_0 = {P: e(P,b) ∈ 𝒞}, 𝒬_1 = {P: e(P,b) ∉ 𝒞, every i ∉ 𝒞 is spread in P},
and of at most C(1+k) sets 𝒬′, each of which is σ_i-Carleson with constant B′ = max(B,K+1) for all i in a set 𝒞′ ⊋ 𝒞. Here K ≤ C(4/3)^kLo.

*Proof.* If P ∉ 𝒬_0∪𝒬_1, then e = e(P,b) ∉ 𝒞 and there is d ∉ 𝒞 that is not spread in P; d ≠ e, because σ_e(Z_P) ≥ σ_e(q_e) ≥ εσ_e(P). Divide the set of these P into C(1+k) subsets 𝒬_* on which e, d are fixed and log_2ℓ(P) is in a fixed residue class modulo 2k+8. If P,P′ ∈ 𝒬_*, P′ ⊊ P, then ℓ(P′) ≤ 2^{−2k−8}ℓ(P) ≤ w. The set 𝒬_* is a forest with respect to inclusion. A child P′ of P has type 1 if P′∩q_e ≠ ∅; then P′ ⊂ Z_P, because the columns of q_e and q_b differ by ≥ 3 and ℓ(P′) ≤ w. Otherwise it has type 2. So
 Σ_{type 1}σ_d(P′) ≤ σ_d(Z_P) < ε′σ_d(P), Σ_{type 2}σ_e(P′) ≤ σ_e(P)−σ_e(q_e) ≤ (1−ε)σ_e(P).
These are the inequalities (8.2) with ε instead of ε″. Let K be the smallest integer with exp(−εK/8) ≤ (C_{15}A^{C_{15}})^{−1}. As in Section 8 divide 𝒬_* into 𝒬^{top} (at most K−1 strict ancestors), 𝒬^e and 𝒬^d (at least K ancestors and k_1(P) < εK/4 or ≥ εK/4). The first set is Carleson with constant K for all σ_i, since at most K of its cubes contain a given point. By (8.3), with cubes P in place of P^♯, 𝒬^e is σ_e-Carleson with constant K+1: let T ∈ 𝒟, P ∈ 𝒬^e, P ⊂ T. The P with P^{[K]} ⊂ T have together at most the measure exp(−εK/8)Σ_{R∈𝒫_b,R⊂T}σ_e(R) ≤ exp(−εK/8)CA^{1/s_e}σ_e(T) ≤ σ_e(T) by (5.1). If P^{[K]} ⊄ T, then P has less than K strict ancestors in T, so at most K such P contain a given point. In the same way 𝒬^d is σ_d-Carleson with constant K+1. Take 𝒞′ = {0,…,m}, 𝒞∪{e}, 𝒞∪{d}, respectively. ∎

**Proof of Claim 4.** Start with 𝒬 = 𝒫^k, 𝒞 = {b}, B = 2, and apply Lemma 13 at most m times. So 𝒫^k is a union of at most C(1+k)^m sets 𝒬, for each of which there is 𝒞 ∋ b such that 𝒬 is σ_i-Carleson with constant B ≤ C(4/3)^kLo for i ∈ 𝒞, and either e(P,b) ∈ 𝒞 for all P ∈ 𝒬 (this includes the case 𝒞 = {0,…,m}), or 𝒬 = 𝒬_1 in the notation of the lemma. In the first case Σ_{P∈𝒬}λ_P ≤ CB^{1/2}N_2 by Lemma 12(b). In the second case |𝒞| ≤ m. Put
 Ψ = |𝒞|+2Σ_{i∉𝒞}s_i if |𝒞| ≥ 2, Ψ = 2Σ_{i≠b}s_i = 2(m−1+1/p_b) if 𝒞 = {b}.
Let F_P = P_*∩E_P and ζ_i(P) be as in Section 7. By Lemma 2(a), Πζ_i^{s_i} ≥ c2^{−a}, for every P ∈ 𝒬 there is an index i with
 (α) i ∈ 𝒞, |𝒞| ≥ 2 and ζ_i(P)^{s_i} ≥ c2^{−a/Ψ}, or (β) i ∉ 𝒞 and ζ_i(P) ≥ τ := c2^{−2a/Ψ}
(if all these inequalities were false, then Πζ_i^{s_i} would be smaller than c′2^{−a}; for 𝒞 = {b} use ζ_b ≤ 1). For fixed i the P with (α) satisfy Σλ_P ≤ C2^{a/Ψ}Σζ_i^{s_i}λ_P ≤ CBN_12^{a/Ψ}: for i ≠ b use Lemma 6(a) and Σh_i(P)^{p_i}σ_i(P) ≤ CB; for i = b use Lemma 6(b) with some d ∈ 𝒞∖{b}. The set of the P with (β) is σ_i-Carleson with constant τ^{−1}, as in (7.2), and i is spread in P; so Lemma 12(a) gives Σλ_P ≤ CN_2τ^{−1/2} = CN_22^{a/Ψ}.

**Ψ ≥ ψ := min(m+2β_min, 2(m−1+μ)).** This is clear for 𝒞 = {b}. For 2 ≤ |𝒞| ≤ m we have Ψ = m+1+Σ_{i∉𝒞}(1−2/p_i), and m+2β_min = m+1+(1−2/p_min). At most one of the p_i is < 2 (since Σ1/p_i = 1), and this is then p_min. If p_i ≥ 2 for all i ∉ 𝒞, every term is ≥ max(0,1−2/p_min). If p_i < 2 for one i ∉ 𝒞, this term is 1−2/p_min and the others are ≥ 0. So Ψ ≥ m+2β_min.

Consequently Σ_{P∈𝒫^k}λ_P ≤ C(1+k)^m(4/3)^kLo N_22^{a/ψ}. The k that occur satisfy 3^{km} ≤ A2^{−a}, so (4/3)^k ≤ (A2^{−a})^{ϑ/m}, ϑ = log_3(4/3) < 0.27. Since ψ ≤ m+2β_min < 2m, we have ϑ/m < 1/(2m) < 1/ψ. Therefore, by Lemma 4,
 Λ_𝒮(φ_0,…,φ_m) ≤ CLo N_2Σ_{0≤a≤log_2A}(1+log_2A−a)^{m+1}(A2^{−a})^{ϑ/m}2^{a/ψ} ≤ C Lo N_2A^{1/ψ}.
Hence **‖𝒜_{𝒮,m}‖ ≤ C log(e+[w⃗])[w⃗]^{1/(pψ)}N_2(w⃗)**, which is Claim 4 with the first power of the logarithm. ∎

## 12. Claims 5 and 6: one family of examples for every n ≥ 1

Divide {0,…,m} into two non-empty sets 𝒜 (core) and ℬ (peaks). Put α = Σ_{i∈𝒜}s_i, 1/r = Σ_{i∈𝒜}1/p_i = |𝒜|−α ∈ (0,1), t = α/(m−α), θ_i = ts_i for i ∈ ℬ. Then

 (12.1) Σ_{i∈ℬ}θ_i = α, Σ_{i∈ℬ}(s_i+θ_i) = m, Σ_{i∈ℬ}1/p_i = 1/r′.

**Proposition 14.** For all large integers J there are weights σ_0,…,σ_m with Πσ_i^{s_i} = 1 and a 2-Carleson family 𝒮 such that, with χ = J^{1/max(2,r)} and L ≈ log J,
 c(JL)^αχ^{|ℬ|} ≤ A ≤ C(JL)^αχ^{|ℬ|}, ‖𝒜_{𝒮,m}‖ ≥ cJ^{|𝒜|}L^αχ^{|ℬ|}, N_2 ≤ CJ^{|𝒜|}(L^αχ^{|ℬ|−1}+L^{|𝒜|}).

*The balls and the core* ([EW, Section 8.1]). Let L = ⌈C_5log_2J⌉ with a large C_5 = C_5(n,m,p_i), λ = 2^{−L}, e = e_1, ℓ_k = λ^k. For words I ∈ {1,−1}^k, 0 ≤ k ≤ J: c_∅ = 0, c_{Iς} = c_I+¼ςℓ_ke, D_I = {|x−c_I| < ½ℓ_{|I|}}, Z_I = D_I∖(D_{I+}∪D_{I−}), d_I(x) = min(|x−c_{I+}|,|x−c_{I−}|) (|I| < J). The density ω is
 (JL)^{−1}2^{−k}d_I^{−n} on Z_I, |I| = k ≤ J−2; 2^{−k}max((JL)^{−1}d_I^{−n},(½λℓ_k)^nd_I^{−2n}) on Z_I, k = J−1; 2^{−J+1}(½ℓ_J)^{−n} on D_I, |I| = J; (JL)^{−1} outside D_∅.
Let ℐ_* be the set of the words with |I| ≤ J−2, B_I = {|x−c_I| < ℓ_{|I|}/16} for I ∈ ℐ_*, 𝔹 = ∪B_I.
*Nodes.* Ordinary nodes: the balls D_I; D_{I,ς,i} = {|x−c_{Iς}| < 2^{−i}ℓ_k}, |I| = k < J, 3 ≤ i ≤ L; and, in addition to [EW], the balls D_{(h)} = {|x| < 2^{h−1}}, h = 1,2,…. Peak nodes: D_{I,0,i} = {|x−c_I| < 2^{−i}ℓ_k}, I ∈ ℐ_*, 4 ≤ i ≤ i_0. The nodes form a tree by inclusion. ϱ_ν is the radius, k(ν) the length of the word (0 for D_{(h)}), E_ν is D_ν without its children, E_ν^* is the union of E_ν and of the sets E_{ν′} of the parent and of the children. Facts from [EW, 8.1]:
(N1) The E_ν form a partition, the E_ν^* have bounded overlap; the radius of a child is between ⅛ and ½ of that of the parent.
(N2) If x ∈ E_ν, y ∉ E_ν^*, then |x−y| ≥ cϱ_ν. If x lies in a child of a child ν′ of ν and y ∉ D_{ν′}, then |x−y| ≥ cϱ_ν.
(N3) ω is comparable to a constant on every E_ν^*. (N4) On D_I ω depends only on |I| and x−c_I.
(N5) For ordinary ν ≠ D_{(h)}: ω(D_ν) ≈ 2^{−k(ν)}, ω ≥ c(JL)^{−1}2^{−k(ν)}ϱ_ν^{−n} on D_ν; ω(E_ν) ≤ C2^{−k(ν)}/(JL) if k(ν) ≤ J−2, ω(Z_I) ≤ C2^{−|I|}/J if I ∈ ℐ_*. The core ∪_{|I|=J}D_I carries at least c2^{−k(ν)} of ω(D_ν).

*The weights.* Let δ = 2^{4−i_0} with δ ≤ J^{−2/max(2,r)} < 2δ; so δ^{−1/2} ≈ χ. For i ∈ ℬ and |v| < 1 let Γ^{(i)}(v) = max(|v|,δ)^{−n−p_i′/2}, and Γ_I^{(i)}(x) = Γ^{(i)}(16(x−c_I)/ℓ_{|I|}) on B_I. Define
 for i ∈ ℬ: σ_i = ω^{−t} outside 𝔹, σ_i = ω^{−t}Γ_I^{(i)} on B_I (I ∈ ℐ_*);
 for i ∈ 𝒜: σ_i = σ := ω outside 𝔹, σ_i = σ := ωΠ_{l∈ℬ}(Γ_I^{(l)})^{−s_l/α} on B_I.
Then Πσ_i^{s_i} = 1 by (12.1), σ ≤ ω, σ = ω outside 𝔹, all weights are bounded above and below for fixed J and comparable to constants on every E_ν^*. By (N4) and the radial form of Γ_I^{(i)}: σ(D_{I+}) = σ(D_{I−}). By (N5) σ(D_ν) ≈ 2^{−k(ν)} for ordinary ν ≠ D_{(h)}.
*Masses.* Since ∫_{|v|<1}Γ^{(i)} ≈ δ^{−p_i′/2} ≈ χ^{p_i′} and ∫_{|v|<1}|v|^{p_i′}Γ^{(i)} ≤ C, we get for i ∈ ℬ, for ordinary ν with k = k(ν), and for I ∈ ℐ_* with |I| = k:
 (12.2) σ_i(E_ν)^{s_i} ≤ C(JL2^k)^{θ_i}ϱ_ν^{n(s_i+θ_i)}, σ_i(B_I)^{s_i} ≈ (JL2^k)^{θ_i}ℓ_k^{n(s_i+θ_i)}χ, (∫_{B_I}(|x−c_I|/ℓ_k)^{p_i′}dσ_i)^{s_i} ≤ C(JL2^k)^{θ_i}ℓ_k^{n(s_i+θ_i)}.
(For ν = D_{(h)}: σ_i(E_ν)^{s_i} ≈ (JL)^{θ_i}ϱ_ν^{ns_i}, σ(E_ν) ≈ (JL)^{−1}ϱ_ν^n.)
*Peak nodes.* For D = D_{I,0,i}, η = 2^{4−i} ≥ δ, ω is constant on B_I up to factors, and
 (12.3) A_D := |D|^{−m}Π_lσ_l(D)^{s_l} ≤ C(sup_{|v|<η}Π_{l∈ℬ}Γ^{(l)}(v)^{−s_l})Π_{l∈ℬ}(η^{−n}δ^{−p_l′/2})^{s_l} ≤ Cη^{n(m−α)+|ℬ|/2}η^{−n(m−α)}χ^{|ℬ|} = Cχ^{|ℬ|}η^{|ℬ|/2}.

## 13. The norms of the operators; end of the proofs of Claims 5 and 6

**Proof of N_2 ≤ CJ^{|𝒜|}(L^αχ^{|ℬ|−1}+L^{|𝒜|}).** Put N_* = J^{|𝒜|}(L^αχ^{|ℬ|−1}+L^{|𝒜|}). Since max(2,r) ≥ r and α+1/r = |𝒜|,

 (13.0) χ ≤ J^{1/r}, hence (JL)^αχ^{|ℬ|} ≤ CN_*; and J^{|𝒜|−1}L^αχ^{|ℬ|} ≤ N_* because χ ≤ J.

Let K be the kernel K_{0i}^j; it is odd, homogeneous of degree −mn, |K| ≤ 2D^{−mn}. Let f_l = φ_lσ_l ≥ 0 be bounded with bounded support, ‖φ_l‖_{L^{p_l}(σ_l)} = 1, 0 ≤ l ≤ m. For x_0 let ν(x_0) be the node with x_0 ∈ E_{ν(x_0)}.
*Local part:* all x_l ∈ E^*_{ν(x_0)}. As in Section 10 (weights comparable to constants on E_ν^*, bounded overlap, unweighted boundedness [GT]) it is ≤ C. In the rest let ν be the smallest node containing x_0,…,x_m. By (N2) D ≥ cϱ_ν, |K| ≤ Cϱ_ν^{−mn} (as in [EW, (8.5)]).
*Peak nodes:* if ν = D_{I,0,i}, then by (0.4) and (12.3) for fixed i the integral is ≤ CΣ_IA_DΠ_l(∫_Dφ_l^{p_l}dσ_l)^{1/p_l} ≤ Cχ^{|ℬ|}2^{−i|ℬ|/2}; the sum over i is ≤ Cχ^{|ℬ|} ≤ CN_*.
*Large nodes:* ν = D_{(h)}, h ≥ 1. Let F_{l,h′} = ‖φ_l1_{E_{D_{(h′)}}}‖_{L^{p_l}(σ_l)}. By (12.2) and (13.1) below for D_∅,
 ∫_{D_{(h)}}f_i ≤ C(JL)^{θ_i}(χ+Σ_{h′≤h}2^{h′ns_i}F_{i,h′}) (i ∈ ℬ), ∫_{D_{(h)}}f_i ≤ C(1+Σ_{h′≤h}2^{h′ns_i}F_{i,h′}) (i ∈ 𝒜).
Expand Σ_h2^{−hmn}Π_l∫_{D_{(h)}}f_l. A term in which the sums over h′ occur for the indices of a set 𝒥 is at most C(JL)^αχ^{|ℬ|}Σ_{h≥1}2^{−hn(m−Σ_{𝒥}s_l)}Π_{l∈𝒥}(Σ_{h′≤h}2^{−(h−h′)ns_l}F_{l,h′}) ≤ C(JL)^αχ^{|ℬ|} (if 𝒥 is the set of all indices use Hölder's inequality and Σ1/p_l = 1, otherwise the exponent of 2^{−h} is positive). So these terms are ≤ CN_*.

*Ordinary nodes ν ≠ D_{(h)}.* For i ∈ ℬ write f_i = f_i^0+f_i^1, f_i^1 = f_i1_𝔹. Let F^0_{i,ν} = ‖φ_i1_{E_ν∖𝔹}‖_{L^{p_i}(σ_i)}, F^1_{i,ν} = ‖φ_i1_{B_I}‖_{L^{p_i}(σ_i)} if ν = D_I, I ∈ ℐ_*, and 0 otherwise. For a sequence F put
 F̂_ν = Σ_{ν′⊂ν}(ϱ_{ν′}/ϱ_ν)^{c_i}2^{(k(ν′)−k(ν))θ_i}F_{ν′}, c_i = n(s_i+θ_i)/2.
Then ‖F̂‖_{ℓ^{p_i}} ≤ C‖F‖_{ℓ^{p_i}}: for given ν and h ≥ 0 the ν′ ⊂ ν with 2^{−h−1}ϱ_ν < ϱ_{ν′} ≤ 2^{−h}ϱ_ν satisfy k(ν′)−k(ν) ≤ h/L+C and their number is ≤ C2^{h/L}; for given ν′ and h there are ≤ C such ν; as L is large, Schur's test applies. Let t_ν = 1 if ν = D_I and t_ν = 2^{−(L−i)c}, c = min_ic_i, if ν = D_{I,ς,i}; in the second case all peaks in D_ν lie in D_{Iς}, whose radius is 2^{−(L−i)−1}ϱ_ν. By Hölder's inequality and (12.2), with k = k(ν),
 (13.1) ∫_{D_ν}f_i^0 ≤ C(JL2^k)^{θ_i}ϱ_ν^{n(s_i+θ_i)}F̂^0_{i,ν}, ∫_{D_ν}f_i^1 ≤ C(JL2^k)^{θ_i}ϱ_ν^{n(s_i+θ_i)}χt_νF̂^1_{i,ν} (i ∈ ℬ).
For i ∈ 𝒜 let Φ_i(x) be the supremum of the means ⟨φ_i⟩^σ_{D_ν} over the ordinary ν ∋ x, ν ≠ D_{(h)}. Nodes are nested or disjoint, so ‖Φ_i‖_{L^{p_i}(σ)} ≤ C, and
 (13.2) ∫_{D_ν}f_i ≤ C2^{−k(ν)}inf_{D_ν}Φ_i; for H ≥ 0: Σ_νt_ν^c2^{−k(ν)}inf_{D_ν}H ≤ CJ∫_{D_∅}H dσ, Σ_ν2^{−k(ν)}inf_{D_ν}H ≤ CJL∫_{D_∅}Hdσ (any fixed c > 0 in the first sum),
because Σ_{ν∋x}t_ν^c ≤ CJ. By Hölder's inequality ∫Π_{i∈𝒜}Φ_i^rdσ ≤ C. (13.3)
We multiply (13.1) and (13.2). By (12.1) and α−|𝒜| = −1/r, for a term with the functions f_i^1 for i ∈ ℬ_1 and f_i^0 for i ∈ ℬ∖ℬ_1
 (13.4) ϱ_ν^{−mn}Π_l∫_{D_ν}(·) ≤ C(JL)^αχ^{|ℬ_1|}t_ν^{[ℬ_1≠∅]}Π_{i∈ℬ}F̂_{i,ν}·2^{−k(ν)/r}inf_{D_ν}Π_{i∈𝒜}Φ_i.
Add over ν and use Hölder's inequality with Σ_{ℬ}1/p_i = 1/r′, (13.2), (13.3): the sum is ≤ C(JL)^{α+1/r} = C(JL)^{|𝒜|} if ℬ_1 = ∅, and ≤ C(JL)^αχ^{|ℬ_1|}J^{1/r} = CJ^{|𝒜|}L^αχ^{|ℬ_1|} if ℬ_1 ≠ ∅. **So all terms with ℬ_1 ≠ ℬ are ≤ CN_*.**

*All functions with i ∈ ℬ are f_i^1.* Then x_i ∈ B_{I_i}, and D_{I_i} ⊂ D_ν for i ∈ ℬ (an ordinary node that meets B_{I_i} contains D_{I_i}).
(1) *Not all I_i are equal.* Then ϱ_{D_{I_i}} ≤ λϱ_ν for some i ∈ ℬ. If only such ν′ are admitted in F̂^1_{i,ν}, then (13.1) holds with the additional factor λ^{c}. So these terms are ≤ Cλ^{c}(JL)^C ≤ C if C_5 is large.
(2) *All I_i = I, and x_l lies, for some l ∈ 𝒜, in a child of ν different from the one that contains D_I, ν ⊋ D_I.* Then ν = D_{I′}, I ≠ I′, ϱ_{D_I} ≤ λϱ_ν, and again these terms are ≤ C.
(3) *All I_i = I, ν ⊋ D_I, x_l ∈ E_ν for some l ∈ 𝒜.* Then k = k(ν) ≤ J−3 and ∫_{E_ν}f_l ≤ F′_{l,ν}(C2^{−k}/(JL))^{s_l}, F′_{l,ν} = ‖φ_l1_{E_ν}‖_{L^{p_l}(σ)}, by (N5). With this instead of (13.2) for the index l, and since α−s_l−(|𝒜|−1) = −1/r_l, 1/r_l := Σ_{i∈𝒜∖{l}}1/p_i, the sum over ν is at most
 C(JL)^{α−s_l}χ^{|ℬ|}Σ_νΠ_{i∈ℬ}F̂^1_{i,ν}F′_{l,ν}t_ν2^{−k(ν)/r_l}inf_{D_ν}Π_{i∈𝒜∖{l}}Φ_i ≤ C(JL)^{α−s_l}χ^{|ℬ|}J^{1/r_l} ≤ CJ^{|𝒜|−1}L^αχ^{|ℬ|} ≤ CN_*
(Hölder's inequality with 1/r′+1/p_l+1/r_l = 1; if 𝒜 = {l}, the last factors are absent), because α−s_l+1/r_l = |𝒜|−1.
(4) *All I_i = I, ν = D_I, some x_l ∈ Z_I, l ∈ 𝒜.* The same computation with Z_I in place of E_ν, σ(Z_I) ≤ C2^{−|I|}/J and ν running only through the D_I gives CJ^{−s_l}(JL)^αχ^{|ℬ|}J^{1/r_l} = CJ^{|𝒜|−1}L^αχ^{|ℬ|} ≤ CN_*.
(5) *Main terms: all I_i = I, |I| = k, and x_l ∈ D_{I+}∪D_{I−} for all l ∈ 𝒜.* (These configurations never belong to the local part.) For x_l ∈ D_{Iς_l} (l ∈ 𝒜), x_i ∈ B_I (i ∈ ℬ) we have D ≥ cℓ_k, and by homogeneity and the C¹-smoothness of K off the diagonal
 |K(x)−ℓ_k^{−mn}κ(ς)| ≤ Cℓ_k^{−mn}(λ+Σ_{i∈ℬ}|x_i−c_I|/ℓ_k),
where κ(ς), ς ∈ {1,−1}^𝒜, is the value of K at x_l = ¼ς_le (l ∈ 𝒜), x_i = 0 (i ∈ ℬ). **As K is odd, κ(−ς) = −κ(ς), so Σ_ςκ(ς) = 0.**
*Errors.* By the third estimate in (12.2) a factor |x_i−c_I|/ℓ_k replaces χ by 1 for one i ∈ ℬ. As in (13.4) for the nodes D_I, whose number at a point is ≤ J, the errors are ≤ C(JL)^α(χ^{|ℬ|−1}+λχ^{|ℬ|})J^{1/r} ≤ CJ^{|𝒜|}L^αχ^{|ℬ|−1} ≤ CN_*, since λχ ≤ 1.
*Main part.* Let U_l = ∫_{D_{I+}∪D_{I−}}f_l, Δ_l = ∫_{D_{I+}}f_l−∫_{D_{I−}}f_l. The main part for I is
 ℓ_k^{−mn}Π_{i∈ℬ}∫_{B_I}f_i·2^{−|𝒜|}Σ_ςκ(ς)Π_{l∈𝒜}(U_l+ς_lΔ_l).
The coefficient of ΠU_l is Σκ(ς) = 0, and |Δ_l| ≤ U_l; so it is ≤ Cℓ_k^{−mn}Π_{ℬ}∫_{B_I}f_iΣ_{l_0∈𝒜}|Δ_{l_0}|Π_{l∈𝒜∖{l_0}}U_l. Since σ(D_{I+}) = σ(D_{I−}) ≤ C2^{−k}, |Δ_{l_0}| ≤ C2^{−k}d_I with d_I = |⟨φ_{l_0}⟩^σ_{D_{I+}}−⟨φ_{l_0}⟩^σ_{D_{I−}}|. As in (13.4) the sum over I is at most
 C(JL)^αχ^{|ℬ|}Σ_{l_0}Σ_{I∈ℐ_*}Π_{i∈ℬ}F^1_{i,D_I}·2^{−|I|/r}d_Iinf_{D_I}Π_{l≠l_0}Φ_l ≤ C(JL)^αχ^{|ℬ|}Σ_{l_0}(Σ_I2^{−|I|}d_I^rinf_{D_I}Π_{l≠l_0}Φ_l^r)^{1/r}.
On D_∅ with the measure σdx let 𝔉_k be the σ-algebra generated by the D_I with |I| ≤ k, and 𝔡_kφ = E[φ|𝔉_k]−E[φ|𝔉_{k−1}]. On D_{I±}, |I| = k, 𝔡_{k+1}φ = ⟨φ⟩_{D_{I±}}−⟨φ⟩_{D_I}; so for H ≥ 0 2^{−k}d_I^rinf_{D_I}H ≤ C∫_{D_{I+}∪D_{I−}}|𝔡_{k+1}φ_{l_0}|^rHdσ. Hence the last sum over I is at most
 C∫_{D_∅}Σ_{k≤J}|𝔡_kφ_{l_0}|^rΠ_{l≠l_0}Φ_l^rdσ ≤ CJ^{(1−r/2)_+}∫(Σ_k|𝔡_kφ_{l_0}|²)^{r/2}ΠΦ_l^rdσ ≤ CJ^{(1−r/2)_+}
by Hölder's inequality (Σ_{l∈𝒜}r/p_l = 1) and Burkholder's inequality in L^{p_{l_0}}(σ). So the main part is ≤ C(JL)^αχ^{|ℬ|}J^{(1/r−1/2)_+}. Since α = |𝒜|−1/r and 1/r−(1/r−½)_+ = min(1/r,½) = 1/max(2,r), this is CJ^{|𝒜|}L^αχ^{|ℬ|}J^{−1/max(2,r)} = CJ^{|𝒜|}L^αχ^{|ℬ|−1} ≤ CN_*.
Altogether every form with a kernel K_{0i}^j is ≤ CN_* on nonnegative functions, and so on all functions. ∎

**The characteristic in Proposition 14.** Let Q be a cube and ν the smallest node containing Q. If ℓ(Q) < c_0ϱ_ν with small c_0 = c_0(n), then Q is not covered by the children of ν (their mutual distances are ≥ cϱ_ν), so Q meets E_ν, Q ⊂ E_ν^* by (N2), and A_Q ≤ C. If ℓ(Q) ≥ c_0ϱ_ν, then A_Q ≤ CA_{D_ν}. For peak nodes A_{D_ν} ≤ Cχ^{|ℬ|} by (12.3). For ordinary ν ≠ D_{(h)} (13.1) gives by duality σ_i(D_ν)^{s_i} ≤ C(JL2^k)^{θ_i}ϱ_ν^{n(s_i+θ_i)}χ for i ∈ ℬ, and σ(D_ν) ≤ C2^{−k}; so A_{D_ν} ≤ C(JL)^αχ^{|ℬ|}. For ν = D_{(h)} we have σ_i(D_ν)^{s_i} ≤ C(JL)^{θ_i}(χ+2^{hns_i}) (i ∈ ℬ), σ(D_ν)^{s_i} ≤ C(1+2^{hns_i}) (i ∈ 𝒜), and again A_{D_ν} ≤ C(JL)^αχ^{|ℬ|}. For Q = [−1,1)ⁿ: σ(Q) ≥ σ(D_∅) ≥ c and σ_i(Q)^{s_i} ≥ σ_i(B_∅)^{s_i} ≥ c(JL)^{θ_i}χ, so A ≥ c(JL)^αχ^{|ℬ|}.

**The sparse operator in Proposition 14.** For I ∈ ℐ_* let Q_I ⊃ D_I be a cube of one of the 3ⁿ lattices 𝒟^ι with ℓ_{|I|} ≤ ℓ(Q_I) ≤ 3ℓ_{|I|}. If D_I∩D_{I′} = ∅, then Q_I∩Q_{I′} = ∅ (the distance of D_I, D_{I′} is ≥ ¼ℓ_k, k = length of the longest common beginning, while the sides are ≤ 3λℓ_k), and Σ_{D_{I′}⊊D_I}|Q_{I′}| ≤ Σ_{i≥1}2^i3ⁿλ^{in}ℓ_{|I|}ⁿ ≤ |Q_I|. So 𝒮^ι = {Q_I ∈ 𝒟^ι} is 2-Carleson. Let with a small c
 φ_i = c1_{D_∅} (i ∈ 𝒜), φ_i = cΣ_{I∈ℐ_*}(2^{−|I|}/(Jσ_i(B_I)))^{1/p_i}1_{B_I} (i ∈ ℬ).
Then ‖φ_i‖_{L^{p_i}(σ_i)} ≤ 1, and for |I| = k by (12.2), (12.1)
 |Q_I|^{−m}Π_l∫_{Q_I}φ_ldσ_l ≥ cℓ_k^{−mn}2^{−k|𝒜|}Π_{i∈ℬ}(2^{−k}/J)^{1/p_i}(JL2^k)^{θ_i}ℓ_k^{n(s_i+θ_i)}χ = c2^{−k}J^{|𝒜|−1}L^αχ^{|ℬ|},
because −|𝒜|−1/r′+α = −1 and α−1/r′ = |𝒜|−1. The sum over the 2^k words of length k ≤ J−2 is ≥ cJ^{|𝒜|}L^αχ^{|ℬ|}. So max_ι‖𝒜_{𝒮^ι,m}‖ ≥ cJ^{|𝒜|}L^αχ^{|ℬ|}. This proves Proposition 14. ∎

**Proof of Claim 5.** Let p_min ≤ 2, 𝒜 = {a} with p_a = p_min. Then α = s_a = β_min, r = p_a ≤ 2, χ = J^{1/2}, |ℬ| = m ≥ 2; for large J L^{|𝒜|} ≤ L^αχ^{m−1}. So N_2 ≤ CJL^αχ^{m−1}, ‖𝒜_{𝒮,m}‖ ≥ cJL^αχ^m ≥ cχN_2, and A ≈ (JL)^αχ^m = L^αχ^{m+2β_min}. As L ≤ C log(e+A) and α/(m+2α) < 1,
 ‖𝒜_{𝒮,m}‖ ≥ c(log(e+A))^{−1}A^{1/(m+2β_min)}N_2, A^{1/(m+2β_min)} = [w⃗]^{1/(p(m+2β_min))}.
Moreover N_2 ≥ cA ≥ cχ^m by Lemma 11, so L ≤ C log(e+N_2), and with J = χ²: N_2 ≤ CL^αχ^{m+1}, ‖𝒜_{𝒮,m}‖ ≥ cL^αχ^{m+2} ≥ cN_2^{1+1/(m+1)}L^{−α/(m+1)} ≥ cN_2^{1+1/(m+1)}(log(e+N_2))^{−C}. As A → ∞ for J → ∞, Claim 5 is proved (w_i = σ_i^{−(p_i−1)}, i = 1,…,m; then v = σ_0). ∎

**Proof of Claim 6.** Let p_min > 2.
*e = m−1+p_min.* Let 𝒜 = {a}, p_a = p_min. Now r = p_min > 2, χ = J^{1/p_min}, and as before ‖𝒜_{𝒮,m}‖ ≥ cχN_2 and A ≈ (JL)^{s_a}χ^m = L^{s_a}χ^{m+p_mins_a} = L^{s_a}χ^{m−1+p_min}. So χ ≥ cA^{1/(m−1+p_min)}(log(e+A))^{−C}.
*e = 2m−1+2/p_max.* Let ℬ = {b}, p_b = p_max. Then 1/r = 1−1/p_max ≥ ½, r ≤ 2, χ = J^{1/2}, |𝒜| = m, α = m−s_b = m−1+1/p_max. So N_2 ≤ C(JL)^m, ‖𝒜_{𝒮,m}‖ ≥ cJ^mL^αχ ≥ cχL^{−C}N_2 and A ≈ (JL)^αχ = L^αχ^{2α+1}, 2α+1 = 2m−1+2/p_max. So ‖𝒜_{𝒮,m}‖ ≥ cA^{1/(2m−1+2/p_max)}(log(e+A))^{−C}N_2. ∎

*Remark.* For p_max ≥ 2 the second example works without the assumption p_min > 2. In general Proposition 14 gives for every partition 𝒜∪ℬ a loss ≥ c(log)^{−C}A^{1/Ψ′}, Ψ′ = |ℬ|+max(2,r)Σ_{i∈𝒜}s_i. If r ≤ 2 and |ℬ| ≥ 2, this is the number Ψ(ℬ) of Section 11.

**Consequence (b).** Let m ≥ 3, p ≥ 2, Λ > 1. Then p_0 = p′ ≤ 2 < p_i for i ≥ 1 (1/p_i < 1/p ≤ ½), so p_min = p′, β_min = 1/p, and m+2/p ≤ m+1 ≤ 2(m−1) < 2(m−1+μ). So ψ = m+2/p, pψ = mp+2, and Claims 4, 5 show that the infimum is 1/(mp+2). ✓

## 14. An identity in the half-plane (n = 1)

Let n = 1, m ≥ 2, and let f_1,…,f_m ≥ 0 be bounded functions with bounded support. For t > 0 put D_t² = Σ_i(x−y_i)²+t², v_i = x−y_i,
 h(x,t) = ∫D_t^{−(m−1)}Πf_i(y_i)dy, p = −h_t = (m−1)t∫D_t^{−(m+1)}Πf_i ≥ 0, q = h_x = −(m−1)∫(Σv_i)D_t^{−(m+1)}Πf_i, **Z = p+iq**, E = h_xx+h_tt.

**Lemma 15.** (a) E = (m²−1)∫D_t^{−(m+3)}Σ_{i≠j}v_iv_jΠf_i. **If f_1 = … = f_m, then E ≥ 0.**
(b) If Φ is holomorphic in a neighbourhood of {Re Z ≥ 0}, then ∂_tReΦ(Z) = ∂_xImΦ(Z)−E·ReΦ′(Z).
(c) For almost every x the limits at t → 0 are Z(x,0) = c_pΠf_i(x)+iq(x,0), q(x,0) = −(m−1)Σ_iR^{(i)}(f_1,…,f_m)(x), c_p = (m−1)∫_{ℝ^m}(1+|v|²)^{−(m+1)/2}dv.
(d) Let K > 0, t_1 > 0, χ ∈ C_c^1(ℝ), χ ≥ 0, E_− = max(−E,0). Then
 ∫χ log|1+KZ(x,t_1)|dx ≤ ∫χ log|1+KZ(x,0)|dx + (π/2)t_1∫|χ′|dx + K∫_0^{t_1}∫χE_−dxdt.
(e) p(x,t) ≥ c t^{−m}Π_i∫_{|y−x|<t}f_i.

*Proof.* (a) h_xx = (m−1)∫D_t^{−(m+3)}[(m+1)(Σv_i)²−mD_t²]Πf_i, h_tt = (m−1)∫D_t^{−(m+3)}[(m+1)t²−D_t²]Πf_i. As D_t² = Σv_i²+t², the sum is the formula in (a). Insert D_t^{−(m+3)} = Γ((m+3)/2)^{−1}∫_0^∞s^{(m+1)/2}e^{−sD_t²}ds. If all f_i = f, the integral over y is, for fixed s, e^{−st²}m(m−1)(∫ve^{−sv²}f(x−v)dv)²(∫e^{−sv²}f(x−v)dv)^{m−2} ≥ 0.
(b) p_x = −h_xt = −q_t and p_t = −h_tt = q_x−E. So p_t+iq_t = −i(p_x+iq_x)−E, and ∂_tReΦ(Z) = Re[Φ′(Z)(p_t+iq_t)] = Im[Φ′(Z)(p_x+iq_x)]−E ReΦ′(Z).
(c) p is an approximate identity of ℝ^m applied to f_1⊗…⊗f_m and taken at (x,…,x); if x is a Lebesgue point of the bounded functions f_i, then (x,…,x) is a Lebesgue point of the product. The kernel of q minus its sharp truncation at |v| > t is t^{−m}ω(v/t) with an odd function ω that is integrable (and bounded by C|v|^{−m−2} at ∞); so the difference tends to 0 at such points. The truncated integrals converge a.e. [GT].
(d) Let Φ(Z) = log(1+KZ). On Re Z ≥ 0 we have |ImΦ| < π/2 and 0 < ReΦ′ = Re K/(1+KZ) ≤ K. So d/dt∫χ log|1+KZ|dx = −∫χ′ImΦ dx−∫χE ReΦ′dx ≤ (π/2)∫|χ′|+K∫χE_−. Integrate over (t_0,t_1) and let t_0 → 0. Dominated convergence: log|1+KZ| ≤ K|Z|, p is bounded, and sup_t|q(·,t)| is locally in L² by the maximal truncation theorem.
(e) If |v_i| < t for all i, then D_t² ≤ (m+1)t². ∎

## 15. Lower bound on a large set, and Claim 8

**Lemma 16.** Let n = 1, m ≥ 2. There are c_0 ∈ (0,1), C_0 ≥ 1, depending only on m, with the following property. Let P be an interval, λ ≥ 1, let φ ≥ 0 on P with ∫_Pφ = 1, and let f_1,…,f_m ≥ 0 be bounded functions with bounded support such that f_i = M_iφ on P with numbers M_i > 0 and Π_i⟨f_i⟩_T ≤ λΠ_i⟨f_i⟩_P for all intervals T ⊃ P. Put Π_P = Π_iM_i/|P|^m. Then there is F ⊂ P with |F| ≥ c_0λ^{−C_0}|P| such that at every x ∈ F

 φ(x) ≥ c_0λ^{−C_0}|P|^{−1} or |Σ_iR^{(i)}(f_1,…,f_m)(x)| ≥ c_0λ^{−C_0}Π_P.

*Proof.* By scaling let P = [0,1], M_i = 1. Then Π_if_i(T) ≤ λ|T|^m for T ⊃ P, and every factor is ≥ 1 (we write f(T) = ∫_Tf). (15.1)
Let Z, p, q, E be as in Section 14 for f_1,…,f_m and u = q(·,0) = −(m−1)ΣR^{(i)}(f_1,…,f_m). For x ∈ P Z(x,0) = c_pφ(x)^m+iu(x) a.e.

*The negative part of E.* Let 0 < ϱ ≤ ¼, x ∈ P, dist(x,∂P) ≥ ϱ. Write f_i = φ1_P+e_i. In the expansion of E the term in which all functions are φ1_P is ≥ 0 by Lemma 15(a). In every other term some y_i ∉ P, so D_t ≥ ϱ; and |Σ_{i≠j}v_iv_j|D_t^{−m−3} ≤ mD_t^{−m−1}. Divide according to 2^r ≤ D_t < 2^{r+1}; then all y_i lie in an interval T ⊃ P with |T| ≤ C max(1,2^r). So by (15.1)
 (15.2) E_−(x,t) ≤ CΣ_{2^r≥ϱ/2}2^{−r(m+1)}λmax(1,2^r)^m ≤ Cλϱ^{−m−1} for all t > 0.

*The far part of u.* Let u_∞ be the part of the integral for u over the (y_i) with some y_i ∉ [−1,2]. The kernel has the derivative O(D_0^{−m−1}) in x; as in (15.2) |u_∞(x)−u_∞(x′)| ≤ C_1λ for x,x′ ∈ P. (15.3) Let u_0 = u−u_∞; it is formed with the functions f_i1_{[−1,2]}, Πf_i([−1,2]) ≤ 3^mλ. By the weak type inequality L¹×…×L¹ → L^{1/m,∞} [GT]
 (15.4) |{x: |u_0(x)| > s}| ≤ C(λ/s)^{1/m}.

Let ϱ ∈ (0,1/40) be a small number that will be chosen as a power cλ^{−C}.

**Case A: ∫_{[2ϱ,1−2ϱ]}φ ≥ ϱ.** If |u_∞(½)| ≥ C_2λ with a large C_2, then by (15.3), (15.4) |u| ≥ 1 on a subset of P of measure ≥ ½, and we are done. So let |u_∞| ≤ C_2λ+C_1λ on P. Then by (15.4) and Chebyshev's inequality for φ
 (15.5) |{x ∈ P: |Z(x,0)| > s}| ≤ C(λ/s)^{1/m} for s ≥ C_3λ.
Let t_1 = c_4λ^{−1}ϱ^{2m+1} with a small c_4. Cover [2ϱ,1−2ϱ] by at most 2/t_1 intervals of length t_1 and let I_0 (centre x_0) be the one with the largest φ-mass; so A_0 := t_1^{−1}∫_{I_0}φ ≥ ϱ/2. Let χ ∈ C_c^1, 0 ≤ χ ≤ 1, χ = 1 on |x−x_0| ≤ t_1, χ = 0 for |x−x_0| ≥ 2t_1, ∫|χ′| = 2. For |x−x_0| ≤ t_1/2 the interval (x−t_1,x+t_1) contains I_0 up to end points, so p(x,t_1) ≥ c_5A_0^m by Lemma 15(e). Let K = e^{10}/(c_5A_0^m) ≤ Cϱ^{−m}. Lemma 15(d) and (15.2) (the support of χ has distance ≥ ϱ from ∂P) give
 10t_1 ≤ ∫χlog|1+KZ(x,t_1)|dx ≤ ∫χlog|1+KZ(x,0)|dx+πt_1+K·4t_1²·Cλϱ^{−m−1},
and the last term is ≤ t_1 if c_4 is small. So ∫χlog|1+KZ(x,0)|dx ≥ 5t_1. Let F = {|x−x_0| ≤ 2t_1: K|Z(x,0)| > ½}. Outside F the integrand is ≤ ½; hence ∫_Flog(1+K|Z(x,0)|)dx ≥ 3t_1. On the other hand, by (15.5) with s = C_3λe^r,
 ∫_Flog(1+K|Z|) ≤ |F|log(1+KC_3λ)+∫_0^∞min(|F|,Ce^{−r/m})dr ≤ C|F|(1+log(λ/ϱ)+log(1/|F|)).
With y = |F|/t_1 ≤ 4 this says 3 ≤ Cy(1+log(λ/ϱ)+log(1/t_1)+log(1/y)); so y ≥ c/(1+log(λ/(ϱt_1)))² and |F| ≥ cλ^{−C}. On F |Z(x,0)| > 1/(2K) ≥ cϱ^m, so φ(x)^m ≥ cϱ^m or |u(x)| ≥ cϱ^m. This is the assertion.

**Case B: ∫_{[2ϱ,1−2ϱ]}φ < ϱ.** By reflection we may assume ∫_{[0,2ϱ)}φ ≥ ⅜. Let ρ = c_6λ^{−1/m}, J = (ρ,2ρ), J′ = (K_2ρ,2K_2ρ) with constants K_2 = K_2(m) and then c_6 = c_6(m) such that 2K_2ρ ≤ ¼; let ϱ ≤ ρ/8. Divide f_i1_{[−1,2]} = ℓ_i+μ_i+r_i, the restrictions to [−1,2ϱ), [2ϱ,1−2ϱ], (1−2ϱ,2]. For x ∈ J∪J′:
(1) The term of u_0 with all ℓ_i is −L(x), L(x) = (m−1)∫(Σv_i)D_0^{−m−1}Πℓ_i with all v_i > 0. The derivative of the kernel in x is D_0^{−m−3}(mD_0²−(m+1)(Σv_i)²) < 0, because D_0² = Σv_i² ≤ (Σv_i)². So L decreases. The points y_i ∈ [0,2ϱ) alone show L(x)−L(x′) ≥ c_7ρ^{−m}−C(K_2ρ)^{−m} ≥ ½c_7ρ^{−m} for x ∈ J, x′ ∈ J′ if K_2 is large.
(2) The terms with some r_i and no μ_i are ≤ CΠf_i([−1,2]) ≤ Cλ, since D_0 ≥ ½.
(3) The terms with some μ_i: one mass is ≤ ϱ, the others are ≤ 3^mλ; by the weak type inequality their sum is ≤ (c_7/32)ρ^{−m} outside a set Y with |Y| ≤ Cρ(ϱλ^{m−1})^{1/m} ≤ ρ/4 if ϱ ≤ cλ^{−(m−1)}.
(4) u_∞ varies by at most C_1λ on P.
If c_6 is small, then (C+C_1)λ ≤ (c_7/16)ρ^{−m}. So u(x′)−u(x) ≥ ¼c_7ρ^{−m} for x ∈ J∖Y, x′ ∈ J′∖Y, and |u| ≥ ⅛c_7ρ^{−m} ≥ c on J∖Y or on J′∖Y. This is the assertion with |F| ≥ ρ/2. ∎

**Proof of Claim 8.** *We prove more: for every interval Q and every bounded f ≥ 0 with support in Q*

 **∫_QMf dx ≤ C_m(∫_Q|R^{(1)}(f,…,f)|^{1/m}dx+∫f dx)** (integration over Q only on the right side).

Let ∫f > 0 and let M_Q be the maximal operator over the dyadic subintervals of Q. For s ≥ ⟨f⟩_Q let T_j be the maximal dyadic subintervals of Q with ⟨f⟩_{T_j} > s. If Mf(x) > 4s, x ∈ Q, then x ∈ ∪3T_j [an interval I ∋ x with ⟨f⟩_I > 4s and |I| ≤ |Q| is covered, up to a set outside Q, by two dyadic intervals of length ≤ 2|I| (or by Q); one of them has ⟨f⟩ > s, so it lies in some T_j, and I ⊂ 3T_j; if |I| > |Q|, then ⟨f⟩_I < ⟨f⟩_Q ≤ s]. So |{x ∈ Q: Mf > 4s}| ≤ 3|{x ∈ Q: M_Qf > s}|, and
 (15.6) ∫_QMf ≤ 4∫f+12∫_QM_Qf.
Let 𝒯 contain Q and, with T, the maximal dyadic T′ ⊊ T with ⟨f⟩_{T′} > 4⟨f⟩_T. Then M_Qf ≤ 4Σ_{T∈𝒯}⟨f⟩_T1_T, and at every point the numbers ⟨f⟩_T, T ∋ x, grow at least like powers of 4.
Let λ_0 ≥ 1. If there is an interval I ⊃ T with ⟨f⟩_I > λ_0⟨f⟩_T, then ⟨f⟩_T < λ_0^{−1}Mf(x) for all x ∈ T; for fixed x the sum of ⟨f⟩_T over these T ∋ x is ≤ 2λ_0^{−1}Mf(x). For the other T ∈ 𝒯 we use Lemma 16 with P = T, f_i = f, φ = f/∫_Tf, λ = λ_0^m; note Σ_iR^{(i)}(f,…,f) = mR^{(1)}(f,…,f). It gives F_T ⊂ T, |F_T| ≥ c|T|, with ⟨f⟩_T ≤ C(f(x)+|R^{(1)}(f,…,f)(x)|^{1/m}) for x ∈ F_T, c and C depending on m, λ_0. Hence ∫_Tf ≤ C∫_{F_T}⟨f⟩_Tdx, and for fixed x the sum of the geometrically growing numbers ⟨f⟩_T over the T with x ∈ F_T is ≤ C(f(x)+|R^{(1)}(f,…,f)(x)|^{1/m}). Altogether
 ∫_QM_Qf ≤ 4Σ_{T∈𝒯}∫_Tf ≤ 8λ_0^{−1}∫_QMf+C(λ_0)∫_Q(f+|R^{(1)}(f,…,f)|^{1/m})dx.
Insert this into (15.6), take λ_0 = 200 and note that ∫_QMf ≤ |Q|‖f‖_∞ < ∞. ∎

## 16. Claim 7: the potentials (n = 1, m = 2)

In Sections 16–18 n = 1, m = 2; so N_1 = N_2 =: N. Let b ∈ {0,1,2}, let c, d be the other two indices, x = x_b, y = x_c, z = x_d, v = x−y, w = x−z. T_{bj} (j = c,d) is the bilinear operator with the kernel K_{bj} and the output variable x_b; its norm L^{p_c}(σ_c)×L^{p_d}(σ_d) → L^{p_b′}(σ_b) is ≤ 2N.

**Proposition 17.** There is a real function H = H_b(v,w,t), homogeneous of degree −1 and real-analytic in a neighbourhood of {t ≥ 0}∖{0}, with
(H1) ∂_tH(v,w,0) = 0 for (v,w) ≠ 0, and P := −∂_tH ≥ c t(t²+v²+w²)^{−3/2} for t > 0;
(H2) k := (∂_v+∂_w)H(·,·,0) satisfies k(v,w) = ½(k_1(v,w)+k_1(w,v)), where k_1 is a linear combination of the kernels K_{bc}, K_{bd} with absolute constant coefficients;
(H3) E := (∂_v+∂_w)²H+∂_t²H satisfies ∬E(x−y,x−z,t)f(y)f(z)dydz ≥ 0 for all x, all t > 0 and all real bounded f with bounded support.

*Proof for b = 0.* H = (v²+w²+t²)^{−1/2}; here D² = v²+w², k_1 = −(v+w)D^{−3} = −(K_{01}+K_{02}). This is Section 14.

*Proof for b = 1* (b = 2 follows by exchanging the indices 1 and 2). Let c = 0, d = 2. Now D² = (x_0−x_1)²+(x_0−x_2)² = v²+(v−w)² =: Q(v,w), K_{10} = vQ^{−3/2}, K_{12} = wQ^{−3/2}. The function (Q+t²)^{−1/2} does not satisfy (H3) [its symbol 2πβ²e^{−tR_1}/R_1, see below, after symmetrization and β → −β, vanishes at (0,0) but not at (α,0), so it is not a positive definite kernel]. We use
 k_1 := (∂_v+0.7∂_w)Q^{−1/2} = (−1.3v+0.3w)Q^{−3/2} = −1.3K_{10}+0.3K_{12}, k = ½(k_1(v,w)+k_1(w,v)).

*The symbol.* The Fourier transform F̂(α,β) = ∬Fe^{−i(αv+βw)} of Q^{−1/2} is 2π/R_1, R_1² = (α+β)²+β² (inverse matrix, determinant 1). With R_2² = (α+β)²+α² we get k̂ = i(α+β)m_0,
 m_0 = π[(α+0.7β)/R_1+(β+0.7α)/R_2]/(α+β) (the singularity at α+β = 0 is removable).
Let σ = (α²+β²)^{1/2} (only in this proof), Y = −2αβ/σ² ∈ [−1,1], c_p = π(1+0.7/√2). As m_0 is even, symmetric and homogeneous of degree −1, m_0 = c_pσ^{−1}𝐍(Y); with K = 1−Y = (α+β)²/σ², Π = (2−3Y+(5/4)Y²)^{1/2} = R_1R_2/σ²
 𝐍(Y) = (1+0.7/√2)^{−1}Π^{−1}{(2K+1+2Π)^{1/2}−0.3((K+Y²/2−YΠ)/K)^{1/2}} = Σ_{k≥0}n_kY^k, n_0 = 1.
The zeros of Π² are 1.2±0.4i. Since (K+½+Π)(K+½−Π) = ¼(1−Y²) and (K+Y²/2)²−Y²Π² = (1−Y)³(1+Y), the first radicand has no zero in |Y| < 1.264 and the second one only a double zero at Y = 1; so 𝐍 is holomorphic there and the power series converges for |Y| < 1.264.

*The functions P_k.* Put λ_0 = 1, λ_1 = 5, P_0(z) = e^{−z} and for k ≥ 1
 P_k(z) = Σ_{l=0,1}Σ_iv^{(l)}_{k,i}(z^i/i!)e^{−λ_lz}, with P_k(0) = n_k, P_k′(0) = 0. (16.1)
For 1 ≤ k ≤ 20 the numbers v^{(1)}_{k,i} (i ≤ 2k−1) and v^{(0)}_{k,i} (2 ≤ i ≤ min(16,k)) are the rational numbers in the file `n028_B_blind_code/certificate.json` (denominator 10^{12}; v^{(1)}_{k,i} = 0 for k > 14), and v^{(0)}_{k,0}, v^{(0)}_{k,1} are determined by (16.1). For k > 20: v^{(1)} = 0, v^{(0)}_{k,0} = v^{(0)}_{k,1} = n_k, v^{(0)}_{k,2} = 2n_k−n_{k−1}+0.001a_k(0.82)^k, v^{(0)}_{k,i} = V_ia_k(0.87)^k for 3 ≤ i ≤ 16, with a_k = 4^{−k}binom(2k,k) and rational V_i > 0 from the file. Let M(z,Y) = Σ_kP_k(z)Y^k and
 m_t(α,β) = c_pσ^{−1}M(tσ,Y), H(v,w,t) = (2π)^{−2}∬m_te^{i(αv+βw)}dαdβ (t > 0).

*Regularity, (H1) first part, (H2).* The functions A_{l,i}(Y) = Σ_kv^{(l)}_{k,i}Y^k are holomorphic for |Y| < 1/0.87. In polar coordinates (α,β) = ϱ(cos θ,sin θ), S = v cos θ+w sin θ,
 (16.2) H = (c_p/4π²)∫_0^{2π}Σ_{l,i}A_{l,i}(−sin 2θ)t^i(λ_lt−iS)^{−i−1}dθ.
Let (v,w) = R(cos ω,sin ω). By Cauchy's theorem we may integrate over θ = ω+u−(i/5)sin u, 0 ≤ u ≤ 2π; there |Y| ≤ cosh(0.4) < 1.09 and Re(−iS) = R sin u sinh((1/5)sin u) ≥ 0, so |λ_lt−iS| ≥ c(t+R). This gives the asserted analyticity and homogeneity. For t = 0, R > 0, only i = 0 remains, ΣA_{l,0} = 𝐍; so H(·,·,0) is the inverse Fourier transform of m_0 outside 0, and (∂_v+∂_w)H(·,·,0) = k. Moreover ∂_tH(v,w,0) = (c_p/4π²)∫Σ_l(A_{l,1}−λ_lA_{l,0})(−iS)^{−2}dθ, and Σ_l(A_{l,1}−λ_lA_{l,0}) = Σ_kP_k′(0)Y^k = −1; as ∫cos^{−2}(θ−ω)dθ = 0 over this closed contour (primitive tan), ∂_tH(v,w,0) = 0.

*(H3).* The Fourier transform of E is ∂_t²m_t−(α+β)²m_t = c_pσΣ_{k≥1}Y^ke_k(tσ), e_k = P_k″−P_k+P_{k−1} (since (α+β)² = σ²(1−Y)). By (16.1)
 e_k(z) = Σ_{l,i}ε^{(l)}_{k,i}(z^i/i!)e^{−λ_lz}, ε^{(l)}_{k,i} = v^{(l)}_{k,i+2}−2λ_lv^{(l)}_{k,i+1}+(λ_l²−1)v^{(l)}_{k,i}+v^{(l)}_{k−1,i}.
**All ε^{(l)}_{k,i} are ≥ 0, and ε^{(l)}_{k,i} = 0 for i > 2k−1.** (16.3) The second statement holds by the choice of the index sets. The first one is proved by the program `verify_potential.py` (function checkE) in ball arithmetic (library Arb) for k ≤ 340 with rigorous enclosures of n_k. For k ≥ 22, i ≥ 3 it follows from V_{i+2}−2V_{i+1}+V_i/0.87 > 0 (checked) and a_{k−1} ≥ a_k; for k ≥ 22, i = 0 ε = 0.001a_k(0.82)^k exactly. For k > 340, i = 1,2: |n_k| ≤ 7.61·(1.24)^{−k} (Cauchy's estimate on |Y| = 1.24, also in ball arithmetic), a_k ≥ 1/(2√k), and 1.24·0.87 > 1; the program checks that V_3 and V_4−2V_3 dominate the other terms.
Now let f be real, bounded, with bounded support, g(α) = e^{iαx}f̂(α)/(2π). Replacing β by −β,
 ∬E(x−y,x−z,t)f(y)f(z)dydz = c_p∬σΣ_kΣ_{l,i}ε^{(l)}_{k,i}(1/i!)(2αβ/σ²)^k(tσ)^ie^{−λ_ltσ}g(α)\overline{g(β)}dαdβ.
Here σ^{1+i−2k}e^{−λ_ltσ} with 1+i−2k ≤ 0 is a completely monotone function of σ² (a product of the two such functions s^{−(2k−1−i)/2} and e^{−λ_lt√s}, s = σ²), so by Bernstein's theorem it is ∫_0^∞e^{−r(α²+β²)}dμ(r), μ ≥ 0. Hence every term is a nonnegative multiple of ∫|∫α^ke^{−rα²}g(α)dα|²dμ(r) ≥ 0. This is (H3).

*(H1), second part.* P/c_p has the harmonic expansion 2πP(R cos ω,R sin ω,t)/c_p = Σ_{n≥0}C_n(R,t)cos(2n(ω−π/4)) with explicit coefficients (head of `verify_kernel.py`). By symmetry it is enough to consider |ω| ≤ π/4, and by homogeneity one of the numbers R, t equals 1. The program proves in ball arithmetic, with rigorous bounds for the harmonics n > 140, for the interpolation in ω and for the Taylor remainder in t:
 R = 1, 0 ≤ t ≤ 0.02: ∂_t(2πP/c_p) ≥ 0.066 (and P = 0 for t = 0); R = 1, 0.02 ≤ t ≤ 1: 2πP/(c_pt) ≥ 0.003; R = 1, 1 ≤ t ≤ 10: 2πt²P/c_p ≥ 0.008; t = 1, R ≤ 1/10: 2πP/c_p ≥ 0.09.
By homogeneity (degree −2) this is (H1). ∎

*Remarks.* The output of the programs is in `verification_output.txt` (running time about one minute). `check_boundary.py` contains independent floating point checks: (∂_v+∂_w)H(·,·,0) = k and P = −∂_tH hold to 8–15 digits. By homogeneity |∂^aH| ≤ C(|v|+|w|+t)^{−1−|a|}, and |P| ≤ Ct(|v|+|w|+t)^{−3} by the first part of (H1). (16.4)

## 17. Two functions that are proportional on P

**Lemma 18.** Let n = 1, m = 2, b, c, d as in Section 16. There are absolute constants c_0 ∈ (0,1), C_0 ≥ 1 with the following property. Let P be an interval, λ ≥ 1, φ ≥ 0 on P, ∫_Pφ = 1, and let f_c, f_d ≥ 0 be bounded functions with bounded support, f_c = M_cφ, f_d = M_dφ on P (M_c, M_d > 0), ⟨f_c⟩_T⟨f_d⟩_T ≤ λ⟨f_c⟩_P⟨f_d⟩_P for all intervals T ⊃ P. Put Π_P = M_cM_d/|P|². Then there is F ⊂ P with |F| ≥ c_0λ^{−C_0}|P| such that at every x ∈ F
 φ(x) ≥ c_0λ^{−C_0}|P|^{−1} or max_{j=c,d}|T_{bj}(f_c,f_d)(x)| ≥ c_0λ^{−C_0}Π_P.

*Proof.* For b = 0 this is Lemma 16 with m = 2, because R^{(1)}+R^{(2)} = T_{01}+T_{02}. Let b = 1 (b = 2 is the same); c = 0, d = 2. We repeat the proof of Lemma 16 with the potential H = H_1; P = [0,1], M_c = M_d = 1, f_c(T)f_d(T) ≤ λ|T|², both factors ≥ 1 for T ⊃ P. Let
 h(x,t) = ∬H(x−y,x−z,t)f_c(y)f_d(z)dydz, p = −h_t ≥ 0, q = h_x, E = h_xx+h_tt, u = p.v.∬k_1(x−y,x−z)f_c(y)f_d(z)dydz.
So |u| ≤ C max_j|T_{bj}(f_c,f_d)|. Lemma 15(b),(d) hold for Z = p+iq, and also for Z = p+i(q+const), since only p_x = −q_t, p_t = q_x−E and p ≥ 0 were used. As in Lemma 15(c), by (16.4) and because P(v,w,t) is homogeneous of degree −2 and ∂_xH(·,0) = k is odd: for a.e. x p(x,t) → c_p′f_c(x)f_d(x), c_p′ = ∬P(v,w,1)dvdw, and q(x,t) → q(x,0) = p.v.∬k f_cf_d. By (H1) p(x,t) ≥ ct^{−2}∫_{|y−x|<t}f_c∫_{|z−x|<t}f_d.
*The function E.* If dist(x,∂P) ≥ ϱ, then E_−(x,t) ≤ Cλϱ^{−3}, exactly as (15.2): the part with φ1_P in both places is ≥ 0 by (H3), and |E(v,w,t)| ≤ C(|v|+|w|+t)^{−3}.
*The difference u−q(·,0).* Since k is the symmetrization of k_1, the parts of u and q(·,0) from (y,z) ∈ P×P coincide. So Δ := u−q(·,0) = ∬_{(P×P)^c}(k_1−k)f_cf_d, and as in (15.2) |Δ(x)−Δ(x′)| ≤ Cλϱ^{−3}|x−x′| if x, x′ and the interval between them have distance ≥ ϱ from ∂P. (17.1)

**Case A: ∫_{[2ϱ,1−2ϱ]}φ ≥ ϱ.** Let u_0, u_∞ be the near and the far part of u as in Section 15. If |u_∞(½)| ≥ C_2λ, then |u| ≥ 1 on a set of measure ≥ ½. Otherwise |{x ∈ P: |u(x)|+c_p′φ(x)² > s}| ≤ C(λ/s)^{1/2} for s ≥ C_3λ. Let t_1 = c_4λ^{−1}ϱ⁵ and let x_0, I_0, A_0 ≥ ϱ/2, χ be as in Section 15, K = e^{C}/A_0² with a constant C such that ∫χlog|1+KZ(x,t_1)|dx ≥ 10t_1, where now **Z = p+i(q+Δ(x_0))**. As in Section 15 (the term with E_− is ≤ K·4t_1²·Cλϱ^{−3} ≤ t_1) ∫χlog|1+KZ(x,0)|dx ≥ 5t_1. By (17.1) Z(x,0) = c_p′φ(x)²+i(u(x)+η(x)) with |η| ≤ Cλϱ^{−3}t_1 on supp χ, so K|η| ≤ Cλϱ^{−5}t_1 ≤ 1/8 if c_4 is small. The rest of Case A is unchanged: F = {|x−x_0| ≤ 2t_1: K|Z(x,0)| > ½} has measure ≥ cλ^{−C}, and on F c_p′φ²+|u| ≥ 3/(8K) ≥ cϱ².

**Case B: ∫_{[2ϱ,1−2ϱ]}φ < ϱ.** The reflection x → −x changes only the signs of the kernels; so let ∫_{[0,2ϱ)}φ ≥ ⅜. Now let u = T_{10}(f_0,f_2), with the kernel K_{10} = v(v²+(v−w)²)^{−3/2}. Let K_2 = C_5λ^{1/2}, ρ = c_6λ^{−1}, J = (ρ,2ρ), J′ = (K_2ρ,2K_2ρ), 2K_2ρ ≤ ¼, ϱ ≤ ρ/8. With the notation of Section 15, Case B:
(1) The term with ℓ_0, ℓ_2 is L(x) = ∬K_{10}ℓ_0ℓ_2 ≥ 0, since v > 0. For x ∈ J the points y,z ∈ [0,2ϱ) give L(x) ≥ c_7ρ^{−2}. For x ∈ J′ L(x) ≤ ∬v^{−2}ℓ_0ℓ_2 ≤ (K_2ρ/2)^{−2}·9λ ≤ ½c_7ρ^{−2} if C_5 is large.
(2) The terms with some r_i and no μ_i are ≤ Cλ, because D ≥ |w|/√2 and D ≥ |v|.
(3) The terms with some μ_i are ≤ (c_7/32)ρ^{−2} outside a set of measure ≤ Cρ(ϱλ)^{1/2} ≤ ρ/4.
(4) The far part of u varies by ≤ Cλ on P.
As Cλ ≤ (c_7/16)ρ^{−2} for small c_6, u(x)−u(x′) ≥ ¼c_7ρ^{−2} for x ∈ J, x′ ∈ J′ outside the exceptional set, and |u| ≥ c on a set of measure ≥ ρ/2 in J or in J′. ∎

## 18. Proof of Claim 7

**Theorem (Claim 7 with one logarithm).** Let n = 1, m = 2. Then ‖𝒜_{𝒮,2}‖ ≤ C log(e+[w⃗])[w⃗]^{1/(pψ_2)}N_2(w⃗).
The second inequality of Claim 7 follows, since [w⃗]^{1/p} = A ≤ CN_2 (Lemma 11) and N_2 ≥ c: ‖𝒜_{𝒮,2}‖ ≤ CN_2^{1+1/ψ_2}log(e+N_2).

*Parameters.* Fix b, the level a; c, d are the other indices; a_+ = 1+log_2A−a ≥ 1, Lo = 1+log_2A. λ = C_{13}a_+² as in the proof of Claim 1. Let ϑ ∈ (0,¼] be a small number depending only on p_0, p_1, p_2. **Lemma 11 holds with (1−ϑ)^k instead of (3/4)^k and θ = ϑ/128** (in its proof ¼ becomes ϑ; 4²(1−ϑ)² ≥ 9); then the constants depend on ϑ. Lemma 12 holds with these changes: with "spread" defined by σ_i(Z_P) ≥ ε′σ_i(P), ε′ = ½ε_k, ε_k := θ(1−ϑ)^k, one needs ε_k4^{2k}(1−ϑ)^{3k} ≥ c, which is true. If k(P) = k for some P of the level a, then 9^k2^a ≤ A, so k ≤ a_+. We call a number *harmless* if it is ≤ C(λ(1+k))^C(1−ϑ)^{−C_*k}, where C, C_* depend only on the p_i (C may also depend on ϑ, C_* may not). A harmless number is ≤ C2^{a_+/16} if ϑ is small. We take ε = c_8λ^{−C_6}ε_k², η_1 = c_8λ^{−C_6}, s = 2k+8+⌈C_6log_2(2λ)⌉ with C_6 large, then c_8 small; 1/ε, 1/η_1, s are harmless.

*Division.* By Lemma 7 the bad cubes of 𝒫_b contribute ≤ C_7λ^{−1}X. Divide the good cubes of 𝒫_b into a harmless number (for every k) of sets 𝒬 such that on 𝒬: k(P) = k and e(P,b) are fixed; P′ ⊊ P implies ℓ(P′) ≤ 2^{−s}ℓ(P) (residue classes of log_2ℓ(P)); Σ_{P′∈𝒬,P′⊊P}|P′| ≤ η_1|P| (by [LN, Lemma 6.6] a 2-Carleson set is a union of ⌈1/η_1⌉ sets that are (1+η_1)-Carleson). For P ∈ 𝒬 let ch(P) be the set of the maximal P′ ∈ 𝒬, P′ ⊊ P, and
 ρ(P) = (σ_c(P)σ_d(P))^{1/2}. P is *loose* if Σ_{P′∈ch(P)}ρ(P′) ≤ (1−ε)ρ(P), otherwise *tight*.

**Lemma 19 (loose cubes).** Σ_{P∈𝒬 loose}λ_P ≤ H·Lo·N·2^{a/ψ_2} with a harmless H.

*Proof.* Let ℒ be the set of the loose cubes, a forest by inclusion. The children in ℒ of R ∈ ℒ lie in cubes of ch(R), and Σρ(P_j) ≤ ρ(∪P_j) for disjoint P_j by Cauchy–Schwarz. So Σ_{P child of R in ℒ}ρ(P) ≤ (1−ε)ρ(R), and Σ_{P^{[K]}=R}ρ(P) ≤ e^{−εK}ρ(R) for the K-th generation below R. Let K be the smallest integer with e^{−εK} ≤ (C_{16}A^{C_{16}})^{−1}; K ≤ (harmless)·Lo. Let ℒ^{top} be the set of the P ∈ ℒ with less than K strict ancestors in ℒ. If P has at least K, R = P^{[K]}, let P ∈ ℒ^c if σ_c(P)/σ_c(R) ≤ σ_d(P)/σ_d(R), and P ∈ ℒ^d otherwise. Then
 Σ_{P∈ℒ^c,P^{[K]}=R}σ_c(P)/σ_c(R) ≤ Σρ(P)/ρ(R) ≤ e^{−εK}, and similarly for ℒ^d, σ_d.
As in the proof of Lemma 13, ℒ^c is σ_c-Carleson and ℒ^d is σ_d-Carleson with constant B = K+1, and ℒ^{top} is Carleson for σ_c and σ_d with constant K. So each of the three sets, called 𝒬′, is Carleson with constant B for the indices of a set 𝒞 ∋ b with |𝒞| ≥ 2.
If e(P,b) ∈ 𝒞, Lemma 12(b) gives Σ_{𝒬′}λ_P ≤ CB^{1/2}N. Otherwise 𝒞 = {b,i}, e(P,b) = i_0 is the third index. Let Ψ = 2+2s_{i_0} if p_{i_0} ≤ 2, and Ψ = 2+p_{i_0}s_{i_0} = 1+p_{i_0} if p_{i_0} > 2; with F_P = P_*∩E_P and ζ_i as in Section 7 every P satisfies
 (α) ζ_i^{s_i} ≥ c2^{−a/Ψ} for some i ∈ 𝒞, or (β) ζ_{i_0}^{ν} ≥ c2^{−a/Ψ}, ν = ½ if p_{i_0} ≤ 2, ν = 1/p_{i_0} if p_{i_0} > 2,
because Πζ_i^{s_i} ≥ c2^{−a} and 2+s_{i_0}/ν = Ψ. The P with (α) contribute ≤ CBN2^{a/Ψ} as in the proof of Claim 4. The P with (β) form a σ_{i_0}-Carleson set with constant C2^{a/(νΨ)}. If p_{i_0} ≤ 2, Lemma 12(b) gives the bound CN2^{a/Ψ}. If p_{i_0} > 2, Hölder's inequality gives
 Σλ_P = ΣA_PΠ_iη_i(P) ≤ 2^{a+1}Π_i(Ση_i(P)^{p_i})^{1/p_i} ≤ C2^aB·2^{a/Ψ} ≤ CBN2^{a/Ψ}, since 2^a ≤ A_{P^♮} ≤ CN.
**Ψ ≥ ψ_2:** if p_{i_0} ≤ 2, then p_min ≤ 2 and Ψ = 4−2/p_{i_0} ≥ 4−2/p_min = ψ_2. If p_{i_0} > 2 ≥ p_min, then Ψ > 3 ≥ 4−2/p_min = ψ_2. If p_min > 2, then Ψ ≥ 1+p_min ≥ ψ_2. ∎

**Lemma 20 (tight cubes).** Let P ∈ 𝒬 be tight. (a) c and d are both spread in P. (b) There is F_P ⊂ P∖∪_{P′∈ch(P)}P′ with |F_P| ≥ cλ^{−C}|P| such that for large M (Section 6) max_{j=c,d}|T_{bj}(g_c^P1_{U_M},g_d^P1_{U_M})| ≥ cλ^{−C}⟨σ_c⟩_P⟨σ_d⟩_P on F_P.

*Proof.* For P′ ∈ ch(P) let r_i(P′) = σ_i(P′)/σ_i(P), i = c,d. Then Σ(r_cr_d)^{1/2} > 1−ε, Σr_i ≤ 1. So Σr_i ≥ (1−ε)² ≥ 1−2ε, Σ(√r_c−√r_d)² ≤ 2ε, and
 (18.1) Σ_{P′}|r_c−r_d| ≤ (Σ(√r_c−√r_d)²)^{1/2}(Σ(√r_c+√r_d)²)^{1/2} ≤ (8ε)^{1/2}.
(a) Let e = e(P,b), say e = c, σ_c(q_e) ≥ ε_kσ_c(P). The P′ ∈ ch(P) that meet q_e lie in Z_P, since ℓ(P′) ≤ w. For them Σr_c ≥ ε_k−2ε, so Σr_d ≥ ε_k−2ε−(8ε)^{1/2} ≥ ½ε_k, because ε ≤ c_8ε_k². So σ_d(Z_P) ≥ ½ε_kσ_d(P), and σ_c(Z_P) ≥ ε_kσ_c(P).
(b) By scaling let |P| = 1. Let G_i = g_i^P1_{U_M}, κ_i = ∫_PG_i (→ σ_i(P) as M → ∞), φ = (Σr_c)^{−1}Σ_{P′}r_c(P′)|P′|^{−1}1_{P′}, f_i = κ_iφ on P and f_i = G_i outside P. For T ⊃ P ∫_Tf_i = ∫_TG_i ≤ g_i^P(T); as P is good, Π⟨f_i⟩_T ≤ 4λΠ⟨f_i⟩_P for large M. Lemma 18 (with 4λ) gives F ⊂ P. Outside ∪ch(P) φ = 0, so there the second alternative of Lemma 18 holds: max_j|T_{bj}(f_c,f_d)| ≥ s_* := cλ^{−C_0}κ_cκ_d on F∖∪ch(P).
*Comparison.* Let δ_i = G_i−f_i; it lives on P and ∫δ_i = 0. Write δ_i = δ_i′+δ_i″, δ_i′ = Σ_{P′∈ch(P)}(G_i−⟨G_i⟩_{P′})1_{P′}. Then ∫_{P′}δ_i′ = 0, ∫δ_i″ = 0, and by (18.1) ‖δ_i″‖_1 ≤ Cε^{1/2}κ_i for large M. We have T(G_c,G_d)−T(f_c,f_d) = T(δ_c,G_d)+T(f_c,δ_d), T = T_{bj}. Consider the first term (the second one is similar); normalize κ_c = κ_d = 1. As P is good and g_c^P(T) ≥ σ_c(P), ∫_TG_d ≤ Cλ|T|² for T ⊃ P. (18.2) Let G_d = g′+g″, g′ = G_d1_{3P}, x ∈ P.
(i) *g″.* The kernel has derivatives O(D^{−3}). As ∫δ_c″ = 0 and ∫_{P′}δ_c′ = 0, (18.2) gives |T(δ_c,g″)(x)| ≤ CΣ_{r≥0}2^{−3r}(ε^{1/2}+max|P′|)λ2^{2r} ≤ Cλ(ε^{1/2}+2^{−s}).
(ii) *δ_c″, g′.* By the weak type inequality |T(δ_c″,g′)| ≤ s_*/16 outside a set of measure ≤ C(ε^{1/2}λ/s_*)^{1/2}.
(iii) *δ_c′, g′.* Let K_3 ≥ 4, y_{P′} the centre of P′, and x ∉ ∪K_3P′. With κ_{P′} = ∫_{P′}G_c and A = |x−y_{P′}| ≥ K_3|P′|/2 the part of P′ is at most
 C|P′|κ_{P′}∫g′(z)(A+|x−z|)^{−3}dz ≤ C|P′|κ_{P′}A^{−2}Mg′(x) ≤ CK_3^{−1/2}Mg′(x)·κ_{P′}|P′|^{1/2}A^{−3/2}.
The sum W(x) of the last factors over P′ (restricted to A ≥ K_3|P′|/2) satisfies ∫W ≤ CΣκ_{P′} ≤ C, and ‖g′‖_1 ≤ Cλ. So for β ∈ (0,1) |T(δ_c′,g′)| ≤ CK_3^{−1/2}λβ^{−2} outside ∪K_3P′ and a set of measure ≤ Cβ.
Now choose β = c|F|, then K_3 as a power of λ times a constant so that the bound in (iii) is ≤ s_*/16, then C_6 so large and c_8 so small that the bounds in (i) are ≤ s_*/16, the measure in (ii) is ≤ |F|/16 and |∪K_3P′| ≤ K_3η_1 ≤ |F|/8. For the remaining points of F max_j|T_{bj}(G_c,G_d)| ≥ s_*/2. They form F_P. ∎

**Lemma 21.** Σ_{P∈𝒬 tight}λ_P ≤ H N 2^{a/(3+2/p_b)} with a harmless H.

*Proof.* Let 𝒬^t be the set of the tight cubes, F_P as in Lemma 20, ζ_i(P) = σ_i(F_P)/σ_i(P). The sets F_P ⊂ P∖∪{P′ ∈ 𝒬: P′ ⊊ P} are disjoint.
*(T_b).* With the random functions ψ_c, ψ_d of Section 6 and u_j = T_{bj}(ψ_cσ_c,ψ_dσ_d) we have, as in (6.1), E|u_j(x)|^{p_b′} ≥ (h_c(P)h_d(P)|T_{bj}(g_c^P1_{U_M},g_d^P1_{U_M})(x)|)^{p_b′} for P ∈ 𝒬^t. Since X_b(P) = σ_b(F_P)^{1/p_b′}h_c(P)h_d(P)⟨σ_c⟩_P⟨σ_d⟩_P, Lemma 20(b) and E‖u_j‖^{p_b′} ≤ CN^{p_b′} give (Σ_{P∈𝒬^t}X_b(P)^{p_b′})^{1/p_b′} ≤ Cλ^CN. By Hölder's inequality and (3.1) Σ_{P∈𝒬^t}ζ_b^{s_b}λ_P = ΣX_b(P)η_b(P) ≤ Cλ^CN. (18.3)
*Summation.* By Lemma 2(a) Πζ_i^{s_i} ≥ (|F_P|/|P|)²/A_P ≥ cλ^{−C}2^{−a}. Let Ψ = 1+2(s_c+s_d) = 1+2(2−s_b) = 3+2/p_b. So for every P one of the numbers ζ_b^{s_b}, ζ_c^{1/2}, ζ_d^{1/2} is ≥ c(λ^{−C}2^{−a})^{1/Ψ} =: τ_1. For the P with ζ_b^{s_b} ≥ τ_1 use (18.3). The P with ζ_i^{1/2} ≥ τ_1, i = c or d, form a σ_i-Carleson set with constant τ_1^{−2}, because the F_P are disjoint, and i is spread in P by Lemma 20(a); so Lemma 12(a) gives Σλ_P ≤ CNτ_1^{−1}. ∎

**End of the proof.** 3+2/p_b ≥ 3+2/p_max ≥ ψ_2: for p_min > 2 by the definition, for p_min ≤ 2 because ψ_2 = 4−2/p_min ≤ 3. So for every level a and every b, adding over 𝒬 and k ≤ a_+,
 Σ_{P∈𝒫_b}λ_P ≤ C_7λ^{−1}X+C2^{a_+/8}Lo N2^{a/ψ_2}
(the product of the harmless factors, the number of the sets 𝒬 and the sum over k ≤ a_+ is again harmless; ϑ is chosen after C_*). Now λ = λ_a = C_{13}a_+² as in the proof of Claim 1. By (9.2), since ψ_2 ≤ 4 (p_min ≤ 3) and hence ⅛ < 1/ψ_2,
 X ≤ ½X+C Lo NΣ_{0≤a≤log_2A}2^{a_+/8}2^{a/ψ_2} ≤ ½X+C Lo N A^{1/ψ_2},
and X < ∞. As A = [w⃗]^{1/p}, this is the theorem. ∎

**Consequence (c)** (Λ > 1). The upper bound is Claim 7. If p_min ≤ 2, then ψ_2 = 2+2β_min, and Claim 5 with m = 2 gives the lower bound; if p_min > 2, Claim 6 with m = 2 gives it for both numbers 1+p_min and 3+2/p_max. For p ≥ 2 p_min = p′ (Section 13), ψ_2 = 4−2/p′ = 2+2/p, pψ_2 = 2p+2; for p_1 = p_2 = 4, p = 2: 1/6. ✓

## 19. Summary: what differs from the statements, and what was not checked

*Stronger than stated.* Claim 3 holds with log(e+N_1) instead of its square; Claim 4 with log(e+[w⃗]) instead of (log(e+[w⃗]))^m; Claim 7 with log(e+[w⃗]) instead of its square, and the second inequality of Claim 7 with log(e+N_2) instead of its cube; Claim 8 with ∫_Q instead of ∫_ℝ on the right side. Claims 1, 2, 5, 6 are proved as stated. No claim was refuted.
*A condition for the consequences.* (a), (b), (c) hold for Λ > 1. For Λ = 1 the infimum is smaller (remark at the beginning of Section 11).
*Main ideas.* (i) The symmetric form with m+1 weights, Πσ_i^{s_i} = 1; the m+1 dual tests (T_i) and Hölder's inequality (Lemma 5). (ii) The test (T_b) for the index b with the smallest stopping cube: a lower bound for the output function on two sides of the slab that carries all other masses (Lemma 8); if a mass lies outside the slab, either all masses are spread (square function, Lemma 9) or two masses are separated on many scales, which gives a second Carleson index (Lemma 10). (iii) For all components, in every cube a smaller cube with two separated masses and a characteristic that is larger by the factor 3^{km} (Lemma 11). (iv) For n = 1, m = 2: loose cubes give a second Carleson index (Lemma 19), in tight cubes the two masses are almost proportional, and then an identity for the harmonic-type extension Z = p+iq gives the output function (Lemmas 15, 16, 18).
*Computer-assisted part.* Only (16.3) and the lower bound for P in (H1), for b = 1, 2. For b = 0, and so for Claims 1–6 and 8, no computation is used.
*Not checked independently:* the correctness of the ball arithmetic library; the quoted theorems ([GT]: strong and weak type bounds and maximal truncations of multilinear Calderón–Zygmund operators; [LN]: Theorem 3.1, Remark 3.2, Lemma 6.6; Burkholder's, Khintchine's and Bernstein's theorems). The numbers of the statements in [LN] are those of the arXiv version, as used in [EW]. The elementary facts (N1)–(N5) are taken from [EW, Section 8.1]; I went through them again, also for the additional nodes D_{(h)}.
*How it was checked.* All sections were read a second time after they had been written, with the exponents recomputed; the programs were run again from a copy of the code folder with the same result. This second reading was done by the same author; it does not replace an independent referee.

Finished 29 December 2026, 11:06 PM PST.
