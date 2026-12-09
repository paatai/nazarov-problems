# Paper audit 1 — version 3 of `paper/lattice-lebesgue/` (problem N223)

Target: source commit f48b21e6; `main.tex` md5 a15bf8b2e396774f8ffd46d288a494fd (unchanged by this audit); `main.pdf` (working tree)
md5 80d49efdd36eeed161d5dbaab8719e0d, 39 pp. Independent audit: no other auditor's report or scratch folder was opened.
Line numbers refer to `main.tex`. Scratch files: `code_audit1_v3/v3_checks.py` → `v3_checks.txt` (constants and brute-force checks,
all pass) and `code_audit1_v3/rerun_summary.txt` (reruns of `code/`, build).

## Verdict: PASS WITH FIXES

No mathematical error was found in Section 11. Every new proof was checked line by line, and the adopted constants (0.00243 with the
shift $s_m$, and $N_0=(500m\sqrt C)^{4\cdot3^{m+1}}$) follow from the proofs as written. The scripts reproduce their stored outputs
byte for byte, and the build is clean. Six text fixes are required. All concern scope or attribution, none a proof:

- three places state that the order $\ln^2N$ for fixed unions of convex sets is "classical: it is Travaglini's Theorem 1", which
  covers only polygons (fixes R1–R3);
- two places extend Theorem 11.9(b) from smooth-profile random halos to all "random protrusions of positive density" (fixes R4–R5);
- one sentence after Problem 13.2 omits the restriction $C\ge2$ of Corollary 11.12 (fix R6).

## Required fixes

Each old text occurs exactly once in `main.tex` (checked).

**R1. Abstract, last sentence (line 51).** Travaglini's Theorem 1 covers polygons only. For a fixed union of convex sets that is not a
polygon (for example, two overlapping discs), the order $\ln^2N$ follows from the paper's own Theorem 1.5 (`thm:fat`) and
Corollary 1.9(ii) (`cor:protrusions`). This is what the hostile audit says (M7 and §6). Calling it classical also conflicts with §1.5, paragraph 1,
which claims `thm:fat` as new.

- Old: `for a fixed set of either kind the order $\ln^2N$ is classical.`
- New: `for a fixed set of either kind the order $\ln^2N$ is not new: it follows from the results above, and for polygons it is classical.`

**R2. §1.5, third paragraph (line 205).** Same reason.

- Old: `the order $\ln^2N$ is classical: it is Travaglini's Theorem~1 \cite{Tr}, which he attributes to Podkorytov \cite{Po}, and it is recalled for all polygons by Nazarov and Podkorytov \cite{NP}; it also follows from Theorem~\ref{thm:fat} with Corollary~\ref{cor:protrusions}(ii) (Remark~\ref{rem:mlbcredits}).`
- New: `the order $\ln^2N$ is not new: for polygons it is classical (Travaglini's Theorem~1 \cite{Tr}, which he attributes to Podkorytov \cite{Po}, covers finite unions of non-overlapping convex polygons with integer vertices that contain the origin in their interior, and Nazarov and Podkorytov \cite{NP} recall it for all polygons), and in general it follows from Theorem~\ref{thm:fat} with Corollary~\ref{cor:protrusions}(ii) (Remark~\ref{rem:mlbcredits}).`

**R3. Remark 11.20 (credits, line 1383).** The remark itself lists only polygon results under "classical", but it calls the whole class
(fixed unions of convex sets) classical.

- Old: `a lower bound of order $\ln^2N$ is classical: Travaglini's Theorem~1 \cite{Tr}, which he attributes to Podkorytov \cite{Po}, covers finite unions of non-overlapping convex polygons with integer vertices that contain the origin in their interior, and Nazarov and Podkorytov \cite[\S0, item 1)]{NP} recall it for all polygons. It also follows from Theorem~\ref{thm:fat} with Corollary~\ref{cor:protrusions}(ii):`
- New: `a lower bound of order $\ln^2N$ is not new. For polygons it is classical: Travaglini's Theorem~1 \cite{Tr}, which he attributes to Podkorytov \cite{Po}, covers finite unions of non-overlapping convex polygons with integer vertices that contain the origin in their interior, and Nazarov and Podkorytov \cite[\S0, item 1)]{NP} recall it for all polygons. In general it follows from Theorem~\ref{thm:fat} with Corollary~\ref{cor:protrusions}(ii):`

