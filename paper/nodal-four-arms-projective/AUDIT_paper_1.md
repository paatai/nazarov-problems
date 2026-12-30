Curated by Paata Ivanisvili

# N091: paper nodal-four-arms-projective, version 2.0: paper audit 1 (hostile referee)

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 3 minor, 2 cosmetic. All proofs were read line by line and derived again; no gap found, also not in Section 7 and Theorem 1.1(b). Finished 2026-12-30 01:50 PT.
Read: paper/nodal-four-arms-projective/main.tex, md5 ff48eb6845d20b4af2fb1a712634a01a (903 lines), main.pdf md5 467f73fd5ad951772f302aee4c696360 (20 pages); commit 058e847b3 (head d4617d178). Sheet N091 problem.tex md5 8b1fc0b4e4107a6d9b782ff9a612b47d.
Started 2026-12-30 01:38 PT. Not read: the report of the second auditor.

## Necessary changes (old text, new text)

Fatal: none. Major: none. Minor: 1-3. Cosmetic: 4, 5. No proof has to change. The replacements were not compiled (no TeX here).

**1 (minor; Section 1.2, text after Theorem 1.5).** The upper bound for pi_4^{(n)} is stated without a range. As printed it contradicts Theorem 1.3, which gives pi_4^{(n)}(r) >= 2/((n-1)(n+2)) for every r > 0. Old text:
```latex
Such bounds, $\pi_4^F(r)\le Cr^{-a}$ and $\pi_4^{(n)}(r)\le Cr^{-a}$ with some $a>0$, are proved in \cite{NFA}; they are not used in this paper.
```
New text:
```latex
Such bounds, $\pi_4^F(r)\le Cr^{-a}$ for $r\ge1$ and $\pi_4^{(n)}(r)\le Cr^{-a}$ for $1\le r\le cn$, with some $a>0$, are proved in \cite{NFA}; they are not used in this paper.
```
**2 (minor; Corollary 1.2 and Section 8.4).** The sheet N091 says that the paper contains its item (8); the part of (8) on the plane wave is missing. It follows from Theorem 1.1(b) in the same way. Old text (end of Corollary 1.2(b)): `and at most $C\,n^{1+\alpha-c(1-\alpha)}$.` New text:
```latex
and at most $C\,n^{1+\alpha-c(1-\alpha)}$.
\item[(c)] For $R\ge2$ and all $T\ge T_1(R)$ the mean number of components of $\{F=0\}$ in the disc $\{|x|<T\}$ with a diameter between $R$ and $R^{C_*}$ is at least $T^2R^{-C_*}$.
```
Old text (Section 8.4): `(b) is Theorem~\ref{thm:main}(a) with $R=n^{1-\alpha}$. \qed` New text:
```latex
(b) is Theorem~\ref{thm:main}(a) with $R=n^{1-\alpha}$. (c) follows from Theorem~\ref{thm:main}(b) in the same way as (a). \qed
```
**3 (minor; Section 8.4, proof of (a)).** Theorem 1.1(a) covers R^{C_*} only up to cn, but the corollary allows R^{C_*} <= n. Old text: `(a) By Theorem~\ref{thm:main}(a) the mean number in question` New text:
```latex
(a) By Theorem~\ref{thm:main}(a), applied to $R$ and to $\min\{R^{C_*},cn\}$, the mean number in question
```
**4 (cosmetic; Section 9, item 1).** "At least one or two" is unclear. For even n no component is invariant under x -> -x, so there are two. Old text: `For $\gamma$ close to $1$ we only know that there are at least one or two components of this size with probability close to $1$ \cite{LNC}.` New text:
```latex
For $\gamma$ close to $1$ we only know that with probability close to $1$ there is at least one component of this size, and at least two if $n$ is even \cite{LNC}.
```
**5 (cosmetic).** Add the first line `% Curated by Paata Ivanisvili` to main.tex; delete the unused macros `\Var` and `\sgn`.

### Optional improvements

**O1 (Theorem 1.1(b)).** The proof gives T_0(R) = C R^C (T >= 4R' with R' = C_8 R^K). This can be said in the theorem.
**O2 (Section 3.4).** A shorter way to M: off the common zeros of f and f' the zero saddles on the path are the critical points of arg(f+if'). The field f grad f' - f' grad f has index +1 at the common zeros and -1 at the saddles. So their number is the number of the common zeros minus 2, and the mean number of common zeros is n(n+1).
This also shows that Bochner's formula is not needed.

