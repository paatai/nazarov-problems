Curated by Paata Ivanisvili

# N054, positive measures on the real line (Theorems C5 and C6): blind reconstruction

Input: `blind_inputs/n054_C5.md`, md5 ff09d143ed8e600a2c84bf350ec5ecc2, opened at 6:17 PM PT, 30 December 2026. Skeleton: 6:36 PM PT. Level 1.
Not opened: `targets/cauchy-transform-zero-*`, all folders `n054_*_audit_version`, all `n054_NB_*`, `n054_C2P_*`, `n054_C4_audit_*`, `n054_C5_audit_*`, `briefs/N054_ATOMS_BRIEF.md`, `panels`. Used: my own report `n054_C4_blind_reconstruction.md` (method: coding of trees).

| statement | verdict |
|---|---|
| Theorem C5 (POS is analytic, and every analytic set reduces to POS by a Borel map; so POS is not Borel) | PROVED, level 1 |
| Theorem C6 (EQ+ is complete analytic, not Borel) | PROVED, level 1 |

## Idea of the proof (written at 6:44 PM PT)
1. *One construction for both theorems:* for a tree T a set X(T) of isolated points, K(T) = its closure. If T has an infinite branch, there are masses > 0 on X(T) in equilibrium (so K(T) is in POS and X(T) in EQ+). If not, there is no solution ν ≥ 0 with supp ν = K(T).
2. *Crystal instead of an interval:* points tanh(cn), masses 1/cosh(cn), n ∈ ℤ, are an exact equilibrium, because 1/(tanh a−tanh b) = cosh a·cosh b/sinh(a−b) and 1/sinh is odd. It has free mass and answers a small outer field with masses of size O(field)/cosh(cn).
3. *Node of the tree:* P_s = (crystal A_s, atom p_s, atom p′_s) from left to right, the clusters of the children to the right of it, increasing to a point q_s. A node without infinite branch above it is "inert": all its masses are ≤ C d_s·|outer field|, and they are positive only if the outer field pushes to the left.
4. *Sign problem, solved by monotone trees:* pass to T^ = {t : some s ∈ T, |s| = |t|, s ≤ t in every entry}. By König's lemma T^ has an infinite branch iff T has one, and if s^n has an infinite branch above it, so has s^k for all k > n. So the inert children always lie to the left of the heavy ones and are pushed to the left.

## 1. POS and EQ+ are analytic
EQ+: as in Section 1 of my C4 report, with the Borel condition m_j > 0, x_j ∈ ℝ. *POS:* let 𝓜 be the Polish space of finite positive measures on ℝ (weak topology). S_r(ν,x) = ∫_{|y−x|>r}dν(y)/(x−y) is Borel in (ν,x) and right-continuous in r (dominated convergence), so the set 𝒢 of the (ν,x) for which lim_{r→0}S_r(ν,x) exists and is 0 can be described with rational r and is Borel. Then {ν ≠ 0 : ν(ℝ∖𝒢_ν) = 0} is Borel (Kechris 17.25), and so is {(K,ν) : supp ν = K} (test K and ν on intervals with rational ends). POS is the projection to CC of the intersection. ∎

*Words.* Field at x of a finite signed measure ν: ∫_{y≠x}dν(y)/(x−y), used only at points x isolated in supp ν ∪ {x}. |ν| = variation, |ν|(B) = its mass on B.

## 2. The crystal
Let ξ_n = (1+tanh 2n)/2 ∈ (0,1), n ∈ ℤ, A_0 = {ξ_n}, Z = Σ1/cosh 2n < 1.62, ω = Σ_nω_nδ_{ξ_n}, ω_n = 1/(Z cosh 2n), a probability measure. All ξ_n are isolated; they accumulate at 0 and 1.

