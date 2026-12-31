# A deletion proof of Škorić’s binomial conjecture and the Sudheesh–Nair variance identity

**Authors:** Haobo Ma, Wenlin Zhang

Uniform deletion proves Škorić’s Conjecture 1 [2, §6.2, p. 966, (35)] on decreasing normalized binomial means by recovering, for caps below the row length, an equivalent form of the conditional variance identity of Sudheesh and Nair (2010, [3, p. 83, Example 1]). The comparison also follows from Zhu, Li and Hayashi (2022, [4, p. 10, Lemma 3.5]). For general weights the deletion argument gives a covariance formula with an equality criterion and extends to normalized factorial moments. We recover Škorić’s even endpoint, evaluate the odd endpoint and prove that both minima are unique.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25832182](https://doi.org/10.5281/zenodo.25832182)
- Concept DOI: [https://doi.org/10.5281/zenodo.25832181](https://doi.org/10.5281/zenodo.25832181)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [skoric-truncated-binomial-mean](https://mathesis-omega-research.apps.chrono-ai.fun/papers/skoric-truncated-binomial-mean?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A deletion proof of Škorić’s binomial conjecture and the Sudheesh–Nair variance identity. Mathesis, version 3. https://doi.org/10.5281/zenodo.25832182

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/275baca4d992d4c9346f9ae8e0889b058427171c/D5/S3/Entropy/PoissonBinomial/SkoricTruncatedBinomialMean.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/275baca4d992d4c9346f9ae8e0889b058427171c/D5/S3/Entropy/PoissonBinomial/SkoricTruncatedBinomialMean.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/275baca4d992d4c9346f9ae8e0889b058427171c/D5/S3/Entropy/PoissonBinomial/SkoricTruncatedBinomialMean.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
