# 架构

插件实现 `AnalysisPlugin` 与 `ActionPlugin`：注册 ansj analyzer/tokenizer provider、
Guice 配置加载组件，以及 `_ansj`、`/_cat/ansj` 的 REST/CAT 与 transport action。
配置目录 API 按分支区分：1.x/2.x 使用 `configFile()`，3.x 使用 `configDir()`。
