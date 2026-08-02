# PROGRESS · banksys_sy_zjj 〔本项目活记忆 · 状态机〕

> **作用**:这是项目的“存档点”。任意 AI、任意重启会话,读它即可知道当前做到哪、下一步做什么、踩过什么坑。
> **更新时机**:每完成一个有意义步骤、每次会话结束前。
> **格式要求**:时间倒序,最新在上;短、准、可接力。

---

## 当前状态 (最后更新: 2026-08-02 · by Claude)

- **阶段**:`初始化`
- **上一步完成**:读取全部 standards,考察 `data/train.csv`(22,500 行,含 `subscribe` 标签)与 `test.csv`(7,500 行,无标签);填写 `00-project-context.md`、`01-requirements.md`、本 `PROGRESS.md` 首版。
- **下一步 (TODO 第一条)**:等用户确认 00/01/PROGRESS → 进入六步流程第①步:建仓 + 配 Secrets。
- **阻塞项**:无;待用户确认后,建仓完成需用户配置 SSH 三件套 Secrets,否则 CD 必失败。

---

## 待办清单 (TODO,按优先级)

- [x] 读取 standards/README.md、00/01/PROGRESS、02~06 与数据文件
- [x] 填写 `standards/00-project-context.md`(技术栈/目录/质量门槛/部署取值)
- [x] 填写 `standards/01-requirements.md`(US-1~US-5 用户故事 + 验收标准)
- [x] 初始化本 `PROGRESS.md` 第一批 TODO
- [ ] ⏸ **人工确认 00/01/PROGRESS**(正在此处,等人确认后才开始写代码)
- [ ] ① 建仓 + 配 Secrets:用 `gh` 建公开仓库 `banksys_sy_zjj`;main 只放最小引导提交 → **提示用户配置 `SSH_PRIVATE_KEY`/`SSH_HOST`/`SSH_USER`** 并核对
- [ ] ② 从 `main` 开 feature 分支(如 `feature/2-data-analysis`),严禁直接改 main
- [ ] ③ 模块一 · 工程骨架 + 数据层:config + data.py(加载/清洗)+ 测试,更新 PROGRESS 并汇报
- [ ] ③ 模块二 · 特征工程 + 训练:features.py + train.py(评估 + 导出 joblib + `--check-auc`)+ 测试,汇报
- [ ] ③ 模块三 · 预测 + Web:predict.py + app.py(数据分析页 + 在线预测页)+ 测试,汇报
- [ ] ④ 本地 CI 自检(AI 执行):`ruff format --check .` + `ruff check .` + `pytest --cov --cov-fail-under=80` + 模型门禁;本地不强制 docker
- [ ] ⑤ push feature 分支 + `gh pr create`,CI 在 PR 复检(含 `docker build`);报 PR 链接与 CI 状态
- [ ] ⑥ 人工 Review →(人)合并 main → CD 自动部署 → 验证 8888 端口 + 健康检查;报落地端口与访问地址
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
- Windows 控制台中文输出偶发 `UnicodeEncodeError('gbk')`:避免打印非 ASCII 装饰符号,或设 `PYTHONIOENCODING=utf-8`(见 05 第 7 节)。
- conda 建环境可能报 `CondaToSNonInteractiveError`:先对 main/r/msys2 三个渠道各执行 `conda tos accept`(见 05 第 6 节)。

---

## 里程碑 (DONE)

- [x] standards 模板已就位,00/01/PROGRESS 首版已填写(2026-08-02)
- [ ] ① 建仓 + Secrets 配置完成
- [ ] ② 首条 feature 分支已开
- [ ] ③ 数据分析模块完成
- [ ] ③ 训练/预测模块完成
- [ ] ③ Streamlit 双页应用完成
- [ ] ④ 本地 CI 自检全绿
- [ ] ⑤ PR 已发,CI 通过
- [ ] ⑥ 合并 main,CD 部署成功,8888 端口可访问

> 反臃肿:里程碑超过 15 条时,把更早内容合并成一行摘要,保持本文件可快速阅读。
