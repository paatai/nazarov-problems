# Paper audit 2, version 8 — `paper/reflectionless-products/`

Curated by Paata Ivanisvili

**Audited files**

- `main.tex`, md5 `c2aa5bf7b15e9ca65f338ca1a5cf8ab4` (3,283 lines, 526,308 bytes). The working tree equals commit `1ab47ed2`.
- `main.pdf`, md5 `29727609c0fdf8047ec036c6fef87afa` (96 pages, 1,169,360 bytes). Equal to commit `1ab47ed2`.
- `STATUS.md`, section "Version 8" (lines 1–211; file md5 `c2ce59b29e78617932086e85d0a1c9dd`, equal to commit `1ab47ed2`).
- `code/` at commit `1ab47ed2`: 113 tracked files. The 23 files new in version 8 are those cited in item (s):
  - `qmin.py`, `pot.py` and their outputs;
  - `check_JB_JD.py`, `finite_levels.py`, `check_JE.py`, `check_field_energy.py` and their outputs;
  - `rearr_min.py` and its three logs.

**Compared with**

- v7 FINAL: commit `386705d0`, `main.tex` md5 `dba85253df4256a2d16c12f68c498253` (3,045 lines), taken from git. The v7 → v8 diff is
  254 lines inserted and 16 deleted.
- The verified record in `targets/reflectionless-products/`. Every md5 equals the one recorded in `STATUS.md`.
  - `AUDIT.md`, md5 `05b77873a0866aeaaadfba50c3bb75c8` ("Coordinator's verdict, tenth pass").
  - `constructor_J.md`, `b1d23aa0799102b6bb94d8327c591ea1`.
  - `audit_hostile_J.md`, `1e41393fd6fff713b16b6b2192ac694d`.
  - `blind_statements_J.md`, `c80bf84470c4d703e0ae51e0424a726a`.
  - `blind_reconstruction_J.md`, `91fcfd3b95397113421fbafb6721e59f`.
  - `NOTE.md`, `f966b23291f9b325723732e5d2f38257`.
- `targets/ROLES.md`, md5 `75d172d33b685f923181b853a76e43d5`.

**Scripts**

- `code_audit2_v8/check_fixes.py` (md5 `dabc7be151cd8f7de3ae1f5d7d860647`). Its output is
  `code_audit2_v8/check_fixes_output.txt` (md5 `a80318d859729623835f41179b38b2bc`; deterministic, run twice, about 8 s). The script:
  - checks that each Old string below occurs exactly once in `main.tex`, on the stated line, and each New string zero times;
  - builds `main.tex` as is, and a copy with all six fixes applied, each in a fresh temporary directory (four pdflatex passes,
    `SOURCE_DATE_EPOCH=1796791200`, `FORCE_SOURCE_DATE=1`);
  - reads the numbers quoted in Remark 15.15 and item (s) off the stored outputs in `code/`.
- There is no new numerical computation. No stored script was rerun; their outputs were read.

**Independence and hygiene**

- The other auditor's report and folder were not opened.
- No git write command was run.
- Files written:
  - this report;
  - `code_audit2_v8/check_fixes.py`;
  - `code_audit2_v8/check_fixes_output.txt`.
- Scratch files are in `/tmp` only.
- Owner directive respected: no constant was pursued.

## Verdict: PASS WITH FIXES

The new mathematics is correct as written. This covers Section 15, the proofs of Theorems ND and PS, and the † results of §15.4.
No fatal, serious or moderate issue was found. The bibliography entries [NVY], [SS], [SY] and [Ve] are accurate. The formalities
are in order. The clean rebuild reproduces the committed PDF byte for byte (96 pages, 0 errors, 0 warnings, no bad boxes).

Six required fixes, all minor and all wording:

- F1–F3 are consistency fixes after (NS) was moved under (H1). One sentence of Section 14 still describes (NS) "with or without
  (H1)" (F1). The abstract narrows the open question (H1-loc) from the set A′ to the set A″ (F2). §16.1's statement of what would
  answer the remaining question after Problem mixed holds only under a loose reading of that question (F3).
- F4–F6 correct the description of stored numerical outputs. Under the usual reading, the direction of the gap trend is stated
  backwards (F4, F5). One claim of reproduction refers to values that the cited files do not contain (F6).

