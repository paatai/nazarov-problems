# Blind reconstruction B2 — reflectionless-growth (level 1: statements only)

Role: blind reconstructor (see `targets/ROLES.md`). Level 1: only the statements K1–K3 (and the
setting/hint in the task message) were given; the proofs below were reconstructed independently.

Read: `targets/ROLES.md`; `NOTE.md` §§1–4; `constructor_A.md`; `paper/reflectionless-growth/main.tex`
(virial identity (7.1), (M1)–(M3)). Not opened: `constructor_B.md`, `audit_hostile_B.md`,
`blind_reconstruction_B1.md`, `code_B/`, `code_hostileB/`, `code_blindB1/`, `AUDIT.md`,
`audit_hostile.md`, `blind_reconstruction.md`, PROGRESS/STATE/REPORT, problems.yaml.
Scratch code: `code_blindB2/` (numerics are evidence only; no proof uses them).
Because of the blindness rule the written proof (constructor B) was not seen, so the comparison
below is with the claimed statements and exponents only.

## 0. Verdicts

| claim | verdict | exponents / constants obtained here |
|---|---|---|
| K1(a) s = 2 cut lemma, log necessary | **VALID** | C = 1153 (absolute); good set of measure ≥ 3L/4; log attained: Y ≥ (2/9)log(L/16w)·m²L⁻² on 3/4 of the interval for a planar sector |
| K1(b) s > 2 cut lemma, order sharp | **VALID** | A′_s = 1/4 + 24·2^s·6^{1/(s−1)}(2 + (1−2^{2−s})⁻¹); order attained by staggered dense clusters, Y ≥ c_s Λ^{(s−2)/(s−1)}m^{s/(s−1)}L^{−s/(s−1)} on ≥ 27/28 of the interval |
| (given) s < 2 cut lemma | true (reproved, no niceness) | A_s = 1/4 + 144·2^s/(1−2^{s−2}) |
| K2 dichotomy | **VALID** | every a < a*(s) = min{(s−1)/2, 1/s}; τ, λ depend only on (s,a) for s < 2; λ ≍ (1+log₂(Λ/D))^{(2+a)/(1−2a)} for s = 2; λ ≍ (Λ/D)^{(2+a)(s−2)/(1−as)} for s > 2 |
| K3(a) growth along a sequence | **VALID** | every a < a*(s) |
| K3(b) growth for all large R | **VALID** | b = a/(1+s−a): every b < (s−1)/(s+3) (1<s<2), every b < 1/5 (s=2); s > 2: every b < b(s) := sup_{0<a<1/s} a/(1+(s−a)(1+κ)), κ = (2+a)(s−2)/(1−as) (b(2.5) ≈ 0.025, b(3) ≈ 0.0105, b(4) ≈ 0.0033); c = c(s,b,Λ) under µ(B(0,1)) ≥ 1, valid for all R > 1 |

The exponents coincide with the claimed ones; no discrepancy found. Details and minor remarks in §5.

---------------------------------------------------------------------------------------------

## 1. Setting and the facts used

µ is a Λ-nice measure on R^d (µ(B(x,r)) ≤ Λr^s for all balls; then also µ(B̄(x,r)) ≤ Λr^s by
continuity from above, so µ has no atoms), reflectionless for R^s, s > 1. For p ∈ R^d, t > 0:
D(p,t) = µ(B̄(p,t))/t^s ≤ Λ, I_>(p,R) = ∫_{|x−p|>R}|x−p|^{−s−1}dµ. For a finite Borel measure ν:

  Y_ν(t) := ∬ 1{|x−p| ≤ t < |y−p|} |x−y|^{−s} dν(x)dν(y) ∈ [0,∞],   t ∈ R,

a Borel function of t (Tonelli; the integrand is Borel in (x,y,t)); Y_ν(t) = 0 for t < 0.

Facts used (given in the task; see the paper, §2 and Prop. 7.1 / (7.1)):

* **(V) radial virial identity.** For ψ ∈ Lip_0, 0 ≤ ψ ≤ 1, supp ψ ⊂ B(p,R₀), ∫ψdµ > 0,
  m := ∫yψ(y)dµ(y)/∫ψdµ, Ω := B̄(p,R_Ω), R_Ω > R₀:

    Main + Cross = Far,  Main := ¼∬_{Ω²}|x−y|^{1−s}(ψ_x+ψ_y)dµdµ,
    Cross := ¼∬_{Ω²}|x−y|^{−s−1}(|x−m|²−|y−m|²)(ψ_x−ψ_y)dµdµ,
    Far := ∫_{R^d∖Ω} R((y−m)ψµ)(x)dµ(x),  R((y−m)ψµ)(x) := ∫K(x−y)·(y−m)ψ(y)dµ(y).

  (I re-derived the algebra: with a = x−m, b = y−m, (a−b)·(ψ_x a − ψ_y b) =
  ½|a−b|²(ψ_x+ψ_y) + ½(|a|²−|b|²)(ψ_x−ψ_y); combined with the splitting formula (Lemma 3.1 of the
  paper) and ∫(y−m)ψdµ = 0 this is (V). All integrals converge absolutely.)
* **(M3)** If z, m ∈ B̄(p,r) and |x−p| ≥ 2r, then |K(x−z) − K(x−m)| ≤ s2^{s+1}|x−p|^{−s−1}|z−m|.
* **Layer cake** (the proof of (M2)): for R > 0,
  I_>(p,R) = (s+1)∫_R^∞ u^{−s−2} µ({R < |x−p| ≤ u}) du ≤ (s+1)∫_R^∞ u^{−s−2} µ(B̄(p,u)) du.
  (From |x−p|^{−s−1} = (s+1)∫_{|x−p|}^∞ u^{−s−2}du and Tonelli.)
