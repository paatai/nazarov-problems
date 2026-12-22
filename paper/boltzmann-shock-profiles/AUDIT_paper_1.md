Curated by Paata Ivanisvili

# Audit 1 of "Shock profiles of the Boltzmann equation at every Mach number" (draft 1, 26 pages)

- Audited file: `main.tex`, md5 `eaa968fa52acedb366a12fa7c5580f9f` (22 December 2026).
- Checked: all of Sections 1–11 and the bibliography. Every proof was read line by line twice, and every estimate was derived again. Section 10 and Proposition 11.1 were included; Section 10 had no earlier check.
- Not opened: the report and the code of the other auditor.

## Verdict: ACCEPT WITH FIXES (FATAL 0, MAJOR 1, MINOR 7)

The proofs of Theorems 1, 2 and 3 and of Proposition 11.1 are complete and correct. I found no gap, no hidden smallness assumption, and no constant that depends on more than the text says. The one MAJOR issue concerns credits, not mathematics: earlier work that the text uses or should name is missing, and one reference is to the wrong paper of its author. All fixes are in `code_audit1/fixes.diff`.

A separate optional diff adds two statements that the method gives with one more page: a Maxwellian lower bound for the profile, and the exact value of its total entropy production (Section 5 below). It needs a second check before it is used.

## 1. Proofs

| Statement | Proof complete and correct? | What was checked in particular |
|---|---|---|
| Introduction: jump conditions, \(a^2\le\frac{64}{25}u_-^2\), \(u_\pm^2+3T_\pm\le3a^2\), \(P=a^2j^2/P\) | yes | derived again; also numerically |
| Lemma 2.1 (i)–(v), Lemma 2.2, (2.1) | yes | the constant of Lemma 2.2 does not depend on \(s\); Proposition 9.5 needs this |
| Lemma 3.1, rates (3.2)–(3.5), Lemma 3.2 | yes | the symmetry holds for every \(Z\), not only for almost every \(Z\); the cells \(k-k_*+\square\) form a partition; the energy \(S\) is exact |
| Lemma 3.3 (i)–(v) | yes | \(M[F]\) exists on all of \(\mathcal K\), also on its boundary; hyperbolicity |
| Proposition 4.1 (orbit between the two rest points) | yes | retraction to the exit set; continuity of the exit time; \(H_*(\mathcal K,\mathcal K\setminus\mathsf Z)=0\); closedness of \(A_\pm\); the local argument at \(\mathsf M_-\), also for \(d=0\) |
| Lemma 5.1, Lemma 5.2, Proposition 5.3, Proposition 5.4 | yes | the hot states; all constants are absolute and only \(n_0\) depends on \(J\); every supremum is finite before it is absorbed |
| Lemma 6.1, Proposition 6.2, Proposition 6.3, Section 6.3 | yes | the order of the choices \(\delta_1,\kappa_0,\lambda,L\); boundedness of \(\alpha^{(n)}\); \(H_\infty>0\) |
| Lemma 7.1 (Dirac measure or density), Lemma 7.2 | yes | mutual absolute continuity of the laws; no mass on the axis; Lemma 7.2(i) needs only \(\int(1+\lvert v\rvert)G\,dv<\infty\) |
| Proposition 7.3, Steps 1–5 | yes | equicontinuity uses only the uniform integrability of \(\rho_n\); convergence in measure follows from Step 2; the limit in the gain term |
| Lemma 8.1, Sections 8.2–8.4 | yes | exclusion of constant states by the choice of the piece; the limits at both infinities; strong convergence in Section 8.4 |
| Lemma 9.1, Lemma 9.2, Proposition 9.3, Lemma 9.4 | yes | slow particles; the choice of \(X\) depends only on \(J\) |
| Proposition 9.5 (Gaussian tails; not in the first proof) | yes | all constants and \(n_0\) are independent of \(q\) and \(b\); the continuity argument in \(b\); one sentence is missing (MINOR 2) |
| Section 9.5, Theorem 2 (a)–(d) | yes | the change on a null set; the uniform lower bound in measure in (d); the Jacobians |
| Lemmas 10.1, 10.2, 10.3, Proposition 10.4 | yes | all three contributions in Lemma 10.2; (10.7); hot states; the windows and the summation in Lemma 10.3; the order of the choices \(q_0,c_q,l_0(q),\alpha(q)\) |
| Section 10.4, Lemma 10.5, Theorem 3 | yes | the kernel is not continuous for \(\gamma=0\); zeros of \(b\); the energy per particle replaces the energy |
| Proposition 11.1 | yes | the iteration in Step 2; the cone in Step 3; the threshold \(\mathcal M^2=(9+4\sqrt6)/5\) |
| Section 11.1 | first remark correct; second remark is a sketch | MINOR 5 |

