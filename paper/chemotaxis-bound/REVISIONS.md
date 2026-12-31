# Revisions of `main.tex` in response to `AUDIT_paper_1.md` and `AUDIT_paper_2.md`

- **Audited version:** `main.tex` md5 `745c492f21c73de21702bb0ce6d098b6` (642 lines); `main.pdf` md5 `6a3718723eca16ddf15e4d6dcc964b38` (13 pages).
- **Revised version:** `main.tex` md5 `cd217b8db8b79aa53f00f86ea55e2697` (644 lines); `main.pdf` md5 `7505656d996292069a568f12efd28ece`; **13 pages**.
- **Line numbers** below refer to the revised `main.tex`. Every changed passage sits on one source line (paragraph).
- **Scope.** No theorem, lemma, proposition, corollary, remark or proof was changed. Changes are confined to:
  - the abstract;
  - the description of the quotations;
  - the position of one citation;
  - one sentence of the introduction;
  - Section 8 (numerics);
  - Section 9 (heuristics and open problems).
- **Overlapping requests** (Table 2 window, peak time in item (d), "up to the factor log γ", abstract hypothesis of Theorem D(i)) received one fix each.
- **Re-runs.** Every number that was added or changed was re-computed with the scripts in `code/` (commands in `code/README.txt`). The numerics remain labelled as evidence.

## Audit 1 (required minor revisions)

### 1.1 Table 2 caption and item (f)
> "The quantity computed is not \(\sup_{t\ge T/2}\). The plateau script stops at \(t=T+10s_T\). … Either state the window in the caption, or re-run and change the entry to 0.6295 (0.427). In (f), replace "stays at the equilibrium level, 0.614–0.630, as Proposition C predicts" with "does not exceed the equilibrium level … consistent with Proposition C"."

**Caption, l. 545.** It now reads "\(\sup\{\rho(x,t):\ |x|<r_1-\delta,\ T/2\le t\le T+10s_T\}\), with its ratio to the global peak (the same supremum over all \(x\)) in brackets". The window is stated, and the table entries are unchanged.

**Item (f), l. 565.** The sentence now reads "the supremum at depth \(\delta=0.3\) does not exceed the equilibrium level \(\max e^H/\|e^H\|_1\), which is 0.6145 for \(\gamma=10^4\) and 0.6295 for \(\gamma=10^5\); this is consistent with the \(\gamma\)-free bound of Proposition C". A new sentence follows: "At \((\gamma,T)=(10^5,1)\) it is still below that level at the end of the window of Table 2: over \(T/2\le t\le T+30s_T\) and \(T/2\le t\le T+100s_T\) it is 0.6294 and 0.6295". The sentences on the open disk and on the layer width are kept.

**Re-run** (`code/solver_II/out_table2_II.txt`, `out_table2_windows_II.txt`).
- Every entry of Table 2 is reproduced exactly.
- The δ = 0.3 suprema over the table window are 0.614408 (10⁴, 1), 0.614378 (10⁵, 1) and 0.629520 (10⁵, 4), all at most the exact equilibrium values 0.614507 and 0.629529.
- At (10⁵, 1) the supremum is 0.629447 over T + 30 s_T and 0.629530 over T + 100 s_T, confirming the auditor's 0.6294 and 0.6295.
- Over the long windows the suprema level off at the discrete equilibrium of the scheme: 0.6145105 and 0.6295303 (`out_discrete_equilibrium_II.txt`). These exceed the exact values by 3.6·10⁻⁶ and 1.2·10⁻⁶, which is quadrature error, so the values "do not exceed" equilibrium to the digits shown.

### 1.2 Item (d), peak time
> "The paper says "In all runs … at a time \(t\approx T+(0.25\text{–}1)s_T\)". This fails for ring data at γ = 10³ … i.e. \(T+1.6\,s_T\). Amend to "(0.25–1.6)\(s_T\)", or exclude that run …"

**l. 563.** Item (d) now reads "In all runs with \(\gamma\ge10^3\) the peak is at the rim, at radius \(r\in[0.707,0.712]\), at a time \(t=T+\tau s_T\) with \(\tau\in[0.2,0.4]\) for point data and \(\tau\in[0.8,2]\) for ring data; the largest values, \(\tau\approx1.6\) and \(\tau\approx2.0\), occur for ring data at \(\gamma=10^3\) and at \((\gamma,T)=(10^5,16)\)." The γ = 400 sentence is unchanged.

