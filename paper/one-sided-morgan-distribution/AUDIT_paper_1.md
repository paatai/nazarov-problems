# Paper audit 1 — paper/one-sided-morgan-distribution (N130), version 1

**Status: PASS WITH FIXES** (final)

Audited files:

- `paper/one-sided-morgan-distribution/main.tex`, md5 c351c37e8c362a52cb99a54e1b48777b (commit a6fac085), 772 lines;
- `paper/one-sided-morgan-distribution/main.pdf` (working tree, not committed), md5 e7927867638357ded574d92a8b932988, 19 pages;
- `paper/one-sided-morgan-distribution/STATUS.md` and `code/` (28 files).

Both md5 values were checked before anything else and again at the end; they match the brief and STATUS.md. Date: 2026-12-10 (UTC).

Read for the record: `targets/one-sided-distribution-uncertainty/AUDIT.md` (coordinator's verdict), `NOTE.md`,
`constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `blind_statements_A.md`, `code_A/`, `code_hostile_A/`,
`code_blind_A/`; for the sources: `data/pdf/P004.txt`, the P004 page image, `data/pdf/arch_paper.tex` (the English file of
[N93]), `catalog/papers/P004.md`, `P005.md`; and, outside the repository, the scan of Dzhrbashyan 1957 (downloaded to /tmp,
md5 302a718a89e0a0053eb3229523e90eab, the same file as the writer's), Demange's memoir (§1.4 and §1.6; the full 98-page
memoir downloaded to /tmp, md5 66866d4a4a7569e26050db7f5221f62c), Havin's survey (§2.2, read online, not stored) and
publisher pages of Havin–Jöricke and Levin.

Scratch folder: `paper/one-sided-morgan-distribution/code_audit1/` (my own scripts and their outputs, §6 below). The paper's
scripts were rerun from copies in /tmp. No git command that writes was run; `main.tex`, `main.pdf`, `STATUS.md`, `code/` and
`targets/` were not modified. I did not open `AUDIT_paper_2.md` or `code_audit2/`.

## Verdict

**PASS WITH FIXES.** I found no mathematical error that changes a theorem. Theorem M (through Theorem 4.3 and Lemma 4.2),
Lemma R, the half-disc kernel (Lemma 2.1), Lemma 4.1, Remarks 4.4–4.6, Theorem 1.3 (including the threshold example for
p ≠ 2), Corollaries 1.4, 1.5, 4.8, 4.9, Propositions 3.1–3.5, 6.1, 7.2, 7.3, Remark 6.2 and Example 6.3 are correct as
stated. The claims agree with the coordinator's verdict, the build is clean, and the formalities are met.

There are **12 required fixes** (F3, F7 and F12 consist of several Old/New pairs):

- F1: the proof of Proposition 7.2 applies Theorem M where only (H1) is available; it must cite Theorem 4.3.
- F2: the last sentence of Example 6.3 says f_X is "covered by Theorem M with the roles exchanged". Neither Theorem M nor
  Corollary 1.4 applies to f_X (it is nonzero, with √(BB′) < π); the sentence should say "consistent with".
- F3–F6 are citation and quotation precision: N93 line numbers, the translation of "не удается", "proved" for a note that
  only announces results, and the half-line in Dzhrbashyan's remark.
- F7: the hedge in Remark 5.2 (Demange) and open-problem item 6 are now resolved; see the coordinator's decisions below.
- F8–F11 are four inaccurate statements in §8 (items 7–10).
- F12: three missing DOIs.

**Dzhrbashyan's half-line.** The remark that closes the proof of Theorem 1 (pp. 10–11 of the scan) assumes
f ∈ L₁(−∞,+∞) and f(t)e^{p(t)} ∈ L₁(**0,+∞**), and then Φ is analytic in the **upper** half-plane. In the original:
"если вместо условия f(t)e^{p(|t|)} ∈ L₁(−∞,+∞) полагать f(t) ∈ L₁(−∞,+∞) и f(t)e^{p(t)} ∈ L₁(0,+∞), то функция Φ(z) будет
аналитической в верхней полуплоскости Im z > 0". Havin's survey agrees: "only on the ray (0, +∞)". The paper's "a half-line"
is correct but imprecise, and the record's "(−∞,0)" is the mirror image. The liminf condition (4) depends on Φ only through
log|Φ(u)Φ(−u)|, so the reflection t ↦ −t carries the remark over to ℝ₋ without change. F6 states this.

**For the coordinator to decide:**

1. **Demange's critical case (F7).** The memoir confirms that Theorem 1.6.5 is stated for 1 < p < 2, with both conditions
   on the positive half-line. After the reflection x ↦ −x, the threshold functions of Theorem 1.3 (1 < p < 2) satisfy
   Demange's conditions (1.32) with ab = sin(π/p). So they are exactly the nonzero examples that Demange writes he does not
   know ("we do not know examples of solutions for ab = sin(π/p)"). N93 has such examples only up to factors e^{o(|x|^q)}
   (l. 2161–2162, 2296–2331). I propose stating the fact in Remark 5.2 and deleting item 6 of §9. Whether this should also
   change "For Theorem 1.3 we make no novelty claim" in §1.5 is the coordinator's call; F7 makes no novelty claim.
2. **Havin–Jöricke pp. 128–137 and Levin, Lectures 24–25,** remain unread; I could not access them either, only tables of
   contents and publisher abstracts. The verdict in `AUDIT.md` asks for this check before publication. The paper states the
   gap honestly (§1.5 "What we could access", §9 item 5).
3. **Accuracy of `r2_extremal` (F9).** For q = 1.25 and |x| ≥ 1 its quadrature is under-resolved, with errors up to 0.22 in
   log|f|. Its own diagnostic shows this: the ratio of |f| to the saddle-point prediction jumps between 0.85 and 1.24, while
   an accurate computation gives ratio 1.000 at x = −3. F9 rewrites item 7 so that every printed number is correct for both
   the program's output and the accurate values. The alternative is to add a corrected program, since `code/` holds unchanged
   copies.
4. **Software names in §10** (l. 673): the programming language and four numerical libraries with version numbers. About 30
   other papers of the collection do the same in `main.tex`. I do not count this as a violation of the name rule, but you may
   decide otherwise.
5. **`STATUS.md` §5** repeats the false statement corrected in F8 (that the ratios for p = 3, 5, 10 are not produced by any
   program in `code/`). `STATUS.md` §7 items 2 and 5 are answered by this audit.
6. Optional (S2): the sentence marked (†) in §1.5 ("we checked … not the computation of the constant") can be updated. I
   re-derived the half-plane threshold of Remark 4.6 directly from Dzhrbashyan's condition (4) and Lemma R, and it agrees
   with the closed form to 10 digits.

## Required fixes

Each Old string below occurs exactly once in `main.tex` (checked by a script; line numbers refer to the audited file).

### F1 — Proposition 7.2, proof (l. 605): wrong theorem applied

Old:
```
Theorem~M gives $h\equiv0$
```
New:
```
Theorem~\ref{thm:Mgen} gives $h\equiv0$
```
Why: (LOC′)(i) gives only (H1) for h = f − f₂, i.e. the growth bound on ∫_{−∞}^0|h|e^{2πη|x|} of Theorem 4.3. Condition (i)
of Theorem M (pointwise or L¹-tail bound) is stronger and is not available. Theorem 4.3 applies verbatim, with (H2) given by
(LOC′)(ii) and (BK^{−p})^{1/p}(B′K^{−p′})^{1/p′} > b₂(p). The conclusion is unchanged.

### F2 — Example 6.3, closing sentence (l. 561): wrong statement

Old:
```
Each $f_X$ is, of course, covered by Theorem~M with the roles exchanged (Corollary~\ref{cor:exchange}).
```
New:
```
Each $f_X$ is, of course, consistent with Theorem~M: (i) holds with $B=\pi$, while for fixed $X$ the function $|\hat f_X|$ has a distribution majorant $C_Xe^{-B't^2}$ on $\Rm$ exactly when $B'<\pi$, so that $\sqrt{BB'}<\pi=b_2(2)$.
```
Why: f_X ≢ 0, so no uniqueness theorem can "cover" it. The pointwise condition is on the time side (|f_X| ≤ (3/2)φ), which is
Theorem M itself, not Corollary 1.4. Corollary 1.4 would need a pointwise bound for f̂_X on ℝ₋, which holds only with
B < π. For fixed X the superlevel sets {ξ<0 : |f̂_X| > Ce^{−B′t²}} are intervals of length ≈ X + t√(B′/π), so the majorant
exists exactly for B′ < π.

### F3 — §1.3, line references to [N93] (l. 116)

Checked against `data/pdf/arch_paper.tex`, which is identical to the archived copy cited in [N93]. The statement of Morgan's
theorem ends at l. 2156, and the quoted sentence "Constants b₁(p) and b₂(p) are the best possible" occupies l. 2158–2159.
The reduction to an analytic function in ℂ₊ ends with "…cannot be improved even for entire functions satisfying the same
growth condition." at l. 2228. The misprint (sin π/2)^q is at l. 2223 and again at l. 2226, while l. 2222 reads
"x→−∞, x∈ℝ, and".

| | Old | New |
|---|---|---|
| a | `\cite[\S2.3, l.~2142--2158]{N93}` | `\cite[\S2.3, l.~2142--2159]{N93}` |
| b | `\cite[l.~2196--2227]{N93}` | `\cite[l.~2196--2228]{N93}` |
| c | `(and l.~2222 prints $(\sin\frac\pi2)^q$ for $(\sin\frac\pi q)^q$)` | `(and l.~2223 and~2226 print $(\sin\frac\pi2)^q$ for $(\sin\frac\pi q)^q$)` |

### F4 — §1.1, translation of [N92] (l. 73)

Old:
```
\emph{A good analogue for decay in distribution cannot be obtained here.
```
New:
```
\emph{I have not been able to obtain a good analogue for decay in distribution here.
```
Why: "Хорошего аналога для убывания по распределению здесь получить не удается" says that the author did not succeed, not
that an analogue cannot exist. The next sentence ("Я могу доказать лишь…", "I can only prove…") confirms the personal sense.
The difference matters in a paper about a question that is still open.

### F5 — §1.1, nature of [N92] (l. 67)

Old:
```
In \cite{N92} Nazarov proved a uniqueness theorem
```
New:
```
In \cite{N92} Nazarov announced, with proofs in \cite{N93}, a uniqueness theorem
```
Why: [N92] is a six-page note announcing results without proofs; the proofs are in [N93] (Theorem 2.2, Corollary 2.3). The
record's catalog entry says the same: "the note is an announcement (no proofs) of the results of P005".

### F6 — §1.3, Dzhrbashyan's one-sided remark (l. 118)

Old:
```
together with the integrability of $f(t)e^{p(t)}$ on a half-line, in which case $\Phi$ is analytic only in a half-plane, and observes that the same argument applies.
```
New:
```
together with the integrability of $f(t)e^{p(t)}$ on the half-line $(0,+\infty)$, in which case $\Phi$ is analytic only in the upper half-plane, and observes that the same argument applies. Since the $\liminf$ condition is unchanged under $u\mapsto-u$, the reflection $t\mapsto-t$ gives the same statement with $(-\infty,0)$ in place of $(0,+\infty)$.
```
Why: this is the precise content of pp. 10–11 (quoted in the verdict). Theorem M is stated on ℝ₋, so the reader needs the
reflection to see that the remark applies.

### F7 — Remark 5.2 (l. 495) and §9 item 6 (l. 669): Demange's critical case

(a) Old:
```
We could not consult \cite[\S1.6]{Dem} beyond the statement quoted in Section~\ref{sec:known}, so we do not know whether these functions are ``solutions'' in the sense of that remark; we record the observation for the reader.
```
New:
```
In \cite[Theorem~1.6.5]{Dem}, which is stated for $1<p<2$, the conditions are $f(x)e^{B|x|^p}\chi_+(x)\in S'(\R)$ and $\hat f(\xi)e^{B'|\xi|^{p'}}\chi_+(\xi)\in S'(\R)$ with $B=2\pi a^p/p$ and $B'=2\pi b^{p'}/p'$, where $\chi_+$ is smooth, vanishes on $(-\infty,1]$ and equals $1$ near $+\infty$. For $1<p<2$ and a function $f$ of Theorem~\ref{thm:sharp} at the threshold, $f(-x)$ satisfies both conditions with $ab=\sin(\pi/p)$, because bounded functions are tempered distributions. So these functions are nonzero examples in the critical case of \cite[\S1.6]{Dem}.
```
(b) Delete the line (it is the last item of the list):
```
\item \emph{Demange's critical case.} Check Remark~\ref{rem:demange} against \cite[\S1.6]{Dem}.
```
Why: I read §1.6 of the memoir. Theorem 1.6.5 is as described, for 1 < p < 2, with χ₊ on the positive half-line. The
normalization gives B^{1/p}B′^{1/p′} = (2π/(p^{1/p}p′^{1/p′}))·ab, so the threshold is ab = sin(π/p) = sin(π/p′), as Remark
5.2 says. The quotation "Unlike the case of Morgan's Theorem, we do not know examples of solutions for ab = sin(π/p)" is
verbatim (p. 26). The Theorem 1.3 functions are bounded by Ce^{−B|x|^p} and Ce^{−B′|ξ|^{p′}} on ℝ₋, so after reflection the
two weighted products are bounded on the support of χ₊. If the coordinator prefers, (a) can instead delete Remark 5.2 together
with (b). Keeping the old hedge is not an option, because the check has now been done.

### F8 — §8 item 8 (l. 655): the ratios for p = 3, 5, 10 are among the programs

Old:
```
$1.7069$, $1.4850$, $1.2929$ for $p=3,5,10$ by a direct quadrature, which is not among the programs)
```
New:
```
$1.7069$, $1.4850$, $1.2929$ for $p=3,5,10$)
```
Why: `code/h1_kernel_and_constants_output.txt` lines 46–48 print "ratio to b2=1.7069", "1.4850" and "1.2929" for
p = 3, 5, 10, with the closed form equal to the value derived from Carleman's formula. I confirmed the six ratios
independently: 3.2005, 2.4391, 2.0000, 1.7069, 1.4850 (= 1.48505), 1.2929.

### F9 — §8 item 7 (l. 654): threshold example values

Old:
```
At $x=-3$, $-\log|f(x)|/|x|^p$ equals $471.505$, $31.738$, $9.806$ against $B_*=471.529$, $31.825$, $\pi^2$ for $q=1.25,1.5,2$, and $B_*^{1/p}B'^{1/q}=b_2(p)$ to all printed digits; for $F_1=E/(\zeta-i)$, $\log|f_1(x)|+B_*|x|^p$ stays between $-5.1$ and $-0.29$ on $[-3,-0.5]$.
```
New:
```
For the inverse Fourier transform $f$ of $E$ with $\mu=1$, at $x=-3$, $-\log|f(x)|/|x|^p$ equals $471.5$, $31.74$, $9.806$ against $B_*=471.529$, $31.825$, $\pi^2$ for $q=1.25,1.5,2$, and $B_*^{1/p}B'^{1/q}=b_2(p)$ to all printed digits; for $F_1=E/(\zeta-i)$, $\log|f_1(x)|+B_*|x|^p$ is negative at $x=-0.5,-1,-2,-3$, with largest value $-0.29$. For $q=1.25$ and $|x|\ge1$ the quadrature of the program is accurate only to about $0.2$ in $\log|f|$: its ratio of $|f|$ to the saddle-point prediction varies between $0.85$ and $1.24$.
```
Why: three problems.

- The function f is not named anywhere in the paper (in the program it is the inverse transform of E).
- "stays between … on [−3,−0.5]" is stronger than what the program does, which is to evaluate four points.
- The lower value −5.1 is wrong. Accurate values of log|f₁(x)| + B*|x|^p for q = 1.25 at x = −0.5, −1, −2, −3 are −0.830,
  −2.538, −4.269, −5.283. The program gives −0.830, −2.634, −4.437, −5.064.

Accurate values of −log|f(−3)|/3^p are 471.5056 and 31.7386, against the program's 471.5047 and 31.7382. The proposed
roundings (471.5, 31.74, 9.806) are correct for both. The largest value of log|f₁|+B*|x|^p over the twelve points is −0.2856
(q = 1.5, x = −0.5), and all values are negative. See §2 for the independent computation.

### F10 — §8 item 9 (l. 656): "the factor 0.9753"

Old:
```
The bound in (ii) holds with the factor $0.9753$ (\texttt{check\_theorem\_M\_constants}).
```
New:
```
The bound in (ii) holds on the grid of \texttt{check\_theorem\_M\_constants} ($\delta=\frac12$, $X\in\{5,50,300\}$, five levels $s$), where the largest ratio of the two sides is $0.9753$; the factor $3$ cannot be lowered, because for well-separated bumps the ratio tends to $1$ as $s\to0$.
```
Why: 0.9753 is the maximum over the program's 15 grid points (s ∈ {0.9, 0.3, 10⁻², 10⁻⁵, 10⁻¹⁰}), not a valid factor. For
separated bumps the left side is √(log(1/s)/π) + 2√(log(δ/s)/π), so the ratio tends to 1 as s → 0. For δ = 1/2 it is 0.9593
at s = 10⁻⁶ and 0.9992 at s = 10⁻³⁰⁰, and a finer grid already gives 0.9823. The union bound itself is correct for 0 < s < 2.

### F11 — §8 item 10 (l. 657): the r6 ratios

Old:
```
in other random tests the ratio is at least $13.09$, $4.24$, $2.45$, $1.95$, $1.65$ for $L|J|=1.05,1.2,1.5,2,4$ (\texttt{r6\_ingham})
```
New:
```
in other random tests the exact minimum of $\int_J|q|^2$ over $c_1,\dots,c_n$, divided by the same bound, is at least $13.08$, $4.23$, $2.44$, $1.95$, $1.64$ for $L|J|=1.05,1.2,1.5,2,4$ (\texttt{r6\_ingham})
```
Why: `r6_ingham` computes min over c (with c₀ = 1) of ∫_J|q|², i.e. 1/(G⁻¹)₀₀, not the smallest eigenvalue to which "the
ratio" in the same sentence refers. Its minima are 13.0892, 4.2393, 2.4453, 1.9520, 1.6472. For an "at least" statement these
must be rounded down; four of the five printed values were rounded up.

### F12 — bibliography: missing DOIs (l. 708, 735, 744)

| | Old | New |
|---|---|---|
| [BDJ] | `Rev. Mat. Iberoamericana \textbf{19} (2003), no.~1, 23--55.` | `Rev. Mat. Iberoamericana \textbf{19} (2003), no.~1, 23--55, \href{https://doi.org/10.4171/RMI/337}{doi:10.4171/RMI/337}.` |
| [In] | `Math. Z. \textbf{41} (1936), 367--379.` | `Math. Z. \textbf{41} (1936), 367--379, \href{https://doi.org/10.1007/BF01180426}{doi:10.1007/BF01180426}.` |
| [LL] | `Graduate Studies in Mathematics \textbf{14}, Amer. Math. Soc., Providence, RI, 2001.` | `Graduate Studies in Mathematics \textbf{14}, Amer. Math. Soc., Providence, RI, 2001, \href{https://doi.org/10.1090/gsm/014}{doi:10.1090/gsm/014}.` |

All three DOIs resolve to the cited works (title, journal, volume, pages and year match; `code_audit1/check_refs_output.txt`).

## Suggestions (optional)

- **S1** (l. 403, Step 7). (eq:lower) was derived for R ≥ r₂, i.e. U ≥ r₂^q, not for all U ≥ 2. Old `for all $U\ge2$, which
  is false for large $U$` → New `for all $U\ge r_2^q$, which is false for large $U$`.
- **S2** (l. 171). The (†) sentence about the half-plane constant can now say that the identification was re-derived
  independently (coordinator's decision 6).
- **S3** (l. 118). Extend the Havin quotation so that it pins down the ray. Old:

```
he also got a description of some `unilaterally sufficient' pairs'', and refers to
```
New:
```
he also got a description of some `unilaterally sufficient' pairs (that is those $(M,N)$ for which $f=0$ follows from the inequalities in (19) if both (or one) of them are fulfilled only on the ray $(0,+\infty)$)'', and refers to
```
- **S4** (l. 116). Old `Demange \cite[Theorem~1.6.5]{Dem} proved a one-sided Morgan theorem with $S'$-weighted conditions on
  $f$ and $\hat f$ along one half-line` → New `Demange \cite[Theorem~1.6.5]{Dem} proved, for $1<p<2$, a one-sided Morgan
  theorem with $S'$-weighted conditions on $f$ and $\hat f$ along the positive half-line`. Also, "of pointwise type" is loose
  for S′ conditions, which allow polynomial factors and local averaging; "local" would be more accurate.
- **S5** (l. 116). The N93 statement is for p ≥ 2 and f in the Schwartz class (l. 2142–2143; remarks 1–2 at l. 2173–2184
  extend it). Suggest: `says, for $p\ge2$ and $f$ in the Schwartz class, that $f(x)=O(e^{-B|x|^p})$ …`.
- **S6** (l. 77). In the quotation, "Theorem 2.3" is N93's own name for its Corollary 2.3 (l. 1682, 2116, 2349); the paper
  cites "Corollary 2.3" elsewhere. An editorial "[i.e.\ Corollary~2.3]" would help.
- **S7** (l. 554). The t₁ sentence is redundant now that (ii) is proved for 0 < s < 2. "Since $\Psi(t)<2$ for all $t>0$, this
  covers all $t>0$." would replace it. STATUS.md says it was kept on purpose, so this is a matter of taste.
- **S8** (l. 555). Both terms of f̂_X are positive, so |f̂_X| ≥ 3δ/4 on J. This is why §8 item 9 finds the ratio 1.5; the
  stated δ/2 is correct but weaker.
- **S9** (§6, l. 500). Section 6 assumes ‖f‖₂ = 1, but f_X is not normalized. The conclusions of Example 6.3(iii) are
  invariant under scaling, so a half-sentence suffices.
- **S10** (l. 673). h5 ran in 31 s here (h4 in 39 s, all others in at most 7 s); "about 70 seconds" is machine-dependent.
- **S11** (l. 659). The Jensen-gap range 1.53–1.99 is for base point y₀ = 0.5 and R = 50, 400, 3200. Other base points give
  other bounded values, e.g. 6.08–7.92 for y₀ = 2.
- **S12** (l. 728–733). Alphabetical order by author puts [Hv] (Havin) before [HW] (Huang).
- **S13** (l. 55). Dzhrbashyan's one-sided remark assumes f ∈ L¹(ℝ), while Theorem M assumes only f ∈ L²(ℝ). The abstract's
  "the result follows from an integral uniqueness theorem of Dzhrbashyan (1957) and the same lemma" would match the record's
  "known in substance" better as "follows in substance from".
- **S14** (l. 657). h6's "at least 1.39" is a property of its 720 configurations. Configurations optimized to minimize the
  ratio reach 1.363 at L|J| = 2, still above 1 (`code_audit1/ingham_independent.py`).

## Details

### 1. Mathematics

I read the whole paper line by line. Summary per section:

**§1.** The statements of Theorem M, Theorem 1.3 and Corollaries 1.4–1.5 agree with what is proved. Corollary 1.4 follows
from Theorem M applied to \overline{f̂}, whose Fourier transform is \overline{f}. Proposition 3.1(iii) gives the reductions
(a) ⇒ (b) with K = C/2 ⇒ (c).

**§2.**

- Lemma R: the layer-cake proof is correct, including the step |{y : s(y) < r}| ≥ ψ(r−) and the countable exceptional set.
  The applied form (2.2) follows, with the two cases ψ(s) > 0 and ψ(s) = 0 handled correctly.
- Lemma 2.1: J(w) = −½(w/U + U/w) maps D_U^+ onto ℂ₊ with J(i) = iY_U. I verified the Jacobian on the diameter, the identity
  s² + Y_U² = (1+u²)(U⁴+u²)/(4U²u²), and the partial fractions. (i) and (ii) hold, and 2U/(U²−1) ≤ 8/(3U) ⟺ U ≥ 2, with
  equality at U = 2, τ = π/2. I also re-derived k_U and a_U from the Green function of the half-disc (disc Green function
  minus its reflection), as an independent route (§2).
- (J): correct.

**§3.** Proposition 3.1 is correct.

- (i): the Gaussian has α(a) ≤ e^{−2πa²}/(4πa).
- (iii): the choice b = (Ba^p/B′)^{1/p′} gives ab = (B/B′)^{1/p′}a^p.

Proposition 3.2 is correct: arctan(1/(2b)) ≥ π/(8b) for b ≥ 1, and both cases (f or f̂ vanishing on a left half-line) are
handled. Propositions 3.3 and 3.5 and Remark 3.4 are also correct; the outer functions exist because the log-integrability
and L² conditions are met.

**§4.**

- Lemma 4.1 (iii): (p−1)^{1/q}p^{1/p}q^{1/q} = p.
- Lemma 4.2: Tonelli and the absorption of the factor η are correct.
- Theorem 4.3, Steps 1–7:
  - Step 1: the bound (4.3), Plancherel and the a.e. subsequence.
  - Step 2: the dilation with c_p(λ^pB) = λ^{−q}c_p(B) and (H2) with λ^{−q}B′; the inequality is invariant.
  - Step 3: Z(i) = z_*, the shift by iε, and (4.4).
  - Step 4a: the mean value bound y_u^q ≤ u sin^qγ + q2^{q−1}u^{1−1/q}.
  - Step 4b: concavity, and ∫₀^π sin τ log(π/(π−τ)) dτ = Cin(π) = 1.6483 ≤ π.
  - Step 4c: the substitution |u| = r^q and r^{q−1}/(1+r^{2q}) ≤ 1.
  - Step 5: Fatou's lemma, and the null-set argument for the locally Lipschitz inverse map.
  - Step 6: domination by the pulled-back kernel, monotonicity of m_R on [1,R], Bernoulli's inequality for both signs of
    1 − q/r, ∫₁^∞ m_R ≤ 1/π, and the constant q/2 + 1 + 1/(2q).
  - Step 7: the only imprecision is the range of U (S1).
- Remark 4.4 (STATUS item 4), line by line:
  - Both lower bounds for m_R hold. For the second, 1 + r^{2q} ≤ 2r^{2q} and (r/R)^{2q} ≤ ¼.
  - The choice R̃ = R^{1/(1−η)} gives (R/R̃)^{2q} = R^{−2qη/(1−η)}.
  - The inequality (1−ε)(I(R)−I(M)) ≥ (1−ε)I(R) − I(M) is used correctly.
  - Dilation multiplies both sides by λ^{−q}.
  - The converse follows from (2.2) with w = r^{−q−1}.
  - The sparse-bump example has slope exactly 2π = c₂(π/2).
- Remark 4.5: correct.
- Remark 4.6: I re-derived the threshold from Dzhrbashyan's condition (4), where (1/R²)∫₁^R x∫₁^x … = ½∫₁^R (u⁻² − R⁻²)…,
  together with Lemma R. It agrees with (2π/p)[(p−1)(p′²−1)J_{p′}]^{1/p′}.
- Corollaries 4.8 and 4.9: correct.

**§5.**

- Lemma 5.1: I differentiated H by hand and checked q + 1/q < 3 and qπ + π/q ∈ (2π, 5π/2].
- Theorem 1.3:
  - On Im ζ = −η we have log|E| = μη^q H(θ), and ∫|F₁(ξ − iη)| dξ ≤ C₁e^{μH_*η^q} with C₁ independent of η.
  - The contour shift is justified.
  - B_* follows from (4.2) with r = q, and B_*^{1/p}B′^{1/q} = b₂(p).
  - The case 1 < p < 2 follows via \overline{ĥ}.
- At the threshold the proof of Theorem M loses nothing for p ≠ 2 either: (J) is an identity for the example, and the ray
  and negative-axis terms both grow with slope B′/π (§2).

**§6.**

- Proposition 6.1: the outer function Q with Q(0) = 1, the Fejér means, the frequency and time sides, and |e| ≤ |E_L|.
- Remark 6.2: σ ≤ 1/7 ⇒ κ ≤ 1/6, and the error is 2ρ with η = 1. The cited N93 lines are right: Lemma 2.6 is at
  l. 2677–2694 and the argument concludes at l. 2880–2902.
- Example 6.3: (i)–(iii) are correct, including the union bound for 0 < s < 2, the inequality |J \ Σ| ≤ 4β_Σ/δ², the
  period argument giving 1 − σ ≤ 4Lβ_Σ/δ², and κ ≥ δ²/(4Lβ_Σ) − 1. Only the closing sentence is wrong (F2). The heuristic
  paragraph's numbers check out: the far end of the j-th superlevel interval is X_j + √(T² − X_j²/4) ≤ √5·T, with equality
  at X_j = 4T/√5.

**§7.**

- Corollary 1.5 (proof): correct.
- (LOC′) and the remark on the support hypothesis: correct.
- Proposition 7.2: correct with F1. h = f₁ on ℝ₋, so f = f₂ is supported in (−∞,0], and Lemma R with w = 1/(1+r²)
  contradicts (H-b).
- Proposition 7.3: the kernel K(s) = 2ℓcos(πsℓ)/(π(1−4s²ℓ²)), the m-th neighbour bound and the cotangent identity are
  correct, and K(0) = 2ℓ/π yields (1/L)cot(π/(2L|J|)).
- The Runge argument for L|J| < 1 is correct.
- The heuristic parts, (O2) and Remark 7.4, are labelled.

### 2. Numerics

**Reruns.** All 14 programs were rerun from copies in /tmp. Every output is byte-identical to the stored
`code/*_output.txt`; stderr contains only two harmless numerical warnings (h1: an integration round-off warning;
`lemma_r_and_spread`: a masked invalid power). Every quoted number in §8 was compared with the outputs. Items 1–6, 11 and 12
are correct as printed. Items 7–10 contain the four errors of F8–F11. Remark 4.6's ratios 3.20, 2.44, 2.00, 1.71, 1.49, 1.29
are correct.

**Independent checks** (`code_audit1/`):

- `kernel_and_steps.py`: harmonic measure of D_U^+ from the reflected Green function. It agrees with k_U and a_U to
  ≤ 3.5·10⁻¹¹ for U = 1.5, 2, 7.5, 50, 10³, with total mass 1 to 12 digits. Lemma 2.1(i)–(ii) hold on grids for
  U ∈ [2, 10⁶]. Steps 4a, 4b, 4c, 6 (domination, monotonicity, Bernoulli chain, ∫m_R ≤ 1/π, final lower bound) and both
  bounds of Remark 4.4 hold for q ∈ {1.01, 1.1, 1.25, 1.5, 2, 3, 5, 10, 20} and U ∈ {10², 10⁴, 10⁸}, with zero violations.
- `halfplane_dzhrbashyan.py`: the threshold derived from Dzhrbashyan's condition (4) in the paper's normalization
  (f̂(ξ) = √(2π)Φ(2πξ)), with the growth coefficient by quadrature (R = 10⁶) and the decay coefficient through Lemma R
  (R = 10¹²). It equals Remark 4.6's closed form to 10 digits for p = 1.25, 1.5, 2, 3, 5, 10, with ratios to b₂(p) of
  3.2005, 2.4391, 2.0000, 1.7069, 1.4850, 1.2929. Also Cin(π) = 1.648277638705 (Step 4b).
- `threshold_balance.py`: the threshold example of Theorem 1.3.
  - (A) B_*^{1/p}B′^{1/q} = b₂(p) and c_p(B_*)sin^q(π/q) = B′ to 12 digits for q = 1.1, 1.25, 1.5, 1.75, 2.
  - (B) For log|H(w)| = −μ Im(e^{−iγ}w) − log|Z(w)+i|, (J) is an identity to ≤ 7.4·10⁻¹², for U = 10 to 10⁸ and
    q = 1.25, 1.5, 1.75, 2. The ray and negative-axis terms grow with slopes 0.18705/0.18715 (q = 1.25), 0.27562/0.27571,
    0.31029/0.31037, 0.31828/0.31834 in log U, against B′/π = 0.187098, 0.275664, 0.310329, 0.318310.
  - (C) f₁ and f on ℝ₋ by contour integration through the saddle point in 50-digit arithmetic. Saddle values are exact to
    10⁻⁴⁴. The contour value agrees with a direct real-line quadrature at x = −0.5 to 8 digits, and doubling the range with
    4× panels leaves −5.282863 at x = −3 unchanged. The values quoted under F9 come from this script, and they disagree
    with `r2_extremal` exactly where its own saddle-ratio diagnostic fluctuates.
- `ingham_independent.py`:
  - The cotangent identity holds to 12 digits, and the kernel K(s) matches quadrature.
  - The smallest eigenvalue divided by (1/L)cot(π/(2L|J|)) is at least 1.3628 over lattices (n ≤ 80), 300 random
    configurations per L|J|, and configurations optimized against the ratio, for L|J| = 1.01 to 4.
  - The scaling λ_min(L,ℓ) = λ_min(1,Lℓ)/L holds.
  - Below the threshold, the exact constrained minima in 60-digit arithmetic reproduce r6 (4.18·10⁻², 2.68·10⁻³,
    1.06·10⁻⁵, 4.17·10⁻⁸ for L|J| = 0.5) and tend to 0 (2.5·10⁻¹⁵ at n = 48).
- `example_6_3_independent.py`:
  - r₀ = 0.302609 with φ(r₀) = 0.75; X₀(δ) = 1.6836, 1.3862, 1.1162.
  - The union bound (ii) holds on a 4×7×300 grid, with maximum ratio 0.9823 (F10).
  - min_J |f̂_X|/(δ/2) = 1.5008, 1.5026, 1.5072.
  - For the sum in the last paragraph, single-bump far ends are ≤ 2.2280·T < √5·T, and the full sum gives
    1.82–2.00·T at T = 4, 8, 16.

### 3. Claims versus the record

Every item of the coordinator's verdict (`AUDIT.md`) is present with the right status:

- Theorem M for every p ∈ (1,∞), with one condition pointwise or as an L¹ tail;
- the symmetric version;
- sharpness including the threshold;
- the order-level form;
- K-localized exceptional sets around finitely many centres with K·b₂(p);
- C > 2π;
- the degenerate cases;
- the novelty wording ("new as far as we can tell" for the sharp constant, "known in substance" for the non-sharp version via
  Dzhrbashyan 1957 and Lemma R);
- N130 PARTIAL (modest);
- (a)–(c) and (LOC) OPEN, stated in the abstract, §1.2, §1.4, §7 and §9.

The fixes F1, F4, F6, F7 and the Ingham constant of the hostile audit are incorporated as `STATUS.md` §2 lists. The
single-pass markers (†), (∗), (‡) and [heuristic] are used consistently with §1.5.

The one verdict item not met is the requested check of Havin–Jöricke pp. 128–137 and Levin's Lectures 24–25 before
publication (coordinator's decision 2). Nothing in the paper goes beyond the record except Remark 5.2 (‡), which F7 now
settles, and S13 (wording).

### 4. Literature

**[N92]** (p. 121): the Russian quotation matches the page image. The translation is accurate except for the sentence of F4.
"[6]" is Morgan's paper.

**[N93]:** the quotations at l. 1689–1693, 2100–2111, 2339–2344, 2374–2378 are verbatim. Theorem 2.4 has the rate
e^{97ab log ab}, and Theorem 2.2 / Corollary 2.3 give (1/130)e^{−66ab} (hence 33). The line references in l. 116 need F3.
§2.5, Lemma 2.6 (l. 2677–2694) and l. 2880–2902 are correct. N93's "attained" for b₂(p) (l. 2161–2162) refers to a
construction that works up to factors e^{o(|x|^q)} (l. 2296–2331), as §5 of the paper says.

**[Mor]:** J. London Math. Soc. 9 (1934), 187–192. Cited for the classical theorem; the one-sided form is quoted from N93.

**[Dz]:** the scan (18 pages, journal pp. 7–24) is the file at the URL in the bibliography, md5 identical. Theorem 1 is on
p. 9, with (4) as described; the conclusion is f = Φ = 0. The one-sided remark is on pp. 10–11, on (0,+∞) (F6).

**[Hv]:** the quotation from §2.2 is verbatim; the omitted continuation names the ray (0,+∞) (S3). The survey refers to
[HJ] pp. 128–137.

**[Dem]:** see F7. χ₊ is defined at the start of §1.4 (smooth, equal to 1 near +∞, vanishing on ]−∞,1]). Theorem 1.6.5
(p. 25) is stated for 1 < p < 2 with the conditions (1.32) and the conclusion f = 0 for ab > sin(π/p); in (1.32) the memoir
prints |x₁|^q for |ξ₁|^q, which does not affect the paper. The quotation (p. 26) is verbatim, and the threshold
normalization in §1.3 and Remark 5.2 is right; 1 < p < 2 is missing in §1.3 (S4).

**Recent literature.** A search for newer surveys found lecture notes on the uncertainty principle from 2026
(arXiv:2604.24900). They do not treat Morgan-type theorems; their "unilateral d-majorant" theorem concerns a pointwise
majorant of f on a half-line and the zero set of f̂. Nothing there affects the novelty wording.

**[BDJ], [BD]:** cited only for two-sided Beurling–Hörmander-type conditions, which is appropriate.

**[In]:** Ingham 1936 is the source of the weighted inequality; the cosine-weight proof in Proposition 7.3 is complete in
itself.

**[LL]** Theorem 1.14 (bathtub principle), **[Ru]** Theorem 13.6 (Runge) and **[Ga]** Chapter II: standard and correctly
cited.

**[HJ], [Le]:** content not accessible (decision 2). I could read only the tables of contents and publisher abstracts, which
match the paper's description (Levin, Lecture 24 "The formulas of Carleman and R. Nevanlinna and their applications",
Lecture 25 "Uniqueness problems for Fourier transforms and for infinitely differentiable functions").

**References table** (DOIs and preprint identifiers resolved through the DOI registry and the arXiv listing by
`code_audit1/check_refs.py`):

| key | data check | DOI |
|---|---|---|
| [AB] | J. Funct. Anal. 24 (1977), no. 3, 258–267: matches | given, resolves |
| [BD] | Collect. Math. 2006, Vol. Extra, 1–36 | none exists (no registry hit) |
| [BDJ] | Rev. Mat. Iberoam. 19 (2003), 23–55: matches | **missing**: 10.4171/RMI/337 (F12) |
| [Ben] | J. Math. Anal. Appl. 106 (1985), no. 1, 180–183: matches | given, resolves |
| [CGP] | arXiv:2601.16279: title and authors match | — |
| [Dem] | Mém. SMF 119 (2009); the registry lists "volume 1", which is a metadata quirk (the number 119 is right) | given, resolves |
| [Dz] | Izv. AN Arm. SSR Ser. Fiz.-Mat. 10 (1957), no. 6, 7–24; scan URL resolves to the same file | none (1957) |
| [Ga] | GTM 236, 2007: matches | given, resolves |
| [HJ] | Ergebnisse (3) 28, 1994: matches | given, resolves |
| [HW] | arXiv:2502.02255: matches (capitalization only) | — |
| [Hv] | NATO Sci. Ser. II 33, 2001, 3–29: matches | given, resolves |
| [In] | Math. Z. 41 (1936), 367–379: matches | **missing**: 10.1007/BF01180426 (F12) |
| [JPR] | arXiv:2611.17073: matches | — |
| [Le] | Transl. Math. Monogr. 150, 1996: matches | given, resolves |
| [LL] | GSM 14, 2nd ed., 2001: matches | **missing**: 10.1090/gsm/014 (F12) |
| [Lys] | arXiv:2605.03679: matches | — |
| [Mal] | arXiv:2310.20188: matches | — |
| [Mor] | JLMS 9 (1934), no. 3, 187–192: matches | given, resolves |
| [N92] | Zap. Nauchn. Sem. POMI 201 (1992), 117–123; J. Math. Sci. 78 (1996), 195–198: matches | given, resolves |
| [N93] | Algebra i Analiz 5 (1993); St. Petersburg Math. J. 5 (1994), 663–717; Zbl 0822.42001; archived file identical to the repository copy | none (1994) |
| [PW] | AMS Colloq. Publ. 19, 1934: matches | given, resolves |
| [Ru] | 3rd ed., 1987 | none |
| [SOS] | in this collection | — |

### 5. Build and formalities

**Build.** In a fresh directory under /tmp containing only `main.tex`, I ran four passes of
`pdflatex -interaction=nonstopmode -halt-on-error main.tex`; all four exit with code 0. The final log has:

- no errors, no LaTeX, package or font warnings, and no undefined references or citations;
- no overfull and no underfull boxes;
- no rerun request (the only "rerun" matches are package information lines).

The PDF has 19 pages. Its extracted text contains no "??" and is identical to the text of the committed `main.pdf`.

**Metadata.** pdfinfo reports Title "A sharp one-sided Morgan theorem with one condition in distribution" and Author exactly
"Curated by Paata Ivanisvili"; Creator and Producer are empty. The working-tree `main.pdf` was not touched, and its md5 is
unchanged at the end.

**Author line and acknowledgment.** The author line is exactly `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
(l. 49). The acknowledgment (l. 696) is exactly the sentence prescribed by the brief and occurs once. There are no
`\address`, `\email`, `\thanks` or other affiliation fields.

**Names and e-mail addresses.** I scanned `main.tex`, the PDF text and `code/` for company, product and tool names and for
e-mail addresses. The only hits are:

- the prescribed acknowledgment;
- the software names and versions in §10 (l. 673; decision 4);
- library import statements in the programs of `code/`;
- bibliographic data (the format of the N93 source file and archive or library URLs), which I regard as citations.

No e-mail address occurs anywhere.

### 6. Scripts (`code_audit1/`)

| script | output | runtime |
|---|---|---|
| `check_refs.py` (needs network) | `check_refs_output.txt` | 19 s |
| `halfplane_dzhrbashyan.py` | `halfplane_dzhrbashyan_output.txt` | < 1 s |
| `threshold_balance.py` | `threshold_balance_output.txt` | ≈ 65 s |
| `ingham_independent.py` | `ingham_independent_output.txt` | 6 s |
| `kernel_and_steps.py` | `kernel_and_steps_output.txt` | < 1 s |
| `example_6_3_independent.py` | `example_6_3_independent_output.txt` | < 1 s |

Each script is run from inside `code_audit1/`, with standard output redirected to the listed file.

## Confirmation round (revision 1)

**Status: FAIL.** Revision 1 introduces one new error. §8 item 7 and the §10 table say that the quadrature of
`r2_extremal` has not converged for q < 2 and |x| ≥ 1, but at q = 1.5, x = −1 it has converged. The fix is two string
replacements (F13 below). Everything else passes: all twelve of my required fixes are applied correctly or superseded as
ruled, the other audit's fixes are correct, and no other change in the revision is wrong. No theorem, proof or quoted
value is affected.

Audited files (md5 checked at the start of this round and again at the end; all three match the brief):

- `main.tex`, md5 e9de86bb97d9b56cd4400b5bc819318c (commit e46ef551), compared word by word with version 1
  (`git show a6fac085:paper/one-sided-morgan-distribution/main.tex`);
- `main.pdf` (working tree), md5 c8cdcbd87fcabbae3d2e3f26f8f48030, 20 pages;
- `STATUS.md`, md5 f8cbd8257727ccbbc9b6bb150d6785ea.

For this round I read `AUDIT_paper_2.md`; I did not open `code_audit2/`. No git command that writes was run, and
`main.tex`, `main.pdf`, `STATUS.md`, `code/` and `targets/` were not modified. One script was added to `code_audit1/`
(C3). Date: 2026-12-10 (UTC).

### Required change

**F13 — §8 item 7 (l. 654) and the §10 table (l. 689): r2's quadrature has converged at q = 1.5, x = −1.**

The new sentence in item 7 says that "for $q<2$ and $|x|\ge1$" the quadrature of `r2_extremal` has not converged, and the
table entry for `r2_extremal.py` says "(not converged for $q<2$, $|x|\ge1$)". At q = 1.5, x = −1 this is false. I called
r2's own functions `f_negative_x` and `f1_negative_x` unchanged, integrating each of its subintervals separately with an
error estimate:

- At q = 1.5, x = −1 the largest subinterval error estimate is 3.8·10⁻³³ of |f| and 2.1·10⁻³³ of |f₁|. log|f| agrees with
  a1b to 1.5·10⁻²⁹, and log|f₁| to 1.2·10⁻¹⁵, which is the precision of the floating-point number that r2 returns.
- At the other eleven evaluations with q < 2 and |x| ≥ 1, the estimate is between 4.7·10⁻² and 4.5·10⁻¹ of the value,
  and log|·| differs from a1b by between 3.0·10⁻⁴ and 0.22.

So the agreement at (1.5, −1), which `STATUS.md` (section R7, item 4) treats as a coincidence of printed digits, is
convergence. The basis given there, the error estimates quoted in §2.3 of the other audit at (q = 1.5, x = −2) and
(q = 1.25, x = −1), does not cover this point, and r2 itself prints no error estimate.

Old (l. 654; occurs once):
```
For $q<2$ and $|x|\ge1$ the quadrature of \texttt{r2\_extremal} along the horizontal line through the saddle point has not converged:
```
New:
```
For $q=1.25$, $|x|\ge1$ and for $q=1.5$, $|x|\ge1.5$ the quadrature of \texttt{r2\_extremal} along the horizontal line through the saddle point has not converged (at $q=1.5$, $x=-1$ it has converged and agrees with \texttt{a1b}):
```

Old (l. 689; occurs once):
```
Theorem~\ref{thm:sharp} (not converged for $q<2$, $|x|\ge1$);
```
New:
```
Theorem~\ref{thm:sharp} (not converged for $q=1.25$, $|x|\ge1$ and for $q=1.5$, $|x|\ge1.5$);
```

The rest of the sentence in item 7 is correct as it stands (C3). With both replacements applied to a copy, four passes in
a fresh directory are clean, the table entry wraps without a bad box, and the PDF stays at 20 pages. `STATUS.md` repeats
the old range (the R3 row for F9/F8, the line on §10, R7 item 4, and the `r2_extremal.py` row of the R5 table). Updating
it is for the writer and is not part of the paper fix.

### Optional

**S15 — §1.5, "What we could access" (l. 171).** §1.6 of the memoir runs from p. 24 to p. 32 (Chapter 2 starts on
p. 33), so "§1.6 of Demange's memoir (pp. 24–27)" gives a wrong range for §1.6. Depending on what was read:

Old:
```
\S1.6 of Demange's memoir \cite{Dem} (pp.~24--27),
```
New, if only pp. 24–27 were read:
```
pp.~24--27 of \S1.6 of Demange's memoir \cite{Dem},
```
or New, if the whole section was read: `\S1.6 of Demange's memoir \cite{Dem} (pp.~24--32),`. The first variant was
test-compiled together with F13 (clean, 20 pages).

### C1. My required fixes F1–F12

Every Old string of F1–F12 is absent from revision 1, and every New string that was taken verbatim occurs exactly once
(script check).

| fix | revision 1 | status |
|---|---|---|
| F1: Proposition 7.2 cites Theorem 4.3 | l. 605 | verbatim |
| F2: Example 6.3, "consistent with" | l. 561 | merged with the other audit's fix; correct (C2) |
| F3a: N93 line numbers | l. 116 | "l. 2140--2159"; correct (C2) |
| F3b, F3c | l. 116 | verbatim |
| F4: translation of [N92] | l. 73 | verbatim |
| F5: nature of [N92] | l. 67 | verbatim |
| F6: Dzhrbashyan's half-line | l. 118 | verbatim |
| F7a: Remark 5.2 | l. 495 | neutral wording, as ruled; correct (C2) |
| F7b: §9 item 6 | — | deleted, as ruled |
| F8: ratios for p = 3, 5, 10 | l. 655 | the other audit's wording; all six ratios correct |
| F9: threshold-example values | l. 654 | superseded by the ruling; values correct (C3), but see F13 |
| F10: "the factor 0.9753" | l. 656 | verbatim |
| F11: r6 ratios | l. 657 | verbatim |
| F12: DOIs | l. 712, 736, 745 | verbatim; [In] also gains "no.~1", which matches the DOI record (Math. Z. 41, issue 1, 367–379, 1936) |

### C2. Merged edits, the other audit's fixes, and the writer's flagged points

I went through the whole word diff between version 1 and revision 1. Apart from F13 and S15, every change is correct. In
detail:

- **Remark 5.2 (‡, l. 495).** It matches Theorem 1.6.5 of the memoir (p. 25): 1 < p < 2, f ∈ S′(ℝ^d), both conditions
  of (1.32) on the positive half-line through χ₊ (smooth, zero on ]−∞,1], one near +∞; §1.4), and f = 0 if
  ab > sin(π/p). The writer's misprint note is right: on the rendered page the second condition of (1.32) carries |x₁|^q
  where |ξ₁|^q is meant. The quoted sentence ("we do not know examples of solutions for ab = sin(π/p)") is on p. 26, and
  Lemma 1.6.6, cited at the end, is on p. 27. The reflection argument is correct.
- **Attribution (l. 116 and the note).** Demange's sentence "Nazarov gave in [23] an interesting analogue of Theorem
  1.1.6, which can be called a one-sided uncertainty principle" is on p. 25, as the writer says, not on p. 24; [23] is the
  1993 paper. §7 of the survey says "Previous one-sided versions of Morgan's Theorem are due to Nazarov [33]", where [33]
  is the same paper, and N93 l. 2140 credits Morgan. The neutral wording in the abstract, §1.4, §5, Remark 4.7, §8 item 6,
  §9 and §10 agrees with these three sources.
- **[N93] range 2140–2159.** Line 2140 is "The following theorem was proved by Morgan \cite{9} in 1934.", the theorem
  (p ∈ [2,∞), f in the Schwartz class) is l. 2142–2156, and the sentence on the best constants ends at l. 2159. Correct.
- **§8 item 7.** Every number is correct (C3); only the convergence range is wrong (F13).
- **New sentence in §1.5 on the two audits (l. 167).** Correct for this audit. It checked every proof, including all
  statements marked †, ∗ and ‡ (‡ is used only for Remark 5.2), reran all programs, and found no error that changes a
  theorem. "The corrections they asked for are incorporated here" becomes true once F13 is applied.
- **Example 6.3, exceptional-set length (l. 561).** f̂_X = φ + δφ(· + X), with both terms positive. For large t the set
  {ξ < 0 : |f̂_X(ξ)| > C_X e^{−B′t²}} is the union of (−t√(B′/π) + O(1/t), 0) and an interval of half-length
  t√(B′/π) + O(1/t) around −X, and the two overlap. So it is an interval of length X + t√(B′/π) + o(1), and (ii) holds
  exactly when B′ < π. Correct.
- **Example 6.3, normalization note (l. 547).** σ and κ = σ/(1 − σ) are defined from Σ, L and λ only (l. 502, 509).
  Under f_X ↦ f_X/‖f_X‖₂, α_E and β_Σ change by the factor ‖f_X‖₂⁻², which lies between (4/9)‖φ‖₂⁻² and 4‖φ‖₂⁻². So
  the conclusions of (iii) are unchanged. Correct.
- **The other audit's distinct fixes.**
  - † on Corollaries 4.8 and 4.9, which are dropped from the list of doubly verified results (l. 167, 440, 448): correct,
    since the blind reconstruction's statements R1–R6 (`AUDIT.md`) contain neither.
  - Jensen-gap base points (l. 659): the values 1.53–1.99, 6.08–7.92 and 26.6–35.8 for R from 50 to 3200 are those of
    `lemma_r_and_spread_output.txt`, lines 10–18.
  - [BD] volume 57: correct.
- **Other edits.**
  - Step 7 now says U ≥ r₂^q. This is correct, since r₂ = max{2, 1 + t₀} ≥ 2 and (eq:upper) holds for every U ≥ 2.
  - The qualification of Lemma 2.1 matches the blind reconstruction, whose arc bound (32y₀/(πR)) sin ψ has a weaker
    constant than 8 sin τ/(3πU).
  - The following are correct: the extended Havin quotation, the "[i.e. Corollary 2.3]" insertion, "Since Ψ(t) < 2 …",
    the closed form of J_s, the sentence that Havin–Jöricke pp. 128–137 and Levin's Lectures 24–25 could not be consulted
    (l. 169, consistent with l. 171 and §9), and the bibliography order.

### C3. Numerics

**Reruns** (from copies in /tmp; stderr empty):

- `a1b_threshold_steepest_descent.py` (7 s) and `r2_extremal.py` (3 s) reproduce their stored outputs byte for byte;
- `a1_threshold_direct_quadrature.py` (50 s) differs from its stored output only in one printed running time (2.1 s
  against 2.2 s).

The md5 values of these six files match the R5 table of `STATUS.md`. §10's statements about reruns, running times and
a1b's "item 6" label are accurate.

**Values in §8 item 7.**

- For f, at x = −3: 471.506, 31.739, 9.806 (a1b: 471.50560, 31.73862, 9.80601), against B_* = 471.529, 31.825, π².
- For f₁: the twelve values of log|f₁(x)| + B_*|x|^p lie between −5.2829 (q = 1.25, x = −3) and −0.2856 (q = 1.5,
  x = −0.5), hence "between −5.29 and −0.28".
- The values quoted from r2: 471.505, 31.738 and −5.064 (with −5.283 as the correct value), and the ratios 0.846 and
  1.244 from its saddle-point column.

All are correct.

**Convergence of r2** (`code_audit1/r2_convergence_check.py`; output in `r2_convergence_check_output.txt`). In the table,
"error / value" is the largest subinterval error estimate divided by the absolute value of the integral.

| q | x | function | r2 − a1b in log\|·\| | error / value |
|---|---|---|---|---|
| 1.25 | −1 | f, f₁ | −9.7·10⁻², −9.7·10⁻² | 2.7·10⁻¹, 2.8·10⁻¹ |
| 1.25 | −1.5 | f | −2.3·10⁻² | 3.3·10⁻¹ |
| 1.25 | −2 | f, f₁ | −1.7·10⁻¹, −1.7·10⁻¹ | 4.5·10⁻¹, 4.5·10⁻¹ |
| 1.25 | −3 | f, f₁ | +2.2·10⁻¹, +2.2·10⁻¹ | 3.0·10⁻¹, 3.0·10⁻¹ |
| 1.5 | −1 | f, f₁ | −1.5·10⁻²⁹, +1.2·10⁻¹⁵ | 3.8·10⁻³³, 2.1·10⁻³³ |
| 1.5 | −1.5 | f | −3.0·10⁻⁴ | 4.7·10⁻² |
| 1.5 | −2 | f, f₁ | +5.8·10⁻³, +5.8·10⁻³ | 6.9·10⁻², 7.2·10⁻² |
| 1.5 | −3 | f, f₁ | +1.2·10⁻², +1.2·10⁻² | 1.1·10⁻¹, 1.1·10⁻¹ |

r2 computes f₁ only at x = −0.5, −1, −2, −3, hence there is no f₁ entry at x = −1.5. The script calls r2's functions
unchanged, from temporary copies. During each call the quadrature routine is wrapped to integrate the subintervals of r2's
break-point list one at a time with an error estimate. This is what the routine does internally, so the values are those
that r2 prints (for example −30.0452 at q = 1.5, x = −1).

### C4. Build and formalities

- **Build.** I copied only `main.tex` to a fresh directory under /tmp and ran four passes of
  `pdflatex -interaction=nonstopmode -halt-on-error main.tex`; all four exit with code 0. The final log has no warnings,
  no undefined references or citations, and no overfull or underfull boxes.
- **PDF.** It has 20 pages, its text contains no "??", and its extracted text is identical to that of the working-tree
  `main.pdf`.
- **Metadata.** pdfinfo gives the Title "A sharp one-sided Morgan theorem with one condition in distribution" and the
  Author "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- **Author line and acknowledgment.** The author line (l. 49) is unchanged, and the acknowledgment paragraph is identical
  to version 1 and is still the prescribed sentence.
- **Names and e-mail addresses.** There is no e-mail address anywhere. The only name hits are the prescribed
  acknowledgment and the software names in §10, which were kept as ruled. The two programs added to `code/` and their
  outputs contain no names and no e-mail addresses.

At the end of this round the md5 values of `main.tex`, `main.pdf` and `STATUS.md` are unchanged.

New script in `code_audit1/`:

| script | output | runtime |
|---|---|---|
| `r2_convergence_check.py` | `r2_convergence_check_output.txt` | 6 s |

## Confirmation round (revision 2)

**Status: PASS.** Revision 2 makes exactly the three announced replacements, and each one is correct. F13, the only
required change left after the confirmation of revision 1, is applied verbatim. Nothing else in `main.tex` changed.

Audited files (md5 checked at the start of this round and again at the end; both match the brief):

- `main.tex`, md5 bfd7969f88fe8d3f71aaca20f9e0b388 (commit 43c5f3f5; the working tree equals the commit);
- `main.pdf` (working tree), md5 0fc7e21a81e114004f6b5b6580180c04, 20 pages.

No git command that writes was run, and `main.tex`, `main.pdf`, `STATUS.md`, `code/` and `targets/` were not modified.
Date: 2026-12-10 (UTC).

**Exactly three changes.** The line diff against revision 1 (`git show e46ef551:paper/one-sided-morgan-distribution/main.tex`,
md5 e9de86bb97d9b56cd4400b5bc819318c) changes lines 171, 654 and 689 only. To check the content, I applied my three
Old→New pairs to the revision-1 file: the two of F13 and the first variant of S15, which is also the other auditor's
wording. The result is byte-identical to revision 2 and has the same md5, bfd7969f88fe8d3f71aaca20f9e0b388.

**Correctness of the three changes.**

- **l. 654 (§8 item 7) and l. 689 (§10 table).** The new range, "q = 1.25, |x| ≥ 1 and q = 1.5, |x| ≥ 1.5", is exactly
  the set of points where r2's quadrature has not converged. At q = 1.5, x = −1 it has converged and agrees with a1b, as
  the parenthetical in item 7 says (`code_audit1/r2_convergence_check_output.txt`; confirmation of revision 1, F13). The
  rest of item 7 is unchanged and was verified in that round.
- **l. 171 (§1.5).** "pp. 24–27 of §1.6 of Demange's memoir" is accurate: §1.6 occupies pp. 24–32, and the pages cited in
  the paper (Theorem 1.6.5 and the attribution sentence on p. 25, the quoted remark on p. 26, Lemma 1.6.6 on p. 27) lie in
  pp. 24–27. The sentence reads correctly in context.

**Build.**

- I copied only `main.tex` to a fresh directory under /tmp and ran four passes of
  `pdflatex -interaction=nonstopmode -halt-on-error main.tex`; all four exit with code 0. The final log has no warnings,
  no undefined references or citations, and no overfull or underfull boxes.
- The PDF has 20 pages, its text contains no "??", and its extracted text is identical to that of the working-tree
  `main.pdf`.
- pdfinfo gives the same Title and Author as before; Creator and Producer are empty.
- The author line and the acknowledgment are not among the changed lines.

**`STATUS.md` (for the record, not part of the verdict).** The Revision 2 table records the three changes. The statements
about the r2 range carry in-place notes in item 4 of R7 and in the §10 line and the `r2_extremal.py` row of R5. Line 56, in
the R3 table, still describes the wording of revision 1 as it was then. This is historically accurate.
