# Paper audit 2, version 6 — `paper/reflectionless-products/`

**Audited files**

- `main.tex`, md5 `75687543f9021192f3158b7f7343d3bc` (2,613 lines; working tree, equal to commit `3579d589`).
- `main.pdf`, md5 `a8ac31079f5dcae30f5a81e14b99e198` (72 pages).
- `STATUS.md`, section "Version 6" (lines 1–181; file md5 `3e543d51c9e57313ac4ea716c47bb300`).
- The ten new files in `code/` from commit `3579d589`.

**Compared with**

- v5 FINAL: commit `148e3a06`, `main.tex` md5 `ce1c6aa0f39aae3e04a93f6739b1ef55`, taken from git.
- The verified record in `targets/reflectionless-products/`:
  - `AUDIT.md`, md5 `67253bdd76fbfadef478d207aae01166`: the sixth-pass verdict and its addendum;
  - `constructor_F.md`, `4c3d5e23364d2cbc956162adcf27555a`;
  - `audit_hostile_F.md`, `959e59e100a20fb7d009eee094ab256f`;
  - `blind_statements_F.md`, `c433c9a715a5fa4e2ffc84d25ca8c28a`;
  - `blind_reconstruction_F.md`, `73ec1a288fd393df0b38160ff208d953`;
  - `blind_statements_F2.md`, `09e8765ad44eff7e558ef20c6e39ecbb`;
  - `blind_reconstruction_F2.md`, `5cfbf7c3ca524fb8cd2a6e141df2e879`;
  - the directories `code_F/`, `code_hostile_F/`, `code_blind_F/` and `code_blind_F2/`.
- `targets/ROLES.md`, md5 `75d172d33b685f923181b853a76e43d5`.

**Scripts**

- `code_audit2_v6/check_fixes.py` (md5 `27ebf9cd4da127915d800450a5b7f412`), with output `code_audit2_v6/check_fixes_output.txt`
  (md5 `d28fe4e81cf2847a83896150147a6bac`; deterministic, about 7 s).
- It checks that each Old string below occurs once and each New string zero times. It builds copies with the replacements
  applied, and it does the arithmetic on stored outputs that the fixes rely on.
- There is no new numerical computation. The five new scripts in `code/` were only rerun, unchanged, in a fresh `/tmp` copy.

**Independence and hygiene**

- The other auditor's report and folder were not opened.
- No git write command was run.
- Only this file and `code_audit2_v6/` were written. All builds and reruns took place in fresh `/tmp` directories.

## Verdict: PASS WITH FIXES

Section 13 is a correct and self-contained proof of Theorem IP and its corollaries. I re-derived every inequality and constant.

- The rest of the paper is consistent with Theorem IP.
- §1.11 and the markers agree with the coordinator's sixth-pass verdict and addendum.
- The audit's fixes F1–F4 are in.
- The two new bibliography entries are exact.
- The build is clean and reproduces the stored PDF byte for byte.
- The stored outputs reproduce.

Two sentences need correcting. Neither affects a proof.

1. In §1.8, the dependence of the constant $C_1$ in the gap bound is misstated for an atom at $p\ne0$.
2. In §14.3(q), margins of a sharper inequality are attributed to Lemma 13.2(b).

## Required fixes (exact Old → New; each Old occurs exactly once in `main.tex`)

`check_fixes.py` applies both pairs, and separately both pairs together with the five optional pairs. Each copy builds in four
pdflatex passes with 0 errors, 0 warnings, 0 undefined references, 0 overfull or underfull boxes, no "??" and 72 pages.

### R1. §1.8, line 477: what $C_1$ depends on for an atom at $p$

§1.8 fixes $c$ as the value of the field of $\nu$ on its support (line 439). Remark 13.10 is stated for an atom at $0$, with
$C_1=|c|+C_F$ from (13.1). An atom at $p$ is reduced to that case by the translate $\nu(\cdot+p)$, as in the proof of
Theorem IP (line 2284).

The field (1.3) (line 114) is normalized at $0$, so a translation changes its value on the support:

$$W_{\nu(\cdot+p)}(t)=W_\nu(t+p)+D_p,\qquad D_p=\int\big[k(-\sigma)\mathbf 1_{\{|\sigma|>1\}}-k(p-\sigma)\mathbf 1_{\{|\sigma-p|>1\}}\big]\,d\nu(\sigma).$$

