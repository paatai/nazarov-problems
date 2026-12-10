# Paper audit 2 — `paper/bm-energy-real-variable/` (N151)

Auditor: paper auditor 2 (independent of auditor 1; `AUDIT_paper_1.md` and `code_audit1/` not opened).

Audited files: `main.tex` md5 `f1136e8237223cb94132f12dfc2f66ff` (commit `e449fbb2`), working-tree `main.pdf`
md5 `5d3ce439cd63a2c9c837c7e71a85a113` (both md5s confirmed at the start of the audit).

## Verdict: **PASS WITH FIXES**

Four minor required fixes (R1–R4 below; each Old string occurs exactly once in `main.tex`, checked by script). None affects the
validity of any result. Theorem A was reconstructed independently before reading its proof, and the paper's proof agrees with the
reconstruction; no gap. Proposition 3.3 in its general form (‡) and the extension of Theorem A to $\eps>1$ (‡) were verified
independently, with all constants. Code reruns are byte-identical; the build is clean.

## 1. Theorem A: own reconstruction first

Disclosure: before reconstructing I read only `targets/ROLES.md`, `problems/N151-*/problem.tex` and lines 1–140 of `main.tex`
(abstract, introduction, statements). `problem.tex` already contains a five-line sketch of the obstruction (Poisson bound
"Lemma N", cost $\gtrsim H^2/4^j$) for a *different* weight (heights $2^j$, $j^2$ logarithmic scales, flat tops of width
$e^{-j^2}$), which does not cover $\eps>0$. The reconstruction below for the paper's weight, including the $\eps>0$ part and
all constants, is my own and was written before I opened §§2–3 of `main.tex`.

**Weight.** $H_j=2^jj^{-1/2}$, $x_j=3\cdot2^{j-1}$, $\ell_j=2^{j-2}$, spike$_j(x)=H_j\psi_{j/4}((x-x_j)/\ell_j)$ with
$\psi_L(u)=\min\{1,L^{-1}\log_+(1/|u|)\}$. Supports $(1.25\cdot2^j,1.75\cdot2^j)$ are pairwise disjoint (next one starts at
$2.5\cdot2^j$), spike$_4$ lives on $(20,28)$; flat top $\{\Om=H_j\}$ has half-width $a_j=\ell_je^{-j/4}=\tfrac14(2e^{-1/4})^j\to\infty$
(since $\log2>1/4$). Continuity and $\Om=0$ on $(-\infty,20]$ are immediate.

**(R1) $L(\Om)<\infty$.** $\int\psi_L\le 2/L$, so $\int{\rm spike}_j\,dP\le H_j\ell_j(8/j)/(\pi(1.25\cdot2^j)^2)=O(j^{-3/2})$.

**(R2) $E(\Om/x)<\infty$.** $E(f)=\int|\xi||\hat f|^2d\xi=2\pi\cdot\min\{\text{Dirichlet integral of extensions to }\C_+\}$; the radial
extension $\min\{1,L^{-1}\log_+(1/|z|)\}$ has half-plane Dirichlet integral $\pi/L$, so $E(\psi_L)\le2\pi^2/L$ (asymptotically sharp,
see numerics). With $m=1/\max(x,1.25\cdot2^j)$ ($\|m\|_\infty\le(1.25\cdot2^j)^{-1}$, $\Lip m\le(1.25\cdot2^j)^{-2}$),
$E(fm)\le2\|m\|_\infty^2E(f)+2\|f\|_2^2\cdot4\Lip(m)\cdot2\|m\|_\infty$ gives
$E(k_j)\le 1.28\,j^{-1}\cdot 8\pi^2j^{-1}+O(j^{-3})=O(j^{-2})$. The $k_j\ge0$ have disjoint supports, so the cross terms
$-\iint(k_i(x)k_j(y)+k_i(y)k_j(x))(x-y)^{-2}$ are $\le0$, and Fatou over partial sums gives $E(\Om/x)\le\sum_jE(k_j)<\infty$.

**(R3) Poisson bound.** If $W\in L^1(P)$ and $hW$ is Lipschitz with $(hW)'\le C_1$, then $W(x)\le P_y*W(x)+C_1y$ at Lebesgue points.
Proof: $u=P_y*W$, $v$ the conjugate integral normalized by the kernel of $h$; $F(z)=(u+iv)(z+c)-(u+iv)(z)$ is in $H^p$ ($p<1$,
Kolmogorov, after the Cayley map, since $L^1(P)$ is translation invariant) and its boundary values $W(\cdot+c)-W+i(hW(\cdot+c)-hW)$
are in $L^1(P)$; by Smirnov ($N^+\cap L^1=H^1$) $F$ is the Poisson integral of its boundary values, so
$v(x+c,y)-v(x,y)=P_y*(hW(\cdot+c)-hW)(x)\le C_1c$. Thus $\partial_xv\le C_1$, $\partial_yu=-\partial_xv\ge-C_1$; integrate in $y$ and
let $y\downarrow0$ at a Lebesgue point. (Note: the Riesz–Smirnov step is needed — $hW$ may grow linearly, so "$v=P_y*hW$" is not
available, and a function in $H^p$, $p<1$, with bounded imaginary boundary values need not be the Poisson integral of them,
e.g. $i(1+z)/(1-z)$ in the disc; the $H^1$ upgrade uses that the *real* part of $F$ is a Poisson integral too.)

