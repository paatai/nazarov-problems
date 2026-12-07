# Paper audit 2 of version 2 — `paper/green-potential/v2/main.tex` / `main.pdf`

Auditor: PAPER AUDITOR 2 (independent referee). Started 2026-12-07 12:31 UTC (run creation time); finished 13:04 UTC.

Audited files (md5 checked at the start and again at the end, unchanged):
- `v2/main.tex` bfa0f930d2ac55669db1fbe68071caaf (1350 lines)
- `v2/main.pdf` bfa569d3a79c32b423d45a05aa0e291c (27 pp.)
- v1 for comparison: `../main.tex` a4c64725207ee0f67f8387c6a9cbc71e, `../main.pdf` 69db8f08bf549512e0018b2c69854ac8

Scratch: `v2/code_audit2/` (small scripts only: `indep1.py`, `constants.py`, `cones_num.py`, `thmC_doubling.py`) and `/tmp`
(build copy and diff output, removed at the end).

## Status
Complete. **Verdict: PASS WITH MINOR REVISIONS** — one required change (R1, a missing sentence in §9 on the pair of Theorem C and
doubling) and optional changes O1–O4. The mathematics of Theorem F / Theorem 8.1, Lemmas 8.2–8.17, Lemma 8.18 and Corollary 8.19 is
correct as written.

Timeline (file times): `indep1.py` (the independent re-derivation of §1) last saved 12:39 UTC; `constants.py` (the line-by-line check
of §2) last saved 12:46 UTC; first save of this file (§§1–2) 12:48 UTC; `cones_num.py` 12:52 UTC; `thmC_doubling.py` 13:03 UTC; final save
13:04 UTC.

## 1. Independent re-derivation of the core of Theorem 8.1 (done before reading Lemmas 8.2–8.17)

Done first, from §§1–7, the definition of U (ll. 870–886) and the statement of Theorem 8.1 (ll. 888–900) only. Script:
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

Done after §1. Every inequality was checked by hand. Every displayed constant was recomputed to 40 digits in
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
  - (a): the own dip gives 1/32 (H is unitary on L²(𝕋), and u_N·sup w = s_z/32 on the atom).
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
- **Paragraph after Theorem 8.1 (l. 902).** Parts (i)–(iv) point to the right results. The dependence of (ii) on Prop. 7.3, and hence
  on Theorem 6.3 (LSSU+L), is stated "exactly as in Theorem D". (iii) and (iv) are unconditional. This is fix F2.
- **Sentence after Prop. 8.17 (l. 1216).** It describes the proof correctly. The actual range of the logarithmic integral is
  [4λ_Nε_N, ρλ_N/3]; "from λ_Nε_N to λ_N" is right up to constant factors.

**Numerical evidence for the cone lemmas** (`code_audit2/cones_num.py`; evidence, not proof). Direct evaluation, at N = 13, of the
Poisson extensions of U (all 8191 dips of copy 13, the A/B structure of copies 1–69, κ elsewhere; stable arctan formulas in coordinates
(t − ẑ)/λ_N), of W and of V (Cantor measure at generation 12) and their gradients, at 375 points of the cones Ŝ_z of three atoms
(k = 0, z = ½ exactly; k = 1 and k = 2, zeros of ℋω found by bisection), 25 radii from 4ε_N to ρ|G_z| and 5 angles. All the bounds used
hold, with minimal margins: 𝒰 ≤ u_N + Ξ_Nη (factor 1.29); |∇𝒰| ≤ Ξ_N (2.0); |∇𝒲̃| ≥ ½(1−γ₁)λs_z/(πr²) (1.88);
(16/25)λs_zη/(πr²) ≤ 𝒲̃ ≤ 3(1+γ₃)λs_zη/(πr²) (1.53, 2.94); |∇𝒱̃| ≥ θ_b(192/(625π))(9/2)^kλ^{-1} (75.7); 𝒱̃ ≤ (2/θ_d)P[V̂_N] (2.29);
(16/25)(9/2)^kη/(πλ) ≤ P[V̂_N] ≤ C_up(9/2)^kη/(πλ) (21.5, 2.0·10^4). The actual ratios are 𝒱/𝒰 ≥ 140 and |∇𝒱|/|∇𝒰| ≥ 478 there.

**Verdict on §8.1–8.6: correct as written. No required change.**

## 3. Lemma 8.18, Corollary 8.19 and the other passages beyond the verified list

All checked blind (from the text and §§1–8 of the paper only; I did not read `AUDIT_v2_paper_1.md`).

