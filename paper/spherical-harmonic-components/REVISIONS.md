# REVISIONS — paper/spherical-harmonic-components (N089), revision 1

- **Revision 0:** `main.tex` md5 `0f062806d0c0de11eaf099c02b1d602a`, `main.pdf` md5 `48c6e199fd0bc269cc271523a44cd054` (commit 634bdbc9).
- **Revision 1:** `main.tex` md5 `ce328ecf0a8d1824abc97c69d980093f`, `main.pdf` md5 `bb2f2701b1716cc2a0f94e0993d9d63c`, 22 pages (unchanged).
- **Audits:**
  - `AUDIT_paper_1.md` (md5 `2010af6c7723d1465210853a3b5d32f9`): PASS WITH FIXES, required fixes 1–4, optional suggestions 1–8.
  - `AUDIT_paper_2.md` (md5 `c9307e687ae77b285fb9e2171acf468d`): PASS WITH FIXES, required fixes R1–R5, optional suggestions O1–O11.
  - Below, "A1" and "A2" refer to these two reports.

**Line numbers.** Every edit replaces a line of `main.tex` by a line with the same number. The one exception is the new row of the script table in §9: it is new line 881, inserted after old line 880, so old lines 881–970 are new lines 882–971. Most source lines are whole paragraphs, so only the changed fragment of each line is quoted. All quotations are exact.

---

## 1. Required fixes

### 1.1 Rigorous verification of the numerical inequalities (A1 fix 1; A2 R5; A2 O11)

This adds the new script `code/certify_intervals.py` and its output `code/certify_intervals.txt` (see §4), plus the following text changes. The script name replaces `ivcheck.py` (A1) and `verify_ia.py` (A2) throughout.

**(a) Proof of Lemma 6.1, line 619 → 619.** A1's text.

Old:
```tex
and Table~\ref{tab:band} shows that they are less than $1$ at $n=1008$.
```
New:
```tex
and Table~\ref{tab:band} shows that they are less than $1$ at $n=1008$; these values at $n=1008$ are certified in interval arithmetic (\texttt{code/certify\_intervals.py}).
```

**(b) Proof of Lemma 7.1, line 726 → 726.** A1's text.

Old:
```tex
and it suffices to check them at $n=N_0(\eta)$; see Table~\ref{tab:cap}.
```
New:
```tex
and it suffices to check them at $n=N_0(\eta)$; see Table~\ref{tab:cap}. The values at $n=N_0(\eta)$ are certified in interval arithmetic (\texttt{code/certify\_intervals.py}); the smallest margin is that of (C1), whose ratio is at most $0.99213$ at $(n,\eta)=(2268,0.002)$ and at most $0.99737$ at $(6188,0.001)$.
```

**(c) Proof of Corollary 1.3, line 829 → 829.** A1's text.

Old:
```tex
one finds $\rho_{2128}^-=15.3108\ldots>15$ (while $\rho^-_{2100}=14.998\ldots$).
```
New:
```tex
one finds $\rho_{2128}^-=15.3108\ldots>15$ (while $\rho^-_{2100}=14.998\ldots$); this inequality and $\rho^-_{2268}>17$ below are certified in interval arithmetic (\texttt{code/certify\_intervals.py}).
```

**(d) §9, second sentence, line 868 → 868.** This merges A1 fix 1 with A2 R5(b); the differences from both texts are listed in §6.

