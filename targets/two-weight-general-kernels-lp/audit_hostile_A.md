Curated by Paata Ivanisvili

# Hostile audit: two-weight-general-kernels-lp/constructor_A.md (N017, n = 1, all p)

Text: version 2, md5 635cbec7f122c3b1536cec595a62cb90 (checked). Work: 29 December 2026, 23:05 PT -- 23:20 PT. I have not opened any blind reconstruction. Theorem 3 of constructor_S2.md is taken as given (hostile audit EX/n017_audit_hostile.md: VALID WITH FIXES).

## Verdicts

| Statement | Verdict |
|---|---|
| (1.1)-(1.3), Proposition 0 (p = 2, all k in K(C_0), degenerate ones included) | **VALID**, given Theorem 3. A second source for it is Corollary 5.5 of arXiv:2612.37913 (unrefereed) |
| Section 2, Lemma 1 (suppressed kernels, tests for k_phi) | **VALID** |
| Lemma 2, Proposition 3 (two-weight Tb theorem, p = 2) | **VALID** |
| Lemmas 4-7 (weights, selection, A_2 for the new measures) | **VALID** |
| **Theorem 1** (all kernels, 1 < p < infinity) | **VALID** |
| 8.1, 8.2, Lemma 8, **Theorem 2** (non-degenerate kernels, tests alone) | **VALID** |
| Proposition 9 (the L^p embedding fails in the model) | **VALID** |
| Section 0 "Known", Section 10 "Ideas", sheet text in Section 11 | **VALID WITH FIXES**: credits. Three corrections, complete texts below (issues 1-3) |

No gap in a proof was found. The main defect is the credit (issue 1): the text says that two ideas of the preprint of Li, Sawyer, Shen and Wick are used; in fact Sections 2-5 and 7 follow Sections 2 and 3 of that preprint lemma by lemma.

## Answers to the five questions of the task

1. *From p = 2 to p.* Correct (A, B below). The weights give the p = 2 tests for the unsuppressed kernel; Lemma 1 gives them for all k_φ with one constant; 𝒜_h(μ,ν) does not contain the kernel. The bad intervals have small mass for the measure that is changed; for the other one nothing is needed. The norm is finite a priori: ‖T_φ‖ ≤ sup|k|(α(ℝ)β(ℝ))^{1/2}, and the final constant does not depend on this bound.
2. *Suppressed kernels.* Correct: φ is 1-Lipschitz and averaged on the scale |x−y|, so the constants of k_φ do not depend on φ. Proposition 0 has no lower bound for |k| in its hypotheses. Tests for k_φ follow from those for k by Lemma 1.
3. *Theorem 2.* Correct for complex and vector kernels and with common point masses (C below).
4. *Truncations.* Correct; no limit is taken (D below).
5. *Credit.* Not sufficient: issues 1-3.

## Steps

