# Paper audit 2 of version 2 — `paper/green-potential/v2/main.tex` / `main.pdf`

Auditor: PAPER AUDITOR 2 (independent referee). Started 2026-12-07 12:31 UTC.

Audited files (md5 checked at start):
- `v2/main.tex` bfa0f930d2ac55669db1fbe68071caaf (1350 lines)
- `v2/main.pdf` bfa569d3a79c32b423d45a05aa0e291c (27 pp.)
- v1 for comparison: `../main.tex` a4c64725207ee0f67f8387c6a9cbc71e, `../main.pdf` 69db8f08bf549512e0018b2c69854ac8

Scratch: `v2/code_audit2/` (small scripts only).

## Status
In progress. Sections below are filled in as the audit proceeds.

## 1. Independent re-derivation of the core of Theorem 8.1 (done before reading Lemmas 8.2–8.17)

Done 12:31–13:05 UTC from §§1–7, the definition of U (ll. 870–885) and the statement of Theorem 8.1 only. Script:
`code_audit2/indep1.py`.

**Geometry.** For n < m the gap between L_n and L_m is ≥ 2^{-n-1} − (25/128)8^{-n} ≥ 0.451·2^{-n}, larger than the sum of the
radii 2^{-n-2} + 2^{-m-2} ≤ 0.375·2^{-n}; so the B_N are pairwise disjoint. A_N ⊂ B_N (A_1 = B_1, since λ_1 = 2^{-3}). The dips
D_ẑ (half-width ℓ_N = (c_0/4)λ_N3^{-N}) are disjoint, since |ẑ−ẑ'| ≥ 2c_0λ_N3^{-N} = 8ℓ_N. They contain the smeared atoms
(λ_Nε_N ≪ ℓ_N) and stay at distance ≥ λ_N(¾c_0 3^{-N} − ε_N) from supp V̂_N. So U is well defined, with 0 < U ≤ κ.

**(i) u^{-1}.** With 1+t² ≥ 1: κ-region ≤ 100; B∖A ≤ 24.8; A∖𝒟 ≤ (100/π)(25/8)Σ N^{-2} = 163.4; dips
(128/(πc_0))Σ(2^N−1)(3/8)^N = (128·729·2.4)/π = 71285. Total ≤ 7.16·10^4 < 9·10^4. Since w̃, ṽ ≥ u, the pair is in (R4) ⊂ (R1)–(R5).

**(ii) Four-pair splitting.** With f_1 = fw/(w+u), f_2 = fu/(w+u): ‖f_1‖²_{w^{-1}} + ‖f_2‖²_{u^{-1}} = ‖f‖²_{w̃^{-1}} exactly, and
‖Hf‖²_{ṽ} = ‖Hf‖²_v + ‖Hf‖²_u. Cauchy–Schwarz in each row gives ‖H‖²_{w̃,ṽ} ≤ ‖H‖²_{w,v} + ‖H‖²_{u,v} + ‖H‖²_{w,u} + ‖H‖²_{u,u}, and
‖H‖_{u,u} ≤ κ (Prop. 4.1(i)). Cayley identity: for x, t ∈ ℝ,
(1+xt)/((x−t)(1+t²)) − i/(1+t²) = (1−ix)/((x−t)(1−it)), so Hf∘Φ(x) = (1/π) p.v.∫F(t)(1−ix)/((x−t)(1−it)) dt, with modulus of the
kernel √(1+x²)/(π|x−t|√(1+t²)). Pair (u,v): on supp V̂_N split F = F1_{A_N} + F1_{ℝ∖A_N}. The far part is
≤ (‖f‖²/π²)∫V̂_N∫_{ℝ∖A_N}U(t)(x−t)^{-2}dt dx ≤ (‖f‖²/π²)(2κ2^{-N/2} + 8κ4^{-N}), summable (total ≤ 0.0062‖f‖²). Local part: the
dips contribute O(c_0 3^{-N}); the main term is ℋ(F1_{A_N∖𝒟_N}) against V̂_N, bounded by π²‖V_N‖_∞a_N∫|F|²/U, with
‖V_N‖_∞ ≤ 2ε_N^{α−1} = C_V(9/4)^N, C_V = 2(16/c_0²)^{1−α} = 721.988. The constant a_N C_V(9/4)^N = 2κC_V N²(9/32)^N/2 is maximal at N = 2
(2.2844; doubled 4.5688). So ‖H‖²_{u,v} is finite, with the paper's 4.585 the right order (doubling from a two-term split).
Pair (w,u): f supported in Φ([0,1]), so Lemma 2.5's identity applies. Own smeared atom on its dip: u_Mπ²‖F_{M,z}‖²_2 ≤ (π²s_z/32)β_z²;
this is where u_N ≍ ε_N is forced. On A_M∖𝒟_M (U = a_M) the own atom is at distance ≥ ℓ_M − λ_Mε_M, giving the diagonal term
a_M·2λ_M s_z/ℓ_M = (8κ/c_0)M²(3/8)^M s_z (max 32.8 at M = 2, or 3.32 after the factor π^{-2} of the transfer). The other atoms are
handled by (G4); the other copies and the κ-region by d_{nm} ≥ 2^{-min-2}. So ‖H‖²_{w,u} is finite, and 45.01 is plausible as a
conservative bound.