This is a joint fix with audit 2, item 3. The range covers every run, including the T-dependence runs:
- **Ring data:** τ = 1.61 (10³), 1.17 (3·10³), 1.00 (10⁴), 0.88 (10⁵), 0.82 (10⁶), 1.01 and 1.97 (10⁵ with T = 4, 16), and 0.87 and 1.06 (10⁶ with T = 4, 16).
- **Point data:** τ from 0.22 to 0.36.

For the radius and the γ ≥ 10³ restriction, see §3 below.

### 1.3 "A heuristic model reproduces the numbers in Table 1" overstates
> "Say instead that the model captures the trends, with these numbers. Under Conjecture 9.1, add that its sharp constants come from the model only. The ratio of point peak to \(\gamma^{1/2}\log\gamma/(16\pi^{3/2})\) falls from 1.13 (10³) to 0.905 (10⁶) and is still decreasing."

**l. 572.** "reproduces the numbers" is now "captures the trends".

**l. 577, new final sentence.** "The model does not reproduce the values in Table 1: at \(T=1\) the computed ring peaks exceed \(c_\rad\gamma^{1/4}\) by the factors 1.36, 1.15, 1.07 and 1.04 for \(\gamma=10^3,10^4,10^5,10^6\), and the maximum of the second expression, evaluated at the values of \(\gamma\) in the table, exceeds the computed point peaks by 11–13%."

**l. 587, new opening after Conjecture 9.1.** "The constants \(1/(16\pi^{3/2})\) and \(c_\rad\) in Conjecture 9.1 come from the model alone. The computed point peaks divided by \(\gamma^{1/2}\log\gamma/(16\pi^{3/2})\) decrease from 1.13 at \(\gamma=10^3\) to 0.905 at \(\gamma=10^6\) and are still decreasing, and the computed ring peaks divided by \(\gamma^{1/4}\) decrease towards \(c_\rad\) (item (b) of Section 8)."

**Re-run** (`code/model/out_model_check.txt`).
- Ring computed/model: 1.3589, 1.1468, 1.0748, 1.0403. The auditor wrote 1.08 for 10⁵; 1.0748 rounds to 1.07.
- Point model/computed: 1.114 to 1.128.
- Point/asymptotic: 1.1298 down to 0.9048, decreasing monotonically.

### 1.4 Introduction, l. 193
> "Use the abstract's correct wording: \(\gamma^{1/4}\) (radial), and \(\gamma^{1/2}\) up to a slowly varying factor, conjecturally \(\log\gamma\) (general)."

**l. 193.** "the true orders are \(\gamma^{1/2}\log\gamma\) and \(\gamma^{1/4}\)" is now "the true orders are \(\gamma^{1/4}\) for radial data and \(\gamma^{1/2}\), up to a slowly varying factor (conjecturally \(\log\gamma\)), for general data".

### 1.5 "the factor log γ" (l. 585 old)
> "Change to "… up to constants and, for general data, up to the factor \(\log\gamma\)"."

**l. 587.** Changed as requested. This is a joint fix with audit 2, item 4.

### 1.6 Abstract omits the hypothesis of Theorem D(i)
> "Add e.g. "when \(\epsilon M_0L^2\le e^{\gamma/8}\)". This suffices, since \(4\pi(\omega+4)\gamma\ge20\pi>1\)."

**l. 43.** It now reads "… the lower bound \(\tau_C\gtrsim L^2/\gamma\) for the chemotactic half-time when \(\epsilon M_0L^2<20\pi\gamma e^{\gamma/8}\) (in their notation), which matches their upper bound …".

This is a joint fix with audit 2, item 1, which asked for "when \(\epsilon M_0L^2\lesssim\gamma e^{\gamma/8}\)". The condition chosen is the one used in Corollary E. It implies the hypothesis of Theorem D(i) because \(\omega\ge1\), so \(20\pi\gamma\le4\pi(\omega+4)\gamma\). It is weaker than audit 1's \(\epsilon M_0L^2\le e^{\gamma/8}\), and it is explicit where audit 2 wrote \(\lesssim\).

### 1.7 "Verbatim" and punctuation (l. 59)
> "Either restore the source punctuation (with [sic] if desired) or write "verbatim up to punctuation at the end of displayed formulas"."

