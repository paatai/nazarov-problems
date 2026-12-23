Curated by Paata Ivanisvili

# Hostile audit of addition Q to N148 (largest level sets for all Bernstein classes)

22 December 2026. Started 15:59 PT, first version 16:10 PT; Sections 1–7 final at 16:11 PT (md5 of that state: 8b7171ef882168b9155dd6e7d868ff44), before any part of the blind reconstruction of Q was read; Section 8 and the final version 16:25 PT.
*Audited text:* `catalog/recheck/panel_7.md`, Appendix "addition Q", and the use that its section "N148, second vote" makes of it. The file was saved once more at 15:59 PT, when I had just begun (md5 at my first reading 86558cdda4821601bc3c382e693ec664, now 22b05aa8d24a66faf799771859bf0480). I read the present text again at the end: every audited statement and every quotation below is in it. Compared with the last section of `catalog/recheck/panel_9.md` (md5 e74c442ee8aae5a90a1cc4e4e900b3ae). Own code: `code_audit_Q/`. **The text to print is in Section 8.5; it replaces the text in Section 7.**

**Disclosures.** (1) I am not a neutral reader of Q3. My own panel report (15:58 PT) contains the case n_{j+1}/n_j → ∞ of Q3 with a proof, found before I saw the other two. (2) For the panel I had read `blind_statements_S.md` and `blind_reconstruction_S.md` (S1–S3). I have not opened `blind_statements_Q.md`. (3) On request of the coordinator I read Sections 4.2–4.4 of `blind_reconstruction_Q.md` after Sections 1–7 were final; to find them I saw the beginnings of the heading lines of its Sections 4 and 5. Nothing in Sections 1–7 was changed afterwards.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Q1 (example for every sequence with n_{j+1} ≥ 2n_j, and its recursion) | **VALID.** No error. The conditions n₁ ≥ 480 and β ≤ 1 are not needed (Section 2, last item). |
| Q2, the two inequalities | **VALID** for R_j ≥ 8 and all j ≥ j₀(β). |
| Q2, the sentence "as a rule for one step (from the measure at level βn_j to the measure at level βn_{j+1}) Q1 and Q2 agree up to a factor that depends on β only" | **INVALID as printed, repaired** (F1). It is true for the right-hand sides of the two recursions. It is false for the measures of the example Q1. The one-step statement itself is true, but it needs other examples (Proposition A). |
| Q3 (n_{j+1} ≤ n_j^K implies log(1/M_j) = n_j^{1+o(1)}) | **VALID.** The proof in `panel_9.md` is correct too, for the case n_{j+1}/n_j → ∞. |
| General sequences of degrees (thinning) | **VALID WITH FIXES** F2 (thin with the factor 8, not 2) and F3 (small first degrees). |
| "two-sided at each step for all Bernstein classes of the source" | Accepted only in the wording of Section 7: M_j lies between the solutions of two recursions of the same form. The two solutions need not be close to each other (F4). |

No fatal error. With F1–F5 the result can go on the sheet, after the blind reconstruction.

## 2. Q1: the points of attack

Notation of the audited text; i is the last active index ≤ j.

