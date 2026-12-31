Curated by Paata Ivanisvili

# Hostile audit of three texts of line D (n131_v6_audit_version): MASS_CONTENTS, CLUSTER_GAPS, MINIMAL_PAIR_REDUCTION

Started 2026-12-30 20:46 PST. Audited files: MASS_CONTENTS_FINAL_D.md ([MC], md5 a3f0e7d5b5ecb76c1940522e86187a0e), CLUSTER_GAPS_FINAL_D.md ([CG], md5 dee61895dbc7e3cde5283e123502642a), MINIMAL_PAIR_REDUCTION_FINAL_D.md ([MPR], md5 2c913e82ce8aaa0732c0010f97bb64f6). Rules: briefs/CHECK_BRIEF.md. No blind report was opened.

## Verdict (kept up to date)

| statement | verdict |
|---|---|
| **[MC] Lemma 1** (comparison; f only upper semicontinuous) | **VALID** |
| [MC] (2.2) Lewy–Stampacchia for Λ, (2.3) | VALID |
| [MC] (2.4) supersolution, independence of B | VALID |
| [MC] (2.5) measure bound | VALID (F4 cosmetic) |
| **[MC] Proposition 4 (no islands)** | **VALID** |
| **[MC] Theorem 1, Corollaries 2, 3** | **VALID** |
| [CG] (1.1), (1.2), (1.3) | VALID WITH FIXES (F1: empty P, two sentences) |
| [CG] Section 2: G < 1, monotonicity in Λ | VALID |
| **[CG] Theorem 1, Remark (masses)** | **VALID** (with F1) |
| [MPR] Lemma 1 (nested contents) | VALID WITH FIXES (F2: hypothesis for small thickenings) |
| **[MPR] Proposition 1′ (tail sums)** | **VALID** |
| **[MPR] Theorem 2 (reduction to (G_m))** | **VALID WITH FIXES** (F3: new text of (K5), so that (G_m) depends on S only) |

All points of attack hold. No gap, no counterexample. (G_m) itself is open, as the text says.

## First pass (saved early)

All three proofs derived again line by line; no wrong step found so far. Points to settle:
 - M1. [MPR] Lemma 1: "stable under small thickenings, as always" is a hypothesis, not a fact (A* against A*_+ in [B]).
 - M2. [MPR] (K5): "any bound c that holds for all partners with at most #T components" depends on #T, but (G_m) is to be a statement on S alone.
 - M3. [CG] (1.1): single points of P = {u_T ≥ v}, and the case P = ∅.
 - M4. [MC] (2.5): the o(1) must be uniform in Z, because Z depends on r, κ.
 - M5. [CG]: the lighter side may have the longer hull; then h = 1 and the hull of R is the shorter one: check ζ, H, r_0.

## [MC]: step – what I checked – result

| step | what I checked (derived again) | result |
|---|---|---|
| f | s−g+κ = M+κ; f upper semicontinuous (jump up on the closed set cl S_{4r}); p convex in the gaps of S_{2r}, since (x−y)^{−2} is convex in x on each side of y; Δ = 0: p = 0 | right |
| Lemma 1 (i) | Laplacian of P[Ω]+c·abs(Im z) is −2(ΛΩ−c)dx ≤ 0; only f ≥ c a.e. on the interval is used, so semicontinuity plays no role; mean of abs(Im z) = λ/π | right |
| Lemma 1 (ii) | (4.6), (4.7) of [B] with k = 1, τ_0 = 0, W_0 = 0; −λt·max{(1+ε)e−X, −g} together with (4.6) gives min{s,p}−g, because (1+ε) ≤ 1+κ | right |
| Lemma 1 (iii) | x_0 and x lie in the same gap of S_{3r}, since every component of S_{3r} is longer than ϱ; min{s,p} is uniformly continuous there | right |
| Lemma 1 (iv) | at a positive maximum w̄ > 0 because Ω ≥ 0; ½κλt ≤ C fails for large t; order of constants: r, κ, B, Ω, Z, then ε_1, ϱ, then t_0 | right |
| (2.2) | u^+ ≤ Ω admissible; ⟨Ω,z⟩ ≤ ∫fz, ⟨u,z⟩ ≥ ∫f^+z; ⟨z,z⟩ = 0 in H_B gives z = 0; test functions u−φ | right |
| (2.3) | k_ϱ(x) = k_1(x/ϱ) has a logarithmic singularity, but an integrable decreasing majorant: Lebesgue points are allowed | right |
| (2.4) | P[ψ] = Im(−(z²−1)^{3/2}+z³−(3/2)z), both formulas for Λψ, (1−a)^{1/2} ≥ 1−a/2−a²/2; sum of the terms ≥ −(3/2+2)A = −(7/16)(g−κ) | right |
| (2.4), cut B | Ω ≤ Ψ, so Ω = 0 near ±B, no singular part of ΛΩ at ±B; ΛΩ ≥ −(1/π)(B−B_0)^{−2}∫Ψ outside | right |
| (2.5) | q ≤ 0 off Z also outside of (−B,B) (there ΛΩ = −(1/π)∫Ω(y)(x−y)^{−2}dy); ∫q = 0; layer cake with Lemma 8δ | right; uniformity: M4 |
| Prop. 4 (i) | {p > g−κ} touches finite ends of the gap; there f > 0 in a neighbourhood that contains the end point, so it belongs to the component of S_{4r} | right |
| Prop. 4 (ii) | 1_IΩ ∈ H^{1/2}, because Ω ≤ C dist^α, α > ½; h strictly convex because v_0 ≠ 0 | right |
| Prop. 4 (iii) | dual pairing with the weight 1−x²; both square-root coefficients vanish because v ≤ Cτ^α, α > ½; integrability (1+y)^{α−3/2}; touching components only make h ~ dist^{α−1} | right |
| Prop. 4 (iv) | exactly two sign changes; ∫y²h dν > 0; ∫_Iv = −∫y²h dν < 0 | right |
| Cor. 2 | Z does not depend on t and F: this is what allows the exponent A(cl Z,K′) of a FIXED set; closures and thickenings do not increase the number of components | right |
| Cor. 3 | P ≥ 2 gives #K_i ≤ #S−1 | right |

