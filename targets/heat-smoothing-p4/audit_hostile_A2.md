Curated by Paata Ivanisvili

# Hostile audit A2: `constructor_A2.md` (N213, p = 4, Gauss space: sums of squares for eight windows of degrees)

Audited file: `constructor_A2.md`, md5 1347ed0afe1c5d90ca412a5f5a781bc3, and the eight files `code_A/cert_d_D.json` (md5 in Section 7). Audit: 22 December 2026, 06:30–06:47 PT. My programs are independent: `code_A/check_cert.py` and `sos_exact.py` were not opened; of `verify_cert.py` and `sos_all_dim.py` I saw only the first 40 and 30 lines (header comments and set-up); none of them was used. No `blind_reconstruction` file on A2 was opened.

## 1. Verdict

| Claim | Verdict |
|---|---|
| **Theorem 3** (criterion: positive semidefinite B_{ℓ,j} + one equation for each orbit ⟹ E f³Lf ≥ λE f⁴ in every dimension) | **VALID** |
| **Theorem 1** (eight windows, all dimensions) with ‖S_tf‖_4 ≤ e^{−λt}‖f‖_4 | **VALID**; all eight certificates recomputed in exact rational arithmetic with own code |
| **Proposition 2** (one-variable upper bounds) | **VALID**; all eight fractions recomputed |
| "the best constants are the same in all dimensions up to 4%" | **VALID**: λ/r ≥ 0.9624. But they are **not** the same: Section 4 |
| Section 6, item 1, "largest λ found" | five of the nine values are not the maxima of the program (fix F1) |
| Proposed sheet text (x) | **VALID WITH FIXES** F1–F3 (wording) |

No gap in a proof. The result says nothing on the cube, and it does not settle any case of the question of the source.

## 2. Is the reduction complete in every dimension?

Yes. I checked each step.

1. *(3.1).* A pairing with k_ij pairs between the factors i and j can be chosen in ∏_i(n_i!/∏_jk_ij!)·∏_{i<j}k_ij! = ∏n_i!/∏_{i<j}k_ij! ways. Wick ordering removes the pairs inside one factor. Test: E f³Lf − λE f⁴ for random f on R² and R³ by quadrature and by (3.2) agree to 10^{−15} (`check_rest.py`).
2. *(3.2).* Symmetrization over the four factors gives the weight ¼Σn_i = K/2.
3. *One equation for each orbit.* C_k(f) does not change if the vertices are renumbered, because all vertices carry tensors of the same f. So it is enough to compare the coefficients orbit by orbit. The C_O(f) need not be independent (they are not if m is small); equality of the coefficients is sufficient.
4. *Positivity.* It needs only that the kernel h(|R∩R′|) on the j-subsets is positive semidefinite. The constructor uses Schur's lemma. I avoid it: for every pair (ℓ,j) that occurs (ℓ ≤ 14, j ≤ 7) I verified H² = μH with μ > 0 by exact counting in the association scheme; H is symmetric, so H/μ is an orthogonal projection.
5. *Slots and patterns.* With i = |S∩S′| the numbers of common indices are k_13 = i, k_14 = p−i, k_23 = p′−i, k_24 = q−p′+i. The row sums are a, b, c, e. The number of pairs (S,S′) is the multinomial coefficient given in the text.
6. *The dimension.* m occurs neither in the equations nor in the matrices. So one certificate covers all m, also m = ∞.

## 3. The certificates

`code_audit_A2/check_own.py` uses only `fractions.Fraction`. It reads the eight files and checks the index sets, the symmetry of B, the kernels (item 4 above), all orbit equations, and positive definiteness (elimination, all pivots positive). It computes the right sides from (3.2) by its own enumeration of the patterns. The counting formula for κ was compared with enumeration for ℓ ≤ 7.

| window | (1,3) | (1,5) | (2,4) | (2,6) | (3,5) | (3,7) | (4,6) | (5,7) |
|---|---|---|---|---|---|---|---|---|
| λ | 23/25 | 89/100 | 44/25 | 42/25 | 257/100 | 243/100 | 84/25 | 41/10 |
| matrices, orbits | 13, 18 | 31, 108 | 21, 30 | 43, 176 | 31, 44 | 57, 256 | 43, 62 | 57, 81 |
| result | exact | exact | exact | exact | exact | exact | exact | exact |
| λ/r (Prop. 2) | 0.9976 | 0.9955 | 0.9965 | 0.9945 | 0.9919 | 0.9894 | 0.9823 | 0.9624 |

Running time: seven seconds.

