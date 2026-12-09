"""Paper audit 1 (version 2), confirmation round: apply the exact old -> new texts of F1-F5 in AUDIT_paper_1_v2.md
to main.tex of commit 1a961cfd and compare the result byte for byte with main.tex of commit 5662bfaa.
Usage (from the repository root): python3 paper/mps-inequality/code_audit1_v2/confirm_r1.py
"""
import hashlib
import subprocess


def show(rev):
    return subprocess.run(["git", "show", f"{rev}:paper/mps-inequality/main.tex"], capture_output=True, check=True).stdout.decode()


FIXES = [
    ("F1", r"By the generalized Hilbert inequality of Montgomery and Vaughan \cite{MV}, $|\sum_{k\ne l}b_k\bar b_l/(\mu_k-\mu_l)|\le\pi\sum_k|b_k|^2$",
     r"By the generalized Hilbert inequality of Montgomery and Vaughan \cite[Theorem~2, inequality~(1.6)]{MV}, $|\sum_{k\ne l}b_k\bar b_l/(\mu_k-\mu_l)|\le\pi\sum_k|b_k|^2$"),
    ("F2", r"against the bound $\eps^{-2}+2\log\frac1\eps+2.47=76.16$.",
     r"against the bound $\eps^{-2}+2\log\frac1\eps+2.47=76.15\ldots$."),
    ("F3", r"and the upward leakage is at most $0.117$ for runs of length at least $32$",
     r"and the upward leakage is at most $0.214$ for runs of length at least $32$"),
    ("F4", r"the contribution $0.512$ of $T_0$", r"the contribution $0.511$ of $T_0$"),
    ("F5a", r"in the form of the survey \cite[\S3.3]{JS}, built from $\Gamma$ alone",
     r"in the form of the survey \cite[\S3.2]{JS}, built from $\Gamma$ alone"),
    ("F5b", r"in the form of the survey \cite[\S3.3]{JS}, with the ranks of a run in $\Lambda$ as weights",
     r"in the form of the survey \cite[\S3.2]{JS}, with the ranks of a run in $\Lambda$ as weights"),
    ("F5c", r"in the survey \cite[\S3.3]{JS}: the dual function of Lemma~3.11 there, built in its proof through Lemmas~3.12--3.17 (in the numbering of arXiv:2311.17714v1), where the factors $g_j$ appear in Lemma~3.15.",
     r"in the survey \cite[\S3.2]{JS}: the dual function of Lemma~3.9 there, built in its proof through Lemmas~3.10--3.15, where the factors $g_j$ appear in Lemma~3.13 (in arXiv:2311.17714v1 these are Section~3.3, Lemma~3.11, Lemmas~3.12--3.17 and Lemma~3.15)."),
    ("F5d", r"In the proof of Lemma~3.11 in \cite{JS} the error",
     r"In the proof of Lemma~3.9 in \cite{JS} (Lemma~3.11 in arXiv:2311.17714v1) the error"),
]

old, new = show("1a961cfd"), show("5662bfaa")
txt = old
for name, a, b in FIXES:
    n = txt.count(a)
    print(f"{name}: old text occurs {n} time(s) in 1a961cfd; new text occurs {new.count(b)} time(s) in 5662bfaa")
    txt = txt.replace(a, b)
print("1a961cfd + F1-F5 == 5662bfaa (byte for byte):", txt == new)
print("md5(1a961cfd + F1-F5) =", hashlib.md5(txt.encode()).hexdigest())
print("md5(5662bfaa)         =", hashlib.md5(new.encode()).hexdigest())
print("stale texts left in 5662bfaa:", [s for s in (r"\cite[\S3.3]{JS}", "76.16", "$0.117$", "$0.512$", r"Lemma~3.11 in \cite{JS} the error",
                                                    r"Montgomery and Vaughan \cite{MV}, $|") if s in new])
