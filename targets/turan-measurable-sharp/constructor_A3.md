Curated by Paata Ivanisvili

# N129, measurable sets, intermediate spread: third report of constructor A

Case (b): n real frequencies in one interval of length K(n−1)/|I|, spread > κ_0(n−1)/|I|, |E| > δ_0|I|, E ⊂ I measurable. Wanted: sup_I|p| ≤ e^{o(n)}(4|I|/|E|)^{n−1} sup_E|p|. Started 7:55 PM PT, 29 December 2026; this version 8:13 PM PT. Statements only: `statements_A3.md`.

**Status: OPEN, with a reduction.** Theorem R [proved]: the whole case follows from one inequality (S) for extremal pairs (frequencies, set): the maximum of |p|² on E is at least (2n−1) times its mean on E. **(S) is not proved.** It holds at the global maximum in all numerical tests, but fails at some local maxima with much smaller values, so a proof must use global maximality. I know no route to (S) (Section 5). For |E| ≥ (1 − c(K))|I| the case is settled by a theorem of the project paper `paper/turan-small-sets` (Section 3); this is not new.

## 1. Notation and claims

N = n − 1. H_Λ is the span of e^{iλt}, λ ∈ Λ (with t^ke^{iλt} for repeated λ), Λ a list of n real numbers. For E ⊂ [0, 1], |E| > 0,

 κ(Λ, E) = min{∫_E|p|² : p ∈ H_Λ, p(0) = 1}.

𝓛_K = {Λ : max Λ − min Λ ≤ KN}, κ_*(δ) = inf{κ(Λ, E) : Λ ∈ 𝓛_K, E ⊂ [0, 1], |E| = δ}, 0 < δ < 1. (Λ, E) is an *extremal pair* if Λ ∈ 𝓛_K and κ(Λ, E) = κ_*(|E|); p is then its minimiser, m = ess sup_E|p|².

> **Theorem R.** Let n ≥ 2, K > 0.
> (a) For every δ ∈ (0, 1) there is an extremal pair with |E| = δ, and then E = {t ∈ [0, 1] : |p|² ≤ m} up to a null set.
> (b) κ_* is increasing and locally Lipschitz, and κ_*′(δ) = m wherever the derivative exists.
> (c) If every extremal pair satisfies
>  (S) |E|·ess sup_E|p|² ≥ (2n − 1)∫_E|p|²,
> then sup_I|p| ≤ C√n(4|I|/|E|)^{n−1} sup_E|p| for all measurable E ⊂ I and all p with n real frequencies in an interval of length K(n − 1)/|I|. If only
>  (S_ε) |E|·ess sup_E|p|² ≥ (2(1 − ε)N + 1)∫_E|p|² for |E| > δ_0(η)
> holds, δ_0(η) from Theorem A of `constructor_A.md`, then sup_I|p| ≤ C√n·δ_0^{−εN}((4 + η)|I|/|E|)^{N} sup_E|p|.
> (d) If m < 1 and max Λ − min Λ < KN, then |E|m/∫_E|p|² = 1 + 2|Re p′(0)| and Re p′(0) ≤ 0. So (S) says: |p| leaves its maximum point 0 at least as fast as (1 − t)^N.

So (b) of the target needs only (S_ε) with some ε = ε(n) → 0.

## 2. Proof of Theorem R

C, c are absolute constants. We use Nazarov's theorem with the constant 316, and Theorems A and B of `constructor_A.md`.

**(a)** Let 𝒲_δ be the set of measurable w: [0, 1] → [0, 1] with ∫w = δ, and κ(Λ, w) = min{∫|p|²w : p ∈ H_Λ, p(0) = 1}. Take Λ_k ∈ 𝓛_K, w_k ∈ 𝒲_δ and minimisers p_k with κ(Λ_k, w_k) → inf. We may assume min Λ_k = 0. |{w_k ≥ δ/2}| ≥ δ/2, so on a set of measure ≥ δ/4 we have |p_k|² ≤ (8/δ²)∫|p_k|²w_k ≤ 8/δ, and by Nazarov's theorem sup_{[0,1]}|p_k| ≤ M(n, δ), locally bounded in δ. p_k solves Π_j(D − iλ_{k,j})p_k = 0, D = d/dt, with bounded coefficients; so its derivatives of order ≤ N at 0 are bounded (otherwise a normalised limit would be a nonzero solution that vanishes on [0, 1]). For a subsequence Λ_k → Λ ∈ 𝓛_K, p_k → p ∈ H_Λ uniformly on [0, 1], p(0) = 1, w_k → w ∈ 𝒲_δ weakly*. Hence ∫|p|²w = inf. |p|² is not constant, because constant modulus gives ∫|p|²w = δ, and some p has a smaller integral (Λ = 0, p = 1 − ϵt). So |p|² is real analytic without level sets of positive measure, and by the bathtub principle ∫|p|²w ≥ ∫_{E}|p|² for the sublevel set E = {|p|² ≤ m} of measure δ, with equality only for w = 1_E. So (Λ, E) is extremal and w = 1_E. The same argument for a given extremal pair shows that its set is the sublevel set. ∎

