Curated by Paata Ivanisvili

# N086, second deep reading (reader B2): Yau's upper bound for smooth metrics, case n = 2

**Verdict: VALID.** The manuscript *Sharp nodal length on smooth surfaces* proves H¹(Z_u) ≤ C(M,g)√λ for every real eigenfunction on every closed connected C^∞ surface. I read
the complete proof line by line and re-derived every statement; no gap found, no repair of the manuscript needed. It uses one refereed theorem (Roy-Fortin 2015, Theorem 2.1.1). Its
statement is correct and is quoted correctly, but one step of its *printed* proof is not justified; I give the repair (Section 5, R1) and, independently, a short complete proof of the
local length bound (R2), so that the result does not depend on that paper or on Donnelly–Fefferman 1990.
For the sheet: **n = 2 is answered, affirmatively, also in the form asked by Nazarov, Polterovich and Sodin (bounded mean doubling).** Nothing here concerns n ≥ 3.

First version saved 21 December 2026, 22:47 PT, full version 23:02 PT, both before the first report was opened (23:03 PT; sha256 of the version saved before: 6f50e953…7fd5). Later changes: wording, the note under the table in Section 2, and Section 10 (comparison with the first report). The verdict did not change.

## 1. Source and provenance
Manuscript without named human authors, dated 23 September 2026, released 6 October 2026, 26 pp., DOI 10.83295/hjra-nn68, "version 1"; unrefereed; automated assistance disclosed by the
authors. PDF (md5 4156d679…) and TeX (profiles b13131d9…, subdivision ad22764e…, descent 5c72da71…, persistence 9a5a59a6…, length d79af3fc…) are in /tmp/n086b only. The TeX was compiled
here: 26 pages, same text as the PDF. The folder has had one commit (6 October 2026); no later version, erratum or withdrawal on 21 December 2026.
Refereed input: G. Roy-Fortin, Anal. PDE 8 (2015), 223–255; I read the published PDF and arXiv:1408.7101v2 (same text at the places discussed below).
A machine-checked formalization of the main theorem is reported. It was not used here.

## 2. Match
Theorem 1.1, verbatim: "Let (M,g) be a closed connected C^∞ Riemannian surface. There is a finite constant C = C(M,g) such that every nonzero real Laplace eigenfunction satisfying
−Δ_g u = λu, λ > 0, obeys H¹_g(Z_u) ≤ C√λ. Here H¹_g is Hausdorff measure for the Riemannian distance. The same constant applies to every eigenfunction in every positive eigenspace."
Theorem 5.5, verbatim: "For the finite trees considered in this section, let 𝒯_term be the collection of terminal squares and let s_term be their common side length. There is a constant C, independent of the eigenfunction and the number
of levels, such that avg_{q∈𝒯_term} N(q) ≤ C, avg_{q∈𝒯_term} E(q,0) ≤ C k s_term." Here E(q,0) = log(‖u‖_{L²(D_{Rs}(x_q))}/‖u‖_{L²(D_s(x_q))}), R = 1000, k = √λ, N = E/(ks); the squares form a grid of side s_term ∼ 1/k in an isothermal chart.

| question in the sheet | answered? |
|---|---|
| Yau, upper bound, n = 2, every closed C^∞ surface, every λ ≥ 1, C = C(M,g) | yes. "Connected" is needed (an eigenfunction may vanish on a whole component) and implicit in the sheet |
| NPS §7.3: "the expectation of the doubling exponent of f_λ on a random metric disc of radius ∼1/√λ is bounded by a constant depending only on the Riemannian metric" | yes: B₁(λ) = O_g(1), derived from Theorem 5.5 in Section 6 of this report |
| Logunov–Malinnikova §3.5: covering conjecture, and its weak form (half of the discs have bounded index) | yes, both; C depends on (M,g), on the radius constant and on the multiplicity C₁ (Section 6) |
| two-sided conjecture for n = 2 | yes, with Brüning's lower bound (1978) |
| n ≥ 3 | not addressed (other reader) |

*Note.* In Logunov–Malinnikova §3.5 the constant is called "numerical (independent of λ and of the covering)". It must depend on the metric. Example: surfaces of revolution with equator radius 1 and two arms of radius η = 1/L and length L have area ≈ 8π, and the lowest mode f(z)cos mθ of angular momentum m has λ ≈ m² and
2m nodal meridians of length ≥ 2L, so length/(√λ·area) ≳ L; the slope in the arms (half of the area) is ≈ √λ/η, so the mean doubling index is ≳ L as well. So nothing stronger than C(M,g) can hold, and for n = 2 nothing of the sheet's question stays open.

