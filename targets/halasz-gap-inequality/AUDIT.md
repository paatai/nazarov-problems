Curated by Paata Ivanisvili

# AUDIT — target `halasz-gap-inequality` (N234; for N129 one reference only; 21–22 December 2026, PT)

**The two source questions.**
1. *G. Halász (1983)*, in: Studies in Pure Mathematics, Birkhäuser, p. 260, on the estimate of |f(0)| by max_{a≤|x|≤a+1}|f(x)| for sums f of n exponentials: "For small a nothing better than Theorem 1 is known whereas √a can probably be replaced by a in this case which, if true, would be sharp." (Theorem 1 there: |f(0)| ≤ 30n²e^{6n√a} max_{a≤x≤a+1}|f|.) This is an expectation, not a question. **It is confirmed.**
2. *F. Nazarov*, problem 6 of his page of unsolved problems, and the closing remark (i) of his preprint of 1995: Turán's lemma with exponent B(|E|)n, B(0+) = 0 (N234). **It is answered for sets E in the middle of the interval** (Corollary K). N234 stays partial.

## Verdict (22 December 2026): VERIFIED
Both checks have passed, with two different proofs. No proof had to be changed. All fixes concern credits and wording.

## Accepted statements (all fixes included)
Notation: f(x) = Σ_{j≤n} b_j e^{λ_jx} with arbitrary complex b_j, λ_j; E_a = {a ≤ |x| ≤ 1}; |E| is Lebesgue measure; the constants C are absolute.
- **Theorem 1.** |f(0)| ≤ C n e^{Cna} max_{E_a}|f| for 0 < a ≤ 1/2.
- **Corollary 1** (Halász's normalization). |f(0)| ≤ C n e^{Cna} max_{a≤|x|≤a+1}|f| for 0 < a ≤ 1.
- **Theorem 2** (lattice with holes). K ≥ 8n, J ⊂ {1,…,K−8n+2}: |f(0)| ≤ C√(nK) C^{|J|} max_{1≤k≤K, k∉J} max(|f(k/K)|, |f(−k/K)|).
- **Corollary 3.** 0 < η ≤ 1, E ⊂ [−1+η, 1−η] measurable: |f(0)| ≤ (Cn/√η) exp(C(1+n|E|)/η) sup_{[−1,1]∖E}|f|.
- **Corollary K** (from Corollary 3 with η = 1/2; audit, Section 7). Let M ⊂ I = [0,1] be an interval such that both components of I∖M have length at least 2|M|, and let E ⊂ M be measurable. Then sup_I|P| ≤ C n e^{Cn|E|/|M|} sup_{I∖E}|P| for every sum P of n exponentials with real frequencies. In particular N234 has the answer yes, with B(x) = Cx, for all measurable E ⊂ [2/5, 3/5].
- **Proposition 4** (the order na is sharp). For odd n = 2m+1, a ∈ (0,1) and **0 < ε < 1** there is **f ≢ 0** with real frequencies and |f(0)| ≥ (1−ε) T_m((1+a²)/(1−a²)) max_{E_a}|f| ≥ ((1−ε)/2) e^{(n−1)a} max_{E_a}|f|. The explicit sum in Proposition 4 (b) even has |f(0)| ≥ ½ e^{π(n−1)a/(1+a)} max_{E_a}|f|.
- **Addendum** (`constructor_A2.md`). Theorem 5: |f(0)| ≤ C n^{3/2} e^{Cna} ∫_{E_a}|f| for 0 < a ≤ 1/4. Corollary 6: |f(0)| ≤ Cn sup_{[−1,1]∖E}|f| for |E| ≤ 1/(256n). Corollary 3′: in Corollary 3 it is enough that |E ∩ {1−η ≤ |x| ≤ 1}| ≤ η/(64n). Proposition 7: for q ≥ 2 and K ≥ 8q, Theorem 2 fails if J may be the set of all multiples of q.
- **N234, unions of intervals** (audit, Section 8; by Theorem 1 of Halász, unconditional). E ⊂ I a union of at most m intervals, |E| ≤ x, η = 3(4x)^{1/m} ≤ 1/4: sup_I|P| ≤ 30n² e^{6√η n} sup_{I∖E}|P|. For one interval (Proposition 10.2 of `paper/turan-small-sets`): (i) E ⊂ [0,δ] or E ⊂ [1−δ,1], **δ ≤ 1/2**: 30n² exp(6n√(δ/(1−δ))); (ii) E ⊂ [a,a+δ] ⊂ I, **δ ≤ 1/3**: 30n² exp(6n√(2δ/(1−δ))).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 4553209bc16b85808a5c841e6dcafdf5 (audited); 156e53363cb5fa0504e6f252e5787251 (now) | only Section 11, "Errata after the audit", was added |
| `constructor_A2.md` | ead8326b2ca207152d994083cb2ded4e (audited); c2f450462befe507227688cbd2867444 (now) | only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 1635129775322c532422ac2e056b6eba | hostile audit |
| `blind_statements_A.md` | 925ccd13b52164d417c56d142add5f96 | statements given to the blind reconstruction |
| `blind_reconstruction_A.md` | b8a0088256b1cfb25ce873b638514533 | blind reconstruction, level 1, final form of 01:25 PT |
| `NOTE_turan_small_sets.md` | dde46518e6aa35b136c49140e2998adc | on Halász's Theorem 1 and the paper |

`code_A/`: numerical tests, not used in any proof.

## Checks
- **Hostile audit A** (file of 00:40 PT). Theorems 1, 2, Corollaries 1, 3, Proposition 4 and the addendum VALID; required fixes F1–F6 (credits, wording), optional O1–O4. Section 8: the deduction for unions of intervals VALID.
- **Blind reconstruction A** (level 1, from the statements only; complete proofs at 01:02 PT, shorter final form at 01:25 PT). Everything VALID, own complete proofs; one correction (Proposition 4: f ≢ 0, 0 < ε < 1). The proof is different and shorter: the weight is the diagonal of the reproducing kernel of the polynomials that vanish at the points cosh(λ_j/K). The only imported theorem is Nazarov's Turán lemma on the circle (1993, Theorem 1.4), and for Theorem 1 even this is avoided.
- **Third reading** by the recorder (01:25–01:40 PT): both proofs line by line, the addendum, Corollary K, and the fixes; no error found. The proof on the sheet is the blind proof in condensed form, with a direct proof of Corollary K. Test of this text (50 digits, 36 configurations with n ≤ 4, imaginary, complex and nearly equal exponents, random holes): no violation.

## What was checked by whom
| Statement | Hostile audit | Blind reconstruction | Recorder | Sheet N234 |
|---|---|---|---|---|
| Theorem 1, Corollaries 1, 3, Theorem 2, Proposition 4 | valid | proved | read | item (vii) |
| Corollary K | stated and proved there | – (it follows at once from Corollary 3) | read, second proof | item (vii) (b) |
| √n in place of n (√K for √(nK), √(n/η) for n/√η) | only for na ≤ 1/8 | proved | read | mentioned, with the remark that one further reader has checked it |
| lower bound ½e^{π(n−1)a/(1+a)} | with sin(πa/(1+a)) in place of πa/(1+a) | proved | read | item (vii), sharpness |
| the polynomial factor cannot be o(√(n/log n)) | proved (Section 4 (b)) | proved (Section 7.4) | read | no |
| an L² form of Theorem 1 with √n | – | proved (Section 7.3) | read | no |
| Theorem 5, Corollaries 6, 3′, Proposition 7 | valid | not among the statements | read | no |
| unions of at most m intervals | valid (Section 8) | – | found it (conflict of interest: not an independent check) | item (vi) |

The printed form of the last result (`paper/turan-small-sets`, Section 10.2) was read line by line by a further, independent reader: correct, with four small corrections (`paper/turan-small-sets/READING_10_2.md`). For real frequencies Halász's inequality with the same constants also follows from Corollary 2.1 of Lorch and Russell, so this result does not rest on his unread proof.

**Not recorded as proved.** The better rate for unions of at most m intervals, exp(6n√(m(m+1)x/(1−x))) with the factor (30n²)^m (audit, Section 8, improvement 1), has been checked by one reader only. It is not on the sheet. *Update (22 December 2026, 23:18 PT):* checked since then, in a stronger form: Proposition 4.4 of `paper/turan-small-sets-2` has the rate exp(C(m|E|)^(1/2)·n), C an absolute constant, with the factor (30n²)^m. Its proof was found in paper audit 1 and checked by the writer and by paper audit 3, whose author derived every step again: correct.

## Fixes
F1–F5 and the correction of Proposition 4: errata E1–E6 in `constructor_A.md`. F6: `constructor_A2.md`. All of them are included in the statements above and in the text of the sheet.

## Known and new
- **Known.** (1) Two-sided inequalities without any condition on the exponents, with a constant C^n: Halász (footnote on p. 260 of the paper of 1983, which refers to Turán's book *On a New Method of Analysis and its Applications*, 1984; the Encyclopedia of Mathematics, "Turán theory", item F, quotes a theorem that gives (8e(a+1))^n); Nazarov 1993, Proposition 4.4. (2) Real exponents: P. Borwein, T. Erdélyi, Math. Ann. 316 (2000), Theorem 2.1, with the exponent Cn|E| and for all measurable exceptional sets. (3) na ≤ 1/8: from Borwein–Erdélyi, Proc. Amer. Math. Soc. 134 (2006), with √n. (4) Functions with period 1+a, for which E_a is a full period up to an arc of length 2a: Nazarov's complete Turán lemma (2000).
- **New as far as we can tell:** the exponent Cna for complex exponents, in particular for real frequencies, beyond na ≤ 1/8; Theorem 2; Corollaries 3 and K.
- **Not seen:** Turán's book of 1984 (so the exact form of Halász's two-interval theorem there should be compared), pp. 261–269 of Halász 1983.
- **N129:** no claim. Its sheet has the reference L. Lorch, D. Russell, *On some contributions of Halász to the Turán power-sum theory, II* (Varna 1987; Sofia 1988, 297–304), Corollary 2.1: for one-sided estimates the exponent 3.29n√a in place of 6n√a. The auditor and the recorder have read this paper in full.

## Open
N234 in general: measurable sets E that come near the ends of I or have positive density at all distances from a maximum point of |P|; the analogue of the Borwein–Erdélyi theorem for complex exponents and arbitrary measurable E; the sharp constant in the exponent (it is at least π as a → 0).

## Record
Sheets N234 (items (vi), (vii), previous results) and N129 (one reference), 01:40 PT, 22 December 2026. **Both stay partial**; literature status unchanged (N234 PARTIALLY SOLVED, N129 STILL OPEN).