**Lemma 8.18 (ll. 1220–1232): VALID as written.**
- On ℝ, θ(t) = 2 arctan t − π, so θ'(t) = 2/(1+t²) ∈ [1,2] on [0,1]. T_N(J_z) ⊂ L_N ⊂ (0,1), so h ≤ 4λ_Nε_N ≤ 1.
- f = 1_I is admissible in Definition 2.4 (l. 234: supremum over all f with ‖f‖_{L²(w^{-1})} ≤ 1). On I we have w = s_z/(2ε_N), since no
  other smeared atom and no other copy meets I. So ‖f‖² ≤ ∫_I w^{-1}dm = (2ε_N/s_z)m(I).
- Hf = f̃ − i f̂(0) (l. 232), so Re Hf = f̃ for real f; the term −i f̂(0) cannot cancel anything. For e^{iθ} ∉ I (closed),
  f̃(e^{iθ}) = (1/2π)∫_{τ₁}^{τ₂}cot((θ−τ)/2)dτ with no principal value.
- For e^{iθ} ∈ I' and τ ∈ [τ₁, τ₂]: 0 < (θ−τ)/2 ≤ h ≤ 1. Since x cot x decreases on (0, π), x cot x ≥ cot 1 = 0.642 > ½ on (0, 1], so
  cot((θ−τ)/2) ≥ 1/(θ−τ).
