"""train 模块测试。"""

import joblib

from banksys import config, data, train

# 捕获原始加载函数,避免测试内 monkeypatch 造成的递归
_LOAD_TRAIN = data.load_train


def _small_df():
    return _LOAD_TRAIN().head(2000)


def test_split_is_deterministic_and_target_is_binary():
    x1, _, y1, _ = train.split_data(_small_df(), seed=42)
    x2, _, y2, _ = train.split_data(_small_df(), seed=42)
    assert (x1.index == x2.index).all()
    assert (y1.index == y2.index).all()
    assert set(y1.unique()) == {0, 1}


def test_train_model_returns_sane_metrics():
    pipeline, metrics = train.train_model(_small_df())
    assert 0.5 < metrics.auc <= 1.0
    assert 0.0 <= metrics.accuracy <= 1.0
    assert 0.0 <= metrics.recall <= 1.0
    assert 0.0 <= metrics.f1 <= 1.0
    assert pipeline is not None


def test_check_auc_obeys_threshold():
    low = train.Metrics(accuracy=0.9, auc=0.5, recall=0.5, f1=0.5)
    assert not train.check_auc(low)
    high = train.Metrics(accuracy=0.9, auc=config.AUC_THRESHOLD, recall=0.5, f1=0.5)
    assert train.check_auc(high)


def test_export_model_roundtrip(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "MODELS_DIR", tmp_path)
    monkeypatch.setattr(config, "MODEL_PATH", tmp_path / "model.joblib")
    pipeline, _ = train.train_model(_small_df())
    train.export_model(pipeline)
    loaded = joblib.load(tmp_path / "model.joblib")
    assert loaded is not None


def test_main_returns_zero_on_success(monkeypatch, tmp_path):
    monkeypatch.setattr(data, "load_train", lambda: _small_df())
    monkeypatch.setattr(config, "MODELS_DIR", tmp_path)
    monkeypatch.setattr(config, "MODEL_PATH", tmp_path / "model.joblib")
    assert train.main(["--check-auc"]) == 0
    assert (tmp_path / "model.joblib").exists()


def test_main_returns_one_when_auc_below_gate(monkeypatch, tmp_path):
    monkeypatch.setattr(data, "load_train", lambda: _small_df())
    monkeypatch.setattr(config, "MODELS_DIR", tmp_path)
    monkeypatch.setattr(config, "MODEL_PATH", tmp_path / "model.joblib")
    # 把门禁抬到不可能达到的值,验证失败分支
    monkeypatch.setattr(config, "AUC_THRESHOLD", 1.01)
    assert train.main(["--check-auc"]) == 1
