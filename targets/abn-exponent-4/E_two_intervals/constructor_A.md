Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/constructor_A.md` (md5 01067e3a18c2568a4f77dbb5f4e11088). The corrections of the hostile audit E1 are carried out and marked [FIX E1-...]. No statement and no constant is changed. "Round 3" is `../../abn-exponent-3/constructor_A.md`; "code/" is `code/` in this folder. See `../AUDIT.md`.

# N131: the exponent π for two intervals against every set; gaps comparable to the lengths; an almost pointwise bound (fourth round, constructor A)

**Status.** κ* = π for all sets is NOT proved here. Proved, with complete proofs below: the exponent π
- **for Σ = two intervals (any lengths, any gap) and EVERY measurable S of finite measure, with a constant C(ε)** (Main Theorem, Section 9; computer-assisted: explicit inequalities in two variables verified with ball arithmetic). This is the case that the sheet names as open. The same holds if boundedly many short intervals are added to Σ at arbitrary positions (Corollary 10).
- for every number N of components of Σ and EVERY measurable S, if all gaps of Σ are at least the mean of its two longest components (Theorem 1),
- for S and Σ both unions of equal intervals with equal gaps (Corollary 9).
- [addendum near_intervals.md, Theorem 12] for EVERY measurable S and EVERY measurable Σ that fills almost all of its hull, |hull Σ| ≤ (1+κ_1/2)|Σ|, with a constant C(ε) that does not depend on any number of components (κ_1 > 0 absolute, not computed; no computer); and for every measurable S and every Σ that almost fills two intervals of comparable lengths at any distance (Corollary 14 there).
- [addendum many_intervals.md, Theorems 15 and 17] for every measurable S and every Σ, with any number N of components, such that the m longest components have mutual distances ≥ s̄/(m−1), m = 2,…,N, s̄ = the mean of the two longest lengths (short components may be close to long ones); and for sets Σ that consist of clusters of the kinds above, if the distances of the clusters are comparable to the lengths of their hulls.
The tools are of independent use: a mass balance for "ghosts" (Theorem 1), a transplantation bound (Theorem 3), a bound for two clusters (Theorem 5), the pointwise bound (PW) of round 3 up to one explicit term, for all finite unions S and Σ (Theorem 6), and sharp inequalities for the Martin functions u_S, for instance the three-point inequality (9.4). (PW) itself is false (Section 10; numerical evidence, no rigorous disproof).

## 0. Setting

f^(ξ) = ∫f(x)e(−xξ)dx, e(t) = e^{2πit}. PW_Σ = {F ∈ L²(ℝ) : F^ = 0 a.e. off Σ}. δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}; for the constant C(S,Σ) of the sheet 1/C ≤ δ ≤ 2/C. S and Σ are finite unions of disjoint bounded closed intervals (their components) unless it is said that S is measurable; t ≥ 1 is a large parameter;
  A(S,Σ) = limsup_{t→∞} (1/(2πt)) log(1/δ(S,tΣ)).
So C(S,tΣ) = e^{2πA(S,Σ)t+o(t)} at most, and "exponent π" means A(S,Σ) ≤ |S||Σ|/2. We have A(S,Σ) = A(Σ,S); A does not change under translations, it increases with S and with Σ, and A(λS,Σ) = A(S,λΣ) = λA(S,Σ).

*The Martin function.* For a finite union G of bounded intervals (interior) let D_G = ℂ∖(ℝ∖G), and let u_G > 0 be the harmonic function in D_G with u_G = 0 on ℝ∖G and u_G(z) = |Im z|+O(1). m(G) = max u_G. For φ continuous and bounded on ℝ∖G, E_zφ(X_τ) denotes the bounded harmonic function in D_G with boundary values φ (X_τ = the exit point of the Cauchy process from G when z ∈ G). Facts:
- (F1) m(G) ≤ |G|/2 (round 3, Section 8), with equality for intervals; u_G ≤ u_{G′} if G ⊂ G′.
- (F2) If G ⊂ G′, then u_{G′} = u_G+E_z u_{G′}(X_τ) in D_G (the difference is bounded and harmonic).
- (F3) If v is subharmonic in ℂ, v ≤ C+πσ|Im z|, and v ≤ φ on ℝ∖G, then v ≤ E_zφ(X_τ)+πσu_G (Phragmén–Lindelöf). [FIX E1-4: The same holds if G is an interval and φ is bounded, nonincreasing to the right of G and nondecreasing to the left of G. Indeed, let φ_i(y) be the mean value of φ over the interval of length 1/i that ends at y and lies on the side of G (φ continued inside G by its values at the end points of G). Then φ_i is continuous, φ_i ≥ φ, and φ_i → φ outside a countable set. The claim for φ_i and dominated convergence give the claim for φ, because the exit distribution from G has a density.]
- (F4) For G_r = G+[−r,r]: u_{G_r} → u_G uniformly as r → 0.
For Σ with components Σ_1,…,Σ_N the numbers n_j = max_{Σ_j}u_Σ are the *heights* of Σ.

*Pointwise exponents.* For x ∈ S we write A_x(S,Σ) ≤ B if for every ε > 0 there is C with
  |F(x)|² ≤ Ce^{2πt(B+ε)}∫_{ℝ∖S}|F|²  for all t ≥ 1, F ∈ PW_{tΣ}.
In all statements below C can be chosen independent of x ∈ S if B = B(x) is continuous; then A(S,Σ) ≤ max_S B(x). For an interval Σ, A_x ≤ |Σ|u_S(x) (round 3, Proposition 6(a)).

## 1. Results

**Main Theorem (two intervals against every set).** Let Σ consist of two intervals. Then A(S,Σ) ≤ |S||Σ|/2 for every finite union S. Consequently: *for every ε > 0 there is C(ε) such that*
  C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|}
*for every measurable set S of finite measure and every set Σ with at most two components* (and with the roles of S and Σ exchanged).

The proof (Section 9) uses Theorems 2, 3, 7 and new inequalities for the functions u_S (Lemmas 7–11). It is computer-assisted: some explicit elementary inequalities in two variables are verified with ball arithmetic. The following theorems concern more components, or are used in the proof.

**Theorem 1 (gaps comparable to the lengths).** Let Σ have N ≥ 2 components, let s ≥ s_2 be the lengths of its two longest components (with multiplicity), s̄ = (s+s_2)/2, and let every gap of Σ be at least g > 0. Then for every finite union S
 (1.1) A(S,Σ) ≤ ½s_2(1+s̄/g)|S|+(s−s_2)m(S) ≤ (|S|/2)·(s+s_2s̄/g),
 (1.2) A(S,Σ) ≤ (1/π)(s̄+g)|S|·log cot(πg/(4(s̄+g)))+½(s−s_2)m(S).
The bounds do not depend on N. *Uniform form of (1.1):* for all N, Γ, ε > 0 there is C = C(N,Γ,ε) such that, if g ≥ Γs, then for EVERY measurable S of finite measure C(S,Σ) ≤ C exp((1+ε)π|S|(s+s_2s̄/g)).

**Corollary 1.** For all N, ε there is C(N,ε): if Σ has N components and every gap of Σ is at least the mean of the two longest components, then C(S,Σ) ≤ C(N,ε)e^{(π+ε)|S||Σ|} for every measurable S. More generally it is enough that every gap is at least s_2s̄/(|Σ|−s); for N equal intervals this is s/(N−1), and by (1.2) it is enough that c = g/(s+g) satisfies log cot(πc/4) ≤ (πN/2)(1−c).
(On the sheet: the exponent π|S|s for gaps ≥ K(N,ε)s, where K is not explicit and grows fast with N. By (1.1) the exponent (1+η)π|S|s holds if g ≥ s/η, for every N.)

**Theorem 2 (two intervals against every S).** Let Σ consist of two intervals of lengths σ_1 ≥ σ_2 with gap g. Put 𝒴 = (2/π)|S|(½|Σ|+g)log cot(πg/(2|Σ|+4g)). Then for every finite union S
 (1.3) A(S,Σ) ≤ max{|Σ|m(S), (|S|/2)(σ_1+σ_2|Σ|/(4g))}, A(S,Σ) ≤ max{|Σ|m(S), (|S|/2)(σ_1−|Σ|/4)+𝒴/4}.
In particular, for every ε there is C(ε) with C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|} for every measurable S and all such Σ with g ≥ |Σ|/4. (By the second bound g may be smaller if σ_2/|Σ| is larger: g ≥ .056|Σ| is enough for σ_2 = |Σ|/5, g ≥ .025|Σ| for σ_2 = .3|Σ|.)

**Theorem 3 (transplantation bound).** Let Σ_1 = (a_1,b_1) be a component of Σ. Let ℓ ≥ 0 be a bounded function on ℝ∖Σ_1, nonincreasing on [b_1,∞) and nondecreasing on (−∞,a_1], such that A_η(Σ,S) ≤ ℓ(η) uniformly for η ∈ Σ∖Σ_1. Then for ξ ∈ Σ_1
 (1.4) A_ξ(Σ,S) ≤ |S|u_{Σ_1}(ξ)+E_ξℓ(X_τ), exit from Σ_1.
Here S enters the first term only by its measure. (If A_η(Σ,S) ≤ B_j on the component Σ_j, one can take for ℓ(η), η > b_1, the maximum of the B_j over all j such that Σ_j meets [η,∞), and similarly on the left.)

**Theorem 4 (two intervals against two intervals; a special case of the Main Theorem with a shorter, independent proof).** Let Σ consist of two intervals with gap g, and let S be a finite union with |hull S|/|S| ≤ |hull Σ|/|Σ| = 1+g/|Σ|. Then A(S,Σ) ≤ |S||Σ|/2. Consequently: *for every ε > 0 there is C(ε) such that C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|} for all sets S and Σ with at most two components.*

**Theorem 5 (two clusters).** If Σ ⊂ [x_1−c,x_1]∪[x_2,x_2+c], c > 0, then A(S,Σ) ≤ 2c·m(S) ≤ c|S| for every finite union S. (For two equal intervals this is the exponent π, known from round 2; the proof is new and short.)

**Theorem 6 (almost (PW)).** Let S, Σ be finite unions. Fill some of the gaps of Σ (possibly none); let Σ̂ be the set that arises, Σ̂_1,…,Σ̂_K its components, n̂_k = max_{Σ∩Σ̂_k}u_Σ, and let n̂ be the SECOND largest of the numbers n̂_1,…,n̂_K (n̂ = 0 if K = 1). If x lies in the component J of S and c is the centre of J, then
 (1.5) A_x(S,Σ) ≤ |Σ̂|u_S(x)+(|hull S|−|J|+2|x−c|)·n̂.
Without the second term and with Σ̂ = Σ this would be (PW).

**Theorem 7 (mixed bound).** Let I be the hull of some consecutive components of Σ, and Σ′ = Σ∖I. Then for x ∈ S
 (1.6) A_x(S,Σ) ≤ |I|u_S(x)+|hull S|·max_{Σ′}u_Σ.

**Corollary 8 (product criterion).** Let R(E) be the smaller of |hull E| and of the infimum of 2c over all pairs [x_1−c,x_1]∪[x_2,x_2+c] ⊃ E, and π(E) = 2m(E)R(E)/|E|². If π(S)π(Σ) ≤ 1, then A(S,Σ) ≤ |S||Σ|/2.

**Corollary 9.** If each of the sets S and Σ is a union of intervals of equal length with equal gaps (any numbers of intervals), then A(S,Σ) ≤ |S||Σ|/2. [FIX E1-7: for fixed S and Σ, t → ∞; no uniformity in the numbers of intervals is claimed.]

**Corollary 10 (two intervals and short ones).** For every q and ε ∈ (0,1] there are ρ > 0, C < ∞: if Σ ⊂ I_1∪I_2∪R_1∪…∪R_q with intervals I_1, I_2, R_j at arbitrary positions and |R_j| ≤ ρ(|I_1|+|I_2|), then for every measurable S of finite measure
  C(S,Σ) ≤ Ce^{(π+ε)|S|(|I_1|+|I_2|)}.
(In round 3 this was proved for |I_1| = |I_2|.)

In all statements the roles of S and Σ can be exchanged.

## 2. Three lemmas

C, C_0, C_1, … denote constants that depend on S, Σ and on the parameters named, not on t or on F.

**Lemma 1 (from L² to pointwise bounds).** There are C_0, C_1 such that for 0 < h ≤ 1/4, t ≥ 1 and F ∈ PW_{tΣ} with ∫_{ℝ∖S}|F|² ≤ 1:
  ‖F‖_2 ≤ e^{C_0t}, and |F| ≤ h^{-1}e^{C_1ht} on ℝ∖S_h, where S_h = S+[−h,h].
*Proof.* The first bound is (N) of round 3: δ(S,tΣ) ≥ c_0e^{−Ct} (enlarge C_0 to absorb c_0). Let N(z) = log‖F(z+·)‖_{L²(−h/2,h/2)}. It is subharmonic, as the supremum of the functions log|∫F(z+s)ψ(s)ds|, ‖ψ‖_{L²(−h/2,h/2)} ≤ 1, and N(z) ≤ C_0t+C_2t|Im z|. Let x ∈ ℝ∖S_h. For real x′, |x′−x| ≤ h/2, the interval x′+(−h/2,h/2) does not meet S, so N(x′) ≤ 0. In a half-disc over (x−h/2,x+h/2) the harmonic measure of the half-circle at z is ≤ C|z−x|/h. So N(z) ≤ C_1ht for |z−x| ≤ h². As h² ≤ h/2, |F(x)|² ≤ (πh⁴)^{-1}∫_{|z−x|<h²}|F|² ≤ (πh⁴)^{-1}∫_{−h²}^{h²}e^{2N(x+iy)}dy ≤ h^{-2}e^{2C_1ht}. ∎

*Consequence (reduction).* Let 𝓕(t) be the class of all F ∈ PW_{tΣ} with
 (2.1) |F| ≤ 1 on ℝ∖S, ∫_{ℝ∖S}|F|² ≤ 1, ‖F‖_2 ≤ e^{C_0t}.
If log|F(x)| ≤ πt(B_S+o(1)) for F ∈ 𝓕(t), t → ∞, x ∈ S, for each finite union S, and B_{S_h} → B_S as h → 0, then A_x(S,Σ) ≤ B_S. (Apply this to S_h and to hF e^{−C_1ht}, then let h → 0.) For A(S,Σ) it is enough to consider the extremal functions F. All bounds below are continuous in this sense by (F4).

**Lemma 2 (size of the parts).** Let J′ be an interval, S ⊂ J′, and ε > 0. For F ∈ PW_{tΣ} with ∫_{ℝ∖J′}|F|² ≤ 1 and a union Σ′ of components of Σ let F_{Σ′} be the part of F with frequencies in tΣ′. Then |F_{Σ′}| ≤ C exp(πt|J′|max_{Σ′}u_Σ+εt) on ℝ.
*Proof.* Let f = F·1_{J′}. Off tΣ we have f^ = −(F1_{ℝ∖J′})^, so ∫_{ℝ∖tΣ}|f^|² ≤ 1. The function η ↦ f^(tη) has its spectrum in the interval −tJ′. By Proposition 6(a) of round 3, with Σ in the place of S and −J′ in the place of Σ, |f^(tη)|² ≤ C exp(2πt|J′|u_Σ(η)+εt) on Σ. Hence |F_{Σ′}| ≤ ∫_{tΣ′}|F^| ≤ ∫_{tΣ′}|f^|+(t|Σ′|)^{1/2}, which gives the claim. ∎

**Lemma 3 (comb functions).** Let ℓ > 0, and let n_j be the heights of Σ. For large t there are Σ^t = ∪_jΣ_j^t, whose end points tend to those of Σ as t → ∞, and an entire function h_t of exponential type πℓ, real on ℝ, such that |h_t| ≤ 1 on ℝ∖tΣ^t, h_t(tη) = cosh(πtℓu_{Σ^t}(η)) for η ∈ Σ^t, and max_{Σ_j^t}u_{Σ^t} = n_j.
*Proof.* Let θ = v+iu_Σ be holomorphic in the upper half-plane ℂ_+. It is the conformal map of ℂ_+ onto a comb domain Ω = ℂ_+∖∪_j{a_j+iy : 0 < y ≤ n_j}, a_1 < … < a_N, θ(z) = z+O(1); Σ_j is mapped to the two sides of the j-th slit and the components of ℝ∖Σ to the real intervals between the slits. Move the slits: a_j^t ∈ (2/(tℓ))ℤ, |a_j^t−a_j| ≤ 1/(tℓ), same heights n_j. Let θ_t be the conformal map of ℂ_+ onto the new domain, normalized so that θ_t → θ, and let Σ^t be the preimage of the slits; its end points converge to those of Σ (continuity of conformal maps, Carathéodory). Put h_t(z) = cos(πtℓθ_t(z/t)), z ∈ ℂ_+. Off tΣ^t the map θ_t is real, so |h_t| ≤ 1; on the j-th slit h_t = cos(πtℓa_j^t+iπtℓu) = cosh(πtℓu), since tℓa_j^t is an even integer. So h_t is real on ℝ and extends to an entire function by reflection; |h_t(z)| ≤ exp(πtℓ Im θ_t(z/t)) ≤ e^{πℓ|Im z|+Ct}. ∎

## 3. Proof of Theorem 1

**3.1. The functions b_j, y and the kernel K_r.** Let Σ_1 < … < Σ_N be the components of Σ, σ_j = |Σ_j|, F ∈ 𝓕(t), F = ΣF_j with F_j ∈ PW_{tΣ_j}. Fix η > 0. On ℝ let
  b_j = (log|F_j|−ηt)^+, α = max_jb_j, y = max_{i≠j}(b_i+b_j).
These functions are continuous with compact support (F_j ∈ L² and F_j′ ∈ L²), and α ≤ y ≤ 2α. P[b] is the Poisson integral of b in both half-planes. If c_j is the centre of tΣ_j, then v_j(z) = (log|e(−c_jz)F_j(z)|−ηt)^+ is subharmonic in ℂ, v_j = b_j on ℝ, and
 (3.1) v_j ≤ P[b_j]+πσ_jt|Im z|.
For r > 0 let K_r∗b(x) be the mean value of P[b] over the disc |z−x| < r, and λ = 4r/3; so π|Im z| has the mean value λ over this disc.

**Lemma 4.** K_r(x) = (2/(π²r))f(x/r) with f(x) = 1+((1−x²)/(2x))log|(1+x)/(1−x)|. K_r is even, decreasing in |x|, ∫K_r = 1, K_r ≥ 2/(π²r) for |x| ≤ r, and K_r(x)/λ(r) → 1/(π²x²) as r → 0, locally uniformly in x ≠ 0.
*Proof.* The mean value of |Im z|/(π|z−x|²) over the circle |z| = ϱ is (1/π²)∫_0^πϱ sinφ dφ/(ϱ²+x²−2ϱx cosφ) = (1/(π²x))log|(x+ϱ)/(x−ϱ)|; integrate against 2ϱdϱ/r², 0 < ϱ < r. Let L = ½log|(1+x)/(1−x)|, x > 0. Then f′(x) = (x−(1+x²)L)/x² < 0, because L > x for x < 1 and L > 1/x for x > 1. f(1) = 1, and f(x) = 2/(3x²)+O(x^{−4}) at ∞. ∎

**3.2. Three inequalities.** Let S_r = S+(−r,r) and r ≤ η/(2πg). C_N depends only on N. For t ≥ t_0(S,Σ,r,η):
 (a) K_r∗y−y ≥ −(s+s_2)λt on ℝ;
 (b) K_r∗y−y ≥ 2gλt−C_N at every x_0 ∈ ℝ∖S_r with α(x_0) > 0;
 (c) K_r∗y−y ≥ 0 where y = 0.
*Proof.* (c) is clear. (a) By (3.1) V := P[y]+π(s+s_2)t|Im z| ≥ v := max_{i≠j}(v_i+v_j), and V = v = y on ℝ. v is subharmonic; so the mean of V over the disc |z−x| < r is ≥ v(x) = y(x).
(b) Let L_k = F_1+…+F_k, L_0 = 0, L_N = F, R_k = F−L_k. As F_j = L_j−L_{j−1}, there is k with |L_k(x_0)| ≥ ½e^{ηt+α(x_0)}. Since |F(x_0)| ≤ 1, 1 ≤ k ≤ N−1 for large t. Let ζ be the centre of the gap between tΣ_k and tΣ_{k+1}; its length is ≥ gt. Put
  H(z) = e(−ζz)R_k(z) for Im z > 0, H(z) = −e(−ζz)L_k(z) for Im z < 0.
For j > k the frequencies of e(−ζz)F_j are ≥ gt/2, so |e(−ζz)F_j(z)| ≤ exp(P[log|F_j|](z)−πgt|Im z|) in the upper half-plane; similarly for j ≤ k in the lower half-plane. With β_+ = max_{j>k}b_j, β_− = max_{j≤k}b_j we get in the half-planes ±Im z > 0
  log|H| ≤ log N+X, X = ηt+P[β_±]−πgt|Im z|, and β_++β_− ≤ y.
Let Φ(z) = (1/2πi)∫_{x_0−r}^{x_0+r}e(−ζs)F(s)ds/(s−z). On (x_0−r,x_0+r), which does not meet S, H_+−H_− = e(−ζx)F = Φ_+−Φ_−. So H−Φ is holomorphic in D = {|z−x_0| < r}. There |Φ(z)| ≤ 1+log(r/|Im z|), because |F| ≤ 1 on the segment. By Bernstein's inequality |F′| ≤ e^{Ct}; splitting the principal value at |s−x_0| = e^{−C′t} we get |Φ_±(x_0)| ≤ C″t. In D we have X ≥ ηt−πgtr ≥ ηt/2 > 0, hence
  log|H−Φ| ≤ X+log N+log(2+log(r/|Im z|)).
The mean value over D of the right side is ≤ ηt+½K_r∗(β_++β_−)(x_0)−gλt+C_N. At x_0 the function H−Φ has the value −e(−ζx_0)L_k(x_0)−Φ_−(x_0), whose modulus is ≥ ½e^{ηt+α(x_0)}−C″t ≥ ¼e^{ηt+α(x_0)} if t is large. As log|H−Φ| is subharmonic,
  ηt+α(x_0)−log 4 ≤ ηt+½K_r∗y(x_0)−gλt+C_N.
Since y(x_0) ≤ 2α(x_0), this is (b). ∎

**3.3. Proof of (1.1).** Let Z = {α > 0}∖S_r and U = {α > 0}∪S_r, a finite union of open intervals (the |F_j|² are real analytic). Since ∫(K_r∗y−y) = 0, (a), (b), (c) give (2gλt−C_N)|Z| ≤ (s+s_2)λt|S_r|, that is
 (3.2) |Z| ≤ (s̄/g)|S_r|(1+o(1)), t → ∞.
Let j_0 be the index of a longest component; σ_j ≤ s_2 for j ≠ j_0. By (F3), with φ = 0 on ℝ∖U, b_j ≤ πs_2tu_U for j ≠ j_0. On ℝ∖S_r we have |F_{j_0}| ≤ 1+Σ_{j≠j_0}|F_j|, so b_{j_0} ≤ log N+max_{j≠j_0}b_j ≤ log N+πs_2tu_U there. By (F3) for the set S_r, and (F2) for S_r ⊂ U,
  b_{j_0} ≤ log N+πs_2t(u_U−u_{S_r})+πst u_{S_r}.
With (F1) and |U| ≤ |S_r|+|Z| we get on ℝ
  max_jb_j ≤ log N+πt(½s_2|U|+(s−s_2)m(S_r)) ≤ log N+πt(½s_2(1+s̄/g)|S_r|+(s−s_2)m(S_r)+o(1)).
As log|F| ≤ log N+ηt+max_jb_j, we let t → ∞, then r → 0 and η → 0. ∎

**3.4. Proof of (1.2).** *The function ỹ.* Let ỹ = y on ℝ∖S_r and ỹ(x) = E_xy(X_τ)+π(s+s_2)tu_{S_r}(x) on S_r (exit from S_r). By (F3), applied to v, ỹ ≥ y. Then (a), (b), (c) hold for ỹ instead of y. For (b) and (c) this is clear, because ỹ ≥ y and ỹ = y on ℝ∖S_r. For (a): Ṽ := P[ỹ]+π(s+s_2)t|Im z| is equal to E_zy(X_τ)+π(s+s_2)tu_{S_r}(z), since both are harmonic in the half-planes with the same boundary values and a bounded difference. So Ṽ is harmonic in D_{S_r}; at the points of ℝ∖S_r we have Ṽ ≥ v with equality at the point. So Ṽ is subharmonic in ℂ, and (a) follows as before.

*Rearrangement.* Let U = {ỹ > 0} = {α > 0}∪S_r, |U| = 2e; by (3.2) e ≤ e_max. Let ỹ* be the symmetric decreasing rearrangement of ỹ; it is continuous with support [−e,e]. For 0 < q < e let E ⊂ U be a superlevel set of ỹ with |E| = 2q (a set between two of them, if ỹ has plateaus). By (a), (b) and Riesz' inequality (K_r is symmetric decreasing)
 (3.3) ∫_{−q}^{q}(ỹ*−K_r∗ỹ*) ≤ ∫_E(ỹ−K_r∗ỹ) ≤ λtΦ(q), Φ(q) = (s+s_2)min(2q,|S_r|)−2g′(2q−|S_r|)^+, g′ = g−C_N/(2λt);
here |E∩S_r| ≤ min(2q,|S_r|) was used. Write ỹ*(x) = ν([|x|,e]) with a measure ν ≥ 0 on (0,e]. The left side of (3.3) is ∫Q_r(q,q′)dν(q′), where
  Q_r(q,q′) = 2min(q,q′)−∫_{−q}^{q}∫_{−q′}^{q′}K_r(x−x′)dx′dx ≥ 0,
and by Lemma 4 Q_r(q,q′)/λ(r) → (2/π²)log|(q+q′)/(q−q′)| for q ≠ q′, r → 0.

**Lemma 5.** Let w_e(q) = (2e/π²)/(q(e²−q²)^{1/2}). Then ∫_0^ew_e(q)log|(q+q′)/(q−q′)|dq = 1 for 0 < q′ ≤ e.
*Proof.* Let e = 1 and I(q′) = ∫_0^1log|(q+q′)/(q−q′)|dq/(q(1−q²)^{1/2}). For 0 < q′ < 1, I′(q′) = 2p.v.∫_0^1dq/((q²−q′²)(1−q²)^{1/2}) = 2p.v.∫_0^{π/2}dφ/(sin²φ−q′²) = 0. I is continuous on (0,1], and I(1) = ∫_0^{π/2}log((1+sinφ)/(1−sinφ))dφ/sinφ = Σ_k(2/(2k+1))∫_0^{π/2}sin^{2k}φ dφ = π arcsin 1 = π²/2. ∎

Fix ϱ > 0. By scaling, Lemma 5 and Fatou's lemma, liminf_{r→0} of the infimum of ∫_0^ew_e(q)Q_r(q,q′)dq/λ(r) over ϱ ≤ q′ ≤ e ≤ e_max is ≥ 2/π². We multiply (3.3) by w_e(q) and integrate:
 (3.4) (2/π²−o_r(1))·ν([ϱ,e]) ≤ t∫_0^ew_eΦ dq = (2/π²)tB, B = e∫_0^eΦ(q)dq/(q(e²−q²)^{1/2}).
Let |S_r| = 2a ≤ 2e and sinϑ = a/e. Since ∫_a^edq/(q(e²−q²)^{1/2}) = e^{-1}log cot(ϑ/2),
  B = 4a{[(s̄+g′)ϑ−πg′/2]/sinϑ+(s̄+g′)log cot(ϑ/2)}, dB/dϑ = −4a[(s̄+g′)ϑ−πg′/2]cosϑ/sin²ϑ.
So the maximum over ϑ ∈ (0,π/2] is attained at ϑ = πg′/(2(s̄+g′)), and B ≤ 2|S_r|(s̄+g′)log cot(πg′/(4(s̄+g′))).

*From ỹ*(ϱ) to max ỹ.* Let ỹ(x_0) = max ỹ and let r′ > 0 be small. By (a), with r′ in the place of r, the mean of ỹ(x_0)−ỹ ≥ 0 with respect to K_{r′}(x_0−·) is ≤ (s+s_2)·4r′t/3, and K_{r′} ≥ 2/(π²r′) on [−r′,r′]. So the set of x with |x−x_0| < r′, ỹ(x) < ỹ(x_0)−√r′t has measure ≤ (2π²/3)(s+s_2)r′^{3/2} ≤ r′ for small r′, hence ỹ*(r′/2) ≥ max ỹ−√r′t. With ϱ = r′/2 and (3.4), in the order t → ∞, r → 0, ϱ → 0, η → 0:
 (3.5) max ỹ ≤ 2t|S|(s̄+g)log cot(πg/(4(s̄+g)))+o(t).

*End.* On ℝ∖S_r we have b_j ≤ ½y+log N for every j: if b_j = α > 0, then |F_j| ≤ 1+Σ_{i≠j}|F_i| gives b_i ≥ b_j−log N for some i ≠ j. By (F3) on S_r
  b_j ≤ ½E_xy(X_τ)+log N+πσ_jtu_{S_r} = ½ỹ−(π/2)(s+s_2)tu_{S_r}+πσ_jtu_{S_r}+log N ≤ ½max ỹ+(π/2)(s−s_2)t m(S_r)+log N.
With (3.5) this is (1.2). ∎

**3.5. The uniform form.** Assume that it fails for some N, Γ, ε. For finite unions S the bound (1.1) and the compactness argument of round 3, Section 7, are used as follows. By (R) of round 3 (with m = N and b = s) we may assume that S is a union of at most Q = Q(N,ε) intervals. So there are pairs with |S_n| = 1, s(Σ_n) = T_n, gaps ≥ ΓT_n and log C(S_n,Σ_n) ≥ (1+ε)πT_nψ_n+log n, where ψ = (s+s_2s̄/g)/s ∈ [1,1+1/Γ]; by (N) T_n → ∞. Lemma 4 of round 3, applied to S_n and then with exchanged roles to Σ_n, gives with a small ε′, up to a factor Ce^{3Nε′T_n}, unions S_n′ and Σ_n′ of components of S_n+[0,ε′] and Σ_n+[0,ε′NT_n], with hulls of length ≤ L and ≤ LT_n. Cover S_n′ and T_n^{-1}Σ_n′ by the intervals of a fixed grid of mesh ε′ that meet them. Up to translations only finitely many pairs (S°,Σ°) occur, so we may assume that the pair is always the same. Then |S°| ≤ 1+C_Qε′; Σ° has at most N components, whose lengths exceed those of T_n^{-1}Σ_n by at most C_Nε′, and its gaps are at least those between the corresponding components of T_n^{-1}Σ_n minus C_Nε′. So (s+s_2s̄/g)(Σ°) ≤ ψ_n+C(N,Γ)ε′, and by (1.1) (by the theorem for one interval if Σ° is an interval)
  log C(S_n,Σ_n) ≤ C+3Nε′T_n+π|S°|(ψ_n+C(N,Γ)ε′)T_n+o(T_n),
a contradiction if ε′ is small. ∎

*Corollary 1.* If every gap is ≥ s̄, then s+s_2s̄/g ≤ s+s_2 ≤ |Σ| and g ≥ s/2, so Γ = 1/2. In general, if g ≥ g_* := s_2s̄/(|Σ|−s), then s+s_2s̄/g ≤ |Σ|, and g_* ≥ s̄/(N−1) ≥ s/(2(N−1)). ∎

*Remarks.* (1) Holes of Σ that are shorter than a number g_0 can be filled first; then s and s_2 are the lengths of the two longest clusters. (2) The proof of (1.1) does not use the rearrangement. Its core is the balance ∫(K_r∗y−y) = 0: on S the "force" on y is at most π(s+s_2)t, at a point outside S, where parts F_j are exponentially large although their sum is bounded, it is at most −2πgt. (3) [numerical, code/testT13.py] In 1400 random pairs (≤ 3 and ≤ 4 components, |S||Σ| = 9, …, 36) the exact value of ½log(1/δ) was at most .94 times the smaller one of the two bounds.

## 4. Proof of Theorem 5

By monotonicity and translations of Σ we may assume Σ = −I∪I, I = [g/2,g/2+c], g > 0 [FIX E1-1: if x_2 < x_1−2c, exchange the names of the two intervals: x_1′ = x_2+c < x_2′ = x_1−c; if x_1−2c ≤ x_2 ≤ x_1, Σ lies in an interval of length ≤ 2c and A ≤ 2c m(S) is the one-interval bound]. The kernel of the projection onto PW_{tΣ} is real, because Σ = −Σ. So the extremal function F for δ(S,tΣ) can be chosen real on ℝ. By Section 2 we may assume F ∈ 𝓕(t). Then F = F_1+F_2 with F_2 ∈ PW_{tI}, F_1 = conj F_2 on ℝ, F = 2Re F_2. Let M = max_ℝlog|F_2|.

**Upper bound.** For real h′ let W(x) = F_1(x)F_2(x+h′)−F_1(x+h′)F_2(x). Its spectrum lies in −tI+tI = [−ct,ct], and
 (4.1) W(x) = F(x)F_2(x+h′)−F(x+h′)F_2(x) = 2i Im(conj F_2(x)·F_2(x+h′)), x ∈ ℝ.
If |h′| ≤ h and x ∉ S_h, then x and x+h′ are not in S, so |W(x)| ≤ 2e^M. By (F3), log|W| ≤ log 2+M+2πct·m(S_h) on ℝ.

**Lower bound.** Let η > 0, 0 < h ≤ 1. *For t ≥ t_0(η,h,Σ) there are x ∈ ℝ and |h′| ≤ h with |W(x)| ≥ e^{2M−ηt}.*
Suppose not. Let |F_2(x_1)| = e^M and f(z) = F_2(x_1+z)/F_2(x_1). Then f(0) = 1, |f| ≤ 1 on ℝ, and by (4.1), at x = x_1, |Im f| ≤ e^{−ηt} on [−h,h]. The frequencies of f lie in tI. Hence |f(z)| ≤ e^{−πgt|Im z|} for Im z ≥ 0 and |f(z)| ≤ e^{C t|Im z|} for Im z ≤ 0. Let D(z) = f(z)−conj f(conj z), entire. |D| ≤ 2e^{−ηt} on [−h,h] and |D(z)| ≤ 2e^{Ct|Im z|}; by the two-constant theorem in the half-discs over [−h,h] there is r_0 = r_0(η,h,C) > 0 with |D| ≤ 2e^{−ηt/2} for |z| ≤ r_0. So for |z| ≤ r_0, Im z < 0: |f(z)| ≤ |f(conj z)|+|D(z)| ≤ e^{−πgt|Im z|}+2e^{−ηt/2}; for Im z ≥ 0 this is trivial. Let r = min(r_0,η/(4πg)). On |z| ≤ r the first term is ≥ e^{−ηt/4} ≥ 2e^{−ηt/2} for large t, so log|f(z)| ≤ log 2−πgt|Im z|. The mean value over the circle |z| = r gives 0 = log|f(0)| ≤ log 2−2gtr, which is false for large t. ∎

So 2M−ηt ≤ log 2+M+2πct·m(S_h), and log|F| ≤ log 2+M ≤ 2πct·m(S_h)+ηt+2log 2. Let t → ∞, then h → 0 and η → 0. ∎

## 5. Proof of Theorem 2

We use the notation of Section 3 for N = 2; F_1 belongs to the longer component. So b_j = (log|F_j|−ηt)^+, y = b_1+b_2, U = {α > 0}∪S_r, and (3.1), (3.2), (3.5) hold with s+s_2 = |Σ|, s̄ = |Σ|/2. On ℝ∖S_r we have |F| ≤ 1, so |F_1| ≤ 1+|F_2| and |F_2| ≤ 1+|F_1|; with h := max(b_1,b_2) this gives
 (5.1) h ≤ b_2+log 2 and h ≤ ½y+log 2 on ℝ∖S_r.
Let M = max_ℝ max(b_1,b_2), attained at x_*. If x_* ∉ S_r, replace M by a smaller number at a point of S_r as follows: outside S_r the function y has no positive maximum for large t by (b) of 3.2, and by (5.1) M ≤ ½y(x_*)+log 2 ≤ ½max y+log 2 ≤ max_{S_r}max(b_1,b_2)+log 2. So there is x_* ∈ S_r with max(b_1,b_2)(x_*) ≥ M−log 2. We may assume M ≥ ηt.

**Case 1: ½ ≤ |F_1(x_*)|/|F_2(x_*)| ≤ 2.** Then log|F_j(x_*)| ≥ ηt+M−2log 2 for j = 1, 2, while |F_j| ≤ e^{ηt+M} on ℝ. For |h′| ≤ r let W_{h′}(x) = F_1(x)F_2(x+h′)−F_1(x+h′)F_2(x) = F(x)F_2(x+h′)−F(x+h′)F_2(x). On ℝ∖S_{2r} |W_{h′}| ≤ 2e^{ηt+M}. The spectrum lies in the interval tΣ_1+tΣ_2 of length t|Σ|. By (F3) log|W_{h′}(x_*)| ≤ ηt+M+log 2+πt|Σ|m(S_{2r}).
On the other hand, for large t there is h′, |h′| ≤ r, with |W_{h′}(x_*)| ≥ e^{2M−ηt}: otherwise f_j(z) = F_j(x_*+z)/F_j(x_*) satisfy |f_1−f_2| ≤ e^{−2ηt} on [−r,r] (up to a constant factor; note |F_1F_2|(x_*) ≥ e^{2ηt+2M}/16) and |f_j| ≤ 4 on ℝ. Let the centre of the gap of Σ be 0. Then |f_2(z)| ≤ 4e^{−πgt Im z} for Im z ≥ 0 and |f_1(z)| ≤ 4e^{−πgt|Im z|} for Im z ≤ 0 (F_2 has the higher frequencies, say), and exactly as in Section 4 (two constants for f_1−f_2, then the mean value of log|f_2| over a small circle) one gets log|f_2(0)| < 0 for large t, a contradiction with f_2(0) = 1.
So 2M−ηt ≤ ηt+M+log 2+πt|Σ|m(S_{2r}), that is M ≤ πt|Σ|m(S_{2r})+2ηt+log 2.

**Case 2: |F_2(x_*)| < ½|F_1(x_*)| or |F_1(x_*)| < ½|F_2(x_*)|.** Let W_2(z) = F_1(z)·conj F_1(conj z)−F_2(z)·conj F_2(conj z). This is an entire function whose spectrum lies in [−σ_1t,σ_1t], since the spectra of |F_j|² on ℝ lie in [−σ_jt,σ_jt]. On ℝ∖S_r
  |W_2| = ||F_1|²−|F_2|²| ≤ |F_1+F_2|(|F_1|+|F_2|) ≤ 2e^{ηt+h}.
By (F3) log|W_2(x_*)| ≤ log 2+ηt+E_{x_*}h(X_τ)+2πσ_1tu_{S_r}(x_*), and |W_2(x_*)| ≥ ¾max_j|F_j(x_*)|² ≥ ¾e^{2ηt+2(M−log 2)}. So
 (5.2) M ≤ πσ_1tu_{S_r}(x_*)+½E_{x_*}h(X_τ)+C.
*First estimate of E h.* As in 3.3, b_2 ≤ πσ_2tu_U on ℝ. With (5.1) and (F2) E_{x_*}h(X_τ) ≤ πσ_2t(u_U−u_{S_r})(x_*)+log 2. By (3.2) and (F1), u_U ≤ ½|U| ≤ ½|S_r|(1+|Σ|/(2g)+o(1)). As σ_1−½σ_2 > 0 and u_{S_r} ≤ ½|S_r|,
  M ≤ πt[(σ_1−½σ_2)·½|S_r|+¼σ_2|S_r|(1+|Σ|/(2g))]+o(t) = πt(|S_r|/2)(σ_1+σ_2|Σ|/(4g))+o(t).
*Second estimate.* By (5.1) and the definition of ỹ in 3.4, E_{x_*}h(X_τ) ≤ ½E_{x_*}y(X_τ)+log 2 = ½(ỹ−π|Σ|tu_{S_r})(x_*)+log 2, and (3.5) says max ỹ ≤ πt𝒴+o(t). Since σ_1 ≥ |Σ|/2,
  M ≤ πt[(σ_1−¼|Σ|)·½|S_r|+¼𝒴]+o(t).
In both cases log|F| ≤ log 2+ηt+M. Let t → ∞, r → 0, η → 0. This is (1.3). ∎

*The consequence.* If g ≥ |Σ|/4, then σ_1+σ_2|Σ|/(4g) ≤ |Σ|, and |Σ|m(S) ≤ |S||Σ|/2. The uniform form follows as in 3.5 from the bound (1.3) for fixed shapes, because the condition g ≥ |Σ|/4 is stable up to ε′ under the coverings used there, and the first bound in (1.3) is continuous. With |S| = |Σ| = 1, q = σ_2, k = g, the second bound in (1.3) is ≤ 1/2 if and only if (2/π)(½+k)log cot(πk/(2+4k)) ≤ ½+2q. ∎

*Remark (all gaps).* With |S| = |Σ| = 1 the bounds 1+k (hull), 2(1−q) (Theorem 5) and (1.3) for 2A(S,Σ) give: 2A ≤ 1.092 for every Σ with two components and every S (numerical maximum over q, k of the minimum of these elementary functions). So for two intervals the exponent is always at most 1.092π.

## 6. Proofs of Theorems 3 and 4

**6.1. Proof of Theorem 3.** We use Theorem 4 of round 3 (exact transplantation): *let |J| = |S|, J an interval, and let ϱ : ℝ → [0,∞] be nondecreasing on (0,∞) and nonincreasing on (−∞,0). If |g^(0)|² ≤ K∫|g^|²ϱ for all g ∈ L²(J), then |f^(0)|² ≤ K∫|f^|²ϱ for all f ∈ L²(S).* By a modulation 0 may be replaced by any base point.
A_ξ(Σ,S) concerns functions with spectrum in ±tS and the set Σ; after the scaling η ↦ tη this means: f ∈ L²(S), ∫_{ℝ∖tΣ}|f^|² ≤ 1, and one asks for |f^(tξ)|. Let ε > 0. By assumption |f^(tη)|² ≤ Ce^{2πt(ℓ(η)+ε)} for η ∈ Σ∖Σ_1. Fix ξ ∈ Σ_1 and put ϱ(tη) = 0 for η ∈ Σ_1 and ϱ(tη) = exp(−2πt(ℓ(η)+ε)) for η ∉ Σ_1. By the monotonicity of ℓ the function ϱ is monotone on both sides of tξ, ϱ ≤ 1, and ∫|f^|²ϱ ≤ 1+Ct|Σ|. Hence |f^(tξ)|² ≤ (1+Ct|Σ|)K_J, where K_J is the best constant for L²(J) and this ϱ.
*Bound for K_J.* Let g ∈ L²(J), ∫|g^|²ϱ ≤ 1. The entire function g^ has exponential type π|J| up to a modulation. For small h > 0 the function N(z) = log‖g^(tz+·)‖_{L²(−th,th)} is subharmonic and ≤ C+πt|J||Im z|+Ct (ϱ ≥ e^{−Ct} off tΣ_1, so ∫_{ℝ∖tΣ_1}|g^|² ≤ e^{Ct}, and ‖g^‖_2² ≤ e^{C′t} by (N) of round 3). For real η with dist(η,Σ_1) ≥ h, N(η) ≤ πt(ℓ_h(η)+ε), where ℓ_h(η) is the value of ℓ at the point at distance h from η in the direction of Σ_1. By (F3) for G = Σ_1+(−h,h), N(ξ) ≤ πt(|J|u_G(ξ)+E_ξℓ_h(X_τ)+ε)+C, and |g^|² at tξ is bounded by the mean of |g^|² over a small disc, as in Lemma 1. Let h → 0: u_G → u_{Σ_1}, and E_ξℓ_h(X_τ) → E_ξℓ(X_τ), by dominated convergence, because ℓ is monotone on both sides (so continuous outside a countable set) and the exit distribution from an interval has a density. ∎

**6.2. Two elementary bounds for two intervals.** Let |Σ| = 1, Σ_1 = (0,ℓ), ℓ = 1−q ≥ 1/2, Σ_2 = (ℓ+k,1+k), Q = q+k.

**Lemma 6.** (i) 2m(Σ) ≤ 1+k−(2/π)[(kq)^{1/2}+(q+k)arctan((k/q)^{1/2})]. If q ≥ 2k, then (1+k)m(Σ) ≤ 1/2.
(ii) n(Σ) := max_{Σ_2}u_Σ ≤ (q/π)[(ℓ/k)^{1/2}+arctan((k/ℓ)^{1/2})].
*Proof.* u_Σ at a point ξ is u_{hull Σ}(ξ)−E_ξu_{hull Σ}(X_τ), exit from Σ, by (F2). Let ξ ∈ Σ_1, x = ξ, y = ℓ−ξ. The exit distribution from Σ, restricted to the gap, is at least that from Σ_1, whose density at ℓ+w is π^{-1}(xy)^{1/2}(w(w+ℓ))^{−1/2}(y+w)^{−1}; and u_{hull Σ}(ℓ+w) = ((ℓ+w)(Q−w))^{1/2}, u_{hull Σ}(ξ) = (x(y+Q))^{1/2}. So
  u_Σ(ξ) ≤ (x(y+Q))^{1/2}−(xy)^{1/2}π^{-1}∫_0^k((Q−w)/w)^{1/2}dw/(y+w).
With w = Q sin²θ the integral is 2[τ arctan(τt_0)−arctan t_0], τ = ((y+Q)/y)^{1/2} ≥ 1, t_0 = (k/q)^{1/2}. Hence
 (6.1) u_Σ(ξ) ≤ (xy)^{1/2}V(τ), V(τ) = τ(1−(2/π)arctan(τt_0))+(2/π)arctan t_0.
V(1) = 1, V″(τ) = −(4/π)t_0(1+τ²t_0²)^{−2} < 0, and v := V′(1) = 1−(2/π)arctan t_0−(2/π)t_0/(1+t_0²) ∈ [0,1]. So V(τ) ≤ 1+v(τ−1) and
  u_Σ(ξ) ≤ (1−v)(xy)^{1/2}+v(x(y+Q))^{1/2} ≤ (1−v)ℓ/2+v(1+k)/2 = ½(ℓ+vQ),
because (xy)^{1/2} = u_{Σ_1} and (x(y+Q))^{1/2} = u_{hull Σ}. This is the bound (i) on Σ_1. On Σ_2 u_Σ is not larger than max_{Σ_1}u_Σ: the reflection in the centre of the gap maps Σ_2 into Σ_1, and in the half-plane that contains Σ_1 the function u_Σ is at least the reflected function, by the maximum principle.
Let r = k/q ≤ 1/2. The second claim in (i) follows from (2/π)[(kq)^{1/2}+(q+k)arctan r^{1/2}]−k ≥ k ≥ k/(1+k), that is from (1/π)[r^{−1/2}+(1+r^{−1})arctan r^{1/2}] ≥ 1. The left side is decreasing in r (the logarithmic derivative of (1+v²)v^{−2}arctan v is (v/arctan v−2)/(v(1+v²)) < 0 for v ≤ 1), and it is 1.037… at r = 1/2.
(ii) For ξ ∈ Σ_2 exchange the roles of the components: let y be the distance of ξ from the gap, x = q−y, and replace q by ℓ in t_0 and Q. (6.1) holds with t_0 = (k/ℓ)^{1/2}, and 1−(2/π)arctan(τt_0) = (2/π)arctan(1/(τt_0)) ≤ (2/π)/(τt_0). So V(τ) ≤ (2/π)(1/t_0+arctan t_0), and (xy)^{1/2} ≤ q/2. ∎

**6.3. Proof of Theorem 4.** By scaling |S| = |Σ| = 1; let k be the gap of Σ and q ≤ 1/2 the length of its shorter component, |hull S| ≤ 1+k.
*(1) k ≥ 1/4.* This is Theorem 2.
*(2) k < 1/4 and q ≥ 2k.* S lies in an interval of length 1+k. The one-interval bound with exchanged roles gives A(S,Σ) ≤ (1+k)m(Σ) ≤ 1/2 by Lemma 6(i).
*(3) k < 1/4 and q < 2k.* We use Theorem 3 with exchanged roles, for functions with spectrum in S and the set Σ. The one-interval bound for hull S gives A_η(Σ,S) ≤ (1+k)u_Σ(η) for η ∈ Σ, so B_2 = H := (1+k)n(Σ) is admissible, and ℓ(η) = H for b_1 < η ≤ b_1+q+k, ℓ = 0 elsewhere outside Σ_1. Put a = (1−q)/2 and write a point of Σ_1 as c_1+a cosφ, 0 < φ < π, where c_1 is the centre of Σ_1. Then u_{Σ_1} = a sinφ, and the harmonic measure of (b_1,b_1+q+k) at this point (exit from Σ_1) is
  ω(φ) = (2/π)arctan(T_0cot(φ/2)), T_0 = ((q+k)/(1+k))^{1/2} < 1.
Theorem 3 gives
 (6.2) A(S,Σ) ≤ max{H, max_φ(a sinφ+ω(φ)H)}.
Let ω_0 = ω(π/2) = (2/π)arctan T_0. For φ ≥ π/2 we have ω(φ) ≤ ω_0. For φ = π/2−χ, 0 ≤ χ < π/2, cot(φ/2) = tan(π/4+χ/2) =: c_χ, and dω/dχ = π^{-1}T_0(1+c_χ²)/(1+T_0²c_χ²) is increasing in χ, since T_0 < 1. So ω is convex in χ, and with ω → 1 for χ → π/2 we get ω ≤ ω_0+(2χ/π)(1−ω_0). Moreover cosχ ≤ 1−4χ²/π² on [0,π/2]. Therefore
  a sinφ+ωH ≤ a+ω_0H+(2/π)(1−ω_0)Hχ−4aχ²/π² ≤ a+ω_0H+(1−ω_0)²H²/(4a).
Since a = (1−q)/2, the right side is ≤ 1/2 if ω_0H+(1−ω_0)²H²/(2(1−q)) ≤ q/2. By Lemma 6(ii) H ≤ q𝔥 with 𝔥 = π^{-1}(1+k)[((1−q)/k)^{1/2}+arctan((k/(1−q))^{1/2})]. So it is enough that
 (6.3) E(q,k) := ω_0𝔥+q𝔥²(1−ω_0)²/(2(1−q)) ≤ 1/2 and q𝔥 ≤ 1/2 for 0 < k ≤ 1/4, 0 < q ≤ 2k.
With q = ρk and v = k^{1/2} we have ω_0𝔥 = (ω_0/v)(v𝔥), q𝔥² = ρ(v𝔥)², and ω_0/v, v𝔥 are continuous functions of (ρ,v) ∈ [0,2]×[0,1/2]. (6.3) was verified on this rectangle with ball arithmetic by two independent programs (code/cert22.py, 454 boxes; check63.py of the hostile auditor in `code_audit_E1/`, 65 boxes) [FIX E1-2]. The maximum of E is about .452 (at k → 0, q = 2k, where E → 2·3^{1/2}/π²+1/π² = .4523), and q𝔥 ≤ .421. This proves A(S,Σ) ≤ 1/2. ∎

*The consequence for pairs.* Let S and Σ have at most two components. If one of them is an interval, the claim is the theorem for one interval. Otherwise |hull S|/|S| ≤ |hull Σ|/|Σ| or conversely, and A(S,Σ) = A(Σ,S); so κ(S,Σ) = 2πA(S,Σ) ≤ π|S||Σ| for all pairs of fixed shapes. By Theorem 5(ii) of round 3 with M = N = 2 (uniformity is automatic) C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|}. ∎

*Remarks.* (1) In case (3) only |hull S| ≤ (1+k)|S| was used, and there is room: E ≤ .452 instead of .5. (2) Theorem 3 holds for any number of components of Σ and S. For instance let Σ = Σ_1∪P, where P lies on one side of Σ_1 at distance k, |P| = q, and P ⊂ (b_1+k,b_1+e). Then A(S,Σ) ≤ max{H, max_φ(a sinφ+ω_e(φ)H)} with H = |hull S|max_Pu_Σ and ω_e the harmonic measure of (b_1,b_1+e). (3) [numerical, code/testN.py] (1.4) was tested against exact values for 200 random pairs (S with ≤ 4 components, |S||Σ| = 9, …, 36): it was never violated.

## 7. Proofs of Theorems 6 and 7

If K = 1, (1.5) is the bound for one interval. Let K ≥ 2 and let k* be an index with the largest n̂_k. So n̂ = max_{k≠k*}n̂_k. Let F ∈ 𝓕(t), F = Σ_kF_k with frequencies in tΣ̂_k.

Let x_0 lie in the interior of J, ℓ = |J|−2|x_0−c| > 0; then J_0 = [x_0−ℓ/2,x_0+ℓ/2] ⊂ J ⊂ S. We may assume x_0 = 0. Take Σ^t and h_t from Lemma 3 for this ℓ; Σ^t_{(k)} is the part of Σ^t that belongs to the components of Σ in Σ̂_k, and max_{Σ^t_{(k)}}u_{Σ^t} = n̂_k.

**7.1. Auxiliary functions G^{(i)}, i ≠ k*.** There are R, C such that for large t the function h_t has zeros z_1 < … < z_{K+1} in [Rt,Rt+C], to the right of tΣ^t (θ_t(z) = z+O(1) and θ_t′(z) → 1 at ∞, uniformly in t). Let q(ξ) = Π_i(ξ−z_i). For i ≠ k* choose a real polynomial p_i(ξ) = Σ_{0≤ν<K}c_ν(ξ/t)^ν, max|c_ν| = 1, with the K−1 linear conditions
  ∫_{tΣ^t_{(k)}}h_tp_i/q dξ = 0 for k ∉ {k*,i}, and ∫_{tΣ^t}h_tp_i/q dξ = 0,
and put G^{(i)}(x) = ∫_{tΣ^t}h_t(ξ)p_i(ξ)q(ξ)^{-1}e(xξ)dξ, with the parts G^{(i)}_k (integral over tΣ^t_{(k)}). Then
 (i) *G^{(i)}(0) = 0, G^{(i)}_k(0) = 0 for k ∉ {k*,i}*, so G^{(i)}_i(0) = −G^{(i)}_{k*}(0).
 (ii) *|G^{(i)}(x)| ≤ C for x ∉ J_0.* The function h_tp_i/q is entire of type πℓ and O(|ξ|^{−2}) on ℝ; its Fourier transform vanishes off [−ℓ/2,ℓ/2]. So for x ∉ J_0, G^{(i)}(x) = −∫_{ℝ∖tΣ^t}h_tp_iq^{-1}e(xξ)dξ. There |h_t| ≤ 1, and |h_t/q| ≤ C/(1+|ξ−z_1|)^{K+1}, because the derivatives of ξ ↦ tθ_t(ξ/t) near Rt are bounded; |p_i| ≤ C(1+|ξ|/t)^{K−1}. So the integral is bounded.
 (iii) *|G^{(i)}_k(x)| ≤ Cte^{πtℓn̂_k} for x ∈ ℝ*, by Lemma 3.
 (iv) *|G^{(i)}_i(0)| ≥ e^{πtℓn̂_i−εt} for t ≥ t_0(ε).* h_t/q has constant sign on tΣ^t. So p_i has a zero in the hull of tΣ^t_{(k)} for each k ∉ {k*,i}; these are K−2 zeros, there is at most one more, and all zeros are real. Hence for one index j ∈ {k*,i} no zero lies in the hull of tΣ^t_{(j)}. Let η_j ∈ Σ^t_{(j)} be a point with u_{Σ^t}(η_j) = n̂_j. It has a distance ≥ c_1 > 0 from the ends of its component, so all zeros of p_i(tη) have a distance ≥ c_1 from η_j; since max|c_ν| = 1, |p_i(tη)| ≥ c_2 > 0 for |η−η_j| ≤ c_1/2. As h_tp_i/q has a constant sign on tΣ^t_{(j)} and |q| ≤ Ct^{K+1} there, |G^{(i)}_j(0)| ≥ e^{πtℓn̂_j−εt}. By (i) |G^{(i)}_i(0)| = |G^{(i)}_j(0)|, and n̂_j ≥ n̂_i.

**7.2. The determinant.** Let W(x) be the determinant of the K×K matrix with the rows (F_k(x))_k and (G^{(i)}_k(x))_k, i ≠ k*. In each product of its expansion the K factors have frequencies in the K different sets; so for large t the spectrum of W lies in an interval of length ≤ t(|Σ̂|+ε).

*Off S.* Add all columns to the column k*. It becomes (F, (G^{(i)})_i), and by (2.1) and (ii) its entries are bounded on ℝ∖S. Expand along this column. The minor that belongs to F is, by (iii), at most Ct^K exp(πtℓΣ_{k≠k*}n̂_k). A minor that belongs to G^{(i)} contains the row of F; by Lemma 2 (J′ = hull S) and (iii) each of its products is, with some k_1 ≠ k*, at most
  C t^K exp(πt|hull S|n̂_{k_1}+εt+πtℓΣ_{k≠k*,k_1}n̂_k) ≤ Ct^K exp(πtℓΣ_{k≠k*}n̂_k+πt(|hull S|−ℓ)n̂+εt).
So log|W| ≤ πt[ℓΣ_{k≠k*}n̂_k+(|hull S|−ℓ)n̂]+2εt on ℝ∖S for large t, and by (F3)
 (7.1) log|W(0)| ≤ πt[ℓΣ_{k≠k*}n̂_k+(|hull S|−ℓ)n̂+(|Σ̂|+ε)u_S(0)]+2εt.

*At x_0 = 0.* After the same column operation the column k* is (F(0),0,…,0), and the matrix (G^{(i)}_k(0))_{i,k≠k*} is diagonal. By (iv)
 (7.2) log|W(0)| = log|F(0)|+Σ_{i≠k*}log|G^{(i)}_i(0)| ≥ log|F(0)|+πtℓΣ_{i≠k*}n̂_i−Kεt.
(7.1) and (7.2) give log|F(0)| ≤ πt[|Σ̂|u_S(0)+(|hull S|−ℓ)n̂]+C_Kεt, which is (1.5).

*Uniformity in x_0.* For x_0 near the ends of J, (1.5) follows from A_{x_0} ≤ |hull Σ|u_S(x_0) up to ε. For the other x_0 we may replace ℓ by the next smaller number of a finite set; then only finitely many functions h_t are used, and the constants do not depend on x_0. ∎

**7.3. Proof of Theorem 7.** Let F ∈ 𝓕(t), F = F_I+F_{Σ′}. Lemma 2 with J′ = hull S gives log|F_{Σ′}| ≤ B_t := πt|hull S|max_{Σ′}u_Σ+εt+C on ℝ. On ℝ∖S we have |F_I| ≤ 1+|F_{Σ′}|. The spectrum of F_I lies in the interval tI. By (F3) log|F_I| ≤ log(1+e^{B_t})+πt|I|u_S. So on S log|F| ≤ πt(|I|u_S+|hull S|max_{Σ′}u_Σ)+εt+C. ∎

## 8. Proofs of Corollaries 8 and 9

*Proof of Corollary 8.* The one-interval bound for hull Σ and Theorem 5 give A(S,Σ) ≤ R(Σ)m(S); with exchanged roles A(S,Σ) ≤ R(S)m(Σ). So A(S,Σ)² ≤ R(Σ)m(S)R(S)m(Σ) = π(S)π(Σ)(|S||Σ|/2)². ∎

*Proof of Corollary 9.* Let E be such a set, with N components of length 1 and gaps γ. We show: either A(S,E) ≤ |S||E|/2 for every finite union S, or π(E) ≤ 1. By symmetry and Corollary 8 this is enough. For N = 1 and N = 2 we have R(E) = |E|, and π(E) ≤ 1 by (F1). Let N ≥ 3 and c = γ/(1+γ).
The function log cot(πc/4)−(πN/2)(1−c) is convex on (0,1) and 0 at c = 1. At c_0 = 1/(4N) it is ≤ log(16N/π)−(πN/2)(1−1/(4N)) < 0. So it is ≤ 0 on [c_0,1], and for c ≥ c_0 Corollary 1 gives the first alternative.
Let c < c_0. Then γ < 1/(4N−1) and (N−1)γ < 1/4. Let L = N+(N−1)γ = |hull E|; the hull is (0,L), u_{(0,L)}(x) = (x(L−x))^{1/2}. We have to show m(E) ≤ N²/(2L); as L/2−N²/(2L) ≤ L−N = (N−1)γ, it is enough that m(E) ≤ L/2−(N−1)γ. Let u_E(x) = m(E), x in the component I. If I is the first or the last component and x lies in its outer half, then m(E) ≤ u_{(0,L)}(x) ≤ (½(L−½))^{1/2} < N²/(2L) (N ≥ 3, L < N+1/4). Otherwise there is a gap Q of E next to the half of I that contains x; let ϱ ≤ 1/2 be the distance of x from Q. By (F2) m(E) = u_{(0,L)}(x)−E_xu_{(0,L)}(X_τ). The distribution of X_τ on Q (exit from E) is at least that of the exit point from I, so
  P_x(X_τ ∈ Q) ≥ (1/π)∫_0^γ(ϱ(1−ϱ)/(w(1+w)))^{1/2}dw/(ϱ+w) ≥ (2/π)(2(1+γ))^{−1/2}arctan((γ/ϱ)^{1/2}) ≥ .55γ^{1/2}.
On Q u_{(0,L)} ≥ (L−1)^{1/2} ≥ (N−1)^{1/2}. Hence m(E) ≤ L/2−.55((N−1)γ)^{1/2} ≤ L/2−(N−1)γ, because (N−1)γ < 1/4 < .55². ∎


## 9. Proof of the Main Theorem

Let |S| = |Σ| = 1, S a finite union, Σ = Σ_1∪Σ_2 two intervals with gap k, |Σ_2| = q ≤ 1/2, B = 1+k = |hull Σ|, n = max_{Σ_2}u_Σ, m = m(S), d = 1−2m ∈ [0,1). If S is an interval the claim is the theorem for one interval, and for k ≥ 1/4 it is Theorem 2. So let k < 1/4, and let S have at least two components. Throughout
  a(D) = 2(D(1+D))^{1/2}/(1+2D) = (1−(1+2D)^{−2})^{1/2}, D ≥ 0;
a is increasing and concave, a(0) = 0, hence subadditive; a < 1.

**9.1. Three criteria.** For the hull I of some consecutive components of S let λ_I = max_{S∖I}u_S (0 if S ⊂ I), and H(S) = min_I(|I|n+Bλ_I). By Theorem 7 with exchanged roles
 (9.1) A_η(Σ,S) ≤ |I|u_Σ(η)+Bλ_I, η ∈ Σ; hence A_η(Σ,S) ≤ H(S) for η ∈ Σ_2.
Let a_0 = (1−q)/2, ρ = ((q+k)/(1+k))^{1/2}, ω(φ) = (2/π)arctan(ρ cot(φ/2)) and H_N = min_{0<φ<π}(½−a_0sinφ)/ω(φ); φ → 0 shows H_N ≤ 1/2. *We have A(S,Σ) ≤ 1/2 in each of the following cases:*
 (A) d ≥ k/(1+k);  (B) H(S) ≤ q+(1−q)d;  (N) H(S) ≤ H_N.
*Proof.* (A) The one-interval bound for hull Σ gives A(S,Σ) ≤ Bm = ½B(1−d).
(N) Let ξ = c+a_0cosφ ∈ Σ_1, c the centre of Σ_1, and let Σ_2 lie to the right of Σ_1. In Theorem 3 we may take ℓ = H(S) between Σ_1 and the far end point of Σ_2, and ℓ = 0 elsewhere. We have u_{Σ_1}(ξ) = a_0sinφ, and the probability that X_τ lies between Σ_1 and that end point is ω(φ) (case (3) in 6.3). So A_ξ(Σ,S) ≤ a_0sinφ+ω(φ)H(S) ≤ 1/2. On Σ_2 A_η(Σ,S) ≤ H(S) ≤ 1/2.
(B) Let F ∈ 𝓕(t), F = F_1+F_2. Let f = F1_S; then f^ = −(F1_{ℝ∖S})^ a.e. off tΣ, so ∫_{ℝ∖tΣ}|f^|² ≤ 1, and |f^(tη)|² ≤ Ce^{2πt(H(S)+ε)} for η ∈ Σ_2 by (9.1). As in Lemma 2, |F_2| ≤ ∫_{tΣ_2}|f^|+(tq)^{1/2}, so sup_ℝlog|F_2| ≤ πt(H(S)+o(1)). In Section 5 we have h ≤ b_2+log 2 on ℝ∖S_r by (5.1), so E_{x_*}h(X_τ) ≤ πt(H(S)+o(1)) in (5.2). With the result of Case 1 there we get A(S,Σ) ≤ max{m, (1−q)m+½H(S)}, and (1−q)(1−d)+H(S) ≤ 1 is (B). ∎

**9.2. What is to be excluded.** *Assume from now on that A(S,Σ) > 1/2.* We derive a contradiction. Let x_0 ∈ S be a point with u_S(x_0) = m. For x ∈ S let g(x) be the total length of the gaps of S between x_0 and x; g is constant on every component. For λ > 0 let r(λ) be the maximum of g(x) over all x ∈ S to the right of x_0 with u_S(x) ≥ λ (0 if there is none), and l(λ) the same on the left. Let I be the smallest interval that contains the component of x_0 and all components of S that meet {u_S ≥ λ}. Then λ_I ≤ λ and |I| ≤ 1+r(λ)+l(λ). So by 9.1
  d < k/(1+k), and (1+r(λ)+l(λ))n+Bλ > max{H_N, q+(1−q)d} for all λ > 0.
Here n may be replaced by a larger number n⁺ and H_N by a smaller number H⁻. Let z(d) = max{H⁻, q+(1−q)d}/n⁺−1. Then
 (9.2) for 0 < D < z(d) and λ = (z(d)−D)n⁺/B we have r(λ)+l(λ) > D.
So S has points with large u_S far away from x_0. This makes d large. The rest is a quantitative form of this statement; it concerns only the functions u_S.

**9.3. Moving components.** In 9.3–9.6 S is any finite union.

**Lemma 7 (contraction).** Let S, S′ be finite unions, T : S → S′ a bijection up to end points that is a translation on every component of S, and |Tx−Ty| ≤ |x−y|. Then u_S ≤ u_{S′}∘T.
*Proof.* Let Λφ(x) = lim_{ε→0}π^{-1}[2φ(x)/ε−∫_{|y−x|>ε}φ(y)(x−y)^{−2}dy]; then Λu_S = 1 on S. Let v = u_{S′}∘T on S and v = 0 off S. For x in the interior of S
  Λv(x)−(Λu_{S′})(Tx) = π^{-1}∫_Su_{S′}(Ty)[(Tx−Ty)^{−2}−(x−y)^{−2}]dy ≥ 0.
So Λv ≥ 1 = Λu_S on S and v = u_S = 0 off S; by the maximum principle v ≥ u_S. ∎

If T removes all gaps, S′ is an interval of length |S|. For |S| = 1 this gives, with s = |S∩(y,∞)|,
 (9.3) u_S(y)² ≤ s(1−s) ≤ s, y ∈ S.

**Lemma 8 (convexity).** Let S_σ = S⁰∪(Q+σ), where S⁰ and Q are finite unions and σ runs through an interval in which Q+σ does not meet S⁰. Then σ ↦ u_{S_σ}(x), x ∈ S⁰, and σ ↦ u_{S_σ}(y+σ), y ∈ Q, are log-convex, hence convex.
*Proof.* Let G⁰, G^Q be the Green operators of Λ on S⁰ and Q and (K_σw)(x) = π^{-1}∫_Qw(y)(x−y−σ)^{−2}dy. The two restrictions of u_{S_σ} satisfy u⁰ = G⁰1+G⁰K_σu^Q, u^Q = G^Q1+G^QK_σ^*u⁰, and u_{S_σ} is the sum of the Neumann series: the partial sums increase and are ≤ u_{S_σ}, and the remainders decrease to a bounded solution w ≥ 0 of the homogeneous equations, that is Λw = 0 on S_σ, w = 0 off S_σ, so w = 0. Its terms are integrals of products of positive functions that do not depend on σ and of factors (x−y−σ)^{−2}, which are log-convex in σ. Products, sums and integrals of log-convex functions are log-convex. ∎

*Merging.* Let x_1 < … < x_J be marked points of S in different components, w_i ≥ 0 and Φ(S) = Σ_iw_iu_S(x_i). (a) A component without marked point between two marked ones can be moved, the others being fixed, to one of its two neighbours until it touches it, without decreasing Φ in the limit: by Lemma 8 Φ is convex in the position. When the gap closes, u_{S_σ} is at most u of the union of S_σ and the small gap, which tends to u of the merged set by (F4). (b) If there are components to the left of x_1 or to the right of x_J without a marked point, the one next to the marked component, together with everything beyond it, can be moved inwards until it touches its neighbour; this is a contraction. The numbers |S| and the total gap lengths between marked points do not change. After finitely many steps S has exactly J components, each contains one x_i, and Φ has not decreased. (c) By Lemma 7 gaps may be shortened before this, too.

**9.4. The three-point inequality.** Let p ∈ (0,1), r > 0, and let C_*, P be intervals of lengths 1−p and p, with C_* to the left of P at distance r; U = u_{C_*∪P}. For y ∈ P let v = dist(y,C_*). Put
  J_r(p) = π^{-1}∫_PU(y)(1−p)/(2v(v+1−p))dy, f_r(p) = ½p−J_r(p), f_r(0) = 0.

**Lemma 9.** Let |S| = 1.
(i) If S = P_L∪C∪P_R with gaps l between P_L and C, r between C and P_R (P_L or P_R may be empty), then u_S ≤ ½−f_l(|P_L|)−f_r(|P_R|) on C.
(ii) f_r(p) ≥ a(r)max_PU for all p ∈ (0,1), if r ≥ 1/10.
(iii) f_{1/10}(p) ≥ .4p for 0 < p < 1, and f_{1/10}(p) ≥ ½p(1−2.08p) for 0 < p ≤ 1/16.
(iv) *Three points:* let y_L < x < y_R be points of S and let l, r ≥ 1/10 be the total lengths of the gaps of S between y_L and x, x and y_R. Then
 (9.4) u_S(x)+a(l)u_S(y_L)+a(r)u_S(y_R) ≤ ½. The term with y_L or y_R may be omitted.
*Proof of (i).* For an interval (α,β) of length c and y outside, v = dist(y,(α,β)), the exit density at y of X_τ started at x ∈ (α,β) is
 (9.5) π^{-1}((x−α)(β−x))^{1/2}(v(v+c))^{−1/2}|y−x|^{−1} ≤ π^{-1}c/(2v(v+c));
the bound is the maximum over x. Let c = |C|, x ∈ C. By (F2) u_S(x) = u_C(x)+E_x[u_S(X_τ)] (exit from C), u_C ≤ c/2. Let p = |P_R|. If P_L is moved to C, C and P_L form an interval of length 1−p at distance r from P_R; by Lemma 7 u_S ≤ U on P_R. Since c ≤ 1−p and c/(v+c) increases in c, the part of the expectation on P_R is ≤ J_r(|P_R|). The same on the left. So u_S(x) ≤ ½c+J_r(|P_R|)+J_l(|P_L|), and c = 1−|P_L|−|P_R|. ∎

*Proof of (iv) from (i), (ii).* By merging, with the weights 1, a(l), a(r), we may assume S = P_L∪C∪P_R as in (i), with x ∈ C, y_L ∈ P_L, y_R ∈ P_R. As above u_S ≤ U on P_R. So a(r)u_S(y_R) ≤ f_r(|P_R|), the same on the left, and (i) gives (9.4). ∎

*Proof of (ii), first part.* Let c = 1−p. For an interval of length ℓ and a point at distance v from it, w = distance from this point,
 (9.6) π^{-1}∫u/w = v+ℓ/2−(v(v+ℓ))^{1/2}, π^{-1}∫u/w² = (v+ℓ/2)(v(v+ℓ))^{−1/2}−1 (u = u of the interval).
Let K = sup_PU/u_P, K_C = sup_{C_*}U/u_{C_*}. By (F2) and (9.5), with |y−s| ≥ w = dist(s,P),
  U(y)/u_P(y) = 1+π^{-1}∫_{C_*}U(s)(w(w+p))^{−1/2}|y−s|^{−1}ds ≤ 1+K_CX_0, X_0 = π^{-1}∫_{C_*}u_{C_*}w^{−3/2}(w+p)^{−1/2}ds,
and K_C ≤ 1+KZ_0, Z_0 = π^{-1}∫_Pu_Pv^{−3/2}(v+c)^{−1/2}dy. Put
  m̂ = ½[((r+c)(1+r))^{1/2}−(r(r+p))^{1/2}], n̂ = ½[((r+p)(1+r))^{1/2}−(r(r+c))^{1/2}].
By Cauchy–Schwarz, (9.6) and 1/(w(w+p)) = p^{-1}(1/w−1/(w+p))
  X_0² ≤ X² := [(r+c/2)(r(r+c))^{−1/2}−1]·(2/p)(n̂−½p), Z_0² ≤ Z² := [(r+p/2)(r(r+p))^{−1/2}−1]·(2/c)(m̂−½c).
If XZ < 1, then K ≤ (1+X)/(1−XZ), K_C ≤ (1+Z)/(1−XZ). In the same way, with (9.5) and (9.6),
 (9.7) J_r(p) ≤ K·π^{-1}∫_Pu_P·½(1/v−1/(v+c))dy = K(m̂−½c), max_PU ≤ ½p+K_C(n̂−½p).

*Exact formulas.* Let 0 < γ < π/2, cosγ = 1/(1+2r), β = γ/2. So a(r) = sinγ, r = sin²β/cosγ, 1+r = cos²β/cosγ. The function sinψ sin(ψ+γ)/cosγ increases from 0 to 1 on [0,Γ], Γ = π/2−γ. Let ψ be the point where it is p, and θ = ψ+γ. Then c = cosψcosθ/cosγ, r+p = sin²(ψ+β)/cosγ, r+c = cos²(ψ+β)/cosγ, and therefore
 (9.8) m̂ = cosθ/(2cosγ), n̂ = sinψ/(2cosγ), ½c = m̂cosψ, ½p = n̂sinθ, **m̂+a(r)n̂ = ½cosψ.**
By (9.7), f_r(p)−a(r)max_PU ≥ ½−m̂−a(r)n̂−(K−1)(m̂−½c)−a(r)(K_C−1)(n̂−½p). With (9.8) this is ½(1−cosψ)(1−Φ), where
 (9.9) Φ = (K−1)cosθ/cosγ+tanγ·(K_C−1)(1−sinθ)cot(ψ/2).
So (ii) follows from Φ ≤ 1, K and K_C being replaced by their bounds.
*Bound for Φ.* Let s = sinγ = a(r), X_* = (1−s)/s. The first factor of X² is ½(t+1/t)−1 with t = cos(ψ+β)/sinβ ∈ [1,cotβ], hence ≤ ½(cotβ+tanβ)−1 = X_*; the first factor of Z² is the same with t = sin(ψ+β)/sinβ ∈ [1,cotβ]. The second factors are (1−sinθ)/sinθ and (1−cosψ)/cosψ by (9.8). We have sinθ ≥ s, cosψ ≥ cosΓ = s, and sinθcosψ = ½(sin(θ+ψ)+s) ≥ s, because γ ≤ θ+ψ ≤ π−γ. With 1−sinθ = 2sin²((Γ−ψ)/2), 1−cosψ = 2sin²(ψ/2) and sin(ψ/2)sin((Γ−ψ)/2) ≤ sin²(Γ/4) we get
  X ≤ X_*, XZ ≤ X_*·2sin²(Γ/4)/(sinθcosψ)^{1/2} ≤ Y := (1−s)(1−((1+s)/2)^{1/2})s^{−3/2}.
Also Z cot(ψ/2) ≤ (X_*(1+cosψ)/cosψ)^{1/2} ≤ (X_*(1+s)/s)^{1/2} = cotγ. Since K−1 = (X+XZ)/(1−XZ), K_C−1 = Z(1+X)/(1−XZ), cosθ ≤ cosγ and 1−sinθ ≤ 1−s,
  Φ ≤ (X_*+Y)/(1−Y)+(1−s)(1+X_*)/(1−Y) = (2X_*+Y)/(1−Y).
This is ≤ 1 if X_*+Y ≤ ½. The left side decreases in s, and at s = .69 it is .4493+.0437 = .4930. So Φ ≤ 1 for s ≥ .69 (r ≥ 1/5 is enough). For .55 ≤ s ≤ .69 (r ≥ 1/10 gives s ≥ .552) the inequality Φ < .9 for the elementary function (9.9), 0 < ψ < Γ, was verified with ball arithmetic (code/cert3p.py, 138 boxes, less than a second); XZ ≤ .086 there. ∎

*Proof of (iii).* By (9.7), (9.8) J_r(p) ≤ ½pχ, χ = K·(m̂−½c)/(½p) = K cotθ tan(ψ/2). For r = 1/10 the inequalities χ ≤ .2 for 0 < ψ < Γ and χ ≤ 2.08p for p ≤ 1/16 are verified with ball arithmetic (code/cert_const.py; one variable, 76 intervals). ∎

*Remarks.* (1) By (9.8) the inequality max_{C_*}u+a(r)max_Pu ≤ ½ would be an identity up to the factor cosψ if u on the two intervals were given by the first iteration. [numerical] (9.4) seems to be true for all l, r > 0; a(r) is the best factor (p → 0). (2) For p → 0 one has max_PU ~ p/(2a(r)): the short interval P feels C_* through the factor 1/a(r).

**9.5. Small gaps.**

**Lemma 10.** Let |S| = 1, u_S(x_0) = ½(1−d), and let y ∈ S, g(y) > 0 (total gap length between x_0 and y). Then d ≥ 8min(g(y),1/10)u_S(y)².
*Proof.* Let y be to the right of x_0, r′ = min(g(y),1/10), s = |S∩(y,∞)|; s ≥ u_S(y)² by (9.3). Shorten the gaps between x_0 and y to the total length r′, and move the components to the left of x_0 and to the right of y inwards. Then merge the components between x_0 and y (marked points x_0, y, weights 1, 0). We get S′ = C∪Q with gap r′, x_0 ∈ C, |Q| =: p ≥ s and u_S(x_0) ≤ u_{S′}(x_0). Let ζ(ϱ) be the value at x_0 of the function u if Q is moved so that the gap is ϱ. By Lemma 8 ζ is convex on (0,∞); limsup_{ϱ→0}ζ ≤ ½, and ζ(1/10) ≤ ½−.4p by Lemma 9(i), (iii). So ζ(r′) ≤ ½−10r′·.4p, and ½(1−d) ≤ ½−4r′s. ∎

**9.6. Two levels.** Let ã(x) = a((min(x,3)−1/50)^+) and L(d) = 1−2.6d−20d².

**Lemma 11.** Let |S| = 1, u_S(x_0) = m(S) = ½(1−d), d ≤ 1/21, λ_1 > λ_2 > 0, r_i = r(λ_i), l_i = l(λ_i) (9.2). Then
 (9.10) d ≥ 2L(d)[λ_1ã(r_1−1/10)+λ_2ã(r_2−r_1−1/10)+λ_1ã(l_1−1/10)+λ_2ã(l_2−l_1−1/10)].
If r_i+l_i ≥ D_i, D_1 ≥ .24, D_1+.24 ≤ D_2 ≤ 3, then
 (9.11) d ≥ 2L(d)·min{λ_1a(D_1−.24)+λ_2a(D_2−D_1−.24), λ_1a(D_2−.48)}.
*Proof. (a) Far masses.* Let P_R, P_L be the measures of the sets of points x ∈ S to the right and to the left of x_0 with g(x) ≥ 1/10. *Then P_R+P_L ≤ P := 1.25d and (1−2.6d)(P_R+P_L) ≤ d.* We shorten the gaps so that the points with g ≥ 1/10 form on each side an interval at total gap distance exactly 1/10 from x_0 (if P_R = 0, all components on the right are moved to touch each other and the component of x_0; the same for P_L), and merge the components in between (marked point x_0, weight 1, the two far intervals kept fixed). We get S′ = Q_L∪C∪Q_R with gaps 1/10, x_0 ∈ C, |Q_R| ≥ P_R, |Q_L| ≥ P_L and u_S(x_0) ≤ u_{S′}(x_0). By Lemma 9(i) ½d ≥ f(|Q_R|)+f(|Q_L|), f = f_{1/10}. By (iii) first .4(|Q_R|+|Q_L|) ≤ ½d; so |Q_R|+|Q_L| ≤ 1.25d < 1/16, and then ½d ≥ ½(1−2.08·1.25d)(|Q_R|+|Q_L|).
*(b) Windows.* Let e_1 = 12.5P² and e_2(x) = P²/(8x^{3/2}(x+1−P)^{1/2}). *Let y ∈ S, y > x_0, 1/10 ≤ α < g(y), g(y)+1/10 ≤ α′ ≤ ∞, and W = {x ∈ S : x > x_0, α < g(x) ≤ α′}. Then for x = g(y)−α*
 (9.12) (1−e_1)ã(x)u_S(y) ≤ ½|W|.
On the right of x_0 we remove the gaps up to the gap distance α, and all gaps to the left of x_0: so the points with g ≤ α and those to the left of x_0 form an interval C_0. If there are points with g > α′, we shorten the gaps beyond α′ so that these points form an interval F_0 at gap distance α′−g(y) ≥ 1/10 from y; otherwise the components to the right of y are moved to y. All this is a contraction. Then we merge (marked point y) the components between C_0 and y, and between y and F_0. We get C∪Q∪F (F may be empty) with y ∈ Q, |Q| ≤ |W|, dist(C,Q) = x, dist(Q,F) ≥ 1/10, |Q|+|F| ≤ P, |C| ≥ 1−P, and u_S(y) ≤ u(y), u the function of the new set. Let K = max(sup_Qu/u_Q, sup_Fu/u_F), K_C = sup_Cu/u_C. As in the proof of Lemma 9(ii), but with the kernel bounded by w^{−2},
  sup_Qu/u_Q ≤ 1+π^{-1}∫_{C∪F}u w^{−2} ≤ 1+K_C(1/a(x)−1)+12.5|F|²K ≤ K_C/a(x)+e_1K;
here (9.6) and |C| ≤ 1 were used for C, and dist ≥ 1/10, ∫_Fu ≤ (π/8)|F|²K for F. The same bound holds for F. Moreover K_C ≤ 1+π^{-1}∫_{Q∪F}u v^{−3/2}(v+|C|)^{−1/2} ≤ 1+e_2(x)K, v = dist(·,C) ≥ x. Hence K[(1−e_1)a(x)−e_2(x)] ≤ 1, and u(y) ≤ ½|Q|K gives [(1−e_1)a(x)−e_2(x)]u_S(y) ≤ ½|W| if the bracket is positive. For P ≤ .0596 (d ≤ 1/21) and 1/50 ≤ x ≤ 3 the bracket is ≥ (1−e_1)a(x−1/50) (code/cert_const.py); it increases in x, so it is ≥ (1−e_1)ã(x) for all x ≥ 1/50. For x < 1/50 (9.12) is trivial.
*(c) One side.* We claim (1−e_1)[λ_1ã(r_1−1/10)+λ_2ã(r_2−r_1−1/10)] ≤ ½P_R. Let u_S(y_i) ≥ λ_i, g(y_i) = r_i. If r_2−r_1 ≤ 1/10, the second term is 0, and (9.12) for y_1 with α = 1/10, α′ = ∞ gives the claim (if also r_1 ≤ 1/10, there is nothing to prove). If r_2−r_1 > 1/10 and r_1 > 1/10, we use (9.12) for y_1 with α = 1/10, α′ = r_1+1/10, and for y_2 with α = r_1+1/10, α′ = ∞; the two windows are disjoint and contained in {g ≥ 1/10}. If r_2−r_1 > 1/10 and r_1 ≤ 1/10, the first term is 0; we use (9.12) for y_2 with α = 1/10, α′ = ∞, and ã(r_2−1/10) ≥ ã(r_2−r_1−1/10).
The same holds on the left. With (a), d ≥ 2(1−2.6d)(1−e_1)[…], and (1−2.6d)(1−12.5(1.25d)²) ≥ L(d). This is (9.10).
*(d) Proof of (9.11).* For all real x, y we have ã(x)+ã(y) ≥ a((min(x+y,3)−1/25)^+): for x, y ≥ 1/50 by subadditivity and monotonicity of a, and for x < 1/50 because x+y−1/25 ≤ y−1/50. Let w = r_1+l_1 ≥ D_1, w_2 = r_2+l_2 ≥ D_2. The bracket in (9.10) is at least
  Ψ(w) = λ_1a((min(w−1/5,3)−1/25)^+)+λ_2a((min(w_2−w−1/5,3)−1/25)^+).
For w ≥ D_2−.24 the first term is ≥ λ_1a(D_2−.48), since D_2 ≤ 3. For D_1 ≤ w ≤ D_2−.24 we have Ψ(w) ≥ λ_1a(w−.24)+λ_2a(D_2−w−.24), a concave function of w; so it is at least the smaller one of its values at w = D_1 and w = D_2−.24. ∎

*Test* [numerical, no part of the proof] (code/testL.py): for 86000 random sets S with 2 to 7 components (35000 with d ≤ 1/21) the quotients of the two sides in (9.4), in Lemma 10, in (a) and in (9.10) were at least 1.0000, 6.7, 1.0000, 1.0017.

**9.7. Consequences for the set S of 9.2.** Put
  M_1(z) = max{(z−D)a(D−1/10) : 1/5 ≤ D ≤ z},
  M_2(z) = max min{(z−D_1)a(D_1−.24)+(z−D_2)a(D_2−D_1−.24), (z−D_1)a(D_2−.48)} over .24 ≤ D_1, D_1+.24 ≤ D_2 ≤ min(z,3)
(0 if there is no such D). M_1, M_2 and M_1(z)/z, M_2(z)/z are nondecreasing, and strictly increasing where they are positive, because (z−D)/z is strictly increasing in z for fixed D > 0.
 (9.13) *One level:* d ≥ 2(n⁺/B)M_1(z(d)), and d ≥ .8min(1,5D)((z(d)−D)n⁺/B)² for 0 < D < z(d).
 (9.14) *Two levels:* if k ≤ 1/20, then d ≥ 2L_0(n⁺/B)M_2(z(d)), L_0 = L(k/(1+k)).
*Proof.* Let λ be as in (9.2), r = r(λ), l = l(λ), r+l > D. If D ≥ 1/5 and l, r ≥ 1/10, then (9.4) gives ½d ≥ λ(a(l)+a(r)) ≥ λa(D). If one of them is < 1/10, the other one is > D−1/10 ≥ 1/10, and (9.4) with this point alone gives ½d ≥ λa(D−1/10). This is the first bound. For the second, one of l, r is > D/2, and Lemma 10 gives d ≥ 8min(D/2,1/10)λ². For (9.14) apply (9.11) with λ_i = (z(d)−D_i)n⁺/B (if D_2 = z(d), by continuity); d < k/(1+k) ≤ 1/21 and L(d) ≥ L_0. ∎

**9.8. Explicit bounds for n and H_N.** Let τ = q/k.

**Lemma 12.** (i) Let X, Z, γ, ψ, θ be the numbers of 9.4 for p = q, r = k. If XZ < 1, then n ≤ ½q(1+K_C(1−sinθ)/sinθ), K_C = (1+Z)/(1−XZ).
(ii) Let Σ_2 = (0,q), Σ_1 = (q+k,1+k), U(y) = (y(B−y))^{1/2}. For 0 < y < q
  u_Σ(y) ≤ U(y)−(q(B−q))^{1/2}·𝒫(y), 𝒫(y) = log[(1+(1−s²)^{1/2})/(w+(w²−s²)^{1/2})]/log[(1+(1−s²)^{1/2})/s],
  s = tanh A, w = tanh(A+b), A = ⅛log[(1+1/τ)(1+k/(1−q))], b = ¼log[(q/y)(B−y)/(B−q)]. The function 𝒫 increases with y.
(iii) If q ≤ .06, then H_N ≥ (q/(2ω_0))(1−1.022q/(1−q)), ω_0 = (2/π)arctan ρ.
*Proof.* (i) is (9.7) with (9.8).
(ii) U = u_{hull Σ}. By (F2) u_Σ(y) = U(y)−E_y[U(X_τ); X_τ ∈ gap] (exit from Σ), and U ≥ min(U(q),U(q+k)) = U(q) = (q(B−q))^{1/2} on the gap, since U is concave and U(q+k)²−U(q)² = k(1−2q) ≥ 0. Let Y(z) = (z/(B−z))^{1/2}, D_0² = Y(q)Y(q+k). The map z ↦ (D_0−Y(z))/(D_0+Y(z)) maps D_{hull Σ} conformally onto the unit disc, (0,B) onto (−1,1), and the gap onto [−s,s]; y goes to w. (Write Y = exp(½log(z/(B−z))).) So P_y(X_τ ∈ gap) is the value at w of the harmonic function in the disc minus [−s,s] with boundary values 1 on [−s,s] and 0 on the circle. Let ℒ(ζ) = log|ζ/s+(ζ²/s²−1)^{1/2}| (> 0 off [−s,s], = 0 on it). For |ζ| = 1, 2s coshℒ = |ζ−s|+|ζ+s| ≥ 2, since (|ζ−s|+|ζ+s|)² = 2(1+s²)+2|ζ²−s²| ≥ 4. So ℒ ≥ ℒ_0 := arcosh(1/s) on the circle, and by the maximum principle the probability is ≥ 1−ℒ(w)/ℒ_0 = 𝒫(y).
(iii) With φ = π/2−x the quotient is N(x)/ω, N = ½(1−cos x)+½q cos x, and ω = (2/π)arctan(ρ c(x)), c(x) = tan(π/4+x/2). For x ≤ 0 N/ω is not smaller than at −x. Let 0 ≤ x < π/2. As c ≥ 1, ω ≤ min(1,ω_0c(x)). *x ≤ ½:* 1/c(x) = tan(π/4−x/2) ≥ 1−x (convexity) and 1−cos x ≥ .4895x². With κ = .4895(1/q−1), N ≥ ½q(1+κx²), and (1+κx²)(1−x) ≥ 1−x+½κx² ≥ 1−1/(2κ) ≥ 1−1.022q/(1−q). *½ ≤ x ≤ 1.3:* N/ω ≥ (1−cos x)/(2ω_0c(x)) ≥ .07/(2ω_0) ≥ q/(2ω_0). *x ≥ 1.3:* N/ω ≥ ½(1−cos 1.3) > .36, while q/(2ω_0) ≤ .23 for q ≤ .06, k ≤ 1/4. ∎

[numerical] The smaller one of the two bounds for n is at most 1.12n for all q, k.

**9.9. End of the proof for q ≤ 10⁶k.** Let (M,L_0) = (M_1,1) or, if k ≤ 1/20, (M_2,L(k/(1+k))). Let n⁺ ≥ n, H⁻ ≤ H_N, z_N = H⁻/n⁺−1 > 0 and d_N = 2L_0(n⁺/B)M(z_N). *We have a contradiction if one of the following holds:*
 (α) d_N ≥ k/(1+k);
 (β) d_N > max{0, (H⁻−q)/(1−q)} [FIX E1-5: the proof divides by d_N; the programs check this condition], and either n⁺ ≥ q, or 2L_0(n⁺/B)M(z(d)) > d for all d ∈ [d_N,k/(1+k)).
*Proof.* By 9.7 d ≥ 2L_0(n⁺/B)M(z(d)) ≥ d_N, since z(d) ≥ z_N. With d < k/(1+k) this excludes (α). In case (β) q+(1−q)d > H⁻, so z(d) = (q+(1−q)d)/n⁺−1, and z(d_N) > z_N. The quotient
  2L_0(n⁺/B)M(z(d))/d = (2L_0/B)·(M(z(d))/z(d))·[(1−q)+(q−n⁺)/d]
is nondecreasing for d ≥ d_N if n⁺ ≥ q, and at d_N it is > 1, because z(d_N) > z_N and M is strictly increasing where it is positive (d_N > 0). So it is > 1 at d, a contradiction. ∎

The conditions are elementary inequalities in two variables (n⁺, H⁻ from Lemma 12 or, for H_N, from the definition). They were verified with ball arithmetic (python-flint; adaptive subdivision; the values of D, D_1, D_2 in M_1, M_2 are taken from a table, every choice gives a lower bound; common functions in code/ivlib.py; running time some seconds):
- *Case I:* 1/20 ≤ k ≤ 1/4 (code/cert_I.py, 1082 boxes in (q,k)). If (2/π)(½+k)log cot(πk/(2+4k)) ≤ ½+2q, in particular if q ≥ 1/4, Theorem 2 gives the claim. For the other (q,k) one level, n⁺ from Lemma 12(i), (α) or (β).
- *Case II:* k ≤ 1/20, ½k ≤ q ≤ 10⁶k (code/cert_II.py, 1802 boxes): one level, (α) or the second bound in (9.13), i.e. .8min(1,5D)((z_N−D)n⁺/B)² ≥ k/(1+k) for some D; n⁺ from Lemma 12(i) for q ≤ 3k and from (ii) for q ≥ 3k.
- *Case III:* k ≤ 1/20, 0 < q ≤ ½k (code/cert_III.py, 358 boxes): two levels, n⁺ from Lemma 12(i), (α) or (β). Here n⁺ ≥ q, as (β) requires: n⁺ ≥ q/(2sinθ) because K_C ≥ 1, and θ = ψ+2β, so sinθ ≤ sin(ψ+β)+sinβ ≤ (k/(1+2k))^{1/2}(1+1.5^{1/2}) < ½.
The variables are chosen such that all functions are regular up to k = 0 and q = 0: in Cases II, III τ = q/k (or log τ) and k^{1/2} (or q); one uses sinψ sinθ = q/(1+2k), sin(ψ+β) = ((q+k)/(1+2k))^{1/2} and considers n/q·sinβ and H_N/q·sinβ, sinβ = (k/(1+2k))^{1/2}, or n/q^{1/2}, H_N/q^{1/2}.

*Where the margins are.* In the limit k → 0, q/k → 0 we have n ~ q/(4k^{1/2}), H_N ~ πn, and (β) becomes 2M(π−1) > π. For one level 2M_1(π−1) = 2.74, for two levels 2M_2(π−1) = 3.37: this is the reason for using two levels. [numerical: with infinitely many levels one would get 2(π−1)a(π−1) = 4.2.]

**9.10. End of the proof for q ≥ 10⁶k.** Now τ = q/k ≥ 10⁶ and k ≤ 5·10^{−7}. Let hull Σ = (0,B), Σ_2 = (0,q), the gap (q,e), e = q+k, Σ_1 = (e,B), U(y) = (y(B−y))^{1/2}, and
  Λ = log(16.01τ) ≥ 16.5, λ = q^{1/2}/(6Λ), D = 1/(12Λ).
*(1) r(λ)+l(λ) ≤ D.* Otherwise one of r(λ), l(λ) is > D/2, and Lemma 10 gives k > d ≥ 8·(D/2)·λ² = q/(108Λ³), that is τ < 108Λ³. But 108Λ³ < 5·10⁵ at τ = 10⁶, and τ/Λ³ increases for τ ≥ 10⁶.
So for the interval I of 9.2 (9.1) gives
 (9.15) A_η(Σ,S) ≤ (1+D)u_Σ(η)+Bλ for all η ∈ Σ.
*(2) The loss h = U−u_Σ on Σ_2.* For q/4 ≤ y < q we have h(y) ≥ .56q^{1/2}/Λ. In Lemma 12(ii) (q/y)(B−y)/(B−q) ≤ 7, because (B−y)/(B−q) ≤ 1+(3q/4)/(1−q) ≤ 7/4; and A ≤ (1/τ+2k)/8 ≤ 1/(4τ). So w ≤ tanh(¼log 7+1/(4τ)) < .4515, and the numerator of 𝒫 is ≥ log((2−s²)/(2w)) ≥ .795. Since tanh A ≥ A(1−A²) and A ≥ ⅛log(1+1/τ), 2/s ≤ 16.01τ, so the denominator is ≤ Λ. Finally (q(B−q))^{1/2} ≥ (q/2)^{1/2}.
*(3) ξ ∈ Σ_1.* Let ũ(y) = sup{u_Σ(y′) : 0 < y′ ≤ y, y′ ∈ Σ_2} for 0 < y < e, ℓ = (1+D)ũ+Bλ on (0,e) and ℓ = 0 on (−∞,0] and on [B,∞). By (9.15) and Theorem 3
  A_ξ(Σ,S) ≤ u_{Σ_1}(ξ)+E_ξℓ(X_τ), exit from Σ_1.
U increases on (0,q], and U ≥ U(q) on the gap (see the proof of Lemma 12). So ũ ≤ U on (0,e), and ũ ≤ U(q) ≤ q^{1/2}. *For q/2 < y < e we have U(y)−ũ(y) ≥ .56q^{1/2}/Λ.* Indeed let y′ ≤ y, y′ ∈ Σ_2. If y′ ≥ q/4, then U(y)−u_Σ(y′) ≥ h(y′). If y′ < q/4, then U(y)−u_Σ(y′) ≥ U(q/2)−U(q/4) = q^{1/2}[(½(B−q/2))^{1/2}−½(B−q/4)^{1/2}] ≥ .14q^{1/2}, and Λ ≥ 4 (the bracket decreases in q and increases in B; at q = 1/2, B = 1 it is .1447).
Let ω = P_ξ(0 < X_τ < e). The exit density from Σ_1 at y < e is proportional to ((e−y)(B−y))^{−1/2}(ξ−y)^{−1}, which increases in y; so P_ξ(q/2 < X_τ < e) ≥ ω/2. By (F2) u_{Σ_1}(ξ)+E_ξ[U(X_τ); 0 < X_τ < e] = U(ξ). Hence
  A_ξ(Σ,S) ≤ U(ξ)−(.28/Λ)q^{1/2}ω+Dq^{1/2}ω+Bλω ≤ U(ξ)−.029q^{1/2}ω/Λ,
since .28−1/12−B/6 > .029. If U(ξ) ≤ 1/2, this is ≤ 1/2. If U(ξ) > 1/2, then |ξ−B/2| < ½(B²−1)^{1/2} < .001, and U(ξ) ≤ ½+½k. In this case ω = (2/π)arctan[(e(B−ξ)/(B(ξ−e)))^{1/2}] ≥ (2/π)arctan(.99q^{1/2}) ≥ .49q^{1/2}, and .029·.49q/Λ ≥ k/2, because τ ≥ 36Λ. So A_ξ(Σ,S) ≤ 1/2.
*(4) ξ ∈ Σ_2.* If ξ ≤ q/4, then u_Σ(ξ) ≤ U(q/4) ≤ .36, and D ≤ .006, λ ≤ .008; so (9.15) is < 1/2. If ξ > q/4, then u_Σ(ξ) ≤ U(q)−.56q^{1/2}/Λ, so (9.15) gives
  A_ξ(Σ,S) ≤ U(q)+(1/12−.56+B/6)q^{1/2}/Λ ≤ ½(1+k)−.3q^{1/2}/Λ < 1/2,
since U(q) ≤ B/2 and q^{1/2} ≥ q = τk.
So A(S,Σ) = A(Σ,S) ≤ 1/2, a contradiction. This completes the proof that A(S,Σ) ≤ |S||Σ|/2 for all finite unions S and all Σ with two components.

**9.11. All measurable sets S.** For a pair of finite unions κ(S,Σ) = 2πA(S,Σ). So κ_{M,2} = π for all M in the notation of Theorem 5 of round 3, and part (iii) of that theorem (for N = 2) says: for every ε > 0 there is C(ε) with C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|} for every measurable S of finite measure and every Σ with at most two components. ∎

*Proof of Corollary 10.* As for Corollary 3 of round 3. Let b = |I_1|+|I_2|. By (R) of round 3 (with m = q+2) we may assume that S is a union of at most Q(q,ε) intervals. By Theorem 1 of round 3 with Σ′ = I_1∪I_2, δ(S,Σ) ≥ C^{−1}e^{−ε|S|b}δ(S^♯,Σ′+[0,εb]) with |S^♯| ≤ (1+ε)|S|, if ρ is small enough. The set Σ′+[0,εb] has at most two components and measure ≤ (1+2ε)b, so the Main Theorem applies to it; ε was arbitrary. ∎

## 10. (PW) is false [numerical evidence]

Round 3, Section 8, proposed for all finite unions
 (PW) A_x(S,Σ) ≤ |Σ|u_S(x) for every x ∈ S.
This is true if S or Σ is an interval. It is false in general, and with it every version "at every x" (for instance a gluing inequality at every x). The other constructor of this round found the same independently. The Main Theorem does not need it: only the maximum over x matters.

*Mechanism.* Let Σ = [−1,−α]∪[α,1] and S_1 = (−1,1). For the extremal functions let W′(ξ) = (ξ²−c²)((ξ²−α²)(ξ²−1))^{−1/2}, with c² such that ∫_α^1(ξ²−c²)((ξ²−α²)(1−ξ²))^{−1/2}dξ = 0, and x = W′(ξ), R = c²/α: for 1 < |s| < R the two parts of F are exponentially large and cancel ("ghosts"). Add to S_1 a short interval S_2 around such a point s. On S_2 the extremal function may use F_1 and F_2 separately, so S_2 sees the force of the hull of Σ there. In the limit problem A_x−|Σ|u_S(x) changes on S_2 by −(Λ𝓗)(s)u_{S_2}(x), where 𝓗 = |Σ|u_{S_1}−A_·(S_1,Σ) on S_1, continued by the ghost height, and −(Λ𝓗)(s) > 0 for s slightly below R.

*Example.* α = .1, S = (−1,1)∪(2.00,2.05), x = 2.025. Three computations agree: (1) the formula above: A_x−|Σ|u_S(x) = +.00227; (2) a solver for the limit problem (code/obst.py): .05365 against .05138; (3) the exact value of ½log sup|F(x)|² for finite t (code/exactpw.py, 300–700 digits): the excess over πt|Σ|u_S(x), divided by π and corrected by the value for one interval, grows linearly: .0212, .0297, .0393, .0444, .0524, .0573, .0701 for t = 10, 14, 17, 20, 23, 26, 30.
This is not a rigorous disproof. It does not concern the exponent: at these x both sides are far below |S||Σ|/2. By Theorem 6 the excess is at most (|hull S|−|J|+2|x−c|)n̂.

## 11. What is open, and lines that fail

*Open.* (1) A(S,Σ) ≤ |S||Σ|/2 for general finite unions, that is κ* = π for all sets. (2) The next case: Σ with three components (gaps smaller than in Theorem 1) and arbitrary S. Which parts of Section 9 remain: 9.1(A), (N) with a profile ℓ, Lemmas 7–11 (they concern S only). Which part is missing: a substitute for the determinant trick behind (B), and a scheme that treats several short components of Σ at different scales. (3) If Σ fills almost all of its hull, |hull Σ| ≤ (1+κ_1)|Σ| with an absolute (tiny) κ_1 > 0, then the exponent is π for every S, whatever the numbers of components are, and uniformly for measurable sets (Theorem 12 and Proposition 13 in the addendum near_intervals.md). The same holds if Σ almost fills two intervals of comparable lengths, at any distance (Corollary 14 of the addendum). For components of different lengths and for clusters see Theorems 15 and 17 of the second addendum many_intervals.md, which also contains numerical evidence for the general case. Between these statements nothing is known for N ≥ 3, except Theorem 5 and Corollaries 8–10. (4) By Theorem 5 of round 3 all these are questions about fixed shapes, t → ∞. Uniformity in the numbers of components is then automatic for sets Σ of bounded hull: if A(S,Σ) ≤ |S||Σ|/2 for all pairs of finite unions, then for every K the exponent is π with a constant C(ε,K) for all measurable S and all measurable Σ contained in K intervals of length ≤ K|Σ| (Proposition 13(b) of the addendum). So the uniformity is a question of its own only for sets that are spread over many distant places.

*Lines that fail.* (a) (PW) at every x, see Section 10. (b) A contraction of S applied to the whole problem: moving components of S together does not always increase A(S,Σ) if Σ has two components (there are strict local maxima with two and three components, round 3). It works for the set S only if the weight is monotone (Theorem 3), and for the functions u_S (Lemma 7). (c) In (3.2) one cannot replace |Z| by a bound for |{α > 0}| of the form |S|/sin(..): very low ghosts may occupy a larger set. (d) The circle means of P[y] do not have a decreasing kernel, so Riesz' inequality fails for them; disc means are needed. (e) Bounds with |S|/2 (Theorem 1) cannot be multiplied as in Corollary 8; only bounds with m(S) can. (f) The quadratic form W_2 of Section 5 has no analogue of the same quality for three components: |F_2+F_3|² has frequencies outside [−σ_1t,σ_1t]. (g) In Section 9 one level is not enough for k < .03 (9.9), and the constant profile ℓ = H(S) is not enough for small q and q/k > 10⁹, where H_N < n; this is why 9.10 uses the profile of u_Σ.

*Computer-assisted steps* (all with ball arithmetic, python-flint): code/cert22.py for (6.3); code/cert3p.py, code/cert_const.py, code/cert_I.py, code/cert_II.py, code/cert_III.py with code/ivlib.py for Section 9.

[FIX E1-3: the programs of the numerical tests are in `code/numerics/`; no proof depends on them.]

*Numerical tests* (no part of the proofs): code/testT13.py (Theorems 1 and 6 against exact values, 1400 pairs), code/testG.py ((1.2) for equal lengths, 240 pairs), code/testN.py (Theorem 3), code/check22.py (Lemma 6), code/testL.py (Lemmas 9–11, 86000 sets), code/allS.py (for 2·10⁶ random pairs, S with at most 5 components, the smallest of the bounds (A), (B), (N) was < 1/2, with 1−2min ≥ .37 min{1−2m(S), 1−2m(Σ)} after minimization).