**(R4) Cost.** Let $W=\Om_1+C_0\ge\Om_\eps\ge0$ a.e. ($hW=h\Om_1$); enlarge $C_1$ so that $C_1\ge148\|W\|_{L^1(P)}$ (allowed: the
hypothesis is one-sided). For $|x-x_j|\le a_j/2$, $P_\eps*\one_{[x_j-a_j,x_j+a_j]}(x)\ge\frac2\pi\arctan\frac{a_j}{2\eps}\ge\frac12$ once
$a_j\ge2\eps$, i.e. for $j\ge j_0(\eps)$ ($j_0(0)=4$). So $W\ge H:=H_j/2$ a.e. near $x_j$; pick a Lebesgue point $x^*$ there. With
$y=H/(2C_1)$: $P_y*W(x^*)\ge H/2$; for $R=2^{j-2}$ and $|t-x^*|>R$, $(1+t^2)/(t-x^*)^2\le(2x^{*2}+1)/R^2+2\le74$, so the far part is
$\le74y\|W\|_{L^1(P)}\le H/4$; hence $\int_{|t-x^*|\le R}W\,dt\ge\pi yH/4=\pi H^2/(8C_1)$ and, since $1+t^2\le1+4^{j+1}$ there,
$\int_{|t-x^*|\le R}W\,dP\ge H_j^2/(32\cdot4^{j+1}C_1)\cdot(1+o(1))=1/(128\,jC_1)\,(1+o(1))$. The windows are pairwise disjoint, so
$\|W\|_{L^1(P)}\ge\sum_{j\ge j_0}c/(jC_1)=\infty$, a contradiction. $\square$

**Numerical tests on the explicit weight** (`code_audit2/a2_energy_L.py`, `a2_lemmaN_cost.py`, outputs `.txt`; evidence only):
- $E(\psi_L)$ by the exact formula $\hat\psi_L(\xi)=2(\mathrm{Si}\,\xi-\mathrm{Si}(e^{-L}\xi))/(L\xi)$: $8.83,6.20,3.90,2.20,1.17$ for
  $L=1,2,4,8,16$, ratio to $2\pi^2/L$ equal to $0.45,0.63,0.79,0.89,0.95$ (bound holds, asymptotically sharp); FFT agrees to $<1\%$ for $L\le8$.
- $j^2E(k_j)$ (FFT): $15.8$ ($j=4$), $24.0$ ($j=10$), $29.1$ ($j=20$), $32.1$ ($j=40$), increasing to the predicted limit
  $16\cdot8\pi^2/36\approx35.1$; $\sum_{j=4}^{40}E(k_j)=5.51$, so $E(\Om/x)\lesssim7$.
- $\int{\rm spike}_j\,dP\cdot j^{3/2}\to0.2855$; $L(\Om)\approx0.27$.
- Lemma N on 200 random signed sums of Poisson kernels (exact $h$, $P_y*$): $\max(\Om_1-P_y*\Om_1)/(C_1y)=0.99996\le1$; ratio
  $\to1$ as $y\to0$ (sharp).
- Flat tops under $P_\eps$: first $j$ with $P_\eps*\Om\ge H_j/2$ on $[x_j\pm a_j/2]$ is $4,4,9,14,20,25$ for
  $\eps=0.5,1,10,10^2,10^3,10^4$, always $\le$ the first $j$ with $a_j\ge2\eps$.
- Cost bound $\int_{|t-x^*|\le R}W\ge\pi H^2/(8C_1)$ on single-bump majorants: ratio actual/bound $\ge7.49$ in all 18 cases.

**Comparison with the paper's proof:** see §2.

## 2. Comparison with the paper's proof of Theorem A (§§2–4 of `main.tex`)

