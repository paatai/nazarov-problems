Curated by Paata Ivanisvili

# Second check: the answer to Problem 11.3 (Proposition 7.3)

22 December 2026, 03:09–03:20 PT. Checked: `code_audit3/optional_1.diff` (md5 c4e1286f029af3b972af7732b9ffe2a0), author: the first auditor of version 3. Compared with my own proof, `code_audit2_v3/optional_whole_segments.diff` (md5 fb611c1f753b82a7546e4506080dcd2f). The two were found independently.

## 1. Result

- **Proposition 7.3 of the first auditor: VALID.** Statement and proof are correct and complete.
- **Print his version, not mine.** It is stronger. The text with small corrections of wording is ready: `code_audit2_v3/problem_11_3_insert.py` (7 replacements).
- With it Problem 11.3 is answered (yes, for every κ ≤ 1), and the problem must be deleted.

## 2. Line-by-line check

Notation as in the diff; v = F(x), cells [j/N,(j+1)/N).
1. *Parameters.* τ < s/4 and τ < 1−s give 0 < θ_j < 1. As ε'N is an integer, each of the two groups with ∓τ has exactly ε'N cells, so Σθ_j = N(1−s) and μ(C) = s. B lies in the gaps, because θ_j = 1−s ≥ q in the middle cells; there are (1−4ε')N of them, so μ(B) = (1−4ε')(1−ε')q ≥ q−5ε'. C is relatively closed, because the gaps are open.
2. *(7.3).* For x ∈ C the part of its cell to the left of v belongs to C. So F_C(x) = s^{−1}(Σ_{i<j}(1−θ_i)/N+v−j/N), and subtracting v gives (7.3). The values of d_j are right; d = τε'/s ≤ ε'/4; d_j ≥ 0, hence T(x) ≥ x.
3. *Points of C without B on their segment.* Nothing to prove. This includes the largest point of C, where T(x) is the right endpoint of K, possibly +∞.
4. *d/2 ≤ D ≤ 2d.* If [x,T(x)] meets B, then v < 1−2ε' and v+D > 2ε'. From v+D ≤ j/N+d+1/(sN) one gets j/N > 2ε'−d−1/(sN) > ε' for large N. Either d_j = d, or d−d_j = (τ/s)(2ε'−j/N), which is at most ¼(d+1/(sN)). Correct. The interval F([x,T(x)]) lies in [ε',1−ε'], since v+D < 1−2ε'+2d ≤ 1−3ε'/2.
5. *Counting.* An interval of length D meets at most ND+2 cells; (ND+2)/N ≤ D(1+4/(Nd)). The change from μ to length costs the factor ϱ at most. Correct.
6. *Order of the choices.* ε' first; ϱ → 1 as τ → 0 by uniform continuity on a compact set, so ϱ(1−ε') < 1 for small τ; then N. Correct.
7. *Last assertion.* φ_{κ,δ}(s) = M_κ(s,1;δ) > s for κ > −∞, s < 1; take ε ≤ φ_{κ,δ}(s)−s. Correct for every κ ≤ 1. Continuity and positivity of κ-concave densities: Borell's description in Section 1.1.
8. *Remark on κ = 1 and one gap.* T sends both endpoints of J = (a,b) to a/(1−b+a) ∈ [a,b]; (H_T) at a and at b gives |J∖A| ≤ δ|J|, that is μ(A) ≥ 1−δ(1−s) = φ_{1,δ}(s). Correct.
9. *Remark on (1.5).* Its right side is at most c ≤ 1−δ. Correct.

*Numerics* (own program, `code_audit2_v3/check_prop73.py`; uniform, exponential, Pareto, normal; four sets of parameters each): the quotient |B∩[x,T(x)]|/|T(x)−x| stays below δ at all tested points of C, and μ(C), μ(A) have the stated values. The example with two gaps in `AUDIT_paper_3.md`, Section 5(a), is correct too (checked by hand).

## 3. Comparison

| | First auditor | Second auditor |
|---|---|---|
| Statement | for *every* s = μ(C): μ(A) < max{s,1−δ}+ε; so for s ≥ 1−δ nothing better than μ(A) ≥ μ(C) | for μ(C) → 1 only: 1−μ(A) ≥ q(1−μ(C)), every q < 1 |
| Construction | many small gaps everywhere, small displacement | 2k+1 gaps near the median |
| Length | about ¾ page | about ¾ page |

His statement implies mine: take s close to 1 and ε = (1−q)(1−s). Both proofs are complete; there is no reason to print both.

## 4. Consequences in the other sections of the diff

Abstract, Sections 1.4, 1.8, 7.1, 7.4, 8.4 and the deletion of Problem 11.3: correct and complete. No other place refers to the problem. Section 1.5 ("the whole segments do not suffice for these measures either") stays true. The label numbers after Section 7 do not change.

*Corrections of wording that I made in the final text:*
1. "any κ-concave measure", "every measure on the line" (abstract, 7.1, 7.5): point masses and measures without a density are excluded; now "with a density" or "that is not a point mass".
2. 7.5: "long segments" → "segments that are long compared with the gaps"; one sentence that explains the two groups with ∓τ.
3. Remark on κ = 1: the common image of the endpoints is given, J is open.

## 5. How to insert

`python3 code_audit2_v3/problem_11_3_insert.py main.tex`. Each old text occurs exactly once. Tested on version 3 as it is, after `code_audit3/fixes.diff`, after `code_audit2_v3/fixes.diff`, and after both: always 32 pp., no warnings. After the fixes of the first auditor the abstract has 1918 characters (limit of arXiv: 1920).
Both sets of fixes change the sentence "The known proofs of (1.4) use localization". Together: "All proofs of (1.4) that we know use localization (compare the comment after Theorem 1.3 in [BM], …)".

*For the writer, not necessary:*
- Theorem 1.4 (κ = 0) is now only of interest because it needs one gap. It is correct and may stay. Without it (Sections 7.2, 7.3, Remark 7.1) the paper would be about two pages shorter; Section 7.4 would then have to start from Proposition 7.3.
- One more sentence would be true, but nobody except me has checked it: by the proof of Corollary 7.2 the same holds for the Knothe map and the Brenier map of a product μ⊗λ as there, for example for the uniform measure on a cube.

## 6. Other files that change with it

Sheet N105, item (b) of "Our progress" (now for κ = 0 only), and the index text ("whole segments … are not enough even for n = 1 (κ = 0)"): for every κ ≤ 1. `targets/dilation-transport-2/AUDIT.md`, point 3 of "What is settled" ("The half on the line, κ ≠ 0, is open"): answered. Level of the checks: two independent proofs, and this line-by-line check of the printed one.
