import os
import sys

POPCOUNT = bytes(bin(i).count("1") for i in range(256))


GEOMETRY = {}


def geometry(n):
    """Peers and lines per size, built once: a batch of 32 puzzles shares its sizes."""
    got = GEOMETRY.get(n)
    if got is None:
        rows = [[r * n + c for c in range(n)] for r in range(n)]
        cols = [[r * n + c for r in range(n)] for c in range(n)]
        got = (build_peers(n), rows + cols)
        GEOMETRY[n] = got
    return got


def build_peers(n):
    n2 = n * n
    peers = []
    for r in range(n):
        base = r * n
        for c in range(n):
            p = []
            for cc in range(n):
                if cc != c:
                    p.append(base + cc)
            for rr in range(n):
                if rr != r:
                    p.append(rr * n + c)
            peers.append(p)
    return peers


def solve(n, givens, ineqs):
    n2 = n * n
    full = (1 << n) - 1
    dom = [full] * n2
    for idx, v in givens:
        dom[idx] = 1 << (v - 1)

    peers, lines = geometry(n)

    pairs = [[] for _ in range(n2)]
    for a, b in ineqs:
        pairs[a].append((a, b))
        pairs[b].append((a, b))

    def propagate(d, seed=None):
        # A branch changes one cell, so the queue starts there and the consequences
        # flow out through peers and inequalities; the root starts with every cell.
        stack = list(range(n2)) if seed is None else list(seed)
        inq = bytearray(n2)
        for c in stack:
            inq[c] = 1
        while stack:
            c = stack.pop()
            inq[c] = 0
            m = d[c]
            if not m:
                return False
            if not m & (m - 1):
                for p in peers[c]:
                    mp = d[p]
                    if mp & m:
                        mp &= ~m
                        if not mp:
                            return False
                        d[p] = mp
                        if not inq[p]:
                            inq[p] = 1
                            stack.append(p)
            for lo, hi in pairs[c]:
                mlo = d[lo]
                mhi = d[hi]
                if not mlo or not mhi:
                    return False
                cut = (1 << (mhi.bit_length() - 1)) - 1
                if mlo & ~cut:
                    mlo &= cut
                    if not mlo:
                        return False
                    d[lo] = mlo
                    if not inq[lo]:
                        inq[lo] = 1
                        stack.append(lo)
                cut = full & ~((1 << ((mlo & -mlo).bit_length())) - 1)
                if mhi & ~cut:
                    mhi &= cut
                    if not mhi:
                        return False
                    d[hi] = mhi
                    if not inq[hi]:
                        inq[hi] = 1
                        stack.append(hi)
        return True

    def hidden(d):
        changed = None
        for cells in lines:
            once = 0
            twice = 0
            for c in cells:
                m = d[c]
                twice |= once & m
                once |= m
            singles = once & ~twice
            if singles:
                for c in cells:
                    s = singles & d[c]
                    if s:
                        if s & (s - 1):
                            return None
                        if s != d[c]:
                            d[c] = s
                            if changed is None:
                                changed = []
                            changed.append(c)
        return [] if changed is None else changed

    def settle(d, seed=None):
        while True:
            if not propagate(d, seed):
                return False
            seed = hidden(d)
            if seed is None:
                return False
            if not seed:
                return True

    def search(d):
        best = -1
        bestn = n + 1
        for i in range(n2):
            m = d[i]
            cnt = POPCOUNT[m]
            if 1 < cnt < bestn:
                bestn = cnt
                best = i
                if cnt == 2:
                    break
        if best < 0:
            return d
        m = d[best]
        while m:
            bit = m & -m
            m ^= bit
            d2 = d[:]
            d2[best] = bit
            if settle(d2, (best,)):
                r = search(d2)
                if r is not None:
                    return r
        return None

    if not settle(dom):
        return None
    res = search(dom)
    if res is None:
        return None
    return [m.bit_length() for m in res]


def main():
    if len(sys.argv) > 2:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        names = sorted(os.listdir("/input"))
        name = next((x for x in names if x.endswith(".in")), names[0])
        in_path = "/input/" + name
        out_path = "/output/" + (name[:-2] + "out" if name.endswith(".in") else name)
        os.makedirs("/output", exist_ok=True)
    with open(in_path, "rb") as f:
        vals = list(map(int, f.read().split()))
    p = 0
    t = vals[p]
    p += 1
    out = []
    for _ in range(t):
        n = vals[p]
        k = vals[p + 1]
        p += 2
        n2 = n * n
        givens = []
        for i in range(n2):
            v = vals[p]
            p += 1
            if v:
                givens.append((i, v))
        ineqs = []
        for _ in range(k):
            ineqs.append((vals[p] * n + vals[p + 1], vals[p + 2] * n + vals[p + 3]))
            p += 4
        grid = solve(n, givens, ineqs)
        for r in range(n):
            out.append(" ".join(map(str, grid[r * n:r * n + n])))
    with open(out_path, "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


main()
