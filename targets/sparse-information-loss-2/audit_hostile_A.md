Curated by Paata Ivanisvili

# Hostile audit A of `sparse-information-loss-2/constructor_A.md` (N028)

Audited file: md5 12e5317187600cdd4a09f6a8d7edd6a6 (05:18 PT); statements: md5 5de09e9833d86dedd9d0656c278e6651. Tuesday 22 December 2026; final version, 06:27 PT. Of the `blind_*` files of the target only the statements were opened.
Own programs: `code_audit_A/`. Notation as in the audited file: N = N_p(w), σ = w^{1−p′}, (E), (ND), (J), θ_p, λ_p.

## 0. Verdicts

| Claim | Validity | Novelty (as far as I can tell) |
|---|---|---|
| Theorem 1 (a): ‖A_𝒮‖ ≤ C[w]^{θ_p}N under (ND) | VALID | new |
| Theorem 1 (b): ‖A_𝒮‖ ≤ CN² under (E) | VALID | for one operator known (Nieraeth, Theorem A, with X = L^p(w)); the proof is new and direct |
| Theorem 1 (c): N^{3/2} and [w]^{λ_p}N under (E), (J) | VALID | new (n = 1, p = 2 is Theorem t:H of the sheet) |
| Theorem 2 (a), (b): all exponents are best possible, for every p | VALID | new |
| Corollary 3 (a), (b), (c) | VALID | new |
| Corollary 3 (d): real families with (J) have at least n members | VALID | known: Janson 1977, Corollary 4 |
| Theorem 4 (a): [w]_{A_2} ≤ CN⁴ | VALID | known (Stein; Nieraeth, Proposition 3.4) |
| Theorem 4 (b), (c): the power 4 is best possible, single cubes | VALID; the logarithms can be removed (A2 below) | new |
| Theorem 5: ‖A_𝒮‖ ≤ CN²log(e+N) for one Riesz transform | VALID; the logarithm can be removed (A3 below): ‖A_𝒮‖ ≤ CN², which is sharp | new |
| Remark on the proof of [Nie, Theorem A] | CORRECT as a statement on the printed proof; use the formulation in Section 4 | – |

I found no gap. No correction is needed for the validity of a proof. Three corrections concern credit and wording (Section 5: F1–F3).

Five additions are mine (Section 6: A1–A5, with proofs). They need a second check before they go to the sheet. They close most of the open points of the file:
- A3: for one Riesz transform ‖A_𝒮‖_{L^p(w)} ≤ CN², without logarithm, for all p (sharp).
- A4, A5: for real-analytic families with (J) and without (E) the exact exponents are N² and [w]^{μ_p}, μ_p = 1/(p+1) for p ≥ 2, 1/(2p−1) for p ≤ 2. So for p = 2 there are three values of the lost power of [w]: 1/4, 1/3, 1/2.
- A2: Theorem 4(b), (c) hold without logarithms. A1: the bounds pass to Banach function spaces; for one Riesz transform the quantitative statement of [Nie, Theorem A] is true.

## 1. Line by line

**1.1 Lemma 1.** If R′ ⊊ R lie in one residue class mod m, then g(R′) ≥ g(R)+m, and the cubes of 𝒮 between R′ and R (at least m, R excluded, R′ included) all lie in R. So a point of ∪R′ is covered at least m times, and (1.1) follows. Right.

**1.2.** Treil's theorem is for all 1 < p < ∞, all nonnegative coefficients α_R, one dyadic lattice, constant C(p). The translation (μ = σ, ν = w, α_R = |R|^{−1}) is right: ‖Σ⟨gσ⟩_R1_R‖_{L^p(w)} ≤ C‖g‖_{L^p(σ)}. The restriction to ℓ(Q) ≤ 2^L is right,
since for a larger Q both sides split into sums over disjoint cubes of side 2^L.

**Lemma 2.** (i) The sum on the left contains only cubes of 𝒮^i, so all a_R with π(R) = F_j are comparable to 2^{−i}a_{F_j}. The smallest of the N_j nested cubes has h ≥ N_j−1. Two cases N_j ≤ 2^{d/2}, N_j > 2^{d/2}: both give series that are summable in d, and only
max A_j appears. Right. (ii) |U_{F,h}| ≤ η^h|F| by iteration of (1.1); σ(U_{F,h}) ≤ 2^{1−i}η^hσ(F). The case r > 1: Hölder with t < r′, then the level sets of G: all F with inf_FG > λ belong to 𝒮_Q, and the maximal ones have total σ-mass ≤ σ({G > λ}∩Q). Right. κ(1) = 1.

**Lemma 3.** 2^{δhp} = 2^h for δ = 1/p; a_R^pw(R) ≤ [w]σ(R); Lemma 2(ii) with r = s = 1, η = ¼. Right.

**Lemmas 4, 5.** (i) uses the largest |Ω_j| at the direction x_0−y_0, so only (E). (ii) q ↦ q\* is an involution of the grid of R if γ = 2^{−s_0}. Lemma 5: multiply the two inequalities; w(q), w(q′) are positive and finite. Right. N_p(w) ≥ c also holds after adding multiples of the identity.

**2.3.** Rotated dyadic cubes; multiplicity C_n; 𝒮^α is C_nΛ-Carleson: Σ over R° ⊂ P of |R°| ≤ C_nΣ|R| over R in a cube comparable to P (covered by C_n cubes of 𝒟). Right.

**Lemma 6.** The sets q\*∩E_R are pairwise disjoint for all pairs (R,q), so |f_ε| ≤ 1_Q; Khinchine's lower bound holds for all p; the exponent p/2 ≥ 1 is needed only for Hölder. The bound with [w] uses |E_R| ≥ ½|R|. Duality: p ≥ 2 gives m_σ ≤ CN^{p′}, p′ ≤ 2. Right.

**2.5.** 1/p+(1/p′−½) = ½. The second term: [w]^{1/p}N^{p′/p} ≤ C[w]^{1/2}N, since p′/p ≤ 1 and N ≥ c. For p ≤ 2: [σ]_{A_{p′}}^{1/2} = [w]_{A_p}^{(p′−1)/2} = [w]^{θ_p}. Right.

**Lemma 7.** *Step 1.* If R does not split, all cubes of the grid that carry more than θw(R) or θσ(R) lie in a cube of side (4A+5)γℓ < ℓ/4 around q_1; the other ones carry together at most ¼ of w(R), and at most ¼ of σ(R). So ⟨w⟩ and ⟨σ⟩ grow by 4ⁿ·¾ ≥ 3 each, the product by 3^p,
and [w]_{A_p} < ∞ stops the process (R^♯ and R_1 are not dyadic; this is not used). *Step 2.* The factor (4/3)^k is lost by duality, 3^{−k} is won by (2.1), together (4/9)^k. *Step 3.* The supremum is taken before the square function; 2^{h/2} squared is 2^h, which Lemma 2(ii) absorbs on the side of σ.
The sets q′(R) may overlap; this does not matter. *Step 4.* p ≤ 2 by Hölder on Q with r = 1; p > 2 with r = p/2. The families 𝒮^{i,k,j} are subfamilies of 𝒮^i, and h counts in 𝒮^i. Right.

**Lemma 8.** The operator on φmin(w,s) is T_j^t on L^{p′}(σ), norm N; ‖φ min(w,s)‖_{L^{p′}(σ)} ≤ w(2W)^{1/p′}; the result is Nw(2W). On 4W∖2W: the factor φ ≤ Cd/ℓ cancels the logarithm. Outside 4W: ∫g = 0. The constant of (2.2) depends only on 𝒯. g is bounded with compact support and mean zero, so all
quantities are finite, and Uchiyama's inequality is used for an element of H¹. The last step (Carleson condition for the level sets of f^∗) is right. For complex kernels (2.2) is applied to a real function with complex multipliers; this is covered by Uchiyama's Corollary 2, see Section 3.

**Lemma 9.** I recomputed the probability: the bad set in one coordinate has relative length ≤ (2·2^{k/2}+1)2^{−k}; the sum over k ≥ r_0 is ≤ 11n2^{−r_0/2} ≤ ½. The choice i_0 = r_0+2: 2^{(i+r_0)/2}−2^{r_0} ≥ 2^{r_0} for i ≥ r_0+2. The expectation and "norm at least half of the supremum" are right (finitely many
different families 𝒮^τ occur up to sets of measure zero, or one argues with f, g fixed).

**Lemma 10.** Whitney cubes: ½ℓ(W) ≤ dist_∞(x,Q^c) ≤ 5ℓ(W) on 2W gives a bounded number of sizes and so a bounded overlap; 2W ⊂ Q̄. The cubes with ℓ(P) > 2^{−i_0}ℓ(Q) are at most C_n many, by their sizes alone. Right.

**2.11.** B ≤ C min(N^{1/2}, ([w]/N)^{1/p}); the weights 2/(p+2) and p/(p+2) cancel N: N^{1/(p+2)}·N^{−1/(p+2)}. So B ≤ C[w]^{1/(p+2)}. Duality: (p′−1)/(p′+2) = 1/(3p−2). Right.

