# Paper audit 1, version 5 — Paper 95 (`paper/busemann-petty-5/`, N112)

Auditor: paper auditor 1 (version 5), 2026-12-10. I did not open `AUDIT_paper_2_v5.md` or any file in `code_audit2_v5/`; the name of
the one file in that folder appeared once in a directory listing. No git write command was run. Files written: this report and
`code_audit1_v5/` (listed at the end). Scratch work is in `/tmp` only. Following the owner directive, no constant was chased; I only
checked that every constant exists and is fixed before the quantity it is absorbed against is chosen.

## Files audited
- `main.tex`: md5 `2f9adb5f0206ed7afa21ea501c9e490f` (commit `7bdacedb`), 245,898 bytes, 1452 lines. This matches the task.
- `main.pdf` (working tree, uncommitted on purpose: commit `7bdacedb` says "PDF held back until both audits pass"): md5
  `298a4a07b5e04e514bd9727b8ab0da37`, 45 pages. This matches. Its extracted text is identical to that of a fresh build of `main.tex`.
- `STATUS.md`, section "Version 5". The md5s of `constructor_E.md`, `audit_hostile_E.md`, `blind_statements_E.md`,
  `blind_reconstruction_E.md`, `AUDIT.md` and `NOTE.md` in `targets/busemann-petty-5-8/`, and of `targets/ROLES.md`, all match the
  table in `STATUS.md`.
- Version 4 source, for comparison: taken read-only from git history (`7bdacedb~1`) into `/tmp`.

## Verdict: PASS WITH FIXES

