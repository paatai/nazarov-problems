Curated by Paata Ivanisvili

# N129, paper `paper/turan-constant-four-lists`: paper audit 1

**Verdict: ACCEPT WITH FIXES** (fatal 0, major 0, minor 5, cosmetic 10)
Read: `main.tex`, md5 c70c4af82f50cb76f6729137de147c7a (932 lines, 21 pages), commit babe29bbb. Started: Wednesday 30 December 2026, 06:01 PT; finished 06:29 PT. I have not opened the report of the other auditor.

**Result in short.** Every proof of Sections 2-9 was derived again; no gap and no wrong constant. The three points of the task:
* *Joins:* Theorem 1.2 (common form of M4 and M5), Theorem 1.4 with the exact constant, Lemma 6.2, Lemma 4.1(b) and the use of Section 4 (line M) in Section 8.4 (line P) are correct (Section 4).
* *Hypotheses on the lists:* complete and used as stated in all theorems and corollaries. Only the abstract omits a condition: the spread n^{O(1)}/|I| for the blocks (issue 1).
* *The constant 4 without loss* is proved in Theorems 1.2, 1.4, 1.7 and Corollary 1.3, with e^{-cn}, c = delta_0^2/128000, in the first two (Section 7 gives even delta_0^2/64000 for k >= 2). In Theorems 1.1, 1.5 and Corollary 1.6 there is a factor, and the paper says so.
* *Improvement:* the number eps in Theorem 1.7 can be omitted (O1, proof of five lines).