**2.12.** Right. (J) fails for one real kernel if n ≥ 2 and for one complex kernel if n ≥ 3; for n = 2 there is one complex operator with (J), (x_1+ix_2)/|x| (Janson's remark). R_1 satisfies (ND) but not (E); so for R_1 the bound (1b) is not claimed, and Theorem 5 is the substitute. All Riesz transforms satisfy (E) and (J).

**Lemma 11.** Littlewood–Paley in x′ at fixed t is legitimate: the weight does not depend on x′, and the operators P_i commute with everything. The splitting of M(τ,ξ′) at |τ| → ∞ is right, the symbol estimates |∂_τ^a∂_{ξ′}^αG| ≤ C(1+|τ|)^{−1−a} give the kernel bound with the logarithm at t = 0 and the decay |t|^{−2} at infinity
(for a = 2). The term with sgn is a truncated Hilbert transform and is written as an average of modulations of H; the ℓ²-valued extension is the theorem of Marcinkiewicz and Zygmund. The l-sum converges because Φ is integrable with a power to spare. Density: the functions f_1⊗f_2 with f̂_2 ∈ C_c^∞(ℝ^{n−1}∖0) span a dense
subspace of L^p(ℝ^{n−1}), 1 < p < ∞. Right.

**(3.4).** Case p = 2: direct computation, constant 27[v]. Then sharp extrapolation from p_0 = 2 with the exponent ½: max(1,(p_0−1)/(p−1))·½ = θ_p. Right.

**3.3.** ⟨v_ε⟩_I ≤ Cε^{−1}|I|^{−1+ε}; ⟨v_ε^{1−p′}⟩_I^{p−1} ≤ C|I|^{1−ε} (for p ≥ 2 the exponent (1−ε)(p′−1) is in (0,1]). ∫_0^{1/4}(log 1/t)^pt^{−1+ε}dt ≈ ε^{−p−1}. So ‖A_𝒮‖^p ≥ cε^{−p−1}/ε^{−1}. The family 𝒮 is C_n-Carleson: C_n(s/r)^{n−1}rⁿ = C_nsⁿ(r/s) is summable over dyadic r ≤ s. For p < 2 by duality. Right.

**Proposition 12.** I recomputed every exponent.
- (3.5), the distance of the zero to the children, (3.6), (3.7), (3.8): right. In particular Θ = c κη^{1−q}N^{1−q} = c′N^{q−1/2}, because (β+1)(q−1) = 1 and b = 2−q.
- (iv): A_𝒮f_0 ≥ 8^k on J_I (the term of I alone); the sum over k gives κN = N^{3q/2}. Right.
- (i) Claim 1 and Claim 2: right. The decisive case is L ⊂ Z_A, L ⊄ J_A: κN^{1−q}max(η,ϱ)^{b−1} ≤ κN^{(1−q)/2}·C. It is smaller than κ; the case |L| ≥ c|A| gives κ. The exponent β = b/(q−1) is what makes this work for q < 3/2.
- (3.9): Jensen twice; the coefficient 32^{−i} is split as 16^{−i}·2^{−i}. Right.
- Lemma 13: (3.10) holds with ν = Δ; the terms (⟨Φ⟩_B−⟨Φ⟩_I) use Σ_{j≤l}8^j ≤ C8^l. κN^{1−q/2} = N^q. The part with ⟨Φ⟩_IHγ: η^qκN = 16^{−q}N^{q}, by (3.8) and Σ_{I∈𝒞_k}γ(I)|⟨Φ⟩_I|^q ≤ ∫|Φ|^q. Right.
- (ii) (α), (β): Petermichl's bound on L^q(u°), exponent 1/(q−1), [u°] ≤ CN^{q−1}. (β) is right since u = Θu° on J with one number Θ and only u° appears on the left after division. (γ): f_∞, (3.11), the comparison of Hf_Z with H(Φγ), the two sums, and the local term with (3.12), including l ≤ 1: right.
- (iii): five regimes; I recomputed (3) and (4). In (4) the sets 𝒢_a are disjoint and Stein's inequality for conditional expectations holds for every 1 < q < ∞ and every measure. Right.

**3.4, proof of Theorem 2(b).** ‖A_{𝒮_n}(f_0⊗1)‖ = ‖A_𝒮f_0‖ (the cubes I×Q′ for fixed I tile I×[0,1)^{n−1}). [w]_{A_q} ≤ C[u]_{A_q}. 3q/2−1 = 1/(2λ_q). For p > 2: (3q/2−1)(p−1) = (p+2)/2 with q = p′. The remark that the characteristics tend to infinity is right. Right.

**Section 4.** (a): right. (b): [v]_{A_2} ≤ C/δ; the Fujii–Wilson constants; ⟨w⟩⟨σ⟩ ≥ cδ^{−2} on the large cube; the cross terms use |K_j(z)| ≤ C|z′||z|^{−n−1}, which needs only Ω_j(e_n) = 0 and smoothness (from Π_+ to Π_− the size of the kernel is enough, so the zero at −e_n is not used): ∫|x′|²(δ+|x′|)^{−n} ≤ C and ∫(δ+|y′|)^{−n} ≤ C/δ in ℝ^{n−1}. Right (also for n = 2). (c): right.
The example: I checked the multipliers of cos kφ, sin kφ for k = 1, 3 with sign: the ratio is −1/3, so m_1 = c cos φ(1−⅓cos²φ) and (J) holds; (ND) holds; both Ω_j vanish at ±e_2.

**Section 5.** 5.1: 𝔸 < ∞ since w ∈ A_p and the constant (1.1) is fixed; (5.1) is linear in 𝔸; K_0 is chosen last but depends only on n, p; nothing in C(K_0) depends on w. 5.2: Lerner's inequality is applied with X = L^p(w), and Σ_k2^{−k/2}(k+6) < ∞. The bad cubes are removed before the second thinning, so C_1
does not depend on K_0. 5.3: σ′(P_R) ≤ Cσ(R) for cubes that are not bad (k = 0), so Y′ is dominated through the maximal function of σ′; the kernel of R_1 has a constant sign on q_0×q′ because |x_1−y_1| ≥ εℓ there. 5.4: the order of the constants c_1, ε, γ, θ, η is consistent. The main term is ≥ (c_2/c_1)a_R:
the cube q_1 of side r = c_1ℓ carries at least c(r/ℓ)^{n−1}σ(R), and the kernel is ≥ cr^{−n} there; so (r/ℓ)^{n−1}r^{−n}ℓⁿ = ℓ/r = 1/c_1. The far part varies by at most Cc_1K_0a_R. If the far part is negative on both sets one takes G^−. The weak type bound: |P∖S part| ≤ Cγ^{−n}θℓⁿ. In (5.2) the kernel has one sign on
q_0×F(R), since F(R) lies in one of G^± and |y_1−x_1| ≥ 3r. (5.3): the sets F(R) for different P_R are disjoint because F(R) avoids all smaller cubes of the family {P_R}. 5.5: right; [w] ≤ CN^{2p} enters only in H. So the theorem holds, with the same proof for all Ω with Ω(x)x_1 > 0 (Remark 5.1), and by rotation for each fixed a_1R_1+…+a_nR_n.

## 2. The points named in the task

1. *Hypotheses of quoted theorems.* Section 3. All right. Buckley's bounds, sharp A_1 estimates and the sharp reverse Hölder inequality are not used in the file.
2. *From the norm of the family to one cube.* Lemma 4 gives for a cube R of the family one operator of the family that sees the mass; the index depends on R, but there are only M indices, so one sums over j (Lemma 7) or over j_± (Lemma 6). No step takes one operator for all cubes.
3. *Exponents and duality.* Recomputed. The dual family 𝒯^t satisfies the same conditions; ‖A_𝒮‖ is self-dual; [σ]_{A_{p′}} = [w]^{p′−1}.
4. *Examples of Theorem 2.* The weights are in A_p with the stated constants, the norms of all T_j are bounded as stated for every p, the constants of the sparse families are C_n and 8/7.
5. *Theorem 4 (b), (c).* Right; the logarithm comes only from the use of the mixed A_2–A_∞ bound, and it can be avoided (A2).
6. *Theorem 5.* Right. The logarithm comes from the sum over chains in 5.5; it is not needed (A3).
7. *Nieraeth.* Section 4.
8. *Numerics.* Section 7.
9. *Literature.* Section 8.

Degenerate cases that I tried: n = 1; n = 2 with (n−1)/2 = ½; p near 1 and p large; Ω_j complex; Ω_j even for all j (then (J) fails and (2a) applies, for n ≥ 2 only; for n = 1 an even Ω with mean zero vanishes); families with one member ≡ 0; 𝒮 with one cube; weights with [w] ≈ 1 (then N ≥ c is needed, Lemma 5).

## 3. Quoted theorems against their sources

| Source | Used for | Result |
|---|---|---|
| Treil, arXiv:1201.1455, Theorem 2.1 | 1.2 | read; all 1 < p < ∞, dyadic, constant C(p): as quoted |
| Uchiyama, Acta Math. 148 (1982), Theorem 1, Corollaries 1, 2 (p. 217–218) | Lemma 8 | read; the multipliers are C^∞ and homogeneous of degree 0, the condition is exactly (J), the functions are complex-valued: as quoted |
| Janson, Math. Scand. 41 (1977), Theorem 5, Corollary 4 | necessity of (J), Corollary 3(d) | read; see F1 |
| Hytönen–Pérez, arXiv:1103.5562, Theorem 1.3 | (4.1) | read; as quoted. There (1.5) says that [w]_{A_2} ≤ c‖T‖ is false for each T; this is another inequality |
| Lerner, arXiv:1202.2824, Section 3, (3.2) | 5.2 | read; his sparse families are those with (1.1), η = ½; X any Banach function space: as quoted |
| Nieraeth, arXiv:2405.20907v3, Theorem A, Proposition 3.4, Theorem 3.26 | remark | read; Section 4 |
| Petermichl 2007; Dragičević–Grafakos–Pereyra–Petermichl 2005, Theorem 1; Duoandikoetxea 2011, Theorem 3.1; Stein 1970, Theorem 8, p. 103; Stein 1993, p. 210–211; Fefferman–Stein; Burkholder; Khinchine; Marcinkiewicz–Zygmund | (3.4), Proposition 12, standard steps | not opened by me; the statements are the standard ones, and the hypotheses are satisfied |

A small point: the parenthesis after Theorem 5 ("If (ND) holds and N_p(w) < ∞, then w ∈ A_p by a theorem of Stein") is right, but if Ω_j(u_0) ≠ 0 and Ω_k(−u_0) ≠ 0 only for different j, k, then Stein's *statement* (one operator) does not cover it. His proof does, with the two operators in the two steps, as in Theorem 4(a).

## 4. The remark on Nieraeth's Theorem A

*What is printed (arXiv version 3 of 15 September 2025, there called the final version, accepted by J. Funct. Anal.).* For a weight w he writes ‖f‖_{L^2_w} = ‖fw‖_2 and [w]_2 = sup_Q⟨w²⟩_Q^{1/2}⟨w^{−2}⟩_Q^{1/2}, so [w]_2² = [w²]_{A_2}. Theorem A says: if X is an order-continuous Banach function space with the Fatou property and T: X → X is a non-degenerate linear operator, then all sparse operators are bounded on X
(with several equivalent conditions), and "moreover" sup_𝒮‖A_𝒮‖_{X→X} ≤ C‖T‖²_{X→X}. In the proof of (vi) ⇒ (iv) a weight w with ‖T‖_{L²_w} ≤ C‖T‖_X is taken from Theorem 3.26, and then the text says "by Proposition 3.4 we have X ∈ A and, for any w constructed as in (ii), [w]_2 ≲ ‖T‖_{L²_w→L²_w}", after which
‖A_𝒮‖_{L²_w} ≤ C[w]_2² is used. Proposition 3.4 gives [w]_2 ≤ C‖T‖²_{L²_w→L²_w}, with the square.

*What follows from the audited file.* The inequality [w]_2 ≤ C‖T‖_{L²_w}, that is [w²]_{A_2} ≤ C‖T‖²_{L²(w²)}, with C independent of w,
- is true if T is a homogeneous operator whose Ω has no zeros, for instance H (see F2);
- is false for one Riesz transform if n ≥ 2 (Theorem 4(b)): [w²]_{A_2} can be as large as ‖T‖⁴_{L²(w²)} up to logarithms, and with A2 exactly as large.
With Proposition 3.4 as it is stated, the printed argument gives sup_𝒮‖A_𝒮‖ ≤ C‖T‖⁴ in general, and ‖T‖² if Ω has no zeros.

*What is not affected.* All equivalences in Theorem A, and the second quantitative statement there (with condition (vii)).
*Does the quantitative statement remain true?* For one Riesz transform: yes, by another argument, for X = L^p(w) by A3 (Theorem 5 of the file gives it up to a logarithm), and for all X by A3 and A1. For real-analytic kernels with the property (R) of A5 it is true as well. For other homogeneous kernels with zeros of Ω I know only the power 3 (A1), and no counterexample. So one must not write that the theorem is false; one may write that
the proof of its quantitative part is incomplete for operators whose Ω has zeros.
The printed journal version (J. Funct. Anal. 290 (2026), 111209) was not available to me; the statement on the sheet should refer to the arXiv version.

## 5. Corrections (credit and wording; no proof is changed)

**F1 (credit for Corollary 3(d)).** Janson 1977, Corollary 4: if real multipliers m_1,…,m_k characterize H¹(ℝⁿ), then k ≥ n; proof by the odd map x ↦ (M(x)−M(−x))/|M(x)−M(−x)| from S^{n−1} to S^{k−1}. He adds that for complex multipliers at least n/2 are needed, that this is sharp, and that no proper subfamily of the Riesz transforms suffices.
For real *kernels* m_j(ξ)−m_j(−ξ) is purely imaginary and the proof is the same. So 2.12 must quote him: "(d) is due to Janson [Jan77, Corollary 4]". His proof of the necessity of (J) uses functions that depend on x_1 only; the reduction to weights of one variable in 3.3 has the same idea. The sentence "by the Borsuk–Ulam theorem" on the sheet gets the same reference.

**F2 (credit for (1b), one operator).** (E) implies [w]_{A_p} ≤ CN_p(w)^p for all w ∈ A_p. *Proof.* Take a cube R with ⟨w⟩_R⟨σ⟩_R^{p−1} ≥ ½[w]_{A_p}. If R did not split (Step 1 of Lemma 7), there would be a cube with a product ≥ (3^p/2)[w]_{A_p} > [w]_{A_p}. So R splits, and testing on σ1_{q′} gives c⟨σ⟩_R^pw(R) ≤ N^pσ(R). ∎ With p = 2 this is the
inequality used in [Nie], so for one operator without zeros of Ω his proof is complete, and with X = L^p(w) it gives (1b). The same holds for a family. The verdict "Theorem 1 new" in Section 7 of the file has to be restricted to (a), (c); for (b): "for one operator contained in [Nie, Theorem A]; new direct proof".

**F3 (wording on Nieraeth).** Replace the passage in Section 7 and the sentence "The proof given there uses …, which fails for one Riesz transform" on the sheet by the formulation in Section 9 below: name the version, say that the qualitative theorem is not affected, and do not say that the quantitative statement is false: for one Riesz transform it is true (Theorem 5 up to a logarithm; A3 and A1 completely).

Minor: in Section 10 the sentence "It improves it in case (a)" is right (N^{3/2} instead of N²). In the introduction "up to one logarithm" is right as it stands; with A3 the logarithm disappears.

## 6. Additions (mine; a second check is needed before they are used)

**A1 (Banach function spaces).** *Let X be an order-continuous Banach function space on ℝⁿ with the Fatou property, let 𝒯 satisfy (ND), and N_X = max_j‖T_j‖_{X→X} < ∞. Then for all sparse families ‖A_𝒮‖_{X→X} ≤ Cψ(N_X), where C depends only on n, 𝒯, Λ and*
- *ψ(t) = t³ in general; ψ(t) = t² if (E) holds; ψ(t) = t^{3/2} if (E) and (J) hold, in particular for H (n = 1) and for all Riesz transforms together;*
- *ψ(t) = t² also for one Riesz transform, n ≥ 2 (with A3; with Theorem 5 of the file t²log(e+t)), and for the families of A5.*

*Proof.* As in [Nie], with Theorem 1 and Theorem 5 (or A3) for p = 2 at the end. By Grothendieck's theorem each T_j extends to X[ℓ²] with norm ≤ K_GN_X. So for finitely many T_n ∈ {T_1,…,T_M} and f_n ∈ X, ‖(Σ|T_nf_n|²)^{1/2}‖_X ≤ MK_GN_X‖(Σ|f_n|²)^{1/2}‖_X. This is condition (i) of [Nie, Theorem 3.26] (Kalton–Lorist–Weis, Theorem 2.3.1)
for Γ = {T_1,…,T_M}. The proof of [Nie, Proposition 3.4], with T_{j_+} and T_{j_−} in the two steps, gives X ∈ A, so A_𝒮f ∈ X for finite 𝒮 and f ∈ X. Let f ≥ 0. By the theorem there is a weight v with max_j‖T_j‖_{L²(v²)} ≤ CN_X, ‖f‖_{L²(v²)} ≤ C‖f‖_X, ‖A_𝒮f‖_X ≤ C‖A_𝒮f‖_{L²(v²)}. Then v² ∈ A_2 (Stein), and by the results for p = 2
‖A_𝒮f‖_X ≤ C‖A_𝒮f‖_{L²(v²)} ≤ Cψ(CN_X)‖f‖_{L²(v²)} ≤ Cψ(N_X)‖f‖_X. For ψ = t³ use (1a) and Theorem 4(a). Sparse families that are not dyadic are dominated by 3ⁿ dyadic ones; infinite ones by the Fatou property. ∎
So for families with (E) and (J) the bound of [Nie, Theorem A] improves from the power 2 to 3/2, and 3/2 is sharp already for X = L²(w), n = 1, T = H. For one Riesz transform the bound stated there, sup_𝒮‖A_𝒮‖ ≤ C‖T‖², is true, and the power 2 is sharp.

**A2 (Theorem 4(b), (c) without logarithms).** *In (4.1) one can take B² = C/δ. Hence there are w_i ∈ A_2 with N_2(w_i) → ∞ and [w_i]_{A_2} ≥ cN_2(w_i)⁴, and single cubes with ‖A_{{R_i}}‖_{L²(w_i)} ≥ cN_2(w_i)².*

**Lemma S (shells).** *Let n ≥ 2, 1 < q < ∞, let s be a half-line or a segment of length ≥ c, d = dist(·,s), 0 < δ < 1 and v = min(1,δ+d)^{−n}. Then ‖T‖_{L^q(v)} ≤ Cδ^{−1/q} for every operator T of our type.*
Proof. Let δ = 2^{−I}, ρ_i = 2^iδ, D_0 = {d ≤ δ}, D_i = {ρ_{i−1} < d ≤ ρ_i} for i ≥ 1; v ≈ v_i := min(1,ρ_i)^{−n} on D_i. Let ρ_i < ρ_k/8. For x ∈ D_k, y ∈ D_i we have |x−y| ≥ cρ_k, so |K(x−y)|, |K(y−x)| ≤ C(ρ_k+|x−y|)^{−n}. Since D_i lies in the ρ_i-neighbourhood of s, ∫_{D_i}(ρ_k+|x−y|)^{−n}dy ≤ C(ρ_i/ρ_k)^{n−1}, and
∫_{D_k}(ρ_k+|x−y|)^{−n}dx ≤ C. By Hölder's inequality (Schur's test) the norm of T from L^q(D_i,dx) to L^q(D_k,dx) is ≤ C(ρ_i/ρ_k)^{(n−1)/q′}, and from L^q(D_k,dx) to L^q(D_i,dx) it is ≤ C(ρ_i/ρ_k)^{(n−1)/q}. With the weight, the first norm is multiplied by (v_k/v_i)^{1/q} ≤ 1 and the second one by (v_i/v_k)^{1/q}. So the second one is
≤ C(ρ_k/ρ_i)^{1/q} if ρ_k ≤ 1, and ≤ Cρ_i^{−1/q}ρ_k^{−(n−1)/q} if ρ_i ≤ 1 < ρ_k. If |i−k| ≤ 3, or on {d > 1}×{d > 1}, the weight is comparable to a constant and the norm is ≤ C. In the matrix of these norms ({d > 1} is divided into shells only for the entries that connect it with {d ≤ 1}) all row sums and all column sums are ≤ Cδ^{−1/q}. ∎

