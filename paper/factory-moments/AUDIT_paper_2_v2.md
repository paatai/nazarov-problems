Curated by Paata Ivanisvili

# Paper audit 2 of `paper/factory-moments`, version 2 (problem N186)

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 8.

- Audited file: `main.tex`, md5 `d5a2bc6d09c96952235fed7fdb9b2325`, 890 lines, 21 pages (`main.pdf` md5 `d3e46b59a597ba0cd254d6058dc5ecec`). The md5 of `main.tex` was the same at the start (23:30 PT, 21 December 2026) and at the end (00:29 PT, 22 December 2026).
- All fixes: `code_audit2_v2/fixes.diff`, md5 `b0edb18034913ccd962c9789661bc785`. Tested with `patch -p1` on a fresh copy; the result compiles without warnings, 21 pages.
- Not needed for acceptance: `code_audit2_v2/optional.diff`, md5 `9af3c1b1edcfeb3975d06868b390ddf4`, to be applied after `fixes.diff` (25 pages, no warnings). It contains a new theorem (a sufficient local condition for (U) and for (P)) and answers the one smaller question that the paper leaves open (the cost of a bump). The proofs are complete, but they have had only one check, mine. See Section 6.

## 1. What did not change

I compared the file with version 1 (md5 `9ea6c89d47e929bfbb3892bbfb89e915`) by section and by theorem environment. Sections 2, 4 and 6, the statements of Theorems A and B, Proposition C and Corollary C1, Propositions 7.1 and 7.2, and all their proofs are identical. In Section 3 only Remark 3.3 changed; in Section 5 only Remark 5.4 changed and Proposition 5.5 was added. This agrees with `REVISIONS.md`. The rest of this report is about the new and the changed text.

A fresh compilation (four runs) gives 21 pages, no warnings, no undefined references, no overfull or underfull boxes, and the same text as `main.pdf`. Author line, PDF author, the single unnumbered Acknowledgments subsection and its sentence are as required. The quotation from [HNP] is verbatim (checked again in arXiv:0808.1936v3).

## 2. New and changed statements