* The given cut lemma for 0 < s < 2 is **not** needed as an input: it is reproved in Theorem 2.3(i).

Throughout, |A| is Lebesgue measure on R.

## 2. K1: cut lemmas (all s > 0) and their sharpness

Fix a finite Borel measure ν on R^d, m := ν(R^d) > 0, and p. Let σ := (x ↦ |x−p|)_#ν, a finite
Borel measure on [0,∞) ⊂ R with σ(R) = m, and the centred maximal function

  Mσ(t) := sup_{δ>0} σ([t−δ, t+δ])/(2δ),   t ∈ R.

**Lemma 2.1 (weak type).** For λ > 0 the set E_λ := {t : Mσ(t) > λ} is open and |E_λ| ≤ 3m/λ.

*Proof.* If σ([t−δ,t+δ]) > 2λδ, then for |t′−t| < η the interval [t′−δ−η, t′+δ+η] contains
[t−δ,t+δ], so Mσ(t′) ≥ σ([t−δ,t+δ])/(2(δ+η)) > λ for η small: E_λ is open. Let K ⊂ E_λ be compact.
For t ∈ K pick δ_t with σ(I_t) > 2λδ_t, I_t := [t−δ_t, t+δ_t]. Finitely many interiors of the I_t
cover K. Among these finitely many closed intervals choose greedily, by decreasing length, those
disjoint from the ones already chosen: J_1,…,J_q, pairwise disjoint. Every non-chosen I meets a
chosen J with |J| ≥ |I|, hence I ⊂ 3J (the concentric interval of triple length). So
|K| ≤ Σ_k 3|J_k| < (3/λ)Σ_k σ(J_k) ≤ 3m/λ (disjointness of the closed J_k). Inner regularity. ∎

**Lemma 2.2 (one dyadic scale).** For δ > 0 and t ∈ R let
Y^δ(t) := ∬ 1{|x−p| ≤ t < |y−p|} 1{δ/2 < |x−y| ≤ δ} |x−y|^{−s} dν(x)dν(y) and
Y^{>L}(t) := ∬ 1{|x−p| ≤ t < |y−p|} 1{|x−y| > L}|x−y|^{−s} dν dν. Then

  (a) Y^δ(t) ≤ (2/δ)^s σ([t−δ,t]) σ((t,t+δ]) ≤ 2^s δ^{2−s} Mσ(t)²;
  (b) if ν(B̄(x,δ)) ≤ Λδ^s for every x, then Y^δ(t) ≤ 2^s Λ σ([t−δ,t]) ≤ 2^{s+1}Λ δ Mσ(t);
  (c) Y^{>L}(t) ≤ L^{−s} m²/4.

*Proof.* If |x−p| ≤ t < |y−p| and |x−y| ≤ δ, then |x−p| ≥ |y−p| − |x−y| > t−δ and
|y−p| ≤ |x−p| + |x−y| ≤ t+δ; so x ∈ A := {|·−p| ∈ [t−δ,t]}, y ∈ B := {|·−p| ∈ (t,t+δ]}, and
|x−y|^{−s} < (2/δ)^s. (a): ν(A)ν(B) = σ([t−δ,t])σ((t,t+δ]) ≤ ¼σ([t−δ,t+δ])² ≤ ¼(2δMσ(t))².
(b): Y^δ(t) ≤ (2/δ)^s ∫_A ν(B̄(x,δ))dν(x) ≤ 2^sΛν(A) ≤ 2^sΛ·2δMσ(t).
(c): Y^{>L}(t) ≤ L^{−s}ν({|·−p| ≤ t})ν({|·−p| > t}) ≤ L^{−s}m²/4. ∎

**Theorem 2.3 (cut lemmas).** Let L > 0 and E := {Mσ > 12m/L}; then |E| ≤ L/4 (Lemma 2.1), E is
open, and for every t ∈ R∖E:

  (i) 0 < s < 2 (no niceness):  Y_ν(t) ≤ A_s m² L^{−s},  A_s := 1/4 + 144·2^s/(1 − 2^{s−2});
  (ii) s = 2, ν(B(x,r)) ≤ Λr² for all balls, m ≤ ΛL²:  Y_ν(t) ≤ 1153 (1 + log₂(ΛL²/m)) m² L^{−2};
  (iii) s > 2, ν(B(x,r)) ≤ Λr^s for all balls, m ≤ ΛL^s:
        Y_ν(t) ≤ A′_s m^{s/(s−1)} Λ^{(s−2)/(s−1)} L^{−s/(s−1)},  A′_s := 1/4 + 24·2^s·6^{1/(s−1)}(2 + (1−2^{2−s})^{−1}).

Consequently, for every interval J of length L, the bound holds on the closed set J∖E, whose
measure is ≥ 3L/4 ≥ L/2. (i) is the cut lemma given in the task (with explicit A_s); (ii) is K1(a)
with C = 1153; (iii) is K1(b).

*Proof.* Pairs with |x−p| ≤ t < |y−p| have x ≠ y, so (with δ_j := 2^{−j}L, j ≥ 0)
Y_ν(t) = Y^{>L}(t) + Σ_{j≥0} Y^{δ_j}(t). Let t ∉ E, so Mσ(t) ≤ 12m/L. By Lemma 2.2(a),(b) (for (b),
ν(B̄(x,δ)) ≤ Λδ^s follows from the open-ball hypothesis by continuity from above):

  Y^{δ_j}(t) ≤ 2^s·144 δ_j^{2−s} m²L^{−2}   always,  and   Y^{δ_j}(t) ≤ 2^s·24Λ δ_j m L^{−1}   under niceness.  (2.1)

(i) Σ_j δ_j^{2−s} = L^{2−s}Σ_j 2^{−j(2−s)} = L^{2−s}/(1−2^{s−2}); add Y^{>L} ≤ m²L^{−s}/4.

