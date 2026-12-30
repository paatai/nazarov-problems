Curated by Paata Ivanisvili

# Paper audit 1: `paper/nodal-four-arms` (N096, N225)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 3 (credit and state of the art, Section 1), cosmetic 6. All theorems and all proofs are correct. Read: main.tex md5 5483fa18cd59c2b026953c3d69a704dc, commit 288ab1c94, 25 pages, every line, and the PDF (same text). Started 30 December 2026, 00:52 PT; finished 01:07 PT. The report of the other auditor was not opened. For the numbers of the program and for the credit I looked at `targets/nodal-variance-power/`.

## 1. Statements

| Statement | Result | What I checked |
|---|---|---|
| **Theorem 1.1** | VALID | given (Q4) = Theorem 8 of `nodal-domains-bounded`; a = c_Q/4000 |
| **Theorem 1.2**, f_n and F | VALID | κ < min{a/5, 1/20}, Y = n^{1/5}, resp. R^{1/5} |
| **Theorem 1.3** | VALID | every exponent, last scale 2L_I ≤ κ_0n |
| (Q1)–(Q3), (Q5)–(Q7) | VALID | formulation and hypotheses; (Q3) through envelopes of min(Φ,M) |
| Lemmas 2.1, 2.2 | VALID | classes of points modulo ±, entire functions on the circle |
| Lemma 2.3 | VALID | factors h^{−5}, h^{−8} (determinant h^8/3); limits h → 0; test 3 |
| Lemma 2.4 | VALID | 4n−2 < 6n−10 for n ≥ 5; coprime quadratic forms |
| Lemmas 2.5, 2.6 | VALID | h·h^{−3}(h+ε)²ε min(ε,h³) integrates to ≤ Cε²; density CA³ |
| Lemma 2.7 | VALID | four steps; Step 2 even gives ϱ⁴; P(Ω^c) ≤ Cr⁵n^{−1/40} |
| Lemmas 3.1–3.4 | VALID | R^{2.02}λ⁷ = R^{−0.08}; 8/5/4/2 times Mδ; terminals ≤ 1+K_R; N ≍ γ²R |
| Lemmas 4.1, 4.2 | VALID | derived again; test 1 (exact enumeration) |
| Proposition 4.3 | VALID | through (E1)–(E4) |
| (F1)–(F4), (5.1), (5.3) | VALID | signs of T_1, T_2, T_3; jump 2 → 1 at the own zero |
| Lemma 5.1 | VALID WITH FIX | one position of the critical point is not mentioned (change 4) |
| Proposition 6.1 | VALID | all five terms; (c) in both cases m ≥ 1, m < 1 |
| Lemma 7.1, Section 7.2 | VALID | (U3) Cases 1, 2; (U2) with ϱ^{−8} = CM⁸R^{0.2} |
| Lemma 8.1, Proposition 8.2 | VALID | matchings, parity at −x, conditions/parameters 5/3, 3/2, 6/5 |
| Lemmas 8.3, 9.1, 9.3 | VALID | m ≥ 5; limits u(q)/δ → −g(x), v(q) → g(x); δ²ρ log ρ ≤ Cδρ |
| Lemma 9.2 | VALID | ratio e^{2/3} < 2, ∫g² ≤ n, 3.264 ≤ 3.3; test 2 |
| Lemma 9.4 | VALID | e_1^{3−2−1/2}; exponent (4−m)/2 |
| Sections 11.1–11.3 | VALID WITH FIX | jump table; 6/5, 5/4, 4/3, 3/2, 3/2, 2/1; one reason too short (change 5) |
| Introduction | VALID WITH FIX | changes 1, 2, 3, 6, 7, 8 |

## 2. Places that needed most care (own derivation, in the order of STATUS.md)