## 3. The proof, statement by statement
Notation: K = ks (s = side of the square Q), E(Q,b) = the same ratio for e^{−kb·(x−x_Q)}u, m = E(Q,b)/K, N = m at b = 0.

| statement | verdict | what I checked |
|---|---|---|
| Lemma 2.1 (profiles) | VALID | standard weak large-deviation compactness. ℓ_i on a countable basis, V = inf ℓ_i is u.s.c.; finite covers for compact F; the weights need only locally uniform convergence f_j → f; V ≡ −∞ is allowed and occurs (mass at ∂X) |
| **Lemma 2.3** (Carleman, tilt B_j of any size) | VALID | conjugation gives P₊ + P₋ as stated; (2.4) re-derived by hand and checked exactly by computer algebra on random polynomials T, p, v. Bootstrap: X² ≤ CS(D²+X) ⇒ X ≤ C√S·D, G ≤ CD (uses S ≤ √S·D). Then ‖∇v/D‖² → \|a\|², a·∇v/D → 0 in L², so the energy sits on the *one* direction e ⊥ a and the limit is 4(\|a\|²H(e,e)+H(a,a)) = 4\|a\|² tr H > 0. The potential enters only through K²p/D² → 0 and K²\|∇p\|/(SD) → 0; its sign is irrelevant |
| Lemma 2.4 (zero gradient) | VALID | maximum x_t of W−h+te·x has e·x_t ≥ 0; gradient component α e·x_t − t < 0 with α < 0; Laplacian tr h″ < 0. Then harmonic comparison with +ε(r²−\|x−a\|²) |
| **Theorem 2.2** (V is subharmonic) | VALID | Caccioppoli constant CD²; after cancelling D: S∫_G e^{−2Sχ}dμ ≤ C∫_F e^{−2Sχ}dμ, no log D/S appears. V = −∞ on F is harmless. For d > 0 the shift W = V+(b/d)·x turns the exceptional gradient into 0; for d = 0 there is none |
| Prop. 2.5 (log ‖u‖_M/‖u‖_G ≤ Ck) | VALID | S_j = jk_j, R_j ≥ j²k_j; {V = 0} is open, closed, nonempty; contradiction with −R_j/S_j ≤ −j. Covers bounded k and zero local norm. Also gives E(Q,0) finite |
| (3.2) N ≤ m+(R+1)\|b\| | VALID | factors e^{KR\|b\|}, e^{−K\|b\|} |
| Lemma 3.2 | VALID | V(x_*) ≥ −1 attained; ∫_{D₈}\|V\| ≤ 100π; Riesz mass on D₅; pointwise representation by uniqueness of subharmonic representatives |
| **Lemma 3.3** (affine correction) | VALID | harmonic part Cρ²; far sources C(Rρ)²/\|z−y\|² after subtracting the gradient (y−z)/\|y−z\|²; near sources log 3R + ½ (disk average ≥ −½, also checked numerically), where the minimum is ≥ 1/(4R²). Averages: O(1) centres per ball of radius ρ, O(2^{2ℓ}) per annulus ⇒ Cρ²(1+\|log ρ\|) and avg\|c_y\| ≤ C **independent of A** |
| **Prop. 3.4** (one step) | VALID | order A → C₁ → C₀. μ_j(D₁) = e^{−2E} ≥ e^{−2S} gives sup_{D̄₁}V ≥ −1; b_q = b+(S/K)c_y; recentering constants cancel; child frequency ρK; avg m ≤ (S/K)(¼+o(1)). No lower bound on K, no bound on \|B\|/S |
| Lemma 4.1 | VALID | S = E+C₀+Ks; L = 2C₀(R+1); K²s/(S(S+\|B\|)) ≤ K/(S+\|B\|); S/K = m+f_Q; geometric sums from K ≥ a₀ |
| Lemma 4.2 | VALID | {i<T} known before the step; M ≤ 2m₀+F_I; tilt sum ≤ 2C₁(m₀+F_I); depth-free |
| Lemma 4.3 (large slope ⇒ N > L) | VALID | V ≤ 0 with maximum 0 in D̄₁ ⇒ V ≡ 0; undoing the tilt gives liminf E(Q_j,0)/S_j ≥ R−1 against L/j |
| Prop. 4.4 (stability) | VALID | while \|b_i−b_I\|, m_i < γ\|b_I\|: \|b_i\| > L and Lemma 4.3 applies; failure probability ≤ (C_st/γ)(σ+1/P) ≤ ¼; a violation at the last level is counted |
| Lemma 5.2 | VALID | the parent is inactive, so N(Q^p) ≤ H; Prop. 3.4 with b = 0, S = HK+C₀; one child ≤ A² × average |
| **Prop. 5.3** (persistence near an entry) | VALID | negation with (H_j, 1/H_j, ⌈H_j⌉); S_j = H_jK_j ≥ H_ja₀. Entry and parent give osc ≥ 1/A, so V is nonconstant on D₂; V ∈ W^{1,1}; Lebesgue point z of ∇V with c ≠ 0; (5.3) from Poincaré plus the submean inequality (area ratios 4 and (2R+2)²); m(I_j)/\|H_jc\| → (5.3)/(r\|c\|) < σ. m is fixed before j → ∞. Grid alignment with the root checked; number of finer entries ≤ (m−2)+1; disks stay in D_{6s₀}(x_{Q₀}) |
| **Lemma 5.4** (packing) | VALID | see Section 4 |
| **Theorem 5.5** | VALID | inactive terminal squares have N ≤ H; the others are split by their last entry Q; there T = bottom and N ≤ m_T+(R+1)Σ\|Δb\|; restriction of a nonnegative integral, no conditioning; Σ\|Q\| ≤ C\|Q₀\| |
| Theorem 6.1 (quoted) | statement correct | Section 5 |
| Lemma 6.2 | VALID | radii 180s ≤ Rs, 150s, 165s, 15s, s; the square lies in D_s; H² estimate and Sobolev; scaling 60s |
| Theorem 1.1 | VALID | ε before a₀ = min{ε/A, k_min min s₀}; first level with ks ≤ ε has ks ≥ a₀; H¹(Q₀∩Z_u) ≤ Cs(s₀/s)²(1+Cks) ≤ C′k; line segments in convex coordinate squares |

