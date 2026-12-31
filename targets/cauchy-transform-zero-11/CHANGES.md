Curated by Paata Ivanisvili

# CHANGES: target cauchy-transform-zero-11, from the audited text to constructor_C2_v2.md

The audited text is `earlier_versions/constructor_C2_v1.md` here (called constructor_C2.md below). The list is by the author. The editor of this folder compared the two texts by a program (the 17 changes are the only differences) and read every new sentence, also the half sentence in 13 that is the author's own; he found no error.

Version 1: md5 80352f50a797b595aa2b6a8f94ecd247. Version 2: md5 f609c79bcd932b61f751161eb2aa6834. "Audit 1" = n054_C2P_audit_hostile_1.md, "audit 2" = n054_C2P_audit_hostile_2.md, "blind reader 1, 2" = n054_C2P_blind_1.md, n054_C2P_blind_2.md. No constant and no estimate is changed, and the proof is the same; it is more detailed in three places (2.2: the definition of b_s; 3.4 (b): f is bounded near J; 9.1: the intervals of the atoms and the points p_sig). In the statement only the words "up to an additive constant for H and J" are new. Everything that is not listed here is identical: if the 17 changes are undone, version 1 comes back byte for byte (tested by the script that wrote both files).

**Not from the reports, but mine:** the two status sentences (1, 17), two additions to the list of quotations (16), and half a sentence in 13, marked there. Everything else is the text of an auditor or carries out his request.

**1. first lines** (status, necessary because the old sentence is no longer true)
*Old:* *Status: complete proof, checked by nobody but the author.*
*New:* *Status on 30 December 2026: version 2. Version 1 (constructor_C2.md, md5 80352f50a797b595aa2b6a8f94ecd247) has two hostile audits, each of one half (audit 1: the statement, Parts 0 to 3, 6 and 9.1; audit 2: Parts 4, 5, 7, 8, 9), which found no gap and asked for changes of single sentences, and two blind reconstructions (reader 1: four, reader 2: the other six of the ten claims S1 to S10; all proved). The changes are carried out here; CHANGES_C2_v2.md lists them with the old and the new texts.*

**2. Section 0, Theorem C2** (audit 1, issue 1)
*Old:* c is in B if and only if c has a balanced embedding, that is, if and only if c is the comb of a solution.*
*New:* c is in B if and only if c has a balanced embedding, that is, if and only if c is, up to an additive constant for H and J, the comb of a solution.*

**3. Section 1, choice of r_t** (audit 1, issue 2; blind reader 1, remark (1))
*Old:* Let q_t be the minimum of 1/K_t, 1/100 and of the numbers K_s^-1, L_s^-1, L_s, r_s, rho_s, e_s for all s with n(s) < n(t), and r_t = (2^(-n(t)-C_0) q_t)^1000.
*New:* Let kappa_t be the minimum of 1/K_t, 1/100 and of the numbers K_s^-1, L_s^-1, L_s, r_s, rho_s, e_s for all s with n(s) < n(t), and r_t = (2^(-n(t)-C_0) kappa_t)^1000.
*Remark:* Only the name; q_t is from now on only the number in [0.6,0.7] of Section 2.

**4. 2.2, first sentence** (audit 1, issue 3)
*Old:* For s in T let b_s be the derivative at x_s of the logarithm of (z-x_s)F_T(z)/prod P_t(z), the product over the children t of s in T; b_* is defined in the same way at x_* = 0.
*New:* For s in T let b_s be the sum of the logarithmic derivatives at x_s of the factors (z-x_s)Q_s, P_s, R and P_t, Q_t (t in T, t not s) of (z-x_s)F_T(z), with the exception of the factors P_t, t a child of s in T. (The sum converges absolutely, see (c), (d). If s has only finitely many children, it is the derivative at x_s of the logarithm of (z-x_s)F_T(z)/prod P_t(z), t the children of s in T.) b_* is defined in the same way at x_* = 0.

