# SPDX-License-Identifier: MIT
"""Shortest S->E path length for every grid maze in a make.fun test file.

Run as ``python3 -P -s main.py``: reads the only file in /input and writes
one answer line per maze to /output/<id>.out.  For local runs, pass the
input and output paths as arguments.
"""
import sys
from itertools import compress, repeat, chain
from operator import add


def solve(data, mask, a, e):
    """Return the answer for the maze occupying data[a:e] (rows end in LF).

    Cell numbers are offsets into the file, so a row is W = C + 1 apart and
    the LF column is never open.  ``unseen`` holds the open cells of this
    maze only, which is what keeps moves off the top and bottom edges too.

    Bidirectional BFS, a whole level at a time, with every per-cell step
    done by C code (map/chain/set): expand the smaller frontier; the two
    frontiers stay in ``unseen`` until they are expanded, so the first level
    whose new cells touch the other frontier gives the distance.  The grid is
    bipartite, so a frontier's neighbours never include its own cells.
    """
    s = data.find(b'S', a, e)
    t = data.find(b'E', a, e)
    w = data.find(b'\n', a, e)
    w = (e if w < 0 else w) - a + 1
    unseen = set(compress(range(a, e), memoryview(mask)[a:e]))
    fa = {s}
    fb = {t}
    da = db = 0
    r1 = repeat(1)
    r2 = repeat(-1)
    r3 = repeat(w)
    r4 = repeat(-w)
    keep = unseen.intersection
    while True:
        if len(fa) > len(fb):
            fa, fb = fb, fa
            da, db = db, da
        new = keep(chain(map(add, fa, r1), map(add, fa, r2),
                         map(add, fa, r3), map(add, fa, r4)))
        if not new:
            return -1
        if not new.isdisjoint(fb):
            return da + db + 1
        unseen -= fa
        fa = new
        da += 1


def main():
    argv = sys.argv
    if len(argv) >= 3:
        src, dst = argv[1], argv[2]
    else:
        import os
        name = os.listdir('/input')[0]
        src = '/input/' + name
        stem = name[:-3] if name.endswith('.in') else name
        dst = '/output/' + stem + '.out'
    with open(src, 'rb') as f:
        data = f.read()
    out = []
    table = bytearray(256)
    for ch in b'.SE':
        table[ch] = 1
    # 1 for an open cell, 0 for a wall or a line feed: the LF ending every
    # row doubles as the wall column that stops moves off the side edges.
    mask = data.translate(table)
    n = len(data)
    find = data.find
    a = 0
    while a < n:
        if data[a] == 10:  # stray blank line: tolerated, nothing to answer
            a += 1
            continue
        e = find(b'\n\n', a)
        e = n if e < 0 else e + 1
        out.append('%d\n' % solve(data, mask, a, e))
        a = e + 1
    with open(dst, 'w') as f:
        f.write(''.join(out))


main()
