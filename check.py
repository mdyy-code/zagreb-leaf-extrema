"""Exact independent checks of the multiplicative sum Zagreb index.

Use Python 3.10+ with assertions enabled. The dynamic program selects
a leaf as the parent of a single branch containing all remaining vertices.
It never imposes the proposed degree counts or edge distributions.
"""
from collections import Counter
from functools import cache
from math import prod


def solver(degree_cap=None):
    """Return an exact optimizer with optional maximum degree."""

    @cache
    def branch(internal, excess, parent):
        # One branch with 'internal' nonleaves, 1+excess leaves,
        # and the edge to a parent of final degree 'parent'.
        if internal == 0:
            assert excess == 0
            return parent + 1
        # A root of final degree d has d-1 child branches.
        # Its contribution to excess over a single leaf is d-2.
        top = min(excess+2, degree_cap or (excess+2))
        best = None
        for d in range(2, top+1):
            k, b = internal-1, excess-(d-2)
            if (not k and b) or (degree_cap and b > (degree_cap-2)*k):
                continue
            value = (parent+d)*forest(k, b, d-1, d)
            if best is None or value < best:
                best = value
        assert best is not None
        return best

    @cache
    def forest(internal, excess, count, parent):
        # Exactly 'count' child branches, with an excess relative
        # to 'count' leaves. Split off a single child in every way.
        if count == 1:
            return branch(internal, excess, parent)
        if not internal:
            assert excess == 0
            return (parent+1)**count
        # The first child can be a leaf.
        best = (parent+1)*forest(internal, excess, count-1, parent)
        for k in range(1, internal+1):
            # If all nonleaves go to this child it takes all excess too.
            lo, hi = (excess if k == internal else 0), excess
            if degree_cap:
                lo = max(lo, excess-(degree_cap-2)*(internal-k))
                hi = min(hi, (degree_cap-2)*k)
            for b in range(lo, hi+1):
                value = branch(k,b,parent)*forest(internal-k,excess-b,count-1,parent)
                best = min(best,value)
        return best

    def minimum(n, leaves):
        assert 2 <= leaves < n
        k = n-leaves
        assert not degree_cap or leaves-2 <= (degree_cap-2)*k
        return branch(k, leaves-2, 1)

    return minimum


def predicted(n, leaves):
    """Return the value in Theorems 1 and 3, or None outside their range."""
    l = leaves
    k = n-l
    if l == 2:
        return 9*4**(n-3)
    if k == 1:
        return n**(n-1)
    h = l-2-k
    if h <= 0:
        q = min(l,n-2*l+2)
        num = 4**(n-1)*15**q*3**(l-3)
        den = 16**q*2**(l-3)
        assert num % den == 0
        return num//den
    if h > k and 4*h > 5*k-2:
        return None
    m = k-h
    L = 2*h-m+2
    if L <= 0:
        return 4**l*6**(-L)*7**(2*h+2)*8**(h-1)
    H = min(L//2,(h-2)//5)
    t = H if m < 0 or H >= 4 else 0
    e44,e45,e55 = (h-5*t-2,3*t+2,t-1) if t else (h-1,0,0)
    assert min(m+t,L-2*t,e44,e45,e55) >= 0
    return 4**(2*(m+t))*5**(L-2*t)*7**(m+t)*8**e44*9**e45*10**e55


def constructions():
    # Vertex names are 1,...,68. Entry v-2 is the parent of vertex v.
    a = list(range(1,22)) + [1]*3 + [v for v in range(2,22) for _ in range(2)] + [22]*3
    b = [1,2,3] + [1]*4 + [2]*3 + [3]*3 + [4]*4
    b += [5,6,7,8]  # four vertices of degree three
    b += [v for v in range(5,9) for _ in range(2)]
    b += [v for v in range(9,19) for _ in range(3)]
    b += [v for v in range(19,23) for _ in range(2)]
    return a,b


def evaluate(parents):
    assert len(parents) == 67
    edges = list(enumerate(parents,2))
    assert all(1 <= p < v for v,p in edges)
    degrees = Counter(v for edge in edges for v in edge)
    return Counter(degrees.values()),prod(degrees[v]+degrees[p] for v,p in edges)


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    solve = solver()
    chemical = solver(4)
    checked = feasible = 0
    for n in range(3,33):
        for l in range(2,n):
            expect = predicted(n,l)
            if expect is None:
                continue
            actual = solve(n,l)
            assert actual == expect, (n,l,expect,actual)
            checked += 1
            if l <= 2*(n-l)+2:
                assert actual == chemical(n,l), (n,l)
                feasible += 1
    print(f"Through n=32: {checked} predictions, {feasible} chemical comparisons.",flush=True)
    a,b = constructions()
    counts_a, va = evaluate(a)
    counts_b, vb = evaluate(b)
    assert counts_a == {1:46,4:22}
    assert counts_b == {1:46,3:4,4:14,5:4}
    assert va == 5**46*8**21
    assert vb == 4**8*5**38*7**4*9**14*10**3 == predicted(68,46)
    assert vb < va
    print("Order 68, 46 leaves. Both explicit trees verified.",flush=True)
    print(f"Chemical example:     {va}")
    print(f"Unrestricted example: {vb}",flush=True)
    assert va == chemical(68,46)
    assert vb == solve(68,46)
    print("Exact minima at (68,46) confirmed by both dynamic programs.")
    print("PASS")


if __name__ == "__main__":
    main()
