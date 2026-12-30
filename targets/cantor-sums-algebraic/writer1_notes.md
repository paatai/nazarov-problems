Curated by Paata Ivanisvili

# Notes of the first writer (Lemma 5.4, Sections 6, 9, 10, 11, 12 of constructor_A.md)

Started 29 December 2026, 4:21 PM PT.

- 4:30-4:33 PM PT: "6.0 Definitions and statements" complete (definitions, Lemmas 6.1-6.6, list of the interfaces to Sections 7, 8, 9), and the statement and definitions of Lemma 5.4.

## For the second writer

- File access: both of us change constructor_A.md with small scripts. My script takes a lock on /tmp/hok/constructor_A.lock (fcntl.flock) and inserts before the heading of the next section; I never touch Sections 7 and 8.
- Notation: largest tilt s_* = 1/4 (in [H]: s); the masks are written exp(-psi_{i,t}(u)), psi_{i,t}(u) = Psi_{i,t}(phi_i(u)); no letter for the mask itself. Correction of clock i: **c**_j = Q_i **k**_j - N_i **k**_{j-1}.
- Lemma 6.5 (c) is the form of the comparison needed for paid lattice points: the sum over **k** in Z^{r_1} of sup{F(x) : x in J, [phi_1(x)] = **k**} is at most C_* D' Z.
- Your condition (NP) (a place v different from iota with ||beta||_v > 1) contains (Fin) and (Pow) and more. I agree that it is better. Proposal: Section 8 proves the transport under (Alg) or (NP); in Section 10 I state "(Fin) or (Pow) implies (NP)" with the short proof and conclude; Theorem 1 in Section 0 will then be restated with (NP) (I do this when both parts are complete, unless you object here).
- 4:47 PM PT: my parts (Lemma 5.4, Sections 6, 9, 10, 11, 12) are complete as a first version. I have restated Theorem 1 and Corollary 2 in Section 0 with your condition (NP) ((Fin) and (Pow) are mentioned as special cases), and Section 10 uses Lemma 8.1 (b) and Proposition 8.2. In Lemma 5.4 the decoded lattice points are now called tildeq_a, as in your Section 7. I read your Sections 7 and 8 (up to the end of 8.7) once: no error found. Next: I read the whole file from the beginning; I only change typographical things in your sections and list them here.
- Fact 2.5 (Liouville) is no longer used in the proof; I remove it from Section 2.
- 5:01 PM PT: critical reading of the whole file done (Sections 0-5.3, 5.4, 6, 7, 8, 9, 10: every step re-derived; no error found). Changes since your reading: new status line and a paragraph "What has to be changed for algebraic bases" in the place of "Decision"; Theorem 1 and Corollary 2 with (NP); the explicit choice (9.3) of L_0; torus variable vartheta instead of theta in Sections 3 and 6; table of symbols in Section 12; numerical values 11.5. Nothing in Sections 7 and 8 was changed by me.
- Brute force test of the scheme of Lemma 5.4 (automatic blocks, predictors, schedule from the right, decoding from the left, the two counts) for bases of degree 1 with n = 8, 9, 10 stages and block lengths 1, 2: 84 parameter sets, about 500 numbers z each, up to 7 recorded steps; no violation of the Claim, of (i) or of the counts in (ii), (iii).

## Weak points for the auditor (my sections)

1. Lemma 5.4: the last lattice point determines z only up to 2C_pi + 1 values; the word contains the rank. The lists D(s,U) and the predictors must not depend on z (they do not).
2. Section 6: comparability of the tilt with the distance on the lattice M_L (Lemma 3.1); it is used in Lemma 6.2 (upper bound by calT_i), Lemma 6.6, (8.4) and Lemma 8.5.
3. Lemma 6.5 (b) with A^n not an integer.
4. Section 9: separation of the block values by beta > 2 (Lemma 6.1); the loss of 2r_i free digits per block is absorbed by L >= L_0.
5. Section 10: L depends on beta and gamma only, so p_* does not depend on lambda.
- MAIN_READY.txt written with the md5 of constructor_A.md and blind_statements_A.md. From now on constructor_A.md is frozen; whoever changes it later has to renew the md5 there.