**5. Section 3, first lines** (audit 1, issue 4 (optional there))
*Old:* nu0_T has the comb (H_0(|v|), -v, J_0) with the system of lines Z_0, where J_0(v,w) = max of H_0 between |v| and |w|.
*New:* nu0_T has the comb (H_0(|v|), -v, J_0) with the system of lines Z_0, where J_0(v,w) = max of H_0 between |v| and |w|. [Definition 1.3 in [Co]: (L1) U_T(Z_0(u,v)) = u and (Z_0)_u = 1/F_T(Z_0). (L2) On an interval I dV_T = -pi dnu0_T, and V_T jumps by pi nu0_T({x}) at an atom x; so the image of dv/2pi under the ends on both sides is nu0_T, and U_T(e(v)) = H_0(v). (L3) W is conformal on Hp, |W'|^2 = |F_T|^2. (L4) is (E2) for phi = id, which is proved in 3.4 (a).]

**6. 3.1, definition of tau_T** (audit 1, issue 8; the last sentence of F1 in audit 2 says the same)
*Old:* for all other v let tau_T(v) = -v.
*New:* for all other v let tau_T(v) = -v, but tau_T(v) = v on the intervals of the atoms.

**7. 3.2** (audit 1, issue 5)
*Old:* W, up to sign and constants, is a coordinate near these points; so X_T is a Riemann surface
*New:* W, up to sign and constants, is a coordinate near these points, except at the centres v = (a+b)/2 of the components, where (W-W_0)^2 is a coordinate; so X_T is a Riemann surface

**8. 3.4, proof of (b), first place** (audit 1, issue 6)
*Old:* *f is holomorphic across the image J of the interior of an interval:* near an inner point of J f is on both sides injective and holomorphic, so it is in W^(1,2), its boundary values
*New:* By (E5) |Z(u,v)| >= e^(u-K)-1; so f(w) -> oo as w -> oo, f has a simple pole at oo and maps a neighbourhood of oo onto a neighbourhood of oo. As f is injective a.e., it is bounded on the rest of G. *f is holomorphic across the image J of the interior of an interval:* near an inner point of J f is on both sides bounded, injective and holomorphic, so it is in W^(1,2) (its Dirichlet integral is the area of the image), its boundary values

**9. 3.4, proof of (b), second place** (audit 1, issue 6 (the sentence is now at the first place))
*Old:* they are removable or poles. By (E5) Z(u,v) -> oo as u -> oo; so f(oo) = oo. f is injective a.e. and open, hence injective.
*New:* they are removable or poles. f is injective a.e. and open, hence injective.

**10. 7.3** (audit 2, cosmetic (a))
*Old:* (the L's increase along a branch)
*New:* (the L's increase along a branch, see (1.3))

**11. 8.2, first lines** (audit 2, cosmetic (b))
*Old:* C_s denotes constants that do not depend on j.
*New:* C_s denotes constants that may depend on s, on T and on the fixed point eta of 7.4, but not on j.

**12. 9.1, the ends of the intervals of the atoms** (audit 2, F1, first half; audit 1, issue 7, first half)
*Old:* and so are the ends of the intervals of the atoms.
*New:* and so are the ends of the intervals of the atoms [for an atom x_s let y_k -> x_s, y_k > x_s, be points between the discs D_t of the possible children t of s; nu0_T((x_s,oo)) is the limit of nu0_T((y_k,oo)), uniformly in T by (2.3); from the left the same with the mirror images D'_t].
*Remark:* Both auditors close the same gap with the same estimate (2.3). The text is that of audit 2; the text of audit 1 was: "[the masses of single charges are continuous in T on the set where they exist, for an atom by the formula for the residue, and by (2.3) the sums over all charges in a given half-line converge uniformly in T]".

**13. 9.1, J_0 as a supremum over a countable set** (audit 1, issue 7, second half; audit 2, cosmetic (d))
*Old:* U_T is continuous off the atoms and the points p_sig. For the points x of this set U_T(x) is continuous in T as above. QED
*New:* U_T is continuous off the atoms and the points p_sig (and U_T(p_sig) is the upper limit of U_T(x), x -> p_sig, x real and not of this form, since the line is not thin at p_sig and the points p_sig have capacity 0: the function psi in 3.4 (a) has a finite Dirichlet integral and tends to oo there). For the points x of this set U_T(x) is continuous in T as above. If v or w belongs to the interval of an atom x_s, the same is true with x_s in the place of I or I'; if both belong to the same atom, J_0 = -oo. By the convention in Section 0 tau_T(v) := v on the intervals of the atoms. QED
*Remark:* The last two sentences are F1, second half (audit 1 has the same sentence with "arc"). In the bracket the words "and not of this form" and "and the points p_sig have capacity 0: the function psi in 3.4 (a) has a finite Dirichlet integral and tends to oo there" are MINE, not the auditors'. Reason: the supremum is taken over points that are not of the form p_sig, so the upper limit is needed along such points. (By 3.4 (a) the Dirichlet integral of psi_t is <= 4^(-n(t)), so the norm of grad psi in L^2 is <= sum 2^(-n(t)) <= 1; and a set of capacity 0 is thin at every point, so the line without it is still not thin at p_sig.)

**14. 9.2** (audit 1, issue 1 ("the same in 9.2"))
*Old:* If c is the comb of a solution, then its system of lines is a balanced embedding, and conversely (Theorems 1.4, 1.5 in [Co]).
*New:* If c is, up to an additive constant for H and J, the comb of a solution, then the system of lines of this solution is, after the same change of u, a balanced embedding of c, and conversely (Theorems 1.4, 1.5 in [Co]).

**15. 9.3 (4)** (audit 2, cosmetic (c))
*Old:* in two places far from each other; this is not carried out here.
*New:* in two places far from each other; this is not carried out here. The theorem for complex measures (no Borel condition decides whether a surface with a sign has a balanced embedding) is proved in another text, constructor_C1_v2.md, target cauchy-transform-zero-10 (Theorems C1 and C2 there).

**16. 9.4, list of quotations** (consequence of issues 4 and 7 of audit 1)
*Old:* Definitions 1.1, 1.2, Corollary 1.10 with the formula for J (paper final); Koebe's distortion theorem, Riemann's mapping theorem, Herglotz' formula, the theorem of Schauder and Tychonoff, and that the trees
*New:* Definitions 1.1 to 1.3, Corollary 1.10 with the formula for J (paper final); Koebe's distortion theorem, Riemann's mapping theorem, Herglotz' formula, the theorem of Schauder and Tychonoff, that a segment is not thin at its points and a set of capacity 0 is thin at every point, and that the trees

**17. 9.4, last sentence** (status, necessary because the old sentence is no longer true)
*Old:* *Checked by nobody but the author:* everything.
*New:* *Checked by others:* version 1, see the first lines. *Not yet read by others:* the changed sentences of version 2 in their place (most of them are the auditors' own texts, see CHANGES_C2_v2.md).

## Where every point of the reports is

| report | point | change |
|---|---|---|
| audit 1 | issue 1 | 2, 14 |
| audit 1 | issue 2 | 3 |
| audit 1 | issue 3 | 4 |
| audit 1 | issue 4 (optional) | 5, 16 |
| audit 1 | issue 5 | 7 |
| audit 1 | issue 6 | 8, 9 |
| audit 1 | issue 7 | 12, 13 |
| audit 1 | issue 8 | 6 |
| audit 2 | F1 | 12, 13, 6 |
| audit 2 | cosmetic (a), (b), (c), (d) | 10, 11, 15, 13 |
| blind reader 1 | remark (1), two meanings of q_t | 3 |
| blind reader 1 | remark (2), the empty tree | no change: in Section 0 every tree contains the empty sequence |
| blind reader 1 | remarks (3), (4) | no change: they concern the wording of the list of claims |
| blind reader 2 | conditions in S3, S4 | no change: they are in the text, 3.4 (c) and 4.1 ("R >= lam_0 rho") |
| blind reader 2 | S7, convergence of the sum | no change: end of the proof of 7.1 ("sum rr_I^2 < oo") |
| blind reader 2 | S8 with om_I <= r_t^100 | no change: the reader takes larger numbers N_I, which the claims allow; with the numbers in 6.1 om_I <= beta_t^20, and this is what 7.2 and 8.2 use |

## Noticed, not changed

Section 0, second sentence ("gives a solution off its atoms with this comb"), and the first line of the proof of 3.4 (c) ("with the comb c_T") quote Theorem 1.5 (b) of [Co] without the words "after a constant is added to H, J and u". This is the same wording as in issue 1. No report asks for a change there, and nothing depends on the constant (it does not change dZ/du, the end map or the measure); so I left both as they are.
