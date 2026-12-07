# Constructor A — target `bellman-bump` (N022 / P087-Q3)

Mechanism: run the Bellman induction on B itself (not on B_0 = sup_L B) along explicit dyadic configurations whose
charged Bellman points lie on the surface L = uv, and use the condition (d) to move L inside the fibre.
Notation and the weak form (W) of (27) are those of `NOTE.md` §2. Version 2: Theorem A (§2–§3), threshold
freedom (§4), Theorem B (§5), remaining gap (§6), structural facts (§7).

## 0. Summary of claims
| id | statement | tag |
|---|---|---|
| A1 | (Theorem A) For all δ>0, P>0, c>0 and 0 ⩽ δ_1 < 2c, no function on Ω̂ satisfies (W); hence no smooth (or locally concave, continuous) function satisfies (27). In particular the answer to P087-Q3 is **no** in the whole range of constants in which (27) is usable in the proof of Theorem 6.1 (δ_1 < c). | [proved] (§2), audit pending |
| A2 | Only (a) at finitely many points, (c), (d) and (e) on finitely many segments are used; (b) is not used. | [proved] (§2) |
| A3 | Equivalent dyadic statement: an explicit (u,v,{a_J}) with u_Jv_J ⩽ s, A_J ⩽ 1, L_J = u_Jv_J on every charged J, and Σ a_J|J|u_JL_J ⩾ (n/2) s·u(I_0). | [proved] (§3), exact check `code_A/chain_check.py` [numerical] |
| A4 | (Prop. C) The scheme of Theorem 6.1 works verbatim with the threshold L ⩾ uv of (27) replaced by L ⩾ K·uv for any fixed K ⩾ 1 (only constants change). So (27) is one normalisation of a family (27)_K. | [proved] (§4, a reading of the proof of Thm 6.1), audit pending |
| A5 | (Theorem B) For K ⩾ 1 and 0 ⩽ δ_1 < ρ_K·c, ρ_K := 3K/(K+½)², no B satisfies (27)_K (weak form, with (b)). ρ_K ⩾ 1 iff K ⩽ 1+√3/2 ≈ 1.866, so for these K every usable δ_1 (< c) is excluded. | [proved] (§5), audit pending; constants checked in `code_A/cycle_check.py` [numerical] |
| A6 | Main remaining gap: (27)_K for K > 1+√3/2 with ρ_K ⩽ δ_1/c < 1. Within one-level satellite cycles the obstruction cannot beat δ_1/c ≈ C/K (Cauchy–Schwarz heuristic). | [open]; heuristic §6 |
| A7 | Scaling reduction: if some B satisfies (W) then B* := inf_λ λB(u/λ, λv, L, A) satisfies (W) and B* = u·F(uv, L, A). | [proved] (§7) |
| A8 | No B of the form B = Cu − h(L,A)/v satisfies (W)_K, for any K ⩾ 1 and any δ_1 (even without (d)). | [proved] (§7) |

## 1. The weak form used
Fix δ>0, P>0, c>0, δ_1 ⩾ 0 and Ω̂ = {(u,v,L,A): 0⩽A⩽1, u,v,L ⩾ 0, uv ⩽ δ, L ⩽ P√(uv)}. (W) means B: Ω̂ → ℝ with
 (a) 0 ⩽ B ⩽ u;  (b) A ↦ B nondecreasing;
 (c) if uv ⩽ L ⩽ P√(uv), then A ↦ B(u,v,L,A) − cuLA is nondecreasing on [0,1];
 (d) if u,v>0, then L ↦ B(u,v,L,A) + δ_1L²/(2v) is nondecreasing on [0, P√(uv)];
 (e) B is concave on every closed line segment contained in Ω̂.

