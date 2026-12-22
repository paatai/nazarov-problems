Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N127, direction (ii): uniform log-integrability of every order does not imply Λ(q) for q > 4)

File audited: `targets/lambda-p-direction-two/constructor_A.md`, md5 `e1aec1e07ada287697f533c7310b0286` (checked at the start and at the end; unchanged), with `code_A/`. Monday 21 December 2026, 15:28–16:00 PT.
Also read: `targets/ROLES.md`, the sheets N127 and N129, and, for the target `lambda-p-log-integrability`, `AUDIT.md` and `audit_hostile_A.md`. Not opened: `blind_statements_A.md` and every blind file of this target.
Scripts, outputs, sheet text and sheet patch: `code_audit_A/`.

## 1. Verdict

| Item | Verdict |
|---|---|
| Theorem 2 (small balls, uniform in the dimension r), Lemmas 1 and 2 | **VALID** |
| Corollary 2.1 | **VALID** |
| Lemma 4, Lemma 5, estimate (4.1) | **VALID** (the credit for Lemma 5 is incomplete: F1) |
| Theorem 1 (a), (b), (c), with Section 5 (gluing, coupling, Lemmas 6 and 7) | **VALID** |
| Direction (ii) of N127, for every p > 4 | **REFUTED** by Theorem 1, exactly as printed in the source (Section 3) |
| Remark 9 | **VALID WITH FIXES** (F3, one phrase) |
| Remark 10 (conditional on the missing lemma (ML)) | **VALID as a conditional statement** (F4, a citation) |
| Remark 11 | **VALID** (F2 adds one sentence) |
| Section 8 (literature) | **VALID WITH FIXES** (F1, F2) |
| Section 10 (sheet text) | **VALID WITH FIXES** (F5); replaced by `code_audit_A/n127_text.tex` and `code_audit_A/n127_sheet.diff` |

I found no fatal error and no gap in a proof. Every inequality in Sections 3–5 was re-derived by hand; the coupling claim in 5.3 was also proved a second time by a different argument (Section 4, item 11).

## 2. Fixes (all minor, with replacement text)

**F1 (missing credit for Lemma 5 and for the block structure of 5.1).** The set S = {(x,x²) : x ∈ 𝔽_{n^l}} written in base-n coordinates, with the same proof that sums of two points are unique, is due to D. J. Hajela, *Construction techniques for some thin sets in duals of compact abelian groups*, Ann. Inst. Fourier (Grenoble) 36 (1986), no. 3, 137–166, Remark 2.1.3 (and, for higher exponents, Section 5). He used it for Λ(4)-sets that are not Λ(4+ε)-sets in ℤ(p)⊕ℤ(p)⊕⋯, and he glued the finite sets on disjoint coordinate blocks (Section 5). His Proposition 3.1 is Lemma 4 for finite subgroups. In Section 8 replace "Lemma 5: (x,x²) is the classical Erdős–Turán construction (used by Rudin for Theorem 4.8); the thinning is elementary." by:

> Lemma 5: the graph of x² over a prime field is the Erdős–Turán construction used by Rudin for Theorem 4.8. The set S itself, the graph of x² over 𝔽_{n^l} in base-n coordinates, is due to Hajela (Ann. Inst. Fourier 36 (1986), no. 3, 137–166, Remark 2.1.3 and Section 5), who used it for Λ(4)-sets that are not Λ(4+ε)-sets in the group ℤ(p)⊕ℤ(p)⊕⋯, glued on disjoint coordinate blocks. The thinning to Hamming distance κr is the Gilbert–Varshamov argument. Lemma 4 is Rudin's argument for progressions (Theorem 3.5) for boxes; Hajela's Proposition 3.1 is the version for finite subgroups.