(ii) s = 2: Y^{δ_j} ≤ 4 min{144m²L^{−2}, 24Λδ_j m L^{−1}}. Let j₁ := min{j ≥ 0 : δ_j ≤ 6m/(ΛL)}. If
j₁ = 0 nothing is counted below; otherwise j₁ = ⌈log₂(ΛL²/(6m))⌉ < log₂(ΛL²/m). In both cases
δ_{j₁} ≤ 6m/(ΛL) and 0 ≤ j₁ ≤ log₂(ΛL²/m) (the last quantity is ≥ 0 since m ≤ ΛL²). Hence
Σ_{j<j₁} ≤ 576 j₁ m²L^{−2} and Σ_{j≥j₁} ≤ 96Λ(m/L)·2δ_{j₁} ≤ 1152 m²L^{−2}. With Y^{>L} ≤ m²L^{−2}/4:
Y_ν(t) ≤ (1/4 + 1152 + 576 log₂(ΛL²/m)) m²L^{−2} ≤ 1153(1 + log₂(ΛL²/m)) m²L^{−2}.

(iii) s > 2: let r₀ := (6m/(ΛL))^{1/(s−1)}, the scale at which the two bounds in (2.1) agree
(24Λr₀m/L = 144r₀^{2−s}m²/L²). Σ_{δ_j ≤ r₀} 24Λδ_j m/L ≤ 48Λr₀m/L (dyadic sum). For the δ_j > r₀
(if any), the smallest one exceeds r₀, so Σ_{δ_j>r₀} 144δ_j^{2−s}m²/L² ≤ 144r₀^{2−s}(m/L)²/(1−2^{2−s})
= 24Λr₀(m/L)/(1−2^{2−s}). So Σ_j Y^{δ_j} ≤ 2^s·24Λr₀(m/L)(2 + (1−2^{2−s})^{−1}), and
Λr₀m/L = 6^{1/(s−1)} T, T := m^{s/(s−1)}Λ^{(s−2)/(s−1)}L^{−s/(s−1)}. Finally m²L^{−s} = T·(m/(ΛL^s))^{(s−2)/(s−1)} ≤ T
(this is where m ≤ ΛL^s is used), so Y^{>L} ≤ T/4. ∎

*Remark 2.3′.* (i) needs no niceness; A_s ≍ (2−s)^{−1} as s → 2⁻, and this blow-up is necessary:
the computation in the proof of Proposition 2.4 with |x−y|^{−s} ≥ 2^{−s/2}h^{−s} (h ≥ 2w) gives, for
1 ≤ s < 2 and t ∈ [9L/8, 15L/8], Y(t) ≥ (1/36)(2−s)^{−1}[1 − (16w/L)^{2−s}] m²L^{−s}, so any admissible
constant in (i) is ≥ 1/(36(2−s)).

**Proposition 2.4 (the logarithm is necessary, s = 2).** Let d ≥ 2, Λ, L > 0, 0 < w ≤ L/32, P a
2-plane through p, polar coordinates (r,φ) in P centred at p, S_w := {x ∈ P : L ≤ r ≤ 2L,
0 ≤ φ ≤ w/L}, ν_w := (Λ/π) H²|_{S_w}. Then ν_w(B(x,r)) ≤ Λr² for all balls,
m = (3/(2π))ΛLw ≤ ΛL², and for every t ∈ [9L/8, 15L/8]

  Y_{ν_w}(t) ≥ (2/9) log(L/(16w)) m²L^{−2} = (2/9) log( (3/(32π)) ΛL²/m ) m²L^{−2}.

Hence for J = [L,2L] every subset of J of measure ≥ L/2 meets [9L/8,15L/8] in positive measure, so
sup over it of Y/(m²L^{−2}) ≥ (2/9)log(L/(16w)) → ∞ as w → 0: no bound C m²L^{−2} with C absolute
holds, and the factor 1 + log₂(ΛL²/m) in Theorem 2.3(ii) is attained up to absolute constants.

*Proof.* P ∩ B(x,r) is a disc of radius ≤ r, so ν_w(B(x,r)) ≤ (Λ/π)πr². Area of S_w = (w/L)(4L²−L²)/2,
so m = (3/(2π))ΛLw ≤ (3/(64π))ΛL². For x = (r₁,φ₁), y = (r₂,φ₂) ∈ S_w:
|x−y|² = (r₁−r₂)² + 2r₁r₂(1−cos(φ₁−φ₂)) ≤ (r₁−r₂)² + r₁r₂(φ₁−φ₂)² ≤ h² + 4w², h := r₂−r₁, so
|x−y|^{−2} ≥ (2h²)^{−1} when h ≥ 2w. With dH² = r dr dφ ≥ L dr dφ on S_w,

  Y(t) ≥ (Λ/π)² L² (w/L)² ∬_{r₁ ≤ t < r₂, h ≥ 2w} (2h²)^{−1} dr₁dr₂ ≥ (Λ²w²/(2π²)) ∫_{2w}^{L/8} h·h^{−2} dh,

because for t ∈ [9L/8,15L/8] and h ≤ L/8 the set {r₁ : r₁ ≤ t < r₁+h, L ≤ r₁, r₁+h ≤ 2L} = (t−h, t]
has length h. The integral is log(L/(16w)) and Λ²w²/(2π²) = (2/9)m²L^{−2}. ∎

Numerics (`code_blindB2/sector_log.py`, evidence only): for this sector at t = 1.5L the exact Y
(quadrature, small-angle kernel) gives Y/(m²L^{−2}) = 2.99, 5.29, 7.59, 9.90, 12.20 for
w/L = 10^{−1},…,10^{−5}, i.e. ≈ 0.99·log(ΛL²/m); the rigorous lower bound (2/9)log(L/16w) is below.

