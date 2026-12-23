Curated by Paata Ivanisvili

# Paper audit 2: "Smooth counterexamples to backward uniqueness for a degenerate evolution equation and for parabolic equations"

22 December 2026, PT. The verdict on the main theorems (Section 2) was written at 00:16, before the target folder was opened. The files of the other auditor were not opened.

**Audited file:** `main.tex`, md5 `4c720432e6a3a5f05c6cca2bc77a2d24`, 20 pages. The file was replaced at 23:25:01 on 21 December, seconds after my first checksum (`12bb80a7...`). Everything below refers to the new version; I also read a word diff of the two versions. The file compiles without warnings.

## 1. Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 1, MINOR 6

All theorems are correct as printed and their proofs are complete. The one MAJOR issue is credit: half of Theorem 1.4 has been known since 1967 for most sequences M, and the paper claims the whole equivalence as new. All fixes are changes of wording and references: `code_audit2/fixes.diff` (11 replacements, tested: 20 pages, no warnings).

## 2. The mathematics: every statement, own derivation

| Statement | Hypotheses | Proof complete and correct? |
|---|---|---|
| Theorem 1.1 | complete | yes |
| Corollary 1.2 | complete | yes; the positive half is Corollary B_M of the companion paper. Its hypotheses are met: a map of class C{M} satisfies the bounds there on every ball, with C_G = C, ρ = 1/C; no condition on A |
| Theorem 1.3 (C^∞: Proposition 2.1; all classes C{M}: Proposition 4.1 and Subsection 4.5) | complete | yes |
| Proposition 2.2 (also with f_0 ≠ 0), Subsection 2.3 | complete | yes |
| Remark 2.3(a), (b) | complete | yes; in (b) the constants C(m), m ≥ 2, depend on δ_0, but C(0), C(1), C'(1) do not, and this is what is used |
| Lemma 3.1, Lemma 3.2 | complete | yes; the quoted theorem on cut-off functions was re-derived |
| Proposition 4.1 | complete | yes; the constants in (4.4) do not depend on m and t_* |
| Lemmas 4.2, 4.3 | complete | yes |
| Lemma 4.4 | complete | yes; see below |
| Subsection 4.5, Remark 4.5 | complete | yes |
| Theorem 1.4 with Proposition 5.1, last sentence, and the inequality after the proof | complete | yes; credit: issue M1 |
| Theorem 1.5(a): Lemmas 6.1, 6.2, Proposition 6.3 | complete | yes |
| Theorem 1.5(b) | complete | yes; boundedness of the solutions is not needed, as claimed |
| Theorem 1.5(c): Section 7 with Lemma 7.1 | complete | yes; no circularity: C, C_m depend only on c and h, then k_0 is chosen, then ε_0 |
| Examples after Theorem 1.5 | complete | yes |

Points that I checked with special care:

1. *Lemma 4.4.* The change of variables gives (λτ + i√λ y − Ω(λ)) = r_0τ_0 − Ω(r_0) + V_0Ψ(w) exactly. The bound g'(χ) ≥ 0.19 min(χ,1) holds (for χ ≥ 1 because the quotient is at least (sin δ)/2 = 0.191). |1+αw| ≥ cos δ on both rays. |arg τ| ≤ arcsin(1/3) < π/8. The gradient bound for log|𝒥| uses |ξ| ≤ ϖ_0/4 and |z| < ϖ_0/2, so (4.13) applies.
2. *(W2) in Subsection 4.5:* 4/π − 1/4 > 1. *(W4):* Lemma 4.2(b) with Γ = √r ≥ 1; this is where log-convexity of M_l/l! enters.
3. *Replacement (4.5):* the new sequence is again strongly log-convex, not quasi-analytic, and not larger than M.
4. *Lemma 6.2:* 17/22 − 1/4 > 1/2; ‖T^{-1}‖ ≤ 2 + (9/4)‖Σ^{-1}‖; |ξ_0| > 44.
5. *Proposition 6.3:* the maximum points t̂(μ) are monotone; each scale is counted at most three times; the case N_k = ∞ is excluded correctly by 1/C_0(∞) = 0.
6. *Section 7:* supports of p_k, χ_k, η_k; factors e^{±D}; 3μ_{k−1} ≥ 2μ_k; F_0 is smooth at t_* and at −T_{k_0}/6.

Comparison after my verdict (I read `AUDIT.md` of the target folder and the verdict tables of the blind reconstructions A2 and A3, which were finished only tonight, not their proofs): the hostile audit and the three blind reconstructions find the corresponding statements valid. Together with the present audit every statement of the paper has at least two independent checks. I found no claim that goes beyond the sheet N181 and these files.

## 3. Numerical tests (`code_audit2/`, no proof uses them)

