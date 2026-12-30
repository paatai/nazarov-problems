Curated by Paata Ivanisvili

# N028, one weight, fifth part: all dimensions and all m, p < 2: only big jumps of σ are open

Role: constructor A, folder `targets/sparse-information-loss-5`. Started 30 December 2026, 2:25 AM PT. Continues [A] = `constructor_A.md`, [A2] = `constructor_A2.md`, [A4] = `constructor_A4.md`.

**Status (30 December 2026, 2:35 AM PT): Theorems 7, 8: [proved].** Hostile audit VALID, blind reconstruction PROVED at level 1. Open: general weights, (n,m) with n ≥ 2 and (n,m) ≠ (2,2), p < 2, mp < 2+p′.

**Changes after the audits (integrator, 30 December 2026).** The audited version has the md5 5a517ae309fca61ad262e8c5000c6013. Changed: the status line; one item in the list of literature. Everything else is unchanged. Verdicts: `AUDIT.md`.

## 1. Claims

In (M2) with equal weights and p < 2 the exponents are known for n = 1, all m ([A2]), for n = m = 2 ([A4]), for porous families, and for mp ≥ 2+p′ ([A]). Here we prove for all n and m that an obstacle can come only from places where σ changes by a definite factor within one scale. For weights without such places the bounds of [A4, Proposition 5] hold for all n, m.

**Setting.** As in [A4, Sections 1, 2]: n ≥ 1, m ≥ 2, q = 1/m; for f ≥ 0 bounded with bounded support, f ≢ 0, we use U(x,t), F = (P,V) = (−∂_tU,−∇U), Q = (∂_t²+Δ)U ≥ 0, D = DV on ℝⁿ×(0,∞), |DF|² = (∂_tP)²+|∇P|²+|D|², and T(f) = (R_1^{(1)}(f,…,f),…,R_n^{(1)}(f,…,f)). I^* and I^∘ are the cubes with the centre of I and the sides 2ℓ(I), (3/2)ℓ(I). By [A4, Lemma 1] t(|DF|+Q) ≤ C_0P.

> **Theorem 7.** For all n ≥ 1, m ≥ 2 there are positive numbers ε_1, K, C, depending only on n and m, with the following property. Let I be a cube, f ≥ 0 bounded, f = 0 outside I^*, and
> 𝔅 = {(x,t) ∈ I^∘×(0,ℓ(I)): t|DF| > ε_1P and |V| ≤ KP}.
> Then ∫_If log(e+f/⟨f⟩_{I^*})dx ≤ C(∫_{I^*}|T(f)|^{1/m}dx+∫_{I^*}f dx+∫∫_𝔅P^{1/m}dxdt/t).

For n = 1 and for n = m = 2 the last integral can be omitted ([A2, Theorem 1], [A4, Theorem 5]). In general this is open.

> **Definition.** A weight σ is η-flat, if |σ(S)−σ(S′)| ≤ ησ(S) for all cubes S, S′ with the same side whose closures meet.

> **Theorem 8.** For all n ≥ 1, m ≥ 2 there is η_0 = η_0(n,m) > 0 such that the following holds for 1 < p < ∞ and all w ∈ A_{mp} with an η_0-flat σ = w^{−1/(mp−1)}. (a) For every finite ½-thin family 𝒮 and every Q ∈ 𝒟: Σ_{R∈𝒮,R⊂Q}σ(R) ≤ C max_j‖R_j^{(1)}‖^{1/m}σ(Q). (b) If p < 2, then ‖A_{𝒮,m}‖ ≤ C[w]^γN_2(w) and ‖A_{𝒮,m}‖ ≤ CN_2(w)^β for all Λ-Carleson families, γ = max(1/(mp+p′),1/(2mp+p−2)), β = 1+max(1/(m−1+p′),1/(2m)), C = C(n,m,p,Λ).

*Not claimed:* that γ and β are the best numbers for flat σ (for all weights they are the best possible ones, [A]); anything on weights with big jumps.

**Idea.** For steps of small size the functional |F|^{1/m} works in all dimensions, although 1/m < (n−1)/n: the part of the second variation that is not positive (the obstruction of Stein and Weiss) consists of null forms; these are removed by an integration by parts in t, with an error of the third order in tDF.