Old:
```tex
They use the \texttt{mpmath} library; certified statements use its interval arithmetic.
```
New:
```tex
They use the \texttt{mpmath} library. Every numerical inequality used in a proof is verified rigorously in interval arithmetic by \texttt{certify\_intervals.py}, which decides each inequality from the endpoints of outward-rounded enclosures: the brackets for $\theta_1$, $\sigma_1$, $c_0(\frac1{28})$ (as in \texttt{constants.py}) and the elementary inequalities in \S\S\ref{sec:local}--\ref{sec:count}; the ratios of (B0)--(B4) at $n=1008$ together with $g_b\le2.042$, $\sin\theta_c(n/2)\ge0.4997$ and $r_b<10^{-7}$ (Lemmas~\ref{lem:Bcheck} and~\ref{lem:gradband}); the ratios of (C0)--(C6) at $(n,\eta)=(1008,0.005)$, $(2268,0.002)$, $(6188,0.001)$ (Lemma~\ref{lem:Ccheck}; the smallest margins are those of (C1), with ratios $0.99212\ldots$ at $(2268,0.002)$ and $0.99736\ldots$ at $(6188,0.001)$); and $\rho^-_{2128}>15$, $\rho^-_{2268}>17$ (Corollary~\ref{cor:leydold}). The other entries of Tables~\ref{tab:band}--\ref{tab:count}, the scans up to $n=2\cdot10^5$ and Remarks~\ref{rem:smaller} and~\ref{rem:tradeoff} are floating-point evaluations with 30 or 40 digits (\texttt{band.py}, \texttt{caps.py}, \texttt{count.py}, \texttt{tradeoff.py}) and are not used in any proof.
```

**(e) §9 script table, new line 881 (inserted after old line 880, the `tradeoff.py` row).** This merges A1's row with A2 R5(c).

Old: none.

New:
```tex
\texttt{certify\_intervals.py} & interval certification of every numerical inequality used in a proof (listed above), among them (B0)--(B4) at $n=1008$ (Lemma~\ref{lem:Bcheck}), (C0)--(C6) at $n=N_0(\eta)$ (Lemma~\ref{lem:Ccheck}), and $\rho^-_{2128}>15$, $\rho^-_{2268}>17$ (Corollary~\ref{cor:leydold}); it also confirms the printed digits of Tables~\ref{tab:band}--\ref{tab:count}\\
```

A2 O11, which asks the proofs of Lemmas 6.1 and 7.1 to point to the verification, is covered by (a) and (b).

### 1.2 Remark 8.2 labelled numerical (A1 fix 2; A2 R4), lines 854–855 → 854–855

This uses A2's R4 text verbatim, which already contains A1's content ("floating point; not used elsewhere"). The rest of the remark is unchanged.

Old:
```tex
\begin{remark}[smaller degrees]\label{rem:smaller}
Theorem~\ref{thm:main} with $\eta$ adapted to $n$ does slightly better. The binding cap condition (C1) allows $\eta=0.00214$, $0.00212$, $0.0021$ for $n=2044$, $2072$, $2100$, and (C0)--(C6) hold there (\texttt{code/caps.txt}).
```
New:
```tex
\begin{remark}[smaller degrees; numerical]\label{rem:smaller}
This remark is a numerical observation (40-digit floating point, \texttt{code/caps.txt} and \texttt{code/count.txt}) and is not used elsewhere. Theorem~\ref{thm:main} with $\eta$ adapted to $n$ does slightly better. The binding cap condition (C1) allows $\eta=0.00214$, $0.00212$, $0.0021$ for $n=2044$, $2072$, $2100$, and (C0)--(C6) hold there numerically.
```

### 1.3 Proposition 7.5, proof, item (Z) (A1 fix 3, which supersedes A2 O5), line 796 → 796

Old:
```tex
by Lemma~\ref{lem:FactZ} there are no further zeros within distance $\pi/(n+\frac12)>r_c$ of $I_n$;
```
New:
```tex
by Lemma~\ref{lem:FactZ} there are no further zeros within distance $\pi/(n+\frac12)>r_c$ of the $\vth_i$;
```

### 1.4 Internal names removed from three proposition titles (A1 fix 4)

| Line (old → new) | Old | New |
|---|---|---|
| 672 → 672 | `\begin{proposition}[Lemma T(a): the band]\label{prop:band}` | `\begin{proposition}[the band]\label{prop:band}` |
| 791 → 791 | `\begin{proposition}[Lemma T(b): the caps]\label{prop:caps}` | `\begin{proposition}[the caps]\label{prop:caps}` |
| 803 → 803 | `\begin{proposition}[Proposition C: zeros in the cap]\label{prop:C}` | `\begin{proposition}[zeros in the cap]\label{prop:C}` |

