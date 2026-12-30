Curated by Paata Ivanisvili

# N223 (Lebesgue constants of dilates of nonconvex sets), part 3: hostile audit

Text: targets/lebesgue-constants-nonconvex-3/constructor_A.md. Read: version 1, md5 842c4af5f7c9186f22c6534252b2ab3c (22:49 PT). A version 2 (md5 ab1e1c279a567ac617a28ae350d840ee, 22:57 PT) with a further Theorem 4 and Corollary 5 appeared while I was reading; see part B.

## Summary
**Verdict.** Version 2 (md5 ab1e1c279a567ac617a28ae350d840ee; it contains version 1 unchanged in content): Theorem 1, Corollaries 2, 3, Theorem 4, Corollaries 5, 6 are **VALID**; I found no gap. The text is **VALID WITH FIXES**: no fix touches a proof.

| No. | Issue | Kind |
|---|---|---|
| 1 | Gowers' question is misquoted: in [P] all nonempty rows are large, and in this form Hanson answered it in 2021; the version with arbitrary further rows is a new, stronger question (full text of the fix: C1) | to be fixed |
| 2 | Bloom–Green: Lemmas 2.1, 2.2 and Proposition 3.1, not 4.2, 4.3, 4.4 (C2) | to be fixed |
| 3 | one sentence on the passage from W to R is missing (D3) | to be added |
| 4 | say that Corollaries 3 and 6 are automatic in directions in which already the square has intermediate lines (D1) | to be added |
| 5 | r ≥ N/2−3/2 for odd N (A1); bibliographic data of [Pi] (C3) | cosmetic |

**Deciding points** (own derivations in A1, B): (a) every term of g_iP_i and g_iP_i² has exactly one frequency q in the second variable, q ∉ E, so it costs at most s^{(1−ε)/2}·½s^{−1/2+ε/4} = ½s^{−ε/4}, and there are at most t^{4t} ≤ s^{ε/5} such terms; (b) in Theorem 4 the class is free of thin rows with probability 1−O((XY)^{−3ε/4}), while the tree value is large with probability ≥ κδ/144, a constant.
**Petridis' and Hanson's theorems** are quoted correctly and are not used in the proofs.
**(1) The question of the sheet.** Not answered, and the text does not claim it. For a fixed set W hardly anything new; for the equivalent lattice statement (i) of the sheet new sufficient conditions and new necessary properties of a counterexample (D6). Main result for the sheet: Theorem 4 with Corollaries 5, 6, not Theorem 1.
**(2) Novelty and credit.** Theorem 1 (robust form of Petridis' theorem) and Theorem 4 (robust form of Hanson's theorem) were not found in the literature (short search); the methods are known, the additions are small. Two strengthenings with proofs are in Part E. The addendum constructor_A2.md (Theorem 7, Example 8) is also VALID (Part F).
**Not checked:** the proofs of (M), (T) and item (i) on the sheet; Section 6 of the text (heuristic remarks on where the method stops); the statement "[computed; fails]" there.

# Part A. Version 1: Theorem 1, Corollaries 2, 3

