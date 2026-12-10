"""Confirmation round (version 2, revision 1): the remaining required change R1 and the optional change O1.

Arguments: the revised main.tex, then the path of the copy to write (in a scratch directory outside the repository).
Each old text must occur exactly once, on the stated line.
"""
import sys

FIXES = [
    ("R1", 418,
     r"approached by squares that shrink to a point of $\partial V_*$ \newinpaper;",
     r"approached by squares that shrink to a point of $\partial V_*$ \blindonly;"),
    ("O1", 425,
     r"Let $C<1+1.454\cdot10^{-5}$. If $n=2$",
     r"Let $1\le C<1+1.454\cdot10^{-5}$. If $n=2$"),
]


def main():
    src, dst = sys.argv[1:3]
    text = open(src).read()
    lines = text.split("\n")
    for fid, line, old, new in FIXES:
        count = text.count(old)
        on_line = old in lines[line - 1]
        print(f"{fid}: occurrences {count}, on line {line}: {on_line}")
        assert count == 1 and on_line
        text = text.replace(old, new)
    open(dst, "w").write(text)
    print(f"wrote {dst}")


if __name__ == "__main__":
    main()