* *d_i ≥ 1.* d_1 ≥ 10. If j+1 is active, then ρ_j·n_{j+1} ≥ 144βn_j, so d_{j+1} ≥ 3βn_j − 1 ≥ 2βn_j + 4 ≥ 14, because βn_j ≥ 5. Correct.
* *ρ_j ≤ 1 and decreasing.* In an inactive step only n_j grows; in an active step ρ_{j+1} < ρ_j/17. So Lemma T may be used with ρ = ρ_{i−1}.
* *Degree of f_j when steps are inactive.* deg T_i ≤ 24d_i/ρ_{i−1} ≤ n_i/2. The product runs over active indices only, and n_i ≤ 2^{−(j−i)}n_j; so deg f_j ≤ (n_j/2)(1+½+¼+…) ≤ n_j. An inactive step does not change f_j, and deg f_{j+1} = deg f_j ≤ n_j ≤ n_{j+1}. Correct.
* *f_j on |x| ≤ ρ_j.* All factors are in [0,1], and T_i ≤ (17|x|/ρ_{i−1})^{2d_i} holds for all real x. At |x| = ρ_j the bound is exactly e^{−βn_j−2}, also if j > i. Correct.
* *1 − T_{j+1} on |x| ≤ ρ_j.* There 1 − T_{j+1} is close to 1, and nothing else is claimed: the difference f_j(1−T_{j+1}) is bounded by f_j ≤ e^{−βn_j−2}. For ρ_j ≤ |x| ≤ π it is at most e^{−d_{j+1}/2} ≤ e^{−βn_j−2}. Correct.
* *Sum of the errors.* Only active steps contribute, each at most e^{−βn_j−2}, and βn_{j+k} ≥ βn_j + 5(2^k−1). So ‖F − f_j‖ ≤ 1.007·e^{−2}·e^{−βn_j} ≤ 0.14e^{−βn_j} for every j, active or not. F(π) ≥ (1−e^{−5})(1−e^{−7})(1−e^{−12})… ≥ 0.99. After normalization E_n(f) ≤ 0.142e^{−βn_j} for n ≥ n_j and |f| ≤ 0.28e^{−βn_j} for |x| ≤ ρ_j. Correct.
* *Recursion, inactive step.* b_j = log(17/ρ_{i−1}) + (βn_j+2)/(2d_i) with the same i for j and j+1. Both summands are ≥ 0, and βn_{j+1}+2 ≤ R_j(βn_j+2). So b_{j+1} ≤ R_jb_j. Correct.
* *Recursion, active step.* b_{j+1} = b_j + log 17 + (βn_{j+1}+2)/(2d_{j+1}), d_{j+1} ≥ ρ_jn_{j+1}/96, βn_{j+1}+2 ≤ 1.4βn_{j+1}. The last term is at most 67.2β/ρ_j. Correct.
* *The recursion with equality is a majorant.* For fixed R the right-hand side (Rb if R < 144βe^b, otherwise b+3+68βe^b) is nondecreasing in b for b ≥ 1 and R ≥ 8, also across the case distinction. So one may define b_j by equality. This is not said in the text, but it is needed for "two recursions".
* *Superfluous conditions (own improvement).* β ≤ 1 is used nowhere. For the first factor only T_1(π) = 1, the degree and the bound near 0 are needed. So take T_1 = sin^{2n₁}(x/2), of degree n₁, and ρ_j = exp(−(βn_j+2)/(2n₁)) as long as no later index is active; indices j+1 with βn_j < 5 are declared inactive. The degrees still add up: n₁ + Σ_{2≤i≤j}n_i/2 ≤ n_j. Then no condition on n₁ is left. Up to a translation the example then contains the polynomial cos^{2n₁}(x/2) of Q3.
* *Numerics.* `check_Q.py`: 400 random sequences, 0.005 ≤ β ≤ 2. `check_Q_log.py`: 307 sequences with up to three active steps after the first one (445 active steps, b_j up to 10^{227}), in logarithmic coordinates. Degree, approximation error, level sets, value at π and both recursions: no violation.

## 3. Q2

**3.1 The use of Theorem 4 and S1.** Take n = n_j, n′ = n_{j+1}, ℓ = βn_j, ℓ′ = βn_{j+1}. Then 5 ≤ ℓ ≤ 2n, ℓ′ = βn′ ≤ 2n′ and E_{n′}(f) ≤ e^{−ℓ′}. The hypothesis ℓ′ ≥ 8ℓ is exactly R_j ≥ 8; nothing like n′ ≥ 8n/β is needed. If the level set at βn_{j+1} has measure 0, there is nothing to prove; otherwise 0 < m ≤ M_j ≤ cβ². The right-hand sides do not increase if m increases, so m may be replaced by M_j. Hence for R_j ≥ 8 and M_j ≤ cβ²

  a_{j+1} ≥ cβ·min(R_j, e^{a_j/2})·a_j and a_{j+1} ≥ cβ·min(R_j, e^{a_j}).  (3.1)

