Curated by Paata Ivanisvili

# Paper audit 1 of `paper/semi-one-sided`, version 4

Final version, 22 December 2026, 06:13 PT.
Audited file: `main_v4.tex` (31 pages), md5 `8851d1101d89e3d1a9410813d02a705a`. Fixes: `code_audit1_v4/fixes.diff` (usable with `patch -p1` inside the paper folder, files a/main_v4.tex, b/main_v4.tex; tested on a copy: 31 pages, no warnings).

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 7. All new statements are correct as printed and their proofs are complete. The fixes concern credits (1-3), one sentence that claims a little too much (4), notation and wording (5-7). Three optional improvements with complete proofs are in separate files (Section 6); they need a second check before they are used.

## 2. The new statements, checked line by line

| Statement | Proof complete and correct? | Remarks |
|---|---|---|
| (11.2), Lemma 11.1 | yes | psi and 1/psi are bounded, so all products are in H^2; for 1 <= k <= N one of the factors vanishes: k <= L and k in {k_i} by the hypothesis on v, all other k by (11.1) |
| Proposition 11.2 | yes | re-derived; v_0: |psi| >= rho^{2(1-nu)} on |z| = 1/2; step i: frequencies of w_i in [k_{i-1}+1, k_i], only psi^(q) with p_i < q <= k_i enter R_i |
| Remark 11.3 | yes | both the prediction interpretation and the Gram determinant proof; the last step D(C_1..C_L) = ||v_0||^2 is right; credit: MINOR 1 |
| Proposition 11.4 | yes | also for n <= r and n = 0 |
| Theorem H | yes | R(1/2) = 2, R(2/3) = 3, R(5/7) = 4 checked; the example floor((3/2)^j) checked (k_j <= 5k_{j+1}/7, first terms and j >= 6) |
| Corollary H.1 | yes | distances q_j - q_i, ratio condition inherited, N = q_n - q_i |
| Lemma 11.5 | yes | A, B, Y_0 depend on F and eta only; p_i >= A_eps log(1/rho) for every i, also i = 1 |
| Proposition 11.6 | yes | all cases for the index n in Step 2 (n = i-1, i, i+1, >= i+2); in Step 3 the two-constants bound with w > 1/2 and tau_n <= C's^{q_{n+1}} |
| Theorem I | yes | Step 1: xi + lambda < -Lambda_k; Step 2: one lattice point per interval, i(j) strictly increasing, eta' for large k; Step 3: nu - (R+2)(1-nu) = 1/2, C > 16(R+3) log 2 |
| consequence for Problem Q after Theorem I | yes | constant C/kappa |
| Remark 12.1 (a), (b), (12.1) | yes | duality in finite dimension; the denominators are not 0 because A >= kappa |
| **Remark 12.1 (c)** (in no report) | **yes** | Section 3 |

