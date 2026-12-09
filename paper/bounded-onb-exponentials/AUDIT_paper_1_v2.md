# Paper audit 1, version 2: `paper/bounded-onb-exponentials/` (N187)

Audited: `main.tex` md5 `1fd31ffc0eb9e04f2ab5704e88c31a77`, `main.pdf` md5 `ba44e979cc3e6a4b73788f7afd840b74`
(commit 38c63e0f), against version 1 (commit d89c7c5b) and the record (`targets/bounded-onb-exponentials/`:
`AUDIT.md` second-pass verdict, `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`).
Only text was diffed (`git diff d89c7c5b 38c63e0f -- paper/bounded-onb-exponentials/main.tex`, saved as
`code_audit1_v2/main_tex_v1_v2.diff`: 182 insertions, 6 deletions; the deletions are the keywords line, the abstract,
the outline sentence, one transition paragraph before Problem 2, and two paragraphs of Section 7 (what is known about
Problem 2, and the closing paragraph), all replaced by updated versions). No version-1 proof was changed.

## Verdict: **PASS WITH FIXES**

All new mathematics is correct. I re-derived every new statement and proof line by line and checked every decimal
inequality independently. The five required fixes are local text edits. None of them changes a proved statement or the
constant 3.31.

## Required fixes

**R1. Two unlabelled claims about one fixed weight.** The paper does not prove that the last basis function is
unbounded for one fixed weight. That is only observed numerically, in part (6).

- Location: Remark 6.10(b), first sentence (line 664).
  - Old: `(b) \emph{Why two weights.} With one fixed semicircle weight $W_L$ the last Gram--Schmidt function $g$ is not uniformly bounded.`
  - New: `(b) \emph{Why two weights.} With one fixed semicircle weight $W_L$ the last Gram--Schmidt function $g$ does not appear to be uniformly bounded; we do not prove this.`
- Location: Section 1.3, paragraph after Theorem D (line 122).
  - Old: `The switch is needed: with one fixed semicircle weight`
  - New: `The switch appears to be needed: with one fixed semicircle weight`

**R2. One decimal step in the proof of Theorem D (case \(D\le1.17(n+1)\)) does not follow from the printed digits.** The
introduction of Section 6 says the decimal inequalities "are elementary to check to the stated accuracy". This step
fails that test:

- The proof states only \(r<0.42966\), and Section 6.1 prints \(b_{1.24}=1.69118\ldots\).
- From these, \(b\,(1/(1-r)+r/(3(1-r)^2))\) can only be bounded by 3.70984 (with \(r=0.42966\)) or 3.70980 (with \(b=1.69119\)). Both exceed 3.7098.
- The exact value is 3.70979896, a margin of only 1.0e−6. The inequality is true (ball arithmetic in `check_one_point.py` part (1), and my mpmath check), but a reader cannot verify it from the text.

Fix (two places):

- Line 627.
  - Old: `J_{\nu+1}(\Lambda)/J_\nu(\Lambda)\le r:=r_\theta<0.42966$ for $\nu\ge n+1$.`
  - New: `J_{\nu+1}(\Lambda)/J_\nu(\Lambda)\le r:=r_\theta=0.4296559\ldots$ for $\nu\ge n+1$.`
- Line 633.
  - Old: `B_g\le b_{1.24}\Bigl(\frac1{1-r}+\frac r{3(1-r)^2}\Bigr)<3.7098 ,`
  - New: `B_g\le b_{1.24}\Bigl(\frac1{1-r}+\frac r{3(1-r)^2}\Bigr)=3.709798\ldots<3.7098 ,`

Checked values: \(r_\theta=0.429655958962\ldots\) and the product is \(3.709798957516\ldots\).

Acceptable alternative: keep \(r<0.42966\) and replace 3.7098 by 3.7099 (lines 633, 635, 637) and 3.2965 by 3.2966
(line 637, twice). This works because 3.70984 < 3.7099 and \(3.7099\cdot0.88858=3.29654<3.2966\); the final 3.31 is
unaffected. The check `< 3.7098` in `code/check_one_point.py` part (1) would then need the same change, which is why I
prefer the first fix.

**R3. The abstract and Section 1.3 misdescribe Proposition 7.2.** They say "a basis of the second cluster that is
orthogonal to the first". A basis of the second cluster (that is, of \(e_D\mathcal P_{n-1}\)) cannot be orthogonal to
\(\mathcal P_{n-1}\). The functions \(e^{iD/2}r_l\circ t\) form a basis of the orthogonal complement of
\(\mathcal P_{n-1}\) in \(\mathcal H_{n,D}\), as Section 7 correctly says (line 685).