| Step | What I checked | Result |
|---|---|---|
| (1.1) | smallest dyadic interval containing x ≠ y; Σ_j 2^j 2^{−2j}\|I\|² | correct |
| (1.2) | z itself: monotone limit \|I\| → 0; blocks A_i×A_i by Hilbert-Schmidt; the two Hardy operators. The quoted Hardy inequality must allow atoms: own proof below (issue 4) | correct |
| (1.3) | complex zero of q: \|x−ζ\| ≥ \|x−Re ζ\| ≥ s(x) ≥ 2^l; J ⊂ I because 3θ2^l < s(x); x ∉ I: near part empty; overlap of the J | correct |
| Proposition 0 | Theorem 3 needs only k ∈ 𝒦(C₀), bounded, bounded range, k(x,x) = 0, tests on 1_Qq with complex affine q, norm over ℝ; no lower bound for \|k\| | correct |
| (2.1)-(2.3) | derivatives of r^{−1}ζ((x−v)/r) in (x,r) have integral 0 in v; Lip₁ gives \|D^iφ_r\| ≤ Cr^{1−i} for every φ ∈ Lip₁, however fast φ changes, because φ is averaged on the scale r; φ_r ≤ 255r where ξ^{(i)} ≠ 0; constants do not depend on φ | correct |
| Lemma 1 | 2^{12}\|J\| ≤ φ < 2^{14}\|J\| on J; k_φ = 0 on J×3J; if k_φ ≠ k then \|J\| ≤ r ≤ 2⁹\|J\|; overlap of J*; Q∩3J ⊃ Q∩J is an interval of positive length | correct |
| Lemma 2, O | countable union; α(O) ≤ (2/κ)α(Q). Only α(O) is needed: β does not change in this step, so no smallness in β is used | correct |
| Lemma 2, (4.4) | own derivation below | correct |
| Lemma 2, absorption | 𝐍 ≤ sup\|k\|(α(ℝ)β(ℝ))^{1/2} < ∞ for the same α, β, ψ before absorption; order ε; κ, t; M | correct |
| Proposition 3 | (4.1) for f = 1, all α, β, ψ from Proposition 0 for k_φ; then T*, 𝔹 = all pairs with (R) and the same δ, C_g, closed under restriction (also to a point) | correct |
| Lemma 4 | intervals: weak type with constant 2; r/(1+δ) > 1; M_σ sublinear for series | correct |
| Lemma 5 | all six inequalities derived again; (R) for (μ,u) with C = C(c₁,δ) | correct |
| Lemma 6 | (5.5): (2−p′)/p′ = 1/r, minimizer Φ^{2−p′}; separation in ℱ by compactness, in 𝒢 with values +∞ through u′ and η → 0; weak lower semicontinuity; monotone in u in the right direction for both kinds | correct |
| Lemma 7 | quantifiers: ℱ, 𝒢 contain the pairs for ALL f, h, so f = u^{−1}(…), h = v(…) may depend on u, v; h ∈ L^r(w) ⊂ L^{p′}(w) since p′ < r | correct |
| Section 7 | restriction to [−R,R]; v first, then u₀, then u; mixed families cost a factor 2; constants do not depend on ε₁, R, sup\|k\| | correct |
| 8.1, 8.2 | \|k(x,y)−k(x,c_I)\| ≤ ½c₀/\|x−c_I\|, also for vector and complex k, since only the modulus of ∫_Ik dσ is used; one pair (a,b) per finite family; S = I∪R, R, L∪I, L are intervals or points | correct |
| Lemma 8 | own derivation below; common point masses do no harm: Π(I) omits the diagonal and Π(I^{(l)}) → 0 | correct |
| 8.4 | components of k_{a,b} ∈ 𝒦(CC₀) uniformly in a, b; tests of the component at the same (a,b), pairs of 8.2 at other (a,b): both are ≤ CK | correct |
| Proposition 9 | F_m, the recursion P(τ)F = 0, P(1) ≠ 0 iff p′−1 ∉ {0,…,N}; ℓ² against ℓ^p on M+1 points | correct |

## The points that decide the validity: own derivations

