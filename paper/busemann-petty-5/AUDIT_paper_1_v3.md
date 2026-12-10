# Paper audit 1, version 3 — Paper 95 (`paper/busemann-petty-5/`)

Auditor: paper auditor 1 (version 3), 2026-12-10. I did not open `AUDIT_paper_2_v3.md` or `code_audit2_v3/`. No git write command
was run. Files written: this report and `code_audit1_v3/` (listed at the end). Scratch work is in `/tmp` only.

## Files audited
- `main.tex` md5 `25c735cede74511b052c06ce73df7c30` (commit `d15a0564`), 178,236 bytes, 1116 lines. This matches the task and `STATUS.md`.
- `main.pdf` (working tree) md5 `cba889f22c7d7ba5952aaaf2f18e1d55`, 615,645 bytes, 33 pages. This matches.
- Sources in `targets/busemann-petty-5-8/`: the md5s of `constructor_C.md`, `audit_hostile_C.md`, `blind_reconstruction_C.md`,
  `blind_statements_C.md`, `AUDIT.md` and `NOTE.md` all match the table in `STATUS.md`. Version 2 for comparison: `git show 2052ba5c:…`
  (read only).

## Verdict: PASS WITH FIXES

I re-derived every proof of the new §6 line by line and found no mathematical error. The hypotheses are used correctly:
- Convexity enters the proof of Theorem 6.7 only through \(S^-_{\rm cyc}(\rho_M-\rho_N)\le S^-_{\rm cyc}(h_M-h_N)\), via \(h_{M^\circ}=1/\rho_M\).
- Analyticity on a neighbourhood of \([0,\pi/2]\) is used in Corollary 6.10 exactly where it is needed, to get finitely many zeros on the closed interval.

Theorem E(c) and Theorem 5.14(b) are now unconditional, and they are correct: they are Corollary 6.10.

The † and ‡ markers are right. The build is clean, and the seven new scripts reproduce their stored outputs byte for byte. My own exact tests found no failure:
- Lemmas 6.2 and 6.4 and the first half of the proof of Lemma 6.2: 10,813 polygon pairs, including tangencies and shared edges.
- The star-body remark.
- The Rolle chain, on 927 discontinuous step functions.

There are three required fixes, all MINOR:
- An outdated bibliographic entry (R1).
- A credit sentence that omits a closely related remark in one of the cited papers (R2).
- One sentence of §9 that, as rewritten for version 3, says more than is proved and contradicts a later sentence of the same section (R3).

## Required fixes (graded)

Each Old string was checked to occur exactly once in `main.tex` (`code_audit1_v3/check_old_strings.py`, output
`check_old_strings.txt`: "ALL OK"). After all replacements each New string occurs once and no `DHH14` key remains. I also built a patched copy
in `/tmp/bp5v3-audit1-patched/` with four pdflatex passes. It gave 0 warnings, 0 overfull or underfull boxes, no undefined references,
no "??", and 33 pages.

### R1 (MINOR, bibliography): DHH14 has been published
The cited preprint arXiv:1412.0371 appeared as M. G. Dobbins, A. Holmsen, A. Hubard, *Realization spaces of arrangements of convex
bodies*, Discrete Comput. Geom. 58 (2017), no. 1, 1–29, doi:10.1007/s00454-017-9869-8. An earlier version appeared in SoCG 2015,
LIPIcs 34, 599–614. I checked this on the publisher's page, the SUNY repository record, the first author's publication list and the SoCG
proceedings. The paper's labels use the year of publication (for example [Alf10] for a 2010 article with a 2013 arXiv number), so the label becomes
[DHH17], and the entry moves after [DHH16].

R1a (l. 193). Old:
```latex
\cite{DHH14,DHH16}
```
New:
```latex
\cite{DHH16,DHH17}
```

