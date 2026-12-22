Curated by Paata Ivanisvili

# First deep reading (A) of a claimed solution of N038: Fav(K_n) ~ C log n / n

VERSION 2, Tuesday 22 December 2026, 01:27 PT (first version Monday 23:56 PT). This version was written **before** the report of the second reader (`deep_check_N038_B.md`) was opened. Third-party sources only in /tmp.

Source: Y. Peng, H. Tang, Z. Zheng, *The exact asymptotic for the Favard length of the four-corner Cantor set*, Hexagon preprint 2612.01998v2 (14 December 2026, 28 pp.). PDF md5 1dc620ac1d02d62e36db3531f2af8f50, TeX source (zip) md5 aa31de2e886621b0f47a08d024c38ae5. Version 2 is the latest version; the file of version 1 is no longer offered. The certificates are not in the TeX source; they are only in a public repository with the formal files.

## Verdict on everything except Proposition 4.2

**VALID.** Sections 2-7 are a complete human-readable proof that Proposition 4.2 implies Theorem 1.1. I re-derived every formula; no gap found, no repair needed. No computation enters these sections.

**Proposition 4.2 (integrable bound for E_j/D_k on [c,1], c > 1/2): NOT PROVED BY THE TEXT.** Section 8 proves the analytic criteria completely, but the inequalities to which they are applied are only quoted from formal files, and for t near 3/4 and near 1 the argument is only sketched. By the rules of this project this is a GAP of the text, to be closed by an own argument.

| Statement | Verdict | What I checked |
|---|---|---|
| Section 2: sum over the shells, folding identity (2.7), coefficient | VALID | all formulas recomputed; L_{m+1}(s) = L_m(4s)/2 = 2s L_m(1/(4s)) for 0 < s <= 1/2; weights 8^{-j}; F_0, F_1 |
| (3.1), Lemma 3.1 (localized second moment) | VALID | re-derived; exponents d = log_4(8/3), c_0 = (3d-2)/2 = 0.0613; E_i = 1 + 2(D_0+...+D_{i-1}) also tested in exact arithmetic for i <= 4 |
| Lemma 4.1 (stopping) | VALID | re-derived with all constants |
| (4.4)-(4.6), (2.3) = estimates near t = 1/2 | VALID | re-derived; **no certificate** |
| Proposition 5.1, (5.2) covariance | VALID | pair identity re-derived, and tested in exact arithmetic (4 slopes, i, d <= 2); Jacobian s s' p^2/B; freezing error O(b^2 s'), boundary term O(b^3 (s'/b)^{1/2}) |
| Proposition 5.1, (5.3) third moment | VALID | coordinates (5.5), Jacobian, count of triples and factor 1/(16q) in (5.6) re-derived (and compared numerically with the brute-force third factorial moment for i <= 4); (5.8): 4^{eta+(1+eta)sigma} 3/4 = 0.856 < 1; prefix count (5.10); all exponents (d <= 64 T^{-3}, 4^{-29s/8192} <= 4^{-s/512}, n^{-12}) |
| Proposition 6.1 (Laplace transform) | VALID | (6.2)-(6.5) re-derived; delay r, cutoff chi, cancellation word by word; telescoping of 1/lambda |
| (6.6) flatness, (6.7) transfer, (2.4) | VALID | re-derived; order of limits n, then A, then delta |
| Lemma 7.1 (cubic estimate), (7.2), (2.5) | VALID, given Proposition 4.2 | nested events, plateau of phi, recursion for B_j; Paley-Zygmund constant d_0^2/(512K) |
| Section 8.1: D_j >= 3^{-j} p, (8.1) relative estimate, (8.3) transfer | VALID | re-derived; 4^{1-2d} = 9/16; (8.3) needs b <= m |
| Section 8.2: criterion (8.4), growth test, inverse-square test | VALID | re-derived; (8/7)^4 9/16 < 1; (2309/2000)^4 < 16/9 |
| Section 8.3: dual test (8.5) | VALID | re-derived (Jensen, change of variables) |
| Sections 8.4, 8.5: smoothed rates; past maxima; auxiliary digit laws | not accepted as a proof | sketch; the required inequalities are only in the formal files |
| Section 9: enclosure of the constant | VALID | own exact rational computation: 4.901667476774129078226... |

## Special point 1: where does the logarithm come from

Only from t = 1/2 + h with 1/n < h < b (and from its copies near 4^{-j}/2 after the change of scale (2.7)). Each dyadic shell of h gives (9/4) log 2. At other slopes with an interval as projection (t = 2/3, ...) D vanishes only like a power |t - t_0|^a with a < 1, so 1/D is integrable there. The hard slopes for the uniform bound are the exact-overlap slopes 3/4, 255/256, ..., and 1.

## Special point 2: where do constants depend on certificates

Only B_c and W_c in Proposition 4.2. They enter the uniform integrability (4.9) on [c,1], then (2.5), then the band estimate (2.6), hence the constant B in the upper bound and the existence of the limit. The constants b, H in (2.3) and everything in Sections 3-7 do not depend on a computation.

## Special point 3: order of magnitude only

For F_n <= B log n / n one needs only Section 2, Lemma 3.1, Lemma 4.1, (2.3), and one more estimate: int_c^1 E_{r+1}/D dt <= C r for r ~ log n. This is contained in Proposition 4.2. It cannot be avoided: P_n >= 1/E_n (Cauchy-Schwarz), so the upper bound implies int_c^1 n/E_n dt <= C log n. The neighbouring preprint arXiv:2612.32861 gives such a bound only with a power of log n. I see no proof without any computation.

**Own certificate for the ordinary slopes** (own program, exact integer arithmetic, written before the report of the second reader was opened): the dual test (8.5) with q = 2 and rate 2309/2000 holds for all u = 3t/(1+t) in [1.0104, 1.2855] and in [1.2859, 1.4990]; test functions: L_u^b(phi) rounded, 1 <= b <= 7; 777 parameter cells; about 5 minutes. For 1 < u <= 1.0104 the growth test is trivial, (1-24p) >= 7/8. So only the neighbourhoods 1.2855 <= u <= 1.2859 of t = 3/4 and 1.4990 <= u <= 1.5 of t = 1 need another argument.

## Next

1. Check of the proof of Proposition 4.2 by the second reader (his Section 4), with an own program.
2. Final verdict.
