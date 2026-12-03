# The hidden-cycle model

Two walks can have identical eigenvalues and need different resources to implement their evolution. If vertices are already labelled cyclically, Fourier diagonalization is available as a known circuit. Here the labels are arbitrary. The only description of their cyclic order is a supplied coherent successor, and each use of it is charged.

## Access and error

On $`N`$ labelled vertices, $`S`$ is a permutation matrix promised to consist of a single cycle. The algorithm knows $`N`$ and the target function. It can apply arbitrary gates independent of $`S`$, including gates on added registers. For the query count, allow the coherent three-way primitive $`\mathrm{SELECT}(I,S,S^\dagger)`$: a direction register selects identity, successor, or predecessor. Separate controlled calls to the two directions implement this primitive with at most two calls. The lower bounds hold even with the three-way primitive. Auxiliary qubits, state preparation for known coefficients, and gate synthesis are separate costs.

A circuit unitary $`U_S`$ delivers the system operator in its block with an all-zero ancillary input and output. The error convention is

```math
\left\|(\langle 0|\otimes I)U_S(|0\rangle\otimes I)-f(S)\right\|_{\mathrm{op}}\le \varepsilon.
```

The normalization is one. This is a coherent linear transformation on any supplied system input, including one joined to a reference. Measuring the ancillary register can also herald the encoded action. Its probability depends on the input and is not part of the query bound for the coherent block.

## Spectral filters

Let $`f`$ be continuous with $`|f(z)|\le 1`$ on the unit circle. Since $`S`$ is unitary, $`f(S)`$ uses its ordinary spectral calculus. Let $`D_\varepsilon(f)`$ be the smallest nonnegative integer $`D`$ for which a Laurent polynomial $`a(z)=\sum_{k=-D}^{D}a_kz^k`$ obeys $`\sup_{|z|=1}|a(z)|\le1`$ and $`\sup_{|z|=1}|f(z)-a(z)|\le\varepsilon`$. Use infinity when none exists. Let $`Q_\varepsilon(f)`$ be the least query cap that works uniformly over sizes and all one-cycle successors of each size. Circuits may depend on the size.

```math
D_\varepsilon(f)\le Q_\varepsilon(f)\le 2D_\varepsilon(f).
```

The [converse](laurent-converse.md) works on even sizes $`N=2L`$, where it constrains the approximation on the $`L`$ roots of $`z^L=-1`$. The circle version takes increasing $`L`$ at fixed query cap. The [construction](implementation.md) works at every size. At one query, the attainable dimension-uniform polynomial class is exactly the set of degree-one Laurent polynomials with $`\sum_k|a_k|\le1`$. A [degree-one example](query-separation.md) shows that two queries are sometimes necessary.

## Biased-walk specialization

For $`0\le p\le1`$, the one-step transition operator is $`P=pS+(1-p)S^\dagger`$. Its $`t`$-step coherent target is $`f(S)=P^t`$. For sufficiently large integer $`t`$ and a universal small error threshold $`0\lt\varepsilon\le\varepsilon_0`$, the dimension-uniform query count is

```math
\Theta\!\left(\min\!\left\{t,\ |2p-1|t+\sqrt{t\log(1/\varepsilon)}\right\}\right).
```

The constants are uniform in $`p`$ and $`\varepsilon`$ on this range. The upper bound holds at all sizes, and the lower bound already has instances at even sizes $`N=2L`$ with $`L\ge4t`$. The [proof](biased-walk.md) tracks the signed binomial displacement. At fixed small error, drift overtakes diffusive spread when $`|2p-1|`$ is of order $`t^{-1/2}`$. The [fixed-size analysis](implementation.md#late-time-behavior-at-fixed-size) gives zero-query approximation on late odd cycles and an order-$`N`$ obstruction on the even sizes it treats. Short cycles can fold the displacement modulo $`N`$ and may be easier. For example, the two-vertex cycle has $`S=S^\dagger`$ and $`P^t=S^t`$, and a known gate implements that power because the two-vertex promise determines the successor.

[Science index](README.md) · [Implementation](implementation.md) · [Related work](../references/RELATED_WORK.md)
