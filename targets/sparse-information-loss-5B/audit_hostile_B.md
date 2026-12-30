Curated by Paata Ivanisvili

# Hostile audit: N028, constructor B (different weights for the m functions)

Target: `targets/sparse-information-loss-5B/constructor_B.md`, md5 d783d3b0ce14e9d7b3d3c949bb4fdaab (checked).
Started 29 December 2026, 19:46 PT; verdict written 20:24 PT. Programs: `n028_B_audit_code/`. No other report on this target was read (only its statements files and `NOTE_FOR_B.md`, the sheet, and the statements of `constructor_A2.md` for the comparison Q5).

## 0. Verdicts

| claim | verdict |
|---|---|
| **Theorem 1** ((F1); exact exponent γ_1 = 1/(mp+min(p−1,p/max p_i)) for n ≥ 2, attained; norm power 1+1/m; [w⃗] ≤ CN_1^{p(m+1)/m}) = Claims 1, 2, 3 | **VALID** |
| **Theorem 2** (all components; exact exponent 1/(p(m+2β_{min})) if p_{min} ≤ 2, m ≥ 3) = Claims 4, 5 | **VALID WITH FIXES** (one line on γ in 5.2, issue 3; it matters only for m ≥ 49) |
| **Theorem 3** (n = 1, m = 2; exact exponent 1/(pψ_2)) = Claims 6, 7 | **VALID**; (C1)–(C3) proved again here with interval arithmetic, so the proof is now complete without a double precision step; no fix needed |
| Propositions 1–4, Lemmas 1–16, 6.5 | **VALID** |
| Remark 6.2 = Claim 8 (∫_QMf ≤ C(∫|R^{(1)}(f,…,f)|^{1/m}+∫f), n = 1) | **VALID WITH FIXES**: circular choice of constants, complete repair in issue 1; not used in the theorems |
| Consequences (a), (b), (c) of the statements file (2/9; 1/(mp+2); 1/(2p+2), 1/6) | **VALID** |

Main points: (i) no fatal gap; (ii) two sentences outside the main proofs are wrong as written (issues 1, 2); (iii) three known results must be credited (issue 4). *Not checked:* the heuristic Remark 6.4; the cited theorems of Grafakos and Torres beyond their statements; the statements about equal weights were taken from the sheet.

## 1. Theorem 1 (interim verdict of 20:05 PT, confirmed)

Every step of Sections 2, 3 and 4 was recomputed by hand (table in Section 2), read a second time, and the points that decide the exponent are derived again in Section 4 (D1–D3). The upper bound and the example have the same extremal configuration (D3), which leaves no room for a wrong exponent.

## 2. Table: step – what I checked – result (Theorem 1)

| step | what I checked | result |
|---|---|---|
| 2.1 | Σ1/p_i = 1, Σβ_i = m, Πσ_i^{β_i} = 1, K = [w⃗]^{1/p}, dual of X_i, (2.2)–(2.4) | correct |
| 2.2 | kernels 𝒦^{ik}: differences R_j^{(k)}−R_j^{(i)}; (2.6); kernel representation if supp f_i, supp f_k are apart (the truncation is inactive for small ε) | correct |
| Lemma 1 | same signs in places i, k; cross terms vanish in the mean and are finite; diagonal terms ≥ 0 for every position of the other variables; monotone convergence (truncations have smaller norms); Khinchine, 1/p_i+1/p_k ≤ 1; the case k = M | correct |
| 2.3 | thinning: N|U_N| ≤ (Λ−1)|R| | correct |
| Lemma 2 | martingale g_k; factor 2 jumps in both directions; ψ ≥ min(ψ(½),ψ(2)) for all q > 1; F^− disjoint | correct |
| Lemma 3 | both exponent vectors have sum 1; κ_l ≥ 0; decay (2·2^{−g})^t | correct |
| Lemma 4 | product over k gives x_{q*}x_q^m ≤ (CN)^{m+1}; x_{q*} ≥ 1 | correct |
| (2.7) | 𝔸 < ∞ | correct |
| Lemma 5 | (2.8); ch(P_0) covers ≤ ½; count of pairs (R,U_1), also if P_0 is not a P_R′ and if Û = P_0; termination; every pair counted once | correct |
| Lemma 6 | κ_1, K_0 chosen with C_1 independent of η; terms with ∫_Pf_l = 0 | correct |
| (3.1), (3.2), Lemma 7, Lemma 8 | choice of b_R; Hölder exponents; e = m+Σ_{k∈I}1/p_k | correct |
| Lemma 9 | if π_i(R) is the smallest principal cube, all γ_l are constant on 𝒞 | correct |
| 3.4 | Hellinger estimate, exponents p_i′/p_l have sum 1; 𝒰_{g,k} is k-spread; bound for large g | correct |
| 3.5 | (3.8) for p_k ≥ 2 and p_k < 2; V_k(R) lies on one side; (3.10) for all k ∈ L | correct |
| Lemma 10 | order δ_1, δ_2, ε_0, γ, θ, κ_0, η; Q_d; G_d ⊂ R^{∘∘}; I ≥ c_2δ^{−m}A, I ≤ C_3δ^{−mn}A; V; two distances; weak type | correct |
| 3.7 | 2m−2+2/p_i ≥ m+1/p_i (m ≥ 2); logarithm absorbed; second inequality | correct |
| Prop. 2, 4.1, 4.2 | product of the weights = 1; characteristic for ALL cubes (three cases) | correct |
| 4.3 | lattice, R_i ⊃ B_i, 2-Carleson, lower bound J^{m+1} | correct |
| 4.4 A, B1, B2, B3 | every exponent recomputed; K_a(u,…,u) = 0 used only in B3 | correct |
| 4, reduction | kernel of Λ_1^{Mk} as a function of the differences y_{i_0}−y_l vanishes at (e_2,…,e_2), also for i_0 ≤ m and k = i_0 | correct |