The paper's proof is the same as my reconstruction in every load-bearing step; **no gap found**.
- (F2) + Lemma 3.1: identical mechanism (M. Riesz–Smirnov applied to the *difference* $\Delta_c=\Om_1(\cdot+c)-\Om_1$, whose $h$ is
  bounded). I re-derived the translation constant: $h(\Om_1(\cdot+c))=(h\Om_1)(\cdot+c)-k_c$,
  $k_c=\frac1\pi\int\Om_1(r)\big(\frac r{1+r^2}-\frac{r-c}{1+(r-c)^2}\big)dr$, same $k_c$ for $v$ (STATUS item 4: correct). The circle
  transfer is right: with $x=\tan(\theta/2)$, $t=\tan(\varphi/2)$ one has
  $\frac1\pi\big(\frac1{x-t}+\frac t{1+t^2}\big)dt=\frac1{2\pi}\cot\frac{\theta-\varphi}2\,d\varphi$ and $v(0,1)=0$.
- (F4): $\int|e^{2\pi ih\xi}-1|^2h^{-2}dh=4\pi^2|\xi|$ and $D(P_y*u)=2\pi\int|\xi||\hat u|^2$, so $E=2\pi D$ — same as mine.
  (F6): $\int\min\{A^2,B^2s^{-2}\}ds=4AB$ with $A=\|g'\|_\infty$, $B=2\|g\|_\infty$ gives $8\|g\|_\infty\|g'\|_\infty$ and the factor 16. Correct.
- Lemma 4.1 = my (R2) (same radial competitor, same constant $2\pi^2/L$); $\int\psi_L^2\le4/L^2$ correct.
- Proof of Theorem A: $r_j=2^{j-2}e^{-j/4}=2^{0.6393j-2}\ge2^{0.63j-2}$; $\int\Om_j\,dP\le\frac{8}{25\pi}\frac{h_j}{L_j}\le4j^{-3/2}$ (numerically
  $j^{3/2}\int\Om_j\,dP\to0.2855\le\frac{32}{25\pi}=0.407$); $g_j=\chi_0((x-x_j)/X_j)/x$ equals $1/x$ on $[\frac54X_j,\frac74X_j]$, is supported in
  $[X_j,2X_j]$, $\|g_j'\|\le(1+\|\chi_0'\|)X_j^{-2}$; the displayed energy bound is exact algebra ($4\ell_j=X_j$). The flat-top step
  $\Om_\eps\ge\frac{2H_j}\pi\arctan\frac{r_j-1}\eps\ge\frac{H_j}2$ once $r_j-1\ge\eps$ is correct for **every** $\eps>0$ (the ‡ extension beyond
  $\eps\le1$ is valid; numerically confirmed above).
- **Proposition 3.3 (general $a_j$, constants ‡) — verified independently, all constants correct.** $|t-\xi_j|\ge2^{j-3}-1\ge2^{j-4}$ ($j\ge4$);
  for $|t|\le2^{j+3}$: $(t-\xi_j)^{-2}\le4^{4-j}\le2\cdot4^7(1+t^2)^{-1}$; for $|t|>2^{j+3}$: $|\xi_j|\le2^{j+1}+1\le2^{j+2}\le|t|/2$ and
  $4t^{-2}\le8(1+t^2)^{-1}$; dominated convergence gives $T_j'\to0$ (neater than my enlargement of $C_1$); near part
  $\ge\pi H_j^2/(8C_1)$; $N_j\subset[\frac782^j,\frac{17}82^j]$ and $1+t^2\le1+\frac{289}{64}4^j\le5\cdot4^j$; multiplicity two since
  $\frac{17}8<\frac78\cdot4=3.5$ (so $N_j\cap N_{j+2}=\emptyset$); final constant $2\cdot40=80$. (STATUS item 1: all three checks pass.)
- Lemma 3.1's second claim (two-sided) and Remark 3.4 ($L^p$): correct; in Remark 3.4 "the rest of the proof is unchanged" needs
  $\Om_1^+$ (or $|\Om_1|$) in place of $\Om_2=\Om_1+C_0$, since no lower bound $\Om_1\ge\Om-C_0$ is assumed there — the estimates go
  through verbatim with $\Om_1^+$ (optional wording, §8 O2).