*No circular choice of constants:* R → A → C₁ → C₀ → L; ε (from sup p and ε₀) → a₀; then C_st, (B_*, η_*), (P, σ), C_init, (H, δ, J), C. C₀ does not depend on a₀.
*Possible trap, checked:* for KR ≪ 1 the unnormalized ratio gives N ≥ (log R − o(1))/K even where u is almost constant, so all squares near the bottom may have N > H > L. This is harmless: an excursion that starts at such a level does not end,
so each path has at most one entry there; and in all compactness arguments S ≥ Ha₀ → ∞ absorbs log R.
*Cited, not needed or standard:* existence of smooth isothermal coordinates (DeTurck–Kazdan §1, opened); Ransford, Chapter 2 (harmonic comparison characterizes subharmonicity; book not opened, standard);
Imbert–Silvestre, Lemma 6 of arXiv:1201.3739v1 (opened; only compared); NPS Theorem 4.1, Lemma 4.14, §7.3 (opened, quoted correctly); Roy-Fortin arXiv:1510.02376, Theorem 3.1.1 (opened, q = 2 is as stated);
Logunov–Malinnikova arXiv:1605.02595, (1.1) (opened). Not opened: Brüning 1978, Dong 1992, Donnelly–Fefferman 1988 and 1990 (publisher page not accessible from here).

## 4. The packing lemma, re-derived
n(Q) = 1+#{F ∈ 𝓕 : Q ⊊ F}. Squares of one rank are disjoint; greedy selection by size gives 𝒮 with disjoint dilates DQ in each rank and Q ⊂ (2D+1)P for a discarded Q, so Σ_𝒮|Y_Q| ≥ αΣ_𝓕|Q|, α = δ(2D+1)^{−2}.
For y ∈ Y_Q let d_Q(y) be the number of larger F with 1_F(y) ≠ 1_{Q⊂F}. Then |n(Q)−n_tot(y)| ≤ d_Q(y)+J+1. If F and Q (side t = A^{−ℓ}s(F)) mismatch, the segment from y ∈ DQ to a point of Q crosses ∂F, so Q lies
within (D+1)t of ∂F; squares of side t are disjoint over all ranks; collar area ≤ 8(D+1)s(F)t+4(D+1)²t²; sum over ℓ ≥ 1. Hence Σ_𝒮∫_{Y_Q}d_Q ≤ BΣ_𝓕|F| **with B independent of the number of ranks**. Remove d_Q > M = 2B/α;
the rest overlaps at most 2(M+J+1)+1 times inside DQ₀. All steps are right. Brute-force test on random and full families (A = 2,3,4; D = 3,5,7; exact pixel integration): the rank inequality is never violated,
and the left side of (5.7) is at most 3% of the right side.