### Theorem 2 (all components) and Section 6 (Theorem 3)

| step | what I checked | result |
|---|---|---|
| Lemma 11 | φ_l ≥ γ_l(R) on R; C-Carleson with C independent of ς (small and large R); C_1ς^{nm}𝔸 absorbed | correct |
| 5.2, (i), (ii) | Q_R^1 is a union of grid cubes; far ⟹ seen; all near ⟹ σ_i has ¼ of its mass outside Q_R (else R is concentrated); an h with no o_l in (θ^{(h)},θ^{(h−1)}] exists (m numbers, m+1 intervals) | correct |
| 5.2, trichotomy | not (α), not (β) ⟹ all k ∈ I∖{i} near, one l ∈ L far, one l′ ∈ L near; L = ∅ gives (α) | correct |
| type (β) | (3.8) with H_R for E_R; (A_k) for k ∈ I from k′ ∈ I∖{k}; e = m+1+Σ_{l∈L}(1−2/p_l) ≥ m+2β_{min} (at most one p_l < 2) | correct; γ ≤ 1/(16M) must be added (issue 3) |
| type (γ) | ℓ¹-distance ≥ θ^{(M)}; Hölder exponents 2/|L|+(|L|−2)/|L| = 1; induction on |L|; large g | correct |
| Prop. 3, tree, (N1)–(N3), (5.4)–(5.8) | node counts, Schur test, exponents nre_j, Σe_j = 1/P | correct |
| Prop. 3, (a)–(f) | complete list of the terms; |𝒥| ≤ m−1 in (a); (d) with w_0(Z_I) ≤ C2^{−k}/J; oddness only in (f); P ≥ 2 only in the main part | correct |
| Prop. 3 (i), (iii) | (5.10): ratio (2λⁿ)^{r/(r−1)}; all cubes; Carleson property of the Q_I | correct |
| Theorem 2(b), (c) | powers of L; ψ = m+2β_{min} iff m ≥ 2(β_{min}+1−μ); never for m = 2 | correct |
| Lemma 12 | ∂̄Φ = −(i/2)Δw; Green; signs; |arg Φ| < π/2; reverse Fatou | correct |
| Lemma 13 | w_{xx}+w_{tt} = m(m−1)∫u^{m−2}u_x²g_t; constant c_m; (E3) | correct (also numerically) |
| Lemma 14 | symmetrization, G, Π, Σ, (6.3); branch and zeros of Σ; |Θ| ≤ 55 on |y| = 6/5; Mehler; formula for R_n; (6.7); W; (6.5); (E3) with C_2 = √π | correct (also numerically); (C1)–(C3) proved by my own programs |
| Lemma 15 | c_6, c_7, C_8 independent of ϑ; (6.8), (6.9); choice of μ(ϑ); removal of the three bad sets; (v): weak type for D^♯, gradient bound for D_j | correct |
| Lemma 16, (6.10), (6.11) | order κ_1, K_0, ς, γ, κ_0, θ_3, η; improved exponent m+p_l−1; first/second kind; in the second kind i sees all l ∈ L; (6.12); e = 2m−1+2/p_i | correct |
| end of 6.4 | 3+2/p_i ≥ ψ_2 (for p_{min} ≤ 2 simply because ψ_2 ≤ 3), ψ_0 ≥ ψ_2, logarithms | correct |
| 6.5, first example | P < 2 used only in 𝔐; J = χJ^{1/P}; K ≈ L^{1/P}χ^{m−1+p_{min}} | correct |
| Prop. 4 | (i)–(iii), (a)–(f), Σ_{ς⃗}K(−ς⃗e) = 0; J^{1−P/2}; w(D_∅) ≤ C(JL)^r needs P ≤ 2 | correct |
| Remark 6.2 (Claim 8) | order of the constants | gap as written, repaired in issue 1 |
| Remark 6.3 | min_{i≤m}1/p_i ≤ ½+1/p_M | correct |

