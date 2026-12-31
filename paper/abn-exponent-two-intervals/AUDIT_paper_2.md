Curated by Paata Ivanisvili

# Paper audit 2: `abn-exponent-two-intervals` (N131, partial result)

**Verdict: ACCEPT WITH FIXES (one cosmetic fix; the paper is correct as it stands).** No fatal, no major, no minor issue; 1 cosmetic (F1), 3 optional (O1-O3).
Read: `main.tex`, md5 36ded7e64548f58e32abcaa5cb68e94f (728 lines, 16 pages). Started: Thursday 31 December 2026, 04:22 PT. Finished: 04:42 PT. The report of auditor 1 was not opened. The internal readings were opened after the own reading was complete and the verdict was saved (04:40 PT); they changed nothing in it.

## 1. Statements
| Statement | Verdict | Remarks |
|---|---|---|
| Theorem 1.1 | VALID | from Theorem 2.1 with N = 2 and Section 7; the constant depends on eps only |
| Theorem 1.2, Lemma 3.1 | VALID | order of the limits right; C_1 independent of h, rho, theta |
| Theorem 1.3, Theorem 4.8, Remark 4.9 | VALID | |
| (2.1)-(2.3), (M1), (M2), (M3) | VALID | |
| Theorems 2.1, 2.2, Lemma 2.3 | VALID (quoted) | as in [SI], same hypotheses |
| Lemma 2.4 | VALID | even with h^{-3} in place of h^{-4} |
| Lemma 2.5 | VALID | |
| Lemma 4.1 (a)-(d), Lemma 4.2 | VALID | no circle: 4.2 uses only the smooth dependence on the end points |
| Lemma 4.3, Remark 4.4 | VALID | |
| Lemma 4.5 | VALID | |
| Lemma 4.6, Proposition 4.7 | VALID | |
| Lemma 5.1, Proposition 5.2 | VALID | |
| Proposition 5.3 | VALID | |
| Proposition 5.4 | VALID | |
| Proposition 5.5 | VALID | |
| Proposition 5.6 | VALID | |
| Lemma 6.1 | VALID | q <= 1/10 by hand; q >= 1/10: own certificate |
| Lemma 6.2 | VALID | |
| Lemma 6.3 | VALID WITH FIX | F1, one phrase (cosmetic) |
| Proposition 6.4 | VALID | own certificate; the description of the program is exact |
| Proposition 6.5 | VALID | all constants |
| Section 7 | VALID | the three cases cover everything |
| Abstract, Section 1 | VALID | every sentence follows from the theorems or from the sources |

## 2. Necessary changes (old text, new text)
No fatal, no major and no minor issue. One cosmetic one:

**F1 (cosmetic), line 632, proof of Lemma 6.3.** If m = k, then d_0 = k/(1+k), the interval is one point, and there Z'(d) can be H' and not q+(1-q)d. Nothing is lost, because then [0,d_0) is the whole range of d.
```
OLD: On $[d_0,\frac k{1+k}]$ the function $\mathcal Z'(d)=q+(1-q)d$ is linear, so it suffices to consider the end points.
NEW: If $d_0<\frac k{1+k}$, then $\mathcal Z'(d)=q+(1-q)d$ on $[d_0,\frac k{1+k}]$. This is linear, so it suffices to consider the end points.
```

## 3. Optional changes
The program `paper_audit_two_intervals_2_code/fixes2.py` makes F1 and O1-O3.

