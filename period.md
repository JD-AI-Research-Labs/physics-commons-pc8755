# Periodic interpolation and sign variation

We prove [(D2)](diagonal.md). Fix either end profile. Write $d=p/2$ and on each period take the $d$ evaluations from its end matrix $E(v)$, that is, no observation on an empty pair, the sum on a singly occupied pair, and both individual values on a full pair. The counts sum to $d$ by periodicity. The profile condition gives $b_{1-j}=b_j$, so observation commutes with reflection $i\mapsto1-i$ in site coordinates, with the corresponding reversal of observation labels. The reflection exchanges pairs $j\leftrightarrow1-j$ with no fixed pair modulo the even integer $d$.

## 1. Frequency blocks

For a sequence on the integer line use the same pairs for $S,T$ as in [the transfer](diagonal.md), continued periodically without endpoints. On a $p$-periodic block with multiplier $e^{ipq}$, that is, $f(j+p)=e^{ipq}f(j)$, these swaps are Hermitian involutions. The definitions and algebra of $C,J,D$ and (D1) hold there as well. Write
$$
      v_\omega(j)=\exp(i(j-\tfrac12)\omega),\qquad
      u_\omega=D^{-1}v_\omega
$$
for $\omega=q+2\pi l/p$, $l$ an integer modulo $p$. The $v_\omega$ diagonalize $C$. Also $u_\omega$ is an eigenfunction of the **transposed** transfer on the line, $BA$, with eigenvalue $\exp(2\operatorname{arsinh}(\cos\omega))$. All formulas vary continuously with $q$.

Take $0<q<\pi/p$. There are $d$ frequencies in $(-\pi/2,\pi/2)$ modulo $2\pi$, called leading, and $d$ others. Consider their $d$-component observation vectors on the sites $1,\ldots,p$. We claim that the leading evaluation vectors form a basis, also at both endpoints by continuity, keeping the same list from the open interval.

To see why this gives the needed blocks on the finite chain, extend its vectors by reflection with signs $e$ and $-e$ at the two ends. These extensions are antiperiodic under a shift of $2W$ and intertwine both swaps, hence also $D^{-1}$. On passing to complex exponentials the frequencies are the odd multiples of $\pi/(2W)$ modulo $2\pi$. Group them by their multiplier under $p$-translation. The groups pair under $\omega\mapsto-\omega$ with no self-pair, since $p$ divides $W$. Representatives have $0<q<\pi/p$. Each group on the observation coordinates has dimension $d$ by choosing the values on one period of observations and extending by its multiplier. The observation rule is periodic and reflection invariant also at the right end. Taking the reflection sector of sign $e$ identifies each pair of groups with the single representative. Indeed the partner coordinates are then prescribed by reflection, and right reflection follows from antiperiodicity. Distinct groups are linearly independent on the observation coordinates by the different translation eigenvalues.

Accordingly the relations expressing trailing rows of $V^tD^{-1}E_P$ in terms of leading rows are precisely these finite-block interpolation problems. In the $q$ block the finite cosine row corresponds to $u_\omega$ for the representative frequency $\omega=\theta_k$ or $-\theta_k$ in that group, up to the common factor $\sqrt{2/W}/2$. For the sine row the common factor is $\sqrt{2/W}/(2i)$ with an extra minus for the negative frequency. Use representatives in $(-\pi,\pi)$ to make these conventions exact. Thus bounded inverse matrices in the fixed-size problems give a uniform norm bound for $Z$.

## 2. A variation argument for the basis claim

We use a simple real-line test. For a finite real word $f$ write $V_+(f)$ for the largest possible number of sign changes, with zero entries assigned either sign, and $V_-(f)$ for the count after suppressing zeros. On an interval of $L$ consecutive integers,
$$
                   V_+(f)=L-1-V_-(((-1)^j f(j))_j).
$$
Indeed alternating the entire sign convention interchanges changes and agreements. After that conjugation each of $A^{-1},B^{-1}$ on the line acts in disjoint pairs by the matrix with diagonal $c$ and off-diagonal one. Such a step cannot increase $V_-$ on a union of complete pairs. To check this, at two opposite nonzero signs the two outputs cannot have both signs in the reverse order, since $c>1$. In all cases the compressed list of output signs within a pair (zeros and consecutive repetitions removed) is a subsequence of the compressed input list there. For an arbitrary interval use one extra site at either end for incomplete pairs.

