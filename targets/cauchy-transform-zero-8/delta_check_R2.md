Curated by Paata Ivanisvili

# N054, delta check of version 2, part R2: [1], 3.2 to 3.7; [2], Section 2 and 3.1 to 3.3

Files: constructor_1_v2.md md5 5ae0c8649b7487d615d47b7d670e9b02, constructor_2_v2.md md5 d909d652002483d80f1b98ce6a993c88 (both checked). Started: Wednesday 30 December 2026, 14:01 PT. Finished: 14:04 PT. My reports: n054_C1_R2_audit_hostile.md (R2), n054_C2_S2_audit_hostile.md (S2).
Compared sentence by sentence with the versions I audited; also read: Definitions 1 to 5, (S), (P), (N), (N_e), Theorem 5, [1] 3.8-3.10, 3.13, 3.14, [2] 3.5 and the first lines of 3.4, as far as my part uses them.

## Verdict: OK, with one FIX (a wrong cross reference in [1], 2.3)

| part | verdict |
|---|---|
| [1], 3.2 to 3.7 | OK |
| [1], 2.3 (part of my first audit) | FIX D1 |
| [2], Section 2 (Lemmas 12, 13, new choice of the radii) | OK |
| [2], 3.1 to 3.3 (with 3.13 of [1] for surfaces with ends) | OK |

**D1 (FIX).** [1], 2.3: "A second countable set is excluded in 3.7 and a third one in 3.10." In version 2 nothing is excluded in 3.10; the third set is the one of 3.13, and 3.14 quotes it correctly. *Text:* "A second countable set is excluded in 3.7 and a third one in 3.13."
**D2 (optional).** [2], Lemma 13: 3.4 and 3.5 use two properties of the radii that are only in the proof. Add to the statement: "Moreover the radii can be chosen such that the circles c_j are pairwise disjoint, that for j < l the disc B_l is in the interior of B_j or disjoint from B_j, and that I_j(nu-m_j del_{x_j},rho_j) <= |m_j| (I_j as in the proof)."

## 1. My issues: repaired?
| issue | place | result |
|---|---|---|
| R2 G1, S2 H1 (bundles) | [1], 3.3 | yes, in the corrected form H1 (cuts at the vertical sides); my wrong first version is gone, and the text says why it was wrong |
| R2 G2 | [1], Lemma 5, "Moreover"; 3.9, "The indices n" | yes |
| R2 F1, F2, F3 | [1], Lemma 6 | yes |
| R2 F4 | [1], 3.2 (K', |BB| >= 3, size of the boxes, then n) | yes |
| R2 F5 | [1], 3.7, bracket; [2], 3.1, "Result" | yes |
| R2 cosmetic | 2.2, 3.4, 3.5, (3.3) | yes; 2.3: see D1 |
| S2 H2 | [2], 3.1 (5) | yes |
| S2 H3 | [2], 3.3; [1], 3.13, 3.14 | yes |
| S2 H4 | [2], 3.3; [1], 3.10 | yes |
| S2 H5, H6, H7, H8 | [2], 3.1 (6), (2), (3), (5) | yes |
| S2 cosmetic | [2], first lines of Section 2, 3.2 | yes |

## 2. New text, read as in the first round
*Lemma 13, radii one after the other.* The conditions on rho_l depend only on earlier radii and on small rho; the good radii form a set of positive measure in (rho,2rho), so the countably many radii |x_l-x_j| can be avoided. B_l does not meet c_j for j < l, hence it is in the interior of B_j or outside. So c_j\union B_l is c_j or empty; (2.1), the sum over j and the formula for nu^Om are not affected. I_j is increasing in rho, so the bound at rho_j is possible. Consistent with its use in 3.4 (first lines) and 3.5 (circles up to 2rho_{j,i} <= rho_{j,i_0}).
*3.2, domains and "the change of the flows is made once, for M".* Correct: the partial flows and their limits are defined up to null sets; [1], 3.9 needs (S2) for M, which 3.3 gives, and cross-sections exist also for orbits that run into ends.
*3.3 with [1], 3.13, 3.14.* For fixed i and direction the sets Y_theta are pairwise disjoint for any choice of the subsequences, so the excluded theta are countably many. The order x_0, l, i, k, r, n is stated. S_n has no closed orbits, also with the poles removed ([2], 3.1 (2)). *No circular use:* 3.13 needs the uniqueness 3.5 (in [1]: 3.11), and neither uses (P), (N), (N_e) or 3.13.
*References from [2] to sections of [1]:* all exist and say what is quoted, in the parts that I read.

## 3. Definitions and statements
(S) is now stronger (no exceptional crossings in (S2); "small flux" in (S3)), (P) holds for almost every l. 3.3 of [2] proves these forms, through [1], 3.9 and 3.14. Lemma 4, Proposition 1, Lemma 5, (3.3), Lemma 6 and 3.7 of [1], and Lemmas 12, 13, (3.1) and the claim in 3.2 of [2] are the statements that I audited (Lemma 5 has the addition G2).
Not checked here: the proofs of [1], 3.9 ("The version of the flows", Lemma 8, small flux), 3.13, 3.14 as such (R3), and [2], 3.4 to 3.6 (R4).
