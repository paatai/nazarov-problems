# Paper audit 2 — version 6 — chemotaxis-bound (N178)

"On $\gamma$-uniform $L^\infty$ bounds for a Fokker--Planck flow arising in chemotaxis-enhanced reactions"

Auditor: paper auditor 2 (independent of auditor 1; auditor 1's report and folder were not opened). No git write command was run.
Date: 2026-12-10.

## Header

**Audited files (commit 2a0fed92).**

| file | md5 | notes |
|---|---|---|
| `paper/chemotaxis-bound/main.tex` | `798a096a600546fb9152ce3901c0f539` | 271516 B, 2039 lines |
| `paper/chemotaxis-bound/main.pdf` | `fa098d52d66095678f0ffb52e78e9546` | 51 pages |
| `paper/chemotaxis-bound/STATUS.md` | `a8472570fcfd981c6502af99432b1882` | section "Version 6" read |
| `paper/chemotaxis-bound/code/README.txt` | `012c6a0e2fc5e409d2bd3489c2c9ae2d` | `code/` at 2a0fed92 |

**Compared with.**
- Version 5 (FINAL): `main.tex` from commit 911076fb (md5 `1d55f291fdb99cb70bc380b6dd5a0094`), extracted read-only to /tmp. I reviewed the full diff (405 changed lines).
- Record: `targets/chemotaxis-bound/AUDIT.md` (md5 `f38732fd25fbb0ea241ab2c900919611`) up to and including "Coordinator's verdict, sixth pass". The later seventh-pass entries were ignored.
  Also `constructor_F.md` (`f70c6ea270dc2a0ad26cf681f4a49620`), `audit_hostile_F.md` (`34d35266ad59f6fdd5315b94748fdb0d`),
  `blind_statements_F.md` (`371775d509f43403744da472d7268c18`), `blind_reconstruction_F.md` (`823e155fd6e4707266290d1eab9bdd4a`), and
  `targets/ROLES.md` (`75d172d33b685f923181b853a76e43d5`).

**Scripts.** None written; `code_audit2_v6/` was not created. Following the owner directive, I only reran two short stored scripts, from fresh /tmp copies with `PYTHONDONTWRITEBYTECODE=1`:
- `code/log_factor_indep/f3_logspace.py` (3.1 s);
- `code/log_factor/check_F.py 1` (0.9 s).

Both reproduce their stored tables (`out_f3_logspace.txt`; part (1) of `out_check_15.txt`) digit for digit.

Builds were done in `/tmp/audit2_v6_build_20261210_190636` (clean rebuild) and `/tmp/audit2_v6_fixtest` (the fixes below applied to a copy).

## Verdict: PASS WITH FIXES

The mathematics of version 6 is correct as far as I can check:
- Theorem N (§9.7) with Lemmas 9.15–9.18 and conditions (G1)–(G4);
- Theorem L for $t\ge1$, with §8.6 (Lemmas 8.19–8.21, Proposition 8.22), Proposition 9.13 at the time 1 and the time-1 proof;
- Corollary M and Corollary 9.20.

The statements match their proofs, and the markers match the sixth-pass verdict. The formalities and the clean rebuild pass.

Four minor text fixes are required: one stale marker statement, one inaccurate sentence in the disclosure of the verification, one mixed convention, and one inconsistent numerical value. None of them affects a stated result.

## Required fixes

Line numbers refer to `main.tex` md5 `798a096a…`. Each old string occurs exactly once. I applied all four fixes, together with O1 and O2 below, to a /tmp copy and ran four pdflatex passes: 0 errors, 0 warnings, 0 overfull and 0 underfull boxes, 51 pages, no "??".

### Fix 1 — line 356 (§1.10, "Results added in version 3"): stale marker statement

Old:
```
Lemmas~\ref{lem:tail} and~\ref{lem:densitya}, which are therefore marked~\onepass.
```
New:
```
Lemmas~\ref{lem:tail} and~\ref{lem:densitya}, which were therefore marked~\onepass{} (since version~6 only the explicit bounds $\varepsilon(\gamma)$ and $A(\gamma)$ keep the mark; see below).
```

Reason. In version 6:
- Lemma 8.11 carries no mark (line 1049).
- Lemma 8.16 is marked only on its explicit part $A(\gamma)$ (line 1114).
- Proposition 8.12 keeps † on $\varepsilon(\gamma)$, its value $51.4$ and its monotonicity (line 1064).

The last sentence of the version-6 paragraph (line 362) says this, but the version-3 paragraph still says, in the present tense, that both lemmas "are" marked.

### Fix 2 — line 362 (§1.10, "Results added in version 6"): disclosure of the search line seen by the blind reconstruction

Old:
```
the line contained only the names of the claims of the sixth write-up, which are among the statements it was given, and no proof, and the coordinator judged it immaterial.
```
New:
```
the line contained only names of claims of the sixth write-up and no proof; besides statements it was given, it named a lower bound for the arrival density in a window, matching Theorem~\ref{thm:J}, an ingredient that the write-up of the fifth pass, which the blind reconstruction was allowed to read, already lists. The coordinator judged the line immaterial.
```

Reason. By the blind's own disclosure (`blind_reconstruction_F.md` §0.2) and line 181 of `AUDIT.md`, the line also contained "Lemmas F-A, F2 (arrival-window lower bound matching Theorem J)". These are Lemmas 9.15 and 9.16 of the paper, and `blind_statements_F.md` (R1–R6) contains no such statement. So "which are among the statements it was given" is inaccurate. The ingredient is item (L-a) of `constructor_E.md` §6, which the blind was allowed to read.

The coordinator's verdict says the names "are stated in `blind_statements_F.md` anyway". That wording is inaccurate on the same point (for the coordinator's information). Its conclusion is unaffected: the line was immaterial, since the blind's window lemma (its Lemma 4.2, with windows of length $16/\gamma$ and its own cut) and its Chebyshev clock bound are its own.

