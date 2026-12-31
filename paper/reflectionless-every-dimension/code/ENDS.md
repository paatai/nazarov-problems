Curated by Paata Ivanisvili

# The three ends: the error constants of the two programs

This file belongs to Sections 8.4 and 8.5 of the paper. It contains the derivation of the constants with which the programs treat the neighbourhoods of e_1, of 0 and of infinity. The text was written by the first paper auditor, who derived all constants again; the second paper auditor derived them independently.

**Notation** of the paper, for the limit values (7.2): X = |y-e_1|^2, W = |y|^2, rho = |y_perp|. For a ring zeta: D = D(y,zeta), T = T(zeta), and w is its weight. g_2 = (1-q)/(2q) = n_0/(4q). In case (A) H = 2qk, and L_H is a Lipschitz constant of H near 0. "Part 1" of S_j is the part with K_0, "part 2" the part with k. By (7.7)

    -1/2 + p/(2q) - 2 g_2 = 0.                                             (*)

All sums over rings contain the weights of the file for the exponent s. The programs evaluate all expressions with interval (or ball) arithmetic for all s in a part of the interval.

## 1. First program (`ends.h`, `endsB.h`)

2^m is the size of the square: m = -24 near e_1, m = -30 near 0 in case (A); m = -34 and m = -40 in case (B); m = 27 at infinity.

### Near e_1 (mode X): max(|y_1-1|, rho) <= 2^m

Let d = |y-e_1| <= r = sqrt(2) 2^m. Then

    X^q S = L_1 + X^(q-p) B(y) + X^q R(y),

where B collects all terms with the factor X^(-p), those of (S3) and of G_0 included. B is smooth, and B(e_1) = 0 by (*). So |B| <= d G_1 + d^2 G_2, where G_1 and G_2 bound |dB/dy_1| and |dB/d(rho^2)| on the square. R is bounded there, |R| <= Q. As q-p = -n_0 and n_0 = s-1,

    X^q S >= L_1 - r^(3-2s) (G_1 + r G_2) - r^(3-s) Q,

and in case (B) one subtracts also max(kappa_1,0) sup|y|^delta r^(s-1). In the paper G_1 and G_2 are called b_1 and b_2.

### At infinity (mode I): max(|y_1|, rho) >= 2^m

Let a = 2^(-m). For a ring let u = a|zeta|, d = 2u+u^2, x = 2a+a^2. Then |D^2/W-1| <= d and |X/W-1| <= x. All these numbers are below 0.003, so that the factor 1.1 bounds all powers that occur. The result is W^q S >= L_infinity - (R1+...+R7) with