### Computer-assisted inequalities (C1)–(C3): own proof with interval arithmetic

Written from the statements only; the programs in `code_B/` were not opened before.
* `audit_c13.py` (ball arithmetic, 400 bits): b_n for n ≤ 320 from the power series of Θ; **(C3) proved** for 26 ≤ n ≤ 320, the maximum of n|b_{n−1}−b_n|(10/9)^n is 0.47813; **(C1) proved** for 1 ≤ n ≤ 25: mean value form on cells of [0,200], explicit tail for v ≥ 200. With finer cells (`audit_c12_cross.py`) also the margin stated in the text is confirmed: R_n ≥ 0.0004(9/10)^n on [0,200]; the smallest value seen is 0.00083(9/10)^n.
* `audit_c2.cpp` (directed rounding), `audit_c2_tail.py`: **(C2) proved**: 736 076 accepted cells, no failure, W ≥ 0.005 on [−1,1]×[0,1]. The smallest value of W at a cell centre is 0.0277 near (0.42, 1.5·10^{−5}). W(0.42,10^{−5}) ∈ [0.02690684847, 0.02690684848], as stated. W, W_y, W_q of this program agree with a second evaluation (Cauchy integral in ρ, `audit_c12_cross.py`) up to 3·10^{−8} (difference quotients) at 12 random points; the minimum is about 0.0254, at (0.42,0).
* `audit_field.py` (40 digits): for 60 random sums of point masses w was computed from its kernel: w_xx+w_tt > 0, −w_t ≥ 9.1 times the right side of (E1) with c_1 = 1/(400√π), and −w_x(·,0) = 𝒯ν up to 5·10^{−14}, where 𝒯ν was computed from the original kernels 𝒦^{13}, 𝒦^{12}. So signs, α, β, the field and the kernels fit together. The same for Lemma 13, m = 2, 3.

### Numerical tests of the examples

* `audit_char.py` (n = 1, all intervals with end points in a dense refined set): sup characteristic divided by the claimed size. Prop. 2, J = 20,…,160: between 0.08 and 0.42. Prop. 3 and the first example of 6.5 (L = 4, J = 4,…,8) and Prop. 4: bounded and decreasing in J.
* `audit_norm_prop2.py` (n = 1, m = 2, D = R^{(1)}−R^{(2)}, whose kernel vanishes at (1,1)): norm of the separated part with |K| (alternating maximization) divided by J²: 1.03, 0.69, 0.52, 0.36, 0.28 for J = 8, 12, 16, 24, 32 (q = (4,2)); quotient ‖A_{𝒮,2}‖/(J‖D‖): 0.100, 0.118, 0.136, 0.149, 0.160. The same picture for q = (4,4). This agrees with (ii), (iii).

* `audit_lemma12.py`: inequality (6.2) at positive heights ε < h for the field of Lemma 14, 400 random cases (1–6 point masses, random interval, v_0 also chosen as −V in the middle, the dangerous case): left minus right ≥ 0.038 always; the defect term 2∬D Re(1/Φ), computed from the balance, is never negative.
* The constructor's program `verify_cert.py` was run again after my own check: same output (W ≥ 0.015406, "VERIFIED"). The table of the γ_{nj} is identical in the text, in the statements file, in `cert_i1.json` and in my program.

## 3. Issues

No fatal issue. In the proofs of Theorems 1 and 3 nothing has to be changed, in the proof of Theorem 2 only the one-line addition of issue 3.

