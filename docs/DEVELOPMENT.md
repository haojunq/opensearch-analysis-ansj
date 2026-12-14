# 开发与验证

```sh
mvn -Drevision=2.19.8 clean verify
python3 scripts/verify-package.py --version 2.19.8
OS_VERSION=2.19.8 OS_URL=http://127.0.0.1:19200 python3 scripts/smoke-test.py
```

发布：`release.yml` 在 `v1.3.20` / `v2.19.8` / `v3.10.1` tag 或手动触发时构建并上传 ZIP 到 GitHub Release。
