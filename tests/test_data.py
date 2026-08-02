"""data 模块测试。"""

import pytest

from banksys import config, data

TRAIN_ROWS = 22500
TEST_ROWS = 7500


def test_load_train_has_target() -> None:
    df = data.load_train()
    assert len(df) == TRAIN_ROWS
    assert config.TARGET_COL in df.columns


def test_load_test_has_no_target() -> None:
    df = data.load_test()
    assert len(df) == TEST_ROWS
    assert config.TARGET_COL not in df.columns


def test_train_schema() -> None:
    df = data.load_train()
    for col in data.CATEGORICAL_COLUMNS + data.NUMERIC_COLUMNS:
        assert col in df.columns
    assert len(data.CATEGORICAL_COLUMNS) == 10
    assert len(data.NUMERIC_COLUMNS) == 10


def test_target_balance_is_normalized() -> None:
    balance = data.target_balance(data.load_train())
    assert balance.index.tolist() == ["no", "yes"]
    assert balance.sum() == pytest.approx(1.0)
    assert balance[config.POSITIVE_LABEL] > 0


def test_missing_summary_detects_unknown() -> None:
    summary = data.missing_summary(data.load_train())
    assert list(summary.columns) == ["missing", "unknown"]
    # default 列含显式 'unknown' 值
    assert summary.loc["default", "unknown"] > 0


def test_categorical_options_returns_unique_sorted_values() -> None:
    df = data.load_train()
    jobs = data.categorical_options(df, "job")
    assert set(jobs) == set(df["job"].unique())
    assert jobs[0] == df["job"].value_counts().idxmax()