All six replacements were applied to a copy and built cleanly: 0 errors, 0 warnings, no overfull or underfull boxes, no undefined
references, no '??', 96 pages (`check_fixes_output.txt`, §3).

## Required fixes

Line numbers refer to `main.tex` md5 `c2aa5bf7…`. Each Old string occurs exactly once (`check_fixes_output.txt`, §2).

### F1. Line 2824 (after Lemma 14.26 `lem:Asecond`): (NS) is no longer stated "with or without (H1)"

Old:
```
So, by Corollary~\ref{cor:structureH1free}, the statement (NS) of \S\ref{subsec:problems} is equivalent to $\nu(A'')=0$, with or without \eqref{eq:H1}.
```
New:
```
So, by Corollary~\ref{cor:structureH1free}, with or without \eqref{eq:H1}, $\nu=\sum_{a\in A}\nu(\{a\})\delta_a+\rho\one_{\operatorname{int}S}\dd t$, with $\rho$ as there, if and only if $\nu(A'')=0$; the statement (NS) of \S\ref{subsec:problems} asserts this for every $\nu$ that satisfies \eqref{eq:H1}.
```
Reason:
- The sentence is unchanged from v7, where (NS) asserted ν(A″) = 0 for every k-reflectionless ν (v7 line 2814).
- In v8, (NS) assumes (H1) (line 3037), and without (H1) it is false (Theorem ND).
- So "the statement (NS) … with or without (H1)" now contradicts the formulation of (NS) and the change this version makes.
- The content that holds with or without (H1) is the equivalence of the decomposition with ν(A″) = 0. It follows from Corollary
  `cor:structureH1free` together with the lemma just proved: ν|_{A′} has no atoms, and ν(A′) = ν(A″).
- The New text states that equivalence and puts (NS) under (H1), as in line 3039 ("By † Corollary …, (NS) is equivalent to …").

### F2. Line 65 (abstract): keep the scope of (H1-loc)

Old:
```
and whether the local integrability condition can fail near these hyperplanes remain open.
```
New:
```
and whether the local integrability condition can fail near the hyperplanes at which weighted hyperplanes accumulate remain open.
```
Reason:
- In v8, "these hyperplanes" refers to "the hyperplanes at which weighted hyperplanes accumulate from both sides", that is, to A″.
- The open statement (H1-loc) in §16.1 (line 3043) is for every x ∈ A′, as in v7 (v7 line 2820). The other descriptions of it in
  the paper also concern A′, for example §1.12 (line 607): "whether (H1) can fail near an accumulation point of atoms".
- No v8 result narrows (H1-loc) to A″. The New text is the wording of the v7 abstract.

### F3. Line 3047 (§16.1): what a measure of Theorem ND would answer

Old:
```
or can be singular, which would answer the remaining question after Problem~\ref{prob:mixed}.
```
New:
```
or can have a nonzero singular continuous part; one whose non-atomic part has nonzero absolutely continuous and singular continuous parts would answer the remaining question after Problem~\ref{prob:mixed}.
```
Reason:
- The remaining question after Problem `prob:mixed` (line 3078) is "whether there are examples whose singular part is not purely
  atomic". In that paragraph, "examples" are mixed examples, meaning nonzero absolutely continuous and nonzero singular parts.
- If the non-atomic part of a measure of Theorem ND is singular, the measure is purely singular (atoms plus a singular continuous
  part). It is then not a mixed example and does not answer that question.
- Old's dichotomy "absolutely continuous … or can be singular" also omits the case of a non-atomic part with both components.
- The record reads the question loosely, as any k-reflectionless measure with a singular continuous part (`constructor_J.md`,
  §10, O1). Under that reading Old is correct, and the coordinator may downgrade F3 to optional.
- The New text is exhaustive and correct under either reading of "examples". It does not change the v7 question at line 3078.

### F4. Line 3014 (Remark 15.15 `rem:NDnum`): direction of the gap trend