**R4. §10.4, first paragraph (line 1064).** Theorem 11.9 is about one model: independent $X_k$ with $\mathbb P(X_k=1)=\phi(k/N)$,
$\phi\in C_c^\infty$. Its proof needs $\|F_\phi\|_1\le\|\hat\phi\|_1$, which fails for general profiles. The open case described in the
same paragraph (positive density near the corners at almost all scales) contains random sets that are not of this form. Version 2 said
"heuristically", and §1.3 of version 3 states the scope correctly.

- Old: `Random protrusions of positive density are not candidates: their norm is of order $N$ (Theorem~\ref{thm:halo}(b)).`
- New: `Random protrusions of positive density are not plausible candidates, since heuristically their norm is of order $N$; for the random halos of Theorem~\ref{thm:halo}, which have a smooth profile, this holds with probability at least $0.4$ (Theorem~\ref{thm:halo}(b)).`

**R5. Remark 11.11(a) (line 1240).** Same reason. The theorem's conclusions also hold with probability at least 0.4, not surely.

- Old: `(a) Theorem~\ref{thm:halo}(b) confirms that random protrusions of positive density have norm of order $N$ (Section~\ref{sec:open}); they are not counterexamples to $(\mathrm Q^*_2)$, but they are counterexamples to Problem~\ref{prob:MLB}.`
- New: `(a) For random halos with a smooth profile, Theorem~\ref{thm:halo}(b) confirms the heuristic of Section~\ref{sec:open} that random protrusions of positive density have norm of order $N$: with probability at least $0.4$ such a halo is not a counterexample to $(\mathrm Q^*_2)$, but it is a counterexample to Problem~\ref{prob:MLB}.`

**R6. Paragraph after Problem 13.2 (line 1460).** Corollary 11.12 has $R_N\subset[-N,2N]^2$, so it needs $C\ge2$. For $C=1$, Remark
11.8(c) shows that the single frame $I$ works for every $R$. The unqualified sentence is therefore false when read for a given $C$.

- Old: `and by Corollary~\ref{cor:frames}, for large $A$ the frames cannot be taken from a fixed finite subset of $\GL_2(\Z)$.`
- New: `and by Corollary~\ref{cor:frames}, for $C\ge2$ and large $A$ the frames cannot be taken from a fixed finite subset of $\GL_2(\Z)$.`

## What was checked, by task item

### 1. Statement scope

- **No surviving "one matched witness" claim.** The source contains no occurrence of "witness", "matched piece(s) per scale", "fine
  structure" or "in any frame" in the sense of S1.
- **S1 replacement applied.** The replacement text of S1 is in §10.4 (line 1076), essentially verbatim.
- **Restricted problem stated as open.** The restricted ML-B (Problem 13.2: $\|R\|\le A\ln^2N$, frames depending on $R$, overlap
  measured after the change of frame) is stated as open, and as sufficient, in the abstract, §1.3, §1.4, §10.4 and §13.
- **Problem 13.2 implies $(\mathrm Q^*_2)$.** The claimed constant $c(C)=\min\{A,c^2/K\}$ follows from summing (11.2), `eq:framepiece`.
- **Other new statements.** These match the theorems: Corollary 11.7 for $C\ge\frac32$; Corollary 11.10 for $C=2$; Theorems 11.15 and
  11.17 with their thresholds; Corollary 11.18 for $N\ge2^{2(s_m+3)}$, any $C$. Exceptions: R4–R6.

### 2. Items written by the writer and seen by neither check

**Lemma 11.4(b) is correct.**

- Columns are $\Z\cap[\ell,u]$ with $\ell$ convex and $u$ concave. Both are $\Lambda_P$-Lipschitz, and their linear extensions satisfy
  $\ell>u$ outside $[x_-,x_+]$.