**Issue 1 (to be fixed; only Remark 6.2 = Claim 8 of the statements file). The constants are chosen in a circle.** The text takes Λ large, so that the principal family is η-thin, and uses ∫_QM^𝒟f ≤ C(Λ)(Σ|R|⟨f⟩_R+∫f). Here C(Λ) ≥ cΛ ≥ c/η, and η must be ≤ η_0(κ_1,K_0) of Lemma 15 (η_0 ≤ cκ_1^mK_0^{−1} by its proof). But the bad intervals contribute C(Λ)C(κ_1+K_0^{−1})∫Mf, which can be absorbed only if κ_1+K_0^{−1} ≤ c/C(Λ) ≤ Cη_0. This is impossible for small κ_1, K_0^{−1}. *Complete repair:*
> Fix Λ = 2. Then 𝒮 is ½-thin and ∫_QM^𝒟f ≤ C_9(Σ_{R∈𝒮}|R|⟨f⟩_R+∫f), C_9 absolute. As in the proof of Lemma 6 replace R by R̃ ⊃ 3R: Σ_{R∈𝒮}|R|⟨f⟩_R ≤ CΣ_{𝒮′}Σ_{P∈𝒮′}|P|⟨f1_{P^∘}⟩_P with at most C ½-thin families 𝒮′; all P lie in C_{10}Q. Let E_P be P without the smaller intervals of 𝒮′, |E_P| ≥ ½|P|. If ∫_{P^∘}f < κ_1∫_Pf, then |P|⟨f1_{P^∘}⟩_P ≤ 2κ_1∫_{E_P}Mf; if ⟨f⟩_{2^kP} > K_02^{k/(2m)}⟨f⟩_P for some k ≥ 1, then |P|⟨f⟩_P ≤ 2K_0^{−1}∫_{E_P}Mf. The sum of these terms is ≤ C(κ_1+K_0^{−1})∫_{C_{10}Q}Mf ≤ C_{11}(κ_1+K_0^{−1})(∫_QMf+∫f), C_{11} absolute (reflection at the end points of Q in 3Q∖Q, and Mf ≤ C⟨f⟩_Q off 3Q). Now choose κ_1, K_0 such that these terms, multiplied by all previous absolute constants, are ≤ ½(∫_QMf+∫f). After that let η_0 ≤ ½ be so small that parts (i)–(iv) of the proof of Lemma 15 hold with κ_1, K_0^m (f_l = f, i = M), and split the remaining intervals of each 𝒮′ into at most 2/η_0+1 η_0-thin families. In each of them every P has a set H_P ⊂ P∖∪{smaller intervals of the same family}, |H_P| ≥ c|P|, with |R^{(1)}(f,…,f)|+f^m ≥ c⟨f⟩_P^m on H_P; the H_P of one family are disjoint. So |P|⟨f⟩_P ≤ C∫_{H_P}(|R^{(1)}(f,…,f)|^{1/m}+f). Add, and absorb ½∫_QMf < ∞. ∎

With this repair Claim 8 is correct.

**Issue 2 (to be fixed; one sentence in 5.4, not used in any proof).** "Already (A_i) with the additional factor t^{−1/4} is enough" is false for some exponents. With this factor one gets e = 2(m−β_i)+½, and for m = 2 the condition e ≥ 2+2β_{min} is 1/p_i ≥ β_{min}−¼. It fails for example for p = 2, p_1 = 20/9, p_2 = 20, i = 2 (β_{min} = ½, 1/p_2 = 1/20). *Fix:* write "is enough if 1/p_i ≥ β_{min}−¼, for example if p_1 = p_2 and p ≥ 2", or delete the sentence.

**Issue 3 (to be fixed, one line in 5.2).** In type (β) the points of H_R satisfy |y_1−(z_k)_1| ≥ ℓ(R)/(8M), but z runs over the whole cube q_k(R) of side γℓ(R). For Lemma 7 one needs γ/2 < 1/(8M); the text demands only γ ≤ ς/100, which is enough (as ς ≤ ½) for M < 50, in particular for m = 2, but not for all m. *Fix:* in 5.2 replace "(γ ≤ ς/100)" by "(γ ≤ min(ς/100,1/(16M)))". γ is free to be small, and nothing else depends on it.

**Issue 4 (to be fixed: credits).** Section 8 does not mention three known results that the sheet already quotes. *Text to add:*
> [Cao26] M. Cao, *Multilinear extrapolation on Banach function spaces*, arXiv:2610.35364, Theorem 1.4 and Lemma 5.16: if all components R_j^{(i)} are bounded, then the operators 𝒜_{𝒮,m} are uniformly bounded, for products of Banach function spaces. The proof (random signs, factorization) gives no explicit relation; following the constants one obtains only a much higher power of the norm than in Theorem 1(c).
> [KN26] S. Kakaroumpas, Z. Nieraeth, *Multilinear matrix weights*, arXiv:2412.15026, Theorem 6.13 and Example 6.19: K ≤ C‖T‖² for T = Σ_iR_1^{(i)}. So [w⃗] ≤ CN_1^{2p} was known; Theorem 1(d) lowers the power 2 to (m+1)/m. See also [Mes19, Theorem 3.2].

**Issue 5 (cosmetic).** After Theorem 1: "The best power of the norm (infimum) is 1+1/m for all exponents p_i" holds for n ≥ 2 only (as the sentence before it). For n = 1 the families (F1) and (F2) coincide, and for m = 2, p = 2 the best power is 4/3 and the exponent of [w⃗] is 1/6 (Theorem 3), not 3/2 and 2/9. Add "for n ≥ 2" and this remark.

