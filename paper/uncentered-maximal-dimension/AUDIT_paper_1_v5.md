# Paper audit 1, version 5: `paper/uncentered-maximal-dimension/`

Audited files:

- `main.tex`, md5 `16b788f4cf3856ce2dfe29ea3a601f54` (commit `41e0c1f9`, 1403 lines).
- `main.pdf`, md5 `ddfa566fb26355ec3307e23dda62707b` (42 pages).
- `STATUS.md`, md5 `4d6876a43189e03cbb75adee007c4716`, section "Version 5".
- The 26 files added to `code/` in commit `41e0c1f9`: `README_code_F.md`; the eight scripts `check_F1_outside_mass.py`, `irregular_2d.py`, `caps_highdim.py`, `poly_caps_sym.py`, `cube_lemmas.py`, `consistency_F4_Hb.py`, `check_ray_flow.py`, `mc_outside_mass.py`; their nine stored outputs; and the eight `v5_rerun_*.txt` files.

The tracked files of the paper directory are unchanged between `41e0c1f9` and the current `HEAD` (`44a9ddf9`).

Compared with:

- Version 4: `main.tex` at commit `5daaeadd`, md5 `421f239b68ff08be1600b5727804b26c`.
- The sixth-pass records in `targets/uncentered-maximal-dimension/`: `constructor_F.md` (md5 `1e9cbb1608bedfae15aef397704314db`), `audit_hostile_F.md` (`1552366ec68cbe81e33c87c0de266d45`), `blind_statements_F.md` (`61a97d4fc17946990725b5b9a603f581`), `blind_reconstruction_F.md` (`4b5407f651ac1207ff277fb7cc069f3a`), and, in `AUDIT.md`, the "Coordinator's verdict, sixth pass" with the precision note of 2026-12-11 01:38 UTC.
- The source of [IJN]: `data/src/P107/main.tex`, md5 `74a8593051b2bff86a07d090f2fbb388`.
- `targets/ROLES.md`, md5 `75d172d33b685f923181b853a76e43d5` (writing rule, author line, acknowledgment, owner directive on constants).

My scripts and their outputs are in `code_audit1_v5/`:

- `rerun_sixth_pass.sh`: copies the eight new scripts to a fresh `/tmp` directory, runs each one single-threaded (`OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`, `NUMEXPR_NUM_THREADS` set to 1, `nice -n 10`, `timeout 900`), and compares each output with the stored output and with the `v5_rerun_*.txt` file. Output: `rerun_summary.txt`.
- `check_sec84_numbers.py`: reads the stored outputs in `code/` and checks every number quoted in Section 8.4, and the quoted values of \(p_F\). Output: `check_sec84_numbers_out.txt` (33 checks, 0 failed).
- `check_fixes.py`: applies the required fixes R1–R5 below to a copy of `main.tex` in a fresh `/tmp` directory, checks that each Old string occurs exactly once (also after the earlier fixes are applied), builds the copy with four pdflatex passes, and checks the log and the PDF text. Output: `check_fixes_out.txt`, ending in `ALL OK`.

No git write command was run, nothing was written outside this report and `code_audit1_v5/`, and the other auditor's report was not opened. In line with the owner directive, no constant was recomputed or improved; the only computations were the reruns and the checks of quoted numbers.

## Verdict: PASS WITH FIXES

I found no mathematical error in Theorem F, in Section 8, or in the passages changed since version 4, and every cited result is used within its hypotheses. The formalities pass, the PDF rebuilds byte for byte, the eight new scripts reproduce their stored outputs exactly, and every number quoted in Section 8.4 matches the stored outputs.

There are five required fixes. Each is a local change to one sentence:

