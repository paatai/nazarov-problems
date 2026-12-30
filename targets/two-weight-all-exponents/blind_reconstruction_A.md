Curated by Paata Ivanisvili

# Blind reconstruction, statements S1 to S4 (file n017_A_blind_statements.md)

Input md5: d19991f0e201ede87efe97a4190e9f3c. Started 2026-12-30 07:29 PT. Level so far: 1 (no key lemmas received).
Only the statements file and published literature are used.

## Status table (updated as I go)

| Statement | Status | Level |
|---|---|---|
| S4 dyadic model | PROVED (Steps 2, 3) | 1 |
| S3 p = 2 | PROVED (Steps 6 to 9) | 1 |
| S2 general kernel, all p | NOT DONE | 1 |
| S1 lower bound on kernel | NOT DONE | 1 |

## Log

- 2026-12-30 07:29 PT skeleton saved.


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

**Exact point that is open now:** (E) for m ≠ 0 and D ≥ 2. For D = 1, h = 0 I have a stopping time argument (to be written next).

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
Remark (found on the way): S4 is false if μ_P may depend on the child P' of P (chain with N_j = tower-type lengths gives blow-up √k), so the tail/child dependence must be treated with the A₂ ratio as in 2.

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
