Curated by Paata Ivanisvili

# constructor_A2 — N213, p = 4, Gauss space: dimension-free sum-of-squares certificates

Problem N213 (heat smoothing conjecture), exponent p = 4, Gauss space. 22 December 2026, 04:20–06:20 PT. This is a second, independent result of the target; `constructor_A.md` is unchanged.

**STATUS: PROVED for eight windows of degrees (computer-assisted, exact rational arithmetic, checked by a second program); the general conjecture for p = 4 in Gauss space stays open.**
What is proved: for functions f on R^m whose Hermite degrees lie in a window [d, D], the inequality E f³Lf ≥ λ E f⁴ holds in **every dimension m** with the constants λ of the table below; each λ is within 4% of the best constant of the one-variable problem on the same window, so the best constants are the same in all dimensions up to 4%.
The method gives, for each window, a finite semidefinite program that does not depend on m. A family of such certificates with λ ≥ c·d for all d and D would prove the heat smoothing conjecture for p = 4 in Gauss space in all dimensions (Section 6).

---------------------------------------------------------------------------------------------------------------------------

## 1. Claims

**Notation.** γ_m standard Gaussian measure on R^m, L = −Δ + x·∇, S_t = e^{−tL}; He_α monic Hermite polynomials, L He_α = |α|He_α. V_{[d,D]}(R^m) = real span of the He_α with d ≤ |α| ≤ D. ‖f‖_4 = (E f⁴)^{1/4}.

> **Theorem 1.** For every m ≥ 1 and every real f ∈ V_{[d,D]}(R^m), E f³Lf ≥ λ E f⁴, where (d,D) and λ are:
>
> | (d,D) | (1,3) | (1,5) | (2,4) | (2,6) | (3,5) | (3,7) | (4,6) | (5,7) |
> |---|---|---|---|---|---|---|---|---|
> | λ | 23/25 | 89/100 | 44/25 | 42/25 | 257/100 | 243/100 | 84/25 | 41/10 |
> | λ/d | 0.92 | 0.89 | 0.88 | 0.84 | 0.857 | 0.81 | 0.84 | 0.82 |
>
> Hence ‖S_tf‖_4 ≤ e^{−λt}‖f‖_4 for these f and all t ≥ 0.
>
> **Proposition 2 (sharpness).** For each window there is a polynomial g of one variable with rational coefficients in the He_n, d ≤ n ≤ D, whose ratio E g³Lg/E g⁴ is the rational number r of the list below. So the largest constant valid in all dimensions lies in [λ, r].
> (1,3): g = He_1 − (41/1000)He_3, r = 181358491957/196645919319 = 0.92226. (1,5): g = He_1 − (49/1000)He_3 + (29/10000)He_5, r = 0.89403. (2,4): g = He_2 − (6/125)He_4, r = 1063497898/602122037 = 1.76625.
> (2,6): g = He_2 − (611/10000)He_4 + (3/1250)He_6, r = 1.68924. (3,5): g = He_3 − (29/625)He_5, r = 798409945/308145739 = 2.59101. (3,7): g = He_3 − (79/1250)He_5 + (19/10000)He_7, r = 2.45594. (4,6): g = He_4 − (21/500)He_6, r = 3.42040.
> (5,7): g = He_5 − (47/1250)He_7, r = 4.26006. (Exact fractions: `code_A/ub_1d.py`.)
>
> **Theorem 3 (criterion).** Let 1 ≤ d ≤ D and λ ∈ R. Suppose that there are positive semidefinite matrices B_{ℓ,j} (indices and forms of Section 3) such that the coefficients of every orbit of pairing patterns agree (Section 3, (3.4)). Then E f³Lf ≥ λE f⁴ for all m ≥ 1 and all f ∈ V_{[d,D]}(R^m).

Not claimed: the inequality for larger windows or for all D; anything on the cube; that these λ are the best constants.

## 2. Ledger
Theorem 1: [proved], by exact certificates (files `code_A/cert_d_D.json`), verified twice in exact arithmetic (Section 4). Theorem 3: [proved], Section 3. Proposition 2: [proved], exact ratios computed by `code_A/ub_1d.py`. Section 6: [numerical] observations and an open program.

---------------------------------------------------------------------------------------------------------------------------

## 3. The criterion (proof of Theorem 3)