This answers STATUS open point 3. The novelty sentence (the other half of that point) is fine; see check F.

### Fix 3 — line 1767 (paragraph after Corollary 9.20): mixed convention for coefficients

Old:
```
the coefficient of $\log\gamma$ is exactly $1$ and that of $\log\log\gamma$ exactly $2/c$
```
New:
```
inside $c^{-1}(\cdot)$ the coefficient of $\log\gamma$ is exactly $1$ and that of $\log\log\gamma$ exactly $2$
```

Reason. Elsewhere the paper counts coefficients inside $c^{-1}(\cdot)$:
- line 903: "The coefficient $\frac12$ of $\log\gamma$ is a quarter of the coefficient $2$ in the bound $t_{13}\le c^{-1}\log(\gamma^2/\sigma)$";
- line 552: "the coefficient of $\log\gamma$ is then $1$, with the additive term $2c^{-1}\log\log\gamma$".

In that convention, the coefficient of $\log\log\gamma$ in $c^{-1}(\log\gamma+2\log\log\gamma+\log\sigma^{-1})$ is $2$. As written, the sentence pairs $1$ (inside) with $2/c$ (outside).

### Fix 4 — line 823 (Remark 7.10(c)): two values for $\mathbb E_1\tau$ at $\gamma=10^4$

Old:
```
and $\E_1\tau$ equals $0.522$, $0.451$, $0.447$ and $0.453$ times $\gamma^{-1}\log\gamma$ (Lemma~\ref{lem:E} gives $1.5$).
```
New:
```
and the mean of the computed density is $0.522$, $0.451$, $0.447$ and $0.453$ times $\gamma^{-1}\log\gamma$ (Lemma~\ref{lem:E} gives $1.5$ for $\E_1\tau$); at $\gamma=10^4$ the quadratures of the exact formula in Remark~\ref{rem:lower}(c) give the more accurate value $\E_1\tau=0.4574\,\gamma^{-1}\log\gamma$.
```

Reason. Remark 9.19(c) (line 1748) gives $0.4574$ at $\gamma=10^4$ for the same quantity. Three independent quadratures of $f(1)$ agree on that value: the write-up's, the audit's, and the blind's (`log_factor_blind/check_R5_R6.out`, line "10000 0.4574"). I reproduced the first two.

The value $0.453$ in Remark 7.10(c) is, by `code/README.txt` lines 313–316, the mean of the hitting density computed by the second-pass solver (`radial_kernel_indep/hitting_check_out.txt`, line with fine=0.01: $0.4533$). The same stored file, on a grid twice as fine (fine=0.005), gives $0.4564$. So $0.453$ is a discretization effect. At $\gamma=10^2$ and $10^3$ the two methods agree to three digits ($0.4513$ / $0.4506$ and $0.4474$ / $0.4474$).

