# Article

The main research article is available in two forms:

- main.tex — editable LaTeX source;
- main.pdf — compiled 19-page paper.
- plain_language_summary.md — nontechnical explanation of the result,
  its connection to Klartag and AGZ, and the origin of the exponent.

The theorem proved in the draft is
\[
\Delta_d^L\gg
d^2(\log\log d)^{\log(5/4)/(128\log 10)}2^{-d}
\]
for every sufficiently large integer \(d\).

Build from this directory with:

    pdflatex -interaction=nonstopmode -halt-on-error main.tex
    pdflatex -interaction=nonstopmode -halt-on-error main.tex

The extracted text main.txt supports local search. The PNGs under rendered/
are the page-by-page visual verification artifacts. This is a new internally
audited research draft and has not yet undergone external peer review.
