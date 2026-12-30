Curated by Paata Ivanisvili

# STATUS — paper/cantor-sums-algebraic

Status: DRAFT, paper audit pending

Version 0.1, 29 December 2026, 20:23 PT. "Sums of two central Cantor sets with algebraic ratios". 26 pages, 18 references, `amsart`. Problems N189 and N190 (F. Nazarov, Y. Peres, P. Shmerkin, arXiv:0905.3850, Sections 4 and 5; Y. Peres, P. Shmerkin). Both sheets keep the header "partial". Target: `targets/cantor-sums-algebraic`.

| File | md5 |
|---|---|
| `main.tex` (1270 lines) | `1c2e47a92d2391ba98064d3d59bd438e` |
| `main.pdf` (contains a time stamp, changes with every build) | `e2a542bf63fc3888905ba1d0b41cc081` |
| `code/check_identities.py` (sanity checks only, not used in the proofs; output in `code/check_identities_output.txt`) | `ed389d78ff0326447e9fea55980971ab` |

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs outside the repository; no undefined references, no overfull boxes. No git command that writes was run.

`code/pressure.cpp` computes the sums Z_{0,n,τ} for five pairs and n ≤ 16 (output in `code/pressure_output.txt`): no growth is visible. This is an illustration only.

## Results

- **Theorem 1.1.** Let 0 < a, b < 1/2 be algebraic, d_a + d_b > 1, log b / log a irrational. There is t > 2, depending only on a and b, such that μ_a ∗ (μ_b∘S_λ^{-1}) has a density in L^t and |C_a + λC_b| > 0 (i) for every real algebraic λ ≠ 0, in particular λ = 1; (ii) for every real λ ≠ 0 if 1/a or 1/b is neither an integer nor a Pisot number nor a Salem number.
- **Theorem 1.2.** The same for the law of X + λY, X = Σω_jβ^{-j}, Y = Σω'_kγ^{-k}, under (Alg) or (NP): the Fourier transform is in L^{p_*} with p_* < 2 that depends only on β and γ.
- Remark 1.4: table of examples. Remark 11.1: what is needed from λ in the case (Alg). Remark 11.2: the exponents. Section 11: open questions.

What remains open for λ = 1: pairs in the exceptional set E × E of Shmerkin's theorem of which at least one number is transcendental.

## Sources (md5)

| File | md5 |
|---|---|
| `targets/cantor-sums-algebraic/constructor_A.md` | c0c19ad639745a671029135bc7d45270 |
| `targets/cantor-sums-algebraic/blind_statements_A.md` | 8baaf89368d349b5f068eaba7c2a1903 |
| hostile audit (`exchange/n189_audit_hostile_A.md`) | b9d4e8238352ee359be2594f384fbb40 |
| blind reconstruction (`exchange/n189_blind_reconstruction.md`) | 28e70fe05b6dae1d5d20bb0ed0396424 |
| S. Hokanson, preprint [H1], public repository shok-ing/maths-2026, commit c0dc6d1b50, folder `papers/cantor-two-bases` (unrefereed) | read completely |

The route of the paper is that of the blind reconstruction (it is shorter than the constructor's): single-digit masks, corrections defined by the minimal polynomial, deterministic initial and local bounds, transport without random environment.

## What is taken from Hokanson's preprint, and what is new

The scheme is his (integer bases, algebraic λ). The preprint is unrefereed; the paper says so and contains complete proofs of everything it uses from it. Only two theorems are quoted without proof: Matveev's bound (in the form of Ddamulira–Gómez–Luca, Theorem 2) and the interval theorem of Evertse and Ferretti (Theorem 1.2 with (1.7) and Lemma 15.3).

| Paper | [H1] | Change |
|---|---|---|
| Lemmas 2.1, 2.2 (masks) | 6.1–6.3 | single digits instead of blocks with labels; elementary inequality |
| Lemmas 2.3, 2.4 | 6.4, 6.5 | β^n not an integer |
| Lemmas 3.1, 3.2 | 3.3 | number field, product formula, Northcott; the place may be archimedean |
| Lemmas 3.3, 3.4 | — | **new**: second place under (NP); integer sequences with the recurrence of the minimal polynomial |
| Lemma 4.1 | 4.2 | **new** definition of corrections and prefixes by the minimal polynomial |
| Lemmas 5.2, 5.3, Proposition 5.4 | 4.3, 4.4, 4.5 | S-integers of Q(β,γ), all archimedean places, nonunits q_β, q_γ |
| Lemmas 6.1, 6.3, 6.4 | 5.1, 5.3, 5.4 | small changes (records) |
| Section 7 | Section 8 | deterministic; new mass bound (Lemma 7.1) |
| Section 8 | 6.6–6.8 | deterministic, shorter |
| Section 9 | Section 7 | window of stages; Lemma 9.7 new, two endings |

Credits that the hostile audit asked for: C1 (reserved digits, [H3, Lemma 7.1]) is no longer needed, because the paper uses no digit blocks; [H3] and the two papers of Cheng, Fang, Ma and Zhang are named for the device of the recurrence. C2: [H3] is named for the condition M(θ) > θ (Remark 1.3). C3: pairs with integer powers, for example (√10, 3), at every real λ are credited to [H2] (Section 1.3 and Remark 1.4). C4: all locators in [H1] are those of the PDF of commit c0dc6d1b50.

## Points that a paper auditor should attack

1. **Lemma 5.3** (Subspace Theorem). Is the exceptional set of d really independent of the pair of witnesses? The profile (n, the case, the position of x, the rounded numbers r_iv) must determine all data of Theorem EF. The case n = 2 (splitting of a term). The set S contains the places where q_β, q_γ are not units. The order C_6, C_7, then C_Υ, then C_5.
2. **Quotation of Theorem EF**: hypothesis (3.1), forms, the description of T by disjoint subsums.
3. **Proposition 5.4**: the tree, the count of expensive levels, the choice q ≈ (log M)^{1/3}.
4. **Lemma 6.4** (coding): largest failure first, test of every integer q; the reader knows the length of every field.
5. **Lemma 7.1** and the exponent in Lemma 7.3: condition (2.2).
6. **Section 9.1**: the maximum is attained; the choice of t; W ≥ W_*.
7. **Lemma 9.2 and the window** L_0: the clock values ℓ_i+1, …, ℓ_i+D_γ are taken in [i−L_0, i−1].
8. **Lemma 9.5**: the three cases with p_i ≷ K^{-12}; the mean over χ for the boundary reports.
9. **Lemma 9.7**: the two recurrent sequences, α ≠ 0 and α' ≠ 0; the constants C_12, C_13 do not depend on C_11; under (NP) nothing is used about λ; under (Alg) Lemma 3.2(a) is used in Q(β, γ, λ) with h ≥ d_0 and C_13 r ≤ a_0 h.
10. **Lemma 9.9**: number of steps ≥ c y^{13} against the range e^{Cy^4}.
11. Section 1: exact statements about the literature ([Sh], [ShS], [H1]–[H4], [CFMZ2]).

Not checked by us: the proofs of the two quoted theorems and of the results that are only mentioned in Section 1.3.