## [CG]: step – what I checked – result

| step | what I checked (derived again) | result |
|---|---|---|
| Content of L | [MC], Cor. 3 for P = 2; 1+1/p is ≥ ((1+h_1/p)(1+h_2/p))^{1/2} for h_1 = 1, h_2 ≤ 1, whichever side is L; ζσ ≤ σ+σ/p ≤ abs(L)+abs(R) | right |
| L has the longer hull | then h = 1, hull R ≤ 1, H = p+2, r_0 = p+½: all formulas unchanged; only abs(L) ≤ abs(R) is used, not the order of the hulls | right (M5 settled) |
| Removal of {u_T < v} | A_ξ(T,S) ≤ abs(hull S)·u_T(ξ) ≤ Hv; proof of Lemma 3 of [B] for a part that is not a union of components | right; P = ∅ and single points: **F1** |
| Multiplier | [M], Theorem 1 for the pair (S,P): A_y(S,P) ≤ A_y(S,T) ≤ β because P ⊂ T; I_1 = hull L does not meet R; E^R_xψ−γu_R(x) ≤ ψ(x) is V_0 ≤ v at x | right |
| (E1) for (R,P+[−ε,ε]) | u_T is concave on each component of T, so #P ≤ #T; thickening does not increase #; #R ≤ #S−1; ε ↓ γ/2 | right |
| Thickening | [ST], Theorem 2 with δ = γ/2: 2v/(2v−γ/2) = v/(v−γ/4) | right |
| (1.1) | minimum of Hw+½abs(R)(γ/4)/w at w = v−γ/4; value (½abs(R)Hγ)^{1/2} | right |
| (1.2) | exact integral b·arcosh(b/r)−(b²−r²)^{1/2}; J ≥ b(log(4b/c)−1.001) for c ≤ b/100 | right (numerically: margin 8.5·10^{−4}b) |
| (1.3) | ½σ taken out of all three terms | right |
| (2.1), (2.2) | (1−q²)^{−1/2} = (1+1/(4p(p+1)))^{1/2}; multiplication by Λ/Z | right |
| monotonicity in Λ | right side of (2.2) increases in Λ; u enters D only through (r_0/b)² ≤ .000625 and the last term through σ ≤ 1; so u = u_p is the worst case | right |
| h = 1 | Λ = 2p+log(80p(p+2))−4.3958; 2.3399+.4764+.0063 = 2.8226 < 2.8886 | right |
| h < 1 | D grows by ≥ (7/8)w, the right side by ≤ .455w | right |
| Uniformity up to the end points of S | (1.1) for S+[−h′,h′], where S is compact in the interior; Cor. 3 and (E1) hold for it, as # does not grow | right |

*Numbers (cg.py):* G(h = 1, u = u_p) = .9852, .9721, .9562, .9833 for p = 4, 5, 10, 100 (as in the text); the maximum over 4 ≤ p ≤ 10⁴, all h ≤ 1 and u ≤ u_p on a grid is .9924. With the exact J, ψ, ζ, 1500 random cases (also L with the longer hull, abs(R) < 1): (bound for A_x − ½abs(R))/(½abs(L)) ≤ .980.

## [MPR]: step – what I checked – result

