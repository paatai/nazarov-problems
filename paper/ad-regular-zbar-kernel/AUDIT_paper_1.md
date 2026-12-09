# Paper audit 1: `paper/ad-regular-zbar-kernel/` (N053)

Audited: `main.tex` md5 b8aa2cebde7c68624e15e389c96f51b5, `main.pdf` md5 4447563bda88ceac88e30065b3103cf6 (commit 36780a8d;
`main.tex` is unchanged at HEAD 521d0802). Date: 2026-12-09. Scratch: `code_audit1/`. Third-party sources were read in `/tmp` only.

## Verdict: **PASS WITH FIXES**

I found no mathematical error in the theorems or their proofs. There are five required fixes, all text-level:

- **F1** corrects a false sub-claim of Lemma 4.1(d). Its proof already contains the repair.
- **F2** labels three numerical statements as numerical.
- **F3–F5** correct the description of prior work and the novelty clause:
  - Jaye–Merchán's principal-value theorem applies to the sets of this paper.
  - Chousionis–Urbański also prove a.e. divergence of principal values.
  - The Jaye–Merchán paper is published.

A `/tmp` copy with all nine replacements below builds cleanly with 3 passes: no warnings, and still 17 pages.

## Required fixes

Each old text occurs exactly once in `main.tex`, and line numbers refer to that file. Each old/new pair was applied by exact string replacement in the test build.

### F1. Lemma 4.1(d): statement (line 309, p. 7) and proof of (d) (line 320, pp. 7–8)

As written, (d) says that only finitely many Y_m meet a bounded set. Here Y_m = S_J^m(E∖E_J) is defined for all m ∈ ℤ, and the Y_m with m ≥ 0 accumulate at v_J. The claim holds for m < 0, which is all that the proof and the later uses need: closedness of 𝒞_J^ext and 𝒞_J in (b) and in Lemma 5.2.

Old (statement):
```tex
\item[(d)] Only finitely many $Y_m$ meet a bounded set; $\cC_J$ and $\cC_J^\ext$ are closed, and $\eta_J:=\dist(E,\cC_J^\ext)>0$.
```
New:
```tex
\item[(d)] Only finitely many $Y_m$ with $m<0$ meet a bounded set; $\cC_J^\ext$ and $\cC_J=E\cup\cC_J^\ext$ are closed, and $\eta_J:=\dist(E,\cC_J^\ext)>0$.
```
Old (proof):
```tex
(d) On $Y_m$, $|y-v_J|\ge r_J^md_J\to\infty$ as $m\to-\infty$. A locally finite union of compact sets is closed. $E$ is compact and disjoint from the closed set $\cC_J^\ext$.
```
New:
```tex
(d) On $Y_m$, $|y-v_J|\ge r_J^md_J\to\infty$ as $m\to-\infty$. So $\cC_J^\ext=\bigsqcup_{m<0}Y_m$ is a locally finite union of compact sets, hence closed, and so is $\cC_J=E\cup\cC_J^\ext$. $E$ is compact and disjoint from the closed set $\cC_J^\ext$.
```

### F2. Numerical statements stated as facts (three places)

§10 says that its values are illustrations and that the bounds exclude rounding. Three sentences elsewhere nevertheless state numerical findings as facts:
- "the witness need not be a letter";
- "π/3 cannot be replaced by 2π/3";
- "the condition is not necessary".

Only the centre integral of H₇ vanishes exactly, by symmetry. The vertex integrals vanish at r₀* only within the Table 1 bounds, and r₀* itself is located by floating-point bisection.

(a) §1.3, after Theorem B (line 116, p. 3). Old:
```tex
The witness of Theorem~\ref{thm:A} need not be a single letter: in the example of Section~\ref{sec:numerics} all first-level integrals vanish. For specific sets there is an explicit criterion.
```
New:
```tex
Numerically, the witness of Theorem~\ref{thm:A} need not be a single letter: in the example $H_7(r_0^*)$ of Section~\ref{sec:numerics} all first-level integrals vanish within the error bounds of Table~\ref{tab:cm}, which exclude rounding. For specific sets there is an explicit criterion.
```
(b) §8, the remark after the proof of Proposition C (line 619, p. 14). Old:
```tex
The opening $\pi/3$ cannot be replaced by $2\pi/3$: the convex hull of the set $H_7(r_0^*)$ of Section~\ref{sec:numerics} is a regular hexagon, whose vertices are fixed points of homotheties of the system, and all first-level integrals of $K$ vanish there (within the error bounds of Table~\ref{tab:cm}). The condition is not necessary either: on the four-corner set of the same section (angles $\pi/2$) the first-level integrals of $K$ do not vanish.
```
New:
```tex
Numerically, the opening $\pi/3$ cannot be replaced by $2\pi/3$: the convex hull of the set $H_7(r_0^*)$ of Section~\ref{sec:numerics} is a regular hexagon, whose vertices are fixed points of homotheties of the system, and all first-level integrals of $K$ vanish there within the error bounds of Table~\ref{tab:cm}. Nor does the condition appear to be necessary: on the four-corner set of the same section (angles $\pi/2$) the computed first-level integrals of $K$ are non-zero by a wide margin relative to the error bounds of Table~\ref{tab:cm}. Both statements rest on floating-point computations whose error bounds exclude rounding, and nothing else in the paper uses them.
```
(c) §10, the paragraph on the family H₇(r₀) (line 658, p. 15). Old:
```tex
At $r_0=r_0^*$ all seven first-level integrals of $K$ vanish, while some second-level integrals do not: the witness of Theorem~\ref{thm:A} need not be a letter.
```
New:
```tex
At $r_0=r_0^*$ all seven first-level integrals of $K$ vanish within the error bounds of Table~\ref{tab:cm}, while some second-level integrals do not: numerically, the witness of Theorem~\ref{thm:A} need not be a letter.
```