**(iii) H₀.** Same test functions as Prop. 7.4. Since w̃ ≥ w and ṽ ≥ v, their norms do not increase. On the cones Ŝ_z the
perturbation enters through |𝒲̃'| ≥ |𝒲'| − |𝒰'|, 𝒲̃ = 𝒲 + 𝒰, |𝒱̃'| ≥ |𝒱'| − |𝒰'|, P[V̂_N]/𝒱̃ ≥ ½𝒱/(𝒱+𝒰). My estimates (worst case
k = 0, N = 13):
- 𝒰/𝒱 ≤ u_N/(0.576ε_N) + O(κN²(3/8)^N·10^4) ≈ 0.11 + 0.045;
- |∇𝒰|/|∇𝒱| ≈ 190N²(3/8)^N ≈ 0.09 (from the jumps a_N − u_N at the dip edges);
- |𝒰'|/|𝒲'| and 𝒰/𝒲 are negligible (ρ² factors).

So the loss factor is ≈ 0.75–0.8. The paper's θ_aθ_bθ_d ≥ 0.5128 > ½ is consistent and conservative. N ≥ 13 is needed to make
N²(3/8)^N small.

**(iv) Green potentials at ζ₀ = T_N(½+i).**
- On the cones, G_ℍ(ζ₀,ζ) = ½log(1+4λη/|ζ₀−ζ|²) ≥ (8/5)(η/λ)(1−o(1)) ≥ (3/2)η/λ.
- 𝒲(ζ₀) ≤ 9/(5π) + small ≈ 0.573 + κ, and 𝒱(ζ₀) ≤ 1/π + κ ≈ 0.328. This matches w̃ ≤ 0.583, ṽ ≤ 0.3284.
- (8.3) and (8.5): the r^{-1} (resp. r^{-2}·r) integrand gives log(ρ|G_z|/(4ε_N)) = (2N−k−1)log 3 + log(1/(2c_0)) ≥ N log 3. This is
  one logarithmic integral over the scales at each atom. My k-sum estimate c₈₃ ≈ 4.9·10^{-3} (with "≥ N log 3") agrees with the paper's
  5.46·10^{-3} to within the constants used.
- (8.2) and (8.6): each generation k contributes a constant (2^k atoms × (1/2)^k), so the sum is ∝ N. My estimate
  c₈₂ ≈ 1.5·10^{-12}θ_b² is larger than the paper's 4.0·10^{-13}, so the paper's value is conservative.
- 𝐊 ≳ const on the cones, because |𝒲'||𝒱'| ≳ c_b/(4πr²) independently of k. This gives 𝐌(ζ₀) ≳ 10^{-12}N and
  𝐍(ζ₀) ≳ 10^{-16}N, the paper's orders.

All four ratios are ≥ cN at z_N, so (8.2), (8.3), (8.5), (8.6) fail.

**Lemma 8.18 / Cor. 8.19 (predicted).** Take f = w·1 on the smeared atom: ‖f‖² ≤ λs_z/π, and ℋF ≥ (s_z/(2ε))log 2 on
(ẑ+λε, ẑ+3λε). This gives mean(U_2) ≲ (2π/log 2)²(ε/s_z)B²·(1+t²) on that interval. The sign of Re c_F matters on the left side, so the
side must be checked. A doubling w+u' would force mean(u') ≳ s_z/ε on that interval, which contradicts this as ε_N → 0.

Conclusion of the independent step: I find no obstruction. All claims of Theorem 8.1 hold with constants of the stated orders. The
detailed constants are checked against the text in §2.

## 2. Line-by-line comparison with Lemmas 8.2–8.17

Read 13:05–13:45 UTC. Every inequality was checked by hand. Every displayed constant was recomputed to 40 digits in
`code_audit2/constants.py` (44 checks, all pass). The boundary checks u_N|𝒟_N| ≤ (c_0³/512)108^{-N} and
(2^N−1)·2ℓ_N < (c_0/2)12^{-N} were done in exact rational arithmetic for N < 400, because 2^N − 1 and 2^N agree to 40 digits for N > 133.
The structure agrees with my re-derivation in §1. Where the text differs, it is more economical and its constants are the same or more
conservative.

