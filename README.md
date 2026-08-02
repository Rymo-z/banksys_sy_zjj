# banksys_sy_zjj · 银行营销数据分析与认购预测系统

基于银行营销数据集的 Streamlit Web 应用,包含两个功能:

1. **数据分析交互页面** —— 数据概览、特征分布、变量关系、认购/未认购人群对比。
2. **在线预测系统** —— 离线训练分类模型,网页点选输入客户特征,预测是否认购定期存款。

## 技术栈

Python 3.11 · Streamlit · pandas · scikit-learn · pytest · ruff · Docker · GitHub Actions

## 快速开始

> 完整规范见 `standards/README.md`,当前进度见 `standards/PROGRESS.md`。

```bash
# 1) 建环境并装依赖
conda create -y -n envproj python=3.11
conda activate envproj
pip install -r requirements.txt -r requirements-dev.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 2) 离线训练模型(产出 models/*.joblib;src 布局需 PYTHONPATH=src)
PYTHONPATH=src python -m banksys.train

# 3) 启动 Web 应用(默认 8888 端口;Windows PowerShell 用 $env:PYTHONPATH="src")
PYTHONPATH=src streamlit run app.py --server.port 8888
```

> `src` 布局:运行前需设置 `PYTHONPATH=src`(Docker 镜像内已内置,本地开发需手动设置)。

## CI / CD

- PR 触发 CI:ruff 格式/静态检查 + pytest 覆盖率 + 模型指标门禁 + `docker build`。
- 合并 main 触发 CD:SSH 部署到服务器,Docker 容器 `banksys_sy_zjj` 以 8888 端口对外服务并健康检查。

## 项目结构

```text
├── standards/        # AI 项目记忆与通用规范
├── data/             # 训练/预测数据(公开教学数据,进 Git)
├── src/banksys/      # 核心业务代码(数据/特征/训练/预测)
├── app.py            # Streamlit 入口
├── tests/            # pytest 测试
└── models/           # 训练产物(不进 Git)
```