- `check_example.py`: (2.6)–(2.8) symbolically; then q is computed from u alone, by differentiating (1.6) numerically with 110 digits, for κ = 0.9, 0.1, 0.005. It agrees with (2.8), its reflection and 0 up to 10^{−69} (absolute) and 10^{−23} (relative, where |q| > 10^{−50}). u has no zeros on grids of 601 points for τ from 1 to 0.001. For κ = 0.1 the largest of the suprema of q, q_t, q_tt, q_x, q_tx on a grid falls from about 10^3 at t_* = 0.5 to 10^{−10} at t_* = 0.1 and to 10^{−84} at t_* = 0.02: q is small only for small t_*, as the paper says.
- `check_classes.py`: W from its contour integral (two contours agree to 10^{−26}; W_τ = −W_yy); (4.9) and (W2) hold with room; Lemma 4.3(iii) and (W4) for seven sequences M, two of them close to the quasi-analytic border.
- `check_descent.py`: (4.10), (4.11), (4.13) for 400 arbitrary probability measures m: Re D ≤ −0.35 min(σ²,|σ|), |𝒥| between 2.49 and 2.52.
- `check_blocks.py`: the construction of Section 7 with approximate eigenvectors: ⟨e,ψ⟩ = 1 and (Ae)' = −(I−P)e with relative residual 6·10^{−30}; Lemma 7.1(b); Lemma 6.2 for random and nilpotent P_*; the weak identity of Subsection 2.3 with residual 10^{−26}.

Two of my own scripts first gave wrong output (a step size that was too large for the fast phase; a contour that missed the critical point). Both errors were in the scripts, were found by built-in controls, and are corrected.

## 4. Issues

### MAJOR

**M1. The positive half of Theorem 1.4 is not new (credit).** H. Tanabe, J. Math. Soc. Japan 19 (1967), 521–542, proves: if A(t) is of class {M_k} in t, in the sense of resolvent bounds, then ‖∂_t^nU(t,s)‖ ≤ H_0H^nM_n(t−s)^{−n} for the evolution operator of u' + A(t)u = 0 (Theorem 3.1). He says that "quasi-analytic cases are equally treated". I read the statement, the conditions (1.1)–(1.4) on {M_k} and the assumptions (i)–(iii).
For coercive forms of class C{M} the assumptions hold: ∂_t^n(λ−A(t))^{-1} is a sum of products of resolvents V'→V and derivatives of the form, and m_im_j ≤ m_{i+j}. For strongly log-convex M, normalized by M_1 = 1, the only additional condition is M_{j+k} ≤ d^{j+k}M_jM_k. All derivatives of u vanish at T, so the Denjoy–Carleman theorem gives (i)⇒(ii) for such M, in particular for analytic forms.
The paper does not cite this and calls "the equivalence in Theorem 1.4" new. What is new: (ii)⇒(i), and in the other direction the removal of the growth condition and the case of indefinite A (Proposition 5.1). The blind reconstruction A2 found the same reference independently. **The sheet N181 has the same gap** (item (a) and "Novelty and credit").
*Fix:* M1a–M1d: three sentences in Subsection 1.3, the novelty sentence, a paragraph before Proposition 5.1, the reference.

### MINOR

- **m1.** Abstract: "the positive part is known" refers to an unpublished companion paper. New: "the positive part is proved in a companion paper".
- **m2.** Missing: K. Watanabe, *Sur l'unicité rétrograde dans les problèmes mixtes paraboliques; Cas de dimension 1*, J. Math. Soc. Japan 42 (1990), 377–386 (read). Backward uniqueness for u_t + D_x^{2m}u + … = 0 on an interval with regular, not necessarily symmetric boundary conditions, and a counterexample of Tychonoff's type for certain other boundary conditions. No conflict with Theorem 1.3: his leading coefficient is 1, here it is b², complex and not constant. The article is not mentioned in the target folder or on the sheet; the hostile audit there cites only his project report of about 1990, which calls Problem 3.4 still open.
- **m3.** Eden, Zelik and Kalantarov are cited only for the additional unknown. They also construct, when the spectral gaps are bounded, a smooth periodic coupling for which all solutions decay faster than exponentially (arXiv:1108.0217, Section 2). This is the closest known relative of Theorem 1.5 in infinite time. The gap condition in (b) also belongs there; the paper does not say whether (b) is new.
- **m4.** Missing: L. Hörmander, *A counterexample of Gevrey class to the uniqueness of the Cauchy problem*, Math. Res. Lett. 7 (2000), 615–624 (read). A coefficient in every Gevrey class of order > 1, also built from the heat kernel at complex points; whether non-quasi-analyticity is the exact condition is left open there.
- **m5.** Kannai–Raimondo do more than "study" quasi-analytic solutions: according to the abstract they prove quasi-analyticity in all variables and deduce uniqueness.
- **m6.** The operator of [NZ, Section 4] is the one in Aw_z = Q(w,w). The reductions that lead to (1.1) change it. Theorem 1.5(c) is not inherited automatically: with Z = f(A), a suitable f with values in [1, √2] turns the multiplication by s on (0,1) into an operator ZAZ with spectrum {2^{−k}} ∪ {0}, and then (b) gives uniqueness. One sentence is added.