| step | what I checked (derived again) | result |
|---|---|---|
| Lemma 1, partner cl Z | Z from [MC], Theorem 1 with Σ = S, S = T: fixed (no t, no H), #cl Z ≤ #T, abs(Z) ≤ (ζ+η)abs(T); so the hypothesis on K_i may be used for the pair (K_i, cl Z) | right |
| Lemma 1, part of C | f = G·1_{cl Z}: leak ≤ C(κ)e^{2εt}; f^ on t(C+[−κ,κ]) by the hypothesis; G^−f^ has L²-norm ≤ C(κ)e^{εt} | right, needs the hypothesis for K_i+[−κ,κ]: **F2** |
| Prop. 1′, j = 1 | A(S,T) ≤ ½m_1ζ·abs(T) | right |
| Prop. 1′, j ≥ 2, all clusters j,…,P at once | contents on W are ≤ ½m_jζ·abs(T), because m_i ≤ m_j; the price b is paid once (L²-norm of f^ on tW); S∖W ≠ ∅ has fewer components; A(S,T) ≤ b+A(S∖W,T) | right |
| geometric decay | m_j > s_j/ζ | right |
| Theorem 2 (i) | pairs in Π(δ_k) hold for this T, because d(T) ≤ δ_k and (S,T) is minimal; for (T,S) the same | right |
| Theorem 2 (iii) | the chain d(T) ≤ h_*(S) < d(S) ≤ h_*(T) < d(T) | right |
| Theorem 2 (ii) | J⁺⁺ and J\* use the bounds β_i only for the given partner; [CG], (1.1) holds for every b > c and every run L | right |
| (G_m) as a statement on S alone | the numbers c in (K5) depend on #T as written | **F3** |

## Numerical tests (code_n131_MC_hostile/; no part of a proof)

 N1 (island.py, control.py). Obstacle problem of [MC], Section 2, on 1500 grid points, active set method: 154 solved problems, S with 1–5 components; half of them with the p of the text, half with adversarial convex p (almost flat just below the threshold g, steep only at the ends of the gaps). No island. abs(Z)/(ζ_{d(S)}·abs(S)) ≤ .914. *Control:* a NON-convex bump of height 1.3g in the middle of a gap gives an island, so the test can see islands; convexity is really needed.
 N2 (omega.py). True exponents H_2(x) of sup abs(F_2(x))² against Ω(x), S with 1 or 2 components, four cases, points on S, in the gap and outside: H_2 ≤ Ω everywhere (e.g. .206 against .284); off Z both H_1 and H_2 are .007–.008, the effect of the factor t at t = 14…30. This tests Lemma 1 and Theorem 1(c) directly.
 N3 (martin.py). T = interval: Corollary 3 is then unconditional and says max_{K_i}u_S ≤ ½abs(K_i)ζ_0. 86 214 random S, 2–4 clusters with 1–3 components each, 258 781 clusters: quotient ≤ .9956. It tends to 1 for one short component far from a long one, so ζ_δ is sharp there. (A first run with another program for u_S gave absurd values for many components; it was discarded. The program used here is stable: change ≤ 1.3·10^{−3} from 12 to 18 Chebyshev terms, and u_S ≤ ½abs(S) in all cases.)
 N4 (cor3.py). True exponents, S = two clusters with 1–2 components each, T with 1–3 components, 336 pairs: A_y(S,T)/(½abs(K_i)ζ_{d(T)}abs(T)) ≤ .785.

## Issues, with the exact text of the fixes

**F1 (to be fixed; two sentences). [CG], (1.1): empty P.** *Add after "Let v > γ/4, P = {u_T ≥ v}":* "Single points of P have measure 0 and are dropped; so P is a finite union with at most #T components. If P is empty, then A_x(S,T) ≤ Hv = ½(½|R|Hγ)^{1/2}+¼Hγ, which is smaller than the right side of (1.1)."

**F2 (to be fixed; one clause in the statement). [MPR], Lemma 1: the hypothesis must include small thickenings of K_i.** As it stands it is a statement on K_i alone, and sup_ZA_y(K_i+[−κ,κ],Z)/|Z| might jump for κ → 0 ([B] distinguishes A* and A*_+ for this reason). *Write:* "Suppose that there are numbers c(κ) → c (κ → 0+) with A_y(K_i+[−κ,κ],Z) ≤ c(κ)|Z| uniformly on C+[−κ,κ], for all small κ ≥ 0 and all finite unions Z with #Z ≤ #T." *Add at the end of the proof:* "(Lemma 5 is used for C in the place of a cluster; its proof needs only that C has a positive distance from the other components of S.)" *Add after the proof:* "All bounds used in (K4), (K5) are given by formulas that are continuous in the lengths and gaps; so they have this property." Corollaries 2, 3 of [MC] are not affected: their hypothesis is for ALL K with #K ≤ #K_i.