**Lemma 1.** *(a) ω has field 0 at every point of A_0. (b) There is a linear map B from the bounded functions E on A_0 to signed measures on A_0 with: the field of B[E] is −E on A_0, B[E](A_0) = 0, |B[E]| ≤ 15‖E‖_∞ω.*
*Proof.* 1/(tanh a−tanh b) = cosh a·cosh b/sinh(a−b). So the charges μ_l/cosh 2l at ξ_l, μ ∈ ℓ^∞, have at ξ_n the field
 (2.1) 2cosh(2n)·Σ_{k≥1}(μ_{n−k}−μ_{n+k})/sinh 2k,
which is 0 for constant μ: (a). (b) For g ∈ ℓ¹(ℤ) put (Rg)_n = Σ_{k≥1}(1/sinh 2k)Σ_{j=0}^{k−1}g_{n−k+1+2j}. The term k = 1 is g_n/sinh 2 (1/sinh 2 > 0.2757), the others have together the ℓ¹-norm ≤ Σ_{k≥2}k/sinh 2k < 0.0915. So R is invertible on ℓ¹ and ‖R^{-1}‖ ≤ 5.43. Let h_n = −E(ξ_n)/(2cosh 2n), ‖h‖₁ ≤ 0.81‖E‖, g = R^{-1}h, μ_n = −Σ_{i≥0}g_{n−1−2i}. Then |μ_n| ≤ ‖g‖₁ ≤ 4.4‖E‖ and μ_{n−1}−μ_{n+1} = g_n, hence μ_{n−k}−μ_{n+k} = Σ_{j=0}^{k−1}g_{n−k+1+2j}, and (2.1) is 2cosh(2n)(Rg)_n = −E(ξ_n). These charges are ≤ 4.4Z‖E‖ω in absolute value; subtract the multiple of ω that makes the total mass 0: B[E], |B[E]| ≤ 8.8Z‖E‖ω ≤ 15‖E‖ω. ∎
For a small copy A = a+ϑA_0 let ω_A be the image of ω, and B_A[E] = ϑB[E(a+ϑ·)]: field −E on A, mass 0, |B_A[E]| ≤ 15ϑ‖E‖ω_A.

## 3. One node: crystal and two atoms
Fix ϑ = 10^{−5}. For a ∈ ℝ, d > 0 let A = a+ϑd·A_0, p = a+d, p′ = a+2d, q = a+3d, P = A∪{p,p′}, ρ = ω_A+δ_p+δ_{p′}.

**Lemma 2.** *There is a linear map Λ from bounded functions E on P (‖E‖ = sup_P|E|) to signed measures on P such that the field of Λ[E] is −E at every point of P and Λ[E] = κω_A+β+mδ_p+m′δ_{p′} with*
 κ = −1.1dE(p)+e_1, m = −dE(p′)+0.55dE(p)+e_2, m′ = −0.1dE(p), |β| ≤ e_3ω_A, β(A) = 0, |e_i| ≤ 10^{−3}d‖E‖.
*So |Λ[E]| ≤ 2d‖E‖ρ and |Λ[E]|(P) ≤ 3d‖E‖.*
*Proof.* Scale to d = 1. Put m′ = −0.1E(p), β = B_A[E+m/(·−p)+m′/(·−p′)]. The field of κω_A+β+mδ_p+m′δ_{p′} is −E on A for all κ, m. The equations at p and p′ are
 κ∫dω_A/(p−y)+∫dβ/(p−y)−m′+E(p) = 0, κ∫dω_A/(p′−y)+∫dβ/(p′−y)+m+E(p′) = 0.
The two integrals of ω_A are 1 and 1/2 up to 1.01ϑ, and |β|(A) ≤ 15ϑ(‖E‖+1.01|m|+0.51|m′|). So (κ,m) solves a linear system which differs from κ = −1.1E(p), m = −E(p′)−κ/2 by terms ≤ 20ϑ(‖E‖+|κ|+|m|) in each line; it has a unique solution, linear in E, |κ|, |m| ≤ 2‖E‖, and the errors are ≤ 100ϑ‖E‖ = 10^{−3}‖E‖. ∎

