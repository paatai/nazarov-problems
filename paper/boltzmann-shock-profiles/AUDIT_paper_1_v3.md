Curated by Paata Ivanisvili

# Paper audit 1 of draft 3: "Shock profiles of the Boltzmann equation at every Mach number"

Audited file: `paper/boltzmann-shock-profiles/main.tex`, md5 `03a007e536143b4d3738753cb9642b74` (39 pages, 1705 lines), at the beginning and at the end of the audit. Tuesday 22 December 2026, 08:15–09:51 PT. The audits of draft 1 are `AUDIT_paper_1.md` and `AUDIT_paper_2.md`. The other audit of draft 3 was not opened.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 3** (wording only; `code_audit1_v3/fixes.diff`).

- **Section 10 (Theorem 3): complete and correct.**
- **Appendix A (Theorem 5): the proof is VALID.** Every step was derived again from the printed text (Section 2).
- **The hypothesis \(\rho\in L^2_{\rm loc}\) in Theorem 5(b) is not needed.** The additional step was read line by line: VALID (Section 3). I recommend `optional_1_without_L2.diff`.
- All fixes of the two audits of draft 1 are in the text.

*One remark on independence.* The "second reader" that is recorded for Theorem 5 is the writer of this report; I had read the source proof (`blind_reconstruction_A.md`, version of 07:27 PT) for the record of N183. The printed proof was now read completely and derived again, but it is not a new pair of eyes. For Theorem 3 and for the step in Section 3 this restriction does not apply.

## 1. What was read

| Part | Seen by a paper audit before? | Result |
|---|---|---|
| Sections 2–9, 11, 12.1–12.4 (Theorems 1, 2, 4, Proposition 12.1) | yes, draft 1, twice | read again completely in draft 2; the text of draft 3 differs only in 12.4. Proofs complete and correct |
| 10.1, (10.2)–(10.4), Proposition 10.1 | no | complete and correct |
| Proposition 10.2 (Liouville theorem) | no | complete and correct |
| Proposition 10.3 (exponential convergence) | no | complete and correct |
| Lemma 10.4, Proposition 10.5 (pointwise bounds) | no | complete and correct |
| Lemma 10.6, Proposition 10.7 (smoothness in \(v\)) | no | complete and correct |
| 10.6, with the paragraph "Positivity" | no | complete and correct |
| Remark 10.8(i), (ii) | no | correct |
| Appendix A, Lemma A.1, Theorem 5 | no | complete and correct |
| Abstract, Sections 1.1–1.5 | partly | correct, no claim beyond the theorems |

Points of Section 10 that needed care, all in order:

1. *Proposition 10.1.* The constant in \([q_\delta]_{(b)}\le CA\) does not depend on \(\delta\), and \(r\) is chosen after it; \(A<\infty\) because \(A\le C/\delta\). The limit \(D_\delta f\to f_1\) is uniform in \(x\), so \(f\) is \(C^1\). In the induction only \(f,\dots,f_m\) occur besides \(D_\delta f_m\).
2. *Proposition 10.2.* Step 1: \(\frac45\) from the convexity argument with \(\langle v\rangle^2\), then \(\frac9{10}\), \(\frac{19}{20}\); Step 2: \(\frac{21}{20}\cdot\frac{19}{20}=\frac{399}{400}<1\) and \(\sqrt2\cdot\frac14<\frac12\). Step 3: the \(L^2\) bound of \(a_R\) through \(E_1\); the series converges with respect to \(N_2\), and the uniqueness is used with respect to \(N_1\). Step 4: both signs of \(\mathsf E\); \(\delta_M\) does not depend on \(h\).
3. *Proposition 10.3.* Step 1: the points \(z(x)\) exist, and if all of them stay in \([0,m]\), then \(Y\) decays exponentially; (10.9) holds also for \(x<-x_m\), because \(Y(0)\le e^{x_m/m}\epsilon_m\). Step 4(\(\gamma\)): the shifted function solves the equation with \(\xi+\varsigma_1\), and \(|\xi+\varsigma_1|\ge r/2\). Step 5: no mass is lost at \(|x|\to\infty\) or \(|v|\to\infty\), so the limit has norm 1.
4. *Proposition 10.5.* The iteration needs \(F\in L^1\) only; \(\|H\|_{L^1}\) is small for large \(\Lambda\).
5. *Proposition 10.7.* (1) with \(\beta=0\) uses Lemma 10.4 and not Lemma 10.6. (3): a derivative in \(\xi\) gives factors \(\tau\) and derivatives in \(x\); the formula has no singularity at \(\xi=0\).
6. *Positivity.* \(f(x-\xi t,v)\le e^{\int\nu}f(x,v)\), and the limit for \(t\to\infty\) is \(M_-(v)\) for \(\xi>0\) and \(M_+(v)\) for \(\xi<0\).

