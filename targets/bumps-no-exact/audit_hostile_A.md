Curated by Paata Ivanisvili

# Hostile audit A: no bump is exact, and what bumps for singular measures must look like (N019)

**Target:** `targets/bumps-no-exact/constructor_A.md`, md5 a89bec3d3ec9a8067f39759af63f693c (checked at the start and at the end).
**Time:** Tuesday 29 December 2026, start 09:27 PT, end 10:06 PT.
**Read.** The target completely. The sheet N019. The paper `paper/bumps-for-measures/main.tex`: Sections 1–3, 5.1, 6, 8 and the statements and discussion of Section 7. `targets/bumps-for-measures/AUDIT.md` and `audit_hostile_A.md`. The notes on N019 in `catalog/recheck/sweep_2026_12_29_older/` (`report.md` 1.3, `notes_C.md`). `blind_statements_A.md` and `MAIN_READY.txt` of this folder; no other file `blind_*` was opened. Literature: see Section 5.
**Programs:** `code_audit_A/` (six programs with their outputs).
**Reading guide.** The statements (H1)–(H6) in Section 7 are the auditor's own. They are not needed for the verdicts. If one of them is used, it needs a second check.

---

## 1. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| Theorem 1, (i), (ii) and the consequences (one pair, families, 𝓑_𝒯) | **VALID** | every step re-derived (3.1–3.5); "family" means: all conditions of the family hold (F4) |
| Lemma 3 and (2) (Proposition 8.1 of the paper) | **VALID** | re-derived (3.6) |
| Theorem 2 | **VALID** | 3.7 |
| Theorem 3(a) | **VALID** | the proof gives more than the statement; for finite μ the statement as it stands is true for a trivial reason and also without a singular part (F3) |
| Theorem 3(b) | **VALID** | same remark (F3) |
| Theorem 3(c) | **VALID** | homogeneity is not used, only the invariance under translations and dilations and the monotonicity up to constants |
| Theorem 3(d) | **VALID** | |
| Remark on the hypothesis in (b) | **VALID WITH FIXES** | true for all Orlicz norms and for the bump of the sheet; for the latter the proof is missing (F6) |
| Proposition 4 | **VALID** | for densities it is already in Example 6.1 of the paper (F5) |
| "What is proved" (1)–(3) and "What this means for the question" | **VALID WITH FIXES** | one sentence is false (F1), one is false without a hypothesis (F2), one is misleading (F3), one is ambiguous (F4); F7, F8 |
| Literature | **VALID WITH FIXES** | F5 |

**Overall: VALID WITH FIXES.** I found no gap in any proof, and no proof has to be changed. All fixes concern the text around the theorems.

---

## 2. Required fixes

**F1 (false sentence; "What this means", third bullet).** The heading "No homogeneous bump" and the two sentences "The Orlicz bumps do not change under (μ,ν) → (tμ,ν/t), the conditions of the sheet do. By Theorem 3 this cannot be avoided either" are wrong. Counterexample, already in this project (sheet, "What is missing" (1); audit of 21 December, 3.1, 3.7 and F4(i)): let ψ₀ ≥ 1, Σ_k1/ψ₀(2^k) < ∞ and
β_Q(σ) = C_A⟨σ⟩_Q·min{ψ₀(ℓ(Q)), ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}}.
Then β_Q(tσ) = tβ_Q(σ), β_Q(σ) < ∞ for every measure, (β,β) is sufficient (the packing property for the first number is the sum over the scales), it contains the Orlicz bumps, and [tμ,ν/t]_{β,β} = [μ,ν]_{β,β}. What cannot be avoided is the loss of the invariance under *dilations*. Replace the bullet by:
"*No dilation-invariant bump.* The Orlicz bumps are homogeneous and invariant under translations and dilations. By Theorem 3(c) a sufficient bump that is dominated by the supremum norm on bounded densities, invariant under translations and dilations and monotone up to constants is infinite for point masses; if it is moreover homogeneous and local, it is infinite for the Cantor measure m (Theorem 3(d)). Homogeneity alone is no obstacle: ⟨σ⟩_Qmin{ψ₀(ℓ(Q)), ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}} is homogeneous, finite for all measures and sufficient, and it contains the Orlicz bumps, but it is not invariant under dilations."

**F2 (false without a hypothesis; "What is proved" (3) and third bullet).** "On *every* singular measure it exceeds the averages by an unbounded factor" needs Mμ ≢ ∞, as in Theorem 3. Without it the sentence is false: let σ₀ = Σ_{k∈ℤⁿ}|k|^{2n}δ_k. For every ν ≠ 0, ⟨σ₀⟩_Q⟨ν⟩_Q ≥ cRⁿ for Q = [−R,R)ⁿ and large R. So [σ₀,ν]_{β,γ} = ∞ for all bumps and all ν ≠ 0, and in any sufficient pair one may change β at the single measure σ₀ to β_Q(σ₀) = ⟨σ₀⟩_Q; the pair stays sufficient. Write "on every measure μ with μ_sing ≠ 0 whose maximal function is not identically infinite, for example on every finite one".