**Lemma 1.1 (smooth (27) ⟹ (W)).** Let B ∈ C(Ω̂) ∩ C²(int Ω̂) satisfy (27) in int Ω̂ (with (c) on int Ω̂ ∩ {L ⩾ uv}).
Then B satisfies (W) on every segment used below. [proved]
*Proof.* (c): for fixed (u,v,L) with uv ⩽ L ⩽ P√(uv) the region condition does not involve A, so the A-segment lies in
the region; on its interior B'_A ⩾ cuL (for L = uv, which is an interior value of Ω̂, the inequality is part of (27)
or follows by continuity of B'_A in int Ω̂), so (B − cuLA)'_A ⩾ 0 there, and continuity of B gives monotonicity on the
closed segment. (d): for u,v>0, uvB'_L ⩾ −δ_1uL is B'_L ⩾ −δ_1L/v = −(δ_1L²/(2v))'_L; same argument. (e): on a segment
whose relative interior lies in int Ω̂, the restriction t ↦ B(z(t)) has second derivative ⟨d²B(z)ż, ż⟩ ⩽ 0, so it is
concave on the open segment, hence (continuity) on the closed one. All segments used in §2 have relative interior in
int Ω̂ once s < min(8δ/9, P²) (checked in §2, Step 1). □
For a merely locally concave B, (c) and (d) are read in the integrated form above; this is the only meaningful reading
of a derivative condition for a non-smooth function, and it is what the "Taylor formula" in the proof of Theorem 6.1
uses.

## 2. Theorem A and its proof

**Theorem A.** Let δ>0, P>0, c>0 and 0 ⩽ δ_1 < 2c. There is no function B on Ω̂ satisfying (a), (c), (d), (e) of (W).
[proved]

*Proof.* Suppose B exists. Fix an integer m ⩾ 1 with δ_1(1+2^{−m}) < 2c and put
 κ := (1 − 2^{−m})·(c − δ_1(1+2^{−m})/2) > 0.
Fix s with 0 < s < min(8δ/9, P²) and an integer n with (n+1)κs > 1. Put M := mn.
For 0 ⩽ j ⩽ M let j* := m⌈j/m⌉ (the least multiple of m that is ⩾ j) and define the points of ℝ⁴
 D_j := (2^j, s2^{−j}, 2^{j−j*}s, 2^{j−j*})      (j = 0,…,M),
 R_j := (0, (3/2)s2^{−j}, 0, 0)                   (j = 0,…,M−1),
 H := (2^M, s2^{−M}, 0, 0).
For j a multiple of m (j = mk, 0 ⩽ k ⩽ n) we have D_j = (2^j, s2^{−j}, s, 1); put a_j := 1−2^{−m} if j < M, a_M := 1,
and D̄_j := D_j − a_j(0,0,s,1) = (2^j, s2^{−j}, (1−a_j)s, 1−a_j).

*Step 1 (membership).* For D_j, D̄_j: uv = s ⩽ δ, 0 ⩽ L ⩽ s ⩽ P√s = P√(uv) (as s ⩽ P²), A ∈ [0,1]. For R_j, H: L = 0,
uv ⩽ s. So all these points lie in Ω̂. For j < M let Z_j(t) := (1−t)R_j + tD_{j+1}, t ∈ [0,1]. Its coordinates are
 u = t2^{j+1},  v = s2^{−j}(3−2t)/2,  L = t·2^{j+1−(j+1)*}s ∈ [0, ts],  A = t·2^{j+1−(j+1)*} ∈ [0, t],
so uv = ts(3−2t) ⩽ 9s/8 < δ, and L² ⩽ t²s² < P²ts ⩽ P²·ts(3−2t) = P²uv (using s < P², 3−2t ⩾ 1) for t ∈ (0,1].
Hence the closed segment [R_j, D_{j+1}] lies in Ω̂, and its relative interior lies in int Ω̂ (u,v,L>0, 0<A<1,
uv<δ, L<P√(uv) for 0<t<1).

