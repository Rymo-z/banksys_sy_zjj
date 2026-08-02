"""特征工程与预处理管道(纯函数)。"""

from __future__ import annotations

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def build_preprocessor(
    categorical_columns: list[str],
    numeric_columns: list[str],
) -> ColumnTransformer:
    """构建预处理转换器:类别列 one-hot(unknown 归为忽略),数值列标准化。

    Args:
        categorical_columns: 类别特征列名。
        numeric_columns: 数值特征列名。

    Returns:
        一个可 fit/transform 的 ``ColumnTransformer``。
    """
    return ColumnTransformer(
        transformers=[
            (
                "categorical",
                OneHotEncoder(handle_unknown="ignore", sparse_output=False),
                categorical_columns,
            ),
            ("numeric", StandardScaler(), numeric_columns),
        ]
    )
