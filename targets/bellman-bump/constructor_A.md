# Constructor A — target `bellman-bump` (N022 / P087-Q3)

Mechanism: run the Bellman induction on B itself (not on B_0 = sup_L B) along explicit dyadic configurations whose
charged Bellman points lie on the surface L = uv, and use the condition (d) to move L inside the fibre.
Notation and the weak form (W) of (27) are those of `NOTE.md` §2. Version 1 (main theorem); extensions follow in §4–§6.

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
does not settle the authors' stronger statement (Theorem 9.1 without (31)); see §5.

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