Old:
```
and gaps next to the heavy atoms that decrease with the weight.
```
New:
```
and gaps next to the heavy atoms that increase with the weight.
```
Reason:
- In every run of `rearr_min_run0.log`, `rearr_min_run_a.log` and `rearr_min_run_b.log`, the mean gap is larger next to the heavier
  atom. For example, at n = 400, β = 0.5, L = 4, the mean gaps are:

  | heavy-atom weight | mean gap |
  |---|---|
  | 0.2 | 0.04821 |
  | 0.1 | 0.02481 |
  | 0.05 | 0.01305 |
  | 0.025 | 0.007122 |

  The monotonicity is checked in `check_fixes_output.txt`, §4, last line. The logs also print the ratio gap/weight, which lies
  between 0.241 and 0.355 in all runs.
- "Decrease with the weight" means, in the usual reading, a decreasing function of the weight, which is the opposite.

### F5. Line 3168 (item (s)): the same trend

Old:
```
between $0.0071$ and $0.071$, decreasing with the weight.
```
New:
```
between $0.0071$ and $0.071$, increasing with the weight.
```
Reason: as for F4. The range 0.0071 to 0.071 is correct (0.00712 to 0.0711).

### F6. Line 3168 (item (s)): what the independent finite-level runs reproduce

Old:
```
which reproduce the lengths and densities above)
```
New:
```
which reproduce the slab lengths and maximal densities of the outputs of \texttt{qmin.py} at the levels they compute, $L\le5$ for $\beta=0.5$ and $L\le4$ for $\beta=0.3,0.8$)
```
Reason:
- "The lengths and densities above" are 0.5436, 0.5702, 0.6115 and 0.981, 0.964, 0.932. They belong to L = 6 (β = 0.3, 0.8) and
  L = 7 (β = 0.5).
- `finite_levels_b05.txt` stops at L = 5, and `finite_levels_b03_b08.txt` stops at L = 4.
- At β = 0.8, L = 4, the maximal density is 0.9340, not 0.932.
- At the levels these files do compute, they reproduce the `qmin.py` lengths exactly and the maximal densities to the printed
  digits (within 6·10^{-4}). See `check_fixes_output.txt`, §4.

## Optional suggestions

- **O1, line 571 (§1.10, second example).** "plus one atom in each component of $\R\setminus C$, with weights that are $1$-periodic
  and summable over a period". For ν⋆ to be 1-periodic, the positions must be 1-periodic too. Suggest "plus one atom in each
  component of $\R\setminus C$, at $1$-periodic positions and with weights that are $1$-periodic and summable over a period". The
  proof in §15.3 has this ("$x_{I+1}=x_I+1$", Remark 15.9).
- **O2, line 2969 (Remark 15.9 `rem:quantile`).** The remark assumes $|C\cap[0,1)|>0$, but its last sentence treats Lebesgue-null
  C. Suggest "For Lebesgue-null uncountable $C$," → "If instead $C$ is uncountable and Lebesgue-null (the construction above applies
  without change),".
- **O3, line 604 (§1.11, description of [SY]).**
  - Current: "whose spectrum is a homogeneous Cantor set of positive length".
  - [SY] treats homogeneous spectra in Carleson's sense in general: the title says "homogeneous spectrum", and finite unions of
    intervals are included.
  - Suggest "whose spectrum is a homogeneous set, for example a Cantor set of positive length". The point of the comparison is
    unaffected.
- **O4, lines 607 and 3039.** "The eighth version constructs, without \eqref{eq:H1}, periodic …" and "Without \eqref{eq:H1}, the
  measures of Theorem~\ref{thm:ND} realize …" can be misread as saying that these measures fail (H1), which is open. Suggest
  "without assuming \eqref{eq:H1}" and "Without assuming \eqref{eq:H1}".
- **O5, line 3014 (Remark 15.15).** "The audit reproduced these computations with programs of its own" could add "for $L\le5$
  ($\beta=0.5$) and $L\le4$ ($\beta=0.3,0.8$)", as in F6.
- **O6, the bound "4·10^{-12}" (lines 622 and 3014) and "3.5·10^{-12}" (line 3168).** Both are correct: the stored maximum of
  |A−B| + |B−C| is 3.50·10^{-12}. One value could be used throughout.

## Checks performed

### 1. Section 15 and the proofs of Theorems ND and PS (referee-level reading)

The whole of Section 15 (lines 2834–3016) was read as a self-contained argument, together with the statements in §1.10
(lines 553–584).