### F3. Jaye–Merchán (§1.2, line 99, p. 2; bibliography, line 732, p. 17)

I read the arXiv source of arXiv:2103.01155. Its Theorem 1.1 reads:

> Fix an odd k. If μ is a finite Borel measure with lim sup_{r→0} μ(B(z,r))/r ∈ (0,∞) for μ-a.e. z, and the principal-value limit of ∫_{|z−ω|>r} (z−ω)^k/|z−ω|^{k+1} dμ(ω) exists μ-a.e., then μ is rectifiable.

JM also say that under positive lower density this is due to Huovinen's thesis.

This theorem applies to H¹|_E for every set of this paper. Such a measure is AD-regular and purely unrectifiable, so the principal values of T_{K̄}1, and hence of T_K1, fail on a set of positive measure. The paper's sentence ("proved rectifiability under hypotheses that self-similar sets do not satisfy") hides this. It reproduces the hostile audit's summary ("Neither applies to self-similar sets"), which is wrong for their principal-value theorem.

The paper is also published, in Adv. Math. 400 (2022), article 108297 (Crossref, doi:10.1016/j.aim.2022.108297).

Old (§1.2):
```tex
Jaye and Merch\'an \cite{JM21} studied the kernels $z^n/|z|^{n+1}$ ($n=3$ gives $\bar K$) and proved rectifiability under hypotheses that self-similar sets do not satisfy.
```
New:
```tex
Jaye and Merch\'an \cite{JM21} proved, for odd $n$, that a finite measure $\mu$ with $\limsup_{r\to0}\mu(B(z,r))/r\in(0,\infty)$ $\mu$-almost everywhere is rectifiable if the principal values of the transform with kernel $z^n/|z|^{n+1}$ ($n=3$ gives $\bar K$) exist $\mu$-almost everywhere; under positive lower density this is due to Huovinen \cite{Huo97}. Applied to the purely unrectifiable AD-regular sets of this paper, this gives the failure of principal values of $T_K1$ on a set of positive measure, but not the unboundedness of $T_K$.
```
Old (bibliography):
```tex
\bibitem{JM21} B. Jaye and T. Merch\'an, \emph{The Huovinen transform and rectifiability of measures}, preprint (2021), arXiv:2103.01155.
```
New:
```tex
\bibitem{JM21} B. Jaye and T. Merch\'an, \emph{The Huovinen transform and rectifiability of measures}, Adv. Math. \textbf{400} (2022), Paper No.~108297; arXiv:2103.01155.
```

### F4. Chousionis–Urbański (§1.2, line 99, p. 2)

I read the arXiv source of arXiv:1309.6242. Their kernel class 𝒢_s consists of kernels Ω(x−y)/|x−y|^s with Ω real-valued, real-analytic, non-trivial and homogeneous of degree 0. Their results, in arXiv numbering:
- Theorem 3.3: symbolic principal values diverge a.e. on separated rotation-free sets.
- Theorem 3.5: the maximal operator is unbounded on L^∞ on those sets.
- Theorem 3.6: on *strongly separated* rotation-free sets, where dist(S_i(C), C∖S_i(C)) ≥ max diam C_i, the principal values themselves fail to exist μ-a.e.

Since Re K and Im K are in 𝒢₁, Theorem 3.6 already gives the a.e. failure of principal values of T_K1 on such sets, which is part of Theorem A's last clause. The paper mentions only the symbolic statement. Its next sentence ("Neither result decides a given kernel on a class of sets") is false as written: CU's Theorems 3.5 and 3.6 decide each real-analytic kernel on whole classes. It is true of L²-unboundedness.

