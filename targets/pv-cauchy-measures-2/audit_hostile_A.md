Curated by Paata Ivanisvili

# Hostile audit A: `targets/pv-cauchy-measures-2/constructor_A.md` (N054, second target)

VERSION: FINAL, 05:35 PT, 22 December 2026 (work from 05:00 PT, first version 05:28 PT). Audited: `constructor_A.md` md5 d82e5553463f90e923d39fe1827f0c04; `blind_statements_A.md` md5 d5eeecfa65686b321bf21e904fd8be98. The hints file and the blind reconstruction were not opened. [P] = `paper/cauchy-pv-zero-density` (final). Scripts and outputs: `code_audit_A/`.

---

# 0. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 3.1, 4.1, 5.1, 5.2, 6.1 | **VALID** |
| Theorem 1: at \|ν\|-almost every tame point (in particular where C_*ν < ∞) ν has an atom or finite upper linear density | **VALID** |
| Proposition 7.1, Theorem 2: structure of \|ν\| on the set of tame points | **VALID** |
| Theorem 3: every complex solution is a sum of atoms and of g H¹ on countably many rectifiable curves | **VALID** |
| Theorem 4: criterion with approximate limits of (Cν)² | **VALID**, both directions; an elementary consequence of Theorem 3 and of the jump formula |
| Theorem 5 (i), (ii), (iii): the explicit solutions; a Borel set carries a non-zero solution without atoms iff it is not purely unrectifiable | **VALID** |
| Corollary 6: the positive solution on a compact E ⊂ ℝ of positive length without interior is not critical for any compact polar set | **VALID** |
| Remarks 9.5 (a), (b) | **VALID** |
| Novelty | new as far as I can tell, after two missing credits are added (F1, F2) |

I found no error in a proof. The required fixes concern credit, wording and citations only. **The status of N054 stays "partial"** (Section 7).

# 1. Fixes

**Required (credit, wording, citations).**
- **F1. Complex measures on a line.** For complex measures on ℝ Theorem 1 is known: P. W. Jones and A. G. Poltoratski, Ann. Acad. Sci. Fenn. Math. 29 (2004), 99–120, Theorem 1.1, is stated for complex μ on ℝ: if Qμ = o(Pμ) at μ_s-almost every point of a Borel set Σ, then μ_s|_Σ is discrete. (Where C_*μ(x) < ∞, Qμ(x+iy) is bounded, as an average of truncations, and |Pμ(x+iy)| → ∞ for μ_s-almost every x.) The text names only Tolsa's theorem for positive measures.
- **F2. Complex measures of finite upper density.** The rectifiable part of Theorem 2 (Proposition 7.1) is known in substance: F. Nazarov, S. Treil, A. Volberg, *The Tb-theorem on non-homogeneous spaces that proves a conjecture of Vitushkin*, arXiv:1401.2479 (a preprint of 2000), Theorems 2 and 3 (after localization at a Lebesgue point of dν/d|ν|), bounds the Cauchy operator on L² of a set of positive |ν|-measure if C_*ν < ∞ and the upper density is finite |ν|-almost everywhere; with the formula of Melnikov and Verdera and Léger's theorem one gets rectifiability. So the new part of Theorem 2 is the set of infinite density.
- **F3. Tolsa's theorem.** The version with C_εμ = o(density) is Theorem 1.3 of [T], not a part of Theorem 1.1. And [T, Theorem 1.1] says more than Theorem 2 for the last part: μ₀ is a countable sum of measures of finite curvature. Either say this, or add S1 below.
- **F4. Atoms do not "split off" as solutions** (Section 10: "Atoms can be allowed: they split off"). The structure theorem separates them, but the two parts need not be solutions. Example: Cν(z) = (z²−e)/(z√((z²−a²)(z²−b²))), 0 < e < a² < b²: a positive solution with an atom at 0 and a density on [−b,−a]∪[a,b]; the density alone is not a solution. The criterion (Theorem 4) is for measures without atoms; see S2.
- **F5. Numbers.** In the final version of [P] the theorem on points of zero density is Theorem 1 (not 1.1), and the blow-up lemma is Lemma 8.1 (not 7.1).

