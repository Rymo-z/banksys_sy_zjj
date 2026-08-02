"""全局配置:路径、随机种子、常量与质量门禁阈值。"""

from pathlib import Path

# ---- 路径 ----
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models"
TRAIN_PATH = DATA_DIR / "train.csv"
TEST_PATH = DATA_DIR / "test.csv"
MODEL_PATH = MODELS_DIR / "model.joblib"
PREPROCESSOR_PATH = MODELS_DIR / "preprocessor.joblib"

# ---- 数据集语义 ----
TARGET_COL = "subscribe"  # 目标列:是否认购定期存款
POSITIVE_LABEL = "yes"  # 正类标签
ID_COLUMN = "id"  # 与预测无关的标识列

# ---- 训练与评估 ----
RANDOM_SEED = 42  # 固定随机种子,保证可复现
TEST_SIZE = 0.2  # 训练/测试划分比例

# ---- 质量门禁 ----
AUC_THRESHOLD = 0.70  # 模型门禁:测试集 AUC 最低要求

# ---- 部署 ----
PORT = 8888  # 对外服务端口(容器内固定)