**F3 (misleading; title, "What is proved" (3), Theorem 3(a), (b)).** For finite μ the conclusions of (a) and (b) have nothing to do with the singular part.
- *For every finite measure μ ≠ 0, also for μ = 1_{[0,1)ⁿ}dx, (μ,dx/Mμ) ∉ 𝓑.* Proof: let m = μ(ℝⁿ), μ(B(0,ρ)) ≥ m/2, f = 1_{B(0,ρ)}. For |x| ≥ C(n)ρ the vector of the Riesz transforms of f dμ has length ≥ cm|x|^{−n}. By the weak type inequality Mμ ≤ C(n)mR^{−n} on at least half of {R < |x| < 2R}. So the integral of the square of this length against dx/Mμ over {R < |x| < 2R} is ≥ c(n)m for all R = 2^jC(n)ρ, and the sum over j diverges, while ‖f‖²_{L²(μ)} ≤ m. ∎ (The paper has the example 1_{[0,1)ⁿ}, (1+|x|)ⁿ after Proposition 7.2. Numerically: Section 6, item 6.)
- Hence (b) holds, with the proof of the target, for every finite μ ≠ 0. For an Orlicz norm and μ = 1_{[0,1)ⁿ}dx the quotient β_Q(μ)/⟨μ⟩_Q = |Q|/Φ^{−1}(|Q|) is unbounded for large Q.
- (b) says nothing about small cubes: let β_Q(σ) = ⟨σ⟩_Q for ℓ(Q) ≤ 1, β_Q(σ) = ∞ for ℓ(Q) > 1, γ_Q(u dx) = ‖u‖_{L^∞(Q)} for locally bounded u, and γ_Q(σ) = ∞ for all other σ. This pair satisfies the hypotheses of (b) (it is sufficient, because [μ,ν]_{β,γ} = ∞ if μ ≠ 0 ≠ ν), and β_Q(σ) is equal to the average for every measure and every cube with ℓ(Q) ≤ 1.

So (b) does not say "what every bump for singular measures must look like". The proof of (a) gives the statement that is meant; add it:
(a′) *Let μ be as in (a), B an open ball with μ_sing(B) > 0, v_B = 1_B/Mμ. Then v_B is bounded, ⟨μ⟩_Qsup_Qv_B ≤ 1 for all Q, and (μ,v_Bdx) ∉ 𝓑.* (The cubes Q(x,t_j) of the proof shrink to x ∈ B, so they lie in B for large j.)
(b′) *Let (β,γ) be as in (b), let μ and B be as in (a′), and suppose that sup{β_Q(μ): ℓ(Q) ≥ ε, Q∩B ≠ ∅, μ(Q) > 0} < ∞ for every ε > 0. Then sup{β_Q(μ)/inf_QMμ: ℓ(Q) < ε, Q∩B ≠ ∅, μ(Q) > 0} = ∞ for every ε > 0.* Proof: if the last supremum is B₀ < ∞ for some ε, then β_Q(μ)γ_Q(v_Bdx) ≤ B₀C_γ for the cubes with ℓ(Q) < ε that meet B, and for the other cubes it is at most C_γ/inf_BMμ times the first supremum. So (μ,v_Bdx) ∈ 𝓑 by sufficiency, against (a′). ∎ The additional hypothesis holds for ⟨μ⟩_Qψ(⟨μ⟩_Q) if tψ(t) is bounded on bounded sets (by (3) of the target), and by the example above it cannot be omitted.

**F4 (ambiguous; "What is proved" (1), first bullet).** "Family" must be explained: the pair satisfies *all* conditions of the family, as in the formal statement. The sheet itself uses conditions "for some ψ". For "some member of the family" the statement is false for a trivial reason: for (μ₀,ν₀) ∈ 𝓑 let β_Q(μ₀) = ⟨μ₀⟩_Q, γ_Q(ν₀) = ⟨ν₀⟩_Q and all other values ∞; each of these pairs is sufficient, and every element of 𝓑 satisfies one of these conditions. It is also false if in each cube only one of two product conditions has to hold, see (H4). Add: "A family means that all its conditions are required. Existential families are not excluded by Theorem 1; for functions of the averages see Proposition 4." Add also that constant factors do not matter: a functional with β_Q ≥ c⟨σ⟩_Q becomes a bump after division by c (Orlicz norms, Λ_Q ≥ 1/C_A).

**F5 (credits).**
1. *Pair for n = 1.* It is the pair (ω,σ̈) of Lacey–Sawyer–Uriarte-Tuero, arXiv:1001.4043, Sections 10.1, 10.2 (middle-third Cantor measure, atoms of mass (2/9)^k in the gaps at the points where Hω = (3/2)^k; A_2 with two Poisson tails; H unbounded), with base 4 instead of 3 and another choice of the points. It is also in M. Lacey, *The two weight inequality for the Hilbert transform: a primer*, arXiv:1304.5004, Theorem 9.1(1), Lemma 9.9. Say so; "of the same type" is too little.
2. *Theorem 2.* The statement for all pairs in 𝓑 and dyadic cubes, with the same proof, is in `targets/bumps-for-measures/AUDIT.md`, note of 22 December 2026 (one reader).
3. *Theorem 3(c), (d).* For bumps with the packing property these are Remark 6.4 of the paper (point masses) and 3.7 of the audit of 21 December (Cantor measure). New is that sufficiency together with the bound by the supremum norm replaces the packing property.
4. *Proposition 4.* For densities it is contained in Example 6.1 of the paper: the densities 2^j and 2^{−j} on 8^je₁+[0,1)ⁿ satisfy the Orlicz condition with Φ(t) = t², while the averages on these cubes are 2^j, 2^{−j}.
5. *Necessity of bumps.* Missing: L. Slavíková, *On the necessity of bump conditions for the two-weighted maximal inequality*, Proc. Amer. Math. Soc. 145 (2017), 109–118, arXiv:1509.08958. Theorem 1.2 there: a pair of weights for which the two-weight maximal inequality holds, but no Banach function space, even chosen after the pair, gives a bump condition of the known sufficient type. That bump conditions "are not necessary" is stated in D. Cruz-Uribe's lecture notes, arXiv:1412.4157, Section 6. So the sentence on the searches ("nothing found") has to be changed.
6. *Theorem 3(a), densities.* For p = 2 the direct reference is C. Pérez, *Weighted norm inequalities for singular integral operators*, J. London Math. Soc. 49 (1994), 296–308: ∫|Tf|^pw ≤ C∫|f|^pM^{[p]+1}w, and this is false for M^{[p]}; so for p = 2 it is false for M²w and for Mw.

