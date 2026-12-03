# Circuit costs and finite cycles

## Compile the walk

Use the [positive Laurent expansion](biased-walk.md#positive-laurent-expansion-and-its-circuit) of the walk. The probability state has one label for each retained displacement and an omitted-mass label. A flag orthogonal to the output block absorbs that omitted branch. To compile the preparation, compute each subtree’s probability as the sum of its leaf weights. At every node with nonzero weight, rotate the next label qubit using the left and right subtree weight ratios. This specifies all angles from known probabilities. Gates conditioned on zero-weight prefixes are immaterial.

The index, flag and round comparisons require $`O(\log(R+2))`$ qubits for radius $`R`$. Reversible comparison with each known slot permits one multiplexed query per round. Without the three-way primitive, issue one controlled successor and one controlled predecessor per round with disjoint controls, for at most $`2R`$ calls. With elementary reversible comparisons and a straightforward tree of prefix-controlled rotations, the additional ideal gate count is $`O((R+1)\log(R+2))`$ before finite-precision synthesis. The permutation register uses $`\lceil\log_2N\rceil`$ qubits in a binary encoding. The physical cost of the supplied calls depends on the application.

Computing or storing the known binomial weights is separate from queries. With a numerical preparation approximating the desired unitary by at most $`\eta`$ in operator norm, preparation and unpreparation contribute at most $`2\eta`$ to block error. Replacing $`p`$ by $`\widehat p`$ contributes at most $`2t|p-\widehat p|`$. This follows by telescoping the products of contractions. Reserve a portion of the error budget for these costs. The case $`t=0`$ returns identity. At $`p=0,1`$ the law contains one endpoint.

The general-filter upper bound uses [two-way Laurent synthesis](query-separation.md#two-way-laurent-synthesis). That circuit has one logical signal qubit and at most twice the Laurent approximation degree in separately controlled forward or inverse calls. Finding the approximant, finding the phases, and synthesizing rotations are classical or gate costs beyond this query guarantee.

## Fold displacement on short cycles

At a given size $`N`$, combine weights in the same residue class using $`S^N=I`$. Represent each class by the signed exponent with the smallest absolute value, breaking the even-size tie consistently. The same circuit implements the exact walk in at most $`\lfloor N/2\rfloor`$ multiplexed queries, or in fewer with a tail cutoff applied to this folded distribution.

For a large cycle, the integer $`m`$ closest to the unwrapped mean can be factored out algebraically as $`S^m`$. Computing $`m`$ is classical. Its action on hidden labels still requires oracle access. If an application additionally supplies the power $`S^m`$ as a primitive, the remaining coefficient distribution can be truncated within $`O(\sqrt{t\log(1/\varepsilon)})`$ of its mean after paying for that extra primitive.

## Late-time behavior at fixed size

Suppose $`p\in[1/4,3/4]`$, $`0\lt\varepsilon\le1/10`$ and $`t\ge N^2\log(10/\varepsilon)`$. For a cycle root $`z=e^{i\theta}`$ away from $`z=1,-1`$, the squared one-step eigenvalue modulus is

```math
|pz+(1-p)z^{-1}|^2=1-4p(1-p)\sin^2\theta .
```

Every such root has $`|\sin\theta|\ge\sin(\pi/N)\ge2/N`$. Hence its modulus after $`t`$ steps is at most $`\exp(-3t/(2N^2))\le\varepsilon`$. On an **odd cycle** only the eigenvalue at $`1`$ survives. The associated uniform projector is known in the vertex basis. It can be block encoded at zero query cost by averaging identity with the known reflection about the uniform vector.

For $`N=2L`$ with **odd $`L\ge3`$**, even at these long times the hidden alternating mode forces $`\Theta(N)`$ queries. In fact $`-1`$ is a root of $`z^L=-1`$. The target has magnitude one there and magnitude at most $`\varepsilon`$ at its adjacent grid root. Any successful circuit with $`q\lt L/2`$ gives a Laurent approximant by the [finite-grid converse](laurent-converse.md), of modulus at most one at all the grid roots. Its value changes by at least $`1-3\varepsilon`$ between those adjacent roots. For a trigonometric polynomial of degree $`q`$ and circle maximum $`M`$, [Bernstein’s inequality](https://doi.org/10.1017/S0013091500019829) bounds the maximum derivative in angle by $`qM`$. Every angle lies within $`\pi/L`$ of a sampled root, so $`M\le1+(\pi q/L)M`$. If $`q\lt L/(2\pi)`$ then $`M\le2`$, and the adjacent difference is at most $`4\pi q/L`$. This forces $`q\ge(1-3\varepsilon)L/(4\pi)`$. The folded construction supplies the matching upper order. This lower-bound argument uses odd $`L`$ to retain $`-1`$ on the twisted grid.
