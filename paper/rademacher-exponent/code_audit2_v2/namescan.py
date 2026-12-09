"""Name scan: prints lines of the given files that match company or product names, or an e-mail address.

The name patterns are stored rot13-encoded so that this file itself contains no such names.
Usage: python3 namescan.py FILE...
"""
import codecs, re, sys
PAT = codecs.decode('bcranv|naguebcvp|tbbtyr|zvpebfbsg|\\ozrgn\\o|knv|k\\.nv|phefbe|tebx|pynhqr|tcg|pungtcg|trzvav|qrrczvaq|yynzn|zvfgeny|pbcvybg|aivqvn|nznmba|\\ovoz\\o|nccyr|qrrcfrrx|crecyrkvgl|\\oobg\\o|\\ontrag|\\oyyz|ynathntr zbqry|negvsvpvny vagryyvtrapr', 'rot13') + r'|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}'
rx = re.compile(PAT, re.I)
hits = 0
for path in sys.argv[1:]:
    for i, line in enumerate(open(path, encoding='utf-8', errors='replace'), 1):
        if rx.search(line):
            hits += 1
            print(f"{path}:{i}: {line.rstrip()[:160]}")
print(f"{hits} matching line(s)")
