"""predict 模块测试。"""

import pytest

from banksys import data, predict, train


def _sample_from_first_row():
    df = data.load_train().head(1)
    row = df.iloc[0]
    return {col: row[col] for col in data.FEATURE_COLUMNS}


def test_load_model_missing_raises(tmp_path):
    with pytest.raises(FileNotFoundError, match="模型产物不存在"):
        predict.load_model(tmp_path / "missing.joblib")


def test_predict_one_returns_label_and_prob():
    pipeline, _ = train.train_model(data.load_train().head(2000))
    result = predict.predict_one(pipeline, _sample_from_first_row())
    assert result["subscribe"] in ("yes", "no")
    assert 0.0 <= result["prob_yes"] <= 1.0
