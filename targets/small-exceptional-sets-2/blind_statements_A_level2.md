Curated by Paata Ivanisvili

# N234, Theorem P (power rate): level 2 information for the blind reconstruction

Statements only, no proofs. Written Wednesday 30 December 2026, 10:52 PT. The level 1 file `n234_P_blind_statements.md` (setting, claims, (N), (H), (B), (R)) remains valid.

## 0. Conventions
A is the constant of (N); C, c, C_7, ... are absolute constants; C_0 = log(2A), C_1 = log(32A), C_2 = C_1+4. β ∈ (0,1/2], L = 1/β, l_0 = log(eL). E*_m = set of all exponential polynomials Σ_j T_j(t)e^{iω_jt} with Σ_j(deg T_j+1) ≤ m; (N) and (B) are used for E*_m, (R) for a translation invariant subspace of E*_m of dimension m (limits of m-term sums).
f is an n-term sum with sup_{I∖G}|f| = 1, |G| ≤ x(β), n ≥ n(β). All parameters (r, σ_0, κ, H, C_4, N_0, D, eps, q, K, Y_0, n_0, Y_1, M', v_1, ρ, v_2, x(β)) are listed in Section 6 in the order of their choice.

## 1. Framework (as in the paper small-exceptional-sets, Sections 3 and 5, but with the ratio e^q of the scales, q about β^{-4})
Ω = [2r,1−2r]. Fix a centre (after a multiplication it is 0); w_j = Kne^{qj}, 0 ≤ j ≤ J, w_J ≥ all |ω|. From fine to coarse: P_J = f, λ_J = 0; z_j = number of the frequencies of f with 2w_j < |ω| < w_{j+2}. If z_j = 0, then P_j = P_{j+1}, λ_j = λ_{j+1}. If z_j ≥ 1, then P_j = P_{j+1}∗ν_j = f∗ν_j. Put u_j = log|P_j|, Θ_j = λ_j + C_0z_j. Then:
- the coefficients of P_j are those of f for |ω| ≤ 2w_j and 0 for |ω| ≥ w_{j+1}; |P_j(t)| ≤ (16A(1+|t|))^n on ℝ, |P_j| ≤ e^{C_1n} on [0,1];
- ‖ν_j‖_1 ≤ 2 and |ν_j(τ)| ≤ w_j|φ(w_jτ)|·exp(κM_j/16 − (M_jw_j|τ|/H)^{1/2}), ‖φ‖_1 ≤ 2;
- |{t ∈ Ω : u_i(t) > λ_j}| ≤ ρ for all i ≥ j; 0 = λ_J ≤ ... ≤ λ_0 ≤ C_1n; Σz_j ≤ 2n;
- for z_j ≥ 1: max(z_j, λ_j−λ_{j+1}) ≤ M_j ≤ 2max(z_j, λ_j−λ_{j+1}); ΣM_j ≤ C_2n; |P_{j+1}−P_j| ≤ e^{Θ_j} on [0,1].

**Level lemma.** Suppose λ_0 ≥ βn. For μ ∈ [βn/2, βn) let j_* = max{j : λ_j > μ}, y_b = μ−λ_b and S_b = Σ_{j_*≤i<b, z_i≥1}M_i for j_* < b ≤ J, S_{j_*} = 0. An index b ∈ [j_*,J) with z_b ≥ 1 is *critical* if b = j_* or y_b ≤ C_4M_b. There is a μ such that
(i) y_b ≥ σ_0S_b for j_* < b ≤ J; (ii) at most 1+N_0 indices are critical; (iii) at every critical b: Θ_{b−i} ≤ μ + (D/2)M_be^i for 0 ≤ i ≤ b with z_{b−i} ≥ 1, and n ≤ DM_be^b; and |{t ∈ Ω : u_{j_*}(t) > μ}| > ρ.
(So levels and critical steps are defined as in the paper. New: critical steps are treated differently according to their size, M_b ≥ Y_0 or M_b < Y_0.)

## 2. A critical step of large size (replaces Lemma 4.1 of the paper)
**Hypothesis (LS)** (large step). 0 ≤ b < J, z_b ≥ 1, M := M_b ≥ Y_0, w := w_b, ℓ ≥ 0, y := ℓ−λ_{b+1}, and
(G) Θ_{b−i} ≤ ℓ + DMe^i for all 0 ≤ i ≤ b with z_{b−i} ≥ 1, and n ≤ DMe^b;  (M) σ_0M/2 ≤ y ≤ DM.
Put S = {t ∈ Ω : u_{b+1}(t) > ℓ−y}; so |S| ≤ ρ.

**Lemma 5 (main lemma).** Let (LS) hold, η_0 = C_2e^{−5q/4}, r ≤ r' ≤ 2r, Y ⊂ [r',1−r'] measurable, u_b > ℓ on Y. Then Y' = {t ∈ [r'−η_0, 1−r'+η_0] : u_{b+1}(t) > ℓ−κM} satisfies |Y'| ≥ (1−2eps)|Y|.

## 3. Statements that belong to Lemma 5; first use of (R)
**Lemma A.** Let F be a finite sum of exponentials with frequencies in [ω'−W,ω'+W], t, a ∈ ℝ, δ > 0, X ≥ 0, and log|F(t+τ)| ≤ a + X·max(1,|τ|/δ)^{1/4} for all τ ∈ ℝ. Let 0 < θ ≤ 1/2 and N ≥ 1 an integer. Then there is a polynomial T, deg T < N, with |F(t+τ) − e^{iω'τ}T(τ)| ≤ 2exp(a+C_7X+Wδ)θ^N for |τ| ≤ θδ.

**Lemma B (form of (R)).** Let g lie in a translation invariant subspace of E*_m of dimension m, J an interval, 0 < κ_0 ≤ 1/4, 0 < h ≤ κ_0|J|/16, S' ⊂ J, |g| ≤ 1 on J∖S', |S'+[−3h,3h]| ≤ v|J|, v < 1, Λ = log(|J|/h). Then log|g(t)| ≤ C(1+mvΛ/κ_0)Λ + C log(em) for t ∈ J with dist(t,∂J) ≥ κ_0|J|.

From here to the end of this section (LS) holds. For integers l ≥ 2 let δ_l = e^{(l−1)q−q/4}M/w, and let δ_* = e^{7q/8}M/w; so δ_2 = e^{3q/4}M/w, and δ_l ≤ C_2e^{−3q} for l ≤ b.
*Definition.* t ∈ [r/2,1−r/2] is *regular* if sup_{|τ|≤δ_l}|P_{b−l}(t+τ)| ≤ e^{ℓ+4DMe^l} for all integers 2 ≤ l ≤ b (if b < 2, every t is regular).

**Lemma 1.** If t is regular, then u_j(t+τ) ≤ ℓ + C_{10}DM·max(1,|τ|/δ_*)^{1/4} for all τ ∈ ℝ and all j ∈ {b−2,b−1,b,b+1}, j ≥ 0.

**Lemma 2.** If t ∈ [r/2,1−r/2] is not regular, then for some l with 2 ≤ l ≤ b: u_{b+1} > ℓ on a part ≥ 1−eps of [t−δ_l,t+δ_l].

*Definition.* T* = {u ∈ [5r/2,1−5r/2] : u regular and |S ∩ [u−4δ_2,u+4δ_2]| ≤ v_1δ_2}. **Statement:** |T*| ≥ 3/4.

**Lemma 3.** If u ∈ T*, then |P_{b+1}| ≤ e^{ℓ−0.9y} on [u−δ_2,u+δ_2].
*Use of (R) (Lemma B) here:* interval J = [u−2δ_2,u+2δ_2], κ_0 = 1/4; function: P_{b+1}, which on J differs by at most 2e^{ℓ−y} from an element g of a translation invariant space in E*_m with m ≤ 26DM (z_b+z_{b−1}+z_{b−2} ≤ 25DM; P_{b−2} is replaced by a polynomial of degree < DM; if b < 2, then g = P_{b+1} and n ≤ eDM);
exceptional set S' = {t ∈ J : u_{b+1}(t) > ℓ−0.95y}; h = R/3 with R = y/(50w_{b+2}); |S'+[−R,R]| ≤ C(D/σ_0)²v_1δ_2, so v = C(D/σ_0)²v_1; Λ ≤ 3q.

**Lemma 4.** Let ξ = e^{−q/2}w. For v ∈ ℤ let R_v be the sum that arises from P_{b+1} when the coefficient of e^{iωt} is multiplied by χ̂(ω/ξ−2v); here χ(τ) = (sin τ/(πτ))·k(τ), and k is the characteristic function of an absolutely continuous probability law on [−1/4,1/4] with |k(τ)| ≤ exp(κM/16 − (M|τ|/H)^{1/2}). So χ̂ is supported in [−5/4,5/4], Σ_vχ̂(ω−2v) = 1 for all ω, and P_{b+1} = Σ_vR_v.
There is a set Rel of at most m_0 = 500C_0D/σ_0 integers v ≠ 0 such that P_{b+1} = R_0 + Σ_{v∈Rel}R_v + E_0 with |E_0| ≤ e^{ℓ−y/2} on [0,1].

## 4. The early stage in one shot; the only use of (B)
Assume λ_0 ≥ βn and take μ from the level lemma. Let b_1 be the smallest b ∈ (j_*,J] with S_b ≥ n_0. *Definition of a:* a = b_1−1 if b_1 exists and M_{b_1−1} ≥ Y_0; a = b_1 if b_1 exists and M_{b_1−1} < Y_0; a = J if b_1 does not exist. So j_* ≤ a ≤ J and S_a ≤ 2n_0.

**Lemma 6.** If a > j_*, then |{t ∈ [3r/2,1−3r/2] : u_a(t) > μ−Y_1}| ≥ (v_2/6)ρ. (If a = j_*, then |{t ∈ Ω : u_a(t) > μ}| > ρ.)
If a > j_*, then j_* ≥ 2, and Lemmas 1 and 2 (with the definitions of δ_l, δ_*, regular) also hold with b = j_*, ℓ = μ, M' in place of M, and P_a in place of P_{b+1}.
*Use of (B) here:* for the points t ∈ Ω with u_{j_*}(t) > μ that are regular in this sense (with M'); w = w_{j_*}; interval J_t = [t−e^{3q/4}M'/w, t+e^{3q/4}M'/w]; function: P_a, which on J_t differs by at most 2e^{μ−DM'} from some g ∈ E*_m with m ≤ 2M'; exceptional set {s ∈ J_t : u_a(s) > μ−Y_1}; v = v_2, so mv_2 ≤ 2/Q.

## 5. The total loss of measure; the coarsest scale; second use of (R)
**Proposition 7.** Let n ≥ n(β), |G| ≤ x(β). Then λ_0 < βn for every centre. More precisely, suppose λ_0 ≥ βn, and define for b = a, ..., J numbers ℓ_b, r_b and sets Y_b ⊂ [r_b,1−r_b] with u_b > ℓ_b on Y_b as follows. Start: r_a = 3r/2; if a > j_*: ℓ_a = μ−Y_1 and Y_a = the set of Lemma 6; if a = j_*: ℓ_a = μ and Y_a = {t ∈ Ω : u_a(t) > μ}.
Step b → b+1: if z_b = 0, nothing changes; if z_b ≥ 1 and b is not critical: ℓ_{b+1} = ℓ_b−2e^{−y_b/2}, r_{b+1} = r_b, Y_{b+1} = Y_b; if b is critical: ℓ_{b+1} = ℓ_b−κM_b, r_{b+1} = r_b−η_0, Y_{b+1} = the set Y' of Lemma 5 for ℓ = ℓ_b, r' = r_b, Y = Y_b. Then, with H_b = μ−ℓ_b:
(i) H_a ≤ Y_1, and H_b ≤ y_b/4 for b ≥ b_1; (ii) every critical b with a ≤ b < J has M_b ≥ Y_0 and satisfies (LS) with ℓ = ℓ_b; (iii) r_b ≥ r;
(iv) |Y_J| ≥ (1−2eps)^{1+N_0}|Y_a| ≥ (3/4)(v_2/6)ρ = v_2ρ/8 > x(β), and |f| > 1 on Y_J (a contradiction to |G| ≤ x(β)).

**Lemma 8.** Under the same assumptions |P_0| ≤ e^{2βn} on [3r,1−3r], for every centre.
*Use of (R) (Lemma B) here:* interval J = [5r/2,1−5r/2], κ_0 = r/2; function e^{−1.5βn}P_0, m = n; exceptional set S' = {t ∈ J : u_0(t) > 1.5βn}; h = R/3 with R = βe^{−3q}/8; |S'+[−R,R]| ≤ CL²ρ, so v = CL²ρ; Λ ≤ 4q.

**End.** As in the paper (all centres; the ends of I with the theorem (H) of Halász): sup_I|f| ≤ e^{4βn}.

## 6. The parameters in the order of their choice
0. Absolute constants: A, C_0, C_1, C_2 and all constants C, C_7, C_{10}, ... of the lemmas (independent of β and of Q).
1. From β: r = β²/1152; σ_0 = β/(32C_2); κ = σ_0/8; H = 2^{21}κ^{−2}; C_4 = max{4C_0, 8log(8/σ_0)}; N_0 = 16C_2C_4/β; D = 240C_1(1+C_4)/β; eps = 1/(8(N_0+2)); m_0 = 500C_0D/σ_0. Sizes: C_4 ≍ l_0; N_0, D ≍ Ll_0; log(A/eps) ≤ Cl_0; m_0 ≍ L²l_0.
2. Q = a large absolute constant, chosen after the constants of 0; it does not depend on β.
3. q = an integer in [QL⁴l_0³, 2QL⁴l_0³]; K = e^{2q}.
4. Y_0 = Q²L⁵l_0³ (borderline between large and small critical steps); n_0 = C_4Y_0/σ_0 (≤ CQ²L⁶l_0⁴); Y_1 = QL; M' = Q³L⁷l_0⁵.
5. v_1 = Q^{−3}L^{−14}l_0^{−9}; ρ = v_1/Q = Q^{−4}L^{−14}l_0^{−9}.
6. v_2 = 1/(QM') = Q^{−4}L^{−7}l_0^{−5}.
7. x(β) = Q^{−9}L^{−21}l_0^{−14}; n(β) ≤ C(Q)β^{−8}.

---
Audited version from which these statements are taken: `n234_P_audit_version.md`, md5 555644e2e06e909dec54ec42def3a648.
