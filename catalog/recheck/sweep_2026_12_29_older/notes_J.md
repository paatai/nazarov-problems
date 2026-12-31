Curated by Paata Ivanisvili

*Status words in this file ("unchecked", "being checked", "sketch") are those of the time of writing. For every result that `report.md` names, the status given there is the valid one.*

# N138 (the inequality of McGehee, Pigno and Smith on an interval of length exactly 1): periodic patterns

Own derivations of this search, 29 December 2026, afternoon; not found in the literature. Notation of the sheet: e(x) = e^{2πix}, I = [−½,½], 1-separated = consecutive frequencies differ by at least 1, r(λ) = rank of λ in Λ, f(t) = Σ_{λ∈Λ}a_λe(λt).

**Open cases named by the project.** (1) Sheet, "What remains open": "a 1-separated union of n runs of L consecutive elements each, alternately in ℤ and in ½+ℤ, where both n and L tend to infinity". (1′) The numbered question in the last section of `paper/mps-critical-length` (label `q:chains`): the set ⋃_i(i(L+1)+θ_i+{1,…,L}), θ_i = 0, ½, 0, ½, …; its gaps are 5/2, 3/2, 5/2, … (2) Sheet: n such runs "in which all gaps between consecutive runs are equal to 5/3".

**Answer: yes for (1′) and (2)**, and for (1) if the pattern of the gaps is periodic with a bounded number of runs per period, or if the runs stay in the cells of such a pattern (Corollary 3). Arbitrary orders of the gaps, and the question C(1) > 0 itself, stay open.

**Status.** Part I (Theorem P) and Part II: found by searcher B, derived again by the coordinator, and attacked by a hostile reader (17:16 PT), who found no gap; he corrected the constant in Corollaries 2 and 3 when λ_1 lies inside a run (q+1 in place of q). Item (C) of Part II is numerical and was read by its author only. Part III (the first proof for equal gaps, with an explicit inverse matrix): written by the coordinator, read line by line by searcher B (no error) and by the same hostile reader (no gap).

# Part I. Theorem P

**Theorem P.** Let Λ_∞ ⊂ ℝ be 1-separated with Λ_∞+P = Λ_∞ and L elements per period. Let λ_1 ∈ Λ_∞ and j(λ) = ⌊(λ−λ_1)/P⌋. For every finite sum f = Σ_{λ∈Λ_∞, λ≥λ_1}a_λe(λt)
 Σ_λ|a_λ|/(L(j(λ)+1)) ≤ 2π∫_I|f(t)|dt.
There is no condition on P/L, on the gaps (as long as they are ≥ 1) or on the pattern.

**Lemma M (L. J. Mordell, Illinois J. Math. 1 (1957), 214–216, DOI 10.1215/ijm/1255379398; here for infinite sets).** Let Λ be 1-separated and λ_0 ∈ Λ. There is G ∈ L^∞(I), ‖G‖_∞ ≤ 2, with ∫_IG(t)e(λt)dt = 1 for λ = λ_0 and = 0 for all other λ ∈ Λ.

*Proof.* Multiply by e(λ_0t); so let λ_0 = 0. Let first Λ be finite, … < λ_{−1} < 0 < λ_1 < …, μ_0 = 0, μ_r = ⌊λ_r⌋ for r > 0, μ_r = ⌈λ_r⌉ for r < 0. The gaps are ≥ 1, so the integers μ_r are distinct, and λ_{r−1} < μ_r ≤ λ_r for r > 0, λ_r ≤ μ_r < λ_{r+1} for r < 0. Let
 R(x) = ∏_{r≠0}(x−λ_r)/∏_s(x−μ_s) = Σ_sA_s/(x−μ_s).
