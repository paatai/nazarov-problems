Curated by Paata Ivanisvili

# Hostile audit A — target `bm-common-approach` (problem N150 = P038-Q1)

Audited: `constructor_A.md`, md5 ca55d539436cbf6f8b97245ffa05ea06 (00:14 PT, 22 December 2026). The current file, md5 d3bf150fa4f1064f016aeb75ddeba596 (00:21 PT), differs from it only by one added line (line 19, on the provenance of Proposition 6.1): without that line the md5 is again ca55d539…, so the audit covers it. No `blind_*` file of this target was opened. Work: 22 December 2026, 00:20 PT – 00:40 PT.
*Independence.* I audited the parallel target `beurling-malliavin-common-method` before opening this one (report `audit_hostile_A.md` there, md5 032a0a6a2422cc0250c534c4c13472c6). I am not an author of either.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 3.1 (scale function), Lemma 3.3 | **VALID** |
| Lemma 4.1 (rising sun, measures with atoms) | **VALID** |
| Proposition 5.1, Theorem A′ | **VALID** |
| Proposition 6.1 (one-sided test with prescribed zeros) | **VALID** |
| **Theorem A** (both classes at once) | **VALID** |
| Theorem B (easy half of BM2) | **VALID** |
| Theorem H (multiplier theorem with prescribed zeros) | **VALID** |
| Theorem C (hard half of BM2 ⇒ BM1) | **VALID**; the implication itself is not new, see F2 |
| Theorem D (structure of admissible majorants) | **VALID** |
| Theorem E (majorants on ℤ) | **VALID** |
| Theorems F, G | **VALID**; same statements as Theorems 2(b), 3 of the parallel target (F: see F7) |
| Remarks 7.3, 13.1 | correct |
| "No BM1, no BM2, no multiplier theorem is used" | **CORRECT** |
| "No multiplier at all", "no function of small type occurs" (Ω = 0) | **NOT CORRECT as worded**, see F1 |

No fix in the mathematics. Seven fixes of wording and credit (Section 5).

## 2. The points named in the task

**(1) Hidden use of BM1, BM2 or a multiplier theorem in the proof of Theorem A.** None. The chain is: Lemma 4.1 (elementary) and Lemma 7.1 (elementary) give short families; Lemma 3.1 gives L; (2.5)–(2.8) are explicit; Proposition 5.1 is Fubini and Lemma 3.1(d); Proposition 6.1 uses the bounded conjugate function (T1) and Smirnov's theorem (T2). (T3) and Jensen's formula enter only B–H. The factor E(x) = ((e^{2πiax}−1)/(2πiax))^K in Proposition 6.1 is an elementary multiplier: it turns a bound C(1+|x|)^{C_2} into decay. It is no form of the multiplier theorem, but it is a function of small type (F1).

**(2) The variable scale L(t).** Re-derived completely (Section 3). The delicate places are (3.3), where the factor θ_j must be carried through, the exponent ⅔ < 1 that makes the integral over N_2 converge, and the tails near 0 in (3.2). The order of the choices ε → B → A′ → ϑ → 𝓕 has no circle. For a function that is only Lipschitz the corresponding integral grows with the number of scales; I confirmed both facts numerically (Section 6).

**(3) Exact exponential type.** (6.1) gives O = c e^{2πiσ_1x}Ō and E = e^{2πiKax}Ē with Ka = σ−σ_1, so f = c e^{2πiσx}\bar f, and f ∈ H². Hence the spectrum is in [0,σ] exactly, for every σ > D*(Λ). The threshold is not lost in constants because ∫b = π exactly and, by (B) of Proposition 5.1, the bracket is ρ(π+O(ε)), not Cρ. Theorem B shows that the threshold is right.

**(4) D*(Λ) versus the usual density.** D* is defined by long families of disjoint intervals. This is the exterior Beurling–Malliavin density as in Makarov–Poltoratski (§1.1) and Poltoratski's survey, not an upper density: D*(ℤ_+) = 1, and D*(Λ) ≥ the upper density, with strict inequality possible. The source does not write out its definition; with its normalization BM(Λ) = R(Λ) = ½D*(Λ). Lemma 4.1 uses exactly the condition D* < ρ, for multisets without separation.

