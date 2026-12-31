Curated by Paata Ivanisvili

# Blind reconstruction, level 1: pairs of finite unions of intervals, one of them with large gaps

Notation. F^(w) = int F(x) exp(-2 pi i w x) dx. S and T are finite unions of bounded intervals (their components), PW_T = {F in L^2(R): F^ = 0 off T}, tT = {t w: w in T}.
eps(S,T) = min{ int_{R\S} |F|^2 / int_R |F|^2 : F in PW_T, F not 0 } > 0.
A(S,T) = limsup_{t -> oo} (1/(2 pi t)) log(1/eps(S,tT)).
For two intervals A(S,T) = |S||T|/2.

**You may use:** (1) the known one-interval theorem: if T (or S) is an interval, then A(S,T) <= |S||T|/2, also in its potential form: if T is an interval and S a finite union, then A(S,T) = |T| max u_S, where u_S = 0 off S is the function on R with (-d^2/dx^2)^{1/2} u_S = 1 on S, and u_S <= |S|/2. (2) Compactness of families of subharmonic functions that are bounded above on compact sets. (3) A(S,T) = A(T,S).

**Theorem 1.** Let l_1 >= l_2 >= ... >= l_N be the lengths of the components of T, N >= 2, |T| = l_1+...+l_N, and let g > 0 be the length of the smallest gap of T (the gaps between neighbouring components). Then for EVERY finite union S
 2A(S,T)/(|S||T|) <= l_1/|T| + l_2/g,
and for N = 2 even 2A(S,T)/(|S||T|) <= l_1/|T| + l_2/(2g).
Consequence: if every gap of T is at least |T| (for N = 2: at least |T|/2), then A(S,T) <= |S||T|/2 for every finite union S, for any number and any lengths of the components of S and T. The same holds with S and T exchanged.

**Theorem 2 (comparison theorem).** Let |D| = (-d^2/dx^2)^{1/2} on R, that is |D|f(x) = (1/pi) p.v. int (f(x)-f(y))/(x-y)^2 dy. Let S be a finite union of bounded intervals, f >= 0 continuous on R, f = 0 off S, piecewise analytic in S and constant on no interval of {f > 0}, f = O(dist^{1/2}) at the ends of S. Let tau > 0 and
 int_{f > s} |D|f dx <= tau |{f > s}| for every s > 0.
Then max f <= tau |S|/2.

Task: prove or disprove each statement. Say for each one: PROVED / PROVED WITH CHANGES / NOT PROVED / FALSE. If a constant in Theorem 1 comes out different, give yours, and say what remains of the consequence.