**l. 59.** It now reads "Quotations from [KNRY] below are verbatim from its arXiv version (arXiv:2004.06441v1), up to punctuation at the end of displayed formulas; …". The displays (4.11), (5.1) and (5.2) are unchanged.

### 1.8 "is not bounded" claimed from a finite range (l. 600 old)
> "Write "appears not to be bounded"; compare the correctly qualified "in the tested range" in Remark 5.2."

**l. 602.** It now reads "the quantity \(I_1\) itself appears not to be bounded by a \(\gamma\)-free multiple of \(e^{-H(0)}\|f_0e^H\|_1^2\) (in the tested range its maximum grows at least like \(\gamma^{1/2}\))". The basis is item (g): \(e^{H(0)}\max_tI_1/\gamma^{1/2}\) = 0.0015 → 0.0074 (ring) and 0.012 → 0.024 (point). These values were re-run (`code/solver_I/out_extras_I.txt`, identical to the original output).

### Audit 1, optional items
- **(o1)** "with this support" in Theorem A(ii). *Not applied.* The theorem statement is kept identical to the verified record, and the annulus is already named in the same sentence.
- **(o2)** 36 instead of 40 in Proposition C (also optional in audit 2). *Not applied.* 40 is correct, and the instructions forbid changing verified statements beyond what is required.
- **(o3)** Provenance of the ring (II) entries. *Addressed by the new `code/` folder.* `code/solver_II/out_table1_ring_II.txt` gives 0.58930 (default far-field mesh 0.02), 0.88428, 1.47378 and 2.53568 (Table 1: 0.5893, 0.8843, 1.4738, 2.5357), matching Table 1.
- **(o4)** Item (e). No change was requested. The re-run gives 0.1202, 0.1524, 0.1903 against the model's 0.1351, 0.1628, 0.1910.

## Audit 2 (required minor revisions)

### 2.1 The abstract overstates Theorem D
> "Add the qualifier, e.g. "when εM₀L² ≲ γe^{γ/8}"."

**l. 43.** See 1.6. The joint fix is "when \(\epsilon M_0L^2<20\pi\gamma e^{\gamma/8}\)".

### 2.2 The caption of Table 2 states the wrong time range
> "Fix: state the window in the caption, or recompute over t ≥ T/2."

**l. 545 and l. 565.** See 1.1. The caption states the window \(T/2\le t\le T+10s_T\), and item (f) gives the longer-window values. The auditor's own solver reports 0.6152 at (10⁵, 1). Ours reproduces the printed 0.6145, as 0.614378, with the scripts of `code/solver_II/`.

### 2.3 Section 8, item (d), overstates the peak time
> "Widen the range to about (0.25–2)s_T or qualify the claim. The radius claim r ∈ [0.707, 0.711] is confirmed."

**l. 563.** See 1.2: τ ∈ [0.2, 0.4] for point data and τ ∈ [0.8, 2] for ring data, with the extremes named. The lower end is 0.2 rather than 0.25 because three point-data runs have τ = 0.24 (10⁶), 0.23 and 0.22 (10⁵ with T = 4, 16).

### 2.4 Ambiguous sentence after Conjecture 9.1
> "Write "… up to constants and, for general data, up to the factor log γ"."

**l. 587.** See 1.5.

### 2.5 Notation clash for y₀
> "Rename one of them, e.g. use ℓ²/2 in Section 8."

**l. 522.** It now reads "its hitting time of 0, started from \(\ell^2/2\), has the law of \(\ell^2/(4\Gamma)\)", where previously it was "from \(y_0\) has the law of \(y_0/(2\Gamma)\)". The \(y_0\) of Section 5 is untouched.

### 2.6 Misplaced citation of KNRY (5.4)
> "Move the citation to follow Z(t)."

**l. 121.** It now reads "There one controls \(Z(t):=\int(f-\bar f)^2e^H\,dx\) [KNRY, (5.4)], where \(\bar f:=\dots\), until it reaches …".

### 2.7 The far-field mesh of solver (II) needs clarifying
> "So width γ^{-1/2} gives a peak 0.36% low and 2γ^{-1/2} gives one 1.35% low. … The paper's (II) values agree with converged values to about 0.03%, so the description is presumably incomplete … Specify it for reproducibility."