The constant of the remark for this atom is therefore $|c+D_p|+C_F(\nu(\cdot+p))$. When $|p|>1$, the atom itself contributes
$w\,k(-p)$ to $D_p$. So, with $c$ the value for $\nu$, $C_1$ also depends on $\nu$ inside $[p-\frac12,p+\frac12]$.

The stored outputs show that $c$ moves under translation (`check_fixes_output.txt` 3(c), from
`code/check_block_balance_output.txt`):

- the measures of Theorem C are symmetric about their atom at $0$, so $c=0$, and the four untranslated cases there give $c=0$
  to 12 digits;
- the translate by $0.37$ of the measure with $\beta=0.5$, $\delta=\frac14$ has $c=-0.1372$.

For the atom of this translate at $p=0.37$, the measure $\nu(\cdot+p)$ seen by Remark 13.10 has the value $0$, but line 477 takes
$|c|=0.137$. The gaps in this example are longer than $\frac18$, so it shows only the shift of $c$, which is the point at issue.

- Old: `and $C_1$ depends only on $\beta$, $c$ and $\nu$ outside $[p-\frac12,p+\frac12]$ (Remark~\ref{rem:gapbound}).`
- New: `and $C_1$ depends only on $\beta$, on $\nu$ outside $[p-\frac12,p+\frac12]$ and on the value of the field of the translate $\nu(\cdot+p)$ on its support (Remark~\ref{rem:gapbound}, applied to this translate, whose atom is at $0$).`

Equivalent alternative: state the sentence for an atom at $0$ and a gap $(0,g)$, with $N_0=\int_{(0,1/2]}\tau^{-\beta}d\nu$, exactly
as in Remark 13.10, and add that a translation reduces every atom to this case but changes $c$. Remark 13.10 itself
(line 2358) is correct as it stands.

### R2. §14.3 item (q), line 2510: the margins quoted for `check_window_thmJ.py`

The script does not check Lemma 13.2(b) with $C_1=|c|+C_F$. It checks the signed form $\Psi(r)\ge r^{-\beta}-(c+C_F)$:

- docstring line 13, and the reported quantity at line 88: "min over grid of Psi(r) - (r^-b - c - C_F)";
- this is blind F's Lemma 1(b), with $C_1^\circ=c+C_F$ (`blind_reconstruction_F.md`, lines 77 and 287);
- `STATUS.md` notes that the blind used the signed constant (Version 6, "Proof details new in the paper", item 2).

For the Theorem J measures, $c$ lies between $-4.51$ and $-16.77$, so $c+C_F<|c|+C_F$. The margins of Lemma 13.2(b) as stated in
the paper exceed the quoted ones by $2|c|$: they run from $10.2$ to $46.8$, not from $1.20$ to $13.3$ (`check_fixes_output.txt` 3(a)).

As written, the sentence also sits badly with Remark 13.12, which says that in these configurations Lemma 13.2(b) holds with a
large margin. That is true for the paper's $C_1$. The fix keeps the stored numbers and says what they measure.

- Old: `Lemma~\ref{lem:window}(b) holds on a grid of $20$ points of $(g,\frac14]$ with minimal margins between $1.20$ and $13.3$;`
- New: `Lemma~\ref{lem:window}(b) holds on a grid of $20$ points of $(g,\frac14]$ even with $C_1=|c|+C_F$ replaced by the smaller $c+C_F$ (here $c<0$), with minimal margins in this sharper form between $1.20$ and $13.3$;`

The other three scripts with a Lemma 13.2(b) margin are consistent with item (q) as written:

- `check_window.py` and `check_hostile_F.py` use $|c|$;
- the lattices of `check_window_lattice.py` have $c=0$;
- for `check_block_balance.py`, item (q) states its constant, the maximum of $|F-c|$.

## Optional suggestions (not required)

### O1. Line 506: what the first blind reconstruction was given

The first sentence of Corollary AC′ also says that the atoms are exactly the isolated points. Blind F's R2(a)
(`blind_statements_F.md`, lines 18–19) does not contain this, although it follows at once from R1. The constructor and the audit
had it (`audit_hostile_F.md`, line 24).

