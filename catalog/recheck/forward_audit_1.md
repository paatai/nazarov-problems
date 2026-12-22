Curated by Paata Ivanisvili

# Forward audit 1: N019, N023, N026, N029

First version: 22 December 2026, 15:39 PT; final version: 15:40 PT. Rules: forward audit of the problems counted as solved by this project. The auditor has not worked on any of the four problems before. Exact old and new texts were handed over separately (sections A1–A4, B1–B2, C1–C2).

| Problem | Verdict | Question fully answered? | Audit / blind files | Own attack | Text changes |
|---|---|---|---|---|---|
| N019 | **DOUBT** (label only; the theorem is right) | Only in our own restatement, which can be satisfied trivially; the source asks an open-ended "how can one" | `targets/bumps-for-measures/`: `audit_hostile_A.md`; `blind_reconstruction_A.md`, `blind_reconstruction_A2.md` (level 1). Exact condition on θ, all p, one-sided conditions: no blind reconstruction (said on the sheet) | Theorem (a), (d) re-derived; one-sided condition and exact condition on θ proved again for p = 2 (appendix) | A (remove from the count) or B (keep, disclose the weakness) |
| N023 | **KEEP** | Yes: n = 1, n = 2, and n ≥ 3 with 1 < p < n/(n−2); balls and all symmetric convex bodies | `targets/centered-lerner-inequality/`: `audit_hostile_A.md` (both parts); `blind_reconstruction_A.md`, `blind_reconstruction_A2.md` (level 1) | Main proof re-derived line by line, also the failure for p ≥ n/(n−2); no gap | none |
| N026 | **KEEP** (one optional wording) | Yes: equality of the constants, for one-sided and two-sided level sets | `targets/weak-type-multipliers/`: `audit_hostile_A.md` (both forms); `blind_reconstruction_A.md`, `blind_reconstruction_A_twosided.md` (level 1). Single weight: two readers, no blind reconstruction (said) | One-sided proof and the proof for a single weight re-derived; the second one gives both forms again | C2 (optional) |
| N029 | **KEEP, TEXT** | Yes for the dependence on n, the only thing the source says it does not know; the dependence on λ is a remark in the source, and the label names question (a) only | `targets/almost-centered-lambda/`: `audit_hostile_A3.md`; `blind_reconstruction_A3.md` (level 1). Upper bound and balls: `targets/uncentered-balls-sharp/`: `audit_hostile_A.md`; `blind_reconstruction_A.md` (level 1) | Proof of the bound uniform in n and K re-derived line by line, and the upper bound for every K; no gap | C1 (a credit) |

All four quotations were compared with the sources (arXiv:1202.2406, 1506.04710, 1602.05895, archived copy of the poster): exact.

## N019
- *Reason 1.* The source says only "So the question arises, 'how one can bump general measures?'". Our openness file (`catalog/openness/A1_bellman.md`, line 21) lists the question among those that are "vague or methodological, so that no paper can settle them as stated". "Solved" refers to a restatement written by this project; its last clause was changed on 22 December so that it agrees with the theorem.
- *Reason 2.* The restatement is weak. The hostile audit says so (Section 3.1: "the restatement is not demanding"): a bump ψ₀(side length of Q) with Σ1/ψ₀(2^k) < ∞ in place of ψ(average) has all required properties, by summation over the scales. I checked this. Neither the sheet nor `our_status` says it.
- *Reason 3.* For singular measures the bump is that of Rahm and Spencer (2018); Rahm (2023) states such bumps for general measures (sparse operators, p < q). The hostile audit accepts "solved" only together with the words "short combination of published results" and names "solved by corollary" as the alternative.
- *In favour.* The sheet and `our_status` say openly that the source fixes no notion of bump. The exact condition ∫dt/(tθ(t)) < ∞ and the one-sided condition have content, and they are correct for p = 2 (appendix).
- *Recommendation:* A, that is, not in the number of solved problems. A new preprint (arXiv:2612.24322) refutes a separated conjecture of K. Li; it does not touch the theorem, which uses the joint condition.

## N023
- The proof on the sheet is complete. Checked: the bound S_J ≤ 2, the induction, the lower bound c·δ^((n−2)/n), the covering argument, the exponent 1 − p(n−2)/n > 0, the passage from the iterates to M₀, the changes for other bodies and for n ≤ 2.
- Sharpness for balls: at p = n/(n−2) the exponent 2p + n − np is 0, so the error stays bounded while the norm grows like log R. Correct.
- Second theorem (other bodies), consistency only: for balls the lower bound 1 + (2/n)q₀ equals n/(n−2); for the cylinder the limit n → ∞ of the averages gives a gain of 1.32 to 2.23 on the stated cone (1.2 is claimed), and the inequality for β holds at n = 20000. Part (b), products, re-derived: correct. The lower bound for p₀(K) in (a) was not re-derived.
- Priority: nothing found. arXiv:2609.12440 and 2610.10247 treat operator norms, not lower bounds for all f. The label does not depend on the second theorem.

