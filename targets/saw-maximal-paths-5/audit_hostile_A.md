Curated by Paata Ivanisvili

# Hostile audit of `targets/saw-maximal-paths-5/constructor_A.md` (N210, the critical value and a neighbourhood above it)

Final version, 22 December 2026, 15:18 PT. Started 14:56 PT, first version 15:05 PT. Audited file: md5 `2d772d50e5c75bb44c006a1423897fdb`. Read besides it: `saw-maximal-paths-2/constructor_A_part5.md` (Sections 1-6, md5 `4e770278cc8c14fed9289f22f4add6cc`) and its audit `audit_hostile_A5.md`. `blind_statements_A.md` was opened at the very end, to compare the statements; they agree with the audited text. No other blind file was opened.
*Possible bias:* I audited `saw-maximal-paths-4/constructor_A2.md` and wrote two other reports on N210. None of my results is used here.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1: for p <= p_c+kappa(d), 0 is joined to ∂B_n by an open path without good edges with probability <= e^{-cn}, every d >= 2 | **VALID** |
| Theorem 2: the conjecture for every finite law with p_c <= P(max) <= p_c+kappa(d), every d >= 2, critical value included | **VALID** (with Claim M in the form in which it was verified) |
| Lemma 1 (a pivotal site can be turned into a pivotal good edge) | **VALID** |
| Lemmas 2 and 3 | **VALID** |

No fatal error, no gap, no correction needed in the mathematics. Three small changes of wording are in Section 5.

## 2. The points named in the task

**3.1 (b).** A neighbour y' of a site y at distance 2 differs from y in one coordinate. If that coordinate is out of range, it moves by one towards B (distance 1, same projection) or away; if it is in range, the distance does not decrease. So the neighbours in N[B] are the sites v+iota with iota in S_y: one for y = v+2iota, two for y = v+iota+kappa. Correct, also at edges and corners.

**Lemma 2, (2c).** Here v_i <= l_i+5 and v'_i >= r_i-5, so all differences are at least 10. The room has first coordinates v_1..v_1+3 and second coordinates v_2+1..v_2+6, so it is in B. As long as gamma has second coordinate v_2, a neighbour in U must have k = 1, and there are only two such cells; so the site is v or v+e_1. In the last phase the first coordinate is >= v_1+10, while N[U] ends at v_1+4. Correct for d = 2 (no middle phase) and d >= 3. In (1) and (2a) the choice of c needs only that the side is at least 20.

**Lemma 3.** All rooms lie in N[B], so N[U] lies at distance <= 2 from B, where the configuration is prescribed completely. *Open sites in N[U]:*
- I.1: U is in B (the face in the direction iota is moved inwards), so N[U] is in N[B], where only g and g' are open. e is orthogonal to iota, because v and v' lie on the same face.
- I.2: g and g' have only one neighbour in B, namely v and v', and these are on gamma^0, so not in U. a and b are at distance 2, so not in N[B].
- II.1: the cells with a = 0 are at distance 1, the others in B. A neighbour of a or b in N[B] has the form v+iota' with iota' in I(v); it would be in U only for iota' = -kappa, which is not in I(v). g' has the coefficient +1 in the direction kappa, U has coefficients <= -1.
- II.2: v itself is in U; it is closed, since it is not on gamma. The only neighbour of y in N[B] is g, which is not in U.
*Both ends of the step have a neighbour in U* in all cases (the cells with k = 1). (i) holds in all cases; the hypothesis that a and b are not neighbours is needed there and is provided in 3.3.

**Step 1.** Passing from A to A^0 at fixed omega^0 is monotone, so at the moment at which the event starts to hold the changed edge is pivotal. For x outside B_n this alternative always occurs, because omega_x influences only the goodness of edges that are no longer deleted.

**Step 2.** a is the first site of alpha with distance <= 2. The distance changes by at most 1 along the path, 0 is at distance >= 3, and alpha ends next to x, so a exists and has distance exactly 2. The same for b. a and b lie in different clusters of (omega^0, A^0), and near x all edges between open sites are present there; so they are different and not neighbours.

**3.3 (2), the cluster argument.** The four cases are complete. *Edges whose goodness changes* have both ends in B(x,20); there A^0 = 0, so they are present before and after the change, whether good or not. An edge that is deleted outside B(x,T) has the same goodness and the same mark before and after. No edge between two sites at distance >= 3 from B is created or removed. The cases in which e_0 is the first or the last edge of the path (II.2) are covered, because Gamma_a or Gamma_b is then empty.

**3.4.** 0 is in B, so there is no first arm. The open sites at distance <= 2 form a path from 0 to b; after the deletion of the step the cluster of 0 is the part of this path before the step. The hypothesis that x is pivotal is used only through Step 1 (the event holds for omega^1).

**3.5.** I checked that neither v nor g is on ∂B_n for all types of coordinates (r_j = n; r_j < n; the lower sides), also at edges and corners of B_n. The straight path has at least one step and meets ∂B_n only at its last site. The room is in B, so in B_n; N[U] may leave B_n, and the sites outside B_n are closed as well. They are in B_{n+2}, on which the event depends. If the step is deleted, the cluster of 0 in B_n contains no site of ∂B_n.

**Multiplicity.** For fixed x the image determines (omega,A) up to the values in B(x,T). An edge e belongs to B(x,T) for at most |B_T| sites x. So C' does not depend on n. All configurations in B(x,T) have probability at least eta > 0 for p in [p_1,p_2] and s in [1/4,1/2].