The fix needs no new computation. Its new number is already mapped in the README under Remark 9.19(c). This resolves STATUS open point 4. See O7 for the matching README wording.

## Optional suggestions

- **O1** (lines 1110 and 1212). "the decreasing function $s\mapsto(t-s)^{-1/2}$" → "the increasing function $s\mapsto(t-s)^{-1/2}$". The bathtub bounds are unaffected. Line 1339 already has the correct form, "the decreasing function $w\mapsto w^{-1/2}$". Line 1212 is new in version 6; line 1110 is unchanged from version 5.
- **O2** (line 362). "given the statements of Theorems~\ref{thm:N} and~\ref{thm:L} (the latter for $t\ge1$)" → "given the statements of Theorems~\ref{thm:N} (in the form $\|P_T\rho_0\|_\infty\ge c\gamma^{1/2}T^{-1}\log\gamma$) and~\ref{thm:L} (the latter for $t\ge1$)".
  The blind was given R1 in the $\|\cdot\|_\infty$ form; the ess-sup form over $B_{r_1}$ is the hostile's optional m5. Remark 9.19(b) already notes that the blind's target lies in $B_{r_1}$, so its proof gives the stronger form.
- **O3** (line 1632, note after Lemma 9.17). The blind's bound $1.25\gamma^{-1}\log\gamma$ implies the bound $2\gamma^{-1}\log\gamma$ and the Markov claim of Lemma 9.17, which is all that Theorem N uses. It does not imply the intermediate bound $(0.8285\log\gamma+1.67)/\gamma$: the blind's analytic bound at $\gamma=100$ is $1.2048\log\gamma/\gamma=5.55/\gamma>5.485/\gamma$. That intermediate bound was checked by the audit only.
  The sixth-pass verdict lists Lemma F3 as two-pass, so no mark is required. For consistency with the treatment of the explicit parts of Proposition 8.12 and Lemma 8.16, one could append: "; the intermediate bound $(0.8285\log\gamma+1.67)/\gamma$ was checked by the audit only".
- **O4** (line 364, marker paragraph). Case (c) of the far starts in the proof of Theorem L at the time 1 (line 1537) takes the bound $\bar M$ from the ‡ paragraph after Step 5 of the proof of Theorem 9.4. The sixth write-up uses the same bound there ("the first step of the proof of `prop:iii` (valid for all $a\ge r_1$, $r_0>a$)", `constructor_F.md` lines 89 and 347), so the hostile audit checked it in this use. There is no unchecked dependence, but a reader may wonder.
  One could add after "The proof of Theorem~\ref{thm:L} uses no statement marked~\onepass": "; the bound $\bar M$ that it takes from the paragraph marked~\newinpaper{} after Step~5 of the proof of Theorem~\ref{thm:Lold} was checked in this use by the audit of the sixth pass". Alternatively, cite Lemma 8.21 in case (c), as the blind reconstruction does: there $A_\flat\le C\gamma^{1/2}\le Cr_0$.
- **O5** (line 1956, paragraph after Problem 12.7). "by Corollary~\ref{cor:arrivaldensity}(b) and Lemma~\ref{lem:density16}" → "by Corollary~\ref{cor:arrivaldensity}(b), Lemma~\ref{lem:density16} and the decomposition $\tau_a=\tau_1+\sigma$ of the proof of Lemma~\ref{lem:density8}". The case $a<1<r_0$ needs the decomposition. With it, the density on $[T/4,\infty)$ is at most $8C_F\gamma^{1/2}/T+C_5$ for $T\ge2$, as claimed.
- **O6** (Remark 9.7, line 1385). The ‡ at the start of "Other times" now also precedes the two new sentences that point to Theorem L and Proposition 8.22. One could start a new paragraph for them, so that ‡ visibly covers only the $1<T\le2$ argument.
- **O7** (`code/README.txt` line 313). If Fix 4 is adopted, change "E_1 tau (0.522, 0.451, 0.447, 0.453 log(gamma)/gamma)" to "mean of the computed density (0.522, 0.451, 0.447, 0.453 log(gamma)/gamma)".

## Checks performed

### A. Integrity and scope

