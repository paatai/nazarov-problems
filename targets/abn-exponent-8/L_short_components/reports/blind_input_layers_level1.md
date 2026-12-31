Curated by Paata Ivanisvili

# Blind reconstruction, level 1: short components of T cost nothing

Notation. F^(w) = int F(x) exp(-2 pi i w x) dx. S and T are finite unions of bounded intervals (their components), PW_T = {F in L^2(R): F^ = 0 off T}, tT = {t w: w in T}.
eps(S,T) = min{ int_{R\S} |F|^2 / int_R |F|^2 : F in PW_T, F not 0 } > 0.
A(S,T) = limsup_{t -> oo} (1/(2 pi t)) log(1/eps(S,tT)).
For two intervals A(S,T) = |S||T|/2.

**You may use:** (1) the known one-interval theorem in its potential form: if T is an interval and S a finite union, then A(S,T) = |T| max u_S, where u_S = 0 off S is the function on R with (-d^2/dx^2)^{1/2} u_S = 1 on S, and u_S <= |S|/2. (2) Compactness of families of subharmonic functions that are bounded above on compact sets.

**Theorem L.** Let T_1, T_2, ..., T_N (N >= 2) be the components of T in the order of their lengths l_1 >= l_2 >= ... >= l_N. For 2 <= k <= N let g^(k) > 0 be the smallest total length of gaps of T between two neighbours among the k longest components T_1, ..., T_k (the shorter components that lie between them are ignored: only the lengths of the gaps of T between the two neighbours are added up). Then for EVERY finite union S
 2A(S,T) <= l_1|S| + |S||T| max_{2 <= k <= N} l_k/g^(k).
Consequences: (a) if l_k|T| <= (|T|-l_1) g^(k) for all k = 2, ..., N, then A(S,T) <= |S||T|/2 for every finite union S. (b) If T = J u R, J an interval, R a union of any number of intervals of length at most del, all gaps of T at least d, then 2A(S,T) <= (|J| + del|T|/d)|S| for every finite union S.
(For N = 2 the last term may even be halved.)

Task: prove or disprove. Say for each statement: PROVED / PROVED WITH CHANGES / NOT PROVED / FALSE. If a constant comes out different, give yours, and say what remains of the consequences.
