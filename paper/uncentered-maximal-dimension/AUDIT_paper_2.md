# Paper audit 2: `paper/uncentered-maximal-dimension/` (N029), version 1

Independent auditor 2. No other auditor's report was read.

Audited files: `main.tex` md5 `e0cb2ad0c73ab104a38942ab3caf643a` and `main.pdf` md5 `48462aefbb859ede9cd0914e49c2e904` (source commit 5ee93ba5). Both checksums were verified at the start and again at the end. `main.tex` was not edited, and nothing was written to git. Scratch scripts and outputs are in `code_audit2/`.

## Verdict: PASS WITH FIXES

I found no mathematical error. I derived every proof and constant before reading the paper's argument and then checked it against the paper. Every number I recomputed agrees with the paper; the one exception is a 1.4% quadrature difference in an evidence-only table, covered by optional O1. The paper claims no more than it proves: the dimension question is explicitly left open, the conjecture for balls is labelled, and the open problems are accurate. The required fixes below are about wording, not mathematics:

- one quotation that is not verbatim (R1);
- one attribution that the checked source does not support (R2);
- one novelty claim contradicted by the paper's own §1.2 and by [IZ] (R3);
- an uncredited known observation (R4, R5);
- safe wording for two sources that could not be checked, Füredi–Loeb and the "§4" locator of Lerner 2010 (R6, R7);
- precision of the statement that only the level sets are needed (R8);
- four overstatements of numerical or heuristic evidence (R9–R12);
- an inaccurate description of which numerical checks are independent and which are exact (R13, R14).

All 18 old strings occur exactly once in `main.tex`, and none of the new strings occurs. A scratch copy with all fixes applied (`/tmp/audit2_fixtest`) builds cleanly: 12 pages, no warnings (`code_audit2/check_fixes_audit2.txt`).

## 1. Mathematics (focus 1)

| Item | How checked | Result |
|---|---|---|
| Theorem A: \(c_\cube(n+1,p)\le c_\cube(n,p)\le p/(p-1)\) | Own derivation of the slab argument with \(F_T=f\otimes\one_{[0,T]}\). Slab part \(\le T\|Mf\|_p^p\). Cap part \(O(1+\log T+T^{n+1-np})=o(T)\). Base case \(c(1,p)=p/(p-1)\) from Lerner plus [N24, Thm 1.2]. | Correct. Independent exact 1D computation of [N24]'s \(E_{m,K}\) (one-sided rising sun, exact level-set measures): e.g. \(m=4\), \(K=16\), \(p=2\) gives ratio \(2.3215\in[2.1353,2.7380]\), the [N24] bounds. All 12 cases lie inside the bounds and below \((p+1)/(p-1)\). |
| Level-set lemma: \(\|Mf\|_p^p\ge\frac p{(p-1)C}\|f\|_p^p\) | Layer cake and Tonelli, with \(Mf\ge f\) for \(f\in C_c^+\) | Correct |
| Indicator bound \(1+C^{-p}/(p-1)\) | \(\int_0^1pt^{p-1}\max(1,1/(Ct))\,dt\) by quadrature, 16 pairs \((p,C)\) | Agrees to \(10^{-11}\) |
| \(\rho(\one_{[0,1]})=(p+3)/(p+1)\) | Own computation of \(\|m_s\one\|_p^p\) for \(s\le1\) and \(s\ge1\), the derivative sign, and brute force | Correct (maximum at \(s=1\)). Gaussian \(1.6938\) and \(e^{-\lvert y\rvert}\) \(1.6427\) at \(p=2\) (paper: 1.69, 1.64). |
| \(2^{n/2-p}\) (radial, balls), \(2^{-p}\sqrt{(n+2)/2}\) (slabs) | Own derivations; slab fraction \(P(\lvert Z\rvert<\sqrt{2/(n+2)})\) with \(Z^2\sim\mathrm{Beta}(\frac12,\frac{n+1}2)\) | Correct. The minimum over \(n\le200\) is \(0.816497\), at \(n=1\), as the paper says. |
| Theorem D(c), Remark (exact slab formula) | Own lens-volume and slab-density code (incomplete beta), vectorized bisection over centre offset and radius | \(R_{1/2}\), \(R_{1/10}\) agree with Table 2 to all printed digits for \(n=1,5,20,80,320\). Slab ratios \(R_p/\sqrt{n+2}\) at \(n=10,100,800\) agree to \(\le0.3\%\). \(C(p)=2.2278,1.4065,0.8186\) exactly. Disc slab ratio \(R_2=2.983\) at \(n=2\). |
| \(\kappa_n(\lambda)\) and Theorem E(b) | Own maximization of \(h(v)=\frac12v^{n-2}(n-(n-2)(v-\lambda)^2)\) | The table values are exact to 4 digits. The bounds \(1+(n-2)\lambda\le\kappa_n\le e^{(n-2)(\lambda+\lambda^2)}\) (for \(\lambda\le\frac16\)) and \(0\le\kappa_n-1-(n-2)\lambda\le2n^2\lambda^2\) (for \(\lambda\le\frac1{2n}\)) hold on a grid with \(n=3..200\). The \(\lambda^2\) coefficient \(\frac{(n-2)(n^2-3n+1)}{2n}\) and the maximizer \(1+\frac{n-1}n\lambda\) check out. The regime \(p>n/(n-2)\) is exactly \(\min(1,\lvert x\rvert^{2-n})\in L^p\). |
| Theorem E(a), Remark (thresholds) | \(M_\lambda\ge(\frac{1+\lambda}2)^nM_1\) derived; threshold formulas evaluated | Correct, including the first-order forms (\(n=10\) agrees to \(10^{-10}\)). The last sentence needs a credit (R4). |
| Cross-polytope threshold 1.3107 | \(1/\min_\gamma E\lvert X-\gamma U\rvert\) with \(X\sim\mathrm{Exp}(1)\), \(U\sim U[0,1]\), in closed form | \(1.310700\). It is a heuristic and must be worded as one (R10). |