**3.1 Wick's formula.** For a symmetric tensor T ∈ (R^m)^{⊗n} let :⟨T,x^{⊗n}⟩: be the orthogonal projection (in L²(γ_m)) of ⟨T,x^{⊗n}⟩ onto the span of the He_α with |α| = n; every element of that span is :⟨T,x^{⊗n}⟩: for a unique symmetric T. For symmetric T_i of orders n_i (i = 1,…,4) (S. Janson, Gaussian Hilbert Spaces, Theorem 3.9)
E ∏_{i=1}^4 :⟨T_i,x^{⊗n_i}⟩: = Σ_k N(k)C_k(T_1,…,T_4),  N(k) = ∏_i n_i!/∏_{i<j}k_{ij}!,   (3.1)
where k runs over the *patterns* (nonnegative integers k_{ij} = k_{ji}, i ≠ j, with Σ_{j≠i}k_{ij} = n_i for every i) and C_k is the full contraction with k_{ij} index pairs between T_i and T_j. (N(k) is the number of complete pairings of the n_1+…+n_4 slots with k_{ij} pairs between i and j and none inside a factor.)
Let f = Σ_{n=d}^D f_n, f_n = :⟨T_n,x^{⊗n}⟩:. As Lf_n = nf_n and the expectation is symmetric in the four factors, with K(k) = Σ_{i<j}k_{ij} = ½Σ_in_i,
E f³Lf − λE f⁴ = Σ_k (K(k)/2 − λ)N(k)C_k(f),   (3.2)
the sum over all patterns with all row sums n_i in [d,D], where in C_k(f) vertex i carries T_{n_i}. All four vertices carry tensors of the same f, so C_k(f) does not change if the vertices are renumbered. Hence (3.2) = Σ_O t(O)C_O(f), O the orbits of S_4 on these patterns, t(O) = |O|(K/2 − λ)N.