- **R1. Marker, line 1095.** The sentence after Corollary 8.14 restates the range \(p<p_F(\lambda)\) without the dagger that this range carries everywhere else.
- **R2. Credits, line 256.** The sixth-pass paragraph says that the hostile audit rated all results valid. In fact it rated Lemma 8.4 "valid with fixes", and the third-pass paragraph (line 252) keeps these two ratings apart.
- **R3. Numerics, line 1201.** Two Monte Carlo values, both 0.497, are below the proved lower bound \(\frac12\) of Proposition 8.8. They are reported without their error.
- **R4. Overclaim, line 1194.** The words "a proof must use all levels below \(t\)" do not follow from Proposition 8.21, which only excludes using a single lower level at a fixed ratio.
- **R5. Numerics, line 1203.** "The chain held in all cases" is false at \(\lambda=0.25\). There the bound of Theorem 8.2 is about \(1.9|U|\), above the bound \(|U|\) of Corollary 8.7(a). The hostile audit tested that last link only for \(\lambda\ge\frac12\).

`code_audit1_v5/check_fixes.py` confirms that each Old string occurs exactly once. It also confirms that a copy with all five fixes builds cleanly: four passes, 0 errors, 0 warnings, 0 undefined references, 0 overfull or underfull boxes, no `??`, 42 pages, and exactly one dagger more in the PDF text.

## Required fixes

Line numbers refer to `main.tex` with md5 `16b788f4cf3856ce2dfe29ea3a601f54`. Each Old string occurs exactly once in that file.

**R1. Line 1095: dagger on the restated range \(p<p_F(\lambda)\).** The precision note in `AUDIT.md` says that the constant \(C=3\) and \(p_F(\lambda)\) were checked by the hostile audit only. Accordingly, the paper marks the range with † in Theorem F(d) (line 192) and in Corollary 8.14(b) (lines 1082 and 1084), and the credits (line 256) list "the explicit range \(p<p_F(\lambda)\)" among the single-pass items. The sentence after Corollary 8.14 restates this range without a marker. Under the convention of line 258, an unmarked statement was checked by two passes.

Old:
```latex
to $1<p<p_F(\lambda)$, and the range of $\lambda$ in (a) does not depend on $n$;
```
New:
```latex
to $1<p<p_F(\lambda)$ \auditonly, and the range of $\lambda$ in (a) does not depend on $n$;
```

**R2. Line 256: the hostile audit's rating.** `audit_hostile_F.md` (summary table and §2.2) rates Lemma F1b, which is Lemma 8.4, "VALID WITH FIXES": the inequality is correct, but its equality example fails for \(\lambda<\frac14\). It rates every other result "VALID". The sixth-pass verdict in `AUDIT.md` says the same ("Lemma F1b VALID WITH FIXES"). Line 252, on the third pass, keeps the two ratings apart ("rated the first four results valid and the last two valid with fixes"), so line 256 should do the same. Line 254, on the fourth pass, is correct as it stands: there every result was rated valid.

Old:
```latex
and rated all results valid. It checked the statement and the proof of \cite[Theorem~1]{IJN}
```
New:
```latex
and rated Lemma~\ref{lem:oned} valid with a fix of its equality example and all other results valid. It checked the statement and the proof of \cite[Theorem~1]{IJN}
```

**R3. Line 1201: Monte Carlo error of the values below \(\frac12\).** The stored output `code/check_F1_outside_mass_output.txt` (lines 16 and 20) covers the cube in the cube at \(\lambda=0.99\). For \(n=1\) and \(n=200\) it gives \(\Out/|U|=0.0050\pm0.0003\). The script prints two standard errors (line 53 of `check_F1_outside_mass.py`), so the ratio is \(0.497\pm0.03\). The two values 0.497 are therefore below the proved bound \(\frac12\) of Proposition 8.8 only within the Monte Carlo error. For comparison, the exact value for \(n=1\) is 0.005013 (`code/caps_highdim.txt`, line 13), which is a ratio of 0.501. As written, the paper sets these values "against the bounds \(\frac12\) …" with no comment. Discrepancy 11 of `STATUS.md` states that the paper says "within the Monte Carlo error" here. The paper says this only about the hostile audit's run (line 1203).

Old:
```latex
against the bounds $\frac12$ of Proposition~\ref{prop:cubeout} and $1+2\lambda$ of Corollary~\ref{cor:out}(a).
```
New:
```latex
against the bounds $\frac12$ of Proposition~\ref{prop:cubeout} and $1+2\lambda$ of Corollary~\ref{cor:out}(a); at $\lambda=0.99$ the Monte Carlo error of the ratio is about $0.03$, so the values below $\frac12$ are consistent with Proposition~\ref{prop:cubeout}.
```

