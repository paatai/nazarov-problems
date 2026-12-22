Curated by Paata Ivanisvili

# Reading of the printed Section 10.2 (pp. 25–26) of version 2.1

Text read: `main.tex` md5 6264d8a1e28c3d9368585b14a2570e45, `main.pdf` md5 33bd7378c4ddf807a91a900f10bd0b7e (30 pages, 22 December 2026).

**Who read what.**
- The deduction itself was checked before the text was printed: `targets/halasz-gap-inequality/audit_hostile_A.md`, Section 8 (VALID).
- *Reading A* (01:25–01:50 PT) is by the person who wrote the text of version 2.1. **It is not an independent reading.**
- *Reading B* is by an independent reader, who had only the paper, the two pages of Halász and the paper of Lorch and Russell. **Pending at the time of this draft.**

## Reading A: line by line

| Place | Claim | Verdict and reason |
|---|---|---|
| (10.1) | Theorem 1 of Halász: \|f(0)\| ≤ 30k²e^{6k√a} max_{[a,a+1]}\|f\|, Re λ_j ≥ 0, 0 < a ≤ 1 | Agrees with the source, p. 259 (there n for k). His proof (pp. 261–269) was not seen. |
| (10.2) | the same for g ∈ 𝓔_k, any interval J, d = dist(t,J) ≤ \|J\| | Correct. J = [α,β], t < α: f(x) = g(t+\|J\|x) has k real frequencies, a = d/\|J\| ∈ (0,1], and [a,a+1] is mapped onto J. t > β: reflect. t ∈ J: trivial, as 30k² ≥ 1. |
| Sentence on [LR] | an inequality of this form with a smaller constant in the exponent, for real frequencies | Correct: Corollary 2.1 with k₀ = 2, n₀ = 1, d = 1: 3.77(n/√a)^{1/2}e^{3.29n√a}, 0 < a ≤ 1. |
| 10.2 (i), proof | J = [0,1−δ], d ≤ δ ≤ 1−δ | Correct; this is where δ ≤ 1/2 is used. J∖E ⊂ I∖E, and J∩E has at most the point 1−δ. For t ∉ E nothing is to be proved. |
| 10.2 (ii), proof | J is the longer of [0,a], [a+δ,1]; \|J\| ≥ (1−δ)/2 ≥ δ | Correct; (1−δ)/2 ≥ δ means δ ≤ 1/3. Then d ≤ δ and d/\|J\| ≤ 2δ/(1−δ) ≤ 1. |
| "In particular" | Problem Q for intervals E, B(x) = 6√(2x/(1−x)), ε_n = log(30n²) | Correct, with x₀ = 1/3: E lies in its closure [a,a+\|E\|]; use (ii). |
| 10.3, reduction | t_* ∈ E, \|[t_*,1]\| ≥ 1/2 | Correct; t ↦ 1−t preserves 𝓔_n and the number of intervals. |
| 10.3, count | k ≤ m | Correct: components of E∩[t_*,1] and of its complement alternate, and the first one contains t_*. |
| 10.3, first case | d_i ≤ η\|G_i\| | Correct. Here \|G_i\| > 0: otherwise d_i = 0 and G_i = {t_*}, but t_* ∈ E. The text does not mention this. |
| 10.3, recursion | d₁ ≤ x, d_{i+1} ≤ (1+1/η)d_i+x, d_i ≤ x(2+1/η)^{i−1} ≤ x(3/η)^{i−1} | Correct: between G_i and G_{i+1} there is exactly one component of E; (2+1/η)^{i−1} ≥ 1 absorbs the last x. |
| 10.3, k = 0 | 1/2 ≤ x is impossible | Correct: 4x = (η/3)^m ≤ 1/12. |
| 10.3, last chain | 1/2 ≤ d_k(1+1/η)+x ≤ x(3/η)^m+x ≤ 1/4+x < 1/2 | Correct: 1+1/η ≤ 3/η, k ≤ m, 3/η ≥ 1, and x(3/η)^m = 1/4 for x > 0. |
| 10.3, "Thus" | B(x) = 6√3(4x)^{1/(2m)} | Correct: 6√η; x₀ = 12^{−m}/4. |
| Case x = 0 | not excluded in the statement | The statement is trivial (E is finite), but the proof divides by η. Problem Q has \|E\| > 0. |
| Remark 10.4 | the number of components is unbounded for a family of counterexamples | Correct, by the definition at the beginning of Section 12 (n_ν → ∞, \|E_ν\| → 0). It even tends to infinity. |

**Verdict of reading A: correct.** Optional: say that x > 0 and that |G_i| > 0 in the first case.

**The proposition does not depend on an unread proof.** For real frequencies, (10.1) with the same constants 30k² and 6 follows from Corollary 2.1 of Lorch and Russell. *Derivation.* k = 1: |f| is constant. Let k ≥ 2 and s = 0.0232. If a ≥ s/k², then 3.77(k/√a)^{1/2} ≤ 9.7k ≤ 30k². If a < s/k², apply the corollary to the interval [s/k², 1+a] ⊂ [a, 1+a], whose length is at least 1−s/4; it gives |f(0)| ≤ 16k max|f| ≤ 30k² max|f|. Their proof was read in full by the auditor and by the author of the text; it quotes an extremal polynomial from Lachance, Saff and Varga (1979), which was not looked up.

## Reading B

Pending.
