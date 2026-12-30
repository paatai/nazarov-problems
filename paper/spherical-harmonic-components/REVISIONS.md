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

---

## Revision 2 (after the confirmation round on revision 1)

Sections 1–8 above describe revision 1. This section describes revision 2.

- **Revision 1:** `main.tex` md5 `ce328ecf0a8d1824abc97c69d980093f`, `main.pdf` md5 `bb2f2701b1716cc2a0f94e0993d9d63c`, 22 pages (commit 836347e1).
- **Revision 2:** `main.tex` md5 `e76c8c302e3a933465bfd4e5ceb220d0`, `main.pdf` md5 `a956cf46d2c8026b444b5809291cd1f8`, 22 pages (unchanged).
- **Confirmation round on revision 1:**
  - `AUDIT_paper_1.md` (md5 `e8097f2cfb58a27ea1d1a6604d285b2a`), section "Confirmation round (revision 1)": **FAIL**. All round-1 fixes are confirmed, but one problem, present since revision 0, remains: the paper misstated the known upper bound for c_N. The report gives the exact fix.
  - `AUDIT_paper_2.md` (md5 `82f0b71d8e6200ce5e31e5d3cc566947`), section "Confirmation round (revision 1)": **PASS**, with one non-blocking recommendation, CR-O1: the helper `frac` in `code/certify_intervals.py` drops signs.

**Line numbers.** The edits on lines 46, 73, 897 and 899 each replace a line by a line with the same number. The new bibliography entry is new lines 915–917, inserted after old line 914 (the blank line after the entry [BH16]). Old lines 915–971 are new lines 918–974.

### R2.1 The known upper bound for c_N (A1 confirmation round; A1's exact fix)

Pleijel's method, extended to closed surfaces by Bérard and Meyer, gives c_N ≤ 4/j₀,₁² = 0.69166…. Bourgain, Steinerberger and Donnelly lower this constant only by a tiny or unspecified amount. So the old statements "c_N ≤ 0.69" and "c_N ≤ 0.691 − δ" were stronger than anything known. The five replacements below are A1's texts, verbatim.

**(a) Abstract, line 46 → 46.**

Old:
```tex
Pleijel's method gives $\cN\le0.69$;
```
New:
```tex
Pleijel's method gives $\cN\le0.6917$;
```

**(b) §1.2 "Known bounds", line 73 → 73.**

Old:
```tex
improves this to $N(g)\le(0.69+o(1))n^2$;
```
New:
```tex
improves this to $N(g)\le(0.6917+o(1))n^2$;
```

**(c) §1.2 "Known bounds", line 73 → 73 (last sentence of the paragraph).**

Old:
```tex
thus $\cN\le0.691-\delta$ for some tiny $\delta>0$.
```
New:
```tex
thus $\cN\le4/j_{0,1}^2-\delta=0.6916\ldots-\delta$ for some tiny $\delta>0$.
```

**(d) §10, item 1, line 897 → 897.**

Old:
```tex
We now know $0.2510820\ldots\le\cN\le0.691-\delta$ with a tiny $\delta>0$.
```
New:
```tex
We now know $0.2510820\ldots\le\cN\le0.6916\ldots-\delta$ with a tiny $\delta>0$.
```

**(e) §10, item 3, line 899 → 899.**

Old:
```tex
Can one prove $\cN\le0.691-\delta$ with a reasonable $\delta$,
```
New:
```tex
Can one prove $\cN\le0.6916\ldots-\delta$ with a reasonable $\delta$,
```

**Kept unchanged:** the quotation on line 63, "For large $n$, this upper bound was improved by Pleijel [41] to $0.69n^2$.", which is Nazarov and Sodin's own wording.

**Search for other occurrences.** I searched all of `main.tex` for `0.69`. The matches are line 46, line 63 (the quotation), line 73 (three matches: the bound 0.69 + o(1), the constant $4/j_{0,1}^2=0.6916\ldots$, and 0.691 − δ), and lines 897 and 899. Every match that states a bound, except the quotation, is covered by (a)–(e). The clause "the constant is $4/j_{0,1}^2=0.6916\ldots$" on line 73 was already correct and is unchanged. Outside `main.tex`, the only match in `code/` is an unrelated ratio in `caps.txt` ("ratio C2 = 0.697339"); `STATUS.md` has none.

**Check of the values.** In 40-digit arithmetic, j₀,₁ = 2.40482555769577276862… (J₀ changes sign across it) and 4/j₀,₁² = 0.69166027612257970767…. So "0.6916…" is a correct truncation and 0.6917 is a valid upper bound. This check was run in `/tmp` and is not shipped.

