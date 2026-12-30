Curated by Paata Ivanisvili

# Hostile audit: Theorem Z and Corollary Z′ (problems N052(a), N047)

Text: `targets/riesz-random-zoom/constructor_Z.md`. The file was replaced during this audit. **Version 1** (md5 22924bcc29cc5c27db625ca58331ceb3, the one named in my task) was read completely, line by line. **Version 2** (md5 eafe6004d736f798e43418f630e24bd4, 00:40 PT) was compared with it by a diff: 17 places differ, and I checked all of them. The verdict holds for both; numbers of formulas are those of version 2. Started 30 December 2026, 00:27 PT; finished 00:45 PT. CI = `paper/reflectionless-cubic-identity/main.tex`, md5 30c2b95655c408fa0efd00ea05384e45; SF = `paper/riesz-square-function`. No blind report and no other report on this target was opened. (For context I read the statements in the audit of another target, `n047_integers_audit_hostile.md`.)

## 1. Verdict

| Claim | Verdict |
|---|---|
| **Theorem Z**, version 1 (n = 2, or n ≥ d−3, or d ≤ 11) and version 2 (all good pairs (n,d)) | **VALID**, given CI, Proposition 7.2 and Theorem 7 (paper final in this project, not refereed; I read the proofs of both and found no gap) |
| **Corollary Z′** | **VALID** |
| Lemma 3(i) of version 2: β_l > 0 for good pairs, 0 ≤ κ ≤ 2, s+κ ≤ d (R1 of version 1) | **VALID**; it also gives (F1) for good pairs |
| Remark R2 (n = 1) | VALID |
| Remark R3 | VALID WITH FIXES (one hypothesis is missing; Section 5, item 4) |
| Section 9, text for the sheets | **to be fixed**: "any integer" claims too much, and the list of open cases is not complete (Section 5, item 1) |

No fatal issue. The proof does not need a theorem on reflectionless measures of integer dimension, and its only compactness argument with a limit measure (Lemma 6) can be replaced by a direct estimate of a few lines (Section 3(e)).

## 2. Steps

| Step | What I checked | Result |
|---|---|---|
| (1.1) | homogeneity of the class, sup θ = 1 after division, ball with θ ≥ ½ | correct |
| (F1), (1.2) | CI, Prop. 7.2: d ≥ 3, s ∈ (1,d−1) not an integer, (H). Version 1: s ≤ 3 if n = 2, s ≥ d−3 if n ≥ d−3. Version 2: every use of (H) in CI, Sections 3–7, is the positivity β_l > 0 for 0 ≤ κ ≤ κ_c (Lemma 3.1 also at κ = 0), and Lemma 3(i) gives it for good pairs. Used only as finiteness for fixed s, κ | correct |
| (1.3) | separation of the pairing; D(·,z) ∈ L¹_loc(μ); D(y,z) = c(z), D(y,z) = −D(z,y) | correct |
| Lemma 1 | three regions: r^{1−s′}p^{−s−1}, p^{−s}q^{−s′}, p^{1−s′}q^{−s−1} give (t/T)^a or (t/T)^{κ/2}, both exponents positive; both braces are integrable separately; Fubini; exchange of x and y | correct |
| Lemma 2 | Taylor term, L(y), cut-off Χ; every constant is bounded for s ∈ [n,n+½] | correct |
| Lemma 3 | (i): Section 5, item 2; (ii), (iii): Section 3(d) | correct |
| Lemma 4 | averages over dilations and rotations about x; s′ < d is strict; Fatou with β_l ≥ 0 | correct |
| Lemma 5 | 1−s′+σ = a; at ≤ a log 10 < 3; h is finite by (1.2); scaling ξ = au | correct |
| Lemmas 6, 7 | N, c_0 depend only on n, d; φ̃(0) = 0; ρ ≤ μ and Q_x ≥ 0 | correct |
| Section 7 | κ = 2−4(s−n) ∈ [1,κ_c) for 0 < s−n ≤ ¼; 𝒬 < ∞ before the absorption | correct |

