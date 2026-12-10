# Paper audit 1, version 2 — `paper/heat-smoothing-real/` (N213, real-valued heat smoothing on the Hamming cube)

Auditor: PAPER AUDITOR 1 (version 2).

Files audited: `main.tex` md5 `100e9fa1f83c3bce3f6f45d28642c83e` (commit `141d1568`); working-tree `main.pdf` md5
`827d01314f0d827e90792bd17d2241ba`, 19 pages (both md5s confirmed); `STATUS.md` (section "Version 2"); `code/`. Compared with
version 1 (commit `0540fc73`) and with the verified second pass: `targets/heat-smoothing-real/AUDIT.md` (sections "Second pass" to
"Coordinator's verdict, second pass"), `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`, `blind_statements_B.md`.

Not opened: `AUDIT_paper_2_v2.md`, `code_audit2_v2/`. No git write command was run. Written: this report and `code_audit1_v2/`
(`rerun.sh`, `rerun_summary.txt`, `check_fixes.py`). No new constant computation was made; only existing scripts of `code/` were
rerun, single-threaded, at low priority, with time caps.

## Verdict: PASS WITH FIXES

Section 9 is correct as stated. I re-derived every proof and found no mathematical error. All six fixes F1–F6 required by the
second-pass hostile audit are applied. The marks †, * and ‡ match which verification pass saw each statement, except for two unmarked
summaries of one-pass results in §1.4 (optional O2, O3).

The required fixes are all minor and touch no theorem, proof or constant:
- two numerical quotations in §10 that do not match the stored outputs;
- one word in the abstract describing [HI26];
- missing issue and page data in the FHKL16 bibitem;
- an inconsistency between the two paragraphs of §11.

Every Old string below, required and optional, occurs exactly once in `main.tex` (checked by `code_audit1_v2/check_fixes.py`). A copy
of `main.tex` with all thirteen replacements applied builds with four `pdflatex` passes, exit 0, no warnings, 19 pages.

## Required fixes (all minor)

**R1 (minor; numerical quotation in §10, same class as F6).** The stored values of $r_1/\sqrt{k/n}$ at $p=6$, $n=200$,
$k=2,4,8,12,16$ (`sym_bern_n200_p6.jsonl`, `hb_sym200b_p6.txt`) are 0.6143, 0.6060, 0.6132, 0.6296, 0.6521. The smallest is below
0.61 and the largest above 0.65 (and above 0.652). The phrase comes unchanged from the second write-up.
- Old: `$r_1$ is between $0.61\sqrt{k/n}$ and $0.65\sqrt{k/n}$ for $k\le16$`
- New: `$r_1$ is between $0.60\sqrt{k/n}$ and $0.66\sqrt{k/n}$ for $k\le16$`

**R2 (minor; numerical quotation in §10).** The sentence says "the largest values found at $n=200$ are $0.96$, $1.15$, $1.26$".
The stored maxima (`sym_bern_n200_otherp.jsonl`, `hb_sym200b_otherp.txt`) are:
- 0.9576 for $p=3$, $k\le64$;
- 1.1416 for $p=1.5$, attained at $k=8$;
- 1.2515 for $p=1.25$, attained at $k=100$.

The hostile audit's independent search found 1.142 and 1.251. The second write-up gave "$\le1.15$" and "$\le1.26$" as upper bounds.
Restated as "largest values found", two of the three numbers are off by one in the last digit.
- Old: `$1.15$ ($p=1.5$, $k\le100$) and $1.26$ ($p=1.25$, $k\le100$)`
- New: `$1.14$ ($p=1.5$, $k\le100$) and $1.25$ ($p=1.25$, $k\le100$)`

