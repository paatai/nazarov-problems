Curated by Paata Ivanisvili

# N017: second hostile audit of the text B9 (Theorem B20: one Riesz transform, p = 2, all pairs of measures, local tests on 1_R and (x_i−c)1_R)

**Verdict:** Theorem B20, Lemma 1 and Proposition 2: **VALID**; no fatal gap, no proof has to be changed. The sentence after the theorem and the text for the sheet: VALID WITH FIXES (F1, F2); credit F3. Audited text: n017_B9_audit_version/constructor_B9.md, md5 a598e57ce11ccb14b7c18a6384b9e5a8.
Started: Wednesday, 30 December 2026, 12:31 PM PT. Finished: 1:06 PM PT.
*File name and independence.* The task named the file n017_B9_audit_hostile.md. Another auditor wrote a report to the same file (finished 12:39 PM PT there), which I noticed only at 12:50 PM PT; by then my save script had overwritten its Sections 1 to 5. My report is therefore in this separate file. My verdicts were written before I saw anything of the other report; while separating the two texts I saw its Section 0 (verdicts), its headings and parts of its Section 6 and of its log, nothing else.

## 1. Verdict per claim

| claim | verdict |
|---|---|
| Lemma 1 (size condition on one scale from the local tests) | **VALID** (two independent proofs, D1 and D4) |
| Proposition 2, first claim (Theorem B9 of [B3] with 𝒜₁ in place of 𝒜) | **VALID**; the list of the places is complete (Section 5) |
| Proposition 2, second claim (local tests) | **VALID** (by B7.4 of [B7], which I checked line by line) |
| **Theorem B20** (one Riesz transform, p = 2, all pairs of measures: the two local tests characterize boundedness) | **VALID** |
| B9.0 (sentence after the theorem), B9.3 (text for the sheet) | **VALID WITH FIXES** (F1, F2) |
| Credit | F3 |

Theorem B20 rests on the second version of B3 (Theorem B9 there), on B7.4 and on Lemmas 1–3 and (3.5) of [S]. I read all of them again for this audit and found no error. No proof has to be changed.

## 2. Table: step, what I checked, result

| step | what I checked | result |
|---|---|---|
| Lemma 1 | basis independent of x, Bessel, sign, cut-offs, monotone convergence, common point masses, σ on a hyperplane | correct |
| (0.1) for T_{(a,b)} | D3: size of the difference of the kernels for all a < b, pairs of cubes, (K) uniform in a, b | correct |
| (F1)–(F3) with 4^{−(N+1)} | the proofs of Lemmas 1, 2, 3 in [S] repeated with a general weight λ, for matrix measures bb^Tdσ and for any top cube S₀ | correct |
| (4.1), Lemma 4.1 | one-scale condition on the cubes A ⊇ P, geometric series; ΣN_C ≤ 3m̂_P | correct |
| (4.4), (4.5), 4.2 (c), (d) | factor 2^{−(2N₁−1)d}, N₁ = N+3−γ′(2N+5) > N+2; summation over i; (F2) with 2N+3 | correct |
| other uses of 𝒜 in B3 and B7 | complete list in Section 5 | one cube, or two cubes in one larger cube |
| B3.2, B3.3, 3.5 | cancellation estimate, shells, (K1)–(K3) for the given operator | correct |
| B3.5 | recentering, stopping cubes, (5.4), (5.6), change of the base, orthogonality in ℓ²(a) | correct |
| B3.6 | ρ_P, (6.3)–(6.8), Carleson embedding on the children P″ | correct |
| B3.7 | spread, peaks, Lemma 7.1 (all cases, order C₃, s, δ₁, C₄, c₁, C₀), three estimates and interpolation, number of patterns | correct |
| B7.2, B7.4 | reduction to close pairs, four separated terms, diagonal cells, the three layers and the variable over which the mean is taken, κ before δ | correct |
| end of the proof of Theorem B20 | order: Lemma 1 for T_{a,b}, then the tests for T_{(a,b)}, then Proposition 2 | correct, no circle |
| B9.3 | Ω′ > 0 smooth, mean of x_i, reference for the A₂ conditions, label | F2 |

