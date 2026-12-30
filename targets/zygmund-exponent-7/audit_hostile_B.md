Curated by Paata Ivanisvili

# Hostile audit of N133, targets/zygmund-exponent-7/theorem_LF1_B.md (constructor B)

Target md5 6e2da70ab1c2a480a858d8fbad333236. Started: Tue Dec 29 08:13:15 PM PST 2026.
Status: FINISHED.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1 | VALID |
| Lemma 2 (linear Remez inequality for solid exceptional sets) | VALID |
| Lemmas 3–8 | VALID |
| Proposition 9 (one step), Proposition 10 (long ranges) | VALID |
| Proposition 0 (recursion) | VALID (threshold: see issue 1, cosmetic) |
| **Theorem LF1** | **VALID** |
| Corollary β* = 1 | VALID, *given Theorem R* (`part1_reduction_A.md`, other auditor); quotation and use are correct |
| Section 8 (log^s for s < 1, failure for s > 1) | VALID |

No fatal error and no gap in the logic was found; eight cosmetic points with complete text are in Section 2. The numerical attacks (Section 4) found no counterexample and show the predicted linear law with constant ≤ π.
Not opened: constructor_A.md, part3_exponent_one_A.md, other reports, blind files. Not explicit and not checked: values of n_0(δ,η), C_ε.

## Log
- 20:17 PT: sheet, target text (Sections 0-8) and statement of Theorem R read completely; every step re-derived once by hand. No gap found in the first pass; detailed attacks on points (1)-(6) of the task start now.
- 20:23 PT: INTERIM VERDICT: three passes by hand over Sections 0-7 (Lemmas 1-8, Propositions 9, 10, sum over scales) without a gap; Lemma 2 and the one-step estimate re-derived with all exponents. Numerical attack on LF1 (LP with optimised hole sets; polynomials, progressions, random, lacunary, Cantor sums, blocks; n <= 81, n rho <= 8): log sup/(n rho) <= 1.24 so far, linear growth, no counterexample. Tendency: VALID.
- 20:32 PT: fourth, second-level reading of Sections 1-7 of the target (assumption: there is an error), statement by statement; nothing new. Numerical attacks finished, logs in n133_B_audit_code/logs.txt. Verdicts final.

## 1. Table step / what I checked / result

