# Paper audit 1 of version 8: chemotaxis-bound (N178)

Paper: "On $\gamma$-uniform $L^\infty$ bounds for a Fokker--Planck flow arising in chemotaxis-enhanced reactions".
Auditor: paper auditor 1, 2026-12-10 to 2026-12-11.

## Header

**Audited files** (commit a84ec174; the later commits up to d7771ffa change nothing in `paper/chemotaxis-bound/` except that they add
`AUDIT_paper_2_v8.md`, which I did not open, so every file below keeps the md5 shown):

| file | md5 | notes |
|---|---|---|
| `paper/chemotaxis-bound/main.tex` | `23e9d03f452332772c7dbf341477b45b` | 2710 lines |
| `paper/chemotaxis-bound/main.pdf` | `50c62dc3bd8d0cc4f55079122f4fe912` | 72 pages |
| `paper/chemotaxis-bound/STATUS.md` | `d0ecfab4df1ca52acb14117039e43167` | whole file (1103 lines); audited section "Version 8", lines 1–219 |
| `paper/chemotaxis-bound/code/README.txt` | `df660e5d1f6e583a56fb9671eea7d818` | |
| `code/gap_regime/check_T.py` | `31483b83cadcc80fe38060bfbfbc31ef` | outputs `out_C.txt` `3828e52499584e8d656e88ee20c12856`, `out_D.txt` `32046b68bbfdb98ced0c484a34089a15` |
| `code/gap_regime_indep/coupled_check.py` | `2cdb59436b3c2a80459dd622650f199a` | outputs `out_coupled_a.txt` `6243653b3d06666fc45a2c78a45ae6bb`, `out_coupled_b.txt` `f7e8be27be0a62cc6f08dc06e5d1e85b` |
| `code/gap_regime_indep/mc_identities.py` | `a61117a0f8fb3f42ba62e35f833fcecb` | outputs `out_mc_01.txt` `95b11baec42d1e60dc5babab00d325b3`, `out_mc_23.txt` `0b265ca028f5aa29bd31d15cca8f0c76` |
| `code/gap_regime_indep/mc_dt_check.py` | `b614b7fad5f7c77873d9c80f299e5f27` | output `out_mc_dt.txt` `e5a4793db5c1157a8fb3ea7752d0f1b8` |
| `code/gap_regime_blind/coupled_pde.py` | `5fba1f2f593454dae4b121cfbed347df` | output `coupled_pde.out` `5967e1e657ef105ff87749a461959b50`: in the working tree, **not committed** (R1) |
| `code/gap_regime_blind/static_R5.py` | `ec4d8d720014e4e92311888444be0d7d` | output `static_R5.out` `10cdeb90ca09a44cbaf04359f385aabb`: in the working tree, **not committed** (R1) |

All scripts and committed outputs under `code/gap_regime*` are byte-identical to the tracked originals in `targets/chemotaxis-bound/code_H/`,
`code_hostile_H/` and `code_blind_H/`.

**Compared with** version 7 FINAL (commit 6f66e268, `main.tex` md5 `13ce2e312f5f0d09ec60ff0bbe5cda6a`), through the full diff
`git diff 6f66e268 a84ec174 -- paper/chemotaxis-bound/main.tex` (395 insertions, 22 deletions; 14 hunks, all read).

**Records used**:
- `targets/ROLES.md` (`75d172d33b685f923181b853a76e43d5`).
- In `targets/chemotaxis-bound/`:
  - `constructor_H.md` (`86fc5155748f8f6eca68c77b840b3939`), `audit_hostile_H.md` (`5619114dc1a97a38e8b2f1f48923855c`);
  - `blind_statements_H.md` (`f20385896d4321c51c1470f7f6ea53d6`), `blind_reconstruction_H.md` (`75aef4dda579d50e9508d19dc5658d02`);
  - `AUDIT.md` (`53673ec0b8f09f39b45b9355453dd23d`, 323 lines, through "Coordinator's verdict, eighth pass").
- The source [KNRY]: `data/src/P126/main.tex` (`7b14e2c4b9a742e1d88a6a545486e276`), for statements, section numbers and quotations.

I did not open `AUDIT_paper_2_v8.md` or the other auditor's folder, and I ran no git write command.

**Scripts**: `paper/chemotaxis-bound/code_audit1_v8/rerun_v8.sh` (md5 `52eab349b84af6f37af464730a4bafb1`).
- It copies the three `code/gap_regime*` directories to a fresh directory in /tmp and reruns the nine commands that `code/README.txt` gives for them.
  The runs are single-threaded (OMP, OPENBLAS, MKL and NUMBA thread counts 1, `PYTHONDONTWRITEBYTECODE=1`), and each output is compared byte for byte
  with the stored one. Nothing beyond reproduction was computed, per the owner directive.
- The reruns are in `/tmp/audit1_v8_repro_20261210_235626/` (Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1).
- The clean four-pass rebuild is in `/tmp/a1v8_build_000946/`.
- A test build of the required text fixes R2–R5 is in `/tmp/a1v8_patched_final_002548/`.

Line numbers below refer to `main.tex` with md5 `23e9d03f…`. Theorem, lemma and equation numbers are those of the compiled version 8, read from
the rebuilt `main.aux`.

## Verdict: **PASS WITH FIXES**

The new mathematics is correct. I checked every step and every displayed constant of the following:
- the unmarked results: Theorems R and T, Corollary S, Lemmas 10.13–10.16, Proposition 10.19 and Theorem 10.21;
- the results marked †: Lemma 10.17, Remark 10.18(a) and (c), Example 10.20, Proposition 10.22, the general statement after the proof of
  Corollary S, Lemma 10.23, Remark 10.24 and Corollary 10.25;
- the changed material of version 7: Proposition 10.11, Remark 10.12, Sections 12.3 and 12.5.

