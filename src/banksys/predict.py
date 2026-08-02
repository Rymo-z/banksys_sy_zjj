"""加载训练产物并进行在线预测(供 Streamlit 预测页使用)。"""

from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd
from sklearn.pipeline import Pipeline

from banksys import config, data


def load_model(path: Path | None = None) -> Pipeline:
    """加载训练产物,缺失时给出可操作提示。

    Args:
        path: 模型文件路径,默认 ``config.MODEL_PATH``。
    """
    path = path or config.MODEL_PATH
    if not path.exists():
        raise FileNotFoundError(f"模型产物不存在:{path}(请先运行 `python -m banksys.train`)")
    return joblib.load(path)


def predict_one(model: Pipeline, sample: dict[str, object]) -> dict[str, object]:
    """对单条客户特征预测认购概率。

    Args:
        model: 已拟合的训练管道。
        sample: 客户特征字典,键为 ``data.FEATURE_COLUMNS``。

    Returns:
        {"subscribe": "yes"|"no", "prob_yes": float}。
    """
    row = pd.DataFrame([{col: sample.get(col) for col in data.FEATURE_COLUMNS}])
    prob_yes = float(model.predict_proba(row)[0, 1])
    label = config.POSITIVE_LABEL if prob_yes >= 0.5 else "no"
    return {"subscribe": label, "prob_yes": round(prob_yes, 4)}
