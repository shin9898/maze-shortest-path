# SPDX-License-Identifier: MIT
"""Shortest S->E path length for every grid maze in a make.fun test file.

Run as ``python3 -P -s main.py``: reads the only file in /input and writes
one answer line per maze to /output/<id>.out.  For local runs, pass the
input and output paths as arguments.
"""
import sys


def solve(data, mask, a, e):
    """Return the answer for the maze occupying data[a:e] (rows end in LF).

    ``vis`` is the maze's bytes mapped through ``mask`` (open cell = 6,
    wall or LF = 0) with W zero bytes before it and W + 1 after it, where
    W = C + 1.  A cell's neighbours are v +- 1 and v +- W: the LF ending
    every row is the wall column at the sides and the zero padding is the
    wall row above and below, so no move needs a bounds check or can wrap.

    Bidirectional BFS a whole level at a time, always expanding the side
    with the smaller frontier.  Cells reached from S are marked 2, from E
    4; the side being expanded tests ``vis[v] & other`` (6 = unseen or the
    other side's mark), so a single test skips walls and its own cells, and
    reaching the other side's mark ends the search.  Expanding whole levels
    makes the first meeting a shortest path: da + 1 + db moves.
    """
    w = data.find(b'\n', a, e)
    w = (e if w < 0 else w) - a + 1
    vis = bytearray(w) + mask[a:e] + bytes(w + 1)
    s = data.find(b'S', a, e) - a + w
    t = data.find(b'E', a, e) - a + w
    vis[s] = 2
    vis[t] = 4
    fa = [s]
    fb = [t]
    da = db = 0
    ma, ta = 2, 4  # side being expanded: its mark, the other side's mark
    while True:
        if len(fa) > len(fb):
            fa, fb = fb, fa
            da, db = db, da
            ma, ta = ta, ma
        if len(fa) == 1:
            # Corridor fast path: while this side's frontier is one cell it
            # stays the smaller (or equal) side, so keep stepping it without
            # building a list per level until it forks or dies out.
            u = fa[0]
            while True:
                k = -1
                more = None
                v = u + 1
                if vis[v] & ta:
                    if vis[v] == ta:
                        return da + db + 1
                    vis[v] = ma
                    k = v
                v = u - 1
                if vis[v] & ta:
                    if vis[v] == ta:
                        return da + db + 1
                    vis[v] = ma
                    if k < 0:
                        k = v
                    else:
                        more = [k, v]
                v = u + w
                if vis[v] & ta:
                    if vis[v] == ta:
                        return da + db + 1
                    vis[v] = ma
                    if k < 0:
                        k = v
                    elif more is None:
                        more = [k, v]
                    else:
                        more.append(v)
                v = u - w
                if vis[v] & ta:
                    if vis[v] == ta:
                        return da + db + 1
                    vis[v] = ma
                    if k < 0:
                        k = v
                    elif more is None:
                        more = [k, v]
                    else:
                        more.append(v)
                da += 1
                if more is not None:
                    fa = more
                    break
                if k < 0:
                    return -1
                u = k
            continue
        nxt = []
        push = nxt.append
        for u in fa:
            v = u + 1
            if vis[v] & ta:
                if vis[v] == ta:
                    return da + db + 1
                vis[v] = ma
                push(v)
            v = u - 1
            if vis[v] & ta:
                if vis[v] == ta:
                    return da + db + 1
                vis[v] = ma
                push(v)
            v = u + w
            if vis[v] & ta:
                if vis[v] == ta:
                    return da + db + 1
                vis[v] = ma
                push(v)
            v = u - w
            if vis[v] & ta:
                if vis[v] == ta:
                    return da + db + 1
                vis[v] = ma
                push(v)
        if not nxt:
            return -1
        fa = nxt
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
        table[ch] = 6
    # 6 for an open cell, 0 for a wall or a line feed: the LF ending every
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
