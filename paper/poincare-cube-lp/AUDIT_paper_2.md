# Paper audit 2: `paper/poincare-cube-lp/`, version 1 (N205)

**What was audited:**
- source commit `e100fb9b`;
- `main.tex`, md5 `8744af80e829ceb08eaff1d390039bec`;
- `main.pdf`, md5 `ec8e0663480abf8276977b5604a3ba48`. It is in the working tree, not committed.

Both checksums were confirmed before and after the audit.

**Method:** independent. I did not read any other auditor's report. I read the paper first, as a referee would. Before reading each
proof I derived its key steps myself. Only then did I compare with `targets/poincare-cube-lp/AUDIT.md`, `constructor_A.md`,
`audit_hostile_A.md`, `blind_reconstruction_A.md` and `STATUS.md`.

**Files:** scratch code and outputs are in `code_audit2/`. Reruns of the paper's scripts were done in `/tmp/audit2_run/`, and the
build in `/tmp/audit2_build/`.

## Verdict: PASS WITH FIXES

The mathematics is correct:
- Every proof checks line by line: Theorems A and B, Propositions D and E, Corollary F, Appendix A, and the inequality
  $s_ps_{p'}\le1$.
- Every certified computation reproduces bit for bit.
- An independent re-implementation of the Theorem C(a) certificate agrees with it to all printed digits.

There are four required fixes, all local text corrections:
- one wrong table entry;
- one missing hypothesis in a quoted theorem;
- one wrong digit string;
- one sentence that, read literally, answers the open problem.

None affects a proof.

## Required fixes

Each "old" string below occurs exactly once in `main.tex`; this was checked with `str.count`.

### R1. Table 2 (`tab:U`), row $p=1$, column $2^{-1/p}\frac2\pi$

**Problem.** At $p=1$ this column is $2^{-1}\cdot\frac2\pi=\frac1\pi=0.3183098\ldots$, which rounds down to $0.31830$. The table prints
$0.63661$, which is $2/\pi$. That value belongs only in the last column, where it is correct: $\kappa_1=T_1\ge2/\pi$, as in
(`eq:lower`) and the caption.

**Old:**
```
$1$ & $0.88317$ & $n=1000$, $p=1.02$ & -- & $0.63661$ & $0.63661$\\
```
**New:**
```
$1$ & $0.88317$ & $n=1000$, $p=1.02$ & -- & $0.31830$ & $0.63661$\\
```

**Evidence.** `code_audit2/a2_tableU_arb.txt` recomputes every entry of Table 2 in ball arithmetic. This cell is the only mismatch.

### R2. §1.2, "Davis' constant": the hypothesis of Davis' lower estimate is missing

**Problem.** INV18 (4) reads $s_q\|T^{1/2}\|_q\le\|B_T\|_q$, $q\ge2$, $\|T^{1/2}\|_q<\infty$. Without the finiteness hypothesis the
inequality is false. For example, if $\tau$ is the hitting time of $1$, then $B_\tau=1$ but $\mathbb E\tau^{1/2}=\infty$.

**Old:**
```
Davis' estimate $s_q\|\tau^{1/2}\|_q\le\|B_\tau\|_q$ with $q=p'\ge2$ \cite[(4) and \S2]{INV18}.
```
**New:**
```
Davis' estimate $s_q\|\tau^{1/2}\|_q\le\|B_\tau\|_q$ with $q=p'\ge2$, for stopping times with $\|\tau^{1/2}\|_q<\infty$ \cite[(4) and \S2]{INV18}.
```

The upper estimate (5) is quoted exactly as in INV18, with $0<p\le2$, any stopping time, and sharpness.

### R3. §7.1, line 492: wrong digits of the second-order constant

**Problem.** The limit is $L=\sigma+\sigma^2-s''(2)=0.1187789252\ldots$. Richardson extrapolation of the ratio at
$\delta=10^{-3},\dots,10^{-7}$ and the direct formula with $s''(2)=0.12872991740\ldots$ agree to 12 digits
(`code_audit2/a2_second_order.txt`). Everywhere else in the paper "$\ldots$" means truncation: $\sigma=0.20534\ldots$,
$2\log_2\frac32=1.16992\ldots$, $2/\pi=0.63661\ldots$. Read that way, "$0.1188\ldots$" is wrong.

**Old:**
```
$(1/s_p-s_{p'})/\delta^2\to0.1188\ldots$
```
**New:**
```
$(1/s_p-s_{p'})/\delta^2\to0.11877\ldots$
```

### R4. §1.3, after Theorem B, line 128: a sentence that literally settles Problem 1.9

**Problem.** "So $p_n$ must depend on $n$" says that no single $p_0$ is admissible for every $n$. That is a negative answer to
Problem 1.9, which the paper rightly leaves open: if Problem 1.9 has a positive answer, $p_n\equiv p_0$ works. What is proved is
weaker:
- for $n=1$, every $p\in(1,2)$ is admissible;
- for $n\ge4000$, every admissible $p_n$ exceeds $1.1122$.

So only the infimum of the admissible $p_n$ is known to depend on $n$.

**Old:**
```
so $p_n$ must depend on $n$.
```
**New:**
```
so the infimum of the admissible $p_n$ depends on $n$.
```

## Optional suggestions

- **O1. Problem 1.9 (§1.5).** As literally stated, "Is $\sup_np_n<2$?" depends on which admissible $p_n$ is chosen. The
  "Equivalently, …" clause is correct and fixes the meaning, but the first sentence could read: old `Is $\sup_np_n<2$?`, new
  `Can the $p_n$ of Theorem~\ref{thmB} be chosen with $\sup_np_n<2$?`. In the same spirit, §8 could change
  `and with $p_n$ increasing to $p_*$` to `and with the infimum of the admissible $p_n$ increasing to $p_*$`.
- **O2. Table 2 could use $f_*$ for $p\ge1.04$.** The Theorem C(a) function $f_*$ on $\Omega_{20001}$ beats the stored $n\le4000$
  functions there. My 30-digit interval values at the exact decimal $p$, rounded up, compare with the table as follows:

  | $p$ | $f_*$ bound | table |
  |---|---|---|
  | 1.04 | 0.93212 | 0.93460 |
  | 1.06 | 0.95036 | 0.95743 |
  | 1.08 | 0.96852 | 0.97333 |
  | 1.1 | 0.98662 | 0.98877 |
  | 1.104 | 0.99023 | 0.99250 |
  | 1.107 | 0.99294 | 0.99523 |
  | 1.109 | 0.99474 | 0.99702 |
  | 1.11 | 0.99564 | 0.99790 |
  | 1.111 | 0.99654 | 0.99877 |
  | 1.1122 | 0.99762 | 0.99981 |

  The values are in `code_audit2/a2_certC_a_iv.txt`. The paper already says this for $[1.110,1.112]$ ($\kappa_p\le0.99764$). Using
  $f_*$ in the table, or one sentence noting that it is better from $p=1.04$ on, would remove the apparent tension between
  "$U(1.1122)=0.99981$" and the stronger bound the paper itself proves. If adopted, regenerate the values with the paper's own
  pipeline (`r5_certify.py`).
- **O3. Evidence for the R3 value.** The paper cites `check_A1.txt` for the second-order limit, but that file lists only the
  ratios at $\delta\ge10^{-4}$. Consider adding the extrapolated limit, for example from `code_audit2/a2_second_order.py`, to
  `code/`.
- **O4. Typesetting.** The build has one overfull `\vbox` of 3.27pt on page 1 and eight underfull hboxes. All are cosmetic and
  already recorded in `STATUS.md`.

## What was checked

### 1. Theorem A, including the new gain (‡)
- **Independent derivation.** I derived the bound before reading the proof. Write $g=a(x')+x_1b(x')$, so that
  $f=x_1+g$ has $D_1f=x_1(1+b)$. Pointwise, $|b|\le\eta$ and the transverse gradient is controlled. The dictator term comes
  from concavity of $y\mapsto y^{p/2}$, which gives $W_1=\frac p2(1+\eta)^{-\delta}$. The denominator term comes from the binomial
  series (Lemma 2.2), which gives
  $W_2=(1-\eta)^{-\delta}[\frac{p(p-1)}2+\frac{\delta\eta^2}{6(1-\eta^2)}]$. Poincaré on $\Omega_{n-1}$ closes the argument. My
  derivation matches the paper's.
- **The gain.** At $\eta=\frac13$, $(1-\eta)^\delta(W_1-W_2)\ge\delta(\frac{1-\log2}2-\frac1{48})=0.132593\,\delta>\delta/8$. So
  $\Phi_p(x_1+g)\ge\frac{2-p}8\mathbb Eg^2$. The case $\eta=\frac12$, $p\le\frac32$, uses the tangent-line and concavity argument
  with $q(1)=0.0745$ and $q(\frac32)=0.0302$; it checks.
- **Remarks.** Remark 3.4 checks: $\eta<0.4457\ldots$ as $p\to2$, and the limit $p\approx1.70$. So do the second variation of
  Remark 3.5 and the closed form $\Gamma$ of Remark 3.6.
- **Numerics** (`a2_thmA_gain.txt`):
  - on a grid of $(p,\eta\le\frac13)$, $\min(W_1-W_2)/\delta=0.286$, against the required $>1/8$;
  - random admissible $g$ for $n\le6$: all margins positive;
  - adversarial Nelder–Mead: $\min\Phi_p/(\delta\,\mathbb Eg^2)\approx0.51$, above $1/8$.

### 2. Theorem B
I checked every case of the compactness argument ($\delta_k\downarrow0$, $\mathbb Ef_k^2=1$):
- the joint continuity of $\partial_p\Phi_p$;
- Case 1a, the non-dictator affine limit: Lemma 4.1 by Jensen, its equality cases, and the mean value theorem;
- Case 1b, the dictator limit: Theorem A with radius $\frac13$, uniform in $p$, plus scale invariance;
- Case 2, the constant limit: the Taylor bound, $Q_2(h^*)\le1$ forcing $|\nabla h^*|\equiv1$, and
  $\partial_p\log Q_p|_{p=2}=\log2-\frac32=-0.80685<-0.8$.

The fixed-dimension statement is correct. The remarks on $p_n$ ($n=1$; $n\ge1000$, $4000$ and $20001$) are correct except for the
wording in R4.

### 3. Theorem C
- **Reruns.** I reran `r5_certify.py` (twice), `cert_upper.py` (all commands), `cert_table_exact.py`, `cert_table.py` and
  `check_A5.py` from `code/`. The outputs are identical to the stored ones apart from timing lines.
- **Rigor of the method:**
  - exact rationals are converted to arb balls (160 bits) or `mpmath.iv` intervals with outward rounding;
  - the enclosures $N^+$ and $D^-$ are monotone in $p$ ($c\,y^t$ is monotone for $c\ge0$, $y>0$);
  - $N^+<D^-$ forces $D>0$;
  - the cover is complete, and the binary64 issue at $1.1122$ is handled because `float(1.1122)` exceeds $1.1122$.
- **Independent re-certification of (a)** (`a2_certC_a_iv.py`), with my own code:
  - 30-digit `mpmath.iv`, over all 20002 levels, without the symmetry reduction;
  - the level formula was checked against brute force on odd $n=5,7,9$;
  - $\mathbb Ef_*=0$ exactly, $G_k\ne0$ exactly on levels 9886..10115, and $|F|\ne1$ exactly on 9887..10114;
  - all 57 intervals certify, with smallest gap $0.002251593098173311$ on $[1.11,1.112]$, matching the paper's
    $0.0022515930981733$, $0.855293104283$ and $0.857544697380$.
- **The new numbers (‡):**
  - on $[1.11,1.112]$, $R_p(f_*)\le0.997374372$, giving the paper's $\le0.997375$, and $\kappa_p\le0.997638512$, giving the
    paper's $\le0.99764$;
  - $U(1.1122)=0.999808226895$ (from $n=4000$, $p=1.113$), which rounds up to $0.99981$;
  - every other $U$, test function, $s_{p'}$ and lower bound in Table 2 matches, apart from R1.

### 4. Proposition D, Proposition E and the remarks
- **Proposition D:**
  - the implicit function theorem step;
  - the Wronskian identity $(e^{-x^2/2}(M'u-Mu'))'=-e^{-x^2/2}(1-x^2)^2$;
  - $I_{k+2}=(k+1)I_k-e^{-1/2}$;
  - $M(1)=-(e^{1/2}I_0-1)=-0.410686134642448\ldots$, so $s'(2)=-\sigma$ with $\sigma=0.2053430673212239988454\ldots$;
  - $p'-2=\delta/(1-\delta)$.

  Numerically, $(1-s_{p'})/\delta\to\sigma$ and $(1-\sqrt{2/p'})/\delta\to\frac14$ (`a2_propD_E.txt`).
- **Proposition E.** Conditions (E1)–(E3) give a supermartingale along Rademacher martingales, and the Shepp-type test gives the
  bound $\kappa\le1/s_p$. The Appendix A proof is checked in full. Step (c) uses:
  - the variance of the exit time, $\frac23h^4$;
  - Doob's inequality for $\sup_k|T^h_k-kh^2|$;
  - $h^2\sigma_h\to\tau\wedge T$, via strict crossing just after $\tau$ (Blumenthal 0–1) and strict interior before $\tau$;
  - $\tau\ne T$ almost surely;
  - uniform integrability of $|X^h_{\sigma_h}|^p$ through boundedness in $L^{2/p}$.

  Steps (a), (b) and (d) are also correct. Davis' theorem is quoted correctly in (5); for (4), see R2.
- **Credit to INV18 §3.2.** The verbatim quote "will definitely give some estimate for the square function but not the sharp
  one" is exact, and (29) $\Rightarrow$ (25) is as stated. The "not claimed as new" wording is appropriate.
- **$s_ps_{p'}\le1$ (‡).**
  - INV18 Lemma 2.2 with $\alpha=p'$ and $\beta=p$ gives $C=\frac{p'-1}{(p')^p}$ in (16), with equality at $y=0$, so $M(0,0)=0$.
  - The case $b=0$ of (17) is (E1). Proposition E then gives $s_{p'}\le1/s_p$.
  - Grid maximum: $s_ps_{p'}=0.999997<1$ on $p\in[1.005,1.995]$.
  - The values $0.585$, $0.945$ and $0.9987$ check.
- **Lower bound at $p=1$.**
  - $\kappa_1=T_1$: taking $\mathbb Ef=0$ gives $\kappa_1\le T_1$, and the triangle inequality gives $\kappa_1\ge T_1$.
  - $T_1\ge2/\pi=0.6366197\ldots$, rounded down to $0.63661$, is correct.
  - The neighbouring cell is wrong; see R1.
- **Corollary F and Remark 7.1.** Kahn–Park Theorem 1.1 is quoted exactly (checked against arXiv:1909.04274). The deduction holds
  ($|\nabla f|^2=h_A$ or $h_{A^c}$, $h^\beta$ is monotone in $\beta$ on the integers, and $4\mu(1-\mu)\ge1-|1-2\mu|^p$), and
  $2\log_2\frac32=1.16992\ldots$.

### 5. Appendix A, step (c)
Correct; see item 4. It agrees with the blind reconstruction's R4 step (c), and the paper's write-up is complete.

### 6. Scope
- The abstract and §1 claim exactly what is proved.
- Theorem C is a rigorous computer-assisted proof.
- Proposition E is credited as implicit in INV18.
- §8 is labelled as numerical evidence and a guess ("This is evidence, not proof"; "We state this only as a guess").
- (Q1) and (Q2) match the N205 problem sheet. Problem 1.9 and its "Equivalently" clause are correct. Problem 8.1 (the Gaussian
  version) is a necessary condition for a positive answer, as stated.
- The only literal overclaim is R4.
- The numbers in §5.3 and §8 match the stored logs: 1.0063, 0.99975, 0.99735, 0.99700, 0.9966; the Gaussian values 0.9837,
  0.9944, 0.99943, 1.0043; $p_*\approx1.1156$; the Davis ratio 1.054; and $p\lesssim0.83$ in the Boolean case.

### 7. Bibliography
Checked against Crossref and arXiv (`a2_bib_crossref.txt`) and the source texts:

| entry | source data | check |
|---|---|---|
| DIR26 | Adv. Math. **503** (2026), 111264 | DOI matches |
| DIRX26 | arXiv:2602.20462 | title matches |
| INV17 | C. R. Math. **355** (2017), no. 10, 1072–1076 | matches |
| INV18 | Discrete Anal. 2018:1 | DOI 10.19086/da.3113 |
| BG99 | PTRF **114** (1999), no. 2, 245–277 | matches |
| BELP08 | PTRF **141** (2008), no. 3–4, 569–602 | matches |
| Dav76 | Duke **43** (1976), no. 4, 697–704 | matches |
| KP20 | PAMS **148** (2020), no. 10, 4213–4224 | matches |
| Led96 | LNM **1648**, 165–294 | matches |
| Tal93 | GAFA **3** (1993), no. 3, 295–314 | title, including "theorem", matches |

Theorem and equation numbers also match:
- INV18: Thm 1.1; (3), (4), (5), (6), (7), (16), (17), (25), (29), (41), (43), (47), (48); Lemma 2.2, Cor. 2.3,
  Lemmas A.1, A.2; §§1, 2, 3.2, 3.5.1.
- INV17: Thm 1.1, and the quote on p. 1075 is verbatim with [9], [2], [1].
- Others: DIR Thm 1.10, DIRX Thm 1.3, KP Thm 1.1, DLMF (13.7.1).

### 8. Formalities
- **Author line:** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. `pdfinfo`
  shows Author "Curated by Paata Ivanisvili" with empty Creator and Producer.
- **Acknowledgment:** exactly "This work was done with Grok Bot and Cursor agents."
- **Company names:** none, apart from the publisher name "Springer" in [Led96], which is standard bibliographic house style used by
  other final papers in the repository.
- **Clean build** in `/tmp/audit2_build/` (copy of `main.tex`, three passes of `pdflatex`):
  - exit code 0 on every pass;
  - no warnings, no undefined references or citations;
  - 14 pages;
  - the text extracted with `pdftotext` is identical to that of the supplied `main.pdf`.

## Comparison with the permitted documents
I compared only after the independent pass.
- The paper applies the hostile audit's fixes S1, F2.1–F2.3, F3.1, F4.2, F5.1, F6.1 and F6.2 correctly; for example,
  $\eta_*=0.431280860644\ldots$ appears on line 327. F4.1 and F4.3 are moot, because the paper uses its own labels and the blind
  reconstruction's proof of step (c).
- In applying F6.3 (lower bound at $p=1$), the value $2/\pi$ was also written into the separate $2^{-1/p}\frac2\pi$ column (R1).
- The hostile audit wrote "$\to0.1188$" as a rounded value; the paper turned it into the truncation "$0.1188\ldots$" (R3).
- The blind reconstruction states Davis' lower estimate with the hypothesis $\|\tau^{1/2}\|_q<\infty$, which the paper dropped
  (R2). Its R4 step (c) agrees with Appendix A.
- `AUDIT.md` gives VERIFIED and N205 PARTIAL (modest). The paper is consistent with that: it does not claim to solve N205.

## Outside the paper (for the coordinator)
`problems/N205-sharp-constant-in-the-l-p-poincar-inequality-on/problem.tex` has two structural defects:
- A copy of the "Our progress" section is pasted into the middle of the DIRX quote ("it is still open to determine the
  sharp\section{Our progress}…ued $f$''").
- A stale "Our progress: No progress yet." section remains below it.

This audit did not edit it.

## Files in `code_audit2/`
All are scripts or text outputs, run with `python3 -B`:

| file | contents |
|---|---|
| `a2_certC_a_iv.py` / `.txt` | independent re-certification of Theorem C(a); new numbers; $f_*$ point bounds |
| `a2_tableU_arb.py` / `.txt` | arb recomputation of all of Table 2 (R1) |
| `a2_thmA_gain.py` / `.txt` | Theorem A gain constant; grid, random and adversarial tests |
| `a2_propD_E.py` / `.txt` | $\sigma$, $M(1)$, $s'(2)$; $s_ps_{p'}\le1$ on a grid; first-order checks |
| `a2_second_order.py` / `.txt` | the second-order limit $0.1187789252\ldots$ (R3) |
| `a2_bib_crossref.py` / `.txt` | bibliographic metadata from Crossref and arXiv |

## Confirmation round (revision 1)

**What was audited:**
- source commit `e90500ca`;
- `main.tex`, md5 `9495575877e7d4d8e362222d6af3d6a2`, identical to the committed file;
- `main.pdf`, md5 `6fc59e6db4461511a7554f354b3eb377`.

Both checksums were confirmed.

### Verdict: PASS

**1. My required fixes are resolved.** R1–R4 are applied verbatim, with exactly the new texts above:
- R1: Table 2, row $p=1$, now shows $0.31830$ in the $2^{-1/p}\frac2\pi$ column and $0.63661$ in the lower-bound column.
- R2: §1.2 now reads "with $q=p'\ge2$, for stopping times with $\|\tau^{1/2}\|_q<\infty$ \cite[(4) and \S2]{INV18}".
- R3: §7.1 now reads "$\to0.11877\ldots$".
- R4: after Theorem B, the text now reads "so the infimum of the admissible $p_n$ depends on $n$."

**2. The other change (§5.3, free levels of $f_*$) is correct.** In `code/r5_cube.py`:
- $m=(n-1)/2$;
- the free values $h_1,\dots,h_K$ sit on the levels $m+1,\dots,m+K$, with $F(k)=1$ for $k>m+K$;
- $K=\lceil T\sqrt n/2\rceil$, and $T=1.6$ in the logged runs (`r5_exploration_output.txt`, line 13).

So there are $K=\lceil0.8\sqrt n\rceil$ free levels, $\frac{n+1}2\le k\le\frac{n-1}2+\lceil0.8\sqrt n\rceil$, with $F=1$ above them, as
the new text says. The logged values of $K$ are 26, 51, 114 and 161 for $n=1001$, 4001, 20001 and 40001; all equal
$\lceil0.8\sqrt n\rceil$.

For $n=20001$:
- `r5_F_n20001.txt` has exactly $114$ entries; the last is $0.999986\ne1$, at level $10114$;
- $F=1$ from level $10115$ on, matching my earlier finding (`a2_certC_a_iv.txt`) that $|F|\ne1$ exactly on levels 9887..10114.

At the first saturated level, $(2k-n)/\sqrt n=(2K+1)/\sqrt n$, which equals $1.675$, $1.628$, $1.619$ and $1.615$ for the four $n$.
So "saturates at $(2k-n)/\sqrt n\approx1.6$" is accurate. The old text was indeed false: at $n=20001$, level $10114$ has
$(2k-n)/\sqrt n=1.6051\ge1.6$ but $F\ne1$.

The sentence's other numbers match the log: $1.0063$, $0.99975$, $0.99735$, $0.99700$.

**3. Nothing else changed.** `git diff e100fb9b e90500ca -- paper/poincare-cube-lp/main.tex` has exactly five hunks: R1–R4 and
the §5.3 sentence. `code/` is unchanged, and `REVISIONS.md` lists exactly these five edits.

**4. Clean rebuild** in `/tmp/audit2_build_r1/` (copy of `main.tex`, three passes of `pdflatex`):
- exit code 0 on every pass;
- no warnings, no undefined references or citations;
- the same cosmetic overfull `\vbox` of 3.27pt and eight underfull hboxes as before;
- 14 pages;
- `pdfinfo` shows Author "Curated by Paata Ivanisvili" with empty Creator and Producer;
- the acknowledgment is exact;
- the text extracted with `pdftotext` is identical to that of the supplied `main.pdf`.