1. **(Q4) and Lemma 2.7.** Theorem 8 of NDB is quoted with its hypotheses (r-arcs in the closed disc about the start, second moment, r ≥ 1). For r ≤ n^{1/400}: on Ω the flow moves {f = 0} into {F = 0} by at most η/2; end points stay ≥ r−2 ≥ r/2 apart, and each image contains an r/2-arc. On Ω^c: r·r^{5/2}n^{−1/80} ≤ C. Long spans: m ≥ R/(4r) pieces, so E K_R ≤ C(r/R)(R/r)²r^{1−c_Q}.
2. **Lemmas 2.3–2.6.** In (c) I recomputed ∫e = 0, ∫te = 1/24, ∫k = 1/24. The smallest eigenvalues for F stay ≥ 2·10^{−4} (a) and ≥ 1.3·10^{−5} (c) for 0 ≤ h ≤ 1 (test 3).
3. **Lemma 4.1.** The set T is fixed before the exploration, so the revealed signs are fair under P; the maximum over the 2^k sets costs (k+1) log 2. No property of Q is used.
4. **Lemma 5.1, (5.3).** Gaussian divergence theorem for ΘF_pV_p: E F⟨DΘ,V⟩ = E ΘFδ(V) − jumps. When s_p increases through 0, b_p goes from 2 to 1 only if two different clusters with terminals meet; this gives +γh_0 times the main term.
5. **Section 6.3 (c).** ‖S_c‖² ≤ Σa_y²(L_yy²+m_y^{−1}Σm_zL_yz²) with L_yy = d′/(1+md′). After the sum over p: W = d·min(d,G)/(m(1+md)³). For m ≥ 1, d < ½ one needs G ≥ 1/d−1 ≥ 1/(2d). Then (m′)²W ≤ Cτ^{−2}(1+m)G.
6. **Section 6.4 (d).** m|c_y| ≤ d′^{−1/2} ≤ (1+G_y)^{1/2}; at most the four points p, y, z, x; γ⁴M R^{0.6}τ² ≤ τγR.
7. **Section 7.2.** (U3), Case 2: E_vδ_0(f(y_p)) ≤ C/δ and the unconditioned count (Mδ)² give CM²δ. (U2): between ϱ and 1 the density d^{−8} costs only R^{0.2}M⁸.
8. **Proposition 8.2.** ∫N(f_y)H_mφ dy = ΣJ_jH_{m−1}(y_j)φ(y_j), J_j = 2ε sgn P(x_j,q), |det G′| = δ|P||det∇²f|. For odd n, ε and P both change sign at −x. If all branches end at −x, both changes cancel and ε = 0.
9. **Lemmas 9.3, 9.4.** H_k(a+b) = ΣC(k,i)h_{k−i}σ^iH_i(b/σ); the high modes of v are independent of u, of the condition at x and of the type computed from the low modes; θ² ≤ CL/D.
10. **Section 10.** (δΠn^η)^{1/2} = n^{−3ε/8}; [3−η(m−4)]/2 ≤ 0; last scale (Πδ)^{1/2} = n^{−ε/2}.
11. **Section 11.** Strands: closed curves before/after for all patterns (2,3), (4,1), (1,2), (3,4), none. The area π(R/2)² gives πR²/4; the boundary zone R·Y·(δR)^{1/2} = o(R²).

## 3. Necessary changes (old text → new text)

All of them were compiled together in a scratch copy: 25 pages, no warnings, no number of a statement or an equation changes.

**1 (minor, credit) — abstract and Section 1.3, "The theorem of Chen".** I opened his text (commit 0f580b33, file PROOF.md). Besides the entropy, the V_p and the conjugation it contains: the rectangles with strictly concave fibres (Lemma 3.3 here), the graph with terminals and the numbers b_i, Lemma 4.1 with the same colouring identity and the same constant 5, Lemma 4.2, the weights with the exponent −1/3 and R^{−6}, the facts (F1)–(F4), the five terms of Section 6, and the integration by parts in which the own zero gives the Palm law. He also proves that the mean number of crossing clusters is o(R). The text names only a part of this, and "We do not quote anything from his text" can be misread.

Line 56. Old:
```latex
For the random plane wave B.~Chen had proved that the probability tends to $0$.
```
New:
```latex
For the random plane wave B.~Chen had proved that the probability tends to $0$; we follow his method.
```

Line 112. Old:
```latex
The method of our Sections~\ref{s:entropy}--\ref{s:divergence} is his: the relative entropy of the signs of the near-critical values, the directions $V_p$ of Section~\ref{s:directions}, and the conjugation that is used for their divergence. We do not quote anything from his text; all statements are proved here.
```
New:
```latex
Our proof of Theorem~\ref{thm:arms} follows his plan, and the main steps are his: the switches, the finite graph with its terminals and the numbers $b_p$ (Section~\ref{ss:switches}); the exploration with random colours and the relative entropy of the signs (Lemmas~\ref{lem:explore} and~\ref{lem:entropy}); the weights $m^\tau$, the directions $V_p$ and the integration by parts, in which the own zero of a switch gives the Palm law (Section~\ref{s:directions}); and the conjugation that is used for the divergence of $V_p$ (Section~\ref{s:divergence}). No step relies on his text; all statements are proved here.
```

Line 112. Old:
```latex
The number of large clusters is not bounded in our situation; that it is smaller by a power than the number of the saddles that can be switched follows from our estimate for the number of long nodal arcs \cite[Theorem~8]{NDB}, see (Q4) below, and this gives the rate $R^{-a}$.
```
New:
```latex
The number of large clusters is not bounded in our situation. Chen shows by an ergodic argument that it is $o(R)$ in the mean. That it is smaller by a power than the number of the saddles that can be switched follows from our estimate for the number of long nodal arcs \cite[Theorem~8]{NDB}, see (Q4) below, and this gives the rate $R^{-a}$.
```