**F6 (Remark on the hypothesis in (b)).** Supply the proof for the bump of the sheet: ⟨u⟩_Q ≤ (sup_Qu)^{1/2}⟨u^{1/2}⟩_Q ≤ C_A(sup_Qu)^{1/2}‖u^{1/2}‖_{A,Q} (paper, Lemma 5.1(a)), hence ⟨u⟩_QΛ_Q(u dx) ≤ ⟨u⟩_Q²/‖u^{1/2}‖²_{A,Q} ≤ C_A²sup_Qu.

**F7 ("What is proved" (3)).** The list of hypotheses is incomplete: the monotonicity up to constants is needed as well, and for the Cantor measure also locality. "Cantor measures" is one Cantor measure and the cubes Q ⊃ [−1,2)ⁿ; see (H6) for all cubes whose interior contains [0,1]ⁿ. "Infinite for point masses" means: for the cubes that contain the point in their interior.

**F8 (small).** (i) "And the Orlicz bumps for densities do not" (second bullet): densities have no singular part, so the comparison is empty; delete it. (ii) For n ≥ 2 and 𝒯 = {R_n} alone the statement on 𝓑_𝒯 is true but empty: if μ and ν are carried by the hyperplane x_n = 0, then the kernel vanishes between them, so there are pairs in 𝓑_𝒯 with sup_Q⟨μ⟩_Q⟨ν⟩_Q = ∞, and no pair of bumps is necessary for 𝓑_𝒯. It has content for n = 1, 𝒯 = {H}, and whenever 𝒯 contains all n Riesz transforms.

---

## 3. Line-by-line report

### 3.0 Setting
"T_μ bounded" is the definition of the source (Section 5.2 there: uniform boundedness of the smooth truncations). For infinite μ the integral T_{μ,δ}f need not converge for all f ∈ L²(μ); in Lemma 1 and Proposition 4 it converges absolutely for every f ∈ L², elsewhere only bounded f with compact support are used. The remark on common atoms is correct. If no cube has μ(Q)ν(Q) > 0, then μ = 0 or ν = 0, and the pair is in 𝓑.

### 3.1 Lemma 1 (a necessary bump is at most a Poisson average on porous measures)
- *(1).* |a−c_Q| ≤ √nℓ/2. If |y−c_Q| ≤ 2√nℓ, then |a−y| ≥ κℓ uses y ∈ F. Otherwise |y−c_Q| ≥ ℓ gives |y−c_Q|/2 ≥ (ℓ+|y−c_Q|)/4. Constant c = min{1/4, 1/(1+2√n)}. Correct.
- *Choice of Q_j.* β_{Q_j} > j³P_{Q_j} excludes P_{Q_j} = ∞, and σ(Q_j) > 0 gives P_{Q_j} > 0. So 0 < t_j < ∞. The cubes with P_Q(σ) = ∞ are trivial for the assertion.
- *Local finiteness.* If ℓ(Q_j) → ∞, then t_j may tend to ∞ (like ℓ(Q_j)^{2n} for finite σ), but κℓ(Q_j) ≤ |a_j−x₀| moves a_j to infinity. For |a_j| ≤ R the lengths are ≤ L, also when they tend to 0, and ℓ(Q_j)+|x−c_{Q_j}| ≤ |x|+R+(1+√n)L is correct. So t_j ≤ j^{−2}/e, e > 0 because σ ≠ 0. Repeated points a_j: the masses are added; the estimate is for the sum over j. Correct.
- *(σ,τ) ∈ 𝓑 for every operator.* Only |K| ≤ C_K|x−y|^{−n} and 0 ≤ χ ≤ 1 are used. The kernel is a Hilbert–Schmidt kernel from L²(σ) to L²(τ), with the square of the norm at most C_K²(cκ)^{−2n}Σj^{−2}, uniformly in δ. No cancellation, no smoothness, no constant that depends on j. a_j ∉ F, so there are no common atoms.
- *Contradiction.* β_{Q_j}(σ)γ_{Q_j}(τ) ≥ j³P_{Q_j}(σ)·t_j/|Q_j| = j. It uses only γ_Q ≥ ⟨·⟩_Q, and necessity for the single pair (σ,τ); no uniform constant in the definition of "necessary" is needed. For γ the same Hilbert–Schmidt norm is used in the other order. Correct.

### 3.2 Lemma 2
ℓ+|x−c| ≥ d on E: correct in both cases d = ℓ and d = dist(c,E). The first sum converges because s < 2n, the second because s > 0. The balls B(c,2^jd), j ≥ −1, have radius ≥ d/2 ≥ ½dist(c,E); so the growth of ν is used only where it is assumed. d^{−s} ≤ ℓ^{−2n}d^{2n−s} because d ≥ ℓ. The product is ℓⁿd^{s−2n}·ℓ^{−n}d^{2n−s} = 1. A cube with centre far from E that contains an atom of ν is covered by the second integral. Correct.

### 3.3 The pair for n ≥ 2
- *Growth.* 2^{−k} ≤ |x_n|+ρ ≤ dist(x,E)+ρ ≤ 3ρ, 2ρ2^k+1 ≤ 5ρ2^k, Σ_{2^{−k}≤3ρ}4^{−k} ≤ 12ρ². Correct, also for ρ > 1.
- *Porosity.* F is closed (the atoms accumulate only on E). Case h < −ℓ/4: a = (c_{Q′},h) belongs to the half-open cube. Case h ≥ −ℓ/4: h₀ ≤ 2^{−k} < 3h₀ allows two powers of 2; spacing ≥ ℓ/4, so at most 4 per coordinate; the distance from U′ to the complement of U is min(ℓ/4,ℓ/8). The volume argument gives κ(2) ≥ 0.06. Correct for all sizes of Q.
- *(i).* |z_I−y| ≥ 2^{−k} ≥ 2δ, so χ = 1. R_{μ°}1(z_I) ≥ c2^k, no cancellation. Σ_k2^{k(n−1)}2^{−k(n+1)}4^k = Σ_k1. Correct.