**Optional.**
- **O1.** In Lemma 3.1(ii) one has S ≥ 0 for all δ ≤ 1/100, so the error term can be deleted everywhere (proof in Section 2).
- **O2.** Theorem 5(i) holds for every Borel set E ⊂ ℝ with 0 < |E| < ∞, bounded or not (S3).

# 2. The proof of Theorem 1, line by line

**Section 3.** (3.1)–(3.4) recomputed. In (3.3), (3.4) the local Lipschitz constant is 0 where |x″−y| < Φ(x″,y) and at most C|x″−y|^{−2} elsewhere; since there |x″−y| ≥ 0.99max(Φ(x″),Φ(y)), (3.4) follows. Lemma 3.1: Melnikov's identity Σ = c²/2 for the three vertices is right; (3.5) needs cosX < 0 and a ≥ b ≥ c.
*O1.* Let a ≥ b ≥ c, cosX < 0. If χ_c = 0, then S = χ_aχ_b cosZ/(ab) ≥ 0. If χ_a = 1, (3.5) gives S ≥ 0. Let χ_c > 0 and χ_a < 1, and φ = Φ(y,z). Then a < 2φ, the values of Φ at the three points lie in [0.98φ,1.02φ], and c ≥ 0.97φ. From a² ≥ b²+c² we get a−b ≥ c²/(2a) ≥ 0.23φ ≥ 0.11a. Hence b/Φ(x,z) ≤ 0.89a/(0.98φ) < a/φ and c/Φ(x,y) ≤ b/Φ(x,y) < a/φ, so χ_b, χ_c ≤ χ_a and S ≥ 0 by (3.5). ∎

**Section 4 (the L² bound).** This is the heart of the matter; no error.
- (4.1): both cases recomputed. (4.2): Σ_j4^{1−j}2^jA₁ = 8A₁; the centred maximal function is bounded on L²(μ₀) by Besicovitch. (4.3): both directions; the kernel difference is ≤ C(P(x,y)+P(y,x)) on the support of π×π.
- *The T1 theorem.* Read in the original: Acta Math. 190 (2003), Theorem 0.1 (antisymmetric kernels; the norm depends only on the dimensions, the exponent, the Calderón–Zygmund constants and the BMO norm of T1), Theorem 0.3 with Section 0.3.3 (a priori bounded operators), Section 1.1 (BMO^p_λ, "any λ > 1 would work", balls may replace cubes), growth μ(B(x,r)) ≤ r^d. The special case stated in the text is right. The same result: X. Tolsa, Adv. Math. 164 (2001), Theorem 1.3 and Lemma 7.1, for bounded kernels.
  Scaling: with σ = μ̃/(CA₁) the BMO norm of T_σ1 is at most B₁/(CA₁), so Ñ ≤ C(δ)(A₁+B₁).
- (4.4), Case 2: nearest point y_z at distance ≤ r/δ (from Φ ≥ δdist(·,F)); y ∈ B(z,3r) ⊂ B(y_z,4r/δ); for y in this disc Φ(y) ≤ 6r, so its smeared mass lies in B(z,6r/δ). Hypothesis (c) is used only for the disc B(y_z,4r/δ), centred in F. The loss |1−f̃|² ≤ 2|1−f̃| is right.
- D₁, D₂: recomputed; for |y−z| > 3r one has Φ(y) ≤ 0.4|y−z|.
- *Absorption.* Ñ ≤ C(δ)(A₁+M₀+ε₁^{1/4}Ñ), Ñ < ∞ because k is bounded. ε₁ depends on δ only: this is needed in 6.5, where A₁ and M₀ are of size A/δ, and it is true, because λ = 6/δ and the Calderón–Zygmund constants of k are absolute. inf Φ enters nowhere.

**Lemma 5.1.** Moment method: expansions, trace, the two cases (σ finite or not) recomputed. In the lattice case the weights may alternate; the lemma claims only the support. Correct.