R1b (l. 1082–1084, the two entries and the blank line between them). Old:
```latex
\bibitem[DHH14]{DHH14} M.~G.~Dobbins, A.~F.~Holmsen and A.~Hubard, \emph{Realization spaces of arrangements of convex bodies}, preprint, arXiv:1412.0371, 2014.

\bibitem[DHH16]{DHH16} M.~G.~Dobbins, A.~F.~Holmsen and A.~Hubard, \emph{Regular systems of paths and families of convex sets in convex position}, Trans. Amer. Math. Soc. \textbf{368} (2016), no.~5, 3271--3303; doi:10.1090/tran/6437; arXiv:1307.0909.
```
New:
```latex
\bibitem[DHH16]{DHH16} M.~G.~Dobbins, A.~F.~Holmsen and A.~Hubard, \emph{Regular systems of paths and families of convex sets in convex position}, Trans. Amer. Math. Soc. \textbf{368} (2016), no.~5, 3271--3303; doi:10.1090/tran/6437; arXiv:1307.0909.

\bibitem[DHH17]{DHH17} M.~G.~Dobbins, A.~F.~Holmsen and A.~Hubard, \emph{Realization spaces of arrangements of convex bodies}, Discrete Comput. Geom. \textbf{58} (2017), no.~1, 1--29; doi:10.1007/s00454-017-9869-8; arXiv:1412.0371.
```
A minimal alternative is to keep the key and label `DHH14` and replace only "preprint, arXiv:1412.0371, 2014." by the journal data.
The DHH16 data (Trans. Amer. Math. Soc. 368 (2016), no. 5, 3271–3303, doi:10.1090/tran/6437, arXiv:1307.0909) and the Zam81 data
(J. Austral. Math. Soc. Ser. A 31 (1981), no. 4, 456–458) are correct.

### R2 (MINOR, credit): a footnote of DHH16 relates the two counts
§1.3 of DHH16 has footnote 2 in the arXiv version, and the published version has a footnote at the same place. It reads: "Their original formulation of
generalizing the non-crossing condition is by bounding the number of common boundary points among any two bodies, but it is easily seen that
this is implied by bounding the number of common supporting tangents."

In DHH, a common supporting tangent is a directed line tangent to both bodies with both bodies on its left, that is, a zero of
\(h_M-h_N\). For bodies in general position with a common interior point, the two counts are the two sides of Lemma 6.2. So the
footnote asserts, without proof, a finiteness form of one of the two inequalities of the crossing lemma. Read literally, it is the inequality
\(S^-(\rho_M-\rho_N)\le S^-(h_M-h_N)\) that Theorem 6.7 uses, although its purpose in DHH suggests the other direction.

The novelty paragraph says "The closest results we know are …; neither states the equality of the numbers of sign changes". That is still literally true, but
it should mention this remark. The claim "As far as we can tell, the crossing lemma is new; it is elementary and may be folklore" can stay. The New
text below quotes the footnote and does not commit to a direction.

Old (l. 193):
```latex
neither states the equality of the numbers of sign changes.
```
New:
```latex
neither states the equality of the numbers of sign changes. A footnote in \S1.3 of \cite{DHH16} remarks, without proof, that bounding the number of common boundary points of two convex bodies ``is implied by bounding the number of common supporting tangents''; for bodies in general position with a common interior point this is a finiteness form of one of the two inequalities of Lemma~\ref{lem:crossing}.
```
(Uses the key `DHH16`, which R1 does not change.)

### R3 (MINOR, overclaim in §9 "Higher dimensions")
Version 2 said "what is missing are the \(k-1\) moment identities". Version 3 (l. 1000) says "what is missing **for smooth solutions** are
the \(k-1\) moment identities". Read plainly, this says that the moment identities are all that separates smooth solutions in \(\mathbb R^n\),
\(n\ge6\), from being ellipsoids. But with the moment identities, Corollary 5.11 gives only contact of infinite order at the pole and the
equator, the position of \(\mathbb R^4\) after Theorem C(c), and the case of \(\mathbb R^4\) is open (Lemma F). The same section says
so six lines later (l. 1006): "the smooth case would still need an analogue of Lemma F".

Old (l. 1000):
```latex
For even $n=2k+2\ge6$, what is missing for smooth solutions are the $k-1$ moment identities
```
New:
```latex
For even $n=2k+2\ge6$, what is missing for smooth solutions to have, as in $\R^4$, contact of infinite order with $E_{R,Z}$ at the pole and the equator (Corollary~\ref{cor:contact}) are the $k-1$ moment identities
```
(The sentence goes on unchanged: "\(\mu_j(K)=\mu_j(E_{R,Z})\) of Remark 5.12, and they do not follow from …". I checked the result in the patched PDF.)

## Optional suggestions (not required; each Old checked to occur once)
- **O1 (TRIVIAL), Theorem G(a) and Corollary 6.9.** "If A<∞ or B<∞, then K=E. Otherwise both numbers are infinite." Here the second
  sentence, read with "otherwise" as "if neither is finite", is a tautology. The intended content is the dichotomy of Theorem 6.7.
  - Old `then $K=E_{R,Z}$. Otherwise both numbers are infinite.` → New `then $K=E_{R,Z}$. If $K\ne E_{R,Z}$, both numbers are infinite.`
  - Old `then $K=E_{R,Z}$; otherwise both numbers are infinite.` → New `then $K=E_{R,Z}$; if $K\ne E_{R,Z}$, both numbers are infinite.`
