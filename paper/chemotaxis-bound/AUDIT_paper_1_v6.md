# Paper audit 1 of version 6: chemotaxis-bound (N178)

Paper: "On $\gamma$-uniform $L^\infty$ bounds for a Fokker--Planck flow arising in chemotaxis-enhanced reactions".
Auditor: paper auditor 1, 2026-12-10.

## Header

**Audited files** (commit 2a0fed92):

| file | md5 | notes |
|---|---|---|
| `paper/chemotaxis-bound/main.tex` | `798a096a600546fb9152ce3901c0f539` | 2039 lines |
| `paper/chemotaxis-bound/main.pdf` | `fa098d52d66095678f0ffb52e78e9546` | 51 pages |
| `paper/chemotaxis-bound/STATUS.md` | `a8472570fcfd981c6502af99432b1882` | section "Version 6" |
| `paper/chemotaxis-bound/code/README.txt` | `012c6a0e2fc5e409d2bd3489c2c9ae2d` | |
| `code/log_factor/check_F.py` | `cf2e451d0b1e517ddd80ad8f2fe18f97` | outputs `out_check_234.txt` `b42e3f30f57a474a94cf5dd6c143100d`, `out_check_15.txt` `0c362b2d727996a4afb6c60794c764ec` |
| `code/log_factor_indep/f2_arrival_density.py` | `8b2a781d9316e2193c03ec28a971473b` | output `out_f2.txt` `7499890b4b9f7d7960cf226152a8889c` |
| `code/log_factor_indep/f3_f4_check.py` | `e293b64e5da92aa40f27324dc84b3444` | output `out_f3_f4.txt` `8d6bc39551dd5214de92428af212cb82` |
| `code/log_factor_indep/f3_logspace.py` | `3fc2689d13264567d023d26d74cbe62a` | output `out_f3_logspace.txt` `95b0becb58febcf13b680412e51bbb2f` |
| `code/log_factor_indep/fit_peaks.py` | `29aab43b56bafa6260d9ddd54de83bbb` | output `out_fit_peaks.txt` `6d64c97518eb17c4707b6ef2d5d00f56` |
| `code/log_factor_blind/check_R5_R6.py` | `afed682854477ebe1d87261ab8080e0a` | output `check_R5_R6.out` `4335fa2156cee72f649d54c376480881` |

**Compared with** version 5 (commit 911076fb, `main.tex` md5 `1d55f291fdb99cb70bc380b6dd5a0094`), through the full diff
`git diff 911076fb 2a0fed92 -- paper/chemotaxis-bound/main.tex`.

**Records used**:
- `targets/ROLES.md` (`75d172d33b685f923181b853a76e43d5`).
- In `targets/chemotaxis-bound/`:
  - `constructor_F.md` (`f70c6ea270dc2a0ad26cf681f4a49620`), `audit_hostile_F.md` (`34d35266ad59f6fdd5315b94748fdb0d`),
    `blind_statements_F.md` (`371775d509f43403744da472d7268c18`), `blind_reconstruction_F.md` (`823e155fd6e4707266290d1eab9bdd4a`);
  - `AUDIT.md` lines 1–219, through "Coordinator's verdict, sixth pass" (md5 of these lines `4928f0b4675fa6860dd6aa11e767cd55`; whole
    file `f38732fd25fbb0ea241ab2c900919611`). I did not use the seventh-pass entries;
  - one line of `constructor_E.md` (`3e4201391b61cb0091b516ccca134f36`), line 262, ingredient (L-a), to check the blind
    reconstruction's disclosure.

I did not open `AUDIT_paper_2_v6.md` or the other auditor's folder, and I ran no git write command.

**Scripts**: none written; `code_audit1_v6/` was not created. I reran the seven sixth-pass scripts from fresh copies of `log_factor*/` and
`general_data/` in `/tmp/audit1v6_rerun_190414/`, single-threaded (OMP, OPENBLAS and MKL thread counts set to 1). The clean rebuild is in
`/tmp/audit1v6_build_185228/`.

Line numbers below refer to `main.tex` with md5 `798a096a…`. Theorem, lemma and equation numbers are those of the compiled version 6,
read from the rebuilt `main.aux`; they match the numbering paragraph of STATUS.md.

## Verdict: **PASS WITH FIXES**

I found no mathematical error. The following are correct as stated:
- Theorem N with §9.7;
- Theorem L for $t\ge1$, with §8.6 and the time-1 versions of Proposition 9.13 and of the proof of Theorem L;
- Corollary M and Corollary 9.20;
- the changed Remarks 5.2 and 7.16, Section 11(c) and Section 12.

Every cited result is used within its hypotheses, and every constant I recomputed holds.

The removal of the mark (∗) is justified. Every use of the hitting-density bound in the case $a<1<r_0$ now goes through Lemma 8.21, which
the sixth-pass audit checked and the sixth-pass blind reconstruction proved (its Lemma 5.3).

The † and ‡ marks are placed correctly, and the hostile fixes (1)–(4) are incorporated. The build is clean, the formalities are met, and
every sixth-pass output reproduces.

The two required fixes are wording and numerics only:

- **R1.** A sentence in §1.10 says that the audit-record line seen by the blind reconstruction named only claims that were among its given
  statements. That line also named two lemmas of the write-up that the blind reconstruction was not given.
