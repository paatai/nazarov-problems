STATUS (2026-12-08 01:09 UTC): paper audit 1 COMPLETE. Verdict: PASS WITH MINOR REVISIONS (R1–R4 required, O1–O16 optional). Re-review of revision 1 (last section): PASS. Audited: `main.tex` (md5 c5b944eee0203f953c19267737d83d73), `main.pdf`, `STATUS.md`, `code/`.

# Paper audit 1 — "Lower bounds for gradient growth in the critical surface quasi-geostrophic equation"

Auditor 1 of 2, working independently: I did not read `AUDIT_paper_2.md` or the other auditor's scratch files. I ran no git write commands. Scratch files are in `/tmp/audit1_*` and in `paper/sqg-gradient-growth/code_audit1/` (an independent solver and its outputs, all well under 1 MB, every run single-threaded). Sources were downloaded to `/tmp/audit1_src/` only.

Verified source material used: `targets/sqg-gradient-growth/{NOTE.md, constructor_A.md, audit_hostile.md, blind_reconstruction.md, AUDIT.md}`. The coordinator's conclusion is as follows. Theorem 3/3′ is unconditional. Theorem 2 is known in substance (Constantin–Vicol 2012). Theorem 1 is conditional on Drivas–Elgindi–Jeong arXiv v3. Prop. 6.1 and Cor. 6.3 hold with the blind reconstruction's fixes.

## Duty 1 — results against the verified list, and the proofs line by line

The correspondence between the paper's main results and the verified results:

| paper | verified source | status in the paper | check |
|---|---|---|---|
| Thm A (exact rate $\frac M8-\frac43$, threshold $\frac{32}3$; (ii) on $\R^2$) | Thm 3/3′ | unconditional | correct (details below) |
| Thm B (small data, $m_*=0.11224$) | Thm 2, blind's larger threshold | unconditional, credited to CV12 | correct |
| Thm C (transfer, $C_0=\frac{27}4\sqrt{6/\pi}$) | Prop 6.1 with blind fixes; constant is BEYOND item 6 | unconditional | correct |
| Thm D ($G_\T\to\infty$) | Thm 1 | conditional on Thm 6.1 (DEJ v3) or Hyp. 6.2 | correct, clearly conditional |
| Cor E (Type I gives a power) | Cor 6.3 with the blind's Hessian fix | conditional by its hypothesis | correct |

No theorem, proposition, lemma or corollary claims more than the verified list, except the 11 BEYOND items listed in `STATUS.md` (duty 2). Each of those I re-derived.

**Theorem A and §3 (Lemma 3.1, Prop. 3.2, Remark 3.3, Prop. 3.4).**
- The maximum location is right. With $s=\sin x$, $f=\frac14+s-\frac{s^2}2$ and $f'^2=(1+s)(1-s)^3$. Its $s$-derivative is $-(1-s)^2(2+4s)$, so on $[-1,1]$ the only maximum is at $s=-\frac12$, with value $\frac{27}{16}$. Hence $|\nabla\theta_0|$ is maximal exactly on $Q=\{-\frac\pi6,-\frac{5\pi}6\}^2$, with $\gamma=\frac{3\sqrt6}8M$.
- The value of $\Lambda\nabla\theta_0$ on $Q$ is right. $(\Lambda f)'=\cos x(1-2s)$ and $f'=\cos x(1-s)$, so $\Lambda\nabla\theta_0=\frac43\nabla\theta_0$ on $Q$.
- The velocity gradient on $Q$ is right. With $F=\Lambda^{-1}f=\sin x+\frac18\cos2x$, $u=\frac M2(F'(x_2),F'(x_1))$, and $F''=-\Lambda f=\frac14$ at $s=-\frac12$. So $\nabla u=\frac M8\bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)$ on $Q$.
- The rates are right. The diagonal points have $\hat g\parallel(1,-1)$ and rate $+\frac M8-\frac43$; the mixed points have rate $-\frac M8-\frac43$. Lemma 2.4 then gives the right derivative $\frac M8-\frac43$.
- The ℝ² version (Prop. 3.4) is right. I checked the adapted cut-off $\eta_R=\eta_1(\Psi/R)$, which is locally constant near every maximum point, and its error constants (BEYOND item 3).
- Lemma 2.4 (Danskin) is correct: the liminf/limsup argument, the compactness, and the Dini-derivative monotonicity lemma.
- Lemma 2.6 (the identity $g\cdot\Lambda g=\frac12\Lambda|g|^2+\frac12D(g)$ and the evolution of $|g|^2$) is correct.