- **O2 (TRIVIAL), (S1).** The equivalence needs \(p\ge1\): for \(p=0\) and \(\phi\equiv0\) the right side fails. The paper only uses \(p\ge1\), and Lemma 6.6 treats
  \(m=0\) separately. Old `\item[(S1)] $S^-_I(\phi)\ge p$ if and only if` → New `\item[(S1)] For $p\ge1$, $S^-_I(\phi)\ge p$ if and only if`.
- **O3 (TRIVIAL), (S3).** The proof of Lemma 6.2 applies (S3) to \(S^-_{\rm cyc}\): it depends only on the sign, and it is invariant under \(\phi\mapsto-\phi\). Old
  `\item[(S3)] $S^-_I(\phi)$ depends only on the sign of $\phi$, it does not change` → New
  `\item[(S3)] $S^-_I(\phi)$ and $S^-_{\mathrm{cyc}}(\phi)$ depend only on the sign of $\phi$, they do not change`.
- **O4 (TRIVIAL), (S4).** The second sentence is the contrapositive argument. It would read better as "If there were no such point, the closure of
  \(I\) would be covered … ; so \(S^-_I(\phi)\) would be finite."
- **O5 (TRIVIAL), Remark 6.3, star bodies.** In the first half of the proof for star bodies, \(x_i\) must be chosen in \(M\cap F(\operatorname{conv}M,u(\theta_i))\). This set
  contains the extreme points of that face. A general point of a face of the hull need not lie in \(M\), and then \(|x_i|\le\rho_M(v_i)\) can fail. With
  this choice the half holds; `star_control_audit1.py` uses hull vertices and finds it in all 2000 pairs.
- **O6 (TRIVIAL), "only place where convexity enters".** This is in Remark 6.8(1) (`Lemma~\ref{lem:crossing}, which is the only place where convexity enters.`) and at l. 178
  (`Convexity enters only through the crossing lemma,`). The proof of Theorem 6.7 also uses convexity when it passes from \(h\equiv1\) to
  \(K=B^n\). That use is inessential: \(\eta\equiv0\) gives \(F_k\equiv0\), hence \(f=0\) almost everywhere and \(\rho=1\) by continuity. "In an essential way" or a half-sentence would
  make it exact.
- **O7 (TRIVIAL), transfer of Proposition 6.12 to general \(R,Z\).** This transfer is used implicitly at l. 178, in Remark 6.14 and in §9 ("\(r_e\ne Z^2/R\)"). Under the map \(T\) of
  Corollary 6.9, \(r_e(TK)=R\,r_e(K)/Z^2\): a curvature radius \(r\) at \((R,0)\) becomes \(rR/Z^2\) under \(\mathrm{diag}(1/R,1/Z)\), consistent with
  Proposition 5.6(c). Also \(\tau\) fixes \(0\) and \(\pi/2\). One sentence after Proposition 6.12 would state this.
- **O8 (TRIVIAL), §9 after Lemma N.** `Lemma~N$_n$ holds if … (Proposition~\ref{prop:N6M6}).` Proposition 6.15 is stated in \(\mathbb R^6\), but its last
  sentence and its proof do not use \(n=6\). Say "(the last part of Proposition 6.15, whose proof does not use \(n=6\))".
- **O9 (TRIVIAL), notation.** \(\delta\) denotes the angle of \(d\) in Lemma 6.1, the radius \(\delta>0\) in Proposition 6.12, and the Euler operator \(\delta\) in \(P_k(\delta)\) in
  the proof of Proposition 6.13(b). Renaming the angle in Lemma 6.1 would avoid the clash.
- **O10 (TRIVIAL), Zamfirescu.** The paraphrase in §9 matches the abstract of Zam81. His theorem is about closed smooth convex curves, and "most cases" is meant in the
  sense of Baire category. Adding "in the sense of Baire category" would make it precise.

## For the coordinator
1. Verdict: **PASS WITH FIXES**. The three required fixes are MINOR: bibliography (R1), credit (R2) and one sentence of §9 (R3). There is no
   mathematical error. R2 is a credit judgment. I graded it MINOR rather than optional because the paper lists "the closest results we
   know", and a cited paper contains a closer remark. The footnote's direction is ambiguous as worded, so the New text quotes it.
2. All of §6 was re-derived independently, including the blind reconstruction's proofs of Lemmas 6.1, 6.2, 6.4, 6.5 and 6.6, which the paper
   adopts. Convexity is used only in the right direction, and the endpoints are handled correctly. Theorem E(c) and Theorem 5.14(b) rest on Corollary 6.10, which
   both passes checked, so leaving them unmarked is right.
