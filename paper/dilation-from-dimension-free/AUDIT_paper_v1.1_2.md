Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 1, cosmetic 3. Paper auditor 2 of paper/dilation-from-dimension-free, version 1.1 (N104), additions only. main.tex md5 d40664d063a7a4eba59505930c5a2699, sheet problem.tex md5 136aa62c4e2e9e9c40bfda7cdcde4856. Time: 29 December 2026, 23:01 PT. n104_AUDIT_paper_1.md was not opened.

## 1. Statements

| statement | verdict | what was checked |
|---|---|---|
| Lemma 7.1 | VALID | N^{1/n} concave; null set F∖A; Case 1 (mixture of indicators of (a,t)); Case 2 (b=min F, at most one gap); monotonicity in Y. Also 43992 random cases, n≤6: no violation, equality occurs |
| Section 7.2, s-concave form of Theorem 2.1 | VALID | s≤½, density ψ with ψ^{s/(1-s)} affine; s=1/n gives ψ=ℓ^{n-1}. Compared with the text in Fradelizi 2009, Section 4 |
| Theorem 7.2 | VALID | n=1 separately (s=1 is not allowed in the localization theorem); semicontinuity; point mass excluded; I⊂K; no atoms |
| Proposition 7.3 | VALID | all four examples. Without (M): T(A,K) passes to preimages; (E) because T and [x,z)⊂A give A=K; lines through x∉Q meet Q in a countable set, so (5.1) is unchanged |
| Remark 7.4 | VALID | t≤|x-y|/R; C=1-δ is admissible and is the smallest possible C (t=1) |
| New sentences: abstract, Section 1.4, first paragraph of Section 7, last sentence of 7.2 | VALID WITH FIXES | issues 1 to 3 |
| Sheet: header, Theorem on the implication, its proof, the paragraph "What this says", novelty, records | VALID | same proof as in the paper; one record line has to be changed after the audits |

My own example without (M) (part A below, written before I read the proposition) confirms the statement. The example of the paper is simpler and better: the null set Q does the same as my open set N of small measure, and no maximal inequality is needed.

## A. My own example without (M), written 29 December 2026, 22:57 PT, before I read Proposition 7.3

(Afterwards only the equation numbers were corrected: (1.1) dimension-free, (1.2) log-concave, (1.3) sharp, (1.4) the pair D⊂A.)

Wanted: an assignment A ↦ A^♮ with (P), (E) and (1.1) (even (1.2) for all log-concave ν, in all dimensions) for which (1.3) fails.
*Idea.* In the proof of Theorem 1.4 monotonicity is used only to add the points to the right of x to A. Without it (E) says nothing about a point x from which no full one-sided segment starts.
*Definition.* Let S(A) be the set of all x∈A such that for every line L through x either |(L∩K)∖A|=0, or |[x,x']∖A|>0 for all x'∈L∩K, x'≠x. Let A^♮ = A_δ ∪ (A^♯∩S(A)).
- (1.2), (1.1): A^♮⊂A^♯, because A_δ⊂A^♯.
- (P): true for A_δ and A^♯. For S: if P is constant on a line L~ through x, then L~∩K~⊂P^{-1}(A). Otherwise P: L~→L is an affine bijection with P(L~∩K~)⊂L∩K, and both alternatives pass to L~.
- (E): let K=(y,z), x∈A^♯∩S(A), [x,z)⊂A. Then |K∖A|=0, so A_δ=A and x∈A_δ. For A_δ the property (E) is Lemma 6.1.
- Measurability: A∖S(A) is the projection of a Borel set (the lengths are Borel functions of x, direction, x'), hence analytic.
- (1.3) fails: take D_1=(0,u)⊂A_1⊂(0,1) as in Section 5.5, |A_1|≤u^δ+ε. Let N⊂(0,u) be open, dense in (0,u), |N|≤η, and A=A_1∖N. Let D be the set of all x∈(0,u)∖N with |[x,y]∩N|≤δ|x-y| for all y∈(0,1). By the one-sided maximal inequality |D|≥u-3η/δ. Clearly D⊂S(A). Claim: D⊂A^♯. To the left of x only N counts, and x is in the core of (0,1)∖N, hence in its ♯-core. To the right let ν live on [y',z'], z'>u, p=ν([y',u]), q=ν([y',x]). Then ν(B_1)≤1-p^δ by (1.4), and ν(N∩(x,u])≤p(1-(q/p)^δ) (♯-property for N and the normalized restriction of ν to [y',u]). The sum is ≤1-q^δ, because p(1-θ^δ)≤p^δ(1-θ^δ) with θ=q/p. So |A^♮|≥u-3η/δ and |A|≤u^δ+ε<δu+1-δ: (1.3) fails for n=1, and by (P) for the projection of the cube to one coordinate in every dimension.

## 2. Issues (line numbers of main.tex)