Every use of Theorem T stays inside $[0,\tau_C]$, and all constants are absolute or depend only on $c$. The arithmetic of Theorem R and of the
family of Corollary S is right. The claims about [KNRY] are accurate, its quotations are verbatim, and F3 of the eighth pass is applied correctly.
The removal of † from Proposition 10.11 is justified. The formalities are clean, and the four-pass rebuild has no error, warning or bad box.
Every stored output of the new code is reproduced byte for byte, apart from one wall-clock stamp, and every quoted number matches.

There are five required fixes. None of them changes a theorem, a number in a statement, or the numbering:
1. **R1 (repository).** Three output files that the paper and the README cite are git-ignored and absent from the commit.
2. **R2 (line 2166).** Remark 10.12(b) has lost the † on the seventh-pass bound derived from (T). That derivation was checked by one pass only, and
   now that Theorem T(b) proves (T), it reads as an unconditional result.
3. **R3 (line 2590).** The "missing statement" at the end of §12.3 is, read literally, impossible in the regime it is meant for.
4. **R4 (line 2544).** Item (i) of §11 misdescribes the initial datum of the run with $L=16$. The quoted numbers do not depend on that run.
5. **R5 (line 467).** The verification record names the wrong bound of Lemma 10.4 as the one that the audit of the eighth pass checked again.

## Required fixes

### R1 — repository (no change to `main.tex`)

`.gitignore` line 5 (`*.out`) matches three output files that the paper and the README cite. They therefore exist only in the working tree: they are
not in commit a84ec174 or in HEAD d7771ffa, and none of the 119 tracked files under `paper/chemotaxis-bound/code/` ends in `.out`.

| file | md5 | cited in |
|---|---|---|
| `code/gap_regime_blind/coupled_pde.out` | `5967e1e657ef105ff87749a461959b50` | item (i) of §11; README lines 361, 369, 625 |
| `code/gap_regime_blind/static_R5.out` | `10cdeb90ca09a44cbaf04359f385aabb` | item (i) of §11; README lines 362, 634 |
| `code/log_factor_blind/check_R5_R6.out` | `4335fa2156cee72f649d54c376480881` | README lines 338, 564, 572, 578, 585 (missing since version 6) |

The working-tree files are byte-identical to `targets/chemotaxis-bound/code_blind_H/coupled_pde.out`, `code_blind_H/static_R5.out` and
`code_blind_F/check_R5_R6.out`, which are tracked there because they were force-added.

Fix (coordinator):

```
git add -f paper/chemotaxis-bound/code/gap_regime_blind/coupled_pde.out \
           paper/chemotaxis-bound/code/gap_regime_blind/static_R5.out \
           paper/chemotaxis-bound/code/log_factor_blind/check_R5_R6.out
```

**Why.**
- §11 (line 2500) says that the scripts, the commands "and their outputs are in the directory `paper/chemotaxis-bound/code/`", and README lists
  the output file for each number.
- For the blind numbers of item (i) (52.7, 53.7, 96.4, 56.4, 56.5, 114.9, and 20.0, 36.6, 43.7) the cited files are not in the repository.

### R2 — line 2166 (Remark 10.12(b): restore the marker on the seventh-pass derivation)

Old:

```latex
Granting (T), the write-up of the seventh pass derived
```

New:

```latex
\onepass{} Granting (T), the write-up of the seventh pass derived
```

**Why.**
- The sentence still states a mathematical derivation: granting (T), $\tau_C\le L^2/(4a_T)+\frac32$, obtained by applying (T) on many disjoint unit
  intervals.
- Version 7 marked it †, because only the audit of the seventh pass checked it.
- In the eighth pass, the blind reconstruction listed "Remark `gap`(b)–(c) (not results)" among the things it did not use
  (`blind_reconstruction_H.md` line 12). Neither the write-up nor the audit of the eighth pass mentions the derivation.
- STATUS removes the marks of (b) and (c) because "they are no longer conditional statements" (lines 105 and 135). That reason does not apply
  to this sentence. On the contrary, the sentence before it says that Theorem T(b) proves (T). Together they give an unconditional bound
  $\tau_C\le L^2/(4a_T)+\frac32$ with $C=\frac72$. By the convention of §1.11 ("Statements marked † were checked by one pass only"), an unmarked
  bound reads as checked by more than one pass.
- The bound is not implied by the new results. Its leading term is about $L^2/(3m)$, since $a_T\approx\frac34m$. Theorem 10.21 and
  Proposition 10.22 give about $L^2/m$.
- The paper marks other reported but unreproduced derivations of earlier write-ups in the same way: Remark 12.3 carries † for this reason.
  The marker is placed mid-paragraph as at lines 1167 and 1217.
- The fix builds cleanly, and no numbering changes.

### R3 — line 2590 (§12.3: the missing statement for the risky regime)

Old:

```latex
is at most $C\theta\gamma^{-1}\log\gamma$ times the trapped mass.
```

New:

```latex
is at most $C\theta\gamma^{-1}\log\gamma$ times the time integral of the trapped mass over this phase.
```

**Why.**
- As written, the sentence bounds the space–time integral $\int\!\int\rho_1\rho_2$ over the reaction phase by $C\theta\gamma^{-1}\log\gamma$ times
  the trapped mass, which is at most $M_0$.
- By (S5), this integral equals the mass consumed during the phase divided by $\epsilon$, which is of order $\theta/\epsilon$ if the phase consumes a
  fixed part of $\pi\theta/2$.
- The literal statement would therefore force $\epsilon M_0\gtrsim\gamma/(C\log\gamma)$. That contradicts the regime of risky reaction,
  $\epsilon M_0\le1$, which the sentence is about.