**Proposition 2.5 (sharpness of the order in (iii), s > 2).** Let k := ⌈s⌉ and d ≥ k+1 (true in the
setting s < d−1). Let Λ, L > 0, 0 < r₁ ≤ L/28, N := ⌊2L/r₁⌋, Λ₁ := Λ/6. Fix a 2-plane P through p
with polar coordinates (r,φ), and orthonormal f_1,…,f_{k−1} ⊥ P. For 0 ≤ j < N put
R_j := L + jr₁/2, φ_j := (j mod 8)·4r₁/L, c_j := the point of P with polar coordinates (R_j,φ_j),
e_j := (c_j−p)/R_j, V_j := span{e_j, f_1,…,f_{k−1}}, Δ_j := (c_j+V_j) ∩ B̄(c_j,r₁) (a k-disc), and
ν := Σ_j Λ₁r₁^s · (normalised H^k on Δ_j). Then ν is Λ-nice, m = NΛ₁r₁^s ∈ [Λ₁Lr₁^{s−1}, 2Λ₁Lr₁^{s−1}]
(so m ≤ ΛL^s), and for a.e. t ∈ [L, 2L−r₁] (a set of measure ≥ 27L/28)

  Y_ν(t) ≥ c_s Λ^{(s−2)/(s−1)} m^{s/(s−1)} L^{−s/(s−1)},   c_s := 2^{−s−s/(s−1)} 4^{−2k} 6^{−(s−2)/(s−1)}.

Since r₁ ∈ (0, L/28] is arbitrary and m is within a factor 2 of 2Λ₁Lr₁^{s−1}, masses of every order
of magnitude in (0, 2Λ₁L(L/28)^{s−1}] occur, and for each of them the bound of (iii) is attained up to
a constant depending only on s; in particular Y/(m²L^{−s}) ≥ c(ΛL^s/m)^{(s−2)/(s−1)} is unbounded.

*Proof.* (Separation.) If j ≡ j′ (mod 8), j ≠ j′, then |c_j−c_{j′}| ≥ |R_j−R_{j′}| ≥ 4r₁. Otherwise
Δφ := |φ_j−φ_{j′}| ∈ [4r₁/L, 28r₁/L] ⊂ (0,1], and 1−cos x ≥ (x²/2)(1−x²/12) ≥ (11/24)x² on [0,1], so
|c_j−c_{j′}|² ≥ 2R_jR_{j′}(1−cos Δφ) ≥ (11/12)L²Δφ² ≥ (11/12)·16r₁², |c_j−c_{j′}| ≥ 3.83r₁.
(Niceness.) One piece: its density w.r.t. H^k is Λ₁r₁^{s−k}/ω_k, so for r ≤ r₁ its mass in B(x,r) is
≤ Λ₁r₁^{s−k}r^k ≤ Λ₁r^s (k ≥ s), and always ≤ Λ₁r₁^s. If B(x,r) meets Δ_j then |x−c_j| < r+r₁, hence
|x′−c_j| < r+r₁ for the projection x′ of x to P; the planar discs of radius 1.9r₁ about the c_j are
disjoint and lie in the disc of radius r+2.9r₁ about x′, so the number n of pieces met satisfies
n ≤ ((r+2.9r₁)/(1.9r₁))². For r ≤ r₁: n ≤ 4 and ν(B(x,r)) ≤ 4Λ₁r^s. For r ≥ r₁: n ≤ 4.22(r/r₁)² and
ν(B(x,r)) ≤ 4.22(r/r₁)²Λ₁r₁^s ≤ 4.22Λ₁r^s (s ≥ 2). So ν is 6Λ₁ = Λ-nice.
(Mass.) N ∈ [2L/r₁ − 1, 2L/r₁] ⊂ [L/r₁, 2L/r₁].
(Cut.) Let |t − R_j| < r₁/4. The k-discs Δ_j^∓ := (c_j+V_j) ∩ B̄(c_j ∓ (r₁/2)e_j, r₁/4) lie in Δ_j
(e_j ∈ V_j), carry mass 4^{−k}Λ₁r₁^s each, and |x−p| ≤ R_j − r₁/2 + r₁/4 < t for x ∈ Δ_j^−,
|y−p| ≥ R_j + r₁/4 > t for y ∈ Δ_j^+, |x−y| ≤ 2r₁. So Y_ν(t) ≥ (2r₁)^{−s}(4^{−k}Λ₁r₁^s)² = 2^{−s}4^{−2k}Λ₁²r₁^s.
The windows (R_j − r₁/4, R_j + r₁/4) tile [L−r₁/4, R_{N−1}+r₁/4] up to finitely many points, and
R_{N−1} ≥ 2L − r₁. Finally r₁ ≥ (m/(2Λ₁L))^{1/(s−1)} gives
Λ₁²r₁^s ≥ 2^{−s/(s−1)}Λ₁^{(s−2)/(s−1)}m^{s/(s−1)}L^{−s/(s−1)}, and Λ₁ = Λ/6. ∎

Numerics (`code_blindB2/exponents_and_clusters.py`, evidence): minimal separation 4.00r₁, full
coverage of [L,2L−r₁], at most 1 piece met by balls of radius ≤ r₁ and ≤ 0.75(r/r₁)² for r ≥ r₁.
`code_blindB2/cut_lemma_check.py` checks the deterministic chain of Theorem 2.3 on random atomic
measures in R³ (|E| ≈ 0.37–0.41 ≤ L/4 = 1.25; on R∖E the ratio Y/bound is ≤ 5·10^{−3} for
s = 1.3, 1.8, 2, 2.5, 3.5, with Λ replaced by the effective constant at the scales where pairs exist).

**Verdict K1: VALID** (both parts, including necessity of the log and sharpness of the order).

