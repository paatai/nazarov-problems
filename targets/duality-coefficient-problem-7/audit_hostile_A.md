Curated by Paata Ivanisvili

# Hostile audit of targets/duality-coefficient-problem-7 (N141, N142), constructor A, claims A to H

Start time: Tue Dec 29 10:30:31 PM PST 2026
End time: Tue Dec 29 11:08:34 PM PST 2026

Files audited: constructor_A.md (md5 5a9fcc44ad8df4e2a42083e38f117bbb, checked), constructor_A_part2.md (md5 ffb67160805682d4187ac4a7b61a8d57, checked), blind_statements_A.md (md5 c8cb6ffcd75a436cd4d81fadc55f58f6), MAIN_READY.txt. Commit 2a1b7ae2. Files n141_A7_blind* not opened.

## Verdict

**No gap and no false claim was found. All statements A to H are proved; H1(b), H2(b) need one added sentence for finite systems (issue 7). The accompanying text (status line, Sections 5, 6, 8) needs corrections (issues 1 to 6, 8).**

| claim | verdict | remark |
|---|---|---|
| A | VALID | bound 484·1024·β_+²c^{-4}: only the ONE-SIDED randomized constant β_+ ≤ β of span{x_1,…,x_m} in X* enters (for L(K): of h_K modulo its null space); real and complex scalars; infinite J through D; shifts z_j included |
| B | VALID | first power of ln(em), all coordinates for L(K); absolute constant about 3·10^{11}; no conflict with an audited lower bound; comparison with older bounds wrong in two places (issues 2, 3) |
| C | VALID | κ is the constant of Z (= that of the norm of K) |
| D | VALID | elementary; completeness of X is used |
| E | VALID | finite systems; θ < 1 is essential |
| F | VALID | infinite sequences; finite systems: issue 7 |
| G | VALID | real scalars, z_j = 0, as stated; exponents 15 and −6 are right; credit: issue 5 |
| H1 | (a) VALID, (b) VALID WITH FIXES | issue 7, one sentence |
| H2 | (a) VALID, (b) VALID WITH FIXES | issue 7, the same sentence |
| H3 | VALID | H^∞ over C with complex shifts is covered |
| part 2: Theorem H, Prop. H', Lemma I, Prop. J | VALID | Section 4 there is heuristic and marked so |
| Sections 5, 6, 8 of the report (texts for the sheets) | TO BE FIXED | one false sentence (issue 6), credits (1, 4, 5), comparison (2, 3) |

## Numbered issues with replacement text

None is fatal; the statements A to H are not changed. Marks: [F] to be fixed, [C] cosmetic.

**1 [F, credit].** Section 6, "NEW AS FAR AS WE CAN TELL. Lemma 1 (the condition (D), ..., for all weights); its combination with the walk on signs;". Replace by: "*Already in this repository:* Lemma 1 with the same constant c²/32, for real and complex scalars, with another proof: targets/large-spaces-3/blind_reconstruction_A.md, Section 10.1 (22 December 2026; second reading: audit_hostile_A.md, Section 11, in that folder). Related results, for hypotheses on all families of a space: Talagrand (Cotype and (q,1)-summing norm in a Banach space, Invent. Math. 110 (1992), 545–556) passes from the best signs to random signs for q > 2; Junge (arXiv:math/9312206, Theorem 1) does it, also for q = 2, for families with an upper 2-estimate and norms bounded below. *NEW AS FAR AS WE CAN TELL.* The combination of Lemma 1 with the walk on signs;". In item (xiii) of Section 8 add after "Random signs": "(third pass)".

**2 [F].** Header (Status), "For all bodies the bound in FD-Q3 is improved from a power of ln m that depends on c to the first power (Theorem B)." Replace by: "For all bodies L(K) ≤ Cd(K)^{-6}ln(em) (Theorem B). This improves the bound of the sheet, whose exponent is greater than 1+2log_2(1/d(K)). For d(K) ≥ 1−ε, ε ≤ ε_0, the exponent C√ε of Theorem 8(b) in paper/coefficient-problem-banach is better." The same sentence belongs into Section 5, item 3, and into item (xvii) of Section 8.

**3 [F].** Section 5, item 3, "For fixed V the exceptional-mass statement (c) of the sheet is improved in the same way." Replace by: "For fixed c and V → 0 the bounds 9c^{-3}V^{-1/2} and C(c,γ)(ln(e/V))^{γ/2} in statement (c) of the sheet are improved to Cc^{-6}ln(e/V); for fixed V and c → 0 the bound 9c^{-3}V^{-1/2} is better."

**4 [F, credit].** Section 6, "and no logarithmic bound with an absolute exponent was found." Replace by: "was found. In a special case the first power of the logarithm was known: for flat weights n^{-1/2} and unit vectors with biorthogonal functionals of norm 1 in a space of cotype 2 see W. B. Johnson's answer to MathOverflow question 22587 (addition of 2 May 2010; quoted on the sheet of N141)."

**5 [F, credit].** Section 6, "Known, with credit": add "F. Lust-Piquard (J. Funct. Anal. 149 (1997), Theorem 5) proved the statement of Theorem G for a von Neumann algebra with a finite trace τ, if Bessel's inequality holds in L²(τ) and τ(|A_j|) ≥ β; her proof starts with self-adjoint A_j and signs ±1, so it contains the real case. New in Theorem G: no trace is needed, and only the upper 2-estimate in the dual norm is used."

**6 [F; false as written].** Section 8, "By (xiv) a counterexample to FD-Q3 needs bodies for which no norm between the dual norm and the ℓ²-norm has uniform martingale constants." The ℓ²-norm itself is such a norm, with the constants 1. Replace by: "By (xiv) a counterexample to FD-Q3 needs bodies K_m such that for all A and all θ < 1 the constants in the two martingale inequalities of (xiv) tend to infinity for all seminorms N_m with h_{K_m} ≤ N_m ≤ A h_{K_m}^{1−θ}|·|^θ." In the Status line replace "all spaces for which some norm between the dual norm and the ℓ²-norm has one of two martingale properties (Theorems E, F, ...)" by "all finite systems for which some seminorm N with ‖·‖ ≤ N ≤ A‖·‖^{1−θ}|·|^θ, θ < 1, has one of two martingale properties (Theorem E), and infinite systems if X can be approximated as in Theorem F (...)". In MAIN_READY.txt add "0 <= theta < 1".