- **Periodic potential (Lemma 15.1 `lem:potential`).**
  - Checked: 𝒱 = f(|z|) + Σ_{m≥1} h_m with f(r) = −r^{1−β}/(1−β). The Taylor bound |h_m(z)| ≤ βz²(m/2)^{−1−β} gives absolute and
    locally uniform convergence.
  - Checked: 𝒱′ = −Φ₁ off ℤ, via |k(z+m) + k(z−m)| ≤ 2β|z|(m/2)^{−1−β}.
  - Checked: 𝒱 − f(|·|) is C¹ on (−1, 1), as used in Lemma 15.7.
  - Checked: periodicity (‡). 𝒱(·+1) − 𝒱 has zero derivative off ℤ and vanishes at −½ by evenness.
  - Checked: the bound (15.2), |Φ^{(n)}|, |Φ₁| ≤ 2|z|_ℤ^{−β} + C₀ with C₀ = 1 + βζ(1+β), uniform in n. It follows from the
    explicit sum on (0, 1): the brackets are at most βm^{−1−β} and the last term is at most 1.
  - Checked: strict convexity on [0, 1], since 𝒱″ = −Φ₁′ > 0.
- **Periodic criterion (Lemma 15.4 `lem:periodiccrit`).** Π_ν(G) = 0 for all periodic Lipschitz G gives ℓ_ν(g) = 0 for every
  g ∈ Lip₀ with ∫g dν = 0, without (H1).
  - Step 1: the tail ∫_{ℝ∖J_N} k(gν) dν tends to 0. Lemma `lem:local`(b) with J = J_{N₀} gives the domination.
  - Step 2 (the ‡ count), checked term by term. Group by m = i − j.
    - For |m| ≤ M_N = N − R₁ − 1, the admissible j and j + m both cover [−R₁−1, R₁], so the j-sum is exactly G(y) − G(x).
    - For |m| ≥ N + R₁, no admissible j meets [−R₁, R₁−1], so the sum vanishes.
    - For M_N < |m| < N + R₁ there are 4R₁ values of m, each with sum at most 4R₁‖g‖_∞ and |k| ≤ (M_N − 1)^{−β}. Hence the error
      is O(R₁²‖g‖_∞ν(C₀)²(M_N−1)^{−β}).
  - Step 3: dominated convergence with the uniform bound L_G(2 + C₀).
  - The constant c of the definition never enters: Π_ν involves only the differences G(x) − G(y), and the test functions have
    ∫g dν = 0.
  - Restricted growth comes from Lemma `lem:periodic`(v).
- **Rearrangements and existence (Lemma 15.5 `lem:rearr`).**
  - (a)–(c) were checked: periodicity, T^{-1}(Q) a half-open interval of length 1, the transfer identity, and J_q an interval of
    diameter < 1.
  - Existence: normalize by T_n(0) = 0, which gives |T_n(x)| ≤ |x| + 1. Helly's theorem and a diagonal argument give convergence
    at every point, and the limit lies in 𝒯. 𝒱 is continuous and bounded, so dominated convergence gives the convergence of the
    energy.
  - The energy is invariant under translation: 𝓘(T + c) = 𝓘(T).
- **First variation (Proposition 15.6 `prop:minrefl`).**
  - Admissibility: for |ε| < 1/(2L), φ_ε ∘ T ∈ 𝒯, for both signs of ε.
  - Domination: |h| ≤ L|z|_ℤ forces |ζ|_ℤ ≥ |z|_ℤ/2 on the segment. Hence |𝒱(z+εh) − 𝒱(z)|/|ε| ≤ L(2^{1+β}|z|_ℤ^{1−β} + C₀|z|_ℤ)
    ≤ L(2^{1+β} + C₀). This bound justifies differentiation under the integral despite the singularity of Φ₁.
  - Diagonal pairs (z ∈ ℤ) give h = 0.
  - Result: e′(0) = −½Π_ν(G) = 0.