**R4. Line 1194: what Proposition 8.21 shows.** Fix \(\alpha\) and \(C\). Proposition 8.21 shows that \(\Psi(t)\) cannot in general be bounded by the terms of (8.13) plus \(C\,t\,D(\alpha t)\) at the single lower level \(\alpha t\). It does not show that a proof must use all levels below \(t\). Line 196 and line 1185 state the result correctly ("cannot in general be paid by a single lower level \(\alpha t\)"). The sixth-pass hostile audit asked for the same kind of weakening in Remark 8.24, and that fix was incorporated (it is credited at line 256).

Old:
```latex
so a proof must use all levels below $t$.
```
New:
```latex
so a proof cannot rest on one lower level at a fixed ratio.
```

**R5. Line 1203: the last link of the chain at \(\lambda=0.25\).** `irregular_2d.py` tests the link from Theorem 8.2 to Corollary 8.7(a) only for \(\lambda\ge\frac12\): its condition is `(lam < 0.5 or chain4 <= bnd + 0.01)`. The hostile report says so too ("the last link for λ ≥ ½"). At \(\lambda=0.25\) the script takes \(\mu=0\). In the plane, Theorem 8.2 then gives \((1-\lambda^2)\lambda^{-1}\tau_K(0)|U|=1.875|U|\), because \(\tau_K(0)=\frac12\) for every symmetric body. In all 45 cases at this \(\lambda\), the stored output `code/irregular_2d.txt` shows values between 1.86 and 1.95 for the forms of this bound that were tested. All of them exceed the bound \(|U|\) of Corollary 8.7(a). The paper is not contradicted, since for \(\lambda<\frac12\) the proof of Corollary 8.7(a) uses the trivial bound, which held in all cases. But the sentence "The chain held in all cases" is not accurate.

Old:
```latex
The chain held in all cases within the Monte Carlo error, and the largest values
```
New:
```latex
The chain held in all cases within the Monte Carlo error, without its last link for $\lambda=0.25$, where Corollary~\ref{cor:out}(a) is the trivial bound $\Out_\lambda(U)\le|U|$ and is smaller than the bound of Theorem~\ref{thm:out}; the largest values
```

## Optional suggestions

- **S1. Lines 192, 245, 1138 and 1311: the definition of \(p_F(\lambda)\).** Theorem F(d) introduces \(p_F(\lambda)\) in a sentence about \(\frac12\le\lambda<1\), and Corollary 8.14(b) defines it only for \(\frac12\le\lambda<1\). Lines 245, 1138 and 1311, however, use \(\max\{1+\lambda,p_F(\lambda)\}\) for every \(\lambda\in(0,1)\). The formula makes sense for every \(\lambda\), with \(\omega(\lambda)=\min\{1,(1-\lambda)(1+2\lambda)\}\) as defined on line 184. With that reading, the maximum equals \(1+\lambda\) for \(\lambda\le\frac{\sqrt{17}-1}4\). A possible change in Theorem F(d): replace `whenever $p<p_F(\lambda)=1+\frac\lambda{(1+\lambda)\omega(\lambda)}$ \auditonly;` with `whenever $p<p_F(\lambda)$ \auditonly, where $p_F(\lambda)=1+\frac\lambda{(1+\lambda)\omega(\lambda)}$ for $0<\lambda<1$;`.
- **S2. Line 1138: \(f=\one_Q\) in the proof of (8.13).** The proof of (8.13) assumes \(f\in C_c^+\). For \(f=\one_Q\) and \(t\ge\frac{1+\lambda}2\) we have \(E_t=Q\) and \(U_t=\interior Q\). So the facts the proof uses (that \((f-t)_+\) vanishes off \(U_t\), and that \(f\le t\) on \(Z_t\)) hold only off the null set \(\partial Q\). That is enough, and a parenthesis saying so would help the reader.
- **S3. Line 191: where \(n_0(p,\lambda)\) is defined.** Theorem F(c) says "explicit for \(m\ge n_0(p,\lambda)\)", but \(n_0\) is defined only in Theorem 8.15. Adding "(Theorem~\ref{thm:ballslambda})" would point the reader there.
- **S4. Line 1203: "a few per cent".** In section 1 of `code/caps_highdim.txt`, the bound of Lemma 8.3(iii) exceeds the outside mass by 1.4% to 8.7%. "By 1 to 9 per cent" would be more precise.
- **S5. Problem 8.23 (line 1190) and line 1194: measurability of \(t\mapsto\Psi(t)\).** The integral \(\int_0^\infty t^{p-2}\Psi(t)\,dt\) is used without showing that \(\Psi\) is measurable. Reading it as an upper integral is enough for everything stated. In the proof of Theorem 8.11, the issue does not arise, because \(\Psi\) is replaced by \(\omega t|U_t|\) before integrating.

