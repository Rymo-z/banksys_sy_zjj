"""app 冒烟测试(Streamlit AppTest,覆盖数据分析页关键路径)。"""

from streamlit.testing.v1 import AppTest


def test_app_data_analysis_page_renders_without_error() -> None:
    at = AppTest.from_file("app.py", default_timeout=60).run()
    assert not at.exception
    assert len(at.title) > 0
    # 侧边栏导航存在
    assert at.sidebar.radio[0].label == "功能导航"