- **No merging (Lemma 15.7 `lem:nomerge`).**
  - IP* applies to the minimizer, which is k-reflectionless and nonzero, and gives η ∈ (0, ¼) with ν((q−η, q+η) ∖ {q}) = 0.
  - The modification T̃ changes T only on a ν⋆-null set, so T̃ ∈ 𝒯, T̃_#ν⋆ = ν and 𝓘(T̃) = 𝓘(T).
  - Checked the step |w − T̃(y)|_ℤ ≥ η/2 for y ∈ R and |w − q| ≤ η/2, which the paper states without detail. A point y ∈ R lies on
    one side of J_q in Q, and y ± 1 lies on the other side. So T̃(y) ∈ [q−1+η, q−η] ∪ [q+η, q+1−η].
  - The competitor T_δ lies in 𝒯 for 0 < δ < η/2.
  - Gain: the pairs in D×U and U×D together give w₁w₂[𝒱(2δ) − 𝒱(0)] = −w₁w₂(2δ)^{1−β}/(1−β) + O(δ). The ½ of the energy
    cancels against the two orders of each pair.
  - Unchanged terms: the pairs in R×R, D×D and U×U.
  - Cost: the pairs in J_q×R and R×J_q give at most (w₁ + w₂)M(2^{1+β}η^{−β} + C₀)δ.
  - η is fixed by IP* before δ is chosen, and all constants depend only on η, M, w₁, w₂ and β. So the estimate is uniform as
    δ → 0.
- **Structure (proof of Theorem ND (i)–(v) and Lemma 15.8 `lem:countable`).**
  - (ii): the atoms of ν are exactly the images of the atoms of ν⋆, with the same weights. Both directions use Lemma 15.7.
  - (iii): ν_na = T_#(ν⋆)_na, since Lemma 15.7 gives (ν⋆)_na(J_q) = 0. Its mass per period is that of (ν⋆)_na.
  - (iv): atoms are isolated in S by IP*. Every x ∈ S is a limit of atoms, by (★) applied to the interval T^{-1}(U), then (ii).
    Hence S = Ā and int S = ∅.
  - (v): ν_na is carried by S ∖ A = A′, hence by A″, since A′ ∖ A″ is countable by Lemma 15.8, which is repeated without marker.
    A″ ∩ A = ∅ by IP*.
  - A″ is a Borel set (hostile C1).
  - (★) is used only in (iv) and (v), and (ν⋆)_na ≠ 0 only in (iii) and (v), as stated.
  - Both examples of §1.10 satisfy (★), by the argument after the proof.
- **ℝ^d.** The product m_{d−1}⊗ν is reflectionless for the s-Riesz transform by Theorem A. Checked the description of the support
  and of the hyperplanes over A and over A″.
- **Theorem PS.**
  - ν⋆ = m₁ + bΣδ_{n+1/2}. Theorem ND (i)–(iii) is used, which does not need (★).
  - IP* isolates p and p + 1.
  - Theorem T*(iii) excludes a bounded gap with endpoints in K that are not atoms, so K = [a₁, b₁] with a₁ < b₁.
  - Corollary AC* gives the continuous positive density.
  - (H1) comes from Proposition FE, because the atoms form a locally finite set (A′ = ∅). This is unmarked, as in §1.13.
- **† results of §15.4.** Remark 15.9, Lemma 15.10 (uniqueness, ‡ transcription), Theorem 15.11 (several slabs, ‡ transcription),
  Theorem 15.12 and the paragraph after it, Remark 15.13 and Remark 15.14 (‡ argument) were read and found correct.
  - Theorem 15.12: the nondegenerate weighted Hessian and the global description of Z over the configurations in U (hostile F3).
  - Remark 15.13: finitely many slabs per period (hostile F4).
  - Remark 4.4(b) (line 980) points correctly to Theorem 15.12.

### 2. Consistency after the change

- **Statements under (H1).** (NS) and the decomposition into isolated atoms plus a density on int S are stated only under (H1)
  at:
  - the abstract (line 65; see F2);
  - §1.1 (line 84);
  - §1.8 (line 482: "without (H1), ν(A′) can be positive");
  - §§1.10–1.14 (lines 553–627);
  - §16 (lines 3019, 3037, 3039, 3047, 3078).
- **Exception.** Line 2824 (F1) is the one place left over from v7 that still describes (NS) "with or without (H1)".
- **No v7 (H1)-free statement is contradicted.**
  - Corollary `cor:structureH1free` keeps ν|_{A′} and is consistent with Theorem ND. The paper says so (line 3039) and never calls
    it false (hostile F5).
  - Corollary `cor:perfectH1free` and the §1.9 list are compatible with ν(A″) > 0.
- **Answered v7 question.** The v7 abstract question is stated as answered (line 571). The v7 form of (NS) is stated as false
  without (H1), and open under (H1) (lines 571, 3039).