## Checks performed

**Records.** I read `constructor_F.md`, `audit_hostile_F.md` (including fixes X1–X8 and its numerical section), `blind_statements_F.md`, `blind_reconstruction_F.md`, and the sixth-pass verdict and precision note in `AUDIT.md`. I also read the "Version 5" section of `STATUS.md` (discrepancies, code md5 table, rerun table, items for auditors) and `README_code_F.md`.

**Diff from version 4.** Using a `diff` of the two `main.tex` files, I read every changed passage in full:

- the macros (lines 39–40), subject classes and keywords (53–54), and the abstract (57);
- line 86 (the superharmonic example for \(\lambda=0\));
- Theorem F and the paragraphs around it (182–196);
- the theorem headers of G, H and I (204, 214, 231);
- the paragraph after Theorem I (245) and the novelty paragraph (248);
- the credits (250, 256–257), the plan of the paper (261), and Remark 7.8(1) (852);
- all of Section 8 (899–1206);
- Remark 11.1 (1278), line 1295, and open problem 5 (1311);
- Section 13 (1315, 1332–1334);
- the new bibliography entries (1347–1348, 1366–1367).

**Mathematics.**

- *Theorem F against Section 8.* As line 909 says, part (a) is Corollary 8.7 and Proposition 8.8, part (b) is Theorem 8.11, part (c) is Theorem 8.15, and part (d) is Corollary 8.14. Each statement in Theorem F matches the corresponding statement in Section 8, including the hypotheses, the quantifiers, the threshold \((\sqrt{17}-1)/4\), and \(p_F(\lambda)\to\infty\).
- *Section 8.1.*
  - Definition (8.1) and \(\Out_1(U)=0\).
  - Lemma 8.3: the ray distance \(b_\theta\) is lower semicontinuous with \(b_\theta\ge\delta\), and the polar-coordinates bound with the factor \(1-\lambda^n\).
  - Lemma 8.4: the rising-sun argument with \(q=\frac{\lambda-\mu}{1-\mu}\) and \(\Gamma(s)=\int_s^\beta(\one_P-q)\). The equality example after fix X1 (\(\alpha=\beta-\ell/q\), \(a=1\) on \((\beta-\ell,\beta)\), \(a=\mu\) on \((\alpha,\beta-\ell)\)) has \(g\ge\lambda(\beta-s)>0\) and is valid for every \(\lambda\) and \(\mu\).
  - Lemma 8.5: Fubini along the direction \(\theta\). On each line, \(g(s)=\delta(x+s\theta)\) is 1-Lipschitz because \(\|\pm\theta\|=1\), \(b_\theta=\beta_k-s\) on each component, and \(a_\theta=-g'\); Lemma 8.4 is then applied on each component.
  - The proof of Theorem 8.2: Rademacher's theorem, \(h_K(v_y)\le1\), Lemmas 8.3(iii) and 8.5, and Tonelli.
  - Lemma 8.6:
    - (a) The monotonicity of the sections by Brunn–Minkowski in \(\mathbb R^{n-1}\): both sections are non-empty compact sets of equal measure, and \(\kappa=\frac{u+u'}{2u'}\). Then the mean-value step and \((h-s_0\mu)/(2h)\le(1-s_0\mu)/2\).
    - (b) The cone lies in the ball of radius \((1-\mu^2)^{1/2}\) about \(\mu e_1\) for \(\mu^2\le\frac12\).
    - (c) The exponential representation of the cone measure, \(\mathbb E e^{sv_ir_i\xi_i}=(1-s^2v_i^2)^{-1}\le e^{2s^2v_i^2}\), \(s=\mu/8\), and \(\mathbb P(T<n/2)\le(\sqrt e/2)^n\).
    - (d) The facet count for the cube.
  - Corollary 8.7: with \(\mu=2\lambda-1\) we get \(\frac{1-\mu}{\lambda-\mu}=2\), and with \(s_0=\lambda\) the bound is \((1-\lambda)(1+2\lambda)\); \(\omega(\lambda)\le3(1-\lambda)\) in both ranges of \(\lambda\). Parts (b) and (c) use \(\mu=\lambda/2\le1/\sqrt2\).
  - Proposition 8.8, and Remark 8.9 as a description of the blind route.
- *Section 8.2.*
  - Lemma 8.10, through the proof of Lemma 7.1 with \(q=2\) (the bodies are centred dilates of \(K\)).
  - Theorem 8.11:
    - The one-level inequality (8.13): transport, coverage \(\rho_t\ge\gamma\) on \(U_t\), Cauchy–Schwarz on \(U_t\), and \(\Psi(t)\le t\Out_\lambda(U_t)\).
    - Integration over levels: layer cake, Cauchy–Schwarz in \(t\), and Tonelli with \((t-f)^2\le t^2\). This gives (8.12).
    - The root \(y_0\), the bound \((\sqrt2A+\sqrt{2A^2+4\omega\eps})^2\le16A^2+8\omega\eps\), the second choice of \(\eta\), and the monotonicity claims.
  - The three new ‡ items:
    - line 1053, the reduction to \(C_c^+\) by Lemma 2.1, valid because \(f\mapsto X\) is continuous on \(L^p\);
    - line 1074, the case \(\lambda=1\), where \(\omega=0\), \(\gamma_n(1)=\kappa_n\) and (8.12) becomes \(X(X-1)\ge\tau\) with \(s=2\);
    - line 1135, \(U_t=\interior Q\) for \(t\ge\frac{1+\lambda}2\).
  - Corollary 8.14 (a)–(c), including the equivalence \(p\ge p_F(\lambda)\iff F_p(\lambda)\ge0\) and \(p_F(\lambda)>1+\lambda\iff\lambda>\frac{\sqrt{17}-1}4\).
  - Theorem 8.15 (a)–(c):
    - for \(n\ge n_0\), \(e^{-n\lambda^2/8}\le\frac{\lambda^2}{4(1+\lambda)(p-1)}\), \(\omega\le\eps_B\), and \(\eps\ge\eps_B\), via \(\gamma_n(\lambda)>\frac\lambda{1+\lambda}\);
    - monotonicity of \(\eta\);
    - the blind thresholds, including \(\lambda^2/512<0.19\);
    - [IJN] in the finitely many remaining dimensions.
  - Remarks 8.16 and 8.17.
- *Section 8.3.* Lemmas 8.18 and 8.19, Remark 8.20, Proposition 8.21, Problem 8.23, the implication \(X-1\ge\min\{1,\frac{\gamma^2}{32A_0^2(p-1)^2},\frac\gamma{4Cp(p-1)}\}\), the claim that the estimate holds with \(C=\omega(\lambda)/p\) for \(p\le1+\frac{\gamma}{2\omega(\lambda)}\), and Remark 8.24 (weakened as fix X6 asks).
- *Cited results.*
  - [IJN, Theorem 1] (`data/src/P107/main.tex`, lines 189–193 and 208) holds for every symmetric convex body, every \(\lambda\in(0,1]\) and every \(p>1\). For \(\lambda<1\) its constant comes from the compactness argument of its Lemma 1 and is not explicit. The misprint \(\lambda^{-n(p-1)}\) in a denominator (display after the label `krivoi`) and the unaddressed joint measurability are as described in Remark 8.16, and the theorem is used only qualitatively in finitely many dimensions.
  - Bourgain's theorem (Theorem 7.2) is used as in version 4 (absolute \(A_0\), every symmetric body).
  - Brunn–Minkowski [Ga02] is applied to non-empty compact sets in \(\mathbb R^{n-1}\).
  - [Ba97, Lemma 2.2] is exactly the argument that the paper attributes to it.
- *Changed passages outside Section 8.*
  - Line 86: \(\min(1,|x|^{2-n})\) is superharmonic, so \(M_0f=f\), and \(f\in L^p\) exactly for \(p>\frac n{n-2}\).
  - The abstract, lines 196, 245 and 248, Remark 7.8(1), Remark 11.1 and open problem 5 claim nothing beyond what Theorem F and Section 8 prove. They state as open what is open: cubes, and bodies with flat caps, at fixed \(\lambda<1\) and large \(p\), and question (b). The use of \(p_F(\lambda)\) for \(\lambda<\frac12\) on lines 245 and 1311 is the subject of S1.

**Markers.** Including the definitions on lines 36–38, `main.tex` has 56 occurrences of `\auditonly` (version 4: 33), 31 of `\blindonly` (21) and 13 of `\newinpaper` (10). Section 8 has 19, 9 and 3 of these. All three new ‡ items are in Section 8, and they are correct (see above). I compared every marker in Theorem F, Section 8 and the credits with the sixth-pass verdict and the precision note:

- The † items are the specific inequality of Theorem 8.2, Lemmas 8.3–8.6, \(C=3\), \(p_F(\lambda)\), the explicit gains and thresholds of the write-up, Theorem 8.15(c), the last sentence of Remark 8.17, and all of Section 8.3 (by its opening sentence, line 1120).
- The (∗) items are the blind constants: \(C=29\), the blind \(\omega_n\) for balls and cross-polytopes, the second \(\eta\), the blind thresholds, Corollary 8.14(c), and Remark 8.9.
- The unmarked items are the qualitative (OM_C), the decay for balls and cross-polytopes, Theorem 8.11 without explicit \(\eta\), Corollary 8.14(a), the qualitative parts of Theorem 8.15(a),(b), and Proposition 8.8 (which the blind also remarked).

The only exception is line 1095 (R1).

**Section 1.4 (credits for the fifth and sixth passes, line 256).** I checked each sentence against the records:

- The fifth write-up was not audited. Its cube statements were proved again in the sixth write-up.
- The list of results proved by the sixth write-up is correct.
- The hostile audit found no fatal or serious error. The paper misstates its rating (R2).
- The hostile audit checked [IJN, Theorem 1].
- The eight fixes, one of them optional, are X1–X8 of `audit_hostile_F.md` §7, and all are incorporated: X1 in Lemma 8.4 (the equality example, in the general form the hostile audit offered as an optional addition), X2 in Lemma 8.18(b) (\(E_t=Q\)), X3 in Theorem 8.15 (the closing sentence on [IJN]), X4 in Corollary 8.14(b) (the open interval), X5 in Lemma 8.3, X6 in Remark 8.24, X7 in Section 8.3 (the definition of \(m(t)\)), and X8, the optional one, in Remark 8.16.
- The first blind reconstruction timed out. The second worked from the isolated file set listed in `blind_reconstruction_F.md`.
- The five statements it was given are the qualitative parts of Theorem F, R1–R5 of the verdict. It proved them by its own route, noted the cube example, and repaired the measurability step of [IJN].
- The closing list of single-pass items agrees with the precision note.

**Formalities.**

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 51) and `pdfauthor` (line 6) are correct, and `pdfinfo` shows "Author: Curated by Paata Ivanisvili".
- The prescribed acknowledgment sentence appears exactly once, in the unnumbered subsection "Acknowledgments" (line 1339), in both the source and the PDF text.
- There are no other company, laboratory or product names, no e-mail addresses and no affiliations in `main.tex`, the PDF text, `STATUS.md` (version 5 section) or the new code files. Every `@` in `main.tex` is a tabular `@{}`.
- [Ba97] (K. Ball, *An elementary introduction to modern convex geometry*, Flavors of Geometry, MSRI Publ. 31, Cambridge Univ. Press, 1997, 1–58) and [Ga02] (R. J. Gardner, *The Brunn–Minkowski inequality*, Bull. Amer. Math. Soc. (N.S.) 39 (2002), no. 3, 355–405) are accurate, and each is cited once, for what it contains.

