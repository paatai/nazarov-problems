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

(pending)

## 3. Lemma 8.18 and Corollary 8.19 (beyond the verified list)

(pending)

## 4. Diff against version 1

(pending)

## 5. Build, metadata, writing rules

(pending)

## Verdict

(pending)
