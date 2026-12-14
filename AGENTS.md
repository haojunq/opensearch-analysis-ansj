# 项目协作指南

本仓库是 `NLPchina/elasticsearch-analysis-ansj` 的 OpenSearch fork，结构与
`haojunq/opensearch-analysis-dynamic-synonym` 保持一致：`main` 维护构建信息，
`1.x` / `2.x` / `3.x` 分别适配 OpenSearch 1.x / 2.x / 3.x。

修改源码后必须执行 Maven 测试、ZIP 检查与隔离节点 smoke；不要只靠静态审查。
