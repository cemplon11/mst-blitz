# Minimum Spanning Tree Blitz

Fast Kruskal solver in pure Python 3.13 stdlib. Reads the sole
`/input/<id>.in`, writes the MST total weight (or -1) to
`/output/<id>.out`.

Weights are sorted as `(length, bytes)` — valid because the input has no
leading zeros — so only accepted tree edges are converted to int for the
exact big-integer total. Union-find uses union by size with inline path
halving, and the scan stops as soon as the tree is complete.