Old:
```tex
Chousionis and Urba\'nski \cite{CU15} showed that for a fixed rotation-free separated set, the kernels for which the criterion applies are open and dense, and that symbolic principal values diverge almost everywhere. Neither result decides a given kernel on a class of sets.
```
New:
```tex
Chousionis and Urba\'nski \cite{CU15} showed that for a fixed rotation-free separated set, the kernels for which the criterion applies are open and dense. For real-valued real-analytic kernels on rotation-free separated sets they also showed that symbolic principal values diverge almost everywhere and that the maximal operator is unbounded on $L^\infty$, and, under a stronger separation condition, that the principal values diverge almost everywhere. None of these results gives the $L^2$-unboundedness of a given kernel on a whole class of sets.
```

### F5. Novelty clause for Theorem A (§1.5, line 134, p. 3)

The novelty clause should say which parts of Theorem A's principal-value clause are known: positive-measure failure from [Huo97, JM21] on all these sets, and a.e. failure from [CU15] in the strongly separated rotation-free case.

Old:
```tex
Theorem~\ref{thm:A} in this generality (for particular rotation-free gaskets it follows from \cite[Remark~2.5]{CM14}, since $T_K$ and $T_{\bar K}$ are bounded together);
```
New:
```tex
Theorem~\ref{thm:A} in this generality (for particular rotation-free gaskets its first statement follows from \cite[Remark~2.5]{CM14}, since $T_K$ and $T_{\bar K}$ are bounded together; the failure of principal values on a set of positive measure follows on all sets considered here from \cite{Huo97,JM21}, and almost everywhere on rotation-free sets with a stronger separation condition from \cite{CU15});
```

## Optional suggestions

- **S1 (§1.2, the CM sentence).** "they verify it for K̄ … on many Sierpiński-type gaskets [CM14, Remark 2.5]" is stronger than the source. CM's Remark 2.5 only says that "it follows easily that the operator associated to the kernel z³/|z|⁴ … is unbounded on many simple 1-dimensional self-similar sets, perhaps the most recognizable among them being the Sierpiński gasket". Suggested: "they note that it gives the unboundedness of the operator with kernel K̄(z) = z³/|z|⁴ on many simple one-dimensional self-similar sets, such as the Sierpiński gasket [CM14, Remark 2.5]".
- **S2 (Remark 3.2).** Lemma 3.1's full-measure conclusion is a fourth change: it uses Lemma 2.7 and transport along all words v. CM's splitting count gives measure > 1/2, or full measure after letting n → ∞. Also say that the CM numbering (Theorem 2.3, Remark 2.5) is that of arXiv:1012.2281.
- **S3 (end of the proof of Prop D).** CM's Theorem 2.3 gives unboundedness of the maximal operator. To reach the paper's notion (sup_ε‖T_ε‖ = ∞), add "together with Lemma 2.11", or cite Lemma 3.1 alone.
- **S4 (proof of Prop D).** The letter y denotes both Im z, in k_H(z) = xy²/|z|⁴, and a point of Q. Rename one of them.
- **S5 (abstract).** "when some rotation angle is an irrational multiple of π" is right only if read as referring to elements of the group G. Two reflections whose axes meet at an irrational angle give an infinite G with no L_j an irrational rotation. Suggested: "when the group generated by the linear parts is infinite".
- **S6 (§1.2, David 2001).** I could not obtain the note itself: zbMATH and ScienceDirect block automated access, and there is no archived copy. The paper's sentence agrees with two secondary sources:
  - Chousionis's thesis (Helsinki 2008, hdl:10138/21228): "standard" Calderón–Zygmund kernels bounded on L² of the natural measure of the one-dimensional four-corner Cantor set, with principal values failing a.e., and "never homogeneous of degree −1".
  - JM21, which cites [Dav] for kernels where L²-boundedness does not imply principal values.

  Naming the four-corner set and the non-homogeneity would be more informative, if the writer can confirm them.
- **S7 (§1.2, "For measures of linear growth").** Chu17 and CMT19 state their results for H¹|_E with 0 < H¹(E) < ∞. CMT20's Theorem 1.2 holds for every measure of linear growth. The extension of the H¹|_E statements to measures of linear growth is the standard density reduction. Writing "for H¹|_E, hence for measures of linear growth" would be more precise.
- **S8 (Table 1).** The value "0" for H₇(r₀*), words 0,…,6, reads like an exact computed value. "≈ 0 (within the bound)" would avoid that.
- **S9 (proof of Lemma 4.2).** 6ρ_Q suffices where 16ρ_Q is written. This is harmless, since only finiteness is used.

## Record of checks

### (1) The question
- **Quote.** It matches `data/src/P094/ThreerotationsJulyPV.tex` (lines 118–130) word for word, including Theorem 1.1. The omitted sentence ("This result was proved by building upon the theory of symmetric measures…") is marked […], and the references are renumbered.
- **Location.** I compiled a `/tmp` copy of the source, with `\mathds` set to `\mathbb` because `dsfont.sty` is not installed. In the resulting 13-page arXiv version, equation (1.1) is the kernel, and Theorem 1.1 and the quoted paragraph are on p. 2. The citation "[JN18, §1], p. 2 of the arXiv version" is therefore correct.
- **"Not answered".** This is stated in the abstract ("The question of Jaye and Nazarov is not answered: it remains open for …"), in §1.1 (line 88, "We do not answer Problem 1") and in §11 (line 694). §11 lists what remains open.