* **O1 (credit, recommended), line 267, begin of Section 4.** Lengths of the components and heights of the slits of comb domains were compared before, in the spectral theory of the Hill operator. Kargaev and Korotyaev (1995) have two-sided estimates, for single slits and for sums; in their notation E is the union of the gaps g_n and u_E = Im k. Their Theorem 3.2(1) (the bands become shorter if the slits grow) contains the second statement of Lemma 4.1(d). I read the statements of their main theorems (1.2 to 1.5, 2.3, 2.4, 2.7 to 2.9, 3.2); there is no inequality like Theorem 1.3 among them. Add after "The heights of the slits are the maxima of $u_E$ on the components of $E$.": `In the spectral theory of periodic operators $E$ is the union of the gaps of the spectrum, in the momentum variable; there Kargaev and Korotyaev \cite{KK} compare the lengths of the components with the heights of the slits, for single slits and for sums, and show that the intervals between the components become shorter if the slits grow \cite[Theorem~3.2]{KK}.` New reference before [N93]: `\bibitem{KK} P.~Kargaev, E.~Korotyaev, \emph{Effective masses and conformal mappings}, Comm.\ Math.\ Phys.\ \textbf{169} (1995), no.~3, 597--625, doi:10.1007/BF02099314.`
* **O2, line 649, proof of Proposition 6.4.** The second inequality in (6.4) needs no computer: for tau <= 1 it follows from 2a(1+tau) >= 1+k, and 2a(0.36) = 1.627, 2a(0.2)*1.5 = 2.099, 1+k <= 1.5. Text in `fixes2.py`. (The same is true for tau >= 1: 2a(1+tau) >= 2.36.)
* **O3, line 658, end of the proof of Proposition 6.4.** If you want to name the second certificate, copy `own_cert.cpp` to `code/` and add after "The running time is less than one second.": `A second program, \texttt{own\_cert.cpp}, was written by another reader. It uses its own interval arithmetic in place of FLINT, other variables and no values at corners, and it proves \eqref{HN2} for $\frac1{10}\le q\le\frac12$ and \eqref{four} with the same numbers $D$, too.`
* **For the sheet (integrator):** the paragraph ``Papers'' says that the results of 30 and 31 December are ``not yet in a paper''. After the merge this has to name the present paper for (a).

Test on copies: with F1 alone the paper has 16 pages, with F1 and O1-O3 17 pages; no warnings, no overfull boxes, all numbers of statements, equations and sections as before.

## 4. Own derivations, section by section
**All formulas were derived from the printed text; no gap was found.** Order: Sections 5, 6, 7, then 2, 3, 4, then 1.