### 1.5 Abstract: the range of n (A2 R1), line 46 → 46

Old:
```tex
For every $n$ divisible by $28$ we write down a spherical harmonic $g_n$ of degree $n$,
```
New:
```tex
For every $n\ge1008$ divisible by $28$ we write down a spherical harmonic $g_n$ of degree $n$,
```

### 1.6 Credit to Leydold for the band construction (A2 R2), line 155 → 155

A2's text.

Old:
```tex
our band construction (the first two terms of \eqref{eq:gn}) follows them, with a sectoral resolver $\sin^n\theta\cos n\varphi$ in place of a rotated sectoral harmonic.
```
New:
```tex
our band construction (the first two terms of \eqref{eq:gn}) is Leydold's: up to a rotation about the polar axis and positive factors, these two terms are his perturbation of $P_n^{n/2}(\cos\theta)\sin\frac n2\varphi$ by a small multiple of the unrotated sectoral harmonic $P_n^n(\cos\theta)\cos n\varphi$, a multiple of $\sin^n\theta\cos n\varphi$ \cite[pp.~63--64]{Ley93}; he then adds a smaller zonal term, which we do not need. Eremenko, Jakobson and Nadirashvili use a rotated sectoral harmonic instead.
```

### 1.7 Label inside the Badger–Jeznach quotation (A2 R3), line 75 → 75

Old:
```tex
is also open [Leydold96].''
```
New:
```tex
is also open [Ley96].''
```

---

## 2. Adopted optional suggestions

**2.1 Nazarov–Sodin page (A2 O2), line 56 → 56.**
- Old: `just after Theorem~5.6 (p.~23 of arXiv:1003.4237v1)`
- New: `just after Theorem~5.6 (pp.~22--23 of arXiv:1003.4237v1)`

**2.2 Pleijel on closed surfaces (A2 O4, the wording option), line 73 → 73.**
- Old: `Pleijel's method \cite{Ple56} improves this to`
- New: `Pleijel's method \cite{Ple56}, which extends to closed surfaces, improves this to`

**2.3 Donnelly's scope (A1 O2), line 73 → 73.** The scope was checked against the zbMATH review of [Don14], which describes the result for Dirichlet eigenfunctions on relatively compact domains in complete Riemannian manifolds.
- Old: `and Donnelly \cite{Don14} extended such an improvement to closed manifolds; thus`
- New: `and Donnelly \cite{Don14} extended such an improvement to relatively compact domains in complete Riemannian manifolds, which include closed surfaces such as $\Sph$; thus`

