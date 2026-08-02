# 银行营销数据分析与认购预测系统
ARG PYVER=3.11
FROM python:${PYVER}-slim

# 国内服务器可传 --build-arg PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple
ARG PIP_INDEX_URL=https://pypi.org/simple

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONPATH=/app/src

WORKDIR /app

# 先拷贝依赖清单以利用层缓存
COPY requirements.txt ./
RUN pip install --no-cache-dir --timeout 120 -i "${PIP_INDEX_URL}" -r requirements.txt

COPY . .

# 构建期训练模型(在线预测页需要 models/model.joblib;AUC 不达标则构建失败)
RUN PYTHONPATH=/app/src python -m banksys.train --check-auc

EXPOSE 8888

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8888/_stcore/health', timeout=3)"

CMD ["streamlit", "run", "app.py", "--server.port=8888", "--server.address=0.0.0.0", "--server.headless=true"]