## 3. K2: the dichotomy

Notation: µ Λ-nice reflectionless for R^s, s > 1, p ∈ R^d, ρ > 0, M := µ(B̄(p,ρ)) > 0,
D := D(p,ρ) = Mρ^{−s} ∈ (0,Λ], ℓ := 1 + log₂(Λ/D) ≥ 1, 0 < a < a*(s) = min{(s−1)/2, 1/s}.
A_s, A′_s are the constants of Theorem 2.3. Note a < (s−1)/2 always, a < 1/2 for s = 2, a < 1/s for s > 2.

**Choice of τ and λ.**
* 1 < s < 2: τ := max{4, [(s+1)2^{3+3a}]^{1/(s−1−2a)}, [7·2^{s+2}·16^a A_s]^{1/(s−1−2a)}}.
* s = 2: Q_a := 112·1153·16^a, Q″_a := 16Q_a²/(1−2a)², τ := (Q″_a ℓ)^{1/(1−2a)}.
* s > 2: τ := max{4, [(s+1)2^{3+3a}]^{1/(s−1−2a)}, [7·2^{s+2}A′_s 4^{as/(s−1)}]^{(s−1)/(1−as)} (Λ/D)^{(s−2)/(1−as)}}.
* In all cases λ := max{8τ, 12s(s+1)2^{2s+3+a} τ^{2+a}}.

So τ, λ depend only on (s,a) when 1 < s < 2 (not on Λ, d); λ = 72·2^{7+a}(Q″_a ℓ)^{(2+a)/(1−2a)} when s = 2
(polynomial in log(Λ/D)); λ ≤ λ₀(s,a)(Λ/D)^{(2+a)(s−2)/(1−as)} when s > 2 (polynomial in Λ/D).

**Theorem 3.1 (= K2).** With these τ, λ: either
 (A1) µ(B̄(p,t)) ≥ (t/ρ)^a M for some t ∈ [2τρ, λρ/2] (a subset of [2ρ, λρ/2]), or
 (A2) D(p,t) > D for some t ∈ [λρ/2, λρΛ/D].

*Proof.* Suppose not:
 (H1) µ(B̄(p,r)) < (r/ρ)^a M for every r ∈ [2τρ, λρ/2];
 (H2) D(p,u) ≤ D for every u ∈ [λρ/2, T], T := λρΛ/D (note T ≥ λρ).

*Step 1 (masses).* τ ≥ 4 and λ ≥ 8τ, so 2τρ, 4τρ ∈ [2τρ, λρ/2]. With Ω := B̄(p,4τρ),
m_Ω := µ(Ω): µ(B̄(p,2τρ)) < (2τ)^aM and M ≤ m_Ω < (4τ)^aM.

*Step 2 (tail).* By the layer-cake bound, splitting at λρ/2 and T and using (H1) on [4τρ, λρ/2],
(H2) on [λρ/2, T] and µ(B̄(p,u)) ≤ Λu^s on [T,∞):

  I_>(p,4τρ) ≤ (s+1)[ ∫_{4τρ}^∞ (u/ρ)^a M u^{−s−2}du + ∫_{λρ/2}^T D u^{−2}du + ∫_T^∞ Λu^{−2}du ]
            ≤ (s+1) D ρ^{−1} [ (4τ)^{a−s−1}/(s+1−a) + 2/λ + 1/λ ].

(First integral: Mρ^{−a}(4τρ)^{a−s−1}/(s+1−a) = Dρ^{−1}(4τ)^{a−s−1}/(s+1−a); last: Λ/T = D/(λρ).)

*Step 3 (the cut function).* Let ν := µ|_Ω (finite, Λ-nice, mass m_Ω > 0), L := τρ, J := [τρ,2τρ],
E the open exceptional set of Theorem 2.3 for (ν, p, L), G := J∖E (closed, |G| ≥ 3τρ/4). The
hypotheses of Theorem 2.3 hold: for s = 2, m_Ω < (4τ)^aM ≤ (4τ)^aΛρ² ≤ Λ(τρ)² since 4τ ≤ τ²; for
s > 2 likewise m_Ω < (4τ)^aΛρ^s ≤ Λ(τρ)^s. Let B_* be the corresponding bound, so Y_ν ≤ B_* on G.
Define

  ψ(x) := |G ∩ [|x−p|, ∞)| / |G|.

ψ is a nonincreasing function of |x−p| with Lipschitz constant 1/|G|, 0 ≤ ψ ≤ 1, ψ = 1 on
B̄(p,τρ) ⊃ B̄(p,ρ), and ψ(x) > 0 only if |x−p| < sup G ≤ 2τρ; so ψ ∈ Lip_0, supp ψ ⊂ B̄(p,2τρ) ⊂ B(p,3τρ),
∫ψdµ ≥ M > 0, and the barycentre m lies in the convex set B̄(p,2τρ).

*Step 4 (identity and core).* Apply (V) with R₀ := 3τρ, R_Ω := 4τρ. The integrand of Main is ≥ 0
and equals 2|x−y|^{1−s} ≥ 2(2ρ)^{1−s} on B̄(p,ρ)², so Main ≥ ½(2ρ)^{1−s}M² = 2^{−s}ρ^{1−s}M².

*Step 5 (cross term).* If ψ_x ≠ ψ_y, say |x−p| < |y−p|, then ψ_x > 0, so |x−p| < 2τρ,
|x−m| ≤ 4τρ and (y ∈ Ω) |x−y| ≤ 6τρ; hence
||x−m|² − |y−m|²| = |(x−y)·(2(x−m) − (x−y))| ≤ 14τρ|x−y|. For all x, y,
|ψ_x − ψ_y| = |G|^{−1}∫_G |1{|x−p| ≤ t} − 1{|y−p| ≤ t}| dt, and the absolute difference of the
indicators is 1{|x−p| ≤ t < |y−p|} + 1{|y−p| ≤ t < |x−p|}. By Tonelli,

  |Cross| ≤ (14τρ/4) ∬_{Ω²} |x−y|^{−s}|ψ_x−ψ_y| dµdµ = (7τρ/2)|G|^{−1}∫_G 2Y_ν(t)dt ≤ 7τρ B_*.