*Proof of A2.* The weight v in (4.1) is the inverse of the one in Lemma S. Lemma S with q = 2 for T and, by duality, for T^t gives ‖T‖_{L²(v)}, ‖T‖_{L²(v^{−1})} ≤ Cδ^{−1/2}. The rest of the proof of (b) gives N_2(w)² ≤ C/δ, while [w]_{A_2} ≥ cδ^{−2} and ‖A_{{R}}‖ ≥ cδ^{−1}. ∎ (Theorem 1.3 of [HP13] is then not needed.) Test 2 in Section 7 agrees: N_2(w)²δ converges.

**A3 (Theorem 5 without the logarithm).** *Let n ≥ 2, 1 < p < ∞ and N = ‖R_1‖_{L^p(w)}. For all w ∈ A_p and all Λ-Carleson 𝒮:* ‖A_𝒮‖_{L^p(w)} ≤ C(n,p,Λ)N². By (2a) the power 2 is best possible for every p.

*Idea.* The file shows that |R_1σ′| is large on a set F(R) near a cube R of type 2 and then goes back from F(R) to R with the norm of R_1, for each cube separately. This is what costs the sum over a chain. If |R_1σ′| ≥ ca_R and |R_1g| ≥ c⟨g⟩_R hold on *one* set F(R) for the function g by which one tests, and the sets F(R) are disjoint, then
all cubes of type 2 are estimated at once: Σa_R⟨g⟩_R|R| ≤ C∫|R_1σ′||R_1g|dx ≤ CN²‖σ′‖_{L^p(w)}‖g‖_{L^{p′}(σ)}.