The exact old and new texts are in Section 8.

## 5. Citations

Opened and confirmed: Lions–Malgrange (quotation of Problem 3.4 on p. 285, letter by letter; Theorem 1.1 with Hypothesis I; conditions (1.1)–(1.4)); Nazarov–Zumbrun (quotation; Theorem 1.3; Lemma 2.3; Corollary 2.2; Section 4); Johnsen, Remark 11; the problem list, Problem 27; Pliś 1960 (theorem, Jordan blocks, class C^m, slow and then fast decay, only positive frequencies); Alinhac 1981 and Matsumoto 1974 (both describe Pliś 1961, as stated); both companion papers (Corollaries B_M and C; Theorem 1.3; Section 6).
Bibliographic data of the other articles agree with Crossref, those of Tychonoff with the journal's site; those of Lyubič could not be confirmed (server not reachable), but they agree with the usual citation. Not opened: Pliś 1961 (no access; the paper says so), Agmon–Nirenberg 1963 and 1967, Bardos–Tartar, Davies, Dencker–Sjöstrand–Zworski, Friedman, Ghidaglia, Kukavica, Lyubič, Métivier, Miller, Tychonoff and the two books. The paper uses none of these in a proof, except the Denjoy–Carleman theorem and the theorem on cut-off functions, which are standard.

Search for earlier counterexamples (arXiv, Crossref, zbMATH by titles, general web search, in English and French): none found. The non-uniqueness examples of Miller, Mandache and Del Santo–Prizzi have coefficients of low regularity in time.

## 6. Writing

Clear and self-contained; no undefined symbol, no internal jargon, no overfull line. Author line, pdfauthor and Acknowledgments are as required. The abstract claims nothing beyond the theorems. ϱ has three local meanings (Theorem 1.5, Proposition 4.1, Lemma 6.1); this is harmless.

## 7. Optional, needs a second check

`code_audit2/optional.diff` (apply after `fixes.diff`; tested) adds a remark with proof: **Theorem 1.5(c) also applies to the reduced operator of the steady Boltzmann equation for hard spheres.** The linearized collision operator is −ν_0 + K, where ν_0 multiplies by a function between positive constants and K is compact (stated in K. Zumbrun, Springer Proc. Math. Stat. 237 (2018), 691–714, Section 2.1). For hard spheres ν_0 is an explicit continuous function; its formula is classical, but I did not check it in a source.
So the reduced operator is, modulo compact operators, the multiplication by ξ_1/(⟨ξ⟩ν_0), and Weyl's theorem gives essential spectrum in every window near 0. To be checked by the second reader: the formula for ν_0 in these variables, and the form of the reduction near a noncharacteristic equilibrium (Pogan–Zumbrun 2019, (4.4)). If the remark is used, the caveat of m6 is replaced by a reference to it.

## 8. Exact replacements

Each old text occurs exactly once in `main.tex` (md5 `4c72…`); the same changes are in `code_audit2/fixes.diff`. "After … add …" means that the old text stays and the addition follows it, in M1c, m2b and m4b after an empty line.

**M1a.** Old:
```
For forms that do not depend on $t$ the answer is yes \cite[Remark~11]{Jo}. Backward uniqueness for $u'=A(t)u$ with sectorial operators $A(t)$ is also posed in the problem list \cite[Problem~27]{OP}.
```
New:
```
For forms that do not depend on $t$ the answer is yes \cite[Remark~11]{Jo}. It is also yes for forms of class $C\{M\}$ if $M$ is strongly log-convex and quasi-analytic and $M_{j+l}\le C^{j+l}M_jM_l$ for all $j,l\ge0$, for instance for forms that are analytic in $t$. Indeed, Tanabe \cite[Theorem~3.1]{Ta} proved that the solutions are then of class $C\{M\}$ on $[\delta,T]$ for every $\delta>0$, and the Denjoy--Carleman theorem applies. So for such $M$ the implication (i)$\Rightarrow$(ii) of Theorem~\ref{thm:LM} is known. The question of backward uniqueness for $u'=A(t)u$ with sectorial operators $A(t)$ is also on the problem list \cite[Problem~27]{OP}.
```