## 4. Monotone trees, the positions, the map
Notation of my C4 report: s^n, |s|, ‖s‖ = sum of the entries ≥ |s|. For t, t′ of the same length t ≤ t′ means ≤ in every entry. For a tree T let T^ = {∅}∪{t : s ≤ t for some s ∈ T, |s| = |t|}.

**Lemma 3.** *(a) S = T^ is a tree, and monotone: t ∈ S, t ≤ t′ ⟹ t′ ∈ S. S has an infinite branch iff T has one. (b) Let S be a monotone tree with an infinite branch, V = set of the s ∈ S through which an infinite branch of S passes, W = S∖V. Then ∅ ∈ V; for s ∈ V there is N(s) ≥ 1 with s^n ∈ V ⟺ n ≥ N(s); extensions in S of points of W lie in W.*
*Proof.* (a) If b is an infinite branch of S, the s ∈ T with s ≤ (initial segment of b of length |s|) form an infinite, finitely branching tree; by König's lemma it has an infinite branch. The rest is clear. (b) If s^n^c is an infinite branch and k > n, all initial segments of s^k^c are in S by monotonicity. ∎

*Positions.* g_s = 10^{−4−3‖s‖}, σ_s = g_s². a_∅ = 0, d_∅ = 1, q_s = a_s+3d_s, r_{s^n} = 10^{−3−‖s^n‖}d_s, d_{s^n} = σ_{s^n}r_{s^n}, a_{s^n} = q_s−r_{s^n}. P_s = A_s∪{p_s,p′_s}, ρ_s, Λ_s: as in Section 3 with a = a_s, d = d_s. J_s = [a_s,q_s].
 (G1) J_{s^n} ⊂ [q_s−r_{s^n}, q_s−0.999r_{s^n}], r_{s^n} ≤ 10^{−4−‖s‖}d_s. So J_{s^n} ⊂ J_s, at distance ≥ 0.999d_s to the right of p′_s; for n → ∞ J_{s^n} increases to q_s.
 (G2) dist(J_{s^n},J_{s^k}) ≥ 0.8max(r_{s^n},r_{s^k}) for n ≠ k.
 (G3) dist(J_s,P_u) ≥ r_s/2 if s ≠ ∅ and u does not extend s. (Proof as in C4: r decreases along extensions; let w be the longest common initial segment, s ⊇ w^k. If u = w, the distance is ≥ 0.999d_w ≥ r_s; otherwise use (G2) for the children of w.)
X(S) = ∪_{s∈S}P_s ⊂ [0,3], K(S) = its closure. *Every point of X(S) is isolated in K(S)*, by (G1), (G3) and Section 2. As the J_{s^n} accumulate only at q_s,
 (4.1) K(S)∩J_s = Ā_s∪{p_s,p′_s}∪∪_n(K(S)∩J_{s^n}), and also {q_s} if s has infinitely many children in S; dist(J_s,K(S)∖J_s) ≥ r_s/2 (s ≠ ∅).
*The maps.* Fix an enumeration of all points of all P_s, s ∈ ℕ^{<ℕ}. f(T) := the sequence of the points of X(T^) in this order. It is infinite (∅ ∈ T^), and as "t ∈ T^" depends on finitely many questions "s ∈ T?", f : Tr → ℝ^ℕ is continuous. F(T) := K(T^) ∈ CC is a Borel map, since {T : F(T)∩U ≠ ∅} = ∪_j{T : f(T)_j ∈ U} is open for open U, and the sets {K : K∩U ≠ ∅} generate the Borel sets of CC.

