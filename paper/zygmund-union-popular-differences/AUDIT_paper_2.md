Curated by Paata Ivanisvili

# Paper audit 2 of `paper/zygmund-union-popular-differences` (N132)

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 4 minor, 4 cosmetic. All theorems, corollaries, lemmas and both propositions are true as printed, and their proofs are complete and correct. The four minor issues are sentences about the results (abstract, Sections 1.3, 1.5, end of Section 7), not steps of a proof.

main.tex read: md5 b8b83d67324f1badb3f29509ef805744 (version 1.0; repository at commit 288ab1c94, which contains fb3ae3fbe). Started 30 December 2026, 00:52 PT; finished 01:03 PT. The report of the other auditor was not opened.

## 1. Table of statements

| Statement | Verdict | What I did |
|---|---|---|
| (1.3); R(A∪B) <= 4R without popular differences | VALID | derived |
| Definition 1.1 and the two remarks after it | VALID | derived (empty sum for n < K^2; monotone in K) |
| Theorem 1.2(a) | VALID | derived; (4.1)–(4.3), both cases s <= 1, s > 1 |
| Theorem 1.2(b), (c) | VALID | derived; Steps 1, 2; exceptional set and side may depend on n and j; reflection; the case of an empty C_j |
| Corollaries 1.3, 1.4, 1.5 | VALID | derived; constants 4Q/K', eps_0/(2R^2) |
| Theorem 1.6 | VALID | derived; Steps 1–3, constant 1/cos(π/2L) <= √2 for L >= 2 |
| Corollary 1.7 | VALID | potentials checked in both cases |
| Corollary 1.8(a), (b) | VALID | derived; order of the quantifiers in (b); sup over l of eps_l(K) tends to 0 |
| Lemma 2.1 | VALID | compared with Iv4, Lemmas 2.1(b) (J = 2), 2.2, whose proofs I read |
| Lemma 2.2(a)–(c) | VALID | all constants recomputed |
| Lemma 2.3, (2.5) | VALID | D = 0 derived; D >= 1: statement and proof of Iv4, Lemma 4.2 read, hypotheses agree |
| Lemma 2.4 | VALID | derived |
| Lemma 3.1 | VALID | derived; 3000 comparisons in random examples |
| Lemma 3.2 (main lemma) | VALID | every step and constant: far levels σ/4, near levels σ/8 + σ/16 + σ/8; eps_1 depends on R, σ only |
| Proposition 7.1(a)–(c) and the paragraph after it | VALID | compared with Iv1, Theorems 1.2, 1.3, and Iv4, Theorem 1.1 |
| Proposition 7.2(a), (b) | VALID | derived; 84 random examples (L <= 8, V <= 5): R(A), R(B) <= 1, all multiplicities as stated |
| Proposition 7.2(c)(i)–(v) | VALID | derived; (iv) does not cover all of Iv2, Theorem 4, see issue 4 |

## 2. Necessary changes (numbered; old text, new text)

**1 (minor). Abstract, line 46.** The one-sided parts (b), (c) of Theorem 1.2 need ε(K) → 0; a fixed small part, as in (a), is not enough for the proof. The abstract says "it is enough to know this", which means the same condition.
Old: `It is enough to know this for the $r$ on one side of $0$, outside a bounded number of dyadic intervals, and after a division of $A\cup B$ into a bounded number of pieces.`
New: `If this part tends to $0$ as the bound for ``many'' grows, it is enough to know this for the $r$ on one side of $0$, outside a bounded number of dyadic intervals, and after a division of $A\cup B$ into a bounded number of pieces.`

**2 (minor). Section 1.3, line 156.** The theorems "just quoted" contain \cite[Theorem 1]{Iv2} (μ(E) > 1/2), \cite[Theorem 1.5]{Iv1} (arcs) and \cite[Theorem 1.3]{Iv4} (μ(E) > 1/3). They do apply to these pairs, as line 557 says for the last one.
Old: `give one bound for all sets of positive measure, while in the hypotheses of the earlier theorems just quoted the parameters are unbounded.`
New: `give one bound in terms of $\mu(E)$ for all sets $E$ of positive measure, while in the hypotheses of the earlier theorems for all sets of positive measure the parameters are unbounded.`