*Step 2 (midpoint relations).* For 0 ⩽ j < M:
 (i) if m ∤ j, then D_j = ½(D_{j+1} + R_j);  (ii) if j = mk, then D̄_j = ½(D_{j+1} + R_j).
Check. u: ½(2^{j+1}+0) = 2^j. v: ½(s2^{−j−1} + (3/2)s2^{−j}) = s2^{−j}. In case (i), (j+1)* = j* (since j < j*), so
the L- and A-coordinates of ½D_{j+1} are 2^{j−j*}s and 2^{j−j*}, those of D_j. In case (ii), (j+1)* = j+m, so these
coordinates are 2^{−m}s and 2^{−m}, which are (1−a_j)s and 1−a_j. Also D̄_M = H.

*Step 3 (one charged step).* Let j = mk, a = a_j, u = 2^j, v = s2^{−j} (so uv = s), and Y := (u, v, s, 1−a) ∈ Ω̂.
By (d) on the L-segment {(u,v,L,1−a): (1−a)s ⩽ L ⩽ s} ⊂ Ω̂:
 B(Y) − B(D̄_j) ⩾ −δ_1 (s² − (1−a)²s²)/(2v) = −δ_1·2^j s·a(2−a)/2.
By (c) at (u,v,L) = (u,v,s), where L = s = uv and s ⩽ P√(uv), on the A-segment [1−a, 1]:
 B(D_j) − B(Y) ⩾ c·u·s·a = c·2^j s·a.
Adding: B(D_j) − B(D̄_j) ⩾ 2^j s·a·(c − δ_1(2−a)/2). For a = 1−2^{−m} the right side is 2^j sκ. For a = 1 (j = M) it
is 2^M s(c − δ_1/2) ⩾ 2^M sκ (since δ_1 < 2c and κ ⩽ c − δ_1/2).

*Step 4 (telescoping).* Put T_j := 2^{−j}B(D_j). By (e) on [R_j, D_{j+1}] and (a) (B(R_j) ⩾ 0):
 B(½(D_{j+1}+R_j)) ⩾ ½B(D_{j+1}) + ½B(R_j) ⩾ ½B(D_{j+1}).
Hence by Step 2: if m ∤ j, T_j ⩾ T_{j+1}; if j = mk < M, T_j = 2^{−j}(B(D_j) − B(D̄_j)) + 2^{−j}B(D̄_j) ⩾ sκ + T_{j+1};
and T_M = 2^{−M}(B(D_M) − B(H)) + 2^{−M}B(H) ⩾ sκ (B(H) ⩾ 0). Summing over j = 0,…,M:
 B(D_0) = T_0 ⩾ (n+1)κs > 1.
But D_0 = (1, s, s, 1) and (a) gives B(D_0) ⩽ 1. Contradiction. □

*Remarks.* (1) Exactly what was used: B ⩾ 0 at R_j and H, B ⩽ u at D_0, (c) at n+1 points, (d) on n+1 L-segments,
(e) on M segments; (b) was not used (claim A2) [proved]. (2) The constants enter only through s < min(8δ/9, P²) and
the condition δ_1 < 2c; no smallness of δ, δ_1 and no lower bound on P are needed. (3) The bound is quantitative:
any B with (a),(c),(d),(e) on Ω̂ would need B(1,s,s,1) ⩾ (n+1)κs for every n — so even "B ⩽ Ku" fails for every K.
(4) Why this does not contradict §7 of the paper: B_2 is only required to satisfy (B_2)'_A ⩾ cuL above the higher
threshold L ⩾ φ(uv) = uv/ε(1/(uv)) > uv; the charged points D_{mk} have L = uv.
(5) Relation to the authors' Theorem 9.1: they consider B defined only on Ω = {L ⩾ uv} and without (b), (d); the
midpoints D̄_j (L < uv) are then not in the domain, which is why they pass to B_0 = sup_L B and need (31). In (27)
the function is defined on all of Ω̂ and (d) controls the L-direction, so the induction can be run directly. Theorem A
does not settle the authors' stronger statement (Theorem 9.1 without (31)); it stays open (NOTE.md, C5).