- **R2.** Remark 7.10(c) quotes $\mathbb E_1\tau=0.453\,\gamma^{-1}\log\gamma$ at $\gamma=10^4$. The quadratures quoted in Remark 9.19(c)
  give $0.4574$, and the stored finer-grid run of the scheme behind 0.453 gives $0.456$.

## Required fixes

### R1. §1.10, the line of the audit record seen by the blind reconstruction (main.tex line 362)

**Problem.** The blind reconstruction's disclosure (`blind_reconstruction_F.md`, lines 29–33) describes the line it saw, `AUDIT.md`
line 181. That line contains the end of the statement of Theorem F8 (Theorem L), Corollary F9 (Corollary M), and the words
"Lemmas F-A, F2 (arrival-window lower bound matching Theorem J)".

Theorem L and Corollary M are among the given statements R1–R6 of `blind_statements_F.md` (as R2 and R3). Lemmas F-A and F2 are not;
they are the clock lemma and the window lemma, Lemmas 9.15 and 9.16 of the paper, and the parenthetical names the window lemma's method.

So the paper's sentence ("the line contained only the names of the claims of the sixth write-up, which are among the statements it was
given") is inaccurate. It repeats a statement of the sixth-pass verdict (`AUDIT.md` lines 208–209: "all of which are stated in
`blind_statements_F.md` anyway"), which is inaccurate on the same point.

The coordinator's judgment that the line is immaterial is supported:
- the line contains no proof;
- the arrival-window idea is also ingredient (L-a) of the fifth-pass write-up, which the blind reconstruction was allowed to read
  (`constructor_E.md` line 262, in its §6);
- the blind reconstruction proved its own window lemma (its Lemma 4.2, with windows of length $16/\gamma$ and a different cut; Remark
  9.19(b)) and used Chebyshev's inequality in place of the clock lemma.

Only the description needs correcting.

**Old** (inside line 362):
```latex
One early search over the whole workspace showed it a single line of the audit record beyond the verdict of the fifth pass; the line contained only the names of the claims of the sixth write-up, which are among the statements it was given, and no proof, and the coordinator judged it immaterial.
```
**New:**
```latex
One early search over the whole workspace showed it a single line of the audit record beyond the verdict of the fifth pass. The line contained no proof. Besides parts of the statements of Theorem~\ref{thm:L} and Corollary~\ref{cor:M}, which it was given, it named two lemmas of the sixth write-up that it was not given, which appear here as Lemmas~\ref{lem:clock} and~\ref{lem:window}, with the words ``arrival-window lower bound matching Theorem~\ref{thm:J}''. The idea of such a lower bound also appears in the write-up of the fifth pass, which it was allowed to read, and it proved its own form of it (Remark~\ref{rem:lower}(b)); the coordinator judged the line immaterial.
```

### R2. Remark 7.10(c), the capture time at $\gamma=10^4$ (main.tex line 823; `code/README.txt` after line 316)

**Problem.** STATUS.md (open point 4) leaves this to the auditors. Remark 7.10(c) states that "$\mathbb E_1\tau$ equals $0.522$, $0.451$,
$0.447$ and $0.453$ times $\gamma^{-1}\log\gamma$" for $\gamma=35,10^2,10^3,10^4$.

Its source is `code/radial_kernel_indep/hitting_check_out.txt`, which gives 0.4533 for $\gamma=10^4$ with `fine=0.01`. In
`hitting_check.py` the mesh width next to the rim is `fine` times $\gamma^{-1/2}$. The same file contains a run with the mesh width and
the time step halved (`fine=0.005`, `dt` from $2\cdot10^{-7}$ to $10^{-7}$), which gives 0.4564.

The value 0.4574 at $\gamma=10^4$ is the one quoted in Remark 9.19(c). It comes from quadratures of $f(1)$, the formula for
$\mathbb E_1\tau$ from the proof of Lemma 9.17:
- the write-up's, in `log_factor/out_check_15.txt`;
- the audit's, in `out_f3_f4.txt` and `out_f3_logspace.txt`;
- the blind reconstruction's, in `check_R5_R6.out`.

So 0.453 is about 1% low at its quoted precision. It is a discretization error, and it is inconsistent with Remark 9.19(c) of the same
paper. The values for $\gamma=10^2$ and $10^3$ agree with the quadratures to three digits (0.4513 against 0.4506, and 0.4474 against
0.4474). The fix uses stored outputs only; no new computation is needed.

**Old** (end of line 823):
```latex
and $\E_1\tau$ equals $0.522$, $0.451$, $0.447$ and $0.453$ times $\gamma^{-1}\log\gamma$ (Lemma~\ref{lem:E} gives $1.5$).
```
**New:**
```latex
and $\E_1\tau$ equals $0.522$, $0.451$, $0.447$ and $0.453$ times $\gamma^{-1}\log\gamma$ (Lemma~\ref{lem:E} gives $1.5$). For $\gamma=10^4$ the value $0.453$ is about $1\%$ low because of the discretization: halving the mesh width and the time step gives $0.456$, and the quadratures of Remark~\ref{rem:lower}(c) give $0.4574$.
```
**README** (`code/README.txt`): insert after line 316 (which ends "the line with fine=0.01)"), with the indentation of lines 313–316:
```
  E_1 tau about 0.456 log(gamma)/gamma for gamma = 1e4 with the mesh width and the time step halved:
                                     the line "from x=1" of the block with fine=0.005 in
                                     radial_kernel_indep/hitting_check_out.txt
```
The value 0.4574 already has its pointer, under "Section 9, Remark 9.19(c) (version 6)".