**F2 (novelty of "for all p > 2").** For 2 < p < 3 the statement "(c)_p does not imply (b)_q, q > 4" already follows from two known theorems. Rudin's set E of Theorem 4.8 with s = 2 has r₂(E,n) ≤ 2 (ordered representations), so unique unordered sums, so R(E) = 1; and it is not a Λ(q)-set for any q > 4. Nazarov's theorem ([N93, Theorem 3.6], stated again as Theorem 1 of his 1995 preprint, which I read) gives, for sets with R(Λ) < ∞, ‖f‖₂² ≤ exp{B(ε,R(Λ))/μ(E')^{2+ε}}∫_{E'}|f|²dμ for every E' of positive measure. With E' = {|f| ≤ e^{−v}} and ‖f‖₂ = 1 this gives μ{|f| ≤ e^{−v}} ≤ (B/2v)^{1/(2+ε)}, uniformly in f, so K_p(E) < ∞ for every p < 3. This pair is outside direction (ii), because q > 4 > p. In Section 8 replace "Theorem 1 (the answer to direction (ii) for q > 4): NEW AS FAR AS WE CAN TELL." by:

> Theorem 1: NEW AS FAR AS WE CAN TELL, in particular for direction (ii), and as one set that satisfies (c)_p for all p > 2 at once. For 2 < p < 3 and q > 4 the failure of (c)_p ⇒ (b)_q follows already from Rudin's Theorem 4.8 (s = 2) and Nazarov's bound C(E',Λ) ≤ exp{B(ε,R(Λ))/μ(E')^{2+ε}} for sets with R(Λ) < ∞ ([N93, Theorem 3.6]); this range is outside direction (ii), where q < p.

and add at the end of the first paragraph of Remark 11: "(For 2 < p < 3 and q > 4 they do show that (c)_p does not imply (b)_q, because R(E) = 1 and Nazarov's bound gives K_p(E) < ∞ for p < 3; but this range is outside direction (ii).)"

**F3 (Remark 9).** "All finite F" must be specified, because K_p and λ_q of {0,1}^d are defined on 𝕋^d. Replace "for all finite F with K_p(F) ≤ C" by:

> for all finite F ⊂ ℤ^d, d ≥ 1, with K_p(F) ≤ C (the same lower bound holds for finite F ⊂ ℤ, because the map m ↦ Σ_jm_jN_j with fast growing N_j changes λ_q(F) and K_p(F) as little as we wish)

The transfer is verified in the audit of `lambda-p-log-integrability` (Remark 6). The sheet text uses this form.

**F4 (Remark 10, citation).** The exposition arXiv:2504.18533 states Bourgain's selection theorem as Theorem 1.3 for *real-valued* functions. Real and imaginary parts of z^m, taken as 2n^r real functions, do not by themselves give one set of indices m for both parts. Replace "Theorem 1; for complex exponentials see the exposition of Jung, Langowski, Ortiz and Vu, arXiv:2504.18533, Theorem 1.3 and Proposition 1.5" by "Theorem 1.3 in the exposition arXiv:2504.18533, stated for real functions; an unrefereed 2026 preprint, arXiv:2609.12566, Theorem 1.1, gives it for all complex coefficient vectors at once". The rest of the argument is correct. In 5.4 the all-ones function can still be used, because Lemma 4 is proved with it.

**F5 (Section 10).** (a) The proposed text uses `theorem*`, which the sheet's preamble does not define (it defines only `problem*`, `conjecture*`, `question*`). (b) The credits of F1 and F2 are missing. (c) The report does not list the sentences now on the sheet that become false or misleading; there are ten (Section 7). (d) The bibliography entry `Kes` is not cited. All of this is done in `code_audit_A/n127_text.tex`.

**F6 (status line at the top of the report).** "counterexample to direction (ii) of N127 for every pair (p,q) with p > 2, q > 4" is too wide, because direction (ii) concerns only q < p. Replace by: "(c)_p ⇒ (b)_q fails for every pair p > 2, q > 4; so direction (ii) of N127 is false for every p > 4; the range 2 < q ≤ 4 stays open". (Section 7 of the report says this correctly.)

**F7 (optional, cosmetic; no action needed).** (3.1) holds with √2 instead of 2 (V_J^{−β/2} < 4^{β/2} = 2^β ≤ √2), and Σ_{h≠0}|ĝ(h)|² ≤ λ⁴−1.

## 3. The question in the source

[N92], Zap. Nauchn. Sem. POMI 201 (1992), read from the Math-Net.Ru scan:
* p. 121: an S_p-system is a set Λ ⊂ ℤ with ‖f‖_{L^p(𝕋)} ≤ const‖f‖_{L²(𝕋)} for all f ∈ L²(𝕋) with spec f ⊂ Λ. This is Rudin's Λ(p)-set.
* p. 122: "ГИПОТЕЗА (осторожный вариант). Пусть Λ ⊂ ℤ, 2 < p < +∞. Следующие утверждения почти равносильны (т.е. (в)_p ⇒ (с)_{p−ε}, (с)_p ⇒ (в)_{p−ε} для любого ε > 0)", with (в)_p: "Λ — S_p-система" and (с)_p: sup{∫_𝕋 log^{(p−2)/2}(1+1/|f|) : f ∈ L²(𝕋), ‖f‖_{L²(𝕋)} = 1, spec f ⊂ Λ} < +∞. The sheet's transcription and restatement agree with the scan.

