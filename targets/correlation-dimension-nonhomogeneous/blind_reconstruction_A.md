Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): correlation dimension of μ ∗ S_λμ′ for non-homogeneous self-similar measures

Mon 21 Dec 2026 (Pacific time); first version 19:50, final version 20:22. Level 1: only the statements file, the rules file and `targets/ROLES.md` were read. Nothing else of the target folder was opened or listed, no git history, no keyword search of the repository.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1, q = 2 (D(μ)+D(μ′) > 1.3, D_+(μ∗μ′) ≤ 0.987 < 1) | **VALID**, complete proof | §2, §3 |
| Theorem 1, every q > 1 (some weights (p,p,1−2p)) | **VALID**, complete proof; all p < 1/2 close to 1/2 work | §2, §3 |
| Theorem 2 (Hausdorff measures, c ≤ 1/100) | **VALID**, complete proof | §2, §4 |
| Theorem 3 (all pairs incommensurable; drop log(9/8)/(2 log 24)) | **VALID**, complete proof | §2, §5 |
| Numbers in the statements | all confirmed independently | §7 |
| Already in the literature? | **not found**; the question is stated as open in three papers, and the only positive theorem for non-homogeneous systems that I found (Shmerkin–Usuki, 2026) has a hypothesis that all three examples violate. Two caveats in §8 | §8 |

Corrections needed in the statements: none. Comments on the formulation are in §6.

**Idea.** For q > 1 the integral ∫ν(B(x,r))^{q−1}dν sees pieces of ν whose mass is exponentially small in log(1/r). In Theorems 1 and 2 the piece is the resonant subsystem {x/3, (x+2)/3} of μ. In Theorem 3 no single maps resonate, but 16·36 = 24², and the L²-typical words of μ contain the letters 16 and 36 equally often. The type of a word is then a simple random walk, each return of the walk to 0 gives an exact overlap with μ′ that multiplies the number of coincidences by 3/2, and the pinned walk has free energy ½log(9/8) per letter.

The proofs below are self-contained: apart from textbook facts (existence of self-similar measures, mass distribution principle) no external theorem is used.

## 1. Conventions and two elementary facts

Balls B(x,r) are closed. For a finite Borel measure ν with bounded support, q > 1 and r > 0 put I_q(ν,r) = ∫ ν(B(x,r))^{q−1} dν(x), so I_2(ν,r) = 𝒞_ν(r). With open balls one gets a quantity between I_q(ν,r/2) and I_q(ν,r), so D_q^± do not depend on this choice.

**Fact A.** Let ν_e (e in a finite index set) be measures with Σ_e ν_e ≤ ν, where ν_e has mass m_e and is concentrated on a set J_e with diam J_e ≤ r. Then I_q(ν,r) ≥ Σ_e m_e^q.

*Proof.* If x ∈ J_e then J_e ⊂ B(x,r), so ν(B(x,r)) ≥ ν(J_e) ≥ ν_e(J_e) = m_e. Hence I_q(ν,r) ≥ Σ_e ∫ ν(B(x,r))^{q−1} dν_e(x) ≥ Σ_e m_e^{q−1} m_e. ∎

**Fact B.** Let r_n = aκ^n with a > 0, 0 < κ < 1, let β ≥ 0, b > 0, and suppose I_q(ν,r_n) ≥ b κ^{(q−1)βn} for all large n. Then D_q^+(ν) ≤ β.

*Proof.* I_q(ν,·) is non-decreasing. For r_{n+1} ≤ r ≤ r_n we have κ^n ≥ r/a, so I_q(ν,r) ≥ I_q(ν,r_{n+1}) ≥ b(κ·κ^n)^{(q−1)β} ≥ b(κr/a)^{(q−1)β}. Take logarithms and divide by (q−1) log r < 0; let r → 0. ∎

**Words.** For maps f_i(x) = λ_i x + t_i with weights p_i and a finite word u = u_1…u_n put f_u = f_{u_1}∘…∘f_{u_n}, λ_u = Πλ_{u_j}, p_u = Πp_{u_j}, E_u = f_u(E). Iterating μ = Σp_i f_iμ gives μ = Σ_{|u|=n} p_u f_uμ for every n; f_uμ is a probability measure concentrated on E_u.

## 2. Two lemmas