## Optional suggestions

**O1. Constants of Theorem N in the marker legend (line 364).** The legend says that "the statement of Theorem N was proved independently,
with lemmas of its own, by the blind reconstruction of the sixth pass". The blind reconstruction proved it for $\gamma\gtrsim10^{11}$ with
$c\approx10^{-6}$. That constant is smaller than $4\cdot10^{-6}$, so its result does not give the stated constant. The paragraph after
Theorem N and Remark 9.19(b) say so; the legend could say it too, as it does for Theorem I ("with smaller constants").

Old:
```latex
the statement of Theorem~\ref{thm:N} was proved independently, with lemmas of its own, by the blind reconstruction of the sixth pass.
```
New:
```latex
the statement of Theorem~\ref{thm:N} was proved independently, with lemmas of its own, by the blind reconstruction of the sixth pass, for $\gamma$ larger than about $10^{11}$ and with a constant of about $10^{-6}$ in place of $4\cdot10^{-6}$ (Remark~\ref{rem:lower}(b)); the explicit constants $10^{28}$ and $4\cdot10^{-6}$ were checked by the audit only.
```

**O2. The blind reconstruction's form of Lemma 9.18(b) (line 362).** Its R5 has the constant 0.075, against 0.1, on the window
$r_1-0.036\sqrt v\le\rho\le r_1$ (`blind_reconstruction_F.md`, line 110).

Old:
```latex
and Lemma~\ref{lem:rimbelow}(b) for $\gamma\ge10^4$ in a narrower window.
```
New:
```latex
and Lemma~\ref{lem:rimbelow}(b) for $\gamma\ge10^4$ in a narrower window, with the constant $0.075$ in place of $0.1$.
```

**O3. Remark 8.23(c) (line 1254) and §1.10 (line 362).** "It proved Proposition 8.22 with $K_\flat\le745\gamma^{1/4}$" reads as a
bound on the paper's function $K_\flat$. The blind reconstruction bounded its own constant
$K_4=\max\{640\pi,2.954(16+5.66(\sqrt8+2\sqrt{A_8}))\}$ (`blind_reconstruction_F.md`, line 256).

Old (line 1254):
```latex
It proved Proposition~\ref{prop:quarter} with $K_\flat\le745\gamma^{1/4}$,
```
New:
```latex
It proved the bound of Proposition~\ref{prop:quarter} with $745\gamma^{1/4}$ in place of $K_\flat(\gamma)$,
```
In line 362, the parallel change is "Proposition~\ref{prop:quarter}, with $K_\flat\le745\gamma^{1/4}$" → "the bound of
Proposition~\ref{prop:quarter} with $745\gamma^{1/4}$ in place of $K_\flat(\gamma)$".

**O4. Note for the coordinator** (not a paper change). The sixth-pass verdict (`AUDIT.md` lines 208–209) says that the line seen by the
blind reconstruction contained only claim names "all of which are stated in `blind_statements_F.md` anyway". Lemmas F-A and F2 are not
among them (see R1). An annotation of the record would keep it consistent with the corrected paper. The conclusion that the line is
immaterial stands.

## Checks performed

### 1. Records, diff and numbering
I read the sixth-pass records listed above and the full v5→v6 diff. Version 6 adds:

- §8.6 (Lemmas 8.19–8.21, Proposition 8.22, Remark 8.23);
- the time-1 versions of Proposition 9.13 and of the proof of Theorem L;
- §9.7 (Lemmas 9.15–9.18, eqs. (29)–(30), the proofs of Theorem N and Corollary M, Remark 9.19);
- §9.8 (Corollary 9.20, formerly Corollary 9.15).

It also changes Theorem L to $t\ge1$, Corollary M, Theorem N, §1.10, the marker legend, Remarks 5.2, 7.16, 9.7 and 9.14, Section 11(c)
and Section 12. v5's eqs. (29)–(30) of Section 10 are now (31)–(32). All of these numbers agree with the rebuilt `main.aux` and with
STATUS.md.

### 2. Mathematics

**§8.6.**
- Lemma 8.19 (bathtub on $[t/2,t)$): correct.
- Lemma 8.20. The first step of Proposition 8.12 applies, since Lemmas 8.9 and 8.10 hold for every $a\ge r_1$ and $x>a$. Checked:
  - $t-\ell\ge\frac1{16}-0.0016=0.0609=t_\flat$;
  - $1-a\le1-a_1=0.2929-\gamma^{-1/2}<0.2929$;
  - $v_*=0.8536\gamma^{1/2}-\sqrt2\ge7.1213$, so $v_*t_\flat\ge0.4337>1-a$ and $0.0609v_*-0.2929\ge0.1408>0$;
  - both terms of Lemma 8.11 increase in $1-a$;
  - the exponent of the second term is about $0.0111\gamma-C\gamma^{1/2}$ (paper: "at least $0.011\gamma-C\gamma^{1/2}$"), so
    $C_5<\infty$.