## Table of statements

| Statement | Decision |
|---|---|
| Theorem 1.1(a) (sphere, both bounds) | VALID; quotes [NDB, Theorem 8] and [LNC, Theorem 4(a)], both checked |
| Theorem 1.1(b) (plane wave; no other check before) | VALID |
| Corollary 1.2 | VALID; changes 2, 3 |
| Theorem 1.3 (even n, 2/((n-1)(n+2))) | VALID; count confirmed by a second proof |
| Theorem 1.4 (power bound for pi_4) | VALID |
| Theorem 1.5 (from four arms to components) | VALID |
| Lemma 1.6, Lemmas 2.1-2.5 | VALID |
| Lemmas 3.1, 3.2; Lemma 4.1; Proposition 5.1, Lemma 5.2 | VALID |
| Section 7 (new proof): Proposition 7.1, Lemmas 7.2-7.9 | VALID, every step derived again |
| Remarks 3.3, 7.10, 8.1 | VALID |
| Section 1.2, sentence on the upper bounds for pi_4 | VALID WITH FIX (change 1) |
| Sheet N091, items (7)-(10) | agree with the paper; the statement that the paper contains (8) is right after change 2 |

Answers to the questions in STATUS.md, points 1-9: Y(f',w') = Y is proved; (n3) and the exponents are right; Lemma 7.6 also works for joining radii larger than r_*; at most 2+nu_Q faces are lost for each bad disc; the factor 8*8^j is right; the case n < 100 s^{-2/5} is trivial; the order of the constants in 5.4 is consistent.

