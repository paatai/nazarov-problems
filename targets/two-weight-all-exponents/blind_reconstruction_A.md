Curated by Paata Ivanisvili

# Blind reconstruction, statements S1 to S4 (file n017_A_blind_statements.md)

Input md5: d19991f0e201ede87efe97a4190e9f3c. Started 2026-12-30 07:29 PT. Level so far: 1 (no key lemmas received).
Only the statements file and published literature are used.

## Status table (updated as I go)

| Statement | Status | Level |
|---|---|---|
| S4 dyadic model | PROVED (Steps 2, 3) | 1 |
| S3 p = 2 | PROVED (Steps 6 to 9) | 1 |
| S2 general kernel, all p | PROVED (Steps 11, 12) | 1 |
| S1 lower bound on kernel | PROVED (Step 13) | 1 |

## Where the proofs are

- **S4**: Steps 2 and 3. **S3**: Steps 6 (Theorem A), 7 and 8 (Theorem C), 9 (reduction). **S2**: Steps 11 and 12. **S1**: Step 13. Order of the constants, sources, self-check: Step 14.
- Steps 1, 4, 5, 10 are the working log (plans, heuristics). From them only the notation of Step 1 and formula (1.1) are used.
- S4 itself is not used as a black box in S1 to S3: there the coefficients depend on the leaf and on the child, so its proof is repeated in a stronger form (Theorem C).

## Main ideas

1. *S4:* induction on D. For one component the ratio V(P)/σ(P) is compared with a slowly varying maximal function of V⁻(R)/σ(R). Inside a corona the component is bounded alone (level sets are σ-Carleson); the stopping cubes are v-sparse. An operator L = I + small, which subtracts the v^D-average over the parent corona, kills the component between coronas.
2. *S3:* the same with functionals λ_J = ⟨·,h_J⟩ on smooth functions; L kills one monomial after the other. When all polynomials of degree < n+2 are killed, the A₂ ratio ρ_P separates "shallow" and "deep" cubes and two Carleson embeddings finish.
3. *S2:* Maurey factorisation and Rubio de Francia weights turn the quadratic L^p conditions into weighted L² conditions; the L² proof survives.

## Step 1 (2026-12-30 08:43 PT): S4, notation and the exact reduction (PROVED part)

