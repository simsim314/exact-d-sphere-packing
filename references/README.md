# Local reference library

The PDFs in `papers/` are stable local inputs. Plain-text extractions are in
`text/`; they are for search and quotation lookup, not for checking layout or
mathematical typography. Selected rendered pages are in `rendered/`.

## Core sphere-packing papers

| Local file | Version / role |
|---|---|
| [Klartag](papers/klartag_2504.05042v2.pdf) | All-dimensional \(c d^2 2^{-d}\) theorem, arXiv v2 |
| [Abuya--Gargava--Zhao](papers/abuya_gargava_zhao_2606.05105v2.pdf) | Cyclotomic \(\log\log N\) improvement on an infinite sequence, arXiv v2 |
| [Venkatesh](papers/venkatesh_note_sphere_packings.pdf) | Cyclotomic symmetry construction |
| [Gargava](papers/gargava_2107.04844v3.pdf) | Algebraic lattice ensembles through division algebras |
| [de Boer--Page--Toma--Wesołowski](papers/deboer_page_toma_wesolowski_2511.13659v1.pdf) | Module-lattice mean-value input cited by AGZ |

## Cyclotomic arithmetic

| Local file | Role |
|---|---|
| [Apostol](papers/apostol_resultants_1970.pdf) | Exact resultant of two cyclotomic polynomials |
| [Dresden et al.](papers/dresden_1611.06783v1.pdf) | Short modern proof and values at roots of unity |
| [Falcone](papers/falcone_0708.1423v1.pdf) | Cyclotomic polynomial identities |
| [Hertling](papers/hertling_1801.07924v1.pdf) | Integral lattices with finite cyclic monodromy |
| [Ueki--Yoshizaki](papers/ueki_yoshizaki_2210.06182v9.pdf) | Background source mentioned in the initial brief; relevance remains to be audited |

## Code-lattice averaging

| Local file | Role |
|---|---|
| [Loeliger](papers/loeliger_averaging_1997.pdf) | Balanced-code averaging and the Construction-A proof of Minkowski--Hlawka |
| [Gaborit--Zemor](papers/gaborit_zemor_math0605098.pdf) | Automorphism-preserving Construction A with separate estimates for exceptional short-orbit codewords |
| [Moustrou](papers/moustrou_1603.00743v2.pdf) | Finite cyclotomic Construction-A families; Lemma 4 is the finite counting analogue of the cyclotomic Siegel mean formula |
| [Campello](papers/campello_1702.00608.pdf) | Generalized reductions, balanced ensembles, and number-field Construction A in arbitrary module rank |

Extracted text is stored under `text/`. The first pages of the Moustrou and
Gaborit--Zemor PDFs were rendered and visually checked under `rendered/`.

## Source archives

`source/2606.05105v2/` contains AGZ's TeX source and its 57-page ancillary
conversation log. This is retained because it records the development and
failure of several precursor ideas.

## Original handoff

`exact_d_sphere_packing_research.md` is the initial research brief, with only
repository-local paper links added. Its weighted-cut model is inspirational
rather than established: capacities, costs, and the support-stratum mean
formula still require derivation.
