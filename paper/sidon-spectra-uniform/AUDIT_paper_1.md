Curated by Paata Ivanisvili

# Paper audit 1 — paper/sidon-spectra-uniform/main.tex (whole paper; problems N132, N233, N127)

Auditor 1 (hostile). Commit audited: a7c12aa6e, `main.tex` md5 `2a92be889fbbec1660e439e2b55c42c9` (690 lines). Audit finished: 29 December 2026, 17:16 PT; additions until 17:44 PT.
Not read (rule 5): `audit_hostile_A.md`, `blind_reconstruction_A.md`, `AUDIT.md` of the target, and the report of auditor 2.

## Verdict: ACCEPT WITH FIXES

All theorems, propositions, lemmas and corollaries of the paper are correct as stated in the body, and the proofs are complete. I recomputed every
inequality; no fatal issue, no gap in a proof. One sentence of the ABSTRACT claims more than is proved (issue 1, one-line fix), one cross reference to a
companion paper is wrong (issue 3); the rest is minor or cosmetic.

| Statement | Verdict |
|---|---|
| Theorem 1.1, small-ball form (1.3) | correct |
| Theorem 1.2(a) in the general form | correct (own derivation D3) |
| Theorem 1.2(b) | correct (D1, D2) |
| Corollary 1.3 (tori) | correct |
| Corollary 1.4 (B log n terms), Lemma 8.1 | correct (D4) |
| Corollary 1.5, (8.1), example with graphs | correct (D5); wrongly summarised in the abstract |
| Proposition 7.1(a), (b), and the two remarks around it | correct (D6) |
| Section 9.1, Example 9.1 and the text after it | correct (also checked by computer for q = 3, 5, 7, 11, 13: `sidon_code_audit1/salie_check.py`) |
| Section 9.3 (second proof) | correct; (9.1) follows from (3.4) of Wang's preprint, and I also checked the parts of the preprint that are used, line by line (D7, D8): no gap found |

## Table: place – what was checked – result (part 1: Sections 1–4)

| Place | What was checked | Result |
|---|---|---|
| (1.1), C(E,Λ) | definition, monotonicity in E and Λ | ok |
| Theorem 1.1 ⇔ (1.3) | both directions; "F nonincreasing" needs subsets of E of every measure (Haar measure is non-atomic if G has more than one point) | ok; trivial group: issue 7 |
| B_2-sets against Sidon constant | {3^j} ∪ {3^j+1} has R = ∞; √N against C_S log N (Rudin, Theorem 3.6 and its corollary, scan read) | ok |
| Quotation from Nazarov §3.4 | agrees with the verbatim text on the sheets of N132 and in the companion paper (original not reachable from my machine) | ok |
| (1.4), (1.5), class E(A) | quantifiers; "every measurable set belongs to some class" | ok |
| Remarks after Theorem 1.2 | growth condition for the pieces gives a k^{1/2}; K_S from Bourgain 1983 | ok; "sums of two elements": issue 2 |
| p < 1/2 remark in 1.4 | first moment: expected number of h coincident differences ≤ C n^{1-(1-2p)h}, also for chains a, a+r, a+2r | ok |
| dissociate: θ_{j+1} ≥ 3θ_j | 2Σ_{j<n} θ_j ≤ θ_n(1-3^{-(n-1)}) < θ_n | ok |
| Kislyakov's conjecture, p. 122 | agrees with the quotation on the sheet of N127; "requires a uniform estimate" is right (Chebyshev) | ok |
| (2.1)–(2.4) | density; majorant property for even q; H of products, conjugates, translates; fourth moment | ok |
| Lemma 2.1 | T: (28/m)^{2n-2}·2/m; general G: π onto T^d, conditional expectation, one-parameter subgroup l with ⟨l,w_j⟩ different, m(y) ≥ m/4 on a set of measure ≥ m/4; T_n nondecreasing, ≤ 1; constant term case | ok |
| Prop. 3.1, constants | order: k, R, m → T → η_0, δ; then A → N → ε → D. η_0 does not depend on A (needed in Lemma 4.3) | ok |
| Prop. 3.1, Step 0 | Re φ keeps both hypotheses; #P ≤ A²ε^{-2} | ok |
| Prop. 3.1, Step 1 | index bookkeeping of M*M; (3.3) uses R(Λ_j); #(B_i ∩ B_i') ≤ R uses R(Λ_l); Bonferroni; (3/4)Nδ ≥ (3/2)A²; (2δ)^{1/2}k = T/8 | ok |
| Prop. 3.1, Step 2 | #B ≤ kR(#P+1)^k; components have ≤ k points (pigeonhole in a tree with k+1 vertices); 1 - 1/8 - 1/16 = 13/16 | ok |
| Prop. 3.1, Step 3 | 13/16 - 2/16 - 1/16 = 10/16 ≥ 1/2; number of conditions | ok |
| Lemma 4.1 | n(i) exists, n(i) ≥ n on I_n; monotone sequences | ok |
| 4.2 (i)–(iii), (4.1) | independence of representatives | ok |
| Lemma 4.2 | 7η/9 ≤ η for intersections; closedness in d | ok |
| Lemma 4.3 | one D for all Z' ⊂ Z with μ(Z∖Z') ≤ κ: m = μ(Z)/4 and η_0(k,R,m) are fixed first, then φ_i, A, D, κ; Gram–Schmidt in an incomplete inner product space is enough | ok |
| Lemma 4.4 | sup attained by Lemma 4.1 and closedness | ok |

