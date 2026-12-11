#!/usr/bin/env python3
"""
Erdős Problem #241 (generalized B_r) — parallel driver for chunk checkers.

Launches `nworkers` chunk workers (a2 strided across cores), streams their
exit status, and prints the combined verdict:
  - EXISTS <set>  as soon as any worker finds a witness (others are killed)
  - NONE          once every worker has exhausted its chunk

Usage:
  python3 ex241_par_driver.py N k r [nworkers] [binary]

Examples:
  python3 ex241_par_driver.py 500 6 7 4 ./ex241_brfast2
  python3 ex241_par_driver.py 650 6 8 4 ./ex241_brfast2
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time


def main() -> int:
    if len(sys.argv) < 4:
        print(__doc__)
        return 2
    N = int(sys.argv[1])
    k = int(sys.argv[2])
    r = int(sys.argv[3])
    nworkers = int(sys.argv[4]) if len(sys.argv) > 4 else os.cpu_count() or 1
    binary = sys.argv[5] if len(sys.argv) > 5 else "./ex241_brfast2"

    t0 = time.time()
    tmpdir = tempfile.mkdtemp(prefix="ex241par_")
    procs = []
    outfiles = []
    for w in range(nworkers):
        outpath = os.path.join(tmpdir, f"worker{w}.out")
        outfiles.append(outpath)
        with open(outpath, "w") as fh:
            p = subprocess.Popen(
                [binary, "chunk", str(N), str(k), str(r), str(w), str(nworkers)],
                stdout=fh, stderr=subprocess.STDOUT,
            )
        procs.append(p)

    witness_line = None
    while True:
        alive = 0
        for w, p in enumerate(procs):
            rc = p.poll()
            if rc is None:
                alive += 1
            elif rc == 0:
                try:
                    txt = open(outfiles[w]).read().strip()
                except OSError:
                    txt = ""
                witness_line = txt
                for q in procs:
                    if q.poll() is None:
                        q.kill()
                for q in procs:
                    q.wait()
                break
        if witness_line is not None:
            break
        if alive == 0:
            break
        time.sleep(0.5)

    dt = time.time() - t0
    if witness_line is not None:
        print(f"N={N} k={k} r={r}: PARALLEL {witness_line}  [wall {dt:.1f}s, "
              f"{nworkers} workers]")
        return 0

    lines = []
    for path in outfiles:
        try:
            lines.append(open(path).read().strip())
        except OSError:
            lines.append("(no output)")
    print(f"N={N} k={k} r={r}: PARALLEL NONE  [wall {dt:.1f}s, {nworkers} workers]")
    for ln in lines:
        print(f"  {ln}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