## 1. Statements
| Statement | What was derived | Result |
|---|---|---|
| (2.1), Theorem 2.1 | degree and leading coefficient of g; h anti-Hermitian, UXU* self-adjoint, norm of the tensor product | VALID, given the quoted theorem |
| Prop. 2.2, (2.3)–(2.9) | Cauchy–Binet with m_r = λ_{k+1−r}+r−1; 1/∏l_i! = (∏m!)^{−1}(f^λ/\|λ\|!)/s_λ(1^k); ∂_s e^{tr HM} = M^{(s)}e^{tr HM}; common factor e^{itΣμ}; density of different zeros. By hand for k = 2, d = 1: R(X) = (∂_{h_1}−t_1) of the integral of Harish-Chandra, zero t_1 = c+1/(h_2−h_1), as in the paper | VALID, given the quoted theorem |
| Prop. 2.3 | d' = Σn_j, d = Σn_j−k(k−1)/2; (2.12) with a point z_0 | VALID |
| Lemma 3.1 | ν = (1^r) omits exactly the derivative l; Pieri; r!/(r−p)! ≤ C(r,p)r^p; Tr_{>q}A_j = C(m,j)/C(m,q)·A_q; the inequality (iii) for A ≥ 0; ‖M_0−t_s‖ = m_s | VALID |
| Prop. 3.2 | Cramer, Cauchy, \|β\|L ≤ S/2+2d+k−1 ≤ S+4ν, Σx^r/r! ≤ (ex/m)^m for m ≤ x | VALID |
| Lemma 4.1(a), (b) | (4.2) also for Re t outside [0,1]; Pólya with 2^{−1/d}; θ ≥ θ_0: 1−θ_0/2 = 1−c_0; θ < θ_0: 2(1+log 2)·0.04 = 0.1355, 4τ = 0.1δ_0, 0.236+e^{1/2}/4 = 0.648 | VALID |
| Lemmas 4.2, 4.3 | Phragmén–Lindelöf with (z+i)^{−(ν−1)}; Harnack 13/3, gradient 8/3, 208/9 < 23.2; (2.5/log 2+23.2)·3.79 < 102 | VALID |
| Prop. 4.4 | choice of a; k = 1: the t_s are the zeros of P_1 | VALID |
| Theorem 1.1 | B ≥ 64, w ≤ k, c(3.58+log(1/c)) = 0.0187 < 2/102 = 0.0196, e²/c = 3889 < 16³ | VALID |
| Prop. 6.1 | (1−c_0)/(1−c_0/2) ≤ e^{−c_0/2}; both cases d ≥ n/2, d < n/2; total 4e^{−c_0n/4+c_0n/8} | VALID: constant 4 without loss |
| Lemma 6.2 | T·S_{γ_1}…S_{γ_m} = 1; constants 1+log 64+log 400 = 11.15 < 12, (1/2+3/4)s_0 ≤ 2s_0 | VALID |
| Theorem 1.2 | order κ_* → κ_0 (independent of K) → θ → R → κ_1 → n_0; each step e^{(13+2s_0)n}(2R)^{−θn/K} = e^{−(l_0+1)n}; P ≤ e^{−c_0n/32}(4/δ)^{n−1}; c_0/64 = δ_0²/128000 | VALID: constant 4 without loss |
| Corollary 1.3 | open intervals and weak limits; exceptional elements as Λ_0 | VALID |
| Theorem 1.4 (Section 7) | pigeonhole with k intervals and k−1 gaps; Z, ϱ, (7.1) = ηδ_0/4; (7.2); orthogonality needs RGτ ≥ 16k/3; T = 16k(1264/(ηδ_0))^{k−1} gives 8kM/T − 4kM/T; RGτ ≥ 6kn (4896/816 = 6); A ≤ (4/δ)(1−c_0/2) because 1−11c_0/16 ≥ 1−c_0; exponent C(k² log n+k³ log(2/δ_0)) | VALID: constant 4 without loss, e^{−c_0n/8} with c_0/8 = δ_0²/64000 |
| Lemma 8.1, Prop. 8.2 | lowest and highest term; Σ(e/8m)^m = 0.3702 < 0.371; e^{1/8}/0.629 = 1.8015 | VALID |
| Lemmas 8.3, 8.4 | (8.3); g(0)+g(1) ≥ 1+cos χ ≥ 1, y* = g(0); capacity c of the lemniscate, sin(a/4) for an arc | VALID |
| Theorem 1.5, m_0 = 0 | \|E'\| ≥ (5/2)δ in Case 2; γ_0; Z_1, Z_2; ε ≤ γ_0/441; compact K_0; (8.6); 32/(0.999·0.498) = 64.32; Case 1: 21460, Case 2: 39013 ≤ 39100 < 15⁴ | VALID, also with N+S in place of N+n+S and with sup over ℝ for h\|I\| > 5/2 |
| Theorem 1.5, m_0 ≥ 1 (8.4) | \|E'\| ≥ (1−1/(2N))δ; (8.9) with i! ≤ j^i; 2.43·51^{3/2} = 885; (1−1/(2N))^{−4N} ≤ 16 for all N ≥ 1; e²+16e = 50.9; exponent 4(k−1)+4+4m_0 | VALID |
| Corollary 1.6 | parts of A outside the smallest interval of Λ can be omitted, the number of blocks does not grow | VALID |
| Section 9.1, (H), compactness | det of the translation; A_* finite; n = 1 gives K ≤ 1 | VALID |
| 9.2 (a), (b), (c) | s_{i+1} < y_i follows from the choice; sign of u is (−1)^i on (s_{i+1},s_i) | VALID |
| Lemma 9.1 | Plücker with A = ζ', B = x, C = ζ, D = b; sgn[ζ',ζ] = −σ_0 | VALID |
| 9.4: E_* is an interval | (i) n zeros of q_*'; (ii) n zeros of q_*'; Z_1 empty is covered by w_0 > 0 | VALID |
| 9.5, symmetric progressions | kernel C^{m−1}t^j, C²dt/dx = h/2, leading coefficient C^{m+1} | VALID |
| Theorem 1.7 | reduction at a maximum point b (part I' with \|E∩I'\|/\|I'\| ≥ \|E\|/\|I\|), c_n increasing; K ≤ c_n(l/\|E_*\|) by (1.6) | VALID; holds also with ε = 0 (O1) |
| (1.6), c_n, T_{n−1}(2r−1) ≥ ½ρ^{n−1}, "up to a factor 2n" | P_k(cosh t) ≤ e^{kt} gives c_n ≤ nρ^{n−1}; polynomials with one interval at the end of I | VALID |
| Section 1.3, examples (a)–(c) | not covered by (i)–(v): (a) its limit distribution is uniform, so Theorem 1.2 does not apply; all elements lie in one interval of length 3n, and the K of [L5] for A = 4, K = 2K_0(½ log 2), is larger than 10^4 (from the proof there); all gaps are longer than 2.19; not contained in one progression. (b) multiplicity n/2, one gap n+1, n/2 different elements. (c) about n/3 blocks; all gaps are longer than 2.19, their total length is about 4.5n | VALID: open as far as these theorems go; I know no other proof |
| Section 1.4 (cosh, sinh; constant P_j) | det = sinh(x_2−x_1) > x_2−x_1; Theorem 2.1 with d = 0 | VALID |
| Section 10 (example with step 4π, "4 is best possible") | numbers recomputed (Section 3, item 7); lists {ω}^n are admitted in all theorems, or limits | VALID |


## 2. Issues
Fatal: 0. Major: 0. Minor: 5 (numbers 1-5). Cosmetic: 10 (numbers 6-15). All replacements were applied together to a copy: every old text occurs exactly once, four runs of pdflatex, 21 pages, no warnings, no overfull boxes, all 84 labels keep their numbers.

**1. (minor) abstract, line 45.** Corollary 1.6 needs a spread of at most n^{O(1)}/|I|. Without this condition the third result of the abstract is not proved: Theorem 1.5 has the factor (S|I|)^{4 kappa}.

Old:
```latex
Up to a factor $e^{o(n)}$ it is true if the frequencies are, with few exceptions, the union of
```
New:
```latex
Up to a factor $e^{o(n)}$ it is true if the frequencies lie in an interval of length $n^{O(1)}/|I|$ and are, with few exceptions, the union of
```

**2. (minor) reference [Rep], line 919.** The file named there is not a complete proof: Lemma 7(a) of constructor_A.md has a gap (record: targets/turan-measurable-sharp/AUDIT.md, Section 1, 'constructor_A.md was not changed: read it together with audit_hostile_A.md, Section 3'). The theorem is right: the blind reconstruction has a complete second proof. The same sentence is in paper/turan-constant-four-sets, reference [Rep], line 541, and should be changed there too.

Old:
```latex
report, 2026; the complete proof is in the file \path{targets/turan-measurable-sharp/constructor_A.md} of the repository that contains this paper.
```
New:
```latex
report, 2026. A complete proof of Theorem~A is in the file \path{targets/turan-measurable-sharp/blind_reconstruction_A.md} of the repository that contains this paper. The first proof is in \path{constructor_A.md} in the same folder; its Lemma~7 is corrected in \path{audit_hostile_A.md}, Section~3.
```

**3. (minor) Section 1.4, line 154.** 'New here' claims more than was checked. I searched [KMT], [KP], [MTV], [ALTZ]: no such formula, but [ALTZ] has an appendix with matrix integrals. The rest of the section says 'we found no ...'.

Old:
```latex
New here are the representation \eqref{eq:Wstar} of the determinant by an integral over the unitary group and the bound that follows from it.
```
New:
```latex
In these papers we did not find the representation \eqref{eq:Wstar} of the determinant by an integral over the unitary group, nor the bound that follows from it. (In an appendix of \cite{ALTZ} integrals over complex matrices serve another purpose, a proof of the bilinear identity of the KP hierarchy.)
```

**4. (minor) Section 1.1, after (1.1), line 57.** (1.1) is stated for lists with repetitions; [L3, Theorem 1.4] is stated for different frequencies.

Old:
```latex
By \cite[Theorem~1.4]{L3} one can take $A=21$. For polynomials
```
New:
```latex
By \cite[Theorem~1.4]{L3} one can take $A=21$. (For lists with repetitions these theorems follow by a passage to the limit.) For polynomials
```

**5a. (minor) Section 1.1, line 57.** The question of the source of N129 (Nazarov 1992) is not mentioned. The companion papers [L1], [L2] quote it. Page 196 of the translation is taken from [L1].

Old:
```latex
It is not known whether $A=4$ is possible for all lists. In this paper we study
```
New:
```latex
Nazarov remarked in 1992 that the sharp constant is ``unknown even for the case of two intervals'' \cite[p.~196]{N1}. This case is settled, see below. For measurable sets it is not known whether $A=4$ is possible for all lists. In this paper we study
```

**5b. (minor) bibliography, line 903.** New reference for issue 5.

Old:
```latex
\bibitem[Na]{Na}
```
New:
```latex
\bibitem[N1]{N1}
F.~L.~Nazarov, \emph{On the theorems of Tur\'an, Amrein--Berthier, and Zygmund}, Zap. Nauchn. Sem. POMI \textbf{201} (1992), 117--123 (Russian); English transl., J. Math. Sci. (N.Y.) \textbf{78} (1996), no.~2, 195--198.

\bibitem[Na]{Na}
```

**6. (cosmetic) Section 1.1, line 63.** The factor (4|I|/|E|)^K of [L3, Corollary 1.3], K = o(n), is e^{o(n)} only for |E| >= delta_0|I|.

Old:
```latex
\eqref{eq:T4} is true if the gaps of $\Lambda$ that are longer than $2.19/|I|$ have the total length $o(n/|I|)$. So the open lists
```
New:
```latex
\eqref{eq:T4} is true, uniformly for $|E|\ge\delta_0|I|$, if the gaps of $\Lambda$ that are longer than $2.19/|I|$ have the total length $o(n/|I|)$. So the open lists
```

**7. (cosmetic) after Theorem 1.2, line 85.** The condition on the spread is missing in this sentence.

Old:
```latex
In particular \eqref{eq:bounded} holds if $\Lambda$ has at most $\kappa_0n$ different elements.
```
New:
```latex
In particular \eqref{eq:bounded} holds if the spread of $\Lambda$ is at most $s_0n/|I|$ and $\Lambda$ has at most $\kappa_0n$ different elements.
```

**8. (cosmetic) Section 1.3, (v), line 139.** 'at most theta n elements lie in one interval' can be read as 'in some interval'.

Old:
```latex
at most $\theta n$ elements lie in one interval of length $Kn/|I|$, where
```
New:
```latex
every interval of length $Kn/|I|$ contains at most $\theta n$ elements, where
```

**9. (cosmetic) Section 1.3, line 141.** (b) and (c) need even n.

Old:
```latex
Simple examples with $|I|=1$ and $|E|=\frac12$ are
```
New:
```latex
Simple examples with $|I|=1$, $|E|=\frac12$ and even $n$ are
```

**10. (cosmetic) Section 1.4, line 154.** The element 0.

Old:
```latex
then no element of the space has $k$ zeros on an interval without such zeros.
```
New:
```latex
then no element $\ne0$ of the space has $k$ zeros on an interval without such zeros.
```

**11. (cosmetic) proof of Lemma 4.2, line 384.** (1.6) is stated for n >= 2 only.

Old:
```latex
and \eqref{eq:interval} gives $|q(x)|\le(8|x|)^{\nu-1}$. Let $\im z\ge0$
```
New:
```latex
and \eqref{eq:interval} gives $|q(x)|\le(8|x|)^{\nu-1}$; for $\nu=1$ this is trivial, because then $|q|$ is constant on $\R$. Let $\im z\ge0$
```

**12. (cosmetic) reference [KP], line 886.** Version 2 is of 16 June 2026 (arXiv listing), not of 2023. The numbers 1.3 and 1.9 are right for version 2.

Old:
```latex
preprint, arXiv:2309.04645v2 (2023).
```
New:
```latex
preprint, arXiv:2309.04645 (2023); we use the numbering of version~2 (2026).
```

**13. (cosmetic) Section 7.3, second display, line 566.** Overfull box of 3.8 pt; same content, shorter.

Old:
```latex
k\log\frac{3eG}\varrho=k\log(6e\,GZ\log Z)\le Ck\Bigl(\log G+\log\frac{2k}{\delta_0}\Bigr)\le
```
New:
```latex
k\log\frac{3eG}\varrho=k\log(6e\,GZ\log Z)\le Ck\log\frac{2kG}{\delta_0}\le
```

**14. (cosmetic) proof of Lemma 6.2, 'Inversion of T', line 483.** Overfull box of 2.0 pt.

Old:
```latex
Then $(D-i\gamma)S_\gamma f=f$, and $|S_{\gamma_1}\cdots S_{\gamma_m}f(x)|\le\frac{|x|^m}{m!}\max_{[0,x]}|f|$.
```
New:
```latex
Then $(D-i\gamma)S_\gamma f=f$. For $x\in I$ we have $|S_{\gamma_1}\cdots S_{\gamma_m}f(x)|\le\frac{|x|^m}{m!}\max_{[0,x]}|f|$.
```

**15. (cosmetic) `code/constants.py`, last line.** The program tests Z >= 1632, the paper (Section 7.2) says Z >= 816. True in both cases.

Old:
```python
ok('Z>=1632: 2e log Z<=Z',2*e*log(1632)<=1632)
```
New:
```python
ok('Z>=816: 2e log Z<=Z',2*e*log(816)<=816)
```

### Optional improvements
**O1 (recommended, a stronger Theorem 1.7 with a proof of five lines).** The number eps in the assumption is not needed: it is enough that no real q has more than n-1 zeros in an open interval of length |I|. Then the steps 2pi/|I| and the gaps pi/|I| themselves are admitted, and the theorem contains [L3, Theorem 1.2] completely.
*Proof.* Let 0 < eta < |E|, and let I_eta be the interval of length |I|-eta with the center of I. The new assumption for I is the printed assumption for I_eta with eps = eta. So sup_{I_eta}|p| <= c_n((|I|-eta)/|E n I_eta|) sup_E|p|, and |E n I_eta| >= |E|-eta > 0. For eta -> 0 the left side tends to sup_I|p|, |E n I_eta| tends to |E|, and c_n is continuous. *The examples.* For steps h_i <= 2pi/|I| the functions C_i(x) = cos(h_i(x-x_0)/2) are positive on the open interval J_0 of length |I| with the center x_0, because |h_i(x-x_0)/2| < pi/2; the rest of the proof does not change. For gaps at most pi/|I| [L3, Corollary 2.2(b)] with l = |I| is stated for open strips and with equality (I read its proof). The replacements:

*O1a*, line 123. Old:
```latex
Suppose that for some $\eps>0$ no function $q\not\equiv0$ in $e^{-i\omega x}\HL$ that is real on $\R$ has more than $n-1$ zeros, counted with multiplicities, in an open interval of length $|I|+\eps$.
```
New:
```latex
Suppose that no function $q\not\equiv0$ in $e^{-i\omega x}\HL$ that is real on $\R$ has more than $n-1$ zeros, counted with multiplicities, in an open interval of length $|I|$.
```

*O1b*, line 127. Old:
```latex
each of them symmetric about $\omega$, with steps smaller than $2\pi/|I|$. It is also satisfied if the $\lambda_j$ are different and all gaps are smaller than $\pi/|I|$.
```
New:
```latex
each of them symmetric about $\omega$, with steps at most $2\pi/|I|$. It is also satisfied if the $\lambda_j$ are different and all gaps are at most $\pi/|I|$.
```

*O1c*, line 130. Old:
```latex
For example, $\Lambda$ may be a progression with step smaller than $2\pi/|I|$ in which
```
New:
```latex
For example, $\Lambda$ may be a progression with step at most $2\pi/|I|$ in which
```

*O1d*, line 45. Old:
```latex
no real sum has more than $n-1$ zeros on an interval slightly longer than $I$, then
```
New:
```latex
no real sum has more than $n-1$ zeros in an open interval of the length of $I$, then
```

*O1e*, line 156. Old:
```latex
The assumption of Theorem~\ref{thm:symmetric} says that $|I|$ is smaller than the critical length of a real space of exponential sums.
```
New:
```latex
The assumption of Theorem~\ref{thm:symmetric} says that $|I|$ is at most the critical length of a real space of exponential sums.
```

*O1f*, line 760. Old:
```latex
\subsection{Reduction to an extremal problem}
After multiplication by
```
New:
```latex
\subsection{Reduction to an extremal problem}
We may assume that for some $\eps>0$ no $q\not\equiv0$ in $e^{-i\omega x}\HL$ that is real on $\R$ has more than $n-1$ zeros in an open interval of length $|I|+\eps$. Indeed, let $0<\eta<|E|$, and let $I_\eta\subset I$ be the interval of length $|I|-\eta$ with the same center. The assumption of the theorem for $I$ is the present assumption for $I_\eta$ with $\eps=\eta$. We have $|E\cap I_\eta|\ge|E|-\eta>0$. If the theorem is true for $I_\eta$ and $E\cap I_\eta$, then it follows for $I$ and $E$ in the limit $\eta\to0$, because $c_n$ is continuous.

After multiplication by
```

*O1g*, line 768. Old:
```latex
Let $J_0=(b-l-\frac\eps2,b+\frac\eps2)$ with the number $\eps$ of the theorem.
```
New:
```latex
Let $J_0=(b-l-\frac\eps2,b+\frac\eps2)$ with this number $\eps$.
```

*O1h*, line 837. Old:
```latex
with $\sum_im_i=n$ and $0<h_i<2\pi/|I|$. We choose $\eps>0$ with $|I|+\eps\le2\pi/h_i$ for all $i$. Let $J_0$ be an open interval of length $|I|+\eps$ with the center $x_0$,
```
New:
```latex
with $\sum_im_i=n$ and $0<h_i\le2\pi/|I|$. Let $J_0$ be an open interval of length $|I|$ with the center $x_0$,
```

*O1i*, line 843. Old:
```latex
\emph{Small gaps.} If the elements of $\Lambda$ are different and all gaps are smaller than $\pi/|I|$, then they are at most $\pi/(|I|+\eps)$ for some $\eps>0$, and by \cite[Corollary~2.2(b)]{L3} no $q\ne0$ in $\HL$ has more than $n-1$ zeros in an open interval of length $|I|+\eps$.
```
New:
```latex
\emph{Small gaps.} If the elements of $\Lambda$ are different and all gaps are at most $\pi/|I|$, then by \cite[Corollary~2.2(b)]{L3} no $q\ne0$ in $\HL$ has more than $n-1$ zeros in an open interval of length $|I|$.
```

If O1 is taken, the sheet N129, Section "Measurable sets: the lists and the sets ...", item (f), changes in the same way: delete "for some $\varepsilon>0$", replace "in an open interval of length $|I|+\varepsilon$" by "in an open interval of length $|I|$", and "have steps smaller than $2\pi/|I|$" by "have steps at most $2\pi/|I|$".

**O2 (one sentence, after Theorem 1.1).** An example helps the reader: "For example, \eqref{eq:T4} is true if the spread is $O(n/|I|)$ and every element of $\Lambda$ has a multiplicity of at least $M_n$, where $M_n\to\infty$, uniformly for $|E|\ge\delta_0|I|$." (Here k <= n/M_n = o(n).)

## 3. Own derivations and tests
Every step of Sections 2-9 was derived again by hand; the table above gives the points where something can go wrong and the numbers that I found.
Programs: folder `n129_AUDIT_paper_lists_1_code/` (t1: item 3, t2: item 2, t3 and t3b: item 4, t4: item 5, t5: item 6; fixes.py: the replacements of Section 2 as a list).

1. The program `code/constants.py` runs, all 28 lines are "ok". Its last line tests Z >= 1632, the paper says Z >= 816 (cosmetic, see issues).
2. The conventions of the quoted theorem [KMT, MTV] were tested in the form (2.4), (2.5). For k = 2 the matrix R(X) was computed by quadrature on the sphere for (deg P_1, deg P_2) = (1,0), (1,1), (2,1), (0,3) and five complex X each. The stacked matrices R(X) - phi(X), phi(X) = det(f_i(x_j))/(x_2-x_1), have a common kernel vector (smallest singular value below 3e-13, the next one above 1). So w exists and does not depend on X, with the signs of the paper.
3. (2.2) and (2.10) hold in random cases with k = 2, 3, 4 (4000 cases for each list of degrees); the largest quotient of the two sides is 1.0 in the cases with d = 0 or k = 2.
4. Lemma 3.1 holds in random cases: k = 2, 3, 4 in double precision (3000 cases for each of 7 lists of degrees), and k = 4, 5, 6 with 80 digits (1500 cases for each of 4 lists of degrees); the largest quotient of the two sides is below or equal to 1.0 up to rounding. (My first run for k = 5 in double precision gave a quotient of 3000. That was the loss of all digits in the Wronskian for small mu_j; with 80 digits the maximum is 0.9999.)
5. Section 9: for four symmetric lists with n = 4, 5, 6 (with multiplicities; steps up to 6.2 < 2 pi, |I| = 1) the largest value q(1) under |q| <= 1 on E was computed by linear programming, for the best interval E and for 120 random unions of 2 or 3 intervals with the same measure (0.3 and 0.6). The union was never better than the best interval, as the proof says, and all values are below c_n(r).
6. Lemmas 4.1(a), 8.3, 8.4: 3000 random configurations each; largest quotient of measure and bound 0.90, 0.91, 0.73.
7. Numbers of Section 10: log cot(pi/20) = 1.8427, g = (1/2)log(7.4+sqrt(7.4^2-1)) = 1.3450 (at the end points of I; at the centre 0.8047), log 20 = 2.9957. As printed.

## 4. Joins of the two source texts
The printed text was derived without the source texts; then I read `constructor_M2.md` and `constructor_P.md` completely and compared. The hostile audits and the blind reconstructions of the two targets were not opened; the proofs that the paper takes from them (Lemma 4.1(b), Theorems 1.2, 1.4, 1.5) were checked from the printed text alone. All places in which the paper joins or changes the constructor texts:

1. **Theorem 1.2** (common form of M4 and M5; in no source file). Order of the constants: c_0, kappa_*, n_* from Prop. 6.1 (they depend on s_0, delta_0), kappa_0 = kappa_*/2 (independent of K), then theta, R, kappa_1 = 2/R (depend on K), then n_0. No circle. The spread s_0 n of the changed list is at most s_0 n~, the number of different elements at most kappa_0 n + K <= kappa_* n~. The step (6.2) needs only P <= e^{l_0 n}. The loss (4/delta)^(n~-n) <= e^{(theta n+K) l_0} <= e^{c_0 n/32} is smaller than the gain e^{-c_0 n/16}. So the exact constant 4 is proved, also with groups.
2. **Lemma 6.2** replaces the contour integral of M4. New proof (Taylor polynomial of e^{-icz}Tq and inversion of T): correct, constants 11.15 < 12 and 5/4 <= 2.
3. **Lemma 4.1(b)** (M5 has only "some c_0 < 1/5"): proof with explicit numbers, correct. It is used in Prop. 6.1 with delta_0, and in Section 7 with delta_0/2, where A <= 4/|E*| <= 4/(delta_0/2). Both uses are allowed.
4. **Lemma 3.1**: L without the factors 2 of M; partial traces in place of the alternating sums. Correct; Prop. 3.2 uses |beta|L <= S/2+2d+k-1.
5. **Theorem 1.4** (M3 has the factor e^{eps n}): the exact constant comes from A <= (4/delta)(1-c_0/2) on the set E*, |E*| >= (1-eta/2)delta. Montgomery-Vaughan is replaced by the trivial estimate 2/(RG) of the off-diagonal terms. Correct.
6. **Prop. 2.3** (polynomials at complex points, from P) is derived from Prop. 2.2 (from M) by the limit mu_j = eps j -> 0. The constant (2.11) is correct, since d' - d = k(k-1)/2 zeros go to infinity.
7. **Theorem 1.5**: the constructor has the factor 8 and equidistant points; the printed proof has Chebyshev points in a compact subset of E'' and Prop. 8.2 with 1.81, and the factor is 1. Correct. For m_0 >= 1 the constructor counts monotone pieces and has an unspecified C; the printed proof (Section 8.4) uses Cauchy's estimates and Lemma 4.3 (from M) with S >= spread and the constant 102: Q = 204N(S+n)/delta is consistent, and 15 is right.
   **Theorem 1.7**: the constructor moves the left part of the set to the right, the paper moves the right part and the zeros Z_2 to the left and keeps q(b). The sign conditions (Lemma 9.1) and the two cases (i), (ii) are complete. The step to c_n(r) uses (1.6) only.
8. Notation: d, k, S, delta, t_s, tau_s, B, D, Q, K, J, w are used with different meanings in Sections 2-10, always declared again. No clash inside one section, with one exception that is harmless (D is d/dz and max{d,1} in Section 8.3/8.4).

## 5. Quotations and credits
Opened and compared:
* [KMT] arXiv:2405.20229v2: Theorem 2.5 (= [MTV, Theorem 7.1]) and Theorem 4.1, definition of T_lambda(u) with u+z_s (so t_s = -z_s), Plücker coordinates: as quoted. [MTV] arXiv:0801.3120, Section 7: K_1, ..., K_N different, b_1, ..., b_k different: this is exactly the case "t_s different, mu_j different" that Section 2.1 uses. Correct.
* [KP] arXiv:2309.04645v2: Theorem 1.3 (universal Plücker coordinates), Theorem 1.9 (disconjugacy theorem): as quoted. Version 2 is of 16 June 2026, not 2023 (see issues).
* [Fr] arXiv:2606.24823: Theorem 1.2 has the geometric mean and an absolute constant C without a value: as quoted. [NSV] Section 2: Markov's "moving zeroes" for polynomials: as quoted.
* [L1] Theorem 1.3 and Corollary 1.4(b): c_n(r), 49/60, n rho^(n-1): as quoted. [L2] Theorem 1.1: as quoted (there even with the factor 1/2). [L3] Theorems 1.1, 1.2, 1.4, Corollaries 1.3, 2.2(b), Remark 4.2: as quoted. [L5] Theorem 1.3: as quoted (A = 4 is admitted, since the theorem has every A > 2). [Rep] Theorem A: the statement is as quoted, the reference is not (issue 2).

## 6. The sheet N129
Read: `problems/N129-sharp-constant-in-tur-n-s-lemma/problem.tex`, md5 fb65b61d63b4690078df421d52c7c360, Section "Measurable sets: the lists and the sets for which the constant 4 is known", the introduction, "What is open", "Checks and records".
* (a) = Theorem 1.2 and Corollary 1.3, (b) = Theorems 1.4 and 1.1, (d) = Corollary 1.6 (with the condition on the spread, which the abstract of the paper omits), (f) = Theorem 1.7: same hypotheses, same constants. (e) = [L3]. Correct.
* "Proof in brief of (a), (b) and (d)" and "of (f)": correct descriptions of Sections 2-9.
* The three examples, the numbers 6.31, 3.84 and 20: correct (e^{1.8427} = 6.314, e^{1.3450} = 3.838).
* The sentence "The common form of (a) with e^{-cn}, the range n^{1/3} in (b) ... have no independent check yet" has to be changed when the paper is final: both were derived again here, result VALID.
* The sheet quotes Theorem A as "first report of `targets/turan-measurable-sharp`". Correct; see issue 2 for the files.
* If O1 is accepted, item (f) changes as described there.

## 7. Formal points, programs
* First page and pdfauthor "Curated by Paata Ivanisvili"; sentence on the proofs in the acknowledgments; no other product names, no e-mail addresses; first lines of the files correct.
* Four runs of pdflatex from the sources: 21 pages, no undefined references, two overfull boxes (2.0 and 3.8 pt, as STATUS.md says; issues 13, 14). The text of the new PDF is the same as that of `main.pdf`.
* 23 references, all cited, none missing. Crossref data agree, as far as Crossref has them, for [ALTZ], [CMP], [Co], [HC], [IZ], [KMT], [MTV], [Tr], [TY], [GM], [Ra]. MathOverflow 277771: D. Serre, 2 August 2017, the weaker property in his edit is the inequality quoted in Section 1.4.
* `code/constants.py`: 28 times "ok". `targets/turan-constant-four-M/code_integration/check_paper.py`: runs, quotients below 1.

## 8. Not checked
* Not opened: [Na] (Theorem 1.5 with 316 is quoted as in the final papers [L1]-[L3]), [Po] (page numbers), [Ra, Theorem 5.3.2], [GM, Example III.1.2], [Co, Chapter 3], [Re], [Tu], [HC], [IZ]. The facts used from them are classical (Pólya's inequality; the capacity sin(a/4) of an arc and its minimality; the factorization, which is proved in Section 9.5 for the lists that are used).
* The proofs of [L1, Theorem 1.3], [L3, Theorems 1.1, 1.4], [L5, Theorem 1.3] and [Rep, Theorem A] were not read again; only the statements were compared. Of [L3] I read the proof of Corollary 2.2(b).
* The theorems of [KMT] and [MTV] were compared in the sources, their proofs were not checked. The test in Section 3, item 2, confirms the form in which they are used for k = 2.