## Notes, section by section (Section 7 and Theorem 1.1(b) first)
**Section 1, 2.1 (first reading).** Corollary 1.2(b): exponents 2-C(1-alpha) and 1+alpha-c(1-alpha) correct. Lemma 1.6: VALID (volume eps^{2k-1}, mean volume eps^{2k}). (2.1)-(2.2): expansion, Hessian at o proportional to a_2^2+b_2^2, mu a probability: correct. Range of Theorem 1.1(a) is empty for n < 1/c.
**Section 7: Theorem 1.5 from Prop. 7.1.** VALID. (a) s = c5 min{p^10, R^{-5/2}}: C s^{1/10} <= p/2, R <= s^{-2/5}/100, sp >= c5 R^{-5/2}p^{11}; case n < 100 s^{-2/5}: at most 10^4 s^{1/5}/c5. (b) s = n^{-11/6}: s^{-2/5} = n^{11/15}, n^{1/6}, n^{-1/60}.
**Lemma 7.2.** VALID (a removed edge has all m domains on one side). **Lemma 7.3.** VALID. (a) F = 1+q+V, at most 4V/9 faces of degree >= 9. (b) faces +-w and +-w' are disjoint, the curves meet only at a point of Z; so all such faces contain sectors at one point y: at most 4.
**Lemma 7.4.** VALID. Return along a neighbouring branch joins two sectors of one sign on one side; return along the opposite branch is impossible (signs on one side would change); the collar stays in B(y,r).
**Lemmas 2.1-2.5.** VALID. 2.4: G_0 = 1/4, distance to the zero set >= delta/sqrt2, three cases for the triple, s^{10}; 2.5: two determinants C s ||f||^2 against density C s^{-2}.
**Lemma 7.5.** VALID. t^{-1.4+2.38+0.14} = t^{1.12}; (n3): t^{1.96}(t^{-0.3}+s^{-0.8}) <= C s^{1.16}; critical points: s^2, s t^{0.28}, s t^{0.98}(t^{-0.3}+s^{-0.8}) <= C s^{1.18}; |l_i| <= C since r >= t^{0.1}/2.
**7.2 (normal points, standard saddles, pinning), (7.7).** Correct. d(x,y) <= 2 t^{0.63}, |f(x)-f(y)| <= C t^{1.25}; s t^{-0.2} <= t^{0.08}; f_y has the law of f° whatever v; |det| = |det_0| + O(v^2).
**Lemma 7.6 (new).** VALID. z outside B(y,t^{0.1}) with |g_i| <= t/2 is not in N, so |grad g_i| >= t^{0.7}/2; excursion of the path outside Delta changes the sector; flow length <= t^{0.3}/2; g_1 >= t/4 - t/5 > 0; end points separated by c t^{0.09}.
Contrapositive used later (rho_{g1} >= r, r <= r_* - 1 => rho_{g0} >= r - t^{0.2}): correct, also for joining radii > r_*.
**7.4, first part.** Correct. rho_0 exists; (7.9): (A1), (A2) give C s^{1.12}; contacts are r_*-separated; (7.10); f_y and f - f(y) chi_y satisfy the hypotheses of Lemma 7.6 if C_5 is large; faces at contacts have diameter >= rho_0 - 1.
**Lemma 7.7.** VALID. A face with d(w,A) <= 2 meets the circles of radius 4 and 6 (diam >= 20); one of them is free of pinned discs; at most max(1, number of zeros) faces per circle; (7.12): E|phi(w+i eta)|^2 = P_n(cosh xi), sinh(xi/2) = sin(r/N) sinh(eta), n xi <= 43.5; Jensen. E#Z*5/9 - 4 - C n^2 s^{1.1}.
**7.5, G_i, (7.13), (7.14).** Correct (Gram matrix diag + O(s^{1/5}), r_*^{-1/2} = s^{1/5}).
**Lemma 7.8 (new proof, central).** VALID. Step 1: g_0 = g on the closure of w. Step 2: x outside U and in N would give a critical value < s^{1.12} within distance 2 of w, excluded by (A1); this also covers contacts near w that are not incident to w.
Step 3: speeds 2(C6/C5)t^{0.3}, C s t^{-0.07}|x-y| (the field is Lipschitz at y), C s t^{-0.17}; zeros of g_u near w are exactly the images. Step 4: {f'>0} in {g_1>0} near y_i, two components, so w' is connected (paths re-routed inside one sector) and f' <= 0 on the boundary of w_1: a full face;
other corners are farther than rho_0 from y_1. Step 5: rho_f(y_i) > rho_0 + s^{0.12} by (A2), Lemma 7.6 with C_5 >> C_6. Step 6: y = -y_i excluded by the disc B(-y_i, t^{0.09}/4); otherwise (A1), (A2) make y a contact incident to w. So Y(f',w') = Y.
**Lemma 7.9, end of the proof, Prop. 7.1, Theorem 1.5.** VALID. Good faces have between 1 and 8 contacts, pairwise d^* >= r_* (no antipodal pairs); m <= 4; cube of side s/2, D(v') >= 2^{-j} D(v*): factor 8*(2s)^j*2^j*(2/s)^j = 8*8^j; p_Y nearly constant on (-s,s)^j; d = rho_0-2 in [2R,4R], d <= n/4; N_R >= M-1.
So all of Section 7 (new proof) is VALID.
**Section 8.3, Theorem 1.1(b) (plane; no other check before).** VALID, given 1.1(a) and Lemma 4.1. Upper: at least R/r-1 = 3 arcs per component, C (T/r)^2 r^{1-c_Q}. Lower: E N_R - E N_{R'} >= (c - C/C_8) n^2 R^{-K}; a component of diameter <= R' that meets B(z,R') lies in B(z,2R'+1);
f -> F a.s. in C^2 on compact sets, count dominated by critical points with bounded second moment (uniform integrability); disjoint discs for T >= 4R'; R-1 >= 1 covers all R >= 1.
**8.1, 8.2, 8.4, Remark 8.1.** VALID. 8.1: n^2 R^{-C7} >= n for R <= n^{beta0}; 1/2 >= n^2 R^{-2/beta0}/2. 8.2: m >= R/r-1; E L^2 <= C r^4; P(Omega^c) <= C r^2 n^{-1/2} log^2 n; isotopy 2 n^{-1.4}; result n^2 R^{-1} r^{-c_Q}. 8.4: also for cn < R^{C*} <= n by monotonicity. Remark: 65/4, 2/15, 13/15 correct.
**Section 3, Theorem 1.3.** VALID. T(g): nested or disjoint discs, complement connected; (3.2): k = n gives w = 0, alpha = -v n cot tau, k = n-1 >= 2 gives -v = 0; Lemma 3.2: zeta keeps a positive distance from -x, bridge and zeta have lifts with the same end points; count: p_0 = (2 pi)^{-3/2} 2/nu,
Bochner: E|f''|^2 = nu^2 - nu/N^2, E(alpha^2+beta^2) = nu(nu-2/N^2)/4, M = N^2 nu - 2 = (n-1)(n+2) (constants multiply to 1).
**Lemma 4.1 (coupling).** VALID. n log(...) = iz + (-iz-(r^2-z^2))/(2N) + O(R^3/n^2); d_alpha^2 e^{iz} = (-iz-(r^2-z^2)) e^{iz}; factor 1-k^2/(2N) against m_k = 1+k^2/(2N): cancellation; k > 30R: exponent k(log 2 - 2 + 11/30) = -0.94k; C R^6 n^{-2} <= n^{-2+7c1};
(iii) Schwarz lemma, J_3/J_2 = (r/6)(1+r^2/48+...). Use for f-F and all k >= 0 in 8.2, 8.3: covered ((4.2) holds for k >= 0), and the events have summable probability.
**5.1-5.3, (T), (K), (D), counts (i)-(iii).** Correct. (i) det >= (psi2 psi3' - psi3 psi2')^2 >= c r^8, density C r^{-5}, a_2, b_2 of size r, eta of size phi r^2: integrand C phi r. (ii) trace = s(eta + Lap eta) at an event. (iii) R^6 w^{-2} mesh points, w^3 each; the moments of eta and of the Hessian are taken conditionally on the values at q''.
**h_z, (5.2), count (iv), 5.4.** Correct. Length of the shift |tau| S^{-1/2}; S >= c min(1,|z|^6); (iv): conditional mean = shortest solution, a_2, b_2 = O(phi delta1^{-3} r), a_3 = O(phi delta1^{-3}); phi delta1^{-3} delta2^4 <= phi delta2^3; the Hessian of phi h_z is O(phi delta1^{-3} r), too.
5.4: 3e1 > 9; 4e2 > 9+C(e1); e3 > max{9+C(e1), 3e1, e2+1}; e4 >= 3e1, 3e4 > 9+C(e1): each hidden constant depends only on parameters chosen before; then c_1 small.
**Lemma 5.2 (repair), Prop. 5.1.** VALID. Case 1: tangencies at R and at R-1 exclude each other by (iii). Case 2: |Hess - H| <= lambda/4, unique critical point in B_1, d_s v = eta, sigma d_u v >= phi/2; sigma v(s,3) >= |v(1,0)| + phi/2; other events are nearly critical points (iii) or events near o (iv). Shift length C phi delta1^{-3} <= 1/n; factor 3 = e rounded up.
**Section 6, Theorem 1.4.** VALID. (n-1)(n+2) <= n^2(1+1/n); C_2 = (2+C c_1)/c_1; (6.1) by three counts <= n^{-1}/4 each; c_2 C_2 <= 1/3.
**Quotations (texts opened).** [LNC, Theorem 4(a)]: with lambda = 4C it gives probability >= 1/2 for n^{beta0} <= R <= cn; [LNC, Prop. 5] is the lower bound exponentially small in R. [NDB, Theorem 8]: exact. NS10, Question 6.2: agrees with the verbatim text on the sheet.
NS20 (arXiv:2006.07730): perturbation at well separated critical points (pp. 3-5), graph of degree 4 and Euler's formula |F| >= |V|+2 (p. 42), antipodal vertices (pp. 49-50): credit correct.
**Sheet N091, (7)-(10).** Agree with Theorems 1.3, 1.4, Corollary 1.2, Theorem 1.5 (stronger than (9)), Theorem 1.1(a).
**More quotations.** NS10, p. 28: number of components of diameter > R/n at most C R^{-1} n^2 by the length: correct. EJN07, Section 1: odd and even components of the nodal set: correct. Freedman, MRL 4 (1997), no. 6, 889-894: data correct (text not opened; the topological fact is proved in Section 3.1).
**Independent check of M in 3.4.** Zero saddles on the path are the critical points of arg(f+if') off the common zeros; f grad f' - f' grad f has index +1 at common zeros and -1 at saddles, so #saddles = #common zeros - 2 for every generic pair; E #common zeros = 4 pi N^2 (2 pi)^{-1} nu/2 = n(n+1). Hence M = n(n+1)-2.
**Numerical tests (n091_paper_projective_audit1_code/theorem13.py; evidence only).** n^2 max_{r<=12}|Q_k - J_k| is constant in n for n = 40,...,320 (k = 0, 2, 3, 5, 8). Palm probability that no two sectors are joined in all of X: 0.356, 0.209, 0.156, 0.115 (errors <= 0.008) for n = 4, 6, 8, 10, against the bounds 0.111, 0.050, 0.029, 0.019.
**Not checked.** The LaTeX source was not compiled. Books (AT07, AW09, BM88, Szego) and Freedman's paper were not opened; the classical theorems were used as quoted. The upper bounds in [NFA] are not used in this paper.
