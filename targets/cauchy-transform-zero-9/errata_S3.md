Curated by Paata Ivanisvili

# The flux part of (S3): where B1, B2, B3 use it, and whether the new form suffices
Constructor B, Wed Dec 30 12:48:47 PM PST 2026. Occasion: n054_C1_R3_audit_hostile.md, issue 10.

**Answer.** The flux part of (S3) is used at exactly one place in my texts: Lemma 0 of B1 (versions 2, 3), step (f), at a null set of times. The new form suffices there, with one more sentence (Fubini in the parameter t), *if it is stated for orbit pieces*. Stated for whole orbits it does not suffice.

**1. The new form must speak of orbit pieces.** The proposed text says: "every orbit O of psi is one of the k_s, s in Sig, or meets h_t for almost no t in T, up to a set of orbits of flux <= om r". If psi is ergodic (the usual case for mu(M) < oo), a.e. orbit of psi contains one of the k_s, s in Sig, because the orbits through {phi_s x : s in Sig} fill M. So for every surface with an ergodic psi the sentence is true and says nothing about the other passages of the same orbit through H; also "a set of orbits of flux <= om r" has no meaning for whole orbits. *Exact text that I propose for Definition 1:*
> (S3), second part. Let B^phi be the set of the points v in M for which the orbit piece {phi_a v : -1 <= a <= 0} meets k_s((-r,r))\H for a set of s in Sig of positive measure, and B^psi the set of the v in M for which {psi_a v : -1 <= a <= 0} meets h_t((-l,l))\P for a set of t in T of positive measure. Then mu(B^phi) <= om r and mu(B^psi) <= om r.

This is the old condition mu(phi_{(0,1)}(P\H)) <= om r, mu(psi_{(0,1)}(H\P)) <= om r, except that a crossing counts only if it occurs for a set of parameters of positive measure. The proof of R3 (Lemma 8 and Fatou) seems to give this form, if "the orbit of x'" is replaced by "the orbit piece phi_{[-1,0]}x'"; I have not checked 3.9 myself.

**2. Lemma 0 with the new form.** For t in T let B_t be the set of the v for which {psi_a v : -1 <= a <= 0} meets h_t((-l,l))\P. The set of the pairs (t,v) with v in B_t is analytic, so measurable, and
 int_T mu(B_t\B^psi)dt = int_{M\B^psi} |{t in T : v in B_t}| dmu(v) = 0.
So mu(B_t) <= om r for a.e. t in T. In Lemma 0 the point y = psi_t x is chosen with t from a subset of T of positive measure; so t can be chosen with this property. *Exact changes:*
- (c), after "E_d(y) > E_d(x)-e.": "By Fubini's theorem and (S3), second part, we can choose t such that also the set B_t of the v for which {psi_a v : -1 <= a <= 0} meets h_t((-l,l))\P has a measure <= er."
- (f), instead of "If phi_s y is not in P, then v is in psi_{(0,1)}(H\P), a set of measure <= er by (S3).": "If phi_s y = h_t(s) is not in P, then v is in B_t, a set of measure <= er."
Everything else in Lemma 0 uses only (S2) and the first part of (S3). The exchanged statement uses the same with phi and psi exchanged.
*Test:* in the counterexample 4.1 of n054_B1_audit_hostile.md the new form fails, as it must: every v on a U_1-line meets h_t\P for all A-lines that its piece of length 1 crosses, a set of t of positive measure; so mu(B^psi) is about |U_1 n (0,u)| > 0 for all small r.

**3. The other places.**
- B1: 1.3 uses (S1), (S2). 1.1 except Lemma 0 uses (S2). All other sections use (S) only through (1.1) and 1.3. So nothing else changes.
- B2: (S) is used in 3.2 ((S1), (S2)), through B1, and through Lemma 1, 1.3, (1.6) of constructor_1.md; by R3 these use only the first part of (S3). Nothing changes.
- B3: (S) is used only through the same statements of constructor_1.md and, in the last sentence of Theorem B3, through Theorem B2. B3+ (positive measures) does not use (S). Nothing changes. The new form is used in blind_statements_B3.md, where Definition 1 is repeated.
**4.** The new form is in constructor_B1_v3.md (Section 0 and Lemma 0).
**5.** Section 3.9 needs a repair for another reason (note_Lemma8.md: Lemma 8 there counts crossings at a null set of times without proof). What B1 needs is only the conclusion of Lemma 0, (S4) in that note: null sets of times carry no flux. (S4) can NOT replace the second part of (S3) in Section 4 of constructor_1 (note_Lemma8.md, item 4); so the second part has to stay, in the form of item 1.