---

## 2. The functional and the null forms

For F = (P,V), P > 0, let ϱ = |V|, P = |F|cos θ, ϱ = |F|sin θ, 0 ≤ θ < π/2, and
 Φ(F) = |F|^q+Re(P+iϱ)^q. (2.1)

**Lemma 1.** (a) *Φ is homogeneous of degree q, smooth on {P > 0}, and |D^kΦ| ≤ C|F|^{q−k} for k ≤ 3.* (b) *Φ_P ≥ c|F|^{q−1}, c > 0.* (c) *For all π ∈ ℝⁿ and all symmetric matrices D: Φ_{PP}(|π|²+|D|²)+Φ_{VV}:(π⊗π+D²) ≥ q²|F|^{q−2}(|π|²+|D|²).*
Proof. (a) Re(P+iϱ)^q = ½((P+iϱ)^q+(P−iϱ)^q) is an even analytic function of ϱ for P > 0, so a smooth function of (P,V). Near the points with P = 0, ϱ = 1 it extends smoothly to P < 0. So all derivatives are bounded on {P > 0, |F| = 1}; use homogeneity. (b) Φ_P = q|F|^{q−1}(cos θ+cos((1−q)θ)) ≥ q sin(qπ/2)|F|^{q−1}. (c) Let e_1 = V/|V|, e_1,…,e_n an orthonormal basis. As Φ_{VV} = Φ_{ϱϱ}e_1⊗e_1+(Φ_ϱ/ϱ)(Id−e_1⊗e_1), the left side is AΣ_1+BΣ_{j≥2}Σ_j with Σ_j = (π·e_j)²+|De_j|², A = Φ_{PP}+Φ_{ϱϱ}, B = Φ_{PP}+Φ_ϱ/ϱ. For |F|^q: A = q²|F|^{q−2}, B = q|F|^{q−2}(2−(2−q)cos²θ) ≥ q²|F|^{q−2}. For Re(P+iϱ)^q: A = 0 (harmonic in (P,ϱ)), and
 B = q|F|^{q−2}(sin((1−q)θ)/sin θ−(1−q)cos((2−q)θ)) ≥ 0,
because sin((1−q)θ) ≥ (1−q)sin θ on [0,π/2]. The case V = 0 follows by continuity. ∎

**The identity.** Let ε > 0, s = t−ε. The proof of [A4, Lemma 3] uses only that Φ is smooth. With Ψ = 0, h = 0 it gives for t > ε
 Φ_PQ+s𝒬_0 = −∂_t(Φ(F))+∂_t(sX_0)−div(sX), X_0 = Φ_V·∇P−Φ_P div V, X = ∂_tP Φ_V−Φ_P∇P, (2.2)
 𝒬_0 = Φ_{PP}(|∇P|²−∂_tP div V)+Φ_{VV}:(∇P⊗∇P−∂_tP D)+Φ_{PV}·(D∇P−div V∇P).
Insert ∂_tP = −div V−Q:
 𝒬_0 = 𝒬_++Q(Φ_{PP}div V+Φ_{VV}:D)+𝒩, 𝒬_+ = Φ_{PP}(|∇P|²+|D|²)+Φ_{VV}:(∇P⊗∇P+D²),
 𝒩 = Σ_{i,j}(Φ_{PP}δ_{ij}+Φ_{V_iV_j})N_{ij}+Σ_iΦ_{PV_i}L_i, N_{ij} = div V D_{ij}−(D²)_{ij}, L_i = (D∇P)_i−div V∂_iP. (2.3)
(Σ_iN_{ii} = (div V)²−|D|².) N_{ij} and L_i are null forms:

**Lemma 2.** *∂_t𝒩 = div Y_3+𝓔_3 with |Y_3| ≤ C|F|^{q−2}|DF|², |𝓔_3| ≤ C|F|^{q−3}|DF|³.*
Proof. Let π = ∇P. As D = DV = −D²U and ∂_tV = π, we have D_{ij} = ∂_iV_j = ∂_jV_i, ∂_tD_{ij} = ∂_iπ_j = ∂_jπ_i, ∂_kD_{ik} = ∂_i div V (sum over k). Hence (sums over k)
 ∂_tN_{ij} = ∂_kπ_kD_{ij}+div V∂_iπ_j−∂_iπ_kD_{kj}−D_{ik}∂_kπ_j = ∂_k(π_kD_{ij}−D_{ik}π_j)+∂_i(div V π_j−π_kD_{kj}), (2.4)
 ∂_tL_i = ∂_iπ_kπ_k−∂_kπ_kπ_i+D_{ik}∂_k∂_tP−div V∂_i∂_tP = ∂_k(−π_kπ_i+D_{ik}∂_tP)+∂_i(|π|²−div V∂_tP). (2.5)
(In (2.4) the second derivatives of V cancel in pairs. In (2.5) use ∂_iπ_kπ_k = ½∂_i|π|² and π_k∂_kπ_i = ½∂_i|π|².) Let α_{ij}, β_i be the coefficients of N_{ij}, L_i in (2.3). Then ∂_t𝒩 = Σ∂_tα_{ij}N_{ij}+Σ∂_tβ_iL_i+Σα_{ij}∂_tN_{ij}+Σβ_i∂_tL_i. In the last two sums we move the outer derivatives in (2.4), (2.5) to the coefficients. The result has the claimed form, since |α|+|β| ≤ C|F|^{q−2} and all first derivatives of α_{ij}, β_i are ≤ C|F|^{q−3}|DF|. ∎

(`code_A/a5_check.py`: (2.2)–(2.5) in exact arithmetic for random polynomials U, n = 2, 3.)

---

## 3. Proof of Theorem 7

The statement does not change under translations, dilations and f → λf. (Under x → ℓx, t → ℓt the kernel of P is homogeneous of degree −mn, so P^{1/m} scales like f, and 𝔅 is mapped to the corresponding set.) So let I = (−1,1)ⁿ, ∫f = 1. Then 𝔅 ⊂ I^∘×(0,2). Let b = ∫∫_𝔅P^{1/m}dxdt/t < ∞. As in [A4, Section 3, "The domain"] there are a_i^− ∈ (−3/2,−1), a_i^+ ∈ (1,3/2) such that J = Π_i(a_i^−,a_i^+) and Ω = J×(ε,2), 0 < ε < 1, satisfy [A4, (3.6)]:
 ∮_{∂′Ω}(|F|^{1/m}+p)+∮_{lateral sides}p log(e/t) ≤ C; B_ε := 1+∫_J|F(x,ε)|^{1/m}dx. (3.1)
Here p is the Poisson extension of f, ∂′Ω the boundary without J×{ε}. Now I ⊂ J ⊂ I^∘.

**Proposition 4.** *∫∫_Ω(|F|^{q−1}Q+s|F|^{q−2}|DF|²)dxdt ≤ C(B_ε+b), s = t−ε.* (3.2)
Proof. Integrate (2.2) over Ω. The boundary terms are ∫_JΦ(F(x,ε))dx, which is ≤ CB_ε, and integrals over ∂′Ω of Φ, sX_0, sX. These are ≤ C|F|^q, because |D^kΦ| ≤ C|F|^{q−k} and s|DF| ≤ C_0P ≤ C_0|F|; use (3.1). With (2.3)
 ∫∫_Ω(Φ_PQ+s𝒬_+) ≤ CB_ε+|∫∫_ΩsQ(Φ_{PP}div V+Φ_{VV}:D)|+|∫∫_Ωs𝒩|.
As s = ½∂_t(s²) and s = 0 for t = ε, Lemma 2 gives
 ∫∫_Ωs𝒩 = ½∫_Js²𝒩|_{t=2}dx−½∮_{lateral}s²Y_3·ν−½∫∫_Ωs²𝓔_3.
The boundary terms are ≤ C∮s²|F|^{q−2}|DF|² ≤ C∮|F|^q ≤ C. By Lemma 1(b), (c) therefore
 ∫∫_Ω(|F|^{q−1}Q+s|F|^{q−2}(|∇P|²+|D|²)) ≤ C_1B_ε+C_1∫∫_Ω(s|F|^{q−2}Q|DF|+s²|F|^{q−3}|DF|³). (3.3)