## 2. Theorem 5: the proof is VALID

All formulas (A.1)–(A.21) and Lemma A.1 were derived again. The critical points:

1. *(A.3)–(A.5).* The weights need only that \(m_{q+1}\) is locally integrable in \(y\); for \(q=1\) this follows from the hypothesis. In Duhamel's formula the boundary term vanishes along \(y_m\to-\infty\) with \(\rho(y_m)\le5\); only \(\alpha\ge|v_\perp|\) is used.
2. *(A.6).* \(C\) does not depend on \(s\) and \(\theta\), because Lemma 2.2 is uniform in \(s\ge2\). This is needed in A.4 (3).
3. *A.2.* \(\frac87\) from \(\int_0^1\vartheta^{3/4}d\vartheta=\frac47\); the bound of \(Y\) is uniform in \(N\).
4. *(A.10).* \((2/S)\int_0^S\Theta_N-\Theta_N(S)=\frac1S\int_0^S\Lambda_N\ge\frac13\Lambda_N(S)\); \(\phi_N'(S)\le2S/(N+S)\); \(\frac13-\frac2{25}\ge\frac16\). In the second case \(\frac1\rho m_{5/2}^2\le C\) is used, which is (A.8).
5. *Moving level.* (A.9) holds for almost every \(y\) and all \(N\ge N_0\) at the same time, so it can be used at the level \(N(y)\).
6. *(A.12)–(A.15).* \((t^2\int_0^t\mathsf h_N\,ds/s)'=t\,\chi_N\). The sign: \(\mathsf D'=Y_N-\widetilde Y+O(N^{-1/4})\).
7. *Step 4.* At \(-\infty\) the inequality \(\mathsf D\ge0\) gives the lower bound of \(\widetilde Y(y_*)\), at \(+\infty\) the upper bound, both with (A.11). For the limits of \(Y_N\) the hypothesis on \(f\to M_\pm\) and \(m_2\le C\) are enough.
8. *A.4.* \(\int_{N_0}^\infty N^{-7/8-1/4}dN<\infty\), and the weight gives \(|v|\,|v|^{9/4}\), so \(U_{13/4}\le C\) and the induction starts with \(q=\frac94>2\). In (1): \(1-\gamma_k\ge\frac13\) for \(k\ge2\) and \((1-e^{-1/3})^{-1}<4\). In (3): \(k-1\ge2\) is needed for (2) and holds for \(k\ge3\). In (4) the two halves of the induction are right.
9. *A.5.* The transfer of Lemma 6.1 and Proposition 6.2 to \(f(x,\cdot)\) is correct (all collisions are allowed). The iteration of (A.20) uses \(\rho\in L^1(I,dy)\), that is, \(\rho\in L^2_{\rm loc}(dx)\).
10. *The last paragraph, which is new in the paper.* \(\mathsf m\mathsf m_*=\mathsf m'\mathsf m_*'\) removes the terms of order \(\delta^2\); the error is \(O(\delta\log\frac1\delta)\) uniformly in \(x\); Fatou's lemma gives \(H_f\le H_\infty\). So the constants depend on \((j,P,E)\) only.

## 3. Theorem 5 without \(\rho\in L^2_{\rm loc}\): VALID

Source: `blind_reconstruction_A.md`, 6.1, version of 07:31 PT, md5 `42d3f073b0d4ba517e970cd54aaa75c3`; text for the paper: `every_profile_without_L2.diff`. I read both line by line.

On an interval \(I=[y_1,y_2]\) of length at most \(4\varepsilon\), with \(\rho(y_i)\le X\) and flux 1 at both ends, \(F=F^0+\mathsf TF\). The minimal solution \(\underline F\le F\) of this linear equation has density at most \(3X\), because \(\mathsf T\) has norm at most \(\frac14\) on \(L^\infty(I;L^1(dv))\). So \(\int\xi\underline F\,dv\) is constant on \(I\) (here the bound of the density of \(\underline F\) is used, not of \(F\)). Therefore \(h=F-\underline F\ge0\) has the same flux at both ends. But \(h(y_1,v)=0\) for \(\xi>0\) and \(h(y_2,v)=0\) for \(\xi<0\), so this flux is both \(\le0\) and \(\ge0\). Hence \(h\) vanishes at both ends, \(\mathsf B(h)=0\) and \(h=\mathsf Th=0\).

Checked in particular: the points \(y_i\) can be chosen with flux 1, because this holds for almost every \(y\); \(\mathsf TF\le F<\infty\); \(\underline F(\cdot,v)\) is absolutely continuous for almost every \(v\); \(\int\mathsf B(\underline F)\,dv=\int\alpha\underline F\,dv<\infty\). No bound of \(\rho\) is used before.

This proof has now two readers (the writer of the draft and this audit). With it the marking in the text after Theorem 5 and the hypothesis can go.

## 4. The fixes of the two audits of draft 1

Compared by a script and by reading.

- *Audit 1* (`code_audit1/fixes.diff`): 43 of the 48 new lines stand literally in draft 3. The other five: Section 1.3 (merged with the sentence of audit 2 on lattice models), 12.1 (merged with m5 of audit 2), 12.3 (half a sentence on Theorem 3 added), [ABN] (doi added), Povzner's title (as on Math-Net). All correct.
- *Audit 2* (`code_audit2/fixes.diff`): 20 of the 24 new lines stand literally. The other four: abstract and Section 1.5 (rewritten because of Theorem 3), Section 1.3 (merged), m3 (the sentence of audit 1 is used; it is correct: \(\mathsf e_q(t+h)\le\mathsf e_q(t)+hbe^{b(N^2+1)}\le2\mathsf e_q(t)\) for \(t\ge\eta^2\)). All correct.
- The credits of the major point of audit 1 are complete: Vasseur, Kaźmierczak–Piechór, Golse, Krook 1955, Cercignani, Arkeryd–Nouri 1995 and 2000, Erbar, DiPerna–Lions, Arkeryd 2004, Mischler–Wennberg.

## 5. Abstract and introduction

No claim goes beyond the theorems. Sources opened: Métivier–Zumbrun, Theorem 1.1 (all derivatives in \(x\), nearly Maxwellian weight, hard spheres, weak shocks: as stated); the quotations of Pogan–Zumbrun, Section 1.3, and Nazarov–Zumbrun, Section 5; Problem 4.3 of the American Institute of Mathematics (large amplitude; temperature overshoot); Duan–Li–Zhang (abstract: possible singularity along the grazing characteristic; Remark 1.3: one gas). All 57 entries are cited, no reference is undefined. "As far as we know, Theorems 1–5 are new" is adequate; for Theorem 5 the searches for the record of N183 found nothing comparable.

## 6. Issues (all MINOR; `fixes.diff`, three replacements)

- **m1 (text after Theorem 5).** "(Theorem 5 has one proof, which was checked line by line by a second reader.)" is a remark on the working status and does not belong into a paper. Deleted.
- **m2 (sentence before Theorem 5).** "The last theorem concerns every profile for hard spheres, however it was obtained." The theorem has hypotheses and is for symmetric solutions. New: "The last theorem does not use the construction. It concerns arbitrary symmetric profiles for hard spheres that satisfy some weak conditions."
- **m3 (Theorem 5(a)).** "with constants of the same kind" is vague. New: "here \(C_s\) depends only on \(s\), and \(c_0\) and \(C\) are absolute, but these constants may be different from those of the solution in Theorems 1 and 2."

## 7. Optional additions (each compiles without warnings, 39 pages; apply after `fixes.diff` in this order)

1. **`optional_1_without_L2.diff` — recommended.** Theorem 5(b) without \(\rho\in L^2_{\rm loc}\) (Section 3). Two readers.
2. **`optional_2_energy.diff` — new, one proof, needs a second reader** (one paragraph, A.1 (vi)). In Theorem 5 the hypotheses \(\int|v|^2f\,dv\le C_2P\) and \(\rho\in L^1_{\rm loc}\) are replaced by the weaker one that \(\rho\int|v|^2f\,dv\) is locally integrable in \(x\). This is equivalent to local integrability of \(|v|\) times the loss term, which is needed anyway for the balance of momentum. Proof in units \(a=P=j=1\): for \(Y=\int\xi|\xi|F\,dv\in[-1,1]\) Lemma 2.1(ii) gives
 \[Y'\ge\frac1{2\rho}\iint FF_*\,g\bigl(\tfrac12g-|\xi|-|\xi_*|\bigr)\,dv\,dv_*\ge\tfrac12m_2-\tfrac12-(2m_2)^{1/2}\ge\tfrac14m_2-3,\]
 since \(\iint FF_*g^2=2\rho m_2-2\) and \(\iint FF_*g|\xi|\le(2\rho m_2)^{1/2}\rho^{1/2}\). So \(\int_y^{y+1}m_2\le20\), and A.1 (v) with \(q=1\) gives \(m_2\le C\) at every point; (i)–(v) do not use \(m_2\le C\). The diff also adds half a sentence on every profile to the abstract.
3. **`optional_3_entropy.diff` — recommended** (applies also without 1 or 2). Proposition 10.9: \(f(x,v)\ge c_fe^{-C_f'|v|^2}\), and \(\int_{\mathbb R}D(f)\,dx=H_\infty\), the difference of the entropy fluxes of \(M_-\) and \(M_+\). It is the text of `optional_lower_bound_and_entropy.tex` without the paragraph on positivity, which is now in 10.6. The statement has two proofs (the other one: `code_audit1/optional_entropy.diff`); I read both and derived the shorter one again: complete and correct. With it the last paragraph of Appendix A becomes one sentence.

## 8. Numerical tests (evidence only)

`code_audit1_v3/check_appendix.py`, output `check_appendix.txt`: (A.7) for the weight of A.2, (A.10), (A.12), (A.13), (A.14) for single pairs (constant about 3.2), the bound of \(|v'|^2\) in A.4, the recursion A.4 (4), Lemma 9.2, and the inequality of `optional_2_energy.diff` for random symmetric discrete densities. No violation.

## 9. Form

Author line and pdf author, the sentence in the Acknowledgments (exact, once), no internal jargon after m1, no names of tools, companies or project members, no e-mail address. Three runs of pdflatex: no warnings, no overfull or underfull boxes.

## 10. Files (md5)

| File | md5 |
|---|---|
| `main.tex`, audited | 03a007e536143b4d3738753cb9642b74 |
| `code_audit1_v3/fixes.diff` | b54f7f409f022cd52b90cfef257ec8de |
| `code_audit1_v3/optional_1_without_L2.diff` | f6238cfc5f129b0a35eeaca34b3e75dc |
| `code_audit1_v3/optional_2_energy.diff` | 639be5dd65104dabba45fd423a0d63b1 |
| `code_audit1_v3/optional_3_entropy.diff` | ab07570afbbe545acd8227375039545d |
| `main.tex` after `fixes.diff` | a0dcad52a11207aa1589e40e31b156d0 |
| after `fixes.diff`, 1 | 6e7af0b8b784fe5ff2f9d4dc613551c5 |
| after `fixes.diff`, 1, 2 | f39536df53594aa954053da75445541c |
| after `fixes.diff`, 1, 2, 3 | c6d1f0a00c84f85c8fb7422967d6a812 |
| after `fixes.diff`, 1, 3 | 6f3e2b98343959495a5efaf9f8c95739 |

All diffs work with `patch -p1` inside the folder of the paper.