**Lemma 5.2 (flatness).** (5.2): l is a maximum because r ↦ μ(B(x,r)) is upper semicontinuous for closed discs; Θ(x,l) = A by right continuity. (5.5) is (N2) divided by A_j.
*Step 1:* Fubini for ψ₂(|u|) = ∫ψ₂′(t)1{|u|>t}dt, ψ₂(0) = ψ₂(b) = 0; the radii are ≤ b ≤ 20/l_j for large j. *Step 2:* the choice of r_j as the smallest radius that catches 90 % of the cluster; r_j > 0 for large j because an atom of ν is not in F₀ and D∖G_j carries o(1); numbers 0.8, 1/8, 1/2 checked; both truncation radii 0.8d, 1.2d are allowed in (5.5), and B(x,1.2d) ⊂ D. The limit τ is not a point mass and satisfies (5.1) at all points of its support, so it is a point mass by the farthest-point argument. This is the only place where atoms are excluded, and it is where an example like ν = δ₀ would break the proof. *Step 3:* density ½ from σ(B(0,1)) = 1, 0 ∈ L from (5.1) at w = 0. Correct.

**Section 6.** 6.1: the functions of r are right-continuous, so Egorov's theorem applies to suprema over rational r; the radii r₀ with Θ(0,r₀) ≥ ½sup_{t≥r₀}Θ exist and tend to 0; the bound M becomes M/D₀. 6.2: the maximal inequality is used for μ and for μ₀; Φ ≥ l on F, Φ ≥ l₀/2, Φ ≤ 1/10 on B(0,4). (6.3): r+d ≥ l(y).
(6.4), first line: only radii tΦ(x) ≥ l(x), 1 ≤ t ≤ 2, are used, so |C_rν| ≤ ε(1+A); the difference between χ(|x−y|/Φ(x)) and χ(|x−y|/Φ(x,y)) costs CδA. This is the point where cancellation is used, at all scales between l(x) and 1. Second line: C+εA+A+40A/δ.
Lemma 6.1: dominant points (total length of the steps ≤ 2l(y*)/δ); the disc B(y_i,l_i/(2δ)) lies in B(0,2); on it l_i/2 ≤ Φ ≤ 2.5l_i; the three integrals of Lipschitz functions recomputed (0.22 ≥ 0.15; ≥ 1; 1/(8δ)−1/5 ≥ 1/(10δ)); μ³(G_i) ≥ (Al_i)³/(100δ); the G_i are disjoint. With ΣAl_i/δ ≥ 1/20 this gives c₅ = 10^{−6}, independent of δ. The argument needs that c₅ does not decay like δ², because the term δ²A² in (6.6) is absorbed by the choice of δ; here c₅ is even independent of δ, since each stopped disc is counted with its whole mass at the scale l_i/δ.
6.5: order δ, then A, then ε. The final inequality is c₅A² ≤ ¾c₅A². **Theorem 1 is proved.**

*Why complex values do no harm.* At a Lebesgue point of f = dν/d|ν| all discs of the blow-up see f ≈ 1, except on a set of small measure. A bounded truncated transform of ν could still hide a large transform of |ν|, because the error f−1 is multiplied by the norm of T, which a priori grows with the number of scales. Lemma 4.1 excludes this. It is the new ingredient compared with positive measures.

# 3. Theorems 2 and 3

*Proposition 7.1.* [M, Theorem 6.9] gives H¹/(2M) ≤ μ ≤ MH¹ on K. (a), (b), (c) of Lemma 4.1 hold for Φ_t with constants that depend on M only; on F the function Φ_t is the constant t, so Lemma 3.1(i) applies to 1_Fμ₀, and Fatou's lemma gives finite curvature. Léger's theorem needs 0 < H¹(F′) < ∞: true. *Theorem 2:* for tame x with finite upper density C_*ν(x) < ∞: true; the exhaustion argument is standard. *Theorem 3:* [P, Theorem 1] ("Theorem 1.1" in the text, F5) is stated for finite complex measures and holomorphic h; it is applied to the constants α_k. Only at this point is the existence of the principal value used; for C_*ν < ∞ alone the part μ₀ can be different from 0 (area measure on a disc).