A minor exposition point in the proof of Theorem A is listed as O7.

## 2. The fractional tiling theorem (focus 2)

- **Definition.** \((\FPL_C)\) for a voxel set \(V\) asks, for every \(\eta>0\), for a fractional cover of \(V\) by closed cubes **not contained in \(\interior V\)** (they may leave \(V\)) with mass \(\le(C+\eta)|V|\). This is exactly what the proof uses. Exact boundary-touching tilings are a special case with \(\eta=0\), as the paper says.
- **Approximation.** The proof works with \(f\in C_c^+\) and levels \(t\) with \(|\partial U_t|=0\), where \(U_t=\{Mf>t\}\); this holds for all but countably many \(t\). It uses the dyadic outer approximations \(V_j\supset\overline{U_t}\).
  - I checked that \(\overline{U_t}\subset\interior V_j\), so every admissible cube meets \(\{Mf\le t\}\) and has average \(\le t\).
  - Then \(\int_{U_t}f\le t(C+\eta)|V_j|\to Ct|U_t|\).
  - The remaining levels follow from monotone limits \(s\downarrow t\), and general \(f\) follows by density.
  - All limit steps are correct.
- **Is \((\FPL_C)\) needed only for level sets?** It is needed only for the voxel sets \(V_j\) (the dyadic approximations of level sets at good levels), not for arbitrary voxel sets and not for the level sets themselves, which are not voxel sets. The paper's sentence is imprecise on this (R8).
- **Remarks.** The Besicovitch remark (\((\FPL_{n,B(n)})\) with \(\eta=0\)) is correct. The duality remark is correctly labelled heuristic. The argument that Trotter's set satisfies \((\FPL_C)\) with \(C=1+\eps^2/|V|\) is correct: fill one hole and apply Trotter's Theorem 2.

## 3. Literature (focus 3)

