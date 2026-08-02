# PROGRESS · banksys_sy_zjj 〔本项目活记忆 · 状态机〕

> **作用**:这是项目的“存档点”。任意 AI、任意重启会话,读它即可知道当前做到哪、下一步做什么、踩过什么坑。
> **更新时机**:每完成一个有意义步骤、每次会话结束前。
> **格式要求**:时间倒序,最新在上;短、准、可接力。

---

## 当前状态 (最后更新: 2026-08-02 · by Claude)

- **阶段**:`已上线`(CI + CD 全链路跑通,应用已部署运行)
- **上一步完成**:#11、#12 已人工合并(#9 内容经 #12 栈式合并进入 main,PR #9 被 GitHub 标记为已合并,无需再解冲突)。**CD 部署成功**(run 30737114277):`find_free_port` 找到空闲端口 **8895**(绕开同学容器占用的 8888–8894),容器启动,健康检查 `/_stcore/health` 返回 **ok**。访问地址 `http://<SSH_HOST>:8895/`。
- **下一步 (TODO 第一条)**:可选收尾——验证浏览器访问双页、更新 README、清理临时分支。
- **阻塞项**:无。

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
- [x] ⑥ PR1:已合并 main
- [x] PR2(#3 离线训练):features/train/predict + 测试 + CI 模型门禁 完成;PR #9 待合并
- [x] fix/7:cd.yml 端口修复(find_free_port + 大区间 8888-9999);PR #11 已发待合并
- [x] PR3(#2/#4/#5):app.py 双页 + Dockerfile 构建期训练 + 测试(20 个/98.18%);PR #12 已发待合并
- [ ] 合并 #11 → CD 重跑验证端口与健康检查;合并 #9、#12 → 双页可访问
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
| 2026-08-02 | 分类器用 RandomForestClassifier(200 棵,固定种子),**保留 `duration` 特征** | 表格型数据稳健、免调参,AUC 0.8953 达标;`duration` 是最强预测特征(有"事后已知"泄漏争议),贴合"通话后评估"场景;如需事前预测可后续删列 |
| 2026-08-02 | Docker 镜像**构建期训练模型**(`RUN python -m banksys.train --check-auc`) | 部署镜像自包含模型,预测页开箱即用;AUC 不达标构建失败,兼作门禁 |

---

## 已知坑 (GOTCHAS)

- Streamlit 健康检查不是 `/health` 而是 `/_stcore/health`(CD 脚本与 docker HEALTHCHECK 均用它)。
- **CD 端口坑(根因已定)**:①共享服务器 8888–8896 被其他同学 `banksys_*` 容器真实占用;②appleboy/ssh-action `script_stop` 包装器会对**任何返回非零的命令**中止脚本(比 bash `set -e` 更严格),`cmd | grep && return 0` 在 grep 不匹配时返回 1 即被中止(此前的"静默退出")。解决:`find_free_port` 全部用 `if` 条件包裹 + 大区间 8888–9999。
- **GOTCHA 更正**:早前记录"`ss` 输出对所有端口误匹配"不准确——是端口被其他容器真实占用,非检测逻辑误判。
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
- [x] ⑥ PR1 已合并 main(#8 CD 诊断修复也已合并)
- [x] ⑥ **CD 部署成功**(run 30737114277,端口 8895,健康检查 ok)—— CI + CD 全链路跑通
- [x] PR2(#3)训练/评估模块完成(内容经 #12 进入 main)
- [x] PR3(#2/#4/#5)双页应用完成(#12 已合并,已部署)

> 反臃肿:里程碑超过 15 条时,把更早内容合并成一行摘要,保持本文件可快速阅读。