**(5) F and G against the parallel target.** Same hypotheses, same conclusions; the cells, m_c, Ω^♭ and the local regularity condition are defined in the same way. The proofs are different: (F) duality in L²(I) and one pairing estimate in place of the finite recursion on trees; (G) one formula with the scale L in place of regularized cells. So these statements have two independent proofs, both audited.

## 3. Line-by-line check

**§2.** (2.1), (2.2): signs correct ((hu)′ = |D|u, |D|P_y = −∂_yP_y). In the cut-off argument |D|Ψ_R = O((1+s²)^{−1}) follows from the bounds for Ψ_R and Ψ_R″ alone (split r < 1, 1 < r < |s|/2, r > |s|/2). (2.5): branch of the root, residue at 0 and the boundary values −i√(x²−M²), +i√(x²−M²) recomputed; ∫β_M = π. (2.6), (2.7): correct, k ≥ log(1/|s|) for all s ≠ 0.

**Lemma 3.1.** (3.1): l_j > 1 forces 1+|c_j| > 20. (i)–(iii): ((20/21)(19/20))² = 0.82 ≥ ½. (iv) constants 8AA′/π and 4AA′²/π; their sum is ≤ 4AA′²ϑ². (v) three cases; (9/4)·16^{1/3} = 5.67 < 6. (vi) N_1: U is monotone, 1/(1−2Bδ) ≤ 1+4Bδ; N_2: 18/B and 36(A/A′)^{2/3}B^{−1/3}; N_3: (x−t)² ≥ (1+t²)/18. All correct, for every x ∈ ℝ. **Lemma 3.3:** quotient ≤ 4.1, resp. 9.3 ≤ 10.

**Lemma 4.1.** U is open although H jumps (H only jumps upwards and is right continuous). Claims 1–3 correct, also for U = ℝ. Atoms: a point of V carries no mass, because just to its left H is smaller. The passage from half-open intervals with end points in V to all Borel sets is correct. For Λ: every point lies in some I_j, isolated points in intervals of length 1/ρ, which are harmless for shortness.

**Proposition 5.1.** (A) sup over 3Ī_j against the mean over I_j by Lemma 3.3; disjointness is used. (B) L|Q′| ≤ C_0β_0(U)/L; |I_j| ≤ εL on I_j. Integrability: 2L(t) ≤ ⅜|t| for |t| ≥ 8/ε. Correct.

**Proposition 6.1.** hw_0 = π(n_Λ+[N])−πσ_1x+c_2: correct. (6.2): min(1,μ_0+2a_1τ) is split correctly; the gain ∫_0^εμ_0(x,τ)dτ/τ from (2.4) pays for ∫_0^εmin(1,μ_0)dτ/τ. (b): κ = pθπ/2 < π/2. Correct. This is a shorter form of the test verified for N151.

**Lemma 7.1, Theorems A′, A.** (7.1) with γ = δ²/(64K_0); at most two maximal intervals with |J| > 1+dist(0,J). (7.3): the budget is πρ+C_1(ρ+1)ε+C_0#Λ_0/L_* ≤ πσ′. (7.4): L(t) ≥ ¾L(x), k ≥ log 3 > 1. P_1*u ≥ ¼(L−1), L ≥ 16Ω−C. Correct. Remark 7.3 correct.

**§8.** Lemma 8.1: 2π and 40π recomputed. Lemma 8.2: three ranges of t, overlap 3. (8.1): (1/2π)∫πσR|sin| = 2σR. (8.2) and the choice of γ: correct. **Theorem H:** v is subharmonic because it majorizes log⁺|F| with equality on ℝ; (8.3) follows from (2.2) applied to −Ω; Harnack's factor ½; the maximal intervals exist and are short; Ω ≤ 4A_0|J_i|. Then Remark 7.3 with δ = 4A_0. Correct; for Λ = ∅ this is a complete short proof of the multiplier theorem.