**2 (minor) — Section 1.1, after (1.1).** The best known upper bound is not stated; [VU] and the sheet N096 (Theorem 3) say that 5/2 can be lowered.

Line 68. Old:
```latex
for large $n$ \cite[Theorem~1]{VL}, \cite[Theorem~1.1]{VU}.
```
New:
```latex
for large $n$ \cite[Theorem~1]{VL}, \cite[Theorem~1.1]{VU}; the exponent $\frac52$ can be lowered by a positive number that is not explicit \cite[after Theorem~1.2]{VU}.
```

**3 (minor) — after Theorem 1.2.** The previous bounds for the plane wave are missing. Insert after the end of the theorem (line 96):
```latex
For the random plane wave the bounds $cR\le\Var N(R;F)\le CR^{5/2}$ for large $R$ were known \cite[Theorem~2]{VL}, \cite[Theorem~1.1(b)]{VU}.
```

**4 (cosmetic) — proof of Lemma 5.1, structure of K.** If y_y = z lies on the circle, P_z and P_{y_y} are equal, not independent; the set is still of dimension D−2.

Line 476. Old:
```latex
those with two tangencies, or with a tangency and $s_y=0$, a set of dimension at most $D-2$. Here one uses that $P_z,\partial_\tau P_z,\partial_\tau^2P_z$, and the pairs at different points, are independent, by Lemmas~\ref{lem:sep} and~\ref{lem:close}.
```
New:
```latex
those with two tangencies, or with a tangency at $z$ and $s_y=0$ for a point $y_y\ne z$, a set of dimension at most $D-2$. If $y_y=z$, then $f(z)=0$ and $\nabla f(z)=0$ at a point of the circle, and this is again a set of dimension at most $1+D-3$. Here one uses that $P_z,\partial_\tau P_z,\partial_\tau^2P_z$, that $P_z,\partial_1P_z,\partial_2P_z$, and that the vectors belonging to two different points are independent, by Lemmas~\ref{lem:sep} and~\ref{lem:close}.
```

**5 (cosmetic) — Section 11.2, first sentence.** Two nested curves can enclose the same critical point; the reason has to be the nodal domain.

Line 904. Old:
```latex
$N(R;F)$ is at most the number of critical points of $F$ in $D_R$, because each closed nodal curve encloses one.
```
New:
```latex
$N(R;F)$ is at most the number of critical points of $F$ in $D_R$: a closed nodal curve is the outer boundary of a nodal domain, which contains a critical point, and different curves belong to different domains.
```

**6 (cosmetic) — Section 1.4.** The factor δp_0 is missing.

Line 121. Old:
```latex
see \eqref{eq:identity}: it is the integral over $x$ of the Palm mean of
```
New:
```latex
see \eqref{eq:identity}: up to the factor $\delta p_0$, with $p_0$ the density of $(f(x),\nabla f(x))$ at $0$, it is the integral over $x$ of the Palm mean of
```

**7 (cosmetic) — Section 1.3, "Four-arm saddles".** For squares the crossing probability at the level 0 is ½ (F → −F, rotation by 90°, duality).

Line 110. Old:
```latex
not even crossing estimates for boxes are known;
```
New:
```latex
not even crossing estimates for rectangles are known, except for squares, where the probability is $\frac12$ by symmetry;
```

**8 (cosmetic) — same paragraph.** F denotes the plane wave; [BMM20] treats general planar fields, and its decay result does not cover the plane wave.

Line 110. Old:
```latex
of the mean density of the components of $\{F\ge\ell\}$, as a function of $\ell$, from
```
New:
```latex
of the mean density of the components of $\{G\ge\ell\}$ for planar Gaussian fields $G$, as a function of $\ell$, from
```

**9 (cosmetic) — eight headings.** The build gives hyperref warnings "Token not allowed in a PDF string"; STATUS.md says "no warnings". New headings (old: the same without \texorpdfstring):
```latex
\section{\texorpdfstring{The directions $V_p$ and the integration by parts}{The directions V\_p and the integration by parts}}
\section{\texorpdfstring{The divergence of $V_p$}{The divergence of V\_p}}
\subsection{\texorpdfstring{The derivative of $Z_{p,\tau}$}{The derivative of Z}}
\subsection{\texorpdfstring{The terms with $U$}{The terms with U}}
\section{\texorpdfstring{Estimates for the identity and proof of Theorem~\ref{thm:var} for $f_n$}{Estimates for the identity and proof of Theorem 1.2 for the spherical harmonics}}
\subsection{\texorpdfstring{The point next to $x$}{The point next to x}}
\subsection{\texorpdfstring{Angular modes about $x$}{Angular modes about x}}
\subsection{\texorpdfstring{Types that are decided near $x$}{Types that are decided near x}}
```
Lines 411, 529, 551, 596, 766, 770, 789, 824.