## A1. Line by line
| Step | What I checked | Result |
|---|---|---|
| Lemma 1 (a) | \|ĝ\| is Lipschitz, so its Fourier series converges absolutely and h, ρ_g are defined; Re h = \|ĝ\|; ‖h‖₂² = c₀²+4Σ_{n<0}\|c_n\|² ≤ 2‖ĝ‖₂²; \|e^{−z}−1\| ≤ \|z\| for Re z ≥ 0 | correct |
| Lemma 1 (b) | e^{−bx}+cx ≤ 1 on [0,1]; ‖G‖₂ ≤ c r₀^{−1/2}Σ2^{−i} ≤ 2c r₀^{−1/2}, 2c = 0.4424 | correct |
| Lemma 1 (c) | telescoping identity; A_i initial segments of B; c(1−√2/4) = 0.1430; J ≥ log₄(n/r₀); 0.14/log 4 = 0.10099 | correct |
| Lemma 2 | \|1−w+w²\|² expanded again; both cases with all constants (17/16 at s = 15/16; −7/16δ+(15/8)δ²) | correct for t ≥ 6 |
| Lemma 3 | number of forbidden x for fixed (p,e): 2(j−1)+(j−1)³+2(j−1)² ≤ 5(j−1)³; the case (x−b)+(c−x) is covered by the first condition for older elements; equal pairs are included | correct |
| (3.2) | r₀ ≤ \|A_y\|, \|A_y\|/r₀ ≥ ½s^{ε/2}, r₀ ≥ s^{1−ε/2}; (1/10)log(½s^{ε/2}) ≥ (ε/25)log s as soon as log s ≥ 7/ε | correct |
| case t < 6 | 11cε log s ≤ (ε/25) log s for c ≤ 1/275 | correct |
| (3.3) | log(7t⁴Λ) ≤ 4log(e²LΛ) because t ≤ L; both inequalities | correct |
| (3.4) | T_i ≤ 6t³max(1,Σ_i) ≤ (7t⁴Λ)^{i+1} ≤ r for i < t; new frequencies lie above p, so N(q) ≤ N(p); N(m_α) ≤ ΛT_i by (1.1); 1+t²/2+t⁴/4 ≤ ½t⁴ | correct |
| inner products | every term of g_iP_i, g_iP_i² has ONE frequency q ∉ E in the second variable; \|A_q\| ≤ s^{1−ε}; exponent (1−ε)/2−1/2+ε/4 = −ε/4 | correct |
| recursion | sum of t−1 steps, 1−e^{−5/6} = 0.565, t^{4t}s^{−ε/4} ≤ s^{−ε/20} | correct; s₀(ε) = e^{C/ε} suffices |
| Cor. 2 | U ∈ SL₂(ℤ), rows of UR = lines ℓ_j; k+ie ∈ [0,N−1]²; r ≥ N/3; L between (c₀/2)log N and log N | correct (C is not needed) |
| Cor. 3 | Λ* ≥ N^{(c/K)²}/log N ≥ N^{2κ}, κ = c²/(8K²) | correct |

Order of the constants: ε → constants of Lemma 1 → t = t(ε,L,Λ) → c absolute → s₀(ε). No circle. Theorem 1 holds with c = 8·10⁻⁴.
Own numerics: Lemma 2 on a grid for t = 6, 7, 8, 10, 20, 50, 1000 (maximum < 1); Lemma 1 for four sets and three r₀ (all bounds with room); Lemma 3 by brute force, 0 failures.
Cosmetic: in Cor. 2 "r ≥ N/2−1" should be "r ≥ N/2−3/2" for odd N (then ≥ N/3 for N ≥ 9).

**Verdict for Theorem 1, Corollaries 2, 3: VALID.** (Sources, novelty, relation to the sheet: parts C, D.)

# Part B. Version 2 (md5 ab1e1c279a567ac617a28ae350d840ee): Theorem 4, Corollaries 5, 6

(Sections 1–4 of version 2 agree with version 1 up to one remark in Corollary 2.)

