Curated by Paata Ivanisvili

# Hostile audit A of `targets/random-spectra-small-ball/constructor_A.md` (N233, polynomials with few terms)

22 December 2026. Started 12:07 PT, first version 12:31 PT, final version 12:41 PT.

**Audited versions.**
- `constructor_A.md`: read completely in the version of 12:04 PT (md5 1f790c13343036baa1525d566e6535e9). The final version (12:09 PT, md5 f7b546aac0751df8bc239f31e650fcd4, the one named in `MAIN_READY.txt`) was compared word by word. It changes only the header, Remarks 5.1–5.3 and Sections 6–9. No theorem, no proof and no constant changed. The changed remarks were checked too.
- `blind_statements_A.md`, md5 bac9c2372baa2187aeeb7213a88f4df6 (named in the task). No other `blind_*` file was opened.
- **Extra, outside the task:** `supplement_A.md` (12:24 PT, md5 efaa6136102d2809cad06e6b3d1f0957). The author wrote it after the task was given. It improves the ranges of Theorems 3 and 4(a), and it was checked in the same way (Section 5).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 1.1, 1.2, Theorem 1 | **VALID** |
| Proposition 2 | **VALID** |
| Theorem 3 | **VALID**; it uses Theorem 1 and Corollary 2 of `paper/zygmund-union-large-sets` (final) |
| Lemmas 3.1, 3.2 (lift and transfer) | **VALID** |
| Theorem 4(a) | **VALID** as an implication; its conclusion is conditional on (D_α) for some α < 1−p |
| Theorem 4(b) | **VALID** |
| Theorem 4(c) | **VALID** |
| Corollary 5 (i), (ii) | **VALID** |
| Remarks 5.1–5.3 | **VALID** |
| Supplement: Propositions 6, 7 and their consequences | **VALID** |

No fatal error and no gap. The required fixes concern only the text for the sheet (Section 2).

## 2. Required fixes (sheet text only)

1. **"(a torus form of problem N132 for two Sidon sets)"** is imprecise, and "Sidon set" in the sense of R ≤ 1 is not explained on the sheet. What is proved is one direction: a positive answer to N132 for two spectra with R ≤ 1 implies (D_{1/2}) (Remark 5.2). The converse is not known.
2. **"for many terms: everything"** (line "Still open") is wrong on this sheet. Items (i)–(viii) are about polynomials with any number of terms and special sets E. Open are:
   - the question itself, for every p ∈ (1/2,1);
   - its form for polynomials with few terms, which depends on the unknown number β*.
3. **Range in the large-set statement:** by Proposition 6 of the supplement it holds for polynomials with at most c(p) log n/log log n terms. Use this range.
4. In the definition of (D_β) the text does not say what |·| is on 𝕋^t: the normalized measure.

The accepted text is in Section 7.

## 3. Check of the proofs, by the points of attack

**Union bounds (Theorem 1, Proposition 2).**
- The union bound runs over pairs (V, x), not over S. Here V is the space of short relations supported in S', and x is the list of the elements of S'. The set S enters only through the height bound H = sL^s for a basis of V (Lemma 1.1).
- Lemma 1.1: the basis of V comes from the kernel of B. Its entries are ϱ×ϱ minors, bounded by L^ϱ (Hadamard), and the vectors have at most ϱ+1 ≤ s−1 nonzero coefficients y_i. Checked line by line and by computer.
- For each V there are at most n^{σ−v} points x, because the points lie in V^⊥, a space of dimension σ−v (Lemma 1.2).
- v > (1−α)σ gives n^{σ−v}δ^σ ≤ n^{−γσ}. The number of spaces V costs at most n^{γσ/2} exactly under the hypothesis s² log(3sL) ≤ (γ/2) log n. The last sum is at most 6q² for q ≤ 1/2, because 6q² − 11q + 4 ≥ 0 there.
- σ ≥ 2 holds because the elements of S' are positive, so that V ≠ Q^{S'}.
- Horn's theorem is applied to the images ē_a in Q^S/W_L(S), with the rank r_L^S, not with dim W_L(S'). This is the right matroid. The remark that Proposition 2 does not give the partition is correct.