**(b)** Let (Λ, E) be extremal, |E| = δ, f = |p|². For 0 < τ < δ let E′ = {f ≤ m_τ} ⊂ E, |E′| = δ − τ. Then κ_*(δ − τ) ≤ ∫_{E′}f ≤ κ_*(δ) − τm_τ, and m_τ → m as τ → 0. For 0 < τ < 1 − δ let E″ = {f ≤ m^τ}, |E″| = δ + τ: κ_*(δ + τ) ≤ κ_*(δ) + τm^τ, m^τ → m (f is continuous and takes values > m, because δ < 1), and m^τ ≤ M(n, δ)². So κ_* is increasing and locally Lipschitz, and its derivative, where it exists, is ≥ m and ≤ m. ∎

**(c)** *One side.* Let |p(x)| = sup_I|p|. One of the two parts of I ∖ {x}, say I_+, satisfies |E ∩ I_+|/|I_+| ≥ |E|/|I|. After an affine map (and t ↦ −t) I_+ = [0, 1], x = 0, and Λ ∈ 𝓛_K. So it is enough to bound |p(0)| for E ⊂ [0, 1], |E| = δ.
 *Small δ.* Let |p(0)| = 1, G(δ) the best constant in |p(0)| ≤ G(δ)sup_E|p|, |E| = δ. The part of E where |p|² ≤ (n/δ)∫_E|p|² has measure ≥ (1 − 1/n)δ. So

 (2.1) κ_*(δ) ≥ (δ/n)G((1 − 1/n)δ)^{−2}.

 With Theorem B, δ^NG(δ) → 2^{2N−1}, we get liminf_{δ→0} κ_*(δ)δ^{−(2N+1)} ≥ c n^{−1}4^{−2N}. With Theorem A, for δ ≤ δ_0(η): κ_*(δ) ≥ c n^{−1}(4 + η)^{−2N}δ^{2N+1}.
 *Integration.* By (b), (S) says δκ_*′(δ) ≥ (2N + 1)κ_*(δ) for almost all δ. So δ^{−(2N+1)}κ_*(δ) is nondecreasing, and it is ≥ c n^{−1}4^{−2N} for all δ. Therefore |p(0)|² ≤ (n/c)(4/δ)^{2N}δ^{−1}∫_E|p|² ≤ (n/c)(4/δ)^{2N}sup_E|p|². With (S_ε) only δ^{−(2(1−ε)N+1)}κ_*(δ) is nondecreasing on (δ_0, 1), so κ_*(δ) ≥ κ_*(δ_0)(δ/δ_0)^{2(1−ε)N+1} ≥ c n^{−1}(4 + η)^{−2N}δ^{2N+1}δ_0^{2εN}. ∎

**(d)** f = |p|² is real analytic, so E is a finite union of intervals up to a null set; f = m at their end points in (0, 1). For c near 1, t ↦ p(ct) belongs to H_{cΛ}, cΛ ∈ 𝓛_K, and has the value 1 at 0; so ∫_Ef(ct)dt has a minimum at c = 1 and ∫_Etf′ = 0, that is Σ±e f(e) = ∫_Ef =: κ (end points e, + for right ends). If 1 ∉ E, this is κ = mδ, impossible since f < m on a part of E. So 1 ∈ E and κ = mδ − (m − f(1)). As m < 1 = f(0), 0 ∉ E and ∫_Ef′ = Σ±f(e) = f(1) − m. Finally p′ ∈ H_Λ, and ∫_Eq p̄ = κq(0) for q ∈ H_Λ gives ∫_Ef′ = 2κRe p′(0). So 2κ|Re p′(0)| = m − f(1) = mδ − κ ≥ 0. ∎

## 3. Remarks

