# Quantization of a possible random trace

Fix a comparison sign and an end as in [the entrance law](entrance.md).
For two independent profiles $U,V$ of this end, almost surely
$$
                   U(x)-V(x)\in 2\mathbb Z\quad\text{for a.e. }x .
                                                              \tag{Ferm13}
$$
In particular the phase $e^{i\pi U(x)}$ is deterministic as a measurable function up to null sets. The assertion also holds for the equivalent trace law with the opposite end at finite distance. A deterministic pointwise range of diameter strictly less than two a.e. would therefore force a deterministic trace. No such restriction is needed in the proof of (Ferm13).

## A four-point identity

Set $[z]_k=z^k/k$ and abbreviate $\tau=\tau_P$. For $z_1,\ldots,z_4$ in the unit disk take $t=-[z_1]-[z_3]$. Put
$$
     D_{ij}=(z_i-z_j)\tau(t+[z_i]+[z_j]).
$$
We will use
$$
                D_{12}D_{34}-D_{13}D_{24}+D_{14}D_{23}=0 .
                                                              \tag{Ferm14}
$$
This is a form of the Fay identity. For general background on the fermionic description see [Alexandrov and Zabrodin](https://arxiv.org/abs/1212.6049). Here is a direct proof adapted to our limits.

In a finite interval $[1-n,n]$, $n\ge2$, take the $2n$ by $n$ column matrix of the graph in (Ferm9), with identity in the leading block and column order given by increasing occupied vacuum sites. Its exterior vector has precisely the signed finite minors of (Ferm9) before damping. Let $S$ lower the site by one, killing the leftmost site. Write $R_j$ for the rows after left multiplication by $\exp(\sum t_k S^k)$, setting rows beyond $n$ to zero. The vacuum coordinate of the wedge is the determinant of its first $n$ rows. The shifted arguments $t+[a]+[b]$ act further by
$(I-aS)^{-1}(I-bS)^{-1}$, since exponentiating the additive action on wedges applies the one-particle exponential to each column. The updated rows are
$$
 H_j=\sum_{\ell\ge0}\sum_{h=0}^\ell a^h b^{\ell-h}R_{j+\ell}.
$$
Replace the first $n-2$ rows, in increasing order, by $H_j-(a+b)H_{j+1}+abH_{j+2}=R_j$. This preserves the determinant. Now replace the last two rows $H_{-1},H_0$ by
$$
      H_{-1}-bH_0=\sum_{\ell\ge0}a^\ell R_{-1+\ell},\qquad
      H_{-1}-aH_0=\sum_{\ell\ge0}b^\ell R_{-1+\ell}.
$$
This multiplies the determinant by $b-a$. Thus up to a common sign the six $D_{ij}$ are determinants with $n-2$ fixed rows followed by the two rows indexed by $z_i,z_j$. They obey (Ferm14) by the two-row minor identity, reducing modulo the common rows if these are independent and vanishing otherwise.

The identity passes coefficientwise to the limiting graph. Indeed at total degree $d$ only shifts of total length $d$ can occur in a single factor, hence only wedges of energy $d$ contribute to its vacuum coordinate. At bounded energy all nontrivial moves stay away from both truncation boundaries for large $n$. The corresponding minors converge by (Ferm9). Finally (Ferm12) makes the resulting formal identity analytic throughout the polydisk. On any smaller closed polydisk of radius $r<1$, the shifts have absolute power series majorants $4r^k/k$ and the profile is uniformly bounded. All sums in the exponent are absolutely majorized, as is the exponential.

## Boundary values

Define
$$
 L(a)=\pi\int_0^1 U(x)\sum_{k\ge1}a^k\sin(k\pi x)\,dx,\qquad
 d(a,b)=(a-b)(1-ab).
$$
In (Ferm14) use (Ferm12) and cancel the common exponential factors from $t$ and from single arguments. The quadratic cross term for $a,b$ is $-\sum_{k\ge1}(ab)^k/k=\log(1-ab)$. Thus the identity still holds on replacing $D_{ij}$ by
$$
 d(z_i,z_j) M_{ij},\qquad
 M_{ij}=E\exp\big(L(z_i)+L(z_j)-L(z_1)-L(z_3)\big).
                                                              \tag{Ferm15}
$$
It holds for $d$ alone as well, since $d(a,b)=a(1+b^2)-b(1+a^2)$.

Fix $0<\theta<\pi$ and let $z=(1-\epsilon)e^{i\theta}$, $w=(1-2\epsilon)e^{i\theta}$, with $\epsilon\downarrow0$. At every Lebesgue point of the profile at $\theta/\pi$,
$$
     \operatorname{Im}L(z)\longrightarrow \tfrac{\pi}{2}U(\theta/\pi),
                 \qquad L(w)-L(z)\longrightarrow0 .
$$
Both expressions on the left are bounded uniformly by a constant times $\|U\|_\infty$. Indeed let $f$ be the odd periodic extension of $U(s/\pi)$ from $(0,\pi)$, and $K_r(s)=re^{is}/(1-re^{is})$. Then
$$
   L(re^{i\theta})=\frac1{2i}\int_{-\pi}^\pi f(s)K_r(\theta+s)\,ds.
$$
The real part of $K_r$ is half the Poisson kernel minus $1/2$, giving the first assertion by oddness. The kernel difference $K_{1-2\epsilon}-K_{1-\epsilon}$ has mean zero and absolute value bounded by $C\epsilon/(\epsilon^2+\operatorname{dist}(s,2\pi\mathbb Z)^2)$ for small $\epsilon$, directly by subtraction. Subtract $f(-\theta)$ inside the integral for the difference and use the Poisson bound at the Lebesgue point. This proves the second assertion without requiring convergence of $\operatorname{Re}L(z)$.

Use a jointly measurable representative of $U$, for instance the limit of Poisson averages where it exists and zero elsewhere. By Fubini, for almost every $\theta$ the Lebesgue point assertion holds with probability one. For each such $\theta$ use
$(z_1,z_2,z_3,z_4)=(z,w,\bar z,\bar w)$. The exponentials in (Ferm15) are uniformly bounded by the two bounds just proved and conjugation. By dominated convergence all four mixed $M_{ij}$ tend to one, and $M_{12},M_{34}$ tend to the conjugate pair $E e^{\pm i\pi U(\theta/\pi)}$. Each mixed $d$ is $O(\epsilon)$, while
$$
        \epsilon^{-2}d(z,w)d(\bar z,\bar w)\longrightarrow
                                  |1-e^{2i\theta}|^2>0.
$$
Subtract the identity for $d$ alone from the one for $d M$ and divide by $\epsilon^2$. This gives $|E e^{i\pi U(\theta/\pi)}|^2=1$. The variance of the phase vanishes. Applying Fubini again proves (Ferm13).
