Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_A2.md`, md5 8959d8d6d06d62ece202031ef97cd8bc, with the corrections of the hostile audit, listed in FIXES.md. The audited version is kept unchanged.)*

# N066: the farthest neighbour, upper bound with an exponent larger than 1 and lower bound with the exponent 8/5 (constructor A, second text)

Target `neighbour-tail-order-2`. First version Wednesday 30 December 2026, 03:01 PT; this version 04:14 PT. This text continues `constructor_A.md` (md5 257a6de7a7a50af42cd113b8e9d35d25), quoted as [A]. In Sections 3–10 the notation, the constants and the numbers of lemmas, sections and formulas ≤ (7.31) are those of [A].
Sections 1–6, Sections 7–10 and Section 11 were checked line by line by three readers (one for each part). No fatal error was found; the gaps that they found (one in the proof of Lemma 29, several small ones in Section 11) are repaired in this version.

**Status: PARTIAL.** Proved here, without any hypothesis: for the distance D_z from a_z to its farthest neighbour, exp(−CR^{8/5}) ≤ P{D_z ≥ R} ≤ C exp(−R^{1+c_5}) with an absolute constant c_5 > 0 (Theorem 5, Corollary 7). The exponent 8/5 in the upper bound is not proved unconditionally; it follows from the small-ball hypothesis (SB) of [A]. No new bound for N_z.

---

## 1. Claims
> Let D_z = max |b − a_z| over the zeros b whose basins are neighbours of the basin B(a_z) ∋ z.
>
> **Theorem 4 (regular separatrices).** There are absolute constants C_4 ≥ 1 and C such that for M ≥ C and M^{C_4} ≤ T ≤ e^{M} the outer probability that some saddle s ∈ D(0,1) of U_f has a descending separatrix γ, clock at K^{−5}, K = C_1M², where C_1 is the absolute constant of Lemma 7 of [A], with U(γ(T)) ≥ −M and diam γ([T,τ(γ))) ≥ 1/2, is at most C exp(−T/M^{C_4}).
>
> **Corollary 7 (the farthest neighbour, upper bound).** There are absolute constants c_5 > 0 and C such that P{D_z ≥ R} ≤ C exp(−R^{1+c_5}) for all z ∈ ℂ and R ≥ 1.
>
> **Theorem 5 (the farthest neighbour, lower bound).** There is an absolute constant C such that P{D_z ≥ R} ≥ exp(−CR^{8/5}) for all z ∈ ℂ and R ≥ 1.
>
> **Corollary 8.** If (SB) of [A] holds, then exp(−CR^{8/5}) ≤ P{D_z ≥ R} ≤ C exp(−cR^{8/5}) for R ≥ 1. (Theorem 5 and Corollary 5(a) of [A].)

*Comparison.* In Theorem 3 of [A] the curve stays in D(0,M), and the rate is a small power of T. In Theorem 4 the curve may travel as far as it likes, only its height is bounded from below, and for M^{C_4} ≤ T ≤ e^{M} the rate is linear in T. Before, the best bounds for D_z were exp(−CR^{14/5}) ≤ P{D_z ≥ R} ≤ C exp(−cR(log R)^{3/2}): the first one follows
from the tree with N ≈ R² forks in `paper/allocation-tails`, the second one from the bounds for long gradient curves in [NSV]. Since P{diam B_z > R} ≥ c exp(−CR(log R)^{3/2}) ([NSV], Theorem 1.3), Corollary 7 shows that a neighbour at the distance R is much less likely than a basin of the diameter R: the long tentacles of the basins almost never carry far neighbours.

*Not claimed.* The exponent 8/5 as an upper bound for D_z without (SB); any bound for N_z; any value of c_5.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 4 | [proved], Sections 3–9; uses Sections 6.1–6.4, 7.0–7.7 and 7.9 of [A] with the changes listed in Section 3 |
| Corollary 7 | [proved], Section 10; uses Theorem 4 and [NSV] Theorems 1.4, 4.3, Lemma 4.1 |
| Theorem 5 | [proved], Section 11; uses Lemmas 2.1, 2.2, 5.3, 5.4, 5.7, 5.10 of `paper/allocation-tails` and the facts (E1)–(E3) there |
| Corollary 8; exponent 8/5 as an upper bound for D_z | [conditional on (SB)] |
| Superlinear upper bound or exponent 7/5 for N_z | [open] |

## 3. What changes in 7.0–7.5
**3.1. The good event.** Let M be large, M^{C_4} ≤ T ≤ e^{M}, K = C_1M², and let Y_0, L_1, D_1, m, Λ be the powers of K in (7.1), with C_1' ≥ 10^5 and each C_j' a sufficiently large multiple of C_{j−1}' (see 5.1). Now T is not tied to K; we take C_4 ≥ 2C_6'+1, so that T ≥ K^{C_6'}. (This also gives cΔ ≥ T/M^{C_4} for large M, because Δ = T/K^{60} and C_6' > 60.) As before Δ = T/K^{60}, G = e^{Δ/100}.
Put c_* = 1/2000, R_T = (4MT)^{1/2}+10. Let 𝒢_T be the event that
 (g1) U ≤ M in D(0,R_T+10), and |ξ_k| ≤ e^{M}(1+k) for all k ≥ 0;     (g4) ||F(s)|−1| ≥ G^{−c_*} for every critical point s ∈ D(0,2) of U.
By [NSV], Lemma 4.1, by the Gaussian tails and by the Rice formula (as in Lemma 6), P*(𝒢_T^c) ≤ CR_T²exp(−ce^{2M})+CG^{−2c_*} ≤ C exp(−cΔ), because T ≤ e^{M}. Let 𝓕_4 be the event that 𝒢_T holds and that there are s, γ as in Theorem 4. *It is enough to show P*(𝓕_4) ≤ e^{−Δ/4}.*

**3.2. Regularity along γ.** Since U decreases along γ, −M ≤ U ≤ M on γ((−∞,T]), and by Cauchy–Schwarz
     |γ(r)−γ(r')| ≤ (2M|r−r'|)^{1/2},  r, r' ≤ T.                                             (3.1)
So γ((−∞,T]) ⊂ D(0,R_T). The proof of Lemma 7 for the point w = γ(r), r ≤ T, uses only U(w) ≥ −M, U ≤ U(w) on the later part of γ, whose diameter is ≥ 1/2, and U ≤ M near w. (The bound 2M in that proof becomes 2M+1/32.) So (7.2) holds at all these points (without the inclusion γ ⊂ D(0,M)): regularity of f is needed only along the curve, and there it follows from U ≥ −M.
Lemmas 8(i), 9(i), 14, 15, 16 hold with the same proofs: they use (7.2), the bound 2M for the total drop of U along γ((−∞,T]), and T ≥ K^{C_6'}.

**3.3. Lemmas 17–19.** Let ‖g‖_* = sup{|g_w(ζ)| : |w| ≤ R_T, |ζ| ≤ 8}. If ‖g‖_* ≤ M, then again |h|, |h'|, |h''| ≤ H = e^{3M} near γ. Two bounds near s change, because (g4) is weaker: |V_g(0)| ≤ H²G^{c_*}, since |X(γ(r))| = O(e^{λr}) with λ−2 = |F(s)|−1 ≥ G^{−c_*}; and s_ϑ, γ_ϑ(0) are analytic for |ϑ| ≤ G^{−3c_*} only, so that
q(0) = ϑ·Im V(0)+O(|ϑ|²G^{1/4}). As ℓ = e^{−Y}G^{−10}, the proofs of Lemmas 17–19 are not affected.

**3.4. Section 7.5.** (a) P_g{‖g‖_* ≤ M/2} ≥ ½ still holds, because CR_T²e^{−cM²} ≤ ½. (b) The relevant saddles in D(0,3/2) have mutual distances ≥ G^{−c_*}/(8K³); so there are at most K^{9}G^{2c_*} families b. (c) The standard deviations of the functionals Im V_g(t_i) are ≤ e^{4M}G^{c_*}, so there are still ≤ T^6 classes 𝓔(Y,a).
(d) Instead of Proposition 20 we use the following proposition; note exp(Λ⁵) ≤ G^{1/1000}. With these changes the text of 7.5 gives P*(𝓔(Y,a)) ≤ 30e^{−Δ/2}·K^{9}G^{2c_*}e^{6m_0} ≤ e^{−Δ/3} and P*(𝓕_4) ≤ e^{−Δ/4}. So Theorem 4 is proved as soon as we have

> **Proposition 25.** Let f ∈ 𝒢_T, let γ be a separatrix as in 𝓕_4 with a leg [r_a,r_2] as in Lemma 15, and let 𝔇 = {t_1,…,t_k} be as in 7.2, t_{k+1} = r_a, t_{k+2} = r_2. There is an entire function g_1 with Fock norm 1 such that V_{g_1}(t_i) = 0 for 1 ≤ i ≤ k+2 and |φ''_{f,γ,g_1}(0)| ≥ exp(−Λ⁵).

## 4. Test functions and the choice of ζ
**4.1. Test functions.** Let u = z−s, u(r) = γ(r)−s, and let p_f be the Taylor polynomial of f of degree Λ⁴ at the point 0. We use h = e^{ζu}u²Υ(u)·p_f/f with a polynomial Υ of degree ≤ Λ and ζ ∈ 𝒜 (Section 7.6). Then hf is entire, and as in 7.6 ‖hf‖ ≤ exp(CΛ⁴)·(largest coefficient of Υ). Let r_Λ = 100MΛ². By (3.1)
     |u(r)| ≤ 1+(2Mr)^{1/2} for 0 ≤ r ≤ T,    |u(r)| ≤ 15MΛ for r ≤ r_Λ.                                     (4.1)
*The factor p_f/f.* By (g1) |p_f(z)|e^{−|z|²/2} ≤ e^{M}Σ_{k≤Λ⁴}(1+k)|z|^ke^{−|z|²/2}(k!)^{−1/2} ≤ e^{M}(1+Λ⁴)² for all z, and |f(z)|e^{−|z|²/2} ≥ ½e^{−M−1} in the 1/K-neighbourhood of γ((−∞,T]). So |p_f/f| ≤ e^{4M} there. For |z| ≤ 16MΛ the remainder is Σ_{k>Λ⁴}e^{M}(1+k)(e|z|²/k)^{k/2} ≤ e^{−Λ³}, so
p_f/f = 1+O(e^{−Λ³/2}) in the 1/K-neighbourhood of γ((−∞,r_Λ]).
Put J(r) = J_ζ(r) = Re(ζu(r))−r and Ψ = Ψ(ζ) = max_{[0,r_2]}J_ζ. By (4.1) J_ζ(r) ≤ −r/2 for r ≥ r_Λ. As in (7.14),
     Ψ ≥ 40Λϱ_0;   J(r) ≥ Ψ−Λϱ_0 implies |u(r)| ≥ 10ϱ_0, 2/K² ≤ r ≤ r_Λ.                                    (4.2)
So r_Λ takes the place of 4MΛ, and r_a, r_2 ≥ 8Δ are far from the maxima of J. As in 7.6 let x = |X(γ(r))|, y = ζX(γ(r)), w = e^{2r}x^{−2}, V_h(r) = ∫_{−∞}^re^{−2v}d[h(γ(v))], and for h_1, h_2 with V_{h_j}(t_i) = 0, 1 ≤ i ≤ k+2,
     𝔔(h_1,h_2) = (1/2i)∫_{−∞}^{r_2}w[conj(V_{h_1})V̇_{h_2}−V_{h_2}conj(V̇_{h_1})+2iα̇conj(V_{h_1})V_{h_2}]dr.                       (4.3)
Then 𝔮(h) = −4𝔔(h,h) (see (7.11)). By Lemma 19, as in (7.13), *Proposition 25 follows if we find h_1, h_2 of the form 4.1 with V_{h_j}(t_i) = 0 for 1 ≤ i ≤ k+2, with polynomials Υ whose largest coefficient is ≤ exp(Λ²), and |𝔔(h_1,h_2)| ≥ exp(−Λ²)*: by polarization |𝔔(h,h)| ≥ exp(−Λ²) for one of the four functions h = h_1+i^jh_2, and
then g = hf/‖hf‖ or ig has the required properties. Lemma 21 is valid (only Lemma 16 is used).

**4.2. The choice of ζ.** Let ν = φ_1 = K^{−50}, κ_1 = K^{−3}.

> **Lemma 26.** All ζ ∈ 𝒜 except for a set of area ≤ ¼|𝒜| have the properties (Z2), (Z3) of Lemma 22 and
> (Z1') if J_ζ(r_0) = Ψ(ζ) and u_0 = u(r_0), then J_ζ(r) ≤ Ψ(ζ)−(κ_1/4)|u(r)−u_0|² for all r ∈ [0,r_2] with |u(r)−u_0| ≥ 1.

*Proof.* (Z2) concerns ≤ m_0+1 directions and (Z3) ≤ m_0+1 convex sets; the proofs in Lemma 22 do not use the size of γ. *(Z1').* Let ω_1 = |u(r)−u_0|. If ω_1 ≥ 40MΛ, then |u(r)| ≥ ω_1/2, so r ≥ ω_1²/(9M) ≥ r_Λ by (4.1), and J(r) ≤ −r/2 ≤ −ω_1²/(18M), which is enough. For w' = 2^i ∈ [1,40MΛ] let 𝓑_{w'} be the set of the ζ ∈ 𝒜 for which there
are r, r' ∈ [0,r_2] with J_ζ(r), J_ζ(r') ≥ Ψ(ζ)−κ_1w'² and |u(r)−u(r')| ≥ w'. If ζ ∈ 𝓑_{w'}, then |Re(e(u(r)−u(r')))| ≥ w'/√2 for e = 1 or e = i, and with τ = 4√2κ_1w' the convex function Ψ satisfies Ψ(ζ+τe)+Ψ(ζ−τe)−2Ψ(ζ) ≥ τw'/√2−2κ_1w'² = 2κ_1w'². For |ζ| ≤ 3Λ the maximum of J_ζ is attained at a time ≤ 3r_Λ, so Ψ has the Lipschitz constant
30MΛ there, and the integral of the second difference over a segment in the direction e is ≤ 60MΛτ². So the bad ζ on a segment have the length ≤ 60MΛτ²/(2κ_1w'²) = 960MΛκ_1, and |𝓑_{w'}| ≤ CMκ_1Λ². There are ≤ K^{1/10} numbers w', and CMκ_1K^{1/10} ≤ K^{−1}. If ζ is in none of these sets and 1 ≤ ω_1 ≤ 40MΛ, take w' ≤ ω_1 < 2w': since J(r_0) = Ψ, J(r) < Ψ−κ_1w'² ≤ Ψ−κ_1ω_1²/4. ∎

(Z1') replaces the isolation (Z1): near-maximal points of J may now have distances up to a power of K. (Z4) is not used in this text. A ζ with the properties of Lemma 26 is called *generic*; it is of *type B* if J_ζ(t_i^♯) ≥ Ψ−D_1 for some i ≤ k+1, and otherwise of *type A* (t_i^♯ as in 7.7).

**4.3. Type B.** *If there is a generic ζ of type B, then Proposition 25 holds.* This is Section 7.9 of [A], where (Z1) and (Z4) are not used. The point is that (Z3) gives the linear decay (7.24), J_ζ(r) ≤ Ψ+D_1−½νΛ|u(r)−u(t_i^♯)|, for all r ∈ [0,r_2]. So near-maximal points of J_ζ far away from the stop do not exist, no matter how far γ travels.
In the localization in 7.9 the bound J_j(r) ≤ Ψ_j−K⁹m holds for all distances ≥ ϖ_2, since the linear term beats m_j log(2Λ|γ−q|). The inequality t^♯ ≤ 4MΛ is replaced by t^♯ ≤ r_Λ, and the factors |u| ≤ 2M by |u| ≤ 15MΛ+1 for r ≤ r_Λ. This changes powers of Λ in negligible terms and the factor (3M)^{8m_j} to (16MΛ)^{8m_j} = e^{O(m_j log Λ)}, which is still beaten by e^{2Ψ_j}, because Ψ_j ≥ Ψ−D_1−m_j log(2Λ) ≥ 39Λϱ_0. For r ≥ r_Λ we use |p_f/f| ≤ e^{4M}, |u| ≤ 2R_T; this adds O(M) to J_j, while K⁹m is much larger. The factors T² ≤ e^{2M} are negligible against e^{K/100}, because K = C_1M². *From now on we assume that ζ is generic and of type A.*

## 5. Type A: near-maximal points, and cells that are visited once
**5.1. Constants.** Put (rounded to integers where necessary)
     ω = K^{−60},  ϖ = K^{−190},  Ω = K^{380},  W = K^{432},  n_3 = K^{813},  n_2 = K^{858},  d = K^{860}.                    (5.1)
As in [A], Y_0 = K^{C_1'}, ΛL_1 = K^{C_2'}, D_1 = K^{C_3'}, ε_A = 4Y_0/(ΛL_1) = 4K^{C_1'−C_2'}. Let τ_A = 1/(20ε_A), δ_A = 10(ε_AY_0d)^{1/2}. We take C_1' ≥ 10^5 (this is also > C_8+1260 with the constant C_8 of 9.3; C_8 = 3500 is enough), C_2' ≥ 10C_1', C_3' ≥ 4C_2'. So Y_0 ≥ K^{10^5} is larger than any product of powers of the numbers in (5.1) that occurs below, ε_A ≤ Y_0^{−8}, D_1 ≥ (ΛL_1)^4, and Λ is much larger than D_1.

> **Lemma 27.** Let J(r) ≥ Ψ−4d. Then r is not one of the times t_1,…,t_{k+2} and lies in no exit phase, x(r) ≥ 1/(5Λ), and the following holds.
> (hf) If |y(r)| ≥ Y_0/20, then |Re y(r)−1| ≤ 13K(d|y(r)|)^{1/2}.
> (sl) If |y(r)| < Y_0/10, then all r' with |r'−r| ≤ 4τ_A lie in the slow interval of r, and c_R(r') ≥ ½, |1−c_R(r')|+|c_I(r')| ≤ 2ε_A, 0.8 ≤ x(r')/x(r) ≤ 1.25. Moreover |Re y(r)−1| ≤ δ_A and |c_I(r)| ≤ CK³x(r)+Λ^{−19}.

*Proof.* This is the first part of the proof of Lemma 24 (up to and including the paragraph on exit phases), with the level K of near-maximality replaced by 4d. The level enters only through J(r) ≥ Ψ−K; the inequalities that contain it become: *(hf)* δ²/(40K²|y|) ≤ 4d. *Step 1:* J(t_i^♯) ≥ Ψ−4d−40Y_0log Λ > Ψ−D_1.
*Step 2:* D_1−4d ≤ 2ΛL_1+t_i^♯−r, and K^{2C_2'}/8 > 4d (the change of b on a long leg is estimated with the exponential form of Lemma 14(iii), not with (7.15), because T may now be larger than Λ^{38}). *Step 3:* |b(r)|, |c_I(r)| ≤ ε_A/4, the window is |r'−r| ≤ ΛL_1/(20Y_0) = 4τ_A, and δ ≤ (96dε_AY_0)^{1/2} or δ ≤ 80dε_A. *Exit phases:* (φ_1/2)|y| ≤ 13K(d|y|)^{1/2}+1 and |y| ≥ D_1/3 contradict each other, because D_1 ≥ K^{120}d. All of them hold by the choice of
the constants. (Z1) and (Z4) are not used in this part. Finally |ζ|x = |y| ≥ 1−δ_A in the case (sl). ∎

**5.2. Claim S for two arbitrary times.** The proof of Claim S in 7.7 does not use that the two times belong to the same interval. So we have: *Let r' ≠ r'' be times ≤ r_2, γ(r'')−γ(r') = δν with a unit vector ν ⟂ X(γ(r')) and |δ| ≤ K^{−12}. It is impossible that x ≤ 20η, c_R ≥ ½ and |c_I| ≤ K^{−6} on the pieces of γ of the length K^{−3}|δ| before and after both points.* The slow eigendirections at the two points can be compared also if the two times belong to different slow intervals: by Lemma 14(i) |F| ≥ 0.99 at both points, and |F'| ≤ K³ in the discs of radius 1/K about them; as |δ| ≤ K^{−12}, |F| ≥ 0.98 on the segment between them, and the slow eigendirection, as a line field, varies on it by ≤ CK³|δ|.
We call a time r *aligned* if x(r) ≤ 20η, c_R(r) ≥ ½ and |c_I(r)| ≤ K^{−7}.

> **Lemma 28 (one visit).** Let r_0 ∈ [0,r_2], z_0 = γ(r_0), x_0 = x(r_0), |z_0−s| ≥ 2ϱ_0 (ϱ_0 = K^{−5} is the radius of the clock).
> (i) If x_0 ≥ ω³, then {r ≤ r_2 : |γ(r)−z_0| < ϖ} is an interval, and |X(γ(r))−X(z_0)| ≤ x_0/50 on it.
> (ii) If x_0 < ω³, let S be the component of {r ≤ r_2 : |γ(r)−z_0| < ω} that contains r_0. Then x ≤ 2K^{−58} on S, and every r ≤ r_2 with |γ(r)−z_0| < ω² belongs to S.

*Proof.* As |γ(r)−s| < ϱ_0 for r < 0, all times with |γ(r)−z_0| < ω are ≥ 0; so Lemma 14 can be used. (i) In D(z_0,2ϖ) X differs from X(z_0) by ≤ 2K²ϖ ≤ x_0/50. If |γ(r)−z_0| < ϖ, then γ crosses the line through z_0 orthogonal to X(z_0) at a time r̃, |r̃−r| ≤ 1.1ϖ/x_0, in D(z_0,2ϖ), that is, on the segment Σ_{z_0} of Lemma 8(i), because 2ϖ ≤ x_0/(20K²). So r̃ = r_0 (r̃ may be slightly larger than r_2, but it is < T, and Lemma 8(i) holds up to T). Hence all these r satisfy |r−r_0| ≤ 1.1ϖ/x_0, and |γ(r)−z_0| is monotone on both sides of r_0.
(ii) The bound for x follows from |DX| ≤ K². Let −λ', λ = 2+λ' be the eigenvalues of DX(z_0), e_a, e_b unit eigenvectors, γ(r)−z_0 = v = ae_a+be_b. By Lemma 14(i) λ' ≥ −3K^{3/2}ω^{3/2} ≥ −ω. In D = D(z_0,ω)
     ȧ = −λ'a+ϵ_1,  ḃ = λb+ϵ_2,  |ϵ_1|, |ϵ_2| ≤ ω³+K³|v|²;   U = U(z_0)+½λ'a²−½λb²+ϵ_3,  |ϵ_3| ≤ ω³|v|+K³|v|³.                 (5.2)
Suppose that the last statement is false. Then there are two components S_1 < S_2 of {r ≤ r_2 : γ(r) ∈ D} and times r_1 ∈ S_1, r_3 ∈ S_2 with γ(r_1), γ(r_3) ∈ D(z_0,ω²). Let r_e = sup S_1 and r_i = inf S_2.
*Case λ' > ω^{1/2}.* Start at r_1. As long as |b| ≤ max(|a|,ω²), |a| stays ≤ ω², because for |a| ≥ ω², |b| ≤ |a| (5.2) gives d|a|/dr ≤ −(ω^{1/2}−ω−2K³ω)|a| < 0. As soon as |b| ≥ max(|a|,ω²), (5.2) gives d|b|/dr ≥ 1.9|b| and d|a|/dr ≤ ω³+2K³b²; so |b| ≥ |a| remains true up to r_e, and |a(r_e)| ≤ ω²+ω³log(1/ω)+K³ω² ≤ ω/50.
By (5.2) U(γ(r_e)) ≤ U(z_0)−0.4λω² (note λ' < λ), while U(γ(r_3)) ≥ U(z_0)−2λω⁴. This is impossible, since U decreases along γ.
*Case λ' ≤ ω^{1/2}.* Now 1.9 ≤ λ ≤ 2.1, and with b_0 = 4K³ω² (5.2) gives in D
     |ȧ| ≤ 2ω^{3/2};   |b| ≥ b_0 implies d|b|/dr ≥ 1.4|b|.                                                 (5.3)
In D, X makes with e_a an angle β with c = |F|e^{2iβ} up to O(K³ω). By Lemma 14(ii), (iii) c_R has at most one zero t on S_1 (and on S_2). If c_R < 0 on [r−1,r'], then c_R ≤ −½ on [r,r'], so |X_a| ≤ 0.65|X_b| there (|F| ≤ 1.01 in D), and X_b has a constant sign. So
     if [r−1,r'] is contained in the closure of S_1 (or S_2), r < r', c_R ≤ 0 on [r−1,r'], then |a(r')−a(r)| ≤ 0.65|b(r')−b(r)|+4ω^{3/2}.                          (5.4)
*The component S_1.* If |b(r_e)| ≥ ω/2, then U(γ(r_e)) ≤ U(z_0)−0.2ω² by (5.2), again a contradiction. So |b(r_e)| < ω/2 and |a(r_e)| ≥ 0.86ω. Let r̂ be the last time in S_1 with |a| ≤ ω/2. By (5.3) r_e−r̂ ≥ 0.18ω^{−1/2} = 0.18K^{30}, and |b| ≤ b_0 at all times ≤ r̂+0.09K^{30} of S_1 (otherwise |b(r_e)| would be > ω).
If c_R had a zero t ≤ r̂+K^{20}+1 on S_1, or if c_R < 0 on S_1, then (5.4), applied from max(r̂,t)+1 (or from r̂+1) to r_e, would give |a(r_e)| ≤ ω/2+0.65(ω/2+b_0)+K^{21}ω^{3/2} < 0.86ω. So c_R > 0, and then c_R ≥ ½, at all times ≤ r̂+K^{20} of S_1, and by Lemma 14(iii) *all times ≤ r̂ of S_1 are aligned.*
*The component S_2.* By (5.3) and |b(r_3)| ≤ ω² < b_0, |b| ≤ b_0 on [r_i,r_3]. So |a(r_i)| ≥ 0.99ω. Let ř be the last time in [r_i,r_3] with |a| ≥ ω/4. In the same way as before, if c_R had a zero t ≤ ř+K^{20}+1 on S_2 or were negative there, (5.4) would give |a(r_3)| ≥ ω/4−1.3b_0−K^{21}ω^{3/2} > ω². So *all times in [r_i,ř] are aligned.*
*Overlap.* Let σ_1, σ_2 be the signs of a(r_e), a(r_i). On the aligned times ≤ r̂ of S_1, X is almost parallel to the line of e_a and X_a does not vanish; since |a(r_1)| ≤ ω² and a(r̂) = σ_1ω/2, σ_1a increases there. inf S_1 is finite: otherwise γ(r) → s for r → −∞, but |z_0−s| ≥ 2ϱ_0. So σ_1a(inf S_1) ≤ −0.99ω, and the aligned part of S_1 contains points with every value a ∈ [−ω/2,ω/2],
while the aligned part of S_2 contains points with every value a between σ_2ω/4 and σ_2·0.99ω. At both points with a = 0.3σ_2ω we have |b| ≤ b_0. So there are r' ∈ S_1, r'' ∈ S_2 with γ(r'')−γ(r') = δν, ν ⟂ X(γ(r')), |δ| ≤ 3b_0 ≤ K^{−12}, and all times near r', r'' are aligned. This contradicts 5.2. ∎

> **Lemma 29 (two cases for a cell).** Let J(r_c) ≥ Ψ−4d, z_c = γ(r_c), 𝒩_c = {r ∈ [0,r_2] : J(r) ≥ Ψ−4d, |γ(r)−z_c| < ϖ}. At least one of the following holds.
> (I) There is σ ∈ {1,−1} with σIm y(r) ≥ φ_1|y(r)|/10 for all r ∈ 𝒩_c.
> (II) x(r_c) < ω³. For all r ∈ 𝒩_c |y(r)| ≤ 2, c_R(r) ≥ ½ and |c_I(r)| ≤ CK³x(r)+Λ^{−19}. There is a smooth unit vector field e_a on D(z_c,ω) of slow eigendirections of DX with ⟨X(γ(r)),e_a(γ(r))⟩ > 0 for all r ∈ 𝒩_c.

*Proof.* By (4.2) |z_c−s| ≥ 10ϱ_0, so Lemma 28 can be used. *If x(r_c) ≥ ω³,* then |y| ≥ Λω³/2 > Y_0 on 𝒩_c, and by (hf) |Re y| ≤ |y|/100 there. By Lemma 28(i) arg X varies by ≤ 1/25 on 𝒩_c. So Im y has a constant sign, and (I) holds.
*Let x(r_c) < ω³.* By Lemma 28(ii) 𝒩_c ⊂ S. On S x ≤ 2K^{−58} ≤ η; so S lies in one slow interval, c_R has at most one zero on S, and the slow eigendirection e_a(z), chosen as a continuous unit vector field on D(z_c,ω), varies there by ≤ CK³ω ≤ φ_1/100. Let β(r) be the angle from e_a(γ(r)) to X(γ(r)); c = |F|e^{2iβ}, |F| ≥ 0.99.
*(1) S contains a stop t.* Then 0 < t < r_a (|γ−s| ≥ 9ϱ_0 on S, and there is no stop in [r_a,r_2]). Choose the sign of e_a so that ⟨X,e_a⟩ > 0 before t. By (7.3), |β| < π/4 before t, β(t) = κ_tπ/4, κ_tβ ∈ (π/4,3π/4) after t; moreover κ_tβ ≥ −K^{−54} before t and κ_tβ ≤ π/2+K^{−54} after t, because c_I' = 2c_Rc_I+O(K³x) with K³x ≤ 2K^{−55} on S, and |c_I| ≥ 0.8 where |c_R| ≤ ½: before t a value κ_tc_I < −K^{−54} would
decrease further and could not become positive at t, and after t κ_tc_I cannot become smaller than −K^{−54}. Put χ_0 = arg(ζe_a(γ(t))). So arg(ζX(γ(r))) lies, up to an error ≤ φ_1/20, on the arc with the end points χ_0 and χ_0+κ_tπ/2. By (Z2) |cos χ_0|, |sin χ_0| ≥ φ_1; so this arc contains exactly one multiple of π/2, and its end points have distances ≥ φ_1 from it.
Let r ∈ 𝒩_c. If |y(r)| > Y_0/20, then |cos arg y(r)| ≤ φ_1/10 by (hf). If |y(r)| ≤ Y_0/20, then by (sl) c_R(r) ≥ ½ and |c_I(r)| ≤ 2ε_A, so arg y(r) = χ_0+O(φ_1/20). If the multiple of π/2 on the arc is ±π/2 (mod 2π), then sin has on the arc the sign σ of sin χ_0, and σ sin arg y(r) ≥ φ_1/2 in both cases. If it is 0 or π (mod 2π), then |cos| ≥ φ_1/2 on the arc;
so there are no r ∈ 𝒩_c with |y(r)| > Y_0/20, and for the others arg y(r) ≈ χ_0. In all cases (I) holds with σ = sign sin χ_0.
*(2) S contains no stop.* If c_R < 0 on S, let r ∈ 𝒩_c; the stop t < r of the slow interval is not in S, so the length of γ([t,r]) is ≥ ω/2. But by Lemma 14(iii) x' ≥ x after t, so this length is ≤ x(r) ≤ ω³+K²ϖ, a contradiction. So c_R > 0 on S. Let r ∈ 𝒩_c. As in the proof of Lemma 14(iii), x'/x ≤ 3K^{3/2}x^{1/2}+c_I²/(|c|+c_R), and the integral of the last term is ≤ 1 as long as c_R > 0.
So for the next K^{27} units of time x ≤ 6ω³, and γ moves by ≤ 6ω³K^{27} < ω/2. Hence [r,r+K^{27}] ⊂ S (r+K^{27} < r_a, because r ≤ r_Λ), c_R ≥ ½ on [r,r+K^{27}−1], and by Lemma 14(iii) |c_I(r)| ≤ CK³x(r)+Λ^{−19}. As c_R > 0 on S, |β| or |β−π| is < π/4 on S; we choose the sign of e_a so that ⟨X,e_a⟩ > 0 on S. Then
     y(r) = ζX(γ(r)) = x(r)(ζe_a(z_c)+O(φ_1|ζ|/50)),  r ∈ 𝒩_c.
Let ζe_a(z_c) = a_*+ib_*. If |b_*| ≥ φ_1|ζ|/4, then (I) holds with σ = sign b_*. If |b_*| < φ_1|ζ|/4, then |Re y(r)| ≥ 0.9|y(r)|, which contradicts (hf) if |y(r)| ≥ Y_0/20. So |y(r)| < Y_0/20, |Re y(r)−1| ≤ δ_A by (sl), and |y(r)| ≤ 2: this is (II). ∎

## 6. The constraint space
**6.1. The polynomial Π.** Consider h = e^{ζu}u²·u^jΠ(u)·p_f/f with a polynomial Π of degree ≤ n_2. The conditions V_h(t_i) = 0 for 1 ≤ i ≤ k+2 and *all* 0 ≤ j ≤ n_3 are (k+2)(n_3+1) ≤ (K^{44}+2)(K^{813}+1) < K^{858} linear equations for the coefficients of Π. So there is a solution Π ≠ 0; let its largest coefficient (in powers of u) have the absolute value 1. For ξ ∈ ℂ, |ξ| ≤ Ω, let
     p_ξ(u) = Σ_{j≤n_3}(ξ(u−u_0))^j/j!,   h_ξ = e^{ζu}u²Π(u)p_ξ(u)·p_f/f.                                       (6.1)
Then V_{h_ξ}(t_i) = 0 for 1 ≤ i ≤ k+2 and all these ξ. Here u_0 = u(r_0), J(r_0) = Ψ. As ΩW = K^{812} = n_3/K, we have |p_ξ(u)| ≤ e^{Ω|u−u_0|}, and
     p_ξ(u) = e^{ξ(u−u_0)}(1+O(e^{−n_3/2})),  p_ξ'(u) = ξe^{ξ(u−u_0)}+O(e^{−n_3/2}|e^{ξ(u−u_0)}|)  for |u−u_0| ≤ W.                 (6.2)
(One could not ask for V_h(t_i) = 0 with h = e^{ζu}u²Πe^{ξu}p_f/f and all ξ of a two-dimensional grid: that would be more equations than unknowns. The polynomials p_ξ span a space of dimension n_3+1 only.)

**6.2. Sizes.** J'(r_0) = 0, so Re y(r_0) = 1 and x(r_0) ≥ 1/(2Λ). Let σ_0 = u([r_0,r_0+K^{−3}Λ^{−1}]). On it J ≥ Ψ−1, and diam σ_0 ≥ Λ^{−3}. Let A_Π = max_{σ_0}|Π| > 0. A connected set of diameter D has a capacity ≥ D/4, so by the Bernstein–Walsh inequality |Π(u)| ≤ A_Π(CΛ³(1+|u−u_0|))^{n_2} for all u. In particular A_Π ≥ e^{−Λ}, because |Π| ≥ 1 somewhere in |u| ≤ 1. Put
     𝔄 = e^{Ψ}A_Π ≥ e^{−Λ}.
*(a) If r ∈ [0,r_2] and J(r) ≤ Ψ−d, then e^{−r}(|h_ξ|+|h_ξ'|)(γ(r)) ≤ 𝔄e^{−d/4} for |ξ| ≤ Ω. (b) If J(r) ≥ Ψ−4d, then |u(r)−u_0| ≤ W/2 and e^{−r}(|h_ξ|+|h_ξ'|)(γ(r)) ≤ 𝔄e^{d/K}.* Indeed, let ω_1 = |u(r)−u_0|. By (Z1') J(r) ≤ Ψ−(κ_1/4)ω_1² if ω_1 ≥ 1. In (b) this gives ω_1² ≤ 16K^{863} ≤ W²/4. The logarithm of the
left side of (a), divided by 𝔄, is ≤ (J−Ψ)+n_2log(CΛ³(1+ω_1))+Ωω_1+C log Λ+C log(1+ω_1)+5M. In (b) the terms after J−Ψ are ≤ n_2K^{1/10}+K^{812}+… ≤ d/K. In (a) J−Ψ ≤ −d/2−(κ_1/8)ω_1² for ω_1 ≥ 1, and Ωω_1−(κ_1/16)ω_1² ≤ 4Ω²/κ_1 = 4K^{763}, n_2log(1+ω_1)−(κ_1/16)ω_1² ≤ n_2K^{1/10}; so the sum is ≤ −d/3.
*Negligible terms.* A function Q of r is called *negligible* if |Q| ≤ 𝔄e^{−d/8}, a number (or a product of two functions) if it is ≤ 𝔄²e^{−d/9}. Factors T², Λ^C are absorbed. *(c) The times r < 0 are negligible in (4.3) for h_1, h_2 ∈ {h_ξ}:* by (4.2) and (Z1') at r = 0, Ψ ≥ 19Λϱ_0+(κ_1/8)(|u_0|−1)² (if |u(0)−u_0| < 1, the second term is ≤ κ_1 and the bound follows from (4.2)), and this beats the growth e^{4Λϱ_0+2n_2K^{1/10}(1+log(1+|u_0|))+2Ω(|u_0|+1)} of |h_{ξ}|² near s.
We write E_ξ = e^{−2r}h_ξ(γ(r)), V_ξ = V_{h_ξ}; so V̇_ξ = Ė_ξ+2E_ξ, w^{1/2}|E_ξ| = e^{−r}|h_ξ|/x and w^{1/2}|V̇_ξ| = e^{−r}|h_ξ'|.

## 7. V in terms of E
Let χ_♯ : ℝ → [0,1] be smooth, χ_♯ = 0 on (−∞,0], χ_♯ = 1 on [1,∞), and
     χ_1(r) = χ_♯((J(r)−Ψ)/d+3),   χ_2(r) = χ_♯(2(J(r)−Ψ)/d+6).                                         (7.a)
So χ_1 = 1 for J ≥ Ψ−2d, χ_2 = 1 for J ≥ Ψ−5d/2, and χ_1 = χ_2 = 0 for J ≤ Ψ−3d. On the supports of χ_1, χ_2 Lemma 27 applies, x ≥ 1/(5Λ), and |χ_j'| ≤ CΛK/d. Let t(r) be the next constraint time, as in Lemma 16(a), and recall w(r)^{1/2} = e^{ρ(r)} ≤ Λ³e^{−(v−r)/2}w(v)^{1/2} for r ≤ v ≤ t(r), if r is not in an exit phase.

**7.1.** *For r ∈ [0,r_2] outside the exit phases and |ξ| ≤ Ω*
     w^{1/2}V_ξ(r) = w^{1/2}[χ_1(r)E_ξ(r)+2𝓟_ξ(r)]+negligible,   𝓟_ξ(r) = −∫_r^{t(r)}χ_1E_ξdv.                         (7.b)
*In the exit phases w^{1/2}V_ξ and w^{1/2}V̇_ξ are negligible.* Proof. V_ξ(r) = −∫_r^{t(r)}V̇_ξdv, because V_ξ(t(r)) = 0. The part of the integral with 1−χ_1 is negligible by 6.2(a). In the rest insert V̇_ξ = Ė_ξ+2E_ξ and integrate Ė_ξ by parts; the term with χ_1' is negligible by 6.2(a), because x ≥ 1/(5Λ) on its support.
In an exit phase E_i J ≤ Ψ−4d by Lemma 27, and V_ξ(r) = ∫_{t_i}^rV̇_ξdv; use Lemma 16(b) and 6.2(a). ∎

*Slow and fast times.* Let 𝒮 = {r ∈ [0,r_2] : J(r) ≥ Ψ−4d, |y(r)| ≤ Y_0/16} and 𝒮^+ = {r : |r−r'| ≤ τ_A for some r' ∈ 𝒮}. By (sl), on 𝒮^+ and up to the time τ_A after a point of 𝒮^+ we have |1−c_R|+|c_I| ≤ 2ε_A, |y| ≤ Y_0/12, and |γ(v)−γ(r)| ≤ 2x(r)|v−r| for r ∈ 𝒮^+, |v−r| ≤ τ_A.
The times r ∈ 𝒮^+ are called *slow*; the times r with J(r) ≥ Ψ−4d, r ∉ 𝒮^+, are called *fast*, and for them |y(r)| > Y_0/16. (On 𝒮^+ |y| may be between Y_0/16 and Y_0/12.)

**7.2. The local primitive at fast times.** Write E_ξ = E_♯·Πp_ξ, E_♯ = e^{−2r}e^{ζu}u²(p_f/f)(γ), so Ė_♯ = (y_♯−2)E_♯ with y_♯ = y+2X/u+O(e^{−Λ²}), |y_♯−y| ≤ K^{6}|y|/Λ. Let J(r) ≥ Ψ−4d, |y(r)| ≥ Y_0/20, and put
     τ_J(r) = 1/(100K(d|y(r)|)^{1/2}),  I(r) = [r−τ_J(r),r+τ_J(r)],   Π^*(r) = max_{I(r)}|Π(u(·))|.                              (7.c)
On I(r) x, |y| and arg X change by ≤ 2%, and by (hf) J changes by ≤ 1. So u(I(r)) is an almost straight arc of diameter ≥ 1.9x(r)τ_J(r), and by the Bernstein–Walsh inequality (the Green function of the complement of a continuum of diameter D is ≤ C(δ/D)^{1/2} at the distance δ from it) polynomials Υ of degree n satisfy
     |Υ| ≤ 3max_{I(r)}|Υ(u(·))|  in the x(r)τ_J(r)/(C_7n²)-neighbourhood of the arc u(I(r)).                          (7.d)
The functions r ↦ γ(r), X(γ(r)) extend analytically to complex times r', |r'−r| ≤ K^{−4}, with |u(r')−u(r)| ≤ 2x(r)|r'−r|, |y_♯(r')−y_♯(r)| ≤ 5K²|r'−r||y(r)|: solve the complexified equation as in 7.3; its solution stays in the domain where (7.2) gives the bounds. Let Υ be a polynomial of degree n ≤ 2n_2, Υ^*(r) = max_{I(r)}|Υ(u(·))|, N = d, and
     a_0 = Υ/(y_♯−2),  a_{j+1} = −ȧ_j/(y_♯−2),   a[Υ] = Σ_{j<N}a_j.
Then (E_♯a[Υ])' = E_♯(Υ+ȧ_{N−1}). Let ρ_t = τ_J/(4C_7n²). On |r'−r| ≤ ρ_t |Υ| ≤ 3Υ^* and |y_♯−2| ≥ |y(r)|/2; so by Cauchy's estimates on discs whose radii decrease by ρ_t/N in each step
     |a_j(r)| ≤ (6Υ^*(r)/|y(r)|)θ^j (j < N), |ȧ_{N−1}(r)| ≤ 12Υ^*(r)θ^N,   θ = 2N/(ρ_t|y|) ≤ CNKn_2²(d/Y_0)^{1/2} ≤ Y_0^{−1/4}.                 (7.e)
*Dependence on ξ.* For Υ = Πp_ξ put ã_ξ(r) = e^{−ξ(u(r)−u_0)}a[Πp_ξ](r). By (6.2) this is a[Πe^{ξ(·−u(r))}](r) up to a relative error e^{−n_3/2}. Since e^{ξ(u−u(r))}−1 vanishes at u(r) and is ≤ 4Ωxρ_t on the discs used, only the terms with j ≥ 1 contribute to the difference, and
     |ã_ξ(r)| ≤ 13Π^*(r)/|y(r)|,   |ã_ξ(r)−ã_0(r)| ≤ C(Ωxρ_t)θΠ^*/|y|+e^{−n_3/3}Π^*/|y| ≤ CNΩx(r)Π^*(r)/|y(r)|²+Λ^{−20}Π^*(r)/|y(r)|.            (7.f)

> **Lemma 30.** Let |ξ| ≤ Ω, r ∈ [0,r_2] outside the exit phases.
> (a) If r ∉ 𝒮^+, then w^{1/2}𝓟_ξ(r) = w^{1/2}χ_1(r)E_♯(r)a[Πp_ξ](r)+negligible.  (b) If r ∈ 𝒮^+, then w^{1/2}𝓟_ξ(r) = −w^{1/2}∫_r^{r+τ_A}χ_1E_ξdv+negligible.
> (c) If J(r) ≤ Ψ−5d/2, then w^{1/2}V_ξ(r) and w^{1/2}V̇_ξ(r) are negligible.

*Proof.* (b) follows from w(r)^{1/2} ≤ Λ³e^{−(v−r)/2}w(v)^{1/2} and 6.2(b), as τ_A > d. (a) Let r_s be the first point of 𝒮 after r, and β' = r_s−τ_A/2; if there is no such point before t(r), let β' = t(r). As r ∉ 𝒮^+, r_s > r+τ_A. The contribution of the times v ≥ β' > r to 𝓟_ξ(r) is negligible as in (b). At all points of [r,β'] with χ_1 ≠ 0 we have |y| > Y_0/16,
because they are not in 𝒮; so 7.2 can be used there, and E_ξ = (E_♯a[Πp_ξ])'−E_♯ȧ_{N−1}, and
     −∫_r^{β'}χ_1E_ξdv = χ_1(r)E_♯a[Πp_ξ](r)−χ_1(β')E_♯a[Πp_ξ](β')+∫_r^{β'}(χ_1'E_♯a[Πp_ξ]+χ_1E_♯ȧ_{N−1})dv.
The second term is negligible because of the factor e^{−(β'−r)/2} (or because χ_1(t(r)) = 0), the term with χ_1' by 6.2(a) (applied on I(v), where J changes by ≤ 1), and the last one by (7.e), since θ^N ≤ e^{−d}. (c) w^{1/2}V̇_ξ is negligible by 6.2(a), and so is w^{1/2}χ_1E_ξ, since x ≥ 1/(5Λ) on the support of χ_1; by (7.b) it remains to consider 𝓟_ξ(r). If r ∉ 𝒮^+, use (a) and 6.2(a). Let r ∈ 𝒮^+. If v ∈ [r,r+τ_A] and J(v) ≥ Ψ−2d, then by (sl) |Re y(v)−1| ≤ δ_A, and |ẏ| ≤ ε_AY_0/4 on [r,v];
so d/2 ≤ |J(v)−J(r)| ≤ δ_A(v−r)+ε_AY_0(v−r)², hence v−r ≥ 20d, and the contribution of these v to 𝓟_ξ(r) is negligible. The contribution of the other v is negligible by 6.2(a). ∎

## 8. The average over frequencies
**8.1. Fourier series.** Let J(r_c) ≥ Ψ−4d, z_c = γ(r_c) (chosen in 9.2), and let ψ_0 be a real smooth function of u with support in the disc |u−(z_c−s)| ≤ ϖ/2 and |∂^jψ_0| ≤ C_jϖ^{−j} for all j ≥ 0. Let Q_W be the square with the centre u_0 and the side 4W; by 6.2(b) it contains this disc and all points u(r) with J(r) ≥ Ψ−4d. Put
     𝒟 = {ξ ∈ (π/(4W))ℤ[i] : |ξ| ≤ Ω},   ψ^(ξ) = (4W)^{−2}∫_{Q_W}ψ_0(v)e^{−2iIm(ξ(v−u_0))}dA(v),   ψ(v) = Σ_{ξ∈𝒟}ψ^(ξ)e^{2iIm(ξ(v−u_0))}.
The functions e^{2iIm(ξ(v−u_0))}, ξ ∈ (π/(4W))ℤ[i], are the characters of the torus ℂ/4Wℤ[i]. As |ψ^(ξ)| ≤ C_jϖ²W^{−2}(ϖ|ξ|)^{−j} and Ω = ϖ^{−2}, we get (with j large, depending on C_5')
     |ψ−ψ_0|+|∇(ψ−ψ_0)| ≤ Λ^{−20} on Q_W,    C_ψ := Σ_{ξ∈𝒟}|ψ^(ξ)|(1+|ξ|) ≤ ϖ^{−2}.                               (8.1)

**8.2. The averaged form.** On the support of χ_2 let E = E_♯Π, e = e^{r}E/conj(X), 𝔞 = |e| = w^{1/2}|E|, and for functions A_ξ, B_ξ put ⟨conj(A)B⟩ = Σ_{ξ∈𝒟}ψ^(ξ)conj(A_{−ξ})B_ξ. *Then*
     Σ_{ξ∈𝒟}ψ^(ξ)𝔔(h_{−ξ},h_ξ) = ∫χ_2[ψ(u)Im(conj(e)e')−½∂_{iX}ψ(u)|e|²]dr + 𝓔 + 𝓡,                              (8.2)
     𝓔 = ∫χ_2w{4c_I⟨conj(𝓟)𝓟⟩+(2/i)[(1−conj c)⟨conj(𝓟)E⟩−(1−c)⟨conj(E)𝓟⟩]}dr,   |𝓡| ≤ 𝔄²e^{−d/10}+Λ^{−19}∫χ_2(|e||e'|+|e|²)dr.
*Proof.* By 6.2(c), 7.1 and Lemma 30(c) we may insert the factor χ_2 into (4.3) for h_{−ξ}, h_ξ, up to a negligible number. On its support put e_ξ = e^{r}E_ξ/conj(X), v_ξ = e^{r}V_ξ/conj(X), g_ξ = (v_ξ−e_ξ)/2. Since (1/conj X)' = −(1−c)/conj X, V̇_ξ = Ė_ξ+2E_ξ, we have v_ξ' = cv_ξ+e^{r}V̇_ξ/conj X, g_ξ' = cg_ξ+e_ξ,
and the integrand of (4.3) is (1/2i)[conj(v_{−ξ})v_ξ'−v_ξconj(v_{−ξ}')]. For any two triples (v_j,e_j,g_j), v_j = e_j+2g_j, g_j' = cg_j+e_j, one checks
     (1/2i)[conj(v_1)v_2'−v_2conj(v_1')] = (1/2i)[conj(e_1)e_2'−e_2conj(e_1')]+4c_Iconj(g_1)g_2+(2/i)[(1−conj c)conj(g_1)e_2−(1−c)g_2conj(e_1)]+(1/i)[conj(g_1)e_2−g_2conj(e_1)]'.       (8.3)
The last term, multiplied by χ_2 and integrated by parts, is negligible, because e_ξ, g_ξ are negligible where χ_2' ≠ 0 (Lemma 30(c)). By (7.b) g_ξ = e^{r}𝓟_ξ/conj X−½(1−χ_1)e_ξ+negligible on the support of χ_2; the second term is negligible by 6.2(a), because J ≤ Ψ−2d where χ_1 < 1, and x ≥ 1/(5Λ) on the support of χ_2. This gives 𝓔. In the first term e_ξ = p_ξ(u)e, so by (6.2) it is
e^{2iIm(ξ(u−u_0))}[Im(conj(e)e')−iRe(ξX)|e|²] up to O(e^{−n_3/2})(|e||e'|+Ωx|e|²). As ∂_{iX}e^{2iIm(ξ(u−u_0))} = 2iRe(ξX)e^{2iIm(ξ(u−u_0))}, summation over ξ gives the first integral in (8.2). ∎

(The sum is a real number, because 𝔔(h_2,h_1) = conj 𝔔(h_1,h_2) and ψ^(−ξ) = conj ψ^(ξ).) By (8.2) the average localizes the main term *in physical space*: for ψ ≈ 0 outside a small disc only the visit of γ to this disc counts, no matter how many other near-maximal pieces γ has. If ψ = 0 on γ, the main term is −½∫∂_{iX}ψ|e|²dr, and it has a sign *for every choice of Π*.

## 9. End of the proof of Proposition 25
**9.1. Π is a slowly varying amplitude.** For r in the support of χ_2 let τ(r) = τ_J(r), I(r) as in (7.c), if r is fast, and τ(r) = τ_S := 1/δ_A = 1/(10(ε_AY_0d)^{1/2}) < τ_A, I(r) = [r−τ_S,r+τ_S], if r ∈ 𝒮^+. In the second case J changes on I(r) by ≤ 2, because |Re y(r)−1| ≤ δ_A and |ẏ| ≤ ε_AY_0/4; u(I(r)) is an almost straight arc, and (7.d) holds with τ_S. Let Π^*(r) = max_{I(r)}|Π(u(·))| and 𝔞_♯ = w^{1/2}|E_♯|, so 𝔞 = 𝔞_♯|Π|.
From (7.d) and Cauchy's estimate |Π'| ≤ Cn_2²Π^*(r)/(x(r)τ(r)) on u(I(r)). Hence, with Π̇ = (d/dr)Π(u(r)),
     |Π̇(r)| ≤ Cn_2²Π^*(r)/τ(r),    Π^*(r)² ≤ (Cn_2²/τ(r))∫_{I(r)}|Π(u(v))|²dv.                                      (9.1)
As 𝔞_♯, x, |y| change on I(r) at most by constant factors, it follows by Fubini's theorem that for every measurable set 𝒰 of times and all functions Φ, Φ_1 ≥ 0 with Φ(r) ≤ 2Φ(v)+Φ_1(v) for r ∈ 𝒰, v ∈ I(r)
     ∫_𝒰χ_2𝔞_♯²Π^{*2}Φdr ≤ Cn_2²∫_{{J≥Ψ−4d}}𝔞²(Φ+Φ_1)dr.                                                        (9.2)
Moreover 1/τ(r) ≤ K^{500}Y_0^{−1/2}|y(r)| in both cases (|y| ≥ ½, δ_A ≤ Y_0^{−3}), and x(r)τ(r) ≤ Λ^{−2/5}.

**9.2. The cell.** Let μ(B) = ∫1{J(r) ≥ Ψ−4d, γ(r) ∈ B}x𝔞²dr and μ_tot = μ(ℂ). By 6.2(b) the points γ(r) with J(r) ≥ Ψ−4d are covered by n_c ≤ K^{1250} discs of radius ϖ/8, and each of these discs that contains such a point γ(r) is contained in D(γ(r),ϖ/4). So we can fix r_c with J(r_c) ≥ Ψ−4d and
     μ_c := μ(D(z_c,ϖ/4)) ≥ μ_tot/n_c,  z_c = γ(r_c).
From (9.1) for the arc σ_0 (length of the time interval K^{−3}Λ^{−1} instead of τ) we get μ_tot ≥ Λ^{−20}𝔄²; so 𝔄²e^{−d/10} ≤ e^{−d/11}μ_tot. Since 1/(5Λ) ≤ x and |y| ≤ 2Λx, ∫𝔞²dr ≤ 5Λμ_tot and ∫|y|𝔞²dr ≤ 2Λμ_tot (integrals over {J ≥ Ψ−4d}). By (9.1), (9.2) 𝓡 in (8.2) is ≤ Λ^{−15}μ_tot.

**9.3. The error 𝓔.** *There is an absolute constant C_8, which does not depend on C_1',…,C_6' or on the order j in 8.1, with*
     |𝓔| ≤ K^{C_8}{ ∫_{{J≥Ψ−4d}}𝔞²|ψ(u)|(1_{{|y|≥Y_0/25}}/|y|+ε_A1_{{|y|≤Y_0/12}})dr+(Y_0^{−1}+ε_A)μ_tot }.                          (9.3)
*Fast times, r ∉ 𝒮^+.* By Lemma 30(a) and (7.f), up to negligible terms, w⟨conj(𝓟)E⟩ = χ_1𝔞_♯²Π·Σψ^(ξ)e^{2iIm(ξ(u−u_0))}conj(ã_{−ξ}), and replacing ã_{−ξ} by ã_0 we get w|⟨conj(𝓟)E⟩| ≤ 𝔞_♯²Π^{*2}[13|ψ(u)|/|y|+C_ψ(CNΩx/|y|²+Λ^{−20})]. The same bound holds for the other two brackets. Here |1−c|, |c_I| ≤ 3K².
Use (9.2), where 𝒰 is the set of the fast times, Φ = 1_{{|y|≥Y_0/25}}|ψ(u)|/|y| and Φ_1 = 1_{{|y|≥Y_0/25}}CC_ψx|y|^{−3/2}: for fast r and v ∈ I(r) we have |y(v)| ≥ Y_0/17, |ψ(u(r))| ≤ |ψ(u(v))|+2C_ψ|u(r)−u(v)|, and |u(r)−u(v)|/|y| ≤ 2xτ_J/|y| ≤ x|y|^{−3/2}; and |y| ≥ Y_0/16.
*Slow times, r ∈ 𝒮^+.* Now |1−c|, |c_I| ≤ 2ε_A. By Lemma 30(b) w⟨conj(𝓟)E⟩ = −w∫_r^{r+τ_A}χ_1conj(E(v))E(r)Σψ^(ξ)e^{2iIm(ξ(u(r)−u_0))}conj(e^{−ξ(u(v)−u(r))})dv up to negligible terms and relative errors e^{−n_3/2}. As |ξ||u(v)−u(r)| ≤ 2Ωxτ_A ≤ ΩL_1 < 1, the sum is ψ(u(r))+O(C_ψx(r)(v−r)).
By (7.3) w(r)^{1/2} ≤ e^{−(v−r)/2}w(v)^{1/2} on this window. So w|⟨conj(𝓟)E⟩| ≤ 𝔞(r)∫_0^{τ_A}e^{−q/2}χ_1𝔞(r+q)[|ψ(u(r))|+CC_ψx(r)q+Λ^{−19}]dq, and similarly for the other brackets. Use 2𝔞(r)𝔞(r+q) ≤ 𝔞(r)²+𝔞(r+q)², |ψ(u(r))| ≤ |ψ(u(r+q))|+4C_ψx(r)q, x(r) ≤ 2x(r+q), and integrate over r. ∎

**9.4. Case (I) of Lemma 29.** Let χ_c be a smooth function of u, 0 ≤ χ_c ≤ 1, χ_c = 1 for |u−(z_c−s)| ≤ ϖ/4, χ_c = 0 for |u−(z_c−s)| ≥ ϖ/2, |∂^jχ_c| ≤ C_jϖ^{−j}. We take ψ_0 = −σχ_c. Integrals without limits are over {J ≥ Ψ−4d}; replacing χ_2 by 1 there changes them by ≤ e^{−d/11}μ_tot. Put
     Q_c = ∫χ_c(u)|y|𝔞²dr ≥ Λμ_c ≥ Λμ_tot/n_c.
As e' = e^{r}Ė/conj X+ce and Ė = (y_♯−2)E+E_♯Π̇, Im(conj(e)e') = 𝔞²(Im y_♯+c_I)+𝔞_♯²Im(conj(Π)Π̇). If χ_c(u(r)) ≠ 0, then r ∈ 𝒩_c, so σ(Im y_♯+c_I) ≥ φ_1|y|/20 (at the fast times |c_I| ≤ 2K² ≤ φ_1Y_0/10³, at the slow ones |c_I| ≤ 2ε_A). Therefore
     −∫χ_2ψIm(conj(e)e')dr ≥ (φ_1/20)Q_c−∫χ_2χ_c𝔞_♯²|Π||Π̇|dr−Λ^{−15}μ_tot.
By (9.1) and 1/τ ≤ K^{500}Y_0^{−1/2}|y|, |Π||Π̇| ≤ K^{C}Y_0^{−1/2}|y|Π^{*2}. As χ_c(u(r)) ≤ χ_c(u(v))+(C/ϖ)Λ^{−2/5} for v ∈ I(r), (9.2) with Φ = χ_c(u)|y|, Φ_1 = (C/ϖ)Λ^{−2/5}|y| and all times gives ∫χ_2χ_c𝔞_♯²|Π||Π̇|dr ≤ K^{C}Y_0^{−1/2}(Q_c+ϖ^{−1}Λ^{−2/5}·2Λμ_tot) ≤ K^{C}Y_0^{−1/2}Q_c. Next |½∫χ_2∂_{iX}ψ|e|²dr| ≤ (C/ϖ)μ_tot ≤ (Cn_c/(ϖΛ))Q_c.
Finally, in (9.3) |ψ| ≤ χ_c+Λ^{−20}, 1/|y| ≤ 625|y|/Y_0² if |y| ≥ Y_0/25, and 1 ≤ 2|y|; so |𝓔| ≤ K^{C}(Y_0^{−1}+ε_A)(Q_c+μ_tot). Altogether the number −(8.2) is ≥ (φ_1/20−K^{C}Y_0^{−1/2}−…)Q_c ≥ (φ_1/40)Q_c ≥ μ_tot.

**9.5. Case (II) of Lemma 29.** Let e_b = ie_a, the unit eigenvector field of DX for the eigenvalue λ = 1+|F| ≥ 1.9 in D(z_c,ω), δ(z) = ⟨X(z),e_b(z)⟩, and ψ_0 = δχ_c. The proof of Lemma 7 shows that for every point w of the curve f'/f−conj w is analytic and ≤ CK in the disc of radius 2/K about w; so by Cauchy's estimates |D^jX| ≤ C_jK^{j+1} for all j ≥ 1 in D(z_c,1/K). In D(z_c,K^{−4}) the function F = (f'/f)' has a modulus ≥ 0.9 and an oscillation ≤ ½, and e_a = ±(conj F/|F|)^{1/2}; so |D^je_a| ≤ C_jK^{4j}. Hence |δ| ≤ 1, |D^jδ| ≤ C_jK^{4j+2} for j ≥ 1, and ψ_0 is admissible in 8.1. At r ∈ 𝒩_c write X = x(cos β·e_a+sin β·e_b); by Lemma 29 |sin β| ≤ |c_I| ≤ CK³x+Λ^{−19}, and x ≤ 2/Λ, because |y| ≤ 2. Hence at the points u(r), r ∈ 𝒩_c,
     |δ| ≤ K^{4}x/Λ,    ∂_{iX}δ = ⟨DX(iX),e_b⟩+⟨X,∂_{iX}e_b⟩ = λx cos β+O(K³x²) ≥ 1.8x.
*Main term.* −½∫χ_2∂_{iX}ψ|e|²dr ≤ −0.9∫χ_2χ_cx𝔞²dr+C∫|δ|(x/ϖ)χ_{𝒩_c}𝔞²dr+Λ^{−20}μ_tot ≤ −0.9μ_c+Λ^{−1/2}μ_tot. *The term with ψ.* |ψ| ≤ |δ|χ_c+Λ^{−20}, |y| ≤ 2 on 𝒩_c, and |Π||Π̇| ≤ K^{C}|y|Π^{*2}; so by (9.2) with Φ = x
     |∫χ_2ψIm(conj(e)e')dr| ≤ (K^{4}/Λ)∫χ_2χ_{𝒩_c}x(K³𝔞²+𝔞_♯²|Π||Π̇|)dr+Λ^{−15}μ_tot ≤ Λ^{−1/2}μ_tot.
*The error 𝓔.* All r ∈ 𝒩_c have |y| ≤ 2; so in (9.3) |ψ| ≤ Λ^{−20} at the times with |y| ≥ Y_0/25, and |ψ| ≤ K^{4}x/Λ+Λ^{−20} at the others. Hence |𝓔| ≤ K^{C}(Y_0^{−1}+ε_A)μ_tot. Altogether the number (8.2) is ≤ −0.9μ_tot/n_c+K^{C}(Y_0^{−1}+ε_A+Λ^{−1/2})μ_tot ≤ −μ_tot/(2n_c), because n_c ≤ K^{1250}.

**9.6. Conclusion.** In both cases |Σ_{ξ∈𝒟}ψ^(ξ)𝔔(h_{−ξ},h_ξ)| ≥ μ_tot/(2n_c) ≥ Λ^{−21}𝔄² ≥ e^{−3Λ}. As Σ|ψ^(ξ)| ≤ ϖ^{−2}, there is a ξ ∈ 𝒟 with |𝔔(h_{−ξ},h_ξ)| ≥ e^{−4Λ}. The polynomials Πp_{±ξ} have degrees ≤ 2n_2 ≤ Λ and coefficients ≤ (n_2+1)e^{2Ω(1+|u_0|)} ≤ e^{Λ²}, and V_{h_{±ξ}}(t_i) = 0 for 1 ≤ i ≤ k+2. By 4.1 this proves Proposition 25, and with it Theorem 4. ∎

*Remark (what is different from 7.8).* In 7.8 one frequency ζ has one near-maximal place, and the signs of Im y at the places of different ζ had to be discussed. Here all near-maximal places of one ζ are allowed; the average selects one of them, and the free polynomial Π (which is not under control, because it is determined by the k+2 side conditions) does not matter,
since in both cases the selected main term has a sign for every Π.

## 10. Proof of Corollary 7
By stationarity let z = 0; a_0 is the zero whose basin contains 0. Let R be large, M = R^{κ} with κ := 1/(C_4+3), K = C_1M², and T = R²/(64M). Then M^{C_4} ≤ T ≤ e^{M}. As in the proof of Corollary 5, with β = 1/8 in [NSV], Theorem 4.3: outside an event of outer probability ≤ C exp(−cRM^{3/2}) = C exp(−cR^{1+3κ/2})
 (1) no gradient curve joins ∂Q(0,ϱ') with ∂Q(0,2ϱ') for ϱ' = R², 2R², 4R², 8R²;  (2) U ≤ M in D(0,R³);  (3) every curve in D(0,R³) of diameter ≥ R/8 contains a point with U ≥ −M.
(For (3): probability ≤ exp(−c(β)RM^{3/2}), allowed since log²R ≤ M ≤ R².) Let D_0 ≥ R. As in the proof of Corollary 5 there are a saddle s ∈ Q(0,4R²), a descending separatrix γ of s that ends at a zero e with |s−e| ≥ R/2, and γ ⊂ D(0,R³). Let the clock of γ be at K^{−5}, γ_0 = γ(0), so |γ_0−e| ≥ 3R/8. Let q' = γ(t') be the first point of γ
after γ_0 with U(q') ≤ −M; it exists, because U → −∞ at e. After q' we have U < −M on γ, so by (3), applied to the pieces of γ from a point after q' to e, and by passing to the limit, |q'−e| ≤ R/8, and |γ_0−q'| ≥ R/4; in particular t' > 0 and U(q') = −M. By Cauchy–Schwarz and (2) R/4 ≤ (2Mt')^{1/2}, so t' ≥ R²/(32M) = 2T. Hence U(γ(T)) ≥ −M. Moreover |γ(T)−γ_0| ≤ (2MT)^{1/2} = R/√32 < 0.18R, so
|γ(T)−q'| ≥ 0.07R, and diam γ([T,τ(γ))) ≥ 1/2. So the event of Theorem 4 occurs for the saddle s. This event is invariant under the translations f ↦ f_w; so by Theorem 4, applied in ≤ CR⁴ unit discs that cover Q(0,4R²), the outer probability is
     ≤ CR⁴exp(−T/M^{C_4}) ≤ C exp(−R^{2−κ(C_4+1)}/100) = C exp(−R^{1+2κ}/100),
since 2−κ(C_4+1) = 1+2κ. Together P{D_0 ≥ R} ≤ C exp(−cR^{1+3κ/2}) ≤ C' exp(−R^{1+κ}). So Corollary 7 holds with c_5 = κ. ∎

## 11. A lower bound with the exponent 8/5
> **Theorem 5.** There is an absolute constant C with P{D_z ≥ R} ≥ exp(−CR^{8/5}) for all z ∈ ℂ and R ≥ 1.

[AT] = the project's paper `paper/allocation-tails/main.tex`. Its Section 5 builds a tree of N forks and gives P{D_z ≥ R} ≥ exp(−CR^{14/5}). We need one fork only, but at the end of a long and gentle crest, and only one parameter has to be tuned. We use the notation of [AT], Section 5: r = 2^{−1/10}, g_0 = G, g_1 = G/r, g_2 = G/r², Φ_1, the function P_λ,
the constants λ_0, X_1, Y_1, X_2, η_0, C_2 of Lemmas 5.3 and 5.7, the box 𝔅 = [−X_1,X_2]×[−Y_1,Y_1], the operators 𝒯_{w,τ}, |g|_♭(z) = |g(z)|e^{−|z|²/2}. We write S = g_1. Ascending curves are the solutions of ż = ∇U(z). First X_1, Y_1, then X_2, η_0, C_4 of Lemma 5.3, then G, then ℓ_0 ≥ 3S, then K_0 ≥ 100S are fixed, each large in terms of the preceding constants
(X_1 is chosen after λ_0 and C_2, where C_2 is the constant of Lemma 5.7, enlarged if necessary). C, c > 0 depend only on them; C_2, C_3 are absolute, and C_S, c_S > 0 depend only on S; these four do not depend on K_0. Let R be large. (For 1 ≤ R ≤ R_0 we have P{D_z ≥ R} ≥ P{D_z ≥ R_0} ≥ exp(−CR_0^{8/5}); so it is enough to enlarge C.)

**11.1. The function.** Let g = R^{−3/5}, ℓ = R+2S, p = ℓ−S, L = ℓ+S, I = [S−3g_2,ℓ+S], K_1 = 100S log R. Let φ : I → ℝ, φ(0) = 0, with φ' = S on [S−3g_2,K_1] and on [ℓ−K_0,ℓ+S], φ' = g on [K_1+2S,ℓ−K_0−2S], and φ' linear on the two intervals of length 2S in between. So g ≤ φ' ≤ S, |φ''| ≤ ½,
and D := φ(ℓ) ≤ gR+C log R ≤ 2R^{2/5}. (The steep beginning brings the curves very close to the axis before the gentle part.) Let 𝓔_0(ζ) = e^{ζ²/2+g_0ζ}[Φ_1(ℓ_0−ζ)−Φ_1(−3g_1−ζ)], as in (5.7) of [AT], and
     E(ζ) = (2π)^{−1/2}∫_Iexp(−½(v−ζ)²+φ(v))dv,   A(ζ) = e^{−D}(ζ/p)e^{ζ²/2}E(ζ),   q = e^{S²/2−Sℓ},
     B_± = q·exp(Sℓ+3S²∓2iSg_0)𝒯_{L,±i}𝓔_0,   F_λ = A+e^{λ}B_++e^{−λ}B_-,  |λ| ≤ λ_0.
B_± are two side crests of bounded length that start near the point L and go up and down; by (5.8) of [AT] |B_±|_♭ ≤ C exp(−¼dist²) with the distance from their cores L±i[−3S,ℓ_0]. As 𝒯_{L,±i} = 𝒯_{L,1}𝒯_{0,±i} and the factor in B_± is exp(7S²/2∓2iSg_0), the norms of B_± and their scalar product do not depend on R.
*Symmetry.* A(z) = conj A(conj z) and B_-(z) = conj B_+(conj z). So ‖B_+‖ = ‖B_-‖, Re⟨A,B_+−B_-⟩ = 0, and Re⟨B_±,B_+−B_-⟩ = ±½m_0² with m_0 = ‖B_+−B_-‖; m_0 > 0, because |B_+|_♭ ≠ |B_-|_♭.                              (11.0)
*The function E.* Where φ is linear in a neighbourhood of the size K_0/2−2S, E is explicit: for |Im ζ| ≤ 2, up to relative errors e^{−K_0²/9},
     E = e^{Sζ+S²/2}(1−Φ_1(−3g_2−ζ)) for |Re ζ| ≤ K_1/2+1,   E = e^{Sζ+S²/2+D−Sℓ}Φ_1(ℓ−ζ) for |Re ζ−ℓ| ≤ K_0/2+2S.                (11.1)
For real x let W(v) = exp(−½(v−x)²+φ(v)) and let 𝔪_x be the probability measure on I with the density W/∫W. As −(log W)'' ≥ ½, it is strongly log-concave: its variance is ≤ 2 (Brascamp–Lieb), and its centred exponential moments of order ≤ ½ are bounded by absolute constants. With e := E'/E we get
     e'(x) = Var(𝔪_x)−1 ∈ [−1,1],   |E(x+iy)| ≥ ½E(x) for |y| ≤ ½,   |e'|, |e''|, |e'''| ≤ C_3 for |Im ζ| ≤ ⅛.                       (11.2)
(For the second relation: |E(x+iy)/E(x)| = e^{y²/2}|∫e^{iyv}d𝔪_x| ≥ 1−y².) Moreover, with c_S = (S/8)e^{−S²/2},
     e(x) ≥ g for x ≤ p,   e(x) ≥ g+c_Sexp(−½(ℓ−K_0+1−x)²) for 0 ≤ x ≤ ℓ−K_0,   e(x) ≥ S/3 for ℓ−K_0 ≤ x ≤ p and for 0 ≤ x ≤ K_1/2,   e ≤ 2S on [0,p].       (11.3)
*Proof of (11.3).* Integration by parts gives (2π)^{1/2}E'(x) = ∫(v−x)W = ∫φ'W−W(ℓ+S)+W(S−3g_2). For x ≤ p W decreases on [ℓ,ℓ+S]; so W(ℓ+S) ≤ S^{−1}∫_ℓ^{ℓ+S}W ≤ ∫_ℓ^{ℓ+S}(φ'−g)W, and e(x) ≥ g. (i) If 0 ≤ x ≤ ℓ−K_0, the same argument gives
e(x)−g ≥ (S−g)∫_{ℓ−K_0}^{ℓ−K_0+1}W/∫W. Here ∫_{ℓ−K_0}^{ℓ−K_0+1}W ≥ exp(φ(ℓ−K_0)−½(ℓ−K_0+1−x)²), and φ(v) ≤ φ(x)+S(v−x)^+ gives ∫W ≤ 4e^{S²/2}e^{φ(x)} ≤ 4e^{S²/2}e^{φ(ℓ−K_0)}. (ii) If ℓ−K_0 ≤ x ≤ p, then φ(v) = φ(x)+S(v−x) on [x,x+2S] ⊂ I and φ ≤ φ(x) to the left of x;
so 𝔪_x{v < x} ≤ e^{−S²/2}, and e(x) ≥ S(1−e^{−S²/2})−1/S ≥ S/3. (iii) For 0 ≤ x ≤ K_1/2 use (11.1). (iv) For 0 ≤ x ≤ p W increases on [S−3g_2,0], so W(S−3g_2) ≤ ∫W and e(x) ≤ S+1. ∎

**11.2. Local descriptions.** Let ζ = x+iy. The potential of A is const+log|ζ|+log|E(ζ)|−y².
 (a) *Root.* F_λ = q_0e^{ζ²/2}(ωe^{ω}+η̂_0(ω)), ω = Sζ, |η̂_0| ≤ 1/G for |ω| ≤ 4X_1+1, with |q_0| ≥ ce^{−D}/R.
 (b) *Fork.* F_λ = q_1e^{ζ²/2}(P_λ(ω)+η̂(ω)), ζ = p+ω/S, |η̂| ≤ η_0/2 in the 1-neighbourhood of 𝔅, with q_1 = e^{−S²/2}, so |q_1e^{ζ²/2}|_♭ ≥ c there.
 (c) *Crest.* Let 𝒞 = {X_1/S ≤ x ≤ p−X_1/S, |y| ≤ 4/S} and ϱ = p−x. In the 1/(2S)-neighbourhood of 𝒞 F_λ = A(1+h) with |h| ≤ C_3e^{5S²/2}(p/x)e^{−Sϱ−ϱ²/2}, and |h| ≤ C_2e^{−Sϱ/2} if ϱ ≤ K_0/2; and |A|_♭ ≥ ce^{−D}/R there.
*Proof.* (b) Put ζ = p+s, ω = Ss, |ω| ≤ X_1+X_2+Y_1+2. By (11.1), by the definition of 𝒯_{L,±i} and by the computation in Lemma 5.4 of [AT]
     A = q_1e^{ζ²/2}e^{ω}(1+s/p)Φ_1(S−s)(1+O(e^{−K_0²/9})),   B_± = q_1e^{ζ²/2}e^{(4∓ir)ω−ω²/S²}β_±,   β_± = Φ_1(ℓ_0−w_±)−Φ_1(−3S−w_±),  w_± = ±i(2S−s).
As |s| ≤ 1, (2.5) of [AT] gives |1−Φ_1(S−s)| ≤ e^{−S²/3} and |1−β_±| ≤ 2exp(½(2S+1)²−½(3S−1)²) ≤ e^{−S²}. So |η̂| ≤ C(X_1,X_2,Y_1)(S^{−2}+R^{−1}) ≤ η_0/2, if G is large.
(a) By (11.1) A = q_0e^{ζ²/2}ωe^{ω}(1−Φ_1(−3g_2−ζ))(1+O(e^{−K_0²/9})), q_0 = e^{S²/2−D}/(Sp), and |Φ_1(−3g_2−ζ)| ≤ e^{−S²} for |ζ| ≤ 1; moreover |B_±|_♭ ≤ Ce^{−R²/3} there, which is much smaller than |q_0e^{ζ²/2}|_♭.
(c) We have |y| ≤ 5/S. The coordinates of the children are ±(y+i(2S+ϱ)); so by (5.8) of [AT] |B_±|_♭ ≤ C_3e^{7S²/2}exp(−½(ϱ+2S)²). Moreover |A|_♭ ≥ c'(x/p)e^{φ(x)−D} with an absolute constant c' > 0, by (11.2) and because φ increases, and D−φ(x) ≤ S(ϱ+S), because φ' ≤ S. The quotient is ≤ C_3(p/x)exp(7S²/2+S(ϱ+S)−½(ϱ+2S)²),
which is the first bound. For ϱ ≤ K_0/2 A has by (11.1) the form that is used in part (4), case (II), of the proof of Lemma 5.7(a) of [AT]; this gives the second one. ∎

**11.3. Small perturbations.** Let ε = e^{−D}R^{−6}, let 𝒮 be the closed R^{1/5}-neighbourhood of [0,L], and let 𝒦 be the set of the entire functions δ with |δ|_♭ ≤ ε on 𝒮 and |δ|_♭(z) ≤ R(1+|z|) for all z. *From now on f = F_λ+δ, δ ∈ 𝒦, |λ| ≤ λ_0.* Then (a), (b), (c) hold for f with |η̂_0| ≤ 2/G, |η̂| ≤ (2/3)η_0, and with h' in place of h, |h'−h| ≤ CR^{−5}.

> **Lemma 31.** (i) f has exactly one zero a in |ζ| ≤ 4X_1/S; |a| ≤ 1/(20S), and the point 1/(10S) belongs to B(a). For |θ| ≤ 0.9π let γ_θ be the ascending curve of U_f that starts at a in the direction e^{iθ}. It reaches the line x = X_1/S at a height |y| ≤ 3/S after a time ≤ C.
> (ii) From there γ_θ stays in {x ≥ X_1/S, |y| ≤ 4/S} until it reaches the line x = p−X_1/S. On this way x increases. It arrives there after a total time ≤ T_0 := 3R^{8/5}, with S|y| ≤ λ_0/8.

*Proof.* (i) is Lemma 5.10 of [AT]. (ii) On 𝒞 we have U_f = const+log|ζ|+log|E(ζ)|−y²+log|1+h'|. Let err(x) be the maximum of |∇log|1+h'|| on the vertical segment of 𝒞 at x. By (11.2) and Taylor's formula, as e is real on the real axis,
     ẋ ≥ e(x)−C_3y²−err(x),    (d/dt)|y| ≤ −(2+e'(x))|y|+C_3|y|³+|y|/x²+err(x) ≤ −(¾−x^{−2})|y|+err(x)                          (11.4)
for |y| ≤ 4/S (upper right derivative). Cauchy's estimate in discs of the radius 1/(2S), where |h'| ≤ ½ because X_1 is large, gives err ≤ 8S·sup|h'|; so err(x) ≤ 16C_2Se^{−Sϱ/2}+CR^{−5} if ϱ ≤ K_0/2−1, and err(x) ≤ C_Se^{−(ϱ−1)²/2}+CR^{−5} for all ϱ ≥ X_1/S, C_S = CSe^{5S²/2} with an absolute C (the factor p/x is ≤ 2 for ϱ ≤ p/2 and is absorbed by e^{−Sϱ} for ϱ ≥ p/2).
*We have err(x) ≤ ¼e(x) on 𝒞.* For ϱ ≤ K_0−S, that is x ≥ ℓ−K_0, this follows from e ≥ S/3, because X_1 is large and K_0 ≥ 100S. For ϱ ≥ K_0−S we use (11.3) and (ϱ−1)²−(ϱ+S−K_0+1)² ≥ (K_0−S−2)(K_0−S) ≥ K_0²/2: err(x) ≤ (C_S/c_S)e^{−K_0²/4}(e(x)−g)+CR^{−5} ≤ ¼e(x), because C_S/c_S ≤ Ce^{3S²} with an absolute C, K_0²/4 ≥ 2500S², and R^{−5} ≪ g.
So ẋ ≥ ¾e(x)−C_3y².
*First part, X_1/S ≤ x ≤ K_1/2.* Here e ≥ S/3 and y² ≤ 16/S², so S/5 ≤ ẋ ≤ 3S. So x increases, ∫x^{−2}dt ≤ 5/X_1 ≤ 1/10, |y| ≤ 3.5/S, and the time spent is ≥ 16 log R. As err ≤ CR^{−5} here, |y| ≤ CR^{−5} at x = K_1/2.
*Second part, x ≥ K_1/2, ϱ ≥ K_0−S.* As long as x increases, |y(t)| ≤ CR^{−5}+2max_{ϱ'≥ϱ}err ≤ CR^{−5}+2C_Se^{−(ϱ−1)²/2}, by (11.4) and since the last bound is increasing in x. This is ≤ e^{−K_0²/4}, and it is ≤ ½e(x)+CR^{−5}; so C_3y² ≤ C_3e^{−K_0²/4}(e(x)+CR^{−5}) ≤ ¼e(x), and ẋ ≥ ½e(x) > 0. So x does increase.
*Third part, ϱ ≤ K_0−S.* Here e ≥ S/3, C_3y² ≤ 16C_3/S² ≤ ¼e, ẋ ≥ ½e ≥ S/8, and |y| ≤ e^{−K_0²/4}+(8/S)∫err dx ≤ e^{−K_0²/4}+(8/S)(32C_2e^{−X_1/2}+C_Se^{−K_0²/9}+CR^{−4}) ≤ λ_0/(8S), because X_1 is large in terms of λ_0, C_2, and K_0 ≥ 100S.
In all three parts ẋ ≥ ½e. So the total time is ≤ C+2∫_0^pdx/e(x) ≤ C+2(R+C)/g ≤ T_0. In particular the curve does not leave {|y| ≤ 4/S}. ∎

**11.4. Tuning one parameter.** Fix δ ∈ 𝒦 and let f = F_λ+δ. In the box ζ = p+ω/S, ω ∈ 𝔅, we apply Lemma 5.3 of [AT] to (b): f has a nondegenerate saddle s_λ in the box; its outer descending separatrix ends at a simple zero b_λ of f with |ω(b_λ)−x_b| ≤ 1/10, x_b > 0; its inner one leaves 𝔅 through the side Re ω = −X_1 at a height Im ω = ỹ(λ), and ỹ(λ_0) ≤ −λ_0/2, ỹ(−λ_0) ≥ λ_0/2.
*ỹ is Lipschitz.* Let |λ−λ'| ≤ c. In the 1-neighbourhood of 𝔅 F_{λ'}+δ = q_1e^{ζ²/2}(P_λ+η*), where η*−η̂_λ = (F_{λ'}−F_λ)/(q_1e^{ζ²/2}) = O(|λ−λ'|), and |η*| ≤ η_0. So by Lemma 5.3(c), for fixed λ, |ỹ(λ)−ỹ(λ')| ≤ C|λ−λ'|; for larger |λ−λ'| add up.
Let Y(θ,λ) = S·y be the height at which the curve γ_θ of f arrives at the side Re ω = −X_1 (Lemma 31); |Y| ≤ λ_0/8.

> **Lemma 32.** The set I(δ) of the λ ∈ [−λ_0,λ_0] for which the inner separatrix of s_λ ends at a contains an interval of the length exp(−C_9R^{8/5}).

*Proof.* Y is continuous in (θ,λ), and Y(0,λ)−ỹ(λ) is > 0 for λ = λ_0 and < 0 for λ = −λ_0. So Y(0,λ*) = ỹ(λ*) for some λ*, and |λ*| ≤ λ_0−c, because |Y| ≤ λ_0/8 and ỹ is Lipschitz. *Dependence on θ:* let t be the time of arrival. By [AT], Lemma 2.2(ii), det(∂_tγ_θ,∂_θγ_θ) = e^{−2t}; as in the proof of (5.17) there (Claim 1 in Proposition 5.12)
this gives ∂_θY = Se^{−2t}/ẋ, and on the side ẋ ≤ e(x)+1/x+C_3y²+err(x) ≤ (5/4)(S+1)+1 ≤ 2S, because e ≤ S+1 (proof of (11.3)) and err ≤ ¼e. So ∂_θY ≥ ½e^{−2T_0}.
*Dependence on λ:* along γ_0 the second derivatives of U_f are ≤ C after the start (near a use polar coordinates, as in Lemma 5.10 of [AT]), and |∂_λ∇U_f| ≤ C; so by Gronwall's lemma |∂_λY(0,λ)| ≤ e^{CT_0}. Hence for |λ−λ*| ≤ e^{−C_9'T_0} we have |Y(0,λ)−ỹ(λ)| ≤ ¼e^{−2T_0}, and there is a θ, |θ| ≤ 1, with Y(θ,λ) = ỹ(λ).
Then the inner separatrix of s_λ and γ_θ pass through the same point of the side; so they coincide, and the inner separatrix ends at a. ∎

For λ ∈ I(δ) the saddle s_λ has one descending separatrix that ends at a and one that ends at b_λ. As Re b_λ ≥ p = R+S and |a| ≤ 1/(20S), |b_λ−a| ≥ R. The point z_0 = 1/(10S) belongs to B(a). If f has the almost sure properties (E1)–(E3) of [AT], then B(a), B(b_λ) are neighbours, so D_{z_0} ≥ R.

**11.5. The probability.** *(1) P(𝒦) ≥ ½exp(−CR^{8/5}).* 𝒮 is covered by ≤ CR^{4/5} discs of the radius ϱ_1 = 2R^{1/5}, and ϱ_1² = 4R^{2/5} ≥ log(1/ε) = D+6 log R. In the proof of Lemma 2.1 of [AT] (for the function 0) the event {|f|_♭ ≤ ε on 𝒮} is shown to contain an intersection of countably many strips {|N_i| ≤ c_i}, where the N_i are real Gaussian variables (linear functionals of f)
with ∏P{|N_i| ≤ c_i} ≥ exp(−CR^{4/5}ϱ_1⁴) = exp(−CR^{8/5}). The event 𝒬 = {|f|_♭(z) ≤ R(1+|z|) for all z} is convex and symmetric, and P(𝒬) ≥ ½ for large R: for |z−w| ≤ 1, w ∈ ℤ², |f|_♭(z) ≤ Σ_k|ξ_k^{(w)}|/√k! =: X_w, and P{X_w > t} ≤ Ce^{−ct²}. By Šidák's inequality in the form
P(𝒬∩{|N| ≤ c}) ≥ P(𝒬)P{|N| ≤ c} for convex symmetric 𝒬, applied one strip after the other, and by passing to the limit, (1) follows.
*(2) Norms.* |A|_♭ ≤ C(1+|ζ|/R)e^{φ(x)−D−y²/2} for x ∈ [0,ℓ], with Gaussian decay outside, and D−φ(x) ≥ g(ℓ−x). So ‖F_λ‖² ≤ C/g = CR^{3/5} for |λ| ≤ λ_0. Moreover |F_λ|_♭(z) ≤ C exp(−cR^{2/5}−c·dist(z,[0,L])) outside 𝒮. For δ ∈ 𝒦 the Taylor coefficients satisfy |δ_k| ≤ CR(1+k)²
(with respect to z^k/√k!), and those of F_λ decay faster than every power; so ⟨δ,F_λ⟩ = Σδ_kconj((F_λ)_k) converges absolutely, it is equal to the integral, and
     |⟨δ,F_λ⟩| = |(1/π)∫δ conj(F_λ)e^{−|z|²}dA| ≤ CR²ε+CR⁴e^{−cR^{2/5}} ≤ 1.                                        (11.5)
*(3) Coordinates.* Let e_1 = (B_+−B_-)/m_0. By (11.0) 𝓂(λ) := Re⟨F_λ,e_1⟩ = m_0sinh λ. For the GEF f write f = υe_1+f_⊥, υ = Re⟨f,e_1⟩; υ is a real Gaussian variable of variance ½, independent of f_⊥. Put λ(υ) = arsinh(υ/m_0). If
     |υ| ≤ m_0sinh λ_0,  δ := f_⊥−(F_{λ(υ)})_⊥ ∈ 𝒦,  λ(υ) ∈ I(δ),
then f = F_{λ(υ)}+δ, and 11.4 applies: D_{z_0} ≥ R almost surely. For fixed υ we use the Cameron–Martin formula for f_⊥: for Borel sets 𝒬', with F = (F_{λ(υ)})_⊥, P{f_⊥−F ∈ 𝒬'} = E[1{f_⊥ ∈ 𝒬'}exp(−‖F‖²−2Re⟨f_⊥,F⟩)]. As Re⟨f_⊥,e_1⟩ = 0, Re⟨f_⊥,F⟩ = Re⟨f_⊥,F_{λ(υ)}⟩, and by (11.5)
the exponential is ≥ exp(−CR^{3/5}) if f_⊥ ∈ 𝒦. Therefore, by Fubini's theorem,
     P{D_{z_0} ≥ R} ≥ e^{−CR^{3/5}}E[1{f_⊥ ∈ 𝒦}·P_υ{|υ| ≤ m_0sinh λ_0, λ(υ) ∈ I(f_⊥)}] ≥ e^{−CR^{3/5}}·P{f_⊥ ∈ 𝒦}·c·exp(−C_9R^{8/5}),
because m_0 does not depend on R, the density of υ is ≥ c on [−m_0sinh λ_0,m_0sinh λ_0], and dυ/dλ = m_0cosh λ ≥ m_0. By Anderson's inequality P{f_⊥ ∈ 𝒦} ≥ P{f_⊥+υe_1 ∈ 𝒦} = P(𝒦), since 𝒦 is convex and symmetric. With (1) this proves Theorem 5 for z = z_0, and the law of D_z does not depend on z.
(Measurability: the set of the pairs (δ,λ) with λ ∈ I(δ) is relatively open for the locally uniform convergence of δ, because a separatrix that ends at a zero still does so after a small perturbation.) ∎

*Remark.* So exp(−CR^{8/5}) ≤ P{D_z ≥ R} ≤ C exp(−R^{1+c_5}). The cost has two parts: the depth D ≈ gR of the crest costs R·D^{3/2}, and the travel time R/g costs R/g, because λ has to be tuned with the precision e^{−CR/g}. For g = R^{−3/5} both are R^{8/5}. This is the balance of [NSV], Theorem 1.5 and Section 9.2, for the distance of a given point to its zero;
there the point has to lie on a thin strip, here the separatrix of a saddle has to. If (SB) of [A] holds, then by Corollary 5(a) of [A] and Theorem 5 the order of decay is exactly exp(−Θ(R^{8/5})).

## 12. Bearing on the question, and what stays open
1. *The farthest neighbour.* D_z is the model case of Question 12.4 with one saddle in place of N. Now exp(−CR^{8/5}) ≤ P{D_z ≥ R} ≤ C exp(−R^{1+c_5}), and the order exp(−Θ(R^{8/5})) follows from the exponential rate (SB) of [A] (Corollary 8). So the only gap for D_z is the rate in Theorem 4.
2. *What rate is needed.* In the proof of Theorem 4 every local constant K of f along γ enters with a large power (T/K^{60}, exp(Λ⁵) with Λ = K^{C_5'}). The proof of Corollary 7 with M = R^{2/5}, T = R^{8/5}/64 would give the exponent 8/5−ε' for every ε' > 0, if Theorem 4 were true with the following loss:
   *(natural scale)* for every ε > 0 there is a C such that for M ≥ C and M^{2+ε} ≤ T ≤ e^{M} the outer probability in Theorem 4 is at most C exp(−T/M^{ε}).
   The power 2 is natural: a region of the size O(1) in which the local constants of f are of the order M has a probability of the order exp(−cM²), up to logarithms, and test functions e^{ζu} that resolve the scale 1/M (the distance from the curve to the zeros of f) have the logarithm of the norm of the order M². We cannot prove this.
3. *Theorem 3 of [A] is a special case.* Given T, let M = T^{1/(2C_4)}. On the event 𝒢_* of Lemma 6 (whose complement has the outer probability ≤ Ce^{−cM}) a separatrix with diam γ([T,τ(γ))) ≥ 1 satisfies U(γ(T)) > −M, by (g2) and (g3). So Theorem 4 gives the bound C exp(−T^{1/2})+Ce^{−cM}. In this way Sections 5–9 are a second proof
   of the part "type A" of Proposition 20, which does not use Lemma 22 (Z1), (Z4) and the discussion of signs in Lemma 24.
4. *The number of neighbours.* Nothing new for N_z is proved. For one separatrix the first and the second variation cannot be small together, in a quantitative form that does not depend on the length of the curve. For N separatrices one needs a joint version; the averaging of Section 8 is local in space, so it can be applied to many separatrices at once. But here the loss in K is decisive:
   in a region that is drained by one trunk at the depth M, about √(Mr) separatrices per unit length of the trunk enter it before the time r, while the trunk costs M^{3/2} per unit length; so with a bounded price per separatrix M may be of the order √r at the time r, and an estimate that loses a power K^{C} with a large C gives nothing.

## 13. Literature
[NSV] = F. Nazarov, M. Sodin, A. Volberg, GAFA 17 (2007), 887–935, arXiv:math/0510654v3 (Theorems 1.3, 1.4, 1.5, 4.3, Lemma 4.1, Section 9.2). The Bernstein–Walsh inequality, the estimate cap ≥ diam/4 for continua and the Hölder-½ bound for their Green functions are classical (T. Ransford, *Potential Theory in the Complex Plane*, Cambridge 1995, Chapters 4 and 5).
Šidák's inequality for one strip and a convex symmetric set: Z. Šidák, J. Amer. Statist. Assoc. 62 (1967), 626–633. Variance bound for strongly log-concave measures: H. J. Brascamp, E. H. Lieb, J. Funct. Anal. 22 (1976), 366–389. Anderson's inequality: T. W. Anderson, Proc. Amer. Math. Soc. 6 (1955), 170–176.
Searches of 29 and 30 December 2026: see [A], Section 11; nothing on the tail of D_z was found. *Verdict:* Theorem 4, Corollary 7 and Theorem 5 NEW AS FAR AS WE CAN TELL.
*Credit:* the bounds for deep curves and for long gradient curves are from [NSV]; the argument "length² ≤ time × drop" is in [NSV], Section 8; the first variation is the Melnikov formula of `paper/gef-basins`; the balance that gives 8/5 is that of [NSV], Theorem 1.5 (distance of a given point to its zero), and the fork in Theorem 5 is the one of `paper/allocation-tails`, Section 5. New in Theorem 5 is only the long crest with a variable slope and the way in which one parameter is tuned.

## 14. Steps an auditor should attack hardest
1. Section 3: that regularity of f is needed only along γ and follows from U ≥ −M; the weaker (g4), and that all losses G^{c_*} are absorbed.
2. Lemma 26, (Z1'): the union over the dyadic scales, for a curve whose diameter is of the order MΛ.
3. Lemma 28 (one visit): the case |λ'| ≤ ω^{1/2}, in particular the overlap of the two strands when they come from opposite sides, and the use of Claim S for two different slow intervals.
4. Lemma 29: that the turning argument (1) and the case (2) cover all near-maximal times in the cell; (Z2) is used at every stop in a slow interval, not only at deep ones; the error K^{−54} of the angle against φ_1 = K^{−50}.
5. Section 6: the linear conditions are imposed for all polynomials of degree ≤ n_3 times Π; that n_2 ≪ d and ΩW ≪ n_3 are compatible with (Z1').
6. Lemma 30(a): the boundary term at β', and that slow near-maximal times are at a time distance ≥ τ_A from fast times outside 𝒮^+.
7. (8.2), (8.3): the algebra, and that the identity is used only where x ≥ 1/(5Λ) (near deep stops e and 2g are large and cancel).
8. (9.2): the comparison of local maxima of |Π| with local L² means; that J varies by O(1) on I(r).
9. Case (II): that ψ_0 = δχ_c is small enough on the curve (|δ| ≤ K⁴x/Λ against |y| ≤ 2), and the sign of ∂_{iX}δ.
10. Section 10: the choice of T, and that diam γ([T,τ(γ))) ≥ 1/2.
11. Section 11: that the constants C_S, c_S do not depend on K_0 (otherwise "err ≤ ¼e" would be circular); Lemma 31, second part (the curve stays close to the axis where the slope is only R^{−3/5}); Lemma 32 (one parameter, precision e^{−CR^{8/5}}); the splitting f = υe_1+f_⊥ in 11.5.

## 15. Proposed text for the sheet N066 (section "Our progress")
```latex
\emph{The farthest neighbour.} Let $\varrho_z$ be the largest distance between $a_z$ and a zero whose basin is a neighbour of the basin of $z$.
There are absolute constants $C,c>0$ with
\[
\exp(-CR^{8/5})\le\mathbb P\{\varrho_z\ge R\}\le C\exp(-R^{1+c})\qquad\text{for }R\ge1,\ C,c>0\text{ absolute}.
\]
So a neighbour at the distance $R$ is much less likely than a basin of the diameter $R$, whose probability is $\exp(-\Theta(R(\log R)^{3/2}))$
\cite[Theorem~1.3]{NSV07}. The constant $c$ is very small; the expected exponent is $8/5$, as for the distance from $z$ to $a_z$ \cite[Theorem~1.5]{NSV07}.
\emph{Lower bound:} one crest of length $R$ and slope $R^{-3/5}$ with one fork at its end; one real parameter has to be tuned with the precision
$e^{-CR^{8/5}}$. \emph{Upper bound:} a far neighbour forces a separatrix of a saddle that travels for a time $T\ge cR^2/M$ above
the level $-M$ of $U$, unless there is a long deep curve, which costs $e^{-cRM^{3/2}}$. The probability that some separatrix of a saddle
in the unit disc is still above the level $-M$, and far from its end, after the time $T$ is at most $C\exp(-T/M^{C})$ for $M^{C}\le T\le e^{M}$: if the first variation of the
curve is degenerate, then the second one is not, uniformly in the length of the curve. (The upper bound rests on two texts, constructor\_A.md and constructor\_A2.md.) The exponent $8/5$ in the upper bound would follow from the same statement with
the rate $cT$ and no loss in $M$ (a small-ball estimate for the initial piece of a separatrix, which is open). For $N_z$ itself nothing better than
$\exp(-CN^{7/5})\le\mathbb P\{N_z\ge N\}\le Ce^{-cN}$ is known.
```
