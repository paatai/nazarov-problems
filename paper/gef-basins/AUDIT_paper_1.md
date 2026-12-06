# Audit of `paper/gef-basins/main.tex` (Paper auditor #1)

## VERDICT: PASS WITH MINOR REVISIONS

I found no mathematical error that affects Theorem A, Theorem B or Corollary C. I checked every proof line by line. All
certification programs were rerun in a temporary copy and reproduce every count and claim in Section 9. The quotation, the
theorem numbers cited from NSV, the credit and the references all check out. The numerics are labelled as evidence, and
the writing rules are respected. The required revisions are local corrections to wording and exposition:

1. **Check (d) overstates what `cert_N.py` proves** (l. 776). The program certifies the saddle, the cone block, the
   entrance, the inward walls, the target disk, and that $f$ has no zero inside the tube (winding number $0$). It never
   certifies $\nabla U\ne0$ inside the tube. A descending separatrix trapped in the tube can therefore end at $b_f$ or at
   a critical point inside the tube. The double edge is thus certified for every $f$ in the ball that has no saddle–saddle
   connection. By (A1) this holds almost surely, so Section 10 still reproves Theorem B, but "for all $f$" is not proved.
   *Fix:* add a $\nabla U\ne0$ cover of the tube polygon, as in (D5) or `cert_M.py`, or state the qualification. The
   docstring "for every entire f" in `cert_N.py` needs the same fix.

   Also, the classes in (d) are stated on the wrong disk. The code (`Fam.enc`, which uses Cauchy bounds on unit circles)
   assumes $\sup_{|z|\le R_0+1}|f-g|\le2^{-30}$. That is $|z|\le\frac72$ for $g_N$ and $|z|\le4$ for $g_M$. The paper says
   "on $\{|z|\le\frac52\}$" and "on $\{|z|\le3\}$", which are the disks $|z|\le R_0$.
2. **Proof of Proposition B: the inward normal $M_0-z$ on the arc $A$ is not justified** (l. 728). The ray argument
   given only shows that $T$ lies above the top side of $Q_s$. Whether $A$ is traversed counterclockwise about $M_0$,
   equivalently whether $D_m\subset T$, is not argued. *Fix:* add one sentence. The point $M_0-i(r_m+10^{-3})$ lies
   outside $J$, because the downward ray from it misses $J$. The point $M_0-i(r_m-10^{-3})$ lies inside, because the
   downward ray from it meets $J$ only at $M_0-ir_m$. Hence $D_m\subset T$. The code certifies the needed fact as check
   G5 ("downward ray from M0 − i RM misses alpha_B"), but the paper never mentions it. In Proposition D, the rightward ray
   from $d_x+10^{-3}$ already does this job for $A_r$.
3. **Theorem B(ii) in the Introduction should say "almost surely"** (l. 129). The bound $M(m)\le\deg(m)-1$ at the
   maximum of a bridge holds on the almost-sure event $\cP$. It is not a property of every $f$ in the ball: for $g_B$
   itself, $\deg(m)=2$ and one descending separatrix escapes to $-\infty$. Lemma `lem:bridge` states this correctly; the
   theorem statement should match it.
4. **Soften the sentence about [CPP18]** (l. 164): "contradicts … and in [CPP18, eq. (9)] for the peaks of Gaussian
   random fields". Theorem B concerns the GEF potential, not the fields of CPP18. Their eq. (9) is an identity for an
   incidence count (saddles on the boundary of a peak patch). That is the analogue of the true identity (A2), and only
   their abstract reads it as a count of neighbours. *Suggested wording:* "The same identification appears in [NSV07,
   NS10, Abr22] and, for peaks of other Gaussian fields, in the reading of [CPP18, eq. (9)] given in its abstract;
   Theorem B shows that it fails for the GEF potential."
5. **The radius claim in Section 9 is not literally true** (l. 745): "Every evaluation that uses the bounds for $h$ first
   certifies that the piece lies in $\{|z|<R-1\}$". Checks (D4b) (`nocrit` in `cert_D.py`) and (D4c) use $e_0,e_1$
   directly and bypass the radius test in `Pert.q`. This is harmless: $D_+\subset\{|z|\le1.59\}$, and (D4c) needs only
   $|h|\le\eps$ on $|z|\le3$. Either add the test or name the exception. This also explains a discrepancy: Table
   `tab:checks` gives $17133$ pieces for D, while `cert_D.py` prints "total Pert evaluations 16585". The difference,
   $548=484+64$, is exactly (D4b) and (D4c). A footnote would avoid confusing readers who rerun the code.