Direction (ii) for a given p says that (с)_p implies (в)_{p−ε} for every ε. Let p > 4 and 4 < q < p. The set Λ ⊂ ℕ of Theorem 1 for this q satisfies (с)_p (for all p at once) and is not an S_q-system, so (с)_p ⇒ (в)_{p−ε} fails for ε = p−q. So direction (ii) is false for every p > 4. For 2 < p ≤ 4 nothing is refuted: Λ is a Λ(4)-set by Theorem 1(b), hence a Λ(q)-set for every q ≤ 4. This agrees with the report.

## 4. Hand check, step by step

1. **Lemma 1.** The case d = 0 is trivial. |p_i| ≤ 2 gives ‖P‖₂ ≤ ‖P‖_∞ ≤ 2^dD. The lower bound |p_i(z)| ≥ ½|z−e^{iφ_i}| is right in both cases (|ζ_i| ≤ 1: |z−ζ_i| ≥ 1−|ζ_i|; |ζ_i| > 1: |z/ρ−e^{iφ_i}| ≥ 1−1/ρ). Hölder with d factors, each to the power d: right. The last step is Jensen for the concave power 2dβ ≤ 1, which uses d ≤ n−1. E|z−1|^{−1/2} ≤ √2 from |e^{iθ}−1| ≥ 2|θ|/π: right. Total 2^{3dβ} ≤ 2^{3/2} < 3, independent of n.
2. **Lemma 2.** Induction with the last variable first; the null set where all A_a vanish; Jensen for t ↦ t^{−β/2} with the weights σ_a²/σ² (if some A_a(z') = 0 with σ_a > 0, the right side is +∞ and the inequality is trivial). Right.
3. **V_J.** For fixed z_{J^c} the coefficients of f in z_J are B_a = Σ_{m_J=a}c_mz_{J^c}^{m_{J^c}}, so V_J = Σ_a|B_a|² is the squared L²(𝕋^J)-norm, and Lemma 2 applies with exponents in {0,…,n−1}^J. Averaging over z_J kills exactly the frequencies h with h_J ≠ 0, so V_J = 1+Σ_{h≠0, J∩supp h=∅}ĝ(h)z^h. These frequencies are distinct characters of z_{J^c}, so Var V_J is the sum of |ĝ(h)|² over them. Every such h is m−m' with m ≠ m' in F, so |supp h| is a Hamming distance, at least κr.
4. **Averaging over J.** P(J∩S = ∅) = Π_{i<k}(r−w−i)₊/(r−i) ≤ (1−w/r)^k ≤ e^{−κk}. The mean of Var V_J is at most e^{−κk}λ⁴, so one J of size k works. J depends on f; this is harmless, because the estimate is proved for each f separately.
5. **(3.2) and the choice of k.** Chebyshev with 3/4: factor 16/9 < 2. With 3^{k₀} = ε^{−β/2}: e^{−κk} ≤ e·ε^{κβ/(2log 3)} = e·ε^γ, γ = κ/(4(n−1)log 3). If k₀ > r: J = {1,…,r}, V_J = 1, and 2·3^rε^β ≤ 2ε^{β/2}. γ ≤ β/2, λ ≥ 1, 2e+2 < 8. Right, also for k = 0, for |F| = 1 and for r = 1.
6. **Corollary 2.1.** L = γ^{−1}log(8λ⁴) ≥ 0, P(|f| < e^{−u}) ≤ min(1,e^{−γ(u−L)}), the layer-cake formula, log(1+1/t) ≤ log 2+log₊(1/t). Right; the constant depends on p, n, κ through γ.
7. **Lemma 4.** φ̂(a) = 1 for 0 ≤ a ≤ n−1 (for each i' there is exactly one i = a+i' ≤ 2n−2), ‖φ‖₁ ≤ √2, ‖φ‖_∞ ≤ 2n, interpolation 1/q'+1/q = 1, exponent 1/2+1/(2q) < 1 for q > 1. ψ̂ = 1 on {0,…,n−1}^r and ‖ψ‖_{q'} = ‖φ‖_{q'}^r. Right.
8. **Lemma 5.** (i) reduction mod n is additive in coordinates; 2x₁x₂ = 2x₃x₄ needs n odd; the multiset {x₁,x₂} is the root set of T²−σT+π. Also unique for {m,m}: this is needed for ‖f‖₄⁴ = 2(Σ|c_m|²)²−Σ|c_m|⁴. (ii) The balls of radius < κr have at most 2^rn^{κr} points, and by maximality they cover S. (iii) The exponent 1/4−κ/2−1/q = κ/2 and the factor 2^{−3/2} are right; n^{κ/2} ≥ 2^{5/2} gives 2^r. The hypothesis forces n to be very large (for q = 5, n ≥ 10^{30}), so |F_r| is large and (iii) is consistent with |F_r| ≥ 1.
9. **(4.1).** Theorem 2 with λ⁴ ≤ 2 and the same n, κ for all r = 2l, so γ depends on q only.
10. **5.1–5.2.** (α) and (β) are lower bounds for q_l that depend only on earlier Q's and on fixed data; N_{j−1} uses only Q_l with l < L_j; both can hold at l = L_j−1. All digits of sums are ≤ 2n−2 < q_l, so digit vectors add without carries. Block identification from the marker digits is right, also when the two blocks are different. R(Λ) = 1 follows from unique sums.
11. **5.3 (coupling).** The proof is right: 𝒢_{l+1} contains z_{l+1} = z_l^{q_l} and U_{l'}, l' > l, and z_l is uniform on the q_l-th roots given 𝒢_{l+1}. *Second proof (mine).* For integers a, h_l, E[e^{iax̂}Πẑ_l^{h_l}] = 1[a+Σh_lQ_l = 0]·φ(a/Q_{L_j})Πφ(h_l/q_l) with φ(t) = (e^{2πit}−1)/(2πit), which vanishes exactly at nonzero integers. If a+Σ_{l≥L_j}h_lQ_l = 0 and (a,h) ≠ 0: a is divisible by Q_{L_j}, so if a ≠ 0, φ(a/Q_{L_j}) = 0; if a = 0, let l₀ be the smallest index with h_{l₀} ≠ 0; then q_{l₀} divides h_{l₀}, so φ(h_{l₀}/q_{l₀}) = 0. So every nontrivial character of (x̂,ẑ_{L_j},…) has mean 0, which is joint uniformity and independence.
12. **(5.2).** Low part: |x−x̂| ≤ 2π/Q_{L_j}, at most M_{j−1} terms, frequencies ≤ N_{j−1}: ≤ δ_j/4 by (β). High part: exponents ≤ n−1, |z_l−ẑ_l| ≤ 2π/q_l, ℓ¹-norm of the block coefficients ≤ |E_i|^{1/2}: ≤ δ_j/4 by (α). It holds surely, not only in mean.
13. **5.4.** Minkowski and (5.2); 2^{2j}−1/2 → ∞. Right.
14. **Lemma 6.** Case 1: an arc of the circle inside a disc of radius ρ < 1 has no antipodal points, so length ≤ π and θ ≤ πρ. Case 2: N ≥ 1/(2ε); EZ⁴ ≤ 32v_B²; Paley–Zygmund; 4ε² < v_B/2; Q(Y_B;2ε) ≤ 1−1/256. Rogozin's inequality is used with L = l_i = 2ε, inside its hypothesis 0 < l_i ≤ 2L (Kesten, Math. Scand. 25 (1969), p. 133, (1.2), read in the original). Adding the independent remainder and a constant does not increase Q. Right.
15. **Lemma 7.** Conditionally on ŷ the phases of f_i(ŷ^{(i)}) can be absorbed in ŵ_i. (4.1) for f_i/σ_i, Jensen for t ↦ t^{−γ/4} with weights σ_i², Markov. C₁, γ₁ depend on q only, not on the number of blocks. Right.
16. **5.6, Case I.** e^{−u}+δ_j ≤ 2e^{−u} ≤ σ, and x̂ is independent of all ẑ_l, l ≥ L_j; Lemma 7 with the shift ω = f_<(x̂). Right.
17. **5.6, Case II.** j ≥ 2 because σ = 1 for j = 1. Minimality of j gives (M_{j−1}+j−1)² < u−log 2, so f_< has fewer than √u terms, and the exponent N−1 in Turán–Nazarov is less than √u. ‖f_<‖₂² ≥ 1/2; Chebyshev for f_≥ in L²(𝕋); N = 1 is excluded by 2^{−1/2} ≤ 2e^{−2}; 14·2^{3/(2√8)} < 21. Right. The tool ([N93, Theorem 1.4], sup-norm form with the exponent "number of terms minus one" and the constant 14/μ(E)) is quoted in this form in print by N. Fontes-Merz, J. Approx. Theory 140 (2006), 27–30, Theorem 1; the sheet of N129 gives the same constant.
18. **General f.** Partial sums, a.e. subsequence, Fatou for the measures of level sets, and u−log 2 instead of u. Right. ∫su^{s−1}Ce^{−c√u}du < ∞ gives K_p(Λ) < ∞ for every p.
19. **Remark 9.** λ_q({0,1}^d) ≥ (‖1+z‖_q/√2)^d with ratio > 1 for q > 2; Lemma 2 with n = 2, β = 1/2 gives K_p ≤ C_pd^{(p−2)/2}. Choosing the largest d with C_pd^{(p−2)/2} ≤ C gives the exponential lower bound.
20. **Remark 10.** With S from Bourgain's theorem, |S| ≥ cn^{2r/q₀}, thinning costs (2n^κ)^r, λ_{q₀}(F) ≤ λ_{q₀}(S), and Lemma 4 gives (n^{1/q₀−κ/2−1/q}2^{−3/2})^r up to a constant, which grows for κ small and n large when q > q₀. In Section 5 only (4.1) (with other constants A, γ) and λ_q(E_j) → ∞ are used for (a) and (c). Right as a conditional statement.

## 5. The attacks on Theorem 2 that were asked for

| Family | κ | Result |
|---|---|---|
| f = Π_{i≤m}((w_i−1)^{n−1}/norm), w_i = product of a block of variables; zeros of order n−1 on m hypersurfaces | 1/m | ten pairs (n,m) from (2,1) to (17,2), tails computed by convolution (rounded so that they are upper bounds) for all u ≤ 600 with tail > 10^{−10}: P(\|f\| ≤ e^{−u}) ≤ 0.042·(8‖f‖₄⁴e^{−γu}). For one variable P(\|f\| ≤ ε) ≈ cε^{1/(n−1)}, so an exponent of order 1/(n−1) is necessary; γ ≤ 1/(4(n−1)log 3) is consistent |
| r = 1, F = {0,…,n−1} | 1 | consistent; Lemma 1 alone gives the better exponent 1/(2(n−1)) |
| repetition code {(a,…,a)} (κ = 1, f a function of one variable) | 1 | consistent |
| sets inside a subcube (simplex code with zero coordinates added) | dist/r with the dead coordinates counted | the hypothesis counts all r coordinates, so dead coordinates only make κ smaller; consistent |
| n = 2: {0,1}³ with repeated coordinates, simplex code, Hamming code [7,4,3] | 1/3, 2/5, 3/7 | near-worst f found by minimizing E log(\|f\|²+η): below (3.2) and below the final bound |
| affine functions on ℤ/5 (n = 5, distance 4 of 5) | 4/5 | consistent |

The averaged variance inequality E_J Var V_J ≤ e^{−κk}(‖f‖₄⁴−1) was checked exactly for every k and all J on the finite sets of rows 2–6. In every example the observed probabilities lie far below (3.2) and the final bound; no counterexample was found.

## 6. Computer checks (evidence only; own code)

* `theorem2_checks.py`: the table above; Lemma 1 for n ≤ 33: largest value 1.64 for (z−1)^{n−1} (limit ≈ 1.67 as n → ∞; bound 2.83).
  *An error of mine, corrected:* the first run reported a ratio of 3·10⁵ for (n,m) = (5,1) at u = 600. The cause was the floating-point value of asin next to 1 (1−tail[0] = 9.5·10^{−9} instead of 0). With 60-digit arithmetic the tail there is 3.9·10^{−66} against a bound of 3.2·10^{−14}. The script now uses the exact value at the left end point.
* `gluing_checks.py`: unique sums and the thinning bounds for (n,l) up to (11,2), (7,3), (3,4); the coupling: 1 941 084 nontrivial characters, all means exactly 0; the glued set of two blocks has unique sums and R = 1 for ratios q_l = 6, 7, 10, and coinciding sums appear for q_l = 4 < 2n−1, so a lower bound for q_l is needed; the error (5.2) stays below its bound, and the distribution of glued functions tends to the independent model as q_l grows; Lemma 6: largest quotient 0.94.
* The constructor's `checks.py`: rerun; output identical.

## 7. Sheet text, and the sentences on the sheet that must change

`code_audit_A/n127_text.tex` contains the heading paragraph, the new first paragraph of "Our progress", the new item (6) (parts (a) the counterexample, (b) the small-ball estimate, (c) the exponential lower bound of Remark 9), the outline of the proof, the credits, what remains open, the audit records, and three references (Hajela, Rogozin, Bourgain). It uses only macros of the sheet. Part 2 of the file gives, with the old and the new text, the ten places that must change:

1. header, "Literature status: STILL OPEN": add that part (ii) is refuted for p > 4 below;
2. header, "Our progress: … the conjecture remains open";
3. Section 1, "any implication … 'K_p<∞ ⇒ Λ(q)' for some p,q>2": add that it is false for q > 4;
4. Section 2, "For direction (ii) we found no earlier result": restricted to q < p, with the known case p < 3, q > 4 of F2;
5. first paragraph of "Our progress", "the conjecture remains open";
6. item (4), "So a proof of direction (ii) must use properties of the characters": direction (ii) is false for p > 4; now "(c)_p ⇒ (b)_q for some q ≤ 4";
7. item (5), heading "A test family for direction (ii)": now for the pair (c)_p ⇒ (b)_4;
8. item (5), "then direction (ii) is false", "If direction (ii) is true, then K_p(F_r) → ∞ … for every p > 4": the hypothesis is now false; the family decides (c)_p ⇒ (b)_4, p > 4;
9. "Still open", "(c)_p ⇒ (b)_q for every pair 2 < q < p": now q ≤ 4;
10. the audit record line: second record added.

The same changes as a patch: `code_audit_A/n127_sheet.diff`, against `problem.tex` with md5 `c71865213419cc2bee88555665edc991`; apply with `patch -p1` from the repository root. Tested on a copy in /tmp: it applies cleanly and gives exactly the file that was compiled; three runs of pdflatex, 6 pages, no errors, no undefined references, no overfull boxes; all six pages inspected. The disclosure sentence on the sheet is unchanged. The words "passed hostile audit and blind reconstruction" presuppose that the blind reconstruction of this target also ends with VALID.

## 8. Novelty

| Claim | Novelty |
|---|---|
| Theorem 1 | NEW AS FAR AS WE CAN TELL for direction (ii) (p > 4), for 3 ≤ p ≤ 4 with q > 4, and as one set with (c)_p for all p. **PARTLY KNOWN** in the range 2 < p < 3, q > 4 (F2; Rudin 1960 and Nazarov 1993) |
| Theorem 2, Corollary 2.1 | NEW AS FAR AS WE CAN TELL. Known dimension-free small-ball estimates for polynomials (e.g. for log-concave measures) and dimension-free Remez-type inequalities on 𝕋^n are for bounded total degree; here the total degree is of the order of r, and the hypothesis is a Hamming distance |
| Lemma 4 | KNOWN argument (Rudin 1960, Theorem 3.5; for finite subgroups Hajela 1986, Proposition 3.1) |
| Lemma 5 | the set S is KNOWN (Hajela 1986, Remark 2.1.3; over prime fields Erdős–Turán and Rudin); the thinning is the Gilbert–Varshamov argument |
| Lemmas 1, 2 | elementary; not found in this form |
| Section 5 | gluing along lacunary scales is standard; the exact coupling with independent rotations and the small-ball transfer were not found |
| Remark 9 | elementary; not found stated |

Credits that the sheet must give (and gives): Erdős–Turán, Rudin (Theorems 3.5 and 4.8), Hajela, Nazarov ([N93, Theorem 1.4]), Rogozin.

Searches on 21 December 2026: web searches (Λ(p)-sets and log-integrability; Kislyakov's conjecture, also in Russian; Nazarov's 1995 preprint; small balls of trigonometric polynomials with code spectra; negative moments on the torus; Rudin's Theorem 4.8 and its analogues for groups; dimension-free anti-concentration 2024–2026); 11 arXiv listing queries (nothing on this question); OpenAlex: the source [N92] has one citing work (on random walks, 2017); the citing works of [N93], of the paper on Rademacher Fourier series and of Hajela's paper contain nothing relevant. Nazarov's 1995 preprint, read in full, does not mention the converse direction.

**Not checked:** the printed texts of [N93] and of Bourgain (1989), used through the quotations named above; the comment in Remark 10 that relates (ML) to the heat-smoothing problem (it is not used).

## 9. Remaining questions (not claimed anywhere)

Direction (i) in full; (c)_p ⇒ (b)_q for 2 < q ≤ 4, q < p; the missing lemma (ML); one set that satisfies (c)_p for all p and is not a Λ(q)-set for every q > 4 (with the present sets the exponent γ tends to 0 as q ↓ 4, so the gluing does not give it directly).