- Remark 3.2 (blind's general reading): the linear-growth and $D_c\in L^1(P)$ steps match the blind's write-up (lines 344–357 of
  `blind_reconstruction.md`); correctly marked † (blind only).
- Remark 4.3 (blind's examples): checked $\Om^\natural$ ($H_j=2^j$, flat top $e^{-j^2}$, $\sum H_j^24^{-j}=\sum1$) and $\Om^\sharp$ (flat top
  $|x-2^j|\le r_je^{-L_j}=1$, $E\lesssim\sum1/(j\log^2j)$, $\sum(\log j)^{-2}=\infty$, $c(\eps)>0$ for every $\eps$); correct, † correct.

**Markers/credits for Theorem A.** The write-up's (B2) (`constructor_A.md` line 215) states $\eps\in(0,1]$ and $\eps=0$; the hostile
audit (§6) re-derived (B2) for that weight; the blind proved the existence statement with $\Om^\natural$ ($\eps=0$) and $\Om^\sharp$
(every $\eps>0$). So "verified by both passes" in §1.4 is accurate *in the sense stated there*, and ‡ on the extension to $\eps>1$ is
right. One sentence is inaccurate: the end of the proof says "The verification passes checked this step for $0<\eps\le1$" — only the
hostile audit checked this step for this weight (the blind never saw it). Fix R1 below.

## 3. The rest of the paper

**Theorem B (§5)** — checked line by line; correct. Specifically: the inclusion $V_\beta\subset$ class of Thm B (concavity,
$a^\beta+b^\beta\le2^{1-\beta}(a+b)^\beta$; summability preserved since $2^{-|j|}\asymp2^{-|j^+|}$); Lemma 5.1(a) counts ($3^p$ cells
per side, endpoints multiples of $2^{-p}|a|$ because $2^ps_{p-1}\in\N$), (b) heights, (c) $\#N(a)\le11$ (5 cells of length $|a|/2$
per side under the closed condition, plus $a$), (d) $\sum_{b\in t(c)}|b|^2=7|c|^2$, $\int F\le\frac{21}2\delta\sum|c|^2$; Lemma 5.2
($3A_0\delta+\frac{16}\pi\tau_1=\frac\eta2+\frac\eta{2A_0}$; at most three $j$ with $x\in2J_j$; $\int F_j\,dP\le\frac{16}{9\pi}4^{-|j|}\int F_j$);
proof of Thm B: $4^{-|j|}\le64/(1+x^2)$ on $\hat J_j$ (incl. $j=-1$, $\hat J_{-1}=[-4,2)$), Step 1 algebra
$(H/2^{|j|})^{1+1/\beta}\le2\cdot4^{1/\beta}(\kappa_j2^{-|j|(1-\beta)})^{1/\beta}\hat a_j$, Step 2 ((5.3), both cases, also $\kappa_j=0$), Step 3
(the overlap argument, including "$c_1^+\subsetneq c_2^+\Rightarrow b>a$" and "$J_{j_1}\supset d$ or $J_{j_1}$ essential"), Step 4
($64\delta^{-\beta}\kappa_j2^{-|j|(1-\beta)}\hat a_j^\beta$, Hölder over $j$). Credit "known in substance" and the blind's endpoint condition
(Remark 5.4, †) agree with `AUDIT.md` lines 21–36. Remark 5.4's last sentence: across the endpoint the constant is
$2^{1-\beta}\max(\kappa_j,\kappa_{j^+})$, not $2^{1-\beta}\kappa_j$ — "up to a factor $2^{1-\beta}$" is slightly loose (optional O3).

**Theorem C, Theorem 6.1, Example 6.2 (§6, †, one pass)** — correct as written, with one overstatement. Checked: $\ell_n\ge1/D(0)$;
(a) $N_n\log(4\ell_n/|x-x_n|)\ge\min\{H_n,\theta_n\log_+\}$; (b) $1+x^2\ge(1+x_n^2)/10$ on $\operatorname{supp}\Phi_n$ (cases $|x_n|\le3$,
$>3$), $\|\Phi\|_1\le4(1+\log2)$; (c) $|g_M'|\le\eta/2+C_\Phi D(n_0)$; (e) $P_y*m_n\le(4+\frac{16}\pi\frac y{\ell_n})m_n$ (split at
$|u|=|x-x_n|/2$, trivial bound when $|x-x_n|<\ell_n$), $\frac{16}\pi<6$; ($\Phi$1) sign: $h\log(1/|x|)=-\pi\one_{(-\infty,0)}+$const
$=\pi\one_{(0,\infty)}+$const. Example 6.2: (D1) $\le\frac49j^{-3/2}+\frac19 2^{-j}$; (D2) $m_j\le\frac494^{j-J}$ ($j<J$) and $\le\frac49$ ($j>J$)
from $|x-x_j|\ge0.375\cdot2^{\max(j,J)}$. **Overstatement:** "The zeros of the resulting $f$ sit at the centres $x_j$, with multiplicity
$\lceil\theta_j\rceil$." The proof gives only $|f|\le{\rm Const}\,e^{-\Om_1}$, hence a zero of order **at least** $N_j$ at $x_j$ for
$j>n_0$; neither the exact multiplicity nor the absence of other zeros is shown. Fix R2. Minor notation: $\phi$ means
$2\pi\sigma x+2g$ in the paragraph after Theorem 6.1 and $\pi\sigma x+g$ in its proof (optional O4).