**Issue 6 (cosmetic).** End of 6.4: for p_{min} ≤ 2 the inequality 3+2/p_i ≥ ψ_2 is trivial, ψ_2 = 4−2/p_{min} ≤ 3; the case distinction can be deleted.

**Issue 7 (cosmetic).** "Status", Lemma 14 and the ledger: (C1)–(C3) are now proved with interval arithmetic (this audit); the words "in double precision, not with interval arithmetic" can be replaced. The text says "two explicit inequalities"; there are three, (C1)–(C3).

## 4. The deciding points, own derivations

**D1. The exponent 1/(m+1/p_i) (upper bound, hidden cubes).** Let x_R ≈ a, H_R ⊂ R disjoint, |H_R| ≥ c|R|, t_k = σ_k(H_R)/σ_k(R), Π_k = Π_{l≠k}⟨f_l⟩_R, and suppose (A_k): Σ_RΠ_k^{p_k′}σ_k(H_R) ≤ (CN)^{p_k′} for all k. Since λ_R = ⟨g_k⟩_Rσ_k(R)Π_k,
 t_kλ_R = [⟨g_k⟩_Rσ_k(H_R)^{1/p_k}]·[σ_k(H_R)^{β_k}Π_k], t_k^{β_k}λ_R = [⟨g_k⟩_Rσ_k(R)^{1/p_k}]·[σ_k(H_R)^{β_k}Π_k].
The first bracket of the first formula is summable to the power p_k for every k (disjoint sets, maximal function), the first bracket of the second one only if k is spread. So Σt_kλ_R ≤ CN (k ≠ i), Σt_i^{β_i}λ_R ≤ CN. By Hölder's inequality |H_R|^m ≤ Πσ_k(H_R)^{β_k}, so Πt_k^{β_k} ≥ c/a. If all t_k (k ≠ i) and t_i^{β_i} are ≤ τ, then c/a ≤ τ^{1+Σ_{k≠i}β_k} = τ^{1+m−β_i} = τ^{m+1/p_i}. Hence Σλ_R ≤ CNa^{1/(m+1/p_i)}, and the worst case is 1/p_i = μ. 
*Where this could fail:* (A_i) for the spread function itself; there no second spread function is available. It is proved by Lemma 10 with one operator only. I recomputed it: on G_d the near part satisfies c_2δ^{−m}A ≤ I ≤ C_3δ^{−mn}A, because all f_l, l ≠ i, have the mass ≥ cδ^{n−1} in one common cube of side δℓ(R) (this needs the common distribution, i.e. balance, and the centre condition (G1)); the far part V oscillates by at most C_3A on R^{∘∘} by (G2). For a real number v ≈ V one of the two distances works: if |v| ≥ 2C_3δ_1^{−mn}A, V dominates on G_{δ_1ℓ}; otherwise I dominates on G_{δ_2ℓ}, since c_2δ_2^{−m} ≥ 8C_3δ_1^{−mn}. No sign of V is needed. c_2, C_3 do not depend on δ_1, δ_2, ε_0, γ, θ, κ_0, η. ✓

**D2. Order of the constants, absorption.** (n,m,p_l) → C_1 (Lemma 6) → κ_1, K_0 → c_2, C_3 → δ_1 → δ_2 → ε_0 → γ → θ → κ_0 → η. The constants in (3.3)–(3.5) depend on these numbers, not on ν, g, w⃗, f⃗, 𝒮. 𝔸 ≤ C_1(κ_1+K_0^{−1})𝔸+C(η)𝓑 with 𝔸 < ∞ by (2.7) for the fixed w⃗. In Section 6 the order is κ_1, K_0 → ς → γ → (ϑ → μ(ϑ)) → κ_0, θ_3 → η. ✓

**D3. The example is the case of equality in D1.** In Section 4 take R = R_i, H_R = the part of B_i off the peak (and of R_i off the core). The function i_0 (weight w, peaks): t_{i_0} ≈ J^{−P}, so t_{i_0}^{β_{i_0}} = J^{−1} (β_{i_0} = 1/P). The others: t_l ≈ σ_0(A_i)/σ_0(R_i) ≈ J^{−1}. So all quantities in D1 are equal to τ = J^{−1}, and a = τ^{−(m+1/p_{i_0})} = J^{m+μ}: this is K. The four contributions to ∫|T(f⃗)|^Pw, recomputed: off the peaks Σ_kw_0(A_k)2^{knr} ≈ Σs_k^{1−r} ≤ CJ^r; peak against itself CJ^P (because α > n: the weights g^{−1/(q_j−1)} vanish at the centre fast enough); peak against far shells CJ^{P+r−|𝒜|P}, |𝒜| ≥ 1; peak against the core: K_a(a_i,…,a_i) = 0 gives the factor 2^i|y−a_i|+2^i|y_j|, hence CJ^r+CJ^{P+r−1}ΣG_{k,i}^P ≤ CJ^r. All are ≤ CJ^{mP}. The sparse operator: c2^{imn} on B_i, Σ_i2^{inr}w(B_i) ≈ J·J^{P+r−1} = J^{(m+1)P}. ✓

