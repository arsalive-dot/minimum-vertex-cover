import os
import sys

sys.setrecursionlimit(10000)


def alpha_component(adj, comp_adj, mask):
    """Size of a maximum independent set of the induced subgraph on mask."""
    taken = 0
    # Vertices of degree at most 1 can always be taken into some
    # maximum independent set (with their neighbour, if any, left out).
    while mask:
        found = -1
        m = mask
        while m:
            b = m & -m
            v = b.bit_length() - 1
            m ^= b
            if (adj[v] & mask).bit_count() <= 1:
                found = v
                break
        if found < 0:
            break
        taken += 1
        mask &= ~((adj[found] & mask) | (1 << found))
    if not mask:
        return taken

    # Greedy lower bound: repeatedly take a vertex of fewest
    # remaining neighbours.  (Benchmarked against two and four
    # tie-break variants and against none: one pass was fastest
    # overall while keeping a bound in hand for hard graphs.)
    best = 0
    m = mask
    while m:
        bv = -1
        bd = 1000000
        mm = m
        while mm:
            b = mm & -mm
            v = b.bit_length() - 1
            mm ^= b
            d = (adj[v] & m).bit_count() * 64 + v
            if d < bd:
                bd = d
                bv = v
        best += 1
        m &= ~((adj[bv] & m) | (1 << bv))

    # Branch and bound for a maximum clique of the complement graph
    # (a maximum independent set here).  Colouring the complement
    # partitions the remaining vertices into cliques of this graph;
    # an independent set takes at most one vertex from each clique,
    # so the colour number bounds what a branch can still add.
    def expand(cur, cand):
        nonlocal best
        verts = []
        colors = []
        uncolored = cand
        color = 0
        while uncolored:
            color += 1
            avail = uncolored
            while avail:
                b = avail & -avail
                v = b.bit_length() - 1
                verts.append(v)
                colors.append(color)
                uncolored ^= b
                avail &= adj[v]
        for i in range(len(verts) - 1, -1, -1):
            if cur + colors[i] <= best:
                return
            v = verts[i]
            new_cand = cand & comp_adj[v]
            if new_cand:
                expand(cur + 1, new_cand)
            elif cur + 1 > best:
                best = cur + 1
            cand ^= 1 << v

    expand(0, mask)
    return taken + best


def min_vertex_cover(adj, n):
    full = (1 << n) - 1
    comp_adj = [full ^ adj[v] ^ (1 << v) for v in range(n)]
    alpha = 0
    remaining = full
    while remaining:
        # One connected component at a time.
        comp = remaining & -remaining
        frontier = comp
        while frontier:
            nb = 0
            m = frontier
            while m:
                b = m & -m
                nb |= adj[b.bit_length() - 1]
                m ^= b
            frontier = nb & remaining & ~comp
            comp |= frontier
        alpha += alpha_component(adj, comp_adj, comp)
        remaining ^= comp
    return n - alpha


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    pos = 1
    out = []
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[pos]
            v = nums[pos + 1]
            pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(min_vertex_cover(adj, n)))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    try:
        for entry in sorted(os.listdir(in_dir)):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is None:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    with open(os.path.join(in_dir, name), "rb") as fh:
        result = solve(fh.read())
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