*S1 (mine, optional; one check only).* **In Theorem 2, μ₀ is a countable sum of measures of finite curvature**, as in [T, Theorem 1.1]. Proof: by exhaustion it is enough that every compact K with μ(K) > 0, C_*ν ≤ M on K, Θ(x,r) ≤ M (x ∈ K, r > 0) contains a compact F″ with μ(F″) > 0 and c²(μ|_{F″}) < ∞. For μ-almost every x₀ ∈ K there are arbitrarily small r₀ with μ(B(x₀,20r₀)) ≤ 20³μ(B(x₀,r₀)) (otherwise μ(B(x₀,r)) = O(r³)). Take such an x₀ that is a density point of K and a Lebesgue point of f, and define μ′, ν′, μ₀ as in the proof of 7.1.
With m = μ′(B(0,1)) > 0 we have ∫_{B(0,20)}(1_{ℂ∖K′}+|f′−1|)dμ′ ≤ o(1)m, so the maximal inequality with the fixed level ε₁^{1/2}, ε₁ = ε₁(1/100), gives a compact F ⊂ K′∩B(0,3) with (c) and μ₀(ℂ∖F) ≤ m/2. The rest of the proof of 7.1 does not use the lower density and gives c²(μ₀|_F) < ∞. ∎

# 4. Theorem 4

(8.1) recomputed: far part −C_{Mr}ν(x) up to 2S_x/M; the map w ↦ (·−w)^{−1} into L¹(B(0,1)) is continuous, and the limit measure does not charge |w| = M; ∫_{−M}^M dt/(ζ−tτ) = −iπτ^{−1}sgn Im(ζ/τ)+O(1/M). The tangent measures exist H¹-almost everywhere also if H¹(E) = ∞, because {|g| > 1/n} has finite length.
*Direction "if"* (attack point): let C_{r_j}ν(x) → c. If |c| = ∞, then |Cν(x+r_j·)| → ∞ in measure, which excludes a finite approximate limit; otherwise (c−G)² = q = (c+G)², so 4cG = 0 and c = 0. As this holds for a subsequence of every sequence, C_rν(x) → 0. No regularity of Cν is needed beyond (8.1). Correct.
The criterion says that the two one-sided limits of (Cν)² agree; for rectifiable measures this is a reformulation of C(ν) = 0. It is not an explicit description of the pairs (E,g).

*S2 (mine, optional; one check only).* **Solutions with atoms.** ν is a solution if and only if ν = Σ_jm_jδ_{z_j}+gH¹|_E with E countably 1-rectifiable, (Cν)² has an approximate limit at H¹-almost every point of E, and C(ν)(z_j) = 0 for all j with m_j ≠ 0. Proof: for η = Σ|m_j|δ_{z_j} and t > 0 the set Z_t of all x ∈ E∖{z_1,z_2,…} with limsup_{r→0}η(B(x,r))/r > t satisfies H¹(Z_t) ≤ (2/t)η(Z_t) = 0 by [M, Theorem 6.9]. So η has zero density H¹-almost everywhere on E, (8.1) holds for ν, and the proof of Theorem 4 applies. ∎

# 5. Theorem 5, Corollary 6, Remarks 9.5

