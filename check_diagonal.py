# SPDX-License-Identifier: Apache-2.0
"""Small floating-point cross-check of the diagonal transfer (Python 3)."""
from itertools import product
from math import asinh, atanh, cos, cosh, exp, pi, sin, sinh, sqrt


c = sqrt(2)
W, m, r = 8, 3, 1
v = (0, 1, 2, 1, 0, -1, -2, -1, 0)
flat = (0,) * (W+1)
sites = [(i, t) for t in range(2*m + 1)
         for i in range(t % 2, W+1, 2)]



def direct(e, low, high):
    h = {(i, t): (low[i] if t <= 1 else high[i]) for i, t in sites}
    hidden = [(i, t) for i, t in sites if 0 < i < W and (
        2 <= t <= 2*m-2 or
        t == 1 and low[i-1] == low[i+1] or
        t == 2*m-1 and high[i-1] == high[i+1])]
    count = 0
    z = 0.0
    first = [0.0] * 3
    second = [0.0] * 3
    for signs in product((-1, 1), repeat=len(hidden)):
        for (i, t), s in zip(hidden, signs):
            h[i, t] = h[i-1, 2*m if t == 2*m-1 else t-1] + s
        if any(abs(h[i, t] - h[i+d, t+1]) != 1
               for i, t in sites for d in (-1, 1) if (i+d, t+1) in h):
            continue
        count += 1
        weight = 1.0
        for t in range(1, 2*m):
            for i in range(1, W):
                if (i+t) % 2 == 1:
                    if h[i, t-1] == h[i, t+1] and h[i-1, t] == h[i+1, t]:
                        weight *= c
        for t in range(1, 2*m, 2):
            if h[1, t] > 0:
                weight *= c+e
            if h[W-1, t] < 0:
                weight *= c-e
        z += weight
        row = [h[i, 2*r+i%2] for i in range(W+1)]
        for k in range(1, 4):
            value = sum(cos((i+0.5)*k*pi/W) for i in range(W)
                        if row[i+1] > row[i])
            first[k-1] += value * weight
            second[k-1] += value**2 * weight
    return count, [(x/z, y/z-(x/z)**2) for x, y in zip(first, second)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def inverse(a):
    n = len(a)
    aux = [list(row)+[float(j == i) for j in range(n)]
           for i, row in enumerate(a)]
    for k in range(n):
        best = max(range(k, n), key=lambda i: abs(aux[i][k]))
        aux[k], aux[best] = aux[best], aux[k]
        aux[k] = [x/aux[k][k] for x in aux[k]]
        for i in range(n):
            if i != k:
                aux[i] = [x-aux[i][k]*y for x, y in zip(aux[i], aux[k])]
    return [row[n:] for row in aux]


def spectral(e, low, high):
    angles = [(j+0.5)*pi/W for j in range(W)]
    trig = cos if e == 1 else sin
    V = [[sqrt(2/W)*trig((i+0.5)*a) for a in angles] for i in range(W)]
    z = [atanh(sin(a)/c)/2 for a in angles]
    log_lam = [2*asinh(cos(a)) for a in angles]

    def basis(sign):
        # J v_j = -2 e sin(theta_j) v_(W+1-j) in one-based indices.
        return [[cosh(z[j])*row[j]-sign*e*sinh(z[j])*row[-1-j]
                 for j in range(W)] for row in V]

    right, left = basis(1), basis(-1)

    def advanced(t, basis_rows, profile):
        obs = []
        for i in range(0, W, 2):
            diff = profile[i+2] - profile[i]
            if diff == 2:
                obs.extend([[i], [i+1]])
            elif diff == 0:
                obs.append([i, i+1])
        return mul(basis_rows, [[sum(left[i][j] for i in group)*exp(t*log_lam[j])
                                 for group in obs] for j in range(W)])

    a, b = advanced(r, right, low), transpose(advanced(m-0.5-r, left, high))
    kernel = mul(mul(a, inverse(mul(b, a))), b)
    out = []
    for k in range(1, 4):
        test = [cos((j+0.5)*k*pi/W) for j in range(W)]
        mean = sum(kernel[i][i]*test[i] for i in range(W))
        var = sum(test[i]*test[j]*kernel[i][j]*((i == j)-kernel[j][i])
                  for i in range(W) for j in range(W))
        out.append((mean, var))
    return out


if __name__ == "__main__":
    for sign, low in product((-1, 1), (v, flat)):
        count, moments = direct(sign, low, v)
        discrepancy = max(abs(x-y) for a, b in zip(moments, spectral(sign, low, v))
                          for x, y in zip(a, b))
        if not count or not discrepancy < 1e-8:
            raise AssertionError((count, sign, discrepancy))
        print("sign", sign, "configurations", count, "three modes OK")