**A. From tests on g1_I to tests on 1_I (Lemma 2).** Fix φ ≥ ψ, Q, X = g/m_Q. Three parts of Q are treated separately. (i) O, the union of the I ⊂ Q with m_I > κm_Q: α(O) ≤ (2/κ)α(Q), and T_φ(1_Oα) costs ≤ (2/κ)^{1/2}𝐍α(Q)^{1/2}. (ii) {X < t}∖O: cost ≤ (C_gt^δ)^{1/2}𝐍α(Q)^{1/2} by the second half of (R). (iii) E = {X ≥ t}∖O: for y ∈ E and x ∈ Q we have ρ(y) = 0, ρ(x) ≤ |x−y|, so k_φ(x,y) = k_{φ₁}(x,y) exactly, not only approximately; and α = h^{−1}α₁, h = min(X,M) ≥ t. So the cost is t^{−1/2}𝐍₁α(Q)^{1/2}, 𝐍₁ the norm of the suppressed family φ′ ≥ φ₁ for (α₁,β_Q). For 𝐍₁ only the tests on indicators for α₁ are missing. A test on 1_A for α₁ is a test on (X−e)1_A for α. If m_A ≤ κm_Q, reverse Hölder gives ‖e1_A‖²_α ≤ CM^{−δ}κ^{1+δ}α₁(A), and X1_A is a multiple of g1_A. If m_A > κm_Q, then A lies in one component of O, so φ′(x) ≥ dist(x,ℝ∖A) on A, and k_{φ′}(x,y) ≠ 0 forces |x−y| > dist(x,ℝ∖A)/256: the kernel is dominated by the Hardy kernels at the two end points of A. *On a bad interval no test is used at all.* Result:
  𝐓_{1,ψ} ≤ Ct^{−1/2}M^{1/2}F+[C_g^{1/2}t^{δ/2}+(2/κ)^{1/2}+Ct^{−1/2}κ^{(1+δ)/2}M^{−δ/2}]𝐍,
and the bracket is made ≤ ε by the choice κ, t, then M. The constant C_* of (4.1) enters only through C; it is the same for (α₁,β_Q,φ₁) as for (α,β,ψ), because (4.1) is assumed for all measures. This answers the question on the bad intervals: their mass is small for the measure that is being changed; for the other measure nothing is needed, and in the second application the roles are exchanged.

**B. Both weights at once (Lemma 6).** v is fixed first. The forward tests need ∫A²v dw ≤ C∫D²u dσ, which gets easier when u grows; the backward tests need ∫A²u^{−1}dσ ≤ C∫D²v^{−1}dw, which gets easier too. So u₁, u₂ can be found separately and added, and the A₁-type majorant of Lemma 4 may be taken afterwards. For p > 2 this is where duality is used twice: L^{p/2} against L^r for u₁, and ‖Φ‖²_{p′} = min_{‖u‖_r ≤ 1}∫Φ²u^{−1} for u₂. With u dμ = dσ and v^{−1}dν = dw the two inequalities are the p = 2 tests on u1_I and v^{−1}1_I, for the unsuppressed kernel; Lemma 1 transfers them to all k_φ. 𝒜_h(μ,ν) does not contain the kernel, so it is trivially uniform in φ.

**C. Tests imply A₂ for (μ,ν) without oddness (Lemma 8).** From 8.2: μ(I*)(σ(I)/σ(I*))²∫_{E(I,I*)}|x−c_I|^{−2}dν ≤ CK₁, and the dual inequality. *Near part.* Divide I into 10Λ intervals; let i₀, j₀ carry the largest parts of μ and ν. By (5.2), (5.3) they also carry fixed fractions of σ and w (this is where the A₁-type condition enters; for w only with the power 1/θ). So μ(I)ν(I_j) ≤ CK₁|I|² for |j−i₀| > Λ and ν(I)μ(I_i) ≤ CK₁|I|² for |i−j₀| > Λ. If |i₀−j₀| > Λ, the first one with j = j₀ bounds everything. If not, what is left lies in I×I with both points in one interval of length ≤ |I|/2, and one iterates; Σ4^{−l} converges, and the rest tends to μ×ν{x ≠ y ∈ ⋂I^{(l)}} = 0. A common point mass sits in all I^{(l)} and never enters. *Tail.* On a block of indices on which w(I_i) at most doubles, one application of the dual inequality with I* = the largest interval of the block bounds the whole sum; the i₃+1 exceptional indices are bounded by the near part; passing from ν(I) to ν(I_{s_n}) gains 2^{−nθ}. For the other tail use σ and (5.2), θ = 1.

**D. Truncations.** No limit a → 0 or b → ∞ is taken. For fixed (a,b) the kernel is bounded with bounded range, so Theorem 3 and Proposition 3 apply with constants that do not depend on (a,b); the tests at other (a′,b′) enter only through 8.2, and only to bound the measures.

## Issues

