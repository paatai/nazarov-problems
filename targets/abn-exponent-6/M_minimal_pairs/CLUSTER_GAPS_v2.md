Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/CLUSTER_GAPS_FINAL_D.md` (md5 dee61895dbc7e3cde5283e123502642a). The fix F1 of the hostile audit is carried out with the text of the auditor and marked [FIX MC-F1]. No statement is changed. Both checks: Theorem 1 with the stated constants. "The conjecture" means the inequality A(S,T) ≤ ½|S||T| for all pairs of finite unions; it is not proved. "BOUND_FINAL_D.md" is in `../../abn-exponent-4/D_bound/`, "DEFECT_FINAL_D.md" in `../../abn-exponent-4/N_noise/`; "MULTIPLIER_FINAL_D.md", "ANY_PARTNER_FINAL_D.md", "FAR_UNION_FINAL_D.md", "NEAR_MIRRORS_FINAL_A.md" are in `../../abn-exponent-5/G_far_unions/` (version 2 files); REFLECTION_RANGES and SHARP_THICKENING are in `../J_reflection_ranges/`, SMALL_PARTS in `../X_extremal_pairs/`. FINITE_CASE.md and the programs code_D/... are not published. See `../AUDIT.md`.

# N131: gaps of a minimal pair are bounded by the hulls, for clusters with any inner structure (line D)

**Status.** 30 December 2026. Complete proof relative to the quoted theorems, no computer. Quoted: `MASS_CONTENTS_FINAL_D.md` ("[MC]", Corollary 3), `MULTIPLIER_FINAL_D.md` ("[M]", Theorem 1 and part (b) of its proof), `ANY_PARTNER_FINAL_D.md` ("[AP]", removal of a part of T), `../energy/SHARP_THICKENING_FINAL_A.md` ("[ST]", Theorem 2 and Section 3).

A *minimal pair* is a pair (S,T) of finite unions with A(S,T) > ½|S||T| such that A(S′,T′) ≤ ½|S′||T′| for all pairs with #S′+#T′ < #S+#T (# = number of components). If the finite case of the conjecture is false, a minimal pair exists.

**Theorem 1.** *Let (S,T) be a minimal pair, (a,b) a gap of S, g = b−a, S = S_−∪S_+ the parts of S on both sides of the gap, h_1 the larger one of the two lengths |hull S_±|. Let L be the part with the smaller measure (either one, if they are equal) and ϑ = |L|/|hull L| its density. Then*
 **g < h_1·(4+½log^+(1/(100ϑ))).**
*In particular g < 4h_1 if ϑ ≥ 1/100. The same holds for the gaps of T.*

There is no assumption on the inner structure of S_± and on T, and none on the ratio of the masses. (It replaces the distance 10 and the lower bound for the mass in Theorem B of `FAR_UNION_FINAL_D.md`, for minimal pairs.)

**Remark (masses).** By [MC], Corollary 3, A(S,T) ≤ ½ζ·max{|S_−|,|S_+|}·|T| with ζ = ((1+h_1/g)(1+h_2/g))^{1/2}, h_2 = the smaller hull. So in a minimal pair |L| < (ζ−1)·|S∖L| for every gap; for example |L| < ¼|S∖L| if g ≥ 4h_1, and |L| < |S∖L|/10 if g ≥ 10h_1.

## 1. The criterion

By scaling let h_1 = 1, |T| = 1. Put p = g, R = S∖L (so |R| ≥ |L|, |R| ≤ 1, because its hull has a length ≤ 1), σ = |L|, h = |hull L| ≤ 1, σ = ϑh, m the centre of hull L, c = h/2, r_0 = p+h/2, H = p+2 ≥ |hull S|. We assume p ≥ 4+½log^+(1/(100ϑ)) and show A(S,T) ≤ ½|S|.

*Content of L.* By [MC], Corollary 3, A_y(S,T) ≤ β := ½ζσ on L, ζ := 1+1/p ≥ ((1+1/p)(1+h/p))^{1/2}. As ζσ ≤ σ+σ/p ≤ |L|+|R|, this is ≤ ½|S|.

*The points of R.* Let b > c, J = J(c,b) = ∫_c^b((b²−s²)/(s²−c²))^{1/2}ds, γ = β/J, and ψ(y) = γ∫_{|y−m|}^b((b²−s²)/(s²−c²))^{1/2}ds for c < |y−m| < b, ψ = 0 for |y−m| ≥ b. Let v > γ/4, P = {u_T ≥ v}. [FIX MC-F1:] Single points of P have measure 0 and are dropped; so P is a finite union with at most #T components. If P is empty, then A_x(S,T) ≤ Hv = ½(½|R|Hγ)^{1/2}+¼Hγ (with the value of v chosen below), which is smaller than the right side of (1.1). By [AP] A_x(S,T) ≤ |hull S|v+max{0,A_x(S,P)}. By [M], Theorem 1 with S_1 = S_0 = R (obstacle hull L, height β), and by part (b) of its proof (E^R_xψ−γu_R(x) ≤ ψ(x)), for ε > γ/2
 A_x(S,P) ≤ A_x(R,P+[−ε,ε])+ψ(x).
P meets every component of T in at most one interval, so P+[−ε,ε] has at most #T components; #R < #S; hence A_x(R,P+[−ε,ε]) ≤ ½|R||P+[−ε,ε]|, and |P+[−γ/2,γ/2]| ≤ v/(v−γ/4) by [ST], Theorem 2. With v = γ/4+(½|R|γ/(4H))^{1/2} [so that Hv+½|R|·(γ/4)/(v−γ/4) is minimal] we get
 (1.1) A_x(S,T) ≤ ½|R|+(½|R|Hγ)^{1/2}+¼Hγ+ψ(x), x ∈ R.
For |x−m| ≥ r_0 (as in Section 5 of FAR_UNION): (s²−c²)^{−1/2} ≤ (1−q²)^{−1/2}s^{−1}, q = c/r_0, and ∫_r^b(b²−s²)^{1/2}s^{−1}ds ≤ b(log(2b/r)−1+(r/b)²). With J ≥ b(log(4b/c)−1.001) for c ≤ b/100:
 (1.2) ψ(x) ≤ β(1−q²)^{−1/2}·N/Λ, N = log(2b/r_0)−1+(r_0/b)², Λ = log(8b/h)−1.001.

*Choice of b.* b = 10pH/σ (≥ 240, c ≤ ½). Then γ ≤ ½ζσ²/(10pHΛ), and with |R| ≤ 1 (1.1), (1.2) give A_x(S,T) ≤ ½|R|+½σG,
 (1.3) G = ζ(1−q²)^{−1/2}N/Λ+2(ζ/(40pΛ))^{1/2}+ζσ/(40pΛ).
So it is enough to show G ≤ 1: then A_x(S,T) ≤ ½|S| on R as well. [Uniformity and the passage from S to S+[−h′,h′], h′ → 0, as in FAR_UNION, Section 2: S+[−h′,h′] and R+[−h′,h′] do not have more components, and all estimates are continuous.] This contradicts A(S,T) > ½|S||T|.

## 2. G < 1

Let u = log(1/ϑ) ≥ 0, w = log(1/h) ≥ 0; so log(1/σ) = u+w, and with b = 10pH/σ
 Λ = log(80pH)−1.001+u+2w, D := Λ−N = log(4r_0/h)−.001−(r_0/b)², (r_0/b)² ≤ (1/(10p))² ≤ .0007.
The hypothesis is u ≤ u_p := log 100+2(p−4), p ≥ 4. Put Z = ζ(1−q²)^{−1/2}. As q ≤ 1/(2p+1), (1−q²)^{−1/2} ≤ 1+1/(8p(p+1)), so 1+1/p ≤ Z ≤ 1+1/p+1/(8p²), and
 (2.1) 1−1/Z ≤ (1+1/(8p))/(p+1).
Since N/Λ = 1−D/Λ, multiplication by Λ/Z shows that G ≤ 1 is equivalent to
 (2.2) **D ≥ (1−1/Z)Λ+(2/Z)(ζΛ/(40p))^{1/2}+ζσ/(40pZ).**
*The right side increases with Λ*, and D depends on u only through (r_0/b)² ≤ .0007. So for given p and h we may replace u by u_p in Λ.

*(i) h = 1.* D ≥ log(4p+2)−.0017 ≥ log 18−.0017 > 2.8886. With y = p+1 ≥ 5, p(p+2) < y²:
 Λ = 2p+log(80p(p+2))−4.3958… ≤ 2y+2log y−2.013, Λ/y ≤ 2+max_y(2log y−2.013)/y ≤ 2.269
[the maximum is 2/y at log y = 1+1.0065]. By (2.1) the first term on the right side of (2.2) is ≤ (1+1/32)·2.269 < 2.341. As ζ/Z² ≤ 1/ζ, the second one is ≤ (Λ/(10pζ))^{1/2} = (Λ/(10y))^{1/2} < .477. The third one is ≤ 1/160 < .007. The sum is < 2.825 < 2.8886.

*(ii) h < 1.* Compare with h = 1 for the same p. D grows by w+log((p+h/2)/(p+½)) ≥ w−(1−h)/(2p) ≥ w−w/8 (up to the .0007, which was already subtracted). Λ grows by 2w, ζ is the same (ζ = 1+1/p by definition), q and Z do not increase, and the right side of (2.2), estimated as in (i) by (1+1/(8p))Λ/(p+1)+(Λ/(10(p+1)))^{1/2}+.007, grows by at most 2w[(1+1/32)/5+½(10·5·Λ)^{−1/2}] ≤ 2w[.2063+.03] < ½w (Λ ≥ 11 at u = u_p). So (2.2) holds for all h ≤ 1. ∎

(Numbers for control, code_D/c7c.py: for h = 1, u = u_p G = .985, .972, .956, .983 at p = 4, 5, 10, 100; with the exact functions J, ψ in (1.1) one gets .980, .968 at p = 4, 5.)

## 3. Use in the case distinction
(1) In `../FINITE_CASE.md` Theorem 1 replaces C6, C7 for minimal pairs and closes Case 5: every gap of S is shorter than 4h_1, or the lighter side has density < 1/100, and then the gap is shorter than h_1·(4+½log(1/(100ϑ))).
(2) The outermost component C of S on either side has density 1; if the rest of S has the longer hull and C is the lighter side, its distance from the rest is < 4·(hull of the rest). For the inner gaps the longer one of the two hulls may be the outer one, so the theorem alone does not bound the hull of S by an iteration; Corollary 3 of [MC] at the level of the gap has to be used in addition.
(3) For a light side of very low density the theorem is weak only by a logarithm. If the contents of the components of L are all < ½|L| (for example, if L consists of several comparable clusters), then L can be removed at every distance (b → ∞ in (1.1), ψ ≤ max of the contents).

*Version 2 (20:04).* Only Remark (2) of Section 3 was changed (in version 1 it claimed an iteration over all gaps, which does not follow). Theorem 1 and its proof are unchanged.