The task asked to state the mesh actually used, or the accuracy that the stated mesh gives. **l. 522** now does both. The solver (II) sentence was replaced by a description taken from the scripts (`code/solver_II/radial_fp.py`: `build_faces`, `operator`, `simulate`; `point_fp.py`; and the drivers):
- the disk \(|x|\le\ell+10+4\sqrt T\) with a no-flux boundary;
- the mesh: width \(0.05\gamma^{-1/2}\) at the rim, growth factor 1.03 per cell, caps 0.004 / 0.002 / 0.005 / \(h_{\rm far}\) on \(r<r_1\) / \(r_1\le r<1\) / \(1\le r<3\) / \(r\ge3\);
- the fluxes, which resolve the auditor's puzzle. The old text said "the same type of fluxes", which was inaccurate: solver (II) uses central fluxes where \(r>3/2\) and the cell Péclet number is at most 1.8, and exponentially fitted fluxes elsewhere. This avoids the numerical diffusion the auditor identified. With exponentially fitted fluxes everywhere, our mesh study reproduces the auditor's numbers: 0.88113 and 0.87238, i.e. 0.35% and 1.3% too low, against the auditor's 0.88112 and 0.87236;
- the time steps actually used: \(0.01s_T\) for ring data at \(\gamma\le10^5\), and \(0.02s_T\) for \(\gamma=10^6\), point data and Table 2;
- the far-field widths actually used: 0.02 at 10³; \(\gamma^{-1/2}\) at 10⁴, 10⁵, for point data and for Table 2; \(2\gamma^{-1/2}\) at 10⁶;
- the modes: \(\lceil7V^{-1/2}\rceil\), or \(\lceil6V^{-1/2}\rceil\) at \(3\cdot10^4\);
- the accuracy, from `code/solver_II/out_mesh_study_II.txt` and `out_mesh_study_1e6_II.txt`:
  - for \(\gamma\le10^5\), refining \(h_{\rm far}\) or halving the step changes the ring values by at most 0.02%. The largest changes are +0.011% and −0.014%, both at 10⁵;
  - \(h_{\rm far}=2\gamma^{-1/2}\) would lower them by 0.15% (10⁴) and 0.21% (10⁵);
  - at \(\gamma=10^6\), halving \(h_{\rm far}\) raises the value by 0.24% (2.54175) and halving the step lowers it by 0.16% (2.53157), against 2.53568; the two errors nearly cancel, consistent with the 0.03% agreement with solver (I);
- the peak windows of solver (II): \(T/2\le t\le T+30s_T\) for ring data and \(T/2\le t\le T+10s_T\) for point data.

### Audit 2, optional items
- **Lemma 3.1 is an equality.** *Not applied.* The inequality is all the proof needs, and the statement is verified.
- **36 instead of 40.** *Not applied*; see (o2).
- **Item (e) 0.8442 against Table 2's 0.8449.** No change; the auditor calls the spread immaterial. 0.8442 is solver (I) (re-run: 0.84421) and 0.8449 is solver (II) at the coarser step (re-run: 0.844850). The 0.08% difference is within item (a).
- **Precise RY statement numbers; the 1967 correction to [Mo].** *Not applied.* Both are optional, [Mo] appears only as a comparison, and adding bibliography items or statement numbers that were not verified in this round is avoided.

## 3. Further accuracy fixes inside the revised passages

These came out of the re-runs. Each sits in a passage that the audits asked to revise.
- **Item (d), "In all runs with \(\gamma\ge10^3\)" (l. 563).** The γ = 400 ring peak is at r = 0.7059 (both solvers, `out_table1_I.txt`, `out_full_solver_I.txt`), outside the stated radius range, and there is no burst there (the next sentence of item (d)).
- **Item (d), radius range [0.707, 0.711] → [0.707, 0.712] (l. 563).** Point data at γ = 10³ peak at r = 0.7111 (solver I) and 0.7112 (solver II). All ring peaks lie at r ≥ 0.70703.
- **Solver (II), mass conserved to 10⁻¹² → 10⁻¹¹ (l. 522).** The reported ring runs give |mass − 1| = 1.1·10⁻¹², 5.9·10⁻¹², 6.7·10⁻¹² and 5.5·10⁻¹² (γ = 10⁶) (`out_table1_ring_II.txt`).
- **Solver (II), "modes up to order about \(7V^{-1/2}\)" → "\(\lceil7V^{-1/2}\rceil\) (\(\lceil6V^{-1/2}\rceil\) for \(\gamma=3\cdot10^4\))" (l. 522).** The 3·10⁴ point run used Kfac = 6 (`run_table1_point_II.py`). The re-run gives 19.1415, matching Table 1's 19.14 and solver (I)'s 19.14207.
- **Solver (II) peak windows (l. 522).** These differ from the solver (I) window of the "Data and reported quantity" paragraph, so they are now stated.