**7 [F; H1(b), H2(b)].** Theorem F is stated and proved for an infinite sequence, but Corollaries 1(b), 2(b) use it for finite systems, too. Add at the end of the proof of Theorem F: "*Finite systems.* The theorem holds, with the same bounds, for a finite system x_1,…,x_m if there are V_m, T_m and N = N_{m,m} as above. Drop the indices with a_j = 0 and enlarge the other a_j, so that Σa_j² = 1. Let u_j = T_m*x_j and A_j = a_j. By (B) ‖Σy_ju_j‖ ≤ |y|, so Lemma 2 applies with V = V_m. If no v ∈ V_m with ‖v‖ ≤ Λ solves the problem, then (F1), (W1), (W2) give E N(W)² ≤ 121A²(4Λ)^θ, and as in 4.3 E N((a_jξ_j)_j)² ≥ b²c_0²Λ/4 in case (a), γE Σn_ja_j²N(e_j)² ≥ ¾γb²c²Λ in case (b). With (W3): Λ^{1−θ} ≤ 484A²β_+²b^{-2}c_0^{-2}, respectively Λ^{1−θ} ≤ 162A²γ^{-1}b^{-2}c^{-2}; F = T_mv."

**8 [F].** Section 8, item (xiv), last sentence ("For infinite systems the same holds if $X$ can be approximated by finite-dimensional spaces with these properties.") is not a statement that can be checked. Replace by:

```latex
For infinite systems the same holds if there is $b>0$ and for every $k$ there are a finite-dimensional normed
space $V_k$ and a linear operator $T_k:V_k\to X$ with $\|T_k\|\le1$ and $\|T_k^*x\|\ge b\|x\|$ for $x\in\mathrm{span}\{x_1,\dots,x_k\}$,
such that for all $k,M$ the functionals $T_k^*x_1,\dots,T_k^*x_M$ have a seminorm $N_{k,M}$ of this kind on $\R^M$,
with $A,\beta,\theta$ independent of $k$ and $M$; the bound then depends also on $b$.
```

**9 [C].** Section 4.8, Example, "N below is the norm of L^p/H^p_0": replace by "N below is equivalent to the norm of L^p/H^p_0, p = 4/3". Section 2, Corollary 3, "(X = H^∞ is an example.)": replace by "(X = H^∞ with complex scalars is an example.)"

**10 [C].** Section 8, item (xiii): the proof in 4.1 is for real scalars. Add "(real or complex scalars, real y_j)" and for complex scalars the reference of issue 1; 4.15 alone gives only the constant (2c/π)²/32.

**11 [C].** Section 4.0, "(D) of the sheet with constant c gives (D_{c'}) for every c' < c": it gives (D_c) itself, because sup_{‖f‖≤1}Σb_j|x_j(f)| is continuous in b in the ℓ²-norm by (B).

**12 [C].** Notation: C_0 denotes the isomorphism constant (4.6, 4.7, 4.9), a constant of Lemma 8 and two different choices in 4.13, 4.14; K denotes a body and in 4.7, 4.9 a number. Harmless, but a paper should separate them.

**13 [C].** Section 6, references: [BCL] has the pages 463–482, not 463–494 (the sheet has the right pages).

## The points that decide the validity (own derivations)

**P1 (A, E).** Suppose no F with ‖F‖ ≤ Λ solves all inequalities. For each sign vector τ the separation theorem gives b^τ ≥ 0, Σa_jb^τ_j = 1, ‖Στ_jb^τ_jx_j‖ < q(τ)/Λ. Flip τ_j at the rate b^τ_j/a_j. The signed vector S has the drift −2τb^τ, which is small in the dual norm; so W = S − S(0) + 2∫τb^τ stays bounded (≤ 11) in the dual norm up to a time ≥ ¾Λ in the mean, while the expected quadratic variation Σa_j²n_j is ≥ ¾Λ. Multiply the martingale differences by independent signs: this costs β_+² and destroys the drift, and what is left, given the walk, is 2Σa_jξ_jx_j with independent symmetric ξ_j, E|ξ_j| ≥ (n_j/3)^{1/2}. Now (D) must be used for typical signs, not for the best ones; this is Lemma 1: apply (D) to random subsets of density δ = c²/8, where the main term c(δ/2)^{1/2} = c²/4 beats the mean part δ = c²/8. So c_0²·¾Λ/3 ≤ ¼β_+²·121. The only place where a property of Z enters is the randomization.

**P2 (B).** Let u_i be the i-th quotient (z_i + x_i(F))/a_i along F(t) = E[f(g) | information up to t]; F(t) ∈ Λ_bK for free. Coordinate j is revealed at the rate θ_j²χ_j, χ_j > 0 only if |u_j| < 2. For φ (concave on [−2,2], convex with a small slope change outside) the drift of φ(u_i) is ≤ −χ_i/8 + (8M)^{-1}Σ_jτ_ij²χ_j. With weights λ = e_k + P^Tλ the sum Σλ_iφ(u_i) has the drift ≤ −χ_k/8 + Z/8 and lies in [0,10S_k]. So the expected remaining activity of k is ≤ 80S_k at every time, and it exceeds 162nS_k with probability ≤ 2^{-n} + ζ/S_k. The danger is ζ: the columns D_ij(t) must stay below their budget. Hypercontractivity gives relative errors e^{-p} for each column, and Σ_jS_jπ_j = Σ_{l≥1}(P^lS)_k ≤ S_k sums them without a factor m. The fixed point (Lemma 8) makes b_j² ≥ K_2a_j²S_j, so the total revealed variance is ≤ ε. The expected a²-mass of the lost coordinates is ≤ V/4. For V < min a_j² none is lost.