**Lemma C.** *For K_0 ≥ 1, ϱ > 0, ε_0 > 0 there are ε ∈ (0,ε_0) and c_3 > 0 that depend only on n, K_0, ϱ, ε_0, such that the following holds. Let P be a cube of side ℓ, R a cube with 3R ⊂ P, ℓ ≤ 18ℓ(R), t ∈ ℝ, S = {y ∈ P: |y_1−t| < 4εℓ}, a > 0. Let f ≥ 0 be integrable with bounded support, f = 0 on P∖S,
∫_Rf ≥ ½a|R|, and ∫_{2^kP}f ≤ K_02^{k/2}a|2^kP| for all k ≥ 0. Then |{y ∈ 2R∖S: |R_1f(y)| < c_3a}| ≤ ϱ|P|.*
Proof. By scaling, P = [0,1]ⁿ and a = 1. If the lemma is false for K_0, ϱ, ε_0, there are for i = 1, 2, … data R_i, t_i, f_i with ε = ε_0/(2i), such that E_i = {y ∈ 2R_i∖S_i: |R_1f_i(y)| < 1/i} has measure > ϱ. We pass to subsequences several times. Let R_i → R (closed cubes, 3R ⊂ P, side ≥ 1/18), t_i → t, and let the
measures f_idy on P converge weakly∗ to μ. Then μ lives on the hyperplane H = {y_1 = t} and μ(R) ≥ ½18^{−n}; so H meets R.
*Outside of P.* Let y_\* be the centre of P, κ_i = ∫_{P^c}K(y_\*−z)f_i(z)dz ∈ ℝ, V_i(y) = ∫_{P^c}(K(y−z)−K(y_\*−z))f_i(z)dz. Let J ⊂ int P be compact. For y ∈ J, and also for complex y in a small neighbourhood of J in ℂⁿ, the integrand is defined, holomorphic in y and at most C_J|z−y_\*|^{−n−1}f_i(z), and
∫_{P^c}|z−y_\*|^{−n−1}f_i(z)dz ≤ CΣ_k2^{−k(n+1)}K_02^{(k+1)/2}2^{(k+1)n} ≤ CK_0. By Montel's theorem a subsequence of V_i converges, locally uniformly in int P, to a function V that is real-analytic in int P. Let also κ_i → κ ∈ [−∞,∞]. The numbers κ_i are not bounded a priori.
*Limit.* On compact subsets of int P∖H we have R_1(f_i1_P) → R_1μ uniformly, and R_1f_i = R_1(f_i1_P)+V_i+κ_i. The sets E_i lie in J_0 = {y ∈ P: dist_∞(y,∂P) ≥ 1/36}, and E = limsup E_i has |E∖H| ≥ ϱ. For y ∈ E∖H, R_1f_i(y) → 0 along a subsequence. This is impossible if |κ| = ∞. So κ ∈ ℝ, and U = R_1μ+V+κ vanishes on E∖H.
U is real-analytic on each of the two convex open sets P^± = {y ∈ int P: ±(y_1−t) > 0}, so it vanishes identically on one of them, say on P^+ (for P^− the proof is the same). So R_1μ = −V−κ is bounded on P^+∩J_0, by B say. For z ∈ R∩H and 0 < s < 1/36 the point z+se_1 lies in P^+∩J_0, and
 B ≥ R_1μ(z+se_1) = c_n∫s(s²+|z−ζ|²)^{−(n+1)/2}dμ(ζ) ≥ cs^{−n}μ(B(z,s)).
R∩H is covered by Cs^{−(n−1)} such balls. So μ(R) ≤ CBs for all small s, a contradiction. ∎

*Proof of A3.* We keep 5.1 and the cubes P_R; (5.1) is replaced by τ_1(𝒮) ≤ C(K_0)N²+(C_1/K_0)𝔸, C_1 independent of K_0; the absorption is the same. Fix 𝒮 ⊂ 𝒟 finite with (1.1), η = ½, all P_R in one lattice 𝒟^α, Q ∈ 𝒟, σ′ = σ1_Q, and a bounded g ≥ 0 with compact support, ‖g‖_{L^{p′}(σ)} = 1.
Put a_R = ⟨σ⟩_R, b_R = ⟨g⟩_R. The dual of L^p(w) with respect to dx is L^{p′}(σ); so we have to show
 Σ_{R∈𝒮,R⊂Q}a_Rb_R|R| ≤ (C(K_0)N²+(C_1/K_0)𝔸)σ(Q)^{1/p}. (6.1)