- Location: Abstract (line 46).
  - Old: `For $D\ge1.56n$ we construct a basis of the second cluster that is orthogonal to the first and bounded on the interval, but we cannot orthonormalise it with control; we report numerical evidence.`
  - New: `For $D\ge1.56n$ we construct a basis, bounded on the interval, of the orthogonal complement of the first cluster in the span of both clusters, but we cannot orthonormalise it with control; we report numerical evidence.`
- Location: Section 1.3 (line 122).
  - Old: `the same estimate gives a basis of the second cluster that is orthogonal to the first and bounded by $4.6$ on $I$ (Proposition~\ref{prop:remainders});`
  - New: `the same estimate gives a basis, bounded by $4.6$ on $I$, of the orthogonal complement of the first cluster in the span of both clusters (Proposition~\ref{prop:remainders});`

**R4. The last paragraph of Section 7 contradicts Proposition 7.2.** It says "for \(D<1.56n\) we have no bound for the
remainders". But the first assertion of Proposition 7.2 bounds all \(r_l\), \(l<n\), whenever
\(\tfrac32D\sin(\phi_0-\delta)\ge2n\) for some \(\delta\in(0,\phi_0)\), that is, for every \(D>\sqrt2\,n\), because
\(\tfrac43/\sin\phi_0=\sqrt2\). The bound depends on \(D/n\): \(b_3(1+a(\delta))\) with the largest admissible \(\delta\)
is 4.55, 4.79, 5.25 and 6.38 at \(D/n=1.56\), 1.5, 1.45 and 1.42. For \(D\le\sqrt2\,n\) the hypothesis fails for
\(l=n-1\).

- Location: Section 7, last paragraph (line 728).
  - Old: `and for $D<1.56n$ we have no bound for the remainders.`
  - New: `and for $D<1.56n$ we have no bound for the remainders that is uniform in $D/n$: for $\sqrt2\,n<D<1.56n$ the first assertion of Proposition~\ref{prop:remainders}, with a smaller $\delta$, gives a bound that depends on $D/n$, and for $D\le\sqrt2\,n$ it gives none for $l=n-1$.`

**R5. Remark 6.10(a) overstates the computed range.** Part (5) of `check_one_point.py` computes only
\(n\in\{2,3,4,8,16,64,256,1024\}\), not all \(n\le1024\). STATUS.md says the stated ranges are "exactly the computed
cases", which is not true of this one.

- Location: Remark 6.10(a) (line 662).
  - Old: `for $n\le1024$ and grids of $D$ the bases of the proof are bounded on $I$ by $1.70$`
  - New: `for $n\in\{2,3,4,8,16,64,256,1024\}$ and grids of $D$ the bases of the proof are bounded on $I$ by $1.70$`

## Optional suggestions

1. **Abstract.** "a semicircle law on an interval whose length depends on \(D/n\)" could read "depends on \(D/(n+1)\)". The switch is at \(D=1.17(n+1)\), so for example \(D/n=1.7\) gives \(L=1.24\) at \(n=2\) but \(L=3\) at \(n=100\).
2. **Remark 6.10(a).** "In the first case" / "in the second case" could read "For \(D\le1.17(n+1)\)" / "for \(D>1.17(n+1)\)".
3. **Section 1.3.** "a bound, uniform in all parameters, for partial sums" could read "a bound, uniform in \(\Lambda\), the summation range and the angle for each fixed \(\delta\)", since the bound \(a(\delta)\) depends on \(\delta\).
4. **Remark 6.10(b).** For \(L=3\) at \(n=16\) and \(64\) the computed maximum sits at the upper end of the scanned range (\(D/n=0.7283\), outside the window), so 1.23 at \(n=16\) is a maximum over the scanned range. "Over \(D\) near the window" is accurate as written. The claim "for large \(n\) it is attained inside the window" is correct (\(n\ge256\) for \(L=3\), all \(n\) for \(L=1.24\)).
5. **Novelty paragraph (Section 1.4, line 129).** It is suitably hedged ("as far as we can tell", "that we found"). Citing one reference for the opposite (tail) regime would show what is meant.
6. **STATUS.md (not the paper).** Lines 131–132 claim the stated ranges are exactly the computed cases (see R5). Line 156 claims "ball radius ≤ 1.9e−261", but the \(n=256\), \(D=3n\) job has radius 3.2e−168 in both the committed output and my rerun. The paper itself quotes no radius.

