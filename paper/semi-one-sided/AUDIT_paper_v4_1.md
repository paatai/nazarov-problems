Curated by Paata Ivanisvili

# Paper audit 1 of `paper/semi-one-sided`, version 4

Version 1, 22 December 2026, 06:08 PT.
Audited file: `main_v4.tex` (31 pages), md5 `8851d1101d89e3d1a9410813d02a705a`. Fixes: `code_audit1_v4/fixes.diff` (usable with `patch -p1` inside the paper folder, files a/main_v4.tex, b/main_v4.tex; tested on a copy: 31 pages, no warnings).

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 6. All new statements are correct as printed and their proofs are complete. The six fixes concern credits, one sentence that claims a little too much, notation and wording.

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
*Verdict: correct.* The parenthesis on blocks of length 1 is right: Proposition 11.4 with L >= 1 and nu > (r+2)/(r+3). Wording: MINOR 6. A stronger version with a self-contained proof: Section 6, optional item O1.