**P3 (G).** U is the conjugate of ψ∘f on the unit ball; a gain of U in the direction y_j follows from an upper bound for the second difference of ψ∘f at the maximiser a in one direction d with y_j(d) ≥ c/(2C_0). Two dangers: a ± td may leave the ball, and f'' is unbounded near ±1. (1) d = d_0 − e'd_0e' has no block on the spectral part |a| > 1−κ, so a Schur complement shows ‖a ± td‖ ≤ 1 + 8t²/κ: a second-order cost. (2) The integrand of the second difference is ⟨R_λdG_λξ, dG_λξ⟩. On eH the resolvent series converges with the ratio 1−κ; for the part ed_0e'G_λξ only the corner eR_λe ≤ 2/κ matters, and ∫‖G_λξ‖²dμ ≤ 1 + ψ(|f'(a)|) ≤ 1 + K by the Euler inequality ψ(f'(a)²) ≤ K². Both bounds are uniform in |λ| < 1.

## Step table

| step | what I checked | result |
|---|---|---|
| 4.0 reduction to span{x_j}* | isometry, lifting, (B), (D_c) for the quotient | OK (issue 11 cosmetic) |
| 4.1 Lemma 1 | moments of S, symmetrisation 2, contraction 2, large y_j, Gaussian constant 1/40.1 | OK; not new (issue 1) |
| 4.2 witness (A1) | compactness by reflexivity, strict separation, normalisation, shifts | OK |
| 4.2 walk, (W1), (W2) | drift, bracket 4A_j²n_j, E r(t) ≤ t by the starting signs, stopping | OK, 10.83 ≤ 11 |
| 4.2 (W3) | limit of partitions, Fatou, law of the signs given the walk | OK |
| 4.3 E(a), E(b) | powers of 11 and 4Λ, E\|ξ\| ≥ (n/3)^{1/2}, constants 484, 162, compactness | OK |
| 4.4 D, A for infinite J | Hahn–Banach, open mapping, weak* limit, reflexivity of UMD spaces | OK |
| 4.5 F | order of choices (F2), weights (F3), ΣA_j² ≤ 2, 250, 2000, 700, V independent of M | OK for infinite J; finite J: issue 7 |
| 4.6 Lemma 3, H1(a), H1(b) | extremal family, weak L¹ limit, tail integral 6s^{2/3}q^{1/3}, net 5/8 ≥ ½, UMD constants | OK; (b) issue 7 |
| 4.7 Lemma 4 | midpoint inequality, subgradient | OK |
| 4.7 Lemma 5 | separation, description of 𝓛, geometric and harmonic means, Hölder, (i)–(v); numerics | OK |
| 4.7 H2(a), H2(b) | Kakutani, Gaussian square function (π/2), norm of V_k, 11/17 ≥ ½, 2-convexity of V_k | OK; (b) issue 7 |
| 4.8 H3 | X as an annihilator, (P1), 5.43 ≤ 6, complex two-point inequality, weak* limit | OK (issue 9 cosmetic) |
| 4.9 (G0), Step 0 | integrals (closed form and quadrature), two states, K = 2C_0, normal extension | OK |
| 4.9 Steps 1–3 | operator convexity, attainment, Euler inequality, choice of d | OK |
| 4.9 Steps 4–6 | Schur complement, resolvent identity, corner bound, κ_0; 1.2·10⁵ random tests | OK |
| criterion quoted from the sheet | complete proof re-derived for infinite systems | OK |
| 4.10 Lemma 6 | minimax, partition of unity, continuity in L² | OK |
| 4.11 Lemma 7 | φ, sign of the drift, weights λ, 80 and 162, Doob for ζ; simulation | OK |
| 4.12 Lemma 8 | continuity at h_j = 0, contraction ⅛, 0.961 ≤ 1, Brouwer; computed fixed points | OK |
| 4.13 B | parameters, heat equation, Bessel, SDE, law of w̄, Nelson, (8), budgets, (10), size of Λ_b | OK |
| 4.13 infinite systems, L(K) | V/2, weights max(a_j,m^{-1/2}), V = 1/(4m) | OK |
| 4.14 C | τ_ij² ≤ W_ij, D = 162n, law of Y, K-convexity, two events; end-to-end run | OK |
| 4.15 complex scalars | 2/π, isometry x ↦ Re x, real span | OK |
| 5, 6, 8 | comparison, credits, sheet texts | issues 1–6, 8–10 |
| part 2 | Theorem H, H', Lemma I, Prop. J; steering run on 3000 trees | OK |

## Answers to the questions of the task

1. *Main construction.* It is a continuous-time walk on signs (A, E, F) and a diffusion with stopped coordinates (B, C); there is no iteration. Stopping times are bounded or the martingales are bounded; no integrability problem. A, E, F, G, H treat ALL coordinates; B, C lose a set of a²-mass ≤ V, which is empty for V < min a_j². Dependence on c: Lemma 1 gives c², so A has c^{-4}; Λ_b ~ c_1^{-3} gives c^{-6} in B.
2. *A.* One-sided randomized constant β_+(span{x_j}) in X* (for K: of h_K modulo its null space). Real scalars; complex scalars with c → 2c/π. Infinite J: superreflexivity and Proposition D.
3. *B.* See Step 8: no contradiction with an audited lower bound; better than the sheet's exponent γ/2, worse than Theorem 8(b) of the paper near d(K) = 1. The folders "-5" and "-6" do not exist in the repository.
4. *G.* No auxiliary norm N, no martingale and no Khintchine inequality is used: little Grothendieck inequality with two states and a convex functional. C_0^{15}c^{-6} is right. z_j = 0 only (for finite systems shifts come for free).
5. *H1 to H3.* H1(a), H2(a): finite J. H1(b), H2(b): all J with issue 7. H2 uses only ‖x_j‖ ≥ c, not (D). H3: P may be real or complex; H^∞ is a complex space, treated through y_j = Re x_j with the same c; there is no real version of H^∞ here.
6. *Literature.* Step 10: nothing known contains the claims; special cases are due to Lust-Piquard (G, finite trace) and Johnson (B, flat weights, biorthogonal system).

## Does it answer the questions of the sheets?

N141 and N142 as asked (every Banach space X) stay open, and the report says so; FD-Q3 stays open, too. Settled for finite and infinite systems: Z a UMD space; X = C(T;Y) with Y UMD; real scalars and Z in the dual of a C*-algebra (this is the "natural open case" named on the sheet of N141, the self-adjoint compact operators on ℓ²); 2-convex real Banach lattices; spaces given by projections of weak type (1,1). N142 has a positive answer for reflexive Z. For general bodies the loss is now at most the first power of ln m. Theorem H of part 2 shows that criterion E cannot settle FD-Q3.

**Novelty and credit.** As far as I can see A, B, C, E, F, G (without a trace), H1, H2 are new; Lemma 1 is not new in this repository; D is elementary; H3 is new in this generality, for H^∞ the result is that of N140.

*Not checked:* page and theorem numbers in the books [HNVW1], [LT79], [LT], [BCL] (the statements are standard); part 2, Section 4 (heuristic); LOG_A.md.

---

# Log of the audit (steps in the order in which they were done)

## Step 1. Lemma 1, Lemma 2 (sections 4.0 to 4.2): own derivation

**4.0 reduction.** (X/N)* = N^perp = span{x_j} isometrically, so X/N = E*; the quotient map sends the open ball onto the open ball; (B), (D_c) pass to X/N. OK.

**Lemma 1 (random signs from (D)).** Re-derived. With y >= 0, |y| = 1, delta = c^2/8, y_j^2 <= delta: ES = delta, ES^2 <= delta^2 + delta*sum y_j^4 <= 2 delta^2, so E S^{1/2} >= (ES)^{3/2}(ES^2)^{-1/2} >= (delta/2)^{1/2}. (D_c) is applied for every realisation b = (eta_j y_j). The mean part is <= delta by (B). Symmetrisation costs 2, the contraction t -> |t| costs 2 (LT Theorem 4.12 with F(x) = x), removal of eta_j costs 1: c*(c/4) <= c^2/8 + 4R, R >= c^2/32. The case y_j > delta^{1/2}: R >= y_j||x_j|| >= c^2/8^{1/2}. The Gaussian constant (2/pi)^{1/2}/32 = 1/40.1 > 1/41. VALID.

**Lemma 2 (walk).** Checked: (1) the set {(u_j(v)): ||v|| <= Lambda} is compact because V is reflexive; strict separation; y_j tau_j >= 0; y != 0, so sum a_j b_j > 0. (2) Drift of S_j is -2 tau_j b_j, so W = S - S(0) + D is a martingale; [W_j] = 4A_j^2 n_j (no continuous part). (3) q(tau) > 0 by (A1), so r increases; E r(t) <= t since tau_j(0) z_j = |z_j|. (4) P(sigma < Lambda) <= 1/4, so 3Lambda/4 <= E sigma <= Lambda; sigma is bounded, optional stopping is legitimate. (5) Norm: 2*2^{1/2} + 8 = 10.83 <= 11. (6) Fine partitions: finitely many jumps, D Lipschitz (finitely many states), E_eps N(..)^2 converges for each path, Fatou in the right direction. Both parts of (W3) follow with the factor 1/4. The signs eps_i in front of the jumps give, conditionally on the walk, independent sums xi_j of n_j signs. VALID. ALL coordinates are treated: the contradiction hypothesis is that no v solves all M inequalities; there is no exceptional set.

## Step 2. Theorems E, A, D, F (sections 4.3 to 4.5): own derivation

**E.** (E2): N(W)^2 <= A^2 * 121^{1-theta} |W|^{2 theta}, and E|W|^{2 theta} <= (E|W|^2)^theta <= (4 Lambda)^theta (theta <= 1). OK. (E3): E|xi_j| >= (n_j/3)^{1/2} by Hoelder with E xi^4 = 3n^2 - 2n; xi_j = eps_j|xi_j| in law, Jensen in |xi_j|, then Lemma 1 for the weights a_j E|xi_j|. OK. Chain: c_0^2 * (3/4)Lambda/3 <= (1/4) beta_+^2 * 121 A^2 (4 Lambda)^theta, i.e. Lambda^{1-theta} <= 484 A^2 beta_+^2 c_0^{-2}, c_0^{-2} = 1024 c^{-4}. (b): (3/4) gamma c^2 Lambda <= (121/4) A^2 (4 Lambda)^theta, constant 161.4 <= 162. OK. (D) enters (a) only through Lemma 1 (the witness uses only insolvability); in (b) only ||x_j|| >= c is used. The lift from X_0 to X costs a factor < 1 + delta. VALID.
**A, finite J.** N = dual norm, theta = 0, A = 1: bound 484*1024*beta_+^2 c^{-4}. The constant is the ONE-SIDED randomised constant beta_+ <= beta of span{x_1..x_m}; for L(K) it is the constant of h_K modulo its null space. beta_2(E*) = beta_2(E) (duality; with the usual sign trick for the mean), so "equals the UMD constant of the norm of K" is right. VALID.
**D.** R: X -> Z*, closure of R(B_X) = B_{Z*} (Hahn-Banach, Z** = Z), open mapping argument with completeness of X, weak* cluster point, lift. The assumption is needed for finite sets only. VALID. Remark: it is the remark "unit ball closed in L^2" applied to X/Z_perp, which is reflexive; so D is elementary.
**A, infinite J.** Superreflexivity of UMD spaces is quoted correctly (Maurey, Aldous); D applies. No compactness of X is used. VALID. The normed-space counterexample of the sheet does not contradict it (completeness is used in D).
**F.** Checked: (F2) can be met, because k_i is chosen after T^(1),...,T^(i-1), and sum_j ||T_k^* x_j||^2 < infinity by (B) and dim V_k < infinity. (F3): sum_{n: k_n >= j} 2^{-n} = D_j exactly; sum_{n: k_{n+1} >= j} 2^{-n} <= 2D_j (equal to D_j for j <= k_1); the tail sum is 2^{-n}/Lambda. sum A_j^2 <= 1 + 1 = 2 (so 2^{1/2} in Lemma 2). E sum D_j W_j^2 = 4E sum D_j A_j^2 n_j = 4E sum a_j A_j n_j <= 4 Lambda. Upper bound 2*121 + 2*4 = 250. Lower bounds: 2000 and 700 are right (8^theta <= 8). V does not depend on M, so the weak limit in V for M -> infinity is legitimate; F = Tv. beta_+ and gamma are not worse after composition with the projection R^M -> R^{M_n}. VALID.

## Step 3. Sections 4.6 to 4.8 (H1, H2, H3): own derivation

**Lemma 3.** max_i||u(y_i)|| <= E||sum eps_i u(y_i)|| gives C <= C_0; the extremal family, the test function max(psi_delta, t||u(y)||), split S / complement of S, (1+x)^{1/2} <= 1 + x/2; weak L^1 limit by domination; optimisation in t gives (2C)^{1/2}. The case of zero mass of psi on S is covered (t -> 0). VALID.
**Cor. 1(a) (H1a).** P(g > t) <= min(s/t, q/t^2), q = 2C_0^2|y|^2; int g^{4/3} dP <= (4/3)(3 + 3/2) s^{2/3} q^{1/3} = 6 s^{2/3} q^{1/3}; 6^{3/4} 2^{1/4} = 4.56 <= 5. (E1) with theta = 1/2, A = 5C_0^2 (total mass of P at most 1 is used for ||.||_1 <= ||.||_{4/3}). Then (C*25 C_0^4 C(E) c^{-4})^2: C_0^8 c^{-8} is right. VALID.
**Cor. 1(b) (H1b).** Net, partition of unity: ||T_k^*x|| >= 7/8 - 1/8 - 1/8 = 5/8 >= 1/2. V_k^* = l_1(Y_0^*), beta(Y_0^*) = beta(Y_0) <= beta(Y); C_0 = 1. VALID (T compact Hausdorff; finite J: issue 7, also for Cor. 2(b)).
**Lemma 4.** Midpoint form gives g(x+d) >= 2g(x+d/2) - g(x) + (kappa/2) g(d); subgradient; conditional expectations. VALID.
**Lemma 5.** Re-derived completely: Phi superadditive and homogeneous, hence concave; separation in C(Omega) x R (interior point near k = 1 also when Phi(1) = 0, since s may be negative); mu > 0 because K contains a strictly positive function; Phi(k + delta) -> Phi(k) by the triangle inequality of the norm; total variation of a norming functional stays in W by monotonicity; description of the set L by int w^2/l dm <= 1; closure under geometric means (Hoelder) and weighted harmonic means (linearity in 1/l); 2/p = 2 - theta; Hoelder with 2 - theta and (2-theta)/(1-theta) gives (iii) with constant exactly 1; (iv), (v). The common measure m may be taken as lambda_1 + lambda_2 + lambda; all omega in W are absolutely continuous to each member of the set. VALID.
**Cor. 2 (H2).** K^2 = (pi/2) C_0^2; A = 2C_0^2; gamma >= (p-1)/2 = 1/6 for p = 4/3; bound (C*C_0^4 c^{-2})^2 = C*C_0^8 c^{-4}. (b): V_k is a normed lattice (Minkowski pointwise + monotone norm of X), ||T_k|| <= 1 by Cauchy-Schwarz, ||s^i|| <= 17/16, 11/16 : 17/16 = 11/17 >= 1/2; 2-convexity of V_k with the constant M: exact identity (sum_a |s^a|^2)^{1/2}. VALID; the renorming constants enter only C(Y), C(X).
**Cor. 3 (H3).** X = annihilator of S = ker P' in L^2 (k = g - P'g), X = (L^1/closure of S)^*, ||x_g|| = dist_{L^1}(g,S); (P1) is right, including x_g = 0; A = 6^{3/4} 2^{1/2} C_1^{1/2} = 5.43 C_1^{1/2} <= 6C_1^{1/2}; the two-point inequality holds for complex values (reduce to the real case: the left side is even and concave in Re a conj(b)). Then (C*36*C_1*6*c^{-2})^2 = C*C_1^2 c^{-4}. Infinite systems: X is weak* closed in L^infinity, psi_j in L^1. VALID. For H^infinity the scalars are complex and X is regarded as a real space with y_j = Re x_j; (B) is needed for real coefficients only and ||Re x_j|| = ||x_j||, so the same c; |z_j + x_j(F)| >= |Re z_j + Re x_j(F)|. So H3 includes H^infinity over C with complex shifts.

