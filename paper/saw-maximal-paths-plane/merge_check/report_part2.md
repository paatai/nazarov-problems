Curated by Paata Ivanisvili

# Report R2: Sections 6.4, 6.5 and 7 (lines 619-799) of `main_merged.tex`

## Verdict

**FATAL: 0. MAJOR: 0. MINOR: 3** (two of them concern one sentence, line 530).

All statements of lines 619-799 are true as printed, for "K sufficiently large" where this is said: Lemma l:octagon, Theorem t:relink2, Lemmas l:rooms, l:long, l:curve, Theorem t:compare, Propositions p:strict, p:final, Lemma l:fewclosed, Theorem t:plane for p > p_c. The proofs prove them. I derived every inequality again and found no step that does not follow. The three points below are wording: in each of them the text that is used is right, but the text that is printed is ambiguous or weaker than what is quoted later.

Proposition p:link was used as a black box. I looked at its proof only for the question in MINOR 1.

## Issues

### MINOR 1. Line 530 (needed in line 644): an exceptional end may lie on J

In the proof of Theorem t:relink2 the end x_1 is the last site of the last piece. If s ends inside of Q, then x_1 can be an open site on J_Q. Proposition p:link says that all ends are open sites on J "with the exception of" x_0, x_1. Read literally, x_1 is then not an exception, there is exactly one exceptional end, and the proposition does not cover this case.

*Example.* K = 100 and s = (-1,50),(0,50),(1,50),(1,51),(0,51),(-1,51),(-1,52),(0,52),(1,52). The pieces are {(-1,50),(0,50)} and {(0,51),(-1,51),(-1,52),(0,52)}, so x_1 = (0,52) lies on J_Q and is open.

*Harmless:* the proof of p:link uses only the ports, and the links meet J only in ports (lines 597 and 613). So it covers this case without a change. The case does not occur in Section 7, where s, s_omega and t end outside of Q.

### MINOR 2. Line 530 (never used): a piece that consists of x_0 alone

A path can have one site. If {x_0} is a piece, with x_0 outside of E and J, and if one says that such a path has one end, then all hypotheses hold and (ii) is false.

*Example.* J = J_Q, Omega = Omega_Q, K = 100, all sites of O_Q \ D_Q open, pieces {(-5,-5)} and {(-1,50),(0,50)}, x_0 = (-5,-5), x_1 = (-1,50). No link can start at x_0. The sentence "Each of them has exactly two ports" in line 539 also fails.

If the ends are "the first and the last site", counted separately, the case is excluded; so this is an ambiguity. It does not occur in the paper: in lines 642-644 and 708 the pieces of x_0 and x_1 contain a site on J and a site outside of E and J.

**One new text for both points, line 530.**

Old: `All ends of pieces are open sites on $J$, with the exception of either no end or of two ends $x_0$, $x_1$ that belong to two different pieces.`

New: `All ends of pieces are open sites on $J$, with the exception of either no end or of two ends $x_0$, $x_1$ that belong to two different pieces. Each of these two pieces has a second end, different from the exceptional one. There is no other condition on $x_0$ and $x_1$; they can also lie on $J$.`

### MINOR 3. Line 635 (quoted in lines 745 and 755): the steps outside of Q

Property (1) of Theorem t:relink2 says that every step of s between two sites outside of Q is a step of s'. Line 745 quotes it as "the same steps between them", and this is the hypothesis in line 741. The converse is not in the statement and does not follow from (1)-(3). In line 755 the steps are not mentioned at all.

*Example.* K = 100, r = (20,50),(21,50),(21,51),(20,51),

- s = (-2,60),(-1,60),(0,60),(1,60),(1,61),(0,61),(-1,61),(-2,61),(-2,62),(-1,62),(0,62),(1,62),(1,63),(0,63),(-1,63);
- s'' = (-2,60),(-1,60),(-1,61),(-2,61),(-2,62),(-1,62),(0,62), then (1,62) down to (1,50), (2,50) to (19,50), r, (19,51) up to (19,63), (18,63) to (-1,63).

The path s'' has the properties (1), (2), (3) as printed, but it has the additional step {(-1,60),(-1,61)}.

*Harmless:* the path s' that the proof constructs has the same steps as s. Also (1) as printed is enough for the bound in line 741: if B' does not meet B and x is a site of s in the interior of B', then both steps of s at x are steps of s', and s' has only two steps at x.

**New text.**

