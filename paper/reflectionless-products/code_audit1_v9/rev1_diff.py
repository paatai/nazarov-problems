import difflib
import subprocess
import sys

old_rev, new_rev = sys.argv[1], sys.argv[2]
path = "paper/reflectionless-products/main.tex"
old = subprocess.run(["git", "show", f"{old_rev}:{path}"], capture_output=True, text=True, check=True).stdout
new = subprocess.run(["git", "show", f"{new_rev}:{path}"], capture_output=True, text=True, check=True).stdout
ow, nw = old.split(" "), new.split(" ")
sm = difflib.SequenceMatcher(a=ow, b=nw, autojunk=False)
k = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    k += 1
    ctx_l = " ".join(ow[max(0, i1 - 12):i1])
    ctx_r = " ".join(ow[i2:i2 + 8])
    line = old.count("\n", 0, len(" ".join(ow[:i1])))+1
    print(f"=== change {k} ({tag}) at old line {line}")
    print("CONTEXT-L:", ctx_l)
    print("OLD:", " ".join(ow[i1:i2]))
    print("NEW:", " ".join(nw[j1:j2]))
    print("CONTEXT-R:", ctx_r)
print("changes:", k)