- ∫_{τ₁}^{τ₂}dτ/(θ−τ) = log(1 + h/(θ−τ₂)) ≥ log 2 for θ ≤ τ₂ + h.
- ∫_{I'}|Hf|²(v+u₂)dm ≥ (log 2/2π)²∫_{I'}u₂dm, and m(I) = m(I') = h/(2π). The inequality follows. Only u₁, u₂ ≥ 0 is used.
- This is the argument I predicted in §1. The sign question I raised there does not arise: I' lies on the side θ > τ, where f̃ > 0.

**Remark after Lemma 8.18 (l. 1234): VALID.**
- Φ^{-1}(I') ⊂ (ẑ+λ_Nε_N, ẑ+5λ_Nε_N] ⊂ D_ẑ, because 5ε_N ≤ (c_0/4)3^{-N} ⇔ (5c_0/4)3^{-N} ≤ 1. There U = u_N = ε_N/16. Against the
  lemma this only needs B² ≥ (log 2/2π)²s_z/32, which holds.
- For z = z^0_1 (s_z = 1), Φ^{-1}(I') ⊂ L_N ⊂ A_N. If u' ≥ N²λ_N on Φ(A_N), the lemma gives B² ≥ (log 2/2π)²N²λ_N/(2ε_N), and
  λ_N/(2ε_N) = (8/c_0²)(9/8)^N. Correct.
- m(Φ(A_N)) = ∫_{A_N}dt/(π(1+t²)) ≥ |A_N|/(2π), since A_N ⊂ (0,1). |A_N| = (9/8 + 2)λ_N = (25/8)λ_N. The A_N are pairwise disjoint
  (Lemma 8.7). So u' ≤ C9^{-N} on Φ(A_N) for all N ≥ N₀ would give ∫u'^{-1}dm ≥ Σ(25/(16πC))(9/8)^N = ∞. Correct.
- Total dip length (2^N − 1)(c_0/2)24^{-N} < (c_0/2)12^{-N}; verified in exact arithmetic. Correct.
- The remark tacitly takes u' ≥ 0 integrable, as in the lemma (optional O2).

**Definition of doubling (l. 1236).** Standard; the restriction m(J) ≤ ½ makes 2J an arc. A doubling weight cannot vanish on an arc
(iterate the inequality), so "the weights of Theorem D vanish on intervals, so they are not doubling" (l. 1299) is right.

**Corollary 8.19 (ll. 1239–1245): VALID as written.**
- In angles, Ī' = [τ₂, τ₂+h], 3Ī' = [τ₂−h, τ₂+2h] ⊃ [τ₁, τ₂] = I, and 2(2Ī') = [τ₂−3h/2, τ₂+5h/2] ⊃ 3Ī'. Since m(2Ī') = h/π ≤ 1/π < ½,
  the doubling inequality applies twice: ∫_Iμ dm ≤ C_d²∫_{I'}μ dm.
- W = 0 on (ẑ+λε, ẑ+5λε]: the other smeared atoms of copy N are at distance ≥ 2c_0λ_N3^{-N} − λ_Nε_N > 5λ_Nε_N
  (⇔ 2 > (6c_0/16)3^{-N}), and the other copies lie outside L_N.
- Hence ∫_{I'}u'dm ≥ C_d^{-2}m(I)/(2ε_N). The lemma with u₁ = u₂ = u' and s_z = 1 gives C_d^{-2}/(2ε_N) ≤ (2π/log 2)²·2ε_N·B², i.e.
  B² ≥ (log 2/2π)²/(4C_d²ε_N²) → ∞. Correct.
- This is the side claim recorded in `AUDIT.md` ("no perturbation w + u of the pair of Theorem D can be doubling with H bounded"), and
  the corollary states exactly that, with a complete proof.

**Other new passages.**
- l. 1247 (after Cor. 8.19): follows from Cor. 8.19. "Adding one function" means a nonnegative integrable function, as in the corollary
  (optional O2).
- l. 147 (the pointer of §1.3; the task's "l. 145"; the sentence is in the paragraph right after Theorem F): "Lemma 8.18 shows that it
  must be small there" is accurate. The lemma bounds the mean of any admissible perturbation, on an arc next to each smeared atom of the
  atom's own length, by O(ε_N/s_z)B². "The boundedness of H rests on Theorem D, and thus on [LSSU, L]" is accurate.
- l. 1251: a correct summary of Theorems A and F, using (R4) ⊂ (R1)–(R3), (R5) as in v1 §1.3.
- l. 1293: a correct description of the two failure mechanisms; it matches the proof of Prop. 8.17 and the sentence on l. 1216.
- l. 1299: the Theorem B(ii) / Prop. 4.4 reduction is carried over from v1, now stated for counterexamples to (8.4). The statements on
  Theorems D and F are correct ("the first weight of Theorem F is not doubling" follows from Cor. 8.19 and Theorem 8.1(ii)), and the
  description of the obstruction is accurate. **But the paragraph says nothing about the pair of Theorem C** (see R1).
- Problem 9.3 (ll. 1295–1297) states exactly the remaining open question (doubling weights: finiteness of ‖H₀‖, and (8.2), (8.3), (8.5),
  (8.6)), as recorded under "Open" in `AUDIT.md`.

**The pair of Theorem C and doubling (basis of R1).** The paper's counterexamples in which conditions fail outright are the pairs of
Theorems C, D and F; Theorem E and Cor. 5.6 are quantitative and say nothing about Problem 9.3. The pair of Theorem C has
(8.2), (8.3), (8.5), (8.6) all failing, w ≥ c_1 > 0, and v = sin²(θ/2), which is doubling (a power weight |θ|² near 0). If its first
weight were doubling, Problem 9.3 would be answered (negatively, for those four conditions) inside the paper. It is not doubling, so
Problem 9.3 is correctly open, but the paper never says so: the final paragraph of §9 (l. 1299), whose purpose is to "record what the
results above say about Problem 9.3", treats Theorems D and F only, and the abstract and l. 161 ("We do not know whether any of
(8.2)–(8.6) is necessary for doubling weights") rely on it. Proof that the first weight is not doubling (mine; checked by quadrature
in `code_audit2/thmC_doubling.py` for δ = 2^{-3}, 2^{-7}, …, 2^{-39}: all three bounds below hold, and the ratio grows from 4.1 to
25.2):

Let 0 < δ ≤ 1/8, J = {e^{iθ}: δ ≤ θ ≤ 3δ}, so 2J = {e^{iθ}: 0 ≤ θ ≤ 4δ}, and write s = 1 − ρ, so that dν = m'(s)ds with
m'(s) = (2s)^{-1}log(e/s)^{-3/2}.
- Since |1−ρe^{iθ}|² = s² + 4ρ sin²(θ/2) ≥ 4ρθ²/π² for |θ| ≤ π, for s ≤ δ (so ρ ≥ 7/8) we get
  ∫_{4δ≤θ≤π}P_ρ dm ≤ π/(16ρ) ≤ π/14. Hence ∫_{2J}P_ρ dm ≥ ½ − π/14 ≥ ¼, and ∫_{2J}w dm ≥ ¼ν(s ≤ δ) = ¼m(δ).
- On J: P_ρ ≤ 3 for ρ ≤ ½; for ρ > ½, P_ρ ≤ 2s/(s² + 2δ²/π²) ≤ min(π²s/δ², 2/s). Moreover ∫_0^δ s m'(s)ds ≤ (δ/2)m(δ)³, and
  ∫_δ^{1/2}s^{-1}m'(s)ds ≤ m(δ)³/δ + e²/2 (on [δ, e^{-2}] use s^{-2}L^{-3/2} ≤ −2(s^{-1}L^{-3/2})', valid for L = log(e/s) ≥ 3).
  With m(J) = δ/π and |1+t|²/4 ≤ 1, ∫_J w dm ≤ (4 + e²)δ/π + (π/2 + 2/π)m(δ)³ ≤ 4δ + 3m(δ)³.
- δ ≤ m(δ)³ for δ ≤ 1/8, since δ log(e/δ)^{3/2} increases there and equals 0.675 at δ = 1/8. Hence ∫_J w dm ≤ 7m(δ)³ and
  ∫_{2J}w dm / ∫_J w dm ≥ 1/(28m(δ)²) = log(e/δ)/28, which is unbounded.

Disclosure: I found this point while checking `STATUS_v2.md` near the end of this audit. The file had been updated during the audit
and records that paper audit 1 makes the same required change. I did not read paper audit 1's report. The analysis and proof above are
my own, and I agree that the addition is required.

## 4. Diff against version 1

- `diff ../main.tex main.tex` gives exactly 14 hunks: 30a31,33 (three macros); 46c49 (abstract); 94c97 (numbering disclaimer);
  138c141,147 (§1.3: new sentence, Theorem F, the paragraph after it); 146a156 (table row); 151c161 (summary); 156c166 (§1.4);
  159c169 (§1.5); 847c857 (Remark 7.6); 853a864,1248 (new §8); 855a1251,1252 (new first paragraph of §9); 896,900c1293 and
  902,903c1295,1296 (end of the remark after Cor. 9.2; Problems 8.3 and 8.4 replaced by Problem 9.3); 906c1299 (final paragraph).
  This is exactly the change table of `STATUS_v2.md`.
- Nothing verified is lost or altered. §§2–7 are word for word v1, except that Remark 7.6 replaces "(compare Problem 8.4)" by "; by
  Theorem F, they can even be infinite" (correct). The statements of Theorems A–E are unchanged. Removed v1 text:
  - Problems 8.3 and 8.4, now answered except for doubling weights;
  - "would need a different mechanism; multi-scale constructions, like the Cantor pair, seem to be needed", superseded by Theorem F;
  - from the final paragraph, the Prop. 4.2 sentence, still stated at Prop. 4.2 itself and vacuous for doubling weights;
  - the perturbation idea marked "We have not carried this out", now carried out in §8.
- Cross-references: §§1–7 keep their numbers (no new numbered environments or equations there; Theorem F uses the letter counter). §8 has
  Theorem 8.1, Lemmas 8.2–8.8, Props. 8.9–8.11, Lemmas 8.12–8.13, Prop. 8.14, Lemmas 8.15–8.16, Prop. 8.17, Lemma 8.18, Cor. 8.19, as in
  `STATUS_v2.md`. Old §8 is now §9 (Lemma 9.1, Cor. 9.2, Problem 9.3). In the aux file, thm:LSSU = 6.3, prop:gluedbounded = 7.3,
  lem:cones = 7.4, prop:H0lower = 7.5, rem:Ebelow = 7.6. Every \ref resolves; there is no "??" in the PDF; §8 has no numbered equations,
  and no label prob:84 / prob:R4 survives. Hard-coded numbers (ll. 95, 97, 106, 110, 894) all refer to [NTV97]: either cited, or covered
  by the l. 97 disclaimer, which now also covers NTV's Theorems 8.2/8.3 versus the paper's statements 8.1, 8.2, …
- The answer is stated exactly: abstract, ll. 141–147, l. 161 and l. 1251 say that (8.1) is necessary in every class and none of
  (8.2)–(8.6) in any of (R1)–(R5) (Theorem A, plus Theorem F with (R4) ⊂ the others). Doubling weights remain open: abstract, last
  sentence; l. 161; Problem 9.3. Problem 9.3 is exactly the "Open" item of `AUDIT.md`; its justification is incomplete only as in R1.
- Conditional dependence, as for Theorem D: l. 147 "rests on Theorem D, and thus on [LSSU, L]"; l. 166 "rests on the same
  characterization"; l. 902 "rests on Proposition 7.3, and hence on Theorem 6.3, exactly as in Theorem D", with (iii) and (iv)
  unconditional.
- Novelty: l. 166 "Theorems C, D, E and F are new as far as we can tell."

## 5. Build, metadata, writing rules

- Build in `/tmp/build_v2a2` (a copy of `v2/main.tex`): three pdflatex passes (-interaction=nonstopmode -halt-on-error), all exit 0.
  The final log has no warnings (the only match of "warning" is the banner line of the package infwarerr), no undefined or multiply
  defined references, and no overfull or underfull boxes. Output: 27 pages, 569664 bytes.
- The committed `v2/main.pdf` is current: byte-identical to the rebuild after removing /CreationDate, /ModDate and /ID, and the
  pdftotext outputs are identical.
- pdfinfo of `v2/main.pdf`:
  - Title "On the necessity of the Green-potential conditions of Nazarov, Treil and Volberg for the two-weight Hilbert transform"
    (unchanged from v1);
  - Author "Curated by Paata Ivanisvili"; Creator and Producer empty;
  - no metadata stream; 27 pages, letter.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 43) and `pdfauthor={Curated by Paata Ivanisvili}` (l. 7). The
  title page and the running heads show exactly "Curated by Paata Ivanisvili", with no affiliation, address or e-mail.
- Acknowledgment: l. 1302 is the prescribed acknowledgment sentence, identical to v1 l. 909 (not in the diff). It is still the last line
  before the bibliography, and it is the only place where any company or product name occurs. A case-insensitive scan of `main.tex` and
  of the PDF text found nothing else; the scan covered company, laboratory and product names, e-mail domains and "@", and its only false
  positives were "Bellman".
- Cleanup: `/tmp/build_v2a2` and `/tmp/v1v2.diff` removed. No auxiliary files in `v2/`. The md5s of v1 and v2 `main.tex`/`main.pdf` are
  unchanged at the end.

## Verdict

**PASS WITH MINOR REVISIONS.**

Theorem F and its proof (Theorem 8.1, Lemmas 8.2–8.17) are correct. I re-derived them independently, checked every constant (including
the roundings 3.4·10⁻¹² and 5.46·10⁻³), and confirmed the cone estimates numerically. Lemma 8.18, its remark, the doubling definition,
Corollary 8.19 and the new §1/§9 statements are valid. The diff against v1 is clean, the dependence on Prop. 7.3 is stated as for
Theorem D, and the novelty wording is right. The build is clean, the PDF is current, and the metadata, author line and acknowledgment are
exact.

**Required.**
- **R1 (l. 1299).** In the final paragraph of §9, after "The weights of Theorem~\ref{thm:D} vanish on intervals, so they are not
  doubling.", add that the first weight of Theorem C is not doubling. Its pair fails (8.2), (8.3), (8.5), (8.6) with a doubling
  second weight, so without this sentence Problem 9.3 (and l. 161) is not justified against the paper's own Theorem C. Suggested
  text (the constants are proved in §3 above):

  > The second weight of Theorem~\ref{thm:C} is doubling, but the first is not. Let $0<\delta\le\frac18$ and
  > $J=\{e^{i\theta}:\delta\le\theta\le3\delta\}$, so that $2J=\{e^{i\theta}:0\le\theta\le4\delta\}$, and write $s=1-\rho$. Since
  > $|1-\rho e^{i\theta}|^2\ge4\rho\theta^2/\pi^2$ for $|\theta|\le\pi$, every $P_\rho$ with $s\le\delta$ satisfies
  > $\int_{2J}P_\rho\,dm\ge\frac12-\frac\pi{14}\ge\frac14$, so $\int_{2J}w\,dm\ge\frac14m(\delta)$. On $J$ we have $P_\rho\le3$ for
  > $\rho\le\frac12$ and $P_\rho\le\min(\pi^2s/\delta^2,2/s)$ for $\rho>\frac12$; since $d\nu=m'(s)\,ds$ with
  > $m'(s)=\frac1{2s}\log^{-3/2}(e/s)$, this gives $\int_Jw\,dm\le4\delta+3m(\delta)^3\le7m(\delta)^3$. Hence
  > $\int_{2J}w\,dm\ge\frac1{28}\log\frac e\delta\int_Jw\,dm$.

  Any equivalent wording or proof (for example the one in paper audit 1's report) is acceptable.

**Optional.**
- **O1 (l. 166).** After the inserted sentence on Theorem F, "Heuristically, (8.4) fails for this pair …" could be read as referring to
  the pair of Theorem F. Write "for the pair of Theorem D", or move the inserted sentence after the heuristic one.
- **O2 (ll. 1234, 1247, 1299).** For precision: "an integrable u' ≥ 0" in the remark after Lemma 8.18, and "adding one nonnegative
  integrable function" in l. 1247 and l. 1299 (these are the hypotheses of Lemma 8.18 and Cor. 8.19).
- **O3 (ll. 49, 147, 866).** "Step function": U has countably many steps, accumulating at 0 (that is, at −1 ∈ 𝕋). "Piecewise constant
  function" would be more precise.
- **O4 (l. 106, unchanged v1 text).** "In Section~8 they consider" could become "In~\cite[Section~8]{NTV97} they consider", since the
  paper now has its own Section 8 with statements numbered 8.x. It may also be left as is.

## Re-review (round 1)

2026-12-07 13:05–13:09 UTC. Files: `v2/main.tex` md5 526c642538e4934b8cb488f3ba6422d6 and `v2/main.pdf` md5
518846a0925decd05078b2e4bde9fc1d (27 pp.), commit 095819ec. They were compared with the version audited above (`main.tex` md5
bfa0f930…, commit 31a3f930).

1. **Inserted text (l. 1299).**
   - A programmatic comparison shows that the insertion is my suggested R1 text verbatim, with the final period replaced by ", and the
     first weight is not doubling.". It sits after "The weights of Theorem D vanish on intervals, so they are not doubling."
   - It is correct in context. w, P_ρ and ν are the objects of §5 (l. 448). m(·) is applied only to numbers (m(δ), m'(s)), so it is the
     function m(r) = log(e/r)^{-1/2} of l. 446, while dm is the normalized arc measure. No arc measure m(J) appears in the inserted text,
     so the two uses of m do not clash. The proof of Cor. 9.2, on the same page, uses the same convention (m(δ) − m(δ/2), ∫v^{-1}dm).
   - J and 2J follow the definition of doubling before Cor. 8.19: m(J) = δ/π ≤ ½, and 2J has the same center 2δ and length 4δ.
   - The steps, rechecked:
     - |1−ρe^{iθ}|² = s² + 4ρ sin²(θ/2) ≥ 4ρθ²/π².
     - For s ≤ δ ≤ 1/8, ∫_{4δ≤θ≤π}P_ρ dm ≤ sπ/(16ρδ) ≤ π/14 and ∫_{0≤θ≤π}P_ρ dm = ½. Hence ∫_{2J}w dm ≥ ¼ν([1−δ,1)) = ¼m(δ).
     - ∫_J w dm ≤ ((4+e²)/π)δ + (π/2 + 2/π)m(δ)³ ≤ 4δ + 3m(δ)³ ≤ 7m(δ)³ follows from the stated pointwise bounds as in §3 of this report,
       using m(J) = δ/π, |1+t|²/4 ≤ 1 and δ ≤ m(δ)³ for δ ≤ 1/8.
     - ¼m(δ) = (1/28)log(e/δ)·7m(δ)³ gives the final inequality, and its right side is unbounded as δ → 0.
     - The second weight, |1−t|²/4 ≍ θ², is doubling (standard; not used in the argument).
     - `code_audit2/thmC_doubling.py` confirms the three bounds numerically.
   - The sentence reads naturally before "The first weight of Theorem F is not doubling either". Problem 9.3, l. 161 and the abstract are
     now justified against the pair of Theorem C.
2. **Diff against the audited version.** `git diff 31a3f930 095819ec -- paper/green-potential/v2/main.tex` has exactly one hunk (l. 1299).
   Lines 1–1298 and 1300–1350, and the rest of l. 1299, are identical (checked programmatically). The v1 files are unchanged (md5
   a4c64725…, 69db8f08…).
3. **Build.**
   - Three pdflatex passes on a copy in /tmp, all exit 0. No warnings, no undefined or multiply defined references, no overfull or
     underfull boxes. 27 pages, 571116 bytes.
   - The committed `v2/main.pdf` is byte-identical to the rebuild after removing /CreationDate, /ModDate and /ID. The pdftotext outputs
     are identical, and there is no "??". The passage on p. 26 typesets cleanly (rendered and inspected).
   - pdfinfo: title unchanged, Author "Curated by Paata Ivanisvili", Creator and Producer empty, no metadata stream, 27 pages, letter.
   - The prescribed acknowledgment line is unchanged and still the last line before the bibliography. The inserted text contains no
     names. The build directory was removed.

The optional items O1–O4 were not applied; they remain optional.

**Re-review verdict: PASS.**
