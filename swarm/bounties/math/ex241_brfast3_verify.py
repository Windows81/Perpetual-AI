#!/usr/bin/env python3
"""Verify ex241_brfast3 (reflection-pruned) vs ex241_brfast2 (tracked reference,
itself node-count-verified against ex241_brchunk) at known jump boundaries,
and validate every witness independently in Python.

Cases are chosen to finish in well under a minute each. Exit 0 iff all
verdicts agree and all witnesses are genuine B_r sets with a1=1, |A|=k, max<=N.
"""
import itertools, re, subprocess, sys

REF, NEW = "./ex241_brfast2", "./ex241_brfast3"

def parse(out):
    m = re.search(r"EXISTS \{([0-9,]+)\}", out)
    return (True, [int(x) for x in m.group(1).split(",")]) if m else (False, None)

def run(binary, N, k, r):
    p = subprocess.run([binary, "check", str(N), str(k), str(r)],
                       capture_output=True, text=True, timeout=300)
    return parse(p.stdout + p.stderr)

def is_Br(A, r):
    sums = set()
    for combo in itertools.combinations_with_replacement(A, r):
        s = sum(combo)
        if s in sums: return False
        sums.add(s)
    return len(sums) == len(list(itertools.combinations_with_replacement(A, r)))

cases = [
    (200, 6, 5), (201, 6, 5),   # B5 k6 jump at 201
    (357, 6, 6),                # B6 k6 jump at 357 (EXISTS side; 356 NONE is slow)
    (212, 7, 4),                # B4 k7 jump at 212 (EXISTS side)
    (313, 5, 9),                # B9 k5 jump at 313 (EXISTS side)
    (46, 6, 3),                 # B3 k6 witness {1,3,12,27,43,46}
    (300, 6, 8),                # B8 k6 NONE, large tree
]
fails = 0
for (N, k, r) in cases:
    ex_r, w_r = run(REF, N, k, r); ex_n, w_n = run(NEW, N, k, r)
    ok = ex_r == ex_n
    for ex, w in ((ex_r, w_r), (ex_n, w_n)):
        if ex and (w is None or len(w) != k or w[0] != 1 or w[-1] > N or not is_Br(w, r)):
            ok = False
    print(("OK  " if ok else "FAIL"), f"N={N} k={k} r={r}: "
          f"ref={'EXISTS '+str(w_r) if ex_r else 'NONE'} "
          f"new={'EXISTS '+str(w_n) if ex_n else 'NONE'}", flush=True)
    if not ok: fails += 1
print("FAILURES:", fails, "/", len(cases))
sys.exit(1 if fails else 0)