**Rebuild.**

- I ran four pdflatex passes on a copy of `main.tex` in a fresh directory, `/tmp/audit1_v5/build_20261211_015004`, and repeated this in `/tmp/audit1_v5_verify_build_lBQH` with the same result. The runs used `SOURCE_DATE_EPOCH=1796791200` and `FORCE_SOURCE_DATE=1`; that epoch is the PDF's creation date, 2026-12-09 04:40 UTC.
- All four passes exited with 0. The final log has 0 errors, 0 warnings, 0 undefined references and 0 overfull or underfull boxes, and the PDF text contains no `??`.
- The PDF has 42 pages, and its md5 is `ddfa566fb26355ec3307e23dda62707b`, identical to the committed `main.pdf`.

**Numerics.**

- All 26 new files in `code/` match the md5 table in `STATUS.md`. The 17 copied files are byte-identical to their sources in the sixth-pass code folders under `targets/uncentered-maximal-dimension/`.
- All eight scripts were rerun single-threaded with Python 3.12.3, NumPy 2.5.5 and SciPy 1.18.1. Each exited with 0 and empty stderr. Each output is identical to the stored output (after removing the final `EXIT 0` line that four of the stored outputs carry) and to the corresponding `v5_rerun_*.txt`.
- The rerun times are:

  | Script | Time |
  |---|---|
  | `check_F1_outside_mass` | 20.9 s |
  | `consistency_F4_Hb` | 0.1 s |
  | `poly_caps_sym` | 15.0 s |
  | `cube_lemmas` | 51.4 s |
  | `irregular_2d` | 30.2 s |
  | `caps_highdim` | 60.5 s |
  | `check_ray_flow` | 74.4 s |
  | `mc_outside_mass` | 9.5 s |
  | Total | 262.0 s |

  The md5s of the eight outputs equal those in the rerun table of `STATUS.md`. The times are within 5% of the times listed there (total 256.0 s), and Section 13 says "about 260 seconds".