**F3 (to be fixed; new text of (K5)). [MPR], Section 2: (G_m) must not depend on T.** "Any bound c that holds for all partners with at most #T components" depends on #T; then h_*(S), 𝒥, ℳ and (G_m) are not defined by S alone, as the Remark after Theorem 2 says. *Replace (K5) by:* "(K5) *nested contents:* let K_i be a cluster of a grouping of S with P ≥ 2, and C a union of components of K_i. Then c·ζ_δ is a δ-bound for C, where c = ½|K_i|, or c is a bound for C that the rules (K1)–(K5) with δ = 1 give for the set K_i in the place of S (recursion on the number of components). [c depends on K_i only. It holds for every partner Z with #Z ≤ #T, because #K_i+#Z < #S+#T, so all pairs that occur in (K4), (K5) for (K_i,Z) satisfy the inequality.]" With this text Theorem 2 and its proof are correct. The tests of Section 3 do not use (K5), so they are not affected.

**F4 (cosmetic). [MC], (2.5).** *Add:* "o(1) is uniform in Z (Z depends on r, κ): the right side contains Z only through min{|Z|,·}, and |Z| ≤ (Vs+1)|S|/(g−κ)."

**F5 (cosmetic). [MPR], ℳ(S,δ):** "the smallest number" = "the infimum of the numbers"; it need not be attained (b → ∞).

**F6 (remark). [MPR], (K3).** After a removal of R ≠ ∅ also ½|S∖R| is a bound for all components of S∖R (the pair (S∖R,T) has fewer components). With this rule Proposition 1′ is contained in (K1)–(K5).

## The points that decide the validity (own derivation)

**D1 (why the exceptional set may be used as a partner).** In [B], Theorem 1(d), the set Z_1 depends on F and t; so the exponent A(K_i,Z_1), a limit t → ∞ for a fixed set, may not be inserted. Here ΛΩ ≥ f with f > f_* by a fixed amount κ, and f does not contain F, t, ε. At a positive maximum x_0 of w̄−πtΩ one gets −λtf_*(x_0)−C ≤ K_ϱ∗w̄(x_0)−w̄(x_0) ≤ πt(K_ϱ∗Ω−Ω)(x_0) ≤ −λt(f_*(x_0)+½κ), which fails for t > 2C/(κλ). So ONE set Z = {Ω > 0} works for all F ∈ 𝓕(t) and all large t, and the pair (K′, cl Z) is a legitimate pair with #K′+#cl Z < N. This step is correct.

**D2 (no islands).** On an island I Ω solves ΛΩ = h with h strictly convex. The solution of Λv = h on I = (−1,1), v = 0 off I, behaves like (a_±/π)(2 dist)^{1/2} at ±1, a_− = ∫h(1−y)dν, a_+ = ∫h(1+y)dν. Both vanish, because q = ΛΩ is bounded ((2.2)) and therefore Ω ∈ C^α for an α > ½. So h ⊥ 1, y; strict convexity gives ∫hy²dν > 0, hence ∫_Iv = ∫h(1−y²)dν = −∫hy²dν < 0, although v > 0. The two facts that carry the argument are the upper bound in (2.2) (without it the coefficients need not vanish) and the convexity of p in the gaps (without it islands exist, N1). Both are proved.

**D3 (tail sums).** The content of a union W of clusters is the MAXIMUM of the contents, not the sum: ∫_{tW}|f^|² ≤ Cte^{2πtb}, b = max. So removing all clusters j, …, P costs only ½m_jζ|T|. This is what gives Σ_{i≥j}m_i < ζm_j.

## Closing paragraphs

**What the theorems give.** They are structure theorems for a hypothetical minimal pair: content by mass, gaps < h_1(4+½log^+(1/(100ϑ))), geometric decay of the masses, and the reduction of the finite case to (G_m). The finite case A(S,T) ≤ ½|S||T| is NOT proved: (G_m) is open and only tested numerically; the texts say so. Unconditional consequences: Corollary 2 for clusters that are intervals, and Corollary 3 for T = interval.

**Novelty and credit (short search).** Closest known facts: if the external field is convex on an interval I, the support of the equilibrium measure meets I in an interval (Mhaskar–Saff; Saff–Totik, Chapter IV; quoted in D. Benko, Acta Sci. Math. (Szeged) 70 (2004), 35–55); for the obstacle problem of (−Δ)^s with concave quadratic forcing the positivity set is an ellipsoid (arXiv 2609.00703). I read only the abstracts and introductions. Both are different: here the FORCING is convex in the gaps, and the conclusion is that every component of {Ω > 0} touches S. I did not find this statement. A sentence with these references should be added to [MC], Section 3.

**Not checked.** `FINITE_CASE.md` (quoted in [MC], Section 5, and [CG], Section 3; not in the folder), the numerical Section 3 of [MPR] and its programs, Theorems J⁺⁺ and J\* (only how they are used), and the published inputs [B], [Dδ], [M], [AP]; of [ST] only the use of Theorem 2.