## 4. Code paragraph and code folder

**l. 524, new paragraph.** "*Code.* The scripts of both solvers, the commands that produce every number reported in this section and in Section 9, and their outputs are in the directory `paper/chemotaxis-bound/code/` that accompanies the source of this paper; its file `README.txt` lists the commands and the output file containing each number."

**`code/` contents.**
- `solver_I/`: `inner_solver.py`, `extras.py` and `full_solver.py`, byte-identical to `targets/chemotaxis-bound/code_A/`. Drivers `run_table1_I.py` and `run_refinement_I.py`.
- `solver_II/`: `radial_fp.py`, `point_fp.py` and `inside_rim.py`, byte-identical to the auditor's independent solver. Seven `run_*_II.py` drivers.
- `model/model_check.py`.
- Outputs `out_*.txt` from the exact commands in `README.txt`.
- `README.txt`: requirements, provenance, run times, and a map from each number in the paper to its output file.

Every file is under 1 MB, and there are no `*.log`, `*.out` or `__pycache__` files.

**Re-run summary.**
- All entries of Table 1 and Table 2 and all numbers in items (b)–(g) are reproduced to the printed digits.
- The new solver (I) refinement driver supports "stable to four digits under grid and time-step refinement". Its largest relative change is 1.7·10⁻⁴ (`out_refinement_I.txt`).

## 5. Compilation

- **Build.** `pdflatex` was run three times on a copy in `/tmp`, then the PDF was copied back. Exit status 0.
- **Log.** No errors, no LaTeX warnings, no undefined or multiply defined references or citations, and no overfull or underfull boxes.
- **Output.** 13 pages, letter size. Author "Paata Ivanisvili"; Creator and Producer empty.
- **Rendering.** `pdftotext` shows every changed passage correctly: the abstract, l. 59, l. 121, l. 193, the solver (II) and Code paragraphs, the Table 2 caption, items (d) and (f), §9.1, the paragraph after Conjecture 9.1, and §9.3.
- **Writing rules.** No company, product or software names were added to the paper; the acknowledgment line is unchanged.

## After both re-reviews (both PASS)
- Optional nit of audit 1's re-review applied (§8, Solvers): "the two errors nearly cancel" → "the two errors partly cancel". No other change.
  Other optional nits (audit 2: the (10⁵,1), δ = 0.3 entry 0.6145 vs 0.6144 over the exact window, below the table's accuracy; "(solver (I))"
  in the peak-window sentence; README links to targets/ files) left as they are. Recompiled.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 2, revision 1 (2026-12-09 04:50 PT, coordinator)
Merged the required fixes of `AUDIT_paper_1_v2.md` (R1–R6) and `AUDIT_paper_2_v2.md` (R1–R4), with their exact texts:
- Abstract: audit 2 R1 (covers audit 1 R1): uniformly in γ > 0 and t ≥ 1; the bound for γ ≥ 100; 'for large γ' for the attained order.
- Remark 7.4(b): audit 2 R2 (covers audit 1 R2): proofs of the large-u limit (spectral theorem and (D2)) and of the small-u lower bound
  (0.23 + o(1))(r_1√u)^{-1}; the sharp asymptotic labelled as standard and not used.
- (D2): audit 2 R3: cited as Fukushima, J. Math. Soc. Japan 66 (2014), Theorem 2.4; new bibliography entry [Fu].
- §1.8: audit 1 R3a, R3b (the proof details neither check saw are listed). The optional sentence 'They were checked by the two paper
  audits' was not added (audit 2 does not explicitly cover the a.e. form of eq:firstpassage and the scaling for a > 1).
- Lemma 7.8: audit 1 R4: 18.975.
- Section 10.2: audit 1 R5 (covers audit 2 R4): 0.19014, 0.19799, 0.19846, 0.19946, below 0.199471; `code/README.txt` updated.
- After Proposition 10.3: audit 1 R6: the μs → ∞ remark uses h = o(s), μh → ∞.
No other change. Clean build, 24 pp.