- Lemma 8.21. $16C_F\le10.48$. For $a\ge1$, $C_F\gamma^{1/2}/s\le8C_F\gamma^{1/2}$ on $[\frac18,\infty)$. For $a<1<r_0$, the split at
  $\frac1{16}$ is correct: $\tau_1+\sigma\in B\subset[\frac18,\infty)$ forces $\tau_1\ge\frac1{16}$ or $\sigma\ge\frac1{16}$. And
  $C_5\le(C_5/10)\gamma^{1/2}$ for $\gamma\ge100$.
- Proposition 8.22, case by case:
  - Case 1: Proposition C at a time $t-\varepsilon\ge\frac18$.
  - Case 3: $64+16\sqrt2=86.63\le86.7$.
  - Case 4: $16+4\sqrt2(2\sqrt2+2A_\flat^{1/2})=32+11.314A_\flat^{1/2}$.
  - Case 5: $e^{1/4}\cdot86.7=111.33\le111.4$.
  - Case 6: $e^{1/4}(40+8.5(2\sqrt2+2A_\flat^{1/2}))=82.23+21.83A_\flat^{1/2}$.
  - $A_\flat\ge104.8$ gives $82.3+21.9\sqrt{104.8}=306.5\ge111.4$, so $K_\flat$ dominates every case, and $K_\flat\le C_7\gamma^{1/4}$.
- Remark 8.23(b). With $C_5=1350.7$, the value $C_7=640$ is admissible: $640\pi\le640\gamma^{1/4}$ because $\gamma\ge100>\pi^4$, and
  $(82.3+21.9A_\flat^{1/2})/\gamma^{1/4}$ decreases in $\gamma$, from 290.2 at $\gamma=100$.
- Remark 8.23(c) agrees with the blind reconstruction's Lemma 5.3 and R4:
  - its $\varepsilon_{16}$ uses the time $\frac1{16}-16\gamma^{-2}\ge0.0609$ and $1-a_1<0.2929$, so $\varepsilon_{16}\le\varepsilon_5$
    pointwise and $C_{16}\le C_5$; its bound therefore gives Lemma 8.21 as stated;
  - its Case 6 uses Lemma 9.10 at $a_1$.

**Proposition 9.13 at time 1.**
- The identity (28) and its strong-Markov justification are as in v5. The three events $G^c$, $\{\tau_a<\frac14\}$ and
  $G\cap\{\frac14\le\tau_a<1\}$ cover $\{\tau_a<1\}$.
- Part (i):
  - Markov property at $\frac14$ and Proposition 8.22 at $\frac34$.
  - $\mathbb E\vartheta(\mathcal A_{1/4})^2\le2+8\pi(\sqrt2+\sqrt{r_0^2+3})^2$ (Lemma 9.2).
  - $G^c\subset\{\tau_{2r_0}<\frac14\}$, and Lemma 9.9 applies with $c=r=r_0\ge2a_1>1$ and $V=\frac14$.
  - $k_\flat r_0\varepsilon^{1/2}\le C\gamma^{7/4}e^{-\gamma/16}$.
- Part (ii): $v-\frac14\in(\frac12,\frac34]$, and $1.78\sqrt2=2.517\le2.52$.
- Part (iii):
  - $\mathcal A_{\tau_a}\ge\mathcal A_{1/4}\ge\alpha_0$ on $G$.
  - Lemma 8.21 on $[\frac18,\infty)\supset[\frac14,1)$.
  - Lemma 9.11 (all $\alpha,V>0$) with $V=\frac34$.
  - $z^2=12r_0^2/b^2\in[1,48\gamma]$, using $2\le b\le\max\{r_0,2\}$, $r_0\ge2a_1>1.4$ and $r_0\le4\gamma^{1/2}$.
  - $\operatorname{arcsinh}z\le\log(3z)\le\frac12\log(432\gamma)$; $J_a(\frac34)\le J_a(\frac32)\le37.9$; $b/a^2\le4$; $b/a\le2\sqrt2$.
  - $\vartheta(\alpha_0)\le1+4\sqrt\pi r_0\le1+28.4\gamma^{1/2}$ ($16\sqrt\pi=28.36$).
  - $\mathbb P_a(\tau_b<\frac34)\le\varepsilon(\gamma,\frac34)$ (Lemma 9.9 with $c=\max\{a,1\}$).
  - $\gamma^{5/2}e^{-\gamma/8}$ is bounded.

**Proof of Theorem L at time 1.**
- Reductions: Step 0 at time 1. The three kinds of target sets form a finite partition, since the shells partition
  $[r_1/2,\gamma^{1/4})$.
- Targets near the origin: Proposition C with $\delta=r_1/2$, $\delta^2=\frac18\le\frac12$.
- Far starts ($r_0>40$), using the first inequality of Theorem 9.3 with $s=\frac34$:
  - $\sqrt{4\pi/3}=2.0466\le2.05$; $4\sqrt{3/4}=3.464\le3.47$; $\sqrt{8\pi/3}\cdot3.47=10.04\le10.1$.
  - Chapman–Kolmogorov gives $\mathbb ED_{1/4}(R_{3/4},r)=D_1(r_0,r)$.
  - $p'\le\mathbb P(\tau_{r_0/4}<2)\le e^{-r_0^2/21}$, and $1+2.05r_0\le2.1r_0$.
  - Case (a): $2.1(8/40+4)=8.82\le9$.
  - Case (b): Corollary 8.7(b) on $[\frac12,1)$.
  - Cases (c) and (d): the $\bar M$ bound on $[\frac12,1)$, and $r_0^3e^{-r_0^2/42}$ is bounded.
