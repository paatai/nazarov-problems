# Paper audit 1, version 4 — Paper 95 (`paper/busemann-petty-5/`, N112)

Auditor: paper auditor 1 (version 4), 2026-12-10. I did not open `AUDIT_paper_2_v4.md` or any file in `code_audit2_v4/`; the
folder's file names appeared once in a directory listing. No git write command was run. Files written: this report and
`code_audit1_v4/` (listed at the end). Scratch work is in `/tmp` only. Following the owner directive, no constant was chased; I only
checked that every constant exists and does not depend on the variable that is absorbed.

## Files audited
- `main.tex`: md5 `e6e9db53a299e2647c5aa483623dec59` (commit `db560640`), 215,395 bytes, 1292 lines. This matches the task and `STATUS.md`.
- `main.pdf` (working tree): md5 `6301dab084953912c80ff21d0a3fcf83`, 669,028 bytes, 39 pages. This matches. The file is uncommitted
  on purpose: commit `db560640` says "PDF held back until both audits pass"; HEAD still has the version 3 PDF (`f0753e04…`).
- Sources in `targets/busemann-petty-5-8/`: the md5s of `constructor_D.md`, `audit_hostile_D.md`, `blind_statements_D.md`,
  `blind_reconstruction_D.md`, `AUDIT.md` and `NOTE.md` all match the table in `STATUS.md` (lines 25–30).
- Version 3 source, for comparison: taken read-only from git history into `/tmp/bp5_v3.tex`.

## Verdict: PASS WITH FIXES

I re-derived every proof of §7 line by line and found no mathematical error:
- Lemmas 7.1 and 7.3, Proposition 7.4, Corollary 7.6 (with the converse in (c)), (7.7) and (7.8);
- Lemmas 7.9–7.11, Theorems 7.12 and 7.13;
- the proof of Theorem H(a) and its dependency list;
- Proposition 7.15 and the proof of Theorem H(b).

Quantifiers, window bookkeeping and the order in which constants are fixed are right. Every cited result is used within its
hypotheses. The hypothesis \(n\ge6\) (that is, \(k\ge2\)) enters exactly at the two absorptions, \(C_*x^{2k-2}<1\) in Theorem 7.12 and
\(C_*\eps^{2k-2}<1\) in Theorem 7.13, and nowhere else. Theorem H(a) is proved as stated, with no regularity assumption. The title is
accurate. The markers are right, the build is clean, and the formalities are met.

There are seven required fixes, all MINOR or TRIVIAL. None touches a proof:
- Remark 7.14 says the write-up uses resolvents at the *equatorial* normal; it uses them at the *polar* normal (R1). Its window
  quantity \(F(\nu)\) is defined on one window, where the write-up takes both mirror windows (R2).
- The abstract and §9 state the mirror symmetry of the accumulation points without the normalization \(R=Z=1\), under which alone it
  holds (R3, R6).
- The abstract and the introduction state Proposition 7.15(a) with half of its hypothesis: \(C^2\) near \(a\), where the proposition
  needs \(C^2\) near \(a\) and near \(\frac\pi2-a\) (R4, R5).
- §8.9 says 300 polygons with 20 arcs each, but reports 5980 arcs; the script used 299 polygons, and its point counts are 6 to 59 (R7).

## Required fixes (graded)

Each Old string occurs exactly once in `main.tex`, and still exactly once after the earlier fixes have been applied. This was checked
by `code_audit1_v4/check_fixes.py` (output `check_fixes.txt`: "RESULT: uniqueness OK; builds clean"). The script built three copies in
fresh `/tmp` directories with four pdflatex passes each: the original, the copy with R1–R7, and the copy with R1–R7 and O1–O2. All three
gave return code 0 on every pass, 0 errors, and no log warning other than the `infwarerr` package banner. All three had 0 overfull and
0 underfull boxes, no undefined references, no rerun request, no "??" in the extracted text, and 39 pages. Every new wording appears in
the extracted PDF text.

### R1 (MINOR, factual error, Remark 7.14): the resolvents are used at the polar normal
In the write-up (`constructor_D.md`, §3), the resolvents \((x\partial_x+c_j)^{-1}\) and the partial fractions of \(z^i/P_k(z)\) appear
in step (S1), "Fuchsian end". That step inverts (E1), \(W_p=P_k(0)P_k(x\partial_x)^{-1}G_e\), where \(W_p\) is "support side at the
polar normal". The equatorial normal is step (S3), "Regular end", where the Euler operator is a regular differential operator and no
resolvent is used. This also matches the mathematics: \(\delta=t\frac{d}{dt}\) is singular only at \(t=0\), the polar normal. After
the fix, item (v) of the remark ("At the polar normal …") stays consistent.