| Source | Status | Notes |
|---|---|---|
| IJN (arXiv 1602.05895) | Checked | Verbatim quote; Theorem 1; fixed point in §1.1; §2 mechanism; Corollary 1; §4.2 states the Füredi–Loeb bounds verbatim. IJN also confirms that the \(n=1\) case and the rising-sun argument are due to Lerner. |
| Trotter 1985 | Checked on the author's scanned copy (images read page by page) | Theorems 1–6; the Theorem 3 set \((-100,100)^2\) minus two squares of side 0.01; the Theorem 6 construction; the octahedron remark; the §4 text. The paper's quotation from §4 is not verbatim (R1). §4 contains no maximal or level-set inequality (R2). Trotter credits the two-hole example to Ganter and Sands (O4). |
| Bennett–Sharpley 1979 | Not available | The paper correctly says "not seen by us". |
| Lerner 2010 | Not checkable (abstract only) | The attribution is confirmed through IJN; the "§4" locator is not (R7). |
| Lerner 2026 (arXiv 2601.19272) | Checked | Restricted reverse weak type for cubes inside a fixed cube, with a Besicovitch-type constant: as described. |
| Bergh–Burenkov–Persson, Renaud | Bibliographic records checked (zbMATH) | The reverse Hardy statement used in Theorem C(a) is classical, and I re-derived it. |
| Zbarsky (1908.08487), Ivanisvili–Zbarsky (1807.04399), Pérez Lázaro (1908.08425) | Checked | All three say (IZ and Zb in §1, PL crediting IZ) that the centered inequality holds in every dimension for \(p\) close to 1, by comparing \(M_0\) with the uncentered operator and using IJN. The paper uses this without credit (R4, R5), and its §1.2 claim that no quantitative bound as \(\lambda\to0\) was known overlooks it (R3). |
| Korenovskyy–Lerner–Stokolos (math/0308211) | Checked | The \(A=7/8\) counterexample for squares, and the result for rectangles: as described. |
| Pan–Dong (2210.00526) | Checked | Constants through a Besicovitch-type constant: as described. |
| Füredi–Loeb 1994 | Not checkable (publisher blocks access) | Safe wording through IJN §4.2 (R6). |

## 4. Numerics (focus 4)

All runs were single-threaded under `nice -n 10`.

- **Exact verification rerun.** I copied `verify_partitions.py` and `fpl_lp_nd.py` byte-identically (md5 checked) into `code_audit2/rerun/` and reran them there, so nothing in `code/` was written. Results: cube-enumeration mismatches 0 of 60, and 7 of 7 partitions `verified_exact: true`, with the same piece counts as stored (101, 42, 34, 16, 205, 170, 620). Output: `rerun/verify_partitions_rerun.txt`.
- **LP and integer-program spot checks.** I reran scaled-down Trotter sets \((32,6)\), \((32,12)\), \((48,16)\), the \(24^2\) disc and the 3D shell. In every case \(\tau(V)=1\) to within \(5.4\cdot10^{-14}\) and the integer program returned a partition, reproducing the stored values (`rerun/lp_spotcheck.txt`).
- **Recount of stored outputs** (`recount_stored_audit2.txt`):
  - Original runs: 453 sets (33 + 10 + 10 + 300 + 100), 93 integer-program runs, all partitions, \(\max|\tau-1|=8.9\cdot10^{-15}\).
  - Hostile runs: 115 + 13 + 6 = 134 sets with 133 integer partitions. The \(13^3\) deep set hit its time limit, and the \((64,32)\) Trotter set is a stopped placeholder that is correctly excluded. \(\max|\tau-1|=10^{-11}\).
  - All of this matches Table 1 and the claim of "more than 1400" tested sets (453 + 846 + 8 + 134 = 1441).
- **What is exact and what is solver output.** The table correctly calls the original integer-program partitions floating-point solver output. Two statements need correcting:
  - The hostile LP and integer-program runs import the original `fpl_lp_nd.tau`, so the three sets of computations do not use three different codes (R13).
  - The 7 integer-verified partitions were recomputed by `verify_partitions.py`, using its own cube enumeration and 0/1 program, for 7 sets (2 original, 5 hostile). The stored partitions of the original or hostile runs were not checked (R14).