**Lemma 2.5 (maximum principle) and §4 (Theorem B).**
- Lemma 4.1 is correct apart from a misprint (R1). The quadratic trick $(A-B)^2\ge(2s-s^2)A^2-2sAB$ is right. So are $\int_\ell^\infty(1-\ell^2r^{-2})r^{-2}\dd r=\frac2{3\ell}$, $\int_1^\infty|4-3t|t^{-4}\dd t=\frac{11}{96}+\frac{27}{96}=\frac{19}{48}$, the bound $4m\ell^{-2}\cdot\frac{19}{48}$, the optimal $\ell=\frac{19m}{4\pi A}$ and the value $\frac{4\pi}{57}$. The misprint: in the change of variables the displayed identity omits $\dd r=\ell\,\dd t$, so it is off by a factor $\ell$; the integral used afterwards is the correct one.
- Lemma 4.2 is correct: $\int_{|z|<\rho}\sin^2\varphi|z|^{-1}=\pi\rho$, the Cauchy–Schwarz step giving $\sqrt{\rho D/2}$, the boundary term $m/(\pi\rho)$, the outer term $3m/(\pi\rho)$, and the minimum $3\cdot2^{-2/3}a^{2/3}b^{1/3}=3(2\pi)^{-1/3}(mD)^{1/3}$.
- Prop. 4.3 is correct: the condition $D\ge\frac{6\sqrt3}{\sqrt\pi}\sqrt mA^3$ and $m_*^{3/2}=\frac{2\pi^{3/2}}{171\sqrt3}$, so $m_*=0.1122359649$.
- The proof of Theorem B is correct. On $\R^2$ it uses compactness of $\{g(t)\}$ in $C_0$ to localize the maxima, and handles the case $\varphi(t_0)=0$. Remark 4.4 is correct.

**§5 (Theorem C).**
- Lemma 5.1 (rescaling) is correct.
- Lemma 5.2 is correct: energy estimate, $\|W\|\le\|w\|$, Plancherel for $\|\Lambda\Theta\|=\|\nabla\Theta\|$, the $y=(\|w\|^2+\eta^2)^{1/2}$ device, and Gronwall.
- Lemma 5.4 is correct: $\int\chi_0=1$, $\|\nabla\chi_0\|^2=\frac{12}\pi$, $\|\partial_e\chi_0\|^2=\frac6\pi$, the scaling $r^{-2}$, and the minimum $\frac32r_\delta H=(\frac{27}4\kappa_0\delta H^2)^{1/3}$.
- The proof of Theorem C is correct: $\Gamma\le2\pi H$ (mean-zero derivatives) and $r_\delta\le\frac23Ka/H\le\frac{2\pi}3$.
- Corollary 5.5 is correct. Its proof is a direct argument (Lemmas 5.2 and 5.4 with $M\to\infty$ and then $r\to0$); it is *not* obtained by letting $M\to\infty$ in Theorem C, which would give only half the ratio (R4).

**§6 (Theorem D, Corollary E).**
- Theorem 6.1 is quoted exactly from DEJ v3, Appendix A, subsubsection "Gradient growth for SQG in $\T^2$ near $\sin(x_2)$" (checked against the arXiv source; see duty 3). There are two announced notational edits: $\omega^*=\sin(x_2)$ is inserted inline, and "SQG (eq)" becomes "(6.1)". Display (6.1) also correctly fixes a typo in the source ("$u=\nabla^\perp\psi=-(-\Delta)^{-1/2}\omega$").
- Theorem D is clearly conditional: in its statement, in the abstract, in the introduction and in the *Status* paragraph.
- Lemma 6.3 is correct, including $\|c-\sin x_2\|^2=4\pi^2c^2+2\pi^2$. DEJ define $\nabla^\perp=(-\partial_2,\partial_1)$ (v3 source, §3: "with $\nabla^\perp:=(-\partial_2,\partial_1)$"), so $\Theta=-\omega$ is the right choice and the parenthetical alternative can be dropped (O7).
- The proof of Corollary E is correct: $K_0$, $S_K$, $L_K$, $H_K$, $P_K$, and the exponent count $1+c_2+4-3$.

**Credits.**
- Constantin–Vicol: Theorem B is "known in substance" from the proof of [CV12, Thm 3.2] based on [CV12, Thm 2.5], and Lemma 4.1 is "compare [CV12, Thm 2.5]". Both match the source; see duty 3.
- Wu 1997, Theorem 2.3 (inviscid $L^2$ limit at rate $O(\eps)$) and Prop. 2.1 ("see also" for the Constantin–Majda–Tabak local theory) match the source.
- Córdoba–Córdoba: credited for $2f\Lambda f\ge\Lambda(f^2)$ and the maximum principle. This is consistent with the published abstract; no theorem number is cited.
- Constantin–Córdoba–Wu 2001 is credited for small-$L^\infty$ global regularity.

## Duty 2 — the 11 "Statements beyond the verified list" (blind re-derivation)

1. **Lemma 2.3 (kernel formulas): VALID.**
   - The bounds (2.3) are right: $\frac12\|\nabla^2f\|+2\|f\|$; $\rho\|\nabla^2f\|+3\|f\|/\rho$ from the three parts $\rho\|\nabla^2 f\|$, $\|f\|/\rho$, $2\|f\|/\rho$.
   - $|\partial_jK_i|\le2|z|^{-3}$ is right; the four entries are $|z|^{-3}(3cs,\,3s^2-1,\,1-3c^2,\,-3cs)$.
   - Independence of $\rho$ follows from the divergence theorem and $\int_AK_i=0$. $T_{ij}c=0$ and (2.4) are right.
   - The symbol $\lambda(\xi)=|\xi|$ is right, using $\int(1-\cos s)s^{-2}=\pi$ and $\int(z_1^2+z_2^2)^{-3/2}\dd z_2=2z_1^{-2}$.
   - The Riesz representation and its sign are right. The Fourier transform of p.v.$\,z_j|z|^{-3}$ is $-2\pi i\xi_j/|\xi|$, so the displayed formula has the symbol $i\xi_j/|\xi|$, which is the paper's $R_j$. Stein's own $R_j$ is minus this (O8).
   - $m_{ij}=-\xi_j\xi_i^\perp/|\xi|$ is right, and the $H^r$ ($r>3$) density step and the periodic termwise step are right.