- R1 = sum |w| T^(-p) (0.55 t_1 + 2 g_2 t_2), t_1 = 1.1 (x+d+(u+a)^2), t_2 = 1.1 q (d+x): the terms with T^(-p), after the cancellation (*). (0.55 * 1.1 = 0.605 and 2 g_2 * 1.1 q = 0.55 n_0; this is the bound in Section 8.4.)
- R2 = 1.1 a^(2n_0) sum |w| ((0.6+p/(2q)) 1.1 a^(2q) + 2 g_2 T^(-q)): the terms with X^(-p).
- R3: the factor k(y) <= 1.1 sum C_i W^(-lambda) of part 2.
- R4: D^(-2 lambda) in place of W^(-lambda) in part 2, relative error 1.1 lambda d.
- R5: the tail (S3). The terms with X^(-p) give |w_T| T_0^(1-q) 1.1 a^(2n_0)/q; in part 2 there is a relative error 3a. In case (B), where w_T may be negative, there are two more terms: |w_T| T_0^q 1.1 a^2 from X^(-q)-(X+T_0)^(-q), and |w_T| T_0 1.1^2 (sum C_i) a^(2 lambda) from k(y).
- R6 = 1.1 g_0 n_0 a^(s/2) + g_1 a^(l') sum C_i tau_i^(-lambda) for G_0 and k^#, with l' = s/2 in case (A) and l' = 1-s/2 in case (B).
- R7: X in place of W in the terms with kappa_0 and kappa_1.

### Near 0 (mode O): max(|y_1|, rho) <= 2^m

Let b = sqrt(2) 2^m. For the rings (0,h) of the tail (S2)

    X-T = -2y_1+W-h^2,   |(X-T)^2-4y_1^2| <= 4.01 D^3,   X^(-p)-T^(-p) = -p z^(-p-1) (X-T)  with |z-1| <= 2.01 D.

*Case (A).* This gives |2A(y,(0,h)) - omega(y,h)| <= c_2 D^(1-2q) + 4.1 g_2 with c_2 = 13.2+1.9+L_H/q; 13.2 belongs to the first term of K_0, 1.9 to the second one, and 4.1 g_2 to the third one. As D >= h, a_*+1-2q = 1-s/2 and |omega| <= c_0 D^(-2q) with c_0 = 2p+(p+H(0))/q,

    | |y|^(s/2) S - L(y) | <= b^(s/2) (c_3+c_5+M) + Delta,
    c_3 = w_a ( c_2 h_0^(1-s/2)/(1-r^(1-s/2)) + 4.1 g_2 h_0^(a_*)/(1-r^(a_*)) ),
    c_5 = w_a c_0 h_0^(-s/2) r^(s/2)/(1-r^(s/2))      (the rings with i < 0, which are missing in S).

M encloses all other terms of S on the square. Delta = sum C_i |f_i^(-lambda)-1|, where f_i runs through (1+[-1,1]|a_i|b)^2 + [0,(a_i^2+tau_i)b^2]; this is the variation of |y|^(s/2) k^#. The function L is evaluated on 1/2 <= max(|y_1|,rho)/h_0 <= 1. This set contains a full period, because r > 1/2. The sum over i is cut at -70 and 45, and the remainders are bounded by geometric series.

*Case (B), g_1 > 0.* Let c = 1-s/2, and let L_k be a Lipschitz constant of k near 0. Then

    | |y|^(s/2) S - L(y) | <= b^c (E_1+E_2+M_2) + b^(s-1) E_3 + b^(s/2) ( M + 4.2 g_2 w_a h_0^(a_*)/(1-r^(a_*)) ) + g_1 Delta,
    E_1 = 2 w_a L_k h_0^(s/2)/(1-r^(s/2))             (|k(y)+k(0,h)-2k(0)| <= 2 L_k D),
    E_2 = 2 w_a k(0) h_0^(-c) r^c/(1-r^c)             (the rings with i < 0),
    E_3 = 1.1 w_a (2p+p/q) ( 1/(1-r^(a_*)) + 1/(1-r^c) )   (part 1 of the tail).

M and M_2 enclose part 1 and part 2 of all other terms. Here L depends on |y| only.

*Case (B), g_1 = 0.* |y|^(s-1) S >= inf M_2 - b^(s-1) sup M.

## 2. Second program (`limits.cpp`, `limits2.cpp`; logs `log_limits.txt`, `log_limits2.txt`, `log_period_near_0.txt`, `log_period2.txt`)

The program bounds F = N S_j^- from below, where N is the normalizing factor. In S_j^- part 2 of (S3) is estimated as in Section 8.3, and the rings (0,h_i) of (S2) with i >= 99 (in case (B) near 0: i >= 131) are omitted.

### Omitted rings

h_99 < 1.1e-25 and h_131 < 1e-32. For |y-e_1| >= 1/2 we have |K_0(y,(0,h))| <= 62|y|^(-2q)+1.1; one uses X >= 1/4, |X-T| <= 3 max(D,D^2) and |X^(-p)-T^(-p)| <= 26|X-T|. For |y-e_1| <= 0.51 we have X^q |K_0| <= 6 X^(1-s). Part 2 is at most 0.3|y|^(-2q) in case (A), and at most 0.034 |y|^delta h^delta |y|^(-2 lambda) in case (B). With the weights 2 w_a h_i^(a_*) the sum over the omitted i changes F by less than 2e-9 in all regions. As F >= 1e-7 on every box, S_j > 0 there.

### Near e_1: d = |y-e_1| <= r_1, r_1 = e^(-46.0625) in case (A), e^(-100) in case (B)

For X <= 1e-10 T the factor of X^(-p) in K_0(y,zeta) is at most 1.6 (X/T)^(1/2) T^(-q) by (*). So

    X^q S >= L_1 - 3.21 r_1^(3-2s) sum |w| T^(-q-1/2) - 1e-6.

The last number contains G_0 (1.1 n_0 l r_1^(3-2s)), part 2, k^#, the term with kappa_1 and the terms (X/T)^q. Both error terms are in the logs.

### At infinity: |y| >= e^(23.0625) in case (A), e^40 in case (B)

The terms with T^(-p) are at most 3.3 X^(-1/2) sum |w| T^(1/2-p), those with X^(-p) at most 0.26 X^(1-s) sum |w| T^(-q). In part 2 the relative error is at most 3(1+T^(1/2))/|y|, and k(y) = O(|y|^(-2 lambda)). G_0 and k^# are O(|y|^(-s/2)) after the normalization, in case (B) k^# is O(|y|^(-(1-s/2))). Together X^q S >= L_infinity - 1e-6. (In `log_limits.txt` L_infinity is given without the positive term of (S3).)

### Near 0, g_1 > 0

Let v_0 = 1.66e-12, r_0 = e^(-27.6875), r_0' = e^(-27.125) in case (A), and v_0 = 1e-17, r_0 = e^(-40), r_0' = e^(-39.4375) in case (B). So r_0' < v_0 and r_0'/r_0 = 1.755 > 1/r.

1. For |y| <= v_0 we have | |y|^(s/2) S - L(y) | <= E_0 with E_0 = 1.4e-6 in case (A), and E_0 = 2e-5, 3e-5, 2e-4 for the files `_a`, `_b`, `_i` in case (B). E_0 is the sum of four parts:
   - the rings with i < 0: 2.4 w_a (v_0/h_0)^(s/2) r^(s/2)/(1-r^(s/2)) in case (A), 2 w_a k(0) (v_0/h_0)^(1-s/2) r^(1-s/2)/(1-r^(1-s/2)) in case (B);
   - the difference of 2A(y,(0,h)) and omega(y,h) as in Section 1, in case (B) also part 1 of the tail, 18.4 w_a v_0^(s-1);
   - all other terms of part 1, G_0 and phi: C v_0^(s/2) with C <= 72 in case (A) and C <= 106 in case (B);
   - all other terms of part 2 in case (B): (C_B+|kappa_1|+0.1) 1.01 v_0^(1-s/2).

   C and C_B are enclosures of sums of absolute values (C_rest, C_K, C_B in the logs).
2. On r_0 <= |y| <= r_0' the program finds |y|^(s/2) S >= mu with boxes: mu = 5e-4 in case (A); mu = 0.00045, 0.0263, 0.7005 for B2_a, B2_b, B2_i and mu = 0.00195, 0.0385, 0.7205 for B3_a, B3_b, B3_i.
3. For 0 < |y| <= r_0 choose i with r_0 <= |y*| <= r_0', y* = r^(-i) y. As L(y) = L(y*), |y|^(s/2) S(y) >= L(y*) - E_0 >= mu - 2 E_0 - 2e-9 > 0.

### Near 0, g_1 = 0 (files B2_0, B3_0): |y| <= e^(-40)

|y|^(s-1) S >= L_0 - 22 |y|^(s-1) - 1e-6 > 2.9.

More details on the second program are in the report of its author, `blind_reconstruction_H.md`, Section 4.4, and `blind_reconstruction_H2.md`, Section 4.3, in the folder `targets/riesz-reflectionless-all-dimensions` of the same repository.
