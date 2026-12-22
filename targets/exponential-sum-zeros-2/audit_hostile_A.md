Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `exponential-sum-zeros-2`, problem N125)

Audited version: md5 1371f2cb0c2ed142c3adeb8998c2c3e2 (statements file `blind_statements_A.md`, md5 06b049ba13bc8d26ff05424b9a309a00). Started 22 December 2026, 04:56 PT; first complete version 05:21 PT, final version 05:41 PT.

Read: `constructor_A.md` completely (twice, the second time after my own derivation), the statements file, `MAIN_READY.txt`, the sheet N125, the scan of the page with Problem 1 in the original paper of 1992, and the literature named in Section 5. Not opened: `blind_hints_A.md`, `SKETCH.md`, `sheet_proposal_A.md`, and every reconstruction.

---

# 1. Verdict

| Claim | Verdict |
|---|---|
| Lemma 2.1 (identity h(w) = Σ F_k(w) p^{(k)}(0)) | VALID |
| Lemma 2.2 (contraction inequality, constant S of (2.3)) | VALID |
| Lemma 2.3 (Dirichlet averages) | VALID |
| Lemma 2.4 (the sum) and inequality (2.4) | VALID |
| Theorem 1: at most (n−1) + CΔr zeros in every closed disc of radius r; C = 3500 | VALID |
| Corollary 2: Problem 1 for all n, l ∈ ℕ, every δ < 1/C, open or closed discs | VALID, and it is the complete positive answer to Problem 1 |
| Corollary 3: the inequality of §4.1 of the paper of 1993 | VALID (trivial remark R1 for \|z−z_j\| = 0) |
| Corollary 4 (a), (b) | VALID |
| Remark 3.2 and Section 4 (what is sharp) | VALID |
| Hypothesis (H): at most n−1 zeros for r ≤ εn | not claimed; correctly described as stronger and open |

**Required fixes: none.** Section 7 has four optional remarks.
**Novelty: new as far as we can tell** (Section 5).
**Status that follows for the sheet: solved (positive answer).** Wording in Section 8.

The proof is short, so I looked for the usual hidden places: a quantity that depends on p, a constant that depends on n, a loss e^{cn}, a sum over N points that was bounded as a sum over n points. None of these occurs. The reason why two pages suffice is real: with Mρ = βn the N-th derivative is small compared with the first n ones by the factor β^{q+1}, and the product of the two losses is e^{O(r/β)}, not e^{O(n)}, because the circle for the frequencies has radius M = (βn/r)^{1/2} ≫ 1 and the circle for the zeros has radius ρ = (βnr)^{1/2} ≫ r.

---

# 2. The proof, line by line

Every line below was derived again independently; the numbers were recomputed.