*Order of the constants:* ε_0 (goodness is an open condition on s) and the cut-offs W, η, E, φ_0, (φ_i,Y_i); then C (Lemma 2), c (Lemma 3(iii)), C (Lemma 5), N, c_0, c_1, C_2; then η(n,d) = min{¼, ε_0, c_1/(2C_2)}; then s; then μ; then κ. No constant depends on a later object. The constants of CI enter only through (F1), where no size is used; so their blow-up as s → n does no harm.

## 3. The decisive points (own derivation)

**(a) Identity (2.1).** K(y−x)·K′(y−z)+K(z−x)·K′(z−y) = K′(y−z)·[K(y−x)−K(z−x)]. Integrated over x with the *full* measure μ the bracket is D(y,z), which is 0 for a.e. pair. The second brace, after the symmetry in y, z, is (a/(s′−1))∭F·W(y), F = (|y−z|^{1−s′}−|x−z|^{1−s′})|y−x|^{−s−1}. F is antisymmetric in (x,y), so W(y) may be replaced by ½(W(y)−W(x)), and the two terms of F then give the same value. Result: (a/(s′−1))∫P·𝓛W dμ. All integrals converge absolutely by (F1), because (t/T)^a and (t/T)^{κ/2} are Schur kernels for a > 0.

**(b) Where s−n comes from.** a = 1−κ/2 and κ < 2(n+1−s) give a > s−n, and every value a > s−n is allowed. (F1) is the only place where s ∉ ℤ is used. For s = n it fails for planes; this is why the theorem does not contradict them.

**(c) 𝓛W is bounded uniformly as s → n.** The Taylor term gives ∫_0^1t^{2−s−1+s}dt/t, the far part ∫_1^∞t^{−1}dt/t. For L(y) I tested D(y,z) = 0 against W(z)dμ(z), ∫W dμ ≥ ½; the double integral has the kernel O(|x−z|^{1−s}) on B(0,80)² and is at most C. Here the growth s at large distances is needed. *Test:* (x·e)_+^{(s−n)/2}𝓗^{n+1} on an (n+1)-plane is a known solution of D = 0 with (F1), but its mass in B(0,R) is of order R^{n+1+(s−n)/2}. For it the far part of 𝓛W is of order 1/(s−n), and the proof breaks down exactly in Lemma 2, as it must.

**(d) β_0 near (s,κ) = (n,2).** k_0 = −2G/(a+iξ), so ξ Im k_0 = 2ξ²(Re G−aG_1)/(a²+ξ²), Im G = ξG_1. On the compact set 𝒦×[0,1] the function g = Re G−aG_1 is continuous. It is positive for ξ > 0 by CI, (3.5); at ξ = 0, a > 0 because π−Θ_0 ≥ Ξ_0 ≥ cη; at ξ = a = 0 (only at (n,2)) because g = G(0) > 0. So two small parameters do no harm.

**(e) Lower bound. Question of the coordinator: which theorem excludes or classifies the limit measure?** None is needed. In Lemma 6 the limit λ is not used as a reflectionless measure. Its radial distribution around each point of its support is ct^{σ−1}dt on (0,∞), so c = 0, since supp λ is bounded; λ would be a point mass, which the growth bound forbids. Moreover the bound holds pointwise, without a limit measure:

*For μ-a.e. x ∈ B(0,1): Q_x(ρ) ≥ c(n,d) > 0.* Proof. Take φ ∈ C_c^∞(ℝ), 0 ≤ φ ≤ 1, φ = 1 on [log ¼, log 3], φ = 0 off [log ⅛, log 6], and ψ(t) = φ(t)−φ(t−4). Let h be as in Lemma 5 with x in place of y. As |z−x| < 3 on supp ρ, h = 0 on [log 3,∞), and φ(t−4) = 0 for t < 1.9. So ∫ψdh = ∫φdh ≥ 3^{−σ}(½−4^{−s}) ≥ c. As ψ̂(0) = 0, Plancherel, the Cauchy–Schwarz inequality, Lemma 3(iii) and Lemma 4 give (∫ψdh)² ≤ C∫|ψ̂|²[(a²+ξ²)/ξ²+|ξ|^d]dξ·Q_x(ρ) ≤ C·Q_x(ρ). ∎
Hence 𝒬 ≥ ∫_{B(0,1)}Q_xdμ ≥ c/2. This replaces Lemmas 6 and 7; Lemma 3(ii) for l ≥ 1 and CI, Lemma 6.1, are then not needed, only β_l ≥ 0 and Lemma 3(iii).