Four points that I tried to break:

1. *Exclusion of constant limits.* The limit satisfies \(d(f(x),M_-)\le\vartheta\) for all \(x<0\) and \(d(f(x),M_+)\le\vartheta\) for all \(x>L_1\), while \(d(M_-,M_+)=4\vartheta\). The convergence in Proposition 7.3(i) holds for every \(x\), and \(d\) is continuous under it. So the limit is not constant.
2. *Mass on \(\{\xi=0\}\).* The metric \(d\) does not see this set. The mass is excluded at every position with bounded entropy production by Lemma 7.1 and the fluxes, and again in Section 8.4 for the strong limits.
3. *Dependence of \(n_0\).* Wherever infinitely many parameters occur (moments \(s\), powers \(q\), shells \(l\)), the uniformity that is needed holds. In Proposition 9.5 the limit \(q\to\infty\) is taken for fixed \(n\).
4. *The auxiliary term.* \(\beta\) is smooth and positive, so the flow in Section 4 is smooth, and the part of \(\beta\) for hot states vanishes on all orbits.

## 2. Numerical tests

`code_audit1/check_lemmas.py`, output `check_lemmas.txt`: Lemma 2.1; Lemma 2.2 uniformly for \(2\le s\le40\); the symmetry of Lemma 3.1; Lemma 9.2; (10.7) for \(\gamma=0,\frac12,1\); (10.11); the algebraic inequality in Step 1 of Proposition 9.5; the jump conditions, \(H_\infty>0\) and the threshold. No violation. These tests are evidence only.

## 3. Issues (all replacements are in `code_audit1/fixes.diff`)

### MAJOR 1. Credits (Sections 1.3 and 7)

(a) *Vasseur 2001 is missing.* Section 1.3 says for which simpler models profiles of every amplitude were known. It names only the Broadwell model and scalar laws. A. Vasseur, SIAM J. Numer. Anal. 38 (2001), 1886–1901, Theorem 1.2, proves existence for all admissible end states for a kinetic scheme of a *system*, isentropic gas dynamics with \(\gamma=3\). His plan is also related: compactness, and a Liouville theorem for solutions without entropy production.

(b) *Topological constructions.* B. Kaźmierczak and K. Piechór (Math. Comput. Modelling 31 (2000) and 36 (2002)) used the Conley index for travelling waves of a kinetic model with four velocities. F. Golse (Handbook of Differential Equations, Evolutionary Equations 2 (2005), Section 12) wrote that the weak-shock constructions "suggested some topological structure that remains to be unraveled and could ultimately lead to a construction of shock profiles of arbitrary strength". Both should be named, because Section 4 is a topological construction.

(c) *The variable \(dy=\rho\,dx\).* Arkeryd and Nouri (Ann. Fac. Sci. Toulouse 9 (2000), p. 379) attribute it to Krook, Phys. Rev. 99 (1955), 1896–1897, for the BGK equation, and mention its use by Cercignani, Transport Theory Statist. Phys. 27 (1998), 257–271, for the Boltzmann equation. The draft cites a different paper of Krook (1959) and does not name Cercignani. Compactness from the entropy production in the slab is already in Arkeryd and Nouri, Indiana Univ. Math. J. 44 (1995), 815–839. Their half-space problem with large data for a truncated operator (J. Statist. Phys. 99 (2000), 993–1019) is the closest result on an unbounded interval.