## Step 4. Numerical test of Lemma 1 and Lemma 2 (code: n141_A7_audit_code/t1_lemma1_walk.py)

30 random symmetric polytopes K in B_2^m, m = 3, 4, 5 (d(K) exactly by vertex enumeration, L(K) by linear programs over all sign patterns, witnesses b^tau by linear programs, 1500 runs of the walk for each case, with and without shifts z_j). Results: (A1) holds for all tau; sup ||W|| <= 3.2 (claimed 11); E sum a_j A_j n_j / Lambda between 0.97 and 1.02 (claimed in [3/4, 1]; the excess over 1 is Monte Carlo noise); E W_j^2 = 4 A_j^2 E n_j within the noise for every j; smallest quotient min_y E||sum eps_j y_j x_j|| / d(K)^2 = 1.87 (claimed >= 1/32). No contradiction.

## Step 5. Theorem G (section 4.9): own derivation

Remark on the question of the task: the proof does NOT use an auxiliary norm N, a martingale inequality or the non-commutative Khintchine inequality. It uses the non-commutative little Grothendieck inequality with two states [Ha83, Thm 3.2] and Bang's method (criterion of item (ix), Step 1, of the sheet) with the convex functional U. In finite dimensions U(y) = sup{y(a) + psi(s): a^2 + s^2 <= 1} - 1 (my remark: s^2 <= 1 - a^2 implies s <= (1-a^2)^{1/2}, square root is operator monotone); for commutative algebras this is int((y^2+phi^2)^{1/2} - phi).