## 3. Issues

**Fatal:** none.

**To be fixed (wording, credit, text for the sheet; no proof changes)**

**F1. B9.0, sentence after Theorem B20: c_R is not defined.** "the two functions 1_R and (x_i−c_R)1_R" is equivalent to (0.1) only if the two functions are orthogonal, that is, if c_R is the mean with respect to the measure of the test; then the two tests with the constant C give (0.1) with √2C. If σ on R sits close to x_i = m and c_R ≠ m is, for example, the centre of R, the two functions are nearly parallel, and for this cube the two tests do not control the function (x_i−m)1_R with its small norm. *Replacement:* "…to test, for every cube R, the two functions 1_R and (x_i−c)1_R, where c is the mean of x_i on R with respect to σ in the test of T_{a,b} and with respect to w in the test of T*_{a,b}, and to measure the output on R only." (In B9.3 it is written correctly.)

**F2. B9.3 does not fit the present sheet.** It is written as a replacement for the text of B3.9. The sheet now has a Theorem `t:oneR` with the same label and three parts: (i) kernels Ω_d·Ω′ of every degree d with Ω′ ∈ C^{n+d+1} and tests on polynomials of degree ≤ n+2d; (ii) the necessary condition with a tail; (iii) indicators do not suffice. The new theorem contains (i) only for d = 1, Ω′ > 0, Ω′ smooth; and it needs (iii) as a reference for "the functions 1_Q alone are not enough". *Do not replace; add as a part:*
```latex
\item[(iv)] Let $d=1$, $\Omega_1(x)=x_i$, $\Omega'\in C^\infty(S^{n-1})$ and $\Omega'>0$; for $\Omega'=1$ this is the $i$-th Riesz transform. Then $N$ is comparable with the least constant $C$ such that for all $0<a<b<\infty$, all cubes $Q$ and all $q(x)=\alpha+\beta x_i$, $\alpha,\beta\in\R$,
\[
\|\mathbf 1_QT_{a,b}(q\mathbf 1_Q)\|_{L^2(w)}\le C\|q\mathbf 1_Q\|_{L^2(\sigma)}\quad\text{and}\quad \|\mathbf 1_QT'_{a,b}(q\mathbf 1_Q)\|_{L^2(\sigma)}\le C\|q\mathbf 1_Q\|_{L^2(w)};
\]
the constants depend only on $n$ and $\Omega'$. So two functions for each cube are enough, $\mathbf 1_Q$ and $(x_i-c)\mathbf 1_Q$, where $c$ is the mean of $x_i$ on $Q$ with respect to $\sigma$ (for $T_{a,b}$) or $w$ (for $T'_{a,b}$), and the output has to be measured on $Q$ only. For $n\ge2$ the functions $\mathbf 1_Q$ alone are not enough, by (iii). The condition in (ii) follows from these tests.
```
The sentences "tests on polynomials of degree at most n+2" in the summary and after Theorem `t:uncond` have to be changed in the same way ("for one Riesz transform and p = 2 the local tests on 1_Q and (x_i−c)1_Q").
*The two questions of the task:* Ω′ > 0 smooth is enough: S^{n−1} is compact, so min Ω′ > 0, and |D_x^iD_y^jK| ≤ C|x−y|^{−n−1−i−j} ≤ C′K|x−y|^{−i−j}; only derivatives of total order ≤ n+5 are used (N₀+1 in x, one in y), so C^{n+5} would do. The statement "the A₂ conditions are not necessary (Theorem `t:uncond`(iii))" is true for every kernel of the theorem if n ≥ 2: Ω(θ) = θ_iΩ′(θ) is Lipschitz and vanishes for θ ⊥ e_i. For n = 1 the one-tailed conditions 𝒜 are necessary (Theorem `t:uncond`(i)); the text rightly says n ≥ 2.