- `check_sec84_numbers.py` confirms every number in Section 8.4 against the stored outputs (33 checks, 0 failed). This includes:
  - the four cube-in-cube ranges;
  - the Euclidean values 0.292, 0.182, 0.0148, 0.0000 and 0.0258, 0.0020, 0.0000;
  - the cube-norm values 0.218, 0.0782, 0.0008 and 0.0000 with \(U\) a Euclidean ball;
  - 0.667 for cubes with holes, and 0.866 for Lemma 8.4;
  - 225 = 5 × 9 × 5 cases, and the maxima 0.776, 0.654, 0.560, 0.531, 0.522, all for the square norm;
  - 30 pairs \((\lambda,\mu)\);
  - the original example failing for \(\lambda<\frac14\);
  - 0.68 for frames, boxes and unions of two cubes;
  - the \(z\)-score 1.18 and the excess 0.0067;
  - the blind minima 0.630 and 0.536;
  - the blind outside masses for the ball (0.294, 0.078, 0.0001, 0.0000, 0.0000), the cross-polytope (0.326, 0.166, 0.0067, 0.0000, 0.0000) and the cube (0.327 to 0.334);
  - the quoted values of \(p_F\).

  The two descriptive statements that are inaccurate are fixed by R3 and R5, and S4 is optional.