6. **Correct the Reproducibility paragraph** (l. 781): "those of `cert_main` end by stating that all controls behave as
   expected". Only `negctl_iv.py` prints that statement. `negctl.py` prints raw truth values, as `test_core.py` does. The
   stored file `negative_controls_output.txt` concatenates both runs, so the file does end with the statement, but the
   run of `negctl.py` does not.
7. **Credit: name Kupka–Smale** (l. 160). Next to [Sma61, Pei62, PdM82], name the Kupka–Smale theorem ([PdM82, Ch. 3]).
   It is the deterministic genericity statement that (A1) replaces.

Optional nits:
- (a) Cell corners and box corners are the binary64 values $\mathrm{fl}(d_x+kh)$ and $\mathrm{fl}(y_s\pm d_y)$, not exact
  sums. The proof is unaffected: adjacent cells share the computed corners, the conditions (G) and the cell selection
  are decided exactly on these numbers, and G0 checks that $w_0$ equals the computed corner. The convention on l. 618
  could say this explicitly.
- (b) In §1.3 (l. 157), the claim that the faces of $G$ correspond to the maxima and the faces of $K$ to the basins is
  stated without proof. It is not used in any proof; one sentence pointing to Lemmas `lem:sides` and `lem:sectors` would
  do.
- (c) [Per01, §4.10] could be made more precise as [Per01, §4.10, Lemma 2] (the saddle-connection Melnikov function).

---

## 0. Scope and method

- **Read in full:**
  - `main.tex` (1003 lines) and the compiled PDF;
  - all programs in `code/` (`cert_main`, `cert_design`, `cert_other`, `walls`, `figure`);
  - the NSV source (`data/src/P037/`: `intro_a.tex`, `section2.tex`, `section6_c.tex`, `section7.tex`, `section12.tex`,
    `preamble.tex`);
  - `targets/gef-basins/` (`NOTE.md`, `AUDIT.md`, the constructor files with their fixes, both hostile audits, both
    blind reconstructions, `killer.md`, `computation.md`, `literature.md`).
- **Not read:** `AUDIT_paper_2.md`.
- **No git write command was run.** The only file written in the repository is this one.
- **Reruns** were done in a temporary copy, `/tmp/audit1/gef-basins`. Running the design programs without `--load`
  rewrote the wall files only in that copy. They were compared with backups taken beforehand.
- **Online checks** of the reference data for Abreu 2022, HKR 2022, Walsh 1927 and Lichardová 2000 used the publishers'
  pages and EuDML/DML-CZ. The other references were checked against `literature.md` and standard sources.

## 1. Mathematics, checked line by line

### 1.1 Preliminaries (§2)
- The formulas $\nabla U=\bar L-z$, $\operatorname{div}X=2$, $\det\operatorname{Hess}U=1-|w|^2$, and the linearisation
  eigenvalues $1\pm|w|$ are correct. At a saddle, $\lambda_u=1+|w|>2$.
