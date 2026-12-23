Curated by Paata Ivanisvili

# Paper audit 2: `paper/coloured-noise-factorization/main.tex`

Audited file: `main.tex` (draft 1, 856 lines, 20 pages), md5 8176290b698af727b9c4374359c55021. This is the version named in `STATUS.md` (04:49 PT); the task named the earlier md5 a1c438d6356c4dcc6c7293515840a9bf. Started 22 December 2026, 04:50 PT; first full version 05:16 PT; final version 05:18 PT. The md5 of `main.tex` was the same at the end.
Written without looking at the files of the first auditor. The proofs were read as new; the target's `AUDIT.md` was opened only after the first complete reading.

## Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 2 (M1 credit, M2 one sentence of the introduction that is not proved), MINOR 5. All repairs are in `code_audit2/fixes.diff`. Theorems 1–4, all lemmas and propositions and Remark 10.1 are correct as printed, and their proofs are complete, up to the small points m4 and m5.

| Statement | Proof complete and correct? |
|---|---|
| Section 2.2 (measurability, moments), (2.2) | yes |
| Lemma 3.1 (identities (3.3), (3.4)) | yes |
| Lemma 3.2 (bounds (3.5), (3.6)), classes (F), (G), (M); Lemma 3.3 | yes |
| Lemma 3.4, (3.11) | yes |
| Lemma 4.1 (transform, independence of h), Lemma 4.2 (local limit theorem) | yes |
| Theorem 1 (a)–(d) | yes |
| Lemmas 5.1, 5.2 (sums over clusters) | yes |
| Lemma 6.1, existence of the limits, (6.2) | yes |
| Theorem 2, continuity in the tilt with the exponent min{gamma,1} (one check before) | yes |
| Proposition 7.1 and Theorem 3 (a), exponent min{gamma,1}/2 (one check before) | yes (m4, m5) |
| Theorem 3 (b), (1.8), the range o(t-s) (one check before) | yes |
| Propositions 9.1, 9.2 | yes |
| Proposition 9.3 (a), (b) (one check before), (c) | yes |
| Theorem 4 | yes |
| Remark 10.1, with the renewal argument that is new in this text | yes |

## Issues

### MAJOR

- **M1 (credit; Section 1.4, "Independent environments").** The first factorization beyond the L² region is not cited: S. Junk, *Local limit theorem for directed polymers beyond the L²-phase*, J. Eur. Math. Soc. (2025, published online), arXiv:2307.05097, Corollary 1.6: for |x-y| <= (t-s)^sigma, sigma < 3/4, with factors on disjoint time windows, if the point-to-line functions are bounded in L^p for some p > 1+2/d. The paper cites for this region only the later preprint of Junk and Lacoin, which itself names Junk's paper as the first result (its Section 1.2). A reader would take the later paper for the first one, and the wider range 3/4 is not mentioned. [fixes.diff: one sentence and one reference]
- **M2 (a claim that is not proved; Section 1.3, after Theorem 3).** "Theorem 3 differs from (1.2) in two points, and in general both changes are necessary." For the mean this is Proposition 9.3 (b), (c). For the drift the text proves only that m is not 0 in general (Proposition 9.3 (a)); it does not prove that the formula *without* tilts fails near y = x if m is not 0. [fixes.diff: the claim is restricted to the mean. The claim is true: a complete proof, of a stronger statement for all fields, is in `optional_additions.diff`; see Section 4.]

### MINOR