- The intended statement compares rates. If $\int\rho_1\rho_2\,dx\le C\theta\gamma^{-1}\log\gamma\,M_{\rm trap}(s)$ on average over the phase, the
  phase lasts at least of order $\gamma/(\epsilon M_0\log\gamma)$. That is the penalty "of order $\gamma/\log\gamma$" which the same sentence infers
  from the static computations, the dynamic counterpart of $\int\rho_2\,d\pi_\Phi\approx\theta\gamma^{-1}\log\gamma$ when
  $\rho_1\approx M_{\rm trap}\pi_\Phi$.
- The wording is inherited from `constructor_H.md` lines 669–671.

### R4 — line 2544 (§11 item (i): the computational disk of the audit's scheme)

Old:

```latex
is a Gaussian of standard deviation $0.3$ centred at $r=L-1$.
```

New:

```latex
is a Gaussian of standard deviation $0.3$ centred at $r=L-1$, restricted to the computational disk $\{|x|\le12\}$, which has a no-flux boundary, and renormalized to mass $M_0$; for $L=16$ this centre lies outside the disk, and $99.9\%$ of the mass of $\rho_1(\cdot,0)$ lies in $\{11.8\le|x|\le12\}$.
```

**Why.**
- `coupled_check.py` always uses the radial grid on $[0,12]$ (`R=12.0`, not changed for any case). Fluxes are assembled only across interior
  faces, so the outer boundary has no flux.
- The initial radial mass density is `M0 * g / (g.sum() * h)`, with $g=\exp(-\frac12((r-(L-1))/0.3)^2)$.
- For case C ($L=16$, centre $15$), $g\le1.8\cdot10^{-22}$ on the grid, and the normalized datum is the tail of the Gaussian at the outer
  boundary: 99.904% of the mass lies in $[11.8,12]$, at a mean distance $0.029$ from $r=12$.
- The run is still an instance of (S) with $L=16$, since $\rho_1(\cdot,0)$ vanishes on $B_8$ up to rounding. But it is not the datum that item (i)
  describes, and the reflecting boundary sits where the mass starts.
- The quoted minima do not come from this run. Case C gives $26.3$ for Theorem T(a) and $9.52\cdot10^3$ for T(b). The quoted minima $23.2$ and
  $9.2\cdot10^3$ come from cases B and A ($L=8$). For $L=8$ the restriction to the disk is immaterial: the Gaussian centred at $7$ is more than
  $16$ standard deviations from the boundary, and the drift points inward.
- The description is taken from `audit_hostile_H.md` line 305, which has the same inaccuracy.

### R5 — line 467 (§1.11: which bound of Lemma 10.4 was checked again)

Old:

```latex
In Section~\ref{sec:halftime}, Lemma~\ref{lem:early} and Proposition~\ref{prop:pass} were checked by the audit of the seventh pass only, and the second bound of Lemma~\ref{lem:early} was checked again by the audit of the eighth pass.
```

New:

```latex
In Section~\ref{sec:halftime}, Proposition~\ref{prop:pass} was checked by the audit of the seventh pass only, and Lemma~\ref{lem:early} by the audit of the seventh pass; the audit of the eighth pass checked the first bound of Lemma~\ref{lem:early} again and referred to the argument of this paper for the second, which no blind reconstruction proved.
```

**Why.**
- The write-up of the eighth pass re-derived only the first bound of Lemma 10.4. Its ledger reads "Lemma B1 (first bound) and Proposition T0,
  re-derived" (`constructor_H.md` line 628), and for the second bound it says "Paley–Zygmund, as in the paper" (line 128).
- The audit of the eighth pass checked that text. It wrote "**Lemma B1, first bound.** … Correct. The second bound (Paley–Zygmund) is the paper's"
  (`audit_hostile_H.md` lines 71–79).
- The audit's closing sentence, "Lemma B1 and Proposition T0 have now been checked by two hostile passes", is the only support for the current
  wording. Its explicit check is of the other bound.
- The current sentence also says that Lemma 10.4 was checked "by the audit of the seventh pass only" and, in the same breath, that part of it was
  checked again.
- The new sentence is accurate under either reading of the audit, and it agrees with the later sentence of the same paragraph: the blind
  reconstruction of the eighth pass proved the first bound.
- The † on Lemma 10.4 stays. Corollary 10.25, the only new result that uses the second bound, is marked † already. Proposition 10.11 and
  Remark 10.24(c) use only the first bound.
- I re-derived the second bound: $s\ge4|y|^2/\gamma$ gives $A\le\mu/2$, and Paley–Zygmund with $\E G_\mu^2=\mu^2+\mu\le2\mu^2$ gives $\frac18$.
  So the bound is true.
- The test build of R2–R5 is clean: 72 pages, 0 errors, 0 warnings, 0 undefined references, no overfull or underfull boxes, and every label, number
  and page unchanged. Only lines 467, 2166, 2544 and 2590 change; the patched `main.tex` has md5 `0ea16c05b51d32273a57135bee903059`.

## Optional suggestions

- **O1 — STATUS.md lines 98 and 202–203, to match R5.** Line 98: replace `the second bound of Lemma 10.4 checked again` by
  `the first bound of Lemma 10.4 checked again by the eighth audit, which referred to the paper for the second`. Lines 202–203: replace
  `(the eighth audit checked it again, the blind did not prove it)` by
  `(the eighth audit re-derived only the first bound and referred to the paper for the second; the blind did not prove it)`.
- **O2 — STATUS.md line 596 (section "Version 5", since commit 9fdb8d34).** The line quotes the prescribed acknowledgment sentence verbatim, in
  single quotes. ROLES.md (line 60) makes the Acknowledgments sentence of each paper and the README intro sentence "the only permitted mentions of
  such names", and a copy in STATUS.md is neither. Replace `the acknowledgment sentence '…' appears once`, where `…` is the quoted sentence, by
  `the prescribed acknowledgment sentence appears once`. This is outside the audited section and predates version 8, but it is the only occurrence
  of such names in the paper folder outside the Acknowledgments.