- **Ball table.** A finer quadrature at \(n=5\) gives \(R_p(\one_B)=24.58\), \(10.99\), \(4.29\) at \(p=1.5,2,4\), against the table's 24.5, 10.95, 4.23. With the same code at \(n=1\), I get the exact values 5.002, 3, 1.6669. Nothing depends on the third digit; see O1 (`ball_n5_refine_audit2.txt`).

Note on my own runs: my first two passes of `constants_audit2.py` had quadrature bugs in my code at \(t\to1\), which the \(n=1\) sanity checks caught. The stored `constants_audit2.txt` is from the corrected run, in which every sanity check passes.

## 5. Scope (focus 5)

- The abstract says "We do not answer the question", and nothing later claims otherwise.
- Conjecture 1.3 (balls) is labelled. Numerical sections are labelled "evidence only", and heuristics are mostly labelled; R10 and R11 cover the two lapses.
- Question (b) is stated as open below the fixed-point range.
- The open problems are accurate. A dimension-free \(C<p/(p-1)\) answers (a) for cubes, and any dimension-free \(C\) does so for indicators. Even \(c_\ball\ge1+c(p)\) is open, and \(c_\ball\le p/(p-1)\) is unknown [N24, Problem 6.2].

## 6. Formalities (focus 6)

- The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. Both `pdfauthor` and `pdfinfo` give "Curated by Paata Ivanisvili".
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- There are no other company or product names.
- The clean scratch build in `/tmp/audit2_build` gives 12 pages with no warnings.

## 7. Comparison with the internal documents

- **`AUDIT.md`.** The verdict ("VERIFIED"; N029 partial; question (a) open) is consistent with the paper.
- **`audit_hostile_A.md`.** S1 is applied. m1, m2, m5, m6, m7, m8 and m9 are visible in the text (truncation argument, \((\FPL_{n,C})\) naming, slab limit, annulus, corrected thresholds, single-maximum \(\kappa_n\), exact-\(t\) radii). m10 is only partly applied: the label is there, but the cross-polytope sentence still asserts growth (R10).
- **Paraphrases in the hostile audit.** The hostile's paraphrase of Trotter §4 ("argument", without \(S\)) and its "motivation" wording passed into the paper as a quotation and as an attribution (R1, R2).
- **`blind_reconstruction_A.md`.** Its \(|\partial\{Mf>t\}|=0\) point is handled in the proof of Theorem B.
- **`constructor_A.md`.** Its claims are those audited above.
- **`STATUS.md`.** Its flagged items are resolved as follows:
  - Trotter is now checked against his own text (R1, O4).
  - BBP's title agrees with the bibliographic record.
  - The ‡ computation is reproduced (Table 2 radii at exactly \(t=\frac12,\frac1{10}\)).
  - The exactness statements are refined (R13, R14).
  - Item 5, the writer's sentences: the remark on reverse Hardy equality, the kernel equality case, "Trotter's theorems say nothing about exact fractional partitions", and the largest set sizes (64, 13, 8) are all correct. The description of the three LP formulations is inaccurate as to codes (R13).

## Required fixes

Each fix gives its location, the old text (unique in `main.tex`), and the new text.

