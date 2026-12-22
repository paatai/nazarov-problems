# Average doubling index of Laplace eigenfunctions on surfaces (Nazarov–Polterovich–Sodin conjecture)

**Status (22 December 2026): SOLVED for every closed smooth surface, both the strong and the weak form, with a constant that depends on the metric** (manuscript of 23 September 2026 without named human authors, unrefereed; proof checked twice by this project). A constant that does not depend on the metric is impossible. See the sheet N086. The rest of this entry describes the state before.

**Status before: open, both the strong and the weak form, for \(C^\infty\) metrics.** The weak form holds for real-analytic metrics (Donnelly–Fefferman). Its consequence, quasi-symmetry on smooth surfaces, is announced by Logunov–Nazarov (to appear; cited in Muirhead–Wigman 2026).

## Origin
Associated with F. Nazarov, L. Polterovich, M. Sodin, *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. 127 (2005). Logunov–Malinnikova state it as a conjecture of these three authors; I did not locate the statement in the 2005 paper itself.

## Citing works
- A. Logunov, E. Malinnikova, *Review of Yau's conjecture on zero sets of Laplace eigenfunctions*, Current Developments in Mathematics 2018. arXiv:1908.01639. §3.5.
- The same statement appears in Logunov's slides (Chalmers seminar 2020; 8ECM 2021, "Nodal geometry").

## Attributing text (verbatim)
Logunov–Malinnikova, §3.5 "Yau's conjecture and distribution of doubling indices":
> "Let \(M\) be covered by \(\sim\lambda\) geodesic discs \(B_i\) of radius \(C/\sqrt\lambda\) so that each point of \(M\) is covered at most \(C_1\) times and \(\varphi_\lambda\) is zero at the center of each disc \(B_i\).
> **Conjecture (Nazarov, Polterovich and Sodin).** There is a numerical constant \(C\) (independent of \(\lambda\) and of the covering) such that \(\frac{\sum N(B_i)}{\#B_i}\le C\).
> In view of (4) the latter conjecture is equivalent to the Yau conjecture in dimension 2.
> **Weak form of the conjecture.** At least half of \(B_i\) have a bounded doubling index.
> **Comment.** The weak conjecture implies the quasi-symmetry conjecture: \(c<\frac{H^2(\varphi_\lambda>0)}{H^2(\varphi_\lambda<0)}<C\)."

8ECM 2021 slides (Logunov) add:
> "In the case when the metric is real analytic Donnelly and Fefferman proved the weak conjecture on the distribution of doubling indices and used it show that quasisymmetry holds."

## Restatement
Let \((M,g)\) be a closed smooth surface and \(\Delta\varphi_\lambda+\lambda\varphi_\lambda=0\). Let \(N(B)=\log_2\frac{\sup_{2B}|\varphi_\lambda|}{\sup_B|\varphi_\lambda|}\) be the doubling index.

- **Strong NPS:** the average of \(N(B_i)\) over a bounded-overlap cover by \(\lambda^{-1/2}\)-discs centred on the nodal set is \(O(1)\). This is equivalent to \(\mathcal H^1(Z_{\varphi_\lambda})\le C\sqrt\lambda\), the upper bound in Yau's conjecture in dimension 2.
- **Weak NPS:** a fixed proportion of the discs have \(N(B_i)=O(1)\). This implies quasi-symmetry of the positive and negative sets.

## Known
- **Upper bound:** \(\mathcal H^1(Z)\le C\lambda^{3/4-\varepsilon}\) (Logunov–Malinnikova).
- **Sign asymmetry:** NPS proved a local bound of order \(\log\lambda\log\log\lambda\).
- **Real-analytic metrics:** Donnelly–Fefferman.

- **Quasi-symmetry on smooth surfaces is announced as proved by Logunov–Nazarov** (forthcoming). Confirmed by a citing paper:
  S. Muirhead, I. Wigman, *Sign-balance of random Laplace eigenfunctions*, arXiv:2604.22567 (2026), §1:
  > "Recently, Logunov-Nazarov [LoNa] extended the quasi-symmetry to *smooth* closed surfaces. For \(d=2\), Nazarov-Sodin-Polterovich [NPS05] posed the question at what scales the quasi-symmetry persists, and proved [Theorem 1.4] a small-scale analogue of this result".

  Here [LoNa] is "Logunov, A. and Nazarov, F. To appear." The acknowledgments thank Logunov "for sharing the results of the forthcoming work". An earlier web summary making the same claim was marked unverified; it is now supported by this citation, though the paper itself is not yet public.

## Related attributed question: scales of quasi-symmetry (NPS 2005)
Muirhead–Wigman attribute to NPS "the question at what scales the quasi-symmetry persists". NPS's small-scale theorem: on a surface,
\[
\frac{|\{\varphi_\lambda>0\}\cap B_r(x)|}{|B_r(x)|}\ \ge\ \frac{a}{\log\lambda\,\sqrt{\log\log\lambda}}
\]
for every disc deeply intersected by \(\{\varphi_\lambda>0\}\). It is sharp up to the \(\sqrt{\log\log\lambda}\) factor, since spherical harmonics give \(C/\log\lambda\).

- **Precise open sub-question:** remove the \(\sqrt{\log\log\lambda}\). NPS themselves (§7.1, "Quasi-conformal or \(C^1\)-smooth?") point to a route. In their reduction \(F=\varphi\cdot(U\circ h)\) of Schrödinger solutions to harmonic functions:
  > "It remains unclear to us whether \(h\) can be chosen to be \(C^1\)-smooth (or Lipschitz) with controlled differential: \(\|dh\|, \|dh^{-1}\| \le C(\|q\|)\). Such a result would immediately remove the double logarithm in the area estimates presented in Theorems [thmsymmet] and [thmschro]. The refined estimates would be sharp in view of Theorem [thmsharp]."

  NPS §7.2 also asks whether the \(C/\log\lambda\) examples can occur already at the wavelength scale \(r_i\sim\lambda_i^{-1/2}\).
- **Higher dimensions (NPS §7.4):** a separate entry, `nps-higher-dim-positivity-volume.md`, claimed solved in 2026.
- **Muirhead–Wigman:** prove sign-balance (finer than quasi-symmetry) at small scales for *random* spherical harmonics, and conjecture it for generic deterministic eigenfunctions.

## Assessment
- **Strong form:** famous-hard (Yau, 2D).
- **Quasi-symmetry at fixed scale on smooth surfaces:** reportedly settled by Logunov–Nazarov (to appear).
- **Weak doubling-index form and the scale question:** hard. The \(\sqrt{\log\log\lambda}\) gap is a precise but hard target.
- **Precision:** high.