**(f) Cross-check at s = n.** Lemmas 1–5 and the bound in (e) hold for s = n as well, if (F1) is *assumed* for all κ < 2. Then 𝒬 ≤ C_2a for every a ∈ (0,½] and 𝒬 ≥ c/2, a contradiction for a → 0. So, for n, d as in Theorem Z, a 1-nice reflectionless measure for the integer n with (F1) for all κ < 2 is zero (this is Theorem T of the text on N047). For n-planes (F1) fails already for κ = 0. This shows again that nothing false about planes is proved.

## 4. Quoted results and their hypotheses

| Quoted | Hypotheses | Used here |
|---|---|---|
| CI, Theorem 7(b) | bounded ρ with compact support, 0 < κ < 2, s′ < d | for ρ_{δ,ε}, κ ∈ [1,κ_c), s′ < n+2 ≤ d: fulfilled |
| CI, Theorem 7(c), (3.5) | s ≤ 3 or s′ ≥ d−3 or d ≤ 11 | also at κ = 2, s′ = d, where only the sign of Im k_l is needed: M_2 = ½, a_0 = 0; the proof holds |
| CI, Lemma 3.1 | constants depend on s | not used for sizes; only its argument for Ξ_0/η → limit > 0 |
| CI, Proposition 7.2 | d ≥ 3, s ∈ (1,d−1)∖ℤ, (H) or (s,d) good, 0 < κ < κ_c | fulfilled; qualitative. Its proof (Lemmas 4.1, 5.1, 5.2, 6.2, 7.1, Prop. 6.3) read: no gap |
| SF, Lemma 4.2 (A′(u+c)/ψ′(u) increasing), Corollary 1.3 (list of good pairs) | c ≥ 0; d ≥ 12 for the list | opened: used as stated; at integer pairs (G) is never an equality, so the strict form in the text gives the same list |
| CI, Lemma 6.1 | any λ ≠ 0, σ > 0 | correct, but superfluous (Section 3(e)) |
| Sheet N047, reduction | 1 < s < d−1; item (E) for 0 < s < d−1; limit lemma for fixed s | fulfilled for every s of Theorem Z |

## 5. Issues

**1 (to be fixed, both versions) — Section 9, text for N052.** "So the answer to (a) is yes for s slightly larger than any integer" is not proved if (n,d) is not good (d ≥ 13 and 5 ≤ n ≤ d−5, d ≥ 16 and n ∈ {4,d−4}, or (6,12)), and these n are missing in the list of open cases. Write "slightly larger than any integer n for which (n,d) is good"; full text in Section 7. The words "just to the right of every integer" in MAIN_READY.txt have the same defect.

**2 (no action) — Lemma 3(i) of version 2.** Version 1 had this only as remark R1, with a source that is not in the repository and without the pair (7,12). Version 2 contains a proof and the correct list. I derived it independently: with τ = κ/4, f = Ψ(3/2+τ)+Ψ((d+1)/2−τ)−Ψ(s/2+τ)−Ψ((d−s)/2−τ), we have f(0) > 0 by (G), and f′(τ) = [Ψ′(3/2+τ)−Ψ′(s/2+τ)]+[Ψ′((d−s)/2−τ)−Ψ′((d+1)/2−τ)] > 0 for s > 3. If s ≤ 3 or s+κ ≥ d−3, monotonicity of A is enough. The step from l = 0 to l ≥ 1 is SF, Lemma 4.2. Correct.

**3 (optional, recommended).** Replace Lemmas 6 and 7 by the pointwise bound in Section 3(e). The proof becomes shorter, and all constants except that of Lemma 3(iii) become explicit.

**4 (to be fixed, both versions, remark only) — R3.** The proof uses ∫W dμ ≥ ½ (Lemma 2). Write "if μ is reflectionless with θ_μ ≤ 1 and (1.1)", or quote CI, Lemma 2.1(a), (b), which bounds L(y) without (1.1).

**5 (cosmetic) — source of the method.** "Item 1.17b" should be named with a file of the project (Theorem T in `older_texts/n047_integers_text.md`). No step depends on it: Lemmas 1, 4 and 5 are proved in the text.