## 5. The local length bound
**What is quoted.** Roy-Fortin, Theorem 2.1.1: F real, ΔF+qF = 0 on D₃, q ∈ C^∞, sup|q| < ε₀, β = log(sup_{D_{5/2}}|F|/sup_{D_{1/4}}|F|) ⇒ H¹(Z_F∩D_{1/60}) ≤ C max{1,β}. The manuscript quotes it word for word, and its hypotheses hold.
**What I read of his proof.** Sections 4–6 completely: Carleman inequality (C1), cut-offs, all lemmas of Section 5, count of rapid disks, iteration. Two ingredients are quoted there from Donnelly–Fefferman 1990 (Prop. 5.14: length in a slow disk;
Lemma 6.3: slow squares cover all but the singular set); I could not open that paper.
**A step that is not justified as printed.** Lemma 4.2.3 needs at *every* level δ(k) = 2^{−k}δ(0) that at most c₅β* rapid disks are γ-separated with γ² = 1/δ(0). Proposition 4.2.1 is proved only for γ = δ^{−1/2}, i.e. γ² = 2^k/δ(0) at level k; with that γ the count
of rapid squares is 2^kδ(0)^{−1}β* and the final series diverges. (Also: the first level k = 0 needs δ(0) ≥ c/β*; two misprints, in the definition of A′_ν and in the inequality of Prop. 4.2.2.)

**R1 (repair).** *Let t = β+1, γ₀ = δ(0)^{−1/2}, tδ(0) < 1, δ ≤ δ(0). Then a family of M-rapid disks D(z_ν,δ) with |z_μ−z_ν| ≥ 2γ₀δ has at most Ct members, if M ≥ M₀; C, M₀ absolute.*
Proof. The separation is used only to compare |P| on one annulus, i.e. for Σ_{μ≠ν}δ/|z_μ−z_ν|. By (5.2.4)–(5.2.5) this sum is ≤ C√N/γ₀, N = number of disks. In the final inequality the first terms carry the factor
e^{6t−c₁₉N} with constants that do not depend on this comparison; fix c with C·e^{6t−c₁₉N} ≤ ½ for N ≥ ct, t ≥ 1. If the family has more than ct+1 members, keep only N = ⌈ct⌉ ≤ (c+1)t of them. Then √N/γ₀ ≤ √((c+1)tδ(0)) ≤ √(c+1), so the weights
are comparable on each annulus with absolute constants, and for M ≥ M₀ the inequality is contradictory. ∎ With γ = γ₀ at all levels, |I(k)| ≤ Cγ₀²t = Ct/δ(0), as claimed there; with δ(0) ≈ 1/(4β*) the level k = 0 contributes C/δ(0)²·δ(0) ≤ Cβ*.