| Step | Check |
|---|---|
| Newton formula | p(w) = L(w) + B(w)·p[z_1,…,z_N,w]; L = 0 because p vanishes at the nodes with multiplicity. So h(w) = p[z_1,…,z_N,w] for all w, also at the nodes (both sides are entire). |
| (2.2) | Hermite–Genocchi for N+1 nodes: N-th derivative, simplex of mass 1/N!. ✓ |
| Functional applied to e^{xz} | gives G_w(x) with the factor x^N. The functional commutes with ∂_x^i. p = Σ c_{μ,i} ∂_x^i e^{xz} at x = μ, i < mult μ: this is a basis of V_Q. ✓ |
| G_w ↦ F_w | (G_w−F_w)/Q entire, so all derivatives of order < mult μ agree at every root μ. ✓ And ∂_x^i x^k at x = μ equals ∂_z^k(z^i e^{μz}) at z = 0. ✓ |
| Formula for F_w | remainder modulo Q as a contour integral over \|ζ\| = M, all roots inside. Coefficient of x^k: Σ_{j=k+1}^n κ_j ζ^{j−1−k}, that is n−k terms. ✓ |
| Bound for F_k | \|κ_j\|M^j ≤ Q⁺ (Cauchy on the same circle), length 2πM, so \|F_k(w)\| ≤ (n−k) M^{−k} (Q⁺/Q⁻) max\|G_w\|. ✓ |
| Bound for G_w | \|G_w(ζ)\| ≤ M^N Φ/N!. ✓ |
| p^{(k)}(0) | ≤ k! ρ^{−k} max_{\|z\|=ρ}\|Bh\| ≤ k! ρ^{−k} B⁺ H. ✓ |
| Product | M^{N−k}ρ^{−k} = (Mρ)^{N−k} ρ^{−N}; this gives exactly (2.3). H ≤ S·H, S < 1 ⇒ H = 0 ⇒ h ≡ 0. ✓ |
| Lemma 2.3 | T with density s^N e^{−s}/N!, independent of t: T t_0,…,T t_N are N+1 independent exponential variables. Jensen in T for fixed t. Finite because b_j < N+1. ✓ |
| Lemma 2.4 | k = n−1−j: n−k = j+1, N−k = q+1+j, N! ≥ (n−1)! n^{q+1}, (n−1)!/(n−1−j)! ≥ ((n−1)/e)^j also for j = n−1, (n/(n−1))^j ≤ e. The term is ≤ eβ^{q+1}(j+1)(eβ)^j, the sum ≤ 4eβ^{q+1} if eβ ≤ ½. ✓ |
| (2.4) | Σ_{m≥2}\|u\|^m/m ≤ \|u\|²/(2(1−\|u\|)) ≤ \|u\|² for \|u\| ≤ ½. ✓ |
| Normalization | scaling: Δr is invariant. Centring at the means (both lie in the respective discs): \|μ_k\| ≤ 2, \|z_j\| ≤ 2r, and Σμ_k = 0, Σz_j = 0 over the N selected zeros. ✓ |
| Step 1, radii | M² = βn/r ≥ 16, ρ² = βnr ≥ 16r²; so M ≥ 4 ≥ 2\|μ_k\| and ρ ≥ 4r ≥ 2\|z_j\|. ✓ |
| (a) | the linear term is Re(Σμ_k/ζ) = 0; Σ\|μ_k\|²/M² ≤ 4n/M² = 4r/β = 240r; ratio e^{480r}. ✓ |
| (b) | N points: 4r²N/ρ² = 240r(1+q/n) ≤ 240r + q/4, because r/n ≤ 1/960. ✓ |
| (c) | \|b_0\| ≤ βn, \|b_j\| ≤ 2(βnr)^{1/2} ≤ βn/2, all below (N+1)/2; Σ_{j≥1}b_j = 0. log Φ ≤ β + β² + 4βr·nN/(N+1)² ≤ 0.0170 + r/15. ✓ |
| (d) | 4e/60 = 0.1812 < 0.182. ✓ |
| S | 0.182·e^{0.02} = 0.1857 < 0.19; 480+240+1 = 721; log 60 − ¼ = 3.844 > 3.8. r ≤ 1/450, q = 0: 0.19·e^{721/450} = 0.943 < 1. q = ⌈190r⌉: 3.8·190 = 722 > 721, S ≤ 0.19. ✓ |
| Step 2 | M = 4, ρ = 8r: \|u\| ≤ ½ and ≤ ¼; e^{n/2}, e^{N/16}. \|b_0\| ≤ 32r ≤ N/2, \|b_j\| ≤ 8r; log Φ ≤ ½+¼+64r²/N ≤ ¾+r. m = N−k > N/2 because N > 2n. N!/k! ≥ m!. m ↦ (32er/m)^m decreases for m ≥ 32r. (64er/N)^{N/2} ≤ e^{−3N/2}. Σ(n−k) ≤ n² ≤ e^n ≤ e^{N/2}. r ≤ N/3494. log S ≤ −0.687N + ¾ < 0 for N ≥ 2. ✓ |
| End | 1/450 < r ≤ n/960: ν ≤ n−1+190r+1 ≤ n−1+640r. r > n/960: 2n < 1920r or ν ≤ 64e⁴r = 3494.3r. ✓ |

---

# 3. The special points of the task

