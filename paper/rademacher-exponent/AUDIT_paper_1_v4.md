# Paper audit 1, version 4: rademacher-exponent (N080)

Paper auditor 1, working independently (no other auditor's report was read). Audited object:

- `main.tex` md5 476d5ab6102ef45c30eaa61ea6ff078d (source commit f5a82066), 1928 lines;
- `main.pdf` md5 207eeea86794658c910d9226ebb2711d, 47 pp.;
- `code/check_v4.py` md5 e698baeb1699e63c2ea3fd77148892b5, `code/check_v4.txt` md5 bc62ef49c1e73f3f356df0197466ba3b.

Read: `STATUS.md` (version-4 section), `targets/rademacher-exponent/AUDIT.md` ("Fourth pass" and its verdict),
`constructor_D.md`, `audit_hostile_D.md`, `blind_reconstruction_D.md`, the `code_D/` scripts and outputs, and
`main.tex` in full. I also diffed against version 3 (`git show e3d120b6:…/main.tex`, md5 eb4fa1eb…; read-only).

## Verdict: PASS WITH FIXES

The mathematics of the new Section 11 holds up. I recomputed every constant I was asked to check and found no
mathematical error, and every hostile fix (S1, M1–M10) is applied correctly. The scope is right: there is no claim
of (DI₃) or of the sharp κ*, §1.6 says four passes, and every fourth-pass audit-only item carries a †. The
required fixes below are about accuracy:

- three statements of Proposition 11.20 that omit its hypothesis on the twist;
- two places where the "spread of the spectrum" is claimed without "together with 0", although Corollary 11.22(c)
  proves only that;
- one numerical finding stated as a fact;
- the provenance and description of the §12 numerics, which do not match the code outputs in several places;
- a citation of [FPS] for something that paper does not contain.

All old texts are unique in `main.tex`, and I verified uniqueness by script. Applying all the replacements below
(including the optional ones) to a scratch copy compiles cleanly: three passes, no warnings, no undefined
references, the same single underfull hbox in the bibliography, 48 pp.

## Required fixes

### R1. §1.3, paragraph after Theorem 1.7 (line 185): hypothesis of Proposition 11.20 missing

Proposition 11.20 needs φ_*(P|_X) ≪ m. With a constant twist, E(X, φ, G) = X × (G + φ) is itself a product set,
so the statement as written is false.

Old:
```latex
Twisted products over nowhere dense sets $G$ contain no product set at all (Proposition~\ref{prop:noproduct})
```
New:
```latex
Twisted products over closed nowhere dense sets $G$ contain no product set of positive measure when the twist $\phi$ has an absolutely continuous distribution on $X$ (Proposition~\ref{prop:noproduct})
```

### R2. Remark 11.17, last sentence (line 1599): same issue

Old:
```latex
and for nowhere dense $G$ there are no product subsets at all (Proposition~\ref{prop:noproduct}).
```
New:
```latex
and for closed nowhere dense $G$ and a twist with $\phi_*(\cP|_X)\ll m$ there are no product subsets of positive measure (Proposition~\ref{prop:noproduct}).
```

### R3. §13, paragraph after Problem 13.8 (line 1864): same issue, and the equivalence holds only for b = 0

Proposition 11.19 gives the equivalence only for b = 0.

Old:
```latex
Twisted products over nowhere dense sets, which contain no product set at all (Proposition~\ref{prop:noproduct}), are the simplest test cases; for them the worst-rotation Tur\'an lemma (Problem~\ref{prob:worst}) would give the inequality itself.
```
New:
```latex
Twisted products over closed nowhere dense sets with an absolutely continuous twist, which contain no product set of positive measure (Proposition~\ref{prop:noproduct}), are the simplest test cases; for them, when $b=0$, the worst-rotation Tur\'an lemma (Problem~\ref{prob:worst}) would give the inequality itself (Proposition~\ref{prop:worstequiv}).
```

### R4. §1.4 (line 199): M6 not propagated

Corollary 11.22(c) proves only that {0} ∪ spectrum is not contained in K_j consecutive integers. For b ≠ 0 the
spectrum alone may lie in a short window far from 0.

Old:
```latex
and the spectrum of its function is spread over more than that many consecutive integers.
```
New:
```latex
and the spectrum of its function, together with $0$, is not contained in that many consecutive integers.
```

### R5. Problem 13.2 (line 1734): same issue

Old:
```latex
and by Corollary~\ref{cor:shape2} their spectrum must be spread over more than $\exp(c\log^{\kappa-1}\frac2{\mu(E)})$ consecutive integers.
```
New:
```latex
and by Corollary~\ref{cor:shape2} their spectrum, together with $0$, cannot lie in $\exp(c\log^{\kappa-1}\frac2{\mu(E)})$ consecutive integers.
```

### R6. §11.6, paragraph after Proposition 11.19 (line 1625): a numerical finding stated as a fact

The left-hand side of (11.2) is a minimum. The experiments found an explicit configuration with value
(g − sin(πg)/π)‖f‖² ≈ (π²/6)g³‖f‖² and nothing smaller in a local search with N ≤ 12. §12 itself states this
conditionally ("If it is the worst case").

Old:
```latex
and in the experiments of Section~\ref{sec:numerics}, for $p=1$ and arcs, the left-hand side is about $\frac{\pi^2}6g^3\|f\|^2$.
```
New:
```latex
and in the experiments of Section~\ref{sec:numerics}, for $p=1$ and arcs, the smallest value of the left-hand side found was about $\frac{\pi^2}6g^3\|f\|^2$.
```

### R7. §12, provenance (lines 1703 and 1723)

§1.6 defines a verification pass as an adversarial audit plus a blind reconstruction. The §12 computations and the
300-set check come from the constructor's scripts (`code_D/`), not from either of those. The adversarial audit
re-ran `check_D12.py` and `twist_search.py` with identical output (`code_hostile_D/rerun_code_D.txt`), and that
sentence is correct. The arbitrary-set ratios up to e^{44.67} also cannot be resolved in double precision: the
scripts recompute eigenvalues below 10⁻¹¹ with 50 digits (`general_search2.py`, `general_search3.py`), and the text
should say so.

(a) Old:
```latex
They were made in the fourth verification pass, with exact enumeration of the $2^N$ sign patterns, exact integrals over arcs, and double precision.
```
New:
```latex
They were made while the results of Section~\ref{sec:beyond} were being developed, not by the verification passes of \S\ref{sec:verification}, with exact enumeration of the $2^N$ sign patterns, exact integrals over arcs, and double precision; for the arbitrary sets, eigenvalues below $10^{-11}$ were recomputed with $50$ digits.
```
(b) Old:
```latex
The adversarial audit of that pass re-ran two of the scripts and obtained identical output.
```
New:
```latex
The adversarial audit of the fourth pass re-ran two of the scripts and obtained identical output.
```
(c) Old:
```latex
\emph{Checks of proved statements.} In the fourth pass, the counting step
```
New:
```latex
\emph{Checks of proved statements.} During the same work, the counting step
```

### R8. §12, twisted products over atoms (line 1707): what the 44 cases are

There are 44 rows: 20 in `twist_search_out.txt` with s ∈ {2,4}, and 24 in `twist_search2_out.txt` with s ∈ {2,3,4}.
In every row, best twisted equals untwisted. The two scripts overlap in 12 choices of (s, g, N), so the rows
cover 32 distinct choices.

Old:
```latex
in all $44$ cases tested;
```
New:
```latex
in all $44$ runs, which cover $32$ distinct choices of $s$, $g\in\{\frac14,\frac1{16}\}$ and $N$;
```

### R9. §12, arbitrary sets (line 1715): number of starts

My rerun counts the alternating minimizations per measure for μ = 2⁻², …, 2⁻¹⁰ as
14, 17, 19, 21, 23, 24, 25, 26, 25, including the 4 basin hops.

Old:
```latex
with about $25$ starts for each measure,
```
New:
```latex
with $14$ to $26$ starts for each measure (including four basin-hopping restarts from the best set found),
```

### R10. §12, arbitrary sets (line 1719): description of the sets found

The stored output records only section counts and |a_k|. I reran `general_search2.py` verbatim (same seed) with a
dump of each winner (`code_audit1_v4/gs2_structure.*`). The table is identical to `general_search2_out.txt`, and
the dump shows four inaccuracies in the current sentence:

- **"Every set found"**: only μ(E) = 2⁻⁴, …, 2⁻¹⁰ are described.
- **|a_j| ∝ C(k,j)**: this holds only approximately. The deviation is 10.6% at 2⁻⁴ and at most 4.2% otherwise;
  for example (0.247, 0.662) against (0.224, 0.671).
- **μ(E) = 2⁻⁵**: the set is not (X₊ × (½+I)) ∪ (X₋ × I). Like 2⁻⁴, it carries a larger event (P = ¼) on two
  centred arcs, here of 1 cell each. That is why its sections take 5 values.
- **μ(E) = 2⁻⁹ and 2⁻¹⁰**: the θ-supports of X₊ and X₋ have 17 and 15 cells. They are unions of up to 5 and 9
  short arcs, not one common centred arc I. This is rounding-level selection where the energies are ≈ 0.

The remaining sentence ("Its sections take 3 values … applies to it") is correct and is kept.

Old:
```latex
Every set found is a \emph{$k$-fold zero twisted set}: for $\mu(E)=2^{-4},\dots,2^{-10}$ and $k=3,3,4,4,5,5,6$, the coefficients of $f$ satisfy $|a_j|\propto\binom kj$, so that on the events $X_\pm=\{\xi_j=\xi_0(\pm1)^j,\ 1\le j\le k\}$ the function $f(\omega,\cdot)$ is $\xi_0$ times a multiple of $(1\pm e(\theta))^k$, and $E=(X_+\times(\frac12+I))\cup(X_-\times I)$ with a centred arc $I$, for $\mu(E)=2^{-4}$ together with two arcs of $5$ cells on which a larger event is included.
```
New:
```latex
For $\mu(E)=2^{-4},\dots,2^{-10}$ the set found is close to a \emph{$k$-fold zero twisted set}, with $k=3,3,4,4,5,5,6$: the moduli $|a_j|$ are approximately proportional to $\binom kj$ (within $11\%$ for $\mu(E)=2^{-4}$ and $5\%$ otherwise), so that on the events $X_\pm=\{\xi_j=\xi_0(\pm1)^j,\ 1\le j\le k\}$ the function $f(\omega,\cdot)$ is approximately $\xi_0$ times a multiple of $(1\pm e(\theta))^k$. The set $E$ contains $X_+\times(\frac12+I_+)$ and $X_-\times I_-$, where $I_+$ and $I_-$ are centred arcs of equal length for $\mu(E)\ge2^{-8}$ and unions of a few short arcs near $0$ of slightly different lengths for $\mu(E)=2^{-9},2^{-10}$; it is the union of these two sets except for $\mu(E)=2^{-4}$ and $2^{-5}$, where it also contains a larger event over two centred arcs of $5$ cells and of $1$ cell, respectively.
```

### R11. Citation of [FPS] (lines 204 and 1671)

Fox–Pach–Suk (DCG 61 (2019) 809–829; arXiv:1710.03745) do not mention projective planes or incidence graphs. They
note that bounded VC dimension does not imply the strong Erdős–Hajnal property, and they prove this with a
probabilistic construction (their Theorem 1.6: VC dimension ≤ d with no homogeneous pair of size ≥ 4n^{4/d} log n).
The bounds on incidence-free pairs come from [Hae] and [DSV].

(a) §1.5 (line 204). Old:
```latex
point-line incidence graphs of projective planes have bounded VC dimension and no large bicliques \cite{Hae,DSV,FPS}.
```
New:
```latex
point-line incidence graphs of projective planes have bounded VC dimension and no large incidence-free pairs of point sets and line sets \cite{Hae,DSV}, and graphs of bounded VC dimension need not contain complete or empty bipartite subgraphs with parts of linear size \cite{FPS}.
```
(b) After Proposition 11.21 (line 1671). Old:
```latex
Point-line incidence graphs of projective planes are the standard example of graphs of bounded VC dimension without large bicliques, see for example \cite{FPS}.
```
New:
```latex
More generally, graphs of bounded VC dimension need not contain complete or empty bipartite subgraphs with parts of linear size; \cite{FPS} gives a probabilistic construction.
```

## Optional suggestions (not required)

**O1. Lemma 11.7 proof (line 1404).** An arc of length 1 that is not 𝕋, such as 𝕋 minus a point, falls between
the two cases. It behaves like 𝕋 because Y is defined by a null-set condition. Old:
```latex
If some $J_i$ is $\T$, then $Y_\omega=\T$. Otherwise each $J_i$ is an arc of length $|J_i|<1$,
```
New:
```latex
If some $J_i$ has length $1$, then $Y_\omega=\T$. Otherwise each $J_i$ is an arc of length $|J_i|<1$,
```

**O2. Define "spectral spread" once (line 183).** The abstract and §1.3 use the term undefined; with random
constants it must include 0. Old:
```latex
must have a spectral spread of at least $\exp(c\log^{\kappa-1}\frac2{\mu(E)})$ (Corollary~\ref{cor:shape2})
```
New:
```latex
must have a spectral spread of at least $\exp(c\log^{\kappa-1}\frac2{\mu(E)})$, that is, its spectrum together with $0$ is not contained in that many consecutive integers (Corollary~\ref{cor:shape2})
```

**O3. §12, lacunary spectrum (line 1709).** Say which spectra were used. Old:
```latex
\emph{Lacunary spectrum.} For the spectrum $\{0\}\cup\{4^j\}$ and $g=\frac1{16}$
```
New:
```latex
\emph{Lacunary spectrum.} For the spectrum $\{0\}\cup\{4^j:1\le j\le d\}$, $d\in\{3,5\}$, and $g=\frac1{16}$
```

**O4.** The winners at μ = 2⁻² and 2⁻³ are rotated 1- and 2-fold zero sets (dump in `gs2_structure.txt`). One
clause in §12 could say so.

**O5.** The sentence on Proposition 13.7 "In the same way, by Theorem 1.7(b), …" holds once
C₆′ ≥ 3C₁₁(a + log₂(8A)/log 2). For N ≤ e^{aL²} with L = log(2/ν) ≥ log 2,

  C₁₁ log(8/ν) log(8AN/ν) ≤ 3C₁₁ L (log₂(8A) L + aL²) ≤ 3C₁₁ (a + log₂(8A)/log 2) L³.

That is allowed, since C₆′ is chosen in the proof, but it could be stated.

## What was checked

### 1. Section 11, line by line

- **Lemma 11.1 (bathtub).** Parts (a), (b), the constant of the converse, and the M1 paragraph are correct.
  [LL, Theorem 1.14] is the bathtub principle: verified online, including the Lieb–Loss errata, which require
  σ-finiteness; a probability space satisfies this.
- **Lemmas 11.2 and 11.4, Definition 11.3.** Correct. M5 is applied: piecewise threshold sets are defined with
  pieces G_i of positive measure, and Remark 11.6 is worded accordingly.
- **Theorem 11.5(a)–(d).** Constants 12/ν·4AK/ν, 12K/ν·4A/ν, 12/ν·4A/ν and 24/ν·8AK/ν recomputed.
- **Lemma 11.7.** Since s·ℓ = ν/4, the average of P(X_t) is ≥ 3ν/4. My exact-sweep test on 3000 random and
  adversarial families gives a minimum ratio of 1.245, against check_v4's sampled 1.472.
- **Proposition 11.8.** (a): 18/(qh) and 6A/h. (b): 8/ν and 8As/ν.
- **Remark 11.9(ii).** 3C₁₁ log₂(8A) log(2/ν) log(2/(νℓ)).
- **Remark 9.3(d), new.** Consistent with Proposition 11.8(b) and Remark 11.9(ii).
- **Lemmas 11.10 and 11.11, Theorem 1.7.**
  - Arc count ≤ max(N−1, 1).
  - Theorem 1.7(a) and (b): factor 8AN, log(8/ν).
  - Remark 11.12: 16AN for [−N, N].
  - (b) requires 0 to lie in the window (M6). It does so in the statement and in the abstract, but not in §1.4 or
    Problem 13.2 (R4, R5).
- **Theorem 11.13 (varying signs).**
  - b = 0, constants 0.597 and 1/160.
  - Θ₀ measurable (M2, M3).
  - Varying J_θ is handled by Tonelli with no regularity needed.
- **Lemma 11.14 and Theorem 11.15.**
  - 3.21: 147.7/6 = 24.617 < e^{3.21} = 24.779.
  - 10(4L_N + 1) < 147.7N².
  - 0.40125, 0.73, 1.292, 1.21, 6.59, 1.94, C₁₄ = 8c₀⁻¹ + 3.
  - The M7 paragraph is correct.
- **Proposition 11.16(a)–(d) and the M8 paragraph.** Correct; the r_j identity is checked in exact arithmetic by
  check_v4.
- **Remark 11.17.** Constants correct; last sentence needs R2.
- **Problem 11.18 and Proposition 11.19.** The equivalence holds for b = 0 in both directions, and the truncation
  is correct. Problem 11.18 is accurately called the smallest missing lemma; R3 adds "b = 0" where the equivalence
  is used.
- **Proposition 11.20 (Steinhaus).** The proof is correct. It also works for merely nowhere dense G: G dense in U
  implies that the closure of G contains U. The credit to [St] is apt; Fund. Math. 1 (1920) 93–104 is correct. The
  missing twist hypothesis in three restatements is R1–R3.
- **Proposition 11.21 (PG(2, q)), with S1 applied.**
  - θ-sections have VC dimension 2. ω-sections have VC dimension ≤ 3: exactly 2 if μ₀ = 1 and 3 if μ₀ < 1, via
    the empty section and three non-concurrent lines.
  - The spectral bound |X′||Y″| ≤ qn²/(q+1)² is correct, and so is μ₀q/(q+1)² ≤ μ(E)/q.
  - **Haemers via DSV.** The DSV abstract (EJC 19(4) (2012) P24, doi:10.37236/2831), verified online, states that
    Haemers determined α(PG(2,q)) = q(q − √q + 1)² when q is an even power of 2. The upper bound for every q is the
    expander-mixing bound, since q(q − √q + 1)² = qn²/(q + 1 + √q)².
  - My brute force gives max |X||Y| = 4, 12 and 36 for q = 2, 3 and 4. For q = 4 this attains the Haemers bound,
    against our bound of 70.56. So the paper's sentence on Haemers is exact.
- **Corollary 11.22.**
  - c = (10C₁₁ log₂(16A))⁻¹ = 1/(2C′).
  - All C″ ≤ C′, and 2c log₂(2A) ≤ 1/2.
  - (b) applies Proposition 11.8(b) to E_j ∩ (Ω′ × 𝕋), with the measurability remark (M4).
  - (c) as stated is correct.
  - (d) needs b_j = 0 and Θ₀ measurable; both are stated.
- **Proposition 13.7 (conditional, †).** C₆′ = max{C_{A′}, C₁₁A″, C₅, 4BC″/(2.9c)}, and π(E) ≤ (a+1)(a+log 2A)L³.
  No doubling is claimed, and the conditionality is stated in the proposition title and in §1.6.

### 2. Hostile fixes and the blind's constants

- S1 and M1–M10 are applied as stated in STATUS.
- The blind's constants are used: R1(c) 4A, R1(d) 8AK, R3 ν/(4s) with 8As, R4 8AN with ≤ max(N−1, 1) arcs,
  R5(a) 3.21.
- §1.6 says that, for several statements, the proofs given are the blind reconstruction's.

### 3. Numerics (§12)

Every number was compared with the `code_D` outputs. All values match:

- 2.77; 7.82 and 11.98, recomputed from the closed form as 7.8220 and 11.9791;
- 11.97–11.98 for N ∈ {2, 3, 4, 6, 8, 10, 12};
- random starts 7.82, 7.81, 6.08, 7.05, 7.82, and 3.69 / 1.39;
- atom values 9.21, 22.08, 5.08, 12.30;
- lacunary 5.08 / 3.09 / 2.77;
- digit alignment: d − 1 small eigenvalues, 8.82 and 9.98;
- dimension 2, 2, 3, 3, 4, 4, 5, 6;
- arbitrary-set ratios and quotients 0.85 … 0.77; products 1.39 … 35.26;
- general_search3: 11.10, 21.01, 33.87 for N ≥ 6, and 11.09, 20.70, 30.40 for N = 4; 4, 5, 6 coefficients;
- 300 sets, worst ratio 2.706.

The 44 atom cases are confirmed as rows (R8 clarifies). Corrections are R7–R10. Every numerical statement is
labelled as evidence ("no result of this paper depends on them"), and "What the experiments cannot show" is
accurate.

### 4. Scope

- The abstract and introduction match the theorems, apart from R1, R4 and O2.
- Neither (DI₃) nor the sharp κ* is claimed: "whether the power 3 itself is admissible, and the exact value of κ*,
  remain open".
- The open problems are accurate apart from R3 and R5.
- §1.6 says four passes, and lists the fourth-pass items and the audit-only items. The latter are Lemma 11.1,
  Theorem 1.7(b), Propositions 11.8(a), 11.16(b)–(d) and 11.19, Remark 11.17, Corollary 11.22 and
  Proposition 13.7. Each carries † in the text.

### 5. Versions 1–3

- The v3 → v4 diff touches only:
  - the keywords and the abstract;
  - §1.3 (new block and paragraphs);
  - §1.4, §1.5, §1.6 and the organization paragraph;
  - Remark 7.6(iv) (a pointer to Lemma 11.1(a));
  - the new Remark 9.3(d);
  - §§11–12, Problem 13.2, the text after Proposition 13.3, the new Proposition 13.7 and its paragraph, and the
    bibliography.
- All other v3 text is byte-identical. I found no inconsistency with the v1–v3 results; numbering and
  cross-references resolve.

### 6. Scripts

All runs were single-threaded at `nice -n 10`.

- `code/check_v4.py`, rerun to `code_audit1_v4/check_v4_rerun.txt`: byte-identical to `code/check_v4.txt`
  (md5 bc62ef49…), FAILURES: 0, 17.7 s. The script checks what §12's last paragraph claims.
  - Bookkeeping, not a paper fix: STATUS (line 150) says "48 checks". The output has 47 `ok` lines plus one
    informational line (the Proposition 11.16(a) ratio line, which is not a check). The paper gives no count.
- `code_audit1_v4/gs2_structure.py`: a verbatim rerun of `general_search2.py` with a structure dump, 39 s. Its
  table rows equal the stored output.
- `code_audit1_v4/audit1_v4_checks.py`: parts A–F. FAILURES: 0. A first run reported one failure because I had
  set my own binomial-deviation threshold at 4% while the observed value is 4.2%; with the 5% quoted in R10 it
  passes.

### 7. Formalities

- **Build.** A clean build in `/tmp/a1v4build` (four pdflatex passes) gives 47 pp. There are no warnings,
  undefined references or overfull boxes. One underfull hbox (badness 5231) in the [Hae] bibliography entry
  matches what STATUS reports.
- **PDF.** The committed `main.pdf` is byte-identical to my build after removing CreationDate, ModDate and /ID;
  pdftotext output is identical.
- **Metadata.** Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- **Required strings.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, the matching `pdfauthor`, and the
  acknowledgment "This work was done with Grok Bot and Cursor agents." are exact.
- **No company names, e-mails or affiliations.** Only the acknowledgment names the tools used, and only
  publishers and thesis institutions appear in the bibliography. The new bibliography entries (DSV, FPS, Hae, LL,
  St) are correct.

## Files (`code_audit1_v4/`, md5)

| File | md5 |
|---|---|
| `check_v4_rerun.txt` | bc62ef49c1e73f3f356df0197466ba3b |
| `gs2_structure.py` | 5756fbfe31bd906a3d1270d8819d2cb4 |
| `gs2_structure.txt` | 99666e86bfc04b6dd06bcef9e8b4f4f2 |
| `audit1_v4_checks.py` | d86e071bed7d99d0e4ee539babce00ed |
| `audit1_v4_checks.txt` | acce3b5c9dc927c185ece54d8e0d0e85 |

The `code_D` outputs compared against had these md5s:

| File | md5 |
|---|---|
| `twist_search_out.txt` | 12967ef0… |
| `twist_search2_out.txt` | e4cfbc02… |
| `twist_dim_out.txt` | 2ade71fd… |
| `general_search2_out.txt` | 8923f1d0… |
| `general_search3_out.txt` | a79ca970… |
| `check_D12_out.txt` | 78d53b5b… |

The `code_D` scripts match the md5s in STATUS. No git writes were made, and `main.tex` was not edited.

## Confirmation round (version 4, revision 1)

### Verdict: PASS

Audited object: commit 226c04ae; `main.tex` md5 232e604bf36fbb851bd2d00c960f456e (1928 lines); `main.pdf` md5
9017d0848424b0975f32a36f3c125efb (working tree), 48 pp. Compared with the version audited above (f5a82066), the
source changes on 18 lines: 183, 185, 199, 204, 1404, 1466, 1599, 1625, 1671, 1703, 1707, 1709, 1715, 1719,
1723, 1734, 1858 and 1864. All of them are listed in the fix table in STATUS.md, and nothing else changed. Every
required fix of this report is applied, the reported deviations agree with the code outputs, the merged fixes of
audit 2 introduce no error, `check_v4.py` reproduces byte for byte, and the build is clean. No fix remains.

### 1. Required fixes of this report

A script check confirms that each new text applied verbatim occurs exactly once in `main.tex`, and that none of the
old texts of R1–R11 and O1–O3 remains.

- **Verbatim, as proposed:**
  - R1–R3: the hypothesis of Proposition 11.20, at lines 185, 1599 and 1864.
  - R4 and R5: "together with 0", at lines 199 and 1734.
  - R6: π²g³/6 as an observed value, at line 1625.
  - R7(a)–(c) and R9: the §12 provenance and number of starts, at lines 1703, 1723 and 1715.
  - R11(a) and R11(b): [FPS], at lines 204 and 1671.
  - The optional O1–O3, at lines 1404, 183 and 1709.
- **R8 (line 1707)** is applied in audit 2's F3 wording: "in all 44 runs, which cover 32 distinct triples (s,N,g)
  with g ∈ {¼, 1/16}". The content is the same as R8 and agrees with `twist_search_out.txt` and
  `twist_search2_out.txt`.
- **R10 (line 1719)** is merged with audit 2's F2. It is checked in Section 2 below.

### 2. The deviations, against the code outputs

My R10 was based on coefficients printed to three decimals. To check the merged text, I wrote `gs2_coeffs_r1.py`.
It reruns `general_search2.py` with the same seed, single-threaded at `nice -n 10` (39 s), and analyses each winner
from its full-precision coefficients. Its table is identical to `general_search2_out.txt`.

- **A rotation is needed.** For μ(E) = 2⁻², …, 2⁻⁸ the offsets are −140, −128, −½, +½, −4, 0 and +4 cells. The
  circular centre of the X₋ support and the phases of the a_j give the same offsets. My R10 text, which had centred
  arcs without a rotation, was wrong by 4 cells at 2⁻⁶ and 2⁻⁸ and by half a cell at 2⁻⁴ and 2⁻⁵. The writer's
  text is right.
- **At 2⁻⁹, X₊ is one arc.** At 2⁻⁹ the sections over X₊ and X₋ have 17 cells in 1 run and 15 cells in 3 runs. At
  2⁻¹⁰ they have 17 cells in 5 runs and 15 cells in 9 runs. Their largest distances from ½ and from 0 are 9, 9, 11
  and 12 cells, so "within 12 cells" holds.
- **The error bound is 4%, not 5%.** With the binomials normalised in ℓ², the full-precision relative errors for
  μ(E) = 2⁻², …, 2⁻¹⁰ are 0, 6.6, 10.6, 2.7, 3.8, 0.9, 1.2, 0.3 and 0.9%. The 4.2% in my R10 came from the rounded
  printout, so the bounds "11% for 2⁻⁴, 7% for 2⁻³ and 4% otherwise" are correct, and my 5% is superseded.
- **The rest of line 1719** also agrees with the outputs:
  - The values k = 1, 2, 3, 3, 4, 4, 5, 5, 6 are correct.
  - The coefficients with j > k are exactly 0 for all nine measures, as the block-diagonal form forces.
  - At 2⁻⁴ and 2⁻⁵ there are extra centred arcs of 5 cells and of 1 cell, over which the section probability is ¼.
  - "At most 3 values (5 for 2⁻⁴ and 2⁻⁵)" is correct; at 2⁻² the ω-sections take only 2 values.
- **R11(b) replaces F1.** I agree with this choice: the inserted sentence is my R11(b) text, and it removes the
  uncited "standard example" claim.
- **Audit 2's O5 and O6 were skipped.** They are optional, and no required item depends on them.

### 3. The merged audit-2 fixes introduce no new error

- **The new sentence on runs (line 1719) is correct.** If f has frequencies 0, …, k, the energy of a cell is a real
  trigonometric polynomial of degree at most k in its position. By Lemma 11.10, its strict sublevel set therefore
  has at most k arcs per sign pattern. In the 2⁻¹⁰ run every set depends only on ξ₀, …, ξ₆, so every f has
  frequencies 0, …, 6, and the 9 runs can only come from rounding. The ratio reported is the 50-digit value for the
  set found.
- **Line 1466 is correct.** For N ≥ 1 we have D = 2N, and log(16AN/ν) ≤ log(8A(2N+1)/ν).
- **The constant at line 1858 is valid.** The condition C₆′ ≥ 3C₁₁(a + log₂(8A)/log 2) suffices with the paper's
  L(x) = log(12/x), because log(8/x) ≤ L(x) and log(8A/x) ≤ log₂(8A)·L(x).
- **F3 (line 1707)** is R8 (Section 1).

### 4. `code/check_v4.py`

I reran it single-threaded at `nice -n 10` (17.8 s). The output is byte-identical to `code/check_v4.txt` (md5
bc62ef49c1e73f3f356df0197466ba3b): 47 checks report ok, and the last line is "FAILURES: 0".

### 5. Build and formalities

- **Build.** In the scratch copy `/tmp/a1v4r1build`, all four pdflatex passes exit with 0. The log has no
  warnings, no undefined references and no overfull boxes. Its only box message is the underfull hbox in the [Hae]
  entry (source lines 1882–1883). The PDF has 48 pp. and no "??".
- **Comparison with the committed PDF.** After stripping /CreationDate, /ModDate and /ID, the committed `main.pdf`
  equals my build byte for byte, and their pdftotext outputs are identical.
- **Metadata.** Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- **Required strings.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata
  Ivanisvili}` and "This work was done with Grok Bot and Cursor agents." each occur exactly once.
- **No company names, e-mails or affiliations.** The tools are named only in the acknowledgment.

### Files of this round (`code_audit1_v4/`, md5)

| File | md5 |
|---|---|
| `gs2_coeffs_r1.py` | e471546e3c9db998252e71a8ecb2f54f |
| `gs2_coeffs_r1.txt` | 6a123f91f62692cf8a326baaca634251 |
| `check_v4_rerun_r1.txt` | bc62ef49c1e73f3f356df0197466ba3b |

I removed the `__pycache__` directories that my imports created in `code_D/` and `code_audit1_v4/`. No git writes
were made, and `main.tex` was not edited.