**D4. Theorem 2(a), type (β).** I = spread functions, L = the others, i ∈ I sees every l ∈ L. For l ∈ L: Σt_l^{1/2}λ_R ≤ CN (signs in the places l and i; the square function (Σt_lγ_l²1_R)^{1/2} has the packing constant built in). For k ∈ I, |I| ≥ 2: Σt_k^{β_k}λ_R ≤ CN, because the free signs of a second k′ ∈ I give (A_k). With Πt_k^{β_k} ≥ c/a: e = |I|+2Σ_{l∈L}β_l = m+1+Σ_{l∈L}(1−2/p_l). At most one p_l is < 2 (Σ1/p_l = 1, M ≥ 3), so e ≥ m+2−2/p_{min} = m+2β_{min}. For I = {i} only t_i ≤ 1 is used: e = 2(m−β_i) = 2(m−1+1/p_i) ≥ 2(m−1+μ). ✓ Equality case: in Proposition 3 the core function j_0 has t = 1/J, t^{1/2} = χ^{−1}, and each function with peaks has t_j^{β_j} = χ^{−1}; so a = χ^{m+2β_{min}}. The same count gives for the first example of 6.5 t_{j_0} = 1/J = χ^{−p_{min}} (because Σt^{1/p_{min}}λ_R ≤ CN is the better inequality if p_{min} > 2) and a = χ^{m+p_{min}β_{min}} = χ^{m−1+p_{min}}, and for Proposition 4 t_{i_0}^{β_{i_0}} = J^{−1/2}, t_l^{1/2} = J^{−1/2}, a = (J^{1/2})^{1+2(m−β_{i_0})}. So upper and lower bounds have the same extremal configurations in all cases. ✓

**D5. Theorem 3(a): the step that replaces Stein's theorem.**
*Signs in Lemma 12.* Φ = s+i(V+v_0), s = −w_t, V = −w_x: ∂̄Φ = ½(∂_x+i∂_t)Φ = ½(s_x−V_t)+(i/2)(s_t+V_x) = −(i/2)Δw = −iD, D ≥ 0. Green: ∮log Φ dz = 2i∬∂̄log Φ = 2i∬(−iD/Φ) = 2∬D/Φ; the real part is 2∬Ds/|Φ|² ≥ 0. The bottom side minus the top side gives ∫log|Φ(x,ε)|−∫log|Φ(x,h)|, the vertical sides ±arg Φ, |arg Φ| < π/2, in total ≥ −πh. So ∫log|Φ(x,0+)|dx ≥ ∫log s(x,h)dx−πh. ✓ The real constant v_0 does not enter ∂̄Φ, and Re Φ = s > 0 does not depend on it. ✓
*Independence of ϑ in Lemma 15.* On the short interval I, |I| = h = ϑℓ, with ν(I) ≥ κ_1h: s(x,h) ≥ c_1h·((m+1)h²)^{−(m+1)/2}(κ_1h)^m = c_6; the powers of h cancel. The mean of log Ψ over I is ≥ log c_6−π. Since log Ψ has a weak type tail (constant C_ϑ), Ψ ≥ c_7 = c_6e^{−π−2} on a part μ(ϑ) of I. Then ϑ is fixed by C_8ϑ ≤ c_7/8, C_8 the Lipschitz constant of the far part. No circle. ✓
*The field for i ≤ 2.* I recomputed: the kernel of 𝒯, symmetrized in (a,b), is −(∂_a+∂_b)G/(2√π); G = Θ(2ab) on a²+b² = 1; ∂_x²J_n = ∂_τJ_n−(n/τ)J_n+((n+1)/τ)J_{n+1}; therefore Δw = Σ_n∫R_n(t²/τ)J_ng_tdτ/τ, R_n = 4vp_n″+(2−v)p_n′+n(p_{n−1}−p_n) ≥ 0 by (C1), (C3), (6.5); and −∂_t of (6.7) gives s with the kernel t(r²+t²)^{−3/2}W(y,q)/(2√π), so (C2) is (E1). (C1)–(C3) are proved with interval arithmetic in this audit. **So Theorem 3 no longer depends on the double precision run of the constructor.** ✓

### Additional questions of the task