**F3. Credit for Lemma 1.** To multiply the kernel by x−y, to integrate over G×G, and to recover from the local tests the size condition on one scale is Step 1 in the proof of Lemma 2.1 of J. Li, C.-Y. Shen, A. Volberg and B. Wick, arXiv:2612.32079 (vector of the Riesz transforms, tests on indicators). *Add after the proof of Lemma 1:* "The same idea is used in [LSVW, proof of Lemma 2.1, Step 1] for the vector of the Riesz transforms. As there, already the two tests on 1_G are enough: with c the σ-mean of x₁ on G, ∫_G∫_G(x₁−y₁)k_{a,b}dσdw = ∫_G(x₁−c)T_{a,b}1_Gdw−∫_G(y₁−c)T*_{a,b}1_Gdσ ≤ √2𝒯(∫_G∫_G(x₁−y₁)²dσdw)^{1/2}." (Details in D4.)

**Cosmetic**

C1. B9.2, "All these are estimates for the pairs of points of one cube": in B3.0, 1.1, 2.2 (I) and 2.3 of [B3] the estimates are for two different cubes. They follow from (1.1) for one larger cube; add: "the loss ℓ(G)^{2N} is compensated by the decay of the kernel (1.1), by the factor 2^{−q} from the cancellation (2.2 (I), 2.3), and by θ in B3.0".
C2. B9.2, (F1)–(F3): "use only that 2ⁿ4^{−N″} ≤ 1": not even this is needed (D2).
C3. State T_{a,b}: k_{a,b}(x,y) = χ(|x−y|/a)χ(b/|x−y|)k(x,y), χ non-decreasing, χ = 0 on [0,1], χ = 1 on [2,∞). Lemma 1 uses that χ is non-decreasing. The constants in Theorem B20 do not depend on χ (D3), and the theorem holds for the sharp truncations as well; this may be added.
C4. Lemma 1: "0 < a < 1" is not needed, only a → 0. For Φ(x) = 0 nothing has to be shown.
C5. Add the corollary 𝒜_P ≤ C𝒯_{loc} (Theorem B20 and [B], Theorem B1(ii)); it answers the line "Not claimed" of [B7].
C6. [B7], 2.2, before (2.4): there are four terms with separated sets and not three: U₂×V, U₁×V₂, (U₁∖W)×V₁, (U₁∩W)×(V₁∖W). All four distances are proved in the text.

## 4. The points that decide the validity, own derivations

**D1. Lemma 1, own derivation (point 1 of the task).** Let V_G be the space of the functions 1_G(α+βy₁) in L²(σ), dim V_G ≤ 2, q_j a real orthonormal basis; it depends on G only. For fixed x ∈ G the function L_x(y) = x₁−y₁ lies in V_G and has the norm Φ(x). With b ≥ 2√nℓ(G) the second cut-off χ(b/|x−y|) is 1 on G×G (definition of T_{a,b} in `constructor_A.md`, Section 0). Bessel: Φ(x)²Σ_j|T_{a,b}q_j(x)|² ≥ (∫_Gχ(|x−y|/a)(x₁−y₁)²K(x,y)dσ(y))²; here the sign of the kernel and of the test function cancel, and K > 0 is used. Integrate over x, use (0.1) for q₁ and q₂ with the *same* a, b, and let a → 0 (monotone convergence, χ is non-decreasing): ∫_G∫_G(x₁−y₁)²dσdw ≤ 2c₀^{−2}(√nℓ(G))^{2N}𝒯_{loc}².
Degenerate cases: *common point masses:* the term y = x is multiplied by χ(0) = 0 and by (x₁−x₁)² = 0, so it is missing on both sides. *σ on a hyperplane x₁ = c:* V_G is spanned by 1_G, L_x = (x₁−c)1_G, nothing changes. *Φ(x) = 0:* x contributes 0 to the integral. σ(G) = 0: trivial. Real α, β are enough also for complex tests, because k is real. Only one of the two tests is used. The best constant is needed only for a → 0 and large b. **Correct.**