**3.2 Channel forms.** Fix ℓ ≥ 2j ≥ 0. For j ≤ p ≤ ℓ − j let 𝒮_p be the set of p-subsets of {1,…,ℓ}. Let H_j be the space of functions u on 𝒮_j with Σ_{x∉Q}u(Q∪{x}) = 0 for every (j−1)-subset Q (H_0 = R), P_j the orthogonal projection onto H_j, M_p(R,S) = 1 if R ⊂ S and 0 otherwise (R ∈ 𝒮_j, S ∈ 𝒮_p), and
κ_{p,p'}(S,S') = (M_p^⊤P_jM_{p'})(S,S')/P_j(R,R); by invariance it depends only on i = |S∩S'|, and we write κ_{p,p'}(i).
*Formula for P_j.* Let h(t) = (−1)^{j−t}C(ℓ−2j+t,t)/(C(j,t)C(ℓ−j,j)), so h(j) = 1 and (j−t)h(t+1) + (ℓ−2j+1+t)h(t) = 0 for 0 ≤ t < j. For fixed R, the function R' ↦ h(|R∩R'|) is in H_j: for |Q| = j−1 with |Q∩R| = t, the j−t points x ∈ R∖Q give |(Q∪x)∩R| = t+1 and the other ℓ−2j+1+t points give t.
So the symmetric S_ℓ-invariant kernel h has range in H_j and vanishes on H_j^⊥. H_j is irreducible for ℓ ≥ 2j (it is the Specht module of shape (ℓ−j,j)); by Schur's lemma the kernel is a multiple of P_j, a positive one since its trace is |𝒮_j|h(j) > 0. Hence P_j(R,R')/P_j(R,R) = h(|R∩R'|), and
κ_{p,p'}(i) = Σ h(|R∩R'|) over R ⊂ S, R' ⊂ S', |R| = |R'| = j, |S∩S'| = i.
*The forms.* The index set 𝓘_{ℓ,j} consists of all I = (a,b,k) with d ≤ b ≤ a ≤ D, 0 ≤ k ≤ b, a + b − 2k = ℓ, p := a − k ≥ j, q := b − k ≥ j, and j even if a = b. T_I = T_a ×_k T_b denotes the contraction of k index pairs; its first p slots come from T_a, the last q from T_b, and it is symmetric in each group. For S ∈ 𝒮_p, T_I^S ∈ (R^m)^{⊗ℓ} is T_I with its first p slots placed on S and the last q on the complement.
For a symmetric matrix B = (B_{IJ}) on 𝓘_{ℓ,j} put
F_B(f) = Σ_{I,J}B_{IJ}Σ_{S∈𝒮_{p_I},S'∈𝒮_{p_J}}κ_{p_I,p_J}(|S∩S'|)⟨T_I^S,T_J^{S'}⟩.   (3.3)
*Positivity.* If B ⪰ 0, write B = Σ_rv_rv_r^⊤ and W_r = Σ_I v_r(I)Σ_S(P_jM_{p_I})(·,S)⊗T_I^S ∈ R^{𝒮_j}⊗(R^m)^{⊗ℓ}. Since P_j² = P_j = P_j^⊤, Σ_r‖W_r‖² = P_j(R,R)·F_B(f). So F_B(f) ≥ 0 for every m and f.
*Patterns.* Let I = (a,b,k), J = (c,e,k'), p = a−k, q = b−k, p' = c−k'. ⟨T_I^S,T_J^{S'}⟩ is a full contraction of T_a, T_b, T_c, T_e (vertices 1, 2, 3, 4): a slot in S∩S' joins 1 and 3, a slot in S∖S' joins 1 and 4, a slot in S'∖S joins 2 and 3, the others join 2 and 4. With i = |S∩S'| it equals C_{k(i)}(f) for the pattern
k_12 = k, k_34 = k', k_13 = i, k_14 = p − i, k_23 = p' − i, k_24 = q − p' + i,
and there are ℓ!/(i!(p−i)!(p'−i)!(q−p'+i)!) pairs (S,S') with |S∩S'| = i. Hence F_B(f) = Σ_{I,J}B_{IJ}Σ_iκ_{p,p'}(i)·(ℓ!/(i!(p−i)!(p'−i)!(q−p'+i)!))·C_{k(i)}(f), a linear combination of the C_O(f), with coefficients β_O(B) that are linear in B. All these patterns have row sums in [d,D].

**3.3 The criterion.** If B_{ℓ,j} ⪰ 0 for all (ℓ,j) and
Σ_{ℓ,j}β_O(B_{ℓ,j}) = t(O) for every orbit O of patterns with row sums in [d,D],   (3.4)
then by (3.2) and (3.3), E f³Lf − λE f⁴ = Σ_{ℓ,j}F_{B_{ℓ,j}}(f) ≥ 0 for every m and f. This is Theorem 3. The equations (3.4) do not involve m. ∎

## 4. The certificates (proof of Theorem 1)
For each window, `code_A/sos_exact.py` solves the semidefinite program numerically for the given λ (maximizing the smallest eigenvalue), rounds the B_{ℓ,j} to rational numbers, corrects them by the least-norm solution of (3.4), computed with exact rational arithmetic, and then verifies exactly that (3.4) holds and that every B_{ℓ,j} is positive definite (elimination, all pivots > 0). The rational matrices are stored in `code_A/cert_d_D.json`.
The second program `code_A/check_cert.py` shares no code with the first. It reads only these files and checks in exact arithmetic (a) the index sets and the symmetry of B, (b) the formula for h against the definition of H_j and the dimension of H_j (ℓ ≤ 9), and the counting formula for κ against enumeration (ℓ ≤ 9), (c) all equations (3.4), (d) positive definiteness.
Output for all eight files: "kernel formulas True; … orbit equations True; no other orbits True; … matrices positive definite True". The numbers of orbit equations are 18, 108, 30, 176, 44, 256, 62, 81, those of matrices 13, 31, 21, 43, 31, 57, 43, 57 (in the order of the table).
*Floating point check of the representation* (`code_A/verify_cert.py`): for random f in dimensions 2 and 3 the two sides E f³Lf − λE f⁴ (quadrature) and Σ F_{B_{ℓ,j}}(f) (computed from the tensors, with P_j from a singular value decomposition) agree to relative accuracy 10^{−13} for six of the files; the two largest were not run in this test.

*Semigroup form.* For f ∈ V_{[d,D]}(R^m), f_t = S_tf is in the same space and d/dt E f_t⁴ = −4E f_t³Lf_t ≤ −4λE f_t⁴; so ‖S_tf‖_4 ≤ e^{−λt}‖f‖_4. ∎

## 5. Proof of Proposition 2
E g³Lg and E g⁴ are computed exactly from E x^{2j} = (2j−1)!!. For (1,3): g = x − (41/1000)(x³ − 3x). The program `ub_1d.py` prints the ratios. For any window, any one-variable g ∈ V_{[d,D]}(R) also lies in V_{[d,D]}(R^m) (as a function of x_1), so the best constant is at most r for every m. ∎

## 6. What this suggests (numerical, not proved)
1. *The bounds are nearly sharp in every window tested.* Largest λ found by the semidefinite program, compared with the one-variable infimum: (1,3) 0.9209/0.9223, (1,5) 0.8926/0.8940, (1,7) 0.8678/0.8748, (2,4) 1.7641/1.7662, (2,6) 1.6862/1.6892, (3,5) 2.5738/2.5910, (3,7) 2.4333/2.4558, (4,6) 3.3674/3.4204, (5,7) 4.125/4.260.
2. *The non-symmetric channels are essential.* With j = 0 only (squares of symmetrized contractions) the largest λ/d is 0.784, 0.718, 0.624, 0.534 for the windows (1,3), (2,4), (3,5), (4,6): it decreases with d.
3. *The remaining question.* For p = 4, Gauss space, all dimensions: is there a constant c > 0 such that the program of Theorem 3 is feasible with λ = cd for all 1 ≤ d ≤ D? By Theorem 3 (and density of polynomials) this implies E f³Lf ≥ cdE f⁴ for all tail functions in Gauss space in every dimension, i.e. the heat smoothing conjecture for p = 4 there.
   In the limit d → ∞ the program becomes a problem on kernels in the variables k_{ij}/d.
4. In the plane, a sum of squares with all channels (including those with traces of the T_n) reaches the one-variable value for (1,3) and (2,4) (`sos_pairing.py`); so the small gap in item 1 may come from channels with traces.

## 7. Bearing on the question
N213 asks for a constant for all d and all D. Theorem 1 settles finite windows only (for a fixed window some constant is known, e.g. by the results on narrow spectra, but not with λ/d ≥ 0.8 in all dimensions as far as we know). It supports the conjecture for p = 4 in Gauss space and gives a concrete way to prove it. The cube case is not addressed.

## 8. Literature
As in `constructor_A.md`. Sum-of-squares certificates with representation theory of the symmetric group (Hahn polynomials, association schemes) are standard tools; their use for the heat smoothing problem is new as far as we can tell. Verdict: Theorems 1 and 3 NEW AS FAR AS WE CAN TELL.

## 9. Steps an auditor should attack hardest
1. (3.1): the number of pairings, and that only pairs between different factors occur (Wick ordering).
2. Section 3.2: positivity uses only P_j² = P_j; the pattern bookkeeping (which slots join which vertices), and the count of pairs (S,S').
3. (3.4) is compared orbit by orbit: this is allowed because all four vertices carry tensors of the same function f.
4. The exact verification: run `python3 code_A/check_cert.py code_A/cert_*.json` (about one minute in total).

## 10. Proposed sheet text (LaTeX, for "Our progress" of N213)
```latex
\item[(x)] \emph{Gauss space, $p=4$: finite windows of degrees, all dimensions.} Let $L=-\Delta+x\cdot\nabla$. For every $m$ and every real $f$ on $\R^m$ whose Hermite expansion has only degrees between $d$ and $D$ one has $\E f^3Lf\ge\lambda\,\E f^4$, and hence $\|e^{-tL}f\|_4\le e^{-\lambda t}\|f\|_4$, with $\lambda=\frac{23}{25},\frac{89}{100},\frac{44}{25},\frac{42}{25},\frac{257}{100},\frac{243}{100},\frac{84}{25},\frac{41}{10}$ for $(d,D)=(1,3),(1,5),(2,4),(2,6),(3,5),(3,7),(4,6),(5,7)$. The proof writes $\E f^3Lf-\lambda\,\E f^4$ as a sum of squares of contractions of the coefficient tensors of $f$ (projected to two-row Young shapes); the matching conditions do not involve $m$, and the positive definite matrices have rational entries and were verified in exact arithmetic by two independent programs. The constants are within $4\%$ of the best ones for one variable. If such certificates exist for all $d\le D$ with $\lambda\ge cd$, $c>0$, then the conjecture for $p=4$ is true in Gauss space in every dimension.
```

---------------------------------------------------------------------------------------------------------------------------

## Errata after the audit (22 December 2026)

The text above is unchanged (md5 1347ed0afe1c5d90ca412a5f5a781bc3). No proof is affected. Sources: `audit_hostile_A2.md` (F1–F3), `blind_reconstruction_A2.md`; summary in `AUDIT.md`.

- **E1 (= F1; Section 6, item 1).** Five of the values "largest λ found by the semidefinite program" are too small. The program has the maxima 0.8732, 1.6878, 2.4443, 3.3689, 4.1581 for (1,7), (2,6), (3,7), (4,6), (5,7).
- **E2 (= F2; status paragraph, Section 10).** The best constants are **not the same in all dimensions**. For (4,6) the best constant is larger than 3.41 for m = 1 and at most 3.4034 for m = 2 (exact example, `constructor_A.md`, errata E1). "Up to 4%" is right for the eight windows. For windows (d, d+2) with larger d this method loses more against one variable (about 6% at d = 10, floating point).
- **E3 (= F3; Sections 7, 10).** Nothing follows for tails without an upper bound for the degree, and nothing for the cube.
- **E4 (Section 1).** Larger constants with exact certificates are in `code_blind_A2/`: 0.9205, 0.892, 1.7635, 1.687, 2.573, 2.443, 3.368, 4.157.
- **E5 (Section 10).** On the sheet the result is item (viii)(b), (c), with another wording.
