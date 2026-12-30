Curated by Paata Ivanisvili

# N133, constructor A: errata and additions to the frozen report `constructor_A.md` (md5 4e0b47828af73574977476dee73b75b1)

No gap in the proof is known to me at the time of writing (each entry says what it concerns). Newest entries at the end.

**E1 (header of the report, times and extent of my own checking; Tuesday 29 December, 20:21 PT).** The header says "re-read line by line until 20:10 PT; report assembled 20:30 PT". These times are wrong: the file was saved at 19:58:49 PT. Before the freeze I read Part III once, between 19:53 and 19:55 PT.
That was a reading, not an independent derivation, and it should not be counted as a check. Part I was written earlier and read once. A full re-derivation of all lemmas of Parts I and III (every constant and every power of the logarithm) was made on paper after the freeze, between 20:13 and 20:19 PT; it confirmed the text, except for E3 and E4, which concern only the proposed sheet text.

**E2 (exact place of the two cited theorems).** Both are in F. Nazarov 1993 (English translation, St. Petersburg Math. J. 5 (1994), 663-717), checked in a local copy of the source text. (TN) is Theorem 1.5; it is stated there for I = [-1/2,1/2], with the remark that a linear substitution gives every interval.
(UP) is Theorem 2.2: ||f||^2 <= 130 e^{66 mu(E) mu(Sigma)} ( int_{R\E}|f|^2 + int_{R\Sigma}|hat f|^2 ) for all f in L^2(R) and all E, Sigma of finite measure. So A_0 = 130 is possible in III.0. The upper bound and Corollary 3.7 are in Section 3.4 (Theorem 3.6), the sharpness is in Section 4.3.

**E3 (proposed sheet text, Section 8).** "The inequality D_{m+1} <= C n^3 D_m for the Gram determinants, averaged over all shifts" has the wrong power: the averaged inequality is av D_{m+1} <= C n^5 av D_m, as in I.4, formula (3) (kappa_1^2 <= C n^3, and the averaging costs (m+1)^2). The proof in I.4 is correct as written.

**E4 (proposed sheet text, Section 8).** "at the price n rho log^C n" and "at most n rho log^C n rounds" should read (n rho + 1) log^C n in both places. The proof in III.7 has N = n max(rho,1/n) and is correct as written.

**E5 (cosmetic points in Part III; first entered 21:28 PT, lost when the shared folder was synchronized at 21:29 PT, restored 21:48 PT).** They come from a hostile check of Part III that I started at 19:59 PT with a separate reader (verdict: correct; no gap; Part I / Theorem R was NOT part of that check). None changes a statement or a constant's role.
 (a) Lemma 3, step (1): V' can stick out of I by w/2, so |y-a| can be slightly larger than 1; the bound is 2 log(1+2/w) <= 2 log(4/w), as used.
 (b) Lemma 4: (PL) is stated for eta not 0; for real z the bound follows by continuity.
 (c) III.2: "the n frequencies" and "the n-1 gaps" mean "at most n" and "at most n-1" (E_n allows zero coefficients); all later uses are monotone in n.
 (d) Lemma 6 uses 4M_1/b <= 1/w, i.e. n >= 8C_6; this is covered by the assumption n >= n_0 made in III.2, but the lemma should say so.
 (e) Lemma 7, (T2): the intervals of G_k have total length up to 3, not 1; this is absorbed in the constant C.
 (f) Order of the constants: C_1, ..., C_7; then C_8, C_9; then K_1; then c_2, c_3; n_0 last. No constant depends on a later one.

**E6 (literature, Section 6 of the report; entry of 21:47 PT; missing credit).** For REAL exponents the inequality of Theorem B at the centre is known, even without logarithms: P. Borwein, T. Erdelyi, *Pointwise Remez- and Nikolskii-type inequalities for exponential sums*, Math. Ann. 316 (2000), 39-60, Theorem 2.1:
 for f(t) = a_0 + sum_{j<=n} a_j e^{lambda_j t} with real a_j, lambda_j and |f| <= 1 on a subset of [-1,1] of measure >= 2 - s, 0 < s <= 1/2: exp(c_1 n s) <= sup|f(0)| <= exp(c_2 n s). (Statement read in the authors' online copy.) The proof uses Descartes systems, which do not exist for imaginary exponents.
 The report should cite this next to Nazarov 2000 (integer frequencies on the whole circle). Theorem B concerns arbitrary imaginary exponents (real frequencies) and an interval; for this case the verdict "new as far as we can tell" is unchanged. The proposed sheet text (Section 8, "Novelty and credit") needs the same sentence.

**E7 (optional simplification, not a correction; entry of 21:52 PT; derived once, not independently checked).** The trace bound in Lemma 3, steps (1)-(2), has a shorter proof without a logarithm. Let V_q be translation invariant, dim V_q = q, l_0 = 1 - kappa, I = [0,1], and for a in [0,kappa] let K_a be the reproducing kernel of V_q in L^2(a,a+l_0).
 Since f -> f(. + a) maps V_q to itself, K_a(y,y) = K_0(y-a,y-a), and int_0^{l_0} K_0(t,t) dt = q. Hence (1/kappa) int_0^kappa ( int_{V' cap (a,a+l_0)} K_a(y,y) dy ) da <= q|V'|/kappa. So for some a the trace is <= q|V'|/kappa, with no factor Lam; a and b = a + l_0 can also be chosen outside V + [-w,w], because
 this excludes only a set of a of measure <= 2v < kappa/4 (take the mean over the rest). [For |y - a| the requirement dist(y, bd I) >= kappa is replaced by >= 2 kappa.] The rest of the proof is unchanged and gives
   log|P(y)| <= C (1 + q v/kappa) Lam + C log(eq).
 With this form Case B of Proposition 9 has ell^8 (mu+D) v instead of ell^13 (mu+D) v, the threshold for Case A becomes v >= c_2 ell^{-8}, Proposition 9 holds with ell^10, Theorem L1 with log^{12}(en), and Theorem A with log^{15}. The frozen text is correct as it stands; this only shortens it and lowers the powers.