- Old: `the first statement of Corollary~\ref{cor:ACp} together with`
- New: `the statement of Corollary~\ref{cor:ACp} that no atom lies in the interior of the support, together with`

### O2. Line 510: the definition of ‡

"Made in writing this version" does not fit the three ‡ marks that come from earlier versions: lines 1160, 1972 and 2062, which
are v5 lines 1113, 1925 and 2015. The wording is inherited from v5.

- Old: `\newinpaper\ marks an addition made in writing this version that neither check saw;`
- New: `\newinpaper\ marks an addition made in writing up a pass that neither check of that pass saw;`

### O3. Line 2230: "the same … in both blind reconstructions"

The second blind reconstruction has the same structure but different radii:

- it uses the near field $U=[p-1,p+1]$ and blocks in $[p-\frac12,p+\frac12]$ (`blind_reconstruction_F2.md`, lines 53 and 129);
- the paper uses $[-\frac12,\frac12]$ and windows in $(0,\frac14]$.

Line 506, which compares the write-up with blind F only, is accurate.

- Old: `the decomposition of the field and the division by the mass of the window are the same in the write-up of the sixth pass and in both blind reconstructions`
- New: `the decomposition of the field and the division by the mass of the window are the same, up to the radii of the windows, in the write-up of the sixth pass and in both blind reconstructions`

### O4. Line 2397: marker on Corollary X″

The mention of Corollary X″ in this sentence was added in v6, and line 2440 writes "\onepass\ Corollary~\ref{cor:Xpp}". This is
optional because v5 named the one-pass Theorem X′ in the same sentence without a marker.

- Old: `and~\ref{thm:IA} and Corollary~\ref{cor:Xpp} describe and construct`
- New: `and~\ref{thm:IA} and \onepass\ Corollary~\ref{cor:Xpp} describe and construct`

### O5. Line 2510: "at least 34.0"

The stored minimum is $33.998$ (`check_hostile_F_output.txt`, part C, $\beta=0.5$, $W_0=0.2$, $N=16$), and the audit's table has
"≥33.9".

- Old: `the margins in Lemma~\ref{lem:window}(b) are at least $34.0$`
- New: `the margins in Lemma~\ref{lem:window}(b) are at least $33.9$`

## Checks performed

### 1. Files

- The md5s of `main.tex`, `main.pdf`, the record files and the ten new code files agree with `STATUS.md`.
- Each code file is identical to its source in `code_F/`, `code_hostile_F/`, `code_blind_F/` or `code_blind_F2/`;
  `check_block_balance.out` was renamed to `check_block_balance_output.txt`.

### 2. Section 13 as a self-contained proof, read line by line

**(13.1), $C_F$.**

- For $\frac12<|\tau|\le2$ and $q\in[0,\frac14]$: $|q-\tau|\ge\frac14$, so $|k(q-\tau)|\le4^\beta$, and $|k(-\tau)\mathbf 1_{\{|\tau|>1\}}|\le1$.
- For $|\tau|>2$: every intermediate $\xi$ has $|\xi|\ge|\tau|/2$, so the mean value theorem gives
  $|k(q-\tau)-k(-\tau)|\le q\beta(|\tau|/2)^{-1-\beta}\le\beta2^{\beta-1}|\tau|^{-1-\beta}$.
- $C_F<\infty$ by local finiteness and restricted growth, and it depends only on $\beta$ and on $\nu$ outside $[-\frac12,\frac12]$.

**Lemma 13.2.**

- The exceptional set is $\nu$-null by Lemma pointwise: admissibility and $W_\nu=c$ hold off it.
- The partition $\{0\}$, $[-\frac12,0)$, $\Omega$, $(r,\frac12]$, $\{|\tau|>\frac12\}$ is correct, and so are the signs of
  $k(q-\tau)$ on each piece and the vanishing of the normalizing term on the first four pieces.
- All terms are finite at an admissible $q$.
- (H1) with $I=[-1,1]$ gives integrability on $\Omega\times\Omega$. Fubini and the antisymmetry give $\int_\Omega S\,d\nu=0$,
  including the diagonal, where $k(0)=0$, when $\Omega$ contains atoms.