**§9.** D*(Λ^i) ≤ 0.6621σ_1; the family of those K_j that are met by a relatively long J_n is short because Σ|K_j|² ≤ 2N(N+2)|J_n|² for each n. 2dR−2−log(dR) ≥ dR for dR ≥ 4. Correct.

**§10.** (ii)⇒(i): L(λ) ≥ 15ℓ(x); the cases |x−λ| < 1 and ≥ 1; the compact set X. (i)⇒(ii): (10.1) by the area mean over B(x′,3r) and Jensen's formula; ℓ_0 ∈ L¹(P); the restriction |b_j| ≤ 4ℓ_0(a_j); Step 4 with 1−τ−τlog(1/τ) ≥ 1−2√τ. Correct.

**§11.** (R1)–(R3); #(S∩K) ≤ #(S_0∩K)+6κ|K|; the counting estimate with C_3 = (16σ_1+1)/log 2; Lagrange's formula at N_Q+1 integers; the order of the choices B → L, T → A_1 → T′. Correct. The equivalence with the number D(ω) of the sheet is right.

**§12.** Proposition 12.1: ĉ ⊂ 3c̄, L(t) ≥ 8|c| on ĉ. Lemma 12.2: weak compactness, sign of ν, both Fourier identities (4π²∫|ξ||Ĝ|², factor 2), the constant 4, the reflected extension. Theorem F: absorption 16θ²−2θ². Theorem G: (12.4), masses 25h, 3hP_h. Correct.

**Remark 13.1.** O·B_1·E and its reflection O·B_2·E are in H²; correct. (It is not claimed that D*(m_Λ) equals the density of the points 1/Re(1/λ).)

## 4. What the source asked, and the status

*The question* ([MNH], §3.3, pp. 728–729, checked in the source): after deriving the hard half of BM2 from a function of the Cartwright class and the multiplier theorem, the authors note that this is again an admissibility problem, for ω = χ_{ℝ∖Λ}, that BM1 enters "only in an indirect way", and write: "It would be interesting to find an approach to the admissibility problem suitable for the two classes of majorants, either positive as in Theorem BM1, or vanishing on a discrete set as in Theorem BM2." The sheet makes this precise: *find a single method for both classes; in particular a proof of the hard half of BM2 that does not pass through BM1 or the multiplier theorem.*

*Is it answered?* Yes, completely in the sense of the sheet. Theorem A treats e^{−Ω}χ_{ℝ∖Λ} by one formula for one function u; Ω = 0 and Λ = ∅ are the two theorems, with the sharp condition σ > D*(Λ) in the first case (Theorem B) and every σ > 0 in the second. Neither theorem is used to prove the other. Theorem D adds that, up to an arbitrarily small increase of the spectrum, products of the two classes lie below every admissible majorant, so "the two classes" are in this sense all there is. Since the source asks for an approach and not for a statement, that the answer is satisfactory is a judgement; I see no reading of the sentence that is not covered.

**Proposed status: SOLVED (answer: yes)**; `progress: full`, `result: solved`. Not part of the question and open: the critical value σ = D*(Λ); a criterion in terms of an arbitrary majorant that is not smoothed; model spaces, several variables.

*Which text for the record.* Theorem A is the same statement as Theorem 2(a) of the parallel target, which has passed both checks. So the statement has two independent proofs. The present proof is the better answer to the question (one formula, one lemma on short families).

## 5. Required fixes (wording and credit)