**D2. The exponent (point 2).** Let λ ∈ (0,1) be any number in the place of 4^{−n} in [S], 3.1–3.2: m̂_P = Σ(P)+λm̂_{P̂}. *Lemma 1 of [S]:* the sums 𝒱_j, 𝒵_j, 𝒮_j over the generation j satisfy 𝒮_{j+1} = 𝒱_j−𝒱_{j+1}+2ⁿλ𝒱_j−𝒵_j and 𝒵_{j+1} ≥ 2ⁿλ𝒱_j, 𝒵_j ≤ 𝒱_j; so the sum telescopes for every λ; not even 2ⁿλ ≤ 1 is needed. *Lemma 2:* with the hypothesis Σ_{P⊆S}Λ_P ≤ BΣ_{A⊇S}(λ/2)^{d(S,A)}Σ(A) one has Σ_{P⊆A⊆P₀}λ^{d(P,A)}Σ_{P'⊆A}Λ_{P'} ≤ BΣ_{A'}λ^{d(P,A')}Σ(A')Σ_A2^{−d(A,A')} ≤ 2Bm̂_P; the rest telescopes in the same way. *Lemma 3:* only m̂_Pε_P = Σ(P)(φ_P−g_{P̂}), Y_P = 1−m̂_P^{−1}Σ(P), K(1−K)² ≤ K and the device (3.5) are used; and the top cube may be any S₀, because m̂_{S₀} may contain the ancestors of S₀. So (F1)–(F3) hold for λ = 4^{−(N+1)}; (F2) then has the exponent 2N+3.
*What the exponent has to satisfy:* (a) Σ_dλ^d4^{Nd} < ∞, i.e. λ < 4^{−N} ((4.1) with one scale); (b) 2^nλ ≤ ½ or so (Lemma 4.1); (c) 2^{−(2N₁−1)} ≤ λ/2 ((4.4)). With λ = 4^{−(N+1)} (c) is N₁ ≥ N+2; by (1.3) of B3 N₁ = N+3−γ′(2N+5) and γ′(2N+4) ≤ 10^{−3}/8, so N₁ > N+2.9. So there is room; B3 could have used N+1 from the beginning. **Correct.**

**D3. Comparison of the truncations (point 3).** 0 ≤ χ(r/a)χ(b/r) ≤ 1, it is 0 for r ≤ a or r ≥ b and 1 for 2a ≤ r ≤ b/2; φ(r) ≤ min(1,(r/a)^{2A₀},(b/r)^{2A₀}) and 1−φ(r) ≤ A₀(a²/r²+r²/b²). So the difference is ≤ Cθ(r) also if b < 4a. The operator with the kernel |x₁−y₁|r^{−N}1_{ρ≤r<2ρ} acts between cubes of side ρ with at most C_n partners; each pair lies in one cube of side C_nρ, so its Hilbert–Schmidt norm is ≤ Cρ^{−N}𝒜₁(C_nρ)^N. Hence ‖T_{a,b}−T_{(a,b)}‖ ≤ C𝒜₁, and the local tests pass to T_{(a,b)} with the constant 𝒯_{loc}+C𝒜₁. K_{(a,b)} = φK satisfies (K) uniformly in a, b, is positive and bounded, and decays like r^{−N−2A₀}. A lower bound for K_{(a,b)} is not true and not needed. **Correct.** *The same argument works for the sharp truncations 1_{a<|x−y|<b}* (only 0 ≤ cut-off ≤ 1 is used, and Lemma 1 holds with 1_{|x−y|>a}); so Theorem B20 is true for them, too.

**D4. A second proof of the one-scale condition, from the tests on 1_G alone.** Let c be the σ-mean of x₁ on G and M₁ = ∫_G∫_G(x₁−y₁)²dσ(y)dw(x). As ∫_G(y₁−c)dσ = 0, M₁ = σ(G)‖(x₁−c)1_G‖_w²+w(G)‖(y₁−c)1_G‖_σ². Moreover
∫_G∫_G(x₁−y₁)k_{a,b}(x,y)dσ(y)dw(x) = ∫_G(x₁−c)T_{a,b}1_G dw−∫_G(y₁−c)T*_{a,b}1_G dσ ≤ 𝒯₀(σ(G)^{1/2}‖(x₁−c)1_G‖_w+w(G)^{1/2}‖(y₁−c)1_G‖_σ) ≤ √2𝒯₀M₁^{1/2},
where 𝒯₀ is the constant in the two local tests on 1_G only. For a → 0 the left side increases to ∫∫(x₁−y₁)²K ≥ c₀(√nℓ(G))^{−N}M₁. So M₁ ≤ 2c₀^{−2}(√nℓ(G))^{2N}𝒯₀², the same constant as in D1. This confirms Lemma 1 independently (and shows that the second test function is needed only for the tests themselves, not for the size condition). For the vector of the Riesz transforms this is Step 1 in the proof of Lemma 2.1 of Li, Shen, Volberg and Wick, arXiv:2612.32079; see F3.