### 3.4 The pair for n = 1
- |J_I| = 2·4^{−k−1}, z_I^± ∈ J_I, dist(z_I,C) ≥ 4^{−k}/8. h′ ≤ −2^{−k}·16^k = −8^k on J_I, h(z_I^−)−h(z_I^+) ≥ 8^k4^{−k−1} = 2^k/4. Correct. H1 at z_I is not truncated for δ ≤ 4^{−k}/16. Σ_k2^k8^{−k}4^k/64 = Σ_k1/64. Correct.
- *Growth.* An open interval of length 2ρ < 2·4^{−k} meets at most one interval of C_k (distances ≥ 2·4^{−k}). μ°(B) ≤ 2^{−k} ≤ 2ρ^{1/2}. The intervals I ∈ C_k that occur lie in B(x,26ρ) and have measure 2^{−k}; so there are at most C2^kρ^{1/2}. Correct.
- *Porosity.* Q′ has length > 4·4^{−k}, so it contains at least three cells of side 4^{−k}. Two adjacent cells are not both in C_k: the arithmetic is correct; it also follows from the distance 2·4^{−k}. The closed gaps of the generations < k are unions of cells, so V lies in one closed gap, which contains one point z. |V| = 4^{−k} ≥ |Q′|/16 ≥ ℓ/32, |V|/8 ≥ ℓ/256. Points z outside V are at distance ≥ |V|/8, too. Correct.

### 3.5 Conclusion of Theorem 1
Lemma 1 is applied to σ = μ° (for β) and σ = ν° (for γ), with the closed set F that contains both supports; C₁, C₂ depend on (β,γ), not on Q. So [μ°,ν°]_{β,γ} ≤ C₁C₂sup_QP_QP_Q < ∞. A family that characterizes 𝓑 consists of necessary pairs; (ii) applies to each of them; the empty family is excluded by (i). 𝓑 ⊂ 𝓑_𝒯 gives the last assertion. Correct.
*Functions of the larger average.* For nondecreasing θ ≥ 1, abθ(max{a,b}) = max{aθ(a)·b, a·bθ(b)}, and tθ(t) ≥ t. So the condition is the conjunction of two product conditions and falls under Theorem 1. ab(1+|log a|+|log b|)^{1+ε} is comparable with such a maximum. For functions of the two averages that are not monotone see (H1)(iii).

### 3.6 Lemma 3 and (2)
|∫(T_SF)G| ≤ 2·9ⁿΣ∫_{E_Q}MF·MG; kernel bounds by summation over the side lengths ≥ |x−y|/(3√n), with at most C(n) cubes for each length; constants do not depend on S or on the lattice. T = Σ2^{−j}T_{S_j} has a nonnegative kernel; the kernel representation off the support follows by monotone convergence. f_j, g_j can be made bounded with compact support by monotone convergence, since S_j is finite. Fatou's lemma needs (μ×ν)({x = y}) = 0, that is, no common atoms. Correct. (2): the square of a sum of nonnegative terms is at least the sum of the squares; ⟨μ⟩_Q²ν(Q) = ⟨μ⟩_Q⟨ν⟩_Qμ(Q). Correct.

### 3.7 Theorem 2
- *Symmetry.* T* is a Calderón–Zygmund operator with kernel K(y,x) (conjugate); its representation off the support follows from Fubini. Correct.
- *One lattice, Borel sets.* The set where the upper limit is positive is the union over the lattices i and over η = 1/m of ∩_ε∪{P ∈ 𝓛_i: ℓ(P) < ε, ⟨μ⟩_P⟨ν⟩_P ≥ η}, a Borel set. If it has positive μ_sing-measure, one member of the union, cut with a bounded set and a null set that carries μ_sing, has μ(Y) > 0, |Y| = 0. Correct.
- *⟨μ⟩_P → ∞.* The maximal cubes P ⊂ U, ℓ(P) ≤ 1, ⟨μ⟩_P ≤ m exist, are disjoint and cover Y_m, so μ(Y_m) ≤ m|U|. Correct.
- *Construction.* Every x ∈ Y∩Q lies in arbitrarily small P ∈ 𝒫 and ⟨μ⟩_P → ∞ along all P ∋ x; so S(Q) covers Y∩Q. Σ_{S(Q)}|P| ≤ |Q|/2. Each cube of S_j, j > k, lies in one cube of S_{k+1}; a cube of S_j, j ≤ k, is not strictly contained in a cube of S_k. So finite subfamilies of ∪S_k are sparse in the sense of Lemma 3. The K generations give Kημ(Y∩R)/2 ≤ N²μ(R) < ∞. Correct.

### 3.8 Theorem 3(a)
- (3), v locally bounded (Q_r ⊃ B(0,r) with μ(Q_r) > 0), v > 0 a.e., Borel measurability with rational cubes: correct, also for infinite μ with Mμ(x₀) < ∞.
- h_x(t) → ∞ for μ_sing-almost every x: the argument for Y_m uses only that the set is a null set. P ⊂ x+[−t/2,t/2]ⁿ ⊂ Q(x,2t). Correct.
- *Choice of t_j.* m_j < ∞ by (3), m_j → ∞, t_j → 0; for t ≥ t_j ≥ 2^{−j}, h_x(t) ≤ m_j ≤ 2h_x(t_j). This is (4). Correct.
- *(5).* p ≥ t: P ⊂ x+[−3p/2,3p/2]ⁿ ⊂ Q(x,4p), 4p ≥ t_j. p < t: P ⊂ Q(x,4t). The weak type constant is multiplied by μ(Q(x,4t)) ≤ 2·4ⁿtⁿ⟨μ⟩_Q. Correct. So ⟨μ⟩_Q⟨v dx⟩_Q ≥ 1/(2Λ(n)) for cubes that shrink to x, and Theorem 2 applies. Correct.