Cubes with b_R = 0 are left out.
*Bad cubes.* R is bad if ⟨σ′⟩_{2^kP_R} > K_02^{k/2}a_R for some k ≥ 0, or ⟨g⟩_{2^kP_R} > K_02^{k/2}b_R for some k ≥ 0. For the first kind the sum in (6.1) is ≤ K_0^{−1}Σ_k2^{−k/2}∫(Σ_R⟨σ′⟩_{2^kP_R}1_R)g dx, for the second kind it is ≤ K_0^{−1}Σ_k2^{−k/2}∫σ′(Σ_R⟨g⟩_{2^kP_R}1_R)dx. By Lerner's inequality
(as in 5.2) in X = L^p(w) and in X = L^{p′}(σ), where 𝔸 is the same number, both are ≤ (C_1/K_0)𝔸σ(Q)^{1/p}.
*Parameters.* From now on all cubes are good and constants may depend on K_0. Let ϱ = 9^{−n}/20, ε_0 = 9^{−n}/200, take ε, c_3 from Lemma C, then γ = 2^{−s} ≤ ε/4, then θ ≤ ½γⁿ, then η, each small enough. As in 5.2 we may assume, for the price of a constant factor, (1.1) with η for 𝒮 and for {P_R}, and that R ↦ P_R is injective. Let 𝒢(P) be the grid of
γ^{−n} cubes of side γℓ in P = P_R, ℓ = ℓ(P).
*Type 1:* there are q, q′ ∈ 𝒢(P_R) with |x_1−y_1| ≥ εℓ for x ∈ q, y ∈ q′, ∫_qg ≥ θb_R|R|, σ′(q′) ≥ θa_R|R|. *Type 2:* all other cubes.
*Type 1.* The sum in (6.1) over these cubes is ≤ θ^{−1}∫X′g ≤ θ^{−1}‖X′‖_{L^p(w)}, X′ = Σa_R1_{q(R)}. We estimate X′ as in Steps 3, 4 of Lemma 7, but in the lattice 𝒟^α, with the family 𝒫 = {P_R}, the measure σ′ and the averages a^∗_P = ⟨σ′⟩_P. As R is good, 18^{−n}a_R ≤ a^∗_{P_R} ≤ K_0a_R. On q(R) we have |R_1(σ′1_{q′(R)})| ≥ ca^∗_{P_R}, because the
kernel has one sign on q×q′ and |x_1−y_1| ≥ εℓ. The principal cubes, the classes 𝒫^i, the numbers h(P) and Lemma 2 are used for (𝒫, σ′); q(R), q′(R) ⊂ P_R as needed. The packing constant of 𝒫 with respect to σ′ is ≤ Cm_σ(𝒮): for P_0 ∈ 𝒟^α, Σ_{P_R⊂P_0}σ′(P_R) ≤ CΣ_{R⊂P_0∩Q}σ(R) ≤ Cm_σ(𝒮)σ′(P_0) (sum over the maximal R).
So ‖X′‖_{L^p(w)} ≤ CNm_σ^{1/2}σ(Q)^{1/p} ≤ CN²σ(Q)^{1/p} by Lemma 6.
*Type 2.* There are q_0, q_0′ ∈ 𝒢(P) with ∫_{q_0}g ≥ γⁿb_R|R| and σ′(q_0′) ≥ γⁿa_R|R|. Let t be the first coordinate of the centre of q_0, S = {y ∈ P: |y_1−t| < 4εℓ}. As R is not of type 1 and θ < γⁿ: q_0, q_0′ have distance < εℓ in the direction x_1; a cube of 𝒢(P) that is not contained in S has distance ≥ εℓ in this direction from both; so
 σ′(P∖S) ≤ γ^{−n}θa_R|R|, ∫_{P∖S}g ≤ γ^{−n}θb_R|R|.
Lemma C applies to f = σ′1_{S∪P^c}, a = a_R, and to f = g1_{S∪P^c}, a = b_R. By the weak type (1,1) of R_1, the sets {|R_1(σ′1_{P∖S})| > ½c_3a_R} and {|R_1(g1_{P∖S})| > ½c_3b_R} have measure ≤ Cc_3^{−1}γ^{−n}θ|P|. Let F(R) be 2R without S, without the two exceptional sets of Lemma C, without the last two sets, and without the
cubes P_{R′} ⊊ P_R. Since |2R| ≥ 9^{−n}|P|, |S| ≤ 8ε|P|, we get |F(R)| ≥ (9^{−n}(1−0.04−0.1)−Cc_3^{−1}γ^{−n}θ−η)|P| ≥ ½9^{−n}|P|, and on F(R)
 |R_1σ′| ≥ ½c_3a_R and |R_1g| ≥ ½c_3b_R.
The sets F(R) ⊂ P_R are pairwise disjoint. By Hölder's inequality (σ^{1/p′}w^{1/p} = 1) and since R_1^t = −R_1,
 Σ_{R of type 2}a_Rb_R|R| ≤ CΣ_R∫_{F(R)}|R_1σ′||R_1g|dx ≤ C‖R_1σ′‖_{L^p(w)}‖R_1g‖_{L^{p′}(σ)} ≤ CN²‖σ′‖_{L^p(w)}‖g‖_{L^{p′}(σ)} = CN²σ(Q)^{1/p}.
This proves (6.1). ∎ (5.4, 5.5 of the file and the bound [w]_{A_p} ≤ CN^{2p} are not needed.)

*Remarks.* 1. The constant is not explicit because of the compactness argument. 2. By rotation the same holds for a_1R_1+…+a_nR_n, a ∈ ℝⁿ∖0. For other real-analytic kernels see A5. 3. For Ω that is only smooth, with Ω(x)x_1 > 0 off {x_1 = 0} (Remark 5.1), the identity theorem is not available; there 5.5 gives at least the smaller power (log(e+N))^{max(1/p,1/p′)}: with n_l(x) = #{R ∈ 𝒮_2^{[l]}: x ∈ R, g(R) < H} ≤ min(H, 2^{−lp}A(x)), A = Σ_{𝒮_2}a_R^p1_R, one has Σ_{g(R)<H}a_R1_R ≤ 2Σ_l2^ln_l ≤ C_pH^{1/p′}A^{1/p}, and ∫Aw ≤ CN^{2p}σ(Q) by (5.3).

**A4 (common zeros of Ω: a third exponent).** Put μ_p = 1/(p+1) for p ≥ 2 and μ_p = 1/(2p−1) for p ≤ 2; so λ_p < μ_p < θ_p, and μ_2 = 1/3. *Let n ≥ 2, Ω_j ∈ C^∞, and let (E) fail: Ω_j(u) = 0 for all j and some unit vector u. Then for every p there are w_i ∈ A_p, [w_i]_{A_p} → ∞, and C_n-Carleson 𝒮_i with*
 ‖A_{𝒮_i}‖_{L^p(w_i)} ≥ c[w_i]_{A_p}^{μ_p}N_p(w_i) *and* ‖A_{𝒮_i}‖_{L^p(w_i)} ≥ cN_p(w_i)².
So for families with (J) and without (E) both inequalities of (1c) are false, for every p. (The zero at −u, which the file assumes in Theorem 4(b), (c), is not needed. It is not needed there either: the part from Π_+ to Π_− is bounded by the size of the kernel alone.)

*Idea.* w° ≈ (N|x|ⁿ)^{q−1} is Buckley's power weight: σ° has the mass ≈ 1 near the point 0, and all averages over cubes around 0 see it. At the points z_k = 16^{−k}u we add large masses of w. The operators do not see them from 0, because Ω_j(u) = 0.

*Construction.* The family 𝒯^t has the zero −u; so by duality let p = q ≤ 2 (at the end [w^{1−q′}]_{A_p} = [w]_{A_q}^{p−1}, and (2q−1)(p−1) = p+1 for q = p′). By rotation let u = e_n (rotated cubes are replaced by comparable cubes of 3ⁿ lattices, as in 2.3). Let x_0 = (1/3,…,1/3) ∈ ℝⁿ, and let Q_k ∋ x_0 be the dyadic cube with side 16^{−k}; x_0 has in every Q_k
the relative position (1/3,…,1/3). So Q_{k+1} ⊂ Q_k has distance ≥ c16^{−k} from ∁Q_k. Let N ≥ 2, a_k = 16^{nk} = |Q_k|^{−1}, Z_k = Q_k∖Q_{k+1}, and
 σ° = a_N on Q_N, σ° = a_k/N on Z_k (0 ≤ k < N), σ° = 1/N off Q_0, w° = (σ°)^{1−q}.
For 0 ≤ k < N/2 let s_k be the segment of length 16^{−k}/16 in direction e_n with centre x_0+⅓16^{−k}e_n, d_k = 32·16^kdist(·,s_k), B_k = {d_k < 1} ⊂ Z_k, B = ∪B_k, δ = N^{−q}, v_k = min(1,δ+d_k)^{−n}. Let w = w°v_k on B_k, w = w° off B, σ = w^{1−q′} ≤ σ°, and 𝒮 = {Q_k: k < N/2}, a 2-Carleson family. We have
 1 ≤ σ(Q_k) ≤ σ°(Q_k) ≤ 2, σ(Z_k) ≤ 1/N, w(B_k) ≈ δ^{−1}(a_k/N)^{1−q}|Q_k| = N^{2q−1}a_k^{−q}. (6.2)
*(i) [w]_{A_q} ≈ N^{2q−1}.* [w°]_{A_q} ≤ CN^{q−1} as in Claim 1 of 3.5: on a cube that is much smaller than the smallest Q_a that contains it, σ° takes at most two values, with ratio ≤ C or ≤ CN. Let L be a cube with L∩B ≠ ∅. If L ⊂ Z_a, then w = const·v_a on L, and [v_a]_{A_q} ≤ C/δ = CN^q (as for (4.1)). Otherwise let Q_a be the smallest one that
contains L (a = 0 if there is none); then ℓ(L) ≥ c16^{−a}, and ⟨w1_B⟩_L⟨σ⟩_L^{q−1} ≤ Ca_a^qw(B∩Q_a)σ°(Q_a)^{q−1} ≤ CN^{2q−1}Σ_{k≥a}(a_a/a_k)^q ≤ CN^{2q−1}. On Q_0 the product is ≥ cN^{2q−1}.
*(ii) ‖A_𝒮‖_{L^q(w)} ≥ cN².* Let f_0 = σ1_{Q_0}; ∫f_0^qw = σ(Q_0) ≤ 2. As ⟨f_0⟩_{Q_k} ≥ a_k, A_𝒮f_0 ≥ a_k on B_k, and ∫(A_𝒮f_0)^qw ≥ Σ_{k<N/2}a_k^qw(B_k) ≥ cN·N^{2q−1}.
*(iii) ‖T_j‖_{L^q(w)} ≤ CN for all j.* Let T = T_j, f = Fσ, ‖F‖^q = ∫|F|^qσ = ∫|f|^qw. Off B: ∫_{∁B}|Tf|^qw ≤ ∫|Tf|^qw° ≤ C[w°]_{A_q}^{q/(q−1)}∫|f|^qw° ≤ CN^q‖F‖^q by the A_2 theorem and extrapolation. Let x ∈ B_k.
– *f1_{Z_k}:* on Z_k w is a constant times v_k, and ‖T‖_{L^q(v_k)} ≤ Cδ^{−1/q} = CN by Lemma S (after scaling). So ∫_{B_k}|T(f1_{Z_k})|^qw ≤ CN^q∫_{Z_k}|f|^qw.
– *f1_{Q_0∖Z_k}:* if y ∈ Z_j, j < k, then |x−y| ≥ c16^{−j}, |K(x−y)| ≤ Ca_j. If y ∈ Z_j, k < j < N, or y ∈ Q_N (j = N), then |x−y| ≈ 16^{−k} and |y−x_0| ≤ C16^{−j}; so the direction of x−y differs from e_n by at most C(t+16^{−(j−k)}), t = 16^kdist(x,x_0+ℝe_n), and Ω(e_n) = 0 gives |K(x−y)| ≤ Ca_k(t+16^{−(j−k)}).
With ν_j = ∫_{Z_j}|F|σ (j < N), ν_N = ∫_{Q_N}|F|σ, m = ∫_{Q_0}|F|σ ≤ 2‖F‖, and a_j/a_k ≤ 16^{−(k−j)} for j < k,
 |T(f1_{Q_0∖Z_k})(x)| ≤ Ca_k(tm+Σ_{j≠k}16^{−|j−k|}ν_j). (6.3)