- The symmetric difference of $\Z\cap[\ell,u]$ and $\Z\cap[\ell',u']$ lies in the two intervals between the endpoints. I re-checked this
  also when one or both intervals are empty. Hence it has at most $|\ell-\ell'|+|u-u'|+2\le2(\Lambda_P+1)|k_1-k_1'|$ points.
- Rows use slopes $1/\sigma$.
- Brute force on 150 random polygons (`v3_checks.txt`) agrees.

**Corollary 11.7 for $C\ge\frac32$ is correct.**

- $R^\diamond_N\subset[-\frac{N-1}2,\frac{3(N-1)}2]^2\subset[-CN,CN]^2$.
- $\Gamma=2\log_2(112/c_0^2)+1+8K'(1+4/c_0)$ is Theorem 11.6 with $\Lambda=1$ and $2A-1\le2\log_2(112/c_0^2)+1$.
- Yudin's bound needs the inscribed disc radius $(N-1)/\sqrt2\ge64$, that is $N\ge1+64\sqrt2=91.51$; the paper's $N\ge92$ is right.
- The blind reconstruction already had $C\ge\frac32$.

**Corollary 11.12 (fixed frames) is correct, for $C=2$ (see R6).**

- Inclusions: $[0,1]^2\subset P$ since $|x-p|\le1/\sqrt2<1$, and $P\subset\bar B(p,\sqrt2)\subset[-1,2]^2$.
- No transformed edge is axis-parallel: $\tan\alpha\notin\Q$, and $U^{-1}e_i$ are rational directions.
- So Lemma 11.4(b) gives $\Lambda_U$ independent of $N$.
- The a.e. overlap condition passes to each frame, because $U^{\mathsf T}$ is a measure-preserving bijection of $\T^2$.
- Theorem 11.6 needs no containment, so it applies to $UR_N$, which need not contain $Q_N$.
- Summing over $\mathcal F$ finishes the proof.
- The upper bound $\|R_N\|\le A\ln^2N$ is the polygon bound recalled in [NP, §0, item 1)].

**§1.6 (Verification) is accurate in substance.** I checked it against `AUDIT.md` (rounds 1–3), the ledger of `audit_hostile_B2.md`,
`blind_reconstruction_B2.md` and `constructor_B2.md`:

- Round 1 covered Sections 3–6, with blind reconstructions A and B. Round 2 covered Sections 7–10, with blind reconstruction C
  (localization) and D (multiscale).
- In round 3, the hostile audit ruled VALID or VALID WITH FIXES on Lemmas 1.1–1.3 (= 11.1, 11.2, 11.5), Theorems 1–4 (= 11.6, 11.9,
  11.15, 11.17) and B2-9 (the thin frame). There was no fatal error, S1 was raised, and N1–N5 were five inaccurate numerical claims.
- The constructor's constants were 1344 and $0.00218$, with shift $3+(m-1)(2\log_2m+35.3)$. This is larger than $3+s_m$, as stated.
- The blind reconstruction proved R1–R4 with 500 and 0.00243, and $C(m)=3+s_m$.
- Theorem 11.9 appears only in the hostile audit, Corollary 11.12 was only sketched by the audit, and Remark 11.8 appears only in the
  blind reconstruction.
- Optional precision: suggestions O1, O2 and O6.

### 3. Constants (recomputed in `v3_checks.txt`)

**Theorem 11.17 (rectilinear sets).**

- Each gap spoils scales in an open interval of length $\log_2(M/\varepsilon)=26+\log_2(m-1)$. That interval contains at most
  $27+\log_2(m-1)$ integers (checked by brute force).
- $(32/3)2^{-18}=4.069\cdot10^{-5}$, and $28.04(1+3\cdot2^{-11})\frac{16}3=149.766\le149.8$.
- Total $5.8548\cdot10^{-5}<5.86\cdot10^{-5}$.
- $\sqrt{5.86\cdot10^{-5}}=0.007655<0.00766$, and $(0.0174-0.00766)/4=0.002435>0.00243$.
- $0.00243/(4\ln^22)=0.001264$, and $0.00243/\ln^22=0.005058$.
- Corollary 11.18: $0.00974>0.0097$ and $1/(4\ln^22)=0.5203$.
- Step 2 (clusters, effective cells, the corner, the inclusion (2e)) was also checked by brute force on 2726 random rectilinear sets with
  small $M$ and $\varepsilon$. The check fails, as it should, if the strips are removed.