2. **Lemma 2.5 and Theorem B on $\R^2$: VALID.** $C_0$-compactness localizes the maxima, Danskin applies on a ball, and the case $\varphi(t_0)=0$ gives $\theta\equiv0$ afterwards.
3. **Prop. 3.4 error constants: VALID.**
   - The entrywise bound $4M/R$ gives $8M/R$ in operator norm.
   - The bound $6M/R^2$ is right.
   - $6\sqrt2M/(\gamma R^2)=16/(\sqrt3R^2)$ with $\gamma=\frac{3\sqrt6}8M$.
4. **Remark 3.3(c) ($M_1(f)$): VALID.**
   - $(\Lambda^{-1}f)''=-\Lambda f$ and $M_1(\frac14\text{-datum})=\frac{32}3$ are right.
   - $(\Lambda f)'(\xi)/f'(\xi)>0$ is automatic at a maximum point of $|f'|$.
   - `check_constants.py` reproduces $\min_c M_1=10.582388$ at $c=0.288871$.
   - The values for degree 2, 3, 4 and 6 are correctly labelled as not certified.
5. **Remark 4.4: VALID.**
6. **$C_0=\frac{27}4\sqrt{6/\pi}=9.3283$ instead of $64/\sqrt\pi$: VALID.** I re-derived it from Lemma 5.4 ($\kappa_0=\sqrt{6/\pi}$, minimum $(\frac{27}4\kappa_0\delta H^2)^{1/3}$) and the proof of Theorem C. The constant is smaller than the blind's $64/\sqrt\pi=36.1$, so the blind's version is implied.
7. **Remark 5.3: VALID** (checked with particular care).
   - On $\T^2$, $\|\cdot\|\le2\pi\|\cdot\|_\infty$.
   - $\int_0^s\phi(\tau)e^{\int_\tau^s\phi}\dd\tau=e^{L(s)}-1$, because the integrand is $\frac{d}{d\tau}\bigl(-e^{\int_\tau^s\phi}\bigr)$. Hence $\delta\le2\pi\eps(e^L-1)$.
   - In the proof of Theorem C, $M\ge M_K$ is used only through $C_0\delta H^2\le(Ka)^3$. So the threshold $2\pi C_0(e^L-1)H^2/(Ka)^3$ is right, and $S$ and $P$ disappear. The degenerate case $S=0$ is trivially fine.
   - In Corollary E this gives $\le2\pi C_0e^{L(s_0)}(2Ka(T^*-s_0)/c_1)^{c_2}c_3^2(2Ka/c_1)^4/(Ka)^3=C_*K^{1+c_2}$. So the exponent $1/(1+c_2)$ holds without the bound on $\|\nabla\Theta(s)\|_{L^2}$.
   - Precisely, the remark removes the extra *$L^2$-gradient* assumption of Corollary E, *not* the Hessian assumption. The task description's phrase "without the extra Hessian assumption" does not describe the paper. The paper and `STATUS.md` (row "Remark 5.3", item 7) both say "$L^2$", and Remark 6.5 correctly says that some Hessian bound is needed.
8. **Lemma 6.3 details: VALID.** The non-constancy uses $\|c-\sin x_2\|^2=4\pi^2c^2+2\pi^2\ge2\pi^2$. The BKM step and the $L^1\to L^\infty$ step ($|\T^2|=4\pi^2$) are right. The sign convention is now confirmed from the DEJ source (O7).
9. **Remark 6.5 (Landau-type inequality): VALID.**
   - $f(h)-f(-h)=2hf'(0)+R$ with $|R|\le h^2\|f''\|$, which gives $\|f'\|^2\le2\|f\|\|f''\|$.
   - Along the direction of $\nabla\Theta$, $\|\nabla^2\Theta(s)\|\ge\frac12\|\nabla\Theta(s)\|_\infty^2\ge c_1^2/(2(T^*-s)^2)$. So the exponent 2 cannot be lowered.
10. **§8 discussion after Problem 8.1: VALID.**
    - With Remark 5.3 only $L_K$ and $H_K$ matter.
    - $L_K\le\beta\log K$ with $H_K\le K^q$ gives a power.
    - $L_K\le K^\beta$ gives a $(\log M)^{1/\beta}$-type bound.
    - Linear growth forces $L_K\gtrsim cS_K^2$, hence at best $(\log M)^{1/2}$.
    - All four are elementary consequences of Theorem C and Remark 5.3.