On the left side we may replace |∇P|²+|D|² by |DF|² (with another constant): (∂_tP)² = (div V+Q)² ≤ 2n|D|²+2Q², and s|F|^{q−2}Q² ≤ C_0|F|^{q−1}Q.
*Outside 𝔅* either t|DF| ≤ ε_1P ≤ ε_1|F|, or |V| > KP and t|DF| ≤ C_0P ≤ (C_0/K)|F|. So with ε_2 = max(ε_1,C_0/K) the last integrand in (3.3) is ≤ ε_2(|F|^{q−1}Q+s|F|^{q−2}|DF|²). If ε_1 and 1/K are small, depending on n and m, this part is absorbed by the left side (all integrals over Ω are finite).
*On 𝔅* the last integrand is ≤ C|F|^{q−2}P²/t+C|F|^{q−3}P³/t ≤ CP^q/t, because t(|DF|+Q) ≤ C_0P, P ≤ |F| and q < 2. This part is ≤ Cb. ∎

*End of the proof.* The proof of [A4, Proposition 7] uses only [A4, Lemma 1, (3.6), (3.7)], and (3.7) is (3.2) with b = 0. We repeat Steps 1–3 of that proof with (3.1), (3.2), that is with B_ε+b in place of B_ε. The result is
 ∫_Jp log p(x,ε)dx ≤ C(B_ε+b), and for ε → 0 ∫_Jf log f dx ≤ C(1+b+∫_{I^*}(f+|T(f)|^{1/m})dx).
As at the end of [A4, Proposition 7] this is the assertion. ∎

---

## 4. Flat functions make small steps

**Lemma 5.** *For every ε_1 > 0 there are η_0, t_0 ∈ (0,1), depending on n, m, ε_1, such that: if σ̃ > 0 is continuous and η_0-flat on ℝⁿ, I = (−1,1)ⁿ, f = σ̃1_{I^*}, then t|DF(x,t)| ≤ ε_1P(x,t) for x ∈ I^∘, 0 < t ≤ t_0.*
Proof. P(x,t) = ∫t^{−mn}𝒦_0((x−y_1)/t,…,(x−y_m)/t)Πf(y_i)dy with 𝒦_0(z) = (mn−1)(1+|z|²)^{−(mn+1)/2}, z ∈ ℝ^{mn}. Each of the functions t∂_tP, t∂_jP, tD_{ij} has the form
 E(x,t) = ∫t^{−mn}𝒦((x−y_1)/t,…,(x−y_m)/t)Πf(y_i)dy, |𝒦|+|∇𝒦| ≤ C𝒦_0, ∫𝒦dz = 0. (4.1)
For t∂_tP and t∂_jP this is clear (∫t^{−mn}𝒦_0(z/t)dz does not depend on t; 𝒦 is a derivative of 𝒦_0). For V_i the kernel is t^{−mn}G_i(z/t), G_i(z) = (mn−1)Σ_l(z_l)_i(1+|z|²)^{−(mn+1)/2}; so 𝒦 = Σ_l∂_{(z_l)_j}G_i, which is O(|z|^{−mn−1}), and ∫_{|z|<R}𝒦 = O(R^{mn−1}R^{−mn}) → 0.
Let Q_r = {y: |y−x|_∞ < r}, δ_1 = 2^{−k_1}, L = 2^{k_2}, t_0 = 1/(2L), t ≤ t_0. Then Q_{Lt} ⊂ I^*, so f = σ̃ on Q_{Lt}. Note P(x,t) ≥ ct^{−mn}(∫_{Q_t}σ̃)^m.
*Far part.* Two cubes of side r in Q_{2r} (from the partition into 4ⁿ cubes) are connected by at most 3 steps between cubes that touch. So σ̃(Q_{2r}) ≤ 2ⁿ((1+η_0)/(1−η_0))³σ̃(Q_r) ≤ 2^{n+1/(2m)}σ̃(Q_r), if η_0 is small. The part of (4.1) where some y_i ∉ Q_{Lt} is at most
 CΣ_{j≥0}t^{−mn}(2^jL)^{−mn−1}σ̃(Q_{2^{j+1}Lt})^m ≤ CΣ_j(2^jL)^{−1/2}t^{−mn}σ̃(Q_t)^m ≤ CL^{−1/2}P(x,t).