**Theorem 11.15 (unions of convex sets).**

- $X=4(\rho'D)^{1/2}\ge100$, so $q\le m(X+2)\le1.02mX$.
- $4.08(2\sqrt2)^{1/2}=6.8617<6.87$.
- $N^{3\beta/2}\ge N_0^{3\beta/2}=(500m\sqrt C)^6$ gives $q<N$.
- $64\cdot6.87=439.7\le440\le500$.
- The exponent is $3^{k^*-1}\beta/2\ge\beta/2$, and $\rho^*/64\ge500m\sqrt C\ge1$.
- $\ln(\rho^*/64)\ge\frac\beta4\ln N$, and $\frac{C_0^2}{12}\cdot\frac{\beta^2}{16}=\frac{C_0^2}{1728\cdot9^m}$.
- These steps were checked in log space at $N=N_0$ and $N=N_0^2$ for $m\in\{1,2,3,5,8\}$, $C\in\{1,2,100\}$ and every $k^*$.

The proofs as written, not only the blind reconstruction's notes, support both constants.

### 4. Proofs (all correct)

- **Lemma 11.1** (Cauchy–Schwarz and Parseval; $\sum w^2=(16/3)^2L_1L_2$ exactly).
- **Lemma 11.2** (factorisation; $|D_B(y)|\le1/(2\|y\|)$).
- **Lemma 11.5** ($\delta\le28\Lambda L_1/L_2\le c_0^2/4$; (b) in both cases using $c_0<8$; (c)).
- **Theorem 11.6** ($|\Omega_b|\le2^{-b-2}(4/c_0+1)2^{-b}$, giving $4K(1+4/c_0)$ per $b$).
- **Theorem 11.9.**
  - Far centres: $64/\pi^2=6.4846\le6.485$, and $12.97\cdot8=103.76\le104$.
  - Smooth part: $\sqrt{2\cdot16\cdot47/3}=22.39$.
  - Hoeffding: $(16/3)^2=28.444$, and $2\cdot14.23/28.45>1$.
  - Shifted Bernstein step: with $n_0=\lfloor N/2\rfloor$ the shifted frequencies are $<3N/2$, so $\|G\|_\infty\le2\max_{\Gamma_M}|G|$.
  - $4\mathcal N\le N^6$: the ratio is 0.61 at $N=2^{12}$ and decreasing.
  - $2\sqrt2\sqrt{85.38}=26.135$.
  - Moments: fourth moment $\le3\sigma^4+\sigma^2\le4\sigma^4$; Hölder gives $\ge\sigma/2$.
  - Talagrand: $4\sqrt\pi=7.09<7.1$, $4e^{-4}=0.073<0.08$, total $0.42>0.4$.
- **Corollary 11.10** ($52.4^2=2745.8\le2746$; the a.e. count $4K$ is right, since boxes containing 0 contain one of four quarter-squares
  at 0).
- **Lemma 11.13** (Steinhagen $w\le3r$, Minkowski on a symmetric rectangle of area 4; brute-force check on 120 thin sets).
- **Lemma 11.14** ($\lfloor2r_i\rfloor\ge r_i$ for $r_i\ge1$, then (2.1)).
- **Theorem 11.15**, Steps 1–6 (pigeonhole on bad $k$; $F\cup T$ covers all; the free coset for $p<q$ lattice lines; extreme set).
- **Theorem 11.17**, Steps 1–3 (the cells at $i\in\{0,P\}$ are unbounded, so $\chi=0$; the corner by minimality; (2e); (2f)).
- **Remark 11.19** ($\frac{N+1}{N^{1-\eta}+1}\ge N^\eta/2$).

### 5. Remark 11.8 (keep)

The remark is clearly labelled: its title says "outside the audited results", and its closing sentence says that nothing depends on it.
I checked the source: no other statement depends on it.

- (a) is trivially right.
- (b): $Q_N\subset R\subset[-(C-1)(N-1),C(N-1)]^2$, and $R$ is $(1+\lambda^{-1})$-doubly Lipschitz. Brute-force check for
  $C\in\{1.05,1.2,1.3,1.45\}$ in exact arithmetic.
- (c): $(R\triangle S)\cap B(v,N)$ lies on two lines, and $0.0174-\sqrt{7.2\cdot10^{-5}}=0.008915>0.0089$.

### 6. Novelty and bibliography

- **Novelty.** "New only in their uniformity" for Theorems 11.15 and 11.17 is stated, and the negative answer to ML-B is claimed as new.
  The fixed-configuration attribution needs R1–R3.
- **Ash–De Carli.** I verified §1.3 in the published text: "When $p=1$, the expected lower bound estimate of $\gamma\log^m(1+N)$ is valid,
  but the corresponding upper value is larger." No proof or reference is given there, so the paper's description is accurate.
- **Crossref data match** (authors, title, journal, volume, issue, year, pages, DOI) for:
  - AD09 (TAMS 361 (2009), no. 8, 4215–4232);
  - Ho63;
  - Le01 (Math. Surveys Monogr. 89, AMS 2001; Crossref dates the electronic edition 2005);
  - St22 (Abh. Math. Sem. Univ. Hamburg 1 (1922), 15–26);
  - Ta95 (Publ. IHÉS 81 (1995), 73–205);
  - Tr93 (Colloq. Math. 65 (1993), no. 1, 103–116);
  - KL18 (TAMS 370 (2018), no. 10, 6909–6932).
- **Ledoux, Corollary 4.10** is Talagrand's concentration for convex 1-Lipschitz functions of independent bounded variables, with the
  bound $4e^{-r^2/4}$. This is confirmed by several independent citing papers; I did not access the book itself.
- **Steinhagen.** The planar case, $w\le3r$, is the standard statement.
- **Cited theorem numbers.** Travaglini Theorem 1, KL18 Theorem 4.2 and NP §0 item 1) are unchanged from version 2.
- **Kolomoitsev–Liflyand is not cited**, so there is nothing to verify; see O5 for the correct data.