3. Markers.
   - The † list is right: Corollary 6.11, Propositions 6.12, 6.13 and 6.15, Remarks 6.14 and 6.16, and the star-body part of Remark 6.3. So are the remaining
     second-pass † items: the last sentence of Theorem E(c), Theorem 5.14(a), and Theorem E(d) for \(124\le n\le130\).
   - The three rewritten proofs are correct, and † suffices for them:
     - Proposition 6.12(b) uses the hostile audit's corner argument.
     - Proposition 6.13(b) spells out the hostile audit's mean-value step.
     - (S4) is a standard compactness fact that both passes used.
   - The ‡ sentence after Proposition 6.15 (\(r_e=1\) for even \(n\ge8\)) is correct. Every step of the proof of Proposition 6.15 is stated for
     \(n=2k+2\ge6\), except the value of the integral, which is not part of that claim. Following the convention of revision 1 of version 2 (l. 622), the ‡
     can stay with a note that the paper audits checked it.
4. The blind disclosure (l. 191) matches `blind_reconstruction_C.md` l. 6–14 and `blind_statements_C.md`. The committed history of `NOTE.md` (up
   to `9e7efddb`) contains no crossing material. The sentence on Schneider Theorem 1.7.4 matches hostile finding F1, and the novelty labels match
   the hostile report §5 and `AUDIT.md`.
5. `STATUS.md` item 5 says the DHH14 data were "not checked beyond the hostile report". The hostile report gives only the arXiv number, and
   the article is published (R1).
6. The wall times in §9 (l. 1051) are machine-dependent. Mine, with two niced queues on a shared machine, were 1.1–2× longer, and the outputs were identical. No change is needed.

## Detailed review

### Item 1: the new §6, line by line
- **(S1)–(S4).** These are correct. For the small points on (S1), (S3) and (S4) see O2–O4. In (S4), the bound "\(q-1\) plus the sum of the \(S^-_{I_j}\)" is right: within
  each \(I_j\) a finite set has at most \(S^-_{I_j}\) changes, and there is at most one more at each of the \(q-1\) junctions.