**R2 (independent proof; replaces the quoted theorem).** *With absolute ε₀, C: H¹(Z_F∩D_{1/4}) ≤ C(1+β).*
1. Let ρ = 11/4, Δφ+qφ = 0 in D_ρ, φ = 1 on ∂D_ρ. If ρ²ε₀ ≤ 1, then |φ−1| ≤ 1/3 and |∇φ| ≤ C. v = F/φ satisfies div(φ²∇v) = φΔF−FΔφ = 0.
2. w = φ(v_x−iv_y) satisfies w_z̄ = −(φ_z/φ)·w̄ (from φΔv = −2∇φ·∇v; checked by computer algebra). So |w_z̄| ≤ A₀|w|.
3. a = w_z̄/w (a = 0 where w = 0), s = Cauchy transform of a·1_{D_ρ}: s_z̄ = a, |s| ≤ C, ‖∇s‖_{L²} ≤ C (the Beurling transform is an isometry). h = we^{−s} is holomorphic in D_ρ. If h ≡ 0, F = cφ has no zeros.
4. Assume F vanishes in D_{1/4} (else nothing to prove). Then sup_{D_{1/4}}|v| ≤ ½sup_{D_{1/4}}|∇v|, so m := max_{D̄_{1/4}}|h| = |h(z_*)| ≥ c·sup_{D_{1/4}}|F|, and M := sup_{D₂}|h| ≤ C·sup_{D_{5/2}}|F|. Put N_h = log(M/m) ≤ β+C.
5. In U = D_{7/4}(z_*) ⊂ D₂: by Jensen h has n ≤ N_h/log(7/6) zeros a_i in D_{3/2}(z_*). Divide by their Blaschke factors: h = ΠB_i·G, |G| ≤ M, |G(z_*)| ≥ m, G ≠ 0 in D_{3/2}(z_*). The positive harmonic function log(M/|G|) is ≤ N_h at z_*, so by Harnack one has
the bound |G′/G| ≤ CN_h on D_{5/4}(z_*) ⊃ D₁; |B_i′/B_i| ≤ |z−a_i|^{−1}+C. Hence ∫_{D₁}|h′/h| ≤ C(1+N_h).
6. The unit normal n = ∇v/|∇v| = w̄/|w| satisfies |div n| ≤ |∇ arg w| ≤ |h′/h|+|∇s|, so ∫_{D₁}|div n| ≤ C(1+β).
7. For η ∈ C_c^∞(D₁) vanishing near the zeros of h, ∫sgn(v)div(ηn) = −2∫_{Z_v}η dH¹. So 2∫_{Z_v}η dH¹ ≤ ∫|∇η|+∫η|div n|. The finitely many zeros are removed by cut-offs with ∫|∇κ| ≤ Cε. With η = 1 on D_{1/2}: 2H¹(Z_F∩D_{1/2}) ≤ 3π/2+C(1+β). ∎
Test: v = Re f, f random polynomial of degree 3–40: 2H¹ = 1.3–15.6 against a bound 13–109; H¹/(1+β) between 0.10 and 0.20.

## 6. The points named in the task
* **Bounded mean doubling, in the form of NPS.** Let r > 0 be fixed, b(x,λ) = log(sup_{D(x,r/k)}|u|/sup_{D(x,r/2k)}|u|), geodesic discs. Take charts with sup p ≤ 4 inf p =: 4p₋ and terminal side s = r/(8k√p₋) (choose the root side in [s₀/A, s₀] so that s is a grid
side; C_init is uniform for these roots, a₀ = min r/(8√p₋)). For x in a terminal square I: D_s(x_I) ⊂ D(x,r/2k) and D(x,r/k) ⊂ D_{9s}(x_I). Local boundedness at scale ks ≤ C gives b(x,λ) ≤ C+E(I,0). Theorem 5.5 gives **B₁(λ) = O_{g,r}(1)**; bounded k is trivial.
For a cover by discs B_i of radius C/k with multiplicity C₁, N(B_i) is bounded by such an exponent at every x ∈ ½B_i; average over ½B_i and sum: ΣN(B_i) ≤ C′k² ≤ C″#B_i. The weak form follows by Chebyshev. Truncating the tree earlier gives more: the mean of E at *every* scale s with ks ≥ a₀ is ≤ Cks.
* **Passage to the model at the wave scale.** No quasi-conformal model is needed for the growth part (it uses Δu+k²pu = 0 directly). Only the last step uses the small-potential equation, on discs with ks ≤ ε, uniformly.
* **Uniformity and covering.** Terminal squares tile Q₀, so there is no overlap in the sum; the discs D_{Rs} overlap but serve only to define E. Finitely many roots cover M. The only delicate covering is Lemma 5.4.
* **Nodal points of high order.** A zero of order m in I only makes E(I,0) ≥ cm−C; the local bound is linear in E and the mean absorbs it. Example: highest-weight harmonic on S², stereographic coordinate, log|u| = ℓ log(2r/(1+r²)): E ≈ ℓ log R at the pole (sup ∼ √λ), but slope/ℓ = (1−r²)/(r(1+r²)) has mean π−2 on the unit disc.
* **Dependence on the metric.** Through sup p, sup|∇p| on finitely many isothermal charts, their number and size, k_min = √λ₁ and C_init. C_init can be bounded by the same data: by Theorem 2.2 and compactness, log(‖u‖_{D_ρ}/‖u‖_{D_r(y)}) ≤ S with S ≥ C′k implies the same with C′S for any other disc D_r(y′) ⊂ D_{ρ/2};
chain these discs. So one derivative of the conformal factor suffices; smoothness is used only to integrate by parts, and the proof works for g ∈ C^{1,α}. (My remark; the manuscript claims only C(M,g).) The gradient bound is really used: for |p| ≤ 1 only, the same estimate gives subharmonicity just for S ≫ k^{4/3}, the classical exponent for bounded potentials.
* **Non-orientable surfaces.** Only local charts and the function p are used. Cross-check: the lift to the orientation cover has the same λ and twice the length.
* **Flat tori, sphere.** No conflict; for these analytic metrics the bound is Donnelly–Fefferman's.
* **Against the exponents 3/4 and 3/4−β.** There the *supremum* bound N ≤ C√λ is used on discs of radius λ^{−1/4} (length ≤ Cλ^{1/4} in each of λ^{1/2} discs). Here the *mean* doubling at that scale is O(ks) = O(λ^{1/4}), which gives λ^{1/2}.
* **Against Donnelly–Fefferman 1988.** They need a real-analytic metric, get all n, with C depending on the complex extension. Here n = 2 only, C^∞ metric, C from finitely many derivatives. For analytic surfaces the upper bound is reproved without complexification.
* **Why not in dimension three.** In (2.4) the energy may choose any e ⊥ a, so only H(a,a)+|a|²min_{e⊥a}H(e,e) is seen, not the trace. Theorem 2.2 is *false* in R³, already for harmonic functions: let β = S³ and U_S(x) = cos(βx₂)∫e^{√(β²+ξ²)x₁}cos(ξx₃)(4πS)^{−1/2}e^{−ξ²/4S}dξ. Then ΔU_S = 0 and, shifting ξ → ξ+2iSx₃,
e^{−βx₁}U_S = cos(βx₂)e^{−Sx₃²}(1+O(S²/β)) for |x| ≤ 1: the profile after the tilt B = (β,0,0) is V = −x₃², not subharmonic (numerically |S^{−1}log+x₃²| ≤ 2·10^{−2}, 5·10^{−3}, 1.3·10^{−3} for S = 10, 20, 40). A steep wave may carry any envelope in the third direction, so there is no Riesz measure, no affine correction and no persistence of slopes.
The companion manuscripts for n ≥ 3 use exactly this freedom ("corrugated in transverse directions"), so there is no contradiction. Isothermal coordinates and the local bound of Section 5 are also two-dimensional.

