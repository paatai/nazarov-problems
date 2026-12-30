Curated by Paata Ivanisvili

# Hostile audit: N191, packing measure of C_a + λC_b, new results (constructor_A.md, target packing-cantor-sums-5)

Verdict: **VALID WITH FIXES** (no fatal gap; three small fixes and one recommendation, all written out in Section 7). Text read completely: md5 f0d7654da400580ebcf6c974eb871be2 (403 lines). Started Tuesday 29 December 2026, 22:53 PT; finished 23:08 PT.

| Claim | Verdict |
|---|---|
| Lemma 1, Theorem P | VALID |
| Lemma 2 (pair lemma), Lemma 3, Theorem H, Corollary C | VALID (fix 3: C_3 ≥ 1) |
| Corollaries D, G, Proposition G | VALID; hypotheses can and should be weakened (item 8 of Section 7) |
| Lemma 4, Lemma 5 (Shmerkin's theorem, tilted weights) | VALID; quotation, uniformity in x and weights checked in arXiv:1609.07802v3 |
| **Theorem E** | **VALID** |
| **Theorem F** | **VALID WITH FIXES** (order of constants, windows: fixes 1, 2); a stronger form F′ (exceptional b have dimension 0) is proved in Section 6 as an auditor's addition and needs its own check |
| Status of the printed question | OPEN for every explicit pair with s < 1; stated correctly in the text |

Not opened: n191_5_blind_reconstruction.md.

## 1. Theorem E: first pass

| Step | What I checked | Result |
|---|---|---|
| Lemma 4, model | [Sh, Lemma 7.1] in arXiv:1609.07802: X = [0,a_2), μ_x = η_1 * S_{e^x}η_2 on [0,a_1), η_1 * S_{e^{x-a_2}}η_2 on [a_1,a_2); so t(x) runs over F = [λ_2/λ_1, 1/λ_1) | OK |
| Lemma 4, uniformity | [Sh, Theorem 1.11]: the limit is "uniformly in x ∈ X", for all x; pleasant model and exponential separation are verified in the proof of [Sh, Theorem 7.2] under the hypothesis that all non-zero polynomials of P_{Δ_j,n} are ≥ λ_1^{Rn} at λ_j for infinitely many n | OK, exact quotation |
| Lemma 4, separation | coefficients in {-2,...,2}; |P(λ_j)| ≥ λ_j^{i_0}(1-3λ_j)/(1-λ_j) for λ_j < 1/3 | OK |
| Lemma 4, exponent | right side of (1.6) = min(Σ_j log‖Δ‖_q^q/((q-1)log λ_j), 1) ≥ min(D_κ,1) = D_κ, because ‖Δ‖_q^q ≤ p_0^{q-1}, p_0 = 1/(1+2^κ) the largest weight for κ ≤ 1 | OK |
| Lemma 4, transfer to all t in a compact set | F is a fundamental domain for multiplication by λ_2; for t < λ_2/λ_1 steps of 1/λ_1 cannot jump over F, since λ_2/λ_1^2 < 1/λ_1 | OK |
| Lemma 5 | cylinder mass (1+2^κ)^{-(m+m')}2^{-(1-κ)t(c)}; (1+2^κ)^{m+m'} ≤ 3a^{-mD_κ}, because D_κ = log(1+2^κ)(1/log(1/a)+1/log(1/b)); κ = min(1, log_2(2^{1/s}-1)) > 0 iff s < 1; loss a^{-εm} against the gain 2^{-κρ(1+θ)m} | OK |
| Frostman average | for fixed (J,K,c) the λ form a set inside an interval of length ≤ C a^m (a^J b^{-K} ≤ λ_2/w_-); weights 2^{-t} cancel the number 2^t of sign patterns; entropy H(ρ') | OK |
| Fatou, Theorem P with H(n) = {J < J_Λ} | J_λ is non-increasing in λ; constants uniform on Λ | OK |
| Z is a Borel set | premeasure finite, P^s = P^s_0 [FHW]; lower semicontinuity for fixed δ | OK |

Second pass on Theorem E: Lemma 1 with constants uniform on Λ = [λ_1,λ_2] (c_1 from λ_2, c_2 from λ_1) re-derived case by case ((a)–(e)): OK. Theorem P re-derived (P(A_n) ≥ 2^{-HN_1}, Markov, limsup of events, ν(B(z,a^n)) ≤ M_n a^{ns}, Vitali covering for P^s ≥ ν(Z)/T): OK. **Theorem E: no gap found.**

## 2. Theorem F: line by line

| Step | What I checked | Result |
|---|---|---|
| subcopy λ = b^{m_0}, m_0 ≥ 4/(1-2b_2) | b^{m_0}C_b ⊂ C_b; constants c_1, c_2, N_0, N_1 uniform on I | OK |
| finer cylinders m'' = ⌈mθ_2⌉ ≥ ⌈mθ(b)⌉ | a^{-ms(b)}2^{-(m+m'')} ≤ 1, b^{m''} ≤ a^m | OK |
| order of constants | κ, ρ', ε are chosen for the original I; then I is cut into pieces with δ_I ≤ ε. On a piece s_I, θ_2 decrease and θ_1 increases, so all inequalities stay true with the same κ, ρ', ε | OK (one clause should be added, see Issues) |
| C(b) Borel and finite | sup of lower semicontinuous functions of b (open balls, weak continuity); finite for θ(b) ∉ Q by Lemma 4 | OK |
| dense part | (1+2^κ)^{m+m''} ≤ 3a^{-m(D_κ(b)+δ_I)}; loss a^{-2εm}, gain 2^{-κρ'(1+θ_1)m} | OK |
| transversality | V_c ≥ 1-2b_2, b|V_c'| ≤ 2b/(1-b) ≤ 2; bracket ≥ (m_0+K)c_I/2; S_{JKc} is one interval of length ≤ C_6a^m/(m_0+K) | OK |
| windows | L_{JK} ≍ 1/(m_0+K) if T_{JK} ≠ ∅; B(x,L_{JK}) ⊂ T*_{JK}; multiplicity of (T*_{JK})_K bounded: b ∈ T*_{JK} forces |J log(1/a) - (m_0+K)log(1/b)| ≤ C | OK |
| average of Non | Σ_K ρ(T*_{JK}) ≤ N_3ρ(I) (original ρ), entropy H(ρ') | OK |
| Fatou on B_k, countable union, rational θ(b) | ρ has no atoms | OK |
| example a = 1/8, E_2 ⊂ [0.366, 0.733] | b = 8^{-1/α} ≤ 0.0585, s = (1+α)/3 ≤ 0.578; item (7) reaches α < 3δ_2-1 = 0.594 | OK |

## 3. Comparison with [PSS] and the sheet: sources opened

- [PSS, Prop. 1.3]: the article itself is not freely accessible; I checked the statement in T. Orponen, arXiv:1204.2121, formula (1.11), who quotes it: if K ⊂ R² is analytic and H^γ(K) > 0, γ ∈ (0,1], then dim{e ∈ S¹ : P^γ(K_e) = 0} ≤ γ. With K = C_a × C_b, γ = s this is "exceptional λ have dimension ≤ s", for all a, b < 1/2 and also for rational log ratio. The text quotes it correctly.
- Orponen, arXiv:1212.4813: for the self-similar sets K_u (maps x/4, (x+1)/4, (x+u)/4) exceptional parameters u without exact overlaps exist, so in the self-similar analogue of Theorem E the exceptional set is non-empty; "dimension 0" is the natural best general statement there. For C_a + λC_b with irrational ratio no exceptional λ is known.
- Shmerkin–Solomyak, arXiv:1406.0204, Theorem C: for planar self-similar sets of dimension > 1 the directions with a null projection have dimension 0; Hochman: dimension drop only for a set of directions of packing dimension 0. These concern dimension < 1 only without the measure at the exponent s; no statement on P^s at the critical exponent was found (search of 29 December 2026).

**Uniformity in [Sh], read in the proof.** The text needs only the one-sided bound "‖μ_x^{(m)}‖_q^q ≤ 2^{-m(q-1)(D-ε')} for all m ≥ m_0 and all x ∈ X". In arXiv:1609.07802v3 (the version "to appear in Annals") this is Corollary 4.8 (liminf ≥ T(q) uniformly in x), which rests on Lemma 4.7: one-sided uniform convergence for subadditive cocycles whose functions are bounded and only P-almost everywhere continuous, over a uniquely ergodic *continuous* map of a compact space; the value of T(q) is found in Section 5.3. For Lemma 7.1 the map is a rotation of the circle and x ↦ μ_x has one jump, so everything applies; Definition 1.9 (pleasant), Definition 1.10 (exponential separation for P-almost all x) are verified in the proof of Theorem 7.2. The weights p_i > 0 of Δ_1, Δ_2 are arbitrary there, so the tilted weights are covered.

**Numerical sanity check** (folder n191_5_audit_code, 5 s on one core). For (a,b) = (1/4,1/5), (1/8, 8^{-(1+√5)/2}), (0.32,0.12) and several μ ∈ W the tilted sum Σ_c 2^{-(1-κ)t(c)} over the near-coincident configurations stays between 0 and 90 for m ≤ 12 (Lemma 5 predicts a^{-o(m)}), and the part t(c) ≥ 0.35(m+m') decreases slowly from m = 6 on. Consistent with Lemma 5; no proof value.

## 4. Lemma 1, Theorem P

| Step | What I checked | Result |
|---|---|---|
| Lemma 1, cases (a)–(e) | all inequalities; type (e) depends on Q and p only; in (a)–(d) at most c_1 + c_2 free digits, also for n < c_1 | OK |
| expectation | 2^{n+k(n)}·2^{-J-1}2^{-K-1}·½, 2^{k(n)} < 2a^{-nd_b}, 2^{-J-K} = a^{Js}(λ_{JK}/λ)^{d_b}, diam π(Q) ≤ (1+λ)a^n | OK |
| continuity, ∫φ_m ≤ Ca^{m(1-s)} | support of G_r inside W for m ≥ m_1; ∫G_r dμ = E[2r/V] | OK |
| last claim | J ≥ J_λ excludes K ≤ -1; a^{-ms}2^{-(m+m')} ≤ 1 | OK |
| numerics | (1/4,1/5,n=7), (0.3,0.12,n=8): E N_{JK} is 0.36–0.60 of the bound for all births seen, none outside KK(J) | consistent |
| Theorem P | graph argument P(A_n) ≥ 2^{-#edges}; Markov; P(limsup) ≥ limsup P; density theorem with (2r)^s: Θ ≤ 2^{-s}T | OK |

## 5. Lemmas 2, 3, Theorem H, Corollaries C, D, G, Proposition G

| Step | What I checked | Result |
|---|---|---|
| Lemma 5.1 | equals Lemma 3.3 (label l:sep) of paper cantor-sums-algebraic, version 1.0; its proof (Lemma 3.2: product formula, Northcott; Matveev for β^d γ^{-e} ζ) uses only θ ∉ Q, not β < γ | OK |
| Lemma 2, cancellation of λ | Rζ = (1+η_2)/(1+η_1), |e-θd| ≤ H_0 because both ratios lie in W; no property of λ used | OK |
| Lemma 2, times | V-entries with time ≤ T_2 have index ≤ m_2θ ≤ m_2'; c_1 deeper than c_2 | OK |
| Lemma 2, heights | h(U^{(t)}) ≤ h(1-a) + Mt h(a)/log β + log(M+1), the strings are M-sparse up to time T_2 | OK |
| Lemma 2, counting | 4M entries, 4M+1 disjoint intervals (t_k,t_{k+1}], k = 0..4M; both alternatives of the minimum | OK |
| Lemma 3 | arcs of length 2C_6a^L; number of targets ≤ C L^{2M}; ‖qθ‖ ≥ c q^{-a_1}, Erdős–Turán, uniform in the starting point | OK |
| Theorem H, order of constants | M, ε, λ → E, Φ, C'_M, η → μ_* → L_N → N_* → H; A_2: diameter ≤ E; A_1: Σ_n|A_1(n)| ≤ εN/2 | OK |
| Corollary C | Markov (N/4) + Theorem H (N/4) leave N/2 indices n in (N,2N] for infinitely many N | OK |
| Corollary D | J ∉ H_M(n) ⇒ no M-sparse near-coincident c of depth n-J; each (J,m) belongs to one n | OK |
| Proposition G | variation of φ_m ≤ Ca^{-ms}, Koksma, a^{-m_N s} = N^{η/2} | OK |
| Corollary G (i), (ii) | combination of G, Lemma 5, C resp. P | OK |

## 6. A stronger form of Theorem F (auditor's addition; needs an independent check before use)

**Theorem F′.** Let 0 < a < 1/3. The set Z_a = {b ∈ (0,1/3) : d_a + d_b < 1, P^{d_a+d_b}(C_a + C_b) = 0} has Hausdorff dimension 0.

So the lower regularity of ρ in Theorem F is not needed, and "ρ-almost every b" becomes a statement on the dimension of the exceptional set, as in Theorem E.

*Idea.* Without lower regularity the average over b loses a factor N^{1-β} (number of windows K ≍ J), which is harmless for depths m > A log N. For m ≤ A log N one does not average over b: the rotation by θ(b) is of finite type for ρ-almost every b, and the few non-dense configurations are counted with the discrepancy.

*Proof.* b ↦ P^{s(b)}(C_a+C_b) is Borel (as in Remark 9.1; finiteness of the premeasure is sheet item (3)). Suppose dim_H Z_a > β > 0. There are I = [b_1,b_2] ⊂ (0,1/3) with d_a + d_{b_2} < 1 and a Borel probability measure ρ with ρ(Z_a ∩ I) = 1 and ρ(B(x,r)) ≤ C_ρ r^β; ρ vanishes on sets of dimension < β.
*Step 0.* For τ ∈ N let G_τ = {b ∈ I : ‖qθ(b)‖ ≥ τ^{-1}q^{-τ} for all q ≥ 1}. The complement of ∪_τ G_τ consists of the b with rational or Liouville θ(b); it has dimension 0 (Jarník–Besicovitch; b ↦ θ(b) is bi-Lipschitz on I), so ρ(∪G_τ) = 1. Fix τ and η = 1/(1+τ). By Section 6 (iii) the discrepancy satisfies D_N ≤ C_τN^{-η} for all b ∈ G_τ and all starting points.
*Step 1 (constants).* m_0 ≥ 4/(1-2b_2), λ = b^{m_0}, κ as in 9A for I, A = 2/(β log(1/a)), ρ' ∈ (0,1/2] with (1+θ_2)H(ρ') ≤ min((β/2)log(1/a), η/(2A)), ε = κρ'(1+θ_1)(log 2)/(4 log(1/a)); then I is cut into finitely many pieces I' = [b_1',b_2'] with δ_{I'} ≤ ε, and m'' = ⌈mθ(b_2')⌉. Fix I' and k, and let G = {b ∈ G_τ ∩ I' : C(b) ≤ k}.
*Step 2 (dense part).* As in 9A: Den_b(J,m) ≤ C_k e^{-cm} on G.
*Step 3 (non-dense, m > A log N, J < 2N).* S_{JKc} is an interval of length ≤ C_6a^m, so ρ(S_{JKc}) ≤ Ca^{βm}; it is non-empty only for K ≤ C(J+1) ≤ C'N. Hence ∫_{I'} Non_b(J,m)dρ ≤ C'N·Ca^{βm}·2e^{m(1+θ_2)H(ρ')} ≤ C''N a^{βm/2}, and Σ_{m>A log N} ∫Non_b(n-m,m)dρ ≤ C'''N·N^{-Aβ log(1/a)/2} = C''' for every n ≤ 2N.
*Step 4 (non-dense, m ≤ A log N, every b ∈ G_τ ∩ I').* If c is near-coincident at (J,K) for b, then ξ_J lies in an arc I_c(b) of length C a^m (Section 6 (i)). The weights 2^{-t(c)} of the non-dense c of depth m add up to at most 2e^{m(1+θ_2)H(ρ')} ≤ 2min(a^{-βm/2}, N^{η/2}). So Σ_{J<2N} Non_b(J,m) ≤ N_1·2min(a^{-βm/2},N^{η/2})·(C N a^m + C_τN^{1-η}) ≤ C(N a^{(1-β/2)m} + N^{1-η/2}); the sum over m ≤ A log N is ≤ C_*N.
*Step 5.* With F_b(n) as in 9A, Steps 2–4 give ∫_G N^{-1}Σ_{N<n≤2N}F_b(n)dρ ≤ C_{**} for all N ≥ 2. By Fatou's lemma liminf_N N^{-1}Σ_{N<n≤2N}F_b(n) < ∞ for ρ-a.e. b ∈ G, so F_b(n) is bounded along infinitely many n, and Theorem P gives P^{s(b)}(C_a+b^{m_0}C_b) > 0. Union over k, I', τ: ρ(Z_a) = 0, a contradiction. ∎

**Remarks on Theorem F′.** (a) It contains Theorem F (a set of dimension 0 is null for a β-regular ρ, β > 0). For every K ≥ 2 and every a < 1/3 it gives positive packing measure for H^{δ_K}-almost every ratio α ∈ F_K with b = a^{1/α} < 1/3 and s < 1, without the condition δ_K > d_a or α < δ_K/d_a - 1 of sheet item (7).
(b) The range b < 1/3 can be replaced by b ∈ (0,1/2), d_a + d_b < 1: Lemma 4 needs only that for infinitely many n all non-zero P ∈ P_{Δ,n} satisfy |P(a)|, |P(b)| ≥ c^n. For a < 1/3 this holds at a for all n, and at b for all b outside a set of dimension 0 (Hochman, Ann. of Math. 180 (2014), Theorem 1.8, for the family x ↦ bx + d, d ∈ {-1,0,1}: Σ(i_k - j_k)b^k is a non-zero power series for distinct digit sequences). These b are removed in Step 0; the limit in [Sh, (1.6)] is min(Σ_j log‖Δ‖_q^q/((q-1)log λ_j), 1) ≥ D_κ, and nothing else in the proof uses b < 1/3.
(c) By symmetry the roles of a and b can be exchanged. Lemma 1, Theorem P and the proof hold also for C_a + λ_0C_b with any fixed λ_0 > 0 (use λ = λ_0b^{m_0}).
(d) *Fixed pair.* Step 4 improves Proposition G and Corollary G: if θ is of finite type τ, A > 0 and ρ > 0 is so small that (1+θ)H(ρ) ≤ min(½log(1/a), 1/(2A(1+τ))), then Σ_{J<2N}Σ_{m≤A log N}Non(J,m) ≤ C N. So in Corollary G the threshold c_G log N may be replaced by A log N for any A (with ρ = ρ(A)): only near-coincidences of depth ≥ A log n, for every A, remain uncontrolled.

## 7. Issues

*Fatal:* none. *To be fixed (the logic does not change; text of each fix complete):*
1. **Theorem F, order of constants (9A, first paragraph).** ε depends on κ, ρ', θ_1, and the cutting of I depends on ε. Add: "The numbers m_0, κ, ρ', ε are chosen once for the original interval I. For a piece [b_1', b_2'] we put m'' = ⌈mθ(b_2')⌉. Since s(b) and θ(b) increase with b, on each piece D_κ(b) ≤ 1, (1+θ(b_2'))H(ρ') ≤ (β/2)log(1/a) and 4ε log(1/a) ≤ κρ'(1+θ(b_1'))log 2 remain true with the same numbers."
2. **Theorem F, windows.** "L_{JK} lies between c_7/(m_0+K) and C_7/(m_0+K)" is true only if T_{JK} ≠ ∅, and lower regularity is available only for radii ≤ 1. Add: "We consider only the pairs with T_{JK} ≠ ∅; then T^full_{JK} lies within the factor (w_+/w_-)^{1/(m_0+K)} of I, which gives the two bounds. If L_{JK} > 1, replace L_{JK} by 1 in the next lines." The multiplicity of the enlarged intervals: "b ∈ T*_{JK} implies |J log(1/a) - (m_0+K)log(1/b)| ≤ C, so K takes at most N_3 values" (the text proves this for T^full only).
3. **Lemma 2.** Lemma 5.1(a) needs r ≥ 1 and (*) needs T > t. Add: "We take C_3 ≥ 1 and C_4 with C_4M log(2d) ≥ 2 for d ≥ 1."

*Cosmetic:* 4. Section 9: e^{(m+m')H(ρ')} ≤ 2a^{-σm/2} (the factor from m' ≤ mθ+1 is absorbed in C_13). 5. Lemma 4: for D_κ - ε ≤ 0 there is nothing to prove. 6. Theorem F can be replaced by Theorem F′ (Section 6), which has a simpler hypothesis. 7. Corollary G: c_G log N can be replaced by A log N for every A (Section 6, (d)).
8. *Recommended:* **hypotheses of Corollaries D and G.** The sums run over all m ≥ 1 and all J < 2N, but the proofs use only the pairs with N < J+m ≤ 2N. With the sum over all m the hypothesis fails for a trivial reason as soon as one counted near-coincidence is exact (for example λ = U_c/V_c with a finite string c: it is near-coincident at (0,0) at every depth, with constant weight). Replace "Σ_{0≤J<2N}Σ_{m≥1}" and "Σ_{J<2N}Σ_{m>c_G log N}" by the sum over {(J,m) : N < J+m ≤ 2N, J ≥ 0, m ≥ 1 (resp. m > c_G log N)}; the proofs do not change ("each pair occurs for exactly one n = J+m ∈ (N,2N]").

## 8. The decisive points, derived again

**(i) The tilt (Lemma 5).** Let c have t = t(c) non-zero entries among m+m'. Its P_κ-mass is (1+2^κ)^{-(m+m')}2^{-(1-κ)t}. Summing over the c that are near-coincident at μ, Σ_c 2^{-(1-κ)t(c)} ≤ (1+2^κ)^{m+m'} P_κ(|U-μV| ≤ Ca^m) ≤ 3a^{-mD_κ}·C_εa^{m(D_κ-ε)} = C'a^{-εm}. The point is that the number (1+2^κ)^{m+m'} and the Frostman exponent of the projected tilted measure have the same exponent D_κ, as long as D_κ ≤ 1; this is where s < 1 enters (for s = 1 only κ = 0 is allowed and nothing is gained). For t ≥ ρ(m+m') one has 2^{-t} ≤ 2^{-κρ(m+m')}2^{-(1-κ)t}; choose ε after κ and ρ. The sum is O(e^{-cm}) uniformly for μ ∈ W.
**(ii) The average (Theorem E).** For fixed (J,K,c) the near-coincidence says |λ - (U_c/V_c)a^Jb^{-K}| ≤ C a^m a^Jb^{-K} ≤ C'a^m, with (U_c,V_c) independent of λ: one interval, ρ-measure ≤ C a^{σm}. For fixed J only N_2 values of K occur for λ ∈ Λ (here no power of J is lost, in contrast to the parameter b). The weights 2^{-t} cancel the 2^t sign patterns, and Σ_{t<ρ'(m+m')} binom(m+m',t) ≤ 2a^{-σm/2}. So E_ρφ_m ≤ C(e^{-cm} + a^{σm/2}) uniformly in J: summable over m = n-J, hence sup_n E_ρF_λ(n) < ∞.
**(iii) From infinitely many good scales to P^s > 0.** If M_n(p) ≤ T for infinitely many n on a set of μ-measure ≥ η/2, then on Z' with ν(Z') ≥ η/2 one has ν(B(z,a^n)) ≤ Ta^{ns} for infinitely many n. For E' ⊂ Z' and δ > 0 these balls with a^n ≤ δ form a fine cover of E'; by Vitali's theorem for Radon measures disjoint ones cover ν-almost all of E', so P^s_0(E') ≥ 2^sν(E')/T, and P^s(Z') ≥ 2^s(η/2)/T > 0 by countable subadditivity. No constant is lost along the sequence of n, so a lower limit is enough.

## 9. Closing remarks

**(1) Does it answer the question of the source?** No, and the text says so. The question [NPS, Section 5] asks for P^s(C_a+C_b) > 0 for every pair with irrational log b/log a. For s < 1 this stays open for every explicitly given pair, e.g. (1/8, 8^{-(1+√5)/2}). Theorem E concerns the dilation λ and says nothing at λ = 1 (if 1 were exceptional, all a^ib^{-j}, i,j ≥ 0, would be exceptional too, a countable dense set, which Theorem E allows). Theorem F (F′) concerns λ = 1, but only almost all b. Theorem H and Corollaries C, D, G are conditional: they say which near-coincidences would have to be controlled.
**(2) Comparison, novelty, credit.** Theorem E is stronger than [PSS, Prop. 1.3] (exceptional dimension ≤ s) and than "positive for Lebesgue-almost every λ" in item (9). It does not contain two other parts of (9): the exceptional set is meager (a set of dimension 0 can be residual), and P^s = F*λ^{d_b}ν^λ for almost every λ. It is proved only for a, b < 1/3 and irrational ratio (more generally under exponential separation, Remark 8.1), while [PSS] needs no such condition. Theorem E and item (7) are not comparable (λ against b at λ = 1). Theorem F is stronger than the regular-measure part of (7) in the range a, b < 1/3: every β > 0 instead of β > d_a + d_{b_2}; items (1), (7) stay stronger for a ≥ 1/3 or b ≥ 1/3, for the box-counting variant and for the computable ratio; item (10) (category) is independent. I found no earlier statement that the exceptional set for P^s > 0 at the critical exponent has dimension 0, neither for C_a + λC_b nor for self-similar families (search of 29 December 2026; [PSS] itself was read only through the quotation in arXiv:1204.2121). Credit: Shmerkin (Theorem 1.11), Peres–Simon–Solomyak (averaging, packing measure), Matveev. New: the tilted weights, which turn Shmerkin's estimate "with room" into an exponential gain for strings with many non-zero digits.

## 10. LaTeX text for the sheet (compiled in a copy of the sheet; no errors)

Head of the sheet, "Our progress": insert after "is infinite at almost every point;"
```latex
for $a,b<\frac13$, $d_a+d_b<1$ and irrational $\log a/\log b$ the set of dilations $\lambda>0$ with $\mathcal P^{d_a+d_b}(C_a+\lambda C_b)=0$ has
Hausdorff dimension $0$, and in the same range $\mathcal P^{d_a+d_b}(C_a+C_b)>0$ for almost every $b$ with respect to every Ahlfors regular measure of
positive dimension;
```
After item (10):
```latex
\item[(11)] \emph{Exceptional dilations have dimension zero.} Let $0<a,b<\frac13$, $s<1$ and $\log a/\log b\notin\mathbb Q$. Then
\[
\dim_H\{\lambda>0:\ \mathcal P^s(C_a+\lambda C_b)=0\}=0 .
\]
Before, dimension at most $s$ \cite[Prop.~1.3]{PSS} and, by (9), Lebesgue measure $0$ and first category were known. The statement gives no
information on a single $\lambda$ such as $\lambda=1$.
\item[(12)] \emph{Parameter measures of small dimension.} Let $0<a<\frac13$, let $[b_1,b_2]\subset(0,\frac13)$ with $d_a+d_{b_2}<1$, and let $\pi$ be
a finite measure on $[b_1,b_2]$ that is Ahlfors $\beta$-regular on its support for some $\beta>0$. Then $\mathcal P^{d_a+d_b}(C_a+C_b)>0$ for
$\pi$-almost every $b$. In this range of $a$ and $b$ this removes the condition $\beta>d_a+d_{b_2}$ of (7): for $a=\frac18$ it covers
$\mathcal H^{\delta_2}$-almost every ratio $\alpha\in E_2$, while (7) reaches only $\alpha<3\delta_2-1\approx0.59$.
\item[(13)] \emph{A given pair: what remains.} Let $0<a,b<\frac13$, $s<1$, and suppose that $\|q\alpha\|\ge cq^{-\tau}$ for all $q\ge1$ and some
$c,\tau>0$; this holds if $\alpha$ is badly approximable and, by Matveev's theorem \cite{Matv}, if $a$ and $b$ are algebraic and
$\alpha\notin\mathbb Q$. Call $\delta\in\{-1,0,1\}^m$, $\delta'\in\{-1,0,1\}^{\lceil m\alpha\rceil}$ a \emph{near-coincidence of depth $m$ at $j$} if
$\bigl|(1-a)(1+\sum_i\delta_ia^i)-\lambda_{jk}(1-b)(1+\sum_i\delta'_ib^i)\bigr|\le C_0a^m$ for some $k\ge0$, where $C_0=C_0(a,b)$, and give it the weight
$2^{-t}$, where $t$ is the number of its nonzero digits. There is $c_0>0$ such that, for every $\rho>0$, the following condition is sufficient for
$\mathcal P^s(C_a+C_b)>0$: for some $C$ and infinitely many $N$, the weights of the near-coincidences with $N<j+m\le2N$, $m>c_0\log N$ and $t<\rho m$
have a sum at most $CN$. If $a$ and $b$ are algebraic, those with at most $M$ nonzero digits, for any fixed $M$, may be omitted from the sum.
This is a reduction, not a proof of positivity: deep near-coincidences with few nonzero digits are not controlled for any explicit pair.
```
At the end of "Proof in brief":
```latex
For (11)--(13), let $p$ be distributed according to $\mu_a\times\mu_b$, and let $M_n(p)$ be the number of construction rectangles as in (8). Splitting
a rectangle at the first digits in which it differs from $p$ gives $\mathbb E M_n\le C+C\sum_{j<n}S(j,n-j)$, where $S(j,m)$ is the sum of the
weights $2^{-t}$ of the near-coincidences of depth $m$ at $j$ (for $\lambda\ne1$ with $\lambda\lambda_{jk}$ in place of $\lambda_{jk}$); if the right-hand side is bounded for infinitely many $n$, up to a bounded number of
indices $j$, then $\mathcal P^s(C_a+\lambda C_b)>0$ by (8). \emph{Dense strings.} Let the digit differences have the tilted weights $(1+2^\kappa)^{-1}$ for $0$ and
$2^{\kappa-1}(1+2^\kappa)^{-1}$ for $\pm1$, with $0<\kappa\le1$ and $D=s\log_2(1+2^\kappa)\le1$; such $\kappa$ exists because $s<1$. By Shmerkin's
theorem on $L^q$ dimensions \cite[Theorem~1.11]{Shm}, which is uniform over the scale ratios, the projected tilted measures have Frostman exponent
$D-\varepsilon$ for every $\varepsilon>0$ (for $a,b<\frac13$ the three-digit systems satisfy the open set condition). A pair of strings of depth $m$ with $t$ nonzero digits has the
tilted probability $(1+2^\kappa)^{-(m+\lceil m\alpha\rceil)}2^{-(1-\kappa)t}$, and $(1+2^\kappa)^{m+\lceil m\alpha\rceil}\le3a^{-mD}$. So
$\sum2^{-(1-\kappa)t}\le C_\varepsilon a^{-\varepsilon m}$ over all near-coincidences of depth $m$ at $j$, and those with $t\ge\rho m$ contribute at most
$Ce^{-cm}$ to $S(j,m)$. \emph{Other strings.} For a fixed pair of strings and fixed $j,k$ the $\lambda$ for which it is a near-coincidence lie in an interval of
length $\le Ca^m$, and the total weight of the pairs with $t<\rho m$ is at most $e^{h(\rho)m}$ with $h(\rho)\to0$ as $\rho\to0$. So, if the exceptional set in (11) had
dimension larger than $\sigma>0$, the average of $S(j,m)$ over a Frostman measure of exponent $\sigma$ on it would be at most
$C(e^{-cm}+a^{\sigma m/2})$, and Fatou's lemma would give a contradiction. (12) is the same argument with the transversality in $b$ of
(1), and with the regularity of $\pi$ used as in (7). For (13), depths $m\le c_0\log N$ are treated with the discrepancy of the rotation by $\alpha$ (Koksma's inequality), and the
strings with $t\le M$ with Matveev's theorem: two of them that are near-coincident at $j_1<j_2$ determine, after division, a number
$\zeta\in\mathbb Q(a,b)$ of small height with $|\zeta\,a^{-(j_2-j_1)}b^{k_2-k_1}-1|$ very small, in which $\lambda$ has cancelled.
```
At the end of "Credit":
```latex
(11)--(13) are new as far as we can tell (search of December 2026); (11) improves \cite[Prop.~1.3]{PSS} for these product sets from dimension at most $s$ to
dimension $0$, and is the analogue, at the critical exponent of the packing measure, of the zero-dimensional exceptional sets of Hochman \cite{Hoc} and Shmerkin
\cite{Shm}. The tools are Shmerkin's theorem and the averaging argument of \cite{PSS}; the new point is to use tilted digit weights to remove the strings with
many nonzero digits.
```
Bibliography:
```latex
\bibitem{Shm} P.~Shmerkin, \emph{On Furstenberg's intersection conjecture, self-similar measures, and the $L^q$ norms of convolutions}, Ann.\ of Math.\ (2) \textbf{189} (2019), 319--391; arXiv:1609.07802.
\bibitem{Hoc} M.~Hochman, \emph{On self-similar sets with overlaps and inverse theorems for entropy}, Ann.\ of Math.\ (2) \textbf{180} (2014), 773--822; arXiv:1212.1873.
\bibitem{Matv} E.~M.~Matveev, \emph{An explicit lower bound for a homogeneous rational linear form in logarithms of algebraic numbers. II}, Izv.\ Math.\ \textbf{64} (2000), 1217--1269.
```
**Variant, only after an independent check of Section 6:** replace (12) and its sentence in the proof by
```latex
\item[(12)] \emph{Exceptional $b$ have dimension zero.} For every $a\in(0,\frac13)$,
\[
\dim_H\{b\in(0,\tfrac12):\ d_a+d_b<1,\ \mathcal P^{d_a+d_b}(C_a+C_b)=0\}=0 .
\]
So for these $a$ the exceptional set in (1) is not only a null set. For every $K\ge2$ and $\mathcal H^{\delta_K}$-almost every
$\alpha\in F_K\cap(0,1/d_a-1)$ the pair $(a,a^{1/\alpha})$ has positive packing measure, without the condition $\alpha<\delta_K/d_a-1$ of (7).

% proof:
(12) Let $\pi$ be a Frostman measure of exponent $\beta>0$ on the exceptional set. For $\pi$-almost every $b$ the ratio $\alpha$ is irrational
and not a Liouville number, and the three-digit system of ratio $b$ is exponentially separated \cite[Theorem~1.8]{Hoc}, because the other $b$ form a set of dimension $0$. Let
$A=2/(\beta\log\frac1a)$. For $n\in(N,2N]$ and depths $m>A\log N$ the average over $b$ of the weights with $t<\rho m$ is at most $CNa^{\beta m/2}$, where $CN$ bounds the
number of possible $k$, and the sum over these $m$ is bounded. For $m\le A\log N$ the bound holds for each such $b$, on average over $n\in(N,2N]$: there are few
strings with $t<\rho m$, their total weight is at most a small power of $N$, and the discrepancy of the rotation by $\alpha$ is $O(N^{-\eta})$.
```
and in (13) replace "There is $c_0>0$ such that, for every $\rho>0$," by "For every $c_0>0$ there is $\rho>0$ such that".