- Large targets:
  - $r\ge3.16$; $8/r^2\le0.8$; $(4/r)2\sqrt2\le3.578\le3.58$; $8(8C_F)^{1/2}=18.313\le18.32$; total $22.70\le22.7$.
  - $\rho=r$: $8/r^2+8/r\le3.33\le3.4$. $r/2<\rho<r$: $\le6.8$.
  - The ‡ case $\rho\le r/2$: $H(\rho)\ge H(r/2)=H(r)+\frac\gamma4\log2$, and $2^{-\gamma/4}C_7\gamma^{1/4}$ is bounded.
  - $1.78/\sqrt{3/4}=2.0554\le2.06$.
- Shells:
  - $r_0<2a$: $k_\flat(12.2+4.12\gamma^{1/4})$, since $2\cdot2.0554=4.111$.
  - $r_0\ge2a$: Proposition 9.13, with $\gamma^{1/4}a\le\gamma^{1/2}$.
- Remark 9.14(a)–(d) are accurate. In (d), the blind reconstruction's R2 does use $s=\frac12$ for far starts and large targets
  (`blind_reconstruction_F.md`, lines 292–316).
- Remark 9.7: v5's † sentence is replaced by a correct pointer to Proposition 8.22.
- The paragraph after Lemma 8.16 is accurate.

**Theorem N and §9.7.**
- Lemma 9.15: $\mathcal A_{\tau_1}=\frac2\gamma(L+2\sqrt2N_{\tau_1})$; $\lambda^2\alpha_1=\gamma L/32$; the lower tail is
  $e^{-\gamma L/64}$; the total is at most $2.5s_0^{-\gamma/256}$.
- Lemma 9.16:
  - $e^{-1-1/(12\mu)}(2\pi)^{-1/2}\ge0.14671\ge0.1467$ for $\mu\ge250$.
  - $0.1467\cdot8^{-1/2}=0.05187\ge0.0518$, and $0.0518/1.01=0.05129\ge0.0512$.
  - $w_2=50/(\mu-1)\le0.2008\le0.201$; $\mathbb P(S>w_2)\le\frac1{200}$ by Markov's inequality.
  - $65.5/(\mu-1)\le526.4/\gamma\le0.0203\eta$; $2C_F/200\le0.0066$.
  - $0.0512-0.0203-0.0066=0.0243\ge0.023$.
- Lemma 9.17:
  - The first term is $(0.82843\log\gamma-0.13477)/\gamma$ and the second $1.8009/\gamma$, under the printed $0.8285$, $0.1348$ and
    $1.801$; and $0.8285\log\gamma+1.67\le2\log\gamma$ for $\log\gamma\ge1.426$.
  - The note after the lemma is accurate: the blind reconstruction's proof of R6 uses the function and the split at
    $\zeta_c=2\sqrt2/\kappa$ of the proof of Lemma 7.7 (`blind_reconstruction_F.md`, line 97).
- Lemma 9.18:
  - $\rho_+\le0.2828$; $\mu'\rho_+/2=3.4136-2.83\gamma^{-1/2}\ge3.2136$; $e^{-3.21}\le0.0404$; $2e^{-4}+0.0404+2e^{-125}=0.07703\le0.0771$.
  - $|I|\le(8+2\sqrt2)u^{1/2}=10.828u^{1/2}$; $r_1+\rho_+\le0.98995$; $0.9229^2/(0.990\cdot10.83)=0.07944$; $0.0794\sqrt2=0.11229\ge0.112$.
  - $\mathbb P(|N|\ge0.1)=0.9203$, and $0.112\cdot0.920=0.10304\ge0.103$.
  - Item 5 of STATUS.md's "Proof details new in the paper" is correct: in the proof of Lemma 4.1, only case (ii) of part (a) uses the
    start $|z|=1$ and the condition on $s$. That case concerns paths staying above $r_1+\rho_+/2$, so it is empty for the start $r_1$.
- Proof of Theorem N:
  - The parameters and (G1)–(G4) are as stated.
  - The ‡ persistence holds. In (G2), the derivative of $\frac14\log_2\gamma-\log_2\log\gamma$ is $(\gamma\ln2)^{-1}(\frac14-1/\ln\gamma)>0$
    for $\gamma>e^4$. In (G4), the ratio $\propto\gamma^{1/4}e^{-\gamma^{1/2}/128}$ decreases for $\gamma>4096$; in (G3) the ratio
    decreases faster than exponentially.
  - Step 1: $e^{-1/4}(4\pi)^{-1/2}=0.219696\ge0.2196$ (hostile fix 1).
  - Steps 2–4 use Lemmas 9.15–9.18 within their hypotheses: $s'\ge\frac12$, $2.6\cdot10^4/\gamma\le U_k\le s'/100$,
    $J_k-w\subset W_0$, and (G3) via $T\le\gamma^{1/2}$.
  - Step 3: $0.05/\sqrt2=0.03536\ge0.0353$, and $0.05\cdot0.69/10=0.00345\ge0.0034$.
  - Step 4: $\frac12(0.023-0.01)=0.0065$.
  - Step 5: $0.0065\cdot17^{-1/2}\cdot0.0353=5.565\cdot10^{-5}$; $0.2196\cdot5.5\cdot10^{-5}=1.208\cdot10^{-5}$;
    $1.2\cdot10^{-5}/(4\ln2)=4.328\cdot10^{-6}\ge4.32\cdot10^{-6}$ (the disclosed rounding).
  - Step 6: $0.93\cdot4.32=4.018\ge4$; $B\subset B_{r_1}$ gives the essential supremum over $B_{r_1}$ (optional item m5).