### (2) Theorems and proofs
Numbers are as in the built PDF, taken from the `.aux` file.

**Statements against the record.** These were compared with `AUDIT.md` and the hostile audit's fix M2:
- Theorem A for any G, with the homothety witness and the a.e. clauses for finite G: Theorem B / B∞, plus M2.
- Theorem B: Corollaries B′ and 6.4.
- Prop C: Prop 5.1.
- Prop D: Huovinen not self-similar, plus the frozen sets.

There is no strengthening. The a.e. divergence and principal-value failure are M2's requested additions, and the coordinator's verdict says to apply them.

**CM's Theorem 2.3 (arXiv:1012.2281 source).** Hypotheses:
- S_i = τ_{q_i}∘δ_{r_i}, i.e. no rotations;
- strong separation;
- Ω real, continuous and 0-homogeneous.

The conclusion is that T* is unbounded on L² and ‖T*1‖_∞ = ∞. The mass > 1/2 comes from (1−λ)^n.

Rotation-freeness enters only through Ω(S_v(x)⁻¹S_v(y)) = Ω(x⁻¹y). This is used in the annulus step (v = w^k) and in the transport step (v = S_{k,i}). The other steps:
- The "WLOG η > 0" step uses that Ω is real.
- The cylindrical maximal operator uses only moduli.
- The disjointness step and Lemma 2.4 (`compop`) do not use rotation-freeness.

Lemma 3.1 and Remark 3.2 are accurate (but see S2).

**§2.** Lemma 2.4 (a)–(e) checks out, including the constants in (c). Remark 2.6 is correct and unused: the density-point argument works with the gap (max E_u, max E_u + r_uδ₁) and ρ_n = r_u(D+δ₁). Also checked:
- Lemma 2.7.
- Lemma 2.8, with constant 8Ac₀/(r_uδ₁) and C_osc = 20Ac₀D/δ₁ (using δ₁ ≤ D).
- Lemmas 2.11 and 2.12: c₀/δ₁ is correct and better than the blind's 4c₀/δ₁.
- Lemma 2.13, the cone-limit argument from approximate tangents.

**§4.** Lemma 4.1 (a)–(c) checks out; (d) needs F1. Lemma 4.2 (a)–(d) checks out:
- the bianalytic decomposition 𝒜 + z̄ℬ off the cone;
- L¹_loc of the field, via Tonelli with the bound 6πc₀R.

**§5.**
- Lemma 5.1 (Taylor rigidity).
- Lemma 5.2: connectivity of the complement through the sum theorem and the non-separation theorem; no segment in X, by Baire.
- Lemma 5.3: ∂²_z̄K = −π∂_zδ₀, signs checked.
- Lemma 5.4.
- Lemma 5.5, support rigidity: the factorization of binary forms, using a directional derivative with no line in the exceptional set, or the elliptic case. This replaces Weyl's lemma for real kernels.
- Lemma 5.6: the commutator translation τ = (1−a_J)(1−a_{J′})(v_J−v_{J′}), recomputed.
- Prop 5.7.
- Remark 5.8: the symbol is i × real × odd.

**§6.** Lemmas 6.1 and 6.2, and Cor 6.3 with J = 1^N, J′ = 2^N. The proofs of Theorems A and B for finite G check out, including the Step 1 rescaling. For the vector kernel, ε_u(c)_g = c_{gL_u}, so W_𝐤 = W_id. Remark 6.4 also checks out.

**§7.**
- The recursion (7.1).
- Lemma 7.2: the bound 2Θ + C_osc + 3/δ₁, with c₀ = 3.
- Lemma 7.3, the twisted Livšic step:
  - Cesàro means and a weak-* limit;
  - U* is an L¹-contraction;
  - τ preserves measure and is conjugate to the inverse two-sided Bernoulli shift, so the natural extension is ergodic;
  - Lusin's theorem, common returns along backward orbits, and L_F = 12/δ₁²;
  - Lipschitz extension to all of E, using clopen first-level cells.
- Lemma 7.6 (spiral cones).
- The proof of Theorem A for infinite G, with J = 11 and J′ = 22.
- Lemma 7.7, rotation averaging: the Fourier modes −3, −1, 3, 1; the torsion argument for finitely generated abelian groups; continuity in Hilbert–Schmidt norm.
- The proof of Theorem B. MMV96 gives uniform rectifiability, which contradicts Lemma 2.13.
- Remark 7.8: the K_n twist is ω^{−(2n+1)}, and ∂_z̄^{n+1}K_n = (−1)^nπ∂_z^nδ₀.

**§8.** Prop C's proof checks out. In the remark after it, the geometric facts are correct: the hull is the hexagon, its vertices are homothety centres, and the angles are 2π/3 and π/2. The numerical claims need F2.

