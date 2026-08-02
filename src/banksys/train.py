"""离线训练、评估与导出(CLI 入口)。

用法:
    python -m banksys.train              # 训练 + 评估 + 导出,测试集 AUC 不达标则失败
    python -m banksys.train --check-auc  # 同上(显式门禁模式,供 CI 使用)
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from banksys import config, data, features


@dataclass
class Metrics:
    """模型评估指标。"""

    accuracy: float
    auc: float
    recall: float
    f1: float


def split_data(
    df: pd.DataFrame, *, seed: int = config.RANDOM_SEED
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """按目标列分层划分训练/测试集(固定种子,保证可复现)。"""
    X = df[data.FEATURE_COLUMNS]
    y = (df[config.TARGET_COL] == config.POSITIVE_LABEL).astype(int)
    return train_test_split(X, y, test_size=config.TEST_SIZE, random_state=seed, stratify=y)


def build_pipeline() -> Pipeline:
    """组装「预处理 + 分类器」管道。"""
    preprocessor = features.build_preprocessor(data.CATEGORICAL_COLUMNS, data.NUMERIC_COLUMNS)
    return Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "classifier",
                RandomForestClassifier(n_estimators=200, random_state=config.RANDOM_SEED),
            ),
        ]
    )


def train_model(df: pd.DataFrame) -> tuple[Pipeline, Metrics]:
    """训练模型并评估。

    Returns:
        (已拟合管道, 评估指标)。
    """
    x_train, x_test, y_train, y_test = split_data(df)
    pipeline = build_pipeline()
    pipeline.fit(x_train, y_train)
    y_pred = pipeline.predict(x_test)
    y_prob = pipeline.predict_proba(x_test)[:, 1]
    metrics = Metrics(
        accuracy=accuracy_score(y_test, y_pred),
        auc=roc_auc_score(y_test, y_prob),
        recall=recall_score(y_test, y_pred),
        f1=f1_score(y_test, y_pred),
    )
    return pipeline, metrics


def export_model(pipeline: Pipeline) -> None:
    """导出训练产物到 ``models/``(目录已 gitignore,不进 Git)。"""
    config.MODELS_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, config.MODEL_PATH)


def check_auc(metrics: Metrics) -> bool:
    """测试集 AUC 是否达到门禁阈值。"""
    return metrics.auc >= config.AUC_THRESHOLD


def main(argv: list[str] | None = None) -> int:
    """训练、评估、导出,并按 AUC 门禁判定退出码。"""
    parser = argparse.ArgumentParser(description="Train subscription prediction model")
    parser.add_argument("--check-auc", action="store_true", help="enforce AUC gate (used by CI)")
    parser.parse_args(argv)

    df = data.load_train()
    pipeline, metrics = train_model(df)
    export_model(pipeline)

    print(f"accuracy={metrics.accuracy:.4f}")
    print(f"auc={metrics.auc:.4f}")
    print(f"recall={metrics.recall:.4f}")
    print(f"f1={metrics.f1:.4f}")

    if not check_auc(metrics):
        print(f"FAIL: auc={metrics.auc:.4f} < threshold={config.AUC_THRESHOLD}")
        return 1
    print(f"OK: auc={metrics.auc:.4f} >= threshold={config.AUC_THRESHOLD}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
