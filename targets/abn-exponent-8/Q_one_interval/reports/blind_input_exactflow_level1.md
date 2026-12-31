Curated by Paata Ivanisvili

# Statement for a blind reconstruction (level 1): an exact inequality for one interval and a finite union

Notation. Fourier transform hat F(w) = int F(y)e^{-2 pi i w y}dy. T = (alpha_1,beta_1) u ... u (alpha_N,beta_N), a finite union of disjoint bounded intervals (alpha_1 < beta_1 < alpha_2 < ...), |T| = its length; PW_T = {F in L^2(R): hat F = 0 outside T}. Put q(w) = prod_j (w-beta_j)/(w-alpha_j) and, for w in T, u(w) = |T| |q(w)|^{1/2}/(1+|q(w)|).

**Theorem.** (a) 0 < u <= |T|/2 on T.
(b) For every real b and every F in PW_T, with MF defined by (MF)^ = u hat F: |F(b)|^2 <= 4 pi Re int_b^infinity (MF)(y) conj F(y) dy, and |F(b)|^2 <= 4 pi Re int_{-infinity}^b (MF)(y) conj F(y) dy.
(c) Let S be a bounded INTERVAL. For every F in PW_T
 int over R minus S of |F(y)|^2 dy >= int_T |hat F(w)|^2 e^{-2 pi |S| u(w)} dw >= e^{-pi |S||T|} int over R of |F(y)|^2 dy.
There is no limit and no unspecified constant in the statement.

**Task.** Prove (a), (b), (c), or find a counterexample or the exact place where a proof fails. A numerical test of the statement with random F is welcome in addition.
