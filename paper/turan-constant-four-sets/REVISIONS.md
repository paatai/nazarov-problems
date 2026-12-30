Curated by Paata Ivanisvili

# REVISIONS: `paper/turan-constant-four-sets`

## Version 1.1 (FINAL), 30 December 2026, 06:38 PT

Base: version 1.0 of 30 December 2026, 05:11 PT, `main.tex` md5 8afa7ca60105ac24918c3c3defb7999d. New `main.tex` md5 4e1802e44a023da021f0f48ca7b24c91. 10 changes in the text, one in the program. The numbers of all statements and formulas are unchanged; 11 pages as before, 11 references. **One statement is stronger:** Theorem 1.3 has the geometric mean of |p| over E on the right side (change 2). The other statements are the same.

**1.** abstract, (1) (audit 1, issue 1 = audit 2, issue 2)

Old:
```latex
There is no condition on the frequencies, and every constant larger than $2/\theta$ is sufficient.
```
New:
```latex
There is no condition on the frequencies. Every constant larger than $2/\theta$ is sufficient, with a number $r$ that depends also on this constant.
```

**2.** Theorem 1.3, geometric mean (audit 2, optional a; idea also in audit 1, O1), and the sentence after it (audit 1, O3)

Old:
```latex
\sup_I|p|\le\Bigl(\frac{A|I|}{|E|}\Bigr)^{n-1}\sup_E|p|
\]
for all measurable $E\subset I$ with $|E|>0$ and all $p\in\HL$.
\end{theorem}

For $A=4$ this is \eqref{eq:T4} without a factor, for all ratios $|E|/|I|$.
```
New:
```latex
\sup_I|p|\le\Bigl(\frac{A|I|}{|E|}\Bigr)^{n-1}\exp\Bigl(\frac1{|E|}\int_E\log|p|\,dt\Bigr)\le\Bigl(\frac{A|I|}{|E|}\Bigr)^{n-1}\sup_E|p|
\]
for all measurable $E\subset I$ with $|E|>0$ and all $p\in\HL$, $p\ne0$.
\end{theorem}

The hypothesis implies $n\ge1/\theta$. For $A=4$ the theorem contains \eqref{eq:T4} without a factor, for all ratios $|E|/|I|$.
```

**3.** Section 1.3 (a) (audit 1, issue 3)

Old:
```latex
For them \eqref{eq:T4} is open if both the set and the list are general.
```
New:
```latex
For them \eqref{eq:T4} is open if both the set and the list are general, except for the sets of Theorem~\ref{thm:two}.
```

**4.** proof of Theorem 1.3, different frequencies (audit 2, optional a)

Old:
```latex
Since $\int\log|p|\,d\mu\le\log\sup_E|p|$, this proves the theorem for different frequencies.
```
New:
```latex
This is the first inequality of the theorem for different frequencies. The second one is clear, because $\int\log|p|\,d\mu\le\log\sup_E|p|$.
```

**5.** proof of Theorem 1.3, lists with multiplicities (audit 2, optional a)

Old:
```latex
So the inequality is true for $p_\nu$, and for $p$. This proves the theorem with $2K$ in place of $K$. \qed
```
New:
```latex
So the inequality is true for $p_\nu$. By \eqref{eq:weak} the functions $\log|p_\nu|$ are bounded in $L^2(I)$, and they converge to $\log|p|$ outside the finitely many zeros of $p$ in $I$. So they converge in $L^1(I)$, and the inequality is true for $p$. This proves the theorem with $2K$ in place of $K$. \qed
```

**6.** Remark 5.1 (audit 1, issue 2 and O1 = audit 2, issue 1 and optional e)

Old:
```latex
By Remark~\ref{rem:sharp} the cost $\beta(\delta)$ of one step is exact, but we do not know whether these costs can occur in all steps at the same time. For one progression with a large step the constant is smaller, see (b) in Section~\ref{ss:limits}.
```
New:
```latex
More precisely, for every $\eta>0$ the proof gives the base $e^{\beta(\delta)+\eta}$, $\delta=|E|/|I|$, in place of $A|I|/|E|$, if $\theta$ and $K$ may depend on $\eta$. For this one keeps $\beta(\delta)$ in \eqref{eq:spreadsteps}, and in the bound for $D_\mu(q_i)$ one uses $\log\frac2\delta\le\beta(\delta)+\log\frac\pi e$; this is the inequality $f(\delta)\le\delta f'(0+)$ for the concave function $f$ in Section~\ref{ss:beta}. For the geometric mean over $E$ this base is exact, because the costs $\beta(\delta)$ can occur in all steps at the same time. Let $I=[0,1]$, $\omega=2\pi M$ with an integer $M\ge1$, $p(t)=(1-e^{i\omega t})^{n-1}$, $x_0=\frac1{2M}$ and $E=\{t\in I\,\colon\ |\sin\frac{\omega t}2|\le\sin\frac{\pi\delta}2\}$. Then $|E|=\delta$, $|p(x_0)|=2^{n-1}=\max_I|p|$, and $D_\mu(p)=(n-1)\beta(\delta)$ for the uniform probability measure $\mu$ on $E$. For $n\ge2/\theta$ and large $M$ the frequencies $0,\omega,\dots,(n-1)\omega$ satisfy the hypothesis of the theorem. For the supremum over $E$ we do not know the best base. For one progression with a large step it is smaller, see (b) in Section~\ref{ss:limits}.
```

**7.** proof of Proposition 5.2 (audit 2, issue 3)

Old:
```latex
such that $\sum_iB_i|J_i|\le1+\eta'$ for $B_i=\sup_{J_i}w$.
```
New:
```latex
such that $\sum_iB_i|J_i|\le1+\eta'$ with numbers $B_i>0$ for which $w\le B_i$ on $J_i$.
```

**8.** after the proof of Theorem 1.5 (audit 2, optional d)

Old:
```latex
The proof gives the constant $(1+|G|)^{1/2}$. It is $1$ if $E$ is an interval.
```
New:
```latex
The proof gives the constant $(1+|G|)^{1/2}$. It is $1$ if $E$ is an interval. The theorem and its proof are true also for complex $\lambda_j$ with $\im\lambda_j\le0$, because Theorem~1.2 of \cite{L1} is proved for them.
```

**9.** reference [Rep] (from the two audits of the companion paper turan-constant-four-lists; same text as there)

Old:
```latex
report, 2026; the complete proof is in the file \path{targets/turan-measurable-sharp/constructor_A.md} of the repository that contains this paper.
```
New:
```latex
report, 2026, in the folder \path{targets/turan-measurable-sharp} of the repository that contains this paper. The proof in the file \path{constructor_A.md} has a gap in Lemma~7(a), which is closed in Section~3 of \path{audit_hostile_A.md}; another complete proof is in \path{blind_reconstruction_A.md}.
```

**10.** reference [L4] (asked for by the merger of the companion paper)

Old:
```latex
clustered frequencies and blocks of a progression}, companion preprint, version~1, 2026.
```
New:
```latex
clustered frequencies and blocks of a progression}, companion preprint, version~1.1, 2026.
```

**11.** `code/constants.py` (audit 1, issue 4 = audit 2, optional c): the lines on 4√2 ≤ 6, (3/2)² ≤ 3.65 and f(δ) = log(4/δ) − (log 2)/δ belonged to an older text and are removed; new are the numbers of Section 1.6, Lemma 3.2 and Remark 4.1. All lines are ok.
