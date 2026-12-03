# From Childs's lecture notes to hidden-cycle filters

The educational anchor is Andrew M. Childs, *Lecture Notes on Quantum Algorithms*, 17 April 2025, University of Maryland. The chapters below supply the Fourier, query-complexity, and block-encoding tools used in the [milestone map](milestones.md). [Author's notes](https://www.cs.umd.edu/~amchilds/qa/) · [Dated PDF](https://www.cs.umd.edu/~amchilds/qa/qa.pdf)

| Anchor section | Idea to take from it | Where the project uses it |
| --- | --- | --- |
| §§1.1–1.2, Quantum data and circuits | Basis labels can be in superposition. Circuit composition acts linearly on amplitudes. | A successor query is a coherent permutation. Ancillas and fixed inter-query gates are allowed. [Model](../science/model.md) |
| §§4.1, 4.4, Fourier transforms on finite abelian groups | Character orthogonality diagonalizes a cyclic translation. | Fourier states describe the spectrum even when the order of the labels is hidden from the circuit. A negative seam shifts the Fourier grid by half a spacing. [Laurent converse](../science/laurent-converse.md) |
| §§21.2–21.5, Queries, polynomials, symmetrization, and parity | Each query adds at most one degree to an amplitude in the input bits. Averaging uses symmetry to expose which coefficients can remain. | Edge signs act as oracle variables. Averaging signed amplitudes under an odd-product promise gives a banded matrix, and a second average gives a bounded Laurent polynomial. [Laurent converse](../science/laurent-converse.md) |
| §§29.1–29.3, Block encodings, signal processing, and qubitization | A designated block of a larger unitary represents a linear operator. An eigenvalue-wise transformation can act coherently on superpositions. | The filter is required in the norm-one block on the original cycle space. Laurent synthesis uses a non-Hermitian unitary signal on the circle. [Model](../science/model.md) · [Implementation](../science/implementation.md) |

## From Boolean polynomials to Laurent polynomials

Childs's query argument first expresses the amplitudes as low-degree polynomials in hidden variables. Here those variables are signs on edges of a two-sheeted cycle. Their product is fixed at $`-1`$, so going once around the base reaches the other sheet and all labels lie on one orbit. The lower bound follows the amplitudes of the designated block before any measurement. Taking outcome probabilities would introduce a second polynomial factor. [Laurent converse](../science/laurent-converse.md)

After undoing a diagonal sign gauge, a matrix entry carries the parity of the edges along an arc. An average over signs eliminates it unless the amplitude polynomial can supply this parity or its complement. This gives a banded matrix. Averaging over powers of the fixed twisted shift makes the band coefficients constant in shift coordinates. The resulting scalar polynomial is Laurent because the surviving shifts may point forward or backward. The two kinds of degree describe different objects. The sign degree tracks the amount of oracle dependence in one amplitude. The Laurent degree tracks the furthest surviving shift. [Laurent converse](../science/laurent-converse.md)

## From Fourier spectra to coherent filters

For a unitary shift $`S`$, diagonalization allows a scalar function $`f`$ on the unit circle to define the operator $`f(S)`$. In a hidden-label circuit the diagonalization serves as a proof tool. The implementation uses only the available controlled successor and predecessor actions. Orthogonal spectral components let a scalar error bound for a candidate response $`P`$ control the operator error.

```math
\lVert P(S)-f(S)\rVert =\max_{z\in\mathrm{spec}(S)}|P(z)-f(z)|.
```

The designated circuit block $`B`$ has a physical output on the original system register. For a normalized input $`|\psi\rangle`$, the probability of observing the designated output flag is $`\lVert B|\psi\rangle\rVert ^2`$. [Model](../science/model.md) · [Implementation](../science/implementation.md)

Childs's discussion of signal processing provides the block-encoding perspective. The upper bound on the unit circle uses the generalized Laurent signal-processing result cited in the scientific account. For the biased walk, a direct circuit instead prepares square roots of positive binomial weights, applies a controlled displacement, and reverses the preparation. The walk proof also uses a Fejér trigonometric kernel and a binomial tail estimate. [Implementation](../science/implementation.md) · [Biased walk](../science/biased-walk.md) · [Related work](../references/RELATED_WORK.md)
