# SPDX-License-Identifier: Apache-2.0
"""Exact small cap tests and a floating-point check of the integral kernel."""

from itertools import combinations, product
from math import asinh, cos, cosh, fsum, pi, sin, sqrt


def cap(n, cells):
    """Lower cap one cell deep on an arbitrary subset, all perimeter values 0.

    Store each weight as a pair of integer coefficients in 1, sqrt(2).
    Coordinates refer to steps, with zero-based indices.
    """
    allowed = [i for i in range(1, n) if i-1 in cells and i in cells]
    out = {}
    for occ in combinations(range(2*n), n):
        h = [0]
        for j in range(2*n):
            h.append(h[-1] + (1 if j in occ else -1))
        z = [0, 0]
        if all(i in allowed or h[2*i] == 0 for i in range(n+1)):
            for values in product((-1, 1), repeat=len(cells)):
                below = dict(zip(cells, values))
                if any(abs(h[2*j] - below[i]) != 1
                       for i in cells for j in (i, i+1)):
                    continue
                # One horizontal diamond per cell and a vertical diamond
                # between each consecutive pair of lower cells.
                k = sum(h[2*i] == h[2*i+2] and h[2*i+1] == below[i]
                        for i in cells)
                k += sum(h[2*i] == 0 and below[i-1] == below[i]
                         for i in allowed)
                z[k % 2] += 2**(k//2)
        out[occ] = tuple(z)
    return out


def check_minors():
    cnt = rels = 0
    for n in (2, 3, 4):
        steps = range(2*n)
        for mask in range(1 << n):
            cells = [i for i in range(n) if (mask >> i) & 1]
            weights = cap(n, cells)
            if not any(x or y for x, y in weights.values()):
                raise ArithmeticError("zero cap")
            cnt += 1
            for small in combinations(steps, n-1):
                for large in combinations(steps, n+1):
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
                        raise ArithmeticError((n, cells, small, large))
                    rels += 1
    print("caps", cnt, "Pluecker identities", rels)


def check_kernel():
    # Plate3 with t = 2 asinh(sin v), 0 < v < pi/2.
    size = 1024
    c = sqrt(2)
    quad = []
    for i in range(size):
        v = (i+.5)*pi/(2*size)
        quad.append((2*asinh(sin(v)), (1+c)*cos(v)**2/(size*(1+sin(v)**2))))
    count, err = 0, 0.
    for n in range(1, 25):
        samples = []
        for i in range(n):
            y = (i+.5)*pi/n
            theta = (pi-y)/2
            w = (1+c)*(sqrt(1+cos(theta)**2)-c*cos(theta))/sin(theta)
            samples.append((y, w))
        for k in range(1, 2*n):
            sample = fsum(w*sin(k*y) for y, w in samples)/n
            value = fsum(weight*cosh((n-k)*t)/cosh(n*t) for t, weight in quad)
            err = max(err, abs(value-sample))
            count += 1
    if err > 1e-11:
        raise ArithmeticError(err)
    print("kernel values", count, "max error", err)


if __name__ == "__main__":
    check_minors()
    check_kernel()
