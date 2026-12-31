Curated by Paata Ivanisvili

# Non-integer s: second derivations of Theorem 2(iii) and of the strips with s < d-s

Integrator, 30 December 2026, 22:57 PT. **Status: proved, given F1 to F4 below.** Read by nobody else. No new pair.
[T] = `constructor_P1_fixed_d_v2.md`, [A] = `constructor_A.md`, [BA] = `blind_reconstruction_A.md`. The numbers d_1(m), m=16,...,32, of [T] are 300, 180, 124, 104, 90, 82, 77, 73, 70, 68, 66, 65, 65, 64, 64, 64, 64; they do not increase.

**Why this note.** Theorem 2(iii) of [T] was not among the statements for the blind reader of [T]. The strips with s<d-s on the sheets N041 and N045 rest on one more use of the duality, which only the integrator has read.

## 1. What is used
* **F1** ([T], Theorem 2(i)). For integers 1<n<D and k=min(n,D-n): if k<=15 or D<=d_1(k), then (n,D) is positive. *Hostile audit and blind proof of [T].*
* **F2** ([A], Theorem 3(ii)). If (s',D) is positive, d<D are integers, j is real, 1<=j<=D-d and 1<s'-j<d, then (s'-j,d) is positive. *Hostile audit and blind proof of [A] ([BA], 6.1).*
* **F3** ([BA], Proposition 6.2). Let B' be a finite sum of monomials P^aQ^bR^c, symmetric in P and Q, with (A1) and with the linear conditions (M1), (M2) of [BA], Lemma 2.2, for the order s'. Let B' make (s',d+2) positive, 0<j<1 and 1<s'-j<d. Then (s'-j,d) is positive. *Proved by the blind reader of [A], without any duality; it was not among his statements. I read this proof line by line today and found no gap; of B' it uses only (A1), (A3), and the bounds for B' and dB'/dR that follow from (M1), (M2).*
* **F4** ([T], Proposition 7). For m=16,...,32 the form B_m satisfies (A1), and (A3) in dimension d_1(m); by [A], Lemma 3.1, it satisfies (A3) in every dimension D with m<D<=d_1(m). *Hostile audit and blind proof of [T].* B_m also satisfies (M1) and (M2): exact rational check for all 17 forms, `code_integrator_C/strips_check.py`, Part 1.

## 2. Two more dimensions
**Lemma.** Let s>1 be not an integer, d>s an integer, c=ceil(s), k=min(c+1,d+1-c).
(a) If k<=15 or d+2<=d_1(k), then (s,d) is positive.
(b) If 16<=c<=32 and d+2<=d_1(c), then (s,d) is positive.

*Proof.* (a) Let n=c+1, D=d+2 and j=n-s. Since c<=d, 1<n<D; and 1<j<2=D-d. As min(n,D-n)=k, (n,D) is positive by F1. F2 with s'=n gives (s,d).
(b) Let j=c-s, so 0<j<1. As c<=d<d+2<=d_1(c), B_c makes (c,d+2) positive by F4. F3 with s'=c gives (s,d). []

(a) is the argument of the blind reader of [T] for his statement T2(ii) (all d<=62). He used d<=62 only to get d+2<=64.

## 3. The strips of the sheets
Let k_0=min(s,d-s), M=ceil(k_0), 16<=M<=28 and d<=d_1(M)-2.
*s>d-s:* here c=d+1-M>=M, so k=min(c+1,M)=M, and (a) gives (s,d).
*s<d-s:* here c=M, and (b) gives (s,d). []
So the strips with s<d-s have a proof without the duality. (With (a) alone one gets only d<=d_1(M+1)-2 for them.)

## 4. Theorem 2(iii) of [T] for all real s
Let m be one of 16,...,32, d_1=d_1(m), and [s<=m-1 and d-s<=d_1-m] or [s<=d_1-m-1 and d-s<=m].
*s an integer.* In both cases d<=d_1-1 and min(s,d-s)<=m. Since d_1(.) does not increase, F1 applies.
*s not an integer.* Then d=c+floor(d-s). In the first case c<=m-1 and floor(d-s)<=d_1-m-1; in the second case c<=d_1-m-1 and floor(d-s)<=m-1. So d+2<=d_1 in both cases. Moreover k<=c+1<=m in the first case, and k<=d+1-c=floor(d-s)+1<=m in the second. So k<=15 or d+2<=d_1(m)<=d_1(k), and (a) applies. []

`strips_check.py`, Part 2, compares the regions for non-integer s and all d<=320 (51039 cases): (a) gives exactly Theorem 2(iii) and the pairs with k<=15; (a), (b) and the theorem for min(s,d-s)<=15 together give exactly the range on the sheets.

## 5. How independent these derivations are
| Strips | First derivation | Second derivation | Common to both |
|---|---|---|---|
| s>d-s | [T], Section 5: from (d_1-m,d_1), one step j=d_1-m-s, which may be long | (a): from the pair of integers (c+1,d+2), 1<j<2 | F2, and the positivity of the pairs of integers |
| s<d-s | duality ([A4], Theorem 8(a)) applied to the strip s>d-s | (b): from the form of order M itself, 0<j<1; no duality | the 17 forms |

For s>d-s every ingredient of the second derivation was proved by a blind reader; the few lines that join them are the integrator's. For s<d-s both derivations are the integrator's.