## Confirmation of revision 1

**PASS.**

Audited: commit `9340ecbe`, with `main.tex` md5 `9d112e00dc76fd77fce3e27e0910f575` and `main.pdf` md5 `1d5dfbd162c913a5a97c157ec35a8109` (42 pages). Both files in the working tree equal the committed ones.

A character-level diff against `41e0c1f9` (`main.tex` md5 `16b788f4cf3856ce2dfe29ea3a601f54`) shows exactly the 14 replacements announced, on lines 184, 191, 192, 256 (two), 1071, 1095, 1112, 1138 (two), 1194, 1201 and 1203 (two). There are no other changes, and the file still has 1403 lines, so the line numbers above are unchanged. I did not open the other auditor's report, and I ran no git write command.

**(a) My required fixes are correctly applied.**

- **R1, R2, R4 and R5** are applied verbatim, on lines 1095, 256, 1194 and 1203.
- **R3** (line 1201) states the standard error instead of two standard errors. Its value is correct: the script uses \(m=2\cdot10^5\) samples per case, and with \(q\approx0.0050\) the standard error of the ratio is \(\sqrt{q(1-q)/m}/(1-\lambda)=0.0158\approx0.016\). The values 0.497 lie about 0.2 standard errors below \(\frac12\), so "consistent with Proposition 8.8" is right.
- **S1, S3 and S4** are applied verbatim.
- **S2** is reworded as "(the null set \(\partial Q\), where \(f=1>M_\lambda f\), does not matter)". This is correct. The proof of Lemma 8.18(b) gives \(U_t=\interior Q\) for \(\frac{1+\lambda}2\le t<1\), so \(M_\lambda\one_Q\le\frac{1+\lambda}2<1=f\) on \(\partial Q\). The proof of (8.13) uses \(G\ge f\) only inside integrals against \(\rho_t\,dx\), so this null set does not matter.