*Step 6 (far field).* For |x−p| > 4τρ: ∫(y−m)ψdµ = 0, and (M3) with r = 2τρ (y, m ∈ B̄(p,2τρ)) gives
|R((y−m)ψµ)(x)| = |∫[K(x−y) − K(x−m)]·(y−m)ψ(y)dµ(y)| ≤ s2^{s+1}|x−p|^{−s−1}∫|y−m|²ψdµ, and
∫|y−m|²ψdµ ≤ ∫|y−p|²ψdµ ≤ (2τρ)²µ(B̄(p,2τρ)) < 4τ²ρ²(2τ)^aM (m minimises z ↦ ∫|y−z|²ψdµ). With Step 2
and ρDM = ρ^{1−s}M², s/(s+1−a) ≤ 1:

  |Far| ≤ s2^{s+3}τ²ρ²(2τ)^aM · I_>(p,4τρ) ≤ ρ^{1−s}M² · [ (s+1)2^{1+3a−s}τ^{1+2a−s} + 3s(s+1)2^{s+3+a}τ^{2+a}/λ ].

*Step 7 (cross term against the core).* 7τρB_* ≤ X·ρ^{1−s}M² with
* 1 < s < 2: B_* = A_s m_Ω²(τρ)^{−s} < A_s 16^aτ^{2a}M²(τρ)^{−s}, so X = 7·16^aA_s τ^{1+2a−s};
* s = 2: B_* = 1153(1 + log₂(Λτ²ρ²/m_Ω)) m_Ω²(τρ)^{−2}; as m_Ω ≥ M, log₂(Λτ²ρ²/m_Ω) ≤ 2log₂τ + log₂(Λ/D),
  so X = 7·1153·16^a τ^{2a−1}(ℓ + 2log₂τ);
* s > 2: B_* = A′_s m_Ω^{s/(s−1)}Λ^{(s−2)/(s−1)}(τρ)^{−s/(s−1)}, and
  7τρ·A′_s(4τ)^{as/(s−1)}M^{s/(s−1)}Λ^{(s−2)/(s−1)}(τρ)^{−s/(s−1)} = 7A′_s4^{as/(s−1)} τ^{−(1−as)/(s−1)} (Λρ^s/M)^{(s−2)/(s−1)} ρ^{1−s}M²,
  so X = 7A′_s4^{as/(s−1)} τ^{−(1−as)/(s−1)} (Λ/D)^{(s−2)/(s−1)}.

*Step 8 (constants).* Each of X, (s+1)2^{1+3a−s}τ^{1+2a−s} and 3s(s+1)2^{s+3+a}τ^{2+a}/λ is ≤ 2^{−s}/4:
* far-field first term: it is ≤ 2^{−s}/4 iff τ^{s−1−2a} ≥ (s+1)2^{3+3a}; for s ≠ 2 this is part of the
  choice of τ; for s = 2 it reads τ^{1−2a} ≥ 24·2^{3a}, and 24·2^{3a} < 68 < Q_a ≤ Q″_aℓ = τ^{1−2a};
* λ-term: λ ≥ 12s(s+1)2^{2s+3+a}τ^{2+a};
* X, s < 2: τ^{s−1−2a} ≥ 7·2^{s+2}16^aA_s; s > 2: τ^{(1−as)/(s−1)} ≥ 7·2^{s+2}A′_s4^{as/(s−1)}(Λ/D)^{(s−2)/(s−1)};
  s = 2: need τ^{1−2a} = Q″_aℓ ≥ Q_a(ℓ + 2log₂τ). With c := 2/(1−2a) ≥ 2:
  2log₂τ = c(log₂Q″_a + log₂ℓ) ≤ c(log₂Q″_a + ℓ), so Q_a(ℓ + 2log₂τ) ≤ Q_aℓ(1 + c + c log₂Q″_a);
  log₂Q″_a = 2 + 2log₂c + 2log₂Q_a ≤ 2 + 2log₂c + 38, hence 1 + c + c log₂Q″_a ≤ 1 + 41c + 2c² ≤ 24c² ≤ 4c²Q_a,
  i.e. Q_a(ℓ + 2log₂τ) ≤ 4c²Q_a²ℓ = Q″_aℓ. (Also τ ≥ Q_a ≥ 4.)
Therefore 2^{−s}ρ^{1−s}M² ≤ Main = Far − Cross ≤ |Far| + |Cross| ≤ (3/4)·2^{−s}ρ^{1−s}M², impossible as M > 0. ∎

*Where the hypotheses on a enter.* τ^{1+2a−s} → 0 needs a < (s−1)/2: both the far-field quadrupole
term and, for s < 2, the cut term are of the size of the self-interaction (τ^aM)²(τρ)^{1−s} of the
mass at scale τρ, to be compared with the core M²ρ^{1−s}. For s > 2 the cut term decays only like
τ^{−(1−as)/(s−1)}(Λ/D)^{(s−2)/(s−1)} (Theorem 2.3(iii) exceeds m²L^{−s} by (ΛL^s/m)^{(s−2)/(s−1)}), which needs
a < 1/s and τ ≳ (Λ/D)^{(s−2)/(1−as)}; for s = 2 the factor is logarithmic and a < 1/2. Since
(s−1)/2 < 1/s exactly when s < 2, the condition is exactly a < a*(s).