### R2.2 Citation of Bérard–Meyer for the closed-surface Pleijel bound (task instruction)

The paper did not cite Bérard–Meyer before revision 2.

**(f) §1.2 "Known bounds", line 73 → 73.**

Old:
```tex
Pleijel's method \cite{Ple56}, which extends to closed surfaces, improves this to
```
New:
```tex
Pleijel's method \cite{Ple56}, which extends to closed surfaces \cite[Theorem~II.7]{BM82}, improves this to
```

**(g) Bibliography, new lines 915–917**, between [BH16] and [Bou15]. The list is ordered by first author, and Bérard–Meyer follows Bérard–Helffer.

Old: none.

New:
```tex
\bibitem[BM82]{BM82}
P.~B\'erard and D.~Meyer, \emph{In\'egalit\'es isop\'erim\'etriques et applications}, Ann. Sci. \'Ecole Norm. Sup. (4) \textbf{15} (1982), no.~3, 513--541. DOI 10.24033/asens.1435.
```

**How the reference was checked.**
- **DOI metadata.** Crossref for 10.24033/asens.1435 gives the authors Pierre Bérard and Daniel Meyer, the title "Inégalités isopérimétriques et applications", and Ann. Sci. École Norm. Sup., vol. 15, no. 3, pp. 513–541, 1982.
- **The article itself.** I read the scan from the journal's digital archive in `/tmp`; it is not saved in the repository.
  - The header reads "Annales scientifiques de l'É.N.S. 4e série, tome 15, no 3 (1982), p. 513-541".
  - Part II is titled "Généralisation du théorème de Pleijel-Courant". Its Théorème 7 (p. 524), which the authors' introduction calls "théorème II.7", covers a compact Riemannian manifold N of dimension n whose boundary may be empty, with the Dirichlet problem or the problem without boundary. It states lim sup_{k→∞} ν(k)/k ≤ γ(n) < 1, where ν(k) is the largest number of nodal domains of an eigenfunction of the k-th eigenvalue.
  - In §II.8 (p. 525), the article gives γ(2) = 4/j₀² ≈ 0.692.
- **Why this gives the bound in the paper.** On S², the eigenvalue n(n+1) first appears at position n² + 1. So every g ∈ Hₙ has D(g) ≤ ν(n² + 1) ≤ (4/j₀,₁² + o(1))(n² + 1). Proposition 1.5 then gives N(g) ≤ (0.6917 + o(1))n². This is the same reduction that the paragraph already uses for Courant's bound.

### R2.3 The helper `frac` in `code/certify_intervals.py` (A2 CR-O1; A2's code, verbatim)

Old (script lines 52–54):
```python
def frac(x):
    man, exp = x.man_exp
    return Fraction(int(man)) * Fraction(2) ** int(exp)
```
New (script lines 52–57):
```python
def frac(x):
    sign, man, exp, bc = x._mpf_
    if not man and exp:
        raise ValueError("non-finite endpoint")
    v = Fraction(int(man)) * Fraction(2) ** int(exp)
    return -v if sign else v
```

- **The defect.** In mpmath 1.3.0, `man_exp` is the unsigned mantissa together with the exponent; the sign is the first entry of `_mpf_`. So `LO` and `HI` returned the absolute value of a negative endpoint, and they mapped an infinite endpoint to 0.
- **What the new helper does.**
  - It keeps the sign.
  - It raises an error on +∞, −∞ and NaN, which mpmath stores with a zero mantissa and a nonzero exponent. Zero is stored as (0, 0, 0, 0) and is still accepted.
  - As a result, the guards `assert LO(b) > 0` in `band()` and `cap()`, and the range assertions in `iv_asin` and `iv_atan`, now take effect. They pass.
- **Tests in `/tmp`.**
  - `frac(-0.75)` is −3/4.
  - For the interval [−2, 3], `LO` and `HI` are −2 and 3.
  - +∞, −∞ and NaN raise `ValueError`.
  - An instrumented copy of the script found no negative endpoint in the whole run. The run raised no error, so there was no non-finite endpoint either.
- **Rerun.** `timeout 900 nice -n 10 python3 certify_intervals.py > certify_intervals.txt` exits 0 with empty stderr, in 0.6 s. All 61 proof checks and all 54 supplementary checks PASS. The smallest margins and the ρ⁻ bounds are unchanged.
- **Files.**
  - `code/certify_intervals.py`: 25 038 bytes, md5 `6b260839c81315de5331b7ef0ab2ae89`. In revision 1 it was 24 932 bytes, md5 `ac3eb5370fad434c16752de6e7b75467`.
  - `code/certify_intervals.txt` (new output): 11 932 bytes, md5 **`90b7adffb4881244a660bd1c2713d50a`**. This is byte-identical to the revision-1 output, as A2 predicted.