- **(H1-loc)** is unchanged from v7 (line 3043, for x ∈ A′).
- **Theorem ND questions.** The two open questions about the measures of Theorem ND (line 3047) are open in the record:
  `constructor_J.md` §10, O1 (absolute continuity) and O2 ((H1) near A′). `audit_hostile_J.md` marks them "correctly labelled
  open". See F3 for the wording.

### 3. Markers and the record

- **Paper against the tenth-pass verdict.** §1.13 (line 622) agrees with `AUDIT.md`, "Coordinator's verdict, tenth pass".
  - Both checks: Theorem ND, its consequence in ℝ^d, and Theorem PS.
  - Audit only (†): Remark 15.9, Lemma 15.10, Theorems 15.11 and 15.12 with the paragraph after it, and Remarks 15.13 and 15.14.
  - Added in writing (‡): the Step-2 count, the periodicity of 𝒱, the two transcriptions and the argument of Remark 15.14.
- **Markers in the text.** They are placed on exactly these items:
  - in Section 15: † at lines 2966, 2969, 2975, 2983, 2996, 3003, 3006 and 3010; ‡ at 2849, 2879, 2979, 2987 and 3010;
    [numerical] at 3014;
  - in their uses in §1.10 (line 583), §16 (lines 3047, 3078, 3144) and Remark 4.4(b) (line 980).
- **Inputs of the blind reconstruction.** Its inputs named in line 622 carry no marker and do not assume (H1): Lemma `lem:local`(b),
  Φ₁, Theorems IP* and T*(iii), and Corollary AC*.
- **Hostile-audit fixes.** F1–F5 and C1–C2 of `audit_hostile_J.md` are applied as line 622 says:
  - F1: IP* in Remark 15.9;
  - F2: credits after Theorem 15.12 and in §1.11;
  - F3: "over the configurations in U";
  - F4: finitely many slabs;
  - F5: line 3039;
  - C1: A″ Borel;
  - C2: K-dependence in Remark 15.15.
- **Eighth and ninth passes.** They are mentioned once (line 610: not audited, not used). No statement or file of theirs is used.
  No internal file names appear in the paper.

### 4. Bibliography

All data were checked against the publishers' DOI metadata (resolved through doi.org) and the arXiv listing.

| Entry | Checked data | Agreement |
|---|---|---|
| [Ve] | W. J. Ventevogel, "On the configuration of a one-dimensional system of interacting particles with minimum potential energy per particle", Physica A 92 (1978), no. 3–4, 343–361, doi 10.1016/0378-4371(78)90136-X | all fields |
| [SS] | E. Sandier and S. Serfaty, "1D log gases and the renormalized energy: crystallization at vanishing temperature", Probab. Theory Related Fields 162 (2015), no. 3–4, 795–846, doi 10.1007/s00440-014-0585-5 | all fields |
| [SY] | M. Sodin and P. Yuditskii, "Almost periodic Jacobi matrices with homogeneous spectrum, infinite dimensional Jacobi inversion, and Hardy spaces of character-automorphic functions", J. Geom. Anal. 7 (1997), no. 3, 387–435, doi 10.1007/BF02921627 | all fields |
| [NVY] | F. Nazarov, A. Volberg and P. Yuditskii, "Reflectionless measures with a point mass and singular continuous component", arXiv:0711.0948, submitted 2007-11-06 | all fields |

- **[SS], Proposition 4.3.** In the published version, Proposition 4.3 is "Minimization in the periodic case", the convexity
  argument for the lattice. It is Proposition 2.3 in the arXiv preprint arXiv:1303.2968, which explains the "Prop. 2.3" of the hostile audit. The
  paper's citation is correct.
- **[NVY], title.** The arXiv listing title is used, which is correct. The preprint's own first page reads "Reflectionless measures
  with singular components"; no change needed.
- **§1.11 descriptions.** The description of [NVY] (weakly reflectionless, a point mass and a singular continuous component) agrees
  with its abstract and introduction. For [SY], see O3.
- **No invented data** was found.

### 5. Formalities

- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 58) and `pdfauthor={Curated by Paata Ivanisvili}`
  (line 5). pdfinfo shows "Author: Curated by Paata Ivanisvili", and Creator and Producer are empty.