**D5. The rest of the chain.** Theorem B20 is only as good as [B3] and [B7]. I went through the second version of B3 and through B7.2, B7.4 line by line, not only at the places of Section 5. The points where I expected trouble, and what I found:
- *Lemma 7.1 of B3* uses (A) only through w(R)𝔢(R) ≤ Cℓ(R)^{2N} for one cube; in (7.6) the cube R_{I_*} is larger than P_l, and the loss (ℓ(R_{I_*})/ℓ(P_l))^{2N} = 2^{2NI_*} is carried along and paid by the light steps (N1). No tail is hidden there.
- *Err in Lemma 7.1* is a tail of the fields Z_R(x), not of the size condition; it is treated by the choice of the maximal i (Case 2).
- *Far terms (2.3):* the sum over the shells q converges because of the factor ℓ(J)/(2^qR) from one vanishing moment, for the one-scale condition too.
- *Local tests:* in B3 the operator T acts on indicators or on 1_Sb^Tc at the lines 60, 93, 203–205, 244, 250, 251, 262. At 93, 244, 250, 251, 262 the output is taken on the tested cube (244: z ∈ R_I ⊂ R_{I''}). Only line 60 and the top cubes need B7.4. The list in B7.4 is complete.
- *B7.4:* the decomposition (2.4) was recomputed with 1_Aq_C, 1_Bq'_{C'}; the four distances are right; q_C depends only on 𝒟, the layer around ∂C' only on 𝒟' and the third grid, so the mean of the errors is ≤ C_κδ^{1/2}‖T‖. First κ, then δ, and ‖T‖ < ∞ by 1.1 with the one-scale condition. **Correct.**

**D6. Special cases (point 4).** I looked for a pair of measures for which the two local tests are bounded and the norm is large. All cases agree with Theorem B20.
(a) *Two point masses,* σ = sδ_p, w = tδ_q: sup‖T_{a,b}‖² = st·k(q,p)², and the local test with 1_R for a cube R that contains p and q has the same value. For p_i = q_i, in particular p = q, everything is 0.
(b) *A heavy common point mass,* σ = Mδ_0+sδ_p, w = Mδ_0+tδ_p: ‖T‖² = M max(s,t)k(p,0)². The function x_i−p_i vanishes at p, so the tests with it give exactly tMk² and sMk². (A₂ without holes is infinite here.)
(c) *σ = w = μ.* For even Ω′ T* = −T, so one of the two tests is enough. If μ lies on a hyperplane x_i = c, all is 0. If μ is the surface measure of a graph x_i = h(x′) with ∇h ≠ 0 somewhere, the left side of (1.1) is ~ℓ^{2n} on small cubes and the right side ℓ^{2n+2}; so 𝒜₁ = ∞, by Lemma 1 𝒯_{loc} = ∞, and N = ∞. This is right: the kernel has the order −n on a set of dimension n−1.
(d) *σ on {x_i = 0}, w arbitrary:* T f = x_iI(fσ) with the positive kernel K, and the dual test with x_i is Sawyer's dual test for I and the measures σ, x_i²w. So the theorem is of the type of Sawyer's theorem there, and with 1_R alone it would be false.
(e) *The pair of Proposition B11* (n = 2, K scales): ‖T‖² ≈ K; the tests on indicators stay ≤ 3; the local test with x_1 finds the whole norm: quotient ‖T‖²/(test)² = 1.0000 for K = 4, …, 64. This is the example that kills the theorem with indicators only; it does not contradict B20.
(f) *Almost planar measures* (heights ≪ distances): the kernel becomes (v(x)−u(y))|x−y|^{−N}, T f = vI(fσ)−I(ufσ), neither positive nor of Calderón–Zygmund type on the hyperplane; the test functions are 1, u and 1, v. No closed formula; numerical search in Section 6.