**M1b.** Old:
```
As far as we know, Theorems~\ref{thm:main} and~\ref{thm:pde}, the equivalence in Theorem~\ref{thm:LM}, and Theorem~\ref{thm:A}(a) and~(c) are new.
```
New:
```
As far as we know, Theorems~\ref{thm:main} and~\ref{thm:pde}, the implication (ii)$\Rightarrow$(i) in Theorem~\ref{thm:LM}, and Theorem~\ref{thm:A}(a) and~(c) are new. Theorem~\ref{thm:A}(b) is a simple consequence of a gap condition; such conditions are well known in the theory of inertial manifolds, see \cite{EKZ}.
```

**M1c.** After
```
This is \cite[Lemma~2.3]{NZ}; it follows by mollification in $t$.
```
add
```
The next proposition contains the implication (i)$\Rightarrow$(ii) of Theorem~\ref{thm:LM}. For injective $A\ge0$, and under the additional condition on $M$ in Subsection~\ref{ss:known}, it also follows from \cite[Theorem~3.1]{Ta}. The proof below is an energy method as in \cite{NZ}. It uses neither the sign of $A$ nor that condition.
```

**M1d.** Old:
```
\bibitem{Ty}
A.~Tychonoff,
```
New:
```
\bibitem{Ta}
H.~Tanabe, \emph{On regularity of solutions of abstract differential equations of parabolic type in Banach space}, J. Math. Soc. Japan \textbf{19} (1967), 521--542.

\bibitem{Ty}
A.~Tychonoff,
```

**m1.** Old:
```
if and only if this class is quasi-analytic; the positive part is known.
```
New:
```
if and only if this class is quasi-analytic; the positive part is proved in a companion paper.
```

**m2+m3.** After
```
Positive results are in \cite{AN1,AN2,BT,Gh,Ku}.
```
add
```
Watanabe \cite{Wa} proved backward uniqueness for equations $u_t+(-\ii\partial_x)^{2m}u+\dots=0$ on an interval, where the dots stand for terms of lower order and the boundary conditions satisfy a regularity condition but need not be symmetric; for some other boundary conditions he shows, with a function of Tychonoff's type, that it fails. If $\mathcal A$ is positive with compact inverse and the gaps between its eigenvalues are bounded, there is a smooth bounded coupling $\Phi$, periodic in time, such that all solutions of $v'+\mathcal Av=\Phi(t)v$ decay faster than exponentially as $t\to\infty$ \cite{EKZ}. Here we need solutions that vanish in finite time.
```

**m2b.** After
```
Th\'eor\`emes d'unicit\'e pour l'\'equation de la chaleur}, Mat. Sb. \textbf{42} (1935), 199--216.
```
add
```
\bibitem{Wa}
K.~Watanabe, \emph{Sur l'unicit\'e r\'etrograde dans les probl\`emes mixtes paraboliques; Cas de dimension~1}, J. Math. Soc. Japan \textbf{42} (1990), 377--386.
```

**m4.** After
```
So a $C^\infty$ version, without Gevrey bounds, of our results on linear equations may be implicit there.
```
add
```
For the operator $\partial_t^2-2\partial_x\partial_y$, which is not elliptic, H\"ormander \cite{Ho2} refined an example of Alinhac and Baouendi: uniqueness in the Cauchy problem can fail if a term $a(t,x,y)u$ is added, where $a$ belongs to every Gevrey class of order larger than~$1$. He also starts from the fundamental solution of the heat equation at complex points, and he leaves open whether his condition on the class, which is stronger than non-quasi-analyticity, is essential.
```

**m4b.** After
```
\emph{The Analysis of Linear Partial Differential Operators~I}, 2nd ed., Springer-Verlag, Berlin, 1990.
```
add
```
\bibitem{Ho2}
L.~H\"ormander, \emph{A counterexample of Gevrey class to the uniqueness of the Cauchy problem}, Math. Res. Lett. \textbf{7} (2000), 615--624.
```

**m5.** Old:
```
Solutions of parabolic differential equations that are quasi-analytic in time are studied in \cite{KR}.
```
New:
```
Kannai and Raimondo \cite{KR} proved for parabolic differential equations with coefficients in quasi-analytic classes that solutions of moderate growth are quasi-analytic in all variables, and hence unique.
```

**m6.** Old:
```
up to unitary equivalence this is the operator $A$ of \cite[Section~4]{NZ}. The map $\cG$ is constructed for this purpose; it is not the collision operator.
```
New:
```
up to unitary equivalence this is the operator $A$ in the form $Aw_z=Q(w,w)$ of the steady Boltzmann equation \cite[Section~4]{NZ}. The further reductions that lead from there to \eqref{eq:main} change this operator, and we do not study the reduced operator. The map $\cG$ is constructed for this purpose; it is not the collision operator.
```