| Step | What I checked | Result |
|---|---|---|
| Th. 4 (a) | number of classes Q₁Q₂ ≥ XY/(4M₁M₂), M₁M₂ = (XY)^{ε/4}; probability ≤ 4(XY)^{−3ε/4} | correct |
| (b) | b_y ≤ ⌈X/Q₁⌉ ≤ 2M₁+1 ≤ 3M₁; the poor x₀ carry < δX/2 points; \|G_y\| ≥ (δ/6)Q₁, uniformly in the position of the window of A_y | correct |
| (c) | the same count for the heights: P(J ≥ κM₂/2) ≥ κ/6 | correct |
| (d) | x₀ and y₀ are independent; mean ≥ 2V₀ by Σ_{i≤J}1/i ≥ log(κM₂/2); V ≤ (24/δ)V₀ as soon as log M₂ ≥ 1+log 3+2log(2/κ); P(V ≥ V₀) ≥ κδ/144 | correct |
| (e) | X₀ with 4(XY)^{−3ε/4} < κδ/144; the empty rows only improve the positions; (T) with the second coordinate first; V₀ ≥ (δε²/768)C₀² log X log Y | correct |
| Cor. 5 (a) | ℓ_j∩[−CN,CN]² has ≤ 2CN/m+1 points, consecutive first coordinates in UR; \|j\| ≤ 2CNm | correct |
| (b) | every integer j in an interval of length ≥ Nm/3 is taken (gcd(p,q) = 1, a closed segment x+[0,1]e contains a lattice point); 2⌊N/4m⌋+1 ≥ N/(3m) | correct |
| (c) | δ' = δ/(3C), κ = 1/(20C), ε' = c₀ε/3: δN/m ≥ δ'X, κY ≤ Nm/4, N^{2−c₀ε} ≤ (XY)^{1−ε'} since XY ≥ N² | correct |
| Cor. 6 | ≤ 5CNm lines; short lines carry ≤ 5CN²(N/m)^{−2ε} ≤ ½N²(N/m)^{−ε}; also for ε ≥ ½ (then there are no short lines) | correct |

Order of the constants: (ε,δ,κ) → X₀ → c = δε²C₀²/768; in Corollary 5 (C,c₀,ε,δ) → (ε',δ',κ) → N₀. Everything is uniform in e.
**Verdict for Theorem 4, Corollaries 5, 6: VALID.**

# Part C. Sources (looked up: arXiv:1110.2014v3, arXiv:2003.01561v2, arXiv:2602.16482v1, v2 and the journal version)

**Petridis, Theorem 1.2 (p. 2):** "Let A ⊂ ℤ² be finite. Suppose that A consists of at least r rows of size at least s. Then ‖F_A‖₁ ≥ c log s (log r/loglog r)^{1/2}." Before it: A is "genuinely 2-dimensional", "if its rows are either empty or large". The proof (p. 8) uses |A_i| ≥ s for ALL rows A_1,…,A_R of A and R ≥ r. So the text quotes the theorem correctly: all nonempty rows must be large.
**After it (p. 3):** "The stated lower bound is probably not best possible. Gowers has asked whether ‖F_A‖₁ ≥ c log r log s holds." So the question is asked under the hypothesis of Theorem 1.2.
**Hanson, Theorem 1.3 (p. 2):** if A ⊂ ℤ^r is (n_1,…,n_r)-strongly r-dimensional (|A_1| ≥ n_1 and the fibre over EACH a_1 ∈ A_1 is (n_2,…,n_r)-strongly (r−1)-dimensional), then ‖A‖ ≥ C_MPS^r log n_1 ⋯ log n_r. For r = 2 this answers Gowers' question, as it is printed in [P], positively. Hanson: "This estimate is an improvement on Theorem 1.2 in [P]".

**How the two theorems are used in the proofs.** They are not used at all: Theorem 1 is proved from Lemmas 1–3 (proofs given), Theorem 4 from (T) and the coset restriction of the sheet, i.e. from (M). (T) for n = 2 is Hanson's Theorem 1.2 followed by (M) in the other variable; correct for every finite set. So nothing in the proofs depends on the exact wording above; only the comparison with the literature does.

**Issue C1 (to be fixed, credit).** The text says that Gowers' question is "is ‖A‖ ≥ c log r log s if A has at least r rows with at least s points?", that (Q*) is a special case of it, and that it "is stated as open in [P]". This is not the question in [P]: there all nonempty rows are large, and in this form it was answered by Hanson in 2021. The version with arbitrary additional rows is a stronger question, which I found nowhere. Replacement for the remark after Theorem 1:
> Petridis [P, Theorem 1.2] proved ‖A‖ ≥ c log s(log r/loglog r)^{1/2} if A has r nonempty rows and all of them have at least s points, and quotes the question of Gowers whether log r log s is possible; Hanson [H, Theorem 1.3] proved this. We ask whether ‖A‖ ≥ c log r log s still holds if at least r rows have at least s points and the other rows are arbitrary. (Q*) is a special case of this stronger question. Theorems 1 and 4 are partial answers.