| Statement | Checks before | Result |
|---|---|---|
| Proposition 5.5 (cusp, one point) | general form twice, this text not | **Proof complete and correct.** Derived again; tested |
| Corollary C1 with (P) in place of (U), after 5.5 | not checked | **Correct**: f_1 satisfies (U), hence (P); f_0 fails (P) by 5.5 |
| Proposition 7.3 ((U) does not imply (L), α ≥ 1) | writer only | **Proof complete and correct.** Derived again; tested |
| Theorem 7.4 ((L) does not imply (U)) | proof in [Lon] read three times | **Exact quotation** of [Lon, Theorem 2.5]; the sketch agrees with the proof there. I checked that proof line by line (Lemma 2.6 and the tree argument): complete and correct |
| (1.6) and its proof in parentheses | writer | **Complete and correct** (common uniform variables and Wald's identity); it is Simons' (1.4) for coins |
| Remark 3.3, new sentences | writer | **Correct**; [Lon, Proposition 2.3] checked |
| Remark 5.4, new sentences | writer | **Correct**; [Lon, Theorem 2.1] checked, including the description of its proof |
| Remark 7.5 | writer | **Correct**: the sum in (L) for the step function is of order \|p−p_0\|^{−2} (α = 1, q ≥ 2), and (log L)^α is at most a power of an iterated logarithm of 1/w, because 1/w ≥ L^{L+1} |
| Section 7.1, new paragraph | writer | **Correct**; the display is [Lon, Theorem 2.1] |
| Section 7.4 | writer | **Correct**, not complete; see fix 6 |

### Proposition 5.5, the points checked
- (5.1): x_v^k(1−x_v)^{m−k} = 2^{−m}e^{(k−m/2)v}cosh(v/2)^{−m}, so the sum at ±v is 2^{1−m}cosh(v/2)^{−m}Σc_k cosh((k−m/2)v) ≥ 2e^{−mv²/8}q(1/2).
- The left side after summation is at most 2−f_0(x_v)−f_0(x_{−v}) also when N = ∞ has positive probability, since P(output 0) ≤ 1−f_0. So the proposition holds without the assumption N < ∞.
- (1/2)tanh(1/2) = 0.2310… > 1/5, and x_{±v} ∈ [0.268, 0.732] for v ≤ 1.
- The two sums over j are geometric; the first needs α > 0, the second α < 1. The factor 2^{jα} cancels exactly in the main term, which gives (J+1).

### Proposition 7.3, the points checked
- P_p(T > d+n) ≤ p^d(1−p)^n(n+1)^{−β}; d+n+1 ≤ (d+1)(n+1); (n+1)^{d−1} ≤ (d−1)!·C(n+d−1,d−1). For p = 0 the algorithm stops after one toss.
- Transfer to the model with one fair toss per round: the conditional probabilities given the number of heads do not depend on p, the polynomials satisfy (i), (iii), (iv) (not (ii')), and this is what Proposition 2.5(a) needs.
- The constant: weight ≥ 2^{−(2q+2)} on [0,1/n], and the factor 1/4 of g, give 2^{−(2q+4)}.
- Scaling limit: G_n → F pointwise with the majorant e·u^{−β}e^{−tu}; F(4t) = 4^αF(t); a polynomial F would be c_0t^d with α = d, and then 1_U = c_0 almost everywhere. A limit of polynomials of degree at most q at q+1 points is again such a polynomial. So even liminf η_n > 0 along n = 4^ℓ.
- The claim holds for every q ≥ 1, as stated.

### Quotations of [Lon] (version 1 of the preprint, still the only version)
Theorems 1.1, 2.1, 2.2, 2.5, Propositions 1.2, 2.3, 2.4, 2.8 and Sections 2.4, 2.5 are quoted accurately. I read all these proofs and found no gap. (D1) of version 1 was for every M ≥ 1 and (D2) used only the gaps at degrees m ≥ n, so "as stated there, both are false" is right. I also checked Proposition 2.7 (not checked by the writer) and the part of Proposition 2.4 for α ≥ 1; both proofs are correct, and fix 6 uses them.

## 3. Older works

| Work | Statement in the paper | Result |
|---|---|---|
| Hoeffding 1960, through Simons 1967, (1.4) | (1.6) | correct; with one toss per round 1−∫min(f_0,f_1,f_2) = p_2−p_1 |
| Abraham 1969, in Berk 1975, Proposition 1 | f differentiable where E_pN < ∞ | correct; it applies to the pairs of tosses |
| Farrell 1964, Theorem 1 | three claims on \|p−p_0\|²E_pN | correct; P_{p_0}(N=∞) ≥ 1−α−β ≥ 1/2, so "→ ∞" and "positive upper limit" follow |
| Robbins–Siegmund 1974, Section 5 | "gave a simpler proof" | they sketch it, for normal observations; fix 2 |
| Le Cam 1955, Theorem 2, Lemmas 3, 4 | compactness and minimax, dual description | correct |
| [An], [TT] | content and dates | correct; the wording is careful enough |
| Bhandari–Bose 1990 | not mentioned | a wrong statement about exactly the question of the paper; it should be mentioned, fix 1 |

"None of the theorems of this paper is contained in these works" is correct.

## 4. Is what the paper calls open really open?

| Question in the paper | Result |
|---|---|
| Characterization of (U) or (P) by the smoothness of f (abstract, Sections 1 and 7.4) | **Open as far as I can find.** [Lon, Theorem 1.1] is a dual description by finitely many values of f, not a smoothness condition, and it says so itself. No later posting treats moments: preprint servers, public archives and web search up to 22 December 2026; the other December preprints on Bernoulli factories on the same server treat other questions |
| Exact cost of a bump (Remark 7.5) | **Can be answered**, see Section 6: the order is ε(w/δ)^{2α}(log log(δ/w))^α |
| The cusp for α ≥ 1, Corollary C1 for α ≥ 1, (P) for the cusp, the converse in Remark 3.3 | no longer called open; correctly attributed to [Lon] |

The online notes [Oc] still list the general question as open in their current version (16 December 2026), now with a reference to the first version of this paper; fix 3.

## 5. Numerical tests

One process, `nice -n 10`. Scripts and outputs are in `code_audit2_v2/`.

- `check_prop55.py`. (5.1) for 300 random polynomials in exact arithmetic; the two inequalities of the proof for 400 random stopping rules in exact arithmetic (no violation, the ratio comes up to 1.0000); a linear program for the least E_{1/2}min(N,n)^α over all algorithms compatible with the target on a grid of [1/8,7/8]. For the cusp the minimum grows by a constant at each doubling of n, as the proposition predicts: 1.243, 1.314, 1.385, 1.455 for n = 8, 16, 32, 64 and α = 1/2. For a smooth target it stays at 1.048.
- `check_prop73.py`. Law of T and output probability in exact arithmetic for α = 1, 2, 3; sup_pE_pT^α against the bound for seven values of α (equality for α = 1); n^αe_n(f;0) for n = 4^2, …, 4^6, α = 1, 1.5, 2, 2.7 and two values of q each: it converges to a positive limit, for example 3.73·10^{−5} for α = 1, q = 2, and the lower bound 2^{−(2q+4)}η_n holds.

## 6. Optional: a sufficient local condition, and the cost of a bump

`optional.diff` adds a subsection of about three pages and adapts the abstract, the introduction, Remark 7.5 and Section 7.4. Let d(p,y) = |arcsin√p − arcsin√y|, let e_n^κ(f;p) be the supremum over y of e_n(f;y)(1+√n d(p,y))^{−κ}, and let S_κ(f;p) = Σ_ℓ2^{ℓα}e^κ_{2^ℓ}(f;p).

- **Theorem 7.6(a).** If κ < 2α and S_κ(f;p) is finite for some p, then f has a factory with E_pN^α ≤ C(1+S_κ(f;p)) for all p. So a bounded S_κ gives (U), and a finite S_κ gives (P). This contains (B) ⇒ (U) and Theorem B(a), the latter for all ε ≤ 1/4. For the cusp it gives a factory with E_pN^α ≤ C(1+log(1/|p−1/2|)) for all p ≠ 1/2, while E_{1/2}N^α = ∞ for every factory.
- **Theorem 7.6(b).** If κ > 2α, then S_κ(f;p) is at most a constant times the sum in (L) at p. So the condition is then equivalent to (L), which is not sufficient (Theorem 7.4) and, for α < 1, necessary. The critical exponent is κ = 2α.
- **Proposition 7.9.** A sum of bumps of widths w_j, heights a_j and centres ξ_j has a factory with E_pN^α ≤ C(1+Σ_ja_jw_j^{−2α}Ω(|p−ξ_j|/w_j)), where Ω(s) = (1+s)^{−2α}(1+log(1+log(1+s)))^α. In Lemma 4.1 the cost of a bump is (w/δ)^α. **Remark 7.10:** by the proof of [Lon, Theorem 2.5], Ω cannot be replaced by a weight with a factor o((log log s)^α).

Idea of the proofs: the barrier at degree n is a sum over m ≥ n of (m/n)^σ times the local errors at scale m, spread out to the width n^{−1/2}. A small σ > 0 is enough for consistency. For one bump, profiles of width (log i)^{1/2}n^{−1/2}, i octaves above the scale of the bump, are consistent with bounded heights.

Tests: `check_optional.py` (the tail bound of Lemma 7.7, the two barrier inequalities, (7.4), the sum in the proof of 7.9, and the complete one-bump sandwich with practical constants) and `check_optional_e2e.py` (the sandwiches of Theorem 7.6(a) for q = 1 and two functions). No violation.

**What a second reader should check first:** the barrier inequality (7.3), the choice of σ in the last display of the proof of 7.6(a), the profile inequality (7.5), the transition degree 2n = N_b, and Remark 7.10, which relies on the proof in [Lon].

## 7. Issues, with exact old and new text

All are MINOR. Every old text occurs exactly once in `main.tex`.

**1.** Section 1, "Sequential tests": a missing older work. Bhandari and Bose (1990, Theorem 2 and Remark (3)) state that E_pN^k < ∞ for all p implies f ∈ C^k. This is a claim about condition (P), and it contradicts [Lon, Proposition 1.2], which Section 7.1 quotes. A reader who knows the 1990 paper needs a word about it. I read the paper (a scan). The later correction (Sankhyā Ser. A 55, 1993) was not accessible; I could not confirm its page number, so it is not given. In the counterexample of [Lon] the auxiliary randomness can be removed for p ∈ (0,1), by Section 1.1 there.

Old:
```latex
So, for $\alpha\ge1$, \Pcond{} implies that $f$ is differentiable in $(0,1)$.
```
New:
```latex
So, for $\alpha\ge1$, \Pcond{} implies that $f$ is differentiable in $(0,1)$.
\item Bhandari and Bose \cite[Theorem~2 and Remark~(3)]{BB} state that, for an integer $k\ge1$, $f\in C^k(0,1)$ if $\E_pN^k<\infty$ for all $p\in(0,1)$. Their proof applies Dini's theorem to monotone limits whose continuity is not known, and the statement is not correct: there is a function that is not H\"older continuous of any order and has a factory with $\E_pN^k<\infty$ for all $k$ and all $p$ \cite[Proposition~1.2]{Lon}. The authors published a correction, which we have not seen. With tails of the moments that decrease uniformly the statement holds \cite[Proposition~22]{NP}.
```

Old:
```latex
\bibitem[Be]{Be}
```
New:
```latex
\bibitem[BB]{BB}
S.~K.~Bhandari and A.~Bose, \emph{Existence of unbiased estimates in sequential binomial experiments}, Sankhy\=a Ser.~A \textbf{52} (1990), no.~1, 127--130; correction in \textbf{55} (1993).

\bibitem[Be]{Be}
```

**2.** Section 1, "Sequential tests". Robbins and Siegmund announce a sketch, and they write it for normal observations, with a remark on exponential families.

Old:
```latex
Robbins and Siegmund \cite[Section~5]{RS} gave a simpler proof.
```
New:
```latex
Robbins and Siegmund \cite[Section~5]{RS} sketched a simpler proof for normal observations.
```

**3.** Section 1, "Novelty", and [Oc]. The notes have a newer version, which refers to this paper. The entry had no address.

Old:
```latex
The online notes \cite{Oc} (version of 5 December 2026) list the following as open:
```
New:
```latex
The online notes \cite{Oc} (version of 16 December 2026) list the following as open, with a reference to \cite{An} and to the first version of this paper:
```

Old:
```latex
\emph{Open questions on the Bernoulli factory problem}, online notes, version of 5 December 2026.
```
New:
```latex
\emph{Open questions on the Bernoulli factory problem}, online notes, version of 16 December 2026, \url{https://peteroupc.github.io/bernreq.html}.
```

**4.** Section 1, "Novelty". As written the claim is too strong: works on special functions, which cite [NP], bound E_pN (for example Huber, arXiv:1308.1562, for f(p) = Cp).

Old:
```latex
none contains results on finite moments of $N$ beyond \cite[Propositions~22 and~23]{NP},
```
New:
```latex
none contains results on finite moments of $N$ for general classes of functions beyond \cite[Propositions~22 and~23]{NP},
```

**5.** Reference [An]. The repository contains many manuscripts; name the folder.

Old:
```latex
not refereed, 25~November 2026, \url{https://github.com/LUOLINGc325/EDGE-Public}.
```
New:
```latex
not refereed, 25~November 2026, folder \url{papers/nonadaptive-bernoulli-moment-characterization} of \url{https://github.com/LUOLINGc325/EDGE-Public}.
```

**6.** Section 7.4. Two facts from [Lon] belong here. (L) fails to be necessary only near the endpoints: the part of the sum with 2^ℓp(1−p) ≥ 1 stays bounded for every α > 0 (Proposition 2.4). And (L) does not imply (P) either (Proposition 2.7). I checked both proofs; Proposition 2.7 had not been checked before.

Old:
```latex
and for $\alpha\ge1$ \Lcond{} is not necessary at the endpoints of $[0,1]$.
```
New:
```latex
and for $\alpha\ge1$ \Lcond{} is not necessary at the endpoints of $[0,1]$. Away from the endpoints \Lcond{} is necessary for every $\alpha>0$: if $f$ satisfies \Ucond, then the sums in \Lcond{} over the $\ell$ with $2^\ell p(1-p)\ge1$ are bounded uniformly in $p$ \cite[Proposition~2.4]{Lon}. Moreover, \Lcond{} does not imply \Pcond{} \cite[Proposition~2.7]{Lon}.
```

**7.** Section 7.3. "What we know about (U)" is no longer true after Theorem 7.4 and Proposition 7.3; the sentence means the results of Sections 3–5.

Old:
```latex
This agrees with what we know about \Ucond, and in the first version of this paper we conjectured
```
New:
```latex
This agrees with the results of Sections~\ref{sec:A}--\ref{sec:C} on \Ucond, and in the first version of this paper we conjectured
```

**8.** Subject classification: the new comparison with sequential tests justifies 62L10.

Old:
```latex
Secondary 41A25, 65C10, 68W20}
```
New:
```latex
Secondary 41A25, 62L10, 65C10, 68W20}
```

## 8. Reading of the whole text

I read the whole paper once for consistency after checking the parts above. The statements of the abstract, the introduction, "Scope", "Novelty" and Section 7 agree with each other and with the theorems. No claim goes beyond what is proved or quoted. The results of [Lon] are attributed at every place where they are used, and the preprint is called unrefereed. I found no contradiction and no leftover of the withdrawn conjecture.

## 9. Files in `code_audit2_v2/`

- `fixes.diff`: the eight fixes. `optional.diff`: the optional additions, to be applied after `fixes.diff`.
- `check_prop55.py`, `check_prop73.py` with `.out` files (Section 5).
- `check_optional.py`, `check_optional_e2e.py` with `.out` files (Section 6). `check_prop55.py` needs the option `--lp`, `check_optional.py` the option `--bump`, for the complete output.