- **Acknowledgment.** The prescribed acknowledgment sentence occurs exactly once, in the Acknowledgments (line 3172). The two
  names in it occur nowhere else.
- **Forbidden names.** A case-insensitive search found no other company, AI or product names, and no e-mail addresses or
  affiliations. The only hits are "passages", "Mathematical", the publisher "Cambridge University Press" and the NIST DLMF reference.
- **URLs.** There are 26, all `https://doi.org/`.
- **Clean rebuild.**
  - Setup: four pdflatex passes in a fresh `/tmp` directory, with `SOURCE_DATE_EPOCH=1796791200` and `FORCE_SOURCE_DATE=1`. Done
    once by hand and once more by the script.
  - Result: every pass exits 0. The final log has 0 errors, 0 LaTeX/package/class warnings, 0 overfull and 0 underfull boxes, and
    no undefined references. There is no '??' in the text, and the PDF has 96 pages.
  - The PDF md5 is `29727609c0fdf8047ec036c6fef87afa`, equal to the committed `main.pdf`.

### 6. Numerics (stored outputs only)

Every number in Remark 15.15 and item (s) was read off the stored outputs (`check_fixes_output.txt`, §4).

- **Residual fields at the particles.** 31 runs. The maximum is 5.0·10^{-7}, and 22 runs lie in [10^{-11}, 10^{-9}).
- **Slab lengths and maximal densities.** |S| = 0.5436, 0.5702, 0.6115 and maximal density 0.981, 0.964, 0.932 for (β, L) = (0.3, 6),
  (0.5, 7) and (0.8, 6). The lengths are nearly constant over the last levels.
- **Punctured energies** (`pot_b05.txt`, `pot_b08.txt`).
  - At L = 6: 2.0786 and 4.1290.
  - Increments, β = 0.5: 0.132, 0.084, 0.054, 0.035, 0.024.
  - Increments, β = 0.8: 0.389, 0.307, 0.243, 0.198, 0.165.
  - Both files contain the floating-point warning mentioned in item (s).
- **K-dependence** (`check_field_energy_b05.txt`). The K = 20 minus K = 10 differences are 0.141 at L = 1 and 0.023 at L = 5, as
  stated ("0.14 to 0.02").