**D7. The tail condition is now a consequence.** With ρ(y) = (ℓ(R)+|y−c_R|)^{−N} and an orthonormal basis q_j of span{1,y₁} in L²(ρ²σ) the proof of Lemma 1 applies to T_{a,b}(ρq_j) in place of T_{a,b}(1_Gq_j), because K(x,y) ≥ c₀n^{−N/2}ρ(y) for x ∈ R: ∫_R∫(x₁−y₁)²ρ²dσdw ≤ CN². (First with a cut-off |y| < D, then D → ∞.) So 𝒜_P ≤ CN, and with Theorem B20 𝒜_P ≤ C𝒯_{loc}. A pair of measures with bounded local tests and a large tail would refute B20; the search in Section 6 looks for it.

## 5. Every use of the size condition 𝒜 in B3 and B7

(A) is the condition on one scale, ∫_G∫_G(x₁−y₁)²dσdw ≤ Cℓ(G)^{2N} for all cubes G. Line numbers of `constructor_B3_v2.md`, resp. `constructor_B7.md`. I read both files completely; there is no other use.

| place | what is used | one scale enough? |
|---|---|---|
| B3, line 27 (Theorem B9 ⟹ B8) | 𝒜 ≤ CK₃ from [B], Theorem B1(ii) | replaced by Lemma 1 |
| line 29 (T_{a,b}−T_{(a,b)}) | PAIRS of cubes of side ρ at distance ≤ 2ρ | yes: both lie in one cube of side C_nρ; Schur sum with C_n partners; Σ over ρ = 2^ja, 2^jb converges because of θ |
| 33 (1.1, finiteness of the norm) | PAIRS of unit cubes at distance D | yes: one cube of side C(1+D), loss (1+D)^N, compensated by (1+D)^{−A₁}, A₁ > N+n |
| 60 (2.2 (I), D > 8√n s) | J against all I at distance ~2^qs | yes: all lie in one cube G* of side C2^qs; gain 2^{−q} from (2.1) |
| 67 (2.3, far terms) | J against the shell 2^qR ≤ dist(y,c_J) < 2^{q+1}R | yes: the same with 2^qR; gain ℓ(J)/(2^qR) |
| **108 ((4.1))** | **tail Σ_A2^{−2Nd(P,A)}Σ(A)** | **no; the only place. With N+1 in place of N: Σ_d2^{−2(N+1)d}(2^dℓ(P))^{2N} ≤ (4/3)ℓ(P)^{2N}** |
| 111–113 (Lemma 4.1) | (4.1) and ΣN_C ≤ 3m̂_P | yes, with the new (4.1); Σm̂_C ≤ (Σ_t2^{(n−2N−2)(i′−t)})Σ(P)+… |
| 118 (4.2 (b)) | ∫_P∫_S, S ⊂ P | yes, cube P |
| 105, 119, 121 ((F2), (4.4), (4.5)) | no size; only the exponent 2N+1 → 2N+3 ≤ 2N₁−1 | yes, N₁ ≥ N+2 |
| 168 (6.1) | σ(P)W_P[x₁−t_P] | yes, cube P |
| 188 (6.4) | w(P)𝔢(P) | yes, cube P |
| 193 (6.4) | c_{P,P′} ≤ Cσ(P∖P′) | yes, cube P |
| 208 (7.1 (a)) | w(R)𝔢(R) | yes, cube R; used in Step 1 (cube P_l) and in (7.6) (cube R_{I_*}, the loss 2^{2NI_*} is written there) |
| 209 (7.1 (b)) | ∫_P∫_P | yes, cube P; used in 7.4 (ii), (iii) |
| 245 (Lemma 7.1, Case 1, z₁ > x₁) | ∫_{R_I}∫_{R_I} | yes, cube R_I |
| 91 (Theorem 3.1), 275 | only the name 𝒜 | – |
| B7, line 91 (T_{a,b}−T_{(a,b)}) | as line 29 of B3 | yes |
| B7, line 95 (separated parts A ⊂ C, B ⊂ C′ of a close PAIR) | ∫_B∫_A | yes: one cube of side C_κs, constants C_{κ,δ} |
| B7, line 93–94 (pairs that are not close) | as line 60 of B3 | yes |