## 4. Relation to the failure of (1D_4), and the uniform statement

Let c_m(d,D) be the best constant in E f³Lf ≥ cE f⁴ for functions on R^m with degrees in [d,D].

*What audit A, Section 2, says for these windows.* c_m can be smaller than c_1:

| window | one variable | best value found in higher dimension | certificate |
|---|---|---|---|
| (3,5) | 2.59101 | 2.58914 (m = 2, 3) | 2.57 |
| (4,6) | 3.42039 | 3.40334 (m = 2), 3.39460 (m = 3), 3.39392 (m = 4) | 3.36 |
| (5,7) | 4.26006 | 4.24781 (m = 2), 4.23810 (m = 3) | 4.10 |
| (1,3), (1,5), (2,4), (2,6), (3,7) | 0.92226, 0.89402, 1.76625, 1.68920, 2.45583 | the same for m = 2, 3 | 0.92, 0.89, 1.76, 1.68, 2.43 |

(local minimization, `upper_nd.py`; for (4,6) and m = 2 the strict inequality is proved in audit A.) There is no contradiction: every certificate lies below every value found.

*Is λ ≥ cd for all d ≤ D plausible?* It is **not refuted** by the failure of (1D_4): there the loss against one variable is at most about 2% for p = 4 in the range tested. It would imply the conjecture for p = 4 in Gauss space, so it is at least as hard. I solved the program with own code (`sos_own.py`, floating point):

| window | λ_max/d | one variable/d | | window | λ_max/d | upper bound/d (radial functions, best m) |
|---|---|---|---|---|---|---|
| (1,9) | 0.8611 | 0.8624 | | (4,6) | 0.8422 | 0.8485 |
| (2,8) | 0.8193 | 0.8198 | | (6,8) | 0.8239 | 0.8387 |
| (3,9) | 0.7869 | 0.7873 | | (8,10) | 0.8141 | 0.8369 |
| (4,10) | 0.7656 | 0.7691 | | (12,14) | 0.8034 | 0.8402 |
| (6,12) | 0.7391 | 0.7560 (radial, m = 3: 0.7484) | | (20,22) | 0.7938 | 0.8515 |
| (2,10) | 0.8063 | 0.8063 | | | | |
| (3,11) | 0.7698 | 0.7698 | | | | |

So in wide windows the program loses less than 1.3%, for (2,8) and (3,9) less than 0.1%, and for (2,10) and (3,11) the two numbers agree to the accuracy of the solver (about 10^{−4}; for (3,11) it reports reduced accuracy). In narrow windows D = d+2 the loss grows, but λ_max/d seems to tend to about 0.78. Nothing indicates that λ_max/d tends to 0. The range is small (d ≤ 6 for D ≥ 2d), and c cannot exceed ½, because of the one-variable examples in [Cor26, Theorem 5]. **Plausible, open.**

*A hint for the constructor:* the case D = ∞ looks better than bounded D/d. There one variable seems to be extremal in all dimensions, and the program seems to be exact or almost exact. So one may look for a certificate for D = ∞ that is built from the one-variable extremal function f* (its squares must vanish at f*(x_1); this is a condition on the channel j = 0 only).

## 5. What it gives for the question of the source

1. *The cube:* nothing. (3.1) uses Gaussian moments. On the cube a coordinate can occur in all four factors, and the identity fails. The conjecture on the cube implies the one in Gauss space, not conversely.
2. *Gauss space, p = 4:* a decay with rate ≥ 0.81d and constant one for functions with finitely many levels, in all dimensions. It is not a statement on tails (no bound for the degree from above).
3. *Compared with what is known:* for d = 1 the constant 0.6 holds for all mean-zero functions [HMO, Theorem 1.2]. For narrow spectra item (iv) of the sheet gives the rate d/2 with the factor T_{D−d}(3) in front. The rate of [Cor26] has a very small constant. So the statement is new, but it is a finite computation.

## 6. Required fixes (sheet text and Section 6 of the file)

- **F1.** Section 6, item 1: the values "largest λ found" for (1,7), (2,6), (3,7), (4,6), (5,7) are too small. The program has larger values: 0.8732, 1.6878, 2.4443, 3.3689, 4.1581 instead of 0.8678, 1.6862, 2.4333, 3.3674, 4.125. Theorem 1 is not affected.
- **F2.** Do not write "the best constants are the same in all dimensions up to 4%" without the remark that they do depend on the dimension: for (4,6) the quotient of 240 − 264|x|² + 42|x|⁴ − |x|⁶ on R² is 16354/4803 < 41/12, and in one variable all quotients are > 41/12.
- **F3.** Say explicitly that nothing follows for tails (D = ∞) and nothing for the cube.