## 7. The weakest points, and why they hold
1. *Theorem 2.2 when |B|/S → ∞ and K/S → ∞.* The gain √S·D beats the cut-off error CD because D cancels *before* logarithms are taken. The hypothesis K²|∇p|/(SD) → 0 is sharp: for U = f(x₁)cos(mx₂), f″ = (m²−K²p(x₁))f, m ≫ K, the tilted profile has V″ = −lim K²p′/(2mS). In the descent it is paid for by the term s(Q) in f_Q, which is summable.
2. *Order of A and C₁.* The contraction needs avg excess < ρ/4 while avg|c_y| stays bounded as A → ∞; the borderline case is the logarithm in ρ²log(1/ρ), and it is harmless.
3. *Uniform (H, δ, J) from a compactness argument.* The level m depends on the limit V. It is legitimate because the property is negated for all triples at once, a₀ is fixed (S_j ≥ H_ja₀), and the persistence statement (Prop. 4.4) has constants independent of the depth.
4. *Witness sets outside their squares.* Without the boundary count the rank argument would fail; the bound B is independent of the number of levels (Section 4).
5. *The local length bound.* The refereed proof has the defect described above; R1 and R2 remove any doubt.

## 8. Attempts to refute
* *Bessel cells* J_m(kr)cos mθ: |∇log|u||/k = √(c²/r²−1) for r < c = m/k. The mean over the cell is π/2 for every c, so many cells of all sizes give bounded mean growth (numerically, mean of E over the disc 1.5m: 1.8–2.05 for m = 20…640, while max E grows to 160). A cell inserted where the slope is b has mean slope 2∫₀¹√(1+b²−t²)dt ≈ 2b,
so a cascade of cells inside steep regions would violate the theorem. It is impossible: a zero of order m′ also changes the function outside the cell (Riesz mass), and this is what Prop. 5.3 and Lemma 5.4 quantify.
* *Separated solutions* f(x₁)cos(μkx₂) for p = p(x₁): φ = log|f|/k satisfies φ′²+p = μ² (WKB), slopes ≤ √(μ²−min p); bounded growth forces bounded μ. *Turning points and tunnelling*: concave turns only at slope 0. *Oscillating p* with |∇p| ≤ Λ: slopes O(k). No conflict.
* *Warped products Σ²×_f S¹ in dimension 3*: for u(x)cos mθ, ũ = f^{1/2}u solves Δũ+k²p̃ũ = 0 on the surface, with p̃ = p(1−m²/(λf²)−V₀/λ), V₀ = f^{−1/2}Δ_{Σ}f^{1/2}, of any sign, bounded with its gradient (m² ≤ λ max f²). Theorem 2.2 and Section 5 allow any sign, so these eigenfunctions satisfy the linear bound. The claimed counterexamples for n ≥ 3 therefore cannot be of this form, which agrees with the construction described in their introduction.

