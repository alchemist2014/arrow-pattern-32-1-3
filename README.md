# Enumeration of permutations avoiding the arrow pattern (32;1→3)

Paper: https://alchemist2014.github.io/papers/enumeration-of-permutations-avoiding-the-arrow-pattern-32-13/ (DOI: https://doi.org/10.5281/zenodo.24652082)

> **Prior work (added Nov 30, 2026).** The enumeration is not new. The Omega Institute's trureturing project established the same cubic for the generating function earlier ([problem page](https://the-omega-institute.github.io/trureturing-mdbook/Problems/zhou-yu-arrow-32-13-enumeration.html), last changed Sep 29, 2026). This repository is an independent derivation by a different decomposition.

R. D. P. Zhou and X. Yu, *Arrow-Wilf equivalences and enumerative results for short arrow patterns*,
[arXiv:2609.29392](https://arxiv.org/abs/2609.29392), enumerate every arrow pattern (ν; b→c) with |ν| ≤ 2
on three letters except one: "this leaves only (32;1→3) unresolved ... which we pose as an open problem".

## Result

Let a_n = |S_n(32;1→3)|, A(z) = Σ a_n z^n, C(x) the Catalan generating function and
H(x) = 1 + x + x² C(x). Then

    A(z) = H(z A(z)),        a_n = [x^n] H(x)^(n+1) / (n+1),

and (2A − 2 − 3zA)² = z²A²(1 − 4zA). Values for n = 1, 2, ...:
1, 2, 5, 15, 51, 190, 757, 3171, 13798, 61833, 283603, 1325280, 6288283, 30217603, ...

Paper with the full proof: `arrow-32-1-3.pdf`. Idea: the first block of an avoider (from its first entry M
to the next left-to-right maximum) is an interval ending in M−1 whose interior avoids the vincular pattern
13-2 (Catalan), the rest is an avoider whose first entry exceeds M, and the kernel method finishes.

## Verification status

- **Not formalized in Lean yet.** A formalization is planned as a later version.
- `check/enum.cpp`: exhaustive count over all permutations (`g++ -O2 -o enum check/enum.cpp; ./enum n first`
  counts avoiders of [n] starting with `first`; sum over `first`). Run for n ≤ 13 (6.2·10⁹ permutations at n = 13).
- `check/formula.py`: the formula against those counts (n ≤ 13), the recurrence used in the proof (n ≤ 15),
  the cubic equation, and brute-force checks of the structural lemmas (n ≤ 8).

## Credit and provenance

Problem: Zhou and Yu (2026), building on Archer and Laudone (arXiv:2603.04218).
Research direction: GitHub user alchemist2014 (Jamar Johnson). The proof was produced by the AI model
Kimi K3.1 Pro (Moonshot AI) from the text of the paper, without access to computed values; it was checked step
by step, compared with independently computed exhaustive counts, and written up by the AI system
Claude Mythos 5.2 (Anthropic, `claude-mythos-5-2`) running in Claude Code.
Companion result (Lean-checked): https://github.com/alchemist2014/arrow-wilf-equivalence

License: Apache-2.0.

---
Research directed by Jamar Johnson, independent researcher. ORCID: https://orcid.org/0009-0006-2122-6991 · Research website: https://alchemist2014.github.io/ · Google Scholar: https://scholar.google.com/citations?user=DAL8p6wAAAAJ