(G0) checked by hand: with u = (1-t^2)^{1/2}: g = 1/(1+u), int(1-lambda t)^{-2} dmu = 1/(u(1+u)) <= 1 + |t|/u; total mass of mu is 1/2. **Step 0:** norm C_0 on the self-adjoint part, 2^{1/2}C_0 for the complex extension; for b = b* both states enter with b^2, so K^2 = 2C_0^2*2 = (2C_0)^2; Kaplansky. OK. **Step 1:** f operator convex (integral of operator convex functions; norm convergent up to ||a|| = 1, since int dmu/(1-|lambda|) < infinity); bounded convex strongly closed sets are sigma-weakly closed; maximum attained. OK. **Step 2:** |k(t)| <= (1+n^2)^{1/2}|t|, so a - sk(a) is admissible for small s; monotone convergence for the spectral measure; f'k >= k^2. OK. **Step 3:** (1-kappa)^2/(2kappa) >= 1/(4kappa) for kappa <= 1/256; psi(e') <= 4 kappa K^2; (e'd_0e')^2 <= e'; 2K^2 kappa^{1/2} = c/(2C_0). OK. **Step 4:** Schur complement, (4/3)t^2/kappa <= 8t^2/kappa. OK; the cost of the scale change is 1 - r <= 8t^2/kappa. **Step 5:** resolvent identity (A-B)^{-1} = A^{-1} + A^{-1}BA^{-1} + A^{-1}B(A-B)^{-1}BA^{-1}; average over +-v kills the linear term; (i) geometric series on the range of e, int R_lambda dmu <= 1; (ii) corner of the resolvent: Q_lambda >= 1-r >= 4t^2/kappa uniformly in |lambda| < 1, so the corner is <= 2/kappa; then int||G_lambda xi||^2 dmu <= 1 + psi(|f'(a)|) <= 1 + K. OK. 4(1+K)/kappa <= kappa^{-2}. OK. **Step 6:** 8C_0/kappa <= kappa^{-2}; t = tau c kappa^2/(32C_0) <= kappa/4 since c <= 1 <= C_0; gain tau^2c^2kappa^2(1/128 - 1/256)/C_0^2. OK.
**Constant:** 3C_0/kappa_0 = 3*2^8*2^16*C_0^{1+2+12} c^{-2-4} = 5.1*10^7 * C_0^{15} c^{-6}. The exponents 15 and -6 are right.
**The quoted criterion** (sheet of N141, (ix), Step 1) re-derived: b_j -> a_j = m_jb_j/2^{1/2} with m_j -> infinity, compactness of S and S', finitely many supporting functionals moved into X by Goldstine, weights 1/(m(m+1)), maximiser over the compact set S. Its hypotheses (M = 1, Lipschitz constant on the ball of radius 2, gain at y - h for every y in S, also for infinite sums) are met by W = U o R, one functional for all (a_j). VALID.
**z_j.** G is claimed for z_j = 0 only; the text says so. (For FINITE systems shifts come for free: maximise V(sum s_ja_jx_j) + sum s_ja_jz_j.) VALID.
**Numerics** (t2_thmG.py, t3_thmG_step45.py): 24 instances in M_2, M_3 (semidefinite programs for U): no failure, gain/(tau c)^2 >= 0.19 (claimed 1e-10 to 1e-8); 1.2*10^5 random tests of Steps 4, 5 in the critical regime (spectrum of a within 1e-6*kappa of +-1): ||r(a+-td)|| <= 1 always, second difference at most 0.071 of the bound, corner at most 0.5 of the bound. t7_thmG_singular.py: nearly singular states on M_2 (smallest eigenvalue 1e-3 to 1e-6), the maximiser a has an eigenvalue closer to 1 than kappa, so e' != 0: gain/(tau c)^2 >= 0.23 for tau = 1, 0.3, 0.1.