**§9.**
- Lemma 9.1.
- (H1)–(H3), checked against Huovinen's construction in the journal PDF.
- Prop D, first part: r = g_n/2, m_{n+1} > 8, a strip of width 8r/m_{n+1}.
- Prop D, second part:
  - S_{l,e}(Q) ⊂ Q for Q = [1/(2m−1), 1] × [0, 2/(2m−1)];
  - horizontal gaps > 1/(2m) and vertical gap (2m−2)/(m(2m−1));
  - fixed points 1/(2m−1), 1 and (1+2i)/(2m−1);
  - null sets of measure 2^{−n} and m^{−n};
  - so Φ_{k_H}((m,0)) > 0 analytically. The computed values at line 650 are only illustrations.

**§10.**
- The H₇ symmetries Φ(k) = (−1)^kΦ(0), with Φ(0) real, and the exact vanishing of the centre integral.
- The four-corner value −0.002604204(1+i) agrees with blind B's independent 5.18·10⁻³(1+i) ± 2.2·10⁻⁴ (side-1 square), after the degree −1 rescaling and corner symmetry.

**Previous results (§1.2).** These were checked against the sources:
- Huovinen 2001: Theorem 3.1, Corollary 3.8, the construction and growth condition, and the example kernel Re z/|z|² − (Re z)³/|z|⁴ = xy²/|z|⁴.
- CMT19 (Theorems on t ∈ (−2,−√2), AD-regular and H¹|_E) and CMT20: Theorem 1.2 for measures of linear growth, Corollary 1.4 for AD-regular measures, and t₀ ∈ (0, 3/4).
- Chunaev 2017 (abstract).
- The exact-characterization clause in §1.5: Re(aK+bC) is a real multiple of a rotated k_t if and only if a ≠ 0 and a b̄³ ∈ ℝ.

### (3) The writer's flagged items (STATUS.md, "Things I am unsure about")
1. **Huovinen 2001.** Read from the archived journal PDF (PAMS 129 (2001), 3345–3351, doi:10.1090/S0002-9939-01-05955-X). The descriptions in §1.2 and §9 match it: compact, AD-regular, purely unrectifiable; Theorem 3.1; Corollary 3.8 via Tolsa 2000, Theorem 2.2; m_{k+1} > (16^{k+4}m₀⋯m_k)². No fix.
2. **David 2001 and Jaye–Merchán.**
   - David: see S6. The original was not accessible; the wording is consistent with secondary sources. No fix.
   - Jaye–Merchán: read; the description is wrong, and the paper is now published (F3).
3. **Theorem numbers in books.** Each was confirmed by independent citing literature, not from the books themselves.
   - Hurewicz–Wallman Theorem II 2 is the countable sum theorem for closed 0-dimensional subsets. Confirmed by Proc. AMS 1961 ("Semi-compact spaces and dimension", doi:10.1090/S0002-9939-1961-0133800-1) and arXiv:2602.09897, Lemma 2.2.
   - The non-separation theorem is cited as "[HW, Corollary 2, p. 48]" by the same 1961 paper. That is consistent with "Ch. IV" (Dimension of Euclidean spaces).
   - Mattila 1995 Theorem 15.19 says that rectifiable sets have unique approximate tangent planes a.e. Confirmed by doi:10.1090/S0002-9939-03-07216-2, arXiv:1701.08609 and the JN source (commented line 471).
   - Livšic 1972 is cited only for the classical argument, and Lemma 7.3 is self-contained.

   No fix.
4. **JN quote location.** Confirmed; see (1).
5. **Constants.** All rechecked: Lemma 2.12 c₀/δ₁, Lemma 4.2 16ρ_Q (S9), C_osc = 20Ac₀D/δ₁. Only finiteness is used.
6. **Writer additions.**
   - Remark 2.6: correct.
   - The remark after Prop C: geometric facts correct, numerical claims need F2.
   - The SSC and null-set details in Prop D: correct.
   - Cor 6.3: correct.
7. **Numerics.** Reproduced; see (4). Labelling: F2.
8. **pdftitle "conj(z)".** Acceptable.
9. **Bibliography.** 18 of 24 entries were checked against Crossref, arXiv, the publisher (CUP) or the article itself:
   - The 14 checked against Crossref are Cho09, CM14, CMPT12, CU15, Chu17, CMT19, CMT20, JN18, Leg99, Mat82, MMV96, Sch94, Tol00 and Tol14.
   - The other four are Huo01 (journal PDF), Dav01 (Crossref), JM21 (Crossref and arXiv) and Mat23: London Math. Soc. Lecture Note Ser. 483, CUP 2023, doi:10.1017/9781009288057.

   All agree except JM21 (F3). Hut81, Liv72 and NTV98 are not indexed by Crossref. Their details agree with the standard citations but were not verified independently. HW41, Mat95 and Huo97 were not checked.

