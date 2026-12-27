"""Numerical check of (Pin7) against the original finite strip (Mix4)."""

from functools import lru_cache

import numpy as np


def wall(word, length, start):
    h = [word[(j+start) % len(word)] for j in range(length+1)]
    if h[0] is None:
        h[0] = h[-1] = 0
    cols, delta, prev = [], np.zeros(length), 0
    for j in range(1, length+1):
        if h[j] is None:
            continue
        count = (j-prev + h[j]-h[prev]) // 2
        if j-prev == 2:
            delta[prev:j] = [-.5, .5]
            h[prev+1] = (h[prev]+h[j])/2
        if count == j-prev:
            cols.extend((i,) for i in range(prev,j))
        elif count:
            cols.append((prev,prev+1))
        prev = j
    E = np.zeros((length, length//2))
    for k, entries in enumerate(cols):
        E[list(entries),k] = 1
    return h, delta, E


def phase(word):
    p = len(word)
    values = []
    for start, base in enumerate(word):
        if base is None:
            continue
        _, _, E = wall(word,p,start)
        j = np.arange(1,p+1)
        beta = np.linspace(0,2*np.pi,129)
        angles = ((2*np.pi*np.arange(-p//4,p//4)+beta[:,None])/p)[:,:,None]
        z = np.arctanh(np.sin(angles)/np.sqrt(2))/2
        L = np.exp(-1j*angles*(j-.5)) * (
            np.cosh(z)-1j*(-1)**(start+j)*np.sinh(z))
        g = np.linalg.det(np.einsum("ijk,kl->ijl",L,E))
        turns = np.unwrap(np.angle(g))
        values.append(base+p/2+(turns[-1]-turns[0])/np.pi)
    if np.ptp(values) > 1e-10:
        raise ArithmeticError("seam dependence")
    return values[0]


@lru_cache(maxsize=2)
def strip_matrices(w):
    x = np.arange(w)+.5
    S = np.eye(w)[np.arange(w)^1]
    T = np.eye(w)[np.clip(((np.arange(w)+1)^1)-1,0,w-1)]
    T[-1,-1] = -1
    lam, V = np.linalg.eigh(S+T)
    y, U = np.linalg.eigh(S-T)
    D = np.einsum("ij,kj->ik",U*np.exp(.5*np.arctanh(y/np.sqrt(8))),U)
    Dinv = np.linalg.inv(D)
    L = np.einsum("ji,jk->ik",V[:,lam>0],Dinv)
    K0 = np.einsum("ij,jk->ik",D*(x-x[:,None]),Dinv)
    return L,K0


def strip(word,w):
    h, delta, E = wall(word,w,0)
    L,K0 = strip_matrices(w)
    K = np.diag(delta)+K0
    B = np.einsum("ij,jk->ik",L,E)
    Q = np.einsum("ij,jk->ik",E,np.linalg.solve(B,L))
    scores = np.array(h[1:])-2*np.einsum("ij,ji->i",Q,K)
    return np.mean(scores[w//4:3*w//4])


if __name__ == "__main__":
    for word in [(0,1,0,1),(0,None,0,1),(None,1,None,1),
                 (0,1,2,None,0,-1,None,-1),
                 (None,1,0,-1,None,1,2,1),
                 (0,1,2,3,4,3,2,1),
                 (0,-1,-2,None,-2,-1,None,-1)]:
        target = phase(word)
        finite = [strip(word,w) for w in (128,512)]
        print(f"{target: .9f}",*(f"{v: .9f}" for v in finite),word)
        if not np.all(np.isfinite(finite)) or abs(finite[-1]-target) > .01:
            raise ArithmeticError("numerical discrepancy")