## 5. No infinite branch: no solution
**Proposition 4.** *If S has no infinite branch, there is no solution ν ≥ 0 with supp ν = K(S).*
*Proof.* Let ν be one. All p_s, p′_s are isolated in K(S), so they are atoms and the field of ν vanishes there. Let e_s = sup_{x∈J_s}|∫_{K(S)∖J_s}dν(y)/(x−y)| < ∞ (by (4.1)), e_∅ = 0. *Claim: ν(J_s) ≤ 10d_se_s for all s ∈ S.* As in C4 it is enough to derive the claim for s from the claims for the children of s in S: otherwise there would be an infinite branch. For s = ∅ the claim gives ν = 0, a contradiction.
Let d = d_s, e = e_s, A = ν(P̄_s), a_n = ν(J_{s^n}), a = Σa_n < ∞, c = ν({q_s}). By (G1), (G2) e_{s^n} ≤ e+1.02A/d+2(a+c)/r_{s^n}, so a_n ≤ 10σ_{s^n}(de+2A+2a+2c); sum over n: a ≤ 10^{−3}(de+A+c).
*Field 0 at p′_s and at p_s* (all charges ≥ 0; points of the children and q_s have distance ≥ 0.999d from p′_s, Ā_s has distance ≤ 2d from p′_s and ≥ (1−ϑ)d from p_s):
 (5.1) ν(Ā_s)/(2d)+ν(p_s)/d ≤ 1.01(a+c)/d+e, ν(p′_s)/d ≤ 1.01ν(Ā_s)/d+e; so A ≤ 4.2(a+c)+5.1de.
*Case c = 0.* Then a ≤ 10^{−3}(de+A), A ≤ 5.2de, and A+a ≤ 10de.
*Case c > 0.* Then q_s is an atom. All of ν on J_s∖{q_s} lies to the left of q_s, at distance ≤ 3d. So 0 = C(ν)(q_s) ≥ (A+a)/(3d)−e, A+a ≤ 3de. The equation at p′_s gives c/d ≤ 1.01A/d+e ≤ 4.1e. So ν(J_s) = A+a+c ≤ 10de. ∎

## 6. An infinite branch: an equilibrium by a contraction
Let S be a monotone tree with an infinite branch; V, W, N(s) from Lemma 3.
*Main part.* For s ∈ V let π_s = Λ_s[1/(x−q_s)], the answer to a unit mass at q_s. Here E(p_s) = −1/(2d_s), E(p′_s) = −1/d_s = −‖E‖; Lemma 2 gives κ = 0.55, m = 0.725, m′ = 0.05 up to 10^{−3}, so
 (6.1) 0.04ρ_s ≤ π_s ≤ ρ_s, 1.3 ≤ π_s(P_s) ≤ 1.4.
For t = s^n ∈ V, s ∈ V, let w_t = 2^{−(n−N(s)+1)}: Σ_{n≥N(s)}w_t = 1. Let y⁰_∅ = 1, y⁰_t = w_ty⁰_s/(1+π_t(P_t)). Then y⁰_t ≥ 5^{−‖t‖}, and the sum of y⁰ over the V-children of s is ≤ y⁰_s/2.3; so Σ_{t∈V,t⊋s}y⁰_t ≤ 0.77y⁰_s, Σ_Vy⁰ ≤ 1.77.
*Space.* h_s = y⁰_s on V, h_t = g_t on W; 𝔐 = signed measures ν on X(S) with ‖ν‖ = least λ with |ν| ≤ λh_sρ_s on P_s for all s: a Banach space. As Σ_{u⊋t}g_u ≤ 1.01·10^{−3}g_t, |ν|(X(S)) ≤ 5.4‖ν‖.
*Fields.* R_sν(x) = field at x ∈ P_s of ν restricted to X(S)∖P_s. J^W_s = union of the J_{s^n}, n < N(s). For s ∈ V: Y_s(ν) = Σ_{n≥N(s)}ν(J_{s^n}), δ_s(ν)(x) = R_sν(x)−Y_s(ν)/(x−q_s). By (G1), (G3), for t ∈ W
 d_t‖R_tν‖ ≤ 10.8σ_t‖ν‖+1.01|ν|(J_t∖P_t) ≤ 0.004g_t‖ν‖,
