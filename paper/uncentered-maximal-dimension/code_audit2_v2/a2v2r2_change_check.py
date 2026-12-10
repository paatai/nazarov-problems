"""Confirmation round (version 2, revision 2): apply the four listed changes to revision 1 and compare with revision 2.

Arguments: the revision-1 main.tex, then the revision-2 main.tex. Each old text must occur exactly once, on the stated
line; the result must equal revision 2 byte for byte.
"""
import sys

CHANGES = [
    ("(1) marker, audit 2 R1", 418,
     r"approached by squares that shrink to a point of $\partial V_*$ \newinpaper;",
     r"approached by squares that shrink to a point of $\partial V_*$ \blindonly;"),
    ("(2) attribution, audit 1 R1", 418,
     r"(hostile audit, and the blind reconstruction for inside squares)",
     r"(hostile audit and blind reconstruction)"),
    ("(3) range of C, audit 2 O1", 425,
     r"Let $C<1+1.454\cdot10^{-5}$.",
     r"Let $1\le C<1+1.454\cdot10^{-5}$."),
    ("(4a) letter w, audit 1 O1", 425,
     r"Apply Lemma~\ref{lem:lsa}(b) to $w=f$, respectively $w=F$, with $\eps$ so small that",
     r"Apply Lemma~\ref{lem:lsa}(b) with $f$, respectively $F$, in place of $w$, and with $\eps$ so small that"),
    ("(4b) letter w, audit 1 O1", 425,
     r"the function $g=w*\varphi_\eps$ has the required property",
     r"the function $g=f*\varphi_\eps$, respectively $g=F*\varphi_\eps$, has the required property"),
]


def main():
    r1_path, r2_path = sys.argv[1:3]
    text = open(r1_path, "rb").read().decode()
    lines = text.split("\n")
    for name, line, old, new in CHANGES:
        count = text.count(old)
        on_line = old in lines[line - 1]
        print(f"{name}: occurrences in revision 1 {count}, on line {line}: {on_line}")
        assert count == 1 and on_line
        text = text.replace(old, new)
    r2 = open(r2_path, "rb").read().decode()
    print(f"revision 1 with the four changes equals revision 2 byte for byte: {text == r2}")
    print(f"lines differing between revision 1 and revision 2: "
          f"{[i + 1 for i, (a, b) in enumerate(zip(lines, r2.split(chr(10)))) if a != b]}; "
          f"line counts {open(r1_path).read().count(chr(10))} and {r2.count(chr(10))}")


if __name__ == "__main__":
    main()