**(b) None of the 14 changes introduces an error or overclaim.**

- **Line 184, "non-empty \(U\)".** Correct: this removes the case \(0/0\), and a non-empty open set has positive measure.
- **Line 256, "its role instructions".** Correct. Line 7 of `blind_reconstruction_F.md` lists `ROLES.md` among the eight files the blind read, and the sentence now covers all eight.
- **Line 1071, "\(\omega X\le\omega+\omega\eta\le\omega+\frac\eps2\)".** Correct: equality holds when \(\omega=0\). The strict inequality \(A\sqrt{X(X-1)}<\frac\eps2\) still contradicts (8.12).
- **Line 1112, "the blind reconstruction found the first independently".** Correct. Lines 273–275 of `blind_reconstruction_F.md` report the misplaced factor \(\lambda^{-n(p-1)}\), and the blind had no access to the hostile audit.
- **Line 1138, "is open; this is the analogue of question (a) for cubes and fixed \(\lambda<1\)".** This is more accurate than before, because question (a) (line 79) concerns \(\eps^*(n,p,1)\).
- **Consequences of S1.** For \(\lambda<\frac12\), \(p_F(\lambda)=1+\frac\lambda{1+\lambda}<1+\lambda\). So on lines 245, 1138 and 1311, \(\max\{1+\lambda,p_F(\lambda)\}=1+\lambda\) for \(\lambda\le\frac{\sqrt{17}-1}4\). The claims made there follow from Corollaries 6.7(a) and 8.14(b). The local definition in Corollary 8.14(b), for \(\frac12\le\lambda<1\), agrees with the new global one.
- **Daggers.** The number of daggers in the PDF text goes from 55 to 56. Only R1 adds one; S1 moves an existing dagger.

**(c) The build is clean.** I built the committed `main.tex` in the fresh directory `/tmp/audit1_v5_rev1_build_IJxD`, with four pdflatex passes and `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`:

- All four passes exited with 0.
- The final log has 0 errors, 0 warnings, 0 undefined references and 0 overfull or underfull boxes.
- The PDF text contains no `??`.
- The PDF has 42 pages, its Author is "Curated by Paata Ivanisvili", and the acknowledgment appears once.
- The PDF md5 is `1d5dfbd162c913a5a97c157ec35a8109`, identical to the committed `main.pdf`.

**Optional, outside the paper.** In `STATUS.md`, replacing the quoted acknowledgment dropped a sentence-ending period in three older sections. Line 516 reads "the prescribed acknowledgment sentence It occurs", line 894 reads "the prescribed acknowledgment sentence No other company", and the bullet on line 614 ends without a period. Adding a period after "sentence" in each place fixes this.