Remark (not required): Section 6, item 4 suspects that forms with traces of T_n could close the gap. In a dimension-free identity I do not see how: their squares produce patterns with pairs inside one factor, and such patterns do not occur in (3.2).

## 7. Novelty, wording, files

*Search* (22 December 2026): sixteen arXiv listings and web searches (heat smoothing, tail spaces, sums of squares in Gauss space, fourth moments on Wiener chaos). Expansions of fourth moments into contractions are standard (Nualart–Peccati and later work); no inequality of this kind for E f³Lf was found. **New as far as I can tell; computer-assisted.**

*Accepted wording* (together with audit A; for a new item (viii) of the sheet):

```latex
\item[(viii)] \emph{Gauss space, $p>2$.} Let $L=-\Delta+x\cdot\nabla$ on $\R^m$ with the standard Gaussian measure, and for $1\le d\le D\le\infty$ let $A_m(d,D;t)$ be the supremum of $\|e^{-tL}f\|_p/\|f\|_p$ over the real $f\ne0$ in $L^p$ whose Hermite expansion has only terms of degree between $d$ and $D$. The analogue of the conjecture in Gauss space, for all $m$, follows from the conjecture on the cube; for $p>2$ and $m\ge2$ it is open, too.
\begin{itemize}
\item[(a)] \emph{Comparison with one variable.} For $m=1$ the analogue is true \cite[Corollary~2]{EI2}. Hence for all $m$ it is equivalent to the existence of $\varepsilon>0$ such that $A_m(d,D;t)\le A_1(d,D;\varepsilon t)$ for all $m,d,D,t$ (use tensor powers, and $A_1(d,D;s)\ge e^{-ds}$). For no $p>2$ is this true with $\varepsilon=1$. For $p=4$ let $f(x)=240-264|x|^2+42|x|^4-|x|^6$ on $\R^2$. It has only terms of degree $4$ and $6$, and $\E f^3Lf/\E f^4=\frac{16354}{4803}<\frac{41}{12}$; but the quotient is larger than $\frac{41}{12}$ for every $f\ne0$ of one variable with terms of degree $4$, $5$, $6$. For general $p>2$ and large $t$ there are radial examples with the two levels $d$ and $d+2$ in dimension $m\approx\theta d$, where $\theta>0$ is small and $d$ is large. For $D=\infty$ we do not know whether $A_m=A_1$.
\item[(b)] \emph{$p=4$, finitely many levels.} For all $m$ and all real $f$ on $\R^m$ with terms of degree between $d$ and $D$ only, $\E f^3Lf\ge\lambda\,\E f^4$, and so $\|e^{-tL}f\|_4\le e^{-\lambda t}\|f\|_4$, for $(d,D)=(1,3),(1,5),(2,4),(2,6),(3,5),(3,7),(4,6),(5,7)$ with $\lambda=\frac{23}{25},\frac{89}{100},\frac{44}{25},\frac{42}{25},\frac{257}{100},\frac{243}{100},\frac{84}{25},\frac{41}{10}$. These constants are optimal up to $4\%$. The proof is computer-assisted: $\E f^3Lf-\lambda\,\E f^4$ is written as a sum of squares of contractions of the coefficient tensors of $f$, with rational positive definite matrices that do not depend on $m$; they were verified in exact arithmetic by three independent programs. If such matrices existed for all $d\le D$ with $\lambda\ge cd$, $c>0$, then the analogue of the conjecture for $p=4$ would be true in Gauss space. This is open, and nothing follows for the cube.
\end{itemize}
```

*Files* (`code_audit_A2/`): `check_own.py` (exact; output `check_own.txt`), `check_rest.py` (exact values of Proposition 2; test of (3.1), (3.2)), `sos_own.py` (semidefinite program; outputs `sos_own_*.txt`), `upper_nd.py`. The last two are evidence only.
*md5 of the certificates:* cert_1_3 36d0e9770b7c98ac4cd3646a1273ed4d, cert_1_5 6fec5c084d8710530a84c1912bfdea85, cert_2_4 859655187b55cb582785f863512325bd, cert_2_6 87bb26f950fdd0eabb787458df6660f4, cert_3_5 47b7a7dde1ac4fb2520258ee5cf1aa30, cert_3_7 91f9ca5a5eea34d7505249cd8bea5d59, cert_4_6 e991d89cf6b96f56c9ea08004279da34, cert_5_7 15423fc9ab1a53aa068a9e83eaa238fe.