[S], Lemmas 1, 2, 3 and (3.5) do not contain a size condition.

## 6. Tests

Programs and outputs: `code_n017_B9_hostile/`. They decide nothing; the proof was checked by hand. TL² is the largest quotient of the local tests (span{1,x_1}, all squares, T and T*), without truncation (a → 0, b → ∞).
1. `lemma1_check.py`: 60000 random pairs of discrete measures in the plane (n = 2, N = 3, c₀ = 1; also strongly flattened, also with a common point mass): M₁/(16ℓ(G)⁶𝒯²) ≤ 0.50 with the test of Lemma 1 and with the test of D4; both proofs give ≤ 1. Two point masses and a heavy common point mass: ‖T‖²/TL² = 1.0000. σ on the line x_1 = 0, 6+6 points, 150 pairs: 1.00 to 1.11.
2. `b11_example.py`: the pair of Proposition B11, K = 4, 8, 16, 32, 64: ‖T‖² = 3.92, 7.96, 15.98, 31.99, 64.00; tests on indicators 2.63, 2.98, 3.00, 3.00, 3.00; with the second function the quotient is 1.0000.
3. `local_tests.py`: hill climbing from random starts, up to 4+4 points in the plane and 6+6 points in the limit of almost planar measures, with and without common points: largest ‖T‖²/TL² 1.82, largest value of the tail quantity (cube shrunk to a point) divided by TL² 1.53.
4. `grow.py`: start with the best configuration of few points, add points one pair at a time, continue the climbing. Limit of almost planar measures, 8 to 24 points: largest ‖T‖²/TL² 1.75 → 1.98 (seed 1) and 1.52 → 1.76 (seed 2); tail quantity divided by TL²: 1.29 → 1.41 and 1.36 → 1.63; the increments become small. In the plane, 6 to 10 points: 1.56 → 1.59. So the search gives no sign of an unbounded quotient. It is not a proof: hill climbing finds only local maxima, and the number of scales is small.

## 7. Order of the constants

n, c₀ and the C_{ij} of (K) are given. N = n+1, N₀ = N+2, ε = 1/100, ε₀ = ½, ϑ, θ, B; then ε₁, γ′, γ as in (1.3) of B3; N₁ = N+3−γ′(2N+5) > N+2; the exponent N″ = N+1 of the averages is chosen after N₁ and needs 2N″+1 ≤ 2N₁−1. In Lemma 7.1: C₃, s, δ₁, C₄, c₁(κ), C₀(κ). In B7.4: first κ (2δ_κ^{1/2} ≤ ¼), then δ (C_κδ^{1/2} ≤ ¼); the cells of the third grid have the side ~δs. c₀ enters only in Lemma 1. The order of the steps is: tests for all T_{a,b} ⟹ 𝒜₁ ≤ C𝒯_{loc} ⟹ tests for T_{(a,b)} with C𝒯_{loc} ⟹ Proposition 2 for T_{(a,b)} ⟹ T_{a,b}. No circle. The constants do not depend on a, b, χ, L, M, the grids and the measures. ‖T_{(a,b)}‖ < ∞ is used before the absorption and follows from 𝒜₁ < ∞ (1.1 of B3).

## 8. Answer to the question of the sheet; what is open