and for s ∈ V, with |1/(x−y)−1/(x−q_s)| ≤ 1.01·10^{−4−‖s‖}/d_s for y in the V-children, and g_s ≤ 10^{−4−2‖s‖}y⁰_s,
 (6.2) d_s‖δ_s(ν)‖ ≤ (10.8σ_s+0.0032g_s+2.5·10^{−4−‖s‖}y⁰_s)‖ν‖ ≤ ε_sy⁰_s‖ν‖, ε_s := 3·10^{−4−|s|}; also |ν|(J^W_s) ≤ ε_sy⁰_s‖ν‖.
*The map Φ : 𝔐 → 𝔐, ν′ = Φ(ν).* On P_t, t ∈ W: ν′ = Λ_t[R_tν]. Numbers y′_s, s ∈ V: y′_∅ = 1 and, for t = s^n ∈ V,
 (6.3) y′_t(1+π_t(P_t)) = w_ty′_s−Λ_t[δ_t(ν)](P_t)−ν(J^W_t). On P_s, s ∈ V: ν′ = y′_sπ_s+Λ_s[δ_s(ν)].
Φ is affine; Φ(0) = u⁰ := y⁰_sπ_s on P_s, s ∈ V, and 0 on W; ‖u⁰‖ ≤ 1. Let 𝒦 be the linear part. On W |𝒦ν| ≤ 2·0.004g_t‖ν‖ρ_t. On V put η_s = |y′_s|/y⁰_s for the linear part: η_∅ = 0 and, by (6.3), η_t ≤ η_s+(3ε_t+ε_t)‖ν‖/2.3, so η_s ≤ 7·10^{−5}‖ν‖, and |𝒦ν| ≤ (η_s+2ε_s‖ν‖)y⁰_sρ_s ≤ 10^{−3}‖ν‖y⁰_sρ_s. So ‖𝒦‖ ≤ 0.01: Φ is a contraction. *Let ν be its fixed point.* Then ‖ν‖ ≤ 1.02, |y′_s−y⁰_s| ≤ 0.01y⁰_s, and
 (6.4) |ν−y⁰_sπ_s| ≤ 0.002y⁰_sρ_s, so ν ≥ 0.03y⁰_sρ_s > 0 on P_s for all s ∈ V.
**Lemma 5.** *The field of ν is 0 at every point of X(S), and ν|P_s = Λ_s[R_sν] for all s ∈ S.*
*Proof.* For t ∈ W the second statement is the definition, and it implies the first one on P_t by Lemma 2. For s ∈ V we need Y_s(ν) = y′_s. (6.3) says ν(P_t)+ν(J^W_t)+y′_t = w_ty′_s. Sum over the V-children of s, and iterate D times: y′_s = Σν(P_t∪J^W_t) over t ∈ V, t ⊋ s, |t| ≤ |s|+D, plus the sum of the y′_t with |t| = |s|+D, which is ≤ 1.01·2.3^{−D}y⁰_s → 0. The sets X(S)∩(P_t∪J^W_t), t ∈ V, t ⊋ s, are a partition of X(S)∩∪_{n≥N(s)}J_{s^n}. So y′_s = Y_s(ν), and ν|P_s = Λ_s[Y_s(ν)/(x−q_s)+δ_s(ν)] = Λ_s[R_sν]. ∎

## 7. All masses are positive
On V this is (6.4). Let t ∈ W, E_t(x) = field at x ∈ J_t of ν restricted to X(S)∖J_t, ‖E_t‖ = sup_{J_t}|E_t|, e_t = −E_t(a_t).