**3 (minor). Section 1.5, line 170.** The results on few digits, on Sidon constants and on $\Lambda(q)$-constants $O(q)$ are not contained in Theorem 1.2, and they exclude further families. (The sheet has it right.)
Old: `and that are not covered by Theorem~\ref{thm:W}.`
New: `and that are covered neither by Theorem~\ref{thm:W} nor by the earlier results quoted in Section~\ref{ss:known}.`

**4 (minor). Proposition 7.2(c)(iv), lines 517, 522, 552, 557.** Line 557 says that the hypotheses of \cite[Theorems 4, 5]{Iv2} are not satisfied with bounded parameters. But (iv) needs N_{j+1} >= (2D+2)N_j for *all* j. In Theorem 4(b), (c) of Iv2 the first ratios can be smaller, and in Theorem 4(a) the ratio Q is not specified. Some condition is needed: for D = d = 2 and N_j = 2^j−j we have N_{j+1} >= 2N_j and N_{j+1}−2N_j = j−1, so Σ contains all positive integers. The repair is easy.
Line 517, old: `Let $J,D,d,K,R'\in\N$,` new: `Let $J,D,d,K,R',j_0\in\N$,`
Line 522, old: `for some positive integers $N_j$ with $N_{j+1}\ge(2D+2)N_j$;`
new: `for some positive integers $N_1<N_2<\cdots$ with $N_{j+1}\ge(2D+2)N_j$ for all $j\ge j_0$;`
Line 552, new text of the whole item:
```latex
(iv) We count the elements of $s+\Sigma$ in $[1,H]$. There are at most $(2D+1)^{j_0}$ possibilities for the digits $k_j$ with $j<j_0$; we fix them. Let two of the remaining elements have the digits $(k_j)$ and $(k_j')$, and let $j\ge j_0$ be the largest index with $k_j\ne k'_j$. Since $\sum_{j_0\le i<j}N_i\le\frac{N_j}{2D+1}$, the modulus of their difference is at least $N_j-2D\sum_{j_0\le i<j}N_i\ge\frac{N_j}{2D+1}$. As it is smaller than $H$, we have $N_j<(2D+1)H$. So these elements have the same digits $k_j$ for all $j\ge j_0$ with $N_j\ge(2D+1)H$. At most $h=1+\log_2((2D+1)H)$ indices $j\ge j_0$ remain. So there are at most $(2D+1)^{j_0}(1+2Dh)^d$ elements of $s+\Sigma$ in $[1,H]$. But the $V^2$ numbers $x_1(z)$ are in $[1,H]$, and $H=(LV^2)^4+1$. So $V^2\le(2D+1)^{j_0}(1+2Dh)^d$, which is false for large $V$.
```
Line 557, after "are not satisfied with bounded parameters." add: `(In \cite[Theorem~4(a)]{Iv2} we may take $Q\ge2D+2$. In parts (b) and (c) of that theorem $N_{j+1}\ge(2D+2)N_j$ for all $j\ge j_0$, where $j_0$ depends only on the data of the theorem.)`

**5 (cosmetic). Lines 544 and 557.** Part (a) shows r_i(v) ≠ r_{i'}(v') only for i, i' of the same parity; for different parity one needs the size of these numbers.
Line 544, old: `By (a) the numbers $r_i(v)$, $1\le i<L$, $v\in[V]$, are different.` new: `By (a), and since $r_{i+1}(v')\ge50\,r_i(v)$, the numbers $r_i(v)$, $1\le i<L$, $v\in[V]$, are different.`
Line 557, old: `By (a) no $r>0$ is popular together with $-r$,` new: `Since the numbers $r_i(v)$ are different, (a) shows that no $r>0$ is popular together with $-r$,`