**1 (to be fixed; credit, the main issue).** Section 0: "two of its ideas are used (factorization with one weight on each side, change of the measure together with suppressed kernels)"; Section 10 says the same. That is too little. Comparison with arXiv:2612.37913v1 (opened: Sections 1-3, 5.6, 7.3):

| This text | Preprint |
|---|---|
| (2.1), (2.2), W_φ, the numbers 64, 65, 255, 256; (2.3) | Section 3.1, (4.1); proof of Lemma 3.2 ("We claim that for y ∈ Q∖W …") |
| (R); Proposition 3 | (2.1); Theorem 2.1 (Riesz transforms) |
| Lemma 1; Lemma 2 with (4.1)-(4.4), h = min(X,M), e = (X−M)_+, order κ, t, M | Lemma 3.1; Lemma 3.2 with (3.2), (3.3), (3.6), same h, e, same order |
| Lemmas 4, 6; Lemma 5 | Lemma 2.2; (2.6)-(2.8), Section 2.5 |
| (1.3) | proof of Corollary 5.5 (also in this project: two-weight-t1-corollaries, Prop. 6.1) |
| Lemma 8, Step 2 (blocks on which the measure does not grow) | Section 2.3, "The sum over annuli" |
| 8.2, splitting T(1_Iσ) = T(1_{I∪R}σ)−T(1_Rσ) | Sawyer, arXiv:2302.13920, Lemma 3 (Hilbert transform, p = 2); compare (2.3) of the preprint |
| 8.1, Lemma 8, Step 1 (halving, any non-degenerate kernel, weights u, v) | *not there*: they use (x−y)K(x−y) = 1, (2.4) |

Really simpler here: components of O instead of 15ⁿ grids, Hardy's inequality at two end points instead of annuli and a smaller outer radius.

**2 (to be fixed; wrong attribution).** "For doubling measures, all n, all 1 < p < ∞ and smooth Stein elliptic kernels a quadratic theorem … is due to Sawyer and Wick (arXiv:2211.01920)." This is the claim of versions 1-4. In versions 5 and 6 (and in the title of the printed paper, J. Geom. Anal. 35 (2025), 44) the theorem is only for λ-fractional *vector Riesz transforms*; Acknowledgement 1 there: a referee found "a serious error in our treatment of the stopping form, whose fix resulted in the restriction to fractional Riesz transforms". For Stein elliptic kernels they need the pivotal condition. So for general kernels and p ≠ 2 I found no earlier testing theorem without such a side condition, not even for doubling measures.

**3 (to be fixed; the conjecture).** Hytönen-Vuorinen, Conjecture 4.2, has *global* tests (no factor 1_{I_i} on the left). With local tests they propose, in (4.10), three conditions: tests, the quadratic Muckenhoupt-Poisson condition (4.8), and weak boundedness (4.9). The 𝒜_p of this text is their (4.8) up to a factor 3 and has to be named so. Missing reference: Sawyer and Wick, Mathematika (2026), DOI 10.1112/mtk.70158, arXiv:2308.10733 (both conjectures for 4/3 < p < 4 under extended energy conditions).