The first inequality holds without the restriction R_j ≤ e^{a_j/2}, and Q3 needs it in this form. M_j ≤ cβ² holds for all j ≥ j₀, where j₀ depends on β only: S(βn_j) ≥ Σ_{i<j}β(1−1/R_i) ≥ β(j−1)/2, and Theorem 1(1) applies.

**3.2 The two right-hand sides.** With C = max(1, 144β), as functions of the same variable a: for R ≤ e^{a/2} and for R ≥ Ce^a the quotient of the upper and the lower one is bounded by a constant that depends on β only; in between it is at most C_β·log R. Checked by hand and numerically (`check_Q2.py`). The remark on R1 is right: for R ≤ e^{(1−η)a} the logarithm disappears.

**3.3 F1: what is not proved.** Q1 bounds the level sets of the example from below only. The measure m_j of {|f| ≤ e^{−βn_j}} for the example can be much larger than 2ρ_j, because the earlier factors help to make f small. This happens if an active step has a gap close to the minimal one. Example (β = 0.01, n₁ = 500, two active steps with minimal gaps): b_2 = 11.9, but log(1/m_2) = 6.2; then log(1/m_3) = 3.5·10⁴, while 1/m_2 is about 490. One step later b_3 − log(1/m_3) is about 1600; in general this difference is about ρ_{j−1}/(6ρ_j) after an active step with a minimal gap (the factor T_j contributes the order d_j ≈ ρ_{j−1}n_j/48 to the zero, against d_{j+1} ≈ 3βn_j), so it is unbounded. So there is no bound log(1/m_{j+1}) ≤ C_β/m_j for the example, and the sentence quoted in Section 1 is false if "measure" means what it says.

**Proposition A (repair; the examples are those of `forward_audit_17.md`, R2, and of the sheet).** *Let 0 < β ≤ 1, n ≥ 48, βn ≥ 5, n′ = Rn, R ≥ 8, and consider f with ‖f‖ = 1, E_ν(f) ≤ e^{−βn} for ν ≥ n and E_ν(f) ≤ e^{−βn′} for ν ≥ n′; m and m′ are the measures of {|f| ≤ e^{−βn}} and {|f| ≤ e^{−βn′}}.*
*(i) For every integer 1 ≤ k ≤ n with m ≤ 0.39 the function cos^{2k}(x/2) has m = 4arcsin(e^{−βn/(2k)}) and log(1/m′) ≤ 3R·log(1/m).*
*(ii) For every integer 1 ≤ d ≤ n/48 let ρ = (1/17)exp(−(βn+2)/(2d)). If n′ ≥ 144βn/ρ, there is f with 2ρ ≤ m ≤ 300ρ and log(1/m′) ≤ log(1/ρ)+3+68β/ρ.*
*Proof.* (i) m′ ≥ 4e^{−βn′/(2k)}, and βn/(2k) ≤ log(2π/m) ≤ 3log(1/m). (ii) Let f = T_1T_2/‖T_1T_2‖ with Lemma T for (1,d) and (ρ,⌊ρn′/48⌋). Everything except m ≤ 300ρ is Q1. For |x| ≥ ρ we have T_2 ≥ 1−e^{−7}; and T_1 ≥ q^d with q = 1−K ≥ x²/π², where K is the kernel of degree 5 in Lemma T. So T_1T_2 ≤ e^{−βn} implies |x| ≤ 1.001π·e^{−βn/(2d)} = 1.001π·17e^{1/d}ρ < 146ρ. ∎
Together with Theorem 4 and S1: for one step, that is for two degrees, the best rate is known up to a factor C_β if R ≤ m^{−1/2} or R ≥ C/m, and up to C_β·log(1/m) in between. This is what "sharp at each step" may mean. (Numerically m/ρ is between 6 and 32.)