- **m1 (abstract, first sentence).** "the point-to-point partition function is the product of a forward and a backward limit, up to an error that is small in L¹": the partition function *divided by its mean*. [fixes.diff]
- **m2 (Section 1.4, "Fields correlated in time").** J. Chen, arXiv:2412.14712 (2024, unrefereed), Theorem 2.5, treats the simple random walk on Z^d, d >= 3, in Markovian fields whose dependence decays exponentially in space and time, at small beta (equality of the quenched and the annealed free energy). It belongs in this list. It does not contain a factorization. [fixes.diff]
- **m3 (Section 1.6).** "We do not know whether the limits in Theorem 2 are positive almost surely." For theta = 0 and the fields of Dunlap, Gu, Ryzhik and Zeitouni positivity is part of the statement of their Theorem 1.1 (the printed proof has no separate argument for strict positivity). [fixes.diff: "We do not discuss whether ...", with this reference. The question has a short positive answer for all three classes; see Section 4.]
- **m4 (Section 7, second paragraph of the proof of Proposition 7.1).** The bound for the mass of the full paths needs the factor (2 pi T)^{-d/2} in the bound for p_T(y-x) and the lower bound for the normalizing number; as printed one loses T^{d/2}. This would be harmless, but the stated reason does not give the stated bound. [fixes.diff]
- **m5 (Section 7, case (3) of "Other families").** "A[G_i;omega] is, as above, ... the product": above the cut is at the block mid = [N/2], and this block is not always well inside G_i in case (3). Cut in the middle of those blocks of G_i that lie between I_L and I_R (at least N/4 blocks). [fixes.diff]

## 1. The special points of the task

1. *Inequalities in the cluster expansion.* All checked. Class (F): even and odd blocks and Cauchy–Schwarz, resp. L⁴ norms; the slab of width rho/2 stays separating for the extended paths; interpolation with kappa = q̄/q. Class (G): the sum of |b| is at least |J|-1, at most four bonds for each pair (i,j). Class (M): Finner's inequality with exponents p_i = P exp(c_0 i/2) (a block lies in the covers of 2i+3 values of k, for each of the two paths); factors are replaced one after the other, so the number of factors enters only as 2^{|A|+|A'|}. Lemma 5.2: the maximum of the m_i is at least U/n, so the powers of n are absorbed by (C eps)^n. I tested the identities (3.3) and (3.4) with my own code in exact rational arithmetic in six small models of the three classes, also for paths that are defined on a part of the blocks (`check_identities.py`, `check_identities.txt`): all hold.
2. *Expectation and limits.* All expansions are finite (F) or absolutely convergent (G, M; (3.7), (3.8)). Limits of the point-to-line functions: Cauchy sequence along 2^k T with one common block length, then rational ratios, then continuity in T by (3.11). Theorem 4, Step 1: L¹ convergence of uniformly integrable martingales and conditional independence; all variables are non-negative.
3. *Measurability of the factors.* Path integrals of the field are measurable for the right sigma-fields by Section 2.2 (i); this is needed, because the field is not continuous. In class (M) the inclusion of the time window of (M1) in the cover uses h >= 1 and half-open blocks; it is correct. In (M3) the two unions of open balls are disjoint.
4. *Dependence of beta_1 on the field.* Stated before Theorem 1: beta_1, tau_1, c_1 and all constants depend on d, gamma and the law of the field. This is what the proof gives (beta_0, c_0, r_0, C_0, q enter). The estimates are uniform in the block length h.
5. *Range.* (1.8) and the range |y-x-m(t-s)| = o(t-s) follow from Theorem 3 (b) as stated. The bound |theta(v)| <= 2|v-m| is proved in Section 4.3. The last statement of Theorem 3 has no rate, and none is claimed.
6. *d >= 3.* It enters only through transience: the sum over g of g^{-min(q̄,d)/2} = g^{-1-gamma} in Lemma 5.1 (a), and Sobolev's inequality and the Green function in Section 10. Theorem 1 uses neither d >= 3 nor the decay in space.
7. *Abstract and introduction.* Correct, except M2 and m1. "To the best of our knowledge ... new" is well worded, and Theorem 2 is claimed only "in this generality".
8. *Readability.* Good. Section 1.5 explains the proof well. The constants eps are introduced in Section 2.1.

## 2. Literature