- Corollary M: Theorem N with $T=t\in[1,2]\subset[1,\gamma^{1/2}]$ and $t^{-1}\ge\frac12$, together with Theorem L; the logarithmic
  bounds hold.

**§9.8 and the changed remarks and sections.**
- Corollary 9.20 (still †):
  - $\log(\pi K_*^2/(2\sigma))$ with $K_*=C\gamma^{1/2}\log\gamma$ gives $\log\gamma+2\log\log\gamma+\log\sigma^{-1}+C$.
  - With Theorem K and the start time 2 it gives $\frac12\log\gamma+\log\sigma^{-1}+2\log(1+\varrho)+C$.
  - The lower half follows from Theorem N at $T=1$, since the target set lies in $B_{r_1}$.
  - The paragraph after it is accurate and says "proved only granting Remark 5.2" (hostile fix 3).
- Remarks 5.2 and 7.16: the new sentences agree with Corollary 9.20.
- Section 11(c): the fits and slopes match `out_fit_peaks.txt` (optional item m6 incorporated).
- Section 12:
  - The paragraph after Conjecture 12.1 is right: $\log\gamma\le\log(\gamma T^2)\le2\log\gamma$ for $T\le\gamma^{1/2}$.
  - The paragraph after Problem 12.5 is right.
  - Corollary M answers v5's Problem 12.7, whose text asks exactly this.
  - The display before the new Problem 12.7 holds.
  - In the paragraph after Problem 12.7, the density on $[T/4,\infty)$ is at most $8C_F\gamma^{1/2}/T+C_5$.

### 3. Removal of (∗)
- The macro `\twoaudits` had 9 occurrences in v5, counting its definition, and has none in v6. There is no "(∗)" in the PDF text.
- In v6, the bound for the case $a<1<r_0$ is used in Proposition 9.13(iii), in Cases 4 and 6 of Proposition 8.22 (which enter parts (i)
  and (ii), the far starts and the shells), in Theorem L and in Corollary M. All these uses rest on Lemma 8.21, whose case $a<1<r_0$ is
  the blind reconstruction's Lemma 5.3. That lemma is proved from the arrival-density bound (Corollary 8.7), the bound $\bar M$ after
  a lag (its Lemma 5.2, from the results that are Lemmas 8.9 and 8.10 here) and its own re-proof of Lemma 8.11 (its Lemma 5.1).
- The time-1 proof does not use Lemma 8.16. The far-start levels in $[a_1,1)$ use only $\bar M$.
- This matches the sixth-pass verdict, which closes the dependence recorded in the fifth-pass verdict (blind reconstruction F, Lemma 5.3)
  and lists Lemmas F5 and F6 and Proposition F7 as verified by two passes.

### 4. Markers, legend and §1.10
- † was removed from Lemma 8.11. The hostile audit re-derived it ("now checked twice", `audit_hostile_F.md` §8), and the blind
  reconstruction re-proved it as its Lemma 5.1.
- † was moved from the first sentence of Lemma 8.16 to its "More precisely" sentence; the verdict closes the weak form.
- The † sentence of Remark 9.7 was removed.
- † is on Lemmas 9.15 and 9.16 (checked by the hostile audit only, per the verdict) and stays on Corollary 9.20.
- The macro `\onepass` occurs 22 times in v5 and 26 times in v6, counting its definition, as STATUS.md states.
- The ‡ items are the persistence of (G1)–(G4) and the case $\rho\le r/2$ via $K_\flat\le C_7\gamma^{1/4}$. The roundings
  ($4.32\cdot10^{-6}$, $18.32$) are disclosed in §1.10 as unseen by both checks.
- The legend (line 364) is accurate:
  - The proof of Theorem L uses no †-marked statement. The bound $e^{H(y)}q_v(a_1,y)\le e^{1/4}(40+8.5v^{-1/2})$ and the first step of
    Proposition 8.12 are unmarked.
  - The proof of Theorem N uses only Lemmas 9.15 and 9.16 among †-marked statements. Lemma 7.7 is only mentioned. Lemma 7.8 (†) is
    cited only inside the proof of Lemma 9.16, for the squared-Bessel identification, which §8.1 also gives.
- §1.10 "Results added in version 6" is accurate, except the disclosure sentence (R1).

### 5. Hostile fixes and optional items
- (1) 0.2196: lines 1690 and 1730.
- (2) Lemma 8.21 is credited as the argument of Lemma 8.16: Remark 8.23(a), the paragraph after Lemma 8.16, and §1.10.
- (3) The route statement is "granted": Corollary 9.20, the paragraph after it, and §1.10.
- (4) $\|\mathbf 1_S\|=\int_S\rho\,d\rho$ in the proof of Theorem N and in Lemma 9.18(c).
- Optional items m5 (essential supremum over $B_{r_1}$) and m6 (the numerics cannot separate the two laws) are incorporated.