In particular, suppose a real sequence $f$ has all the prescribed observations zero in every period. Then for each fixed $r$ the maximum sign variation of $(BA)^{-r} f$ on long intervals, divided by their length, has lower limit at least $d/p=1/2$. Indeed, at time zero every full pair supplies two zero sites. Each singly occupied pair supplies an internal sign change or two zero sites. In counting maximum variation one can charge one change per zero site in addition to the forced changes between adjacent nonzero sites, up to loss of one at the ends. For each run of zeros, alternate signs starting from the preceding nonzero value or working backward from the following one. Even an all-zero word costs only one missing change. This gives at least $d$ charges per period, and the $2r$ pair steps cost $O(r)$ at the two ends. If a further site on a non-full pair is prescribed zero each period, there is at least one extra charge per period. On a singly occupied pair this is because both entries must now vanish.

Conversely, take $f$ to be a nonzero real linear combination of real and imaginary parts of $u_\omega$ with $|\omega|\le\pi/2$. Suppose the largest absolute frequency used is $\theta$. Then the maximum sign variation density after sufficiently many inverse steps is at most $\theta/\pi$, in the sense of a limsup over long intervals. Indeed the surviving terms with largest absolute frequency have smallest eigenvalue. After positive rescaling all the others vanish uniformly on the line as $r\to\infty$ because the sum is finite. For $\theta=0$ the leading function is constant. Otherwise the leading function is a real part of a nonzero multiple of $u_\theta$.

Here are details on the sign count for this last function. Directly from the alternating swaps,
$$
 J v_\theta(j)=-2i(-1)^j\sin\theta\,v_\theta(j).
$$
Thus $J^2 v_\theta=4\sin^2\theta\,v_\theta$ and
$$
 u_\theta(j)=
   \big(\cosh z+i(-1)^j\sinh z\big)v_\theta(j),
   \qquad z=\tfrac12\operatorname{arctanh}(\sin\theta/c).
$$
The phase correction is $(-1)^j\beta$ with
$2\beta=\arcsin(\sin\theta/c)$, because $\tan\beta=\tanh z$.
The phase therefore increases in steps $\theta\pm2\beta$, strictly between zero and $\pi$. Its total increase on an interval of length $L$ is $\theta L+O(1)$. A sufficiently small uniform perturbation still gives at most $\theta L/\pi+O(1)$ sign changes. More explicitly, signs can change from those of the pure wave only at phases within a small fixed distance of a cosine zero. Move those phases individually by at most twice that distance to realize the desired signs, even for arbitrarily assigned zeros. Choosing the distance smaller than one eighth of the minimum step keeps the phases increasing. This proves the claimed upper bound.

If the leading evaluations were dependent, take a nonzero complex linear combination with all its observations zero, hence also zero observations on all periodic copies. The same holds for a nonzero real or imaginary part. When all the frequencies satisfy $|\omega|<\pi/2$ this contradicts the preceding test with lower bound $1/2$. At $q=0$ the continuous leading list contains just one of $-\pi/2,\pi/2$, namely $-\pi/2$. Its coefficient would have to be nonzero. The real and imaginary parts of the vanishing combination are now linearly independent, since the conjugate list has the opposite critical frequency instead. Both are periodic. A nonzero real combination can therefore be chosen vanishing on an extra residue of a non-full pair, contradicting the same test with lower bound $(d+1)/p>1/2$. At $q=\pi/p$ there are no critical frequencies. This proves the basis claim and the uniform bound by compactness.

## 3. The critical pair

At $q=0$ remove the critical frequency from the leading list. In the remaining $d-1$ frequencies there is one constant and $(d-2)/2$ opposite pairs. As $D^{-1}$ commutes with reflection, their evaluations have even span of dimension $d/2$ and odd span of dimension $d/2-1$, by independence. The even span therefore fills the whole even subspace of the $d$ observations. In the quotient by these $d-1$ evaluations the two critical vectors at $+\pi/2$ and $-\pi/2$ are negatives of each other, since their sum is even. Neither class is zero.

For $a$ fixed, the trailing index $n+a$ and leading index $n+1-a$ are the only pair at those bounded offsets belonging to their frequency group. Their representative frequencies are $\pi/2+q$ and $-\pi/2+q$, with $q=(a-1/2)\pi/W$. By continuity the interpolation coefficient therefore tends to $-1$ in the exponential convention. For finite sine rows the sign reverses by §1. Distinct fixed offsets lie in different paired groups for large $W$. This is precisely (D2).