**R1.** Section 5.1 (Exact tilings: Trotter's theorems), quotation from Trotter's concluding remarks. The quotation is not verbatim: Trotter wrote "elementary result", not "argument", and "bounded open subset S of R^1 ... touches the boundary of S" (checked on the author's scanned copy of the article, Section 4). The 1D result is the mechanism of Lerner's rising-sun proof, not of the level-set lemma (layer cake).

Old:
```tex
who tried to extend the elementary argument that every bounded open subset of $\R^1$ can be tiled by closed intervals each of which touches the boundary''. That one-dimensional argument is the rising sun argument behind Lemma~\ref{lem:levelset} and $(\FPL_{1,1})$.
```
New:
```tex
who tried to extend the elementary result that every bounded open subset $S$ of $\R^1$ can be tiled by closed intervals each of which touches the boundary of $S$''. That one-dimensional result is the mechanism of the rising sun proof of Lerner's inequality and of $(\FPL_{1,1})$.
```

**R2a.** Section 1.3, paragraph after Theorem B. Trotter's Section 4 mentions no maximal or level-set inequality, and Section 5.1 itself says we do not know which inequality Bennett and Sharpley had in mind; "it is the motivation of" is therefore not supported by the checked source.

Old:
```tex
is known in substance: it is the motivation of a tiling problem of Bennett and Sharpley, as recorded by Trotter \cite[\S4]{Tr85}.
```
New:
```tex
is elementary and known in substance; exact boundary-touching tilings are the subject of a tiling problem of Bennett and Sharpley, recorded by Trotter \cite[\S4]{Tr85}.
```

**R2b.** Section 1.4 (credits), same point.

Old:
```tex
is known in substance (the Bennett--Sharpley problem as recorded in \cite[\S4]{Tr85})
```
New:
```tex
is elementary and known in substance (exact boundary-touching tilings are the Bennett--Sharpley problem recorded in \cite[\S4]{Tr85})
```

**R3.** Section 1.2, last sentence. As written it contradicts the same subsection (for n = 1, 2 the centered inequality gives bounds uniform in lambda, explicit for n = 1 by [IZ], [PL]) and [IZ, Section 1] (centered inequality in every dimension for p close to 1, with a constant through B(n)).

Old:
```tex
As far as we know, no lower bound for $\eps^*_\cube(n,p,1)$ or $\eps^*_\ball(n,p,1)$ independent of $n$, and no quantitative bound as $\lambda\to0$, was known.
```
New:
```tex
As far as we know, no lower bound for $\eps^*_\cube(n,p,1)$ or $\eps^*_\ball(n,p,1)$ independent of $n$ was known, and no quantitative bound as $\lambda\to0$ other than those given by the centered inequality (known for $n=1,2$ \cite{Zb}, with explicit constants for $n=1$ \cite{IZ,PL}, and in every dimension for $p$ close to $1$ \cite[\S1]{IZ}).
```

**R4.** Section 8, Remark (thresholds, rem:thresholds), last sentence. This is the observation of Ivanisvili and Zbarsky [IZ, Section 1] (repeated in [Zb, Section 1] and credited to [IZ] in [PL]): compare M_0 with the uncentered operator and use the IJN bound. It must be credited.

Old:
```tex
For $\lambda=0$ and $p$ close to $1$ it gives the centered inequality whenever $1+\frac1{(p-1)B(n)}>2^{np}$.
```
New:
```tex
For $\lambda=0$ it gives the centered inequality whenever $1+\frac1{(p-1)B(n)}>2^{np}$, that is, for $p$ close to $1$; this observation is due to Ivanisvili and Zbarsky \cite[\S1]{IZ} (see also \cite{Zb}).
```

**R5.** Section 8 (Question (b)), last sentence: same credit, and "known only" is a literature claim that needs "as far as we know".

Old:
```tex
which is known only for $p$ close to $1$ (Remark~\ref{rem:thresholds})
```
New:
```tex
which, as far as we know, is known only for $p$ close to $1$ \cite[\S1]{IZ} (Remark~\ref{rem:thresholds})
```

**R6.** Section 1.2, Fueredi-Loeb bounds. [FL] could not be checked (publisher blocks access); the statement is verbatim in [IJN, Section 4.2]. Safe wording:

Old:
```tex
and $(1.001)^n\le B(n)\le5^n$ for every symmetric body \cite{FL}.
```
New:
```tex
and $(1.001)^n\le B(n)\le5^n$ for every symmetric body (\cite{FL}, as stated in \cite[\S4.2]{IJN}).
```

**R7a.** Locator [Le10, Section 4] (four places). Lerner 2010 could not be checked (only the abstract is accessible); the attribution of the one-dimensional bound and of the rising-sun argument to Lerner is confirmed by [IJN, Section 1 and Section 4.1], but the section number is not. Drop the locator (skip R7a-d if someone confirms Section 4 from the article). Section 1.2:

Old:
```tex
For $n=1$, Lerner \cite[\S4]{Le10} proved
```
New:
```tex
For $n=1$, Lerner \cite{Le10} proved
```

**R7b.** Section 1.4 (credits):

Old:
```tex
it is the mechanism of \cite[\S4]{Le10} and \cite[\S2]{IJN}
```
New:
```tex
it is the mechanism of \cite{Le10} and \cite[\S2]{IJN}
```

**R7c.** Section 2, sentence introducing the level-set lemma:

Old:
```tex
level-set mechanism of Lerner \cite[\S4]{Le10} and of
```
New:
```tex
level-set mechanism of Lerner \cite{Le10} and of
```

**R7d.** Proof of Theorem A:

Old:
```tex
is Lerner's bound \cite[\S4]{Le10} together with
```
New:
```tex
is Lerner's bound \cite{Le10} together with
```

**R8.** Section 4, sentence after the proof of Theorem B. (FPL_C) is defined for voxel sets only, and the level sets {Mf>t} are not voxel sets; the proof applies (FPL_C) exactly to the dyadic outer approximations V_j of the level sets of f in C_c^+ at levels t with null boundary. State that precisely:

Old:
```tex
Only the sets $\{Mf>t\}$ and their dyadic outer approximations are used, so $(\FPL_C)$ for those sets suffices.
```
New:
```tex
Only the voxel sets $V_j$, the dyadic outer approximations of the level sets $\{Mf>t\}$ with $f\in C_c^+$ and $|\partial\{Mf>t\}|=0$, enter the proof, so $(\FPL_C)$ for these voxel sets suffices.
```

**R9.** Section 5.2, last sentence. Trotter proves non-tileability for his specific sets; nothing shows that the obstruction needs these ratios.

Old:
```tex
The obstruction in Trotter's examples needs extreme ratios of scales, about $1:100:20000$ for hole, gap and outer side.
```
New:
```tex
Trotter's examples use extreme ratios of scales, about $1:100:20000$ for hole, gap and outer side; we do not know whether milder ratios can also obstruct exact tilings.
```

**R10.** Section 6, after the proof of Theorem C(c). Cross-polytope growth is a heuristic (as the same paragraph says two sentences later), so it must not be asserted first:

Old:
```tex
The indicator $E$ of the cross-polytope $\{\|x\|_1\le1\}$ also grows exponentially for cubes:
```
New:
```tex
The indicator $E$ of the cross-polytope $\{\|x\|_1\le1\}$ appears to grow exponentially for cubes as well (heuristic):
```

**R11.** Section 5.4 (Local versus global). Only three levels were computed, numerically; "holds there" generalizes to all t:

Old:
```tex
So the level-set inequality with $C=1$ holds there even locally, although
```
New:
```tex
So, at these three levels, the level-set inequality with $C=1$ holds even locally (numerically), although
```

**R12.** Section 1.4 (credits). Make clear that the constant-1 restricted inequality is conditional:

Old:
```tex
The restricted inequality $|\{M_\cube\one_E>t\}|\ge|E|/t$ (constant $1$) was not found in the literature.
```
New:
```tex
The restricted inequality $|\{M_\cube\one_E>t\}|\ge|E|/t$ (constant $1$), which Theorem~\ref{thmB}(iii) gives under $(\FPL_{n,1})$, was not found in the literature.
```

**R13.** Section 5.3, text before Table 1. The hostile LP/MILP runs (rerun_fpl, fpl_adversarial, fpl_deep, trotter_test) import the original write-up's fpl_lp_nd.tau; only verify_partitions.py has its own cube enumeration and MILP. So there are two codes plus an independent exact verifier, not three independent codes:

Old:
```tex
Three independent sets of computations, with different codes, are summarized in Table~\ref{tab:fpl}.
```
New:
```tex
Three sets of computations are summarized in Table~\ref{tab:fpl}: the hostile audit ran the code of the original write-up on new sets and checked $7$ partitions with its own code, and the blind reconstruction used its own code.
```

**R14.** Table 1, hostile row. verify_partitions.py recomputes the partitions (its own cube enumeration and 0/1 program) for 7 sets, 2 from the original tests (disc_R23.4_N48, 3d_ball_R4.6) and 5 hostile ones, and checks those in integers; it does not check the stored partitions of the original or hostile runs:

Old:
```tex
$7$ partitions, from the original and the hostile runs, checked in exact integer arithmetic
```
New:
```tex
partitions of $7$ sets ($2$ original, $5$ hostile), recomputed with an independent enumeration of the admissible cubes, checked in exact integer arithmetic
```


## Optional suggestions

None of these is required.

**O1.** Table 2 caption, precision of \(R_p(\one_B)\). Old:
```tex
(at $n=1$ the exact value $\frac{p+1}{p-1}$ is reproduced to $0.25\%$)
```
New:
```tex
(at $n=1$ the exact value $\frac{p+1}{p-1}$ is reproduced to $0.25\%$; at $n=5$ a finer quadrature gives $24.6$, $10.99$, $4.29$, so the entries are accurate to about $1.5\%$)
```

**O2.** Abstract. "satisfy the inequality with the sharp one-dimensional constant" could read "satisfy \(\|M_1f\|_p^p\ge\frac p{p-1}\|f\|_p^p\), with the constant that is sharp in dimension one". The current wording can be read as claiming sharpness for the class.

**O3.** Theorem E(b). For \(n\ge3\), \(\min\{\frac16,\frac1{2n}\}=\frac1{2n}\). Old:
```tex
\qquad\Big(0\le\lambda\le\min\Big\{\frac16,\frac1{2n}\Big\}\Big).
```
New:
```tex
\qquad\Big(0\le\lambda\le\frac1{2n}\Big).
```

**O4.** §5.1, credit for the two-hole example (Trotter §4: "Bernhard Ganter and Bill Sands … produced an example with two holes; the proof given here for Theorem 3 is a simplification of their argument"). Old:
```tex
\item \cite[Theorem~3]{Tr85}: the set
```
New:
```tex
\item \cite[Theorem~3]{Tr85}, an example that Trotter credits to Ganter and Sands: the set
```

**O5.** §8. Old:
```tex
a quantitative lower bound as $\lambda\to0$ is not known, and
```
New:
```tex
as far as we know, a quantitative lower bound as $\lambda\to0$ is not known, and
```

**O6.** Remark (exact slab formula) uses \(V\) for the first coordinate of a uniform point of the ball, while \(V\) denotes voxel sets everywhere else. Rename it, e.g. to \(\xi\), in the Remark and in §7.1 ("the exact law of \(V\)", "\(rV\)").

**O7.** Proof of Theorem A, Caps. For \(u\le1\) the bound \(\int G(\cdot,u)^p\le C_f\) uses \(G\le\|f\|_\infty\) also on the part of the complement of \(\{|x|_\infty\le1+u\}\) near its boundary; the \(\|f\|_1\) bound alone gives \(u^{1-np}\) there. The stated minimum covers this, but adding "using both bounds in the minimum" after "its complement" would help the reader.

**O8.** §5.3. Old:
```tex
while Trotter's planar counterexample needs about $1.6\cdot10^9$ voxels
```
New:
```tex
while Trotter's planar counterexample has about $1.6\cdot10^9$ voxels
```

## Files in `code_audit2/`

- `constants_audit2.py` and `.txt`: sections A–I of §1 above (indicator bound, \(\rho\), \(\kappa_n\), thresholds, slab fraction, ball radii and \(R_p(\one_B)\), slab ratios and \(C(p)\), cross-polytope threshold, exact 1D \(E_{m,K}\)).
- `ball_n5_refine_audit2.py` and `.txt`: grid refinement of \(R_p(\one_B)\) at \(n=1,5\).
- `recount_stored_audit2.py` and `.txt`: counts of the stored LP and integer-program outputs against Table 1.
- `rerun/`: byte-identical copies of `verify_partitions.py`, `fpl_lp_nd.py` and `fpl_lp_2d.py`, the exact-verification rerun (`verify_partitions_rerun.txt`), and `lp_spotcheck.py` and `.txt`.
- `check_fixes_audit2.py` and `.txt`, plus `fixes_audit2.txt`: uniqueness check of the 18 old strings, application to a scratch copy, a clean build, and the fix list in markdown.