### 3.9 Theorem 3(b) and the remark
sup_Q1/Mμ = 1/inf_QMμ, 0 < inf_QMμ < ∞, ∫_Qv > 0. The hypothesis is used for u = v, which is locally bounded and Borel. Correct. *Hypothesis:* for a Young function Φ (also with values ∞) and Φ(t₀) ≤ 1, ‖u‖_{Φ,Q} ≤ sup_Qu/t₀. True for all Orlicz norms and for the bump of the sheet (F6); also for the entropy bumps ⟨u⟩_Qρ_Qε(ρ_Q) if ε grows at most like a power, because ρ_Q ≤ C(1+log(sup_Qu/⟨u⟩_Q)).

### 3.10 Theorem 3(c), (d)
- *(c).* P = z+[0,p)ⁿ ∋ 0 gives P ⊂ (−p,p)ⁿ ⊂ λQ. Linear interpolation of the corners gives an increasing chain of cubes; ⌈log₂(1/ϑ)⌉ steps. β_P(δ₀) ≤ C₀^i(ϑℓ(Q))ⁿβ_Q(δ₀)⟨δ₀⟩_P. Correct. Homogeneity is not used. For Orlicz norms the three properties hold (C₀ = 2ⁿ). For boundary points a ∈ Q nothing is claimed, and nothing can be: β_Q(δ_a) = |Q|^{−1} if a is the lower corner of Q and = ∞ for all other a ∈ Q is compatible with all hypotheses (put β_Q(tδ_a) = tβ_Q(δ_a), β_Q(u dx) = γ_Q(u dx) = ‖u‖_{L^∞(Q)} for locally bounded u, and all other values ∞).
- *(d).* 2^{jn}m^{4^j,0} restricted to [0,4^{j−1}]ⁿ is 2^{(j−1)n}m^{4^{j−1},0}; m_∞(G) = 2^{−kn} also for k < 0. |i_q−i′_q| ≥ 3 for different indices, so 3G contains no other mass. β_{3G}(m_∞) = 2^{−kn}λ^{−n}B = 2^{kn}B. Q ⊂ 3G because ℓ(Q) ≤ 4^{−k}. ℓ(3G) < 12ℓ(Q). Mm_∞(−1,…,−1) ≤ 4ⁿ. (b) applies to the infinite measure m_∞, which is singular. Correct.

### 3.11 Proposition 4
Diagonal: Σ_i2^{−i}4^i|K_δ(y_i,x_i)f(x_i)|² ≤ 4ⁿC_K²‖f‖². Off the diagonal |y_i−x_j| ≥ 8^{max(i,j)}/2 also for j = 1, 2 and Σ_{i≠j}2^{j−i}8^{−2n max(i,j)} < ∞. The cube Q_j contains x_j and y_j only. θ(2^j) ≤ B for all j gives θ ≤ B and a divergent integral. Correct. *More is true:* the same pair violates all sufficient conditions of the sheet and of the paper for all admissible ψ, A, θ and ε ≥ 0 at once, because ψ(2^j) → ∞ and ψ(2^{−j}) → ∞.

---

## 4. Attempts to refute

1. *A necessary bump that is infinite on (μ°,ν°).* The strongest candidate is the Poisson average itself: the pair (P,P) is necessary for 𝓑 in every dimension, (H2). It is finite on the pair by Lemma 2; numerically the supremum is 15.5 (n = 1) and about π/2 (n = 2), attained in the limit of small cubes around an atom. By Lemma 1 no necessary bump is larger than C·P on the pair. So sup_QP_QP_Q < ∞ is exactly what (ii) needs.
2. *Exact conditions of a more general form.* Suprema of products and monotone functions of two bumps are never exact, (H1). A minimum of two products in each cube can be exact, (H4). A supremum of finite *sums* of products is exact in a natural way: by Corollary 8.2 of the paper, (μ,ν) ∈ 𝓑 if and only if μ(R)^{−1}Σ_{Q,Q′∈S; Q,Q′⊂R}⟨μ⟩_Q⟨μ⟩_{Q′}ν(Q∩Q′) and the dual sums are bounded for all sparse S and R ∈ S. So Theorem 1 says that single products are not enough; it is optimal in this sense, and the text should not claim more.
3. *A sufficient homogeneous bump that is finite on point masses.* It exists (F1). It is not dilation invariant, so it does not contradict Theorem 3(c), but it contradicts the text.
4. *A pair in 𝓑 with A_2 products bounded below at singular points.* The natural candidate is the Cantor measure with the atoms at the zeros of Hμ° in the gaps. There H is bounded (for base 3 this is Theorem 10.1 of arXiv:1001.4043; numerically for base 4 the norm is 3.21, without growth), the products over the construction intervals are 4/3, but the square of the norm of the sparse form over the construction intervals of the generations 0,…,K grows linearly (between 2.9(K+1) and 3.3(K+1) for K = 5,…,8). So one positive operator is unbounded, as Theorem 2 says; "all T_μ" cannot be replaced by "H".
5. *Theorem 3(b).* Measures with Mμ ≡ ∞ give counterexamples to the summary (F2), not to the theorem. The pair in F3 shows that (b) can hold because of large cubes only.
6. *Boundary cases:* cubes with P_Q = ∞, repeated a_j, ℓ(Q_j) → 0 or ∞, cubes that touch E or C only at their boundary, n = 1 and n ≥ 2, infinite μ with Mμ ≢ ∞: no problem found.

---

## 5. Literature (29 December 2026)