**Q1. Norms if a w_l is not locally integrable.** The class 𝔅_l = {f bounded, bounded support, ‖f‖_{X_l} < ∞} is dense in X_l = L^{p_l}(w_l) without any integrability of w_l: f1_{|f|≤t,|x|≤t} → f by dominated convergence, with norms ≤ ‖f‖. For f⃗ ∈ Π𝔅_l the principal value exists a.e. (the f_l are in all L^q(dx)). So N is the norm of the unique continuous extension; the class is never "too small". What the proofs need is only that v and the σ_l are locally integrable, and this follows from [w⃗] < ∞, because all factors ⟨v⟩_Q, ⟨σ_l⟩_Q are > 0. The functions inserted in T are b_Rσ_k1_H; their norms b_Rσ_k(H)^{1/p_k} are finite, their truncations are in 𝔅. ✓

**Q2. Passage from bounded functions to the norm.** (a) Lemma 1: replace u_R, v_R, f_l by truncations in 𝔅; the left side increases to its value, the right side is not larger. (If the right side is infinite, nothing is claimed.) (b) (3.11), (6.1): for h = T(f_l: l ∈ L) ∈ L²(dx) test with f_i = sgn(h)|h|^{p_i′−1}σ_i1_{|x|,|h|,σ_i≤t} ∈ 𝔅_i, then t → ∞. (c) 𝒮 finite → general 𝒮, bounded f_l → all f_l ≥ 0: monotone convergence, all terms are ≥ 0. ✓

**Q3. The examples of Section 4.** All weights of Propositions 2, 3, 4 lie between two positive constants that depend on J (σ_0 ∈ [J^{−1},2^{Jn}], g ∈ [1,(δ/ρ)^{−α}], and so on). So the original weights w_l = σ_l^{1−p_l} are admissible, [w⃗_J] < ∞ is trivial, all X_l are L^{p_l}(dx) with an equivalent norm, and T is bounded for every J; only the size matters. Size for ALL cubes in 4.2: (a) no B_i is met: ≤ CJ^{r−1}; (b) Q inside 2B_i: ≤ CJ^P; (c) all other cubes satisfy 2^{−i_1} ≤ Cs, w(Q) ≤ C J^{P+r−1}min(s,1)^{n(r−1)}sⁿ and ⟨σ_l⟩_Q ≤ C min(s,1)^{−n}: ≤ CJ^{P+r−1}. A cube that meets two of the balls belongs to (c). ✓ The bound (ii) holds for every m-linear operator whose kernel vanishes at (u,…,u); for i_0 ≤ m I checked separately the kernel with k = i_0: y_M−y_{i_0} = −e_2 has first coordinate 0, and B = 1 ≠ 0 there. So all m components are covered. ✓

**Q4. Comparison with Li, Moen and Sun.** Their theorem (for T: 1/p ≤ 1; for sparse operators all p) is ‖·‖ ≤ CK^{1/β_{min}}, 1/β_{min} = max(p,p_1′,…,p_m′); no contradiction arises in any example:
Section 4: J^{m+1} ≤ CJ^{(m+μ)/β_{min}} since β_{min} ≤ m/(m+1). Prop. 3: m+2 ≤ (m+2β_{min})/β_{min} since β_{min} ≤ ½. First example of 6.5: (m+p_{min})β_{min} = m−1+p_{min}−m/p_{min} ≤ m−1+p_{min}. Prop. 4: (m+½)β_{min} ≤ m−½+1/p_{max} is the same as 1 ≤ 1/p_{max}+(m+½)/p_{min}, true because Σ1/p_l = 1.
Conversely [LMS] and N_1 ≥ cK^{m/(m+1)} alone give only the loss K^{1/β_{min}−m/(m+1)}, an exponent ≥ (2m+1)/(m(m+1)) > 1/m > 1/(m+μ). So Theorem 1 is a real improvement for all exponents. ✓

**Q5. Equal weights as a special case.** For p_l = mp the exponents are never smaller than those of the sheet (they must not be), and for n = 1, m = 2, p < 2 they agree with the independent result for equal weights where both are exact at the same configuration (p ≤ 3/2: 1/(5p−2)). ✓

### The 18 points of Section 9 of the text