Checked in the originals: Hurth–Khanin–Navarro Lameda–Nazarov, Theorem 2.3 and the quotation; Hurth–Khanin–Navarro Lameda, both preprints; Junk–Lacoin, both; Comets–Cosco, Conjecture 4.3.2; Vargas, Theorem 2.9; Lacoin, Theorem 1.2; Dunlap–Gu–Ryzhik–Zeitouni, Theorem 1.1 (rate and class of fields); Cosco–Nakajima–Nakashima, Theorem B.1; the two companion papers. The descriptions in the text are right. Bibliographic data were compared with Crossref; they agree (Crossref has no volume and pages yet for [JL26a]).
Not checked in the original: [Sh26], Theorem 1.5 (I saw only the metadata of the record; the text calls it an unrefereed preprint and says "states"); Boldrighini–Minlos–Pellegrinotti (the text says that only the abstract is known); Kifer, Theorem 6.1 (I know it through Hurth–Khanin–Navarro Lameda–Nazarov); Betz–Spohn, Mukherjee, Ioffe–Velenik, Polzer, Sinai.
Search for earlier results (arXiv, 05:00–05:03 PT; factorization formula, local limit theorem, polymers with time correlations, coloured noise): I found no factorization formula for noise that is correlated in time. The nearest results are Dunlap–Gu–Ryzhik–Zeitouni (stationary solution, theta = 0), which is credited correctly, and Chen (m2).

## 3. Style

Author line and pdfauthor are right; the disclosure sentence occurs exactly once, in the Acknowledgments; no other names of project members, companies or products; no e-mail addresses; no internal words. The file compiles without warnings.

## 4. Optional additions (new; they need a second check before they are used)

`code_audit2/optional_additions.diff`, to be applied after `fixes.diff`; complete proofs in the text of the paper (about two pages).

- **Proposition 6.2: the limits are positive.** This answers the question in Section 1.6. (a) Cov(Z^inf_x, Z^inf_x') tends to 0 as |x-x'| tends to infinity: in the expansion for two paths that start at x and x' only the first gap changes. (b) The limits satisfy the Markov relation between the times s and s+r. (c) If Z^inf_{x,s} = 0, then by (b) Z^inf_{y,s+1} = 0 for almost all y, so all averages over balls vanish, but by (a) they converge to 1. Consequence: ln Z - ln<Z> - ln Z^inf - ln Z_{-inf} tends to 0 in probability in the range of Theorem 3.
- **Proposition 8.1: the range o(t-s) is optimal, and the tilts are necessary.** Let beta be small and not 0, and let the field be not constant. If |y_k - m T_k| <= c_1 T_k and the formula with the two limits for theta = 0 holds in L¹ along (y_k, T_k), with *any* numbers in place of the mean, then y_k - m T_k = o(T_k). Steps: mixing in time and Theorem 3 (a) give Z^{inf,(theta)} = Z^inf almost surely with some theta that is not 0; the difference of the two Markov relations for a small time step shows that Z^inf is invariant under translations in the direction of theta, so by Proposition 6.2 (a) it is constant; then the partition function over a short time is deterministic, and so is the field. For m not 0 and y = x this proves the sentence of M2.
- One remark after Theorem 1 (see point 6 above), and the corresponding sentences in the abstract and in Sections 1.3 and 1.6.

I have checked these proofs twice myself, but nobody else has.

## 5. Files in `code_audit2/`

- `fixes.diff` (md5 98c213d4a3f99648740265ac753eb5b5): 8 hunks, for `patch -p1` in the folder of `main.tex` with md5 8176290b698af727b9c4374359c55021. Tested on a copy: applies cleanly, 21 pages, no warnings.
- `optional_additions.diff` (md5 01e8e4832944491f81b5135ea3eee52f): 6 hunks, on top of `fixes.diff`. Tested: 23 pages, no warnings.
- `check_identities.py`, `check_identities.txt`: the test of point 1 in Section 1.

For the merge: `fixes.diff` first. If the optional additions pass a second check, they replace the weaker wording that `fixes.diff` gives to the sentence of M2 and to the sentence of m3.
