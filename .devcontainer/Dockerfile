# 基本イメージの選択
FROM node:lts-slim

RUN apt-get update && apt-get install -y \
    git \
    libgtk-3.0 \
    libnss3 \
    libdrm-dev \
    libasound2 \
    fonts-ipaexfont \
    fonts-noto-color-emoji \
    # sass
    sass \
    # build 
    libnss3 \
    libnspr4 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libdbus-1-3 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libpango-1.0-0 \
    libcairo2 \
    libasound2 \
    # ─────────────── ここから Python 関係 ───────────────
    python3 \
    python3-pip \
    poppler-utils \
    imagemagick \
    graphicsmagick \
    && rm -rf /var/lib/apt/lists/*

# ───────────────────────────────────────────────
# Node.jsプロジェクト初期化 & Vivliostyle CLI / sass をインストール
# ───────────────────────────────────────────────
RUN npm init --yes \
    && npm install -g npm@10.2.2 \
    && npm install -g @vivliostyle/cli \
    && npm install -g sass

# ───────────────────────────────────────────────
# Pythonライブラリ（PyMuPDF=fitz）を pip でインストール
# ───────────────────────────────────────────────
# RUN pip install --no-cache-dir PyMuPDF

# ───────────────────────────────────────────────
# デフォルトの ENTRYPOINT を vivliostyle に設定
# ───────────────────────────────────────────────
ENTRYPOINT ["vivliostyle"]
EXPOSE 8080
