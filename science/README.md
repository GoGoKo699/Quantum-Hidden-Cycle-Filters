# Scientific account

The successor of a cycle with hidden labels is a simple structured oracle with a fixed spectrum. Its structure lets a circuit skip steps in a diffusive walk. The structure alone does not erase a sufficiently large directed displacement.

1. [Model and statements](model.md) defines query access, norm-one block encoding, and the two principal theorems.
2. [Laurent converse](laurent-converse.md) reduces an arbitrary coherent circuit to a polynomial approximation while keeping every instance a single cycle.
3. [Circuit implementation](implementation.md) gives an explicit coefficient register, gate and oracle accounting for the walk, and the inherited generalized signal-processing route for other functions.
4. [Drift and precision](biased-walk.md) proves a matching lower bound with a Fejér witness and records the fixed-size limits.
5. [One-query separation](query-separation.md) characterizes exactly what a single three-way query can do and gives a degree-one filter that requires two queries.

The [related-work comparison](../references/RELATED_WORK.md) identifies the inherited constructions and where the new converse applies. The [verifier](../verification/README.md) reproduces finite checks of the sign and Fourier arguments.
