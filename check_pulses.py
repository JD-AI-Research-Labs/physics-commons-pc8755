# SPDX-License-Identifier: Apache-2.0
"""Optional diagnostic for D18 using the finite end plane. Requires NumPy."""
from math import atan, pi, sin, sqrt, tan

import numpy as np


def estimate(d, n):
    """First mode from the actual finite graph, without the reduced inverse."""
    # theta holds the n leading frequencies and the first trailing frequency.
    theta = (np.arange(1, n+2) - 0.5) * pi / (2*n)
    x = np.outer(theta, 2*np.arange(1, n+1)-1)
    z = 0.5 * np.arctanh(np.sin(theta)/sqrt(2))
    a = np.cosh(z)*np.cos(theta/2) - np.sinh(z)*np.sin(theta/2)
    b = np.cosh(z)*np.sin(theta/2) + np.sinh(z)*np.cos(theta/2)
    out = []
    for sign in [1, -1]:
        v = a[:, None] * (np.cos(x) if sign == 1 else np.sin(x))
        # Column j+1 is replaced by the difference vector on the jth pair.
        mid = x[:, d-1:n-1:d]
        v[:, d::d] = b[:, None] * (-np.sin(mid) if sign == 1 else np.cos(mid))
        row = np.linalg.solve(v[:-1].T, v[-1])
        out.append((sign + row[-1])/2)
    return out


def height(d):
    def ratio(y):
        return sqrt(1 + 2*tan(y)**2) - sqrt(2)*tan(y)
    return 2/pi*atan(1/(2*sum(sin(2*pi*b/d)*ratio(pi*b/d)
                                for b in range(1, (d-1)//2+1))))


if __name__ == "__main__":
    print("period, wall mean, limit, finite plus, finite minus")
    for d in [6, 9, 16]:
        target = height(d)
        vals = estimate(d, 1052)
        print(d, *(f"{v:.6f}" for v in (2/d, target, *vals)))
        if not all(abs(v-target) < 0.002 for v in vals):
            raise ArithmeticError("finite diagnostic outside tolerance")
