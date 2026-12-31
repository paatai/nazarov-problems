Curated by Paata Ivanisvili

# N213, line A, large p: report of the hostile auditor

Target: n213_P4_audit_version/LARGEP_constructor_A.md (md5 ceab187f6d36f7f5b2c3b2cee5faac06, "the text"). No blind report and no other audit of this target was opened. Notation as in the text; Q(f) = E abs(f)^{p-2}f Nf / E abs(f)^p.

## 0. Verdicts
| Statement | Verdict |
|---|---|
| Lemma 1 (contraction of e^{-zN} on complex L^r in the sector, also l^2-valued) | VALID (known: Liskevich-Perelmuter 1995, Corollary 3.2) |
| Lemma 2 (harmonic majorant in the sector) | VALID (F2, cosmetic) |
| Lemma 3 (Phi(s) >= E R^2-3s E R NR) | VALID (F1, cosmetic: one trivial case is not mentioned) |
| Theorem 8: Q(f) >= (2/(17p)) d^{1-1/p}, all p >= 2, n >= d >= 1, f real in T_d; decay of e^{-tN}f | VALID, with the stated constants |
| Theorem 8: p >= log d: Q(f) >= d/(24p) | VALID, with the stated constant |
| Remark (i) (order d/p optimal), Remark (ii) (exponents) | VALID; references are missing (F4), wording of (ii) (F5) |
| Complex or Hilbert valued f | not claimed in the text; TRUE with the same constants (F3, proof written out) |

No gap was found.

## 1. Table: step - what I checked - result
| Step | What I checked | Result |
|---|---|---|
| Lemma 1, formula for a*-b* | derivative of abs(v)^{r-2}v along b+th; h conj(a*-b*) = int abs(v)^{r-2}abs(h)^2[r/2+((r-2)/2)zeta], abs(zeta) = 1; angle arcsin(abs(r-2)/r); equals arctan(abs(r-2)/(2(r-1)^{1/2})) | correct, 1 < r < oo |
| Lemma 1, l^2 | omega_1a_1+omega_2a_2 is complex Gaussian with variance abs(a_1)^2+abs(a_2)^2 | correct |
| Lemma 2, inner disc | pi cot(psi) <= pi/3^{1/2} for psi >= pi/3; abs(w) < e^{-pi/3^{1/2}} is contained in the image of the sector; Schwarz lemma for a zero of order d | correct |
| Lemma 2, barrier | H = Re z^a vanishes on both rays (a psi = pi/2); on Re z = rho_0: H = rho_0^a cos(a theta)/cos(theta)^a <= rho_0^a; vertex: bounded, limit 0; e^{-z} may wind around 0 many times, this does no harm (composition) | correct |
| Lemma 3, exponents | f_+ = R_+^{2/p}, A_+ = R_+^{1-1/p}, f_+A_+ = R_+^{1+1/p}, f_+A_+^2 = R_+^2: delta = 1/p | correct |
| Lemma 3, (1) | symmetric positive kernel; 1-e^{-sm} <= sm | correct |
| Lemma 3, mixed terms | (P_sA)^2 <= P_s(A^2); Young with exponents p, p'; ordered pairs: E R(1-P_s)R >= E'(alpha+beta)^2 | correct |
| zero of order d | the coefficient of w^m is E f times a polynomial of degree <= m; no antiholomorphic factor: H contains squares, not moduli | correct |
| abs(H) <= 1 | Hoelder with p, p'; A_+^2+A_-^2 = abs(f)^{p-1}; r = 2p' in (2,4], 1-2/r = 1/p, psi = pi/2-arcsin(1/p) >= pi/3 | correct |
| choice of s | s = 1/(6k); excluded case 6k rho_0 < 1: 1/2 < H(rho_0) <= e^{-d}; (6 rho_0k)^a >= d/log 2 | correct |
| constants | 6 rho_0 = 16.8828 < 17; arcsin x <= pi x/2; 4(p-1)/p^2 >= 2/p; 2/(17e) = .04328 > 1/24 = .04167 | correct |
| semigroup | derivative of norm(f_t)_p^p; T_d invariant; the factor p cancels | correct |