- **`check_JB_JD.txt`.**
  - max |A−B| = 1.7·10^{-13} and max |B−C| = 3.5·10^{-12}, so |A−C| ≤ 3.50·10^{-12}.
  - The closed form of 𝒱 agrees with the series to 10^{-10}.
  - Periodicity and evenness hold to 3·10^{-16}.
  - The script evaluates the Hurwitz zeta function with an arbitrary-precision library at 30 digits ("partly in extended
    precision").
- **Rearrangement runs** (`rearr_min` logs).
  - 8 runs with n ∈ {200, 400, 800}, L ∈ {1, 3, 4} and β ∈ {0.3, 0.5, 0.7}. Heavy-atom weights are 0.4·2^{−l}.
  - The maximal residual field is 1.59·10^{-8}.
  - The mean gaps run from 0.0071 to 0.0711 and increase with the weight (F4, F5).
- **Independent finite-level runs.** See F6.
- **"Seven scripts."** Correct.
- **Provenance.** The 23 new files in `code/` are byte-identical (cmp) to their origins:
  - `targets/reflectionless-products/code_J/` (qmin, pot and the run and pot outputs);
  - `code_hostile_J/` (the four audit scripts and their outputs);
  - `code_blind_J/` (`rearr_min.py`; the logs `run0.log`, `run_a.log` and `run_b.log` are stored as `rearr_min_*.log`).

## Confirmation of revision 1

**Checked files**

- Revision 1 is commit `70931b24`.
- `main.tex`, md5 `120da43e1c13a64baec3fbc57989d51e`. `main.pdf`, md5 `8432fafd3b58da2edcd70af9f147d24b`, 96 pages.
- Both equal the commit, and both were compared with the pre-revision commit `1ab47ed2` (`main.tex` md5 `c2aa5bf7…`).
- `STATUS.md`, section "Version 8, revision 1", was read.
- The other auditor's report was not opened. No git write command was run. Scratch files are in `/tmp` only.

**Verdict: PASS.** No remaining fix.

### (a) Required fixes F1–F6

All six are applied verbatim.

- In the revised `main.tex`, each Old string occurs zero times and each New string exactly once, on its stated line:
  - F1: line 2824;
  - F2: line 65;
  - F3: line 3047;
  - F4: line 3014;
  - F5 and F6: line 3168.
- Applying F1–F6 to the pre-revision file reproduces the revised file everywhere except lines 622 and 2879. Those two lines carry
  the other four replacements. Line numbering is unchanged.

### (b) The other four replacements

None introduces an error or an overclaim.

- **§1.13, the blind's packet (line 622).** "the audit record up to the ninth pass, with the summaries of the unaudited eighth and
  ninth passes but none of their write-ups" matches the record:
  - `blind_reconstruction_J.md`, "Files read": `blind_statements_J.md`, `ROLES.md`, `NOTE.md`, `AUDIT_upto_pass9.md` and
    `paper_v7_main.tex`. These are the five items the paper lists.
  - `AUDIT.md`, lines 344–345: "isolated packet … with the audit record through the ninth pass, NOTE, the paper v7, ROLES".
  - The eighth- and ninth-pass entries of `AUDIT.md` (lines 315–334) are summaries marked UNAUDITED.
  - The blind's Remark 8(f) says it consulted no write-up of those passes, none was in the packet, and its route differs from the
    ninth-pass route.
  - So line 610 ("nothing from them is used in this paper") stays true.
- **§1.13, Theorem A among the blind's black boxes "for the statement in $\R^d$" (line 622).**
  - This matches the blind's list of black boxes: "Theorem A (reduction) for the statement in ℝ^d".
  - Theorem A (line 132) has no (H1) hypothesis and no marker; it is first pass, confirmed by both checks.
  - So "none of which assumes (H1) or carries a marker" remains true.
- **§1.13, the description of hostile fix F4 (line 622).** It matches `audit_hostile_J.md`, F4.
  - Let C have n points per period. For Q ∈ 𝒦_C^♭, ν_Q has n distinct atoms per period, with weights the hole lengths, in a fixed
    cyclic order.
  - By Theorem 15.12 with P = 1, the k-reflectionless ones form one translation orbit. That orbit contains a minimizer, by
    Proposition 15.6 and Theorem ND(ii).
  - So "where it is Theorem~\ref{thm:discreteunique}" is accurate.
  - Remark 15.13 claims no uniqueness for the finite levels, as the sentence says.
- **Lemma 15.4, Step 2: the exact Λ_m (line 2879).**
  - The pairs with −N ≤ i, j ≤ N−1 and i − j = m are those with −N ≤ j ≤ N−1 and −N−m ≤ j ≤ N−1−m. Hence
    Λ_m = [−N+max(0,−m), N−1−max(0,m)] exactly.
  - Λ_m + m = [−N+max(0,m), N−1−max(0,−m)]. Both Λ_m and Λ_m + m contain [−N+|m|, N−1−|m|].
  - For |m| ≤ M_N = N−R₁−1 this interval contains [−R₁−1, R₁] ⊇ [−R₁, R₁−1], so the j-sum is exactly G(y) − G(x).
  - For m ≥ N+R₁: Λ_m ⊂ [−N, −R₁−1] and Λ_m + m ⊂ [R₁, N−1]. The case m ≤ −(N+R₁) is symmetric. So the sum vanishes, as stated.
  - The middle range |m| ∈ [N−R₁, N+R₁−1] has 4R₁ values (< 4R₁+2). Each sum is at most 4R₁‖g‖_∞, and |x−y+m| > M_N.
  - The argument is unchanged and correct. The ‡ marker is in place, and the formula renders correctly.

### (c) Clean build

- Setup: four pdflatex passes in a fresh `/tmp` directory with `SOURCE_DATE_EPOCH=1796791200` and `FORCE_SOURCE_DATE=1`.
- Result: every pass exits 0. 0 errors, 0 LaTeX/package/class warnings, 0 overfull and 0 underfull boxes, no undefined references,
  and no '??' in the text. 96 pages.
- The PDF md5 is `8432fafd3b58da2edcd70af9f147d24b`, equal to the committed `main.pdf`.
- Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- The prescribed acknowledgment sentence occurs once. All URLs are doi.org.
- The author line occurs 4 times, the same as before the revision: `pdfauthor`, `\author`, and two citations of the project's own
  papers.
