Curated by Paata Ivanisvili

**Verdict: all eight statements are true as formulated and proved. Statements 1, 1', 2, 3, 4, 5, 6: VALID. Statement 2': VALID WITH FIX (one missing term in (9'), the repair is complete in Section 4). No gap in the logic, no hidden dependence of constants on F, φ or h, both orientations covered.** Two points concern the meaning, not the truth: Statement 3 in the version {φ>0, φ(0)=1} is empty for generic pairs, because they admit no quasiconformal h at all (R2; the version with 1/C ≤ φ ≤ C has content, and the sheet text must use it); Statement 5 excludes already K-quasiconformal maps for every fixed K (R1). The question of the source (small max|q|, φ chosen after F, arbitrary constant) stays open; the label "partial" is right.

| Statement | Verdict | Remark |
|---|---|---|
| 1 (one-sided bounds, φ before F) | VALID | cosmetic F1, F3 |
| 1' (local form) | VALID | |
| 2 (one F against all φ, 1+c∣λ∣log(1/∣λ∣)) | VALID | F9: only a.e. bounds for Dh, D(h^{-1}) are used |
| 2' (one-sided, (1+κ)-qc maps) | VALID WITH FIX | F2 |
| 3 (category) | VALID | content only for P_C, see R2; F4, F5 |
| 4 (a), (b) (scale-invariant smallness) | VALID | |
| 5 (q=-N^2, F=sinh(Nx)) | VALID | true for every K-qc h, see R1 |
| 6 (the map of the source, one F) | VALID | |
| Map of the source in the introduction | correct | compared with arXiv v1 and v2 |
| Comparison with (A1), (A3) | correct up to wording | F6, F7 |
| Claims of novelty | fair | one reference to be added, F10 |

Audited: constructor_B.md, md5 f74e9f42703eea57b74aa80660562a7d; blind_statements_B.md, md5 9dcfc9ee6e36b4bc205d94db1089bb48. Started 29 December 2026, 18:47 PT. No other report on this target was read. Small test programs: `n082_B_audit_hostile_code/` (no conclusion depends on them alone).

# Details

## 1. Part I: Statements 1 and 1' (Theorem 1, Corollary 1, Theorem 1')

| Step | What I checked | Result |
|---|---|---|
| Imported Lemma 2 of the second folder (structures g, b) | proof read again: walk with step σ q(γ), stopping, (S1)-(S4); η_2 and C_1 are fixed before M, only the step σ of the walk depends on M | correct |
| Lemma 1, mirror σ=+1 | g=-g_-, b=-b_- for (-θ_0,-ς): T=-T_-, (S2) becomes -Re g ≤ C_1, (S3) has the sign -σ/M Re b | correct |
| Lemma 2 (univalence) | the three integrals give 0.267 d < d/2 for β_0=1/16 | correct |
| Lemma 3 (angle, K-qc) | blow-up in the image with ρ_k, kernel theorem, Herglotz, case ω* finite excluded by ∂_s ≥ 0; both signs of the angle | correct |
| Lemma 4 | (i) half disc of radius 1/2 lies in Q (distance of the slanted line 0.67), Mori; (ii),(iii) at η_3=0 by reflection, then compactness | correct |
| Proposition 1 | signs of (1), (2), (3) for σ=+1 and -1; sum of the errors 0.64 ε' < ε' | correct, one cosmetic point (F1) |
| Lemma 5 | (a) 0.15+0.125 < 0.5 (times c_2 l^2); (b) compactness of the set X, r_0 uniform | correct |
| Steps 3-5 | equation for the exponent ρ, contraction, (6), (D1)-(D3), both signs ς_k | correct |
| Order of the constants | (K,ε') → η, C(K,η), η_2, C_1, ω_0, y_*, η_3, C_2 → polygon G, ρ → r_1, r_0, S, Λ_0=LS → M → (g,b) → δ → 0. No circle | correct |
| Corollary 1 | s=∣h(1/2)∣ in [c_K,1], L'=L/c_K | correct |
| Theorem 1' | only the maps h_δ are used in Steps 4-5; D convex, closure of D in 𝔻 | correct |

(F1, cosmetic) In Proposition 1 the bounds |arg r_i| ≤ 2 ω_0 and |log|r_i|| ≤ log 3 need |r| ≥ 1/3; so one must take η_3 ≤ 1/10 (allowed: K(η_3) decreases with η_3).

## 2. The map of the source, checked in the source (arXiv:math/0402412, v2 pp. 13-14, 30; v1 p. 31)

* Lemma 3.3: φ is built from q alone, 1-c_1||q|| ≤ φ ≤ 1. Lemma 3.4: h: 𝔻 → 𝔻 onto, h(0)=0, K ≤ 1+c_2||q||. The question in Section 7.1 is quoted correctly in both versions.
* Own computation: with v_x=-φ^2 u_y, v_y=φ^2 u_x and w=u+iv one gets w_z̄=(1-φ^2)(u_x+iu_y)/2, w_z=(1+φ^2)(u_x-iu_y)/2. So μ=((1-φ^2)/(1+φ^2)) conj(u_z)/u_z, as in Statement 6 and in the proof of Lemma 3.4 of the source (there: w_z̄=((1-φ^2)/(1+φ^2)) conj(w_z), the same thing). **Correct.**
* Statement 6 treats h_φ for every φ with 1/C ≤ φ ≤ C; the source uses only its φ of Lemma 3.3. The larger class is stated openly in the text.
* The lemmas imported from the second folder: `AUDIT.md` there records that they were recomputed by the recorder ("third reading"). I derived them again (Section 1). So "audited" is a fair label.

## 3. Literature and novelty (search of 29 December 2026, not exhaustive)

* 53 citing works of the source listed by OpenAlex (titles read), three web searches, three full texts searched by keyword ("Lipschitz", "quasiconformal"). No paper found that has any of Statements 1-6 or a result in the opposite direction.
* arXiv:2611.33801 (Kukavica, Xu) exists and is described correctly by the constructor (large potentials, vanishing order of size sqrt(M log M)).
* Not mentioned by the constructor: (i) arXiv:2612.41436 (Kukavica, Xu, 24 December 2026, nodal length for bounded real potentials): uses u/a with a positive solution a, but no map h; no overlap. (ii) Astala, Iwaniec, Martin, Elliptic partial differential equations and quasiconformal mappings in the plane (2009), Theorem 16.2.1 (as quoted in arXiv:1711.00041; I did not open the book): textbook form of the factorization u=U o h; should be cited together with Alessandrini-Magnanini. (iii) arXiv:2407.21145 (planar elliptic measures via quasiconformal maps): bi-Lipschitz maps that depend on the matrix A only, not on u; no overlap.
* The words "new as far as I can tell" are fair for all six theorems. Statement 5 is elementary (one page), and Statement 6 sharpens Part B (1), (5) of the sheet; both are presented so.

## 4. Part II: Statements 2 and 2' (Theorems 2, 2')

| Step | What I checked | Result |
|---|---|---|
| Lemma 6 | both cases N(1-r) ≥ H and ≤ H recomputed; 1/16-1/80=1/20 in (iii); factor 3^j from 2^j (3/2)^j | correct |
| Functions S, b, Z | (1-∣z∣^2)∣zZ''/Z'∣ ≤ 1/2, ∣Z∣ ≤ 1.20 < 4/3, ∣b∣ ≤ 2 Λ | correct |
| Lemma 7 (i)-(v) | change of variables, cancellation of the S'-terms (also numerically, `check_identities.py`), log(1/t) ~ C_3 n^2 ≤ C Λ^5, Koebe and Harnack for the maximal functions | correct |
| Lemma 8 | chain of rotations, FJM Theorem 3.1 on discs, Fubini with E(w) ≤ E*(z) | correct |
| Lemma 9 | matrix A, error 4 κ^2, two integrations by parts, Re(h_z-1) enters linearly only through 2 κ; sign and constant tested numerically (`check_first_order.py`) | correct |
| Lemma 10 | lower bound for the gradient, choice of m, maximum principle for the holomorphic part | correct |
| Places, (9)-(11) | r_{m,ν}=r_* 2^{-ν/2}, sum of the radii, 2^m r ≤ r_*; error e_1 | correct |
| End of the proof | 0.45 π/e-0.0125 > 0.5; A e^{2 Λ} Λ^6 bounded; both cases for A_ν; order r_* → c_0 → λ_0 → F → (φ,h) | correct |
| Lemma 8' | affine approximation on every disc, principal solution, Cauchy | correct |
| Theorem 2' | choice of χ, masses 2 π r, both one-sided cases, signs | correct after the repair F2 |

**F2 (to be fixed): the displayed inequality (9') is not justified in case (b).** The proof of Lemma 9 uses |h_z̄| ≤ 2 κ for the term with E. This holds for bi-Lipschitz maps and in case (a), but in case (b) (only |D(h^{-1})| ≤ 1+κ) h_z may be large, and only |h_z̄| ≤ κ|h_z| is known.
*Repair (complete).* |∫ h_z̄ E| ≤ κ ∫ |h_z||E| ≤ κ ∫ |E| + κ ∫ |h_z-1||E| ≤ κ ∫ |E| + C κ^2 (1+log(1/s)) ∫ |E|*, by Lemma 8' and the Fubini argument of Lemma 8. So add the term κ^2 (1+log(1/s))^2 ∫ |E|* in the braces of (9'). It is harmless: E=(f ψ_z-Θ_zz)+e_1 ψ_z. In the coordinate z the first part is β(S ∂_zΨ_1-χ_zz+b'χ_z)+β_z(S Ψ_1-χ_z), which is at most C+C(1+Λ)t^{-1} 1_{1-2t≤|z|≤1-t}; with the comparison of Lemma 7(iv) its maximal function has integral ≤ C(1+Λ), after scaling Cr(1+Λ). For the second part Lemma 7(iv) gives ∫ (|e_1 ψ_z|)* ≤ C A r^2 e^{2 Λ} Λ^6 ≤ C r. Hence the new term is ≤ C κ^2 (log(1/|λ|))^C r ≤ κ r for |λ| ≤ λ_0, and "the right side of (9') is ≤ C m_0 κ r" remains true. Nothing else changes.

## 5. Parts III, IV, V: Statements 3, 4, 5, 6

| Step | What I checked | Result |
|---|---|---|
| Thm 3, G_{K,L} closed | both one-sided bounds are Lipschitz conditions on discs and pass to the limit; h_i^{-1} → h^{-1} on compact subsets of h(𝔻) | correct |
| Thm 3, complement dense | at most one φ (up to factors) is constant near the circle; φ_1 by perturbation; {∣z∣≤1-ε} u K has connected complement in 𝔻; Theorem 1' in a disc D near the circle | correct |
| Thm 3, conclusion | Kuratowski-Ulam needs only a countable base of P; (b) the set of F is exactly the intersection of the open dense sets | correct |
| Lemma 11, (12) | 2B 2 π/0.36 = 34.9 B ≤ 40B; J_k ≥ 5/s_k; also tested on lacunary H (`check_energy_power.py`), large reserve | correct |
| Lemma 12 | Harnack and interior estimates, C_8 does not depend on k, j, ε_k | correct |
| Lemma 13 | scaling of Theorem 1' to {∣ζ∣<1/3}, normalization at 1/6; constant c by replacing φ_i; w_k → 0 | correct |
| Lemma 14 | T_i and the ring k(i+1) are disjoint; sum 1/2 η + 2^{-i-1} η ≤ η; approximation in discs r_i → 1 | correct |
| Lemma 15 | multiplicity of the arcs between 1 and 5, quasisymmetry after reflection (h maps 𝔻 onto 𝔻 is used here), both cases | correct |
| End of Thm 4 | Chebyshev: at most (B/m)J_k bad squares; order: ε, (K_m,F_m,η_m,k_m), N_m, blocks, F; only then φ, h, B, K, L, S, c_6, m | correct; F does not depend on φ, h, K, L, C in (a) |
| Bi-Lipschitz maps onto other domains | ρ_{k,j}/s_k in [1/(6L),L/6] for all j | correct |
| Theorem 5 | limit h is onto ℝ²; U harmonic polynomial of degree 1 (two ends of the zero set); average in y, Φ=ae^x+be^{-x}, a=b=0 | correct |
| Theorem 6 | (13) uniform in φ; β=(-1)^ν m_φ(z_0); power map with exponent (1+β)/(1-β); order c_1 → T → s_2, η → s_1 → F | correct |

No constant depends secretly on F, φ or h. Both orientations are covered (replace h by its conjugate). The boundary behaviour of h is used only in Lemma 15 and in Lemma 8', where h maps 𝔻 onto 𝔻 and extends by reflection. Measurability: only the Lebesgue theorem for the 2K-Lipschitz functions V_0 o h_0 on the sides, a.e. derivatives of W^{1,2}_loc homeomorphisms, and the fact that quasiconformal maps preserve null sets are used.

## 6. Two findings on the meaning of the statements (no error, but the texts must say it)

**R1. Statement 5 is an obstruction to uniform quasiconformality, not to Lipschitz bounds.** *For every K there is N_0(K) such that for N ≥ N_0, q = -N^2, F = sinh(Nx), no positive solution φ in 𝔻 admits a K-qc homeomorphism h of ½𝔻 onto a plane domain with (F/φ) o h^{-1} harmonic.* (L-bi-Lipschitz maps are L^2-qc, so Statement 5 follows.)
*Proof.* If not, rescale by N_i and normalize h_i(0)=0, |h_i(1)|=1. Limits: φ>0, Δφ=φ in ℝ², h a K-qc homeomorphism of ℂ, U=(sinh x/φ) o h^{-1} harmonic. As in the text (only the quasicircle property is used there) |U(w)|=c_0 dist(w,γ), γ=h({x=0}) a line. By quasisymmetry dist(h(z),γ) ≥ c|h(z)-h(iy)| ≥ c(1+|z|)^{-C} for |x| ≥ 1, z=x+iy. So φ(z) ≤ C e^{|x|}(1+|z|)^C for |x| ≥ 1. (*) Write φ(z)=∫_{|ξ|=1} e^{z.ξ}dμ(ξ), μ ≥ 0 (representation of positive solutions, Caffarelli-Littman). If ξ_0 in supp μ, ξ_0 ≠ ±e_1, then φ(R ξ_0) ≥ μ(B(ξ_0,r)) e^{R(1-r^2/2)}, while (*) (after a shift by e_1 and Harnack if ξ_0=±e_2) gives φ(R ξ_0) ≤ C e^{R|ξ_0.e_1|}(1+R)^C; false for small r and R → ∞. So φ=ae^x+be^{-x}, say a>0. Then u(x,0) ≤ 1/(2a) for x>0, but |u(x,0)|=c_0 dist(h(x),γ) ≥ c|h(x)-h(0)| → ∞. Contradiction. QED
So the sentence "a function C(||q||) must tend to ∞" is true, but already the dilatation K must tend to ∞. The source has K ≤ 1+c_2||q|| for small q only.

**R2. Statement 3 with P={φ>0, φ(0)=1} is true but empty for generic pairs: they admit no quasiconformal h at all.** *For (F,φ) in a dense G_δ of Sol x P_1 there is no quasiconformal homeomorphism h of 𝔻 onto a plane domain (no K, no bound on dh) with (F/φ) o h^{-1} harmonic.*
*Proof.* (1) Let Q_n={0<x<4, 1/n<y<4}, p=1+i, and let v be continuous on the closure with |v-x/y| ≤ 1/2. Let h be K-qc on a neighbourhood of the closure, V=v o h^{-1} harmonic. Then V+1/2 ≥ 0, V+1/2 ≥ n/2 on the image of {y=1/n, 1/2<x<3}, whose harmonic measure at h(p) is ≥ c_K>0 for all n (Mori). So 2 ≥ V(h(p))+1/2 ≥ c_K n/2, false for n>4/c_K. (2) The functions φ in P_1 that vanish on some open arc of the circle are dense in P_1: if 0 is not an eigenvalue, take boundary data φ_0(r ζ) without a short arc of small mass, r → 1 (maximum principle for first eigenvalue >0); in the critical case P_1 is one function, which vanishes on the whole circle. For such φ, by Hopf's lemma, φ(e^{it}(1+is ζ))/(c_0 s) → y uniformly on Q_n as s → 0. By Lax-Malgrange there is F in Sol close to a given F_0 on {|z|≤1-ε} with F(e^{it}(1+is ζ)) close to x on Q_n. For small s (1) shows that (F,φ) has no K-qc h. (3) The pairs with some h in H_K form a closed set. Now intersect over K. QED
For P_C={1/C ≤ φ ≤ C} the map h_φ of the source always exists with K ≤ C^2, and Statement 3 has content. By the theorem of Kuratowski and Ulam, R2 alone gives Statement 3(a) for P_1, without Part I and without any relation to Lipschitz bounds. **So the sheet text (A8) must be stated for P_C, not for P_1**, and the sentence "a generic F defeats all φ outside a set of first category" should name P_C.
Statements 1, 2', 4 and 6 have content in this sense: if φ has two-sided bounds (for 2': if φ is within O(|λ|) of a constant), the map of the source is a K-qc map of 𝔻 onto 𝔻 for every F.

## 7. The three points that decide the validity (own derivation)

**P1. One inequality on the boundary is enough (Proposition 1; Statements 1, 1', 3, 4).** Let w=2u_z have, in the coordinate Z with Z'=e^b, the form r e^{i θ_0+g}, |arg r| small, T=θ_0+Im g. Let Y: H → h(Z(Q)) be conformal, F_1 the complex gradient of U o Y, Ψ=arg(wF_1), H=-log|∇U o Y|; both are harmonic, |Ψ|<π/2.
On χ(J): Lemma 3 gives ς Ψ ≤ ς T+C cos T+2 η, and (S3) turns this into ς θ_0+5 η-(σ/M)Re b. The single bound |D(h^{-1})| ≤ Λ_0 (σ=-1: |∇U| ≤ Λ_0|∇u|) or |Dh| ≤ Λ_0 (σ=+1: |∇u| ≤ Λ_0|∇U|) gives σ H ≤ log Λ_0+log 3+C_1+σ Re b. In ς Ψ+(σ/M)H the function b disappears, and the boundary value is ≤ ς θ_0+5 η+C(Λ_0)/M. The rest of the boundary has harmonic measure ≤ ε'/100 from iy_*, except two arcs that shrink as δ → 0 while (g,b) is fixed; there the bound C_b (depending on g,b) is harmless. At the interior point only |H(w_*)| ≤ C_2 is used, and C_2 comes from a compact family of *limit* configurations, which do not contain (g,b). So M may be chosen after C_2 and Λ_0.
*What could break it:* Λ_0 must not depend on δ. It is L S, where S bounds |h(z)-h(z')|/|z-z'| at distances in [r_0,r_1] for all normalized K-qc maps, and r_0 is uniform by Lemma 5(b), because the mismatch functions V_0 o h_0 are 2K-Lipschitz for K-qc h_0 and depend continuously on h_0. An h with very large |Dh| at small scales (allowed for σ=-1) makes -H/M smaller at the boundary and so does not help the opponent; at iy_* it is excluded by compactness. An affine h(z)=z+k conj(z), 0 ≤ k < 1, gives cot(arg F_1)=cot(arg F)/K, in agreement with Lemma 3.

**P2. Robustness in φ (Statements 2, 2').** At a place of radius r and gain Λ the functions ψ, Θ are built for f. If φ is any positive solution with |∇φ| ~ A there, then 2(F/φ)_z=m_0(f+e_1), |e_1| ≤ CAr(1+|f|), because |F| ≤ 2r. Lemma 9 with E=(f ψ_z-Θ_zz)+e_1 ψ_z gives
c A r^2 Λ ≤ C r (κ+κ^2 Λ^16)+C κ A r^2 e^{2 Λ}Λ^6. The last term is ≤ C κ r if e^{2 Λ} ≤ A^{-1/32}. So κ ≥ cAr Λ, and with r=r_* 2^{-ν/2}, A ~ 2^ν a_0|λ| this is c|λ| 2^{ν/2} Λ_ν ≥ c|λ|log(1/|λ|) for all ν. The number of places is finite and depends on λ only; φ selects one of them. The gradient of φ is never small (Lemma 10: ≥ a_0|λ|), and if it grows fast towards |z|=1/2, the levels m catch it.

**P3. The harmonic freedom is exhausted (Statement 4).** v=log(φ/φ_0) satisfies div(φ_0^2 ∇v)=-φ_0^2|∇v|^2. The circular mean of v decreases by at most 2B, so ∫(1-|z|)|∇v|^2 ≤ 40B. Hence the means over j of e_{k,j}^2 have a sum ≤ 16B over all rings. In the block m there are N_m ≥ 16C_8^2 m/η_m^2 rings, so one ring has at most (B/m)J_k squares in which v oscillates more than η_m. A one-sided bound for h: 𝔻 → 𝔻 leaves at least c_6(K,L)J_k squares with bounded stretch, since the stretches ρ_{k,j} have a sum comparable with 1. For B/m<c_6 one square has both properties, and there the structure for φ_0 (Theorem 1') contradicts the bound. F is fixed before φ, h, B, K, L.

## 7a. Attempts to refute

* K=1 (h conformal up to conjugation): then F/φ would be harmonic; no contradiction, the statements are empty there. F=cφ (every h is admissible): for fixed φ these F are nowhere dense in Sol, and they are far from the constructed ones, whose F/φ is close to the nonconstant u_δ.
* φ constant in a part of ½𝔻, or with a gradient that grows fast towards |z|=1/2 (Statement 2): caught by the choice of the points and by the levels m.
* Statement 4 with log(φ/φ_0) concentrated on a few rings or lacunary: by (12) not all rings of the block m can have more than (B/m)J_k bad squares, since otherwise the sum would exceed N_m B η_m^2/(C_8^2 m) ≥ 16B.
* Statement 5 one-sided and without quasiconformality is false: F=sinh(Nx), φ=cosh(Nx), h=(tanh(Nx)/N, y), U(w)=N Re w has |Dh| ≤ 1. The text claims only the two-sided bound; by R1 the qc hypothesis is what matters.
* Statement 6 with φ normalized so that φ=1 at the chosen points: impossible for all points at once, because q does not vanish identically in ½𝔻; the compactness argument covers all normalizations.

## 8. List of issues (no fatal one)

| No. | Place | Kind | Text of the fix |
|---|---|---|---|
| F1 | I.3, Proposition 1 | cosmetic | Add after Lemma 4: "We take η_3 ≤ 1/10; this is allowed, because K(η_3) decreases with η_3. Then 2/5 ≤ ∣r∣ ≤ 21/10 on D_0." |
| F2 | II.6, (9') | **to be fixed** | Add κ^2(1+log(1/s))^2 ∫(∣E∣)* in the braces of (9') and the estimate of Section 4 above. Without it case (b) of Theorem 2' is not proved as written |
| F3 | I.4, constants II | cosmetic | "p+17r_1 D in ½𝔻 for p in G" instead of 16r_1, because Z_j(x') is only o(1)-close to the closure of G |
| F4 | III.0 | cosmetic | "it is convex, so it has no isolated points" is false if P_1 has one element (first eigenvalue 0, φ = ground state). It is not used. Write "if it has more than one element" |
| F5 | sheet text (A8); Section 0 | **to be changed** | Use P_C={1/C ≤ φ ≤ C} instead of {φ>0, φ(0)=1}; see R2. For P_1 say that generic pairs admit no quasiconformal h at all |
| F6 | sheet text (A7), last sentence | to be changed | "all K-quasiconformal h *of 𝔻 onto 𝔻*, h(0)=0". For maps onto arbitrary plane domains one-sided bounds are empty (multiply h by a constant) |
| F7 | sheet text after (A8) | to be changed | "(A6) shows that a function C(∣∣q∣∣) as in the question ..." holds only if φ has to be a positive *solution* (restatement of the sheet); the source asks for a positive function. "It contains (A3)": in (A3) F solves the equation in ℝ². Add: "for constant q_0 the F of (A6) can be taken in ℝ², because the approximation in II.4 can be made by solutions in ℝ²" |
| F8 | after Theorem 5 | to be added | R1: already the dilatation K must tend to ∞ |
| F9 | after Theorem 2 | useful remark | The proof uses only ∣Dh∣ ≤ 1+κ and ∣D(h^{-1})∣ ≤ 1+κ a.e. in ½𝔻 and h(½𝔻) (Lemma 8 needs only the singular values), so h(½𝔻) need not be convex |
| F10 | credits | to be added | Astala-Iwaniec-Martin (2009), Theorem 16.2.1, for the factorization |

Not checked: Part VI (heuristic; no statement depends on it), Remarks (2) and (5) of IV.5 (expectations, marked as such). Books quoted for standard facts (Lehto-Virtanen; Becker; Kuratowski-Ulam) were not opened. FJM Theorem 3.1 was compared with the text of the article: quoted correctly, and the authors note the invariance under scaling.

## 9. Comparison with (A1), (A3); answer to the question of the sheet

* None of Statements 1-6 is contained in (A1)-(A3). (A1) needs both bounds; Statement 1 needs one, but h must be K-qc on 𝔻 and normalized, so Statement 1 does not formally contain (A1). For bi-Lipschitz h, Statement 3(b) follows from the local form of (A1) by the same category argument, and in Statement 4 (A1) can replace Theorem 1' (as the text says); the new part there is P3.
* Statement 2 with q_0=1, |φ-1| ≤ C_0|λ| and 1+M|λ| is (A3) up to the domain of F (F7). New: all positive φ, all q_0, the factor log(1/|λ|).
* **Answered now:** one-sided bounds for φ given before F: no (Statement 1), in particular for the φ of Lemma 3.3 of the source. One F against all φ, if smallness is measured by sup(1-|z|^2)^2|q|: no (Statement 4). This is a changed question, and the text says so.
* **Still open:** the restated question itself (small max|q|, arbitrary L, φ a positive solution chosen after F), its one-sided version (Q2-Lip), and the literal version with φ any positive function. Theorem 2 excludes only constants 1+o(1). The label "partial" of the sheet should stay.
* **Novelty and credit:** the claims are fair (Section 3). The structures (g,b) and the dual functions are credited to the second folder; the new ideas are the use of a single inequality on the boundary (P1), the robust dual estimate (P2) and the energy argument (P3).

Finished 29 December 2026, 19:22 PT.
