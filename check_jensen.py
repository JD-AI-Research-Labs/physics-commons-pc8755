"""Small independent checks of signs and spectral support with NumPy."""

from itertools import product

import numpy as np


def mm(first, *rest):
    result = first
    for value in rest:
        if result.ndim == 1:
            result = np.einsum("i,ij->j", result, value)
        elif value.ndim == 1:
            result = np.einsum("ij,j->i", result, value)
        else:
            result = np.einsum("ij,jk->ik", result, value)
    if not np.all(np.isfinite(result)):
        raise ArithmeticError("nonfinite multiplication")
    return result


def end(path):
    n = len(path)
    matrix = []
    eye = np.eye(2*n)
    for i, inc in enumerate(path):
        if inc == 1:
            matrix.extend(eye[2*i:2*i+2])
        elif not inc:
            matrix.append(eye[2*i] + eye[2*i+1])
    return np.array(matrix).T


def run(n):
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
    B = mm(U, np.diag(np.sqrt(8-vals**2)), U.T)
    R = np.linalg.inv(D)
    L = mm(V.T, R)[:n]
    ell = mm(V.T, R)[n]
    G = np.eye(w, k=1) - np.eye(w, k=-1)
    G[0, 0] = G[-1, -1] = -1
    taper = np.diag(np.sin(np.pi*x/w))
    spectral = mm(V.T, B, taper, G, V)
    if np.max(np.triu(abs(spectral),2)+np.tril(abs(spectral),-2)) > 1e-10:
        raise ArithmeticError("test bandwidth")

    def get_z(path):
        E = end(path)
        X = np.linalg.inv(mm(L,E))
        return mm(ell,E) @ X[:, -1]

    words = increases = 0
    for path in product((-1, 0, 1), repeat=n):
        if sum(path):
            continue
        words += 1
        E = end(path)
        W = mm(E,np.linalg.inv(mm(L,E)))
        u = W[:, -1]
        v = mm(ell, np.eye(w) - mm(W,L))
        current = ell @ u
        lo = mm(V.T, R, u)
        hi = mm(v,D,V)
        if max(np.max(abs(lo[:n] - np.eye(n)[-1])),
               np.max(abs(hi[n:] - np.eye(n)[0]))) > 1e-10:
            raise ArithmeticError("frequency support")
        for i, kind in enumerate(path):
            a, b = u[2*i:2*i+2]
            r, s = v[2*i:2*i+2]
            if kind == 0 and not (r*a > 0 and s*b < 0):
                raise ArithmeticError("single")
            if i+1 == n:
                continue
            A, F = u[2*i+2:2*i+4]
            R0, S0 = v[2*i+2:2*i+4]
            if kind <= 0 <= path[i+1]:
                if not (s*A > 0 and 2*c*s*A+r*A-s*F >= (2*c-2-1e-9)*s*A):
                    raise ArithmeticError("right into left")
                raised = list(path)
                raised[i] += 1
                raised[i+1] -= 1
                if get_z(raised) <= current:
                    raise ArithmeticError("sign of increase")
                increases += 1
            if kind >= 0 >= path[i+1]:
                if not (-R0*b > 0 and -2*c*R0*b+R0*a-S0*b >= -(2*c-2-1e-9)*R0*b):
                    raise ArithmeticError("left into right")
    return words, increases


if __name__ == "__main__":
    print(np.sum([run(n) for n in range(2, 8)], axis=0))