In Section 5 delete "Gowers' question is stated as open in [P]"; in Section 7, remark (1), write "of the stronger question above" for "of the question of Gowers".
**Issue C2 (to be fixed, citation).** Bloom–Green: the lemmas used are Lemmas 2.1, 2.2 and the proof of Proposition 3.1 (in both arXiv versions and in the journal), not "Lemmas 4.2, 4.3 and Proposition 4.4".
**Issue C3 (cosmetic).** [Pi] = S. K. Pichorides, A lower bound for the L¹ norm of exponential sums, Mathematika 21 (1974), 155–159, Lemma 1; [P, Lemma 2.2] states it for t ≥ 100, here it is proved for t ≥ 6. Lemma 3 is a two-set version of [P, Lemma 2.3] (Davenport–Pichorides).

# Part D. The points of attack named in the task

**D1. Hypothesis (1.1), order of the rows.** h_1 > h_2 > … (from the top), N(p) counts the rows of E above p, and all new frequencies p+m_α−m_β, … lie above p: consistent. For the other order replace y by −y. (1.1) is a strong condition: k = 1 allows at most Λ−1 rows of E above the first heavy row. For the square [0,N)² and e = (1,1) about N/4 intermediate lines come before the first heavy one, so Λ ≈ N/4; for a disc it is similar in every direction. So Corollaries 2 and 5 can be applied only in directions in which the set has "steep" ends, and Corollaries 3 and 6 restrict a counterexample in all other directions only by something that already holds for the square. (To be said in the text; no error.)

**D2. General finite sets.** Theorem 1 is for every finite A ⊂ ℤ²; there is no reduction. Rows with ≤ s^{1−ε} points enter only through |A_q| ≤ s^{1−ε} for the finitely many q used. Theorem 4 needs the windows of length X only for the rows y ∈ H.

**D3. From lattice sums to a bounded set W.** The text treats only sets R with [0,N)² ⊂ R ⊂ [−CN,CN]². The passage is item (i) of the sheet and is trivial in the direction needed: if W contains a square with side a and lies in a disc with radius ϱ, then a translate of ℤ²∩(λW+b) has this form with N = ⌊aλ⌋−1 and C = C(a,ϱ), for all real λ and all b; ‖·‖ is translation invariant and log N ~ log λ. **To be added (one sentence)** before Corollary 2.

**D4. Constants ε, c₀.** ε fixes the size of the gap (s^{1−ε}, s); it is fixed before s₀(ε) = e^{C/ε}, and the bound degrades like ε^{3/2}. c₀ only guarantees s ≥ N^{c₀}/4−1. C is not used in Corollaries 2, 3. No hidden dependence on R, e or Λ.

**D5. Is Theorem 1 new?** Not found in Petridis, Hanson, Bloom–Green, Burgin–Mao (arXiv:2609.26619), Hu (preprint, September 2026), Jaming–Saba (survey) or by further searches. It is a robust version of Petridis' Theorem 1.2: the scheme is his; new are the row functions with ‖φ‖₂ ≤ s^{−1/2+ε/4} and dissociation with respect to E only. Theorem 4 is a robust version of Hanson's Theorem 1.3 for r = 2; new is that full rows stay full in a positive proportion of the classes. Both are short additions to known methods.