- **Lemma 8.2 (transfer).** The Möbius identities for Φ(ζ) − Φ(ζ') and 1 − Φ(ζ)̄Φ(ζ') hold, and |ζ'−ζ̄|² = |ζ−ζ'|² + 4ηη'. The
  inequality log(1+X) ≥ X/(1+X) holds. u_1∘Φ = P_ℍ[u_1∘Φ] holds for every u_1 ∈ L¹(𝕋), with no support condition. The densities are
  conformally covariant as stated. Part (iv) follows from the proof of Lemma 2.5(ii) as claimed. Correct.
- **Lemma 8.3.** ∫min(d^{-2},(t−ξ)^{-2})dt = 4/d. Differentiation under the integral is justified. Correct.
- **Lemma 8.4.** (i) is trivial. (ii) has the "almost every s" wording of fix F1. Since Γ is closed, the truncations stabilise for
  s ∉ Γ, and |cot x − i| = 1/|sin x| = 2/|s−t|. Correct.
- **Lemma 8.5.** |Φ(x)−Φ(y)|² = 4(x−y)²/((1+x²)(1+y²)). Correct. Combined with Lemma 8.4(ii), it gives exactly the far bound of
  my §1, (1/π²)‖f‖²∫∫W_1V_1/(x−y)².
- **Lemma 8.6.** This is my four-pair splitting, with the convention f_i = 0 on {w_1+w_2 = 0}. Correct.
- **Lemma 8.7.** The gap between B_N and B_{N+1} is 2^{-N}/8 − (25/128)8^{-N} ≥ (39/512)2^{-N}. The endpoints decrease, and
  λ_N ≤ 2^{-N-2}. D_ẑ ⊂ L_N since ℓ_N ≤ λ_N/16. |ẑ−ẑ'| > 2ℓ_N, and λ_Nε_N ≤ ℓ_N/2. a_N ≤ b_N ⇔ N² ≤ (4√2)^N. (iv) holds with the margin
  λ_N/16 − ρλ_N/3 > 0. Correct.
- **Lemma 8.8.** 2ℓ_N/u_N = (128/c_0)(3/8)^N. The terms 384/c_0, 25π²/(48κ) = 514.04, Σ = 144.87 and 100π give a total of
  2.8091·10^5. So ∫u^{-1}dm ≤ 89,416 ≤ 9·10^4. My cruder count in §1 (7.16·10^4) used 2^N − 1 instead of 2^N. |log x| ≤ x + 1/x. Correct.
- **Prop. 8.9.** V_M ≤ 2ε_M^{α−1} = C_V(9/4)^M by (G1), with C_V = 721.988. The local part via Lemma 8.4(i) on the circle has no
  transfer loss; it is maximal at M = 2, with value 2.28442 ≤ 2.2845. The far part via Lemmas 8.4(ii)/8.5 is 2b_M + 8κ4^{-M}, with sum
  0.074951 ≤ 0.0750. Total 4.58402 ≤ 4.585. The closed set Γ = Φ(ℝ∖A_M) ∪ {1} and its disjointness from Λ (Lemma 8.7(iv)) are right. Correct.
- **Prop. 8.10.**
  - (a): the own dip gives 1/32.
  - (b): the other copies; Σ_{M<N}2^{-M} + 4^NΣ_{M>N}8^{-M} = 1 − 2^{-N}(2 − 1/7) ≤ 1 ≤ 8/7.
  - (c): Λ₀ with the closed set Γ (accumulating only at 0, and Φ(0) = −1); distances ℓ_N/2, λ_N, 2^{-N-2}.
  - (d): the factor 2.
  - Σ N²(3/8)^N = 264/125, so Σλ_Na_N/ℓ_N = 61.586. Σ2b_N = 0.048284, and Σu_N|𝒟_N| = 2.4·10^{-14}. Total 45.0039 ≤ 45.01.
  - The bound is conservative, because Lemma 8.4(ii) sums over copies (my diagonal estimate is ≈ 3.3), but it is correct.
- **Prop. 8.11.** 4.585 + 45.01 + 10^{-4} = 49.5951 ≤ 49.6. The bound ‖H‖_{u,u} ≤ κ is from Prop. 4.1(i). Correct.
- **(L1)–(L3).** They are quoted exactly from the proof of Lemma 7.4, for the glued pair:
  - |∇𝒲| ≥ (4/5 − 11/80 − 1/20)ŝ/(πr²) and 𝒲 ≤ 1.965ŝη/(πr²);
  - ∂_η𝒱 ≥ (12/25π)(16/25)(9/2)^kλ^{-1};
  - P[V̂_N] ≥ (16/25)(9/2)^kη/(πλ) and 𝒱 ≤ 2P[V̂_N].