Since q > 1, ∫_{B_k}t^qw ≤ C(a_k/N)^{1−q}|Q_k| = CN^{q−1}a_k^{−q} (because ∫_0^1ρ^q(δ+ρ)^{−n}ρ^{n−2}dρ ≤ C). So the first term contributes to ∫_B|·|^qw at most CΣ_{k<N/2}N^{q−1}m^q ≤ CN^q‖F‖^q. The second one contributes at most
 CN^{2q−1}Σ_{k<N/2}(Σ_{j≠k}16^{−|j−k|}ν_j)^q ≤ CN^{2q−1}(Σ_{j<N}ν_j^q+4^{−N}ν_N^q) ≤ CN^{2q−1}(N^{1−q}+4^{−N})‖F‖^q ≤ CN^q‖F‖^q,
because ν_j^q ≤ σ(Z_j)^{q−1}∫_{Z_j}|F|^qσ ≤ N^{1−q}∫_{Z_j}|F|^qσ for j < N, and N−k > N/2.
– *f1_{∁Q_0}:* here σ = 1/N, |Tf(x)| ≤ CN^{−1}∫|F|(1+|y|)^{−n}dy ≤ CN^{−1}(N‖F‖^q)^{1/q}, and w(B) ≤ CN^{2q−1}. The contribution is ≤ CN^{1−q}N^{2q−1}‖F‖^q = CN^q‖F‖^q.
By (i)–(iii) ‖A_𝒮‖ ≥ cN² ≥ cN_q(w)² and ‖A_𝒮‖ ≥ cN·N_q(w) ≥ c[w]_{A_q}^{1/(2q−1)}N_q(w). ∎ Test 4 in Section 7 agrees.

**A5 (real-analytic kernels with (J)).** *Let n ≥ 2, let the Ω_j be real-analytic and let (J) hold. Then for all p, w ∈ A_p and Λ-Carleson 𝒮:* ‖A_𝒮‖_{L^p(w)} ≤ CN_p(w)² *and* ‖A_𝒮‖_{L^p(w)} ≤ C[w]_{A_p}^{μ_p}N_p(w). *By A4 both exponents are best possible if (E) fails.*
With Theorems 1, 2 this gives the complete answer for real-analytic kernels with (J): the exponents are 3/2 and λ_p if (E) holds, 2 and μ_p if (E) fails. So item 1 of Section 6 of the file is settled for such kernels: for p = 2 the power of [w] is 1/3 (the file has the interval [1/4, 3/8]), for instance for its example Ω_1 = x_1³, Ω_2 = x_1²x_2.
Altogether the loss for p = 2 is [w]^{1/4}, [w]^{1/3} or [w]^{1/2}.

**Lemma C′.** *Let n ≥ 2, Ω_j real-analytic, (J). For K_0 ≥ 1, ϱ > 0, ε_0 > 0 there are ε ∈ (0,ε_0), c_3 > 0 such that the following holds with γ = 2^{−s}, ε³/2 < γ ≤ ε³, θ = εγⁿ. Let 3R ⊂ P, ℓ = ℓ(P) ≤ 18ℓ(R), f, g ≥ 0 integrable with bounded support, a = ⟨f⟩_R > 0, b = ⟨g⟩_R > 0, ∫_{2^kP}f ≤ K_02^{k/2}a|2^kP| and ∫_{2^kP}g ≤ K_02^{k/2}b|2^kP|, k ≥ 0. Suppose that
R is of type 2, that is, there are no q, q′ ∈ 𝒢(P) with centres x_q, x_{q′} such that ∫_qg ≥ θb|R|, ∫_{q′}f ≥ θa|R|, |x_q−x_{q′}| ≥ εℓ and max_j|Ω_j((x_q−x_{q′})/|x_q−x_{q′}|)| ≥ ε. Then the set of all y ∈ 2R with max_j|T_jf(y)| < c_3a or max_j|T_j^tg(y)| < c_3b has measure ≤ ϱ|P|.*
Proof. *Compactness.* Let P = [0,1]ⁿ, a = b = 1, and suppose the lemma is false. As in Lemma C there are data with ε_i → 0, c_3 = 1/i, R_i → R, f_idy → μ and g_idy → ν weakly∗ on P, μ(R), ν(R) > 0, V_{i,j} → V_j real-analytic in int P (K_j is real-analytic off 0), κ_i ∈ ℂ^M, and we may assume that the exceptional sets E_i = {y ∈ 2R_i: max_j|T_jf_i(y)| < 1/i} have measure ≥ ϱ/2
(the case of g is the same with K_j(−x) in place of K_j). Let x ∈ supp ν, y ∈ supp μ, x ≠ y. Small balls around x and y have masses ≥ c > 0 for large i, so they meet cubes q, q′ with masses ≥ cγ_iⁿ ≥ θ_i|R_i|. As R_i is of type 2, in the limit Ω_j((x−y)/|x−y|) = 0 for all j. Let 𝒵 ⊂ S^{n−1} be the set of the common zeros and fix x_0 ∈ supp ν∩R. Then supp μ ⊂ Y := {x_0}∪{x_0−ru: r > 0, u ∈ 𝒵}, a set of measure 0.
On a compact J ⊂ int P∖supp μ, T_jf_i−κ_{i,j} → T_jμ+V_j in measure: the mass of f_i near J tends to 0, and its contribution tends to 0 in measure by the weak type (1,1); the other contributions converge uniformly. So κ_i stays bounded (otherwise max_j|T_jf_i| → ∞ in measure on J), we may assume κ_i → κ, and all U_j = T_jμ+V_j+κ_j vanish on a subset of int P∖supp μ of positive measure, hence
identically on a component G of int P∖supp μ.
*Geometry.* By Łojasiewicz's theorem 𝒵 has a finite stratification into real-analytic manifolds such that the closure of a stratum consists of the stratum and of strata of smaller dimension. The cones over the strata and the vertex give such a stratification of Y, with dimensions ≤ n−1. As int P is connected and supp μ∩int P ≠ ∅, ∂G∩int P is not empty, and it is contained in supp μ. Let h be the largest dimension of a stratum that
meets ∂G∩int P, y_1 a point of ∂G∩int P in such a stratum Y_1, dim Y_1 = h, D a small ball around y_1. The other strata that meet D have dimension > h, so ∂G∩D ⊂ Y_1. If h = n−1, then D∖Y_1 has two components, G contains at least one of them, D^+, and supp μ∩D ⊂ Y_1. If h ≤ n−2, then D∖Y_1 is connected, so it is contained in G, and again supp μ∩D ⊂ Y_1.
In both cases all T_jμ = −V_j−κ_j are bounded on D^+ (on D∖Y_1), if D is small.
*Local analysis at y_1.* Let W_z be the normal space of Y_1 at z, dim W_z = n−h ≥ 1, and k_j^z(ω) = ∫_{T_zY_1}K_j(ω+ζ)dζ for ω ∈ W_z∖0 (k_j = K_j if h = 0). The restriction of m_j to W_z is the multiplier of the convolution operator on W_z whose kernel is k_j^z off 0. If all k_j^z vanished identically, all m_j would be constant on W_z∖0, against (J). So there are j and a unit vector
ω_0 ∈ W_{y_1} with k_j^{y_1}(ω_0) ≠ 0; if h = n−1 we can take the normal that points to D^+, because k_j(−ω) = −k_j(ω) for dim W = 1. Extend ω_0 to a smooth field ω_z of unit normals on Y_1 near y_1, and let φ ≥ 0 be a smooth function on Y_1 with small support near y_1, φ(y_1) > 0. For small s > 0
 C ≥ |∫_{Y_1}φ(y)T_jμ(y+sω_y)dS(y)| = |∫Ψ_sdμ|, Ψ_s(z) = ∫_{Y_1}φ(y)K_j(y+sω_y−z)dS(y).
