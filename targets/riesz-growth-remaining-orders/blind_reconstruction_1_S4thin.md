Curated by Paata Ivanisvili

# N055, S4-thin: blind reconstruction 1

Started: 30 December 2026, 06:38 AM PT. Input: EX/blind_inputs/n055_S4thin_statement.md (md5 84b732b0…) and EX/blind_inputs/n055_H5_level2.md (Setting, L1 to L7, statements only). No other report on H5 and no text of the constructor was opened.

**Verdict: S4-thin is PROVED (level 2: L3 to L6 were known as statements).** The proof uses L1 (Theorem W), L2 and S2 of H4 as given.

| Step | Statement | Verdict | Level |
|---|---|---|---|
| A | tools: L1 (Theorem W), L2 (weak limits), S2 of H4; (1.2) is L1 at the scale ϱ | quoted; (1.2) derived | - |
| B | no high points: Lemma B1 (strong push), Lemma B2 (heights) | PROVED, own method | 2 (L3 is in the list, B2 is not) |
| C | the heights improve (Lemma C = L4) | PROVED | 2 |
| D | zero-field measures on ℝ^m of order s ∈ (m,m+1) have a density in L³_loc (Theorem D) | PROVED; coercivity (4.3) quoted from a published paper | own lemma, not in the list |
| E | one block (Lemma E = L5) | PROVED, with Theorem D | 2 |
| F | iteration (Lemma F = L6 with the normalization θ(0,1) >= 1/T) and S4-thin | PROVED | 2 |

L3 is proved only as far as it is needed, near P (6.2(iii)); L7 is not used.

## 0. Plan

m = floor(s), g = s-m in (0,1), P an m-plane. Suppose mu_j -> cH_P.
1. *High points (B).* The normal and the tangential field vanish on supp mu_j. Test the equation near a maximum of |x_perp| - a|x-x_1|^2: the bulk pushes a high point away from P, and the tangential part of the barrier costs only the potential of the other high points. Theorem W gives decay of the mass near the maximum of every polynomial order, and the bound (1) then gives mass 0.
2. *Heights (C).* The heights divided by omega converge to a solution of (-Delta)^{(1+g)/2}h = 0 on R^m of growth < 1+g, so h is affine; B turns this into convergence at every point of the support.
3. *Density (D).* For omega -> 0 the limits are zero-field measures on R^m of order s > m. The cubic form of the orders (m-g, m+g) has the critical exponent for H^m; its error at the cut-off scale is bounded by the oscillation of the density. So the oscillations are summable over the scales, and the limit has a density.
4. *One block (E), iteration (F).* At a density point almost all scales are planar, so the relative height is halved while th_s doubles. After O(log T) blocks this contradicts (1).

## 1. Step A: conventions and tools (quoted)