### 6. Formalities and build
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 43) and `pdfauthor` (line 6); `pdfinfo` gives the same Author for the
  committed and the rebuilt PDF.
- The acknowledgment sentence required by ROLES.md appears exactly once in `main.tex` (line 1973) and once in the PDF text.
- A grep of the source and the PDF text found no other company or product names, e-mail addresses or URLs. The `\nolinkurl` paths
  (line 1844) are repository paths, as in v5.
- Clean rebuild: four `pdflatex` passes on a fresh copy of `main.tex` in `/tmp/audit1v6_build_185228/` gave 51 pages.
  - The final log has 0 errors, no LaTeX or package warnings (the only match of "warning" is the banner of the package `infwarerr`), no
    undefined references and no overfull or underfull boxes.
  - The PDF text has no "??".
  - The rebuilt PDF is not byte-identical to the committed one, as expected for a rebuild, but their `pdftotext` outputs are identical.

### 7. Numerics (reproduction only; owner directive respected)
The reruns used one thread and fresh copies; each stored output in the copy was first checked to be identical to the repository's.
Results:

- `check_F.py 2 3 4`: identical, except the script paths in two warning lines, as the README notes (lines 265–268).
- `check_F.py 1 5` (with `PYTHONPATH=../general_data`): identical; the scipy warning goes to standard error.
- `f2_arrival_density.py`: identical.
- `f3_f4_check.py`: identical.
- `f3_logspace.py`: identical, except the script paths in four warning lines.
- `fit_peaks.py`: identical.
- `check_R5_R6.py`: identical.

By the file timestamps, the six short runs wrote their outputs between 19:04:23 and 19:04:35. `f2_arrival_density.py` ran from
19:05:10 to 19:07:47 (157 s; README: 160 s).

Quoted numbers checked against the outputs:

- Remark 8.23(b): $\varepsilon_5$ peaks at 1350.7 at $\gamma=308.3$; $\varepsilon_5(100)=421.7$; $\varepsilon_5(3000)=5.681\cdot10^{-6}$
  (`out_check_234.txt` part 3).
- Remark 8.23(c): $C_{16}=982.0$ at $\gamma=290$ (R4 line of `check_R5_R6.out`).
- (G2), (G3), (G4) first hold at $\log_{10}\gamma=26.25$, 2 and 6.25 (part 4).
- Remark 9.19(c):
  - The seven capture-time ratios 0.4506, …, 0.4780 are identical in `out_check_15.txt` and `out_f3_logspace.txt`, in `out_f3_f4.txt`
    for $\gamma\le10^4$, and in `check_R5_R6.out` for $\gamma\le10^6$.
  - The write-up's range is 0.7140–0.8204, i.e. "0.71 to 0.82". The audit's range on the rows $v\ge8/\gamma$ is 0.7281–0.8197, i.e.
    "0.728 to 0.820", and its diagonal minimum over all rows is $0.6598\ge0.659$.
  - The blind range is 0.7324–0.8873, i.e. "0.73 to 0.89".
  - The reflected value is 0.7979 (`out_f3_f4.txt`, last line).
  - The window minimum is 0.23659–0.24196, i.e. "0.2366 and 0.2420".
  - $sf(s)/\gamma^{1/2}$ is 0.1230–0.1408.
  - The blind window constant is at least 0.0627.
- Section 11(c): $0.0328+0.00766\log\gamma$ (residual 0.0018); $0.0544\gamma^{0.0687}$ (residual 0.0003); slopes 0.00592–0.00889;
  $1/(16\pi^{3/2})=0.01122$.
- Remark 7.10(c): see R2 (`radial_kernel_indep/hitting_check_out.txt`: 0.5221, 0.4513, 0.4474, 0.4533 with `fine=0.01`; 0.4564 with
  `fine=0.005`).

### 8. Cross-references
All `\ref`s resolve, and the references in the new text point to the intended results:

- `lem:density8`, `prop:quarter`, `lem:clock`, `lem:window`, `rem:lower`, `cor:delaygeneral`;
- Problem 12.7 = `prob:exponent`;
- "the paragraph marked ‡ after Step 5" of the proof of Theorem 9.4.

## Confirmation of revision 1

**Verdict: PASS.** Both required fixes are applied, my R1 verbatim and my R2 in an equivalent, slightly more precise wording. No change
of revision 1 introduces an error or an overclaim, and the build is clean.

**Checked files** (commit 2e7f5bd4): `main.tex` md5 `1eef525f783712039711d283f998687e` (2041 lines), `main.pdf` md5
`96c2327b9a360424ea7a6dd49107d96d` (51 pages), `code/README.txt` md5 `ec628014668e4e3f33b1e743ed24b83a`; the working-tree files and
the committed files are identical. I read the full diff `git diff 2a0fed92 2e7f5bd4 -- paper/chemotaxis-bound/main.tex
paper/chemotaxis-bound/code/README.txt` word by word, and the top section of STATUS.md ("Version 6, revision 1"). The diff consists of
exactly the 14 replacements and 2 README edits that STATUS.md lists, and nothing else. I did not open the other auditor's report, and
I ran no git write command.