* **F1 ("no multiplier").** Status paragraph, Remark 9.1, §14 item 1, the sheet text and `MAIN_READY.txt` say that for Ω = 0 "no function of small type", "no multiplier at all" and "no auxiliary zeros" occur. Not so: E in Proposition 6.1 has its spectrum in [0,σ−σ_1], and f has extra zeros at the jumps of [N] (Remark 6.2). Write: "the multiplier theorem is not used; the only auxiliary function of small type is the elementary factor ((e^{2πiax}−1)/(2πiax))^K, which produces polynomial decay; the auxiliary term dt is absent".
* **F2 (Theorem C).** B. N. Khabibullin, *Completeness of systems of exponentials and uniqueness sets* (Russian), 3rd ed., Ufa, 2011, p. 41, states without proof that the multiplier theorem "can itself be derived, with some abridgement, from the theorem on the radius of completeness". By Koosis' equivalence this contains BM2 ⇒ BM1. So the verdict must read: implication known (stated by Khabibullin), complete elementary proof new as far as we can tell.
* **F3 (Redheffer's question).** Add: Redheffer (Adv. Math. 24 (1977), after Theorem 78) thought it "doubtful that an elementary proof … will be found"; Khabibullin (2011, p. 41) says that no proof of the theorem on the radius of completeness without the multiplier theorem was known and that Redheffer had posed the problem of an elementary direct proof. Theorem A with Ω = 0 answers it for real Λ, Remark 13.1 indicates the complex case.
* **F4 (test).** "This is the real-variable test of the source (its Theorem 1)" and, in the sheet text, "The test is Theorem 1 of [MNH]" are inaccurate: Theorem 1 there assumes ‖(hΩ)′‖_∞ < πσ. The one-sided form, with (2.4) as compensation, is Theorem C of `targets/beurling-malliavin-real-variable` (N151). Write "a one-sided form of the test of [MNH, Theorem 1]; see N151".
* **F5 (closest known steps).** Name the "little multiplier theorem" (Koosis, *The Logarithmic Integral II*, X.B.2; Makarov–Poltoratski, §4; Poltoratski, CBMS 121, p. 99): for σ > D*(Λ) a function of the Cartwright class that vanishes on Λ. Theorem A′ with Ω = 0 is its one-sided form with u ≥ 0. Also a dual criterion for a majorant and zeros together: B. N. Khabibullin, F. B. Khabibullin, Lobachevskii J. Math. 42 (2021), 800–810 (arXiv:2012.12660).
* **F6 (Koosis 1994).** The description of Koosis' construction is correct (his (18), (19), §4). Say that his function is a superharmonic majorant in ℂ and that the proof uses the Ahlfors–Carleman estimate (it is said in §15, not in the sheet text).
* **F7 (Theorem F).** M occurs in the hypotheses only. Add the factor (1+|x|)^{−M} to the pointwise bound, or delete M.

## 6. Numerical checks (evidence only; `code_audit_A/`)
* `kernel_and_scale.py`: (2.5) against Gaussian test functions, error ≤ 2·10^{−9}; (3.3), (b), (3.2) on 300 random families: ratios 0.13, 1.82, 0.25 of the claimed bounds; (d) for 5–28 geometric scales accumulating at one point: excess ≤ 0.011, while a function that is only Lipschitz has excess 0.05, 0.39, 1.09, 1.64.
* `rising_sun_bracket.py`: Lemma 4.1 against the definition of U, 80000 tests, no disagreement; the bracket for heavy-tailed multisets of density exactly 1 (multiplicities up to 10³): g/π ∈ [0.977, 1.028] for A′/A = 30, [0.998, 1.002] for 300, [0.999, 1.001] for ε = 1/32. (A first run gave larger values; the window was then smaller than L and my far field was wrong. The recorded run uses the exact tail.)
* `theorem_C_check.py`: the constants of §9, §10 Step 4, (12.4) and of Lemma 8.1.

## 7. Novelty and accepted wording
Theorem A: statement known (product of two functions), **proof new as far as I can tell**, jointly with the parallel target. Theorem H: statement known in the same way, proof new as far as I can tell. B: known. C: see F2. D: new as far as I can tell (the known parametrization of Baranov and Havin is an existence statement with a free integer valued function). E: statement from the sheet, direct proof new as far as I can tell. F, G: as in my audit of the parallel target. Literature: the searches listed there, and further ones for Theorems C and D; Koosis 1994 checked.

Accepted for the sheet: the text of §17 with F1–F7, and the sentence: "The question asks for a method. We regard it as answered, because one formula treats both classes and their products, with the sharp condition σ > D*(Λ), and neither BM1 nor the multiplier theorem is used."