*Near part.* Divide Q_{Lt} into cubes S_k of side δ_1t with the centres y^{(k)}. Replace 𝒦 on S_{k_1}×…×S_{k_m} by its value at the centre; the error is ≤ Cδ_1P(x,t), because |∇𝒦| ≤ C𝒦_0. Any two of the cubes S_k are connected by at most 2L/δ_1 steps. So σ̃(S_k) = σ̃(S_0)(1+O(ω)), where ω → 0 for η_0 → 0 and fixed L, δ_1. Hence the near part is, up to Cδ_1P,
 (δ_1t)^{−mn}σ̃(S_0)^m{δ_1^{mn}Σ𝒦((x−y^{(k_1)})/t,…)+O(ω)} = (δ_1t)^{−mn}σ̃(S_0)^m{∫_{[−L,L]^{mn}}𝒦dz+O(δ_1)+O(ω)},
and the last integral is O(1/L), since ∫𝒦 = 0. As (δ_1t)^{−mn}σ̃(S_0)^m ≤ Ct^{−mn}σ̃(Q_t)^m ≤ CP(x,t) for ω ≤ ½, we get |E| ≤ C(L^{−1/2}+δ_1+ω)P. Choose L, then δ_1, then η_0. ∎

---

## 5. Proof of Theorem 8

Fix ε_1, K from Theorem 7 and then η_0, t_0 from Lemma 5; let σ be η_0-flat, r = mp, N = max_j‖R_j^{(1)}‖, so N ≥ c ([A, (2.7)], where ‖R_1^{(2)}‖ = ‖R_1^{(1)}‖ by symmetry). By flatness σ(S^*) ≤ Cσ(S) for every cube S.

*Step 1. ∫_Iσlog(e+σ/⟨σ⟩_{I^*})dx ≤ CN^{1/m}σ(I) for every cube I.* The class of flat weights and the inequality do not change under translations, dilations and multiplication by constants; so let I = (−1,1)ⁿ. Let φ_δ ≥ 0 be a smooth approximate identity supported in a ball of radius δ < ¼, σ_δ = φ_δ∗σ, f_δ = σ_δ1_{I^*}. σ_δ is continuous, positive and η_0-flat, as a mean value of translates of σ. By Lemma 5 the set 𝔅 of f_δ contains no point with t ≤ t_0. For t_0 < t < 2 [A4, Lemma 1(d)] gives ∫_{I^∘}P^{1/m}dx ≤ C∫f_δ(y)∫_{I^∘}(t+|x−y|)^{−n}dxdy ≤ C∫f_δ. So Theorem 7 gives
 ∫_If_δlog(e+f_δ/⟨f_δ⟩_{I^*})dx ≤ C(∫_{I^*}|T(f_δ)|^{1/m}dx+∫f_δ dx).
By Hölder's inequality, as in [A4, (6.1)], the first integral on the right is ≤ CN^{1/m}‖f_δ‖_{L^r(w)}σ(I^*)^{1/r′}. For δ → 0 f_δ → σ1_{I^*} almost everywhere and in L^r(w), because σ1_{2I^*} ∈ L^r(w), w ∈ A_r, and the maximal operator is bounded on L^r(w). ‖σ1_{I^*}‖_{L^r(w)} = σ(I^*)^{1/r}. With Fatou's lemma on the left side we get ∫_Iσlog(e+σ/⟨σ⟩_{I^*}) ≤ C(N^{1/m}+1)σ(I^*) ≤ CN^{1/m}σ(I).

*Step 2 (a).* Let 𝒮 be finite and ½-thin, Q ∈ 𝒟, E_R = R∖∪{R′ ∈ 𝒮: R′ ⊊ R}. As in [A4, Proposition 8, Step 1]
 Σ_{R∈𝒮,R⊂Q}σ(R) ≤ 2Σ_R∫_{E_R}M^d(σ1_Q)dx ≤ 2∫_QM^d(σ1_Q)dx ≤ C∫_Qσlog(e+σ/⟨σ⟩_Q)dx ≤ C∫_Qσlog(e+σ/⟨σ⟩_{Q^*})dx+Cσ(Q),