**Theorem 4(a): quantifiers.**
- F is built from ω_α, λ(m) and Turán's constants c_J(m) only. α, γ and n₀ depend only on p, so F depends only on p.
- Uniformity in t, M and c is essential, and it is there. The lifted pair (t, {M_a}) depends on P and n, and t can be as large as s_n; (D_α) is a supremum over all t, M and c.
- For each m only finitely many n are outside the good range (L_n/s_n → ∞). For these n Turán's lemma is used, so F(m) > 0.
- Lemma 3.2 is used with L = L_n ≥ 64 s_n/η(m)² ≥ 64|S|/η(m)², as required.

**Transfer between T and the torus, both directions.**
- T^t → T (Lemma 3.2): Jacobi–Anger expansion with a Gaussian weight. The two characteristic functions differ only by the relations of length > L, because all shorter relations lie in Γ (Lemma 3.1(iv)). The bound |J_m(z)| ≤ (z/2)^{|m|}/|m|!, the count of the signs (at most 2^l vectors κ with given |κ_a|), the moments of |ξ| under ρ and the series for L ≥ 64s/η² are correct.
- T → T^t (Step 2 of 4.2; used in 4(b), 4(c) and 5.1): a line with a generic direction θ. Two conditions on K are needed, and both are present: K ≥ 2max|v|_∞ makes the frequencies distinct (4(b)), and K ≥ 4max|v|_∞ transfers the difference structure (4(c), 5.1).

**Planting of copies in A_n with probability → 1 (Theorem 4(b)).**
- The homogenization (v,1) and the restriction to the span do not change the small-ball probability, and they preserve the condition rank Y ≥ β|Y| (the ranks of subsets do not decrease). ⟨v,f⟩ = 1 for all v keeps the copies inside {1,…,n}.
- First moment: EX ≥ cn^{d−(1−p)σ} → ∞, because d = rank M ≥ β|M| > (1−p)|M|.
- Second moment: disjoint pairs are negatively correlated. Pairs that share j ≥ 1 points contribute at most C n^{−(β−(1−p))j}(EX)². This uses the rank bound for the subset π(U) ⊂ M, so here the hereditary form of 𝒞_β is needed.
- K(η) = |M| is fixed before n.
- For every F the inequality of N233 then fails with probability → 1, not only with probability > 0.01. So a failure of (D_β) for one β > 1−p refutes N233 for this p.
- If "spectrum A" in Nazarov's text means that all coefficients are nonzero, nothing changes: zero coefficients can be replaced by very small ones.

**Theorem 4(c): Nazarov's theorem.**
- Used is [N93, Theorem 3.6], read in the original (p. 47). Its only hypothesis is condition (3.1), R(Λ) < ∞. Its bound is C(E,Λ) = exp{B(ε,R(Λ))/μ(E)^{2+ε}}, and B depends only on ε and R(Λ).
- It is applied to Λ = {⟨v,θ⟩} with R(Λ) ≤ 1/(2β−1). The path argument for this bound is correct. Equality occurs, for instance for three pairs {u_i, u_i − w} (β = 2/3, R = 3).
- The bound ν(η) depends only on β.

**Corollary 5.**
- (i) The infimum β* is handled correctly on both sides: for p < 1−β* there is α ∈ (β*, 1−p) with (D_α), and for p > 1−β* there is β ∈ (1−p, β*) without (D_β). The value p = 1−β* stays undecided, and the text says so.
- (ii) is the contraposition of (b) with β = 1/2 > 1−p₀. It is correct both for 𝒮(p₀) and for N233 itself (probability at least 0.99 for all large n).
- 𝒞_{1/2} is exactly the class of unions of two linearly independent sets, by Horn's theorem.

**Theorem 3: what it adds.**
- For general sets E and all polynomials the inequality was known only for μ(E) > 1 − c(p), with a number c(p) that is not computed (the Λ(q) property, sheet item (v)). For few terms, Turán's lemma gives constants that get worse with the number of terms.
- Theorem 3 gives, for few terms, the explicit threshold 1 − 1/k(p) and a constant that does not depend on the number of terms.

## 4. Cited results compared with their sources

- [N93], Theorem 3.6 with condition (3.1), and Theorem 1.4: the original text (Algebra i Analiz 5 (1993), no. 4).
- `paper/zygmund-union-large-sets`, Theorem 1 and Corollary 2: the hypotheses (J, R, μ(E) > 1−1/J) and the bound (1.3) agree with the use for J = k, R = 1.
- `paper/random-sparse-zygmund`, Lemma 2.3: c_J(m) = (m/2)(m/28)^{2J−2}, nonincreasing in J.
- Remark 5.2: Section 6 of the union paper contains the torus model, Corollary 8 and the statement on Hamming distances.
- Not opened: Horn 1955, Edmonds 1965, DLMF 10.14.4 (standard statements, used in their usual form).