- **Not changed:** the script's docstring and every other line. No other script was changed.

### R2.4 Build and checks

- **Build.** Four passes of `pdflatex -interaction=nonstopmode` in a fresh directory (nice 10, timeout 900), each exiting 0. `main.log` has no warnings, no undefined references or citations, no overfull or underfull boxes, and no rerun request. The only pattern matches are the `infwarerr` and `rerunfilecheck` package lines.
- **PDF.** 22 pages (unchanged), letter size, 488 755 bytes.
- **Metadata.** The title is the full title, Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- **Comparison with a fresh build of revision 1.**
  - `main.aux` differs only by the two lines `\citation{BM82}` and `\bibcite{BM82}{BM82}`. So all theorem, lemma, remark, table and equation numbers are unchanged, and so is the page of every label.
  - The `pdftotext` outputs differ only in the following places: the first lines of the abstract, the "Known bounds" paragraph (p. 2), items 1 and 3 of §10, and the new reference (p. 22). The extraction of the display of σ(θ) and S(θ) on p. 2 also differs, in whitespace only. The reference list still ends on p. 22.
- **Scripts.** All six were rerun (nice 10, timeout 900, one thread each). Each exits 0 with empty stderr, and every output is byte-identical to revision 1.

  | Script | Run time |
  |---|---|
  | `constants.py` | 5.0 s |
  | `band.py` | 0.9 s |
  | `caps.py` | 6.4 s |
  | `count.py` | 0.2 s |
  | `tradeoff.py` | 0.2 s |
  | `certify_intervals.py` | 0.6 s |
