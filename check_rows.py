# SPDX-License-Identifier: Apache-2.0
"""Small exact checks for the free-fermion row formulas. Uses only Python 3."""
from fractions import Fraction as F
from itertools import combinations
from math import cos, sin, pi


def require(condition):
    if not condition:
        raise AssertionError("row check failed")


def transpose(a):
    return [list(row) for row in zip(*a)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def power(a, k):
    out = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(k):
        out = mul(a, out)
    return out


def invdet(a):
    n = len(a)
    aug = [list(map(F, row)) + [F(i == j) for j in range(n)]
           for i, row in enumerate(a)]
    det = F(1)
    for i in range(n):
        k = next((k for k in range(i, n) if aug[k][i]), None)
        if k is None:
            return 0, None
        if k != i:
            aug[k], aug[i] = aug[i], aug[k]
            det = -det
        pivot = aug[i][i]
        det *= pivot
        aug[i] = [x/pivot for x in aug[i]]
        for k in range(n):
            if k != i and aug[k][i]:
                aug[k] = [x - aug[k][i]*y for x, y in zip(aug[k], aug[i])]
    return det, [row[n:] for row in aug]


def heights(w, occupied, start=0):
    row = [start]
    for i in range(w):
        row.append(row[-1] + (1 if i in occupied else -1))
    return row


def physical_step(w, p, q, opposite):
    # Evaluate the finite-domain weights directly. Remove a common sqrt(2)
    # from each step when the two side arrows are opposed.
    x, y = heights(w, p), heights(w, q, 1)
    if any(abs(a-b) != 1 for a, b in zip(x, y)):
        return 0
    count = sum(x[i] == y[i+1] and x[i+1] == y[i] for i in range(w))
    require(count % 2 == opposite)
    return 2 ** (count // 2)


def columns(w, p, kernel, r, opposite):
    if not opposite:
        return [[row[i] for i in p] for row in power(kernel, r)]
    # For r>=1 the occupied constant column is always present.
    k = power(kernel, r)
    return [[1] + [row[i]-row[p[0]] for i in p[1:]] for row in k]


def convolution(a, b):
    out = [0.]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def check_interpolation():
    maximum = 0.
    count = 0
    for w in range(2, 9):
        for opposite in (0, 1):
            for n in range(1, w):
                for p in combinations(range(w), n):
                    angles = [(i+.5)*pi/w for i in p]
                    poly = [1] if opposite else [1, 1]
                    for x in angles:
                        poly = convolution(poly, [1, -2*cos(x), 1])
                    inverse = [1]
                    for d in range(w-n):
                        if d > 0:
                            inverse.append(-sum(a*b for a, b in
                                                zip(poly[1:], reversed(inverse))))
                        terms = convolution(poly, inverse + inverse[-2::-1])
                        a = n+d
                        for x in angles:
                            if opposite:
                                fitted = (-terms[a]/2 -
                                          sum(terms[a-b]*cos(b*x) for b in range(1, n)))
                                wanted = cos(a*x)
                            else:
                                fitted = -sum(terms[a-b]*cos((b+.5)*x) for b in range(n))
                                wanted = cos((a+.5)*x)
                            maximum = max(maximum, abs(fitted-wanted))
                            count += 1
    require(maximum < 1e-10)
    print("checked interpolation identities", count, "max residual", format(maximum, ".3g"))


def check():
    steps = covariances = means = cases = eigenvectors = 0
    error = 0.
    for w in range(2, 7):
        a = [[int(i == j) + 2*int(i > j) for j in range(w)] for i in range(w)]
        for opposite in (0, 1):
            kernel = mul(transpose(a), a)
            if opposite:
                q = [[F(i == j)-F(1, w) for j in range(w)] for i in range(w)]
                kernel = mul(mul(q, kernel), q)
            for k in range(opposite, w):
                theta = (k + (1-opposite)/2)*pi/w
                v = [cos((i+.5)*theta) for i in range(w)]
                lam = (cos(theta/2)/sin(theta/2))**2
                for i, row in enumerate(kernel):
                    residual = abs(sum(x*y for x, y in zip(v, row))-lam*v[i])
                    error = max(error, residual)
                eigenvectors += 1
            for n in range(1, w):
                starts = list(combinations(range(w), n))
                mids = list(combinations(range(w), n-opposite))
                transition = []
                for r in mids:
                    weights = []
                    for p in starts:
                        weight = physical_step(w, p, r, opposite)
                        minor = [[a[i][j] for j in p] for i in r]
                        if opposite:
                            minor.append([2]*n)
                        require(invdet(minor)[0] == (1+opposite)*weight)
                        steps += 1
                        weights.append(weight)
                    transition.append(weights)
                # Independent physical weights for three pairs of steps.
                pair = mul(transpose(transition), transition)
                twice = mul(pair, pair)
                endpoints = [(0, 0), (0, -1), (-1, 0),
                             (len(starts)//2, len(starts)//3)]
                for b, t in endpoints:
                    for r in (1, 2):
                        weights = [x*y for x, y in zip(
                            (pair if r == 1 else twice)[b],
                            (pair if r == 2 else twice)[t])]
                        total = sum(weights)
                        if not total:
                            continue
                        x = columns(w, starts[b], kernel, r, opposite)
                        y = columns(w, starts[t], kernel, 3-r, opposite)
                        _, inv = invdet(mul(transpose(y), x))
                        require(inv is not None)
                        p = mul(mul(x, inv), transpose(y))
                        rows = [heights(w, row) for row in starts]
                        avg = [F(sum(a*h[i] for a, h in zip(weights, rows)), total)
                               for i in range(1, w)]
                        cases += 1
                        for i in range(1, w):
                            require(avg[i-1] == 2*sum(p[k][k] for k in range(i))-i)
                            means += 1
                            for j in range(i, w):
                                direct = (F(sum(a*h[i]*h[j] for a, h
                                                in zip(weights, rows)), total)
                                          - avg[i-1]*avg[j-1])
                                predicted = 4*sum(p[k][l]*p[l][k]
                                                  for k in range(i) for l in range(j, w))
                                require(predicted == direct)
                                covariances += 1
    require(error < 1e-10)
    print("checked minors", steps, "row cases", cases,
          "means", means, "covariances", covariances)
    print("checked eigenvectors", eigenvectors, "max residual", format(error, ".3g"))


if __name__ == "__main__":
    check()
    check_interpolation()