- $R_r\ge wr^{-\beta}+S+F-c$ $\nu$-a.e. on $\Omega$, with $S+F-c$ integrable, which gives (a), including $m(r)=0$ and the value $+\infty$.
- $R_r\le\Psi(r)$ on $\Omega$. Part (b) holds when $\Psi(r)=\infty$; otherwise it follows by division by $m(r)>0$.

**Lemma 13.4.**

- Tonelli gives $J(\tau)=\int_a^{\min(\tau,2a)}(\tau-r)^{-\beta}dr$.
- For $a<\tau\le4a$: $J\le(3a)^{1-\beta}/(1-\beta)$, which is where $\beta<1$ is used.
- For $\tau>4a$: $\tau-r>\tau/2$, so $J\le a2^\beta\tau^{-\beta}$.

**Proposition 13.5.**

- $m(r)>0$ on $(a,2a)$ and $2a\le\frac14$, so Lemma 13.2(b) applies.
- Multiplying by $2^\beta a^{\beta-1}$ gives exactly the constants $2^\beta3^{1-\beta}/(1-\beta)$, $4^\beta$ and $2^\beta C_1$ of (13.6).

**Proof of Theorem IP.**

- Translations and $t\mapsto-t$ preserve reflectionlessness, restricted growth and (H1) (Remarks 3.8 and 8.10(a)).
- The one-sided reduction is valid: take the smaller of two radii at which the one-sided masses vanish.
- Dominated convergence applies with bound $4^{-\beta}$ on the finite measure $\nu|_{(0,1/2]}$.
- $\nu((a,4a])\to0$ and $C_1a^\beta\to0$, which contradicts $w>0$.

**The ‡ sentence in $\mathbb R^d$ (line 2286).**

- It follows from Theorem A, the restriction of $m_{d-1}\otimes\nu$ to $\mathbb R^{d-1}\times\{p\}$, and
  $\operatorname{supp}=\mathbb R^{d-1}\times\operatorname{supp}\nu$.
- Hyperplanes that are not horizontal carry no mass, so the abstract's wording is accurate.

**Remark 13.10.**

- $a=g$ is admissible in Proposition 13.5, since $g\in\operatorname{supp}\nu$.
- $(g/\tau)^\beta\ge4^{-\beta}$ on $(g,4g]$, and $4^\beta,2^\beta\le K=8^\beta3^{1-\beta}/(1-\beta)$.
- $N_0<\infty$ by admissibility of the atom, so the lower bound $g\ge(w/(K(N_0+C_1)))^{1/\beta}$ is meaningful; it holds for
  gaps with $g\le g_0=\frac18$.

**§13.2.**

