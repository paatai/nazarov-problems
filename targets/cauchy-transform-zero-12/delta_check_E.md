Curated by Paata Ivanisvili

# N054, isolated ends, two ends: check of the final version constructor_A_ends_final.md

Compared: constructor_A_ends.md (md5 c1b9a18a943cc2d64242030c282077c2, "old") and constructor_A_ends_final.md (md5 6272b5fd8142f5c432713ec037a521b5, "final"), its list of 23 changes (Section 8), and the two audits n054_ends_audit_hostile_1.md, _2.md. 30 December 2026, 20:58 to 21:12 PT.

**Verdict: VALID WITH FIXES.** The mathematics is VALID: all 23 changes are correct at their places, and both shortened "second proofs" are right (derived in Section 4). To be fixed is one phrase on the checks (F1); F2 to F5 are small. The proofs that were not changed were not checked again.

## 1. The list against the differences (program)

* The 23 old texts of the list occur exactly once in the old version; replaced by the 23 new texts they give the final version (without Section 8) letter by letter. Undoing the changes gives the old version back (one empty line before Section 8 is the only rest).
* Second test, without the list: all differences of a comparison word by word lie inside of the 23 listed places. So every difference is in the list, and every listed change is made.

## 2. The requests of the audits

| Request | Where | Result |
|---|---|---|
| 1, Issue 1 (sign near x_1) with G1 | changes 6, 14 (the hypothesis itself was in the version of 19:44 PT) | done, both texts of G1 |
| 1, addition to Issue 1 (signs with jumps that accumulate) | not taken over; said at the beginning of Section 8 | allowed, the auditor calls it optional |
| 1, Issue 2 and G2 (end without a sign) | change 4 | done; the reason why one eps_0 is enough was added |
| 1, Issue 3, both texts | changes 8, 7 | done, word by word |
| 1, Issue 4 (plain words) | change 2 | done |
| 1, Issue 5 (a), (b), (c) | changes 5, 3, 1 | done; md5 of [B1], [B2] agree with the published files |
| 1, Section G: Poincare, Gronwall; tests for three discs | changes 21, 22 | done |
| 2, Issue 0 | version of 19:44 PT | done before |
| 2, Issue 1 (optional text for Proposition 11 (b), title, last sentence of 6.1) | changes 16, 17, 18 | done |
| 2, Issue 2 (credit 6.2) | change 19 | done, word by word, with a remark who has read Golusin |
| 2, Issues 3, 4, 5, 6 | changes 10, 11, 13, 15 | done, word by word |
| 2, Issue 7 | change 2 | done |
| 2, Issue 8 (reference, "isolated point of supp nu", Section 7) | changes 14, 17, 20, 23 | done |

No request of the two audits is missing.

## 3. The changed sentences at their places

* **1** (first lines): right except F1. **2**: right; nu is no longer called a solution, so the next sentences (force C(nu)(0)-mc, criterion C(nu)(0)/m in the disc) are correct. **3**: right; [1], 5.2, says the same with the same reference.
* **4**: right. eps_0 = 1 on V_+ and on the set A of x_2, -1 on their images under iota, is possible because V and A u iota A are disjoint. The bracket is right [Z(V) contains a punctured neighbourhood of the end point; Z is injective on X], one word: F3.
* **5**: right: for zeta = a+ib, b fixed, zeta^2 has x = y^2/(4b^2)-b^2, a parabola with the focus 0 that opens to the right; for a fixed x = a^2-y^2/(4a^2).
* **6**: right; V_+ and iota V_+ are exchanged together with m and -m, and q, P, Q stay. **7**: right: with a+ib = lam^{-1/2} the new functions are aP+ibQ, aQ+ibP; so p+p' becomes (p+p')/lam and p-p' becomes (p-p')/|lam|.
* **8**: right: the index of (0,oo) is the number of turns of arg Z. **10**: right (W = m log q). **11**: right; "(c)" is item (c) in the proof of Lemma 8. **13**: right; at this place (E1) to (E3) are already proved for Z_lam, so [2], 1.2 can be used. **14**: right; [2], 5.1 and Theorem 5 (a) say this. **15**: right; the first half of [B2], 4.1 uses only what is listed.
* **16, 17**: right. L(z) = z/(1+c_1z): at x_1 the second coefficient is c_1-c_1 = 0; at x_2 L o Z = 1/(c_1+kap q_2+kap c_2q_2^2+...), its second coefficient is 0 if and only if kap = c_1c_2; c_1 is not 0, since kap is not 0. **18** to **22**: right. **23**: right, see F4.
* **9, 12**: Section 4.
* No sentence that was not changed contradicts a changed one.

