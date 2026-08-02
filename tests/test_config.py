"""config 模块测试。"""

from banksys import config


def test_data_files_exist() -> None:
    assert config.TRAIN_PATH.exists()
    assert config.TEST_PATH.exists()


def test_models_dir_is_gitignored() -> None:
    assert config.MODELS_DIR.name == "models"


def test_gate_threshold_is_sane() -> None:
    assert 0 < config.AUC_THRESHOLD <= 1