*Remarks.* (i) (H1) is used only on [2τρ, λρ/2]; so (A1) holds with t in the smaller range [2τρ, λρ/2].
(ii) The upper end λρΛ/D of (A2) enters only through ∫_T^∞Λu^{−2}du = D/(λρ). (iii) For 1 < s < 2 the
dichotomy is uniform in Λ and d. (iv) (A2) implies µ(B̄(p,t)) > (t/ρ)^sM ≥ (t/ρ)^aM (t/ρ ≥ λ/2 ≥ 16).

**Verdict K2: VALID** for every s > 1 and 0 < a < a*(s), with the τ, λ above.

## 4. K3: power growth

Let µ ≠ 0 be Λ-nice reflectionless for R^s, s > 1. Write λ(Λ/D) for the λ of §3 (for s < 2 it does
not depend on Λ/D).

**Lemma 4.1 (iteration).** Let 0 < a < a*(s), p ∈ R^d, ρ₀ > 0, M₀ := µ(B̄(p,ρ₀)) > 0. There are
radii t₀ := ρ₀ < t₁ < t₂ < … with

  2t_i ≤ t_{i+1} ≤ λ_i t_i Λ/D(p,t_i),  λ_i := λ(Λ/D(p,t_i)),  and  µ(B̄(p,t_i)) ≥ (t_i/ρ₀)^a M₀.

*Proof.* Induction: given t_i with µ(B̄(p,t_i)) ≥ (t_i/ρ₀)^aM₀ > 0, apply Theorem 3.1 with ρ = t_i.
In case (A1) take t_{i+1} ∈ [2τt_i, λ_it_i/2] with µ(B̄(p,t_{i+1})) ≥ (t_{i+1}/t_i)^aµ(B̄(p,t_i)); in case
(A2) take t_{i+1} ∈ [λ_it_i/2, λ_it_iΛ/D(p,t_i)], for which µ(B̄(p,t_{i+1})) > (t_{i+1}/t_i)^sµ(B̄(p,t_i))
≥ (t_{i+1}/t_i)^aµ(B̄(p,t_i)). In both cases 2t_i ≤ t_{i+1} ≤ λ_it_iΛ/D(p,t_i) (as λ_i/2 ≥ 4τ ≥ 2 and
Λ/D ≥ 1), and multiplying gives the mass bound. ∎

**Theorem 4.2 (K3(a)).** limsup_{R→∞} µ(B(0,R))/R^a > 0 for every a < a*(s).

*Proof.* For a ≤ 0 this is clear (µ(B(0,R)) is nondecreasing and eventually positive). For
0 < a < a*(s) take p = 0 and ρ₀ with M₀ > 0 (µ ≠ 0); by Lemma 4.1, t_i → ∞ and
µ(B(0,2t_i)) ≥ µ(B̄(0,t_i)) ≥ (t_i/ρ₀)^aM₀, so the limsup is ≥ 2^{−a}ρ₀^{−a}M₀ > 0. ∎

**Theorem 4.3 (K3(b)).** Assume µ(B(0,1)) ≥ 1. Then for every R > 1, µ(B(0,R)) ≥ cR^b, where
* 1 < s < 2: any b ∈ (0, (s−1)/(s+3)), c = (λΛ)^{−b}, λ = λ(s,a), a := b(1+s)/(1+b);
* s = 2: any b ∈ (0, 1/5), c = c(b,Λ);
* s > 2: b = b_a := a/(1 + (s−a)(1+κ)), κ := (2+a)(s−2)/(1−as), for any a ∈ (0,1/s), c = c(s,a,Λ);
  hence every b < b(s) := sup_{0<a<1/s} b_a (e.g. a = 1/(2s): b = (1/(2s))/(1 + (s − 1/(2s))(1 + (4+1/s)(s−2)))).
For a general µ ≠ 0 the same holds for all R > ρ₀ with c depending on (s,b,Λ/D(0,ρ₀),ρ₀,M₀).

*Proof.* Take p = 0, ρ₀ = 1 in Lemma 4.1: M₀ = µ(B̄(0,1)) ≥ 1, hence Λ ≥ M₀ ≥ 1, and
D(0,t_i) ≥ t_i^{a−s}, so Λ/D(0,t_i) ≤ Λt_i^{s−a} and

  t_{i+1} ≤ λ_i Λ t_i^{1+s−a}.                                                         (4.1)

For R > 1 choose i with t_i < R ≤ t_{i+1}; then µ(B(0,R)) ≥ µ(B̄(0,t_i)) ≥ t_i^a.
* 1 < s < 2: λ_i = λ(s,a). By (4.1), t_i ≥ (R/(λΛ))^{1/(1+s−a)}, so µ(B(0,R)) ≥ (R/(λΛ))^{a/(1+s−a)}.
  For b ∈ (0,(s−1)/(s+3)), a := b(1+s)/(1+b) gives a/(1+s−a) = b and a < (s−1)/2 ⇔ b(s+3) < s−1.
* s = 2: λ_i = 72·2^{7+a}(Q″_aℓ_i)^{κ₂}, κ₂ := (2+a)/(1−2a), ℓ_i = 1 + log₂(Λ/D(0,t_i)) ≤ 1 + log₂Λ + 2log₂t_i
  ≤ (1 + log₂Λ)(1 + 2log₂t_i). For ε > 0 put C_ε := sup_{t≥1}(1 + 2log₂t)^{κ₂}t^{−ε} < ∞; then
  t_{i+1} ≤ K t_i^{3−a+ε} with K := 72·2^{7+a}Q″_a^{κ₂}(1+log₂Λ)^{κ₂}C_εΛ ≥ 1, so µ(B(0,R)) ≥ (R/K)^{a/(3−a+ε)}.
  For b ∈ (0,1/5): a := (1/2 + 3b/(1+b))/2 lies in (3b/(1+b), 1/2) (as b < 1/5), so a/(3−a) > b, and
  ε := a/b − 3 + a > 0 gives a/(3−a+ε) = b.
