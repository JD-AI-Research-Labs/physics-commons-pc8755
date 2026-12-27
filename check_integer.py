# SPDX-License-Identifier: Apache-2.0
"""Exact cap minors with mixed marks spanning the exposed middle vertex."""

from itertools import combinations, product

N = 4
W = 2 * N
OCC = list(combinations(range(W), N))


def cap(cells, left, right, marks):
    """Sum over a one-row lower cap as in check_caps.py, changing the exposed data.

    The heights at the two ends of the interval [left, right] are zero.
    Every weight is stored in the basis 1, sqrt(2).
    """
    free = [i for i in range(1, N) if i - 1 in cells and i in cells]
    out = {}
    for occ in OCC:
        h = [0]
        for j in range(W):
            h.append(h[-1] + (1 if j in occ else -1))
        z = [0, 0]
        if (all(i in free or left < 2*i < right or h[2*i] == 0
                for i in range(N+1)) and all(h[i] == v for i, v in marks)):
            for bottom in product((-1, 1), repeat=len(cells)):
                below = dict(zip(cells, bottom))
                if any(abs(h[2*j] - below[i]) != 1
                       for i in cells for j in (i, i+1)):
                    continue
                k = sum(h[2*i] == h[2*i+2] and h[2*i+1] == below[i]
                        for i in cells)
                k += sum(h[2*i] == 0 and below[i-1] == below[i] for i in free)
                z[k % 2] += 2**(k//2)
        out[occ] = tuple(z)
    return out


def words(left, right):
    """Enumerate all distinct admissible mark lists with gaps at most two."""
    variants = set()
    for path in product((-1, 1), repeat=right-left):
        if sum(path):
            continue
        for mask in product((False, True), repeat=right-left-1):
            if any(not a and not b for a, b in zip(mask, mask[1:])):
                continue
            marks = tuple((left+i, sum(path[:i]))
                          for i, marked in enumerate(mask, 1) if marked)
            variants.add(marks)
    return sorted(variants)


def check():
    count = identities = 0
    for cells, left, right in [([0, 1], 4, 8), ([2, 3], 0, 4), ([0, 3], 2, 6)]:
        for marks in words(left, right):
            weights = cap(cells, left, right, marks)
            if not any(a or b for a, b in weights.values()):
                raise ArithmeticError(("zero cap", cells, marks))
            for small in combinations(range(W), N-1):
                for large in combinations(range(W), N+1):
                    p = q = 0
                    for i, j in enumerate(large):
                        if j in small:
                            continue
                        sign = (-1)**(i + sum(x > j for x in small))
                        a, b = weights[tuple(sorted(small+(j,)))]
                        u, v = weights[large[:i]+large[i+1:]]
                        p += sign*(a*u+2*b*v)
                        q += sign*(a*v+b*u)
                    if p or q:
                        raise ArithmeticError((cells, marks, small, large))
                    identities += 1
            count += 1
    print("mixed caps", count, "Pluecker identities", identities)


if __name__ == "__main__":
    check()
