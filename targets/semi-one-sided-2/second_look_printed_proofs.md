Curated by Paata Ivanisvili

# Second look at the proofs printed on the sheets N134 (item (7)), N096 and N088 (conditional remarks)

Hostile second reading, 21 December 2026, 22:56–23:08 PT, by the author of `blind_reconstruction_A.md`, `blind_reconstruction_B.md` and `../nodal-variance-lower/blind_reconstruction_A.md`. The TeX was read line by line before the audit records were opened; afterwards the compiled PDF was compared with it (they agree). The sheets were not edited.

| Sheet | md5 of the `problem.tex` that was read |
|---|---|
| N134 | dd16ee4ff64eeec047ccbbbb54d65173 |
| N096 | 1b6df2769588831cf89494614e094be7 |
| N088 | 8edd7febba745337fd31be60dab706a7, and ef61d59dcbcc08260315089ad19bf7d5 (saved 23:04 PT; only the status line differs, the remark is the same) |

## 0. Verdicts

| Item | Statement | Printed proof | Corrections |
|---|---|---|---|
| N134 (7)(a), \|F\| ≥ ½, bound 4n^{1/8}ρ^{1/64} | **CORRECT** | **CORRECT, complete** | none in the mathematics; C2, C4 (clarity) |
| N134 (7)(a), \|F\| ≥ ¾ and \|F\| ≥ φ | **CORRECT** | **CORRECT** (the case φ in short form) | C4 (order of removal) |
| N134 (7)(b) | **CORRECT** | **CORRECT, complete** | none |
| N134 (7)(c), constant 4 log C/(δϑ) | **CORRECT** | **CORRECT** (short form; full proof in reconstruction A, Section 7) | C3 (notation) |
| N134, "Still open" | one example is wrong | – | **C1** |
| N096, inequality and proof for N(f_n) | **CORRECT** | **CORRECT, complete** | C5 (quantifier) |
| N096, sentence on general functionals | **too general as printed** | – | **C6** |
| N088, conditional remark | **CORRECT** | follows from N096 | none |

No error was found in either proof. C1 and C6 correct false or ambiguous sentences next to the proofs. C2–C5 are wording.

## 1. N134, item (7)

**Line by line.**

- *(J).* Correct. With q = |S| concavity gives |g(0)| ≤ √2σ^qR^{1−q}; σ ≤ R allows every κ ≤ q.
- *(∗).* Correct. For t ∈ D_j^{−1}ℤ the frequencies 0 and −k_i, i > j, cancel; the lowest remaining frequency is −k_j, with coefficient a_j(e(−k_jt)−1). Norms 2 and 2ρ, so the right-hand side is √2·2·ρ^{v(t)}.
- *Choice of t.* v(t) = Σ|c_ν|²e(νt) and the mean value formula are correct. A frequency ν ≡ ±k_j (mod D_j) is a multiple of D_{j−1} = gcd(k_j,D_j) and not of D_j, so each of the two sums is ≤ u_{j−1} − u_j, also when k_j ≡ −k_j and the two classes coincide. The differences telescope to ≤ φ − φ². So b < 2(1−φ)/φ ≤ 2. If j is not bad, the mean value is ≥ φ²; then |e(−k_jt)−1|² ≥ φ and v(t) ≥ φ²/4, and (∗) gives |a_j| ≤ 2√2·√2·ρ^{1/16}.
- *Subtraction.* Parseval's identity gives ρ + 4√nρ^{1/16} ≤ 5√nρ^{1/16}. The exponent κ = ½ ≤ |F| is admissible. The final constant is √2(1+√2)^{1/2}5^{1/4} = 3.29 ≤ 4. "Trivial" is right: the bound is ≥ 2.67 if σ_1 ≥ 1, and ≥ 1.72 if σ_2 ≥ 1.
- *Case |F| ≥ ¾.* 2√2/√3 < 1.64, 1 + 1.64n ≤ 3n, √2·3^{3/4} < 5, and 5·3^{−3/4} > 1. Correct.
- *(b), (c), "So the missing lemma (4) holds", "Limits".* Correct: 4n^{1/8} ≤ 4ⁿ; D_0 | D_1 | … | D_{n−1} = k_n is a strict chain, so 2^{n−1} ≤ k_n. In (c) the count 2ab/δ, the factor (1+η) and the power ϑ/2 give C_Q > 4 log C/(δϑ), as in my own proof.

