# 00 · 项目上下文 〔本项目活记忆 · AI 维护〕

> **作用**:这是项目的“身份档案”。AI 接管项目时先读这里,了解项目目标、技术栈、目录、部署取值。
> **更新时机**:架构、技术栈、目录结构、端口、部署目录、重要约束变化时更新。
> **填写方式**:把 `<...>` 替换成真实内容;用不到的行删掉。

---

## 1. 项目是什么

- **项目名称**:`banksys_sy_zjj`(银行营销数据分析与认购预测系统)
- **一句话目标**:基于银行营销数据集,交付一个 Web 应用——既能交互式分析营销数据,又能离线训练模型后做在线认购预测(用户点选输入 → 预测客户是否会认购定期存款)。
- **使用者/受益者**:银行电话营销人员 / 数据营销课程学习者 / 课程评审。
- **核心功能**:
  - 功能一 · 数据分析交互页面:数据概览、特征分布、变量关系、认购/未认购人群对比,交互式图表。
  - 功能二 · 在线预测系统:离线训练分类模型 → 网页点选输入客户特征 → 输出是否认购及概率。
- **输入/数据**(如有):`data/train.csv`(22,500 行,22 列,含目标列 `subscribe`)与 `data/test.csv`(7,500 行,21 列,无目标列)。为公开教学型银行营销数据集(客户信贷/联系方式/历史营销 + 宏观指标),**无真实敏感个人信息**。仓库为开源仓库,数据集公开教学数据**进 Git**;体积约 3.6 MB。

## 2. 技术栈

| 层 | 选型 | 理由 |
|---|---|---|
| 语言/运行时 | Python 3.11 | 课程指定;数据/ML 生态成熟 |
| Web/API 框架 | Streamlit | 课程指定;分析页 + 预测表单一体,多页原生支持 |
| 数据/建模 | pandas · scikit-learn · joblib | 清洗/特征工程/训练分类模型/序列化产物 |
| 测试 | pytest | 课程指定;配合 `pytest-cov` 覆盖门禁 |
| 格式/静态检查 | ruff(format + lint) | 课程指定;单工具双职责 |
| 打包/运行 | Docker | 课程指定;镜像/容器名均 `banksys_sy_zjj` |
| CI/CD | GitHub Actions | 通用、可视化,适合教学与团队协作 |

## 3. 目录地图

```text
banksys_sy_zjj/
├── standards/                 # AI 项目记忆与通用规范
├── data/
│   ├── train.csv              # 训练数据(含 subscribe 标签)
│   └── test.csv               # 预测数据(无标签)
├── src/banksys/               # 核心业务代码包
│   ├── __init__.py
│   ├── config.py              # 路径/随机种子/常量/门禁阈值
│   ├── data.py                # 数据加载与清洗(纯函数)
│   ├── features.py            # 特征工程/预处理管道(纯函数)
│   ├── train.py               # 离线训练 + 评估 + 导出 joblib
│   └── predict.py             # 加载模型并预测(在线页用)
├── app.py                     # Streamlit 入口(分析页 + 预测页)
├── tests/                     # pytest 测试
├── models/                    # 训练产物(model/preprocessor),gitignore 不进 Git
├── requirements.txt           # 生产运行依赖
├── requirements-dev.txt       # 本地/CI 检查依赖
├── Dockerfile                 # 容器部署(镜像源可配置)
├── .github/workflows/
│   ├── ci.yml                 # PR:ruff + pytest + 覆盖率 + 模型门禁 + docker build
│   └── cd.yml                 # 合并 main:SSH 部署 + 健康检查
├── .gitignore
└── README.md
```

> 新增目录前先更新本节,避免项目越做越散。

## 4. 质量门槛

| 类型 | 本项目标准 |
|---|---|
| 格式检查 | `ruff format --check .` |
| 静态检查 | `ruff check .` |
| 单元测试 | `pytest` |
| 覆盖率 | 核心代码 ≥ 80%(`pytest --cov --cov-fail-under=80`) |
| 构建 | `docker build` 成功(CI/CD 云端执行,本地不强制) |
| 业务/模型指标 | 测试集 AUC ≥ 0.70,并提供 `--check-auc` 门禁命令 |
| 部署健康检查 | `curl http://localhost:8888/_stcore/health` 返回 `ok` |

## 5. 不变约束

- 密钥、密码、私钥、Token **绝不写进代码或文档**,SSH 三件套(`SSH_PRIVATE_KEY`/`SSH_HOST`/`SSH_USER`)只进 GitHub Secrets。
- **数据集 `data/` 进 Git**(公开教学数据);**`models/`、`*.joblib` 不进 Git**(可再训练,产物默认忽略)。
- `main` 分支受保护,日常开发必须走 feature 分支 + PR。
- CI 红灯不合并;`docker build` 交给 CI,本地不强制装 Docker。
- 端口对外固定优先 `8888`,主机端口在 `8888`–`9999` 预留区间自动回退(见 05 标准;共享教学服务器 8888–8896 已被其他同学容器占用)。

## 6. 部署/CI 占位符取值

> `guides/` 和 workflow 里的通用占位符,在本项目里的真实值只写这里。

| 占位符 | 本项目取值 | 说明 |
|---|---|---|
| `<APP>` | `banksys_sy_zjj` | 镜像名/容器名/仓库名 |
| `<DEPLOY_DIR>` | `/opt/banksys_sy_zjj` | 服务器部署目录 |
| `<PORT>` | `8888` | 对外服务端口(预留区间 `8888`–`9999`) |
| `<PYVER>` | `3.11` | Python 版本 |
| `<HEALTHCHECK>` | `/_stcore/health` | Streamlit 内建健康检查端点 |
| `<SSH_USER>` | 待部署时确认(`root` 或 `deploy`) | 部署用户 |
| `<SSH_HOST>` | 待部署时确认 | 服务器公网 IP 或域名 |