## 5. The supplement (`supplement_A.md`)

**Proposition 6 (VALID).** The union bound now runs over the short relations themselves: at most s³(2s+1)^{Ls} ≤ exp(2Ls log(3s)) data, each of which determines V. The other elements of S are not used. With σ ≥ 2 the probability is at most n^{γ}·n^{−2γ}. Consequences, checked:
- Theorem 3 for at most c(p) log n/log log n terms;
- Theorem 4(a) with s_n of order (log n/log log n)^{1/2} (this follows already from Theorem 1).

**Proposition 7 (VALID).** For L ≥ 8 the hereditary rank modulo the relations of length ≤ L fails for sets S ⊂ A_n of size C log n, with probability → 1.
- Coupling with a Bernoulli set, and at least n^{2p−1}/200 disjoint pairs for every difference D ≤ n/2 (this needs p > 1/2): correct.
- Binary chains from τ, τ+1 to x_i: every relation R_j has sum 0 and length ≤ 8, also for j = 0 and j = J−1. The telescoping sum gives (7.1), so r_L^S(X) ≤ 2.
- Consequence: the reduction of Theorem 4 through short relations stops at about log n terms. This is a limit of the method, not evidence for a negative answer. The supplement says so.

## 6. Programs in `code_audit_A/` (evidence only) and novelty