**6 (cosmetic). Section 1.4, line 165.** The frequency r_0 < 0 is still there, so Jensen's inequality alone never suffices at this place.
Old: `This contradicts Jensen's inequality, or its version for few dyadic intervals from \cite{Iv4}.` new: `This contradicts the version of Jensen's inequality for few dyadic intervals from \cite{Iv4}.`

**7 (cosmetic). Section 1.4, line 163.** The estimates with o(1) do not hold at every point.
Old: `and $g=-\frac12+o(1)$ on $E$ as $n\to\infty$,` new: `and $g=-\frac12+o(1)$ on $E$ as $n\to\infty$, where $o(1)$ stands for functions that tend to $0$ in $L^2(\T)$,`

**8 (cosmetic). Section 1.3, line 154.** Theorem 5 of Iv2 needs divisibility, not only growth.
Old: `with respect to a sequence that grows fast enough \cite[Theorems~4, 5]{Iv2};` new: `with respect to a sequence that grows fast enough, or in which every term divides the next one and the ratios are large in terms of the digits \cite[Theorems~4, 5]{Iv2};`

## 3. Introduction, quotations, credits
- Quotation of Nazarov (line 62): agrees word for word with `catalog/papers/P005.md`, `targets/zygmund-union/NOTE.md` (both from the author's archived draft) and with the third paper. I could not open the source myself (robot check on the author's page; web archive and Math-Net not reachable).
- Earlier papers: all quoted numbers and hypotheses compared with the four main.tex files (Iv1: Theorems 1.1, 1.2, 1.3, 1.5; Iv2: Theorems 1, 4, 5; Iv3: Theorems 1.1, 1.2, Lemma 6.1; Iv4: Theorems 1.1, 1.3, Lemmas 2.1, 2.2, 4.2, Section 8). They agree, except for issues 2, 4, 8. The grid example (n = p(p−1), at most 8p^2 integers, at most p−1 representations, contribution >= n^2/8) follows from Steps 1, 2 in Section 8 of Iv4.
- Mikheev and Hare: data agree with Crossref. The books and papers themselves were not opened.
- The question is answered only under hypotheses, and abstract, Section 1.1 and Section 1.5 say this clearly. No novelty is claimed. Credits are correct.

## 4. Sheet N132
Items (xx)–(xxiii), the relation to the earlier items, the outline and the open part agree with the paper and are correct. One change (same as issue 1) in the head, "Our progress":
Old: `it is enough to know this on one side of $0$, outside boundedly many dyadic intervals, and` new: `if this part tends to $0$ as the bound for ``many'' grows, it is enough to know this on one side of $0$, outside boundedly many dyadic intervals, and`
Optional: in the relation paragraph add "(with $Q\ge2D+2$ in (xi)(a))". Update "version 1.0, paper audits pending" after the audits.

## 5. Formal points
First page and pdfauthor correct; acknowledgments sentence exact; no other product or company name; no e-mail address; no "??" in the PDF; 13 pages; the text of the PDF agrees with main.tex (compared by a program). I did not compile (no TeX system here). md5 in STATUS.md agrees with main.tex.

## 6. Optional improvements
1. Proposition 7.1(b) holds for any number J of translates of one set Γ, if R(A), R(B) <= R: divide A∪B into the parts in Γ+s_1, …, Γ+s_J; for each pair (i,j) only k = s_j−s_i can have more than R(Γ) representations, so (c) applies with D = 1. Then Section 1.3 can say "on boundedly many translates".
2. Say in Section 1.2 why Theorem 1.6 is needed besides Theorem 1.2: the example in `targets/union-two-spectra-popular/text_theorems_XWZ.md`, Section 8, is on the sheet, but not in the paper.
3. The letter σ is used for a side of 0 and for a small number; in Section 5 write τ or s for the side.