1. **Multiple zeros and multiple frequencies.** Covered from the start: repeated nodes in the Newton and Hermite–Genocchi formulas, p in V_Q with multiple roots. In Problem 1 the λ_k may coincide or some c_k may vanish; then p is a sum with fewer terms and the bound is only better.
2. **n = 1.** V_Q is spanned by e^{μz}, no zeros. The lemmas stay true (after centring μ_1 = 0, F_w = G_w(0) = 0 for N ≥ 1). In Step 1 the range is r ≤ 1/960; Step 2 with N ≥ 3 is formally correct.
3. **N = n+q exactly.** The proof selects N of the zeros and centres them at *their* mean; the other zeros are not used. This is legitimate because Lemma 2.2 excludes every p that vanishes at N given points.
4. **Quantifiers in Lemma 2.1.** F_w is determined by Q, z_1,…,z_N and w before p is chosen. (2.1) is linear in p. In Lemma 2.2 the maximum in Φ is over ζ and w, and S does not contain p or h. The only property of h that is used is H < ∞.
5. **Where n could enter the constant.** Only in Σ_k\|μ_k\|²/M² (n terms, but M² ~ n/r), in Σ_j\|z_j\|²/ρ² (N terms, ρ² ~ nr) and in Σ_j b_j²/(N+1)² (N terms of size nr/N²). All three are O(r). Without centring all three would also have linear terms of size (nr)^{1/2}; so the centring is necessary, and it is done correctly.
6. **Size of q.** In Step 1 q = ⌈190r⌉ ≤ ⌈0.198n⌉. This is not needed: (b), (c) and Lemma 2.4 hold for every q ≥ 0.

---

# 4. Comparison with the original text

**1992.** I read Problem 1 on the scan of the original (Zap. Nauchn. Sem. POMI 201 (1992), p. 120). The text on the sheet is exact. It asks for an absolute constant δ > 0 such that no exponential polynomial p(z) = Σ_{k=1}^n c_k e^{iλ_k z} with *complex* λ_j, |λ_j| ≤ 1, can have l+n−1 zeros in a disc of radius δl, for any l ∈ ℕ. The word "disc" is not specified as open or closed.
**Corollary 2 is this statement**, with the same quantifiers: δ depends on nothing; n and l are arbitrary; the centre is arbitrary; closed discs are allowed (so open ones too); zeros are counted with multiplicity (this is the stronger reading). The trivial function is excluded, as it must be. Nothing of Problem 1 remains open. The author's remark that the case l = 1 is unclear is covered as well (this case was known: Hayman 1973).

**1993, §4.1.** The author does not know "whether in our case one can prove the inequality |z−z_j| ≥ γ (j−(n−1))/(n−1) with some universal constant γ > 0". There |λ̃_k| ≤ n−1, z ∈ [−½, ½], and z_j are the zeros of the polynomial factor Q of p̃. Corollary 3 proves the inequality for all z ∈ ℂ and for *all* zeros of p̃. The zeros of Q are a part of them; for a part the j-th distance can only be larger. So the inequality of 1993 follows.

