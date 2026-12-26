# Comparison on an even subdomain

Use the face-domain convention of [Averous et al., §1.2](https://arxiv.org/pdf/2610.07454). An edge-neighbour of a face shares a side with it. An elementary square below consists of the four face centres about a lattice vertex. Only complete squares carry an interaction. The weight is $c\ge1$ when both diagonals have constant height and $1$ otherwise, on configurations with increments $\pm1$. Fix the checkerboard parity prescribed by the heights. A global reversal of sign preserves the law.

## 1. Deleting a boundary layer

Let $G$ have connected face set and connected complement, with deterministic boundary values $|\zeta|\le K$. Delete all **odd boundary faces**, those of odd height with at least one edge-neighbour outside $G$. Choose a component $H$ of the remaining faces. Then $H$ is simply connected in the same sense and has only even boundary faces. Indeed each deleted face touches the old exterior, and each other component has a route to a deleted face in the original connected set unless there were no deletions and no other components. Each face on $\partial H$ either was an even boundary face or is adjacent to a deleted odd face. In particular,
$$
|h|\le K+1\qquad\text{on }\partial H
$$
deterministically.

For a Carathéodory approximation $G_\delta\to D$ rooted at an interior point, take the component $H_\delta$ containing the root, using a nearest face if needed. Then $H_\delta\to D$ in the same sense. Every compact subset of $D$ lies with the root in the interior of a connected compact neighbourhood at positive distance from the complement of $D$. This neighbourhood with a further fixed positive buffer lies in $G_\delta$ for small mesh. Its interior connections therefore survive a one-face deletion. Conversely $H_\delta\subset G_\delta$, so no subsequence can have a larger kernel. This is precisely kernel convergence, equivalently convergence of the normalized Riemann maps. Only comparisons on interior compacts will be needed.

## 2. Stochastic order with the cut interactions

For any even $B\ge K+1$, let $h^{\pm}$ have constant boundary data $\pm B$ on $H$. Then in coordinatewise stochastic order,
$$
h^-\ \preceq\ h|_H\ \preceq\ h^+ . \tag{E1}
$$
This takes account of the change in interactions at the new wall. In particular it uses no assumption that the unrestricted conditional law after the cut has unit boundary weights.

Here is a slightly more general upper comparison. Delete any subset of the original boundary faces and take a component $H$. Suppose upper data $b$ on $\partial H$ are admissible, of the original parity, and satisfy both of the following bounds.

* Each retained original boundary face $v$ has $b(v)\ge\zeta(v)$.
* For every deleted neighbour $w$ of a retained face $v$, one has $b(v)\ge\zeta(w)+1$.

Condition the original sample on all faces outside $H$ and on its boundary in $H$. The induced data are at most $b$. Write $f$ for any allowed lower sample in $H$ under this conditioning and $g$ for a sample at data $b$ with the ordinary complete-square interactions of $H$. The pair $f\wedge g,f\vee g$ preserves both boundaries in this order and remains admissible by parity and the Lipschitz constraint. On common squares its product of weights is at least the old product. Indeed strict crossings cannot be adjacent by parity and the unit steps. If both strict signs occur in a square they occur at opposite corners, the other two values agree in both samples and equal a common level $m$. The two crossed corners have values $m-1,m+1$ in opposite orders, so taking minimum and maximum gives weights $c,c$ in place of $1,1$.

A cut square entirely in $G$ with at most two retained faces has only conditioned values among those faces. If two retained faces are adjacent, each touches a missing face. If they are opposite, each touches two. With three retained faces, write $w$ for the omitted corner, $u,v$ for its neighbours in the square, and $z$ for the opposite corner. The two neighbours are conditioned, and $w$ is a deleted face. If $f(z)>g(z)$ then necessarily
$$
f(u)=g(u)=f(v)=g(v)=m,\qquad
f(z)=m+1,\qquad g(z)=m-1 .
$$
But $f(w)=\zeta(w)\le m-1$, hence $f(w)=m-1$. Replacing $f(z)$ by the minimum increases the cut weight from $1$ to $c$ or leaves it equal when $c=1$. If there is no such crossing the cut weight is unchanged. Squares wholly outside $H$ play no role.

These inequalities are Holley's finite-lattice comparison criterion. One may use the finite product of the possible height ranges at each face, extending each weight by zero off its support. Thus the original conditional law is stochastically dominated by the law at $b$, and averaging preserves the order. The constant $B$ meets both bounds for the even cut. Applying the upper comparison to $-h$ proves the lower half of (E1).

## 3. Limit on interior tests

For $\Delta\in I_{\rm CI}$, [Theorem 1.4](https://arxiv.org/pdf/2610.07454) with no marked points applies to the two even comparisons. Consequently along any subsequence with a joint limit $X$ on a finite family of compactly supported finite-energy test measures, the joint laws on the **nonnegative** tests in the family are ordered as
$$
\sigma\Gamma^D-B\ \preceq\ X\ \preceq\ \sigma\Gamma^D+B . \tag{E2}
$$
Here a constant means its integral against the test. The assertion follows by weak closure of the finite-dimensional stochastic order. In these two comparisons the reference laws are translates of the same GFF law. No particular joint coupling of all three fields is required.