**2.4 Location of the EJN quotation (A1 O1 and A2 O3; A2's form), line 75 → 75.**
- Old: `hence $\cN\ge\frac14$, and wrote: ``It seems difficult`
- New: `hence $\cN\ge\frac14$, and wrote \cite[Remark~1.2]{EJN07}: ``It seems difficult`

**2.5 Range of n after Theorem 1.1 (A2 O7), line 112 → 112.**
- Old: `The theorem holds for every $\eta>0$ and $n$ satisfying the explicit conditions`
- New: `The theorem holds for every $n\in28\N$ with $n\ge1008$ and every $\eta>0$ satisfying the explicit conditions`

**2.6 Lemma 4.4, proof (A2 O9, the second option, added in the proof rather than the statement), line 364 → 364.**
- Old: `and $p'/p=w-\frac12\cot\theta$ lies between $-\frac1{2\sin\theta}$ and $\frac{\sqrt A+1}{\sin\theta}\le\frac{n+2}{2\sin\theta}$.`
- New: `and $p'/p=w-\frac12\cot\theta$ lies between $-\frac1{2\sin\theta}$ and $\frac{\sqrt A+1}{\sin\theta}\le\frac{n+2}{2\sin\theta}$, which gives the claim even with the factor $n+2$ in place of $n+4$.`

**2.7 Remark 4.9 (A2 O10), line 408 → 408.**
- Old: `For $\mu=0$ one has $Q>k^2$ and Lemma~\ref{lem:FactZ} is not available in this form;`
- New: `For $\mu=0$ one has $Q>(n+\frac12)^2$ and Lemma~\ref{lem:FactZ} is not available in this form;`

**2.8 Lemma 7.3, proof: the step θ ≤ θ₁ (A1 O3), line 773 → 773.**
- Old: `By (C0), $\theta\ge\arcsin\mu'+\frac\eta2$, so $\sin\theta>\mu'$, and $\theta\le\theta_1<0.1<\theta_c(m)$.`
- New: `By (C0), $\theta\ge\arcsin\mu'+\frac\eta2$, so $\sin\theta>\mu'$; and $\theta\le\theta_1-n^{-1/2}+r_c\le\theta_1<0.1<\theta_c(m)$, because $r_c=q^{1/2}/(40\sqrt{2\pi}\,n\omega)<n^{-1/2}$.`

**2.9 Sign of A in the southern cap (A1 O4 and A2 O6; A2's text plus `\eqref{eq:aBern}`), line 798 → 798.**
- Old: `with $F=t'h$ (the sign of $A\,a$ plays no role in \S\ref{sec:cert}) and the same $P_{\rm cap}$,`
- New: `with $F=t'h$ (if $t'<0$, replace $(A,a)$ by $(-A,-a)$, which changes neither $F$ nor \eqref{eq:aBern}, (Z), (K1)--(K5)) and the same $P_{\rm cap}$,`

**2.10 Remark 8.4 (A1 O7), line 863 → 863.**
- Old: `(\texttt{code/constants.txt}); $k=7$ is the best odd choice.`
- New: `(\texttt{code/constants.txt}); numerically, $k=7$ is the best odd choice.`

**2.11 Stale labels in the scripts (A1 O8; A2 O8).** See §5. All outputs were regenerated.

---

## 3. Further correction (in neither audit)

The printed-digit checks of the certifying script found one wrong digit. ρ⁻₂₂₆₈ = 17.70389139…, and everywhere else in the paper "…" marks truncated digits (15.3108…, 14.998…, θ₁, c₀).

**Proof of Corollary 1.3, line 833 → 833.**
- Old: `$\rho_{2268}^-=17.7039\ldots$, so $\rho_{2268}\ge18$,`
- New: `$\rho_{2268}^-=17.7038\ldots$, so $\rho_{2268}\ge18$,`

---

## 4. The certifying script `code/certify_intervals.py`

- **Files:** `code/certify_intervals.py` (24 932 bytes, md5 `ac3eb5370fad434c16752de6e7b75467`). Output `code/certify_intervals.txt` (11 932 bytes, md5 **`90b7adffb4881244a660bd1c2713d50a`**).
- **Run:** `timeout 900 nice -n 10 python3 certify_intervals.py > certify_intervals.txt`. It takes under 1 s, exits 0, and writes nothing to stderr.
- **Basis:** adapted from the auditors' `code_audit1/iv_conditions.py` and `code_audit2/ia_check.py`. The paper does not cite them; `STATUS.md` does.
- **Method:**
  - Every quantity is enclosed by mpmath interval arithmetic (outward rounding, 60 significant digits).
  - Enclosure endpoints are converted exactly to rationals, and each inequality is decided by exact comparison.
  - arcsin and arctan are bracketed, and each bracket is confirmed with interval sin and tan.
  - artanh, arccosh and cube roots are written with interval log, exp and sqrt.
  - The paper's decimal constants (0.49, 0.495, 0.4997, …) are used as exact rationals.

**What it checks.** Groups [1]–[5] are used in proofs: 61 checks.
- **[1] Constants.**
  - θ₁ from the closed form of S (Lemma 4.12(a)): S(lower end) > log 2 > S(upper end), with bracket width 2·10⁻⁴⁵.
  - σ₁, arcsin(1/28), G_{1/28}(θ₁) and c₀(1/28).
  - θ₁ < 0.1.
  - η < θ₁ − arcsin(1/28) for η = 0.005, 0.002, 0.001.
  - 1/4 + c₀(1/28) = 0.2510820722616943… (Corollary 1.2).
- **[2] Elementary inequalities in the proofs.**
  - Lemma 3.1: π² cos(½)/4 ≥ 2.16.
  - Lemma 4.4: f(4) = 1.345 > 0 and f increasing; sin²0.1 ≤ 0.01; 0.1 < θ_c(n/2) for n ≥ 4.
  - Lemma 4.10(1): √K (π/4 − arcsin 0.6) > π at n = 41.
  - Lemma 5.1: the exact fractions 1/60, 30/59 and 1 − 30/472 > 7/8.
  - Lemma 5.4: ½(1 − 1/(160√2)) ≥ 0.495.
  - Lemma 6.3: √(1 − 0.49²)/0.49 < 2 and 0.4997 − 10⁻⁷ ≥ 0.49.
  - Lemma 7.1: (23/σ₁)² < 1008.
  - Lemma 7.3: sin 0.1 < 0.4997 and 40√(2π) > 100.
  - Proof of Theorem 1.1: sin 0.52 < 0.4997 and 0.52 − 10⁻⁷ > 0.1.
  - Paragraph after Theorem 1.4: 2⁻ⁿn⁻⁴√(n+½) < 1 at n = 2128.
- **[3] Band (Lemmas 6.1 and 6.3).**
  - The ratios of (B0)–(B4) at n = 1008 are < 1.
  - g_b ≤ 2.042, sin θ_c(n/2) ≥ 0.4997 and r_b < 10⁻⁷ at n = 1008.
- **[4] Caps (Lemma 7.1).**
  - The ratios of (C0)–(C6) at (n, η) = (1008, 0.005), (2268, 0.002) and (6188, 0.001) are < 1.
  - sin(θ_a − r_c) > 1/28 at the same three points.
- **[5] Counting (Corollary 1.3).**
  - 1/(4 I(0.005)²) < 1008.
  - ρ⁻₂₁₂₈ > 15 (η = 0.005) and ρ⁻₂₂₆₈ > 17 (η = 0.002).
  - The integer arithmetic of the proof.

The reduction from all n ≥ N₀(η) to n = N₀(η) is the monotonicity proved in Lemmas 6.1 and 7.1 and in the proof of Corollary 1.3. It is analytic, not numerical.

Group [6] is supplementary and not used in any proof: 54 checks.
- Every printed entry of Tables 1–3.
- The failure of (C1) at N₀(η) − 28 (caption of Table 2).
- ρ⁻₂₁₀₀ < 15.
- The printed digits of all constants in the text and in §9, including the new (C1) ratios in Lemma 7.1 and §9.
- c₀(1/(4k)) for k = 3, …, 11 (Remark 8.4).
- The three instances of Remark 8.2.
- A Riemann-sum cross-check of the closed form of I(η).

**Result.** All 61 proof checks and all 54 supplementary checks pass.
- The smallest margins are those of (C1): ratio ≤ 0.99736289 at (6188, 0.001) and ≤ 0.99212284 at (2268, 0.002). The next tightest is (C2) at (1008, 0.005), ≤ 0.62108033.
- ρ⁻₂₁₂₈ ∈ [15.31083347, 15.31083348] and ρ⁻₂₂₆₈ ∈ [17.70389139, 17.7038914].
- All values agree with both audits; for example, A2 gives (C1) ratios 0.99212283944 and 0.997362886701.

---

## 5. Script label changes (A1 O8; A2 O8) and regenerated outputs

All five existing scripts were rerun (nice 10, timeout 900), each exiting 0 with empty stderr. Against revision 0, the outputs differ only in the label lines listed here; `band.txt` and `tradeoff.txt` are byte-identical.

| File: line (old → new) | Old | New |
|---|---|---|
| `constants.py`: 4–5 | `the numbers in Lemma A*, Lemma A(ii), Lemma P*.` / `Closed forms (Lemma 4.11 of the paper):` | `the numbers in Lemmas 4.3, 4.4 and 4.10(1).` / `Closed forms (Lemma 4.12 of the paper):` |
| `constants.py`: 156 (`constants.txt`: 29) | `(Proposition C), certified lower bounds` | `(Proposition 8.1), certified lower bounds` |
| `constants.py`: 174 (`constants.txt`: 44) | `== Lemma A*: Delta_n = ...` | `== Lemma 4.3: Delta_n = ...` |
| `constants.py`: 194 (`constants.txt`: 53) | `== Lemma A(ii): f(n) = ...` | `== Lemma 4.4: f(n) = ...` |
| `constants.py`: 199 (`constants.txt`: 56) | `== Lemma P*.1: sqrt(K) ...` | `== Lemma 4.10(1): sqrt(K) ...` |
| `band.py`: 1 | `(B0)-(B4) of Lemma T(a) (Section 6 of the paper).` | `(B0)-(B4) of Lemma 6.1 and Proposition 6.5 (Section 6 of the paper).` |
| `caps.py`: 1 | `(C0)-(C6) of Lemma T(b) (Section 7 of the paper).` | `(C0)-(C6) of Lemma 7.1 and Proposition 7.5 (Section 7 of the paper).` |
| `caps.py`: 7 | `Delta_n = Delta_n(arcsin mu') (Lemma A*),` | `Delta_n = Delta_n(arcsin mu') (Lemma 4.3),` |
| `caps.py`: 13–15 | `[diagonal edges, (D5c)]`, `[parallel edges, (P2c)]`, `[meridian edges, (M2c)]` | `[diagonal edges, (K3)]`, `[parallel edges, (K4)]`, `[meridian edges, (K5)]` |
| `caps.py`: 118 (`caps.txt`: 102) | `Degrees below 2128 with eta adapted to n (Remark 8.3):` | `Degrees below 2128 with eta adapted to n (Remark 8.2):` |
| `count.py`: 1 | `"""Proposition C: the guaranteed count, ...` | `"""Proposition 8.1: the guaranteed count, ...` |
| `count.py`: 3 | `rho_n >= ceil(rho_n^-)   (C3 convention)` | `rho_n >= ceil(rho_n^-)   (rounding convention of Proposition 8.1)` |
| `count.py`: 66 (`count.txt`: 22) | `closed-form lower bound of Proposition C vs exact count formula ...` | `closed-form lower bound of Proposition 8.1 vs exact count formula ...` |
| `count.py`: 77–78 (`count.txt`: 31–32) | `Threshold: least n in 28N (n >= 1008) with rho_n^- > 15 for some admissible eta (n >= N_0(eta)),` / `scanning eta over a fine grid in [0.001, 0.02] (admissibility checked via caps.py logic for the 4 tabulated eta):` | `Threshold: for each tabulated eta, the least n in 28N with n >= N_0(eta) and rho_n^- > 15` / `(eta is admissible for every n >= N_0(eta); N_0(eta) is computed in caps.py):` |
| `count.py`: 106 (`count.txt`: 62) | `(Remark 8.3; admissibility of eta checked in caps.py):` | `(Remark 8.2; admissibility of eta checked in caps.py):` |
| `tradeoff.py`: 1 | `"""Remark 8.4: the resolver threshold 1/2 is not optimal (corrects an earlier claim).` | `"""Remark 8.3: the resolver threshold 1/2 is not optimal.` |

The old `count.py` printout said "scanning eta over a fine grid", but the code loops only over the four tabulated values of η; the new text describes what the code does. The phrase "(corrects an earlier claim)" in `tradeoff.py` referred to project history and was dropped.

---

## 6. Deviations from the auditors' exact texts

1. **Script name.** All inserted texts use `certify_intervals.py`, as the task requires, in place of `ivcheck.py` (A1) and `verify_ia.py` (A2).
2. **§9 sentence (1.1(d)).** This merges A1 fix 1 with A2 R5(b).
   - The library name is kept ("They use the \texttt{mpmath} library.") rather than A2's "an arbitrary-precision library". The task allows naming open-source numerical libraries there, so A2 O1 is moot.
   - It adds the method (endpoints of outward-rounded enclosures) and the brackets and elementary inequalities, so that "every numerical inequality used in a proof" is backed by the script.
   - The "smallest margin" clause is corrected. A2's text says the smallest margin is that of (C1) at (2268, 0.002), ratio 0.99212…; A2's verdict says the same. But the (C1) ratio at (6188, 0.001), 0.99736…, is closer to 1; A2's own §C8 says "The smallest margin is 0.26 %". The paper therefore gives both ratios: 0.99212… at (2268, 0.002) and 0.99736… at (6188, 0.001). A1's Lemma 7.1 text (1.1(b)) already gives both and is used unchanged.
   - The last sentence names the four floating-point scripts. A1's "band.py, caps.py and count.py work in 40-digit floating point" is replaced by A2's "30 or 40 digits", which is accurate: `band.py` and `tradeoff.py` use 30 digits, `caps.py` and `count.py` use 40.
3. **Table row (1.1(e)).** This merges A1's row with A2's row and adds that the script also confirms the printed digits of Tables 1–3.
4. **Remark 8.2 (1.2).** A2's R4 text is used verbatim. A1's "Numerically (floating-point evaluation of the conditions; this remark is not used elsewhere)," is not inserted as well, because R4's first sentence says the same. Per the task, the remark is labelled numerical, not "in interval arithmetic" (see §7).
5. **Southern cap (2.9).** A2 O6's text, with `\eqref{eq:aBern}` added to the list of unchanged items. Equation (5.1), |a^{(k)}| ≤ n^k ω, is invariant under a ↦ −a.
6. **EJN location (2.4).** A2 O3's form `\cite[Remark~1.2]{EJN07}` is used, not A1's "(Remark 1.2 there)".
7. **Donnelly (2.3).** The wording follows the zbMATH review rather than A1's "to closed surfaces, including $S^2$ (see [Don14, Theorem 1])"; the theorem number was not checked.
8. **Extra digit correction** (§3): 17.7039… → 17.7038….

---

## 7. Suggestions not adopted

| Item | Reason |
|---|---|
| A1 fix 2, alternative (certify the three instances and label only the last sentence numerical) | The task asks for Remark 8.2 to be labelled numerical. The instances are confirmed in the supplementary part of the script only. |
| A2 R4, last note ("numerically" → "in interval arithmetic") | Same reason. |
| A1 O5 (reword Lemma 2.2: "K distinct components C_k ⊂ int D_k") | It would change a lemma statement, which the task reserves for required fixes. The current statement is correct and sufficient where it is used. |
| A1 O6 (drop the redundant hypothesis μ < t in Lemma 4.12(d)) | It would change a lemma statement; the redundancy is harmless. |
| A2 O1 (library name) | Moot: the task allows naming mpmath in §9. |
| A2 O4, first option (cite Peetre 1957 or Bérard–Meyer 1982) | It would add bibliography entries not checked in this revision. The wording option was adopted (2.2). |
| A2 O5 ("… of $\vth_1$ or $\vth_\rho$") | Superseded by A1 fix 3 ("of the $\vth_i$"), which both covers it and is what Lemma 4.8 gives. |
| A2 O9, first option (state the factor n+2 in Lemma 4.4) | It would change a lemma statement. The proof now says so instead (2.6). |
| A1 fix 1 / A2 R5(a) script names `ivcheck.py` and `verify_ia.py` | Replaced by `certify_intervals.py`, as the task requires. |

---

## 8. Build and checks

- **Build:** four passes of `pdflatex -interaction=nonstopmode` (nice 10, timeout 900), each exiting 0. `main.log` has no warnings, no undefined references or citations, and no overfull or underfull boxes.
- **PDF:** 22 pages, letter size.
- **Metadata:** Title "Spherical harmonics with more than n^2/4 nodal components, and a conjecture of Leydold", Author "Curated by Paata Ivanisvili"; Creator and Producer are empty, as in revision 0.
- **Numbering:** checked in `main.aux`; theorem, lemma, remark, table and equation numbers are unchanged from revision 0.
- **Author line:** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are unchanged.
- **Tool mentions:** the acknowledgment line is unchanged and is the only mention of software tools apart from the mpmath library in §9.
- **Scans:** no company names or e-mail addresses in the edited files.