## 3. The dyadic configuration behind the proof (claim A3)
I_0 = [0,1], D_j = [0,2^{−j}], R_j = [2^{−j−1}, 2^{−j}]; u = 2^M·1_{[0,2^{−M}]}; v = (3/2)s2^{−j} on R_j and
v = s2^{−M} on [0,2^{−M}]; a_J = a_j on J = [0,2^{−mk}] (j = mk), a_J = 0 otherwise. Then for every dyadic J ⊂ I_0
the Bellman point (u_J, v_J, L_J, A_J) is one of D_j, R_j, H (intervals inside R_j or inside a half of [0,2^{−M}]
have the point of R_j, resp. H), u_Jv_J ⩽ s, A_J ⩽ 1, L_J = u_Jv_J = s on every charged J, and
 Σ_J a_J|J|u_JL_J = s(n(1−2^{−m}) + 1),  u(I_0) = 1.
So Σ_{J charged} a_J|J| u_J L_J / u(I_0) is unbounded although every charged point lies in the region where (27)
demands B'_A ⩾ cuL. This is the classical failure Σ_J a_J|J|u_J ≈ ∫M^d u ≫ ∫u, placed exactly on L = uv.
[proved by direct computation; verified in exact rational arithmetic for m ∈ {1,2,3,5}, n ∈ {3,10} by
`code_A/chain_check.py` [numerical]: dynamics x_J = ½(x_{J+}+x_{J−}) + a_J(0,0,u_Jv_J,1), domain membership,
max_t uv/s on the segments = 9/8.]

## 4. The threshold constant is free in the paper's scheme (claim A4, Proposition C)
For K ⩾ 1 let (27)_K / (W)_K denote (27) / (W) with (c) required on {K·uv ⩽ L ⩽ P√(uv)} instead of {uv ⩽ L ⩽ P√(uv)}.

