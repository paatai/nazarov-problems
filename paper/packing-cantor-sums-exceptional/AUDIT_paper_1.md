Curated by Paata Ivanisvili

# N191, paper "Packing measure of sums of Cantor sets: exceptional sets of dimension zero": paper audit 1

**Verdict: ACCEPT WITH FIXES (no fatal, no major issue; 3 minor, 4 cosmetic).**
Read: main.tex, md5 691eb3e314bbb581d44f1eb12f72661a, and main.pdf, md5 33c5170aaf0450960b6012ff4a8f26d4 (12 pages). Started 29 December 2026, 23:40 PT; final version 23:52 PT. One automated reader. The report of the other auditor was not opened.

## 1. Statements

| Statement | Verdict | What I recomputed |
|---|---|---|
| Lemma 2.1 (density) | VALID | Vitali for closed balls; outer measure; covers |
| Lemma 3.1 | VALID | both cases; W; 2^{−j−1}·2^{−k−1}·½; exponent n+k(n)−j−k−3−m−m′ = k(n)−k−m′−3 ≤ log(w₊/λ)/log(1/b)−2 |
| Theorem 1.5 (criterion) | VALID | A_n, κ, Markov, limsup, Borel set Z |
| Lemma 4.1 | VALID | (1−3a)/(1−a); quantifiers in Hochman's set E; the same n for a and b |
| Lemma 4.2 (Frostman exponent) | VALID | see Section 3, point 1 |
| Proposition 4.3 (many digits) | VALID | ℙ_p([c]) = p^{m+m′}2^{−t}g^t; p^{1+α} = a^{s_p}; choice of ε, ϑ |
| Theorem 1.1 | VALID | interval of λ, N₂, Fatou |
| Lemma 6.1, Proposition 6.2 | VALID | Erdős–Turán, η = 1/(1+τ); N^{η/2}·N^{1−η} |
| Lemma 6.3 | VALID WITH FIX (issue 3) | F′ ≥ k/b−C ≥ k; number of k and of l |
| Theorem 1.2, Corollary 1.3 | VALID (issues 2, 3 concern the text) | see Section 3, points 2, 3 |
| Theorem 1.6, Lemmas 8.1–8.3 | VALID | see Section 3, point 4 |
| Theorem 1.7, both parts | VALID | N/4+N/4 < N; condition (S) is used for Proposition 4.3 |
| Remarks 5.1, 6.4, Section 9 | VALID | example 2a²+2a = 1; s(1/4,1/5) = 0.9307; density of a^i b^{−l} |

## 2. Quoted results

| Source | Compared with | Result |
|---|---|---|
| [Sh] Theorem 1.11, Lemma 7.1, Theorem 7.2 | arXiv:1609.07802v3 | correct: arbitrary finitely supported digit laws; convergence uniform for *all* x ∈ X; the factors in Lemma 7.1 run exactly through Y = [γ₂/γ₁,1/γ₁); separation is needed only for infinitely many n |
| [Ho] Theorems 1.7, 1.8 | arXiv version | correct (exceptional set ∩_ε∪_N∩_{n>N}) |
| [NPS] Section 5, Theorem 4.1; [ShSo] Theorem E; [Or]; [Po]; [BMS] Theorem 9.4 | arXiv | correct; the quotation is verbatim |
| [PSS] Proposition 1.3 | only through arXiv:1204.2121, (1.11) | agrees |
| [H1] Lemma 4.3, [I1], [I2], [N191] items (7), (9) | repositories | correct |
| [KN], [BG], [Ma], [TT], [MU], [Mat], [Er] | not opened ([Er] through [NPS]) | statements are the standard ones; [TT] is not needed, the proof is given |

## 3. The points that decide the validity (own derivation)

1. **Tilted digit measures (Lemma 4.2, Proposition 4.3).** For the digit law (p,(1−p)/2,(1−p)/2) with p > 1/3 the digit 0 has the largest mass, so ‖Δ‖_q^q ≤ p^{q−1}, and Shmerkin's formula gives at least Σ log(1/p)/log(1/γ_i) = s_p; the minimum with 1 is harmless only because s_p < 1, and p can be chosen so because s < 1. The convergence is uniform on the whole circle, also at the discontinuity of x ↦ μ_x. Transfer from Y to a compact set: η_{γ₂} = ζ_l * S_{γ₂^l}η_{γ₂}; in one direction an average of translates, in the other one the atom of ζ_{l′} at 0 of mass ≥ p^{l′}; l is bounded. On the set of near-coincident c one gets Σ2^{−t}g^t ≤ C p^{−(1+α)m}a^{(s_p−ε)m} = Ca^{−εm}, without loss, because p^{1+α} = a^{s_p}. This is the heart of the paper and it is correct. (Numerical look, a = 1/10, b = 1/7, p = 0.36: the sum stays below 80 for m ≤ 8, while the part with t ≥ m/2 falls from 8.3 to 0.9.)
2. **Frostman average over b.** Order of the constants: I, j₀; then E; β, ϱ; τ, η; A = 4/(β log(1/a)); ρ. Lemma 6.3 loses the factor j ≤ 2N and the factor m (values of ⌈mα(b)⌉). For m > A log N the sum is ≤ CN(1+log N)N^{−2}. For m ≤ A log N one b is fixed and n runs; the total weight N^{η/2} is beaten by the discrepancy N^{1−η}. Both parts are uniform in b ∈ G_τ, as needed for Fatou on G_τ. Only j₀ needs a word (issue 3).
3. **Parameter b at λ = 1.** F(b) = k log b + log V_c(b) − log(a^jU_c) has F′ ≥ k/b − C ≥ k for large k, since V_c ≥ 1−2b₂ and |V_c′| ≤ C on I; U_c does not depend on b. So for fixed j, k, l, c the parameters lie in one interval of length ≤ Ca^m. No transversality for pairs of digit sequences is needed. Finite type and (S) fail only on sets of dimension 0; for a < 1/3 the bound for a holds for every n, so Hochman's "infinitely many n" for b is enough.
4. **Lemma 8.2.** At most 4M positions, 4M+1 disjoint intervals (Y^r,Y^{r+1}]; positions l/α ≤ 1 do no harm. ht(γ) ≤ Cℓ, B ≤ Cd, so Theorem M gives ℓY log(1/a) ≤ C₅ℓ log(2d) with C₅ independent of C_M; the choice C_M > C₅/log(1/a) is not circular. If Rγ = 1, then c₂d ≤ C(C_M log(2d))^{4M}, so d ≤ E_M.

