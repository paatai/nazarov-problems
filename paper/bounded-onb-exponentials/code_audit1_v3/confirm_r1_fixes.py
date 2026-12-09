"""Paper audit 1, version 3, confirmation round: the required fixes R1-R7 of AUDIT_paper_1_v3.md in revision 1.

For every (id, old, new) of check_fix_strings.py: number of occurrences of the old and of the new text in main.tex
(md5 65bc3400fdda55a6ec4150aed4f8e71e). Where the writer deviated, prints the revised passage.
Output: confirm_r1_fixes.txt next to this file.
"""
import hashlib
import os
import re

from check_fix_strings import FIXES, HERE, SRC

src = open(SRC).read()
lines = [f"main.tex md5 {hashlib.md5(open(SRC, 'rb').read()).hexdigest()}"]
for fid, old, new in FIXES:
    co, cn = src.count(old), src.count(new)
    lines.append(f"{fid}: old text {co}x, new text {cn}x" + ("" if cn == 1 and co == 0 else "  <- revised wording, shown below"))
    if not (cn == 1 and co == 0):
        key = {"R3": r"Theorem~2\]\{La2\}", "R6c": r"Cancellation appears", "R6d": r"the mean of \$\|Q_\{n\+j,j\}\|\^2\$",
               "R7d": r"for all computed \$m\\le8\$", "R7e": r"comes close to"}.get(fid)
        for mm in re.finditer(key, src) if key else []:
            lines.append("    ..." + src[max(0, mm.start() - 160):mm.end() + 260].replace("\n", " ") + "...")
open(os.path.join(HERE, "confirm_r1_fixes.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