1. *Sets of almost full measure.* For K ≥ 1, η > 0 there is c(K, η) > 0 with sup_I|p| ≤ e^{ηN}sup_E|p| if the spread is ≤ KN/|I| and |I ∖ E| ≤ c|I|: Theorem T1 of `paper/turan-small-sets` with a small θ and then a small h. So in case (b) only δ_0 < |E|/|I| < 1 − c(K) remains.
2. *Why (S) is natural.* For polynomials (Λ = 0) and E ⊂ (0, 1] the extremal polynomial is p = Π(1 − t/t_k) with t_k ∈ (0, 1] (exact paper, Section 7). So: let c be the mean of the t_k, 0 < λ < 1, E_λ = c + λ(E − c), q(t) = Π(t − c − λ(t_k − c)). Then ∫_{E_λ}|q|² = λ^{2N+1}∫_EΠ(t − t_k)² and Π(c + λ(t_k − c)) ≥ Πt_k (log is concave). So κ(0, E_λ) ≤ λ^{2N+1}κ(0, E): shrinking the set by λ gains the full factor λ^{2N+1}, which is (S) in finite form. For Λ ≠ 0 the same change of zeros at fixed Λ changes the factor ∫e^{i tr(ΛUTU*)}dU in det(e^{iλ_jt_k}), and the sign of this change is not under control.
3. (S) would follow if log(1/κ_*) were a concave function of log(1/δ): it lies below its asymptote then.

## 4. Numerical results (`code_A/`, evidence only)

`joint_X.py`: maximisation of 1/κ(Λ, E) over all n frequencies and over unions E of 2 or 3 intervals, |E| = δ, analytic gradient, 330 bit arithmetic, 40 starts each; (n, δ) = (6, 0.4), (6, 0.3), (8, 0.5), (8, 0.4), (10, 0.3), (10, 0.6). `slope_scan.py`: 41 to 58 converged runs each for (n, δ) = (4, 0.3), (6, 0.15), (6, 0.7), (8, 0.3), (8, 0.5), (10, 0.4).
* The largest value is always the one of coinciding frequencies and E = [1 − δ, 1], that is the value in the L² conjecture (X). No counterexample.
* All other local maxima are far below, measured by (1/2N)log of the quotient: one frequency away from the rest −0.24 (n = 8, δ = 0.5), two clusters −0.45 to −0.64, progressions −0.59 to −0.75.
* ρ = |Re p′(0)|/N (so (S) is ρ ≥ 1): ρ = (1/N)Σ1/t_k > 1 at the global maximum, but ρ < 1 at several other local maxima (for example 0.99, 0.86 and 0.31 for n = 6, δ = 0.7).

## 5. What is missing, and what was tried

**Missing:** (S_ε) with ε → 0 for extremal pairs with δ_0 < |E| < 1 − c(K). Equivalently: for each extremal pair and small τ > 0 a set of measure (1 − τ)|E| and a list Λ′ ∈ 𝓛_K whose κ is at most (1 − (2N + 1 − o(N))τ)κ(Λ, E).

* *First-order conditions* (all moves of E, dilation and single moves of the frequencies, moves of the zeros) are used up in Theorem R: each of them gives the same number m|E|/∫_E|p|². They hold also at the local maxima where (S) fails.
* *Moving the frequencies to a grid (hint 1).* Small moves are not harmless: for p = (1 − e^{iht})^N the zero of order N at 0 is repeated at d = 2π/h; if the frequencies are moved by ±ε with random signs, the value at d becomes of order εdN^{−1/4} in place of 0. So the growth for a set near {0, d} drops by a factor exponential in N. One could hope only for a comparison upwards, towards resonant lists; I found no such inequality.
* *Determinants (hint 2).* For Fekete points the quotient of the two determinants is again an exponential sum with N real zeros in E. |∫e^{i tr(ΛUTU*)}dU| ≤ 1 helps at the point 0; on E a lower bound for the mean of its logarithm is needed. For small spread this is constructor B's Theorem C. For two clusters of frequencies the integral has zeros in I as soon as the spread is larger than N/|I|, and the perturbative argument ends.
* *Progressions with weights 0 (hint 3).* A list with n terms in a progression with M + 1 terms gets the exponent M from Theorem P. This helps only if M = N + o(N).
* *Averaging as in the exact interval theorem* moves the dual function to the right into the gaps of E; the loss is not small when E has gaps.

**Decision (8:13 PM PT):** no route left from my side for (S). Case (a) was not started: it contains the same difficulty, because the cluster in (a) may have intermediate spread.

## 6. Steps an auditor should attack

1. (a): compactness for Λ_k with coalescing frequencies; the use of w ∈ 𝒲_δ. (The bound max Λ − min Λ ≤ KN is essential: without it fast oscillating sets E could prevent the existence of extremal pairs.)
2. (b): m^τ → m from the right.
3. (c): the class 𝓛_K is kept in the reduction to one side; Theorem B is used for fixed n, δ → 0.
4. (d): the end points 0 and 1 of [0, 1].