**Notation.** M_Q := Σ_{P⊋Q} μ_P ∈ ℝ^D (so M_{P'} = M_P + μ_P for every child P' of P), h_ℓ := κ_ℓ + M_{Q(ℓ)}·v_ℓ, H = ℓ²(leaves),
Δf_P := f_P − f_{parent of P}, Δf_top := f_top. Then (b) reads Σ_{ℓ⊂S}|h_ℓ − M_S·v_ℓ|² ≤ σ(S), and Abel summation gives

  (1.1)  Tf(ℓ) := κ_ℓ f_{Q(ℓ)} + Σ_{P⊋Q(ℓ)} f_P μ_P·v_ℓ = Σ_{P⊇Q(ℓ)} Δf_P (h_ℓ − M_P·v_ℓ).

**Nested projections.** E_S := {(c·v_ℓ 1_{ℓ⊂S})_ℓ : c ∈ ℝ^D} ⊂ H, Π_S := orthogonal projection of H onto E_S. A vector of E_S restricted to a child S'
is in E_{S'}. So the vectors Δ_P h := (h or Π_{P'}h on the pieces of P) − Π_P h, that is Δ_P h(ℓ) = Π_{P'}h(ℓ) − Π_P h(ℓ) for ℓ ⊂ P' child of P, and
Δ_P h(ℓ) = h_ℓ − Π_P h(ℓ) for leaves at P, are pairwise orthogonal in H (P ∈ 𝒮), and Σ_{P⊂S}‖Δ_P h‖² = ‖1_S h − Π_S h‖² ≤ σ(S) by (b).
Put u_P := 1_P (M_P·v) − Π_P h ∈ E_P. By (b) and Pythagoras ‖u_P‖² ≤ σ(P). From (1.1)

  (1.2)  Tf = Σ_P f_P Δ_P h − Σ_P Δf_P u_P.

The first sum has norm² Σ_P |f_P|²‖Δ_P h‖² ≤ 4‖f‖² (Carleson embedding): **this is why f_P instead of f_{Q(ℓ)} costs nothing.**
So S4 is equivalent to the bound of the error term  ‖Σ_P Δf_P u_P‖ ≤ C‖f‖_{L²(σ)}.   (E)

**Packing lemma (key, uses the factor 2^d).** Let V^i(P) := Σ_{ℓ⊂P}2^{d(ℓ,P)}|v_ℓ^i|² and 𝒫_r^i := {P : 2^r ≤ V^i(P)/σ(P) < 2^{r+1}}. For P_0 ∈ 𝒫_r^i and g ≥ 1:
Σ{σ(P): P ∈ 𝒫_r^i, P ⊂ P_0, d(P,P_0)=g} ≤ 2^{−r}ΣV^i(P) ≤ 2^{−r}2^{−g}V^i(P_0) ≤ 2^{1−g}σ(P_0). So every 𝒫_r^i is a σ-Carleson family, constant 3.
Hence for each fixed r the part P ∈ 𝒫_r^i of the operator is bounded; the open point is the sum over r.

**Point that was open at this time (solved in Steps 2 and 3):** (E) for m ≠ 0 and D ≥ 2. For D = 1, h = 0 I have a stopping time argument (to be written next).

## Step 2 (2026-12-30 08:59 PT): S4 PROVED (level 1), by induction over D. Part 1 of the proof: set-up and stopping lemma

(The exploratory remarks of Step 1 are not needed below, except the notation M_P, h, Δf_P and formula (1.1).)

**Claim S4(D).** There is C(D) such that (a), (b) imply Σ_ℓ|Tf(ℓ)|² ≤ C(D)‖f‖²_{L²(σ)}. We induct on D, start D = 0: then (b) says
Σ_{ℓ⊂S}|κ_ℓ|² ≤ σ(S), and Σ|κ_ℓ|²|f_{Q(ℓ)}|² ≤ 4‖f‖² is the dyadic Carleson embedding theorem. So C(0) = 4. Homogeneity: if (a), (b) hold with
Aσ instead of σ on the right side, divide κ, μ by √A; the conclusion holds with A·C(D).

**Null cubes.** We may assume σ(P) > 0 for all P ∈ 𝒮 (put f_P = 0 if σ(P) = 0). Indeed let P_0 be the largest cube with σ(P_0) = 0 that contains Q(ℓ).
If P_0 is the top, all sides are 0. Otherwise (b) for S = P_0 gives κ_ℓ + Σ_{P_0⊇P⊋Q(ℓ)} μ_P·v_ℓ = 0, so in (b) for S ⊋ P_0 and in Tf(ℓ) the leaf ℓ acts as a leaf at the parent R of P_0
with κ'_ℓ = μ_R·v_ℓ. This re-placement decreases d(ℓ,P), so (a) stays true. Now delete all null cubes.

**Lemma 1 (stopping family for one component).** Let v_ℓ, μ_P be the numbers v_ℓ^D, μ_P^D; v(P) = Σ_{ℓ⊂P}|v_ℓ|², V(P) = Σ_{ℓ⊂P}2^{d(ℓ,P)}|v_ℓ|²,
V⁻(P) = Σ_{ℓ⊂P}2^{−d(ℓ,P)}|v_ℓ|², μ_P²V(P) ≤ σ(P). Let ε = 1/40. There is a family 𝒞 ⊂ 𝒮 containing the top cube such that, with ch(S) the maximal
elements of 𝒞 strictly inside S and C(S) = {P ⊂ S : P not contained in any S' ∈ ch(S)}, for all S ∈ 𝒞:
 (P1) Σ_{S'∈ch(S)} v(S') ≤ 5ε v(S);
 (P2) for every subfamily 𝒬 ⊂ C(S), every φ ∈ L²(σ) and all sets of leaves Z_P ⊂ {ℓ ⊂ P : d(ℓ,P) ≥ 1}:  Σ_ℓ |Σ_{P∈𝒬} φ_P μ_P v_ℓ 1_{ℓ∈Z_P}|² ≤ C_1‖φ‖²_{L²(σ)}, C_1 absolute.

*Proof.* ω_P := V(P)/σ(P). For S ∈ 𝒞 and P ⊂ S put Λ_P := max_{P⊂R⊂S} 2^{−d(P,R)/2}V⁻(R)/σ(R). ch(S) := maximal P ⊊ S with ω_P < εΛ_P. Iterate from the top.

(P1): let S' ∈ ch(S). As V⁻(S') ≤ V(S'), the maximum in Λ_{S'} is attained at some R ⊋ S', and v(S') ≤ V(S') ≤ ε2^{−d(S',R)/2}(σ(S')/σ(R))V⁻(R).
Sum over S' with the same R and the same d = d(S',R) (disjoint cubes in R): ≤ ε2^{−d/2}V⁻(R). Sum over d ≥ 1: ≤ 2.5 εV⁻(R). Finally Σ_{R⊂S}V⁻(R) = Σ_{ℓ⊂S}|v_ℓ|²Σ_{Q(ℓ)⊂R⊂S}2^{−d(ℓ,R)} ≤ 2v(S).

(P2): if v(S) = 0 there is nothing to prove; otherwise Λ_P > 0 on C(S) and s_P := ω_P/Λ_P ≥ ε for P ∈ C(S). For integers s with 2^{s+1} > ε let 𝒬_s = {P ∈ 𝒬 : 2^s ≤ s_P < 2^{s+1}}.
*𝒬_s is σ-Carleson:* let P_0 ∈ 𝒬_s. For P ∈ 𝒬_s, P ⊂ P_0, d(P,P_0) = g we have Λ_P ≥ 2^{−g/2}Λ_{P_0}, so σ(P) = V(P)/ω_P ≤ 2^{g/2}V(P)/(2^sΛ_{P_0}); as ΣV(P) ≤ 2^{−g}V(P_0) over these P,
Σσ(P) ≤ 2^{−g/2}V(P_0)/(2^sΛ_{P_0}) ≤ 2·2^{−g/2}σ(P_0). Sum over g ≥ 0: ≤ 7σ(P_0). Hence Σ_{P∈𝒬_s}|φ_P|²σ(P) ≤ 28‖φ‖².
*Two bounds:* V_d(P) := Σ_{d(ℓ,P)=d}|v_ℓ|² satisfies μ_P²V_d(P) ≤ 2^{−d}σ(P). By Cauchy–Schwarz v(P)² ≤ V(P)V⁻(P) ≤ V(P)·σ(P)Λ_P, so v(P)/V(P) ≤ (Λ_P/ω_P)^{1/2} = s_P^{−1/2} and μ_P²V_d(P) ≤ μ_P²v(P) ≤ 2^{−s/2}σ(P) on 𝒬_s.
For fixed d and ℓ there is only one P with d(ℓ,P) = d. So the part (s,d) of the sum has norm² ≤ Σ_{P∈𝒬_s}|φ_P|²μ_P²V_d(P) ≤ 28 min(2^{−d},2^{−s/2})‖φ‖². The square roots are summable over d ≥ 1 and 2^{s+1} > ε. ∎

## Step 3 (2026-12-30 08:59 PT): S4 PROVED, part 2: corona operators and end of the induction

Let D ≥ 1, S4(D−1) known. Use Lemma 1 for the component i = D. For S ∈ 𝒞 let π(S) be its 𝒞-parent, S^1 its dyadic parent, S^♯ = leaves ℓ ⊂ S that lie in no S' ∈ ch(S); for a leaf let π(ℓ) be the S ∈ 𝒞 with ℓ ∈ S^♯.
By (P1) v^D(S^♯) ≥ ½v^D(S). By (1.1), Tf = Σ_{S∈𝒞}T_Sf with T_Sf := Σ_{P∈C(S)}Δf_P(h − M_P·v)1_P.

**Lemma 2.** ‖T_Sf‖² ≤ C_2‖f̃^S‖²_{L²(σ)}, where f̃^S := f − f_{S^1} on S∖∪ch(S), f̃^S := f_{S'} − f_{S^1} on S' ∈ ch(S) (f_{top^1} := 0), f̃^S := 0 off S. Moreover Σ_{S∈𝒞}‖f̃^S‖² ≤ 2‖f‖².
*Proof.* f̃^S = Δf_S1_S + D_Sf with D_Sf = E(f | 𝓕_S) − f_S on S (𝓕_S: S' ∈ ch(S) are atoms, all measurable subsets of S∖∪ch(S)). The D_Sf are pairwise orthogonal, and Σ_S|Δf_S|²σ(S) ≤ ‖f‖² (sum over all cubes of 𝒮). This gives the last claim.
The average of f̃^S over P ∈ C(S) is f̃_P = f_P − f_{S^1}. For ℓ ⊂ S let P_ℓ be the smallest cube of C(S) that contains ℓ. Abel summation:
T_Sf(ℓ) = f̃_{P_ℓ}(h_ℓ − M_{P_ℓ}·v_ℓ) + Σ_{P_ℓ⊊P⊂S} f̃_P μ_P·v_ℓ.
So T_S is an operator of the type of S4 on the tree C(S), applied to f̃^S, with leaves ℓ placed at P_ℓ and κ^S_ℓ = h_ℓ − M_{P_ℓ}·v_ℓ: (a) holds since d(P_ℓ,P) ≤ d(ℓ,P); (b) holds since κ^S_ℓ + Σ_{S_1⊇P⊋P_ℓ}μ_P·v_ℓ = h_ℓ − M_{S_1}·v_ℓ for S_1 ∈ C(S).
Remove the D-th component: G'φ(ℓ) := Σ_{P∈C(S),P⊋P_ℓ}φ_Pμ_P^Dv_ℓ^D is bounded by (P2) with Z_P = {ℓ : P_ℓ ⊊ P}. The remaining operator T_S − G' has D−1 components, the same κ^S, and satisfies (a); it satisfies (b) with (2+2C_1)σ(S_1),
because Σ_{ℓ⊂S_1}|Σ_{S_1⊇P⊋P_ℓ}μ_P^Dv_ℓ^D|² ≤ C_1σ(S_1) by (P2) with 𝒬 = {P ∈ C(S): P ⊂ S_1}, φ = 1_{S_1}. By S4(D−1), ‖T_S − G'‖² ≤ (2+2C_1)C(D−1). ∎

**Lemma 3.** For F ∈ ℓ²(leaves) put c_S(F) := v^D(S^♯)^{−1}Σ_{ℓ∈S^♯}v_ℓ^DF_ℓ (:= 0 if v^D(S) = 0) and LF(ℓ) := F_ℓ − v_ℓ^D c_{π(π(ℓ))}(F) if π(ℓ) ≠ top, LF(ℓ) := F_ℓ if π(ℓ) = top. Then ‖L − I‖ ≤ ½, so ‖F‖ ≤ 2‖LF‖.
*Proof.* ‖(L−I)F‖² ≤ Σ_S|c_S(F)|²Σ_{S'∈ch(S)}v^D(S') ≤ 5εΣ_S|c_S(F)|²v^D(S) ≤ 10εΣ_S|c_S(F)|²v^D(S^♯) ≤ 10ε‖F‖² = ¼‖F‖². ∎

**End of the proof.** Let ℓ ∈ S'^♯, S' ≠ top, S = π(S'). Put T°_Sf := T_Sf − Δf_S(h − M_S·v)1_S; by (b) and Lemma 2 ‖T°_Sf‖² ≤ (2C_2+2)‖f̃^S‖². On S'^♯: Tf = T_{S'}f + T°_Sf + Σ_{P⊇S}Δf_P(h − M_P·v), and on S^♯: Tf = T°_Sf + Σ_{P⊇S}Δf_P(h − M_P·v). Hence
LTf(ℓ) = T_{S'}f(ℓ) + T°_Sf(ℓ) − v_ℓ^Dc_S(T°_Sf) + T^♭f(ℓ),  T^♭f(ℓ) := Σ_{P⊇S}Δf_P(h^♭_ℓ − M_P·v^♭_ℓ),  h^♭ = Lh, v^{♭,i} = Lv^i.
On top^♯: LTf = T_{top}f. The first three terms have square sums ≤ CΣ_S‖f̃^S‖² ≤ 2C‖f‖² (third: as in Lemma 3). **Since c_S(v^D) = 1, v^{♭,D}_ℓ = 0:** T^♭ has only D−1 components. It is of the type of S4 on 𝒮 with ℓ placed at Q^♭(ℓ) := S = π(π(ℓ)), κ^♭_ℓ = h^♭_ℓ − M_S·v^♭_ℓ.
(a): Σ_{Q^♭(ℓ)⊂P}2^{d(Q^♭(ℓ),P)}|v^{♭,i}_ℓ|² ≤ 2V^i(P) + 2Σ_{S∈𝒞,S⊂P}2^{d(S,P)}|c_S(v^i)|²v^D(∪ch(S)) ≤ 2V^i(P) + 20εΣ_{S⊂P}2^{d(S,P)}Σ_{ℓ∈S^♯}|v_ℓ^i|² ≤ 3V^i(P).
(b): for S_1 ∈ 𝒮 and Q^♭(ℓ) ⊂ S_1: κ^♭_ℓ + Σ_{S_1⊇P⊋Q^♭(ℓ)}μ_P·v^♭_ℓ = h^♭_ℓ − M_{S_1}·v^♭_ℓ = L[(h − M_{S_1}·v)1_{S_1}](ℓ), so the square sum is ≤ ‖L‖²σ(S_1) ≤ (9/4)σ(S_1).
By S4(D−1), ‖T^♭f‖² ≤ 3C(D−1)‖f‖². So ‖Tf‖ ≤ 2‖LTf‖ ≤ C(D)^{1/2}‖f‖. **∎ S4 is PROVED**, with C(D) ≤ A·C(D−1), A absolute.

## Step 4 (2026-12-30 09:43 PT): S3, plan (heuristic, NOT a proof yet)

Expand f in σ-Haar and g in w-Haar functions h_J. Far, neighbour and diagonal terms are standard (A₂ with holes; to be written). The core is
Σ_J|Σ_{P⊋J}Δf_P a_J(P)|² with a_J(P) = ⟨T(1_P),h_J⟩_w. Tests give (b): Σ_{J⊂P}|a_J(P)|² ≤ 𝒯²σ(P). For J ⊂ P' ⊂ P (P' child of P)
a_J(P) − a_J(P') = ⟨T1_{P∖P'},h_J⟩ = ∇(T1_{P∖P'})(c_J)·⟨x,h_J⟩ + second order terms: D = n components, v_J = ⟨x,h_J⟩_w, |v_J| ≤ Cℓ(J)w(J)^{1/2}, and (a) follows from A₂.
**Open point:** the gradient depends on c_J, not only on P. The J-dependent part of the gradient of T1_{P^c} on P has size (ℓ(J)/ℓ(P))·tail(P), tail(P) = Σ_{R⊋P}2^{−d(P,R)}σ(R)ℓ(R)^{−n−1}.
It is harmless when σ(P) dominates the tail; the cubes P with too small σ(P) ("bad" cubes) need an extra argument.

## Step 5 (2026-12-30 10:17 PT): S3 core, outline of a proof found now (details to be written in the next steps)

Leaves = good Haar cubes J of w; λ_J(s) = ⟨s,h_J⟩_w is a functional that kills constants; a_J(P) − a_J(P') = λ_J(s_P), s_P = T1_{P∖P'}, smooth on P' away from the boundary.
1. **Kill monomials one after the other** (order by degree, up to degree m−1, m > 2n+1). The proof of S4 works with J-dependent coefficients: (P2) never uses that μ_P is independent of ℓ. The operator L of Lemma 3 is replaced by
 LF(ℓ) = F_ℓ − v_ℓ c_R(F), c_R(F) = V⁻(R)^{−1}Σ_{ℓ'⊂R}2^{−θd(ℓ',R)}v_{ℓ'}F_{ℓ'}, R = the maximizing cube of the stopping rule. It acts on the functionals: λ^♭_ℓ = λ_ℓ − v_ℓc_R(λ) kills one more monomial and lives on R.
 The weights 2^{±θd} absorb the losses 2^{γd} of the good-cube condition.
2. **Last stage: all polynomials of degree < m are killed**; then |λ_ℓ(s_P)| has decay 2^{−md(ℓ,P)}. With ρ_P = σ(P)w(P)/ℓ(P)^{2n} call P *deep* for ℓ if 2^{−d(ℓ,P)} ≤ ρ_P^{1/(4n)}, *shallow* otherwise. Because ρ_{P'} ≤ 2^{2n}ρ_P:
 for shallow P all a_ℓ(R), R ⊂ P, are equal up to a summable error; for deep P all a_ℓ(R), R ⊃ P, are equal up to a summable error. Two Carleson embeddings then finish.
Remark (sketch only, not used anywhere): if μ_P in S4 may depend on the child P' of P, S4 seems to be false (chains G_j ⊃ R_1 ⊃ R_2 ⊃ …, where each R_i has one very light child G_{j+1} that alone gets μ = 2^{−j/2}; the lengths must grow like a tower; loss √k after k levels). So in S3 the child dependence of the gradient has to be paid by the A₂ ratio, see 2.

## Step 6 (2026-12-30 10:19 PT): Theorem A (last stage: strong decay) — PROVED

Setting. 𝒟 dyadic cubes in a top cube Q_0 down to a finite generation, gen(Q_0) = 0, d(S,P) = gen(S) − gen(P) for S ⊂ P. σ, w measures, ρ_P := σ(P)w(P)/ℓ(P)^{2n} (common atoms allowed, ρ_P may be large).
Leaves ℓ (finitely many) with locations Q(ℓ) ∈ 𝒟, numbers a_ℓ(P) for P ⊇ Q(ℓ). For Q(ℓ) ⊊ P let P' be the child of P with Q(ℓ) ⊂ P' and δ_ℓ^P := a_ℓ(P) − a_ℓ(P'). Assume
 (b) Σ_{Q(ℓ)⊂P}|a_ℓ(P)|² ≤ σ(P) for all P;
 (A2') σ(P∖P')w(P') ≤ ℓ(P)^{2n} for every P and every child P' of P;
 (c) for S ⊊ P, S ⊂ P' (child of P), e ≥ 0: Σ{|δ_ℓ^P|² : Q(ℓ) ⊂ S, d(Q(ℓ),S) = e} ≤ 2^{−(2n+2)(e+d(S,P))}(σ(P∖P')/ℓ(P)^n)²w(S).
**Theorem A.** Σ_ℓ|Σ_{P⊇Q(ℓ)}Δf_P a_ℓ(P)|² ≤ C(n)‖f‖²_{L²(σ)}.
(If some of these hold with another constant C_0, the result holds with C(n,C_0): rescale a_ℓ and w.)

*Proof.* Let K = 2n+1. Call S ⊇ Q(ℓ) *shallow for ℓ* if ρ_S < 2^{−Ke}, e = d(Q(ℓ),S), else *deep*. For P ⊂ S we have ρ_P ≤ 2^{2nd(P,S)}ρ_S; hence if S is shallow for ℓ, so are all P with Q(ℓ) ⊂ P ⊂ S. Let R_ℓ be the smallest deep cube (if there is none put f_{R_ℓ} := 0). X_ℓ := a_ℓ(Q(ℓ)), Y_ℓ := a_ℓ(Q_0).

*Claim 1 (deep).* Σ{|Y_ℓ − a_ℓ(S)|² : d(Q(ℓ),S) = e, S deep for ℓ} ≤ C2^{−e}σ(S). For P ⊋ S, S ⊂ P', by (c), (A2') and w(S) ≤ w(P'):
Σ|δ_ℓ^P|² ≤ 2^{−(2n+2)(e+d)}(σ(P∖P')w(P')/ℓ(P)^{2n})²ℓ(P)^{2n}w(S)/w(P')² ≤ 2^{−(2n+2)(e+d)}ℓ(P)^{2n}/w(S) = 2^{−(2n+2)(e+d)+2nd}σ(S)/ρ_S, d = d(S,P), and 1/ρ_S ≤ 2^{Ke}. So it is ≤ 2^{−e−2d}σ(S); sum the norms over d ≥ 1.

*Claim 2 (shallow).* Σ{|a_ℓ(S) − X_ℓ|² : d(Q(ℓ),S) = e, S shallow for ℓ} ≤ C2^{−e}σ(S). a_ℓ(S) − X_ℓ = Σ_{Q(ℓ)⊊P⊂S}δ_ℓ^P. For P ⊂ S with d(P,S) = i < e, (c) with P' in the role of S gives Σ_{Q(ℓ)⊂P}|δ_ℓ^P|² ≤ 2^{−(2n+2)(e−i)}(σ(P)/ℓ(P)^n)²w(P) = 2^{−(2n+2)(e−i)}ρ_Pσ(P), ρ_P ≤ 2^{2ni−Ke} ≤ 2^{−e}. Sum over the P with d(P,S) = i, then the norms over i.

*Decomposition.* On shallow cubes write a_ℓ(P) = X_ℓ + η_ℓ(P), on deep ones a_ℓ(P) = Y_ℓ − ζ_ℓ(P). Then Σ_PΔf_Pa_ℓ(P) = (f_{Q(ℓ)} − f_{R_ℓ})X_ℓ + f_{R_ℓ}Y_ℓ + E_ℓ, |E_ℓ|² ≤ CΣ_P2^{d(Q(ℓ),P)/2}|Δf_P|²(|η_ℓ(P)|²+|ζ_ℓ(P)|²), and the claims give Σ|E_ℓ|² ≤ CΣ_P|Δf_P|²σ(P) ≤ C‖f‖².

*Y-term.* If R_ℓ ⊂ S then S is deep for ℓ, so Σ_{R_ℓ⊂S}|Y_ℓ|² ≤ 2Σ|a_ℓ(S)|²+2Σ|Y_ℓ−a_ℓ(S)|² ≤ Cσ(S) by (b), Claim 1. Carleson embedding: Σ|f_{R_ℓ}|²|Y_ℓ|² ≤ C‖f‖².

*X-term.* In the same way by (b) and Claim 2: (6.1) Σ{|X_ℓ|² : Q(ℓ) ⊂ S ⊊ R_ℓ} ≤ Cσ(S) for all S ("S ⊊ R_ℓ" is always true if there is no deep cube). (6.1) alone is not enough; use the special form of R_ℓ. Put τ(S) := gen(S) + K^{−1}log₂(1/ρ_S) ∈ (−∞,∞]. S is shallow for ℓ iff gen Q(ℓ) < τ(S), and τ increases when S decreases. Family 𝒢: Q_0 ∈ 𝒢; for G ∈ 𝒢 with gen(G) = t let ch(G) be all subcubes of G of generation max(t+1,⌈τ(G)⌉).
Let Q(ℓ) lie in the corona of G ∈ 𝒢 (the smallest 𝒢-cube containing Q(ℓ)) and R_ℓ ≠ Q(ℓ). (i) R_ℓ ⊋ G: if Q(ℓ) ≠ G then gen(G) < gen Q(ℓ) < ⌈τ(G)⌉, so G is shallow; if Q(ℓ) = G, clear. (ii) If G has 𝒢-parent G⁻, then τ(G⁻) ≤ gen(G) ≤ gen Q(ℓ), so G⁻ is deep and R_ℓ ⊂ G⁻.
Let D_G f := sum of the σ-martingale differences Δ^σ_Sf over S in the corona of G; they are orthogonal, Σ‖D_Gf‖² ≤ ‖f‖². Use |f_{Q(ℓ)} − f_{R_ℓ}|² ≤ 2|f_{Q(ℓ)} − f_G|² + 2|f_G − f_{R_ℓ}|². By (6.1) (S ⊂ G ⊊ R_ℓ) and Carleson embedding inside G, the first part sums over the corona of G to ≤ C‖D_Gf‖².
For the second: f_{R_ℓ}, f_G are averages of f_{G⁻} + D_{G⁻}f over cubes between G and G⁻, so |f_G − f_{R_ℓ}| ≤ 2 inf_G M^{dy}_σ(D_{G⁻}f), and Σ|X_ℓ|² ≤ Cσ(G) over the ℓ in the corona of G. Sum: ≤ CΣ_{G⁻}∫(M^{dy}_σD_{G⁻}f)²dσ ≤ C‖f‖². For G = Q_0 the second part is |f_{Q_0}|²Cσ(Q_0). ∎

## Step 7 (2026-12-30 10:21 PT): Theorem C (core of S3), part 1: set-up

One dyadic grid 𝒟, top cube Q_0, σ, w restricted to Q_0, finite depth. m := n+2. J ∈ 𝒟 is *good* if dist(J,P^c) ≥ 2^{−γd(J,P)}ℓ(P) for all P ∈ 𝒟, P ⊃ J, d(J,P) ≥ r. s_P^{P'} := T^σ1_{P∖P'}, a smooth function on int P', P' child of P. Assume (A2') of Step 6 up to a constant.

**Norm.** For R ∈ 𝒟, e_0 ≥ 0, s ∈ C^m(int R) let N_R(s;e_0) be the least A such that for some concave D: int R → (0,1] with D ≥ 2^{−γ(e_0+d(J,R))} on J for all good J with J^{(r)} ⊂ R: |∇^i s| ≤ A D^{−(n+m)}ℓ(R)^{−i}, 0 ≤ i ≤ m.
(F1) N_{P'}(s_P^{P'};0) ≤ Cσ(P∖P')/ℓ(P)^n: take D = dist(·,P'^c)/ℓ(P') and |∇^i_xk(x,y)| ≤ C|x−y|^{−n−i}.
(F2) If R_1 ⊂ R, d(R_1,R) = e, 0 ≤ k ≤ m, there is a polynomial p, deg p < k, with N_{R_1}(s−p;e_0+e) ≤ C2^{−ke}N_R(s;e_0). *Proof.* Take D|_{R_1}, x_1 ∈ int R_1 with D(x_1) ≥ ½sup_{R_1}D, p = Taylor polynomial of s at x_1. By concavity D ≥ ½D(y) on the segment [x_1,y], so |∇^i(s−p)(y)| ≤ Cℓ(R_1)^{k−i}ℓ(R)^{−k}A D(y)^{−(n+m)} for i ≤ k, and for i > k use |∇^is| directly. ∎
(F3) s = ((x−c_R)/ℓ(R))^α has N_R(s;0) ≤ C (D ≡ 1).

**Leaves.** α_0 = 0, α_1,…,α_M: all multi-indices of degree < m, ordered with nondecreasing degree. *Data of class j* (parameters 0 < 4κ ≤ θ ≤ 1, constant C_0): finitely many leaves ℓ, each with a good cube J_ℓ, a location Q(ℓ) ∈ 𝒟, Q(ℓ) ⊃ J_ℓ^{(r)}, a linear functional λ_ℓ (a finite sum of functionals s ↦ ∫_J s h dw and point derivatives of order < m at centres c_J, J good, J^{(r)} ⊂ Q(ℓ)), numbers a_ℓ(P), P ⊇ Q(ℓ), with
 (X1) λ_ℓ(x^{α_i}) = 0 for i = 0,…,j;
 (X2) Σ_{Q(ℓ)=R}2^{θd(J_ℓ,R)}|λ_ℓ(s)|² ≤ C_02^{κe_0}w(R)N_R(s;e_0)² for all R, e_0, s;
 (X3) a_ℓ(P) − a_ℓ(P') = λ_ℓ(s_P^{P'}) if Q(ℓ) ⊂ P'; (b) Σ_{Q(ℓ)⊂P}|a_ℓ(P)|² ≤ C_0σ(P).
**Theorem C.** For every class j ≥ 0 (κ small enough in terms of θ, n): Σ_ℓ|Tf(ℓ)|² ≤ C‖f‖²_{L²(σ)}, Tf(ℓ) := Σ_{P⊇Q(ℓ)}Δf_Pa_ℓ(P).

**Consequences of (X1), (X2).** Let k = |α_{j+1}| (k = m if j = M), so all polynomials of degree < k are killed. (F2) gives, for all R, e:
 (7.1) Σ{2^{θd(J_ℓ,Q(ℓ))}|λ_ℓ(s)|² : Q(ℓ) ⊂ R, d(Q(ℓ),R) = e} ≤ C2^{−2ke+κ(e+e_0)}w(R)N_R(s;e_0)².
(7.2) *Re-placement:* if the leaves are moved to larger cubes Q̃(ℓ) ⊃ Q(ℓ), (X1)–(X3) stay true with the same θ, κ, new C_0 (sum (7.1) times 2^{θe} over e; θ+κ < 2k).

**Case j = M** (all polynomials of degree < m killed): Theorem A applies. (b), (A2') are assumed; (c): for S ⊂ P' ⊂ P, e_1 = d(S,P'), (F1), (F2) with k = m give s̃ = s_P^{P'} − p with N_S(s̃;e_1) ≤ C2^{−me_1}σ(P∖P')/ℓ(P)^n, and (7.1) on S gives Σ|λ_ℓ(s̃)|² ≤ C2^{−(2m−κ)(e+e_1)}(σ(P∖P')/ℓ(P)^n)²w(S), 2m−κ ≥ 2n+3.

**The data we need (class 0).** For good J with J^{(r)} ⊂ Q_0 and the w-Haar functions h_J: λ_J(s) = ∫s h_J dw, Q(J) = J^{(r)}, a_J(P) = ⟨T^σ1_P,h_J⟩_w. (X1): ∫h_J dw = 0. (X2): |λ_J(s)| ≤ w(J)^{1/2}sup_J|s−s(c_J)| ≤ Cw(J)^{1/2}2^{−r}2^{γ(n+m)(e_0+r)}N_R(s;e_0), so κ = 2γ(n+m), any θ ≤ 1. (b): the test ‖T^σ1_P‖²_{L²(w)} ≤ 𝒯²σ(P).

## Step 8 (2026-12-30 10:22 PT): Theorem C, part 2: from class j+1 to class j — PROVED

Let the theorem be known for class j+1 with parameters θ' = θ/4, κ' = 2κ. Put α = α_{j+1}, k = |α| ≥ 1, v_ℓ := λ_ℓ(x^α) = λ_ℓ((x−c)^α) for every c (lower monomials are killed). d_ℓ(P) := d(J_ℓ,P). For P ∈ 𝒟 (sums over Q(ℓ) ⊂ P):
V(P) = Σ2^{θd_ℓ(P)}|v_ℓ|², v(P) = Σ|v_ℓ|², V⁻(P) = Σ2^{−θd_ℓ(P)}|v_ℓ|², σ̂(P') := σ(P) if P is the parent of P'.
μ_P(ℓ) := ∂^αs_P^{P'}(c_{J_ℓ})/α! for Q(ℓ) ⊂ P'; by (F1) |μ_P(ℓ)| ≤ C2^{κd_ℓ(P')/2}μ*_{P'}, μ*_{P'} := σ(P∖P')ℓ(P)^{−n−k}. By (7.1), (F3): V(P') ≤ Cℓ(P')^{2k}w(P'); with (A2'): (8.1) (μ*_{P'})²V(P') ≤ Cσ(P).

**Lemma 1'.** For ε ∈ (0,1] there is 𝒞 ∋ Q_0 (notation ch(S), C(S) as in Step 2) with: (P1') each S' ∈ ch(S) has a cube R(S'), S' ⊊ R(S') ⊂ S, with V(S') ≤ ε2^{−θd(S'^1,R)/2}(σ̂(S')/σ(R))V⁻(R), R = R(S'), S'^1 = parent of S';
(P2') for S ∈ 𝒞, φ ∈ L²(σ) and any sets E_P (P ∈ C(S)) of leaves ℓ with Q(ℓ) ⊂ P' ∈ C(S), P' child of P: Σ_ℓ|Σ_{P∈C(S)}φ_Pμ_P(ℓ)v_ℓ1_{E_P}(ℓ)|² ≤ C(ε,θ,n)‖φ‖²_{L²(σ)}.
*Proof.* (Null cubes: if σ(P) = 0 then a_ℓ(P) = 0 for Q(ℓ) ⊂ P by (b); re-place ℓ at the smallest ancestor of positive measure, Tf(ℓ) does not change, see (7.2). So σ > 0 on all cubes that contain a location; other cubes are ignored.)
For P ⊂ S: Λ_P := max_{P⊂R⊂S}2^{−θd(P,R)/2}V⁻(R)/σ(R). For an edge (P,P') (P' child of P): s_{P'} := V(P')/(σ(P)Λ_P). ch(S) := maximal S' ⊊ S with s_{S'} < ε. (P1') is this definition with R ⊃ S'^1 a maximizing cube.
(P2'): only edges with P, P' ∈ C(S) occur, so s_{P'} ≥ ε. Fix a class 2^s ≤ s_{P'} < 2^{s+1}, 2^{s+1} > ε. *Gain:* V⁻(P') ≤ 2^θV⁻(P) ≤ 2^θσ(P)Λ_P, so v(P')² ≤ V(P')V⁻(P') ≤ 2^θV(P')²/s_{P'}. Put β_{P'} := (μ*_{P'})²V(P')/σ(P) ≤ C (8.1). Then for V_d(P') = Σ{|v_ℓ|² : Q(ℓ) ⊂ P', d_ℓ(P') = d}:
(8.1a) (μ*_{P'})²V_d(P') ≤ C min(2^{−θd},2^{−s/2})β_{P'}σ(P).
*Type II edges, σ(P') > ½σ(P)* (at most one per P). If (P_0,P_0'), (P,P') are two of them in the class s and P ⊂ P_0', g = d(P,P_0): σ(P) ≤ V(P')2^{−s}/Λ_P ≤ 2^{θg/2}2^{−s}V(P')/Λ_{P_0}, and ΣV(P') ≤ 2^{−θg}V(P_0') ≤ 2^{−θg}2^{s+1}σ(P_0)Λ_{P_0}; so Σσ(P) ≤ 2·2^{−θg/2}σ(P_0). Let K be the best σ-Carleson constant of the family of these P. Splitting P ⊂ P_0 into P_0, P ⊂ P_0' and P ⊂ P_0∖P_0' gives K ≤ 1 + C_θ + K/2. So K ≤ C_θ.
*Type I edges, σ(P∖P') ≥ ½σ(P).* Split further by 2^{−q} ≤ β_{P'} < 2^{−q+1}, q ≥ −C. Now μ*_{P'} is comparable (factor 2) to σ(P)ℓ(P)^{−n−k}, so β_{P'} is comparable (factor 8) to (σ(P)ℓ(P)^{−n−k})²2^sΛ_P. If (P_0,P_0'), (P,P') belong to the same (s,q) and P ⊂ P_0, g = d(P,P_0), then Λ_P ≥ 2^{−θg/2}Λ_{P_0} gives
σ(P)ℓ(P)^{−n−k} ≤ C2^{θg/4}σ(P_0)ℓ(P_0)^{−n−k}, i.e. σ(P) ≤ C2^{−(n+k−θ/4)g}σ(P_0); there are 2^{ng} cubes P, so Σσ(P) ≤ C2^{−(k−θ/4)g}σ(P_0), k ≥ 1. So these P are a σ-Carleson family with a constant C(n) (each P at most 2^n times).
*Sum.* For fixed d and ℓ only one edge has d_ℓ(P') = d. By (8.1a), |μ_P(ℓ)|² ≤ C2^{κd}(μ*_{P'})² and Carleson embedding, the part (s,q,d) has norm² ≤ C2^{κd}min(2^{−θd},2^{−s/2})2^{−q}‖φ‖² (type II: without q). The square roots are summable since κ ≤ θ/4. ∎

**Lemma 2'.** Let S ∈ 𝒞 and let leaves ℓ, Q(ℓ) ⊂ S, be re-placed at Q̃(ℓ) ∈ C(S), Q̃(ℓ) ⊃ Q(ℓ). Then Σ_ℓ|Σ_{Q̃(ℓ)⊂P⊂S}Δf_Pa_ℓ(P)|² ≤ C‖f̃^S‖², f̃^S as in Lemma 2.
*Proof.* As in Lemma 2 the inner sum is f̃_{Q̃(ℓ)}a_ℓ(Q̃(ℓ)) + Σ_{Q̃(ℓ)⊊P⊂S}f̃_Pλ_ℓ(s_P^{P'}), f̃_P the averages of f̃^S. Put λ°_ℓ(s) := λ_ℓ(s) − v_ℓ∂^αs(c_{J_ℓ})/α!. The part with μ_P(ℓ)v_ℓ is bounded by (P2'). The rest is the operator of the data λ°_ℓ, Q̃(ℓ), a°_ℓ(Q̃(ℓ)) = a_ℓ(Q̃(ℓ)), increments λ°_ℓ(s_P^{P'}), in the top cube S. They are of class j+1:
(X1): λ°_ℓ(x^{α_i}) = 0 for i ≤ j (∂^αx^{α_i} = 0) and for α. (X2) with θ', κ': by (7.2) for λ_ℓ, and |∂^αs(c_{J_ℓ})| ≤ A ℓ(R)^{−k}2^{κ(e_0+d_ℓ(R))/2} with Σ_{Q̃(ℓ)=R}2^{(θ'+κ)d_ℓ(R)}|v_ℓ|² ≤ Cℓ(R)^{2k}w(R) (θ'+κ ≤ θ, (7.2), (F3)).
(b): for P ∈ C(S) by (b) for a_ℓ and (P2') with φ = 1_P and the edges inside P; for P ∉ C(S) no Q̃(ℓ) is in P. Apply class j+1 to f̃^S. ∎

**The operator L.** For ℓ in the corona of S' ∈ 𝒞, S' ≠ Q_0 (i.e. Q(ℓ) ∈ C(S')), R = R(S'): LF(ℓ) := F_ℓ − v_ℓc_R(F), c_R(F) := V⁻(R)^{−1}Σ_{Q(ℓ')⊂R}2^{−θd_{ℓ'}(R)}v_{ℓ'}F_{ℓ'} (0 if V⁻(R) = 0). For ℓ in the corona of Q_0: LF(ℓ) := F_ℓ.
By (P1') and Σσ̂(S') ≤ 2^nσ(R) over the S' ⊂ R of one generation, (8.2) Σ_{R(S')=R}2^{θd(S',R)/4}V(S') ≤ CεV⁻(R). By Cauchy–Schwarz V⁻(R)|c_R(F)|² ≤ Σ_{Q(ℓ')⊂R}2^{−θd_{ℓ'}(R)}|F_{ℓ'}|². Hence ‖(L−I)F‖² ≤ CεΣ_RV⁻(R)|c_R(F)|² ≤ C_θε‖F‖². Fix ε with ‖L−I‖ ≤ ½.

**End.** Let ℓ be in the corona of S' ≠ Q_0, S = π(S'), R = R(S'). Then
LTf(ℓ) = T_{S'}f(ℓ) + Σ_{S'⊊P⊊R}Δf_Pa_ℓ(P) − v_ℓc_R(loc_R) + T^♭f(ℓ), T_{S'}f(ℓ) = Σ_{Q(ℓ)⊂P⊂S'}Δf_Pa_ℓ(P), loc_R(ℓ') = Σ_{Q(ℓ')⊂P⊊R}Δf_Pa_{ℓ'}(P), T^♭f(ℓ) = Σ_{P⊇R}Δf_Pa^♭_ℓ(P), a^♭_ℓ(P) = a_ℓ(P) − v_ℓc_R(a_·(P)).
Terms 1, 2: Lemma 2' (term 2 is the difference of the sums S' ⊊ P ⊂ S and R ⊂ P ⊂ S, i.e. of two re-placements in C(S)), and Σ‖f̃^S‖² ≤ 2‖f‖².
Term 3: ≤ CεΣ_RΣ_{ℓ'}2^{−θd_{ℓ'}(R)}|loc_R(ℓ')|² ≤ CΣ_RΣ_{P⊊R}2^{−θd(P,R)/2}|Δf_P|²Σ_{Q(ℓ')⊂P}|a_{ℓ'}(P)|² ≤ CΣ_P|Δf_P|²σ(P).
Term 4: data λ^♭_ℓ = λ_ℓ − v_ℓc_R(λ_·), Q^♭(ℓ) = R(S'), of class j+1: (X1) since c_R(v) = 1; (X2) with θ' = θ/4 by (7.2), (8.2) and V⁻(R)|c_R(λ_·(s))|² ≤ C2^{κe_0}w(R)N_R(s;e_0)² ((7.1) summed over e); (X3) by linearity; (b): Σ_{Q^♭(ℓ)⊂P}|a^♭_ℓ(P)|² ≤ ‖L(a_·(P)1_{Q(·)⊂P})‖² ≤ Cσ(P).
For ℓ in the corona of Q_0, LTf(ℓ) = T_{Q_0}f(ℓ). So ‖Tf‖ ≤ 2‖LTf‖ ≤ C‖f‖. After M+1 steps κ has grown by at most 2^{M+1}, θ decreased to 4^{−M−1}; γ is chosen at the start so small that 4κ ≤ θ at every step. **∎ Theorem C.**

## Step 9 (2026-12-30 10:26 PT): S3 PROVED (level 1): reduction to Theorem C

**Hypotheses used.** T has a bounded kernel with bounded range, |∇^i_xk|, |∇^i_yk| ≤ C_i|x−y|^{−n−i} for i ≤ m = n+2, k(x,x) = 0. For all cubes R: ‖T1_R‖²_{L²(w)} ≤ 𝒯²σ(R), ‖T*1_R‖²_{L²(σ)} ≤ 𝒯²w(R), and
(A2'') σ(R_1)w(R_2) ≤ A₂ℓ^{2n} for any two disjoint cubes R_1, R_2 of side ℓ contained in a cube of side 2ℓ. This follows from each one-tailed condition with hole: σ(R_1)∫_{R_1^c}(ℓ+|x−c_{R_1}|)^{−2n}dw ≤ A₂ (x ∈ R_2 has |x−c_{R_1}| ≤ C_nℓ), also from the 𝒜-condition of S2 for p = 2. (So tails are not needed for S3.)
Replacing w by tw multiplies ‖T‖², A₂, 𝒯² by t; so assume A₂ + 𝒯² = 1 and prove ‖T‖ ≤ C.

**Random grids.** 𝒟_β = {I + Σ_{2^{−j}<ℓ(I)}2^{−j}β_j : I standard dyadic}, β_j ∈ {0,1}^n independent, uniform. Almost surely any two cubes have a common ancestor. The position of I+β depends on β_j with 2^{−j} < ℓ(I), its goodness (Step 7) on the other β_j; P(good) =: π does not depend on I, and π ≥ 1 − Σ_{d≥r}C2^{−γd} ≥ ½ for r = r(γ,n).
Let f, g be bounded with compact support; E_k = averages (for σ or w) over the cubes of 𝒟_β of side 2^{−k}, Δ_k = E_{k+1} − E_k = Σ_{ℓ(J)=2^{−k}}Δ_J. For −L ≤ N telescoping gives
⟨TE_Nf,E_Ng⟩ − ⟨TE_{−L}f,E_{−L}g⟩ = Σ_{k=−L}^{N−1}(⟨TE_{k+1}f,Δ_kg⟩ + ⟨TΔ_kf,E_kg⟩).
The functions E_{k+1}f, E_kg, Δ_{J+β}g, Δ_{I+β}f (sides 2^{−k}) depend only on β_j with 2^{−j} < 2^{−k}, so they are independent of the goodness of J+β, I+β. All terms are bounded (bounded kernel, L¹ norms), the sums are finite. Hence (Hytönen's trick)
π𝔼(⟨TE_Nf,E_Ng⟩ − ⟨TE_{−L}f,E_{−L}g⟩) = 𝔼(U_β + V_β), U_β = Σ_{J good}⟨TE_{ℓ(J)/2}f,Δ_Jg⟩, V_β = Σ_{I good}⟨TΔ_If,E_{ℓ(I)}g⟩ (index = side length).
For N → ∞, ⟨TE_Nf,E_Ng⟩ → ⟨Tf,g⟩. If L is large at most 2^n cubes Q of side 2^L meet the supports, so by the tests |⟨TE_{−L}f,g_1⟩| ≤ Σ_Q|f_Q|𝒯σ(Q)^{1/2}‖g_1‖ ≤ 2^n‖f‖‖g_1‖. So it suffices to bound, for a fixed grid,
B_1 := Σ_{J good}Σ_{I: ℓ(J)≤ℓ(I)≤2^L}⟨TΔ_If,Δ_Jg⟩ by C‖f‖‖g‖; V_β is the same for T* (then I is the smaller, good cube).

**(i) Comparable cubes.** If J ⊂ I, d(J,I) ≤ r, or J ∩ I = ∅ and the smallest common ancestor P* has d(J,P*) ≤ r: each I has at most C_r such J and conversely. Δ_If = Σc_{I'}1_{I'}, Δ_Jg = Σd_{J'}1_{J'} (children), and |⟨T1_{I'},1_{J'}⟩| ≤ 𝒯σ(I')^{1/2}w(J')^{1/2} by the (global) test. So |⟨TΔ_If,Δ_Jg⟩| ≤ C‖Δ_If‖‖Δ_Jg‖; sum by Cauchy–Schwarz.
**(ii) Disjoint cubes**, d(J,P*) > r. Let J ⊂ P_1, I ⊂ P_2, P_1 ≠ P_2 children of P*, a = d(J,P_1) ≥ r, b = d(I,P_2) ≤ a. For y ∈ I, x ∈ J: |x−y| ≥ dist(J,P_1^c) ≥ 2^{−γa}ℓ(P_1) ≥ ℓ(J). As ∫Δ_Jg dw = 0,
|⟨TΔ_If,Δ_Jg⟩| ≤ Cℓ(J)(2^{−γa}ℓ(P_1))^{−n−1}‖Δ_If‖_{L¹(σ)}‖Δ_Jg‖_{L¹(w)} ≤ C2^{−a/2}ℓ(P*)^{−n}σ(I)^{1/2}‖Δ_If‖w(J)^{1/2}‖Δ_Jg‖ (γ(n+1) ≤ ½).
For fixed P*, a, b sum over I, J: Cauchy–Schwarz and σ(P_2)w(P_1) ≤ ℓ(P_1)^{2n} give ≤ C2^{−a/2}(Σ_{I⊂P*,d(I,P*)=b+1}‖Δ_If‖²)^{1/2}(Σ_{J⊂P*,d(J,P*)=a+1}‖Δ_Jg‖²)^{1/2}. Sum over P* (Cauchy–Schwarz), then over b ≤ a: ≤ C‖f‖‖g‖.
**(iii) J ⊂ I, d(J,I) > r.** I_J = child of I containing J. On the other children I' the terms (Δ_If)|_{I'}⟨T1_{I'},Δ_Jg⟩ are estimated as in (ii) (P* = I). The remaining terms are Σ_{J good}Σ_{J^{(r)}⊂P⊊Q}Δf_P⟨T1_P,Δ_Jg⟩, P = I_J, Q = the top cube of side 2^L. Add P = Q (Δf_Q := f_Q; cost |f_Q|‖T1_Q‖‖g‖ ≤ ‖f‖‖g‖).
In w-Haar coefficients of g this is Σ_{J,h_J}\overline{⟨g,h_J⟩}·Tf(J,h_J) with the operator and data of Step 7. Its hypotheses: (A2') is (A2'') for siblings (P∖P' = 2^n−1 cubes); (b) is the test. Theorem C gives ≤ C‖f1_Q‖‖g1_Q‖. ∎

**S3 is PROVED**, with a kernel smoothness m = n+2 only and with (A2'') instead of the one-tailed conditions.

## Step 10 (2026-12-30 10:32 PT): S2 and S1, outline (details in the next steps)

1. By duality p > 2. Fix the grid and g. The quadratic conditions are equivalent (Maurey, minimax) to weighted L² conditions: for each u ∈ L^q(w), q = (p/2)', there is U ∈ L^q(σ) with ∫|T1_R|²u dw ≤ C𝒯_p²∫_R U dσ and ∫|T*1_R|²U^{−1}dσ ≤ C𝒯*²_{p'}∫_R u^{−1}dw for all cubes R of the grid; same for 𝒜.
2. Rubio de Francia's algorithm (for the dyadic maximal functions of w and of σ, applied to powers u^{1+η}, U^{1+η}) makes u, U dyadic A_1 weights with a reverse Hölder inequality and keeps these conditions, since both improve when U grows.
3. Then S2 is the weighted L² bound L²(Uσ) → L²(uw), and Steps 6 to 9 go through with f_P still σ-averages, σ(P) in (b) replaced by ∫_P U dσ, w by uw, and with martingale transforms in L²(Uσ) (Thiele–Treil–Volberg, Adv. Math. 285 (2015): A_2 with respect to an arbitrary reference measure suffices).
4. S1: "≳" is the Marcinkiewicz–Zygmund ℓ²-extension. "≲": the lower bound of k gives the A-condition for disjoint neighbours from the tests (Whitney pairs), and then S2.

## Step 11 (2026-12-30 10:33 PT): Weights (for p > 2) — PROVED

Fix a grid 𝒟, finitely many top cubes and a finest generation; all measures live on the top cubes. q := (p/2)' = p/(p−2).
For a measure μ let 𝒲(μ) = 𝒲(μ;K,η) be the set of weights W > 0 with, for all P ∈ 𝒟 and E ⊂ P (⟨·⟩_P = μ-average):
 (W1) ⟨W⟩_P⟨W^{−1}⟩_P ≤ K; (W2) ∫_E W^{±1}dμ ≤ K(μ(E)/μ(P))^η ∫_P W^{±1}dμ (both signs). Clearly W ∈ 𝒲 iff W^{−1} ∈ 𝒲.

**Lemma 11.1.** For q > 1 there are K, η, C (depending on q only) such that each 0 ≤ U_0 ∈ L^q(μ), not 0 on the top cubes, has a majorant U ≥ U_0, U ∈ 𝒲(μ;K,η), ‖U‖_q ≤ C‖U_0‖_q.
*Proof (Rubio de Francia).* Let 1+η_0 < q, s = q/(1+η_0), M the dyadic maximal function of μ, ‖M‖_{L^s} ≤ s'. W := Σ_{k≥0}(2s')^{−k}M^k(U_0^{1+η_0}), U := W^{1/(1+η_0)}. Then MW ≤ 2s'W, i.e. ⟨U^{1+η_0}⟩_P ≤ 2s'·inf_P U^{1+η_0}. So ⟨U⟩_P ≤ 2s' inf_P U: (W1). Hölder: ∫_E U ≤ (∫_P U^{1+η_0})^{1/(1+η_0)}μ(E)^{η_0/(1+η_0)} ≤ 2s'(μ(E)/μ(P))^{η_0/(1+η_0)}∫_P U; and ∫_E U^{−1} ≤ μ(E)/inf_P U ≤ 2s'μ(E)/⟨U⟩_P ≤ 2s'(μ(E)/μ(P))∫_P U^{−1}. ∎

**Lemma 11.2 (Maurey).** Let i run through a finite set, Ψ_i, Φ_i, Ψ*_i, Φ*_i ≥ 0.
(1) If ‖Σa_iΨ_i‖_{L^{p/2}(w)} ≤ A‖Σa_iΦ_i‖_{L^{p/2}(σ)} for all a_i ≥ 0, then for each 0 ≤ u, ‖u‖_{L^q(w)} ≤ 1 there is 0 ≤ U, ‖U‖_{L^q(σ)} ≤ 1 with ∫Ψ_i u dw ≤ A∫Φ_i U dσ for all i.
(2) If ‖Σa_iΨ*_i‖_{L^{p'/2}(σ)} ≤ A‖Σa_iΦ*_i‖_{L^{p'/2}(w)} for all a_i ≥ 0, then for each u > 0, ‖u‖_{L^q(w)} ≤ 1 there is U > 0, ‖U‖_{L^q(σ)} ≤ 1 with ∫Ψ*_i U^{−1}dσ ≤ A∫Φ*_i u^{−1}dw for all i.
*Proof.* a ranges over the simplex, U over B = {U ≥ 0, ‖U‖_q ≤ 1}, convex and weakly compact. (1) G(a,U) = Σa_i(∫Ψ_iu dw − A∫Φ_iU dσ) is affine and continuous in each variable; min_U G = ∫Σa_iΨ_iu dw − A‖Σa_iΦ_i‖_{p/2} ≤ 0. By the minimax theorem min_U max_a G ≤ 0.
(2) Let ϱ = p'/2 < 1; q = ϱ/(1−ϱ). For h ≥ 0, ‖h‖_{L^ϱ} = min_{U∈B}∫hU^{−1} (Hölder). G*(a,U) = Σa_i(∫Ψ*_iU^{−1}dσ − A∫Φ*_iu^{−1}dw) is affine in a, convex and weakly lower semicontinuous in U, and min_U G* = ‖Σa_iΨ*_i‖_ϱ − A∫Σa_iΦ*_iu^{−1}dw ≤ 0. Sion's minimax theorem. ∎

**𝒜_0:** least constant with ‖(Σ|a_i|²(σ(P''_i)ℓ_i^{−n})²1_{P'_i})^{1/2}‖_{L^p(w)} ≤ 𝒜_0‖(Σ|a_i|²1_{P''_i})^{1/2}‖_{L^p(σ)} for finite families of pairs of disjoint cubes P'_i, P''_i of side ℓ_i inside a cube of side 2ℓ_i. Clearly 𝒜_0 ≤ C_n𝒜 (x ∈ P'_i is not in P''_i, |x − c_{P''_i}| ≤ C_nℓ_i).

**Corollary 11.3.** Let p > 2, 𝒜_0 + 𝒯_p(T) + 𝒯*_{p'}(T) ≤ 1, 0 ≠ g bounded on the top cubes. There are u ∈ 𝒲(w;K,η), U ∈ 𝒲(σ;K,η), K, η, C depending on p, n only, with
 (a) ∫|g|²u^{−1}dw ≤ 2‖g‖²_{L^{p'}(w)}, ∫|f|²U dσ ≤ C‖f‖²_{L^p(σ)} for all f;
 (b) ∫|T1_P|²u dw ≤ C∫_P U dσ, ∫|T*1_P|²U^{−1}dσ ≤ C∫_P u^{−1}dw for all P of the finite tree;
 (c) (σ(P'')ℓ(P)^{−n})²∫_{P'}u dw ≤ C∫_{P''}U dσ for children P' ≠ P'' of P. By (W1), (c) is equivalent (constants) to ∫_{P''}U^{−1}dσ·∫_{P'}u dw ≤ Cℓ(P)^{2n}.
*Proof.* u_0 := (|g|/‖g‖_{p'})^{2−p'} + (small constant): ‖u_0‖_q ≤ 2, ∫|g|²u_0^{−1}dw ≤ ‖g‖²_{p'}. u := majorant of u_0 (Lemma 11.1), so (a) for g. Apply Lemma 11.2 to u/‖u‖_q: (1) to the squares in 𝒯_p and in 𝒜_0 (one family), (2) to those in 𝒯*_{p'}. This gives U_1, U_2. U := majorant of U_1 + U_2 + small constant. The inequalities stay true since the right sides of (1) grow and the left sides of (2) decrease. (a) for f is Hölder's inequality. ∎

**Weighted facts,** W ∈ 𝒲(μ), norms in L²(Wμ), martingale differences and averages with respect to μ, constants C(K):
 (Fa) ‖Σ_Sε_SΔ_Sf‖ ≤ C‖f‖ for |ε_S| ≤ 1 (Thiele, Treil, Volberg, Weighted martingale multipliers in the non-homogeneous setting and outer measure spaces, Adv. Math. 285 (2015), 1155–1188, Theorem 3.1: for an arbitrary reference measure μ, ‖T_ε‖_{L²(Wμ)} ≤ C sup_P⟨W⟩_P⟨W^{−1}⟩_P for all martingale *multipliers* T_ε = Σε_SΔ_S, |ε_S| ≤ 1, one scalar per cube; only such multipliers are used here). So Σ_S‖Δ_Sf‖² ≤ C‖f‖² (random signs), and by duality (W^{−1}) ‖Σ_SΔ_Sf‖² ≤ CΣ_S‖Δ_Sf‖².
 (Fb) M^𝒟_μ is bounded: M f ≤ K M_{Wμ}(W^{−1}M_{W^{−1}μ}(fW)) (Lerner's argument, any measure). So Σc_P|f_P|² ≤ CA‖f‖² if Σ_{P⊂S}c_P ≤ A∫_S W dμ for all S.
 (Fc) *Adapted Haar functions.* Let J_1,…,J_s be the children of J with w(J_i) > 0, w(J_1) ≤ … ≤ w(J_s), E_i = J_{i+1}∪…∪J_s, h_i = (w(J_i)w(E_i)/w(J_i∪E_i))^{1/2}(1_{J_i}/w(J_i) − 1_{E_i}/w(E_i)), i < s: an orthonormal basis of the Haar space of J. For ℓ = (J,i) let K_ℓ = J_i, u_ℓ = ⟨u⟩_{K_ℓ}. Then ∫|h_ℓ|dw ≤ 2w(K_ℓ)^{1/2} and
 Σ_ℓu_ℓ|⟨φ,h_ℓ⟩_w|² ≤ C∫|φ|²u dw, Σ_ℓu_ℓ^{−1}|⟨g,h_ℓ⟩_w|² ≤ C∫|g|²u^{−1}dw.
 *Proof.* w(E_i) ≥ 2^{−n}w(J), so |⟨φ,h_ℓ⟩| ≤ C w(K_ℓ)^{1/2}(⟨|Δ_Jφ|⟩_{K_ℓ} + ⟨|Δ_Jφ|⟩_J). For Q = K_ℓ, J: ⟨|Δ_Jφ|⟩_Q² ≤ ⟨|Δ_Jφ|²u⟩_Q⟨u^{−1}⟩_Q and u_ℓw(K_ℓ) = ∫_{K_ℓ}u dw ≤ w(Q)⟨u⟩_Q; so by (W1) each term is ≤ C∫_J|Δ_Jφ|²u dw; sum by (Fa). The second inequality is the first one for u^{−1}, as u_ℓ^{−1} ≤ ⟨u^{−1}⟩_{K_ℓ}. ∎

## Step 12 (2026-12-30 10:34 PT): S2 PROVED (level 1)

**Reduction.** The hypotheses and the claim for (T,σ,w,p) and (T*,w,σ,p') are the same, p = 2 is S3 (quadratic conditions with p = 2 are the single-cube conditions). So let p > 2, normalise 𝒜_0+𝒯_p+𝒯*_{p'} ≤ 1 (replace w by tw; then ‖T‖, 𝒜_0, 𝒯_p, 𝒯*_{p'} are multiplied by t^{1/p}). f, g bounded with compact support. The random grid identity of Step 9 holds verbatim. So for a fixed grid and L, N we must show |U_β| + |V_β| ≤ C‖f‖_{L^p(σ)}‖g‖_{L^{p'}(w)}. Take u, U from Corollary 11.3. It suffices to prove
 (12.1) |U_β| + |V_β| ≤ C‖f‖_{L²(Uσ)}‖g‖_{L²(u^{−1}w)}.
The assumptions (b), (c) of 11.3 and (12.1) are symmetric under (T,σ,U,w,u) → (T*,w,u^{−1},σ,U^{−1}). So only U_β is treated. Write
σ_U = Uσ, σ^♮ = U^{−1}σ, w_u = uw; by (W1) (12.2) σ(P)² ≤ σ_U(P)σ^♮(P) ≤ Kσ(P)²; by 11.3(c) (12.3) σ^♮(P'')w_u(P') ≤ Cℓ(P)^{2n}, (σ(P∖P')ℓ(P)^{−n})²w_u(P') ≤ Cσ_U(P).
f_P, Δ_If are formed with σ, Δ_Jg with w. Norms: f in L²(σ_U), g in L²(u^{−1}w).

**Steps (i)–(iii) of Step 9.** (E_{−L}-terms) |f_Q|·‖T1_Q‖_{L²(w_u)}‖Σ_{J good}Δ_Jg‖ ≤ C|f_Q|σ_U(Q)^{1/2}‖g‖ ≤ C‖f‖‖g‖ by (b), (Fa), (Fb); the same for f_QT1_Q against E_{−L}g. (i) |⟨T1_{I'},1_{J'}⟩| ≤ ‖T1_{I'}‖_{L²(w_u)}(u^{−1}w)(J')^{1/2} ≤ Cσ_U(I')^{1/2}(u^{−1}w)(J')^{1/2}, then (Fa). (ii) as before with ‖Δ_If‖_{L¹(σ)} ≤ σ^♮(I)^{1/2}‖Δ_If‖, ‖Δ_Jg‖_{L¹(w)} ≤ w_u(J)^{1/2}‖Δ_Jg‖, and (12.3) for σ^♮(P_2)w_u(P_1). (iii) leads to the core Σ_ℓ Tf(ℓ)G_ℓ with
λ_ℓ(s) = u_ℓ^{1/2}∫s h_ℓ dw, a_ℓ(P) = u_ℓ^{1/2}⟨T1_P,h_ℓ⟩_w, G_ℓ = u_ℓ^{−1/2}\overline{⟨g,h_ℓ⟩}, ℓ = (J,i), h_ℓ as in (Fc). By (Fc), Σ|G_ℓ|² ≤ C‖g‖², (b_U): Σ_{Q(ℓ)⊂P}|a_ℓ(P)|² ≤ C∫|T1_P|²u dw ≤ Cσ_U(P), and (X2) holds with w_u in place of w: |λ_ℓ(s)| ≤ u_ℓ^{1/2}2w(K_ℓ)^{1/2}sup_J|s−s(c_J)|, u_ℓw(K_ℓ) = w_u(K_ℓ).

**Core.** Steps 7, 8 are used with w → w_u, with (b) and (P2'), f̃^S, Carleson conditions in terms of σ_U, and (A2') → (12.3). The kernel integrals (F1) and μ*_{P'} = σ(P∖P')ℓ(P)^{−n−k} keep σ. We list every place where something changes.
1. (Fa), (Fb) replace: Σ|Δf_P|²σ(P) ≤ ‖f‖² (now Σ|Δf_P|²σ_U(P) = Σ_S‖Δ_Sf‖² ≤ C‖f‖²), the Carleson embedding, and Σ_S‖f̃^S‖² ≤ C‖f‖² (f̃^S = Δf_S1_S + sum of Δ_Pf, P ∈ C(S)).
2. (8.1): (μ*_{P'})²V(P') ≤ C(σ(P∖P')ℓ(P)^{−n})²w_u(P') ≤ Cσ_U(P).
3. Lemma 1': Λ_P, s_{P'}, β_{P'}, types I, II are defined with σ_U. (P1'), the gain and type II are unchanged. *Type I*, σ_U(P∖P') ≥ ½σ_U(P): in a class (s,q) the number (μ*_{P'})²Λ_P is constant up to a factor 4 (β_{P'} = (μ*_{P'})²V(P')/σ_U(P), V(P') ~ 2^sσ_U(P)Λ_P). So for P ⊂ P_0 in the class, g = d(P,P_0): μ*_{P'} ≤ C2^{θg/4}μ*_{P_0'}, i.e. σ(P∖P') ≤ C2^{−(n+k−θ/4)g}σ(P_0).
 Let E be the union of these P∖P' (g fixed): σ(E) ≤ C2^{−(k−θ/4)g}σ(P_0), and by (W2) Σσ_U(P) ≤ 2^{n+1}σ_U(E) ≤ C2^{−η(k−θ/4)g}σ_U(P_0). So the P's form a σ_U-Carleson family.
4. Lemma 2', the operator L, the terms 1–4 of "End": unchanged with σ_U ((8.2): Σσ_U(S'^1) ≤ 2^nσ_U(R)).
5. *Theorem A.* Take ρ_P := σ^♮(P)w_u(P)ℓ(P)^{−2n}; still ρ_P ≤ 2^{2nd(P,S)}ρ_S for P ⊂ S. In (c) assume the decay 2^{−2m_0(e+d(S,P))} with 2m_0 ≥ max(2n+2, K_1+1), K_1 := (4n+2)/η; this holds if all monomials of degree < m, 2m−1 ≥ 2m_0, are killed (m depends on n, p; all C_j are available).
 Claim 2: (σ(P)ℓ(P)^{−n})²w_u(P) ≤ ρ_Pσ_U(P) by (12.2); rest unchanged.
 (In Step 6 the exponent K = 2n+1 defines "deep"; below K is the constant of 𝒲 and the exponent is written out.)
 Claim 1: let S be deep for ℓ, ρ_S ≥ 2^{−(2n+1)e}, S = S_0 ⊂ S_1 ⊂ … ⊂ S_d = P the chain of ancestors. By (12.3), σ^♮(S_{i+1}∖S_i) ≤ Cℓ(S_{i+1})^{2n}/w_u(S) = C2^{2n(i+1)}σ^♮(S)/ρ_S, so σ^♮(P) ≤ C2^{2nd+(2n+1)e}σ^♮(S). By (W2) for U^{−1}: σ(S)/σ(P) ≥ c2^{−(2n+1)(d+e)/η}; by (12.2) (σ(S)/σ(P))² ≤ Kσ_U(S)/σ_U(P). So σ_U(P) ≤ C2^{K_1(d+e)}σ_U(S), and by (c), (12.3)
 Σ|δ_ℓ^P|² ≤ C2^{−2m_0(e+d)}σ_U(P) ≤ C2^{−(e+d)}σ_U(S).
 Decomposition, Y-term, X-term: unchanged with σ_U, using (Fa), (Fb) (‖M^𝒟_σD_Gf‖ ≤ C‖D_Gf‖).
So Σ_ℓ|Tf(ℓ)|² ≤ C‖f‖²_{L²(σ_U)}, which gives (12.1). By 11.3(a), |U_β|+|V_β| ≤ C‖f‖_{L^p(σ)}‖g‖_{L^{p'}(w)}. ∎

**S2 is PROVED**, even with the smaller constant 𝒜_0 in place of 𝒜 (for p > 2; for p < 2 the dual 𝒜_0; for p = 2 (A2'')).

## Step 13 (2026-12-30 10:35 PT): S1 PROVED (level 1)

Let 𝒯 := sup_{a,b}(𝒯_p(T_{a,b}) + 𝒯*_{p'}(T_{a,b})). The kernels k_{a,b} are bounded, have bounded range and satisfy |D^j_xk_{a,b}|+|D^j_yk_{a,b}| ≤ C'_j|x−y|^{−n−j} with C'_j depending on n, C_0,…,C_j (and χ) only: derivatives of χ(|x−y|/a) live on a ≤ |x−y| ≤ 2a and are O(a^{−i}); the same for χ(b/|x−y|).

**"≳".** For a bounded linear T: L^p(σ) → L^p(w): ‖(Σ|Tf_i|²)^{1/2}‖_p ≤ ‖T‖‖(Σ|f_i|²)^{1/2}‖_p (Marcinkiewicz–Zygmund: integrate |T(Σγ_if_i)|^p over independent complex Gaussians γ_i). With f_i = a_i1_{R_i}: 𝒯_p(T_{a,b}) ≤ ‖T_{a,b}‖; the same for the adjoint.

**"≲".** By S2 in the form of Step 12 it suffices to show 𝒜_0 ≤ C𝒯 for the exponent p (T) and the dual statement (same proof for T*); for p = 2 a single pair in 𝒜_0 gives σ(P'')w(P') ≤ 𝒜_0²ℓ^{2n}, i.e. (A2'').
*Choice of A.* If R, R' are cubes of side ϱ with dist(R,R') ≥ Aϱ, then for x, x_0 ∈ R', y, y_0 ∈ R: |k(x,y) − k(x_0,y_0)| ≤ 2√nϱC_1 dist(R,R')^{−n−1} ≤ ½c_0|x_0−y_0|^{−n}, if A = A(n,c_0,C_1) is large (|x_0−y_0| ≤ (1+2√n)dist(R,R')). Hence |∫_R k(x,y)dσ(y)| ≥ ½c_0|x_0−y_0|^{−n}σ(R) for x ∈ R'.
*Whitney pairs.* Let P', P'' be disjoint (half-open) cubes of side ℓ in a cube of side 2ℓ. For x ∈ P', y ∈ P'' let j ≥ 1 be minimal such that the dyadic subcubes R' ∋ x of P', R ∋ y of P'' of side 2^{−j}ℓ have dist(R,R') ≥ A2^{−j}ℓ (exists since x ≠ y). These pairs form families 𝒲_j; the products R'×R partition P'×P''; for (R',R) ∈ 𝒲_j: A2^{−j}ℓ ≤ |x−y| ≤ C_A2^{−j}ℓ on R'×R, and each R (each R') occurs in at most C_A pairs of 𝒲_j. So
 σ(P'')ℓ^{−n}1_{P'} = Σ_j2^{−jn}Σ_{(R',R)∈𝒲_j}(2^{−j}ℓ)^{−n}σ(R)1_{R'}.
Take a finite family of pairs (P'_i,P''_i), numbers a_i, and j ≤ j_max. Choose a so small and b so large that k_{a,b} = k on all R'×R that occur. Then (2^{−j}ℓ_i)^{−n}σ(R)1_{R'} ≤ C|T_{a,b}1_R|, and by Minkowski's inequality in L^p(w;ℓ²), the bounded number of terms per point and j, and the test for the finite family {R}:
‖(Σ_i|a_i|²(Σ_{j≤j_max}2^{−jn}Σ_{𝒲_j(i)}(2^{−j}ℓ_i)^{−n}σ(R)1_{R'})²)^{1/2}‖_{L^p(w)} ≤ CΣ_j2^{−jn}‖(Σ_i|a_i|²Σ_{𝒲_j(i)}|T_{a,b}1_R|²)^{1/2}‖_{L^p(w)}
 ≤ CΣ_j2^{−jn}𝒯‖(Σ_i|a_i|²Σ_{𝒲_j(i)}1_R)^{1/2}‖_{L^p(σ)} ≤ C𝒯‖(Σ_i|a_i|²1_{P''_i})^{1/2}‖_{L^p(σ)}.
j_max → ∞ (monotone convergence): 𝒜_0 ≤ C𝒯. ∎

**S1 is PROVED.** The constants depend on n, p, c_0 and C_0,…,C_m, m = m(n,p) (m = n+2 for p = 2).

## Step 14 (2026-12-30 10:38 PT): order of constants, sources, self-check

**Order of the constants.** n, p → K, η (Lemma 11.1; for p = 2 not needed) → K_1, m_0 → m (number of derivatives; n+2 for p = 2) → M = number of monomials of degree < m → θ_j = 4^{−j}, κ_j = 2^jκ_0 with 4κ_j ≤ θ_j for j ≤ M → γ = κ_0/(2(n+m)), also γ(n+1) ≤ ½ → r = r(γ,n) with π ≥ ½ → ε in Lemma 1' (depends on θ_j, n), chosen at each of the M steps. None depends on σ, w, the grid, the depth or the truncation of T.

**Black boxes (published).** Dyadic Carleson embedding; Doob's maximal inequality; minimax theorem (Ky Fan, Sion); Maurey factorisation (proof included); Rubio de Francia algorithm (proof included); Marcinkiewicz–Zygmund ℓ²-extension; Thiele–Treil–Volberg, Theorem 3.1 (Step 11, (Fa)); random grids with independent position and goodness (Nazarov–Treil–Volberg; Hytönen), the identity used is proved in Step 9. No unrefereed preprint is used.

**What was corrected during the work.** The first version of Lemma 1' (Step 8) claimed that the edge classes are σ-Carleson by the argument of Step 2. That was a gap, because V(P') does not see the other children of P. The text now has the split into edges of type I and II.

**Stronger than asked.** S3 needs only the A₂ condition for neighbouring disjoint cubes (A2'') and n+2 derivatives; tails and in-cube holes are not needed, because the tests are global. S2 needs only 𝒜_0.

**Self-check.** Steps 7 and 8 were re-read line by line after writing, the others once. A random search on binary trees (depth ≤ 5, D = 1, 2) for S4 gave ratios ‖T‖²/max(constants in (a), (b)) between 1.6 and 2.4 without growth in the depth; this is only a plausibility test. Not checked independently by anybody else; the points I would audit first are Lemma 1' (P2'), the X-term of Theorem A, and item 5 (Claim 1 with weights) in Step 12.