## Table (part 2: Sections 5–9, literature, sheets)

| Place | What was checked | Result |
|---|---|---|
| Prop. 5.1, choice of c | c ≤ κ/D and c ≤ ¼μ(Z)(1-μ(Z)); mean of b_i tends to μ(Y_n)(1-μ(Z)) ≥ ½μ(Z)(1-μ(Z)) > c; b_i continuous, b_i(0) = 0 termwise; intermediate values on a connected group | ok |
| Prop. 5.1, conclusion | μ(Z∖Y_{D+1}) = Dc ≤ κ; dependence in ℋ; largest index n ≥ 1 because f_0 = f ≠ 0; Y_n + t_n ∈ 𝓑; contradiction with (5.1) | ok |
| 5.2, (5.2) | H_{f_i} ∈ L²_{Λ_i} with norm 1, so the hypothesis of (a) applies to it | ok |
| 5.2, limit law | tightness, convergence for functions with finitely many jumps of ρ-measure 0 and polynomial growth (uniform integrability from the moments) | ok |
| Ultrafilter limits (all of Sections 4–7) | which objects have limits, and in which topology: (1) bounded sequences of real numbers; (2) sets: only the numbers μ_i(Z_i), μ_i(Z_i △ Z_i') are taken to the limit, the space 𝒜 is complete by a diagonal sequence (Lemma 4.1), no limit set in a limit group is formed, so no measurability question arises; (3) functions: only ⟨f_i,g_i⟩ and ∫_{Z_i}\|f_i\|², uniform integrability by (4.1); (4) laws: g ↦ lim ∫g dρ_i is a positive functional on C_b(ℝ), tightness (second moments) gives a probability measure ρ; no metrizability and no subsequences are used; (5) countable intersections of elements of 𝒰 are never used | ok |
| (5.3), density of polynomials | q! ≥ (q/e)^q; strip of holomorphy for q and q'; also q = 1 | ok |
| Sublevel sets, (5.4) | symmetrisation of P; same P for all i, so the bound of ‖H_{φ_i}‖_q does not depend on i; exponents 2nq even | ok |
| Zero set | μ(Z^θ) ≥ m by Chebyshev; limit of a decreasing sequence in 𝓑 | ok |
| Lemma 6.1 | Hahn–Banach, Riesz; Khintchine for complex coefficients with q^{q/2} (Rudin (3.1.3) has (q/2)^{q/2}) | ok |
| Lemma 6.2 | 2π/38 < 1/6; 3·(1/6) = 1/2; q ≤ 2n; C = 2·76² | ok |
| Lemma 6.3 | relation contains v and at least one more element since v ≠ 0; X_s^v disjoint; K ϑ³ ≥ 1; 1 - 1/e > 1/4 | ok; agrees with Bourgain 1983, Prop. 3.1, l = 3 |
| Lemma 6.4 | all coincidences of the four elements | ok; uses only that Γ has no element of order 3 |
| Proof of Theorem 1.1 | k(K+1) sets with R ≤ 2, a = S k^{1/2} | ok |
| Prop. 7.1(a) | Fejér mean of an arc, coefficient sum ≤ 2 + log N, e_γ maps G onto the circle | ok |
| Prop. 7.1(b) | negation of the statement, normalisation, (7.2) from Theorem 1.1 with k = 3, no atoms, s = ±∞, moving threshold s_i; no circularity (Theorem 1.1 rests on 1.2(a) only) | ok |
| 8.1 | Horn's condition with k = ⌈1/β⌉; Sidon constant 1 | ok |
| 8.2 | gluing in the direct sum; Lemma 8.1 with all exponents | ok; statement of Pisier's theorem: issue 4 |
| 8.3 | Riesz product, hypercontractivity with d = 2, 4·16 = 64; R(Λ_1), R(Λ_2) ≤ 1 | ok; reference: issues 3, 5 |
| 9.1 | trace and Hilbert–Schmidt count, κ = ½μ(Z) | ok |
| 9.2 | example on T × Z/2; Salié sums; H_φ(0) ≤ q^{1/2}‖H_φ‖_4 | ok; wording: issue 6 |
| 9.3 | see D7 | ok relative to the preprint; wording: issue 8 |
| Literature opened | Rudin 1960 (3.1, 3.5, 3.6), Bonami 1970 (Ch. II Thm 5, Cor. 4; Ch. III Thm 3; Ch. IV Thm 5), Déchamps-Gondim 1972 (6.1 bis, 6.2, Lemmas 6.1–6.3), Bourgain 1983 and 1985, Kahane 2007, Nazarov–Nishry–Sodin (1.1 and Section 4), Hare 1988 (introduction, Theorems A, B, Section 2), Fournier 1987 (Theorem 2 and remarks), Hare 1994 (abstract), Bonami–Demange 2006 (Theorem 2.12), Bonami–Révész, Wang (all) | quoted correctly |
| Literature not reachable | Nazarov 1993 and 1992 (originals), Pisier 1983, Miheev 1975, Horn 1955 | compared with quotations elsewhere: Theorem 1.4 of Nazarov 1993 in a published summary by C. Marx (constant 16e/π < 14, exponent n-1), Pisier in Bourgain 1983 (1.3), 1985 and Kahane, Miheev in Hare and Bonami–Demange, zbMATH, sheets: ok |
| Novelty | two web searches; no uniform estimate for Sidon sets found; Hare and Fournier have constants that depend on E | "as far as we know" is justified |
| Sheets N132, N233, N127 | every sentence with "Sidon"; agreement of (xiii)–(xv), (x), (8) with the paper | correct; wording: issue 11 |

## Issues

**1. (major as a statement, one-line fix) Abstract: the last example is claimed without its hypothesis.** The abstract says that the estimate is obtained "for spectra
that consist of sums of at most two elements of a dissociate set". Corollary 1.5 proves this only for unions of k sets with R(Λ_j) ≤ R. The hypothesis is a real
restriction: the set of all sums θ_i+θ_j, i<j≤N, is not a union of k sets with R(Λ_j) ≤ R if N is large. (One of the k sets corresponds to a graph on N vertices with at
least N(N-1)/(2k) edges. By the theorem of Kővári, Sós and Turán it contains a K_{2,R+1}, and then θ_a-θ_b has more than R representations.) For the full set a uniform bound
is not proved here; in [Iv2] it is proved only for fast growing sequences and for sequences with N_j | N_{j+1}. In the same sentence the size of the random set is missing (for sets of positive density
the statement would be false). Replace the sentence "We also obtain estimates of this kind for polynomials with at most … dissociate set." by

```latex
We also obtain estimates of this kind for polynomials with at most $B\log n$ terms whose frequencies lie in a random subset of $\{1,\dots,n\}$ with $n^p$ elements, $p<1$, for polynomials on tori whose exponents satisfy a rank condition, and for unions of $k$ sets as above whose elements are sums of at most two elements of a dissociate set.
```

**2. (minor) Text after Theorem 1.2: the same overstatement.** Replace "Part (a) applies also to sets that are not Sidon sets, for example to sums of two elements of a dissociate set (Corollary 1.5)." by

```latex
Part (a) applies also to sets that are not Sidon sets, for example to unions of $k$ sets with $R(\Lambda_j)\le R$ that consist of sums of at most two elements of a dissociate set (Corollary~\ref{cor:chaos}).
```

**3. (minor) Wrong theorem number.** Last sentence of Section 8.3: in [Iv2] theorems and corollaries share one counter, and the statement about clusters is Theorem 3 there (Corollary 2 is the
small-ball form of Theorem 1; there is no Theorem 2). Replace `see \cite[Theorem~2]{Iv2}` by

```latex
see \cite[Theorem~3]{Iv2}
```

**4. (cosmetic) Pisier's theorem needs 0 ∉ Λ.** With the definition of the paper a quasi-independent set does not contain 0, so the "only if" part fails for Λ ∋ 0 (take X = {0}). Only the "if" part is used.
Section 8.2, second sentence, replace "a set $\Lambda\subset\Gamma$ is a Sidon set if and only if" by

```latex
a set $\Lambda\subset\Gamma\setminus\{0\}$ is a Sidon set if and only if
```

**5. (cosmetic, credit) (8.1) is Bonami's for all groups.** [Bo, Chapter II, Théorème 5] treats countable subsets E of an arbitrary infinite discrete abelian group with R_s(E,0) ≤ B^s, which contains
dissociate sets, and gives the growth q^{k/2} for sums of k terms; Corollary 4 is the case of integers. Replace "For sequences of integers the bound (8.1) is, up to the constant, due to Bonami [Bo, Chapter II, Corollary 4], and the proof is hers." by

```latex
Up to the constant, the bound \eqref{eq:chaos} is due to Bonami \cite[Chapter~II, Theorem~5; for sequences of integers Corollary~4]{Bo}, and the proof is hers.
```

**6. (cosmetic) Section 9.2, first sentence.** "at two places" is right for Theorem 1.2 only; Section 6 uses that Γ is torsion-free (Lemma 6.4), and Proposition 7.1(a) uses that e_γ maps G onto the circle. Replace the sentence by

```latex
In the proof of Theorem~\ref{thm:general} we used that $G$ is connected at two places: in Tur\'an's lemma, and in the proof of Proposition~\ref{prop:unique}, where we need small shifts that change the set $Z$. (Lemma~\ref{lem:R2} needs only that $\Gamma$ has no element of order $3$; without this condition its proof gives $R(B)\le3$.)
```
(Proof of the bracket: the second elements of the pairs differ pairwise by ±r; if there are three of them, u_1, u_2, u_3, then u_2-u_1 = ±r, u_3-u_1 = ∓r, so 2r = ±r and 3r = 0; then all second elements lie in one coset {u, u+r, u+2r}, hence there are at most three.)

**7. (cosmetic) Section 1.2, equivalence with (1.3).** "E has subsets of every measure between 0 and μ(E)" fails for the group with one point. Replace "and $E$ has subsets of every measure between $0$ and $\mu(E)$." by

```latex
and, if $G$ has more than one point, $E$ has subsets of every measure between $0$ and $\mu(E)$; if $G$ is a point, then $C(E,\Lambda)=1$.
```

**8. (cosmetic) Section 9.3.** (a) (9.1) is not stated in this form in Section 3.4 of Wang's text; there one finds the convergence of all moments E(X_n^k e_{-u_n}) (his (3.4)). Replace "Then for a subsequence the following is true \cite[Section~3.4]{Wa}." by

```latex
Then for a subsequence the following is true. It follows from \cite[(3.4)]{Wa}, that is, from the convergence of the numbers $\int X_n^k\,e_{-u_n}\,d\mu_n$ for all $k$ and all sequences $(u_n)$ that represent elements of $U$, because $V$ is bounded and so the limit law in \eqref{eq:wang} is determined by its moments.
```
(b) The italic statement at the end of the section also rests on the preprint; this should be said in the sentence itself. Replace "So the argument gives a little more:" by

```latex
So, if the results of \cite{Wa} are correct, the argument gives a little more:
```

**9. (cosmetic, credit) End of Section 8.2.** Rudin writes that the bound O(log N) for Sidon sets was also proved by Stechkin and by Helson. Replace the sentence by

```latex
The bound $C_S\log n$ for the number of elements of a set $\Lambda\subset\{1,\dots,n\}$ with Sidon constant at most $S$, which we mentioned in the introduction, follows from \cite[Theorem~3.6 and its corollary]{Ru}; Rudin mentions independent proofs by Ste\v ckin and Helson.
```

**10. (optional, credit) Section 1.5, "Estimates for a single set E".** A published account of the theorems of Bonami on associated sets is Chapter 9 of J. M. López and K. A. Ross, *Sidon sets*, Lecture Notes in Pure and Applied Mathematics 13, Marcel Dekker, New York, 1975; Hare 1988 (p. 369) refers to it for Λ(4)-sets that tend to infinity. I have not seen the book; add it only after a look at Chapter 9.

**11. (cosmetic, sheets) Two senses of "Sidon".** In the paper the word is used in the sense of harmonic analysis everywhere, and "B_2-set" for the other notion: correct. On the sheet of N132 items (vii), (x) and the paragraph "Credit" before item (xiii)
use "Sidon set" for B_2-sets; the declaration "Here and in (x)" does not cover the credit paragraph. All sentences are true in the sense that is meant, but a reader who comes from (xiii) will misread them. Replace, in lines 235–238, 259 and 309 of `problem.tex`:
`\emph{Further results.} Here and in (x) a \emph{Sidon set} is a set $A\subset\Z$ with $R(A)\le1$ (a $B_2$-set); this is not …` by

```latex
\emph{Further results.} A set $A\subset\Z$ with $R(A)\le1$ is called a $B_2$-set. (Such sets are also called Sidon sets; this is not the notion of a Sidon set in harmonic analysis, which is used in item (xiii).)
```
and in the same paragraph, in (x) and in the credit paragraph "finite Sidon set", "one Sidon set", "two Sidon sets", "all pairs of Sidon sets", "relation to Sidon sets" by "finite $B_2$-set", "one $B_2$-set", "two $B_2$-sets", "all pairs of $B_2$-sets", "relation to $B_2$-sets".
In the summary on top of the sheet "and more generally if $R(\Lambda_1),R(\Lambda_2)\le R$ and …" should read "and also if $R(\Lambda_1),R(\Lambda_2)\le R$ and …", because a bounded Sidon constant does not bound R(Λ_i).
The sheets of N127 (item (8)) and N233 (item (x)) use the word only in the sense of harmonic analysis, with a definition or a reference: correct.

**12. (cosmetic) "all even integers q".** In Theorem 1.2(a), (5.2) and (8.1) q is meant to be positive; (1.5) and (4.3) say "q ≥ 2". In Theorem 1.2(a) replace "and all even integers $q$" by

```latex
and all even integers $q\ge2$
```

## Own derivations of the decisive steps

**D1. Dimension bound (Prop. 3.1).** Let φ be real, ‖1_Z-φ‖_2 ≤ η_0, ‖H_φ‖_4 ≤ A, and split ∫φ|f|² = Σ a_v ā_u φ̂(u-v) at |φ̂| = ε.
*Small coefficients.* For M = (φ̂(u-v)1_{|φ̂(u-v)|<ε, u≠v}), u ∈ Λ_l, v ∈ Λ_j, one has |(M*M)_{v'v}| ≤ Σ_u p_{u-v}p_{u-v'}. The map u ↦ (u-v, u-v') is injective, so for v ≠ v' this is at most the coefficient of |ψ|² at v'-v, ψ = Σp_re_r.
Each x ≠ 0 is v'-v for at most R pairs from Λ_j, hence Σ_{v≠v'}|(M*M)_{v'v}|² ≤ R‖ψ‖_4^4 ≤ RA^4: at most RA^4δ^{-2} eigenvalues of the off-diagonal part exceed δ. On the diagonal d_v = Σ_{r∈Λ_l-v}p_r². If d_{v_i} ≥ δ for N different v_i, then
the sets B_i = Λ_l-v_i meet pairwise in at most R points (r+v_i, r+v_{i'} ∈ Λ_l have the fixed difference v_i-v_{i'}), so A² ≥ ‖φ‖_2² ≥ Nδ - ½N²Rε² ≥ ¾Nδ ≥ (3/2)A², impossible. After at most N+RA^4δ^{-2} linear conditions, ⟨M*Ma,a⟩ ≤ 2δ‖a‖²; summed over (j,l) this is ≤ (2δ)^{1/2}(Σ‖f_j‖)² ≤ (T/8)‖f‖².
*Large coefficients.* They number at most A²ε^{-2}. Deleting the points v ∈ Λ_j that have a partner v' ∈ Λ_j with v'-v a sum of ≤ k popular frequencies costs ≤ kR(#P+1)^k points. In the graph of popular differences on the rest a component with k+1 points would contain two points of one Λ_j at graph distance ≤ k: excluded. So components have
≤ k points, Turán's lemma with k terms gives ∫_Z|f_Δ|² ≥ T‖f_Δ‖², and the passage from 1_Z to φ and to the popular part costs (1/16+1/8)T. Total: 13/16-1/8-1/16 = 5/8 ≥ 1/2. The number η_0 = T/(16k(1+R)^{1/2}) does not depend on A. ∎

**D2. Small shifts (Prop. 5.1).** Let f ≠ 0 and let Z be the largest approximable set on which f = 0; 0 < μ(Z) < 1. Let D, κ be such that dim V(Z') ≤ D for all Z' ⊂ Z with μ(Z∖Z') ≤ κ. For Y = Y_n ⊂ Z with μ(Y) ≥ μ(Z)/2 the functions b_i(t) = μ_i(Y_i∖(Z_i-t)) are continuous, vanish at 0 and have means
→ μ(Y)(1-μ(Z)) > c, so they take the value c on the connected group G_i. This gives t_1,…,t_D with μ(Y_n∖(Z-t_n)) = c exactly, and μ(Z∖Y_{D+1}) = Dc ≤ κ. The D+1 translates τ_{t_n}f lie in V(Y_{D+1}), so τ_{t_n}f ∈ span(τ_{t_j}f: j<n) for some n ≥ 1; hence τ_{t_n}f = 0 on Y_n, i.e. f = 0 on the approximable set Y_n+t_n, which must lie in Z.
So μ(Y_n∖(Z-t_n)) = 0 ≠ c. ∎ (The only topology that is used is that of the metric d on sets and of the inner product on ℋ; the ultrafilter limit is taken of real numbers only, so there is no question of measurability of a limit object.)

**D3. Theorem 1.2(a).** Λ_i and |f_i| satisfy ‖f_i‖_q ≤ ‖H_{f_i}‖_q ≤ aq because H_{f_i} ∈ L²_{Λ_i}. Let ρ be the limit law of ±|f_i|. All even moments of ρ are ≤ (aq)^q, so ∫e^{λ|x|}dρ < ∞ for λ < 1/(ae) and polynomials are dense in L^q(ρ). For θ with ρ({θ}) = 0 choose an even polynomial P with
‖1_{[-θ,θ]}-P‖_{L^q(ρ)} < η; then φ_i = P(|f_i|) is a trigonometric polynomial, ‖1_{|f_i|≤θ}-φ_i‖_q → the same number, and ‖H_{φ_i}‖_q ≤ Σ|p_n|(2naq)^{2n}. So {|f_i| ≤ θ} is approximable; the intersection over θ = θ_n ↓ 0 is approximable, has measure ≥ m, and f = 0 there. By D2 f = 0, although ‖f‖ = 1. The hypothesis is needed for all of L²_Λ, not only for f. ∎

**D4. Lemma 8.1 and Corollary 1.4.** Let X ⊂ A_n, #X = σ ≤ B log n, and let Y ⊂ X be a quasi-independent subset of maximal size b. Then X∖Y is contained in the set of at most 3^b signed sums of Y (0 ∉ X gives b ≥ 1). Number of possible X: ≤ n^b·3^{b(σ-b)}. P(X ⊂ A_n) = Π_{j<σ}(M-j)/(n-j) ≤ (M/n)^σ ≤ n^{-(1-p)σ}, M = ⌊n^p⌋.
If b ≤ ασ, then n^b3^{bσ} ≤ n^{ασ(1+B log 3)} = n^{(1-p)σ/2}, and σ ≥ b/α ≥ 1/α = 2(1+B log 3)/(1-p) gives the probability n^{-(1-p)σ/2} ≤ n^{-1-B log 3} for each pair (b,σ); at most (B log n)² pairs. So the failure probability is O(1/n), with a constant that depends on B. For the spectrum of a polynomial with ≤ B log n terms every subset X has ≤ B log n
elements, so Pisier's condition holds with α = α(p,B). Uniform form: if finite Λ_n satisfied the condition with one α and had Sidon constants → ∞, their union in ⊕Γ_n would satisfy the condition (relations split into coordinates) and would not be a Sidon set. (Kahane's Sections 2(iii) and 4 give explicit constants.) ∎

**D5. Corollary 1.5.** For signs ξ, f = f_ξ*ν_ξ with ν_ξ ≥ 0, ∫ν_ξ = 1, f_ξ = Σ2^{|m|}ξ^mc_me_m, because ν̂_ξ(m) = 2^{-|m|}ξ^m and (ξ^m)² = 1; the e_m are different because differences of two vectors m have entries in {-2,…,2}. At a fixed x, hypercontractivity on the cube for degree ≤ 2 (Bonami, Ch. III, Thm 3 with r² = 1/(q-1), applied to T_{1/r}) gives ‖f_ξ(x)‖_{L^q(ξ)} ≤ (q-1)‖f_ξ(x)‖_{L²(ξ)},
and ‖f_ξ(x)‖²_{L²(ξ)} ≤ 4Σ4^{|m|}|c_m|² ≤ 64‖f‖². So ‖f‖_q ≤ 8(q-1)‖f‖_2. Now Theorem 1.2(a) with a = 8 applies to Λ_1∪…∪Λ_k ⊂ Θ_(2), R(Λ_j) ≤ R. The hypothesis on R is used and cannot be dropped in this argument (issue 1). ∎

**D6. Proposition 7.1(b).** If no function A existed, there would be fixed η, q and sets E_i = {X_i > s_i}, X_i real with mean 0 and norm 1, that admit no φ with ‖1_{E_i}-φ‖_q ≤ η, ‖H_φ‖_q ≤ i. The spectrum of X_i-s lies in Θ_i ∪ (-Θ_i) ∪ {0}, three sets with Sidon constants ≤ S, and ‖X_i-s‖_2 ≥ 1, so by Theorem 1.1 μ{|X_i-s| ≤ δ} ≤ ω_{S,3}(δ) for all real s. So the limit law ρ has no atoms,
the thresholds s_i can be replaced by their limit s (the difference of the indicators lives on {|X_i-s| ≤ |s_i-s|}), and P(X_i) with a polynomial P close to 1_{(s,∞)} in L^q(ρ) contradicts the choice of E_i, since ‖H_{P(X_i)}‖_q ≤ Σ|p_n|(S(2nq)^{1/2})^n. ∎

**D7. Section 9.3 against Wang's text.** His hypotheses (1.1): E_n = -E_n ⊂ Γ_n∖{0} finite, covered by ≤ J Sidon sets of constant ≤ S, norm 1, largest coefficient → 0; groups may vary with n; no condition on orders. His (3.4): E X_n^k e_{-u_n} → ∫P_k(V)e_{-u} for every sequence that represents u ∈ U, where P_k(V) = E(V^{1/2}N)^k; "countably many other prescribed sequences" may be added.
Since V is bounded, these limits determine the joint law: (9.1). The set of relations: "eventually always true or eventually always false" on the subsequence: this is what Section 9.3 says. Theorem 5.1 there: V ∈ K_q(U), q = ⌊K_2⌋, K_2 = K_2(J,S). With Lemma 2.1 on Û (connected because U is torsion-free) ∫_BV ≥ T_q(μ(B)) > 0, so V > 0 a.e. and a(Y)+sV(Y)^{1/2}N has no atom.
For s = 0: a finite relation in U holds in Γ_n for large n, so ⟨u_1,…,u_l⟩ → ⟨u_{n,1},…,u_{n,l}⟩ is a well defined homomorphism, a polynomial on Û restricts to the dual subgroup, and sup norms do not increase; so the Sidon constants of the k'=2k parts of {u_j} are ≤ S (pass to a subsequence on which the part that contains u_{n,j} does not depend on n). Then Hare's Theorem B applies: Û is connected, so Γ = U has only the trivial finite subgroup.
If Γ_n has no nonzero element of order ≤ n and hu = 0 in U, then hu_n = 0 for large n, so u_n = 0 and u = 0: U is torsion-free. This proves the last statement of the section, given the preprint. ∎

**D8. The parts of Wang's preprint that Section 9.3 uses** (read line by line, all steps recomputed): Lemma 2.1 (Rudin; the counting bound |E ∩ Σ_k(D)| ≤ K_k|D| by random signs, 3m/(4S) ≥ m/(2S), union bound over boxes); (2.3) and its improved form; Lemma 2.2 (number of heavy sums, ΣD_g ≤ 2K_2 in the limit; the exceptional vertices number ≤ M³ and carry weight O(M⁴b²)); Lemma 2.3 (marked vertices: their weight above s is counted by (2.2) for a random set, integration in s; unmarked vertices: list of total weight ≤ (k-1)mL);
Proposition 2.4 (induction k-2 → k, order n → ∞, δ → 0, η → 0); Proposition 3.1 (components of ≥ 3 positions are o(1) at fixed δ, isolated positions vanish with δ, complete pairings give (2l-1)!!V^l); Section 3.4 (group of eventual relations; Σ|c(u)| ≤ 2K_2; V ≥ 0 by testing with |P|²; (3.4)); Theorem 5.1, necessity (averages over a Følner set D, at most K_2|D|/(q+1-K_2) disjoint large translates, their contribution is O(b_n²)). I found no error. So the statements of Section 9.3, including the last one on groups without elements of small order, are correct as far as I can see, although the preprint is unrefereed.

## Does the theorem answer the questions of the sheets?
N132: no, and the paper says so (open for μ(E) ≤ 1/2, already for two B_2-sets). N233: only for ≤ B log n terms; said so. N127: a uniform estimate without a rate; it decides no implication of the conjecture; said so. Novelty and credit: the comparison in Section 1.5 is fair and complete as far as I can check.

## What I did not check
The originals of Nazarov 1992/1993, Miheev, Pisier and Horn (not reachable from my machine; the author's page and the web archive refuse automated requests); the parts of Wang's preprint that are not used in Section 9.3. (I compiled `main.tex`: 16 pages, no warnings.)

## Patches
The fixes 1–9 and 12 are in `sidon_code_audit1/n132_fixes.diff`, the fixes of the sheets (issue 11, and issue 5 of the report on N131) in `sidon_code_audit1/sheets_fixes.diff` (`patch -p1` in the root of the repository; tested with a dry run). The patched files were compiled in a scratch directory (three runs): no errors, warnings, undefined references, overfull or underfull boxes; the paper keeps 16 pages.