1. Lemma 1: diagonal terms are ≥ 0 for every position of the free variables (the sign of (y_i−y_k)_j is fixed by U, U′); the cross terms are finite numbers (T is bounded on L^∞_c) and have mean 0; place M is the variable x. OK.
2. Lemma 2: 𝒫_{k+1} refines 𝒫_k, so (g_k) is a martingale for the finite measure σ|_Q; strict convexity of s^q for every q > 1. OK.
3. Lemma 3: Σκ_l = (1−t)/(1−t) = 1. OK.
4. Lemma 5: if P_0 ∈ ch(…) is not a P_R′, only pairs with P_R′ ⊂ P_0 are counted, and (2.8) is applied with Q = P_0; the maximality of U is used only for Û ≠ P_0. Lemma 6: C_1 counts lattices and the C-Carleson families, not η. OK.
5. 3.2: π_i(R) = F ⊂ π_l(R) for all l; one class of x_R. OK.
6. Lemma 8(ii): see D1. OK.
7. 3.4: Q = Π(R) = π_k(R) for k = k(R); (3.6) contains only l ∈ L; the constant in (3.7) comes from |H_R| ≥ |R|/8, c_0 = 1/32, γ. OK.
8. 3.5: for p_k < 2 Hölder with 2/(2−p_k), 2/p_k; σ_k(∪𝒢_{out}) ≥ (θ−κ_0)σ_k(R) for all k ∈ L. OK.
9. Lemma 10: see D1, D2; (G1) gives G_d ⊂ R^{∘∘}. OK.
10. 3.7: m−2+1/p_i ≥ 0. OK (for m = 1 it fails, so the proof is really for m ≥ 2).
11. 4.1, B1: in U_k the exponents are (n−α)/q_j < 0 for l ≤ k and l > k. OK.
12. 5.2: see D4. OK.
13. Lemma 12: see D5; reverse Fatou for |Φ_ε|−log|Φ_ε| ≥ 0 with |Φ_ε| → |Φ_0| in L¹(x_−,x_+). OK.
14. Lemma 14: recomputed by hand, own programs, own numerical test of the field. OK.
15. Lemma 15: see D5; in (v) only ∫_{R_j}(f̂_{l′}−ν) enters D^♯, the mean zero parts D_j are treated by the smoothness of the kernel at the distance ≥ Γ|R_j|. OK.
16. 6.4: the 2m vectors on ch(R)∪{E_R}; every smaller interval of the family lies in one child. OK.
17. m+p_l−1: Σt_l^{1/p_l}λ_R ≤ Ca ≤ CN by (2.2), (3.1), (3.2) and a ≤ CN. For p_{min} ≤ 2 the last step is trivial: ψ_2 = 4−2/p_{min} ≤ 3. OK.
18. 6.5: P ≥ 2 was used only in ‖𝔐‖; part (c) of Prop. 4: if l_∗ = min(k,l_1,…,l_m) and not all |l_j−k| ≤ 2, then |(x−y_1,…,x−y_m)| ≥ c2^{−l_∗}, also in the case l_∗ = k−1 or k−2 (then some l_j > k+2). OK.

## 5. The question of the sheet; novelty and credit

**(1) Does this answer the question?** The source (Lerner and Nazarov, Section 14; checked) asks without a precise target: "How much information will be lost on this way?" The theorems answer a precise and natural version, in the setting of their Theorem 17.1 (arbitrary weights w_1,…,w_m, v = Πw_i^{p/p_i}): for one fixed w⃗ compare the norms of the sparse operators with the norms of the m-linear Riesz transforms on the same spaces, and measure the loss by a power of [w⃗]. Exact exponents are proved for the components in one direction (n ≥ 2, all p_i, p > 1; attained), for all components if m ≥ 3 and min(p′,p_1,…,p_m) ≤ 2 (every n), and for m = 2, n = 1 (all p_1, p_2 with p > 1). In the supremum over all w⃗ with [w⃗] ≤ Q nothing is lost in the power of Q (Li, Moen, Sun); the loss is visible only for individual weights. The paper should say this. *Still open:* all components for m = 2, n ≥ 2 (between 1/(2p+2) and 1/(2p+2p/max p_i) for p ≥ 2); m ≥ 3 with min(p′,p_1,…,p_m) > 2; p ≤ 1; the logarithms; single components and other families; and, of course, the programmatic question as a whole. The sheet's sentence "Different weights for the different functions are open" can be replaced by these statements.

**(2) Novelty and credit.** A short search (29 December 2026: multilinear sparse operators, multilinear Riesz transforms, multiple weights, lower bounds) gave no earlier theorem that bounds ‖A_{𝒮,m}‖ by an explicit function of the norms of given m-linear operators for different weights. Nearest results: Cao (arXiv:2610.35364, Theorem 1.4: qualitative equivalence, even for Banach function spaces); Kakaroumpas and Nieraeth (arXiv:2412.15026, Theorem 6.13: K ≤ C‖T‖²; so Theorem 1(d) is an improvement of a known estimate, not a first one); Lerner et al. 2009 (Theorem 3.11, qualitative); Li, Moen, Sun 2014 (Theorem 1.4: upper bounds by the characteristic, sharp for 1/p ≤ 1). The method rests on the text for equal weights ([A]: two signs, two distances from the slab, the tree example), as the author says. New here, as far as I can see: the form symmetric in the m+1 functions with spread families and the induction in 5.2, the logarithmic inequality of Lemma 12 for a field that is not analytic but has a defect D ≥ 0 of one sign, and the explicit field of Lemma 14. The credits of issue 4 must be added.