### 7. Scripts

Each script was rerun in a /tmp copy and its output matched the stored file byte for byte:

| Script | Rerun time |
|---|---|
| `theta_check.py` | 6 s |
| `dyadic_pieces.py` | 1 m 45 s |
| `lemma_q.py` | 73 s |
| `example_o.py` | 2 m 20 s |

The run times are consistent with §12.

- The two new scripts are the hostile audit's `pieces_check.py` and `theta_check.py`, with only the docstrings changed. Their outputs
  equal the audit's `pieces_check_N64.txt`, `pieces_check_N128_256.txt` and `theta_check.txt` on every reported row.
- Table 2 is the $n=20$ block. The largest difference between $n=10$ and $n=20$ is 0.0009, so "less than 0.001" is right.
- The values 0.1009, 0.0292, 0.0137, 0.0135, 0.0067 and 0.151, 0.184, 0.201, 0.146, 0.088, 0.168 match the outputs.
- "Halves": 0.1836 → 0.0883. "Less than a fifth": −3% for the square, −16.5% for the octagon.
- "Attained at a corner": $v=(-1,-1)$ is the vertex of the complementary quadrant at the corner $(0,0)$, where the piece equals the
  quadrant model $0.2250^2=0.0506$.
- Only audited or recomputed numerics appear.

### 8. Formalities

- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The rendered
  PDF shows the same, and pdfinfo reports Author "Curated by Paata Ivanisvili" with empty Creator and Producer.
- **Acknowledgment.** It reads exactly "This work was done with Grok Bot and Cursor agents."
- **No company names** appear elsewhere.
- **Clean build.** Three pdflatex passes in `/tmp`, with no warnings, no undefined references and no overfull or underfull boxes. The
  build has 39 pages, and its pdftotext output is identical to that of the working-tree `main.pdf`.