s > 5 not an integer, s < d-1, m = ⌊s⌋ >= 5, k = m+1, g = s-m ∈ (0,1); al1 = g/4, al2 = g/2, al4 = g/8. K, θ_μ, E_μ(B), ℛ, (LE), "T-flat for (c_0,C_0)", "(δ,ω)-planar along P", μ^{x,r,c}, "planar pair": as in the Setting of `n055_H5_level2.md`. For μ ∈ ℛ and a Borel set B the *field of the charges outside B* is E_B(x) = q_n+F_n(x)+∫_{|y|<n,y∉B}K(x-y)dμ(y), n large; by (LE) it does not depend on n on supp μ∩int B, and for X ∈ Lip_0(int B)
(1.1) ½∬_{B²}K(x-y)·(X(x)-X(y))dμdμ = -∫E_B·X dμ.
In the same way, for r > 0 and all X ∈ Lip_0: ½∬_{|x-y|≤r}K·(X-X')dμdμ = -∫G_r·X dμ, G_r(x) the field of the charges with |x-y| > r. U_r(x) = ∫_{|x-y|≤r}|x-y|^{1-s}dμ(y); Dir_r(φ) = ∬_{|x-y|≤r}|φ(x)-φ(y)|²|x-y|^{-s-1}dμdμ, Dir = Dir_∞. X', φ', … are the values at y.

**(W) Theorem W at the scale ϱ (from L1).** *Let c_0 ∈ (0,1), C_0 >= 1. There are z ∈ (0,1), C_1, T_W with: let μ ∈ ℛ, sup θ_μ <= T^{C_0}, T >= T_W, φ >= 0 Lipschitz with support in a ball B, 0 < ϱ <= 1, and let |x_N-b| <= T^{-c_0} for x ∈ supp μ with dist(x,B) <= ϱ (N = L^⊥, dim L = k). If ϱ >= T^{-c_0/2}, then for 0 < r <= 1*
(1.2) ∫φ²U_{rϱ}dμ <= C_1r^z{∫φ²(ϱ+U_{2ϱ}+ϱ|G_ϱ|)dμ+ϱ²Dir_ϱ(φ)}.
*Proof.* Let 𝖠 be the brace and ν(F) = ϱ^{-s}μ(ϱF). Then θ_ν <= T^{C_0}; the potential, the field and the Dirichlet form of ν are ϱ^{-1}U, G_ϱ and ϱ^{1-s}Dir_ϱ. So (w0)–(w3) of L1 hold for (ϱ^{s+1}/(2𝖠))^{1/2}φ(ϱ·). *(w4):* put w = x_N-b, |w| <= Y_N = T^{-c_0}, and test with X = φ²w. Since
 (w-w')·(φ²w-φ'²w') >= ½(φ²+φ'²)|w-w'|²-|φ-φ'|(φ+φ')|w-w'|Y_N >= ¼(φ²+φ'²)|w-w'|²-2Y_N²|φ-φ'|²,
we get ∬_{|x-y|≤ϱ}φ²|w-w'|²|x-y|^{-s-1}dμdμ <= C{Y_N²Dir_ϱ(φ)+Y_N∫φ²|G_ϱ|dμ}. After the scaling the left side of (w4) is <= C{(Y_N/ϱ)²+Y_N/ϱ} <= CT^{-c_0/2} <= T^{-c_0/4}. So L1 with n = k and c_0/4 gives (1.2). ∎

**(L2)** of the level 2 list is used as stated.

## 2. Step B: no high points

**Lemma B1 (small mass under a strong push).** *Let c_0, E_0, ϱ_0 ∈ (0,1), C_0, C_E >= 1. There are T_*, ε_* > 0: let μ ∈ ℛ, T >= T_*, sup θ_μ <= T^{C_0}, B = B(x_1,ϱ_0), |x_N-b| <= T^{-c_0} on supp μ∩B, let e be a unit vector with e·E_B >= E_0 and |E_B| <= C_E on supp μ∩B(x_1,ϱ_0/2), and μ(B)+E_μ(B) <= ε_*. Then x_1 ∉ supp μ.*
*Proof.* h(ϱ) = μ(B(x_1,ϱ)), 𝖡(ϱ) = ∫_{B(x_1,ϱ)}(ϱ+U_ϱ)dμ, 16ϱ <= ϱ_0. The charges of B at distance > ϱ from a point of B(x_1,4ϱ) have there a field <= CΣ(ϱ), Σ(ϱ) = Σ_{i>=0}(2^iϱ)^{-s}h(min(2^{i+3}ϱ,ϱ_0)).
(i) Test (1.1) with X = φ²e, φ = 1 on B(x_1,ϱ), φ = 0 off B(x_1,2ϱ), Lipschitz constant 1/ϱ: E_0∫φ²dμ <= Cϱ^{-1}∫_{B(x_1,3ϱ)}U_ϱdμ+CΣ(ϱ)∫φ²dμ. So ϱh(ϱ) <= C∫_{B(x_1,3ϱ)}U_ϱdμ if Σ(ϱ) <= cE_0.
(ii) Use (1.2) with φ = 1 on B(x_1,3ϱ), φ = 0 off B(x_1,4ϱ): for ϱ >= T^{-c_0/2}, ∫_{B(x_1,3ϱ)}U_{rϱ}dμ <= Cr^z𝖡(8ϱ), since ϱ²Dir_ϱ(φ) <= C∫_{B(x_1,5ϱ)}U_ϱdμ and |G_ϱ| <= C_E+CΣ(ϱ) <= C on supp φ.
(iii) U_ϱ <= U_{rϱ}+(rϱ)^{1-s}h(4ϱ) on B(x_1,3ϱ) and h(8ϱ) <= 𝖡(8ϱ)/ϱ. So 𝖡(ϱ) <= C{r^z+r^{1-s}ϱ^{-s}h(8ϱ)}𝖡(8ϱ).
Let p >= 3(s+2), Cr_p^z = 2^{-p-1}, ϱ_i = 8^{-i}ϱ_0/2. By induction 𝖡(ϱ_i) <= 2^{-pi}𝖡(ϱ_0/2) as long as ϱ_i >= T^{-c_0/2}: then h(ϱ_i) <= ϱ_i^{-1}2^{-pi}Cε_*, so ϱ_i^{-s}h(ϱ_i) and Σ(ϱ_i) are <= C(p,ϱ_0)ε_*, and the conditions of (i), (iii) hold if ε_* is small. At the last scale, ϱ_i ~ T^{-c_0/2}, h(ϱ_i) <= C(p,ϱ_0)T^{c_0/2-pc_0/6}. For p = p(s,c_0,C_0) large, [B1, Lemma 5] applies to T^{-C_0}μ (which has θ <= 1; the push is T^{-C_0}E_0/2) in this ball, and gives h(ϱ_i/4) = 0. ∎

**Lemma B2 (heights).** *Let c_0 ∈ (0,1), κ ∈ (0,1/4], C_0, C_E >= 1, r_κ = √κ/4. There are Λ_*, T_*, ε_* > 0 with the following property. Let μ ∈ ℛ, T >= T_*, B = B(0,3), and*
(h0) sup θ_μ <= T^{C_0}, and |x_N-b| <= T^{-c_0} on supp μ∩B(0,4) for some L, dim L = k;
(h1) ζ: ℝ^d → ℝ^{d-m} is affine, ζ(x)-ζ(y) = Y^{-1}J(x-y), 0 < Y <= 1, |J| <= 2, and |ζ| <= 1 on supp μ∩B(0,4);
(h2) |E_B(x)| <= C_E and |J E_B(x)| <= C_EY for x ∈ supp μ∩B(0,5/2);
(h3) ∫_{|y-x|<r_κ,|ζ(y)|≤κ/4}|x-y|^{-s-1}dμ(y) >= Λ_* for x ∈ supp μ∩B(0,5/2);
(h4) μ(B) <= C_E, and μ(𝐇)+∬_{𝐇²}|x-y|^{1-s}dμdμ <= ε_* for 𝐇 = {x ∈ supp μ∩B: |ζ(x)| > κ/4}.
*Then |ζ| < κ on supp μ∩B(0,1).*

*Proof.* Suppose x_1 ∈ supp μ∩B(0,1), |ζ(x_1)| >= κ. *All points below lie in supp μ.*

**(a) The barrier.** |ζ(x)|-|x-x_1|² is <= 0 for x ∈ B, |x-x_1| >= 1. So on supp μ∩B it has a maximum M_1 >= κ at some x_2, |x_2-x_1| < 1. Put
 Ψ(x) = |ζ(x)|-|x-x_1|²-|x-x_2|², Φ_ϱ = (Ψ-t_ϱ)_+, t_ϱ = M_1-ϱ², D_ϱ = {x ∈ B: Ψ(x) > t_ϱ}.
As Ψ <= M_1-|x-x_2|² on supp μ∩B, we have D_ϱ ⊂ B(x_2,ϱ) and Φ_ϱ <= ϱ². Let 0 < ϱ <= ϱ_0 := √κ/2 <= 1/4; then |ζ| > 3κ/4 on D_ϱ, so D_ϱ ⊂ 𝐇. Let η be a cut-off, η = 1 on B(x_2,1/4), supp η ⊂ B(x_2,1/2) ⊂ B(0,5/2), and
 X(x) = η(x)Φ_ϱ(x){Jᵀζ̂(x)-2Y(x-x_1)-2Y(x-x_2)}, ζ̂ = ζ/|ζ|.
X is Lipschitz with compact support, and η = 1 where Φ_ϱ ≠ 0 on supp μ∩B. Since 2(x-y)·(x-c) = |x-c|²-|y-c|²+|x-y|² and (ζ(x)-ζ(y))·ζ̂(x) >= |ζ(x)|-|ζ(y)|,
(2.1) Y^{-1}(x-y)·X(x) >= Φ_ϱ(x){Ψ(x)-Ψ(y)-2|x-y|²} for x, y ∈ B.
*(The tangential part of the barrier costs only the second order term 2|x-y|²: this uses that the whole field vanishes, not only its normal part.)*

**(b) The basic inequality.** For x ∈ D_ϱ split the y with |x-y| < r_κ into 𝐋_x = {Ψ(y) <= Ψ(x)-4|x-y|²} and the rest 𝐇_x. For y ∈ 𝐇_x, |ζ(y)| >= Ψ(y) > 3κ/4-4r_κ² = κ/2, so 𝐇_x ⊂ 𝐇. Let
 Λ_ϱ(x) = ½∫_{𝐋_x∖D_ϱ}(Ψ(x)-Ψ(y))|x-y|^{-s-1}dμ(y), 𝒰_ϱ(x) = ∫_{D_ϱ∪𝐇_x}|x-y|^{1-s}dμ(y),
 𝒜(ϱ) = Dir(Φ_ϱ)+∫Φ_ϱ(1+Λ_ϱ+𝒰_ϱ)dμ (Φ_ϱ restricted to B).
*Claim:* (2.2) 𝒜(ϱ) <= C_5∫Φ_ϱ𝒰_ϱdμ for 0 < ϱ <= ϱ_0, *C_5 absolute, if Λ_* >= Λ_*(κ,C_E).*
Insert X in (1.1), divide by Y and use (2.1). Pairs in D_ϱ² give (Φ-Φ')²-2(Φ+Φ')|x-y|². For x ∈ D_ϱ, y ∉ D_ϱ we have Ψ(y) < Ψ(x); so y ∈ 𝐋_x gives at least ½Φ(Ψ(x)-Ψ(y)), and every other y at least -2Φ|x-y|². Hence
 ½∬_{D_ϱ²}(Φ-Φ')²|x-y|^{-s-1}dμdμ+∫ΦΛ_ϱdμ <= 2∫Φ𝒰_ϱdμ+(2r_κ^{1-s}μ(B)+6C_E)∫Φdμ,
because |Y^{-1}E_B·X| <= Φ(C_E+5C_E). By (h3) Λ_ϱ >= κΛ_*/4: a point y with |ζ(y)| <= κ/4, |x-y| < r_κ has Ψ(x)-Ψ(y) >= κ/2 > 4|x-y|². So for large Λ_* the last term and ∫Φdμ are absorbed by ½∫ΦΛ_ϱ. For the pairs x ∈ D_ϱ, y ∉ D_ϱ in Dir(Φ_ϱ): Φ(x)² <= Φ(x)(Ψ(x)-Ψ(y)), which is part of Λ_ϱ for y ∈ 𝐋_x and <= 4Φ|x-y|² for y ∈ 𝐇_x; for |x-y| >= r_κ, Φ² <= Φ, and r_κ^{-s-1}μ(B) is absorbed, too. ∎

**(c) The mass near the maximum decays fast.** *For every p >= s+2 there is ε_* = ε_*(p,κ,…) such that 𝒜(2^{-i}ϱ_0) <= 2^{-pi}𝒜(ϱ_0) as long as 2^{-i}ϱ_0 >= T^{-c_0/2}, T >= T(p).*
*Proof.* Let h(ϱ) = μ(D_ϱ∩𝐇) for all ϱ > 0 (D_ϱ ⊂ B(x_2,ϱ) for all ϱ). For ϱ <= ϱ_0, Φ_ϱ >= ¾ϱ² on D_{ϱ/2}; so
(2.3) h(ϱ/2) <= 2ϱ^{-2}∫Φ_ϱdμ <= 2ϱ^{-2}𝒜(ϱ), Φ_{ϱ/2} <= ¼ϱ²1_{D_{ϱ/2}} <= ϱ^{-2}Φ_ϱ².
*Potential.* Let x ∈ D_{ϱ/2}, y ∈ D_{ϱ/2}∪𝐇_x. If |x-y| <= 4ϱ, then Ψ(y) > M_1-ϱ²-64ϱ², so y ∈ D_{9ϱ}∩𝐇; if 2^iϱ <= |x-y| < 2^{i+1}ϱ, i >= 2, then y ∈ D_{2^{i+3}ϱ}∩𝐇. So for 0 < r <= 1
(2.4) 𝒰_{ϱ/2}(x) <= U_{rϱ}(x)+C𝔣(ϱ,r), 𝔣(ϱ,r) = (rϱ)^{1-s}h(16ϱ)+Σ_{i>=2}(2^iϱ)^{1-s}h(2^{i+3}ϱ).
If 𝔣(ϱ,r) is small (depending on C_5), the last term is absorbed in (2.2) at the scale ϱ/2, and by (2.3)
 𝒜(ϱ/2) <= 2C_5∫Φ_{ϱ/2}U_{rϱ}dμ <= Cϱ^{-2}∫Φ_ϱ²U_{rϱ}dμ.
Now use (1.2) with φ = ηΦ_ϱ, T^{-c_0/2} <= ϱ <= ϱ_0. On D_ϱ
 ϱ+U_{2ϱ}+ϱ|G_ϱ| <= C{1+C_E+r_κ^{1-s}μ(B)+Λ_ϱ+𝒰_ϱ} <= C_κ(1+Λ_ϱ+𝒰_ϱ):
a charge y ∈ B with |x-y| > ϱ gives at most ϱ|x-y|^{-s} <= |x-y|^{1-s} to ϱ|G_ϱ|, and for y ∈ 𝐋_x∖D_ϱ, |x-y|^{1-s} <= ¼(Ψ(x)-Ψ(y))|x-y|^{-s-1}. As Φ_ϱ² <= ϱ²Φ_ϱ, the brace in (1.2) is <= C_κϱ²𝒜(ϱ). So
(2.5) 𝒜(ϱ/2) <= C_6r^z𝒜(ϱ), if 𝔣(ϱ,r) <= c_6.
Choose r_p with C_6r_p^z = 2^{-p}. Let ϱ_i = 2^{-i}ϱ_0 and suppose the claim for the indices <= i. By (2.2) and (h4) 𝒜(ϱ_0) <= C_5ε_*, so by (2.3) h(ϱ_{l+1}) <= Cϱ_l^{-2}2^{-pl}ε_* for l <= i, and always h <= ε_*. Hence 𝔣(ϱ_i,r_p) <= C(p,κ)ε_*Σ_{l>=0}2^{l(s+1)-pl} <= C'(p,κ)ε_* <= c_6 for small ε_*. ∎

**(d) Conclusion.** Let ϱ_{i_*} be the last radius >= T^{-c_0/2} and ϱ = ϱ_{i_*}/8. For x ∈ D_{ϱ/2} let 𝖠 be the set of the y ∈ D_{ϱ/2}∪𝐇_x with |x-y| <= 4ϱ. As in (2.4) μ(𝖠) <= h(16ϱ) = h(2ϱ_{i_*}) <= C(p,κ)T^{c_0-pc_0/2}. Since θ_μ <= T^{C_0},
 ∫_𝖠|x-y|^{1-s}dμ(y) <= CT^{C_0}μ(𝖠)^{1/s} <= T^{-1} for p = p(s,c_0,C_0) large, T >= T_*.
The other y contribute at most C'(p,κ)ε_* to 𝒰_{ϱ/2}(x), as in (c). So C_5𝒰_{ϱ/2} <= ½ on D_{ϱ/2}, and (2.2), which does not need thinness, gives ∫Φ_{ϱ/2}dμ <= 𝒜(ϱ/2) <= ½∫Φ_{ϱ/2}dμ, that is, ∫Φ_{ϱ/2}dμ = 0. But Φ_{ϱ/2} is continuous, Φ_{ϱ/2}(x_2) = ϱ²/4 > 0 and x_2 ∈ supp μ. This contradiction proves Lemma B2. (First p is chosen, then r_p, ε_*, T_*.) ∎

## 3. Step C: the heights improve (L4)

**Lemma C.** *Let A >= 1, c_0 ∈ (0,1), C_0 >= 1. There are δ_0, ω_1 ∈ (0,1), T_5, depending on d, s, c_0, C_0, A: if μ ∈ ℛ is T-flat for (c_0,C_0), T >= T_5, and (δ_0,ω)-planar along P, 0 < ω <= ω_1, then there is an m-dimensional subspace P' with*
(3.1) |x_{⊥'}| <= ½2^{-al1}ω2^{i(1+al2)} for x ∈ supp μ, |x| <= 2^{i-1}, i = 0,1,2,….
*Consequently, if (0,1) is replaced by the pair (0,½), the heights are bounded with 2^{-al1}ω in place of ω.*

*Proof.* Otherwise there are μ_j, T_j → ∞, δ_j → 0, ω_j → 0 for which (3.1) fails for every P'; after rotations P_j = P. Then μ_j → H_P weakly. Let 2^{I_j} be the radius of (c); 2^{I_jal2} >= 1/ω_j. By (c), L2 applies with al = g-al4; so for every R and j >= j(R), with C_R independent of j,
(3.2) ∬_{B(0,R)²,|x-y|≤r}|x-y|^{1-s}dμ_jdμ_j <= C_Rr^z, 0 < r <= 1.
Put h_j(x) = x_⊥/ω_j on supp μ_j; |h_j| <= 2^{i(1+al2)} on B(0,2^i).

**Far charges.** For |x| <= R, n = 2^{I_j}: |F_n(x)| <= CR∫_{|y|>=n}|y|^{-s-1}dμ_j <= CRω_j². The normal part of the field of the charges 2R <= |y| < n at x is at most
 Σ_{2^i>=R}C2^{-i(s+1)}ω_j2^{(i+1)(1+al2)}A2^{(i+1)(m+al4)} <= Cω_jR^{-(g-al2-al4)}, since s+1 = m+1+g and al2+al4 < g.
*So for j >= j(R)* (3.3) the normal part of the field of the charges outside B(0,2R) is (q_n)_⊥+O(ω_jR^{-3g/8}) on B(0,R).

**Energy of the heights.** N_j(R) := ∬_{B(0,R)²}|x_⊥-y_⊥|²|x-y|^{-s-1}dμ_jdμ_j. Test with X = χ²x_⊥, χ a cut-off between B(0,R) and B(0,2R), as in the proof of (W): N_j(R) <= C_R(ω_j²+|q_⊥|ω_j), q = q_n. Test with X = χ'e, e = q_⊥/|q_⊥|, χ' a cut-off between B(0,R/2) and B(0,3R/4), in (1.1) for B(0,R): |q_⊥| <= C_R(N_j(R)^{1/2}+ω_j), by the Cauchy–Schwarz inequality and ∫χ'dμ_j >= c. Hence
(3.4) |q_⊥| <= C_Rω_j, N_j(R) <= C_Rω_j². With X = χ'e, e ∈ P, we get |q_P| <= C_R.

**The limit of h_j.** By (3.4) and s+1-m = 1+g, for every small fixed r and every partition of B(0,R)∩P into cubes Q of side r (thickened in the normal directions)
 Σ_Q∫_Q|h_j-⟨h_j⟩_Q|²dμ_j <= Σ_Qμ_j(Q)^{-1}(Cr)^{s+1}∬_{Q²}|h_j-h_j'|²|x-y|^{-s-1}dμ_jdμ_j <= C_Rr^{1+g} (j >= j(r,R)).
So a subsequence converges in the strong L² sense: there is h ∈ L^∞_loc(P;P^⊥), |h| <= 2^{i(1+al2)} on B(0,2^i), with lim_j∫_{B(0,R)}|h_j-ψ|²dμ_j = ∫_{B(0,R)∩P}|h-ψ|²dH_P for all continuous ψ and almost all R.

**The limit equation.** Let φ ∈ C_c^∞(ℝ^d;P^⊥), supp φ ⊂ B(0,R'). Divide (LE) for X = φ by ω_j:
 ½∬_{B(0,n)²}|x-y|^{-s-1}(h_j(x)-h_j(y))·(φ(x)-φ(y))dμ_jdμ_j = -∫(q_⊥/ω_j)·φ dμ_j+O(ω_j).
The pairs with |x-y| < τ contribute at most C(N_j/ω_j²)^{1/2}(∬_{|x-y|<τ}|x-y|^{1-s})^{1/2} <= C_Rτ^{z/2} by (3.2), (3.4), those with |y| > R at most CR^{-3g/8}. For the others use h_jμ_j → hH_P. With q_⊥/ω_j → q' (subsequence) we get
 ½∬_{P²}(h(x)-h(y))·(φ(x)-φ(y))|x-y|^{-m-1-g}dxdy = -q'·∫_Pφ, that is, c(-Δ)^{(1+g)/2}h = -q' in the weak sense on P = ℝ^m.
*h is affine.* Put φ_ρ = φ(·/ρ). As |(-Δ)^{(1+g)/2}φ(x)| <= C(1+|x|)^{-m-1-g} and |h| <= C(1+|x|)^{1+al2}, al2 < g,
 ρ^m|q'·∫φ| = c|⟨h,(-Δ)^{(1+g)/2}φ_ρ⟩| <= Cρ^{-1-g}·ρ^{m+1+al2}; so q' = 0 (ρ → ∞).
By approximation the equation holds for all Schwartz functions φ. If ψ is a Schwartz function whose Fourier transform has compact support in ℝ^m∖{0}, then ψ = (-Δ)^{(1+g)/2}φ with a Schwartz function φ, so ⟨h,ψ⟩ = 0. Hence ĥ is supported at 0, h is a polynomial, and 1+al2 < 2 gives h(x) = h_0+ℓx.

**Convergence at every point of the support.** *Claim: sup{|h_j(x)-h_0-ℓx_P| : x ∈ supp μ_j, |x| <= R} → 0 for every R >= 1.*
Apply Lemma B2 to μ̃(F) = R^{-m}μ_j(RF), ζ(x) = (x_⊥-(ω_j/R)h_0-ω_jℓx_P)/Y, Y = C_Rω_j with C_R so large that |ζ| <= 1 on supp μ̃∩B(0,4); J = (x ↦ x_⊥-ω_jℓx_P), and with the constants c_0/2, C_0+1. We check the hypotheses for every κ and j >= j(κ,R). (h0): T_j-flatness. (h1) is clear. (h2): by (3.3), (3.4) the field of the charges outside B(0,3) has a normal part O(C_Rω_j) and is bounded; J changes this by O(ω_j)·|ℓ|. (h4): μ̃(B) <= C; by the strong L² convergence with ψ = h_0+ℓx_P, μ̃(𝐇) → 0, and then the energy of 𝐇 tends to 0 by (3.2): it is <= C_Rr^z+r^{1-s}μ̃(𝐇)² for every r. (h3): for fixed small r_0 < r_κ and all x ∈ supp μ̃∩B(0,5/2) the point x is near P, so μ̃(B(x,r_0)) >= cr_0^m for j >= j(r_0), and the integral in (h3) is at least r_0^{-s-1}(cr_0^m-μ̃(𝐇)) >= c'r_0^{-1-g} for large j. Since r_0 is arbitrary, it exceeds Λ_*. So |ζ| < κ on supp μ̃∩B(0,1). ∎

**End of the proof.** 0 ∈ supp μ_j and h_j(0) = 0; so h_0 = 0. Also |ℓ| <= 1, because |h| <= 1 on B(0,1). Let P'_j = {x_P+ω_jℓx_P}, an m-dimensional subspace. The distance of x to P'_j is at most |x_⊥-ω_jℓx_P|. For |x| <= 2^{i-1} it is always <= ω_j(2^{(i-1)(1+al2)}+2^{i-1}) = ω_j2^{i(1+al2)}(2^{-1-al2}+2^{-1-i·al2}). As 2^{-al2} < 2^{-al1}, this is <= ½2^{-al1}ω_j2^{i(1+al2)} for i >= i_0(g). For i < i_0 the claim with R = 2^{i_0} gives o(ω_j). So (3.1) holds for P'_j and large j, a contradiction. The last statement of the lemma follows by scaling. ∎

## 4. Step D: zero-field measures on ℝ^m of order s ∈ (m,m+1) have a density

[SO] = published paper `reflectionless-growth-all-radii`; [B3] = my report `n055_R3_blind_reconstruction.md`; [Ref] = `targets/reflectionless-square-function/constructor_A.md`.

**Theorem D.** Let m >= 3 be an integer, m < s < m+1, g = s-m, K = K_s, and let ν >= 0 be a measure on ℝ^m with
(D1) ν(B(0,ρ)) <= C_1ρ^{s-a} for ρ >= 1, with some a > 0;
(D2) for one b ∈ (0,2) and every ρ >= 1: ∬_0^∞(r^{-s}ν_ρ(B(x,r)))²r^b(dr/r)dν_ρ(x) < ∞, ν_ρ = χ_ρν;
(D3) ∬K(x-y)·(X(x)-X(y))dν(x)dν(y) = 0 for all X ∈ Lip_0(ℝ^m;ℝ^m).
*Then ν = n dx with n ∈ L³_loc(ℝ^m).* (H^m satisfies all hypotheses, (D2) for b > 2g.)

**Notation.** p_σ heat kernel on ℝ^m, q_σ = p_σ∗q; ω = χν, ν' = χ_{16}ν; G(σ) = ‖∇ω_σ‖_{L³}, non-increasing; a_κ(σ) = σ^{(1-κ/3)/2}G(σ), I_κ(τ) = ∫_τ^∞a_κ³dσ/σ, I_κ[q] = ∫_0^∞σ^{(3-κ)/2}‖∇q_σ‖_3³dσ/σ. By scaling it is enough to show ω = n dx, n ∈ L³. We may assume b > 2g in (D2). By (D2) and the Cauchy–Schwarz inequality the energies ∬_{B(0,ρ)²}|x-y|^{1-s}dνdν are finite.

**4.1. Boundary function.** V^χ(x) = ∫K(x-y)(χ(y)-χ(x))dν(y) converges absolutely ω-a.e. and a.e. (|x-y|^{1-s} near x; (D1) at infinity). (D3) for χ²X gives, for bounded Lipschitz X,
(4.1) ⟨𝒱,X⟩ := ½∬K(x-y)·(X(x)-X(y))dωdω = ∫X·V^χdω.

**4.2. b can be lowered to 2g.** *∬_0^∞(r^{-s}ω(B(x,r)))²r^{b'}(dr/r)dω < ∞ for every b' ∈ (2g,2).*
*Proof.* This is [B3, 2.2] with K_s in place of K_k; there κ = -b'. The order enters only through |K| <= |x|^{-s}, |∇K| <= C|x|^{-s-1}, and through the square functions: [Ref, Theorem 4] is used in ℝ^{m+1} ⊃ ℝ^m for the orders (s-b',s), 1 < s-b', s < m+1. (P) holds since s >= (m+1)-3. The proof needs σ = s-b'/2 ∉ ℤ. This is true: σ ∈ (s-1,m) ⊂ (m-1,m) for 2g < b' < 2, uniformly away from m-1, m on compact sets of b'. (As s > m, K∗φ_ε means (1-s)^{-1}∇(|·|^{1-s}∗φ_ε), which is <= Cε^{-s}.) ∎

**4.3.** *For ζ > 0, 0 < σ <= 1: ‖ω_σ‖_3+‖ν'_σ‖_3 <= C_ζσ^{-ζ}, G(σ) <= C_ζσ^{-1/2-ζ}.* By 4.2 with b' = 2g+6ζ, ∫(r^{-m}ω(B(y,r)))²dω(y) <= Cr^{-6ζ}, and ∫ω_σ³dx <= CΣ_le^{-c4^l}∫(σ^{-m/2}ω(B(y,2^l√σ)))²dω(y).

**4.4. The positive form.** Let κ_* = min(g/2,1/4), κ ∈ (0,κ_*], s_1 = m-g+κ ∈ (m-1,m). For q >= 0 smooth, rapidly decreasing with its derivatives, with c_3, c_4 > 0
(4.2) V[q] = K_s∗q = -c_3∫_0^∞v^{-(1+g)/2}∇q_vdv, W[q] = K_{s_1}∗q = -c_4∫_0^∞v^{-(1-g+κ)/2}∇q_vdv.
*There is c_7 = c_7(m,g) > 0 with* (4.3) ∫V[q]·W[q]q dx >= c_7I_κ[q] *for all κ ∈ (0,κ_*].*
*Proof.* The form is symmetric in the two orders. So it is the form 𝒯 of [SO, Section 4] for k = m, lower order s_1 ∈ (k-1,k) and upper order s_1+κ_1 = s, κ_1 = 2g-κ ∈ (0,2); the number κ' = κ_1-2(k-s_1) there is κ. So (4.3) is [SO, Proposition `p:coer`]. Its constant is uniform for κ ∈ (0,κ_*], although s_1 varies with κ: s_1 and κ_1 stay in compact subsets of (m-1,m) and (0,2), the multipliers in [Ref, 3.4] are positive and continuous in (s_1,κ_1,ξ) with uniform asymptotics for ξ → 0, ∞, and the flatness lemma [SO, `l:flat`] does not contain s. ∎

**4.5. The commutator.** Let V_u = V[ω_u]. As in [B3, (2.3)], for bounded smooth X with bounded derivatives and τ > 0
(4.4) ∫ω_τV_τ·X dx = ⟨𝒱,e^{τΔ}X⟩-2lim_{δ→0}∫_δ^τ∫(∂_iω_u∂_iV_u)·e^{(τ-u)Δ}X dxdu
(both ω_u and V_u solve the heat equation; the limit of the boundary term uses only the finite energy, since the mollifications of |x|^{1-s} are <= C|x|^{1-s}, s-1 < m).
For smooth fields let B_Z(f_1,f_2) = ½∬K(x-y)·(Z(x)-Z(y))f_1(x)f_2(y)dxdy; it is symmetric, and ∫(∂_iω_u∂_iV_u)·Z dx = Σ_iB_Z(∂_iω_u,∂_iω_u).
**Lemma 4.1.** *Let v, w > 0, f_1 = ∂_lG_l, ‖f_1‖_3 <= A_1, ‖G‖_3 <= √v A_1, ‖f_2‖_3 <= A_2, ‖Z‖_3 <= A_3, ‖∇Z‖_3 <= w^{-1/2}A_3. Then* |B_Z(f_1,f_2)| <= C w^{-g/2}min{1,(v/w)^{(1-g)/2}}A_1A_2A_3.
*Proof.* Put y = x+z; |K(z)| = |z|^{-m-g}, 0 < g < 1. *First bound:* for |z| < √w use ‖Z-Z(·+z)‖_3 <= |z|w^{-1/2}A_3 and ∫_{|z|<√w}|z|^{1-m-g}dz = Cw^{(1-g)/2}; for |z| > √w use ∫_{|z|>√w}|z|^{-m-g}dz = Cw^{-g/2}. *Second bound, v < w:* write 2B_Z with f_1 at the point x+z and f_2 at x. The part |z| <~ √v is <= Cv^{(1-g)/2}w^{-1/2}A_1A_2A_3. For √v <~ |z| <~ √w (smooth cut-offs) integrate by parts in z, f_1(x+z) = ∂_{z_l}G_l(x+z): it is <= C∫_{|z|>√v}|z|^{-m-g}dz·w^{-1/2}A_3·√vA_1A_2 = Cv^{(1-g)/2}w^{-1/2}A_1A_2A_3. For |z| >~ √w (cut-off η_3) treat Z(x) and Z(x+z) separately. The first one, after an integration by parts, is <= C∫_{|z|>√w}|z|^{-m-g-1}dz·‖G‖_3A_2A_3. The second one is ∫Z f_1·H dy, H = (η_3K)∗f_2 up to sign, ‖H‖_3 <= Cw^{-g/2}A_2, ‖∇H‖_3 <= Cw^{-(1+g)/2}A_2, and Zf_1 = ∂_l(ZG_l)-(∂_lZ)G_l. Both are <= Cw^{-(1+g)/2}√vA_1A_2A_3. And v^{(1-g)/2}w^{-1/2} = w^{-g/2}(v/w)^{(1-g)/2}. ∎
*Claim. With e_0 = min(1/4,(1-g)/2), ϖ(t) = min(t,1/t)^{e_0}, Θ_κ(τ) = ∫_0^∞ϖ(σ/τ)a_κ(σ)³dσ/σ and C_8 independent of κ ∈ (0,κ_*], τ > 0:*
(4.5) ∫V_τ·W[ω_τ]ω_τdx <= ⟨𝒱,W[ω_{2τ}]⟩+C_8Θ_κ(τ).
*Proof.* Use (4.4) with X = W[ω_τ]; e^{(τ-u)Δ}X = Z_u = -c_4∫_0^∞ϱ^{-(1-g+κ)/2}∇ω_{2τ-u+ϱ}dϱ. Write ∂_iω_u = Σ_{j>=0}f_{2^ju}, f_v = ∂_i(ω_v-ω_{2v}) = -∂_l∫_v^{2v}∂_i∂_lω_{v'}dv'; so ‖f_v‖_3 <= CG(v/2) and the potential has the norm <= C√vG(v/2). The field ∇ω_w satisfies the hypothesis on Z with A_3 = CG(w/2). By the symmetry of B_Z let v = 2^ju be the smaller and v' = 2^iv the larger index. Since (1-g+κ)/2 < 1 and G is non-increasing, Lemma 4.1 gives with μ_g(t) = min(1,t^{(1-g)/2})
 |2∫_δ^τ∫(∂_iω_u∂_iV_u)·Z_udxdu| <= CΣ_{i,j>=0}∫_0^τ(du/u)∫_{τ/2}^∞(dw/w)·u·w^{(1-κ)/2}μ_g(v/w)G(v/2)G(v'/2)G(w/2),
because w^{1-(1-g+κ)/2}w^{-g/2} = w^{(1-κ)/2}. This is the double sum in the proof of [B3, (2.4)], with μ_g in place of min(1,t^{1/4}). With G(σ) = σ^{-1/2+κ/6}a_κ(σ) the powers combine to 2^{-j}2^{-i(1/2-κ/6)}(v/w)^{κ/3}, and the rest of that proof (a a'a'' <= a³+a'³+a''³, summation of the weights) gives (4.5) with e_0 in place of 1/4. ∎

**4.6. The boundary term.** *If 0 < 6ζ < 1-κ_*, then |⟨𝒱,W[ω_{2τ}]⟩| <= C_{10} for 0 < τ <= 1, κ ∈ (0,κ_*].*
*Proof.* V^χ_σ := p_σ∗V^χ = ∫k_σ(·,y)dν(y), k_σ(x,y) = ∫p_σ(x-z)K(z-y)(χ(y)-χ(z))dz. As in [B3, 2.6], |∇_xk_σ(x,y)| <= C(√σ+|x-y|)^{-s} for |x-y| <= 12: for |x-y| <= 2√σ put the derivative on p_σ and use ∫p_σ(x-z)|z-y|^{1-s}dz <= Cσ^{(1-s)/2}; otherwise put it on K(z-y)(χ(y)-χ(z)) near z = x. So for |x| <= 4
 |∇V^χ_σ(x)| <= C+CΣ_{2^l√σ<=12}(2^l√σ)^{-g}·(2^l√σ)^{-m}ν(B(x,2^{l+1}√σ)),
and for |x| >= 4 it is <= C|x|^{-s-1} plus a Gaussian term. With 4.3: ‖∇V^χ_σ‖_3 <= C_ζσ^{-g/2-ζ}, 0 < σ <= 1. As in [B3, (2.6)] (V^χ ∈ L¹(ω); in the limit only finite energy is used), for σ <= 1
 |∫V^χ·∇ω_{2σ}dω| = |-½∫(div V^χ_σ)ω_σ²dx+2∫_0^σ∫(∂_iV^χ_u∂_iω_u)·∇ω_{2σ-u}dxdu|
 <= Cσ^{-g/2-3ζ}+CG(σ)∫_0^σu^{-g/2-ζ}u^{-1/2-ζ}du <= C'σ^{-g/2-3ζ},
since g/2+1/2+2ζ < 1 for small ζ. For σ >= 1 the left side is <= Cσ^{-(m+1)/2}. By (4.1), (4.2)
 |⟨𝒱,W[ω_{2τ}]⟩| = c_4|∫_0^∞ϱ^{-(1-g+κ)/2}(∫V^χ·∇ω_{2τ+ϱ}dω)dϱ| <= C∫_0^1ϱ^{-(1-g+κ)/2-g/2-3ζ}dϱ+C = C∫_0^1ϱ^{-1/2-κ/2-3ζ}dϱ+C < ∞. ∎

**4.7. End of the proof of Theorem D.** By definition I_κ[ω_τ] >= cI_κ(2τ). So (4.3), (4.5), 4.6 give
(4.6) I_κ(2τ) <= C_{11}Θ_κ(τ)+C_{12} for 0 < τ <= 1, κ ∈ (0,κ_*]; C_{11} does not depend on κ.
*There is γ_0 > 0 (depending on C_{11}, e_0) such that ∫_0^1σ^{γ_0}a_κ³dσ/σ < ∞ implies I_κ(0) < ∞.* (Absorption as in [B3, 2.7], [SO, `l:reg`].) If I_κ(0) = ∞, then I_κ(2τ) >= 2C_{12}, so I_κ(2τ) <= 2C_{11}Θ_κ(τ), for τ <= τ_2 with some τ_2 <= 1. Multiply by τ^{γ_0} and integrate dτ/τ over (0,τ_2). With 𝒳 = ∫_0^∞a_κ(σ)³min(σ,τ_2)^{γ_0}dσ/σ ∈ (0,∞) the left side is >= cγ_0^{-1}𝒳, and the right side is <= C(e_0)C_{11}𝒳 if γ_0 <= e_0/2. This is false for small γ_0.
Take κ = min(γ_0,κ_*) and ζ < γ_0/6. By 4.3 a_κ(σ)³ <= Cσ^{-κ/2-3ζ}, so ∫_0^1σ^{γ_0}a_κ³dσ/σ < ∞ and I_κ(0) < ∞. As G is non-increasing, G(σ) <= Cσ^{-1/2+κ/6} for σ <= 1. Therefore ‖∂_σω_σ‖_3 = ‖Δω_σ‖_3 <= Cσ^{-1/2}G(σ/2) <= Cσ^{-1+κ/6}, and ω_σ converges in L³ as σ → 0. The limit is a density of ω. ∎

*Remark.* The exponent κ = 0 is the critical one for H^m; the method crosses it because (4.3) sees only the oscillation of the density.

## 5. Step E: one block (L5)

**Lemma E.** *There is A = A(d,s) such that for all c_0 ∈ (0,1), C_0 >= 1, with δ_1 := δ_0(d,s,c_0/2,C_0+1,A) from Lemma C (made smaller than a constant c(m)): for every δ' ∈ (0,δ_1] there are N, ω_0, T_6: if μ ∈ ℛ is T-flat for (c_0,C_0), T >= T_6, and (δ_1,ω)-planar, 0 < ω <= ω_0, then for some x ∈ supp μ, |x| <= 1, and some 1 <= i <= N the pair (x,2^{-i}) is (δ',ω/2)-planar for μ, and θ_μ(x,2^{-i}) >= 2θ_μ(0,1).*

*Proof.* A is chosen in (5.2); it depends on m, g only. If the lemma fails for some δ', there are counterexamples μ_j with N = j, ω_j → 0, T_j → ∞; we may assume P_j = P. By (c), L2 applies (al = g-al4). A subsequence converges weakly to a measure ν, which lies on P ≅ ℝ^m because of (b), and has zero field.

**The limit has a density.** ν satisfies the hypotheses of Theorem D: (D1) by (c), ν(B(0,ρ)) <= Cρ^{m+al4}, m+al4 < s. (D3) is the zero field. (D2): by L2, ∬_{B(0,ρ)²,|x-y|≤r}|x-y|^{1-s}dνdν <= C_ρr^z and r^{-s}ν(B(x,r)) <= C_ρ/r for |x| <= ρ, r <= 1; since r^{1-s}∫ν_ρ(B(x,r))dν_ρ(x) <= C_ρr^z,
 ∬_0^1(r^{-s}ν_ρ(B(x,r)))²r^b(dr/r)dν_ρ(x) <= C_ρ∫_0^1r^{b-1}·r^{-1+z}dr/r < ∞ for b ∈ (2-z,2).
So ν = n dx, n ∈ L³_loc(P). As ν is δ_1-close to H_P, ν(B(0,1)) > 0. Fix x_0 ∈ P, |x_0| < 1, with n_0 := n(x_0) > 0 which is a Lebesgue point of n in the L² sense, and x_j ∈ supp μ_j, |x_j| <= 1, x_j → x_0. Put μ_j^{(i)} = μ_j^{x_j,2^{-i},n_0}. For fixed i, μ_j^{(i)} → ν^{x_0,2^{-i},n_0} weakly (j → ∞), and ν^{x_0,2^{-i},n_0} → H_P for i → ∞.

**(a) and (c) at small scales.** *There is i_2 (depending on ν, x_0) such that for every i >= i_2 and j >= j(i) the measure μ_j^{(i)} has the property (a) with δ_1, and (c) with every ω' >= 2^{-al1·i}ω_j·2^{i_2}; for i >= i(δ') also (a) with δ' and (c) with ω' = ω_j/2.*
(a) is clear (choose i_2 so that ν^{x_0,2^{-i},n_0} is δ_1/2-close to H_P for all i >= i_2). *(c), growth.* Let 2^{i'}, i' >= 0, be the radius and ρ = 2^{i'-i}. E_{H_P}(B(0,ρ)) = C_mρ^{m+1-g}. At the Lebesgue point, for ρ <= ρ_1(x_0),
(5.1) ν(B(x_0,2ρ)) <= C_m'n_0ρ^m, E_ν(B(x_0,2ρ)) <= Cρ^{1-g}∫_{B(x_0,2ρ)}n²dx <= C_m'n_0²ρ^{m+1-g}
(Schur's test for |x-y|^{1-s}, s-1 < m). The energies converge by L2. As 2m+1-s = m+1-g, for ρ <= ρ_1 and j >= j(i)
(5.2) μ_j^{(i)}(B(0,2^{i'})) <= A2^{i'm}, E(B(0,2^{i'})) <= A2^{i'(m+1-g)}, if A := 2C_m'.
For ρ_1 < ρ <= 2^{I_j-1}, (c) for μ_j gives the bounds C(ν,x_0)2^{i'm}max(1,ρ)^{al4} and C(ν,x_0)2^{i'(m+1-g)}max(1,ρ)^{2al4}; they are <= A2^{i'(m+al4)}, A2^{i'(m+1-g+2al4)} for i >= i_2, since 2^{i'} = 2^iρ >= 2^iρ_1max(1,ρ) (ρ_1 <= 1). *(c), the last radius and the tail.* Take I' = I_j+i-1. Then 2^{I'al2} >= 2^{(i-1)al2}/ω_j, and with ∫_{|y|>=2^{I_j}}|y|^{-s-1}dμ_j <= ω_j² and 2^{-I_j(1+g-al4)} <= ω_j² (as (1+g-al4)/al2 > 2)
(5.3) ∫_{|y|>=2^{I'}}|y|^{-s-1}dμ_j^{(i)} <= n_0^{-1}2^{-i(1+g)}·Cω_j².
As al1 < al2 and 2al1 < 1+g, both conditions of (c) hold for the ω' in the claim if i_2 is large, and for ω' = ω_j/2 if i is large.

**(b), the heights.** For x ∈ supp μ_j, |x-x_j| <= 2^{i'}, i' >= 0, we have |x| <= 2^{i'+1} and |(x-x_j)_⊥| <= 2ω_j2^{(i'+1)(1+al2)} <= 8ω_j2^{i'(1+al2)}. Hence μ_j^{(i_2)} satisfies (b) along P with ω^{(i_2)} := 8·2^{i_2}ω_j (for radii 2^{i'}, i' <= i_2, use the bound 8ω_j at the scale 1 and |x'_⊥| = 2^{i_2}|(x-x_j)_⊥|; for larger ones 2^{i_2}·2^{(i'-i_2)(1+al2)} <= 2^{i'(1+al2)}).
Let i_3 > i_2 be fixed, and let j be large. We apply Lemma C (constants c_0/2, C_0+1, A) successively to μ_j^{(i)}, i = i_2,…,i_3-1, with
 ω^{(i)} = 8·2^{i_2}2^{-al1(i-i_2)}ω_j <= ω_1.
Its hypotheses hold: μ_j^{(i)} ∈ ℛ, 0 ∈ supp μ_j^{(i)}; sup θ of μ_j^{(i)} is n_0^{-1}2^{-ig}sup θ_{μ_j} <= T_j^{C_0+1}; |x_N-b| <= 2^iT_j^{-c_0} <= T_j^{-c_0/2} on supp μ_j^{(i)}∩B(0,T_j^{c_0/8}); (a), (c) were shown above; (b) with ω^{(i)} along some m-plane P^{(i)} holds for i = i_2, and Lemma C gives it for i+1 with ω^{(i+1)} = 2^{-al1}ω^{(i)}. So at i = i_3 (b) holds with ω^{(i_3)} <= ω_j/2, if 8·2^{i_2}2^{-al1(i_3-i_2)} <= ½.

**The contradiction.** Choose i_3 so large that this is true, that i_3 >= i(δ'), and that 2^{i_3g}n_0·½ω_m >= 2A, where ω_m = H_P(B(0,1)). For large j the pair (x_j,2^{-i_3}) is (δ',ω_j/2)-planar for μ_j (planar along P^{(i_3)}; |P^{(i_3)}-P| → 0 as j → ∞, so (a) holds along P^{(i_3)}, too; the same remark applies to the intermediate i), and
 θ_{μ_j}(x_j,2^{-i_3}) = 2^{i_3g}n_0μ_j^{(i_3)}(B(0,1)) >= 2A >= 2μ_j(B(0,1)) = 2θ_{μ_j}(0,1).
As i_3 does not depend on j, this contradicts the choice of μ_j for j > i_3. ∎

*Remark.* I do not need that ν is a multiple of H_P; one density point is enough. The bound |P^{(i)}-P| → 0 follows from (b): both planes are within O(ω^{(i)}) of supp μ_j^{(i)}∩B(0,1), which is close to a disc.

## 6. Step F: iteration (L6) and proof of S4-thin

**Lemma F.** *For all c_0 ∈ (0,1), C_0 >= 1 there are δ_1, ω_0 ∈ (0,1), T_0 with: a measure μ ∈ ℛ that is T-flat for (c_0,C_0), T >= T_0, and satisfies θ_μ(0,1) >= T^{-1} is not (δ_1,ω_0)-planar.*
*Proof.* Let A be as in Lemma E. Write δ_1(c,C) for the δ_1 of Lemma E for the constants (c,C), and N(c,C,δ'), ω_0(c,C,δ'), T_6(c,C,δ') for the other numbers. Suppose μ is (δ_1,ω_0)-planar, δ_1 = δ_1(c_0/2,C_0+2), with a small ω_0.
*A chain of pairs.* Let (x_0,r_0) = (0,1). As long as Lemma E can be applied to μ_n := μ^{x_n,r_n,c_n} (c_n is the number in the definition of a planar pair), it gives (x_{n+1},r_{n+1}) with
 |x_{n+1}-x_n| <= r_n, r_{n+1} = 2^{-i_n}r_n, 1 <= i_n <= N, θ_μ(x_{n+1},r_{n+1}) >= 2θ_μ(x_n,r_n), heights ω_{n+1} = ω_n/2.
Then |x_n| <= 2. We have θ_{μ_n}(x,r) = c_n^{-1}r_n^gθ_μ(x_n+r_nx,r_nr), and for (x,r) = (0,1) this is μ_n(B(0,1)) <= A. So
(6.1) sup θ_{μ_n} <= A sup θ_μ/θ_μ(x_n,r_n) <= AT^{C_0+1} <= T^{C_0+2}.
*Stage 1.* While r_n >= T^{-c_0/2}, the measure μ_n is T-flat for (c_0/2,C_0+2): |x_N-b_n| <= T^{-c_0}/r_n on B(0,T^{c_0/8}). Use Lemma E with δ' = δ_1, and let N_1 = N(c_0/2,C_0+2,δ_1). As r_n >= 2^{-N_1n}, we can do n_1 = ⌊c_0log_2T/(4N_1)⌋ steps, and r_{n_1} >= T^{-c_0/4}. Then ω_{n_1} <= 2^{-n_1} <= T^{-c_2}, c_2 := c_0/(8N_1), for large T.
*Stage 2.* Let c_3 = c_2/2. If n >= n_1, then (b) gives for x ∈ supp μ_n, |x| <= T^{c_3/4}: the distance of x to an m-plane is <= CT^{-c_2}T^{(c_3/4)(1+al2)} <= T^{-c_3}. So μ_n is T-flat for (c_3,C_0+2) for every n >= n_1; this no longer uses the thinness of μ. Let δ_2 = min{δ_1,δ_1(c_3,C_0+2)}. At n = n_1 use Lemma E once more with (c_0/2,C_0+2) and δ' = δ_2; r_{n_1} >= T^{-c_0/4} allows it. From then on use Lemma E with (c_3,C_0+2) and δ' = δ_2. For ω_0 small and T >= T_0 (depending on the finitely many constants above) this can be repeated for ever, by (6.1) and ω_n <= ω_0. So θ_μ(x_n,r_n) >= 2^nθ_μ(0,1) for all n, against sup θ_μ < ∞. ∎

**6.2. Proof of S4-thin.** Suppose that μ_j → cH^m|_P weakly. After a translation and division by c we may assume 0 ∈ P, c = 1; (1), (2) hold with C_0+1, c_0/2, and |x| <= T_j^{c_0/8} in (2). C_R denotes bounds that do not depend on j.

**(i) The energies converge.** Let R >= 1. By (3) |F_n| <= C_R on B(0,2R), n = 4R, and the test of (LE) with a cut-off times a unit vector gives |q_n| <= C_R. The test with χ²(x_N-b), as in the proof of (W), gives ∬_{B(0,2R)²}|x_N-y_N|²|x-y|^{-s-1}dμ_jdμ_j <= C_RT_j^{-c_0/2}. So S2 of the H4 statements (n = k), after a dilation, yields with z > 0
(6.2) ∬_{B(0,R)²,|x-y|≤r}|x-y|^{1-s}dμ_jdμ_j <= C_Rr^z for 0 < r <= 1.
Hence E_{μ_j}(B) → E_{H_P}(B) for balls B (also for slightly moving centres), and one may pass to the limit in (1.1).

**(ii) The field near P.** Let f_j = E_{B(0,4)} for μ_j. On B(0,2) f_j is bounded with a bounded Lipschitz constant, by (3); let f_j → f uniformly (subsequence). Put T(x) = -∫_{P∖B(0,4)}K(x-y)dH_P(y); it converges absolutely, as s > m, and is smooth on B(0,3). For x ∈ P, p.v.∫_{P∩B(0,4)}K(x-y)dH_P(y) = T(x) by symmetry. So the limit of (1.1), X ∈ Lip_0(B(0,2)), says f = -T on P∩B(0,2). For x = x_P+z, z ≠ 0, |x| < 2, the full limit field is
(6.3) 𝖤(x) = f(x)+∫_{P∩B(0,4)}K(x-y)dH_P(y) = f(x)+T(x)+c_5|z|^{-g}ẑ = c_5|z|^{-g}ẑ+O(C_3|z|), c_5 = ∫_{ℝ^m}(1+|u|²)^{-(s+1)/2}du > 0,
since f+T is Lipschitz and vanishes at x_P. (The charges near infinity may add a linear field; it vanishes on P.) Fix z_1 ∈ (0,¼] with C_3(2z_1)^{1+g} <= c_5/4.

**(iii) No high points near P (L3).** *For every κ ∈ (0,z_1) and j >= j(κ) there is no x ∈ supp μ_j with |x| <= 1, κ <= |x_⊥| <= z_1.* Otherwise let x^{(j)} be such points, x^{(j)} → x^∞ (subsequence), ϱ_0 = |x^∞_⊥|/4, B_j = B(x^{(j)},ϱ_0). As P does not meet the closure of B_j, μ_j(B_j) → 0, and then E_{μ_j}(B_j) → 0 by (6.2). On B(x^{(j)},ϱ_0/2) the field E_{B_j} of μ_j converges uniformly to 𝖤; there ẑ·e >= 0.9 for e = x^∞_⊥/|x^∞_⊥|, |z| <= 2z_1, so e·𝖤 >= ½c_5|z|^{-g} >= E_0 > 0. Lemma B1 (with c_0/2, C_0+1) gives x^{(j)} ∉ supp μ_j for large j, a contradiction.

**(iv) A planar pair.** Let δ_1, ω_0, T_0 belong to (c_0/4,C_0+2) in Lemma F. Take x_j ∈ supp μ_j, x_j → 0, and for λ ∈ (0,z_1/4) put μ_j^λ = μ_j^{x_j,λ,1}, ω_λ = (4λ/z_1)^{al2}. For fixed λ and j >= j(λ):
- μ_j^λ ∈ ℛ is T_j-flat for (c_0/4,C_0+2); θ(0,1) → H_P(B(0,1)); (a) μ_j^λ → H_P, so it is δ_1-close to H_P.
- (b) with ω_λ: let x' ∈ supp μ_j^λ, |x'| <= 2^i, x = x_j+λx'. If 2^iλ <= z_1/2, then |x_⊥| <= |x| <= z_1, so (iii) with κ = λω_λ/4 gives |x'_⊥| <= 2κ/λ <= ω_λ. If 2^iλ > z_1/2, then |x'_⊥| <= 2^i <= ω_λ2^{i(1+al2)}, because ω_λ2^{i·al2} >= 1.
- (c) with ω_λ: let I be the least integer with 2^I >= z_1/(2λ); then 2^{I·al2} >= 1/ω_λ. For i <= I the masses and energies of B(0,2^i) tend to those of H_P by (i), so they are <= A2^{im}, A2^{i(m+1-g)}. The tail is ∫_{|y|>=2^I}|y|^{-s-1}dμ_j^λ <= λ^{1+g}∫_{|y-x_j|>=z_1/2}|y-x_j|^{-s-1}dμ_j <= C(z_1)λ^{1+g} <= ω_λ² for small λ, since 2·al2 = g < 1+g.
For λ so small that ω_λ <= ω_0 and then j large, μ_j^λ is (δ_1,ω_0)-planar. This contradicts Lemma F. **So S4-thin is proved.** ∎

## 7. Self-check

**Quoted, not proved here.** L1 and L2 of the level 2 list; S2 of the H4 statements (my report `n055_H4_blind_reconstruction.md`); [SO, Proposition `p:coer`] (coercivity, used with the two orders exchanged) and [Ref, Theorem 4, 3.4, 5.1–5.4] in 4.2, 4.4; the schemes of [B3, 2.2, 2.5–2.7] in Step D, where every changed estimate is written out; [B1, Lemma 5] at the end of Lemma B1.

**Order of the constants.** B2: κ, C_E → Λ_* → C_5, C_6 → p (from s, c_0, C_0) → r_p → ε_* → T_*. E: A(m,g) → δ_1 → (by compactness) N, ω_0, T_6. F: (c_0,C_0) → N_1 → c_2, c_3 → δ_2 → ω_0, T_0. There is no circle: δ_2 depends on N_1, which was obtained with δ' = δ_1.

**Checks made.**
1. H^m on P is consistent with every step: it has zero field, a density, planar pairs at all scales. The contradiction comes only from sup θ < ∞ in Lemma F, where θ grows by the factor 2 in each block. So hypothesis (1) is needed.
2. Why thinness is not lost below the scale T^{-c_0}: after stage 1 the heights themselves are <= T^{-c_2} and keep improving (6.1, stage 2).
3. In Lemma B2 the full vector equation is needed. With the normal component alone the barrier would cost |x-y||x-x_2| instead of |x-y|², which is too much in a hole of the bulk.
4. The far charges in S4-thin may produce a linear field (hypothesis (3) does not make the tails small). It vanishes on P by (6.3), and the first dilation λ makes it small.
5. (4.3) was tested numerically for m = 3, g = 0.2, 0.5, 0.8 and five densities: the quotient of the two sides is positive and stable for κ → 0 (`code_n055_S4thin_blind/coercivity_check.py`).
6. Only s > 3, s ∉ ℤ is used (m >= 3 in Theorem D, s > 3 in L1, L2).

**Points to attack.** (2.2) and (2.4) (which charges count as high for a given x); the absorption that leads to (2.5); 4.2 for b' ↓ 2g; Lemma 4.1 and the exponents in 4.6; (5.2) (A must not depend on the measure).

**Finished:** 30 December 2026, 07:11 AM PT (started 06:38 AM PT). Programs: `EX/code_n055_S4thin_blind/`.

