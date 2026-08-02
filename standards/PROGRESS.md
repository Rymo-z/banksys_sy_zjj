# PROGRESS · banksys_sy_zjj 〔本项目活记忆 · 状态机〕

> **作用**:这是项目的“存档点”。任意 AI、任意重启会话,读它即可知道当前做到哪、下一步做什么、踩过什么坑。
> **更新时机**:每完成一个有意义步骤、每次会话结束前。
> **格式要求**:时间倒序,最新在上;短、准、可接力。

---

## 当前状态 (最后更新: 2026-08-02 · by Claude)

- **阶段**:`开发中`(六步流程第⑥步 · PR1 已合并,CD 首次失败,fix PR 待合并)
- **上一步完成**:PR #6 合并 main,首次 CD 失败(#7:dock build 成功但脚本静默退出 1);开 `fix/6-cd-deploy-exit1` 分支加 `set -x` + STAGE 标记 + 显式报错 + `workflow_dispatch`,建 **PR #8**(closes #7),CI 全绿。
- **下一步 (TODO 第一条)**:人工合并 PR #8 → CD 自动重跑(带诊断)→ 读日志定位根因 → 修复后验证 8888 健康检查。
- **阻塞项**:等人工合并 PR #8(合并是人类的动作)。

---

## 待办清单 (TODO,按优先级)

- [x] 读取 standards/README.md、00/01/PROGRESS、02~06 与数据文件
- [x] 填写 `standards/00-project-context.md`(技术栈/目录/质量门槛/部署取值)
- [x] 填写 `standards/01-requirements.md`(US-1~US-5 用户故事 + 验收标准)
- [x] 初始化本 `PROGRESS.md` 第一批 TODO
- [x] ⏸ 人工确认 00/01/PROGRESS 完成
- [x] ① 建仓 + 配 Secrets:公开仓库已建,Secrets 三件套已核对
- [x] ② 从 `main` 开 feature 分支:`feature/1-ci-cd-scaffold`(#1)
- [x] ③ PR1 模块一 · 工程骨架:src/banksys(config/data)+ requirements + pyproject + 数据入库 + 首轮测试
- [x] ③ PR1 模块二 · CI/CD:ci.yml / cd.yml / Dockerfile / .dockerignore
- [x] ③ PR1 模块三 · 最小应用:app.py(健康检查可用)
- [x] ④ 本地 CI 自检:ruff 全过 + pytest 8 通过 / 覆盖率 100%
- [x] ⑤ PR1:提交(3 commits)→ push → PR #6(closes #1)→ CI 全绿(run 30729523810)
- [ ] ⑥ PR1:人工 Review → 合并 main → CD 部署 → 验证 8888 健康检查
- [ ] PR2(#3 离线训练):features.py + train.py(含 `--check-auc`)并加入 CI 模型门禁,逐模块汇报
- [ ] PR3(#2/#4/#5 双页 Web):app.py 数据分析页 + 在线预测页 + 双页导航
- [ ] 会话结束前更新本文件

---

## 关键决策记录 (ADR)

| 日期 | 决策 | 理由 |
|---|---|---|
| 2026-08-02 | 应用形态:单 Streamlit 应用承载「数据分析」+「在线预测」双页,而非前后端分离 | 两项功能在同一 Web 界面交付,Streamlit 原生多页,部署简单 |
| 2026-08-02 | 离线训练与在线预测解耦:训练脚本产出 joblib 到 `models/`,预测页只加载不重训 | 保证预测快、可复现;训练门禁可进 CI |
| 2026-08-02 | 端口 8888 固定对外优先,主机端口在 8888–8895 区间自动回退 | 遵循 05 标准端口自愈 |
| 2026-08-02 | 公开教学数据 `data/` 进 Git;`models/`、`*.joblib` 不进 Git | 05 标准:公开教学数据可入库;模型可再训练,产物免版本管理 |
| 2026-08-02 | 健康检查用 Streamlit 内建端点 `/_stcore/health` | Streamlit 无默认 `/health`,该端点返回 `ok` 即可复用为部署健康检查 |

---

## 已知坑 (GOTCHAS)

- Streamlit 健康检查不是 `/health` 而是 `/_stcore/health`(CD 脚本与 docker HEALTHCHECK 均用它)。
- **CD 故障(进行中)**:PR #6 合并后首次 CD,scp 上传 + 服务器 docker build 成功(镜像导出 DONE),但随后脚本在 `set -e` 下**静默退出 1**,日志中首个 post-build echo 都未出现。本地复现端口逻辑正常。根因待 `set -x` 追踪确认(疑:远端 shell 环境 / docker build 退出码 / 端口检测)。
- GitHub Actions 标注 Node.js 20 弃用警告(actions/checkout@v4 / setup-python@v5 被强制跑在 Node 24):不阻塞,但后续可升级 action 大版本(技术债)。
- Windows 控制台中文输出偶发 `UnicodeEncodeError('gbk')`:避免打印非 ASCII 装饰符号,或设 `PYTHONIOENCODING=utf-8`(见 05 第 7 节)。
- conda 建环境可能报 `CondaToSNonInteractiveError`:先对 main/r/msys2 三个渠道各执行 `conda tos accept`(见 05 第 6 节)。

---

## 里程碑 (DONE)

- [x] standards 模板已就位,00/01/PROGRESS 首版已填写(2026-08-02)
- [x] ① 建仓 + Secrets 配置完成(https://github.com/Rymo-z/banksys_sy_zjj)
- [x] ② 首条 feature 分支已开(feature/1-ci-cd-scaffold)
- [x] ③ PR1 工程骨架 + CI/CD + 最小应用完成
- [x] ④ 本地 CI 自检全绿(ruff + pytest 覆盖率 100%)
- [x] ⑤ PR1 已发(#6),CI 通过(格式/lint/测试/覆盖率 + docker build)
- [ ] ⑥ PR1 合并 main,CD 部署成功,8888 端口可访问
- [ ] PR2(#3)训练/评估模块完成
- [ ] PR3(#2/#4/#5)双页应用完成

> 反臃肿:里程碑超过 15 条时,把更早内容合并成一行摘要,保持本文件可快速阅读。
