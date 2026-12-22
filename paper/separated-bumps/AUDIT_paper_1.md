Curated by Paata Ivanisvili

# Paper audit 1 — `paper/separated-bumps`, draft 2

**Audited:** `main.tex` md5 5aabd6bdb5c04a1f14b0740294e820e6 at the start (03:38 PT) and at the end (04:07 PT, 22 December 2026). `AUDIT_paper_2.md` was not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 9. All fixes are in `code_audit1/fixes.diff` (tested: applies with `patch -p1`, three runs of pdflatex, 15 pages, no warnings).

- Every proof was read line by line as if it were new, and every inequality was recomputed. No gap.
- The three parts that only one person had read are correct: see Section 2.
- The credit is fair and agrees with the sources. One credit is missing (F5).
- Two optional improvements with complete proofs are in Section 5. O1 proves Theorem 1.4 for all growth functions; its proof is shorter than the printed one, makes the paragraph "Normalization" superfluous and settles the first open point of Section 7.4. O2 finds the right condition for fractional sparse operators for p = 2. Both need a second check before they are used.

*Is there enough for a paper?* Yes. The strong type theorem for Young functions is Pavlov's, and the paper says so in the abstract and in Sections 1.1, 1.2 and 1.4. What remains is a short proof by one general principle, Theorem 1.5 for all p, Theorem 1.6 (Lerner's conjecture), the weak type inequalities, the optimal order of the constants, and the failure of Rahm's conjecture for positive order.

## 2. The parts that only one person had read

**Section 5, last paragraph (normalization): correct.**
- Φ*(1) = 1, Φ*(t) ≥ t, and Φ*(t)/t^θ = max{Φ(ct)/(Φ(c)t^θ), t^{1−θ}} is nondecreasing.
- Φ(ct)/Φ(c) ≤ Φ*(t) ≤ Φ(ct)/c for t ≥ 1. So the two integrals converge together; the part over (1,c) is at most log c.
- For μ > ‖u‖_{Φ*,I} the mean of Φ(cu/μ) is at most A = Φ(c), and Φ(A^{−1/θ}s) ≤ A^{−1}Φ(s). This gives the inequality between the norms. It uses Φ(0) = 0, which follows from the hypothesis but is not said (F7).
- Tested on 3000 random step functions: the quotient of the two sides is at most 1.

**Section 7.1 (loglog functions with σ ≤ 1): correct.** Compared with Sections 2 and 3 of the source.
- With s = 1/(ΦΦ′), Ψ = Φ′ and L = log(1/s): Ψ ≈ L(log L)^{1+σ}, d log Ψ = (1+o(1)) dL/L.
- Lemma 2.1 of the source says that 1/(sΨ₀(s)) is integrable near 0. I recomputed it: ∫ds/(sΨ₀) = ∫dt/Φ₀ + ∫dΦ₀′/Φ₀′².
- Together with Ψ₀ ≤ CΨε(Ψ) and the Cauchy–Schwarz inequality this forces ∫dL/(L(log L)^{(1+σ)/2}) < ∞, that is, σ > 1.
- The statement that Φ₀ = Φ, ε = 1 satisfies all hypotheses except (1.7) is right.
- One sentence after it is imprecise (F8).