**7.1. Size.** *|ν|(J_t∖P_t) ≤ 0.01d_t‖E_t‖ and |ν|(J_t) ≤ 4d_t‖E_t‖.* Proof: by Lemma 5 ν_t := ν|J_t solves ν_t = 𝒦_tν_t+(Λ_u[E_t])_{u⊇t}, where (𝒦_tλ)|P_u = Λ_u[field at P_u of λ restricted to J_t∖P_u]. In the norm of Section 6 (weights g_u) ‖𝒦_t‖ ≤ 0.01 by the same estimate, and ‖(Λ_u[E_t])_u‖ ≤ sup_u2d_u‖E_t‖/g_u = 2d_t‖E_t‖/g_t, since d_u/g_u = g_ur_u ≤ d_t for u ⊋ t. So |ν| ≤ 2.03(d_t‖E_t‖/g_t)g_uρ_u on P_u, u ⊇ t. Sum over u ⊋ t: ≤ 0.0062d_t‖E_t‖. Lemma 2 for P_t gives |ν|(P_t) ≤ 3.1d_t‖E_t‖. ∎

**7.2. Claim (C_t):** *e_t > 0 and |E_t′| ≤ 10^{−3}e_t/d_t on J_t;* hence |E_t+e_t| ≤ 0.003e_t on J_t.
*(C_t) implies ν > 0 on P_t.* By 7.1 R_tν = −e_t(1+O(0.0135)) on P_t (|O(z)| ≤ z). Lemma 2, in units e_td_t: κ = 1.1+O(0.017), m = 0.45+O(0.023), m′ = 0.1+O(0.002), |β| ≤ 0.0011ω_{A_t}. ∎
*(C_t) implies (C_{t^n}) for all children t^n ∈ S.* On J_{t^n} E_{t^n} = E_t+Q+Σ, Q = field of ν|P_t, Σ = field of the other children. By (G1) Q ≤ e_t(κ/3+m/2+m′+0.001) ≤ 0.72e_t and |Q′| ≤ 0.36e_t/d_t. For Σ: a_k := |ν|(J_{t^k}) ≤ 4d_{t^k}‖E_{t^k}‖, and ‖E_{t^k}‖ ≤ 1.8e_t+2·0.011d_te_t/r_{t^k} ≤ 25·10^{‖t^k‖}e_t. As d_{t^k}/r_{t^k} = 10^{−8−6‖t^k‖}, 1/r_{t^k} = 10^{3+‖t^k‖}/d_t and dist(J_{t^n},J_{t^k}) ≥ 0.8r_{t^k}: |Σ| ≤ Σ_k1.25a_k/r_{t^k} ≤ 10^{−5}e_t, |Σ′| ≤ Σ_k1.6a_k/r_{t^k}² ≤ 10^{−3}e_t/d_t. So −E_{t^n} ≥ (0.997−0.72−10^{−5})e_t ≥ 0.27e_t > 0 and |E_{t^n}′| ≤ 0.37e_t/d_t ≤ 1.4e_{t^n}/d_t ≤ 10^{−3}e_{t^n}/d_{t^n}. ∎

**7.3. Start: t = s^n ∈ W with s ∈ V, so n < N(s).** *(C_t) holds.* Here the heavy children lie to the right of J_t. For x ∈ J_t and y in a J_{s^k}, k ≥ N(s) > n, y−x ∈ [0.89r_t,r_t]. The mass of ν there is Y_s(ν) = y′_s ≥ 0.99y⁰_s; its negative part sits on nodes of W and is ≤ 3.1Σ_{u⊋s}g_u ≤ 10^{−6}y⁰_s; |ν| is ≤ 2.5y⁰_s there. So this part of E_t is ≤ −0.98y⁰_s/r_t, with derivative ≤ 3.2y⁰_s/r_t². The other parts of E_t are small against y⁰_s/r_t: the field of P_s is ≤ 1.5y⁰_s/(0.999d_s) ≤ 2·10^{−4}y⁰_s/r_t; the other children in W give ≤ 1.25·3.1Σ_kg_{s^k}/r_t ≤ 10^{−6}y⁰_s/r_t; the charges outside J_s give ≤ 12/r_s = 12σ_s/d_s ≤ 10^{−6}y⁰_s/r_t (only for s ≠ ∅; σ_s ≤ 10^{−8−6‖s‖}, y⁰_s ≥ 5^{−‖s‖}). The derivatives of these parts are together ≤ 0.1y⁰_s/r_t² for the same reasons. So e_t ≥ 0.97y⁰_s/r_t, and |E_t′| ≤ 3.3y⁰_s/r_t² ≤ 4e_t/r_t = 4σ_te_t/d_t ≤ 10^{−3}e_t/d_t. ∎