* **Prop. 5.2:** Z = |g|^2 - 2 Re(g h^) + 2 sum_{1<=i<j} Re(g_i g_j^); type 2 pi t l; the three terms outside Sigma; Lemma 2.5 with phi = 0. (a) and (b) follow. OK.
* **Prop. 5.3:** the weight is at most 1, int |f^|^2 rho <= (1+q) E_t(f); w = rho |g^|^2/Q has the integral 1/t; the modulation is used in the right direction. OK.
* **Prop. 5.4:** Z = Re(F conj(F_1-F_2)), W = F_i F' - F_i' F, lengths of the spectra 2 t sigma_1 and t(sigma_1+sigma_2) <= 2 t sigma_1; |W(x_0)| >= pi t M ((sigma_j+2k) sqrt(theta) - sigma_j) > 0. OK.
* **Prop. 5.5:** (A), (B) by insertion; (C): omega(xi,T) = (2/pi) arctan(rho y), 1/rho^2 = (1+k)/(q+k), H_* <= 1/2. OK.
* **Prop. 5.6:** |I| <= 1+2D; hull of R shorter than |E minus I| + w = l; gaps between y_1 and y_2 at least w/2 >= D; Theorem 1.3 gives lambda+lambda' <= d/(2a). OK.
* **Lemma 6.1:** (6.3) and the reduction to rho = sqrt q; for q <= 1/10 all three cases (the numerator is q^2(1+s+s^2+s^3)-2qs+2s^2-2s^3-2qs^2; 0.968: arctan(sqrt 0.1)/sqrt 0.1 = 0.96854; 1.63 sqrt 0.1 = 0.5155). OK. For q >= 1/10 own certificate.
* **Lemma 6.2:** n_1 from Theorem 1.3; Green function of Omega, capacity k/4, log(8 tau+4) <= Lambda, V(x) >= arcosh(R/x). OK.
* **Lemma 6.3:** the function of d is concave between d_0 and k/(1+k); Z_2 at the right end. OK.
* **Prop. 6.4:** all six normalized formulas; third inequality for small k. OK.
* **Prop. 6.5:** Step 2: 0.1875/1.8343 = 0.1022 >= 0.1, arcosh 2 = 1.317; Step 3: 0.2002+0.03 <= 0.24, tau c^{3/2} >= 27; Step 4: 0.02237 <= 0.0224, 0.00025 <= 0.0003, y >= 0.9988, (2/pi) arctan(0.998 sqrt q)/sqrt q >= 0.5534, 0.26*0.55*0.7 = 0.1001; Step 5: k <= 0.76 c. OK.
* **Section 7:** k >= 1/2: q/(2k) <= q. The three cases cover everything. OK.
* **Section 2:** (2.1)-(2.3), (M1)-(M3); Lemma 2.4: n(x') <= 1 for |x'-x| < h/2, harmonic measure <= C|z-x|/h, |z-x| <= h^2, all constants independent of h; Lemma 2.5: density of the averaged harmonic measure, Jensen, limit rho -> 0, only for an interval G if phi is not 0. OK.
* **Section 3:** mean of |Im z| over the disc = 4 rho/(3 pi); zeta and the factors e^{-pi t(g+s)|Im z|}; jump of H and of Phi; |Phi| <= C t M_t; q(x_0) <= Ky/2 - g lambda + log 2/(pi t); 4 log 2/pi = 0.88 < 1; integration of Ky-y; C_1 comes from Lemma 2.4 and does not depend on h, rho, theta, so the order of the limits (t, then h, rho, theta) is right. OK.
* **Section 4:** Lemma 4.1 (a)-(d), no circle with Lemma 4.2; Lemma 4.2 (q -> -dp/dt at the end points, residue -h'_i/kappa_i); Lemma 4.3 (the kernels (4.5) increase, norm of the operator < 1, last step with (M3)); Lemma 4.5 (signs of B_ij, v_j > 0, Bv > 0); Lemma 4.6 (both cases, F(0) = 0, F(r_1) >= 0); Prop. 4.7; Theorem 4.8 (start of a slit: at most 4 eta); Theorem 1.3; Remark 4.9. OK.

## 5. Own certificate and tests
Programs: folder `paper_audit_two_intervals_2_code/`.

1. **Own certificate** (`own_cert.cpp`, own interval arithmetic: doubles rounded outwards, arctan and log from reductions and power series with remainder; no FLINT; natural interval extensions, other variables: sqrt k, tau and sqrt q, 1/tau). It proves (6.3) for beta = 1-q/2, rho = sqrt q, 1/10 <= q <= 1/2, 0 <= s < 1 in the form arctan(sqrt q)(q/2+K) >= (1-q/2) arctan(2s sqrt q/(1+q-s(1-q))) (15947 boxes), and all five inequalities (6.4) with H' = H_low (the function (6.2) itself), n' = n_1 for tau <= 1, n' = min(n_1,n_2) for tau >= 1 and the printed values of D (341, 197, 325, 87, 47 boxes). Result: ALL PROVED. At three points the enclosures of all functions were compared with direct values in 20 digits. With a wrong D (0.2 for tau <= 1/2; 0.12 for tau >= 30) and with a wrong beta (1-q/4) it fails, as it must.
2. **`code/cert_FI.py`** (md5 2ee23db6a317ba90f71b66c3cfd5a515) was read line by line: every bound on a box is a true bound in the right direction (see Section 4), the ranges of q, k, tau and the values of D are the printed ones. It runs here with the printed output (10597, 104, 425 boxes).
3. **Section 4, own program** (`geom.py`, theta' = prod(z-xi_i)/sqrt(R), Gauss-Chebyshev quadrature): 4000 random sets with 2 to 6 components (gaps and lengths over several powers of ten), 15257 chains of components: no violation of Theorem 4.8 (smallest slack 1.3e-7, for a very short second component; compare Remark 4.9), none of (M1), Lemma 4.3, Lemma 4.5, Prop. 4.7; Lemma 4.6 on 400000 random points; Lemma 4.2 agrees with difference quotients.
4. **Section 6, own program** (`sec6.py`, u_Sigma from elliptic integrals, 60 random pairs (q,k), tau from 0.1 to 3*10^5): H_* >= H_low (smallest relative margin 0.0019), n <= n_1, n <= n_2 (0.0038), the pointwise bound in Lemma 6.2 (slack at least 0.0008 U_*), (5.7) with the true n and H_* and the printed D (margin 0.20), and in Prop. 6.5 1/2-l >= 0.095 and 1/2-b >= 0.009.
5. **Exponents** (`expo.py`, 45 digits, evidence only): slopes of log C(E,t Sigma) for five pairs of small unions, divided by pi|E||Sigma|: between 0.29 and 0.88 (two intervals: 0.989, should be 1). For E = [0,1], sigma = 0.6, 0.4 and g = 0.5, 1, 2 the exponents are 0.56 pi, 0.55 pi, 0.56 pi; Theorem 1.2 gives 1.0 pi, 0.8 pi, 0.7 pi.
6. **Propositions 5.2 and 5.3** (`expo2.py`, evidence only): for three pairs (E, Sigma) the numerical exponents of sup |f^(t eta)|^2/E_t(f) at 12 points eta each, between t = 4 and 5, lie below l n on Sigma_2 (0.167 to 0.191, 0.096 to 0.200, 0.261 to 0.291) and below u + Y omega on Sigma_1.

## 6. Quotations, credits, formal points
* **[SI]** (`paper/abn-short-intervals/main.tex`, md5 e050b78308ead5c55a2c481b214df28e, final): Lemma 2.1, Theorem 1.3(c), Theorem 1.4 (word for word), Theorem 1.5(a),(b), Lemma 5.1(b) and its proof (pointwise convergence, Dini): as quoted, with the same hypotheses. kappa_{M,N} is the notation there. For two intervals of other ratios the question is called open there and in [TI, Section on what is not proved]: right.
* **[TI], [Iv]:** the statements in Section 1 (one interval; two equal intervals; 8 log 2 = 5.545) are the ones of the final papers. [DS1, Theorem 10] is described as in [TI].
* **[PS]** (sheet N131, md5 b606a4a7c92a1290bb2c2039fc398570): (a) in the list of special sets, the sketch (1)-(6), ``finite unions are enough'', ``not yet in a paper'': the sentences of Sections 1.1, 1.2 and 1.4 agree with it. The bound for the gaps in the sheet, pi(s1-s2)+2 sqrt((g+s1)(g+s2)) log cot(pi g/(4(g+s2))), is smaller than the bound of Theorem 1.2 on a grid of 602301 points (s2/s1 from 0.001 to 1, g/s1 from 1e-5 to 1e5; for very large g the two agree up to rounding), and in general by the next item: the sentence ``better for all lengths and distances'' is right.
* That the bound of the sheet is smaller is also proved in two lines: 2 sqrt((g+s1)(g+s2)) <= 2g+s1+s2, and with v = s2/(g+s2) log cot(pi(1-v)/4) = int_0^v (pi/2)/cos(pi u/2) du <= pi v/(2(1-v)) = pi s2/(2g), since cos(pi u/2) >= 1-u >= (1-u)^2.
* **Section 1.3**, ``for q = 2/5 it is false if k is small enough'': right. For k -> 0 H_* tends to 0.4527 and n to sqrt(0.24) = 0.4899.
* **Bibliographic data** of [AB], [BLM], [DS1], [EY], [Fuc], [Joh] agree with Crossref.
* **Formal points:** own build: 16 pages, no warnings, no overfull boxes, the same text as main.pdf; 13 references, all cited; author line, PDF data and acknowledgment as in the other papers.

## 7. Not checked
* The proofs in [SI], [TI], [Iv] were not read again (final papers); only the statements were compared.
* Not opened: [AS], [AB], [BLM], [DS1], [EY], [Fuc], [N93], [Ran], [Joh]. No step of a proof depends on them, except for Nazarov's theorem (2.2), the maximum principles in [Ran] and the arithmetic of [Joh]; the own certificate does not use the last one.
* Novelty of Theorem 1.3: one short search (comb domains, heights of slits, lengths of gaps); it gave papers on the Hill operator, see O1.