## 4. Q3

Every step was checked.
* *Upper bound.* cos^{2n₁}(x/2) has degree n₁, so it is in 𝓕, and M_j ≥ 4e^{−βn_j/(2n₁)}. Correct.
* *Thinned sequence ν_k.* The degree before ν_{k+1} is less than Rν_k, so ν_{k+1} ≤ (Rν_k)^K. The numbers A_k belong to the original class 𝓕, not to a class for the thinned sequence; Theorem 4 is applied to f ∈ 𝓕 at the degrees ν_k, ν_{k+1}, and r_k ≥ 100 ≥ 8. Correct.
* *A_k → ∞.* S(βν_k) ≥ (β/2)·#{j : n_j < ν_k} → ∞, and Theorem 1(1) is uniform in f. Correct.
* *Case r_k ≤ e^{A_k/2}.* cβr_k ≥ r_k^{1−ε}, since r_k^ε ≥ R^ε ≥ 1/(cβ). The quotient A_k/L_k grows by the factor r^{1−ε}/(1+log r/L_k) ≥ √r/(1+log r/6.1) ≥ 5 for r ≥ 100. Correct (1.5 is claimed).
* *Case r_k > e^{A_k/2}.* L_{k+1} ≤ K(log R+L_k) ≤ 2KL_k for large k; the factor cβe^{A_k/2}/(2K) tends to ∞. Correct.
* *End.* A_k/L_k → ∞ and 2log r_k ≤ 2(K−1)L_k+2K·log R ≤ 3KL_k for large k. So the first case holds from some k on, A_k ≥ c′ν_k^{1−ε}. For ν_k ≤ n_j < ν_{k+1} we have n_j < Rν_k and M_j ≤ M(ν_k), because the level sets decrease. Correct for every ε, so the exponent is 1+o(1).
* The hypothesis is needed for large j only.

*Comparison.* The proof in `panel_9.md` and mine are the same argument without thinning. They use that the factor min(R_j, e^{a_j/2}) tends to ∞, so they need n_{j+1}/n_j → ∞. I checked the one in `panel_9.md`; it is correct. The proof in `panel_7.md` is the only one that covers bounded gaps, and mixed sequences. It should be the printed one.

## 5. General sequences

* *Thinning.* Keep the first degree and then always the least degree that is at least twice the last kept one. An omitted degree N satisfies n_j < N < 2n_j. For the example with 2β: E_n(f) ≤ E_{n_j}(f) ≤ e^{−2βn_j} ≤ e^{−βN} for n ≥ N, and {|f| ≤ e^{−2βn_j}} is contained in {|f| ≤ e^{−βN}}. In the other direction the full class is contained in the class of the kept degrees. Both directions are correct; tested on 20000 random sequences.
* **F2.** After thinning with the factor 2 there can be gaps 2 ≤ R_j < 8, and for them Q2 says nothing. Thin with the factor 8 and use the example for 8β; Q1 holds for every β > 0. Then (3.1) is available at every step.
* **F3.** A general sequence may begin with small degrees (n₁ < 480 or βn₁ < 5). The example must satisfy the conditions at these degrees too, and with Lemma T for the first factor this is not proved. The first factor sin^{2n₁}(x/2) of Section 2 repairs it.

## 6. Further remarks