## Optional suggestions

- **O1. §1.6 (line 210).** The last clause says "checked only by the blind reconstruction", while Remark 11.8 says "and by us". Harmonise,
  e.g. `were checked by the blind reconstruction and by us, but not by the adversarial audit.`
- **O2. §1.6 (line 210).** "Section 12 reports only values that the audit confirmed" refers to the third-round numerics, that is §12.3.
  §12.1–12.2 were checked by the earlier paper audits. Consider "Section 12.3 reports only …".
- **O3. §10.4 (line 1074).** After "for rectilinear sets with boundedly many cuts", add "when $N\ge2^{2(s_m+3)}$", as in Corollary 11.18
  and the audit's M9.
- **O4. §10.4 (line 1076) and §11.3 (line 1248).** The fixed-frame refutation is for $C=2$ (sets in $[-N,2N]^2$). Saying so would
  prevent the misreading fixed in R6.
- **O5. Novelty of uniformity.** Next to the uniformity claim, a pointer to [KL, Theorem 4.2] would help: it is the closest uniform
  result, one-sided, for convex polyhedra between boxes. If Kolomoitsev–Liflyand is added, the correct data are: Yu. Kolomoitsev and
  E. Liflyand, *Asymptotics of the Lebesgue constants for a $d$-dimensional simplex*, Proc. Amer. Math. Soc. 149 (2021), no. 7,
  2911–2926, doi:10.1090/proc/15438. The hostile audit's "PAMS 2020" has the wrong year.
- **O6. §1.6.** The paragraph could name the remaining items proved for the paper:
  - Lemma 11.4(b), used only for Corollary 11.12;
  - the proof of the a.e. count $4K$ in Corollary 11.10 (the audit's M3);
  - the constant 0.0097 of Corollary 11.18.

  All three are verified here.

## Confirmation round (version 3, revision 1)

Target: commit 373be32b; `main.tex` md5 26ea66f456d9e83f76e481d5bd8f2d88 (the committed blob has the same md5); working-tree
`main.pdf` md5 f68877e5445a36eb2890a18cfa0c299e, 39 pp.

### Verdict: PASS

1. **My fixes are resolved.**
   - R1–R6 are applied verbatim: each new text occurs exactly once in the revised source, and each old text is gone.
   - The other auditor's fix (c) is the same sentence as R6.
2. **The two other changes introduce no error.**
   - §10.4 now reads "for example an irrationally rotated square when $C\ge2$ (Corollary 11.12)".
   - §11.4 ("Other frames") now reads "refutes this version for $C\ge2$ when the frames are taken from a fixed finite set, already for
     sets with $\|R\|\le A\ln^2N$ (Corollary 11.12)".
   - Both match the scope of Corollary 11.12, whose sets satisfy $R_N\subset[-N,2N]^2\subset[-CN,CN]^2$ for $C\ge2$. Theorem 11.6
     needs no containment, so the frame-by-frame argument holds for every such $C$.
   - These two insertions also cover my optional suggestion O4 (the subsection O4 calls §11.3 is §11.4).
3. **Nothing else changed.**
   - Starting from the f48b21e6 source, applying my six old→new replacements and the other auditor's two insertions reproduces the
     373be32b `main.tex` byte for byte.
   - The word-level diff (`git diff --word-diff f48b21e6 373be32b -- paper/lattice-lebesgue/main.tex`) shows no other change.
   - The author line, pdfauthor, acknowledgment and bibliography are untouched.
4. **The rebuild is clean.**
   - Three pdflatex passes of the committed source in `/tmp/audit1v3/build_r1`.
   - No warnings, no undefined references, no overfull or underfull boxes.
   - 39 pages. pdfinfo reports Author "Curated by Paata Ivanisvili", with empty Creator and Producer.
   - The pdftotext output is identical to that of the working-tree `main.pdf`.
   - The acknowledgment is exact, and no company names appear elsewhere.

The optional suggestions O1–O3, O5 and O6 remain optional. None is needed for PASS.