**Comparison with my proof (reconstruction B).** Independent up to the first step. The sheet weights v(t) with |e(−k_jt)−1|² and uses an additive decrement of u_j; I use averages over residue classes and a multiplicative decrement (factor 3/2). Both give v(t) ≥ 1/16 and at most one bad index for |F| = ½, hence the same exponent 1/64 = (1/16)(1/2)(1/2). My constant is 3 instead of 4.

**Corrections** (exact text; each old text occurs once in the file).

**C1 (needed).** In "Still open". For an integer θ ≥ 2 the numbers k_j = θ^j form a divisor chain, and the head is covered by (7)(a); θ = 2 is the lacunary head itself.

    old: for instance $k_j=\lfloor\theta^j\rfloor$ with a fixed $\theta>1$
    new: for instance $k_j=\lfloor\theta^j\rfloor$ with a fixed non-integer $\theta>1$

The same example is in `AUDIT.md`, "What stays open". (For 1 < θ < 2 condition (a) fails for all large n, by "Limits".)

**C2 (clarity).** In the proof, x is a point of 𝕋 = ℝ/ℤ, but g(0) and "the value ĥ(N) at 0" mean the value at the centre of 𝔻, not at x = 0.

    old: then $\log|g(0)|\le\int_{\mathbb T}\log|g|$ and the concavity of the
    new: then $\log|g(0)|\le\int_{\mathbb T}\log|g|$, where $g(0)=\int_{\mathbb T}g$, and the concavity of the

**C3 (clarity).** Inside the proof of (7) the letter f denotes e(−Nx)h(x) in (a), but the function of the problem in (c).

    old: In the reduction one periodizes $f\chi_E$ at a random scale
    new: In the reduction one periodizes $f\chi_E$ (now $f\in L^2(\R)$) at a random scale

**C4 (clarity).** For general φ there can be several bad indices, and the order matters: (J) for e(k_ix)f_1 needs that all frequencies below −k_i are already removed.

    old: and they are removed one after the other in the same way.
    new: and they are removed in the same way, largest index first.

## 2. N096, remark with the shorter proof

**Line by line.** D_n(s) = Cov(N(f_n),Z): correct, 𝔼Z = 1 and N is bounded, so Fubini applies. Odd orders: N(−f) = N(f). Order 2: an invariant quadratic form on an irreducible (real) representation is a multiple of |·|², and the independence of f_n/|f_n| and |f_n| removes it. Order k of Z: (s^k/k!)(4π)^{−1}∫H_k(f_n), with variance (s^{2k}/k!)·½∫P_n^k, because 𝔼H_k(f_n(x))H_k(f_n(y)) = k!P_n(⟨x,y⟩)^k. The sum over even k ≥ 4 is ≤ (s⁸e^{s²}/48)∫P_n⁴; Bernstein's inequality for θ ≥ 1/n and |P_n| ≤ 1 for θ < 1/n give O(log n/n²) with an absolute constant for n ≥ 2. Cauchy–Schwarz: correct. N ≤ n²: Courant gives at most n²+1 domains, and every component of the zero set contains a closed curve. Measurability: correct (Hardt's theorem).

The consequence with ε: n²·n^{−2ε}/(C(ε log n)⁴n^ε log n) ≥ n^{2−4ε} for large n. Correct.

**Comparison with my proof.** Same inequality with the same denominator: Σ_{k≥4 even}(s^{2k}/k!)·½∫P_n^k = ∫_0^1(cosh(s²P_n) − 1 − ½s⁴P_n²)dt. The sheet compares chaos components, I subtract the explicit second-order term from the averaged density. The printed form is shorter and loses nothing for zonal shifts.

**C5 (quantifier).** ε is bound by "for every" in the hypothesis and free in the conclusion.

    old: So if for every $\varepsilon\in(0,\frac12)$ and all large $n$ there is $s>0$ with
    new: So let $\varepsilon\in(0,\frac12)$: if for all large $n$ there is $s>0$ with