11. **Remark 8.5 (passive saddle): VALID WITH FIXES.**
    - The computation $\frac{d}{dt}\partial_1\vartheta=-\partial_1u_1\,\partial_1\vartheta$ and $\frac{d}{dt}u_2=\partial_2u_2\,u_2$ along the axis gives conservation of $\partial_1\vartheta/u_2$ only when $\partial_1u_1=-\partial_2u_2$, that is, for a divergence-free field. For a general steady field the statement as written is false, so "divergence-free" must be added (R3).
    - The SQG velocity is divergence-free, so the intended application is unaffected.
    - The rest is correct: axis invariance from $u_1(0,\cdot)=0$; the stagnation points $y=0,\pi$; oddness of $\partial_1\vartheta(0,\cdot)$ in $x_2$; and finiteness of the supremum when $\partial_2u_2(0,0)\ne0\ne\partial_2u_2(0,\pi)$.

## Duty 3 — citations against the sources

The arXiv sources and the Wu 1997 journal PDF were downloaded to `/tmp/audit1_src/`. Bibliographic data were checked against the DOI registry metadata; all 18 journal entries agree (volume, issue, pages, year), and the Stein entry has the standard data of the book.

| ref | checked against | finding |
|---|---|---|
| KNV07 | arXiv source (`data/src/P039/main.tex`) and PDF text | The theorem (1) and the two quoted sentences ("At this moment we do not know how sharp the upper bound (1) is. … sufficient for the proof of well-posedness.") are verbatim, on p. 2. The pointer "[Wu], Theorems 3.1 and 3.3" for local existence and regularity is in KNV §1, as the paper says. The equation $\theta_t=u\cdot\nabla\theta-(-\Delta)^\alpha\theta$, $u=(-R_2\theta,R_1\theta)$ with "the usual Riesz transforms" is as described in §1.2. Correct. |
| Ch23 | arXiv:2112.06416 source | Main Theorem 2 (Schwartz data on $\R^2$, any $\gamma>1$, constants depending only on $\gamma$) is correct. The remark after the proof, "Since there is no control for constants as $\beta^{-1}\to0$, we do not know how to improve it to $C\exp(C\|\theta_0\|_{L^\infty})$.", is verbatim. "$\log\log(r/\delta)$ for $\delta\ll r\lesssim1$" is verbatim from §1. For $\T^2$ only the KNV bound is quoted as a gradient bound (Choi also quotes Dong's decay of Sobolev norms on $\T^2$; O9). Nonlinearity 36 (2023) 2166–2192 is correct. |
| CV12 | arXiv:1110.0179 source | Theorem 2.5 "Pointwise nonlinear lower bound" for $f\in\mathcal S(\R^d)$ is correct, as is its $\alpha=1$ form. Theorem 3.2 "From Only Small Shocks to regularity" is correct. Its proof uses the lower bound "as shown in the proof of Theorem 2.5", with $\delta_0=c_1/(2c_5\|\theta_0\|_\infty^2)$; at small amplitude the OSS condition holds at all scales, which is exactly the paper's description of Theorem B. GAFA 22 (2012) 1289–1321 is correct. |
| Wu97 | journal PDF (iumj.indiana.edu) | Thm 2.3: smooth solutions with the same $H^k$ data ($k\ge3$) satisfy $\|\vartheta^{QG}-\vartheta^{DQG}\|_{L^2}\le C\kappa$ for $t<T^*$; "the convergence rate $O(\kappa)$ is optimal". This matches "$L^2$, at rate $O(\eps)$, on the lifespan of the latter". Prop. 2.1 restates the Constantin–Majda–Tabak local theory for $H^k$, $k\ge3$, on $\R^2$ or $\T^2$; the introduction states the BKM-type criterion. The "see also" in Thm 2.2 is fine. Wu's convention $\psi=-\Lambda^{-1}\vartheta$ differs from (1.1) by $\theta\mapsto-\theta$, which §1.2 covers explicitly. Correct. |
| St70 | not available (book); formula re-derived | The representation with constant $\frac1{2\pi}$ and the Fourier transform $-2\pi i\xi_j/|\xi|$ are correct for the paper's $R_j$. Stein's §III.1 kernel acts on $f(x-y)$, so his $R_j$ is $-R_j$ in the paper's notation. The parenthetical in the paper makes the sign unambiguous (optional clarification O8). |
| CC04 | publisher abstract (full text behind a challenge page) | "proving local existence, global results for small initial data in the super-critical case, decay of $L^p$-norms … Our proofs are based on a maximum principle". This is consistent with the paper's description. The pointwise inequality $2f\Lambda f\ge\Lambda(f^2)$ is the well-known CC04 inequality (also CC03 PNAS). Not checked line by line. CMP 249 (2004) 511–528 is correct. |
| CMT94 | publisher abstract; Wu 1997 §1–2 | Front formation from hyperbolic saddles, studied numerically together with analytic criteria, as the abstract describes. Local well-posedness and the BKM-type criterion are confirmed by Wu ("As shown by Constantin, Majda and Tabak [3], … local (in time) smooth solutions and the Beale-Kato-Majda type blowup conditions"). The saddle datum $\sin x_1\sin x_2+\cos x_2$ is standard and agrees with the verified material; the full text was not reachable. Nonlinearity 7 (1994) 1495–1533 is correct. |
| DEJ | arXiv v2 and v3 sources, v3 PDF; DOI metadata | The quoted theorem is Theorem A.9 (§A.4.2) of the compiled v3. Its rendered text agrees with the paper's Theorem 6.1 up to the two announced notational edits. The published Thm 3.10 (identical in v2 and in the v3 main text) matches the *Status* paraphrase, and its proof does use Theorem 2.5 ("Using Theorem [twistingthm2] …"). The paraphrase says "for SQG"; the source covers all $\alpha\ge\frac12$, including SQG. The numbering 1.1, 2.5 and 3.10 is right. Appendix A of v3 contains each item the paper attributes to it: the counterexample to Thms 1.1 and 2.5, the modified theorem "holding under a stronger hypothesis", the claim that the proof of 3.10 is "unaltered" near $\sin x\sin y$ for odd-odd, centrally symmetric perturbations, the new winding proof, the data conditions ($\|\omega_0\|_\infty\le2$, symmetries, level curve of value 1 with area $>\pi^2-\delta$), the "assume … a global in time smooth solution" opening, and the sketched final intersection count. The v3 date of 2 Dec 2026 and Invent. Math. 238 (2024), no. 1, 331–370 are correct. |
| GL26 | arXiv:2512.08816 source; DOI metadata | Theorem 1.1 ("Large-data norm inflation in $H^1$", on $\R^2$ or $\T^2$, $T\le\eps$, $\|\theta_0\|_{H^{1-\eps}}\le\eps$, ratio $\ge\eps^{-1}$) is correct. IMRN 2026, no. 11, rnag108 is correct. |
| others | DOI metadata | CaV10, CCW01, CLSTW12, Co98, CMZ22, HK21, JK24, KN12 and Wu02 are correct. KN10 appears in the journal as "Variation on a theme of Caffarelli and Vasseur"; the paper uses the arXiv title, which begins with "A" (O10). I did not check the content of CLSTW12 (closed access); the paper's description agrees with the hostile audit's reading. |

## Duty 4 — numerics (evidence only)

**`code/check_constants.py`** runs in under 1 s. Its output is identical to `code/check_constants_output.txt`:
- $C_0=9.3283420357$ and $m_*=0.1122359649$;
- $M_1(\frac14)=\frac{32}3$, and $\min_cM_1=10.582388$ at $c=0.288871$;
- the spectral rates at $Q$ agree with $\pm\frac M8-\frac43$, and the Richardson-extrapolated time-stepped rates agree within about $4\cdot10^{-6}$.

The docstring says it runs in "about 10 seconds"; this is harmless (O11).

**§7 growth ratios.** No script in `code/` reproduces Table 1, so I wrote an independent solver, `code_audit1/sqg_rerun.py`. It is pseudo-spectral with 2/3 dealiasing, Lawson IF-RK4 that integrates $\eps\Lambda$ exactly, CFL 0.4, single-threaded FFTs, and grid maxima. It runs in turnover time $s$ with viscosity $1/M$. Results:

| datum, $M$, $N$, $s_{\max}$ | this audit: $\cR_{\max}$ (at $s$) | Table 1 |
|---|---|---|
| A, 8, 256, 20 | 1.00000 (0) | 1.0000 |
| A, 12, 256, 20 | 1.00213 (0.29) | 1.0021 |
| A, 16, 256, 20 | 1.02302 (1.20) | 1.0230 |
| A, 24, 512, 20 | 1.08961 (3.20) | 1.0896 |
| A, 32, 512, 20 | 1.17187 (4.96) | 1.1719 |
| A, 48, 768, 20 | 1.32111 (6.43) | 1.3211 |
| A, 64, 768, 16 | 1.43452 (7.11) | 1.4345 |
| A, inviscid, 1024, 16 | 3.62668 (16, still increasing) | "about 3.6" (constructor 3.62623) |
| saddle, 16, 256, 20 | 1.00000 (0) | 1.0000 |
| saddle, 32, 512, 30 | 1.34831 (8.81) | 1.3483 |
| saddle, 48, 768, 26 | 1.93284 (9.93) | 1.9328 |
| saddle, 64, 768, 24 | 2.73856 (18.49) | 2.7387 (constructor: 2.73865 at $N=1024$, 2.73856 at $N=768$) |
| saddle, 64, 1024, 24 | 2.73865 (18.48) | 2.7387 (constructor 2.73865 at 18.48) |
| saddle, 96, 1536, 14 | 4.09076 (11.25) | 4.0908 (constructor 4.09076 at 11.25) |
| saddle, inviscid, 1536, 11 | 31.277 (11, still increasing; tail $4\cdot10^{-5}$) | "about 31" (constructor 31.265, run with $M=10^6$) |

So every entry of Table 1 and both inviscid claims are reproduced, at the constructor's resolutions. For the saddle datum at $M=64$ the fourth decimal depends on the resolution. At $N=768$ three independently written solvers (the constructor's, the hostile audit's and this one) all give $2.73856$ at $s=18.49$; at $N=1024$ this solver gives the table's $2.73865$. The inviscid saddle run here is exactly inviscid, whereas the constructor's used $M=10^6$; the two agree to $0.04\%$. All runs are in `code_audit1/rerun_*.txt`, with $\cR$ histories.

The §7 text checks out:
- $\cR_{\max}/M=0.042,0.040,0.043,0.043$ follows from the table entries.
- "about 3.6 at $s=16$" and "about 31 at $s=11$" agree with the stored constructor runs (3.62623, and 31.26 at $N=1536$) and with this audit's runs (3.62668 and 31.277).
- The slope "from 0.17 to about 0.8" is the slope on $4\le s\le10.4$. I recomputed it from the constructor's stored history. This audit's inviscid run gives $0.17$ averaged over $4\le s\le5$ and $0.83$ on $10.1\le s\le10.7$; near $s=0$ the slope is about $0.01$. The paper omits the interval (O12).

The paper says the entries "were reproduced to the digits shown by an independently written solver". This refers to the hostile audit's runs. For the saddle datum at $M=64$ that run was at $N=768$ and gave $2.73856$, which rounds to $2.7386$, not $2.7387$. With this audit's $N=1024$ rerun the sentence is now true in substance, so the point is optional; the sentence could also be made more informative (O16).

## Duty 5 — build, PDF and hygiene

**Build.**
- Three `pdflatex` passes in `/tmp/audit1_build/` give no warnings, no undefined references or citations, and no overfull or underfull boxes. The output has 15 pages.
- The rebuilt PDF and the committed `main.pdf` have identical `pdftotext` output and identical size. Only the creation and modification dates and the document ID differ (64 bytes).
- `main.tex` has md5 c5b944eee0203f953c19267737d83d73, as required.

**Metadata and author line.**
- Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- The prescribed one-sentence acknowledgment matches the required wording character for character. It is the last line before `\begin{thebibliography}`, under `\subsection*{Acknowledgments}`, and it is the only place where any such name occurs.
- No other company, lab, product or agent names appear in `main.tex`, the PDF text, the metadata or `code/`. The only vendor-derived strings are the standard thread-control environment-variable identifiers in `code/check_constants.py`, the same three as in the project's other papers. These are harmless.
- The PDF carries the standard `PTEX.Fullbanner` (the pdfTeX version string), as the previously passed papers do. This is harmless; suppressing it is optional (O13).

## Duty 6 — writing quality

The paper is precise and in plain mathematical English. It credits prior work carefully, including "known in substance" for Theorem B and "compare" for Lemma 4.1. It separates proved, conditional and numerical statements throughout: the abstract, the *Status* paragraph and the opening of §7 are exemplary. The issues found:
- One false general claim in §7 (R2).
- One missing hypothesis (R3).
- One misprinted identity (R1).
- One imprecise attribution in the introduction (R4).
- Several small wording points (O-list), including a reproduction sentence in §7 that is true in substance but imprecise (O16).

## Required changes

**R1 (Lemma 4.1, proof).** Replace
"With $r=\ell t$, $|\omega'(r)|r=\ell^{-2}|4-3t|t^{-4}$, and"
by
"With $r=\ell t$, $|\omega'(r)|\,r\dd r=\ell^{-2}|4-3t|\,t^{-4}\dd t$, and"

**R2 (§7, end of the paragraph after Table 1).** Replace
"A fixed datum cannot give $G\to\infty$; the numbers show growth factors of order one to order $M/24$ at moderate amplitudes, far below anything like $\exp\exp(CM)$."
by
"By the proof of Corollary~\ref{cor:qual}, $\cR(M\Theta_0)\to\infty$ as $M\to\infty$ whenever the inviscid solution from $\Theta_0$ has unbounded Lipschitz norm, and computations at moderate $M$ cannot decide this. The numbers show growth factors of order one to order $M/24$ at moderate amplitudes, far below anything like $\exp\exp(CM)$."

The reason: in context ("for each datum $\cR_{\max}$ increases with $M$ …") a "fixed datum" is a fixed profile $\Theta_0$ at increasing $M$, and then the sentence contradicts the paper's own argument. The proof of Corollary 5.5 uses exactly the data $M\Theta_0$ and gives $\liminf_M\cR(M\Theta_0)\ge\|\nabla\Theta(S)\|_\infty/\|\nabla\Theta_0\|_\infty$ for every $S$ below the inviscid lifespan. So a single profile whose inviscid Lipschitz norm is unbounded gives $G_\T\to\infty$; Theorem D rests on the same argument. Whether datum A or the saddle datum is such a profile is open.

**R3 (Remark 8.5).** Replace
"transported by a steady velocity field $u$ with the same symmetries"
by
"transported by a steady divergence-free velocity field $u$ with the same symmetries"

**R4 (§1.3, after Theorem C).** Replace
"Letting $M\to\infty$ in Theorem~\ref{thm:C} we obtain (Corollary~\ref{cor:qual})"
by
"Letting $M\to\infty$ in the proof of Theorem~\ref{thm:C} we obtain (Corollary~\ref{cor:qual})"

The reason: the hypothesis $\Gamma\ge2Ka$ of Theorem C gives only $\lim G_\T\ge\Gin/2$; the full ratio comes from the direct argument in the proof of Corollary 5.5.

## Optional changes

- **O1 (remark after Prop. 3.4).** "would not do as it stands" is stronger than what is shown. For datum A, $\theta_0=0$ at every maximum point and the maxima are nondegenerate, and the constructor had a separate argument for the plain cut-off. Suggested wording: "With a plain radial cut-off $\theta_0\,\eta_1(x/R)$ the term $\theta_0\nabla\eta_1(x/R)/R$ changes $|\nabla(\theta_0\eta_1(\cdot/R))|$ near the maximum points of $|\nabla\theta_0|$ in the transition region, and the location of the maximum would need a separate argument."
- **O2 (Corollary E).** By Remark 5.3 the corollary could be stated directly with exponent $1/(1+c_2)$, dropping the "If in addition…" sentence. Keeping the verified statement as the headline is also defensible.
- **O3 (abstract).** The abstract uses "$G(M)$" for both $G_\T$ and $G_\R$. "an inviscid blow-up of Type I" stands for the two-sided gradient bounds of Corollary E. Consider "(on the torus or on the plane)" and "with two-sided Type I bounds on the gradient and a Type I bound on the Hessian".
- **O4 (Problem 8.3).** Replace "numerically $M_c\le4.4$" by "uncertified numerics suggest $M_c\le4.4$".
- **O5 (Lemma 4.2, proof).** Replace "applied to $\theta-c$ (which does not change $\nabla u$)" by "applied to $\theta-c$ (by linearity and $T_{ij}c=0$, $T_{ij}(\theta-c)=T_{ij}\theta=\partial_ju_i$)". This is needed on $\R^2$, where $\theta-c\notin H^r$.
- **O6 (§1.3, after Theorem A).** Two wording points.
  - "the gradient grows at the rate $\frac M8-\frac43$" is true growth only for $M>\frac{32}3$. Consider "$\log|\nabla\theta|$ changes at the rate $\frac M8-\frac43$".
  - "the strain stretches the level lines" can be misread: lengthening the level lines would increase the gradient. At the mixed points the stretching axis is parallel to $\nabla\theta_0$, so the strain pulls the level lines apart. Consider "the stretching axis is parallel to $\nabla\theta_0$".
- **O7 (Lemma 6.3, proof).** Replace "(if $\nabla^\perp$ in \cite{DEJ} is $(\partial_2,-\partial_1)$, take $\Theta=\omega$ instead; see \S\ref{sec:setting})" by "(in \cite{DEJ}, $\nabla^\perp=(-\partial_2,\partial_1)$, as here)".
- **O8 (Lemma 2.3, proof).** After the Stein citation, add "(in \cite{St70} the kernel acts on $f(x-y)$, so the Riesz transform there is $-R_j$ in our notation)".
- **O9 (§1.4).** Replace "for periodic data only the bound (1) is quoted there" by "for periodic data the only gradient bound quoted there is (1)".
- **O10 (bibliography, KN10).** Use the journal title "Variation on a theme of Caffarelli and Vasseur".
- **O11 (`code/check_constants.py` docstring).** Replace "about 10 seconds" by "under a second".
- **O12 (§7).** Replace "with $d\log\cR/ds$ increasing from $0.17$ to about $0.8$" by "with $d\log\cR/ds$ increasing from $0.17$ to about $0.8$ on $4\le s\le10.4$".
- **O13 (build).** `\pdfsuppressptexinfo=-1` would remove the pdfTeX banner from the PDF.
- **O14 (§6.1).** In the compiled v3 the quoted result is Theorem A.9, in §A.4.2. Citing it as "\cite[v3, Theorem~A.9]{DEJ}" in the theorem label and in the sentence before it would pin it down. The paper currently identifies it only by the subsection title, which is accurate.
- **O15 (§1.4, "The inviscid equation").** "Small-scale creation … has been proved for several norms" lists \cite[Theorem~3.10]{DEJ}, whose published proof relies on the false Theorem 2.5. The same paragraph does end by pointing to §6.1. Consider replacing "(Drivas, Elgindi and Jeong \cite[Theorem~3.10]{DEJ}, in the form ``blow-up or linear growth'')" by "(stated by Drivas, Elgindi and Jeong \cite[Theorem~3.10]{DEJ} in the form ``blow-up or linear growth''; see \S\ref{sec:DEJ} for its status)".
- **O16 (§7, last sentence of the "Growth ratios" paragraph).** The sentence refers to the hostile audit's runs, which gave $2.73856$ (that is, $2.7386$) for the saddle datum at $M=64$, because they used $N=768$. This audit's reruns reproduce every entry of Table 1 to the digits shown, including $2.73865$ at $N=1024$, so the sentence is true in substance. A more informative version: replace "The entries for datum A at $M=16,32,64$ and for the saddle datum at $M=32,64$ were reproduced to the digits shown by an independently written solver." by "All entries of the table were reproduced to the digits shown by independently written solvers at the same resolutions; for the saddle datum at $M=64$ the value at $N=768$ is $2.73856$."

## Verdict

PASS WITH MINOR REVISIONS — required changes R1–R4 as above (a misprinted identity in the proof of Lemma 4.1; a false sentence about fixed data in §7; the missing "divergence-free" in Remark 8.5; "in the proof of" Theorem C in §1.3); optional changes O1–O16. Theorems A, B, C, Corollary E and all 11 BEYOND items are correct (item 11 after R3); Theorem D is correctly and clearly conditional on the exactly quoted DEJ v3 statement; citations, build, metadata and hygiene pass; every number in §7 is reproduced.

## Re-review of revision 1

STATUS (2026-12-08 01:09 UTC): re-review COMPLETE. Verdict: **PASS**.

Checked: `REVISIONS.md`; `main.tex` (md5 789568179059fe732748b9a504e182c2) and `main.pdf` (md5 bfac5afdbcd44bb65dc91663e45a762c). Both values are the ones recorded in `STATUS.md` and `REVISIONS.md`. I did not read `AUDIT_paper_2.md`. A word-level diff against the audited source (md5 c5b944eee0203f953c19267737d83d73) shows exactly nine changed passages, all listed in `REVISIONS.md`; nothing else changed.

**This audit's required changes.**
- R1 (proof of Lemma 4.1) is applied verbatim. The identity $|\omega'(r)|\,r\,dr=\ell^{-2}|4-3t|\,t^{-4}\,dt$ is correct, since $\omega'(\ell t)=\ell^{-4}t^{-5}(4-3t)$ and $r\,dr=\ell^2t\,dt$.
- R2 (§7) was merged with the other audit's replacement of the same sentence. The new text is "By the proof of Corollary 5.5, $\cR(M\Theta_0)\to\infty$ as $M\to\infty$ whenever the inviscid solution from $\Theta_0$ has unbounded Lipschitz norm; computations with two data and $M\le96$ cannot decide this and say nothing about the limit of $G$. The numbers show …". It is correct:
  - The first clause is exactly what the proof of Corollary 5.5 gives. That proof uses the data $M\Theta_0$ and gives $\liminf_M\cR(M\Theta_0)\ge\|\nabla\Theta(S)\|_\infty/\|\nabla\Theta_0\|_\infty$ for every $S$ below the inviscid lifespan.
  - The second clause is accurate and appropriately modest.
  - The false sentence "A fixed datum cannot give $G\to\infty$" is gone.
- R3 (Remark 8.5) is applied verbatim: "steady divergence-free velocity field".
- R4 (§1.3) is applied verbatim: "Letting $M\to\infty$ in the proof of Theorem C".

**The other changes.** None of them introduces an error.
- **Theorem 2.2** is now attributed to [CMT94] alone. The added sentence reads "Local existence and uniqueness for $H^k$ data, $k\ge3$, are also stated in [Wu97, Prop. 2.1]; [Wu97, §2] attributes the continuation criterion to [CMT94]." I checked it against the journal text, and both claims are accurate.
  - Prop. 2.1 gives a unique smooth solution for a short time, for $H^k$ data with $k\ge3$, on $\R^2$ or $\T^2$. It adds integrability on the existence interval but states no continuation criterion.
  - Wu's §2 opens with "As shown by Constantin, Majda and Tabak [3], … local (in time) smooth solutions and the Beale-Kato-Majda type blowup conditions have been obtained."
- **§1.5** now says that "$\lim_{M\to\infty}G_\T(M)=\infty$ is proved only conditionally (Theorem D)". This is correct; $G_\T$ is non-decreasing, so the limit exists. It now agrees with the abstract, Theorem D and §6.
- **§1.4** now says DEJ Theorem 3.10 was "stated", and adds "its published proof uses [DEJ, Theorem 2.5], to which the revision [DEJ, v3] gives a counterexample". This agrees with the arXiv v2 and v3 sources checked in duty 3: the proof of Theorem 3.10 invokes Theorem 2.5, and Appendix A of v3 gives the counterexample. The sentences that follow (on the gradient norm, and the pointer to §6.1) still read correctly.
- **After Corollary E**, "In particular" is right, and the former "Equivalently" was not. Corollary E gives $G_\T(M)\ge(M/C_*)^{1/(2+c_2)}$ for large $M$, and $G_\T(M)=M^{o(1)}$ excludes every positive power. So the statement follows from the corollary but is not equivalent to it.

**Build and hygiene.**
- **Build.** Three `pdflatex` passes on a copy in `/tmp/audit1_rev1_build/` give no warnings, no undefined references or citations, and no overfull or underfull boxes. The output has 15 pages.
- **PDF match.** The rebuilt PDF has the same size as the committed `main.pdf` and identical `pdftotext` output. The 70 differing bytes are the creation and modification dates and the document ID.
- **Metadata.** Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- **Names.** The prescribed acknowledgment line is unchanged and is still the last line before `\begin{thebibliography}`. No other names occur.
- **`STATUS.md`.** Its md5 values match the files, and it records this audit's verdict and R1–R4 accurately.

**Optional (no action needed).** The merged §7 sentence speaks of "computations with two data and $M\le96$". This leaves out the inviscid runs reported in the same paragraph. Those runs cover only finite time windows and cannot decide the question either, so the sentence is true as it stands.

**Verdict on revision 1: PASS.** No required change remains.