**R3 (minor; description of [HI26] in the abstract).** The abstract calls [HI26] "unrefereed", while §1.2 and the bibitem say
"not journal-refereed". The note's host, P. Ivanisvili's public online collection of notes (note 28), labels it "refereed" under its
own process. So "unrefereed" is contestable and "not journal-refereed" is accurate. This fix makes the three places agree.
- Old: `for $1<p<2$ an unrefereed 2026 note claims that it fails`
- New: `for $1<p<2$ a 2026 note, not journal-refereed, claims that it fails`

**R4 (minor; bibliography, a writer's flagged item).** FHKL16 is Israel J. Math. 214 (2016), no. 1, 167–192, checked against the
journal's records. The bibitem lacks the issue and pages. The New string follows the format of [Hoe63].
- Old: `Israel J. Math. \textbf{214} (2016); arXiv:1404.3396.`
- New: `Israel J. Math. \textbf{214} (2016), no.~1, 167--192; arXiv:1404.3396.`

**R5 (minor; consistency within §11, a writer's flagged item).** Paragraph 1 of §11 was written for version 1. It says, without
qualification, that "the checks of the verification passes were rerun" and that "the optimizations of §10 were not rerun".

Paragraph 2, added in version 2, says two things that conflict with this:
- only part of the second-pass checks were repeated: `check_power_trick.py` was stopped, and `hb_check_power.py D` was not repeated;
- some §10 optimizations of the second write-up were repeated: all runs of `hb_sym200b.py`, and `sym_bern.py` at $n=200$, $p=6$.

Paragraph 2 is accurate and honest. Paragraph 1 has to be restricted to the original write-up.
- R5a. Old: `the checks of the verification passes were rerun for this paper,`
  New: `the checks of the verification passes of the original write-up were rerun for this paper,`
- R5b. Old: `The optimizations of \S\ref{sec:numerics} were not rerun; their stored outputs are included.`
  New: `The optimizations of the original write-up in \S\ref{sec:numerics} were not rerun; their stored outputs are included.`

## Optional suggestions

**O1 (recommended; §11).** The added files `hb_check_power.py` and `hb_check_power_A.txt` call the odd-power lemma "Lemma 2.1". That
lemma is Lemma 9.1 in the paper, while the paper's Lemma 2.1 is the reflection lemma. Adding it to the numbering list avoids confusion.
- Old: `(for instance, Theorem~2.3, Corollary~3.1, Proposition~3.2, Conjecture~4.1 and Lemma~7.1 there are Theorem~\ref{thmH}, Corollary~\ref{corI}, Proposition~\ref{propJ}, Conjecture~\ref{conj:infl} and Lemma~\ref{lem:loc} here)`
- New: `(for instance, Lemma~2.1, Theorem~2.3, Corollary~3.1, Proposition~3.2, Conjecture~4.1 and Lemma~7.1 there are Lemma~\ref{lem:oddpow}, Theorem~\ref{thmH}, Corollary~\ref{corI}, Proposition~\ref{propJ}, Conjecture~\ref{conj:infl} and Lemma~\ref{lem:loc} here)`

**O2 (§1.4, mark).** The transfer of (W) and (C1) to odd multiples through Corollary D is stated only in §1.4. Only the hostile audit
checked it (the second write-up's remark after its Proposition 3.2). The same subsection marks Corollary I(c) with †.
- Old: `with $\eps$ replaced by $\eps/m$. Section`
- New: `with $\eps$ replaced by $\eps/m$ \onepass. Section`

**O3 (§1.4, mark).** This is the summary of Proposition 9.5, which carries † in §9.
- Old: `with constant $\frac1p$ at all levels for every $p\ge2$, and a localization`
- New: `with constant $\frac1p$ at all levels for every $p\ge2$ \onepass, and a localization`

**O4 (§9.4, ‡ item).** The counterexample needs $n\ge2$; at $n=1$ there is equality.
- Old: `$g=\sum_ix_i$ has $\sum_i\|D_ig\|_p^p=n$ and $\|g\|_p^p\le\|g\|_2^p=n^{p/2}$ \newinpaper.`
- New: `$g=\sum_ix_i$ with $n\ge2$ has $\sum_i\|D_ig\|_p^p=n$ and $\|g\|_p^p\le\|g\|_2^p=n^{p/2}<n$ \newinpaper.`

**O5 (§10).** Theorem H gives $r_\Delta/n\le\min\{3k/n,1\}^{1/6}$. At $n=200$ this bound equals 1 for $k\ge67$, so at $k=100$ the
comparison is 0.802 against 1, which is not "far below".
- Old: `far below the bound $(3k/n)^{1/6}$ of Theorem~\ref{thmH}`
- New: `below the bound $\min\{3k/n,1\}^{1/6}$ of Theorem~\ref{thmH}, and far below it for small $k$`

**O6 (§1.4, a writer's unmarked comparison).** With $\alpha_6=1.4646$, the range $\sqrt{n/2}$ of Theorem E(c) exceeds the range
$(n/20)^{1/\alpha_6}$ of Theorem E(b) for $n$ up to about $1.1\cdot10^4$. So "the largest range … (Theorem E(b))" holds only for
large $n$. The point of the sentence, $n-d=o(n)$, is correct.
- Old: `Without Theorem~\ref{thmH}, the largest range of (C1) at $p=6$ obtained here is $n-d\le(n/20)^{1/\alpha_6}$ (Theorem~\ref{thmE}(b)), that is, $n-d=o(n)$.`
- New: `Without Theorem~\ref{thmH}, the ranges of (C1) at $p=6$ obtained here (Theorem~\ref{thmE}(b) and~(c)) have $n-d=o(n)$.`

**O7 (§10).** The exact enumerations with $k=1$ (`hb_check_power_D.txt`) were run at $n\in\{3,4,5,6,8,10\}$, not at every $n\le10$.
- Old: `also $n\le10$ with $k=1$, and $n=3$ with $k\le3$`
- New: `also $n\in\{3,4,5,6,8,10\}$ with $k=1$, and $n=3$ with $k\le3$`

## What I verified

### 1. Section 9, line by line

**Lemma 9.1 (odd powers).** The proof is correct: expand in $c=(a+b)/2$ and $h=(a-b)/2$; for odd $j$ the power $m-j$ is even, so
every term is nonnegative. For $m\ge3$, equality holds exactly when $a=b$ or $a=-b$ (fix F3). The two remarks are correct: the
inequality fails for even $m$ at $b=-a$, and its complex analogue fails at $a=1$, $b=e^{2\pi i/m}$.

**Theorem H.**
- Real case: correct. Lemma 9.1 gives $|D_i(g^m)|\ge|D_ig|^m$ pointwise. Also $\deg g^m\le\min\{mk,n\}$, and Parseval finishes the
  argument.
- Complex case: correct, by the circular average with $\gamma_p$ of Remark 3.1, Fubini, and the fact that $D_i$ commutes with
  $\mathrm{Re}(e^{-i\xi}\cdot)$.
- The bound on $\|\Delta g\|_p$ follows by Hölder.

**Remark 9.2 (i)–(iii).** Correct. Part (ii) uses $E_i(w_{[n]}g)=w_{[n]}D_ig$, which I checked. Part (iii) is correct as a
statement about that proof scheme.

**Corollary I (a), (b), (c).** Correct.
- Part (c) has the corrected scope (fix F2): each class $d\ge\theta n$ with $\theta>1-2/p$, with constant $1-(m(1-\theta))^{1/p}$,
  which tends to 0 as $\theta\downarrow1-2/p$.
- The paragraph after the corollary says there is no uniform constant on $d>(1-2/p)n$.
- At $\theta=0.9$, $p=6$: $c=1-0.3^{1/6}=0.1818$.
- The Poincaré form via Hölder is correct, using $(n-\Delta)f=w_{[n]}\Delta g$.

**Proposition J.** Correct.
- The proof applies Clarkson's inequality coordinate by coordinate with $\|u\|=\|v\|$. It then uses Jensen for $x^{q/r}$, the power
  mean inequality and Minkowski.
- The hypothesis is applied to $h=g^m$, of degree at most $mk\le K_0$.
- The exponents check: $(q/r)\cdot(1/(mq))=1/(mr)$.
- The consequence with $K_0=\varepsilon n$ is correct, and so is the existence, for $p>3$, of an odd $m$ with $p/m\in(1,3)$.

**Remark 9.3.** Part (i), the count $2K_0-K_0^2/n$, is correct. Part (ii), which uses step (c) alone (fix F4), is correct.

**Conjecture 9.4 and Proposition 9.5.** The conjecture is tagged [numerical]. The $k=1$ and $p=2$ cases are correct, and I re-derived
the second-variation formula. Proposition 9.5 is correct, using Bernoulli's inequality $1-(1-x)^{1/p}\ge x/p$.

**Lemma 9.6 (localization).** Correct: Hölder with exponent $2p$ or $4$, hypercontractivity (F3), interpolation, then Hoeffding. The
informative range $\varepsilon<b_p/(2a_p)$ (fix F5) gives 0.0348 at $p=6$, 0.1036 at $p=3$ and 0.2276 at $p=1.5$.

**§9.6 (the missing lemma).** Correct:
- (L2loc)$_p$ implies Problem 10.1 with $(1-c)^p=\vartheta/(1-2e^{-\lambda})$;
- (L2)$_p$ implies Problem 10.1 with $\varepsilon<\min\{\varepsilon_p,A_p^{-2}\}$ and $c=1-A_p\sqrt\varepsilon$;
- the reduction to $1<p\le3$ goes through Proposition J in its symmetric form.

**Cross-checks.**
- The internal references resolve correctly in the PDF: Remark 3.1 is the contour remark, Lemma 2.1 the reflection lemma,
  Proposition 5.1 the $L^\infty$ result.
- The statements match the second-pass verdict (Theorem 2.3, Corollary 3.1, Proposition 3.2, Conjecture 4.1 and Lemma 7.1 of the
  second write-up).
- The blind reconstruction was given exactly Theorem H, Corollary I(a), Corollary I(b), Proposition J and Lemma 9.6 (R1–R5 of
  `blind_statements_B.md`), as §1.6 says.

### 2. The six fixes of the second-pass hostile audit

All six are applied:

| Fix | Topic | Where applied |
|---|---|---|
| F1 | literature: Kos26 and HI26 | §1.2, §1.5, §1.6, §9.6, the remark after Problem 10.2 |
| F2 | scope of Corollary I(c) | abstract, Corollary I(c), the paragraph after it, the §1.6 list |
| F3 | equality case of Lemma 9.1 | Lemma 9.1 |
| F4 | step (c) | Remark 9.3(ii) |
| F5 | informative range | after Lemma 9.6 |
| F6 | the value 0.802 | §10 and the §1.6 list (the stored value is 0.80197) |

### 3. The writer's flagged items

**The ‡ sentence on $k=1$.** Correct for every $n\ge2$ (see O4).

**The ‡ remark "no conflict with [HI26]".** Correct as a statement about HI26's claims as the paper describes them:
- a failure of $\|\Delta g\|_p\le C_pk\|g\|_p$ needs $k=o(n)$, because $\|\Delta\|_{p\to p}\le n$;
- (L2)$_p$ only gives $\|\Delta g\|_p\lesssim\sqrt{kn}\,\|g\|_p$;
- HI26's heat-smoothing examples are at levels $d=o(n)$, which correspond under Lemma 2.1 to degrees $n-o(n)$, outside Problem 10.1.

**HI26 bibitem.** Authors, title and date (18 November 2026) match the note. Its theorems concern $1<p<2$ on the Hamming cube for
real functions, with $d/n\to0$. "Not journal-refereed" is accurate; R3 corrects the abstract.

**Kos26.** E. Kosov, "Dimension-free Markov–Bernstein inequalities for product measures", arXiv:2606.13575. Lemma 2.3 and Remark 1.3
exist and match the paper's description, and the preprint has no discrete statement.

**FHKL16.** I checked the bibliographic data (R4). FHKL16 note that for $p\ge2$, $\mathrm{Inf}^{(p)}[f]\le\mathrm{Inf}^{(2)}[f]\le d$
for $f$ of degree $d$ with values in $[-1,1]$. EI20 (32), in the arXiv version, restates this with $f_p(d)=d$ for $p\ge2$. The
attributions in §1.2 and §1.6 are correct.

**§11.** Paragraph 2 (the version-2 reruns) is accurate and honest, including the stopped `check_power_trick.py` and the unrepeated
`hb_check_power.py D`. Paragraph 1 needs R5.

### 4. Literature honesty

- The version-1 phrases "open for every $p\ne2$" (abstract, §1.5) and the unqualified "is open [DDF25]" are gone.
- The abstract and §1.5 now say "open for $p>2$" and report the [HI26] claim for $1<p<2$.
- §1.2 says the linear Bernstein–Markov inequality is open for $p>2$ and claimed false for $1<p<2$ in [HI26].
- The remaining "open" phrases attributed to IN22, Zhang and IVX24 report what those works state; they are unchanged from version 1.
- [HI26] is described neutrally: the claim, its date, the range $1<p<2$, not journal-refereed, proofs not checked by us.
- The new results are presented as consistent with [HI26], since they concern $p=2m$ and degrees at most $\varepsilon n$.

### 5. Code

**Checksums and sizes.**
- The md5 and size of all 86 files listed in `STATUS.md` match, and none is missing.
- The largest file is 37,308 bytes; all are under 1 MB.
- `main.tex` (93,607 bytes) and `main.pdf` (550,659 bytes) are as listed.
- The 39 files added in version 2 are byte-identical to their sources in `targets/heat-smoothing-real/code_B/`, `code_hostile_B/`
  and `code_blind_B/`.

**Reruns.** `code_audit1_v2/rerun.sh` reran four scripts from a fresh copy of `code/` in `/tmp`, with one thread, nice 10 and caps of
120–400 s. The summary is in `rerun_summary.txt`.

| Script and arguments | Wall time | Result |
|---|---|---|
| `r3_r4_r5_checks.py` | 4.2 s | identical to `r3_r4_r5_checks.txt` apart from the stored warning lines |
| `hb_sym200b.py 200 6 2,4,8,16,24,32,48,64,80,100 16` | 1.6 s | identical to `hb_sym200b_p6.txt` apart from timing brackets |
| `hb_check_misc.py P32 R2 S6` | 21.2 s | identical to lines 1–38 of `hb_check_misc_1.txt` |
| `hb_check_misc.py L71 C31` | 8.0 s | identical to `hb_check_misc_2.txt` |

The first two runs and mode L71 repeat the writer's reruns. Modes P32, R2, S6 and C31 were not in the writer's list, so these runs
extend the rerun coverage.

**Numbers checked against stored outputs, without rerunning.**
- $r_\Delta/n\le0.802$.
- $0.057$ against $0.70$ at $k=8$.
- The jump from 0.83 to 1.40 between $k=32$ and $k=48$.
- The change of less than 1% from $n=200$ to $n=400$ at $k/n\le0.08$.
- $4.3\cdot10^{-2}$ outside the window (also in my L71 rerun: $4.297\cdot10^{-2}$).
- The enumeration counts: 43,046,721 vectors at $n=5$, $k\le2$, with maximum ratio exactly 1.

### 6. Build and formalities

**Build of the unmodified `main.tex`.** Four `pdflatex` passes in `/tmp`:
- each exits 0, with 0 errors and 0 warnings (the only log match for "warning" is the name of the `infwarerr` package);
- no overfull or underfull boxes, no undefined references or citations, no "??" in the text;
- 19 pages.

My PDF (550,659 bytes) differs from the stored `main.pdf` only in timestamps, and the two text dumps are identical.

**Formalities.**
- The author line is exactly "Curated by Paata Ivanisvili", both in `\author` and in the PDF Author metadata; it also appears in the
  even-page running heads, which is the class default.
- The prescribed acknowledgment sentence appears exactly once.
- No other personal names appear in author or acknowledgment positions.
- There are no e-mail addresses, affiliations, URLs or company names. The only organization names are standard publisher data in
  bibliographic entries, unchanged from version 1.

## For the coordinator

1. **Verdict and how to apply.** PASS WITH FIXES. R1–R5 are minor and mechanical. Each Old string is unique, and a copy with R1–R5 and
   O1–O7 applied builds cleanly (`code_audit1_v2/check_fixes.py` writes it to `/tmp/a1v2_fixed/main.tex`). After applying them,
   rebuild and update the md5s and sizes of `main.tex` and `main.pdf` in `STATUS.md`.
2. **What I did not check about [HI26].** I did not check its proofs, or the size or symmetry of its specific examples. The ‡
   "no conflict" remark is correct relative to its claims as the paper describes them. A supporting heuristic: for fixed $k$, symmetric
   functions have a Gaussian limit, in which (L2)$_p$ becomes Freud's inequality.
3. **The "refereed" label.** [HI26]'s host collection labels it "refereed" under its own process. The bibitem's "not journal-refereed"
   is accurate, and R3 makes the abstract match.
4. **Not rerun by me.** `check_power_trick.py` (the writer stopped it after 47 of its 52 output lines) and `hb_check_power.py D` (the
   exact enumeration, whose stored timing lines reach 230 s). Both remain stored outputs only, which §11 states honestly.
5. **The ‡ legend.** After both paper audits, the legend in §1.6 may need updating, at your discretion. Its clause "and those added in
   version~2 are not yet audited" occurs once in `main.tex`.
6. **Resources.** The reruns used one core; their total wall time was about 35 s.

## Confirmation of revision 1

Checked: commit `f0f45bf1`; `main.tex` md5 `63e9bbb954d50941a26fec025cab6035` (the working tree is identical to the commit);
working-tree `main.pdf` md5 `ee63a95953cb00da8dc4580313f977e0`, 19 pages; `STATUS.md`, section "Version 2, revision 1". No git
write command was run, only this report was edited, and `AUDIT_paper_2_v2.md` and `code_audit2_v2/` were not opened.

### Verdict: FAIL, with a one-token fix; everything else passes

The upper endpoint of the r_1 range in §10 is exceeded by the stored value.
- Old: `$0.652\sqrt{k/n}$` (occurs exactly once in `main.tex`)
- New: `$0.653\sqrt{k/n}$`

The stored values of $r_1/\sqrt{k/n}$ at $p=6$, $n=200$, $k=2,4,8,12,16$ (`code/sym_bern_n200_p6.jsonl`) are 0.6143, 0.60600,
0.6132, 0.6296 and 0.65212. The lower endpoint 0.606 holds, but the upper endpoint 0.652 is exceeded at $k=16$ by
$1.2\cdot10^{-4}$.

Read as rounded extremes, the sentence would be acceptable. The paper, however, treats such numbers as bounds:
- §1.6 lists F6, "a numerical bound reads $r_\Delta/n\le0.802$, not $0.80$";
- revision 1 itself rejected "at most 1.14" because $1.1416>1.14$.

Under that reading, "between $0.606\sqrt{k/n}$ and $0.652\sqrt{k/n}$" is false at $k=16$, and 0.653 makes it true. My R1 used 0.60
and 0.66 for this reason; either version is fine.

### (a) My fixes

R2, R3, R4, R5a and R5b are in place exactly as I wrote them. R1 is in place in substance except for the upper endpoint above.

### (b) The other changes

**The legend.** The new sentence "and those added in version~2 were checked in the audits of version~2 of this paper" is accurate.
Comparing the `\newinpaper` occurrences in `0540fc73` and `141d1568` shows that version 2 added exactly two ‡ items: the $k=1$ sentence
in §9.4 and the "no conflict with [HI26]" remark in §9.6. This audit confirmed both.

**The rejected "at most" wording.** Not applying the other auditor's "at most" wording is correct. With 1.14 and 1.25 it would be
false, since the stored maxima are 1.1416 and 1.2515. "The largest values found … are 0.96, 1.14, 1.25" is accurate as the roundings of
0.9576, 1.1416 and 1.2515.

### (c) Nothing else changed

Applying the seven replacements listed in `STATUS.md` to `main.tex` of `141d1568` reproduces `main.tex` of `f0f45bf1` byte for byte.
Five lines changed. Each Old string occurred once before the change and does not occur after it.

Between the two commits, `code/` is unchanged. Within `paper/heat-smoothing-real/`, only `main.tex`, `STATUS.md` and the audit files
changed.

### (d) Fresh build

I ran four `pdflatex` passes of the working-tree `main.tex` in a fresh `/tmp` directory:
- each pass exits 0;
- 0 errors and 0 warnings (the only log lines matching "warning" or "rerun" are package information from `infwarerr` and
  `rerunfilecheck`);
- 0 overfull or underfull boxes, no undefined references, no "??" in the text;
- 19 pages, with author "Curated by Paata Ivanisvili".

The fresh PDF has the same size as the working-tree `main.pdf` (550,727 bytes). The two files differ only in CreationDate, ModDate
and `/ID` (74 bytes), and their text dumps are identical.

Once the one-token fix is applied, rebuild and update the md5s of `main.tex` and `main.pdf` in `STATUS.md`. No other change is needed.

## Confirmation of revision 2

Checked: commit `c6395bbc`; `main.tex` md5 `e1f575d0748b636e8ea735d2ed6e4da3` (the working tree is identical to the commit);
working-tree `main.pdf` md5 `60baded17c9e2a3b69ec3b34bc83822a`, 19 pages. No git write command was run, only this report was edited,
and `AUDIT_paper_2_v2.md` and `code_audit2_v2/` were not opened.

### Verdict: PASS

**The single token changed.** `git diff f0f45bf1 c6395bbc -- paper/heat-smoothing-real/main.tex` changes one line, and on that line
only `$0.652\sqrt{k/n}$` becomes `$0.653\sqrt{k/n}$`. Applying this one replacement to `main.tex` of `f0f45bf1` reproduces `main.tex` of
`c6395bbc` byte for byte. The Old string occurred once before the change and does not occur after it.

**The new range is correct.** The sentence now reads "between $0.606\sqrt{k/n}$ and $0.653\sqrt{k/n}$". The stored values run from
0.6060003 at $k=4$ to 0.6521179 at $k=16$, so both endpoints hold as bounds.

**Nothing else changed.** Between the two commits, `code/` is unchanged. Within `paper/heat-smoothing-real/`, only `main.tex`,
`STATUS.md` and the audit files changed.

**Fresh build.** I ran four `pdflatex` passes of the working-tree `main.tex` in a fresh `/tmp` directory:
- each pass exits 0;
- 0 errors and 0 warnings (the only matching log lines are package information from `infwarerr` and `rerunfilecheck`);
- 0 overfull or underfull boxes, no undefined references, no "??" in the text;
- 19 pages, with author "Curated by Paata Ivanisvili".

The fresh PDF has the same size as the working-tree `main.pdf` (550,727 bytes). The two files differ only in CreationDate, ModDate
and `/ID` (74 bytes), and their text dumps are identical. The working-tree PDF shows the new endpoint 0.653.

Both of this audit's confirmations are now complete, and I have no further fixes.