* **F4 (what "two-sided" means).** The constant factor in each step can accumulate: for n_{j+1} ≤ n_j^K the two solutions differ by up to C^j, and for very large gaps by a shift of the height of the iterated exponentials. This must be said. For the extremal numbers themselves no inequality of the form a_{j+1} ≤ C_β·(right-hand side of (3.1)) is proved.
* **F5 (interval).** All statements are for the circle. On [−1,1] the level sets of the example lie at an end point and have the length 1−cos ρ_j, about ρ_j²/2. For the corresponding numbers on [−1,1] one gets a_j+log 2 ≤ a_j^{[−1,1]} ≤ 2b_j+1 for the same solutions. So Q3 and S3 hold unchanged, and in the recursions the exponentials change by the factor 2 in the exponent. "With other constants" would not be exact.
* *Degenerate cases.* The maximum M_j exists: 𝓕 is compact in C(𝕋), and the measure of {|f| ≤ s} is upper semicontinuous. If only finitely many indices are active, F is a polynomial; nothing changes. For bounded gaps b_j → ∞, so no index is active from some j on, and Q1 gives a_j ≤ C·n_j with C depending on β and the sequence; this is the right order (Theorem 3 of the sheet).
* *Not trivial, and not covered before:* n_j = j! and n_{j+1} = n_j² belong to Theorem A of the source and neither to Theorem 3 of the sheet nor to S3.

## 7. Novelty, credit, accepted wording

*Novelty.* **New as far as I can tell; elementary, given Theorem 4, S1 and S2.** Theorem B of the source gives functions with zeros of prescribed flatness, but for a sequence of degrees that is chosen in the construction, and by another method (a series that cancels Taylor coefficients). Its Corollary (1.4), log|log m_f|/j → ∞, is the qualitative form of the lower bound in Q3. Searches at 16:06 PT: the seven works that a citation index lists for the source (one on Bernstein quasianalytic functions, 2013, on uniqueness in several variables), arXiv, one web search: nothing on level sets for given lacunary degrees. Not seen, as the sheet says: the works of Mergelyan and Pleśniak and Beurling's section "Two remarks on the Bernstein class".

*Accepted text for the sheet.*

> **Theorem 5 (Bernstein classes).** Let 0 < β ≤ 1, βn₁ ≥ 5, n_{j+1} ≥ 8n_j, R_j = n_{j+1}/n_j. Let M_j be the largest measure of {|f| ≤ e^{−βn_j}} over all f ∈ C(𝕋) with ‖f‖ = 1 and E_n(f) ≤ e^{−βn_i} for n ≥ n_i, i ≥ 1; a_j = log(1/M_j). There are positive numbers c_β, C_β, j_β that depend on β only, such that
> (a) a_{j+1} ≥ c_β·min(R_j, M_j^{−1/2})·a_j and a_{j+1} ≥ c_β·min(R_j, 1/M_j) for j ≥ j_β;
> (b) a_j ≤ b_j, where b_1 = C_β, b_{j+1} = R_jb_j if R_j < 144βe^{b_j}, and b_{j+1} = b_j+3+68βe^{b_j} otherwise;
> (c) if n_{j+1} ≤ n_j^K for all large j, then log(1/M_j) = n_j^{1+o(1)};
> (d) *(S3)* if R_j ≥ exp^{(j)}(150) for all j (the exponential function applied j times to 150), then 1/M_j lies between iterated exponentials of the heights j−O_β(1) and j+O(1).
> The right-hand sides in (a) and (b), as functions of the same variable, differ by a factor that depends on β only, except for R_j between M_j^{−1/2} and C_β/M_j, where a factor log R_j is open. For two degrees the rates in (a) are attained in the same sense. The constant factors can accumulate, so in general (a) and (b) do not determine M_j up to a constant. If E_n(f) ≤ e^{−βn} is assumed for an arbitrary sequence of degrees, one passes to a subsequence with n_{j+1} ≥ 8n_j and uses the example for 8β.

*Status sentence.* In the sentence of `panel_7.md` replace "it is two-sided as a recursion, up to a constant in each step (in a narrow range of gaps up to a logarithm)" by "the largest level sets are bounded from both sides by two recursions of the same form, which differ by a constant factor in each step (in a range of gaps by a logarithm); explicitly log(1/M_j) = n_j^{1+o(1)} if n_{j+1} ≤ n_j^K". The words "sharp at each step for all Bernstein classes" without this explanation must not be used.

