"""数据加载与清洗(纯函数)。"""

from __future__ import annotations

import pandas as pd

from banksys import config

# 分类特征(部分含 'unknown',在特征工程中处理)
CATEGORICAL_COLUMNS = [
    "job",
    "marital",
    "education",
    "default",
    "housing",
    "loan",
    "contact",
    "month",
    "day_of_week",
    "poutcome",
]

# 数值特征
NUMERIC_COLUMNS = [
    "age",
    "duration",
    "campaign",
    "pdays",
    "previous",
    "emp_var_rate",
    "cons_price_index",
    "cons_conf_index",
    "lending_rate3m",
    "nr_employed",
]

# 模型特征列顺序(预测时构造输入行必须与其一致)
FEATURE_COLUMNS = CATEGORICAL_COLUMNS + NUMERIC_COLUMNS


def load_train() -> pd.DataFrame:
    """加载训练数据(含 ``subscribe`` 标签)。"""
    return pd.read_csv(config.TRAIN_PATH)


def load_test() -> pd.DataFrame:
    """加载预测数据(不含 ``subscribe`` 标签)。"""
    return pd.read_csv(config.TEST_PATH)


def target_balance(df: pd.DataFrame) -> pd.Series:
    """目标列取值占比(归一化,按标签排序)。"""
    return df[config.TARGET_COL].value_counts(normalize=True).sort_index()


def missing_summary(df: pd.DataFrame) -> pd.DataFrame:
    """缺失值概览:统计 ``NaN`` 与显式 ``unknown`` 两类质量问题。

    Returns:
        DataFrame: 每列一行,含 ``missing`` 与 ``unknown`` 两列。
    """
    missing = df.isna().sum()
    unknown = df.select_dtypes(include="object").apply(lambda col: (col == "unknown").sum())
    unknown = unknown.reindex(missing.index).fillna(0).astype(int)
    return pd.DataFrame({"missing": missing, "unknown": unknown})


def categorical_options(df: pd.DataFrame, column: str) -> list[str]:
    """分类特征的全部取值(按出现频率降序),供点选输入使用。"""
    return df[column].value_counts().index.tolist()