**Direction of the inequalities.** (2.2) says that theta_n decreases in s at least as fast, up to 1/C', as it increases in p. Along the segment from (p,1/2) to (p-K,1/4) the derivative is -K d_p theta_n + (1/4)(-d_s theta_n) >= (1/(4C')-K) d_p theta_n >= 0. So theta_n(p,1/2) <= theta_n(p-K,1/4). With monotonicity in s: theta_n(p,1) <= theta_n(p,1/2) and theta_n(p-K,1/4) <= theta_n(p-K,0), and p-K <= p_c-K/2. The segment stays in the region where (2.2) holds. Correct.

**Good edges and (Pl).** (Pl) asks for: U and its neighbours in b*; no open site of b* except u, v in U or next to U; u and v have a neighbour in U; two longest passages. A good edge with one end at distance >= 10 from the complement of b* has all these properties, since N[U] is within distance 7 of each end. The part of s from z in b to the first site at distance < 10 from the complement contains an open path from z to ∂B(z,M) without good edges, because 4M+1-9 >= M. So P((Pl) fails) <= M^d e^{-cM}. This is the property (Pl) of the text of part 5, for which the audit confirms Claim M; the correction F2 there (the weaker property) is not needed. There is no conflict with the remark that (Pl) is false for p close to 1.

## 3. Other lines that were checked

Rooms: 6, 4, 6 longest passages for c = -2, -1, 0 (own enumeration); exchange of u and v. The event depends on B_{n+7}. Russo's formula. Exponential decay below p_c for site percolation. The bound for n < n_0. Theorem 2 for open paths: it is the case of the law with the values 0 and 1, since N_n >= 1 means that the maximal paths are the open ones; so it holds for p = p_c as well, and trivially for p < p_c.

*Attempts to break the claim.* (1) For p close to 1 the statement of Theorem 1 is false; the proof does not contradict this, as (2.2) gives only a small interval. (2) The general theorem on enhancements is not proved in the literature; the proof uses only its probabilistic part, which is written out, and an own lemma. (3) At p = p_c in d = 2 the probability of an open connection decays polynomially, the one without good edges exponentially; I see no contradiction in this.

## 4. Tests (`code_audit_A/`; evidence only)

Both programs were written from the text, without looking at the code of the constructor.
1. `audit_lemma3.py`: gamma, step and room of the proof, with random choices where the proof allows several; (i), (ii), "N[U] at distance <= 2", "both ends have a neighbour in U" checked from the definitions.
   d = 2: all pairs, boxes of side 20x20, 20x27, 40x40, three times each. d = 3, side 20: a in a fundamental domain of the symmetry group (77 sites), all 2898 sites b, 222796 pairs. d = 4, side 20 (not all pairs): coordinates restricted to 15 values near the faces and in the middle, a in a fundamental domain (156 sites), b among 32400 sites; 249957 random pairs, and all 12262 of these pairs at l^1-distance 2 to 5. All seven cases occur. **No failure.**
2. `audit_lemma1.py`: Lemma 1 itself. Random networks of thin strands with many good edges and random marks; for pivotal sites x the change of 3.3-3.5 is carried out with the smallest radius that the proof needs (20 in the bulk, 52 near 0, 60 near the boundary). The event is recomputed from scratch with the new edge kept and deleted.
   d = 2, n = 80, 110, 130: 3730 pivotal sites (1062 in the bulk or near 0 and 72 near the boundary with the full change; 2596 end in Step 1). d = 3, n = 46: 302 pivotal sites (77 and 37 with the full change; 188 end in Step 1). An explicit example of a pivotal site outside B_n is included. **No failure.**

## 5. Changes of wording (optional)

1. Lemma 2: "In all cases the step is the first step" is true after the exchange in (2b); there it is the last step of the path from v to v'.
2. Theorem 2, second sentence: it holds for all p <= p_c+kappa, the critical value included.
3. Section 4, item 5: for d >= d_0 the interval up to c_1 log d/d is also known (Theorem 7 of the sheet).

## 6. Novelty

Searches on 22 December 2026 (enhancements and diminishments; number of maximal or open self-avoiding paths, also at the critical value). M. Aizenman and G. Grimmett, J. Stat. Phys. 63 (1991), 817-835: the scheme of Section 2. P. Balister, B. Bollobas, O. Riordan, arXiv:1402.0834: the combinatorial lemma of that paper is false as stated; proofs for site percolation on the square, triangular and cubic lattices; "the general case remains open, even for site percolation on Z^d, d >= 4" (abstract). The report describes both correctly. I found nothing that contains Theorem 1 or 2. **New as far as I can tell**, for d >= 3; for d = 2 Theorem 2 is contained in Theorem 1 of the sheet.

## 7. Accepted wording for the sheet

"For every d >= 2 there is kappa(d) > 0 such that the conjecture holds for every law with finite support and p_c^site(Z^d) <= P(omega_0 = max) <= p_c^site(Z^d)+kappa(d): there are delta > 0 and n_0, depending on d and the law, with P(|Pi_max^(n)| <= 2^{delta n}) <= e^{-delta n} for n >= n_0. The number kappa(d) is not computed. The critical value is included, and it is not assumed that there is no infinite cluster at p_c. Together with the earlier results the conjecture is proved for d >= 3 and P(omega_0 = max) <= p_c^site(Z^d)+kappa(d) or >= 1-q_0(d); it remains open for the laws in between (for large d the known range below is larger, see Theorem 7)."
