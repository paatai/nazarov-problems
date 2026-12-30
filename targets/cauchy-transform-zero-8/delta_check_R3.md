Curated by Paata Ivanisvili

# N054, version 2: delta check, part R3 ([1], 3.8 to 3.14 and 5.1)

Text: EX/n054_v2_audit_version/constructor_1_v2.md, md5 5ae0c8649b7487d615d47b7d670e9b02 (checked). Brief: EX/briefs/N054_V2_DELTA.md. Started 14:01 PT, 30 December 2026. Statements of 3.2 to 3.7 are used as given (R2). I am the reader of part R3 of the first round; EX/n054_C1_R3_audit_hostile.md is my report. No other report on version 2 was opened.

## Verdict table

| part | verdict |
|---|---|
| my issues 1 to 13 | OK (all repaired; one wrong reference left in 2.3, N4) |
| 3.8, Lemma 7 | OK |
| 3.9 The version of the flows | OK (N3 cosmetic) |
| 3.9 (S2) for M | OK |
| 3.9 (S1) for M | FIX (N1: moving base points; exact text below) |
| 3.9 Lemma 8 | OK as stated; needs the Addition N1 where it is used for moving base points: (S1), the pairs (x',phi_s x_0) in small flux, (x_i,x_i) in 3.14 |
| 3.9 (S3) for M, small flux | FIX (N1, N2; exact text below) |
| 3.10, 3.11, 3.12 | OK |
| 3.13 almost no orbit is closed | OK (N5 cosmetic) |
| 3.14 (P) | FIX (one bracket, by N1; exact text below) |
| 5.1 | OK |
| definitions and statements (Def. 1 to 4, Theorems 2, 4 (a)) | OK |
| **part R3 as a whole** | **FIX: N1, N2, one bracket in 3.14; no theorem or lemma is false** |

## Log
- 14:01 PT: skeleton.
- 14:10 to 14:15 PT: issues, 3.9, 3.10 to 3.14, 5.1, definitions saved one after the other; N1 and N2 derived a second time. Finished.

---
## 1. My issues 1 to 13 (saved 14:10 PT)

| issue | place in version 2 | repaired? |
|---|---|---|
| 1 Lemma 7, two indices; L(v) > 0 | 3.8 | yes, complete |
| 2 injectivity in (S2) for M | 3.9, "(S2) for M" (chi > 1/2, area formula, multiplicity < 2) | yes, complete |
| 3 base point x_0 | 3.9, "The indices n" | yes, complete |
| 4 Lemma 8 jointly in (x,y) | 3.9, Lemma 8 | yes; but see new item N1 (moving base points) |
| 5 extreme orbits | 3.9, "In S_n" | yes |
| 6 factor 2 in Var | 3.10, Branch: 2 pi int_E\|Re g\|ds | yes, agrees with my numerical test |
| 7 (N) without Fuglede for F | 3.10, (N) | yes, complete |
| 8 (P): quantifiers; closed orbits | Def. 4; 3.13, 3.14 | yes, by a new proof that there are none (3.13), see part 3 |
| 9 Lemma 9 (c) | 3.11 (c), a* defined | yes, complete |
| 10 flux part of (S3) | (S3) "Small flux"; proof in 3.9 | yes, see part 2 (N1, N2) |
| 11 direction theta in Theorem 4 (a) | Theorem 4 (a), 5.1 | yes, complete |
| 12 exceptional crossings, null set O_* | (S2), last sentence; "The version of the flows" | yes, by a change of the flows instead of my convention; better than my version |
| 13 wrong reference in 2.3 | 2.3 | half: "3.7" is right now, but "a third one in 3.10" must be "in 3.13" (N4) |

---
## 2. Section 3.9 (saved 14:12 PT)

| step | what I checked | result |
|---|---|---|
| indices n; "In S_n"; order x_0, l, om_1, k, r, n | as in my first report; R~_n: a second crossing with h_0 within the time 2r would be at a positive flux distance from the lines of x_0 | ok |
| (S2) for M | limit inequality, area formula, sum of chi <= 1, so m < 2; a partner at one time is a partner on an interval | ok |
| (S3), first part | for fixed s in Sig: law of (t,s',t') along the n with s in Sig_n; t' has a density <= chi, so t' is in T up to om_1 r | ok (constant 2) |
| version of the flows: O_1 | A_i(x) from (S2) at r = 2^{-k}; cross-section; O_1 may be enlarged (iota, phi and psi together), the property stays true | ok, N3 |
| copies O_1', O_1''; last sentence of (S2) | A null: points outside of O_1' lie in countably many measure preserving pieces; the others stay at rest in O_1'. Holds for all null sets A, for a.e. x | ok |
| (3.5) | common points of two orbits that are not at rest are outside of both copies; so all crossings are counted | ok |
| Lemma 8 | windows, errors C_l(om'+del_k), weak limit of indicator functions; for fixed base points x, y | ok |
| (S1) for M | **Lemma 8 is used for other base points than in its statement** | FIX, N1 |
| small flux, (i), (ii) | right idea; the same base points; ends and self-meeting of the strip | FIX, N1, N2 |
| no circle | (S2), (S3) first parts -> version -> (3.5) -> Lemma 8 -> (S1), small flux; Remark (2) needs only (S2) | ok |

**N1 (small gap, complete repair; it was already in version 1, and I overlooked it in my first report).** k^n_s is the orbit of psi^n through **phi^n_s x_0**, h^n_t the orbit of phi^n through **psi^n_t x_0**. Lemma 8 for the pair (psi_t x_0,phi_s x_0) speaks of the orbits in S_n through the points **psi_t x_0, phi_s x_0** of M; these are other lines. The same in "small flux" for (x',phi_s x_0), and in 3.14 for (x_i,x_i): in S_n the orbit of phi^n through x' does not contain x_i = phi_a x'. [2], 3.4 uses this last case, too. *Exact text, after Lemma 8:*
"*Addition (moving base points).* (a) Let (Om,P) be a finite measure space, (x_n,y_n) -> (x,y) in measure on Om, and let the laws of (x_n,y_n) have densities with respect to mu_n x mu_n that are uniformly integrable on Y x Y' (Y, Y' of finite measure, the mass outside as small as we like). Then for a subsequence, for a.e. point of Om, the crossings of the orbit of x_n under phi^n and the orbit of y_n under psi^n converge, as in Lemma 8, to those of x and y. (b) The same is true for x_n = y_n = x, and for x_n = x, y_n = iota x, for a.e. x in M. *Proof.* (a) Let B run through countably many windows with generic sides. By the proof of Lemma 8 N^B_n - N^B -> 0 in measure on Y x Y'. So N^B_n(x_n,y_n) - N^B(x_n,y_n) -> 0 in measure on Om, and N^B(x_n,y_n) -> N^B(x,y) in measure, as one sees by approximating N^B by continuous functions. Take a diagonal subsequence. (b) We use (a) for the pairs (x',psi^n_t phi^n_a x'), x' in Y, |a|, |t| < 1; their densities are at most N_n, which converges in L^1 on Y x Y'. The orbits of phi^n and psi^n through phi^n_a x' are those of x' and of psi^n_t phi^n_a x' with shifted parameters. So for the number g^B_n(x) of the crossings for the pair (x,x) in S_n, and g^B(x) in M, g^B_n(phi^n_a x') -> g^B(phi_a x') in measure, and g^B(phi^n_a x') -> g^B(phi_a x'), too. As phi^n_a preserves mu_n and moves a set of finite measure only little for small a, g^B_n - g^B -> 0 in measure. With iota the same. QED (Since psi^n_tau preserves mu_n, too, the crossings for the pair (psi^n_tau x,psi^n_tau x) converge to those for (psi_tau x,psi_tau x), for a.e. (x,tau).)"
*In (S1) for M:* (a) with Om = {(x_0,s,t)} and the pair (psi^n_t x_0,phi^n_s x_0); the density at (y,x) is at most the number of the (s,t) with phi^n_{-s}x = psi^n_{-t}y, that is, at most N_n(x,y). So the crossings of h^n_t and k^n_s converge to those of h_t and k_s for a.e. (x_0,s,t); the rest of the text is right. *In "small flux":* (a) with Om = {(x',x_0,s)} and (x',phi^n_s x_0); density <= 2l. *In 3.14 and in [2], 3.4 (B)(2), (D):* (b). In [2], 3.4 (B)(2), "the F_n-line through psi_t x meets k_n near these two times" must read "the F_n-line through psi^n_{t-t_1}y": it is on k_n at the time 0 by definition, and near the time a(t) by the last sentence of the Addition.

**N2 (to be fixed, "small flux").** Three points. (1) The bound mu(phi^n_{(-2,2)}(P_n\H_n)) <= C_l om_1 r is false if Sig_n reaches up to +-l: a small charge shifts the lines by d <= om_1 r, and then the end pieces of the k^n_s, l-d < s < l, are outside of H_n, with a flux of order r. The text restricts Sig, not Sig_n. (2) For psi and H* one needs |t'| < r for the limit point; so T, T_n have to stay away from +-r. (3) "p^n_s in H_n" does not give |s_n-s| <= om_1 r: if the orbit of x_0 comes back near x_0 before the time 2l, the strip meets itself, and p^n_s can be in H_n only through another part of the strip. *Exact text (replaces the sentences from "We take Sig" to "<= C_l om_1r."):*
"We take Sig, Sig_n in (-l+om_1r,l-om_1r) and T, T_n in (-r+om_1r,r-om_1r); this costs 2om_1r. Let P_n^- be the set of the points k^n_s(t), s in Sig_n, |t| < r, that are not equal to any h^n_{t'}(s') with t' in T_n, |s'-s|, |t'-t| <= om_1r. They lie on pieces of orbits of phi^n that run through the strip and are none of the h^n_{t'}, t' in T_n; these pieces have a flux <= C om_1r and a length <= 2l+1. So mu(phi^n_{(-3,3)}P_n^-) <= C_l om_1r. In the same way H_n^- is the set of the points h^n_t(s), t in T_n, |s| < l, that are not equal to any k^n_{s'}(t') with s' in Sig_n, |s'-s|, |t'-t| <= om_1r, and mu(psi^n_{(-3,3)}H_n^-) <= C_l om_1r."
In (i) read "p^n_s in P_n^-" for "p^n_s not in H_n", in (ii) "p^n_s not in P_n^-" for "p^n_s is in H_n". Then |s_n-s| <= om_1r is true by definition, |s'| < l, |t'| <= r, and since p_s is not in H, t' is not in T. For psi: |t_n-t| <= om_1r, so |t'| < r, and since q_t is not in P, s' is not in Sig. The rest of the proof is right: (i) Fatou along the indices n of x_0; (ii) sets of measure >= c have a limit superior of measure >= c; Remark (2) gives the flux.

**N3 (cosmetic, 3.9).** (a) "Z has on the copies the old values": say "Z and eps". (b) Measurable choice: "for Sig in the measure algebra of (-l,l) it is a Borel condition on (x,Sig) that the image of ds dt on (I n Sig) x (-r,r) is <= mu for all I; so Sig_k can be chosen measurably in x; the s that have a partner form a null set and are removed." (c) A cross-section is a null set, so "points of this kind" needs: for a.e. c in (0,1) almost all points of its translate by phi_c are typical. (d) After the change of the flows null sets of t, s (psi_t x_0 in O_1'', phi_s x_0 in O_1') are removed from T, Sig. (e) (S2) for all I: use finitely many intervals of length 2del. (f) eps_j is used for weak limits and eps for the branch.

**N4 (cosmetic).** 2.3: "a third one in 3.10" must be "in 3.13". Section 6: constructor_B1_v2.md is replaced by constructor_B1_v3.md.

**Verdict 3.9: FIX (N1, N2). With these texts (S1), (S2), (S3) hold for M in the form of Definition 1, for both roles, for one version of the flows.**

---
## 3. Sections 3.10 to 3.14 and 5.1 (saved 14:15 PT)

| step | what I checked | result |
|---|---|---|
| 3.10 Embedding, Branch, (N) | constants (2 pi int_E\|Re g\|ds; 4 int\|grad W_{j,n}\|\|F_n\| <= 8e_j); limit for fixed tau by Lemma 7; no use of Fuglede for F | ok |
| 3.11 (c) | a* defined; eta, a_1 exist if the claim is false (z([0,a*]) is compact and avoids the end points); v_1, v_2 good for the same infinitely many n; order eta, a_1, l_1, G, then j, k, then v_0, r, n | ok (the exceptional set is C eta_j^{1/2}/l_1; harmless, j is chosen after l_1) |
| 3.12 | items now have (N), (P) and the stronger (S2); only (S), (E1)-(E3), (0.1) are used | ok |
| 3.13 excluded theta | countable for any choice of the subsequences (3.7); Lemma 9 gives the convergence of the whole sequence | ok, N5 |
| 3.13 separability | L^0 is separable and metrizable; an uncountable set has a point that is a limit of others; 1_Per(1+p) >= 1 on Per, so x is in Per_{theta_k} for large k and p_k -> p_0 | ok |
| 3.13 strips | dW = e^{-i theta}ds, so a = s cos theta_k, b = -s sin theta_k; rise <= 2P\|theta_k\| = r_k/4; bad s: flux of slits and of lines outside of T_n, divided by \|sin theta_k\|, <= C_P om; for n -> oo the law of b has a density <= chi/\|sin theta_k\| | ok |
| 3.13 contradiction | b not b' (\|b-b'\| >= p_0\|theta_k\|/2); labels b' whose period is not near p_0 have a measure o(r_k), so o(1) in s; a and a'-p' lie in one interval of length del; (S2). Order: n, then k -> oo for fixed om, then om -> 0, then P -> oo | ok |
| 3.13 no circle, no Lemma 8 | uses (S2), (S3) first part, 3.11; all orbits start at the same point x in S_n and in M, so N1 does not matter here | ok |
| 3.14 injective orbits | Lemma 0 in both roles, 3.13 | ok |
| 3.14 crossings | i not j: Lemma 8 as stated; **i = j: the bracket is not a proof** (N1) | FIX |
| 3.14 almost every l, order of the crossings, genus | finitely many crossings with \|s\|, \|t\| <= l+1, Fubini; different parameters on every segment; the graph of S_n lies in S_n/iota = S^2 | ok |
| 5.1 | as audited, with the direction theta (my issue 11) | ok |

**3.14, exact text.** Replace the bracket "[(x_i,x_i) is not a typical pair ... The same for (x_i,iota x_i).]" by "[For the pairs (x_i,x_i) and (x_i,iota x_i) this is part (b) of the Addition to Lemma 8.]"

**N5 (cosmetic, 3.13).** Lemma 9 needs both flows; so read "A direction theta is excluded if |Y_theta| > 0 or |Y_{theta-pi/2}| > 0 in 3.7 ..." ([2], 3.2 has it right). The letter k is used for the level of accuracy and for theta_k.

**Test of 3.13.** In a flat cylinder of direction 0 and length p_0 an orbit of direction theta_k comes back after the time about p_0 at the distance p_0|theta_k| from its start, so it cannot be closed with a period near p_0. This is the mechanism of the proof, and the proof uses only strips of width 8P|theta_k|, which exist without cylinders. On the torus of my first report (two intervals) the excluded directions are the rational ones, countably many.

---
## 4. Definitions and statements as they stand now (saved 14:15 PT)

- **Definition 1.** (S1) unchanged. (S2) has the new last sentence; this is stronger than the version that I audited and replaces my convention with the null set O_*. (S3), small flux: a local form of my issue 10. It is the form that 4.1 (b), (c) uses (I read these two proofs for this point only: ok). It implies the form in constructor_B1_v3.md: up to a null set B^phi is contained in phi_{[0,1]}P*, so mu(B^phi) <= 2om r, and the same for B^psi.
- **Definition 4.** Right order of the quantifiers, almost every l. New requirement: injective orbits; proved in 3.13, 3.14. So for a compact surface Theorem 3 leaves out the countably many directions with cylinders.
- **Theorem 2.** The statement that I audited. The existence part is now a little stronger (last sentence of (S2), injective orbits), and the countable set of theta has a third part (3.13). The uniqueness part has not changed. (S) and (P) hold for one and the same version of the flows.
- **Theorem 4 (a).** Corrected as in my issue 11; this is what 5.1 proves.
- (N) is now a condition on the surface; 3.10, 3.12 and 5.1 agree with this.

## Overall verdict of part R3: FIX

No theorem or lemma is false; one intermediate bound is false as written (N2 (1)). Three insertions are needed: the Addition to Lemma 8 (N1), the text for "small flux" (N2), one bracket in 3.14; N3 to N5 are cosmetic. With them I have no open point in 3.8 to 3.14 and 5.1. N1 and N2 are my own texts; I have derived them twice, nobody else has read them.
*Not checked:* Sections 1, 2, 3.1 to 3.7, 5.2 to 5.5; Section 4 and [2] only at the places named above (use of (S3) in 4.1; use of Lemma 8 in [2], 3.4).
