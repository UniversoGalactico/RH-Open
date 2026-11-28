# RH Open

Current edition: **v0.3.2**.
A compact, AI-assisted mathematical research notebook about questions related to the Riemann hypothesis. It preserves selected mathematical ideas, elementary derivations, negative lessons and reproducible rational certificates from an independent historical project. **It does not prove or disprove RH or GRH, certify originality, or claim peer review.**

Start with the [22-question index](RESULTS.md), then choose a research branch: [Gram](research/Gram.md), [Ehm](research/Ehm.md), [Weil–Suzuki](research/Weil-Suzuki.md), or [Balazard](research/Balazard.md). The historical H1-A to H1-E candidates are summarized inside the relevant branches. [Literature](REFERENCES.md) links to public sources. [Lessons](LESSONS.md) explains common invalid inferences.

## Reproduce checks and certificates

Python 3.10 or later; no external Python packages, network, AI subscription or GPU required. From the repository root:

```sh
python -m unittest discover -s tests -v
python -m experiments.exact_checks
python -m experiments.certified_gram 5 --horizon 400
python -m tools.check_release
```

Read [experiment scope](experiments/README.md). The tests and inventory are finite. The Gram certificate uses a periodic-tail inequality derived in the accompanying note to enclose an infinite-series error at fixed dimension. It does not establish a dimension-uniform asymptotic claim. The Balazard note reconstructs a qualitative correlation limit from classical number theory, without claiming priority or the proposed rate, and reconstructs a spectral correction to C2 via a weighted prime cutoff. Both written arguments remain open to independent mathematical review. None of these establishes RH or certifies the historical proofs. Machine-readable questions are in [claims.json](knowledge/claims.json).

## Provenance and license

This edition replaces historical prose and manuscripts of uncertain redistribution rights with freshly written summaries and elementary mathematical derivations. Some historical details are intentionally not included. Python code and non-documentation repository configuration: Apache-2.0. Original documentation and project-authored catalog, manifest and citation metadata: CC BY 4.0, to the extent rights exist. Read [NOTICE](NOTICE.md), [LICENSE](LICENSE) and [contributing guidelines](CONTRIBUTING.md) for scope and attribution. The underlying historical archive is not distributed. No institutional endorsement is implied.

## Español

RH Open conserva ideas matemáticas de una investigación asistida por IA, no sus archivos históricos completos. Consulta las 22 preguntas del catálogo, los métodos reproducibles y sus limitaciones. Las tasas asintóticas históricas no se presentan como verificadas. La nota de Balazard reconstruye un límite cualitativo, y el certificado Gram acota un error respecto a la serie infinita para una dimensión fija. Todo el código requiere únicamente Python estándar.
