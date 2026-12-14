# OpenSearch analysis-ansj

A fork of [NLPchina/elasticsearch-analysis-ansj](https://github.com/NLPchina/elasticsearch-analysis-ansj),
adapted to OpenSearch. It provides the `index_ansj` / `query_ansj` analyzers and
tokenizers, plus the `_ansj` and `_cat/ansj` endpoints.

## Version

| Branch | OpenSearch | Java | Scope |
| --- | --- | --- | --- |
| `main` / `3.x` | 3.0.0-3.10.1 (GA), main ZIP 3.4.0+ | 21 | All 3.x; legacy exact ZIPs for 3.0.0-3.3.2 |
| `2.x` | 2.19.8 | 17 | Latest 2.x only |
| `1.x` | 1.3.20 | 11 | Latest 1.x only |

Build with `mvn -Drevision=<version> clean verify`; the descriptor declares a
host version range for 2.x/3.x (`dependencies`), while 1.x uses an exact
`opensearch.version` because that host does not support ranges.

## Verify / release

`.github/workflows/verify.yml` builds and smoke-tests the matrix.
`.github/workflows/release.yml` publishes ZIPs to GitHub Release on
`v1.3.20` / `v2.19.8` / `v3.10.1` tags or manual dispatch.