- **Lemma 6.1.** The angle \(\phi_i\) exists because \(\langle x_i,u(\theta_i)\rangle=h_L>0\). In the claim:
  - The two maximality conditions give \(\cos(\theta-\delta)\le0\le\cos(\theta'-\delta)\).
  - The choice \(\theta'-\delta\in[-\pi/2,\pi/2]\) gives \(\theta-\delta\in(-\pi/2,3\pi/2)\), hence \(\theta-\delta\ge\pi/2\) and \(\alpha_0\in[\theta',\theta]\subset(\phi'-\pi/2,\phi+\pi/2)\).
  - \(\langle x,u(\alpha_0)\rangle=\det(u(\delta),x)=\det(y,x)/|d|=-|x||y|\sin(\phi'-\phi)/|d|<0\) contradicts \(|x|\cos(\phi-\alpha_0)>0\).

  In the monotonicity step, both applications are correct: \(\phi_{i+1}<\phi_i\) gives \(0<\phi_i-\phi_{i+1}<\pi\), and the wrap-around case uses
  \(\phi_p<\phi_1+3\pi\).
- **Lemma 6.2.** First half: \(x_i\in F(M,u(\theta_i))\subset F(L,u(\theta_i))\), since \(h_L=\max(h_M,h_N)\) and \(\langle x_i,u\rangle=h_M=h_L\). Also \(x_i\notin N\), so
  \(\rho_N(v_i)<|x_i|\le\rho_M(v_i)\). Lemma 6.1 applied to \(L\), with \(2p\ge2\) points, gives weak cyclic order. Distinct consecutive directions make it strict. A step of
  exactly \(2\pi\) would force two consecutive directions to coincide, which is excluded. The case \(\infty\) is covered.

  Reverse half: \(M^\circ,N^\circ\) are convex bodies with \(0\) in the interior, \(\rho_{M^\circ}=1/h_M\), and \(h_{M^\circ}=1/\rho_M\) (this uses \(M^{\circ\circ}=M\)). The signs flip
  as stated, and (S3) is applied to \(S^-_{\rm cyc}\) (O3). Parity follows from (S1). Remark 6.3 is correct. "Uses only \(S^-(\rho_M-\rho_N)\le S^-(h_M-h_N)\)" is
  right: Theorem 6.7 needs that inequality for the contradiction and for "both infinite". The star-body example is confirmed exactly (Item 4).
- **Lemma 6.4.** The forward direction (orbit of a finite subset of \(Q\): \(s\), reversed \(s\), \(s\), reversed \(s\), with equal signs across the axes) is right. So is the converse: enlarge by (S2) to the orbit plus the axis
  directions; the closed quarters are glued at shared axis points, so the count is four times that of \(s'\); endpoints are moved into \(Q\) by continuity. The consequence for
  two doubly symmetric bodies is right.
- **Lemma 6.5.** \(C'=N_n\), and the ball satisfies (Ik) with the same constant. \(|f|\le c\,y^{-1/2}\). The subtraction gives
  \(\int_0^s(g-1)(s^2-z^2)^{k-1}dz=N_ns^{2k-1}\eta(s)\). The substitutions, Cauchy's formula (by Fubini) and \(F_k(1)=0\) from \(H(1)=R=1\) are all right.
- **Lemma 6.6.** The local Rolle step for integrable \(\phi\) is right: \(\int_a^b\phi\ne0\) gives a point of the right sign. The \(m\) and \(m+1\) points \(y_i\) lie in disjoint
  intervals with alternating signs. The case \(S^-(\Phi)=0\) is handled.
- **Theorem 6.7.**
  - The first step is Lemma 6.4 with \(N=B^2\) and (S3) for \(\psi\mapsto e(\psi)=u(\pi/2-\psi)\).
  - \(\eta\not\equiv0\) when \(K\ne B^n\); for the use of convexity here see O6.
  - The chain is applied in the right order: the second part of Lemma 6.6 once, with \(\phi=F_{k-1}\), then the first part \(k-1\) times. For \(k=1\) only the second part is used.
  - The hypotheses of Lemma 6.6 hold: \(F_0=f\) is defined everywhere and integrable, and \(F_j\) is continuous for \(j\ge1\).
  - The sign transfers via \(y\mapsto\arccos\sqrt y\) and \(t\mapsto\arcsin\sqrt t\) are right.
- **Remark 6.8.** (1) and (2) are correct. The numbers in (3) agree with the stored outputs.
- **Corollary 6.9.** I recomputed \(T_2e(\psi)=\lambda e(\tau)\) with \(\tan\tau=\frac ZR\tan\psi\), and \(\tau'=RZ/(Z^2\sin^2\psi+R^2\cos^2\psi)=1/(RZ\lambda^2)\). Also \(\hat\rho(\tau(\psi))=\lambda\rho(\psi)\) by
  homogeneity of degree \(-1\) of \(\rho\), and \(\hat h(\beta)=\lambda(\beta)h(\tau(\beta))\), since \(T_2\) is symmetric. For \(E_{R,Z}\), \(\lambda\rho_E=1\). The (bp5) property is invariant under \(GL(n)\), and \(h_{K'}(e_1)=1\).
- **Corollary 6.10.** \(\tau\) is a real-analytic diffeomorphism of \(\mathbb R\) that maps \([0,\pi/2]\) onto itself, so analyticity on a neighbourhood transfers. On a connected
  neighbourhood, a nonzero analytic function has finitely many zeros on the compact \([0,\pi/2]\). This is where analyticity at the endpoints is needed; analyticity on
  the open arc would not suffice, which is why §9 needs Lemma N. Finitely many zeros give finitely many sign changes.
- **Corollary 6.11 †.** This is immediate from Theorem 6.7 and Corollary 6.9.

### Item 2: rewritten proofs, the ‡ item and the markers
- **Proposition 6.12 †.** The opening claim is correct in both cases.
  - \(\tau=-1\) is handled by polarity: \(h_{M^\circ}\ge\rho_{M^\circ}=1/h_M>1\), so \(\rho_M<1\).
  - \(\tau=1\): a corner at \(w\) would give, by the symmetry in the line through \(w\), a normal arc on which \(h_M=\langle w,\cdot\rangle\le1\). So \(w\) is the only normal at \(w\). Strict convexity
    (Proposition 5.6(a)) makes \(x(v)\) single-valued and continuous, with \(x(v)\ne w\) for \(v\ne w\). Lemma 6.1 and the intermediate value theorem give a punctured neighbourhood of directions on which
    \(\rho_M\ge\langle x(v),v\rangle=h_M>1\).

  Part (a) follows from the expansion of Proposition 5.6. Parts (b) and (d) follow from the claim and the symmetries. In part (c), \(f\) has the constant sign \(\sigma\) on \((0,t_0)\), so the Cauchy integral \(F_k\)
  has the sign \(\sigma\), and Lemma 6.5 transfers this to \(\eta\).
- **Proposition 6.13 †.** In (a), \(H\in C^k(0,1]\), and Rolle's theorem applied inductively to accumulating zeros gives \(h^{(j)}(\alpha^*)=0\). The support point \(he+h'e'\) is right.
  In (b), the subtraction of the Euler forms gives \((k-1)!(g-1)=2N_ns\,\Phi^{(k)}(s^2)\). The mean value step is right: from \(m+1\) alternating points, \(m-1\) changes of the next
  derivative, so accumulation passes to \(\Phi^{(k)}\), using \(\Phi\in C^k\) near \(t^*\in(0,1)\). The final transfer to \(\pi/2-\alpha^*\) is right. "The converse of (b) is not proved" is accurate.
- **(S4).** The compactness proof is correct.
- **Remark 6.14 †.** This is correct. For \(n=6\), Corollary 5.11 gives infinite contact exactly when \(r_e=Z^2/R\).
- **Proposition 6.15 †.** It is correct, and so is the analytic sufficient condition. Rays from an interior point are transversal to \(\partial M\), so \(\rho\) is analytic on
  the open arc.
- **‡ sentence.** It is correct for even \(n\ge8\), and it claims only \(r_e=1\), not \(K=B^n\).
- **Remark 6.16 †.** I checked the minor identity \((t_1-y_1)(t_2-y_2)-(t_1-y_2)(t_2-y_1)=(y_2-y_1)(t_2-t_1)\). The minor is negative for \(y_1<y_2<t_1<t_2\) and positive for
  \(y_1<t_1<y_2<t_2\). The example values \(-0.330\) and \(0.0142\) come from the closed form \(2\sqrt t-3.4\sqrt{t-1/3}+1.4\sqrt{t-2/3}\).
- **Markers.** The † list in the credits paragraph (l. 191) agrees with the statements. See "For the coordinator" item 3.

### Item 3: consequences for the old text
- **Theorem E(c) (l. 161) and Theorem 5.14(b) (l. 634).** These are exactly Corollary 6.10 for \(n\ge6\). The † now sits only on "The jets of (b) alone determine \(K\)
  …" and on Theorem 5.14(a), which is right. The paragraph after Theorem E (l. 165), "the jets reduce it to the \(k-1\) moment identities …, but they cannot
  prove these identities" and "by the next theorem it holds for solutions with finitely many crossings", is accurate. So is the history sentence at l. 188.
- **Abstract.** It is accurate.
  - "A global count does: … crosses that of the ellipsoid … only finitely often … is that ellipsoid, without any regularity assumption" is Theorem G(a).
  - "Whose meridian has a real-analytic support function or radial function" is global analyticity, which implies the hypothesis of Corollary 6.10.
  - The crossing lemma is stated with its hypothesis, a common interior point.
- **Intro after Theorem G (l. 178).** It is accurate, apart from O6 and O7.
- **§9.**
  - Lemma F's paragraph ("only solutions with infinitely many crossings remain") is correct.
  - The "Higher dimensions" paragraph is correct except for R3.
  - The text after Lemma M\(_6\) is correct: finite crossings give Lemma M\(_6\); the analytic case needs no appeal to Lemma M\(_6\); the smooth case would still need an analogue of Lemma F.
  - "Accumulating crossings" is correct (see O7 for the transfer to general \(R,Z\)).
  - Lemma N\(_n\) and the text after it are correct: Lemma N\(_6\) gives Lemma M\(_6\); Lemma N\(_n\) gives (ellcond) ‡; the endpoint caveat when \(r_e=Z^2/R\) is stated; the analytic case is covered (O8); the Zamfirescu remark is accurate (O10).
  - "Odd dimensions" is correct.
  - "The problem" is correct: a non-ellipsoid has infinitely many crossings, which accumulate somewhere in \([0,\pi/2]\) by (S4); a counterexample to Lemma M\(_6\) is not an ellipsoid.

  I found no overclaim besides R3.

### Item 4: independent checks (own code, exact arithmetic, one thread, niced)
- **`exact_crossing_audit1.py`** (about 17 s; output `exact_crossing_audit1.txt`). This is my own implementation, separate from the scripts in `code/`.
  - Method: monotone-chain hulls in `Fraction`s. Both differences are evaluated as differences of maxima of linear forms on the cones of the common fan. The radial function comes from the gauge \(1/\rho_P(u)=\max_f\langle a_f,u\rangle/b_f\), with the \(\rho\) difference computed through the polar vertices. Each cone is checked at its rays and at interior samples.
  - Results: Lemma 6.2 holds with 0 mismatches over 10,813 pairs. These are:
    - 3000 random lattice pairs;
    - 6313 structured degenerate pairs: identical, removed vertex, added vertex, edge midpoints (common boundary arcs), midpoints plus one vertex, shared edge plus random, translate, homothety, \(-M\), Pythagorean rotation, affine;
    - 1500 doubly symmetric pairs, with 0 quadrant mismatches and \(S^-_{\rm cyc}=4S^-_Q\) in all.
  - Count histogram: {0: 4631, 2: 2613, 4: 2583, 6: 833, 8: 142, 10: 7, 12: 4}.
  - First half of the proof: for every alternating witness set, with every vertex of the face tried, the support point lies outside the other body, \(\rho_M-\rho_N\) has the predicted sign, and the directions are in strict cyclic order. 0 failures.
  - Hand cases: square against a rotated square (8 = 8), triangle against its negative (6 = 6), and touching, edge-sharing and identical cases (0 = 0).
- **`star_control_audit1.py`** (about 7 s). This is a negative control for Remark 6.3.
  - 2000 random star-polygon pairs: \(S^-_{\rm cyc}(h_{\operatorname{conv}M}-h_{\operatorname{conv}N})\le S^-_{\rm cyc}(\rho_M-\rho_N)\) always, and the inequality is strict in 1385 pairs, so the reverse fails.
  - 500 convex controls through a second implementation are all equal.
  - The notched example (circumradius 11/10, one vertex at 9/10, 50 vertices) against a convex 49-gon inscribed in the unit circle gives 0 and 2.
- **`rolle_steps_audit1.py`** (about 104 s; rerun after a docstring edit, output identical). This tests the chain of Theorem 6.7 for discontinuous data, which the paper's polynomial tests do not cover.
  - Setup: \(\phi\) is a step function with rational breakpoints and values, shifted so that \(J_k(1)=0\), where \(J_j(s)=\int_0^s\phi(z)(s^2-z^2)^{j-1}dz=(j-1)!F_j(s^2)\). Sign patterns of the piecewise polynomials are computed exactly: start signs from Taylor coefficients, and odd-multiplicity interior roots by exact root counting.
  - Result: for \(k=1,\dots,4\), with random steps, steps with zero pieces, and alternating steps clustered near 1, \(S^-(\phi)\ge S^-(J_1)\ge\dots\ge S^-(J_{k-1})\ge S^-(J_k)+1\) held in all 927 cases. 33 cases with \(J_k\equiv0\) were skipped. Equality \(S^-(\phi)=S^-(J_k)+1\) occurred in 128 cases.
- **Reruns of the seven new scripts**: all PASS. Details:
  - md5s and sizes of the 14 new files in `code/` agree with `STATUS.md`. `code/` has 94 files, all smaller than 1 MB; the largest is `santalo_random.json` (27,479 bytes).
  - `code_audit1_v3/rerun_new_scripts.sh` copies each script to its own fresh directory under `/tmp/bp5v3-audit1-run/`, sets the four thread variables to 1, and runs two queues (at most 2 cores) with `nice -n 10` and no arguments.
  - All seven exit 0 with empty stderr, and all seven outputs are byte-identical (`cmp`) to the stored ones.
  - Wall times: `abel_half_step` 0.2 s, `exact_disc` 16 s, `exact_crossing` 61 s, `test_rolle` 67 s, `test_signchanges` 130 s, `exact_rolle` 189 s, `test_endtoend` 472 s.
- **Numbers in §7.8 and Remark 6.8(3)**: every one agrees with the stored outputs.
  - 500 and 500 floating-point tests, with one refined near-tangency each (minimum differences 4.92e-7 and 5.48e-7).
  - 11,488 = 4000 + 1488 + 3000 + 1500 + 1500 exact pairs, of which 1488 are structured degenerate and 3000 + 1500 = 4500 doubly symmetric.
  - 3277 witness sets; 4500 = 3 × 1500 polygons against the disc; 900 = 3 × 300 floating-point Rolle tests.
  - 1434 exact Rolle tests (360 + 359 + 356 + 359 over k = 1..4), with 1241 tight (341 + 318 + 298 + 284).
  - 300 = 2 × 150 end-to-end tests, and the half-step values.

### Item 5: credits, novelty, bibliography
- The disclosure of what the blind reconstruction saw (l. 191) matches `blind_reconstruction_C.md` l. 6–14 and `blind_statements_C.md`:
  - Lemma 6.2, Lemma 6.4 for \(N=B^2\), Theorem 6.7 and Corollaries 6.9 and 6.10 were in the statements given to it.
  - So were the optional hint and the optional accumulation statement.
  - It saw `NOTE.md`, `AUDIT.md` l. 1–107 and version 2, but neither the write-up nor the hostile audit of the third pass.

  The adopted proofs are correctly attributed. The Schneider sentence (F1), part (d) (F2), the one-directional (b) (F3), the remark that the numerical-search findings are moot (F4–F6), and the adopted items (F7 half-step, F8 any doubly symmetric \(N\), the star example, Zam81) all match `audit_hostile_C.md`.
- The novelty claims match the hostile report §5 and `AUDIT.md`:
  - Lemma 6.2 is new as far as we can tell and possibly folklore (add R2).
  - Lemma 6.1 is known in substance; Lemma 6.5 is a rewriting; Lemma 6.6 is classical.
  - Theorem 6.7 and Corollary 6.9 are new.
  - Corollary 6.10 is new for \(n\ge6\) and a new proof for \(n=4\).
  - Corollary 6.11 and Propositions 6.12–6.15 are new.

  DHH's support-curve duality is described accurately: common supporting tangents correspond to intersections of support curves (DHH17 §§1–2; DHH16 §1.4).
- Bibliography: DHH14 is outdated (R1). DHH16 and Zam81 are correct. Zamfirescu's theorem is stated faithfully (O10).

### Item 6: build — PASS
- I built in a fresh directory, `/tmp/bp5v3-audit1-build`, with four `pdflatex -interaction=nonstopmode -halt-on-error` passes, all exit 0. `main.log` has 0 errors, 0 warnings,
  0 undefined references, and 0 overfull and 0 underfull boxes. The only grep hit for "warning" is the package line of `infwarerr`.
- `pdfinfo` gives Title "The fifth Busemann-Petty problem: faces of solutions and bodies of revolution", Author "Curated by Paata
  Ivanisvili", empty Creator and Producer, and 33 pages. `pdftotext -layout` of my build and of the stored `main.pdf` are byte-identical. There is no "??".
- The source has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The acknowledgment sentence
  prescribed in `targets/ROLES.md` occurs exactly once, verbatim (l. 1054, unnumbered Acknowledgments; checked by exact string match). There are no other company, lab or product names, e-mail addresses, affiliations or URLs in
  `main.tex`, in the version-3 section of `STATUS.md`, or in the 14 new code files. Only DOIs and arXiv identifiers appear.

## Files written (all in `paper/busemann-petty-5/`)
- `AUDIT_paper_1_v3.md` (this report).
- `code_audit1_v3/rerun_new_scripts.sh`: the rerun of the seven new scripts. Its summary is in `/tmp/bp5v3-audit1-run/summary.txt`.
- `code_audit1_v3/exact_crossing_audit1.py` and `.txt`: exact tests of Lemmas 6.2 and 6.4 and of the first half of the proof.
- `code_audit1_v3/star_control_audit1.py` and `.txt`: the star-body remark and a negative control.
- `code_audit1_v3/rolle_steps_audit1.py` and `.txt`: the exact Rolle chain for step functions.
- `code_audit1_v3/check_old_strings.py` and `.txt`: uniqueness of the Old strings, and of the New strings after replacement.

## Confirmation of revision 1

**PASS.** Checked on 2026-12-10 against commit `67915e82`. Working-tree `main.tex` md5 is `40a070407ec73e5c3b1cfec6ce112370`, identical to the
commit; working-tree `main.pdf` md5 is `f0753e041451d3beea1bf757e26a00be`, 33 pages. No git write command was run, and only this report was edited.

- **(a) Fixes in place.** Each of the New strings of R1a, R1b, R2 and R3 (as in `code_audit1_v3/check_old_strings.py`) occurs exactly once in the
  revised `main.tex`.
- **(b) Nothing else changed.** I applied my four replacements to the audited file (`git show d15a0564:…`, md5 `25c735ce…`). The result is
  byte-identical to `main.tex` of `67915e82` (md5 `40a07040…`). `git diff --stat` shows 4 lines changed: l. 193 (R1a and R2), l. 1000 (R3) and
  l. 1082, 1084 (R1b, the reordered entries).
- **(c) No `DHH14`.** There are 0 occurrences. `DHH17` appears in `\cite{DHH16,DHH17}` and in its bibitem, and the new footnote sentence cites `DHH16`.
- **(d) Fresh build.** I copied `main.tex` alone to `/tmp/bp5v3-audit1-confirm-r1/` and ran four `pdflatex -interaction=nonstopmode -halt-on-error`
  passes, all exit 0.
  - The result is 33 pages, with 0 errors and 0 warnings (the only grep hit is the `infwarerr` package line), 0 overfull and 0 underfull boxes, 0 undefined references, and no "??".
  - `pdfinfo` gives the exact title and Author "Curated by Paata Ivanisvili".
  - `pdftotext -layout` of the fresh build is byte-identical to that of the working-tree `main.pdf`. The PDF md5s differ only through embedded build data.
  - The rendered text shows "[DHH16, DHH17]", the footnote sentence, and the bibliography entries [DHH16] followed by [DHH17].