**Proposition C.** Let Φ satisfy (4) and be a regular bump (as in Thm 3.1, with Φ_0 = Φ). If for some K ⩾ 1,
P ⩾ P_0 (the constant of Lemma 6.4), δ > 0 and 0 ⩽ δ_1 < c a function B with (27)_K exists on Ω̂(δ,P), then (8)
(the testing inequality `glav`) holds under the single one-sided bump ‖u‖_{L^Φ_I}⟨v⟩_I ⩽ B_{u,v}.
[proved as a reading of the proof of Theorem 6.1; audit pending]
*Proof (changes to the paper's proof only).* Take B_1 := M·(C_0N − N∫_0^{N/A} ds/(sΨ(s))) with M := K; it is concave,
0 ⩽ B_1 ⩽ MC_0N, and (B_1)'_A = M(N/A)/Ψ(N/A) ⩾ M·N/Ψ(N) because s ↦ s/Ψ(s) is increasing. Let
𝓑(I) := B(x_I) + ∫B_1(N_I(t),A_I)dt. As in the paper (concavity + the dynamics, with u_Jv_J ⩽ δ/2 so that the dyadic
segments stay in Ω̂ — NOTE §5), 𝓑(I) − ½(𝓑(I_+)+𝓑(I_−)) ⩾ a_I[(B'_A + uvB'_L)(x_I) + M∫N_I/Ψ(N_I)dt].
By Hölder and Lemma 2.1, ∫N_I/Ψ(N_I) ⩾ u_I²/∫N_IΨ(N_I) ⩾ u_I²/(C_Φ‖u‖_{L^Φ_I}) ⩾ u_I·u_Iv_I/(C_ΦB_{u,v}).
Case L_I < Ku_Iv_I: by (b),(d) the bracket is ⩾ u_IL_I(M/(KC_ΦB_{u,v}) − δ_1) = u_IL_I(1/(C_ΦB_{u,v}) − δ_1).
Case L_I ⩾ Ku_Iv_I: by (c)_K,(d) it is ⩾ (c−δ_1)u_IL_I (the B_1-term is ⩾ 0).
Rescaling v ↦ tv makes B_{u,v} as small as needed (then also u_Iv_I ⩽ δ/2); Lemma 6.4 gives L_I ⩽ P√(u_Iv_I).
So 𝓑(I) − avg ⩾ min(c−δ_1, 1/(C_ΦB_{u,v}) − δ_1)·a_Iu_IL_I with a positive constant, 0 ⩽ 𝓑 ⩽ (1+MC_0)u_I, and
Theorem 6.2's telescoping gives (8). □
Consequence: the question behind P087-Q3 ("can the Bellman function of §9 exist?") is really: is (27)_K solvable
for **some** K ⩾ 1 with δ_1 < c? (27) itself is the case K = 1. Theorem A kills K = 1; Theorem B kills K ⩽ 1.866.

## 5. Theorem B: thresholds K ⩾ 1 (claim A5)

**Theorem B.** Let K ⩾ 1, δ, P, c > 0 and 0 ⩽ δ_1 < ρ_K·c, where ρ_K := 3K/(K+½)². Then no function on Ω̂
satisfies (a), (b), (c)_K, (d), (e). [proved]

Notation: g_μ(u,v,L,A) := (μu, v/μ, L, A) (μ > 0) is a linear bijection of Ω̂ onto itself preserving uv, L, A.

*Parameters.* Fix an integer d ⩾ 1 and λ ∈ (½, 2); put q := (2−λ)(2−1/λ) ∈ (0,1], assume 4^d q > 1 and
 a_E := (K−1)(2^d − ½)/(4^d q − 1) ∈ [0, ½];  α := ½ + a_E ∈ [½,1];  a := (1 − 2^{−d}α)/2 ∈ [¼, ½);  κ := 2^{d+1}(2−λ).
Fix σ > 0 with 2·4^d qσ ⩽ δ, 2σ ⩽ δ and K²σ ⩽ P² q.

*Points.* X := (1, σ, Kσ, 1); X̄ := (1, σ, (K−a)σ, 1−a);
Y_i := (2^i(2−λ), 2^i(2−1/λ)σ, 2^i(K−2a)σ, 2^i(1−2a)) (0 ⩽ i ⩽ d), E := Y_d = (u_E, v_E, L_E, α) with
u_E = 2^d(2−λ), v_E = 2^d(2−1/λ)σ, s_E := u_Ev_E = 4^dqσ, L_E = (2^d(K−1)+α)σ (since 2^d·2a = 2^d − α);
Ē := E − a_E(0,0,s_E,1); E_R := (0, 2v_E − σ/κ, 0, 0); O := (0,0,0,0).

*Relations* (checked by hand here, and in exact arithmetic in `code_A/cycle_check.py` for four parameter sets):
 (R1) X̄ = ½(g_λX + Y_0): u: ½(λ+2−λ) = 1; v: ½(σ/λ + (2−1/λ)σ) = σ; L: ½(K + K − 2a)σ; A: ½(1 + 1 − 2a).
 (R2) Y_i = ½(Y_{i+1} + O).
 (R3) Ē = ½(g_κX + E_R): u: κ/2 = u_E; v: ½(σ/κ + 2v_E − σ/κ) = v_E; A: α − a_E = ½;
      L: L_E − a_Es_E = σ[2^d(K−1) + α − (K−1)(2^d−½) − a_E] = (K/2)σ, using a_E·4^dq = (K−1)(2^d−½) + a_E.
*Membership.* All points have A ∈ [0,1], L ⩾ 0, uv ∈ {0, σ, 4^iqσ} ⩽ δ/2, and L ⩽ P√(uv) (for Y_i:
2^i(K−2a)σ ⩽ 2^iKσ ⩽ P·2^i√(qσ); for X, g_μX, X̄: Kσ ⩽ P√σ; Ē: Kσ/2 ⩽ P√(s_E)). The segments [g_λX, Y_0],
[Y_{i+1}, O], [g_κX, E_R] lie in Ω̂: the constraints L ⩾ 0, A ∈ [0,1], L ⩽ P√(uv) define convex sets, and along a
segment [x_−,x_+] with midpoint m the product uv is ⩽ max(u_−v_−, u_+v_+, 2u_mv_m) (NOTE §5; if the u- and
v-increments have equal signs uv is convex along the segment, otherwise one coordinate is ⩽ its midpoint value and
the other ⩽ twice it), here ⩽ 2s_E ⩽ δ. The same holds for all g_μ-images.
*One cycle.* Using (W)_K at the points listed:
 (i) X̄ → (1,σ,Kσ,1−a) by (d): ⩾ −δ_1((Kσ)² − ((K−a)σ)²)/(2σ) = −δ_1 aσ(K − a/2); then → X by (c)_K at
     (u,v,L) = (1,σ,Kσ), where L = K·uv: ⩾ cKσa. So B(X) − B(X̄) ⩾ γ_1σ, γ_1 := a(cK − δ_1(K − a/2)).
 (ii) Ē → (u_E,v_E,L_E,½) by (d): ⩾ −δ_1(L_E² − (L_E − a_Es_E)²)/(2v_E) = −δ_1a_Eu_E(L_E − a_Es_E/2); then → E by (b).
     With L_E − a_Es_E/2 = σ[(2^d(K−1)+α)/2 + K/4]: B(E) − B(Ē) ⩾ −u_E γ_2 σ, γ_2 := δ_1a_E[(2^d(K−1)+α)/2 + K/4].
 (iii) (e) on the three segments and (a) (B ⩾ 0 at O, E_R): B(X̄) ⩾ ½B(g_λX) + ½B(Y_0); B(Y_i) ⩾ ½B(Y_{i+1});
     B(Ē) ⩾ ½B(g_κX).
 Combining, B(X) ⩾ Γσ + ½B(g_λX) + 2^{−d−2}B(g_κX), Γ := γ_1 − ((2−λ)/2)γ_2.
*Iteration.* Every step above is equivariant: applying it to the g_μ-images of all points (which satisfy the same
relations and memberships) multiplies all the explicit lower bounds by μ. Hence β(μ) := B(g_μX)/μ satisfies
 β(μ) ⩾ Γσ + p·β(λμ) + (1−p)·β(κμ),  p := λ/2, 1−p = κ2^{−d−2} = (2−λ)/2.
Iterating r times and using β ⩾ 0 (by (a)): 1 ⩾ B(X) = β(1) ⩾ rΓσ. Hence Γ ⩽ 0.
*Conclusion.* Γ > 0 ⟺ δ_1/c < ρ(K;d,λ) := aK / (a(K − a/2) + ((2−λ)/2)a_E[(2^d(K−1)+α)/2 + K/4]).
Limit: take q = t2^{−d} with t > 2(K−1) fixed (λ ↑ 2) and d → ∞. Then a_E → (K−1)/t, a → ½,
(2−λ)/q → 2/3, and ((2−λ)/2)a_E·2^{d−1}(K−1) → (K−1)²/6, so ρ(K;d,λ) → (K/2)/((K−¼)/2 + (K−1)²/6) = 3K/(K+½)².
So for δ_1/c < ρ_K some admissible (d,λ) gives Γ > 0, a contradiction. □
*Remarks.* (1) K = 1 gives ρ_1 = 4/3 (Theorem A is stronger there: 2). (2) The grid optimisation in
`code_A/cycle_check.py` (d ⩽ 30, λ on a grid of (½,2)) returns max ρ(K;d,λ) = 3K/(K+½)² to 4 digits for
K ∈ [1,20] [numerical]: this is the best constant of this family, not a proved limitation of the method.
(3) ρ_K ⩾ 1 ⟺ K ⩽ 1+√3/2; ρ_K ~ 3/K as K → ∞. (4) Theorem B uses (b) (at E); Theorem A does not.

## 6. What is left, and why the present mechanism stops (claims A6)
*Necessary condition behind both theorems.* For any finite tree of points with the dyadic relations of §2/§5
(children midpoint relations x_J = ½(x_{J+}+x_{J−}) + a_J e(x_J), all points and segments in Ω̂), (W)_K forces
 Σ_J |J|·ℓ_J ⩽ u(x_root)|root| , ℓ_J := a_Ju_J[cL_J·1(L_J ⩾ Ku_Jv_J) − δ_1(L_J − a_Ju_Jv_J/2)]
(gain/penalty bounds of §2 Step 3 and §5 (i),(ii); leaves contribute ⩾ 0). Theorems A, B exhibit trees violating this.
*Lemma 6.1 (trivial).* If every charged J' ⊆ J has u_{J'}v_{J'} ⩽ σ then L_J ⩽ σA_J ⩽ σ. [proved]
Hence a charged point with L ⩾ K·uv, K > 1, needs charged descendants with larger products; self-similar chains at
constant product (Theorem A) stop at L = uv, and products cannot grow indefinitely (uv ⩽ δ), which is why Theorem B
needs "satellites" E with large product and penalised charges.
*Heuristic limit of one-level satellite cycles* [heuristic, not proved]. Per unit u-mass at an S-point X with
product σ and L = Kσ, the satellites below X must supply Σ a_Es_E|E| ≈ (K−1)σ|J|/2 of L, while their v-mass
Σ s_E|E|/u_E is bounded by the v-mass ≲ σ|J| available next to X. Cauchy–Schwarz gives
Σ a_E²u_Es_E|E| ⩾ (Σa_Es_E|E|)²/(Σs_E|E|/u_E) ≳ (K−1)²σ|J|/4, so the penalty is ≳ δ_1(K−1)²σ/8 against a gain
≲ (c−δ_1)Kσ/2 + δ_1σ/8: such cycles can only exclude δ_1/c ≲ 4K/(K−1)² ≈ 4/K. Putting the satellites themselves in
the gain region moves the same balance one level down (products grow by a factor ≈ K per level), so hierarchies do
not help for large K. Theorem B's ρ_K ~ 3/K is consistent with this. More precisely, if the left child of X̄ is a
copy g_λX, the right child has v = (2−1/λ)σ and must carry L ≈ (K−1)σ, and the same Cauchy–Schwarz bound (using
L_E ⩾ a_Es_E) gives penalty ⩾ δ_1(K−1)²σ/(4(2−1/λ)) ⩾ δ_1(K−1)²σ/6, which Theorem B attains as λ ↑ 2: within this
design class 3K/(K+½)² is optimal [heuristic].
*Smallest missing statement.* Decide, for some K > 1+√3/2 and some δ_1/c ∈ [ρ_K, 1) (e.g. K = 4, δ_1 = c/2), whether
(W)_K is solvable; equivalently (as far as obstructions of the above type go) whether
 sup over admissible finite trees of Σ_J|J|ℓ_J / (u(x_root)|root|) < ∞.
Evidence for solvability: every obstruction family found here degrades like 1/K. Evidence against: none found;
the u-linear ansatz (A8) is impossible for every K, so a solution must be genuinely nonlinear in u. A solution for
one K with δ_1 < c would, by Proposition C, give a Bellman proof of the one-sided testing inequality (8) for all
regular bumps — consistent with (but independent of) the claim of the unrefereed 2026 preprint arXiv:2610.35949.

## 7. Two structural facts for any future construction (claims A7, A8)

**Proposition D (scaling reduction).** Let T_λ(u,v,L,A) := (u/λ, λv, L, A), B_λ := λ·B∘T_λ. If B satisfies (W)_K,
so does every B_λ, and so does B* := inf_{λ>0} B_λ; moreover B*(u,v,L,A) = u·F(uv,L,A) for u > 0 with
F(s,L,A) := B*(1,s,L,A). [proved]
*Proof.* T_λ is a linear bijection of Ω̂ that preserves uv, L, A, hence the region {Kuv ⩽ L ⩽ P√(uv)} and the set
of segments in Ω̂. (a): 0 ⩽ λB(T_λx) ⩽ λ(u/λ) = u. (b), (c)_K: B_λ − cuLA = λ(B − c(u/λ)LA)∘T_λ. (d):
B_λ + δ_1L²/(2v) = λ(B + δ_1L²/(2λv))∘T_λ, and λv is the v-coordinate of T_λx. (e): T_λ maps segments to
segments. An infimum of functions that are nondecreasing in A (resp. L) after adding a λ-independent term is still
so; an infimum of concave functions is concave; 0 ⩽ B* ⩽ u. Finally B*_μ = inf_λ μλB∘T_{μλ} = B*, and μ = u gives
B*(x) = uB*(1, uv, L, A). □
So one may assume B = uF(uv, L, A). Restricting (e) to the convex slices {u = 1} and {v = v_0} shows that F and
sF are concave on the convex set D := {0 ⩽ s ⩽ δ, 0 ⩽ L ⩽ P√s, 0 ⩽ A ⩽ 1} [proved]. For C² F, along a direction
w = (du, dv, dL, dA) at (u,v,L,A) with u,v > 0, s = uv, α := du/u, ŵ := (u dv + v du, dL, dA) and
g := (2F_s, F_L, F_A): d²B[w] = u(d²F[ŵ] + 2α g·ŵ − 2sα²F_s). Since (α, ŵ) ranges over ℝ⁴, local concavity of B
⟺ F_s ⩾ 0 and, where F_s > 0, −d²F ⪰ gg^T/(2sF_s). [proved; direct computation]

**Proposition E (no u-linear solutions).** For no K ⩾ 1, δ_1 ⩾ 0 and constant C is there a function
B = Cu − h(L,A)/v satisfying (a), (c)_K, (e) on Ω̂ ∩ {v > 0}. [proved]
*Proof.* At u = 0 (then L = 0) (a) gives h(0,A) = 0; at uv = L²/P² it gives h(L,A) ⩽ CL²/P²; concavity in v on
segments with u, L, A fixed forces h ⩾ 0. Concavity on the segment from (u, v_0, 0, 0) to (u, v_1, L, 1) (in Ω̂
when 0 < v_0 ⩽ v_1 and L² ⩽ P²uv_1) gives h(tL,t)/((1−t)v_0 + tv_1) ⩽ t·h(L,1)/v_1 (the term with h(0,0) = 0
drops); letting v_0 → 0, h(tL,t) ⩽ t²h(L,1) for t ∈ [0,1]. Integrating (c)_K in A at a point with uv = L/K
(admissible for L ⩽ min(P²/K, Kδ)) gives h(L,A_1) − h(L,A_2) ⩾ (c/K)L²(A_2 − A_1) for A_1 ⩽ A_2. If
h(L',1) ⩾ κL'² for all small L', then t²h(L,1) ⩾ h(tL,t) ⩾ h(tL,1) + (c/K)t²L²(1−t) ⩾ t²L²(κ + (c/K)(1−t)),
so h(L,1) ⩾ (κ + c/K)L² after t → 0. Starting from κ = 0 and iterating, h(L,1) = ∞, contradicting h ⩽ CL²/P². □
(Proposition E does not use (b) or (d); it shows that the "B_2 with ε ≡ 1" shape of §7 of the paper is impossible
for every threshold, so any solution of (27)_K for large K must be genuinely nonlinear in u.)
