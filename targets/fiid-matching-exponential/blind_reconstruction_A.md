Curated by Paata Ivanisvili

# Blind reconstruction A — perfect matchings in hyperfinite one-ended graphings (N196), no growth assumption

Level 1 (statements only). FIRST SAVED VERSION, 21 December 2026, about 23:00 PT. To be refined.

## Reading record (Pacific times, 21–22 December 2026)

| time | file |
|---|---|
| 22:45 | rules file (outside the repository) |
| 22:45 | `targets/fiid-matching-exponential/blind_statements_A.md` |

My own earlier report `targets/fiid-matching-subexponential/blind_reconstruction_A.md` may be used (permission in the task); no other file of that folder was opened.

## Verdicts (preliminary)

| Claim | Verdict | Status |
|---|---|---|
| P1 | VALID (proof found, being checked and written) | see skeleton |
| P2 | open here | the method of P1 needs a uniform local cut bound; non-uniform case to be studied |
| P3, P4, P5 | follow from P1 and the black boxes | to be written |
| P6 | to be done | |
| P7 | literature search only after the proofs are written | |

## Skeleton for P1

Let d be the degree, w = 1/d. (1) Outside the exceptional case (partition into d-cliques) every finite S with |S| ≥ 2 has |∂S| ≥ d+1, and this excess is visible within a fixed distance s of every edge of ∂S if S and its complement are connected. (2) If the uncovered set U of a matching M is small, there is a U-join J (a set of edges with odd degree exactly at U) with small vertex set. (3) Let θ = exp(−η dist(·,V(J))) with a small constant η. Then θw + (1−θ)M, corrected along short odd closed walks, is a fractional perfect matching satisfying all odd-set constraints, and its mass outside M is O(∫θ), which is small. (4) Rounding with the matching polytope on finite tiles of a hyperfinite partition gives a matching M' close to M with far fewer uncovered points. (5) Iterate with summable costs.