Every t ∈ W has a longest initial segment s ∈ V, and is reached from the child s^n ⊂ t by finitely many steps 7.2. So ν > 0 at every point of X(S). With Lemma 5:

**Proposition 6.** *If S is a monotone tree with an infinite branch, there are masses m_x > 0, x ∈ X(S), Σm_x < ∞, with field 0 at every point of X(S).*

## 8. Conclusion
*Theorem C6.* EQ+ is analytic (Section 1). If T has an infinite branch, so has T^, and f(T) ∈ EQ+ by Proposition 6 (the points are isolated, so the limit in the definition is the absolutely convergent field). If T has none, f(T) ∉ EQ+: masses m_j > 0 as in the definition would give a solution ν = Σm_jδ_{x_j} with supp ν = K(T^), against Proposition 4. So f^{-1}(EQ+) = IF with f continuous; IF is complete analytic (Kechris 27.1), hence EQ+ is complete analytic and not Borel. ∎
*Theorem C5.* POS is analytic (Section 1). If T has an infinite branch, ν = Σm_xδ_x from Proposition 6 is a solution with supp ν = K(T^) = F(T), so F(T) ∈ POS; if not, F(T) ∉ POS by Proposition 4. So F^{-1}(POS) = IF, F Borel. An analytic set in a Polish (or standard Borel) space is the preimage of IF under a Borel map (Kechris 27.1 and a Borel isomorphism with a subset of ℕ^ℕ); compose with F. If POS were Borel, IF would be Borel. ∎

## 9. Self-check (6:52 PM PT)
**Used.** Kechris 17.25, 27.1; König's lemma; Neumann series and the contraction principle. Not used: the airfoil equation and fixed point theorems for affine maps (both allowed), and no result of the N054 project except the coding idea of my C4 report.
**Where positivity enters.** Proposition 4 (non-existence): all bounds in (5.1) and the treatment of an atom at q_s use ν ≥ 0, and supp ν = K(S) makes p_s, p′_s atoms. For signed charges Proposition 4 is false, e.g. for S = {∅}: one node has the signed equilibrium κ = 1, m = −1/2, m′ = 1 up to O(ϑ) (two equations, three unknown masses). Section 7 is needed only for positivity.
**Where monotone trees enter.** Only in 7.3: an inert child has a positive answer only if it is pushed to the left, so all heavy children must lie to its right.
**Consistency of the two halves.** An inert node (no infinite branch above it) has masses ≤ 10d_s·|outer field| (Section 5), and exactly such masses occur in Section 7. If W is everything, there is no outer field and no solution; so the heavy branch is really needed.
**Points for a hostile check.** Lemma 1(b) (the inverse of R on ℓ¹ and the summation for μ); the case c > 0 in Proposition 4; Lemma 5 (Y_s(ν) = y′_s, this uses the decay 2.3^{−D}); the passage (C_t) ⟹ (C_{t^n}) in 7.2, where the net field −1+0.71 keeps its sign; 7.3.
**Numerical test** (check only, not part of the proof): crystal lemma |μ| ≤ 2.3 (bound 4.4); one node: (κ,m,m′) = (1.1000,0.4500,0.1000) for the push −1 and (0.5500,0.7250,0.0500) for a unit mass at q; root with a heavy mass, one inert child, two inert grandchildren: all masses positive, field at the grandchildren = 0.308 × field at the child, as in 7.2.
**Gaps.** None known.