*Text of the fix for 1-3, in place of the paragraph "Known." in Section 0:*
> *Known.* Hytönen and Vuorinen (Mathematika 64 (2018)) conjectured that the quadratic tests without the factors 1_{I_i} on the left characterize the boundedness of the Hilbert transform from L^p(σ) to L^p(w) (Conjecture 4.2), and they proposed the local tests 𝒯_p, 𝒯*_{p′} together with the quadratic Muckenhoupt-Poisson conditions 𝒜_p, 𝒜*_{p′} (their (4.8), with |y−c_I| in place of |I|+|y−c_I|) and a weak boundedness condition ((4.10)). Sawyer and Wick (arXiv:2308.10733) proved both for 4/3 < p < 4 under extended energy conditions. That the local tests alone suffice, for the vector of Riesz transforms in ℝⁿ, n ≥ 1, all measures and all p, is Theorem 1.1 of the unrefereed preprint [LSSW2] of Li, Sawyer, Shen and Wick (arXiv:2612.37913, 22 December 2026). Proposition 0 for real k that vanish outside a ≤ |x−y| ≤ b is Corollary 5.5 there, with a constant independent of a, b; for complex k take real and imaginary parts. **Sections 2-5 and 7 below follow Sections 2 and 3 of [LSSW2]** with k ∈ 𝒦(C₀) in place of the Riesz transforms: (R) is their (2.1), Proposition 3 their Theorem 2.1, Lemmas 1 and 2 are their Lemmas 3.1 and 3.2, Lemmas 4-6 their Lemma 2.2 with (2.6)-(2.8). Step 2 of Lemma 8 is the argument at the end of their Section 2.3. On the line the proofs become shorter; they are complete here, and the preprint is not used as a black box. *New* are the statement of Theorem 1 for all kernels (given Corollary 5.5, an observation on their method) and Theorem 2 for p ≠ 2 and kernels other than 1/(x−y): the tests imply 𝒜_h(μ,ν) ≤ CK for every non-degenerate kernel (8.1, 8.2, Step 1 of Lemma 8), where [LSSW2] uses (x−y)K(x−y) = 1. For p = 2 Theorem 2 is Theorem (cond)(b) of the sheet with Theorem 3 of `constructor_S2.md`. For doubling measures Sawyer and Wick (arXiv:2211.01920v6) proved a quadratic theorem, with outputs on tripled cubes, for λ-fractional vector Riesz transforms, all n and all 1 < p < ∞; versions 1-4 claimed it for all smooth Stein elliptic kernels, which was withdrawn. *Not claimed:* n ≥ 2 for p ≠ 2; any criterion for degenerate kernels beyond Theorem 1.

