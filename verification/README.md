# Finite verification

Run from the repository root with Python 3.10 or later. The script uses the standard library.

```bash
python3 verification/verify_hidden_cycles.py
```

The verifier enumerates all 64 odd-twist signs of a two-sheet cycle of size 14. For query depths zero through three, it tests band cancellation and the Laurent reconstruction after averaging, with nontrivial known gates in between the queries. It also checks the one-query coefficient constraint, the probability truncation circuit on relabelled cycles using exact rational arithmetic, and the lower-bound Fejér pairing on seven antiperiodic grids through time 4096. A successful run ends with no failed assertions.

These checks exercise the group averaging and displacement formulas at specified finite instances. The [Laurent converse](../science/laurent-converse.md), [one-query theorem](../science/query-separation.md), and [walk proof](../science/biased-walk.md) establish the uniform claims.