## N026
- One-sided form: the coordinates p, q, properties (a)–(e) and the three cases of the lemma are right. Single weight: existence of a cheapest configuration, exclusion of the corners, and the count (at most τ − 1 equations for τ numbers) are right; so the equality of the constants has a further proof for both forms.
- "Whether this is the same" can also mean the same order or the same Bellman function; equality covers all readings.
- Priority: Corollary 2.7 of arXiv:1612.03958 is only for w ≡ 1 (Section 2 there); a search engine summary says otherwise, the text does not.
- C2: the title asks "does … change …?", and `our_status` answers "yes, it is the same". Better: "no, the norm does not change".

## N029
- Checked in (xiv): inclusion of the unit ball in the isotropic body, both error terms of Step A, Hölder exponents, the exact form of Doob's inequality, the interpolation exponent 1/(p−1), the sum over the scales, the reduction of p < 3 to p = 3. No constant depends on n or K.
- The exponent 2max(p,3) was proved in the blind reconstruction and read by one more reader; with this audit it has three readers.
- Question (b), items (xii), (xv)–(xvii): not re-derived; the label does not depend on them, and the open parts are listed. Consistency at the endpoint p = n/(n−2): for functions equal to |x|^(−(n−2)(1−δ)) inside a large ball and |x|^(−(n−2)(1+δ)) outside, the relative gain is of the order λ²/δ + δ (heuristic), so at least of the order λ, as claimed.
- C1: "(n = 1: Lerner, 2010)" credits him with the best constant; he proved the lower bound, and the sharpness is N024. The sheet is right.

## Appendix: own proof for N019, p = 2, one-sided condition
*Claim.* If ⟨μ⟩_Q⟨ν⟩_Qψ(⟨μ⟩_Q) ≤ 1 for all Q, ψ ≥ 1 monotone on both sides of 1, Σ1/ψ(2^k) < ∞, then the sparse forms are bounded on L²(μ) × L²(ν). (Only the statement was known to me; the proof in the paper was not opened. A proof of a weaker separated form is in the hostile audit, which I had seen.)

Let S be a finite sparse family in a lattice, S_k its cubes with 2^k ≤ ⟨μ⟩_Q < 2^(k+1), and β_k = 2^(−k)t_k with Σt_k < ∞ such that ⟨ν⟩_Q ≤ β_k on S_k. By the testing theorem for positive dyadic operators it is enough to bound two sums over nested pairs in a cube R.
1. *∫(Σ⟨μ⟩_Q1_Q)²dν ≤ Cμ(R).* Outer cube in S_k, inner cubes in S_j. For j ≤ k: the integral of the number of inner cubes over Q is at most ν(Q)^(1/2)(Cβ_j|Q|)^(1/2) ≤ C(β_kβ_j)^(1/2)|Q|, and Σ|Q| ≤ C2^(−k)μ(R); this gives 2^((j−k)/2)(t_jt_k)^(1/2)μ(R). For j > k: ν ≤ β_j on the inner cubes and their total volume is at most C2^(k−j)|Q|; this gives 2^(k−j)t_jμ(R).
2. *∫(Σ⟨ν⟩_Q1_Q)²dμ ≤ Cν(R).* There is f_k ≥ 0 with f_k ≤ Cβ_k, ∫_Rf_k ≤ ν(R) and ⟨f_k⟩_Q ≥ ⟨ν⟩_Q on S_k (spread the part of ν in Q outside the next cubes of S_k evenly over the disjoint sets E_Q). So G_k = Σ_(S_k)⟨ν⟩_Q1_Q has ‖G_k‖_(L^r(dx)) ≤ C_rβ_k^(1−1/r)ν(R)^(1/r), 1 < r < ∞. For j ≤ k the sum is at most C2^j‖G_j‖₂‖G_k‖₂ ≤ C2^((j−k)/2)(t_jt_k)^(1/2)ν(R). For j > k the inner cubes fill at most the part 2^(k+1−j) of Q; Hölder's inequality on this part and the maximal theorem with r = 3/2, r′ = 3 give C2^j·2^((k−j)/2)‖G_j‖₃‖f_k‖_(3/2) ≤ C2^(−(j−k)/6)t_j^(2/3)t_k^(1/3)ν(R).

The sums over j and k converge. ∎ *Other exponents (outline only):* the same argument with ∫(·)^p dν and ∫(·)^(p′) dμ gives the one-sided condition of the sheet for 1 < p ≤ 2, and p ≥ 2 follows by duality. *The exact condition on θ, p = 2:* sufficiency follows with ψ(t) = min(θ(t),(1+log t)²) for t ≥ 1 and ψ(t) = ψ(t^(−1/2)) for t < 1, up to constants; necessity from μ = δ₀ and ν = Σ_k4^(−kn)θ(2^(kn))^(−1)δ at the points 2^(−k)e₁.