## What was checked

**(1) New statements and proofs**, re-derived line by line. All are correct apart from the presentation issue R2.

- **Lemma 6.3:** (10.9.2) gives \(c_m\); the cross-Gram formula holds; \(\gamma_k\) follows via (10.6.1); Parseval gives \(\|R\|_\mu^2>0\).
- **Lemma 6.5 (identity):** verified by hand, and by script part (2) to 1.4e−49.
- **Lemma 6.6 (JA lemma):**
  - \(K\) is analytic off 0, and the outward detour avoids 0.
  - On the detour \(|G(z/\zeta)^h|\le1\) for \(h=p\) and \(h=q+1\), using \(\log r\le\frac12(r-r^{-1})\).
  - Distance bounds: \(\rho-1\) on the outer arc, \(2\sin(\delta/2)\) on the segments.
  - \(\int_\delta^\pi d\theta/\sin(\theta/2)=2\log\cot(\delta/4)\).
  - With \(\rho-1=(2\delta\sin(\delta/2))^{1/2}\) the two detour terms are equal, giving (6.8).
  - \(a(0.62)=2.8599568\).
  - Random stress test (4000 admissible \((\Lambda,\phi,\delta,p,q)\), \(\Lambda\in[0.3,2000]\)): worst \(|A_{p,q}|/a(\delta)=0.306\).
- **Lemma 6.9:**
  - Part (a): Sturm/convexity argument for \(u=x^{1/2}J_\nu\), with the power-series start (DLMF (10.2.1), (10.2.2)).
  - Part (b): \((35/36)^{1/2}>0.98\) gives positivity for \(\nu\ge3\). The base case \(q_\nu\to0\) comes from (10.2.2), and the downward induction step uses \(r=\theta/(2-\theta r)\).
  - Numerically at \(\Lambda=\theta(n+1)\): \(\max q_\nu=0.4247<r_{0.7254}=0.42966\), and \(0.7668<r_{0.98}=0.8173\).
- **Theorem D, reductions:** \(D=0\) (Proposition 3.1), \(D<0\) (Lemma 2.5(ii)) and \(n=1\) (Proposition 4.10) are correct.
- **Theorem D, below the switch:**
  - Tail factor \((1+j/(n+1))r^j\), summed with \(n+1\ge3\).
  - Absolute and uniform convergence, and the a.e. identification with \(R\).
  - \(\|R\|_\mu\ge|\gamma_n|\).
  - The rescaling step \(C=\max\{b^{1/2},\max(b,B_g)(mM)^{1/4}\}\).
  - \(3.7098\cdot0.88857\ldots=3.29645<3.2965\).
- **Theorem D, above the switch:**
  - Step (i): \(\delta=0.62<\phi_0\) and \(\sin(\phi_0-0.62)=0.5736536>1/1.755\); the hostile audit's correction S1 is applied.
  - Step (ii): Watson's inequality is applied only to \(\nu\in\{n,n+1\}\), where \(\frac12\le\nu\le v\Lambda<\Lambda\); the Watson term is \(0.3835856<0.3836\), and \(2.86+2(0.3836)b_3=3.673738<3.6738\).
  - Step (iii): \(f\) is increasing, so the sum is at most \(\int_0^{n+1}f\), which has the stated closed form. The derivative is \(2v^2(1-v^2)^{-1/2}\), and the value at \(v=1/1.755\) is \(0.1757207<0.17573\).
  - Step (iv): \(4.6738/0.82427^{1/2}=5.147963<5.1480\), and \(5.1480\cdot0.64194876=3.304752<3.3048\).
  - All corrected values from `audit_hostile_B.md` are present: 3.6738, 0.17573/0.82427, 5.1480 and \(\delta=0.62\).
- **Proposition 7.2:**
  - \(T\) is a multiple of an isometry onto the odd functions, \(T\Pi=s_nT\), and the Fourier coefficients of \(Ee^{\pm im\phi}\) are \(c_{j\mp m}\), which gives (7.3).
  - Hypothesis (6.7) holds for \(p=-n-m\), which implies it for \(p=-n+m\). With \(\sin\phi\ge1/b_3\) this gives the bound \(b_3a(\delta)\).
  - \(\sin(\phi_0-0.2)=0.857793>4/(3\cdot1.56)\), \(2.34\sin(\phi_0-0.2)\ge2\), and \(b_3(1+a(0.2))=4.5696<4.6\).
  - Formula (7.3) agrees with the direct projection to 1e−30 in my mpmath check.
  - The Gram matrix \(\mathrm{Id}-X^*X\) is correct, and the \(r_l\) form a basis of the complement (dimension count).