## 3. Remark 12.1(c)
*The quoted theorem.* Olevskii-Ulanovskii, arXiv:1912.10665, Section 6, was opened. It says: every measurable f on the circle can be changed on a set of measure < eps so that the Fourier series of the new function f_eps converges uniformly (Menshov), and by Arutyunyan the spectrum of f_eps can be placed in any given symmetric set of integers that contains arbitrarily long intervals. So f_eps is continuous, hence in L^2, and the sentence of the paper is a correct special case (symmetric set B u (-B)).
*The deduction.* Start with a continuous phi != 0 supported in an arc of length < (1-nu)/2 and change it on a set of measure < min((1-nu)/2, |{phi != 0}|). The result g is not 0, vanishes on a set of measure > nu, and may be normalized. Let g^(m_0) != 0, |m_0| in B_{i_0}, f = z^{-m_0}g. If f^(-m) != 0, m >= 1, then m_0 - m in +-b, b in some B_i. For m_0 > 0: m = m_0 - b < m_0 <= L/2, or m = m_0 + b, which is <= 2 max B_{i_0} = L if i <= i_0 and in m_0 + B_i if i > i_0. For m_0 < 0: m = b - |m_0|, which is <= max B_{i_0} if i <= i_0 and in m_0 + B_i if i > i_0. So the negative frequencies are as claimed.
*The conditions on the blocks.* min(m_0 + B_{i_0+1}) >= (4/eta - 1) max B_{i_0}, so eta times it is >= (4 - eta) max B_{i_0} >= 3 max B_{i_0} >= L. For i > i_0: max(m_0 + B_i) <= 2 max B_i <= (eta/2) min B_{i+1}, and min(m_0 + B_{i+1}) >= min B_{i+1} - max B_{i_0} >= (1/2) min B_{i+1}. So max <= eta · min.
*The contradiction.* Let T_n be the part of f with frequencies in -(m_0 + B_i), i > i_0 + n, M_n = max(m_0 + B_{i_0+n}), h = z^{M_n}(f - T_n), N = M_n. Then h in H^2, ||h|| <= 1, the norm of h in L^2(F) is ||T_n|| -> 0, h^(N) = f^(0) != 0, and the distances of the head from N lie in [1,L] and in n blocks. L does not depend on n. So G_L(||T_n||) >= |f^(0)| for all n, which contradicts G_L(rho) -> 0. (If T_n = 0 for some n, any rho > 0 is admissible.)
*Verdict: correct.* The parenthesis on blocks of length 1 is right: Proposition 11.4 with L >= 1 and nu > (r+2)/(r+3). Wording: MINOR 7. A stronger version with a self-contained proof: Section 6, optional item O1.

## 4. Issues (all MINOR; exact replacements in `fixes.diff`, line numbers of `main_v4.tex`)

1. **Credit for the error formula** (lines 293, 1065). Bondon's Theorem 3.1 gives the prediction error as a random variable; its variance, which is the Gram quotient of Remark 11.3, was found earlier by Pourahmadi (1994), as Bondon says in his introduction and in Remark 3.1(a). Bondon treats real processes, while the density rho^2 chi_F + chi_{T\F} belongs to a real process only for symmetric F. The paper derives the formula itself, so no proof is affected.
2. **Credit for lacunary series without pseudocontinuation** (line 291). Douglas, Shapiro and Shields write on p. 44 that, by an earlier paper of H. S. Shapiro, series sum a_n z^{2^n} with radius of convergence 1 have no pseudocontinuation across any arc. One sentence added.
3. **Arutyunyan's theorem is quoted second-hand only** (line 1214, bibliography). The original is added: Mat. Zametki 35 (1984), no. 1, 31-41; Math. Notes 35 (1984), 19-24, doi:10.1007/BF01142289 (Crossref, Math-Net).
4. **What remains for Problem Q** (line 1223). "It remains to treat heads with several terms in each of many scales" is not what Theorem H and Section 8 give: a head with one dense scale and single terms in many other scales is not covered either (unless the dense part is next to N). New: "heads that occupy many scales and have several terms in at least one of them".
5. **Abstract.** The ratio is called theta > 1 there, but in the paper theta is the Euler operator and the ratio is eta = 1/theta. New: "If k_j <= eta k_{j+1} for all j, where eta < 1 is fixed, ... nu(eta) < 1".
6. **Two meanings of k in Step 2 of the proof of Theorem I** (line 1184): the index of a_k, Lambda_k and the distances k_1 < ... < k_n. One sentence added.
7. **Remark 12.1(c), quantifiers** (line 1214): "There are no functions G_L with G_L(rho) -> 0" means a whole family; "independent of the lengths and of the number of the blocks" means uniform in both. Reworded.