- Line 635. Old: `$s'\setminus Q=s\setminus Q$, and every step of $s$ between two sites outside of $Q$ is a step of $s'$.` New: `$s'\setminus Q=s\setminus Q$, and $s$ and $s'$ have the same steps between sites outside of $Q$.`
- Line 648. Old: `so it belongs to a piece. This proves the three properties.` New: `so it belongs to a piece. The steps of $s'$ that do not belong to a piece have both ends in $J_Q\cup O_Q\subset Q$. This proves the three properties.`
- Line 755. Old: `and with the same sites outside of $B$.` New: `and with the same sites outside of $B$ and the same steps between them.`

## The statements, read literally

**Lines 619-620.** J_Q is a curve in the sense of Section 6.1, its sites have depth at most 4, D_Q is contained in O_Q, O_Q in the interior of Q, and O_Q \ D_Q is connected. Right.

**Lemma l:octagon.** Right for all K >= 100, for any state of the sites on J_Q. Tried: end points of a chord that are not sites, chords without sites, chords across the obtuse corners, arcs I with one site. The case u = u' in the proof is harmless (the other arc is one site). (H1) is sharp: a chord with i sites can cut off exactly i sites, i = 1,...,5. In (H2) an arc has at least 15 open sites and a closed curve at least K - 41 >= 59.

**Theorem t:relink2.** Right. Tried: last site in D_Q, in O_Q \ D_Q, on J_Q, in a cut corner, outside of Q; one piece only; blocks that touch J_Q without a site outside (they are dropped, and (2) allows this); blocks with one site; ends of the two paths on Omega_Q equal to (19,m) or (19,m+1); r with few sites; all sites of J_Q as ends of pieces.

**Lemma l:rooms.** Right; the bound for K depends on n_1, which is fixed before K. H is self-avoiding, the last column of a row is passed downwards because 12g - 2 is even, and the 5-squares begin at height 20 and at x_1 = 23.

**Lemma l:long.** Right. An arc with n sites has diameter at most n + 1.

**Line 679 and Lemma l:curve.** Right. The arc gamma may leave conv(Q) or lie on either side of J; both are treated. Exactly one of the two closed curves surrounds z_0 (three faces of J and gamma). If T(gamma°) = 0, then T(I) = 0. J may have long parts without open sites only up to diameter C_1 l.

**Theorem t:compare.** Right. For m(Q) <= 25 theta K^2 the choice s' = s is allowed. Small theta only makes K larger; theta < 1/100 is used for the square S_0. The ends o_1, o_2 and o_3, o_4 may coincide; two disjoint arcs exist in all cyclic orders.

**Proposition p:strict.** Right. Paths that do not visit Q are included, because nu <= rho/3. K_0 has to be large (for K_0 <= 2 nothing can be changed), and the statement says only that K_0 exists. Squares B at the border of Q cause no problem: the ends of s_omega and t lie outside of Q, and the changes stay in O_B.

**Property e:prop, Proposition p:final, Lemma l:fewclosed, Theorem t:plane for p > p_c.** Right. For small n (g = 0) the bound in l:fewclosed is trivial with a large C.

## Hypotheses at each application

| Line | What is applied | Check |
|---|---|---|
| 642 | l:octagon | K >= 100; the sites of O_Q \ D_Q are open by the convention of the proof |
| 642-644 | p:link (ii), J_Q, inside, Omega_Q | infinity not in E; pieces are disjoint, have no site in O_Q and a site outside of O_Q and J_Q by choice; all ends except x_0, x_1 are sites of s on J_Q, so open; at least two pieces, so x_0, x_1 are in different ones. Wording: MINOR 1 |
| 646 | one piece | p:link is not used; the next site of s exists because s visits O_Q, and it lies in O_Q \ D_Q |
| 676, 794 | Section 2.4 for closed sites in Z^2_* | 1 - p < 1 - p_c(Z^2) |
| 704 | l:curve for two values of j | both lie in [theta K, 3 theta K] for large K |
| 706 | (H1), (H2) for J_1 and J_2 | (H1): for i = 1 Omega and z_0 lie in the same part; for i = 2 the part without Omega is bounded and does not contain z_0. (H2): a closed curve with diameter < 2C_1 l cannot separate; otherwise it contains an arc in conv(Q) of diameter >= C_1 l, also if it leaves conv(Q) |
| 708 | p:link (ii), i = 1 | s visits E_1; first and last block are different pieces; ends on J_1 are open because s is in T(Q) |
| 710 | p:link (i), i = 2 | infinity in E_2, and Omega surrounds J_2 (stated in line 704); u starts and ends in E_2, so all ends lie on J_2; at least one piece |
| 745 | t:relink2 for s_omega, r = H | first site outside of Q, so outside of B; visits O_B by G_B; last site outside, so (3) applies; K_0 >= 100. Wording: MINOR 3 |
| 751 | l:reflect with H | ends of t outside of Q; t has no site in D_B \ H, and N_j is contained in D_B |
| 755 | t:relink2 for t, r = H | t visits O_B, shown just before. Wording: MINOR 3 |
| 773 | t:compare and p:strict | depth >= 3 theta K gives distance > 3 theta K; 25 theta < nu; a step with an end outside of Q has no end in the interior of Q, so s' is a variant in the sense of line 177; the same holds for a change in a K_0-square |
| 784 | l:longer, b = K^2 | s has no end in Q; every s* in the definition of "variable" lies in T(Q) and visits the same deep site, so e:prop gives a variant of s* |
| 798 | p:final, l:fewclosed | right; delta has to be made smaller once |

