Curated by Paata Ivanisvili

# N189 / N190, new passages (Proposition F, Solomyak 1997, Lalley 1997): fresh reader

Started Tuesday 29 December 2026, 22:06 PT. FINAL, 22:29 PT

**VERDICT. All new passages of N189 and N190: VALID.** Statements, proofs, constants, the four examples and the sentences on the literature are correct, and the sheets claim no more than what is proved. Recommended: one outdated older sentence and two wordings (exact LaTeX in Section 5); none of them affects the correctness of a new passage. *Not done:* the printed page of Solomyak (1997) was not accessible; I compared with an indexed text (Section 4).

**Note on the assignment.** It describes Proposition F as "null sums ... with irrational log b/log a". The sheet does *not* say this: all examples have **rational** log b/log a = q/p, and the sheet states that nothing follows for irrational ratios. The sheet is right; the sentence in the assignment is not, and it should not be copied into a log or a report.

## 1. The diff against the bases
Bases (commit 59a98587f) and new files have the md5 sums of SHEET_READY.txt. The diff contains exactly the passages listed in INTEGRATION.md (c), nothing else.

## 2. Own exact computation of the examples (`n189L_fresh_reader_code/count.py`)
Integer vectors in Z[θ], recursion S_{n+1} = θ^{pq}S_n + D, written before I looked at the existing programs.
| P, (p,q) | N_1, ..., N_n | θ^{npq} | other roots | d_a+d_b |
|---|---|---|---|---|
| x²−3x+1, (1,2) | 7, 49, 327, **2145** | 2206.99 | ≤ 0.382 | 1.080315 |
| x³−2x²−x−1, (1,2) | 7, 49, 311, 1921, 11767, **71873** | 74468.99 | ≤ 0.627 | 1.112185 |
| x³−x²−1, (3,4) | 111, 9801, **832499** | 946781.0 | ≤ 0.827 | 1.057792 |
| x²−x−1, (2,5) | 123, **12249** | 15126.99 | ≤ 0.619 | 1.008294 |
| x⁴−2x³−x²−x−1, (1,2) (in the text) | 7, 49, 311, **1953** | 2037.74 | ≤ 0.763 | 1.091627 |

All printed values of a, b, d_a+d_b, N_n, θ^{npq} are correct (truncated, as "…" says); n is the smallest one in each line; all P are irreducible (no rational root; the quartic is not needed for the Proposition); θ is a Pisot number; r ≥ 1/(2^{p+q}−1) in all lines, so they lie outside Solomyak's range.

## 3. The new passages, one by one
| Passage | What I checked | Result |
|---|---|---|
| N190, Sect. 2, "The condition ... is needed" | own proof: a^q = b^p = r; blocks of q and p digits give 2^{p+q} translates of r(C_a+C_b); all ones/zeros and zeros/all ones both start at 1−r; dim ≤ log(2^{p+q}−1)/log(1/r) < 1; d_a+d_b = log2^{p+q}/log(1/r); a, b < ½ because 2^{p+q}−1 > 2^q, 2^p. Tested for all coprime p, q ≤ 12 (273 cases). Constants 1.261..., 1.068..., 8^{−1/2}, 7^{−1/2} | correct |
| N190, "Part (a) beyond the thickness range" | Solomyak, Theorem 1: for every γ, for almost every λ with sum of dimensions > 1 | correct |
| N190, 3.B, Remark (4) | NPS, Section 1 (Senge-Straus: no decay of the transform of μ_a∗μ_b only if both are Pisot *and* log b/log a is rational) and Section 4 (Salem: decay for every real λ ≠ 0 if 1/a or 1/b is not Pisot). The two cases cover all pairs; decay gives equidistribution mod 1 | correct |
| N190, 3.D (3) | 3^n·2a^n → 0; C_a+λC_a = [0,1+λ] near λ = 2 because a > ¼ is a strict condition | correct |
| N190, 3.F, Proposition F and proof | Section 2 above; K = ∪(x+r^nK), N_n^k intervals of length 2r^{nk}; θ^{npq}x ∈ Z[θ] because all exponents are ≥ 0; d_a+d_b > 1 from θ^{pq} < 2^{p+q} | correct |
| N190, 3.F, "What this says" | says only that λ = 1 is an algebraic null scaling for these pairs, and that nothing follows for irrational ratios | correct, no overclaim |
| N189, Sect. 2, new item | pointer; "some of the pairs with a ≠ b are algebraic" (take r rational in the range) | correct |
| Bibliography | all seven DOIs, volumes and pages against the DOI registry | correct |
| PDFs | both sources compile without errors in the repository layout, 12 and 15 pages; the table is printed correctly | correct |