**C6 (needed).** In "Credit for the remark": "The proof works for every square integrable functional with these two invariances", that is, under rotations and under scaling. The proof also uses F(−u) = F(u) to remove the orders 3, 5, …. If scaling means multiplication by positive numbers, the sentence is false. *Counterexample:* n even, F(u) = ∫u³dσ/(∫u²dσ)^{3/2}. It is bounded and has both invariances, but F(−u) = −F(u) and D_F(s) ~ κ_n s³ with κ_n ≠ 0 as s → 0 (because ∫P_n³ > 0 for even n), so n²D_F(s)²/(s⁸e^{s²} log n) → ∞. Quadrature for n = 2 confirms it: D_F(s)/s³ → 0.0165 up to a normalization of F, and the quotient of the lower bound (with C = 1) and Var F is 0.68, 2.8, 11.3 for s = 0.2, 0.1, 0.05. For N(f_n), the nodal length and the number of critical points nothing changes.

    old: The proof works for every
         square integrable functional with these two invariances;
    new: The proof works for every
         square integrable functional that is invariant under rotations and under multiplication by every real $c\ne0$ ($c=-1$ removes the odd orders);

(The line break in the old text is the one in the file. The record `../nodal-variance-lower/AUDIT.md` says "multiplication by constants" and is correct, if −1 is included.)

## 3. N088, conditional remark

Correct. For a fixed s the inequality gives Var N(f_n) ≥ (c²/(Cs⁸e^{s²}))n² log n for the n in question, so Var N(f_n)/n² is unbounded and both forms of (a) fail. No correction. (The status line saved at 23:04 PT, "No unconditional progress; …", is not one of the labels listed in the comment at the top of the file.)

## 4. Citations next to the two proofs, checked in the sources

- Kozma–Olevskii, arXiv:1202.5538, end of §4: the definition, the example {−2ⁿ} ∪ ℤ⁺ and the quoted sentences are as printed.
- Abbe–Pereira–Singer, arXiv:1801.04366, Theorem III.2 ("Chapman–Robbins for orbits"), compact subgroup of O(L): as cited. It is stated for estimators; the proof is the same for every statistic.
- Gass et al., arXiv:2512.17076: Corollary 2.18 (orders 1 and 2 vanish, under F(tγ) = F(γ) for all real t), Corollary 2.20(v) (Betti numbers, so components): as cited.
- Wigman: erratum Comm. Math. Phys. 309 (2012), 293–294; Theorem 1.1 of the arXiv version has 1/32: as cited.
- D_20(4) ≈ −1.6: my own Monte Carlo (other code, 6000 samples) gives −1.76 ± 0.11, and D_20(3) = −0.72 ± 0.11. Consistent.

My search for the reconstruction of 21 December had missed the second and the third reference; Section 9 of `../nodal-variance-lower/blind_reconstruction_A.md` is incomplete in this point.

## 5. Optional improvements (not corrections)

- *Fewer bad indices for small φ.* Call j bad if u_{j−1} > (3/2)u_j. For the other j the mean value is ≥ 4u_j − 2u_{j−1} ≥ u_j ≥ φ², so the rest of the proof is unchanged, and (3/2)^b < u_0/u_{n−1} ≤ 1/φ. So b < log(1/φ)/log(3/2) instead of b < 2/φ; for φ ≥ ½ this is again b ≤ 1.
- *Case |F| ≥ ¾ with Parseval.* The same subtraction gives 4n^{3/8}ρ^{3/8} instead of 5nρ^{3/8}.
- *Item (4).* By (7)(c) with δ = ½ the constant 32 log C/ϑ there can be replaced by 8 log C/ϑ.

## 6. Checks made for this reading

Temporary scripts, not kept in the repository; no verdict depends on them. (i) The mean value formula, the bounds for the two class sums, the choice of t and the number of bad indices (both definitions) on 4847 pairs (heads with the gcd condition, random and structured sets F): no exception. (ii) All numerical constants of item (7). (iii) The counterexample in C6. (iv) C1–C6 were applied to copies of the two files: every old text is found exactly once, both copies compile without errors or overfull lines, and the numbers of pages stay 6 and 4.