*(i)* Im b ∈ (−π,0) in ℂ₊, so Im F_E < 0; mass |E| from the expansion at ∞. (9.1): the function e^{iθπ/2}e^{θb} has positive real part for θ < 1 (and so has e^{−iθπ/2}e^{−θb}), and the Poisson integral bounds its means on horizontal lines; so F_E(·+iy) is bounded in L^p_loc for p < 2, no singular part. Boundary value −2i cosh(h/2) on E, real off E. The formula needs positive length: for a null set it gives ν_E = 0.
*S3 (= O2).* If 0 < |E| < ∞ and E is unbounded, b(z) = ∫_E dt/(z−t) converges for Im z ≠ 0, |b| ≤ |E|/|Im z| and iy·b(iy) → |E|; so −F_E is the Herglotz function of a finite measure of mass |E|, and the rest is local. For |E| = ∞ the measure (2/π)cosh(h/2)1_Edx is infinite, and one takes bounded subsets.
*(ii)* The decisive exponent is 0.6 > ½ in exp(0.6|Re b|); Hölder with 4/3 and 4: 0.6·4/3 = 0.8 < 1, 0.6·4 = 2.4. The operator with kernel d_y has norm ≤ Cκ on L² and into BMO, uniformly in y; John–Nirenberg on (−3,3). Uniform integrability in L^{6/5} justifies the limit y → 0 in Green's formula; signs and orientation checked: F₊−F₋ = −4i cosh(b_pv/2). ν_E ≠ 0 because b jumps by 2πi and the complement of a compact subset of an arc is connected. The approximate limit in Step 3 uses the regions {dist(z,Γ) > η|z−ζ(x)|} for all η. Correct.
*(iii)* One C¹ arc is enough; no statement for a set E on several curves is made or needed. (The formula is not good for closed curves: if E is a full circle, 2sinh(b/2) = 0. For arcs of a circle and for two crossing segments it gives solutions, numerically.)
*Corollary 6.* (9.2) recomputed; (Cμ)² ∈ L¹_loc by finite energy. Criticality for all h ∈ C_c^∞(ℂ∖A) and for ih gives ∂̄((Cμ)²) = 0 off A. The contradiction is right: a relatively closed subset without interior of a diameter does not separate the disc, so F_E = ±q there, but F_E jumps by −4i cosh(h/2) ≠ 0. A∩ℝ has length zero because A is polar.
The definition in the literature: compact polar sets in the problem list [VA08, Problem 5.1]; "a subset of zero capacity" in [MFR11, Definition 3.6, Conjecture 5.13]. So Corollary 6 answers Problem 5.1 in the negative, also its weaker form (ν_E is absolutely continuous on one interval, and finite sets are compact and polar). An unrefereed preprint of 5 December 2026 [Ko26] announced this first, with other measures.
*9.5(a)* Cν ∈ N⁺, iF_E has positive real part, so F_E is outer; both directions correct. *9.5(b)* correct.

# 6. Numerics (evidence only), sources, literature

| Script | Content | Result |
|---|---|---|
| `kernel_check.py` | S for Φ of the form (6.2), 720 000 triples for each δ; (3.2)–(3.4) | S ≥ 0 in all cases; constants 3.0 and 14.5 |
| `sign_free_phi.py` | S for obtuse triangles, values of Φ free up to the Lipschitz condition | no negative value (6·10⁶ for each δ) |
| `line_energy.py` | ∭S/(A²μ) for a flat measure, Φ constant or variable | 2.15–2.46, tends to π²/4 (formula of Tolsa and Verdera); independent of δ |
| `solutions_check.py` | Theorem 5 on intervals, graphs, arcs of a circle; fat Cantor sets up to 256 intervals; Theorem 4 on a measure that is not a solution | errors ≤ 10⁻⁸; mass \|E\|; ∫cosh^p bounded for p = 1.5 |
| `supplements_check.py` | S3; the example in F4 | errors ≤ 10⁻¹³ |

The script `code_A/check_solutions.py` of the constructor was run again: same output.

**Opened and compared:** Nazarov–Treil–Volberg (Acta 2003; arXiv:1401.2479), Tolsa (GAFA 2007, introduction; Proc. AMS 128 (2000); Adv. Math. 2001; survey ICM 2006, Sections 3 and 5), Tolsa–Verdera 2006 (introduction), Melnikov–Poltoratski–Volberg (arXiv version, Sections 1 and 5), Jones–Poltoratski 2004, Léger (Theorem 0.1), Martínez-Finkelshtein–Rakhmanov (Definition 3.6, Section 5.2), the problem list [VA08], the preprint [Ko26] (statement), [P]. In Tolsa's papers "finite Radon measure" means a positive one ("finite positive Borel measure", first line of the 2007 paper), and Problem 4 of the survey asks the question for complex ν and says that only positive ν are covered.
[MPoV08, Theorem 5.4] is stated for harmonic measure of every compact E ⊂ ℝ of positive length; its proof assumes that harmonic measure is absolutely continuous, as the constructor says. *Not opened:* Mattila's book, Federer, Ambrosio–Fusco–Pallara, Helson, Coifman–McIntosh–Meyer (standard; statements as I know them).