**1996.** Khovanskii and Yakovenko (J. Dynam. Control Systems 2 (1996), §3.4, item 1; read in the original): "It is not clear for the moment whether the Chebyshev excess indeed increases to infinity as #Λ → ∞." Corollary 4(a) answers this: in their notation s(d,Λ,U) ≤ C·diam Λ·diam U, without the factor (√#Λ + 1) of their (1.10c).

---

# 5. Literature: is (n−1) + O(Δr) known?

σ or n is the order, all frequencies have modulus ≤ Ω, discs of radius R.

| Source | Bound | Seen |
|---|---|---|
| Tijdeman 1971 (Indag. Math. 33) | 3(n−1)+4ΩR; ≤ n−1 for ΩR ≤ min(n^{−2}, 24^{−2}); (1+ε)n for ΩR ≤ n·e^{−c/ε} | statement and text |
| Waldschmidt 1974 | 2(n−1)+5ΩR | in the survey of 1977 |
| van der Poorten 1976 (Math. Slovaca 26, 299–307) | 3(n−1)+6R·max\|ω_j−ω_k\| | original |
| Hayman 1973 (Pacific J. Math. 44) | n−1 for ΩR < max(0.025, 0.15n^{−1/2}) | original |
| Voorhoeve 1976 (Math. Z. 151, 277–294) | rectangles: 2(n−1) + (sides × spreads)/2π; intervals: (n−1) + (b−a)Δ/2π | original: these are the results announced in the introduction |
| van der Poorten 1977 (Enseign. Math. 23, 19–38), survey, received 20 October 1976 | quotes the bounds above, "2(σ−1) + (4/π)ΩR" of Voorhoeve as the best one, and Voorhoeve's σ−1 for R < 1/(8Ω), σ > 4 | Section 4 and the list of references |
| Voorhoeve 1979 (report ZW 133/79) | a related class, Laplace transforms of measures on arcs of length Λ: 3n+4TΛ in discs of radius T, n a number defined by the variation of the measure, "by standard techniques (see e.g. Tijdeman)" | original |
| Khovanskii–Yakovenko 1996 | n−1 + (1/π)·ℓ(Λ)·diam U ≤ n−1 + (2/π)(√n+1)·diam Λ·diam U | original |
| Novikov–Shapiro 2016 (arXiv:1503.04026, Theorem 15) | quote the bound of 1996 as the known one, and the papers of the 1970s as the essential progress | original |
| Novikov–Yakovenko 2023 (survey, arXiv:2302.03513, §3.5.1) | describe the same Rolle-type method; no better bound | original |
| Novak 2022 (arXiv:2203.10746v1) | states (H), which would imply Problem 1; the proof is incomplete (see the sheet); no newer version, no publication found | record of today |
| Friedland 2026 (arXiv:2606.24823) | C(n+ΩR) | original |

- For frequencies on a segment, or on a curve of bounded length, the bound (n−1)+O(ΩR) was known (1996). For general complex frequencies the known bounds have a factor 2 (or 1+ε) in front of n−1, or √n in front of r.
- **Voorhoeve's thesis** (*Zeros of exponential polynomials*, Leiden 1977, 72 pp.) is not available to us. One automatic summary of a web search attributed to it, and to an alleged note in Indag. Math. 38 (1976), 46–49, a bound "n−1+CRΔ". I checked this: pages 46–49 are van der Poorten's paper on *p-adic* exponential polynomials, and no source supports the attribution. Against it: the survey of 1977 by his co-author calls 2(σ−1)+(4/π)ΩR what "one can do better"; his own report of 1979 on a related class has the coefficient 3 and refers to the thesis only for a version of Jensen's formula; Khovanskii and Yakovenko (1996), who start from his work, give his bound with 2(d−1) and call the growth of the excess unclear.
- Searches of today: arXiv (33 queries), zbMATH Open (24, with the reviews), Crossref, OpenAlex (titles of all works citing Tijdeman 1971, Voorhoeve 1976, Khovanskii–Yakovenko 1996, Hayman 1973, the translation of Nazarov 1992, and Claeys–Wielonsky 2013), Zenodo (15 queries), web (10). No bound (n−1)+O(Δr) for general frequencies, and no text on Problem 1.

**Novelty verdict: new as far as we can tell** (Theorem 1 and Corollaries 2–4). The tools are classical. I did not find the use of two radii, one for the frequencies and one for the zeros, in the sources above; they use one large circle for the zeros and Jensen's formula, or Rolle-type arguments.

---

# 6. Numerics

All programs are mine and were written from the statement (or, for the first item, from the formulas of the lemmas). None of this is used in the verdict.

1. **`code_audit_A/identity.py`** (output `identity_output.txt`). For random frequencies and zeros, simple and multiple, n = 1, 2, 3, 6, 12, 30, 60 and q = 0,…,3, 120 digits: both sides of (2.1), with p[z_1,…,z_N,w] on the left, agree up to a relative error 2·10^{−121}. The estimates for Q⁺/Q⁻, B⁺/ρ^N, Φ and the sum hold in every case. The true norm of the operator is at most 1.3·10^{−5} in all cases, far below S (S itself need not be < 1 in these tests, because q was taken smaller than 190r).
2. **`code_audit_A/extremal.py`** (output `extremal.txt`). Smallest radius r of a disc that contains n−1+q zeros of some sum of n exponentials with frequencies in the closed unit disc. Unknowns: all frequencies and all zeros; local optimization from random starts and from the example of item 4, multiple points allowed. The values are upper bounds for the true minimum. For n = 2 the exact values qπ/2 are found.

   | n | q = 1 | q = 2 | q = 3 | q = n (item 4) |
   |---|---|---|---|---|
   | 2 | 1.5708 | 3.1416 | 4.7124 | 3.1416 |
   | 3 | 1.8498 | 3.0167 | 4.2332 | 4.2332 |
   | 4 | 2.2152 | 3.3446 | 4.2332 | 5.5531 |
   | 5 | 2.5479 | 3.7382 | 4.6285 | 6.9487 |
   | 6 | 2.8817 | 4.0962 | – | 8.3788 |
   | 8 | 3.5073 | 4.7136 | – | 11.285 |
   | 10 | 4.0913 | – | – | 14.215 |

   Theorem 1 says that q/r ≤ C. The largest quotient in the table is 0.72. For q = 1 the radius grows by about 0.3 when n grows by 1; so the numbers do not contradict (H). For q ≥ 3 and n ≥ 6 only few runs converge, and no value is given.
3. **`code_audit_A/many_frequencies.py`** (output `many_frequencies.txt`). n = 3, 6, 12, 24, 40; n−1 zeros prescribed (concentrated at a point, at two or three points, on a circle, on a grid, at random; at the scales 0.12n, 0.3n, 0.6n, n), frequencies on a circle, on a grid, on a segment, near two or three points, at random. The coefficients come from linear algebra with up to several thousand bits; all other zeros in |z| ≤ R (R between 1.2n and 3n) from certified root isolation; then all discs with centre 0 or at a zero are counted. The largest value of (number of zeros − (n−1))/r is 0.763, 0.819, 0.712, 0.690, 0.500 for n = 3, 6, 12, 24, 40 (168, 119, 167, 166, 61 configurations); it always occurs for the frequencies on the circle, near the example of item 4.
4. **`code_audit_A/roots_of_unity.py`** (output `roots_of_unity.txt`). Σ_k ω^k e^{ω^k z}, ω = e^{2πi/n}: a zero of order n−1 at 0 and n zeros on each of a sequence of circles, the first one of radius 4.233, 5.553, 6.949, 8.379, 11.285, 17.153, 34.808 for n = 3, 4, 5, 6, 8, 12, 24. The excess divided by r is 0.69–0.72 at the first circle and tends to (n/π)·sin(π/n) as r → ∞ (0.975 reached for n = 12, r = 357). So C ≥ 1; no example with excess/r > 1 was found.

---

# 7. Optional remarks

R1. *Corollary 3.* Theorem 1 is stated for r > 0. If |z−z_j| = 0, then j ≤ n−1 (the order of a zero is at most n−1) and the inequality is trivial.
R2. *Section 4.* A simple example shows C ≥ 1: for the frequencies ω^k, ω = e^{2πi/n}, and nonzero coefficients the number of zeros in |z| ≤ r is (n/π)·sin(π/n)·r + O(1) as r → ∞ with n fixed (one zero per π/sin(π/n) on each of n rays; perimeter of the convex hull divided by 2π). Letting n → ∞ after r → ∞ gives C ≥ 1. In the form of Problem 1: δ ≤ 1 is necessary (the sheet has δ ≤ π/2 from n = 2).
R3. *Section 7, last paragraph.* "its results are described in the survey of van der Poorten" (about the thesis of 1977) should be replaced by "not seen". The survey was submitted in October 1976 and does not mention the thesis.
R4. *For the sheet.* Voorhoeve's bound 2(n−1)+(4/π)r (1976) belongs in the list of previous results; it is better than 3(n−1)+4r.

---

# 8. Wording accepted for the sheet

> **Solved, positive answer.** There is an absolute constant C (C = 3500 is admissible) such that for all n ≥ 1, Δ ≥ 0, r > 0 every nonzero sum p(z) = Σ_{k=1}^n c_k e^{μ_k z} with μ_k in a closed disc of radius Δ, and more generally every nonzero solution of Q(D)p = 0 where Q has degree n and all its roots in such a disc, has at most (n−1) + CΔr zeros, counted with multiplicity, in every closed disc of radius r. Consequently Problem 1 has a positive answer with every δ < 1/C, for all n and l, and the inequality |z−z_j| ≥ γ(j−(n−1))/(n−1) of the paper of 1993 holds with γ = 1/C. For bounded convex U and finite Λ the Chebyshev excess of Khovanskii and Yakovenko is at most C·diam Λ·diam U, whatever the number of frequencies is. The result is new as far as we can tell. The best value of C is not known (C ≥ 1). Not decided: whether there are at most n−1 zeros for r ≤ εn (stable non-vanishing hypothesis); this is stronger than the problem.