## 5. Changed sentences, old parts, citations, form
- *Changed old sentences* (lines 197, 282-284, 291-298, 778, 793, 909, 1000, 1219, 1223): compared word by word with version 3; correct, except for item 4. Abstract and introduction claim nothing beyond the theorems. Sections 1-10 were read once; they fit the new parts (Lemma 2.6, Lemma 10.1 with kappa = nu, R = 1, and Remark 10.3 with m = 3 are used as stated).
- *Opened in the original or in full text:* Olevskii-Ulanovskii, Section 6; Kozma-Olevskii, end of Section 4 (quotation exact); Douglas-Shapiro-Shields, Theorems 2.5.1, 2.5.5 and p. 44; Zygmund, Theorem 6; Abakumov, Theorem 2.1; Aleksandrov 1998 (main theorem); Bondon, Theorem 3.1, (3.4), Remark 3.1. *Abstract or introduction only:* Kovrizhkin; Saucedo-Tikhonov; Joericke (Aleksandrov also says that Joericke's method covers "only some special Hadamard lacunary sets"). *Not opened:* Anderson-Clunie, Nakazi, Pourahmadi-Inoue-Kasahara, Aleksandrov 1997. The statement attributed to Anderson and Clunie is true: it follows from Fabry's gap theorem.
- *Bibliography:* the twelve new entries agree with Crossref (Aleksandrov 1997 has no DOI there and was not checked).
- *Novelty of Corollary H.1 and Proposition 11.6:* searches for lacunary negative spectrum, zero sets of positive measure, pseudocontinuation across sets of positive measure, and generalized analytic continuation gave nothing for general Hadamard sets. The cautious wording of Section 1.5 is adequate.
- *Form:* three runs of pdflatex without warnings, 31 pages; no undefined or duplicate labels, no uncited entries; author line, pdfauthor and the Acknowledgments sentence (once) as required; no internal jargon.

## 6. Optional improvements (separate files, each to be applied after `fixes.diff`, in any order)

**O1, `optional_1.diff`: Remark 12.1(c) without the quoted theorem, and stronger.** The near block [1,L] is not needed: already for heads that consist of finitely many blocks at lacunary distances there is no bound G(rho) -> 0. The proof is self-contained. Put s(x) = min(x, (2K-x)^+), f_0 = 1, f_j = f_{j-1} + P_j cos(2 pi N_j t), where P_j is a trigonometric polynomial close to s(f_{j-1})/2. Then 0 < f_j <= 2K+1; the summands have disjoint spectra in blocks +-[N_j - d_j, N_j + d_j], so f_j converges in L^2 and ||P_j|| -> 0. Hence s(f) = 0, so f is 0 or >= 2K almost everywhere, and since the mean of f is 1, |{f = 0}| >= 1 - 1/(2K). The theorem of Arutyunyan is then only mentioned.

**O2, `optional_2.diff`: 3/4 instead of 4/5 for the head {N - floor((3/2)^j)}.** The paper says that it does not know (L*) for this head when 1/2 <= |F| <= 4/5. Proposition 11.2 gives it for |F| > 3/4: k_i - k_{i-1} - 1 >= k_{i-3} for i >= 6, so all but three factors cancel, up to Gamma(2)/Gamma(1) <= 1 + log(1/rho), and |h^(N)| <= sqrt 2 (1 + log(1/rho)) rho^{4 nu - 3}. Five places are changed.

**O3, `optional_3.diff`: Corollary H.1 for every set of positive measure.** Since Proposition 11.6 is correct, the introduction can state it directly. The proof for large sets (Section 11.2) and the general proof (Section 11.3) stay as they are; Proposition 11.6 is no longer a separate statement. This answers the first open point of `STATUS_v4.md`.

## 7. Tests (evidence only)
- `code_audit1_v4/check_formulas.py`, written independently of `code_v4`: (11.2), the exact value mu_J against (11.3) and Proposition 11.4 (150 models, largest quotients 0.994 and 0.921), (12.1) (60 models, equality occurs), and O2 (60 models; the condition for 6 <= i <= 399 exactly).
- `code_audit1_v4/block_example.py`: O1. With independent cosines the share of zeros is 0.500, 0.751, 0.900 for K = 1, 2, 5 (predicted 1 - 1/(2K)); four steps with the functions themselves on a grid of 2^22 points: positive, bounded, mean 1, no coefficients outside the blocks.
- `code_v4/check_v4.py` was rerun on a copy: all checks passed, output as stored.
- `fixes.diff` alone, with each optional diff, and with all three in all six orders: the patches apply, the results agree, and pdflatex gives no warnings (31 or 32 pages).

No git command was used. The files of the other auditor were not opened.
