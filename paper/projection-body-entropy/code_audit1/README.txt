Curated by Paata Ivanisvili
Programs of paper auditor 1 and merger (N108). Evidence only; floating point, no error bounds. No proof uses them. Output: results.txt
identity_uniform.py        Theorem 1.2(a) for f = 1, d = 3, 4, 5
identity_zonal_d3.py       Theorem 1.2(a) for a zonal density, d = 3; the information is computed directly from conditional densities
identity_d4.py             the same for f = 1 + 6 x_1^2, d = 4, with both informations
gap_near_cube_d3.py        Theorem 1.3, d = 3: sign of Delta(N) for nine measures on small caps (10 minutes)
second_variation.py        Theorem 1.5(c), d = 3, 4, 5, 7; Proposition 10.1(c), l = 2, 4, 6, 8
bumps.py                   Proposition 10.4, 300 random Gaussian cases. The first version used Monte Carlo integration and printed the
                           minimum -0.0022, which is below its standard error 0.0035; the quadrature gives the minimum +0.0006
general_bodies_of_revolution.py   S(Pi K) <= S(K) for 1600 bodies of revolution that are not only zonoids: no violation.
                           NOTE: these bodies have no very narrow bumps. The inequality is false for general K, see the next program
check_false_inequality.py  Remark 10.5: S(K) - S(Pi K) < 0 for a body with polar bumps of width 1e-9 and less; written for the merge,
                           with another bump and another method than counter_S.py of auditor 2
check_disagreements.py     two points on which the audits differ: Remark 3.2 for round caps; the sentence on Saroglou's Theorem 1.2
merged_fixes.diff          audited draft against the final text of main.tex
