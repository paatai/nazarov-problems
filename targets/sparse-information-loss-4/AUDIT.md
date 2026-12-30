Curated by Paata Ivanisvili

# AUDIT — target `sparse-information-loss-4` (N028, part 4: m-linear operators; 22 December 2026, PT)

**Question.** A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), Section 14: "… we can (at least, as a first approximation) forget about the Calderón–Zygmund theory altogether and just consider sparse operators A_{𝒮,m} instead. How much information will be lost on this way?" The question is asked for all m. Parts 1–3 (`targets/sparse-information-loss/AUDIT.md`, `-2`, `-3`) are for m = 1, except that for the whole class of operators nothing is lost for every m.

## Verdict (22 December 2026, 09:05 PT): VERIFIED — partial answer

R_1^{(i)} has the kernel (x−y_i)_1|(x−y_1, …, x−y_m)|^{−mn−1}. The number of functions without weight decides.

1. **At least two functions without weight, m ≥ 3** (Theorem 1). For all pairs of weights σ, w (first function, target), 0 < p < ∞, and exponents 1 < p_2, p_3 ≤ ∞ of the two functions: ‖A_{𝒮,m}‖ ≤ C‖R_1^{(3)}−R_1^{(2)}‖. Nothing is lost, already for one operator.
2. **One function without weight, m = 2** (Theorem 2). ‖A_𝒮‖ ≤ C(log(e+[w]))^{1/2} max(‖R_1^{(1)}‖, ‖R_1^{(2)}‖); the exponent ½ cannot be lowered for n ≥ 2, p_1 = p = 2, p_2 = ∞.
3. **The same weight w ∈ A_{mp} for all functions, m ≥ 2** (Theorem 3). The loss is at most (log(e+[w]))^{1/2}[w]^{1/(mp−1)} against R_1^{(1)}, R_1^{(2)}. For every finite family of homogeneous kernels with a common zero (u, …, u), for instance R_1^{(1)}, …, R_1^{(m)}, n ≥ 2, the loss can be at least [w]^{1/((m+1)p−1)}. Also [w] ≤ CN(w)^{p(m+1)/m}.
4. **Two weights** (Theorem 4). For every m there is a pair with infinite loss against all operators T with T(1, f_2, …, f_m) bounded modulo constants; for m = 2, n ≥ 2 there is one against R_1^{(1)}, R_1^{(2)}; an upper bound with (1+log(A/a))^{1/2}.

*Does Theorem 1 answer a part of the question completely?* Yes, for one class of inequalities: m ≥ 3 and two functions without weight, with exponents greater than 1. The question as a whole stays open; N028 stays **partial**, the literature status UNCLEAR.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 6e230f7b76f81062ff989a6e68b9ca73 (audited), dcd1058a3fadc1fca80a81525d35a9bb (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 75ee578f9346fb0bf0af83c556ca93e2 | hostile audit |
| `blind_statements_A.md`, `blind_hints_A.md` | 3b9bfe836b7824b80e9a35f18c44354f, dd9f146e9eb92b8c31b4b17e9e1d99ca | the hint file was not opened by the blind reconstruction |
| `blind_reconstruction_A.md` | 025e810b6df72417405166d5e60f9a1f | level 1 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical tests, not used in any proof.

## Checks

- **Hostile audit A** (08:17–08:42 PT). All statements VALID, no gap. Fixes F1–F4 concern credit and wording.
- **Blind reconstruction A** (level 1, 08:17–08:54 PT). All statements VALID, with own complete proofs; no correction.
- **Third reading** (08:54–09:05 PT) by the recorder, who is the author of the hostile audit and opened the blind report after his verdict was final. All proofs read line by line; no gap.
- Theorem 2(b) and Theorem 4 (a), (b) use results of part 1 (its Theorem 3, Theorem 5(b), Theorem 6, Lemma 5), which are verified; the quotations were compared.

| Statement | `constructor_A.md` | `blind_reconstruction_A.md` |
|---|---|---|
| Theorem 1 | random signs on both free functions; shifted cubes give a kernel of one sign | the same idea, found independently, without shifted cubes: both functions live on parts of the same disjoint sets. The sheet has this proof, complete |
| Theorem 2 (a), 4 (c) | random signs, level sets of the averages, principal cubes | random signs, sorting by the size of ⟨ν⟩⟨σ⟩^{p/p_1′}, testing theorem |
| Theorem 2 (b) | Littlewood–Paley decomposition in the variables other than x_2 | decomposition in scales and cancellation in x_1 |
| Theorem 3 (a) | duality and two families of principal cubes | reduction to a linear positive operator |
| Theorem 3 (b) | core, annuli and peaks | the same idea, another weight |
| Theorem 3 (c) | two adjacent cubes | two adjacent cubes |
| Theorem 4 (a), (b) | reduction to linear operators, gluing | the same |

**Additions of the hostile audit** (Section 6 there; one proof each, not on the sheet). A1: a pointwise form of Theorem 1; the pointwise inequality is contained in both proofs of Theorem 1, only the extension to weak type and to general quasi-Banach lattices has one proof. A2: one free function and m−1 functions with the same weight lose at most the root of a logarithm.

## Fixes

F1–F4 are listed as errata at the end of `constructor_A.md` and are applied on the sheet.

## Known and new

- **Known:** the theory of multilinear Calderón–Zygmund operators (Grafakos and Torres 2002); that the boundedness of all m-linear Riesz transforms implies the condition for multiple weights (Lerner, Ombrosi, Pérez, Torres and Trujillo-González 2009, Theorem 3.11); the sharp bounds of A_{𝒮,m} by the characteristic alone (Li, Moen and Sun 2014). Theorem 4(a) is a corollary of part 1.
- **New as far as we can tell:** Theorems 1, 2, 3 (a), (b), 4 (b), (c). Two literature searches (audit and blind reconstruction) found no paper that bounds m-linear sparse operators by given m-linear operators.

## Open

- The exact exponent in item 3 (for p = 2 between 1/(2m+1) and 1/(2m−1)); all components R_j^{(i)} together; different weights for the different functions.
- Item 2 for all components R_j^{(i)} together, for n = 1, and the sharpness for other exponents: is the root of the logarithm needed? A sufficient condition for "nothing is lost" is in Section 8 of `constructor_A.md`, (O1).
- Upper bounds for classes of m-linear operators with cancellation, as in part 1 for m = 1.

**Dated note, 30 December 2026, 03:20 PT:** the second point is answered for n = 1. For 1 < p < ∞ and any two weights nothing is lost, and one operator, R^(1) − R^(2), is enough; the sufficient condition in (O1) holds. See `targets/sparse-maximal-function/AUDIT.md`. For n ≥ 2 it stays open.

*Not to be written:* that the exponent in item 3 is known; that the root of the logarithm is needed for all bilinear Riesz transforms together; that the question of Lerner and Nazarov is solved.

## Recorded

22 December 2026, 09:05 PT, together with parts 2 and 3: sheet N028 (Theorem 10 and the text after it, with a complete proof of part (a)), index entry `/tmp/coord/yaml/N028.yaml`, `/tmp/coord/log/N028.md`, `/tmp/coord/progress/N028.md`, `catalog/openness/A2_weights.md` (block P103-Q1).