because ⟨σ⟩_{Q^*} ≤ C⟨σ⟩_Q. Use Step 1. (Here no boundary layers appear, since flat weights are doubling.)

*Step 3 (b).* The proof of the bounds in [A4, Section 7] uses the certificate only through the inequality m_σ(𝒮) ≤ CN^{1/m}, which is (a). ∎

---

## 6. Remarks

1. *Flat weights can have large characteristics.* For instance σ = Π_{j≤J}(1+ηcos(4^jx_1)) with small η: factors with 4^j ≪ 1/ℓ(S) are almost constant near S, those with 4^j ≫ 1/ℓ(S) have almost no influence on σ(S), so σ is Cη-flat, uniformly in J; and [w]_{A_{mp}} → ∞ for J → ∞.
2. *What remains for general σ* is the bound ∫∫_𝔅P^{1/m}dxdt/t ≤ C(∫_{I^*}|T(f)|^{1/m}+∫f), that is, control of the places where P or V changes by a definite factor within one scale and |V| ≤ KP. For n = 1 and n = m = 2 this follows from an identity or a certificate with sharp constants. By Theorem 7 a counterexample to the packing bound needs functions f = σ1_{I^*} for which this integral is large compared with the right side.
3. For m = 1 no error terms are needed in any dimension: Δ̃(|V|²/p) = 2p|∇̃_{x,t}(V/p)|² for harmonic p > 0 and V, Δ̃ = ∂_t²+Δ, and |∇̃_{x,t}p| ≤ C(1+|V|/p)p|∇̃_{x,t}(V/p)| if ∂_tV = ∇p and div V = −∂_tp. So big jumps are an obstacle for m ≥ 2 only.

**Ledger.** Lemmas 1, 2, 5, Proposition 4, Theorems 7, 8: [proved], not audited. Used: [A4, Lemmas 1, 3, Section 3 (domain), Proposition 7 (Steps 1–3), Section 7]; [A, 2.2, (2.7), Propositions 1, 3(a), 4(a), (b)] through [A4, Section 7].

## 7. The steps an auditor should attack first

1. Lemma 2: the divergence formulas (2.4), (2.5) (`code_A/a5_check.py`), and that all coefficients depend on (x,t) only through F.
2. The splitting (2.3): the sign and size of Q(Φ_{PP}div V+Φ_{VV}:D).
3. Proposition 4: every error term contains one more factor t|DF|/|F| than the main terms; boundary terms; absorption (finite integrals because ε > 0).
4. Lemma 1(c): B ≥ 0 for Re(P+iϱ)^q; the case V = 0.
5. That the proof of [A4, Proposition 7] uses (3.7) only through its right side B_ε.
6. Lemma 5: ∫𝒦 = 0 for the kernel of tD; the order of the choices L, δ_1, η_0; the role of I^∘ (distance ½ to the boundary of I^*).

## 8. Literature

* [A], [A2], [A4] of this folder (md5 of [A4]: 2f073ecb34863606d61ea7bc2b927392).
* E. M. Stein, G. Weiss, Acta Math. 103 (1960): subharmonicity of |F|^q for q ≥ (n−1)/n. Here q = 1/m can be smaller; only small steps are allowed.
* A. K. Lerner, *A characterization of the weighted weak type Coifman–Fefferman and Fefferman–Stein inequalities*, Math. Ann. 378 (2020), 425–446, arXiv:1910.07245, Lemma 2.4: for m = 1, ‖f‖_{L log L,Q}|Q| ≤ C(Σ_j∫_{3Q}|R_j(fχ_Q)|dx+∫_Qf dx) for f ≥ 0 on Q (a local form of the theorem of Stein, Studia Math. 32 (1969), with all Riesz transforms).
* The removal of null forms by a second integration by parts is a standard device (compensated compactness, normal forms); we do not know a source for Theorem 7.