**Lemma 1 (D_q of a strongly separated self-similar measure).** Let the system have m ≥ 2 maps and be strongly separated, all p_i > 0, and q > 1. Then D_q(μ) exists and equals τ/(q−1), where τ > 0 is the unique solution of Σ_i p_i^q λ_i^{−τ} = 1.

*Proof.* The function τ ↦ Σp_i^qλ_i^{−τ} is continuous, strictly increasing, tends to ∞, and at τ = 0 equals Σp_i^q < Σp_i = 1. So τ exists, is unique and positive.
Let δ = min_{i≠j} dist(f_i(E), f_j(E)) > 0 (compactness) and R = diam E > 0. If two words u, u′ are incomparable (neither is a prefix of the other) and w is their longest common prefix, then E_u ⊂ f_w(f_i(E)) and E_{u′} ⊂ f_w(f_j(E)) with i ≠ j, so dist(E_u,E_{u′}) ≥ δλ_w. In particular the sets E_v, |v| = n, are pairwise disjoint and μ(E_u) = p_u.
For 0 < ρ < 1 let 𝒲(ρ) be the set of words u with λ_u ≤ ρ < λ_{u⁻}, where u⁻ is u without its last letter and λ_∅ = 1. Every infinite word has exactly one prefix in 𝒲(ρ). So 𝒲(ρ) is a finite set of pairwise incomparable words, the sets E_u, u ∈ 𝒲(ρ), partition E, and Σ_{u∈𝒲(ρ)} P_u = 1 for every multiplicative weight P_u = ΠP_{u_j} with P_i > 0, ΣP_i = 1. Take P_i = p_i^qλ_i^{−τ}: Σ_{u∈𝒲(ρ)} p_u^qλ_u^{−τ} = 1. Since λ_min ρ < λ_u ≤ ρ and τ > 0,

    (λ_min ρ)^τ ≤ Σ_{u∈𝒲(ρ)} p_u^q ≤ ρ^τ.                                                   (1)

*Upper bound for I_q.* Let 0 < r < δ and ρ = r/δ. For u ≠ u′ in 𝒲(ρ) the common prefix w is a prefix of u⁻, so λ_w ≥ λ_{u⁻} > ρ and dist(E_u,E_{u′}) > r. So μ(B(x,r)) ≤ p_u for x ∈ E_u, and I_q(μ,r) ≤ Σ_{u∈𝒲(ρ)} p_u^q ≤ (r/δ)^τ.
*Lower bound for I_q.* Let 0 < r < R and ρ = r/R. Then diam E_u = λ_uR ≤ r for u ∈ 𝒲(ρ), and Fact A with ν_u = p_uf_uμ and (1) give I_q(μ,r) ≥ (λ_min r/R)^τ.
So log I_q(μ,r)/log r → τ. ∎

*Examples.* For the Cantor measure 2·2^{−q}3^τ = 1, so D_q(μ′) = log 2/log 3 for every q > 1. If p_i = λ_i^s for all i (natural weights), the equation for q = 2 is Σλ_i^{2s−τ} = 1 = Σλ_i^s, so D(μ) = s.

**Lemma 2 (a resonant subsystem of large weight).** Let 0 < p ≤ 1/2 and let μ be a self-similar probability measure on [0,1] whose system contains the maps f_1(x) = x/3 and f_2(x) = (x+2)/3, each with weight p; the other maps and weights are arbitrary. Let μ′ be the Cantor measure. Then for every q > 1

    D_q^+(μ ∗ μ′) ≤ β_q(p) := [ q log(2/p) − log(2+2^q) ] / ( (q−1) log 3 ),      β_2(p) = log(2/(3p²))/log 3.

*Proof.* For u ∈ {1,2}^n, f_u(x) = 3^{−n}x + 2Σ_{j≤n} ε_j3^{−j} with ε_j = 0 if u_j = 1 and ε_j = 1 if u_j = 2. Keeping only the words in {1,2}^n we get μ ≥ p^n Σ_{u∈{1,2}^n} f_uμ, and μ′ = 2^{−n}Σ_{v∈{1,2}^n} f_vμ′. Hence

    ν := μ ∗ μ′ ≥ (p/2)^n Σ_{u,v∈{1,2}^n} (f_uμ) ∗ (f_vμ′).

