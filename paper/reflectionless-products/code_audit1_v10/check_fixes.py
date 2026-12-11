"""Check that every old string of the required fixes occurs exactly once in main.tex, apply all fixes to a copy,
and write the copy to the directory given as the first argument (for a test build)."""
import sys

SRC = "/workspace/paper/reflectionless-products/main.tex"

FIXES = [
    ("F1 Lemma 17.2 marker",
     r"Let $n\ge2$, $q\in\Omega_n$, $\rho\in\bar\Omega_n$ and $D_\sigma=\rho_\sigma-q_\sigma$, an $n$-periodic sequence.",
     r"\onepass\ Let $n\ge2$, $q\in\Omega_n$, $\rho\in\bar\Omega_n$ and $D_\sigma=\rho_\sigma-q_\sigma$, an $n$-periodic sequence."),
    ("F2 Corollary 17.3 marker",
     r"Let $q$ be an equilibrium for $c$, $n\ge2$, let $s$ be an index, and let $\rho\in\Omega_n$ with $\rho_s=q_s$.",
     r"\onepass\ Let $q$ be an equilibrium for $c$, $n\ge2$, let $s$ be an index, and let $\rho\in\Omega_n$ with $\rho_s=q_s$."),
    ("F3 Lemma 17.11 marker",
     r"Let $a_1,\dots,a_M>0$, $\rho_1>\rho_2>\dots>\rho_M$, and $h\in\R^M$",
     r"\onepass\ Let $a_1,\dots,a_M>0$, $\rho_1>\rho_2>\dots>\rho_M$, and $h\in\R^M$"),
    ("F4 section 1.13 two-pass list",
     r"So Lemma~\ref{lem:equilibria}, the comparison principle with Corollaries~\ref{cor:barrier} and~\ref{cor:uniqueness}, Lemmas~\ref{lem:riemann}, \ref{lem:merging}, \ref{lem:logconvex} and~\ref{lem:tworows}, Theorems~\ref{thm:HM}, \ref{thm:stretch} and~\ref{thm:gap}, Corollary~\ref{cor:DG} and Theorem~\ref{thm:NSfalse} were confirmed by both checks.",
     r"So Lemma~\ref{lem:equilibria}, Corollary~\ref{cor:uniqueness}, Lemmas~\ref{lem:riemann}, \ref{lem:merging} and~\ref{lem:logconvex}, Theorems~\ref{thm:HM}, \ref{thm:stretch} and~\ref{thm:gap}, Corollary~\ref{cor:DG} and Theorem~\ref{thm:NSfalse} were confirmed by both checks. The comparison principle, Corollary~\ref{cor:barrier} and Lemma~\ref{lem:tworows} were checked in full by the audit only. They are used in the proofs given here of Corollary~\ref{cor:uniqueness}, Lemma~\ref{lem:merging} and Theorem~\ref{thm:HM}, and through these in the proofs of the later results; the reconstruction proved all the results listed above by routes that avoid them, so these results carry no marker."),
    ("F5 paragraph after Corollary 17.4",
     r"and by dilation for every $P$, with a proof confirmed by both checks of the twelfth pass; the blind reconstruction proved them by convexity, as in the proof of Theorem~\ref{thm:discreteunique}.",
     r"and by dilation for every $P$; both checks of the twelfth pass confirmed these statements, the audit with the proof above and the blind reconstruction by convexity, as in the proof of Theorem~\ref{thm:discreteunique}."),
    ("F6 section 1.10 comparison principle",
     r"exist and are unique up to translation, and a comparison principle holds (Lemmas~\ref{lem:equilibria} and~\ref{lem:comparison} and Corollary~\ref{cor:uniqueness}).",
     r"exist and are unique up to translation (Lemma~\ref{lem:equilibria} and Corollary~\ref{cor:uniqueness}). \onepass\ A comparison principle holds (Lemma~\ref{lem:comparison})."),
    ("F7 abstract period normalization",
     r"each gap is at least $(1-\beta)^{2/\beta}$ times the sum of the weights of its two hyperplanes divided by the total weight per period.",
     r"each gap, divided by the period, is at least $(1-\beta)^{2/\beta}$ times the sum of the weights of its two hyperplanes divided by the total weight per period."),
]

if __name__ == "__main__":
    text = open(SRC, encoding="utf-8").read()
    ok = True
    for name, old, new in FIXES:
        k = text.count(old)
        print(f"{name}: old occurs {k} time(s); new occurs {text.count(new)} time(s) before the fix")
        ok &= k == 1
    for name, old, new in FIXES:
        text = text.replace(old, new, 1)
    for name, old, new in FIXES:
        assert text.count(new) == 1, name
    print("all old strings unique:", ok)
    if len(sys.argv) > 1:
        open(sys.argv[1] + "/main.tex", "w", encoding="utf-8").write(text)
        print("fixed copy written to", sys.argv[1] + "/main.tex")