Opened: the source arXiv:1202.2406v3 (Section 5.2); arXiv:1001.4043 (Sections 1, 10.1–10.3); arXiv:1304.5004 (Section 9); N. Nikolski, S. Treil, J. Anal. Math. 87 (2002), 415–431 (Section 2: Theorem 2.1 is Nazarov's theorem that the condition with two Poisson tails is not sufficient); arXiv:1509.08958 (Section 1); arXiv:1908.02867 (Section 1); arXiv:1408.0385 (Section 1); arXiv:1412.4157 (Section 6); arXiv:1109.2027, 1008.3943 (introductions); arXiv:2612.32079 (introduction); abstract of Pérez 1994.
- The references of the target for "two Poisson tails are necessary and not sufficient" are correct. In arXiv:1001.4043 the singular pair is stated explicitly.
- Treil and Volberg (arXiv:1408.0385, Section 1) call a sufficient condition that is also necessary "extremely interesting" and "a very hard problem". Theorem 1 says that it cannot be a one-cube product condition for measures; for weights see (H3).
- Lacey (arXiv:1304.5004, 9.4.1) uses w = δ₀, dσ = x1_{[0,∞)}dx, f = x^{−1}1_{[1,L]}: Theorem 3(a) for a point mass, and the divergence at infinity of F3.
- Kakaroumpas (arXiv:1908.02867) and Rahm (arXiv:2101.02123, Section 2) give weights for which bounds hold for some sparse objects and all Orlicz bumps fail. No paper found states an analogue of Theorem 1 for arbitrary functionals, of Theorem 2, or of Theorem 3(a) for singular μ. Searches: "bump condition" with "necessary and sufficient", "not necessary", "characterize"; "Poisson A_2 not sufficient"; "Muckenhoupt–Wheeden" with "singular measures" (arXiv: 0 results); "bump" with "general measures" (0 results). A few minutes of search; not exhaustive.

---

## 6. Numerical checks (evidence only)

`pair_n1.py`, `pair_n2_n3.py`, `thm2_thm3_prop4.py`, `extra_checks.py`, `weights_n2.py`, `weights_n2_saturation.py`, outputs in `*_output.txt`; one process each, a few minutes in total.

1. *n = 1.* min|h(z_I)|/2^k ≥ 1.33 (proof: 1/8). ‖H_{μ°}1‖²_{L²(ν°)} grows by 2.796 per generation (11 generations); norm² of H with the atoms of the generations 0,…,K: 23.0, 28.5, 33.4, …, 57.7 for K = 1,…,9, increments ≥ 3.5. sup_QP_QP_Q: 15.51 over lengths 4^6 to 4^{−8}; the values around atoms do not depend on the generation (15.5053 for k = 4 and 6). sup ν°(B)/ρ^{3/2} = 106 for ρ ≥ ½dist(x,C); without this restriction it is unbounded, so the restriction in Lemma 2 matters. Porosity ≥ 0.125 (proof: 1/256). Constant in Lemma 1 (∫|a−y|^{−2}dσ·|Q|/P_Q(σ)): 24.6 for μ°, 73.9 for ν°.
2. *n = 2.* ‖R1‖² grows by 4 per generation, norm² of R by about 4; sup_QP_QP_Q → π/2; porosity ≥ 0.29.
3. *n = 3.* Contributions 1.98, 4.30, 6.49, 7.99, 8.87, 9.35 (limit π²); P_QP_Q ≤ 0.65 on the range tested; porosity ≥ 0.34.
4. *Theorem 2.* Atoms at the zeros of Hμ°: see Section 4, item 4.
5. *Theorem 3(a), Cantor measure.* ⟨μ⟩_Q⟨1/Mμ⟩_Q lies between 0.27 and 0.36 for Q centred at points of C, sides 1 to 4^{−5}; norm² of H from L²(μ) to L²(dx/Mμ) on the gaps of the first K generations: 12.4, 16.0, 18.5, 20.2, 22.2, 24.6 for K = 1,…,6.
6. *F3.* ∫_{R<|x|<2R}|H1|²dx/Mμ tends to 2 log 2 for the Cantor measure and for dx on [0,1].
7. *Proposition 4.* The norm of |x−y|^{−1} is 2.0196 for 5, 10 and 20 pairs of atoms; for random averages with a_jb_j ≤ 1 it is ≤ 2.
8. *Theorem 3(d).* 3000 random cubes, exact arithmetic, n = 1, 2: no violation of Q ⊂ 3G or of m_∞(3G) = 2^{−kn}.
9. *(H2):* P_QP_Q ≤ 3.7·norm² of the chain form for 4000 random atomic pairs. *(H3), n = 1, K = 2,…,7:* ‖Hu_K‖²_{L²(v_K)} grows by 2.84 per generation; sup P_QP_Q = 7.5, 8.0, 9.5, 10.3, 10.8, 11.0; the test constants stay below 51 and 41. *(H3), n = 2, K = 2,…,7:* ‖Ru_K‖²_{L²(v_K)} = 1.87, 4.05, 6.92, 10.25, 13.87, 17.66; the largest P_QP_Q around the centres of the discs is 0.29, 0.37, 0.50, 0.54, 0.55 for K = 4, 6, 8, 10, 12.

---

## 7. Additions of the auditor (not needed for the verdicts; each needs a second check)

**(H1) Theorem 1 for suprema and for monotone functions of two bumps.** *Let (β^α,γ^α), α ∈ 𝒜, be pairs of bumps and Φ_α: (0,∞]² → [0,∞] nondecreasing in each variable with Φ_α(a,b) ≥ ab.* (i) *If sup_αsup_QΦ_α(β^α_Q(μ),γ^α_Q(ν)) < ∞ for all (μ,ν) ∈ 𝓑, then it is finite for (μ°,ν°).* (ii) *So no condition of this form, uniform in α, characterizes 𝓑.* (iii) *Let F: (0,∞)² → [0,∞] be any function. If sup_QF(⟨μ⟩_Q,⟨ν⟩_Q) < ∞ for all (μ,ν) ∈ 𝓑, then F is bounded on {ab ≤ C} for every C, so the condition follows from A_2 and is not sufficient.*
*Proof.* Step 1. There is C₁ with β^α_Q(μ°) ≤ C₁P_Q(μ°) for all α and Q: otherwise choose α_j, Q_j with β^{α_j}_{Q_j}(μ°) > j³P_{Q_j}(μ°); with τ as in Lemma 1 the supremum for (μ°,τ) ∈ 𝓑 is ≥ j for every j. The same for γ^α and ν°. So β^α_Q(μ°)γ^α_Q(ν°) ≤ C₃. Step 2. sup_αsup{Φ_α(a,b): ab ≤ C₃} < ∞. Otherwise choose α_j, a_j, b_j with a_jb_j ≤ C₃ and Φ_{α_j}(a_j,b_j) ≥ j, and as in Proposition 4 put μ = Σa_jδ_{x_j}, ν = Σb_jδ_{x_j+e/2}, x_j = R_je, where the integers R_j grow so fast that Σ_{i≠j}b_ia_j|x_i+e/2−x_j|^{−2n} < ∞. The diagonal part has norm ≤ 2ⁿC_KC₃^{1/2}, so (μ,ν) ∈ 𝓑; but on the cube x_j+[−¼,¾)ⁿ the averages are a_j, b_j, and by monotonicity the supremum is ≥ j. Steps 1 and 2 give (i); (ii) follows from Theorem 1(i). For (iii) Step 2 is enough; no monotonicity is needed, because the averages are equal to a_j, b_j. ∎

**(H2) The Poisson pair is necessary.** *Let (μ,ν) ∈ 𝓑 and let N be as in Lemma 3. Then P_Q(μ)P_Q(ν) ≤ C(n)N² for all Q.* Since P_Q(σ) ≥ c(n)⟨σ⟩_Q, a multiple of P is a bump; by Lemma 1 it is, up to constants, the largest necessary bump on porous measures.
*Proof.* Let c = c_Q, ℓ = ℓ(Q), w(y) = (ℓ+|y−c|)^{−n}. For j ≥ 0 let R_j ⊃ 2^jQ be a cube of one of the 2ⁿ lattices with ℓ(R_j) < 6·2^jℓ. The R_j that lie in one lattice, with j in one class modulo 3, form a chain with |R_{j+3}| ≥ 2ⁿ|R_j|; its finite parts are sparse. So Σ_j|R_j|^{−1}∫_{R_j}f dμ∫_{R_j}g dν ≤ 3·2ⁿN‖f‖‖g‖. The left side is ≥ c(n)∬(ℓ+|x−c|+|y−c|)^{−n}f(y)g(x)dμ(y)dν(x), and (ℓ+|x−c|)(ℓ+|y−c|) ≥ ℓ(ℓ+|x−c|+|y−c|). For f = g = w1_{B(0,r)} this gives c(n)ℓⁿ‖f‖²‖g‖² ≤ 3·2ⁿN‖f‖‖g‖. Divide, square, let r → ∞. ∎

**(H3) Theorem 1 holds for weights.** *For every n ≥ 1 there are locally bounded functions u, v ≥ 0 on ℝⁿ such that the Riesz transform R of Theorem 1(i) is not bounded from L²(u dx) to L²(v dx), but [u dx,v dx]_{β,γ} < ∞ for every pair of bumps (defined for weights) that is necessary for weights, that is, for which (u₁dx,v₁dx) ∈ 𝓑 implies [u₁dx,v₁dx]_{β,γ} < ∞. So no family of one-cube bump conditions characterizes the pairs of weights for which all T_μ are bounded.* This is what the target lists under "Not claimed". A pair of bumps that is necessary for 𝓑 is necessary for weights, so (H3) contains the negative assertions of Theorem 1.
*Proof.* Let b = 4, s = ½ for n = 1 and b = 2, s = n−1 for n ≥ 2. Constants depend only on n.
*Blocks.* n = 1: E_K = C_K, u_K = 2^K1_{C_K}, v_K = Σ_{k<K}Σ_{I∈C_k}8^{−k}|B_I|^{−1}1_{B_I}. n ≥ 2: E_K = [0,1]^{n−1}×[−2^{−K},0], u_K = 2^K1_{E_K}, v_K = Σ_{1≤k≤K}Σ_{I∈𝒟_k}2^{−k(n+1)}|B_I|^{−1}1_{B_I}. Here B_I is the ball with centre z_I and radius ε₀b^{−k}; for n = 1 the point z_I ∈ {z_I^±} is chosen such that |h_K(z_I)| ≥ 2^k/8 with h_K(z) = ∫u_K(t)dt/(z−t). If ε₀ = ε₀(n) is small, the proofs of the target give, uniformly in K: u_K(B(x,ρ)) ≤ Cρ^s for all x, ρ; v_K(B(x,ρ)) ≤ Cρ^{2n−s} for ρ ≥ ½dist(x,E_K); hence P_Q(u_K)P_Q(v_K) ≤ C by Lemma 2; |Ru_K| ≥ c2^k on B_I (for n = 1 because |h_K′| ≤ C8^k there); so ∫|Ru_K|²v_Kdx ≥ cK, while ∫u_K = 1.
*Test measures.* Claim: for σ = u_Kdx, v_Kdx and every Q with σ(Q) > 0 there is S ⊂ Q, |S| > 0, such that τ_Q = |S|^{−1}1_Sdx satisfies ‖T_{σ,δ}f‖²_{L²(τ_Q)} ≤ AC_T²P_Q(σ)|Q|^{−1}‖f‖²_{L²(σ)} for all T and δ, A = A(n). It holds in two cases. *Hole:* some a ∈ Q has dist(a,supp σ) ≥ κℓ(Q). Take S = Q∩B(a,κℓ(Q)/2), (1) and the Cauchy–Schwarz inequality. *Flat:* ‖σ‖_{L^∞(3Q)} ≤ A₁P_Q(σ). Take S = Q. For f supported in 3Q use the uniform bound of the truncated operators in L²(dx) (paper, Lemma 3.1): |Q|^{−1}∫|T_δ(σf)|²dx ≤ CC_T²|Q|^{−1}‖σ‖_{L^∞(3Q)}∫f²dσ. For f supported outside of 3Q use |x−y| ≥ c(ℓ(Q)+|y−c_Q|), x ∈ Q.
u_K is flat on Q if ℓ(Q) ≤ C₂b^{−K}, and Q has a hole otherwise (for n = 1 by the porosity proof of the target, where now k ≤ K). For v_K: all other balls have distance ≥ b^{−k}/16 from B_I, I of generation k. If Q meets B_I and ℓ(Q) ≤ c₂b^{−k}, with c₂ independent of ε₀, then 3Q meets no other ball and v_K is flat on Q (A₁ depends on ε₀). If this does not happen for any I, then b^{−k} ≤ C₃ℓ(Q) for all balls at distance ≤ ℓ(Q) from Q, with C₃ independent of ε₀: Q meets a ball B_{I′}, and a larger b^{−k} would contradict the distance of B_I and B_{I′}. The porosity of the target gives a ∈ Q at distance ≥ κℓ(Q) from all centres; if ε₀C₃ ≤ κ/2, the distance to the balls is ≥ κℓ(Q)/2.
*Lemma 1 for weights.* If σ has such test measures, with ℓ(Q) ≤ C in the flat case, and (β,γ) is necessary for weights, then β_Q(σ), γ_Q(σ) ≤ C₁P_Q(σ). The proof is that of Lemma 1 with τ = Σt_jτ_{Q_j}: τ has a locally integrable density, because ℓ(Q_j) is bounded if S_j meets B(0,R) (in the case of a hole κℓ(Q_j) ≤ R+κℓ(Q_j)/2+|x₀|), and ‖T_{σ,δ}f‖²_{L²(τ)} ≤ AC_T²Σj^{−2}‖f‖². For γ pass to the adjoint operators.
*Gluing.* u = Σ_{K≥1}u_K(·−(16n)^Ke₁), v = Σ_{K≥1}v_K(·−(16n)^Ke₁). For the block nearest to c_Q use P_QP_Q ≤ C and P_Q ≤ Cℓ^{−n}, ℓ = ℓ(Q); the other blocks add at most Cℓⁿ(1+log(2+ℓ))(1+ℓ)^{−2n} to each factor. So sup_QP_Q(u)P_Q(v) < ∞. Test measures exist: if ℓ ≤ 100 and Q meets a block, all other blocks have distance > 100 from Q in the maximum norm, and the claim for this block applies; for ℓ > 100 every Q has a hole of size cℓ (n ≥ 2: a point with |a_n| ≥ ℓ/4; n = 1: the lower end of Q if it is < −ℓ/4, and otherwise the upper half of Q comes near to at most one block). Hence [u dx,v dx]_{β,γ} ≤ C₁C₂sup_QP_Q(u)P_Q(v) < ∞. With f = the indicator function of the K-th block of u, ‖R_{u,δ}f‖²_{L²(v)} ≥ cK‖f‖²_{L²(u)} for small δ. ∎

**(H4) One of two product conditions in each cube can be exact.** *There are bumps β¹, β², γ¹, γ² such that (μ,ν) ∈ 𝓑 if and only if sup_Qmin{β¹_Q(μ)γ¹_Q(ν), β²_Q(μ)γ²_Q(ν)} < ∞ (pairs without common atoms).* So Theorem 1 becomes false if the conditions may be alternatives, even two in each cube. The example is a coding trick and useless as a condition; it shows the logical limit of Theorem 1.
*Proof.* The set 𝓝 of the pairs that are not in 𝓑 has at most the cardinality of the continuum, and for each of them there are continuum many cubes with μ(Q)ν(Q) > 0. By transfinite recursion one chooses different cubes Q(μ,ν) of this kind for different pairs in 𝓝. All bumps are equal to the averages, except γ¹_Q(ν₀) = β²_Q(μ₀) = ∞ if Q = Q(μ₀,ν₀). Both products are infinite only if Q = Q(μ₀,ν₀) and (μ,ν) = (μ₀,ν₀) ∈ 𝓝; in all other cases the minimum is ⟨μ⟩_Q⟨ν⟩_Q, which is bounded for pairs in 𝓑. ∎

**(H5) Local versions (a′), (b′) of Theorem 3(a), (b):** see F3, with proofs.

**(H6) Theorem 3(d) for all cubes whose interior contains [0,1]ⁿ.** Replace [−1,2)ⁿ by [−ϑ,1+ϑ)ⁿ, 0 < ϑ ≤ 1, and choose k by ϑ4^{−k−1} < ℓ(Q) ≤ ϑ4^{−k}. If Q meets G = 4^{−k}(i+[0,1]ⁿ), then Q ⊂ G_ϑ = 4^{−k}(i+[−ϑ,1+ϑ)ⁿ), and G_ϑ contains no other mass. The number of steps in the monotonicity is bounded by C(ϑ). The rest of the proof does not change. So (d) gets the same form as (c).

---

## 8. What the result settles

The precise item on the sheet, "What is missing" (2) (is there a bump β, computed from one measure on one cube, for which sup_Qβ_Q(μ)β_Q(ν) < ∞ is sufficient and necessary?), has the answer **no**, by Theorem 1. The other sentence there (is there a natural one-cube condition that is weaker than the known ones?) stays open; Theorems 2 and 3 restrict it. The question of the source is open-ended and is not settled by this. Do not write that "bumps for singular measures cannot be homogeneous" (F1).

Most delicate step: Lemma 1. It holds because the tests of all bad cubes are put into one measure τ = Σt_jδ_{a_j}, with t_j = |Q_j|/(j²P_{Q_j}(σ)): the Hilbert–Schmidt norm sees Σj^{−2}, for every kernel of size |x−y|^{−n}, while the bump sees j³·j^{−2} = j; and porosity keeps τ locally finite.

Finished: Tuesday 29 December 2026, 10:06 PT.