- **Statements against the record:** Theorem D (\(C=3.31\)), Lemma 6.6 and Proposition 7.2 match the record. Section 1.5 labels Lemma 6.5 and Lemma 6.9(b) "checked by the audit only", as in the record, and states which constants were corrected.

**(2) Flagged items.**

- **DLMF citations:** (10.2.1) is Bessel's equation and (10.2.2) the power series of \(J_\nu\), fetched from dlmf.nist.gov and matching their use. (10.9.2) and (10.6.1) are also correct.
- **Growth statements:** all are labelled numerical, heuristic or "suggests", except the two sentences in R1.
- **Hostile audit's corrected values, all present and correctly rounded:**
  - Switched bases bounded by 1.70 on \(I\), close to \(b_{1.24}=1.691\), with \(C\le1.503\) (about 1.50).
  - Two-cluster Gram–Schmidt values 1.307/1.321/1.354, 1.229/1.240/1.248 and 1.154/1.166/1.171, with "the data do not show whether they stay bounded".
  - No flatness claim: the barrier remark is conditional, and the optimised-basis numerics are labelled evidence for \(N\le128\).
- **Novelty sentence:** acceptable (see optional suggestion 5).
- **Other numerical statements checked against the outputs:**
  - The note after Lemma 6.6: nine values of \(\Lambda\), eight of \(\delta\), 217 of \(\phi\), worst 0.3345.
  - Remark 6.10(b): 1.23, 1.39, 2.07 and 3.25; growth like \(n^{1/6}\); windows \([0.67n,0.71n]\) and \([1.61n,2.73n]\); "above it once \(n\ge3\)" (exact threshold \(n\ge2.64\)).
  - Section 7: \(\|X^*X\|_{1\to1}\) values, "exceeds 1 at ... for \(n\ge16\) / \(n\ge32\)", and \(\max_l\sup|r_l|\le1.20\).

**(3) Script reruns** (copies in `code_audit1_v2/`, `nice -n 10`, `timeout 600`, at most 2 cores).

- **`check_one_point.py`:** the output is identical to `code/check_one_point_output.txt` except the timing line (124.9 s versus 123.9 s). All 17 certified inequalities are True.
- **`two_cluster_semicircle.py`:** all 12 jobs were rerun in subsets with the same numerics (1500 bits, 4801 points), via `run_two_cluster_subset.py`, which prints 7 decimals. Every value agrees with `code/two_cluster_semicircle_output.txt` to all printed digits:

| n | D = 3n | D = 4n | D = 6n |
|---|---|---|---|
| 32 | 1.2465001 | 1.1966153 | 1.1564197 |
| 64 | 1.3071035 | 1.2289729 | 1.1541381 |
| 128 | 1.3211801 | 1.2395032 | 1.1663419 |
| 256 | 1.3543498 (radius 3.2e−168) | 1.2483391 (1.9e−261) | 1.1709138 |

  The paper's 1.240 at \(n=128\), \(D=4n\) is correctly rounded from 1.2395032.
- **Independent checks** (`audit1_v2_checks.py`, written from the paper only): every constant to 60 digits, the digit analysis behind R2, the range \(\sqrt2\,n<D<1.56n\) behind R4, the Lemma 6.6 stress test, Lemma 6.9(b), the bases of Theorem D for \(n=2,3,6,12\), and step (iii). Everything is consistent; see `audit1_v2_checks_output.txt`.

**(4) Author and acknowledgment.**

- Line 39 has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and `pdfauthor={Curated by Paata Ivanisvili}`; the built PDF's Author field reads exactly this.
- The acknowledgment (line 731) is exactly the prescribed sentence.
- There are no e-mail addresses (the `@` hits in `code/` are matrix products), no affiliations, and no other company names. The only "University" is a publisher in the Watson reference.

**(5) Fresh build.** `main.tex` was copied to `/tmp/pa1v2_build` (md5 checked) and run through four `pdflatex` passes (nonstopmode), all exiting 0.