## 9. Reception (21 December 2026)
No objection, erratum or withdrawal found (arXiv, OpenAlex, Zenodo, web). No named specialist has publicly reported a check; public trackers list the manuscript as unreviewed, one automated audit reports no gap. Xie–Zhang, arXiv:2610.28391v2, cite it in a list and prove the analogous Steklov bound on surfaces by themselves;
D. Goel, DOI 10.5281/zenodo.25323553 (17 December 2026), extends the method to surfaces with boundary (not checked here).

## 10. Comparison with the first report
Report A (`deep_check_N086_A.md`) has the **same verdict** for n = 2: solved, answer yes, no gap. Its table agrees with mine row by row. Differences:
1. *Roy-Fortin's theorem.* Report A compared the statement with its source and says that the proof was not re-derived. I read the proof and found the unjustified step in Lemma 4.2.3 (in print and in arXiv v2), repaired it (R1), and proved the local bound without that paper (R2).
Report A names arXiv:1908.01639, (4), as a second source; that source and Roy-Fortin both rest on Donnelly–Fefferman 1990, so only R2 makes the chain self-contained. The verdict of report A is not affected.
2. *Mean doubling and covering form.* Report A gets B₁(λ) = O(1) from Theorem 1.1 and the lower comparison in Roy-Fortin's Theorem 1; I get it directly from Theorem 5.5. For the covering form it uses chains of squares, I average over ½B_i. Both derivations are right.
3. *Report A, Section 7, item 9* (for smooth envelopes h with (J): div(Qp/|p|) ≥ 0 in the plane, hence ∫χ²|∇h|² ≤ C(osc h, χ)). I re-derived it (identity also by computer algebra; at isolated critical points the bounded field Qp/|p| carries no point mass): correct, and in agreement with the Bessel cells in Section 8.
4. *Only here:* order of all constants and the (log R)/K trap, sharpness of the gradient hypothesis, dependence on the metric, an explicit harmonic function in R³ for which Theorem 2.2 fails, the brute-force test of Lemma 5.4. *Only there:* a test of Lemma 3.3 with a random atomic measure, the cylinder example in R³ (item 10).

## 11. Proposed text for the sheet (n = 2)
\item \emph{Surfaces: solved, affirmatively (preprint).} The manuscript \cite{AIs} (no named human authors, automated assistance disclosed; dated 23~September 2026, released 6~October 2026, unrefereed)
proves $\mathcal H^1(Z_u)\le C(M,g)\sqrt\lambda$ for every real eigenfunction on every closed connected $C^\infty$ surface. Its core is Theorem~5.5: on a grid of side $s\sim\lambda^{-1/2}$ the mean of
$\log(\|u\|_{L^2(D_{1000s})}/\|u\|_{L^2(D_s)})$ is $O_g(1)$. Hence $B_1(\lambda)=O_g(1)$, the form asked in \cite[\S7.3]{NPS}, and both forms of the covering conjecture of \cite[\S3.5]{LM19} hold.
The proof (subharmonicity of rescaled $\log|u|$ after arbitrary affine tilts, by a two-dimensional Carleman estimate; decay of the growth after affine correction; a packing argument) was read
line by line by two independent readers of this project without finding a gap. The local bound used at the end, \cite[Theorem~2.1.1]{RF15}, was proved here a second time, because one step of its printed proof needs a repair.
The method is two-dimensional. As of December 2026 no specialist has publicly reported a check.
Bibliography: \bibitem{AIs} as in the sheet (add: 26 pp., version 1, the only version); \bibitem{RF15} as in the sheet (add: arXiv:1408.7101).