The other points on the list in STATUS.md (Lemma 3.1 for all j ≥ 0, H(n) and the exceptional n in Theorem 1.7) were recomputed as well; correct.

## 4. Issues

**1 (minor). Abstract, line 51: a hypothesis is missing.** The sentence on λ holds by Theorem 1.1 only for irrational log b/log a; for rational ratios nothing is proved. Replace "We show that for `$a,b<\frac13$` the set of all `$\lam>0$`" by
```latex
We show that for $a,b<\frac13$ with $s<1$ and $\log b/\log a$ irrational the set of all $\lam>0$
```

**2 (minor). Example after Corollary 1.3, line 96: the assumption on a is missing.** For 1/3 ≤ a < 1/2 the claim is not proved in the range δ_K/d_a−1 ≤ α < 1/d_a−1. Replace "For `$\cH^{\delta_K}$`-almost every `$\alpha\in E_K$` with `$\alpha<1/d_a-1$` the pair" by
```latex
Let $0<a<\frac13$. The map $\alpha\mapsto a^{1/\alpha}$ is locally bi-Lipschitz, and sets of dimension $0$ are null sets of $\cH^{\delta_K}$. So by Theorem~\ref{t:b}, for $\cH^{\delta_K}$-almost every $\alpha\in E_K$ with $\alpha<1/d_a-1$ the pair
```

**3 (minor). Lemma 6.3, line 377, and proof of Theorem 1.2, line 394: order of the constants.** In the proof j₀ is fixed first, then T_n, A_N and E are defined with it, and ϱ is chosen on E afterwards. The lemma, as stated, gives a j₀ that may depend on ϱ. Its proof gives more. Replace "There are `$j_0$` and `$C$` such that" by
```latex
There are $j_0$, which depends only on $a$ and $I$, and $C$ such that
```
and in line 394 "and let `$j_0$` be large" by
```latex
and let $j_0$ be the number of Lemma~\ref{l:trans} for this $I$
```

**4 (cosmetic). Line 153.** "a total weight `$e^{h(\rho)m}$` with `$h(\rho)\to0$`" is not the h of Section 2.1, where the weight is 2^{(2+α)h(ρ)m}. Replace by
```latex
a total weight of at most $e^{\eps(\rho)m}$ with $\eps(\rho)\to0$ as $\rho\to0$
```

**5 (cosmetic). Lemma 4.2, line 270.** The radius changes too. Replace "we divide `$X+z'X'$` by `$z'$`." by
```latex
we divide $X+z'X'$ by $z'$; the radius then changes by a factor from a compact subset of $(0,\infty)$.
```

**6 (cosmetic). Lemma 8.2, line 470.** "be a point of `$[c_i]$` with" → "be the values of `$(U,V)$` at a point of `$[c_i]$` with".

**7 (cosmetic). Abstract, last sentence.** The introduction mentions an algorithm that computes one pair with positive packing measure. Replace "for every explicitly given pair with `$s<1$`" by "for every pair with `$s<1$` that is given by a formula".

## 5. Optional

- Section 9.2: the pieces are also *subsets* of C_a+λC_b, so λ ∈ E_{a,b} implies λ/a, λb ∈ E_{a,b} as well: E_{a,b} is invariant under multiplication by a^{±1} and b^{±1}.
- Theorem 1.1 holds for all real λ ≠ 0, because C_b = 1−C_b.

## 6. Formal points, sheet, literature

Own build (three runs): 12 pages, no warnings, no undefined references. First page, pdfauthor and the acknowledgments sentence are as required; no e-mail addresses, no other names of companies or products. The sheet N191 (items (9), (11)–(13), short proofs) agrees with the paper. A web search found no earlier result on the packing measure of C_a+λC_b with exceptional sets of dimension 0; the credits to Peres–Simon–Solomyak, Shmerkin, Shmerkin–Solomyak, Hochman, Hokanson are right.