### (4) Scripts
I copied the three `.py` files from `code/` into `code_audit1/` and ran them there under `nice -n 10`, `timeout 600`, with OMP/OPENBLAS/MKL_NUM_THREADS=1, one core per process and at most two at once. The outputs were compared with the shipped `.txt` files using `cmp`.

| command | runtime | result |
|---|---|---|
| `python3 indep_cm.py` | 37 s together with the next row | `indep_cm.txt` byte-identical |
| `python3 twisted_scan.py T3 8` | (included above) | `twisted_scan_T3.txt` byte-identical |
| `python3 twisted_scan.py H7 5` | 253 s | `twisted_scan_H7.txt` byte-identical |
| `python3 twisted_scan.py Sq4 7` | 247 s | `twisted_scan_Sq4.txt` byte-identical |

My first Sq4 launch did not get the thread limits, because of a shell grouping error, and ran on about 3.5 cores for roughly 20 s. I stopped it and reran it pinned to one core (`taskset`). That rerun is the one in the table.

### (5) Metadata
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. The PDF shows the case-preserved author line on p. 1 and the running head on even pages.
- `pdfauthor={Curated by Paata Ivanisvili}`; pdfinfo of the fresh build reports Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- The acknowledgment (line 704, p. 16) is exactly "This work was done with Grok Bot and Cursor agents."
- `main.tex`, `STATUS.md` and the files in `code/` contain no other company or product names, no e-mail addresses, no URLs and no affiliations (`\address`, `\email`, `\thanks`).

### (6) Fresh build
- **Build.** `main.tex` was copied to `/tmp/n053_paper_audit1/build/` and built with 3 passes of pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian) under `nice -n 10 timeout 600`. All passes exited with 0.
- **Log.** Clean: no LaTeX or package warnings, no overfull or underfull boxes, no undefined references or citations, and the rerun check is satisfied. All 24 bibliography entries are cited, and no citation is undefined.
- **Pages.** pdfinfo reports 17 pages (US letter).
- **Patched copy.** The `/tmp` copy with F1–F5 applied also builds cleanly, at 17 pages.
- The shipped `main.pdf` was not compared with anything.

### Sources read
These are in `/tmp/n053_paper_audit1/src/` and were not copied into the repository:
- CM, arXiv:1012.2281 (source);
- Jaye–Merchán, arXiv:2103.01155 (source);
- Chousionis–Urbański, arXiv:1309.6242 (source);
- CMT19, arXiv:1607.07663 (source);
- CMT20, arXiv:1803.02854 (source);
- Huovinen 2001 (archived journal PDF);
- arXiv and Crossref metadata.

Also read: JN, `data/src/P094/ThreerotationsJulyPV.tex` (compiled in `/tmp`); `targets/ROLES.md`; `STATUS.md`; `targets/ad-regular-zbar-kernel/AUDIT.md`, `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`, `blind_reconstruction_B2.md`; and `NOTE.md` §§1–3.

## Confirmation round (revision 1)

I checked commit 2a68b30f, `main.tex` md5 c105cadb1560e628f7ba9ce39844a158; HEAD 07e3e74f has the same file. I compared it as text with the audited version (36780a8d) and read `REVISIONS.md`. I checked the new citations against the arXiv sources of JM21 and CU15 and rebuilt a scratch copy.

### Verdict: **FAIL** (one required fix, C1)

- **Resolved.** F1–F5 are resolved. The corrected Lemma 2.12 and its uses are right. The new credit paragraph, the zero–one law and the verification paragraph are accurate. The build is clean at 18 pages.
- **Remaining problem (§1.2).** Revision 1 adds a parenthetical, prompted by my round-1 suggestion S7, saying that a rectifiability result holds for every measure of linear growth. The adjacent David–Léger clause, unchanged since the first version, makes the same claim. Both are false as stated. C1 fixes them with two exact replacements.

### Required fix

#### C1. §1.2, scope of the rectifiability results (lines 93 and 95, p. 2)

For general measures of linear growth, L²-boundedness does not imply rectifiability:
- Area measure on a square has linear growth, since μ(B(z,r)) ≤ min(πr², 1) ≤ √π r.
- By Schur's test, the Cauchy transform and every T_{k_t} are bounded on its L², because their kernels are O(1/|z|) and so locally integrable in the plane.
- But area measure is not rectifiable.

What CMT20 prove for every measure of linear growth is that L²-boundedness of T_{k_t} implies that of the Cauchy transform (their Theorem 1.2). Their rectifiability statement (Corollary 1.3) is for H¹|_E, and so is their statement (A) of the David–Léger theorem. My S7 was wrong on this point. The line-93 clause was missed by both audits in round 1.