- **Lemma 8.12.** 𝒰 = u_N + P[g]. On ℝ∖D_ẑ, |t−ẑ| ≤ √2|t−ζ|. The three regions are each bounded by a superset integral. The three
  terms of Ξ_N/8^N decrease for N ≥ 2, and Ξ_13/8^13 = 0.018337 < 0.0184 ≤ 1/25. Correct.
- **Lemma 8.13 and the constants.**
  - γ₁ = 8.21·10^{-10} and γ₂(13) = 2.0·10^{-22}. The identity u_N(2πρ/3)(3/2)^N = γ₂ is exact.
  - θ_a ≥ 1 − 9.6·10^{-10}, θ_b = 0.590938, θ_d = 0.867747.
  - (I)–(III), (a), (b), (c) all check. In (b), 8^N/25 ≤ (1/25)(9/2)^kλ^{-1} gives exactly the factor 25π/192.
  - The bounds are conservative: my direct estimate of |∇𝒰|/|∇𝒱| at k = 0, N = 13 is ≈ 0.09, against 0.409 allowed.
- **Prop. 8.14.** The norms do not increase (f vanishes where w = 0), the four factors are 1, θ_d, θ_a, θ_b, and
  θ_aθ_bθ_d = 0.512785 ≥ 0.5127 > ½. Correct.
- **Lemma 8.15.** 𝒲̃(ζ₀) ≤ 0.582958 ≤ 0.583, and 𝒱̃(ζ₀) ≤ 0.328310 ≤ 0.3284. X ≥ 3.19985η/λ and X ≤ 2.29·10^{-4}, so
  G_ℍ ≥ 1.59953η/λ. Correct.
- **Lemma 8.16.**
  - c₅ = 2.29918·10^{-3} and C_up = 3.04030·10^5.
  - (b): Δ ⊂ Ŝ_z since arcsin(1/20) < π/12 and [0.95r, 1.05r] lies in the range; X ≥ 1130.7, so G ≥ 3.5154, and 3.515π/441 = 0.02504 ≥ 1/40.
  - (c): d ≥ (7/8)c_0|G_z|, ε_N ≤ d/14 (factor 13/14), (G1) with R ≥ d, and d^{α−2} ≤ (7c_0/24)^{α−2}(9/2)^k.
  - Correct.
- **Prop. 8.17.** The polar integrals use (R²−R₀²)/2 ≥ (3/8)R² (since R₀ ≤ R/8), |Ŝ'_z| ≥ πR²/32, and R/R₀, R/(16λε_N) ≥ 9^N at k = 0.
  The prefactor (3/2)(16/25)(3/8)(1/9) is exactly 1/25. The constants are:

  | constant | value | displayed bound | ratio, after dividing by w̃ ≤ 0.583 or ṽ ≤ 0.3284 |
  |---|---|---|---|
  | c₈₂ | 4.01680·10^{-13} | 4.0·10^{-13} | 1.218·10^{-12} ≥ 1.2·10^{-12} |
  | c₈₃ | 5.46530·10^{-3} | 5.46·10^{-3} | 9.365·10^{-3} ≥ 9.3·10^{-3} |
  | c₈₅ | 2.04493·10^{-12} | 2.0·10^{-12} | 3.4305·10^{-12} ≥ 3.4·10^{-12} |
  | c₈₆ | 6.65778·10^{-17} | 6.6·10^{-17} | 2.0097·10^{-16} ≥ 2.0·10^{-16} |

  The conservative roundings 3.4·10^{-12} (verified value 3.51·10^{-12}) and 5.46·10^{-3} (exact 5.4653·10^{-3}) follow from the
  displayed numbers, as STATUS_v2 states. The four ratios in Theorem 8.1(iv) match. (8.3) and (8.5) use only z^0_1. Correct.
- **Paragraph after Theorem 8.1 (l. 901).** Parts (i)–(iv) point to the right results. The dependence of (ii) on Prop. 7.3, and hence
  on Theorem 6.3 (LSSU+L), is stated "exactly as in Theorem D". (iii) and (iv) are unconditional. This is fix F2.
- **Sentence after Prop. 8.17 (l. 1216).** It describes the proof correctly. The actual range of the logarithmic integral is
  [4λ_Nε_N, ρλ_N/3]; "from λ_Nε_N to λ_N" is right up to constant factors.

**Verdict on §8.1–8.6: correct as written. No required change.**

## 3. Lemma 8.18 and Corollary 8.19 (beyond the verified list)

(pending)

## 4. Diff against version 1

(pending)

## 5. Build, metadata, writing rules

(pending)

## Verdict

(pending)
