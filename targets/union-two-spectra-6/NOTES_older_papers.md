Curated by Paata Ivanisvili

# Dated notes for the older papers and targets on N132 (30 December 2026, PT)
The coordinator decides where they are added. No theorem of the older papers changes. "Paper 7" = `paper/zygmund-union-three-sums` (draft, two paper audits pending).

## 1. An open question of the second paper is answered (paper `zygmund-union-large-sets`, final)
Section 1.8, last sentence: "We also do not know ... whether a bound in terms of μ(E) holds for all unions of a lacunary sequence and a Sidon set." (Sidon set there: R ≤ 1.)
**Answer: yes**, even for the union of a lacunary sequence and an arbitrary set Λ_2 with R(Λ_2) ≤ R, for all E of positive measure; the bound depends only on the ratio of the sequence, on R and on μ(E). Reason: a lacunary sequence is a union of boundedly many B_3-sets; Theorem 1.1 of paper 7.

*For `paper/zygmund-union-large-sets/STATUS.md` (and, if the paper is changed again, as a note at the end of Section 1.8):*
"Note added on 30 December 2026. The last question of Section 1.8 has a positive answer: C(E,Λ_1 ∪ Λ_2) is bounded in terms of q, R and μ(E) for every lacunary sequence Λ_1 with ratio at least q > 1 and every Λ_2 with R(Λ_2) ≤ R (Theorem 1.1 of `paper/zygmund-union-three-sums`). The other questions of Section 1.8 are not affected."

*For `targets/union-two-spectra-2/AUDIT.md`, section "What stays open", second item:*
"30 December 2026: the second part (unions of a lacunary sequence and an arbitrary Sidon set) is settled, with a positive answer; see `targets/union-two-spectra-6/AUDIT.md`, Theorem 5."

*For `targets/union-two-spectra-2/constructor_A.md` (line that ends with "unions of a lacunary sequence and an arbitrary Sidon set"):* the same sentence.

## 2. Partial answer to Question 9.1 of the first paper (paper `zygmund-union`, final)
The test case (Λ_1 = A a finite set with R(A) ≤ 1, Λ_2 = {a + i(a)} with R(Λ_2) ≤ 2) has a positive answer if A or Λ_2 is a union of a bounded number of B_3-sets. In general it stays open; for the Erdős–Turán sets A_p named after the question paper 7 says nothing, because a subset of {0,…,2p²} that is a union of J B_3-sets has at most C·J·p^{2/3} elements, and A_p has p.

*For `paper/zygmund-union/STATUS.md`:* "30 December 2026: Question 9.1 has a positive answer if one of the two sets is a union of a bounded number of B_3-sets (Theorem 1.1 of `paper/zygmund-union-three-sums`); in general it is open."

## 3. Sentences "What remains open" in the other papers stay correct
`sidon-spectra-uniform` (Section "What remains open"), `zygmund-union-few-scales`, `zygmund-union-popular-differences`, `zygmund-union-transfer` (sections with the same title): all say that the question is open for two sets with R ≤ 1 and μ(E) ≤ 1/2. This is still true for general pairs. Possible addition to each STATUS.md:
"30 December 2026: for pairs in which one set is a union of a bounded number of B_3-sets the answer is yes for all E of positive measure (`paper/zygmund-union-three-sums`, Theorem 1.1)."

## 4. Use of the older papers
Paper 7 quotes from final papers only: Lemma 2.1(b), Lemma 2.2, Theorem 1.1, Theorem 8.1(a) of `zygmund-union-few-scales`; Theorem 1.2(b) of `zygmund-union-popular-differences`; Corollary 1.4(a), Lemma 2.1, Proposition 5.1 of `zygmund-union-transfer`; Section 1.8 of `zygmund-union-large-sets`. If numbers in these papers change, paper 7 must be changed too.
