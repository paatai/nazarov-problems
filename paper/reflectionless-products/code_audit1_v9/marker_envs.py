import re
import sys

src = open(sys.argv[1], encoding="utf-8").read().split("\n")
envs = ("theorem", "lemma", "proposition", "corollary", "proof", "remark", "thmL", "propL", "lemL", "corL", "definition", "conjecture")
stack = []
tok = re.compile(r"\\(begin|end)\{(" + "|".join(envs) + r")\}(\{[^}]*\})?(\[[^\]]*\])?|\\label\{([^}]*)\}|\\newinpaper|\\onepass")
for ln, line in enumerate(src, 1):
    for m in tok.finditer(line):
        s = m.group(0)
        if m.group(1) == "begin":
            stack.append([m.group(2), (m.group(3) or "") + (m.group(4) or ""), None, ln])
        elif m.group(1) == "end":
            if stack and stack[-1][0] == m.group(2):
                stack.pop()
        elif m.group(5) is not None:
            if stack and stack[-1][2] is None:
                stack[-1][2] = m.group(5)
        elif s == "\\newinpaper" and ln > 60:
            where = " > ".join(f"{e[0]}{e[1]}[{e[2]}]@{e[3]}" for e in stack) or "(outside environments)"
            print(f"line {ln}: {where}")