(d) *Section 7.* The representation (7.2) by a convex functional of a measure and its image, and the lower semicontinuity that follows, are in M. Erbar, J. Eur. Math. Soc. 26 (2024), 4441–4490, Lemma 2.6. For weakly convergent sequences in \(L^1\) the semicontinuity is due to DiPerna and Lions, Arch. Rational Mech. Anal. 114 (1991), 47–55. The Dirac alternative is mentioned by L. Arkeryd, Banach Center Publ. 66 (2004), 13–27, after Theorem 1.2. That two collisions regularize is in Mischler and Wennberg, Ann. Inst. H. Poincaré C 16 (1999), Lemma 2.1. The statement of Lemma 7.1 itself was not found in the literature, and its proof in the paper is complete. (Erbar's lemma cannot replace it: as stated there, it gives a limit without density the value \(+\infty\), which is not right for Dirac measures.)

With these additions the sentence "As far as we know, Theorems 1–3 are new" is fair. A new search on 22 December 2026 found no competing proof for strong shocks.

### MINOR

1. *Section 1.3, soft potentials.* The paper of Duan, Li and Zhang treats mixtures of two gases with different masses; one gas is only Remark 1.3 there. The sentence is made precise. The entry [ABN] has appeared: Ars Inven. Anal. (2026), Paper No. 1.
2. *Proposition 9.5, Step 2.* The replacement of \(\lvert v'\rvert^2\) by the lattice value \(e_i\) in \(\mathsf e_q\) must be uniform in \(q\) and \(b\). It is, because \(\mathsf e_q(t)\ge bt\), \(\mathsf e_q'(t)\le be^{bt}\) and \(h=e^{-n^3}\). One sentence is added.
3. *Section 5.3.* Lemma 2.1(v) and (10.11) are inequalities of the type of Povzner (1962). One sentence is added.
4. *Section 11.3.* Holway's paper gives the critical Mach number 1.851. The value 1.938… belongs to the same condition \(T_+=2T_-\); Weiss corrected the calculation. One half-sentence is added.
5. *Section 11.1.* The second proof is only described. The text now says that the details are not given.
6. *Proposition 7.3, Step 5.* The proof gives \(\int_{\mathbb R}D(f)\,dx\le H_\infty\), and not only \(\le H_\infty+1\). One half-sentence is added.
7. *Proposition 11.1, Step 2.* The iteration that spreads the lower bound is that of Pulvirenti and Wennberg, Comm. Math. Phys. 183 (1997), 145–160. The credit is added.

## 4. Credits that are in order

- The quotations from Pogan–Zumbrun (Section 1.3) and Nazarov–Zumbrun (Section 5) are exact. Their Corollary 1.4 and Theorem 1.3 and the Hilbert space in Section 11.3 are described correctly. Entry 378 of the problem list exists and asks for the form that Theorem 2 proves.
- Nicolaenko–Thurber, Caflisch–Nicolaenko, Liu–Yu (2004, 2013), Métivier–Zumbrun, Pogan–Zumbrun (2018), Albritton–Bedrossian–Novack, Wynter: described correctly, all for weak shocks.
- Bose–Illner–Ukai and Bernhoff–Bobylev: weak shocks for general discrete models. Golse 1998 and Cuesta–Schmeiser: scalar laws at every strength. Arkeryd–Cercignani–Illner and Arkeryd–Nouri: the slab. Bobylev and Bobylev–Gamba–Panferov: summation of moments. All as stated.
- The bibliographic data of all entries were compared with public databases or with the reference lists of later papers.

Two sources of 1998 by Cercignani (Comm. Math. Phys. 197, and the paper in (c)) could not be opened in full. They concern the slab and Maxwellian forces. A related energy bound for constant collision frequency could be there; it would not touch Theorems 1–3.

## 5. Optional addition: `code_audit1/optional_entropy.diff` (apply after `fixes.diff`)

It adds item (e) to Theorem 2, with a complete proof, and one remark:

- *Lower bound.* There are \(c_f,C_f'>0\) with \(f(x,v)\ge c_fe^{-C_f'\lvert v\rvert^2}\) for all \(x\in\mathbb R\) and almost every \(v\). Proof: \(\{f(x,\cdot)\}\) is relatively compact in \(L^1\) and all limits are positive almost everywhere; so the gain term is bounded below on a ball, uniformly in \(x\); then the iteration of Pulvirenti and Wennberg.
- *Entropy identity.* \(\int_{\mathbb R}D(f)\,dx=\int\xi M_-\log M_-\,dv-\int\xi M_+\log M_+\,dv\). The compactness argument gives only "\(\le\)". Proof: multiply the equation by a truncated logarithm and use the lower bound to dominate the terms with \(\log f'\).
- *Remark.* As a consequence the approximating orbits do not break up into several pieces, and \(f^n(b_n+\cdot)\to f\) uniformly on \(\mathbb R\) in the metric \(d\).

I checked this proof twice, but nobody else has. It should be read by a second person before it is used.

## 6. Form

Author line, pdf author and the sentence in the Acknowledgments (once, exact) are in order. There is no internal jargon and no claim beyond the theorems. No label is undefined or doubled, and every entry of the bibliography is cited. Three runs of pdflatex give no warning.

## 7. Test of the fixes

- `fixes.diff`: 23 replacements; every old text occurs exactly once in the audited `main.tex`. It applies with `patch -p1` inside the paper folder. The result compiles without warnings and has 26 pages.
- `optional_entropy.diff`: applies after `fixes.diff`. The result compiles without warnings and has 28 pages.