## 4. Literature: what I read
* **Solomyak 1997.** I did **not** see the printed page: the publisher answered 403, the web archive 429 (too many requests), the author's old pages are gone. I read the indexed text (Theorem 1, Remarks 1-4, references); the words are readable, some formulas are garbled. Remark 2 there, in his notation K_γ+K_λ: "All known exceptions lie on the family of curves λ = γ^θ where θ is rational"; for λ = γ^{p/q} the sum "is a union of 2^{p+q}−1 translated copies of γ^p(K_γ+K_λ)"; hence measure 0 "for the arc ... corresponding to γ ∈ [2^{−(p+q)/p}, (2^{p+q}−1)^{−1/p})" (this interval is printed as "[22(P+q)/P, (2Ps4 -l)-"p)" in the index; the reading is forced by the proof); Keane and Smorodinsky investigated θ = 2; "Results of [2] suggest that there are exceptions on the curves λ = γ^{p/q} beyond the arcs described above", [2] = Keane, Smorodinsky, Solomyak. With r = γ^p this is exactly the range on the sheet, and all sentences on the sheet about this paper agree with it.
* **Peres-Shmerkin**, arXiv:0705.2628, p. 3: after (4) "This is folklore and can be seen as follows", with the two squares that have the same projection. Agrees.
* **Lalley 1997** (indexed text): Prop. 1 (|Λ_m|^{1/m} → λ by submultiplicativity), Prop. 2 (dim = log λ/log β), Lemma 1 (covering by |Λ_m| intervals). The credit is correct.
* **Pourbarat**, arXiv:1306.5880v10, Section 4, Prop. 5: α = γ^{−3}, β = γ^{−2}, dimension of C_α−(2/γ)C_β < 1, sum of dimensions 1.2003. Agrees. My count: N_n = 21, 369, 6357, 109281, 1878165, a factor 17.19 per step against γ⁶ = 17.94 (consistent; not a proof).
* Ngai-Wang, Jiang, Keane-Smorodinsky-Solomyak: only the bibliographic data.

## 5. Recommended changes (exact LaTeX)
**(1) Outdated sentence, N190, Section 2, item "Part (b) for integers"** (not a new passage; noticed by the integrator, and I confirm it: the item "Part (a) for integers" below it says the opposite). Replace
`so part (a) for two integers $1/a$, $1/b$ is a case of this question that remains open.`
by
`so part (a) for two integers $1/a$, $1/b$ is a case of this question; for $\lambda=1$ it has been answered since, see the item on part (a) for integers below.`

**(2) Wording, N190 and N189, heading of the new item in Section 2.** "Is needed" can be read as "necessary for every pair", but for some pairs with a rational ratio the sum has positive measure (for example $C_{1/3}+C_{1/3}=[0,2]$). Replace in both sheets
`\item \textbf{The condition $\log b/\log a\notin\mathbb Q$ is needed (refereed).}`
by
`\item \textbf{The condition $\log b/\log a\notin\mathbb Q$ cannot be omitted (refereed).}`
In `yaml_changes.yaml`, `our_status` of both problems, in the same way: "is needed" -> "cannot be omitted".

**(3) Wording, N190, first two sentences of Subsection 3.F.** Replace
`The question excludes pairs with $\log b/\log a\in\mathbb Q$, and this is necessary by the result of Solomyak quoted in Section~\ref{sec:prev}.`
by
`The question excludes pairs with $\log b/\log a\in\mathbb Q$. By the result of Solomyak quoted in Section~\ref{sec:prev}, null sums with $d_a+d_b>1$ occur for every positive rational value of $\log b/\log a$.`

## 6. Not checked
The other results of the two sheets; the programs of the target folder (I used my own count instead); the search for further pairs beyond the one example named in the text; the later versions of arXiv:1306.5880.