- The NSV numbering is correct:
  - The equation counter in [NSV07] is shared by all environments and numbered within sections. So Definition (basin) is
    1.1, partition 1.2, diameter 1.3, long gradient curve 1.4, and Lemmas 7.1 and 7.2 are as cited.
  - Lemma 7.1 states $\Delta=1-|(f'/f)'|$ without the square. The square is present in the proof's computation and in the
    proof of Lemma 7.2, as the paper says.
  - Lemmas 2.4–2.6 (the operators $T_w$) and the cocycle phase $e^{-i\Im w'\bar w''}$ are correct.
- (N3) applies to curves of either orientation (l. 270). This is correct: [NSV07, §6] uses only orientation-free facts
  (Lemma 4.1, uniqueness of the crossing of a level, Theorem 4.3, and inequality (6.1)). After (6.1) NSV even write that
  $\Gamma$ is "an arbitrary curve".

### 1.2 (A1): no saddle–saddle connections (§3)
- **Types and localisation.** There are countably many rational types. Every connection is captured by some type, and
  $\Delta_\kappa$ is defined and continuous on the open set $\cO_\kappa$.
- **$C^1$ dependence on the parameter.** Lemma `lem:open`(ii) is stated for all $f,h\in H$; this is fix F1 of the
  hostile audit A. (SM4) is proved through the suspension $V=(0,X_t)$ and Kelley's centre–unstable manifold, including
  the slice identification $\psi^u_{X_t}=\Psi(t,\cdot)$ (fix F2). This is correct.
- **Melnikov identity.** $X(p)\wedge D_h\Delta=\int e^{-2\tau}\Im\big(G\,\overline{(h/f)'}\big)d\tau$. I rederived it:
  - The sign is correct: $\partial_t X_{f+th}=-\overline{(h/f)'}$.
  - The weight $e^{-2\tau}$ comes from $\operatorname{div}X=2$.
  - The integrand is $O(e^{(\lambda_u-2)\tau})$ as $\tau\to-\infty$ and $O(e^{(\lambda_s-2)\tau})$ as $\tau\to+\infty$,
    so the integral converges exactly because $\lambda_u>2$.
  - Both boundary terms vanish.
- **Walsh/Mergelyan step** (l. 360). $\Im(G\overline{iG})=-|G|^2$, so $\Mel_f(h)\le-A+B\|(h/f)'-iG\|_K$. Walsh's theorem
  applies because $K$ is a compact arc. The passage from a polynomial $P$ to $h$, through $Q'=P$, the Taylor polynomials
  $T_n$ of $fQ$ and Gaussian-rational rounding, is correct. The bound $\Mel_f(h)<-A/2$ is quantitative, and $h$ ranges
  over a countable set.
- **Isolation, Tonelli, quasi-invariance.**
  - On each line $f+th$, the zeros of $t\mapsto\Delta_\kappa$ with nonzero derivative are isolated, hence countable.
  - The product set is Borel, and Tonelli applies.
  - Quasi-invariance under polynomial shifts ([Bog98, Thm 2.4.5]; Fock space as Cameron–Martin space) transfers the
    null sets.
- **Remark `rem:real`.** For real coefficients the real axis is invariant, so saddle connections along it occur with
  positive probability. The remark is correct and shows that the complex structure is used.

### 1.3 Global structure (§4) and (A2)
- **Prop. `prop:global`(a).** The Borel–Cantelli argument with outer probability over the dyadic annuli is correct, and
  it bounds the ascending separatrices too.
  - (b) is (N1), (c) is Lemma `lem:simple`, and (d) is (A1).
  - Lemma `lem:sides`: the two sides of the ascending arc lie in $B(a_1(s))$ and $B(a_2(s))$. This is correct.
- **Lemma `lem:meas`.** It builds Borel versions using first captures, among *admissible* branch types only (fix F3 of
  the hostile audit A, l. 485), the endpoints $E_\rho,E'_\rho$, the incidence measures $\mu^{SZ},\mu^{SM}$, and the map
  $f\mapsto a_0$. This is correct.
- **Mass transport (l. 495).** The covariance under $\mathbb Z[i]$ and the identity
  $\E\mu(Q\times\C)=\E\mu(\C\times Q)$ in $[0,\infty]$ are correct.
  - Each saddle sends 2 units to zeros and 2 units to maxima. This gives $\lambda_Z\E^0_\cZ S=2\lambda_S$ and
    $\lambda_M\E^0_\cM\deg=2\lambda_S$, hence $8/3$ and $8$.
  - Unbounded $\varphi$ is handled by monotone convergence (fix F4, l. 465).
- **Prop. `prop:palm`.** The allocation is balanced (area $\pi=1/\lambda_Z$), so the law seen from $a_0$ is the Palm law
  ([HP05, Thm 13]; [LT09, Ex. 4.9], whose setting allows dependence on all of $f$). This is correct.

### 1.4 (A3): Rice formula (§5)
- **Hypotheses of [AW09, Thm 6.2]** for $F=f'-\bar zf$:
  - $F$ is Gaussian and almost surely $C^1$.
  - $\E|F(z)|^2=e^{|z|^2}$ and $\E F(z)^2=0$, so the covariance is nondegenerate. I recomputed this.
  - (iv) follows from [NSV07, Lemma 7.2] together with (`eq:detDF`).
- **Computation.** The intensities $5/(3\pi)$ for all critical points, split into $4/(3\pi)$ saddles and $1/(3\pi)$
  maxima by the weighted Rice formula (Thm 6.4), are correct. The winding-number check gives
  $\lambda_S-\lambda_M=\lambda_Z$.
- **The density $\frac35\cdot\frac{8|x|}{(3-x)^3}$ of $\det\operatorname{Hess}U$.** It integrates to
  $\frac{24}5(\frac16+\frac1{24})=1$, and its mass on $(0,1)$ is $\frac15=\lambda_M/(\lambda_M+\lambda_S)$.

### 1.5 Counting lemmas (§7)
- **Lemma `lem:NS`:** $N(a)\le\#\{s:n(s,a)=1\}\le S(a)$. The map from a neighbour $b$ to a saddle $s$ is injective, and
  the inequality is strict at a double edge (using $S<\infty$).
- **Lemma `lem:sectors`:** $M\le\deg$ and $\deg\ge1$.
- **Lemma `lem:bridge`** holds on $\cP$: $\deg\ge3$ and $M\le\deg-1$. For $\deg\ge3$, if $s$ were the only saddle at $m$,
  the set $\C\setminus X$ would lie in $A(m)$, which is impossible because there are other saddles. The third
  separatrix separates two sectors in the same basin.
- The measurability of $N_0$ and $M$ (l. 613) is fix F1 of the hostile audit B, and is correct.

### 1.6 Robust configurations and Theorem B (§§8, 10)
- **What is certified for every $f$ in the $\eps$-ball.**
  - Propositions D(i)–(iii) and B(i)–(iii) are proved for every entire $f$ with $\sup_{|z|\le R}|f-g|\le10^{-7}$.
  - The geometric objects are fixed and independent of $f$.
  - Every predicate is proved for all $(h,h',h'')$ allowed by the Cauchy bounds $\eps,\eps,2\eps$ on $|z|\le R-1$.
- **Toolkit lemmas.** I checked each: saddle box, trap (Lemma `lem:trap`), zero disk, maximum disk, Cauchy estimates,
  reflection symmetry (Lemma `lem:sym`), and parity (Lemma `lem:parity`).
- **Proposition D.** The trap orientation is correct: the two ray tests fix both $L$ and $A_r$. So is the use of the
  symmetry $f\mapsto f^*$ for the second separatrix.
- **Proposition B** is correct apart from revision 2.
- **Structural stability** is obtained from strict inequalities on compact pieces, with no appeal to Morse–Smale theory
  on compact manifolds. This is appropriate.
- **Theorem B (§10).**
  - The support lemma (full support of the GEF on the space of entire functions) and stationarity under $T_q$ are
    correct.
  - $q=-Z_0$ puts the origin in $B(a_++q)$, so $a_0$ is an endpoint of the double edge.
  - $E N_0\le\frac83-\P(A_D)$.
  - $\E^0_\cM[M]\le8-\lambda_M^{-1}\P(A_B)=8-3\pi\P(A_B)$, using $D_m+q'\subset[0,1)^2$. The subtraction is legitimate
    because $\E^0_\cM\deg<\infty$.
- **The bridge caveat.** $\deg\ge3$ and $M\le\deg-1$ are used only on $\cP$, which is correct in §§7 and 10. Only the
  statement in the Introduction needs "almost surely" (revision 3).

## 2. Certification rerun (temporary copy, Python 3.12.3, python-flint 0.9.0, mpmath 1.3.0, NumPy 2.5.5, SciPy 1.18.1)

| command | paper | observed |
|---|---|---|
| `cert_D.py` | all pass; 17133 pieces | ALL CHECKS PASSED; 16585 Pert evaluations, plus 484 + 64 in (D4b) and (D4c) |
| `cert_B.py` | all pass; 16527 | ALL CHECKS PASSED; 16527 |
| `ivcheck.py D` / `B` | 17073 / 20539 | ALL IV CHECKS PASSED; 17073 / 20539 |
| `negctl.py` | refused where false; one true statement | 7 False, plus "Re w<-1 on Q+ with eps=1e-2: True" |
| `negctl_iv.py` | refused where false | 11 × EXPECTED (fails); ALL NEGATIVE CONTROLS BEHAVE AS EXPECTED |
| robustness $(10^{-6},2^{-7})$, $(10^{-5},2^{-7})$, $(10^{-7},2^{-6})$ | all pass, same pieces for both $\eps$ | all pass: 16585/16527 for both $\eps$; 6909/9746 at $h=2^{-6}$ |
| `verify_D.py --load` / `verify_B.py --load` | 5095 / 9157 | ALL CHECKS PASSED; 5095 / 9157 |
| `verify_D.py`, `verify_B.py` without `--load` | walls regenerated bit for bit | `wall_D.txt`, `wall_B1.txt`, `wall_B2.txt` byte-identical (`cmp`) |
| `test_core.py` | one truth value per control | output identical to the stored file, and the values match its source |
| `cert_N.py` | double edge | ALL N-CHECKS PASSED (8226 enclosure calls); scope as in revision 1 |
| `cert_M.py 0.02 0.1` | bridge | ALL M-CHECKS PASSED (45392 calls); the flood-fill logic is sound for all $f$ |

Other checks:
- The piece counts in Table `tab:checks` add up: $14+1+2644+64+484+64+13862=17133$ and $5+1367+84+4762+10309=16527$.
- The running times in Table `tab:repro` match the stored outputs.
- `ivcheck.py` encloses $f$, $f'$ and $f''$ as $g+[-E,E]^2$, $g'+[-E,E]^2$ and $g''+[-2E,2E]^2$, as stated in (a).
- The conditions (G) are decided exactly, with `Fraction`, orientation tests, a fold-back test and Liang–Barsky clipping.
  This resolves the earlier non-blocking items C1–C3 of the hostile audit B.

## 3. Quotations and credit
- **The quotation of NSV §12.3 (ll. 84–100) is verbatim** against `section12.tex`.
  - The only differences are macro renderings: $\Pr$ is written as $\P$, and the question environments become "Question
    12.3" and "Question 12.4".
  - The numbering is correct (questions share the counter in §12: 12.1–12.6).
  - "[NSV07, Question 12.5]" for the skeleton question and the phrase "may have multiple edges and loops" from §12.4 are
    both correct.
- **Credit:**
  - (A3) is attributed to Abreu [Abr22, Thm 1], with the $\dd m/\pi$ normalisation, to HKR [§6.8] ("the first
    intensity of the local maxima of A is 1/3 whereas that of the saddle points is 4/3", in units where the zeros have
    intensity 1), and to DSZ for the elliptic model.
  - The footnote on Abreu's $\frac13|\Omega|$ is correct (checked against his text, eq. (2.11), $d\nu=dz/\pi$).
  - The heuristic is credited to NSV, [NS10, §2.2.3] and [Abr22, §3, Remark 6].
  - The tools are credited: HP05 Thm 13, LT09 Ex. 4.9, Mecke, Rice (AW09 Thms 6.2, 6.4), Kelley, Walsh/Mergelyan, the
    Melnikov theory (Perko, Lichardová), prevalence (HSY92) and Doye–Massen.
  - Kupka–Smale is not named (revision 7). The [CPP18] sentence needs softening (revision 4).

## 4. Numerics
- **§11 opens with "numerical evidence, not proofs, and nothing else in the paper depends on them".**
  - The abstract ("Simulations indicate"), the end of §1 ("Monte Carlo simulations … suggest") and §12 ("In the
    simulations", "The simulations suggest") are all labelled.
  - Figure 1 is declared an illustration.
- **Every number in §11 and Table `tab:mc` matches `computation.md`.** This includes 8000 samples, 2,506,802 saddles,
  1,152,023 zeros, 383,906 maxima, 12,938 maxima tested, 926/950 bridges, $\P(N=n)$, the tails of $M$, and $\max M=26$,
  $\max\deg=31$. The "167 of 168" in §12 is from `constructor_B.md` (`wcheck.py`, seeds 500–505).
- **The derived quantities are consistent:**
  - $2\cdot\frac43\cdot8.0\cdot10^{-7}=2.1\cdot10^{-6}$, with the 95% range from $0.26$ to $7.7\cdot10^{-6}$;
  - $4\cdot0.01946=0.0778$;
  - $\sum_n\P(N=n)=1.0000$, with mean $2.6668$;
  - $\log\P(N=n)$ for $n=4,5,6$ is $-2.34,-5.82,-10.96$, with second difference $-1.7$.

## 5. References
- All 29 entries are cited, and the bibliographic data are correct as far as checked.
- **Confirmed online:**
  - Abr22: J. Fourier Anal. Appl. 28 (2022), no. 6, article 88;
  - HKR22: J. Stat. Phys. 187 (2022), no. 3, article 22;
  - Wal27: Math. Ann. 96 (1927), 437–450 (Walsh's theorem on arcs);
  - Lic00: Arch. Math. (Brno) 36 (2000), no. 5, 507–512 (CDDE 2000 issue). It contains the first-order formula for
    connections between two saddles.
- **Consistent with `literature.md` and standard data:** CPP18 (MNRAS 479 (2018) 973–993), DM05 (JCP 122, 084105), HP05,
  LT09, HSY92, DSZ04, Kel67, Irw70, Joh17, Mec67, Pei62, Sma61, ST04, NSV07 (GAFA 17 (2007) 887–935), NS10.
- **Book citations:** Rud87 Thm 20.5 (Mergelyan), Bog98 Thm 2.4.5 (Cameron–Martin) and Per01 §4.10 (global bifurcations
  in $\R^2$, saddle-connection Melnikov function) are correct.

## 6. Writing rules
- The author is "Paata Ivanisvili" only, in `\author` and in the PDF metadata (Creator and Producer are empty).
- A search of `main.tex` and `code/` for company names and for "agent" or "AI" finds only the acknowledgment line "This
  work was done with Grok Bot and Cursor agents."

## 7. Compilation
- `cp -r` to `/tmp/audit1`, then `latexmk -pdf` (pdfTeX, TeX Live 2023).
- Result: clean build, 22 pages, 0 warnings, no undefined or multiply defined references.
