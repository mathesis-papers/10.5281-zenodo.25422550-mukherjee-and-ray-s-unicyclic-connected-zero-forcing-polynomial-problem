Connected zero forcing on unicyclic graphs
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0, or run pdflatex note.tex
twice with a current TeX distribution. All references are in note.tex.

Run python3 check.py with Python 3.9 or later. No dependencies are needed.
A rooted tree is a sorted tuple of its child trees. Distributing n vertices
among these tuples on a cycle and keeping the least rotation or reflection
enumerates unicyclic graphs up to isomorphism. The expected counts for
orders 3 through 10 are 1, 2, 5, 13, 33, 89, 240 and 657.

For each graph the program tests every nonempty subset for connectivity
and ordinary forcing, then compares the vector with equation (2) in both
orientations. It prints three example vectors starting at degree zero.
For each order and positive number of leaves the program checks whether
the coordinatewise minima and maxima occur among the vectors (Theorem 2).
It also tests unimodality with one leaf (Corollary 3). The general
statements are proved in the text.