**Searches** (22 December 2026, 05:00–05:25 PT): arXiv (13 queries), DataCite with Zenodo (6), Crossref (5), HAL (4), zbMATH (4), Hexagon (6), the index of World Research State (12,195 titles), four web searches. (OpenAlex refused the queries for citing papers.) Nothing on complex measures with finite maximal Cauchy transform and infinite density, on the sets that carry solutions, or on Theorem 3.
**Novelty.** *New as far as I can tell:* Theorem 1 for complex measures that are not carried by a line, and with it Theorem 3; the proof of the infinite-density part of Tolsa's theorem through a T1 theorem with absorption; Theorem 5(ii), (iii). *Known or elementary:* the parts named in F1–F3; Theorem 4 (jump relations); Theorem 5(i) (reflectionless Herglotz functions; explicit for finitely many intervals).

# 7. Status and accepted wording

**N054 stays partial.** Settled now: the first item of "What remains" on the sheet, completely; and which sets carry solutions without atoms. Not settled: a description of the weights g for a given rectifiable set (Theorem 4 only reformulates the condition; on a line Remark 9.5(a) describes all of them), and which sets carry positive solutions.

*Accepted text for the sheet* (replaces (6)–(8) of Section 13; F1–F5 are included):

> (6) *All complex solutions are rectifiable up to atoms.* Let ν be a finite complex measure. For |ν|-almost every z with C_*ν(z) < ∞, either ν({z}) ≠ 0 or limsup_{r→0}|ν|(B(z,r))/r < ∞. Hence |ν| restricted to {C_*ν < ∞} is the sum of point masses, of a measure Σg_iH¹|_{Γ_i} on rectifiable curves, and of a measure at whose points ν has zero linear density. For positive measures this is Tolsa's theorem [Tol07]; for complex measures on a line the first statement follows from [JP04, Theorem 1.1], and for complex measures of finite upper density the rectifiability follows from [NTV14] and Léger's theorem [Leg99]. With (1): if C(ν) = 0 |ν|-a.e., then ν = Σ_jm_jδ_{z_j}+Σ_ig_iH¹|_{Γ_i}. So the density hypothesis in (2′) is not needed. The first two statements also hold at the points where C_rν(z) = o(|ν|(B(z,r))/r) as r → 0.
> (7) *Criterion.* A complex measure ν without atoms is a solution if and only if ν = gH¹|_E with a countably 1-rectifiable set E and (𝒞ν)² has an approximate limit at H¹-almost every point of E where g ≠ 0; the limit is then −π²g²τ^{−2}, τ the unit tangent. This is an elementary consequence of (6) and the jump relations.
> (8) *The sets that carry solutions.* A Borel set carries a non-zero complex solution without atoms if and only if it is not purely unrectifiable. If E is a bounded Borel subset of positive length of a line or of a Lipschitz graph with small constant, then 2sinh(½∫_E dw/(z−w)) is the Cauchy transform of such a solution; for E ⊂ ℝ it is the positive measure (2/π)cosh(½ p.v.∫_E dt/(x−t))1_E(x)dx. On the other hand no arc of a circle carries a positive solution. If E ⊂ ℝ is compact, of positive length and without interior points, the positive measure is not critical with respect to any compact polar set; this answers [VA08, Problem 5.1] in the negative, independently of [Ko26].

"What remains": a description of the weights g for a given rectifiable set E (on a line: ν real, 𝒞ν = 2sinh(½∫_E dt/(z−t))·G with a real Smirnov function G), and the sets that carry positive solutions. Solutions can have atoms and a density at the same time, and the two parts need not be solutions separately.