Old (line 93):
```tex
and rectifiability for measures of linear growth (David and L\'eger, see \cite{Leg99})
```
New:
```tex
and rectifiability for $\cH|_E$ with $0<\cH(E)<\infty$ (David and L\'eger, see \cite{Leg99})
```
Old (line 95):
```tex
For $\cH|_E$ with $0<\cH(E)<\infty$ (and, in \cite{CMT20}, for every measure of linear growth), $L^2$-boundedness
```
New:
```tex
For $\cH|_E$ with $0<\cH(E)<\infty$, $L^2$-boundedness
```
Each old text occurs exactly once. With both replacements applied, the scratch copy builds cleanly (3 passes, 18 pages).

Optional: to keep CMT20's general result in a correct form, replace `with some $t_0>0$ \cite{CMT20};` (occurs once) with `with some $t_0>0$ \cite{CMT20}, via the $L^2$-boundedness of $T_C$, which they obtain for every measure of linear growth;`.

### F1–F5, item by item
- **F1 (Lemma 4.1(d)).** Applied verbatim, at line 309 (statement) and line 320 (proof). Resolved.
- **F2 (numerical statements).** Parts (a), at line 116, and (c), at line 658, are verbatim.
  - Part (b), at line 619, is merged with auditor 2's text. It now opens "The computations of Section 10, which are numerical (their error bounds do not include rounding), indicate that …". It continues "They also indicate that the condition is not necessary …" and ends "Nothing else in the paper uses these two statements."
  - Both statements are therefore labelled numerical, and Table 1 now reads "≈ 0 (within the bound)".
  - The merged wording is acceptable. Resolved.
- **F3 (Jaye–Merchán).** Merged with auditor 2's text, with theorem numbers added. I checked it against the arXiv source.
  - "[JM21, Theorem 1.1]" is their principal-value theorem.
  - "[JM21, Theorem 1.5]" is their L² criterion: H¹(supp μ) < ∞, L²-boundedness and vanishing transportation coefficients imply rectifiability. Their §1 counter runs Theorem 1.1, Definitions 1.2–1.3, Corollary 1.4, Theorem 1.5; Theorems A–C are lettered separately.
  - JM credit Huovinen with the positive-lower-density case for all odd k.
  - The bibliography entry is verbatim. Resolved.
- **F4 (Chousionis–Urbański).** Merged with auditor 2's text. I checked it against Sections 3–5 of arXiv:1309.6242.
  - Theorem 4.1 is the OSC criterion for rotation-free systems, with a periodic point in an open set satisfying the strong OSC.
  - Corollary 5.2 says that the kernels with T*1 = ∞ a.e. are open and dense. Strictly, the open-dense statement for the kernels to which the criterion applies is Proposition 5.1, and Corollary 5.2 is its consequence. Acceptable as written.
  - Theorems 3.3, 3.5 and 3.6 have the stated hypotheses. Their class 𝒢_s is exactly the non-zero real kernels Ω(z/|z|)/|z| with Ω real-analytic. "Pieces at distance at least their diameters" is a fair paraphrase of strong separation.
  - The closing sentence ("None of these results decides the L²-boundedness …") is correct. Resolved.
- **F5 (novelty).** Merged into a fuller version: "except for its statement on principal values", plus a paragraph saying which parts are known and from where. It is accurate (see below). Resolved.

### Lemma 2.12 and its uses
- **The corrected lemma is right.** Put a = r_{v′}δ₁ ≤ b = r_vδ₁.
  - (E_v∖E_{v′})∖𝒜 lies in E_v ∩ {|p−y| ≥ b}, and 𝒜∖(E_v∖E_{v′}) lies in E_{v′} ∩ {|p−y| ≥ a}. Each contributes at most c₀/δ₁.
  - ∫_𝒜 is a difference of two one-sided limits of truncations, so it is at most 2T*_k1(p).
- **My round-1 record was wrong on this lemma.** It accepted the old proof's false inclusion 𝒜 ⊂ E_v∖E_{v′} (item 5 of record (3): "Lemma 2.12 c₀/δ₁"). Auditor 2 caught it.
- **Uses.**
  - Lemma 3.1 (line 289) and Remark 6.4 (line 513) now read (M−2c₀/δ₁)/2. Their conclusions are unaffected.
  - Lemma 7.2 (line 532) uses c₀ = 1. This is right, because Lemma 2.12 needs only |k(ζ)| ≤ c₀/|ζ| and |K(ζ)| = 1/|ζ|. It gives 2/δ₁ ≤ 3/δ₁, so the stated bound A₀ ≤ 2Θ + C_osc + 3/δ₁ stands. In record (2), my note "with c₀ = 3" should read c₀ = 1.
  - The other references to Lemma 2.12 (§1.5, Remark 3.2, §11 item 2) do not depend on the constant.