The term (u,v) is a probability measure on J_e = 2Σ_j e_j3^{−j} + [0, 2·3^{−n}], where e = ε(u)+ε(v) ∈ {0,1,2}^n. Let ν_e be (p/2)^n times the sum of the terms with the given e. There are 2^{#{j : e_j = 1}} of them, so ν_e has mass m_e = (p/2)^n 2^{#{j : e_j=1}}. Fact A with r_n = 2·3^{−n} gives

    I_q(ν, r_n) ≥ Σ_{e∈{0,1,2}^n} m_e^q = [ (p/2)^q (1 + 2^q + 1) ]^n = 3^{−(q−1)β_q(p)n}.

Moreover β_q(p) ≥ 0, because (p/2)^q(2+2^q) ≤ 4^{−q}(2+2^q) ≤ 1. Fact B with κ = 1/3 finishes the proof. ∎

## 3. Theorem 1

The maps x/3, (x+2)/3, x/4+3/8 send [0,1] onto [0,1/3], [2/3,1], [3/8,5/8]. So E ⊂ [0,1] and the images are pairwise disjoint; the same holds for the Cantor system. If log 4/log 3 = a/b with integers a, b ≥ 1, then 4^b = 3^a, impossible.

**q = 2, p = 19/40.** By Lemma 1, D(μ) and D(μ′) exist, D(μ′) = log 2/log 3 > 0.63 (because 2^100 > 3^63), and D(μ) is the root of the increasing function g(D) − 1, g(D) = 2p²3^D + (1/400)4^D. Since 3^{0.7} < 2.16 (3^7 = 2187 < 2.16^{10} = 2210.7…) and 4^{0.7} < 2.64 (4^7 = 16384 < 2.64^{10} = 16445.…), g(0.7) < 0.45125·2.16 + 0.0025·2.64 < 0.982 < 1. So D(μ) > 0.7 and D(μ)+D(μ′) > 1.33 > 1.3.
By Lemma 2, D_+(μ∗μ′) ≤ β_2(19/40) = log(3200/1083)/log 3. This is < 1 because 3200 < 3249 = 3·1083. It is < 0.987 because 3200/1083 < 2.9548 and 3^{0.987} = 3·e^{−0.013 log 3} > 3/1.0145 > 2.957 (log 3 < 1.0987, e^{0.0142831} < 1.0145). So D_+(μ∗μ′) ≤ 0.987 < 1 = min(D(μ)+D(μ′),1).

**General q > 1.** Let p ↑ 1/2.
(i) β_q(p) → β_q(1/2) = log( 4^q/(2+2^q) ) / ((q−1) log 3). This is < 1 iff 4^q < 3^{q−1}(1+2^q+1), i.e. iff (4/3)^q < (1^q+2^q+1^q)/3, which is the strict Jensen inequality for t^q and the non-constant values 1, 2, 1.
(ii) By Lemma 1, D_q(μ) = τ_p/(q−1) with 2p^q3^{τ_p} + (1−2p)^q4^{τ_p} = 1. Fix ε ∈ (0,(q−1)log 2/log 3) and τ = (q−1)log 2/log 3 − ε. Then 2p^q3^τ + (1−2p)^q4^τ → 2^{1−q}3^τ = 3^{−ε} < 1, so τ_p > τ for p close to 1/2. As ε is arbitrary, liminf_{p→1/2} (D_q(μ)+D_q(μ′)) ≥ 2 log 2/log 3 = log 4/log 3 > 1.
So for every q > 1 there is p_0(q) < 1/2 such that D_q^+(μ∗μ′) < 1 < D_q(μ)+D_q(μ′) for all p ∈ (p_0(q), 1/2). ∎

## 4. Theorem 2

All three maps send [0,1] into [0,1], with images [0,1/3], [2/3,1], [t,t+c] ⊂ (1/3,2/3); so E ⊂ [0,1] and the system is strongly separated. Write λ = (1/3,1/3,c) and let s solve Σλ_i^s = 1.

*s = dim E and 0 < ℋ^s(E) < ∞ (Moran, Hutchinson).* With the notation of Lemma 1, the covers {E_u : u ∈ 𝒲(ρ)} have Σ(diam E_u)^s = R^sΣλ_u^s = R^s, so ℋ^s(E) ≤ R^s. Let m be the self-similar measure with weights λ_i^s. For x ∈ E and r < δ the proof of Lemma 1 gives m(B(x,r)) ≤ m(E_u) = λ_u^s ≤ (r/δ)^s for the u ∈ 𝒲(r/δ) with x ∈ E_u; so ℋ^s(E) ≥ δ^s > 0 by the mass distribution principle.

*μ is self-similar with the weights λ_i^s.* The pieces f_i(E) are disjoint, so for Borel A, ℋ^s(A∩E) = Σ_i ℋ^s(A∩f_i(E)) = Σ_i λ_i^s ℋ^s(f_i^{−1}(A)∩E). In the same way μ′ is the Cantor measure. By Lemma 1 (Examples), D(μ) = s = dim E and D(μ′) = log 2/log 3 = dim C.

*Sum.* 2·3^{−s} = 1 − c^s < 1 gives s > log 2/log 3, so D(μ)+D(μ′) > 2 log 2/log 3 > 1.

*Convolution.* Lemma 2 with p = 3^{−s} < 1/2 gives D_+(μ∗μ′) ≤ log( (2/3)3^{2s} )/log 3 = 2s − 1 + log 2/log 3, which is < 1 iff s < s_0 := 1 − log 2/(2 log 3). Since x ↦ 2·3^{−x}+c^x is strictly decreasing and equals 1 at s, this holds iff 2·3^{−s_0} + c^{s_0} < 1, i.e. (as 3^{−s_0} = √2/3) iff c^{s_0} < 1 − 2√2/3. Now s_0 > 2/3 (because 2³ < 3²), so for c ≤ 1/100 we have c^{s_0} ≤ 100^{−2/3} < 0.047 (0.047³ > 10^{−4}), while 1 − 2√2/3 > 0.057 (because 8 < 2.829²). ∎

## 5. Theorem 3

**Hypotheses.** The first system maps [0,1] onto [0,1/16], [1/2,9/16], [1/4,1/4+1/36], [3/4,3/4+1/36], the second onto [0,1/24], [1/2,1/2+1/24]. These are pairwise disjoint subsets of [0,1], so both attractors E, E′ lie in [0,1] and both systems are strongly separated. If 16^a = 24^b or 36^a = 24^b with integers a, b ≥ 1, then 2^{4a} = 2^{3b}3^b, impossible, or 2^{2a}3^{2a} = 2^{3b}3^b, i.e. 2a = 3b and 2a = b, impossible. So both ratios of logarithms are irrational.

**D(μ) and D(μ′).** Lemma 1 with q = 2: 2·¼·16^{−2σ}16^x + 2·¼·36^{−2σ}36^x = ½(16^{x−2σ}+36^{x−2σ}) equals 1 iff x = 2σ, so D(μ) = 2σ. For μ′: 2·¼·24^x = 1 iff x = log 2/log 24. At exponent 1/4 we have 16^{−1/4}+36^{−1/4} = 1/2+1/√6 < 1, so σ < 1/4; and log 2/log 24 < 1/4 because 2⁴ < 24. So D := D(μ)+D(μ′) < 3/4 < 1.

**Set-up.** Give a letter of the first system a type w ∈ {16,36} and a digit ε ∈ {0,1}: f_{w,ε}(x) = x/w + b_w + ε/2 with b_16 = 0, b_36 = 1/4; its weight is ½w^{−σ}. The second system is g_η(y) = y/24 + η/2, η ∈ {0,1}. Fix an even n. For a type word w = (w_1,…,w_n) let S_i(w) = #{j ≤ i : w_j = 16} − #{j ≤ i : w_j = 36}, S_0 = 0, let 𝒯_n be the set of all w with S_n(w) = 0, and let L(w) = #{0 ≤ i ≤ n−1 : S_i(w) = 0}.
The key identity is **16·36 = 24²**: if S_i(w) = 0, the product of the first i ratios of the first system is (16·36)^{−i/2} = 24^{−i}, exactly the product of i ratios of the second system. For w ∈ 𝒯_n and ε, η ∈ {0,1}^n the compositions of length n are therefore

    f_{w,ε}(x) = 24^{−n}x + X(w,ε),  X(w,ε) = Σ_{i=0}^{n−1} Λ_i(w)(b_{w_{i+1}} + ε_{i+1}/2),  Λ_i(w) = Π_{j≤i} w_j^{−1};
    g_η(y) = 24^{−n}y + Y(η),        Y(η) = Σ_{i=0}^{n−1} 24^{−i} η_{i+1}/2.

The cylinder of (w,ε) has mass 2^{−n}(16·36)^{−σn/2} = 2^{−n}24^{−σn}, that of η has mass 2^{−n}.

**Counting coincidences.** Fix w ∈ 𝒯_n and let N(w) be the number of quadruples (ε,η,ε′,η′) with X(w,ε)+Y(η) = X(w,ε′)+Y(η′). If S_i(w) = 0, then Λ_i(w) = 24^{−i} and position i+1 contributes 24^{−i}(b_{w_{i+1}} + (ε_{i+1}+η_{i+1})/2) to X+Y; this contribution is the same for both pairs as soon as ε_{i+1}+η_{i+1} = ε′_{i+1}+η′_{i+1}, which has 1²+2²+1² = 6 solutions. At the other positions we use only the 4 diagonal solutions. Hence

    N(w) ≥ 6^{L(w)} 4^{n−L(w)} = 4^n (3/2)^{L(w)}.                                              (2)

**Lower bound for 𝒞_ν, ν = μ∗μ′.** We have 𝒞_ν(r) = (μ×μ′×μ×μ′){(x,y,x′,y′) : |x+y−x′−y′| ≤ r}. If (ε,η,ε′,η′) is counted in N(w), then for x, x′ in the cylinders of (w,ε), (w,ε′) and y, y′ in those of η, η′ we get |x+y−x′−y′| = 24^{−n}|x̃+ỹ−x̃′−ỹ′| ≤ 2·24^{−n} with x̃, x̃′ ∈ E ⊂ [0,1] and ỹ, ỹ′ ∈ E′ ⊂ [0,1]. For fixed n, different (w,ε,η,ε′,η′) give disjoint product cylinders. So with r_n = 2·24^{−n}

    𝒞_ν(r_n) ≥ Σ_{w∈𝒯_n} N(w)(2^{−n}24^{−σn})²(2^{−n})² ≥ 24^{−2σn} 2^{−n} · 2^{−n} Σ_{w∈𝒯_n} (3/2)^{L(w)} = 24^{−nD} Z_n,      (3)

where Z_n = 𝔼[(3/2)^{L_n}; S_n = 0] for the simple random walk S and L_n = #{0 ≤ i < n : S_i = 0}; we used 2^{−n} = 24^{−nD(μ′)}.

**The pinned walk.** Claim: Z_{2k} ≥ ½(9/8)^k for all k ≥ 0. Let K_j be the probability that the first return to 0 is at time 2j; ΣK_jt^j = 1 − √(1−t) (because ΣP(S_{2k}=0)t^k = (1−t)^{−1/2}). Decomposing at the successive zeros, Σ_kZ_{2k}t^k = Σ_{m≥0} [(3/2)(1−√(1−t))]^m, so for small t

    Σ_k Z_{2k}t^k = 1/(1 − (3/2)(1−√(1−t))) = 2/(3√(1−t) − 1) = 2(3√(1−t)+1)/(8−9t) = ¼(1+3√(1−t))/(1 − 9t/8).

Write √(1−t) = Σa_jt^j with a_0 = 1 and a_j = −K_j < 0 for j ≥ 1. The partial sums Σ_{j≤k}a_j(8/9)^j decrease to √(1−8/9) = 1/3, so each is ≥ 1/3, and Z_{2k} = ¼(9/8)^k[1 + 3Σ_{j≤k}a_j(8/9)^j] ≥ ½(9/8)^k.

**End.** By (3), for even n, 𝒞_ν(2·24^{−n}) ≥ ½·24^{−nD}(9/8)^{n/2} = ½·24^{−nβ} with β = D − log(9/8)/(2 log 24). Here β > 0 because D ≥ D(μ′) = log 2/log 24 > log(9/8)/(2 log 24). Fact B with κ = 24^{−2} gives D_+(μ∗μ′) ≤ β < D = min(D(μ)+D(μ′),1). ∎

## 6. Special cases, sanity tests, and comments on the formulation

**What the hypotheses do.** The irrationality of log c/log 3 and log 4/log 3 is not used in the proofs; it only shows that the examples satisfy the non-resonance condition. The number 1/100 in Theorem 2 is not critical: the argument works iff c^{s_0} < 1−2√2/3, i.e. c < 0.0152…. For larger c the bound of Lemma 2 for q = 2 is ≥ 1 and gives nothing; whether D_+(μ∗μ′) < 1 still holds is not decided here. For natural weights and *any* c, however, β_q(3^{−s}) → s < 1 as q → ∞, so the identity for D_q fails for all large q. Likewise the weights in Theorem 1 matter: for the natural weights of the same three maps (s = 0.926…) Lemma 2 gives only β_2 = 1.483…, i.e. nothing.

**Limits.** As p → 1/2 in Theorem 1 or c → 0 in Theorem 2, the bound β_2 tends to log(8/3)/log 3 = 0.8928, which is the exact value of D(μ′∗μ′) (after scaling by 1/2, μ′∗μ′ is the measure with digits 0,1,2 in base 3 and weights 1/4,1/2,1/4). If the reward 3/2 in §5 is replaced by 1 (no coincidences used), the free energy is 0 and (3) gives back only the trivial bound D_+ ≤ D(μ)+D(μ′).

**Not in conflict with known theorems.** (a) For Lebesgue-a.e. λ the identity holds (Marstrand–Kaufman potential theory applied to μ×μ′), so the failure is for exceptional λ. By self-similarity and the symmetry of μ′ the same bounds hold for λ = ±3^j (Theorems 1, 2) and λ = ±24^j (Theorem 3), j ∈ ℤ. (b) In all examples dim_H(μ∗S_λμ′) = min(dim μ+dim μ′,1) for every λ ≠ 0 by Hochman–Shmerkin, Theorem 1.4. So the drop is a multifractal effect: the exceptional pieces have exponentially small mass. (c) The Diophantine hypothesis of Shmerkin–Usuki, Theorem 1.1, fails in all examples (1/3 = 1/3, resp. (1/16)(1/36) = (1/24)²).

**"Without resonance".** The question of Nazarov, Peres and Shmerkin (§8, item 1) does not say which irrationality condition is meant for non-homogeneous systems. Theorems 1–3 show that "some pair" and even "all pairs log λ_i/log λ′_j ∉ ℚ" are not enough. They do not touch the condition "no composition of maps of the first system has the same ratio as a composition of the second"; under a quantitative form of it the identity is a theorem (§8, item 6). A text that calls the question answered should say this.

**Extras (not part of the claims; proofs are short variants of §5).**
1. *Robustness.* In Theorem 3 take any weights p, p for the two maps of ratio 1/16 and p̂, p̂ for those of ratio 1/36, and put α = 2p²16^{D(μ)}, so 1−α = 2p̂²36^{D(μ)}. In (3) each w ∈ 𝒯_n now carries (pp̂)^n 4^n(3/2)^{L(w)}2^{−2n}, and (pp̂)^n = 24^{−nD(μ)}(α(1−α)/4)^{n/2}. This gives D_+(μ∗μ′) ≤ D(μ)+D(μ′) − log((9/2)α(1−α))/(2 log 24), a strict drop whenever 1/3 < α < 2/3. So the failure holds for an open interval of weights in this family.
2. *All q > 1.* Let τ > 0 solve 2^{1−2/q}(16^{−τ/q}+36^{−τ/q}) = 1 and take the weights 4^{−1/q}16^{−τ/q} (twice), 4^{−1/q}36^{−τ/q} (twice); then each p_i^qλ_i^{−τ} = 1/4 and D_q(μ) = τ/(q−1). Group the cylinders by w ∈ 𝒯_n, by ε_{i+1}+η_{i+1} at the zeros of S and by (ε_{i+1},η_{i+1}) elsewhere, and use Fact A. The reward per zero becomes ρ = (2+2^q)/4 > 1 and Z_{2k} ≥ c_ρ(ρ²/(2ρ−1))^k with c_ρ = 2(ρ−1)/(2ρ−1). Hence D_q^+(μ∗μ′) ≤ D_q(μ)+D_q(μ′) − log(ρ²/(2ρ−1))/(2(q−1) log 24), while D_q(μ)+D_q(μ′) ≤ dim E + dim E′ < 1.
3. *Planar analogue.* On ℝ² take, with weights 1/8, the maps λR_θx + d and λR_{−θ}x + d + (1/4,1/4), d ∈ {0,1/2}², λ = 1/20, θ/π ∉ ℚ. The system is strongly separated (the 8 translation vectors are ≥ 0.35 apart, the images have diameter < 0.12), D(μ) = log 8/log 20 < 1. For Π(x) = x_1+x_2 and words with equally many rotations θ and −θ the linear part is λ^n·Id, and at the zeros of the walk Π(d) takes the values 0, 1/2, 1 with multiplicities 1, 2, 1. As in §5, D_+(Πμ) ≤ D(μ) − log(9/8)/(2 log 20) < min(D(μ),1), although the rotations are dense and all contraction ratios are equal. This is the projection version of the same phenomenon (relevant for §8, items 3 and 4).

## 7. Numerical checks (evidence only; code in `code_blind_A/`)

`constants.py` (40 digits, plus exact integer comparisons):

| Quantity | Value |
|---|---|
| Theorem 1: D(μ), D(μ′), sum | 0.718129, 0.630930, 1.349059 (> 1.3) |
| Theorem 1: log(3200/1083)/log 3 | 0.986168 (exact check 3200^1000 < 3^987·1083^1000: true) |
| Theorem 2: s_0, 1−2√2/3, critical c of the argument | 0.684535, 0.0571910, 0.0152984 |
| Theorem 2, c = 1/100: s, dim E+dim C, bound | 0.672932, 1.303862, 0.976794 |
| Theorem 3: σ, D(μ) = 2σ, D(μ′) | 0.219347, 0.438694, 0.218104 |
| Theorem 3: sum, drop, bound | 0.656799, 0.018531, 0.638268 |
| Z_{2k} (two exact methods agree) | Z_{2k}/(9/8)^k = 0.667, 0.593, 0.530, 0.5012, 0.5000026 for k = 1, 2, 5, 20, 60; ≥ 1/2 for all k ≤ 60 |
| Theorem 1, general q | explicit p found for q = 1.01, 1.1, 1.5, 2, 3, 5, 10, 50 |

`exact_coincidences.py` (rational arithmetic): the counts Σ_e 4^{#{e_j=1}} = 6^n and Σ_e 8^{#{e_j=1}} = 10^n in Lemma 2 (n ≤ 5); inequality (2) for every w ∈ 𝒯_n, n = 2, 4, 6, with equality in the sum (48, 3072, 208896 = 8^nZ_n).

`direct_check.py` computes two-sided bounds for 𝒞_{μ∗μ′}(r) directly from the cylinders. All values respect the proved lower bounds.
- Theorem 1, r = 2·3^{−n}: local exponents log₃(𝒞(r_{n−1})/𝒞(r_n)) = 0.908, 0.923, 0.927, 0.931, 0.934, 0.935 for n = 3,…,8, all below 0.9862; the identity would require the limit 1.
- Theorem 3, r = 2·24^{−n}: 𝒞(r_n)·24^{nD} ≥ 1.75, 2.38, 2.88 for n = 2, 4, 6 (it would grow only subexponentially if the identity held); exponents over two steps 0.607 (n = 2→4) and 0.626 (4→6), below the proved bound 0.638 and below D = 0.657.

`remarks_check.py` tests the three extras of §6 (growth rates of the pinned walk, closed formulas for the grouped sums, coincidences in the planar example).

## 8. Literature (checked in the sources on 21 Dec 2026)

1. F. Nazarov, Y. Peres, P. Shmerkin, *Convolutions of Cantor measures without resonance*, Israel J. Math. 187 (2012), arXiv:0905.3850. Theorem 1.1: the identity for all λ ≠ 0 for two central Cantor measures with log b/log a ∉ ℚ; it extends to homogeneous strongly separated systems. Section 5, "General self-similar sets": for measures the reduction to homogeneous subsystems does not work, "and we do not know if Theorem 1.1 is valid for measures on arbitrary self-similar measures". So the non-homogeneous case is left open there, with no guess and no proposed irrationality condition.
2. Background claims confirmed: Y. Peres, P. Shmerkin, *Resonance between Cantor sets*, ETDS 29 (2009), Theorem 2 (sets; it suffices that log|r_j|/log|r′_{j′}| ∉ ℚ for one pair); M. Hochman, P. Shmerkin, *Local entropy averages and projections of fractal measures*, Ann. of Math. 175 (2012), Theorem 1.4 (dimension of Gibbs measures on strongly separated systems under a density condition, which one irrational pair implies).
3. D. Galicer, S. Saglietti, P. Shmerkin, A. Yavicoli, *L^q dimensions and projections of random measures*, Nonlinearity 29 (2016), arXiv:1504.04893. L^q identity for 1 < q ≤ 2, homogeneous rules (Theorem 2.2, Corollary 6.2). After Theorem 2.1: homogeneity "is critical for our method, and it would be interesting to know whether it can be dropped". §6.4 treats non-homogeneous measures only for Hausdorff dimension. No counterexample.
4. P. Shmerkin, *Projections of self-similar and related fractals: a survey of recent developments* (2015), arXiv:1501.00875, end of §4.1: whether the L^q projection theorem holds for non-homogeneous planar self-similar measures, "for any values of q, remains open".
5. P. Shmerkin, *On Furstenberg's intersection conjecture, self-similar measures, and the L^q norms of convolutions*, Ann. of Math. 189 (2019), arXiv:1609.07802. Theorem 7.2: the identity for all q > 1, homogeneous systems only. Theorem 6.6: a single non-homogeneous self-similar measure. In §8 (planar slices) "the homogeneity assumption is likely an artifact of the proof". No counterexample. P. Shmerkin, B. Solomyak, Trans. AMS 368 (2016), arXiv:1406.0204 (§1.4, §6.3) and E. Corso, P. Shmerkin, arXiv:2409.04608 (§5) treat L^q dimensions of convolutions and of projections of products only for homogeneous systems; the surveys arXiv:1907.07121 and arXiv:2109.12157 say nothing about convolutions of non-homogeneous systems.
6. P. Shmerkin, S. Usuki, *Markov-driven self-similar measures and non-homogeneous slicing*, arXiv:2611.00962v1 (31 Oct 2026; the only version). Theorem 1.1 = Theorem 7.1: for non-homogeneous systems with the open set condition the identity holds for **all** q > 1 and all r ≠ 0, if for some K, c_0 and infinitely many N one has |Σn_i log λ_i − Σm_j log λ′_j| ≥ c_0N^{−K} for all integers 0 ≤ n_i, m_j ≤ N, not all 0. This requires (1.4): Πλ_i^{n_i} ≠ Π(λ′_j)^{m_j} for (n,m) ≠ 0; for algebraic ratios (1.4) suffices (Baker). Remark 1.4: "It is plausible that (1.3) [the slicing bound] holds assuming only" (1.4). The paper does not say that the L^q identity fails without (1.4), gives no example, and does not cite item 1. The examples above violate (1.4), so they complement this theorem: (1.4) cannot be weakened to incommensurability of all pairs of single ratios.
7. A. Algom, M. Hochman, M. Wu, *New results on embeddings of self-similar sets via renormalization*, Proc. LMS 133 (2026), arXiv:2410.19648: the extension of the intersection conjecture to the non-homogeneous case "is entirely open. It might be expected to hold under the natural arithmetical condition, namely when" span_ℚ{log α_i} ∩ span_ℚ{log β_j} = {0}. No statement about L^q.
8. *Further search.* By title: all works that cite items 1, 3 and 6 in a citation index (36, 16 and 2 entries) and about 100 works since 2016 citing each of the 2012 and 2019 Annals papers; several arXiv and web searches. By keyword search in the full text, reading the relevant passages: arXiv:2611.12607, 2609.29301, 2609.36035, 2607.15635, 2608.29569, 2612.30267, 2607.19813, 2407.16262, 2511.14493, 2308.11399, 2302.05240, 2211.16410, 1904.11330, 1811.11073, 1710.06812, 1709.05092, 1609.08053, 2501.13729, 2602.22002. None records a failure of the correlation-dimension or L^q identity for non-homogeneous systems.

**Verdict on novelty:** NEW AS FAR AS I CAN TELL. Two caveats for any novelty claim. (i) For *large* q and natural weights the failure under "some pair" follows at once from item 5, Lemmas 1.7 and 1.8, although I found it nowhere stated: E × C has the slice {(x,x) : x ∈ C} of dimension dim C > dim E + dim C − 1, so D_q(μ∗S_{−1}μ′) = 1 cannot hold for all q, and S_{−1}μ′ is a translate of μ′. The new content is therefore q = 2 (and every fixed q > 1), and the case of all pairs being incommensurable. (ii) The hypothesis (1.4) of item 6 shows that its authors regard resonance of compositions as the obstruction; the examples should be presented as confirming this.
