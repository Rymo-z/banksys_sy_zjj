"""Streamlit 应用入口(数据分析页 + 在线预测页的骨架)。

运行方式:``streamlit run app.py --server.port 8888``(需 ``PYTHONPATH=src``)。
"""

import streamlit as st

from banksys import config


def main() -> None:
    st.set_page_config(page_title="银行营销数据分析与认购预测系统")
    st.title("银行营销数据分析与认购预测系统")
    st.markdown(
        "本系统包含两个功能:**数据分析交互页面** 与 **在线认购预测**。\n\n"
        "当前为工程骨架版本,完整页面将在后续迭代中落地。"
    )
    st.caption(f"对外服务端口:{config.PORT}")


if __name__ == "__main__":
    main()
