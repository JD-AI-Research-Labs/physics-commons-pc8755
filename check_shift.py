"""Finite checks for the one-step displacement in displaced.md, Python 3.11."""
from itertools import product

axes = ((1, 0), (0, 1), (-1, 0), (0, -1))
zero = (0, 0)


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def crossing():
    # For each of the two changes of parity, look for a two-step
    # replacement of either orientation of a diagonal.
    count = 0
    for e, diagonal in product(axes, product((-1, 1), repeat=2)):
        corners = {zero, diagonal}
        middle = {(diagonal[0], 0), (0, diagonal[1])}
        for change in (add, sub):
            assert len({change(v, e) for v in corners} & middle) == 1
            count += 1
    return count


def unmatched():
    # v and v-e are interior in G. The two crosses and the options
    # for the opposite corners determine all relevant original sites.
    count = 0
    for e in axes:
        A = {zero, *axes}
        K = A | {sub(v, e) for v in A}
        corners = set(product((-1, 1), repeat=2))
        options = sorted((corners | {sub(w, e) for w in corners}) - K)
        for mask in product((False, True), repeat=len(options)):
            G = K | {w for w, flag in zip(options, mask) if flag}
            other = {add(v, e) for v in G}
            for w in corners:
                if (w in G) == (w in other):
                    continue
                middle = {(w[0], 0), (0, w[1])}
                assert middle <= (G & other)
                first = w in G
                u = add(w, e) if first else sub(w, e)
                assert u in middle
                # Normalize the common height at u to 0. For a free
                # component, the two alternatives at v are +1 and -1.
                # An opposite value outside [-3,3] cannot be within
                # two of either of these alternatives.
                for k in (1, 3):
                    remote = -k if first else k
                    value_if_positive = 1 if first else -1
                    pos = (remote - value_if_positive)**2
                    neg = (remote + value_if_positive)**2
                    # A forbidden configuration contributes zero.
                    # Otherwise smaller squared distance has larger
                    # or equal weight for every c >= 1.
                    assert neg <= pos and neg <= 4
                    count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print("ordinary detours", crossing())
    print("unmatched diagonal comparisons", unmatched())
