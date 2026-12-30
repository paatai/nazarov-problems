Curated by Paata Ivanisvili

# N053, hostile audit 1 of `targets/ad-regular-zbar-4/constructor_Y.md` (version 3, md5 8c2708ec56c2238512e74e7e1c41529c)

Start: Tue Dec 29, 9:50 PM Pacific, 2026. End: see the last line. I read the text twice, line by line. I did not open any other report or reconstruction of this text. Programs and outputs: `n053_Y_audit1_code/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem Y (γ is not entire), first ending (Section 8) | **VALID**, no gap |
| Theorem Y, second ending (★, Brownian motion) | **VALID**, no gap |
| Corollary (T_K bounded on L²(μ), μ AD-regular ⇒ μ uniformly rectifiable; answer to N053: no) | **VALID**, given Theorems F and G of the sheet. I re-read their proofs too (Section 5): correct with the errata recorded there |
| Corollary (classification) | **VALID**, given Theorem G |

No fatal issue and no issue that must be fixed. Five editorial remarks with exact text are in Section 4; the first one (wording of the source) should be entered.

## 2. Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| 0.1, (L) | brackets O(\|w\|⁻²); ∂̄K = −∂(1/z) as distributions; λ, γ unique; jump form of (0.1) on a line (also numerically, 1e-15) | correct |
| (J), (U) | D_b′(0) = 2πiν(int b); T(r,γ) = O(r), log M(r) ≤ 3T(2r); test of the t²-coefficient with a cut-off | correct |
| I.0(a) | total disconnectedness of E and of E∪{∞}; X connected; hexagons; the direct argument in the remark that replaces (I) | correct, no circle |
| (1) Lemma 0 | C_{ν_{x,r}}(z) = C_ν(x+rz)+a, K(ζ/r) = rK(ζ); factor e^{ta}; λ_k−d_k converges by the t²-coefficient, since ν′ ≠ 0; r_k → 0 or ∞ harmless, because all bounds are scale invariant and the support is unbounded | correct |
| I.0(c) | dg closed and single valued; (1) and (2) recomputed with signs | correct |
| (2) Step 1(a), 2(a1), 2(a2) | the path meets every circle of radius < ¼, so C′ of the limit vanishes on every circle; z far from E gives r_k → ∞, allowed; at most 1+L/c_0 discs, δ changes by factors in [¾, 5/4]; lifts through critical points, maximal interval | correct |
| (3) 0(ii), 0(iv), 0(v) | the end is one point; equicontinuity by Hausdorff limits of continua on which C is constant; works through critical points; exactly m lines from a critical point of order m | correct |
| (4) Section 1 | if p ≤ M near e, then L_k → ∞ for every sequence, so exp(e^{iφ}C) extends continuously by 0; Radó; zero set compact and discrete; ν has no atoms | correct |
| (5) Section 2 | negation with ρ = a = k; the rescalings do not rotate; S avoids supp ν_k; the statement is monotone in ρ, a; the constants depend on ν, φ only | correct |
| (6) Section 3 | order P̃ → M̃ → z → D_i, z_i, c_0 → e_1, e_2 → (n, a_0): each choice uses only earlier ones; min_{c_0}p ≥ p(z)−a > M̃ | correct |
| (7) 4(a), 4(b) | the two lines joined at z_* ∈ 𝒵 cross b at height ≤ max_b p, so z_* ∈ b_L with L = max_b p − M̃: finitely many; an end at ∞ has ω = 0; since p > M̃ on the lines and one end lies in P̃, all ends lie in E∩P̃, so in 𝒵 no end is ∞ | correct |
| (7) Lemma 4.2, 4(d) | limits of lines are lines (0(iv)) and ends are stable (0(iii)), so ω̃ is locally constant on W; c_0 is connected and ω̃(z_1) = 1 ≠ 0 = ω̃(z_2); so 𝒵 has a point of height ≥ min_{c_0}p and M_0 > M̃ | correct |
| (8) 5.1, 5.2 | a line from W that meets ζ_j runs through a valley line inside N_j, contradiction; Y closed and bounded; ω̃ locally constant also at points of E∩P̃ by 2(a1) | correct |
| (8) 5.3 | b′ exists (cycle around a compact set in an open set); b and b′ have the winding number ω(e) about every e ∈ E, so b−b′ is homologous to 0 in X | correct |
| (8) 5.4 | sign of (5.1), second derivation in 3.1 below; several ζ_j and orders m_j > 2; Σ_i n_j^i = 0 | correct |
| (9) 5.5, 6.1 | arc from window i to window i′ contributes −J^i+J^{i′}; y = e^{πi/m}x^{1/m} belongs to the valley line with the same index i, for all m_j at once | correct |
| (9) 6.2 | for generic φ no critical point on the open ray, so R_+ is real-analytic on (0,∞); the limit is Σn_j^ie_j^i; every term with n_j^i ≠ 0 is negative | correct |
| (10) Section 7 | Watson with exponents l/m; \|D_b\| = (c+o(1))r^{−κ}e^{M_0r}, N_b = O(e^{M_0r}); b, M_0, κ may depend on φ; type 1 < π/opening | correct |
| (11) 8(a) | for fixed ζ the map (x,φ) ↦ ℓ(x) is injective, Jacobian \|ℓ′\|²x; the set where a branch continues is open in (x,φ); u ∈ L²_loc; countable unions | correct |
| (11) 8(b) | (8.2)–(8.4) in all cases β > 0, = 0, < 0; constant terms; the left side is meromorphic in y, so it vanishes on the hill ray, too; (8.5), (B) | correct |
| (11) 8(c) | three terms; R bounded for x ≥ 1 because all ends are finite; the limit gives Σn_j^ie_j^i = 0, against (6.2) | correct |
| ★ Steps 1(b), 2(b)–(d), 3 | exit time δ_j²/32; clock tends to ∞; the bad times have upper density < 1/q for each branch; bound of f^{(k)} at good points; a planar Brownian motion does not hit 0 at a positive time | correct |
| (12) corollary | F and G are quoted as on the sheet; "not in a line" (F) against "pole ⇒ line" (G) and Theorem Y; words of the source in Section 6 | correct |

**Numerical test** (`outputs.txt`; finitely many poles in the place of E, F = z and F = z³+z², b = one large circle, multiple precision). D_b^F e^{−tw_0} and ∫_0^εe^{−rx}dR^F with the integers (5.1) were compared at rε = 10 and rε = 25: random poles with positive weights, even functions C (two points ζ_1, ζ_2 with the same critical value), functions with a critical point of order 3 on top. 12 configurations (4 of each kind), 24 comparisons for each value: the relative difference is at most 2e-05 at rε = 10 (e^{−rε} = 4.5e-5) and at most 4e-12 at rε = 25 (e^{−rε} = 1.4e-11). So (A) and the integers (5.1) are confirmed, signs included, also for equal critical values and for order 3. The sign (6.2): negative in all 142 random configurations (3 to 8 poles) that have a pass of positive height, largest value −0.0031.

## 3. The three points that decide the validity, with my own derivation

**3.1. The integers and the strict sign.** Let ζ ∈ 𝒵 have height M_0 and order m, hills ℓ^i counterclockwise, valley v^i between ℓ^i and ℓ^{i+1}, ω^i = ω(e^i), J^i the integral down the valley v^i. A positively oriented loop that surrounds the end e^i and passes through ζ comes up in the valley on the counterclockwise side of the hill ℓ^i, that is v^i, and goes down in v^{i−1}: it gives J^{i−1}−J^i. So near ζ the curve b gives Σ_iω^i(J^{i−1}−J^i) = Σ_i(ω^{i+1}−ω^i)J^i, which is (5.1) and (A). Turning y by −π/m moves v^i to ℓ^i. With h^i = ⟨n,e^i⟩−a_0, and h^i > 0 exactly if ω^i = 1 by (4.1),
 ⟨n,Σ_i(ω^{i+1}−ω^i)e^i⟩ = Σ_iω^{i+1}h^i−Σ_iω^ih^i = −Σ_{i: ω^{i+1}≠ω^i}|h^i| < 0,
because ω^ih^i = max(h^i,0), and ω^{i+1}h^i = 0 or h^i. The sum over several ζ_j has the same sign in every term, so nothing can cancel. The right order of the choices is essential here: H is chosen after e_1, e_2, but (4.1) concerns the ends e_j^i of the *unknown* passes. It holds since these ends lie in P̃ (because M_0 > M̃ = max_{∂P̃}p and P̃ was fixed before) and E misses ∂H.

**3.2. From N_b = −γD_b to the relation on the hill ray.** Let deg γ = d and let A_{l_0}x^{l_0/m} be the first term of R^z; it exists by (6.2). In (8.2) the term γ_de^{idφ}A_{l_0}Γ(1+l_0/m)r^{d−l_0/m} dominates all terms with γ_k, k < d; it can be cancelled only by a term of ∫e^{−rx}dR^g, and these are O(r^{−1/m}). So l_0 ≥ dm+1 (if γ ≡ 0, then simply R^g ≡ 0). Hence (R^z)^{(k)} vanishes at 0 for k ≤ d, and k integrations by parts give r^k∫_0^εe^{−rx}dR^z = ∫_0^εe^{−rx}d(R^z)^{(k)}+O(r^de^{−εr}). So S := R^g+Σ_kγ_ke^{ikφ}(R^z)^{(k)} is a convergent series in x^{1/m} with S(0) = 0 and ∫_0^εe^{−rx}dS = O(r^de^{−cr}); by Watson all its coefficients are 0. This is (8.4), without the cases β ≤ 0. S is holomorphic in y near y = 0 and vanishes on arg y = π/m, so also on y > 0; there (−d/dw)^k = (−1)^ke^{ikφ}(d/dx)^k, and this is (8.5). Analytic continuation along the ray is allowed, since for generic φ it contains no critical value. Differentiating and using (g∘f)′ = −u(f)f′−f̄ gives (B); here one needs that the n_j^i are real. In the mean over [X,2X] the right side of (B) tends to 0 and the left side to the conjugate of Σn_j^ie_j^i ≠ 0, a contradiction.

**3.3. The pass is above ∂P̃.** All depends on constants ρ, a in Section 2 that do not depend on z. If they failed, there would be z^{(k)} with ρ = a = k; these points may tend to E or to ∞, and r_k = δ(z^{(k)}) may tend to 0 or ∞. The normalised measures have supports through 0 and points ζ_k at distance 1; a limit ν′ is in 𝒦, has the same entire γ, so a purely unrectifiable support, and Section 1 holds for it. The two domains and the curve c_0 found for ν′ serve for all large k by (0.2). So the constants exist. That 0 ∈ supp ν′ and that supp ν′ has area 0 (used for "sup p = ∞ near every point of supp ν′") need the lower bound in the AD-regularity; this is the place where the proof does not apply to the example of Jaye and Nazarov, which is not AD-regular.

## 4. List of issues

Fatal: none. To be fixed: none. Cosmetic (the proof does not depend on them; E1 is recommended):

**E1 (Section 0.2, the words of the source; please enter).** The source asks for the condition ‖T_μ(1)‖_{L^∞(ℂ∖supp μ)} < ∞, the corollary speaks of L²(μ). Add after the proof of the corollary:
> *The words of the source.* Jaye and Nazarov ask for an AD-regular measure μ, "supported on an unrectifiable set for which the conclusion of Theorem 1.1 holds", that is, M := ‖T_μ(1)‖_{L^∞(ℂ∖supp μ)} < ∞. For AD-regular μ this implies that T_K is bounded on L²(μ). Let x ∈ E = supp μ, 0 < ε ≤ diam E, and let T_ε1(x) be the integral of K(x−y) over |x−y| > ε. For z ∈ B(x,ε/4) the integrals of K(x−y) and of K(z−y) over |x−y| > ε differ by at most C; the mean over z ∈ B(x,ε/4) of the integral of 1/|z−y| over |x−y| ≤ ε is at most C; and E has area 0. So |T_ε1(x)| ≤ M+C for all x and ε. As K is odd, the T(1) theorem gives the boundedness on L²(μ). By the corollary μ is uniformly rectifiable, hence rectifiable. So there is no example, whether "unrectifiable" means "not rectifiable" or "purely unrectifiable".

**E2 (Section 0.2, optional).** Add: "Conversely, T_K is bounded on L²(μ) if μ is uniformly rectifiable (David). So for AD-regular μ of dimension 1: T_K is bounded on L²(μ) if and only if μ is uniformly rectifiable."

**E3 (I.0(a), first sentence).** (I) rests on the long Theorem G, while the remark below gives a direct proof. For a self-contained Theorem Y read: "*E is purely unrectifiable:* this is proved in the remark below, with Lemma 0 and (L) only. (It also follows from (I) and (L).)"

**E4 (Section 7, parenthesis on Watson's lemma).** Replace "(If the series does not converge up to ε, split the integral; the rest is O(e^{−ε′r}).)" by "(By 5.1 the series converges for 0 ≤ x < 2ε.)"

**E5 (proof of (U), last sentence; ★ only).** Replace "As |∇u| ≤ K/dist(z,supp ν) off the support, u is bounded there" by "For z off the support take the nearest point x of the support and r = 2δ(z). The disc B(z,δ(z)/2) lies in B(x,2r), its area is ≥ r²/K, and |∇u| ≤ K/δ(z) on it. So |u(z)| ≤ K+|u_0|+K(mean of |u−u_0|² over B(x,2r))^{1/2} ≤ K."

The status paragraph and the remarks that name readers should be removed in a public version.

## 5. Theorems F and G (extra check, because the answer to N053 rests on them)

**G (a pole forces a line).** I read Section 3 of `targets/ad-regular-zbar-kernel-3/constructor_A.md` line by line. Checked: convergence of γ near 0; the circles that may cross E (martingale of the means of C, Azuma, κ = 1/(32n), so e^{2n|C|} is integrable on them); γ = Q/(tP) with P′(0) = 2πiν(int); ∫_bλ_t = 0 for all admissible curves by analytic continuation in t; the estimate (3.9) with σ^{3/4}; the induction on the moments (cells: σ^{3/2}·σ^{−1/4}·σ^{−1} → 0 for s near −N, then D(s) ≡ 0, then s → 0); e^{NC} is entire; NC = log F*+2πiq with q integer valued and monotone in one direction, so E is locally a finite union of parallel segments off a discrete set. For the last step I used a direct argument: ν lives on finitely many parallel lines with step densities; at a jump of a density the principal value of u has a logarithmic singularity, so there are no jumps; and on the j-th of several complete lines the mean of u is πie^{−3iβ}(Σ_{lines on the left}D−Σ_{lines on the right}D)+const, which is strictly monotone in j, while (0.1), coefficient of t², requires the value λ on every line. So there is one line. **Correct.**

**F (blow-up limit with constant densities of all orders, not in a line).** I read Section 4 of the same file and Sections 5.1–5.3, 5.5 of `targets/ad-regular-zbar-kernel-2/constructor_A.md`, on which it rests. Checked: the two permutation formulas (also numerically, error 3e-15): p = −c²(1+8cosA_1cosA_2cosA_3) for K, so p ≥ 3c² if one angle is ≥ 3π/4 and p ≥ −2c² always; hence V(R) ≤ C+2F(R)/μ(R) with the sum F over fat triples, and fat triples force non-flat scales; k(w) = 1/w+jK(w) = 1/(w−jw̄), j² = 0, divided differences, bounded coefficients of order ≥ 2; additivity of μ(Q)e_Q(t), martingales with drift, B_m ≤ C(1+V)^{1−2^{1−m}}; the compactness lemma, with the errata F1, F2 of that file; V ≤ C(1+max V^θ), θ < 1, so the curvature is bounded and μ is uniformly rectifiable if all limits of order M are flat; M → ∞. **No error found.** This reading was less detailed than that of G and of the text itself.

*Not checked (used as quoted):* the theorems of Radó, Besicovitch, Phragmén–Lindelöf and Watson, the dyadic cubes of Hytönen and Kairema, the theorem of David and Semmes, the T(1) theorem.

## 6. Closing paragraphs

**(1) Does this answer the question of the sheet?** Yes, in the negative. The source (Jaye and Nazarov, arXiv:1307.3678, Section 1) wishes for an AD-regular measure "supported on an unrectifiable set for which the conclusion of Theorem 1.1 holds"; by the corollary (with E1) there is none, in either reading of "unrectifiable". Still open and not touched by the proof: (a) the real part alone, Re K = 4k_{−3/4} in the notation of Chunaev, Mateu and Tolsa: the proof needs ∂̄u = −∂C, that is, both parts of K; (b) other kernels, for example z̄^k/|z|^{k+1} with odd k ≥ 5; (c) explicit constants: the proof works by compactness. Without the lower bound for μ the answer is different (Theorem 1.1 of the source).

**(2) Novelty and credit.** Short search (four queries). The question is quoted as open in the source (2013/2018). P. Mattila's survey (arXiv:2112.00540, Sections 10.5 and 11.3) still notes that the example of Jaye and Nazarov is not AD-regular. V. Chunaev, J. Mateu and X. Tolsa (arXiv:1803.02854) characterise uniform rectifiability by k_t for t ∈ (−∞,−√2)∪(−t_0,∞], 0 < t_0 < 3/4; this leaves out t = −3/4. B. Jaye and T. Merchán (arXiv:2103.01155, Theorem 1.5) need, besides the boundedness, that certain α-numbers tend to 0. I found no paper with the statement of the corollary, so it seems to be new. Credit: the scheme "limits that are reflectionless must be flat" is due to Jaye and Nazarov (J. Eur. Math. Soc. 2019); the use of e^{tC}, of the highest pass and of the conjugation in (B) seems to be new.

End: Tue Dec 29, 11:02 PM Pacific, 2026. Curated by Paata Ivanisvili