**Section 7.3 (Rahm's conjecture for positive order): correct.**
- X_k ≤ P_k ≤ 2X_k and c_k ≤ 2β^{n−γ} ≤ β^n/4, so (2.1) holds. Each retained cube of generation k has mass 1/P_k and |Q|^{γ/n}w_Q = X_k/P_k ≥ 1/2, so A w ≥ (N+1)/2 on the support.
- The three cases ℓ ≥ 1, β^{−k−1} ≤ ℓ < β^{−k}, ℓ < β^{−N} are complete. In each of them t ≤ Cy and |log₂ℓ| ≤ C(N + |log₂y|), and C does not depend on N.
- The bound CN^{1+δ} for t^pψ(w_Q) and t^{p′}ψ(w_Q) follows from t^p ≤ C t^{p/2}y^{p/2}. As 1+δ < min(p,p′), the right side of (7.1) is o(N).
- (7.1) is Rahm's D_{p,q} with p = q, raised to the powers p and p′ (compared with his Theorem 1.3 and Conjecture 2.1).
- Tested for n = 1, β = 64, N ≤ 6, p = 2 and 3, two positions of the retained cubes: L₁/N^{1+δ} and L₂/N^{1+δ} do not grow, A w = N+1.

## 3. The other proofs

| Part | Result | What was recomputed |
|---|---|---|
| Lemma 2.2, Proposition 2.1 | correct | parallel principal cubes, nestedness of α(Q), β(Q); weak type with η = 2^{−p−1} and finiteness of the supremum; Lerner–Nazarov, Lemma 6.6, with 3/2; Lerner 2016, Theorem 3.1 (Dini kernels, f integrable with compact support) |
| (3.2)–(3.5), Lemma 3.2 | correct | strict monotonicity of i(F); v_Q varies by less than 4^{p−1}; Hölder with weights 2^{−(m−i)/2}; layers by (2.1) |
| Lemma 3.3 | correct | (B) is applied at the point λ = h(x), and the i(F)−j are distinct; (C) is not used |
| Section 3.4 | correct | partition; both bounds for the crossing classes; P(l+1+log P) ≤ (l+1)P²; the double series converge for all p > 1 |
| Lemmas 3.4, 3.5 | correct | (iii) also for Q = Q₀; bad cubes 4·⅛ = ½; 5/8 and 1/32; identity (3.13) and telescoping (every cube of 𝒫 except Q₀ is a part exactly once); Q is a part of π(Q); b > 0; ½log(1/(4b(1−b))) > ½log 8 > 1 |
| Section 4.1 | correct, one step in the wrong order (F6) | 1/16 + 1/16; s/8 < 2^m < s; g(2^m) > 2^{−r−7}; m ≥ −r−5; sum over r |
| Corollaries | correct | Ā(2s) ≥ sτ, layer cake formula, change of variables; Φ(0) < 0; statements compared with the sources |
| Section 4.3 | correct | (4.3) with 2^n; 1/log 2 < 2; dyadic grouping in (4.4) |
| Section 4.4 | correct | scaling by inf ψ; neighbouring dyadic interval nearer to 1; no crossing cubes |
| Theorem 1.4 | correct | three cases for \|I\|, (5.1) with argument ≥ 1, second condition, lower bound, duality with the constant p′ |
| Proposition 6.1 and the second proof | correct | the new classes; (6.2) with 2^{−l−2}·2^{l+1} = ½; Amemiya norm; (3.7) from (A), (B) |

## 4. Required fixes (all MINOR)

| No. | Place | Problem | Change |
|---|---|---|---|
| F1 | 1.1 | "Lerner wrote in 2022 that the conjecture is still open": the text is of August 2020, the paper appeared in 2022 | both years are named |
| F2 | 1.1 | "The weak type inequality is not mentioned in these preprints": Zhou's introduction mentions weak type inequalities (Cruz-Uribe–Pérez) | "The second conjecture, on the weak type inequality, is not treated in these preprints" |
| F3 | 1.3, 1.4 | "he" for X. Cen and Y. Zhou, whose gender is not known from the papers | neutral wording |
| F4 | 1.3, 7.3 | Rahm writes his conjecture for "T" without an order and refers to Lerner, who treats order zero. "Rahm's conjecture is false" must not say more. In (7.1) the convention for cubes with u(Q)v(Q) = 0 is needed, and C may depend on ψ | "the conjecture does not specify the order"; "Rahm's conjecture, read for these operators, says that …" |
| F5 | 7.3 | **missing credit:** weights of this kind are due to Sawano, Sugano and Tanaka, J. Math. Anal. Appl. 449 (2017), 456–463, who used them against the analogue of the Muckenhoupt–Wheeden conjecture for fractional integrals (‖M_γ(·w)‖ ≤ C, ‖I_γ(·w)‖ ≥ cN). He's note names them as its source | sentence and reference [SST] |
| F6 | 4.1 | (4.1) divides by λ_Q before λ_Q > 0 is shown | u_Q ≤ 2λ for all λ > λ_Q first, then (4.1) |
| F7 | 5 | the formula for ‖u‖_{Φ,I} and the last paragraph need Φ(0) = 0 | one clause: Φ(t) ≤ t^θ for t ≤ 1 |
| F8 | 7.1 | "The proof in [NRV] uses a Bellman function of four variables": the source uses two functions, B₁(N,A) and B₂(u,v,L,A), and (1.7) is needed for B₂ | corrected |
| F9 | 1.2, 1.4 | "bounded operators" → "bounded linear operators"; "Let A ∈ B_p" → "Let A ∈ B_p be a Young function" | corrected |

## 5. Optional improvements (need a second check)

The diffs apply after `fixes.diff`. `optional_both.diff` contains O1 and O2 together (15 pages, no warnings).

**O1 (`optional_optimality.diff`). Theorem 1.4 holds for every growth function with Φ(0) = 0; no condition on Φ(t)/t^θ.** Let Φ^{−1}(y) = sup{t ≥ 0: Φ(t) ≤ y}, a = 2^{−m}, 2^m ≥ 4N, u = a^{−1}1_{[0,a)} and v(x) = (aΦ^{−1}(max{1, x/(2a)}))^{p−1} on [0,1).
- For an interval I that meets [0,a) let y = |I|/|I∩[0,a)|. If x ∈ I and x ≥ 2a, then |I| ≥ x/2, so x/(2a) ≤ y. Hence v ≤ (aΦ^{−1}(y))^{p−1} on I.
- As ‖u‖_{Φ,I} = 1/(aΦ^{−1}(y)) and ⟨u⟩_I = 1/(ay), both conditions follow in one line, the first one with the constant 1. No doubling of Φ^{−1} is needed.
- The lower bound is c∫₁^{1/(2a)}y^{−p}Φ^{−1}(y)^{p−1}dy ≥ c′∫_{t≥1, Φ(t)≤N}(t/Φ(t))^{p−1}dt/t by Fubini's theorem. The summand 1 is there if Φ(1) = 1.
- A growth function with 0 < Φ(0) < 1 is replaced by (Φ−Φ(0))/(1−Φ(0)). If Φ(0) ≥ 1, the values of Φ above 1 do not matter.

So (1.6) is necessary for all growth functions with Φ(0) < 1. The first sentence of Section 7.4 disappears. Tested on 400 random step functions with jumps and long plateaus.

**O2 (`optional_fractional.diff`). The right condition in Section 7.3.** Let 0 < γ < n and q = min(p,p′).
- (a) If ∫₀^∞(ψ^{−1/p}+ψ^{−1/p′})dt/t < ∞, then (7.1) holds (level sets of ⟨u⟩_Q and Minkowski's inequality, as in Rahm–Spencer; the sum over nested cubes of one level is geometric because γ > 0).
- (b) If ψ(t) = ω(|log₂t|) with ω nondecreasing and doubling, and ∫₀^∞ψ^{−1/q}dt/t = ∞, then (7.1) is false. The example is the printed one with X_k = β^{(n−γ)k}ω(k)^{1/q}; now L₁ and L₂ are bounded, and the norm grows like Σ_{k≤N}ω(k)^{−1/q}. It contains the printed example and the end point δ = q−1.

So for p = 2 and such ψ the condition ∫ψ^{−1/2}dt/t < ∞ is necessary and sufficient, which answers the last open point of Section 7.4 for p = 2. Tested for n = 1, N ≤ 6.

## 6. Credit and literature

*Opened and compared with the text, statement by statement:* Pavlov (complete); Zhou (Sections 1, 2, 8 and Remark 7.2); Cen (Section 1, Lemma 2.3 and its application); Nazarov–Reznikov–Volberg (Sections 1–6, and 9 up to Theorem 9.1); Cruz-Uribe–Reznikov–Volberg (Section 1); Treil–Volberg (Theorems 2.5, 2.6, Section 9); Lacey–Spencer (Section 1); Lerner 2022 (Sections 1–6); Rahm (complete); Rahm–Spencer (Section 1); Li (Section 1, Conjectures 5.1 and 5.2); Wu (Section 1); Lacey 2016 (abstract, Section 1); He (complete); Lacey–Sawyer–Uriarte-Tuero (Theorems 1.8, 1.11; proof of 1.8 in part); Lerner–Nazarov (2.1, 3.1, 3.2, 6.6); Lerner 2016 (Theorem 3.1); the companion paper on the Bellman function (abstract and theorems). Of Sawano–Sugano–Tanaka I read the exposition by H. Tanaka, RIMS Kôkyûroku 2041 (2017), 134–143, with the same theorem and its proof, not the journal article.

- *Pavlov:* the priority, the constant (his G is I₁/log 2), the description of his proof and the sentence that it can be adapted to growth functions are right (convexity is used only in his Section 2.1, Lemma 2.1 and (8)).
- *Zhou, Cen, Treil–Volberg, Lacey–Spencer, Lerner, Rahm, Li, Wu:* numbers, hypotheses and attributions are right, except for F1–F4. All quotations are literal.
- *Bibliography:* checked with Crossref, arXiv and DataCite; no error.
- *New search* (arXiv, DataCite, the collections of new titles of this week): no other proof of Theorem 1.5 for p ≠ 2 or of Theorem 1.6, and nothing on Rahm's conjecture for positive order.

*House style:* author line, pdfauthor and the disclosure sentence (once) are right; no names of products, companies or assistants, no e-mail address. The macros \Dini and \cT are not used.

## 7. Files (`code_audit1/`)

| File | md5 |
|---|---|
| `fixes.diff` | 3f20d4cf395db032d6914251695bb50c |
| `optional_optimality.diff` | 8223583867f74752a19bc1e5e6ec8616 |
| `optional_fractional.diff` | a5fd6319f269e591624340d4730e2374 |
| `optional_both.diff` | 138ff22f6da85e8c75279b06b90d2f65 |
| `optimality_general.py` (normalization, O1) | 73f37ec08c32546539134f9d9a649675 |
| `fractional.py` (Section 7.3, O2) | a671a123daf246b33c70354bc811f4bb |

The programs give evidence only; no proof depends on them.