Then A_0 = ∏_{r≠0}λ_r/μ_r ≥ 1. For s ≠ 0, A_s = ∏_{r≠0}(μ_s−λ_r)/∏_{s′≠s}(μ_s−μ_{s′}), and the numbers of negative factors in the numerator and in the denominator differ by exactly one (if no factor is 0); so A_s ≤ 0. As xR(x) → 1 for x → ∞, ΣA_s = 1, hence Σ_{s≠0}|A_s| = A_0−1. Put G(t) = A_0^{−1}Σ_s(−1)^{μ_s}A_se(−μ_st). Then ‖G‖_∞ ≤ 2−1/A_0 < 2, and because of sin π(x−μ_s) = (−1)^{μ_s}sin πx
 Ĝ(x) := ∫_IG(t)e(xt)dt = sin(πx)R(x)/(πA_0).
This is 1 at x = 0 and 0 at x = λ_r, r ≠ 0. (If λ_r is an integer, then λ_r = μ_r, the zero and the pole of R cancel, and sin πλ_r = 0.) For infinite Λ take finite Λ_n ↑ Λ and a weak-* limit of the G_n in L^∞(I). ∎

*Proof of Theorem P.* Let λ_1 = 0 after a translation, Λ_∞∩[0,P) = {α_1,…,α_L}, λ = α_i+jP, a_λ = a_{ij}, ε_{ij} = conj(a_{ij})/|a_{ij}| (= 1 if a_{ij} = 0). Let G_i be the function of Lemma M for Λ_∞ and λ_0 = α_i. By Hardy's inequality (Σ_{j≥0}|c_j|/(j+1) ≤ π‖h‖_1 for h ∈ H¹) and duality there is Φ_i ∈ L^∞(ℝ/ℤ), ‖Φ_i‖_∞ ≤ π, with Fourier coefficients Φ_i(v) = Σ_mΦ_{i,m}e(mv), Φ_{i,−j} = ε_{ij}/(j+1) for all j ≥ 0. Let
 F(t) = (1/L)Σ_{i=1}^LG_i(t)Φ_i(Pt), so that ‖F‖_∞ ≤ 2π.
The Fourier series of Φ_i(Pt) converges in L²(I). Hence
 ∫_IG_i(t)Φ_i(Pt)e((α_{i′}+jP)t)dt = Σ_mΦ_{i,m}Ĝ_i(α_{i′}+(j+m)P) = δ_{ii′}Φ_{i,−j},
because **α_{i′}+(j+m)P is again in Λ_∞**, for every integer m. So ∫_IfF = Σ_{i,j}|a_{ij}|/(L(j+1)). ∎

**Corollary 1.** Σ_{λ−λ_1≥P}|a_λ|/r(λ) ≤ 4π∫_I|f|, r(λ) the rank in {λ ∈ Λ_∞: λ ≥ λ_1}. (For j ≥ 1: L(j+1) ≤ 2jL ≤ 2r(λ).) So for periodic patterns only the first period is left.

**Corollary 2.** Let one period of Λ_∞ consist of q runs, each of them in one coset of ℤ, and let λ_1 be the first element of a run. Then Σ_λ|a_λ|/r(λ) ≤ (260.1q+4π)∫_I|f|. (Item (v) of the sheet for each run of the first period. If λ_1 lies inside a run, the window [λ_1,λ_1+P) meets q+1 runs, and q has to be replaced by q+1.) With q = 1 this is case (2), and all equal gaps g ≥ 1; with q = 2 it is case (1′): the set has the period 2L+2 and 2L elements per period. So the inequality holds there with the constant 1/532.8.

**Corollary 3 (subsets).** Let Λ_∞ be as in Corollary 2 and let Λ = {λ_1 < λ_2 < …} be a finite subset with λ_k−λ_1 ≤ Qk for all k. Then Σ_k|a_k|/k ≤ (260.1(q+1)+4πQ)∫_I|f|. (For j ≥ 1: L(j+1) ≤ P(j+1) ≤ 2jP ≤ 2(λ_k−λ_1) ≤ 2Qk; in the first period the elements of Λ in one run of Λ_∞ are consecutive in Λ and lie in one coset.) *Example:* let Λ_∞ = {0,…,M−2}∪{M+½,…,2M−3/2}+2Mℤ (gaps 5/2 and 3/2 in turn; q = 2), and let the i-th run of Λ be any set of at least cM consecutive elements of the i-th run of Λ_∞, for i = 0, 1, …, n−1 (no run is left out; then Q = 2/c). Then the runs lie alternately in ℤ and in ½+ℤ, the gaps between them vary without any order, and the inequality holds with a constant that depends only on c. (What is not covered: gaps whose partial sums drift away from every such grid.)