Old:
```
At the equatorial normal it inverts the Euler form through the resolvents
```
New:
```
At the polar normal it inverts the Euler form through the resolvents
```

### R2 (MINOR, Remark 7.14): \(F(\nu)\) is taken over both mirror windows
The write-up defines \(F_c(\nu)=\sup_{|\alpha-c|\le\nu}|\eta^{(k)}(\alpha)|\) for \(c=a,b\), with \(\eta=h-1\), \(b=\frac\pi2-a\) and
\(F=\max(F_a,F_b)\) (`constructor_D.md`, line 69). The recursion \(F(\mu)\le C\nu^kF(\nu)\) is false for the one-window quantity,
because each step passes through the mirror window.

Old:
```
if $F(\nu)$ is the supremum of $|h^{(k)}|$ on the window of radius $\nu$ about $a$,
```
New:
```
if $F(\nu)$ is the supremum of $|h^{(k)}|$ on the windows of radius $\nu$ about $a$ and about $\frac\pi2-a$,
```

### R3 (MINOR, abstract): the mirror symmetry holds after the normalization
For \(R\ne Z\), the accumulation points of the crossings of \(K\) with \(E_{R,Z}\) are not symmetric about the bisector
\(\gamma=\frac\pi4\) in the original angle. Corollary 7.6(b) is a statement about \(TK\) with \(R=Z=1\). The normalized normal angle
\(\hat\gamma\) corresponds to the original normal angle \(\tau(\hat\gamma)\), where \(\tan\tau(\hat\gamma)=\frac ZR\tan\hat\gamma\).
So the original partner \(a'\) of \(a\) satisfies \(\tan a\,\tan a'=(Z/R)^2\), and \(a'=\frac\pi2-a\) only if \(R=Z\). Order-\(k\)
agreement itself is invariant under \(T\), since \(\hat h=\lambda\cdot(h\circ\tau)\) for both bodies. So the only change needed is to
name the normalization.

Old:
```
With the even-dimensional form of the equation they show that at an accumulation point of crossings inside the quadrant the support function agrees with that of the ellipsoid to order $k$, both there and at the mirror image in the bisector of the quadrant,
```
New:
```
With the even-dimensional form of the equation, after a linear map that takes the ellipsoid to the ball, they show that at an accumulation point of crossings inside the quadrant the support function agrees with that of the ball to order $k$, both there and at the mirror image in the bisector of the quadrant,
```

### R4 (MINOR, abstract, says more than is proved): the case \(n=4\)
Proposition 7.15(a) needs \(h\in C^2\) near \(a\) **and** near \(\frac\pi2-a\). Its proof runs the reflected loop through both
windows: it uses \(h''(b)=0\), the \(C^1\) radial function near \(b\), and \(\ell(x)\to0\) on both windows. "Interior accumulation
points near which the support function is \(C^2\)" claims more than this. \(C^2\) inside the quadrant is invariant under \(T\), because
\(\tau\) maps the open quadrant onto itself analytically, and it is what Theorem H(b) assumes.

Old:
```
In $\R^4$ the same argument excludes interior accumulation points near which the support function is twice continuously differentiable.
```
New:
```
In $\R^4$ the same argument excludes interior accumulation points if the support function is twice continuously differentiable inside the quadrant.
```

### R5 (MINOR, introduction after Theorem H, says more than is proved): same issue as R4
This paragraph works with the normalization \(R=Z=1\) ("The proof … normalizes \(R=Z=1\)"), so the mirror point can be named.

Old:
```
there it excludes interior accumulation points near which $h$ is twice continuously differentiable (Proposition~\ref{prop:n4}(a))
```
New:
```
there it excludes an interior accumulation point $a$ if $h$ is twice continuously differentiable near $a$ and near $\frac\pi2-a$ (Proposition~\ref{prop:n4}(a))
```

### R6 (MINOR, §9 "The problem"): mirror images after the normalization
The sentence speaks of "the crossings of a counterexample with \(E_{R,Z}\)", in the original coordinates. "Near whose mirror images" is
right only after \(R=Z=1\), for the same reason as R3. The preceding paragraph "Accumulating crossings in \(\R^4\)" is already
normalized.

Old:
```
or at points near which, or near whose mirror images, $h$ is not twice continuously differentiable;
```
New:
```
or, after the normalization $R=Z=1$, at points near which, or near whose mirror images, $h$ is not twice continuously differentiable;
```

### R7 (TRIVIAL, §8.9): the polygon count
The text gives 300 polygons with 20 arcs each, which makes 6000 arcs, but reports 5980. In `code/test_D1.py`, `body(int(rng.integers(6, 60)), …)`
takes 6 to 59 random points. The hull may have fewer vertices than that. The function returns `None`, and the sample is skipped, when the
hull does not contain the origin in its interior (`np.min(c) <= 0`). Since 5980 = 299 × 20, exactly one sample was skipped.

Old:
```
For $300$ random convex polygons with $6$ to $60$ vertices near the unit circle and $20$ random arcs each,
```
New:
```
For $299$ random convex polygons near the unit circle (convex hulls of $6$ to $59$ random points; one further sample, whose hull did not contain the origin in its interior, was discarded) and $20$ random arcs each,
```

## Optional suggestions (not required)

O1 and O2 are given as Old/New pairs: each Old was checked to occur once, and the build with them applied is clean.

- **O1 (§8.9).** "Exact at \(2\times10^5\) directions": the grid values come from closed forms but are computed in double precision,
  and signs are read with a tolerance of \(10^{-12}\). (The exact rational test is the next sentence.)
  Old: `with $h$ and $\rho$ exact at $2\times10^5$ equally spaced directions,`
  New: `with $h$ and $\rho$ computed from closed forms in double precision at $2\times10^5$ equally spaced directions,`
- **O2 (Remark 7.2(2)).** The remark attributes to the write-up an argument that mixes two proofs. The write-up proves
  \(h_M(x/|x|)=|x|\) through the tangent cone (`constructor_D.md`, D1(ii), lines 42–47). The disc argument is the hostile audit's
  "shorter proof, optional" (`audit_hostile_D.md`, line 121).
  Old: `near such a point $M$ contains the part of the disc of radius $|x|$ about $0$, so that $h_M(x/|x|)=|x|<1$.`
  New: `then $h_M(x/|x|)=|x|<1$, which the write-up shows through the tangent cone of $M$ at $x$, and the hostile audit, more briefly, by noting that near $x$ the body $M$ contains the part of the disc of radius $|x|$ about $0$.`
- **O3 (Proposition 7.15(a), notation).** The support point is called \(x(\gamma)\), and \(x'(\gamma)\), in the same sentence as the
  window size \(x_0\). In the rest of the proof \(x\) is the window length. Lemma 7.3 calls the support point \(x_\gamma\). A different
  letter, e.g. \(p(\gamma)\), would avoid the clash.
- **O4 (overloaded symbols).** \(\Psi\) is the volume product \(\Psi(K)\) in §1 and §8 and the kernel of Lemma 7.9. \(\Phi\) and
  \(\phi\) in Lemma 6.6 (line 851) are not the \(\Phi\) of (7.5) and \(\varphi=\rho-1\) of §7. In Lemma 7.1, \(\phi_i\) are angles.
  No statement is ambiguous in context.
- **O5 (Theorem 7.12, first paragraph).** The step "the derivatives of \(\Phi\) of order at most \(k\) vanish" can name the reason in
  a few words: \(y\mapsto 1/(1+y)-1\) is smooth and vanishes at \(0\), so \(\eta(\sqrt t)\) vanishes to order \(k\) with \(h-1\).
- **O6 (Lemma 7.10(a)).** It would help to say in the statement that \(C\) depends on \(K\), \(c\) and \(x_0\) only, and not on \(x\)
  or on the choice of \(J\). The convention at the start of §7.3 covers this, and Theorem 7.12 uses it.

## For the coordinator
- All seven fixes are wording only. After they are applied, the proofs and statements of §7 need no further pass.
- The PDF to commit should be rebuilt from the fixed source. The working-tree `main.pdf` matches the audited md5 but would then be
  stale.
- Remark 7.14 describes the route that the hostile audit checked. After R1 and R2 it agrees with `constructor_D.md` and with
  findings F2–F6 of `audit_hostile_D.md`.
- No constant needs to be computed anywhere in §7 (owner directive). The false constant \(2(n-1)\) is never used: it appears only at
  lines 207, 1095 and 1164, each time as the false bound or its violation.

## Detailed review

### Item 1: §7, line by line (PASS)

**Lemma 7.1 (same-arc crossing lemma).**
- *Lifting step.* The replaced point \(\theta_i-2\pi j\) lies in \((\theta_{i-1},\theta_i]\subset U\), since \(U\) is an interval. It
  carries the sign \(\eps_i\), which differs from the sign at \(\theta_{i-1}+2\pi\), so consecutive gaps are \(<2\pi\).
- *Witnesses.* For \(\eps_i=1\) the point \(x_i\in F(M,u(\theta_i))\) lies in \(F(L,u(\theta_i))\), because
  \(h_L=\max(h_M,1)=h_M\) there, and \(|x_i|\ge h_M>1\). For \(\eps_i=-1\), \(x_i=u(\theta_i)\in F(L,u(\theta_i))\), because \(h_L=1\)
  there, and \(\rho_M(u)\le h_M(u)<1\).
- *Monotonicity.* Lemma 6.1 applies to \(L\), with \(0\in\operatorname{int}L\) and consecutive angles \(<2\pi\) apart. The inequality
  is strict because the two directions carry different signs.
- *Counting.* Interior witnesses with \(\eps_i=1\) are squeezed between \(\theta_{i\pm1}\in U\). Removing at most the two extreme
  witnesses leaves at least \(m-1\) consecutive indices, hence at least \(m-2\) sign changes; the case \(S^-=\infty\) is included.
  Polarity gives the reverse inequality.
- *Sharpness.* The square example of Remark 7.2(1) is right: exact signs are in `code_audit1_v4/check_math.txt`. On \(\bar U\),
  \(h-1\ge0.1257\). \(\rho-1\) has signs \(-,+,-\), with breaks at \(\arccos0.9\approx0.4510\) and \(\arcsin0.9\approx1.1198\), both in
  \(U\). The polar square has the counts \(2\) and \(0\). So the constant \(2\) is attained with both signs.

**Lemma 7.3 (same-angle comparison).**
- By [Sch14, Thm 1.7.2], the one-sided derivatives of \(h\) are the max and min of \(\langle x,e'(\gamma)\rangle\) over \(F\).
  Equality forces \(F=\{x_\gamma\}\) with \(x_\gamma=he+h'e'\).
- \(x_\gamma=|x_\gamma|e(\sigma)\) and \(e(\gamma+\beta)=\cos\beta\,e+\sin\beta\,e'\) were checked symbolically. Then
  \(\rho(\sigma)=|x_\gamma|\ge h(\gamma)\) and \(|\arctan v|\le|v|\).
- The Lipschitz constant \(R_0^2/r\) follows from the subadditive gauge with \(g_M\le|\cdot|/r\).
- Only differentiability of \(h\) at \(\gamma\) is used. It holds wherever the lemma is applied, since \(h\in C^k(0,\frac\pi2]\) with
  \(k\ge1\) by Proposition 5.4.

**Proposition 7.4.**
- (a): the Rolle chain needs \(h\in C^k\), which Proposition 5.4 gives. The support point at \(e(\alpha^*)\) is \(e(\alpha^*)\), since
  \(h(\alpha^*)=1\) and \(h'(\alpha^*)=0\).
- (7.5) follows from Lemma 5.3 with \(W=\eta\). I checked \(\frac{d^k}{dt^k}[t^{k-1/2}W]=t^{-1/2}P_k(\delta)W\) and
  \(N_n=(k-1)!/(2P_k(0))\) symbolically for \(k\le6\).
- Sign changes propagate by the mean value theorem: \(m\) alternating points give \(m-1\) alternating points of the next derivative,
  inside \((a_0,a_m)\). They pass through the homeomorphisms \(s\mapsto s^2\) and \(z\mapsto\arccos z\) of \((0,1)\), and the factor
  \(s>0\) does not change signs.

**Corollary 7.6.**
- (a): \(\Sigma\) is closed. The \(\rho\)-version comes from Lemma 7.1 in the parametrization \(e(\psi)\), by (S3), on the open
  intervals \(U\cap(0,\frac\pi2)\); the third claim is the compactness fact (S4).
- (b) follows from Proposition 7.4 and (a).
- (c): the mean value argument uses only derivatives of \(\Phi\) on open subintervals of \((0,1)\), so it works at both ends. At
  \(t\to1^-\), the sign changes of \(g(\sqrt t)-1\) give those of \(\rho-1\) at \(\arccos1=0\), and (a) converts them to \(0\in\Sigma\).
- The paper states exactly what the write-up proved (finding F1), and it adds the converse with a correct proof, marked †.

**(7.7) and (7.8).** Both identities in (7.7) were checked symbolically. In (7.8), \(\arccos(\sin\gamma')=\frac\pi2-\gamma'\) on
\([0,\frac\pi2]\), and the mean value theorem holds with \(\rho_{\max}\ge1\), since the intermediate point lies between \(1\) and
\(1+\varphi\le\rho_{\max}\).

**Lemma 7.9.** This is Taylor's formula with integral remainder at \(t_0\). It is valid on \((0,1]\), with one-sided derivatives at
\(1\), since \(\Phi\in C^k(0,1]\). For \(k=1\), \(\Phi'=\Psi\).

**Lemma 7.10.**
- (a): \(\sin^2\) is increasing on \((0,\frac\pi2)\). So the \(\tau\) between \(t_0\) and \(t\) are exactly \(\sin^2\gamma'\) with
  \(\gamma'\in J\), and by (7.8) the radial side sits exactly on \(\frac\pi2-J\). This is the window bookkeeping.
- Further: \(\tau\ge\sin^2(c-x_0)>0\), and \(|t-t_0|\le|\gamma-c|\le x\) since \(|\sin2\gamma|\le1\). This gives the powers \(x^k\)
  for \(\Phi\) and \(x^{k-1}\) for \(\Phi'\). Converting through \(\eta(\sqrt t)=t^{1/2-k}\Phi\) and its derivative, with \(t\) bounded
  below, and through (7.7), with \(x\le x_0\le1\), gives \(Cx^{k-1}\) with \(C=C(K,c,x_0)\).
- (b): \(\tau\ge\frac12\), \(|t-1|=\sin^2y\le y^2\), and \(\sin2\gamma=\sin2y\le2y\). This gives \(y^{2k}\) and \(y^{2k-1}\).
- Both parts hold for \(k=1\), as Proposition 7.15(b) needs.

**Lemma 7.11.**
- \(J_k(s)=N_ns^{2k-1}\eta(s)\) by the proof of Lemma 6.5. For \(z\in[0,s]\), the reflected angles lie in
  \([\frac\pi2-\gamma,\frac\pi2]\), the set over which \(q\) takes its supremum.
- In \(J_k'\) the boundary term vanishes for \(k\ge2\), and \(k=1\) is treated separately. From these,
  \(|\eta'|\le Cq/s\), and \(\sin\gamma\ge2\gamma/\pi\).
- No vanishing at \(s=0\) is needed, and the lemma holds for \(k=1\).

**Theorem 7.12.**
- *Flatness of \(\Phi\).* \(\Phi\) is flat to order \(k\) at \(\sin^2a\) and \(\sin^2b\), by the chain rule (see O5).
- *Windows.* \(x_0\) is fixed once and serves \(a\) and \(b\), since \([b-x_0,b+x_0]\) is the mirror image of \([a-x_0,a+x_0]\). The
  mirror image of \([a,a+x]\) is exactly \([b-x,b]\), and vice versa.
- *Comparison.* \(\mathcal P\le C\mathcal E\) holds because \(|\varphi-\chi|=h-\rho\le\Lambda|\chi'|/h_{\min}\) (Lemma 7.3).
- *Chain and absorption.* The chain of four inequalities is right. \(C_*\) depends on \(K\), \(a\) and \(x_0\) only, and
  \(\mathcal E\) is finite because \(h\in C^1(0,\frac\pi2]\). Absorption needs \(2k-2>0\). There is no iteration and no shrinking window.
  The case \(a=b=\frac\pi4\) is covered.

**Theorem 7.13.**
- *Hypothesis.* \(1-t=\sin^2\beta\), so the hypothesis says \(\eta(\sqrt t)=O((1-t)^k)\). By uniqueness of the Taylor polynomial of a
  \(C^k\) function at \(1\), the derivatives of order less than \(k\) vanish there, and with them those of \(\Phi\).
- *Steps (i)–(iv).* Each is right. \(q(\gamma)\le C\gamma^{2k-1}m(\gamma)\) uses that \(m\) is nondecreasing and that
  \(\varphi(\frac\pi2)=0\). \(m(\eps)\le C_*\eps^{2k-2}m(\eps)\) uses \(\varphi(0)=0\). \(C_*\) is independent of \(\eps\).
- *The \(n=6\) remark.* \(\Phi'(1)=\frac32\eta(1)+\frac12\eta'(1)\) (checked symbolically), \(\eta'(1)=-H'(1)\), and
  \(r_e=R-H'(1)\) (Proposition 5.6). "Says exactly" is right, because \(\eta(\sqrt t)\in C^2(0,1]\) gives the converse by Taylor.

**Proof of Theorem H(a).**
- *Normalization.* It uses \(GL(n)\)-invariance, and \(TK=B^n\) if and only if \(K=E_{R,Z}\).
- *The equator.* If \(\frac\pi2\in\Sigma\), the zeros accumulate at \(t=1\). Rolle and continuity then give derivatives of order up to
  \(k\) vanishing at \(1\), and Taylor gives \(O((1-t)^k)\). Theorem 7.13 then gives a contradiction.
- *The pole and the conclusion.* \(0\notin\Sigma\) follows from the forward implication in Corollary 7.6(c), which was checked by both
  passes; the † converse is not used for H(a). \(\Sigma=\emptyset\) gives finitely many sign changes, and Theorem 6.7 gives \(K=B^n\).
- The dependency list after the proof is complete; I traced every citation.

**Proposition 7.15 (\(n=4\), \(k=1\)).**
- (a), where the \(C^2\) hypothesis near \(a\) and \(b\) is used: Rolle twice (\(h'=h''=0\) at \(a\) and \(b\)); the \(C^1\) angle map
  \(\sigma\) with \(\sigma'>0\), from \(\frac12\le h+h''\le2\); \(\rho\in C^1\) near \(a\) and \(b\) with \(\rho'=\rho h'/h\) (checked
  symbolically), hence \(\ell(x)\to0\); and \(|h'|/h\le|\gamma-a|\).
- (a), the integral identities and the absorption. The identities are based at \(\sin a\) and \(\sin b\). The pairing
  \(g(\sin(a+y'))-1=(1+p_B(y'))^3-1\), and its mirror, is right. The constant in "\(C\ell(x)/h_{\min}\le\frac14\)" is fixed with
  \(x_0\), before \(x\) is chosen. Then \(|p_A|+|p_B|\le\frac53(|A|+|B|)\le2(|A|+|B|)\), and Gronwall closes the argument.
- (b), regularity at the ends. The symmetry of \(M\) in both axes makes \(\rho\) even about \(0\) and \(\frac\pi2\), so
  \(\rho'(0)=\rho'(\frac\pi2)=0\). The local Lipschitz constants are \(2Ly\) and \(2L\gamma\). The step \(|\sigma-(\frac\pi2-y)|\le y\)
  needs \(Cm(y)/h_{\min}\le1\), which holds for small \(\eps\) since \(m\to0\).
- (b), the closing step. \(m(\eps)\le C\eps^2m(\eps)\) closes, with the gain coming from the local Lipschitz constant. Lemmas
  7.10(b) and 7.11 are used with \(k=1\), where both hold.

**Proof of Theorem H(b).** With \(\hat h=\lambda\cdot(h\circ\tau)\) and \(\hat\rho=(\lambda\rho)\circ\tau^{-1}\) (proof of
Corollary 6.9), where \(\lambda,\tau,\tau^{-1}\) are real-analytic and \(\tau\) fixes \(0\) and \(\frac\pi2\), both hypotheses pass to
\(TK\).

**Cited results and their hypotheses.** Each is used within its hypotheses:
- Proposition 5.4 and Lemma 5.3 (even \(n\ge4\));
- Lemma 6.5 (integral form);
- Lemma 6.1 (applied to \(L\supset B^2\));
- Lemma 6.2 (polarity);
- Theorem 6.7 (finitely many sign changes on \((0,\frac\pi2)\), through Lemmas 6.4 and 6.6);
- Proposition 5.6 (only in the \(n=6\) remark);
- Corollary 6.9 (normalization formulas);
- [Sch14, Thm 1.7.2].

**Where \(n\ge6\) is used.** Only in the absorptions of Theorems 7.12 and 7.13. Lemmas 7.1–7.11, Proposition 7.4 and Corollary 7.6
hold for every even \(n\ge4\). For \(k=1\) the loop gains no power, as the closing remark of §7 says.

### Item 2: Remark 7.14 and the constant \(2(n-1)\) (PASS after R1, R2)
- Items (i)–(v) match findings F2–F6 of `audit_hostile_D.md`, in content and order.
- (i): \(1.2^9-1\approx4.16>3.6\). The bound \(2(n-1)|\varphi|\) at \(|\varphi|=\frac15\) fails exactly for even \(n\ge10\), checked
  for \(n\le40\). \((n-1)(\frac65)^{n-2}|\varphi|\) holds, by the mean value theorem; checked for even \(n\le40\).
  \((1+\frac1{2n})^{n-2}<2\) holds, so shrinking to \(|\varphi|\le\frac1{2n}\) also works.
- (iv): the resolvent identity and its uniqueness argument (no bounded element in the span of \(x^{-c}\) and \(x^{-c'}\)) are right.
- Apart from R1 and R2 the description of the route is accurate. The proof given in the paper never uses \(2(n-1)\); it uses (7.8)
  with \((n-1)\rho_{\max}^{n-2}\).

### Item 3: removed version 3 items, Lemma N\(_4\) (PASS)
- The labels removed in version 4 (`cor:M6finite`, `prop:endsigns`, `prop:N6M6`, `rem:Cinfty`, `sec:accum`) have no remaining
  `\ref`. The log has no undefined reference.
- Lemma M\(_6\) is mentioned only historically (lines 166, 203, 1092, 1176), as "listed as open in the third version", now a
  consequence of H(a).
- Lemma N\(_4\) is the open-problem environment in §9 (line 1180), stated for \(\R^4\) without regularity. The text around it (lines
  1178 and 1184) matches Proposition 7.15. Line 1178 is normalized, so it needs no fix.

### Item 4: title and abstract (title PASS; abstract PASS after R3, R4)
- The title, "… a positive answer for bodies of revolution in even dimensions at least six", is exactly Theorem H(a). It is not
  overstated, and pdftitle carries the same string.
- The abstract's main sentence ("in every even dimension \(n\ge6\) every solution that is a body of revolution is an ellipsoid; no
  regularity is assumed") is right. The two places that need fixing are R3 and R4.

### Item 5: markers (PASS)
- Version 4 has † at lines 186 (H(b)), 944 (Lemma 7.3), 983 (converse in Corollary 7.6(c)), 1003, 1017 and 1035 (Lemmas 7.9–7.11)
  and 1104 (Proposition 7.15(b)).
- This is exactly the list in the credits paragraph (line 207). It is also right on the sources: these items were proved only in
  `blind_reconstruction_D.md`. The write-up claimed the converse in Corollary 7.6(c) without proof (F1), and its route to the ends
  needs \(k\ge2\) (`constructor_D.md`, Remark (3)).
- The statements of Lemma 7.1, Corollary 7.6 (except the converse), Theorems 7.12, 7.13 and H(a), and Proposition 7.15(a) appear
  in both the write-up and the blind reconstruction, and are correctly unmarked. Proposition 7.4 was rechecked by both passes, so
  dropping its version 3 † is right.
- The single ‡ (line 938, square example) is right: the blind reconstruction attained the constant \(2\) with an octagon, and the
  hostile audit with random exact tests. The square is the writer's own, and I verified it (Item 1).

### Item 6: build and formalities (PASS)
- *Build.* Four pdflatex passes in a fresh `/tmp` directory, for the original and for both patched copies, gave return code 0 and 0
  errors. The only log line containing "warning" is the `infwarerr` package banner. There were 0 overfull and 0 underfull boxes, no
  undefined references, no rerun request, no "??" in `pdftotext`, and 39 pages.
- *Rebuilt PDF.* Its text is identical to the stored `main.pdf`; only the creation dates differ. pdfinfo shows the title as above and
  the author "Curated by Paata Ivanisvili".
- *Author line.* `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 47), and `pdfauthor={Curated by Paata Ivanisvili}`
  (line 6).
- *Acknowledgment.* The acknowledgment sentence occurs exactly once (line 1230), and the two names in it occur nowhere else.
- *Nothing else.* There are no e-mail addresses, `\thanks`, `\address` or affiliation macros, and no URL, `\url` or `\href`. The
  bibliography has DOIs and arXiv identifiers only.

### Item 7: own checks and stored outputs
- `code_audit1_v4/check_math.py` (output `check_math.txt`, all assertions pass) checks:
  - the square example, exactly;
  - the counterexamples and alternatives to \(2(n-1)\);
  - the identities of Lemma 7.3 and Proposition 7.15(a) (\(x'=(h+h'')e'\), \(\sigma'\), \(\rho'(\sigma)\), \(x=|x|e(\sigma)\));
  - (7.7), \(\Phi'(1)\) for \(n=6\), and \(N_n=(k-1)!/(2P_k(0))\) together with the Euler identity behind (7.5), for \(k\le6\).
- The stored outputs in `code/` agree with every number in §8.9:
  - `test_D1.txt`: the histogram \(\{-2{:}60,-1{:}796,0{:}4380,1{:}703,2{:}41\}\) of \(5980\) arcs;
  - `exact_D1.txt`: 19,333 arcs, with \(\pm2\) on 55 and 53;
  - the two seeds of `test_r1_polygons`: 51,472 and 51,424 arcs, with \(\pm2\) on 613 and 609;
  - `test_lemma_L.txt`: 89,999 and 8,400 checks, with maximal ratios 0.9996 and 0.6812;
  - `check_conventions.txt`: \(\le3.09\times10^{-31}\);
  - `check_normalization.txt`: \(k\le7\);
  - `check_legendre.txt`: the \(2(n-1)\) bound fails at \(\varphi=\frac15\) for even \(n=10,\dots,20\).
- The one discrepancy is the polygon count of R7.

## Files written (all in `paper/busemann-petty-5/`)
- `AUDIT_paper_1_v4.md`: this report.
- `code_audit1_v4/check_fixes.py` and `check_fixes.txt`: uniqueness of every Old string, and the three clean four-pass builds.
- `code_audit1_v4/check_math.py` and `check_math.txt`: independent exact and symbolic checks of the hand claims in §7.

## Confirmation of revision 1

Result: **PASS.** Revision 1 is confirmed.

Checked on 2026-12-10 against commit `845004c2`:
- `main.tex`: md5 `c1c14d99784884c5e6d1a36a5f6b6eda`, 215,696 bytes, 1292 lines. The working tree matches the commit.
- Working-tree `main.pdf`: md5 `6709cbc4092937bf2e577fa73c372658`, 39 pages.

No git write command was run, and only this report was edited. Scratch files are in `/tmp/audit1v4_rev1*`.

**(a) My fixes are in place.**
- R1, R2, R3, R5 and R6 were applied exactly: each of my New strings occurs once in the new `main.tex`.
- R4 was replaced by the other auditor's wording of the same sentence. It says the same as my R4 and is more precise; see (b).
- R7 was merged with the other auditor's version. It contains all of my R7, plus the vertex counts; see (b).
- The optional O1 and O2 were not applied. They are optional.

**(b) The merged wordings are correct.**
- *Abstract.* The new sentence reads "excludes interior accumulation points near which and near whose mirror images the support
  function is twice continuously differentiable". This is exactly the hypothesis of Proposition 7.15(a): \(h\) is \(C^2\) near \(a\)
  and near \(\frac\pi2-a\). It follows the sentence that introduces the linear map taking the ellipsoid to the ball (R3), so "mirror
  images" is read after the normalization, where the pairing \(a\leftrightarrow\frac\pi2-a\) holds. Being \(C^2\) does not depend on
  the map, since the angle map \(\tau\) and the factor \(\lambda\) are real-analytic. It is consistent with R5 in the introduction.
- *§8.9.* I reran a copy of `code/test_D1.py` in `/tmp` with the same seed (12345), recording each sample's point count and hull
  vertex count. Its two output lines are identical to the stored `test_D1.txt`: 5980 tests and the histogram
  \(\{-2{:}60,-1{:}796,0{:}4380,1{:}703,2{:}41\}\).
  - It accepted 299 samples and skipped one: 6 points, a hull with 5 vertices, and the origin not in the interior.
  - The accepted samples have 6 to 59 points and 5 to 37 hull vertices.
  - So "convex hulls of \(6\) to \(59\) random points, with \(5\) to \(37\) vertices; one further sample, whose hull did not contain
    the origin in its interior, was discarded" is exact, and 299 × 20 = 5980.

**(c) Nothing else changed.**
- Applying the seven replacements to the audited `main.tex` (commit `db560640`, md5 `e6e9db53…`) reproduces the new `main.tex`
  byte for byte. These are R1, R2, R3, R5 and R6 as I gave them, plus R4 and R7 in their merged form.
- Each Old string occurred once in the audited file. The word diff `git diff --word-diff db560640 845004c2 -- main.tex` shows only
  these seven edits.
- The section "Version 4, revision 1" of `STATUS.md` lists the same seven replacements.
- The author line, `pdfauthor`, the acknowledgment sentence and the title are untouched.

**(d) The build is clean.** Four pdflatex passes in a fresh `/tmp` directory gave:
- return code 0 on every pass and 0 errors;
- no log line containing "warning" other than the `infwarerr` package banner;
- 0 overfull and 0 underfull boxes, no undefined references and no rerun request;
- no "??" in the extracted text, and 39 pages;
- pdfinfo title as before, and author "Curated by Paata Ivanisvili".

The `pdftotext` output is identical to that of the working-tree `main.pdf`. I also rebuilt with `SOURCE_DATE_EPOCH` set to the
stored PDF's date (2026-12-09 04:40:00 UTC) and `FORCE_SOURCE_DATE=1`. That build is byte-identical to the working-tree `main.pdf`
(md5 `6709cbc4…`).