- `check_steps.py` (output `check_steps.txt`):
  - Lemma 1.1 for 150 random (S, S', L): the basis lies in S' and has entries within the bound.
  - 4(c) for 415 random exponent sets with β > 1/2: no violation of R ≤ 1/(2β−1), equality in 244 cases.
- `check_lift.py` (`check_lift.txt`):
  - Lemma 3.1 for 60 random sets with planted relations, in exact arithmetic: t, θ, the rank formula for all S', and the short relations.
  - Lemma 3.2 on 16 cases with one relation of known length: the difference of the two integrals lies below the claimed series bound. Differences below 10^{−14} are rounding error.
  - The distributions of |P| on T and of |Q| on T^t agree within the error of the simulation, for 4 sets with 6 elements and 3 independent short relations.
- `check_supplement.py` (`check_supplement.txt`): Proposition 7 on three simulated sets A_n (n up to 10⁵, k up to 6): all chains exist, every relation has length ≤ 8, (7.1) holds exactly, r ≤ 2.
- `check_classes.py` (`check_classes.txt`): the bounds for the class sizes in Section 8, on 192 random pairs (M, Δ): no violation.

**Novelty.** I searched the web and arXiv on 22 December 2026 for the question itself, for dimension-free small-ball bounds on tori, and for unions of lacunary spectra. The nearest results are:
- arXiv:2609.12566, on Λ(p) selection, already cited on the sheet;
- arXiv:2108.04268 and arXiv:2603.22664, anti-concentration for polynomials of bounded degree. (D_β) has no bound for the degree;
- a thesis (DOI 10.7907/0p2k-ah86) that extends Nazarov's Theorem 3.6 to lacunary series with polynomial coefficients.

None of them contains the results of this file. Verdict:
- **Theorem 3, Theorem 4(a), (b), Corollary 5 and Propositions 6, 7: NEW AS FAR AS WE CAN TELL.**
- Theorem 1 and Proposition 2 are standard counting arguments, and the author says so.
- Theorem 4(c) is a direct consequence of Nazarov's Theorem 3.6.

## 7. What exactly is open, and accepted text for the sheet

- N233 itself: open for every p ∈ (1/2,1).
- Polynomials with few terms: for p ≠ 1−β* the question is equivalent to a deterministic statement about polynomials on tori. The value of β* ∈ [0, 1/2] is not known, and (D_β) is open for every β ≤ 1/2.
- Few terms and μ(E) > 1−1/k(p): solved (Theorem 3 with Proposition 6).

```latex
\item[(ix)] \emph{Polynomials with few terms} (third pass). For $\beta\in(0,1]$ let $(D_\beta)$ be the statement
\[
\sup\ \bigl|\{y\in\mathbb T^t:\ |Q(y)|\le\eta\|Q\|_2\}\bigr|\ \longrightarrow\ 0\qquad(\eta\to0),
\]
where $|\cdot|$ is the normalized measure and the supremum is over all $t\in\N$, all finite $M\subset\Z^t$ with
$\operatorname{rank}Y\ge\beta\,\#Y$ for every $Y\subset M$, and all $Q(y)=\sum_{v\in M}c_ve^{2\pi i\langle v,y\rangle}\ne0$.
Let $\beta^*$ be the infimum of all $\beta$ for which $(D_\beta)$ holds; then $\beta^*\le\frac12$, by \cite[Theorem~3.6]{Naz93}.
If $p<1-\beta^*$, there are $F>0$ and $s_n\to\infty$ such that with probability tending to $1$ the inequality of the question
holds for all $P$ with at most $s_n$ terms (one can take $s_n$ of order $(\log n/\log\log n)^{1/2}$). If $p>1-\beta^*$,
the question has a negative answer. So for polynomials with few terms the question is equivalent, except for the one
value $p=1-\beta^*$, to a deterministic statement about polynomials on tori. In particular, a positive answer for one
$p\in(\frac12,1)$ would imply $(D_{1/2})$, a small-ball bound that is uniform over all Laurent polynomials whose exponents
form a union of two linearly independent sets; a positive answer to problem N132 for two spectra with $R\le1$ would also
imply $(D_{1/2})$. Unconditionally, with probability tending to $1$, all $P$ with at most $c(p)\log n/\log\log n$ terms
satisfy $\int_{\mathbb T}|P|^2\le M(p,\mu(E))\int_E|P|^2$ for all $E$ with $\mu(E)>1-\frac1k$,
$k=\lfloor1/(1-p)\rfloor+1$ (from the union theorem for sets of large measure, \texttt{paper/zygmund-union-large-sets}).
```

Sentence for "Open": "For polynomials with few terms the answer depends, except for the one value $p=1-\beta^*$, only on the number $\beta^*\in[0,\frac12]$ in (ix), which is not known; $(D_\beta)$ is open for every $\beta\le\frac12$."

## 8. Remark for the author (not a claim of the audit)

Section 6 of `constructor_A.md` names two obstacles on the way to (D_β) for β ≤ 1/2. Both can be removed by short arguments; the proofs below are mine. They do not prove (D_β).

Notation: M ∈ 𝒞_β, k = ⌈1/β⌉, Q = Σ_{v∈M}c_vχ_v with χ_v(y) = e(⟨v,y⟩) and ‖c‖₂ = 1. For a subspace Δ ⊂ Q^t of dimension r let 𝓕_Δ be the σ-algebra generated by the characters in Δ, and V_Δ = E[|Q|² | 𝓕_Δ] = Σ_C|B_C|². Here C runs over the classes of M modulo Δ, and B_C = Σ_{v∈C}c_vχ_v.

1. **The number of repetitions.**
   - By Horn's theorem Q is a sum of k Steinhaus sums, so ‖Q‖₄⁴ ≤ 2k².
   - For Δ ⊂ Δ' we have ‖V_{Δ'} − V_Δ‖₂² = ‖V_{Δ'}‖₂² − ‖V_Δ‖₂² ≤ 2k².
   - So in every increasing sequence of subspaces at most 2k²/ε² steps change V_Δ by at least ε in L². One can stop at the first smaller step.
2. **Long paths.**
   - A class C has rank at most r+1, so |C| ≤ (r+1)/β.
   - If C_1, …, C_m are classes with at least 2/β elements each, then βΣ|C_i| ≤ m + r ≤ (β/2)Σ|C_i| + r. So together they have at most 2r/β elements.
   - All other classes have fewer than 2/β elements. For these, Turán's lemma bounds {|B_C| ≤ δ‖B_C‖₂} with constants that depend only on β, not on r.
   - Hence, if all |c_v|² ≤ β/(4r), then Haar{V_Δ ≤ δ²/4} ≤ 2φ_β(δ), where φ_β(δ) → 0 as δ → 0 and φ_β does not depend on Δ.

What remains is step 4 of the outline: after conditioning, Q has to be close to a complex Gaussian with variance V_Δ, that is, the relations of length ≥ 3 between the classes must contribute little. I have no proof of this. Large coefficients have to be treated separately (for example by adding their exponents to Δ).