The sources ask for real-variable conditions on two weights (or measures) that are necessary and sufficient for the boundedness of a Calderón–Zygmund operator. For the operator "one Riesz transform", p = 2, Theorem B20 is a complete answer in this sense: two functions per cube for the operator and for its adjoint, output on the cube, no further condition, all pairs of measures. It is the analogue of the theorem of Li, Shen, Volberg and Wick for the vector of the Riesz transforms, with one more test function, and this function is needed for n ≥ 2 (Proposition B11 of `constructor_B4.md`; I read its short proof and found it correct, see also D6 (e)). As a by-product the tail condition (ii) of the sheet follows from the local tests.
*Open:* p ≠ 2 for one Riesz transform (by Theorem `t:poly` of the sheet tests on polynomials, one cube at a time, cannot suffice); the least set of test functions for kernels Ω_dΩ′ of degree d ≥ 2 and for other degenerate kernels; kernels (x_i−y_i)K with K of changing sign (positivity is used in Lemma 1 and in Lemma 7.1 of B3).

## 9. Novelty and credit

Two searches (one Riesz transform, two arbitrary measures, tests; T1 theorem for individual Riesz transforms) and a word search in arXiv:2612.32079 and arXiv:2612.37913: both preprints treat the vector of the Riesz transforms (or bound the components by tests on polynomials and A₂ conditions), not one Riesz transform alone. Alexis, Luna-Garcia, Sawyer and Uriarte-Tuero (arXiv:2308.15739) treat an individual Riesz transform for doubling measures and p ≠ 2 (failure of the scalar T1 theorem). I found no statement like Theorem B20. This was a short search.
*Credit:* the averages g_P and the device (3.5) are from Culiuc and Treil, the close pairs from Nazarov, Treil and Volberg, tests on polynomials and local tests for Riesz transforms from Li, Shen, Volberg and Wick; for Lemma 1 see F3. If σ lies on a hyperplane x_i = const, the theorem is of the type of Sawyer's theorem for positive kernels: with x_i = 0 on supp σ, T*(x_i1_Q w) = I*(1_Q x_i²w), I the positive operator with the kernel K, and ‖x_i1_Q‖_w² = ∫_Qx_i²dw; so the dual test with x_i is Sawyer's dual test. New as far as I can see: the theorem itself, and the remark that the proof of B3 needs the size condition on one scale only.

## Log
- 12:31 PM PT skeleton saved, md5 of the text checked
- 12:32 PM PT B9 read completely once; B3 (second version), B7 and [S] (Sections 2-6) read completely once
- 12:40 PM PT first pass by hand: Lemma 1, exponent N+1 in (F1)-(F3), (4.1), (4.4), Lemma 4.1, B7.4 with one-scale condition: no error found; next: complete list of the uses of A in B3 and B7, then the sheet
- 12:41 PM PT definition of the truncations checked in constructor_A.md, Section 0 (chi non-decreasing, 0 on [0,1], 1 on [2,infinity)): Lemma 1 fits; sheet read (question, t:cond, t:uncond, t:oneR)
- 12:43 PM PT Section 5 (complete list of the uses of the size condition) saved: the tail occurs only in (4.1) of B3
- 12:46 PM PT programs local_tests.py, grow.py written; first run: two point masses give quotient 1 exactly; long run started
- 12:47 PM PT Section 4, D1 to D3 saved; literature: the two preprints of December 2026 treat only the vector of Riesz transforms (word search), nothing on one Riesz transform for p = 2 and arbitrary measures
- 12:48 PM PT Section 4, D4 (second proof of the one-scale condition) and D5 saved
- 12:49 PM PT lemma1_check.py: Lemma 1 and D4 confirmed on 60000 random pairs; special cases tested
- 12:49 PM PT Section 3, F1 and F2 saved
- 12:50 PM PT Sections 1, 2 and 3 saved
- 12:51 PM PT file collision noticed at 12:50 PM PT: own report moved to this file, my text removed from the other report
- 12:51 PM PT parent informed about the collision; Sections 7, 8, 9 saved
- 12:51 PM PT Proposition B11: proof read and confirmed; b11_example.py: with indicators only the quotient grows like K, with the second function it stays 1
- 12:52 PM PT D6 (special cases) and D7 (tail condition as a consequence) saved
- 1:06 PM PT Section 6 and the verdict line saved; report proofread; finished