I also checked Lemma l:longer itself. The current path keeps its sites and steps in Q_j until step j; the last bk sites stay the last ones because all their steps have an end outside of the sets Q_1,...,Q_k; the sets I are recognised from t^I.

## Inequalities derived again

- **Line 659.** K - 54 <= 12g <= K - 43; 2g n_1 >= (K-54) n_1/6 >= n_1 K/7 for K >= 378; (K-56)(K-54-6n_1) >= K^2 - (110+6n_1)K >= K^2 - 120 n_1 K.
- **Line 688.** T_w(S) <= 4K, t <= l^2 ln(4K) <= 2 l^3 at open sites, then <= 2 l^3 + 2C_1 l at all points.
- **Lines 690-698.** At most 5 + 1 open sites on an arc to the border or to S_0; T_w(I) <= 5 exp(2C_1/l) w(y) <= 6 w(y); a C_2 l/2 - 1 = 2aC_1 l + 20 l - 1 >= 19 l; 19 l/2 > 6; 5 exp((2C_1+C_2)/l) < 6 for large K.
- **Line 710.** Sites not inside of J_2 have depth <= 3 theta K - 1; there are at most 12 theta K^2 of them.
- **Lines 739-755.** K_0^2 - (K_0-40)^2 <= 80K_0; 600/7 > 85; 120 * 600 = 72000; (2K_0-1)^2 <= 4K_0^2; 4K_0^2 h = 1/5; 80K_0 - 85K_0 = -5K_0.
- **Lines 757-765.** Independence of the sites in O_B and outside; double counting with |O_B| >= K_0^2/2; rho/2 - h - pi >= rho/4; so E X_Q >= c_* rho K^2/5 and rho_h <= rho - h c_* rho/5.
- **Lines 780-784.** 11 * 2 = 22; 1/48 - 1/400 >= 1/60; 1/60 - 1/240 = 1/80, and v/80 - 2 >= v/100 for v >= 800; the exponent is about n/(200K^4).
- **Lines 792-794.** |x|_1 <= 2g - 1, so at most 2g closed sites; (1-theta_1) * #closed <= 2g <= (1-theta_1) eps n.

## Computations (finite checks, not part of the proof)

- **Octagon,** K = 100, 101, 117: all pairs of chord ends with at most 5 sites. (H1) holds and is sharp. At least 15 open sites from J_Q to Omega_Q.
- **Rooms,** n_1 = 1, 2, 3, 7, K from 130 to 777: path, ends, position in D_Q and the property of the 5-squares hold in all cases. Both bounds hold for all tested K >= 378.
- **Theorem t:relink2,** K = 100: 5870 configurations of ends on J_Q with arbitrary matchings, and 3266 real self-avoiding paths (793 with one piece, 2022 with x_1 on J_Q). (1)-(3) hold in all cases.
- **Three partitions:** the claim in line 780 holds for all multiples K of 3 from 6 to 1500.
- **Sections 7.1-7.2,** exact analogue on a cylinder (J minimises the number of open sites, (H2) imposed), 166 samples: (H1) held for 2.48 million chords, and p:link gave the links in all 34400 trials.
- A first planar test, with J minimised only in a narrow strip, did show violations of (H1) and missing links. All 4139 violating chords left the strip, so the exchange was not available there, and (H2) failed in the same samples. This is a defect of that test and not evidence against the paper.