## Step 6. Theorems B and C (sections 4.10 to 4.14): own derivation

**Lemma 6.** (a) minimax in R^m with the weak* compact set of Borel functions into the unit ball; the support function is E||sum g_jy_jx_j|| >= c_1|y| (Lemma 1); y >= 0 from the orthant. (b) finite cover of the compact set of weights, partition of unity; factor 4 = 2*2. b -> f_b continuous into L^2(gamma;X). VALID.
**Lemma 7.** phi'' = -1 on |u| < 2, 1/(4M) on 2 < |u| < 2+8M; phi(0) = 8M+2 <= 10M; drift of phi(u_i) <= -chi_i/8 + (8M)^{-1} sum_j tau_ij^2 chi_j in both regions (inside, the noise of the other coordinates helps; for a lost coordinate chi_i = 0 the drift inside is <= 0). lambda - P^T lambda = e_k makes all terms cancel except k. Phi <= 10M sum_l (P^l 1)_k <= 10S_k. (3) with 80 = 8*10; (4): Markov 81/162 = 1/2, induction over the stopping times sigma_r, Doob for the conditional expectation of the error Z. Only progressive measurability of chi, tau is used, so the jumps of chi_j at rho_j do no harm. VALID.
**Lemma 8.** min(h_j^2, C_1b_j^2) makes W' continuous also where h_j = 0; |P'x|_a <= |x|_a/8; sum a_k^2 S'_k <= 4M/3; 1/4 + (32/3)/15 = 0.961 <= 1, so the map sends the compact convex set into itself; Brouwer. VALID.
**B, finite systems.** Parameters: n <= 4 ln(e/V) (4 + 1.443x <= 4 + 4x); e^p >= e^{10}(e/V)^2 and e^{10} = 22026 >= 652*32 = 20864. Heat equation, Bessel for sum_{ij} D_ij(1/2,w)^2 <= 2 Lambda_b^2 = 32|b|^2/c_1^2, C_0^2 = 32e^2/c_1^2. The SDE has bounded Lipschitz coefficients between the times rho_j because chi_j^{1/2} = eta(u_j) is Lipschitz; at most m restarts. Both G = F and G = d_jF are martingales along the process (Ito + backward heat equation; brackets <w_i,w_j> = 0). wbar has exactly the law N(0, eps I) (characteristic function, bounded exponential martingale since s_j <= eps). Hypercontractivity: T_rho with rho^2 = 2 eps = (1/p)*(1/(4C_1)); second bound in (7) needs E h = G(0,0): true. (8): (2/b_j)^p (4C_1)^{-p/2} (C_1^{1/2}b_j/e)^p = e^{-p}. OK. Budgets: q^2 = e^{-2} pi_j exactly; (x - pi)_+ <= x^{p/2} pi^{1-p/2}; sum_j S_j pi_j = sum_{l>=1}(P^lS)_k <= S_k. So zeta <= 648 n e^{-p} S_k with NO union bound over m. Conclusion: for rho_j = infinity the integral of chi_j is finite and chi_j converges, so the limit is 0. VALID.
Size: Lambda_b <= (4/c_1)(15*1296 np)^{1/2} C_1, C_1 = 128e^2/c_1^2, np <= 48 ln^2(e/V): order c_1^{-3} ln(e/V) = c^{-6} ln(e/V). OK.
**B, infinite systems and L(K).** The statement passes with V/2; for L(K) the weights max(a_j, m^{-1/2})/A', V = 1/(4m) < 1/(2m). ALL coordinates are then solved, because the exceptional set has mass below the smallest a'_j^2. VALID.
**C.** tau_jj = 1, tau_ij^2 <= W_ij, Z = 0; theta_k^2*162 n S_k <= 162 n = D by Lemma 8(ii) with K_2 = 1; Y ~ N(0, D I); F_infinity = E[sum Y_jf_j | F_infinity]; E||F||^2 <= D kappa^2 Lambda_b^2; two events of probability >= 3/4. kappa(X_0) = kappa(E) <= kappa(Z) by duality in finite dimension. c^{-4}: Lambda_b <= 124 c_1^{-2}. VALID.
**4.15 (complex scalars).** mean of |cos| = 2/pi; ||Re x|| = ||x||; real span of Re x_j is isometric to a real subspace of Z. VALID.