- The log is clean: no LaTeX or package warnings, no undefined references or citations, no over/underfull boxes and no rerun request.
- `pdfinfo`: 18 pages, US letter, Author "Curated by Paata Ivanisvili", empty Creator/Producer, the same as the version-2 PDF in the working tree.
- Note for the coordinator: the `main.pdf` committed in d89c7c5b, 38c63e0f and HEAD is one and the same file (md5 `5ee41c45…`, the version-1 PDF). The version-2 PDF (md5 `ba44e979…`) exists only in the working tree, uncommitted, written at 06:19 UTC before this audit started. It has to be committed together with the fixes; this audit did not touch it.

## Scratch files (`code_audit1_v2/`)

- `main_tex_v1_v2.diff`: text diff of `main.tex`, version 1 to version 2.
- Copies of `check_one_point.py` and `two_cluster_semicircle.py` (unchanged copies, so outputs land here and not in `code/`), plus `check_one_point_output.txt`, `run_check_one_point.log` and `time_check_one_point.txt`.
- `run_two_cluster_subset.py`, `two_cluster_subset_output.txt` and `run_tc_*.log`: the two-cluster reruns.
- `audit1_v2_checks.py`, `audit1_v2_checks_output.txt` and `run_audit1_v2_checks.log`: the independent checks.
- `done_A.txt`, `done_B.txt` and `done_C.txt`: run markers.

## Confirmation round (version 2, revision 1)

Checked: source commit 6489b1d1, `main.tex` md5 `0ac9d8b1cddce863d3d1eb849e22dcd2` (the working-tree file equals the
committed one), `main.pdf` md5 `4d49af7d1448479df3af4734e648260a` (working tree, not committed). Only text was diffed
(`git diff 38c63e0f 6489b1d1 -- paper/bounded-onb-exponentials/main.tex`).

### Verdict: **PASS**

**The five fixes.** Each is resolved; every revised text occurs exactly once and no old text remains.

1. **Fix 1 (claims about one fixed weight).**
   - 1a, Remark 6.10(b), line 664, the other auditor's text: "is, numerically, not uniformly bounded (we do not prove this): in part~(6), the maximum of". Acceptable. The claim is labelled numerical and explicitly unproved, and the growth statement "it grows like \(n^{1/6}\)" now sits inside the same numerical sentence.
   - 1b, §1.3, line 122: "The switch appears to be needed:". My exact text.
2. **Fix 2 (the step to 3.7098 below the switch), lines 627 and 633.** My exact texts: \(r:=r_\theta=0.4296559\ldots\) and \(=3.709798\ldots<3.7098\). Both decimals are correct truncations (\(r_\theta=0.42965595896\ldots\), product \(3.70979895751\ldots\)), so the step can now be checked from the printed digits.
3. **Fix 3 (description of Proposition 7.2).**
   - Abstract, line 46: identical to my proposed text.
   - §1.3, line 122, the other auditor's text: "a basis, bounded by \(4.6\) on \(I\), of the orthogonal complement of the first cluster in the span of both clusters, for the semicircle weight on \(3I\)". Acceptable and correct. The semicircle weight on \(3I=[-1,2]=I_3\) is \(W_3=W_0\), the weight of Proposition 7.2, and naming it makes "orthogonal complement" precise.
4. **Fix 4 (§7, last paragraph, line 728).** My exact text. It is consistent with Proposition 7.2: there is a bound for all \(l<n\) exactly when \(D>\sqrt2\,n\), and none for \(l=n-1\) when \(D\le\sqrt2\,n\).
5. **Fix 5 (Remark 6.10(a), line 662).** "\(n\in\{2,3,4,8,16,64,256,1024\}\)", exactly the values computed in part (5).

**Nothing else changed.** The diff of `main.tex` is 7 lines changed (7 insertions, 7 deletions): lines 46, 122 (two edits), 627, 633, 662, 664 and 728, all listed above. The author line, `pdfauthor`, acknowledgment, statements, proofs and numbers elsewhere are unchanged. `REVISIONS.md` ("Version 2, revision 1") and `STATUS.md` describe these edits accurately.

**Fresh build.** `main.tex` was copied to `/tmp/pa1v2r1_build` (md5 checked) and run through four `pdflatex` passes, all exiting 0.
- The log is clean: no warnings, no undefined references, no over/underfull boxes, no rerun request.
- `pdfinfo`: 18 pages, Author "Curated by Paata Ivanisvili", empty Creator/Producer. The working-tree `main.pdf` also has 18 pages and the same Author.

Note: `main.pdf` revision 1 is still uncommitted; the committed `main.pdf` is the version-1 file.
