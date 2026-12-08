"""Compare version-1 and version-2 main.tex environment by environment.

Usage: python3 compare_v1_v2.py /tmp/v1_main.tex /tmp/v2_main.tex
Prints, for every label present in version 1, whether the body of the
environment (theorem/lemma/proof/remark ...) is identical in version 2,
identical after the renaming A=I_0(2c) -> I, or different (with a diff).
"""
import re
import sys
import difflib

ENV_RE = re.compile(r"\\begin\{(theorem|proposition|lemma|corollary|definition|remark|"
                    r"thmL|corL|lemL|propL|problem)\}(\{[^}]*\})?(\[[^\]]*\])?")


def blocks(text):
    """Return dict label -> body (environment text plus following proof)."""
    out = {}
    for m in ENV_RE.finditer(text):
        env = m.group(1)
        end = text.find("\\end{%s}" % env, m.end())
        body = text[m.start():end]
        lab = re.search(r"\\label\{([^}]*)\}", body)
        if not lab:
            continue
        # attach an immediately following proof
        rest = text[end:end + 400]
        pm = re.search(r"\\end\{%s\}\s*\\begin\{proof\}" % env, rest)
        if pm:
            pend = text.find("\\end{proof}", end)
            body = text[m.start():pend]
        out[lab.group(1)] = body
    return out


def normalize(s):
    s = s.replace("A=I_0(2c)", "I=I_0(2c)")
    s = re.sub(r"c\^2A", "c^2I", s)
    s = re.sub(r"\\eps A\b", r"\\eps I", s)
    s = re.sub(r"\\eps\^2A", r"\\eps^2I", s)
    return s


def main():
    v1 = open(sys.argv[1]).read()
    v2 = open(sys.argv[2]).read()
    b1, b2 = blocks(v1), blocks(v2)
    for lab, body in b1.items():
        if lab not in b2:
            print(f"[{lab}] MISSING in v2 (as a labelled environment)")
            continue
        if body == b2[lab]:
            print(f"[{lab}] identical")
        elif normalize(body) == normalize(b2[lab]):
            print(f"[{lab}] identical after A->I renaming")
        else:
            print(f"[{lab}] DIFFERENT")
            d = difflib.unified_diff(normalize(body).split(". "), normalize(b2[lab]).split(". "),
                                     lineterm="", n=0)
            for line in d:
                if line.startswith(("+++", "---")):
                    continue
                print("    " + line[:600])


if __name__ == "__main__":
    main()