The new mathematics is correct as written. I re-derived every proof of §8 line by line, as a hostile referee:
- Lemma 8.1 (normal cones) and Lemma 8.2, including the exact formula \(\rho'(\psi\pm)=-\rho(\psi)\tan(\beta_\pm(\psi)-\psi)\);
- Lemma 8.3, the equation (8.4) and the fact \(B(\frac\pi2)=\{\frac\pi2\}\);
- the \(\mathbb R^4\) estimates of Lemma 8.5, with one constant for both base points (hostile finding F1);
- Theorem 8.6 (the ends), Remark 8.8 (the pole), Theorem 8.9 (interior points), the proof of Theorem H for \(n=4\), and Corollary 8.11.

I found no mathematical error and no missing hypothesis. Every cited result is used within its hypotheses, and every inequality,
quantifier and endpoint checks out. All four hostile findings, F1–F4, are reflected in the paper. Together with §7, which is unchanged
in substance since version 4, Theorem H is proved for every even \(n\ge4\) with no regularity assumption.

The other items also pass:
- **Removed items.** Version 4's Proposition 7.15 and Theorem H(b) are gone, and no reference to them dangles. Lemmas F and N\(_4\) are
  no longer open problems; they are now Corollary 8.11.
- **Markers.** Removing † from Lemma 7.3 is justified, and Remark 8.8 is the only new †.
- **Title.** It is accurate and does not overstate the results.
- **Build and formalities.** The build is clean, and the formalities are met.

There are three required fixes, all MINOR or TRIVIAL. None of them touches a statement, a proof, a number or a marker. All three concern
the paper's account of its own sources:
- The credits paragraph says that the proof of Lemma 8.3 follows the write-up. It is the blind reconstruction's proof, almost word for
  word (R1).
- The dependency list after the proof of Theorem H for \(n=4\) omits Lemma 6.5. The proof of Theorem 6.7 uses that lemma (R2).
- The credits paragraph says that the fifth-pass hostile audit "reran the script of the write-up". Its report records reading the
  script and its output and confirming the numbers with independent code, but not a rerun (R3).

## Required fixes (graded)

Each Old string occurs exactly once in `main.tex`, and still exactly once after the earlier fixes have been applied. The script
`code_audit1_v5/check_fixes.py` checked this; its output `check_fixes.txt` ends "RESULT: uniqueness OK; formalities OK; builds
clean".

The script built three copies, each in a fresh `/tmp` directory with four pdflatex passes:
- the original;
- the copy with R1–R3;
- the copy with R1–R3 and O1.

All three gave the same clean result:
- return code 0 on every pass and 0 errors;
- no log warning other than the `infwarerr` package banner;
- 0 overfull and 0 underfull boxes, no undefined references and no rerun request;
- no "??" in the extracted text, 45 pages, and the acknowledgment sentence exactly once in the PDF text.

Every new wording appears in the extracted PDF text. For R2 the rendered text reads "through Lemmas 6.1, 6.2, 6.4, 6.5 and 6.6".

### R1 (MINOR, credits for version 5, §1.4, line 205): the proof of Lemma 8.3 is the blind reconstruction's
The paragraph "Results added in version 5" says "the proofs of Lemmas 8.2, 8.3 and 8.5 and of Theorem 8.9 follow the write-up". For
Lemma 8.3 this is not so.
- **The paper's proof (lines 1151–1153)** is the blind reconstruction's proof of its R4(b) (`blind_reconstruction_E.md`, lines
  158–174), step for step:
  - "Let \(0<\delta<\frac\pi8\)", and \(r_0\) comes from upper semicontinuity (the blind's Lemma 1.1(b), here Lemma 8.1(a));
  - \(r\le\min(r_0,\delta)\), \(|\beta-\psi|<2\delta\), and the bound \(\rho_{\max}\tan2\delta\);
  - in (b), \(\beta\ge\psi_0\) from the blind's Lemma 1.3 (here Lemma 8.1(b)) and \(\beta<\psi_0+\delta\) from semicontinuity, so
    \(-r<\beta-\psi<\delta\) and the bound is \(\rho_{\max}\tan\delta\).

  The one change: Lemma 8.2(b) replaces the blind's exact formula (its Lemma 1.2) combined with its mean value inequality for right
  derivatives (its Lemma 1.4).
- **The write-up's proof** (`constructor_E.md`, Lemma G2 and its "Consequence", lines 135–158) has a different form:
  - the closed graph of the normal-cone map and compactness give \(\beta^{(2)}(r)\to0\);
  - the right-hand normal limits come from the general monotonicity of normals (Mon), for an arbitrary \(\beta_0=\max B(\psi_0)\);
  - the bound is \(\rho_{\max}\tan(\beta^{(2)}(r)+r)\), "whenever the argument of \(\tan\) is \(<\frac\pi2\)". This is the caveat that
    hostile F3 asked to reword. The adopted blind proof meets F3 automatically, because its angles stay below \(\frac\pi4\).

Both proofs rest on the same two facts, so nothing changes in the mathematics or in the markers: both passes checked the statement.
The paper is otherwise exact about which pass each proof comes from, however, and here it credits the wrong one.

Old:
```
We adopt from it this formula, Lemma~\ref{lem:mono}(b) with its proof, and its proof of Theorem~\ref{thm:n4ends}, which bounds the angle between a normal near the equatorial normal and its support point by Lemma~\ref{lem:n4est}(a); the proofs of Lemmas~\ref{lem:G1}, \ref{lem:G2} and~\ref{lem:n4est} and of Theorem~\ref{thm:n4interior} follow the write-up,
```
New:
```
We adopt from it this formula, Lemma~\ref{lem:mono}(b) with its proof, its proof of Lemma~\ref{lem:G2}, in which Lemma~\ref{lem:G1}(b) replaces a mean value inequality for one-sided derivatives, and its proof of Theorem~\ref{thm:n4ends}, which bounds the angle between a normal near the equatorial normal and its support point by Lemma~\ref{lem:n4est}(a); the proofs of Lemmas~\ref{lem:G1} and~\ref{lem:n4est} and of Theorem~\ref{thm:n4interior} follow the write-up,
```
The rest of the sentence, "with the fixes above and with Lemma 8.1(b) in place of the general monotonicity of normals.", stays as it
is and remains true for the three proofs it now covers.

### R2 (TRIVIAL, dependency list after the proof of Theorem H for \(n=4\), line 1274): add Lemma 6.5
The list says that the proof uses "Theorem 6.7 for \(k=1\), through Lemmas 6.1, 6.2, 6.4 and 6.6 and the facts (S1)–(S4)".
- The proof of Theorem 6.7 also uses Lemma 6.5 (`lem:intform`). Line 863 reads "By Lemma 6.5, \(F_k(1)=0\) and \(F_k\) does not vanish
  identically on \((0,1)\)".
- Nothing else in the list covers Lemma 6.5.
- The corresponding list for \(n\ge6\) (line 1088) names Lemma 6.5 separately.

Old:
```
Theorem~\ref{thm:crossings} for $k=1$, through Lemmas~\ref{lem:normals}, \ref{lem:crossing}, \ref{lem:quadrant} and~\ref{lem:rolle}
```
New:
```
Theorem~\ref{thm:crossings} for $k=1$, through Lemmas~\ref{lem:normals}, \ref{lem:crossing}, \ref{lem:quadrant}, \ref{lem:intform} and~\ref{lem:rolle}
```

### R3 (MINOR, credits for version 5, §1.4, line 205): no recorded rerun of the write-up's script by the hostile audit
The paragraph says that the hostile audit of the fifth pass "reran the script of the write-up". Its report does not say so:
- its header reads "Read: … `code_E/check_E.py` with its output";
- its verdict table says "Numerics A–D (`code_E/`) | accurate as labelled; confirmed by independent code (§3)";
- §3 describes only its own two scripts.

The earlier hostile audits did record reruns. Hostile D wrote "Rerunning `code_D/test_D1.py` (a copy, in `/tmp`) reproduced
`test_D1.txt` exactly", and hostile C wrote "every rerun reproduces the stored output". The version 3 and 4 paragraphs rely on those
statements. The rerun done for this paper is a separate matter: it is stated correctly at the end of the paragraph, and I confirmed
it (Item 6). The New text below is true whether or not the hostile audit also ran the script.

Old:
```
the side used by every ingredient of the proof of Theorem~\ref{thm:n4interior}, reran the script of the write-up, and tested
```
New:
```
the side used by every ingredient of the proof of Theorem~\ref{thm:n4interior}, checked the numerics of the write-up, and tested
```

## Optional suggestions (not required)

### O1 (credits for version 5, line 205): the write-up also states the exact formula of Lemma 8.2(a)
The paragraph says that the blind reconstruction "found the exact formula of Lemma 8.2(a)", and then "We adopt from it this formula".
- The write-up's Lemma G1(a) (`constructor_E.md`, lines 110–112) already states the formula as
  \(\rho'(\psi\pm)=-\rho(\psi)\max/\min_{\beta\in B(\psi)}\tan(\beta-\psi)\). Because \(\tan\) is increasing, this is
  \(-\rho\tan(\beta_\pm(\psi)-\psi)\).
- The hostile audit checked that form, and the write-up's numerics A test both one-sided formulas at 1188 vertices.
- The paper's proof of Lemma 8.2(a), through the gauge and Schneider's Theorem 1.7.2, is the write-up's.

What belongs to the blind reconstruction is the form with \(\beta_\pm(\psi)\), found from a statement that gave only the inequality.
The coordinator's verdict in `AUDIT.md` ("the blind's exact formula") credits it the same way, so this is optional. The addition below
keeps the sentence true and makes it complete. It was checked together with R1–R3.

Old:
```
and found the exact formula of Lemma~\ref{lem:G1}(a) for the one-sided derivatives.
```
New:
```
and found the exact formula of Lemma~\ref{lem:G1}(a) for the one-sided derivatives, which the write-up also states, through the maximum and the minimum of $\tan(\beta-\psi)$ over $B(\psi)$.
```

### Note on rounding in §9.10 (no change suggested)
- The blind reconstruction's polygon discrepancy 1.32e-19 is reported as "at most \(1.3\times10^{-19}\)".
- Its smooth-body maximum 2.53e-31 is reported as "at most \(2.6\times10^{-31}\)".

Both roundings are harmless.

## For the coordinator
- The three required fixes are edits to single phrases in the record. After them I see no remaining issue.
- O1 can be applied in the same edit as R1; the combination was built and is clean.
- The record supports removing † from Lemma 7.3, as explained in Item 3.

## Detailed review

### Item 1: §8, line by line (PASS)

**Setup (line 1100).** The normal-angle set at \(p(\psi)\) is \(B(\psi)=[\beta_-(\psi),\beta_+(\psi)]\).
- It is compact and nonempty, and \(|\beta-\psi|\le\arccos(r/R_0)<\frac\pi2\), because \(\langle v,p(\psi)\rangle=h_M(v)\ge r\) for
  every unit outer normal \(v\).
- Each unit outer normal is \(e(\beta)\) for exactly one \(\beta\in B(\psi)\).

**Lemma 8.1.**
- **(a)** Closedness follows from the continuity of \(h\) and \(\rho\). The consequence follows by contradiction, with bounded
  \(\beta_j\).
- **(b)** I re-derived it. Put \(u=\psi_0-\beta\) and \(v=\psi-\psi_0\). They have the same sign, and \(|u+v|=|\psi-\beta|<\frac\pi2\),
  so \(0<|u|,|v|<\frac\pi2\). There are two supporting-line inequalities:
  - \(\rho(\psi_0)\cos u\le h(\beta)=\rho(\psi)\cos(u+v)\), because \(p(\psi_0)\in M\);
  - \(\rho(\psi)\cos v\le h(\psi_0)=\rho(\psi_0)\), because \(\psi_0\in B(\psi_0)\).

  Together they give \(\cos u\cos v\le\cos(u+v)\), that is \(\sin u\sin v\le0\), which is impossible.
- **Support-point form.** It needs \(\gamma\in B(\sigma(\gamma))\). This holds because \(|\sigma(\gamma)-\gamma|=|\arctan(h'/h)|<\frac\pi2\)
  and because, when \(h\) is differentiable at \(\gamma\), the support point with normal \(e(\gamma)\) is
  \(he(\gamma)+h'e'(\gamma)=p(\sigma(\gamma))\) (proof of Lemma 7.3). The hypothesis \(|\sigma(\gamma)-\psi_0|<\frac\pi2\) is exactly
  what the first statement needs.

**Lemma 8.2(a).** I re-derived it.
- \(1/\rho(\psi)=\|e(\psi)\|=h_{M^\circ}(e(\psi))\). Schneider's Theorem 1.7.2, one-sided directional derivatives of a support function
  through the face, applies to the convex body \(M^\circ\), since \(0\in\operatorname{int}M\).
- **The face.** \(F(M^\circ,e(\psi))=\{y\in M^\circ:\langle y,p(\psi)\rangle=1\}=\{e(\beta)/h(\beta):\beta\in B(\psi)\}\). Both
  inclusions check: \(h_M(y)=1\), and \(y/|y|\) is an outer normal at \(p(\psi)\).
- **The derivative.** \(\langle e(\beta),e'(\psi)\rangle=\sin(\beta-\psi)\) and \(h(\beta)=\rho(\psi)\cos(\beta-\psi)\), so
  \(\langle e(\beta)/h(\beta),e'(\psi)\rangle=\tan(\beta-\psi)/\rho(\psi)\). The maximum is attained at \(\beta_+\) and the minimum at
  \(\beta_-\), because \(\tan\) is increasing on \((-\frac\pi2,\frac\pi2)\), which contains \(B(\psi)-\psi\).
- **One-sided limits.** \(|e(\psi+t)-e(\psi)-te'(\psi)|\le t^2/2\) and the gauge is Lipschitz, so these are the one-sided derivatives
  of \(1/\rho\); the left one is \(-\|\cdot\|'(e;-e')\). Finally \(\rho'=-\rho^2(1/\rho)'\).
- **Sign check.** On the line \(x=1\), with \(\beta=\frac\pi2\) and \(\rho=1/\sin\psi\), the formula gives
  \(-\rho\tan(\frac\pi2-\psi)=-\cos\psi/\sin^2\psi\). This is correct, and \(e'=\frac{\dd}{\dd\gamma}e\) in the paper's convention.

**Lemma 8.2(b).** At interior points where \(\rho\) is differentiable, \(|\rho'|=\rho|\tan(\beta-\psi)|\le\rho_{\max}\tan\theta\). The
function \(\rho\) is Lipschitz (Lemma 7.3), hence absolutely continuous, so the bound integrates.

**Lemma 8.3.** Here \(\delta<\frac\pi8\) and \(r\le\min(r_0,\delta)\).
- In (a), \(|\beta-\psi|<2\delta<\frac\pi4\); in (b), \(-r<\beta-\psi<\delta\).
- Lemma 8.2(b) applies with \(\theta=2\delta\), resp. \(\delta\). Its hypothesis is quantified over interior points, which are exactly
  the points controlled. In (b), Lemma 8.1(b) is used with \(|\psi-\psi_0|<r<\frac\pi2\).
- The remark that the one-sided condition cannot be dropped follows from Lemma 8.2(a).

**§8.2: the equation (8.4) and the equator.**
- Lemma 3.8 gives \(HG=s\) after \(R=Z=1\). Hence \(s\eta(s)=\int_0^s(g-1)\) and \(\eta+s\eta'=g-1\), with \(\eta\in C^1(0,1]\) because
  \(G\in C^1[0,1]\), and \(\eta(1)=0\) because \(H(1)=1\).
- (7.8) for \(n=4\) has the constant \(3\rho_{\max}^2\).
- \(B(\frac\pi2)=\{\frac\pi2\}\): symmetry in the \(x\)-axis makes \(B(\frac\pi2)\) symmetric about \(\frac\pi2\). If it contained
  \([\frac\pi2-\nu_0,\frac\pi2]\), then \(h(\alpha)=\sin\alpha\) there, which is the equatorial ridge that the proof of Lemma 3.8
  excludes. This matches the blind's (E5) and the write-up's (V2).

**Lemma 8.5.**
- **(a)** Here \(s=\cos y\ge1/\sqrt2\) and \(s\eta(s)=-\int_s^1(g-1)\). The range \(z\in[s,1]\) corresponds to
  \(\frac\pi2-\gamma'\in[0,y]\). Also \(1-\cos y\le y^2/2\) and \(g(\cos y)=\rho(y)^3\), and (7.7) with \(\cos(\frac\pi2-y)\le y\) gives
  both bounds.
- **(b)** Here \(s=\sin\gamma\ge2\gamma/\pi\), \(|\eta|\le3\rho_{\max}^2q\) and \(|\eta'|\le6\rho_{\max}^2q/s\).
- **(c)** Since \(\eta(\sin c)=0\), the integral is based at \(\sin c\).
  - The substitution \(z=\sin(c\pm y')\) is monotone, with \(|\dd z|\le\dd y'\), and pairs \(c\pm y'\) with \(c'\mp y'\).
  - In all four cases \(s\ge s_0=\min(\sin(a-x_0),\sin(b-x_0))>0\), because \(c\pm y\in[c-x_0,c+x_0]\subset(0,\frac\pi2)\). The
    window condition is symmetric in \(a\) and \(b\).
  - So one constant, depending only on \(K\) and \(s_0\), serves both base points. This is F1, and Step 5 of Theorem 8.9 fixes this
    constant before it chooses \(x\).

**Theorem 8.6 (the ends).**
- **(i)** Lemma 8.5(a) applies for \(y\le\varepsilon\le\frac\pi4\).
- **(ii)** \(|\sigma(\gamma_1)-\gamma_1|\le|h'|/h\le Cy\,m(y)/h_{\min}\le c_0y\). Here \(c_0\) is independent of \(y\) because
  \(|\varphi|\le\rho_{\max}+1\). The comparison arc lies in \([\frac\pi2-(1+c_0)y,\frac\pi2+(1+c_0)y]\); it may cross \(\frac\pi2\),
  and \(\rho\) is defined on \(\mathbb R\). Lemma 7.3 is used in the form \(0\le h-\rho\le\mathrm{Lip}(\rho;\text{arc})\,|\sigma-\gamma|\).
- **(iii)** The right-hand side of (ii) is nondecreasing in \(y\), and \(\varphi(\frac\pi2)=0\), so
  \(q(\gamma)\le C\gamma(\gamma+\Lambda_e((1+c_0)\gamma))m(\gamma)\). Then Lemma 8.5(b) applies.
- **(iv)** This is Lemma 7.3 with the global constant \(\Lambda\), using \(\gamma\le1\).
- **The loop.** \(m(\varepsilon)\le C_*(\varepsilon+\Lambda_e((1+c_0)\varepsilon))m(\varepsilon)\), with \(C_*\) independent of
  \(\varepsilon\). Lemma 8.3(a) at \(\psi_0=\frac\pi2\) gives \(\Lambda_e(r)\to0\); it needs \(B(\frac\pi2)=\{\frac\pi2\}\), which also
  gives \(\psi_0\in B(\psi_0)\).
- **Every factor of the loop.**
  - In (ii), the factor \(y\) from (i) multiplies \(y\) or \(\Lambda_e\).
  - In (iii), the factor \(1/\gamma\) lost on \(\chi'\) is paid for by the \(y\) of (ii).
  - (iv) needs no gain.
- **The close.** \(m(\varepsilon)=0\). Then (iii) gives \(\varphi=0\) on \([\frac\pi2-\varepsilon,\frac\pi2]\) and \(\chi=0\) on
  \((0,\varepsilon]\), (i) gives \(\chi=0\) on \([\frac\pi2-\varepsilon,\frac\pi2)\), and \(\chi(0)=\chi(\frac\pi2)=0\).
- **Regularity and the pole.** Only \(h\in C^1\) at interior angles is used. The proof uses nothing at the pole, as Remark 8.7(2) says.

**Remark 8.8 (†).** Symmetry in the \(y\)-axis makes \(B(0)\) symmetric about \(0\).
- Suppose \(B(0)\supseteq[-\alpha_0,\alpha_0]\). Then \(h=\cos\alpha\), so \(\eta=(1-s^2)^{-1/2}-1\) and
  \((s\eta)'=(1-s^2)^{-3/2}-1\).
- Hence \(\rho(\psi)=1/\sin\psi\) near \(\frac\pi2\), so \(\partial M\) contains a vertical segment. Then \(h\) is not differentiable at
  \(\frac\pi2\), which contradicts Lemma 3.8.
- I checked the computation. The sentence that needed \(h'(0+)=0\) (F2) has been dropped.

**Theorem 8.9 (interior points).**
- **Step 1.**
  - \(\Phi(t)=\sqrt t\,\eta(\sqrt t)=\int_0^{\sqrt t}(g-1)\in C^1(0,1]\), with \(\Phi'=(g(\sqrt t)-1)/(2\sqrt t)\).
  - The sign of \(\Phi(t)\) is that of \(-\chi(\arcsin\sqrt t)\), and the sign of \(\Phi'(t)\) is that of
    \(\varphi(\arccos\sqrt t)\).
  - The mean value theorem gives at least \(m-1\) sign changes of \(\Phi'\) in \((w_0,w_m)\).
  - By (S3), stated for every monotone bijection, the increasing homeomorphism keeps "from the right". The decreasing one turns it
    into "from the left" at \(\arccos(\sin a)=b\).
  - Lemma 7.1 is used in its one-sided form on \((b-r,b)\).
  - The reduction to accumulation from the right is correct.
- **Step 2.** Rolle's theorem and \(h\in C^1\) give \(\chi(a)=\chi'(a)=0\) and the same at \(b\). So \(p(a)=e(a)\) and \(a\in B(a)\).
- **Step 3.** If \(\beta_+(a)>a\), then \(h(\gamma)=\cos(\gamma-a)<1\) on \((a,\beta_+(a)]\), which is a contradiction. The same holds at
  \(b\).
- **Step 4.**
  - Lemma 8.3(b) is used within its hypotheses: \(a\in B(a)\) and \(\beta_+(a)=a\); \(b\in B(b)\) and \(\beta_-(b)=b\).
  - \(\delta(x)\) is nondecreasing and tends to 0.
  - The condition \(x_0+\delta(x_0)<\frac\pi2\) gives \(|\sigma(\gamma)-a|<\frac\pi2\). Then Lemma 8.1(b) gives \(\sigma(\gamma)\ge a\),
    so the comparison arc lies on the side of accumulation, inside the window of \(\ell(x+\delta(x))\). The same holds at \(b\).
- **Step 5.**
  - Lemma 8.5(c), with \((c,c')=(a,b)\) and the upper signs and with \((b,a)\) and the lower signs, gives exactly the four displayed
    inequalities.
  - \(\kappa\le\frac14\) is possible because \(C\) does not depend on \(x\).
  - Adding the two bounds gives \((1-\kappa)(|v_1|+|v_2|)\le(1+\kappa)(|u_1|+|u_2|)\), and \((1+\kappa)/(1-\kappa)\le\frac53\).
  - \(W\le\frac53C\int_0^yW\), and Gronwall's inequality gives \(W=0\), a contradiction.
- **The last paragraph.** \(S^-\) is subadditive up to \(+2\), and the one-sided counts are monotone in \(r\).

**Proof of Theorem H for \(n=4\) (line 1270).**
- \(T=\mathrm{diag}(R^{-1},R^{-1},R^{-1},Z^{-1})\) and the \(GL(4)\)-invariance reduce the proof to \(R=Z=1\).
- Theorem 8.6 gives \(0,\frac\pi2\notin\Sigma\), and Theorem 8.9 gives \(\Sigma\cap(0,\frac\pi2)=\emptyset\).
- Corollary 7.6(a) then gives \(S^-_{(0,\pi/2)}(h-1)<\infty\), which is the hypothesis of Theorem 6.7 with \(k=1\). Theorem 6.7 gives
  \(K=B^4\).
- No regularity is assumed anywhere. The statement of Theorem H ("Let \(n\ge4\) be even … Then \(K=E_{R,Z}\)", no parts and no †) is
  proved for \(n=4\) here and for \(n\ge6\) in §7.

**Corollary 8.11.**
- (a) is a special case of Theorem H.
- (b) follows from Theorem 8.9 together with Corollary 7.6(a). It also follows from \(\rho=1\).
- The statements match version 4's Lemma F (smooth meridians with contact of infinite order with \(\partial E_{R,Z}\) at the pole and
  the equator) and Lemma N\(_4\) (\(R=Z=1\), no interior accumulation of the sign changes of \(\rho-1\)).

**Credits for version 5 against the record.** I checked every other claim of the paragraph "Results added in version 5" against the
reports:
- the hostile verdict (no fatal, serious or moderate error; Theorem E1 valid with one fix);
- the factor table (hostile §2.2) and the side table (hostile §2.3);
- the content of F1–F4 and where each went in the paper;
- what the blind had seen;
- "using only \(h\in C^1\)";
- the adoption of Lemma 8.1(b) and of the proof of Theorem 8.6 from the blind;
- that the proofs of Lemmas 8.2 and 8.5 and of Theorem 8.9 follow the write-up.

All of these are right. The exceptions are R1 and R3, with O1 as an optional addition. The novelty paragraph matches hostile §5.

### Item 2: removed version 4 items (PASS)
- **No dangling references.** `prop:n4` no longer occurs. "Proposition 7.15" and "Theorem H(b)" occur only as plain historical text,
  at lines 201 and 1289 (Remark 8.12), and the build has no undefined references.
- **Remark 8.12.** It describes version 4's Proposition 7.15 and Theorem H(b) correctly, including the hypothesis "\(C^2\) near \(a\)
  and near \(\frac\pi2-a\)" from revision 1.
- **Open problems (§10).** Lemmas F and N\(_4\) are no longer posed: "Both now hold (Corollary 8.11)". The version 4 paragraphs on
  Lemma F and on accumulating crossings in \(\mathbb R^4\), with their two †, are gone.
- **"The problem" (§10).** It now says that the problem is settled for bodies of revolution in every even \(n\ge4\), and open for bodies
  that are not of revolution, for \(\mathbb R^3\), and for odd \(n\ge5\) beyond Radon meridians.
- **Rigidity remark.** The claim in Remark 5.15 that the zonal kernel for \(n=4\) is \(c_0+c_1t^2\) is supported by \((n-1)\lambda_2=-1\)
  in the proof of Proposition D (line 483).

### Item 3: markers (PASS)
- **The † changes from version 4 to version 5.** The macro occurs 29 times in version 4 and 23 times in version 5. The † was removed
  from:
  - Theorem H(b) and both parts of Proposition 7.15;
  - the two open-problem paragraphs on \(\mathbb R^4\);
  - Lemma 7.3.

  The only † added to a statement is the one on Remark 8.8 (line 1218). The other changes are mentions of † in running text.
- **Lemma 7.3.** Removing its † is justified by the record:
  - It was † in version 4 because only the blind reconstruction D, which wrote it, had checked it.
  - In the fifth pass the write-up repeated its proof (`constructor_E.md`, line 102: "blind D Lemma L, paper `lem:sameangle` (one
    pass); proof repeated"), including the global constant \(\Lambda=R_0^2/r_0\) of its last sentence (line 60).
  - The hostile audit E judged "Lemma L (same-angle comparison) VALID" (§1.1).
  - The blind reconstruction E re-proved the inequality (its Lemma 1.5). It had read version 4's §7, so its proof is not independent of
    the paper's.
  - The coordinator's verdict lists "Lemma L (one pass before, re-proved)".

  So the lemma has now been checked by a blind reconstruction and by a hostile audit, which is the paper's criterion. The paper's
  wording, "rechecked by the hostile audit of the fifth pass and reproved by its blind reconstruction", is accurate.
- **The other †s.** Lemmas 7.9–7.11 and the converse in Corollary 7.6(c) keep their †, correctly. Lemma 8.5(a),(b) are the cases
  \(k=1\) of Lemmas 7.10(b) and 7.11, proved directly and checked by both fifth-pass reports, so they need no †.

### Item 4: title and claims (PASS)
- **The title.** "The fifth Busemann-Petty problem: faces of solutions, and a positive answer for bodies of revolution in even
  dimensions". This is Theorem A plus Theorem H for every even \(n\ge4\); (BP5) is posed for \(n\ge3\). The PDF title metadata is the
  same.
- **Abstract, introduction and §10.** They limit the claim correctly: open for odd \(n\), for \(\mathbb R^3\) and for bodies that are
  not of revolution.
- **Novelty.** The novelty statement rests on the hostile literature search (F4), and calls Lemmas 8.1–8.3 classical. Nothing is
  overstated.

### Item 5: build and formalities (PASS)
- **Build.** Four pdflatex passes in a fresh `/tmp` directory gave:
  - return code 0 and 0 errors;
  - no log warning except the `infwarerr` banner;
  - 0 overfull and 0 underfull boxes, no undefined references and no rerun request;
  - no "??" in the `pdftotext` output, and 45 pages.

  The same holds for both patched copies.
- **Rebuilt PDF.** Its text is identical to the stored `main.pdf`; only the creation date differs.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is at line 45, and `pdfauthor={Curated by Paata Ivanisvili}`
  at line 6. pdfinfo shows the author "Curated by Paata Ivanisvili".
- **Acknowledgment.** The acknowledgment sentence occurs exactly once in `main.tex` (line 1390) and once in the PDF text. The two names
  in it occur nowhere else.
- **Nothing else.** There are no e-mail addresses, no `\thanks`, `\address` or affiliation macros, and no URL, `\url` or `\href`. The
  bibliography has only DOIs and arXiv identifiers, and it is unchanged since version 4.

### Item 6: numbers of §9.10 and reruns
I checked every number in §9.10 against the stored outputs in `code/`:
- `check_E.txt`:
  - 200 polygons with 5 to 11 edges;
  - errors \(2.17\cdot10^{-9}\) and \(1.15\cdot10^{-6}\) at 1188 vertices;
  - the log-slopes 0.20, 0.49, 0.74 and 1.00, the disc and the rhombus;
  - the step (ii) ratio 0.837 for \(p\in\{1.2,1.5,1.8,2.5,4\}\);
  - the chord-cut disc: 0.202710 and 0.203.
- `polygons_G1_mon_L.txt` (the hostile audit's): 902 vertex directions and \(1.83\cdot10^{-6}\); 94,704 pairs; 60,000 tests; 6000
  tests, with largest ratio 0.9997.
- `ell_e_examples.txt` (the hostile audit's):
  - slopes 0.10, 0.30 and 0.59, with \(r\) down to \(10^{-8}\);
  - \(\Lambda_e\log(1/r)\) between 1.05 and 1.16;
  - \(3.13\cdot10^{-2}\to3.73\cdot10^{-9}\);
  - ratios 0.541–0.927.
- `r4_checks_seed5.txt` and `r4_checks_seed6.txt` (the blind reconstruction's, at 50 digits):
  - 10,000 and 10,112 one-sided derivatives of 300 polygons;
  - 240 derivatives of 40 smooth bodies;
  - 561,996 and 588,738 checks, then 2830 and 2870 checks with ratio 0.998;
  - \(2.67\cdot10^{-51}\).

I reran all five scripts from copies in `/tmp` (`code_audit1_v5/rerun_fifth_pass.sh`, output `rerun_fifth_pass.txt`). Every output is
identical to the stored one, apart from the timing lines appended to the stored `r4_checks` outputs.

## Files written (all in `paper/busemann-petty-5/`)
- `AUDIT_paper_1_v5.md`: this report.
- `code_audit1_v5/check_fixes.py` and `check_fixes.txt`: the uniqueness of every Old string, the formalities, and three clean
  four-pass builds (original, required fixes, required and optional fixes).
- `code_audit1_v5/rerun_fifth_pass.sh` and `rerun_fifth_pass.txt`: the rerun of the five fifth-pass scripts cited in §9.10, compared
  with the stored outputs.

## Confirmation of revision 1

Result: **PASS.** Revision 1 is confirmed.

Checked on 2026-12-10 against commit `d668d8d3`:
- `main.tex`: md5 `2b7a62ef2be6506523cec196be4fc349`. The working tree matches the commit.
- Working-tree `main.pdf`: md5 `5e6820a74f7eb5ae6940fd307481d693`, 45 pages.

**(a) My fixes are in place.** R1, R2 and R3 were applied exactly. Each New string occurs once in `main.tex` and each Old string no
longer occurs. This was checked against the pairs in `code_audit1_v5/check_fixes.py`. The optional O1 was not applied; it was optional.

**(b) The other changes are correct against the scripts and the stored outputs.**
- **§9.10, first test.** "200 random convex polygons, each the intersection of 5 to 11 random half-planes": `check_E.py` intersects
  `rng.integers(5, 12)` half-planes in each of 200 trials. Its differences at random directions are central quotients, and those at
  the 1188 vertex directions are one-sided. `check_E.txt` gives \(2.17\cdot10^{-9}\) and \(1.15\cdot10^{-6}\), so the values
  \(2.2\times10^{-9}\) and \(1.2\times10^{-6}\) are right.
- **§9.10, blind reconstruction's polygons.** "283 and 287 random polygons": `r4_checks.py` makes 300 attempts and skips the rejected
  polygons. An instrumented import of a copy (in `/tmp`) counted 283 accepted polygons for seed 5 and 287 for seed 6. The same runs
  reproduce the stored derivative counts 10000 and 10112 and the errors \(1.32\cdot10^{-19}\) and \(4.19\cdot10^{-20}\), so they
  follow the stored random path. The bounds \(1.32\times10^{-19}\), \(4.19\times10^{-20}\) and \(2.53\times10^{-31}\) are the
  stored maxima; the last is the larger of 2.1e-31 and 2.53e-31.
- **§9.10, step (ii) ratios.** "showed no violation; the largest ratio of the two sides was 0.93": both scripts report 0 violations.
  The overall maximum is 0.927, from \(p=1.1\) in `ell_e_examples.txt`; `check_E.txt` gives a single maximum, 0.837, over
  \(p\in\{1.2,1.5,1.8,2.5,4\}\). The former range "between 0.54 and 0.93" could not be checked per body for those five values, so the
  new wording is the accurate one.
- **§11.** "for these four scripts the output is the printed output": `check_E.py`, `polygons_G1_mon_L.py`, `ell_e_examples.py` and
  `r4_checks.py` are four scripts, and none of them writes a file. "Three" was wrong.

**(c) Nothing else changed.** `git diff 7bdacedb d668d8d3 -- main.tex` changes 5 lines, numbers 205, 1274, 1331, 1333 and 1386, and
the word diff contains exactly the 7 replacements listed in `STATUS.md`.

**(d) Build.** Four pdflatex passes in a fresh `/tmp` directory gave:
- return code 0 on every pass and 0 errors;
- no log warning except the `infwarerr` banner;
- 0 overfull and 0 underfull boxes, no undefined references and no rerun request;
- no "??" and 45 pages.

The title and the author "Curated by Paata Ivanisvili" appear in the PDF metadata. The extracted text is identical to that of the
working-tree `main.pdf`.