- **O3 — records.** `audit_hostile_H.md` line 305 describes the audit's initial datum as "a Gaussian ring of width 0.3 at |x| = L − 1" also for
  $L=16$ (see R4). The coordinator may wish to note this beside the eighth-pass record in `AUDIT.md`.

## Checks performed

### 1. Mathematics of the new material

**§1.8.** The statements of Theorems R and T and Corollary S agree with §10, and Theorem 1.1 of [KNRY] includes $\chi\gamma/\epsilon\ge c$ and (1.6).
So "under the hypotheses of Theorem 1.1 with a larger constant in (1.6)" is accurate. The remark after Theorem T is correct:
- $\frac32(1-e^{-1})=0.948\ge0.94$;
- (T) with $(0.0249,\frac32)$ and $(0.0249\min\{1,c\},\frac72)$, from $0.0396(1-e^{-1})=0.02503\ge0.0249$ and
  $1+\log(25\gamma)\le\gamma^{1/2}$ for $\gamma\ge100$ ($8.82\le10$ at $\gamma=100$, and the gap widens);
- the depth $\gamma|x|^2/4\le\gamma/16$ in $B_{1/2}$.

**Lemma 10.13.** I checked:
- monotonicity of $A$ and $A\le\min\{\theta r^2/2,2\theta\}$;
- the radial eigenvalues $\chi A/r^2-\chi\rho_2\in[-\gamma,\gamma/2]$ and the tangential ones $-\chi A/r^2\in[-\gamma/2,0]$, hence $\nabla\Phi$ is
  $\gamma$-Lipschitz;
- the bathtub bound $A\ge A_H$ for finite $u\le\tau_C$, from $D(u)\le\pi\theta/2$ and $\eta\ge\chi_{B_1}$;
- $|\partial_u\nabla\Phi|\le\gamma\epsilon K_1$, $\Delta U=\chi\rho_2$, $0\le U\le\gamma|x|^2/4$, and $\partial_uU\le0$.

**Lemma 10.14 (Feynman–Kac).**
- The coefficients of the backward equation are bounded and uniformly Hölder on $\R^2\times[t,T]$: the drift is Lipschitz in $x$ and in $u$, and
  $\rho_2$ is Hölder in $x$ and $C^1$ in $u$. These are the hypotheses of [Fr, Ch. 1] for the fundamental solution with Gaussian bounds.
- The Itô step, the mean-zero martingale with bounded integrand, and the limit $\delta\to0$ are correct.
- In the duality step, $\partial_u\rho_1\in L^\infty_{\rm loc}(L^2)$ follows from (S1), (S3) and $H^2\subset L^\infty$. Both integrations by parts
  are legitimate: $\rho_1,\psi\in H^2$ and $\rho_1\nabla\Phi\in H^1$.
- The extension from $C_c^\infty$ to bounded Borel $f$ is fine.
- It is right that the lemma is unmarked: the blind reconstruction proved it by duality with the weak form and cutoffs, without (S6).