### (a) My fixes
- **R1** (line 362): my new text appears verbatim, once, and the old sentence is gone. The paragraph reads correctly around it.
- **R2** (line 823): merged as "the mean of the computed density is 0.522, …, 0.453 times $\gamma^{-1}\log\gamma$ (Lemma 7.7 gives 1.5
  for $\mathbb E_1\tau$)", followed by my discretization sentence, ending "the quadratures of the exact formula in Remark 9.19(c) give
  $\mathbb E_1\tau=0.4574\,\gamma^{-1}\log\gamma$". This is equivalent to my R2 and more precise:
  - `hitting_check.py` computes `mean = trapezoid(T1*F1, T1)` from the computed density `F1`, whose computed mass is 1.00000, so "the
    mean of the computed density" describes the quoted numbers exactly.
  - "The exact formula" is right: $\mathbb E_1\tau=f(1)$ holds with equality. Dynkin's formula up to $\tau\wedge\tau_c$ gives
    $\mathbb E_1[\tau\wedge\tau_c]=f(1)-f(c)\,\mathbb P_1(\tau_c<\tau)$, and $f(c)\,\mathbb P_1(\tau_c<\tau)=O(c^{2-\gamma/4})\to0$.
    Remark 9.19(c) already rests on this equality.
- **README** (after line 316): my two pointer lines are inserted verbatim, under the heading line "mean of the computed density of tau,
  about 0.456 log(gamma)/gamma for gamma = 1e4 with the mesh width and the time step halved:", with the same wording as the paper.
  Line 313 now says "the mean of the computed density of tau".
- **Optional O1–O3**: verbatim (line 364; line 362; lines 362 and 1254). O4 is addressed in the record: the correction to the
  coordinator's sixth-pass verdict in `AUDIT.md` (lines 234–238) states the point accurately.

### (b) The other changes
Each is correct and claims no more than the records support:

- **Line 356** (version-3 paragraph). "Were therefore marked †", followed by "(since version 6 only the explicit bounds $\varepsilon(\gamma)$
  and $A(\gamma)$ keep the mark; see below)". This is accurate: Lemma 8.11 and the first sentence of Lemma 8.16 are unmarked, and the
  mark remains only on the "More precisely" part of Proposition 8.12 (the bound $\varepsilon(\gamma)$ with its values and its
  monotonicity) and on the bound $A(\gamma)$ of Lemma 8.16.
- **Line 362.** "Theorems N (in the form $\|P_T\rho_0\|_\infty\ge c\gamma^{1/2}T^{-1}\log\gamma$) and L": this is statement R1 of
  `blind_statements_F.md`, verbatim.
- **Lines 1110 and 1212.** "Increasing function $s\mapsto(t-s)^{-1/2}$" is correct, since the function increases as $s\uparrow t$. The
  bathtub bounds are unchanged and correct.
- **Lines 1385–1387** (Remark 9.7). The blank line falls between the ‡ argument for $1<T\le2$ and the sentence on Theorem L and
  Proposition 8.22, outside any math environment. The ‡ now visibly covers only the argument.
- **Line 1634.** "The intermediate bound $(0.8285\log\gamma+1.67)/\gamma$ was checked by the audit only" is accurate:
  - the blind reconstruction's $1.25\gamma^{-1}\log\gamma$ does not imply that bound for $\gamma\ge100$, since $1.25\log\gamma$ exceeds
    $0.8285\log\gamma+1.67$ once $\log\gamma>3.96$;
  - the proof of Theorem N uses only $\mathbb P_1(\tau>4\gamma^{-1}\log\gamma)\le\frac12$, which follows from
    $\mathbb E_1\tau\le2\gamma^{-1}\log\gamma$, and both checks give that bound. The legend therefore stays accurate.
- **Line 1769.** "Inside $c^{-1}(\cdot)$ the coefficient of $\log\gamma$ is exactly 1 and that of $\log\log\gamma$ exactly 2" agrees with
  $c^{-1}(\log\gamma+2\log\log\gamma+\log\sigma^{-1})$. No "2/c" remains, and lines 335, 552, 903 and 1940 use the same convention
  ("the coefficient 1 of $\log\gamma$", "the additive term $2c^{-1}\log\log\gamma$").
- **Line 1958.** The citation now matches the argument. The density on $[T/4,\infty)$ is at most $8C_F\gamma^{1/2}/T+C_5$, by the
  decomposition $\tau_a=\tau_1+\sigma$ of the proof of Lemma 8.21, Corollary 8.7 and Lemma 8.20.

### (c) Build
- Four `pdflatex` passes on a fresh copy of `main.tex` (md5 `1eef525f…`) in `/tmp/audit1v6_rev1_build_192925/` all exited with
  status 0.
- The final log has 0 errors and 0 LaTeX or package warnings (the only match of "warning" is the banner of the package `infwarerr`).
  It has no undefined references, no rerun request (`rerunfilecheck`: `main.out` unchanged) and no overfull or underfull boxes.
- The output has 51 pages, and the PDF text has no "??". The `pdftotext` output of the rebuild is identical to that of the committed
  `main.pdf`.
- Author "Curated by Paata Ivanisvili". The acknowledgment sentence occurs once in the source and once in the PDF text. There are no
  other names, e-mail addresses or URLs.
- The new passages render correctly, with all references resolved (Lemmas 9.15 and 9.16, Theorem J, Remark 9.19(b), Proposition 8.22,
  Lemmas 7.7, 8.20 and 8.21).
