"""Streamlit 应用入口:数据分析页 + 在线认购预测页。

运行方式:``PYTHONPATH=src streamlit run app.py --server.port 8888``。
"""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from banksys import config, data, predict


@st.cache_data
def load_train_data() -> pd.DataFrame:
    """加载并缓存训练数据(避免重复读盘)。"""
    return data.load_train()


@st.cache_resource
def load_model_cached():
    """加载训练产物(带缓存,模型较大避免每次重载)。"""
    return predict.load_model()


def _num_slider(df: pd.DataFrame, column: str, label: str, *, integer: bool = False) -> float:
    """按数据取值范围生成数值滑块。"""
    lo, hi = float(df[column].min()), float(df[column].max())
    if integer:
        return st.slider(label, int(lo), int(hi), int((lo + hi) // 2))
    step = 1.0 if hi - lo > 50 else 0.1
    mid = round((lo + hi) / 2, 2)
    return st.slider(label, lo, hi, mid, step=step)


def render_data_analysis() -> None:
    """数据分析交互页面(US-2)。"""
    st.header("数据分析交互页面")
    df = load_train_data()
    balance = data.target_balance(df)

    st.subheader("数据概览")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("总行数", f"{len(df):,}")
    c2.metric("特征列数", f"{df.shape[1] - 1}")
    c3.metric("认购人数", int(balance[config.POSITIVE_LABEL] * len(df)))
    c4.metric("认购比例", f"{balance[config.POSITIVE_LABEL]:.1%}")

    st.subheader("数据质量")
    st.dataframe(data.missing_summary(df))

    st.subheader("分类特征与认购")
    cat_col = st.selectbox("选择分类特征", data.CATEGORICAL_COLUMNS)
    grouped = df.groupby([cat_col, config.TARGET_COL]).size().reset_index(name="count")
    st.plotly_chart(
        px.bar(grouped, x=cat_col, y="count", color=config.TARGET_COL, barmode="group"),
        use_container_width=True,
    )

    st.subheader("数值特征分布与认购")
    num_col = st.selectbox("选择数值特征", data.NUMERIC_COLUMNS)
    st.plotly_chart(
        px.histogram(df, x=num_col, color=config.TARGET_COL, marginal="box"),
        use_container_width=True,
    )

    st.subheader("数值特征相关性")
    st.plotly_chart(
        px.imshow(df[data.NUMERIC_COLUMNS].corr(), text_auto=True),
        use_container_width=True,
    )


def render_prediction() -> None:
    """在线认购预测页面(US-4)。"""
    st.header("在线认购预测")
    st.markdown("点选客户特征,预测其是否会认购定期存款。")

    try:
        model = load_model_cached()
    except FileNotFoundError as exc:
        st.error(f"{exc}")
        st.info("提示:请先在环境内运行 `python -m banksys.train` 生成模型。")
        return

    df = load_train_data()
    with st.form("prediction_form"):
        st.markdown("##### 客户基本与信贷信息")
        col1, col2 = st.columns(2)
        age = _num_slider(df, "age", "年龄", integer=True)
        job = col2.selectbox("职业", data.categorical_options(df, "job"))
        marital = col1.selectbox("婚姻状况", data.categorical_options(df, "marital"))
        education = col2.selectbox("教育水平", data.categorical_options(df, "education"))
        default = col1.selectbox("是否有信用违约", data.categorical_options(df, "default"))
        housing = col2.selectbox("是否有房贷", data.categorical_options(df, "housing"))
        loan = col1.selectbox("是否有个人贷款", data.categorical_options(df, "loan"))

        st.markdown("##### 联系方式与历史营销")
        col3, col4 = st.columns(2)
        contact = col3.selectbox("联系方式", data.categorical_options(df, "contact"))
        month = col4.selectbox("月份", data.categorical_options(df, "month"))
        day_of_week = col3.selectbox("星期几", data.categorical_options(df, "day_of_week"))
        duration = _num_slider(df, "duration", "通话时长(秒)", integer=True)
        campaign = _num_slider(df, "campaign", "本次营销联系次数", integer=True)
        pdays = _num_slider(df, "pdays", "距离上次联系天数(0 表示从未联系)", integer=True)
        previous = _num_slider(df, "previous", "此前联系次数", integer=True)
        poutcome = col4.selectbox("上次营销结果", data.categorical_options(df, "poutcome"))

        st.markdown("##### 宏观经济指标")
        col5, col6 = st.columns(2)
        emp_var_rate = _num_slider(df, "emp_var_rate", "就业变动率")
        cons_price_index = _num_slider(df, "cons_price_index", "消费价格指数")
        cons_conf_index = _num_slider(df, "cons_conf_index", "消费信心指数")
        lending_rate3m = _num_slider(df, "lending_rate3m", "3 个月贷款利率")
        nr_employed = _num_slider(df, "nr_employed", "就业人数(千)")

        submitted = st.form_submit_button("开始预测", type="primary")

    if submitted:
        sample = {
            "age": age,
            "job": job,
            "marital": marital,
            "education": education,
            "default": default,
            "housing": housing,
            "loan": loan,
            "contact": contact,
            "month": month,
            "day_of_week": day_of_week,
            "duration": duration,
            "campaign": campaign,
            "pdays": pdays,
            "previous": previous,
            "poutcome": poutcome,
            "emp_var_rate": emp_var_rate,
            "cons_price_index": cons_price_index,
            "cons_conf_index": cons_conf_index,
            "lending_rate3m": lending_rate3m,
            "nr_employed": nr_employed,
        }
        result = predict.predict_one(model, sample)
        prob = float(result["prob_yes"])
        st.divider()
        st.subheader("预测结果")
        if result["subscribe"] == config.POSITIVE_LABEL:
            st.success("该客户**可能认购**定期存款")
        else:
            st.warning("该客户**可能不会认购**定期存款")
        st.progress(prob)
        st.caption(f"认购概率:{prob:.1%}")


def main() -> None:
    st.set_page_config(page_title="银行营销数据分析与认购预测系统", layout="wide")
    st.title("银行营销数据分析与认购预测系统")

    page = st.sidebar.radio("功能导航", ["数据分析", "在线预测"])
    st.sidebar.caption(f"服务端口:{config.PORT}")

    if page == "数据分析":
        render_data_analysis()
    else:
        render_prediction()


if __name__ == "__main__":
    main()
