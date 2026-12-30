Curated by Paata Ivanisvili

# Hostile audit: targets/one-sided-distribution-4B/constructor_B.md (N130)

**Verdict: Theorem B VALID, Theorem C VALID, Corollary D VALID.** No fatal issue, no necessary fix, four cosmetic points (Section 5). Object: constructor_B.md, md5 60ef992d23763e35dacc0953a558aa27. Started: 30 December 2026, 00:23 PT. Finished: 30 December 2026, 00:34 PT.

I read the proof line by line and derived every step again. I did not open the statements file for the blind reconstruction, any blind report on this text or any other audit of it. I read the constructor's log only by a search for doubts, after the audit of the proof.

## 1. Claims and verdicts

| claim | verdict |
|---|---|
| Theorem C (corners, M' = M exp(−C_1(1+(ab)^{1/2}))) | VALID |
| Theorem B, second form (liminf of (1+A(M))(1+B(M))/log²M is at least c_*) | VALID |
| Theorem B, first form (factor exp(exp(C_*(ab)^{1/2}))) | VALID, follows from the second form |
| Corollary D (1/p+1/q < 2) | VALID |
| Remark at the end of Section 7 (what is counted) | correct in outline |
| Section 9, third and fourth item (heuristics on question (c)) | not checked, not used in the proofs |

All constants are absolute. Only the measures of E and Σ enter. The proof uses the corona theorem for sequences and standard facts on H², and no other result of this project.

## 2. Table: step, what was checked, result

| step | what I checked | result |
|---|---|---|
| Section 2 | signs of the half-planes; symmetry (2.1); (2.4); modulus of φ on the two half-lines; (2.6) from Trent, Theorem A, n = 1: 2(2√e+2√2e) = 21.97, and 44δ^{-2}log(1/δ) ≤ (44/e)δ^{-3} = 16.2δ^{-3} | correct |
| Lemma 1 | covering of multiplicity 2; 20c_d/π = 6.37c_d | correct |
| Lemma 2 | arcs at 0 and at infinity, τ → 0, orientation, factor √2 | correct |
| Lemma 3 | q_0 = 1; σ'/(1−σ') ≤ 2σ; Fejér means | correct |
| Lemma 4 | W ≤ 2/r + log 2 for r ≥ 2 | correct |
| Proposition 5 | (4.1) with E' only on the left of 0 and g_b living on E' ∪ R_+; mean of ω_z(e_L) ≤ 1/128; δ² < 1/e for m ≥ 10; duality; 441e^{-15m/16}; 0.93·15/16 − 1/4 = 0.6219 | correct |
| Lemma 6 | ω(R_+) = 1/4 on the ray, 1/4 + 0.07 = 0.32; hypotheses stay true after the translation because T, S < 0 | correct |
| Proposition 7, Steps 1 to 4 | f_2 = f 1_{(T',∞)} + P_{<S}u' − P_{<S'}f has norm ≤ 2; P_{<S}h = 0 | correct |
| Proposition 7, Step 5 | 0.6·0.68 = 0.408 > 1/3; T' = −∞ or S' = −∞ allowed | correct |
| Proposition 8 | 2/(πK_0) = 0.032 < 1/20; modulus of w on the triangle; 800πbl ≤ m/10 with l the length of J; (d,∞) seen with at most c_e/(2π) = 0.016; 0.91·0.95 − 0.1 = 0.7645; 0.76·0.68 = 0.517 > 1/3; (b) through f^# with a and b exchanged | correct |
| Lemma 9 | each round passes at least α_0 of E and adds at most two points; type (B) is never the last step; the length of J is ≤ 200a ≤ c_e·2000a | correct |
| Theorem C, induction | (i,j) uses only (i+1,j) and (i,j+1); both are available with 3^{1−n}M; m ≥ M_* ≥ m_0 + 6·10^6 ab; depth N+N' ≤ 1024(ab)^{1/2}+2 | correct |
| Theorem C, decomposition | g = f_1 − P_{<S}f; h = P_{≥S}u + P_{<S}f | correct |
| Theorem B, second statement | a_k, b_k ≤ log²M_k also if A or B stays bounded; M_k' ≥ M_k^{1/2}; −T_k, −S_k → ∞ but at most 3000 log²M_k; harmonic measure ≥ y_k/(8X_k); ε_k → 0; contour shift for κ | correct |
| Theorem B, first statement | (1+a_k)(1+b_k) ≤ 2a_kb_k; 2/9 < 1/2 | correct |
| Corollary D | θ = (1/p+1/q)/2 < 1; f* ≤ Φ | correct |

## 3. Order of the constants

c_d = 1/100, c_e = 1/10, K_0 = 20, c_0 = 2^{-16} are numbers. Then come the constants C of Lemma 2, (2.6), Proposition 5, Lemma 6. Then m_0 (Propositions 7 and 8). Then α_0 = (c_0a/b)^{1/2}, β_0 = (c_0b/a)^{1/2} and N, N' ≤ 512(ab)^{1/2}+1. Then C_1, which needs C_1 ≥ 1024 log 3 + 2 log 3 and exp((C_1−1130)(1+s)) ≥ m_0 + 6·10^6 s² for s = (ab)^{1/2}. Then c_* = (4C_1)^{-2} and C_* = 3c_*^{-1/2} = 12C_1. No circle; none of them depends on f, E, Σ, a, b.

## 4. The points that decide (own derivation)

**(i) The corner step.** Let ε = e^{-m}, u' = f 1_{(-∞,T')}, r_1 = P_{<S}u', r_2 = P_{<S'}f. Given are only ||r_1|| ≤ ε and ||r_2 1_{(-∞,T)}|| ≤ ε; r_2 may be large on the right of T. Put f_2 = f − P_{≥S}u' − r_2 = f 1_{(T',∞)} + r_1 − r_2.
In frequency: on (−∞,S) the term P_{≥S}u' is invisible, so f_2^ = f^ 1_{(S',S)} there, exactly. In space: on (−∞,T) we have f_2 = f 1_{(T',T)} + O(ε). So f_2 sees only E' = E∩(T',T) and Σ' = Σ∩(S',S), and ||f_2|| ≤ 1+ε, because P_{≥S'} is a contraction. Proposition 5 gives ||P_{<S}(f_2 1_{(-∞,T)})|| ≤ Cε^{0.6}.
Back: f 1_{(-∞,T)} − f_2 1_{(-∞,T)} = 1_{(-∞,T)}P_{≥S}u' + O(ε), and P_{<S}(1_{(-∞,T)}P_{≥S}u') = −P_{<S}(1_{(T,∞)}P_{≥S}u') = P_{<S}(1_{(T,∞)}r_1), because u' = 0 on (T,∞). This is O(ε). So the first half of S(T,S) follows from the first half at (T',S) and the second half at (T,S'). The second half follows from Lemma 6(a), because S is a sparse point of Σ.

**(ii) The count.** Let m(i,j) be the level at (T_i,S_j). The steps give m(i,j) ≥ (1/3)min(m(i+1,j), m(i,j+1)), with m = M on the two outer sides, where both functions are 0. So m(0,0) ≥ 3^{-(N+N')}M. A corner is used by two successors, but this costs nothing. With α_0β_0 = c_0 the sum a/α_0 + b/β_0 is at least 2(ab/c_0)^{1/2}; the choice in the text is the best one.

**(iii) Proposition 5.** g φ is almost in H²(C_+), where φ is outer with |φ| = e^{-m} on R_+. Reason: for each period L, g − P_+U_Lg is small except on e_L ∪ R_+, and φO_L is at most e^{-m} there. The corona theorem writes every test function Ψ as a mean of O_Lv_L, with a loss e^{3m/64} only, because every z sees e_L with harmonic measure ≤ 1/64 for half of the L. Then the sharp cut at the sparse point 0 costs e^{m/4} from 1/φ on the ray arg z = 3π/4 and e^{0.07λ} from E'.

## 5. Issues with complete fixes

No fatal issue and nothing that must be fixed before the theorem is used. Four cosmetic points.

**C1 (Section 2, (2.6), credit).** "qualitatively to M. Rosenblum (1980) and V. A. Tolokonnikov (1981)" is not exact: both have the bound Cδ^{-4} ("A history of the corona problem", Fields Inst. Commun. 72 (2014), Theorem 5). New text: "due to A. Uchiyama (1980, unpublished), and with the bound Cδ^{-4} to M. Rosenblum (1980) and V. A. Tolokonnikov (1981)".

**C2 (Section 2, (2.6), self-contained form).** The text refers to another file for the step to countably many functions. Add instead: "Let Σ|g_j|² ≤ K² and ΣF_jg_j = 1 with bounded analytic g_j (corona theorem for sequences). Then v_j = g_jΨ has ΣF_jv_j = Ψ and ‖v‖ ≤ K‖Ψ‖." So the H^∞ theorem for sequences, with any bound Cδ^{-C}, is enough, and the half-plane is reached by a conformal map.

**C3 (word "equivalently" in MAIN_READY_B.txt; the main text says "More precisely", which is right).** The second form implies the first one. The converse does not follow directly: if A(M) stays bounded, the limit a → ∞ in the first form gives less. New text: "in the stronger form".

**C4 (Section 12, "Idea").** "there are only O(1+√ab) steps": there are O(1+ab) corners. New text: `A step costs a constant fraction of $M$, and a path of corners from $(-\infty,\cdot)$ or $(\cdot,-\infty)$ to the last corner has only $O(1+\sqrt{ab})$ steps.`

**Optional addition (borderline case of Corollary D).** Let 1/p+1/q = 2, Φ(t) = O(exp(−e^{Bt^p})), Ψ(t) = O(exp(−e^{B't^q})) with B, B' > 0 and B^{1/p}B'^{1/q} > C_*². Then f = 0. Proof: take a = (s/B)^{1/p}, b = (s/B')^{1/q}. Then C_*(ab)^{1/2} = ϑs with ϑ = C_*(B^{1/p}B'^{1/q})^{-1/2} < 1, and α_f(a)+β_f(b) ≤ 2exp(−e^s) for large s, as in the proof of Corollary D. So exp(exp(C_*(ab)^{1/2}))(α_f(a)+β_f(b)) ≤ 2exp(e^{ϑs}−e^s) → 0. The condition is invariant under dilations.

## 6. Tests of the statements on examples; is the exponent 1/2 sharp?

**Examples for Theorem B.** Write Π(M) = (1+A(M))(1+B(M)).
- Gaussian: A(M)B(M) = (1+o(1))M/π.
- The best known examples (companion paper on sharp constants: every admissible C in e^{Cab} is ≥ 4π²) have liminf Π(M)/M ≤ (1+δ)/(2π²), for every δ > 0.
- f in H²(C_+), f ≠ 0: B = 0. Jensen's inequality for the outer part of f at the point iA(M) gives M/4 ≤ C_f + o(A(M)), so Π(M)/M → ∞.
- Smoothed combs with Gaussian profiles (R√M teeth of width δ√M in x, √M/δ teeth of width √M/R in ξ): Π(M) is of order M².
All of them satisfy Π(M) ≥ cM, far above log²M. None contradicts the theorem.

**Example for Theorem C.** A wave packet at (−r,−s) with r > A_0+200a+a, s > B_0+200b+b and a = b ≥ 2 has M = (π/4)ab, and (1.2) fails with M' ≥ 1. So a lower bound of the size cab for M is necessary; the theorem needs M ≥ exp(C_1(1+(ab)^{1/2})), which is larger.

**Is the exponent 1/2 sharp? Not by any known example.** An example would need Π(M_k) = O(log²M_k), and every known example has Π(M) ≥ cM. If (a) has a positive answer, 1/2 is far from the truth. The exponent is the limit of the method only: a chain of cut points with |E_i||Σ_j| ≤ κ has a/α+b/β ≥ 2(ab/κ)^{1/2} steps, and a step with the relative loss Cκ^{1/2} (this is what Lemma 3 and the corona step give for small κ) leaves the total loss exp(−C(ab)^{1/2}) for every κ. For the multiplier and for the corona step I checked this size of the loss (best period L = (|E_i|/|Σ_j|)^{1/2}); for the sharp cut, which then needs sparser cut points and a flatter ray, only in outline.

**Numerical attempt to refute the steps** (folder n130_B_audit_code; finite Fourier transform, N = 256, 512, 1024; exact supremum over all f up to a factor √7; ε = 10^{-2} to 10^{-6}; f is required to be small also near the outer ends, to exclude wrap-around).
- Corner step, |E||Σ| = 8.25, intervals on the far left: without corner data the supremum of ‖P_{<S}(f1_{(-∞,T)})‖ is 1.0 for ε ≥ 10^{-4} (wave packets); with the two corner data it is 0.87ε for all ε. Random sets, |E||Σ| up to 22: also at most 0.95ε.
- Dense step, b|J| = 0.12, 0.25, 0.5, 1: supremum 1.0ε, 1.3ε, 1.9ε, 3.9ε. So it grows with b|J| and not with a power of ε.
No contradiction. The model shows a constant factor where the proof loses a power; this proves nothing, but it fits the expectation (a).

## 7. The external input (corona theorem) against the literature

Used: F = (O_L)_L with values in L²((L_0,2L_0),dL/L_0), 0 < δ² ≤ ‖F(z)‖² ≤ 1 in C_+, δ² < 1/e; every Ψ in H² is the mean of O_Lv_L with ‖v‖ ≤ 17δ^{-3}‖Ψ‖.
Literature: Trent, J. Funct. Anal. 189 (2002), Theorem A (publisher's page opened): if ε²I ≤ F(z)F(z)* ≤ I in the disc and 0 < ε² < 1/e, then T_FT_F* ≥ (2C ε^{-n-1} log ε^{-2n})^{-2}I with C = 2√e+2√2e. For n = 1 this says: every Ψ in H² has the form ΣF_jv_j with ‖v‖ ≤ 21.98 δ^{-2}log δ^{-2}‖Ψ‖ ≤ 17δ^{-3}‖Ψ‖. It is stated for finitely many functions, with a bound independent of their number; "the case m = ∞ will follow from a routine argument".
That argument: put F^{r,n}(z) = (F_j(rz))_{j≤n}. By Dini's theorem Σ_{j≤n}|F_j(rz)|² ≥ δ_r² on the closed disc for n ≥ n(r), with δ_r → δ for r → 1. The solutions v^r are bounded in H²(D;ℓ²); take a weak limit; F(rz) → F(z) in ℓ² gives ΣF_jv_j = Ψ. The map Ψ → (Ψ∘κ)(κ')^{1/2} carries the statement from C_+ to the disc, and a real orthonormal basis of L²(dν) gives the integral form.
Second independent source: Treil and Wick, arXiv:1208.3410, (1.1), for sequences in H^∞ (see C2). The hypotheses are satisfied in Proposition 5: |O_L| ≤ 1, total mass 1, δ² = ½e^{-m/32} < 1/e for m ≥ 10. **The external input is used correctly.**

## 8. What changes in the questions (a), (b), (c) of the sheet

All three stay open: log²M is not a power of M. What changes are the known cases (sheet, md5 38c683de06ec1954128837e74f161b39, lines 144 to 146). Theorem B, Corollary D are the names of the new text.

(a) The factor. Old: `\emph{Known:} yes with $\exp(\exp(Cab))$ in place of $e^{Cab}$ (Theorem~U);` New: `\emph{Known:} yes with $\exp(\exp(C\sqrt{ab}))$ in place of $e^{Cab}$ (Theorem~B);` And "can $\log M$ be replaced by $M$?" becomes "can $\log^2M$ in Theorem~B be replaced by $M$?".

(b) Morgan type. Old: `yes for the majorants $\exp(-e^{Bx^p})$, $\exp(-e^{B'x^{p'}})$ (Corollary~V(2)).` New: `yes for the majorants $\exp(-e^{\varepsilon x^p})$, $\exp(-e^{\varepsilon x^{p'}})$ with every $\varepsilon>0$ (Corollary~D).` The condition on the constants disappears, because 1/p+1/p' = 1 < 2.

(c) Weakest form. Old: `yes for the majorants $\exp(-e^{\varepsilon x^p})$, $\exp(-e^{\varepsilon x^q})$ (Corollary~V(1)).` New: `yes for the majorants $\exp(-e^{\varepsilon x^p})$, $\exp(-e^{\varepsilon x^q})$, even if only $\frac1p+\frac1q<2$ (Corollary~D).` It is still enough for (c) to have M^{1−δ} for every δ > 0.

Theorem B contains Theorem U, even with every constant C_* > 0 there, because (ab)^{1/2} = o(ab); and Corollary D contains Corollary V without its condition on the constants. Theorem C does not contain Theorem R (Theorem 1.4 of the published paper): there the cut in ξ is at 0 and |T| ≤ 17a, here |S| ≥ 2000b and |T| ≥ 2000a. So Theorem R stays of interest.

## 9. Novelty and credit

(1) *The question of the source.* Nazarov asks what happens if the decrease in distribution is one-sided for both functions. Theorem B is a uniqueness theorem for this case without other hypotheses, stronger than Theorem U. It covers doubly exponential majorants, and it says nothing on the rates e^{-Bx^p} of Morgan's theorem. The status of the problem stays "partial".

(2) *Credit.* The periodic multiplier with q_0 = 1 is Nazarov's (1993, Section 2.5); the corona theorem over the period, the sparse cut points and the dense step are from constructor A (published paper). New are the two statements for corners, the transfer lemma, the induction over corners with depth N+N', and the end of the proof by a shift of size 1/|S|. Three web searches (29 and 30 December 2026) found no theorem with both conditions on half-lines except Nazarov's theorem on sets of finite measure, and no use of such an induction in this context. This is no proof of novelty.