**Lemma 10.15.**
- The radial SDE is right, with $\sigma(y)=2\sqrt2\sqrt{y^+}$ and $|\sigma(y)-\sigma(y')|^2\le8|y-y'|$.
- Pathwise uniqueness for the comparison equation follows from [RY, Ch. IX §3], the weak solution from the flat-top flow (since
  $2rH'=-\gamma(\min\{r^2,1\}-\frac12)^+$), and the strong solution from Yamada–Watanabe [RY, Ch. IX §1].
- The local time of $Y-Z$ vanishes, and Tanaka's formula with Gronwall gives $Y\le Z$. The drift inequality $b_1\le b_2$ uses only $u\le T\le\tau_C$.
- The averaging uses the invariance of $e^H$. The constants are right: $e^{H-H(0)}=(2/e)^{\gamma/8}|y|^{-\gamma/4}$ for $|y|\ge1$, recomputed from
  $\int_{1/\sqrt2}^1\frac\gamma2(s-\frac1{2s})\,ds=\frac\gamma8(1-\log2)$, then $\pi_H(B_{1/2})\le\frac12$, the tail $0.00411\le0.0042$ at
  $\gamma=100$ (decreasing in $\gamma$), and $1.0042\cdot2\le2.01$.

**Lemma 10.16 and Theorem T(a).**
- The Itô formula for $U$ gives (40); the virial identity (a) and the Cauchy–Schwarz step (c) are right.
- Proof of (a): $\alpha\ge2w-1.005$, then $(2w-1.005)^2\ge3.839w^2$ for $w\ge25$, which gives $1.910w\ge1.91w$; next
  $1.91w-\gamma/16\ge1.66w$; concavity gives $\frac{1.66}\gamma\ge\frac3{2\gamma}$.
- Lemma 10.15 is used at $T=t+w\le\tau_C$ only.

**Lemma 10.17 (†).**
- $U\le0.04$ on $\overline{B_{2\delta}}$, and the comparison $R\le\bar R$ on $[t,S]$ holds and needs only $\chi A\ge0$.
- $\bar R$ has the law of $|x+\sqrt2W'|$ up to the level $\delta$.
- For the occupation time: $|z-x|\le0.6$; I recomputed $E_1(0.27)=0.98492$ from its series; the upper bound is $\delta^2(1+\log(h/\delta^2))$ with
  $h/\delta^2=25\gamma/3$.
- No restriction to $\tau_C$ is needed.

**Theorem T(b).**
- $(2\cdot\frac23-1.005)^2/(2.01\cdot\frac23)=0.08045\ge0.08044$, then $G\ge0.04044$, and $0.04044\cdot0.984=0.03979\ge0.0397\ge0.0396$.
- On $\{\sigma\le t+\frac13\}$ one has $\sigma+\frac23\le t+1\le\tau_C$. The strong Markov property is used in the form of [RY, Ch. III §3], as in
  Proposition 9.13.
- The derivation of (T) after the proof is right, including $\epsilon\theta\le\gamma^2/c$.

**Remark 10.18.**
- (a): $0.99/2.01=0.4925$, then $0.24\,\theta/\gamma$, and $0.24(1-e^{-1})=0.152\ge0.15$; the top level set contains $B_{\gamma^{-1/2}}$.
- (c) is stated conditionally, as F1 of the eighth pass requires.
- In (d), the blind's moment bound $\frac12+4(8\pi/300)^{1/2}+32(2/e)^{12.5}/84=1.666\le1.67$.

**Proposition 10.19.** The identities (1)–(3) are right, the boundary terms vanish since $e^\phi\lesssim r^{-\gamma/4}$, and Chebyshev's integral
inequality in (4) is right. $4/1.0042=3.983\ge3.98$.

**Example 10.20 (†, with the ‡ ramp).** The ramp makes $\rho_2$ Lipschitz, as F2 of the eighth pass requires. I checked:
- the eaten mass is at most $\pi\theta/2-\pi\theta q/4$, using $r_2<0.8$;
- $U=q\gamma|x|^2/4$ on $B_{r_1}$, and $e^{-U}\le\gamma^{-1}$ off $B_{r_1}$;
- (i): $3q\theta$, and $24\log\gamma/3.98=6.03\log\gamma$;
- (ii): $\int_{B_{1/2}}e^{-U}\ge0.9\cdot4\pi/(q\gamma)$, and $\int e^{-U}\le1.2\cdot4\pi/(q\gamma)$ ($0.363\le0.409$ at $\gamma=100$, and the
  margin grows with $\gamma$);
- the stationarity of $e^\Phi$ via Lemma 2.1(b), which needs only a bounded Lipschitz drift, then $48\,\theta w\gamma^{-1}\log\gamma$.

**Theorem 10.21.** I checked:
- $\lambda\ge\Lambda_*/2$, $\lambda\le\Lambda_*$, and $\lambda+\log\lambda\le\Lambda_2$;
- Proposition 10.11 at $s\le\tau_C$, and $c_3M_0e^{-\lambda}\ge14\gamma\theta\ge4\pi\theta$;
- $\frac32(1-e^{-1})/2=0.474$;
- the case $z\ge1$ gives $6.64\theta$; the case $z<1$ gives $0.1185\cdot14\theta=1.659\theta$, via $\lambda e^\lambda\le e^{\Lambda_2}$; both exceed
  $\pi\theta/2=1.571\theta$;
- the two final bounds, including $w=L^2/(4\lambda)$ when $L^2\ge\gamma\lambda$.

**Proposition 10.22 (†).** $0.0396(1-e^{-1})=0.025032\ge0.02503$, then $0.02503\cdot510/2=6.38$ and $0.02503\cdot510/8=1.596\ge1.59$; also
$510\gamma\ge4\pi$, and the windows $[s+j,s+j+1]$ lie in $[0,\tau_C)$.

**Lemma 10.23 (†).**
- $|x-y|\ge L/4$ for $|x|\le2$, $|y|\ge L/2$, $L\ge8$, and $|B_2|=4\pi$.
- $\int_0^te^{-L^2/(64s)}s^{-1}\,ds=E_1(L^2/(64t))$ and $E_1(z)\le e^{-z}/z$, so the value at $t=L^2/(64\lambda)$ is $\theta/\lambda<\pi\theta/2$.

**Remark 10.24 (†).**
- (a): (1.6) holds, $m=KB+N=Q_*$, and $\tau_D/\tau_C\ge(KB+N)/(256KB)\,(1+o(1))$.
- (b): $\tau_D/\tau_C>Q_*/(384\log(\epsilon M_0))$, using $4L^2/Q_*+2\le6L^2/Q_*$ for $L^2\ge Q_*$.
- (c) follows F3 (next subsection).

**Corollary 10.25 (†).**
- The lower bound is right.
- For the upper bound: the second bound of Lemma 10.4 applies because $t_0-\frac12=4L^2/\gamma\ge4|y|^2/\gamma$, and
  $c_3M_0/8-\pi\theta/2\ge c_3M_0/16$ follows from $M_0/\theta\ge8\pi/c_3$.
- Theorem T(a) applies on $[t_0,t_0+w]\subset[0,\tau_C)$, and $q_0\le\frac12\iff M_0/\theta\ge C_6\gamma$.
- $0.632\cdot27=17.06\ge16\pi/3=16.76$.

**Changed version-7 material.**
- Proposition 10.11 is correct, by the strong Markov property at $\tau_1^y$, Lemma 10.5 and the first bound of Lemma 10.4.
- Remark 10.12(b)–(d) is consistent with Theorems T and 10.21 and with Proposition 10.19, apart from the marker (R2).
- In §12.3, the history of Problem 12.4 is right: version 7 asked for the order of $\tau_C$ in the gap regime under Corollary Q, and whether (T)
  holds. Problem 12.4 is well posed, and the claim about Remark 10.18(a) is right; the last sentence is fixed by R3.
- The sign statement about non-radial kernels in §12.5 is correct.

**Restriction to $t\le\tau_C$ and uniformity in $\gamma$.** In the proof of Theorem T, the time $\tau_C$ enters only through Lemma 10.15 (the
bathtub bound, at times $\le\tau_C$).
Every application uses windows inside $[0,\tau_C)$: Theorem 10.21, Proposition 10.22, Corollary 10.25 and Theorem R. The constants
$\frac32$, $0.0396$, $25$, $C_5=14/c_3$, $C_6=32\pi/(3c_3)$, $C_7=510/c_3$ and $1152$ are absolute, $B_2(c)$ depends only on $c$, and
$\gamma$ enters only explicitly.

### 2. Theorem R, Corollary S, the source, F3

**Theorem R.**
- Lower bound: $\Lambda_A\le\max\{\gamma,8m+8\log2\}\le9Q_*$, and $16(\omega+4)\le128$, so $128\cdot9=1152$.
- Case 1 is Corollary Q(a).
- Case 2a: $\Lambda_*\ge m-\gamma/2\ge m/2\ge1$, then Theorem 10.21, giving $2L^2/m+\frac12$.
- Case 2b: $\log(\epsilon M_0)>m-\log(\gamma m)$, and with the bound $a\ge\log(\epsilon M_0)-2\log\gamma-C_1$ from the proof of Corollary Q(a),
  $a>m/2$, because $y/2-\log y$ increases on $[2,\infty)$. Theorem P then gives $L^2/(2m)+2$.
- $B_2(c)\ge\gamma_0\ge1000$, so Theorems T and 10.21 apply. The blind's version (Remark 10.26) agrees up to constants.

**Corollary S.**
- (1.6) holds with $B$: $\epsilon M_0/\gamma=B$, $\gamma=B$ and $M_0/\theta=B^2e^N$. Also $\chi\gamma/\epsilon=B^2e^N\ge1$ and $L=e^{N/2}\ge8$
  for $N\ge5$.
- $\epsilon M_0L^2=M_0/\theta=B^2e^N$, so $m=N+2\log B$, and $Q_*=m$ for $N\ge B$.
- $\Lambda_*=N+\log(B/C_5)$, and $L^2=e^N\ge B\Lambda_*$ for large $N$. Both displayed bounds and the limit (using $2\log B\le B$) are right.
- Line 414 is right: $\tau_C\asymp L^2/\log L^2$; $\max\{\gamma,\log(\epsilon M_0)\}=B$; (1.7) is $\tau_C\lesssim L^2/B+\log B$, which the true value
  undercuts by the factor about $B/N$.
- The general statement (†) is right: $m=\log(\epsilon M_0)+\min\{\log L^2,\log(1/(\epsilon\theta))\}$.

**The source.** All quotations are verbatim, from `data/src/P126/main.tex`:
- [KNRY, p. 5]: Theorem 1.1 with (1.6) and (1.7), the notation sentence, and the belief "possibly up to a logarithmic in $\gamma$ correction …".
- [KNRY, Section 9]: "through a narrow sector", "even in the radial case", "the reaction after the transport stage incurs the same penalty …", "$\rho_1$
  is smaller than $M_0$ by a factor that is exponential in $\gamma$ …", "not straightforward to control".

The section numbers are right: §2.1 ("Estimates in the purely diffusive case") is the comparison for $\tau_D$, §2.2 the heuristic $\tau_C\sim L^2/\gamma+1/(M_0\epsilon)$, stated there for
the risky regime, so "the upper half of the heuristic" at line 2486 is fair. §7 has Theorem 7.3, and §9 is the Discussion.

**F3** ("example (a) refutes the sharpness belief; example (b) refutes only the 'exactly when' reading") is applied correctly in all three places:
- Line 414 attributes the failure of the belief to Corollary S, and says that Remark 10.24 is "consistent with" the quoted statements of [KNRY] and
  shows only that the improvement "does not require $\gamma\gg\log(\epsilon M_0)$".
- Remark 10.24(c) says the same, and attributes the "exactly when" reading to version 7 of this paper.
- §12.3 attributes the failure to Corollary S.

### 3. Markers and the verification record

- **Changes from v7 to v8.** † was removed from Proposition 10.11 and from Remark 10.12. The new statements that carry † are Lemma 10.17,
  Remark 10.18(a) and (c), Example 10.20, Proposition 10.22, the general statement, Lemma 10.23, Remark 10.24 and Corollary 10.25. Each matches
  the record: these are the new statements that only the audit of the eighth pass checked.
- **Counts.** In `main.tex` there are 44 occurrences of `\onepass`, 13 of `\newinpaper` and 23 of `\numerical`, each counting the definition. They
  match STATUS. The introduction carries no markers, as in earlier versions.
- **Proposition 10.11.** Removing † is justified. The audits of the seventh and eighth passes checked it. The blind reconstruction of the eighth pass
  proved its statement with $\pi\theta/2$ in place of $2\pi\theta$ (its Lemma H), from its own proof of the first bound of Lemma 10.4 (its Lemma G),
  without using any † statement (`blind_reconstruction_H.md` lines 10–13). The paper's own proof is correct as stated.
- **Unmarked results.** Leaving Lemmas 10.13–10.16, Proposition 10.19 and Theorem 10.21 unmarked is supported: the blind reconstruction proved
  Lemmas 10.14 and 10.16, Lemma 10.15 with another constant, Proposition 10.19, and the first assertion of Theorem 10.21. Lemma 10.13 collects
  facts that both checks used: the audit checked the write-up's Lemma 2.1, and the blind proved (P1)–(P5), which cover parts (i)–(iv), the bathtub
  bound included (`blind_reconstruction_H.md` lines 101–126).
- **Dependencies stated in §1.11.** The statements that the proof of Theorem T(a) uses no † statement, and that the proof of Theorem T(b) uses only
  Lemma 10.17, are correct. So is the statement that Theorem R uses only Theorems 10.21, O and P, Corollary Q(a) and a bound from the proof of
  Corollary Q(a).
- **§1.11, "Results added in version 8".** The account of the eighth pass (what each check saw, proved and changed) agrees with the four records and
  with `AUDIT.md`. Nothing is claimed beyond the records, except the attribution fixed in R5 and the marker fixed in R2.

### 4. Formalities

- **Author.** Line 44 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and pdfauthor at line 6 has the same value; `pdfinfo` of the rebuilt
  PDF shows it. pdfcreator and pdfproducer are empty.
- **Acknowledgments.** The section is unnumbered (lines 2632–2635), and the prescribed sentence appears exactly once (line 2635).
- **Names.** I scanned `main.tex`, the `pdftotext` output, `code/README.txt` and the `gap_regime*` scripts for names of companies, labs and products,
  for e-mail addresses, URLs and affiliations. The only hit is that sentence; for STATUS.md line 596 see O2. The 2026 study on flux-limited
  chemotaxis is cited neutrally.
- **[Fr].** The entry (lines 2663–2664) reads "A. Friedman, *Partial Differential Equations of Parabolic Type*, Englewood Cliffs, 1964". It is cited
  once, at line 2226, as [Fr, Ch. 1], for the Cauchy problem with bounded, uniformly Hölder coefficients, which is the content of that chapter.
- **Clean rebuild** in `/tmp/a1v8_build_000946/`:
  - four pdflatex passes, exit 0, 0 errors, 0 warnings (the only grep hit for "warning" is the description line of the infwarerr package);
  - 0 undefined references, 0 overfull and 0 underfull boxes, no "??" in the text;
  - 72 pages and the same size (1083069 bytes); 76 bytes differ from the stored PDF, all in CreationDate, ModDate and ID;
  - `pdftotext` output identical to that of the stored PDF.

### 5. Numerics

**Reruns** (`/tmp/audit1_v8_repro_20261210_235626/`, single-threaded):

| output | time | result |
|---|---|---|
| `gap_regime/out_C.txt` | 2.2 s | identical |
| `gap_regime/out_D.txt` | 2.6 s | identical |
| `gap_regime_blind/coupled_pde.out` | 5.6 s | identical except the wall-clock stamp on line 30 ("run 2.6s" against "run 2.7s") |
| `gap_regime_blind/static_R5.out` | 1.9 s | identical |
| `gap_regime_indep/out_coupled_a.txt` | 8.7 s | identical |
| `gap_regime_indep/out_coupled_b.txt` | 15.0 s | identical |
| `gap_regime_indep/out_mc_dt.txt` | 81.4 s | identical |
| `gap_regime_indep/out_mc_01.txt` | 237.1 s | identical |
| `gap_regime_indep/out_mc_23.txt` | 248.5 s | identical |

README line 369 already notes that the stamps of `coupled_pde.out` vary.

**Quoted numbers.** Every number of item (i), and the numbers of §12.3, matches the outputs.

The audit's coupled scheme:
- The $\eta$ cutoff is on $[1,1.2]$, and the six cases are A, B, C, D, E and F with the stated $\gamma$, $L$ and $(\epsilon,M_0)$.
- In E and F, $M_0=1.2<\pi/2$, and $\tau_C$ is "not reached by T=80".
- The minimum ratio for T(a) with $w=\gamma/4$ is $23.2$ for $\gamma=100$ (case B; case C gives 26.3) and $43.8$ for $\gamma=400$ (case D).
- The minimum ratio for T(b) is $9.26\cdot10^3$ (case A), so "at least $9.2\cdot10^3$" holds.
- The mass-balance errors are between $1.8\cdot10^{-14}$ and $1.3\cdot10^{-12}$.
- Only the description of the initial datum for $L=16$ is wrong (R4).

The blind's coupled scheme:
- $L=8$, and $\rho_1\propto\sin^2(\pi(r-L/2)/(L/2))=\sin^2(2\pi r/L)$ on $(4,8)$; the grid extends to $2L$.
- The parameter triples are $(200,10^{-4},200)$, $(200,10^{-3},20)$ and $(1000,10^{-4},300)$.
- The minima are $52.657$, $53.684$, $96.421$ ($w=\gamma/4$) and $56.445$, $56.467$, $114.911$ ($w=1$).
- I recomputed the values of Theorem T(b): $0.0396/(1+\log5000)=0.00416$ and $0.0396/(1+\log25000)=0.00356$.

Monte Carlo (audit):
- $\gamma=100$, $w=25$, 4000 paths, $dt=5\cdot10^{-4}$.
- The virial identity holds within at most $0.454\%$, and the mean of (40) within $2.06\%$ of its right side ($2.10\%$ of its left side), so
  "within 2.1%" holds.
- The residuals decrease as $dt$ is halved: 7.545, 4.155, 2.436 and 1.584, 1.097, 0.892.
- $\max\E|X|^2=0.3740$, and $\E J/(\theta w/\gamma)$ lies between $20.008$ and $45.712$.

Static computations:
- Unit-window minima $23.2$, $43.0$, $78.8$; the proof's values $0.0045$, $0.0039$, $0.0034$ recomputed.
- Thinned cores: $20.08$, $36.87$, $50.62$, $62.45$, $73.41$.
- The blind's search: $19.977$, $36.63$, $43.71$; Proposition 10.19 gives $3.98$.
- The claimed growth like a multiple of $\log\gamma$ is visible: $20.08/\log10^2=4.4$, then $5.3$, $5.5$, $5.4$, $5.3$.

**The restriction $t+w\le\tau_C$.** Both coupled scripts take windows with $t+w\le\tau_C$ only.

### 6. Test build of the fixes

I applied R2–R5 to a copy of `main.tex` in `/tmp/a1v8_patched_final_002548/` and ran four pdflatex passes. The result has 0 errors, 0 warnings,
0 undefined references and no overfull or underfull boxes, and it has 72 pages. Every `\newlabel` (number and page) is unchanged against the clean
rebuild.

## Confirmation of revision 1

Checked: commit `c0a8f882` against the pre-revision commit `a84ec174`. Files: `main.tex` md5 `239b323f232df24a9c1f9731da34ee0a`, `main.pdf` md5
`bbc564f5be6d03b4d01cdab1f5c12837` (72 pages), `STATUS.md` md5 `e0914d0894a1d464e02f9b7784fc473d`, `targets/chemotaxis-bound/AUDIT.md` md5
`3233d0ff709c08c935541ae815804def`. Comparisons: `git diff a84ec174 c0a8f882` for these files, word by word for `main.tex`; and the revised `main.tex`
against my test patch `/tmp/a1v8_patched_final_002548/main.tex` (md5 `0ea16c05b51d32273a57135bee903059`, which is v8 with R2–R5 applied). No new
scripts. The other auditor's report was not opened, and no git write command was run.

**Verdict: PASS.** No fix remains.

### (a) My fixes

- **R1.** The three output files are tracked at `c0a8f882` with the md5s of my table: `code/gap_regime_blind/coupled_pde.out`
  `5967e1e657ef105ff87749a461959b50`, `code/gap_regime_blind/static_R5.out` `10cdeb90ca09a44cbaf04359f385aabb` and
  `code/log_factor_blind/check_R5_R6.out` `4335fa2156cee72f649d54c376480881`.
- **R2–R5.** Each new text occurs exactly once, verbatim: R5 at line 467, R2 at line 2166, R4 at line 2544 and R3 at line 2590. None of the replaced
  texts remains. Apart from the eight changes of the other auditor listed under (b), the revised `main.tex` is identical to my test patch.
- **O1** is applied verbatim at both places (STATUS.md lines 112 and 216). **O3** is noted in `targets/chemotaxis-bound/AUDIT.md` (line 325). The
  note adds that the quoted minima come from the runs with $L=8$. This is correct: the minima $9.26\cdot10^3$, $23.2$ and $43.8$ of item (i) are
  attained in cases A, B and D, all with $L=8$, and the only run with $L=16$ (case C) gives $9.52\cdot10^3$ and $26.3$. I accept that O2, which was
  optional, is not adopted.

### (b) The other eight changes

- **§1.10 (line 448).** The static bound for the Gibbs measure (Proposition 10.19, §10.9) is now listed as proved in Section 10, and no longer as a
  step of the proofs of Theorems R and T and Corollary S. This is correct. Proposition 10.19 is cited in none of those proofs; it is cited only in the
  introduction, in Remark 10.12, in the remark and the example after it, and in §11. The sentence is grammatical.
- **Remark 10.12(b) (line 2166).** The conditions $a_T\ge1$ and $L^2\ge32a_T^2$ are those of the seventh write-up (`constructor_G.md` line 358), and
  its proof uses them: $L^2\ge32a^2$ gives $w=L^2/(16a^2)\ge2$, $a\ge1$ gives $1-1/(4a)\ge\frac34$, and the two together give $s-w\ge1$. The condition
  $\gamma\ge\gamma_0$ is a hypothesis of Theorem P, under which (T) is posed, and it implies the condition $\gamma\ge1000$ of Proposition 10.11. The
  sentence keeps the † restored by R2.
- **Proof of Corollary S (line 2438).** The condition $N_0(B)\ge B$ is needed. The stated lower bound $e^N/(1152(N+2\log B))$ is the bound of
  Theorem R with $Q_*=m$, and the proof has $Q_*=m$ only for $N\ge B$.
- **§12.3 (line 2592).** Since $Q_*\ge\gamma$, the condition $L^2<\gamma$ implies $L^2<1152Q_*$. So the order of $\tau_C$ for $L^2<\gamma$ is indeed
  part of the question stated in the preceding paragraph.
- **[AKY]: three citations (line 451 twice, line 2486) and the new bibitem (lines 2639–2640).** Only `~\cite{AKY}` was added at the three places. I
  checked the bibliographic data online:
  - the arXiv abstract page and the arXiv API give arXiv:2508.13704 (v1 of 19 August 2025, math.AP), "Reaction enhancement by flux-limited
    chemotaxis", by Jing An, Alexander Kiselev and Yao Yao;
  - the metadata record of DOI 10.1007/s00285-026-02383-5 gives Journal of Mathematical Biology, volume 92, issue 4, article number 57, published
    online on 28 March 2026 (print issue April 2026), with the same title and authors.

  Every field of the bibitem agrees. The descriptions of the study at the three places (a model with bounded drift, and a regime of risky reaction
  treated by a lower bound for the density of $\rho_1$ that needs bounded drift) agree with its abstract and with the records of the sixth and eighth
  passes (`audit_hostile_F.md` lines 256–257, `audit_hostile_H.md` lines 351 and 373). The entry is first in alphabetical order, the widest label
  (BKRS) is unchanged, and "mentioned in Section 1.11" at line 2486 refers to the subsection that contains line 451.

Also checked:
- The account of the twelve changes in the new top section of STATUS.md agrees with the diff.
- Lines 1–60 (preamble, pdfauthor and author line) and the Acknowledgments block (lines 2630–2636) are byte-identical to v8, and the prescribed
  acknowledgment sentence appears exactly once.
- A scan of `main.tex` and of the `pdftotext` output finds no other names of companies, labs or products, and no e-mail addresses or URLs.
- Markers: 45 `\onepass` (44 in v8, plus the one restored by R2), 13 `\newinpaper` and 23 `\numerical`.

### (c) Clean build

Fresh directory `/tmp/a1v8_conf_build_004349/`, holding a copy of `main.tex` only:
- four pdflatex passes, each with exit code 0;
- final log: 0 errors, 0 warnings (the only match for "warning" is the description line of the infwarerr package), 0 undefined references, and 0
  overfull and 0 underfull boxes; no "??" in the `pdftotext` output;
- 72 pages and the size of the stored PDF (1084821 bytes); `pdftotext` output identical to that of the stored PDF; the 72 differing bytes all lie in
  CreationDate, ModDate and ID; `pdfinfo` shows the author "Curated by Paata Ivanisvili";
- every `\newlabel` (215 in all, number and page) is unchanged against the v8 build in `/tmp/a1v8_build_000946/`, and the only new entry of the aux
  file is `\bibcite{AKY}`.
