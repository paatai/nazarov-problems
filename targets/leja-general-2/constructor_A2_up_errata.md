Curated by Paata Ivanisvili

# Errata to `constructor_A2_up.md` (md5 17bed3ac62c782bebee8254feac3065b)

Constructor A, 30 December 2026. Found while the proof was written out for the paper `leja-superpolynomial-uniformly-perfect`. I have not seen the reports of the auditors and of the blind readers.

**Result: no gap in the proof. The statements of Theorem 12 and Proposition 10 do not change.** Items 1, 2 and 5 are corrections of hypotheses or domains, the others are more precise formulations.

| No. | Place | Correction | Effect |
|---|---|---|---|
| 1 | Lemma 4 | The hypothesis p ≥ P_0(g) is missing. Lemma 2 is applied with t = X−1 = P_0/p, and it needs t ≤ 1. | In the application P_0/p ≤ 1/8. (For the finitely many even p < P_0 the statement is also true if P_0 is replaced by a larger number, because the left side of (1.1) tends to ∞ with X; so the auxiliary statement in `blind_statements_A2_up.md` is correct.) |
| 2 | Section 2, "Constants" | P_0 has to be twice the number of Lemma 4: P_0 := 2P_0(g). Then (1.1) holds for abs(z) ≥ (1+P_0/(2p))r_λ, which is needed for the centres q ≠ c of the trees. | The text says this only in brackets in the proof of Lemma 5(b). |
| 3 | Proof of Lemma 5(b) | "up to O(C)" is not correct for an incomplete layer Λ_λ at the distance i = λ(I)−λ ≥ 1 inside: there log abs(u_S(q)) is only known to lie between −C and log abs(P_λ(q))+C, and the last number is of the order i. | No change in the result. In the paper, (b) has the explicit form Υ_I = (a/2)k²+O(C(1+k)) for k ≥ 0 and Υ_I = 2abs(k)+O(C) for k < 0, with a = p·log X. The three claims of (b) follow from it. |
| 4 | Section 4, "Harnack chains" | The informal sentence before Proposition 8 is replaced in the paper by a lemma: domain {abs(z) < ϱ_μ} without the closed discs of radius R_I/4 about all c_I; points on the circles of radius R_I/2 about c_I with μ−m ≤ λ(I) ≤ μ and on the circles abs(z) = ϱ_ν with μ−m ≤ ν ≤ μ−1; the constant depends on m, p, G, ε_0, P_0 and 𝓘_out, because up to similarity only finitely many domains occur. | All uses are of this form, with m = 1 in Steps 3 and 4 and in Lemma 9, and m = k_1+4 in Step 5. |
| 5 | Proof of Lemma 9 | The sector has to end at abs(z) = 1.95 and not at 2, because an outer cluster with centre abs(c_I) ≥ 2 can reach a little into abs(z) < 2. | None, the motion starts at abs(z) = 1.9. |
| 6 | Section 2, (iii) | In the paper the outer clusters satisfy s_I ≤ ε_0/(100p) instead of s_I ≤ 1/(100p). Then R_I ≤ 1/(400p). | True in Section 7, where s_I = ε_0·8^{−G′}/(1000p). |
| 7 | Proof of Lemma 13, choice of η | Precise condition: for every z ∈ K′ the set K′ ∩ {abs(z′−z) ≤ 5η} is a connected part of one arc, its tangent direction changes by less than 1/100, and at least one of its ends lies on the circle abs(z′−z) = 5η; for z = x′ both ends lie on this circle. | True for all small η. In (iii), small r, it is enough to reach the distance η/2. |
| 8 | Lemma 13(iii), r ≥ η | The case r−8ϱ > diam K′ does not occur, because diam K″ ≤ diam K′+8ϱ. | The remark in brackets can be deleted. |

Correspondence with the paper: Section 1 → Section 2; Section 2 → Section 3; Section 3 → Section 4; Section 4 → Section 5; Sections 5, 6 → Section 6; Section 7 → Section 7. Lemma 1, 2, 3, 4 → Lemma 2.1, 2.2, 2.3, 2.4; Lemma 5 → Lemma 3.1; Lemma 6 → Lemma 4.1; (3.5) → Lemma 4.3; Lemma 7 → Lemma 4.4; Proposition 8 → Proposition 5.2; Lemma 9 → Lemma 6.1; Proposition 10 → Proposition 6.2 and Theorem 2; Lemma 11 → Lemma 6.3; Lemma 13 → Lemma 7.1; (7.1) → Lemma 7.2; Theorem 12 → Theorem 1. The letters P_0, g, D_I, Λ, Λ_1, 𝒦, h_I of the target are B, Δ, N_I, 𝓛, 𝖱, 𝓙, χ_I in the paper.