**6 (cosmetic) — (1.3).** Add: "D(·,z) ∈ L¹(μ|_B) for every ball B, by (1.2)", before "So D(·,z) is a.e. equal to a constant".

## 6. Tests (`n052_Z_audit_code/`, evidence only)

- T1: (2.1) on random point masses, triples of distinct points, first brace kept: 4 cases, error ≤ 2·10^{−16}.
- T2: Γ-factor formula against quadrature, 7 cases near κ = 2 (a from 0.04 to 0.2): 8 digits.
- T3: Im k_l > 0 (l ≤ 80) and the quotient in Lemma 3(iii) on 𝒦 for 21 pairs of version 1 and 9 more good pairs: no zero.
- T5 (version 2): f(κ) and Ξ_l for 13 good pairs, 0 ≤ κ ≤ 2, l ≤ 80, also with a gap in (G) of only 0.0008: positive; the minimum of f is the gap itself when s > 3. For (6,12) and (4,16), which are not good, Ξ_0 < 0 at κ = 0.
- T4: constant in the pointwise bound of Section 3(e), six pairs, s−n from 0.001 to 0.25: bounded as s → n.

**(1) Does the theorem answer the question?** Yes, for these s it answers Question 1.2(a) as it is asked: only μ(B(x,r)) ≤ r^s is assumed, no lower bound and no L² bound. Open are the other non-integer s in [4/3+η_d,d−1), above all s slightly smaller than an integer; and, for d ≥ 12, also s slightly larger than n if (n,d) is not good. η is not explicit.

**(2) Novelty and credit.** Two searches on 30 December 2026 found no result on (a) for 1 < s < d−1; the papers of Jaye–Nazarov, Prat–Tolsa and Jaye–Nazarov–Reguera–Tolsa call this range open. So the theorem is new as far as I can tell. Credit: the class and the pairing (Jaye–Nazarov); the form and its positivity (CI, after the paper on square functions); the integration of the centre over the full measure (Theorem T for N047). New: κ up to 2(n+1−s), so that the factor is s−n, and bounds that are uniform as s → n.

## 7. Sentences of the sheets that change (after the blind reconstruction)

**N052.**
1. New Theorem IV *after* Theorem III (other sheets quote the numbers II and III): "Let 2 ≤ n ≤ d−2 be integers, and let n ≤ 3, or n ≥ d−3, or d ≤ 11, or n ∈ {4,d−4} and d ≤ 15, or n ∈ {5,7} and d = 12. There is η = η(n,d) > 0 such that for n < s < n+η the only measure with μ(B(x,r)) ≤ r^s for all balls that is reflectionless for the s-Riesz transform is 0." (This is the list of good pairs.)
2. Header, line 42, after "that is not explicit": "The answer is also yes for s slightly larger than an integer n, 2 ≤ n ≤ d−2, for the pairs (n,d) in Theorem IV." The next sentence ("For the other non-integer s … open") stays true.
3. Lines 87, 92, 98 (ranges in which (a) is settled): add "and for n < s < n+η(n,d) (Theorem IV)". Lines 103 and 116 (maximum principle; Theorems II, III empty): add the same range.
4. Line 150, "Where the method stops": add "If the centre is integrated over the full measure μ, there is no error from the cut-off; see Theorem IV."
5. Open list, line 393: "(a) for the non-integer s ∈ [4/3+η_d,d−1) that are not covered by Theorem IV, in particular for s slightly smaller than an integer, …". Line 160 ("do not decide … any new s") concerns other facts and stays.

**N047.**
1. Header, line 41, and first Theorem, line 87: add the range n < s < n+η(n,d); "It is open for the other s ∈ [4/3+η_d,d−1)". Proof, line 95: quote Theorem IV next to Theorem I. Lines 76 and 168 (there with m in place of d): add the range.
2. Open list, lines 194, 195, 197: the same exception. Line 196 (integers) does not change through Theorem Z.
3. If the text on the integers (Theorem M with (M1)) is integrated, it already covers n ≤ s < n+η, and Corollary Z′ gives only a second proof.

N055, lines 79 and 354 ("it is not known whether there are any") need the same exception.