### The new credit paragraph and §11 item 3
- **Zero–one law (§11 item 3).** It is correct.
  - δ₁ is the minimum distance between distinct first-level pieces. So for x ∈ E_j and ε < δ₁, the truncation splits as Ψ^K_j(x) + ε_{L_j}(T_{K,ε/r_j}1(S_j⁻¹x)), by (eq:CV) and K(rLζ) = r⁻¹ε_L(K(ζ)).
  - Hence principal values exist at x if and only if they exist at S_j⁻¹x, so the failure set is shift-invariant. It is measurable, because μ gives no mass to circles.
  - Ergodicity of the Bernoulli shift gives measure 0 or 1.
  - Positive measure comes from the Huovinen theorem quoted in §1: μ is AD-regular and, by Lemma 2.13, not rectifiable.
- **Credit paragraph.**
  - "For every G" claims more than Theorem A's finite-G clause, and §11 item 3 justifies it.
  - "What is new … is the L²-unboundedness and, for finite G, the divergence of sup_ε|T_{K,ε}1| a.e." is consistent with CU15. Their Theorem 4.1 needs a witness, and their Theorem 3.5 is an L^∞ statement.
- **Descriptions.**
  - Huovinen: Huo01 is unchanged and was checked in round 1; Huo97 is the thesis quoted in §1.
  - Jaye–Merchán and Chousionis–Urbański: as above.
  - Chousionis–Mattila: the S1 wording matches their Remark 2.5.
  - David: unchanged, and consistent with the secondary sources listed under S6.
  - The only inaccurate description is the one fixed by C1.
- **Verification paragraph (R9).** It matches the records.
  - Blind B's status table records S1 (Proposition C) as proved, and S5 (Proposition D) as proved for SSC self-similar subsets.
  - For Theorem A it records special cases: hull angle ≤ π/3, the four-corner and hexagonal sets (computer-assisted), and one irrational-rotation example. For Theorem B it records rotation-free k_t with t ∉ (−1, 0).
  - B2 reached level 3. Its §8, steps 2–4, reruns the cone argument with homothety words only (W₀₀), which covers the homothety witness of Theorem A.

### Other applied suggestions
- The abstract wording (S5) is correct.
- Remark 3.2's fourth change and the arXiv-numbering notes (S2) are correct.
- In the proof of Proposition D, the renaming y → q is complete, and "together with Lemma 2.11 (or Lemma 3.1 alone)" is in place (S3, S4).
- Table 1 (S8) is correct.
- Lemma 4.2's 6ρ_Q (S9) holds: with ρ_Q = sup_{z∈Q}|z−v_J|, the bound is (2ρ_Q/R²)(3/R).
- §1.4 now writes G̃_J as an integral over 𝒞_J^ext. This matches the definition in §4 (line 325).
- §11 item 2's "for fixed points lying in the open set" matches CU's hypothesis.

### Nothing else changed
- `git diff 36780a8d 2a68b30f -- paper/ad-regular-zbar-kernel/main.tex` has 24 hunks. Every one is at a location listed in `REVISIONS.md` (R1–R9 and the applied suggestions).
- No other line changed. The author line, the acknowledgment and the other bibliography entries are as audited.
- All 24 bibliography entries are cited, and no citation is undefined.

### Rebuild
- `main.tex` was copied to `/tmp/n053_paper_audit1/build_rev1/` and built with 3 passes of pdfLaTeX under `nice -n 10 timeout 600`. All passes exited with 0.
- The log is clean: no warnings, no overfull or underfull boxes, no undefined references.
- pdfinfo reports 18 pages and Author "Curated by Paata Ivanisvili".
- The shipped `main.pdf` was not compared with anything.

## Confirmation round 2 (revision 2)

I checked commit 151eb9fa (`main.tex` md5 7b87984ead8abd55cd5768cb7e6e0ca5) against revision 1 (2a68b30f), as text only.

### Verdict: **PASS**

- **C1 is resolved.**
  - The David–Léger clause now reads "rectifiability for $\cH|_E$ with $0<\cH(E)<\infty$".
  - The parenthetical in line 95 is gone.
  - The optional CMT20 clause was added and is accurate. CMT20's Theorem 1.2 derives the L²-boundedness of T_C from that of T_{k_t} for every measure of linear growth, and their Corollary 1.3 then gives rectifiability for H¹|_E.
  - The only other occurrence of "linear growth" (line 82, on the meaning of boundedness) is unchanged and correct.
- **Nothing else changed.**
  - `git diff 2a68b30f 151eb9fa -- paper/ad-regular-zbar-kernel/main.tex` changes two lines, 91 and 95.
  - Applying C1's two replacements and the optional one to the revision-1 file, by exact string replacement, reproduces the revision-2 file byte for byte.
  - C1 gave line 93 for the David–Léger clause, but it is at line 91. This does not affect the replacement.
- **Rebuild.**
  - `main.tex` was copied to `/tmp/n053_paper_audit1/build_rev2/` and built with 3 passes of pdfLaTeX under `nice -n 10 timeout 600`. All passes exited with 0.
  - The log has no warnings, no overfull or underfull boxes and no undefined references.
  - pdfinfo reports 18 pages and Author "Curated by Paata Ivanisvili".
  - The shipped `main.pdf` was not compared with anything.