| Step | What I checked | Result |
|---|---|---|
| Definition of A(n) | the set of admissible constants is closed; \bar E_n contains all sums of terms e(Λ_b y)T_b(y) with Σ(deg T_b+1) ≤ n; (TN) passes to \bar E_n by uniform convergence on closed bounded intervals; A(n) ≤ 6n because log(316/0.99) = 5.77 | ok |
| Prop. 0 ⇒ Theorem LF1 | k least with (1−δ/2)^k ≤ δ/2, so n_{k−1} ≥ ~n^{δ/2} → ∞ and n_i ≥ n_0(δ,η) for i < k; product of the factors n^{20kη} = n^{δ/5}; A(n_k) ≤ 6n^{δ/2} | ok |
| Bracket in Section 3 (from E_n to \bar E_m, m ≤ n) | approximation p_k/(1+ε_k); the claim for m gives m^{19η}X_m(mρ+1) ≤ n^{19η}X(mρ+1), i.e. the right number m of terms and the density of H in the same interval; m < n_0 is absorbed by n^δ | ok |
| Corollary | F(n,ρ) = C_εn^ε(nρ+1) is nondecreasing in both variables and admissible in the sense of (LF') with I = 5W, W = I/5; Corollary R1(a) quoted correctly; n = R/μ(E); β = 1+ε for every ε, so β* ≤ 1, and β* ≥ 1 is in the source | ok, *conditional on Theorem R* (other auditor) |
| Lemma 1(a),(b) | codimension ≤ q, Σ(1−⟨Πu_i,u_i⟩) ≤ q ⇒ ≤ 2q bad indices of 4q+1; Σ|b_k|² = 1/a_i−1 ≤ 1; union bound 4q·1/(16q) = 1/4 < 1/2; (b) gives 8q/d | ok |
| Lemma 1(c) | (1−z)/(1−bz) = 1−Σab^kz^k; |Q_1| ≤ 1+(2+log I_1)/I_1; 2log I_1/I_1 ≤ 0.74 ≤ 1; Σ|h_i|² ≤ C; averaging over τ with Σ1/i ≤ 2 | ok |
| Lemma 2 | see 3.1 below; all five steps, including "(a'−β,a') is disjoint from B" (true only because B is a union of grid intervals), k'+1 ≤ k+1 points on both sides, M ≤ 6(k+1)/β | ok |
| Lemma 3, 4 | θ as infinite convolution, |sin w/w| ≤ e^{|Im w|}min(1,1/|w|); ‖ψ‖_1 ≤ C log(en); tails use the a priori growth only; y, z always in [−3,3]; growth constants of all partial sums are absolute (one use of Lemma 3(b), then ≤ n summands) | ok |
| Lemma 5 | maximal function; |{|p_S| < t^{m}sup}| ≤ 1580t^{m/(m−1)}; laminar tree has ≤ 2n−1 blocks, so ONE point serves all scales and all blocks; measure 1−1/4−1/4−1/20 > 0 | ok |
| (3.1), (4.1) | reduction to T_0 ≥ n^{19η}X, ρ ≤ n^{−10η}/X; (n^{η/2})^{8/η−1} ≥ n³ | ok |
| Scales, levels, charges, (4.2) | u(r(1+2w)) ≤ u+D^up for both kinds of scales (2r ≤ re^X ≤ r_1); uncharged λ of one block S of level J_0+1 lie in one block with > #S/2 elements | ok |
| Lemma 6 | windows i and i+K are disjoint for K = 2^{J_0+2}+2; doubling at most log_2 n times per residue class; C(η) = O(2^{J_0}) | ok |
| Lemma 7 | uses (T2) at x, Lemma 3(a) with aσ_0 = e^X ≥ n⁴; U ≥ D ≥ 0 | ok |
| Lemma 8 | see 3.3; right-continuity of #cont in σ; θ ≤ U−1 holds in both applications since U ≥ D ≥ C_7L | ok |
| (5.1) counting | M_j(G) ≤ C_7nL/D and M_j(G) ≤ 2N_* for all j ≤ J_0+1; uses C_7Ln^{3η} ≤ X, true since X ≥ n^δ ≥ n^{100η}; for r = r_1 all λ are charged, for interior r (4.2) | ok |
| (5.2), (5.3) | (H_0) from Lemma 7(b); pigeonhole over J_0+1 ≥ 1/η quotients, M_{J_0+1}(G) ≥ 1 | ok |
| (5.4) order on windows 5h | Lemma 4 with a = wr/2 ≤ 3/8, aω ≥ n⁴, (5h/2)ω ≤ 3n⁹e^{−Z} ≤ e^{−Z/2}; κ ≤ 2n^ηD/X; q = κM_j(G) ≤ 2C_7n^{1+η}L/X: **D cancels**, so q ≤ n^{1−δ/2} for every D; A(q) ≤ X with the right number q of terms | ok |
| (5.5) good/bad windows | definition of A(q) used on I = 5Q with (1/5)I = Q, density d_Q ≤ 1/100, function e^{−E_k}g_Q/2 ≤ 1 off H; |Bad| ≤ (6/5)|H∩B(R_k)|/d_*; 1/d_* ≤ C(η)n^{2η}M_{j+1}(G) | ok |
| (5.6) | [y−a,y+a] lies in Q and its neighbours, whose 5-fold windows are inside B(R_k) because of the margin 5h | ok |
| (5.7) order of f_S | j+1 ≤ J_0+1, so S lies in one block of level J_0+1; at most one V_0 of level −1 with uncharged λ; bound of p_{V_0} on B(re^X/2) by u(re^X); a_S ≤ 5n^ηD/X+ch_S. For r_1: a_S = ch_S = m_S | ok |
| (5.8) Lemma 2 | J = I*, grid hℤ+x, v ≤ C(η)n^{−7η}, κl ≤ distance, h ≤ κl/16; the cancellation of Z is written out in 3.2 | ok |
| (5.9), (5.10) | #{S not tame} < n^{−η}M_{j+1}; each of J_0+1 counters drops ≤ J_0+1 times; final bound holds on B(r) *including* H, because Lemma 2 gives bounds at all points | ok |
| Prop. 10 | (6.1) telescoping uses u(s_i) > 0; case kX ≤ Y+1; (6.2); (6.3): order q_1 ≤ 2c_0/ρ = 1/(32C_5ρ) is exactly what Lemma 1(a) with (T1) on B(a') allows; if u(a'/2) < 0 the contradiction is even simpler | ok |
| Section 7, process | (J), (D), (S), (J') exhaust all cases; k in (S) finite; (i) follows from Prop. 9 at each s_m; t_{i+1} ≤ t_ie^{−X} in all cases | ok |
| (7.1) | marks: ν strictly increases for one λ, because σ_* of a later jump is ≥ n⁴/t_{i+1}; ≤ log_2n+1 ≤ 2L marks; total ≤ C L³n^{9η}nρ | ok |
| (7.2), (7.3) | Lemma 6(a),(b) with disjoint ranges; number of sparse ranges ≤ C(η)n^{9η}L²(nρ+1) | ok |
| (7.4), (7.5) | Σ_{i≥2}D^up(t_i) ≤ u(r_1) by telescoping; top scale by (4.1); absorption of u(r_1)/2 is legitimate because u(r_1) ≤ 6n is finite | ok |
| Size of n_0 | all conditions are "n^{cη} ≥ C(η)L^k", "e^{X/2} ≥ n^k" or "n ≥ n_1"; n_0 depends on δ, η only; X = max{n^δ, A([n^{1−δ/2}])} is a number fixed by n and δ before the proof starts: no circle | ok |
| Section 8 | log^s for s < 1 and failure for s > 1: the short arguments are correct | ok |

## 2. Issues

Fatal: none found. To be fixed (gap in the logic): none found. Cosmetic, with complete text:

1. *Two thresholds.* The bracket in Section 3 uses 6n_0 ≤ n^δ. So Proposition 0 holds for n ≥ n_0' := max{n_0, (6n_0)^{1/δ}}, where n_0 is the threshold of the claim. Write n_0' in Proposition 0 (n_0' depends on δ, η only; nothing else changes).
2. *Lemma 8, hypothesis θ ≤ U−1.* Add in Section 7: "In (J) θ = D/4 and U ≥ D ≥ C_7L ≥ 2, in (J') θ = D_1/4 and U ≥ D_1 ≥ C_7L ≥ 2; so θ ≤ U/4 ≤ U−1."
3. *(6.3), sign of u(a'/2).* (6.2) contains u_+. Add: "If u(a'/2) < 0, then u_+(ae^{−Y−1}) = 0 and (6.2) gives D_1 ≤ U ≤ 16n^{−η}D_1+2n^{−η}D^up, which is also a contradiction."
4. *Ch(r_1)* is #Λ, which is ≤ n (the text writes "= n" in (5.1)). Only the upper bound for M_j(G) uses it, with #Λ on both sides.
5. *(5.8).* The set B of Lemma 2 is Bad' ∩ I*, a union of intervals of Grid, because I* is one.
6. *(7.1).* Besides the ≤ 4nL²/N_* jumps of type (A) there may be one of type (B); the count in (7.3) is not affected.
7. *Corollary.* It should be stated as "Theorem LF1 + Theorem R ⇒ β* = 1", since Theorem R is proved elsewhere. Quotation and use are correct: (LF') is applied with I = 5W, W = I/5; F is nondecreasing; densities up to 3/500 < 1/100 occur.
8. *Credit.* Quote F. Nazarov, "Complete version of Turán's lemma for trigonometric polynomials on the unit circumference", Oper. Theory Adv. Appl. 113 (2000), 239–246: ‖p‖_{L^q(𝕋)} ≤ e^{A(n−1)μ(𝕋∖E)}‖p‖_{L^q(E)}, 0 ≤ q ≤ 2, μ(E) ≥ 1/3. This is the global, periodic form of the linear law; Theorem LF1 is a local form for real frequencies (sup norm, middle fifth, loss n^ε).

## 3. Deciding points, own derivation

**3.1 Lemma 2.** Normalize l = 1; let v < κ/32, B' = β-neighbourhood of B, |B'| ≤ 3v. (i) In J' = [x_0,x_1] the reproducing kernel of the span Ex of the exponentials of P satisfies K(x,x) ≤ C min(q³, q/dist(x,∂J')) (Lemma 1). Averaging the end points over intervals of length κ/4 gives ∫_{B'∩J'}K ≤ (C/κ)qv log(eq) =: t. So the form ∫_{B'∩J'}|g|² has k ≤ min(q,2t) eigenvalues > ½, and on a space V_1 of codimension k one has ∫_{J'}|g|² ≤ 2∫_{J'∖B'}|g|². (ii) With τ = β/(2k+2) some combination G = Σ_{i≤k}b_iP(·+iτ), Σ|b_i| = 1, lies in V_1; off B' it is ≤ 1, because all shifts are < β/2; hence |G| ≤ Q_0 = C(q/κ)^{1/2} away from ∂J', *also on B'*. (iii) So on the progression x_*+τℤ through one component [a',b'] of B the numbers u_i = P(y_i) satisfy a difference equation of order k' ≤ k with right side ≤ Q_0, and ≥ k+1 consecutive "initial values" ≤ 1 on each side, because the two neighbouring grid intervals are free of B. Factoring b(z) and solving the first-order equations from the left for zeros |z_h| ≤ 1 and from the right for |z_h| > 1 costs a factor ≤ 2M per zero, where M ≤ 6(k+1)/β is the number of steps. So log|P(x_*)| ≤ k'log(2M)+log(1+Q_0) ≤ (k+1)log(Cq/(κβ)). The proof is correct. The solidity of B is used twice: |B'| ≤ 3|B| and the free neighbouring intervals; for general measurable B this proof does not work, and the lemma is not used for such sets. The loss log(1/β) is the price for one degree of freedom, not for one point of B.

**3.2 The cancellation of Z in Section 5, with all factors.** Suppose D > n^{6η}X(ρCh+1), D^up < n^ηD. Level j, Z = 2^{j+1}X, windows h = n⁸e^{−2Z}r.
 *Gain.* Order of a block of level j on 5Q: κ ≤ 2(D+D^up+6L)/Z+1 ≤ 4n^ηD/Z (as Z ≤ C(η)X < D). So q = κM_j ≤ 4n^{2η}(D/Z)M_{j+1}, and with g = D/(16K_0)
 1/d_* ≤ 100+4qX/g ≤ 100+256K_0n^{2η}(X/Z)M_{j+1} ≤ C K_0 2^{−j}n^{2η}M_{j+1},
 v ≤ 12C_5ρ/d_* ≤ C K_0 2^{−j}n^{2η}ρM_{j+1}.
 *Loss.* Lemma 2 with β = h costs log(C_2a_Sl/(κ_bh)) ≤ 2Z = 2^{j+2}X (the factor n⁸ in h absorbs a_S ≤ n², C(η)). Hence v·(loss) ≤ C K_0n^{2η}ρM_{j+1}X: the factor 2^j, i.e. Z, cancels; the text does not even need this, since Z ∈ [2X, C(η)X].
 *Result.* With 1/κ_b = 8K_0/w ≤ C(η), log(ea_S) ≤ 2L, a_S ≤ 5n^ηD/X+ch_S:
 (C_2/κ_b)(a_Sv log(ea_S)+1)·2Z ≤ C(η)L[ n^{3η}ρM_{j+1}D + n^{2η}ρX M_{j+1}ch_S ] + C(η)X.
 First term: M_{j+1} ≤ 2N_* = 2n^{−9η}/ρ gives ≤ C(η)Ln^{−6η}D. Second term: S tame, M_{j+1}ch_S ≤ n^ηCh, gives ≤ C(η)Ln^{3η}ρXCh ≤ C(η)Ln^{−3η}D. Third: ≤ C(η)n^{−6η}D. The sum is ≤ g/8 = D/(128K_0) for n ≥ n_0(η). Correct; the worst power is n^{−3η}, so there is room.
 *Where the recursion enters:* only in "q·d_Q·X ≤ g/4 and X ≤ g/4" on good windows, with A(q) ≤ X, q ≤ 2C_7n^{1+η}L/X ≤ n^{1−δ/2}. In this bound D cancels (few large blocks of high order, or many small blocks of low order), and this is why one gains a power n^{−δ/2} in the number of terms in every case.

**3.3 Jumps (Lemma 8, (7.1)).** Situation: at scale r at least N_* = n^{−9η}/ρ blocks, separated by > σ_*, are big (≥ e^{U−θ}) and have ≥ θ/(C_7L) elements. Choose the dyadic size 2^ν that occurs most often (≥ K/(2L) blocks). For a block S of this size let S''(σ) ⊇ S grow with σ. As long as #S''(σ) < 2^{ν+1}, the typical point sees it: |p_{S''}(x)| ≥ e^{−C2^νL}·e^{U−θ}, and Lemma 3(a) at x with radius n⁴/σ transfers this to p: u_+(n⁴/σ) ≥ U−C_82^νL (θ ≤ C_7L2^{ν+1} is used here). So one may go down to r'' = n⁴/σ^*, σ^* = the *last* doubling time in Pop, at the price C_82^νL, and at that time *all* S in Pop have doubled: ≥ K2^ν/(2L) frequencies are marked. For one λ the values ν of its marks increase strictly, because the next jump starts with σ_* ≥ e^{2X}/t_{i'} ≥ n⁴/t_{i+1}. Hence Σ2^ν ≤ (2L)²n/N_*, price ≤ 4C_8L³n/N_* = 4C_8L³n^{9η}·nρ. Correct. The factor n^{9η} is the price for allowing "< N_*" blocks in Proposition 9.

**3.4 Long ranges (Prop. 10).** Without it the terms "+1" in Prop. 9 would cost X per scale, and the number of scales is not bounded; so this step is essential. Mechanism: on a range [b,a] where at most c_0/ρ frequencies have a doubling block, all relevant blocks (< N_*) are, up to c_0/ρ frequencies, single blocks of Part(e^{Y/2}/a), so p is on B(ae^{−Y}) a sum of ≤ 5n^{8η}N_*+c_0/ρ ≤ 2c_0/ρ terms (order κ_Y ≤ 5n^{8η} per block because Y = n^{−7η}D_1). For so few terms the density C_5ρ of H at x is below the threshold 1/(64q_1) of Lemma 1(a): p is ≤ e^{U−D_1/5} already on B(ae^{−Y}/2). So at least D_1/5 of the total fall D_1 happens within the first Y+1 units of log-scale, whereas Prop. 9 allows only ≤ 4mn^{6η}X+2n^{−η}D^up ≤ 16n^{−η}D_1+2n^{−η}D^up there. Contradiction unless D_1 ≤ C_9(n^{8η}X+n^{−η}D^up). I checked the cases kX ≤ Y+1, Rel' empty, u(a'/2) < 0, u(b) < 0 separately. c_0 depends only on C_5, not on C(η). Correct.

**3.5 Budget.** Cost ≤ [jumps] C L³n^{9η}·nρ + [dense] C(η)L n^{6η}X(nρ+1) + [sparse] (number ≤ C(η)n^{9η}L²(nρ+1))·C_9n^{8η}X + ½u(r_1). So T_0 ≤ C(η)L³n^{17η}X(nρ+1) ≤ n^{19η}X(nρ+1). Exponents used: 6η (Prop. 9), 9η (N_*), 8η and 7η (Prop. 10). Conditions: 3η < 9η and 3η < 6η ((5.8), first and second term), X ≥ n^{3η}C_7L ((5.1)), 6η < 7η ((6.2) with Y = n^{−7η}D_1), κ_Y ≤ 5n^{8η} and 8η < 9η (order q_1), 9η+8η = 17η < 19η (sum). They are compatible.

**3.6 No circle.** A is defined for all n at once and is finite by (TN). In the proof for n only the number A([n^{1−δ/2}]) enters, through X; constants C, C_i are absolute, C(η) depends on J_0 = ⌈1/η⌉ and w ≥ η/48. n_0(δ,η) is chosen after them. The iteration uses k(δ) steps with η = δ/(100k), and the last value is estimated by (TN), not by the theorem.

## 4. Numerical attacks (programs and logs in n133_B_audit_code/)

*Method.* For a symmetric spectrum with n frequencies V = max log|p(0)| under |p| ≤ 1 on I∖H is a linear program (I = [−1,1], 900–1600 grid points, orthonormalized basis). The hole set H of density ρ is optimized by swaps guided by the dual solution, started from an interval, periodic holes, Cantor dust, random points. ρ = 0.02–0.1 (larger than 1/100, to reach large nρ).
- *Fixed spectra* (lf1_families.py): polynomials, progressions, random, lacunary, Cantor sums with 3 and 4 scales, two-scale products, blocks × polynomials (degree 3–27); n ≤ 81, nρ ≤ 8.1. V/(nρ) ≤ 1.24, V/(nρ+1) ≤ 1.10; multi-scale spectra give *less* than progressions.
- *Adaptive spectra* (lf1_greedy.py): frequencies chosen greedily for Cantor dust, periodic holes on one, two, three scales, geometric accumulation, then H re-optimized: V/(nρ) ≤ 1.73 (single hole), ≤ 1.03 for all multi-scale sets.
- *Extremal family* (lf1_scaling.py): progression with period slightly above |I|/2 and one hole: V/(nρ) = 2.23, 2.62, 2.76, 2.85, 2.90 for nρ = 1.05, …, 6.05: linear, limit ≤ π; full period |I|: limit π/2 (the known extremal value for trigonometric polynomials).
- *nρ ≈ 1:* p = Σe(λ_jx) with random λ_j: log(sup/quantile_{1−1/n}) = 0.88, 1.37, 1.92, 2.50 for n = 16, 64, 256, 1024, i.e. ≈ ½log n − ½log log n. So A(n) ≥ c log n, and the factor n^ε in Theorem LF1 cannot be replaced by a constant.
- *Lemma 2* (lemma2_test.py; intervals, periodic, Cantor, geometric unions of grid cells; 22 spectra, q ≤ 51): log sup ≤ 0.06·(qv log(eq)+1)·log(q/β); number of relations k ≤ 1.4·qv log(eq). No violation.
No sign of superlinear growth. At these sizes (n ≤ 121) a factor n^{ε} cannot be excluded or confirmed; the tests exclude only a visible failure such as (nρ)² or n√ρ.

## 5. Does it answer the question; novelty and credit

(1) *The question of the sheet* is: determine β*, the infimum of the β with C(E,Λ) ≤ exp{B(R,β)/μ(E)^β} for all Λ ⊂ ℤ with R(Λ) ≤ R; is β* = 1? The source gives 1 ≤ β* ≤ 2. Theorem LF1 together with Theorem R gives log C(E,Λ) ≤ C(ε)(R/μ(E))^{1+ε} for every ε > 0, hence β* ≤ 1, and with the lower bound of the source (Mandelbrojt) **β* = 1**. This is a full answer to the printed question. The second question (best s for uniform log^s(1+1/|f|)-summability): every s < 1 is admissible and no s > 1 is (Section 8, checked); the end point s = 1 is not decided. Not decided either: whether a power of log can replace n^ε (A(n) ≥ c log n is necessary for the local statement), and the exact dependence on R.
The dependence on Theorem R is essential: LF1 alone says nothing about infinite spectra. *Extra, not part of this audit:* while checking the quotation I read `part1_reduction_A.md` once completely and re-derived its estimates (exceptional subspace, Lemmas A, B, C, transition to windows, conclusion); I found no error. This does not replace the audit of that text.
(2) *Plausibility from the literature.* For integer frequencies on the full circle the law "exponent ≤ A(n−1)·μ(𝕋∖E)" is Nazarov's theorem of 2000 (L^q, q ≤ 2). LF1 is the analogue for real frequencies on an interval, away from the end points; near the end points it is false (Chebyshev polynomials: n√ρ), and the proof uses the margin 5W in an essential way. So the theorem does not prove too much.
(3) *Novelty* (short search, 29 December 2026: arXiv and web for Nazarov, Zygmund class, Turán lemma, small exceptional sets, Logvinenko–Sereda with lacunary spectra): published quantitative versions have the exponent 2 up to an ε (Nazarov 1993) or a logarithm (Kovrizhkin 2000/2003); the sheet of this project has the exponent 2 without loss; Saucedo and Tikhonov (arXiv:2603.21950) treat thick sets on ℝ and give no dependence on the measure. I found neither a local linear Turán-type inequality for real frequencies nor an exponent < 2 for the whole Zygmund class. Lemma 2, the recursion in the number of frequencies and the charging argument are new as far as I can see. Credit to add: issue 8.