**D6. What do they say about the question of the sheet?**
- *Lattice statement (i):* new. The sheet allows few thin LINES (at most |e|N^{1−γ}, inequality (F), item (xvi)); Theorem 4 allows arbitrarily many thin lines with few POINTS (at most N²(N/|e|)^{−ε}) and gives the full order. The example in Section 5 is correct and is not covered by the sheet.
- *A fixed set W, as the source asks:* hardly anything. If |∂W| = 0, then the hypothesis of Corollary 5 for infinitely many N forces that almost every section of W in the direction e has length 0 or ≥ δ. (With F_N(t) = N^{−1}·(number of points of NW on the line of height ⌊Nt⌋/N) we have F_N(t) → f(t) = length of the section for almost every t, so the lines with < δN points carry at least (∫_{f<δ} f−o(1))N² points.) So no natural new class of sets W is settled, and the conjecture stays open also for n = 2.
- *Theorem 1 beside Theorem 4:* for sets R as above Corollary 2 is superseded by Corollary 5 if E = H, and by E2 below if Λ ≤ (log N)^{1/2}. It remains the only statement for larger Λ (up to N^{o(1)}) and for sets with no bound on the number of thin points.

# Part E. Two strengthenings (by the auditor, with proofs; they need an independent check; not needed for the verdict)