*Is it enough for the label?* That is for the panel. As an auditor I confirm that with Q the class of Theorem A of the source has bounds from both sides for every sequence of degrees, with an explicit answer for n_{j+1} ≤ n_j^K.

## 8. Check of Sections 4.2–4.4 of the blind reconstruction (read after 16:11 PT)

*Text:* `blind_reconstruction_Q.md`, only these three sections; read in the version with md5 0ef733e5893ea651f98e82fbb3e920f0. The present version (16:12 PT, md5 a7f7c494aac22265ce71ff4c95cbca35) differs in them by four small corrections of wording; all four are right, and the verdicts hold for it: "nearly extremal" functions; a_j > 0 only for large j; "for very large gaps" in the last sentence of 4.2; "that Q1 and Q2 give" in 4.4. There b_1 = 1, and b_{j+1} = U(b_j) with U(x) = x+3+32βe^x if R_j ≥ 80e^x.

| Item | Verdict |
|---|---|
| 4.2, "a_{j+1} ≤ C_βU(a_j) is not proved" | **Agrees** with F1 and F4, found independently. |
| 4.2, Proposition: if β ≤ 1/30, j₀ = ⌊1/(15β)⌋ and R_j ≥ 80e^{b_j} for all j, then a_j ≤ b_{j−j₀+1} for j ≥ j₀; so b_j/a_j → ∞ | **VALID** |
| 4.3 (b): if R_j ≥ 80e^{b_j} for all j, then b_{j−s} ≤ a_j ≤ b_j for j > s = s(β) | **VALID** |
| 4.4, corrected wording | **VALID**; I accept it, with one addition (below) |

**8.1 The step used in the Proposition.** The proof refers to "the steps B of 1.3", which I did not read. I proved the step again, with the same constants.
*Lemma B.* Let 0 < β ≤ 1, n ≥ 480, 0 < ρ ≤ 1, N ≥ 80n/ρ. There is an even φ of degree ≤ N/2 with 0 ≤ φ ≤ 1, φ ≤ 0.26e^{−βn} for ρ ≤ |x| ≤ π, and 1−φ ≤ e^{−βN} for |x| ≤ ρ·exp(−3−32β/ρ).
*Proof.* Let m be the largest even integer ≤ 1+12/ρ, so 11/ρ ≤ m ≤ 13/ρ; K(x) = (sin(mx/2)/(m·sin(x/2)))²; d = ⌊Nρ/48⌋; φ = Σ_{k≥d}C(2d−1,k)K^k(1−K)^{2d−1−k}. Then φ ≤ 4^{d−1}K^d and 1−φ ≤ 4^{d−1}(1−K)^d. The degree is at most (2d−1)·12/ρ ≤ N/2. For |x| ≥ ρ we have K ≤ (π/11)², so φ ≤ ¼e^{−1.11d}, and d ≥ 5n/3−1 gives the first bound. For the second one use 1−K ≤ m²x²/12: 1−φ ≤ ¼(7.51|x|/ρ)^{2d}, 7.51e^{−3} < 1 and 64βd/ρ ≥ βN. ∎

