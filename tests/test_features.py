"""features 模块测试。"""

import numpy as np

from banksys import data, features


def test_build_preprocessor_output_is_dense_finite_matrix():
    pre = features.build_preprocessor(data.CATEGORICAL_COLUMNS, data.NUMERIC_COLUMNS)
    df = data.load_train().head(200)
    out = pre.fit_transform(df[data.FEATURE_COLUMNS])
    assert out.shape[0] == 200
    assert out.shape[1] > 0
    assert np.isfinite(out).all()


def test_build_preprocessor_ignores_unseen_category():
    pre = features.build_preprocessor(data.CATEGORICAL_COLUMNS, data.NUMERIC_COLUMNS)
    df = data.load_train().head(200)
    pre.fit(df[data.FEATURE_COLUMNS])
    # 训练时未出现过的类别值不应报错(handle_unknown='ignore')
    unseen = df[data.FEATURE_COLUMNS].head(1).copy()
    unseen["job"] = "totally-new-job"
    out = pre.transform(unseen)
    assert out.shape[0] == 1
    assert np.isfinite(out).all()