## Step 7. Numerical test of Lemmas 7, 8 and of section 4.14 (code: t4_lemma7_8.py)

Lemma 7 for five linear systems (m = 5 to 12, Gaussian, sign, triangular, sparse matrices): max_k E int chi_k between 3.9 and 4.8, at most 0.007 of the bound 80 S_k; practically all paths stop with all |u_j| >= 2. Section 4.14 run literally for four random polytopes (m = 4 to 8; the fields f_b by the dual problem of Lemma 6(a), the weights b by iteration of the map of Lemma 8): the iteration converges to a fixed point with |b| < r, a_j^2 S_j <= b_j^2 and h_j^2 <= C_1b_j^2; all 800 paths solve ALL inequalities (also with shifts), ||F_infinity||_K far below 2D^{1/2} kappa Lambda_b. No contradiction.

## Step 8. Comparison with what the repository had before (task, item 3)

The folders "duality-coefficient-problem-5" and "-6" named in my task do not exist in the repository (checked at commit 2a1b7ae2); the earlier passes are targets/large-spaces, large-spaces-2, large-spaces-3, large-spaces-4, coefficient-problem-u, u-large-bessel. I compared with these, with the two sheets and with paper/coefficient-problem-banach.
**Audited lower bounds in the project.** (1) L(K) >= 1/d(K) always. (2) Ellipsoids: L(K) d(K)^2 -> 2/pi (Nazarov's two-point example), so exponent 2 is needed; A gives 4. No conflict. (3) (xi): signs cannot be taken from a bounded list, with d = L = 1. No conflict (Lemma 1 speaks of random signs, for each weight). (4) For real scalars Bessel's inequality cannot be omitted: (B) is a hypothesis of every claim here. (5) Normed spaces: completeness is a hypothesis (Proposition D uses it). There is NO audited lower bound for L(K) that grows with m for fixed d(K). So no claim contradicts an audited bound.
**Upper bounds before.** Sheet N141, Theorem (a): L(K) <= C(c,gamma)(ln(em))^{gamma/2}, gamma/2 > 1 + 2 log_2(1/c). B is better for every fixed c. BUT paper/coefficient-problem-banach, Theorem 8(b): L(K) <= (1 + C eps^{1/8})(ln(em))^{C eps^{1/2}} for d(K) >= 1 - eps, eps <= eps_0. For d(K) close to 1 this exponent is below 1 (and below 1/2), so B and C are NOT an improvement there. The text (Status, Section 5 item 3) does not say so. See issue 2.
**Exceptional mass.** Sheet, Theorem (c): 9 c^{-3} s^{-1/2}. B: C c^{-6} ln(e/s). For fixed s and small c the old bound is better; B is better for fixed c and s -> 0 (roughly s < c^6). The sentence "For fixed V the exceptional-mass statement (c) of the sheet is improved in the same way" is wrong as it stands. See issue 3.
**Lemma 1.** The same statement with the same constant c^2/32 (also for complex scalars) is Section 10.1 of targets/large-spaces-3/blind_reconstruction_A.md (22 December 2026), and it was read and accepted there by a second reader (audit_hostile_A.md, Section 11). The proof here is another one. The text calls Lemma 1 "NEW AS FAR AS WE CAN TELL". See issue 1.

## Step 9. Part 2 (constructor_A_part2.md): own derivation

**Theorem H.** (i) stopped random signs: partial sums <= 2 + max b <= 3, Kolmogorov gives P(f(v) = 0) <= 1/4, so d(K_n) >= (3/4)/3 = 1/4. (ii) B(v)^2 = 2a^2 + B_1^2 + B_2^2 >= 2(a^2 + B_1^2) >= (a+B_1)^2 for B_1 <= B_2; the other child: ||M|-a| <= max(|M|,a), a <= 1 <= L - 2^{1/2} <= L - B_2. L(K_n) <= 1 + 2^{1/2}. (iii) d_k = sigma_k e_{v_k} is a martingale difference sequence, <sum d_k, f> = S_n(f), |sum d_k| = n^{1/2}; Lemma 1 with c = 1/4 on the fixed branch gives n^{1/2}/512; gamma n/16 <= A^2 n^theta. VALID. So the criterion E is not universal, and the text says this.
**Prop. H'.** (L-B_2)^2 - (L-B)^2 = (B-B_2)(2L-B-B_2) >= 2^{1/2}a^2 re-derived; for the other child |M - theta u|^2 <= |M|^2 + a^2. (b) Kolmogorov's inequality in R^d. VALID.
**Lemma I.** Convexity in t with phi_s(0) <= 1 + Ts^{1/2}, phi_s(t) >= tc_1 - 1; q = (1-s)p + se_j is again a probability vector; Tc_1 - 2 = 2. VALID. **Prop. J.** Brouwer on {b >= 0, |b| <= 1/(1-delta)}. VALID. Section 4 of part 2 is marked "NOT proved" and "heuristic"; I did not check it.
**Numerics** (t5_tree.py): steering run on 3000 random trees (depth <= 11, d <= 8): largest partial sum 1.48 (claimed <= 2.41), induction hypothesis never violated; stopped random signs: mean of sum b|f| >= 0.99 (claimed >= 0.75).

## Step 10. Literature (own search, 29 December 2026, about 14 queries: web and arXiv)

Queries: coefficient problem / large spaces / dual condition with UMD; Ball's question on spaces of cotype 2; plank theorems 2025-2026 in Banach spaces; Bang's lemma in uniformly convex or UMD spaces; diffusions and random walks in plank problems; vector balancing (Banaszczyk, Komlos); self-adjoint compact operators and the non-commutative little Grothendieck inequality; best signs versus random signs; vector-valued theorem of de Leeuw, Kahane, Katznelson; Kashin-Nazarov type lower bounds; Kadets' weak cluster points. **Nothing that contains A, B, C, E, F, G or H1 to H3 was found.** Texts opened and what they contain:
* F. Lust-Piquard 1997 (full text opened), Theorem 5 and its proof: finite trace tau, Bessel's inequality in L^2(tau), tau(|A_j|) >= beta. The proof treats FIRST hermitian A_j with signs +-1. So for real scalars, self-adjoint elements and a finite trace (Bessel in L^2(tau)) G is hers, with the bound 16 C^2 beta^{-3} tau(1). New in G: no trace, only the upper 2-estimate in the dual norm. Section 6 of the report does not name her at all. See issue 5.
* MathOverflow 22587 (opened), W. B. Johnson's addition of 2 May 2010: flat weights n^{-1/2}, unit vectors with biorthogonal functionals of norm 1, cotype 2: a bound C log n (T_2(E*) <= C log n C_2(E)). This is a bound with the FIRST power of the logarithm in a special case of B, and it is quoted on the sheet of N141. The sentence "no logarithmic bound with an absolute exponent was found" (Section 6) must be corrected. See issue 4.
* M. Talagrand, Invent. Math. 110 (1992), 545-556 (review read; q > 2), and M. Junge, arXiv:math/9312206 (opened; also q = 2, families with an upper 2-estimate and norms bounded below): lower bounds for the best signs are carried over to random signs, if the hypothesis holds for ALL families of the space. Related to Lemma 1, not the same statement. They should be quoted next to Lemma 1.
* V. Kadets 2004, arXiv:math/0312131, Theorem 5.4: martingale cotype and weak weighted convergence; no solution of a coefficient problem.
* Vector balancing 2026 (arXiv:2605.13107, 2611.03427 and the papers quoted there: the Komlos conjecture is now proved): upper bounds for all coordinates of a signed sum. I see no implication for lower bounds |x_j(F)| >= a_j, and none is claimed there.
* W. Verreault's survey (version of October 2025), Section 5.3: only Nazarov's theorem. A thesis on plank problems (Warwick, 2026) quotes only Nazarov's theorem for L^1.
**Quoted theorems.** [LT79, 1.f.16] (cotype 2 iff 2-concave) confirmed by a secondary source (Ansorena-Bello, Positivity 2024, Theorem 2.3). [Ha83, 3.2] with two states and constant 1: text of the paper opened, statement confirmed (also quoted by Haagerup 1985). [HNVW1, 4.2.7, 4.2.15, 4.3.3], [LT79, 1.d.4, 1.d.8, 1.b.6], [BCL, Prop. 3], [LT, 4.12]: the statements used are standard and right; numbers not checked in the books.

## Step 11. Second attack; numerical test of Lemma 5

* t6_lemma5.py: general lattice norms with 2-concavity constant 1 on 3 to 5 points, theta = 1/4, 1/2, 3/4, 240 pairs (z,w), convex programs: ||z||_Y <= N(z) <= ||z||_Y^{1-theta}(int z^2 dlambda)^{theta/2}, triangle inequality, p-convexity with constant 1 and the convexity (v) with p-1 hold (worst relative margin -3*10^{-8}, solver accuracy).
* Finite systems in Theorem F. The theorem and its proof are written for an infinite sequence x_1, x_2, ... (strictly increasing k_i). Corollaries 1(b), 2(b) (H1(b), H2(b)) claim finite systems too, and a finite system cannot always be extended to an infinite one with (B), (D_c) (example: dim X < infinity). One sentence closes this: issue 7. I checked it: V = V_m, T = T_m, A_j = a_j, N = N_{m,m}; (W1) to (W3) and (E3) with the factor b^2 give Lambda^{1-theta} <= 484 A^2 beta_+^2 b^{-2} c_0^{-2}, in case (b) Lambda^{1-theta} <= 162 A^2/(gamma b^2 c^2).
* The proposed sheet text contains one sentence that is false as written ("no norm between the dual norm and the l^2-norm has uniform martingale constants"): the l^2-norm itself lies between them and has beta_+ = gamma = 1. The restriction N <= A||.||^{1-theta}|.|^theta with theta < 1 is missing. Issue 6.
* Order of constants. A, E: Lambda given -> tau, b^tau -> walk -> partition -> 0; no constant depends on m. F: Lambda -> (k_i) -> V, T, D_j, A_j -> M -> walk. G: C_0, c -> kappa -> (for each y) a -> e, d -> t -> kappa_0 (independent of y, j, tau). B: V, c -> n, p, C_0, C_1, eps, K_2, M -> the compact set of weights -> (f_b) -> b -> process. No circularity.
* Degenerate cases checked: m = 1; V = 1 (F = 0 works); some a_j = 0; sum a_j^2 < 1; K with empty interior; x_g = 0 in (P1); pi_j = 0; h_j = 0; Phi(1) = 0; psi_y = 0; y = 0 in G; N = 0 (excluded by ||x_j|| >= c).