**8.2 The Proposition, step by step.**
* *Use of Theorem 1(2) of the sheet.* It is stated for every nondecreasing sequence with values in [5,∞], so it may be used for λ′_n = βn_i+2 (n_i ≤ n < n_{i+1}, i ≤ j₀) at the level Λ′ = βn_{j₀}+2. As βn_i+2 ≤ 1.4βn_i, S(Λ′) ≤ 1.405βj₀ ≤ 0.094 ≤ 1/10. Correct (random sequences: at most 0.07). β ≤ 1/30 is needed only for j₀ ≥ 2.
* *The start.* On the arc |x−π| ≤ π/2 the best approximation g satisfies |g| ≤ 2e^{−2}e^{−βn_{j₀}}. The arc contains |x−π| ≤ e^{−1}, so b′_{j₀} = 1 = b_1 is possible.
* *The steps are allowed.* R_j ≥ 80e^{b_j} ≥ 80e^{b′_j}, because b′_j = b_{j−j₀+1} ≤ b_j. The errors g_jφ are at most 0.271e^{−βn_j}: on |x−π| ≤ e^{−b′_j} by the bound for g_j, outside by Lemma B and ‖g_j‖ ≤ ‖g‖ ≤ 1.0001. The degrees add up to at most n_j+n_{j+1}/2 ≤ n_{j+1}.
* *Membership in 𝓕.* For i ≥ j₀ the sum of the errors is at most 0.28e^{−βn_i}. For i < j₀ one has βn_{j₀} ≥ βn_i+5, and the three terms give at most 0.139e^{−βn_i}. ‖g_j‖ ≥ 0.99. Correct.
* *Conclusion.* M_j ≥ 2e^{−b′_j}, so a_j ≤ b_{j−j₀+1} ≤ b_{j−1}, and b_j/b_{j−1} ≥ 32βe^{b_{j−1}}/b_{j−1} → ∞; for large j also a_j > 0. Correct.
So the upper bounds of Q1 are not of the right order for small β and very large gaps: the example Q1 begins to lose at the first degree, while a function in 𝓕 can stay small on a half circle for about 1/(15β) steps.

**8.3 Item 4.3 (b), step by step.** Let c be the constant of S1, and let D = D(β) satisfy cβe^D ≥ 36+D and e^{−D} ≤ cβ². a_j ≥ 1+D for j ≥ 1+s(β) follows from Theorem 1(1), as in 3.1 above; s does not depend on the sequence. Induction: a_{j+s} ≥ b_j+D ≥ D gives M_{j+s} ≤ e^{−D} ≤ cβ², so S1 may be used; e^{a_{j+s}} ≤ e^{b_{j+s}} ≤ R_{j+s} gives min(R, e^a) = e^a; and (36+D)e^{b} ≥ b+3+32βe^{b}+D for b ≥ 1. Correct. This is sharper and simpler than S3: under this hypothesis the numbers b_j depend on β only.
It contains S3: if R_j ≥ exp^{(j)}(150) for all j, then b_j+5 ≤ exp^{(j−1)}(150) by induction, so R_j ≥ 80e^{b_j}.
*Remark (mine, one reader).* For small β the shift is large: s ≥ 1/(15β)−2 by the Proposition, while the proof above gives s ≤ C·log log(e³/β)/β. The exact order in β is not claimed.

**8.4 The wording 4.4.** Every clause is right: b_{j+1} = U_j(b_j), a_{j+1} ≥ V_j(a_j) for M_j ≤ cβ² and R_j ≥ 8, the comparison of U_j and V_j (my 3.2), and the two explicit cases. *Addition:* say that for β ≤ 1/30 and very large gaps b_j/a_j → ∞, so that nobody reads b_j as the order of a_j.

**8.5 Final text for the sheet (replaces the text in Section 7).**

