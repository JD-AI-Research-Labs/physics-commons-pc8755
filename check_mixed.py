"""Small independent sign checks for pins and free pairs with NumPy."""

from itertools import product

import numpy as np

from check_jensen import mm


def matrices(path):
    w = len(path)
    splits = [i for i in range(w - 1) if path[i:i+2] == (1, 0)]
    eye = np.eye(w)
    for free in product([False, True], repeat=len(splits)):
        starts = set(i for i, use in zip(splits, free) if use)
        yield np.array([eye[i] + (eye[i+1] if i in starts else 0)
                        for i, bit in enumerate(path) if bit]).T


def test(n):
    w = 2*n
    x = np.arange(w) + .5
    c = np.sqrt(2)
    S = np.eye(w)[np.arange(w) ^ 1]
    T = np.eye(w)[np.clip(((np.arange(w) + 1) ^ 1) - 1, 0, w-1)]
    T[-1, -1] = -1
    J = S - T
    V = np.cos(np.pi * np.outer(x, x) / w) / np.sqrt(n)
    vals, U = np.linalg.eigh(J)
    D = mm(U, np.diag(np.exp(.5*np.arctanh(vals/(2*c)))), U.T)
    A = mm(V.T, np.linalg.inv(D))
    L = A[:n]
    ell = A[n]
    G = np.eye(w, k=1) - np.eye(w, k=-1)
    G2 = np.eye(w, k=2) + np.eye(w, k=-2) - 2*np.eye(w)
    stencil = 2*c*G + (-1)**np.arange(w)[:, None]*G2
    count, minimum, largest = 0, 100, 0
    for path in product([0, 1], repeat=w):
        if sum(path) != n:
            continue
        for E in matrices(path):
            W = mm(E, np.linalg.inv(mm(L,E)))
            u = W[:, -1]
            v = mm(ell, np.eye(w) - mm(W,L))
            v[abs(v)<1e-8] = 0
            adjacent = G*np.outer(v,u)
            if np.min(adjacent) < -1e-8:
                raise ArithmeticError("directed link")
            mass = mm(v, stencil) @ u
            frac = mass/np.sum(adjacent)
            if not np.isfinite(frac) or frac <= 0:
                raise ArithmeticError("stencil")
            minimum = min(minimum, frac)
            for s in range(1, w-1, 2):
                for i, j in [(s, s+1), (s+1,s)]:
                    cols = E[i, :] > 0
                    if path[i] and np.sum(E[:, cols]) == 1:
                        largest = max(largest, abs(u[j]/u[i]))
                    if not np.any(cols):
                        largest = max(largest, abs(v[j]/v[i]))
            count += 1
    if largest >= c:
        raise ArithmeticError("two-step bound")
    return n, count, minimum, largest


if __name__ == "__main__":
    for n in range(2, 7):
        print(test(n))