**E1 (only a window of scales is used).** *Let 1 ≤ j ≤ r' ≤ r and suppose (1.1) only for j ≤ k ≤ r'. Then Theorem 1 holds with L = min(log(r'/j), log s).*
Proof. Start with g₁ = Φ_{h_j}, S₁ = {h_j}, and put Σ'_i = max(j,Σ_i); N(h_j) ≤ Λj−1. Take T'_i = max(5t³Σ_i+t+1, j) ≤ 6t³Σ'_i. As j ≤ T'_i, (1.1) gives N(m_α) ≤ ΛT'_i, so Σ'_{i+1} ≤ ½t⁴Σ'_i+6t⁴ΛΣ'_i ≤ 7t⁴ΛΣ'_i and Σ'_i ≤ j(7t⁴Λ)^i. By (3.3), with r'/j in place of r, T'_i ≤ j(7t⁴Λ)^{i+1} ≤ r' for i < t. The rest is unchanged. ∎
*Consequence:* in Corollary 3 one can find, for all given 0 < a < b < 1, such a k with N^a ≤ k ≤ N^b (κ and N₀ depend also on a, b). So a counterexample with ‖R‖ ≤ K log N is fuzzy at all scales.

**E2 (full order if the intermediate rows outnumber the full rows at most by a constant factor).** *Let ε, δ, κ, η ∈ (0,1]. There are c = c(ε,δ,η) > 0 and X₀(ε,δ,κ,η) such that for X, Y ≥ X₀, Λ ≥ 1 the following holds. Let A ⊂ ℤ×{0,…,Y−1} be finite, H = {h_1 > h_2 > …} a set of at least κY rows, each with at least δX points and contained in some interval of X integers; let F ⊃ H be a set of rows such that at most (XY)^{1−ε} points of A lie on rows outside F. If #{y ∈ F : y ≥ h_k} ≤ Λk for Y^{1−η} ≤ k ≤ κY, then ‖A‖ ≥ (c/Λ) log X log Y.*
(F = H, Λ = 1 is Theorem 4. If F∖H has at most Y^{1−η} elements, then Λ = 2 is possible; so the sheet's case of few thin lines is contained, too.)
Proof. Let θ = min(ε,η)/8, P = Y^{1−2θ}, M₁, Q₁, G_y as in the proof of Theorem 4. Choose a prime q ∈ (P,2P], x₀ mod Q₁ and y₀ mod q at random (uniformly), and restrict A to (x₀+Q₁ℤ)×(y₀+qℤ).
(a) The class contains a point on a row outside F with probability ≤ (XY)^{1−ε}/(Q₁q) ≤ 2(XY)^{−3ε/4}.
(b) For S ⊂ {0,…,Y−1} let S(q,a) = #{y ∈ S : y ≡ a mod q}. The large sieve gives Σ_{q≤2P, prime} q Σ_a (S(q,a)−|S|/q)² ≤ (Y+4P²)|S| ≤ 5P²|S|. There are at least P/(2log P) primes in (P,2P]. So Z = (q/|S|)S(q,y₀)−1 has the mean square ≤ 10P log P/|S|, and |Z| ≤ ½ fails with probability ≤ 40Y^{−θ}log Y if |S| ≥ Y^{1−θ}.
(c) For K = 2^iK₀, K₀ = ⌈Y^{1−θ}⌉, 2K ≤ κY, use (b) for S = H_K := {h_k : K < k ≤ 2K} and S = F_K := {y ∈ F : y ≥ h_{2K}}, |F_K| ≤ 2ΛK. There are n ≥ (θ/2)log₂Y such K. So with probability 1−o(1) for all these K: K/(2q) ≤ H_K(q,y₀) ≤ 3K/(2q) and F_K(q,y₀) ≤ 3ΛK/q.
(d) If also (a) does not occur, then the row of h ∈ H_K has a position ≤ 3ΛK/q from the top among the nonempty rows of the class. Let V = Σ_K Σ_{h∈H_K, h≡y₀} 1[x₀ ∈ G_h]·q/(3ΛK). For fixed (q,y₀) as in (c) the mean over x₀ is ≥ δn/(36Λ), and V ≤ n/(2Λ); so V ≥ δn/(72Λ) with probability ≥ δ/36. This is larger than the probability of (a) and of the exceptions in (c) for X, Y ≥ X₀.
(e) By (T) ‖A‖ ≥ C₀² log(δM₁/2)·δn/(72Λ) for such a class. ∎
*Consequence.* Let ‖R_N‖/log²N → 0 as in Corollary 6. Then for all Λ, ε, δ, η, c₀, all large N, every e and both orders there is k, (Nm)^{1−η} ≤ k ≤ Nm/4, such that more than Λk lines at or beyond the k-th full line (≥ δN/m points, δ ≤ 1/3) have more than (N/m)^{1−2ε} points.

# Part F. The addendum constructor_A2.md (md5 a3bf2dd07cbfc352ef7041363809ed6f, 23:01 PT): Theorem 7, Example 8

| Step | What I checked | Result |
|---|---|---|
| choice of Q₁, Q₂ | Q divides Q₁, X^{1−ε/4} ≤ Q₁ ≤ X^{1−ε/4}+Q ≤ 2X^{1−ε/4}; M₂ ∈ [Y^{ε/4}, 2Y^{ε/4}] | correct |
| (a) | Q₁Q₂ ≥ ½(XY)^{1−ε/4}, probability ≤ 2(XY)^{−3ε/4} | correct |
| (b) | x₀+Q₁ℤ lies in ONE class mod Q, so the row is W_y∩(x₀+Q₁ℤ) or empty; at least ⌊X/Q₁⌋ ≥ M₁/2 points | correct |
| (c) | x₀ mod Q is uniform because Q divides Q₁, and independent of y₀; E J ≥ κM₂, J ≤ 2M₂, P(J ≥ κM₂/2) ≥ κ/4 | correct |
| (d) | the class has exactly J nonempty rows, all with ≥ M₁/2 points; (T) | correct |
| Example 8 | powers of 2: m_y ≤ Q implies m_y divides Q; the other rows carry ≤ 6N^{3/2} ≤ (3N²)^{4/5} points; κ = 1/3 from the rows of the square; general case with ε/3 | correct |

**Verdict: VALID.** Cosmetic: the range "N < |y| ≤ 2N" of m_y does not match the rows N ≤ y < 2N, −N ≤ y < 0 of R. I recomputed the printed norms: N = 16, 32, 64 with 48-fold oversampling (agreement to 0.05), N = 128 with 8-fold oversampling (agreement to 1.5%).
Theorem 7 and E2 are independent of each other: E2 bounds the number of intermediate rows, Theorem 7 prescribes their structure. The sheet has only the case of fixed frequencies ((vii), (xiii)).