Off D, Ψ_s is bounded on supp μ. For z ∈ supp μ∩D ⊂ Y_1 put y = z+ζ+O(|ζ|²), ζ ∈ T_zY_1. The error in the argument of K_j is O(|ζ|²+s|ζ|), so Ψ_s(z) = s^{h−n}(φ(z)k_j^z(ω_z)+O(s log(1/s))+O(s^{n−h})), uniformly. Hence ∫φ(z)k_j^z(ω_z)dμ(z) = 0. If the support of φ is small, k_j^z(ω_z) is close to k_j^{y_1}(ω_0) ≠ 0 on it, so ∫φdμ = 0, against y_1 ∈ supp μ. ∎

*Proof of A5.* (ND) holds, because Ω_j(u)Ω_j(−u) ≠ 0 for almost all u if Ω_j ≢ 0; so N ≥ c and Lemma 6 can be used. The proof of A3 is repeated with Lemma C′. For type 1 (q, q′ as in Lemma C′ exist for f = σ′ and g) and for an index j with |Ω_j| ≥ ε at the direction x_q−x_{q′}, K_j varies on q×q′ by at most Cγℓ|x_q−x_{q′}|^{−n−1} ≤ Cε²|x_q−x_{q′}|^{−n}, which is less than half of its modulus if ε_0 is small. So
|T_j(σ′1_{q′(R)})| ≥ ca_R on q(R), and one sums over j. For type 2, F(R) is 2R without the exceptional set of Lemma C′ and without the cubes P_{R′} ⊊ P_R; on F(R) Σ_j|T_jσ′| ≥ c_3a_R, Σ_j|T_j^tg| ≥ c_3b_R, and ∫|T_jσ′||T_k^tg|dx ≤ N²σ(Q)^{1/p}. This is the first inequality. For the second one let p ≥ 2. Lemma 10 needs only (J) and N ≥ c, so by Lemma 3, as in 2.11,
‖A_𝒮‖/N ≤ C min(N, ([w]_{A_p}/N)^{1/p}) ≤ C[w]_{A_p}^{1/(p+1)}. For p ≤ 2 by duality: (p′−1)/(p′+1) = 1/(2p−1). ∎

*Remarks.* 1. In Lemma C′ (J) is used only for the normal spaces of the strata. So ‖A_𝒮‖_{L^p(w)} ≤ CN_p(w)² holds for all real-analytic families with the weaker property
(R) *for every stratum and each of its points z some m_j is not constant on W_z∖0.* One Riesz transform has (R): the strata of its cone {x_1 = 0} are the vertex and {x_1 = 0}∖0, with W = ℝe_1 and m(e_1) ≠ m(−e_1). So A5 contains A3; I keep the proof of A3 because it is shorter.
2. (R) fails, for instance, for even kernels with zeros, such as Ω = x_1x_2 for n = 2: T of the arclength on a line {x_1 = const} vanishes off the line. For such operators the power of the norm is between 2 and 3 (p = 2) as far as I know. (I expect 2 for n = 2: if all T_jσ′ vanish near R in the limit, then σ has a smooth density on a line there, and the averages of σ grow or decay geometrically along chains. I have no proof.) Also open: the bounds of A5 for kernels that are only smooth.

## 7. Numerical tests (own programs, not used in the proofs)

*Test 1, `example_2b.py`, output `example_2b.txt`: the weight of 3.5 in dimension 1* (H without the factor 1/π; exact zeros ζ_I by bisection; exact cell averages; power iteration, so ‖H‖ for q = 2 is the norm of the discretized operator and for q ≠ 2 a lower bound).

| q = 2, N = | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| [u]/κ | 8.46 | 10.02 | 10.76 | 11.15 | 11.41 | 11.59 | 11.72 |
| ‖H‖/N | 11.12 | 10.35 | 9.97 | 9.75 | 9.62 | 9.53 | 9.44 |
| sup_r‖β_r‖/N | 3.91 | 3.75 | 3.76 | 3.90 | 3.90 | 3.90 | 3.90 |
| ‖A_𝒮‖/N^{3/2} ≥ | 1.82 | 1.53 | 1.43 | 1.38 | 1.35 | 1.33 | 1.31 |

For w(x) = u(x_1) in dimension 2: π‖R_1‖/N = 11.06, …, 9.59 and π‖R_2‖/N = 4.63, …, 3.16 for N = 1, …, 5. For q = 1.5 (N ≤ 6): [u]/κ from 6.74 to 6.45, ‖H‖/N from 12.3 to 10.5, ‖A_𝒮‖/N^{3/2} ≥ 2.18, …, 1.48. For q = 1.2 (N ≤ 6): [u]/κ from 8.07 to 6.87, ‖H‖/N from 23.2 to 19.6, ‖A_𝒮‖/N^{3/2} ≥ 3.42, …, 2.31. The distance of ζ_I to the
children is ≥ 0.208|I| (the file proves ≥ |I|/8). All ratios are bounded as claimed. The program of the constructor uses max(r,η) instead of max(r,η/2); the tables agree within the expected difference.

*Test 2, `two_half_lines.py`: Theorem 4(b), n = 2, R_1 without the factor 1/(2π).*

| δ | 0.1 | 0.05 | 0.025 | 0.0125 | 0.00625 | 0.003125 | 0.0015625 |
|---|---|---|---|---|---|---|---|
| N²δ | 28.23 | 26.66 | 25.53 | 24.76 | 24.27 | 24.01 | 23.77 |
| [w]/N² ≥ | 0.008 | 0.008 | 0.011 | 0.017 | 0.029 | 0.053 | 0.102 |

So N² ≈ 24/δ without a logarithm (as A2 says), and [w]/N² doubles when δ is halved: [w]_{A_2} ≤ C‖R_1‖² is false.

*Test 3, `one_variable.py`: (2a), n = 2, p = 2, w = |x_2|^{−1+ε}, ε = 0.4, 0.2, …, 0.0125.* ‖R_1‖ε^{1/2} = 0.669, 0.559, 0.505, 0.480, 0.476, 0.462; ‖A_𝒮‖ε ≥ 2.34, …, 2.05; ‖A_𝒮‖/‖R_1‖² ≥ 5.2, …, 9.6; ‖A_𝒮‖/([w]^{1/2}‖R_1‖) ≥ 4.4, …, 6.3. So both quotients stay bounded below, as (2a) says.

*Test 4, `example_chain.py`: the weight of A4 for n = 2, p = 2 and R_1 (without the factor 1/(2π)); ratio 8 instead of 16, δ = 1/(16N²).*

| N | 2 | 4 | 6 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|---|---|
| ‖R_1‖/N | 28.2 | 21.6 | 19.2 | 17.9 | 17.2 | 17.3 | 17.3 |
| [w]/N³ ≥ | 1.59 | 0.91 | 0.77 | 0.72 | 0.67 | 0.65 | 0.64 |
| ‖A_𝒮‖/N² | 0.89 | 0.65 | 0.59 | 0.56 | 0.54 | 0.52 | 0.52 |
| 10³‖A_𝒮‖/([w]^{1/3}‖R_1‖) | 27 | 31 | 33 | 35 | 36 | 35 | 35 |
| 10³‖A_𝒮‖/([w]^{1/4}‖R_1‖) | 34 | 43 | 51 | 57 | 64 | 67 | 71 |

So ‖R_1‖ ≈ N, [w] ≈ N³, ‖A_𝒮‖ ≈ N², as A4 says; the quotient with [w]^{1/4} grows.

## 8. Literature and novelty

*Read:* the sources in Section 3; the sheet N028; the openness file of the A_2 weights (block P103-Q1); the earlier paper and records of N028. *Searched (22 December 2026, 05:30 and 06:27 PT):* web searches for lower bounds of the norm of one operator by the A_2 characteristic, one Riesz transform on one weight, sparse operators against the Hilbert transform on one weight, converse of
sparse domination, necessity of A_p; abstracts of the results. *Found, related, not containing the claims:* arXiv:2611.22097 (Cen; weights v(x_1), H and R_1, logarithmic lower bounds), arXiv:2608.22988 (bounds for *all* weights with control by the characteristic imply sparse form bounds; its author has announced an error in Theorem 1.6), arXiv:2603.08446 (Conde Alonso, Lorist, Rey), arXiv:2609.33560 (Bu, Yang, Yuan; the largest norm over all matrix weights with a given characteristic, for non-degenerate operators),
Lacey–Sawyer–Uriarte-Tuero and Reguera–Scurry (idea of the example, credited), Fujii 1977/78 (A_∞ constant by all Riesz transforms, credited). Petermichl's, Buckley's and Hytönen's theorems bound N from above by [w]; the claims here go in the other direction.

*Novelty verdict* (claims of the file). New as far as I can tell: Theorem 1 (a), (c); Theorem 2; Corollary 3 (a)–(c); Theorem 4 (b), (c); Theorem 5; Lemma 7; Lemmas 8–10 for general families with (J). Known: Theorem 1 (b) for one operator (F2), Lemma 3, Theorem 4(a), Corollary 3(d) (F1), for all Riesz transforms essentially the linear bound of the A_∞ constant (Fujii).
For A1–A5 I found nothing in the literature either; A1 is a combination of [Nie] with the new bounds.
*Does it answer what the sheet lists as open?* Yes for "one operator other than H on one weight, for instance one Riesz transform for n ≥ 2" (homogeneous smooth kernels; exponent of [w] settled for all p; power of the norm for R_1 settled up to one logarithm in the file, completely with A3) and for "Theorem t:H for p ≠ 2". With A4, A5 the case "(J) without (E)" is settled too for real-analytic kernels. The theorem on martingale transforms for p ≠ 2 stays open, as the file says.
The result is not trivial: the exponent for one Riesz transform is different from the one for H.