> **Theorem 5 (Bernstein classes).** Let 0 < β ≤ 1, n₁ ≥ 480, βn₁ ≥ 5, n_{j+1} ≥ 8n_j, R_j = n_{j+1}/n_j. Let M_j be the largest measure of {|f| ≤ e^{−βn_j}} over all f ∈ C(𝕋) with ‖f‖ = 1 and E_n(f) ≤ e^{−βn_i} for n ≥ n_i, i ≥ 1; a_j = log(1/M_j). Let b_1 = 1, b_{j+1} = R_jb_j if R_j < 80e^{b_j}, and b_{j+1} = b_j+3+32βe^{b_j} otherwise. There are absolute constants c, C > 0 and numbers j_β, s_β that depend on β only, such that
> (a) a_j ≤ b_j for all j;
> (b) a_{j+1} ≥ cβ·min(R_j, M_j^{−1/2})·a_j and a_{j+1} ≥ cβ·min(R_j, 1/M_j) for j ≥ j_β;
> (c) if n_{j+1} ≤ n_j^K for all large j, then a_j = n_j^{1+o(1)};
> (d) if R_j ≥ 80e^{b_j} for all j, then b_{j−s_β} ≤ a_j ≤ b_j for j > s_β; here b_j depends on β and j only. This contains S3.
> As functions of the same variable, the right-hand sides of (b) and of the recursion for b_j agree up to a factor that depends on β only, except for R_j between M_j^{−1/2} and C/M_j, where a factor log R_j is open. This does not determine a_j up to a factor: in general only a_j ≤ b_j is proved between the two sequences, and errors are exponentiated in the steps with very large gaps. For β ≤ 1/30 in case (d) even b_j/a_j → ∞.
> If E_n(f) ≤ e^{−βn} is assumed for an arbitrary sequence of degrees, one keeps the first degree and then always the least degree that is at least 8 times the last kept one, and uses the example for 8β; steps with n_j < 480 or βn_j < 5 are treated like steps with R_j < 80e^{b_j}. Then (a) holds with larger absolute constants in place of 1, 80 and 32.

*Proof of (a) with these constants (my check; b_1 = 1, 80 and 32 are those of the blind reconstruction).* Take f_1 = sin^{2n₁}(x/2). If R_j ≥ 80e^{b_j} (active step), let f_{j+1} = f_j(1−φ) with φ from Lemma B for n = n_j, ρ = e^{−b_j}, N = n_{j+1}; otherwise f_{j+1} = f_j. The degrees are at most n_j+n_{j+1}/2 ≤ n_{j+1}.
Claim: f_j ≤ e^{−βn_j−2} for |x| ≤ e^{−b_j}. If no step before j is active, then b_j = n_j/n₁ and sin^{2n₁}(x/2) ≤ e^{−2n_j−n₁}. Otherwise let the last active step before j be the one from i−1 to i. Then b_j = (n_j/n_i)b_i ≥ b_{i−1}+log 7.51+(n_j/n_i)(0.98+32βe^{b_{i−1}}). By the proof of Lemma B the last factor is at most ¼(7.51|x|e^{b_{i−1}})^{2d}, d = ⌊n_ie^{−b_{i−1}}/48⌋ ≥ 799, and 64βde^{b_{i−1}} ≥ 1.33βn_i. So it is at most ¼e^{−1.96d−1.33βn_j} ≤ e^{−βn_j−2}. (Lemma B as stated gives only e^{−βn_j} for j = i, so its proof is needed here.)
The errors f_jφ are at most 0.26e^{−βn_j}, their sums from j on at most 0.27e^{−βn_j}, and all factors are 1 at π. So the limit f is in 𝓕, and |f| ≤ 0.41e^{−βn_j} for |x| ≤ e^{−b_j}. ∎
With the constants of `panel_7.md` the theorem is equally true (then R_j ≥ 144e^{b_j} in (d)).

*Numerics.* `check_blind_4.py`: Lemma B in 400 random cases, S(Λ′) for 3000 random sequences, the constants of 8.2 and 8.3, both recursions in case (d). `check_text_a.py`: the proof of (a) for 20000 random sequences, the version for 8β for 20000 more. No violation.

*Optional sentence (Proposition A, one reader):* "If only two degrees n < n′ are considered and m is the measure of the first level set, there are examples that attain the rates in (b) up to a factor that depends on β only, both for n′/n ≤ m^{−1/2} and for n′/n ≥ C/m."

*Not to be claimed:* "sharp at each step for M_j", "two-sided up to a constant". *Allowed in one line:* "for the Bernstein classes of the source the largest level sets are bounded from both sides by recursions of the same form; explicitly log(1/M_j) = n_j^{1+o(1)} if n_{j+1} ≤ n_j^K, and log(1/M_j) is known up to a bounded shift of the index for very large gaps".