*Text of the fix for 1 in Section 10, in place of the sentence "The combination of both with a change of the measure … (the components of O, Hardy's inequality at the end points)":*
> The scheme of Sections 2-5 and 7 (selection of the two weights, regularity (R), Tb theorem with one test function on each side, two changes of the measure with suppressed kernels) is that of Li, Sawyer, Shen and Wick (preprint, 22 December 2026, unrefereed), who carry it out for the Riesz transforms; the correspondence of the lemmas is given in Section 0. All steps are proved here, in a simpler form that uses the order of the line (the components of O, Hardy's inequality at the end points). The splitting T(1_Iσ) = T(1_{I∪R}σ)−T(1_Rσ) on R in 8.2 is that of Sawyer (arXiv:2302.13920, Lemma 3: Hilbert transform, p = 2). For single intervals and all non-degenerate kernels, 1 < p < ∞, the A_p conditions follow from the tests by Theorem (locA)(i) of the sheet; Section 8 is the version for the measures μ, ν.

*Text for Section 11, in place of "For the Hilbert transform this was conjectured by … \cite[Corollary~5.5]{LSSW2}.":*
```latex
For the Hilbert transform Hyt\"onen and Vuorinen \cite{HV} conjectured this with the global tests (without $\mathbf 1_{I_i}$ on the left); with the local tests it is contained in the preprint \cite[Theorem~1.1]{LSSW2} on the vector of Riesz transforms, $n\ge1$. The passage from $p=2$ to $p\ne2$ follows \cite[Sections~2 and~3]{LSSW2}, with complete proofs for all kernels of $\mathcal K(C_0)$ on the line; new is that the tests imply the $A_2$ condition for the measures that occur there, for every non-degenerate kernel. For $p=2$ and general kernels, with the one-tailed $A_2$ conditions assumed, see \cite[Corollary~5.5]{LSSW2}.
```

**4 (cosmetic).** (1.2) quotes Muckenhoupt 1972 for Hardy's inequality with two measures. His theorem is stated for weights; here atoms occur, and < and ≤ matter. *Add:* "For general measures: let S(t) = σ{0 < |y−z| ≤ t}, W(t) = ∫_{|x−z|≥t}|x−z|^{−2}dw, W⁺(t) = ∫_{|x−z|>t}|x−z|^{−2}dw, and σ{0 < |y−z| < ϱ}W(ϱ) ≤ B² for ϱ > 0; letting ϱ ↓ t, S(t)W⁺(t) ≤ B². By the Cauchy-Schwarz inequality with the weight S(|y−z|)^{1/2}, and because ∫_{0<|y−z|<t}S(|y−z|)^{−1/2}dσ ≤ 2σ{0 < |y−z| < t}^{1/2} and ∫_{|x−z|>t}|x−z|^{−2}W(|x−z|)^{−1/2}dw ≤ 2W⁺(t)^{1/2},
  ∫|x−z|^{−2}(∫_{0<|y−z|<|x−z|}|f|dσ)²dw ≤ 2B∫f(y)²S^{1/2}∫_{|x−z|>|y−z|}|x−z|^{−2}W^{−1/2}dw dσ ≤ 4B∫f²(SW⁺)^{1/2}dσ ≤ 4B²‖f‖².
The other operator is the adjoint with σ and w exchanged."

**5 (cosmetic).** Trivial cases. Lemma 2: "We may assume F < ∞." Section 7: "If K = 0, replace K by K+η in Lemma 6 and let η → 0." Section 8: the constant also depends on the fixed functions χ, ζ, ξ.

**6 (cosmetic).** Section 10, "every kernel for which a condition of A_p type is necessary at all scales" is not defined. *Replace by:* "every kernel k ∈ 𝒦(C₀) with |k(x,y)| ≥ c₀|x−y|^{−1} (Theorem 2), and, by Theorem 1, for every kernel for which 𝒜_p+𝒜*_{p′} ≤ C sup_{a,b}‖T_{a,b}‖ is known".

## Does the theorem answer the question of the sheet? What is open?

The printed question asks for a necessary and sufficient condition for a Calderón-Zygmund operator T: L^p(u) → L^p(v). On the line Theorem 2 answers it for every 1 < p < ∞, all pairs of measures and every smooth kernel with |k| ≥ c₀/|x−y|, in the sense that is usual since Sawyer: tests on indicators, for p ≠ 2 in the ℓ²-valued form, which cannot be replaced by scalar tests (known counterexamples, cited on the sheet). Open: n ≥ 2, p ≠ 2 for kernels other than the vector of Riesz transforms; degenerate kernels (one Riesz transform), where Theorem 1 gives only a sufficient condition. So I agree with PARTIAL.

## Novelty and credit

*Theorem 1:* new as a statement (two web searches, the preprint and its remarks after Corollary 5.5: general kernels occur there only for p = 2), but the method is that of the preprint; I would call it a corollary of the method. *Theorem 2:* new for p ≠ 2 and all kernels other than 1/(x−y), also for doubling measures (issue 2). The new step is short but real: A₂ for the changed measures from tests, without oddness or constant sign. *No idea is used without any mention, but the extent of the use is understated*; with the texts above the credit is right.

## Numerics and reading beyond the task (evidence only)

`n017_lp_audit_code/degen.py`: hill climbing for large values of N/(𝒜_p+𝒜*_{p′}+𝒯_p+𝒯*_{p′}) (Theorem 1) with *degenerate* kernels c_±(log|x−y|)/|x−y|, c_± random trigonometric sums, in half of the runs c_− = 0. p = 2: 4, 8, 16, 24 atoms, largest value 0.33; p = 4: 4, 6, 8, 12 atoms, largest value 0.34. No growth. For p = 4 the norm and the four constants are computed from below only; this proves nothing.

I read Sections 3-5 of constructor_S.md (the base of Theorem 3) once for n = 1, r = 1 and found no error. This was not an audit.

**Not checked:** Theorem 3 itself (own audit and blind reconstruction); the file log_A.md on n ≥ 2; the numerical programs of the constructor.