## Version 8, revision 2 (22 December 2026, 09:16 PT): wording on the word "sharp"; no theorem changed

Reason: the source believes that its bound (1.7) is "sharp", possibly up to a logarithmic correction in γ. The paper called this false without saying in which sense. It is false as a statement about all admissible data
(Corollary S), and true as a statement about the best bound in terms of L and γ alone (Corollary Q(d)). Four places of `main.tex` differ from revision 1.

1. Abstract.
   - Old: "along explicit families with $L^2$ and $1/(\epsilon\theta)$ super-polynomially large, $\tau_C\max\{\gamma,\log(\epsilon M_0)\}/L^2\to0$, and their bound $\tau_C\lesssim L^2/\gamma+\log\gamma$ is not sharp up to any factor that depends only on $\gamma$, contrary to their belief."
   - New: "along explicit families with $L^2$ and $1/(\epsilon\theta)$ super-polynomially large, $\tau_C\max\{\gamma,\log(\epsilon M_0)\}/L^2\to0$. So their bound $\tau_C\lesssim L^2/\gamma+\log\gamma$, which they believed to be sharp, possibly up to a logarithmic correction in $\gamma$, does not give the order of $\tau_C$ for all data, not even up to a factor that depends only on $\gamma$. As a bound in terms of $L$ and $\gamma$ alone it is best possible up to a constant factor for $L^2\ge\gamma\log\gamma$: for every large $\gamma$ and every such $L$ there are admissible data with $\tau_C>L^2/(128\gamma)$."
2. Section 1.8, paragraph after Corollary S.
   - Old: "So the formula fails there, and (1.7) is not sharp up to any factor that depends only on $\gamma$, contrary to the belief quoted in Section~\ref{sec:intro}."
   - New: "So the formula fails there, and for these data (1.7) is not sharp up to any factor that depends only on $\gamma$. This contradicts the belief quoted in Section~\ref{sec:intro} if that belief is understood as a statement about all admissible data. It does not contradict the weaker reading that (1.7) cannot be improved as a bound in terms of $L$ and $\gamma$ alone. That reading is correct up to a constant factor for $L^2\ge\gamma\log\gamma$: let $\theta=\chi=\gamma^{1/2}$, $\epsilon=1$ and $M_0=B\gamma$ with $B\ge\max\{B(1),B_1(1)\}$, where $B(1)$ is the constant of Theorem~1.1 for $c=1$; then for every large $\gamma$ and every $L$ with $L^2\ge\gamma$ the hypotheses of Corollary~\ref{cor:Q}(d) hold, since $M_0/\theta=B\gamma^{1/2}<\frac\pi4e^{\gamma/8}$, and so $\tau_C>L^2/(128\gamma)$."
3. Section 1.11, results added in version 8, (F3).
   - Old: "(F3) The failure of the belief quoted in Section~\ref{sec:intro} follows from Corollary~\ref{cor:S};"
   - New: "(F3) The failure of the belief quoted in Section~\ref{sec:intro}, understood as a statement about all admissible data, follows from Corollary~\ref{cor:S};"
4. Remark 10.24(c).
   - Old: "The failure of the belief that (1.7) is sharp up to a logarithmic correction in $\gamma$ is Corollary~\ref{cor:S}."
   - New: "The failure of the belief that (1.7) is sharp for all data up to a logarithmic correction in $\gamma$ is Corollary~\ref{cor:S}."

No theorem, proof or number changed. The new sentences were not read by the paper auditors. md5: `main.tex` 9aa8913fc4f62cbfeb6932487b727fc4, `main.pdf` d92abb39b05250f186afd60fecb1e3e2; 72 pages.

## Note on later results (31 December 2026, 08:07 PT)

1. Problem 12.5, added at the end: "(Added on 31 December 2026: yes, by a different argument; see the appendix of the problem sheet N179 of this project.)"

No theorem, proof or number changed. The new sentences were not read by the paper auditors. `main.tex` md5 `de8f8b6093bd0138ccda8c1bf5455a0c` (before: `73ba0e805b33969fbee3d9d04b6390c6`), `main.pdf` md5 `38c356cbf7ff6ff7016e95adbff0d827` (before: `fd7582116b8742d8e49fc7f82a394204`).