- **Author line and acknowledgment.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor` and the acknowledgment line are unchanged. Apart from the mpmath library in §9, the acknowledgment is still the only mention of software tools.
- **Scans.** There are no company names or e-mail addresses in the edited files.

### R2.5 Scope

Revision 2 makes only the changes above: (a)–(g) in `main.tex`, R2.3 in `code/certify_intervals.py`, the rebuilt `main.pdf`, this section, and `STATUS.md`. A1's other confirmation-round findings and A2's verdict require nothing else.

# Version 1.1 (2026-12-21 23:15 PT): credits only
| Location | Change |
|---|---|
| First page | version number and date |
| §1.1, end | new paragraph: the question for nodal domains is Problem 1 of the list [Arn89], posed by V. I. Arnold |
| §1.2, upper bounds | new sentence: Karpushkin's bounds D(g) ≤ n² − 2n + 4 (n even), D(g) ≤ (n − 1)² + 4 (n odd), n ≥ 2, and the resulting bounds for N(g) |
| Acknowledgments | sentence replaced |
| References | [Arn89], [Kar89], [Kar02] added |

## Version 1.2 (20:58 PT, 22 December 2026): the question on upper bounds is answered

1. First page, version line.
   - Old: `\date{Version 1.1, December 21, 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Abstract, end.
   - Old: `and every numerical constant is reproduced by short scripts.
\end{abstract}`
   - New: `and every numerical constant is reproduced by short scripts. (Added in version~1.2: $\cN<0.4159$ is proved in a later companion paper.)
\end{abstract}`
3. Section 1.2, after the paragraph on upper bounds.
   - Old: `thus $\cN\le4/j_{0,1}^2-\delta=0.6916\ldots-\delta$ for some tiny $\delta>0$.`
   - New: `thus $\cN\le4/j_{0,1}^2-\delta=0.6916\ldots-\delta$ for some tiny $\delta>0$. \emph{Note added in version~1.2 (22 December 2026).} The bound for $\cN$ has been improved since: every spherical harmonic $g\not\equiv0$ of degree $n\ge1$ has at most $n/\sin\theta_n$ nodal components, where $\theta_n$ is the smallest zero of $\theta\mapsto P_n(\cos\theta)$, and $\cN<1/j_{0,1}=0.4158\ldots$ \cite[Theorems~1 and~2]{IvN}.`
4. Section on open problems, item 1.
   - Old: `We now know $0.2510820\ldots\le\cN\le0.6916\ldots-\delta$ with a tiny $\delta>0$. Is $\cN>\frac14$ by a substantial amount? Is $\cN$ equal to the corresponding constant for nodal domains, which is at least $\frac12$?`
   - New: `When this paper was written, we knew $0.2510820\ldots\le\cN\le0.6916\ldots-\delta$ with a tiny $\delta>0$; now $\cN<0.4159$ is known \cite[Theorem~2]{IvN}. Is $\cN>\frac14$ by a substantial amount? Is $\cN$ equal to the corresponding constant for nodal domains, which is at least $\frac12$? (Added in version~1.2: no, since $\cN<\frac12$.)`
5. Section on open problems, item 3.
   - Old: `must be separated by nodal domains?`
   - New: `must be separated by nodal domains? (Added in version~1.2: yes, see item~1. The proof in \cite{IvN} compares the length of the nodal set with the length of one component.)`
6. Bibliography, new entry.
   - Old: `\bibitem[Kar89]{Kar89}`
   - New: `\bibitem[Iv]{IvN}
Curated by Paata Ivanisvili, \emph{The number of nodal components of spherical harmonics}, companion paper, December 2026.

\bibitem[Kar89]{Kar89}`

No theorem, proof or number of a statement changed.

md5: `main.tex` d2df6f73cc79087aed50fab3dda0ff73, `main.pdf` 20915ec9c83c2a06400e52171f261e3a. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. 23 pages.

## Version 1.3 (15:33 PT, 29 December 2026): Leydold's conjecture for nonsingular harmonics fails already in degree 10; the paper stays FINAL

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 10 (N089).

1. version line (line 42 of the text before)
   Old:
```tex
\date{Version 1.2, 22 December 2026}
```
   New:
```tex
\date{Version 1.3, 29 December 2026}
```

2. abstract (line 47 of the text before)
   Inserted after
```tex
This disproves a conjecture stated in Leydold's 1993 thesis.
```
   the text
```tex
 (Added in version~1.3: the conjecture fails already in degree $10$, by a harmonic that occurs in the physics of virus capsids.)
```

3. Section 1, corollary on Leydold's conjecture (line 129 of the text before)
   Old:
```tex
is false for all $n\in28\N$ with $n\ge2128$.
\end{corollary}
```
   New:
```tex
is false for all $n\in28\N$ with $n\ge2128$. (It is false for $n=10$ as well, see the note below.)
\end{corollary}
```

4. Section 1, new note after the corollary (line 132 of the text before)
   Old:
```tex
far below $\frac12n(n+2)$.

The construction perturbs a separable harmonic,
```
   New:
```tex
far below $\frac12n(n+2)$.

\emph{Note added in version~1.3 (29 December 2026): a counterexample of degree ten.} When this paper was written we did not know that a counterexample of small degree to the conjecture in \cite[Remark, p.~66]{Ley93} is implicit in the physics literature. In a study of virus capsids Dharmavaram, Xie, Klug, Rudnick and Bruinsma \cite[paragraph on the Cowpea Chlorotic Mottle Virus, Fig.~18(c)]{DXKRB17} state that the icosahedral harmonic of degree $10$ has thirty-two maxima, one for each of the $12$ pentamers and $20$ hexamers of the capsid. They do not speak of nodal domains, but these maxima are positive and lie in different nodal domains. Here is a short proof. Let $\gamma=\frac{1+\sqrt5}2$, and let $\sum$ be the sum over the three cyclic permutations of $(x,y,z)$. The harmonic polynomial
\begin{align*}
f={}&\sum\Bigl[-x^{10}+\bigl(\tfrac{45}2+\tfrac{99\sqrt5}{10}\bigr)x^8y^2+\bigl(\tfrac{45}2-\tfrac{99\sqrt5}{10}\bigr)x^8z^2-\bigl(21+\tfrac{231\sqrt5}5\bigr)x^6y^4+\bigl(\tfrac{231\sqrt5}5-21\bigr)x^6z^4\Bigr]\\
&-504\,x^2y^2z^2(x^4+y^4+z^4)+630\,x^2y^2z^2(x^2y^2+y^2z^2+z^2x^2)
\end{align*}
is invariant under the symmetries of the icosahedron with the vertices $(0,\pm1,\pm\gamma)$, $(\pm1,\pm\gamma,0)$, $(\pm\gamma,0,\pm1)$. On the unit sphere it is $\frac{128}{125}$ at the $12$ vertices, $\frac{128}{81}$ at the $20$ face centres and $-1$ at the $30$ edge midpoints. Let $t_0=\frac1{2\gamma^2}$. The direction of $(t_0,\gamma t_0,1)$ lies between the vertex $(0,1,\gamma)$ and the face centre in the direction of $(\frac1\gamma,0,\gamma)$. On the arc from the edge midpoint $(0,0,1)$ to it, that is, at the points $(t,\gamma t,1)$ with $s=t^2\le t_0^2<0.0365$, we have
\[
f=-1+c_1s-c_2s^2+c_3s^3-c_4s^4+c_5s^5\le-1+\frac{c_1^2}{4c_2}+c_3s^3<-0.22,
\]
where $c_1=\frac{63}2+\frac{63\sqrt5}{10}$, $c_2=504+168\sqrt5$, $c_3=2016+\frac{4032\sqrt5}5$, $c_4=2016+864\sqrt5$ and $c_5=320+\frac{704\sqrt5}5$. The images of this arc under the symmetries cut the sphere into $32$ closed discs, one around each vertex and one around each face centre. On their boundaries $f<0$, and at their centres $f>0$. So Corollary~\ref{cor:nonsing} with $K=32$ gives a nonsingular harmonic of degree $10=2k$ with at least $33$ nodal domains, more than $k^2+k+1=31$.

The construction perturbs a separable harmonic,
```

5. Section 1, what is new (line 158 of the text before)
   Old:
```tex
the disproof of Leydold's 1993 conjecture for nonsingular harmonics;
```
   New:
```tex
the disproof of Leydold's 1993 conjecture for nonsingular harmonics in the degrees $n\in28\N$, $n\ge2128$ (for degree $10$ see the note above);
```

6. new reference (line 933 of the text before)
   Inserted before
```tex
\bibitem[Don14]{Don14}
```
   the text
```tex
\bibitem[DXKRB17]{DXKRB17}
S.~Dharmavaram, F.~Xie, W.~Klug, J.~Rudnick and R.~Bruinsma, \emph{Orientational phase transitions and the assembly of viral capsids}, Phys. Rev. E \textbf{95} (2017), 062402. DOI 10.1103/PhysRevE.95.062402; arXiv:1701.04452.
```

md5 before: `main.tex` d2df6f73cc79087aed50fab3dda0ff73; after: `main.tex` b3aeb7a8058e6042c48e6450d82d2afb, `main.pdf` fd6ea63d84db719fdd7f1dfc924971a0, 23 pages. Every old string occurred exactly once.

## Version 1.3, corrections after the second reading (16:54 PT, 29 December 2026)

Reason: `SECOND_CHECK_degree10.md`. In change 2 the sentences "The number of zeros on a side depends only on its kind" and "The sum of the three numbers is even and at most 5" were written by the writer in place of a shorter wording; the rest is the text of the second reader. No statement and no number changed.

1. Section 1, note on degree ten: closer to the source (fix 4) (line 134 of the text before)
   Old:
```tex
state that the icosahedral harmonic of degree $10$ has thirty-two maxima, one
```
   New:
```tex
use the icosahedral harmonic of degree $10$ for a density with thirty-two maxima, one
```

2. Section 1, end of the note: the harmonic f itself is nonsingular (fix 2) (line 143 of the text before)
   Inserted after
```tex
more than $k^2+k+1=31$.
```
   the text
```tex
 In fact $f$ itself is nonsingular and has exactly $33$ nodal domains. The planes of symmetry cut the sphere into $120$ triangles whose corners are a vertex, a face centre and an edge midpoint. The great circle in such a plane contains four sides of each of the three kinds and at most $20$ zeros of $f$, counted with multiplicity. The number of zeros on a side depends only on its kind. It is odd on a side that ends at an edge midpoint, and it is even and at least $2$ on a side from a vertex to a face centre, since $f(t_0,\gamma t_0,1)<0$. The sum of the three numbers is even and at most $5$, so they are $1$, $1$ and $2$, and all these zeros are simple. A singular zero inside a triangle would have $120$ images and, by Euler's formula, give more than $120$ nodal domains; so would a nodal component inside a triangle. This contradicts Courant's bound $D(f)\le101$. So $f$ is nonsingular, and in each triangle $Z(f)$ consists of two arcs, separated by the arc above; hence $N(f)=32$.
```

3. Section 1, after the note: the reference was no longer clear (fix 3) (line 145 of the text before)
   Old:
```tex
The construction perturbs
```
   New:
```tex
The construction in Theorem~\ref{thm:main} perturbs
```

4. Section 9: the scripts do not contain the note (fix 1) (line 882 of the text before)
   Old:
```tex
All numerical constants in this paper are reproduced
```
   New:
```tex
This section does not concern the note on degree ten in \S\ref{sec:intro}, whose constants are exact and whose one numerical inequality is checked by hand. All other numerical constants in this paper are reproduced
```

md5 before: `main.tex` b3aeb7a8058e6042c48e6450d82d2afb, `main.pdf` fd6ea63d84db719fdd7f1dfc924971a0; after: `main.tex` 5bf435de509c812c0872396dc3fb724a, `main.pdf` 38ad80da9974d631d4415db8175a21f8, 24 pages. Every old string occurred exactly once.