- All md5 values above match those given in the task and in STATUS.
- The full diff from v5 to v6 was read. Changes are confined to:
  - the abstract and §§1.3–1.10;
  - Remark 5.2 and Remark 7.16;
  - Lemma 8.11 (mark removed) and Lemma 8.16 (statement split into a weak unmarked sentence and an explicit † part);
  - the new §8.6;
  - the §9 introduction, the remark after Theorem 9.4, Remark 9.7 and the §9.5 introduction;
  - §§9.6–9.8;
  - the §11 code paragraph and item (c);
  - §12 (the paragraphs after Conjecture 12.1 and Problem 12.5, Problem 12.7 and the paragraph after it).
- The statements of Theorems A, D, F, G, I, J and K, of Proposition C and of Corollaries B, E and H are unchanged. No unlisted change was found.

### B. Theorem N (§9.7): referee-level reading

**Data.** $\mu=\gamma/8$ and $y_0=2\mu T$, so $r_0=(\gamma T/2)^{1/2}$ and $s_0=r_0^2\ge\gamma/2\ge e$. Further, $x_0=(r_0,0)$, $C_1=3\cdot10^4$, $v_{\min}=C_1\gamma^{-1}\log\gamma$, $v_{\max}=\gamma^{-1/2}$, $U_k=2^kv_{\min}$ and $\delta=v_{\min}^{1/2}/10$. The target $B$ is a thin polar rectangle next to the rim, with $\|\mathbf 1_S\|\in[0.69\delta,r_1\delta]$. Then $\rho_0=\mathbf 1_{B'}/|B'|$, which is bounded and compactly supported.

**Lemma 9.15 (clock).**
- Itô for $\log Z$, $Z=R^2$, before $\tau_1$: $d\log Z=-\frac\gamma2R^{-2}dt+2\sqrt2R^{-1}d\beta$. Hence $\mathcal A_{\tau_1}=\frac2\gamma(L+2\sqrt2N_{\tau_1})$ and, by Dambis–Dubins–Schwarz, $W_\alpha=(\gamma\alpha-2L)/(4\sqrt2)$.
- Upper tail: $\frac12e^{-\lambda^2\alpha_1/8}+e^{-\lambda^2\alpha_1}$ with $\lambda^2\alpha_1=\gamma L/32$.
- Lower tail: $e^{-\gamma L/64}$ (reflection).
- Total at most $2.5s_0^{-\gamma/256}$. Correct.

**Lemma 9.16 (window).**
- $f_0(t)=xg_\mu(x)/t$, and $h(u)=\log(1+u)-u+u^2\ge0$ on $[-\frac12,\infty)$.
- Stirling gives $f_0\ge e^{-1-1/(12\mu)}(2\pi)^{-1/2}\mu^{1/2}/t\ge0.1467\mu^{1/2}/t=0.0518\gamma^{1/2}/t$ on $W_0$.
- Deconvolution $T_0=T_{1/2}+S$ with $w_2=50/(\mu-1)\le0.201$, $\mathbb P(S>w_2)\le\frac1{200}$, and $\mathbb P(S>s'/2)\le1/\Gamma(\mu+1)$ (uses $s'\ge\frac12$).
- Constants: $2C_Fw_2=524/(\gamma-8)\le526.4/\gamma\le0.0203\eta$ for $\gamma\ge2000$ and $\eta\ge2.6\cdot10^4/\gamma$. Then $0.0512-0.0203-0.0066\ge0.023$. Correct.
- The containment $W_0\supset[T-\sqrt2T\gamma^{-1/2},T]$ holds.

**The error $1/\Gamma(\mu+1)$ and the role of $T\le\gamma^{1/2}$.** In Step 4, (G3) bounds $1/\Gamma(\mu+1)+2.5s_0^{-\gamma/256}$ by $0.01C_1\gamma^{-1}$. This is at most $0.01\gamma^{1/2}U_k/T$ only because $\gamma^{1/2}/T\ge1$ and $U_k\ge v_{\min}\ge C_1\gamma^{-1}$, so $T\le\gamma^{1/2}$ is used exactly there (and in $\alpha_*\le v_{\min}$, via $L\le\log(\gamma^{3/2}/2)$). Essential and correctly stated.

**Lemma 9.17 (capture).** $f(1)$ is the scale/speed formula, with Itô and monotone convergence. The bound on $\int_y^1m/m(y)$ uses the Mills ratio $\Phi$, and $\int_1^\infty\le\sqrt2/(\gamma/4-2)$. Arithmetic:
- $(\sqrt2/\kappa)[1+\log(u_1\sqrt{\pi\kappa/2})]=(0.8285\log\gamma-0.1348)/\gamma$;
- $\sqrt2u_1/(0.23\gamma)=1.801/\gamma$;
- $0.8285\log\gamma+1.67\le2\log\gamma$ for $\log\gamma\ge1.43$;
- Markov with $\ell_c=4\gamma^{-1}\log\gamma$.

Correct. The blind's proof of the same claim with constant 1.25 is the argument of the proof of Lemma 7.7, as the paper says (same split at $\zeta_c=2\sqrt2/\kappa$).

**Lemma 9.18 (rim kernel).** Checked, including part (a)'s claim about the proof of Lemma 4.1 with $\mu'$ (STATUS item 5): the start $|z|=1$ and the condition on $s$ enter only through case (ii) of part (a).

**Steps 1–6.**
- Step 1: wrapped normal, keeping the term $n=0$; $e^{-1/4}(4\pi)^{-1/2}=0.219696\ge0.2196$ (hostile fix 1).
- Step 2: $G_{\rm pre}$ and $G_{\rm post}$; $\mathcal A_\tau\le\alpha_*$; $\mathcal A_T\ge\varphi_0^2$; $\mathcal A_T\le\alpha_*+8(T-\tau)$; strong Markov at $\tau$ with an $\mathcal F_\tau$-measurable parameter.
- Step 3: the blocks $J_k$ are disjoint; $(\alpha_*+8v)^{-1/2}\ge(17U_k)^{-1/2}$; $\Psi_S\ge0.05(2U_k)^{-1/2}\|\mathbf 1_S\|=0.0353U_k^{-1/2}\|\mathbf 1_S\|$ by (G4) and $0.05\cdot0.69/10\ge0.0034$.
- Step 4: the hypotheses of Lemma 9.16 hold: $s'\ge\frac12$; $2.6\cdot10^4/\gamma\le U_k\le s'/100$; $J_k-w\subset W_0$ by (G1), since $v_{\max}+\ell_c\le1.4\gamma^{-1/2}$. Also $\mathbb P(\tau'\le\ell_c)\ge\frac12$, which gives $0.0065\gamma^{1/2}U_k/T$.
- Step 5: $0.0065\cdot17^{-1/2}\cdot0.0353=5.57\cdot10^{-5}$; $0.2196\cdot5.5\cdot10^{-5}\ge1.2\cdot10^{-5}$; $1.2\cdot10^{-5}/(4\log2)=4.33\cdot10^{-6}\ge4.32\cdot10^{-6}$ (rounding corrected in the paper, disclosed).
- Step 6: lower semicontinuity (Lemma 2.1(d)), $0.93\cdot4.32\ge4$.
- $B\subset B_{r_1}$, so the statement with the ess sup over $|x|<r_1$ matches the proof.

**(G1)–(G4).**
- (G2): the difference of the two sides, $\frac14\log_2\gamma-\log_2\log\gamma-\log_2C_1-1$, has derivative in $u=\log\gamma$ equal to $\frac1{4\log2}-\frac1{u\log2}>0$ for $u>4$. It is $\approx1.37>0$ at $10^{28}$ and $\approx0$ at $10^{26.25}$.
- (G3): $\gamma/\Gamma(\gamma/8+1)$ and $\gamma(\gamma/2)^{-\gamma/256}$ decrease for $\gamma\ge10^4$.
- (G4): $\gamma^{1/4}e^{-\gamma^{1/2}/128}$ decreases for $\gamma>4096$.
- (G1) is monotone.

So the ‡ persistence claim is correct for all $\gamma\ge10^{28}$. The grid thresholds 26.25, 2 and 6.25 are in part (4) of `log_factor/out_check_234.txt`.

**Corollary M.** Theorem N at $T=t\in[1,2]$ (with $2\le\gamma^{1/2}$) and Theorem L give the bracket and the uniform $O(\log\log\gamma/\log\gamma)$ statement. Correct.

### C. Theorem L at $t\ge1$ (§8.6, §9.6)

**Lemma 8.20.** $\varepsilon_5$ with $t_\flat=0.0609$ and $0.2929\ge1-a_1$; finiteness of $C_5$.

**Lemma 8.21, for every $a\ge a_1$ and $r_0>a$.**
- $a\ge1$: Corollary 8.7(b).
- $a<1$, $r_0\le1$: Lemma 8.20.
- $a<1<r_0$: $\tau_a=\tau_1+\sigma$, with the split at $\tau_1\ge\sigma$ or $\sigma>\tau_1$, which forces one of them $\ge\frac1{16}$ on $[\frac18,\infty)$.

Correct in all three cases.

**Proposition 8.22 and its Case 6.** Checked. The bound $e^{H(y)}q_v(a_1,y)\le e^{1/4}(40+8.5v^{-1/2})$ rests on Corollary 8.13 and Theorem F only (STATUS open point 2).

**Proposition 9.13 at the time 1 and the proof of Theorem L at the time 1.**
- Targets near the origin: Proposition C at the time $\frac12$.
- Far starts with $s=\frac34$: $\mathbb E\Delta'\le3.47$, $p'\le e^{-r_0^2/21}$, cases (a)–(d).
- Large targets: $0.8+3.58+18.32\le22.7$, with $8\cdot(8\cdot0.655)^{1/2}=18.313$ (rounding corrected, disclosed). For $\rho\le r/2$ the ‡ step $2^{-\gamma/4}K_\flat\le C$ holds.
- Shell targets via Lemmas 9.9–9.11, all unmarked and two-pass from the fifth pass.

No statement marked † is used (STATUS open point 2). The ‡ dependency in case (c) is discussed in O4.

**Removal of (∗) and of the † on Lemma 8.11 and on the first sentence of Lemma 8.16.** This is justified by the record:
- The blind's Lemma 5.3 proves the density bound $16C_F\gamma^{1/2}+C_{16}$ on $[\frac18,\infty)$ for every $a\ge a_1$ and $r_0>a$, including $a<1<r_0$, by the same decomposition.
- Its Lemma 5.1 is Lemma 8.11 verbatim, with the same hypotheses and the same bound.
- The sixth-pass verdict records the dependence as closed.

The paper's descriptions of the blind (Remark 8.23(c), Remark 9.19(b), §1.10) match `blind_reconstruction_F.md`, apart from the point in Fix 2 and the precision in O2.

### D. Markers against the sixth-pass verdict

- † (`\onepass`): 26 occurrences in the source including the macro definition (v5: 22), i.e. 25 in the PDF text. New on Lemmas 9.15 and 9.16; kept on Corollary 9.20 (the route statement). These three are exactly the verdict's single-pass items (Lemmas F-A and F2 as stated; the delay remark). Removed from Lemma 8.11, from the weak sentence of Lemma 8.16, and from the conditional sentence of Remark 9.7. Kept on the explicit parts of Proposition 8.12 and Lemma 8.16 and on Lemma 7.7.
- (∗): gone from the source and the PDF.
- ‡: 11 in the source including the definition. One v5 mark (extension of Proposition 9.13) is removed and two are added ((G1)–(G4) persistence; large targets with $\rho\le r/2$). Both new ones are genuinely new in the paper (STATUS items 1–2), and I checked both.
- [Numerical.]: 18 in the source including the definition, 17 in the PDF.
- Theorems L and N, Corollary M, Lemmas 8.19–8.21, Proposition 8.22, Proposition 9.13 and Lemmas 9.17 and 9.18 are unmarked, as the verdict implies. See O3 for one precision.

### E. Consistency of the whole paper

- Abstract, §§1.3–1.10, Remarks 5.2, 7.16, 9.14 and 9.19, Corollary 9.20, Sections 11 and 12: nothing still calls "whether $\log\gamma$ is needed" or "times $1<T<2$" open. A grep for "open", "we do not know" and "$1<T<2$" finds only historical statements.
- The open problems are stated accurately: the dependence on $T$ for $2<T\le\gamma^{1/2}$ (Problem 12.7, with the bracket $4\cdot10^{-6}\gamma^{1/2}T^{-1}\log\gamma\le N(\gamma,T)\le C\gamma^{1/2}\log\gamma$); the two-sided $\tau_C$; the additive $\log\gamma$; Q2(b). The seventh pass is not used.
- The paragraph after Conjecture 12.1 is accurate: the "first statement" of the conjecture is the case $T=1$, settled up to the constant by Corollary M.
- Delay: Remark 5.2, Remark 7.16, Corollary 9.20 (proof via $t'_{13}=c^{-1}\log(\pi K_*^2/(2\sigma))$; lower half from Theorem N at $T=1$, whose target lies in $B_{r_1}$) and §12 are consistent, except the convention slip in Fix 3.
- Remark 9.19(d): the e-fold counts 1.8 and 2.7 at $T=2$ are correct for the stated scales $\gamma^{-1}\log(\gamma T/2)$ and $\sqrt2T\gamma^{-1/2}$.
- Two numerical values disagree (Fix 4).

### F. Hostile fixes and novelty

- Hostile required fixes (1)–(4) are incorporated: $0.2196$; Lemma 8.21 credited as the argument of Lemma 8.16 rather than an independent route; Corollary 9.20 "granting Remark 5.2"; $\|\mathbf 1_S\|$ in place of the measure-like notation.
- The optional m5 (ess sup over $B_{r_1}$) and m6 (the numerics cannot separate $\log\gamma$ from a small power) are incorporated. The fits in §11(c), $0.0328+0.00766\log\gamma$ with residual $0.0018$, $0.0544\gamma^{0.0687}$ with residual $0.0003$ and slopes $0.0059\to0.0089$, match `log_factor_indep/out_fit_peaks.txt`.
- Not adopting m2's parenthetical ("no blind reconstruction" of $a<1<r_0$) is correct, since the blind's Lemma 5.3 proves that case.
- Novelty sentence (§1.10): the further citing work is described neutrally, as a 2026 study of reaction enhancement by flux-limited chemotaxis with bounded drift that does not address these questions. This is consistent with the hostile audit and needs no named source. The novelty claims for Theorems L and N and Corollary M are hedged ("as far as we can tell") and agree with the verdict.

### G. Numerics provenance (stored outputs only)

| quantity | value in paper | stored source |
|---|---|---|
| $\mathbb E_1\tau$ (Remark 9.19(c)) | $0.4506,\dots,0.4780$ | write-up, audit (rerun, identical) and blind tables |
| $C_5$ | 1350.7 at $\gamma=308.3$ | part (3) of `out_check_234.txt` |
| $C_{16}$ | 982 near $\gamma=290$ | blind output |
| window $sf(s)/\gamma^{1/2}$ | 0.1230–0.1408 | `out_f2.txt` |
| rim-kernel ranges | 0.71–0.82, 0.728–0.820, $\ge0.659$, 0.73–0.89 | stored outputs |
| window constant | $\ge0.0627$ | blind output |

All agree with the paper, except Remark 7.10(c) (Fix 4).

### H. Formalities and build

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 43) and `pdfauthor={Curated by Paata Ivanisvili}` (line 6). pdfinfo of both the stored and the rebuilt PDF: Author "Curated by Paata Ivanisvili", Title as above, Creator and Producer empty, 51 pages.
- The acknowledgment sentence prescribed by ROLES.md appears exactly once (line 1973), in the unnumbered subsection Acknowledgments, in both the source and the PDF text.
- A case-insensitive search of the source and the PDF text for company, AI-lab and product names finds no other mention. The only hits are that sentence, substrings of ordinary words, and preprint identifiers in the bibliography and in §1.1 (line 65). There are no e-mail addresses, URLs, `\address`, `\email` or `\thanks`, and no affiliations.
- Clean rebuild: fresh /tmp directory, only `main.tex` copied, four pdflatex passes, all exit 0.
  - Final log: 0 errors, 0 LaTeX warnings, 0 package warnings, no undefined references or citations, 0 overfull and 0 underfull boxes; passes 3 and 4 identical.
  - pdftotext: no "??".
  - The rebuilt PDF (md5 `34e09d12736697af90e898e41522427b`) differs from the stored `main.pdf` only in /CreationDate, /ModDate and /ID (72 bytes), and its pdftotext output is identical.
- `code/` has no file above 1 MB.

## Confirmation of revision 1

Date: 2026-12-10. Commit 2e7f5bd4; pre-revision commit 2a0fed92 (`main.tex` md5 `798a096a…`). The top section of `STATUS.md` ("Version 6, revision 1") was read. Auditor 1's report was not opened, and no git write command was run.

Checked files:

| file | md5 |
|---|---|
| `main.tex` | `1eef525f783712039711d283f998687e` |
| `main.pdf` | `96c2327b9a360424ea7a6dd49107d96d` (51 pages) |
| `code/README.txt` | `ec628014668e4e3f33b1e743ed24b83a` |

All three match the values stated by the coordinator. The diff from 2a0fed92 to 2e7f5bd4 changes exactly 11 lines of the pre-revision file (356, 362, 364, 823, 1110, 1212, 1254, 1385, 1632, 1767, 1956), which hold the 14 replacements. Nothing else in `main.tex` changed. The README has 2 edits.

### Verdict: PASS

### (a) My required fixes

- **Fix 1** (line 356): applied verbatim.
- **Fix 3** (now line 1769): applied verbatim.
- **Fix 2** (line 362): applied with auditor 1's wording, which states the same correction in more detail. Every clause matches the record:
  - The line (AUDIT.md line 181) contained the tail of Theorem F8's statement ("for all γ ≥ 100 and t ≥ 1") and Corollary F9. These are parts of the statements of Theorem L and Corollary M, which the blind was given (R2, R3).
  - It also named Lemmas F-A and F2 with the words "arrival-window lower bound matching Theorem J". By `constructor_F.md` §§2.3–2.4 these are the clock and window lemmas, i.e. Lemmas 9.15 and 9.16. They are not in `blind_statements_F.md`.
  - The idea appears as ingredient (L-a) of `constructor_E.md` §6, which the blind was allowed to read.
  - The blind proved its own form (its Lemma 4.2, described in Remark 9.19(b)).
  - The line contained no proof.

  The record's new "Correction to the coordinator's sixth-pass verdict" (AUDIT.md line 234) agrees.
- **Fix 4** (line 823): merged with auditor 1's sentence. Correct:
  - In `code/radial_kernel_indep/hitting_check.py` the second γ = 10⁴ run halves the fine width, the coarse width and the time-step factor: `(1e4, 0.005, 0.025, 1e-3)` against `(1e4, 0.01, 0.05, 2e-3)`. Its stored mean is 0.4564, i.e. "0.456".
  - 0.4533/0.4574 = 0.991, so "about 1% low" is right.
  - 0.4574 is the value of Remark 9.19(c).
  - The new README pointer (block with fine=0.005) covers 0.456.

### (b) No new error or overclaim

- **My optional suggestions.** O1 (lines 1110, 1212), O2, O3 (line 1634), O5 (line 1958) and O6 (paragraph break in Remark 9.7, now lines 1385–1387) are applied verbatim. O7 is adapted correctly in the README. O4 was not adopted; it was optional and there is no unchecked dependence.
- **Marker legend (line 364).** The blind's Theorem N holds "for γ larger than about 10^11 and with a constant of about 10⁻⁶". This matches `blind_reconstruction_F.md` §0.1 and §8 item 3, and the paragraph after Theorem N. The statement that "the explicit constants 10^28 and 4·10⁻⁶ were checked by the audit only" is accurate: the hostile audit confirmed them, and the blind's constants differ. It is a disclosure, not an overclaim.
- **Constant 0.075 (line 362).** "with the constant 0.075 in place of 0.1" is the blind's c₃ against Lemma 9.18(b)'s 0.1. Correct.
- **"The bound of Proposition 8.22 with 745γ^{1/4} in place of K_♭(γ)" (lines 362 and 1254).** This matches the blind's K₄ ≤ 745γ^{1/4}, which uses C₁₆ ≤ 10³. It is more accurate than the old "K_♭ ≤ 745γ^{1/4}", since K_♭ is the paper's own function.

### (c) Build

- Four pdflatex passes in the fresh directory `/tmp/audit2_v6_rev1_build_20261210_192839`, with only `main.tex` copied in. All exit 0.
- Final log: 0 errors, 0 LaTeX warnings, 0 package warnings, no undefined references or citations, 0 overfull and 0 underfull boxes; passes 3 and 4 identical.
- 51 pages; no "??" in the pdftotext output.
- pdfinfo: Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- The rebuilt PDF is byte-identical to the stored `main.pdf` once /CreationDate, /ModDate and /ID are removed (76 bytes differ), and the pdftotext outputs are identical.
- Formalities are unchanged: the prescribed acknowledgment sentence appears once (now line 1975); the author line and pdfauthor are exact; no other company or product names, e-mails or URLs appear in `main.tex` or `code/README.txt`.

No remaining fix.