* s > 2: since Λ/D ≥ 1, the τ of §3 satisfies τ ≤ τ₀(s,a)(Λ/D)^{(s−2)/(1−as)} and λ ≤ λ₀(s,a)(Λ/D)^κ
  (λ = max{8τ, c₃τ^{2+a}} ≤ max{8,c₃}τ^{2+a}). By (4.1), t_{i+1} ≤ λ₀Λ^{1+κ}t_i^{1+(s−a)(1+κ)}, so
  µ(B(0,R)) ≥ (R/(λ₀Λ^{1+κ}))^{b_a}.
General µ: run Lemma 4.1 from ρ₀ with M₀ > 0, D₀ := D(0,ρ₀); then D(0,t_i) ≥ D₀(t_i/ρ₀)^{a−s} and the
same computation in the variable t/ρ₀, with Λ/D₀ in place of Λ, gives µ(B(0,R)) ≥ M₀ c′ (R/ρ₀)^b for R > ρ₀. ∎

Numerical values of the s > 2 exponent (`code_blindB2/exponents_and_clusters.py`; arithmetic only):
b(2.01) ≈ 0.152, b(2.1) ≈ 0.081, b(2.5) ≈ 0.025, b(3) ≈ 0.0105, b(4) ≈ 0.0033, b(6) ≈ 7.9·10^{−4},
b(10) ≈ 1.5·10^{−4} (b(s) → 1/5 as s → 2⁺). For 1 < s ≤ 2 the thresholds (s−1)/(s+3) and 1/5 are
exactly those claimed (0.0698 at s = 1.3, 0.111 at s = 1.5, 0.184 at s = 1.9).

**Verdict K3: VALID**, (a) for every a < a*(s), (b) with exactly the claimed exponents; under
µ(B(0,1)) ≥ 1 the constant depends only on (s,b,Λ) and the bound holds for all R > 1.

## 5. Comparison with the claims, checks, and minor remarks

1. **No discrepancy with the statements.** All exponents coincide with the claimed ones:
   a*(s) = min{(s−1)/2, 1/s} in K2/K3(a); b < (s−1)/(s+3) (1<s<2), b < 1/5 (s=2) and an explicit
   b(s) > 0 (s>2) in K3(b). I did not find a better exponent by this method: with Ω or the cut placed
   at any scale ≍ τρ, both error terms contain the self-interaction (τ^aM)²(τρ)^{1−s}, so a < (s−1)/2 is
   intrinsic to the method; for s > 2 the loss a < 1/s is forced by the sharp Proposition 2.5.
2. **Small strengthenings (not needed).** (a) The cut lemmas hold off one open set E ⊂ R with
   |E| ≤ L/4 that does not depend on the interval, so the good set has measure ≥ 3L/4 in every
   interval of length L. (b) The given s < 2 lemma is true without any niceness assumption
   (Theorem 2.3(i)), with A_s = 1/4 + 144·2^s/(1−2^{s−2}); the blow-up A_s ≍ (2−s)^{−1} is necessary.
   (c) In K2 the first alternative holds with t ∈ [2τρ, λρ/2]. (d) For s < 2 the K2 constants are
   independent of Λ and d; in K3(b) for s < 2 one gets c = (λ(s,a)Λ)^{−b} for all R > 1.
3. **Points checked in detail** (each could have hidden a gap; none did): measurability of the cut
   set G (closed) and of Y_ν (Tonelli); ψ ∈ Lip_0 with supp ψ ⊂ B̄(p,2τρ) ⊂ B(p,R₀), R₀ < R_Ω; the
   barycentre lies in B̄(p,2τρ); (M3) is applied with r = 2τρ and |x−p| > 4τρ = 2r; the hypothesis
   m ≤ ΛL^s of K1 holds for ν = µ|_{B̄(p,4τρ)}, L = τρ, once τ ≥ 4 (it uses M ≤ Λρ^s); the logarithm
   for s = 2 is controlled through m_Ω ≥ M; the tail I_>(p,4τρ) uses (H1) on [4τρ, λρ/2], (H2) on
   [λρ/2, λρΛ/D] and only Λ-niceness beyond (this is why the range of (A2) is [λρ/2, λρΛ/D]); the final
   contradiction has a margin 1/4; (A2) gives mass growth with exponent s ≥ a; in K3(b) the gap
   ratio t_{i+1}/t_i ≤ λ_iΛ/D(0,t_i) ≤ λ_iΛt_i^{s−a} is what limits b, and for s ≥ 2 the dependence of
   λ_i on Λ/D(0,t_i) (logarithmic for s = 2, polynomial for s > 2) is absorbed as shown.
4. **Weak (1,1) constant.** The proof of Lemma 2.1 selects disjoint *closed* intervals; this matters
   because σ may have atoms (ν may charge spheres centred at p), so disjoint open intervals sharing an
   endpoint would not suffice.
5. **Comparison with the written proof**: not possible under the blindness rule (constructor_B.md not
   opened); the coordinator should check that the written proof's cut lemma for s ≥ 2 and its choice of
   ψ agree with §§2–3, or at least that its exponents coincide (they coincide with the statements).
6. **Numerics (evidence only).** `code_blindB2/sector_log.py` (log in K1(a)), `cut_lemma_check.py`
   (deterministic chain of Theorem 2.3 on random measures), `exponents_and_clusters.py` (staggered
   clusters; exponent tables), `algebra_check.py` (symbolic/numeric check of the exponent algebra in
   Theorem 2.3(iii), Step 6, Step 7 and K3(b): all identities reduce to 1).

Status: COMPLETE. Verdicts: K1 VALID, K2 VALID, K3 VALID (level 1).