*Why this avoids the difficulty of the L² method (Part II, (C)).* The dual function is an average over the classes i of functions G_i·Φ_i(P·). In each class the damping is inside the function Φ_i of Hardy's inequality, and multiplication by e(mPt) maps zeros of Ĝ_i to zeros of Ĝ_i. No L² bound for a block of frequencies is used. For a set without a period there is no multiplication that respects the zeros; this is what is missing for the general question.

*Checks (searcher B):* G for random sets of 121 frequencies: sup|G| ≤ 1.56, |Ĝ(λ_r)| ≤ 2·10^{−16}, all signs as claimed. Minimization of ∫_I|f|/Σ|a_λ|/(L(j+1)) for random patterns: at least 0.59 (the bound is 1/2π = 0.159).

# Part II. Complements

**(A) The L² companion is true at the critical length, with the sharp constant.** For all 1-separated λ_1 < … < λ_N and all a ∈ ℂ^N
 ∫_I|f(t)|²cos(πt)dt ≥ (1/π)Σ_{n=1}^N|a_n|²(1/(2n−1)+1/(2N−2n+1)),
with equality for λ_n = n, a_n = (−1)^n. *Proof.* ∫_Icos(πt)e(xt)dt = (2/π)cos(πx)/(1−4x²); this is 2/π at x = 0 and at most (2/π)/(4x²−1) in modulus for |x| ≥ 1. As |λ_n−λ_m| ≥ |n−m| and 2|a_n||a_m| ≤ |a_n|²+|a_m|², the left side is at least (2/π)Σ|a_n|²[1−Σ_{m≠n}1/(4(n−m)²−1)], and Σ_{j=1}^J1/(4j²−1) = ½(1−1/(2J+1)). ∎ (This is Ingham's kernel; what is left over is the point.)

**(B) The hypothesis "gaps ≥ 1" is critical on the scale 1/j.**

Notation: w(x) = 1 for 0 ≤ x ≤ ½, w(x) = 2−2x for ½ ≤ x ≤ 1, w(x) = 0 for x ≥ 1; h(x) = (2πx/(e^{2πx}−1))^{1/2} for x ≠ 0, h(0) = 1 (smooth, positive, decreasing).

> **Proposition B.** Let β, τ ∈ ℝ, n_0 an integer > max(0,−β), λ_n = n+β log n (n ≥ n_0; increasing) and a_n = (−1)^n n^{iτ}w(n/N). Then for N → ∞
>  ∫_{−1/2}^{1/2}|Σ_{n=n_0}^N a_ne(λ_nt)|dt = (log N/2π)·[h(τ−πβ)+h(−τ−πβ)] + O(1),
> where the bound O(1) depends only on β, τ, n_0. The first term comes from the end point −½, the second from +½.

*Proof.* Let f be the sum. **Step 1.** For real t we have a_ne(λ_nt) = (−1)^nw(n/N)n^{iy(t)}e(nt) with y(t) = τ+2πβt. Let S_y(u) = Σ_{n≥n_0}w(n/N)n^{iy}e(nu). As (−1)^ne(±n/2) = 1, for 0 < s ≤ ½
 f(½−s) = S_{y(½−s)}(−s), |f(−½+s)| = |S_{y(−½+s)}(s)| = |S_{−y(−½+s)}(−s)|,
because the complex conjugate of S_y(s) is S_{−y}(−s).

**Step 2. Claim:** for |y| ≤ Y, N ≥ 2n_0, 1/N ≤ s ≤ ½
 S_y(−s) = Γ(1+iy)(2πis)^{−1−iy}+ρ, |ρ| ≤ C(Y,n_0)(1+1/(Ns²)), (2πis)^{−1−iy} := exp(−(1+iy)(log 2πs+iπ/2)).
(a) *Without taper.* Let z = σ+2πis, 0 < σ ≤ 1. Since ∫_{n−1/2}^{n+1/2}e^{−zx}dx = (2sinh(z/2)/z)e^{−zn},
 Σ_{n≥1}n^{iy}e^{−zn} = (z/2sinh(z/2))·[∫_{1/2}^∞x^{iy}e^{−zx}dx + Σ_{n≥1}∫_{n−1/2}^{n+1/2}(n^{iy}−x^{iy})e^{−zx}dx].
The first integral is Γ(1+iy)z^{−1−iy}+O(1). For |x−n| ≤ ½ we have n^{iy}−x^{iy} = −iy n^{iy−1}(x−n)+O_Y(n^{−2}); the remainders add up to O_Y(1), and the main parts to −iy c(z)Σ_nn^{iy−1}e^{−zn} with c(z) = ∫_{−1/2}^{1/2}ue^{−zu}du = O(|z|). By partial summation |Σ_nn^{iy−1}e^{−zn}| ≤ C_Y(1+log(1/s)) uniformly in σ. (Terms with n ≤ 1/s: absolutely; the others: |Σ_{M<n≤M′}e^{−zn}| ≤ 2/|1−e^{−z}| ≤ 1/s, and n^{iy−1} has total variation O_Y(s) on n > 1/s.) As |z| ≤ σ+2πs, this part is O_Y(1) when σ → 0. Finally z/(2sinh(z/2)) = 1+O(|z|²) is bounded for these z, and |z|²·|z|^{−1} = O(1). So the sum is Γ(1+iy)z^{−1−iy}+O_Y(1) in the limit σ → 0+. (This is also the classical expansion Σn^{iy}e^{−zn} = Γ(1+iy)z^{−1−iy}+Σ_{k≥0}ζ(−k−iy)(−z)^k/k!, |z| < 2π.)
(b) *The taper.* S_y(−s) is the limit for σ → 0+ of Σ_{n≥1}n^{iy}e^{−zn}−Σ_{n<n_0}n^{iy}e^{−zn}−Σ_nu_ne^{−zn} with u_n = u(n), u(x) = (1−w(x/N))x^{iy}. The second sum is O(n_0). u vanishes for x ≤ N/2; u′ has the jumps 2/N in modulus at N/2 and N, and |u″| ≤ C_Y/x² for all other x > N/2. So u′ has total variation ≤ C_Y/N, and Σ_n|u_n−2u_{n−1}+u_{n−2}| ≤ C_Y/N. Since (1−q)²Σu_nq^n = Σ(u_n−2u_{n−1}+u_{n−2})q^n for q = e^{−z}, |q| < 1, and |1−e(−s)| = 2sin πs ≥ 4s, the third sum is at most C_Y/(16Ns²) in the limit. This proves the claim.

**Step 3.** |(2πis)^{−1−iy}| = e^{πy/2}/(2πs) and |Γ(1+iy)|² = πy/sinh πy, so |Γ(1+iy)|²e^{πy} = 2πy/(1−e^{−2πy}) = h(−y)². Hence for 1/N ≤ s ≤ ½
 |f(½−s)| = h(−y(½−s))/(2πs)+O(1+1/(Ns²)), |f(−½+s)| = h(y(−½+s))/(2πs)+O(1+1/(Ns²)).
Here y(½−s) = τ+πβ−2πβs and y(−½+s) = τ−πβ+2πβs, and h is smooth; so h(−y(½−s)) = h(−τ−πβ)+O(s) and h(y(−½+s)) = h(τ−πβ)+O(s). Integrate over 1/N ≤ s ≤ ½: the main terms give (log N/2π)[h(−τ−πβ)+h(τ−πβ)]+O(1), the errors ∫(1+1/(Ns²))ds ≤ 3/2 times a constant. For 0 ≤ s ≤ 1/N use |f| ≤ N. ∎

> **Corollary (the condition "gaps ≥ 1" is critical on the scale 1/j).** For B ≥ 0 let c_B be the largest c such that ∫_I|Σ_ja_je(λ_jt)|dt ≥ cΣ_j|a_j|/j for all finite increasing sequences with λ_{j+1}−λ_j ≥ 1−B/j and all a_j ∈ ℂ. Then
>  c_B ≤ h(πB)/π = √(2B)·e^{−π²B}(1−e^{−2π²B})^{−1/2} (B > 0).

*Proof.* β = −B, τ = 0, n_0 = ⌊B⌋+1, j = n−n_0+1 ≤ n. The gaps are 1−B log(1+1/n) ≥ 1−B/n ≥ 1−B/j, and they are positive because n > B. Σ|a_j|/j ≥ Σ_{j≤N/2−n_0+1}1/j ≥ log N−C_B, and ∫_I|f| = (log N/π)h(πB)+O_B(1). ∎ (For B = 1 the bound is 7.3·10^{−5}.) So a proof of C(1) > 0 cannot be stable under the perturbation λ_j → λ_j−B log j with a constant that does not depend on B, although all these sets have density 1. (Whether c_B > 0 for a fixed B > 0 is not decided.)

*The other direction.* For β ≥ 0 the bracket is ≥ h(τ)+h(−τ) = 2(x coth x)^{1/2} ≥ 2, x = πτ/2 (because h decreases, and h(±τ) = (πτ/sinh πτ)^{1/2}e^{∓πτ/2}). So in this family the inequality holds with the constant 1/π+o(1) for every drift β ≥ 0 and every τ; for β = 1/3, 1, … the fractional parts run through all cosets again and again.

*Numerics* (`code_B/n138_mellin.py`, `n138_mellin_tau.py`): slope of ∫_I|f| in log N between N = 400 and 1600, formula in brackets. τ = 0, β = −0.2, −0.1, 0, 0.3, 1: 0.0888 (0.0887), 0.1802 (0.1796), 0.3187 (0.3183), 0.7755 (0.7756), 1.4111 (1.4142). Right end/left end separately for (β,τ) = (0,1): 0.3996 (0.3993)/0.0164 (0.0173); (0.1,0.7): 0.4023 (0.4021)/0.0774 (0.0772); (−0.1,0.5): 0.2072 (0.2072)/0.0276 (0.0280).

**(C) Why exact interpolation on blocks with an L² bound cannot be uniform** (searcher B; numerical). The method of Theorem E of the sheet needs (1/#J)(Σ_J|a_n|)² ≤ C∫_I|f|² for blocks J. For Λ = {n+δ⌊n/L⌋: n < ML}, ½ < δ < 1, this fails: the constant grows like L^{2δ−1}. Computed with the Gram matrix for δ = ¾, M = 16, L = 4, 8, 16, 32: 3.12, 4.45, 6.38, 9.11.

# Part III. The first proof for equal gaps (explicit inverse matrix)

This was the first proof; Part I contains the result and more. It is kept because the lemma gives the norm of an explicit matrix. *Remarks of the hostile reader:* no gap; the runs must be full (no holes) in Theorem 1; in Theorem 2 the hypothesis g ≤ 2 is not needed; item (v) of the sheet was checked for hidden hypotheses, there is none. The same reader found a second explicit matrix for case (1′) (constant 18 in the lemma); with Part I it is not needed.

**Theorem 1.** There is an absolute constant c > 0 such that for all integers L, n ≥ 1, all real g ≥ 1 and all complex a_λ
 ∫_{−1/2}^{1/2}|Σ_{λ∈Λ}a_λe(λt)|dt ≥ c Σ_{λ∈Λ}|a_λ|/r(λ), Λ = ⋃_{j=0}^{n−1}(jP+{0,1,…,L−1}), P = L−1+g.
All gaps between consecutive runs are equal to g. So (2) is answered (g = 5/3), and (1) if all gaps are equal, for example g = 3/2: *the inequality holds*, uniformly in L and n. (1) with gaps of different sizes 3/2, 5/2, … is not covered.

**Theorem 2.** Let L ≥ 1, 1 ≤ g ≤ 2, P = L−1+g, Q ≥ 1. The inequality holds with the constant c_0/Q, c_0 > 0 absolute, for every finite subset {λ_1 < λ_2 < …} of a translate of ⋃_{j∈ℤ}(jP+{0,…,L−1}) with λ_j−λ_1 ≤ Qj for all j. (So the runs may have different lengths and holes, as long as they lie in the blocks jP+{0,…,L−1}.)

## Proof of Theorem 1

Translations of Λ and of the interval change the a_λ only by unimodular factors. So we use the interval (0,1), and Λ begins at 0. Write λ = i+jP, a_λ = a_{ij}, f for the sum, A = ∫_0^1|f|, σ = g−1 = P−L ≥ 0. Then r(λ) = jL+i+1.

**Step 0 (first run).** By item (v) of the sheet Σ_i|a_{i0}|/(i+1) ≤ 260.1·A.

**Step 1 (reduction to a matrix), 0 ≤ σ ≤ 1.** Let D_i(v) = Σ_ja_{ij}e(jv); D_i has period 1. Then f(t) = Σ_ie(it)D_i(Pt). For t = (k+v)/P with integers 0 ≤ k ≤ L−1 and 0 < v < 1 we have t ∈ (0,L/P) ⊂ (0,1) and f(t) = Σ_ie(ik/P)B_i(v), B_i(v) = e(iv/P)D_i(v). Hence
 (1) A ≥ (1/P)∫_0^1Σ_{k=0}^{L−1}|Σ_{i=0}^{L−1}e(ik/P)B_i(v)|dv.

> **Lemma.** Let L ≥ 1, 0 ≤ σ ≤ 1, P = L+σ. For all b ∈ ℂ^L: Σ_i|b_i| ≤ K·Σ_{k=0}^{L−1}|Σ_ib_ie(ik/P)| with K = 392.

By (1) and the lemma Σ_i∫_0^1|D_i| ≤ KPA. Hardy's inequality gives Σ_j|a_{ij}|/(j+1) ≤ π∫_0^1|D_i|. For j ≥ 1 we have r(λ) ≥ jL ≥ (j+1)L/2. So Σ_{j≥1}Σ_i|a_{ij}|/r(λ) ≤ (2π/L)·KPA ≤ 4πKA, and with Step 0 Σ|a_λ|/r(λ) ≤ (260.1+4πK)A.

**Step 2, σ > 1 and P < 8L.** Let L′ = ⌊P⌋ = L+⌊σ⌋. Λ is a subset of ⋃_j(jP+{0,…,L′−1}), a set of the same kind with P−L′ ∈ [0,1). Step 1 for this set, with a_λ = 0 at the new points, gives Σ|a_{ij}|/(jL′+i+1) ≤ (260.1+4πK)A, and r(λ) = jL+i+1 ≥ (L/L′)(jL′+i+1), L′/L < 8.

**Step 3, P ≥ 8L.** Let N = ⌊P⌋, q(x) = Σ_{i<L}b_ie(ix), q̃(x) = q(x)e(−(L−1)x/2). Bernstein's inequality in L¹ gives ∫_0^1|q̃′| ≤ π(L−1)‖q‖_1, and ∫_{N/P}^1|q| ≤ ‖q‖_∞/P ≤ (L/P)‖q‖_1. So
 (1/P)Σ_{k=0}^{N−1}|q(k/P)| ≥ ∫_0^{N/P}|q|−(1/P)∫_0^1|q̃′| ≥ (1−(1+π)L/P)‖q‖_1 ≥ 0.48‖q‖_1 ≥ (0.48/L)Σ_i|b_i|.
As in Step 1, now with k = 0,…,N−1, A ≥ (0.48/L)Σ_i∫_0^1|D_i|, and Σ_{j≥1}Σ_i|a_{ij}|/r(λ) ≤ (2π/0.48)A. ∎

## Proof of the lemma

For σ = 0 the matrix is that of the discrete Fourier transform, K = 1; for L = 1 also K = 1. Let L ≥ 2, 0 < σ ≤ 1, ζ = e(1/P). The points ζ^k, 0 ≤ k ≤ L−1, are different. Let ℓ_k be the polynomials of degree ≤ L−1 with ℓ_k(ζ^m) = δ_{km}. With q(z) = Σb_iz^i we have b = Σ_kq(ζ^k)·(coefficients of ℓ_k), so K can be any upper bound for the numbers K_k = Σ_i|[ℓ_k]_i|.

**1. Explicit inverse.** Let Q(z) = ∏_{k=0}^{L−1}(z−ζ^k). By the q-binomial theorem, with |1−e(y)| = 2|sin πy| and the phases collected,
 Q(z) = Σ_{m=0}^L(−1)^{L−m}e((L−m)(L−1)/(2P))β_mz^m, β_m = ∏_{l=1}^m sin(π(l−1+σ)/P)/sin(πl/P) > 0, β_m = β_{L−m}.
Comparing coefficients in (z−ζ^k)ℓ_k(z) = Q(z)/Q′(ζ^k) gives
 (2) |[ℓ_k]_i| = |Σ_{m=0}^iβ_me(mφ_k)|/|Q′(ζ^k)|, φ_k = (2k+1+σ)/(2P), and Σ_{m=0}^Lβ_me(mφ_k) = 0.
Moreover |Q′(ζ^k)| = ∏_{l≠k}2|sin(π(k−l)/P)| = S/γ_k with
 S = ∏_{l=1}^{L−1}2sin(πl/P), γ_k = ∏_{l=1}^k sin(π(l+σ)/P)/sin(πl/P).
Since φ_{L−1−k} = 1−φ_k and |Q′(ζ^{L−1−k})| = |Q′(ζ^k)|, we have K_{L−1−k} = K_k. So let 0 ≤ k ≤ (L−1)/2; then 0 < φ_k ≤ ½.

**2. The numbers β_m, 1 ≤ m ≤ L/2.** They do not increase for m ≤ (L+1)/2, and β_m ≤ π²σm^{σ−1}. *Proof.* β_m ≤ β_{m−1} because π(m−1+σ)/P ≤ πm/P and the sum of the two angles is ≤ π for 2m ≤ L+1. The factor l = 1 is ≤ σy/sin y ≤ πσ/2, y = π/P < π/2. As cot decreases, the logarithm of the product over 2 ≤ l ≤ m is −Σ_l∫_{l−1+σ}^l(π/P)cot(πx/P)dx ≤ −(1−σ)∫_2^{m+1}(π/P)cot(πx/P)dx = (1−σ)log[sin(2π/P)/sin(π(m+1)/P)]. For m ≥ 2 (so L ≥ 4) sin(π(m+1)/P) ≥ m/P: if m+1 ≤ P/2, it is ≥ 2(m+1)/P; otherwise it is ≥ 2(P−m−1)/P with P−m−1 ≥ L/2−1 ≥ L/4 ≥ m/2. So the product is ≤ (2π/m)^{1−σ} ≤ 2πm^{σ−1}; for m = 1 it is empty.

**3. The partial sums in (2)** are ≤ (1+2π²)X^σ, X = P/(2k+1+σ) ≥ 1. *Proof.* By β_m = β_{L−m} and because the full sum is 0, the sum up to i has the same modulus as a sum of the same kind (with −φ_k) up to L−1−i. So we may assume i ≤ L/2. We have sin πφ_k ≥ 2φ_k = 1/X. Let M = ⌈X⌉. The terms with m < M add up to at most 1+π²σΣ_{m<M}m^{σ−1} ≤ 1+π²(M−1)^σ ≤ 1+π²X^σ. By Abel summation the others add up to at most β_M/sin πφ_k ≤ π²σM^{σ−1}X ≤ π²X^σ.

**4. γ_k ≤ (ek)^σ for 1 ≤ k ≤ (L−1)/2, γ_0 = 1.** *Proof.* log γ_k = Σ_{l≤k}∫_l^{l+σ}(π/P)cot(πx/P)dx ≤ σΣ_{l≤k}(π/P)cot(πl/P) ≤ σ[(π/P)cot(π/P)+log(sin(πk/P)/sin(π/P))] ≤ σ(1+log k).

**5. S ≥ (eP/π)^{1+σ}(2σ+1)^{−σ−1/2}.** *Proof.* h(x) = log(2sin(πx/P)) is concave on (0,P) and ∫_0^Ph = 0. So log S ≥ ∫_{1/2}^{L−1/2}h = −∫_0^{1/2}h−∫_0^{σ+1/2}h, and ∫_0^ah ≤ a(log(2πa/P)−1).

**6. Conclusion.** By 3 and 4 γ_kX^σ ≤ (eP)^σ. So by (2) and 5
 K_k ≤ (L/S)(1+2π²)(eP)^σ ≤ (1+2π²)e^{−1}π^{1+σ}(2σ+1)^{σ+1/2} ≤ 392. ∎

## Proof of Theorem 2

Let λ_1 lie in the block j = 0. All elements of Λ in one block are consecutive elements of Λ in one coset of ℤ. So by item (v) of the sheet the blocks j = 0 and j = 1 contribute at most 520.2·A to Σ|a_λ|/r(λ), with the ranks in Λ. For j ≥ 2 we have λ−λ_1 ≥ (j−1)P ≥ (j+1)P/3, so r(λ) ≥ (λ−λ_1)/Q ≥ (j+1)P/(3Q). Step 1, with a_λ = 0 outside of Λ, gives Σ_{j≥2}Σ_i|a_{ij}|/r(λ) ≤ (3πQ/P)Σ_i∫_0^1|D_i| ≤ 3πQKA. ∎

## Remarks

- *Why it works.* For a set of period P the function f splits: for fixed v the values f((k+v)/P) and the numbers D_i(v) are connected by one fixed matrix, and in the variable v each D_i is an analytic trigonometric polynomial, so that Hardy's inequality can be used for each residue class. In L² the change of the coset by ½ is critical; here only the norm of the inverse matrix from ℓ¹ to ℓ¹ is needed, and it is bounded for all 0 ≤ σ ≤ 1.
- *Other periodic patterns.* The same argument reduces the inequality for the blocks j ≥ 1 of any periodic 1-separated set to the finite matrix (e(μ_ik/P)), μ_i the pattern. *Numerical evidence only:* for integer P and P−1 points per period (random step patterns, P = 11, 21, 41) the norm of the inverse was at most 1.079, reached for two equal runs with two gaps 3/2. The first block of a general pattern is not covered by item (v).
- The theorem says nothing about runs whose lengths or gaps vary without such a pattern, so the question C(1) > 0 stays open.

## Numerical checks

Formula (2) agrees with the directly inverted matrix for L = 2, 3, 7, 20 and σ = 0.1, 0.5, ⅔, 0.9, 1. max_kK_k for L = 4000 (sample of k): 1.001, 1.015, 1.041, 1.079, 1.132, 1.183, 1.226, 1.273 for σ = 0.05, 0.2, 0.35, 0.5, ⅔, 0.8, 0.9, 1. The bounds in 2, 4 and 5 hold for these σ with L = 4000.
