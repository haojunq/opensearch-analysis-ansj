# 项目审查与验证记录

## OpenSearch 3.x 适配（2026-12-14）

- 基线：OpenSearch 3.10.1，Java 21。
- 源码来自上游 `NLPchina/elasticsearch-analysis-ansj` 的 `7.x` 分支，完成 `org.elasticsearch.*` → `org.opensearch.*` 包路径迁移。
- 完整移植 analyzer / tokenizer、`_ansj` REST action、`/_cat/ansj` CAT action 与 transport action。
- 描述符：2.x/3.x 使用 `dependencies` 版本范围，1.x 使用精确 `opensearch.version`；3.x 主 ZIP 为 `^3.4.0`，另为 3.0.0-3.3.2 准备精确版。
- 远程验证（192.168.0.126）：`mvn clean verify` 成功；`verify-package.py --version 3.10.1` 通过；隔离节点 smoke 通过：`index_ansj` / `query_ansj` 中文分词、`_cat/ansj` 均有结果。
- 未验证：集群长时间负载、全部补丁版本矩阵。
