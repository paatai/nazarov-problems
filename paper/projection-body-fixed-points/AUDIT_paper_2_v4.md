# Paper audit 2, version 4 — Paper 94 (`paper/projection-body-fixed-points/`)

Auditor: paper auditor 2 (version 4), 2026-12-10, from 11:13 UTC.

Files audited: `main.tex` md5 `8b0cb4fc50dec7c4229cfa01ec3283b7` (commit `40c3b3ce`; checked), working-tree `main.pdf` md5
`172561e8199bc96abe229abe0558f559` (checked, 40 pages); `STATUS.md` (section "Version 4"); `code/`. Compared with version 3
(`1f79649b`, `main.tex` md5 `28b91cb2a5aebe3754bcf66411d88e6a`, checked). Sources read: `targets/ROLES.md`, `AUDIT.md`
(sixth pass to the coordinator's verdict), `constructor_F.md`, `audit_hostile_F.md`, `blind_reconstruction_F.md`,
`blind_statements_F.md`. Not opened: `AUDIT_paper_1_v4.md`, `code_audit1_v4/`. No git write command was run; nothing outside
this report and `code_audit2_v4/` was written (builds and reruns in `/tmp`). At most 2 cores; every computation on one thread.

## Verdict

**PASS WITH FIXES.**

The mathematics of the new §4.10 is correct. I read every proof, and I verified the uniform certificate with my own exact
code, built from the typeset equations of Proposition 4.18 for N = 2, ..., 10, together with Lemma 4.35, Lemma 4.36(i) and
(iii), the S_N-equivariance, the orbit convention and Remarks 4.43(b) and (c). Perturbing a typeset sign breaks the
certificate. Everything that version 3 left open (Lemma M, case (iii) of Theorem A, the (P_5) slices, the qualifiers n >= 5)
is updated in every place. The scope is stated correctly throughout: a classification for (FP) with finitely many atoms, only
exclusions for (P2), and infinitely many atoms, Lemma S, strictly convex fixed points and higher dimensions left open.
Numbering, cross-references, build, md5s and the code reruns are in order.

The required fixes are four minor corrections of wording, disclosure and markers (six Old/New replacements). None of them
changes a statement or a proof.

## Required fixes (all graded minor)

Each Old string occurs exactly once in `main.tex`, checked by `code_audit2_v4/a2v4_fixes_check.py`. That script also applies
all six replacements to a copy (`/tmp/a2v4_patched_main.tex`). The patched copy compiles in four passes with 0 errors, 0
warnings, 0 overfull boxes and no undefined references; it has 41 pages instead of 40 because of R3.

**R1 (minor). The orbit reading in the abstract and the introduction.** Definition 4.37 and the sentence after it stress that
each distinct image is taken once, and that counting every relabelling gives a polynomial with 53 negative coefficients
already at N = 2 (my code confirms this). The abstract and the introduction say that the multipliers are obtained "by summing
over the permutations", which is the reading that fails.

- (a) Old: `with multipliers obtained from $143$ representatives by summing over the permutations of the $n-1$ collinear atoms,`
  New: `with multipliers obtained from $143$ representatives by summing their distinct images under the permutations of the $n-1$ collinear atoms,`
- (b) Old: `the multipliers are obtained from one list of $143$ representatives by summing over the permutations of the lines (Theorem~\ref{thm:uniform});`
  New: `the multipliers are obtained from one list of $143$ representatives by summing their distinct images under the permutations of the lines (Definition~\ref{def:orbit} and Theorem~\ref{thm:uniform});`

**R2 (minor). The blind reconstruction's disclosure is incomplete.** According to the header of `blind_reconstruction_F.md`,
the summary the blind reconstruction saw contained the check "Q^(7) >= 0, Q^(8) - Q^(7) >= 0 on monomials with <= 6 indices".
The credits paragraph reports only "a finite check at N=7,8". The same paragraph credits the blind with deriving "the index
bound" itself, so it should say that the bound 6 appeared in the check it saw.

- Old: `the affine law of Lemma~\ref{lem:affine} and a finite check at $N=7,8$)`
  New: `the affine law of Lemma~\ref{lem:affine} and a finite check at $N=7,8$ on the monomials with at most six indices)`

**R3 (minor). One-pass marker for the refinements in Theorem 4.40 (the writer's flagged item 2).** Both passes proved the
nonnegativity for every N, by different finite checks, so the core claim needs no marker. The proof as printed, however,
follows the blind reconstruction's route alone (B_M = 0 from Q^(2), ..., Q^(7)).

- The refinements, as statements for every N, were found by the blind reconstruction only: coefficients that do not depend
  on N, the range [8, 12288], the numbers n_k and the monomial count, the degree range 2 to 6, and |J_eps| <= 2 for At_0 and
  D_0. The hostile audit saw the range and the monomial counts only for N = 2, ..., 10, in its direct expansions; its
  two-point check gives Q^(8) >= Q^(7), not equality.
- The closed forms of the diffuse multipliers were checked by the hostile audit only.

The writer's script is not a pass, and "read off from the data" makes a statement easy to re-check, not checked twice. Under
the protocol these statements are one-pass. I propose marking them in the proof, which leaves the theorem statement unmarked,
and recording the hostile audit's independent route:

- Old: `For $N=2,\dots,10$ the polynomials $Q^{(N)}$ were also expanded directly, with the same result (\S\ref{sec:code}).`
  New: `For $N=2,\dots,10$ the polynomials $Q^{(N)}$ were also expanded directly, with the same result (\S\ref{sec:code}). This finite check, through $B_M=0$, is the blind reconstruction's, which also found the numbers $n_k$, the range of the total degrees and the bound $|J_\varepsilon|\le2$ for $\mathrm{At}_0$ and $\mathrm D_0$; the hostile audit proved the nonnegativity for $N\ge7$ by another finite check, $Q^{(7)}\ge0$ and $Q^{(8)}\ge Q^{(7)}$ coefficientwise on the monomials with indices in $\{1,\dots,7\}$, and checked the closed forms of the diffuse multipliers \onepass.`

An acceptable alternative is to put `\onepass` after the "More precisely" sentence and after the closed-form sentence of
Theorem 4.40. My independent code confirms all of these refinements (§2.1), but a paper audit does not count as a pass.

**R4 (minor). The first-version credits still say "Theorem A" for the version-1 theorem.** The version-2 and version-3 credits
were reworded ("the form of Theorem A of that version"). The version-1 paragraph still says that the blind reconstruction
"reproved ... Theorem A" and that Theorem B "sharpens the structure theorem to Theorem A". Read against the present Theorem A,
the full classification first proved in version 4, both sentences are now wrong.

- (a) Old: `Theorem~\ref{thmC} with the normal form $T=\diag(aU,b)$, Theorem~\ref{thmA} and Proposition~\ref{propD}.`
  New: `Theorem~\ref{thmC} with the normal form $T=\diag(aU,b)$, Theorem~\ref{thmA} in the form of that version and Proposition~\ref{propD}.`
- (b) Old: `which sharpens the structure theorem to Theorem~\ref{thmA};`
  New: `which sharpens the structure theorem to the form of Theorem~\ref{thmA} in that version;`

## Optional suggestions (each Old string checked: one occurrence)

- **O1.** In the proof of Lemma 4.36(iii), "those of A_l, alpha_l and gamma_l at most l" reads as a bound on a number.
  Old: `those of $A_l$, $\alpha_l$ and $\gamma_l$ at most $l$,`
  New: `those of $A_l$, $\alpha_l$ and $\gamma_l$ at most the index $l$,`
- **O2.** In the notation before Lemma 4.35, the subscript of z_3 is a coordinate, not a line index; for N >= 3 a reader could
  count it in I(M).
  Old: `in $\kappa_0,a_0,d_0,z_3$ and in $\kappa_l,x_l,y_l,a_l,w_l,v_l,d_l$ and $t_{lm}$, $1\le l<m\le N$.`
  New: `in $\kappa_0,a_0,d_0,z_3$, which carry no index, and in $\kappa_l,x_l,y_l,a_l,w_l,v_l,d_l$ and $t_{lm}$, $1\le l<m\le N$.`
- **O3.** In the disclosure, AUDIT.md adds that the claims the blind saw were also in its statements. Item R3 of
  `blind_statements_F.md` asks for a grading, a bound on the indices, the deletion property, an affine dependence on N and
  finite checks, without the bounds.
  Old: `and that it derived the index bound and the finite range of $N$ itself, from the data.`
  New: `and that it derived the index bound and the finite range of $N$ itself, from the data; the statements it was given ask for the same steps, without the bounds.`
- **O4.** The run times in §9 depend on the machine. In my one-core rerun `hf_uniform.py 10` took 120.5 s (§9: 59 s),
  `writer_checks_v4.py` took 35.3 s (§9: 18 s), and the six `hf_verify.py` runs took 0.4 to 14.1 s (§9: 0.4 to 6.9 s). All
  stayed well within the 15-minute limit. "on our machine", or no change, is fine.
- **O5.** The labels `rem:BM`, `rem:regularity`, `sec:cyl` and `sec:proofA` are never referenced; this is harmless.

## For the coordinator

1. I found no mathematical error in §4.10. The chain is sound: Theorem 4.41 (= Theorem A′ for all n >= 3), then Corollary
   4.42 (Lemma M, and case (iii) of Theorem 4.4 does not occur), then Theorem A. It rests on Lemma 4.17 and Proposition 4.18,
   which are unchanged from version 3 and valid for every n, and on the certificate. The proof of Corollary 4.42 is complete:
   Corollary 4.11 (`cor:Cn`) also covers the one-atom case.
2. **Independent verification** (my own exact code, nothing imported from `code/` or the target folders; JSON files read as
   data):
   - all claims of Theorem 4.40, for N = 2, ..., 10;
   - Lemma 4.35 (every monomial, masses as variables);
   - Lemma 4.36(i) and (iii);
   - S_N-equivariance;
   - the other orbit reading: 53 negative coefficients, smallest -6144;
   - Remark 4.43(b): 2701 terms, 2208 monomials, coefficients 20 to 30720, degrees 8 to 12, the single weight (8,2;1,1,1,1)
     in the paper's sign convention, and the multiplier of D_0 equal to 0;
   - Remark 4.43(c): 7632, 13992, 13527, 55093 and 63904 monomials, all positive.

   Seven sign perturbations break the certificate. Two do not, and Remark 4.43(a) explains why.
3. On the writer's flagged items:
   - Item 2: apply R3 (mark the one-pass refinements, not the core claim).
   - Item 3: the existing marks are right.
   - Items 1 and 4 to 9: checked, and nothing beyond R1, R2 and R4. The only remaining use of "Theorem A" for an older form is
     the version-1 credits (R4).
4. The blind reconstruction writes the weights with the opposite sign on the Z^N component (its R2 weight is
   (8,2;-1,-1,-1,-1)). The paper's convention (s_l of weight (1,0;e_l), rho_l = 1/s_l) is consistent, and I confirmed the
   weight (8,2;1,1,1,1) in it.
5. Code:
   - `run_v4.sh` was rerun in a fresh `/tmp` copy, one core; every run exited with code 0.
   - The outputs are identical to the stored ones except for the timing lines (O4).
   - All 16 md5s and sizes match `STATUS.md`, and no file in `code/` exceeds 1,000,000 bytes.
6. Build:
   - Four passes in `/tmp`: 0 errors, 0 warnings, 0 overfull boxes, no undefined references, no "??". There are three underfull
     `\vbox` messages (STATUS item 9).
   - 40 pages. The built PDF differs from the working-tree PDF only in timestamps (identical text extraction).
   - After R1 to R4 the paper has 41 pages.
7. Apart from R2, the credits paragraphs "Results added in version 4" and "Novelty of the results added in version 4" match
   AUDIT.md: hostile audit VALID with m1 to m7 addressed, blind reconstruction at level 1 with R1 to R4 proved, coordinator's
   verdict VERIFIED. The novelty claim is "as far as we can tell".

## 1. Consistency after the change

I read the whole v3-to-v4 diff and word diff, and then the whole of the new text in context.

- **Nothing open remains open by mistake.**
  - No sentence says that Lemma M, case (iii) of Theorem A, type (P_5) or the case n >= 5 is open.
  - The remaining mentions are historical and correct: "Lemma M was stated as an open problem in the previous version of this
    paper" after Corollary 4.42; Remark 4.43(e), "Before these certificates, version 3 tested n=5 on slices ... which
    supersedes them"; and the version-2 and version-3 credits ("the form of Theorem A of that version", "the classification
    for at most four atoms").
  - The only leftover is the version-1 credits paragraph (R4).
  - Theorem 4.4 rightly keeps its case (iii): it is the structure theorem, and Corollary 4.42 says that this case does not
    occur.
  - The places checked are the abstract, title, Theorem A (two alternatives), Theorem A′ (one statement for all n >= 3), the
    scope paragraph after Theorem A′, the certificate paragraph, the credits (versions 1 to 4, markers), the organization
    paragraph, §§4.7 to 4.11 (Remark 4.5, the sentence after Proposition 4.13, Remark 4.34(c), the new §4.10, §4.11), §7, §8
    ("Finitely many atoms"), §9 and the novelty statement.
- **No overclaim.**
  - The classification is stated for ΠK = TK with finitely many atoms (Theorem A, Corollary 4.42). The scope paragraph after
    Theorem A′ and the paragraph after Corollary 4.42 say that Theorem 4.4 is proved for (FP) only, and that for (P2) there are
    only exclusions: Theorem 4.41, Corollary 4.11 and Theorem B.
  - §8 keeps open the strictly convex case, the (P2) structure theorem, infinitely many atoms, Lemma S and higher dimensions.
  - The abstract claims "one exact positivity certificate for all n" and a proof that "uses the locality and the symmetry of
    the system, which reduce it to finitely many exact expansions". Both are accurate.
  - The title says "with finitely many atoms".
- **Numbering and references.** I compared the `\newlabel` numbers of the v3 and v4 builds. No label common to both versions
  changed its number.
  - The removed labels `lem:klein`, `prop:P5slices` and `sec:P5` are no longer referenced.
  - The new labels are `sec:Pnall` 4.10, `lem:normal` 4.35, `lem:local` 4.36, `def:orbit` 4.37, `eq:orbitmult` (4.38),
    `lem:affine` 4.39, `thm:uniform` 4.40, `thm:Pnall` 4.41, `cor:lemmaM` 4.42 and `rem:Pnall` 4.43, as `STATUS.md` says.
  - There are no undefined references and no duplicate labels. Every printed reference to a number in §4.10 points to the
    right object.
- **Wording.** "summing over the permutations" in the abstract and the introduction describes the reading that fails (R1).

## 2. Mathematics of §4.10 and the independent certificate check

### 2.1 Independent exact verification (own code, `code_audit2_v4/`)

**The verifier.** `a2v4_uniform.py` builds the residuals P_r^(N) of the kappa-form directly from the typeset formulas of
Proposition 4.18, with t_lm free:

- the abbreviations zeta, eta, xi, A_0, A_l, H_0, H_l, sigma = kappa + 4H, gamma, delta, alpha, beta, S_l and h_3;
- the seven equations, written left side minus right side, with c replaced by 4A_0 sigma_0 or 4A_l sigma_l, and
  C_l = A_0 sigma_0 - A_l sigma_l.

It uses its own sparse integer polynomials with packed exponents. Nothing is imported from `code/` or the target folders, and
`cert_uniform.json` is read as data. The orbit sums are formed exactly as in Definition 4.37, as the set of distinct images of
the injective maps J -> [N]. Everything runs on one thread.

**Results for N = 2, ..., 10** (output `a2v4_uniform_output.txt`, 26 s):

- Every Q^(N) is nonzero, and no coefficient is negative.
- The coefficients lie in [8, 12288]. The maximum is 10240 at N = 2, 11264 at N = 3, and 12288 from N = 4 on.
- The total degrees are 2 to 6, and no monomial carries more than 6 indices.
- **Every pattern has the same coefficient for every N >= max(k,2)**, and within each N all monomials with that pattern share
  it. So B_M = 0, and no pattern is missing for an admissible N.
- **There are 3054 patterns, with n_k = (3, 73, 332, 822, 1059, 630, 135).**
- The monomial counts are 481, 2040, 6634, 17833, 41661, 87496, 169105, 305814 and 523813. Each equals sum_k C(N,k) n_k for
  the printed n_k; 481 and 2040 are the numbers of Remark 4.43(d).
- lambda_D0 = -12 A_0 and lambda_Dl = -12 A_l - 24 alpha_l hold as polynomial identities.
- Every coefficient of the (D) and (L^p) multipliers is negative.
- For each N, the identity was checked again at a random rational point.

**The list of entries:**

- 143 entries, (23, 8, 17, 36, 25, 27, 3, 4) per type;
- indices in {1,2,3};
- degree <= 3, and <= 1 for D_0 and D_l;
- |c| <= 1920;
- |J| <= 3, and |J| <= 2 for At_0 and D_0 (the maximum of |J| for At_l is also 2);
- the seven D-entries are exactly those listed in the proof of Theorem 4.40.

**Lemma 4.36.**

- (i) Setting the index-N variables to 0 maps P^(N)_r to P^(N-1)_r for every label with I(r) in [N-1], for N = 3, ..., 10.
- (iii) The maximum of |I(M) u I(r)| is 2, 3, 4, 4, ...: the bound 4 is reached from N = 4 on and never exceeded up to
  N = 10.
- The maxima per residual are C_l 4, At_0 3, At_l 4, L^0_l 3, L^p_l 3, L^e_l 3, D_0 4 and D_l 3. They agree with the list in
  the proof of (iii).

**`a2v4_extra.py`** (output `a2v4_extra_output.txt`):

- Lemma 4.35: every monomial of every residual, with the masses as variables, has the printed weight in Z^2 x Z^N
  (N = 2, ..., 6).
- The kappa-forms (4.19) are polynomial identities for P(L^0_l), P(L^e_l) and P(L^p_l), with the masses and t_lm as variables
  (N = 2, ..., 6).
- pi P_r = P_(pi r) exactly for the generators (1 2) and the N-cycle (N = 4, 5, 6).
- Counting every injective map instead of following Definition 4.37 gives **53 negative coefficients, the smallest -6144, at
  N = 2**, as printed after Definition 4.37 (and 384 negative coefficients, the smallest -12288, at N = 3).

**Sign perturbations** of the typeset formulas (N = 2, 3). Flipping any one of these seven signs produces negative
coefficients (43 to 981 of them, down to -33792), so the certificate breaks:

- +4A_0A_l in (At_l);
- -4s_0(x_l+y_l) in (L^e_l);
- the 4s_m eta_m in (L^0_l);
- +4 sum s_m xi_m in (L^p_l);
- +4 beta_l eta_l in S_l;
- sigma_l^2 a_l in (D_l);
- sigma_0^2 a_0 in (D_0).

Flipping the "-16" tails of (D_0) or (D_l) does not break it, and this is expected. The flip lowers P_D by a polynomial with
positive coefficients; since lambda_D < 0, the difference Q_pert - Q has only positive coefficients (verified). This is the
one-sided use of (D) described in Remark 4.43(a).

**`a2v4_p5free.py`** (Remark 4.43(b), output `a2v4_p5free_output.txt`) expands `cert_P5_free_homog.json` against my residuals,
with the masses and t_lm as variables and N = 4:

- 2701 multiplier terms, and the multiplier of D_0 is 0;
- Q has 2208 monomials, none negative, with coefficients in [20, 30720] and total degrees 8 to 12;
- the single weight is (8,2;1,1,1,1) for the weights of Lemma 4.35 in the paper's sign convention.

**`a2v4_pern.py`** (Remark 4.43(c), output `a2v4_pern_output.txt`) expands the five per-n orbit certificates with Definition
4.37. Q has 7632, 13992, 13527, 55093 and 63904 monomials for n = 5, ..., 9, as printed, all with positive coefficients.

### 2.2 Reading of the proofs

- **Lemma 4.35.** I checked by hand every weight claimed for the abbreviations, including delta_l = 4s_l xi_l of weight
  (2,0;0), gamma_l of weight (1,1;-e_l) and beta_l of weight (1,0;-e_l). Each summand of each residual has the stated weight;
  my code confirms this for every monomial. The rescaling argument is correct. With rho_l = 1/s_l, t_lm is multiplied by
  rho_l^-1 rho_m^-1, giving s_l s_m theta_lm. The remark relating this to Lemma 4.30 (alpha = tau = 1, with 1/rho_l in place
  of rho_l) is consistent.
- **Lemma 4.36.**
  - (i) The list of summation summands is complete: every sum over m, or over m < m', in A_0, H_0, eta_l, H_l, zeta_l, xi_l,
    beta_l, h_3, (At_0), (L^0_l), (L^p_l), (L^e_l), (D_0) and (D_l) carries a non-mass variable with that index. So with the
    masses set to 1 nothing constant survives in a deleted summand, and deleting the index-N variables gives the (N-1)-line
    formulas when N is not in I(r).
  - (ii) Correct.
  - (iii) I checked by hand the index bounds for the abbreviations and the per-residual sources of the most indices. Every
    case gives at most 4, the own index included; for instance t_12 v_3 v_4 in (D_0), and A_0 sigma_0 in (C_l) with the own
    index. The wording "at most l" is O1.
- **Definition 4.37 and Lemma 4.39.**
  - The pairs of the first kind are the images of the maps into [k], and their coefficients are fixed by (ii) with
    N' = max(k,2).
  - For the second kind, the transposition of l and k+1 fixes M and gives B_M, independent of N >= k+1 by (ii) with
    N' = max(k+1,2).
  - I(r) has at most one element, so no other case occurs.
- **Theorem 4.40.**
  - The bound 3+4-1 = 6 for the labels with an own index, and 2+4 = 6 for At_0 and D_0, uses |J| <= 3 and |J| <= 2, and
    Lemma 4.36(iii) with the shared own index.
  - Hence A_M = B_M = 0 for k >= 7, and N_1 = max(k,2) <= 6, so Q^(2), ..., Q^(7) suffice.
  - The count formula, the nonvanishing (the three index-free patterns), and the closed forms of lambda_D (from the seven
    D-entries, with each t_lm, l < m, occurring once) are correct.
- **Theorem 4.41 and Corollary 4.42.**
  - The normalization (Pnbody) keeps Π²K = cK with another c, and (H) holds.
  - kappa_0 and kappa_l are positive by (4.19). Lemma 4.17 and Proposition 4.18 do not depend on n.
  - Lemma 4.35 normalizes the masses, and a nonzero polynomial with nonnegative coefficients is positive at a positive point.
  - In Corollary 4.42, case (iii) of Theorem 4.4 is one atom, (C_n) or (P_n) with n >= 3. A (P_n) configuration there
    satisfies Definition 4.14, and Corollary 4.11 covers the one-atom case and (C_n).
- **Remark 4.43(a).** The sign argument is right; the weakened (D) inequalities h_W'(e_3) <= c h_Z(e_3) correspond to
  P_D >= 0 with lambda_D < 0.
- **Counts.** I checked 5n-3 and 6n-2 against 6n-4 and 7n-3, and the 49 variables of `cert_uniform.json`
  (4 + 7·5 + C(5,2)).

## 3. Flagged items and credits

- **Item 2: should the four statements carry (†)?** Yes, in the sense of R3. The hostile audit proved the nonnegativity for
  every N by a two-point check at N = 7, 8 on the 87496 monomials with indices in {1..7}, plus direct expansions for
  N = 2, ..., 10. The blind reconstruction proved it by B_M = 0 from Q^(2), ..., Q^(7). The printed proof follows the blind
  reconstruction.
  - |J| <= 2 for At_0 and D_0 is in the blind's table only.
  - The degree range 2 to 6 is the blind's, for N = 2, ..., 8.
  - The n_k and the count are the blind's.
  - The closed forms of lambda_D were checked by the hostile audit only, for N = 2, ..., 10.

  Each of these has one pass plus the writer's script, which is not a pass. I re-verified all of them independently.
- **Item 3 (the existing † marks).** These are correct: the 53 negative coefficients (blind reconstruction), the L^p
  multipliers (hostile audit), Remark 4.43(c) (hostile audit), and the version-3 marks in (e).
- **Items 4 to 6.** These are confirmed (§1). The only old use of "Theorem A" is R4.
- **Item 7.**
  - "Results added in version 4" matches AUDIT.md and the two pass reports: what both passes verified; the hostile audit's
    exact discrete model for n = 8, 10, 12, 16; the blind reconstruction's numerics for n = 5, 6, 7; the checks only the
    hostile audit made (Remark 4.43(c), the closed forms, equivariance for N = 7, 9, the affine law for N = 9, 10, three
    implementations agreeing as polynomials); the finding about the orbit convention; and the corrected wordings (m7 "seven
    values of n between 7 and 17").
  - The disclosure is honest but omits "on monomials with <= 6 indices" (R2). O3 is optional context.
  - "Novelty of the results added in version 4" matches the coordinator's verdict: new as far as we can tell; the uniformity
    elementary; Lemma 4.35 elementary and containing Lemma 4.30.
- **Item 8.** §9 is accurate.
  - `hf_uniform.py` asserts the bound 4 without the own index (lines 66-67) and the bound 6 (lines 237-238), and prints 3 for
    the entries; the own-index value 4 is printed.
  - `writer_checks_v4.py` makes its check (3) pass only if all three bounds hold with the own index (lines 137-140).
  - The library behind the second expansion is not named.
- **Item 9.** I see the same three underfull `\vbox` messages.

## 4. Code

- **Integrity.** The md5s and sizes of all 16 files in the code table of `STATUS.md` match, and no file in `code/` exceeds
  1,000,000 bytes.
- **Rerun.** I copied `code/` to `/tmp/a2v4_rerun_111754` and ran `run_v4.sh` pinned to one core, with one thread per run;
  every run exited with code 0. Compared with the stored outputs (`hf_verify_output.txt`, `hf_uniform_output.txt`,
  `writer_checks_v4_output.txt`), only the timing lines differ (O4).
- **Hostile verifier.** `hf_uniform.py` reports the grading weights in the paper's convention. It reports the maxima
  "max indices in a residual monomial = 4; with the own index: 4" for N = 10, 11, the two-point check, and the affine
  prediction for N = 9, 10.

## 5. Build and formalities

- **Build.** Four `pdflatex` passes in a fresh `/tmp` directory, all with exit code 0.
  - 0 errors, 0 warnings, 0 overfull boxes, no undefined references, no "??".
  - Three underfull `\vbox` messages.
  - 40 pages, 692846 bytes. The text extraction is identical to that of the working-tree `main.pdf`.
- **Author.** The author line, and the PDF Author field, are exactly "Curated by Paata Ivanisvili". The PDF Creator and
  Producer fields are empty.
- **Acknowledgment.** The prescribed acknowledgment sentence appears exactly once, verbatim.
- **Names.** There are no other company or product names, e-mail addresses, affiliations or URLs. A scan for the usual
  library and product names found only false positives inside ordinary words, and `@` only in table column specifications.

## 6. Files written by this audit

All in `code_audit2_v4/`, each under 20 kB:

- `a2v4_uniform.py` and output `a2v4_uniform_output.txt`: the independent verifier, N = 2, ..., 10.
- `a2v4_extra.py` and output `a2v4_extra_output.txt`: weights, kappa-forms, equivariance, orbit convention, sign perturbations.
- `a2v4_p5free.py` and output `a2v4_p5free_output.txt`: Remark 4.43(b).
- `a2v4_pern.py` and output `a2v4_pern_output.txt`: Remark 4.43(c).
- `a2v4_fixes_check.py`: uniqueness of the Old strings, and the patched copy.

Run from `code_audit2_v4/` with `python3 <script>`; each reads `../code/*.json` as data only.

md5: `a2v4_uniform.py` 20589a03b9f5ccc7b07243461074fac2, `a2v4_uniform_output.txt` e9eaa59564458c53f29edc0e9f1b733e,
`a2v4_extra.py` 00ce4fdefaf425ea143bcb75a37dfa0e, `a2v4_extra_output.txt` a6dbcc8d734535ac5f88d1613fa042cb,
`a2v4_p5free.py` 59369faf79cd9b3df391d004441bac8c, `a2v4_p5free_output.txt` 24ed3332e3fec25de9b1c0768d59e50e,
`a2v4_pern.py` 2774fd5559e35dce405612a41bb70caa, `a2v4_pern_output.txt` fc29447e3093acf5fc5736a48bb7cc69,
`a2v4_fixes_check.py` 2bd5b5d7bd20f2a32266ee8ccf77f24c.

## Confirmation of revision 1

Checked 2026-12-10, 11:38–11:44 UTC. The revision is commit `89441338`. The revised `main.tex` has md5
`de11343d79bacb8828bb41340689c864` (checked; the same in the commit and the working tree). The working-tree `main.pdf` has md5
`d32331ecd2f8ed50ba3c12eee814950c`, 41 pages (checked). `code/run_v4.sh` has md5 `51291cc3f64ed0774d0e2355abf89969`, 865 bytes
(checked). As before, I did not open `AUDIT_paper_1_v4.md` or `code_audit1_v4/`, ran no git write command, and edited only this
report. Scratch files are in `/tmp/a2v4_conf/`.

**Verdict: PASS.**

### (a) My fixes are in place exactly

I applied seven replacements to the audited file (`git show 40c3b3ce`, md5 `8b0cb4fc…`):

- my six replacements R1(a), R1(b), R2, R3, R4(a) and R4(b). The Old/New strings were extracted programmatically from the
  "Required fixes" section of this report and are identical to those in `a2v4_fixes_check.py`;
- the other auditor's replacement, as quoted in `STATUS.md`.

The result equals the revised `main.tex` **byte for byte**. Each Old string occurred exactly once in the audited file, each
New string occurs exactly once in the revised file, and no Old string remains. R3 is my main proposal (the attribution sentence
ending `\onepass`), not the alternative.

### (b) The other changes are correct and introduce no error

- **Proof of Lemma 4.36(iii).** The new text reads "from $S_l$ and $t_{lm}s_m\eta_m$ in $(\mathrm L^0_l)$, from $S_l$ in
  $(\mathrm L^e_l)$".
  - The correction is right. In Proposition 4.18, (L^e_l) is σ_l v_l = S_l − Σ t_lm A_m − 4s_0(x_l+y_l), with no
    t_lm s_m η_m summand.
  - Measured with my builder at N = 6: all 20 monomials of P(L^e_1) with three indices come from S_1. In S_l the most indices
    come from β_l η_l. σ_1 v_1 and t_lm A_m carry at most two indices.
  - The bound of 4 in the proof is unaffected.
- **A remark on (L^0_l), no change needed.** In P(L^0_l) the three-index monomials of S_l and those of t_lm s_m η_m cancel
  exactly. P(L^0_l) has at most two indices, which agrees with its κ-form (4.19), κ_0 x_l − d_l − 4s_0 y_l − 4v_l ξ_l. The
  proof lists the summands that carry the most indices before cancellation, which is what the upper bound needs. The sentence
  is correct as an upper-bound argument.
- **Correction to my §2.1.** The per-residual maxima I listed there were the bounds from the summands. Measured at N = 6, with
  the own index included, they are C 4, At_0 3, At 4, **L^0 2**, L^p 3, L^e 3, D_0 4, D 3. The overall maximum 4 (Lemma
  4.36(iii)) and every other statement of §2.1 stand.
- **Code.** `run_v4.sh` drops one inert thread variable of a vendor library from its `export` line; nothing else in the script
  changed.
  - I copied `code/` to a fresh directory (`/tmp/a2v4_conf/rerun_113936`) and ran `run_v4.sh` there on one core. Every run
    exited with code 0; the timings were 0.4, 0.6, 1.3, 1.9, 6.5, 7.1, 102.7 and 35.5 s.
  - `hf_verify_output.txt`, `hf_uniform_output.txt` and `writer_checks_v4_output.txt` are identical to the stored files
    except for timing values.
- **`STATUS.md`.** The new top section "Version 4, revision 1" describes the seven replacements and the code edit correctly.
  The code table records the new md5 and size of `run_v4.sh`.

### (c) Nothing else changed

`git diff 40c3b3ce 89441338` on the folder touches only these files:

- `main.tex`: six lines, holding exactly the seven replacements, as the byte-for-byte reconstruction shows;
- `code/run_v4.sh`: one line;
- `STATUS.md`: the new top section and one row of the code table;
- the two audit reports and the two audit code folders, which are added. My report and `code_audit2_v4/` were committed
  unchanged.

Beyond the commit, the working tree differs only in `main.pdf`, which is held back, and in the two audit reports: this section,
and presumably the other auditor's confirmation, which I did not open. No other file in `code/` changed, and `main.tex` and
`code/run_v4.sh` in the working tree equal the committed versions.

### (d) Fresh build

I built the revised `main.tex` with four `pdflatex` passes in `/tmp/a2v4_conf/build`.

- Every pass exited with code 0.
- 41 pages, 694927 bytes.
- 0 errors, 0 warnings, 0 overfull boxes, no undefined references, no "??". The three cosmetic underfull `\vbox` messages
  remain.
- The PDF Author field is "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- The text extraction is identical to that of the working-tree `main.pdf`, and the byte size is the same. The md5 differs only
  through embedded timestamps.
- The changed passages render as intended, with the dagger at the end of the R3 sentence. In the plain text extraction a "√"
  appears next to the R4(b) text; it is the radical of "√2" at the end of that sentence, placed on its own row by the
  extraction, and is not in the source.

The seven replacements add no names, e-mail addresses or URLs; the author line and the acknowledgment are unchanged.

## Confirmation of revision 2

Checked 2026-12-10, 11:45–11:47 UTC. The revision is commit `8d186ecc`. The revised `main.tex` has md5
`9046125e33ae3f4c7325e7234eddb5d8`, the same in the commit and the working tree (checked). The working-tree `main.pdf` has md5
`565928950a27bbd6ea425b662f8d1f7c`, 41 pages (checked). As before, I did not open `AUDIT_paper_1_v4.md` or `code_audit1_v4/`,
ran no git write command, and edited only this report.

**Verdict: PASS.**

### (a) The new wording is accurate, and the credit error was mine

My R3 sentence said that the hostile audit "proved the nonnegativity for N ≥ 7 by another finite check". That mis-credits the
check. The record shows that the check belongs to the sixth write-up and that the hostile audit verified it:

- **The sixth write-up's own argument.** In its Theorem 5.3, the sixth write-up proves the case N ≥ 7 "via Q^(7) ≥ 0,
  Q^(8) − Q^(7) ≥ 0 on monomials with ≤ 6 indices" (`AUDIT.md` lines 216–217). Its proof (`constructor_F.md` lines 216–220)
  takes a monomial M with k ≤ 6 indices and, by symmetry, I(M) ⊆ {1,…,7}. It then concludes from Q^(7)[M] ≥ 0 and
  Q^(8)[M] − Q^(7)[M] = B_M ≥ 0.
- **The hostile audit verified it.** `audit_hostile_F.md` §(d), "Theorem 5.3: the two-point check, and why it suffices for all
  N ≥ 7" (line 288), ends with the verdict "Lemmas 5.1, 5.2 and Theorem 5.3 are VALID" (line 304). Its verifier prints
  "Q^(7) >= 0 …, and Q^(8)[M] >= Q^(7)[M] on all 87496 monomials supported on 1..7".

So the new text, "the hostile audit verified the nonnegativity for $N\ge7$ by the sixth write-up's finite check, ... on the
monomials with indices in $\{1,\dots,7\}$", is accurate. The description of the domain matches both the reduction in the
sixth write-up and the hostile audit's check. The rest of the sentence still stands:

- the B_M = 0 route, n_k, the degree range and |J_ε| ≤ 2 are the blind reconstruction's;
- the closed forms of the diffuse multipliers were checked by the hostile audit;
- the dagger marks these as one-pass.

Nonnegativity itself was established by two passes: the hostile audit verified the sixth write-up's argument, and the blind
reconstruction proved it independently. It therefore stays unmarked.

### (b) The diff is exactly this one replacement

Applying the replacement 'the hostile audit proved the nonnegativity for $N\ge7$ by another finite check,' → 'the hostile audit
verified the nonnegativity for $N\ge7$ by the sixth write-up's finite check,' to the revision-1 file (`git show 89441338`) gives
the revised `main.tex` byte for byte. The Old string occurred once, and the New string occurs once.

Besides `main.tex`, commit `8d186ecc` changes only `STATUS.md` and the two audit reports:

- `STATUS.md` gets a new top section, which describes revision 2 accurately;
- my report gets the revision-1 confirmation, committed unchanged;
- the other report was not opened.

`code/` is unchanged.

### (c) Fresh build

I built the revised `main.tex` with four `pdflatex` passes in `/tmp/a2v4_conf/build2`.

- Every pass exited with code 0.
- 41 pages, 694908 bytes, the same size as the working-tree PDF.
- 0 errors, 0 warnings, 0 overfull boxes, no undefined references, no "??". The three cosmetic underfull `\vbox` messages
  remain.
- The PDF Author field is "Curated by Paata Ivanisvili".
- The text extraction is identical to that of the working-tree `main.pdf`.
- The changed sentence renders as intended.