## 4. The two second proofs, derived

**Proposition 6 (change 9).** P = u+iv, |A| = 1; let f be real, f in C_c^oo(C), w = f(P). P has finite Dirichlet integral off every neighbourhood N of x_1 and P -> oo at x_1; so w vanishes near x_1, is absolutely continuous along the orbits, and D(w) <= max|grad f|^2 int_{P in supp f}|P_phi|^2 < oo. w need not be odd; this is why 1.4 is needed. With P_phi = al+i be, P_psi = -be+i al:
 grad u . grad w = al(f_a al+f_b be)-be(-f_a be+f_b al) = f_a(P)|P_phi|^2.
So int (d_af)dm = 0 for the image m of |P_phi|^2 (on X^) under P; m is finite on compact sets. Hence m is invariant under horizontal translations. Let N be so small that P is injective on N; P(N) contains {|zeta| > R}, and m = 1_{P(N)}dA+m_1 with m_1(C) = int_{X^\N}|P_phi|^2 < oo. So m-dA = m_1-1_{C\P(N)}dA is a signed measure of finite total variation that is invariant under horizontal translations; it is 0, since a bounded set has infinitely many disjoint translates. This is (2.4). The words "up to a part of finite mass" are exactly what is needed; it is not needed that P is bounded off N (the first reader proves this, the text does not). **Right.**
**Proposition 10 (change 12).** Let |lam| < 1 and a, b not in N_2. |zet_lam(a)-zet_lam(b)| >= |S(a)-S(b)|-|lam||K(a)-K(b)| >= (1-|lam|)|S(a)-S(b)|, and |P(a)-P(b)| <= |S(a)-S(b)|+|K(a)-K(b)| <= 2|S(a)-S(b)|. So P = k o zet_lam off N_2, k has the constant 2/(1-|lam|) on E = zet_lam(X^\N_2) and is extended to C. Let B be the null set where k is not differentiable: P maps {a : zet_lam(a) in B} into k(B), a null set, so this set of a is a null set. For a.e. a both orbits are off N_2 for a.e. time, so P = k o zet_lam holds along them for all times by continuity. With v = (zet_lam)_phi(a): Dk[v] = P_phi(a), Dk[iv] = iP_phi(a). P_phi(a) is not 0, so v is not 0, and Dk is the multiplication by P_phi(a)/v, J_k = |P_phi(a)|^2/|v|^2 > 0. k is injective on E, since P is injective off N_2 and P(a) determines zet_lam(a). For Borel h >= 0 the area formula for k on E with the function h/J_k and (2.4) for P give
 int_{X^}h(zet_lam)|(zet_lam)_phi|^2 = int_{k(E)}(h/J_k)(k^{-1}(p))dA(p) = int_{E, J_k > 0}h dA <= int_C h dA.
(N_2 can be chosen such that its complement is a Borel set; then E is a Borel set.) **Right**, and it replaces the windows, Federer 3.1.8 and the set N_3 completely.

## 5. Fixes

**F1 (to be fixed; first lines).** "two blind readers proved all statements without hints (Section 7)" says too much: they had Theorems E1, E2 and Proposition 11 (a), not Propositions 11 (b), 12 and the lemmas. *Text:* "two blind readers proved Theorems E1, E2 and Proposition 11 (a) without hints (Section 7)".
**F2 (cosmetic; change 9).** psi is the flow; use another letter: "for f in C_c^oo(C) and w = f(P) 1.4 gives int_{X^}(d_a f)(P)|P_phi|^2 = 0".
**F3 (cosmetic; change 4).** "but its set A is invariant and disjoint from V": A is mapped into itself only for s > 0 (or s < 0). *Text:* "but the half-orbits stay in its set A, which is disjoint from V".
**F4 (status; Section 7).** *Text* for the last sentence on the checks: "The two "second proofs" as they are shortened here and the wording of this version were compared and derived by one more reader (delta_check_E.md)." Optional, for exactness: the first blind reader takes one property of an end that is not isolated from its definition if the surface has no branch (only E1); the second reader does not need this.
**F5 (credit; 6.2; asked for by hostile audit 4 of the second part, which came later).** After "Theorem 3.9." add: "For the disc and the class Sigma an estimate of the area on the double cover is also in N. Abuzyarova, H. Hedenmalm, Branch point area methods in conformal mapping, J. Anal. Math. 99 (2006), 177-198."