*Order of the constants:* p -> psi, a, r -> rho_0 (absolute) -> k -> s = 1/(6k). No hidden dependence on n, d, f.

## 2. Issues and exact text
**F1 (cosmetic; Lemma 3).** The step "(E f_+A_+P_sA_+)^2/X >= (X-sE_+)^2/X", E_+ = E R_+NR_+, needs X >= sE_+. *Add:* "if X < sE_+ (or X = 0), the inequality E f_+(P_sA_+)^2 >= X-2sE_+ is trivial, because the left side is >= 0."
**F2 (cosmetic; Lemma 2).** The point w = 0 does not belong to Omega (it is not of the form e^{-z}). *Add:* "abs(h) <= 1 on Omega implies abs(h) <= 1 on the closure, in particular on the disc abs(w) <= r_0, by continuity."
**F3 (extension; recommended).** *Text:* "Theorem 8 holds with the same constants for functions with values in a real or complex Hilbert space, with Re E<abs(f)^{p-2}f,Nf> on the left. Indeed f has finitely many values; let v be a standard Gaussian vector in their real span, and f_v = <f,v> (real scalar product), which is a real function in T_d. For vectors w, w' we have E_v abs(<w,v>)^{p-2}<w,v><w',v> = c_p abs(w)^{p-2}<w,w'> with c_p = E abs(g)^p, g standard Gaussian. Integrate the inequality for f_v over v and divide by c_p." (This is the argument of Heilman-Mossel-Oleszkiewicz, Remark 3.1.)
**F4 (credit).** (a) Lemma 1: V. A. Liskevich, M. A. Perelmuter, Proc. Amer. Math. Soc. 123 (1995), Corollary 3.2. (b) The scheme "pairing of f_t with a dual function, lower bound 1-CsE at a time s ~ 1/E, zero of order d at w = 0, maximum principle in a sector with vertex 1 that is almost a half-plane" is the second proof in Section 6 of the preprint of B. Cortooms ([Cort26] on the sheet). New in the text is the dual function itself, abs(f)^{p-1}sgn f = A_+^2-A_-^2 without cutting to low degree, and that the two factors are controlled on L^{2p'} in the large sector. (c) Remark (i): for d = 1 this is Remark 3.4 of Heilman-Mossel-Oleszkiewicz; for fixed p and d -> oo [Cort26, Theorem 5] gives the better upper bound 2/p+o(1). The example of the text is still useful, since it holds for all p and d.
**F5 (wording; Remark (ii)).** "For fixed p the known bounds with powers of log d are better when d is large" is true, but only for very large d. The new bound is larger than the explicit bound (p-1)d/(256p^2(1+[log_2 d])^2) of Cortooms for every p >= 2 and all d <= 2^{31}; for p = 3 up to about 2^{50}, for p = 4 up to about 2^{70}. For p >= log d the gain is at least 11(1+[log_2 d])^2.
**F6 (optional).** The factor log 2 is thrown away: (6 rho_0k)^a >= d/log 2 gives 13.3 in place of 17 for all p >= 2.

## 3. The deciding points in my own words
1. *Factorisation.* With f* = abs(f)^{p-1}sgn f, E f f* = 1. Instead of E(e^{-sN}f)f*, which is controlled only in the L^p-sector of half-angle pi/2-arcsin(1-2/p), one takes H(z) = E f[(e^{-zN}A_+)^2-(e^{-zN}A_-)^2]. Its value at z = 0 is the same, it is holomorphic, products of levels i and j have level <= i+j, so the zero of order d at w = 0 is kept, and the factors lie in L^{2p'}, 2p' -> 2: half-angle pi/2-arcsin(1/p).
2. *Price at s.* H(s) >= 1-3sk with k = E R NR and no dependence on p, because all three products that occur are of the form a^{1+x}b^{1-x} and are compared with (a-b)^2 or (a+b)^2.
3. *Gain.* In a sector of half-angle psi the zero of order d forces abs(H(s)) <= exp(-d(s/rho_0)^{pi/(2psi)}). At s ~ 1/k this gives k >= c d^{2psi/pi}, and 2psi/pi = 1-(2/pi)arcsin(1/p) >= 1-1/p; for p >= log d the loss d^{1/p} is at most e.

## 4. Numerical tests (programs in n213_LARGEP_audit_hostile_code)
| Test | Result |
|---|---|
| every intermediate inequality (Lemma 1 scalar and l^2-valued, abs(H) <= 1 on and inside the sector, Lemma 2, Lemma 3, two-point inequality), n = 3 to 6, all d, p = 2 to 25, random and extremal f | no violation |
| min of Q over all of T_d, n <= 6, p = 2.5, 4, 8, 30 | at least 20.7 times the bound (2/(17p))d^{1-1/p} |
| min of Q over symmetric functions, n = 60, 150, 400, d up to 80, p = 3 to 40 (tail condition exact to 10^{-16}) | at least 20.3 times the bound; Q p/d between 2.14 and 4.2; for p >= log d: Q >= 51 times d/(24p) |
| one factor of the example in Remark (i) on the cube with m = 100, 10^4, 10^6 variables | tends to 4(p-1)/p^2 (p = 3: .8891; p = 8: .4384) |
| averaging identity of F3 | confirmed by simulation (0.3 %) |
A first run with symmetric functions gave negative values of Q for n = 150, d = 30; this was my error (unstable recursion for Krawtchouk polynomials of high degree). The second program uses N as a difference operator.

## 5. Comparison with the sheet N213
- *New:* for every p >= 2 the conjectured inequality holds with c = 1/(24p) for all levels d <= e^p and all n. The order 1/p is optimal (Remark (i)). Before, the best rate for these p, d was (p-1)d/(256p^2(1+[log_2 d])^2) (Cortooms), for 2 < p <= 4 c d/log(ed) (item (ix)); a rate without logarithm was known only in special cases (d = 1; values in {-1,0,1}, Heilman-Mossel-Oleszkiewicz, Theorem 1.3; narrow spectra; levels d >= theta n for p = 6, 10, 14, ...). I found no source with the new statement (short search).
- *Powers of d for fixed p:* the exponent 1-(2/pi)arcsin(1/p) is larger than the exponent 2-alpha_p = 1-(2/pi)arcsin(1-2/p) of (1.5) on the sheet exactly for p > 3, and larger than Meyer's 1/2 for all p >= 2 (at p = 2 it is 2/3, where the truth is 1).
- *Unchanged:* the conjecture for fixed p > 2 and d -> oo stays open; for d larger than e^p a logarithm (or the power d^{1/p}) is still lost.
- The theorem and its proof hold also in Gauss space (Hermite levels are additive in the same sense); there the full rate is known already (item (xii)).

## Working log
- 15:54 PST: all lines recomputed by hand: Lemmas 1, 2, 3, the proof of Theorem 8 and the constants (6 rho_0 = 16.883 < 17, 2/(17e) = .04328 > 1/24) are correct. Every intermediate inequality tested on random and on extremal f (n <= 6, p from 2 to 25): no violation.
- 15:57 PST: extremal search: n <= 6 all functions, symmetric functions up to n = 400, d = 80, p from 2.5 to 40: the smallest quotient found is always at least 20 times the bound of the theorem; Q p/d lies between 2.1 and 4.6 for extremal f with d < n. No violation. Literature checked: Lemma 1 is Corollary 3.2 of Liskevich-Perelmuter (1995); the maximum principle in a sector with vertex 1 is also in Section 6 of the preprint of Cortooms (to be credited).
- 15:58 PST: report complete.
- 15:58 PST: re-read, two sentences made exact. FINAL.
