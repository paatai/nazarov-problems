Curated by Paata Ivanisvili

# Short components of T cost nothing: a layered bound for A(S,T), every S (constructor Z, 31 December 2026)

**Status.** By hand, level of the limit problem; built on M2's Theorem 4 (fresh_M2/NOTE_M2.md) and on the mass balance of M, E, D, M2. Checked by me only. The constants in Section 3 are numerical (hill climbing: lower bounds of a supremum). (FC) is NOT proved here, and a constant < 1.765 for ALL T is NOT proved here either; Section 4 says what is missing.

## 0. Notation
T = union of N intervals T_j, S any finite union. |D| = (-d^2/dx^2)^{1/2}; U_V: |D|U_V = 1 on V, 0 off V; U_V <= |V|/2 (one-interval theorem). For x in R let W_j(x) >= 0 be the largest level lim (1/(2 pi t))log|F_j(x)|^2 of the part F_j in PW_{tT_j} of F = Sum F_j, over F in PW_{tT} with norm <= 1 in L^2(R minus S). |D|W_j <= |T_j|. A(S,T) <= max_j W_j(x_0). M = max_j W_j, Z = {x not in S: M(x) > 0}. Lambda = sum of all N levels at x (level of the Gram determinant).
*Mass balance (B)* [M2 4(d), D 04:11 (3), E 04:09]: |D|Lambda <= |T| on S, and off S |D|Lambda <= -(sum of the gaps of T that are bridged at x); a gap c is bridged if some partial sum F_{<c} has a positive level at x. Since int|D|Lambda = 0: **int_{R minus S}(sum of the bridged gaps)dx <= |S||T|.**

## 1. Theorem L
l_1 >= l_2 >= ... >= l_N: lengths of the components, T_1, T_2, ... in this order. g^(k) := the smallest total gap length between two neighbours among the k longest components (shorter components in between are ignored).
**Theorem L.** For every finite union S
 **(1.1) 2A(S,T) <= l_1|S|+Sum_{k>=2} l_kz_k for some z_k >= 0 with Sum_k g^(k)z_k <= |S||T|; in particular 2A(S,T) <= l_1|S|+|S||T| max_{k>=2} l_k/g^(k).**
For N = 2 the last term may be halved (E, M2: |Z| <= |S||T|/(2g)).
*Proof.* (1) Let x be in Z. For a function that attains M(x) the parts of level M(x) cancel each other (F = O(1) at x). Order all parts that can have level M(x) by frequency and cut the row at every gap over which all partial sums have a level < M(x); in every block so obtained at least two parts have level M(x), and all gaps inside a block are bridged. K(x) := the smallest k such that one block contains two parts with index <= k. Then W_{K(x)}(x) = M(x), and at x all gaps between two of the k longest components are bridged, k = K(x); their sum is >= g^(k).
(2) V_1 := S, V_k := S u {x in Z: K(x) <= k}; V_N = S u Z. *Claim:* W_j <= Sum_{k>=j}(l_k-l_{k+1})U_{V_k}, l_{N+1} := 0. Induction from j = N down to j = 1. D_j := left side - right side. On V_j we have |D|U_{V_k} = 1 for all k >= j, so |D|D_j <= l_j-Sum_{k>=j}(l_k-l_{k+1}) = 0. Off V_j: if x is not in Z, W_j(x) = 0; if x is in Z, K := K(x) > j and W_j(x) <= M(x) = W_K(x) <= Sum_{k>=K}(l_k-l_{k+1})U_{V_k}(x) by the induction hypothesis. So D_j <= 0 off V_j, and by the maximum principle everywhere.
(3) With z_k := |{x in Z: K(x) = k}|, |V_k| = |S|+z_2+...+z_k: 2A <= 2max_jW_j(x_0) <= Sum_k(l_k-l_{k+1})|V_k| = l_1|S|+Sum_{k>=2}l_kz_k. (4) (B) and (1): Sum g^(k)z_k <= |S||T|. QED
**Corollary (dust).** T = J u R, R = N-1 components of length <= del, all gaps >= d: 2A <= (|J|+del|T|/d)|S|. For del -> 0 the exponent is that of the interval J, whatever the number and the positions of the short components.
**Block budgets.** For a block I of consecutive components let z_I = measure of the x off S at which the gaps at the two ends of I are not bridged and some gap inside I is. The same argument for the determinant level of the components in I (its |D| is <= |T_I| everywhere, <= -(bridged gaps inside I) at such x, <= 0 where no gap in or at I is bridged) gives int_{such x}(bridged gaps inside I)dx <= |T_I|(|S|+|{x: a gap at an end of I is bridged}|). So ghosts inside a cluster of small measure have a small budget.

## 2. Filling, and M's inequality
A(S,T) <= A(S,T') for T' containing T. M (line_M/M_FINAL.md): 2A(S,T) <= (8hcap T)^{1/2}theta(1+zeta(T))|S|, zeta = min{|T|/min gap, Sum_k(h_k^- +h_k^+)/(2g_k)}, |T|/(2g) for N = 2. So with
 Phi(T) := min over T' = T with some gaps closed of min{l_1'+|T'|max_k l_k'/g'^(k), (8hcap T')^{1/2}theta(1+zeta(T'))}/|T|: **2A(S,T) <= Phi(T)|S||T| for every S.**

## 3. Constants [numerical]
c_N = sup of Phi over all T with N components (hill climbing, about 10^4 to 10^6 evaluations each):
| N | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| c_N >= | 1.199 | 1.331 | 1.434 | 1.457 | 1.491 | 1.500 | 1.475 (not converged) |
(M's inequality with filling alone: 1.29, 1.48, 1.59, 1.67 for N = 2, ..., 5.) Extremal sets: one long interval (.85 to .92 of the measure) and a few pieces of .01 to .06 at distances .05 to .3.

## 4. What is missing for a bound below 1.765 for ALL T
sup_N c_N is probably NOT finite with (1.1) and M alone: take one long interval and, next to it, a cluster of small measure m with a Cantor structure of many levels (gap = 1/3 of the block at every level). Filling costs m(7/6)^levels, l_k/g^(k) stays near 3, and hcap does not see the cluster. This needs about 10^5 or more components. The block budgets of Section 1 are made for this case: ghosts that live inside the cluster have the budget m|S|, so they cost at most about 3m; ghosts that connect the cluster with the long interval J at a point x have at least the gap length between J and the part of the cluster that takes part. *To do:* one multi-scale estimate of the linear program {(B) + all block budgets} for every T; deep hierarchies in the whole of T are covered by M (beta^2 falls by a factor of about 1/2 per level, theta^2 grows linearly). I expect a constant near 1.5.
Programs: line_DET/code/Z/fill.py, fill5.py, fill6.py, fill7.py (constants), fill3.py, fill4.py (linear programs over the sets of bridged gaps).