**Issue 1 (minor). Lines 130 and 405.** The second statement of Theorem 1.4 contains two inequalities, (1.2) and (1.3). Section 7 proves only (1.3); for (1.2) Section 6.1 quotes Nazarov, Sodin and Volberg. Line 130, old: `In Section~\ref{sec:direct} we give a proof of the second statement that does not quote it.` New:
```latex
In Section~\ref{sec:direct} we give a proof of \eqref{eq:sharp} in the second statement that does not quote it.
```
Line 405, old: `In Section~\ref{ss:proofE} the second statement of Theorem~\ref{thm:E} was obtained from` New:
```latex
In Section~\ref{ss:proofE} the inequality \eqref{eq:sharp} in the second statement of Theorem~\ref{thm:E} was obtained from
```

**Issue 2 (cosmetic, credit). Line 409.** The two cases in dimension one (gaps with the near end point in the core; the one gap at the end where the density is large) are Fradelizi's, too. Different is only the last step: he adds over the gaps with a convex function, the paper uses the explicit bound and monotonicity in Y. Old: `with a different computation in dimension one` New:
```latex
with a slightly different summation in dimension one
```

**Issue 3 (cosmetic). Line 451.** The lemma of Kannan, Lovász and Simonovits is for lower semicontinuous functions. An open set in place of A is not enough by itself; one also needs an approximation on the side of the core (open sets between the cores for δ and δ'>δ, or continuous functions and a limit). Old: `if $A$ is first replaced by an open set.` New:
```latex
after an approximation of $A$ and $A_\delta$ by open sets.
```

**Issue 4 (cosmetic). Line 455.** The assignment depends on n and K, too. Old: `there is an assignment $A\mapsto A^\flat\subset A$ with universally measurable values` New:
```latex
there is an assignment $A\mapsto A^\flat\subset A$, for all $n$, $K$ and $A$ as in Definition~\ref{def:op}, with universally measurable values
```

## 3. Optional (new texts, read only by me)

**O1. Proposition 7.3, case (P), n=1.** The proposition makes no claim for n=1 if (P) is dropped. There is an example, so (1.3) is false for every n≥1 in all four cases. New text for this case:
```latex
\emph{Without \pP:} $A^\flat=A$ for $n\ge2$. For $n=1$ let $A^\flat$ be the set of all $x\in A$ such that $|[y,x]\setminus A|\le\delta|x-y|$ for all $y\in K$ with $y<x$, and such that \eqref{eq:sharpdef}, with $y$ and $z$ exchanged, holds for all $y\le x\le z$ in $K$ and all $\nu$. Property \pM\ is clear. The argument of Section~\ref{ss:compare} uses only the density of $A$ to the left of $x$, so $A^\flat\subset A^\sharp$, and \eqref{eq:df} holds. In \pE\ the complement of $A\cup[z,z')$ lies to the left of $x$. So for $x'\in[x,z')$ the first condition follows from that for $x$, and the second one is trivial. For the sets of Section~\ref{ss:small} we have $D_1\subset A_1^\flat$, because $D_1=(0,u)\subset A_1$; so \eqref{eq:sharp} is false for $n=1$. (Property \pE\ is used here as it is stated, for prolongations to the right. Its mirror image follows from \pP, which is not assumed now.)
```
Then the statement becomes "for which (1.3) is false for every n≥1", and its last sentence is not needed.

**O2. Remark 7.4.** One may write "with $C=1-\delta$" for "for a suitable $C$": $(1-t)^\delta=1-\delta t-\sum_{k\ge2}c_kt^k$ with $c_k\ge0$ and $\sum_{k\ge2}c_k=1-\delta$.

## 4. Sheet

The theorem on the implication, its proof (Steps 1 to 3), the four examples and the paragraph "What this says, and what it does not say" are correct and agree with the paper. In particular the sheet says that for A ↦ A_δ and n≥2 this is not a passage from (1.1) to (1.3), and the label stays partial. After the audits change the record. Old: `(version~1.0 is final and passed two independent paper audits; version~1.1 contains Theorem~\ref{t:impl} as well, and the paper audit of this addition is pending)` New:
```latex
(version~1.1, 12~pp.; paper final, passed two independent paper audits; it contains Theorem~\ref{t:impl} as well)
```

## 5. Sources and formal points

Opened: Fradelizi, arXiv:0807.0080, Section 4 (it states the theorem of Fradelizi and Guédon for s∈[-∞,½], in the form that is used). In `targets/dilation-self-improvement/` only the lines of the blind reconstruction on the localization lemma. Not opened: the papers of Bobkov–Nazarov, Fradelizi–Guédon, Nazarov–Sodin–Volberg, Kannan–Lovász–Simonovits, Lovász–Simonovits. The parts of version 1.0 were read as far as Section 7 uses them; they were not audited again.
The data of [KLS], [LS] and [FG] agree with the Crossref records.
The texts of issues 1 to 4, and also O1, were put into private copies; both compile without undefined references or overfull boxes.
Build of the audited file: 12 pages, no undefined reference, no overfull box; the PDF agrees with main.tex. Author line, pdfauthor and acknowledgments are as required. No e-mail address.
