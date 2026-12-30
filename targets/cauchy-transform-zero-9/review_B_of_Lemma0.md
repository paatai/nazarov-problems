Curated by Paata Ivanisvili

# Second reading of Lemma 0 and of the counterexample 4.1 in n054_B1_audit_hostile.md (Theorem B1 of N054)
Reader: constructor B (author of the text that was audited), Wed Dec 30 12:21:52 PM PST 2026. Read: the complete report, version of 12:18 PT. I am the author of B1, so I am independent of the auditor's proof, but not of the theorem.

**Verdict.** (1) The gap in 1.1 is real: my proof covers only the regular times, and the text claims all crossings. (2) *Lemma 0 is correct and its proof is complete* (four small additions below, none changes the argument). (3) *The counterexample 4.1 is correct:* (S1), (S2), (P), connected, no embedding. So my sentences "(S3) is not used" and "only (S1) and (S2) are used" are false, and Theorem B1 is false without (S3). (4) With Lemma 0, B1 is proved under the full hypothesis (S).

## Lemma 0, line by line
- *Borel sets.* T replaced by a Borel subset of full measure: H changes by {phi_s psi_t x : t in a null set}, null by (S2), and so do phi_{(0,1)}H and, for P, psi_{(0,1)}P. (S3) then holds for a.e. t in T, a.e. s in Sig. Correct. [Addition 1: in (c) choose t in T also outside of this null set.]
- *(a)* (R) with g = 1: the number of regular crossings of v with Y in |t| < 2 has the integral 8l; finite a.e. Injective orbits: s is determined by the point. The density of an image measure does not change if S(y) changes by a null set. Correct.
- *(b)* Measurability: the graph {(y,v,t) : psi_t v in phi_{(-l,l)}y} is Borel (injective Borel image), C(y,v) is given by densities, A_d is a projection along t, so analytic. Correct. If v is in no A_{1/n}(y), there are a_n -> 0, a_n not 0, with a_n-tau in C(y,v): infinitely many. Correct. |R_rho(y)| -> 0: for a.e. s a.e. point of the psi-orbit of phi_s y is typical. Correct.
- *(c)* Approximate continuity of |R_rho| and E_d along psi at a typical x, T has density 1 at 0. The number l is the same for S(y) and for (S). Correct. kap, t' can be chosen Borel (finite-to-one).
- *(d)* uses that the orbit of y is injective and that both points are in Y. Correct.
- *(e)* tau_0|D_1| = measure of the image <= (tau_0+2th)|kap(D_1)|. [Addition 2: a can exceed r; write psi_a = psi_{t_0}psi_{a-t_0}, psi_{t_0} preserves mu, and |a-t_0| < tau_0+th < r. Addition 3: kap(D_1) need not lie in an interval of length del(x); cut it into pieces, the inequality is subadditive.] The sets kap(D_1) are disjoint by (d). Correct.
- *(f)* phi_s y is in H, because y = psi_t x with t in T. The two cases are complete. a not 0, since s in N(y), s_1 in S(y) are different and the orbit is injective; |a| < 2r < rho < d. Sum: eps r+(1+2r)(eps r+2eps) <= eps/4+(3/2)(9/4)eps < 4 eps for r, eps < 1/4. Correct.
- *Exchanged statement:* needs injective psi-orbits, contained in (P) as well [Addition 4: say it].
*Own view of the idea:* the regular psi-lines of y have the flux 2l; up to a small flux all psi-lines that meet H_y are in P, whose flux is at most 2l. So the regular lines of y exhaust P, and an exceptional line is also a regular line of y, with a second crossing at distance < 2r. This happens at every scale and contradicts local finiteness. This agrees with the proof.

## Counterexample 4.1
- *Invariance of mu:* A-lines: time du (u < 0), dsig (u > 0), flux dv; C-lines: time du, flux dtau; psi: u < 0 flux du, time dv+dtau; U_0: flux dsig, time dv; U_1: flux du, time dtau. All products agree with mu, since dsig lives on U_0, du on U_1, dv on V_0, dtau on V_1 (u > 0). Correct.
- *(S2), (S1):* checked for x in u < 0 on A- and C-lines, x in U_0 x V_0, x in U_1 x V_1, and with phi, psi exchanged (there the structure near the long psi-segment is a product, full sets, s' = s, t' = t). The only errors are |tau(v)-tau(v_0)| = o(|v-v_0|) for dv-a.e. v_0 and |v-v_0| = o(|tau(v)-tau(v_0)|) for dtau-a.e. v_0. Correct.
- *(S3) fails for every choice of Sig:* if Sig contained exceptional times with u in a subset of U_1 of positive length, the map in (S2) would send a null set to a set of positive measure. So P misses a.e. U_1-line, and psi_{(0,1)}(H\P) has at least the measure |U_1 n (0,u)|. Correct.
- *(P), connected:* all points of the plane belong to X, also those of measure 0, so every horizontal and every vertical line cross. Correct.
- *No embedding:* three half-planes; holomorphic by the area argument; injective with disjoint images by (E2) on X; common limits a(v) by (E1); a(v) is in none of the open images; Riesz; J n G_0 is one crosscut, so its two sides in G_0 lie on different sides of J; G_C is connected and does not meet J. Correct.
- *Last item (other version of the flows):* 8 crossings, 9 edges; the cycles p_1p_2p_3q_3q_1 and p_2p_3p_4q_4q_2 have the edge p_2p_3 in common and cross once; so genus 1, one face. Correct.

## The other issues of the report
Issue 3 (the version of the flows is fixed; remark that (P) does not depend on the version among those with (S)): correct, I checked the proof. Issue 4 (quantifiers in (P)): correct, my wording was empty. Issue 5: all accepted. They are in constructor_B1_v2.md.