## 4. Optional improvements

- O1. Section 1.2, simulation: add "(4500 samples up to the distance 40, 1500 up to 80; standard errors at most 0.007)", and put the program into the folder of the paper. The numbers agree with the output in `targets/nodal-variance-power/code_audit/outputs.txt`.
- O2. Lemma 4.1: Chen points out that the exploration is related to T. Hutchcroft's argument for the two-ghost inequality (arXiv:1808.08940); a reference would be fair.
- O3. Section 1.3: in [BMM22] the domains are rectangles; "in a large domain" instead of "in a disc".
- O4. Lemma 2.7, Step 2: the proof gives ϱ⁴n^{−1/2}; ϱ⁵ is not needed.
- O5. Section 7.2, (U2): for mesh points with d(y,z) slightly larger than 1 one uses Lemma 2.2 instead of Lemma 2.3(c).
- O6. Section 9.4, Step 1: "the first three conditions", "the fourth one": number the conditions, since the list has only three items.

## 5. Quoted results and credits

*Opened and compared, correct:* NDB, Theorem 8; VL, Theorems 1 and 2; VU, Theorems 1.1 and 1.2 and the text after 1.2; Nazarov–Sodin arXiv:2006.07730 (the form n^{2−ε} < Var < n^{2+ε} of the prediction, n^σ, the perturbation by an independent copy); Beliaev–McAuley–Muirhead arXiv:1905.09759 (abstract), arXiv:1908.10708 (Assumption 2.6, Theorem 2.15); Muirhead–Rivera–Vanneuville arXiv:2010.11770 (Sections 1.4, 1.5); Chen's repository (theorem, date, commit, method; see change 1).
*Not opened (standard results; the statements agree with what I know of them):* Szegő, Adler–Taylor, Azaïs–Wschebor, Ambrosio–Fusco–Pallara, Powers–Størmer, Aizenman–Kesten–Newman, Smirnov–Werner, Bogomolny–Schmit, Nazarov–Sodin 2009.

## 6. Sheets

- **N096**, Theorems 5 and 6, both outlines, header, open part: agree with the paper and are correct. Two sentences to change:
  1. Credit. Old: "The method of the proof of (i), the entropy of the signs, the directions $V_p$ and the estimates for them, is his." New: "The method of the proof of (i) is his: the graph of the switches with its terminals, the exploration inequality with the entropy of the signs, the directions $V_p$ and the estimates for them." And "The argument with the exploration of clusters goes back to" → "The idea to bound arms by counting clusters goes back to".
  2. Idea of the proof of 6(i). Old: "The disc contains about $N=R^{1-c_0/2}$ saddles $p$ of $u$ with a value so small that the sign of $f_n$ at the nearby saddle of $f_n$ is decided by $v$; $c_0>0$ is a small constant. We call them switches." There are about $R^{1-c_0/4}$ such saddles; N is the number of the switches. New: "The disc contains about $R^{1-c_0/4}$ saddles $p$ of $u$ with a value so small that the sign of $f_n$ at the nearby saddle of $f_n$ is decided by $v$; $c_0>0$ is a small constant. About $N=R^{1-c_0/2}$ of them, those at which $|f_n|$ is smaller still by the factor $R^{-c_0/4}$, are called switches."
- **N225**, item (11), the proof in brief, header (A), question 2: agree with the paper; nothing to change.
- N091, item (8), uses Theorem 1.1 for f_n and 1 ≤ r ≤ κ_0n only: correct.
- After the audits "draft, paper audits pending" changes on N091 (last lines) and in STATUS.md.

## 7. Formal points and own tests

First page, pdfauthor, acknowledgments sentence: in order. No other names, no e-mail address, no undefined reference, no overfull box above 5 pt. All 18 references are cited. Warnings: change 9.
Tests (`n096_AUDIT_paper_four_arms_1_code/tests.py`, `output.txt`; evidence only): (1) Lemma 4.1, exact enumeration for 400 random multigraphs and five tilted laws each: largest quotient 0.27, colouring identity never violated. (2) Lemma 9.2 for n = 8 to 300: max c_k(r)s(r) = 0.73; (b) holds with a reserve e^{−6.6}. (3) Smallest eigenvalues in Lemma 2.3 for F.
