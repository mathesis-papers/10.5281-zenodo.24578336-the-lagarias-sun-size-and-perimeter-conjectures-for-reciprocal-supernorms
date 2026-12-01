# The Lagarias–Sun size and perimeter conjectures for reciprocal supernorms

**Authors:** Haobo Ma, Wenlin Zhang

We prove the Lagarias–Sun conjectures on reciprocal supernorms at fixed size and fixed perimeter (arXiv:2308.15303v1, §3.3, Conjectures 3.5–3.6, (3.16)–(3.17)): each sum is asymptotic to e^γ/n. A convolution recurrence treats size, and deleting a largest part treats perimeter. Restricting each part to at most M occurrences divides the leading constant by ζ(M+1), also in the largest-part ensemble, whose unrestricted limit was proved by Lagarias and Sun in the journal version. The fixed-perimeter reciprocal-norm sum is n − log n − γ + o(1).

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24578337](https://doi.org/10.5281/zenodo.24578337)
- Concept DOI: [https://doi.org/10.5281/zenodo.24578336](https://doi.org/10.5281/zenodo.24578336)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [lagarias-sun-2024-supernorm-size-asymptotic](https://mathesis-omega-research.apps.chrono-ai.fun/papers/lagarias-sun-2024-supernorm-size-asymptotic?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The Lagarias–Sun size and perimeter conjectures for reciprocal supernorms. Mathesis, version 2. https://doi.org/10.5281/zenodo.24578337

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/40ae81c09797bef5d9be159508ca5f85dae9f958/D5/S3/Arith/Partitions/SupernormSizeAsymptotic.lean#L953) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/40ae81c09797bef5d9be159508ca5f85dae9f958/D5/S3/Arith/Partitions/SupernormSizeAsymptotic.lean#L953) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/40ae81c09797bef5d9be159508ca5f85dae9f958/D5/S3/Arith/Partitions/SupernormSizeAsymptotic.lean#L953) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/40ae81c09797bef5d9be159508ca5f85dae9f958/D5/S3/Arith/Partitions/SupernormSizeAsymptotic.lean#L953) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