**Proposition 7.3 / Proposition D (†, one pass)** — correct; every constant re-derived: (f1) $\delta|I|\ge10H'$; (f2) $3T+1$ positions
in $3I$, $\int\log_+(s/(2|t|))=s$; (f3) $E(v_m)=\theta^2L^2E(\psi_L)\le2\pi^2\theta H'$; (f4) $\eps/w=e^{-L/2}$; display:
$4\theta+1\le5$, $8\pi^2/K_0=c$, $11A_1<12A_1=2cH'$; (i) $\sum N_n\le A_1\delta Ts=T/100$; (ii) decreasing-sum comparison and
$\log_+u\le u$ give $48/s$; (iii) $(s/48)(H'/8)(T/50)=H'|I|/19200=2cH'|I|$, two-sided Lemma N with $y=H'/(8A_1\delta)=12.5H's$, Harnack
factor 3, $0.96/24=1/25$. The $(\log(1/(\delta\eps)))^{1/3}$ claim follows because $\log(1/(\delta\eps))=L+\log(200A_1)$ with
$L=600A_1^3K_0/c$, and an $A_1$-counterexample defeats every $K\le A_1$.

**Theorem 7.2 (†)**: (i) correct; (ii) algebra from [BaHa06, Thm 1.2] correct ($\arg\Theta=2\pi\sigma x$, $C=\log\|m\|_\infty$); the
Baranov–Havin statements themselves not checked by me (no source). **Lemma QN** is stated as an open Problem, with the honest
remark that by Thm 7.2 it is equivalent to the case $p=\infty$ and is "a target formulation, not a new result". **Remark 7.5** is
correctly † and "not verified"; values $0.876,0.986,0.9997$ match the hostile's stored output (see §4).

**Markers overall.** †/‡/[numerical]/[failed] placements agree with `AUDIT.md` and with STATUS "Markers used", except R1 (wording).
Remark 4.2 (Nazarov cost $=\infty$) is unmarked; it is (B3) of the write-up, which the hostile audit re-derived ("(B3) The direct proof
… is correct", `audit_hostile.md` line 164) — the blind did not check it, so strictly it is one-pass; it is a side remark (optional O5).

## 4. Scope and honesty

- The question is quoted with its exact location. Checked against the local text of [MNH06] (`data/pdf/P038_scispace.txt`): the
  "we regret to note" paragraph lies on p. 729 (it follows the page header "… 729" and precedes the header "730 …"); the general
  theorem, its $p=\infty$ form and the convention "$\Om\equiv0$ near the origin" lie on p. 730. Both quotes are verbatim; the two "[…]"
  elisions are faithful (STATUS item 12: correct).
- What is and is not ruled out: stated correctly in §1.3 (no analogue of Nazarov's theorem or [Va24, Lemma 1]; neither [MNH, Thm 1]
  nor its one-sided refinement applies; the weights $\omega_\eps$ are nevertheless fully admissible by the classical energy theorem
  and by Theorem C), in §7.1 ("What is missing is a real-variable proof of (QN)"; the case $1\le p<\infty$ "was not addressed") and in
  the abstract ("A real-variable proof of the energy theorem remains open"). The title says "obstruction to the two-step … proof",
  which is exact.
- One overclaim in the abstract: "a naive local form of the quantized majorant lemma **that would give the energy theorem** is false".
  The implication local lemma ⇒ (QN) is only the write-up's sketch, "not verified", and it needs a growth condition that finite energy
  does not imply plus an extraction step "not done in general" (Remark 7.5). Fix R3.
- "Interpretation" (end of §4): the paragraph is labelled heuristic at its end, but opens with the flat assertion "The only obstruction
  is the logarithmic profile" (optional O8).

## 5. Code (`code/`)

- md5s of all 18 files match the table in `STATUS.md`; largest file 2431 bytes ("largest 2.4 KB" correct). **But the folder holds
  18 files (6 `.py`, 1 `.sh`, 11 `.txt`), not "19 text files (6 `.py`, 1 `.sh`, 12 `.txt`)" as `STATUS.md` says** (coordinator item).
- Reran all six scripts from a fresh copy (`/tmp/bm-energy-audit2-jFaN7J`), one thread, pinned to one core
  (`code_audit2/a2_rerun.sh`, summary `code_audit2/a2_rerun_summary.txt`; nothing written into `code/`): all exit 0; all six outputs are
  **byte-identical** to the stored `rerun_*.txt`, and the four with stored originals are identical to those too. Times 1.35, 1.38, 0.45,
  3.94, 36.1, 0.30 s (paper: 1.2, 1.3, 0.5, 4.0, 34.4, 0.3 s). Every value quoted in §8 and Remark 7.5 matches the outputs
  (0.4467/0.6281/0.7903/0.8933; −1.1e−6; 8.79→18.05, increments →19.74; −3.6e−5; 1.9899 and 8.88e−16; 0.875564, 0.985579, 0.999671).
- Independent check: the exact closed form $\hat\psi_L(\xi)=2(\mathrm{Si}\,\xi-\mathrm{Si}(e^{-L}\xi))/(L\xi)$ gives
  $E(\psi_L)L/(2\pi^2)=0.4472,0.6286,0.7905,0.8935$; the FFT values in the paper are about 0.1% low (immaterial; the text after Lemma 4.1
  says 0.628 where the exact value rounds to 0.629; optional O1).

## 6. Build, writing rule, bibliography

- Four `pdflatex` passes in `/tmp/bmerv-audit2-build-PCnIxK`: all exit 0; log has 0 errors, 0 LaTeX/package warnings, no
  overfull/underfull boxes, no undefined references; 13 pages, 459266 bytes (same size as the working-tree PDF). The rebuilt PDF is
  identical to the working-tree `main.pdf` up to CreationDate/ModDate/ID (qpdf comparison), and their `pdftotext` outputs are identical.
  No "??".
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; PDF Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
  "This work was done with Grok Bot and Cursor agents." occurs exactly once (unnumbered Acknowledgments), and these are the only
  company/product names (grep of `main.tex` and the PDF text). No e-mail addresses, URLs, `\url`, `\address`, `\thanks` or
  affiliations ("Cambridge University Press" occurs only as a publisher).
- Bibliography (web check of the uncertain items; the rest from my own knowledge): [MNH06], [BM62], [Dur70], [HJ94], [Koo92] (CSAM 21),
  [HM03a/b], [Va24], [BaHa06] look right. [BeHa15]: pages 581–607 and DOI 10.1007/978-3-0348-0667-1_2 confirmed (it is Chapter 24
  of D. Alpay (ed.), *Operator Theory*; the editor is missing, optional O7). **[KK24]: wrong pages** — Math-Net.Ru and the publisher
  record give Lobachevskii J. Math. 45:4 (2024), **1866–1874** (DOI 10.1134/S1995080224601395), not 1841–1849. Fix R4. *(Withdrawn: this
  claim was wrong. The DOI record gives 1841–1849; see "Confirmation of revision 2".)* [MP07]: the
  issue number is inconsistent between sources (author's CV "51(2)", the DML harvest of Project Euclid "no. 3"; pages 499–511 agree);
  optional O6. [Li26] not checked (as STATUS says).

## 7. Required fixes (all minor; each Old occurs exactly once in `main.tex`)

**R1 (minor; marker accuracy, end of the proof of Theorem A).** Only the hostile audit checked this step for this weight.
- Old: `The verification passes checked this step for $0<\eps\le1$; the extension to all $\eps>0$ is the displayed inequality \newinpaper.`
- New: `The hostile audit checked this step for this weight for $0<\eps\le1$, the range of the original write-up (the blind reconstruction used its own weights, Remark~\ref{rem:blindex}); the extension to all $\eps>0$ is the displayed inequality \newinpaper.`

**R2 (minor; unproved claim in Example 6.2).** Only a lower bound on the order of vanishing follows from $|f|\le{\rm Const}\,e^{-\Om_1}$.
- Old: `The zeros of the resulting $f$ sit at the centres $x_j$, with multiplicity $\lceil\theta_j\rceil$.`
- New: `Since $|f|\le\mathrm{Const}\cdot e^{-\Om_1}$, the resulting $f$ vanishes at each centre $x_j$ with $j>n_0$ to order at least $\lceil\theta_j\rceil$.`

**R3 (minor; overclaim in the abstract).**
- Old: `and a naive local form of the quantized majorant lemma that would give the energy theorem is false.`
- New: `and a naive local form of the quantized majorant lemma, proposed as a step towards the energy theorem, is false.`

**R4 (minor; bibliographic data of [KK24]).** **Withdrawn: this fix was wrong; the original 1841–1849 is correct. See "Confirmation of revision 2".**
- Old: `\textbf{45} (2024), no.~4, 1841--1849.`
- New: `\textbf{45} (2024), no.~4, 1866--1874.`

## 8. Optional suggestions

- O1. After Lemma 4.1 and in §8: the exact values (closed form via Si) are 0.4472, 0.6286, 0.7905, 0.8935; say the FFT values are
  accurate to about 0.1%, or quote the exact ones.
- O2. Remark 3.4: "the rest of the proof is unchanged" — say "with $\Om_1^+$ in place of $\Om_2$", since no bound $\Om_1\ge\Om-C_0$ is
  assumed there.
- O3. Remark 5.4, last sentence: the constant across the endpoint is $2^{1-\beta}\max(\kappa_j,\kappa_{j^+})$.
- O4. §6: $\phi$ denotes $2\pi\sigma x+2g$ after Theorem 6.1 and $\pi\sigma x+g$ in its proof; rename one of them.
- O5. Remark 4.2 is unmarked, but only the hostile audit checked it ((B3) of the write-up); it could carry \onepass.
- O6. [MP07]: Old `\textbf{51} (2007), no.~2, 499--511.` (occurs once) → New `\textbf{51} (2007), 499--511.` unless the issue is verified.
- O7. [BeHa15]: add "D.~Alpay (ed.)" (Chapter 24).
- O8. "Interpretation": Old `\emph{Interpretation.} The only obstruction is the logarithmic profile.` (occurs once) → New
  `\emph{Interpretation.} Heuristically, the only obstruction is the logarithmic profile.`

## 9. For the coordinator

1. `STATUS.md` miscounts `code/`: 18 files (6 `.py`, 1 `.sh`, 11 `.txt`), not 19 (12 `.txt`). All md5s are correct.
2. Verification status of Theorem A: the hostile audit checked this weight for $\eps\in[0,1]$; the blind proved the existence statement
   for $\eps=0$ ($\Om^\natural$) and for every $\eps>0$ ($\Om^\sharp$); the case $\eps>1$ for this weight is ‡ (trivial, verified here).
   The verdict in `AUDIT.md` (line 40) names only $\Om$ ($\eps=0$); the paper's "verified by both passes" is accurate only in the sense
   spelled out in §1.4 (fine, after R1).
3. Proposition 3.3 in general form (‡, constants $2\cdot4^7$, 40, 80): verified here independently (STATUS item 1).
4. Not checked by me: the Baranov–Havin statements behind Theorems 6.1 and 7.2(ii), the sums of [MNH, §2.6.8]/[Va24, p. 10] in
   Lemma 5.1(d), Borichev's lemma in [BeHa15], the arXiv numbering of [Va24], [Li26], and the novelty search.
5. Disclosure: `problem.tex`, which I read before reconstructing, contains a sketch of the obstruction for a different weight; the
   $\eps>0$ argument and the constants are my own.

## Scripts (`code_audit2/`)
`a2_energy_L.py` (+`.txt`): $E(\psi_L)$ exact/FFT, $E(k_j)$, $L(\Om)$, supports, flat tops, $\sum1/j$. `a2_lemmaN_cost.py` (+`.txt`):
Lemma N on random signed Poisson sums, flat tops under $P_\eps$, cost bound on bumps. `a2_rerun.sh` (+`a2_rerun_summary.txt`): fresh
`/tmp` rerun of the six scripts of `code/`. All run single-threaded on one core.

## Confirmation of revision 1

**Verdict: PASS.**

Version checked: `main.tex` md5 `bfec27cebd108c6ef0fee4b7b3beda87`, the same as commit `d053208e` and unchanged at HEAD `11b05be3`. Working-tree `main.pdf` md5 `a700500952c92c18512a70dea937642b`. Compared with the audited file `f1136e8237223cb94132f12dfc2f66ff` (commit `e449fbb2`).

**(a) My fixes are in place.** Each New string of R1–R4 occurs exactly once, and no Old string occurs (checked by script). The range in R1 ("this step … for $0<\eps\le1$") is consistent with the new §1.4 range ("checked by the hostile audit for $0\le\eps\le1$"). The case $\eps=0$ is $\Om$ itself, which the hostile audit also checked.

**(b) The other changes are correct.**
1. §1.4, numerics of the hostile audit. The new wording is accurate. `audit_hostile.md` (lines 258–266) and `code_hostile/check_lemmaH_example.py`, the hostile's only script, compute both examples: the original one (0.065, 0.031, 0.016) and the corrected one (0.876, 0.986, 0.9997).
2. §1.4, qualifications.
   - Theorem A: the qualification agrees with my §9 item 2.
   - Theorem B: the blind's Theorem 3.2 and Proposition 3.4 assume $0<\beta<1$ (`blind_reconstruction.md` lines 187 and 237). The reduction of $\beta=1$ to BM1 is the hostile's (`AUDIT.md` line 23; Remark 5.5(i)).
3. New references, checked against Crossref and arXiv. All three are correct.
   - [Va22]: Proc. Amer. Math. Soc. 150, no. 4, 1601–1611, DOI 10.1090/proc/15805. The arXiv:1911.07364 journal reference agrees.
   - [Va25]: Math. Ann. 391, issue 4, 6057–6072, DOI 10.1007/s00208-024-03071-9. The arXiv:2306.12397 journal reference agrees.
   - [Wei26]: Longben Wei, arXiv:2611.35593 (math.CA, submitted 26 Nov 2026), exact title.

   The novelty sentence describes all three works correctly. None of them contains a result of the type of Theorems A–C or Proposition D; Wei's counterexamples live in $\R^d$ and are of a different kind.
4. §8, "the script's message tests the weaker bound $20$". Accurate: `code/shadow_check.py` line 43 prints "(lemma: <= 20)", while the shadow lemma of Remark 5.5(ii) gives 12.
5. ‡ on Proposition 3.3. Consistent with my §9 item 3.
6. † on Lemmas 5.1 and 5.2. Consistent with `AUDIT.md`. The hostile verdict on line 26 reads "Lemmas 1, N valid, Lemma 2 VALID WITH FIXES". The blind's entry on line 34 records only the Nazarov–Vasilyev construction applied to Hölder shadows.
   - Lemma 5.2: the blind's Proposition 3.4 assumes blockwise Hölder continuity and never states the cost criterion, so the † is exact.
   - Lemma 5.1: the blind's "Lemma R" (lines 76–89) is the same statement. However, the blind lists it among cited results and relies on a re-reading of [MNH, §§2.5–2.7] rather than a proof; its §5 item 2 asks the hostile to re-check it. So the † is conservative but correct.

`STATUS.md` now gives the correct count of `code/` (18 files, 11 `.txt`). `code/` itself is unchanged since `d053208e`.

**(c) Nothing else changed.** `git diff e449fbb2 d053208e -- main.tex` has 12 hunks, with 16 insertions and 10 deletions. They are exactly the 13 announced replacements; the six extra lines are the three new bibitems and their blank lines. All 17 bibitems are cited, and every citation key is defined.

**(d) A fresh build is clean.** I built a fresh copy in `/tmp/bmerv-audit2-rev1-lQ8wg5` with four `pdflatex` passes, each of which exited with status 0. The final log has 0 errors, 0 LaTeX or package warnings, no overfull or underfull boxes, and no undefined references or citations; the text contains no "??".
- The output has 14 pages (461633 bytes).
- Its `pdftotext` output is identical to that of the working-tree `main.pdf`, and the two PDFs differ only in their dates and trailer ID.
- The author line ("Curated by Paata Ivanisvili") and the acknowledgment are unchanged.

There are no new required fixes. O1–O8 remain optional.

## Confirmation of revision 2

**Verdict: PASS.**

Version checked: commit `f6411ff4`. `main.tex` md5 is `00fea530c416f3a966f42c599a7268e9`, and the working tree equals the commit. Working-tree `main.pdf` md5 is `54ac0c92cf7dbb5f3926385deea0f65e`.

**My R4 was wrong, and revision 2 correctly reverts it.**
- What I claimed: in §6 I wrote that "Math-Net.Ru and the publisher record" give 1866–1874.
- What the sources say: only Khabibullin's publication list on Math-Net.Ru (item 29) gives 1866–1874. Math-Net.Ru's own citation entries for the paper give first page 1841, and the DOI record gives 1841–1849.
- Consequences: R4 and my §6 statement are now marked as withdrawn. My revision-1 confirmation that "R4 is in place" confirmed a wrong fix and is withdrawn too.

**(a) The page range matches the DOI record.** Crossref (`api.crossref.org/works/10.1134/s1995080224601395`, deposited by Pleiades) gives:
- B. N. Khabibullin and E. G. Kudasheva;
- "Subharmonic Additions to the Beurling–Malliavin Theorems. I. On the Multiplier";
- Lobachevskii J. Math. 45, issue 4 (April 2024), page 1841–1849.

The bibitem now matches this record. The Springer landing page agrees on the title and authors but shows no pages. OpenAlex refused my request (HTTP 403), so I did not check it.

**(b) The diff is exactly this one replacement.** `git diff d053208e f6411ff4 -- main.tex` shows one changed line (1 insertion, 1 deletion), in the [KK24] bibitem: `1866--1874.` became `1841--1849.`

**(c) A fresh build is clean.** I built a fresh copy in `/tmp/bmerv-audit2-rev2-xnsdwP` with four `pdflatex` passes, each of which exited with status 0.
- The log has 0 errors and 0 warnings (the only match for "warning" is the name of the `infwarerr` package). It has no overfull or underfull boxes and no undefined references.
- The output has 14 pages (461633 bytes), and the text contains no "??".
- Its `pdftotext` output is identical to that of the working-tree `main.pdf`, and the two PDFs are byte-identical apart from their dates and trailer ID.
- The text shows "[KK24] … 45 (2024), no. 4, 1841–1849."
