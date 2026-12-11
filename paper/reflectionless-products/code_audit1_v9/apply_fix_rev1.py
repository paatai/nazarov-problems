import sys

FIXES = [
    (r"none of these carries a marker, except one step in each of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, marked \newinpaper.",
     r"none of these carries a marker, except one step in each of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, marked \newinpaper, and the consequence of Theorem~\ref{thm:IPs} in $\R^d$, also marked \newinpaper, which we do not use."),
]

src_path, dst_path = sys.argv[1], sys.argv[2]
s = open(src_path, encoding="utf-8").read()
for old, new in FIXES:
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
open(dst_path, "w", encoding="utf-8").write(s)
print("applied", len(FIXES), "replacement(s)")
