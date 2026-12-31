Curated by Paata Ivanisvili

# Statements without hints (constructor P1, third text): positive pairs in fixed dimensions

Definition of "positive pair (s,d)" with (A1), (A2), (A3): Section 1 of targets/riesz-null-forms-integer/constructor_A.md. May be used: constructor_A.md, constructor_A4.md of that folder (audited), and that (s,d) is positive if s>1 and s<=15 or d-s<=15 (constructor_P1_order15.md).

| m | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d_1(m) | 300 | 180 | 124 | 104 | 90 | 82 | 77 | 73 | 70 | 68 | 66 | 65 | 65 | 64 | 64 | 64 | 64 |

T1. The pairs (m,d_1(m)) and (d_1(m)-m,d_1(m)) are positive for m=16,...,32. (The coefficients of explicit kernels for the pairs (m,d_1(m)) are in code_P1/fixed_d/f{m}_{d_1}.json: a list of [k,u,v,beta], kernel B=VL, L=sum beta (D/(PQ))^k (P^{u-H}Q^{v-H}-P^{v-H}Q^{u-H})R^{1-u-v}, H=(m+1)/2, D=(P+Q-R)^2-4PQ, V=P d_P-Q d_Q+(P-Q)d_R. A second reader should verify (A1), (A2), (A3) for them with own programs.)

T2. (i) If 1<n<d are integers and min(n,d-n)=m with m<=15 or d<=d_1(m), then (n,d) is positive; in particular for all 1<n<d<=64. (ii) (s,d) is positive for all real s and integers d with 1<s<d<=62.

Consequences (Theorem 2 of constructor_A.md): N050 for all integers n, d with 1<n<d<=64; N045 for all non-integer s>1, s<d<=62.