## 9. Accepted wording for the sheet

The text in Section 10 of the audited file is accepted with the following changes. *Version I* contains only the claims of the file. *Version II* also uses A1–A5; I recommend it, after a second check of A1–A5.

**Both versions.**
1. In the paragraph after the theorem: "… belongs to (b), by the Borsuk–Ulam theorem \cite[Corollary~4]{Jan77}."
2. "What remains open": delete the first bullet as far as it concerns one operator other than H, and "t:H for p ≠ 2"; keep the theorem on martingale transforms for p ≠ 2. New bullets in Version I: the power of [w] for families with (J) and a common zero of the Ω_j (between 1/4 and 3/8 for p = 2); the logarithm for one Riesz transform; the power of the norm for other operators with
zeros of Ω (between 2 and 3 for p = 2). In Version II only: common zeros and kernels that are not real-analytic, or without the H¹ condition, such as x_1x_2|x|^{−4} in the plane (the power of the norm is between 2 and 3 for p = 2).
3. Not to be written: that Theorem A of [Nie] is false; that the problem is solved (the status stays partial); that the results hold for all Calderón–Zygmund kernels (the kernels are homogeneous and smooth).

**Version I**, credit paragraph:

```latex
\noindent\emph{Credit.} The $H^1$ condition is due to Janson \cite{Jan77} and Uchiyama \cite{Uch82}; Janson also proved that at least $n$ real multipliers are needed. The bound of the $A_\infty$ constant by all Riesz transforms is essentially due to Fujii \cite{Fu78}.
For one operator whose $\Omega$ has no zeros the first bound in (b) is contained in \cite[Theorem~A]{Nie}, where $\|\mathcal A_{\mathcal S}\|_{X\to X}\le C\|T\|_{X\to X}^2$ is stated for every order-continuous Banach function space $X$ with the Fatou property and every non-degenerate linear $T$;
Theorem~\ref{t:dich}(a) improves the power for $X=L^p(w)$. The proof in the arXiv version of 15 September 2025 uses $[w]_{A_2}\le C\|T\|^2_{L^2(w)}$. This is true if $\Omega$ has no zeros. By Proposition~\ref{p:four}(a) it fails for one Riesz transform, $n\ge2$; so for such operators the proof of the quantitative
part is incomplete. The equivalences proved there are not affected. For one Riesz transform and $X=L^p(w)$ Proposition~\ref{p:four}(b) gives the bound up to a logarithm. The other parts of Theorem~\ref{t:dich} and Proposition~\ref{p:four}, except the first sentence of (a), are new as far as we can tell.
```

**Version II**, proposition, ideas and credit paragraph (Theorem t:dich as in the file, (a) without common zeros):

```latex
\begin{proposition}[common zeros of the kernels]\label{p:four}
Let $n\ge2$, and let $T_1,\dots,T_M$ and $N_p(w)$ be as in Theorem~\ref{t:dich}, but suppose that all $\Omega_j$ vanish at one unit vector $u$, and that $\Omega_j(u_0)\Omega_k(-u_0)\ne0$ for some $u_0,j,k$. Put $\mu_p=\frac1{p+1}$ for $p\ge2$ and $\mu_p=\frac1{2p-1}$ for $p\le2$.

$($a$)$ $[w]_{A_2}\le C\,N_2(w)^4$, and there are $w_i$ with $N_2(w_i)\to\infty$ and $[w_i]_{A_2}\ge c\,N_2(w_i)^4$.

$($b$)$ For every $p$ there are $w_i\in A_p$ with $[w_i]_{A_p}\to\infty$ and $C_n$-Carleson families $\mathcal S_i$ with $\|\mathcal A_{\mathcal S_i}\|_{L^p(w_i)}\ge c\,N_p(w_i)^2$ and $\|\mathcal A_{\mathcal S_i}\|_{L^p(w_i)}\ge c\,[w_i]_{A_p}^{\mu_p}N_p(w_i)$.

$($c$)$ If the $\Omega_j$ are real-analytic and $1,T_1,\dots,T_M$ characterize $H^1(\R^n)$, then $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\,N_p(w)^2$ and $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C\,[w]_{A_p}^{\mu_p}N_p(w)$ for all $w\in A_p$ and all $\Lambda$-Carleson families $\mathcal S$.

$($d$)$ For one Riesz transform $R$, $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C(n,p,\Lambda)\,\|R\|_{L^p(w)}^2$ for all $1<p<\infty$, $w\in A_p$ and all $\Lambda$-Carleson families $\mathcal S$, and the exponent $2$ cannot be lowered.
\end{proposition}

\noindent So for $p=2$ and real-analytic kernels there are three cases: the loss is $[w]_{A_2}^{1/4}$ if $1,T_1,\dots,T_M$ characterize $H^1$ and the $\Omega_j$ have no common zero, $[w]_{A_2}^{1/3}$ if they characterize $H^1$ and have a common zero (for example $n=2$, $\Omega_1=x_1^3$, $\Omega_2=x_1^2x_2$), and $[w]_{A_2}^{1/2}$ if they do not
characterize $H^1$.

\noindent\emph{Ideas.} For (c) and (d) one has to bound $\sum_P\langle\sigma\mathbf 1_Q\rangle_P\langle g\rangle_P|P|$, by duality. If two parts of $P$ that carry a part of the masses of $\sigma\mathbf 1_Q$ and of $g$ see each other through one of the kernels, Step~1 applies. Otherwise a compactness argument and the identity theorem show that
$\max_j|T_j(\sigma\mathbf 1_Q)|\ge c\langle\sigma\mathbf 1_Q\rangle_P$ and $\max_j|T_j^tg|\ge c\langle g\rangle_P$ on a common part $F(P)$ of $P$, and the sets $F(P)$ can be chosen disjoint. So the sum over these cubes is at most $C\sum_{j,k}\int|T_j(\sigma\mathbf 1_Q)|\,|T_k^tg|\,dx\le C\,N_p(w)^2\sigma(Q)^{1/p}\|g\|_{L^{p'}(\sigma)}$.
Cubes with much larger averages around them are absorbed by a lemma of Lerner \cite{Ler13b}. For (b) one adds to a power weight, for which $\sigma$ has a large mass near $0$, large masses of $w$ at the points $16^{-k}u$; the operators do not see them from $0$, because $\Omega_j(u)=0$.

\noindent\emph{Credit.} The $H^1$ condition is due to Janson \cite{Jan77} and Uchiyama \cite{Uch82}; Janson also proved that at least $n$ real multipliers are needed. The bound of the $A_\infty$ constant by all Riesz transforms is essentially due to Fujii \cite{Fu78}.
Nieraeth \cite[Theorem~A]{Nie} states $\|\mathcal A_{\mathcal S}\|_{X\to X}\le C\|T\|_{X\to X}^2$ for every order-continuous Banach function space $X$ with the Fatou property and every non-degenerate linear $T$. The proof in the arXiv version of 15 September 2025 uses $[w]_{A_2}\le C\|T\|^2_{L^2(w)}$. This is true if $\Omega$ has no zeros,
so in this case the first bound in (b) of Theorem~\ref{t:dich} for one operator is contained in his theorem. By Proposition~\ref{p:four}(a) it fails for one Riesz transform, $n\ge2$; for that operator his bound follows from Proposition~\ref{p:four}(d) and \cite[Theorem~3.26]{Nie}. In the same way
Theorem~\ref{t:dich}(a) gives the power $3/2$ for all these spaces $X$, for instance $\|\mathcal A_{\mathcal S}\|_{X\to X}\le C\|H\|_{X\to X}^{3/2}$ for $n=1$. The other parts of Theorem~\ref{t:dich} and Proposition~\ref{p:four}, except the first inequality of (a), are new as far as we can tell.
```

Status of N028: partial, unchanged. The note "Later work" in the finished paper `paper/sparse-information-loss` and the sentence on open cases there become outdated; to be listed, not edited.

## 10. For the second check of A1–A5

Points to attack first.
1. A3, bad cubes for g: the absorption is done in L^{p′}(σ) with the same number 𝔸; the constant C_1 must not depend on K_0; the decomposition depends on g, the bounds do not.
2. Lemma C: the numbers κ_i (far masses) are not bounded a priori; the limit of the sets E_i; the identity theorem on P^±; the covering argument at the end, which needs μ ≥ 0 and dim H = n−1.
3. A3, type 1: q(R), q′(R) lie in P_R and not in R; principal cubes, h and packing for the family {P_R} and the measure σ1_Q.
4. A4 (iii): both sums over k are at the critical size N^q; the decay in |j−k| for j > k comes from Ω_j(u) = 0; δ = N^{−q}.
5. Lemma C′: the choice of y_1 in a stratum of the largest dimension; the kernels k_j^z and the use of (J); the asymptotics of Ψ_s.
6. A1: the form of [Nie, Theorem 3.26] (weights are written as ‖fv‖_2) and the use of Grothendieck's theorem for each T_j.
7. Lemma S: the row and column sums of the matrix, for q ≠ 2.