- Corollary AC′: Theorem AC on atom-free open intervals, plus the fact that isolated support points are atoms.
- Corollary M″.
- Corollary V″: no atom at $0$ either.
- Corollary T″: Theorem T(iii) together with Theorem IP.
- Corollary X″: from Theorem X′, with the inherited markers of Theorem X(ii) and (iii).
- Corollary 13.8:
  - $A'=\bar A\setminus A$ is closed and disjoint from $\operatorname{int}\operatorname{supp}\nu$;
  - the singular continuous part lies on $A'$;
  - $\nu|_{A'}=0$ if $A'$ is countable;
  - (d) is as worded after F1.
- Corollary 13.9: the three cases, with the markers.

**Remark 13.11.** Each statement it calls vacuous is vacuous:

- the hypothesis of Proposition TH (a one-sided accumulation at an atom);
- Corollary AC1, which is superseded;
- Theorem R(c), Proposition FAT and the second statement of Corollary M′ (atoms in the interior);
- the hypotheses on atoms in Theorems V′ and X′;
- the endpoints that Corollary T′ misses, which lie in $A'$.

### 3. Consistency of the whole paper

- All 35 ranges that differ from v5 FINAL were read. This includes the keywords (line 57), the abstract (60), the introduction
  (79), lines 278, 380, 408, 418, 428, 434 and 436, §1.8 (438–477), §1.9 (494), §1.10 (497), §1.11 (500–510), §1.12 (513),
  and lines 1294, 1800, 1942, 2164, 2222 and 2225–2366.
- In §14 it includes lines 2371, 2375, 2379, 2381, 2385–2391, 2397, 2403, 2416, 2422 and 2440, items 2492 and 2510, and the
  bibliography.
- A whole-file sweep for "open", "do not know", "not known", "AC-atom" and `prob:full` found no claim that (AC-atom) or
  Problem 1 is still open under (H1).
- The open items that remain are all genuinely open:
  - Problem 1 without (H1);
  - (NS);
  - $W_\nu(b-)=c$ at gap endpoints in $A'$ (Remark 11.13(b), §14);
  - growth rates;
  - periodic mixed examples;
  - the questions beyond products.
- Proposition TH and Corollary AC1 are no longer presented as the state of the art (lines 434, 445 and 2222, and Remark 13.11).
- §14:
  - Problem 1 is retitled "answered under (H1)";
  - (NS) is stated, and its discussion is without the vacuous clause (F3);
  - Problem 4 and the growth paragraph are updated.
- The abstract and the introduction do not overclaim:
  - every new conclusion is "under this condition";
  - the half-space case is stated up to a rigid motion;
  - the open questions now include (NS) and whether (H1) can be removed, also for full support.
- In §1.8, the statement in $\mathbb R^d$ is marked ‡ in Theorem IP and † in Corollaries M″ and V″.

### 4. Verification record against `AUDIT.md`

- Two passes: R1 (Theorem IP), R2(a)–(d) and R3 (with the audit's fix F2), as in the verdict.
- One pass: the ℝ^d form of I.2, I.4 and I.5, as in the verdict. The paper's further † marks are justified because the blind
  had only the line: the half-space form of V″, the second statement of T″, Corollary 13.9 (an audit proposal) and the addition
  to Remark 11.15(b).
- The following match the record:
  - the eight-line disclosure, seen after derivation, and its acceptance;
  - the isolated packet of the second blind reconstruction, which used only Lemma 3.4 (pointwise) and (1.3), derived admissibility
    from (H1), and used a mirror computation for the left side;
  - the addendum's conclusion;
  - "no fatal, serious or moderate".

### 5. The audit's fixes F1–F4

All four are applied:

- F1 in Corollary 13.8(d);
- F2: the explicit lower bound in Remark 13.10;
- F3 in the (NS) discussion;
- F4: the literature search, in §1.9.

### 6. Bibliography

- [CFiP] and [PT] agree with the DOI registration metadata in authors, title, journal, volume, issue, pages and year, and with
  the arXiv listings 1607.08660 and 1502.01483.
- Both are cited (line 494).
- [PT] defines reflectionless measures with "no point masses" and $L^2(\mu)$-boundedness, and notes that growth of order $s$
  follows. This matches the paper's description. [CFiP] matches its abstract.

### 7. Item (q) and Remark 13.12

- Every number in item (q) and Remark 13.12 matches the stored outputs, except for the attribution in R2 and the rounding
  in O5.
- The five scripts were rerun in a fresh `/tmp` copy with one thread:
  - `check_window.py`, `check_window_lattice.py` and `check_window_thmJ.py` produce byte-identical output;
  - `check_block_balance.py` is identical except for the stored trailing blank line and timing lines;
  - `check_hostile_F.py`, run as parts A D, B and C, is identical part by part, apart from the path in the quadrature warnings.
- The timings match the paper:

  | Script | Time | Paper says |
  |---|---|---|
  | `check_window.py` | 0.43 s | under one second |
  | `check_hostile_F.py` | 59 s in total | about a minute |
  | `check_window_thmJ.py` | 83.5 s | under 90 seconds |
  | `check_window_lattice.py` | 0.43 s | under one second |
  | `check_block_balance.py` | 24.6 s | about 25 seconds |

### 8. Formalities

- The author line is exactly as required in `\author` (line 53) and `pdfauthor` (line 5), and pdfinfo shows the same.
- There is no affiliation, address or e-mail.
- The required acknowledgment sentence occurs exactly once in `main.tex` (line 2514) and once in the pdftotext output.
- No other company, AI or product names appear in `main.tex`, in the new code files or in the Version 6 section of `STATUS.md`.
- All 23 URLs are `https://doi.org/` links. The bibliography has 31 entries, and arXiv identifiers appear as plain text, not as
  links.

### 9. Build

- Four pdflatex passes were run in a fresh `/tmp` directory with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`.
- 0 errors, 0 LaTeX, package or pdfTeX warnings, no undefined references or citations, and 0 overfull or underfull boxes.
- No "??" appears in the pdftotext output. The PDF has 72 pages, and `main.out` was unchanged on the last pass.
- The rebuilt PDF has md5 `a8ac31079f5dcae30f5a81e14b99e198`, identical to the stored `main.pdf`.

## Confirmation of revision 1

**What was checked**

- Revision 1 is commit `1593aa9d`: `main.tex` md5 `9c8ce8e3147f69194a8a59a2bc0d4460`, `main.pdf` md5
  `e786678a5f3414a9f48ece75f9f53493` (72 pages). The working tree is identical to this commit.
- It was checked against the pre-revision source, commit `3579d589` (`main.tex` md5 `75687543f9021192f3158b7f7343d3bc`), and
  against the list in the top section of `STATUS.md` ("Version 6, revision 1").
- The other auditor's report was not opened. No git write command was run. Only this section was added.

**Verdict: PASS**

### (a) My fixes are applied correctly

- R1 (line 477) and R2 (line 2510) are applied verbatim.
- So are the optional O1 (line 506), O2 (line 510), O3 (line 2230), O4 (line 2397) and O5 (line 2510).
- For each of the seven pairs in `code_audit2_v6/check_fixes.py`, the Old string occurs zero times in the revised `main.tex` and
  the New string exactly once.
- Each sentence reads correctly in context.

### (b) None of the 12 changes introduces an error or overclaim

The word-level diff from `3579d589` to `1593aa9d` consists of exactly the 12 replacements listed in `STATUS.md`, in seven lines:
477, 506, 510, 2230, 2337, 2397 and 2510. Applying my seven pairs to the pre-revision source reproduces the revision except at five
places. These are the other auditor's changes, and each was checked:

- **Line 506, scope of the disclosure.** The new wording is "after its proofs of Theorem IP and of the gap bound had been
  derived". This matches `blind_reconstruction_F.md` §8, which says "after Lemma 1, Lemma 2 and the arguments of §3 and §5 had
  been derived". There §3 proves R1 (Theorem IP) and §5 proves R3 (the gap bound); §4, the consequences R2, is not in the list. The
  new wording is accurate and narrower than "after its own proofs".
- **Line 506, "(Remark~\ref{rem:IPhyp}(a))".** Remark 13.7(a) is the paragraph on where the hypotheses enter; (b) compares with
  Proposition TH. The sentence is now consistent with line 2230.
- **Line 2337, "or of the whole space".**
  - The interior of the support can be all of $\mathbb R$ (Corollary M″: $\nu=b\,m_1$).
  - The components of $\operatorname{int}\operatorname{supp}\nu$ are bounded intervals, half-lines or $\mathbb R$, which
    correspond to slabs, half-spaces or the whole space, as in Corollary 13.8(b).
  - This is a completion, not an overclaim.
- **Line 2510, $7.1\cdot10^{-15}\to7.2\cdot10^{-15}$, twice.**
  - The first stored maximum is $|-7.11\cdot10^{-15}|$ (`check_window_output.txt`, $\beta=0.8$, $r=0.25$).
  - The second is printed to two digits as $7.1\cdot10^{-15}$ (`check_hostile_F_output.txt`, part A, $\beta=0.8$,
    $\delta=\frac14$, $r=0.25$).
  - $7.2\cdot10^{-15}$ is a valid upper bound for both. The old value $7.1\cdot10^{-15}$ was not one for the first.

The added text contains no company, AI or product names and no URLs.

### (c) The build is clean

- Four pdflatex passes were run in the fresh directory `/tmp/refl_audit2_v6_rev1_build_1796930036`, with
  `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`.
- 0 errors, 0 warnings, 0 undefined references and 0 overfull or underfull boxes.
- No "??" appears in the pdftotext output. The PDF has 72 pages, and `main.out` was unchanged on the last pass.
- The rebuilt PDF has md5 `e786678a5f3414a9f48ece75f9f53493`, identical to the committed `main.pdf`.
- pdfinfo shows Author 'Curated by Paata Ivanisvili', with Creator and Producer empty.
- The required acknowledgment sentence occurs once.
